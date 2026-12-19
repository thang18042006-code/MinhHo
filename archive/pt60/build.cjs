const fs=require('node:fs'),path=require('node:path'),http=require('node:http')
const {chromium}=require('playwright');
(async()=>{
 const root=path.resolve('film'),types={'.ttf':'font/ttf','.woff2':'font/woff2','.html':'text/html','.js':'application/javascript','.png':'image/png','.json':'application/json'};
 const server=http.createServer((req,res)=>{
    let f=path.resolve(root,'.'+new URL(req.url,'http://localhost').pathname);
    if(!f.startsWith(root+'/')||!fs.existsSync(f)||!fs.statSync(f).isFile()){res.writeHead(404);return res.end('missing');}
    res.setHeader('Content-Type',types[path.extname(f)]||'application/octet-stream');fs.createReadStream(f).pipe(res)
 });await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve));
 const browser=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--disable-accelerated-2d-canvas']})
 try{
 const page=await browser.newPage({viewport:{width:1080,height:1920}});
 page.on('console',m=>{if(m.type()!=='warning')console.log(m.text())});
 page.on('pageerror',e=>{console.log('ERROR',e.message,e.stack);process.exitCode=1});
 await page.goto('http://127.0.0.1:'+server.address().port+'/index.html');
 await page.waitForFunction(()=>window.__built===true,null,{timeout:18000});

 const files=await page.evaluate(()=>window.pt60());
 for(const [fn,img] of Object.entries(files))fs.writeFileSync('assets/'+fn+(['youtube','facebook'].includes(fn)?'.jpg':'.png'),Buffer.from(img,'base64'));
 }finally{await browser.close();server.close()}
})().catch(e=>{console.log(e);process.exit(1)})
