// size: 2000x1100
// out: images/stage5/layers_and_cache/01_order.png
// Reader gets: after an edit to report.py, the right order rebuilds one step instead of two.
text('you edited report.py. Then: docker build',1000,85,50);
line(1000,140,1000,960,{strokeWidth:2,stroke:GREY});
text('code copied too early',500,190,52);
text('package list first',1500,190,52);
const layer=(x,y,label,built,word)=>{
  rect(x,y,640,100,{stroke:built?INK:GREY,strokeWidth:built?4:2.4});
  text(label,x+28,y+64,40,'start',built?INK:GREY);
  text(word||(built?"BUILT":"CACHED"),x+820,y+64,40,'end',built?INK:GREY);
};
highlight(1080,752,850,128);
const L=80, R=1090;
layer(L,260,"FROM python",false,"REUSED");
layer(L,390,'WORKDIR /app',false);
layer(L,510,'COPY all three files',true);
layer(L,630,'RUN pip install',true);
layer(R,260,"FROM python",false,"REUSED");
layer(R,390,'WORKDIR /app',false);
layer(R,510,'COPY requirements.txt',false);
layer(R,630,'RUN pip install',false);
layer(R,765,'COPY report.py ...',true);
text('2 steps again, pip too',500,980,46);
text('1 step again',1400,980,46);
ell(1855,828,165,90,{stroke:BLUE});
signature();
