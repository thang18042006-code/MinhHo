const {chromium}=require("playwright"),path=require("node:path");
(async()=>{
const br=await chromium.launch();
try{
for(const w of [390,1440]){
const page=await br.newPage({viewport:{width:w,height:920}});
await page.goto('file://'+path.resolve('pack/bat-dau.html'));
await page.locator('summary').first().click();
const v=await page.evaluate(()=>({width:document.documentElement.scrollWidth,assets:[...document.images].every(i=>i.naturalWidth>0),links:[...document.links].filter(e=>e.hostname).map(e=>e.hostname)}));
console.log(w,v);
if(v.width>w||!v.assets||v.links.length!==1)throw Error('layout');
await page.screenshot({path:'board'+w+'.jpg'});
}
}finally{await br.close()}
})()
