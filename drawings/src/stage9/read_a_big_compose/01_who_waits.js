// size: 2000x900
// out: images/stage9/read_a_big_compose/01_who_waits.png
// Reader gets: prepare runs once and must end well before report starts; shell stays off because of its profile.
const box=(x,name,note,o)=>{rect(x,300,430,170,o);text(name,x+215,376,56);text(note,x+215,436,40,'middle',GREY);};
text('docker compose -f reports.yaml up',1000,130,52);
highlight(110,300,430,170);
box(110,'prepare','runs once, then ends');
box(860,'report','keeps running');
box(1450,'shell','off',{strokeLineDash:[18,16],stroke:GREY});
arrow([[552,385],[700,380],[848,385]],{stroke:BLUE});
text('completed',700,340,44);text('with code 0',700,440,40,'middle',GREY);
text('port 18089',1075,540,44);text('on your computer',1075,594,40,'middle',GREY);
text('profile: tools',1665,540,44);text('starts only if you ask',1665,594,40,'middle',GREY);
text('an arrow goes from what must be ready to what waits for it',1000,740,40,'middle',GREY);
signature();
