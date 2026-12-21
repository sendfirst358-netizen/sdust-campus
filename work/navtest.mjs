/** Run from work with node navtest.mjs. Uses the built model, no GPU required. */
import {readFileSync} from 'node:fs'
import {strict as assert} from 'node:assert'
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
import {createNav} from './nav.js'
const gltf=await new GLTFLoader().parseAsync(Uint8Array.from(readFileSync('../outputs/SDUST.glb')).buffer,'')
console.time('walkable surface')
const {ground,canWalk}=createNav(gltf.scene)
console.timeEnd('walkable surface')
const landings=JSON.parse(readFileSync('walk.js','utf8').match(/const landings\s*=\s*(\[[^;]*?\n\])/)[1])
// Match the landing adjustment used by the interactive map.
function locate(x,y){
 if(canWalk(x,y))return [x,y]
 for(let r=.5;r<=24;r+=.5)for(let i=0;i<32;i++){
   const a=x+r*Math.sin(i*.19634954),b=y+r*Math.cos(i*.19634954)
   if(canWalk(a,b))return [a,b]
 }
}
const starts=landings.map((p,i)=>{
 if(!p)return null
 const [x,y]=p,point=locate(x,y)
 assert(point,'blocked landing '+i)
 if(point[0]!==x||point[1]!==y)console.log('adjusted landing',i,point)
 return point
})
for(const [x,y] of [[-8,440],[-1535,438],[87,292],[-241,751],[552,427],[-704,332],[-2000,0]])assert(!canWalk(x,y),'missing obstacle '+[x,y])
assert(ground(-864,204)>90)
assert(ground(-619,390)>15)
assert(ground(-16,228)>.49)
const site=JSON.parse(readFileSync('site.json','utf8'))
for(const [x,y,w,d,mode] of site.blocks) {
 if(mode!=='ring')assert(!canWalk(x,y),'accessible building '+[x,y])
}
for(const [x,y,w,d,kind] of site.sports)assert.equal(canWalk(x,y),kind!=='gym','sports '+[x,y])
let samples=0,distance=0
function trace([x,y],[u,v]){
 const length=Math.hypot(u-x,v-y),steps=Math.ceil(length/.14)
 distance+=length
 let previous=ground(x,y)
 for(let i=0;i<=steps;i++){
  const a=x+(u-x)*i/steps,b=y+(v-y)*i/steps
  assert(canWalk(a,b,previous),'blocked path at '+[a,b]+' ground '+ground(a,b)+' from '+previous)
  previous=ground(a,b)
  samples++
 }
}
function route(points){
 for(let i=1;i<points.length;i++)trace(points[i-1],points[i])
}
// Gate, plaza, river footbridge, J1 underpass, library forecourt and upper landing.
const {axis}=await import('./walk.js')
assert.deepEqual(axis[0],starts[1])
route(axis)
console.log('One-way campus axis',distance.toFixed(1),'m')
route([...axis].reverse())
const heights=new Set()
for(let y=388;y<=404.1;y+=.05)heights.add(ground(-4.5,y).toFixed(2))
assert(heights.size>=28,'missing library steps: '+heights.size+' levels')
assert(ground(-4.5,404)>5)
assert(!canWalk(-4.5,406),'library door')
console.log('Library steps',heights.size-1,'landing',ground(-4.5,404).toFixed(2),'m')
trace([-298,716],[-234,778])
trace([-866,203],[-862.5,219])
trace([-1536,390],[-1536,416])
console.log('Navigation OK:',starts.filter(Boolean).length,'landings,',samples,'samples,',site.blocks.length,'building groups,',site.sports.length,'sports facilities')
// Exercise the exact animation loop against the exported triangles, using a
// simulated clock and minimal DOM stand-ins instead of rendering every frame.
const {PerspectiveCamera}=await import('three')
const {createWalk}=await import('./walk.js')
const noop=()=>{},dom=new Map()
const ctx=new Proxy({},{get:()=>noop})
function el(id){
 if(!dom.has(id))dom.set(id,{style:{},classList:{add:noop,remove:noop},addEventListener:noop,
   setAttribute:noop,getContext:()=>ctx,width:300,height:300})
 return dom.get(id)
}
globalThis.document={getElementById:el,querySelectorAll:()=>[],body:el('body'),addEventListener:noop}
globalThis.matchMedia=()=>({matches:true})
globalThis.addEventListener=noop
const cam=new PerspectiveCamera(61,1.6)
const walk=createWalk({cam,model:gltf.scene,scenes:landings.map(p=>p?['','',p[2],p[3]]:null),
                      enter:noop,leave:noop,shade:noop,redraw:noop})
for(const fps of [30,60]){
 el('axisWalk').onclick()
 for(let i=1;i<=fps*224;i++)walk.frame(i*1000/fps)
 console.log('Result',cam.position.toArray(),el('walkMessage').textContent,el('walked').textContent)
 assert(Math.hypot(cam.position.x+4.5,cam.position.z+404)<.03)
 assert(Math.abs(cam.position.y-7.025)<.03)
 assert.equal(el('axisWalk').textContent,'走中轴')
 console.log('Walk controller reached landing at',fps,'fps,',cam.position.toArray())
}
walk.exit(0)
