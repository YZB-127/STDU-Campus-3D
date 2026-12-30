// Standalone, offline panorama player. The pilot lives outside the user delivery.
const fs=require('node:fs'),path=require('node:path')
const root=path.resolve(__dirname,'../..')
const release=process.argv.includes('--release')
const source=path.join(root,'成果','导览资源')
const home=release?path.join(root,'成果'):path.join(root,'工作','环景预览站')
const dst=path.join(home,'导览资源')
const shots=path.join(dst,'环景')
const manifests=JSON.parse(fs.readFileSync(path.join(__dirname,'环景机位.json'),'utf-8'))
const modules=path.join(root,'工作','网页构建','node_modules')
const api=require(path.join(modules,'esbuild'))
fs.mkdirSync(shots,{recursive:true})
if(!release){
 for(const d of ['预览','大图']){
  fs.mkdirSync(path.join(dst,d),{recursive:true})
  for(const n of fs.readdirSync(path.join(source,d)))if(n.endsWith('.webp'))fs.copyFileSync(path.join(source,d,n),path.join(dst,d,n))
 }
 fs.copyFileSync(path.join(source,'地点.js'),path.join(dst,'地点.js'))
}else{
 for(const row of manifests.stops){
  const f=path.join(shots,row.id+'.js')
  if(!fs.existsSync(f)||fs.statSync(f).size<100000)throw Error('Missing panorama '+row.id)
 }
}
api.buildSync({absWorkingDir:__dirname,bundle:true,minify:true,format:'iife',charset:'utf8',target:['es2021'],legalComments:'inline',logLevel:'warning',entryPoints:['sphere.js'],outfile:path.join(dst,'环景.js')})
fs.copyFileSync(path.join(__dirname,'sphere.html'),path.join(home,'360_校本部环景.html'))
console.log('360 tour',home,manifests.stops.length,fs.statSync(path.join(dst,'环景.js')).size)
