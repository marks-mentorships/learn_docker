// size: 2000x1100
// out: images/stage7/operate_a_stack/01_what_did_you_change.png
// Reader gets: the kind of change decides the command.
rect(720,70,560,130);text('what did you change?',1000,152,50);
arrow([[830,205],[560,280],[360,385]]);
arrow([[1000,205],[1002,290],[1000,385]]);
arrow([[1170,205],[1440,280],[1640,385]]);
const box=(x,a)=>{rect(x,400,520,200,{strokeWidth:2.6});lines(a,x+260,480,46,66,'middle');};
box(100,['code copied','into the image']);
box(740,['settings in','compose.yaml']);
box(1380,['code in a','bind mount']);
[360,1000,1640].forEach(x=>arrow([[x,610],[x+3,690],[x,770]]));
highlight(115,810,500,75);
text('each starts with: docker compose',1000,1060,40,'middle',GREY);
text('up -d --build',360,865,52);
text('up -d',1000,865,52);
lines(['restart SERVICE,','or nothing'],1640,850,48,66,'middle');
lines(['new image,','new container'],360,950,40,52,'middle',GREY);
text('new container',1000,950,40,'middle',GREY);
text('same container',1640,990,40,'middle',GREY);
signature();
