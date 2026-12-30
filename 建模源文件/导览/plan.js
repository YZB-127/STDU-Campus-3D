/* Orthographic plan. Anchors are always recomputed in projected metres at the current scale. */
export function createPlan(node,{places,photos,pick,hires}){
 const $=id=>document.getElementById(id)
 const art=$('map-img'),base=$('sheet'),box=$('markers'),bar=$('mapscale')
 let w=0,h=0,e=174,s=66,ppm=1,z=1,minimum=1,full=false,current='',shown=true,panning=false,anim=0,hi=false,expanded=null
 let elements=places.map(p=>{
  const b=document.createElement('button');b.className='pin'
  b.setAttribute('aria-label',p.title);b.dataset.pin=p.code
  b.innerHTML='<i></i><b>'+p.title+'</b>'
  b.addEventListener('click',ev=>{ev.stopPropagation();pick(p.code)})
  box.appendChild(b)
  return {p,b,wide:Math.max(54,p.title.replace(/\s/g,'').length*12.6+21)}
 }).sort((a,b)=>b.p.pin-a.p.pin)
 const clamp=(x,a,b)=>Math.max(a,Math.min(b,x))
 const which=()=>photos[full?'P76':'P02']
 function loadImage(){
  const cam=which(),id=cam.id
  hi=false
  art.src='./导览资源/大图/'+id+'.webp';art.alt=cam.name
  const image=new Image()
  image.onload=()=>{if(which().id===id){art.src=image.src;hi=true}}
  image.src=hires(cam)
 }
 function update(){
  if(!w||!h||!node.clientWidth)return
  const cam=which(),m=cam.scale
  ppm=minimum*z
  const sw=m*ppm,sh=sw*.6
  const dx=clamp((cam.aim[0]-e)*ppm, -Math.max(0,(sw-w)/2+w*.22),Math.max(0,(sw-w)/2+w*.22))
  const dy=clamp((cam.aim[1]-s)*ppm, -Math.max(0,(sh-h)/2+h*.22),Math.max(0,(sh-h)/2+h*.22))
  e=cam.aim[0]-dx/ppm;s=cam.aim[1]-dy/ppm
  const ox=(w-sw)*.5+dx,oy=(h-sh)*.5+dy
  base.style.width=sw+'px';base.style.height=sh+'px'
  base.style.transform='translate3d('+ox+'px,'+oy+'px,0px)'
  let interval=([500,200,100,50,25,10,5,2,1].find(i=>i*ppm<=108)||1)
  bar.dataset.m=interval+' m';bar.style.width=interval*ppm+'px'
  const occ=[],placed=[]
  const crowded=(x,y,m,n)=>occ.some(r=>x+m>r[0]&&x-m<r[2]&&y+n>r[1]&&y-n<r[3])
  const mini=w<580
  const order=current?elements.slice().sort((a,b)=>Number(b.p.code===current)-Number(a.p.code===current)):elements
  for(const {p,b,wide}of order){
   const live=p.code===current
   let x=(p.at[0]-e)*ppm+w*.5,y=(p.at[1]-s)*ppm+h*.5
   const threshold=p.pin===3?0:p.pin===2?.92:p.pin===1?1.68:2.6
   let hide=!live&&(!shown||ppm<threshold||x<8||x>w-8||y<18||y>h-10||crowded(x,y,9,9)||placed.some(q=>Math.hypot(q[0]-x,q[1]-y)<(mini?26:21)))
   if(!full&&p.ext)hide=true
   b.hidden=hide;if(hide)continue
   placed.push([x,y]);occ.push([x-8,y-8,x+8,y+8])
   let label=live||((ppm>1.85||p.pin>1||ppm>1.38)&&x>wide*.5&&x<w-wide*.5&&y>44&&!crowded(x,y-23,wide*.5,14))
   if(label)occ.push([x-wide*.5,y-42,x+wide*.5,y-9])
   b.classList.toggle('labeled',label);b.classList.toggle('chosen',live)
   b.setAttribute('aria-pressed',String(live))
   b.style.left=x.toFixed(2)+'px';b.style.top=y.toFixed(2)+'px'
  }
 }
 function bounds(){
  if(!node.clientWidth||!node.clientHeight)return
  w=node.clientWidth;h=node.clientHeight
  let m=which().scale
  minimum=Math.min(Math.max(1,w-12)/m,Math.max(1,h-68)/(m*.6))
  update()
 }
 function fly(cx,cy,nz,now=false){
  if(anim)cancelAnimationFrame(anim)
  if(now||matchMedia('(prefers-reduced-motion:reduce)').matches){e=cx;s=cy;z=nz;update();return}
  const start=performance.now(),a=e,b=s,q=z
  function r(t){
   let x=clamp((t-start)/455,0,1),u=x*x*(3-2*x)
   e=a+(cx-a)*u;s=b+(cy-b)*u;z=q+(nz-q)*u;update()
   anim=x<1?requestAnimationFrame(r):0
  }
  anim=requestAnimationFrame(r)
 }
 function zoom(f,x=w*.5,y=h*.5){
  if(anim)cancelAnimationFrame(anim)
  const nx=clamp(z*f,.8,Math.max(9,9.5/minimum))
  const a=(1/z-1/nx)/minimum
  e+=(x-w*.5)*a;s+=(y-h*.5)*a;z=nx;update()
 }
 function select(p,ext,now=false){
  const change=expanded!==ext
  full=ext;current=p?.code||''
  if(change){loadImage();expanded=full}
  bounds()
  const [a,b]=p?p.at:which().aim
  const newZ=p?clamp(Math.min(w/(p.size*2.28),h/(p.size*1.58))/minimum,1.48,Math.min(9,7.45/minimum)):1
  fly(a,b,newZ,now||change)
 }
 const touching=new Map()
 const local=ev=>{const box=node.getBoundingClientRect();return [ev.clientX-box.left,ev.clientY-box.top]}
 function coords(){
  const [a,b]=touching.values()
  if(!a)return null
  if(!b)return [a[0],a[1],0]
  return [(a[0]+b[0])/2,(a[1]+b[1])/2,Math.hypot(b[0]-a[0],b[1]-a[1])]
 }
 let last=null
 node.addEventListener('pointerdown',ev=>{
  if(ev.target.closest('button')||ev.button>0)return
  if(anim)cancelAnimationFrame(anim)
  node.setPointerCapture(ev.pointerId);touching.set(ev.pointerId,local(ev));last=coords()
 })
 node.addEventListener('pointermove',ev=>{
  if(!touching.has(ev.pointerId)||!last)return
  touching.set(ev.pointerId,local(ev))
  const curr=coords()
  e-=(curr[0]-last[0])/ppm;s-=(curr[1]-last[1])/ppm
  if(last[2]>0&&curr[2]>0)zoom(curr[2]/last[2],curr[0],curr[1]);else update()
  last=curr
 })
 for(const name of ['pointerup','pointercancel','lostpointercapture'])node.addEventListener(name,ev=>{touching.delete(ev.pointerId);last=coords()})
 node.addEventListener('wheel',ev=>{ev.preventDefault();zoom(Math.exp(-clamp(ev.deltaY*(ev.deltaMode?16:1),-240,240)*.0019),...local(ev))},{passive:false})
 node.addEventListener('dblclick',ev=>{if(!ev.target.closest('button'))zoom(1.55,...local(ev))})
 const ro=new ResizeObserver(bounds);ro.observe(node)
 return {select,zoom,resize:bounds,markers(x){shown=x;update()},pan(x,y){if(anim)cancelAnimationFrame(anim);e+=x/ppm;s+=y/ppm;update()}}
}
