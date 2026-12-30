"""Three-dimensional labels on the presentation surface, outside the physical footprint."""
from pathlib import Path
import bpy as b
import json,numpy as np
from math import pi,cos,sin,hypot
here=Path(__file__).resolve().parent
def add_plate(col,make,stock,keys,f):
 d=b.data
 C=col('12  展台题签 · 可隐藏',1)
 parent=make('展台  |  题签位置',None,C)
 parent.empty_display_size=11
 parent.location=(92,835,-9.273)
 red=stock('题签 · 校门朱','922B20',em=.018);blue=stock('题签 · 青黛','233E47',em=.013)
 parts=[]
 def emboss(name,coords,faces,H,W,D,pos,ma,t0,t1):
  norm=np.asarray(coords,dtype='f')
  v=(norm-(norm.max(0)+norm.min(0))*.5)/np.maximum(np.ptp(norm,axis=0),.00001)
  v=v[:,[1,0,2]]*np.array([-H,W,D])
  v[:,2]+=.5*D+.035
  me=d.meshes.new(name);me.from_pydata(v.tolist(),[],faces);me.materials.append(ma);me.update(calc_edges=True)
  o=make(name,me,C);o.parent=parent;o.location=(pos,0,0);o.color=ma.diffuse_color
  attr=me.color_attributes.new(name='题签色',type='FLOAT_COLOR',domain='POINT')
  attr.data.foreach_set('color',np.tile(np.asarray(o.color,dtype='f'),len(me.vertices)))
  # The lettering is recessed while the view travels close to the campus.
  keys(o,{'delta_location':[(1,(0,0,0)),(f(t0),(0,0,0)),(f(t0+.21),(0,0,-D-1)),
        (f(t1),(0,0,-D-1)),(f(t1+.21),(0,0,0))],
        'hide_render':[(1,False),(f(t0+.26),True),(f(t1-.06),False)],
        'hide_viewport':[(1,False),(f(t0+.26),True),(f(t1-.06),False)]},label='展台题签 · '+name)
  parts.append(o)
 def text(name,body,font,H,W,D,pos,ma,t0,t1,spacing=1.06):
  cu=d.curves.new('纸上字形','FONT');cu.body=body;cu.align_x='CENTER';cu.align_y='CENTER'
  cu.font=d.fonts.load(str(Path('C:/Windows/Fonts')/font),check_existing=True)
  cu.extrude=.04;cu.space_character=spacing;cu.resolution_u=6
  src=make('排字',cu,C);b.context.view_layer.update()
  ev=src.evaluated_get(b.context.evaluated_depsgraph_get());me=ev.to_mesh()
  xyz=np.array([tuple(v.co)for v in me.vertices]);fa=[list(p.vertices)for p in me.polygons]
  ev.to_mesh_clear();d.objects.remove(src,do_unlink=True);d.curves.remove(cu)
  assert len(xyz)
  emboss(name,xyz,fa,H,W,D,pos,ma,t0,t1)
 def bars(name,strokes,H,W,D,pos,ma,t0,t1):
  v=[];fa=[]
  for points,thick in strokes:
   for (x,y),(xx,yy)in zip(points,points[1:]):
    ln=hypot(xx-x,yy-y);dx=(xx-x)/ln*thick/2;dy=(yy-y)/ln*thick/2
    corners=[(x-dx+dy,-(y-dy-dx)),(x-dx-dy,-(y-dy+dx)),(xx+dx-dy,-(yy+dy+dx)),(xx+dx+dy,-(yy+dy-dx))]
    k=len(v)
    for z in [0,1+.00025*k]:
     for a1,a2 in corners:v.append((a1,a2,z))
    fa.append([k+3,k+2,k+1,k]);fa.append([k+4,k+5,k+6,k+7])
    for j in range(4):fa.append([k+j,k+(j+1)%4,k+(j+1)%4+4,k+j+4])
  emboss(name,v,fa,H,W,D,pos,ma,t0,t1)
 strokes=[([(2,32),(2,14),(50,14),(50,32)],2.05),([(2,18),(50,18)],1.45),
   ([(6,32),(6,23),(14,23),(14,32)],1.8), ([(38,32),(38,23),(46,23),(46,32)],1.8),
   ([(17.5,32),(17.5,21),(34.5,21),(34.5,32)],1.8),([(2,32),(17.5,32)],2),([(34.5,32),(50,32)],2),
   ([(23,26),(10,44)],2.3), ([(29,26),(42,44)],2.3), ([(19,33),(33,33)],1.7),([(15,38),(37,38)],1.7),([(11,43),(41,43)],1.7)]
 bars('校门与铁轨  |  图册标记',strokes,54,83,1.08,-73,red,3.14,25.68)
 src=json.loads((here/'校名笔画.json').read_text('utf8'))
 emboss('石家庄铁道大学  |  西区原题字',src['xyz'],src['faces'],40.2,255,1.21,0,red,3.06,25.99)
 text('外文校名','SHIJIAZHUANG TIEDAO UNIVERSITY','consolab.ttf',11.7,249,.84,43,blue,2.99,26.25)
 text('范围  |  校本部','校本部','msyhbd.ttc',20.2,80,.86,83,blue,2.84,26.46,1.48)
 bars('细线  |  校本部',[([(-95,0),(-52,0)],1.45), ([(52,0),(95,0)],1.45)],1.66,190,.73,83,red,2.84,26.46)
 return parent,parts
