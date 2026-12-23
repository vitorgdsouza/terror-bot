// E se você morasse debaixo da terra? Sala: x -420..420, piso y=900, teto y=330 (arco). Cisterna embaixo à esquerda, biodigestor à direita.
const PISO=900,TETO=330;
const AR=n=>Array.from({length:n+1},(_,i)=>{const a=Math.PI+i/n*Math.PI;return[Math.cos(a)*420,600+Math.sin(a)*270]});
function sala(c,arco){const g0=suave(k('cavar',2.4));if(!arco){const e=mix(178,-420,g0),d=mix(270,420,g0),y=mix(0,PISO,Math.min(1,g0*1.3)),t=Math.min(TETO,y);if(y<=TETO)return;c.moveTo(e,t);c.lineTo(d,t);c.lineTo(d,y);c.lineTo(e,y);c.closePath()}else{c.moveTo(-420,PISO);c.lineTo(-420,600);c.ellipse(0,600,420,270,0,Math.PI,2*Math.PI);c.lineTo(420,PISO);c.closePath()}}
const ESC=c=>{const y=mix(-10,TETO+90,suave(k('cavar',.9)));c.rect(176,-14,96,y+14)};
const cAlta=[[330,470],[330,60],[330,-330]],cBaixa=[[-340,520],[-340,60],[-340,-120]],tubo=[[-90,TETO+8],[-90,-60]];
const cDreno=[[-250,PISO+4],[-250,1040]],cEsg=[[560,868],[560,960],[640,1010],[640,1090]],cGas=[[520,1130],[440,1130],[440,985],[-388,985],[-388,860],[-350,845]],cAdubo=[[860,1230],[960,1230],[960,300],[960,40]];
function parede(x,y,w,h){g.save();const r=rnd(4);g.globalAlpha=.35;for(let j=0;j<16;j++)for(let i=0;i<12;i++){if(r()>.42)continue;rr(x+i*78+(j%2)*38,y+j*42,66,32,7,r()>.5?'#f7d9ae':'#cf9f6d',0)}g.restore()}
function desenharMundo(cam,t){
 const chv=entre('chuva','chapeu')?k('chuva',.5):ha('chapeu')?1-k('cisterna',.8,.3):0,noi=ha('noite')?(ha('ciclo')?1-k('ciclo',.8):k('noite',.7)):0,qte=entre('calor','ar_acaba')?k('calor',.5):ha('ar_acaba')?1-k('ar_acaba',.6):0;
 let A='dia',B='dia',q=0;if(qte>0){B='quente';q=qte}if(chv>0){B='chuva';q=chv}if(noi>0){B='noite';q=noi}ceu(A,B,q,cam,t);
 entrar(cam);
 if(noi<.5){const s=1+qte*.55;no(cam.x*.8-330,-880,s,t*.15,()=>{for(let i=0;i<12;i++)no(0,0,1,i*.5236,()=>poli([[104,-14],[150+Math.sin(t*5+i)*10,0],[104,14]],'#ffd84a',5));oval(0,0,88,88,gradR(-20,-20,110,'#fff3a0','#ffc22e'),7)})}else no(cam.x*.8+250,-850,1,0,()=>{oval(0,0,84,84,gradR(-20,-20,110,'#fffbe0','#f0dfa0'),7);oval(-24,-10,16,14,'#dcc98a',0);oval(26,24,22,18,'#dcc98a',0)});
 for(const[x,y,e,v]of[[-500,-700,1,9],[260,-600,.75,14],[800,-780,1.15,7],[-1100,-640,.9,11]])nuvem(((x+t*v+1600)%3200)-1600+cam.x*.3,y,e*(1+chv*.5),chv>.4?'#8b98aa':noi>.4?'#8b95c8':'#fff',chv>.4?'#66758a':noi>.4?'#5f6aa8':'#cfdfee');
 morros(cam,t);arvore(-760,0,1.15,t);arvore(-1060,0,.9,t,['#ffd23a','#e09a1c']);cerca(-1500,-430);cerca(520,1500);arvore(1330,0,1,t,['#ffd23a','#e09a1c']);
 // pomar: cresce com o adubo
 {const m=k('adubo',1.2,.3);arvore(960,0,.45+.95*salta(m),t,undefined,ha('adubo')?clamp(de('adubo')/2.2-.3):0)}
 solo(t);
 const arco=ha('arco');
 // --- escotilha e sala
 forma(ESC,'#7a4a30',0);forma(c=>sala(c,arco),gr(0,TETO,0,PISO,'#e2b57f','#c78f5a'),12);
 g.save();g.beginPath();sala(g,arco);g.clip();if(ha('cavar'))parede(-440,TETO,900,600);g.fillStyle=gr(0,TETO,0,TETO+150,'rgba(60,25,20,.5)','rgba(60,25,20,0)');g.fillRect(-440,TETO,880,170);g.restore();
 if(k('cavar',.9)>=1){forma(ESC,gr(176,0,272,0,'#6b3f2a','#8a5638','#6b3f2a'),0);linha([[176,-10],[176,arco?356:TETO]],LN,8);linha([[272,-10],[272,arco?398:TETO]],LN,8);
  const L=k('escada',.4);if(L>0){for(const x of[198,250])rr(x-6,-40,12,PISO*L+36,4,'#d9a566',4);for(let y=0;y<PISO*L;y+=58)rr(196,y,56,13,4,'#efc084',4)}}
 // piso de madeira
 const pk=k('sofa',.4);if(pk>0){g.save();g.globalAlpha=pk;for(let x=-420;x<420;x+=105)rr(x,PISO-6,105,30,4,x/105%2?'#b87a48':'#a96c3d',5);g.restore()}
 // teto plano de tábuas que cede
 if(ha('tampar')&&!arco){const b=ha('cai')?0:suave(k('pesa',.8))*46;if(!ha('cai'))for(let i=0;i<7;i++){const x0=-420+i*120,m=x=>TETO+14+b*(1-Math.pow(x/420,2));no(0,0,1,0,()=>poli([[x0,m(x0)-14],[x0+120,m(x0+120)-14],[x0+120,m(x0+120)+14],[x0,m(x0)+14]],i%2?'#c08450':'#b07544',5),k('tampar',.15,i*.05))}
  if(b>8)for(let i=0;i<9;i++){const y=((t*1.4+i*.23)%1);oval(-330+i*82,TETO+50+y*480,6,8,'#8a5132',3)}}
 // arco de pedra
 if(arco){const p=AR(17);for(let i=0;i<17;i++){const m=(p[i][0]+p[i+1][0])/2,n=(p[i][1]+p[i+1][1])/2,a=Math.atan2(p[i+1][1]-p[i][1],p[i+1][0]-p[i][0]),o=Math.min(i,16-i),e=salta(k('arco',.3,o*.085));if(e>0&&!(m>150&&m<290&&n<460&&k('arco')>=1&&false))no(m,n,e,a,()=>rr(-46,-27,92,54,9,i===8?'#ffc94a':gr(0,-27,0,27,'#c9c3cf','#95909f'),6))}
  for(const x of[-420,420])for(let j=0;j<5;j++){const e=salta(k('arco',.3,.75+j*.05));if(e>0)no(x,872-j*58,e,0,()=>rr(-27,-28,54,56,9,gr(-27,0,27,0,'#b9b3bf','#8d8898'),6))}}
 if(ha('peso')&&!ha('firme')){for(const s of[-1,1])seta(curva([s*30,190],[s*250,200],[s*500,330],[s*510,760]),k('peso',.8),AM,28);for(let i=0;i<3;i++)seta([[-150+i*150,60],[-150+i*150,150+Math.sin(t*6)*8]],k('peso',.4),VM,22)}
 // --- luz da sala
 const nivel=!ha('escuro')?0:!ha('sol')?.8:!ha('noite')?mix(.8,.0,k('sol',.5)):!ha('bateria')?mix(0,.8,k('noite',.6)):mix(.8,.06,k('bateria',.3));
 // móveis
 const wl=nivelAgua(),boi=wl<PISO-40?PISO-40-wl:0;
 if(ha('sofa')){const y=mix(-900,PISO,quica(k('sofa',.75))),sq=1-.14*Math.max(0,1-Math.abs(de('sofa')-.5)/.12);no(-30,y-Math.max(0,boi-10),[1/sq,sq],boi?Math.sin(t*2)*.05:0,sofa)}
 if(ha('banho')||ha('calor')){no(-330,700,1,0,()=>{rr(-54,-66,108,132,8,'#fff6e0',6);oval(0,-6,28,34,'#8fd0f0',4);poli([[-40,40],[-10,0],[14,30],[28,14],[42,44]],'#6fbf4a',4)},k('calor',.4))}
 // fogão
 {const e=salta(k('fogao',.45,-.7));if(e>0)no(-330,PISO,e,0,()=>{rr(-66,-128,132,128,10,gr(0,-128,0,0,'#f4f0ea','#cfc8c4'),6);rr(-48,-84,96,62,8,'#3a3f52',5);oval(-34,-104,8,8,VM,3);oval(0,-104,8,8,VM,3);oval(34,-104,8,8,VM,3);if(ha('acende')){for(let i=0;i<5;i++){const h=20+Math.sin(t*19+i*2)*7;forma(c=>{c.moveTo(-42+i*20,-128);c.quadraticCurveTo(-36+i*20,-128-h*1.5,-30+i*20,-128)},gr(0,-160,0,-128,'#bff0ff','#2f7df0'),3)}no(0,-150,1,Math.sin(t*22)*.02,()=>{rr(-50,-48,100,50,12,'#e24a4a',6);rr(48,-34,60,13,6,'#4a3040',4);oval(0,-48,50,12,'#ffb84a',5);for(let i=0;i<3;i++){const y=(t*.8+i*.33)%1;oval(-22+i*22,-66-y*90,12+y*14,10+y*12,`rgba(255,255,255,${.7*(1-y)})`,0)}})}})}
 // bateria e fio de luzes
 {const e=salta(k('bateria',.4,-.3));if(e>0){linha(curva([680,-150],[560,60],[470,420],[392,770]),LN,14);linha(curva([680,-150],[560,60],[470,420],[392,770]),'#f2c22e',7);no(372,PISO,e,0,()=>{rr(-42,-126,84,126,10,gr(-42,0,42,0,'#4a5a86','#2f3a5f'),6);for(let i=0;i<4;i++)rr(-27,-34-i*24,54,17,4,(t*3%5)>i||ha('ciclo')?'#7ff06a':'#22304f',3);poli([[4,-118],[-9,-104],[0,-104],[-4,-92],[10,-108],[1,-108]],AM,0)});const p=curva([-350,520],[-160,600],[160,600],[350,520]);linha(p,LN,6);[2,6,10,14,18,22].forEach((i,j)=>{const on=k('bateria',.12,j*.09);oval(p[i][0],p[i][1]+18,14,17,on>0?'#fff1a0':'#c9c3cf',4)})}}
 // tubo de luz
 {const e=k('tubo',.6);if(e>0){cano(tubo.slice().reverse(),e,74,'#d6e6f2','#ffffff');for(let i=0;i<4&&e>=1;i++)linha([[-120,40+i*74],[-60,70+i*74]],'rgba(255,255,255,.7)',6);if(e>=1)forma(c=>{c.arc(-90,-54,50,Math.PI,0);c.closePath()},'rgba(190,235,255,.85)',7);if(ha('sol')&&noi<.9){const al=k('sol',.5)*(1-noi);g.save();g.globalCompositeOperation='screen';g.globalAlpha=al*.85;forma(c=>{c.moveTo(-126,TETO);c.lineTo(-54,TETO);c.lineTo(190,PISO);c.lineTo(-370,PISO);c.closePath()},gr(0,TETO,0,PISO,'rgba(255,240,150,.95)','rgba(255,225,120,.12)'),0);g.restore();g.save();g.globalAlpha=al;fluxo([[-300,-560],[-90,-60],[-122,60],[-58,160],[-122,260],[-90,TETO+30]],t,9,.55,(x,y)=>oval(x,y,8,8,'#fff3a0',3));g.restore()}}}
 // chaminés
 for(const[ps,n,at]of[[cAlta,'alta',0],[cBaixa,'baixa',0]]){const e=k(n,.5);if(e>0){cano(ps,e,58,'#b9c4d2','#eef4fa');const z=ps.at(-1);if(e>=1){rr(z[0]-42,z[1]-10,84,22,8,'#8d9aac',6);const h=salta(k('chapeu',.4));if(h>0)no(z[0],mix(z[1]-420,z[1]-34,quica(k('chapeu',.5))),1,0,()=>{for(const s of[-1,1])linha([[s*24,2],[s*24,28]],LN,9);poli([[-66,6],[0,-48],[66,6]],gr(0,-48,0,6,'#ff7a5c','#d23c2e'),7)})}}}
 if(ha('quente_sobe')&&!ha('chuva')){fluxo([[60,760],[300,640],[330,470],[330,-330],[350,-470]],t,7,.42,(x,y,q)=>seta2(x,y,x>320&&y<480?-1.57:-.5,'#ff6a4a',1-Math.max(0,q-.85)*6))}
 if(ha('fresco_entra')&&!ha('chuva')){fluxo([[-360,-300],[-340,-120],[-340,520],[-300,740],[-40,800]],t,7,.42,(x,y,q)=>seta2(x,y,y<520?1.57:.5,'#58c4ff',1-Math.max(0,q-.85)*6))}
 // água da chuva entrando
 if(entre('chuva','chapeu')&&k('chuva',.5)>.4)for(const[x,y0]of[[330,480],[-340,530]]){linha([[x,y0],[x+Math.sin(t*20)*3,Math.max(y0,wl)]],'#2f86cf',38);linha([[x-5,y0],[x-5+Math.sin(t*20)*3,Math.max(y0,wl)]],'#a9e0ff',14);for(let i=0;i<5;i++)gota(x+Math.sin(i*9+t*7)*44,wl-12-Math.abs(Math.sin(t*9+i))*34,8)}
 // --- banheiro
 {const e=suave(k('banheiro',.6));if(e>0){g.save();g.beginPath();g.rect(420,PISO-370*e,320,380);g.clip();rr(440,PISO-340,276,340,18,gr(0,560,0,900,'#bfe6ea','#8cc7cf'),9);for(let j=0;j<8;j++)for(let i=0;i<7;i++)rr(446+i*39,PISO-332+j*42,35,38,4,(i+j)%2?'rgba(255,255,255,.35)':'rgba(255,255,255,.12)',0);rr(440,PISO-6,276,26,4,'#7d95a8',5);
   no(572,PISO-6,1,0,()=>{rr(34,-196,64,104,10,gr(34,0,98,0,'#fff','#d5dfe8'),6);forma(c=>{c.moveTo(-60,-98);c.lineTo(62,-98);c.quadraticCurveTo(56,-34,22,-28);c.lineTo(28,0);c.lineTo(-22,0);c.lineTo(-16,-28);c.quadraticCurveTo(-56,-34,-60,-98)},gr(-60,0,62,0,'#fff','#d5dfe8'),6);oval(0,-99,66,14,'#eef4f8',6)});
   if(ha('coco'))for(let i=0;i<3;i++){const s=Math.sin(t*4+i*2)*9;linha([[520+i*44,PISO-150-s],[532+i*44+s,PISO-190],[520+i*44,PISO-230+s]],'#a5d84a',8)}g.restore()}}
 // esgoto + biodigestor
 {const e=suave(k('digestor',.6));if(e>0){no(690,1230,[1,e],0,()=>{forma(c=>{c.moveTo(-170,130);c.lineTo(-170,-40);c.bezierCurveTo(-170,-170,170,-170,170,-40);c.lineTo(170,130);c.quadraticCurveTo(0,160,-170,130)},gr(-170,0,170,0,'#4f8f58','#8fd08a','#3f7a4a'),10)});
   g.save();g.beginPath();g.moveTo(540,1340);g.lineTo(540,1190);g.bezierCurveTo(540,1080,840,1080,840,1190);g.lineTo(840,1340);g.closePath();g.globalAlpha=e;g.fillStyle='#233b2b';g.fill();g.clip();agua(530,850,1220,1360,t,['#a27a3a','#5d3f1f']);
   if(ha('bacterias'))for(let i=0;i<7;i++){const x=565+i*42+Math.sin(t*2+i)*12,y=1270+Math.cos(t*2.6+i*1.7)*30;no(x,y,salta(k('bacterias',.3,i*.05)),Math.sin(t*3+i)*.3,()=>{rr(-19,-13,38,26,13,['#8fe04a','#ff9ad0','#7fd8ff'][i%3],4);olho(-6,-2,6,{});olho(8,-2,6,{});linha([[-6,7],[6,7+Math.sin(t*12+i)*2]],LN,3)})}
   if(ha('gas'))for(let i=0;i<12;i++){const y=(t*.7+i*.137)%1;oval(560+((i*71)%260),1225-y*110,7+y*7,7+y*7,'rgba(255,238,120,.85)',3)}g.restore();
   cano(cEsg,k('digestor',.6),46,'#9a7b62','#c9ab90');
   if(ha('digestor'))fluxo(cEsg,t,3,.5,(x,y)=>coco(x,y,.42),k('digestor',.7));
   cano(cGas,k('gas',1.0),28,'#ffd335','#fff3b0');if(ha('gas'))fluxo(cGas,t,11,.3,(x,y)=>oval(x,y,6,6,'#fffbe0',2),k('gas',1));
   cano(cAdubo,k('adubo',.8),36,'#6fbf4a','#c4f0a0');if(ha('adubo'))fluxo(cAdubo,t,7,.35,(x,y)=>oval(x,y,8,8,'#5a3a1c',3),k('adubo',.8))}}
 // --- cisterna
 {const e=suave(k('cisterna',.6));if(e>0){no(-250,1180,[1,e],0,()=>rr(-200,-140,400,280,26,'#3f5f86',10));g.save();g.beginPath();g.roundRect(-438,1052,376,256*e,18);g.fillStyle='#22344f';g.fill();g.clip();agua(-440,-60,mix(1300,1120,suave(k('cisterna',2.6,.5))),1310,t);g.restore();cano(cDreno,e,46,'#7fa3c9','#d2e6fa');if(ha('cisterna')&&de('cisterna')<3)fluxo(cDreno,t,4,1.3,(x,y)=>gota(x,y,9));}}
 if(ha('ralo'))no(-250,PISO+2,salta(k('ralo',.3)),0,()=>{rr(-52,-9,104,20,6,'#59637a',5);for(let i=0;i<5;i++)linha([[-36+i*18,-4],[-36+i*18,7]],'#20283a',6)});
 // água na sala
 if(wl<PISO-3){g.save();g.beginPath();sala(g,arco);g.clip();agua(-430,430,wl,PISO,t);g.restore()}
 personagens(t,wl);
 // terra que desabou
 if(ha('cai')&&!ha('firme2')){const s=1-suave(k('arco',.4)),f=quica(k('cai',.55));if(s>0){g.save();g.beginPath();g.rect(-426,-200,852,PISO+200);g.clip();const y=mix(-300,470,f)+(1-s)*500;forma(c=>{c.moveTo(-440,PISO+60);c.lineTo(-440,y+150);c.bezierCurveTo(-300,y+40,-160,y+90,-40,y);c.bezierCurveTo(90,y-20,220,y+110,440,y+120);c.lineTo(440,PISO+60);c.closePath()},gr(0,y,0,PISO,'#99582f','#7a4428'),9);const r=rnd(8);for(let i=0;i<40;i++)oval(-400+r()*800,y+130+r()*330,8+r()*18,7+r()*12,r()>.5?'#c98a5c':'#6b3c24',4,r()*3);g.restore();if(f>.5&&!ha('arco'))enterrado(t,y)}
  poeira(0,560,k('cai',.9,.15),14,'#c99a6b',430)}
 if(ha('arco'))poeira(20,720,k('arco',.75),16,'#c99a6b',420);
 // escuridão + luzes
 if(nivel>.01){g.save();g.beginPath();sala(g,arco);g.clip();const lx=VX,ly=VY-300;const G=g.createRadialGradient(lx,ly,30,lx+60,ly+60,330);const m=ha('noite')||ha('escuro');G.addColorStop(0,`rgba(12,8,34,${nivel*.08})`);G.addColorStop(1,`rgba(12,8,34,${nivel})`);g.fillStyle=m?G:`rgba(12,8,34,${nivel})`;g.fillRect(-440,300,880,620);g.restore()}
 if(ha('bateria')){const p=curva([-350,520],[-160,600],[160,600],[350,520]);g.save();g.globalCompositeOperation='screen';[2,6,10,14,18,22].forEach((i,j)=>{if(k('bateria',.12,j*.09)>0){g.fillStyle=gradR(p[i][0],p[i][1]+18,150,'rgba(255,225,130,.55)','rgba(255,200,90,0)');g.fillRect(p[i][0]-150,p[i][1]-132,300,300)}});g.restore()}
 // ar pesado
 if(ha('ar_acaba')&&!ha('some_co2')){const n=k('ar_acaba',2.4)*(1-k('quente_sobe',.9));g.save();g.beginPath();sala(g,arco);g.clip();g.fillStyle=`rgba(112,120,60,${.42*n})`;g.fillRect(-440,300,880,620);for(let i=0;i<14;i++){const a=clamp(n*14-i);if(a>0)no(-370+((i*173)%740)+Math.sin(t+i)*18,430+((i*97)%400)+Math.cos(t*1.3+i)*14,.8*salta(a),Math.sin(t+i)*.1,()=>txt('CO₂',0,0,42,'#e4f08a'),n)}g.restore()}
 // placa solar
 {const e=salta(k('placa',.45));if(e>0){no(690,0,1,0,()=>{rr(-9,-150,18,156,5,'#7d8797',6)});no(690,mix(-900,-168,quica(k('placa',.6))),1,-.22,()=>{rr(-150,-52,300,104,9,'#dfe6ee',7);for(let i=0;i<6;i++)for(let j=0;j<2;j++)rr(-142+i*48,-44+j*45,43,40,3,gr(0,-44,0,46,'#3d6fd0','#1d3b86'),2);linha([[-110,-40],[-60,40]],'rgba(255,255,255,.3)',14)})}}
 grama(t);
 // borda da escotilha
 if(k('cavar',.9)>=1){rr(160,-24,24,34,6,'#c08450',6);rr(264,-24,24,34,6,'#c08450',6)}
 if(entre('cavar','sofa'))for(let i=0;i<16;i++){const q=(t*1.7+i*.0625)%1,a=-2.6+((i*37)%21)/10;oval(224+Math.cos(a)*q*330,-20+Math.sin(a)*q*300+q*q*330,14*(1-q*.4),12*(1-q*.4),'#8a5132',4)}
 if(noi>0){g.fillStyle=`rgba(14,16,70,${.42*noi})`;g.fillRect(cam.x-1500,-1700,3000,1700)}
 // termômetros
 if(entre('calor','ar_acaba')||ha('calor')&&!ha('ar_acaba')){termo(-560,-300,salta(k('calor',.4)),.95,'40 °C','#ff5a3c');termo(330,700,salta(k('fresco',.4)),.42,'24 °C','#39a7ff')}
 // vizinho: rombo na parede
 if(ha('vizinho')){const e=salta(k('vizinho',.3));no(-424,800,e,0,()=>poli([[-30,-120],[22,-96],[40,-30],[30,40],[44,96],[-30,100],[-60,40],[-50,-50]],'#3a2018',8));poeira(-400,800,k('vizinho',.8),10,'#c99a6b',170);
  const x=mix(-470,-250,suave(k('vizinho',.7,.15)));tatu(x,PISO-6,1.05,t,{anda:k('vizinho',.7,.15)<1,mala:1,expr:'ri'});if(ha('familia'))for(let i=0;i<5;i++){const m=suave(k('familia',1.1,i*.16));if(m>0)tatu(mix(-480,-120+i*98,m),PISO-6,.5,t+i*.7,{anda:m<1,expr:i%2?'ri':'',mala:i===2})}}
 // ciclo
 if(ha('ciclo')&&!ha('vizinho')){const C=[['c1',curva([900,-330],[640,-560],[260,-420],[230,-120]),'#ffb03a'],['c2',curva([120,560],[300,420],[480,430],[560,640]),'#ff7ab0'],['c3',curva([500,1300],[300,1420],[-300,1400],[-480,900]),AM],['c4',curva([870,1330],[1120,1240],[1130,500],[1060,-60]),'#7fe05a']];for(const[n,p,c]of C)seta(p,k(n,.7),c,32)}
 chuva(t,chv,H/2-cam.y*cam.z);
}
const seta2=(x,y,a,c,al)=>no(x,y,1,a,()=>poli([[26,0],[-4,-22],[-4,-9],[-26,-9],[-26,9],[-4,9],[-4,22]],c,5),al);
function coco(x,y,e){no(x,y,e,0,()=>{oval(0,22,46,22,'#8a5a2c',7);oval(0,-4,33,20,'#99662f',7);oval(2,-28,19,15,'#a9743a',7);for(const s of[-1,1])olho(s*13,2,9,{})})}
function sofa(){rr(-150,-150,300,110,34,gr(0,-150,0,-40,'#5b7fe0','#3f5cb8'),7);rr(-140,-74,280,54,20,gr(0,-74,0,-20,'#6f92f0','#4a68c8'),7);linha([[0,-72],[0,-22]],LN,5);rr(-178,-108,56,92,24,'#4a68c8',7);rr(122,-108,56,92,24,'#4a68c8',7);for(const x of[-130,130])rr(x-9,-18,18,18,4,'#5a3522',5);no(-78,-92,1,-.2,()=>rr(-30,-28,60,56,12,AM,6))}
function termo(x,y,e,n,s,c){if(e<=0)return;no(x,y,e,0,()=>{rr(-26,-130,52,190,26,'#fff',7);oval(0,64,38,38,'#fff',7);rr(-10,56-170*n,20,170*n+4,9,c,0);oval(0,64,25,25,c,0);placa(s,0,146,46,c,BR)})}
function nivelAgua(){let y=PISO;if(ha('chuva'))y=mix(PISO,690,suave(k('chuva',2.6,.4)));if(ha('ralo'))y=mix(y,PISO,suave(k('ralo',1.5,.2)));return y}
let VX=0,VY=PISO;
function enterrado(t,y){g.save();no(-40,y+262,1,Math.sin(t*3)*.03,()=>{g.beginPath();g.rect(-200,-420,400,192);g.clip();voce(0,0,1,t,{expr:'susto',sujo:1,semSombra:1,ox:Math.sin(t*4)*.8})});g.restore();if(ha('tatu_ri')){const e=salta(k('tatu_ri',.35));no(235,y+150,[1,e],0,()=>tatu(0,0,1.05,t,{expr:'ri',dir:-1,rot:0}))}}
function pose(L){let u=L[0],an=L[0];for(const q of L)if(ha(q[0])){an=u;u=q}return{pose:u[1],expr:u[2],de:an[1],kp:de(u[0])/.22,...(u[3]||{})}}
function personagens(t,wl){
 if(ha('cai')&&!ha('arco'))return;
 let x=110,y=PISO-6,e=1;const P=pose([['ini','festa','feliz'],['pesa','sustos','susto',{oy:-.9}],['arco','festa','grita'],['firme','cintura','feliz'],['calor','cintura','feliz'],['ar_acaba','pensa','tonto',{cab:.1}],['quase','dorme','tonto',{cab:.22}],['alta','aponta','feliz',{oy:-.6}],['fresco_entra','festa','grita'],['chuva','sustos','susto',{oy:-.7}],['chapeu','aponta','feliz',{oy:-.7}],['cisterna','festa','feliz'],['escuro','sustos','susto'],['tubo','aponta','feliz',{oy:-.7}],['sol','festa','grita'],['noite','pensa','triste'],['placa','aponta','feliz',{oy:-.7}],['bateria','festa','grita'],['pergunta','cruza','nojo'],['coco','nariz','nojo'],['digestor','cintura','feliz'],['acende','festa','grita'],['adubo','cintura','feliz'],['ciclo','festa','feliz'],['economia','cintura','feliz'],['vizinho','sustos','susto',{dir:-1}],['pergunta_final','cintura','nojo',{ox:0}]]);
 if(!ha('sofa')&&!R._thumb){const c=k('cavar',2.4);x=mix(420,120,suave((c-.55)/.45));y=c<.55?-4:mix(-4,PISO-6,quica((c-.55)/.45));}
 const an=[];if(ha('pergunta')&&!ha('digestor')){const m=suave(k('banheiro',.7,.1));x=mix(110,500,m)}else if(ha('digestor')&&!ha('acende')){const m=suave(k('digestor',.7));x=mix(500,110,m);P.dir=-1}else if(ha('acende')){const m=suave(k('acende',.6,-.7));x=mix(110,-150,m);if(ha('vizinho'))x=mix(-150,300,suave(k('vizinho',.5)))}
 P.anda=(ha('pergunta')&&k('banheiro',.7,.1)>0&&k('banheiro',.7,.1)<1)||(ha('digestor')&&k('digestor',.7)<1)||(ha('acende')&&k('acende',.6,-.7)<1);
 P.lanterna=ha('escuro')&&!ha('sol')||ha('noite')&&!ha('bateria');P.pula=entre('fresco_entra','chuva')||entre('sol','noite')||entre('acende','adubo');if(ha('cai')&&!ha('calor'))P.sujo=1;
 const f=Math.max(0,PISO-wl-150);y-=f+(f>0?Math.sin(t*2.4)*8:0);VX=x;VY=y;
 // casquinha: o Seu Tatu aparece pelos cantos
 if(ha('chuva')&&!ha('ralo2')&&wl<PISO-60)tatu(-235+Math.sin(t)*14,wl+8,.95,t,{boia:1,oculos:1,rot:Math.sin(t*2.2)*.07,expr:'ri'});
 if(entre('firme','ar_acaba')){const s=suave(k('fresco',.6,.3));if(s>0)no(-600,560,s,0,()=>{oval(0,0,150,96,'#4a2a1c',8);tatu(-20,62,.9,t,{expr:'bravo',oy:0,ox:.8})})}
 if(entre('coco','digestor'))tatu(-250,PISO-6,.95,t,{expr:'bravo',cab:-.1});
 voce(x,y,e,t,P);
 if(entre('coco','digestor')){const m=salta(k('coco',.35));no(560,PISO-200+Math.sin(t*3)*8,m*1.25,Math.sin(t*4)*.08,()=>coco(0,0,1))}
 if(P.expr==='grita'&&(ha('fresco_entra')||ha('sol')))for(let i=0;i<3;i++)estrela(x-120+i*120,y-360-(i%2)*46,24,t+i);
}
// ---------- textos na tela
function sobreTela(t){const tit=(a,b,n1,n2,y=270)=>{if(!ha(n1))return;txt(a,W/2,y,112,BR,{e:.5+.5*salta(k(n1,.28)),max:960});if(ha(n2))txt(b,W/2,y+128,132,AM,{e:.5+.5*salta(k(n2,.28)),max:960})};
 if(!ha('pesa'))tit('CASA DEBAIXO','DA TERRA','titulo1','titulo2');
 const rot=[['arco','calor','ARCO'],['alta','chuva','CHAMINÉ DUPLA'],['chapeu','cisterna',"CHAPÉU + RALO"],['cisterna','escuro','CISTERNA'],['tubo','noite','TUBO DE LUZ'],['placa','pergunta','SOL GUARDADO'],['digestor','gas','BIODIGESTOR'],['gas','adubo','GÁS DE COZINHA'],['adubo','ciclo','ADUBO DO POMAR']];
 for(const[a,b,s]of rot)if(entre(a,b))txt(s,W/2,300,104,AM,{e:.5+.5*salta(k(a,.28)),max:940,rot:-.03});
 if(entre('real','ar_acaba')){placa('É REAL!',W/2,270,64,'#19a463',BR,{rot:-.04,e:salta(k('real',.3))});txt('COOBER PEDY, AUSTRÁLIA',W/2,375,54,BR,{e:salta(k('real',.3,.1)),max:960})}
 if(entre('pergunta','digestor'))txt(ha('coco')?'E O COCÔ???':'...',W/2,300,ha('coco')?140:120,ha('coco')?AM:BR,{e:.5+.5*salta(k(ha('coco')?'coco':'pergunta',.28)),rot:.03});
 if(entre('economia','vizinho')){txt('CONTA DE LUZ: ZERO',W/2,290,92,AM,{e:salta(k('economia',.3)),max:950})}
 if(ha('familia')&&!ha('pergunta_final'))txt('O VIZINHO',W/2,300,130,VM,{e:.5+.5*salta(k('familia',.28)),rot:-.03});
 if(ha('pergunta_final')){txt('VOCÊ MORARIA',W/2,270,110,BR,{e:.5+.5*salta(k('pergunta_final',.28)),max:940});txt('AQUI?',W/2,400,150,AM,{e:.5+.5*salta(k('pergunta_final',.28,.15))})}}
function capa(){txt('CASA DEBAIXO',W/2,250,122,BR,{max:980});txt('DA TERRA?',W/2,395,160,AM,{max:980})}
