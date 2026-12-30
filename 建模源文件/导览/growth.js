/* A scrubbable assembly of the original meshes. Heights are never rescaled. */
import * as T from 'three'
import {LineSegments2} from 'three/addons/lines/LineSegments2.js'
import {LineSegmentsGeometry} from 'three/addons/lines/LineSegmentsGeometry.js'
import {LineMaterial} from 'three/addons/lines/LineMaterial.js'
import loops from './轮廓.json'
const sat=t=>Math.min(1,Math.max(0,t))
const smooth=t=>(t=sat(t),t*t*(3-2*t))
const location=(x,y,z)=>new T.Vector3(x,y,z)
const phase={
 W09:[3.24,1.86],W06:[4.15,1.74],W01:[4.78,3.61],W10:[5.3,1.83],W05:[5.83,3.32],F03:[5.95,1.91],F04:[6.24,2.73],F05:[6.56,2.07],
 A01:[8.0,1.98],A03:[9.26,2.36],A04:[9.48,2.16],A02:[10.14,2.61],A05:[11.28,2.77],
 C01:[11.89,2.4],B01:[12.49,2.71],B02:[14.5,3.96],B03:[14.1,2.94],
 H01:[12.1,1.62],B04:[15.51,1.98],B05:[16.56,2.1],B06:[14.43,1.9],
 D01:[18.88,3.48],D02:[18.24,2.28],D05:[16.33,2],N05:[21.91,1.75],N07:[2.81,1.6],
 R01:[24.01,3.71],R02:[24.58,3.44],R03:[26.32,1.01],R04:[26.57,1.02],L08:[26.19,1.83]
}
function timetable(code){
 if(phase[code])return phase[code]
 const n=Number(code.slice(1)),g=code[0]
 if(g==='G')return [6.9+.31*(6-n),1.32+.1*n]
 if(g==='C')return [11.58+.57*n,2.26]
 if(g==='F')return [9.24+.43*n,2.22]
 if(g==='H')return [21.29+.224*n,1.64]
 if(g==='E')return [18.72+.174*(n-4),1.91]
 if(g==='D')return [16.19+.233*n,2.51]
 if(g==='M')return [16.42+.669*n,2.38]
 if(g==='N')return [20.81+.338*n,n===4?3.95:2.17]
 if(g==='J'&&n!==1)return [20.89+.45*n,1.28]
 if(['K06','L06','L07'].includes(code))return [22.27+.158*n,1.84]
 return [2.64,2.2]
}
const title=t=>t<3.53?'校园线稿':t<7.07?'西门与 18 栋':t<9.84?'实训场与南门':t<13.43?'一教与图书馆':t<16.96?'实验楼与基教':t<20.37?'春晖楼与生活区':t<24.19?'球场与庭院':t<28.37?'树木与列车':'校本部全景'
function canvasPart(points){
 const shape=new T.Shape(points.map(([x,z])=>new T.Vector2(x,-z)))
 const paper=new T.Mesh(new T.ShapeGeometry(shape),new T.MeshBasicMaterial({color:0xfaf9f0,depthWrite:false,transparent:true,side:T.DoubleSide}))
 paper.rotation.x=-Math.PI/2;paper.position.y=.36;paper.renderOrder=31
 return paper
}
function inkpaths(extended){
 const group=new T.Group()
 const plan=canvasPart([[-239.8,-196.5],[662.8,-196.5],[662.8,329.5],[-317.05,329.5]])
 const extra=canvasPart([[-117.77,-196.5],[-77.8,-374.3],[987.173,-374.3],[987.173,-138.82],[662.8,-138.82],[662.8,-196.5]])
 group.add(plan)
 if(extended)group.add(extra)
 const lines=[]
 const palette=[0x1c3a40,0x4f6666,0x9aa69d,0xb45b3e,0x24464b]
 const widths=[1.61,1.11,.89,.99,1.39]
 const bands=[[],[],[],[],[]]
 for(const [code,t,arr]of loops){
  if(code[0]==='N'&&!extended)continue
  const row=bands[t]
  for(let i=2;i<arr.length;i+=2)row.push(arr[i-2]*.02,.49,arr[i-1]*.02,arr[i]*.02,.49,arr[i+1]*.02)
 }
 for(const [id,points]of bands.entries()){
  const geometry=new LineSegmentsGeometry().setPositions(points)
  const color=palette[id]
  const material=new LineMaterial({color,linewidth:widths[id],alphaToCoverage:true,depthWrite:false,transparent:true})
  const part=new LineSegments2(geometry,material)
  part.frustumCulled=false
  part.renderOrder=33+id
  const count=points.length/6
  lines.push({material,geometry,id,count})
  group.add(part)
 }
 return {
  group,update(t){
   group.visible=t<22.58
   plan.material.opacity=extra.material.opacity=1-smooth((t-2.84)/2.91)
   plan.visible=extra.visible=t<5.75
   for(const {material,geometry,id,count} of lines){
    const reveal=[1,.15+.85*sat(t/1.59),sat((t-.27)/1.73),sat((t-1.33)/1.76),sat((t-.63)/1.98)][id]
    geometry.instanceCount=Math.round(count*reveal)
    material.opacity=id>=3?(1-.652*smooth((t-3.03)/2.37))*(1-smooth((t-19.55)/3)):(1-smooth((t-3.11)/2.65))
   }
  },dispose(){
   for(const {geometry,material}of lines){geometry.dispose();material.dispose()}
   for(const p of [plan,extra]){p.geometry.dispose();p.material.dispose()}
  }
 }
}

export function sequence({scene,rend,meshes,ctl,camera,ext,doPose,overview,refresh}){
 const sheets=inkpaths(ext)
 scene.add(sheets.group)
 const prior=rend.localClippingEnabled
 rend.localClippingEnabled=true
 let held=false,closed=false
 const hold=()=>{held=true}
 ctl.addEventListener('start',hold)
 const start=location(0,0,0),look=location(0,0,0)
 const cut=[new T.Plane(location(0,1,0),.02)]
 const rows=meshes.map(m=>{
  if(!m.geometry.boundingBox)m.geometry.computeBoundingBox()
  const code=m.userData.code
  const [t,d]=timetable(code)
  const height=m.geometry.boundingBox.max.y+.37
  const fixed=['L01','J01','K01','K02','K03','K04','K05','L03','L04','L05','N07','W02','W07','W08'].includes(code)
  return {code,m,y:m.position.y,visible:m.visible,t,d,height,fixed,plinth:code==='L01',clipping:m.material.clippingPlanes,clipShadow:m.material.clipShadows}
 })
 const old={target:ctl.target.clone(),eye:camera.position.clone()}
 function update(t){
  if(closed)return
  sheets.update(t)
  for(const q of rows){
   const {m,y,t:a,d,height,fixed,plinth}=q
   const pct=smooth((t-a)/d)
   m.visible=q.visible&&(plinth||(fixed?t>=2.86:pct>0))
   if(!m.visible||fixed)continue
   const moving=pct<1
   m.position.y=y-(1-pct)*height
   const planes=moving?cut:q.clipping
   if(m.material.clippingPlanes!==planes){
    m.material.clippingPlanes=planes
    m.material.clipShadows=moving||q.clipShadow
    m.material.needsUpdate=true
   }
  }
  if(!held){
   const flat=overview(true),final=overview(false)
   const a=flat.origin.distanceTo(flat.target),b=final.origin.distanceTo(final.target)
   const alt=1.543-.797*smooth((t-.9)/19.2)
   const az=-.062*smooth(t/7)+.28*smooth((t-3.1)/26.2)
   const aspect=camera.aspect
   const room=aspect<.91?1.012:aspect>1.74?1.14:1.074
   const dist=(a+(b-a)*smooth(t/20.5))*room
   look.lerpVectors(flat.target,final.target,t/30)
   look.z-=24*(1-smooth(t/11))
   if(aspect>1.74)look.z+=6.4
   start.set(Math.sin(az)*Math.cos(alt)*dist,Math.sin(alt)*dist,Math.cos(az)*Math.cos(alt)*dist).add(look)
   doPose({origin:start,target:look})
  }
  rend.shadowMap.needsUpdate=true
  refresh()
  return title(t)
 }
 function end(restore=true){
  if(closed)return
  closed=true
  ctl.removeEventListener('start',hold)
  scene.remove(sheets.group);sheets.dispose()
  for(const q of rows){
   const m=q.m
   m.visible=q.visible;m.position.y=q.y
   m.material.clippingPlanes=q.clipping
   m.material.clipShadows=q.clipShadow
   m.material.needsUpdate=true
  }
  rend.localClippingEnabled=prior
  rend.shadowMap.needsUpdate=true
  if(restore)doPose({origin:old.eye,target:old.target})
  refresh()
 }
 return {update,end,hold,reset(){held=false}}
}
