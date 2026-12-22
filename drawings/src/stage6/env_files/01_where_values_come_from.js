// size: 2000x1100
// out: images/stage6/env_files/01_where_values_come_from.png
// Reader gets: the shell beats .env, .env beats the default, and only environment: reaches the container.
text('the first one with a value wins',100,100,52,'start');
const box=(x,a,b)=>{rect(x,190,460,200);text(a,x+230,280,48);text(b,x+230,345,40,'middle',GREY);};
highlight(150,235,360,66);
box(100,'1. your shell','WEB_PORT=18090');
box(770,'2. .env file','WEB_PORT=18089');
box(1440,'3. the default',':-18088');
text('then',665,305,42); text('then',1335,305,42);
line(330,440,1670,440,{strokeWidth:2.6});
[330,1000,1670].forEach(x=>line(x,395,x,440,{strokeWidth:2.6}));
arrow([[560,445],[560,540],[560,645]],{stroke:BLUE,strokeWidth:4});
text('fills in ${...}',600,560,44,'start');
rect(150,660,820,300); text('compose.yaml',560,735,50);
text('${WEB_PORT:-18088}',560,825,44); text('environment:',560,905,44);
rect(1350,720,500,220); text('the container',1600,845,50);
arrow([[760,890],[1050,875],[1340,850]]);
text('only this gets in',1160,820,42);
signature();
