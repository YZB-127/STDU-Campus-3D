"""Scaled material finishes for the campus landmark set, in real-world metres.
No images/paths. Use object axes so moving the building also moves its tile grid.
"""
from math import pi
def detail_surface(k,t,m,bs,base):
 if t not in {'tilework','windowpanes','patina','veil','finish','woven','lettering','soffit','screenled','mosaic'}:return
 nodes=m.node_tree.nodes;connect=m.node_tree.links.new
 def new(kind,x,y,label=''):
  n=nodes.new('ShaderNode'+kind);n.location=(x,y)
  if label:n.label=label
  return n
 def put(socket,val):
  if isinstance(val,(float,int,tuple)):socket.default_value=val
  else:connect(val,socket)
 def op(fn,a,b,x,y):
  z=new('Math',x,y);z.operation=fn
  put(z.inputs[0],a);put(z.inputs[1],b);return z.outputs[0]
 def mul(col,s):return tuple(min(1,c*s) for c in col[:3])+(1.,)
 def mix(a,b,fac,x,y):
  mx=new('MixRGB',x,y);put(mx.inputs[0],fac);put(mx.inputs[1],a);put(mx.inputs[2],b)
  return mx.outputs[0]
 def surface(r,metal=0):
  m.metallic=bs.inputs['Metallic'].default_value=metal
  m.roughness=bs.inputs['Roughness'].default_value=r
 if t=='windowpanes':
  # Independent tinted glass, metal oxide reflection and low-transmission outer leaf.
  spec={
    'clockPane':(.041,.016,.946),'springPane':(.071,.27,.55),'stairGlass':(.052,.639,.377),'stairSea':(.061,.553,.426),'hallBlue':(.066,.413,.37),
    'jiBlue':(.103,.41,.46),'jiLake':(.088,.36,.55),'jiSilver':(.075,.33,.57),
    'jiSash':(.092,.26,.61),'jiReflect':(.024,.856,.16),
    'jadePane':(.065,.373,.42),'willowTint':(.091,.324,.53),
    'shop':(.127,.19,.69),'skygrey':(.118,.275,.52),'louvreSmoke':(.16,.22,.52),
    'clearSky':(.082,.055,.914),'milk':(.24,.11,.465),
    'doorsTint':(.047,.263,.741),'portTint':(.095,.264,.751)
  }
  a,b,c=spec[k];surface(a,b)
  bs.inputs['Transmission Weight'].default_value=c
  bs.inputs['Coat Weight'].default_value=.29 if c<.8 else .17
  bs.inputs['Coat Roughness'].default_value=.066
  bs.inputs['IOR'].default_value=1.49
  # Let sunlight reach the actual curtains, metal screens and the recess behind the glass.
  out=next(n for n in nodes if n.type=='OUTPUT_MATERIAL');out.location=(870,74)
  through=new('BsdfTransparent',287,-223,'背后采光')
  through.inputs['Color'].default_value=tuple(.692+v*.302 for v in base[:3])+(1.,)
  # A clear-through component lets the room-side folds show through both surfaces
  # of the solid pane. Keep the specular layer on the viewer side and at grazing angles.
  alpha={'clockPane':.943,'springPane':.67,'stairGlass':.169,'stairSea':.14,'hallBlue':.222,'jiSilver':.57,'jiSash':.643,'shop':.661,'skygrey':.579,'jadePane':.296,
         'willowTint':.531,'doorsTint':.407,'portTint':.438,'jiLake':.192,
         'clearSky':.653,'louvreSmoke':.545,'jiBlue':.12}.get(k,0.)
  path=new('LightPath',-130,-256)
  join=new('MixShader',592,104)
  gate=path.outputs['Is Shadow Ray']
  if alpha:
   fr=new('Fresnel',-527,-467,'掠角反射');fr.inputs['IOR'].default_value=1.52
   visible=op('MULTIPLY',op('SUBTRACT',1.,fr.outputs[0],-306,-477),alpha,-97,-536)
   gate=op('MAXIMUM',gate,visible,233,-469)
  connect(gate,join.inputs[0]);connect(bs.outputs[0],join.inputs[1]);connect(through.outputs[0],join.inputs[2]);connect(join.outputs[0],out.inputs['Surface'])
  return
 if k=='mirrorBall':
  surface(.087,.871);return
 if t=='lettering':
  surface(.274,.46);bs.inputs['Coat Weight'].default_value=.272
  bs.inputs['Emission Color'].default_value=base;bs.inputs['Emission Strength'].default_value=.147
  return
 if t=='screenled':
  surface(.32,.22);bs.inputs['Emission Color'].default_value=base;bs.inputs['Emission Strength'].default_value=.32
  return
 if t=='veil':
  surface(.83,.0);bs.inputs['Sheen Weight'].default_value=.21
  bs.inputs['Emission Color'].default_value=base;bs.inputs['Emission Strength'].default_value=.731 if k=='clockDial' else .305
  return
 tex=new('TexCoord',-1840,141,'楼体本地坐标')
 def noise(coord,scale,detail,x,y):
  n=new('TexNoise',x,y);n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=detail;n.inputs['Roughness'].default_value=.66
  connect(coord,n.inputs['Vector']);return n.outputs['Fac']
 def bump(fac,power,depth):
  node=new('Bump',-136,-159);node.inputs['Strength'].default_value=power;node.inputs['Distance'].default_value=depth
  connect(fac,node.inputs['Height']);connect(node.outputs[0],bs.inputs['Normal'])
 normal=tex.outputs['Normal'];pos=tex.outputs['Object']
 if t=='mosaic':
  # Circle mosaic on the Chunhui apron. In local metres, one tile is 1.098 m.
  # Each square uses concentric soldier courses and a fine rectangular border.
  ex=new('SeparateXYZ',-1631,337,'铺贴轴线');connect(pos,ex.inputs[0])
  def local(c,y):
   d=op('DIVIDE',c,1.098,-1439,y)
   return op('SUBTRACT',op('FRACT',d,0,-1264,y),.5,-1089,y)
  x=local(ex.outputs[0],493);y=local(ex.outputs[1],271)
  xy=new('CombineXYZ',-861,624);connect(x,xy.inputs[0]);connect(y,xy.inputs[1])
  length=new('VectorMath',-667,634,'同心花砖');length.operation='LENGTH';connect(xy.outputs[0],length.inputs[0]);r=length.outputs['Value']
  a=op('ARCTAN2',y,x,-657,294)
  def cut(c,n,d,x0,y0):
   return op('LESS_THAN',op('FRACT',op('MULTIPLY',c,n,x0,y0),0,x0+171,y0),d,x0+349,y0)
  circle=cut(r,10.981,.078,-439,789)
  wedge=cut(a,24/(2*pi),.068,-439,553)
  inside=op('LESS_THAN',r,.454,-102,337)
  inlay=op('MAXIMUM',circle,wedge,118,641)
  edgeX=cut(x,2,.022,-832,-29);edgeY=cut(y,2,.022,-842,-268)
  border=op('MAXIMUM',edgeX,edgeY,-212,-97)
  chequer=op('MAXIMUM',cut(x,16,.089,-369,-427),cut(y,16,.089,-368,-673),273,-489)
  tile=op('ADD',op('MULTIPLY',inside,inlay,349,529),op('MULTIPLY',op('SUBTRACT',1,inside,142,139),chequer,466,47),687,332)
  line=op('MAXIMUM',tile,border,871,114)
  center=op('LESS_THAN',r,.263,302,829)
  col=mix(mul(base,1.188),mul(base,.773),center,817,786)
  surf=mix(col,mul(base,.321),line,1085,608)
  grit=noise(pos,16.81,3.09,443,-340)
  tone=mix(surf,mul(base,.476),op('MULTIPLY',grit,.199,936,-328),1312,562)
  connect(tone,bs.inputs['Base Color'])
  height=op('SUBTRACT',op('MULTIPLY',grit,.374,845,-653),line,1134,-71)
  bump(height,.426,.0065);next(n for n in nodes if n.type=='BUMP').location=(1401,-62)
  bs.location=(1690,370);next(n for n in nodes if n.type=='OUTPUT_MATERIAL').location=(2023,371)
  surface(.632,.011);return
 if t=='tilework' or t=='soffit':
  # A matching projection on both returns, including the soffit. The three coordinates
  # are continuous at rotated vertical wall facets with the same joint height.
  norm=new('VectorMath',-1582,-401);norm.operation='ABSOLUTE';connect(normal,norm.inputs[0])
  split=new('SeparateXYZ',-1404,-399);connect(norm.outputs[0],split.inputs[0]);nx,ny,nz=split.outputs
  xyz=new('SeparateXYZ',-1595,215);connect(pos,xyz.inputs[0]);x,y,z=xyz.outputs
  if t=='soffit' or k=='gardenBrick':U,V=x,y
  else:
   A=op('GREATER_THAN',ny,nx,-1240,-301)
   c1=op('MULTIPLY',A,x,-1060,322);c2=op('MULTIPLY',op('SUBTRACT',1,A,-1060,-311),y,-855,-278)
   U=op('ADD',c1,c2,-675,251);V=z
  tw,th,gap,shade={
    'gardenBrick':(.294,.296,.009,.377),'gateGrid':(.851,.665,.014,.389),'portRed':(.643,.668,.005,.735),'springPink':(.084,.084,.0047,.588),'springPorcelain':(.087,.089,.0046,.61),'pearlPillar':(1.259,.593,.011,.475),'chimneyEdge':(.684,.361,.013,.467),
    'grayTessera':(.101,.101,.005,.48),'blushTessera':(.094,.094,.005,.538),'snowTessera':(.092,.092,.005,.571),'brickLiner':(.237,.078,.008,.416),'roseGrid':(.107,.107,.0048,.677),'ivoryGrid':(.061,.227,.0046,.516),'sugarGrid':(.231,.074,.0047,.607),
    'creamGrid':(.083,.088,.0045,.65),'salmonGrid':(.101,.105,.0048,.72),
    'travertine':(.913,.964,.012,.467),'beigeSlab':(.876,1.063,.012,.497),'lintel':(.778,.75,.013,.371),
    'sandBlock':(.734,.52,.009,.56),'gateSide':(.901,.68,.008,.62),'slateBlock':(.617,.31,.008,.66),
    'sunBlock':(.854,.976,.009,.585),'skyTile':(.165,.077,.006,.51),'dormGrid':(.12,.092,.005,.65),
    'flatPanel':(.896,.896,.012,.43),'slabRoof':(1.32,.988,.015,.61),
    'northPave':(1.087,.549,.018,.367),'walkBlock':(1.25,.624,.016,.433),'bluePave':(.624,.312,.009,.5),'grayBrick':(.32,.121,.008,.58),
    'oldRed':(.257,.086,.009,.423),'tanFin':(.765,.921,.012,.64)
  }[k]
  pair=new('CombineXYZ',-471,479,'分格尺寸 · 米');connect(U,pair.inputs[0]);connect(V,pair.inputs[1])
  brick=new('TexBrick',-268,473,'实缝与模块');connect(pair.outputs[0],brick.inputs['Vector'])
  brick.offset=.5 if k in ('oldRed','grayBrick','brickLiner','walkBlock','bluePave','northPave') else 0
  brick.offset_frequency=2;brick.squash=1.0
  for attr,v in [('Scale',1.),('Mortar Size',gap*.52),('Mortar Smooth',.16),('Bias',.12),('Brick Width',tw),('Row Height',th),('Color1',mul(base,.922)),('Color2',mul(base,1.038)),('Mortar',mul(base,shade))]:brick.inputs[attr].default_value=v
  grain=noise(pos,11,2.65,-489,-519)
  bs.location=(411,205);next(n for n in nodes if n.type=='OUTPUT_MATERIAL').location=(770,210)
  tint=new('MixRGB',151,392);tint.blend_type='MULTIPLY';tint.inputs[0].default_value=.089
  connect(brick.outputs[0],tint.inputs[1]);connect(grain,tint.inputs[2]);connect(tint.outputs[0],bs.inputs['Base Color'])
  high=op('SUBTRACT',op('MULTIPLY',grain,.19,-253,-501),brick.outputs['Fac'],18,-169)
  bump(high,.235,.00298)
  b=next(n for n in nodes if n.type=='BUMP');b.location=(195,-113)
  surface(.54 if t=='tilework' else .66,.009)
  return
 if t=='woven':
  surface(.42,.082)
  zoom=new('VectorMath',-1584,21);zoom.operation='MULTIPLY';zoom.inputs[1].default_value=(1.,3.4,11.4);connect(pos,zoom.inputs[0])
  grain=noise(zoom.outputs[0],4.8,3.5,-1206,103)
  col=mix(mul(base,.42),mul(base,1.61),grain,-518,313)
  connect(col,bs.inputs['Base Color']);bump(grain,.166,.006)
  return
 grain=noise(pos,45.6 if k not in ('deck','sheetZinc') else 14,3,-1281,119)
 anti=noise(pos,1.4,3.4,-1277,-378)
 fac=op('ADD',op('MULTIPLY',grain,.61,-894,124),op('MULTIPLY',anti,.39,-892,-187),-665,118)
 fine=t=='patina';surface(.32 if fine else .59,.712 if fine else .031)
 col=mix(mul(base,.659 if fine else .782),mul(base,1.232),fac,-390,255)
 connect(col,bs.inputs['Base Color']);bump(grain,.116,.002 if fine else .006)
