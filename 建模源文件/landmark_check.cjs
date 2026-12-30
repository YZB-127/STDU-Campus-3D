// Offline validator for the ten component GLBs, including byte-for-byte
// correspondence between the delivered files and their portable viewer data.
const path=require('node:path'),fs=require('node:fs'),z=require('node:zlib'),crypto=require('node:crypto')
const root=path.resolve(__dirname,'..')
const validator=require(path.join(root,'工作','网页构建','node_modules','gltf-validator'))
const assert=require('node:assert/strict'),report=path.join(root,'工作','核验')
const ids=['B02','E15','E16','E17','A02','C01','D01','D02','A01','H01']
async function validate(id){
 const read=file=>JSON.parse(fs.readFileSync(file,'utf8'))
 const info=read(path.join(report,'单体GLB',id+'.json'))
 const bytes=fs.readFileSync(path.join(root,'成果','工具','地标模型',info.filename))
 assert.equal(crypto.createHash('sha256').update(bytes).digest('hex'),info.sha256)
 const embedded=fs.readFileSync(path.join(root,'成果','导览资源','单体',id+'.js'),'utf8')
 const payload=embedded.split(']="')[1].split('"')[0]
 assert.equal(embedded.includes('['+JSON.stringify(id)+']'),true)
 assert.ok(z.gunzipSync(Buffer.from(payload,'base64')).equals(bytes),id)
 const ref=read(path.join(report,'单体回读.json')).scenes[id]
 assert.equal(info.objects-info.instances,ref.objects,id)
 assert.deepEqual(info.origin,ref.origin,id)
 assert.ok(info.vertices>=ref.verts)
 const gltf=JSON.parse(bytes.subarray(20,20+bytes.readUInt32LE(12)).toString('utf8'))
 assert.equal(gltf.nodes[0].extras.code,id)
 assert.equal(gltf.nodes[0].children.length,info.objects)
 assert.equal(gltf.meshes.length,info.objects)
 const result=await validator.validateBytes(new Uint8Array(bytes),{uri:info.filename,maxIssues:50})
 const {numErrors,numWarnings,numInfos,messages}=result.issues
 if(numErrors||numWarnings)console.log(messages.slice(0,5))
 assert.equal(numErrors,0);assert.equal(numWarnings,0)
 assert.equal(result.info.totalTriangleCount,info.triangles)
 console.log(id,info.objects,info.triangles,bytes.length,'E',numErrors,'W',numWarnings,'I',numInfos)
 return {...info,numErrors,numWarnings,numInfos}
}
async function main(){
 const res=[]
 for(const id of process.argv.length>2?process.argv.slice(2):ids)res.push(await validate(id))
 if(res.length===10)fs.writeFileSync(path.join(report,'十组单体GLB.json'),JSON.stringify(res,null,1))
}
main().catch(err=>{console.error(err);process.exitCode=1})
