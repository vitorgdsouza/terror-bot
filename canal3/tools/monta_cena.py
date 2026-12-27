"""Junta src/tiao/cena.js ao motor da Oficina 3D (o visual 3D aprovado pelo Vitor em 27/12) em public/oficina/. python tools/monta_cena.py [destino]"""
import shutil, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent
D = Path(sys.argv[1]) if len(sys.argv) > 1 else R / "public" / "oficina"; D.mkdir(parents=True, exist_ok=True)
if len(sys.argv) < 2: shutil.copy(R.parent / "oficina3d" / "motor.js", D / "motor.js")
s = (R / "src/tiao/cena.js").read_text().replace("export ", "")
(D / ("_tiao.js" if len(sys.argv) > 1 else "cena.js")).write_text("const TIAO=(()=>{" + s + "\nreturn{quadroTiao,PADRAO}})();\n" + r"""const DUR=40,GE={esf:G.esf,cil:G.cil,cx:G.cx,tela:G.pv};
window.quadro=(t,S)=>{const a=TIAO.quadroTiao(t,S).cam,b=TIAO.quadroTiao(t+1/60,S).cam,dist=Math.hypot(...sub(a.e,a.c)),mov=Math.hypot(...sub(sub(b.c,b.e),sub(a.c,a.e)))/dist+Math.hypot(...sub(b.c,a.c))/dist+Math.abs(b.fov-a.fov),K=mov>.022&&mov<1?4:1;let q;
for(let k=0;k<K;k++){q=TIAO.quadroTiao(t+k/170,S);for(const o of q.lista)L_.push({geo:GE[o.tipo],m:o.m,c:hx(o.c),id:idc(o.id||o.c),modo:o.tipo==='cil'?1:o.tipo==='cx'?2:0,par:o.par||[1,0,1,0],mat:o.luz?5:o.tipo==='tela'?6:0,br:o.br,corte:1e3,ss:o.ss,tx:o.tipo==='tela'?texDe(o.k,o.W,o.H,o.des):null});
 g.globalAlpha=1/(k+1);pintar({cam:q.cam,noite:0,T:t,furos:[],astro:[.4,.5,-1]});g.globalAlpha=1}
q=TIAO.quadroTiao(t,S);if(q.sepia){g.fillStyle=`rgba(150,100,50,${q.sepia*.4})`;g.fillRect(0,0,W,H)}for(const[v,c]of[[q.preto,'0,0,0'],[q.branco,'255,252,244']])if(v>0){g.fillStyle=`rgba(${c},${Math.min(1,v)})`;g.fillRect(0,0,W,H)}
if(q.barra!=null){g.fillStyle='#1d1715';g.fillRect((q.barra*1.6-.8)*-W-W*.1,0,W*1.2,H)}
for(const j of q.letreiros)letreiro(j.x,j.y,j.tam,j.cor,j.q,j.sai)};window.pronto=document.fonts.load('40px AB').then(()=>true);
""")
