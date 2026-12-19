const os=require("node:os"),http=require("node:http"),fs=require("node:fs"),crypto=require("node:crypto");
const host=Object.values(os.networkInterfaces()).flat().find(i=>!i.internal&&i.family==="IPv4").address;
const path=process.env.OUT.replace('/workspace','')+'/';
async function check(file){
 const v=await fetch('http://'+host+':3000'+path+file);
 if(!v.ok)throw Error(file+' '+v.status);
 const gethash=d=>crypto.createHash("sha256").update(d).digest('hex');
 if(gethash(fs.readFileSync('/workspace'+path+file))!==gethash(new Uint8Array(await v.arrayBuffer())))throw Error('file mismatch');
 console.log(file,v.status,v.headers.get('content-type'),v.headers.get('content-length'));
}
(async()=>{for (const file of ['phim-trong-60s.zip',...fs.readdirSync(process.env.OUT+'/phim-trong-60s').map(s=>'phim-trong-60s/'+s)]) await check(file)})()
