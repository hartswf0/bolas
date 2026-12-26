const passengerCut=[[0, 270, "The designer"], [270, 671, "A private joke"], [671, 869, "The first multiplication"], [869, 1261, "Sand"], [1261, 1404, "First contact"], [1404, 1504, "The conductor"], [1504, 1912, "The crossing"], [1912, 2203, "The line"], [2203, 2365, "Encore"], [2365, 2700, "A continent"], [2700, 3019, "The sky"], [3019, 3277, "The blast"], [3277, 3373, "After the wave"], [3373, 3473, "The beach"], [3473, 3617, "Half a second"], [3617, 3765, "Passenger"], [3765, 3933, "End titles"]];
films.push({"id": "passenger", "title": "Passenger", "group": "passenger", "bytes": 56371826, "size": [1152, 480], "frames": 3933, "cues": [[0, "The designer"], [270, "A private joke"], [671, "The first multiplication"], [869, "Sand"], [1261, "First contact"], [1404, "The conductor"], [1504, "The crossing"], [1912, "The line"], [2203, "Encore"], [2365, "A continent"], [2700, "The sky"], [3019, "The blast"], [3277, "After the wave"], [3373, "The beach"], [3473, "Half a second"], [3617, "Passenger"], [3765, "End titles"]]});
// Picture and embedded Song mix share one native clock. Original is decoded
// in 16-second spans. Each interior file includes 12 AAC packets of pre-roll.
function passengerMixer({context,choose,notify,active}){
 const bar=document.getElementById('mixbar'),buttons=[...bar.querySelectorAll('button')];
 const rate=48000,period=16,span=rate*period,lead=12288,last=10;
 const cache=new Map(),start=i=>i*span-(i?lead:0);
 let ac,decoder,bus,owner,anchor,current,next,latest='song',request=0,waiting=false;
 function paint(){
  for(const b of buttons)b.setAttribute('aria-pressed',String(latest===b.dataset.mix));
  buttons[1].textContent=latest==='original'&&waiting?'Loading…':'Original'
 }
 function load(i){
  if(cache.has(i))return cache.get(i);
  for(const j of cache.keys())if(j<i-1||j>i+1)cache.delete(j);
  const entry={};
  entry.promise=(async()=>{
   const r=await fetch('media/mix-'+i+'.m4a');
   if(!r.ok)throw Error('Original unavailable');
   decoder??=new OfflineAudioContext(2,1,rate);
   const b=await decoder.decodeAudioData(await r.arrayBuffer());
   if(b.length<Math.min((i+1)*span,3933*2000)-start(i))throw Error('Incomplete original');
   return entry.buffer=b
  })().catch(e=>{if(cache.get(i)===entry)cache.delete(i);throw e});
  cache.set(i,entry);return entry
 }
 // Share the same 48 kHz samples between audition and export.
 async function copy(dst,offset){
  let w=0;
  while(w<dst[0].length){
   const i=Math.floor(offset/span),b=await load(i).promise;
   const n=Math.min(dst[0].length-w,(i+1)*span-offset),p=offset-start(i);
   for(let ch=0;ch<2;ch++)dst[ch].set(b.getChannelData(ch).subarray(p,p+n),w);
   w+=n;offset+=n
  }
 }
 function clear(s){if(!s)return;s.node.stop();s.node.disconnect()}
 function stop(){clear(current);clear(next);current=next=owner=null}
 function release(){stop();cache.clear();waiting=false;paint()}
 function fail(id){
  if(request!==id||latest!=='original')return;
  stop();latest='song';waiting=false;choose(latest);paint();sync();
  notify('Original unavailable. Song mix is on. Tap Original to retry.')
 }
 function unlock(){
  if(latest!=='original')return;
  const id=request;
  try{
   if(!ac){ac=context();bus=ac.createGain();bus.connect(ac.destination)}
   if(ac.state!=='running')ac.resume().catch(()=>fail(id))
  }catch{fail(id)}
 }
 function select(id){
  request++;latest=id==='original'?'original':'song';
  paint();choose(latest);unlock();sync()
 }
 function show(enabled,id){
  bar.hidden=!enabled;
  const which=id==='original'?'original':'song';
  if(latest!==which){request++;latest=which}
  if(!enabled)stop();
  paint()
 }
 function schedule(i,b,pos){
  const node=ac.createBufferSource();
  node.buffer=b;node.connect(bus);
  node.start(anchor+pos,pos-start(i)/rate,Math.min(3933/24,period*(i+1))-pos);
  return {node,i}
 }
 function sync(){
  const v=active();
  if(!v||bar.hidden){if(current)stop();return}
  const pos=v.currentTime,i=Math.min(last,Math.floor(pos/period));
  const audible=!v.silentClip&&v.volume>0;
  const rolling=!v.paused&&!v.ended&&!v.seeking&&v.readyState>=3&&pos<3933/24;
  const chosen=latest==='original'&&ac?.state==='running';
  if(rolling&&audible&&!cache.has(i)&&(chosen||!navigator.connection?.saveData)){
   const id=request;
   load(i).promise.catch(()=>{if(latest==='original'&&Math.floor(v.currentTime/period)===i)fail(id)})
  }
  const b=cache.get(i)?.buffer;
  const use=chosen&&!!b;
  const pending=!!(chosen&&rolling&&!b);
  if(waiting!==pending){waiting=pending;paint()}
  const mute=!!use||!audible;
  if(v.muted!==mute)v.muted=mute;
  if(!use||!rolling||!audible){if(current)stop();return}
  const now=ac.currentTime;
  if(next?.i===i){current=next;next=null}
  if(owner!==v||current?.i!==i||Math.abs(now-anchor-pos)>.060){
   stop();owner=v;anchor=now-pos;
   current=schedule(i,b,pos)
  }
  if(bus.gain.value!==v.volume)bus.gain.setValueAtTime(v.volume,now);
  const edge=period*(i+1);
  if(i<last&&!next&&edge-pos<5){
   if(!cache.has(i+1)){const id=request;load(i+1).promise.catch(()=>fail(id))}
   const ahead=cache.get(i+1)?.buffer;
   if(ahead)next=schedule(i+1,ahead,edge)
  }
 }
 buttons.forEach(b=>b.onclick=()=>select(b.dataset.mix));
 return {stop,show,sync,unlock,release,copy,preload:()=>load(Math.min(last,Math.floor((active()?.currentTime||0)/period))).promise,
  get current(){return latest},get playing(){return !!current},get offset(){return current?ac.currentTime-anchor-owner.currentTime:null}}
}
