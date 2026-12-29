// GAROTO DO FONE (PROVISÓRIO, 28/12): só o que está no documento do vídeo longo (fone, moletom laranja, o menor da turma).
// Trocar rosto e cabelo quando chegar o desenho aprovado (elenco2d-codigo.zip). Mesmos parâmetros da exploradora + voa (0..1: cabelo e cordões sobem), relogio (texto).
const GP={pele:'#f0b98a',pele2:'#d99266',mol:'#ff7a26',mol2:'#d8551a',cab:'#4a2c22',calca:'#3b4d8f',tenis:'#f7f4ee',tenis2:'#e63f5c',fone:'#2f3350',fone2:'#35d0e6'};
BOCA.grito=a=>{esf(0,-.185,.30,.13,.10+.03*a,.07,'#7a2226');esf(0,-.245-.02*a,.345,.075,.04,.03,'#e87a78');bx(0,-.115,.352,.17,.035,.03,'#fffdf6',{q:.015,id:'dente'})};EXPR.pavor=['aberto','alta','grito'];EXPR.delirio=['aberto','alta','riso'];
function maoG(p,dir,s,ab=1){const d=norm(dir),l=Math.hypot(...cruz(d,[0,0,1]))<.35?[1,0,0]:norm(cruz(d,[0,0,1])),c=GP.pele;esf(...som(p,esc(d,.03)),.082,.085,.075,c);for(let i=0;i<4;i++){const k=(i-1.5)*.42*ab;cap(som(p,som(esc(d,.07),esc(l,k*.12))),som(p,som(esc(d,.17-.02*Math.abs(i-1.5)),esc(l,k*.24))),.028,.025,c)}cap(som(p,esc(l,-s*.05)),som(p,som(esc(d,.07),esc(l,-s*.14))),.028,.025,c)}
function garoto(t,o={}){const q=o.quad??.62,c=GP,ex=EXPR[o.ex||'pavor'],v=o.voa??1;
 no([TR(0,q,0),RX(o.tor||0),RZ(o.lado||0),RY(o.gira||0)],()=>{
  esf(0,.03,0,.25,.17,.20,c.calca);esf(0,.30,0,.30,.32,.25,c.mol);tubo([0,.02,0],[0,.10,0],.275,.29,c.mol2);bx(0,.17,.215,.30,.15,.07,c.mol2,{q:.05});esf(0,.50,-.02,.24,.14,.20,c.mol);
  cobra(bez([-.22,.60,.10],[-.26,.62,-.16],[.26,.62,-.16],[.22,.60,.10],9),.075,c.mol2);tubo([0,.55,0],[0,.72,0],.085,.085,c.pele);
  for(const s of[-1,1])cobra(bez([s*.07,.56,.21],[s*.09,.48+.2*v,.28],[s*.13,.42+.36*v,.34],[s*.17+.05*v,.36+.42*v,.36],6),.014,'#fff6e8',{id:'cd'});
  no([TR(0,1.0,.01),RY((o.cab||[])[1]||0),RX((o.cab||[])[0]||0),RZ((o.cab||[])[2]||0)],()=>{
   esf(0,0,0,.40,.38,.36,c.pele);esf(0,.09,-.07,.425,.36,.36,c.cab);for(const s of[-1,1])esf(s*.385,-.03,.02,.06,.085,.05,c.pele);
   // cabelo: franja e topete que sobem sem gravidade
   for(const[x,z,a,l,r]of[[-.26,.17,-.55,.30,.10],[-.13,.24,-.25,.36,.11],[.02,.25,.05,.40,.115],[.17,.22,.32,.34,.105],[.28,.14,.62,.28,.09],[-.10,-.02,-.2,.46,.13],[.12,-.02,.25,.44,.13],[0,-.2,0,.40,.13]]){const h=.24+.05*(z<0),u=.35+.65*v;cobra(bez([x,h,z],[x+Math.sin(a)*l*.4,h+l*.45*u,z+.03],[x+Math.sin(a)*l*.8,h+l*.8*u,z],[x+Math.sin(a)*l*1.25,h+l*1.05*u,z-.04],6),k=>r*(1-k*.86),c.cab)}
   for(const s of[-1,1]){OLHO[ex[0]](s,1,o.ox||0,o.oy||0);const[a,d]=SOBR[ex[1]];cap([s*.07,a+.03,.352],[s*.215,d+.03,.31],.021,.015,c.cab)}esf(0,-.05,.365,.032,.028,.035,c.pele2);BOCA[ex[2]](o.boca??1);
   // fone de ouvido
   cobra(bez([-.43,.02,.0],[-.46,.56,-.02],[.46,.56,-.02],[.43,.02,.0],16),.040,c.fone,{id:'fone'});for(const s of[-1,1]){put(G.cil,mul(TR(s*.40,-.01,.02),mul(RZ(-s*Math.PI/2),SC(.15,.10,.15))),c.fone,{id:'fone'});put(G.cil,mul(TR(s*.485,-.01,.02),mul(RZ(-s*Math.PI/2),SC(.105,.035,.105))),c.fone2,{mat:5,id:'fn2'})}});
  for(const[s,al]of[[-1,o.me||[-.5,.2,.1]],[1,o.md||[.5,.2,.1]]]){const a=[s*.25,.46,0],j=junta(a,al,.31,.31,[s*.8,-.5,-.45]),d=sub(j.b,j.m);cap(a,j.m,.112,.098,c.mol);cap(j.m,mixv(j.m,j.b,.72),.098,.095,c.mol);tubo(mixv(j.m,j.b,.68),mixv(j.m,j.b,.80),.10,.095,c.mol2);cap(mixv(j.m,j.b,.78),j.b,.058,.055,c.pele);maoG(j.b,d,s,o.ab??1);
   if(s===(o.pulso||-1)){const e=mixv(j.m,j.b,.90);tubo(mixv(j.m,j.b,.84),mixv(j.m,j.b,.96),.078,.076,'#2a2440',{id:'pul'})}}});
 for(const[s,al]of[[-1,o.pe||[-.15,.08,0]],[1,o.pd||[.15,.08,0]]]){const a=[s*.12,q-.02,0],j=junta(a,al,.29,.29,[0,.2,1]);cap(a,j.m,.125,.105,c.calca);cap(j.m,mixv(j.m,j.b,.8),.105,.10,c.calca);const d=norm(sub(j.b,j.m)),f=norm([0-d[0]*d[2],0-d[1]*d[2],1-d[2]*d[2]]);const p0=som(j.b,esc(d,.02));cap(p0,som(p0,esc(f,.17)),.095,.085,c.tenis2,{br:.3});cap(som(p0,esc(d,.055)),som(som(p0,esc(f,.18)),esc(d,.055)),.07,.066,c.tenis,{id:'sola'})}}
