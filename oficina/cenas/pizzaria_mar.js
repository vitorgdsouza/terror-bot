// E se você abrisse uma pizzaria no fundo do mar? Superfície y=-1500, fundo y=900. Cápsula: x -430..430, teto 130, piso 620, em pé sobre pernas.
const SUP=-1500,FUN=900,PI=620,TE=130;
const caps=c=>c.roundRect(-430,TE,860,PI-TE,[230,230,34,34]);
const FX=-250; // centro do buraco no piso
function pizza(x,y,r,o={}){no(x,y,o.e??1,o.rot||0,()=>{const sq=o.sq??1;g.scale(1,sq);oval(0,0,r,r,'#d98a3a',r*.09);oval(0,0,r*.84,r*.84,'#f04a35',0);oval(0,0,r*.78,r*.78,'#ffd45e',0);const R=rnd(5);for(let i=0;i<7;i++){const a=i*.9+.3,q=r*(i?.52:.05);oval(Math.cos(a)*q,Math.sin(a)*q,r*.16,r*.16,'#d8362f',r*.035);oval(Math.cos(a+.45)*r*.36,Math.sin(a+.45)*r*.36,r*.07,r*.05,'#3f9d4a',0)}if(o.fatia)poli([[0,0],[r*1.1,-r*.32],[r*1.1,r*.32]],o.fatia,0)})}
function maleta(x,y,e,rot=0,ab=0){no(x,y,e,rot,()=>{rr(-22,-86,44,26,10,null,9);rr(-82,-66,164,116,18,gr(0,-66,0,50,'#ffd84a','#f2a51e'),8);linha([[-78,-6],[78,-6]],LN,6);for(const a of[-46,46])rr(a-11,-18,22,26,5,'#7d8797',5);if(ab)pizza(0,-10,34)})}
function fornoLenha(e){no(285,PI-4,e,0,()=>{forma(c=>{c.moveTo(-112,0);c.lineTo(-112,-90);c.bezierCurveTo(-112,-236,112,-236,112,-90);c.lineTo(112,0);c.closePath()},gradR(-30,-160,200,'#e88a5e','#c25a3a','#98402a'),8);for(let j=0;j<4;j++)for(let i=0;i<4;i++)linha([[-88+i*50+(j%2)*24,-22-j*44],[-60+i*50+(j%2)*24,-22-j*44]],'rgba(60,20,16,.4)',5);forma(c=>{c.moveTo(-58,-24);c.lineTo(-58,-70);c.bezierCurveTo(-58,-128,58,-128,58,-70);c.lineTo(58,-24);c.closePath()},'#2d1218',7);if(ha('lenha'))for(let i=0;i<5;i++){const h=50+Math.sin(TT*15+i*2)*16;forma(c=>{c.moveTo(-46+i*18,-26);c.quadraticCurveTo(-38+i*18,-26-h*1.5,-20+i*18,-26)},gr(0,-90,0,-26,'#ffe05a','#ff5a2a'),4)}rr(-126,-24,252,26,6,'#8a8f98',7)})}
function fornoEletrico(e,t){no(285,PI-4,e,0,()=>{rr(-108,-214,216,214,22,gr(-108,0,108,0,'#f3f6fa','#c9d2de'),8);rr(-84,-150,168,104,14,'#3a1f2a',7);const q=.75+Math.sin(t*5)*.2;rr(-76,-142,152,88,10,`rgba(255,140,50,${q})`,0);for(const y of[-130,-64])linha([[-66,y],[66,y]],'#ffe27a',6);if(ha('pronta')||1)pizza(0,-92,50,{sq:.34});for(let i=0;i<4;i++)oval(-62+i*30,-184,9,9,['#ef3b4c','#ffd335','#5fd06a','#58c4ff'][i],4);txt('220V',66,-184,20,'#2b1a22');rr(-86,-22,172,8,4,'#8d9aac',4)})}
function turbina(x,y,e,t){no(x,y,e,0,()=>{poli([[-26,0],[-12,-400],[12,-400],[26,0]],gr(-26,0,26,0,'#f2f6fa','#a9b7c8'),7);rr(-46,-20,92,26,8,'#59637a',7);no(0,-404,1,0,()=>{for(let i=0;i<3;i++)no(0,0,1,t*2.6+i*2.094,()=>forma(c=>{c.moveTo(-14,0);c.bezierCurveTo(-38,-70,-20,-170,4,-196);c.bezierCurveTo(22,-150,20,-60,14,0);c.closePath()},gr(-20,0,20,0,'#ffffff','#c2d0de'),7));oval(0,0,26,26,AM,7)})})}
function boia(x,y,t){no(x,y+Math.sin(t*1.7)*10,1,Math.sin(t*1.3)*.05,()=>{rr(-120,-30,240,74,30,gr(0,-30,0,44,'#ff6b52','#d23c2e'),8);rr(-120,-4,240,18,0,'#fff',0);rr(-58,-104,116,78,12,'#7d8fa8',7);oval(-20,-66,20,20,'#e8eef4',6);linha([[-20,-66],[-20+Math.cos(t*4)*13,-66+Math.sin(t*4)*13]],VM,5);linha([[34,-104],[34,-180]],LN,12);poli([[36,-180],[104,-158],[36,-134]],AM,6)})}
const MANG=curva([300,SUP+30],[560,-900],[-60,-420],[150,TE+16],40),CABO=curva([330,PI+10],[420,1010],[640,800],[930,FUN-20],30);
const inund=()=>{let y=PI;if(ha('entra'))y=mix(PI,345,suave(k('entra',1.5)));if(ha('buraco'))y=mix(y,PI,suave(k('ar_igual',1.1)));return y};
function mar(cam,t){g.fillStyle=gr(0,SUP,0,1000,'#5fd0ea','#2f9fd2','#1d6fb0','#164f8e');g.fillRect(-4000,SUP,8000,4600);
 g.save();g.globalCompositeOperation='screen';for(let i=0;i<9;i++){const x=-1500+i*380+Math.sin(t*.5+i)*40;g.globalAlpha=.10+.05*Math.sin(t*.9+i*2);g.beginPath();g.moveTo(x,SUP);g.lineTo(x+120,SUP);g.lineTo(x-260,FUN);g.lineTo(x-620,FUN);g.closePath();g.fillStyle=gr(0,SUP,0,FUN,'#e8fbff','rgba(200,240,255,0)');g.fill()}g.restore();
 // montes ao fundo
 for(const[p,y,c,a]of[[.5,640,'#2f7fb8',110],[.25,760,'#276da6',80]]){g.beginPath();const o=cam.x*p;g.moveTo(-3000,1300);for(let x=-3000;x<=3000;x+=50)g.lineTo(x+o,y+Math.sin(x*.0034+p*20)*a+Math.sin(x*.009)*a*.4);g.lineTo(3000,1300);g.closePath();g.fillStyle=c;g.fill()}
 for(let i=0;i<9;i++){const v=40+i*13,d=i%2?1:-1,x=((i*700+t*v*d)%4200+4200)%4200-2100;peixe(x,-1150+i*210,.5+(i%3)*.18,t+i,[['#ffb13a','#f0762d'],['#ffe15a','#e8a91e'],['#9be0ff','#4a9fd8'],['#ff9ac0','#e0558c']][i%4],d)}
 // cardume
 {const x=((t*90)%3600)-1800;for(let i=0;i<12;i++)peixe(x-(i%4)*70-(i%3)*24,-560+Math.floor(i/4)*54+Math.sin(t+i)*8,.3,t+i,['#d6f2ff','#7fb8dc'])}}
function fundo(t){g.beginPath();g.moveTo(-3000,3200);for(let x=-3000;x<=3000;x+=40)g.lineTo(x,FUN+Math.sin(x*.006)*14+Math.sin(x*.017)*6);g.lineTo(3000,3200);g.closePath();g.fillStyle=gr(0,FUN,0,1700,'#f4dca0','#c99e63');g.fill();g.lineWidth=8;g.strokeStyle=LN;g.stroke();for(let i=0;i<70;i++){const r=rnd(i+40),x=-1900+r()*3800,y=FUN+60+r()*900,q=8+r()*20;oval(x,y,q*1.3,q*.8,r()>.5?'#fff0c8':'#b98a55',4,r()*3,'rgba(43,26,34,.5)')}for(let i=0;i<14;i++)linha(curva([-1800+i*270,FUN+70+(i*53%90)],[-1740+i*270,FUN+54+(i*53%90)],[-1690+i*270,FUN+90+(i*53%90)],[-1630+i*270,FUN+70+(i*53%90)],8),'rgba(160,110,60,.55)',6)}
function desenharMundo(cam,t){
 const q=clamp((H/2-cam.y*cam.z+SUP*cam.z)/H);g.fillStyle=gr(0,0,0,Math.max(60,H/2+(SUP-cam.y)*cam.z),'#58b4ee','#cdeefb');g.fillRect(0,0,W,H);
 entrar(cam);
 if(cam.y<-500){no(-330,SUP-420,1,t*.12,()=>{for(let i=0;i<12;i++)no(0,0,1,i*.5236,()=>poli([[96,-13],[138,0],[96,13]],'#ffd84a',5));oval(0,0,80,80,gradR(-20,-20,110,'#fff3a0','#ffc22e'),7)});nuvem(260,SUP-460,1);nuvem(-700,SUP-300,.8)}
 mar(cam,t);
 {g.beginPath();for(let x=-2600;x<=2600;x+=20){const y=SUP+Math.sin(x*.012+t*2)*12+Math.sin(x*.03-t*1.5)*6;x===-2600?g.moveTo(x,y):g.lineTo(x,y)}g.lineWidth=12;g.strokeStyle='#eafaff';g.stroke()}
 for(const[x,h]of[[-1180,520],[-1010,360],[620,300],[1180,560],[1330,400]])alga(x,FUN+12,h,t);
 for(const[x,e,c]of[[-640,1.25,'#ff7a8a'],[-560,.8,'#ffb03a'],[560,1,'#b77af0'],[1080,1.3,'#ff7a8a'],[-1300,1.4,'#b77af0']])coral(x,FUN+16,e,c);
 // turbina e cabo (atrás da cápsula)
 {const e=salta(k('turbina',.5));if(e>0){linha(parcial(CABO,k('turbina',.8)),LN,20);linha(parcial(CABO,k('turbina',.8)),'#ffd335',10);turbina(930,FUN,e,t);for(let i=0;i<7;i++){const x=1500-((t*420+i*230)%1500);linha([[x,300+i*62],[x+120,300+i*62]],'rgba(255,255,255,.4)',7)}if(ha('eletrico'))fluxo(CABO.slice().reverse(),t,5,.8,(x,y)=>no(x,y,1,t*4,()=>poli([[4,-18],[-11,3],[0,3],[-4,18],[11,-3],[1,-3]],'#fff6b0',4)))}}
 // mangueira de ar e boia
 {const e=k('mangueira',1);if(e>0){cano(MANG,e,34,'#ffcf3a','#fff0a8');if(e>=1)fluxo(MANG,t,12,.32,(x,y)=>oval(x,y,8,8,'#eafaff',3));if(ha('mangueira'))boia(300,SUP,t)}}
 // corda da descompressão
 if(ha('corda')){linha([[-760,SUP],[-760,FUN]],LN,16);linha([[-760,SUP],[-760,FUN]],'#f3e6c4',8);for(const[y,s]of[[-300,'10 m'],[-900,'5 m']]){rr(-800,y-9,80,18,8,VM,5);placa(s,-610,y,44,BR,'#2b1a22')}no(-760,SUP,1,Math.sin(t*1.3)*.06,()=>oval(0,0,52,40,VM,8))}
 // --- cápsula
 const nasc=k('desce',.9),yc=ha('desce')?mix(-1500,0,quica(nasc)):0;
 g.save();g.translate(0,yc);
 for(const x of[-350,350]){linha([[x,PI-10],[x*1.12,FUN+12]],LN,46);linha([[x,PI-10],[x*1.12,FUN+12]],'#8fa3bb',32);rr(x*1.12-50,FUN-8,100,30,10,'#59637a',7)}
 forma(caps,gr(0,TE,0,PI,'#ffe2b0','#f4b878'),0);g.save();g.beginPath();caps(g);g.clip();
 for(let j=0;j<12;j++)for(let i=0;i<13;i++)if((i+j)%2)rr(-440+i*70,TE+j*42,66,38,5,'rgba(255,255,255,.2)',0);
 for(let i=-6;i<7;i++)poli([[i*70,TE+92],[i*70+70,TE+92],[i*70+64,TE+140],[i*70+35,TE+156],[i*70+6,TE+140]],i%2?'#e8483e':'#fff6e6',5);
 g.restore();
 // janelas redondas
 for(const x of[-265,235]){oval(x,370,66,66,'#8fa3bb',8);oval(x,370,50,50,'#2f8fc6',6);if(ha('polvo')?0:ha('sombra')&&x<0){oval(x+Math.sin(t*2)*10,378,30,34,'#1d3f6e',0);olho(x-10+Math.sin(t*2)*10,368,8,{});olho(x+12+Math.sin(t*2)*10,368,8,{})}else peixe(x+((t*24+x)%60)-30,372,.3,t);forma(c=>c.arc(x,370,38,3.5,4.4),null,7,'rgba(255,255,255,.7)')}
 // prateleira de pizzas prontas
 if(ha('pilha')){rr(-120,336,250,16,5,'#b87a48',6);const res=ha('sumir')?Math.max(0,5-Math.floor(de('sumir')/.42)):5;for(let i=0;i<res;i++)pizza(-86+i*46,316,24*salta(k('pilha',.25,i*.07)),{sq:.95})}
 // balcão
 {const e=salta(k('forno',.4));if(e>0)no(0,PI-4,e,0,()=>{rr(-110,-118,220,118,12,gr(0,-118,0,0,'#d9905a','#a9623a'),7);rr(-126,-134,252,28,10,'#fff6e6',7);for(let i=0;i<3;i++)rr(-94+i*66,-92,56,74,8,'#bf7547',5)})}
 // massa
 if(entre('massa','lenha')){const g0=ha('tempo')?suave(k('tempo',1.2)):0,b=salta(k('massa',.35)),w=mix(46,104,g0),h=mix(22,62,g0);no(0,PI-140,b,0,()=>{if(!ha('tempo')){g.save();g.setLineDash([14,12]);forma(c=>{c.ellipse(0,0,112,74,0,Math.PI,0);c.closePath()},null,6,'#fff');g.restore()}forma(c=>{c.ellipse(0,0,w,h*1.2,0,Math.PI,0);c.closePath()},gradR(-20,-30,120,'#fff4d6','#f0cf94'),7);for(let i=0;i<6;i++)oval(-w*.6+i*w*.24,-h*.35-(i%2)*h*.3,mix(3.5,9,g0),mix(3.5,9,g0),'#d9ae6a',0);if(ha('espreme')&&!ha('tempo'))for(const[a,x,y]of[[1.57,0,-108],[.75,-104,-84],[2.4,104,-84]])seta2(x+Math.cos(a)*Math.sin(t*9)*9,y+Math.sin(a)*Math.sin(t*9)*9,a,'#58b8ff',1,1.15)});if(ha('tempo'))no(0,PI-330,salta(k('tempo',.3)),0,()=>{oval(0,0,56,56,'#fff',8);linha([[0,0],[Math.cos(t*14)*36,Math.sin(t*14)*36]],LN,8);linha([[0,0],[Math.cos(t*2)*22,Math.sin(t*2)*22]],VM,9)})}
 if(ha('pronta')&&!ha('pilha'))pizza(0,PI-196+Math.sin(t*4)*6,74*salta(k('pronta',.35)),{rot:Math.sin(t*2)*.1});
 // forno
 if(ha('forno')){if(!ha('eletrico')){const y=mix(-700,0,quica(k('forno',.6)));g.save();g.translate(0,y);fornoLenha(1);g.restore()}else fornoEletrico(salta(k('eletrico',.4)),t)}
 // fumaça
 if(ha('lenha')&&!ha('limpo')){const n=k('lenha',1.6,.2)*(1-k('eletrico',.6));if(n>0){g.save();g.beginPath();caps(g);g.clip();g.fillStyle=`rgba(70,66,78,${.5*n})`;g.fillRect(-440,100,880,540);for(let i=0;i<17;i++){const u=(t*.2+i*.31)%1;oval(285-u*640+Math.sin(i*5)*60,470-u*220+Math.sin(t+i*2)*36,(40+u*62)*n,(34+u*50)*n,`rgba(${100+i*3},${96+i*3},${110+i*3},.72)`,5,0,'rgba(43,26,34,.45)')}g.restore()}}
 // ar velho
 if(ha('ar_acaba')&&!ha('fresco2')){const n=k('ar_acaba',1.3)*(1-k('fresco',.8));if(n>0){g.save();g.beginPath();caps(g);g.clip();g.fillStyle=`rgba(112,120,60,${.4*n})`;g.fillRect(-440,100,880,540);for(let i=0;i<11;i++)no(-360+((i*157)%720)+Math.sin(t+i)*16,250+((i*83)%320),.85*salta(clamp(n*11-i)),0,()=>txt('CO₂',0,0,42,'#e4f08a'),n);g.restore()}}
 if(ha('fresco')&&!ha('massa')){g.save();fluxo([[150,TE+30],[150,300],[-60,460],[-330,520]],t,7,.5,(x,y,q)=>seta2(x,y,q<.35?1.57:2.7,'#7fe0ff',1-q*.6));g.restore()}
 // buraco no piso (piscina)
 const bu=suave(k('buraco',.5));const wl=inund();
 personagens(t,wl);
 if(wl<PI-4){g.save();g.beginPath();caps(g);g.clip();agua(-440,440,wl,PI+10,t);g.restore()}
 if(entre('porta','buraco')||entre('entra','ar_igual')){const f=ha('entra')?1-k('ar_igual',.5):0;if(f>0&&wl>250){forma(c=>{c.moveTo(-430,400);c.bezierCurveTo(-330,400,-290,470,-270,Math.max(wl,480));c.lineTo(-360,Math.max(wl,480)+30);c.bezierCurveTo(-370,540,-400,520,-430,520);c.closePath()},gr(-430,0,-270,0,'#a9e4ff','#3f9fe0'),7);for(let i=0;i<8;i++)gota(-280+Math.sin(i*7+t*9)*60,Math.max(wl,470)-Math.abs(Math.sin(t*8+i))*60,9)}}
 // casco
 forma(caps,null,26);forma(caps,null,14,'#ff7a4a');for(let i=0;i<9;i++)oval(-340+i*85,PI,6,6,'#ffd9a0',3);
 {const ab=ha('porta')?suave(k('porta',.35)):0;if(!ha('buraco')||k('buraco',.4)<1)no(-430,460,[1,1],0,()=>{if(ab>0)rr(-14,-76,28,152,6,'#1d6fb0',0);no(0,-76,[1-ab*.05,1],ab*1.9,()=>rr(-20,0,40,152,14,gr(-20,0,20,0,'#ffd84a','#e0a01e'),7))})}
 if(bu>0){const w=88*bu;g.fillStyle=gr(0,PI-20,0,PI+60,'#2f9fd2','#1d6fb0');g.fillRect(FX-w,PI-16,w*2,34);agua(FX-w,FX+w,PI-2,PI+18,t,['#7fd6f5','#2f8fc6']);for(const s of[-1,1])rr(FX+s*w-12,PI-24,24,52,7,'#ffd335',7)}
 // letreiro
 {const e=salta(k('desce',.4,.75));if(e>0)no(0,TE-62,e,0,()=>{for(const x of[-120,120])linha([[x,30],[x,74]],LN,14);rr(-236,-62,472,104,22,'#7a1f3b',9);rr(-222,-48,444,76,14,null,5,'#ffd335');txt('PIZZA DO FUNDO',0,-8,46,Math.sin(t*9)>-.7?'#ffe56a':'#c98a3a')})}
 g.restore();
 // pressão: setas iguais
 if(entre('pressao','ar_acaba')){const u=Math.sin(t*6)*9;for(const x of[-50,50]){seta2(FX+x,PI-86+u,1.57,'#ff7a4a',k('pressao',.3),1.9);seta2(FX+x,PI+112-u,-1.57,'#58c4ff',k('pressao',.3),1.9)}txt('AR',FX-150,PI-90,54,'#ff9a6a',{e:salta(k('pressao',.3))});txt('ÁGUA',FX-190,PI+118,54,'#9be0ff',{e:salta(k('pressao',.3))})}
 fora(t);
 fundo(t);
 for(const[x,h]of[[-880,200],[760,170],[480,130]])alga(x,FUN+60,h,t+2,'#3fb27a');
 bolhas(-900,FUN,t,7,900);bolhas(700,FUN,t+3,6,1000);if(ha('buraco'))bolhas(FX+130,PI+150,t,3,200,7);
}
const CX=100;
function pose(L){let u=L[0],an=L[0];for(const q of L)if(ha(q[0])){an=u;u=q}return{pose:u[1],expr:u[2],de:an[1],kp:de(u[0])/.22,...(u[3]||{})}}
const FORA=[['nada','sopa_fim'],['maleta','adora']];
function estaFora(){return entre('nada','maleta0')||entre('leva','adora')}
function personagens(t,wl){
 if(estaFora())return;
 const P=pose([['ini','festa','feliz'],['porta','aponta','feliz',{dir:-1}],['entra','sustos','susto'],['buraco','festa','feliz'],['copo','cintura','feliz'],['ar_acaba','pensa','tonto',{cab:.12}],['mangueira','aponta','feliz',{oy:-.8}],['fresco','festa','grita'],['massa','festa','feliz'],['espreme','cruza','triste',{oy:.6}],['tempo','cintura','feliz'],['lenha','sustos','susto'],['fumaca','nariz','tonto'],['eletrico','aponta','feliz'],['pronta','festa','grita'],['maleta0','cintura','feliz'],['adora','festa','feliz'],['pilha','cintura','feliz'],['sumir','pensa','nojo'],['sombra','sustos','susto',{dir:-1}],['polvo','sustos','susto',{dir:-1}],['briga','cruza','bravo',{dir:-1}],['contrata','festa','grita',{dir:-1}],['pergunta_final','festa','feliz']]);
 let x=CX,y=PI-6;if(ha('forno')&&!ha('entra'))x=112;if(ha('espreme')||ha('massa'))x=150;if(ha('lenha')&&!ha('eletrico'))x=mix(150,-60,suave(k('fumaca',.5)));if(ha('eletrico'))x=mix(-60,150,suave(k('eletrico',.5)));
 if(!ha('desce'))return;const f=Math.max(0,PI-wl-150);y-=f+(f?Math.sin(t*2.4)*8:0);
 P.pula=entre('fresco','massa')||entre('pronta','entrega')||ha('contrata')&&!ha('pergunta_final');
 // clientes no balcão
 if(ha('adora')){const s=ha('embora')?1-suave(k('embora',.5)):1;if(s>0)no(0,0,1,0,()=>{voce(-90,PI-6,.88,t+1,{look:'cliente1',pose:'segura',expr:'grita',pula:1,mao:()=>pizza(10,-14,26)});if(!ha('embora'))for(let i=0;i<4;i++){const u=(t*.8+i*.25)%1;no(-90+Math.sin(i*8+t*2)*70,PI-300-u*150,.9*(1-u)+.2,0,()=>forma(c=>{c.moveTo(0,16);c.bezierCurveTo(-34,-8,-18,-34,0,-16);c.bezierCurveTo(18,-34,34,-8,0,16)},VM,5),1-u)}},s)}
 // polvo na piscina
 if(ha('polvo')&&!ha('contrata')){const s=salta(k('polvo',.45));no(FX,PI-14,[1,s],0,()=>polvo(0,0,.9,t,{ergue:1,expr:'malandro',mastiga:1,ox:.6,mao:(i,a,b)=>pizza(a,b-8,27,{rot:t+i})}))}
 if(ha('sumir')&&!ha('polvo')){const u=.5+.5*Math.sin(de('sumir')*7.4-1.5),p=curva([FX,PI],[FX-60,PI-260],[FX+80,PI-380],[mix(FX+60,-60,u),mix(420,322,u)]);linha(p,LN,38);linha(p,'#ee6a98',26);if(u>.4)pizza(p.at(-1)[0],p.at(-1)[1],26)}
 if(ha('contrata')){const a=salta(k('contrata',.4));no(-215,PI-22,a,0,()=>polvo(0,0,.9,t,{ergue:1,chefe:1,ox:.4,mao:(i,a,b)=>pizza(a,b-14-Math.abs(Math.sin(t*5+i))*34,31,{rot:t*5+i,sq:.75+.25*Math.sin(t*6+i)})}))}
 voce(ha('contrata')?175:x,y,1,t,P);
 if(ha('adora')&&!ha('embora'))0;
}
function sub(x,y,t){no(x,y+Math.sin(t*1.8)*9,1,0,()=>{linha([[40,-120],[40,-190],[84,-190]],LN,30);linha([[40,-120],[40,-190],[84,-190]],'#58b86a',18);no(-226,0,1,t*9,()=>{for(let i=0;i<3;i++)no(0,0,1,i*2.09,()=>oval(0,-36,13,34,'#c9d2de',6))});forma(c=>{c.moveTo(-210,0);c.bezierCurveTo(-190,-150,150,-160,204,0);c.bezierCurveTo(150,140,-190,130,-210,0)},gr(0,-130,0,120,'#8fe09a','#3f9d5a'),9);oval(76,-14,82,82,'#e8eef4',8);oval(76,-14,66,66,'#bfe9fa',6);g.save();g.beginPath();g.arc(76,-14,63,0,7);g.clip();voce(74,152,.62,t,{look:'cliente2',semSombra:1,pose:'cintura',expr:ha('sopa')?'nojo':'feliz',ox:.6});g.restore();oval(76,-14,66,66,null,6);oval(-70,-10,30,30,'#bfe9fa',7)})}
function fora(t){
 if(estaFora()){const vi=entre('nada','maleta0');sub(-1010,430,t);const kk=suave(k(vi?'nada':'leva',vi?1.5:1.3)),p=curva([FX,PI+60],[-300,780],[-560,520],[-700,470]);const z=em(p,kk);no(z[0],z[1],1,-.5*(1-kk)-.15+Math.sin(t*4)*.05,()=>{voce(0,130,.86,t,{look:'mergulhadora',bolha:1,semSombra:1,dir:-1,pose:'segura',expr:vi&&ha('sopa')?'susto':'feliz',anda:kk<1})});
  const mx=z[0]-112,my=z[1]+42;if(vi){const d=k('sopa',1.2);if(d<1)pizza(mx,my,58*(1-d*.25),{rot:d*2});if(d>0){const r=rnd(6);for(let i=0;i<22;i++){const a=r()*6.28,q=d*(30+r()*130);oval(mx+Math.cos(a)*q,my+Math.sin(a)*q*.8+d*46*r(),7+r()*15,5+r()*11,['#ffd45e','#f04a35','#d98a3a','#e8b070'][i%4],3)}for(let i=0;i<4;i++)peixe(mx-150+i*88*d,my+110-i*24,.42,t+i,undefined,i%2?1:-1)}}else maleta(mx,my+20,.8,Math.sin(t*3)*.06);bolhas(z[0],z[1]-110,t,5,260)}
 // subida devagar
 if(ha('corda')&&!ha('sumir')){const y=mix(420,-300,suave(k('corda',2.0)));for(const[i,l]of[[0,'cliente1'],[1,'cliente2']]){const yy=y+i*330;no(-760+(i?74:-74),yy,1,Math.sin(t*2+i)*.05,()=>voce(0,130,.86,t+i,{look:l,bolha:1,semSombra:1,dir:i?-1:1,pose:'segura',expr:ha('sobremesa')?'feliz':'triste',mao:ha('sobremesa')?()=>sorvete(8,-10,salta(k('sobremesa',.35,i*.15))):null}));bolhas(-760+(i?74:-74),yy-120,t+i,4,220)}
  if(ha('sobremesa')){const u=suave(k('vende',.7)),x=mix(-60,-470,u);voce(x,mix(260,130,u)-240,.86,t,{look:'mergulhadora',bolha:1,semSombra:1,dir:-1,pose:'segura',expr:'grita',anda:u<1,mao:()=>sorvete(6,-12,1.2)})}}
}
function sorvete(x,y,e){no(x,y,e,0,()=>{poli([[-20,0],[20,0],[0,52]],'#e0a25a',5);oval(-11,-10,17,17,'#ff9ac0',5);oval(12,-10,17,17,'#8fe0d0',5);oval(0,-30,18,18,'#fff0c0',5);oval(0,-50,7,7,VM,4)})}
// ---------- tela
function sobreTela(t){if(!ha('porta')){if(ha('titulo1'))txt('PIZZARIA NO',W/2,270,118,BR,{e:.5+.5*salta(k('titulo1',.28)),max:960});if(ha('titulo2'))txt('FUNDO DO MAR',W/2,400,122,AM,{e:.5+.5*salta(k('titulo2',.28)),max:960})}
 const rot=[['buraco','ar_acaba','PORTA NO CHÃO',AM],['mangueira','massa','AR POR MANGUEIRA',AM],['espreme','tempo','PRESSÃO!',VM],['tempo','lenha','PACIÊNCIA',AM],['turbina','pronta','ENERGIA DO MAR',AM],['sopa','maleta0','SOPA DE PIZZA',VM],['corda','sobremesa','SOBE DEVAGAR!',VM],['sobremesa','sumir','SOBREMESA!',AM],['contrata','pergunta_final','CONTRATADO!',AM]];
 for(const[a,b,s,c]of rot)if(entre(a,b)&&!(a==='mangueira'&&0))txt(s,W/2,190,104,c,{e:.5+.5*salta(k(a,.28)),max:940,rot:-.03});
 if(entre('copo','ar_acaba')){const e=salta(k('copo',.35));no(800,560,e,0,()=>{rr(-190,-190,380,400,40,'#fff6e6',10);rr(-150,20,300,150,20,'#8fa3bb',8);agua(-142,142,50,162,t);rr(-62,-120,124,230,14,'rgba(255,255,255,.92)',9);rr(-54,34,108,68,4,'#7fc8ec',0);txt('COPO',0,-150,42,AM);seta2(0,-20,1.57,'#ff7a4a',1,1.3)})}
 if(entre('real','adora')){placa('É REAL!',W/2,210,64,'#19a463',BR,{rot:-.04,e:salta(k('real',.3))});txt('HOTEL SUBMARINO, FLÓRIDA',W/2,315,54,BR,{e:salta(k('real',.3,.1)),max:960})}
 if(ha('polvo')&&!ha('contrata'))txt('O LADRÃO!',W/2,220,130,VM,{e:.5+.5*salta(k('polvo',.28)),rot:.03});
 if(ha('pergunta_final')){txt('QUAL SABOR',W/2,220,118,BR,{e:.5+.5*salta(k('pergunta_final',.28)),max:940});txt('VOCÊ PEDIRIA?',W/2,350,118,AM,{e:.5+.5*salta(k('pergunta_final',.28,.15)),max:960})}}
function capa(){txt('PIZZARIA NO',W/2,190,130,BR,{max:980});txt('FUNDO DO MAR?',W/2,325,130,AM,{max:1000})}
