"""360 degree exterior stations. Model axes are E, S, Z in this file, Blender uses S, E, Z.
These links denote directions to jump between camera centres, not pedestrian routes."""
from pathlib import Path
from math import degrees,atan2,hypot
import json,re
from shots import shots
here=Path(__file__).resolve().parent
frames={int(n.split()[0][1:]):(p,q)for n,p,q,*_ in shots}
stations=[];regions=[]
def part(title):regions.append(title)
def add(n,code,title,h=None,eye=None,look=None,tilt=None,hint=''):
 p,q=frames[n]
 x,y,z=eye if eye is not None else p
 if h is not None:z=h
 a,b,c=look if look is not None else q
 key='V%02d'%(1+len(stations))
 yaw=degrees(atan2(a-x,y-b))%360.
 pitch=degrees(atan2(c-z,hypot(a-x,b-y)))if tilt is None else tilt
 stations.append(dict(id=key,code=code,title=title,part=len(regions)-1,photo='P%02d'%n,eye=[x,y,z],angle=round(yaw,4),tilt=round(pitch,3),hint=hint))
part('南门与沁园')
add(3,'A01','南门外',2.22,hint='穿过门洞，能看见一教。向后转身是北二环和石津干渠。')
add(4,'A02','一教前广场',2.14)
add(13,'A03','教学楼间的林荫道')
add(58,'H03','青藏道 · 精心育人')
add(55,'H01','沁园 · 世纪钟',hint='一边是世纪钟，另一边是两池之间的步道和圆形广场。')
add(21,'C01','图书馆门前',2.29)
add(10,'H01','空中 · 校园中轴',tilt=-30,hint='低空俯瞰沁园双池、图书馆和一教的相对位置。')
part('西门、铁道与操场')
add(105,'W06','西门 · 胜利西街',hint='面向书法校名墙，反向可看京广铁路和高铁。')
add(108,'W05','科技实验楼正门',eye=(-76.016,156.82,2.371),look=(-69.,138.,10.69))
add(43,'G01','东风 4 型机车',3.675,hint='东风 4 型 7149 号机车停在站台边。转向北面可看桥梁和线路实训场。')
add(46,'G03','实训场 · 桥梁')
add(93,'A03','二教南门廊',2.38)
add(94,'A04','三教西门',hint='保留骑行画面中的旧三教外观。')
add(32,'F05','活动中心体育馆',2.14,hint='按校方公布的效果图复原。旧馆可在「新旧场馆对照」中查看。')
add(106,'W10','德馨食堂门前',eye=(28.8,-20.8,1.762),look=(21,-20.7,2.92),hint='西区原工程保留了门头、玻璃门和门前停放的车辆。')
add(88,'W01','十八栋南入口',eye=(6.8,85.,2.308),look=(4,66,10.7))
add(31,'W09','北侧篮球场',eye=(-10.5,-94,1.905),look=(-21,-103,2.7))
add(107,'W09','西操场 · 北弯道',eye=(-100.91,-106.74,1.958),tilt=11.8)
add(106,'W01','西操场 · 望十八栋',eye=(-126.7,29.3,1.843),look=(-9,0.,23.4))
add(98,'F04','空中 · 新馆与十八栋',eye=(134.,99.,104.),look=(53.,15.,21.),hint='往下看，中庭和连廊把融创中心与活动中心连在一起。外观按校方方案表现。')
part('基教与实验楼')
add(61,'H02','詹天佑像与前庭')
add(81,'B01','秋实路',tilt=5.41)
add(67,'H08','五教北院')
add(59,'H04','翠园 · 假山池畔')
add(36,'D03','材料试验中心')
add(20,'B02','基教 · 南侧柱廊',2.31,tilt=16.9)
add(82,'H09','基教 · 北广场',tilt=18.5)
add(102,'B04','学生综合服务大厅')
part('公寓与运动场地')
add(14,'H06','八零广场')
add(38,'E09','九号公寓前',2.1,tilt=10.52)
add(84,'H07','林下运动雕塑')
add(51,'J05','羽毛球场',2.324,tilt=2.)
add(87,'E07','宿舍横街',2.086)
add(41,'E17','综合餐厅前',eye=(579.20,125.28,2.28),look=(610.7,119.97,6.91))
add(49,'J03','泽园旁篮球场')
part('泽园、春晖楼与东门')
add(64,'H05','泽园 · 藤廊')
add(63,'H05','泽园 · 石阶与纪念台')
add(28,'D01','春晖楼 · 门厅外',2.2,hint='从春晖楼南侧向北看，架空门厅尽头是泽园。')
add(30,'D02','开元楼南面',eye=(496.8,258.717,2.377))
add(85,'D05','大礼堂东南侧门')
add(79,'E06','夏馨路 · 生活区入口')
add(69,'M04','秦沈道 · 居住区入口')
add(72,'N03','东门路与家属区')
add(71,'N05','东门内侧',hint='街对面是胜利北街，回头看门内的沿街住宅。')
assert len(stations)==44
# A conservative, bidirectional station graph. Long jumps at region boundaries are in the index only.
edges=[(i,i+1)for i in range(1,44)if i not in (7,16,19,20,28,39,41)]
edges+=[(1,7),(1,11),(2,7),(3,12),(4,14),(5,7),(5,24),(6,22),(7,20),(7,26),
 (8,16),(8,19),(9,13),(9,16),(10,12),(12,14),(14,16),(14,20),(15,17),(15,20),(16,19),(17,20),(19,20),(20,21),
 (22,27),(24,26),(26,40),(26,41),(27,29),(28,29),(29,31),(29,41),(30,42),(31,33),(32,34),
 (33,41),(34,36),(35,37),(37,41),(38,40),(40,41),(42,43)]
for j,row in enumerate(stations,1):
 row['near']=['V%02d'%k for k in sorted(set(b if a==j else a for a,b in edges if j in (a,b)))]
 assert row['near']and row['id'] not in row['near']
if __name__=='__main__':
 target=here/'导览'/'环景机位.json'
 target.write_text(json.dumps(dict(parts=regions,stops=stations),ensure_ascii=False,indent=1)+'\n','utf8')
 print('360°',len(stations),'stations',len(regions),'sections')
