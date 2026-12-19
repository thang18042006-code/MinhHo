function subtitle(i,t,abs){
 let l=TIMING[i].captions,j=l.findIndex((o,j)=>abs>=o.s-.05&&abs<Math.min(l[j+1]?.s-.05||Infinity,o.e+.135));
 if(j===-1)return;
 let a=l[j].text, size=46,rs=[a],best=1e6;
 if(width(a,size,'Be',600)>819)for(let n=1;n<a.length-1;n++)if(a[n]==' '){
   let left=a.slice(0,n),right=a.slice(n+1);
   let score=Math.max(width(left,size,'Be',600),width(right,size,'Be',600))+(left.endsWith(',')?-114:0);
   if(score<best){rs=[left,right];best=score}
 }
 if(i===1&&j===0)rs=['Bạn mở Tantara vì','Song Hye Kyo và Gong Yoo.'];
 let y=1475-(rs.length-1)*32;
 rs.forEach((s,k)=>{let w=Math.min(width(s,size,'Be',600),852);rect((1050-w)/2-20,y+k*66-36,w+40,71,'#111422');words(s,525,y+k*66,size,'Be',600,ivory,852)});
}
