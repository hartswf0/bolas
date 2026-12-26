// Only handle the split MP4s under this directory. The archive itself is untouched.
importScripts('streams.js?v=5');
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
    if(cache.size>10)cache.delete(cache.keys().next().value);
  }
  return new Uint8Array(await cache.get(key),pos-start);
}
// Map the alternate MP4 to the same compressed picture, plus original AAC.
// Each [path, length, offset, sourceSize] names a byte span in an existing asset.
let originalMap;
async function originalParts(){
 if(originalMap)return originalMap;
 const indexPath='score.bin?v=5',audio='media/passenger-original.m4a';
 const response=await fetch(indexPath);
 if(!response.ok)throw Error('Score index unavailable');
 const index=new DataView(await response.arrayBuffer());
 const header=index.getUint32(0,true),size=index.getUint32(4,true);
 const list=[[indexPath,header,8,index.byteLength]];
 let j=0,start=0,total=header;
 for(let i=8+header;i<index.byteLength;i+=8){
  let offset=index.getUint32(i,true),n=index.getInt32(i+4,true);
  total+=Math.abs(n);
  if(n<0){list.push([audio,-n,offset,5317748]);continue}
  while(n){
   const [path,len]=streams.passenger5[j];
   if(offset>=start+len){j++;start+=len;continue}
   const count=Math.min(n,start+len-offset);
   list.push([path,count,offset-start,len]);n-=count;offset+=count
  }
 }
 if(total!==size)throw Error('Invalid score index');
 return originalMap=list
}
function serve(req,list) {
  const size=list.reduce((s,r)=>s+r[1],0),range=req.headers.get('Range');
  const m=range&&/^bytes=(\d*)-(\d*)$/i.exec(range);
  let start=m?(m[1]?+m[1]:Math.max(0,size-Number(m[2]))):0;
  const end=m&&m[1]&&m[2]?Math.min(size-1,+m[2]):size-1;
  if(start>end)return new Response(null,{status:416,headers:{'Content-Range':'bytes */'+size}});
  const headers={'Content-Type':'video/mp4','Accept-Ranges':'bytes','Content-Length':String(end-start+1),'Cache-Control':'no-store'};
  if(m)headers['Content-Range']='bytes '+start+'-'+end+'/'+size;
  let j=0,local=start;
  while(j<list.length&&local>=list[j][1])local-=list[j++][1];
  const stream=new ReadableStream({
    async pull(controller){
      if(start>end){controller.close();return}
      const batch=new Uint8Array(Math.min(256*1024,end-start+1));let offset=0;
      while(offset<batch.length){
        const [path,len,base=0,n=len]=list[j];
        const data=await piece(path,n,local+base);
        const take=Math.min(len-local,batch.length-offset,data.length);
        if(!take)throw Error('Empty film range');
        batch.set(data.subarray(0,take),offset);
        local+=take;offset+=take;start+=take;
        if(local===len){local=0;j++}
      }
      controller.enqueue(batch);if(start>end)controller.close()
    }
  });
  return new Response(req.method==='HEAD'?null:stream,{status:m?206:200,headers});
}
const root=new URL('watch/',self.location.href).href;
self.addEventListener('fetch',e=>{
  if(!e.request.url.startsWith(root))return;
  const id=e.request.url.slice(root.length).split('?')[0].replace(/\.mp4$/,'');
  if(id==='original5')e.respondWith(originalParts().then(list=>serve(e.request,list)));
  else if(Object.hasOwn(streams,id))e.respondWith(serve(e.request,streams[id]));
});
