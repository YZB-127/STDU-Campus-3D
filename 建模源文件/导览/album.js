import {$,ico,set,display,mk,thumb,middle,hires,toggle,matches,filterBar,photos,P,A,categories} from './ui'
let sequence=[],current=-1,loaded=false,busy=0,zoom=1,px=0,py=0,sx=0,sy=0,swipe=0
const touches=new Map()
const clamp=(x,a,b)=>Math.max(a,Math.min(b,x))
function renderPic(){
 if(current<0)return
 const p=A[sequence[current]],large=$('large'),box=$('picture')
 const d=Math.min(box.clientWidth/p.w,box.clientHeight/p.h)
 const mx=Math.max(0,(p.w*d*zoom-box.clientWidth)/2)
 const my=Math.max(0,(p.h*d*zoom-box.clientHeight)/2)
 px=clamp(px,-mx,mx);py=clamp(py,-my,my)
 large.style.transform='translate3d('+px+'px,'+py+'px,0) scale('+zoom+')'
 box.classList.toggle('zoomed',zoom>1.01)
 $('zoomimage').innerHTML=ico(zoom>1.01?'shrink':'zoom')
}
function rescale(to,x=0,y=0){
 const newZ=clamp(to,1,9)
 px=x+(px-x)*newZ/zoom;py=y+(py-y)*newZ/zoom
 zoom=newZ;renderPic()
}
function actual(){
 const p=A[sequence[current]],b=$('picture')
 return Math.max(1.56,Math.min(7.25,Math.max(p.w/b.clientWidth,p.h/b.clientHeight)))
}
function show(n){
 current=(n+sequence.length)%sequence.length
 const p=A[sequence[current]],target=$('large'),token=++busy
 set('pictitle',p.name);set('picid',p.id)
 set('picstat',p.w+' × '+p.h+'　/　'+(p.scale?'正交':'透视'))
 set('piccount',(current+1)+' / '+sequence.length)
 target.alt=p.name;target.src=thumb(p.id);target.classList.add('loading')
 const img=new Image()
 img.onload=()=>{if(token===busy){target.src=img.src;target.classList.remove('loading')}}
 img.onerror=()=>{if(token===busy){target.classList.remove('loading');set('picstat','原图未找到，当前为缩略图')}}
 img.src=hires(p);$('original').href=img.src
 for(const k of ['nextpic','prevpic'])display(k,sequence.length>1)
 const nav=$('related');nav.replaceChildren()
 const compare=p.id==='P32'||p.id==='P98'
 const revised=Number(p.id.slice(1))>=113||['P18','P27','P55'].includes(p.id)
 if(revised){
  const a=mk('a','',ico('external')+'地标精修对照')
  a.href='./地标精修对照.html#'+p.id;a.target='_blank';a.rel='noopener';nav.appendChild(a)
 }
 if(compare){
  const a=mk('a','',ico('external')+'新旧场馆对照')
  a.href='./新旧场馆对照.html#'+p.id;a.target='_blank';a.rel='noopener';nav.appendChild(a)
 }
 for(const code of p.links.slice(0,compare||revised?1:2)){
  const a=mk('a','',ico('cube')+P[code].title)
  a.href='#model/'+code;a.onclick=()=>$('lightbox').close();nav.appendChild(a)
 }
 if(!p.links.length){
  const a=mk('a','',ico('map')+'校本部地图')
  a.href=p.id==='P76'||p.id==='P70'?'#map/ext':'#map';a.onclick=()=>$('lightbox').close()
  nav.appendChild(a)
 }
 px=0;py=0;zoom=1;swipe=0;touches.clear();renderPic()
}
export function openImage(id,list=photos.map(p=>p.id)){
 sequence=list.includes(id)?list:[id,...list]
 if(!$('lightbox').open)$('lightbox').showModal()
 show(sequence.indexOf(id))
}
function gestures(){
 const box=$('picture'),dlg=$('lightbox')
 const q=ev=>{const r=box.getBoundingClientRect();return [ev.clientX-r.left-r.width/2,ev.clientY-r.top-r.height/2]}
 let last=null,down=null,moved=false,start=0,lastTap=-1000
 function coords(){
  const [a,b]=touches.values()
  return b?[(a[0]+b[0])/2,(a[1]+b[1])/2,Math.hypot(b[0]-a[0],b[1]-a[1])]:a?[...a,0]:null
 }
 box.onpointerdown=ev=>{
  if(ev.button!==0)return
  box.setPointerCapture(ev.pointerId);touches.set(ev.pointerId,q(ev))
  last=coords();down=last;start=performance.now();moved=touches.size>1;swipe=0
 }
 box.onpointermove=ev=>{
  if(!touches.has(ev.pointerId)||!last)return
  touches.set(ev.pointerId,q(ev))
  const now=coords()
  if(Math.hypot(now[0]-down[0],now[1]-down[1])>5)moved=true
  px+=now[0]-last[0];py+=now[1]-last[1]
  if(now[2]&&last[2])rescale(zoom*now[2]/last[2],now[0],now[1])
  else if(zoom>1.01)renderPic()
  else swipe=now[0]-down[0]
  last=now
 }
 function pointerup(ev){
  if(!touches.has(ev.pointerId))return
  touches.delete(ev.pointerId);last=coords()
  if(touches.size||ev.type!=='pointerup')return
  if(Math.abs(swipe)>64&&performance.now()-start<900&&zoom<=1.01)show(current+(swipe<0?1:-1))
  else if(!moved){
   const time=performance.now()
   if(ev.pointerType==='mouse'||time-lastTap<380)rescale(zoom>1.01?1:actual(),...q(ev))
   lastTap=time
  }
 }
 for(const evt of ['pointerup','pointercancel','lostpointercapture'])box.addEventListener(evt,pointerup)
 box.addEventListener('wheel',ev=>{ev.preventDefault();rescale(zoom*Math.exp(-clamp(ev.deltaY,-260,260)*.00172),...q(ev))},{passive:false})
 $('zoomimage').onclick=()=>rescale(zoom>1.01?1:actual())
 $('nextpic').onclick=()=>show(current+1)
 $('prevpic').onclick=()=>show(current-1)
 dlg.addEventListener('close',()=>{busy++;touches.clear();$('large').removeAttribute('src');current=-1})
 dlg.addEventListener('keydown',ev=>{
  switch(ev.key){
   case 'ArrowRight':show(current+1);break
   case 'ArrowLeft':show(current-1);break
   case 'Home':show(0);break
   case 'End':show(sequence.length-1);break
   case '+':case '=':rescale(zoom*1.3);break
   case '-':rescale(zoom/1.3);break
   case '0':rescale(1);break
   default:return
  }
  ev.preventDefault();ev.stopPropagation()
 })
 new ResizeObserver(renderPic).observe(box)
}
const tile=(p,sequence)=>{
 const b=mk('button','tile','<span class="still"><img loading="lazy" decoding="async" alt="" src="'+thumb(p.id)+'"></span><span><em>'+p.id+'</em><b>'+p.name+'</b></span>')
 b.onclick=()=>openImage(p.id,sequence)
 return b
}
function home(){
 const picks=['P114','P117','P119','P124','P125','P126']
 $('picks').replaceChildren(...picks.map(k=>tile(A[k],picks)))
 for(const k of ['B02','E15','E16','A01','W01']){
  const a=mk('a','','<em>'+k+'</em><span>'+P[k].title+'</span>'+ico('arrow'))
  a.href='#map/'+k;$('homerows').appendChild(a)
 }
 const frames=[['P113','基础教学大楼'],['P117','学一食堂'],['P119','学二食堂'],['P77','南门与一教'],['P10','图书馆与沁园'],['P01','校本部全景']]
 let index=0,rev=0
 const change=i=>{
  index=(i+frames.length)%frames.length
  const [k,title]=frames[index]
  $('slideidx').innerHTML='0'+(index+1)+' <small>/ 0'+frames.length+'</small>'
  set('cover-name',title)
  const v=++rev,img=new Image()
  img.onload=()=>{if(v===rev){$('cover').src=img.src;$('cover').alt=A[k].name}}
  img.src=middle(k)
  if(index===0){$('cover').src=img.src;$('cover').alt=A[k].name}
  Array.from($('slides').children).forEach((b,i)=>toggle(b,i===index))
 }
 frames.forEach(([k,t],i)=>{
  const b=mk('button','','<img alt="" src="'+thumb(k)+'">')
  b.title=t;b.setAttribute('aria-label','切换封面至'+t);b.onclick=()=>change(i);$('slides').appendChild(b)
 })
 $('back').onclick=()=>change(index-1)
 $('forward').onclick=()=>change(index+1)
 $('cover-name').onclick=()=>openImage(frames[index][0],frames.map(q=>q[0]))
 change(0)
}
export function setupAlbum(){
 gestures();home()
 let cat='全部'
 const draw=()=>{
  const term=$('picquery').value
  const filtered=photos.filter(p=>(cat==='全部'||cat===p.group)&&matches(term,[p.id,p.name,...p.links.flatMap(id=>[id,P[id].title,P[id].aliases])].join(' ')))
  const seq=filtered.map(p=>p.id)
  $('pictures').replaceChildren(...filtered.map(p=>tile(p,seq)))
  set('found',filtered.length+' / '+photos.length+' 张')
  if(!seq.length){
   const msg=mk('div','empty','这个分类下没有匹配的机位。<button>清空搜索和分类</button>')
   msg.querySelector('button').onclick=()=>{$('picquery').value='';$('picgroups').firstElementChild.click()}
   $('pictures').appendChild(msg)
  }
 }
 filterBar('picgroups',['全部',...categories],cat,x=>{cat=x;draw()})
 $('picquery').oninput=draw
 return ()=>{if(!loaded){draw();loaded=true}}
}
