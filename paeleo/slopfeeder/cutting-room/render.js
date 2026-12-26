import {Input,Output,MP4,CustomSource,CanvasSink,AudioBufferSink,CanvasSource,AudioBufferSource,Mp4OutputFormat,WebMOutputFormat,BufferTarget,canEncodeVideo,canEncodeAudio} from "mediabunny";
import {registerAacEncoder} from "@mediabunny/aac-encoder";

// A reader over the original files and the archive's split MP4s.
// Bound range cache separately from decoder memory. Never download the whole archive.
function reader(signal) {
 const cache=new Map(),block=1048576;
 function readBlock(path,n,off){
  const id=path+'@'+off;
  if(!cache.has(id)){
   let end=Math.min(n,off+block);
   const p=(async()=>{
    for(let k=0;k<3;k++){
     signal.throwIfAborted();
     try{
      let r=await fetch(path,{headers:{Range:'bytes='+off+'-'+(end-1)},signal});
      if(!r.ok)throw Error('Media unavailable ('+r.status+')');
      let b=new Uint8Array(await r.arrayBuffer());
      if(b.byteLength===n)b=b.slice(off,end);
      if(b.length!==end-off)throw Error('Incomplete film data');
      return b
     }catch(e){if(k===2||signal.aborted)throw e;await new Promise(res=>setTimeout(res,400*(k+1)))}
    }
   })();cache.set(id,p);if(cache.size>14)cache.delete(cache.keys().next().value)
  }
  return cache.get(id)
 }
 return (parts)=>new CustomSource({
  getSize:()=>parts.reduce((a,x)=>a+x[1],0),maxCacheSize:4*block,prefetchProfile:'fileSystem',
  async read(a,b){
   const res=new Uint8Array(b-a);let pos=0;
   for(const [file,size] of parts){
    for(let i=Math.max(a-pos,0);i<Math.min(b-pos,size);){
     const start=Math.floor(i/block)*block;
     const bytes=await readBlock(file,size,start);
     const len=Math.min(bytes.length+start-i,b-pos-i);
     res.set(bytes.subarray(i-start,i-start+len),pos+i-a);i+=len;
    }
    pos+=size;if(pos>=b)break
   }
   return res
  }
 })
}
let installed=false;
export async function render(list,lookup,signal,report,voice,ratio,quick=false,original=null){
 const [w,h]=ratio==='portrait'?[720,1280]:ratio==='wide'?[1280,720]:[1152,480];
 const width=quick?Math.floor(w/4)*2:w, height=quick?Math.floor(h/4)*2:h;
 const total=list.reduce((n,c)=>n+c.end-c.start,0);
 const options={width,height,bitrate:quick?950000:3800000};
 const avc=await canEncodeVideo('avc',options);
 if(!avc&&!await canEncodeVideo('vp9',options))throw Error('This browser cannot encode video. Try a current browser with WebCodecs.');
 if(avc&&!installed&&!await canEncodeAudio('aac',{numberOfChannels:2,sampleRate:48000,bitrate:160000})){registerAacEncoder();installed=true}
 const canvas=document.createElement('canvas');canvas.width=width;canvas.height=height;
 const ctx=canvas.getContext('2d',{alpha:false});
 const vs=new CanvasSource(canvas,{codec:avc?'avc':'vp9',bitrate:options.bitrate,keyFrameInterval:2});
 const as=new AudioBufferSource({codec:avc?'aac':'opus',bitrate:160000});
 const output=new Output({format:avc?new Mp4OutputFormat({fastStart:'in-memory'}):new WebMOutputFormat(),target:new BufferTarget()});
 output.addVideoTrack(vs,{frameRate:24});output.addAudioTrack(as);await output.start();
 const make=reader(signal);
 let counter=0, input, last, vTrack, aTrack;
 try{
  for(const [j,clip] of list.entries()){
   signal.throwIfAborted();report(counter,total,j);
   if(last!==clip.id){
    input?.dispose();last=clip.id;
    input=new Input({formats:[MP4],source:make(lookup(clip.id))});
    vTrack=await input.getPrimaryVideoTrack();
    aTrack=await input.getPrimaryAudioTrack();
    if(!await vTrack.canDecode())throw Error('Video decoding unavailable on this device.');
   }
   const v=new CanvasSink(vTrack,{width,height,fit:clip.fill?'cover':'contain',poolSize:2});
   const alt=clip.id==='passenger'&&clip.gain&&original;
   const a=!alt&&aTrack&&clip.gain?new AudioBufferSink(aTrack):null;
   if(a&&!await aTrack.canDecode())throw Error('This browser cannot decode AAC. Open the project in a browser with AAC decoding.');
   const dub=clip.voice?await voice(clip.voice,clip.voOffset):null;
   const count=clip.end-clip.start,st=clip.start/24;
   const contiguous=(p,q)=>p&&q&&p.id===q.id&&p.end===q.start&&p.gain===q.gain&&!p.voice&&!q.voice;
   const fadeIn=!contiguous(list[j-1],clip), fadeOut=!contiguous(clip,list[j+1]);
   const snd=a?.buffers(Math.max(0,st-.1),clip.end/24+.01);
   let item=await snd?.next(),i=0;
   const frames=Array.from({length:count},(_,f)=>st+(f+.25)/24);
   try{
    for await(const pic of v.canvasesAtTimestamps(frames)){
     signal.throwIfAborted();
     if(!pic)throw Error('Missing frame in clip '+(j+1));
     ctx.fillStyle='#000';ctx.fillRect(0,0,width,height);
     ctx.drawImage(pic.canvas,0,0);
     await vs.add(counter/24,1/24,i===0?{keyFrame:true}:undefined);
     counter++;i++;
     if(i%6===0||i===count){
      const end=i*2000,start=(i-(i%6||6))*2000;
      const pcm=new AudioBuffer({length:end-start,numberOfChannels:2,sampleRate:48000});
      const channels=[pcm.getChannelData(0),pcm.getChannelData(1)];
      if(alt){
       // Each picture frame spans exactly 2,000 samples at 48 kHz.
       const base=clip.start*2000;
       for(let ch=0;ch<2;ch++)channels[ch].set(alt.getChannelData(ch).subarray(base+start,base+end))
      }
      while(item&&!item.done){
       const {buffer:b,timestamp:ts}=item.value,off=Math.round((ts-st)*48000);
       if(off>=end)break;
       const rate=b.sampleRate/48000,until=off+Math.round(b.length/rate);
       if(until>start)for(let ch=0;ch<2;ch++){
        const data=b.getChannelData(Math.min(ch,b.numberOfChannels-1)),dst=channels[ch];
        for(let t=Math.max(off,start);t<Math.min(until,end);t++){
         const n=(t-off)*rate,k=Math.floor(n),s=data[k]||0;
         dst[t-start]=s+((data[k+1]??s)-s)*(n-k)
        }
       }
       if(until>end)break;item=await snd.next()
      }
      for(let ch=0;ch<2;ch++){
       let dst=channels[ch],d=dub?.getChannelData(Math.min(ch,dub.numberOfChannels-1));
       for(let k=0;k<dst.length;k++){
        let t=start+k,env=Math.min(1,fadeIn?t/340:1,fadeOut?(count*2000-t-1)/435:1);
        const duck=d?Math.max(0,Math.min(1,(d.length-t)/9600)):0;
        const sample=clip.gain*dst[k]*(1-.77*duck)+(d?.[t]||0)*Math.min(1,duck*15);
        dst[k]=Math.max(-.99,Math.min(.99,sample))*env
       }
      }
      await as.add(pcm);report(counter,total,j);
     }
    }
   }finally{await snd?.return()}
   if(i!==count)throw Error('Incomplete clip '+(j+1));
  }
  signal.throwIfAborted();
  await output.finalize();
  return new Blob([output.target.buffer],{type:avc?'video/mp4':'video/webm'})
 }catch(err){try{await output.cancel()}catch{}throw err}finally{input?.dispose();canvas.width=0}
}
