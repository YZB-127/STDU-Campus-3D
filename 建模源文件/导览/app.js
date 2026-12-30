import {createPlan} from './plan'
import {references} from './references'
import stationList from './环景机位.json'
import {openImage,setupAlbum} from './album'
import {$,ico,set,display,mk,thumb,hires,small,toggle,filterBar,matches,normalized,places,P,chapters,hot,A,setupIcons} from './ui'
if(HAS_TOUR){
 const tour=mk('a','tour','<span>360° </span>环看')
 tour.setAttribute('aria-label','360° 模型环看')
 tour.href='./360_校本部环景.html';tour.id='panoLink'
 document.querySelector('#pages [data-go="album"]').before(tour)
 const item=mk('a','','<b>360° 校本部环景</b><span>'+stationList.stops.length+' 个站点</span><i data-i="external"></i>')
 item.href=tour.href;item.target='_blank';item.rel='noopener'
 $('filelinks').querySelector('a[href*="新旧场馆"]').before(item)
}
setupIcons()
const showAlbum=setupAlbum()
let page='home',focus=null,ext=false,solo=false,filter='全部',view=null,loading=null,folderState='base',dirty=false,failed=false
let was='',lastId='',nowPin='',didInit=false
const setHash=s=>{const next='#'+s;if(location.hash===next)navigate();else location.hash=next}
const address=(name,pagecode)=>'#'+name+'/'+(pagecode|| (ext?'ext':''))
const updateNav=()=>{
 for(const link of document.querySelectorAll('#pages a')){
  const route=link.dataset.go
  if(route===page)link.setAttribute('aria-current','page')
  else link.removeAttribute('aria-current')
  if(route==='map'||route==='model')link.href=address(route,focus?.code)
  if(HAS_TOUR&&link.id==='panoLink'){
   const stop=stationList.stops.find(q=>q.code===focus?.code)
   link.href='./360_校本部环景.html'+(stop&&(page==='model'||page==='map')?'#'+stop.id:'')
  }
 }
}
const goPlace=k=>{
 const p=P[k]
 if(!p)return
 if(p.ext)ext=true
 setHash(page+'/'+k)
}
const map=createPlan($('plan'),{places,photos:A,pick:goPlace,hires})
function showSide(value){
 $('side').classList.toggle('show',value)
 $('side').inert=small()&&!value
}
function flags(reset=false){
 growthFlag()
 for(const b of $('zone').children)toggle(b,ext===(b.dataset.val==='ext'))
 display('l3',page==='model');display('l2',page==='map')
 $('switch').href=address(page==='model'?'map':'model',focus?.code)
 $('switch').innerHTML=page==='model'?ico('map')+'切换平面地图':ico('cube')+'切换三维校园'
 $('rotate').hidden=page!=='model'
 display('mapscale',page==='map')
 $('north').style.transform=''
 $('north').title=page==='map'?'北向总平图，点击重置视图':'切换至上北下南俯视'
 display('mobsel',!!focus)
 if(focus)$('mobsel').innerHTML='<span>'+ico('place')+'　'+focus.title+'</span><span>详情 '+ico('next')+'</span>'
 display('hint',!focus||!small())
 set('hint',small()?page==='model'?'拖动旋转 · 双指平移和缩放 · 点选楼体':'拖动平移 · 双指缩放 · 点选标记':
 page==='model'?'左键旋转　右键平移　滚轮缩放　点击楼体定位':'拖动平移　滚轮缩放　点选标记查看详情')
 updateNav()
}
function filterPlaces(){
 const q=$('query').value
 const visible=places.filter(p=>(filter==='全部'||(filter==='常用'?hot.includes(p.code):p.group===filter))&&matches(q,[p.code,p.title,p.aliases].join(' ')))
 const list=$('place-list');list.replaceChildren()
 const common=hot.map(k=>P[k])
 const rows=!q.trim()&&filter==='全部'?[[null,common],...Array.from(new Set(visible.map(p=>p.group))).map(g=>[g,visible.filter(p=>p.group===g)])]:[[q.trim()?'搜索结果':filter,visible]]
 if(rows.length===1&&q.trim()){
  const key=normalized(q)
  const score=p=>normalized(p.title)===key||normalized(p.code)===key?6:p.aliases.split(/\s+/).some(w=>normalized(w)===key)?5:normalized(p.title).startsWith(key)?4:normalized(p.title).includes(key)?2:1
  rows[0][1].sort((a,b)=>score(b)-score(a))
 }
 for(const [name,section] of rows){
  if(!section.length)continue
  list.appendChild(mk('h3','',name||'常用地标'))
  for(const p of section){
   const b=mk('button','row','<em>'+p.code+'</em><span>'+p.title+'</span>'+ico('next'))
   b.onclick=()=>goPlace(p.code);b.dataset.place=p.code;list.appendChild(b)
  }
 }
 set('total',visible.length+' 处')
 if(!visible.length){
  const clear=mk('div','empty','没有找到匹配的地点。<button>清空搜索和分类</button>')
  clear.querySelector('button').onclick=()=>{$('query').value='';$('groups').firstElementChild.click();$('query').focus()}
  list.appendChild(clear)
 }
 list.scrollTop=0
}
function makeDetail(){
 display('detail',!!focus);display('place-index',!focus)
 if(!focus)return
 const p=focus,root=$('detail')
 const id=p.shots[0]
 root.replaceChildren()
 const header=mk('div','returnline','<button id="return">'+ico('back')+'地点索引</button><em>'+p.code+'</em><button class="mobileOnly" id="hidecard" aria-label="收起地点详情">'+ico('x')+'</button>')
 const body=mk('div','detailbody','<span class="eyebrow">'+p.group+'</span><h2>'+p.title+'</h2><button class="mainimg" aria-label="打开'+p.title+'原图"><img src="'+thumb(id)+'" alt="'+A[id].name+'"><em>'+id+' '+ico('expand')+'</em></button>')
 body.querySelector('button').onclick=()=>openImage(id,p.shots)
 const text=mk('p');text.textContent=p.note||'按校园影像与总图位置复原。';body.appendChild(text)
 const btns=mk('div','detailbtns')
 const other=mk('a','',page==='map'?ico('cube')+'三维定位':ico('map')+'平面定位')
 other.href=address(page==='map'?'model':'map',p.code);btns.appendChild(other)
 const isolate=mk('button')
 if(page==='model'){
  const action=()=>{toggle(isolate,solo);isolate.innerHTML=ico('solo')+(solo?'显示周边':'单独查看')}
  action()
  isolate.onclick=()=>{
   solo=!solo
   view?.config({alone:solo})
   view?.select(p,true)
   history.replaceState(null,'','#model/'+p.code+(solo?'/solo':''))
   action()
   if(small())showSide(false)
  }
 }else{
  isolate.innerHTML=ico('zoom')+'再次定位'
  isolate.onclick=()=>{map.select(p,ext);showSide(false)}
 }
 btns.appendChild(isolate);body.appendChild(btns)
 const comparison={B02:113,E15:117,E16:119,E17:122,A02:124,C01:123,D01:27,D02:126,A01:18,H01:55}[p.code]
 if(comparison){
  const jump=mk('a','stationLink','精修前后对照 · P'+comparison+ico('arrow'))
  jump.href='./地标精修对照.html#P'+comparison;body.appendChild(jump)
  const asset=DETAILS[p.code]
  if(asset){
   const save=mk('a','stationLink assetSave','单体 GLB · '+(asset.bytes/1048576).toFixed(1)+' MB'+ico('down'))
   save.href='./工具/地标模型/'+asset.name;save.download=asset.name
   save.setAttribute('aria-label','下载'+p.title+'单体 GLB')
   body.appendChild(save)
  }
 }
 if(HAS_TOUR){
  const stations=stationList.stops.filter(s=>s.code===p.code)
  for(const s of stations){
   const jump=mk('a','stationLink')
   jump.href='./360_校本部环景.html#'+s.id
   jump.append(document.createTextNode('360° 环看 · '+s.title))
   jump.insertAdjacentHTML('beforeend',ico('arrow'))
   body.appendChild(jump)
  }
 }
 if(p.shots.length>1){
  body.appendChild(mk('h3','','相关机位'))
  const list=mk('div','also')
  for(const k of p.shots.slice(1)){
   const b=mk('button','','<img src="'+thumb(k)+'" alt="'+A[k].name+'"><span>'+k+'</span>')
   b.title=A[k].name;b.onclick=()=>openImage(k,p.shots);list.appendChild(b)
  }
  body.appendChild(list)
 }
 const note=mk('p','by','<b>复原参考</b>');note.append(document.createTextNode(p.source));body.appendChild(note)
 references(body,p)
 root.append(header,body)
 $('return').onclick=()=>{setHash(page+(ext?'/ext':''));if(small())keepIndex=true}
 $('hidecard').onclick=()=>showSide(false);root.scrollTop=0
}
let keepIndex=false
function warn(error){
 failed=true
 console.warn(error)
 display('preparing',false);display('fail',true)
 $('fail').querySelector('p').textContent=(error.message||'无法初始化图形环境')+'。可先使用离线地图和原图，或用 Blender 打开完整工程。'
 $('fail').querySelector('a').href=address('map',focus?.code)
}
function loadWorld(){
 if(loading)return loading
 display('preparing',true)
 const actions={
  assets:DETAILS,places:P,shots:A,pick:goPlace,message:m=>{$('preparing').querySelector('span').textContent=m},
  compass:deg=>{if(page==='model')$('north').style.transform='rotate('+deg+'deg)'},
  pin:(p,x,y)=>{
   display('tracker',!!p)
   if(!p)return
   if(nowPin!==p.code){$('tracker').querySelector('span').textContent=p.title;nowPin=p.code}
   $('tracker').style.left=x+'px';$('tracker').style.top=y+'px'
  },
  lost:()=>warn(new Error('图形上下文已被浏览器释放，请刷新页面重试'))
 }
 loading=new Promise((ok,no)=>{
  const script=document.createElement('script');script.src='./导览资源/场景.js'
  script.onload=ok;script.onerror=()=>no(new Error('找不到场景脚本'));document.head.appendChild(script)
 }).then(()=>window.STDU_VIEW.launch($('world'),actions)).then(world=>{
  view=world;display('preparing',false)
  if(!view.fast){$('light').checked=false;$('light').disabled=true;$('light').parentNode.title='当前浏览器使用兼容模式'}
  $('world').dataset.groups=String(world.count)
  view.wake(page==='model')
  return world
 }).catch(warn)
 return loading
}
function configure(){
 if(demo)stopGrowth(false)
 view?.config({ext,trees:$('trees').checked,alone:solo,lit:$('light').checked})
}
let demo=null,playback=0,head=0,startTime=0
function growthFlag(){
 display('construct',!!view && page==='model' && !focus && !demo)
}
function drawGrowth(t){
 if(!demo)return
 head=Math.max(0,Math.min(t,30))
 const text=demo.update(head)
 if($('phase').textContent!==text)set('phase',text)
 const clock=head.toFixed(1).padStart(4,'0')
 set('elapsed',clock+' / 30.0 s')
 $('scrub').value=String(Math.round(head*10))
 $('scrub').setAttribute('aria-valuetext',text+'，第 '+clock+' 秒')
}
function pauseGrowth(){
 cancelAnimationFrame(playback);playback=0
 $('togglebuild').innerHTML=ico(head>=30?'turn':'play')
 const text=head>=30?'重新播放':'播放'
 $('togglebuild').setAttribute('aria-label',text);$('togglebuild').title=text
}
function playGrowth(){
 if(!demo)return
 if(playback){pauseGrowth();return}
 if(head>=30){head=0;demo.reset()}
 startTime=performance.now()-head*1000
 $('togglebuild').innerHTML=ico('pause')
 $('togglebuild').setAttribute('aria-label','暂停');$('togglebuild').title='暂停'
 function step(now){
  if(!demo)return
  drawGrowth((now-startTime)*.001)
  if(head>=30){pauseGrowth();return}
  playback=requestAnimationFrame(step)
 }
 playback=requestAnimationFrame(step)
}
function stopGrowth(restore=true){
 if(!demo)return
 pauseGrowth();demo.end(restore);demo=null
 $('stage').classList.remove('assembling')
 display('progression',false);growthFlag()
 if(restore&&!$('construct').hidden)$('construct').focus({preventScroll:true})
}
function startGrowth(){
 if(!view||page!=='model'||demo||focus)return
 layerBox(false);showSide(false)
 demo=view.sequence();growthFlag()
 display('progression',true)
 $('stage').classList.add('assembling')
 drawGrowth(0);pauseGrowth()
 $('togglebuild').focus({preventScroll:true})
 if(!matchMedia('(prefers-reduced-motion:reduce)').matches)playGrowth()
}
let revisions=0
async function stage(info,instant,mode){
 const v=++revisions
 const code=info?.toUpperCase()
 focus=P[code]||null
 if(focus?.ext||info==='ext')ext=true
 if(info==='core')ext=false
 solo=!!(page==='model'&&focus&&mode==='solo')
 display('world',page==='model');display('plan',page==='map')
 if(page!=='model')view?.wake(false)
 flags();makeDetail()
 showSide(keepIndex);keepIndex=false
 if(page==='map')map.select(focus,ext,instant)
 else{
  const needsInit=!view
  if(!view)await loadWorld()
  if(v!==revisions||!view||page!=='model')return
  view.wake(true);configure();view.select(focus,instant||needsInit);growthFlag()
 }
}
function layerBox(state){
 display('layeropts',state);$('layers').setAttribute('aria-expanded',String(state))
}
function reset(){
 if(demo)stopGrowth(false)
 if(focus||location.hash.split('/')[1]==='ext'&&!ext){setHash(page+'/'+(ext?'ext':'core'));return}
 if(page==='model'){view?.select(null);display('tracker',false)}else map.select(null,ext)
}
function toolZoom(f){demo?.hold();if(page==='model')view?.zoom(f);else if(page==='map')map.zoom(f)}
function setupStudio(){
 $('construct').onclick=startGrowth
 $('endbuild').onclick=()=>stopGrowth(true)
 $('togglebuild').onclick=playGrowth
 $('scrub').oninput=ev=>{drawGrowth(Number(ev.target.value)*.1);pauseGrowth()}
 $('scrub').onkeydown=ev=>{if(ev.key==='Escape')stopGrowth(true)}
 $('scrub').onpointerdown=pauseGrowth
 $('tools').addEventListener('click',()=>demo?.hold(),true)
 $('world').addEventListener('pointerdown',()=>demo?.hold(),true)
 $('world').addEventListener('wheel',()=>demo?.hold(),{passive:true})
 document.addEventListener('visibilitychange',()=>{if(document.hidden&&demo)pauseGrowth()})
 filterBar('groups',['全部',...new Set(places.map(p=>p.group))],filter,label=>{filter=label;filterPlaces()})
 $('query').oninput=filterPlaces
 $('query').onkeydown=ev=>{if(ev.key==='Enter'&&!ev.isComposing)$('place-list').querySelector('.row')?.click()}
 filterPlaces()
 for(const b of $('zone').children)b.onclick=()=>{
  const change=b.dataset.val==='ext'
  if(change===ext)return
  ext=change;setHash(page+'/'+(ext?'ext':'core'))
 }
 $('layers').onclick=()=>layerBox($('layeropts').hidden)
 document.addEventListener('click',ev=>{
  if(!ev.target.closest('.toolbar'))layerBox(false)
 })
 $('pins').onchange=()=>map.markers($('pins').checked)
 $('trees').onchange=$('light').onchange=configure
 $('reveal').onclick=()=>{
  if(focus){keepIndex=true;setHash(page+'/'+(ext?'ext':'core'))}
  else showSide(true)
 }
 $('fold').onclick=()=>showSide(false)
 $('mobsel').onclick=()=>showSide(true)
 $('stage').addEventListener('pointerdown',ev=>{if(!ev.target.closest('#mobsel,#reveal,#side')&&small())showSide(false)})
 $('north').onclick=()=>{demo?.hold();if(page==='model')view?.north();else reset()}
 $('in').onclick=()=>toolZoom(1.35)
 $('out').onclick=()=>toolZoom(1/1.35)
 $('rotate').onclick=()=>view?.turn(45)
 $('reset').onclick=reset
 $('full').hidden=!document.fullscreenEnabled
 $('full').onclick=async()=>{if(document.fullscreenElement)await document.exitFullscreen();else await $('studio').requestFullscreen()}
 document.addEventListener('fullscreenchange',()=>{$('full').innerHTML=ico(document.fullscreenElement?'shrink':'expand')})
 window.addEventListener('resize',()=>{if(page==='map'||page==='model'){flags();$('side').inert=small()&&!$('side').classList.contains('show')}})
 window.addEventListener('keydown',ev=>{
  if(!['map','model'].includes(page)||document.querySelector('dialog[open]')||ev.target.closest('input,textarea')||ev.ctrlKey||ev.altKey||ev.metaKey)return
  if(demo&&ev.key==='Escape'){stopGrowth(true);ev.preventDefault();return}
  if(['ArrowRight','ArrowLeft','ArrowUp','ArrowDown'].includes(ev.key))demo?.hold()
  switch(ev.key){
   case 'ArrowRight':page==='model'?view?.turn(15):map.pan(84,0);break
   case 'ArrowLeft':page==='model'?view?.turn(-15):map.pan(-84,0);break
   case 'ArrowUp':page==='model'?toolZoom(1.2):map.pan(0,-80);break
   case 'ArrowDown':page==='model'?toolZoom(1/1.2):map.pan(0,80);break
   case '+':case '=':toolZoom(1.25);break
   case '-':toolZoom(.8);break
   case '0':reset();break
   case 'Escape':if(!$('layeropts').hidden)layerBox(false);else if(small()&&$('side').classList.contains('show'))showSide(false);else if(focus)reset();break
   default:return
  }
  ev.preventDefault()
 })
}

function setFilm(){
 const video=$('movie')
 let prev=-2
 const fmt=t=>String(Math.floor(t/60)).padStart(2,'0')+':'+String(Math.floor(t%60)).padStart(2,'0')
 const rows=chapters.map((c,i)=>{
  const b=mk('button','','<time>'+fmt(c.start)+(c.start%1?'.5':'')+'</time><span>'+c.name+'</span><em>'+c.id+'</em>')
  b.onclick=()=>{video.currentTime=c.start;video.play().catch(()=>{})}
  $('chapters').appendChild(b);return b
 })
 function update(){
  let idx=chapters.findLastIndex(c=>c.start<=video.currentTime+.003)
  if(idx<0||idx===prev)return
  if(prev>=0)rows[prev].removeAttribute('aria-current')
  prev=idx
  const b=rows[idx],c=chapters[idx]
  b.setAttribute('aria-current','true')
  set('chapter',c.name)
  $('there').href=c.link?'#model/'+c.link:'#model'
  const list=$('chapters')
  if(innerWidth>950&&(b.offsetTop<list.scrollTop||b.offsetTop+b.offsetHeight>list.scrollTop+list.clientHeight))list.scrollTop=b.offsetTop-list.clientHeight*.37
 }
 for(const key of ['timeupdate','loadedmetadata','seeking','play','ended'])video.addEventListener(key,update)
 update()
 return detail=>{
  if(!video.hasAttribute('src'))video.src='./铁大漫游.mp4'
  const frame=chapters.find(c=>c.id===detail)
  if(frame)video.currentTime=frame.start
  update()
 }
}
const film=HAS_FILM?setFilm():null
function navigate(){
 if(demo)stopGrowth(false)
 const [route,param,mode]=location.hash.slice(1).split('/')
 const next=(['home','album','model','map'].includes(route)||(HAS_FILM&&route==='film'))?route:'home'
 const old=page,change=old!==next||!didInit
 page=next;didInit=true
 for(const dlg of document.querySelectorAll('dialog[open]'))dlg.close()
 if(HAS_FILM&&page!=='film')$('movie').pause()
 if(page!=='model')view?.wake(false)
 if(page!=='model'&&page!=='map'){focus=null;if(document.fullscreenElement)document.exitFullscreen().catch(()=>{})}
 for(const key of (HAS_FILM?['home','album','studio','film']:['home','album','studio']))display(key,key===page||key==='studio'&&(page==='model'||page==='map'))
 document.body.classList.toggle('studymode',['model','map'].includes(page))
 document.body.classList.toggle('filmmode',page==='film')
 layerBox(false)
 if(page==='album'){showAlbum();if(A[param])openImage(param)}
 if(page==='film')film(param)
 if(page==='model'||page==='map')stage(param,change,mode)
 updateNav()
 if(change)window.scrollTo({top:0,behavior:'instant'})
 document.title=(page==='home'?'石家庄铁道大学 · 校本部三维图志 · 地标精修版':(focus?focus.title+' · ':'')+document.querySelector('#pages [aria-current]').textContent+' | 石家庄铁道大学')
}
setupStudio()
window.addEventListener('hashchange',navigate)
window.addEventListener('pagehide',()=>view?.wake(false))
window.addEventListener('pageshow',()=>view?.wake(page==='model'))
document.addEventListener('visibilitychange',()=>{if(page==='model')view?.wake(!document.hidden)})
navigate()
