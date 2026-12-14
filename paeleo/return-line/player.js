'use strict';
const byId=id=>document.getElementById(id),svg=id=>'<svg aria-hidden="true"><use href="#'+id+'"/></svg>';
const film=k=>films.find(f=>f.k===k),pad=x=>String(x).padStart(2,'0'),time=(s,up=false)=>{const a=up?Math.round(s):Math.floor(s);return pad(Math.floor(a/60))+':'+pad(a%60)};
const label=k=>k==='e00'?'Opening':k==='study'?'Study':k[0]==='e'?'Episode '+k.slice(1):'Cut 0'+(films.indexOf(film(k))+1);
const theater=byId('theater'),comparison=byId('comparison'),v=byId('video'),series=films.slice(4),short=!!window.portableData,poster=k=>short?portableData.posters[k]:'posters/'+k+'.jpg';
let mediaZip=null,mediaURL,active,trackUrl,fromMap=false,compactURL,playerNote,playerZip,returnHash='',auto=byId('auto');
const link=(k,t=0)=>k+(t?'@'+t:'');
function bytes(data,type){let pieces=[];for(let n=0;n<data.length;n+=262144){let s=atob(data.slice(n,n+262144)),part=new Uint8Array(s.length);for(let i=0;i<s.length;i++)part[i]=s.charCodeAt(i);pieces.push(part)}return URL.createObjectURL(new Blob(pieces,{type}))}
function src(k){if(!short)return 'media/'+k+'.mp4';if(mediaZip){const [offset,n]=portableData.ranges[k];mediaURL=URL.createObjectURL(mediaZip.slice(offset,offset+n,'video/mp4'));return mediaURL}if(k!=='hard')return '';if(!compactURL)compactURL=bytes(portableData.video,'video/mp4');return compactURL}
function render(name,list){
 byId(name).innerHTML=list.map(f=>'<button class="film" data-open="'+f.k+'"><span class="pic"><img loading="lazy" width="480" height="360" src="'+poster(f.k)+'" alt=""><b>'+svg('play')+'</b></span><span class="copy"><span class="meta"><span>'+label(f.k)+'</span><span>'+time(f.d,true)+'</span></span><h3>'+f.title+'</h3>'+(name==='episodes'?'':'<p>'+f.desc+'</p>')+'</span></button>').join('')
}
render('edits',films.slice(0,3));render('episodes',series.slice(1));render('bonus',[films[4],films[3]]);
let filter=byId('filter');filter.oninput=()=>{let q=filter.value.trim().toLowerCase(),total=0;document.querySelectorAll('#episodes button').forEach(el=>{let f=film(el.dataset.open);el.hidden=![f.title,f.desc,label(f.k),String(+f.k.slice(1))].some(s=>(' '+s.toLowerCase()).includes(' '+q));if(!el.hidden)total++});byId('empty').hidden=total>0};
byId('clear').onclick=()=>{filter.value='';filter.oninput();filter.focus()};
function locationSet(hash){try{history.replaceState(null,'',location.href.split('#')[0]+hash)}catch{}}
function showmap(mode='hard'){
 let ix={original:5,timing:6,hard:7}[mode],rows=patches.filter(a=>a[ix]!=null).sort((a,b)=>a[ix]-b[ix]);
 document.querySelectorAll('[data-mode]').forEach(el=>el.setAttribute('aria-pressed',el.dataset.mode===mode));
 byId('compareRows').innerHTML=table(rows);comparison.showModal();comparison.scrollTop=0
}
function cell(k,t){return t==null?'<span>—</span>':'<button data-open="'+k+'" data-time="'+t+'" title="'+film(k).title+' · '+time(t)+'" aria-label="'+film(k).title+' at '+time(t)+'">'+time(t)+'</button>'}
function table(rows){return '<div class="match head"><span>Source film</span><span>Hard</span><span>Test</span><span>Original</span></div>'+rows.map(([id,k,loc,start,d,full,test,hard,offset])=>{let move=offset||0;return '<div class="match"><button data-open="'+k+'" data-time="'+(start+move)+'"><small>'+label(k)+' · '+time(start+move)+'</small>'+loc+'</button>'+cell('hard',hard)+cell('timing',test==null?null:test+move)+cell('original',full+move)+'</div>'}).join('')}
byId('compare').onclick=()=>showmap();
function restore(){releaseFilm(v);v.pause();v.removeAttribute('src');v.replaceChildren();v.load();for(let url of [trackUrl,playerNote,playerZip,mediaURL])if(url)URL.revokeObjectURL(url);trackUrl=playerNote=playerZip=null}
function show(k,t=0,start=false,chain=false){
 const f=film(k);if(!f)return;
 if(!theater.open){returnHash=['#series','#cuts','#extras','#about','#top'].includes(location.hash)?location.hash:'';fromMap=comparison.open}
 restore();active=f;let number=series.indexOf(f),isEP=number>=0;auto.checked=chain;byId('flabel').textContent=label(k)+'  /  '+time(f.d,true)+'  •  DRUID HILL';byId('ftitle').textContent=f.title;byId('fdesc').textContent=f.desc;
 byId('cross').open=false;const rows=patches.filter(a=>isEP?a[1]===k:k==='hard'?a[7]!=null:k==='timing'?a[6]!=null:k==='original');
 let rIndex=isEP?3:k==='hard'?7:k==='timing'?6:5;
 byId('cross').hidden=!rows.length;byId('crosslabel').textContent='Scene links · '+rows.length;byId('refs').innerHTML=table(rows.sort((a,b)=>a[rIndex]-b[rIndex]));
 const source=src(k),save=byId('save');byId('lost').hidden=true;
 v.poster=poster(k);v.className=isEP||k==='study'?'square':'';v.controls=!!source;
 const edition=byId('edition');edition.hidden=short||k==='hard';edition.href='editions/'+(k==='timing'?'original':k)+'.html';edition.textContent=isEP?'Episode edition':k==='study'?'Field guide':'Screening room';
 byId('share').hidden=short||location.protocol==='file:';byId('share').textContent='Copy link';
 byId('book').href=short?(playerNote=URL.createObjectURL(new Blob([portableData.notes[k]],{type:'text/html;charset=UTF-8'}))):'notes/'+k+'.html';
 const zip=byId('zip');zip.href=short?(playerZip=bytes(portableData.zips[k],'application/zip')):'notes/'+k+'.zip';zip.download='Return-Line-'+k+'-notes.zip';zip.textContent=isEP||k==='study'?'Cut book ↓':'Edit maps ↓';
 byId('prev').disabled=number<=0;byId('next').disabled=number===series.length-1;document.querySelector('.sequence').hidden=!isEP;auto.parentNode.hidden=short&&!mediaZip;
 if(source){
  save.href=source;save.download='Return-Line-'+k+'.mp4';save.removeAttribute('target');save.innerHTML=svg('down')+'MP4 · '+f.size+' MB';
  save.onclick=e=>downloadFilm(e,k);
  save.removeAttribute('data-loading');
  attachFilm(v,k,url=>{
   v.src=url;
   if(url.startsWith('blob:'))save.href=url;
   if(t>0)v.currentTime=t;
   if(start)v.play().catch(()=>{});
  });
  if(subs[k]){let track=document.createElement('track');track.kind='captions';track.srclang='en';track.label=k==='study'?'English · scene cues':'English · sound';track.src=trackUrl=URL.createObjectURL(new Blob([subs[k]],{type:'text/vtt'}));v.appendChild(track)}
 }else{
  save.href=portableData.originals[k];save.removeAttribute('download');save.target='_blank';save.rel='noopener';save.textContent='Open full film';
  byId('lost').innerHTML='This pocket guide includes the hard cut. Open the full film in your account'+(t?' and seek to <b>'+time(t)+'</b>':'')+', or play it inside the complete site.';byId('lost').hidden=false;
 }
 if(!theater.open)theater.showModal();theater.scrollTop=0;locationSet('#'+link(k,t));

}
v.onerror=()=>{if(active&&v.hasAttribute('src')&&v.error){byId('lost').hidden=false;byId('lost').textContent='Playback failed. Use the MP4 download below or reload this page.'}};
v.onended=()=>{let n=series.indexOf(active);if(n>=0&&auto.checked&&series[n+1])show(series[n+1].k,0,true,true)};
theater.onclose=()=>{restore();active=null;locationSet(returnHash);if(fromMap)comparison.focus()};
byId('prev').onclick=()=>show(series[series.indexOf(active)-1].k,0,true,auto.checked);byId('next').onclick=()=>show(series[series.indexOf(active)+1].k,0,true,auto.checked);
byId('marathon').onclick=()=>show('e00',0,true,true);
byId('share').onclick=async()=>{let url=location.href.split('#')[0]+'#'+link(active.k,Math.floor(v.currentTime||0));try{await navigator.clipboard.writeText(url);byId('share').textContent='Copied ✓'}catch{prompt('Film link',url)}};
document.addEventListener('click',e=>{const el=e.target.closest('button');if(!el)return;if(el.dataset.open)show(el.dataset.open,Number(el.dataset.time)||0,true);if(el.dataset.mode)showmap(el.dataset.mode);if(el.classList.contains('close'))el.closest('dialog').close()});
for(const dia of [comparison,theater])dia.addEventListener('click',e=>{if(e.target===dia){let r=dia.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)dia.close()}});
function go(){let [k,t]=location.hash.slice(1).split('@');if(film(k))show(k,Math.min(film(k).d-.1,Math.max(0,Number(t)||0)),false)}
if(short){
 let portal=byId('portable');
 portal.innerHTML='<b>Pocket edition</b> · The hard cut plays here. The other 24 films open in your account. For offline playback, select the complete site ZIP. <label class="plain" style="margin-top:10px;cursor:pointer;max-width:270px">Load complete ZIP<input type="file" id="bundle" accept=".zip,application/zip" style="position:absolute;opacity:0;width:1px"></label><span role="status" id="zipstatus"></span>';
 byId('marathon').textContent='Series opening';
 byId('bundle').onchange=async e=>{
 const zip=e.target.files[0];if(!zip)return;
 let ok=zip.size===portableData.size;
 if(ok)for(let [off,len] of Object.values(portableData.ranges))if((await zip.slice(off+4,off+8).text())!=='ftyp'){ok=false;break}
 if(!ok){byId('zipstatus').textContent='Select the matching PAELEO-Return-Line.zip package.';return}
 mediaZip=zip;portal.textContent='Complete collection loaded · All 25 films are available in this tab.';byId('marathon').innerHTML=svg('play')+'Play series';
 }
}
window.addEventListener('hashchange',go);go();
