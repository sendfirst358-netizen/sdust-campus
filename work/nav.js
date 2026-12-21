// Outdoor walking surface. Input is the unscaled Three.js scene from GLTFLoader.
// Queries use metres in Blender's map plane (x, y); Three's world x, y, z = x, h, -y.
export function createNav(root) {
  const x0=-1770, x1=1150, y0=-246, y1=964, cell=16
  const nx=Math.ceil((x1-x0)/cell), ny=Math.ceil((y1-y0)/cell)
  const tiles=new Array(nx*ny), radius=.31
  const ix=x=>Math.floor((x-x0)/cell), iy=y=>Math.floor((y-y0)/cell)
  function insert(kind,obj,left,bottom,right,top) {
    const i0=Math.max(0,ix(left)), i1=Math.min(nx-1,ix(right))
    const j0=Math.max(0,iy(bottom)), j1=Math.min(ny-1,iy(top))
    for (let j=j0; j<=j1; j++) for(let i=i0;i<=i1;i++){
      const k=i+j*nx
      const t=tiles[k]||(tiles[k]=[[],[],[]])
      t[kind].push(obj)
    }
  }
  // A 2D capsule, with elevation range for wall panels and railings.
  function edge(x,y,u,v,r,lo,hi) {
    const dx=u-x,dy=v-y
    insert(2,{x,y,dx,dy,inv:1/(dx*dx+dy*dy||1),r2:r*r,lo,hi},
           Math.min(x,u)-r,Math.min(y,v)-r,Math.max(x,u)+r,Math.max(y,v)+r)
  }
  const done=new Set()
  function instances(o) {
    const kind=o.name.split('_')[1]
    if(done.has(kind))return
    done.add(kind)
    const m=o.instanceMatrix.array
    const shape=kind.startsWith('car')?[1.47,.95]:kind==='bike'?[.68,.23]:
      kind==='bench'?[.72,.36]:kind==='tree6'?[0,1.48]:kind==='tree5'?[0,.76]:
      kind.startsWith('tree')?[0,.25]:kind==='lamp'?[0,.18]:[0,.12]
    for(let i=0;i<o.count*16;i+=16) {
      const x=m[i+12],y=-m[i+14],u=m[i]*shape[0],v=-m[i+2]*shape[0]
      const r=radius+shape[1]*Math.hypot(m[i],m[i+2])
      edge(x-u,y-v,x+u,y+v,r,-Infinity,Infinity)
    }
  }
  root.traverse(o=>{
    if(!o.isMesh)return
    if(o.isInstancedMesh){instances(o);return}
    const name=o.name, g=o.geometry, p=g.attributes.position.array, idx=g.index.array
    const water=name.endsWith('_water')
    const base=water||name.includes('山体与地貌')||name.includes('水系与路网')
    if(name.includes('标线'))return // painted, not a raised surface
    const bridge=name.includes('桥与廊'), library=name.includes('图书信息中心')
    const sports=/^SM_(track|volley|court|球场)/.test(name)
    const building=/^SM_(\d+_|gym|正门|J1|图书信息中心|工程实训大楼|城市背景)/.test(name)
    const pavilion=name.includes('亭'),clock=name.includes('太和钟楼')
    const ref=g.boundingBox?.min.y||0
    const maxZ=library?7.7:sports?18.1:pavilion?ref+2.6:building?ref+4.7:2.5
    for(let i=0;i<idx.length;i+=3){
      const a=idx[i]*3, b=idx[i+1]*3, c=idx[i+2]*3
      const z=p[a+1],zb=p[b+1],zc=p[c+1],lo=Math.min(z,zb,zc)
      if(!base&&lo>maxZ)continue
      const x=p[a],y=-p[a+2],bx=p[b],by=-p[b+2],cx=p[c],cy=-p[c+2]
      const left=Math.min(x,bx,cx),bottom=Math.min(y,by,cy)
      const right=Math.max(x,bx,cx),top=Math.max(y,by,cy)
      if(left>x1||right<x0||top<y0||bottom>y1)continue
      const u=bx-x,v=by-y,s=cx-x,t=cy-y,det=u*t-s*v
      const hi=Math.max(z,zb,zc)
      if(!base&&hi-lo>.05&&Math.abs(det)<.002) {
        // GLB vertical triangles: retain the long edge of each quad once.
        if(hi-lo<.18 || (zb===zc && z>zb) || (z===zb&&zc>z) || (z===zc&&zb>z))continue
        if(x===bx&&y===by) edge(x,y,cx,cy,radius,lo,hi)
        else edge(x,y,bx,by,radius,lo,hi)
        continue
      }
      if(Math.abs(det)<.0001)continue
      // Down-facing foundation triangles preserve the irregular wings and
      // courtyard openings. Elevated passage ceilings have been excluded.
      const foundation=!base&&building&&det<-15&&lo<=ref+1.62&&hi-lo<.01&&
        det*det>(library?3.24:.84)*Math.max(u*u+v*v,s*s+t*t,(s-u)**2+(t-v)**2)
      if(!base&&!foundation){
        if(det<.015||hi-lo>.015)continue
        if(sports){
          // On the plateau courts and pitches are flat above sloped ground.
          if(hi>.44&&!(hi>7.5&&hi<15.44))continue
        }else if(library){
          // Main and side stair treads are long, shallow strips of stone.
          const long2=Math.max(u*u+v*v,s*s+t*t,(s-u)**2+(t-v)**2)
          if(hi>5.42||long2<18**2||long2>36**2||det>60||det<4)continue
        }else if(bridge){
          if(hi>.54||det<.3)continue
        }else if(pavilion){
          if(hi>ref+.71)continue
        }else if(hi>(clock ? .9 : name.includes('工程实训大楼') ? 1.32 : .88))continue
      }
      // Store one inverse barycentric transform per triangle for exact,
      // allocation-free interpolation, including the actual hill triangulation.
      insert(foundation?1:0,{x,y,ux:t/det,uy:-s/det,vx:-v/det,vy:u/det,z,dz:zb-z,ez:zc-z,water},
             left,bottom,right,top)
    }
  })
  function height(f,x,y){
    x-=f.x;y-=f.y
    const a=x*f.ux+y*f.uy,b=x*f.vx+y*f.vy
    if(a<-.000001||b<-.000001||a+b>1.000001)return -Infinity
    return f.z+a*f.dz+b*f.ez
  }
  let lastX,lastY,lastH,lastWet,tile
  function ground(x,y){
    if(x===lastX&&y===lastY)return lastH
    lastX=x;lastY=y
    tile=x>=x0&&x<=x1&&y>=y0&&y<=y1?tiles[ix(x)+nx*iy(y)]:null
    let h=-Infinity,w=-Infinity
    if(tile)for(const f of tile[0]){
      const z=height(f,x,y)
      if(f.water)w=Math.max(w,z)
      else h=Math.max(h,z)
    }
    // Roads and raised footbridges can span a water triangle.
    lastWet=w>=h-.008
    lastH=Number.isFinite(h)?h:0
    return lastH
  }
  function canWalk(x,y,prevZ){
    const h=ground(x,y)
    if(!tile||lastWet||(prevZ!=null&&Math.abs(h-prevZ)>.52))return false
    for(const f of tile[1])if(height(f,x,y)>-Infinity)return false
    for(const e of tile[2]){
      if(e.hi<h+.52||e.lo>h+1.83)continue
      const a=x-e.x,b=y-e.y
      const f=Math.max(0,Math.min(1,(a*e.dx+b*e.dy)*e.inv))
      if((a-f*e.dx)**2+(b-f*e.dy)**2<e.r2)return false
    }
    return true
  }
  return {ground,canWalk}
}
