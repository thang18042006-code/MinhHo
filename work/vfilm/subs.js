const splitTitles=[
 ['Cướp được cả một xe tiền,','Biến mất, hay nhắm thẳng vào'],
 ['Trong phim Súng Rỗng,','đưa ta về Hồng Kông'],
 ['Một anh nông dân đến thành phố','Ở đây, anh gặp'],
 ['Hai người bắt tay thực hiện',''],
 ['','','Nếu lần đầu dễ đến thế,'],
 ['Lần này, thứ họ nhắm đến','Mà là vị tài phiệt'],
 ['Cùng lúc đó, cảnh sát Hồng Kông','đang phối hợp để lần theo'],
 ['','Càng nhiều lần thoát được,'],
 ['Cái tên Súng Rỗng','Một khẩu súng không có đạn'],
 ['Nhưng nếu người đối diện',''],
 ['','']
];
function subtitle(i,t,abs){
 let l=TIMING[i].captions,j=l.findIndex((o,j)=>abs>=o.s-.05&&abs<Math.min(l[j+1]?.s-.05||Infinity,o.e+.13));
 if(j===-1)return;
 let a=l[j].text,h=splitTitles[i][j];
 if(!a.startsWith(h))throw Error('caption '+i+' '+j);
 let rs=h?[h,a.slice(h.length).trim()]:[a];
 let size=46;
 if(i===7&&j===1){rs=['Càng nhiều lần thoát được, họ càng','dễ nhầm vận may với bản lĩnh.'];size=44}
 let y=1482-(rs.length-1)*34;
 rs.forEach((s,j)=>{let w=Math.min(width(s,size,'Be',600),854);rect((1080-w)/2-23,y+j*67-36,w+46,72,'#091519');words(s,540,y+j*67,size,'Be',600,ivory,854)});
}
