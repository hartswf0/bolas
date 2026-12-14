(() => {
 const base=new URL('.',document.currentScript.src),sw=navigator.serviceWorker;
 const controlled=()=>sw?.controller?.scriptURL===new URL('stream.js',base).href;
 const boot=async()=>{
  if(!sw)return false;
  try{
   await sw.register(new URL('stream.js',base),{scope:base.href});
   if(!controlled())await new Promise(resolve=>{
    sw.addEventListener('controllerchange',resolve,{once:true});setTimeout(resolve,3500)
   });
  }catch{}
  return controlled()
 };
 const ready=boot();
 const objects=new WeakMap();
 async function assemble(k,signal){
  const [n,size,id]=self.reels[k],out=[];
  for(let i=0;i*size<n;i++){
   const response=await fetch(new URL('media/'+k+'-'+id+'-'+i+'.bin',base),{signal});
   if(!response.ok)throw Error('Media unavailable');
   const blob=await response.blob();
   if(blob.size!==Math.min(size,n-size*i))throw Error('Incomplete film');
   out.push(blob);
  }
  return URL.createObjectURL(new Blob(out,{type:'video/mp4'}))
 }
 window.releaseFilm=v=>{
  const old=objects.get(v);
  if(old){old.abort.abort();if(old.url)URL.revokeObjectURL(old.url);objects.delete(v)}
 };
 window.attachFilm=async(v,k,apply)=>{
  releaseFilm(v);
  const current={abort:new AbortController()};objects.set(v,current);
  let src=new URL('media/'+k+'.mp4',base).href;
  if(self.reels[k]&&!controlled()&&!await ready){
   if(current.abort.signal.aborted)return;
   try{current.url=src=await assemble(k,current.abort.signal)}
   catch(e){if(!current.abort.signal.aborted){const notice=document.getElementById('lost')||v.insertAdjacentElement('afterend',document.createElement('p'));notice.hidden=false;notice.textContent='Could not load the film. Reopen the page to retry.'}return}
  }
  if(objects.get(v)===current)apply(src);
 };
 window.downloadFilm=async(event,k)=>{
  if(!self.reels[k])return;
  const btn=event.currentTarget;
  if(btn.href.startsWith('blob:'))return;
  event.preventDefault();
  if(btn.dataset.loading===k)return;
  btn.dataset.loading=k;const title=btn.innerHTML,name=btn.download;btn.textContent='Preparing MP4…';
  try{
   const url=await assemble(k),a=document.createElement('a');
   a.href=url;a.download=name;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),60000);
   if(btn.download===name)btn.innerHTML=title;
  }catch{if(btn.download===name)btn.textContent='Retry MP4 download'}
  finally{delete btn.dataset.loading}
 };
 document.addEventListener('DOMContentLoaded',()=>document.querySelectorAll('video[data-reel]').forEach(v=>attachFilm(v,v.dataset.reel,url=>v.src=url)));
})();
