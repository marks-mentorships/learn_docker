// size: 2000x1100
// out: images/stage6/compose_basics/01_flags_to_keys.png
// Reader gets: each part of a docker run line has its own key in compose.yaml.
text('docker run',450,100,56); text('compose.yaml',1500,100,56);
const num=(n,x,y)=>{ell(x,y-14,70,70,{strokeWidth:2.6});text(String(n),x,y,44);};
text('docker run -d',180,230,44,'start');
[[1,'--name dlearn-web'],[2,'-p 127.0.0.1:18088:80'],[3,'-v .../site:/usr/share/nginx/html:ro'],[4,'nginx:1.30.9-alpine']].forEach(([n,s],i)=>{
  num(n,110,370+i*170); text(s,180,370+i*170,40,'start');});
line(960,170,960,1000,{stroke:GREY,strokeWidth:2});
const X=1080;
text('services:',X,220,44,'start');
highlight(X+35,318,140,64);
text('web:',X+50,370,44,'start'); num(1,1880,370);
text('image: nginx:1.30.9-alpine',X+100,450,42,'start'); num(4,1880,450);
text('ports:',X+100,560,42,'start'); text('- "127.0.0.1:18088:80"',X+150,630,42,'start'); num(2,1880,595);
text('volumes:',X+100,750,42,'start'); text('- ./site:/usr/share/nginx/html:ro',X+130,820,40,'start'); num(3,1880,750);
signature();
