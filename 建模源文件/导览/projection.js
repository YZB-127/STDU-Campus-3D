// Horizontal equirectangular, seam at the rear, texture centre faces the camera's level axis.
const tau=2*Math.PI
export const rad=Math.PI/180
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
export function basis(yaw,elevation,fov,w,h){
 const s=Math.sin(yaw),c=Math.cos(yaw),t=Math.sin(elevation),d=Math.cos(elevation)
 const f=Math.tan(fov*.5),a=f*w/h
 return {look:[s*d,t,c*d],right:[c,0,-s],up:[-s*t,d,-c*t],f,a,
  place(direction,pitch){
   const p=Math.cos(pitch),v=[p*Math.sin(direction),Math.sin(pitch),p*Math.cos(direction)]
   const z=dot(this.look,v)
   if(z<=.01)return null
   return [(1+dot(this.right,v)/(z*a))*w*.5,(1-dot(this.up,v)/(z*f))*h*.5]
  }}
}
const vertex=`#version 300 es
precision highp float;
out vec2 pos;
void main(){
 vec2 uv = vec2((gl_VertexID<<1)&2,gl_VertexID&2);
 pos=uv*2.-1.;
 gl_Position=vec4(pos,.0,1.);
}`
const fragment=`#version 300 es
precision highp float;
uniform sampler2D imageData;
uniform vec3 d0;
uniform vec3 dx;
uniform vec3 dy;
in vec2 pos;
out vec4 pixel;
void main(){
 vec3 ray=normalize(d0+dx*pos.x+dy*pos.y);
 vec2 uv=vec2(.5+atan(ray.x,ray.z)*.15915494309189535,.5-asin(clamp(ray.y,-1.,1.))*.3183098861837907);
 pixel=vec4(texture(imageData,uv).rgb,1.);
}`
function smallImage(source,m){
 const k=Math.min(1,m/source.naturalWidth)
 if(k===1)return source
 const c=document.createElement('canvas')
 c.width=Math.round(k*source.naturalWidth);c.height=Math.round(k*source.naturalHeight)
 const ctx=c.getContext('2d',{alpha:false});ctx.imageSmoothingQuality='high'
 ctx.drawImage(source,0,0,c.width,c.height);return c
}
function hardware(canvas,gl){
 function shader(type,src){
  const o=gl.createShader(type)
  gl.shaderSource(o,src);gl.compileShader(o)
  if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(o))
  return o
 }
 const program=gl.createProgram()
 gl.attachShader(program,shader(gl.VERTEX_SHADER,vertex))
 gl.attachShader(program,shader(gl.FRAGMENT_SHADER,fragment))
 gl.linkProgram(program)
 if(!gl.getProgramParameter(program,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(program))
 gl.useProgram(program)
 const param=['d0','dx','dy'].map(k=>gl.getUniformLocation(program,k))
 const tex=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,tex)
 for(const [field,value] of [[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.REPEAT],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,field,value)
 gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,false)
 gl.uniform1i(gl.getUniformLocation(program,'imageData'),0)
 return {
  mode:'webgl',
  set(image){
   const small=smallImage(image,gl.getParameter(gl.MAX_TEXTURE_SIZE))
   gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,small)
   if(gl.getError()!==gl.NO_ERROR)throw Error('纹理上传失败')
  },
  draw({look,right,up,f,a},w,h,active){
   const k=Math.min(devicePixelRatio||1,2,Math.sqrt((active?3000000:5800000)/(w*h)))
   const ww=Math.max(2,Math.round(w*k)),hh=Math.max(2,Math.round(h*k))
   if(canvas.width!==ww||canvas.height!==hh){canvas.width=ww;canvas.height=hh}
   gl.viewport(0,0,ww,hh)
   gl.uniform3fv(param[0],look)
   gl.uniform3fv(param[1],right.map(x=>x*a))
   gl.uniform3fv(param[2],up.map(x=>x*f))
   gl.drawArrays(gl.TRIANGLES,0,3)
  }
 }
}
// An exact perspective projection for browsers without WebGL2. Use fewer pixels while dragging.
function software(canvas){
 const ctx=canvas.getContext('2d',{alpha:false,willReadFrequently:false})
 const map=document.createElement('canvas'),read=map.getContext('2d',{alpha:false,willReadFrequently:true})
 let src=null,W=0,H=0,out=null
 return {mode:'canvas',
  set(image){
   W=map.width=Math.min(image.naturalWidth,4608);H=map.height=Math.floor(W*.5)
   read.drawImage(image,0,0,W,H)
   src=read.getImageData(0,0,W,H).data
   map.width=map.height=1
  },
  draw({look,right,up,f,a},w,h,active){
   let k=Math.min(1.6,Math.sqrt((active?140000:1500000)/(w*h)))
   const ww=Math.max(2,Math.round(w*k)),hh=Math.max(2,Math.round(h*k))
   if(!out||canvas.width!==ww||canvas.height!==hh){canvas.width=ww;canvas.height=hh;out=ctx.createImageData(ww,hh)}
   const pix=out.data,ux=W/tau,uy=H/Math.PI,s=src
   let n=0
   for(let j=0;j<hh;j++){
    const ry=(1-(j+.5)*2/hh)*f
    const x=look[0]+up[0]*ry,y=look[1]+up[1]*ry,z=look[2]+up[2]*ry
    for(let i=0;i<ww;i++){
     const rx=((i+.5)*2/ww-1)*a,dx=x+rx*right[0],dz=z+rx*right[2]
     const u=Math.atan2(dx,dz)*ux+W*.5-.5
     const v=Math.max(0,Math.min(H-1.0001,H*.5-.5-Math.atan2(y,Math.sqrt(dx*dx+dz*dz))*uy))
     const iu=Math.floor(u),iv=v|0,du=u-iu,dv=v-iv
     const l=4*(iv*W+(iu<0?W-1:iu)),r=4*(iv*W+(iu+1===W?0:iu+1)),ll=l+4*W,rr=r+4*W
     for(let ch=0;ch<3;ch++)pix[n++]=(1-dv)*((1-du)*s[l+ch]+du*s[r+ch])+dv*((1-du)*s[ll+ch]+du*s[rr+ch])
     pix[n++]=255
    }
   }
   ctx.putImageData(out,0,0)
  }
 }
}
export function screen(canvas,force=false){
 if(!force){
  const gl=canvas.getContext('webgl2',{antialias:false,alpha:false,depth:false,stencil:false,powerPreference:'low-power',preserveDrawingBuffer:true})
  if(gl)return hardware(canvas,gl)
 }
 return software(canvas)
}
