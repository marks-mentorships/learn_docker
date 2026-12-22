// size: 2000x1150
// out: images/stage9/disk_and_prune/01_four_shelves.png
// Reader gets: four kinds of things fill the disk, each has a narrow and a broad command, and volumes are data.
text('your disk',260,90,56);
text('one thing you chose',870,90,46);
text('everything unused, all projects',1530,90,46);
rect(60,120,1880,900,{strokeWidth:4});
[345,570,795].forEach(y=>line(60,y,1940,y,{strokeWidth:3}));
line(1180,120,1180,1020,{strokeWidth:2,stroke:GREY});
highlight(80,590,480,185);
const row=(i,name,note,one,all)=>{const y=120+i*225;
  text(name,100,y+100,54,'start');text(note,100,y+165,40,'start',GREY);
  text(one,870,y+130,44);text(all,1560,y+130,42);};
row(0,'images','','docker rmi NAME','docker image prune -a');
row(1,'containers','','docker rm NAME','docker container prune');
row(2,'volumes','your data','docker volume rm NAME','docker volume prune -a');
row(3,'build cache','safe to clear','','docker builder prune');
text('no names to choose',870,925,40,'middle',GREY);
// lock on the volumes shelf
rect(440,680,80,65);curve([[455,680],[455,635],[480,620],[505,635],[505,680]],{strokeWidth:3.2});
signature();
