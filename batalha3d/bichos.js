// Elenco em blocos. Todo bicho olha para +z e pisa em y=0. Medidas em "metros" do cenário.
// lod=true devolve a versão simples usada longe da câmera.
const i2=(s,a,b)=>s>0?a:b;
const BICHOS={
 trex(o={},lod){const m=new Malha(),c=o.cor||'#6a56a8',e=o.cor2||'#ff9a3d',b=o.barriga||'#e8dcc0',es='#463878';
  m.pivo(1,-.95,3.3,-.3).pivo(2,.95,3.3,-.3).pivo(5,0,4.6,1.5).pivo(6,0,4.75,2).pivo(7,0,3.5,-1.6).pivo(8,-.85,3.3,1.5).pivo(9,.85,3.3,1.5).pivo(11,0,6,2.5);
  m.cx(0,3.5,0,1.9,1.9,3.2,c).cx(0,2.72,.36,1.5,.6,2.6,b).cx(0,4.3,1.25,1.4,1.5,1.3,c,0,[-.35]);
  for(const[k,s]of[[1,-1],[2,1]]){m.cx(s*.95,2.75,-.3,.95,1.7,1.5,c,k);if(!lod)m.cx(s*.95,1.4,-.75,.6,1.5,.7,es,k);m.cx(s*.95,.55,-.35,.55,1,.55,es,k).cx(s*.95,.2,.15,.95,.4,1.5,c,k);if(!lod)for(const d of[-.3,0,.3])m.cx(s*.95+d,.14,.98,.2,.25,.35,'#f4ecd8',k,null,0)}
  m.cx(0,3.55,-2.2,1.4,1.3,1.5,c,7).cx(0,3.65,-3.4,1,.95,1.4,c,7).cx(0,3.8,-4.6,.6,.6,1.4,es,7);
  m.cx(0,5.5,2.1,1.65,1.4,1.5,c,5).cx(0,5.4,3.4,1.4,.95,1.6,c,5).cx(0,4.72,3,1.3,.42,2.2,es,6);
  if(!lod){for(let i=0;i<5;i++)for(const s of[-1,1]){m.cx(s*.62,4.86,2.45+i*.38,.14,.34,.2,'#fffdf2',5,null,0);m.cx(s*.52,5,2.6+i*.36,.12,.28,.16,'#fffdf2',6,null,0)}for(const x of[-.36,0,.36])m.cx(x,4.84,4.14,.17,.36,.14,'#fffdf2',5,null,0);
   m.cx(0,4.95,3,.8,.06,1.7,'#e8607a',6).cx(-.35,5.95,4.18,.2,.14,.1,'#2a2048',5).cx(.35,5.95,4.18,.2,.14,.1,'#2a2048',5);
   for(const[k,s]of[[8,-1],[9,1]])m.cx(s*.95,3,1.85,.28,.3,.8,es,k).cx(s*.95,2.75,2.2,.24,.5,.24,c,k).cx(s*.95,2.45,2.25,.3,.14,.2,'#f4ecd8',k,null,0);
   for(let i=0;i<5;i++)m.cx(0,4.52,1-i*.62,1.94-(i>3?.3:0),.14,.26,e);for(let i=0;i<3;i++)m.cx(0,4.24-i*.12,-2-i*.95,1.42-i*.36,.14,.3,e,7);m.cx(0,6.24,1.8,1.3,.14,.25,e,5).cx(0,6.24,2.35,1.3,.14,.25,e,5);
   m.olhos(.62,6.12,2.55,.42,c)}
  else{m.cx(0,4.95,3.3,1.42,.2,1.7,'#fffdf2',5,null,0).cx(0,4.5,-.2,1.95,.12,2.4,e).cx(-.6,6.2,2.6,.6,.6,.5,'#ffffff',5,null,0).cx(.6,6.2,2.6,.6,.6,.5,'#ffffff',5,null,0)}
  m.alt=6.4;m.passo=5;m.esp=8.5;return m.fim()},

 ave(o={},lod){const m=new Malha(),c=o.cor||'#f6f1e6',e=o.cor2||'#ddd2bd',cr=o.crista||'#e23b3b',bi=o.bico||'#ffb02e',pe=o.pe||'#f0912c';
  m.pivo(1,-.2,.5,0).pivo(2,.2,.5,0).pivo(5,0,1.05,.32).pivo(6,0,1.42,.72).pivo(7,0,.95,-.5).pivo(8,-.42,1,.05).pivo(9,.42,1,.05).pivo(10,0,1.85,.42).pivo(11,0,1.7,.6);
  for(const[k,s]of[[1,-1],[2,1]])m.cx(s*.2,.28,0,.1,.55,.1,pe,k).cx(s*.2,.05,.09,.3,.1,.36,pe,k);
  m.cx(0,.78,0,.84,.72,1.05,c).cx(0,.62,.02,.88,.3,.8,e);
  m.cx(0,1.1,-.62,.5,.6,.24,c,7,[.35]).cx(0,1.38,-.8,.36,.42,.2,e,7,[.5]);
  m.cx(0,1.32,.42,.52,.95,.5,c,5).cx(0,1.42,.8,.26,.16,.32,bi,5).cx(0,1.29,.76,.22,.1,.26,o.bico||'#e08a1c',6).cx(0,1.12,.7,.18,.24,.12,cr,6);
  if(!lod||o.crista!==null){m.cx(0,1.88,.52,.12,.2,.16,cr,o.chapeu?10:5).cx(0,1.92,.34,.12,.28,.18,cr,o.chapeu?10:5).cx(0,1.87,.16,.12,.18,.14,cr,o.chapeu?10:5)}
  m.cx(-.46,.85,-.02,.12,.44,.72,e,8).cx(.46,.85,-.02,.12,.44,.72,e,9);
  if(!lod)m.olhos(.24,1.66,.6,.21,c);else m.cx(-.2,1.62,.68,.2,.2,.08,'#ffffff',5,null,0).cx(.2,1.62,.68,.2,.2,.08,'#ffffff',5,null,0).cx(-.2,1.6,.72,.09,.1,.06,'#15121c',5,null,0).cx(.2,1.6,.72,.09,.1,.06,'#15121c',5,null,0);
  if(o.galo){for(const[y,z,h]of[[2.2,.62,.42],[2.32,.38,.62],[2.24,.12,.5],[2.08,-.1,.36]])m.cx(0,y,z,.2,h,.2,cr,5);m.cx(0,1.02,.74,.3,.42,.16,cr,6);for(let i=0;i<5;i++)m.cx((i-2)*.15,1.55+(2-Math.abs(i-2))*.12,-.95-Math.abs(i-2)*.04,.13,1.1,.2,i%2?'#1f6a55':'#2b3f8a',7,[-.45])}
  if(o.chapeu==='panela')m.cx(0,2.02,.4,.72,.36,.7,'#8d97a8',10).cx(0,1.86,.4,.84,.08,.82,'#b9c2d0',10).cx(.66,1.96,.4,.6,.1,.14,'#3a3f4c',10).cx(0,2.24,.4,.16,.1,.16,'#3a3f4c',10);
  if(o.mancha){m.cx(0,.74,.535,.56,.52,.03,e).cx(0,.97,.552,.64,.07,.03,'#1b1d26').cx(-.3,.8,.545,.07,.3,.03,'#1b1d26').cx(.3,.8,.545,.07,.3,.03,'#1b1d26');m.cx(0,1.07,.675,.5,.42,.02,e,5).cx(0,.99,.68,.52,.06,.02,'#1b1d26',5);for(const s of[-1,1])m.cx(s*.25,1.955,.62,.4,.05,.34,o.mancha,5,null,0).cx(s*.28,1.48,.66,.08,.22,.03,e,5)} // pinguim-africano: peito branco, faixa preta em ferradura e mancha rosa
  if(o.chapeu==='boia')for(let i=0;i<10;i++){const a=i/10*6.283;m.cx(Math.sin(a)*.62,.62,Math.cos(a)*.7,.42,.24,.26,i%2?'#ffffff':'#f0304a',0,[0,a])}
  if(o.chapeu==='gravata')m.cx(-.14,1,.72,.2,.2,.1,'#e23b3b',5).cx(.14,1,.72,.2,.2,.1,'#e23b3b',5);
  if(o.chapeu==='capa')m.cx(0,1.17,-.3,.96,.07,.92,'#d81f2b').cx(0,.84,-.8,1.02,.9,.06,'#d81f2b',7).cx(0,.42,-.82,1.04,.12,.07,'#a3121d',7).cx(0,1.08,.28,.66,.12,.22,'#f5c83a',5).cx(0,1.05,.4,.18,.18,.08,'#ffe27a',5,null,0); // capa vermelha (pato Bené, 26/12): a parte de trás balança com o rabo
  m.alt=1.9;m.passo=11;m.esp=1.9;return m.fim()},

 // mamíferos de 4 patas, refeitos em 26/12 a partir de fotos (Vitor: "estude todos os designs de animais"). o.esp muda a ANATOMIA, não só a cor:
 // urso (corcova, orelha redonda, focinho curto claro, garras, sem rabo) · leao (juba em camadas, queixo branco, rabo com tufo) · lobo (orelha em pé, focinho fino, bochecha branca, rabo peludo)
 // bode (chifre curvado pra trás, orelha de lado, barbicha, rabo em pé) · touro (cangote, chifre pra frente, focinho largo) · elefante (orelhões em leque, tromba, presas curvas, unhas)
 quadrupede(o={},lod){
  const m=new Malha(),E=o.esp||'',c=o.cor||'#c98a3c',e=o.cor2||'#8a5522',b=o.barriga||c,l=o.larg||1.1,cp=o.comp||2.2,ap=o.perna||1,ac=o.corpo||1.05,hc=o.cab||1,hy=ap+ac*.75+(o.pescoco??.25),hz=cp/2+.2;
  const pl=o.pata||l*.3,pa=o.patac||c;
  [[1,-1,1],[2,1,1],[3,-1,-1],[4,1,-1]].forEach(([k,s,f])=>{const x=s*(l*.5-pl*.5),z=f*cp*.36;m.pivo(k,x,ap+.1,z);
   m.cx(x,ap*.72+.1,z,pl*1.18,ap*.62,pl*(f<0?1.5:1.3),c,k).cx(x,ap*.3,z,pl,ap*.6,pl*1.05,pa,k).cx(x,.1,z+.07,pl*1.16,.2,pl*1.4,e,k);
   if(!lod){if(E==='urso'||E==='leao'||E==='onca'||E==='tigre'||E==='lobo')for(const d of[-.3,0,.3])m.cx(x+d*pl,.07,z+.07+pl*.76,pl*.16,.1,pl*(E==='urso'?.34:.16),E==='urso'?'#e9dcc4':'#3a2c24',k,null,0);
    if(E==='elefante')for(const d of[-.32,0,.32])m.cx(x+d*pl,.12,z+.08+pl*.7,pl*.24,.16,.06,'#d8d2c6',k,null,0);
    if(E==='touro'||E==='bode')m.cx(x,.08,z+.07+pl*.7,.05,.17,.06,'#0e0b0d',k,null,0)}});
  m.pivo(5,0,hy-.2,hz-.2).pivo(6,0,hy-.18*hc,hz+.3*hc).pivo(7,0,ap+ac*.8,-cp/2).pivo(10,0,hy+hc*.5,hz+.2).pivo(11,0,hy+.3*hc,hz+.3*hc);
  m.cx(0,ap+ac/2,0,l,ac*.8,cp,c).cx(0,ap+ac/2,0,l*.82,ac,cp*.95,c).cx(0,ap+.07,0,l*.72,.16,cp*.86,b);
  if(E==='urso')m.cx(0,ap+ac*.98,cp*.26,l*.72,ac*.36,cp*.34,c).cx(0,ap+ac*.62,-cp*.42,l*1.04,ac*.86,cp*.3,c).cx(0,hy-.1,hz-.42,l*.8,hc*.95,.6,c);
  if(E==='touro')m.cx(0,ap+ac*1.0,cp*.27,l*.8,ac*.42,cp*.4,c).cx(0,hy-.12,hz-.4,l*.7,hc*1.02,.7,c).cx(0,ap+.02,cp*.42,.2,ac*.55,.5,e);
  if(E==='lobo')m.cx(0,hy-.28,hz-.28,l*1.0,hc*.95,.55,c).cx(0,hy-.5,hz-.02,l*.62,hc*.6,.3,'#d9d4c8').cx(0,ap+ac*1.0,-.1,l*.5,.14,cp*.8,e);
  if(E==='bode')m.cx(0,hy-.42,hz-.18,hc*.55,hc*.95,.5,c,0,[.35]);
  if(E==='elefante')m.cx(0,ap+ac*.95,-.1,l*.74,ac*.24,cp*.62,c);
  const F=hz+.1+.425*hc; // frente da cabeça
  if(E==='bode'||E==='touro')m.cx(0,hy+.08*hc,hz+.05,.74*hc,.8*hc,.74*hc,c,5);
  else m.cx(0,hy+.05,hz+.1,.95*hc,.78*hc,.85*hc,c,5).cx(0,hy+.05,hz+.08,.8*hc,.94*hc,.8*hc,c,5);
  if(E==='leao'){const j=o.juba||'#5a3319',j2=o.juba2||'#c07a2c';
   // juba: anel externo escuro e irregular, anel interno dourado, peito
   for(const[x,y,w,h]of[[0,.72,1.15,.42],[-.72,.3,.42,1.0],[.72,.3,.42,1.0],[-.6,-.42,.5,.7],[.6,-.42,.5,.7],[0,-.78,1.0,.6]])m.cx(x*hc,hy+y*hc,hz-.12,w*hc,h*hc,.62*hc,j,5);
   for(const[x,y,w,h]of[[0,.55,.98,.26],[-.55,.12,.24,.86],[.55,.12,.24,.86],[0,-.55,.8,.34]])m.cx(x*hc,hy+y*hc,hz+.06,w*hc,h*hc,.6*hc,j2,5);
   m.cx(0,hy-.35*hc,hz-.45,1.2*hc,1.5*hc,.55*hc,j,0).cx(0,hy-.95*hc,hz-.18,.8*hc,.6*hc,.4*hc,j,0);
   for(const s of[-1,1])m.cx(s*.55*hc,hy+.66*hc,hz+.16,.26*hc,.24*hc,.16*hc,c,5).cx(s*.55*hc,hy+.64*hc,hz+.25,.14*hc,.13*hc,.03,'#3a241a',5)}
  if(E==='elefante'||o.tromba){for(let i=0;i<6;i++)m.cx(0,hy-.12*hc-i*.33*hc,hz+.6*hc+Math.sin(i*.55)*.16*hc,(.46-i*.045)*hc,.37*hc,(.44-i*.04)*hc,i%2?e:c,6);
   for(const s of[-1,1]){for(const[x,y,w,h]of[[.68,.16,.5,1.1],[1.0,.2,.42,1.24],[1.3,.28,.3,.9],[.9,-.5,.4,.3]])m.cx(s*x*hc,hy+y*hc,hz-.1-x*.1*hc,w*hc,h*hc,.12,x>1.2?e:c,5);m.cx(s*.98*hc,hy+.16*hc,hz-.08,.56*hc,.8*hc,.06,'#a08a88',5);
    m.cx(s*.34*hc,hy-.36*hc,hz+.6*hc,.14*hc,.36*hc,.15*hc,'#fff6e0',5,null,0).cx(s*.36*hc,hy-.56*hc,hz+.74*hc,.12*hc,.14*hc,.36*hc,'#fff6e0',5,null,0).cx(s*.36*hc,hy-.5*hc,hz+.94*hc,.09*hc,.14*hc,.16*hc,'#fff6e0',5,null,0)}}
  else{
   const T={urso:[.52,.36,.4,-.14],leao:[.56,.38,.36,-.12],lobo:[.36,.28,.66,-.12],bode:[.42,.4,.5,-.16],touro:[.62,.46,.5,-.24],onca:[.54,.38,.32,-.14],tigre:[.58,.36,.36,-.15]}[E]||[.55,.38,o.focinho||.5,-.1],[fw,fh,fl,fy]=T,f=fl*hc,mz=F+f/2-.02,my=hy+fy*hc,foc=o.foc||b;
   m.cx(0,my,mz,fw*hc,fh*hc,f,foc,5);m.cx(0,my-fh*.5*hc,mz-.08*hc,fw*.72*hc,.16*hc,f*.7,'#6a2428',5);if(E!=='touro')m.cx(0,my+fh*.42*hc,mz-.06*hc,fw*.6*hc,fh*.4*hc,f*.9,c,5);
   m.cx(0,my-fh*.6*hc,mz-.05*hc,fw*.84*hc,.18*hc,f*.88,E==='leao'?'#f7f0e2':E==='lobo'?'#efeade':e,6);
   const ny=my+(E==='touro'?.02:fh*.36)*hc;if(E==='touro'){m.cx(0,ny,F+f,.56*hc,.3*hc,.08,o.nariz||'#4a4148',5,null,0);for(const s of[-1,1])m.cx(s*.15*hc,ny+.02*hc,F+f+.04,.12*hc,.1*hc,.04,'#120d10',5,null,0)}
   else{m.cx(0,ny,F+f-.01,(E==='urso'?.28:E==='lobo'?.24:E==='bode'?.16:.26)*hc,(E==='bode'?.08:.17)*hc,.1,E==='leao'?'#6b3a34':'#1d161c',5,null,0);if(!lod)m.cx(0,ny-.17*hc,F+f+.005,.03*hc,.16*hc,.03,'#2a1c1c',5,null,0)}
   if(!lod&&(E==='leao'||E==='lobo'||E==='onca'||E==='tigre'||!E))for(const s of[-1,1])m.cx(s*fw*.34*hc,my-fh*.56*hc,F+f*.86,.07*hc,.15*hc,.07*hc,'#fffdf2',5,null,0);
   if(!lod&&E==='urso')for(const s of[-1,1])m.cx(s*fw*.3*hc,my-fh*.5*hc,F+f*.7,.06*hc,.12*hc,.06*hc,'#fffdf2',6,null,0);
   if(E==='urso')for(const s of[-1,1]){m.cx(s*.44*hc,hy+.55*hc,hz+.02,.34*hc,.26*hc,.16*hc,c,5).cx(s*.44*hc,hy+.58*hc,hz+.02,.24*hc,.34*hc,.15*hc,c,5);if(!lod)m.cx(s*.44*hc,hy+.55*hc,hz+.11,.17*hc,.17*hc,.03,'#8f6a49',5)}
   if(E==='lobo'){for(const s of[-1,1]){m.cx(s*.32*hc,hy+.58*hc,hz,.3*hc,.22*hc,.16*hc,c,5).cx(s*.33*hc,hy+.76*hc,hz,.2*hc,.2*hc,.14*hc,c,5).cx(s*.34*hc,hy+.92*hc,hz,.1*hc,.16*hc,.12*hc,e,5);if(!lod)m.cx(s*.32*hc,hy+.64*hc,hz+.09,.14*hc,.26*hc,.02,'#d8c3b0',5);m.cx(s*.44*hc,hy-.14*hc,hz+.22,.2*hc,.42*hc,.56*hc,'#efeade',5)}m.cx(0,hy+.36*hc,F-.02,.2*hc,.34*hc,.06,e,5)}
   if(E==='bode')for(const s of[-1,1]){const h='#6b6258';m.cx(s*.18*hc,hy+.62*hc,hz-.02,.15*hc,.34*hc,.17*hc,h,5,[-.35],0).cx(s*.22*hc,hy+.84*hc,hz-.2*hc,.13*hc,.3*hc,.15*hc,h,5,[-.95],0).cx(s*.27*hc,hy+.86*hc,hz-.44*hc,.1*hc,.28*hc,.11*hc,h,5,[-1.6],0).cx(s*.31*hc,hy+.76*hc,hz-.62*hc,.08*hc,.2*hc,.09*hc,h,5,[-2.2],0);m.cx(s*.56*hc,hy+.32*hc,hz-.06,.42*hc,.16*hc,.1*hc,c,5,[0,s*.2,s*.12]).cx(s*.58*hc,hy+.31*hc,hz,.28*hc,.08*hc,.03,'#d9a99a',5,[0,s*.2,s*.12])}
   if(E==='touro')for(const s of[-1,1]){const h='#f0e6cf';m.cx(s*.5*hc,hy+.44*hc,hz+.05,.36*hc,.17*hc,.18*hc,h,5,[0,-s*.25],0).cx(s*.72*hc,hy+.46*hc,hz+.2*hc,.17*hc,.15*hc,.34*hc,h,5,[0,s*.25],0).cx(s*.74*hc,hy+.56*hc,hz+.46*hc,.12*hc,.12*hc,.3*hc,'#d9ccb0',5,[-.55],0).cx(s*.72*hc,hy+.7*hc,hz+.6*hc,.08*hc,.16*hc,.1*hc,'#2a2326',5,null,0);m.cx(s*.54*hc,hy+.2*hc,hz-.05,.34*hc,.18*hc,.1*hc,c,5,[0,0,-s*.25])}
   if(E==='touro')m.cx(0,hy+.52*hc,hz+.06,.42*hc,.16*hc,.5*hc,e,5);
   if(!E)for(const s of[-1,1])m.cx(s*.34*hc,hy+.58*hc,hz,.26*hc,(o.orelha||.28)*hc,.14*hc,e,5);
  }
  if(E==='onca'){const pt='#2a1a12',dn='#b9782a';for(const s of[-1,1]){m.cx(s*.42*hc,hy+.52*hc,hz+.02,.28*hc,.24*hc,.14*hc,c,5).cx(s*.42*hc,hy+.55*hc,hz-.03,.3*hc,.22*hc,.1*hc,pt,5);m.cx(s*.46*hc,hy-.22*hc,hz+.3*hc,.2*hc,.34*hc,.5*hc,'#f4ead6',5);
    const X=s*(l*.5+.012);for(let i=0;i<5;i++)for(let j=0;j<3;j++){const z=(i-2)*cp*.2+(j%2)*cp*.09,y=ap+ac*(.26+j*.26);if(lod&&(i+j)%2)continue;m.cx(X,y,z,.03,ac*.2,cp*.135,pt).cx(X+s*.006,y,z,.03,ac*.115,cp*.08,dn);if(!lod)m.cx(X+s*.012,y,z,.03,ac*.04,cp*.026,pt)}
    if(!lod)for(const[a,b,z]of[[.2,.42,.0],[.34,.36,-.1],[.12,.46,-.2],[.4,.1,.12]])m.cx(s*a*hc,hy+b*hc,F+z*hc-.03,.08*hc,.07*hc,.07,pt,5);if(!lod)for(const k of[1,2,3,4])for(const y of[.3,.55])if((k%2?-1:1)===s)m.cx(s*(l*.5-pl*.5)+s*pl*.6,ap*y+.1,(k<3?1:-1)*cp*.36,.04,.1,.14,pt,k)}
   for(let i=0;i<5;i++)for(const s of[-1,1])m.cx(s*l*.2,ap+ac+.012,(i-2)*cp*.19+(s>0?.1:0),l*.2,.03,cp*.1,pt).cx(s*l*.2,ap+ac+.018,(i-2)*cp*.19+(s>0?.1:0),l*.11,.03,cp*.05,dn);
   for(let i=0;i<5;i++)m.cx(0,ap+ac*.72-i*.2,-cp/2-.12-Math.sin(i*.7)*.28,.17,.22,.17,i%2?pt:c,7)}
  // TIGRE (31/12, estudo: WWF; WWF-Austrália; National Geographic): 1) laranja com LISTRAS pretas finas e verticais no corpo, nas patas e na cara;
  // 2) SEM juba: cabeça redonda com suíças brancas largas dos lados, focinho e queixo brancos, manchas brancas acima dos olhos;
  // 3) orelhas pequenas e redondas, pretas atrás com a MANCHA BRANCA (a tigre mãe abaixa as orelhas e os filhotes se escondem); ficam no pivô 10 para poder abaixar;
  // 4) rabo comprido com anéis pretos e ponta preta; 5) corpo comprido, baixo e musculoso, peito e barriga brancos, patas grandes.
  if(E==='tigre'){const K='#1b1410',W='#f7f2e8';m.pivo(10,0,hy+.36*hc,hz-.04);
   for(const s of[-1,1]){m.cx(s*.36*hc,hy+.5*hc,hz-.04,.28*hc,.25*hc,.13*hc,c,10).cx(s*.36*hc,hy+.5*hc,hz-.115,.29*hc,.26*hc,.03,K,10).cx(s*.36*hc,hy+.49*hc,hz-.135,.13*hc,.11*hc,.02,W,10,null,0).cx(s*.36*hc,hy+.48*hc,hz+.03,.16*hc,.14*hc,.02,'#f2dcc0',10);
    m.cx(s*.43*hc,hy-.16*hc,hz+.26*hc,.26*hc,.38*hc,.5*hc,W,5).cx(s*.56*hc,hy-.22*hc,hz+.18*hc,.12*hc,.26*hc,.3*hc,W,5);
    m.cx(s*.19*hc,hy+.27*hc,F-.005,.17*hc,.08*hc,.03,W,5,null,0);
    for(let j=0;j<2;j++)m.cx(s*.482*hc,hy+(.16-.15*j)*hc,hz+.05*hc,.02,.05*hc,.34*hc,K,5,[0,0,0]);
    for(let j=0;j<2;j++)m.cx(s*.6*hc,hy+(-.14-.1*j)*hc,hz+.2*hc,.02,.04*hc,.22*hc,K,5)}
   for(const x of[-.14,0,.14])m.cx(x*hc,hy+(x?.41:.44)*hc,F-.004,.065*hc,(x?.14:.22)*hc,.03,K,5,null,0);for(const x of[-.3,-.1,.1,.3])m.cx(x*hc,hy+.475*hc,hz+.1,.05*hc,.03,.4*hc,K,5);
   for(const s of[-1,1])for(const y of[-.06,-.2])m.cx(s*.45*hc,hy+y*hc,hz+.515*hc,.2*hc,.035*hc,.02,K,5,[0,0,s*.25],0);
   for(let i=0;i<7;i++){const z=(i-3)*cp*.135+(i%2)*.04,inc=(i%2?.22:-.18);if(lod&&i%2)continue;
    for(const s of[-1,1])m.cx(s*(l*.5+.014),ap+ac*.55,z,.03,ac*.66,cp*.032,K,0,[inc,0,0]);
    m.cx(0,ap+ac+.014,z,l*.7,.03,cp*.036,K)}
   if(!lod)for(const k of[1,2,3,4]){const sx=k%2?-1:1;for(const y of[.42,.62,.82])m.cx(sx*(l*.5-pl*.5)+sx*pl*.62,ap*y+.1,(k<3?1:-1)*cp*.36,.04,.06,pl*1.25,K,k)}
   for(let i=0;i<10;i++){const y=ap+ac*.74-Math.sin(i/9*2.6)*.42;m.cx(0,y,-cp/2-.1-i*.19,.17,.19,.3,i>=8?K:i%2?K:c,7)}}
  // rabo de cada um
  if(E==='onca'||E==='tigre');else if(E==='urso')m.cx(0,ap+ac*.72,-cp/2-.12,.26,.24,.22,c,7);
  else if(E==='lobo')m.cx(0,ap+ac*.62,-cp/2-.18,.24,.3,.4,c,7,[-.6]).cx(0,ap+ac*.3,-cp/2-.36,.32,.62,.34,c,7,[-.15]).cx(0,ap-.08,-cp/2-.4,.22,.3,.24,'#2b2a30',7);
  else if(E==='bode')m.cx(0,ap+ac*.95,-cp/2-.1,.2,.4,.16,c,7,[-.5]).cx(0,ap+ac*1.22,-cp/2-.22,.24,.24,.16,'#fff',7,[-.5]);
  else{m.cx(0,ap+ac*.72,-cp/2-.1,.13,.13,.34,c,7,[.7]).cx(0,ap+ac*.3,-cp/2-.25,.11,ac*.8,.11,c,7).cx(0,ap-.12,-cp/2-.25,.24,.34,.22,E==='leao'?'#3a2115':e,7)}
  if(o.chapeu==='panela')m.cx(0,hy+.72*hc,hz+.1,.9*hc,.4*hc,.85*hc,'#8d97a8',10).cx(.8*hc,hy+.68*hc,hz+.1,.7*hc,.12,.16,'#3a3f4c',10);
  if(o.capa){const r=o.capa===1||o.capa===true?'#d81f2b':o.capa;m.cx(0,ap+ac+.05,-cp*.1,l*1.08,.08,cp*.7,r);for(const s of[-1,1])m.cx(s*(l*.54+.04),ap+ac*.55,-cp*.1,.07,ac*.95,cp*.7,r);m.cx(0,hy-.45*hc,hz-.3,1.0*hc,.18*hc,.2,'#f5c83a')} // capa vermelha no lombo (o touro desertor)
  if(o.barba){m.cx(0,hy-.5*hc,hz+.72*hc,.2*hc,.36*hc,.18*hc,o.barba,5).cx(0,hy-.72*hc,hz+.72*hc,.12*hc,.2*hc,.12*hc,o.barba,5)}
  if(o.cachecol){const[c1,c2]=o.cachecol;for(let i=0;i<4;i++)m.cx(0,hy-.5*hc+i*.001,hz-.36+i*.13,1.0*hc,.34*hc,.14,i%2?c2:c1);m.cx(.4*hc,hy-.95*hc,hz-.05,.2,.6*hc,.12,c1,0,[0,0,.15]).cx(.42*hc,hy-1.28*hc,hz-.05,.22,.16,.13,c2,0,[0,0,.15])}
  const ox=(E==='bode'||E==='touro'?.24:.24)*hc,oy=hy+(E==='touro'?.18:.27)*hc,oz=F-(E==='bode'||E==='touro'?.14:.03)*hc,or=(o.olho||(E==='bode'?.2:.18))*hc;
  if(!lod){m.olhos(ox,oy,oz,or,o.palp||(E==='leao'?'#a86e2c':c));m.piv[11]=[0,oy+or*1.3,oz]}
  else for(const s of[-1,1])m.cx(s*ox,oy,oz+or*.8,or*1.5,or*1.3,.05,'#ffffff',5,null,0).cx(s*ox,oy-.01,oz+or*.8+.035,or*.75,or*.85,.03,'#15121c',5,null,0).cx(s*ox,oy+or*.75,oz+or*.8+.02,or*1.8,or*.5,.12,E==='touro'?e:c,5,[0,0,s*.25]);
  m.alt=hy+.9*hc;m.passo=9;m.esp=cp*1.6;return m.fim()},

 // PINGUIM de verdade (26/12, veto do Vitor): em pé, corpo de barril, dorso preto e barriga branca, faixa preta em ferradura, pintinhas,
 // máscara preta com faixa branca que contorna a bochecha, bico preto fino com anel claro, nadadeiras compridas (8 e 9), pé preto, rabinho curto
 pinguim(o={},lod){const m=new Malha(),P=o.cor||'#23252f',B=o.cor2||'#fbfaf5',R=o.mancha||'#ff9db0',bk=o.bico||'#1b1b22',boia=o.chapeu==='boia',AF=o.africano!==0;
  m.pivo(1,-.24,.18,.05).pivo(2,.24,.18,.05).pivo(5,0,1.5,0).pivo(6,0,1.72,.34).pivo(7,0,.25,-.42).pivo(8,-.46,1.32,0).pivo(9,.46,1.32,0).pivo(10,0,2.16,0).pivo(11,0,2,.3);
  for(const[k,s]of[[1,-1],[2,1]]){m.cx(s*.24,.06,.16,.34,.12,.5,'#2b2a31',k);if(!lod)for(const d of[-.11,0,.11])m.cx(s*.24+d,.05,.44,.07,.09,.14,'#15141a',k,null,0)}
  const L=[[.22,.78,.24,.62],[.46,.98,.28,.78],[.74,1.04,.3,.82],[1.02,.98,.28,.76],[1.27,.84,.24,.66],[1.46,.66,.18,.56]];
  for(const[y,w,h,d]of L)m.cx(0,y,-.03,w,h+.01,d,P).cx(0,y,-.03,w*.8,h+.01,d*1.1,P).cx(0,y,d*.5+.0,w*.78,h+.012,.12,B).cx(0,y,d*.5-.06,w*.93,h+.012,.1,B);
  if(AF){ // ferradura preta: arco no alto do peito descendo pelos dois lados
   m.cx(0,1.3,.4,.5,.07,.03,P).cx(0,1.3,.4,.4,.09,.03,P);for(const s of[-1,1]){m.cx(s*.28,1.22,.42,.09,.16,.05,P,0,[0,0,s*.5]).cx(s*.335,1.0,.455,.075,.34,.05,P).cx(s*.34,.72,.485,.07,.32,.05,P).cx(s*.32,.46,.465,.065,.28,.05,P)}
   if(!lod)for(const[x,y]of[[-.12,1.08],[.1,.92],[-.05,.7],[.17,.62],[-.18,.5]])m.cx(x,y,.48,.045,.045,.03,P,0,null,0)}
  for(const[k,s]of[[8,-1],[9,1]]){const a=s*(boia?.75:.24),r=[0,0,a],dx=x=>s*.5+Math.sin(a)*x,dy=x=>1.32-Math.cos(a)*x;m.cx(dx(.2),dy(.2),0,.13,.44,.34,P,k,r).cx(dx(.52),dy(.52),-.01,.11,.4,.3,P,k,r).cx(dx(.78),dy(.78),-.03,.09,.22,.2,P,k,r).cx(dx(.42)-s*.05,dy(.42),0,.05,.62,.26,B,k,r)}
  m.cx(0,.24,-.5,.34,.14,.3,P,7,[-.5]).cx(0,.17,-.62,.2,.1,.2,P,7,[-.5]);
  // cabeça
  m.cx(0,1.68,0,.6,.24,.56,P,5).cx(0,1.86,0,.7,.36,.64,P,5).cx(0,2.06,-.01,.58,.16,.54,P,5);
  if(AF){ // faixa branca larga (do bico, por cima do olho, contornando a bochecha até o peito) e máscara preta só no meio
   m.cx(0,1.6,.14,.66,.24,.4,B,5).cx(0,1.8,.1,.74,.42,.5,B,5).cx(0,2.0,.12,.6,.16,.44,B,5).cx(0,2.13,.02,.5,.1,.5,P,5).cx(0,2.06,.2,.2,.16,.36,P,5);
   m.cx(0,1.78,.345,.34,.3,.05,P,5).cx(0,1.68,.35,.42,.16,.05,P,5);for(const s of[-1,1])m.cx(s*.3,1.72,.2,.16,.18,.36,P,5);
   for(const s of[-1,1])m.cx(s*.17,2.01,.35,.17,.08,.05,R,5,[0,0,-s*.25])}
  else m.cx(0,1.7,.3,.4,.24,.05,B,5);
  const b2=AF?'#4a4a55':bk;m.cx(0,1.76,.48,.2,.17,.3,b2,5).cx(0,1.75,.62,.17,.15,.1,AF?'#d5d2cc':b2,5,null,0).cx(0,1.74,.72,.14,.13,.14,b2,5).cx(0,1.68,.79,.09,.11,.07,b2,5).cx(0,1.65,.46,.16,.06,.28,'#2b2b33',6);
  if(!lod)m.olhos(.185,1.88,.3,.105,AF?R:P);else for(const s of[-1,1])m.cx(s*.165,1.87,.36,.13,.13,.03,'#fff',5,null,0).cx(s*.16,1.86,.385,.07,.08,.03,'#0c0b10',5,null,0);
  if(o.bazuca){const z0=.42;for(const[z,w,c]of[[.0,.30,'#e8872b'],[.24,.25,'#f3efe4'],[.48,.25,'#e8872b'],[.72,.33,'#c9d3dd']])m.cx(.2,1.9,z0+z,w,w,.24,c,5);m.cx(.2,1.9,z0+.845,.21,.21,.02,'#16202c',5,null,0).cx(.2,2.1,z0+.2,.1,.12,.2,'#4a5563',5);m.cx(0,2.0,-.02,.76,.09,.7,'#4a5563',5)} // canhão de neve no olho (parte 2, plano de um inscrito)
  if(boia)for(let i=0;i<12;i++){const a=i/12*6.283;m.cx(Math.sin(a)*.74,.62,Math.cos(a)*.66,.44,.28,.28,i%2?'#ffffff':'#f0304a',0,[0,a])}
  m.alt=2.15;m.passo=11;m.esp=1.7;return m.fim()},

 // PATO (pato-real macho): corpo de barquinho na horizontal, pescoço fino, cabeça verde redonda, coleira branca, peito castanho, BICO LARGO E CHATO, pé de pato laranja, rabo arrebitado
 pato(o={},lod){const m=new Malha(),V=o.cor||'#177a4c',G=o.cor2||'#cfcbc4',K=o.peito||'#7a4027',Y=o.bico||'#f3bf2f',L='#f27a1c',A=o.asa||'#9c8f80';
  m.pivo(1,-.2,.5,.02).pivo(2,.2,.5,.02).pivo(5,0,1.1,.5).pivo(6,0,1.72,.86).pivo(7,0,.95,-.7).pivo(8,-.42,1.02,.1).pivo(9,.42,1.02,.1).pivo(10,0,2.05,.6).pivo(11,0,1.95,.8);
  for(const[k,s]of[[1,-1],[2,1]])m.cx(s*.2,.3,.02,.1,.46,.1,L,k).cx(s*.2,.05,.14,.22,.1,.22,L,k).cx(s*.2,.045,.32,.38,.09,.22,L,k);
  for(const[z,w,h,y]of[[-.72,.46,.36,.92],[-.48,.72,.54,.86],[-.18,.86,.64,.82],[.14,.88,.66,.82],[.42,.76,.6,.86]])m.cx(0,y,z,w,h,.34,z>.3?K:G).cx(0,y,z,w*.78,h*1.12,.33,z>.3?K:G);
  m.cx(0,.9,.6,.56,.46,.16,K).cx(0,1.08,-.94,.34,.14,.3,'#26262c',7,[.45]).cx(0,1.24,-1.02,.16,.16,.16,'#26262c',7,[.9]).cx(0,.98,-.94,.4,.1,.24,'#fff',7,[.35]);
  for(const[k,s]of[[8,-1],[9,1]])m.cx(s*.46,.96,-.08,.12,.42,.8,A,k).cx(s*.45,1.0,-.56,.1,.26,.36,'#6d5b4c',k).cx(s*.525,.86,-.3,.03,.12,.26,'#2f57d6',k,null,0).cx(s*.525,.94,-.3,.03,.04,.26,'#fff',k,null,0);
  m.cx(0,1.14,.5,.44,.1,.42,'#ffffff',5).cx(0,1.3,.5,.36,.34,.36,V,5).cx(0,1.56,.54,.42,.24,.42,V,5).cx(0,1.78,.6,.6,.34,.6,V,5).cx(0,1.78,.6,.5,.48,.5,V,5);
  m.cx(0,1.74,.96,.32,.15,.2,Y,5).cx(0,1.7,1.12,.42,.1,.28,Y,5).cx(0,1.685,1.28,.36,.08,.12,Y,5).cx(0,1.62,1.06,.34,.07,.34,'#d99a1e',6);if(!lod)for(const s of[-1,1])m.cx(s*.07,1.8,1.05,.04,.03,.05,'#6b4a10',5,null,0);
  if(!lod)m.olhos(.21,1.88,.78,.14,V);else for(const s of[-1,1])m.cx(s*.2,1.86,.9,.15,.15,.03,'#fff',5,null,0).cx(s*.2,1.85,.92,.08,.09,.03,'#0c0b10',5,null,0);
  if(o.chapeu==='panela')m.cx(0,2.12,.58,.68,.34,.66,'#8d97a8',10).cx(.62,2.08,.58,.56,.1,.14,'#3a3f4c',10);
  if(o.chapeu==='capa')m.cx(0,1.2,.2,.8,.07,.5,'#d81f2b').cx(0,1.17,-.3,.98,.07,.8,'#d81f2b').cx(0,.94,-.95,1.0,.62,.06,'#d81f2b',7,[-.35]).cx(0,1.1,.74,.5,.12,.08,'#f5c83a').cx(0,1.06,.8,.16,.16,.06,'#ffe27a',0,null,0);
  m.alt=2.05;m.passo=11;m.esp=2;return m.fim()},

 // preguiça de verdade (26/12, veto do Vitor no modelo antigo, que era um urso): SENTADA, cabeça redonda sem orelha, rosto claro e chato,
 // faixa escura descendo dos olhos, sorriso, braços compridos (pivôs 8 e 9) com 3 garras. o.gigante = megatério (focinho, garras e rabo maiores)
 preguica(o={},lod){const m=new Malha(),c=o.cor||'#a48c6c',e=o.cor2||'#7d6749',f=o.rosto||'#ecdcb8',k0=o.mascara||'#4a3526',v=o.musgo||'#8f9a5c',gr='#efe4c8',G=o.gigante?1.25:1;
  m.pivo(1,-.4,.35,.2).pivo(2,.4,.35,.2).pivo(5,0,1.62,.1).pivo(6,0,1.8,.6).pivo(7,0,.35,-.55).pivo(8,-.52,1.42,.08).pivo(9,.52,1.42,.08).pivo(10,0,2.5,.15).pivo(11,0,2.2,.6);
  for(const[y,w,h,d]of[[.16,1.2,.32,1.0],[.48,1.38,.36,1.14],[.82,1.32,.36,1.08],[1.14,1.16,.32,.94],[1.42,.96,.3,.8]])m.cx(0,y,-.05,w,h,d,c).cx(0,y,-.05,w*.8,h,d*1.12,c);
  m.cx(0,.62,.56,.74,.8,.06,f).cx(0,.62,.55,.92,.52,.06,f);
  if(!lod){[[-.4,1.2,-.5],[.3,1.32,-.44],[0,.95,-.68],[-.3,.62,-.68],[.42,.72,-.62],[.05,.4,-.68]].forEach(([x,y,z],i)=>m.cx(x,y,z,.3,.34,.14,i%2?v:e,0,[.35]));for(const s of[-1,1])m.cx(s*.68,.62,-.1,.1,.5,.5,e).cx(s*.62,1.05,-.1,.1,.3,.44,i2(s,v,e))}
  for(const[k,s]of[[1,-1],[2,1]]){m.cx(s*.46,.24,.42,.42,.42,.72,c,k).cx(s*.48,.24,.82,.36,.36,.2,e,k);for(const d of[-.12,0,.12])m.cx(s*.48+d,.14,1.02,.07,.1,.3*G,gr,k,[.25],0)}
  for(const[k,s]of[[8,-1],[9,1]]){m.cx(s*.68,1.2,.12,.36,.62,.4,c,k,[-.2,0,s*.18]).cx(s*.79,.76,.26,.32,.64,.36,c,k,[-.24]).cx(s*.79,.4,.38,.34,.26,.38,e,k,[-.24]);if(!lod)m.cx(s*.93,.95,.18,.08,.5,.26,e,k,[-.2]);
   for(const d of[-.12,0,.12])m.cx(s*.79+d,.2,.5,.08,.26*G,.1,gr,k,[-.35],0).cx(s*.79+d,.07,.62,.07,.09,.22*G,gr,k,[.15],0)}
  for(const[y,w,h,d]of[[1.68,.8,.22,.72],[1.88,1.06,.26,.92],[2.12,1.16,.28,1.0],[2.36,1.06,.24,.92],[2.54,.8,.16,.7]])m.cx(0,y,.12,w,h,d,c,5).cx(0,y,.12,w*.8,h,d*1.08,c,5);
  m.cx(0,2.1,.62,.98,.5,.1,f,5).cx(0,2.1,.64,.8,.7,.1,f,5).cx(0,2.44,.6,.62,.1,.12,e,5);
  for(const s of[-1,1]){m.cx(s*.27,2.17,.68,.34,.26,.06,k0,5,[0,0,-s*.42]).cx(s*.43,2.05,.67,.24,.17,.06,k0,5,[0,0,-s*.6])}
  if(o.gigante)m.cx(0,1.94,.8,.5,.36,.4,f,5).cx(0,2.04,1.02,.3,.18,.1,'#2a1c18',5,null,0);
  else m.cx(0,1.98,.73,.36,.24,.14,'#f6ead0',5).cx(0,2.05,.82,.24,.15,.1,'#2a1c18',5,null,0);
  const bz=o.gigante?1.01:.8,by=o.gigante?1.84:1.88;m.cx(0,by-.05,bz-.06,.4,.1,.12,'#f6ead0',6);m.cx(0,by,bz,.26,.035,.03,'#4a2a26',5,null,0);for(const s of[-1,1])m.cx(s*.17,by+.03,bz,.1,.035,.03,'#4a2a26',5,[0,0,s*.6],0);
  if(!lod){for(const[x,y,z,r]of[[-.2,2.66,.1,-.3],[.05,2.7,.16,.1],[.26,2.64,.06,.35]])m.cx(x,y,z,.2,.18,.26,x>0.2?v:e,5,[0,0,-r]);m.olhos(.25,2.2,.62,.125,k0)}
  else for(const s of[-1,1])m.cx(s*.25,2.18,.72,.13,.13,.04,'#ffffff',5,null,0).cx(s*.25,2.17,.745,.08,.09,.03,'#15121c',5,null,0);
  m.cx(0,.3,-.68,.26,.24,o.gigante?.9:.24,e,7);
  if(o.oculos){const co=o.oculos;m.cx(0,2.5,.12,1.13,.09,1.02,co,5);for(const s of[-1,1])m.cx(s*.22,2.52,.66,.38,.26,.1,co,5,[-.25]).cx(s*.22,2.525,.71,.27,.16,.06,'#8fe0ff',5,[-.25],0);m.cx(0,2.52,.68,.1,.08,.08,co,5)} // óculos de natação na TESTA: o rosto fica livre
  m.alt=2.65;m.passo=5;m.esp=2.1;m.sono=1;return m.fim()},

 // ESCORPIÃO (29/12, estudo: Australian Museum; San Diego Zoo): 1) duas pinças grandes na ponta de braços compridos, na frente;
 // 2) cauda comprida em gomos, erguida e curvada por cima das costas, com o ferrão em gancho na ponta; 3) OITO patas finas, mais claras;
 // 4) corpo baixo e achatado, em placas, sem cintura; 5) casca dura marrom a dourada. o.uv = brilho azul-verde da luz ultravioleta; o.bebe = filhote branco
 escorpiao(o={},lod){const m=new Malha(),U=o.uv,B=o.bebe,A=U?2:1,c=U?'#2fe6c8':B?'#f4f0e6':o.cor||'#8f5d2c',e=U?'#17b9a4':B?'#dcd5c6':o.cor2||'#5f3b1b',p=U?'#8affea':B?'#fbf8f1':o.pata||'#c99a5e',fe=U?'#d9fff6':B?'#cfc6b4':'#3a2312';
  m.pivo(1,-.42,.42,.3).pivo(2,.42,.42,.3).pivo(3,-.42,.42,-.3).pivo(4,.42,.42,-.3).pivo(5,0,.44,.62).pivo(6,0,.4,1.05).pivo(7,0,.46,-.72).pivo(8,-.38,.44,.95).pivo(9,.38,.44,.95);
  const seg=(a,b,n,w,co,k)=>{for(let i=0;i<=n;i++){const u=i/n;m.cx(a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u,a[2]+(b[2]-a[2])*u,w,w,w,co,k,null,A)}};
  for(let i=0;i<7;i++){const z=.5-i*.19,w=1.02-Math.abs(i-2)*.07;m.cx(0,.42,z,w,.32,.18,c,0,null,A).cx(0,.42,z,w*.86,.36,.2,c,0,null,A);if(!lod)m.cx(0,.6,z-.095,w*.84,.03,.03,e,0,null,A)}
  for(const s of[-1,1])for(const[z,k]of[[.45,s<0?1:2],[.16,s<0?1:2],[-.14,s<0?3:4],[-.42,s<0?3:4]]){const fz=z+(z>0?.2:-.2),kz=z+(z>0?.08:-.08);seg([s*.46,.44,z],[s*.88,.74,kz],lod?3:5,.12,p,k);seg([s*.9,.73,kz],[s*1.2,.05,fz],lod?3:6,.11,p,k)}
  m.cx(0,.45,.8,.84,.32,.42,c,5,null,A).cx(0,.43,1.02,.62,.26,.16,c,5,null,A);if(!lod)m.cx(0,.62,.78,.5,.03,.3,e,5,null,A);
  for(const s of[-1,1])m.cx(s*.09,.38,1.12,.12,.12,.14,e,6,null,A);
  for(const[k,s]of[[8,-1],[9,1]]){seg([s*.42,.44,1.0],[s*.8,.53,1.28],lod?3:5,.19,c,k);seg([s*.8,.53,1.3],[s*.72,.54,1.6],lod?2:4,.19,c,k);
   m.cx(s*.72,.55,1.82,.5,.36,.56,c,k,null,A).cx(s*.72,.55,1.82,.42,.42,.5,c,k,null,A).cx(s*.88,.55,2.26,.16,.2,.5,e,k,[0,-s*.1,0],A).cx(s*.58,.55,2.22,.14,.17,.42,e,k,[0,s*.32,0],A).cx(s*.9,.55,2.5,.1,.14,.12,fe,k,null,A)}
  const T=[[0,.54,-.86,.3],[0,.8,-1.12,.28],[0,1.15,-1.27,.27],[0,1.52,-1.21,.25],[0,1.84,-1.0,.24],[0,2.02,-.7,.23]];T.forEach(([x,y,z,w],i)=>{m.cx(x,y,z,w,w*.95,w*1.15,i%2?e:c,7,null,A);const n=T[i+1];if(n)m.cx(x,(y+n[1])/2,(z+n[2])/2,w*.86,w*.86,w*.95,c,7,null,A)});m.cx(0,.46,-.72,.36,.3,.3,c,7,null,A);
  m.cx(0,1.99,-.42,.27,.25,.3,U?c:B?'#efe9dc':'#6a3f1c',7,null,A).cx(0,1.83,-.24,.08,.24,.08,fe,7,[.75,0,0],A);
  if(!lod)m.olhos(.15,.7,.86,.11,c);else for(const s of[-1,1])m.cx(s*.15,.7,.95,.16,.16,.04,'#ffffff',5,null,0).cx(s*.15,.7,.975,.08,.09,.03,'#15121c',5,null,0);
  m.alt=2.15;m.passo=14;m.esp=3.6;return m.fim()},

 // SURICATO (29/12, estudo: SANBI; Museu da Austrália Ocidental; Universidade de Cambridge): 1) EM PÉ nas patas de trás, de sentinela;
 // 2) anéis pretos em volta dos olhos; 3) orelhinhas pequenas e escuras, rente à cabeça; 4) rabo fino com ponta escura, apoiado no chão;
 // 5) corpo esguio cor de areia, focinho fino com nariz preto, listras escuras nas costas e as patinhas da frente penduradas no peito
 suricato(o={},lod){const m=new Malha(),c=o.cor||'#d2b07c',e=o.cor2||'#9c7a50',b=o.barriga||'#eedcb4',K='#2b201a';
  m.pivo(1,-.2,.3,.05).pivo(2,.2,.3,.05).pivo(5,0,1.6,.06).pivo(6,0,1.7,.42).pivo(7,0,.32,-.26).pivo(8,-.25,1.38,.15).pivo(9,.25,1.38,.15).pivo(10,0,2.12,.08);
  for(const[k,s]of[[1,-1],[2,1]]){m.cx(s*.2,.06,.16,.2,.12,.42,e,k);if(!lod)for(const d of[-.06,.06])m.cx(s*.2+d,.05,.39,.04,.06,.07,K,k,null,0)}
  for(const s of[-1,1])m.cx(s*.21,.32,-.02,.3,.46,.5,c);
  for(const[y,w,d]of[[.42,.64,.56],[.64,.6,.52],[.86,.55,.48],[1.08,.49,.43],[1.29,.42,.38],[1.47,.35,.32]]){m.cx(0,y,0,w,.24,d,c).cx(0,y,0,w*.8,.24,d*1.1,c).cx(0,y,d*.5+.02,w*.68,.24,.05,b);if(!lod&&y<1.2)m.cx(0,y+.04,-d*.55,w*.72,.07,.04,e)}
  for(const[k,s]of[[8,-1],[9,1]]){m.cx(s*.26,1.22,.22,.12,.3,.13,c,k,[-.45,0,0]).cx(s*.23,1.07,.35,.11,.1,.22,c,k).cx(s*.22,.99,.46,.11,.13,.1,e,k);if(!lod)for(const d of[-.03,.03])m.cx(s*.22+d,.92,.48,.03,.06,.03,K,k,null,0)}
  m.cx(0,.26,-.42,.14,.13,.24,c,7).cx(0,.15,-.62,.12,.11,.24,c,7).cx(0,.09,-.84,.11,.1,.24,c,7).cx(0,.07,-1.04,.1,.09,.2,e,7).cx(0,.07,-1.2,.09,.09,.14,K,7);
  m.cx(0,1.6,.06,.3,.22,.28,c,5);
  m.cx(0,1.86,.08,.5,.38,.44,c,5).cx(0,1.86,.08,.42,.46,.38,c,5).cx(0,2.06,.04,.34,.06,.32,e,5);
  m.cx(0,1.77,.36,.3,.24,.2,b,5).cx(0,1.74,.5,.2,.17,.12,b,5).cx(0,1.76,.585,.11,.09,.05,K,5,null,0).cx(0,1.66,.42,.18,.06,.2,'#d6be90',6);
  for(const s of[-1,1]){m.cx(s*.13,1.9,.29,.25,.21,.05,K,5,[0,0,-s*.4]);m.cx(s*.26,1.94,.02,.08,.12,.11,K,5)}
  if(!lod)m.olhos(.13,1.9,.33,.085,c);else for(const s of[-1,1])m.cx(s*.13,1.9,.33,.1,.1,.03,'#fff',5,null,0).cx(s*.13,1.9,.35,.05,.06,.03,'#0c0b10',5,null,0);
  if(o.chapeu==='binoculo'){const G='#2f3a4a',F='#d84a3a';for(const s of[-1,1]){m.cx(s*.1,.8,.4,.14,.14,.24,G).cx(s*.1,.8,.525,.1,.1,.02,'#8fd8ff',0,null,0).cx(s*.17,1.18,.3,.03,.66,.03,F,0,[-.3,0,s*.12])}m.cx(0,.8,.38,.08,.07,.1,G).cx(0,1.53,.12,.36,.04,.06,F)}
  m.alt=2.12;m.passo=11;m.esp=1.6;return m.fim()},

 // HIPOPÓTAMO (30/12, estudo: San Diego Zoo; National Geographic): 1) corpo de barril enorme, "o mamífero terrestre mais redondo";
 // 2) pernas curtas e grossas; 3) focinho largo e quadrado, mais largo que a testa, com as narinas em cima; 4) olhos, orelhinhas e narinas
 // no ALTO da cabeça (para ver e respirar com o resto debaixo d'água); 5) presas grandes de baixo (até 51 cm) que aparecem quando abre a boca. Pele cinza-arroxeada com rosa.
 hipopotamo(o={},lod){const m=new Malha(),c=o.cor||'#8a7a86',e=o.cor2||'#6e5f6c',b=o.barriga||'#d9a3a3',r='#e08f8c',K='#2a1f26',W='#fbf4e4';
  m.pivo(1,-.9,.8,1.25).pivo(2,.9,.8,1.25).pivo(3,-.9,.8,-1.25).pivo(4,.9,.8,-1.25).pivo(5,0,1.95,2.0).pivo(6,0,1.6,2.75).pivo(7,0,1.8,-2.15);
  for(const[k,s,f]of[[1,-1,1],[2,1,1],[3,-1,-1],[4,1,-1]]){const x=s*.9,z=f*1.25;m.cx(x,.48,z,.78,.8,.84,c,k).cx(x,.09,z+.04,.86,.18,.92,e,k);if(!lod)for(const d of[-.26,0,.26])m.cx(x+d,.09,z+.5,.17,.14,.08,'#cbbcb0',k,null,0)}
  for(const[w,h,d]of[[2.3,1.5,3.9],[2.6,1.1,3.6],[2.0,1.85,3.5],[1.6,2.05,3.0],[2.45,1.7,3.3]])m.cx(0,1.75,0,w,h,d,c);
  m.cx(0,.86,.1,1.8,.12,2.8,b).cx(0,2.72,-.3,1.3,.12,2.4,e);
  m.cx(0,1.95,1.95,1.9,1.4,.8,c);
  // cabeça (parte 5): crânio baixo e largo, focinho em CAIXA bem mais largo, olhos/orelhas/narinas no alto
  m.cx(0,2.3,2.55,1.55,.95,1.1,c,5).cx(0,1.98,3.55,2.3,1.05,1.55,c,5).cx(0,2.5,3.6,2.05,.35,1.4,c,5);
  m.cx(0,1.47,3.55,2.2,.08,1.45,r,5);
  for(const s of[-1,1]){m.cx(s*.55,2.72,4.0,.46,.24,.42,e,5).cx(s*.55,2.85,4.08,.2,.05,.2,K,5,null,0);if(!lod)for(const z of[3.6,3.95])m.cx(s*1.16,1.9,z,.04,.34,.04,'#e9e2d8',5,null,0)}
  for(const s of[-1,1])m.cx(s*.62,2.92,2.2,.26,.26,.16,e,5).cx(s*.62,2.9,2.28,.14,.14,.04,r,5,null,0);
  // queixo (parte 6) com as presas de baixo
  m.cx(0,1.32,3.5,2.15,.46,1.55,c,6).cx(0,1.57,3.5,1.95,.06,1.4,r,6);
  for(const s of[-1,1])m.cx(s*.82,1.72,4.1,.22,.6,.22,W,6,[.12,0,0],0).cx(s*.82,2.02,4.14,.15,.18,.15,W,6,null,0).cx(s*.36,1.64,4.18,.15,.3,.15,W,6,null,0);
  if(!lod)m.olhos(.5,2.86,2.82,.18,c);else for(const s of[-1,1])m.cx(s*.5,2.86,2.98,.28,.26,.05,'#fff',5,null,0).cx(s*.5,2.85,3.02,.14,.15,.03,'#15121c',5,null,0);
  m.cx(0,1.95,-2.1,.22,.5,.28,c,7).cx(0,1.6,-2.2,.12,.4,.12,e,7).cx(0,1.36,-2.22,.22,.16,.16,K,7);
  m.alt=3.2;m.passo=6;m.esp=6.2;return m.fim()},

 // TATU-BOLA (30/12, estudo: ICMBio; Animal Diversity Web): 1) casco marrom em DOMO, com 3 cintas móveis no meio; 2) escudo duro na
 // cabeça (placa em triângulo) e focinho pontudo; 3) orelhas pequenas de pé atrás do escudo; 4) rabo curto e todo coberto de escudos;
 // 5) bicho pequeno (cerca de 30 cm e 1 a 1,8 kg), pernas curtas com garras compridas na frente. Vira bola fechando o casco inteiro (o.bola).
 tatubola(o={},lod){const m=new Malha(),c=o.cor||'#9a6a3c',e=o.cor2||'#6e4526',l=o.luz||'#c8935a',p='#e3b9a0',K='#2b1d14';
  if(o.bola){m.pivo(5,0,.5,0);const N=11;for(let i=0;i<N;i++){const y=(i+.5)/N,rr=Math.sqrt(Math.max(.01,.25-(y-.5)**2))*2,h=1/N+.006;m.cx(0,y,0,rr,h,rr*.7,c,5).cx(0,y,0,rr*.7,h,rr,i%3===1?e:c,5).cx(0,y,0,rr*.88,h,rr*.88,c,5,[0,.785])}
   for(const a of[-.32,0,.32])m.cx(0,.5,0,1.03,.06,.06,e,5,[a,0,0]).cx(0,.5,0,.06,1.03,.06,e,5,[0,0,0]);
   for(const s of[-1,1])for(let i=0;i<4;i++)for(let j=0;j<3;j++)m.cx(s*.5,.25+i*.17,-.2+j*.2,.03,.11,.13,l,5,null,0);
   m.cx(0,.28,.47,.36,.3,.1,e,5).cx(0,.72,.47,.36,.3,.1,c,5);m.alt=1;m.passo=1;m.esp=1;return m.fim()}
  m.pivo(1,-.2,.22,.3).pivo(2,.2,.22,.3).pivo(3,-.2,.22,-.3).pivo(4,.2,.22,-.3).pivo(5,0,.42,.55).pivo(6,0,.36,.85).pivo(7,0,.35,-.6).pivo(8,-.2,.22,.3).pivo(9,.2,.22,.3);
  for(const[k,s,f]of[[1,-1,1],[2,1,1],[3,-1,-1],[4,1,-1]]){const x=s*.24,z=f*.3;m.cx(x,.15,z,.16,.26,.18,p,k);if(f>0&&!lod)for(const d of[-.05,0,.05])m.cx(x+d,.03,z+.14,.04,.04,.16,'#efe6d6',k,null,0)}
  const D=[[.62,.34,.5,.5],[.36,.42,.62,.56],[.12,.44,.66,.58],[-.12,.44,.66,.58],[-.36,.42,.62,.56],[-.6,.34,.5,.52]];
  D.forEach(([z,h,w,y],i)=>{const co=i===2||i===3||i===1?e:c;m.cx(0,y,z,w*1.0,h*1.25,.25,co).cx(0,y+.06,z,w*.82,h*1.5,.24,co);if(!lod&&(i===1||i===2||i===3))m.cx(0,y+.03,z+.125,w*1.02,h*1.3,.02,l,0,null,0)});
  if(!lod)for(const s of[-1,1])for(let i=0;i<6;i++)for(const y of[.38,.56])m.cx(s*.34,y,.6-i*.24,.02,.07,.09,l,0,null,0);
  m.cx(0,.28,0,.5,.12,1.2,p);
  m.cx(0,.44,.84,.34,.3,.3,'#d9b49a',5).cx(0,.41,1.0,.24,.22,.18,'#d9b49a',5).cx(0,.37,1.13,.14,.14,.14,'#d9b49a',5).cx(0,.36,1.22,.08,.08,.06,K,5,null,0).cx(0,.31,1.04,.1,.04,.16,'#c8907a',6);
  m.cx(0,.6,.84,.36,.07,.34,e,5).cx(0,.55,1.02,.26,.06,.2,e,5).cx(0,.49,1.14,.15,.05,.12,e,5).cx(0,.6,.84,.3,.08,.28,c,5,[0,.785,0]);
  for(const s of[-1,1])m.cx(s*.13,.72,.7,.08,.18,.05,'#b98e74',5,[0,0,-s*.2]).cx(s*.13,.72,.725,.05,.11,.02,'#8f6152',5,[0,0,-s*.2],0);
  if(!lod)m.olhos(.115,.53,.96,.06,'#d9b49a');else for(const s of[-1,1])m.cx(s*.11,.52,1.02,.08,.08,.03,'#fff',5,null,0).cx(s*.11,.52,1.04,.04,.05,.02,'#15121c',5,null,0);
  m.cx(0,.36,-.92,.14,.14,.2,c,7).cx(0,.3,-1.06,.1,.1,.14,e,7);
  if(o.lenco){const L=o.lenco===1?'#d8322e':o.lenco;m.cx(0,.42,.7,.4,.12,.12,L,5).cx(0,.32,.76,.18,.14,.08,L,5,[.3,0,0]);if(!lod)for(const[x,y]of[[-.1,.44],[.08,.4]])m.cx(x,y,.77,.04,.04,.01,'#fff',5,null,0)}
  m.alt=.9;m.passo=10;m.esp=2.5;return m.fim()},

 // PANDA-VERMELHO (31/12, estudo: Zoológico Nacional Smithsonian; Smithsonian Magazine): 1) cara BRANCA com as "lágrimas" castanho-avermelhadas
 // do olho até o canto da boca; 2) orelhas grandes e pontudas, com a borda branca; 3) rabo grosso e comprido (quase o corpo) com ANÉIS ruivos e cor de palha;
 // 4) pelo ruivo por cima, BARRIGA e PATAS PRETAS; 5) cabeça grande e redonda de focinho curto, do tamanho de um gato (3,6 a 7,7 kg). Não é parente do panda-gigante.
 panda_vermelho(o={},lod){const m=new Malha(),c=o.cor||'#c4532a',e=o.cor2||'#9a3a1c',bf=o.anel||'#e9bd82',K='#231612',W='#fbf7ef',T='#8a2f16';
  m.pivo(1,-.17,.3,.28).pivo(2,.17,.3,.28).pivo(3,-.17,.3,-.28).pivo(4,.17,.3,-.28).pivo(5,0,.66,.42).pivo(6,0,.56,.78).pivo(7,0,.52,-.42).pivo(8,-.17,.3,.28).pivo(9,.17,.3,.28).pivo(10,0,.98,.56);
  for(const[k,s,f]of[[1,-1,1],[2,1,1],[3,-1,-1],[4,1,-1]]){const x=s*.17,z=f*.28;m.cx(x,.2,z,.15,.36,.17,K,k).cx(x,.04,z+.03,.17,.08,.22,K,k);if(f>0&&!lod)for(const d of[-.05,0,.05])m.cx(x+d,.02,z+.15,.035,.03,.06,'#e9e1d2',k,null,0)}
  m.cx(0,.5,0,.48,.36,.82,c).cx(0,.52,0,.4,.42,.76,c).cx(0,.33,0,.38,.08,.7,K).cx(0,.42,.36,.34,.2,.14,K);
  if(!lod)for(const s of[-1,1])m.cx(s*.245,.5,.05,.02,.2,.5,e);
  // cabeça grande e redonda
  m.cx(0,.78,.58,.52,.42,.4,c,5).cx(0,.78,.58,.44,.5,.36,c,5).cx(0,.78,.56,.58,.3,.32,c,5);
  // máscara branca: focinho curto, bochechas e as sobrancelhas
  m.cx(0,.68,.8,.26,.16,.1,W,5).cx(0,.72,.86,.16,.11,.1,W,5).cx(0,.74,.925,.08,.06,.04,K,5,null,0).cx(0,.63,.82,.12,.04,.1,'#3a2420',6);
  for(const s of[-1,1]){m.cx(s*.2,.7,.76,.16,.2,.06,W,5).cx(s*.29,.71,.71,.05,.16,.1,W,5);m.cx(s*.13,.91,.785,.12,.06,.03,W,5,[0,0,-s*.15]);
   m.cx(s*.135,.72,.79,.06,.17,.03,T,5,[0,0,s*.35])} // as "lágrimas"
  if(!lod)m.olhos(.115,.83,.79,.055,c);else for(const s of[-1,1])m.cx(s*.11,.83,.8,.08,.08,.03,'#fff',5,null,0).cx(s*.11,.83,.815,.04,.05,.02,'#15121c',5,null,0);
  // orelhas grandes e pontudas com borda branca
  for(const s of[-1,1]){m.cx(s*.2,1.04,.54,.2,.17,.07,W,5,[0,0,-s*.15]).cx(s*.21,1.15,.54,.12,.12,.07,W,5,[0,0,-s*.15]).cx(s*.2,1.03,.585,.13,.12,.02,K,5,[0,0,-s*.15],0).cx(s*.205,1.12,.585,.07,.08,.02,K,5,[0,0,-s*.15],0)}
  // rabo grosso de anéis
  for(let i=0;i<8;i++){const y=.52+Math.sin(i/7*2.2)*.22-(i>5?(i-5)*.05:0);m.cx(0,y,-.46-i*.13,.25-i*.006,.25-i*.006,.15,i===7?T:i%2?bf:c,7)}
  if(o.cachecol){const Y='#f5c83a';m.cx(0,.53,.42,.5,.12,.2,Y).cx(0,.53,.42,.4,.14,.26,Y).cx(.13,.4,.56,.1,.2,.05,Y,0,[.15,0,-.1]);if(!lod)for(const x of[-.12,.04])m.cx(x,.53,.555,.05,.13,.02,'#2f6fd6',0,null,0)}
  if(o.bambu){m.cx(0,.64,.9,.7,.05,.05,'#7fb24a',6).cx(.2,.64,.9,.05,.065,.065,'#5d8a34',6).cx(-.18,.64,.9,.05,.065,.065,'#5d8a34',6).cx(.38,.68,.9,.12,.03,.06,'#8fcf56',6,[0,0,.5])}
  m.alt=1.22;m.passo=11;m.esp=1.5;return m.fim()},

 formiga(o={},lod){const m=new Malha(),c=o.cor||'#7a2a1e',e=o.cor2||'#4c1712';
  m.pivo(5,0,.55,.45).pivo(6,0,.45,.9).pivo(11,0,.8,.8);[[1,-1,.25],[2,1,.25],[3,-1,-.25],[4,1,-.25]].forEach(([k,s,z])=>{m.pivo(k,s*.2,.5,z);m.cx(s*.42,.5,z,.5,.09,.09,e,k,[0,0,s*.35]).cx(s*.68,.28,z,.09,.6,.09,e,k)});
  m.cx(-.42,.45,0,.5,.09,.09,e,0,[0,0,-.35]).cx(.42,.45,0,.5,.09,.09,e,0,[0,0,.35]).cx(-.68,.25,0,.09,.5,.09,e).cx(.68,.25,0,.09,.5,.09,e);
  m.cx(0,.55,0,.36,.34,.5,c).cx(0,.62,-.65,.62,.55,.8,c).cx(0,.62,-.65,.64,.1,.82,e).cx(0,.62,.6,.58,.5,.5,c,5);
  for(const s of[-1,1])m.cx(s*.16,.42,.95,.1,.1,.3,e,6,[0,-s*.4]).cx(s*.16,1.05,.75,.05,.5,.05,e,5,[.4]);if(!lod)m.olhos(.2,.8,.78,.17,c);
  m.alt=1.1;m.passo=14;m.esp=1.9;return m.fim()},

 bolaneve(o={}){const m=new Malha(),c=o.cor||'#f2f8fd',d=o.cor2||'#b9d0e4';m.pivo(5,0,.5,0); // bola de diâmetro 1 que pode rolar (parte 5)
  const N=12;for(let i=0;i<N;i++){const y=(i+.5)/N,r=Math.sqrt(Math.max(.01,.25-(y-.5)**2))*2,h=1/N+.006;m.cx(0,y,0,r,h,r*.62,c,5).cx(0,y,0,r*.62,h,r,c,5).cx(0,y,0,r*.86,h,r*.86,i%4===1?d:c,5,[0,.785])}
  for(const[x,y,z]of[[.32,.72,.3],[-.34,.36,.32],[.12,.22,-.44],[-.22,.82,-.28],[.44,.4,-.1]])m.cx(x,y,z,.16,.13,.16,d,5);m.alt=1;m.passo=1;m.esp=1;return m.fim()},
 gelo(o={}){const m=new Malha(),c=o.cor||'#bfe8fb',d=o.cor2||'#e9f8ff';m.pivo(5,0,0,0); // bloco de gelo que derrete pela base (esc na parte 5)
  m.cx(0,.5,0,1,1,1,c,5,null,.78).cx(-.18,.62,.505,.16,.6,.02,d,5,null,0).cx(.22,.8,.505,.1,.3,.02,d,5,null,0).cx(.505,.55,-.1,.02,.5,.14,d,5,null,0).cx(0,1.005,0,.9,.02,.9,d,5,null,.9);m.alt=1;m.passo=1;m.esp=1;return m.fim()},
 poca(o={}){const m=new Malha();m.cx(0,.015,0,1,.03,1,o.cor||'#6ec0ea',0,null,.85).cx(.15,.035,.1,.5,.01,.3,'#bfe8fb',0,null,0);m.alt=.03;m.passo=1;m.esp=1;return m.fim()},
 bloco(o={}){const m=new Malha();m.cx(0,0,0,1,1,1,o.cor||'#8fd12f',0,null,.9);m.alt=1;m.passo=1;m.esp=1;return m.fim()},
 bomba(o={}){const m=new Malha();m.pivo(5,0,1.1,0);const L=[[.9,.22],[1.3,.32],[1.52,.42],[1.5,.42],[1.26,.36],[.86,.28],[.42,.16]];let y=0;L.forEach(([w,h],i)=>{m.cx(0,y+h/2,0,w,h,w,i%2?'#a9b04a':'#c7cc6a',5);if(i%2)m.cx(w*.28,y+h/2,w/2,.3,.24,.08,'#5f7a1e',5).cx(-w/2,y+h/2,.2,.08,.24,.34,'#5f7a1e',5);y+=h});m.cx(0,y+.18,0,.12,.4,.12,'#4a3a2a',5).cx(0,y+.44,0,.24,.2,.24,'#ff8a1e',5,null,0);m.alt=y;m.passo=1;m.esp=2;return m.fim()},
 ovo(o={}){const m=new Malha(),c=o.cor||'#efe6d2',p=o.cor2||'#6a56a8';m.pivo(5,0,0,0).pivo(10,0,.95,0);const L=[[.62,.18],[.86,.24],[.98,.3],[.94,.3],[.78,.26],[.52,.2],[.26,.12]];let y=0;L.forEach(([w,h],i)=>{m.cx(0,y+h/2,0,w,h,w,c,i>3?10:5);if(i%2)m.cx(w*.3,y+h/2,w/2,.2,.16,.06,p,i>3?10:5).cx(-w/2,y+h/2,.1,.06,.16,.22,p,i>3?10:5);y+=h});m.alt=1.6;m.passo=1;m.esp=1;return m.fim()}
};
// Fichas prontas: use estes nomes no roteiro (inimigo.bicho, heroi.bicho). "o" pode ser trocado em inimigo.visual / heroi.visual.
const ELENCO={
 trex:['trex',{}],raptor:['trex',{cor:'#3f8f5b',cor2:'#e9d24a'}],
 galinha:['ave',{}],pato:['pato',{}],pinguim:['pinguim',{africano:0,bico:'#f0912c'}],corvo:['ave',{cor:'#25232f',cor2:'#3a3648',crista:'#25232f',pe:'#444'}],
 leao:['quadrupede',{esp:'leao',cor:'#d9a45a',cor2:'#c48f48',barriga:'#ecd2a0',foc:'#f0d9ad',larg:1.05,comp:2.4,corpo:1.0,cab:1.05,pescoco:.3}],panda_vermelho:['panda_vermelho',{}],panda_vermelho_heroi:['panda_vermelho',{cachecol:1,bambu:1}],tigre:['quadrupede',{esp:'tigre',cor:'#f5861a',cor2:'#d96a12',barriga:'#f7f2e8',foc:'#f7f2e8',larg:1.12,comp:2.8,perna:.92,corpo:1.0,cab:1.12,pescoco:.18,pata:.38}],onca:['quadrupede',{esp:'onca',cor:'#dd9a3a',cor2:'#c98a34',barriga:'#f4ead6',foc:'#f4ead6',larg:1.2,comp:2.2,perna:.85,corpo:1.0,cab:1.08,pescoco:.2,pata:.36}],urso:['quadrupede',{esp:'urso',cor:'#7a4a2b',cor2:'#4a2c1a',patac:'#5f3820',foc:'#c79a6b',larg:1.55,comp:2.5,corpo:1.35,cab:1.2,perna:.85,pata:.5,pescoco:.1}],lobo:['quadrupede',{esp:'lobo',cor:'#8a8478',cor2:'#4b4844',barriga:'#d9d2c2',foc:'#efeade',patac:'#c9a672',larg:.78,comp:2.1,corpo:.85,perna:1.15,cab:.95,pata:.24,pescoco:.35}],
 elefante:['quadrupede',{esp:'elefante',cor:'#8d8780',cor2:'#77716b',larg:2.4,comp:3.6,perna:1.6,corpo:2.2,cab:1.8,olho:.12,pata:.78}],touro:['quadrupede',{esp:'touro',cor:'#2c2528',cor2:'#161114',foc:'#3a3135',larg:1.45,comp:2.8,corpo:1.45,cab:1.1,perna:.95,pata:.36,pescoco:.0,palp:'#1b1518'}],bode:['quadrupede',{esp:'bode',cor:'#b5673a',cor2:'#2a2320',patac:'#f0e8da',foc:'#f4ede0',barriga:'#f4ede0',larg:.85,comp:1.8,cab:.9,pata:.2,pescoco:.5,barba:'#efe6d6'}],bode_cachecol:['quadrupede',{esp:'bode',cor:'#e6dccb',cor2:'#4a4038',foc:'#f7f1e6',larg:.85,comp:1.8,cab:.9,pata:.2,pescoco:.5,barba:'#cfc3ae',cachecol:['#2f9a52','#f5c83a']}],preguica:['preguica',{}],preguica_oculos:['preguica',{oculos:'#ff5fa2'}],megaterio:['preguica',{gigante:1,cor:'#80654a',cor2:'#573f2b',rosto:'#d3b98f',mascara:'#3a281c',musgo:'#6f7a44'}],
 formiga:['formiga',{}],escorpiao:['escorpiao',{}],escorpiao_uv:['escorpiao',{uv:1}],escorpiao_bebe:['escorpiao',{bebe:1}],suricato:['suricato',{}],suricato_binoculo:['suricato',{chapeu:'binoculo'}],ovo:['ovo',{}],hipopotamo:['hipopotamo',{}],tatubola:['tatubola',{}],tatubola_lenco:['tatubola',{lenco:1}],tatubola_rolado:['tatubola',{bola:1}],bolaneve:['bolaneve',{}],bloco:['bloco',{}],gelo:['gelo',{}],poca:['poca',{}],pinguim_africano:['pinguim',{chapeu:'boia'}],bomba:['bomba',{}],ovopodre:['ovo',{cor:'#c2c65e',cor2:'#6d8a22'}]
};
const _mc={};
// nível: 0 = completo · 1 = simples (longe) · 2 = miniatura (muito longe) · 'multidao' = completo com olhos leves
const MINI={
 trex:(m,o)=>{const c=o.cor||'#6a56a8',e=o.cor2||'#ff9a3d';m.cx(0,3.5,-.4,1.9,1.9,4.4,c).cx(0,4.52,-.4,1.95,.16,3.6,e).cx(0,5.3,2.7,1.6,1.7,2.8,c).cx(0,4.95,3.3,1.66,.22,1.8,'#fffdf2',0,null,0).cx(-.9,1.4,-.2,.8,2.8,1.1,'#463878').cx(.9,1.4,-.2,.8,2.8,1.1,'#463878').cx(0,3.7,-3.8,.9,.9,2.4,c)},
 ave:(m,o)=>{const c=o.cor||'#f6f1e6';m.cx(0,.75,0,.9,.9,1.1,c).cx(0,1.4,.42,.55,.9,.5,c).cx(0,1.42,.8,.26,.2,.3,'#ffb02e').cx(0,1.95,.4,.14,.25,.4,o.crista||'#e23b3b').cx(0,.2,0,.5,.4,.12,'#f0912c')},
 // 26/12 (Vitor: "não mostre só uma mancha amarela feia"): de longe TODO bicho continua com cara, olhos, patas e juba/orelhas
 quadrupede:(m,o)=>{const E=o.esp||'',c=o.cor||'#c98a3c',e=o.cor2||'#8a5522',l=o.larg||1.1,cp=o.comp||2.2,ap=o.perna||1,ac=o.corpo||1.05,h=o.cab||1,hy=ap+ac*.75+(o.pescoco??.25),hz=cp/2+.2,F=hz+.1+.425*h,pl=o.pata||l*.3;
  m.cx(0,ap+ac/2,0,l,ac,cp,c);for(const x of[-1,1])for(const z of[-1,1])m.cx(x*(l*.5-pl*.5),ap/2,z*cp*.36,pl*1.15,ap,pl*1.3,c);
  if(E==='leao'){const j=o.juba||'#5a3319',k=o.juba2||'#c07a2c';m.cx(0,hy-.03*h,hz-.12,1.86*h,1.5*h,.62*h,j).cx(0,hy+.72*h,hz-.12,1.15*h,.42*h,.62*h,j).cx(0,hy-.72*h,hz-.14,1.1*h,.6*h,.6*h,j).cx(0,hy-.35*h,hz-.45,1.2*h,1.5*h,.55*h,j).cx(0,hy+.05*h,hz+.06,1.34*h,1.2*h,.6*h,k);for(const s of[-1,1])m.cx(s*.55*h,hy+.66*h,hz+.16,.26*h,.24*h,.16*h,c);m.cx(0,ap+ac*.3,-cp/2-.25,.12,ac*.8,.12,c).cx(0,ap-.12,-cp/2-.25,.26,.36,.24,'#3a2115')}
  else for(const s of[-1,1])m.cx(s*.4*h,hy+.56*h,hz,.28*h,.3*h,.16*h,e);
  m.cx(0,hy+.05,hz+.1,.92*h,.86*h,.85*h,c).cx(0,hy-.16*h,F+.17*h,.56*h,.36*h,.36*h,o.foc||o.barriga||e).cx(0,hy-.02*h,F+.36*h,.26*h,.17*h,.1,'#2a1a1c',0,null,0);
  for(const s of[-1,1])m.cx(s*.24*h,hy+.27*h,F+.12*h,.27*h,.23*h,.05,'#ffffff',0,null,0).cx(s*.24*h,hy+.26*h,F+.12*h+.035,.14*h,.15*h,.03,'#15121c',0,null,0)},
 formiga:(m,o)=>{const c=o.cor||'#7a2a1e';m.cx(0,.55,0,.4,.34,.6,c).cx(0,.62,-.65,.62,.55,.8,c).cx(0,.62,.6,.58,.5,.5,c).cx(0,.3,0,1.3,.1,.6,'#4c1712')}};
function malha(nome,extra={},lod=0){const k=nome+JSON.stringify(extra)+lod;if(!_mc[k]){const[f,o]=ELENCO[nome]||(()=>{throw'bicho desconhecido: '+nome})(),x={...o,...extra};
 if(lod===2&&MINI[f]){const m=new Malha();MINI[f](m,x);_mc[k]=m.fim()}
 else{Malha.prototype.Nesf=lod==='multidao'?9:16;_mc[k]=BICHOS[f](x,lod===1||lod===true||lod===2);Malha.prototype.Nesf=16}}return _mc[k]}
