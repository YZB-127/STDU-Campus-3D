import plan from './环景机位.json'
import {screen,basis,rad} from './projection'
const $=id=>document.getElementById(id)
const icons={
 left:'M21 12H3m8-8-8 8 8 8',right:'M3 12h18m-8-8 8 8-8 8',up:'m5 16 7-7 7 7',
 full:'M8 3H3v5M16 3h5v5M3 16v5h5m8 0h5v-5',
 close:'M5 5l14 14M19 5 5 19',map:'M3 6l6-3 6 3 6-3v15l-6 3-6-3-6 3V6Zm6-3v15m6-12v15',
 plus:'M4 12h16M12 4v16',minus:'M4 12h16',target:'M12 4a8 8 0 1 0 0 16 8 8 0 1 0 0-16M12 1v6m0 10v6M1 12h6m10 0h6',
 pin:'M12 22c1-1 7-8 7-13A7 7 0 0 0 5 9c0 5 6 12 7 13Zm-3-13a3 3 0 1 1 6 0 3 3 0 1 1-6 0',
 enter:'M5 19 19 5M5 5h14v14',save:'M12 3v13m-5-5 5 5 5-5M4 16v5h16v-5',
 info:'M12 2a10 10 0 1 0 0 20 10 10 0 1 0 0-20m0 10v5m0-10v.7'
}
const icon=k=>'<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="'+icons[k]+'"/></svg>'
for(const el of document.querySelectorAll('[data-icon]'))el.outerHTML=icon(el.dataset.icon)
const {stops,parts}=plan
const index=Object.fromEntries(stops.map((p,i)=>[p.id,{...p,no:i}]))
const pos=n=>index[stops[(n%stops.length+stops.length)%stops.length].id]
const clamp=(x,a,b)=>Math.max(a,Math.min(b,x))
const stat=$('loading').querySelector('span'),all=q=>document.querySelectorAll(q)
const step=dir=>go(pos(now.no+dir).id)
let now=null,token=0,pending=null,image=null,priorURL='',camera=null,yaw=0,pitch=0,vfov=68
let canvas=$('world'),ready=false,frame=0,pins=[],show=true,renderLow=false,finalize=0
const contacts=new Map()
function stopLabel(s){return s.id+'　'+s.title}
function go(id){
 if($('directory').open)$('directory').close()
 if(location.hash==='#'+id){if(now.id===id)reset();else openShot(id)}
 else location.hash=id
}
function makeDirectory(){
 const map=$('map'),box=$('index'),a=CAMPUS.photos.find(p=>p.id==='P76'),S=a.scale
 let last=-1
 for(const row of stops){
  if(row.part!==last){
   const h=document.createElement('h3');h.className='zone'
   h.textContent=parts[row.part];box.appendChild(h);last=row.part
  }
  const n=document.createElement('button'),m=document.createElement('button')
  n.type=m.type='button';n.className='row'
  n.innerHTML='<img loading="lazy" src="./导览资源/预览/'+row.photo+'.webp" alt=""><b>'+row.id+'</b><span>'+row.title+'</span>'
  m.title=stopLabel(row);m.setAttribute('aria-label',m.title);m.textContent=row.id.slice(1)
  m.style.left=((row.eye[0]-a.aim[0])/S+.5)*100+'%'
  m.style.top=((row.eye[1]-a.aim[1])/(.6*S)+.5)*100+'%'
  if(row.eye[2]>20)m.dataset.air='true'
  const set=()=>{m.classList.add('hover');$('mapname').textContent=stopLabel(row)}
  const clear=()=>{m.classList.remove('hover');$('mapname').textContent=stopLabel(now)}
  for(const el of [n,m]){
   el.dataset.id=row.id;el.onfocus=el.onmouseenter=set;el.onmouseleave=el.onblur=clear;el.onclick=()=>go(row.id)
  }
  box.appendChild(n);map.appendChild(m)
 }
}
function spacePoints(){
 const box=$('map'),w=box.clientWidth,h=box.clientHeight
 if(!w||!h)return
 const a=CAMPUS.photos.find(q=>q.id==='P76')
 const circles=Array.from(box.querySelectorAll('button'),btn=>{
  const {eye}=index[btn.dataset.id],x=w*(.5+(eye[0]-a.aim[0])/a.scale),y=h*(.5+(eye[1]-a.aim[1])/(a.scale*.6))
  return {btn,x,y,s:x,t:y,r:btn.offsetWidth*.5+1.7+(btn.dataset.id===now.id?1.6:0)}
 })
 for(let k=0;k<96;k++){
  const lambda=k<45?.092:k<76?.023:0
  for(const p of circles){p.s+=lambda*(p.x-p.s);p.t+=lambda*(p.y-p.t)}
  circles.forEach((p,n)=>{
   for(let j=n+1;j<circles.length;j++){
    const q=circles[j]
    const dx=q.s-p.s,dy=q.t-p.t,d=Math.hypot(dx,dy)
    const overlap=p.r+q.r-d
    if(overlap<=0)continue
    const shift=overlap*.502/(d||.01)
    p.s-=dx*shift;p.t-=dy*shift;q.s+=dx*shift;q.t+=dy*shift
   }
   p.s=clamp(p.s,p.r,w-p.r);p.t=clamp(p.t,p.r,h-p.r)
  })
 }
 box.querySelector('.leader')?.remove()
 const layer=document.createElementNS('http://www.w3.org/2000/svg','svg')
 layer.setAttribute('viewBox','0 0 '+w+' '+h);layer.classList.add('leader')
 for(const {btn,x,y,s,t}of circles){
  btn.style.left=s+'px';btn.style.top=t+'px'
  if(Math.hypot(x-s,y-t)>btn.offsetWidth*.44){
   const l=document.createElementNS(layer.namespaceURI,'line')
   for(const [name,value]of Object.entries({x1:x,y1:y,x2:s,y2:t}))l.setAttribute(name,value)
   layer.appendChild(l)
  }
 }
 box.appendChild(layer)
}
function showDirectory(){
 for(const el of all('[data-id]'))el.setAttribute('aria-current',el.dataset.id===now.id)
 $('mapname').textContent=stopLabel(now)
 $('directory').showModal()
 spacePoints()
 const row=$('index').querySelector('[aria-current=true]')
 row.scrollIntoView({block:'center',behavior:'instant'})
}
function markers(){
 $('hotspots').replaceChildren()
 pins=now.near.map(id=>{
  const n=index[id]
  const dx=n.eye[0]-now.eye[0],dy=n.eye[1]-now.eye[1],d=Math.hypot(dx,dy)
  const look=Math.atan2(dx,-dy)-now.angle*rad
  const lift=now.eye[2]>20?Math.atan2(n.eye[2]-now.eye[2],d):n.eye[2]>20?.17:-.147
  const btn=document.createElement('button');btn.type='button';btn.className='jump'
  btn.hidden=true;btn.innerHTML='<b>'+n.title+'</b><i>'+icon('up')+'</i>'
  btn.title='转到 '+stopLabel(n)
  btn.onclick=()=>go(id);$('hotspots').appendChild(btn)
  return {btn,look,lift,d,width:Math.min(213,Math.ceil(n.title.length*14.1+30))}
 }).sort((p,q)=>p.d-q.d)
}
function drawPins(b,w,h){
 const used=[]
 for(const pin of pins){
  const {btn,look,lift,width}=pin
  const v=show&&b.place(look,lift)
  const low=h-(h<600?91:w<736?209:147)
  const x=v&&v[0],y=v&&v[1],m=width/2
  const allowed=v&&x>m+12&&x<w-m-15&&y>93&&y<low&&!(x>w-113-m&&Math.abs(y-h*.5)<160)&&!used.some(([u,v,r])=>Math.abs(x-u)<r+m+8&&Math.abs(y-v)<74)
  btn.hidden=!allowed
  if(!allowed)continue
  btn.style.left=x+'px';btn.style.top=y+'px';used.push([x,y,m])
 }
}
function update(quick=false){
 if(quick){
  renderLow=true
  clearTimeout(finalize)
  finalize=setTimeout(()=>{renderLow=false;update()},138)
 }
 if(frame||!ready)return
 frame=requestAnimationFrame(()=>{
  frame=0
  if(!ready)return
  const w=canvas.clientWidth,h=canvas.clientHeight
  if(!w||!h)return
  const b=basis(yaw*rad,pitch*rad,vfov*rad,w,h)
  camera.draw(b,w,h,renderLow)
  const ang=((now.angle+yaw)%360+360)%360
  $('needle').style.transform='rotate('+(-ang)+'deg)'
  $('needle').querySelector('b').style.transform='rotate('+ang+'deg)'
  $('azimuth').textContent=String(Math.round(ang)%360).padStart(3,'0')+'°'
  drawPins(b,w,h)
 })
}
const defaultFov=()=>clamp(69*(innerHeight/Math.max(.92*innerHeight,innerWidth))**.215+6,62,84)
function reset(){
 yaw=0;pitch=now.tilt;vfov=defaultFov()
 update()
}
function zoom(d){
 vfov=clamp(vfov*d,32,99)
 update(true)
}
function move(a,b){yaw=(yaw+a)%360;pitch=clamp(pitch+b,-89.8,89.8);update(true)}
function input(){
 const track=e=>[e.clientX,e.clientY]
 const span=()=>{const [a,b]=contacts.values();return b?Math.hypot(a[0]-b[0],a[1]-b[1]):0}
 canvas.onpointerdown=e=>{
  if(!ready||e.button!==0)return
  canvas.setPointerCapture(e.pointerId)
  contacts.set(e.pointerId,track(e));canvas.classList.add('drag')
 }
 canvas.onpointermove=e=>{
  const prev=contacts.get(e.pointerId)
  if(!prev||!ready)return
  const before=span()
  contacts.set(e.pointerId,track(e))
  if(contacts.size>1){
   const next=span()
   if(before>5&&next>5)zoom(before/next)
  }else{
   const f=2*Math.tan(vfov*rad/2)/Math.max(1,canvas.clientHeight)
   move(Math.atan((prev[0]-e.clientX)*f)/rad,Math.atan((e.clientY-prev[1])*f)/rad)
  }
 }
 function stop(e){contacts.delete(e.pointerId);if(!contacts.size)canvas.classList.remove('drag')}
 canvas.onlostpointercapture=canvas.onpointerup=canvas.onpointercancel=stop
 canvas.addEventListener('wheel',e=>{
  if(e.ctrlKey||e.metaKey)return
  e.preventDefault();zoom(Math.exp(clamp(e.deltaY*(e.deltaMode?18:1),-220,220)*.00112))
 },{passive:false})
 canvas.ondblclick=reset
 canvas.addEventListener('webglcontextlost',e=>{
  e.preventDefault()
  if(e.currentTarget!==canvas)return
  fallback()
  if(image){camera.set(image);update()}
 })
}
function fallback(){
 contacts.clear()
 const swap=canvas.cloneNode(false)
 swap.className='';canvas.replaceWith(swap);canvas=swap
 input();camera=screen(canvas,true)
}
function init(){
 input()
 try{camera=screen(canvas)}catch{fallback()}
}
function decode(b64){
 let a
 if(typeof Uint8Array.fromBase64==='function')a=Uint8Array.fromBase64(b64)
 else{const s=atob(b64);a=new Uint8Array(s.length);for(let n=0;n<s.length;n++)a[n]=s.charCodeAt(n)}
 return URL.createObjectURL(new Blob([a],{type:'image/jpeg'}))
}
function failed(code){
 if(code!==now.id)return
 $('loading').hidden=false;$('loading').querySelector('i').hidden=true;$('retry').hidden=false
 stat.textContent='未能载入 '+code+'。请检查导览资源中的环景文件。'
}
window.STDU_PANORAMA=(code,b64)=>{
 if(code!==now.id)return
 const src=decode(b64),img=new Image(),which=token
 img.onload=()=>{
  if(token!==which){URL.revokeObjectURL(src);return}
  if(!img.naturalHeight||img.naturalWidth!==img.naturalHeight*2){URL.revokeObjectURL(src);failed(code);return}
  try{camera.set(img)}catch{fallback();camera.set(img)}
  if(priorURL)URL.revokeObjectURL(priorURL)
  priorURL=src;image=img
  $('save').download=code+'_'+now.title.replace(/[\\/:*?"<>|]/g,'-')+'_360.jpg'
  $('save').href=src;$('save').hidden=false
  $('loading').hidden=true;$('under').style.backgroundImage='none'
  canvas.dataset.station=now.id;canvas.dataset.display=camera.mode
  ready=true;update()
 }
 img.onerror=()=>{URL.revokeObjectURL(src);if(which===token)failed(code)}
 img.src=src
}
function openShot(id){
 now=index[id]||pos(0)
 token++;ready=false;canvas.removeAttribute('data-station')
 if(pending){pending.remove();pending=null}
 contacts.clear();canvas.classList.remove('drag')
 $('under').style.backgroundImage='url("./导览资源/预览/'+now.photo+'.webp")'
 $('loading').hidden=false;$('loading').querySelector('i').hidden=false;$('retry').hidden=true
 stat.textContent='读取 '+now.id+' · '+now.title
 document.title=now.title+' · 铁大 360° 模型全景'
 document.querySelector('h1').textContent=now.title
 document.querySelector('.counter').textContent=now.id+' / '+stops.length
 $('part').textContent=parts[now.part]
 $('linkModel').href='./00_校园导览.html#model/'+now.code
 $('local').hidden=!['F04','F05'].includes(now.code)
 $('local').href='./新旧场馆对照.html#'+(now.code==='F04'?'P98':'P32')
 $('hint').hidden=!now.hint;$('hint').textContent=now.hint
 $('save').hidden=true;$('save').removeAttribute('href')
 $('prev').title=stopLabel(pos(now.no-1));$('next').title=stopLabel(pos(now.no+1))
 markers();reset()
 const sc=document.createElement('script'),key=now.id,which=token
 sc.onload=()=>sc.remove()
 sc.onerror=()=>{sc.remove();if(which===token)failed(key)}
 sc.src='./导览资源/环景/'+key+'.js'
 pending=sc;document.head.appendChild(sc)
}
$('north').onclick=()=>{yaw=-now.angle;pitch=0;update()}
$('plus').onclick=()=>zoom(.83)
$('minus').onclick=()=>zoom(1/.83)
$('zero').onclick=reset
$('show').onclick=()=>{show=!show;$('show').setAttribute('aria-pressed',show);update()}
$('prev').onclick=()=>step(-1)
$('next').onclick=()=>step(1)
$('indexButton').onclick=showDirectory
$('aboutButton').onclick=()=>$('about').showModal()
$('retry').onclick=()=>openShot(now.id)
for(const btn of all('[data-close]'))btn.onclick=()=>btn.closest('dialog').close()
for(const d of all('dialog'))d.addEventListener('click',e=>{
 if(e.target!==d)return
 const b=d.getBoundingClientRect()
 if(e.clientX<b.left||e.clientX>b.right||e.clientY<b.top||e.clientY>b.bottom)d.close()
})
if(!document.fullscreenEnabled)$('full').hidden=true
$('full').onclick=async()=>{
 try{if(!document.fullscreenElement)await document.documentElement.requestFullscreen()
 else await document.exitFullscreen()}catch{$('full').hidden=true}
}
window.addEventListener('keydown',e=>{
 if(e.metaKey||e.ctrlKey||e.altKey||document.querySelector('dialog[open]'))return
 const n=e.shiftKey?16:5
 switch(e.key){
  case 'ArrowLeft':move(-n,0);break
  case 'ArrowRight':move(n,0);break
  case 'ArrowUp':move(0,n);break
  case 'ArrowDown':move(0,-n);break
  case 'PageUp':step(-1);break
  case 'PageDown':step(1);break
  case '0':reset();break
  case '+':case '=':zoom(.87);break
  case '-':zoom(1/.87);break
  default:return
 }
 e.preventDefault()
})
window.addEventListener('hashchange',()=>openShot(location.hash.slice(1)))
window.addEventListener('resize',()=>{if($('directory').open)spacePoints();update(true)})
new ResizeObserver(()=>{if($('directory').open)spacePoints()}).observe($('map'))
makeDirectory();init();openShot(location.hash.slice(1))
