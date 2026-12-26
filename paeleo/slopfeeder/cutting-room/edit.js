'use strict';
const $=id=>document.getElementById(id),fps=24,pad=n=>String(n).padStart(2,'0'),time=n=>[Math.floor(n/1440),Math.floor(n/24)%60,n%24].map(pad).join(':'),len=c=>c.end-c.start,by=new Map(films.map(x=>[x.id,x])),params=new URLSearchParams(location.search);
const groups={passenger:'New · Passenger',wake:'Wake',signal:'Signal',undertow:'Undertow','26':'The Bucket Bet','14':'Ritual of the Ash and Silt','06':'Go Home and Be Free',worlds:'3D films',early:'Early edits',reels:'Studies'};
const make=(tag,text,cls)=>{let e=document.createElement(tag);if(text)e.textContent=text;if(cls)e.className=cls;return e};
const clamp=(n,a,b)=>Math.max(a,Math.min(n,b));
const parts=id=>streams[id]||[[by.get(id).file,by.get(id).bytes]];
const key='slopfeeder.cut.1',blank=()=>({name:'My cut',clips:[],ratio:'cinema'});
let project=blank(),historyStack=[],future=[],selected=-1,notice,focusFrame=0;
try{const p=JSON.parse(localStorage.getItem(key));if(p?.clips?.every(c=>by.has(c.id)))project=p}catch{}
const clips=()=>project.clips,total=()=>clips().reduce((a,c)=>a+len(c),0),sel=()=>clips()[selected];
const startFilm=by.get(params.get('source'))||by.get('passenger');
let film=startFilm,first=clamp(Math.floor(+params.get('f'))||0,0,film.frames-1),end=film.id==='signal'&&!first?168:film.frames,frame=first;
let monitor=$('monitor'),spare=$('spare'),run=0,mode='',playingIndex=-1,loading=false,changing=false,voicePlayer=null,ctx,recording=false;
function message(s){clearTimeout(notice);$('note').textContent=s;$('note').hidden=false;notice=setTimeout(()=>$('note').hidden=true,3400)}
function save(){try{localStorage.setItem(key,JSON.stringify(project));$('saving').textContent='Saved locally'}catch{$('saving').textContent='Save failed';message('Storage unavailable. Save a project file before leaving.')}}
function keep(){historyStack.push(structuredClone(project));if(historyStack.length>60)historyStack.shift();future.length=0}
function undo(back=true){
 const a=back?historyStack:future,b=back?future:historyStack;if(!a.length)return;
 stop();b.push(project);project={...a.pop(),mix:project.mix};save();newRange();paint();
}
for(const g of ['passenger','wake','signal','undertow','26','14','06','worlds','early','reels']){
 const group=make('optgroup');const rows=films.filter(f=>f.group===g);
 group.label=groups[g]+' · '+rows.length;
 for(const f of rows)group.append(new Option((f.passname?f.title.split(' · ').reverse().join(' · '):f.title)+'  /  '+time(Math.round(f.frames/24)*24).slice(0,-3),f.id));
 $('select').append(group)
}
function scenes(f){
 if(f.group==='passenger')return passengerCut;
 if(f.group==='wake')return wakeCut;
 if(f.group==='signal')return signalCut;
 if(f.group==='undertow')return patches.map(x=>[x.conform[0].frame_in,x.conform.at(-1).frame_out,x.name]);
 let items=f.cues?.length?[...f.cues]:[];
 if(items.length&&items[0][0]>0)items.unshift([0,'Opening']);
 if(!items.length){let step=Math.max(48,Math.ceil(f.frames/10));for(let t=0;t<f.frames;t+=step)items.push([t,'Range '+(items.length+1)])}
 return items.filter(([a])=>a<f.frames).map(([a,name],i)=>[a,Math.min(items[i+1]?.[0]||f.frames,f.frames),name]);
}
function title(c){
 const f=by.get(c.id);
 return c.label||scenes(f).find(([a,b])=>a===c.start&&b===c.end)?.[2]||(f.passname?f.title.split(' · ').reverse().join(' · '):f.title)
}
function photo(el,f,n){
 if(['passenger','wake','signal'].includes(f.id)){
  const m=clamp(Math.floor(n*240/f.frames),0,239);
  el.style.backgroundImage='url('+f.id+'-frames.webp?v=5)';el.style.backgroundSize='2400% 1000%';
  el.style.backgroundPosition=(m%24/23*100)+'% '+(Math.floor(m/24)/9*100)+'%';return
 }
 let i=films.indexOf(f),j=clamp(Math.floor(n*24/f.frames),0,23);
 el.style.backgroundImage='url(reel'+Math.floor(i/12)+'.webp)';
 el.style.backgroundPosition=(j/23*100)+'% '+((i%12)/11*100)+'%';
}
let lo=0,hi=film.frames,pointer=-1;
function windowAt(zoom,center=(first+end)/2) {
 const span=zoom?Math.min(film.frames,Math.max(96,Math.ceil((end-first)*1.6))):film.frames;
 lo=clamp(Math.floor(center-span/2),0,film.frames-span);hi=lo+span;
 $('zoom').textContent=span<film.frames?'Zoom out':'Zoom in';
 $('zoom').classList.toggle('on',span<film.frames);
 strip();marks()
}
$('zoom').onclick=()=>{
 if(hi-lo<film.frames)windowAt(false);
 else if((end-first)/film.frames<.58)windowAt(true);
 else{
  const span=Math.min(240,film.frames);
  lo=clamp(frame-Math.floor(span/2),0,film.frames-span);hi=lo+span;$('zoom').textContent='Zoom out';$('zoom').classList.add('on');strip();marks()
 }
};
function strip(){
 drawWave();
 const count=matchMedia('(max-width:600px)').matches?6:10;
 $('pictures').replaceChildren(...Array.from({length:count},(_,j)=>{let cell=make('b'),e=make('i'),n=lo+(j+.5)*(hi-lo)/count;cell.append(e);photo(e,film,n);
 if(hi-lo<film.frames&&!['wake','passenger'].includes(film.id)){
  if(film.id==='signal'){
   let m=Math.min(239,Math.floor(n*240/film.frames));e.style.backgroundImage='url(signal-frames.webp)';e.style.backgroundSize='2400% 1000%';e.style.backgroundPosition=(m%24/23*100)+'% '+(Math.floor(m/24)/9*100)+'%'
  }else{cell.className='tick';cell.append(make('small',time(Math.floor(lo+j*(hi-lo)/count)).slice(3)))}
 }
 return cell}));
}
addEventListener('resize',strip);
const swReady=(async()=>{
 try{
  if(!navigator.serviceWorker)return false;
  const sw=navigator.serviceWorker;
  await sw.register('stream-worker.js',{scope:'./',updateViaCache:'none'});
  await sw.ready;
  if(!sw.controller)await Promise.race([new Promise(r=>sw.addEventListener('controllerchange',r,{once:true})),new Promise(r=>setTimeout(r,2500))]);
  return !!sw.controller
 }catch{return false}
})();
let cached={};
async function sourceUrl(f,force=false){
 if(!streams[f.id])return f.file;
 if(!force&&await Promise.race([swReady,new Promise(r=>setTimeout(()=>r(false),6200))]))return 'watch/'+(f.id==='passenger'?'passenger5':f.id)+'.mp4';
 if(cached.id===f.id)return cached.promise;
 const prev=cached;
 cached={id:f.id,promise:(async()=>{
  const data=[];for(const [file,size] of parts(f.id)){const r=await fetch(file);if(!r.ok)throw Error('Missing source');const b=await r.blob();if(b.size!==size)throw Error('Short file');data.push(b)}
  return URL.createObjectURL(new Blob(data,{type:'video/mp4'}))
 })()};
 prev.promise?.then(url=>URL.revokeObjectURL(url)).catch(()=>{});
 try{return await cached.promise}catch(e){if(cached.id===f.id)cached={};throw e}
}
const precise=n=>(n+.18)/24;
function prepare(v,f,n,force=false){
 v.wanted=n;
 if(v.file===f.id&&!v.error&&!force&&v.pending){
  if(v.readyState&&Math.abs(v.currentTime-precise(n))>(v.paused ? .01 : .065))v.currentTime=precise(n);
  return v.pending
 }
 v.cancelLoad?.();v.file=f.id;v.pause();let id=v.seq=(v.seq||0)+1;
 v.pending=(async()=>{
  let url=await sourceUrl(f,force);
  if(id!==v.seq)return;
  try{
   await new Promise((resolve,reject)=>{
    v.cancelLoad=resolve;
    v.onloadedmetadata=()=>{v.currentTime=precise(v.wanted)};
    v.onloadeddata=()=>{if(v.paused&&Math.abs(v.currentTime-precise(v.wanted))>.018)v.currentTime=precise(v.wanted);resolve()};v.onerror=()=>reject(Error('Video load failed'));
    v.src=url;v.load()
   })
  }catch(e){if(v.seq!==id)return;if(!force&&streams[f.id])return prepare(v,f,v.wanted,true);v.file=null;throw e}
 })();
 return v.pending
}
function draw(){
 if((frame<lo||frame>=hi)&&!$('rail').hasPointerCapture(pointer)&&hi-lo<film.frames){
  const span=hi-lo;lo=clamp(frame-Math.round(span/2),0,film.frames-span);hi=lo+span;strip();marks();return
 }
 if(cinema){sceneReadout();$('rail').style.setProperty('--position',100*frame/(film.frames-1)+'%')}
 $('compare').href='compare.html?a='+film.id+'&b='+(film.id==='recut'?'source':'recut')+'&active=a&mode=split&af='+frame+'&bf='+frame;
 $('tc').textContent=time(frame);$('cursor').style.left=100*clamp((frame-lo)/Math.max(1,hi-lo-1),0,1)+'%';
 $('rail').setAttribute('aria-valuenow',frame);$('rail').setAttribute('aria-valuetext',time(frame));
 $('split').disabled=!sel()||frame<=sel().start||frame>=sel().end;
}
function marks(){
 const a=100*clamp((first-lo)/(hi-lo),0,1),b=100*clamp((hi-end)/(hi-lo),0,1),s=$('span').style;
 $('left').hidden=first<lo||first>=hi;$('right').hidden=end>hi||end<=lo;
 s.left=a+'%';s.right=b+'%';s.setProperty('--before',(a/100*$('rail').clientWidth+8)+'px');s.setProperty('--after',(b/100*$('rail').clientWidth+8)+'px');
 $('tin').textContent=time(first);$('tout').textContent=time(end-1);$('length').textContent=time(end-first)+' long';
 $('add').textContent=sel()?'Save trim':'+ Add clip';
 $('in').title='First included frame';$('out').title='Last included frame';draw()
}
addEventListener('resize',marks);
function tools(){
 const c=sel();$('edit').hidden=!c;$('empty').hidden=!!clips().length;$('list').hidden=!clips().length;
 $('watch').disabled=!clips().length;$('export').disabled=!clips().length;
 $('count').textContent=clips().length+(clips().length===1?' clip':' clips')+' · '+time(total());
 $('name').textContent=project.name;$('undo').disabled=!historyStack.length;$('redo').disabled=!future.length;
 if(c){
  $('earlier').disabled=selected===0;$('later').disabled=selected===clips().length-1;
  $('gain').value=Math.round(c.gain*100);$('vol').textContent=$('gain').value+'%';
  $('mic').classList.toggle('on',!!c.voice);$('mic').textContent=c.voice?'Voice ✓':'Voice-over';
  $('fit').textContent=c.fill?'Fill frame ✓':'Fit frame';$('fit').classList.toggle('on',!!c.fill)
 }
 marks()
}
function highlight(i,scroll=true){
 for(const [idx,el]of Array.from($('list').children).entries())el.classList.toggle('active',i===idx);
 let card=$('list').children[i];if(!scroll||!card)return;
 const list=$('list'),a=card.getBoundingClientRect(),b=list.getBoundingClientRect();
 if(a.left<b.left||a.right>b.right)list.scrollLeft+=a.left-b.left;
 if(a.top<b.top||a.bottom>b.bottom)list.scrollTop+=a.top-b.top;
}
function paint(){
 mix.show(film.id==='passenger',project.mix);
 $('list').replaceChildren(...clips().map((c,i)=>{
  const row=make('div',null,'clip'),g=make('button','⠿','grip'),btn=make('button',null,'open'),m=make('div',null,'meta'),pic=make('i',null,'shot');
  g.setAttribute('aria-label','Drag clip '+(i+1));g.onpointerdown=e=>drag(e,i);
  photo(pic,by.get(c.id),c.start+len(c)*.44);m.append(make('strong',pad(i+1)+'  '+title(c)),make('span',time(len(c))+(c.voice?' • VO':'')+(!c.gain?' • M':'')));
  btn.append(pic,m);btn.onclick=()=>edit(i);btn.title=by.get(c.id).title+' '+time(c.start)+' – '+time(c.end-1);
  row.append(g,btn);return row
 }));tools();highlight(selected)
}
function stop(){
 mix.stop();
 cropView(null);
 run++;mode='';playingIndex=-1;changing=false;monitor.pause();spare.pause();if(voicePlayer){try{voicePlayer.stop()}catch{}voicePlayer=null}
 $('play').textContent='';$('watch').textContent='Play cut';$('flag').hidden=true;
 monitor.silentClip=false;monitor.muted=false;monitor.volume=1;reveal()
 highlight(selected,false);
}
function hidePoster(){$('big').hidden=true;monitor.removeAttribute('poster')}
function seek(n){
 stop();hidePoster();frame=clamp(Math.round(n),0,film.frames-1);
 monitor.wanted=frame;
 if(monitor.file===film.id&&monitor.readyState>=1){
  if(pointer===-1)monitor.currentTime=precise(frame);
  else if(!queuedSeek)queuedSeek=requestAnimationFrame(flushSeek)
 }
 draw()
}
function bind(f){
 film=f;if(cinema)$('finishTime').textContent='/ '+time(film.frames);mix.show(f.id==='passenger',project.mix);$('select').value=f.id;$('rail').setAttribute('aria-valuemax',f.frames-1);
 $('stage').classList.toggle('tall',f.size[0]/f.size[1]<1.45);

 windowAt(!cinema&&(end-first)/f.frames<.19);
}
async function source(f,a=0,b=f.frames,poster=false){
 stop();if(!poster)hidePoster();first=a;end=b;frame=first;bind(f);tools();
 $('load').textContent='Loading…';loading=true;
 try{await prepare(monitor,f,a);if(f===film){loading=false;$('load').textContent=''}}catch(e){if(f===film){loading=false;$('load').textContent='Load failed · tap to retry'}}
}
function edit(i){
 selected=i;const c=sel();source(by.get(c.id),c.start,c.end);highlight(i);tools()
}
function newRange(){selected=-1;stop();first=frame;end=film.frames;windowAt(false);tools()}
function move(i,j){
 if(i===j||j<0||j>=clips().length)return;
 stop();keep();clips().splice(j,0,clips().splice(i,1)[0]);selected=j;save();paint();edit(j)
}
function drag(e,i){
 e.preventDefault();stop();
 const g=e.currentTarget,row=g.parentNode,area=$('list'),r=row.getBoundingClientRect(),b=area.getBoundingClientRect(),ghost=row.cloneNode(true);
 g.setPointerCapture(e.pointerId);row.classList.add('moving');document.body.append(ghost);ghost.classList.add('drag');
 ghost.style.cssText='width:'+r.width+'px;height:'+r.height+'px;left:'+r.left+'px;top:'+r.top+'px';
 let dest=i,x=e.clientX,y=e.clientY,timer;
 const vertical=matchMedia('(min-width:961px)').matches;
 const update=()=>{
  let v=vertical?y:x,lo=vertical?b.top:b.left,hi=vertical?b.bottom:b.right;
  area[vertical?'scrollTop':'scrollLeft']+=v<lo+22?-9:v>hi-22?9:0;
  ghost.style.transform='translate('+(x-e.clientX)+'px,'+(y-e.clientY)+'px)';
  let min=Infinity;
  [...area.children].forEach((el,j)=>{let q=el.getBoundingClientRect(),d=Math.abs(v-(vertical?q.top+q.height/2:q.left+q.width/2));if(d<min){dest=j;min=d}el.style.boxShadow=''});
  if(dest!==i)area.children[dest].style.boxShadow='inset '+(vertical?'0 '+(dest>i?-4:4)+'px':(dest>i?-4:4)+'px 0')+' 0 var(--gold)';
  timer=requestAnimationFrame(update)
 };
 update();g.onpointermove=o=>{x=o.clientX;y=o.clientY};
 g.onlostpointercapture=g.onpointercancel=g.onpointerup=o=>{
  cancelAnimationFrame(timer);ghost.remove();row.classList.remove('moving');g.onlostpointercapture=g.onpointerup=g.onpointermove=g.onpointercancel=null;
  [...area.children].forEach(el=>el.style.boxShadow='');
  if(o.type==='pointerup'){if(dest===i)edit(i);else move(i,dest)}
 }
}
function add(){
 stop();keep();const c=sel();
 if(c){if(c.start!==first||c.end!==end)delete c.label;if(c.voice)c.voOffset=Math.max(0,(c.voOffset||0)+first-c.start);c.start=first;c.end=end;message('Trim saved')}
 else{clips().push({id:film.id,start:first,end,gain:1});message('Added clip '+clips().length)}
 save();if(c){paint();return}selected=-1;paint();highlight(-1);let list=$('list');list.scrollTop=list.scrollHeight;list.scrollLeft=list.scrollWidth;
}
function modify(fn){stop();keep();fn();save();paint();if(sel())edit(selected)}
function startPassenger(){
 modify(()=>{const at=clips().length;clips().push(...passengerCut.map(([start,end,label])=>({id:'passenger',start,end,label,gain:1})));selected=at});
}
function startWake(){
 modify(()=>{const at=clips().length;clips().push(...wakeCut.map(([start,end,label])=>({id:'wake',start,end,label,gain:1})));selected=at});
}
function startSignal(){
 modify(()=>{const at=clips().length;clips().push(...signalCut.map(([start,end,label])=>({id:'signal',start,end,label,gain:1})));selected=at});
}
$('select').onchange=()=>{selected=-1;source(by.get($('select').value))};
$('undo').onclick=()=>undo();$('redo').onclick=()=>undo(false);
$('start').onclick=startPassenger;$('add').onclick=add;
$('earlier').onclick=()=>move(selected,selected-1);$('later').onclick=()=>move(selected,selected+1);
$('copy').onclick=()=>modify(()=>{clips().splice(selected+1,0,{...sel()});selected++});
$('remove').onclick=()=>modify(()=>{clips().splice(selected,1);selected=Math.min(selected,clips().length-1)});
$('fit').onclick=()=>{stop();keep();sel().fill=!sel().fill;tools();save()};
$('deselect').onclick=newRange;
$('split').onclick=()=>{
 if(!sel()||frame<=sel().start||frame>=sel().end)return;
 modify(()=>{let c=sel(),right={...c,start:frame,voOffset:(c.voOffset||0)+frame-c.start};c.end=frame;delete right.label;delete c.label;clips().splice(selected+1,0,right);selected++})
};
$('gain').oninput=()=>{$('vol').textContent=$('gain').value+'%'};
$('gain').onchange=()=>{stop();keep();sel().gain=+$('gain').value/100;save();paint()};
$('in').onclick=()=>{stop();first=frame;if(end<=first)end=film.frames;marks()};
$('out').onclick=()=>{stop();end=frame+1;if(first>=end)first=0;marks()};
$('jumpIn').onclick=()=>seek(first);$('jumpOut').onclick=()=>seek(end-1);
$('reset').onclick=()=>{stop();first=0;end=film.frames;windowAt(false)};
$('prev').onclick=()=>seek(frame-1);$('next').onclick=()=>seek(frame+1);
$('rail').onpointerdown=e=>{
 if(pointer!==-1||!e.isPrimary||e.button!==0)return;
 e.preventDefault();
 const rail=$('rail'),r=rail.getBoundingClientRect(),span=hi-lo;
 pointer=e.pointerId;rail.setPointerCapture(pointer);
 const left=r.left+(first-lo)*r.width/span,right=r.left+(end-lo)*r.width/span;
 const dl=$('left').hidden?Infinity:Math.abs(e.clientX-left);
 const dr=$('right').hidden?Infinity:Math.abs(e.clientX-right);
 const top=cinema||e.clientY<r.top+31;
 const kind=top||Math.min(dl,dr)>18?'scrub':dl<dr?'left':'right';
 const origin=kind==='left'?first:kind==='right'?end-1:frame;
 const grabbed=kind!=='scrub'||!cinema&&Math.abs(e.clientX-r.left-(frame-lo)*r.width/Math.max(1,span-1))<14&&top;
 rail.dataset.drag=kind;
 const slide=q=>{
  if(q.pointerId!==pointer)return;
  const pos=grabbed?origin+Math.round((q.clientX-e.clientX)*(span-1)/r.width):lo+Math.round((q.clientX-r.left)*(span-1)/r.width);
  const n=q.clientX<=r.left?lo:q.clientX>=r.right?hi-1:clamp(pos,lo,hi-1);
  if(kind==='left'){first=Math.min(end-1,n);seek(first);marks()}
  else if(kind==='right'){end=Math.max(first+1,n+1);seek(end-1);marks()}
  else seek(n)
 };
 rail.onpointermove=slide;
 rail.onpointerup=rail.onpointercancel=rail.onlostpointercapture=q=>{
  if(q.pointerId!==pointer)return;
  if(q.type==='pointerup')slide(q);
  if(queuedSeek){cancelAnimationFrame(queuedSeek);flushSeek()}
  pointer=-1;delete rail.dataset.drag;
  rail.onpointermove=rail.onpointerup=rail.onpointercancel=rail.onlostpointercapture=null;
  draw()
 };
 slide(e)
};
const audioCtx=()=>ctx||(ctx=new AudioContext({sampleRate:48000}));
// Retain existing edits and explicit choices. Fresh sessions open on Ritual.
project.mix=passengerChoice(project.mix);
if(!clips().length&&!project.mixVersion)project.mix='ritual';
project.mixVersion=6;
if(Object.hasOwn(passengerTracks,params.get('mix'))){
 project.mix=params.get('mix');
 const clean=new URL(location.href);clean.searchParams.delete('mix');history.replaceState(history.state,'',clean)
}
const mix=passengerMixer({
 context:audioCtx,choose:id=>{project.mix=id;save();drawWave()},notify:message,
 active:()=>film.id==='passenger'&&monitor.file==='passenger'&&!recording&&mode!=='record'?monitor:null
});
const dbp=new Promise((resolve,reject)=>{
 const req=indexedDB.open('SlopfeederVO',1);
 req.onupgradeneeded=()=>req.result.createObjectStore('takes');req.onsuccess=()=>resolve(req.result);req.onerror=()=>reject(req.error)
});dbp.catch(()=>{});
async function take(id,blob){
 const db=await dbp;return new Promise((res,rej)=>{
  const tx=db.transaction('takes',blob?'readwrite':'readonly'),s=tx.objectStore('takes'),rq=blob?s.put(blob,id):s.get(id);
  tx.oncomplete=()=>res(rq.result);tx.onabort=tx.onerror=()=>rej(Error('Could not access saved take'))
 })
}
async function voice(id,offset=0){
 const blob=await take(id);if(!blob)throw Error('Voice recording missing. Remove it or restore your project file.');
 const a=await new OfflineAudioContext(2,1,48000).decodeAudioData(await blob.arrayBuffer());
 const start=offset*2000,n=Math.max(1,a.length-start);
 const result=new AudioBuffer({numberOfChannels:1,length:n,sampleRate:48000}),dst=result.getChannelData(0);
 let peak=0;for(let c=0;c<a.numberOfChannels;c++){
  const v=a.getChannelData(c);for(let i=0;i<v.length;i++){peak=Math.max(peak,Math.abs(v[i]));if(i>=start)dst[i-start]+=v[i]/a.numberOfChannels}
 }
 const factor=clamp(.84/(peak||1),.65,5);for(let i=0;i<n;i++)dst[i]*=factor;return result
}
function playVO(audio){
 if(voicePlayer){try{voicePlayer.stop()}catch{}voicePlayer=null}
 if(audio){voicePlayer=ctx.createBufferSource();voicePlayer.buffer=audio;voicePlayer.connect(ctx.destination);voicePlayer.start()}
}
function cropView(c){
 const isCut=!!c,ratio=project.ratio==='portrait'?9/16:project.ratio==='wide'?16/9:2.4;
 $('stage').classList.toggle('framed',isCut);
 $('stage').style.setProperty('--ratio',ratio);
 $('stage').style.aspectRatio=isCut?ratio:'';
 $('stage').style.marginInline='auto';
 $('stage').style.maxWidth=isCut?'min(100%, '+(ratio*42)+'svh)':'';
 monitor.style.objectFit=c?.fill?'cover':'contain';
}
function indicator(){
 if(!document.body.classList.contains('rolling'))reveal();
 $('play').textContent=mode?'Ⅱ':'';$('watch').textContent=recording?'■ Stop voice':mode==='cut'?'■ Stop':'Play cut';
 $('flag').hidden=!mode||mode==='source';$('flag').textContent=mode==='cut'?'CUT  '+pad(playingIndex+1)+' / '+pad(clips().length):mode==='record'?'● REC':'RANGE'
}
function finished(){
 const was=mode;stop();if(was==='record')finishRecord();
}
async function playFrom(index,kind='cut',ownRange=null){
 if(kind==='cut'&&sel()&&(first!==sel().start||end!==sel().end)){
  sheet('Unsaved trim');info('Apply the current In and Out points before playing your cut?');
  action('Save trim and play',()=>{close();add();playFrom(index)},'gold','applyPlay');
  action('Discard trim and play',()=>{close();first=sel().start;end=sel().end;marks();playFrom(index)});
  return
 }
 stop();if(kind!=='record'&&(kind==='cut'?clips().some(c=>c.id==='passenger'):film.id==='passenger'))mix.unlock();let token=run;hidePoster();mode=kind;playingIndex=index;indicator();
 if(kind==='cut'&&clips().some(c=>c.voice))audioCtx().resume().catch(()=>{});
 let current=ownRange||clips()[index];
 if(!current)return stop();
 try{
  while(current&&run===token){
   changing=true;
   const f=by.get(current.id);
   const next=kind==='cut'?clips()[index+1]:null;
   const target=monitor.file===current.id?monitor:spare;
   const dub=current.voice?voice(current.voice,current.voOffset):null;
   if(target.file!==current.id||target.readyState<2)$('load').textContent='Loading…';
   await Promise.all([prepare(target,f,current.start),f.id==='passenger'&&kind!=='record'&&current.gain?mix.preload(current.start):null]);
   const audio=await dub;
   if(token!==run)return;
   if(target!==monitor){monitor.pause();monitor.hidden=true;spare.hidden=false;[monitor,spare]=[spare,monitor]}
   frame=current.start;first=current.start;end=current.end;
   if(kind==='cut'){selected=index;playingIndex=index;bind(f);tools();highlight(index)}
   cropView(kind==='cut'?current:null);indicator();$('load').textContent='';loading=false;
   monitor.silentClip=monitor.muted=kind==='record'||current.gain===0;
   monitor.volume=Math.min(1,current.gain*(audio ? .23 : 1));
   playVO(null);
   mix.sync();await monitor.play();if(token!==run)return;
   if(audio)playVO(audio);changing=false;
   if(next&&next.id!==current.id)prepare(spare,by.get(next.id),next.start).catch(()=>{});
   let was=monitor;
   await new Promise(resolve=>{
    function follow(){
     if(token!==run||was.ended||was.error||was.currentTime>=(current.end-.06)/24){resolve();return}
     if(audio&&was.currentTime-current.start/24>audio.duration)was.volume=Math.min(1,current.gain);
     requestAnimationFrame(follow)
    }follow()
   });
   if(token!==run)return;
   if(was.error)throw Error('Source stopped. Retry playback.');
   if(!next){was.pause();frame=current.end-1;was.currentTime=precise(frame);draw();finished();return}
   if(current.id!==next.id||current.end!==next.start)was.pause();
   index++;current=next;
  }
 }catch(e){if(token===run){finished();$('load').textContent='';message(e.message||'Tap play to retry')}}
}
function playSource(){
 if(recording)return;
 if(mode){stop();return}
 if(monitor.error||!monitor.file){source(film,first,end);return}
 if(film.id==='passenger')mix.unlock();hidePoster();const current=run;mode='source';indicator();cropView(null);
 if(frame>=film.frames-1){frame=0;monitor.wanted=0;if(monitor.readyState)monitor.currentTime=0}
 Promise.all([monitor.pending,film.id==='passenger'?mix.preload(frame):null]).then(()=>{if(current===run)return monitor.play()}).catch(e=>{if(run===current){stop();message('Playback paused. Tap to retry.')}})
}
function tick(){
 mix.sync();
 if(mode&&!changing&&monitor.readyState&&!monitor.seeking){
  const n=clamp(Math.floor(monitor.currentTime*24+.001),0,film.frames-1);
  if(n!==frame){frame=n;draw()}
  if(mode==='source'&&monitor.ended)stop()
 }
 requestAnimationFrame(tick)
}
// The same video, audio clock and edit points survive every layout change.
let cinema=false,hideControls,queuedSeek=0,oldWindow,titles,sceneFilm;
function flushSeek(){
 queuedSeek=0;
 if(monitor.file===film.id&&monitor.readyState>=1)monitor.currentTime=precise(frame)
}
function drawWave(){
 const el=$('wave');
 el.hidden=film.id!=='passenger'||typeof waves==='undefined';
 if(el.hidden)return;
 const data=atob(waves[project.mix]||waves.song),w=el.clientWidth,h=el.clientHeight;
 if(!w||!h)return;
 const d=Math.min(devicePixelRatio,3);el.width=w*d;el.height=h*d;
 const g=el.getContext('2d');g.scale(d,d);g.fillStyle='#9cabb6';
 for(let x=0;x<w;x+=2){
  const a=Math.floor(lo+x*(hi-lo)/w),b=Math.min(hi,Math.ceil(lo+(x+2)*(hi-lo)/w));
  let peak=0;
  for(let i=a;i<b;i++)peak=Math.max(peak,data.charCodeAt(i));
  const amp=Math.max(1,Math.round(peak*(h-3)/255));
  g.fillRect(x,Math.round((h-amp)/2),1.5,amp)
 }
 g.fillStyle='#ffcf3e';
 for(const [a] of passengerCut)if(a>lo&&a<hi)g.fillRect(Math.round((a-lo)*w/(hi-lo)),0,1,5)
}
function sceneAt(){
 if(sceneFilm!==film){sceneFilm=film;titles=scenes(film)}
 return Math.max(0,titles.findLastIndex(t=>t[0]<=frame))
}
function sceneReadout(){
 const i=sceneAt(),label=pad(i+1)+' / '+pad(titles.length)+'   '+(titles[i]?.[2]||film.title);
 if($('sceneInfo').textContent!==label)$('sceneInfo').textContent=label;
 $('after').disabled=i>=titles.length-1;$('before').disabled=i===0&&frame===0
}
function changeScene(step){
 const i=sceneAt(),j=step<0&&frame-titles[i][0]>48?i:clamp(i+step,0,titles.length-1);
 const rolling=mode==='source';seek(titles[j][0]);if(rolling)playSource()
}
$('before').onclick=()=>changeScene(-1);$('after').onclick=()=>changeScene(1);
function reveal(){
 clearTimeout(hideControls);document.body.classList.remove('quiet');document.body.classList.toggle('rolling',!!mode);
 if(cinema&&mode)hideControls=setTimeout(()=>{if(mode&&!monitor.paused)document.body.classList.add('quiet');else if(cinema&&mode)reveal()},frame<16?830:3050)
}
function displayCinema(on){
 if(cinema===on)return;
 cinema=on;document.body.classList.toggle('cinema',on);
 const link=new URL(location.href);if(on)link.searchParams.set('watch','1');else link.searchParams.delete('watch');history.replaceState(history.state,'',link);
 if(on){
  oldWindow=[lo,hi,film,selected];lo=0;hi=film.frames;
  $('finishTime').textContent='/ '+time(film.frames);$('backEdit').focus({preventScroll:true})
 }else{
  if(film===oldWindow[2]&&oldWindow[3]===selected)[lo,hi]=oldWindow;else windowAt((end-first)/film.frames<.19);$('expand').focus({preventScroll:true})
 }
 strip();marks();reveal()
}
$('expand').onclick=()=>displayCinema(true);
$('backEdit').onclick=()=>displayCinema(false);
$('source').addEventListener('pointermove',e=>{if(cinema&&e.pointerType==='mouse')reveal()});
$('source').addEventListener('click',e=>{if(cinema&&!$('stage').contains(e.target))reveal()});
$('source').addEventListener('focusin',()=>{if(cinema)reveal()});
$('play').onclick=playSource;
$('stage').onclick=()=>cinema&&mode&&document.body.classList.contains('quiet')?reveal():playSource();

$('watch').onclick=()=>mode==='cut'?stop():playFrom(0);
$('from').onclick=()=>playFrom(selected);
$('audition').onclick=()=>{if(mode==='range')return stop();let v=sel()?.voice; if(v)audioCtx().resume();playFrom(-1,'range',{...sel(),start:first,end,id:film.id,gain:sel()?.gain??1})};
function close(){if($('sheet').open)$('sheet').close()}
function sheet(title){
 stop();close();$('note').hidden=true;$('heading').textContent=title;$('content').replaceChildren();$('close').disabled=false;$('sheet').showModal()
}
function attach(e){$('content').append(e);return e}
function action(text,fn,cls,id){const b=attach(make('button',text,cls));b.onclick=fn;if(id)b.id=id;return b}
function info(text){return attach(make('p',text))}
function link(text,url,name){const a=attach(make('a',text,'btn gold'));a.href=url;a.download=name;return a}
$('close').onclick=close;
$('sheet').oncancel=e=>{if($('close').disabled)e.preventDefault()};
$('moments').onclick=()=>{
 sheet(film.title);
 if(film.id==='passenger')action('Append all 17 scenes to my cut',()=>{close();startPassenger()},'gold');
 else if(film.id==='wake')action('Append all 21 scenes to my cut',()=>{close();startWake()},'gold');
 else if(film.id!=='signal')action('Open Wake',()=>{close();selected=-1;source(by.get('wake'))});
 else action('Append all 16 scenes to my cut',()=>{close();startSignal()},'gold');
 info('Select a range, then tap Add clip.');
 for(const [a,b,name] of scenes(film)){
  const btn=action('',()=>{close();selected=-1;source(film,a,b);highlight(-1)},'scene');
  const photoEl=make('i',null,'shot');photo(photoEl,film,(a+b)/2);let span=make('span',name);span.append(make('small',time(a)+' – '+time(b-1)));btn.append(photoEl,span)
 }
};
let recorder,stream,recordStart;
function finishRecord(){
 if(recorder&&recorder.state!=='inactive')recorder.stop();
 stream?.getTracks().forEach(t=>t.stop());recording=false;clearTimeout(recordStart)
}
async function record(){
 const c=sel();let data=[];
 if(!navigator.mediaDevices?.getUserMedia||!window.MediaRecorder){info('This browser does not provide microphone recording. Import a take instead.');return}
 $('rec').disabled=true;
 try{
  stream=await navigator.mediaDevices.getUserMedia({audio:{echoCancellation:true,noiseSuppression:true,autoGainControl:true}});
  if(!$('sheet').open||c!==sel()){finishRecord();return}
  recorder=new MediaRecorder(stream);
  recorder.ondataavailable=e=>{if(e.data.size)data.push(e.data)};
  recorder.onstop=async()=>{document.body.classList.remove('recording');$('watch').onclick=()=>mode==='cut'?stop():playFrom(0);
   await saveVoice(new Blob(data,{type:recorder.mimeType}),c)};
  await prepare(monitor,film,first);close();recording=true;document.body.classList.add('recording');
  $('watch').onclick=()=>{stop();finishRecord()};
  recorder.start();playFrom(-1,'record',{id:c.id,start:c.start,end:c.end,gain:0});
  $('watch').textContent='■ Stop voice'
 }catch(e){finishRecord();info('Microphone unavailable. Allow access or import a take below.');if($('rec'))$('rec').disabled=false}
}
async function saveVoice(blob,c){
 try{
  if(!blob.size)throw Error('Empty take');
  const id=crypto.randomUUID();await take(id,blob);const track=await voice(id);
  if(track.duration<.15)throw Error('Too short');
  keep();c.voice=id;c.voOffset=0;paint();save();message('Voice-over saved. Play range to review.')
 }catch(e){message('Could not save this take. Try a longer recording or another audio file.')}
}
$('mic').onclick=()=>{
 const c=sel();first=c.start;end=c.end;marks();sheet('Clip '+(selected+1)+' · Voice-over');
 info('Record from the first frame of this clip. Playback is muted while recording. The film audio dips under your voice during preview and export.');
 if(c.voice){action('Play with voice-over',()=>{close();$('audition').click()});action('Remove take',()=>{close();modify(()=>{delete c.voice;delete c.voOffset})})}
 action(c.voice?'Record a new take':'Record voice',record,'','rec');
 const input=attach(make('input'));input.type='file';input.accept='audio/*';input.id='voFile';input.hidden=true;
 input.onchange=async()=>{if(input.files.length){close();await saveVoice(input.files[0],c)}};
 action('Import audio take',()=>input.click());
};
const filename=()=>project.name.replace(/[^a-z0-9_ -]/gi,'').trim().replace(/ +/g,'-')||'Slopfeeder';
function asData(blob){return new Promise((res,rej)=>{let r=new FileReader();r.onload=()=>res(r.result);r.onerror=rej;r.readAsDataURL(blob)})}
async function backup(){
 const obj={version:1,project:structuredClone(project),takes:{}};
 for(const c of project.clips)if(c.voice&&!obj.takes[c.voice])obj.takes[c.voice]=await asData(await take(c.voice));
 const url=URL.createObjectURL(new Blob([JSON.stringify(obj)],{type:'application/json'}));
 link('Download project file',url,filename()+'.json').click()
}
async function restore(file){
 try{
  const {project:p,takes}=JSON.parse(await file.text());
  if(!Array.isArray(p.clips)||typeof p.name!=='string'||!['wide','portrait','cinema'].includes(p.ratio))throw Error();
  let keys=new Map();
  for(const c of p.clips){
   if(!by.has(c.id)||![c.start,c.end].every(Number.isSafeInteger)||c.start<0||c.end>by.get(c.id).frames||len(c)<=0||!Number.isFinite(c.gain)||c.gain<0||c.gain>1.25)throw Error();
   if(c.voice){
    if(!keys.has(c.voice)){
     const raw=takes[c.voice];if(typeof raw!=='string'||!raw.startsWith('data:audio/'))throw Error();
     const blob=await (await fetch(raw)).blob(),id=crypto.randomUUID();await take(id,blob);await voice(id);keys.set(c.voice,id)
    }
    c.voice=keys.get(c.voice);c.voOffset=clamp(Math.round(+c.voOffset)||0,0,20000)
   }
  }
  close();keep();p.mix=passengerChoice(p.mix);p.mixVersion=6;project=p;selected=p.clips.length?0:-1;save();paint();if(sel())edit(0)
 }catch{info('Could not read this project. Your current edit is unchanged.')}
}
$('file').onclick=()=>{
 sheet('Project');
 const name=attach(make('input'));name.maxLength=42;name.value=project.name;name.setAttribute('aria-label','Project name');
 name.onchange=()=>{keep();project.name=name.value.trim()||'My cut';paint();save()};
 info('Your edit and takes are saved in this browser. Download a project to back them up or move them to another device.');
 action('Save project with takes',backup);
 const input=attach(make('input'));input.type='file';input.accept='.json,application/json';input.hidden=true;input.onchange=()=>{if(input.files.length)restore(input.files[0])};
 action('Open project file',()=>input.click());action('Append Passenger · 17 scenes',()=>{close();startPassenger()});action('Append Wake · 21 scenes',()=>{close();startWake()});action('Append Signal · 16 scenes',()=>{close();startSignal()});
 action('New empty cut',()=>{close();keep();project={...blank(),mix:project.mix};selected=-1;paint();save();source(by.get('passenger'))});
 info('Times are minutes, seconds and frames at 24 fps. Both In and Out include the displayed frame. Use the grip to drag clips, or select a clip and use the arrows. Save trim commits a range change.');
};
let exportUrl='';
$('export').onclick=()=>{
 if(!clips().length)return;
 if(sel()&&(first!==sel().start||end!==sel().end)){
  sheet('Unsaved trim');info('Apply the current In and Out points before exporting?');
  action('Save trim and export',()=>{add();$('export').click()},'gold');
  action('Use saved cut',()=>{first=sel().start;end=sel().end;marks();$('export').click()});return
 }
 sheet('Export film');
 if(exportUrl)URL.revokeObjectURL(exportUrl);
 info(clips().length+' clips · '+time(total())+' · 24 FPS');
 if(clips().some(c=>c.id==='passenger'))info('Passenger soundtrack · '+passengerTracks[project.mix]);
 const aspect=attach(make('select'));aspect.id='format';aspect.setAttribute('aria-label','Export shape');
 for(const [k,t] of [['cinema','Cinema · 1152 × 480'],['wide','Landscape · 1280 × 720'],['portrait','Portrait · 720 × 1280']])aspect.add(new Option(t,k));
 aspect.value=project.ratio;aspect.onchange=()=>{project.ratio=aspect.value;save()};
 info('Keep this tab open. The movie renders on your device. Clips fit inside the frame unless you choose Fill frame. MP4 where supported, otherwise WebM.');
 action('Render film',()=>renderMovie(false),'gold','render');
 action('Half-size draft',()=>renderMovie(true),'','draft')
};
async function renderMovie(quick){
 const ac=new AbortController();let wake;
 $('content').replaceChildren();$('close').disabled=true;
 const status=info('Starting encoder…'),progress=attach(make('progress'));progress.max=total();progress.value=0;
 const stopButton=action('Cancel',()=>{ac.abort();stopButton.disabled=true;status.textContent='Canceling…'});
 try{
  try{wake=await navigator.wakeLock?.request('screen')}catch{}
  const unchanged=!quick&&project.ratio==='cinema'&&total()===3933&&clips().every((c,i)=>c.id==='passenger'&&c.start===(i?clips()[i-1].end:0)&&c.gain===1&&!c.fill&&!c.voice);
  let blob;
  if(unchanged){
   status.textContent='Copying full quality film…';
   mix.release();
   const engine=await import('./master.js?v=6');
   blob=await engine.master(parts('passenger'),project.mix,ac.signal,n=>{
    if(!ac.signal.aborted){progress.value=n*3933;status.textContent='Copying film · '+Math.round(n*100)+'%'}
   })
  }else{
  const engine=await import('./engine.js?v=5');
  const original=project.mix!=='song'&&clips().some(c=>c.id==='passenger'&&c.gain)?mix.copy:null;
  blob=await engine.render(clips(),parts,ac.signal,(n,max,j)=>{
   if(!ac.signal.aborted){progress.value=n;status.textContent=n===max?'Finishing file…':'Clip '+(j+1)+' of '+clips().length+' · '+Math.floor(n*100/max)+'%'}
  },voice,project.ratio,quick,original);
  }
  ac.signal.throwIfAborted();$('content').replaceChildren();
  const ext=blob.type==='video/mp4'?'mp4':'webm',name=filename()+(unchanged?'-'+project.mix:'')+(quick?'-draft':'')+'.'+ext;
  const url=exportUrl=URL.createObjectURL(blob);
  $('heading').textContent='Your film is ready';
  const video=attach(make('video'));video.controls=true;video.playsInline=true;video.preload='none';video.src=url;
  info(name+' · '+(blob.size/1e6).toFixed(1)+' MB · '+time(total()));
  link('Download '+ext.toUpperCase(),url,name).id='download';
  const file=new File([blob],name,{type:blob.type});
  if(navigator.canShare?.({files:[file]}))action('Share or save to phone',async()=>{try{await navigator.share({files:[file],title:project.name})}catch(e){if(e.name!=='AbortError')info('Use the download link to save the movie.')}});
 }catch(e){
  if(ac.signal.aborted){close();message('Export canceled')}
  else{console.error(e);status.textContent='Export stopped. '+e.message;stopButton.remove();info('Your edit is saved. Try a smaller draft or open your project in the latest Chrome or Safari.');action('Try half-size draft',()=>renderMovie(true))}
 }finally{$('close').disabled=false;wake?.release().catch(()=>{})}
}
$('sheet').onclose=()=>{
 const video=$('content').querySelector('video');
 if(video){video.pause();video.removeAttribute('src');video.load();$('content').replaceChildren()}
 if(exportUrl){URL.revokeObjectURL(exportUrl);exportUrl=''}
};
document.addEventListener('visibilitychange',()=>{if(document.hidden){if(recording)finishRecord();stop()}});
document.addEventListener('keydown',e=>{
 if(recording||$('sheet').open||/INPUT|SELECT/.test(e.target.tagName))return;
 if(cinema&&e.key==='Escape')displayCinema(false);else if(cinema&& !['ArrowLeft','ArrowRight',' '].includes(e.key))return;else if(e.key==='ArrowRight')seek(frame+1);else if(e.key==='ArrowLeft')seek(frame-1);
 else if(e.key===' '&&e.target.tagName!=='BUTTON')playSource();
 else if(e.key.toLowerCase()==='i')$('in').click();else if(e.key.toLowerCase()==='o')$('out').click();
 else if(e.key.toLowerCase()==='z'&&(e.ctrlKey||e.metaKey))undo(!e.shiftKey);else return;e.preventDefault()
});
$('compare').onclick=e=>{const url=new URL(e.currentTarget.href);url.searchParams.set('mix',mix.current);url.searchParams.set('af',frame);url.searchParams.set('bf',frame);e.currentTarget.href=url.href};
paint();save();source(film,first,end,film.id==='passenger'&&!first);if(params.has('watch'))displayCinema(true);tick();
