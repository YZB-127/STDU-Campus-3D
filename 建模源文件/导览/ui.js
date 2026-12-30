const drawings={
 cube:'M12 2 21 7v10l-9 5-9-5V7L12 2Zm-9 5 9 5 9-5m-9 5v10m-4-17L16 9',
 folder:'M2 6a2 2 0 0 1 2-2h5l2 2h9a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2ZM2 10h20',
 pause:'M8 5V19 M16 5V19',play:'M7 4 20 12 7 20Z',prev:'m15 5-7 7 7 7',next:'m9 5 7 7-7 7',back:'M20 12H4m7-7-7 7 7 7',arrow:'M4 12h16m-7 7 7-7-7-7',
 x:'M5 5l14 14M5 19 19 5',search:'M17 10a7 7 0 1 1-14 0 7 7 0 0 1 14 0Zm-2 5 6 6',
 turn:'M4 11a8 8 0 1 1 2 7M4 5v6h6',down:'M12 3v12m-5-5 5 5 5-5M4 16v4h16v-4',
 external:'M14 4h6v6m0-6L10 14M10 5H4v15h15v-6',
 fit:'M3 9V4h5m8 0h5v5m0 6v5h-5M8 20H3v-5M9 12a3 3 0 1 1 6 0 3 3 0 1 1-6 0',
 expand:'M3 9V3h6m6 0h6v6m0 6v6h-6m-6 0H3v-6M3 3l6 6m6 6 6 6m0-18-6 6M9 15l-6 6',
 shrink:'M9 3v6H3m18 0h-6V3M3 15h6v6m6 0v-6h6M9 9 3 3m12 6 6-6m-6 12 6 6M9 15l-6 6',
 plus:'M12 4v16M4 12h16',minus:'M4 12h16',
 layers:'M2 8 12 3 22 8 12 13 2 8Zm0 4 10 5 10-5M2 16l10 5 10-5',
 zoom:'M17 10a7 7 0 1 1-14 0 7 7 0 0 1 14 0Zm-2 5 6 6M7 10h6m-3-3v6',
 map:'M3 6l6-3 6 3 6-3v15l-6 3-6-3-6 3V6Zm6-3v15m6-12v15',
 place:'M12 22c1-1 7-8 7-13A7 7 0 0 0 5 9c0 5 6 12 7 13Zm-3-13a3 3 0 1 1 6 0 3 3 0 1 1-6 0',
 solo:'M12 3 3 8v8l9 5 9-5V8L12 3ZM3 8l9 5 9-5m-9 5v8'
}
export const ico=name=>'<svg class="ico" viewBox="0 0 24 24" stroke="currentColor" aria-hidden="true" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="'+drawings[name]+'"/></svg>'
export const $=id=>document.getElementById(id)
export const set=(id,s)=>$(id).textContent=s
export const display=(id,x)=>$(id).hidden=!x
export const small=()=>innerWidth<=768
export const toggle=(b,on)=>b.setAttribute('aria-pressed',String(on))
export const indexBy=(a,k)=>Object.fromEntries(a.map(o=>[o[k],o]))
export const {places,photos,chapters,hot,categories}=window.CAMPUS
export const P=indexBy(places,'code'),A=indexBy(photos,'id')
export const thumb=k=>'./导览资源/预览/'+k+'.webp'
export const middle=k=>'./导览资源/大图/'+k+'.webp'
export const hires=p=>'./校园图集/'+p.file
export const normalized=q=>String(q).normalize('NFKC').replace(/[\s.、·\-—／/，]/g,'').toLowerCase()
export function matches(q,text){
 const keys=q.trim().split(/[\s,，]+/).filter(Boolean)
 const hay=normalized(text)
 return keys.every(k=>hay.includes(normalized(k)))
}
export function mk(tag,cls='',body=''){
 const node=document.createElement(tag);if(cls)node.className=cls
 node.innerHTML=body;return node
}
export function filterBar(where,items,selected,cb){
 const base=$(where);base.replaceChildren()
 for(const label of items){
  const b=mk('button','',label);toggle(b,selected===label)
  b.onclick=()=>{for(const child of base.children)toggle(child,b===child);cb(label)}
  base.appendChild(b)
 }
}
export function setupIcons(){
 document.querySelectorAll('[data-i]').forEach(e=>e.insertAdjacentHTML('afterbegin',ico(e.dataset.i)))
 for(const item of document.querySelectorAll('dialog')){
  item.querySelector('.dismiss').onclick=()=>item.close()
  item.addEventListener('click',ev=>{
   if(ev.target!==item)return
   const rect=item.getBoundingClientRect()
   if(ev.clientX<rect.left||ev.clientX>rect.right||ev.clientY<rect.top||ev.clientY>rect.bottom)item.close()
  })
 }
 $('files').onclick=()=>$('drawer').showModal()
}
