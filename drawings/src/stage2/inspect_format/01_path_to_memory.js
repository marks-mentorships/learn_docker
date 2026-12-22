// size: 2000x1100
// out: images/stage2/inspect_format/01_path_to_memory.png
// Reader gets: a --format path is the walk down the JSON tree, one name per level.
text('docker inspect dlearn-web',1000,100,52);
highlight(830,150,340,625);
text('. (the top)',1000,200,48);
line(960,230,400,400);line(1000,240,1000,400,{strokeWidth:6});line(1040,230,1600,400);
text('State',400,475,52);text('HostConfig',1000,475,52);text('Config',1600,475,52);
line(400,510,400,660);line(1000,510,1000,685,{strokeWidth:6});line(1600,510,1600,660);
lines(['Status: running','ExitCode: 0'],400,725,44,65,'middle',GREY);
text('Memory',1000,755,52);text('268435456',1000,830,44);
lines(['Image: nginx:…','Env: […]'],1600,725,44,65,'middle',GREY);
text("--format '{{\u2009.HostConfig.Memory}}'",1000,985,52);
signature();
