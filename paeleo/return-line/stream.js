// This worker controls only the Return Line directory. A virtual MP4 is a
// byte-for-byte view of the immutable pieces named by reels.js.
importScripts('./reels.js');
self.addEventListener('install',e=>e.waitUntil(self.skipWaiting()));
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
const base = new URL('media/',self.registration.scope).href;
self.addEventListener('fetch',e=>{
 const req=e.request;
 if(!['GET','HEAD'].includes(req.method)||!req.url.startsWith(base))return;
 const m=/^([a-z0-9]+)\.mp4$/.exec(req.url.slice(base.length));
 if(m && self.reels[m[1]])e.respondWith(movie(m[1],req));
});
function movie(k,req){
 const [total,size,id]=self.reels[k],range=req.headers.get('Range');
 let first=0,last=total-1;
 if(range){
  const r=/^bytes=(\d*)-(\d*)$/.exec(range);
  if(!r||(!r[1]&&!r[2]))return new Response(null,{status:416,headers:{'Content-Range':'bytes */'+total}});
  first=r[1]?Number(r[1]):Math.max(0,total-Number(r[2]));
  if(r[1]&&r[2])last=Math.min(last,Number(r[2]));
  if(first>last)return new Response(null,{status:416,headers:{'Content-Range':'bytes */'+total}});
 }
 const headers={'Content-Type':'video/mp4','Accept-Ranges':'bytes','Content-Length':String(last-first+1)};
 if(range)headers['Content-Range']='bytes '+first+'-'+last+'/'+total;
 let pos=first,reader,stop,signal=new AbortController();
 const stream=new ReadableStream({
  async pull(ctrl){
   if(pos>last){ctrl.close();return}
   if(!reader){
    const part=Math.floor(pos/size),left=pos%size,partLength=Math.min(size,total-part*size);
    stop=Math.min(last+1,(part+1)*size);
    const right=stop-1-part*size;
    const headers=left===0&&right===partLength-1?{}:{Range:'bytes='+left+'-'+right};
    const res=await fetch(base+k+'-'+id+'-'+part+'.bin',{headers,signal:signal.signal});
    if(!res.ok)throw Error('Media part '+part+' failed with '+res.status);
    if(res.status===200&&headers.Range){
     const buf=new Uint8Array(await res.arrayBuffer());
     if(buf.length!==partLength)throw Error('Invalid media size');
     ctrl.enqueue(buf.subarray(left,right+1));pos=stop;return
    }
    reader=res.body.getReader();
   }
   const {value,done}=await reader.read();
   if(done||pos+value.length>stop)throw Error('Incomplete media range');
   pos+=value.length;ctrl.enqueue(value);
   if(pos===stop){reader.releaseLock();reader=null}
  },
  cancel(){signal.abort();if(reader)return reader.cancel().catch(()=>{})}
 });
 return new Response(req.method==='HEAD'?null:stream,{status:range?206:200,headers});
}
