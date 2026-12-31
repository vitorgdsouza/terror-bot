"""Capa do Short "A laje" (1080x1920) no padrão das thumbs do longo: traço grosso, personagens grandes, letra inclinada em 2 cores.
BRILHO=1 python3 recortes_toon.py pasta cacula_voa garoto_alcanca && python3 thumb_laje.py pasta saida.jpg"""
import sys, base64, io
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
A = Path(__file__).resolve().parent; R = A.parents[2]; D = Path(sys.argv[1])
JS = (A / "arte.py").read_text().split('JS = r"""')[1].split('"""\nim = ')[0]
T = (A / "thumb_longo.py").read_text()
pega = lambda n: next(l for l in T.split("\n") if l.startswith(f"function {n}("))
i = T.index("// relógio de pulso gigante"); JS += T[i:T.index("function mochila(")]
JS += "\n".join(pega(n) for n in ("seta", "alarme", "grito")) + r"""
const capa=()=>{const vx=600,vy=1130,R=rnd(11),q=(x,y,k)=>[vx+(x-vx)*k,vy+(y-vy)*k];
 // rua lá embaixo
 g.fillStyle=rg(vx,vy,1200,'#fff6b8','#ffb45e','#ff5f8f','#a32fd0','#3a1d9e');g.fillRect(0,0,W,H);
 const f=.40;pt([q(-900,1000,f),q(2100,1000,f),q(2100,1290,f),q(-900,1290,f)],'#5a3a8c',7);pt([q(430,-900,f),q(790,-900,f),q(790,3300,f),q(430,3300,f)],'#5a3a8c',7);
 for(let n=0;n<16;n++){const y=-800+n*250;pt([q(600,y,f),q(622,y,f),q(622,y+120,f),q(600,y+120,f)],'#ffe36a')}
 for(const[x,y,c]of[[505,560,'#ff4d5e'],[700,300,'#ffd21f'],[505,1700,'#3fd0ff'],[710,1980,'#ff7a2e'],[1200,1070,'#5cf08a'],[60,1215,'#ff5fb0']]){const h=Math.abs(y-1140)<120;g.save();g.translate(...q(x,y,f));g.scale(f*1.5,f*1.5);if(h)g.rotate(Math.PI/2);g.beginPath();g.roundRect(-34,-62,68,124,22);g.fillStyle=c;g.fill();g.lineWidth=13;g.strokeStyle=LN;g.stroke();g.fillStyle='#bfefff';g.fillRect(-22,-34,44,24);g.fillRect(-22,20,44,18);g.restore()}
 // prédios: do chão (longe) até o telhado (perto)
 const pred=(x0,y0,x1,y1,k,c1,c2,tel)=>{const b=f,P=[[x0,y0],[x1,y0],[x1,y1],[x0,y1]],lado=(a,c,cor)=>{pt([q(...a,b),q(...c,b),q(...c,k),q(...a,k)],cor,9);const n=Math.max(2,Math.round(Math.hypot(c[0]-a[0],c[1]-a[1])/95));for(let i=0;i<n;i++)for(let j=0;j<7;j++){const ka=b+(k-b)*(.05+j*.133),kb=ka+(k-b)*.082,m=(i+.2)/n,o=(i+.8)/n,z=(u,w)=>q(a[0]+(c[0]-a[0])*u,a[1]+(c[1]-a[1])*u,w);pt([z(m,ka),z(o,ka),z(o,kb),z(m,kb)],R()<.62?'#ffe36a':(R()<.4?'#7fe6ff':'rgba(20,8,70,.55)'),Math.max(1.5,4*ka))}};
  if(vy<y0)lado(P[0],P[1],c1);if(vy>y1)lado(P[3],P[2],c1);if(vx<x0)lado(P[0],P[3],c2);if(vx>x1)lado(P[1],P[2],c2);
  pt(P.map(p=>q(...p,k)),tel,12);const X=(x0+x1)/2,Y=(y0+y1)/2;pt([[X-60,Y-50],[X+60,Y-50],[X+60,Y+50],[X-60,Y+50]].map(p=>q(...p,k*1.05)),'rgba(255,255,255,.28)',7)};
 const L=[[-200,-100,360,330,'#4a34c8','#3a27a8','#7d63ff'],[-300,420,340,900,'#d63a8c','#b32a78','#ff6fb2'],[860,-160,1500,300,'#2387d8','#1a6cb8','#4fc0ff'],[880,420,1500,900,'#5a3fd8','#4630b8','#8f78ff'],[-300,1400,330,1900,'#2387d8','#1a6cb8','#4fc0ff'],[-300,2010,360,2500,'#4a34c8','#3a27a8','#7d63ff'],[890,1390,1500,1860,'#d63a8c','#b32a78','#ff6fb2'],[860,1980,1500,2500,'#2387d8','#1a6cb8','#4fc0ff']];
 L.forEach((l,i)=>pred(l[0],l[1],l[2],l[3],.80+(i%3)*.09,l[4],l[5],l[6]));
 raios(vx,vy,46,300,1800,'rgba(255,255,255,.34)',5,.013);
 g.fillStyle=rg(vx,vy,520,'rgba(255,250,200,.85)','rgba(255,225,150,.35)','rgba(255,200,150,0)');g.fillRect(0,0,W,H);g.fillStyle=lg(0,0,0,640,'rgba(28,8,96,.86)','rgba(28,8,96,.55)','rgba(28,8,96,0)');g.fillRect(0,0,W,640);
 // personagens
 per('cacula_voa',742,560,880,{b:'#ffffff',bb:46,r:.10});
 per('garoto_alcanca',318,1060,1010,{b:'#ffffff',bb:46,r:.04});
 for(const[x,y,r,a]of[[470,700,20,-.9],[430,800,14,-1.2],[60,1210,18,-.8]])gota(x,y,r,a,'#8fe4ff');
};
const fim=()=>{alarme(905,1345,.62,.14,'03',-.9,.9);
 grito('ELE',335,305,178,['#ffffff','#ffffff','#ffd0d0'],'#e8152e',-.05);grito('PEGA?',540,545,232,['#ffffff','#fff27a','#ffc21a'],'#1553e8',-.05)};
window.thumb=async im=>{await document.fonts.load('40px AB');for(const k in im){const i=new Image;i.src=im[k];await i.decode();I[k]=i}const k=document.createElement('canvas');W=k.width=1080;H=k.height=1920;g=k.getContext('2d');g.imageSmoothingQuality='high';capa();fim();return k.toDataURL('image/png')};
"""
im = {n: "data:image/png;base64," + base64.b64encode((D / f"{n}.png").read_bytes()).decode() for n in ("cacula_voa", "garoto_alcanca")}
f = base64.b64encode((R / "assets/fontes/ArchivoBlack-Regular.ttf").read_bytes()).decode()
with sync_playwright() as pw:
    b = pw.chromium.launch(); p = b.new_page(); er = []; p.on("pageerror", lambda e: er.append(str(e))); p.set_content(f"<style>@font-face{{font-family:AB;src:url(data:font/ttf;base64,{f})}}</style><script>{JS}</script>"); assert not er, er
    Image.open(io.BytesIO(base64.b64decode(p.evaluate("i=>thumb(i)", im).split(",")[1]))).convert("RGB").save(sys.argv[2], quality=93); b.close()
