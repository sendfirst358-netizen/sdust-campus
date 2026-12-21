const pw=require('playwright-core'),path=require('path'),assert=require('node:assert')
const {pathToFileURL}=require('url')
;(async()=>{
 const argv=process.argv.slice(2),mobile=argv.includes('mobile')
 const http=argv.includes('http')
 const server=http?require('node:http').createServer((req,res)=>{
   const name=req.url==='/'?'index.html':req.url.slice(1)
   if(!/^[a-z0-9-]+\.(bin|png|jpg|html)$/.test(name)||!fs.existsSync('cloudflare-web/'+name)){res.writeHead(204).end();return}
   const type={html:'text/html; charset=utf-8',jpg:'image/jpeg',png:'image/png',bin:'application/octet-stream'}[name.split('.')[1]]
   res.writeHead(200,{'Content-Type':type});fs.createReadStream('cloudflare-web/'+name).pipe(res)
 }):null
 const fs=require('node:fs')
 if(server)await new Promise(ok=>server.listen(0,'127.0.0.1',ok))
 const browser=await pw.chromium.launch({channel:argv.includes('edge')?'msedge':'chrome',headless:true,args:['--enable-unsafe-swiftshader','--no-first-run','--disable-background-networking']})
 const errors=[]
 try{
 const page=await browser.newPage({offline:!http,hasTouch:mobile,isMobile:mobile,viewport:mobile?{width:390,height:844}:{width:1440,height:870}})
 page.on('console',m=>{if(m.type()==='error'){errors.push(m.text());console.error(m.text().slice(0,1800))}})
 page.on('pageerror',e=>{errors.push(e.stack);console.error(e.stack?.slice(0,650))})
 page.on('requestfailed',r=>console.log('Failed',r.url().slice(0,90)))
 const url=server?'http://127.0.0.1:'+server.address().port+'/':pathToFileURL(path.resolve('../outputs/SDUST.html')).href
 const start=Date.now()
 const shot=async n=>{await page.waitForTimeout(680);await page.screenshot({path:(mobile?'mobile-':'')+'walk'+n+'.jpg',quality:93,timeout:60000});console.log(n,Date.now()-start,await page.locator('#nearby').textContent())}
 await page.goto(url+(argv.includes('deep')?'#walk-1':''),{waitUntil:'load',timeout:90000})
 await page.waitForSelector('body.ready',{state:'attached',timeout:60000})
 if(!argv.includes('deep')){
 await shot('home')
 await page.locator('#walk').click()
 }
 await page.waitForSelector('body.walking',{state:'attached'})
 await shot(1)
 if(argv.includes('move')){
 const dist=async()=>parseInt(await page.locator('#walked').innerText())
 if(mobile){
   const tr=await page.context().newCDPSession(page)
   const pos=await page.locator('#stick').boundingBox()
   const touch=async (type,pts)=>tr.send('Input.dispatchTouchEvent',{type,touchPoints:pts})
   await touch('touchStart',[{id:1,x:pos.x+pos.width/2,y:pos.y+9}])
   await page.waitForTimeout(1400)
   await touch('touchEnd',[])
 }else{
   await page.keyboard.down('Shift');await page.keyboard.down('w');await page.waitForTimeout(1400)
   await page.keyboard.up('w');await page.keyboard.up('Shift')
 }
 console.log('Travel',await dist());assert.ok((await dist())>0,'movement')
 await page.locator('#axisWalk').click();await page.waitForTimeout(1300);await page.locator('#axisWalk').click()
 assert.equal(await page.locator('#axisWalk').textContent(),'继续')
 assert.ok(await dist()>=1,'guided walk');const stopped=await dist()
 await page.waitForTimeout(320);assert.equal(await dist(),stopped)
 await page.locator('#axisWalk').click();await page.keyboard.down('d');await page.waitForTimeout(360);await page.keyboard.up('d')
 assert.equal(await page.locator('#axisWalk').textContent(),'走中轴')
 await page.mouse.move(240,418);await page.mouse.down();await page.mouse.move(140,447,{steps:4});await page.mouse.up()
 await shot('turn')
 await page.locator('#radarButton').click();await shot('map')
 const map=await page.locator('#atlas').boundingBox()
 await page.mouse.click(map.x+map.width*(1840-16)/2960,map.y+map.height*(1030-131)/1200)
 await page.waitForSelector('#walkAtlas',{state:'hidden',timeout:3000});await shot('landing')
 assert.ok((await page.locator('#nearby').innerText()).includes('泰山广场'))
 }
 for(const i of argv.filter(x=>/^[0-9]+$/.test(x))){
   await page.locator('#chooser').click();await page.locator('#list [data-i="'+i+'"]').click();await shot(i)
 }
 await page.locator('#leaveWalk').click();await page.waitForSelector('body.walking',{state:'detached'});await shot('reset')
 await page.locator('.dock [data-i="4"]').click();await page.waitForTimeout(2400)
 await page.keyboard.press('f');await shot('toggle')
 assert.ok((await page.locator('#nearby').innerText()).includes('图书信息中心'))
 await page.keyboard.press('Escape');await page.waitForSelector('body.walking',{state:'detached'})
 assert.equal(errors.length,0);console.log('ok')
 }finally{await browser.close();server?.close()}
})().catch(e=>{console.error(e);process.exit(1)})
