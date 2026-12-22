// size: 2000x1100
// out: images/stage2/logs_and_exec/01_logs_and_exec.png
// Reader gets: logs shows what the main process printed; exec starts a second process beside it.
rect(560,90,860,900,{strokeWidth:3.6});
text('container dlearn-web',990,170,52);
rect(690,250,600,230);
text('main process',990,340,50);text('nginx',990,420,48);
highlight(1575,300,330,85);
text('docker logs',1740,360,52);
arrow([[1295,365],[1430,358],[1565,345]],{stroke:BLUE});
text('stdout + stderr',1640,460,44);text('(what it printed)',1640,515,40,'middle',GREY);
rect(770,650,440,190,{strokeWidth:2.6});
text('second process',990,725,46);text('sh',990,795,48);
text('docker exec',260,720,52);
arrow([[430,710],[590,730],[760,745]]);
text('you start it',260,785,40,'middle',GREY);
text('needs a running container',990,925,40,'middle',GREY);
signature();
