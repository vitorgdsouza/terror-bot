// PEÇAS DO FILME "RODO": cada peça é um personagem numa pose (ou num movimento curto a 12 q/s), recortado e já na luz do mundo escuro.
// ---------- roupas e caras que o filme pede
BCR.fa=()=>esf(0,-.165,.246,.062,.030,.046,'#4a141a',{id:'bcf'});
BCR.fe=()=>{esf(0,-.172,.240,.080,.060,.054,'#4a141a',{id:'bcf'});bx(0,-.134,.280,.100,.020,.02,'#fffdf6',{q:.008,id:'dn'})};
const falaMau=o=>{if(o.boca==='fa')esf(.01,-.168,.268,.058,.022,.040,'#3a1218',{id:'bcf'});if(o.boca==='fe'){esf(.01,-.176,.262,.072,.048,.046,'#3a1218',{id:'bcf'});bx(.01,-.142,.300,.090,.016,.016,'#fffdf6',{q:.006,id:'dn'})}};
const lagr=o=>{if(!o.lag)return;const k=Math.min(1,o.lag);for(const s of[-1,1]){const p=[];for(let i=0;i<=10;i++){const u=i/10*k;p.push([s*(.118+.046*u+.006*Math.sin(u*9)),-.028-.170*u,.274-.052*u*u-.010*u])}cobra(p,v=>.0085+.0075*v*v,'#a9e2f5',{mat:5,id:'lag'})}};
for(const n of['voce','voce_dia','rodo','rodo_dia','balde_dia','risco','risco_dia']){const f=PFR[n].cabelo;PFR[n]={...PFR[n],cabelo(o){f(o);lagr(o)}}}
for(const n of['rei','rei_dia','gancho','gancho_dia']){const f=PFR[n].cabeca;PFR[n]={...PFR[n],cabeca(o){f(o);falaMau(o);lagr(o)}}}
PFR.voce_l={...PFR.voce_dia,luva:'#f0383f',luva2:'#fff4df'};
PFR.rei_sc={...PFR.rei,cabeca:PFR.rei_dia.cabeca};
PFR.gancho_oc={...PFR.gancho,cabeca:PFR.gancho_dia.cabeca};
PFR.muralha_sm={...PFR.muralha,cabeca(o){_cara('#c98256')(o);if(o.boca==='fa'||o.boca==='fe')falaMau(o);else cobra(bez([-.085,-.178,.250],[-.03,-.166,.268],[.03,-.166,.268],[.085,-.178,.250],6),.014,'#3a1512',{id:'bc'})}};
PFR.teo={...PFR.balde,cabeca:null,cabelo:PFR.balde_dia.cabelo,iris:PFR.balde_dia.iris,sobr:PFR.balde_dia.sobr,sg:PFR.balde_dia.sg,queixo:PFR.balde_dia.queixo};
// vinte anos atrás
const cabJ=(bg)=>function(o){esf(0,.085,-.065,.316,.268,.274,'#1c1522',{id:'cj'});for(let i=0;i<7;i++){const a=(i-3)/3;esf(a*.215,.275-.05*a*a,.150-.07*a*a,.080,.060,.07,'#1c1522',{id:'cj'})}if(bg)for(const s of[-1,1])cap([s*.018,-.088,.292],[s*.110,-.112,.240],.028,.014,'#1c1522',{id:'big'})};
const RJ={short:1,manga:0,mol:null,mol2:null,faixa:1,tronco:null};
PFR.rodo_j={...PFR.rodo,...RJ,cab:'#1c1522',sobr:'#1c1522',cabelo:cabJ(1),roupa:'#d8d2c4',calca:'#2f4a78',cos:'#d8d2c4',tenis:'#2f4a78',sola:'#d8d2c4',luva:'#8f3a34',luva2:'#d8c49c'};
PFR.risco_j={...PFR.risco,...RJ,roupa:'#e8b52c',calca:'#3a3350',cos:'#e8b52c',tenis:'#3a3350',sola:'#e8b52c',luva:'#8f3a34',luva2:'#d8c49c'};
PFR.gancho_j={...PFR.gancho,...RJ,pele:_G1,roupa:'#6d1327',calca:'#17131f',cos:'#6d1327',tenis:'#17131f',sola:'#6d1327',luva:'#8f3a34',luva2:'#d8c49c',cabeca(o){_cabG(o,1);for(const s of[-1,1])_olhoMau(s,_G1,'#7a3a2a',o,{a:.12});falaMau(o)}};
// andaime: capacete e cinto
const capac=(cor)=>{esf(0,.150,-.03,.345,.270,.330,cor,{br:.35,id:'cpc'});tubo([0,.095,-.02],[0,.135,-.02],.365,.350,cor,{id:'cpa'});no([TR(0,.115,.29),RX(.16)],()=>esf(0,0,.05,.235,.022,.120,cor,{id:'cpv'}));cap([0,.25,.27],[0,.41,-.05],.030,.034,cor,{br:.3,id:'cpn'})};
const cinto=(g,T)=>{for(const s of[-1,1])cobra(bez([s*.19*g,T+.05,.02],[s*.20*g,T-.10,.25*g],[s*.10*g,T-.32,.25*g],[s*.17*g,.0,.20*g],9),.024,'#d8682c',{id:'cnt'});no([SC(1,1,.76)],()=>tubo([0,.01,0],[0,.06,0],.262*g,.262*g,'#d8682c',{id:'cnt'}));esf(0,T-.24,.262*g,.040,.045,.02,'#b9bdd0',{br:.6,id:'arg'})};
{const t1=PFR.voce_dia.tronco,t2=PFR.rodo.tronco;PFR.voce_c={...PFR.voce_dia,cabelo(o){for(const s of[-1,1])for(const[x,y,z,r]of[[.24,.03,-.12,.11],[.18,.02,-.20,.13]])esf(s*x,y,z,r,r,r,'#241430',{id:'cac'});cap([-.175,-.075,.232],[-.235,-.085,.180],.017,.013,'#35d3e6',{id:'tin'});capac('#e9e4d6');lagr(o)},tronco(o,g,T){abas(T,1,'#3f6fc4','#f6c667');cinto(1,T)}};
 PFR.rodo_c={...PFR.rodo,cabelo(o){esf(0,.04,-.09,.316,.17,.26,'#a9a4b5',{id:'gris'});for(const s of[-1,1])cap([s*.018,-.088,.292],[s*.125,-.118,.235],.036,.020,'#bdb8c8',{id:'big'});capac('#e8b52c');lagr(o)},tronco(o,g,T){t2(o,g,T);cinto(1.1,T)}}}
// alunos do corredor (sem nome)
PFR.al1={...PFR.balde_dia,pele:'#8a5636',pele2:'#6d4028',roupa:'#8c8fa6',mol:'#3a4258',mol2:'#2a3044',calca:'#232838',tronco:null,cabelo(){esf(0,.09,-.06,.318,.270,.280,'#17131f',{id:'a1'})}};
PFR.al2={...PFR.gongo_dia,pele:'#e0b08c',pele2:'#b98560',roupa:'#4a3f5a',mol:'#4a3f5a',manga:2,mol2:'#352c44',calca:'#1f2433',tronco:null,cabelo(){esf(0,.075,-.09,.345,.320,.290,'#4a3320',{id:'a2'});for(const s of[-1,1])cobra(bez([s*.24,.20,.0],[s*.36,.1,.02],[s*.34,-.2,.0],[s*.28,-.40,.02],8),.085,'#4a3320',{id:'a2'})}};
PFR.al3={...PFR.balde_dia,pele:'#c98a5c',roupa:'#6b2f3a',mol:'#6b2f3a',mol2:'#4a1f28',calca:'#20222e',tronco:null,g:1.0,cabelo(){esf(0,.13,-.04,.322,.250,.300,'#20222e',{id:'a3'});no([TR(0,.12,.24),RX(.1)],()=>esf(0,0,.09,.22,.026,.17,'#20222e',{id:'a3b'}))}};
// objetos novos
const rolo=()=>{cap([0,-.22,0],[0,.16,0],.020,.020,'#5a4030',{id:'rl'});cobra([[0,.16,0],[0,.24,0],[-.15,.26,0],[-.15,.33,0]],.012,'#8b8fa3',{id:'rl2'});tubo([-.16,.36,0],[.18,.36,0],.062,.062,'#f4efe2',{id:'rl3'})};
const celular=()=>{bx(0,.05,0,.15,.27,.03,'#14121c',{q:.02,id:'cel'});bx(0,.05,.017,.125,.225,.006,'#bfe8f4',{mat:5,q:.01,id:'cel2'})};
const pano=()=>{for(const[x,y]of[[0,0],[.07,.04],[-.06,.05],[.02,.09]])esf(x,y,.03,.085,.075,.035,'#c9d3d6',{id:'pn'})};
const toalhaMao=(k=0)=>{cobra(bez([0,.02,.03],[.06+.10*k,-.10,.06],[-.05+.18*k,-.28,.05],[.05+.26*k,-.52,.03],9),.075,'#f4f1e8',{id:'tm'});cobra(bez([.05,.02,.0],[.14+.10*k,-.12,.0],[.06+.18*k,-.26,.0],[.17+.26*k,-.44,.0],9),.070,'#e6e2d6',{id:'tm2'})};
const baldeObj=()=>{tubo([0,.0,0],[0,.38,0],.215,.275,'#8d97a6',{br:.5,id:'bld'});tubo([0,.36,0],[0,.395,0],.287,.290,'#5f6876',{id:'brd'})};
const luvaVelha=()=>{esf(0,0,0,.20,.25,.16,'#8f3a34',{br:.2,id:'lvv'});tubo([0,-.28,0],[0,-.13,0],.155,.140,'#d8c49c',{id:'lvv2'});esf(.175,-.02,.07,.075,.13,.08,'#8f3a34',{id:'lvp'});cap([-.08,-.03,.155],[.08,.07,.158],.016,.016,'#4a1613',{id:'rgv'});cap([-.04,.10,.150],[.05,-.06,.160],.013,.013,'#4a1613',{id:'rgv'})};
const luvaNova=()=>{esf(0,.02,0,.20,.25,.17,'#f0383f',{br:.6,id:'lvv'});tubo([0,-.28,0],[0,-.12,0],.155,.140,'#fff4df',{id:'lvv2'});esf(.175,-.0,.07,.075,.13,.08,'#f0383f',{br:.5,id:'lvp'})};
const coroaObj=()=>{cobra([...Array(25)].map((_,i)=>{const a=i/24*6.283;return[Math.cos(a)*.275,0,Math.sin(a)*.250]}),.034,'#e0a21a',{br:.6,id:'cr'});for(let i=0;i<9;i++){const a=i/9*6.283+1.57,x=Math.cos(a)*.285,z=Math.sin(a)*.260,h=i===0?.25:.15;cap([x,.01,z],[x*1.16,.01+h,z*1.16],.034,.004,'#f7bd2f',{br:.6,id:'crp'})}esf(0,.035,.262,.034,.040,.022,'#c4122c',{br:.8,id:'rubi'})};
// ---------- curvas e mistura de poses
const lp=(a,b,k)=>typeof a==='number'&&typeof b==='number'?a+(b-a)*k:Array.isArray(a)&&Array.isArray(b)?a.map((x,i)=>lp(x,b[i],k)):k<.5?a:b;
const mistura=(A,B,k)=>{const o={};for(const q of new Set([...Object.keys(A),...Object.keys(B)]))o[q]=A[q]===undefined?B[q]:B[q]===undefined?A[q]:lp(A[q],B[q],k);return o};
const sv=k=>k<=0?0:k>=1?1:k*k*(3-2*k),so=k=>k<=0?0:k>=1?1:1-Math.pow(1-k,3),si=k=>k<=0?0:k>=1?1:k*k*k;
const seq=(t,S)=>{let i=0;while(i<S.length-1&&t>=S[i+1][0])i++;if(i>=S.length-1)return S[S.length-1][1];const k=(t-S[i][0])/(S[i+1][0]-S[i][0]);return mistura(S[i][1],S[i+1][1],(S[i+1][2]||sv)(k))};
const mk=(b,...o)=>Object.assign({},b,...o);
const P=(n,o,ry=0,x=0,z=0,ex=[])=>no([TR(x,0,z),RY(ry),...ex],()=>P_R(n,o));
// ---------- câmeras
const CO=[[0,1.55,9.6],[0,1.45,0],.36],hy={voce:1.96,voce_dia:1.96,voce_c:1.96,rodo:1.98,rodo_dia:1.98,rodo_c:1.98,rodo_j:1.98,risco:1.98,risco_dia:1.98,risco_j:1.98,gongo:1.92,gongo_dia:1.92,balde:1.98,balde_dia:1.96,teo:1.98,rei:2.38,rei_sc:2.38,rei_dia:2.38,muralha:2.24,muralha_sm:2.24,muralha_dia:2.28,gancho:2.60,gancho_oc:2.60,gancho_dia:2.60,gancho_j:2.60,al1:1.96,al2:1.92,al3:1.96};
const BU=(n,d=0)=>[[0,hy[n]+.02,4.3],[0,hy[n]-.13+d,0],.42],CU=(n,d=0)=>[[0,hy[n],3.4],[0,hy[n]-.02+d,0],.27];
globalThis.PC={};
const mexe=(o,b)=>mk(o,{boca:b});
// peça que fala: 0 parado, 1 piscando, 2 boca pequena, 3 boca aberta (com a cabeça mexendo um pouco)
const fala=(id,n,pose,ry=0,cam=null,L='n',ex=[])=>{const c=pose.cab||[0,0,0];PC[id]={n:4,cam:cam||BU(n),luz:L,tipo:'fala',g:i=>P(n,mk(pose,i===1?{olho:.10}:i===2?{boca:'fa',cab:[c[0]+.03,c[1],c[2]]}:i===3?{boca:'fe',cab:[c[0]-.05,c[1]+.02,c[2]+.02]}:{}),ry,0,0,ex)}};
const para=(id,n,pose,ry=0,cam=CO,L='n',ex=[],x)=>{PC[id]={n:x?.n||2,cam,luz:L,tipo:'fala',g:i=>P(n,mk(pose,i===1?{olho:.10}:{}),ry,0,0,ex)}};
const anima=(id,N,g,cam=CO,L='n',tipo='una')=>{PC[id]={n:N,cam,luz:L,tipo,g:i=>g(tipo==='loop'?i/N:i/(N-1))}};
// ---------- guardas
const VG={quad:.92,tor:.10,gira:.10,me:[-.19,.54,.44],md:[.21,.48,.32],he:[-.8,-1,.1],hd:[.7,-1,0],pe:[-.16,.09,.30],pd:[.20,.11,-.32],cab:[.06,-.05,0],sob:'brava',boca:'serio',olho:.84,oy:.1};
const EM={quad:1.0,me:[-.44,-.02,.10],md:[.44,-.02,.10],fe:1,fd:1,cab:[0,0,0],pe:[-.18,.09,.04],pd:[.18,.09,0]};
const KG={quad:1.24,me:[-.62,.08,.30],md:[.62,.08,.30],cab:[.12,-.06,-.07],pe:[-.24,.09,.08],pd:[.26,.09,-.04]};
const MG={quad:1.12,tor:.10,me:[-.86,.06,.40],md:[.86,.06,.40],cab:[.12,.05,0],pe:[-.42,.12,.10],pd:[.42,.12,-.02]};
const GG={quad:1.38,me:[-.60,.02,.20],fe:1,md:[.16,.44,.46],hd:[1,-.6,0],fd:1,cab:[.16,-.05,.05],pe:[-.18,.09,.08],pd:[.20,.09,-.04]};
const DEIT={quad:.24,tor:-1.15,cab:[.35,.1,.2],me:[-.70,.20,-.10],md:[.72,.10,.16],pe:[-.30,.10,1.05],pd:[.34,.10,.98],je:[-.2,1,.2],jd:[.2,1,.1],sob:'triste',boca:'dentes',olho:.45};
const SENT={quad:.26,tor:.30,me:[-.30,.10,.62],md:[.30,.10,.62],he:[-1,-.3,0],hd:[1,-.3,0],fe:1,fd:1,pe:[-.18,.09,.72],pd:[.20,.09,.66],je:[-.1,1,.3],jd:[.1,1,.3]};
const NOB={quad:.56,tor:.24,me:[-.26,.06,.56],md:[.26,.06,.56],he:[-1,-.3,0],hd:[1,-.3,0],fe:1,fd:1,pe:[-.24,.09,.66],pd:[.26,.09,.60],je:[-.2,1,.6],jd:[.2,1,.6]};
const NOP={...NOB,quad:.50,tor:.26,me:[-.24,.04,.54],md:[.24,.04,.54],pe:[-.22,.09,.54],pd:[.24,.09,.46],je:[-.15,1,.35],jd:[.15,1,.35]};
const SC2=[[0,1.35,7.4],[0,.88,0],.36];
// ================= VOCÊ no ringue
para('v_deit','voce',DEIT,.95,[[.18,1.05,8.2],[.18,.55,0],.36]);
fala('v_deit_bu','voce',{...VG,me:[-.5,.1,.2],md:[.5,.1,.2],cab:[-.05,.1,.0],sob:'triste',boca:'dentes',olho:.55,oy:.7},0,CU('voce'),'n',[]);
anima('v_tenta',10,k=>P('voce',seq(k,[[0,mk(DEIT)],[.5,mk(DEIT,{quad:.30,tor:-.35,cab:[.25,.1,.1],me:[-.55,-.10,-.10],md:[.5,-.08,.2]})],[.8,mk(DEIT,{quad:.34,tor:.10,cab:[.35,.1,0],me:[-.50,.0,.1],md:[.45,.02,.35]})],[1,mk(DEIT,{quad:.28,tor:-.40,cab:[.45,.1,.1],me:[-.6,-.06,-.1],md:[.55,-.04,.2]})]]),.75),[[.35,1.0,7.4],[.35,.66,0],.36]);
fala('v_bu','voce',VG,-.15);fala('v_bu_lado','voce',mk(VG,{sob:'calma'}),.75);
fala('v_nao','voce',mk(VG,{me:[-.44,.2,.2],md:[.44,.2,.2],sob:'triste',boca:'serio',olho:.8,cab:[.05,0,0],oy:.3}),0);
anima('v_balanca',8,k=>P('voce',mk(VG,{me:[-.44,.1,.2],md:[.44,.1,.2],sob:'triste',boca:'serio',olho:.85,cab:[.0,.45*Math.sin(k*6.283),.05],oy:.4})),BU('voce'),'n','loop');
fala('v_bravo','voce',mk(VG,{boca:'dentes',olho:1,tor:.22}),-.1,BU('voce',-.03),'v');
fala('v_cu','voce',mk(VG,{olho:.95,me:[-.3,.2,.3],md:[.3,.2,.3]}),-.1,CU('voce'));
fala('v_cu_v','voce',mk(VG,{olho:1.1,boca:'dentes',me:[-.3,.2,.3],md:[.3,.2,.3]}),-.1,CU('voce'),'v');
anima('v_respira',12,k=>P('voce',mk(VG,{sob:'calma',boca:k>.45&&k<.8?'fa':'linha',olho:k<.12?.8:k<.72?.08:lp(.1,.9,(k-.72)/.2),tor:.10-.10*Math.sin(k*3.14),cab:[.06-.12*Math.sin(k*3.14),-.05,0]}),-.1),CU('voce'));
fala('v_calmo','voce',mk(VG,{sob:'calma',boca:'linha',olho:.86}),-.12);
fala('v_grita','voce',mk(VG,{me:[-.50,.10,.10],md:[.42,.42,.42],hd:[.8,-1,0],boca:'grito',olho:1,sob:'triste',tor:.14,cab:[-.10,.1,.04],lag:.5}),.35,BU('voce',-.10));
fala('v_cima','voce',mk(VG,{me:[-.44,.1,.2],md:[.44,.1,.2],sob:'alta',boca:'linha',olho:1,oy:1,cab:[-.26,.2,0]}),.25);
fala('v_abala','voce',mk(VG,{me:[-.44,.1,.1],md:[.44,.1,.1],sob:'triste',boca:'linha',olho:.9,cab:[.02,.12,0],lag:.8}),.15);
para('v_co','voce',mk(VG,{quad:.94}),.35);para('v_costas','voce',mk(VG,{quad:.95,cab:[-.08,0,0]}),2.6);
anima('v_guarda',7,k=>P('voce',mistura(mk(VG,{me:[-.46,.0,.1],md:[.46,.0,.1],quad:.98,boca:'linha'}),VG,so(k)),-.12),BU('voce',-.06));
anima('v_pe',8,k=>P('voce',mk(VG,{pe:[-.16+.10*Math.sin(k*6.283),.09+.10*Math.max(0,Math.sin(k*6.283)),.30],pd:[.20+.10*Math.sin(k*6.283),.11+.10*Math.max(0,-Math.sin(k*6.283)),-.32],quad:.92+.03*Math.cos(k*12.566)}),.55),[[.3,.45,3.6],[0,.38,0],.36],'n','loop');
anima('v_ginga',8,k=>P('voce',mk(VG,{lado:.10*Math.sin(k*6.283),quad:.92+.03*Math.cos(k*12.566),pe:[-.16,.09+.05*Math.max(0,Math.sin(k*6.283)),.30],pd:[.20,.11+.05*Math.max(0,-Math.sin(k*6.283)),-.32]}),.7),CO,'n','loop');
anima('v_vence',6,k=>P('voce',mk(EM,{fe:0,fd:0,me:[-.42,1.05+.06*Math.sin(k*6.283),.10],md:[.42,1.10-.05*Math.sin(k*6.283),.10],he:[-1,0,.2],hd:[1,0,.2],boca:'riso',sob:'alta',lag:.5,olho:.7,cab:[-.1,0,.05]}),.1),CO,'n','loop');
anima('v_levanta',12,k=>P('voce',seq(k,[[0,mk(DEIT,{quad:.30,tor:-.30,cab:[.3,0,0]})],[.35,{...DEIT,quad:.40,tor:.55,cab:[.2,0,0],me:[-.36,-.06,.40],md:[.34,.0,.44],pe:[-.18,.09,.42],pd:[.24,.12,-.42],je:[0,.2,1],jd:[0,-.2,1],boca:'dentes',sob:'brava',olho:.7}],[.7,mk(VG,{quad:.72,tor:.38,cab:[-.12,0,0],me:[-.30,.16,.40],boca:'dentes'})],[1,mk(VG,{olho:1})]]),.45),CO);
para('v_faixa','voce',mk(VG,{le:'',ld:'',fe:1,fd:1,maoD:()=>{cobra(bez([-.02,.02,.02],[-.10,.10,.06],[-.16,-.10,.06],[-.20,-.02,.02],8),.022,'#fff4df',{id:'fta'});for(const y of[-.06,-.01,.04])cap([-.07,y,.07],[.07,y-.01,.07],.020,.020,'#fff4df',{id:'fta'})},me:[-.08,.36,.44],md:[.12,.42,.42],cab:[.34,0,0],oy:-1,olho:.7}),0,[[0,1.95,3.6],[0,1.62,0],.42]);
fala('v_faixa_sobe','voce',mk(VG,{me:[-.12,.44,.44],md:[.14,.48,.40],cab:[-.02,.1,0],olho:.95}),.1);
// ================= VOCÊ no dia a dia
fala('d_bu','voce_dia',mk(EM,{sob:'calma',boca:'linha',olho:.86}),.25);
fala('d_triste','voce_dia',mk(EM,{sob:'triste',boca:'serio',olho:.75,cab:[.16,.1,0],oy:-.4}),.3);
fala('d_bravo','voce_dia',mk(EM,{sob:'brava',boca:'serio',olho:.9,cab:[-.05,.05,0]}),-.45);
fala('d_curioso','voce_dia',mk(EM,{sob:'alta',boca:'riso',olho:.95,cab:[-.05,.1,.04]}),.45,null,'q');
fala('d_porque','voce_dia',mk(EM,{sob:'triste',boca:'linha',olho:1,oy:.8,cab:[-.12,0,0]}),.45);
fala('d_cu','voce_dia',mk(EM,{sob:'triste',boca:'linha',olho:.9}),.05,CU('voce_dia'));
fala('d_cu_lag','voce_dia',mk(EM,{sob:'triste',boca:'choro',olho:.8,lag:1,oy:-.4,cab:[.10,0,0]}),.1,CU('voce_dia'));
fala('d_abala','voce_dia',mk(EM,{sob:'triste',boca:'linha',olho:.95,lag:.7}),.3);
para('d_desenha','voce_dia',mk(EM,{quad:1.0,me:[-.18,.20,.42],he:[-1,-.5,0],maoE:()=>no([RX(-.9),TR(.12,.02,.02),SC(1.5,1.5,1.5)],caderno),md:[.16,.30,.44],hd:[1,-.6,0],cab:[.40,-.05,0],oy:-1,olho:.62,sob:'calma',boca:'linha'}),.2,[[0,2.05,4.3],[0,1.72,0],.42]);
para('d_co','voce_dia',mk(EM,{sob:'triste',boca:'linha',olho:.8,cab:[.08,0,0]}),.3);
para('d_costas','voce_dia',mk(EM,{cab:[-.10,0,0]}),2.86);para('d_costas_r','voce_dia',mk(EM,{cab:[-.05,.2,0]}),-2.7);
para('d_cost_bu','voce_dia',mk(EM,{cab:[.02,0,0]}),2.75,BU('voce_dia',-.1));
anima('d_anda',8,k=>{const s=Math.sin(k*6.283),c=Math.cos(k*6.283);P('voce_dia',mk(EM,{quad:.98+.02*Math.abs(s),tor:.06,me:[-.40,.02,-.26*s],md:[.40,.02,.26*s],pe:[-.12,.09+.12*Math.max(0,c),.34*s],pd:[.12,.09+.12*Math.max(0,-c),-.34*s],sob:'triste',boca:'linha',olho:.8,cab:[.06,0,0]}),1.2)},CO,'n','loop');
para('d_sent','voce_dia',mk(SENT,{sob:'triste',boca:'linha',olho:.7,cab:[.12,0,0],oy:-.5,md:[.16,.34,.50],hd:[1,-.6,0],maoD:()=>no([RX(-.5),SC(1.1,1.1,1.1)],celular)}),.65,SC2);
fala('d_cel','voce_dia',mk(EM,{sob:'triste',boca:'linha',olho:.62,oy:-1,cab:[.28,.05,0]}),.2,BU('voce_dia',-.02),'c');
fala('d_cel_lag','voce_dia',mk(EM,{sob:'triste',boca:'choro',olho:.55,oy:-1,cab:[.24,.05,0],lag:1}),.2,CU('voce_dia',-.04),'c');
fala('d_cel_ouve','voce_dia',mk(EM,{sob:'alta',boca:'linha',olho:.95,cab:[-.08,.1,.03],oy:.4,lag:.6}),.35,BU('voce_dia',-.02),'c');
para('d_poe','voce_dia',mk(EM,{md:[.50,.44,.46],hd:[.8,-1,0],maoD:celular,cab:[.10,.2,0],sob:'triste',boca:'linha',olho:.8}),.4,[[0,1.95,5.2],[0,1.60,0],.42]);
para('d_treino','voce_dia',mk(VG,{quad:.94,fe:1,fd:1,sob:'calma',boca:'linha'}),.9,CO,'q');
anima('d_soco',8,k=>P('voce_l',mk(VG,{quad:.94,sob:'brava',boca:'serio',me:lp([-.15,.62,.44],[.02,.80,.72],Math.max(0,Math.sin(k*6.283))),md:lp([.17,.56,.32],[.02,.80,.72],Math.max(0,-Math.sin(k*6.283))),gira:.1-.3*Math.sin(k*6.283)}),1.25),CO,'q','loop');

// ================= O PAI
const PB={quad:1.0,sob:'triste',boca:'linha',olho:.78,cab:[.05,0,0]};
para('p_toalha','rodo',mk(EM,PB,{md:[.40,.20,.30],hd:[.7,-1,0],maoD:()=>toalhaMao()}),-.1);
fala('p_bu','rodo',mk(EM,PB),.2);fala('p_bu_t','rodo',mk(EM,PB,{toalha:1}),.2);
fala('p_baixo','rodo',mk(EM,PB,{olho:.45,oy:-1,cab:[.30,.1,0]}),.25);
fala('p_forte','rodo',mk(EM,PB,{toalha:1,sob:'brava',olho:.95,cab:[-.03,0,0],lag:.35}),.05,CU('rodo'));
fala('p_firme','rodo',mk(EM,PB,{sob:'brava',olho:.85,boca:'serio'}),.4);
fala('p_cu','rodo',mk(EM,PB,{olho:.85}),.1,CU('rodo'));
fala('p_chora','rodo',mk(EM,PB,{olho:.40,boca:'choro',lag:1,cab:[.22,.05,0]}),.15,CU('rodo'));
fala('p_lag','rodo',mk(EM,PB,{olho:.70,lag:.8,cab:[.04,.1,0]}),.35);
fala('p_perfil','rodo',mk(EM,PB,{olho:.7,cab:[-.05,.1,0]}),1.15);
anima('p_joga',10,k=>P('rodo',seq(k,[[0,mk(EM,PB,{md:[.40,.20,.30]})],[.4,mk(EM,PB,{md:[.50,.70,-.35],hd:[1,0,-.6],gira:-.35,tor:-.08})],[.62,mk(EM,PB,{md:[.12,.72,.68],hd:[.8,-.4,0],gira:.40,tor:.18,boca:'dentes'}),so],[1,mk(EM,PB,{md:[.10,.34,.60],hd:[.8,-.6,0],gira:.32,tor:.16})]]),.0,0,0),CO);
anima('p_ombro',9,k=>P('rodo',seq(k,[[0,mk(EM,PB,{md:[.40,.20,.36],hd:[.7,-1,0],maoD:()=>toalhaMao()})],[.55,mk(EM,PB,{md:[.10,.78,.40],hd:[.9,-.6,0],maoD:()=>toalhaMao(-.6)})],[.7,mk(EM,PB,{md:[-.18,.74,.30],hd:[.9,-.6,0],toalha:1})],[1,mk(EM,PB,{toalha:1,sob:'brava',md:[.44,.0,.12],cab:[-.04,0,0]})]]),.1),[[0,1.9,6.2],[0,1.55,0],.40]);
anima('p_limpa',8,k=>P('rodo',mk(EM,PB,{toalha:1,md:[.24+.20*Math.cos(k*6.283),.86+.14*Math.sin(k*6.283),.50],hd:[1,-.4,-.2],fd:1,maoD:pano,cab:[-.12,-.05,0]}),2.35),CO,'n','loop');
para('p_limpa_para','rodo',mk(EM,PB,{toalha:1,md:[.40,.86,.50],hd:[1,-.4,-.2],maoD:pano,cab:[.20,.25,0]}),2.35);
para('p_janela','rodo',mk(EM,PB,{toalha:1,cab:[-.10,.1,0]}),2.55);
para('p_costas','rodo',mk(EM,PB,{cab:[-.05,0,0]}),2.95);
para('p_rodo','rodo',mk(EM,PB,{tor:.16,md:[.16,.42,.40],me:[-.10,.10,.46],maoD:()=>no([TR(-.02,-.02,.06),RX(-.50),RZ(-.10)],()=>rodoObj(2.0)),cab:[.20,-.10,.04],pe:[-.16,.09,.22],pd:[.20,.09,-.24]}),.75);
para('p_sentado','rodo',mk(PB,NOP,{cab:[.10,-.3,0],depois:()=>baldeObj()}),1.05,SC2);
para('p_sent_chora','rodo',mk(PB,NOP,{tor:.42,me:[-.10,.52,.40],md:[.12,.52,.40],cab:[.40,0,0],olho:.1,lag:1,boca:'choro',depois:()=>baldeObj()}),1.05,SC2);
anima('p_manca',8,k=>{const s=Math.sin(k*6.283),c=Math.cos(k*6.283);P('rodo',mk(EM,PB,{toalha:1,quad:.98-.05*Math.max(0,-s),lado:.10*Math.max(0,-s),tor:.10,me:[-.44,.02,-.20*s],md:[.44,.02,.20*s],pe:[-.14,.09+.14*Math.max(0,c),.30*s],pd:[.14,.09+.04*Math.max(0,-c),-.20*s],sob:'brava',olho:.85}),.75)},CO,'n','loop');
anima('p_punho',6,k=>P('rodo',mk(EM,PB,{me:[-.30,.10,.52],md:[.44,-.02,.1],fe:k>.4?1:0,ab:1-k}),.25),[[-.35,1.25,2.6],[-.22,1.12,.4],.34]);
para('p_lasca','rodo',mk(EM,PB,{md:[.44,.70,.46],hd:[.8,-.8,0],cab:[-.02,.25,0],fd:1}),1.05,[[0,1.9,6.2],[0,1.55,0],.40]);
para('p_guarda','rodo',mk(VG,PB,{toalha:0,fe:1,fd:1,sob:'brava',boca:'serio',olho:.9,quad:.94}),.5);
fala('p_guarda_bu','rodo',mk(VG,PB,{fe:1,fd:1,sob:'brava',boca:'serio',olho:.95}),.1);
fala('p_mole','rodo',mk(EM,PB,{sob:'alta',boca:'linha',olho:.8,lag:.4,cab:[.04,.05,.03]}),-.35);
fala('p_sorri','rodo',mk(EM,PB,{sob:'alta',boca:'riso',olho:.6,lag:.7,cab:[-.02,.05,.03]}),-.3);
para('p_banco','rodo',mk(PB,NOP,{toalha:1,cab:[.02,.25,0],depois:()=>baldeObj()}),1.0,SC2);
// em casa
fala('h_bravo','rodo_dia',mk(EM,{sob:'brava',boca:'serio',olho:.85,cab:[.05,0,0]}),-.25);
fala('h_cu','rodo_dia',mk(EM,{sob:'triste',boca:'linha',olho:.8}),-.15,CU('rodo_dia'));
para('h_co','rodo_dia',mk(EM,{sob:'triste',boca:'linha',olho:.8,cab:[.1,0,0]}),.9);
para('h_costas','rodo_dia',mk(EM,{cab:[.12,0,0]}),2.8);
para('h_mao','rodo_dia',mk(EM,{md:[.30,.40,.62],hd:[.8,-1,0],sob:'triste',boca:'linha',olho:.9,ab:1,fd:0}),1.0);
para('h_fecha','rodo_dia',mk(EM,{md:[.40,.42,.56],me:[-.20,.36,.58],hd:[.8,-1,0],he:[-.8,-1,0],cab:[.35,0,0],olho:.3,sob:'triste'}),1.2);
para('h_porta','rodo_dia',mk(EM,{md:[.20,.80,.55],hd:[1,-.6,0],cab:[.18,0,0],olho:.5,sob:'triste',boca:'linha'}),.55,[[0,1.95,5.2],[0,1.60,0],.42]);
// ================= TIO RISCO
const RB={sob:'alta',boca:'riso',olho:.85,cab:[-.04,-.05,-.05]};
fala('t_ri','risco_dia',mk(EM,RB,{fe:1,fd:1}),-.35,null,'q');fala('t_serio','risco_dia',mk(EM,RB,{sob:'calma',boca:'torto'}),-.35,null,'q');
fala('t_longe','risco_dia',mk(EM,RB,{sob:'calma',boca:'torto',ox:1,oy:.5,cab:[-.12,.35,0]}),.35,null,'q');
fala('t_cu','risco_dia',mk(EM,RB,{sob:'calma',boca:'linha',olho:.8}),-.15,CU('risco_dia'),'q');
anima('t_manopla',8,k=>P('risco_dia',mk(EM,RB,{quad:.95+.02*Math.sin(k*12.566),fe:1,fd:1,me:[-.26,.68+.06*Math.sin(k*6.283),.44],md:[.26,.68-.06*Math.sin(k*6.283),.44],he:[-.8,-1,0],hd:[.8,-1,0],maoE:manopla,maoD:manopla,pe:[-.24,.09,.14],pd:[.26,.09,-.12]}),-1.2),CO,'q','loop');
para('t_co','risco_dia',mk(EM,RB,{md:[.40,.30,.40],hd:[.7,-1,0],maoD:()=>no([TR(0,.12,.05),SC(.9,.9,.9)],luvaNova)}),.35,CO,'q');
para('t_cola','risco_dia',mk(NOP,RB,{boca:'linha',sob:'calma',me:[-.16,.24,.56],md:[.18,.28,.56],cab:[.36,0,0],oy:-1,olho:.6,depois:()=>bx(0,.24,0,.6,.44,.5,'#4a3a2c',{q:.03,id:'cxt'})}),.3,SC2,'q');
para('t_noite','risco',mk(EM,{sob:'triste',boca:'linha',olho:.85,cab:[-.03,0,0]}),-1.0);
para('t_noite_b','risco',mk(EM,{sob:'triste',boca:'linha',olho:.3,tor:.10,cab:[.42,0,0]}),-1.0);
anima('t_embora',8,k=>{const s=Math.sin(k*6.283),c=Math.cos(k*6.283);P('risco',mk(EM,{quad:.97+.02*Math.abs(s),tor:.10,cab:[.30,0,0],me:[-.36,.02,-.2*s],md:[.36,.02,.2*s],pe:[-.12,.09+.1*Math.max(0,c),.3*s],pd:[.12,.09+.1*Math.max(0,-c),-.3*s]}),2.75)},CO,'n','loop');
para('t_pinta','risco',mk(EM,{md:[.84,.88,.16],hd:[.6,-1,-.2],maoD:()=>no([TR(0,.05,.03)],lata),cab:[-.20,.1,0],pd:[.24,.09,-.08]}),2.75);
fala('t_noite_bu','risco',mk(EM,{sob:'alta',boca:'riso',olho:.8,cab:[-.05,.05,0]}),.35,null,'c');
fala('t_noite_cu','risco',mk(EM,{sob:'triste',boca:'torto',olho:.75,lag:.5}),.1,CU('risco'),'c');
para('t_olha_cima','risco',mk(EM,{sob:'calma',boca:'torto',olho:.9,oy:1,cab:[-.35,.1,0]}),.6);
// ================= BALDE / TÉO
para('b_co','balde',mk(EM,{quad:1.02,cab:[.14,-.06,.05],ox:-.4,md:[.40,.40,.34],hd:[.6,-1,0],maoD:()=>no([TR(0,.05,.03),RY(.6)],megafone)}),.05);
PC.b_bu={n:3,cam:BU('balde'),luz:'n',tipo:'fala3',g:i=>P('balde',mk(EM,{cab:[.12-.10*(i>0)-.06*(i>1),-.05,.03+.03*(i>1)],md:[.40,.40,.34],hd:[.6,-1,0]}),.05)};
PC.b_cu={n:3,cam:CU('balde',.06),luz:'n',tipo:'fala3',g:i=>P('balde',mk(EM,{cab:[.08-.07*(i>0)-.05*(i>1),0,.02]}),-.1)};
anima('b_tira',12,k=>{const h=so((k-.30)/.45);const A=mk(EM,{sob:'brava',boca:k>.62?'grito':'dentes',olho:1,cab:[.02,0,0]});if(k<.34)P('balde',mk(A,{me:lp([-.44,0,.1],[-.36,.92,.12],so(k/.3)),md:lp([.44,0,.1],[.36,.92,.12],so(k/.3)),he:[-1,-.3,0],hd:[1,-.3,0]}));else P('teo',mk(A,{me:[-.36-.2*h,.92+.42*Math.sin(h*2.2),.12-.2*h],md:[.36+.35*h,.92+.40*Math.sin(h*2.4),.12-.1*h],he:[-1,-.1,0],hd:[1,-.1,0],depois:()=>no([TR(.0+.75*h,1.74+.85*Math.sin(h*2.3),.05),RZ(-1.4*h)],()=>{tubo([0,0,0],[0,.56,0],.325,.268,'#8d97a6',{br:.5,id:'bld'});tubo([0,-.02,0],[0,.025,0],.345,.340,'#5f6876',{id:'brd'});tubo([0,.545,0],[0,.572,0],.278,.272,'#5f6876',{id:'fnd'})})}))},[[0,2.0,5.6],[0,1.85,0],.42]);
fala('b_teo_grita','teo',mk(EM,{sob:'brava',boca:'grito',olho:1.05,tor:.16,cab:[-.10,0,0],me:[-.50,.30,.30],md:[.50,.30,.30]}),0,BU('teo',-.03));
PC.b_teo_conta={n:4,cam:BU('teo'),luz:'n',tipo:'fala',g:i=>P('teo',mk(EM,{sob:'brava',boca:i>1?'grito':'dentes',olho:i===1?.1:1,cab:[i>2?-.12:-.02,0,0],lag:.5}),.15)};
fala('e_bu','balde_dia',mk(EM,{sob:'triste',boca:'linha',ox:.6,olho:.85,cab:[.12,.16,-.04]}),.35);
fala('e_cu','balde_dia',mk(EM,{sob:'triste',boca:'linha',ox:-.6,oy:-.3,olho:.85,cab:[.12,-.16,.03]}),-.2,CU('balde_dia'));
para('e_co','balde_dia',mk(EM,{quad:.98,sob:'triste',boca:'linha',ox:.8,me:[-.06,.22,.34],md:[.10,.32,.34],he:[-1,-.6,0],hd:[1,-.6,0],maoE:()=>no([TR(.05,.05,-.06)],livro),cab:[.12,.16,-.06]}),.5);
// ================= GONGO
fala('g_bu','gongo_dia',mk(EM,{sob:'calma',boca:'linha',olho:.82}),-.35);
para('g_co','gongo_dia',mk(EM,{quad:.95,sob:'calma',boca:'linha',olho:.82}),-.6);para('g_costas','gongo_dia',mk(EM,{quad:.95}),2.7);
anima('g_sino',7,k=>P('gongo',mk(EM,{quad:.96,sob:'brava',boca:'serio',olho:.9,me:[-.36,.44,.34],maoE:sino,md:lp([.62,.74,-.05],[-.12,.36,.46],k<.35?0:so((k-.35)/.3)),hd:[1,-.4,0],gira:k<.35?-.2:.3,maoD:()=>no([RZ(k<.35?-.6:.9)],marreta)}),-.1),[[0,1.9,6.2],[0,1.55,0],.40]);
// ================= GANCHO
para('c_dir','gancho_dia',mk(GG,{me:[-.09,.12,.48],md:[.09,.16,.48],he:[-1,-.4,0],hd:[1,-.4,0],cab:[.10,.08,.07]}),-.4);
anima('c_anda',8,k=>{const s=Math.sin(k*6.283),c=Math.cos(k*6.283);P('gancho_dia',mk(GG,{quad:1.35+.02*Math.abs(s),me:[-.50,.0,-.2*s],md:[.50,.0,.2*s],hd:[1,0,-.3],pe:[-.13,.09+.1*Math.max(0,c),.36*s],pd:[.13,.09+.1*Math.max(0,-c),-.36*s],cab:[.02,.1,0]}),-.95)},CO,'n','loop');
fala('c_dir_bu','gancho_dia',mk(GG,{md:[.48,0,.1],cab:[.14,.0,.04]}),-.5);
para('c_sil','gancho',GG,.08);para('c_sent','gancho',mk(NOB,{quad:.80,tor:.05,me:[-.40,.06,.40],md:[.10,.62,.34],hd:[1,-.8,0],pe:[-.26,.09,.62],pd:[.20,.40,.66],cab:[.10,.0,.06],depois:()=>bx(0,.40,-.15,.9,.8,.6,'#0c0a12',{q:.04,id:'cad'})}),.2,CO);
anima('c_levanta',8,k=>P('gancho',mistura(mk(NOB,{quad:.80,tor:.05,me:[-.40,.06,.40],md:[.40,.06,.40],pe:[-.26,.09,.62],pd:[.26,.09,.60],cab:[.10,0,.06]}),mk(GG,{md:[.5,.0,.2],cab:[.02,0,0]}),sv(k)),.2),CO);
anima('c_sim',8,k=>P('gancho',mk(GG,{cab:[.10+.28*Math.sin(k*3.14),-.05,.05]}),.08),BU('gancho'));
anima('c_palma',8,k=>{const a=Math.pow(Math.abs(Math.cos(k*3.14)),.6);P('gancho',mk(GG,{fe:0,fd:0,me:[-.05-.26*a,.40,.50],md:[.05+.26*a,.44,.50],he:[-1,-.7,0],hd:[1,-.7,0]}),.08)},[[0,2.4,5.6],[0,2.12,0],.42],'n','loop');
fala('c_oc','gancho_oc',mk(GG,{md:[.55,.0,.15],cab:[.08,0,.03]}),.0);
anima('c_tira',10,k=>P(k<.5?'gancho_oc':'gancho',mk(GG,{md:k<.35?lp([.5,.1,.2],[.16,.98,.42],so(k/.35)):lp([.16,.98,.42],[.52,.50,.40],so((k-.45)/.5)),hd:[1,-.7,0],cab:[k<.5?.14+.12*k:lp(.20,-.02,so((k-.5)/.5)),0,.03]}),.0),BU('gancho'));
fala('c_bu','gancho',mk(GG,{md:[.55,0,.15],cab:[.10,0,.04]}),.10);fala('c_cu','gancho',mk(GG,{md:[.55,0,.15],cab:[.05,.25,.03]}),.0,CU('gancho'));
fala('c_perfil','gancho',mk(GG,{md:[.55,0,.15],cab:[.05,.1,0]}),-.95);
fala('c_abala','gancho',mk(GG,{md:[.55,0,.15],cab:[.22,-.05,.0],lag:.9}),.12,CU('gancho'));
para('c_costas','gancho',mk(GG,{md:[.6,.02,.1],cab:[.05,0,0]}),2.95);
fala('c_ombro','gancho',mk(GG,{md:[.6,.02,.1],cab:[.05,.95,0]}),2.35,BU('gancho'));
anima('c_vai',8,k=>{const s=Math.sin(k*6.283),c=Math.cos(k*6.283);P('gancho',mk(GG,{quad:1.34+.02*Math.abs(s),me:[-.56,.0,-.14*s],md:[.56,.0,.14*s],hd:[1,0,-.3],cab:[.18,0,0],pe:[-.13,.09+.1*Math.max(0,c),.3*s],pd:[.13,.09+.1*Math.max(0,-c),-.3*s]}),2.9)},CO,'n','loop');
para('c_luva','gancho',mk(GG,{md:[.14,.42,.52],me:[-.10,.36,.50],he:[-1,-.6,0],hd:[1,-.6,0],cab:[.38,0,0],maoD:()=>no([TR(-.10,.10,.04),SC(.72,.72,.72)],luvaVelha)}),.1,[[0,2.4,5.6],[0,2.12,0],.42]);
para('c_porta','gancho_dia',mk(GG,{md:[.5,.0,.12],me:[-.5,0,.12],cab:[.04,0,0]}),0);
para('c_porta2','gancho',mk(GG,{me:[-.55,0,.12],md:[.30,.30,.62],hd:[1,-.7,0],fd:0,cab:[.05,0,0]}),0);
// ================= O REI
para('k_co','rei',KG,.10);para('k_sent','rei',mk(NOB,{quad:.62,tor:.24,me:[-.36,.08,.52],md:[.36,.08,.52],cab:[.45,0,0],depois:()=>bx(0,.26,-.05,.9,.50,.7,'#141b20',{q:.03,id:'tr'})}),.25,CO);
anima('k_ergue',8,k=>P('rei',mk(KG,{cab:[lp(.55,.02,sv(k)),-.05,-.05]}),.05),BU('rei'));
fala('k_bu','rei',mk(KG,{cab:[.06,-.05,-.06]}),.12);fala('k_cu','rei',mk(KG,{cab:[.10,-.10,-.08]}),.0,CU('rei'));
fala('k_perto','rei',mk(KG,{semToalha:1,tor:.24,cab:[.14,.35,.10],me:[-.24,.66,.52],md:[.27,.56,.40]}),.35);
para('k_olha','rei',mk(KG,{cab:[-.28,.45,0]}),.15,BU('rei'));
para('k_costas','rei',mk(KG,{cab:[0,0,0]}),2.9);
para('k_guarda','rei',mk(KG,{semToalha:1,quad:1.18,me:[-.24,.66,.52],md:[.27,.56,.40],he:[-.8,-1,.1],hd:[.7,-1,0],pe:[-.24,.09,.34],pd:[.26,.11,-.36]}),-.5);
const KS={semToalha:1,quad:.30,tor:-.15,me:[-.66,.02,.10],md:[.66,.02,.10],pe:[-.36,.10,1.10],pd:[.40,.12,1.02],je:[0,1,.1],jd:[0,1,.1]};
para('k_chao','rei_sc',mk(KS,{cab:[-.42,.2,0]}),.55,[[0,.95,7.2],[0,.90,0],.36]);
para('k_canto','rei_sc',mk(NOB,{semToalha:1,quad:.62,tor:.38,me:[-.26,.06,.52],md:[.26,.06,.52],cab:[.42,0,0]}),-.35,[[0,1.05,7.2],[0,.96,0],.36]);
fala('k_cima','rei_sc',mk(KG,{semToalha:1,cab:[-.30,.25,0],lag:.0}),.2);
fala('k_cima_lag','rei_sc',mk(KG,{semToalha:1,cab:[-.14,.20,0],lag:.9}),.15,CU('rei_sc'));
para('k_dia','rei_dia',mk(KG,{me:[-.52,0,.22],md:[.44,.06,.36],fe:1,fd:1,cab:[.02,.05,0]}),.25);
// ================= MURALHA
para('m_co','muralha',MG,-.05);para('m_baixo','muralha',MG,-.05,[[0,.35,6.4],[0,1.65,0],.44]);
fala('m_bu','muralha',mk(MG,{cab:[.10,.05,0]}),0);fala('m_cu','muralha',mk(MG,{cab:[.06,0,0]}),0,CU('muralha'));
fala('m_medo','muralha',mk(MG,{cab:[-.14,.55,0],ox:1}),.1);
para('m_sent','muralha',mk(MG,{quad:.40,tor:-.10,me:[-.95,-.10,.20],md:[.95,-.10,.20],pe:[-.50,.12,1.10],pd:[.52,.12,1.02],je:[-.3,1,.1],jd:[.3,1,.1],cab:[.30,0,.1]}),.15,[[0,1.05,7.6],[0,.98,0],.36]);
fala('m_sent_bu','muralha',mk(MG,{cab:[-.02,.5,.04],ox:1}),-.2);
para('m_costas','muralha',MG,2.95);
anima('m_vai',8,k=>{const s=Math.sin(k*6.283),c=Math.cos(k*6.283);P('muralha',mk(MG,{quad:1.09+.02*Math.abs(s),me:[-.90,.04,-.15*s],md:[.90,.04,.15*s],pe:[-.30,.12+.1*Math.max(0,c),.26*s],pd:[.30,.12+.1*Math.max(0,-c),-.26*s]}),2.75)},CO,'n','loop');
anima('m_tira',9,k=>P(k<.55?'muralha':'muralha_sm',mk(MG,{fe:1,le:0,me:k<.5?lp([-.86,.06,.40],[-.16,.86,.54],so(k/.45)):lp([-.16,.86,.54],[-.80,.10,.40],so((k-.55)/.45)),he:[-1,-.8,.2],cab:[.12,0,0]}),0),BU('muralha',-.05));
fala('m_fala','muralha_sm',mk(MG,{cab:[.08,.0,.03]}),.12);fala('m_fala_cu','muralha_sm',mk(MG,{cab:[.12,.1,.0]}),.05,CU('muralha_sm'));
para('m_vaso','muralha_sm',mk(MG,{le:0,ld:0,fe:1,fd:1,me:[-.20,.24,.74],md:[.20,.24,.74],he:[-1,-.4,0],hd:[1,-.4,0],maoD:()=>no([TR(-.20,.12,.06),SC(1.5,1.5,1.5)],vasinho),cab:[.26,0,0]}),-.1);
para('m_poe','muralha_sm',mk(MG,{le:0,ld:0,fe:1,fd:1,quad:.72,tor:.62,me:[-.14,.10,.86],md:[.20,.10,.86],he:[-1,-.4,0],hd:[1,-.4,0],maoD:()=>no([TR(-.18,.10,.06),SC(1.5,1.5,1.5),RX(-.5)],vasinho),cab:[-.05,0,0],pe:[-.40,.12,.20],pd:[.42,.12,-.30]}),1.0);
para('m_bilhete','muralha',mk(MG,{le:0,ld:0,fe:1,fd:1,md:[.40,.40,.80],hd:[1,-.6,0],maoD:()=>bx(0,.10,.05,.22,.15,.01,'#e9e4d6',{q:.004,r:RX(-.3),id:'blh'}),cab:[.10,.25,0]}),.6);
para('m_dia','muralha_dia',mk(MG,{tor:.04,me:[-.10,.06,.62],md:[.10,.02,.60],he:[-1,-.3,0],hd:[1,-.3,0],fe:1,fd:1,cab:[.06,.05,0],pe:[-.36,.12,.08],pd:[.36,.12,0]}),-.2);
// ================= alunos
para('a1','al1',mk(EM,{sob:'alta',boca:'riso',olho:.7,cab:[-.08,.2,.05],md:[.30,.70,.40],hd:[1,-.5,0]}),.4);para('a2','al2',mk(EM,{sob:'alta',boca:'riso',olho:.6,cab:[.05,-.3,-.08],me:[-.05,.45,.36],he:[-1,-.6,0]}),.2);para('a3','al3',mk(EM,{sob:'torta',boca:'dentes',olho:.7,cab:[-.05,.3,.05]}),.5);
fala('a3_bu','al3',mk(EM,{sob:'torta',boca:'riso',olho:.75,md:[.36,.80,.30],hd:[1,-.5,0],cab:[-.08,.1,.05]}),.45);
fala('a1_b','al1',mk(EM,{sob:'alta',boca:'linha',olho:1,cab:[-.05,.2,0]}),.3,CO);
// ================= vinte anos atrás (foto velha) e amanhecer
para('j_rodo','rodo_j',mk(EM,{fe:0,fd:0,sob:'calma',boca:'riso',olho:.8,me:[-.44,.02,.12],md:[.50,.62,.10],hd:[1,-.2,0]}),.1,CO,'s');
para('j_risco','risco_j',mk(EM,{fe:0,fd:0,sob:'alta',boca:'riso',olho:.8,md:[.44,.10,.14],me:[-.44,.10,.14]}),0,CO,'s');
para('j_gancho','gancho_j',mk(EM,{fe:0,fd:0,quad:1.38,me:[-.52,.70,.10],he:[-1,-.2,0],md:[.52,.04,.12],cab:[.02,0,0]}),-.1,CO,'s');
para('j_gancho_so','gancho_j',mk(EM,{fe:0,fd:0,quad:1.38,cab:[.0,0,0],me:[-.5,0,.1],md:[.5,0,.1]}),2.9,CO,'s');
para('j_gancho_cai','gancho_j',mk(KS,{quad:.34,tor:.45,cab:[.55,0,0],me:[-.40,.0,.40],md:[.40,.0,.40]}),.4,[[0,.95,7.2],[0,.90,0],.36],'s');
para('s_dois_v','voce_c',mk(EM,{cab:[-.22,.1,0]}),2.75,CO,'a');para('s_dois_p','rodo_c',mk(EM,{cab:[-.22,-.1,0]}),-2.75,CO,'a');
fala('s_v_bu','voce_c',mk(EM,{sob:'alta',boca:'linha',olho:.85,cab:[-.03,.1,0]}),.5,null,'a');
para('s_v_da','voce_c',mk(EM,{sob:'alta',boca:'linha',olho:.85,md:[.46,.42,.52],hd:[.8,-1,0],maoD:()=>no([RZ(-.3)],rolo)}),.7,[[0,1.95,5.6],[0,1.60,0],.42],'a');
fala('s_p_olha','rodo_c',mk(EM,PB,{oy:.8,cab:[-.12,0,0],olho:.9}),-.45,null,'a');fala('s_p_nao','rodo_c',mk(EM,PB,{sob:'alta',olho:.75,cab:[.05,.2,0],lag:.4}),-.35,null,'a');
fala('s_p_ri','rodo_c',mk(EM,PB,{sob:'alta',boca:'riso',olho:.45,lag:.8,cab:[-.08,.05,.05]}),-.3,null,'a');fala('s_p_chora','rodo_c',mk(EM,PB,{boca:'choro',olho:.35,lag:1,cab:[.15,0,0]}),-.2,CU('rodo_c'),'a');
anima('s_p_pinta',10,k=>P('rodo_c',mk(EM,{md:[.34,.62+.44*Math.sin(k*6.283),.46],hd:[1,-.5,-.2],maoD:rolo,cab:[-.16,.1,0]}),2.7),CO,'a','loop');
fala('s_v_lag','voce_c',mk(EM,{sob:'alta',boca:'riso',olho:.7,lag:.9,oy:.8,cab:[-.20,.1,0]}),.3,null,'a');
para('s_v_costas','voce_c',mk(EM,{cab:[-.35,0,0]}),2.95,CO,'a');
para('s_abraco','voce_c',mk(EM,{sob:'triste',boca:'riso',olho:.1,lag:.8}),.9,CO,'a');
PC.s_junto={n:2,cam:CO,luz:'a',tipo:'fala',g:i=>{P('rodo_c',mk(EM,PB,{md:[-.10,.52,.42],hd:[.6,-1,.4],me:[-.44,0,.1],cab:[.16,.35,-.14],olho:.1,boca:'riso',sob:'alta',lag:.8}),.45,-.22,0);P('voce_c',mk(EM,{me:[-.30,.44,.34],he:[-.6,-1,.4],cab:[.10,-.35,.24],olho:.1,sob:'triste',boca:'riso',lag:.8}),-.55,.34,.02)}};
PC.p_abraco={n:2,cam:SC2,luz:'n',tipo:'fala',g:i=>{P('rodo',mk(PB,NOP,{md:[.52,.36,.24],hd:[1,-.3,0],me:[-.24,.10,.46],cab:[.26,-.1,-.16],olho:.1,lag:1,boca:'choro',depois:()=>baldeObj()}),.95,-.42,-.12);P('voce_dia',mk(SENT,{quad:.28,tor:.12,cab:[.22,-.30,.38],olho:.1,sob:'triste',boca:'choro',lag:1}),.05,.40,.12)}};
PC.p_lado={n:2,cam:SC2,luz:'n',tipo:'fala',g:i=>{P('rodo',mk(PB,NOP,{cab:[.14,-.25,0],olho:i?.1:.6,lag:.7,depois:()=>baldeObj()}),.95,-.55,-.12);P('voce_dia',mk(SENT,{quad:.28,cab:[.10,-.10,0],olho:i?.1:.75,sob:'triste',boca:'linha',lag:.4}),.05,.52,.12)}};
// ================= objetos
const obj=(id,g,ry=.4,cam=[[0,.35,3.6],[0,0,0],.30],L='n',n=1)=>{PC[id]={n,cam,luz:L,tipo:n>1?'loop':'fala',g:i=>no([RY(ry+(n>1?i/n*6.283:0)),RX(n>1?i/n*6.283:0)],g)}};
obj('o_luva',luvaNova,.4,undefined,'q',8);obj('o_luvap',luvaNova,.3,undefined,'n');obj('o_luvav',luvaVelha,.3);obj('o_vaso',()=>no([SC(2.2,2.2,2.2),TR(0,-.1,0)],vasinho),.2);obj('o_coroa',()=>no([SC(1.4,1.4,1.4)],coroaObj),.3,undefined,'n',8);obj('o_coroa_p',()=>no([SC(1.5,1.5,1.5),RZ(.3)],coroaObj),.3);
obj('o_balde',()=>no([TR(0,-.25,0)],baldeObj),.2);obj('o_sino',()=>no([SC(1.6,1.6,1.6),TR(0,.18,0)],sino),.2);
