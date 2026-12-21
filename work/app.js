import * as T from 'three';
import {OrbitControls} from 'three/addons/controls/OrbitControls.js';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {createWalk} from './walk.js'
import {createFoliage} from './foliage.js'
import {Water} from 'three/addons/objects/Water.js'
const $=x=>document.getElementById(x), scene=new T.Scene(),cam=new T.PerspectiveCamera(42,innerWidth/innerHeight,1,12000)
document.querySelector('.bar').insertAdjacentHTML('afterbegin','<button id="walk" title="第一视角漫游 (F)"><svg><use href="#foot"/></svg>第一视角</button>')
let walk,foliage
$('jog').insertAdjacentHTML('beforebegin','<button id="axisWalk" title="从正门自动步行到图书馆" aria-pressed="false">走中轴</button>')
const render=new T.WebGLRenderer({canvas:$('cv'),antialias:true,powerPreference:'high-performance',alpha:false});
let lite=innerWidth<700||(navigator.hardwareConcurrency||6)<5
render.setSize(innerWidth,innerHeight);render.setPixelRatio(Math.min(devicePixelRatio,lite?1.1:1.65))
render.toneMapping=T.ACESFilmicToneMapping;render.toneMappingExposure=1.03
render.shadowMap.enabled=true;render.shadowMap.type=T.PCFSoftShadowMap;render.shadowMap.autoUpdate=false;render.shadowMap.needsUpdate=true
const controls=new OrbitControls(cam,render.domElement)
controls.enableDamping=true;controls.dampingFactor=.095;controls.screenSpacePanning=false;controls.maxPolarAngle=1.52;controls.minPolarAngle=.045
controls.minDistance=12;controls.maxDistance=8800;controls.zoomSpeed=1.16;controls.rotateSpeed=.6
controls.zoomToCursor=true
scene.fog=new T.FogExp2(0xc6dee7,.000207)
const sun=new T.DirectionalLight(0xffedd3,2.54),skyLight=new T.HemisphereLight(0xd0e4ff,0xf1d5b3,1.44)
sun.castShadow=true
const texSize=Math.min(render.capabilities.maxTextureSize,lite?2048:4096)
sun.shadow.mapSize.set(texSize,texSize)
scene.add(sun,sun.target,skyLight)
const V=(x,y,z)=>new T.Vector3(x,z,-y)
function shadows(p,size){
 sun.target.position.copy(p);sun.position.copy(p).add(V(-830,-675,1260).multiplyScalar(2))
 Object.assign(sun.shadow.camera,{left:-size,right:size,top:size,bottom:-size,near:700,far:5800})
 sun.shadow.camera.updateProjectionMatrix()
 sun.shadow.bias=-.000009;sun.shadow.normalBias=Math.min(.47,.022+size*.00045)
 render.shadowMap.needsUpdate=true
}
shadows(V(-190,380,0),1400)
const textures=Array.from({length:6},(_,i)=>{
 const im=$('texture'+i), tex=new T.Texture(im)
 tex.wrapS=T.RepeatWrapping;tex.wrapT=i===5?T.ClampToEdgeWrapping:T.RepeatWrapping
 tex.anisotropy=Math.min(i===5?2:6,render.capabilities.getMaxAnisotropy())
 tex.needsUpdate=true;return tex
})
const skyPhoto={value:textures[5]}
const clock={value:0},cutoff={value:1250},quiet={value:lite?1:0}
const vert=`varying vec3 vPlace;
void main(){vPlace=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.0);}`
const skyFn=`
float hash21(vec2 p){
 vec3 p3=fract(vec3(p.xyx)*.1031);p3+=dot(p3,p3.yzx+33.33);return fract((p3.x+p3.y)*p3.z);}
float val(vec2 q){vec2 i=floor(q),g=fract(q);g=g*g*(3.-2.*g);return mix(mix(hash21(i),hash21(i+vec2(1,0)),g.x),mix(hash21(i+vec2(0,1)),hash21(i+vec2(1,1)),g.x),g.y);}
float turb(vec2 p){return val(p)*.54+val(p*2.23)*.28+val(p*4.8)*.14+val(p*11.83)*.07;}
uniform sampler2D skyPhoto;
vec3 summer(vec3 v){
 float y=clamp(v.y,0.,1.);
 vec2 p=vec2(.295+atan(v.z,v.x)*.15915494,.506+asin(y)*.312);
 // Differentiate the azimuth on the unit sphere, before the wrap seam.
 vec2 azimuth=vec2(-v.z,v.x)*.15915494/max(.00001,dot(v.xz,v.xz));
 vec2 du=vec2(dot(azimuth,dFdx(v.xz)),dFdx(p.y));
 vec2 dv=vec2(dot(azimuth,dFdy(v.xz)),dFdy(p.y));
 p.x=.00088+.99824*fract(p.x);
 vec3 skyCol=textureGrad(skyPhoto,p,du,dv).rgb;
 float sunspot=max(dot(v,normalize(vec3(-.83,1.26,.675))),0.);
 vec3 rgb=pow(max(skyCol,vec3(.001)),vec3(2.15))*vec3(.93,1.12,1.27)+vec3(.017,.046,.063);
 rgb+=vec3(1.5,1.1,.76)*pow(sunspot,46.)+vec3(8.)*pow(sunspot,3500.);
 return mix(vec3(.68,.86,1.08),rgb,smoothstep(-.05,.29,y));
}`
const sky=new T.Mesh(new T.SphereGeometry(8700,40,24),new T.ShaderMaterial({
 uniforms:{skyPhoto},side:T.BackSide,depthWrite:false,vertexShader:vert,fragmentShader:`varying vec3 vPlace;
`+skyFn+`
void main(){gl_FragColor=vec4(summer(normalize(vPlace)),1.);
#include <tonemapping_fragment>
#include <colorspace_fragment>
}`}))
sky.renderOrder=-2;scene.add(sky)
let ao=new T.TextureLoader().load($('ao').src);ao.flipY=false
// Render a clipped reflection of actual buildings and trees only beside water.
const lakeCamera=new Water(new T.PlaneGeometry(1,1),{textureWidth:lite?400:832,textureHeight:lite?300:560})
lakeCamera.rotation.x=-Math.PI/2;lakeCamera.position.y=.083;lakeCamera.updateMatrixWorld()
const mirror=lakeCamera.material.uniforms, mirrorMix={value:0},lastMirror=new T.Matrix4()
let reflectionAt=-1e4
function reflectWater(t){
 const x=cam.position.x,y=-cam.position.z
 const shore=walk.active&&cam.position.y<11&&(
   (x>-370&&x< -148&&y>642&&y<880)||(x>390&&x<699&&y>351&&y<512)||
   (x>-456&&x<570&&y>196&&y<434&&Math.abs(y-228-.00108*x*x)<48))
 if(!shore){mirrorMix.value=0;return}
 if(mirrorMix.value&&lastMirror.equals(cam.matrixWorld)&&cam.fov===reflectWater.fov)return
 if(mirrorMix.value&&t-reflectionAt<(lite?160:64))return
 reflectionAt=t;lastMirror.copy(cam.matrixWorld);reflectWater.fov=cam.fov
 water.visible=false
 try{lakeCamera.onBeforeRender(render,scene,cam);mirrorMix.value=1}
 finally{water.visible=true}
}
const water=new T.ShaderMaterial({uniforms:{time:clock,quiet,skyPhoto,mirrorMix,mirrorSampler:mirror.mirrorSampler,textureMatrix:mirror.textureMatrix},side:T.DoubleSide,vertexShader:vert,fragmentShader:`
varying vec3 vPlace;uniform float time; uniform float quiet;
uniform sampler2D mirrorSampler;uniform mat4 textureMatrix;uniform float mirrorMix;
`+skyFn+`
void main(){
 vec2 p=vPlace.xz;vec3 eye=normalize(cameraPosition-vPlace);
 float str=(1.-smoothstep(420.,1700.,length(cameraPosition-vPlace)))*(1.-quiet*.4);
 vec2 v=vec2(.075*val(p*.12+vec2(time*.12,0.)),.1*val(p*.38+time*.24));
 vec2 ripple=vec2(val(p*vec2(.48,2.56)+time*.51),val(p*vec2(.8,1.9)-time*.42))-.5;
 vec3 N=normalize(vec3(v.x-.033+ripple.x*.051*str,1.,v.y-.055+ripple.y*.053*str));
 vec3 R=reflect(-eye,N);float F=.054+.55*pow(1.-max(dot(eye,N),0.),3.);
 vec3 skyColor=summer(R);
 float hill=val(R.xz*23.+p*.013)*.11+.013;
 skyColor=mix(vec3(.032,.085,.05)*(1.+turb(R.xz*140.)),skyColor,smoothstep(hill-.025,hill+.036,R.y));
 if(mirrorMix>.5){
   vec4 screen=textureMatrix*vec4(vPlace,1.);
   vec2 uv=screen.xy/max(.001,screen.w);
   float edge=smoothstep(.0,.058,min(min(uv.x,uv.y),min(1.-uv.x,1.-uv.y)));
   vec3 actual=texture2D(mirrorSampler,uv+N.xz*vec2(.052,.14)).rgb;
   skyColor=mix(skyColor,actual,edge);
   F=.14+.68*pow(1.-max(dot(eye,N),0.),2.1);
 }
 vec3 c=mix(mix(vec3(.018,.071,.086),vec3(.06,.179,.156),turb(p*.046)),skyColor,F);
 c+=pow(max(0.,dot(R,normalize(vec3(-.83,1.26,.675)))),270.)*vec3(.97,.91,.76);
 c+=.038*str*ripple.x;gl_FragColor=vec4(c,1.);
 #include <tonemapping_fragment>
 #include <colorspace_fragment>
}`})
function material(m){
 const k=m.name.substring(4)
 m.onBeforeCompile=s=>{
  s.uniforms.occ={value:ao};s.uniforms.rise=cutoff;s.uniforms.skyPhoto=skyPhoto
  s.uniforms.macro={value:textures[({wall:1,road:0,pave:2,grass:4})[k]??1]}
  s.uniforms.clay={value:textures[3]}
  s.vertexShader='varying vec3 vCampus;\n'+s.vertexShader.replace('#include <worldpos_vertex>',`
  #include <worldpos_vertex>
  vec4 wPos=vec4(transformed,1.);
  #ifdef USE_INSTANCING
   wPos=instanceMatrix*wPos;
  #endif
  vCampus=(modelMatrix*wPos).xyz;`)
  let code=''
  if(k=='grass'||k=='pave'||k=='road')code=`
   vec2 mapUV=(vCampus.xz+vec2(2080.,1210.))*vec2(1.25/4096.,1.25/2048.);
   float outside=max(abs(mapUV.x-.5),abs(mapUV.y-.5));
   float contact=mix(texture2D(occ,mapUV).r,1.,smoothstep(.472,.498,outside));
   diffuseColor.rgb*=contact;
   float speck=val(vCampus.xz*6.);
   diffuseColor.rgb*=.934+speck*.125;
   float groundDetail=1.-smoothstep(34.,160.,length(vCampus-cameraPosition));
   vec2 floorUV=mat2(.99899,.04498,-.04498,.99899)*vCampus.xz;
  `
  if(k=='road')code+=`
   vec3 rawRoad=texture2D(macro,floorUV/5.9+.052*val(floorUV*.1)).rgb;
   float stone=dot(rawRoad,vec3(.32,.41,.27));
   float wear=texture2D(macro,floorUV.yx*.088).r;
   speck=mix(speck,stone,groundDetail);
   diffuseColor.rgb*=vec3(.96,.94,.95)*mix(1.,clamp(.96+2.35*(stone-.36)+.75*(wear-.36),.19,1.64),groundDetail);
  `
  if(k=='grass')code+=`
   float patchColor=turb(vCampus.xz*.094);diffuseColor.rgb*=vec3(.89,.949,.96);
   diffuseColor.rgb*=.7+.49*patchColor;
   vec3 turf=texture2D(macro,floorUV/7.3).rgb;
   diffuseColor.rgb*=mix(vec3(1.),.29+turf.g*1.5+vec3(turf.r,turf.g,turf.b)*.32,groundDetail);
   diffuseColor.g+=.009*val(vCampus.xz*.01);
   diffuseColor.rgb*=1.-.14*smoothstep(40.,220.,vCampus.y);
  `
  if(k=='pave')code+=`
   vec2 p=floorUV/2.64;
   speck=texture2D(macro,p).g;
   diffuseColor.rgb*=mix(.97,clamp(.99+2.4*(speck-.46)+.08*(val(floorUV)-.5),.25,1.35),groundDetail);
  `
  if(k=='leaves')code+=`
   vec2 uvLeaf=vCampus.xz+vCampus.y*vec2(.97,.84);
   float leaves=.53*turb(uvLeaf*3.3)+.47*turb(vec2(vCampus.x-vCampus.z,vCampus.y)*4.8);
   float scatter=val(uvLeaf*7.3);
   diffuseColor.rgb*=.33+1.18*leaves+.27*(scatter-.5);
   diffuseColor.r*=.93;
   float edgeLeaf=abs(dot(normalize(vNormal),normalize(vViewPosition)));
   if(edgeLeaf<.54&&leaves+.22*scatter<.80-edgeLeaf*.63)discard;
  `
  if(k=='wall')code+=`
  vec3 wN=abs(inverseTransformDirection(normalize(vNormal),viewMatrix));
  vec2 st=wN.y>.8?vCampus.xz:vec2(wN.x>.72?vCampus.z:vCampus.x,vCampus.y);
  float falloff=1.-smoothstep(42.,135.,length(vCampus-cameraPosition));
  float red=smoothstep(.03,.16,diffuseColor.r-diffuseColor.g)*(1.-smoothstep(.138,.325,diffuseColor.g))*(1.-wN.y);
  vec3 brick=texture2D(clay,st/vec2(1.42,1.12)).rgb;
  float nv=texture2D(macro,st/3.3).g;
  float grit=val(st*12.2);
  float panel=clamp(1.+.86*(nv-.31)+.061*(grit-.5),.53,1.3);
  float patina=clamp(.97+1.18*(brick.g-.311),.56,1.64);
  diffuseColor.rgb*=mix(1.,mix(panel,patina,red),falloff)*mix(vec3(1.),vec3(.84,.95,1.05),red);
  diffuseColor.rgb*=.71+.29*smoothstep(0.,2.7,vCampus.y);
  nv=mix(nv,brick.g,red);`
  s.fragmentShader='varying vec3 vCampus;uniform sampler2D occ;uniform sampler2D macro;uniform sampler2D clay;uniform float rise;\n'+skyFn+'\n'+s.fragmentShader.replace('#include <color_fragment>','#include <color_fragment>\n'+code)
  s.fragmentShader=s.fragmentShader.replace('#include <fog_fragment>',`
    #include <fog_fragment>
    float dd=length(vCampus-cameraPosition);
    float horizon=smoothstep(rise*.66,rise+1450.,dd);
    float edge=max(max((-vCampus.z-880.)/790.,(vCampus.z-140.)/1250.),(abs(vCampus.x+310.)-1450.)/1100.);
    horizon=max(horizon,smoothstep(.0,1.15,edge)*.86);
    gl_FragColor.rgb=mix(gl_FragColor.rgb,vec3(.79,.871,.927),min(1.,horizon));
    float offsite=smoothstep(25.,510.,vCampus.z)*smoothstep(1200.,2250.,rise);
    gl_FragColor.rgb=mix(gl_FragColor.rgb,vec3(.755,.846,.865),offsite*.82);
  `)
  if(k=='wall'||k=='pave'||k=='road')s.fragmentShader=s.fragmentShader.replace('#include <normal_fragment_maps>',`
  #include <normal_fragment_maps>
  normal=normalize(normal+.53*vec3(dFdx(`+(k=='wall'?'nv':'speck')+`),dFdy(`+(k=='wall'?'nv':'speck')+`),.0));`)
  if(k=='leaves')s.fragmentShader=s.fragmentShader.replace('#include <normal_fragment_maps>',`
   #include <normal_fragment_maps>
   normal=normalize(normal+vec3(.33*(leaves-.5),.38*(scatter-.5),.19*(scatter-leaves)));
   `)
  if(k=='glass')s.fragmentShader=s.fragmentShader.replace('#include <opaque_fragment>',`
   vec3 reflected=reflect(normalize(vCampus-cameraPosition),inverseTransformDirection(normal,viewMatrix));
   float F=pow(1.-abs(dot(normal,normalize(vViewPosition))),3.);
   vec2 pane=vec2(vCampus.x+vCampus.z,vCampus.y);
   float room=hash21(floor(pane*vec2(.57,.255)));
   reflected=normalize(reflected+.013*(room-.5));
   float crown=.05+.15*turb(reflected.xz*18.+vCampus.xz*.012)-min(.27,vCampus.y*.009);
   vec3 env=mix(vec3(.022,.05,.033)+.04*val(reflected.xz*125.),summer(reflected),smoothstep(crown-.022,crown+.012,reflected.y));
   outgoingLight=outgoingLight*(.49+.4*room)+env*(.19+.39*F)*(.77+.32*room);
   #include <opaque_fragment>`)
 }
 m.customProgramCacheKey=()=>k
}
const scenes=[
 ['校园全景','青岛校区',-342,310,10, -133,-1516,1550,-1],
 ['学校正门','从前湾港路进入校园，沿中轴线望向图书信息中心。',-23,4,8.6,-18,-97,29,17],
 ['泰山广场','中轴线上的六尊龙柱与思源双鼎。',-14,164,3,-57,-7,116,14],
 ['J1 主教学楼','弧形楼翼沿墨水河展开，中央架空门廊连通南北。',-8,303,15,60,117,93,36],
 ['图书信息中心','校园中轴线上的图书馆，主楼高约 70 米。',-2,430,26,91,254,89,75],
 ['砚湖','从湖畔俯瞰生活区与沿岸步道。',-251,749,1,-129,588,131,5],
 ['笔架山','从乾惕亭俯瞰山脚的半亩塘和高地操场。',-884,234,78,-589,-64,248,118],
 ['工程实训大楼','西侧科创园区的实训地标，主楼屋面高约 94 米。',-1536,437,39,-1404,237,108,99],
 ['若水园','教学区东侧的湿地、岛屿与步道。',552,428,2,707,294,133,6],
 ['风雨操场','田径、足球、篮球等体育场地毗邻学生公寓。',266,667,2,413,438,191,20],
 ['太和钟楼','从钟楼广场望向西侧学生生活区。',-373,608,8,-295,539,52,23],
 ['高地操场','依笔架山东麓而建的运动场。',-620,439,16,-456,255,167,32],
 ['半亩塘','笔架山下的水塘与观书亭。',-718,335,19,-631,263,74,30],
 ['墨水河','沿河岸观赏弧形主楼与泰山广场。',-52,233,3,-170,173,57,4],
 ['东门体育场','东部教学区旁的运动场地。',596,226,4,743,15,169,19],
 ['生活区','食堂、学生公寓与大学生活动中心。',7,706,5,145,481,222,26],
 ['励志坊','主教学楼东侧的人文景观。',261,418,4,266,388,12,12],
 ['名人园','主教学楼西侧的绿地与雕像步道。',-309,440,2,-298,412,29,8],
 ['梧桐大道','林荫路贯穿教学区与生活区。',-211,158,3,-214,60,20,8],
 ['科创园区','从西侧鸟瞰科技园和实训大楼。',-1474,310,14,-1753,-130,363,20],
 ['全域俯视','青岛校区及科创园',-310,376,0,-329,269,2390,0],
 ['校园中轴','从南门经泰山广场、主教学楼到图书信息中心。',-35,330,8,76,-578,483,0]
]
let active=0,markers=true,fly=null,ready=false,dirty=true,touring=false,lastTour=0,raf=0
const dots=[]
function cameraShot(i){
 let [n,sub,x,y,z,dx,dy,dz]=scenes[i]
 const target=V(x,y,z),position=V(dx,dy,dz)
 const ratio=innerWidth/innerHeight
 if(ratio<.92&&i===0){
  target.set(-284,5,-407)
  position.set(2355,2180,172)
  return [target,position.sub(target).multiplyScalar(Math.max(.91,.519/ratio)).add(target)]
 }
 if(ratio<.92&&i===20){
  target.set(-336,0,-356)
  position.set(-130,4220,-355)
  return [target,position.sub(target).multiplyScalar(Math.max(1,.455/ratio)).add(target)]
 }
 const factor=Math.max(1,(i===20?1.73:i===0?1.67:i===21?.98:1.21)/ratio)
 return [target,position.sub(target).multiplyScalar(factor).add(target)]
}
function adjust(){
 if(walk?.active)return
 const r=cam.position.distanceTo(controls.target)
 const size=Math.min(1650,Math.max(85,r*.94))
 shadows(controls.target,size)
 scene.fog.density=Math.min(.000144,.253/r);cutoff.value=Math.max(740,r*1.32)
 cam.near=Math.max(.37,Math.min(7,r*.0027));cam.updateProjectionMatrix()
 dirty=true
}
function go(i,jump=false,auto=false){
 if(walk?.active){if(i===0||i===20)walk.exit(i);else walk.start(i);return}
 $('walk').dataset.place=i
 if(!auto)stopTour();controls.enableDamping=false;controls.update();controls.enableDamping=true
 active=i
 let [target,position]=cameraShot(i)
 if(jump){cam.position.copy(position);controls.target.copy(target);controls.update();adjust()}
 else{
  const d=cam.position.distanceTo(position)
  fly={t:performance.now(),duration:Math.min(2250,950+d*.6),a:controls.target.clone(),b:cam.position.clone(),target,position,arc:Math.min(386,d*.24)}
  controls.enabled=false
 }
 $('name').textContent=scenes[i][0]
 $('detail').textContent=scenes[i][1]
 $('detailCard').hidden=i===0||i===20
 for(const e of document.querySelectorAll('[data-i]'))e.classList.toggle('on',Number(e.dataset.i)===i)
 $('places').hidden=true;$('menu').setAttribute('aria-expanded','false')
 dirty=true
}
function stopTour(){touring=false;$('tour').classList.remove('on');$('tour').title='自动导览';$('tour').setAttribute('aria-label','自动导览');$('playicon').setAttribute('href','#play')}
let tourIndex=0
$('tour').onclick=()=>{
 if(touring){interrupt();adjust();return}
 touring=true;tourIndex=0;lastTour=0
 $('tour').classList.add('on');$('tour').title='暂停导览';$('tour').setAttribute('aria-label','暂停导览');$('playicon').setAttribute('href','#pause')
}
for(let i=1;i<20;i++){
 let [name,sub,x,y,z,u,v,w,h]=scenes[i]
 const b=document.createElement('button');b.textContent=name;b.dataset.i=i;b.onclick=()=>go(i);$('list').appendChild(b)
 const el=document.createElement('button')
 el.className='pin';el.textContent=name;el.dataset.i=i;el.onclick=()=>go(i);$('pins').appendChild(el)
 dots.push({el,p:V(x,y,h),i})
}
for(let el of document.querySelectorAll('[data-i]'))el.onclick=()=>go(+el.dataset.i)
$('menu').onclick=()=>{$('places').hidden=!$('places').hidden;$('menu').setAttribute('aria-expanded',!$('places').hidden)}
$('close').onclick=()=>{$('places').hidden=true;$('chooser').setAttribute('aria-expanded','false');$('menu').setAttribute('aria-expanded','false')}
$('clear').onclick=()=>go(0)
$('tags').onclick=()=>{markers=!markers;$('tags').classList.toggle('on',markers);dirty=true}
$('compass').onclick=()=>{const dp=cam.position.clone().sub(controls.target);stopTour();fly={t:performance.now(),a:controls.target.clone(),b:cam.position.clone(),target:controls.target.clone(),position:controls.target.clone().add(V(-.237*Math.hypot(dp.x,dp.z),-.971*Math.hypot(dp.x,dp.z),dp.y)),arc:0,duration:900};controls.enabled=false}
$('plus').onclick=()=>zoom(.77);$('minus').onclick=()=>zoom(1.31)
function zoom(f){interrupt();cam.position.sub(controls.target).multiplyScalar(f).add(controls.target);controls.update();adjust()}
$('full').onclick=()=>{if(!document.fullscreenElement)document.documentElement.requestFullscreen?.();else document.exitFullscreen()}
$('info').onclick=()=>$('about').showModal()
$('dismiss').onclick=()=>$('about').close()
function interrupt(){
 if(walk?.active)return
 stopTour();fly=null;controls.enabled=true
 $('places').hidden=true;$('menu').setAttribute('aria-expanded','false')
 dirty=true
}
$('cv').addEventListener('pointerdown',interrupt,true);$('cv').addEventListener('wheel',interrupt,{capture:true,passive:true})
controls.addEventListener('change',()=>{dirty=true})
let zoomTick
controls.addEventListener('end',()=>{clearTimeout(zoomTick);zoomTick=setTimeout(adjust,320)})
addEventListener('keydown',e=>{if($('about').open||walk?.active)return
 if(e.key==='Escape')interrupt()
 if(e.key==='Home'||e.key==='0')go(0)
 if(e.key==='+'||e.key==='=')zoom(.77)
 if(e.key==='-')zoom(1.31)
})
addEventListener('resize',()=>{
 const prev=cam.aspect;cam.aspect=innerWidth/innerHeight;cam.updateProjectionMatrix();render.setSize(innerWidth,innerHeight);dirty=true
 if(walk?.active){walk.lens();return}
 if((prev<.92)!=(cam.aspect<.92)){interrupt();go(active,true)}else adjust()
})
const temp=new T.Vector3()
function pins(){
 const r=cam.position.distanceTo(controls.target),used=[]
 $('needle').style.transform='rotate('+(controls.getAzimuthalAngle()+.239)*57.296+'deg)'
 const order=[4,1,5,7,6,8,9,2,11,15,14,10,3,12,16,17,18,13,19]
 for(const ix of order){
  const {el,p,i}=dots[ix-1];temp.copy(p).project(cam)
  const x=(1+temp.x)*innerWidth/2,y=(1-temp.y)*innerHeight/2
  let show=markers&&i!==active&&temp.z<1&&temp.z>0&&x>64&&x<innerWidth-72&&y>123&&y<innerHeight-89
  if(x>innerWidth-146&&Math.abs(y-innerHeight/2-34)<160)show=false
  if(active!==0&&active!==20&&x<388&&y>innerHeight-226)show=false
  if(innerWidth<620&&y<182&&x>innerWidth-202)show=false
  if(r>850&&![4,1,5,6,7,8,9,11,14].includes(i))show=false
  if(r<425&&p.distanceTo(controls.target)>r*1.1)show=false
  if(used.some(([X,Y])=>Math.abs(x-X)<123&&Math.abs(y-Y)<61))show=false
  el.hidden=!show
  if(show){el.style.transform='translate('+Math.round(x)+'px,'+Math.round(y)+'px) translate(-50%,-100%)';used.push([x,y])}
 }
}
const vegetation=[]
function lod(){
 const far=lite&&cam.position.distanceTo(controls.target)>1220
 for(const q of vegetation)q.mesh.geometry=far?q.low:q.high
}
function terrainClearance(x,y){
 const shape=a=>{const t=T.MathUtils.clamp(a,0,1);return t*t*(3-2*t)}
 return 111*shape(1-.87*Math.hypot((x+897)/203,(y-234)/213))+46*shape(1-Math.hypot((x+1066)/144,(y-257)/194))+19*shape(1-Math.hypot((x+1223)/118,(y-226)/124))+15*shape((-x-488)/74)*shape((x+815)/101)*shape((y-232)/95)*shape((642-y)/108)
}
let last=0,count=0,avg=0
function animate(t){
 requestAnimationFrame(animate)
 if(!ready||document.hidden)return
 if(walk.active)walk.frame(t)
 else{
 if(touring&&(!lastTour||t-lastTour>6400)){
  const seq=[21,1,2,3,4,5,8,9,6,7,0]
  go(seq[tourIndex],false,true);lastTour=t;tourIndex=(tourIndex+1)%seq.length
  if(tourIndex===0)stopTour()
 }
 if(fly){
  let f=Math.min(1,(t-fly.t)/fly.duration);f=f*f*(3-2*f)
  controls.target.lerpVectors(fly.a,fly.target,f)
  cam.position.lerpVectors(fly.b,fly.position,f);cam.position.y+=4*f*(1-f)*fly.arc
  if(f>=1){fly=null;controls.enabled=true;adjust()}
  dirty=true
 }
 controls.target.x=T.MathUtils.clamp(controls.target.x,-1880,1200)
 controls.target.z=T.MathUtils.clamp(controls.target.z,-1050,450)
 controls.target.y=T.MathUtils.clamp(controls.target.y,0,145)
 controls.update()
 }
 if(!dirty&&t-last<(cam.position.distanceTo(controls.target)>720?240:50))return
 if(dirty&&last&&t-last<150){avg+=t-last;count++}
 if(count===50&&avg/count>39&&!lite){lite=true;quiet.value=1;render.setPixelRatio(.92);render.setSize(innerWidth,innerHeight)}
 if(!walk.active&&cam.position.y<145)cam.position.y=Math.max(cam.position.y,terrainClearance(cam.position.x,-cam.position.z)+2.2)
 lod()
 foliage(cam,walk.active,lite)
 last=t;sky.position.copy(cam.position);clock.value=t*.001
 cam.updateMatrixWorld();if(!walk.active)pins()
 reflectWater(t)
 render.render(scene,cam)
 if(!$('loading').hidden){$('loading').hidden=true;document.body.classList.add('ready')}
 dirty=false
}
async function start(){
 go(0,true)
 await Promise.all([...document.images].map(img=>img.decode()))
 let raw=atob($('model').textContent.trim())
 const a=new Uint8Array(raw.length)
 for(let i=0;i<a.length;i++)a[i]=raw.charCodeAt(i)
 raw=null;$('model').remove()
 $('status').textContent='正在载入校园模型'
 let bin=await new Response(new Blob([a]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()
 let gltf=await new GLTFLoader().parseAsync(bin,'')
 const materials=new Set()
 gltf.scene.traverse(o=>{
  if(o.isMesh){
   if(o.isInstancedMesh&&/^SM_tree[0-4]_/.test(o.name)){
    const low=new T.IcosahedronGeometry(1,0).scale(4.28,5,4.28).translate(0,6.3,0)
    const rgb=[],ps=low.attributes.position
    const leaf=new T.Color([0x618339,0x708e3d,0x54773e,0x829645,0x476d40][Number(o.name[7])])
    for(let v=0;v<ps.count;v++)rgb.push(...leaf.clone().multiplyScalar(.5+ps.getY(v)*.078).toArray())
    low.setAttribute('color',new T.Float32BufferAttribute(rgb,3))
    vegetation.push({mesh:o,high:o.geometry,low})
   }
   const m=o.material
   if(m.name==='MAT_water')o.material=water
   else if(!materials.has(m)){material(m);materials.add(m)}
   o.castShadow= !['MAT_water','MAT_grass','MAT_pave','MAT_road'].includes(m.name)
   o.receiveShadow=true
  }
 })
 scene.add(gltf.scene)
 foliage=createFoliage(scene,gltf.scene,lite)
 walk=createWalk({cam,model:gltf.scene,scenes,redraw:()=>{dirty=true},enter:()=>{
   clearTimeout(zoomTick);stopTour();fly=null;controls.enabled=false
   scene.fog.density=.00132;cutoff.value=690
   $('detailCard').hidden=true
 },leave:i=>{
   controls.enabled=true;controls.enableDamping=false;controls.update();controls.enableDamping=true
   go(i,true);dirty=true
 },shade:(x,y,z)=>{shadows(V(x,y,z),108);sun.shadow.normalBias=.055}})
 const fromHash=()=>{let m=location.hash.match(/^#walk(?:-(\d+))?$/);if(m)walk.start(Number(m[1])||1)}
 fromHash();addEventListener('hashchange',fromHash)
 $('status').textContent='正在生成日照与阴影'
 ready=true;requestAnimationFrame(animate)
}
start().catch(e=>{$('status').textContent='加载失败 · '+e.message;console.error(e)})
