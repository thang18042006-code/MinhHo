const os=require('node:os'),http=require('node:http'),fs=require('node:fs'),crypto=require('node:crypto');
const target=Object.values(os.networkInterfaces()).flat().find(i=>!i.internal&&i.family==='IPv4').address;
const d='/output';
async function test(file,query='',rng=''){
 const cfg={hostname:target,port:3000,path:d+'/'+file+query,headers:rng?{Range:rng}:{}};
 return new Promise((done,failed)=>{
 http.get(cfg,res=>{
 let s=crypto.createHash('sha256'),n=0;
 res.on('data',c=>{n+=c.length;s.update(c)}).on('end',()=>{
 console.log(file,query,res.statusCode,res.headers['content-type'],res.headers['content-disposition'],n,res.headers['content-range']||'');
 const h=s.digest('hex');
 if(rng){if(res.statusCode!==206||n!==2048)failed(Error('range'))}
 else if(res.statusCode!==200||h!==crypto.createHash('sha256').update(fs.readFileSync('/workspace'+d+'/'+file)).digest('hex'))failed(Error('hash'));done()
 })
 }).on('error',failed);
 })
}
(async()=>{await test('sung-rong-60s.mp4','?download=1');await test('sung-rong-60s.mp4','','bytes=0-2047');await test('sung-rong-60s.srt');await test('ap-luc-sau-gio-hoc.mp4','','bytes=0-2047');})()
