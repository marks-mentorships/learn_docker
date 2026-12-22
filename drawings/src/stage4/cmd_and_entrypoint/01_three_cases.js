// size: 2000x1100
// out: images/stage4/cmd_and_entrypoint/01_three_cases.png
// Reader gets: words after the image name replace CMD and are added to ENTRYPOINT.
text('in the Dockerfile',420,95,46);
text('docker run IMAGE',1075,95,46);
text('docker run IMAGE Hue',1675,95,46);
highlight(70,745,1860,240);
[130,370,720,990].forEach(y=>line(60,y,1940,y,{strokeWidth:2.4}));
[780,1370].forEach(x=>line(x,40,x,990,{strokeWidth:2.4}));
text('only CMD',420,200,52);
lines(['CMD ["echo",','"city:", "Hanoi"]'],420,265,40,52,'middle');
text('echo city: Hanoi',1075,265,48);
text('Hue',1680,250,48);text('(error: no such program)',1680,320,40,'middle',GREY);
text('only ENTRYPOINT',420,450,52);
lines(['ENTRYPOINT','["echo", "city:"]'],420,530,40,52,'middle');
text('echo city:',1075,560,48);
text('echo city: Hue',1680,560,48);
text('both',420,820,52);
lines(['ENTRYPOINT ["echo", "city:"]','CMD ["Hanoi"]'],420,890,40,52,'middle');
text('echo city: Hanoi',1075,880,48);
text('echo city: Hue',1680,880,48);
signature();
