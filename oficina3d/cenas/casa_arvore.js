// Casa no alto da árvore mais alta do Brasil, em 3D (30/12/2026). Mundo novo: floresta amazônica, a casa vista em CORTE (sem a parede da frente).
// Tarefa: subir e morar lá em cima. Engenharia: elevador de contrapeso de ÁGUA (polia, cadeira de um lado, balde do outro), calha de chuva,
// caixa d'água e horta lá embaixo (ciclo fechado). Bicho que atrapalha: o tucano-toco (estudo de 30/12: National Geographic; San Diego Zoo; SeaWorld).
// Mundo em metros, de mentira (a árvore real tem 88,5 m; aqui 27 para caber a heroína): chão y=0, piso da casa y=18. Tudo preso às palavras da narração.
const S=Math.sin,io=k=>{k=clamp(k);return k<.5?4*k*k*k:1-((-2*k+2)**3)/2};
const TZ=-2.4,PISO=18,CX=3.6,BXB=4.4,ZC=.5,PY=21.2;     // tronco, piso, corda da cadeira, corda do balde, profundidade das cordas, polia
const MAD='#b98a52',MAD2='#8d6538',CASCA='#7a4f34',CASCA2='#5e3a26',FOLHA='#3f8f3e',FOLHA2='#2f7a35',AGUA='#4fb0e2',CORDA='#efdcae';
const salto=(a,b,u,h)=>[mix(a[0],b[0],u),mix(a[1],b[1],u)+S(clamp(u)*3.1416)*h];
const po=(x,y,z,q,R=.6,n=6,c='#ffffff')=>{if(q<=0||q>=1)return;for(let i=0;i<n;i++){const a=i/n*6.283,r=R*(1-(1-q)**2)*(.6+.4*(i*7%5)/5),s=.12*(1-q);esf(x+Math.cos(a)*r,y+.1+q*.4*(i%3),z+Math.sin(a)*r*.5,s,s,s,c,{id:'po',semSombra:1})}};
// altura do assento da cadeira (o balde é o outro lado da mesma corda)
const BAIXO=.45,ALTO=PISO+.45;
function yCad(){let y=BAIXO;
 if(ha('desce'))y=mix(BAIXO,ALTO,io(clamp(de('desce')/2.3)));
 if(ha('vdesce'))y=mix(ALTO,BAIXO,io(clamp(de('vdesce')/2.0)));
 if(ha('meio'))y=mix(BAIXO,ALTO,io(clamp(de('meio')/1.6)));return y}
const yBal=()=>PISO+.6-(yCad()-BAIXO);
// água no balde (0..1)
function agua(){let a=0;if(ha('enche'))a=clamp(de('enche')/1.1);if(ha('rega'))a=1-clamp(de('rega')/1.0);if(ha('ciclo'))a=clamp(de('ciclo')/1.8)*.85;return a}
const caixa=()=>ha('chuva')?.35+.6*clamp(de('caixa')/1.6)*(ha('caixa')?1:0):.6;
// ÁRVORE: angelim-vermelho, tronco reto e alto com sapopemas na base e a copa larga só lá em cima
function arvore(t){
 for(let i=0;i<9;i++){const y0=i*3,y1=y0+3.05,r0=2.0-i*.07,r1=r0-.07;tubo([0,y0,TZ],[0,y1,TZ],r0,r1,i%2?CASCA:'#714a31',{id:'tronco'})}
 for(let i=0;i<14;i++){const a=i/14*6.283;cap([Math.cos(a)*1.95,.2,TZ+Math.sin(a)*1.95],[Math.cos(a)*1.55,26,TZ+Math.sin(a)*1.55],.08,.06,CASCA2,{id:'sulco'})}
 for(const a of[.5,2.1,3.6,5.0])no([TR(Math.cos(a)*1.6,0,TZ+Math.sin(a)*1.6),RY(-a)],()=>{bx(1.0,1.1,0,2.4,2.2,.35,CASCA,{q:.1,id:'sapo'});bx(.5,2.6,0,1.2,1.6,.3,CASCA,{q:.1,id:'sapo'})});
 // galho da polia e a copa
 cap([1.2,21.6,TZ+1.0],[4.9,21.7,ZC],.32,.2,CASCA,{id:'galho'});cap([-1.0,23,TZ+.6],[-5.5,24.2,TZ+1.2],.4,.22,CASCA,{id:'galho'});cap([.8,23.6,TZ-.6],[5.4,25,TZ-1.6],.4,.22,CASCA,{id:'galho'});
 for(const[x,y,z,r,c]of[[0,26.5,TZ,6,FOLHA],[-5,25.2,TZ+.8,3.6,FOLHA2],[5.2,25.6,TZ-.8,3.8,FOLHA2],[-2.6,28,TZ-1,4,FOLHA],[3,28.4,TZ-.2,4.2,FOLHA],[0,29.6,TZ-.5,3.6,'#4a9c44']])esf(x,y,z,r,r*.55,r*.85,c,{id:'copa'});
}
function chao(t){
 put(G.pl,mul(TR(0,0,-48.5),SC(120,1,50)),'#5f9f48',{mat:1,id:'chao'});
 // floresta ao fundo: árvores mais baixas (a copa delas fica bem abaixo da nossa)
 for(let i=0;i<26;i++){const x=-44+i*3.6+S(i*7)*1.4,z=-16-((i*5)%7)*3.2,h=9+((i*3)%5)*1.6,r=3+((i*2)%3);tubo([x,0,z],[x,h,z],.45,.35,'#6b4a32',{id:'fundo'});esf(x,h+1,z,r,r*.6,r*.8,i%2?'#2f7a35':'#3c8a3c',{id:'fundoc'})}
 for(const[x,z,s]of[[-6,1.5,1],[-8.5,-.5,1.3],[8.5,-1,1.1],[10,1.8,.9],[-4.2,3,.7]])for(let k=0;k<5;k++){const a=k*1.26;cap([x,0,z],[x+Math.cos(a)*.9*s,.9*s,z+Math.sin(a)*.5*s],.12*s,.03,'#4f9a3e',{id:'samam'})}
 // horta embaixo do balde
 bx(6.0,.1,ZC+.2,3.2,.22,1.6,'#6b4426',{q:.05,id:'canteiro'});const cr=ha('rega')?1+.6*io(k('rega',1.4,.6)):1;
 for(let i=0;i<6;i++)for(let j=0;j<2;j++){const x=4.9+i*.45,z=ZC-.2+j*.7,e=cr*(.8+.2*((i+j)%2));esf(x,.32*e,z,.16*e,.13*e,.16*e,j?'#5fb648':'#4c9a3e',{id:'horta'});if(j&&i%2)esf(x,.2,z+.16,.06,.1,.06,'#f08a2c',{id:'cenoura'})}
}
// a CASA no alto, em corte: piso, parede do fundo, laterais, telhado, calha na beira do telhado e a caixa d'água
function casa(t){const Y=PISO;
 bx(.2,Y-.1,.3,5.8,.2,3.0,MAD,{q:.03,id:'piso'});for(let i=0;i<9;i++)bx(-2.5+i*.6,Y+.005,.3,.04,.012,3.0,MAD2,{q:.004});
 for(const x of[-2.4,2.6])cap([x,Y-.2,1.5],[x*.4,Y-3.2,TZ+1.9],.1,.1,MAD2,{id:'mao_f'});
 bx(.2,Y+1.2,-1.15,5.8,2.4,.14,'#c99b62',{q:.03,id:'fundo'});bx(-2.75,Y+1.2,.3,.14,2.4,3.0,'#c99b62',{q:.03,id:'lat'});
 bx(3.05,Y+.5,.3,.14,1.0,3.0,'#c99b62',{q:.03,id:'lat'});bx(.2,Y+1.4,-1.08,1.2,.8,.06,'#bfe6ff',{q:.03,br:.6,id:'jan'});
 no([TR(.2,Y+2.75,.3),RX(-.08)],()=>{bx(0,0,0,6.4,.16,3.6,'#c8402f',{q:.04,id:'telha'});for(let i=0;i<7;i++)bx(-2.9+i*.97,.09,0,.05,.04,3.6,'#a8342a',{q:.01})});
 // calha e cano que desce para a caixa
 tubo([-3.1,Y+2.45,2.05],[3.3,Y+2.6,2.05],.1,.1,'#9aa6b4',{id:'calha'});cobra([[-2.0,Y+2.45,2.05],[-2.0,Y+1.8,1.6],[-2.0,Y+1.3,.6]],.06,'#9aa6b4');
 const cx=-2.0,cz=.6,n=caixa();tubo([cx,Y,cz],[cx,Y+1.1,cz],.5,.5,'#3b8fd6',{id:'caixa'});tubo([cx,Y+1.1,cz],[cx,Y+1.16,cz],.53,.53,'#2f72b0');
 bx(cx,Y+.55,cz+.5,.08,1.0,.02,'#1d4f80',{q:.004});bx(cx,Y+.05+.5*n,cz+.515,.07,1.0*n,.02,'#9fe4ff',{q:.004,mat:5});
 // cano da caixa até a bica em cima do balde
 cobra([[cx+.5,Y+.15,cz],[2.6,Y+.15,cz+.6],[3.9,Y+.4,ZC],[BXB,Y+1.25,ZC]],.05,'#9aa6b4');tubo([BXB,Y+1.25,ZC],[BXB,Y+1.1,ZC],.07,.05,'#7d8896');
 // grade baixa na beira (a frente fica aberta: é o corte)
 for(const x of[-2.6,-1.3,0,1.3,2.6])tubo([x,Y,1.72],[x,Y+.5,1.72],.03,.03,MAD2);tubo([-2.7,Y+.5,1.72],[2.7,Y+.5,1.72],.035,.035,MAD2);
 // escada pregada no tronco
 for(const x of[-.4,.4])tubo([x,0,-.25],[x,Y,-.25],.05,.05,MAD2,{id:'escada'});for(let y=.35;y<Y;y+=.42)tubo([-.42,y,-.25],[.42,y,-.25],.03,.03,MAD,{id:'degrau'});
}
// ELEVADOR: polia no galho, cadeira de um lado, balde do outro
function elevador(t){if(!ha('polia'))return;const ap=salta(k('polia',.4)),yc=yCad(),yb=yBal(),ab=ha('cadeira')?salta(k('cadeira',.4)):0,bb=ha('balde')?salta(k('balde',.4)):0;
 no([TR((CX+BXB)/2,PY,ZC),SC(ap,ap,ap)],()=>{tubo([0,0,-.12],[0,0,.12],.44,.44,'#6b6f78',{id:'polia'});tubo([0,0,-.14],[0,0,.14],.12,.12,'#3a3d44');bx(0,.4,0,.12,.5,.12,'#3a3d44',{q:.02});for(let i=0;i<4;i++){const a=t*(ha('desce')&&!ha('trem')||entre('vdesce','ciclo')||entre('meio','bico')?6:0)+i*1.57;bx(Math.cos(a)*.25,S(a)*.25,.13,.06,.06,.02,'#a8adb6')}});
 if(ab>.01){tubo([CX,PY,ZC],[CX,yc+1.3,ZC],.02,.02,CORDA,{id:'corda'});no([TR(CX,yc,ZC),SC(ab,ab,ab),RZ(S(t*1.3)*.03)],()=>{bx(0,0,0,.66,.08,.6,MAD,{q:.02,id:'assento'});bx(0,.35,-.28,.66,.62,.06,MAD,{q:.02});
  for(const x of[-.3,.3])for(const z of[-.26,.26])cap([x,.02,z],[0,1.3,0],.012,.012,CORDA);esf(0,1.3,0,.05,.05,.05,'#3a3d44')})}
 if(bb>.01){tubo([BXB,PY,ZC],[BXB,yb+.5,ZC],.02,.02,CORDA,{id:'corda'});const tom=entre('rega','vdesce')?io(k('rega',.4))*1.1*(1-k('rega',.4,1.3)):0;
  no([TR(BXB,yb,ZC),SC(bb,bb,bb),RZ(tom)],()=>{tubo([0,-.28,0],[0,.28,0],.26,.33,'#e0473a',{id:'balde'});tubo([0,.27,0],[0,.31,0],.35,.35,'#b8362c');cobra(bez([-.33,.28,0],[-.2,.55,0],[.2,.55,0],[.33,.28,0],6),.015,'#3a3d44');
   const a=agua();if(a>.02)tubo([0,-.26,0],[0,-.26+.5*a,0],.25,.25+.06*a,AGUA,{mat:3,br:.4,id:'aguab'})});
  // jato da bica enchendo o balde lá em cima
  if((entre('enche','desce')&&de('enche')<1.2)||(entre('ciclo','tucano')&&de('ciclo')<1.9))for(let i=0;i<6;i++){const q=(t*3+i/6)%1;esf(BXB,PISO+1.05-q*.5,ZC,.05,.09,.05,AGUA,{mat:5,semSombra:1})}
  // água caindo na horta
  if(entre('rega','vdesce')&&de('rega')<1.2)for(let i=0;i<10;i++){const q=(t*2.4+i/10)%1;esf(BXB+.4+q*1.1+(i%3)*.3,yb-.1-q*q*.7,ZC+(i%2)*.3,.05,.08,.05,AGUA,{mat:5,semSombra:1})}}
}
// chuva, enxurrada na calha e as setas do ciclo fechado
function chuva(t){if(entre('chuva','rega'))for(let i=0;i<70;i++){const x=-4+((i*37)%90)/10,z=-1+((i*13)%40)/10,q=(t*1.6+i*.137)%1;cap([x,26-q*7,z],[x,25.6-q*7,z],.02,.02,'#cfeeff',{mat:5,semSombra:1})}
 if(entre('chuva','rega'))for(let i=0;i<6;i++){const q=(t*1.2+i/6)%1;esf(mix(3,-2,q),PISO+2.62,2.05,.07,.04,.07,AGUA,{mat:5,semSombra:1})}
 if(entre('ciclo','tucano')){const P=[[-1.2,25,1.8],[-2,PISO+2.5,2.05],[-2,PISO+1.3,.9],[2.6,PISO+.3,1.2],[BXB,PISO+1.2,ZC],[BXB,yBal(),ZC+.4],[5.6,.6,ZC+.8],[BXB+.2,yBal()-.2,ZC+.6]];
  for(let i=0;i<14;i++){const q=(t*.35+i/14)%1,j=Math.min(P.length-2,Math.floor(q*(P.length-1))),u=q*(P.length-1)-j,p=mixv(P[j],P[j+1],u),d=norm(sub(P[j+1],P[j]));cap(som(p,esc(d,-.35)),som(p,esc(d,.35)),.13,.02,'#ffd84a',{mat:5,semSombra:1})}}}
// TUCANO-TOCO (estudo de 30/12): 1) bico ENORME, quase metade do comprimento, vermelho-alaranjado com preto na base e na ponta; 2) corpo preto;
// 3) garganta branca (puxando para o amarelo); 4) pele laranja em volta do olho, com um anel roxo; 5) rabo preto com a base branca e vermelha. Pula de galho em galho.
function tucano(t,o={}){const v=o.voa||0,B='#17141a',BI='#f2722c';
 if(v<.5)for(const s of[-1,1]){cap([s*.06,.2,.02],[s*.07,.02,.06],.02,.018,'#5b7fa8',{id:'tpe'});esf(s*.07,.015,.1,.05,.015,.06,'#5b7fa8',{id:'tpe'})}
 esf(0,.34,0,.15,.2,.17,B,{id:'tc'});esf(0,.42,.1,.11,.1,.08,'#fbf3d2',{id:'tg'});esf(0,.38,.12,.09,.05,.05,'#f4d65a');esf(0,.18,-.06,.09,.05,.06,'#e0352b',{id:'tr'});esf(0,.25,-.12,.08,.06,.06,'#fbfbf8');
 cap([0,.24,-.12],[0,.0,-.42],.07,.06,B,{id:'tc'});
 if(v<.5)for(const s of[-1,1])esf(s*.12,.34,-.04,.05,.15,.15,B,{id:'tc'});
 else for(const s of[-1,1]){const f=S(t*16)*.6*v;no([TR(s*.12,.4,-.02),RZ(s*f)],()=>{bx(s*.32,0,0,.62,.04,.3,B,{q:.015,id:'tc'})})}
 no([TR(0,.55,.04),RX(-(o.bica||0)*.5)],()=>{esf(0,0,0,.12,.12,.12,B,{id:'tc'});for(const s of[-1,1]){esf(s*.085,.02,.04,.045,.045,.04,'#f2902c');esf(s*.1,.02,.05,.026,.026,.02,'#7a3f9c');esf(s*.11,.02,.06,.015,.016,.012,'#15121c')}
  cap([0,.0,.1],[0,-.04,.52],.075,.04,BI,{id:'bico'});cap([0,.04,.1],[0,.03,.2],.07,.06,'#1b1418');esf(0,-.03,.5,.035,.03,.04,'#1b1418');cobra([[0,.065,.16],[0,.03,.48]],.012,'#f6a04a')})}
function aves(t){if(!ha('tucano'))return;const d=de('tucano'),yb=yBal(),P=[BXB,yb+.32,ZC];
 if(d<1.1){const u=io(d/1.1),p=pb2([[12,24,3],[9,22,2],[6,20,1],P],u);no([TR(...p),RY(-1.9+u*1.2)],()=>tucano(t,{voa:1}));return}
 if(!ha('final'))return no([TR(...P),RY(-.5+S(t*1.4)*.4)],()=>tucano(t,{bica:S(t*3)>.6?.6:0}));
 const f=de('final');if(f<1.2){const u=io(f/1.2),p=pb2([P,[5,6,1.5],[4.2,14,1.8],[2.3,PISO+.55,1.72]],u);return no([TR(...p),RY(-.9)],()=>tucano(t,{voa:1}))}
 no([TR(2.3,PISO+.55,1.72),RY(-.9+S(t*1.2)*.3)],()=>tucano(t,{bica:S(t*2.4)>.5?.5:0}))}
const pb2=(P,u)=>{const q=clamp(u)*(P.length-1),i=Math.min(P.length-2,Math.floor(q));return mixv(P[i],P[i+1],q-i)};
const E=(ev,ex,an)=>({ex,exAntes:an,dt:de(ev)});
const senta=(yc,o={})=>({quad:.42,pe:[-.15,.08,.45],pd:[.15,.08,.45],...o});
function heroina(t){const X=(x,y,z,ry,o)=>no([TR(x,y,z),RY(ry)],()=>exploradora(t,o)),yc=yCad(),SY=yc-.38;
 // 1) chega correndo ao pé da árvore e olha para cima
 if(!ha('real')){const u=clamp(TT/Math.max(.8,evento('real')-.2)),x=mix(-4.5,-1.6,io(u));return X(x,0,1.3,u<.95?1.5:.3,{...(u<.95?corre(t*13,.36,.22):{}),me:[-.3,.25,.3],md:u<.95?[.3,.25,.3]:[.25,.85,.32],cab:[-.45,u<.95?.3:0,0],boca:.8,ex:u<.95?'feliz':'assustado'})}
 // 2) acena lá embaixo (plano geral da árvore inteira)
 if(!ha('escada')){const s=S(t*12);return X(-1.6,0,1.3,.3,{...E('real','feliz','assustado'),md:[.45,.8+s*.12,.3],me:[-.3,.2,.2],cab:[-.3,0,0],boca:.8})}
 // 3) sobe a escada, mão por mão; depois pendura cansada e escorrega de volta
 if(!ha('polia')){const d=de('escada'),cansa=ha('amanha'),s=S(t*(cansa?3:10)),y=cansa?Math.max(0,2.6-Math.max(0,de('amanha')-1.2)*7):Math.min(2.6,d*.95);
  if(cansa&&de('amanha')>.2&&de('amanha')<1.2)for(let i=0;i<3;i++){const q=(t*2+i/3)%1;esf(.35+i*.12,y+1.45-q*.5,.15,.03,.05,.03,'#9fdcff',{mat:5,semSombra:1})}
  return X(0,y,.1,Math.PI,{...E(cansa?'amanha':'escada',cansa?'esforco':'feliz','feliz'),me:[-.25,cansa?.95:.8+s*.18,.2],md:[.25,cansa?.95:.8-s*.18,.2],pe:[-.15,.14+Math.max(0,s)*.2,.12],pd:[.15,.14+Math.max(0,-s)*.2,.12],cab:[cansa?.3:-.2,0,0],boca:cansa?.9:.5})}
 // 4) monta o elevador: amarra a cadeira (mãos trabalhando), depois senta
 if(!ha('desce')){const s=S(t*13),q=(1+s)/2;if(!ha('enche'))return X(CX-.7,0,ZC+.5,1.2,{...E(ha('balde')?'balde':ha('cadeira')?'cadeira':'polia','esforco','esforco'),tor:.25,me:[-.15,mix(.3,.55,q),.5],md:[.2,mix(.55,.3,q),.5],cab:[ha('cadeira')?.1:-.35,0,0],boca:.7});
  return X(CX,SY,ZC+.05,.25,senta(yc,{...E('enche','desconfiado','esforco'),me:[-.3,.5,.1],md:[.28,.95,.2],cab:[-.4,.3,0],boca:.3}))}
 // 5) sobe na cadeira, de cabelo ao vento; lá em cima amarra a cadeira no piso
 if(!ha('chuva')){if(!ha('trem')||de('desce')<2.4){const s=S(t*9);return X(CX,SY,ZC+.05,.2,senta(yc,{...E('desce','feliz','desconfiado'),me:[-.32,.55+s*.06,.05],md:[.32,.55-s*.06,.05],cab:[-.2,s*.2,0],boca:1}))}
  const s=S(t*12),q=(1+s)/2;return X(2.4,PISO,ZC+.4,1.4,{...E('trem','esforco','feliz'),tor:.35,me:[-.12,mix(.2,.45,q),.5],md:[.18,mix(.45,.2,q),.5],cab:[.25,0,0],boca:.6})}
 // 6) chuva: liga o cano da calha na caixa, depois pula de alegria
 if(!ha('rega')){if(!ha('caixa')){const s=S(t*14),q=(1+s)/2;return X(-1.25,PISO,1.35,-.9,{...E('chuva','esforco','esforco'),tor:.1,me:[-.15,mix(.95,1.05,q),.35],md:[.15,mix(1.05,.95,q),.35],cab:[-.25,0,0],boca:.7})}
  const d=de('caixa'),j=Math.max(0,S(d*7))*.25*(d<1.6?1:0);return X(-.6,PISO+j,1.2,-.4,{...E('caixa','feliz','esforco'),me:[-.5,.75+S(t*14)*.1,.15],md:[.5,.75-S(t*14)*.1,.15],boca:1})}
 // 7) em cima: aponta a horta regada; senta e desce
 if(!ha('vdesce')){const s=S(t*8);return X(3.0,PISO,1.3,1.9,{...E('rega','feliz','feliz'),md:[.4,.45+s*.08,.5],me:[-.3,.15,.2],tor:.25,cab:[.4,0,0],boca:.7})}
 // 8) desce na cadeira e fica sentada lá embaixo comendo cenoura
 if(!ha('meio')){const s=S(t*7),come=ha('tucano');return X(CX,SY,ZC+.05,.25,senta(yc,{...E(come?'tucano':'vdesce','feliz','feliz'),me:[-.3,.5,.05],md:come?[.12,.62+Math.max(0,s)*.15,.42]:[.3,.5,.05],cab:[come?-.1:-.2,0,0],boca:come?.4+Math.max(0,s)*.5:.8,mao:come?()=>cap([0,0,.04],[0,.02,.3],.035,.012,'#f08a2c'):null}))}
 // 9) sobe sem querer!
 if(!ha('final')){const s=S(t*16);return X(CX,SY,ZC+.05,.25,senta(yc,{...E('meio','assustado','feliz'),me:[-.42,.6+s*.12,.15],md:[.42,.6-s*.12,.15],cab:[-.3,0,0],boca:1}))}
 // 10) lá em cima, segura a placa da passagem com as duas mãos
 const s=S(t*6);return X(1.0,PISO,1.1,.3,{...E('final','desconfiado','assustado'),me:[-.2,.55+s*.04,.45],md:[.2,.55+s*.04,.45],cab:[.1,.4,0],boca:.4,mao:()=>no([TR(-.2,.15,.06)],()=>{bx(0,0,0,.62,.38,.04,'#f4ead6',{q:.02});bx(0,.12,.022,.5,.06,.01,'#c8402f',{q:.004});bx(0,-.02,.022,.42,.05,.01,'#3a2a44',{q:.004});bx(0,-.12,.022,.3,.05,.01,'#3a2a44',{q:.004})})})}
// câmera: [evento, atraso, olho, alvo, abertura, segue] (segue: 'c' = cadeira, 'b' = balde)
const CAM=[['ini',0,[-2.4,.9,7.5],[-1.4,3.2,-.6],.6],['real',.1,[3,13,64],[1,13.5,0],.62],['escada',0,[1.6,2.2,6.2],[0,2.2,-.2],.55],['amanha',.2,[-1.4,1.6,5.4],[0,2.0,-.2],.5],
 ['polia',0,[5.2,2.4,8.6],[3.8,1.1,.4],.55],['balde',0,[6.2,20.4,8.8],[4.0,19.8,.3],.55],['enche',0,[5.6,19.6,6.2],[4.3,18.9,.4],.5],['ench2',0,[5.2,1.8,6.6],[3.7,.9,.4],.55],
 ['desce',0,[6.2,1.9,7.6],[3.8,1.0,.4],.58,'c'],['trem',.5,[2.2,19.7,7.6],[2.3,18.8,.6],.56],['chuva',0,[-.4,20.3,9.5],[-.6,19.3,.4],.6],['caixa',0,[-.2,19.4,6.4],[-1.4,18.8,.6],.52],
 ['rega',0,[7.4,2.6,7.4],[5.4,.6,.5],.55],['vdesce',0,[6.2,1.9,7.6],[3.8,1.0,.4],.58,'c'],['ciclo',.1,[5,12,36],[2,11.5,0],.6],['tucano',0,[6.6,20.0,5.6],[4.6,19.0,.5],.52],
 ['meio',0,[6.2,1.9,7.6],[3.8,1.0,.4],.58,'c'],['bico',0,[6.0,1.7,4.4],[4.4,1.35,.5],.46,'b'],['final',.1,[1.7,19.7,7.6],[1.6,18.9,.9],.56]];
function camera(t){const Q=CAM.map(c=>evento(c[0])+c[1]);let i=0;for(let j=0;j<CAM.length;j++)if(TT>=Q[j]-.2)i=j;
 const A=n=>{const c=CAM[n],dv=clamp(TT-Q[n]+.2,0,4)*.15,s=n%2?1:-1,ay=c[5]==='c'?yCad()-BAIXO:c[5]==='b'?yBal()-.6:0;return[som(c[2],[s*dv,dv*.22+ay,-dv*1.2]),som(c[3],[0,ay,0])]};
 let[e,c]=A(i),q=i?io((TT-Q[i]+.2)/.52):1,f=CAM[i][4];if(q<1&&i){const[a,b]=A(i-1);if(Math.hypot(...sub(c,b))>6)q=1;} // salto grande (de cima da árvore para o chão): corte seco, sem rastro borrado
 if(q<1){const[a,b]=A(i-1);e=mixv(a,e,q);c=mixv(b,c,q);f=mix(CAM[i-1][4],f,q)}
 for(const n of['amanha','meio']){const x=de(n);if(x>0&&x<1.2){const m=Math.exp(-x*3.2)*.08;e[1]+=S(t*61)*m;c[1]+=S(t*53)*m}}
 return{e,c,fov:f}}
function mundo(t){chao(t);arvore(t);casa(t);elevador(t);chuva(t);aves(t);heroina(t);const cam=R3&&R3._cam&&R3._thumb?R3._cam:camera(t);return{cam,noite:entre('chuva','rega')?.25:0,neb:[.84,.93,.96],furos:[],lamp:[0,0,0,0]}}
window.sobre=(t,cm)=>{const J=[['ini','real','CASA NA ÁRVORE','#fffaf0',250,100,.1],['ini','real','MAIS ALTA DO BRASIL?','#F8CC54',370,96,.35],['real','escada','É REAL!','#7fe08a',290,150],['real','escada','ANGELIM-VERMELHO · 88,5 m','#fffaf0',400,56,.3],
 ['amanha','polia','CANSOU...','#ff6a57',300,140],['polia','enche','ELEVADOR!','#F8CC54',300,140],['enche','desce','BALDE + ÁGUA','#bfeeff',300,110],['desce','trem','SOBE!','#F8CC54',300,170],['trem','chuva','É REAL!','#7fe08a',290,150],['trem','chuva','TREM DE ÁGUA · DESDE 1890','#fffaf0',400,54,.3],
 ['chuva','rega','ÁGUA DA CHUVA','#bfeeff',300,110],['rega','ciclo','REGA A HORTA','#9fe08a',300,110],['ciclo','tucano','CICLO FECHADO!','#F8CC54',300,120],['tucano','meio','TUCANO NO BALDE','#ff9a3d',300,100],['meio','bico','+ MEIO QUILO!','#ff6a57',300,120],
 ['bico','final','BICO OCO: FAVO DE QUERATINA','#fffaf0',300,54],['bico','final','É REAL!','#7fe08a',190,120],['final',null,'PASSAGEM OU CONTRAPESO?','#F8CC54',300,80]];
 for(const[a,b,x,c,y,z,at]of J){const i=evento(a)+(at||.1),f=b?evento(b)-.05:R3.total-.4;if(t>=i&&t<f)letreiro(x,y,z,c,(t-i)/.38,(t-f+.15)/.15)}
 const cl=Math.max(clamp(1-t/.14),R3?clamp((t-R3.total+.12)/.12):0);if(cl>0){g.fillStyle=`rgba(235,248,255,${cl})`;g.fillRect(0,0,W,H)}};
window.capa=(t,cm)=>{letreiro('CASA NA ÁRVORE',215,110,'#fffaf0',9);letreiro('DE 88 METROS?',360,150,'#F8CC54',9)};
