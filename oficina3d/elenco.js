// Elenco 3D nosso. Tudo olha para +z, pisa em y=0.
const PAL={pele:'#f2b78e',pele2:'#d99570',manga:'#fff0d2',colete:'#b98a4a',colete2:'#8f6632',calca:'#5f7a52',bota:'#6b4028',cab:'#c5562a',chap:'#d7ac66',fita:'#c0432f'};
const CHAPEU=torno([[0,.40],[.13,.405],[.24,.37],[.30,.27],[.335,.10],[.35,.03],[.44,.0],[.58,-.03],[.70,-.01],[.76,.045],[.745,.07],[.70,.03],[.58,.01],[.44,.05],[.36,.08]]);
// exploradora: o = {me,md (mãos, alvo local), pe,pd (pés), quad (altura do quadril), tor (inclina), gira, cab:[rx,ry,rz], boca 0..1, olho 'susto'|'feliz'|'bravo', mao:fn(na mão direita), pisca}
function exploradora(t,o={}){const q=o.quad??.66,c=PAL;
 no([TR(0,q,0),RX(o.tor||0),RZ(o.lado||0),RY(o.gira||0)],()=>{
  esf(0,.02,0,.27,.20,.22,c.calca);esf(0,.30,0,.285,.34,.23,c.colete);esf(0,.47,0,.22,.17,.19,c.colete);tubo([0,.04,0],[0,.10,0],.285,.285,c.bota,{});bx(0,.07,.27,.11,.09,.05,'#f1c955',{q:.02});
  for(const s of[-1,1])bx(s*.13,.24,.215,.15,.13,.06,c.colete2,{q:.03});esf(0,.56,.05,.15,.08,.15,c.fita);
  tubo([0,.55,0],[0,.72,0],.09,.09,c.pele);
  no([TR(0,.98,.01),RY((o.cab||[])[1]||0),RX((o.cab||[])[0]||0),RZ((o.cab||[])[2]||0)],()=>{const e=o.olho||'feliz',pk=(t%2.7<.12&&e!=='susto')?.12:1,bo=o.boca??.3;
   esf(0,0,0,.40,.38,.36,c.pele);esf(0,.06,-.07,.425,.37,.36,c.cab);for(const s of[-1,1]){esf(s*.385,-.03,.02,.07,.09,.05,c.pele);cobra(bez([s*.36,.16,.17],[s*.40,.02,.2],[s*.42,-.12,.12],[s*.36,-.18,.08],5),.055,c.cab)}
   cobra(bez([.30,-.12,-.16],[.46,-.3,-.1],[.44,-.5,.04+Math.sin(t*6)*.05],[.40,-.68,.08+Math.sin(t*6)*.12],7),k=>.085-.03*k+.012*Math.sin(k*22),c.cab);esf(.40,-.66,.08+Math.sin(t*6)*.11,.05,.035,.05,c.fita);
   const R=e==='susto'?.115:.10;for(const s of[-1,1]){esf(s*.15,.035,.315,R,R*1.14*pk,.055,'#fffdf6',{br:.2});const oz=.362;esf(s*.143+(o.ox||0)*.03,.03+(o.oy||0)*.03,oz,R*(e==='susto'?.42:.6),R*(e==='susto'?.46:.7)*pk,.03,'#2a1712');if(pk>.5)esf(s*.143+(o.ox||0)*.03-.022,.062+(o.oy||0)*.03,oz+.026,.02,.022,.01,'#ffffff',{mat:5});
    const sb=e==='bravo'?-.05:e==='susto'?.05:.015;cap([s*.08,.165+sb+(e==='bravo'?-.03:e==='susto'?.04:.01),.335],[s*.225,.175+sb+(e==='bravo'?.04:e==='susto'?-.03:-.01),.30],.02,.016,c.cab);esf(s*.25,-.09,.275,.055,.035,.02,'#ee8e70')}
   esf(0,-.045,.37,.045,.04,.05,c.pele2);if(bo>.12){esf(0,-.185,.30,.07+.07*bo,.03+.10*bo,.06,'#5a1f1c');esf(0,-.21-.05*bo,.325,.05+.04*bo,.03+.03*bo,.04,'#e66a5c')}else cobra(bez([-.08,-.17,.325],[-.03,-.205,.345],[.03,-.205,.345],[.08,-.17,.325],5),.013,'#5a1f1c');
   no([TR(0,.17+(o.pulaChapeu||0),-.02),RX(-.10)],()=>{put(CHAPEU,SC(.98,1,.98),c.chap,{semSombra:1});tubo([0,.055,0],[0,.13,0],.352,.338,c.fita,{semSombra:1})})});
  // braços com mangas claras
  for(const[s,al]of[[-1,o.me||[-.5,.0,.12]],[1,o.md||[.5,.0,.12]]]){const a=[s*.25,.46,0],j=junta(a,al,.30,.30,[s*.8,-.5,-.45]);cap(a,j.m,.095,.082,c.manga);cap(j.m,mixv(j.m,j.b,.62),.082,.09,c.manga);cap(mixv(j.m,j.b,.6),j.b,.058,.056,c.pele);esf(...j.b,.088,.085,.088,c.pele);if(s>0&&o.mao)no([TR(...j.b)],o.mao)}});
 for(const[s,al]of[[-1,o.pe||[-.15,.08,0]],[1,o.pd||[.15,.08,0]]]){const a=[s*.13,q-.03,0],j=junta(a,al,.30,.30,[0,.2,1]);cap(a,j.m,.125,.10,c.calca);cap(j.m,j.b,.10,.09,c.calca);tubo(som(j.b,[0,-.02,0]),som(j.b,[0,.13,0]),.105,.115,c.bota);esf(j.b[0],j.b[1]-.02,j.b[2]+.07,.105,.075,.17,c.bota)}}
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
