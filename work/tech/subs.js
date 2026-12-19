const splitTitles=[
 ['Gửi 100 bộ phim từ gần',''],
 ['','tàu Orion đã gửi về'],
 ['Đó là hình ảnh, video','NASA ví dung lượng ấy với'],
 ['Bí quyết nằm ở','Nó gửi dữ liệu bằng'],
 ['Có phải tia laser bay nhanh hơn','Không. Trong chân không, cả hai'],
 ['','Xe chạy nhanh như nhau,'],
 ['Đường truyền laser có thể mang'],
 ['Với Orion, tốc độ tải xuống',''],
 ['','Từ gần Mặt Trăng, nó phải nhắm trúng'],
 ['Chỉ một lớp mây dày',''],
 ['Lần tới, khi xem một thước phim','biết đâu nó đã đi nhờ']
];
function subtitle(i,t,abs){
 let l=TIMING[i].captions,j=l.findIndex((o,j)=>abs>=o.s-.05&&abs<Math.min(l[j+1]?.s-.05||Infinity,o.e+.13));
 if(j===-1)return;
 let a=l[j].text,h=splitTitles[i][j];
 if(!a.startsWith(h))throw Error('caption '+i+' '+j);
 let rs=h?[h,a.slice(h.length).trim()]:[a];
 let size=46;
 let y=1482-(rs.length-1)*34;
 rs.forEach((s,j)=>{let w=Math.min(width(s,size,'Be',600),854);rect((1080-w)/2-23,y+j*67-36,w+46,72,'#091519');words(s,540,y+j*67,size,'Be',600,ivory,854)});
}
