// size: 2000x1100
// out: images/stage7/healthchecks/01_started_not_ready.png
// Reader gets: Postgres is started long before it is ready, so only a loader that waits for healthy succeeds.
text('first seconds of a new Postgres container',1000,80,54);
// loaders above the timeline
text('loader A: starts at once',120,200,46,'start');
arrow([[420,230],[430,330],[440,515]]);
text('Connection refused',470,330,44,'start',GREY);
highlight(1310,155,610,70);
text('loader B: waits for healthy',1330,205,46,'start');
arrow([[1620,240],[1635,370],[1640,515]],{stroke:BLUE});
text('loaded 240 bookings',1610,400,44,'end');
// timeline
arrow([[100,640],[1000,642],[1930,640]]);
text('time',1880,810,40,'middle',GREY);
rect(160,530,640,220,{strokeWidth:2.6,fill:'#fff',fillStyle:'solid'});
lines(['temporary server','socket file only','port 5432 closed'],480,590,44,62,'middle');
rect(860,530,380,220,{strokeWidth:2.6,strokeLineDash:[18,14],fill:'#fff',fillStyle:'solid'});
lines(['server stops,','then starts','again'],1050,590,44,62,'middle');
rect(1300,530,580,220,{strokeWidth:2.6,fill:'#fff',fillStyle:'solid'});
lines(['real server','listens on','port 5432'],1590,590,44,62,'middle');
line(160,500,160,780);
text('container started',160,830,40,'start');
// the two questions
text('pg_isready without -h:',120,930,44,'start');
text('yes (too early)',800,930,44);
text('yes',1590,930,44);
text('pg_isready -h 127.0.0.1:',120,1020,44,'start');
text('no',800,1020,44);
text('yes',1590,1020,44);
signature();
