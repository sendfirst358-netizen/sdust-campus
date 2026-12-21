// Generate a static, same-origin variant for connections with short upload timeouts.
// The distributable standalone HTML and GLB are left untouched.
const fs=require('node:fs'),crypto=require('node:crypto'),esbuild=require('esbuild')
const out='cloudflare-web/'
fs.mkdirSync(out,{recursive:true})
function asset(title,ext,buf){
 const name=title+'-'+crypto.createHash('sha256').update(buf).digest('hex').slice(0,10)+'.'+ext
 fs.writeFileSync(out+name,buf)
 return name
}
let html=fs.readFileSync('page.html','utf8')
const textures=['asphalt','granite_tile','concrete_pavement','brick_wall_001','aerial_grass_rock','kloofendal_48d_partly_cloudy_puresky']
html=html.replace('@@TEXTURES@@',()=>textures.map((nm,i)=>'<img hidden id="texture'+i+'" src="'+asset('material'+i,'jpg',fs.readFileSync((i===5?'4096':'1024')+'-tex-'+nm+'.jpg'))+'">').join(''))
html=html.replace('data:image/png;base64,@@MAP@@',asset('map','png',fs.readFileSync('walkmap.png')))
html=html.replace('data:image/jpeg;base64,@@AO@@',asset('shading','jpg',fs.readFileSync('occlusion.jpg')))
const model=fs.readFileSync('model.gz'),names=[],size=1024*1024
for(let i=0;i<model.length;i+=size)names.push(asset('campus-'+names.length,'bin',model.subarray(i,i+size)))
let app=fs.readFileSync('app.js','utf8')
const start=app.indexOf(' await Promise.all([...document.images]'),end=app.indexOf(' let gltf=',start)
if(start<0||end<=start)throw Error('Unexpected loader')
app=app.slice(0,start)+`
 const files=${JSON.stringify(names)}
 let completed=0
 const [pieces]=await Promise.all([Promise.all(files.map(async name=>{
    for(let attempt=0;attempt<3;attempt++)try{
       let r=await fetch('./'+name)
       if(!r.ok)throw Error('HTTP '+r.status)
       const data=await r.arrayBuffer()
       $('status').textContent='正在载入校园模型　'+(++completed)+' / '+files.length
       return data
    }catch(e){ if(attempt===2)throw e }
 })),Promise.all([...document.images].map(im=>im.decode()))])
 const packed=new Blob(pieces)
 if(packed.size!==${model.length})throw Error('请刷新页面重新加载模型')
 const bin=await new Response(packed.stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()
`+app.slice(end)
const js=esbuild.buildSync({stdin:{contents:app,resolveDir:process.cwd(),sourcefile:'app.js'},bundle:true,minify:true,write:false,legalComments:'inline',target:'es2020'}).outputFiles[0].text
html=html.replace('@@JS@@',()=>js.replace(/<\/script/gi,'<\\/script')).replace('@@MODEL@@','').replace('@@LICENSE@@',()=>fs.readFileSync('node_modules/three/LICENSE','utf8'))
if(/@@[A-Z]+@@/.test(html))throw Error('Incomplete build')
fs.writeFileSync(out+'index.html',html)
const zip=require('node:zlib')
if(!zip.gunzipSync(Buffer.concat(names.map(n=>fs.readFileSync(out+n)))).equals(fs.readFileSync('../outputs/SDUST.glb')))throw Error('Model mismatch')
console.log('Verified',names.length,'parts and',Buffer.byteLength(html),'bytes of HTML')
