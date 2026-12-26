// v2 (26/12, Vitor: "os braços não aparecem, tá muito parado, preciso dele dinâmico"): ação contínua, um acontecimento a cada 2 a 3 s.
// E se você plantasse uma horta na Lua? Chão y=0 (poeira da Lua), regolito embaixo. Domo de raio 400 em x=0 com o canteiro (x -290..290),
// reciclador de água em x 230..330. Cratera do polo sul à esquerda (fundo x=-1300, y=330, gelo na sombra), painel solar na borda (x=-880).
const DR=400,BED=-50,RX=230;
const PERFIL=[[-3600,0],[-1850,0],[-1750,-60],[-1610,110],[-1450,285],[-1300,330],[-1150,288],[-1010,110],[-900,-170],[-800,-120],[-620,0],[3600,0]];
const supY=x=>{for(let i=1;i<PERFIL.length;i++)if(x<=PERFIL[i][0]){const[a,b]=PERFIL[i-1],[c,d]=PERFIL[i];return mix(b,d,(x-a)/(c-a))}return 0};
const CANO=[[-1300,300],[-1130,250],[-1000,90],[-905,-120],[-800,-100],[-640,-8],[-390,-8],[-300,-30]];
const CABO=[[-880,-240],[-760,-80],[-600,-6],[-405,-6]];
const _rL=rnd(21),ESTR=Array.from({length:140},()=>[_rL(),_rL(),_rL()]),BURAC=Array.from({length:26},()=>[-3200+_rL()*6400,_rL()]),PEDL=Array.from({length:160},()=>[-3300+_rL()*6600,40+_rL()*1500,6+_rL()*20,_rL()]);
function ceuLua(cam,t){g.fillStyle=gr(0,0,0,H,'#04040e','#141634');g.fillRect(0,0,W,H);
 for(const[a,b,c]of ESTR){const x=((a*W*1.6-cam.x*.06)%(W*1.6)+W*1.6)%(W*1.6)-W*.3,y=b*H*.8;g.globalAlpha=.4+.5*Math.abs(Math.sin(t*1.5+c*20));oval(x,y,1.5+c*2.5,1.5+c*2.5,'#fff',0)}g.globalAlpha=1;
 // a Terra, longe
 no(W*.84-cam.x*.03,600,.8,0,()=>{oval(0,0,92,92,gradR(-30,-30,120,'#8fd4ff','#2f7fd0','#1d4f9a'),6);for(const[a,b,r]of[[-30,-20,30],[22,26,24],[40,-36,16]])oval(a,b,r,r*.7,'#5fbf5a',0);oval(-8,40,46,10,'rgba(255,255,255,.7)',0);oval(10,-58,38,9,'rgba(255,255,255,.7)',0)})}
function sol(cam,t,al){if(al<=0)return;no(W*.14-cam.x*.03,mix(470,560,1-al),1,t*.1,()=>{g.globalAlpha*=al;for(let i=0;i<12;i++)no(0,0,1,i*.5236,()=>poli([[70,-10],[104,0],[70,10]],'#ffe58a',4));oval(0,0,62,62,gradR(-14,-14,80,'#fffbe0','#ffd84a'),6)})}
function chao(t){g.beginPath();g.moveTo(-3600,3600);for(const[x,y]of PERFIL)g.lineTo(x,y);g.lineTo(3600,3600);g.closePath();g.fillStyle=gr(0,-200,0,1600,'#b9b6c0','#8d8a96','#5f5c6a');g.fill();
 g.save();g.clip();for(const[x,y,r,q]of PEDL)oval(x,y,r*1.3,r*.8,q<.5?'#a19eab':'#6f6c7a',3,q*3,'rgba(30,25,40,.45)');
 for(const y of[420,900])linha(Array.from({length:150},(_,i)=>[-3600+i*50,y+Math.sin(i*.7+y)*16]),'rgba(40,35,50,.35)',6);g.restore();
 linha(PERFIL,LN,8);linha(PERFIL.map(([x,y])=>[x,y+7]),'#d6d3dc',6);
 for(const[x,q]of BURAC)if(x>-1900&&x<-560)continue;else no(x,2,.5+q,0,()=>{oval(0,0,70,13,'#9693a0',5);oval(0,-2,52,8,'#7a7786',0)});
 // sombra eterna dentro da cratera
 g.save();g.beginPath();g.moveTo(-1750,-60);for(const[x,y]of PERFIL.slice(3,8))g.lineTo(x,y);g.lineTo(-1010,110);g.closePath();g.fillStyle='rgba(6,8,26,.62)';g.fill();g.restore();
 // gelo no fundo
 const bri=ha('gelo')?1:.45;for(const[x,y,r]of[[-1440,300,46],[-1370,318,40],[-1300,322,52],[-1230,312,42],[-1170,296,34]])oval(x,y,r,r*.42,`rgba(200,235,255,${bri})`,4,0,'#5f8fb8');
 if(ha('gelo')&&!ha('cano'))for(let i=0;i<4;i++)estrela(-1420+i*80,270+(i%2)*30,16,t+i)}
function domo(t){const e=salta(k('domo',.6));if(e<=0)return;no(0,0,e,0,()=>{forma(q=>q.arc(0,0,DR,Math.PI,2*Math.PI),'rgba(170,220,255,.18)',9);for(const a of[.3,.68])forma(q=>q.ellipse(0,0,DR*a,DR,0,Math.PI,2*Math.PI),null,4,'rgba(210,240,255,.45)');linha([[-DR*.94,-140],[DR*.94,-140]],'rgba(210,240,255,.45)',4);forma(q=>q.arc(0,0,DR-40,3.5,4.2),null,10,'rgba(255,255,255,.5)');rr(-DR-14,-14,2*DR+28,22,8,'#7d8797',6)});
 if(ha('ar')&&!ha('agua_q'))bolhas(-150,-30,t,5,260,10),bolhas(150,-40,t+1,5,260,10)}
function planta(x,y,s,t,mur=0,i=0){if(s<=0.01)return;const v=mc('#4fc04a','#a08a4a',mur),v2=mc('#2f8a35','#6d5a2c',mur);no(x,y,s,Math.sin(t*1.6+i)*.05+mur*.5*(i%2?1:-1),()=>{linha([[0,0],[0,-50]],LN,13);linha([[0,0],[0,-50]],v2,6);
  for(const[a,b,r,rot]of[[-22,-44,24,-.6],[22,-48,24,.6],[0,-70,22,0]])no(a,b,1,rot+mur*.8*(a<0?-1:1),()=>forma(q=>{q.moveTo(0,r*.9);q.bezierCurveTo(-r*1.1,r*.2,-r*.8,-r,0,-r);q.bezierCurveTo(r*.8,-r,r*1.1,r*.2,0,r*.9)},gr(0,-r,0,r,v,v2),5))})}
function canteiro(t){const e=suave(k('cava',1.2));if(e<=0)return;rr(-290,BED,580*e,52,12,gr(0,BED,0,0,'#a9a5b2','#7f7b8a'),6);if(e<1)return;for(let i=0;i<9;i++)oval(-250+i*62,BED+20,10,5,'rgba(60,55,70,.35)',0);
 if(ha('seca')&&!ha('estufa'))for(let i=0;i<7;i++){const u=(t*1.2+i/7)%1;oval(-240+i*80,BED-30-u*190,10+u*20,10+u*20,`rgba(230,230,240,${.6*(1-u)})`,0)}
 for(let i=0;i<7;i++){const x=-240+i*80;let s=ha('broto')?.42*salta(k('broto',.3,i*.07)):0,mur=0;
  if(ha('seca'))mur=suave(k('seca',.5,i*.05));if(ha('estufa')){mur=1-suave(k('estufa',.6,1));}
  if(ha('rega'))s=mix(.42,1.05,salta(k('rega',.45,i*.12)));if(entre('noite','led'))mur=.9*suave(k('noite',.7,.2+i*.05));if(ha('led'))s=1.05*(1+.07*Math.sin(t*9+i));
  let X=x,Y=BED,q=0;if(ha('aspira')&&!ha('cospe')){q=clamp(k('aspira',1.6)*1.7-(6-i)/7*.7);X=mix(x,300,suave(q));Y=mix(BED,-70,q)-Math.sin(q*3.1)*120;s*=1-q*.85;if(q>=1)s=0}
  if(ha('cospe'))s=1.05*salta(k('cospe',.4,.5+i*.1));if(q>0&&s>0)no(X,Y,1,q*9,()=>planta(0,40,s,t,0,i));else planta(X,Y,s,t,mur,i)}}
// ---------- veículos e ferramentas
const pa=()=>{linha([[-6,-70],[4,64]],LN,16);linha([[-6,-70],[4,64]],'#c98a4a',8);poli([[-16,60],[24,56],[22,104],[4,122],[-16,106]],'#c3ccd8',5)};
const picareta=()=>{linha([[0,-92],[0,56]],LN,16);linha([[0,-92],[0,56]],'#c98a4a',8);linha(curva([-62,-70],[-30,-104],[30,-104],[62,-70],10),LN,24);linha(curva([-62,-70],[-30,-104],[30,-104],[62,-70],10),'#c3ccd8',13)};
const mangueira=()=>{rr(0,-12,54,24,8,'#ffd335',5);rr(48,-16,16,32,5,'#c3ccd8',5)};
function jipe(x,y,rot,t,o={}){no(x,y,1,rot,()=>{if(o.gelo)no(-70,-104,1,Math.sin(t*9)*.04,()=>{poli([[-92,0],[-104,-90],[-40,-150],[58,-138],[96,-60],[84,0]],gr(0,-150,0,0,'#e8fbff','#8fd0ee'),7);linha([[-60,-30],[-40,-110]],'#fff',9);linha([[20,-20],[40,-100]],'rgba(255,255,255,.7)',6);linha([[-104,-40],[96,-40]],'#c98a4a',9)});
 if(!o.vazio)voce(40,-60,.62,t,{look:'astronauta',expr:o.expr||'grita',bracos:o.maoalta?[-2.2,-1.75,-.94,-1.4]:[.6,.1,.5,-.1],semSombra:1,rot:Math.sin(t*12)*.04});
 rr(-170,-104,330,44,14,'#ff8a34',7);rr(-150,-74,300,26,8,'#7d8797',6);rr(118,-150,12,50,4,'#c3ccd8',5);oval(162,-84,12,14,'#fffbd0',5);linha([[-160,-100],[-160,-190]],LN,9);poli([[-160,-190],[-110,-176],[-160,-160]],'#4fc04a',5);
 for(const a of[-108,108])no(a,-38,1,t*(o.para?0:9),()=>{oval(0,0,46,46,'#3a3c48',7);oval(0,0,24,24,'#c3ccd8',5);for(let i=0;i<6;i++)no(0,0,1,i*1.047,()=>rr(-5,-46,10,14,2,'#6d7182',3))})})}
const poeirao=(x,y,q,n=14,R=170)=>{if(q<=0||q>=1)return;for(let i=0;i<n;i++){const a=i/n*Math.PI,r=R*(1-(1-q)**2)*(.6+.4*((i*7)%5)/5);oval(x-Math.cos(a)*r,y-Math.sin(a)*r*.7,34*(1-q)+8,30*(1-q)+8,`rgba(190,186,200,${.95*(1-q)})`,0)}};

function poca(t){if(!ha('demais'))return;const y=-Math.min(190,de('demais')*62);g.save();g.beginPath();g.arc(0,0,DR-6,Math.PI,2*Math.PI);g.closePath();g.clip();agua(-DR,DR,y,0,t,['#7fd6f5','#2f8fc6']);g.restore()}
// onde está o jipe: [x, y, rotação, no ar?]
function rota(t){if(ha('volta')){const u=suave(k('volta',1.7)),x=mix(-1240,-640,u);if(u<1){return[x,mix(330,0,u)-Math.sin(u*Math.PI)*620,mix(-.5,.25,u),1]}return[-640,supY(-640),0,0]}
 if(ha('cratera')){const u=k('cratera',1.3);if(u<1){const q=u*u*(3-2*u);return[mix(-900,-1400,q),mix(-170,318,q*q)-Math.sin(q*Math.PI)*190,-mix(-.1,.0,q)-.35*Math.sin(q*3.1),1]}return[-1400,318,.12,0]}
 const u=k('jipe',Math.max(.9,entreDur('jipe','cratera'))),x=mix(-520,-900,u),h=Math.abs(Math.sin(u*12))*46*(1-u*.4);return[x,supY(x)-h,Math.atan2(supY(x+40)-supY(x-40),80)*.8+Math.sin(u*24)*.08,h>14]}
function entreDur(a,b){try{return Math.max(.5,evento(b)-evento(a))}catch(_){return 2}}
function heroi(t){
 const V=(x,y,o)=>voce(x,y,.85,t,{look:'astronauta',...o}),cic=(f)=>Math.sin(t*f);
 if(!ha('cava')){const u=clamp(t/Math.max(.6,evento('cava'))),x=mix(-1050,-350,u),h=Math.abs(Math.sin(u*Math.PI*3))*150;poeirao(-350,0,k('cava',.5),12,120);return V(x,-h,{expr:'grita',bracos:h>40?[-2.4,-1.9,-.8,-1.2]:[1.9,1.2,.9,.2],rot:cic(4)*.06,semSombra:h>10,mao:pa,maoRot:-.6})}
 if(!ha('po')){const c=(t*2.4)%1,s=Math.sin(c*6.283);for(let i=0;i<9;i++){const u=(t*2.4+i*.11)%1;oval(-290+u*260+i*8,-20-Math.sin(u*3.1)*(130+i*12),9+i%3*4,9+i%3*4,'#a19eab',4)}return V(-370,0,{expr:'feliz',bracos:[1.2+s*.5,.3+s*.5,1.0+s*.55,.35+s*.6],rot:s*.12,mao:pa,maoRot:-.5+s*.5})}
 if(!ha('brota')){const q=k('espirro',.5);poeirao(-350,-120,k('po',.9),18,230);poeirao(-330,-190,q,16,200);const x=-370-(ha('espirro')?90*suave(q):0);return V(x,ha('espirro')?-Math.sin(q*3.1)*110:0,{expr:ha('espirro')?'grita':'nojo',sujo:1,bracos:ha('espirro')?[2.9,3.1,.1,-.1]:[1.9,-1.1+cic(20)*.2,.95,-2.05+cic(20)*.2],rot:ha('espirro')?-.35*Math.sin(q*3.1):cic(26)*.05})}
 if(!ha('seca')){const D=Math.max(1,entreDur('brota','broto')),u=k('brota',D),x=mix(-440,235,u),h=u<1?Math.abs(Math.sin(u*Math.PI*7))*70:Math.abs(Math.sin(t*6))*110;for(let i=0;i<7;i++){const q=(u*735-40-i*80)/60;if(q>0&&q<1)oval(-240+i*80+20*(1-q),mix(-170,BED-4,q*q),8,6,'#a0763e',4);else if(q>=1&&!ha('broto'))oval(-240+i*80,BED-6,8,6,'#a0763e',4)}if(u<1)return V(x,-h,{expr:'feliz',semSombra:1,bracos:[1.9,1.2,.5+cic(16)*.35,.1+cic(16)*.5],rot:cic(8)*.06});return V(x,-h,{expr:'grita',bracos:[-2.2+cic(12)*.3,-1.75,-.94-cic(12)*.3,-1.4],semSombra:h>10,rot:cic(8)*.1,dir:u<1?1:-1})}
 if(!ha('estufa')){const w=Math.sin(t*3.4);return V(w*330,-Math.abs(Math.sin(t*10))*24,{expr:'susto',dir:Math.cos(t*3.4)>0?1:-1,anda:1,bracos:[-2.6+cic(22)*.4,-1.5,-.5+cic(22)*.4,-1.5]})}
 if(!ha('jipe')){const s=Math.sin(t*13);no(-520,0,1,0,()=>{linha([[60,-14],[130,-14]],LN,20);linha([[60,-14],[130,-14]],'#5fd0c4',11);rr(-26,-70,70,70,8,'#ff5a4a',6);rr(2,-96+s*26,14,60,3,'#c3ccd8',5);rr(-30,-106+s*26,78,16,7,'#ffd335',5)});return V(-600,0,{expr:'bravo',bracos:[.9+s*.3,.45+s*.35,.8+s*.3,.3+s*.4],rot:.1+s*.09})}
 if(!ha('gelo')){const[x,y,r,ar]=rota(t);if(!ar||1)for(let i=0;i<6;i++){const u=(t*2.2+i/6)%1;oval(x+(ha('cratera')?120:150)+u*170,y-10-u*70,12+u*30,12+u*26,`rgba(190,186,200,${.7*(1-u)})`,0)}g.save();g.translate(x,y);g.scale(-1,1);jipe(0,0,-r,t,{maoalta:ar,expr:ar?'susto':'grita'});g.restore();return}
 if(!ha('volta')){g.save();g.translate(-1480,318);g.scale(-1,1);jipe(0,0,0,t,{vazio:1,para:1});g.restore();const c=(t*2.2)%1,s=c<.6?-1+c/.6*.4:mix(-.6,1,(c-.6)/.4),b=Math.floor(de('gelo')*2.2);
  no(-1140,300,1,(c<.12?Math.sin(t*80)*.04:0),()=>{const e=Math.max(.7,1-b*.05);poli([[-92*e,6],[-104*e,-96],[-40*e,-168],[58*e,-154],[96*e,-66],[84*e,6]],gr(0,-150,0,0,'#e8fbff','#8fd0ee'),7);for(let i=0;i<Math.min(5,b+1);i++)linha([[-80+i*30,-60],[-60+i*32,-90+i%2*30],[-40+i*30,-50]],'#4f9ac0',5)});
  if(c<.35)for(let i=0;i<9;i++){const u=c/.35,a=-2.6+i*.26;no(-1210+Math.cos(a)*u*190,200+Math.sin(a)*u*190+u*u*120,1-u*.6,u*8+i,()=>poli([[-14,8],[0,-16],[14,10]],'#d8f5ff',4))}
  return V(-1310,322,{expr:c<.3?'grita':'bravo',lanterna:1,bracos:[mix(.4,-1.6,(1-s)/2),mix(.2,-1.2,(1-s)/2),mix(.35,-1.3,(1-s)/2),mix(.1,-.9,(1-s)/2)],rot:s*.12,mao:picareta,maoRot:mix(1.1,-.5,(1-s)/2)})}
 if(!ha('rega')){const[x,y,r]=rota(t),u=k('volta',1.7);poeirao(-640,0,k('volta',.6,1.7),14,220);jipe(x,y,r,t,{gelo:1,maoalta:u<1,para:u>=1,expr:'grita'});if(u<1)for(let i=0;i<5;i++)linha([[x-230-i*26,y-130+i*44],[x-330-i*40,y-100+i*52]],'rgba(255,255,255,.55)',6);return}
 if(!ha('noite')){jipe(-640,supY(-640),0,t,{gelo:!1,vazio:1,para:1});const w=k('rega',1.5)<1?mix(-330,235,suave(k('rega',1.5))):235*Math.cos((de('rega')-1.5)*1.6);for(let i=0;i<16;i++){const u=(t*2.4+i/16)%1;gota(w+(k('rega',1.5)<1||Math.sin((de('rega')-1.5)*1.6)<0?1:-1)*(80+u*150),-130-Math.sin(u*2.7)*70+u*u*150,7)}linha(curva([w+30,-100],[w-60,10],[-300,-10],[-400,-6],16),LN,15);linha(curva([w+30,-100],[w-60,10],[-300,-10],[-400,-6],16),'#4fc04a',8);return V(w,0,{expr:'grita',anda:1,dir:k('rega',1.5)<1||Math.sin((de('rega')-1.5)*1.6)<0?1:-1,bracos:[.7,.0,.5+cic(14)*.12,-.15+cic(14)*.12],mao:mangueira})}
 if(!ha('led'))return V(-60+cic(46)*5,0,{expr:'susto',lanterna:1,bracos:[1.0,.0+cic(40)*.1,2.1,3.0+cic(40)*.1],rot:cic(44)*.03,look:'astronauta'});
 if(!ha('aspira')){const d=t*7.5;return V(-90+Math.sin(d*.5)*90,-Math.abs(Math.sin(d))*60,{expr:ha('robo')?'susto':'feliz',bracos:ha('robo')?[-2.2,-1.75,-.94,-1.4]:[-2.2+Math.sin(d)*.7,-1.75+Math.sin(d)*.5,-.94+Math.sin(d)*.7,-1.4+Math.sin(d)*.5],rot:Math.sin(d)*.14,semSombra:1})}
 if(!ha('botao')){const u=k('aspira',.5);linha([[-300,-60],[-300,-220]],LN,18);linha([[-300,-60],[-300,-220]],'#7d8797',10);return V(mix(-120,-120,u),mix(0,-170,suave(u))+cic(30)*9,{expr:'grita',rot:mix(0,1.45,suave(u))+cic(24)*.07,bracos:[-1.75,-1.6,-1.4,-1.5],semSombra:1})}
 if(!ha('cospe'))return V(330+cic(26)*12,-215+cic(31)*8,{expr:'bravo',bracos:[1.6+cic(24)*.6,1.4,1.2-cic(24)*.6,1.5],rot:cic(22)*.12,semSombra:1,dir:-1});
 if(!ha('demais')){const u=k('cospe',.8);return V(mix(330,-150,u),-Math.sin(u*3.1)*330-(u>=1?Math.abs(Math.sin(t*6))*50:0)+mix(-215,0,u),{expr:'grita',rot:u<1?-u*6.283:0,bracos:[-2.2,-1.75,-.94,-1.4],semSombra:1})}
 const y=-Math.min(190,de('demais')*62);no(-110,y+8,1,cic(2.4)*.07,()=>forma(q=>{q.moveTo(-150,0);q.bezierCurveTo(-120,46,120,46,160,-6);q.bezierCurveTo(90,-26,-90,-22,-150,0)},gr(0,-20,0,40,'#7fe06a','#2f8a35'),7));V(-110,y+4,{expr:ha('final')?'grita':'tonto',rot:cic(2.4)*.07,semSombra:1,bracos:ha('final')?[-2.2+cic(8)*.3,-1.75,-.94-cic(8)*.3,-1.4]:[2.35,.55,.95,-1.75]})}
function robozao(t){if(!ha('robo'))return;const u=k('robo',1.0),lou=ha('botao')&&!ha('cospe'),x=mix(980,330,suave(u))+(lou?Math.sin(t*50)*10:0);
 robo(x,-(u<1?Math.abs(Math.sin(u*12))*34:0),.85,t,{dir:-1,anda:u<1,expr:ha('ama')?'feliz':'bravo',aspira:entre('aspira','cospe')?1:(ha('cospe')?null:0),regador:ha('ama'),rega:ha('ama'),coracao:ha('ama')});
 if(entre('aspira','cospe'))for(let i=0;i<7;i++){const q=1-((t*2+i/7)%1);linha([[240-q*430,-70-i*26],[180-q*430,-70-i*26]],`rgba(255,255,255,${.7*(1-q)})`,7)}
 if(ha('cospe')&&de('cospe')<1.7)for(let i=0;i<30;i++){const v=de('cospe')*1.15-i*.025;if(v<=0||v>1.2)continue;const a=-2.9+(i%10)*.2,R=260+i%7*50;no(240+Math.cos(a)*R*v,-150+Math.sin(a)*R*v*1.1+v*v*260,.6+.5*(i%3)/2,v*9+i,()=>i%4===0?oval(0,0,20,20,'#ff5a4a',5):planta(0,40,.62,t,0,i))}}
function follow(cam,t){if(!ha('jipe')||ha('rega'))return cam;let x,y,z;if(entre('gelo','volta')){x=-1255;y=150;z=1.3}else{const[a,b]=rota(t);x=a+(ha('volta')?-40:-30);y=b-140;z=ha('volta')||entre('cratera','gelo')?.95:1.12}const m=suave(k('jipe',.5)),q=ha('gelo')&&!ha('volta')?suave(k('gelo',.4)):1;if(q<1){const[a,b]=rota(evento('gelo')-.01);x=mix(a-30,x,q);y=mix(b-140,y,q);z=mix(.95,z,q)}return{...cam,x:mix(cam.x,x,m),y:mix(cam.y,y,m),z:mix(cam.z,z,m)}}
function desenharMundo(cam0,t){const cam=follow(cam0,t);
 const noi=entre('noite','led')?suave(k('noite',.5)):ha('led')?1-suave(k('led',.5))*.55:0;
 ceuLua(cam,t);sol(cam,t,1-noi);entrar(cam);chao(t);
 if(ha('estufa')){const n=de('estufa')*13/6.283,e=clamp(Math.floor(n)/4+suave(clamp((n%1)*2))*.25),w=1+.05*Math.sin(t*13)*(e<1?1:0);no(0,0,[Math.max(.01,e)*w,Math.max(.01,e)/w],0,()=>{forma(q=>q.arc(0,0,DR,Math.PI,2*Math.PI),'rgba(170,220,255,.2)',9);for(const a of[.3,.68])forma(q=>q.ellipse(0,0,DR*a,DR,0,Math.PI,2*Math.PI),null,4,'rgba(210,240,255,.45)');forma(q=>q.arc(0,0,DR-40,3.5,4.2),null,10,'rgba(255,255,255,.5)');rr(-DR-14,-14,2*DR+28,22,8,'#7d8797',6)})}
 canteiro(t);poca(t);robozao(t);heroi(t);
 if(noi>0){g.save();g.setTransform(1,0,0,1,0,0);g.fillStyle=`rgba(4,6,24,${.58*noi})`;g.fillRect(0,0,W,H);g.restore();entrar(cam)}
 if(ha('led')){const pis=ha('aspira')?1:.75+.25*Math.sin(t*15),C=[['rgba(255,120,220,.6)','rgba(140,90,255,.15)'],['rgba(120,220,255,.6)','rgba(90,110,255,.15)'],['rgba(255,220,120,.55)','rgba(255,90,140,.15)']][ha('robo')?0:Math.floor(t*4)%3];g.save();g.globalCompositeOperation='screen';g.globalAlpha=suave(k('led',.2))*pis*.85;g.beginPath();g.arc(0,0,DR,Math.PI,2*Math.PI);g.closePath();g.fillStyle=gradR(0,-250,420,C[0],C[1]);g.fill();g.restore();for(const x of[-200,0,200])oval(x,-330,26,10,'#ffb0f0',4)}}
// ---------- tela
function sobreTela(t){if(!ha('po')){txt('HORTA NA LUA',W/2,230,130,BR,{e:.5+.5*salta(clamp(t/.28)),max:980});if(ha('titulo2'))txt('DÁ CERTO?',W/2,370,150,AM,{e:.5+.5*salta(k('titulo2',.28)),max:960})}
 const rot=[['po','brota','PÓ DE ROCHA!',VM],['seca','estufa','CADÊ O AR?',VM],['estufa','jipe','ESTUFA INFLÁVEL',AM],['jipe','cratera','PARTIU POLO SUL',AM],['cratera','gelo','SEGURAAA!',VM],['volta','rega','6 VEZES MAIS LEVE',AM],['rega','noite','CRESCEU!',AM],['noite','led','NOITE DE 2 SEMANAS',VM],['led','robo','BALADA DA ALFACE',AM],['robo','aspira','O ROBÔ DA FAXINA',VM],['aspira','botao','ASPIROU TUDO!',VM],['botao','cospe','BOTÃO ERRADO!',VM],['cospe','ama','CHUVA DE SALADA!',AM],['ama','demais','VIROU JARDINEIRO',AM],['demais','final','REGOU DEMAIS!',VM]];
 for(const[a,b,s,c]of rot)if(entre(a,b))txt(s,W/2,220,s.length>14?86:108,c,{e:.5+.5*salta(k(a,.25)),max:960,rot:-.03});
 for(const[a,b,s]of[['brota','seca','PLANTAS EM TERRA DA LUA, 2022'],['gelo','volta','GELO NAS CRATERAS DOS POLOS']])if(entre(a,b)){placa('É REAL!',W/2,210,64,'#19a463',BR,{rot:-.04,e:salta(k(a,.3))});txt(s,W/2,315,50,BR,{e:salta(k(a,.3,.1)),max:920})}
 if(ha('final')){txt('O QUE VOCÊ',W/2,220,118,BR,{e:.5+.5*salta(k('final',.28)),max:940});txt('PLANTAVA?',W/2,350,130,AM,{e:.5+.5*salta(k('final',.28,.15)),max:960})}}
function capa(){txt('HORTA NA',W/2,190,130,BR,{max:980});txt('LUA?',W/2,345,180,AM,{max:1000})}
