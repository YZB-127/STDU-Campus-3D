"""铁大 · 校园取景台   |   Blender 5.3

在校本部主工程中打开「脚本」工作区，将本文件作为文本打开，按 Alt+P 运行。
回到 3D 视图，N 键 → 铁大。只在当前进程注册。退出 Blender 后自动失效。
不会保存文件或修改几何。切换机位会设置活动场景与相机，切换片段还会跳到相应帧。
"""
import bpy
import math
import unicodedata
from mathutils import Vector

# Compact index generated from the same catalog as the offline guide.
PLACES = {
    'A01': {'title': '南门', 'aliases': '正门 校门 北二环东路17号 主门 学校大门', 'group': '校门与沿街', 'shots': ['P18', 'P03', 'P77', 'P05', 'P111'], 'at': [169, 257], 'height': 7.82, 'size': 49, 'ext': False, 'view': [-0.01, -0.084, 18.87, 3.547, 45.36, 169, 259.88]},
    'W06': {'title': '西门', 'aliases': '胜利西街 西校门', 'group': '校门与沿街', 'shots': ['P105', 'P11', 'P92', 'P106'], 'at': [-150.4, 74.1], 'height': 8, 'size': 45, 'ext': False, 'view': [-1.315, 0.136, 45, 3.51]},
    'N05': {'title': '东门', 'aliases': '家属院 胜利北街', 'group': '校门与沿街', 'shots': ['P109', 'P71', 'P72', 'P75', 'P73'], 'at': [793.4, -205.6], 'height': 4, 'size': 39, 'ext': True, 'view': [1.58, 0.33]},
    'L03': {'title': '北二环东路', 'aliases': '北二环 南门 城市道路', 'group': '校门与沿街', 'shots': ['P54', 'P78', 'P77', 'P112', 'P52'], 'at': [168, 292], 'height': 2, 'size': 194, 'ext': False, 'view': []},
    'W07': {'title': '胜利西街', 'aliases': '西门 西外环', 'group': '校门与沿街', 'shots': ['P11', 'P105', 'P92', 'P16'], 'at': [-171, 70], 'height': 4, 'size': 165, 'ext': False, 'view': []},
    'L04': {'title': '石津干渠与天桥', 'aliases': '南门 河 水渠 过街桥', 'group': '校门与沿街', 'shots': ['P54', 'P78', 'P112', 'P05'], 'at': [170, 315], 'height': 5, 'size': 155, 'ext': False, 'view': [-0.2, 0.718, 223]},
    'A02': {'title': '第一教学楼', 'aliases': '一教 1教 双内院', 'group': '教学与科研', 'shots': ['P124', 'P04', 'P15', 'P05', 'P111', 'P86'], 'at': [169.0, 182.285], 'height': 24.01, 'size': 85.98, 'ext': False, 'view': [0.322, -0.147, 22.145, 6.517, 49.712, 169, 202.14]},
    'A03': {'title': '第二教学楼', 'aliases': '二教 2教', 'group': '教学与科研', 'shots': ['P93', 'P35', 'P86', 'P17'], 'at': [53.513, 167.297], 'height': 21.96, 'size': 79.95, 'ext': False, 'view': []},
    'A04': {'title': '第三教学楼', 'aliases': '三教 3教 旧三教 老三教', 'group': '教学与科研', 'shots': ['P94', 'P35', 'P17'], 'at': [35.65, 130.5], 'height': 12.87, 'size': 42, 'ext': False, 'view': [-1.28, 0.57, 78]},
    'A05': {'title': '第四教学楼', 'aliases': '四教 4教', 'group': '教学与科研', 'shots': ['P95', 'P86', 'P35', 'P05'], 'at': [273.89, 187.485], 'height': 16.44, 'size': 79.08, 'ext': False, 'view': [3.06, 0.674]},
    'B01': {'title': '第五教学楼', 'aliases': '五教 5教 北院', 'group': '教学与科研', 'shots': ['P67', 'P80', 'P24', 'P10'], 'at': [270, 58], 'height': 16.44, 'size': 83, 'ext': False, 'view': [3.07, 0.56]},
    'B02': {'title': '基础教学大楼', 'aliases': '基教 基础教学楼 基教楼 19层', 'group': '教学与科研', 'shots': ['P113', 'P114', 'P115', 'P116', 'P127', 'P128', 'P06', 'P19', 'P20', 'P68', 'P82'], 'at': [360.1, 38.744], 'height': 80.97, 'size': 97.39, 'ext': False, 'view': [-0.134, 0.214, 121.88, 36.76, 50.4, 360.1, 46.85]},
    'C01': {'title': '图书馆', 'aliases': '图书楼 书库 自习室', 'group': '教学与科研', 'shots': ['P21', 'P123', 'P10', 'P26', 'P111', 'P60'], 'at': [153, 58], 'height': 23, 'size': 89, 'ext': False, 'view': [0.604, -0.071, 23.69, 5.082, 48.904, 161.2, 66]},
    'C02': {'title': '计算机实验楼', 'aliases': '计算机中心 机房', 'group': '教学与科研', 'shots': ['P10', 'P26', 'P09'], 'at': [188, 35], 'height': 19, 'size': 63, 'ext': False, 'view': [1.38, 0.8, 99]},
    'W05': {'title': '科技实验楼', 'aliases': '科技楼 实验大楼 科技综合楼', 'group': '教学与科研', 'shots': ['P108', 'P11', 'P88', 'P92', 'P52'], 'at': [-59, 111], 'height': 98.45, 'size': 136, 'ext': False, 'view': [-0.86, 0.47]},
    'B03': {'title': '国家重点实验室', 'aliases': '科研楼 实验楼 国家重点实验室', 'group': '教学与科研', 'shots': ['P25', 'P22', 'P83', 'P09'], 'at': [259.481, -100.286], 'height': 45.62, 'size': 71.32, 'ext': False, 'view': []},
    'C05': {'title': '土木科研楼', 'aliases': '土木工程学院 土木实验楼', 'group': '教学与科研', 'shots': ['P97', 'P22', 'P09'], 'at': [160.953, -158.357], 'height': 24.53, 'size': 89.58, 'ext': False, 'view': [0.35, 0.801]},
    'F03': {'title': '机械工程学院', 'aliases': '机械实验楼 粉色实验楼 旧机械楼', 'group': '教学与科研', 'shots': ['P31', 'P98', 'P09'], 'at': [56.97, -56.85], 'height': 25.4, 'size': 49.94, 'ext': False, 'view': [0.16, 0.302, 24.2, 12.32, 67]},
    'D04': {'title': '第一实验楼', 'aliases': '一实 一号实验楼 阶梯教室', 'group': '教学与科研', 'shots': ['P36', 'P33', 'P35'], 'at': [328.2, 116.87], 'height': 16.3, 'size': 54.86, 'ext': False, 'view': [1.14, 0.88, 91]},
    'C03': {'title': '第三实验楼', 'aliases': '三实 三号实验楼', 'group': '教学与科研', 'shots': ['P96', 'P09', 'P22', 'P24'], 'at': [161.119, -22.701], 'height': 18.32, 'size': 80.63, 'ext': False, 'view': [0.3, 0.732]},
    'F02': {'title': '西北实验楼群', 'aliases': '四实 六实 材料教学 第四实验楼 第六实验楼', 'group': '教学与科研', 'shots': ['P31', 'P98', 'P09', 'P99'], 'at': [79.327, -88.942], 'height': 16.24, 'size': 69.03, 'ext': False, 'view': [1.725, 0.77, 124]},
    'D03': {'title': '第五实验楼', 'aliases': '五实 材料试验中心 材料实验中心', 'group': '教学与科研', 'shots': ['P36', 'P33', 'P35'], 'at': [310.074, 116.745], 'height': 28.71, 'size': 54.44, 'ext': False, 'view': [-1.15, 0.42]},
    'C04': {'title': '第九实验楼', 'aliases': '九实 九号实验楼 詹天佑像', 'group': '教学与科研', 'shots': ['P23', 'P61', 'P22', 'P09'], 'at': [175, -90], 'height': 31.03, 'size': 82, 'ext': False, 'view': [-1.18, 0.7, 134]},
    'B06': {'title': '实验附房', 'aliases': '球场西北角', 'group': '教学与科研', 'shots': ['P09', 'P22', 'P24'], 'at': [254, -58], 'height': 9, 'size': 72, 'ext': False, 'view': []},
    'F01': {'title': '工程训练与创新创业中心', 'aliases': '工程训练中心 创新创业中心 金工实习', 'group': '教学与科研', 'shots': ['P99', 'P31', 'P09'], 'at': [71.745, -156.008], 'height': 12.09, 'size': 52.08, 'ext': False, 'view': [0.72, 0.729]},
    'D10': {'title': '教材中心与水力实验用房', 'aliases': '教材中心 水力实验室', 'group': '教学与科研', 'shots': ['P35', 'P86', 'P05'], 'at': [254.748, 236.953], 'height': 9.69, 'size': 92.06, 'ext': False, 'view': [0.02, 0.845]},
    'D01': {'title': '春晖楼', 'aliases': '行政楼 春辉楼', 'group': '院落与公共建筑', 'shots': ['P27', 'P125', 'P28', 'P29', 'P65', 'P07'], 'at': [496.821, 180.775], 'height': 52.17, 'size': 99.16, 'ext': False, 'view': [0.056, 0.165, 86.1, 23.917, 47.6, 496.821, 176.41]},
    'D02': {'title': '开元楼', 'aliases': '红星 老楼', 'group': '院落与公共建筑', 'shots': ['P30', 'P126', 'P07', 'P27', 'P35'], 'at': [496.782, 236.39], 'height': 13.17, 'size': 85.08, 'ext': False, 'view': [0.491, -0.121, 19.22, 5.722, 60.25, 496.8, 245.67]},
    'D05': {'title': '大礼堂', 'aliases': '职工活动中心', 'group': '院落与公共建筑', 'shots': ['P34', 'P85', 'P35'], 'at': [379.866, 117.32], 'height': 19.34, 'size': 70.89, 'ext': False, 'view': []},
    'B04': {'title': '学生综合服务大厅', 'aliases': '浴室 开水房 澡堂 大厅 校医院 医务室 校医', 'group': '院落与公共建筑', 'shots': ['P102', 'P09', 'P24'], 'at': [326.429, -97.907], 'height': 26.29, 'size': 49.55, 'ext': False, 'view': []},
    'D06': {'title': '学生第三栋宿舍', 'aliases': '3号公寓 3号宿舍 3号楼 3栋 三栋 第三栋 第三栋宿舍 学生宿舍3栋 三舍 三号公寓 三号宿舍 3号院', 'group': '宿舍与食堂', 'shots': ['P104', 'P35', 'P103'], 'at': [348.641, 183.707], 'height': 20.8, 'size': 57.42, 'ext': False, 'view': [0.38, 0.752]},
    'D08': {'title': '学术交流中心', 'aliases': '招待所 宾馆', 'group': '院落与公共建筑', 'shots': ['P103', 'P35', 'P104'], 'at': [359.459, 236.101], 'height': 23.98, 'size': 78.15, 'ext': False, 'view': []},
    'M01': {'title': '西北教工住宅', 'aliases': '家属区 西北 西区 家属院', 'group': '院落与公共建筑', 'shots': ['P74', 'P31', 'P76'], 'at': [-22.51, -168.299], 'height': 19.88, 'size': 132.2, 'ext': False, 'view': [-0.25, 0.935]},
    'M02': {'title': '冬韵路北住宅', 'aliases': '家属区 围墙', 'group': '院落与公共建筑', 'shots': ['P74', 'P24', 'P76'], 'at': [309.472, -168.406], 'height': 19.88, 'size': 178.84, 'ext': False, 'view': [0.15, 0.87]},
    'M03': {'title': '西康道东侧院落', 'aliases': '北侧家属区 家属院', 'group': '院落与公共建筑', 'shots': ['P69', 'P74', 'P76'], 'at': [449.442, -164.863], 'height': 10.87, 'size': 61.72, 'ext': False, 'view': [0.2, 0.966]},
    'M04': {'title': '秦沈道旁住宅与小店', 'aliases': '小卖铺 家属院 东门路', 'group': '院落与公共建筑', 'shots': ['P69', 'P72', 'P74'], 'at': [576.707, -166.65], 'height': 19.84, 'size': 153.12, 'ext': False, 'view': [0.35, 0.968]},
    'N01': {'title': '北部家属院', 'aliases': '北部家属区 教工宿舍 家属楼', 'group': '院落与公共建筑', 'shots': ['P74', 'P70', 'P76'], 'at': [167.789, -290.177], 'height': 34.47, 'size': 475.64, 'ext': True, 'view': [0.28, 0.87, 698]},
    'N02': {'title': '红瓦住宅区', 'aliases': '红瓦房 北部生活区', 'group': '院落与公共建筑', 'shots': ['P74', 'P70', 'P76'], 'at': [583.855, -290.354], 'height': 21.42, 'size': 323.41, 'ext': True, 'view': [0.2, 0.85, 571]},
    'N03': {'title': '东门路', 'aliases': '家属院 生活小院 秦沈道', 'group': '院落与公共建筑', 'shots': ['P72', 'P71', 'P75', 'P69'], 'at': [676, -205], 'height': 12, 'size': 149, 'ext': True, 'view': [-1.38, 0.38]},
    'N04': {'title': '东街北侧住宅', 'aliases': '东门外 高层 背景', 'group': '院落与公共建筑', 'shots': ['P75', 'P76', 'P70'], 'at': [826.905, -295.867], 'height': 92.89, 'size': 171.07, 'ext': True, 'view': []},
    'N06': {'title': '胜利北街', 'aliases': '小店 商业街 东门外', 'group': '院落与公共建筑', 'shots': ['P73', 'P109', 'P75'], 'at': [810, -178], 'height': 9, 'size': 122, 'ext': True, 'view': [1.45, 0.512, 178]},
    'W01': {'title': '18 栋学生公寓', 'aliases': '第18栋 18号楼 十八栋 18号公寓 18号宿舍 18栋宿舍 18舍', 'group': '宿舍与食堂', 'shots': ['P106', 'P88', 'P11', 'P107'], 'at': [0, 0], 'height': 88.67, 'size': 156, 'ext': False, 'view': [-1.13, 0.52]},
    'W10': {'title': '德馨食堂', 'aliases': '德馨餐厅 18栋 食堂', 'group': '宿舍与食堂', 'shots': ['P88', 'P106', 'P11'], 'at': [18.6, 20.65], 'height': 7, 'size': 55, 'ext': False, 'view': [1.58, 0.023, 16.8, 3.2]},
    'E15': {'title': '学一食堂', 'aliases': '学一 第一食堂 一食堂 第一餐厅 一餐厅 学1 学一餐厅 禧进甲餐厅 一食 一餐', 'group': '宿舍与食堂', 'shots': ['P117', 'P118', 'P121', 'P40', 'P39', 'P08'], 'at': [616.107, -104.368], 'height': 20.77, 'size': 76.64, 'ext': False, 'view': [-1.739, -0.158, 15.668, 4.96, 65.32, 585.08, -94.943]},
    'E16': {'title': '学二食堂', 'aliases': '学二 第二食堂 二食堂 第二餐厅 二餐厅 学2 学二餐厅 二餐 二食', 'group': '宿舍与食堂', 'shots': ['P119', 'P120', 'P121', 'P40', 'P39', 'P79', 'P08'], 'at': [619.175, -42.843], 'height': 11.87, 'size': 70.02, 'ext': False, 'view': [-1.568, -0.078, 20.02, 4.885, 54.35, 592.4, -55.619]},
    'E17': {'title': '综合餐厅', 'aliases': '综合食堂 餐厅', 'group': '宿舍与食堂', 'shots': ['P122', 'P41', 'P50', 'P39', 'P101'], 'at': [627.843, 119.971], 'height': 16.95, 'size': 49.67, 'ext': False, 'view': [-1.512, -0.203, 15.73, 6.469, 67.18, 610.2, 119.99]},
    'B05': {'title': '1 号公寓', 'aliases': '1号宿舍 1栋 一号公寓 一号楼 一舍', 'group': '宿舍与食堂', 'shots': ['P24', 'P09', 'P19'], 'at': [379.441, -101.746], 'height': 21.79, 'size': 45.99, 'ext': False, 'view': []},
    'D07': {'title': '2 号公寓', 'aliases': '2号宿舍 2栋 二号公寓 二号楼 二舍', 'group': '宿舍与食堂', 'shots': ['P104', 'P35', 'P103'], 'at': [408.474, 189.349], 'height': 12.29, 'size': 42, 'ext': False, 'view': [-0.22, 0.73, 69]},
    'D09': {'title': '留学生公寓', 'aliases': '国际学生公寓 南侧楼', 'group': '宿舍与食堂', 'shots': ['P103', 'P104', 'P35'], 'at': [413.398, 239.089], 'height': 16.82, 'size': 42, 'ext': False, 'view': [1.25, 0.69, 76]},
    'E04': {'title': '4 号公寓', 'aliases': '4号楼 4号宿舍 4栋 四号公寓 四号楼 四舍 四栋 宿舍', 'group': '宿舍与食堂', 'shots': ['P100', 'P37', 'P39'], 'at': [537.26, 58.169], 'height': 23.6, 'size': 69.71, 'ext': False, 'view': []},
    'E05': {'title': '5 号公寓', 'aliases': '5号楼 5号宿舍 5栋 五号公寓 五号楼 五舍 五栋 宿舍', 'group': '宿舍与食堂', 'shots': ['P100', 'P37', 'P08'], 'at': [452.626, 58.193], 'height': 23.6, 'size': 70.87, 'ext': False, 'view': []},
    'E06': {'title': '6 号公寓', 'aliases': '6号楼 6号宿舍 6栋 六号公寓 六号楼 六舍 六栋 宿舍', 'group': '宿舍与食堂', 'shots': ['P87', 'P39', 'P08'], 'at': [615.422, 18.576], 'height': 22.66, 'size': 56.14, 'ext': False, 'view': [0.47, 0.756]},
    'E07': {'title': '7 号公寓', 'aliases': '7号楼 7号宿舍 7栋 七号公寓 七号楼 七舍 七栋 宿舍', 'group': '宿舍与食堂', 'shots': ['P100', 'P87', 'P37'], 'at': [537.038, 17.719], 'height': 23.6, 'size': 70.02, 'ext': False, 'view': [0.114, 0.784]},
    'E08': {'title': '8 号公寓', 'aliases': '8号楼 8号宿舍 8栋 八号公寓 八号楼 八舍 八栋 宿舍', 'group': '宿舍与食堂', 'shots': ['P100', 'P37', 'P87'], 'at': [452.644, 17.617], 'height': 23.6, 'size': 70.93, 'ext': False, 'view': [-0.105, 0.804]},
    'E09': {'title': '9 号公寓', 'aliases': '9号楼 9号宿舍 9栋 九号公寓 九号楼 九舍 九栋 宿舍', 'group': '宿舍与食堂', 'shots': ['P38', 'P39', 'P08'], 'at': [494.731, -52.46], 'height': 28.25, 'size': 112.18, 'ext': False, 'view': []},
    'E10': {'title': '10 号公寓', 'aliases': '10号楼 10号宿舍 10栋 十号公寓 十号楼 十舍 十栋 宿舍', 'group': '宿舍与食堂', 'shots': ['P42', 'P39', 'P08'], 'at': [533.69, -104.312], 'height': 21.98, 'size': 73.45, 'ext': False, 'view': [0.04, 0.678]},
    'E11': {'title': '11 号公寓', 'aliases': '11号楼 11号宿舍 11栋 十一号公寓 十一号楼 十一舍 十一栋 宿舍', 'group': '宿舍与食堂', 'shots': ['P42', 'P39', 'P08'], 'at': [454.146, -104.334], 'height': 21.98, 'size': 73.45, 'ext': False, 'view': [-0.29, 0.704]},
    'E12': {'title': '12 号公寓', 'aliases': '12号楼 12号宿舍 12栋 十二号公寓 十二号楼 十二舍 十二栋 宿舍', 'group': '宿舍与食堂', 'shots': ['P101', 'P39', 'P50'], 'at': [609.922, 201.167], 'height': 22.48, 'size': 75.35, 'ext': False, 'view': []},
    'E13': {'title': '13 号公寓', 'aliases': '13号楼 13号宿舍 13栋 十三号公寓 十三号楼 十三舍 十三栋 宿舍', 'group': '宿舍与食堂', 'shots': ['P101', 'P39', 'P50'], 'at': [617.736, 161.272], 'height': 22.48, 'size': 58.95, 'ext': False, 'view': [0.15, 0.82]},
    'E14': {'title': '14 号公寓', 'aliases': '14号楼 14号宿舍 14栋 十四号公寓 十四号楼 十四舍 十四栋 宿舍', 'group': '宿舍与食堂', 'shots': ['P87', 'P39', 'P100'], 'at': [615.967, 58.361], 'height': 21.81, 'size': 55.98, 'ext': False, 'view': []},
    'W09': {'title': '西操场', 'aliases': '田径场 足球场 跑道 西体育场 运动场 篮球场', 'group': '园林与运动', 'shots': ['P107', 'P106', 'P11', 'P90'], 'at': [-81, -22], 'height': 4, 'size': 200, 'ext': False, 'view': [-1.49, 0.902]},
    'F05': {'title': '活动中心体育馆', 'aliases': '体育馆 篮球馆 融创和活动中心 体育教学馆 新体育馆', 'group': '园林与运动', 'shots': ['P32', 'P98', 'P31', 'P11'], 'at': [70.376, 46.471], 'height': 18.99, 'size': 64.44, 'ext': False, 'view': [0.156, 0.386, 84]},
    'F04': {'title': '融创中心', 'aliases': '融创和活动中心 游泳教学场 游泳池 游泳馆 泳池 旧馆', 'group': '园林与运动', 'shots': ['P98', 'P32', 'P31', 'P11'], 'at': [67.98, -13.5], 'height': 43.93, 'size': 65, 'ext': False, 'view': [0.61, 0.475, 124, 20]},
    'H01': {'title': '沁园与世纪钟', 'aliases': '钟塔 双池 校钟 读书像', 'group': '园林与运动', 'shots': ['P55', 'P56', 'P57', 'P60', 'P66', 'P10'], 'at': [132, 112], 'height': 10, 'size': 51, 'ext': False, 'view': [1.5707, -0.05, 32.361, 3.739, 32.98, 127.61, 111.856]},
    'H02': {'title': '詹天佑像', 'aliases': '雕塑 九实 前庭', 'group': '园林与运动', 'shots': ['P61', 'P23', 'P22'], 'at': [143.7, -89.2], 'height': 5, 'size': 47, 'ext': False, 'view': [-1.576, 0.19, 29, 2.88]},
    'H03': {'title': '精心育人', 'aliases': '青藏道 石刻 校训', 'group': '园林与运动', 'shots': ['P58', 'P13', 'P05'], 'at': [90.9, 111.9], 'height': 5, 'size': 47, 'ext': False, 'view': [1.569, 0.056, 12.42, 2.35]},
    'H04': {'title': '翠园', 'aliases': '假山 池塘 园林', 'group': '园林与运动', 'shots': ['P59', 'P33', 'P60'], 'at': [270.4, 116.6], 'height': 6.49, 'size': 70.43, 'ext': False, 'view': [-1.57, 0.51, 48, 2.89]},
    'H05': {'title': '泽园', 'aliases': '藤廊 纪念台 石阶 园林 毛主席像 毛泽东雕像 毛主席雕像', 'group': '园林与运动', 'shots': ['P63', 'P64', 'P65', 'P29', 'P37'], 'at': [479.974, 118.653], 'height': 12.08, 'size': 100.18, 'ext': False, 'view': [0.59, 0.969, 148, 6]},
    'H06': {'title': '八零广场', 'aliases': '八〇广场 80广场 纪念石 铁道兵', 'group': '园林与运动', 'shots': ['P14', 'P62', 'P79'], 'at': [455.7, -15.8], 'height': 6, 'size': 60, 'ext': False, 'view': [-1.571, 0.058, 25.12, 2.56]},
    'H07': {'title': '运动雕塑', 'aliases': '运动员 羽毛球场', 'group': '园林与运动', 'shots': ['P84', 'P51', 'P39'], 'at': [515.647, -15.343], 'height': 4.75, 'size': 42, 'ext': False, 'view': [-1.57, 0.255, 37, 3.12]},
    'H08': {'title': '五教北院', 'aliases': '花园 院落', 'group': '园林与运动', 'shots': ['P67', 'P80', 'P24'], 'at': [271, 27], 'height': 2, 'size': 66, 'ext': False, 'view': [2.98, 0.788, 115]},
    'H09': {'title': '基教北广场', 'aliases': '基础教学大楼 北广场', 'group': '园林与运动', 'shots': ['P68', 'P82', 'P19'], 'at': [358, -31], 'height': 4, 'size': 90, 'ext': False, 'view': [2.75, 0.47]},
    'H10': {'title': '南门内广场', 'aliases': '一教花坛 林荫路', 'group': '园林与运动', 'shots': ['P77', 'P04', 'P86', 'P05'], 'at': [169, 225], 'height': 3, 'size': 90, 'ext': False, 'view': [0.11, 0.921, 124]},
    'J02': {'title': '基教西北篮球场', 'aliases': '篮球 体育', 'group': '园林与运动', 'shots': ['P19', 'P09', 'P80'], 'at': [280.204, -23.098], 'height': 4.06, 'size': 42, 'ext': False, 'view': []},
    'J03': {'title': '春晖楼北篮球场', 'aliases': '篮球 泽园', 'group': '园林与运动', 'shots': ['P49', 'P37', 'P65'], 'at': [550.301, 120.29], 'height': 4.06, 'size': 55.1, 'ext': False, 'view': []},
    'J04': {'title': '综合餐厅西篮球场', 'aliases': '篮球 体育', 'group': '园林与运动', 'shots': ['P50', 'P41', 'P39'], 'at': [593.568, 117.74], 'height': 4.06, 'size': 57.15, 'ext': False, 'view': [0.14, 0.983, 83]},
    'J05': {'title': '羽毛球场', 'aliases': '羽毛球 体育', 'group': '园林与运动', 'shots': ['P51', 'P84', 'P39'], 'at': [551.588, -14.099], 'height': 3.24, 'size': 42, 'ext': False, 'view': [1.78, 1.04, 73]},
    'G01': {'title': '东风 4 型 7149 号机车', 'aliases': '东风4 火车头 绿皮火车 机车 铁道实训', 'group': '铁道与实训', 'shots': ['P43', 'P44', 'P45', 'P110'], 'at': [-10.8, 242.6], 'height': 4.6, 'size': 35, 'ext': False, 'view': [-1.35, 0.078, 24, 2.11]},
    'G02': {'title': '机车棚与站台', 'aliases': '雨棚 西南铁道实训基地', 'group': '铁道与实训', 'shots': ['P45', 'P110', 'P43'], 'at': [9, 242], 'height': 7, 'size': 74, 'ext': False, 'view': [-1.22, 0.74, 116]},
    'G03': {'title': '桥梁实训场', 'aliases': '拱桥 斜拉桥 铁道文化园', 'group': '铁道与实训', 'shots': ['P46', 'P47', 'P110'], 'at': [-2.873, 227.96], 'height': 8.38, 'size': 67.86, 'ext': False, 'view': [-1.12, 0.673, 93]},
    'G04': {'title': '线路实训区', 'aliases': '信号与道岔 铁道实训基地', 'group': '铁道与实训', 'shots': ['P110', 'P47', 'P48'], 'at': [1, 212], 'height': 5, 'size': 78, 'ext': False, 'view': [2.52, 0.748, 92]},
    'G05': {'title': '西南实训配楼', 'aliases': '实训场 停车院', 'group': '铁道与实训', 'shots': ['P48', 'P12', 'P110'], 'at': [63.723, 227.572], 'height': 16.1, 'size': 68.07, 'ext': False, 'view': []},
    'G06': {'title': '西区生活配楼', 'aliases': '临街店面 科技实验楼南侧', 'group': '铁道与实训', 'shots': ['P11', 'P88', 'P52'], 'at': [-75.966, 172.13], 'height': 12.45, 'size': 49.56, 'ext': False, 'view': []},
    'W08': {'title': '京广铁路', 'aliases': '京广线 铁路 轨道 车站', 'group': '铁道与实训', 'shots': ['P53', 'P52', 'P92', 'P90'], 'at': [-249, -45], 'height': 3, 'size': 195, 'ext': False, 'view': []},
    'L08': {'title': '京广高铁动车组', 'aliases': '复兴号 CR400AF 高铁 动车组 火车 列车', 'group': '铁道与实训', 'shots': ['P89', 'P90', 'P91', 'P92', 'P53'], 'at': [-237, 156], 'height': 6, 'size': 98, 'ext': False, 'view': [-0.688, 0.197, 79, 4.2]},
}

PHOTOS = {
    'P01': {'title': '校本部全景', 'group': '全景与总图', 'links': []},
    'P02': {'title': '总平面 · 上北下南', 'group': '全景与总图', 'links': []},
    'P03': {'title': '从南门看一教', 'group': '校门与街道', 'links': ['A01']},
    'P04': {'title': '一教 · 正立面', 'group': '教学与科研', 'links': ['A02', 'H10']},
    'P05': {'title': '南门与沁园', 'group': '全景与总图', 'links': ['D10', 'H03', 'A01', 'L04', 'A02', 'A05', 'H10']},
    'P06': {'title': '基础教学大楼', 'group': '教学与科研', 'links': ['B02']},
    'P07': {'title': '春晖楼与开元楼', 'group': '院落与公共建筑', 'links': ['D02', 'D01']},
    'P08': {'title': '生活区 · 东北回望', 'group': '全景与总图', 'links': ['E05', 'E06', 'E09', 'E10', 'E11', 'E15', 'E16']},
    'P09': {'title': '实验楼区', 'group': '全景与总图', 'links': ['B06', 'C03', 'B04', 'B05', 'J02', 'C02', 'C05', 'F03', 'F02', 'F01', 'B03', 'C04']},
    'P10': {'title': '图书馆与世纪钟', 'group': '教学与科研', 'links': ['C02', 'C01', 'B01', 'H01']},
    'P11': {'title': '西门、18 栋与西操场', 'group': '全景与总图', 'links': ['W07', 'G06', 'W06', 'W05', 'W01', 'W10', 'W09', 'F05', 'F04']},
    'P12': {'title': '铁道实训基地', 'group': '铁道与实训', 'links': ['G05']},
    'P13': {'title': '林荫道', 'group': '校门与街道', 'links': ['H03']},
    'P14': {'title': '八零广场', 'group': '园林与运动', 'links': ['H06']},
    'P15': {'title': '一教 · 双内院', 'group': '教学与科研', 'links': ['A02']},
    'P16': {'title': '从胜利西街向东', 'group': '全景与总图', 'links': ['W07']},
    'P17': {'title': '西南鸟瞰', 'group': '全景与总图', 'links': ['A04', 'A03']},
    'P18': {'title': '南门 · 门楣', 'group': '校门与街道', 'links': ['A01']},
    'P19': {'title': '基础教学大楼 · 北面', 'group': '教学与科研', 'links': ['J02', 'B05', 'H09', 'B02']},
    'P20': {'title': '基础教学大楼 · 柱廊', 'group': '教学与科研', 'links': ['B02']},
    'P21': {'title': '图书馆 · 入口', 'group': '教学与科研', 'links': ['C01']},
    'P22': {'title': '西望科研楼', 'group': '全景与总图', 'links': ['B03', 'C05', 'B06', 'C03', 'C04', 'H02']},
    'P23': {'title': '第九实验楼 · 院中', 'group': '教学与科研', 'links': ['C04', 'H02']},
    'P24': {'title': '北区 · 屋顶', 'group': '全景与总图', 'links': ['B05', 'M02', 'B01', 'B06', 'B04', 'H08', 'C03']},
    'P25': {'title': '国家重点实验室', 'group': '教学与科研', 'links': ['B03']},
    'P26': {'title': '从夏馨路看图书馆', 'group': '教学与科研', 'links': ['C02', 'C01']},
    'P27': {'title': '正南望春晖楼', 'group': '院落与公共建筑', 'links': ['D01', 'D02']},
    'P28': {'title': '春晖楼 · 看向泽园', 'group': '院落与公共建筑', 'links': ['D01']},
    'P29': {'title': '从泽园望春晖楼', 'group': '院落与公共建筑', 'links': ['D01', 'H05']},
    'P30': {'title': '开元楼 · 红星', 'group': '院落与公共建筑', 'links': ['D02']},
    'P31': {'title': '西北教学与训练区', 'group': '全景与总图', 'links': ['F03', 'F02', 'F01', 'M01', 'F05', 'F04']},
    'P32': {'title': '活动中心体育馆', 'group': '园林与运动', 'links': ['F05', 'F04']},
    'P33': {'title': '从翠园看材料中心', 'group': '教学与科研', 'links': ['D04', 'D03', 'H04']},
    'P34': {'title': '大礼堂与职工活动中心', 'group': '院落与公共建筑', 'links': ['D05']},
    'P35': {'title': '南区沿街院落', 'group': '全景与总图', 'links': ['D10', 'A03', 'A04', 'D06', 'D08', 'D07', 'A05', 'D04', 'D03', 'D05', 'D09', 'D02']},
    'P36': {'title': '材料试验中心 · 正面', 'group': '教学与科研', 'links': ['D04', 'D03']},
    'P37': {'title': '公寓与泽园', 'group': '宿舍与食堂', 'links': ['E04', 'E05', 'E08', 'J03', 'E07', 'H05']},
    'P38': {'title': '9 号公寓', 'group': '宿舍与食堂', 'links': ['E09']},
    'P39': {'title': '学生生活区', 'group': '宿舍与食堂', 'links': ['E06', 'E09', 'E10', 'E11', 'E12', 'E13', 'E14', 'E04', 'H07', 'J04', 'J05', 'E17', 'E15', 'E16']},
    'P40': {'title': '学一食堂与学二食堂', 'group': '宿舍与食堂', 'links': ['E15', 'E16']},
    'P41': {'title': '综合餐厅', 'group': '宿舍与食堂', 'links': ['E17', 'J04']},
    'P42': {'title': '10、11 号公寓', 'group': '宿舍与食堂', 'links': ['E10', 'E11']},
    'P43': {'title': '东风4 7149 · 西端', 'group': '铁道与实训', 'links': ['G01', 'G02']},
    'P44': {'title': '机车东端与货车', 'group': '铁道与实训', 'links': ['G01']},
    'P45': {'title': '机车与站台', 'group': '铁道与实训', 'links': ['G02', 'G01']},
    'P46': {'title': '铁道实训场 · 桥面', 'group': '铁道与实训', 'links': ['G03']},
    'P47': {'title': '桥梁与线路实训场', 'group': '铁道与实训', 'links': ['G03', 'G04']},
    'P48': {'title': '西南实训院落', 'group': '铁道与实训', 'links': ['G05', 'G04']},
    'P49': {'title': '泽园旁 · 篮球场', 'group': '园林与运动', 'links': ['J03']},
    'P50': {'title': '食堂与双向篮架', 'group': '园林与运动', 'links': ['J04', 'E17', 'E12', 'E13']},
    'P51': {'title': '羽毛球场', 'group': '园林与运动', 'links': ['J05', 'H07']},
    'P52': {'title': '西南角 · 铁路与北二环', 'group': '铁道与实训', 'links': ['W08', 'G06', 'L03', 'W05']},
    'P53': {'title': '西校门侧 · 铁路', 'group': '铁道与实训', 'links': ['W08', 'L08']},
    'P54': {'title': '北二环上空', 'group': '校门与街道', 'links': ['L03', 'L04']},
    'P55': {'title': '沁园 · 从双池看钟塔', 'group': '园林与运动', 'links': ['H01']},
    'P56': {'title': '沁园 · 从池间看圆形广场', 'group': '园林与运动', 'links': ['H01']},
    'P57': {'title': '沁园 · 读书像与广场', 'group': '园林与运动', 'links': ['H01']},
    'P58': {'title': '青藏道 · 精心育人', 'group': '园林与运动', 'links': ['H03']},
    'P59': {'title': '翠园 · 假山', 'group': '园林与运动', 'links': ['H04']},
    'P60': {'title': '秋望沁园', 'group': '园林与运动', 'links': ['H04', 'H01', 'C01']},
    'P61': {'title': '第九实验楼 · 前庭', 'group': '园林与运动', 'links': ['H02', 'C04']},
    'P62': {'title': '八零广场 · 纪念石', 'group': '园林与运动', 'links': ['H06']},
    'P63': {'title': '泽园 · 石阶与纪念台', 'group': '园林与运动', 'links': ['H05']},
    'P64': {'title': '泽园 · 藤廊', 'group': '园林与运动', 'links': ['H05']},
    'P65': {'title': '泽园与春晖楼', 'group': '园林与运动', 'links': ['H05', 'J03', 'D01']},
    'P66': {'title': '沁园 · 林下对望', 'group': '园林与运动', 'links': ['H01']},
    'P67': {'title': '五教 · 北院', 'group': '教学与科研', 'links': ['B01', 'H08']},
    'P68': {'title': '基础教学大楼 · 北广场', 'group': '教学与科研', 'links': ['H09', 'B02']},
    'P69': {'title': '秦沈道 · 居住区入口', 'group': '校门与街道', 'links': ['M03', 'M04', 'N03']},
    'P70': {'title': '学校全景 · 含东门与家属院', 'group': '全景与总图', 'links': ['N01', 'N02', 'N04']},
    'P71': {'title': '东门 · 校内看向胜利北街', 'group': '校门与街道', 'links': ['N05', 'N03']},
    'P72': {'title': '东门路 · 家属院街景', 'group': '校门与街道', 'links': ['N03', 'M04', 'N05']},
    'P73': {'title': '东门以外的商业街', 'group': '校门与街道', 'links': ['N06', 'N05']},
    'P74': {'title': '北部住宅与校园分界', 'group': '校门与街道', 'links': ['M01', 'M02', 'N01', 'N02', 'M03', 'M04']},
    'P75': {'title': '东门路与街口', 'group': '校门与街道', 'links': ['N04', 'N03', 'N06', 'N05']},
    'P76': {'title': '扩展总平面 · 上北下南', 'group': '全景与总图', 'links': ['N04', 'M01', 'M02', 'M03', 'N01', 'N02']},
    'P77': {'title': '北二环 · 南门上空', 'group': '全景与总图', 'links': ['H10', 'A01', 'L03']},
    'P78': {'title': '北二环 · 朝西望去', 'group': '全景与总图', 'links': ['L03', 'L04']},
    'P79': {'title': '夏馨路 · 生活区口', 'group': '校门与街道', 'links': ['H06', 'E16']},
    'P80': {'title': '五教 · 北院俯瞰', 'group': '教学与科研', 'links': ['B01', 'H08', 'J02']},
    'P81': {'title': '秋实路 · 林荫', 'group': '校门与街道', 'links': []},
    'P82': {'title': '北广场 · 仰视', 'group': '教学与科研', 'links': ['H09', 'B02']},
    'P83': {'title': '科研院落 · 西侧疏散梯', 'group': '教学与科研', 'links': ['B03']},
    'P84': {'title': '运动雕塑与羽毛球场', 'group': '园林与运动', 'links': ['H07', 'J05']},
    'P85': {'title': '大礼堂 · 东南侧门廊', 'group': '院落与公共建筑', 'links': ['D05']},
    'P86': {'title': '教学楼与校门 · 高处南望', 'group': '全景与总图', 'links': ['A05', 'D10', 'A03', 'H10', 'A02']},
    'P87': {'title': '生活区 · 公寓横街', 'group': '宿舍与食堂', 'links': ['E06', 'E14', 'E07', 'E08']},
    'P88': {'title': '西南双楼 · 科技实验楼看十八栋', 'group': '教学与科研', 'links': ['W10', 'W01', 'G06', 'W05']},
    'P89': {'title': '京广高铁 · 列车近景', 'group': '铁道与实训', 'links': ['L08']},
    'P90': {'title': '京广高铁与西操场', 'group': '铁道与实训', 'links': ['L08', 'W09', 'W08']},
    'P91': {'title': '高铁驶过校园', 'group': '铁道与实训', 'links': ['L08']},
    'P92': {'title': '高铁侧望校门', 'group': '铁道与实训', 'links': ['W06', 'W07', 'W08', 'W05', 'L08']},
    'P93': {'title': '第二教学楼 · 南门廊', 'group': '教学与科研', 'links': ['A03']},
    'P94': {'title': '三教 · 西侧入口', 'group': '教学与科研', 'links': ['A04']},
    'P95': {'title': '四教 · 北立面与坡顶', 'group': '教学与科研', 'links': ['A05']},
    'P96': {'title': '第三实验楼与北区院落', 'group': '教学与科研', 'links': ['C03']},
    'P97': {'title': '土木工程学院实验楼', 'group': '教学与科研', 'links': ['C05']},
    'P98': {'title': '融创和活动中心', 'group': '教学与科研', 'links': ['F04', 'F03', 'F02', 'F05']},
    'P99': {'title': '工程训练与创新创业中心', 'group': '教学与科研', 'links': ['F01', 'F02']},
    'P100': {'title': '宿舍楼间 · 4、5、7、8号公寓', 'group': '宿舍与食堂', 'links': ['E04', 'E05', 'E07', 'E08', 'E14']},
    'P101': {'title': '东南角 · 12、13号公寓', 'group': '宿舍与食堂', 'links': ['E12', 'E13', 'E17']},
    'P102': {'title': '学生综合服务大厅', 'group': '院落与公共建筑', 'links': ['B04']},
    'P103': {'title': '学术交流中心 · 北二环沿线', 'group': '院落与公共建筑', 'links': ['D08', 'D09', 'D06', 'D07']},
    'P104': {'title': '学生第三栋宿舍与南侧公寓群', 'group': '宿舍与食堂', 'links': ['D06', 'D07', 'D09', 'D08']},
    'P105': {'title': '胜利西街 · 西门', 'group': '校门与街道', 'links': ['W06', 'W07']},
    'P106': {'title': '西操场 · 看十八栋', 'group': '园林与运动', 'links': ['W01', 'W10', 'W09', 'W06']},
    'P107': {'title': '运动场 · 弯道', 'group': '园林与运动', 'links': ['W09', 'W01']},
    'P108': {'title': '科技实验楼 · 西侧楼名', 'group': '教学与科研', 'links': ['W05']},
    'P109': {'title': '东门 · 从街道望向校内', 'group': '校门与街道', 'links': ['N05', 'N06']},
    'P110': {'title': '铁道实训场 · 线路与车棚', 'group': '铁道与实训', 'links': ['G04', 'G02', 'G03', 'G05', 'G01']},
    'P111': {'title': '学校中轴线 · 一教、沁园与图书馆', 'group': '全景与总图', 'links': ['A01', 'A02', 'C01']},
    'P112': {'title': '校园南侧 · 北二环全景', 'group': '全景与总图', 'links': ['L04', 'L03']},
    'P113': {'title': '基教 · 主塔与两翼', 'group': '地标精修', 'links': ['B02']},
    'P114': {'title': '基教 · 北门弧形门廊', 'group': '地标精修', 'links': ['B02']},
    'P115': {'title': '基教 · 南门台阶', 'group': '地标精修', 'links': ['B02']},
    'P116': {'title': '基教 · 西南转角与采光顶', 'group': '地标精修', 'links': ['B02']},
    'P117': {'title': '学一食堂 · 正门', 'group': '地标精修', 'links': ['E15']},
    'P118': {'title': '学一食堂 · 圆弧玻璃与连廊', 'group': '地标精修', 'links': ['E15']},
    'P119': {'title': '学二食堂 · 西门', 'group': '地标精修', 'links': ['E16']},
    'P120': {'title': '学二食堂 · 四柱长檐', 'group': '地标精修', 'links': ['E16']},
    'P121': {'title': '秦沈道 · 学一与学二', 'group': '地标精修', 'links': ['E15', 'E16']},
    'P122': {'title': '综合餐厅 · 球场边的门厅', 'group': '地标精修', 'links': ['E17']},
    'P123': {'title': '图书馆 · 南门石阶', 'group': '地标精修', 'links': ['C01']},
    'P124': {'title': '一教 · 中央门廊', 'group': '地标精修', 'links': ['A02']},
    'P125': {'title': '春晖楼 · 南门柱间', 'group': '地标精修', 'links': ['D01']},
    'P126': {'title': '开元楼 · 门楼与红星', 'group': '地标精修', 'links': ['D02']},
    'P127': {'title': '基教 · 竖窗与层间百叶', 'group': '地标精修', 'links': ['B02']},
    'P128': {'title': '基教 · 连廊与拱顶', 'group': '地标精修', 'links': ['B02']},
}

TAKES = {
    'T01': {'title': '西侧铁路', 'frame': 1, 'links': ['L08']},
    'T02': {'title': '西门', 'frame': 145, 'links': ['W06']},
    'T03': {'title': '西操场与十八栋', 'frame': 217, 'links': ['W09']},
    'T04': {'title': '北二环东路', 'frame': 337, 'links': ['L03']},
    'T05': {'title': '南门', 'frame': 457, 'links': ['A01']},
    'T06': {'title': '第一教学楼', 'frame': 529, 'links': ['A02']},
    'T07': {'title': '沁园与世纪钟', 'frame': 601, 'links': ['H01']},
    'T08': {'title': '图书馆', 'frame': 697, 'links': ['C01']},
    'T09': {'title': '青藏道', 'frame': 793, 'links': ['H03']},
    'T10': {'title': '实验楼群', 'frame': 889, 'links': ['C04']},
    'T11': {'title': '基础教学大楼', 'frame': 985, 'links': ['B02']},
    'T12': {'title': '五教北院', 'frame': 1105, 'links': ['H08']},
    'T13': {'title': '八零广场', 'frame': 1177, 'links': ['H06']},
    'T14': {'title': '学生生活区', 'frame': 1261, 'links': ['E09']},
    'T15': {'title': '东门路', 'frame': 1369, 'links': ['N03']},
    'T16': {'title': '篮球场', 'frame': 1441, 'links': ['J04']},
    'T17': {'title': '泽园', 'frame': 1513, 'links': ['H05']},
    'T18': {'title': '春晖楼下', 'frame': 1609, 'links': ['D01']},
    'T19': {'title': '开元楼与春晖楼', 'frame': 1681, 'links': ['D02']},
    'T20': {'title': '东风四型机车', 'frame': 1777, 'links': ['G01']},
    'T21': {'title': '桥梁实训场', 'frame': 1873, 'links': ['G03']},
    'T22': {'title': '校本部全景', 'frame': 1945, 'links': []},
}

CHAPTERS=list(TAKES)
ALL={**PLACES,**PHOTOS,**TAKES}
GROUPS=list(dict.fromkeys(v['group'] for v in PLACES.values()))
PAGESIZE=8
SCENES=('石家庄铁道大学','扩展','漫游','放映','旧馆对照')
OLD={'OLD98':'P98','OLD32':'P32'}
def scene_at(index):
    return next((scene for scene in bpy.data.scenes if scene.name.startswith(SCENES[index]+'  |')),None)
def supported():
    return all(scene_at(i) for i in range(5)) and '00 先读我 · 校本部' in bpy.data.texts
def clean(value):
    return ''.join(ch for ch in unicodedata.normalize('NFKC',value).lower() if ch.isalnum())
def matches(kind,filter_id,query):
    import re
    q=clean(query)
    numbers='0-9零〇一二三四五六七八九十两'
    numbered=re.fullmatch('['+numbers+']+号?(?:公寓|宿舍|栋|舍|楼|院)',q)
    exact=re.compile('(?:^|[^'+numbers+'])'+re.escape(q)) if numbered else None
    source=(PLACES,PHOTOS,TAKES)[int(kind)]
    is_id=q[:1].isascii() and q[1:].isdecimal() if len(q)>1 else False
    if is_id:
        label=q[0].upper()+str(int(q[1:])).zfill(2)
        if label in ALL:return [label]
    if q.isdecimal() and kind in {'1','2'}:
        key=('P' if kind=='1' else 'T')+str(int(q)).zfill(2)
        if key in ALL:return [key]
    ans=[]
    for code,entry in source.items():
        if not q and kind=='0' and filter_id!='all' and entry['group']!=GROUPS[int(filter_id)]:continue
        title=clean(entry['title'])
        target=title+clean(entry.get('aliases','')+entry.get('group',''))
        for ref in entry.get('links',[]):
            if ref in PLACES:target+=clean(PLACES[ref]['title']+PLACES[ref]['aliases'])
        if exact and not exact.search(target):continue
        if not q:rank=0
        elif title==q:rank=-1
        elif q in [clean(a)for a in entry.get('aliases','').split()]:rank=0
        elif title.startswith(q):rank=1
        elif q in target:rank=2
        elif q in clean(code):rank=3
        else:continue
        ans.append((rank,code))
    return [item[1]for item in sorted(ans,key=lambda p:p[0])]
def page_zero(self,_context):self.page=0
class STDU_PG_index(bpy.types.PropertyGroup):
    kind:bpy.props.EnumProperty(name="浏览",items=[("0","地点","按楼名、别名或编号查找位置"),("1","机位","128 张图对应的静态相机"),("2","影片","22 个放映片段")],default="0",update=page_zero,options={'SKIP_SAVE'})
    group:bpy.props.EnumProperty(name="分区",items=[("all","全部地点","")]+[(str(i),label,"")for i,label in enumerate(GROUPS)],default="all",update=page_zero,options={'SKIP_SAVE'})
    query:bpy.props.StringProperty(name="搜索",description="试试基教、十八栋、9号楼、P43、T05。回车确定",default="",update=page_zero,options={'SKIP_SAVE'},maxlen=48)
    page:bpy.props.IntProperty(default=0,min=0,options={'SKIP_SAVE'})
    selected:bpy.props.StringProperty(default="",options={'SKIP_SAVE'})
class STDU_OT_page(bpy.types.Operator):
    bl_idname="stdu.page"
    bl_label="翻页"
    bl_description="在匹配结果中翻页"
    delta:bpy.props.IntProperty()
    def execute(self,context):
        state=context.window_manager.stdu_campus5
        state.page=max(0,state.page+self.delta)
        return {'FINISHED'}
def scene_for(key):
    if key in OLD:return 4
    if key in PLACES:return 1 if PLACES[key]['ext']else 0
    if key in TAKES:return 3
    if key in ('P01','P02','P17'):return 0
    if key in ('P70','P74','P75','P76'):return 1
    return 2
def get_camera(scene,key):
    name='T00' if key in TAKES else OLD.get(key,key)
    return next((o for o in scene.objects if o.type=='CAMERA' and o.name.startswith(name+' ')),None)
def controller(scene,key):
    return next((o for o in scene.objects if o.type=='EMPTY'and o.name.startswith(key+' ') and '整组移动'in o.name),None)
def navigate(ctx,key,select=False):
    if key not in ALL and key not in OLD:raise ValueError("查不到此编号。")
    if not supported():raise ValueError("请先打开校本部主工程。")
    if ctx.mode!='OBJECT':raise ValueError("请先切到物体模式。")
    if not ctx.area or ctx.area.type!='VIEW_3D':raise ValueError("请从 3D 视图的铁大侧栏操作。")
    space=ctx.space_data
    if space.local_view or space.region_quadviews:raise ValueError("请先退出局部视图或四视图。")
    if space.lock_object or space.lock_cursor:raise ValueError("请先解除视图锁定。")
    if ctx.screen.is_animation_playing:raise ValueError("请先暂停时间轴。")
    scene=scene_at(scene_for(key))
    cam=get_camera(scene,key) if key not in PLACES else None
    if key not in PLACES and not cam:raise ValueError("相机不存在或名称已改。")
    ctrl=controller(scene,key) if select else None
    if select and not ctrl:raise ValueError("该地点沿用原集合，请在大纲视图按名称查找。")
    if ctx.window.scene!=scene:ctx.window.scene=scene
    space=ctx.space_data
    region=space.region_3d
    space.lock_camera=False
    if key in PLACES:
        p=PLACES[key]
        east,south=p['at']
        height=min(p['height'],112.)
        r=max(44.,p['size'])
        view=p['view']
        azi,elev=view[:2] if view else (.32,.51)
        direction=Vector((math.cos(azi)*math.cos(elev),math.sin(azi)*math.cos(elev),math.sin(elev)))
        region.view_perspective='PERSP'
        width=max(1.,ctx.area.width-sum(a.width for a in ctx.area.regions if a.type in ('UI','TOOLS')))
        aspect=max(1.,width/max(1.,ctx.area.height))
        framing=math.radians(view[4] if len(view)>4 else 34.)
        space.lens=min(81.,max(27.,36./(aspect*math.tan(framing*.5))))
        dist=max(42.,r*1.80,height*2.72,r/(aspect*.51))
        if len(view)>2:dist=view[2]*(1 if view[2]<=46 else max(1.,min(2.24,1.16/aspect)))
        space.clip_end=max(5000.,dist*2.9)
        space.clip_start=min(space.clip_start,.20 if r<300 else .64)
        region.view_location=(view[6] if len(view)>6 else south,view[5] if len(view)>5 else east,view[3] if len(view)>3 else max(1.6,.45*height))
        region.view_rotation=(-direction).to_track_quat('-Z','Y')
        region.view_distance=dist
        region.view_camera_offset=(0.,0.)
        if select:
            ctx.view_layer.update()
            if ctrl.name not in ctx.view_layer.objects or not ctrl.visible_get()or ctrl.hide_select:raise ValueError("该楼组当前被隐藏或锁定。")
            for obj in list(ctx.selected_objects):obj.select_set(False)
            ctrl.select_set(True)
            ctx.view_layer.objects.active=ctrl
    else:
        if key in TAKES:scene.frame_set(TAKES[key]['frame'])
        scene.camera=cam
        space.camera=cam
        region.view_camera_zoom=0
        region.view_camera_offset=(0.,0.)
        region.view_perspective='CAMERA'
    ctx.window_manager.stdu_campus5.selected=key
    ctx.area.tag_redraw()
class STDU_OT_go(bpy.types.Operator):
    bl_idname="stdu.go"
    bl_label="转到校园位置"
    bl_description="地点会跳到斜俯视。P 号切换到静态相机，T 号跳到放映片段"
    key:bpy.props.StringProperty()
    select_control:bpy.props.BoolProperty(default=False,options={'HIDDEN'})
    @classmethod
    def description(cls,context,props):
        code=props.key
        if code in OLD:return OLD[code]+' 旧场馆。与融创方案使用相同的相机，方便切换对照。'
        if props.select_control:return "只选中该组的父级空物体，不会移动它"
        label=ALL.get(code,{}).get("title","")
        return code+"  "+label+"  /  "+("定位到此处" if code in PLACES else "切换片段并定位到首帧" if code in TAKES else "切换到该相机和对应场景")
    def execute(self,context):
        try:navigate(context,self.key,self.select_control)
        except (ValueError,RuntimeError) as err:
            self.report({'WARNING'},str(err))
            return {'CANCELLED'}
        return {'FINISHED'}
def button(layout,key,title=None,icon='NONE',mark=False,select=False):
    op=layout.operator("stdu.go",text=title or key+"  "+ALL[key]["title"],icon=icon,depress=mark)
    op.key=key;op.select_control=select
def series(layout,keys):
    for i in range(0,len(keys),3):
        row=layout.row(align=True)
        for key in keys[i:i+3]:button(row,key,key)
class STDU_PT_view(bpy.types.Panel):
    bl_idname='STDU_PT_view'
    bl_label='校园取景台'
    bl_space_type='VIEW_3D'
    bl_region_type='UI'
    bl_category='铁大'
    @classmethod
    def poll(cls,context):return supported()
    def draw(self,context):
        layout=self.layout
        state=context.window_manager.stdu_campus5
        row=layout.row(align=True)
        for k,label in [('P01','本部'),('P70','含东门'),('P76','总图')]:button(row,k,label)
        for old,current,mode in [('OLD98','P98','俯视'),('OLD32','P32','街景')]:
            row=layout.row(align=True)
            button(row,current,'融创 · '+mode,mark=state.selected==current)
            button(row,old,'旧馆 · '+mode,mark=state.selected==old)
        layout.separator(factor=.6)
        layout.row().prop(state,'kind',expand=True)
        layout.prop(state,'query',text='',icon='VIEWZOOM')
        if state.kind=='0' and not state.query:layout.prop(state,'group',text='')
        ls=matches(state.kind,state.group,state.query)
        page=min(state.page,max(0,(len(ls)-1)//PAGESIZE))
        column=layout.column(align=True)
        for k in ls[page*PAGESIZE:(page+1)*PAGESIZE]:
            icon='CAMERA_DATA'if k in PHOTOS else 'PLAY'if k in TAKES else 'EMPTY_AXIS'
            button(column,k,icon=icon,mark=k==state.selected)
        if not ls:layout.label(text='换个楼名或编号试试',icon='INFO')
        if ls:
            last=(len(ls)-1)//PAGESIZE
            row=layout.row(align=True)
            sub=row.row(align=True);sub.enabled=page>0
            sub.operator('stdu.page',text='',icon='TRIA_LEFT').delta=-1
            row.label(text=f"{page+1} / {last+1}  ·  {len(ls)} 项")
            sub=row.row(align=True);sub.enabled=page<last
            sub.operator('stdu.page',text='',icon='TRIA_RIGHT').delta=1
        key=state.selected
        if key in OLD:
            box=layout.box()
            box.label(text="旧馆对照  ·  "+OLD[key])
            button(box,OLD[key],'同一机位看融创方案',icon='CAMERA_DATA')
            return
        if not key in ALL:return
        d=ALL[key]
        box=layout.box()
        box.label(text=key+'  '+d['title'])
        if key in PLACES:
            if not key.startswith('W'):button(box,key,'选中楼组控制物',icon='RESTRICT_SELECT_OFF',select=True)
            series(box,d['shots'])
            for k in TAKES:
                if key in TAKES[k]['links']:button(box,k,icon='PLAY')
        else:
            seq=list(PHOTOS) if key in PHOTOS else CHAPTERS
            index=seq.index(key)
            row=box.row(align=True)
            button(row,seq[index-1],'上一镜',icon='PREV_KEYFRAME')
            button(row,seq[(index+1)%len(seq)],'下一镜',icon='NEXT_KEYFRAME')
            if key in TAKES:box.label(text=f"首帧  {d['frame']}   /   空格播放")
            for k in d['links'][:5]:button(box,k,icon='EMPTY_AXIS')
CLASSES=(STDU_PG_index,STDU_OT_page,STDU_OT_go,STDU_PT_view)
def unregister():
    if hasattr(bpy.types.WindowManager,'stdu_campus5'):del bpy.types.WindowManager.stdu_campus5
    for cls in reversed(CLASSES):
        old=getattr(bpy.types,cls.__name__,None)
        if old and getattr(old,'is_registered',False):bpy.utils.unregister_class(old)
def register():
    unregister()
    for cls in CLASSES:bpy.utils.register_class(cls)
    bpy.types.WindowManager.stdu_campus5=bpy.props.PointerProperty(type=STDU_PG_index,options={'SKIP_SAVE'})
if __name__=='__main__':
    register()
    print("校园取景台已就绪。回到 3D 视图按 N，选择「铁大」。")
