// size: 2000x1100
// out: images/stage1/images_and_containers/01_one_image_three_containers.png
// Reader gets: one unchanged image starts three containers, each with its own name and its own changes.
text('one image',350,90,54);
text('three containers',1500,90,54);
highlight(110,410,480,260);
rect(130,420,440,240);
text('nginx:1.30.9-alpine',350,515,44);
text('never changes',350,600,44,'middle',GREY);
['dlearn-a','dlearn-b','dlearn-c'].forEach((n,i)=>{
  const y=150+i*290;
  rect(1180,y,640,240);
  text(n,1500,y+52,46);
  rect(1210,y+75,580,65,{strokeWidth:2.4,stroke:i===0?BLUE:INK});
  text('own changes',1500,y+120,40);
  rect(1210,y+155,580,65,{strokeWidth:2.4});
  text('nginx:1.30.9-alpine',1500,y+200,40,'middle',GREY);
  arrow([[590,540],[870,540+(i-1)*140],[1160,y+120]]);
});
text('docker run',870,330,46);
signature();
