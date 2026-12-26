const passengerCut=[[0, 270, "The designer"], [270, 671, "A private joke"], [671, 869, "The first multiplication"], [869, 1261, "Sand"], [1261, 1404, "First contact"], [1404, 1504, "The conductor"], [1504, 1912, "The crossing"], [1912, 2203, "The line"], [2203, 2365, "Encore"], [2365, 2700, "A continent"], [2700, 3019, "The sky"], [3019, 3277, "The blast"], [3277, 3373, "After the wave"], [3373, 3473, "The beach"], [3473, 3617, "Half a second"], [3617, 3765, "Passenger"], [3765, 3933, "End titles"]];
films.push({"id": "passenger", "title": "Passenger", "group": "passenger", "bytes": 49528114, "size": [1152, 480], "frames": 3933, "cues": [[0, "The designer"], [270, "A private joke"], [671, "The first multiplication"], [869, "Sand"], [1261, "First contact"], [1404, "The conductor"], [1504, "The crossing"], [1912, "The line"], [2203, "Encore"], [2365, "A continent"], [2700, "The sky"], [3019, "The blast"], [3277, "After the wave"], [3373, "The beach"], [3473, "Half a second"], [3617, "Passenger"], [3765, "End titles"]]});
// The HTML video is the only picture clock. The song mix is native AAC.
// The original score follows this clock, including after seeks and buffering.
function passengerMixer({context,choose,notify,active}){
 const bar=document.getElementById('mixbar');
 const buttons=[...bar.querySelectorAll('button')],original=buttons[1];
 let ac,buffer,pending,bus,node,owner,anchor,latest='song',request=0;
 function paint(){
  for(const b of buttons)b.setAttribute('aria-pressed',String(latest===b.dataset.mix));
  original.textContent=latest==='original'&&!buffer?'Loading…':'Original';
 }
 function preload(){
  if(!pending)pending=fetch('media/passenger-original.m4a').then(r=>{
   if(!r.ok)throw Error('Missing original mix');
   return r.arrayBuffer()
  }).then(data=>new OfflineAudioContext(2,1,48000).decodeAudioData(data)).then(b=>{
   if(Math.abs(b.duration-3933/24)>.08)throw Error('Incomplete original mix');
   buffer=b;paint();return b
  }).catch(e=>{pending=null;throw e});
  return pending
 }
 function stop(){
  if(node){node.stop();node.disconnect();node=null}
  owner=null
 }
 function fail(id){
  if(id!==request||latest!=='original')return;
  stop();latest='song';choose(latest);paint();sync();
  notify('Original unavailable. Song mix is on. Tap Original to retry.')
 }
 function unlock(){
  if(latest!=='original')return;
  const id=request;
  try{
   if(!ac){ac=context();bus=ac.createGain();bus.connect(ac.destination)}
   ac.resume().catch(()=>fail(id));
   preload().catch(()=>fail(id))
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
  if(enabled){
   const n=request;
   preload().catch(()=>fail(n));
  }else stop();
  paint()
 }
 function sync(){
  const v=active();
  if(!v||bar.hidden){if(node)stop();return}
  const use=latest==='original'&&buffer&&ac?.state==='running';
  const mute=!!use||v.volume===0;
  if(v.muted!==mute)v.muted=mute;
  if(!use||v.paused||v.ended||v.seeking||v.readyState<3||v.volume===0){
   if(node)stop();return
  }
  const now=ac.currentTime,pos=v.currentTime;
  if(owner!==v||!node||Math.abs((now-anchor)-pos)>.060){
   stop();owner=v;node=ac.createBufferSource();node.buffer=buffer;
   node.connect(bus);anchor=now-pos;node.start(now,pos);
   bus.gain.setValueAtTime(v.volume,now)
  }else if(bus.gain.value!==v.volume)bus.gain.setValueAtTime(v.volume,now)
 }
 buttons.forEach(b=>b.onclick=()=>select(b.dataset.mix));
 return {stop,show,sync,unlock,preload,get current(){return latest},get playing(){return !!node},get offset(){return node?ac.currentTime-anchor-owner.currentTime:null}}
}
