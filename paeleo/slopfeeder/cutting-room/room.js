'use strict';
const $=id=>document.getElementById(id), query=new URLSearchParams(location.search);
const byId=new Map(films.map(x=>[x.id,x]));
const groups={passenger:'Passenger',wake:'Wake',signal:"Signal",undertow:'Undertow','26':'The Bucket Bet','14':'Ritual of the Ash and Silt','06':'Go Home and Be Free',worlds:'3D films',early:'Early edits',reels:'Studies'};
const fps=24, pad=n=>String(n).padStart(2,'0');
function fmt(f){return ['01',pad(Math.floor(f/1440)),pad(Math.floor(f/24)%60),pad(f%24)].join(':')}
function fc(s){let [h,m,t,f]=s.split(':').map(Number);return m*1440+t*24+f}
function duration(f){let s=Math.round(f/24);return Math.floor(s/60)+':'+pad(s%60)}
const caps=patches.flatMap(p=>p.dialogue_onsets.map(d=>({start:fc(d.on),end:fc(d.off),text:d.text})));
patches.forEach((p,k)=>{p.i=fc(p.start_time);p.o=fc(p.end_time);$('patch').add(new Option(p.patch_id+' · '+p.name,k))});
const modes=['passenger','wake','signal','26','14','06','early','reels','worlds'];
const decks=[0,1].map(i=>{
 const picker=$('film'+i),v=$('v'+i),key=i?'b':'a',f=byId.get(query.get(key))||films[i];
 for(const group of ['undertow',...modes]){
  const set=document.createElement('optgroup'),rows=films.filter(x=>x.group===group);set.label=groups[group]+' · '+rows.length;
  for(const x of rows)set.append(new Option((x.passname?x.title.split(" · ").reverse().join(" · "):x.title)+'  /  '+duration(x.frames),x.id));
  picker.append(set);
 }
 picker.value=f.id;
 const row=document.createElement('div');row.className='timeline';
 row.innerHTML='<b>'+key.toUpperCase()+'</b><div class="rail"><div class="marks"></div><input type="range" min="0" step="1" aria-label="Seek '+key.toUpperCase()+'"></div><span class="clock"></span>';
 $('tracks').append(row);
 const frame=Math.min(f.frames-1,Math.max(0,parseInt(query.get(key+'f'),10)||0));
 return {i,key,picker,v,f,row,n:frame,range:row.querySelector('input'),marks:row.querySelector('.marks'),clock:row.querySelector('.clock'),state:$('state'+i),ticket:0,ready:false,blob:null};
});
let active=query.get('active')==='a'?0:1,split=query.get('mode')==='split',linked=query.get('link')!=='0',offset=decks[1].n-decks[0].n;
let playing=false,loop=false,cc=false,part=-1,shot='',epoch=0,noticeTimer;
const isU=d=>d.f.group==='undertow',limit=(d,n)=>Math.min(d.f.frames-1,Math.max(0,Math.round(n)));
const leader=()=>decks[active],other=()=>decks[1-active];
const order=(d,n)=>n+(d.i===1?offset:-offset);
function msg(s){clearTimeout(noticeTimer);$('message').textContent=s;if(s)noticeTimer=setTimeout(()=>$('message').textContent='',6400)}
function coverOff(){$('cover').hidden=$('big').hidden=true}
function pressed(id,value){$(id).setAttribute('aria-pressed',String(value))}
const sleep=t=>new Promise(r=>setTimeout(r,t));
async function worker(){
 if(!('serviceWorker' in navigator))return false;
 const sw=navigator.serviceWorker,ok=()=>sw.controller&&sw.controller.scriptURL===new URL('stream-worker.js',location.href).href;
 try{
  await sw.register('stream-worker.js',{scope:'./',updateViaCache:'none'});
  if(ok())return true;
  await Promise.race([new Promise(resolve=>sw.addEventListener('controllerchange',resolve,{once:true})),sleep(4000)]);
  return !!ok();
 }catch{return false}
}
const ready=Promise.race([worker(),sleep(6500).then(()=>false)]);
let audioContext;
const mix=passengerMixer({
 context:()=>audioContext||(audioContext=new AudioContext({sampleRate:48000})),
 choose:()=>{},notify:msg,active:()=>leader().f.id==='passenger'?leader().v:null
});
mix.show(leader().f.id==='passenger',query.get('mix'));
function stop(){
 mix.stop();
 playing=false;epoch++;
 for(const d of decks){d.v.pause();d.v.playbackRate=1}
 $('play').textContent='Play';
}
function error(d){
 stop();d.state.textContent='Could not load';
 const again=document.createElement('button');again.textContent='Retry '+d.key.toUpperCase();again.onclick=()=>{msg('');load(d,true)};
 $('message').replaceChildren(d.f.title+' ',again);clearTimeout(noticeTimer);
}
async function load(d,asFile=false){
 const id=++d.ticket,v=d.v,x=d.f;
 d.abort?.abort();d.abort=new AbortController();const signal=d.abort.signal;
 d.ready=false;d.failed=false;d.state.textContent='Loading…';
 v.onerror=v.onloadedmetadata=v.onwaiting=v.oncanplay=null;v.pause();v.removeAttribute('src');v.load();
 if(d.blob){URL.revokeObjectURL(d.blob);d.blob=null}
 const parts=streams[x.id];let src=x.file;
 try{
  if(parts){
   const useSW=!asFile&&await ready;if(id!==d.ticket)return;
   if(useSW)src='watch/'+(x.id==='passenger'?'passenger5':x.id)+'.mp4';
   else{
    let bytes=0;
    const blocks=[];for(const [path,size] of parts){
     const r=await fetch(path,{signal});if(!r.ok)throw Error();
     const buf=await r.blob();if(buf.size!==size)throw Error();
     bytes+=size;if(id===d.ticket)d.state.textContent='Loading '+Math.round(bytes/x.bytes*100)+'%';blocks.push(buf);
    }
    if(id!==d.ticket)return;
    src=d.blob=URL.createObjectURL(new Blob(blocks,{type:'video/mp4'}));
   }
  }
  if(id!==d.ticket)return;
  v.onerror=()=>{
   if(id!==d.ticket)return;
   if(parts&&!asFile&&!d.blob){load(d,true);return}
   d.failed=true;error(d)
  };
  v.onloadedmetadata=()=>{if(id!==d.ticket)return;d.ready=true;position(d,d.n);d.state.textContent='';if(playing)run(epoch)};
  v.onwaiting=()=>{if(id===d.ticket&&playing)d.state.textContent='Buffering…'};
  v.oncanplay=()=>{if(id===d.ticket)d.state.textContent=''};
  v.muted=d.i!==active;v.src=src;v.load();
 }catch(e){if(id===d.ticket&&!signal.aborted){d.failed=true;error(d)}}
}
function markers(d){
 d.range.max=d.f.frames-1;d.marks.replaceChildren();
 if(isU(d))for(const p of patches){const a=document.createElement('i');a.style.flex=p.duration_frames;d.marks.append(a)}
}
function details(){
 const d=leader(),u=isU(d);part=-1;shot='';$('strip').replaceChildren();
 $('detail').hidden=!u;$('other').hidden=u;
 $('cc').hidden=!u;$('loop').hidden=!u;loop=false;pressed('loop',false);
 $('res').textContent=d.f.size.join('×')+' · '+duration(d.f.frames);
 if(!u){
  $('category').textContent=groups[d.f.group];$('name').textContent=d.f.title;
  $('facts').textContent=duration(d.f.frames)+' · '+d.f.frames.toLocaleString('en-US')+' frames'+(d.f.silent?' · Silent':'');
  $('chapter').replaceChildren();$('readout').textContent='';
  const links=d.f.cues||[];
  if(links.length){
   const box=document.createElement('small');box.textContent='Jump to a cue';$('chapter').append(box);
   box.style.flexBasis='100%';
   for(const [n,title] of links){if(n>=d.f.frames)continue;const btn=document.createElement('button');btn.textContent=title;const s=document.createElement('span');s.textContent=fmt(n);btn.append(s);btn.onclick=()=>seek(n);$('chapter').append(btn)}
  }
  const id=d.f.passname?d.f.group+'&cut='+d.f.passname:d.f.id;
  $('story').href=['passenger','wake','signal'].includes(d.f.id)?'./?source='+d.f.id:'../?film='+id+'#watch';$('badge').textContent='Archive · '+d.key.toUpperCase();
  $('readout').textContent=d.f.passname?'All 13 passes of this song share a timeline. Choose another pass on the opposite side to compare.':'Choose a second film above to compare at the same time or set separate starting points.';
 }
}
function draw(){
 const d=leader(),u=isU(d),n=d.n;
 for(const t of decks){
  t.range.value=t.n;t.clock.textContent=fmt(t.n);
  if(isU(t)){const i=patches.findIndex(p=>p.o>t.n);if(t.mark!==i){t.marks.children[t.mark]?.classList.remove('hot');t.marks.children[i]?.classList.add('hot');t.mark=i}}
 }
 $('caption').hidden=!cc||!u;
 if(cc&&u){const s=caps.find(c=>c.start<=n&&c.end>n)?.text||'';if($('caption').textContent!==s)$('caption').textContent=s}
 if(!u)return;
 let k=patches.findIndex(p=>n<p.o),p=patches[k];
 if(part!==k){
  part=k;shot='';$('patch').value=k;
  $('id').textContent=p.unit_id+' / '+p.beat_id+' / '+p.patch_id;
  $('title').textContent=p.name;$('interval').textContent=p.start_time+' – '+p.end_time;
  $('action').textContent=p.action_summary;$('sound').textContent=p.light_sound_state;
  $('warning').textContent=p.source_caution;$('cue').textContent=p.rehydration_seed;
  $('strip').replaceChildren(...p.conform.map(s=>{const b=document.createElement('button');b.id=s.shot_id;b.innerHTML=s.shot_id+'<span>'+s.source_in+'</span>';b.onclick=()=>seek(s.frame_in);return b}));
 }
 const s=p.conform.find(x=>x.frame_out>n);
 if(s.shot_id!==shot){shot=s.shot_id;for(const b of $('strip').children)b.setAttribute('aria-pressed',b.id===shot);$('badge').textContent=p.patch_id+' · '+shot;
 $('change').textContent=s.recut_change;$('readout').textContent='Source · '+s.camera_and_action}
}
function layout(){
 mix.show(leader().f.id==="passenger",mix.current);
 for(const d of decks){
  const on=d.i===active;
  d.v.muted=!on;pressed('tab'+d.i,on);$('bank'+d.i).classList.toggle('on',on);
  $('view'+d.i).hidden=!split&&!on;$('view'+d.i).classList.toggle('focused',on);
  d.row.classList.toggle('sel',on);d.row.hidden=linked&&!split&&!on;
 }
 const ratios=decks.filter(d=>split||d.i===active).map(d=>d.f.size[0]/d.f.size[1]);
 $('stage').className='stage'+(split?' split':'')+(Math.min(...ratios)<1.65?' tall':'')+(ratios.every(r=>r<1.15)?' pairTall':'');
 pressed('compare',split);pressed('sync',linked);$('sync').textContent=linked?'Linked':'Unlinked';
 $('syncNote').textContent=(leader().f.silent?'Silent · ':'Audio '+leader().key.toUpperCase()+' · ')+(!linked?'Separate positions':offset?'B '+(offset>0?'+':'')+offset+' frames':'Same clock');
 draw();
}
function position(d,n){
 d.n=limit(d,n);if(d.ready)d.v.currentTime=(d.n+.16)/fps;
}
function seek(n,pause=false,d=leader()){
 coverOff();if(pause)stop();
 position(d,n);
 if(linked){const t=decks[1-d.i];position(t,order(t,d.n))}
 draw();if(playing)run(epoch);
}
function change(i){
 stop();coverOff();msg('');
 const d=decks[i];d.f=byId.get(d.picker.value);d.mark=null;
 const prev=leader().n;
 if(!split)active=i;
 d.n=linked&&(prev<d.f.frames||split&&i!==active)?limit(d,prev):0;
 if(linked){offset=0;if(i===active)position(other(),d.n)}
 markers(d);details();layout();load(d);
}
function choose(i){
 if(active===i)return;
 const running=playing;stop();coverOff();active=i;if(linked)position(leader(),leader().n);details();layout();if(running)play();
}
function playVideo(d,e){
 if(!d.ready||!d.v.paused||!playing||e!==epoch)return;
 d.v.play().catch(err=>{if(e===epoch&&err.name!=='AbortError'){stop();msg('Playback paused. Press Play to resume.')}});
}
function align(hard=false){
 const d=leader(),t=other(),want=order(t,d.n);
 const run=split&&linked&&playing&&want>=0&&want<t.f.frames-1;
 const next=limit(t,want);if(!linked)return;
 t.n=next;
 if(!run){if(!t.v.paused)t.v.pause();if(t.ready&&(hard||split)&&!t.v.seeking&&Math.abs(t.v.currentTime-next/fps)>.03)position(t,next);return}
 if(!t.ready)return;
 const lag=(d.v.currentTime+(t.i===1?offset:-offset)/fps)-t.v.currentTime;
 if(!t.v.seeking&&Math.abs(lag)>(hard?.031:.115))position(t,next);
 t.v.playbackRate=Math.abs(lag)>.018?1+Math.max(-.12,Math.min(.12,lag*2.8)):1;
 if(d.v.readyState>=3&&!d.v.seeking||hard)playVideo(t,epoch);
 else if(d.v.readyState<3&&!t.v.paused)t.v.pause();
}
function run(e){if(!playing||epoch!==e)return;playVideo(leader(),e);align(true)}
function play(){
 mix.unlock();
 coverOff();const d=leader();if(d.failed){load(d,true);return}
 if(d.n>=d.f.frames-1)seek(loop&&part>=0?patches[part].i:0);
 playing=true;$('play').textContent='Pause';run(++epoch);
}
function toggle(){if(playing){stop();position(leader(),leader().n);if(linked)position(other(),order(other(),leader().n));draw()}else play()}
function tick(){
 mix.sync();
 const d=leader();
 if(playing&&d.ready&&!d.v.seeking){
  let f=Math.floor(d.v.currentTime*fps+.001);
  if(loop&&part>=0&&f>=patches[part].o)seek(patches[part].i);
  else{d.n=limit(d,f);align();draw()}
 }
 requestAnimationFrame(tick)
}
for(const d of decks){
 d.picker.onchange=()=>change(d.i);$('tab'+d.i).onclick=()=>choose(d.i);
 d.range.oninput=()=>seek(+d.range.value,true,d);
 $('view'+d.i).onclick=()=>{if(d.i===active)toggle();else choose(d.i)};
 d.v.onended=()=>{if(d!==leader())return;if(!loop&&split&&linked&&order(other(),d.f.frames)<other().f.frames){choose(other().i);return}if(loop&&part>=0){seek(patches[part].i);play()}else{stop();d.n=d.f.frames-1;draw()}};
 markers(d);load(d);
}
$('play').onclick=$('big').onclick=toggle;
$('compare').onclick=()=>{coverOff();split=!split;layout();if(!split)other().v.pause();align(true)};
$('back').onclick=()=>seek(leader().n-1,true);$('step').onclick=()=>seek(leader().n+1,true);
$('sync').onclick=()=>{stop();coverOff();if(linked)position(other(),other().n);linked=!linked;offset=decks[1].n-decks[0].n;layout()};
$('reset').onclick=()=>{stop();linked=true;offset=0;seek(0);layout()};
$('loop').onclick=()=>pressed('loop',loop=!loop);
$('cc').onclick=()=>{pressed('cc',cc=!cc);draw()};
$('prev').onclick=()=>seek(patches[Math.max(0,part-1)].i);
$('next').onclick=()=>seek(patches[Math.min(patches.length-1,part+1)].i);
$('patch').onchange=()=>seek(patches[+$('patch').value].i);
$('full').onclick=()=>{const e=$('theater');if(document.fullscreenElement)document.exitFullscreen();else if(e.requestFullscreen)e.requestFullscreen().catch(()=>leader().v.webkitEnterFullscreen?.());else if(leader().v.webkitEnterFullscreen)leader().v.webkitEnterFullscreen();else msg('Use landscape mode for a larger view.')};
$('share').onclick=async()=>{
 const p=new URLSearchParams({a:decks[0].f.id,b:decks[1].f.id,active:leader().key,mode:split?'split':'solo',af:decks[0].n,bf:decks[1].n,link:linked?1:0});
 p.set('mix',mix.current);
 const link=new URL('?'+p,location.href).href;history.replaceState(null,'',link);
 try{await navigator.clipboard.writeText(link);msg('Copied the link to these cuts and positions.')}catch{msg('The address bar now links to these cuts and positions.')}
};
document.addEventListener('keydown',e=>{
 if(e.altKey||e.ctrlKey||e.metaKey||['SELECT','INPUT','SUMMARY'].includes(e.target.tagName))return;
 if(e.key==='ArrowRight')$('step').click();else if(e.key==='ArrowLeft')$('back').click();else if(e.key===' '&&e.target.tagName!=='BUTTON')toggle();
 else if(e.key.toLowerCase()==='a')choose(0);else if(e.key.toLowerCase()==='b')choose(1);else return;e.preventDefault()
});
document.addEventListener('visibilitychange',()=>{if(document.hidden&&playing)toggle()});
$('take').onclick=()=>location.href='./?source='+leader().f.id+'&f='+leader().n+'&mix='+mix.current;
if(location.search)coverOff();
details();layout();tick();
