import * as T from 'three'
import {createNav} from './nav.js'

// Local XY (metres east and north on the rotated map), initial sight line, pitch (degrees).
const landings=[
 null,[-25,-45,-22.8,2,7],[-16.5,131,-14,185,7],[-16,220,-8.6,294,11],
 [-6.1,349.5,-2.3,434,23],[-298,716,-234,778,0],[-864,204,-862,221,16],
 [-1545,387,-1536,437,29],[535,403,536,425,0],[303,632,214,670,4],
 [-364,581,-373,608,12],[-580,419,-619,514,4],[-748,304,-720,335,2],
 [-16,229,-64,236,2],[624,211,547,248,3],[7,677,11,726,6],[260,397,261,418,8],
 [-309,422,-310,462,3],[-210,136,-209,191,4],[-1482,273,-1536,437,10],null,[-22,42,-8,307,4]
]
const $=id=>document.getElementById(id), rad=Math.PI/180, clamp=T.MathUtils.clamp
// A continuous, collision-checked route, shared with navtest.mjs.
export const axis=[[-25,-45],[-22,40],[-16.5,131],[-16,220],[-16,245],[-9,289],[-5,343],[-6.1,349.5],[-4.5,404]]
export function createWalk({cam,model,scenes,enter,leave,shade,redraw}){
 const cv=$('cv'), pad=$('stick'),nub=$('nub'),small=$('radar'),big=$('atlas'),navdlg=$('walkAtlas')
 const keys=new Set(), eye=1.66, prefersStill=matchMedia('(prefers-reduced-motion:reduce)').matches
 let nav,active=false,x=0,y=0,z=0,yaw=0,pitch=0,selected=1,vx=0,vy=0,autoRun=false,trip=0,last=0
 let step=0,following=false,freeLook=false
 function follow(run,stage=step){
   following=run;step=stage
   $('axisWalk').textContent=run?'暂停':stage?'继续':'走中轴'
   $('axisWalk').setAttribute('aria-pressed',run)
 }
 $('axisWalk').onclick=()=>{
   if(!step){
     start(1);atLandmark=false;freeLook=false
     follow(true,1);$('walkTips').hidden=true
     notify('沿中轴走向图书馆，随时可手动接管')
   }else follow(!following)
 }
 function advance(dt,fast){
   let remain=dt*(fast?5.4:2.05)
   while(remain>.00001&&step<axis.length){
     const dx=axis[step][0]-x,dy=axis[step][1]-y,d=Math.hypot(dx,dy)
     if(d<.00001){step++;continue}
     const part=Math.min(d,remain,.12)
     if(!move(dx*part/d,dy*part/d)){follow(false,0);notify('前方无法通行，请手动绕行');return}
     remain-=part
   }
   if(!freeLook){
     const targetYaw=Math.atan2(-3-x,435-y),targetPitch=rad*(y<0?7:y<99?2:y<259?7:y<302?3:y<374?15:6)
     const alpha=1-Math.exp(-dt*1.75)
     yaw+=Math.atan2(Math.sin(targetYaw-yaw),Math.cos(targetYaw-yaw))*alpha
     pitch+=(targetPitch-pitch)*alpha
   }
   if(step>=axis.length){follow(false,0);notify('已到达图书馆入口')}
   redraw()
 }
 let sx,sy,stickId=null,look=null,hintTimer,msgTimer,px=0,py=0,previousNear=0,prevText='',fov=0,atLandmark=false
 function resetInput(){
   vx=vy=0;keys.clear();look=null;stickId=null;nub.style.transform=''
   if(following)follow(false)
 }
 function release(){if(document.pointerLockElement===cv)document.exitPointerLock()}
 function notify(msg){
   $('walkMessage').textContent=msg;clearTimeout(msgTimer)
   msgTimer=setTimeout(()=>$('walkMessage').textContent='',2400)
 }
 function locate(a,b,maxR){
   if(nav.canWalk(a,b))return [a,b]
   for(let r=.5;r<=maxR;r+=.5)for(let j=0;j<32;j++){
     const u=a+r*Math.sin(j*.19634954),v=b+r*Math.cos(j*.19634954)
     if(nav.canWalk(u,v))return [u,v]
   }
   return null
 }
 function start(i=1,point=null){
   if(!landings[i])i=1
   if(!nav)nav=createNav(model)
   const [a,b,c,d,tilt]=landings[i]
   const to=point?locate(...point,4):locate(a,b,24)
   if(!to){notify('这里无法落脚，请选择空地');return false}
   const first=!active
   if(first){enter();active=true;document.body.classList.add('walking')}
   resetInput();follow(false,0);clearTimeout(msgTimer);$('walkMessage').textContent=''
   selected=i;[x,y]=to;z=nav.ground(x,y)
   px=x;py=y;atLandmark=!point
   yaw=point?yaw:Math.atan2(c-x,d-y);pitch=point?0:tilt*rad
   if(navdlg.open)navdlg.close()
   $('places').hidden=true;$('chooser').setAttribute('aria-expanded','false')
   previousNear=0;trip=0;last=0;sx=sy=Infinity
   cam.position.set(x,z+eye,-y);cam.near=.09;cam.far=11800;fov=0;lens()
   if(first){
     $('walkTips').hidden=false;clearTimeout(hintTimer)
     hintTimer=setTimeout(()=>$('walkTips').hidden=true,9200)
   }
   for(const el of document.querySelectorAll('#list button'))el.classList.toggle('on',!point&&+el.dataset.i===i)
   redraw();return true
 }
 function exit(i){
    if(!active)return
    active=false;resetInput();follow(false,0);release();document.body.classList.remove('walking')
    $('places').hidden=true;clearTimeout(hintTimer);clearTimeout(msgTimer)
    if(navdlg.open)navdlg.close()
    cam.fov=42;cam.updateProjectionMatrix()
    leave(i??(previousNear||selected))
 }
 function lens(){cam.fov=clamp((cam.aspect<.95?76:selected===4||selected===7?68:61)+fov,34,85);cam.updateProjectionMatrix();redraw()}
 function sprint(){autoRun=!autoRun;$('jog').setAttribute('aria-pressed',autoRun);$('jogLabel').textContent=autoRun?'快跑中':'快跑'}
 $('walk').onclick=()=>start(+$('walk').dataset.place||1)
 $('leaveWalk').onclick=()=>exit(0)
 $('jog').onclick=sprint
 $('chooser').onclick=()=>{resetInput();$('places').hidden=!$('places').hidden;$('chooser').setAttribute('aria-expanded',!$('places').hidden)}
 $('walkHelp').onclick=()=>{resetInput();$('about').showModal()}
 $('radarButton').onclick=()=>mapOpen()
 $('atlasClose').onclick=()=>navdlg.close()
 function mapOpen(){
    resetInput();release();$('places').hidden=true
    navdlg.showModal();draw(big,true)
    const box=big.parentElement
    box.scrollLeft=(x+1840)/2960*big.clientWidth-box.clientWidth/2
    box.scrollTop=(1030-y)/1200*big.clientHeight-box.clientHeight/2
    $('atlasHint').textContent=box.scrollWidth>box.clientWidth?'滑动地图，点选地标或道路前往':'点选地标、道路或空地，在此处继续步行'
 }
 function turn(dx,dy){
    if(step)freeLook=true
    const s=cam.fov*rad/Math.max(300,innerHeight)
    yaw+=dx*s*1.4;pitch=clamp(pitch-dy*s*1.45,-1.42,1.42)
    redraw()
 }
 cv.addEventListener('pointerdown',e=>{
   if(!active||document.pointerLockElement===cv||look||e.button!==0)return
   $('places').hidden=true;$('chooser').setAttribute('aria-expanded','false')
   cv.setPointerCapture(e.pointerId)
   look={id:e.pointerId,x:e.clientX,y:e.clientY}
 })
 cv.addEventListener('pointermove',e=>{
   if(!active||!look||look.id!==e.pointerId||document.pointerLockElement===cv)return
   turn(e.clientX-look.x,e.clientY-look.y);look.x=e.clientX;look.y=e.clientY
 })
 cv.addEventListener('lostpointercapture',e=>{if(look?.id===e.pointerId)look=null})
 cv.addEventListener('wheel',e=>{if(active){fov=clamp(fov+Math.sign(e.deltaY)*3,-25,9);lens()}},{passive:true})
 cv.addEventListener('dblclick',e=>{
   if(active&&cv.requestPointerLock&&e.pointerType!=='touch'&&matchMedia('(pointer:fine)').matches){
     try{cv.requestPointerLock()?.catch(()=>notify('按住画面拖动即可转头'))}catch{}
   }
 })
 document.addEventListener('pointerlockchange',()=>{
   if(!active)return
   resetInput()
   if(document.pointerLockElement===cv)notify('移动鼠标转头，按 Esc 释放鼠标')
 })
 document.addEventListener('mousemove',e=>{if(active&&document.pointerLockElement===cv)turn(e.movementX,e.movementY)})
 function stick(e){
    const b=pad.getBoundingClientRect(),dx=e.clientX-(b.left+b.width/2),dy=e.clientY-(b.top+b.height/2)
    const r=b.width*.315,d=Math.max(Math.hypot(dx,dy),r)
    vx=dx/d;vy=-dy/d
    nub.style.transform='translate('+vx*r+'px,'+(-vy*r)+'px)'
    redraw()
 }
 pad.addEventListener('pointerdown',e=>{
    if(stickId!==null||!active)return
    stickId=e.pointerId;pad.setPointerCapture(stickId);stick(e)
 })
 pad.addEventListener('pointermove',e=>{if(stickId===e.pointerId)stick(e)})
 pad.addEventListener('lostpointercapture',e=>{if(stickId===e.pointerId){vx=vy=0;stickId=null;nub.style.transform=''}})
 const actionKeys=['KeyW','KeyA','KeyS','KeyD','ArrowLeft','ArrowRight','ArrowUp','ArrowDown','ShiftLeft','ShiftRight','KeyQ','KeyE','KeyM','KeyR','KeyF','Home','Digit0','Escape']
 addEventListener('keydown',e=>{
    if(e.altKey||e.ctrlKey||e.metaKey||$('about').open||!actionKeys.includes(e.code))return
    if(!active){if(!e.repeat&&e.code==='KeyF')$('walk').click();return}
    if(navdlg.open){if(e.code==='KeyM')navdlg.close();return}
    e.preventDefault()
    if(e.repeat)return
    if(e.code==='Escape'&&!$('places').hidden){$('places').hidden=true;return}
    if(e.code==='Escape'||e.code==='KeyF'){exit();return}
    if(e.code==='Home'||e.code==='Digit0'){exit(0);return}
    if(e.code==='KeyM'){mapOpen();return}
    if(e.code==='KeyR'){start(selected);return}
    keys.add(e.code);redraw()
 })
 addEventListener('keyup',e=>keys.delete(e.code))
 addEventListener('blur',resetInput)
 document.addEventListener('visibilitychange',()=>{resetInput();last=0})
 big.addEventListener('click',e=>{
    let b=big.getBoundingClientRect()
    const tx=(e.clientX-b.left)/b.width*2960-1840,ty=1030-(e.clientY-b.top)/b.height*1200
    for(const i of mapLabels){
      const [label,,a,b]=scenes[i]
      if(Math.abs(tx-a)<label.length*17+4&&Math.abs(ty-b)<21){start(i);return}
    }
    if(!start(selected,[tx,ty]))$('atlasHint').textContent='落点在水面、建筑或漫游范围外，请另选空地'
    else $('atlasHint').textContent='点选道路或空地，在此处继续步行'
 })
 const mapLabels=[1,2,3,4,5,6,7,8,9,10,11,14,15,18,19]
 function draw(canvas,whole=false){
    const c=canvas.getContext('2d'),w=canvas.width,h=canvas.height
    c.fillStyle='#b4ceb5';c.fillRect(0,0,w,h)
    const s=whole?w/2960:w/196, u=whole?(x+1840)*s:w/2,v=whole?(1030-y)*s:h/2
    if(whole)c.drawImage($('streetplan'),0,0,w,h)
    else c.drawImage($('streetplan'),x+1840-98,1030-y-98,196,196,0,0,w,h)
    c.save();c.translate(u,v);c.rotate(yaw)
    const r=whole?12:18
    c.beginPath();c.moveTo(0,0);c.arc(0,0,6*r,-2.22,-.92);c.fillStyle='#006c8e38';c.fill()
    c.beginPath();c.moveTo(0,-r);c.lineTo(r*.72,r*.82);c.lineTo(0,r*.52);c.lineTo(-r*.72,r*.82);c.closePath()
    c.strokeStyle='#fff';c.lineWidth=6;c.lineJoin='round';c.stroke();c.fillStyle='#075473';c.fill();c.restore()
    if(whole){
      c.font='bold 17px Microsoft Yahei';c.textAlign='center';c.lineWidth=5;c.lineJoin='round';c.fillStyle='#153e4a';c.strokeStyle='#fffffff2'
      for(const n of mapLabels){
        const [name,,a,b]=scenes[n]
        const X=(a+1840)*s,Y=(1030-b)*s
        c.strokeText(name,X,Y);c.fillText(name,X,Y)
      }
    }
 }
 function closest(){
    let min=1e6,n=1
    if(atLandmark){
       const [,,a,b]=scenes[selected], d=Math.hypot(a-x,b-y)
       if(Math.hypot(x-px,y-py)<15||d<Math.hypot(a-px,b-py)+4)return [selected,d]
       atLandmark=false
    }
    for(let i=1;i<=19;i++){
      const [,,cx,cy]=scenes[i],d=Math.hypot(cx-x,cy-y)
      if(d<min){n=i; min=d}
    }
    return [n,min]
 }
 function move(du,dv){
    if(!nav.canWalk(x+du,y+dv,z))return false
    x+=du;y+=dv;z=nav.ground(x,y);trip+=Math.hypot(du,dv);return true
 }
 let blockedAt=0,prevMapX,prevMapY,prevYaw
 function frame(t){
   let dt=last?Math.max(0,Math.min((t-last)/1000,.1)):0;last=t
   const down=k=>+keys.has(k)
   let side=vx+down('KeyD')-down('KeyA'),fwd=vy+down('KeyW')-down('KeyS')+down('ArrowUp')-down('ArrowDown')
   const rotating=down('ArrowRight')-down('ArrowLeft'),tilting=down('KeyE')-down('KeyQ')
   if(rotating||tilting){if(step)freeLook=true;yaw+=rotating*dt*1.68;pitch=clamp(pitch+tilting*dt*1.18,-1.42,1.42);redraw()}
   const len=Math.hypot(side,fwd),fast=autoRun||down('ShiftLeft')||down('ShiftRight')
   if(step&&len>.055)follow(false,0)
   if(following)advance(dt,fast)
   else if(len>.055&&dt>0){
     const speed=(fast?5.4:1.58)*dt/Math.max(len,1),steps=Math.ceil(speed*Math.max(len,1)/.14)
     const dx=(Math.sin(yaw)*fwd+Math.cos(yaw)*side)*speed/steps
     const dy=(Math.cos(yaw)*fwd-Math.sin(yaw)*side)*speed/steps
     let before=trip
     for(let i=0;i<steps;i++){
       if(!move(dx,dy)){
         if(Math.abs(dx)>.0001)move(dx,0)
         if(Math.abs(dy)>.0001)move(0,dy)
       }
     }
     if(trip-before<speed*.08&&t>blockedAt+2800){notify('前方无法通行，请沿路绕行');blockedAt=t}
     redraw()
   }
   const targetZ=z+eye+((len>.055||following)&&!prefersStill ? .017*Math.sin(trip*8.1) : 0)
   if(Math.abs(targetZ-cam.position.y)>.0004)redraw()
   cam.position.set(x,T.MathUtils.lerp(cam.position.y,targetZ,1-Math.exp(-dt*16)),-y)
   cam.rotation.set(pitch,-yaw,0,'YXZ')
   if(Math.hypot(sx-x,sy-y)>31){sx=x;sy=y;shade(x,y,z);redraw()}
   if(x!==prevMapX||y!==prevMapY||yaw!==prevYaw||!previousNear){
      const [near,dist]=closest()
      previousNear=near
      const text=scenes[near][0]+'  ·  '+Math.round(dist)+' m'
      if(prevText!==text){$('nearby').textContent=prevText=text}
      $('walked').textContent=Math.floor(trip)+' m'
      draw(small);prevMapX=x;prevMapY=y;prevYaw=yaw
   }
 }
 return {get active(){return active},start,exit,frame,lens}
}
