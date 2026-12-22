// size: 2000x1000
// out: images/stage1/container_lifecycle/01_states.png
// Reader gets: a stopped container still exists until docker rm.
const box=(x,y,s,sub)=>{rect(x,y,380,170);text(s,x+190,y+75,54);text(sub,x+190,y+132,40,'middle',GREY);};
highlight(1350,240,420,210);
box(90,260,'created','never ran');
box(730,260,'running','program runs');
box(1370,260,'exited','still exists');
box(730,730,'removed','gone');
arrow([[490,345],[600,340],[715,345]]);
text('docker start',602,310,40);
arrow([[1130,300],[1240,270],[1355,300]]);
text('stop / kill',1240,235,40);
arrow([[1355,400],[1240,430],[1130,400]]);
text('docker start',1240,480,40);
arrow([[280,450],[420,700],[715,800]]);
text('docker rm',330,700,40,'end');
arrow([[1560,465],[1420,700],[1130,800]]);
text('docker rm',1520,700,40,'start');
arrow([[280,70],[280,160],[280,245]]);
text('docker create',310,130,40,'start');
text('docker run = create + start',920,90,46);
signature();
