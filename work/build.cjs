const fs=require("fs"), esbuild=require('esbuild');
const js=esbuild.buildSync({entryPoints:['app.js'],bundle:true,minify:true,write:false,legalComments:'inline',target:'es2020'}).outputFiles[0].text;
let html=fs.readFileSync('page.html','utf8').replace('@@JS@@',()=>js.replace(/<\/script/gi,'<\\/script')).replace('@@AO@@',()=>fs.readFileSync('occlusion.jpg','base64')).replace('@@MODEL@@',()=>fs.readFileSync('model.gz','base64')).replace('@@LICENSE@@',()=>fs.readFileSync('node_modules/three/LICENSE','utf8'));
const tex=['asphalt','granite_tile','concrete_pavement','brick_wall_001','aerial_grass_rock','kloofendal_48d_partly_cloudy_puresky']
html=html.replace('@@TEXTURES@@',()=>tex.map((name,i)=>'<img hidden id="texture'+i+'" src="data:image/jpeg;base64,'+fs.readFileSync((i===5?'4096':'1024')+'-tex-'+name+'.jpg','base64')+'">').join(''))
html=html.replace('@@MAP@@',()=>fs.readFileSync('walkmap.png','base64'))
if(Buffer.byteLength(html)>25*1024*1024)throw Error('Page exceeds single-file budget')
fs.writeFileSync('../outputs/SDUST.html',html); console.log(Buffer.byteLength(html));
