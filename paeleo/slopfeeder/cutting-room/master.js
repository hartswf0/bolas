// Unmodified 17-scene timeline. Copy compressed samples in small batches.
// The index contains the MP4 header and (offset, signed length) entries.
// Positive = original video bytes, negative = alternate AAC bytes.
export async function master(parts,mix,signal,report){
 const alternate=mix!=='song',multi=alternate&&mix!=='original';
 if(multi&&!['ritual','home','bet','company'].includes(mix))throw Error('Unknown mix');
 async function fetchPart(url){
  const r=await fetch(url,{signal});
  if(!r.ok)throw Error('Cannot read movie data');
  return r
 }
 // Stream through the same range reader as the monitor where available.
 if(!multi&&navigator.serviceWorker?.controller){
  const path=alternate?'watch/original5.mp4':'watch/passenger5.mp4';
  try{
   const response=await fetch(path,{signal});
   if(response.ok&&response.headers.get('Content-Type')==='video/mp4'){
    const blob=await response.blob();
    if(blob.size===Number(response.headers.get('Content-Length')))return blob
   }
  }catch{signal.throwIfAborted()}
 }
 const data=[];
 let index,audio,bytes,entry,written=0,base=0;
 if(alternate){
  index=new DataView(await (await fetchPart(multi?'media/'+mix+'.bin?v=7':'score.bin?v=5')).arrayBuffer());
  if(multi){
   const assets=[];
   for(let i=0;i<11;i++)assets.push(await (await fetchPart('media/'+mix+'-'+i+'.m4a?v=7')).blob());
   audio=new Uint8Array(await new Blob(assets).arrayBuffer())
  }else audio=new Uint8Array(await (await fetchPart('media/passenger-original.m4a')).arrayBuffer());
  written=index.getUint32(0,true);entry=8+written;
  data.push(index.buffer.slice(8,entry))
 }
 for(const [i,[url,size]] of parts.entries()){
  const chunk=await (await fetchPart(url)).blob();
  if(chunk.size!==size)throw Error('Incomplete film download');
  if(!alternate)data.push(chunk);
  else{
   bytes=new Uint8Array(await chunk.arrayBuffer());
   const spans=[];let count=0;
   while(entry<index.byteLength){
    const pos=index.getUint32(entry,true),n=index.getInt32(entry+4,true);
    if(n>0&&pos>=base+size)break;
    const s=n<0?pos:Math.max(0,pos-base);
    const e=n<0?pos-n:Math.min(size,pos-base+n);
    const piece=(n<0?audio:bytes).subarray(s,e);
    if(!piece.length||piece.length!==e-s)throw Error('Movie data mismatch');
    spans.push(piece);count+=piece.length;written+=piece.length;
    if(n>0&&pos+n>base+size)break;
    entry+=8
   }
   const block=new Uint8Array(count);let pos=0;
   for(const s of spans){block.set(s,pos);pos+=s.length}
   data.push(new Blob([block]));base+=size;bytes=null
  }
  report((i+1)/parts.length)
 }
 if(alternate&&(written!==index.getUint32(4,true)||entry!==index.byteLength))throw Error('Missing movie samples');
 return new Blob(data,{type:'video/mp4'})
}
