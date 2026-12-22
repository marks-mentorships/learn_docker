// size: 2000x1000
// out: images/stage4/dockerfile_basics/01_build_and_run.png
// Reader gets: docker build turns a folder with a Dockerfile into an image, docker run starts a container from it.
text('your folder',250,160,52);
rect(60,200,380,480);
lines(['Dockerfile','report.py','bookings.csv'],110,320,48,110);
arrow([[460,440],[560,420],[720,440]]);
text('docker build',590,370,42);
highlight(750,200,440,75);
text('image',970,250,58);
['FROM','WORKDIR','COPY','CMD'].forEach((s,i)=>{rect(750,300+i*105,440,90);text(s,970,362+i*105,48);});
arrow([[1210,440],[1310,420],[1440,440]],{stroke:BLUE});
text('docker run',1325,370,42);
text('container',1690,250,58);
rect(1460,300,480,315);
lines(['city,bookings,...','Da Lat,58,...','Da Nang,43,...','Hanoi,44,...','Hoi An,51,...'],1500,364,44,56);
text('RUN and COPY happen at build time',690,800,46);
text('CMD happens at every start',690,875,46);
signature();
