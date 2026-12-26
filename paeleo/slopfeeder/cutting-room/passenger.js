const passengerCut=[[0, 270, "The designer"], [270, 671, "A private joke"], [671, 869, "The first multiplication"], [869, 1261, "Sand"], [1261, 1404, "First contact"], [1404, 1504, "The conductor"], [1504, 1912, "The crossing"], [1912, 2203, "The line"], [2203, 2365, "Encore"], [2365, 2700, "A continent"], [2700, 3019, "The sky"], [3019, 3277, "The blast"], [3277, 3373, "After the wave"], [3373, 3473, "The beach"], [3473, 3617, "Half a second"], [3617, 3765, "Passenger"], [3765, 3933, "End titles"]];
films.push({"id": "passenger", "title": "Passenger", "group": "passenger", "bytes": 56371826, "size": [1152, 480], "frames": 3933, "cues": [[0, "The designer"], [270, "A private joke"], [671, "The first multiplication"], [869, "Sand"], [1261, "First contact"], [1404, "The conductor"], [1504, "The crossing"], [1912, "The line"], [2203, "Encore"], [2365, "A continent"], [2700, "The sky"], [3019, "The blast"], [3277, "After the wave"], [3373, "The beach"], [3473, "Half a second"], [3617, "Passenger"], [3765, "End titles"]]});
const passengerTracks={ritual:'Ritual of the Ash and Silt',home:'Go Home and Be Free',bet:'The Bucket Bet',company:'Company',song:'Song mix',original:'Original'};
const passengerChoice=id=>Object.hasOwn(passengerTracks,id)?id:'ritual';
// The video clock is authoritative. A switch changes only the audio graph.
function passengerMixer({context,choose,notify,active}){
 const bar=document.getElementById('mixbar'),buttons=[...bar.querySelectorAll('button')],menu=bar.querySelector('select');
 const fps=24,duration=3933/fps,rate=48000,span=16*rate,last=10;
 const cache=new Map(),tracks=['ritual','home','bet','company'];
 const key=(id,i)=>id+':'+i, start=(id,i)=>i?i*span-12288:(id==='original'?0:-1024);
 const slot=t=>Math.min(last,Math.max(0,Math.floor(t/16)));
 let ac,decoder,bus,current,next,owner,anchor,latest='ritual',waiting=false,playingId='',live=false;
 const check=new URLSearchParams(location.search).has('check');
 let meter,samples,display,lastReading=0;
 function paint(){
  for(const b of buttons){
   b.setAttribute('aria-pressed',String(latest===b.dataset.mix));
   b.toggleAttribute('data-loading',waiting&&latest===b.dataset.mix)
  }
  menu.value=tracks.includes(latest)?'':latest;
  menu.parentElement.classList.toggle('on',!!menu.value);
  menu.previousElementSibling.textContent=menu.value?(latest==='song'?'S':'O'):'•••';
  bar.setAttribute('aria-busy',String(waiting));
  bar.title=(waiting?'Loading · ':'')+passengerTracks[latest]
 }
 function load(id,i){
  const k=key(id,i);
  if(cache.has(k))return cache.get(k);
  const entry={};
  entry.promise=(async()=>{
   const r=await fetch('media/'+(id==='original'?'mix':id)+'-'+i+'.m4a?v=7');
   if(!r.ok)throw Error('Soundtrack unavailable');
   decoder??=new OfflineAudioContext(2,1,rate);
   const b=await decoder.decodeAudioData(await r.arrayBuffer());
   if(b.numberOfChannels!==2||b.length<Math.min((i+1)*span,3933*2000)-start(id,i))throw Error('Short audio segment');
   return entry.buffer=b
  })().catch(e=>{if(cache.get(k)===entry)cache.delete(k);throw e});
  cache.set(k,entry);
  while(cache.size>7)cache.delete(cache.keys().next().value);
  return entry
 }
 async function copy(dst,offset){
  const id=latest;
  for(let w=0;w<dst[0].length;){
   const i=Math.floor(offset/span),b=await load(id,i).promise;
   const n=Math.min(dst[0].length-w,(i+1)*span-offset),p=offset-start(id,i);
   for(let ch=0;ch<2;ch++)dst[ch].set(b.getChannelData(ch).subarray(p,p+n),w);
   w+=n;offset+=n
  }
 }
 function clear(s,fade=0){
  if(!s)return;
  if(fade){
   const now=ac.currentTime;
   s.g.gain.cancelScheduledValues(now);s.g.gain.setValueAtTime(s.g.gain.value,now);
   s.g.gain.linearRampToValueAtTime(0,now+fade);s.node.stop(now+fade)
  }else{s.node.stop();s.node.disconnect();s.g.disconnect()}
 }
 function stop(fade=0){if(display)display.textContent="";clear(current,fade);clear(next);current=next=owner=null;playingId='';live=false}
 function release(){stop();cache.clear();waiting=false;paint()}
 function fail(id){
  if(latest!==id||id==='song')return;
  const fallback=current&&current.id!==id?current.id:'song';
  latest=fallback;waiting=false;choose(latest);paint();
  notify(passengerTracks[id]+' unavailable. Playing '+passengerTracks[latest]+'.')
 }
 function unlock(){
  if(latest==='song')return;
  const id=latest;
  try{
   if(!bus){
    ac=context();bus=ac.createGain();bus.connect(ac.destination);
    if(check){
     meter=ac.createAnalyser();meter.fftSize=2048;bus.connect(meter);
     samples=new Float32Array(meter.fftSize);display=document.createElement('output');
     display.id='soundCheck';document.getElementById('stage')?.append(display)
    }
   }
   if(ac.state!=='running')ac.resume().catch(()=>fail(id))
  }catch{fail(id)}
 }
 function warm(id,i){
  if(id==='song')return;
  load(id,i).promise.catch(()=>{if(slot(active()?.currentTime||0)===i&&!bar.hidden)fail(id)})
 }
 function select(id){
  latest=passengerChoice(id);waiting=false;paint();choose(latest);unlock();
  warm(latest,slot(active()?.currentTime||0));sync()
 }
 function show(enabled,id){
  bar.hidden=!enabled;latest=passengerChoice(id);
  if(!enabled)stop();
  else if(!current)warm(latest,slot(active()?.wanted/fps||0));
  paint()
 }
 function schedule(id,i,b,pos,fade=0){
  const node=ac.createBufferSource(),g=ac.createGain(),when=anchor+pos;
  node.buffer=b;node.connect(g);g.connect(bus);
  if(fade){g.gain.setValueAtTime(0,when);g.gain.linearRampToValueAtTime(1,when+fade)}
  node.onended=()=>{node.disconnect();g.disconnect()};
  node.start(when,Math.max(0,pos-start(id,i)/rate),Math.min(duration,16*(i+1))-pos);
  return {node,g,i,id}
 }
 function sync(){
  const v=active();
  if(!v||bar.hidden){if(current)stop();return}
  const pos=v.currentTime,i=slot(pos),audible=!v.silentClip&&v.volume>0;
  const rolling=!v.paused&&!v.ended&&!v.seeking&&v.readyState>=3&&pos<duration;
  if(latest==='song'||!audible||!rolling){
   if(current)stop();
   v.muted=!audible||latest!=='song';
   if(waiting){waiting=false;paint()}
   return
  }
  v.muted=true;
  if(!cache.has(key(latest,i)))warm(latest,i);
  // Prepare a newly tapped track on both sides of a nearby seam.
  if(latest!==playingId&&i<last&&16*(i+1)-pos<3&&!cache.has(key(latest,i+1)))warm(latest,i+1);
  const desired=cache.get(key(latest,i))?.buffer;
  const pending=!desired||ac?.state!=='running';
  if(waiting!==pending){waiting=pending;paint()}
  if(ac?.state!=='running'){if(current)stop();return}
  const now=ac.currentTime;
  if(next?.i===i){current=next;next=null}
  const id=desired?latest:playingId;
  const b=desired||cache.get(key(id,i))?.buffer;
  if(!b&&current?.i!==i){if(current)stop();return}
  if(owner!==v||current?.i!==i||current?.id!==id||Math.abs(now-anchor-pos)>.060){
   if(!b)return;
   const fade=current&&owner===v&&current.i===i&&current.id!==id ? .035 : 0;
   stop(fade);owner=v;anchor=now-pos;playingId=id;live=true;
   current=schedule(id,i,b,pos,fade)
  }
  if(bus.gain.value!==v.volume)bus.gain.setValueAtTime(v.volume,now);
  const edge=16*(i+1);
  if(i<last&&!next&&edge-pos<6){
   if(!cache.has(key(id,i+1)))warm(id,i+1);
   const ahead=cache.get(key(id,i+1))?.buffer;
   if(ahead)next=schedule(id,i+1,ahead,edge)
  }
  if(meter&&now-lastReading>.2){
   meter.getFloatTimeDomainData(samples);
   const rms=Math.sqrt(samples.reduce((s,x)=>s+x*x,0)/samples.length);
   display.textContent=playingId+' · '+(20*Math.log10(Math.max(rms,.000001))).toFixed(1)+' dBFS · '+Math.round((now-anchor-pos)*1000)+' ms';
   lastReading=now
  }
 }
 buttons.forEach(b=>{
  b.onclick=()=>select(b.dataset.mix);
  b.onpointerdown=()=>warm(b.dataset.mix,slot(active()?.currentTime||0))
 });
 menu.onchange=()=>{if(menu.value)select(menu.value)};
 return {stop,show,sync,unlock,release,copy,
  preload:async f=>{const id=latest,i=slot(f/fps);if(id!=='song')try{await load(id,i).promise}catch{fail(id)}},
  get current(){return latest},get playing(){return live},get offset(){return current?ac.currentTime-anchor-owner.currentTime:null}}
}
