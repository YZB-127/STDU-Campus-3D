// Local Khronos schema / geometry verification, no network dependencies
const path=require('node:path'),fs=require('node:fs'),root=path.resolve(__dirname,'..')
const validator=require(path.join(root,'工作','网页构建','node_modules','gltf-validator'))
const filename=process.argv[2]||'成果/铁大校本部_轻量版.glb'
;(async()=>{
const bytes=fs.readFileSync(path.resolve(root,filename))
const report=await validator.validateBytes(new Uint8Array(bytes),{uri:path.basename(filename),maxIssues:200})
fs.writeFileSync(path.join(root,'工作','核验','GLB_规范.json'),JSON.stringify(report,null,2))
console.log(JSON.stringify(report.issues).slice(0,1100))
console.log(JSON.stringify(report.info).slice(-550))
if(report.issues.numErrors)process.exitCode=1
})().catch(x=>{console.error(x);process.exitCode=1})
