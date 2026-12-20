'use strict';
const one = (selector, root=document) => root.querySelector(selector);
const all = (selector, root=document) => Array.from(root.querySelectorAll(selector));
const edition = one('link[rel="canonical"]')?.href;
const storageKey = 'reading:' + edition;
const storage = {
  read(key) { try {return localStorage.getItem(key);} catch {return null;} },
  set(key,value) {
    try { if (value) localStorage.setItem(key,value); else localStorage.removeItem(key); return true; }
    catch {return false;}
  }
};
let timer;
function tell(message) {
  clearTimeout(timer);
  one('#feedback').textContent=message;
  timer=setTimeout(()=>{one('#feedback').textContent='';},3400);
}
const reader=one('#text');
const blocks=all('#text [id]');
const headings=blocks.filter(el=>el.matches('h2,h3'));
function current(nodes=blocks) {
  // A directly linked paragraph takes priority as long as it is in view.
  const selected=one('#text :target');
  if (selected) {
    const rect=selected.getBoundingClientRect();
    if(rect.top<innerHeight-30 && rect.bottom>72) return selected;
  }
  return nodes.find(node=>node.getBoundingClientRect().bottom>94) || nodes.at(-1);
}
function headingFor(target) {
  return headings.filter(h=>h===target || h.compareDocumentPosition(target)&Node.DOCUMENT_POSITION_FOLLOWING).at(-1);
}
for (const el of all('[data-open]')) {
  if (!window.HTMLDialogElement?.prototype.showModal) continue;
  el.onclick=event=>{
    if(event.ctrlKey||event.metaKey||event.shiftKey||event.altKey)return;
    event.preventDefault();
    const modal=document.getElementById(el.dataset.open);
    modal.showModal();
    modal.scrollTop=0;
  };
}
for(const dlg of all('dialog')){
  one('[data-close]',dlg).onclick=()=>dlg.close();
  dlg.addEventListener('click',e=>{
    if(e.target.closest('a')) dlg.close();
    if(e.target===dlg){
      const b=dlg.getBoundingClientRect();
      if(e.clientX<b.left||e.clientX>b.right||e.clientY<b.top||e.clientY>b.bottom) dlg.close();
    }
  });
}
async function copy(value,success){
  try{await navigator.clipboard.writeText(value);one('#copied').textContent=success;}
  catch{one('#copied').textContent='Select the text above to copy it manually.';}
}
function citation(target){
  const address=new URL(edition);
  let loc='';
  if (target){
    address.hash=target.id;
    const heading=headingFor(target);
    loc=heading.textContent;
    if(target.classList.contains('principle'))loc='Principle '+one('strong',target).textContent.trim();
    else if(target.classList.contains('reference'))loc='Source '+one('.refnum',target).textContent;
    else if(target.id.match(/-p\d+$/))loc+=', paragraph '+target.id.split('-p').at(-1);
    loc=' '+loc.replace(/\s+/g,' ')+'.';
  }
  const text=reader.dataset.citation+loc+' '+address.href;
  one('#cite-text').textContent=text;
  one('#ct').textContent=target?'Cite this passage':'Cite this manuscript';
  one('#copied').textContent='';
  one('#copy-cite').onclick=()=>copy(text,'Citation copied.');
  one('#copy-link').onclick=()=>copy(address.href,'Link copied.');
  one('#citation').showModal();
}
for(const el of all('[data-cite]'))el.onclick=()=>{
  const target=reader && (one('#opening').getBoundingClientRect().top<120||one('#text :target'))?current():null;
  el.closest('dialog')?.close();
  citation(target);
};
function showPlace(){
  const place=storage.read(storageKey);
  all('.resume').forEach(box=>{
    box.replaceChildren();if(!place)return;
    const link=document.createElement('a'),clear=document.createElement('button');
    link.href='#'+encodeURIComponent(place);
    link.textContent='Resume reading';
    clear.textContent='Clear bookmark';
    clear.onclick=()=>{storage.set(storageKey,'');showPlace();update();};
    box.append(link,clear);
  });
}
if(reader)showPlace();
function setSize(value) {
  const size=Math.max(16,Math.min(30,value||20.5));
  document.documentElement.style.setProperty('--size',size/16+'rem');
  return size;
}
const preference=Number(storage.read('textSize'));
let size=preference?setSize(preference):null;
function update(){
  if(!reader)return;
  const saved=current()?.id===storage.read(storageKey);
  const mark=one('#mark');
  const label=saved?'Clear bookmark':'Save place';
  if(mark.textContent!==label)mark.textContent=label;
  const h=headings.filter(el=>el.getBoundingClientRect().top<132).at(-1)||headings[0];
  const active=one('#contents [aria-current]');
  if(active?.hash==='#'+h.id)return;
  active?.removeAttribute('aria-current');
  const next=one('#contents a[href="#'+h.id+'"]');
  next?.setAttribute('aria-current','location');
}
if(reader){
  for(const p of all('p[id]',reader)){
    const link=document.createElement('button');
    link.className='anchor';link.setAttribute('aria-label','Cite passage '+p.id);
    link.title='Cite this passage';
    link.textContent='¶';
    link.onclick=()=>citation(p);
    p.append(link);
  }
  for(const ref of all('[data-ref]')){
    ref.onclick=e=>{
      if(e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;
      e.preventDefault();
      const p=one(ref.hash).cloneNode(true);
      one('.anchor',p)?.remove();one('.refnum',p).remove();p.removeAttribute('id');p.removeAttribute('class');
      one('#rt').textContent='Source '+ref.dataset.ref;
      const allRefs=document.createElement('a');allRefs.href=ref.hash;
      allRefs.textContent='View in bibliography';allRefs.className='small';allRefs.style.marginTop='1.5rem';
      one('a',p).target='_blank';one('a',p).rel='noopener noreferrer';
      one('#source-body').replaceChildren(p,allRefs);one('#source').showModal();
    };
  }
  for(const control of all('[data-size]')){
    control.onclick=()=>{
      const point=current();
      const position=point.getBoundingClientRect().top;
      size=setSize((size||parseFloat(getComputedStyle(reader).fontSize))+Number(control.dataset.size)*1.5);
      storage.set('textSize',String(size));
      if(position<124)scrollBy(0,point.getBoundingClientRect().top-position);
      update();
    };
  }
  one('#mark').onclick=()=>{
    const point=current(),same=storage.read(storageKey)===point.id;
    const saved=storage.set(storageKey,same?'':point.id);
    one('#contents').close();
    tell(saved?(same?'Bookmark cleared.':'Place saved on this device.'):'Storage unavailable in this browser.');
    showPlace();update();
  };
  let queued=false;
  addEventListener('scroll',()=>{if(!queued){queued=true;requestAnimationFrame(()=>{update();queued=false;});}},{passive:true});
  // Font changes higher up the page must preserve a deep link on entry.
  const initialHash=location.hash;
  const destination=document.getElementById(initialHash.slice(1));
  if (destination && reader.contains(destination) &&
      performance.getEntriesByType('navigation')[0]?.type!=='back_forward') {
    addEventListener('pageshow', async event=>{
      if(event.persisted)return;
      await document.fonts.ready;
      requestAnimationFrame(()=>{
        if(location.hash===initialHash) destination.scrollIntoView({block:'start'});
      });
    },{once:true});
  }
  addEventListener('resize',update);addEventListener('load',update);update();
}
