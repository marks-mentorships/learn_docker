// size: 2000x1050
// out: images/stage0/install_docker/01_client_server.png
// Reader gets: the command you type only asks; the server, inside a Linux VM on Mac and Windows, runs the containers.
text('your computer (Mac or Windows)',80,90,54,'start');
rect(50,130,1900,770,{strokeWidth:2.4,stroke:GREY});
frame(110,300,590,330,'terminal','your terminal');
text('$ docker version',150,460,46,'start');
text('docker client',405,575,48);
highlight(920,215,520,80);
text('Linux virtual machine',950,272,52,'start');
rect(890,190,1000,650,{strokeLineDash:[18,14],roughness:0.8});
rect(950,330,880,370);
text('Docker server',1390,400,50);
rect(1000,460,360,180);text('container',1180,565,44);
rect(1420,460,360,180);text('container',1600,565,44);
arrow([[710,470],[825,450],[938,470]],{stroke:BLUE});
text('asks',800,420,44);
text('on plain Linux there is no virtual machine',1390,780,40,'middle',GREY);
signature();
