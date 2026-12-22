// size: 2000x1050
// out: images/stage5/smaller_images/01_two_stages.png
// Reader gets: only summary.csv goes from the build stage into the image that ships.
text('stage "build"',480,100,54,'middle',GREY);
text('final stage',1600,100,54);
rect(80,150,800,700,{stroke:GREY,strokeWidth:2.6});
const file=(x,y,name,c)=>{rect(x,y,330,110,{stroke:c,strokeWidth:2.8});text(name,x+165,y+68,44,'middle',c);};
file(140,230,'raw.csv',GREY);
file(140,420,'make_raw.py',GREY);
file(140,610,'summarise.py',GREY);
highlight(1430,450,350,130);
file(510,460,'summary.csv',INK);
rect(1340,300,520,420);
file(1440,460,'summary.csv',INK);
arrow([[855,515],[1100,450],[1420,510]],{stroke:BLUE,strokeWidth:5});
text('COPY --from=build',1110,400,46);
text('not shipped',480,930,52,'middle',GREY);
text('this is your image',1600,800,52);
signature();
