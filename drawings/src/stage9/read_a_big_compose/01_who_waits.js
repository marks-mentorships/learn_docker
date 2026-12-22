// size: 2000x1150
// out: images/stage9/read_a_big_compose/01_who_waits.png
// Reader gets: the database starts first, init runs once, scheduler waits for both; monitor is off by default.
const box=(x,y,w,name,note,o)=>{rect(x,y,w,150,o);text(name,x+w/2,y+68,52);text(note,x+w/2,y+122,36,'middle',GREY);};
highlight(150,520,380,150);
box(760,870,480,'metadata','the database');
box(150,520,380,'init','a job');
box(150,160,380,'scheduler','waits for both');
box(720,330,330,'worker','waits for db');
box(1120,330,330,'web','has a port');
box(1560,330,340,'monitor','has a profile',{strokeLineDash:[18,16],stroke:GREY});
arrow([[340,520],[340,420],[340,318]]);text('completed',370,430,44,'start');
arrow([[760,940],[500,860],[350,678]],{stroke:BLUE});text('healthy',370,850,44,'start');
arrow([[900,870],[885,680],[885,488]]);text('healthy',860,700,44,'end');
arrow([[1100,870],[1270,680],[1285,488]]);text('healthy',1260,700,44,'start');
arrow([[760,890],[640,560],[538,265]]);text('healthy',570,285,40,'start');
text('an arrow goes from what must be ready to what waits for it',1000,1090,40,'middle',GREY);
signature();
