// Original artwork for the Grandhotel design study.
const shape=(d,fill='none',stroke='none',width=2)=>`<path d="${d}" fill="${fill}" stroke="${stroke}" stroke-width="${width}"/>`;
const dot=(x,y,r,f,ry=r)=>`<ellipse cx="${x}" cy="${y}" rx="${r}" ry="${ry}" fill="${f}"/>`;
const box=(x,y,w,h,r,f,s='none',b=2)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${f}" stroke="${s}" stroke-width="${b}"/>`;
const svg=(body,size='0 0 100 100')=>`<svg viewBox="${size}" aria-hidden="true" stroke-linecap="round" stroke-linejoin="round">${body}</svg>`;
const ink='#30232b',cream='#fff6df',gold='#ffd46c';
const icons={
 person:'M17 7A5 5 0 1 1 7 7A5 5 0 1 1 17 7M3 21C3 12 21 12 21 21ZM9 15L12 18L15 15',
 menu:'M4 6H20M4 12H16M4 18H20',
 rules:'M12 6Q7 3 2 5V19Q7 17 12 20Q17 17 22 19V5Q17 3 12 6V20M5 9H9M15 9H19M5 13H8',
 back:'M9 5L3 11L9 17M4 11H14Q21 11 21 18V19',
 mark:'M5 19L19 5M5 5L19 19',
 reset:'M4 10A8.5 8.5 0 1 1 5 17M4 4V10H10',
 tip:'M9 17C9 13 5 14 5 9A7 7 0 0 1 19 9C19 14 15 13 15 17ZM10 21H14M12 16V11L10 9M12 11L14 9',
 time:'M20 14A8 8 0 1 1 4 14A8 8 0 1 1 20 14M10 2H14M12 2V5M18 7L20 5M12 9V14L15 15',
 check:'M4 13L9 18L20 6',
 file:'M4 4H10L12 7H21V20H3V4ZM3 10H21',
 lens:'M17 10A7 7 0 1 1 3 10A7 7 0 1 1 17 10M15 15L21 21M7 9Q7 7 10 7',
 info:'M21 12A9 9 0 1 1 3 12A9 9 0 1 1 21 12M11 11H12V17M11 17H13M12 7V7.4',
 leaf:'M4 20L16 8M7 17Q-1 6 20 3Q21 21 7 17ZM11 13V9',
 dining:'M4 3V9Q4 12 7 12T10 9V3M7 3V21M19 21V3Q14 5 14 14H19',
 chef:'M6 17V12A4 4 0 1 1 8 5Q12 -1 16 5A4 4 0 1 1 18 12V20H6ZM6 16H18',
 star:'M12 2L15 8L22 9L17 14L18 21L12 18L6 21L7 14L2 9L9 8Z'
};
const icon=k=>svg(shape(icons[k],k==='star'?'currentColor':'none','currentColor',2),'0 0 24 24');
const colors=['#edbd6c','#7fcab3','#94c6db','#ec9e8d'];
function portrait(k){
 const skin=['#b76a45','#ffbb89','#e39a68','#975035'][k],shade=['#86412f','#da7655','#bf6948','#71342a'][k];
 const hair=['#ede1c5','#a13a21','#522d26','#291e2b'][k],coat=['#213f5b','#b72d35','#986036','#286c78'][k];
 const p=(d,f,s=ink,w=2)=>shape(d,f,s,w);
 let a=dot(50,50,50,colors[k])+dot(50,61,40,'#ffffff28');
 if(k===1)a+=dot(50,47,37,ink)+dot(50,47,35,hair)+dot(22,67,13,hair)+dot(78,67,13,hair);
 if(k===3)a+=dot(52,35,36,hair)+dot(71,16,16,hair)+dot(75,12,8,'#503342');
 a+=p('M8 105Q9 75 40 72H60Q91 75 92 105Z',coat)+p('M39 64H61V78L50 90L39 78Z',shade);
 a+=[
 p('M33 74L50 102L67 74L55 79H45Z',cream)+p('M42 79H58L53 86L56 98L50 103L44 98L47 86Z','#b43c37')+p('M18 82L25 77L66 104H49Z','#5bafbf')+dot(73,86,5,gold)+dot(73,86,2,'#b34537'),
 p('M31 74L50 81L69 74V81L50 88L31 81Z','#792335',gold)+shape('M50 86V100','none',gold)+[41,59].map(x=>dot(x,90,2.4,gold)+dot(x,98,2.4,gold)).join(''),
 p('M32 73L22 80L32 83L26 88L47 103Z','#dfad70')+p('M68 73L78 80L68 83L74 88L53 103Z','#dfad70')+p('M37 76Q50 84 63 76L57 88H43Z','#38796c')+p('M47 86L55 84L62 101H49Z','#255d53'),
 p('M25 78L32 74L41 87H59L68 74L75 78L69 104H31Z',cream)+p('M33 75Q36 92 50 80Q64 92 67 75L59 73L50 78L41 73Z','#fff')+dot(50,84,3,gold)
 ][k];
 for(const x of [20,80])a+=dot(x,48,8,ink,9)+dot(x,48,6,skin,7)+dot(x,49,3,shade);
 a+=p(['M21 34Q21 12 50 12T79 34V51Q79 75 50 76T21 51Z','M21 39Q21 11 50 11T79 39Q83 68 50 75Q17 68 21 39','M22 33Q26 10 50 10T78 33L76 56Q72 74 50 76Q28 74 24 56Z','M21 36Q21 12 50 12T79 36Q81 69 50 75Q19 69 21 36'][k],skin);
 a+=shape('M23 39Q25 23 48 21L76 29L76 38Q60 37 51 29Q39 39 23 39',shade);
 a+=[
 p('M20 45Q8 23 22 15Q19 5 47 5Q76 1 80 23L79 45L70 36L67 23Q44 35 29 28L27 40Z',hair)+shape('M28 20Q42 22 57 11M32 25Q49 25 64 15','none','#b8a790',3),
 p('M19 46Q10 14 43 10Q83 4 80 45Q64 37 61 24Q47 41 25 34L22 47Z',hair)+shape('M25 29Q43 30 53 20','none','#df7545',4),
 p('M21 45L18 24H80L78 44L71 39L68 28Q54 41 48 32Q39 38 29 32L27 43Z',hair),
 p('M19 44Q13 12 44 10Q81 5 80 44Q63 43 55 23Q45 37 20 40Z',hair)+[23,32,41,52,63,73].map((x,i)=>dot(x,[32,28,24,19,25,32][i],8,hair)).join('')
 ][k];
 for(const x of [37,63]){
 a+=shape('M'+(x-6)+' 40q6 -4 12 0','none',k===0?hair:ink,k===0?3.5:2.6);
 a+=dot(x,48,5,cream,6)+dot(x+1,48,3.8,ink,5)+dot(x+2,46,1.45,'white')+dot(x+(x<50?-5:5),56,5,'#e34d4d70',2.8);
 if(k===1||k===3)a+=shape('M'+x+' 43l'+(x<50?-6:6)+' -1','none',ink,2.2);
 }
 a+=shape('M49 49L47 54Q49 56 52 54','none',shade,2.5);
 a+=p(k===2?'M41 61Q52 64 60 59Q53 73 41 61':'M41 60Q50 63 59 60Q50 74 41 60','#652b32',ink,1.4)+shape('M44 61Q50 63 56 61Q50 66 44 61',cream);
 a+=[
 shape('M50 56Q43 51 37 57L31 59Q37 66 50 59Q63 66 69 59L63 57Q57 51 50 56',hair)+shape('M27 47a10 9 0 1 0 20 0a10 9 0 1 0 -20 0M53 47a10 9 0 1 0 20 0a10 9 0 1 0 -20 0M47 47Q50 44 53 47','none','#483132',2),
 p('M27 23L29 7Q48 -1 71 7L73 23Q50 17 27 23Z','#be2f38')+shape('M30 10Q50 5 70 10M29 19Q50 14 71 19','none',gold,2.5)+dot(50,13,3,gold),
 p('M20 25L29 6Q32 2 46 7Q57 2 70 7L80 25Z','#bc8352')+p('M23 18Q50 13 76 18L79 25H20Z','#3e3334')+p('M5 30Q8 21 51 22Q95 22 95 30Q89 36 53 30Q8 36 5 30','#d59f65')+shape('M32 13L40 11','none','#f8ca87',3),
 p('M19 29Q10 18 22 16Q20 5 34 9Q39 -1 49 7Q58 -1 66 9Q78 5 77 17Q89 20 81 30Q48 9 19 29',cream)+shape('M24 24Q50 10 76 24','none','#82baba',3)+dot(20,56,3,cream)+dot(80,56,3,cream)
 ][k];
 return svg(a);
}
function object(type){
 const line='#493136',p=(d,f)=>shape(d,f,line,3),r=(x,y,w,h,b,f)=>box(x,y,w,h,b,f,line,3);
 const wood='#ad5735',light='#eda35c';
 let a=dot(52,84,38,'#341d2240',8);
 switch(type){
 case 'teppich':
 a=Array.from({length:10},(_,i)=>shape('M'+(15+i*8)+' 16v68','none','#fff0bc',4)).join('')+r(8,20,84,60,3,'#9b3346')+box(14,26,72,48,1,'none','#ffcb73',3)+shape('M16 50L50 27L84 50L50 73Z',gold)+shape('M26 50L50 34L74 50L50 66Z','#246869')+shape('M40 50L50 42L60 50L50 58Z',cream);
 for(const x of [22,78])for(const y of [34,66])a+=dot(x,y,3,cream);break;
 case 'bett':
 a+=r(17,7,66,79,9,wood)+r(21,12,58,27,6,light)+r(20,21,60,61,6,cream)+r(27,17,46,19,6,'#fffdf2')+r(19,38,62,42,5,'#5279ac')+box(23,47,54,32,3,'#84bae0')+shape('M30 50V74M70 50V74','none','#d2ecf6',3)+r(18,36,64,11,4,'#fffae9')+r(16,74,68,15,4,wood)+box(18,75,64,5,2,light)+dot(19,73,4,gold)+dot(81,73,4,gold);break;
 case 'tisch':
 a+=r(19,49,10,35,3,wood)+r(71,49,10,35,3,wood)+r(7,23,86,44,12,wood)+r(7,16,86,43,12,light)+shape('M16 26H84M16 49H84','none','#cf7446',2)+shape('M38 18H62L67 65H33Z',cream,'#aa6548')+dot(50,40,13,'#c5885b',7)+dot(50,37,13,cream,6)+dot(50,37,7,'#e6b278',3)+p('M45 32L43 21H57L55 32Q50 36 45 32','#488d90')+shape('M50 24V11M49 21L39 15M51 20L60 14','none','#377050',3)+dot(39,14,5,'#cc3b49')+dot(59,12,5,'#f57852')+dot(49,9,6,'#b82f46')+dot(49,9,2,gold);break;
 case 'sofa':
 a+=r(17,67,10,16,3,wood)+r(73,67,10,16,3,wood)+r(13,16,74,50,12,'#246364')+box(18,20,64,36,10,'#4ba695')+shape('M50 21V53','none','#21545b')+dot(34,32,2.5,'#225256')+dot(66,32,2.5,'#225256')+r(10,49,80,25,7,'#23716b')+r(15,48,70,15,7,'#72c6aa')+p('M23 39L43 34L47 53L27 57Z',gold)+r(5,39,16,33,7,'#3f998a')+r(79,39,16,33,7,'#3f998a')+dot(13,46,5,'#79d7ad',3)+dot(87,46,5,'#79d7ad',3);break;
 case 'pflanze':
 for(const [x,y,t] of [[15,29,55],[79,28,-46],[50,15,8],[22,49,78],[76,50,-65],[39,34,32],[59,36,-26]]){
 a+=shape('M50 69L'+x+' '+y,'none','#28513d',4)+`<g transform="translate(${x} ${y}) rotate(${-t})">`+shape('M0 19Q-20 1 0 -16Q20 1 0 19',x%2?'#39905e':'#8fc957','#244839',2.5)+shape('M0 16V-6M0 5L6 0','none','#245539',2)+'</g>';
 }
 a+=p('M30 63H70L64 88Q50 94 36 88Z','#cc6140')+r(25,57,50,12,4,'#f89d60')+shape('M40 74L42 84','none','#ffbe82',4);break;
 }
 return svg(a);
}
function floor(room){
 let a='';
 if(room==='C'){
 a=box(0,0,100,100,0,'#a7c898');
 for(let i=0;i<4;i++)for(let j=0;j<4;j++)a+=box(i*25+1,j*25+1,23,23,3,(i+j)%2?'#c5daa0':'#d7e5ae');
 a+=shape('M3 95Q6 76 18 80Q16 89 3 95M4 90Q-1 75 4 72Q10 80 4 90','#73a66b')+dot(18,92,3,cream)+dot(18,92,1,'#e6a543');
 }else if(room==='B'){
 for(let j=0;j<5;j++)for(let i=-1;i<2;i++)a+=box(i*60+(j%2)*30,j*20,60,20,1,(i+j)%2?'#e7a573':'#f1bb82','#c78b61',1)+shape('M'+(i*60+(j%2)*30+8)+' '+(j*20+7)+'q12 -3 32 0','none','#fff4ba66',2);
 }else{
 for(let j=0;j<4;j++)for(let i=0;i<4;i++)a+=box(i*25,j*25,25,25,1,(i+j)%2?'#c1e0e0':'#edf5e6');
 for(let x=25;x<100;x+=50)for(let y=25;y<100;y+=50)a+=shape('M'+x+' '+(y-5)+'l5 5 -5 5 -5 -5Z','#83b5bc');
 }
 return svg(a);
}
function hotel(){
 let a=dot(148,39,35,'#ffc56c')+dot(148,39,29,'#ffe7a4');
 for(const [x,y] of [[17,36],[42,11],[120,9],[185,27],[26,61]])a+=shape(`M${x} ${y}l2 5 5 2 -5 2 -2 5 -2 -5 -5 -2 5 -2Z`,cream);
 for(const [x,y,w] of [[19,68,142],[39,49,100],[64,29,50]]){
 a+=box(x,y,w,106-y,1,'#d88350',ink,2)+shape(`M${x-4} ${y}l10 -16h${w-12}l10 16Z`,'#345466',ink,2)+box(x-3,y,w+6,5,1,'#ffdfa0',ink,1.5);
 for(let i=x+7;i<x+w-7;i+=14)for(let j=y+10;j<103;j+=19)a+=box(i,j,8,13,3,'#ffda78',ink,2)+shape('M'+i+' '+(j+5)+'h8','none',ink,1.4);
 }
 a+=shape('M89 14V1L109 4L89 9','#ff6e56',ink,1.5)+box(76,80,26,30,10,'#21404b',gold,3)+shape('M66 81L72 71H106L112 81Z','#ba4542',cream,2);
 for(const x of [9,28,149,173,191])a+=dot(x,97,15,'#163742',29)+dot(x-4,90,9,'#285451',16);
 return svg(a,'0 0 200 104');
}
