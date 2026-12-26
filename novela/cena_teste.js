// Teste de movimento (sem voz): Binho corre pelo corredor, pisa no cadarço, voa e para nos pés do Pudim, que oferece um lanche. A luz falha.
const W=1080,H=1920,DUR=11.5;
const rnd=s=>{let x=Math.sin(s*127.1)*43758.5;return x-Math.floor(x)};
function camera(x,y,z,rot,f){g.save();g.translate(W/2,H/2);g.rotate(rot||0);g.scale(z,z);g.translate(-x,-y);f();g.restore()}
// corredor da escola à noite. chão y=0; parede até y=-1500
function corredor(cx,cy,z,t,luz){ // luz 0..1
 const vx0=cx-W/z,vx1=cx+W/z;
 g.fillStyle=gl(0,-1500,0,0,'#141a38','#26305e','#2f3a6b');g.fillRect(vx0,-2400,vx1-vx0,2400);
 g.fillStyle=gl(0,-560,0,0,'#1f4a5c','#183a4a');g.fillRect(vx0,-300,vx1-vx0,300);rr(vx0,-312,vx1-vx0,16,0,'#0f2430',0);
 const i0=Math.floor(vx0/1500)-1,i1=Math.ceil(vx1/1500)+1;
 for(let i=i0;i<=i1;i++){const X=i*1500;
  // janela com lua
  rr(X-190,-1230,380,520,14,'#0d1126',0);rr(X-172,-1212,344,484,8,gl(0,-1212,0,-728,'#28407f','#5d7fc4'),0);oval(X+60,-1090,46,46,'#f4efd2',0);oval(X+78,-1100,40,40,'#3d5a9f',0);for(let k=0;k<9;k++)oval(X-150+rnd(i*9+k)*300,-1190+rnd(i*5+k*3)*220,2.6,2.6,'#dfe8ff',0);
  poli([[X-172,-800],[X-120,-880],[X-60,-810],[X+10,-900],[X+90,-820],[X+172,-870],[X+172,-728],[X-172,-728]],'#1a2750',0);rr(X-8,-1212,16,484,0,'#0d1126',0);rr(X-172,-980,344,14,0,'#0d1126',0);
  // armários
  for(let k=0;k<7;k++){const x=X+300+k*132,c=k%3===1?'#35588f':'#2d4b7d';rr(x,-660,124,660,6,gl(x,0,x+124,0,c,'#22395f'),6,'#111830');rr(x+12,-646,100,18,4,'rgba(255,255,255,.07)',0);for(let q=0;q<3;q++)rr(x+34,-610+q*20,56,8,4,'#16233f',0);rr(x+98,-350,12,60,5,'#93a6cc',4);if(rnd(i*7+k)>.6)no(x+60,-470,1,-.08+rnd(k)*.16,()=>rr(-28,-34,56,68,3,['#e8d9a0','#d98a8a','#9fd0c0'][k%3],3))}
  // cartaz + porta da sala
  rr(X+1290,-1010,30,1010,0,'#111830',0);
  // luminária
  const on=luz*(rnd(Math.floor(t*14)+i)>.12?1:.35);rr(X+640,-1420,240,30,8,on>.3?'#dff3ff':'#4c5a80',6,'#0d1126');if(on>.05){g.save();g.globalCompositeOperation='screen';g.globalAlpha=on*.55;poli([[X+640,-1390],[X+880,-1390],[X+1240,0],[X+280,0]],gl(0,-1390,0,0,'rgba(150,200,255,.55)','rgba(120,170,255,.05)'),0);g.restore()}
  // luz da janela no chão e na parede
  g.save();g.globalCompositeOperation='screen';poli([[X-172,-728],[X+172,-728],[X+520,330],[X-40,330]],gl(0,-728,0,330,'rgba(110,150,255,.16)','rgba(110,150,255,.03)'),0);g.restore()}
 // chão
 g.fillStyle=gl(0,0,0,520,'#39406e','#1a1e3c');g.fillRect(vx0,0,vx1-vx0,1600);for(let k=Math.floor(vx0/220);k<vx1/220;k++){linha([[k*220,0],[cx+(k*220-cx)*2.4,900]],'rgba(10,12,34,.35)',5)}for(const y of[70,190,400])linha([[vx0,y],[vx1,y]],'rgba(10,12,34,.3)',5);g.fillStyle='#0d1126';g.fillRect(vx0,-14,vx1-vx0,16);
 g.save();g.globalCompositeOperation='screen';for(let i=i0;i<=i1;i++)oval(i*1500+760,120,420,70,gr(i*1500+760,120,420,`rgba(150,190,255,${.28*luz})`,'rgba(120,160,255,0)'),0);g.restore()}
function poeira(t,cx,cy){for(let i=0;i<26;i++){const x=cx+((rnd(i)*1600+t*(20+rnd(i+9)*30))%1600)-800,y=cy-700+rnd(i+3)*1300+Math.sin(t+i)*20;oval(x,y,2.5+rnd(i+5)*3,2.5+rnd(i+5)*3,`rgba(200,220,255,${.12+.2*rnd(i+1)})`,0)}}
function frente(cx,t){for(const X of[-900,1500,3900]){const x=X-(cx*.55);g.save();g.filter='blur(14px)';g.fillStyle='#0a0d20';g.fillRect(cx+x,-2400,210,4000);g.restore()}}
const corrida=(p,k=1)=>{const a=.92*Math.sin(p)*k,b=.92*Math.sin(p+Math.PI)*k,j=q=>.22+1.35*Math.max(0,Math.cos(q))*k;return{pe:[b,b-j(p+Math.PI),a,a-j(p)],br:[a*.95-.15,a*.95+1.45,b*.95-.15,b*.95+1.45]}};
const seg=(t,a,b)=>clamp((t-a)/(b-a));
const vig=(a=.55)=>{g.save();g.setTransform(1,0,0,1,0,0);g.fillStyle=gr(W/2,H*.48,H*.72,'rgba(5,6,18,0)','rgba(5,6,18,0)',`rgba(5,6,18,${a})`);g.fillRect(0,0,W,H);g.restore()};
const PX=3560; // Pudim
function lanchinho(){return{f:lanche}}
function pudim(t,o={}){boneco('pudim',{x:PX,y:o.y||60,dir:-1,...o},t)}
function quadro(t){g.setTransform(1,0,0,1,0,0);g.fillStyle='#05060f';g.fillRect(0,0,W,H);
 if(t<3.05){ // 1 travelling: a corrida
  const v=720,x=500+t*v,ph=t*11.6,c=corrida(ph),olha=t>1.2&&t<1.95,z=mix(1.25,1.62,suave(t/3)),cx=x+mix(-20,110,suave(t/2.4)),cy=-345+Math.sin(ph*2)*7;
  camera(cx,cy,z,Math.sin(t*1.7)*.012-.012,()=>{corredor(cx,cy,z,t,1);const al=-Math.abs(Math.cos(ph))*20;
   boneco('binho',{x,y:60+al,inc:.3,cab:.02+Math.sin(ph*2)*.03,vx:olha?-.75:.72,sw:-1.05+Math.sin(ph*2)*.16,F:{hum:olha?'medo':t>1.95?'susto':'serio',ox:olha?-1:.7,boca:olha?'treme':'dentes'},ml:'punho',mr:'punho',atras:['l'],...c,frente:h=>no(-30,h+70,1,-.7+Math.sin(ph*2)*.25,()=>no(0,-h-60,1,0,()=>cracha(h)))},t);
   for(let i=0;i<4;i++){const u=(t*3+i/4)%1;oval(x-110-u*150,46-u*34,20+u*24,(16+u*16),`rgba(170,185,230,${.3*(1-u)})`,0)}poeira(t,cx,cy)});frenteCam(cx,cy,z,t);vig()}
 else if(t<3.75){ // 2 detalhe: o cadarço
  const u=seg(t,3.05,3.75),x=2690,z=mix(3.0,3.5,suave(u));camera(x+40,-30,z,.05,()=>{corredor(x,-30,z,t,1);
   const pisa=suave(seg(u,.15,.45)),pux=seg(u,.5,.85);
   linha([[x+10,-420],[x-40,-190],[x-20+pux*46,-6]],LN,25);linha([[x+10,-420],[x-40,-190],[x-20+pux*46,-6]],'#3f5878',12);tenis(x-20+pux*46,16,-pux*.5,'#e8573f');
   forma(c=>{c.moveTo(x+8+pux*40,2);c.bezierCurveTo(x+60,-30-pux*34,x+110,10-pux*26,x+146,26)},null,7,'#fffdf6');
   linha([[x+60,-460],[x+150,-230],[x+118,mix(-190,-4,pisa)]],LN,25);linha([[x+60,-460],[x+150,-230],[x+118,mix(-190,-4,pisa)]],'#3f5878',12);tenis(x+118,mix(-170,18,pisa),mix(.5,0,pisa),'#e8573f');
   if(pisa>=1)for(let i=0;i<5;i++){const q=seg(u,.45,.8);oval(x+118+(i-2)*46*q,36-q*22,12*(1-q)+3,10*(1-q)+3,`rgba(190,200,240,${.6*(1-q)})`,0)}});vig(.7)}
 else if(t<5.35){ // 3 aberto: o voo
  const u=seg(t,3.75,4.55),s=seg(t,4.55,5.2),x=mix(2720,3190,u)+suave(s)*120,y=60-Math.sin(u*Math.PI)*250,ba=t>4.55?Math.exp(-(t-4.55)*6)*Math.sin(t*70)*22:0,cx=mix(2880,3400,suave(seg(t,3.75,4.9)));
  camera(cx+ba,mix(-330,-270,suave(seg(t,4.3,5.0)))+ba*.6,mix(1.12,1.5,suave(seg(t,4.3,5.3))),0,()=>{corredor(cx,-400,.9,t,1);pudim(t,{F:{hum:t>4.5?'susto':'normal'},vx:.55,br:t>4.5?[-.9,-1.7,.9,1.7]:[-.2,.2,.3,.6],ml:'aberta',mr:'aberta',sw:t>4.5?Math.sin(t*20)*.15*(1-s):0,qy:t>4.5?-Math.abs(Math.sin(seg(t,4.5,4.9)*3.14))*30:0});
   const rot=mix(.45,1.45,suave(u))+(s>0?.1*Math.sin(s*3):0);no(x,y-90+(u>=1?98-0:0)*1,1,0,()=>boneco('binho',{x:0,y:210,rot,vx:.5,cab:-.7*suave(u),sw:-.9*(1-s),F:{hum:s>.5?'triste':'grito'},ml:'aberta',mr:'aberta',br:[2.4,2.9,2.7,3.05],pe:[-.35+Math.sin(t*22)*.25*(1-s),-.7,.1-Math.sin(t*22)*.25*(1-s),-.5]},t));
   if(t>4.55)for(let i=0;i<12;i++){const q=seg(t,4.55,5.25);oval(x-60+(i-5)*70*q+i*8,48-Math.abs(Math.sin(i*2.1))*110*q,34*(1-q)+4,28*(1-q)+4,`rgba(180,192,235,${.55*(1-q)})`,0)}poeira(t,cx,-400)});vig()}
 else if(t<8.15){ // 4 câmera baixa sobe até o rosto do Pudim, e foca a alça
  const u=suave(seg(t,5.35,6.7)),k=seg(t,7.15,7.75),cx=mix(PX-50,PX-34,u)+suave(k)*62,cy=mix(-70,-455,u)+suave(k)*128,z=mix(1.45,2.15,u)+suave(k)*1.5;
  camera(cx,cy,z,mix(-.09,0,u),()=>{corredor(cx,cy,z,t,.9);g.save();g.globalCompositeOperation='screen';oval(PX,-470,520,560,gr(PX,-470,540,'rgba(255,205,130,.30)','rgba(255,180,90,0)'),0);g.restore();
   const o=suave(seg(t,6.0,6.6));pudim(t,{F:{hum:'feliz',oy:.5,ox:.3,ab:1},vx:.3,inc:.1,cab:.08,br:[-.45,-.25,mix(.3,.95,o),mix(.5,1.35,o)],ml:'punho',mr:'aberta',obj:{r:lanchinho()}});
   if(k>0){g.save();g.globalAlpha=1;for(let i=0;i<9;i++)oval(PX+24+rnd(i)*20,-384+i*13+rnd(i+4)*8,3+rnd(i+2)*3,2.4+rnd(i+2)*2,'#f3e9ee',2,rnd(i)*3,'#b9a3ad');g.restore()}poeira(t,cx,cy)});vig(.6)}
 else{ // 5 plano de cima dos dois, a luz falha, olham para trás
  const fal=t>9.35,v0=suave(seg(t,9.45,10.1)),ap=t>10.55?0:fal?(rnd(Math.floor(t*17))>.45?.75:.12):1,u=suave(seg(t,8.15,9.4)),cx=mix(3380,3395,u)-v0*125,cy=mix(-420,-290,u),z=mix(1.25,1.62,u)-v0*.2,v=fal?suave(seg(t,9.45,9.75)):0;
  camera(cx,cy,z,mix(.05,0,u)+(fal?Math.sin(t*40)*.003:0),()=>{corredor(cx,cy,z,t,ap);
   const m=seg(t,8.3,8.75),mo=Math.abs(Math.sin(t*10));
   if(fal)no(2985,20,1,0,()=>{g.save();g.globalAlpha=ap<.5?.95:.5;g.filter='blur(5px)';const S='rgba(205,212,238,.72)';oval(0,-470,70,80,S,0);rr(-80,-520,160,330,60,S,0);poli([[-52,-370],[52,-370],[92,-70],[-92,-70]],S,0);for(const q of[-26,26])rr(q-9,-80,18,78,6,S,0);g.filter='none';for(let i=0;i<16;i++)linha([[-90+i*12,-540+rnd(i)*60],[-120+i*13+rnd(i+2)*40,-60-rnd(i+4)*120]],'rgba(40,48,96,.35)',5);g.restore()});
   boneco('binho',{x:3165,y:104,pe:[1.32,1.6,1.12,1.95],qy:0,inc:mix(-.22,-.08,v),vx:mix(.65,-.75,v),cab:mix(-.1,.06,v),F:v>.5?{hum:'susto',ox:-1}:{hum:'feliz',ox:.8,boca:m>=1?(mo>.5?'fala':'sorriso'):'sorriso',fala:mo},ml:v>.5?'aberta':'punho',mr:'punho',br:v>.5?[-1.0,-1.9,.75,1.9]:[-.5,-.15,mix(1.5,.7,suave(m)),mix(1.5,2.75,suave(m))],obj:{r:lanchinho()},frente:cracha,sw:v>0&&v<1?.6:0},t);
   pudim(t,{F:v>.5?{hum:'medo',ox:.9}:{hum:'feliz',ox:.6,oy:.4},vx:mix(.55,.8,v),inc:mix(.08,-.05,v),br:v>.5?[-.7,-1.6,.6,1.5]:[-.4,-.2,.4,.2],ml:'aberta',mr:'punho',cab:mix(.05,-.05,v)});poeira(t,cx,cy);
   if(ap<.9){g.save();g.globalCompositeOperation='multiply';g.fillStyle=`rgba(20,24,64,${(1-ap)*.8})`;g.fillRect(cx-2000,cy-2000,4000,4000);g.restore();g.save();g.globalCompositeOperation='screen';oval(3150,-300,700,700,gr(3150,-300,700,`rgba(40,210,120,${.28*(1-ap)})`,'rgba(20,120,70,0)'),0);g.restore()}});vig(.65);
  if(t>11.05){g.fillStyle=`rgba(3,4,10,${seg(t,11.05,11.3)})`;g.fillRect(0,0,W,H)}}
}
function frenteCam(cx,cy,z,t){g.save();g.filter='blur(12px)';for(let i=-2;i<8;i++){const x=(i*2600-cx*1.9)*z*.9+W/2;if(x>-300&&x<W+100){g.fillStyle='#090b1c';g.fillRect(x,0,190*z,H)}}g.restore()}
