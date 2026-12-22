// size: 2000x1200
// out: images/stage3/volumes_and_mounts/01_three_places.png
// Reader gets: the container's own layer is lost with docker rm; a bind mount and a named volume are not.
rect(620,70,760,330);
text('container',1000,135,54);
text('its own layer',1000,200,48);
rect(720,230,560,130);
text('files written here',1000,308,40,'middle',GREY);
line(725,235,800,355,{strokeWidth:5});line(800,235,725,355,{strokeWidth:5});
line(1200,235,1275,355,{strokeWidth:5});line(1275,235,1200,355,{strokeWidth:5});
highlight(1415,232,545,68);
text('gone after docker rm',1430,280,48,'start');
arrow([[640,330],[430,450],[350,600]]);
arrow([[1360,330],[1570,450],[1640,600]]);
text('bind mount',350,690,54);
text('a folder on your computer',350,760,42);
rect(130,820,440,190);line(130,820,160,790);line(160,790,310,790);line(310,790,340,820);
text('./scripts',350,930,48);
text('for code and input files',350,1065,42,'middle',GREY);
text('named volume',1640,690,54);
text('a box that Docker manages',1640,760,42);
rect(1350,790,580,240,{stroke:GREY});
cyl(1500,815,280,190);
text('dlearn-notes',1640,940,40);
text('for database files',1640,1085,42,'middle',GREY);
text('both stay',1000,840,52);text('after docker rm',1000,910,52);
signature();
