// size: 2000x1050
// out: images/stage3/ports_and_env/01_published_port.png
// Reader gets: -p connects one port on your computer to one port in a container; without it the door stays shut.
text('your computer',80,90,56,'start');
rect(60,130,1880,800,{strokeWidth:3});
frame(120,260,500,260,'browser');
text('browser',370,440,52);
highlight(690,345,450,75);
text('127.0.0.1:18089',915,400,52);
arrow([[630,430],[900,432],[1300,430]],{stroke:BLUE,strokeWidth:4});
text('published with -p',920,495,42,'middle',GREY);
rect(1310,250,560,310);
text('dlearn-demo',1590,320,48);
text('port 8000',1340,445,46,'start');
text('python -m http.server',1590,525,40);
rect(1310,650,560,230);
text('a container without -p',1590,720,44);
// closed door
rect(1330,745,90,115,{fill:GREY,fillStyle:'hachure'}); ell(1403,805,14,14,{fill:INK,fillStyle:'solid'});
text('port 80',1450,815,46,'start');
line(1120,805,1310,805,{strokeWidth:3});line(1290,775,1290,835,{strokeWidth:5});
text('no way in from localhost',1090,818,42,'end');
signature();
