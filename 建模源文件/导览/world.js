/* Offline, on-demand three.js viewport. The GPU stays idle between user actions. */
import * as T from 'three'
import {sequence} from './growth'
import {singleAsset} from './detail'
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
import {OrbitControls} from 'three/addons/controls/OrbitControls.js'
const v=(x,y,z)=>new T.Vector3(x,y,z)
const clamp=(n,a,b)=>Math.min(b,Math.max(a,n))
const rad=Math.PI/180, mobile=()=>innerWidth<769
const waitPaint=()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))
const fetchModel=()=>new Promise((yes,no)=>{
 if(window.__CAMPUS_ASSET__)return yes()
 let sc=document.createElement('script')
 sc.src='./导览资源/模型数据.js'
 sc.onload=()=>{sc.remove();yes()}
 sc.onerror=()=>{sc.remove();no(new Error('找不到模型数据文件'))}
 document.head.appendChild(sc)
})
async function extract(){
 await fetchModel()
 let bin=window.__CAMPUS_ASSET__
 if(!bin)throw new Error('模型数据未载入')
 const raw=typeof Uint8Array.fromBase64=='function'?Uint8Array.fromBase64(bin):Uint8Array.from(atob(bin),c=>c.charCodeAt(0))
 window.__CAMPUS_ASSET__=undefined
 if(typeof DecompressionStream=='undefined')throw new Error('浏览器缺少本地解压支持')
 const stream=new Blob([raw]).stream().pipeThrough(new DecompressionStream('gzip'))
 return new Response(stream).arrayBuffer()
}
export async function launch(canvasBox,actions){
 const canvas=canvasBox.querySelector('canvas'),ctx=canvas.getContext('webgl2',{alpha:true,antialias:true,powerPreference:'high-performance'})
 if(!ctx)throw new Error('此浏览器未启用 WebGL 2')
 canvas.style.width='100%';canvas.style.height='100%'
 const rend=new T.WebGLRenderer({canvas,context:ctx,antialias:true,alpha:true,powerPreference:'high-performance',logarithmicDepthBuffer:true})
 const info=ctx.getExtension('WEBGL_debug_renderer_info')
 const device=info?ctx.getParameter(info.UNMASKED_RENDERER_WEBGL):''
 const swift=/swiftshader|llvmpipe|microsoft basic render/i.test(device)
 const fast=!swift&&rend.capabilities.maxTextureSize>=4096
 const noAnim=matchMedia('(prefers-reduced-motion:reduce)').matches||swift
 rend.outputColorSpace=T.SRGBColorSpace
 rend.setClearColor(0,0)
 rend.shadowMap.enabled=fast
 rend.shadowMap.type=T.PCFSoftShadowMap
 rend.shadowMap.autoUpdate=false
 rend.shadowMap.needsUpdate=true
 const scene=new T.Scene(),camera=new T.PerspectiveCamera(34,1,.4,5600)
 const ctl=new OrbitControls(camera,canvas)
 ctl.minDistance=10
 ctl.maxDistance=3890
 ctl.minPolarAngle=.004
 ctl.maxPolarAngle=1.891
 ctl.enableDamping=false
 ctl.screenSpacePanning=false
 ctl.zoomToCursor=true
 ctl.zoomSpeed=1.2
 ctl.rotateSpeed=.625
 ctl.panSpeed=.94
 ctl.mouseButtons.LEFT=T.MOUSE.ROTATE
 ctl.mouseButtons.RIGHT=T.MOUSE.PAN
 ctl.touches.ONE=T.TOUCH.ROTATE
 ctl.touches.TWO=T.TOUCH.DOLLY_PAN
 const hemi=new T.HemisphereLight(0xe8f1ff,0x9eabba,1.64)
 const sun=new T.DirectionalLight(0xfff0d9,2.68)
 const rim=new T.DirectionalLight(0xdbe8ff,.515)
 const floor=new T.Mesh(new T.PlaneGeometry(5500,5500),new T.ShadowMaterial({opacity:.16,color:0x294354}))
 floor.rotation.x=-Math.PI/2;floor.position.y=-9.27;floor.receiveShadow=true;floor.visible=fast
 rim.position.set(190,140,-340)
 sun.position.set(-326,1230,642)
 sun.target.position.set(275,0,12)
 sun.castShadow=fast
 const lens=sun.shadow.camera
 Object.assign(lens,{left:-746,right:746,bottom:-655,top:655,near:320,far:2580})
 lens.updateProjectionMatrix()
 const px=Math.min(mobile()?2048:4096,rend.capabilities.maxTextureSize)
 sun.shadow.mapSize.set(px,px)
 sun.shadow.bias=-.000078;sun.shadow.normalBias=.189;sun.shadow.radius=1.92
 scene.add(hemi,rim,sun,sun.target,floor)
 const blue=new T.Color(0x1f5a67),orange=new T.Color(0xc34c31)
 let w=0,h=0,ready=false,live=true,trees=true,ext=false,alone=false,lit=fast
 let current=null,ani=null,frame=0,locked=false,lastPin=null,lastMouse=null
 const meshes=[],pool=new Map(),places=actions.places
 const ray=new T.Raycaster(),pointer=new T.Vector2()
 const bearing=()=>ctl.getAzimuthalAngle()
 const updatePin=()=>{
  actions.compass(bearing()/rad)
  if(!current||alone){if(lastPin)actions.pin(null);lastPin=null;return}
  const point=v(current.at[0],current.height+2,current.at[1]).project(camera)
  if((current.view?.length>=7&&camera.position.distanceTo(ctl.target)<58)||Math.abs(point.x)>.97||Math.abs(point.y)>.94||Math.abs(point.z)>1){actions.pin(null);lastPin=null;return}
  lastPin=current
  actions.pin(current,(point.x+1)*.5*w,(1-point.y)*.5*h)
 }
 const draw=()=>{
  if(!ready||!live||w<1||h<1||ctx.isContextLost())return
  if(!locked){
   locked=true
   const target=ctl.target
   target.x=clamp(target.x,-320,ext?1010:682)
   target.z=clamp(target.z,ext?-392:-220,355)
   target.y=clamp(target.y,.012,107)
   camera.position.y=Math.max(1.88,camera.position.y)
   camera.near=Math.max(.16,Math.min(5,camera.position.distanceTo(ctl.target)*.005))
   camera.updateProjectionMatrix()
   camera.updateMatrixWorld();rend.render(scene,camera)
   updatePin();locked=false
  }
 }
 function refresh(){
  if(frame||!live)return
  frame=requestAnimationFrame(()=>{frame=0;draw()})
 }
 const singleViews={B02:[-.57,.40],E15:[-1.09,.44],E16:[-1.06,.46],E17:[-1.09,.41],A02:[-.44,.47],C01:[-.49,.40],D01:[-.48,.35],D02:[-.40,.42],A01:[-.38,.34],H01:[.44,.68]}
 // Reuse the photographic positions and focal lengths from the Blender atlas.
 const studies={
  B02:[['南门',115],['北门',114],['竖窗',127],['拱顶',128]],
  E15:[['正门',117],['连廊',118]],E16:[['西门',119],['长檐',120]],
  E17:[['门厅',122]],A02:[['门廊',124]],C01:[['石阶',123]],
  D01:[['柱廊',125]],D02:[['红星',126]],A01:[['门楣',18]],H01:[['世纪钟',55]]
 }
 const shots=canvasBox.querySelector('#assetViews')
 let picked='',building=null
 function setView(key){
  picked=key
  for(const b of shots.children)b.setAttribute('aria-pressed',String(key===b.dataset.view))
 }
 function showView(key){
  if(!alone||!studies[current?.code])return
  const slide=actions.shots[key]
  setView(key);freeze()
  if(!slide){
   camera.fov=29;camera.updateProjectionMatrix()
   ctl.maxPolarAngle=1.55
   doPose(frameAsset(current,false))
   return
  }
  const vector=([e,s,z])=>v(e,z,s)
  const origin=vector(slide.eye),target=vector(slide.aim)
  // Leave room for the entry on upright displays, without an extreme wide angle.
  const fit=18/slide.lens/clamp(camera.aspect,.78,1.54)
  const slope=Math.min(.965,fit)
  camera.fov=2*Math.atan(slope)/rad;camera.updateProjectionMatrix()
  origin.sub(target).multiplyScalar(fit/slope).add(target)
  ctl.maxPolarAngle=1.891
  lightBox(target.x,target.z,90)
  doPose({origin,target})
 }
 function showMenu(code){
  shots.hidden=!studies[code]||!actions.assets?.[code]
  if(!shots.hidden&&building!==code){
   building=code
   shots.replaceChildren()
   for(const [name,n] of [['全貌',0],...studies[code]]){
    const btn=document.createElement('button'),key=n?'P'+n:''
    btn.textContent=name;btn.dataset.view=key
    btn.title=key?key+' '+actions.shots[key].name:'恢复单体全貌'
    btn.onclick=()=>showView(key)
    shots.append(btn)
   }
  }
  setView('')
 }
 function lensFor(p){
   if(alone&&singleViews[p?.code])return 29
   const lens=p?.view?.[4]||34
   // A measured eye point must stay ahead of the trees on the far verge.
   // Widen the lens on narrow screens instead of moving into the canopy.
   if(p?.view?.length>=7){
    const f=Math.tan(lens*rad/2),ratio=Math.max(camera.aspect,.42)
    const upright=p.view[2]>50
    return clamp(2*Math.atan(f*Math.max(1,(upright?1.18:1.43)/ratio))/rad,lens,upright?86:104)
   }
   return p?.view?.[2]&&p.view[2]<=46?clamp(1.24*lens/Math.max(camera.aspect,.32),lens,78):34
 }
 function size(){
  w=canvasBox.clientWidth;h=canvasBox.clientHeight
  if(w<1||h<1)return
  const previous=camera.aspect
  camera.aspect=w/h
  if(ready&&alone&&picked){
   if(Math.abs(previous-camera.aspect)>.01)showView(picked)
  }else{
   camera.fov=lensFor(current);camera.updateProjectionMatrix()
   if(ready&&alone&&singleViews[current?.code]&&Math.abs(previous-camera.aspect)>.18)select(current,true)
  }
  rend.setPixelRatio(Math.min(Math.max(1.5,window.devicePixelRatio||1),mobile()?1.5:1.94,Math.sqrt((swift?805000:3650000)/(w*h))))
  rend.setSize(w,h,false);refresh()
 }
 const watcher=new ResizeObserver(size);watcher.observe(canvasBox)
 size()
 const full=singleAsset(scene,canvasBox,actions.assets||{},apply)
 function apply(){
  const seen=alone&&current
  floor.position.y=seen&&singleViews[current.code]?-.018:-9.27
  full.leaves(trees)
  for(const m of meshes){
   let k=m.userData.code
   m.visible=!full.has(k)&&(seen?k===current.code:((ext||m.userData.zone!=='扩展')&&(trees||!['R01','R02'].includes(k))))
   m.material.emissive.set(0)
   if(current&&k===current.code&&!seen)m.material.emissive.copy(orange).multiplyScalar(.049)
  }
  rend.shadowMap.needsUpdate=true
  refresh()
 }
 function lightBox(x,z,span){
  if(!lit)return
  const s=clamp(span,90,815)
  sun.target.position.set(x,0,z)
  sun.position.copy(sun.target.position).add(v(-633,1260,585))
  Object.assign(lens,{left:-s,right:s,bottom:-s*.91,top:s*.91})
  lens.updateProjectionMatrix();sun.shadow.normalBias=Math.max(.038,.159*s/570)
  sun.shadow.bias=-Math.max(.000019,.000064*s/570)
  rend.shadowMap.needsUpdate=true
 }
 function pose(target,dist,az,angle){
  const [x,y,z]=target,flat=Math.cos(angle)*dist
  return {origin:v(x+flat*Math.sin(az),y+Math.sin(angle)*dist,z+flat*Math.cos(az)),target:v(x,y,z)}
 }
 function overview(top=false){
  const span=ext?1360:1020,depth=ext?743:565,x=ext?335:171,z=ext?-15:66
  const az=top?0:.218,alt=top?1.566:.746
  const height=(depth*Math.cos(az)+span*Math.sin(az))*Math.sin(alt)+112*Math.cos(alt)
  const width=span*Math.cos(az)+depth*Math.sin(az)
  const aspect=Math.max(.33,camera.aspect)
  const d1=width/(2*Math.tan(camera.fov*rad/2)*aspect)
  const d2=height/(2*Math.tan(camera.fov*rad/2))
  const distance=Math.max(d1*1.09,d2*1.18)+(top?0:145)
  ctl.maxDistance=Math.max(3400,distance*1.52)
  return pose([x,0,z+24],distance,az,alt)
 }
 function doPose(q){
  ctl.target.copy(q.target);camera.position.copy(q.origin)
  ctl.update();refresh()
 }
 function freeze(){if(ani)cancelAnimationFrame(ani);ani=null}
 function fly(to,quick=false){
  freeze()
  if(!live||quick||noAnim){doPose(to);return}
  const from=ctl.target.clone(),a=camera.position.clone().sub(from),b=to.origin.clone().sub(to.target)
  const sa=new T.Spherical().setFromVector3(a),sb=new T.Spherical().setFromVector3(b)
  const delta=Math.atan2(Math.sin(sb.theta-sa.theta),Math.cos(sb.theta-sa.theta))
  const start=performance.now(),duration=clamp(410+.33*from.distanceTo(to.target)+Math.abs(sb.radius-sa.radius)*.108,375,980)
  const interpolate=(a,b,t)=>a*(1-t)+b*t
  function step(now){
   let t=clamp((now-start)/duration,0,1)
   const ease=t*t*(3-2*t)
   const radius=interpolate(sa.radius,sb.radius,ease)+.075*from.distanceTo(to.target)*Math.sin(ease*Math.PI)
   const angle=interpolate(sa.phi,sb.phi,ease)
   const pt=from.clone().lerp(to.target,ease)
   doPose({target:pt,origin:v().setFromSphericalCoords(radius,angle,sa.theta+delta*ease).add(pt)})
   ani=t<1?requestAnimationFrame(step):null
  }
  ani=requestAnimationFrame(step)
 }
 // Fit the complete building after hiding its surroundings. For deep wings and
 // tall towers the projected coordinates change with depth. Intersect all
 // horizontal and vertical frustum constraints to choose the smallest safe range.
 function frameAsset(p,top){
  const mesh=pool.get(p.code)
  if(!mesh||!singleViews[p.code])return null
  const [az,alt]=top?[0,1.55]:singleViews[p.code]
  mesh.updateWorldMatrix(true,false)
  const box=new T.Box3().setFromObject(mesh),center=box.getCenter(v())
  const back=pose([0,0,0],1,az,alt).origin
  const right=v().crossVectors(v(0,1,0),back).normalize(),up=v().crossVectors(back,right)
  const matrix=new T.Matrix4().makeBasis(right,up,back).setPosition(center).invert().multiply(mesh.matrixWorld)
  let u0=Infinity,u1=-Infinity,v0=Infinity,v1=-Infinity
  const y=Math.tan(camera.fov*rad/2),fx=y*camera.aspect*(mobile()?.785:.86),fy=y*(h<420?.62:mobile()?.70:.77)
  const attr=mesh.geometry.attributes.position,q=v()
  for(let i=0;i<attr.count;i++){
   q.fromBufferAttribute(attr,i).applyMatrix4(matrix)
   u0=Math.min(u0,q.x-fx*q.z);u1=Math.max(u1,q.x+fx*q.z)
   v0=Math.min(v0,q.y-fy*q.z);v1=Math.max(v1,q.y+fy*q.z)
  }
  const target=center.clone().addScaledVector(right,(u0+u1)/2).addScaledVector(up,(v0+v1)/2)
  const dist=Math.max(12,(u1-u0)/2/fx,(v1-v0)/2/fy)
  lightBox(center.x,center.z,Math.max(p.size*1.38,p.height*1.25,91))
  return pose(target.toArray(),dist,az,alt)
 }
 function select(p,quick=false,top=false){
  current=p||null
  camera.fov=lensFor(p)
  camera.updateProjectionMatrix()
  ctl.minDistance=alone&&singleViews[p?.code]?2.8:10
  ctl.maxPolarAngle=alone&&singleViews[p?.code]?1.55:current?.view?.length>=7?1.891:1.529
  if(!current)alone=false
  if(current&&current.ext)ext=true
  showMenu(alone&&current?current.code:null)
  // Load at most one full-resolution collection, including street context.
  // Its cheaper campus mesh remains available as the picking proxy.
  full.show(current?.code,alone)
  apply()
  const orbit=overview(top)
  lightBox(ext?334:171,ext?-22:66,ext?791:594)
  if(p){
   const study=alone&&frameAsset(p,top)
   if(study){fly(study,quick);return}
   const [az=.32,alt=.51,optDist,yLevel,_,aimE,aimS]=p.view||[]
   const target=[top?p.at[0]:(aimE??p.at[0]),yLevel??Math.max(1.6,p.height*.45),top?p.at[1]:(aimS??p.at[1])]
   let dist=Math.max(42,p.size*(mobile()?2.02:1.80),p.height*2.72,p.size/(Math.max(.26,camera.aspect)*.51))
   if(optDist)dist=optDist*(p.view.length>=7||optDist<=46?1:Math.max(1,Math.min(2.24,1.16/camera.aspect)))
   if(top&&p.view?.length>=7)dist=Math.max(p.size*1.61,1.7*p.height,dist)
   if(!top&&p.view?.length>=7&&lit)lightBox(target[0],target[2],Math.max(92,optDist*1.44))
   fly(pose(target,dist,top?0:az,top?1.555:alt),quick)
  }else fly(orbit,quick)
 }
 ctl.addEventListener('change',refresh)
 ctl.addEventListener('start',freeze)
 const clickable=m=>(m.visible||full.has(m.userData.code))&&places[m.userData.code]&&!['L03','L04','H10','W07','W08'].includes(m.userData.code)
 canvas.addEventListener('pointerdown',ev=>{
  if(ev.isPrimary&&ev.button===0)lastMouse=[ev.clientX,ev.clientY,performance.now()]
  else lastMouse=null
 })
 canvas.addEventListener('pointerup',ev=>{
  if(!live||!ready||!lastMouse||ev.button!==0||alone)return
  const [x,y,start]=lastMouse;lastMouse=null
  if(Math.hypot(ev.clientX-x,ev.clientY-y)>5||performance.now()-start>590)return
  const r=canvas.getBoundingClientRect()
  pointer.set((ev.clientX-r.left)*2/w-1,1-(ev.clientY-r.top)*2/h)
  ray.setFromCamera(pointer,camera)
  const hits=ray.intersectObjects(meshes.filter(clickable),false)
  if(hits.length){
   const k=hits[0].object.userData.code
   if(places[k])actions.pick(k)
  }
 })
 canvas.addEventListener('webglcontextlost',ev=>{ev.preventDefault();live=false;freeze();actions.lost()})
 canvas.addEventListener('webglcontextrestored',()=>{live=true;rend.shadowMap.needsUpdate=true;refresh()})
 canvas.addEventListener('contextmenu',e=>e.preventDefault())
 actions.message('读取本地模型')
 const bytes=await extract()
 actions.message('组装楼体与场地')
 await waitPaint()
 const gltf=await new GLTFLoader().parseAsync(bytes,'')
 gltf.scene.traverse(o=>{
  if(!o.isMesh)return
  meshes.push(o);pool.set(o.userData.code,o)
  o.material=o.material.clone()
  if(!o.geometry.attributes.normal)o.geometry.computeVertexNormals()
  o.material.flatShading=true;o.material.roughness=.97;o.material.metalness=0
  o.material.side=T.DoubleSide;o.material.shadowSide=T.DoubleSide;o.material.needsUpdate=true
  o.castShadow=true;o.receiveShadow=true;o.geometry.computeBoundingSphere()
 })
 if(meshes.length<90)throw new Error('三维分组未完整载入')
 scene.add(gltf.scene)
 actions.message('准备校园视图')
 await waitPaint()
 ready=true
 size()
 return {
  select,resize:size,fast,
  sequence(){
   freeze()
   return sequence({scene,rend,meshes,ctl,camera,ext,doPose,overview,refresh})
  },
  wake(active){live=active;if(!live){freeze();return}size();refresh()},
  config(opt){
   if(typeof opt.ext=='boolean')ext=opt.ext
   if(typeof opt.trees=='boolean')trees=opt.trees
   if(typeof opt.alone=='boolean')alone=opt.alone
   if(typeof opt.lit=='boolean'&&fast){lit=opt.lit;full.light();floor.visible=lit;sun.castShadow=lit;rend.shadowMap.enabled=lit;meshes.forEach(m=>{m.material.needsUpdate=true})}
   apply()
  },
  zoom(f){
   freeze();let d=camera.position.clone().sub(ctl.target);d.setLength(clamp(d.length()/f,ctl.minDistance,ctl.maxDistance))
   camera.position.copy(ctl.target).add(d);ctl.update();refresh()
  },
  turn(a){
   freeze();const d=camera.position.clone().sub(ctl.target).applyAxisAngle(v(0,1,0),a*rad)
   fly({origin:ctl.target.clone().add(d),target:ctl.target.clone()})
  },
  north(){const d=camera.position.distanceTo(ctl.target);fly(pose(ctl.target.toArray(),d,0,1.564))},
  count:meshes.length
 }
}
window.STDU_VIEW={launch}
