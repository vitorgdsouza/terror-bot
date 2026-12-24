// Como o Papai Noel entra na sua casa? Chão y=900; sala 420..900; quarto 40..420; telhado -170..40; chaminé em x=290.
const PS=900,PQ=420,TL=-170,CHX=290,TOPO=-350;
const luzTermo=()=>0;
function trenó(x,y,e,t,o={}){no(x,y,e,o.rot||0,()=>{linha(curva([-130,-6],[-60,4],[80,4],[150,-40],16),LN,22);linha(curva([-130,-6],[-60,4],[80,4],[150,-40],16),AM,11);for(const a of[-80,50])linha([[a,-8],[a,-40]],AM,11);
 if(!o.semSaco)saco(-66,-58,o.saco??1);forma(c=>{c.moveTo(-136,-120);c.bezierCurveTo(-150,-60,-120,-30,-70,-30);c.lineTo(70,-30);c.bezierCurveTo(120,-34,134,-70,120,-96);c.bezierCurveTo(96,-66,60,-78,20,-78);c.bezierCurveTo(-40,-78,-90,-80,-136,-120)},gr(0,-120,0,-30,'#f4525a','#b3202c'),8);linha(curva([-112,-86],[-90,-50],[60,-50],[104,-66],14),AM,7)})}
function saco(x,y,e=1,rot=0){no(x,y,e,rot,()=>{presente(-34,-92,50,54,'#58a9e8','#fff',1,-.2);presente(26,-96,44,46,'#5fc46a',AM,1,.15);forma(c=>{c.moveTo(-60,-86);c.bezierCurveTo(-104,-30,-92,20,-40,22);c.lineTo(44,22);c.bezierCurveTo(96,18,104,-34,58,-86);c.quadraticCurveTo(0,-68,-60,-86)},gradR(-20,-40,130,'#c98a4e','#9a6232','#74461f'),8);linha([[-54,-80],[0,-68],[54,-80]],AM,9)})}
function pinheiro(x,y,e,t,ac){no(x,y,e,Math.sin(t*1.4)*.01,()=>{rr(-18,-50,36,54,5,'#7a5230',6);rr(-44,-16,88,20,8,'#b3202c',6);for(let i=0;i<4;i++){const w=150-i*32,b=-46-i*82;forma(c=>{c.moveTo(-w,b);c.quadraticCurveTo(-w*.5,b+18,0,b+4);c.quadraticCurveTo(w*.5,b+18,w,b);c.lineTo(0,b-132);c.closePath()},gr(-w,0,w,0,'#3fae5a','#23773c'),7)}
 const B=[[-96,-58],[-30,-52],[46,-56],[104,-60],[-70,-140],[0,-136],[66,-142],[-40,-222],[36,-224],[0,-300]];B.forEach(([a,b],i)=>{const c=['#ef3b4c','#ffd335','#58a9e8','#ff8fc0'][i%4],on=ac&&Math.sin(t*4+i*1.9)>-.2;if(on){g.save();g.globalCompositeOperation='screen';oval(a,b,44,44,gradR(a,b,44,'rgba(255,240,170,.75)','rgba(255,220,120,0)'),0);g.restore()}oval(a,b,13,13,c,4);oval(a-4,b-4,4,4,'#fff',0)});no(0,-436,1.1,0,()=>estrela(0,0,34,t,'#ffd335'))})}
function escada(){for(let i=0;i<9;i++)rr(-150+i*22,PS-(i+1)*53,46,(i+1)*53,0,i%2?'#b98a5c':'#c79a6a',5);linha([[-140,PS-150],[60,PQ+20]],LN,20);linha([[-140,PS-150],[60,PQ+20]],'#7a4a2c',11)}
function lareira(t){const f=ha('neve')?1-k('neve',.6,.35):1,cx=CHX;rr(cx-118,PS-300,236,300,10,gr(0,600,0,900,'#c9614a','#98402f'),8);for(let j=0;j<6;j++)for(let i=0;i<5;i++)rr(cx-112+i*46+(j%2)*18-9,PS-292+j*48,38,40,5,'rgba(255,220,190,.16)',0);rr(cx-136,PS-322,272,32,8,'#8a5636',7);rr(cx-78,PS-206,156,206,[70,70,0,0],'#2a141a',8);
 for(const s of[-1,1])linha([[cx-52,PS-10+s*4],[cx+52,PS-22-s*4]],LN,28);for(const s of[-1,1])linha([[cx-50,PS-10+s*4],[cx+50,PS-22-s*4]],'#8a5636',17);
 if(f>.02){for(let i=0;i<7;i++){const h=(66+Math.sin(t*13+i*2)*20)*f;forma(c=>{c.moveTo(cx-64+i*17,PS-24);c.quadraticCurveTo(cx-56+i*17,PS-24-h*1.7,cx-34+i*17,PS-24)},gr(0,PS-130,0,PS-24,'#ffe05a','#ff5a2a'),4)}}
 for(const[a,c]of[[-84,'#ef3b4c'],[0,'#3f9d5a'],[84,'#58a9e8']])no(cx+a,PS-300,1,Math.sin(t*2+a)*.05,()=>{forma(q=>{q.moveTo(-16,0);q.lineTo(-16,44);q.lineTo(-30,58);q.quadraticCurveTo(-22,76,-2,68);q.lineTo(16,52);q.lineTo(16,0);q.closePath()},c,5);rr(-20,-6,40,17,6,'#fff',5)})}
function lua(x,y){oval(x,y,92,92,gradR(x-20,y-20,120,'#fffbe0','#f0dfa0'),7);oval(x-26,y-10,17,15,'#dcc98a',0);oval(x+28,y+26,23,19,'#dcc98a',0)}
function pose(L){let u=L[0],an=L[0];for(const q of L)if(ha(q[0])){an=u;u=q}return{pose:u[1],expr:u[2],de:an[1],kp:de(u[0])/.22,...(u[3]||{})}}
function vizinhanca(t){for(const[x,h,c]of[[-1500,420,'#4a4f86'],[-1120,520,'#565b96'],[-800,380,'#4a4f86'],[760,440,'#565b96'],[1120,560,'#4a4f86'],[1480,400,'#565b96']]){rr(x-130,PS-h,260,h,4,c,6);poli([[x-160,PS-h],[x,PS-h-130],[x+160,PS-h]],'#7a3f5a',6);for(const a of[-60,50])for(let j=0;j<Math.floor(h/160);j++)rr(x+a-28,PS-h+46+j*140,56,64,5,(x+a+j)%3?'#ffe08a':'#2f3466',5);const p=curva([x-150,PS-h+8],[x-60,PS-h+44],[x+60,PS-h+44],[x+150,PS-h+8]);for(let i=1;i<24;i+=3)oval(p[i][0],p[i][1],8,8,Math.sin(t*5+i+x)>0?['#ef3b4c','#ffd335','#5fd06a','#58c4ff'][i%4]:'#59608f',3)}}
// posição vertical do Papai Noel dentro da chaminé
function yCham(){let y=TOPO+30;if(ha('entala'))y=mix(TOPO+30,TOPO+190,quica(k('entala',.35)));if(ha('desce'))y=mix(y,PS-250,suave(k('desce',.9)));return y}
function desenharMundo(cam,t){ceu('noite','noite',0,cam,t);entrar(cam);lua(cam.x*.8-300,-1010);for(const[x,y,e,v]of[[-500,-800,1,9],[420,-900,.8,13],[900,-680,1.1,7]])nuvem(((x+t*v+1600)%3200)-1600+cam.x*.3,y,e,'#8b95c8','#5f6aa8');
 vizinhanca(t);
 // chão
 g.fillStyle=gr(0,PS,0,1700,'#3f7f4a','#28503a');g.fillRect(-3000,PS,6000,1800);linha([[-3000,PS],[3000,PS]],LN,8);for(const[x,q]of TUFO)linha([[x,PS],[x-6+Math.sin(t*2+x)*4,PS-20-q*12]],'#4f9a58',5);
 poli([[-560,PS+10],[-430,PS+10],[-520,1700],[-900,1700]],'#a89a8c',6);
 const tre=ha('barulho')&&!ha('meias')?Math.sin(t*60)*5:0;g.save();g.translate(tre,0);
 // --- casa em corte
 rr(-452,20,904,PS-20,6,'#e8d3b0',12);
 // quarto
 rr(-430,40,860,PQ-46,4,gr(0,40,0,420,'#6f7fc4','#5563a6'),7);for(let i=0;i<18;i++)no(-400+i*48,80+((i*67)%240),.5,0,()=>estrela(0,0,16,t*.2+i,'#a9b6ea'));
 rr(-430,PQ-10,860,26,4,'#8a5636',7);
 no(-60,170,1,0,()=>{rr(-56,-62,112,124,8,'#fff6e0',7);rr(-46,-52,92,104,4,'#2f3a78',4);oval(18,-20,15,15,'#fff0b0',0);linha([[0,-52],[0,52]],'#fff6e0',6)});
 cama(t);
 // sala
 rr(-430,PQ+16,860,PS-PQ-16,4,gr(0,430,0,900,'#f0b879','#d9925a'),7);for(let i=0;i<9;i++)rr(-420+i*96,PQ+22,48,PS-PQ-30,0,'rgba(255,255,255,.10)',0);rr(-430,PS-14,860,26,4,'#8a5636',7);
 escada();for(let i=0;i<20;i++){const x=-420+i*44,y=PQ+34+Math.sin(i/19*Math.PI*3)*Math.sin(i)*3+18;oval(x,y,9,11,Math.sin(t*4+i)>-.2?['#ef3b4c','#ffd335','#5fd06a','#58c4ff'][i%4]:'#8a6a5a',4)}
 // telhado
 poli([[-520,44],[-372,TL],[372,TL],[520,44]],gr(0,TL,0,44,'#c8543f','#98382c'),10);for(let j=0;j<4;j++)for(let i=0;i<20;i++){const y=TL+24+j*50,w=372+(j+.5)*37;const x=-w+i*(2*w/20)+(j%2)*18;forma(c=>c.arc(x+18,y,20,0,Math.PI),null,5,'rgba(60,20,20,.45)')}
 // chaminé (corte) do topo até a lareira
 rr(CHX-84,TOPO,168,PS-300-TOPO,4,gr(CHX-84,0,CHX+84,0,'#c9614a','#a84a38'),8);for(let j=0;j<20;j++)for(const s of[-1,1])rr(CHX+s*68-14,TOPO+12+j*46,28,34,4,'rgba(255,220,190,.2)',0);rr(CHX-52,TOPO+6,104,PS-300-TOPO+90,0,'#2a141a',6);rr(CHX-104,TOPO-26,208,40,8,'#d9785e',8);rr(CHX-50,TOPO-27,100,20,4,'#2a141a',0);
 const est=ha('sala');lareira(t);
 if(!ha('neve')&&!ha('entala'))for(let i=0;i<5;i++){const u=(t*.3+i*.2)%1;oval(CHX+Math.sin(u*6+i)*22,TOPO-40-u*230,22+u*34,18+u*28,`rgba(210,215,235,${.6*(1-u)})`,0)}
 pinheiro(-292,PS-8,.98,t,1);
 // mesinha com biscoito e leite
 no(-104,PS-10,1,0,()=>{rr(-56,-104,112,14,6,'#a9623a',6);for(const a of[-42,42])rr(a-6,-92,12,92,3,'#8a4a2c',5);const com=ha('come')?Math.min(6,Math.floor(de('come')/.45)+1):0;oval(-14,-108,38,9,'#fff',5);for(let i=0;i<6-com;i++)oval(-32+(i%3)*18,-118-Math.floor(i/3)*12,13,9,'#c98a3c',4);rr(28,-146,24,42,4,'rgba(255,255,255,.85)',5);if(!ha('gordo'))rr(31,-134,18,28,2,'#fff',0)});
 if(ha('arvore')){const e=salta(k('arvore',.3));presente(-352,PS-10,70,66,'#58a9e8','#fff',e);presente(-268,PS-10,84,54,'#ef3b4c',AM,salta(k('arvore',.3,.15)));presente(-308,PS-66,56,44,'#5fc46a','#fff',salta(k('arvore',.3,.3)))}
 // brinquedos no chão
 if(ha('escuro'))for(let i=0;i<9;i++)rr(-60+i*30+(i%2)*8,PS-28,24,16,3,['#ef3b4c','#ffd335','#58a9e8','#5fd06a'][i%4],4);
 // porta da frente (à esquerda)
 {const ab=ha('porta')?suave(k('porta',.4))*(1):0;if(ab>0){rr(-462,PS-300,34,290,3,'#1d2350',0);no(-430,PS-300,[1,1],0,()=>poli([[-30,0],[-30-150*ab,26],[-30-150*ab,316],[-30,290]],'#3f9d5a',8))}else rr(-466,PS-300,40,290,6,'#3f9d5a',8);if(ab<=0)oval(-446,PS-150,8,8,AM,4)}
 cachorro(t);
 g.restore();
 // telhado: trenó e renas
 telhado(t);
 dentro(t);
 // escuridão da casa
 {const n=ha('amigo2')&&!0?0:.42;g.save();g.beginPath();g.rect(-430,40,860,PS-52);g.clip();const fx=ha('neve')?0:1;const G=g.createRadialGradient(-292,650,60,-200,680,620);G.addColorStop(0,'rgba(14,12,50,.05)');G.addColorStop(1,`rgba(14,12,50,${ha('neve')?.3:.26})`);g.fillStyle=G;g.fillRect(-440,30,880,880);g.restore();if(!ha('neve')){g.save();g.globalCompositeOperation='screen';g.fillStyle=gradR(CHX,PS-70,300,`rgba(255,150,60,${.5+Math.sin(t*11)*.06})`,'rgba(255,120,40,0)');g.fillRect(0,PS-380,430,370);g.restore()}}
 if(ha('tijolinho')&&de('tijolinho')<1.1)no(-6,PS-420,salta(k('tijolinho',.2)),-.08,()=>txt('AAAI!',0,0,96,VM));
 if(ha('latido')&&!ha('osso'))for(let i=0;i<3;i++)no(70-i*4,PS-240-i*46,salta(k('latido',.2,i*.12)),-.1+i*.1,()=>txt('GRRR',0,0,40+i*8,AM));
}
const _z=(x,y,t)=>{for(let i=0;i<3;i++){const u=(t*.4+i*.33)%1;txt('z',x+u*50,y-u*90,30+u*26,'#dfe6ff',{al:1-u})}};
function cama(t){const ac=ha('barulho')&&!ha('meias'),fora=ha('crianca');no(-290,PQ-12,1,0,()=>{rr(-130,-150,24,150,8,'#8a5636',6);rr(-112,-72,250,60,12,'#fff6e6',7);oval(-70,-88,44,24,'#fff',6);if(!fora){no(-66,-108,.52,ac?0:-.0,()=>{const L=LOOKS.crianca;cabeloTras(L);oval(0,0,72,68,gradR(-20,-10,110,L.pele,L.pele,L.pele2),7);cabeloFrente(L);if(ac){for(const s of[-1,1])olho(s*28,4,20,{ox:.6,oy:-.8});oval(0,44,11,13,'#7a1f2b',5)}else{for(const s of[-1,1])forma(c=>c.arc(s*28,8,14,.2,2.94),null,6);forma(c=>{c.moveTo(-10,40);c.quadraticCurveTo(0,48,10,40)},null,5)}});if(!ac)_z(-20,-150,t)}forma(c=>{c.moveTo(-40,-86);c.bezierCurveTo(20,-112-(fora?-22:0),90,-104+(fora?20:0),142,-80);c.lineTo(142,-24);c.lineTo(-40,-24);c.closePath()},gr(0,-110,0,-20,'#ff8fb0','#d95a86'),7);for(let i=0;i<4;i++)no(-8+i*38,-56+(i%2)*14,.5,0,()=>estrela(0,0,17,0,'#ffe58a'))})}
function telhado(t){const v=suave(k('pousa',1.1)),x0=mix(-1500,-70,v),y0=mix(-900,TL-2,v),r=mix(.28,0,v),m=ha('meias')?k('meias',.25):0,susto=ha('barulho')&&!ha('meias');
 if(ha('voa'))return partida(t);
 no(x0,y0,1,r,()=>{const bt=ha('barulho')&&!ha('meias')?Math.abs(Math.sin(t*16))*16:0;for(const i of[3,2,1,0]){rena(44+i*52+(i%2?0:0),-14-((i%2)*7)-bt*(i%2),.52,t+i,{anda:v<1||bt>0,meia:m?clamp(k('meias',.3,i*.12)):0,susto,voa:v<1})}linha([[-40,-60],[230,-80]],'#7a4a2c',6);trenó(-160,0,.92,t,{semSaco:ha('saco')});if(v<1||!ha('sobe'))noel(-150,-46,.66,t,{pose:ha('barulho')?(ha('meias')?'festa':'sustos'):'festa',expr:ha('barulho')&&!ha('meias')?'susto':'feliz',semSombra:1})});
 if(ha('barulho')&&!ha('meias'))for(let i=0;i<4;i++)no(-250+i*170,TL-240-(i%2)*70,salta(k('barulho',.2,i*.1)),(i%2?.12:-.12),()=>txt(['TOC!','TUM!','PLAC!','TOC!'][i],0,0,62,[AM,VM,BR,AM][i]));}
function dentro(t){const y=yCham();
 if(ha('sobe')&&!ha('entala')){const v=suave(k('sobe',.6));noel(mix(-150,CHX,v),mix(TL-46,TOPO-22,v),.72,t,{pose:'segura',expr:'feliz',anda:v<1,oy:.6,semSombra:1})}
 if(ha('saco')&&!ha('sala')){const v=quica(k('saco',.9));saco(CHX,mix(TOPO-120,PS-60,v),.5)}
 if(ha('entala')&&!ha('sala')){const pr=!ha('desce'),mur=ha('murcha')?suave(k('murcha',.35)):0,des=k('desce',.9),bal=pr&&!mur?Math.sin(t*22)*4:0;
  if(ha('fogo')){const h=Math.sin(t*20)*3;noel(CHX+h,PS-258,.62,t,{pose:'sustos',expr:'susto',sx:.8,oy:.9,semSombra:1,fuligem:.6,rot:Math.sin(t*9)*.05});for(let i=0;i<4;i++){const u=(t*.9+i*.25)%1;oval(CHX+Math.sin(i*5+t*3)*26,PS-250-u*110,10+u*15,9+u*12,`rgba(120,115,130,${.8*(1-u)})`,3)}}
  else{noel(CHX+bal,y+150-(pr?0:0),.72,t,{pose:pr?(mur?'nariz':'sustos'):'festa',expr:pr?(mur?'forca':'susto'):'grita',sx:mix(1,.66,mur),sy:mix(1,1.12,mur),barr:mix(1.15,.8,mur),semSombra:1,fuligem:des*.6});if(!pr&&des<1)for(let i=0;i<4;i++)linha([[CHX-34+i*22,y-200],[CHX-34+i*22,y-90]],'rgba(255,255,255,.5)',5)}}
 if(ha('neve')&&de('neve')<1.7){for(let i=0;i<26;i++){const u=(de('neve')*1.5+i*.04)%1,x=CHX+Math.sin(i*7)*38;oval(x,mix(PS-330,PS-20,u),11+i%5*2,11+i%5*2,'#f4fbff',4)}for(let i=0;i<6;i++){const u=clamp((de('neve')-.4)/1.1-i*.05);if(u>0&&u<1)oval(CHX+(i-2.5)*36*u*1.8,PS-70-u*150,34*(1-u*.4)*salta(u*4),28*salta(u*4),`rgba(235,242,250,${1-u})`,4)}}
 if(ha('neve'))oval(CHX,PS-14,74*suave(k('neve',.8,.3)),17,'#f4fbff',5);
 if(ha('voa'))return;
 if(ha('sala')){const P=pose([['ini','festa','feliz'],['sala','festa','feliz',{fuligem:.55,dir:-1}],['cao','sustos','susto',{fuligem:.55,dir:-1}],['osso','segura','feliz',{fuligem:.55,dir:-1}],['amigo','festa','grita',{fuligem:.5}],['escuro','pensa','tonto',{fuligem:.45,dir:-1}],['tijolinho','sustos','grita',{fuligem:.45,dir:-1}],['guia','segura','feliz',{fuligem:.4,dir:-1}],['arvore','aponta','feliz',{fuligem:.3,dir:-1}],['biscoito','festa','feliz',{fuligem:.3,dir:1}],['come','nariz','mastiga',{fuligem:.25,dir:1}],['gordo','cintura','feliz',{fuligem:.25,dir:1}],['naocabe','sustos','susto',{fuligem:.25,dir:1}],['crianca','sustos','susto',{fuligem:.25,dir:-1,oy:-.4}],['shh','nariz','feliz',{fuligem:.25,dir:-1,oy:-.4}],['porta','festa','feliz',{fuligem:.4,dir:-1}]]);
  let x=CHX-40;const vai=(ev,a,b,d=.8,at=0)=>{if(ha(ev)){const u=k(ev,d,at);x=mix(a,b,suave(u));if(u>0&&u<1)P.anda=1}};vai('sala',CHX,190,.4);vai('escuro',190,130,.5);vai('tijolinho',130,60,.3);vai('guia',60,-70,1.1);vai('arvore',-70,-170,.5);vai('biscoito',-170,-196,.3);vai('naocabe',-196,196,.9);vai('crianca',196,215,.3);vai('porta',215,-640,1.7,.15);
  const b=ha('come')?mix(1,1.42,suave(k('come',2.4))):1;P.barr=b;if(ha('tijolinho')&&!ha('guia'))P.pula=1;if(ha('saco2')){}
  const ex2=ha('naocabe')&&!ha('crianca');if(ex2&&k('naocabe',.9)>=1){P.rot=Math.sin(t*16)*.04;P.expr='forca'}
  if(ha('sala')&&!ha('arvore'))no(x+70,PS-34,.62,0,()=>saco(0,0,1));if(ha('arvore')&&!ha('voa'))no(x+(P.dir===-1?74:-74),PS-20,.3,0,()=>saco(0,0,1));
  if(P.pose==='segura'&&ha('osso')&&!ha('amigo'))P.mao=()=>no(12,-8,.8,Math.sin(t*5)*.2,osso);if(P.pose==='nariz'&&ha('come')&&!ha('gordo'))P.mao=()=>oval(6,-6,14,10,'#c98a3c',4);
  noel(x,PS-10,.98,t,P)}
 if(ha('crianca')){const e=suave(k('crianca',.5)),dn=0;voce(mix(60,-40,e),mix(PQ+30,PS-6*53,e),.6,t,{look:'crianca',pose:ha('shh')?'festa':'sustos',expr:ha('shh')?'feliz':'susto',dir:1,semSombra:1,oy:.7})}}
function cachorro(t){if(!ha('cao')){caramelo(-10,PS-12,.9,t,{expr:'dorme',dir:1});if(!ha('sala'))_z(90,PS-90,t);return}
 let x=-30,dir=1,an=0;if(ha('guia')){const u=k('guia',1.1);x=mix(-30,-210,suave(u));dir=-1;an=u<1}if(ha('biscoito')){dir=1;x=20;an=k('biscoito',.5)<1;x=mix(-210,30,suave(k('biscoito',.5)))}if(ha('porta')){const u=k('porta',1.5,.35);x=mix(30,-330,suave(u));dir=-1;an=u>0&&u<1}
 const br=!ha('osso');caramelo(x,PS-12,.92,t,{expr:br?'bravo':'feliz',dir,anda:an,pula:entre('amigo','escuro')||ha('voa'),gorro:ha('amigo')?salta(k('amigo',.35)):0,osso:entre('amigo','guia')})}
function partida(t){const u=suave(k('voa',3.2)),p=curva([-300,-320],[-60,-620],[300,-760],[1100,-1180]),z=em(p,u);no(z[0],z[1],.9,-.32,()=>{for(const i of[3,2,1,0])rena(80+i*74,-14-(i%2)*8,.56,t+i,{anda:1,meia:1,voa:1});linha([[0,-60],[330,-84]],'#7a4a2c',6);trenó(-140,0,1,t,{saco:.5});noel(-120,-46,.72,t,{pose:'festa',expr:'grita',barr:1.4,semSombra:1})});for(let i=0;i<22;i++){const q=Math.max(0,u-i*.018),w=em(p,q);if(q>0)estrela(w[0]-150+Math.sin(i*5)*40,w[1]+30+Math.cos(i*3)*40,12+i%4*4,t+i)}}
function sobreTela(t){
 if(!ha('barulho')){if(ha('titulo1'))txt('COMO O PAPAI NOEL',W/2,200,100,BR,{e:.5+.5*salta(k('titulo1',.28)),max:980});if(ha('titulo2'))txt('ENTRA NA SUA CASA?',W/2,318,104,AM,{e:.5+.5*salta(k('titulo2',.28)),max:980})}
 const rot=[['meias','sobe','CASCO DE MEIA',AM],['entala','saco','ENTALOU!',VM],['murcha','fogo','MURCHA A BARRIGA!',AM],['fogo','neve','TÁ ACESA!',VM],['neve','sala','NEVE DO POLO NORTE',AM],['cao','osso','O CARAMELO',VM],['amigo','escuro','AMIZADE FEITA',AM],['tijolinho','guia','PEÇA NO CHÃO!',VM],['guia','arvore','CÃO-GUIA',AM],['arvore','biscoito','MISSÃO CUMPRIDA!',AM],['come','naocabe','SÓ MAIS UM...',BR],['naocabe','porta0','NÃO CABE MAIS!',VM],['crianca','porta','FOI PEGO!',VM],['porta','real','PELA PORTA!',AM]];
 for(const[a,b,s,c]of rot)if(entre(a,b))txt(s,W/2,220,104,c,{e:.5+.5*salta(k(a,.28)),max:950,rot:-.03});
 if(entre('real','pergunta_final')){placa('É REAL!',W/2,200,64,'#19a463',BR,{rot:-.04,e:salta(k('real',.3))});txt('RADAR DO PAPAI NOEL, DESDE 1955',W/2,310,54,BR,{e:salta(k('real',.3,.1)),max:900});no(W/2,1180,salta(k('real',.35,.15))*1.0,0,()=>{oval(0,0,190,190,'#0f3a2a',12);for(const r of[60,120,175])oval(0,0,r,r,null,4,0,'#3fd07a');linha([[-180,0],[180,0]],'#3fd07a',3);linha([[0,-180],[0,180]],'#3fd07a',3);const a=t*2.4;g.save();g.globalAlpha=.5;g.beginPath();g.moveTo(0,0);g.arc(0,0,182,a-.7,a);g.closePath();g.fillStyle='#4ff08a';g.fill();g.restore();linha([[0,0],[Math.cos(a)*182,Math.sin(a)*182]],'#b0ffcf',6);no(-110+k('real',4)*200,60-k('real',4)*130,.34,0,()=>{trenó(-60,0,1,t);rena(120,0,.7,t,{anda:1})})})}
 if(ha('pergunta_final')){txt('O QUE VOCÊ GANHOU',W/2,200,96,BR,{e:.5+.5*salta(k('pergunta_final',.28)),max:980});txt('DO PAPAI NOEL?',W/2,318,120,AM,{e:.5+.5*salta(k('pergunta_final',.28,.15)),max:980})}}
function capa(t){txt('COMO O PAPAI NOEL',W/2,190,110,BR,{max:1010});txt('ENTRA NA SUA CASA?',W/2,318,116,AM,{max:1010})}
