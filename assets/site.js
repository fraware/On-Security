'use strict';
const one = (selector, root=document) => root.querySelector(selector);
const all = (selector, root=document) => Array.from(root.querySelectorAll(selector));
// Resolve links from the script's location for project sites and custom domains.
const root = new URL('../',document.currentScript.src);
const edition = new URL('editions/2026-12/',root).href;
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
const search=one('#search'), input=one('#query');
for (const el of all('[data-open]')) {
  el.onclick=()=>{
    document.getElementById(el.dataset.open).showModal();
    if(el.dataset.open==='search'){ input.focus(); input.select(); loadIndex(); }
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
document.addEventListener('keydown',e=>{
  if((e.metaKey||e.ctrlKey)&&e.key.toLowerCase()==='k'&&!one('dialog[open]')) {
    e.preventDefault();one('.searchbutton').click();
  }
});
let index;
async function loadIndex(){
  if(!index){
    one('#status').textContent='Opening the index…';
    try {
      const result=await fetch(new URL('assets/search.json',root));
      if(!result.ok) throw Error();
      index=await result.json();
    } catch {one('#status').textContent='Search is unavailable. Reopen this window to retry.';return;}
  }
  showResults();
}
function showResults(){
  if(!index)return;
  const query=input.value.trim().toLowerCase(), list=one('#results');
  list.replaceChildren();
  const data=query?index.filter(item=>(item.text||item.label).toLowerCase().includes(query)||
    (item.url.startsWith('#')&&item.label.toLowerCase().includes(query))):index.filter(i=>i.url.startsWith('#')||['#principles','#formal','#sources'].some(x=>i.url.endsWith(x)));
  one('#status').textContent=query?data.length+' '+(data.length===1?'match':'matches'):'Works and reading paths';
  for(const item of data){
    const a=document.createElement('a');a.href=new URL(item.url,root).href;a.textContent=item.label;
    if(item.text){
      const excerpt=document.createElement('span');
      const pos=query?item.text.toLowerCase().indexOf(query):-1;
      if(pos===-1) excerpt.textContent=item.text;
      else {
        const stop=pos+query.length;
        const emphasis=document.createElement('mark');
        emphasis.textContent=item.text.slice(pos,stop);
        excerpt.append((pos>60?'…':'')+item.text.slice(Math.max(0,pos-60),pos),emphasis,
          item.text.slice(stop,stop+90)+(item.text.length>stop+90?'…':''));
      }
      a.append(excerpt);
    }
    list.append(a);
  }
  search.scrollTop=0;
}
input.addEventListener('input',showResults);
input.addEventListener('keydown',e=>{ if(e.key==='Enter')one('#results a')?.click(); });
async function copy(value,success){
  try{await navigator.clipboard.writeText(value);one('#copied').textContent=success;}
  catch{one('#copied').textContent='Select the text above to copy it manually.';}
}
function citation(target){
  const address=new URL(edition,location.origin);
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
  const text='Petel, Mateo. On Security. Foundations of security in the age of artificial intelligence. December 2026 manuscript.'+loc+' '+address.href;
  one('#cite-text').textContent=text;
  one('#ct').textContent=target?'Cite this passage':'Cite this manuscript';
  one('#copied').textContent='';
  one('#copy-cite').onclick=()=>copy(text,'Citation copied.');
  one('#copy-link').onclick=()=>copy(address.href,'Link copied.');
  one('#citation').showModal();
}
for(const el of all('[data-cite]'))el.onclick=()=>{
  const target=reader && (one('#opening').getBoundingClientRect().top<120||one('#text :target'))?current():null;
  citation(target);
};
function showPlace(){
  const place=storage.read(storageKey);
  all('.resume').forEach(box=>{
    box.replaceChildren();if(!place)return;
    const link=document.createElement('a'),clear=document.createElement('button');
    link.href=edition+'#'+encodeURIComponent(place);
    link.textContent='Resume reading';
    clear.textContent='Clear bookmark';
    clear.onclick=()=>{storage.set(storageKey,'');showPlace();update();};
    box.append(link,clear);
  });
}
showPlace();
function setSize(value) {
  const size=Math.max(16,Math.min(30,value||20.5));
  document.documentElement.style.setProperty('--size',size/16+'rem');
  return size;
}
let size=setSize(Number(storage.read('textSize')));
function update(){
  if(!reader)return;
  const scrollRange=document.documentElement.scrollHeight-innerHeight;
  one('#progress').style.width=Math.min(100,100*scrollY/Math.max(1,scrollRange))+'%';
  one('#mark').classList.toggle('saved',current()?.id===storage.read(storageKey));
  const h=headings.filter(el=>el.getBoundingClientRect().top<132).at(-1)||headings[0];
  const active=one('aside [aria-current]');
  if(active?.hash==='#'+h.id)return;
  active?.removeAttribute('aria-current');
  const next=one('aside a[href="#'+h.id+'"]');
  if(next){
    next.setAttribute('aria-current','location');
    const side=one('aside');
    if(next.offsetTop<side.scrollTop || next.offsetTop+next.offsetHeight>side.scrollTop+side.clientHeight)
      side.scrollTop=Math.max(0,next.offsetTop-side.clientHeight/3);
  }
}
if(reader){
  for(const p of all('p[id]',reader)){
    const link=document.createElement('button');
    link.className='anchor';link.setAttribute('aria-label','Cite passage '+p.id);
    link.title='Cite this passage';
    link.innerHTML='<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M9 8l3-3a5 5 0 0 1 7 7l-3 3M8 9l-3 3a5 5 0 0 0 7 7l3-3M8 16l8-8"/></svg>';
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
      size=setSize(size+Number(control.dataset.size)*1.5);
      storage.set('textSize',String(size));
      if(position<124)scrollBy(0,point.getBoundingClientRect().top-position);
      update();
    };
  }
  one('#mark').onclick=()=>{
    const point=current(),same=storage.read(storageKey)===point.id;
    const saved=storage.set(storageKey,same?'':point.id);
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
