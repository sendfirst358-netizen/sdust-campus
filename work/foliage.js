import * as T from 'three'

// Work in glTF space (+Y up). Keep the Blender instances untouched so bird's-eye
// mode and the collision map can reuse the full original tree population.
const vec=(x=0,y=0,z=0)=>new T.Vector3(x,y,z)
const TAU=2*Math.PI
function seeded(n){
 return (a=0,b=1)=>{n=(Math.imul(1664525,n)+1013904223)>>>0;return a+(b-a)*n/4294967296}
}
function canvas(n){
 const c=document.createElement('canvas');c.height=c.width=n;return c.getContext('2d')
}
function paintLeaves(){
 const c=canvas(1024),r=seeded(590)
 // Four 512px cells. Three arrangements of deciduous twigs plus needles.
 for(let cell=0;cell<4;cell++){
  const pine=cell===3
  c.save();c.translate((cell%2)*512,Math.floor(cell/2)*512)
  c.beginPath();c.rect(7,7,498,498);c.clip()
  function branch(x,y,X,Y,w){
   c.lineCap='round';c.lineWidth=w;c.strokeStyle='#99704f'
   c.beginPath();c.moveTo(x,y);c.lineTo(X,Y);c.stroke()
  }
  function leaf(x,y,a,d,tone){
   c.save();c.translate(x,y);c.rotate(a)
   const width=d*r(.24,.46)
   c.scale(d,width)
   const light=Math.max(.35,Math.min(1,tone*r(.61,1.18)))
   const hue=r(.86,1.12)
   c.fillStyle='rgb('+[light*231*hue,light*255,light*215].join(',')+')'
   c.beginPath();c.moveTo(0,0)
   if(cell===0){
    c.lineTo(.16,-.95);c.lineTo(.36,-.72);c.lineTo(.6,-1.2)
    c.lineTo(.63,-.47);c.lineTo(1,0);c.lineTo(.65,.42)
    c.lineTo(.58,1.2);c.lineTo(.35,.77);c.lineTo(.18,.92)
   }else{
    c.bezierCurveTo(.13,-1.19,.44,-1.1,1,0)
    c.bezierCurveTo(.47,.81,.26,1.32,0,0)
   }
   c.closePath();c.fill();c.save();c.clip();c.fillStyle='rgba(32,65,21,.21)';c.fillRect(0,0,1,1.5);c.restore()
   c.strokeStyle='rgba(255,255,176,.43)';c.lineWidth=.06
   c.beginPath();c.moveTo(0,0);c.lineTo(.84,0);c.stroke();c.restore()
  }
  const offset=r(-57,57),count=pine?22:13
  branch(256,485,256+offset,87,6)
  const leaves=[]
  for(let j=0;j<count;j++){
   const t=j/count
   const start=256+offset*t,y=473-390*t
   const width=(1-t*.66)*r(136,204)
   const X=start+width*(j%2===0?-1:1),Y=Math.max(54,y-r(55,153))
   branch(start,y,X,Y,3*(1-.4*t))
   const a=Math.atan2(Y-y,X-start)
   for(let i=0;i<(pine?32:16);i++){
    let u=i/(pine?32:16),x=start+(X-start)*u,v=y+(Y-y)*u
    const dir=a+(i%2?1:-1)*r(.29,1.55)
    if(pine){
     const size=r(20,65)
     c.strokeStyle=r()<.5?'#bfdda8':'#7b9679'
     c.lineWidth=r(2.2,5.8);c.beginPath();c.moveTo(x,v)
     c.lineTo(x+Math.cos(dir)*size,v+Math.sin(dir)*size);c.stroke()
    }else{
     x+=r(-10,10);v+=r(-14,14)
     leaves.push([x,v,dir,r(26,60),.91+.12*t])
    }
   }
   if(!pine)leaves.push([X,Y,a,46,1.1])
  }
  for(const params of leaves)leaf(...params)
  c.restore()
 }
 // Keep the RGB of transparent texels neutral to avoid dark mipmap outlines.
 const pixels=c.getImageData(0,0,1024,1024).data
 for(let i=0;i<pixels.length;i+=4)if(pixels[i+3]===0){pixels[i]=184;pixels[i+1]=209;pixels[i+2]=165}
 const tex=new T.DataTexture(new Uint8Array(pixels.buffer),1024,1024,T.RGBAFormat)
 tex.magFilter=T.LinearFilter;tex.minFilter=T.LinearMipmapLinearFilter
 tex.generateMipmaps=true;tex.needsUpdate=true;return tex
}
function paintBark(){
 const c=canvas(512),r=seeded(2411)
 c.fillStyle='#847765';c.fillRect(0,0,512,512)
 for(let i=0;i<2200;i++){
  const x=r(-20,532),y=r(-40,550),size=r(.5,1)**5
  c.fillStyle=['#443b2f66','#4c433689','#ac9e8270','#aba794a0','#c5b99b82'][i%5]
  c.beginPath()
  for(let k=0;k<13;k++){
   const a=k*TAU/13
   c.lineTo(x+Math.cos(a)*r(9,24)*size,y+Math.sin(a)*r(12,40)*size)
  }
  c.closePath();c.fill()
 }
 for(let i=0;i<11000;i++){
  c.fillStyle=r()>.5?'#28201852':'#fef8da3b'
  c.fillRect(r(0,512),r(0,512),r(.3,1.6),r(1,13))
 }
 const t=new T.CanvasTexture(c.canvas);t.wrapS=t.wrapT=T.RepeatWrapping
 t.colorSpace=T.SRGBColorSpace;return t
}
function batch(){
 const p=[],n=[],uv=[],col=[],idx=[]
 const vertex=(a,b,x,y,c)=>{p.push(a.x,a.y,a.z);n.push(b.x,b.y,b.z);uv.push(x,y);col.push(c.r,c.g,c.b)}
 function quad(l,m,o,q){idx.push(l,m,o,o,q,l)}
 function geometry(){
  const g=new T.BufferGeometry()
  for(const [key,v,size] of [['position',p,3],['normal',n,3],['color',col,3],['uv',uv,2]])
   g.setAttribute(key,new T.Float32BufferAttribute(v,size))
  g.setIndex(idx);return g
 }
 return {vertex,quad,base:()=>p.length/3,geometry}
}
// Retain the modelled geometry and silhouettes of the terraces. Scatter
// leaf sprays on their actual triangle surfaces rather than over pavements.
function fillBeds(group,model,mat){
 const r=seeded(7612)
 const hedge=new Set([0x577a37,0x6c873a,0x65833f,0x66843f,0x567e37,0x647f3d])
 const petals=new Set([0xb9515a,0xe9b650,0xcb6451,0xdaa24d])
 const beds=new Map(),tint=new T.Color(),a=vec(),b=vec(),c=vec()
 const color=new T.Color(),normal=vec(),u=vec(),v=vec()
 model.traverse(o=>{
  if(!o.isMesh||o.isInstancedMesh||!/^SM_(图书信息中心|泰山广场|桥与廊|正门)_/.test(o.name))return
  const g=o.geometry,{color:col,position:pos}=g.attributes,idx=g.index?.array
  if(!idx||!col)return
  const leaves=o.material.name==='MAT_leaves'
  for(let j=0;j<idx.length;j+=3){
   const key=tint.fromBufferAttribute(col,idx[j]).getHex(),rose=petals.has(key)
   if(!leaves&&!hedge.has(key)&&!rose)continue
   a.fromBufferAttribute(pos,idx[j]);b.fromBufferAttribute(pos,idx[j+1]);c.fromBufferAttribute(pos,idx[j+2])
   u.subVectors(b,a);v.subVectors(c,a);normal.crossVectors(u,v)
   const area=normal.length()*.5
   normal.normalize()
   if(normal.y<-.15||a.y<.23)continue
   const count=Math.floor(r()+area*(rose?73:19))
   if(!count)continue
   const zone=Math.floor(a.z/54)
   if(!beds.has(zone))beds.set(zone,batch())
   const mesh=beds.get(zone)
   for(let i=0;i<count;i++){
    let x=r(),y=r();if(x+y>1){x=1-x;y=1-y}
    const base=a.clone().addScaledVector(u,x).addScaledVector(v,y).addScaledVector(normal,-.043)
    const angle=r(0,TAU),width=(rose?.145:.293)*r(.68,1.17)
    const dir=normal.clone().multiplyScalar(r(.59,.9)).add(vec(r(-.54,.54),.54,r(-.54,.54))).normalize()
    const side=vec(Math.cos(angle),r(-.34,.34),Math.sin(angle)).multiplyScalar(width)
    const cell=Math.floor(r(0,3)),U=(cell%2)*.5,V=Math.floor(cell/2)*.5
    const isBud=rose&&r()<.61,idx0=mesh.base()
    if(rose&&!isBud)color.setHex(0x6d873b)
    else color.copy(tint)
    color.multiplyScalar(r(.56,1.5))
    for(const [s,h] of [[-1,0],[1,0],[1,1],[-1,1]]){
     const pt=base.clone().addScaledVector(side,s).addScaledVector(dir,h*width*(isBud?1.84:1.39))
     mesh.vertex(pt,dir,U+(s<0?.002:.498),V+(h?.002:.498),color.clone().multiplyScalar(h?(isBud?1.7:1.22):.49))
    }
    mesh.quad(idx0,idx0+1,idx0+2,idx0+3)
   }
  }
 })
 const result=[]
 for(const b of beds.values()){
  const patch=new T.Mesh(b.geometry(),mat)
  patch.geometry.computeBoundingSphere()
  patch.castShadow=true;patch.receiveShadow=true;group.add(patch)
  result.push(patch)
 }
 return result
}
function plazaLawn(group){
 // Radius and height of the inner lawn are shared with parks.py / plaza().
 const r=seeded(5381),points=[],shade=[],normals=[]
 const grass=new T.Color(0x81994b)
 for(let j=0;j<140;j++){
  const x=r(-.5,.5),z=r(-.5,.5),h=r(.028,.085)
  for(let i=0;i<2;i++){
   const a=r(0,TAU),u=Math.cos(a),v=Math.sin(a),width=r(.003,.008)
   points.push(x+u*width,-.006,z+v*width,x-u*width,-.006,z-v*width,x+v*h*.52,h,z-u*h*.52)
   const c=grass.clone().multiplyScalar(r(.59,1.04))
   shade.push(...c.toArray(),...c.toArray(),...c.multiplyScalar(1.54).toArray())
   for(let j=0;j<3;j++)normals.push(u*.6,.8,v*.6)
  }
 }
 const geometry=new T.BufferGeometry()
 for(const [name,data] of [['position',points],['normal',normals],['color',shade]])
  geometry.setAttribute(name,new T.Float32BufferAttribute(data,3))
 const material=new T.MeshLambertMaterial({side:T.DoubleSide,vertexColors:true})
 material.onBeforeCompile=s=>{
  s.fragmentShader=s.fragmentShader.replace('#include <normal_fragment_begin>','#include <normal_fragment_begin>\n normal *= faceDirection;')
 }
 const patch=new T.InstancedMesh(geometry,material,410)
 const transform=new T.Matrix4()
 let n=0
 for(let i=-11;i<=11;i++)for(let j=-11;j<=11;j++)if(i*i+j*j<119){
  transform.makeRotationY(Math.floor(r(0,4))*Math.PI*.5)
  transform.setPosition(-16.5-32*Math.sin(.045)+i,.682,-127+32*Math.cos(.045)+j)
  patch.setMatrixAt(n++,transform)
 }
 patch.count=n;patch.receiveShadow=true;group.add(patch)
 return patch
}
function makeTree(k,source){
 const b=batch(),f=batch(),r=seeded(7834+k*277)
 const up=vec(0,1,0),pine=k===5,shrub=k===6
 const green=new T.Color([0x70943f,0x81a340,0x6a924a,0x87a947,0x587d41,0x436744,0x80a242][k])
 const radial=(a,d,h)=>vec(d*Math.cos(a),h,d*Math.sin(a))
 function stem(a,z,radius,tip,sides=5){
  const axis=z.clone().sub(a),len=axis.length()
  const x=vec().crossVectors(axis,Math.abs(axis.x)<len*.8?vec(1):vec(0,0,1)).normalize()
  const y=vec().crossVectors(axis,x).normalize()
  const i0=b.base(),t=Math.max(.24,radius*3.8),h=Math.max(t,.4)
  for(let j=0;j<=sides;j++){
   const angle=TAU*j/sides,dir=x.clone().multiplyScalar(Math.cos(angle)).addScaledVector(y,Math.sin(angle))
   const tone=new T.Color().setScalar((pine?.49:k===0?1.17:.85)*r(.9,1.08))
   b.vertex(a.clone().addScaledVector(dir,radius),dir,t*j/sides,0,tone.clone().multiplyScalar(a.y<0?.63:.82))
   b.vertex(z.clone().addScaledVector(dir,tip),dir,t*j/sides,len*.51*h,tone)
   let j0=i0+j*2
   if(j<sides)b.quad(j0,j0+2,j0+3,j0+1)
  }
 }
 function sprig(a,dir,width,turn,brightness){
  const base=f.base(),unit=dir.clone().normalize()
  const side=vec().crossVectors(unit,up).normalize().applyAxisAngle(unit,turn).multiplyScalar(width/2)
  const cell=pine?3:(k===0&&r()<.62?0:Math.floor(r(0,3)))
  const X=(cell%2)*.5,Y=Math.floor(cell/2)*.5
  const color=green.clone().multiplyScalar(brightness*r(.67,1.29))
  for(let [s,h] of [[-1,0],[1,0],[1,1],[-1,1]]){
   const pt=a.clone().addScaledVector(dir,h).addScaledVector(side,s)
   const normal=vec(pt.x*.35,.8+pt.y*.1,pt.z*.35).addScaledVector(unit,.3).normalize()
   f.vertex(pt,normal,X+(s<0?.002:.498),Y+(h?.002:.498),color.clone().multiplyScalar(h?1.32:.51))
  }
  f.quad(base,base+1,base+2,base+3)
 }
 if(shrub){
  for(let j=0;j<14;j++){
   const a=j*2.399,bottom=radial(a,r(.09,1.05),0),mid=radial(a,r(.55,1.4),r(.42,1.07))
   stem(bottom,mid,.032,.015,4)
   for(let i=0;i<6;i++){
    const t=a+i*2.399
    sprig(mid,radial(t,r(.49,1.04),r(-.19,1.13)),r(.63,1.19),r(-1.55,1.55),.91)
   }
  }
 }else if(pine){
  stem(vec(0,-.4),vec(0,12.5),.24,.017,11)
  for(let j=0;j<66;j++){
   const h=2.15+j*.149,a=j*2.399,size=(12.98-h)*r(.16,.30)
   const pt=vec(0,h),end=radial(a,size,h+r(-.51,.62))
   stem(pt,end,.046,.012,4)
   for(let i=-1;i<=1;i++){
    const reach=radial(a+.34*i,size*(1.26-.18*Math.abs(i)),r(-.38,.65))
    sprig(pt.clone().lerp(end,.12),reach,size*.61+.54,r(-1.5,1.5),.67+h*.05)
   }
  }
 }else{
  const center=vec(r(-.062,.062),2.44,r(-.08,.08))
  stem(vec(0,-.6),center,.278,.2,13);stem(center,vec(0,6.4),.2,.069,9)
  for(let j=0;j<7;j++){
   const a=j*TAU/7
   stem(vec(0,.86),radial(a,r(.42,.79),-.05),.121,.046,5)
  }
  // Match all eight crown centres to the original Blender prototype.
  const pos=source.attributes.position
  for(let j=0;j<8;j++){
   const tip=vec()
   if(j===7)tip.set(0,8.5,0)
   else if(pos.count===164){
    for(let t=0;t<4;t++)tip.addScaledVector(vec().fromBufferAttribute(pos,16+j*20+t),.25)
   }else tip.copy(radial(j*.898,2.3,6.7))
   const root=j===7?vec(0,5.9):center.clone().lerp(vec(0,4.32),r(0,.88))
   const elbow=root.clone().lerp(tip,.51).add(radial(r(0,TAU),r(.22,.62),r(-.35,.4)))
   stem(root,elbow,.105,.073,7);stem(elbow,tip,.076,.035)
   for(let t=0;t<6;t++){
    const a=t*2.399+j*.83,dir=radial(a,r(.58,1.22),r(-.82,1.18))
    const end=tip.clone().add(dir),start=elbow.clone().lerp(tip,r(.1,.8))
    stem(start,end,.043,.012,4)
    for(let l=0;l<3;l++){
     const org=end.clone().lerp(start,r(.05,.48))
     const d=radial(a+r(-1.67,1.67),r(.87,1.87),r(-1.7,2.4))
     if(org.y+d.y<3.1)d.y=3.1-org.y
     sprig(org,d,r(1.56,2.41),r(-1.57,1.57),.43+end.y*.068)
    }
   }
  }
 }
 // Low tufts confined to the planting bed at the base of the trunk.
 for(let j=0;j<20;j++){
  const a=j*2.399,start=radial(a,r(.24,.84),.05)
  sprig(start,radial(a,r(.14,.3),r(.2,.49)),r(.27,.54),r(-1.5,1.5),.61)
 }
 return [b.geometry(),f.geometry()]
}
export function createFoliage(scene,model,lite){
 const group=new T.Group(),lots=[]
 let beds=[],lawn
 group.name='Walk · local canopy';group.visible=false;scene.add(group)
 model.traverse(o=>{
  const m=/^SM_tree([0-6])_/.exec(o.name)
  if(!m||!o.isInstancedMesh)return
  lots.push({k:Number(m[1]),original:o,source:o.geometry})
 })
 function setup(){
  const bark=new T.MeshLambertMaterial({map:paintBark(),vertexColors:true})
  const branches=new T.MeshLambertMaterial({map:paintLeaves(),vertexColors:true,side:T.DoubleSide,alphaTest:.3})
  // Baked radial normals illuminate the whole sprig, from either side.
  branches.onBeforeCompile=s=>{
   s.fragmentShader=s.fragmentShader.replace('#include <normal_fragment_begin>','#include <normal_fragment_begin>\n normal *= faceDirection;')
  }
  beds=fillBeds(group,model,branches)
  lawn=plazaLawn(group)
  function pool(geometry,mat,max){
   const inst=new T.InstancedMesh(geometry,mat,max)
   inst.count=0;inst.frustumCulled=false;inst.castShadow=true;inst.receiveShadow=true
   inst.instanceMatrix.setUsage(T.DynamicDrawUsage);group.add(inst);return inst
  }
  for(const lot of lots){
   const {k,original,source}=lot
   const [wood,leaf]=makeTree(k,source)
   lot.far=pool(source,original.material,original.count)
   lot.branch=pool(wood,bark,300);lot.leaf=pool(leaf,branches,300)
  }
 }
 let current=false,previous=vec(Infinity),small=lite,started=false
 const look=vec(),lastLook=vec()
 let lastFov=-1
 return (camera,walking,low=lite)=>{
  if(!walking&&!current)return
  if(!started){setup();started=true}
  if(current!==walking){
   current=walking;group.visible=walking
   for(const q of lots)q.original.visible=!walking
   if(!walking){previous.x=Infinity;return}
  }
  camera.getWorldDirection(look)
  const hfov=2*Math.atan(camera.aspect*Math.tan(camera.fov*Math.PI/360))
  if(previous.distanceToSquared(camera.position)<7&&small===low&&lastLook.dot(look)>.995&&Math.abs(hfov-lastFov)<.05)return
  lastLook.copy(look);lastFov=hfov
  const limit=Math.abs(look.y)>.66?-1.1:Math.cos(hfov*.5+.42)*Math.hypot(look.x,look.z)
  previous.copy(camera.position);small=low
  const outer=low?485:735,inner=low?85:121
  lawn.visible=Math.hypot(previous.x+18,previous.z+95)<(low?22:37)
  for(const patch of beds){
   const sphere=patch.geometry.boundingSphere
   patch.visible=previous.distanceTo(sphere.center)<inner+sphere.radius
  }
  for(const {original,far,branch,leaf} of lots){
   const array=original.instanceMatrix.array
   let near=0,distant=0
   for(let i=0;i<original.count*16;i+=16){
    const dx=array[i+12]-previous.x,dz=array[i+14]-previous.z
    const d2=dx*dx+dz*dz
    if(d2>outer*outer)continue
    // Retain trees behind the viewer within the local shadow map. Beyond
    // that, only submit the visible arc plus a margin for turning.
    if(d2>180*180&&dx*look.x+dz*look.z<Math.sqrt(d2)*limit-20)continue
    if(d2<inner*inner&&near<300){
     branch.instanceMatrix.array.set(array.subarray(i,i+16),near*16)
     near++
    }else{
     far.instanceMatrix.array.set(array.subarray(i,i+16),distant*16)
     distant++
    }
   }
   leaf.instanceMatrix.array.set(branch.instanceMatrix.array.subarray(0,near*16))
   branch.count=leaf.count=near;far.count=distant
   for(const o of [branch,leaf,far]){
    o.visible=o.count>0
    if(o.visible){
     o.instanceMatrix.clearUpdateRanges();o.instanceMatrix.addUpdateRange(0,o.count*16)
     o.instanceMatrix.needsUpdate=true
    }
   }
  }
 }
}
