// size: 2000x1100
// out: images/stage6/networks/01_two_ways_in.png
// Reader gets: containers use name and container port, your computer uses localhost and the published port.
text('your computer',90,100,56,'start');
rect(60,130,1880,860);
rect(150,210,1700,420,{strokeWidth:2.4,stroke:GREY});
text('a network you created',190,275,44,'start',GREY);
rect(220,340,460,220); text('dlearn-client',450,465,50);
rect(1300,340,460,220); text('dlearn-db',1530,440,50); text('listens on 5432',1530,505,42,'middle',GREY);
highlight(790,372,400,66);
text('dlearn-db:5432',990,420,50);
arrow([[690,460],[990,460],[1290,460]],{stroke:BLUE,strokeWidth:4});
text('name + container port',990,530,40,'middle',GREY);
rect(220,760,460,140); text('psql, not in Docker',450,845,44);
arrow([[690,830],[1150,790],[1500,575]]);
text('localhost:15432',1060,895,50);
text('published port',1060,950,40,'middle',GREY);
signature();
