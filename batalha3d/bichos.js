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

 quadrupede(o={},lod){ // leão, urso, lobo, elefante, touro... muda por parâmetros
  const m=new Malha(),c=o.cor||'#c98a3c',e=o.cor2||'#8a5522',b=o.barriga||c,l=o.larg||1.1,cp=o.comp||2.2,ap=o.perna||1,ac=o.corpo||1.05,hc=o.cab||1,hy=ap+ac*.75+(o.pescoco||.25),hz=cp/2+.2;
  [[1,-1,1],[2,1,1],[3,-1,-1],[4,1,-1]].forEach(([k,s,f])=>{m.pivo(k,s*l*.32,ap+.1,f*cp*.36);m.cx(s*l*.32,ap/2+.08,f*cp*.36,l*.32,ap+.16,l*.36,c,k).cx(s*l*.32,.1,f*cp*.36+.08,l*.36,.2,l*.44,e,k)});
  m.pivo(5,0,hy-.2,hz-.2).pivo(6,0,hy-.18*hc,hz+.3*hc).pivo(7,0,ap+ac*.8,-cp/2).pivo(10,0,hy+hc*.5,hz+.2).pivo(11,0,hy+.3*hc,hz+.3*hc);
  m.cx(0,ap+ac/2,0,l,ac,cp,c).cx(0,ap+.08,0,l*.9,.2,cp*.9,b);
  m.cx(0,hy+.05,hz+.1,.95*hc,.9*hc,.85*hc,c,5);
  if(o.juba)m.cx(0,hy,hz-.12,1.5*hc,1.45*hc,.6*hc,o.juba,5).cx(0,hy-.1,hz-.35,1.3*hc,1.4*hc,.4*hc,o.juba,5);
  if(o.tromba){for(let i=0;i<5;i++)m.cx(0,hy-.15-i*.36*hc,hz+.62*hc+Math.sin(i*.5)*.12,(.38-i*.035)*hc,.4*hc,(.36-i*.03)*hc,c,6);for(const s of[-1,1])m.cx(s*.72*hc,hy+.05,hz-.05,.75*hc,1*hc,.12,e,5,[0,-s*.35]).cx(s*.34*hc,hy-.42*hc,hz+.75*hc,.13,.14,.65*hc,'#fff6e0',5,[-.35],0)}
  else{const f=(o.focinho||.5)*hc;m.cx(0,hy-.1*hc,hz+.5*hc+f/2,.55*hc,.38*hc,f,o.foc||b,5).cx(0,hy+.06*hc,hz+.5*hc+f,.24*hc,.16*hc,.1,'#1d161c',5,null,0).cx(0,hy-.36*hc,hz+.45*hc+f/2,.48*hc,.16*hc,f*.95,e,6);if(!lod)for(const s of[-1,1])m.cx(s*.18*hc,hy-.31*hc,hz+.45*hc+f*.9,.08,.2*hc,.08,'#fffdf2',5,null,0);
   for(const s of[-1,1])m.cx(s*.34*hc,hy+.58*hc,hz,.26*hc,(o.orelha||.28)*hc,.14*hc,o.juba||e,5)}
  if(o.chifre)for(const s of[-1,1])m.cx(s*.62*hc,hy+.45*hc,hz+.1,.5*hc,.16*hc,.16*hc,'#f4ecd8',5,[0,0,s*.3],0).cx(s*.84*hc,hy+.68*hc,hz+.1,.14*hc,.38*hc,.14*hc,'#f4ecd8',5,null,0);
  m.cx(0,ap+ac*.7,-cp/2-.28,.16,.16,.7,c,7,[.5]).cx(0,ap+ac*.45,-cp/2-.62,.26,.26,.3,o.juba||e,7);
  if(o.chapeu==='panela')m.cx(0,hy+.72*hc,hz+.1,.9*hc,.4*hc,.85*hc,'#8d97a8',10).cx(.8*hc,hy+.68*hc,hz+.1,.7*hc,.12,.16,'#3a3f4c',10);
  if(o.capa){const r=o.capa===1||o.capa===true?'#d81f2b':o.capa;m.cx(0,ap+ac+.05,-cp*.06,l*1.08,.08,cp*.8,r);for(const s of[-1,1])m.cx(s*(l*.54+.04),ap+ac*.55,-cp*.06,.07,ac*.95,cp*.8,r);m.cx(0,hy-.45*hc,hz-.3,1.0*hc,.18*hc,.2,'#f5c83a')} // capa vermelha no lombo (o touro desertor)
  if(o.barba)m.cx(0,hy-.62*hc,hz+.62*hc,.2*hc,.42*hc,.18*hc,o.barba,5).cx(0,hy-.86*hc,hz+.64*hc,.12*hc,.2*hc,.12*hc,o.barba,5);
  if(o.cachecol){const[c1,c2]=o.cachecol;for(let i=0;i<4;i++)m.cx(0,hy-.5*hc+i*.001,hz-.36+i*.13,1.02*hc,.34*hc,.14,i%2?c2:c1);m.cx(.4*hc,hy-.95*hc,hz-.05,.2,.6*hc,.12,c1,0,[0,0,.15]).cx(.42*hc,hy-1.28*hc,hz-.05,.22,.16,.13,c2,0,[0,0,.15])}
  if(o.oculos){const co=o.oculos;m.cx(0,hy+.36*hc,hz+.1,1.0*hc,.12*hc,.9*hc,co,5);for(const s of[-1,1]){const x=s*.27*hc,y=hy+.36*hc,z=hz+.46*hc,r=(o.olho||.25)*hc*.72;m.cx(x,y+r,z,r*2.2,.07*hc,.08,co,5).cx(x,y-r,z,r*2.2,.07*hc,.08,co,5).cx(x-r,y,z,.07*hc,r*2,.08,co,5).cx(x+r,y,z,.07*hc,r*2,.08,co,5)}}
  if(!lod)m.olhos(.27*hc,hy+.36*hc,hz+.42*hc,(o.olho||.25)*hc,c);else m.cx(-.26*hc,hy+.3*hc,hz+.52*hc,.26*hc,.26*hc,.1,'#ffffff',5,null,0).cx(.26*hc,hy+.3*hc,hz+.52*hc,.26*hc,.26*hc,.1,'#ffffff',5,null,0).cx(-.26*hc,hy+.28*hc,hz+.575*hc,.12*hc,.14*hc,.04,'#15121c',5,null,0).cx(.26*hc,hy+.28*hc,hz+.575*hc,.12*hc,.14*hc,.04,'#15121c',5,null,0); // pupila no olho de longe (26/12)
  m.alt=hy+.9*hc;m.passo=9;m.esp=cp*1.6;return m.fim()},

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
 galinha:['ave',{}],pato:['ave',{cor:'#f5cf3a',cor2:'#e0b020',crista:'#f5cf3a'}],pinguim:['ave',{cor:'#2b3242',cor2:'#f3f3f0',crista:'#2b3242'}],corvo:['ave',{cor:'#25232f',cor2:'#3a3648',crista:'#25232f',pe:'#444'}],
 leao:['quadrupede',{juba:'#7a3f16'}],urso:['quadrupede',{cor:'#6b4630',cor2:'#4a2f20',larg:1.5,corpo:1.4,cab:1.2,olho:.2}],lobo:['quadrupede',{cor:'#7d8796',cor2:'#4a5160',barriga:'#d9dee6',focinho:.7,orelha:.4,larg:.85}],
 elefante:['quadrupede',{cor:'#8f97a6',cor2:'#767e8e',larg:2.4,comp:3.6,perna:1.6,corpo:2.2,cab:1.8,tromba:1,olho:.18}],touro:['quadrupede',{cor:'#3b2a28',cor2:'#221615',chifre:1,larg:1.4,corpo:1.35,foc:'#b58a78'}],bode:['quadrupede',{cor:'#ece7dc',cor2:'#8c7d6a',chifre:1,larg:.8,comp:1.7,cab:.85}],bode_cachecol:['quadrupede',{cor:'#e6dccb',cor2:'#7d6c58',chifre:1,larg:.8,comp:1.7,cab:.85,barba:'#cfc3ae',cachecol:['#2f9a52','#f5c83a']}],preguica:['preguica',{}],preguica_oculos:['preguica',{oculos:'#ff5fa2'}],megaterio:['preguica',{gigante:1,cor:'#80654a',cor2:'#573f2b',rosto:'#d3b98f',mascara:'#3a281c',musgo:'#6f7a44'}],
 formiga:['formiga',{}],ovo:['ovo',{}],bolaneve:['bolaneve',{}],bloco:['bloco',{}],gelo:['gelo',{}],poca:['poca',{}],pinguim_africano:['ave',{cor:'#262a36',cor2:'#f5f4ef',crista:'#262a36',bico:'#2c2c34',pe:'#3a3438',mancha:'#ff8fa8',chapeu:'boia'}],bomba:['bomba',{}],ovopodre:['ovo',{cor:'#c2c65e',cor2:'#6d8a22'}]
};
const _mc={};
// nível: 0 = completo · 1 = simples (longe) · 2 = miniatura (muito longe) · 'multidao' = completo com olhos leves
const MINI={
 trex:(m,o)=>{const c=o.cor||'#6a56a8',e=o.cor2||'#ff9a3d';m.cx(0,3.5,-.4,1.9,1.9,4.4,c).cx(0,4.52,-.4,1.95,.16,3.6,e).cx(0,5.3,2.7,1.6,1.7,2.8,c).cx(0,4.95,3.3,1.66,.22,1.8,'#fffdf2',0,null,0).cx(-.9,1.4,-.2,.8,2.8,1.1,'#463878').cx(.9,1.4,-.2,.8,2.8,1.1,'#463878').cx(0,3.7,-3.8,.9,.9,2.4,c)},
 ave:(m,o)=>{const c=o.cor||'#f6f1e6';m.cx(0,.75,0,.9,.9,1.1,c).cx(0,1.4,.42,.55,.9,.5,c).cx(0,1.42,.8,.26,.2,.3,'#ffb02e').cx(0,1.95,.4,.14,.25,.4,o.crista||'#e23b3b').cx(0,.2,0,.5,.4,.12,'#f0912c')},
 quadrupede:(m,o)=>{const c=o.cor||'#c98a3c',l=o.larg||1.1,cp=o.comp||2.2,ap=o.perna||1,ac=o.corpo||1.05,h=o.cab||1,hy=ap+ac*.75+.25,hz=cp/2+.2;m.cx(0,ap+ac/2,0,l,ac,cp,c).cx(0,ap/2,cp*.36,l*.9,ap,l*.34,c).cx(0,ap/2,-cp*.36,l*.9,ap,l*.34,c).cx(0,hy,hz+.15,h,h,h*1.2,c);if(o.juba)m.cx(0,hy,hz-.15,1.5*h,1.45*h,.6*h,o.juba)},
 formiga:(m,o)=>{const c=o.cor||'#7a2a1e';m.cx(0,.55,0,.4,.34,.6,c).cx(0,.62,-.65,.62,.55,.8,c).cx(0,.62,.6,.58,.5,.5,c).cx(0,.3,0,1.3,.1,.6,'#4c1712')}};
function malha(nome,extra={},lod=0){const k=nome+JSON.stringify(extra)+lod;if(!_mc[k]){const[f,o]=ELENCO[nome]||(()=>{throw'bicho desconhecido: '+nome})(),x={...o,...extra};
 if(lod===2&&MINI[f]){const m=new Malha();MINI[f](m,x);_mc[k]=m.fim()}
 else{Malha.prototype.Nesf=lod==='multidao'?9:16;_mc[k]=BICHOS[f](x,lod===1||lod===true||lod===2);Malha.prototype.Nesf=16}}return _mc[k]}
