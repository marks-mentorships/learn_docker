// size: 2000x1250
// out: images/stage8/debug_method/01_four_steps.png
// Reader gets: go state, logs, settings, inside; the state or exit code says where to look next.
highlight(355,95,230,56);
const step=(y,title,cmd)=>{rect(80,y,780,150);text(title,470,y+62,52);text(cmd,470,y+118,40,'middle',GREY);};
step(70,'1. state','docker ps -a');
step(330,'2. logs','docker logs NAME');
step(590,'3. settings','docker inspect / compose config');
step(850,'4. look inside','docker exec -it NAME sh');
const down=(y,label)=>{arrow([[470,y],[472,y+50],[470,y+104]]);if(label)text(label,505,y+66,40,'start');};
down(224);text('Exited, Restarting, Up',505,258,38,'start');
text('unhealthy: inspect .State.Health',505,302,38,'start');
down(484,'no clear reason');
down(744,'still not clear');
const side=(y,h,rows)=>{rect(1120,y,800,h,{strokeWidth:2.4,stroke:GREY});lines(rows,1150,y+56,40,54);};
side(36,262,['Created: it never started.','(exit 127: command not found)','Read the error from run or up.','Its logs are empty.']);
arrow([[866,145],[985,143],[1110,145]]);
side(340,140,['exit 137: check OOMKilled','exit 1: read the first error']);
arrow([[866,405],[985,403],[1110,405]]);
side(590,150,['Up, but no answer?','compare the port numbers']);
arrow([[866,665],[985,663],[1110,665]]);
side(850,150,['it stops at once?','docker run --rm -it IMAGE sh']);
arrow([[866,925],[985,923],[1110,925]]);
down(1004);
text('change one thing, try again',470,1170,48);
arrow([[140,1155],[45,1090],[30,700],[35,200],[72,140]],{stroke:BLUE});
signature();
