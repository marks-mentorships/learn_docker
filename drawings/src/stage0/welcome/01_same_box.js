// size: 2000x1050
// out: images/stage0/welcome/01_same_box.png
// Reader gets: three laptops have different Python versions, but all run the same container.
text('without Docker',470,90,54);
text('with Docker',1480,90,54);
line(950,60,950,930,{strokeWidth:2,stroke:GREY});
const laptop=(x,y)=>{rect(x,y,300,185);line(x,y+185,x-35,y+225);line(x+300,y+185,x+335,y+225);line(x-35,y+225,x+335,y+225);};
[['An','python 3.11'],['Tuan','python 3.13'],['Linh','no python']].forEach(([who,py],i)=>{
  const y=160+i*265;
  text(who,130,y+110,48);laptop(270,y);text(py,420,y+108,44);
  text('report.py',760,y+82,42);text(i===1?'runs':'fails',760,y+138,42,'middle',i===1?INK:GREY);
  text(who,1050,y+110,48);laptop(1170,y);
  rect(1200,y+30,240,125,{strokeWidth:2.6});text('container',1320,y+108,44);
});
// what is in the box, said once
highlight(1580,340,320,70);
text('the same box:',1590,390,46,'start');
lines(['python 3.13','report.py','its packages'],1590,460,44,62);
arrow([[1570,430],[1520,470],[1462,505]],{stroke:BLUE});
signature();
