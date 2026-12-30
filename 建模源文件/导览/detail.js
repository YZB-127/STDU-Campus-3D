/* Read a single native-resolution landmark without a server. Geometry,
 * compressed base64 and GPU buffers are released when the viewer leaves it. */
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
function request(code){
 return new Promise((resolve,reject)=>{
  const script=document.createElement('script')
  script.src='./导览资源/单体/'+code+'.js'
  script.onload=()=>{
   script.remove()
   const data=window.__STDU_DETAIL__?.[code]
   if(data)delete window.__STDU_DETAIL__[code]
   if(!data)return reject(new Error('缺少'+code+'的单体数据'))
   resolve(data)
  }
  script.onerror=()=>{script.remove();reject(new Error('未找到单体文件'))}
  document.head.appendChild(script)
 })
}
async function decode(code,bytes){
 const data=await request(code)
 const buffer=typeof Uint8Array.fromBase64=='function'?Uint8Array.fromBase64(data):Uint8Array.from(atob(data),c=>c.charCodeAt(0))
 const plain=new Blob([buffer]).stream().pipeThrough(new DecompressionStream('gzip'))
 const bin=await new Response(plain).arrayBuffer()
 if(bin.byteLength!==bytes)throw new Error('单体数据不完整')
 const gltf=await new GLTFLoader().parseAsync(bin,'')
 const group=gltf.scene,ctrl=group.children.find(o=>o.userData.code===code)
 const origin=ctrl?.userData?.originGltf
 if(!origin||origin.length!==3||!origin.every(Number.isFinite))throw new Error('单体原点有误')
 group.position.fromArray(origin)
 group.updateMatrixWorld(true)
 group.traverse(o=>{
  if(!o.isMesh)return
  const mat=o.material
  mat.flatShading=true
  o.castShadow=!mat.transparent
  o.receiveShadow=true
  // No environment map is required. Keep highlights on dark frames subtle.
  if(mat.transparent){mat.depthWrite=false;o.renderOrder=1}
  if(!o.geometry.boundingSphere)o.geometry.computeBoundingSphere()
  mat.needsUpdate=true
 })
 return group
}
function recycle(group){
 const geometry=new Set(),mats=new Set()
 group.removeFromParent()
 group.traverse(o=>{if(o.isMesh){geometry.add(o.geometry);mats.add(o.material)}})
 geometry.forEach(g=>g.dispose())
 mats.forEach(m=>m.dispose())
}
export function singleAsset(scene,host,assets,redraw){
 let key=null,active=null,ticket=0,isolated=false,status=null
 const label=host.querySelector('#assetState')
 function announce(state){
  status=state
  label.hidden=!state
  label.textContent=state==='loading'?'载入精修网格…':state==='basic'?'单体文件不可用，显示轻量版':state==='ready'?(isolated?'精修单体 · ':'精修楼体 · ')+key:''
  if(state){
   host.dataset.solo=state;host.dataset.asset=key
   host.dataset.mode=isolated?'isolated':'street'
  }else{delete host.dataset.solo;delete host.dataset.asset;delete host.dataset.mode}
 }
 async function show(code,solo){
  const next=code&&assets[code]?code:null
  isolated=!!solo
  if(next===key){announce(status);return}
  const n=++ticket
  if(active){recycle(active);active=null}
  key=next
  if(!next){announce(null);return}
  announce('loading')
  try{
   const ob=await decode(next,assets[next].bytes)
   if(ticket!==n){recycle(ob);return}
   active=ob
   scene.add(ob)
   announce('ready')
   redraw()
  }catch(e){
   if(ticket!==n)return
   announce('basic')
   redraw()
  }
 }
 return {
  show,has:code=>active!==null&&code===key,
  leaves(show){if(key==='H01')active?.traverse(o=>{if(o.userData?.foliage===true)o.visible=show})},
  light(){active?.traverse(o=>{if(o.isMesh)o.material.needsUpdate=true})}
 }
}
