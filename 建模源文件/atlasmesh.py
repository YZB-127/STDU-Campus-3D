"""Make the campus study model and the self-contained WebGL geometry payload.
Host Python, using the deterministic component store and Blender's evaluated west parts.
Binary glTF v2.0 in metre units. Right handed ENU in drawing: +E,+up,+S in GLTF space.
"""
from pathlib import Path
import numpy as np,collections as cc,struct,json,gzip,base64,math,random,time,os,sys,re,gc
from math import pi,cos,sin
here=Path(__file__).resolve().parent;root=here.parent;out=root/'工作'/'导出缓存'
source=root/'工作'/'构件';report=root/'工作'/'核验'
d=json.loads((source/'manifest.json').read_text('utf-8'));west=json.loads((out/'西区.json').read_text('utf-8'))
groups={a['code']:a for a in d['groups'] if a['code'][0] not in 'XYVSU'and a['code']!='L02'}
treeinfo={a['code']:a['meshes'][-1]for a in d['groups']if a['code'][0]=='X'}
rng=random.Random(1950);rand=rng.uniform
def tone(name):
 hx=d['colors'][name][0] if name in d['colors']else name
 v=np.frombuffer(bytes.fromhex(hx),dtype=np.uint8).astype(np.float32)/255.
 return np.rint(np.where(v<.04045,v/12.92,np.power((v+.055)/1.055,2.4))*255.).astype('u1')
hues={k:tone(k)for k in d['colors']}
# Use exactly the loop triangles of the native mesh, including concave roof profiles.
# Cache by source hash so the simplified output and the 3D study share the same topology.
def cached(m):
 import hashlib
 return out/'三角面'/(hashlib.sha256((source/m['file']).read_bytes()).hexdigest()+'.npy')
def index_native():
 import bpy as b
 (out/'三角面').mkdir(exist_ok=True,parents=True)
 total=0;parts=0
 for group in groups.values():
  for m in group['meshes']:
   dest=cached(m)
   if dest.is_file():continue
   with np.load(source/m['file']) as arr:
    v=arr['v'];ii=arr['ind'];counts=arr['cnt']
   data=b.data.meshes.new('Export '+m['file'])
   try:
    data.vertices.add(len(v));data.vertices.foreach_set('co',v.ravel())
    data.loops.add(len(ii));data.loops.foreach_set('vertex_index',ii.ravel())
    data.polygons.add(len(counts));data.polygons.foreach_set('loop_start',np.cumsum(counts,dtype='i')-counts)
    data.update(calc_edges=True);data.calc_loop_triangles()
    n=len(data.loop_triangles)
    assert n==len(ii)-2*len(counts),m['file']
    inds=np.empty((n,3),dtype='<i4');faces=np.empty(n,dtype='<i4')
    data.loop_triangles.foreach_get('vertices',inds.ravel())
    data.loop_triangles.foreach_get('polygon_index',faces)
    assert np.array_equal(faces,np.repeat(np.arange(len(counts),dtype='i'),counts-2)),m['file']
    tmp=dest.with_suffix('.part')
    with tmp.open('wb')as f:np.save(f,inds,allow_pickle=False)
    os.replace(tmp,dest)
    total+=n;parts+=1
   finally:b.data.meshes.remove(data)
 print('Blender loop triangles',total,'in',parts,'new cached components',flush=True)
def triangles(m):
 with np.load(source/m['file']) as arr:
  v=arr['v'];counts=arr['cnt'];mi=arr['mat']
 file=cached(m)
 if not file.exists():raise RuntimeError('Run Blender -b -P atlasmesh.py -- --tessellate first. Missing '+m['file'])
 tri=np.load(file,allow_pickle=False)
 face=np.repeat(np.arange(len(counts),dtype='i'),counts-2)
 assert len(face)==len(tri)and tri.shape[1]==3
 colors=np.asarray([hues[k]for k in m['mats']],dtype='u1')
 return v,tri,colors[mi[face]],face
LANDMARKS={'A01','A02','B02','C01','D01','D02','E15','E16','E17'}
# Large solid masses keep their side faces at grade. Fine trims use their outward skin.
# Interiors hidden by opaque WebGL glazing can be culled without impacting the native file.
HIDE={'布帘','室内帘与卷帘','绿帘','绿帘褶','内置梯段','楼梯斜梁','室内顶灯','楼梯休息平台','门厅天花灯带','窗帘杆','窗洞内衬','连廊暗部','门厅内进','窗扇执手','侧向窗台','灯具','空调配管','风机格栅','落水管箍','石材竖缝','石材横缝'}
TRIMS={'分格窗扇','主楼铝窗','门厅地弹门','幕墙压板','弧形幕墙龙骨','明框竖梃','推拉窗框','上亮窗框','窗带压板','横窗压板','门厅幕墙压板','中区幕墙明框','幕墙玻璃胶缝','侧边玻璃明框','侧向通高玻璃收口','窗台泛水','百叶压边','防撞腰贴','护窗方钢','防护窗栅','底层护窗'}
FEATURES={'活动告示板','木楣嵌饰','标识压条','公告栏','排水立管','门檐射灯','扶手与栏杆','排队栏杆','门把与五金','洗手池','水龙头','石柱与基座','柱头','基教门廊','悬挑雨篷','步级标贴','蓝布遮阳篷','木饰面基层','斜拼木饰面','警示贴条','菱形装饰','弧形门楣','拱顶纵檩','拱顶横拱','弧顶端框','弧顶端窗','圆柱面砖','外翻窗','门厅饰面','标识底板','红石饰板','馆名墙红石','浮雕红星','石材题壁','电子屏外壳','电子屏板','指路牌','反光箭头','升降闸杆','入厅指示牌','金属栏杆','地面箭头','卡区标线','门前路锥','馆名墙栏杆','踏步防滑条','踏步滴水边','门厅配套','入口防滑毯','门前庭灯','柱箍与砖缝','蘑菇石勒脚','花岗岩踏步','横窗压板','八角踏步','光伏桥架'}
def limits(key,sec,area,nz,tri,poly,flat,v):
 # area is in square metres. nz is unnormalised and positive up.
 tower=key.startswith(('A','B','C','D','E','F','M','N'))or key in ['G02','G05','G06']
 outlying=key[0] in 'MN'
 if sec=='body':return area>.00001
 if key=='H01':
  if sec=='钟面防护玻璃':return area<0
  if sec in {'校钟顶架','钟面侧框','钟塔铭板','表盘紧固件','沁园石牌','花岗石池岸','池岸与陶砖'}:return area>.000062
 if key in LANDMARKS:
  if sec in HIDE:return area<0
  if sec in FEATURES:return area>.000145
  if sec in TRIMS:
   if flat and (poly.max()+1)%6==0 and len(v)==8*((poly.max()+1)//6):
    return (((poly%6==4)&(area>.00065))|(area>.145)|((poly%6==1)&(area>.05)))
   return area>.004
  if sec in ('层间通风百叶','通风百叶','屋顶设备百叶','风扇与网罩'):
   return (area>.035)|((poly%6==4)&(area>.009))
  if sec in ('门前黄杨','裙楼绿篱','修剪小乔木','台前绿篱','钵内花叶','盆栽枝叶'):return (area>.0078)|(area>.0018 if sec!='门前黄杨' else False)
  if sec not in ('glass','frame','roof','air','plant','solar','lamp','wall'):
   return (area>.013)|((nz>=-.0001)&(area>.0045))
 if tower:
  if sec=='glass':
   # Box face +v is the outside of a pane. Keep custom panes on bays and special structures.
   if flat and np.max(poly)%6==5 and np.array_equal(tri[0],np.array([0,1,2])) and len(v)==8*(np.max(poly)+1)//6:
    front=poly%6==4
    return ((front | (poly%6==2 if key in ('A01','D02','E04','E05','E07','E08','B02') else False))&(area>.009)) | ((area>.7)&(poly%6==1))
   return (area>.14) | ((np.abs(nz)<.0001)&(area>.057))
  if sec=='frame':
   # Keep primary surrounds and deep sills, plus the conspicuous mullions of curtain walls.
   if key in ('A01','A02','B02','D01','D02','B03','B04','E15','E16','E17','D08','C01','F04','F05','B01','C05'):
    return (area>.123)|((area>.059)&(poly%6==4))|((nz>.095)&(poly%6==1))
   if outlying:return (area>.48)&(nz>-.001)&((poly%6==4)|(nz>.36))
   return ((area>.38)&(poly%6==4))|((nz>.238)&(poly%6==1))|(area>1.0)
  if sec=='air':return (area>.143)&(nz>-.00001)&((poly%6==4)|(nz>.30)) if not outlying else area>1.
  if sec=='wall':
   if outlying:return (area>.27)&(nz>-.01)
   return ((area>(.18 if key=='B02'else .09))&(nz>-.001)) | (area>.65)
  if sec=='roof':return ((area>(.124 if outlying else .059))&(nz>=-.00005)) | (area>.845)
  if sec in ('door','floor','sign'):return ((area>.014)&(nz>=-.01))|(area>.25)
  if sec=='rails':return area>.06
  if sec=='lamp':return area>.09
  if sec=='plant':return (area>(.238 if outlying else .11))&(nz>-.001)
  if sec=='solar':return (area>.053)&(nz>=-.001)
 if key=='L08':
  if sec in ('流线型车壳','涂装与腰线','动车组玻璃','塞拉门与车号','底部裙板','车端风挡'):
   return (area>.000025)&(nz>=-2*area*.94)
  return area>.058
 if key in ('G01','G03','G04') or (key[0]=='H'and sec in ('雕像','石刻','钟面与指针','钟塔','纪念石','台基与踏步','假山','景石','碑身','广场与弧形铺装')):
  if sec in ('轮对','底架','百叶','金属扶手'):return area>.005
  return area>.000015
 if sec=='bush':return (area>.276)&(nz>0)
 if sec=='green':return ((area>.032)&(nz>0))|(area>.26)
 if sec in ('树池缘','花池沿','板缝','路桩','灯杆','紫藤','路中绿带','铁艺','木格栅','沟沿与窨井'):return (area>.226)&(nz>-.001)
 if sec in ('mark','标线、三分线与禁区','地胶')or (key.startswith('J')and key!='J01'):
  if sec in ('篮架及球网','lamp'):return area>.008
  return (area>(.052 if key=='J01' else .0003))&(nz>=-.001)
 if key in ('L01','L04','L03','N07','L05','K03') or sec in ('floor','pool'):
  return (area>(.139 if key=='L05'else .012))|((nz>.0003)&(key=='L01'))
 if sec=='lamp':return area>.081
 return ((area>.063)&(nz>=-.001))|(area>.28)
def detail(v,t):
 a,b,c=v[t[:,0]],v[t[:,1]],v[t[:,2]]
 n=np.cross(b-a,c-a)
 area=np.sqrt(np.einsum('ij,ij->i',n,n))*.5
 return area,n[:,2]
def part(v,t,col,mask):
 if not mask.any():return None
 t=t[mask]
 used,inv=np.unique(t.ravel(),return_inverse=True)
 return v[used],inv.astype('i').reshape(-1,3),col[mask]
def newpieces(key):
 g=groups[key];offset=np.asarray(g['at'],'f')[[1,0,2]]
 for sec in g['meshes']:
  title=sec['id']
  if title in ('板缝','沟沿与窨井','树池缘')and sec['faces']>30000:continue
  v,t,c,p=triangles(sec)
  if not t.size:continue
  ar,nz=detail(v,t)
  mask=limits(key,title,ar,nz,t,p,len(t)%2==0 and (p.max()+1)*2==len(t),v)
  x=part(v,t,c,mask)
  if x is not None:
   x[0][:]+=offset
   yield x
 if key in LANDMARKS or key in ('B03','D03','F01','H01','H06','H03','N05'):
  if (out/('T'+key+'.npz')).is_file():yield from oldpieces('T'+key)
oldtrees=[]
def oldpieces(key):
 with np.load(out/(key+'.npz'))as arr:
  v=arr['v'];t=arr['tri'];col=arr['col'];idn=arr['id'];names=arr['names']
 # W09 has a few original trees which are individual meshes, unlike the other arrays.
 cnts=np.bincount(idn,minlength=len(names));bases=cnts.cumsum()-cnts
 for j,(start,n)in enumerate(zip(bases,cnts)):
  nm=str(names[j]);stop=start+n
  if not n:continue
  tri=t[start:stop];cl=col[start:stop]
  if any(i in nm for i in ['树带','老树','看台树','北场树','高大树','沿线树','场边树','树冠','临街行道树','墙外矮灌']):
   q=v[tri.ravel()];u,l=q.max(0),q.min(0)
   if u[2]-l[2]>2:oldtrees.append([nm,*((u+l)/2),*(u-l)])
   continue
  if any(i in nm for i in ['螺栓与弹条','灯珠','菱形围网','零件','黄黑橡胶','减速挡块','铺装缝']):continue
  area,nz=detail(v,tri)
  if key[0]=='T'or '题字'in nm:
   a,b,c=v[tri[:,0]],v[tri[:,1]],v[tri[:,2]]
   normal=np.cross(b-a,c-a)
   take=(area>.0000013)&(np.max(np.abs(normal[:,:2]),axis=1)>area*1.94)
   if key=='TA01' and '读 卡 区' in nm:take=(area>.0000013)&(normal[:,2]>.000001)
  elif key=='W09':
   if any(k in nm for k in ['跑道','田径','划线','标线','线条','球场','足球','场线','草皮','篮球  ·','草场','面层','草坪','球门区']):
    take=((area>.000175)&(nz>.00001)) | (area>.19)
   elif '白漆门框' in nm:take=(area>.004)
   else:take=(area>.067)&(nz>=-.001)
  elif key in ('W01','W05'):
   if any(i in nm for i in ['玻璃','窗扇','窗框','窗台','顶棚','金属盖板','格栅','横梃','飘窗','幕墙板','分格','百叶']):
    take=((area>.115)&(nz>-.001)) | (area>.4)
   else:take=((area>.128)&(nz>-.001)) | (area>.43)
  elif key=='W08':take=(area>.12)&(nz>-.0001)
  elif key=='W10':take=((area>.12)&(nz>-.0001)) | (area>.55)
  elif key=='W06':take=((area>.024)&(nz>-.001)) | (area>.30)
  else:take=((area>.082)&(nz>-.0001)) | (area>.4)
  x=part(v,tri,cl,take)
  if x is not None:yield x

# Rotate a 5- or 6-sided, irregular crown. The trunk, low limbs, leaf colors and relative taper
# distinguish the small campus trees, plane trees, cypresses, willows and cedars from above.
def wrapped(x,y,z,rings,n,angle,cols,jitter=.055):
 v=[];t=[];c=[]
 for j,(h,w,d) in enumerate(rings):
  for i in range(n):
   u=i*2*pi/n+angle+(j%2)*.21
   k=1+rand(-jitter,jitter)
   v.append((y+d*sin(u)*k,x+w*cos(u)*k,z+h+min(w,d)*rand(-jitter,jitter)))
  if j:
   for i in range(n):
    q=j*n+i;qq=j*n+(i+1)%n
    t.extend(((q-n,q,qq),(q-n,qq,qq-n)))
    c.extend([cols[j-1]]*2)
 for i in range(n-2):
  end=(len(rings)-1)*n
  t.extend(((0,i+1,i+2),(end,end+i+2,end+i+1)))
  c.extend((cols[0],cols[-1]))
 return np.asarray(v,'f'),np.asarray(t,'i'),np.asarray(c,'u1')
def treemesh(species,e,s,z,h,d,w,r,pal):
 bit=species in ('X08','X09','X10','X13')
 small=species in ('@flower','@bush','X15','X16')or h<2.1
 x,y=w*.5,d*.5
 if not small:
  rr=min(.214,max(.083,h*.015))
  yield wrapped(e,s,z,[(0,rr,rr),(.54*h,.68*rr,.68*rr)],4,r,[hues.get('bark2',tone('745849'))],0.)
 n=5 if small or bit else 6
 if small:
  f=[(.17,.81),(.69,1),(.963,.5)]
 elif species in ('X08','X09','X10'):
  f=[(.158,.88),(.504,.705),(.946,.093)]
 elif species=='X11':f=[(.225,.864),(.67,.935),(.933,.53)]
 elif species=='X13':f=[(.28,.71),(.67,.96),(.901,.612),(.975,.228)]
 else:f=[(.363,.62),(.574,.934),(.83,.825),(.958,.412)]
 cr=pal[int(rand(0,len(pal)))%len(pal)]
 val=rand(.88,1.12)
 colors=[np.clip(cr*val*v,1,255).astype('u1')for v in ([.787,1.0] if len(f)==3 else [.737,.961,1.106])]
 yield wrapped(e,s,z,[(h*a,x*b,y*b)for a,b in f],n,r,colors,.085)
def car(e,s,z,a,sc):
 # Each car is 4.48 × 1.83 m, oriented from the same signed angle as the master.
 paint=tone(rng.choice(['F0F0EC','EEECE5','DDDAD1','A7B7BE','283844','2E3338','957466','374F65','A6483B']))
 glass=tone('304452')
 tyre=tone('202226')
 ps=[(-2.22,-.85),(-2.02,-.922),(2.02,-.922),(2.22,-.82),(2.22,.82),(2.02,.922),(-2.02,.922),(-2.22,.85)]
 v=[];t=[];cl=[]
 for j,(h,f,b,shift,k)in enumerate([(.119,.9,.91,0.,tyre),(.374,1,1,0.,tyre),(.858,.98,.975,0.,paint),(.93,.725,.94,-.12,paint),(1.478,.418,.776,-.169,glass)]):
  for u,w in ps:
   x=(u*f+shift)*sc[0];y=w*b*sc[1]
   v.append((s+y*cos(a)+x*sin(a),e+x*cos(a)-y*sin(a),z+h*sc[2]))
  if not j:continue
  for i in range(8):
   x=8*j+i;y=8*j+(i+1)%8
   t.extend([(x-8,x,y),(x-8,y,y-8)]);cl.extend([k,k])
 for i in range(1,7):t.append((32,33+i,32+i));cl.append(paint)
 return np.asarray(v,'f'),np.asarray(t,'i'),np.asarray(cl,'u1')
def scenery(extension=False,cars=False):
 for key,g in groups.items():
  if (key[0]=='N')!=extension:continue
  for mid,e,s,z,rot,sc,tag in g['items']:
   if cars:
    if mid=='@car':yield car(e,s,z,rot,sc)
    continue
   if mid=='@bike' or mid=='@car' or mid=='@flower':continue
   if mid[0]=='X':
    temp=treeinfo[mid]
    size=np.asarray(temp['high'])-np.asarray(temp['low'])
    w,dep,h=size[1]*sc[0],size[0]*sc[1],size[2]*sc[2]
    pal=[hues[k]for k in temp['mats']if d['colors'][k][1]=='leaf'] or [tone('799359')]
   elif mid=='@tree':
    h,w,dep=9*sc[2],8.5*sc[0],8.35*sc[1];pal=[tone('83984C')]
   else:
    h,w,dep=1.06*sc[2],1.35*sc[0],1.24*sc[1];pal=[tone('829C4B'),tone('6C9143'),tone('7F8B48')]
   yield from treemesh(mid,e,s,z,h,dep,w,rot,pal)
 if extension or cars:return
 for name,s,e,z,dep,w,h in west['trees']+oldtrees:
  if h<1.04 or w>20 or dep>20:continue
  pal=[tone('82A656'),tone('5E8140'),tone('749A4B'),tone('599051')]
  yield from treemesh('@tree',e,s,z-h*.5,h,dep,w,rand(0,pi*2),pal)
def squash(pieces):
 # Merge points of identical color inside a part. Rounding is limited to a small fraction of
 # the narrowest remaining architectural element, including the small red gate lettering.
 v=[];t=[];c=[];p=0
 for pos,tri,col in pieces:
  if not len(tri):continue
  v.append(pos);t.append(tri+p);c.append(col);p+=len(pos)
 if not v:return None
 xyz=np.concatenate(v)[:,[1,2,0]]
 tri=np.concatenate(t);col=np.concatenate(c)
 del v,t,c
 pts=np.rint(xyz[tri.ravel()]*2000.).astype('<i4')
 colors=np.repeat(col,3,axis=0)
 tag=np.zeros((len(pts),4),'<i4')
 tag[:,:3]=pts
 tag[:,3]=colors[:,0].astype('i')*65536+colors[:,1].astype('i')*256+colors[:,2]
 _,ix,iv=np.unique(tag.view('V16').ravel(),return_index=True,return_inverse=True)
 newtri=iv.reshape(-1,3).astype('i')
 xyz=(pts[ix].astype('f')/2000.)
 col=colors[ix]
 # Drop any subpixel triangle that collapsed to a line on snapping, as well as redundant skins.
 ar,_=detail(xyz,newtri)
 newtri=newtri[ar>1e-8]
 _,sel=np.unique(np.sort(newtri,axis=1).view('V12').ravel(),return_index=True)
 newtri=newtri[np.sort(sel)]
 used,ids=np.unique(newtri.reshape(-1),return_inverse=True)
 return xyz[used],ids.reshape(-1,3).astype('i'),col[used]
def flows(choose=None):
 for key in sorted(groups):
  if not choose or key in choose:yield key,groups[key]['name'],newpieces(key)
 for key in sorted(west['names']):
  if not choose or key in choose:yield key,west['names'][key],oldpieces(key)
 for key in ['R01','R02','R03','R04']:
  if not choose or key in choose:
   yield key,('北区延伸'if key in ('R02','R04')else '校本部')+(' · 街树与庭荫'if key in ('R01','R02')else ' · 车辆'),scenery(key in ('R02','R04'),key in ('R03','R04'))

class Glb:
 def __init__(self):
  self.bytes=bytearray()
  self.obj={'asset':{'version':'2.0','generator':'STDU campus • exterior study | 2026.12'},
            'scene':0,'scenes':[{'nodes':[],'name':'石家庄铁道大学 · 校本部与东门'}],
            'nodes':[],'meshes':[],'buffers':[],'bufferViews':[],'accessors':[],
            'materials':[{'name':'校园 · 顶点色','pbrMetallicRoughness':{'baseColorFactor':[1,1,1,1],'metallicFactor':0.,'roughnessFactor':.87},'doubleSided':True}]}
  self.report=[]
 def attach(self,a,typ,component,target,**fields):
  idx=len(self.obj['bufferViews'])
  n=a.nbytes
  self.obj['bufferViews'].append({'buffer':0,'byteOffset':len(self.bytes),'byteLength':n,'target':target})
  self.bytes.extend(a.tobytes());self.bytes.extend(b'\0'*((-n)%4))
  self.obj['accessors'].append({'bufferView':idx,'componentType':component,'count':len(a),'type':typ,**fields})
  return idx
 def push(self,key,title,geom):
  if geom is None:return
  x,t,col=geom
  name=key+'  ·  '+title
  mn=x.min(0).tolist();mx=x.max(0).tolist()
  assert np.isfinite(x).all()and np.all(t>=0) and np.max(t)<len(x)and len(col)==len(x)
  rec={'id':key,'title':title,'vertices':len(x),'triangles':len(t),'min':mn,'max':mx,
       'zone':'扩展' if key[0]=='N' or key in ('R02','R04')else '本部'}
  self.report.append(rec);print(key,len(x),len(t),title,flush=True)
  attrs={'POSITION':self.attach(x.astype('<f4'),'VEC3',5126,34962,min=mn,max=mx)}
  rgba=np.empty((len(x),4),dtype='u1');rgba[:,:3]=col;rgba[:,3]=255
  attrs['COLOR_0']=self.attach(rgba,'VEC4',5121,34962,normalized=True)
  small=len(x)<=65535
  indices=self.attach(t.ravel().astype('<u2'if small else '<u4'),'SCALAR',5123 if small else 5125,34963)
  node=len(self.obj['nodes'])
  self.obj['meshes'].append({'name':name,'primitives':[{'attributes':attrs,'indices':indices,'material':0,'mode':4}]})
  self.obj['nodes'].append({'name':name,'mesh':node,'extras':{'code':key,'title':title,'zone':rec['zone']}})
  self.obj['scenes'][0]['nodes'].append(node)
 def write(self,dest):
  self.obj['buffers']=[{'byteLength':len(self.bytes)}]
  meta=json.dumps(self.obj,ensure_ascii=False,separators=(',',':')).encode('utf8')
  meta+=b' '*((-len(meta))%4)
  with dest.open('wb')as f:
   f.write(struct.pack('<4sIIII',b'glTF',2,28+len(meta)+len(self.bytes),len(meta),0x4e4f534a));f.write(meta)
   f.write(struct.pack('<II',len(self.bytes),0x004e4942));f.write(self.bytes)
  print('GLB',dest.stat().st_size,'bytes',len(self.report),'groups',sum(r['vertices']for r in self.report),'v',sum(r['triangles']for r in self.report),'t',flush=True)
  (report/'网页模型.json').write_text(json.dumps(self.report,ensure_ascii=False,indent=1),'utf-8')
def pack(src,base):
 base.mkdir(exist_ok=True,parents=True)
 g=gzip.compress(src.read_bytes(),compresslevel=6,mtime=0)
 txt=base/'模型数据.js'
 tmp=txt.with_suffix('.js.part')
 with tmp.open('wb')as f:
  f.write(b'window.__CAMPUS_ASSET__="')
  f.write(base64.b64encode(g))
  f.write(b'";\n')
 os.replace(tmp,txt)
 print('Packed',len(g),'bytes ',txt.stat().st_size,'with b64.',flush=True)
def main():
 import glbfinish
 accents=LANDMARKS|{'H01'}
 if '--tessellate'in sys.argv:
  index_native()
  for key,title,pcs in flows(accents):
   glbfinish.shade(key,squash(pcs),d['colors'],hues)
  return
 trial='--draft'in sys.argv
 glb=Glb()
 for key,title,pcs in flows():
  geom=squash(pcs)
  if key in accents and geom is not None:geom=(*geom[:2],glbfinish.read(key,geom))
  glb.push(key,title,geom)
  if key.startswith('W'):gc.collect()
 temp=out/'结构样板.glb'
 glb.write(temp)
 if not trial:
  dest=root/'成果'/'铁大校本部_轻量版.glb'
  os.replace(temp,dest)
  pack(dest,dest.parent/'导览资源')
if __name__=='__main__':
 sys.path.insert(0,str(here));main()
