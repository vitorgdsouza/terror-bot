// Elenco 3D nosso. Tudo olha para +z, pisa em y=0.
// EXPLORADORA OFICIAL (claude/biblioteca-visual-esfr.md, aprovada pelo Vitor em 27/12): capacete laranja com farol, trança no ombro esquerdo da tela,
// macacão verde-azulado, mochila, luvas e botas roxas. Olho, sobrancelha e boca são peças separadas; expressão nova = combinação das três.
const PAL={pele:'#dda077',pele2:'#c98a63',mac:'#1fa39b',mac2:'#137a75',cab:'#3b2238',cap:'#ef6a48',farol:'#fff3b8',moch:'#e9a13b',det:'#f6c64a',cinto:'#3a2a44',luva:'#f3e7d6',bota:'#5b3f78',refl:'#e8f1ee'};
const CASCO=torno([[0,.40],[.10,.395],[.20,.36],[.30,.28],[.37,.16],[.395,.05],[.40,0]],44),ABA=torno([[.38,.035],[.47,.02],[.545,-.012],[.56,-.035],[.545,-.05],[.47,-.025],[.36,-.01]],44);
const EXPR={neutro:['oval','calma','linha'],feliz:['oval','alta','riso'],bravo:['corte','brava','dentes'],assustado:['aberto','alta','oh'],triste:['oval','triste','caida'],desconfiado:['meio','torta','torta'],esforco:['fechado','brava','dentes']};
const _DE={susto:'assustado',grita:'feliz'};
const OLHO={oval(s,h,ox,oy){esf(s*.145,.02,.335,.052,.075*h,.03,'#1b1216',{br:.25});if(h>.5){esf(s*.145-.017,.05,.363,.018,.021,.01,'#ffffff',{mat:5});esf(s*.145+.018,-.005,.363,.009,.01,.008,'#ffffff',{mat:5})}},corte(s,h){OLHO.oval(s,h*.82);esf(s*.15,.085,.345,.075,.035,.035,PAL.pele,{r:RZ(s*.35)})},
 aberto(s,h,ox,oy){esf(s*.145,.03,.328,.092,.112*h,.04,'#fffdf6',{br:.2});esf(s*.143+ox*.022,.03+oy*.025,.365,.036,.044*h,.018,'#1b1216');if(h>.5)esf(s*.143+ox*.022-.012,.048+oy*.025,.382,.012,.013,.007,'#ffffff',{mat:5})},meio(s,h,ox){OLHO.aberto(s,h*.8,ox||.9,0);esf(s*.145,.095,.338,.105,.05,.05,PAL.pele)},fechado(s){cobra(bez([s*.145-.06,.01,.345],[s*.145-.02,.035,.36],[s*.145+.02,.035,.36],[s*.145+.06,.01,.345],4),.011,'#1b1216')}};
const SOBR={calma:[.155,.155],alta:[.185,.175],brava:[.105,.165],triste:[.185,.13],torta:[.12,.15]};
const BOCA={linha(){cobra(bez([-.045,-.165,.345],[-.015,-.175,.355],[.015,-.175,.355],[.045,-.165,.345],4),.010,'#4a1c1a')},riso(a){esf(0,-.17-.02*a,.315,.115,.045+.05*a,.05,'#7a2226');cobra(bez([-.10,-.142,.335],[-.04,-.15,.362],[.04,-.15,.362],[.10,-.142,.335],5),.017,'#fffdf6',{id:'dente'});esf(0,-.205-.05*a,.335,.06,.022+.018*a,.03,'#e87a78')},dentes(a){bx(0,-.175,.335,.15,.075+.03*a,.05,'#4a1c1a',{q:.03});bx(0,-.175,.348,.13,.055+.03*a,.04,'#fffdf6',{q:.02,id:'dente'});bx(0,-.175,.37,.13,.006,.006,'#a89a8c',{q:.001})},
 oh(a){esf(0,-.185,.32,.05+.025*a,.06+.045*a,.05,'#7a2226');esf(0,-.215-.03*a,.342,.032,.022,.025,'#e87a78')},caida(){cobra(bez([-.07,-.20,.335],[-.03,-.155,.355],[.03,-.155,.355],[.07,-.20,.335],5),.011,'#4a1c1a')},torta(){cobra([[-.05,-.185,.342],[.055,-.155,.342]],.011,'#4a1c1a')}};
const bounceEx=d=>d==null||d<0||d>.4?1:d<.1?1-.22*(d/.1):.78+.22*salta((d-.1)/.3);
// luva: palma, três dedos e polegar. dir = para onde a mão aponta
function luva(p,dir,s){const d=norm(dir),l=norm(cruz(d,[0,0,1]));const lx=Math.hypot(...cruz(d,[0,0,1]))<.2?[1,0,0]:l;esf(...som(p,esc(d,.02)),.075,.078,.07,PAL.luva);for(let i=-1;i<=1;i++)cap(som(p,som(esc(d,.05),esc(lx,i*.045))),som(p,som(esc(d,.125-.012*Math.abs(i)),esc(lx,i*.052))),.03,.026,PAL.luva);cap(som(p,esc(lx,-s*.05)),som(p,som(esc(d,.06),esc(lx,-s*.10))),.028,.024,PAL.luva)}
// o = {me,md (mãos), pe,pd (pés), quad, tor, lado, gira, cab:[rx,ry,rz], ex, exAntes, dt (s desde a troca), boca 0..1, ox, oy, mao}
function exploradora(t,o={}){const q=o.quad??.66,c=PAL,dt=o.dt,ex=EXPR[(dt!=null&&dt<.1&&o.exAntes)||o.ex||_DE[o.olho]||o.olho||'feliz']||EXPR.feliz,b=bounceEx(dt);
 no([TR(0,q,0),RX(o.tor||0),RZ(o.lado||0),RY(o.gira||0)],()=>{
  esf(0,.02,0,.27,.20,.22,c.mac);esf(0,.30,0,.285,.34,.23,c.mac);esf(0,.48,0,.235,.16,.19,c.mac);tubo([0,.055,0],[0,.125,0],.287,.29,c.cinto);bx(0,.09,.275,.11,.09,.05,c.det,{q:.02});cap([0,.16,.236],[0,.52,.20],.010,.010,c.mac2);
  bx(0,.33,-.30,.44,.50,.26,c.moch,{q:.11});bx(0,.24,-.43,.30,.22,.09,'#d48c2c',{q:.04});for(const s of[-1,1]){cobra(bez([s*.17,.60,-.14],[s*.19,.66,.06],[s*.18,.50,.24],[s*.17,.15,.235],7),.038,c.moch);bx(s*.085,.42,.222,.075,.045,.03,c.refl,{q:.012,id:'refl'})}
  tubo([0,.55,0],[0,.72,0],.09,.09,c.pele);tubo([0,.565,0],[0,.63,0],.135,.12,c.mac2);
  no([TR(0,.98,.01),RY((o.cab||[])[1]||0),RX((o.cab||[])[0]||0),RZ((o.cab||[])[2]||0),SC(1+(1-b)*.8,b,1)],()=>{const pk=(t%2.7<.12&&ex[0]!=='aberto')?.12:1;
   esf(0,0,0,.40,.38,.36,c.pele);esf(0,.05,-.075,.42,.37,.35,c.cab);for(const s of[-1,1])esf(s*.385,-.03,.02,.06,.085,.05,c.pele);
   const bal=Math.sin(t*6)*.05;cobra(bez([-.34,.02,.02],[-.46,-.12,.10],[-.42,-.40,.20],[-.36,-.78,.17+bal],9),k=>.092-.028*k+.016*Math.sin(k*26),c.cab);esf(-.36,-.80,.17+bal,.052,.03,.052,c.det);esf(-.355,-.88,.17+bal*1.2,.05,.065,.045,c.cab);
   for(const s of[-1,1]){OLHO[ex[0]](s,pk,o.ox||0,o.oy||0);const[a,d]=SOBR[ex[1]],v=ex[1]==='torta'&&s>0?.06:0;cap([s*.075,a+v,.352],[s*.215,d+v,.31],.017,.012,c.cab);for(const[x,y]of[[.20,-.075],[.245,-.055],[.225,-.105]])esf(s*x,y,.30-(x-.2)*.5,.012,.011,.01,'#c0583e')}
   esf(0,-.055,.365,.035,.03,.035,c.pele2);BOCA[ex[2]](o.boca??.4);
   no([TR(0,.205+(o.pulaChapeu||0),-.02),RX(-.09)],()=>{put(CASCO,SC(1.03,.93,1.0),c.cap,{br:.35,semSombra:1});put(ABA,SC(.92,1.1,.98),c.cap,{br:.25,semSombra:1});bx(0,.30,-.02,.13,.20,.62,'#e25c3b',{q:.06,br:.3});put(G.cil,mul(TR(0,.165,.335),mul(RX(Math.PI/2),SC(.125,.11,.125))),c.cinto,{},1,[1,0,1,0]);esf(0,.165,.445,.098,.098,.035,c.farol,{mat:5})})});
  for(const[s,al]of[[-1,o.me||[-.42,-.02,.12]],[1,o.md||[.42,-.02,.12]]]){const a=[s*.245,.47,0],j=junta(a,al,.30,.30,[s*.8,-.5,-.45]),d=sub(j.b,j.m);cap(a,j.m,.105,.088,c.mac);cap(j.m,mixv(j.m,j.b,.60),.088,.082,c.mac);tubo(mixv(j.m,j.b,.56),mixv(j.m,j.b,.80),.094,.098,c.det);luva(j.b,d,s);if(s>0&&o.mao)no([TR(...j.b)],o.mao)}});
 for(const[s,al]of[[-1,o.pe||[-.15,.08,0]],[1,o.pd||[.15,.08,0]]]){const a=[s*.13,q-.03,0],j=junta(a,al,.30,.30,[0,.2,1]);cap(a,j.m,.13,.108,c.mac);cap(j.m,mixv(j.m,j.b,.5),.108,.104,c.mac);tubo(mixv(j.m,j.b,.40),mixv(j.m,j.b,.62),.118,.122,c.det);tubo(som(j.b,[0,-.02,0]),mixv(j.m,j.b,.58),.118,.115,c.bota,{br:.3});esf(j.b[0],j.b[1]-.015,j.b[2]+.075,.115,.085,.18,c.bota,{br:.35})}}
// passo de corrida: devolve pés para o ciclo f
const corre=(f,p=.42,h=.26)=>{const k=a=>{const s=Math.sin(a),c=Math.cos(a);return[s*p,.08+Math.max(0,c)*h]};const a=k(f),b=k(f+Math.PI);return{pe:[-.13,a[1],a[0]],pd:[.13,b[1],b[0]],quad:.64+Math.abs(Math.sin(f))*.07}};
function casquinha(e=1,derrete=0,cs=['#ff8fb4','#fff2cf']){no([SC(e,e,e)],()=>{tubo([0,-.16,0],[0,.17,0],.02,.12,'#d9964a');tubo([0,.12,0],[0,.18,0],.13,.135,'#c27f38');const k=derrete;esf(0,.27-k*.05,0,.16+k*.05,.15-k*.05,.16+k*.05,cs[0],{br:.25});esf(.01+k*.09,.46-k*.13,0,.13+k*.02,.125-k*.04,.13,cs[1],{br:.25});if(k<.4)esf(0,.60,0,.04,.04,.04,'#d8322c',{br:.4});for(let i=0;i<5;i++)if(k>.05){const a=i*1.3+.4,l=k*(.12+.1*((i*7)%3));cap([Math.cos(a)*.15,.2,Math.sin(a)*.15],[Math.cos(a)*.15,.2-l,Math.sin(a)*.15],.03,.038,cs[i%2],{br:.25})}})}
// camela: mais alta que a pessoa, uma corcova, pálpebra de deboche
const CM={c:'#d9a25c',c2:'#b87c3c',cl:'#f0cb93',p:'#7a4a2a'};
function camela(t,o={}){const an=o.anda||0,f=(o.fase||0)+t*(o.vel||9),pu=Math.abs(Math.sin(f))*.10*an;no([TR(0,pu,0)],()=>{const c=CM;
 for(const[x,z,ph]of[[-.26,.62,0],[.26,.62,Math.PI],[-.26,-.62,Math.PI],[.26,-.62,0]]){const s=Math.sin(f+ph)*an,al=[x,.10+Math.max(0,Math.cos(f+ph))*.28*an-pu*.5,z+s*.45],a=[x,1.55,z],j=junta(a,al,.78,.78,[0,.1,z>0?.6:-.6]);cap(a,j.m,.20,.115,c.c);esf(...j.m,.13,.13,.13,c.c2);cap(j.m,j.b,.095,.085,c.c);esf(j.b[0],j.b[1]-.02,j.b[2]+.05,.15,.09,.19,c.p)}
 esf(0,1.72,0,.52,.50,1.02,c.c);esf(0,1.55,.02,.44,.40,.86,c.cl);esf(0,2.18,-.08,.34,.46,.48,c.c);esf(0,2.52,-.08,.20,.16,.26,c.c2);
 cobra(bez([0,1.85,-.95],[0,1.8,-1.25],[0,1.4,-1.2],[Math.sin(t*5)*.12,1.15,-1.15],6),.045,c.c);esf(Math.sin(t*5)*.12,1.08,-1.15,.08,.14,.08,c.c2);
 const ab=o.abaixa||0,cb=mixv([0,2.92,1.55+Math.sin(f)*.05*an],[0,.32,2.0],ab),pc=bez([0,1.75,.82],[0,mix(1.35,1.3,ab),1.45],[0,mix(1.9,1.2,ab),mix(1.65,1.9,ab)],cb,10);cobra(pc,k=>.27-.10*k,c.c);
 no([TR(...cb),RY(o.cabY||0),RX(mix(.10,.9,ab)+Math.sin(t*3)*.04)],()=>{const m=(o.mastiga||0)*Math.sin(t*12);esf(0,.04,.02,.23,.24,.28,c.c);esf(0,-.05,.34,.17,.16,.26,c.cl);esf(m*.045,-.16-Math.abs(m)*.03,.34,.13,.07,.20,c.c);for(const s of[-1,1]){esf(s*.06,.01,.585,.025,.02,.02,'#5a3018');cap([s*.2,.2,-.12],[s*.34,.33,-.16],.055,.03,c.c);esf(s*.165,.12,.17,.09,.10,.085,'#fffdf6',{br:.2});esf(s*.185,.105,.225,.05,.06,.04,'#2a1712');esf(s*.17,.165,.175,.102,.07,.098,c.c2,{r:RZ(s*.1)});for(let i=0;i<3;i++)cap([s*(.20+i*.025),.13,.24-i*.05],[s*(.25+i*.04),.17,.30-i*.05],.012,.007,'#2a1712')}
  esf(0,.28,-.04,.12,.09,.13,c.c2);if(o.laco){for(const s of[-1,1])esf(s*.12,.36,-.02,.10,.075,.05,'#e5476f');esf(0,.35,0,.045,.045,.045,'#b82c50')}
  if(o.boca)no([TR(.1,-.12,.62),RZ(-1.2)],o.boca)})})}
// PINGUIM-DE-ADÉLIA (estudo de 28/12: Australian Museum, BirdLife Australia). Os 5 traços da silhueta:
// 1) cabeça e queixo pretos, nuca em pontinha (sem crista); 2) anel BRANCO em volta do olho ("cara de quem encara");
// 3) bico curto, preto, meio coberto de pena, base vermelho-escura; 4) pés rosados; 5) costas pretas, frente branca, corpo atarracado e rabo comprido.
// ~70 cm na vida real: aqui 0,95 de altura (a exploradora tem ~2). o = {anda 0..1, fase, vel, asa 0..1, cabY, olha [x,y], pisca, bico()}
const PG={p:'#1f2230',p2:'#2c3040',b:'#f7f8fa',pe:'#f0a3a0',bico:'#1b1216',base:'#9e3a2c'};
function pinguim(t,o={}){const an=o.anda||0,f=(o.fase||0)+t*(o.vel||11),gin=Math.sin(f)*.13*an,pu=Math.abs(Math.sin(f))*.05*an,c=PG;
 for(const s of[-1,1]){const lv=Math.max(0,Math.sin(f+(s>0?0:Math.PI)))*.08*an;esf(s*.11,.03+lv,.08,.085,.035,.13,c.pe,{id:'pgpe'});for(const d of[-1,0,1])cap([s*.11+d*.035,.03+lv,.12],[s*.11+d*.055,.025+lv,.21],.02,.016,c.pe,{id:'pgpe'})}
 no([TR(0,pu,0),RZ(gin)],()=>{
  esf(0,.45,-.02,.30,.42,.27,c.p,{id:'pgp'});esf(0,.42,.05,.265,.37,.235,c.b,{id:'pgb'});cap([0,.16,-.20],[0,.06,-.40],.075,.03,c.p,{id:'pgp'});
  for(const s of[-1,1]){const a=(o.asa||0)*(.5+.5*Math.sin(t*22+s))*.9+.12;no([TR(s*.27,.62,0),RZ(s*a)],()=>{cobra(bez([0,0,0],[s*.05,-.12,.02],[s*.07,-.26,.03],[s*.05,-.40,.02],5),k=>.065-.035*k,c.p,{id:'pgp'});cobra(bez([-s*.012,-.02,.02],[s*.035,-.13,.04],[s*.055,-.26,.045],[s*.04,-.37,.035],4),k=>.03-.016*k,c.b,{id:'pgb'})})}
  no([TR(0,.90,.0),RY(o.cabY||0),RX(o.cabX||0)],()=>{esf(0,.02,.02,.185,.175,.18,c.p,{id:'pgp'});esf(0,.12,-.08,.10,.08,.10,c.p,{id:'pgp'});
   const[ox,oy]=o.olha||[0,0],pk=o.pisca||(t%3.1<.1?1:0);for(const s of[-1,1]){esf(s*.085,.05,.17,.05,.05,.035,'#ffffff',{mat:5,id:'pgo'});if(!pk)esf(s*.088+ox*.01,.05+oy*.01,.20,.024,.028,.012,'#11131a',{id:'pgi'});else cap([s*.085-.03,.05,.20],[s*.085+.03,.05,.20],.008,.008,'#11131a')}
   esf(0,-.02,.20,.028,.022,.02,c.base,{id:'pgbs'});cap([0,-.01,.20],[0,-.03,.32],.038,.014,c.bico,{id:'pgbc'});if(o.bico)no([TR(0,-.04,.33)],o.bico)})})}
