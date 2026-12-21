const pw=require('playwright-core'),path=require('path'),fs=require('fs');
const {pathToFileURL}=require('url');
(async()=>{
 const args=process.argv.slice(2),mobile=args.includes('mobile')
 const browser=await pw.chromium.launch({channel:args.includes('edge')?'msedge':'chrome',headless:true,args:['--enable-unsafe-swiftshader','--no-first-run','--disable-background-networking']})
 try{
 const page=await browser.newPage({offline:true, viewport:mobile?{width:412,height:835}:{width:1512,height:908}})
 page.on('console',m=>{console.log(m.type(),m.text().slice(0,2200))});page.on('pageerror',e=>console.log('Page err',String(e),e.stack?.slice(0,300)))
 page.on('requestfailed',r=>console.log('Failed',r.url().slice(0,95)))
 console.log('launch')
 let start=Date.now()
 await page.goto(pathToFileURL(path.resolve('../outputs/SDUST.html')).href,{waitUntil:'load',timeout:90000})
 await page.waitForSelector('body.ready',{state:'attached',timeout:90000})
 console.log('ready',Date.now()-start)
 const shot=async(n)=>{await page.screenshot({path:(mobile?'m':'')+'look'+n+'.jpg',quality:91,timeout:90000});console.log(n,Date.now()-start)}
 await shot('0')
 for(const i of args.filter(t=>!['edge','mobile'].includes(t))){
 if(i==='orbit'){
 await page.mouse.move(400,500);await page.mouse.down();await page.mouse.move(600,495,{steps:3});await page.mouse.up();await page.mouse.wheel(0,-188)
 }else if(i==='tags'||i==='tour'||i==='info'||i==='menu'){await page.click('#'+i)}else if(i==='20'){await page.click('[data-i="20"]')}
 else{await page.click('#menu');await page.click('#list [data-i="'+i+'"]')}
 await page.waitForTimeout(2850);await shot(i)
 }
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exit(1)})
