// Only handle the six virtual MP4s under this directory. The archive itself is untouched.
importScripts('streams.js?v=2');
self.addEventListener('install',e=>e.waitUntil(self.skipWaiting()));
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
const cache=new Map(),chunk=1536*1024;
async function piece(url,n,pos) {
  const start=Math.floor(pos/chunk)*chunk,end=Math.min(n,start+chunk);
  const key=url+'@'+start;
  if(!cache.has(key)){
    const p=(async()=>{
      const r=await fetch(new URL(url,self.location.href),{headers:{Range:'bytes='+start+'-'+(end-1)}});
      if(!r.ok)throw Error('Media request returned '+r.status);
      let buf=await r.arrayBuffer();
      if(buf.byteLength===n)buf=buf.slice(start,end);
      if(buf.byteLength!==end-start)throw Error('Short range');
      return buf;
    })();
    cache.set(key,p);
    p.catch(()=>cache.delete(key));
    if(cache.size>24)cache.delete(cache.keys().next().value);
  }
  return new Uint8Array(await cache.get(key),pos-start);
}
function serve(req,list) {
  const size=list.reduce((s,r)=>s+r[1],0),range=req.headers.get('Range');
  const m=range&&/^bytes=(\d*)-(\d*)$/i.exec(range);
  let start=m?(m[1]?+m[1]:Math.max(0,size-Number(m[2]))):0;
  const end=m&&m[1]&&m[2]?Math.min(size-1,+m[2]):size-1;
  if(start>end)return new Response(null,{status:416,headers:{'Content-Range':'bytes */'+size}});
  const headers={'Content-Type':'video/mp4','Accept-Ranges':'bytes','Content-Length':String(end-start+1),'Cache-Control':'no-store'};
  if(m)headers['Content-Range']='bytes '+start+'-'+end+'/'+size;
  const stream=new ReadableStream({
    async pull(controller){
      if(start>end){controller.close();return}
      let local=start;
      for(const [path,len] of list){
        if(local>=len){local-=len;continue}
        const data=(await piece(path,len,local)).subarray(0,end-start+1);
        controller.enqueue(data);start+=data.length;
        if(start>end)controller.close();
        return;
      }
      throw Error('Unmapped media offset');
    }
  });
  return new Response(req.method==='HEAD'?null:stream,{status:m?206:200,headers});
}
const root=new URL('watch/',self.location.href).href;
self.addEventListener('fetch',e=>{
  if(!e.request.url.startsWith(root))return;
  const id=e.request.url.slice(root.length).split('?')[0].replace(/\.mp4$/,'');
  if(Object.hasOwn(streams,id))e.respondWith(serve(e.request,streams[id]));
});
