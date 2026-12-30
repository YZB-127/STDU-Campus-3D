import scenes from './实景机位.json'
import {ico,mk} from './ui'
// Scene IDs refer to the public campus panorama. No remote assets are requested by this page.
const selected={
 A01:[9,2],A02:[10,5],A03:[12,2],A05:[32,6],
 B01:[5],B02:[36,6],B03:[28,4],B04:[41,40],B05:[1],B06:[4],
 C01:[15,5],C02:[4,5],C03:[22,4],C04:[23,4],C05:[24,3],
 D01:[54,8],D02:[55,8],D03:[33,30],D04:[34,6],D05:[35,6],D06:[31],D07:[63],D08:[57],D09:[56],D10:[59,58],
 E04:[62,7],E05:[6,62],E06:[49,64],E07:[60,7],E08:[6,60],E09:[61,42],E10:[44,43],E11:[42,43],E12:[64,49],E13:[64,53],E14:[53,64],E15:[45],E16:[46],E17:[53],
 F01:[26,3],F02:[20,19],F03:[21,3],F04:[18],F05:[14],
 G05:[2],H01:[16,17],H02:[23],H03:[13,16],H04:[30,33],H05:[50,7],H06:[37],H07:[47],H08:[5],H09:[39,38],H10:[2,9],
 J02:[6],J03:[52],J04:[52,53],J05:[48]
}
const base='https://www.redian720.com/pano/demo/sjztddx/?startscene='
const official='https://www.stdu.edu.cn/images/xzy/'
const book={
 tour:['校园实拍全景入口','https://www.redian720.com/pano/demo/sjztddx/?from=singlemessage'],
 drone:['校方航拍图',official+'banner/2.png'],
 autumn:['沁园秋景',official+'qiu.jpg'],
 ref:['校园建模参考','https://www.douyin.com/video/7720690902854847786'],
 construction:['融创和活动中心效果图','https://xcbnew.stdu.edu.cn/news/2026-01-15-01'],
 report:['校方春季检查报道','https://xcbnew.stdu.edu.cn/news/2026-03-01-02'],
 a04:['三教原址建设项目公告','https://1301.bidcenter.com.cn/bidinfo-1-a0f73512c37219a96d0033d5a3f52f9254f2d70d28d966db.html'],
 w01:['公寓楼与食堂项目介绍','https://www.sina.cn/news/detail/4816886174587780.html'],
 balcony:['公寓阳台封闭采购信息','https://hb.zhaobiao.lanyancloud.com/notice/ec9858d188fb47ba'],
 workshop:['铁道实训基地介绍','https://www.zditie.com/a/ditiexuexiao/20151106/293.html'],
 train:['CR400AF 型动车组资料','https://hsr.huijiwiki.com/wiki/CR400AF%E5%9E%8B%E5%8A%A8%E8%BD%A6%E7%BB%84'],
 map:['高德校园地图','https://ditu.amap.com/place/B0137068YO']
}
const more={W01:'w01',W10:'w01',W05:'ref',W06:'ref',W09:'ref',W07:'map',W08:'map',L03:'map',L04:'map',L08:'train',
 H01:'autumn',H04:'drone',H08:'drone',B01:'drone',A04:'report a04',A03:'drone',A02:'drone',
 E04:'balcony',E05:'balcony',E07:'balcony',E08:'balcony',F04:'construction',F05:'construction',
 G01:'workshop',G02:'workshop',G03:'workshop',G04:'workshop'}
export function references(body,p){
 const group=mk('nav','evidence')
 group.setAttribute('aria-label',p.title+'的相关资料')
 const link=(label,ref,title='')=>{
  const a=mk('a','')
  a.textContent=label
  a.insertAdjacentHTML('beforeend',ico('external'))
  a.href=ref;a.target='_blank';a.rel='noopener noreferrer'
  a.title=title||label+(ref.startsWith('https:')?' · 联网查看':' · 本地文件')
  group.appendChild(a)
 }
 const code=p.code
 if(code==='F04'||code==='F05')link('新旧场馆对照 · 本地','./新旧场馆对照.html#'+(code==='F04'?'P98':'P32'))
 for(const item of (more[code]||'').split(' ').filter(Boolean))link(...book[item])
 for(const number of selected[code]||[]){
  const id=String(number).padStart(2,'0'),[name,title]=scenes[id]
  link('全景 '+id+' · '+title,base+name,'在公开全景中查看「'+title+'」及周边。拍摄年代可能较早。')
 }
 if(p.source.includes('骑行')){
  const t=p.source.match(/骑行\s*(\d{2})′(\d{2})″/)
  link('本部骑行视频'+(t?' · '+t[1]+':'+t[2]:''),'https://www.douyin.com/video/7544285124527967540','打开完整骑行视频'+(t?'，可手动定位到 '+t[1]+':'+t[2]:''))
 }
 if(!group.childElementCount)link(...book.tour)
 body.appendChild(group)
 const note=mk('div','netnote')
 note.textContent=selected[code]?'校方实景需联网。点「进入全景」后关闭学校简介，画面可能较早。':'外部资料需联网。'
 body.appendChild(note)
}
