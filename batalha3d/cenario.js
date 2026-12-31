// Ambientes: chão, horizonte e objetos em blocos. O herói fica na origem; o exército fica em z<-20; o "lar" fica em z>4.
const TEMAS={
 fazenda:{chao:'#6aa345',ceu:'#3f8fdc',ceuB:'#cfe6f5',longe:'vulcao',lar:'galinheiro'},
 lagoa:{chao:'#5f9c48',ceu:'#4a97d8',ceuB:'#d4e8f2',longe:'serra',lar:'lagoa'},
 savana:{chao:'#d2a94c',ceu:'#e58a3c',ceuB:'#fbe0a8',longe:'serra',lar:'acacias',luz:'#ffe0b0'},
 neve:{chao:'#c3d2e0',ceu:'#5a9bd0',ceuB:'#dfeefa',longe:'serra',lar:'iglu'},
 deserto:{chao:'#d3a960',ceu:'#4aa3dc',ceuB:'#f6e6c4',longe:'serra',lar:'oasis'},
 caatinga:{chao:'#c9a66c',ceu:'#3d9be0',ceuB:'#f4e3bf',longe:'serra',lar:'mandacaru',luz:'#fff0d2'},
 bambuzal:{chao:'#5f8f3e',ceu:'#6aa9d6',ceuB:'#e4efe6',longe:'serra',lar:'bambus',luz:'#fff6e4'},
 vulcao:{chao:'#5a4a4c',ceu:'#7a2f2c',ceuB:'#f0a060',longe:'vulcao',lar:'pedras',luz:'#ffc79a'}
};
function montarCenario(nome){const th=TEMAS[nome]||TEMAS.fazenda,m=new Malha(),r=rnd(7);
 m.cx(0,-.5,0,3000,1,3000,th.chao,0,null,.9); // chão com textura de blocos no mundo
 const arv=(x,z,s=1,f='#2f8a3c')=>{m.cx(x,1.6*s,z,.8*s,3.2*s,.8*s,'#7a5230').cx(x,4.2*s,z,3.4*s,2*s,3.4*s,f).cx(x,5.8*s,z,2.2*s,1.4*s,2.2*s,f)};
 const pedra=(x,z,s)=>m.cx(x,s*.35,z,s*1.2,s*.8,s,'#8a8f98',0,[0,x]);
 if(th.lar==='galinheiro'){
  m.cx(7,2.2,14,8,4.4,6,'#c8402f').cx(7,2.2,10.95,2,3,.1,'#5a2418').cx(3.6,2.6,10.95,1.4,1.4,.12,'#ffe49a').cx(10.4,2.6,10.95,1.4,1.4,.12,'#ffe49a');
  m.cx(4.9,5.3,14,5.6,.5,7.4,'#8a4a30',0,[0,0,.6]).cx(9.1,5.3,14,5.6,.5,7.4,'#8a4a30',0,[0,0,-.6]).cx(7,5.2,11.2,3,1.4,.3,'#c8402f');
  for(let x=-16;x<=18;x+=2.4)m.cx(x,.75,19.5,.3,1.5,.3,'#f3ead8');m.cx(1,1.1,19.5,36,.22,.16,'#f3ead8').cx(1,.6,19.5,36,.22,.16,'#f3ead8');
  for(const[x,z,h]of[[-7,9,1],[-8.7,9.4,1],[-7.8,9.2,2.2],[12.5,8,1]])m.cx(x,.6*h+(h>1?.4:0),z,1.6,1.2,1.2,'#e6bd45',0,[0,x]);
  for(let i=0;i<9;i++)for(let j=0;j<4;j++){const x=-20+i*1.1,z=13+j*1.5;m.cx(x,1.1,z,.22,2.2,.22,'#4c9a34').cx(x+.2,1.4,z,.6,.12,.2,'#5fb040',0,[0,i]).cx(x,1.75,z+.14,.24,.5,.2,'#f3c83a')}
  arv(-9,20,1.3);arv(16,22,1.5);arv(-16,26,1.7,'#3b9a48');arv(24,16,1.2);arv(2,28,1.6,'#3b9a48')}
 else if(th.lar==='lagoa'){m.cx(0,.03,15,26,.08,15,'#e2cf94').cx(0,.06,15,24,.1,13,'#3d9fd6').cx(-4,.09,13,5,.1,1,'#7cc8ec').cx(6,.09,17,7,.1,1,'#7cc8ec');for(const x of[-14,-7,1,9,16])arv(x,26+(x&3),1.5,x&1?'#3b9a48':'#2f8a3c');for(let i=0;i<14;i++)m.cx(-12+r()*24,.7,8+r()*.8,.14,1.4,.14,'#3c8a3a')}
 else if(th.lar==='acacias'){for(const[x,z,s]of[[-10,14,1.2],[9,17,1.5],[0,26,1.8],[18,12,1.1]])m.cx(x,2*s,z,.6*s,4*s,.6*s,'#6b4a2c').cx(x,4.3*s,z,6*s,.8*s,5*s,'#7d8f2e').cx(x+s,5*s,z,3.4*s,.6*s,3*s,'#93a63a');pedra(-5,10,2);pedra(6,9,1.4)}
 else if(th.lar==='iglu'){for(const[w,y]of[[6,.7],[5.4,2],[4,3.1],[2,3.9]])m.cx(5,y,14,w,1.4,w,'#f7fbff');m.cx(5,1,10.6,2.2,2,1.4,'#dcebf7').cx(5,.8,9.86,1.3,1.6,.1,'#33506e');for(const x of[-12,-6,14,20])arv(x,20,1.4,'#cfe3ee')}
 else if(th.lar==='oasis'){m.cx(0,.05,14,14,.1,8,'#3d9fd6');for(const x of[-9,-5,8,12]){for(let i=0;i<5;i++)m.cx(x+i*.15,.7+i*1.2,17,.6,1.3,.6,'#9a6b3a');for(let k=0;k<6;k++)m.cx(x+.7+Math.cos(k)*1.5,6.4,17+Math.sin(k)*1.5,2.6,.2,.7,'#3f9a3c',0,[0,-k,-.3])}}
 else if(th.lar==='mandacaru'){ // caatinga: mandacaru (cacto de braços), xique-xique, arbusto seco cinza e lajedo de pedra
  const man=(x,z,s)=>{const V='#4f8a4c',v='#3f7340';m.cx(x,2.6*s,z,.9*s,5.2*s,.9*s,V).cx(x,2.6*s,z,.6*s,5.3*s,1.05*s,v);for(const[d,y,h]of[[-1,2.2,2.2],[1,2.9,1.8]]){m.cx(x+d*.9*s,y*s,z,1*s,.6*s,.6*s,V).cx(x+d*1.3*s,(y+h/2)*s,z,.6*s,h*s,.6*s,V).cx(x+d*1.3*s,(y+h+.05)*s,z,.3*s,.12*s,.3*s,'#f2f2e6',0,null,0)}};
  const sec=(x,z,s)=>{const G='#8f857c';m.cx(x,1*s,z,.25*s,2*s,.25*s,G);for(let k=0;k<5;k++)m.cx(x+Math.cos(k*1.3)*.7*s,(1.8+k*.18)*s,z+Math.sin(k*1.3)*.7*s,.16*s,1.4*s,.16*s,G,0,[Math.sin(k)*.6,0,Math.cos(k*1.3)*.7])};
  for(const[x,z,s]of[[-9,13,1.3],[10,16,1.6],[-3,25,1.9],[18,11,1.1],[-17,20,1.5]])man(x,z,s);for(const[x,z,s]of[[5,10,1],[-13,10,1.2],[14,24,1.4],[-6,17,1.1],[22,19,1.3]])sec(x,z,s);
  for(const[x,z]of[[-5,9],[7,12],[1,15]])for(let k=0;k<4;k++)m.cx(x+k*.35,.45+(k%2)*.25,z,.3,.9+(k%2)*.5,.3,'#5f8f4a');
  m.cx(-14,.3,15,7,.6,5,'#a89c90').cx(-14,.7,15,4,.5,3,'#b8ad9f');pedra(6,8,1.6);pedra(-8,8.5,1.1);pedra(12,20,2.4)}
 else if(th.lar==='bambus'){ // bambuzal de montanha (31/12): moitas de bambu em gomos com nó claro, folhas finas em leque, troncos caídos e musgo
  const bam=(x,z,h,f=1)=>{const V=['#6f9e3c','#7fae45','#5f8c33'][Math.abs(Math.round(x*3+z))%3];for(let y=0;y<h;y+=.9)m.cx(x,y+.45,z,.2*f,.86,.2*f,V).cx(x,y+.9,z,.26*f,.07,.26*f,'#b9cf7a');
   for(let k=0;k<5;k++){const a=k*1.3+x,yy=h*.55+k*h*.09;m.cx(x+Math.cos(a)*.55,yy,z+Math.sin(a)*.55,1.0,.05,.22,'#4f8a2e',0,[0,-a,-.35])}};
  const moita=(x,z,n,h)=>{for(let i=0;i<n;i++)bam(x+(r()-.5)*1.6,z+(r()-.5)*1.4,h*(.75+r()*.5))};
  for(const[x,z,n,h]of[[-8,10,6,7],[7,12,7,8],[-3,18,8,9],[13,20,6,8],[-14,16,7,9],[2,26,9,10],[18,10,4,6],[-19,25,6,9]])moita(x,z,n,h);
  m.cx(-5,.35,8.6,4.5,.6,.6,'#7a5a36',0,[0,.35]).cx(-5,.68,8.6,4.2,.08,.5,'#6f9a3a',0,[0,.35]);pedra(5,8.5,1.3);pedra(-11,9,1.7);
  for(let i=0;i<40;i++){const x=-22+r()*44,z=8+r()*20;m.cx(x,.08,z,.5,.16,.2,'#7fae45',0,[0,r()*3])}}
 else{for(let i=0;i<22;i++)pedra(-24+r()*48,9+r()*18,1+r()*3)}
 // horizonte
 if(th.longe==='vulcao'){for(let i=0;i<9;i++)m.cx(-60,i*22,-820,300-i*28,24,120-i*8,i>6?'#7d5a55':'#6c7a86');m.cx(-60,196,-820,60,8,50,'#ff7a2a',0,null,0);for(let i=0;i<7;i++)m.cx(-60+i*16+r()*20,225+i*24,-830,60+i*12,34,50,'#e9e6e4',0,[0,0,.1],0)}
 for(let i=0;i<34;i++){const a=i/34*6.283,s=40+r()*70;if(th.longe==='vulcao'&&Math.sin(a)<-.75)continue;m.cx(Math.cos(a)*900,s*.3,Math.sin(a)*900,s*2.6,s,s*2.4,'#7f9aa8',0,[0,a]).cx(Math.cos(a)*900,s*.9,Math.sin(a)*900,s*1.4,s*.7,s*1.3,'#93adb9',0,[0,a])}
 for(let i=0;i<26;i++){const x=-500+r()*1000,y=110+r()*90,z=-700+r()*1200,s=16+r()*22;m.cx(x,y,z,s*2.4,s*.5,s*1.4,'#ffffff',0,null,0).cx(x+s*.3,y+s*.35,z,s*1.2,s*.5,s,'#ffffff',0,null,0)}
 for(let i=0;i<260;i++){const x=-60+r()*120,z=-150+r()*180;if(Math.abs(x)<2&&Math.abs(z)<2)continue;const f=i%5===0?['#fff','#ffd84a','#ff8fb0'][i%3]:th.chao;m.cx(x,.14,z,.14,.3,.14,th.chao).cx(x+.16,.1,z,.1,.2,.1,th.chao);if(f!==th.chao&&th.lar!=='iglu')m.cx(x,.34,z,.2,.14,.2,f,0,null,0)}
 return{th,m:m.fim()}}
