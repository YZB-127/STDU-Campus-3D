// Build an offline package without CDN calls or server requirements.
const fs=require('node:fs'),path=require('node:path')
const root=path.resolve(__dirname,'../..'),modules=path.join(root,'工作','网页构建','node_modules')
const api=require(path.join(modules,'esbuild'))
const pilot=process.argv.includes('--tour-pilot')
const pub=pilot?path.join(root,'工作','环景预览站'):path.join(root,'成果'),dst=path.join(pub,'导览资源')
const hasTour=fs.existsSync(path.join(pub,'360_校本部环景.html'))
const hasFilm=fs.existsSync(path.join(pub,'铁大漫游.mp4'))
fs.mkdirSync(dst,{recursive:true})
const details={}
const folder=path.join(pub,'工具','地标模型')
if(fs.existsSync(folder))for(const name of fs.readdirSync(folder)){
 if(!/^[A-Z][0-9][0-9]_.+\.glb$/.test(name))continue
 const code=name.slice(0,3)
 if(fs.existsSync(path.join(dst,'单体',code+'.js')))details[code]={name,bytes:fs.statSync(path.join(folder,name)).size}
}
const options={absWorkingDir:__dirname,bundle:true,minify:true,format:'iife',charset:'utf8',target:['es2021'],nodePaths:[modules],legalComments:'inline',logLevel:'warning'}
api.buildSync({...options,entryPoints:['world.js'],outfile:path.join(dst,'场景.js')})
fs.copyFileSync(path.join(modules,'three','LICENSE'),path.join(dst,'THREE-LICENSE.txt'))
if(fs.existsSync(path.join(__dirname,'app.js'))){
 api.buildSync({...options,define:{DETAILS:JSON.stringify(details),HAS_TOUR:hasTour?'true':'false',HAS_FILM:hasFilm?'true':'false'},entryPoints:['app.js'],outfile:path.join(dst,'导览.js')})
 fs.copyFileSync(path.join(__dirname,'app.css'),path.join(dst,'版式.css'))
 let html=fs.readFileSync(path.join(__dirname,'page.html'),'utf8')
 if(!hasFilm){
  html=html.replace(/<a data-go="film"[^>]*>.*?<\/a>/,'')
   .replace(/<a class="play" href="#film">.*?<\/a>/,'<a class="play" href="#map"><span data-i="fit"></span>平面定位</a>')
   .replace(/<section id="film"[\s\S]*?<\/section>/,'')
   .replace('主工程、图集和漫游影片','主工程和图集')
 }
 html=html.replace(/<a href="\.\/([^"]+\.(?:mp4|pdf|png|jpg|blend|md|csv|glb))"[^>]*>.*?<\/a>/g,(all,name)=>fs.existsSync(path.join(pub,name))?all:'')
 fs.writeFileSync(path.join(pub,'00_校园导览.html'),html,'utf8')
 fs.copyFileSync(path.join(__dirname,'landmarks.html'),path.join(pub,'地标精修对照.html'))
 fs.copyFileSync(path.join(__dirname,'compare.html'),path.join(pub,'新旧场馆对照.html'))
}
console.log('Offline package ready.',fs.statSync(path.join(dst,'场景.js')).size,'detail assets',Object.keys(details).length)
