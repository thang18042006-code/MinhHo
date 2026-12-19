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
 let timing=JSON.parse(fs.readFileSync('times.json')),t0=Date.now();
 const get=async(t,q)=>Buffer.from(await page.evaluate(([t,q])=>{window.go(t); return document.querySelector('#film').toDataURL('image/jpeg',q).split(',')[1]},[t,q]),'base64');
 if(process.argv[2]==='batch'){
    const fps=+process.argv[3]||24,end=Math.round(timing.at(-1).e*fps),start=+(process.argv[4]||0),stop=+(process.argv[5]||end);
    for(let n=start;n<stop;n++){
      const f='frames/f'+String(n).padStart(5,'0')+'.jpg';
      if(!fs.existsSync(f))fs.writeFileSync(f,await get(n/fps,.955));
      if((n-start)%60===0) console.log(n,'of',stop,((Date.now()-t0)/1000).toFixed(1)+'s');
    }
 }else{
 let list=process.argv.slice(2).map(Number);
 if(!list.length) list=timing.flatMap(s=>[s.s+1.12,s.e-.62]);
 for(let i=0;i<list.length;i++){
   fs.writeFileSync('stills/'+String(i).padStart(2,'0')+'.jpg',await get(list[i],.95))
 }
 console.log('stills',list.length,'in',Date.now()-t0);
 }
 }finally{await browser.close();server.close()}
})().catch(e=>{console.log(e);process.exit(1)})
