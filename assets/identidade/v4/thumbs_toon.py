"""Thumbs de Short (1080x1920) no traço da identidade nova. python3 thumbs_toon.py pasta_recortes nome
Thumb nova: crie as poses em recortes_toon.py, uma função CENA.<nome> aqui e a linha em POSES. A grade do canal corta
150 px em cima e embaixo: título entre y 215 e 520, rosto entre 560 e 1500."""
import sys, base64, io
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
A = Path(__file__).resolve().parent; R = A.parents[2]; D = Path(sys.argv[1])
JS = (A / "arte.py").read_text().split('JS = r"""')[1].split('"""\nim = ')[0]
JS += r"""
function txt(t,y,tam,cor){g.save();g.font=`${tam}px AB`;while(g.measureText(t).width>940)g.font=`${--tam}px AB`;g.textAlign='center';g.lineJoin='round';g.lineWidth=tam*.26;g.strokeStyle=LN;g.strokeText(t,540,y+8);g.strokeText(t,540,y);g.fillStyle=cor;g.fillText(t,540,y);g.restore()}
const CENA={};window.thumb=async(nome,im)=>{await document.fonts.load('40px AB');for(const k in im){const i=new Image;i.src=im[k];await i.decode();I[k]=i}const k=document.createElement('canvas');W=k.width=1080;H=k.height=1920;g=k.getContext('2d');g.imageSmoothingQuality='high';CENA[nome]();return k.toDataURL('image/png')};
CENA.sorveteria_3d=()=>{
 const sx=560,sy=760;g.fillStyle=rg(sx,sy,1250,'#fffbd0','#ffe05a','#ffa531','#ff6a2e','#e8344a');g.fillRect(0,0,W,H);raios(sx,sy,22,380,1700,'rgba(255,248,180,.60)',4,.055);bola(sx,sy,424,LN);bola(sx,sy,412,'#fff0a0');bola(sx,sy,360,'#fff9d6');
 cv('M-20 1290C180 1180 380 1190 560 1260C760 1170 960 1160 1100 1230V1940H-20Z','#f7b04a',12);cv('M-20 1520C240 1400 560 1450 1100 1400V1940H-20Z','#e08a30');
 for(const[x,y,e]of[[70,1330,1.25],[1010,1330,.9]]){g.save();g.translate(x,y);g.scale(e,e);for(const[l,c]of[[84,LN],[62,'#3fae5a']])cv('M0 60V-190M0 -30H-74V-100M0 -70H74V-140',null,l,c);cv('M-14 40V-190',null,9,'#8be28f');g.restore()}
 per('camela_gula',1012,515,1230,{b:'rgba(255,255,255,.9)',bb:22});
 cv('M380 1940C520 1700 800 1640 1110 1660V1940Z','#f7b04a',12);g.save();g.translate(112,-2);cv('M556 846C540 900 556 968 604 972C650 974 660 916 640 852Z','#ff7f9c',9);cv('M598 862C594 900 598 928 604 946',null,6,'#d44d72');gota(520,990,15,.1,'#c8f3ff');g.restore();
 per('heroina_susto',452,800,1420,{b:'#fffbe0',bb:36});
 for(const[x,y,r,a]of[[600,1730,30,0],[880,1650,26,0],[745,1740,20,0]])gota(x,y,r,a,x===745?'#fff2c8':'#ff8fbb');gota(70,900,26,-.9,'#9fe8ff');gota(140,790,20,-.5,'#9fe8ff');
 txt('SORVETERIA NO',330,118,'#ffffff');txt('DESERTO?',510,190,'#ffd21f')};
// Macaco Tião: comício. Palanque de 3º lugar, cédulas voando e a plateia de mãos para cima
CENA.macaco_tiao=()=>{const sx=540,sy=880;g.fillStyle=rg(sx,sy,1300,'#f4fff0','#9df0e0','#2fb9e8','#1f6fe0','#3a2bb0');g.fillRect(0,0,W,H);raios(sx,sy,24,360,1800,'rgba(255,255,235,.50)',4,.055);meioTom(0,0,W,620,24,'rgba(20,10,110,.28)',(x,y)=>Math.max(0,1-y/600)*.9);
 const R=rnd(12);for(let i=0;i<64;i++){const x=R()*1080,y=540+R()*1000,a=R()*6;g.save();g.translate(x,y);g.rotate(a);pt([[-15,-8],[15,-8],[15,8],[-15,8]],['#ff5f97','#ffe14a','#4fd676','#ffffff','#ff8a3a'][i%5],5);g.restore()}
 const ced=(x,y,e,a)=>{g.save();g.translate(x,y);g.rotate(a);g.scale(e,e);pt([[-62,-84],[62,-84],[62,84],[-62,84]],'#fffdf5',9);for(const[Y,l]of[[-52,38],[-22,20],[8,30]]){pt([[-40,Y-7],[-40+l*2,Y-7],[-40+l*2,Y+7],[-40,Y+7]],'#9fb4dd')}pt([[-40,34],[-8,34],[-8,64],[-40,64]],'#fff',6);cv('M-46 38L-24 60L10 14',null,13,'#e8344a');g.restore()};
 ced(110,720,1.05,-.35);ced(985,640,.95,.3);ced(1000,1060,1.15,-.25);ced(70,1140,.85,.4);
 per('tiao_prefeito',545,556,1200,{b:'#fffbe0',bb:44});
 g.save();g.translate(0,-95);
 // palanque
 cv('M150 1480H930L880 2060H200Z','#ffb52e',13);cv('M150 1480H930L922 1560H158Z','#ffd976');cv('M150 1480H930L922 1560H158Z',null,13);g.save();g.font='250px AB';g.textAlign='center';g.lineJoin='round';g.lineWidth=46;g.strokeStyle=LN;g.strokeText('3º',540,1790);g.fillStyle='#fff';g.fillText('3º',540,1790);g.restore();
 // mãos da plateia
 for(const[x,y,c,a,p]of[[80,1690,'#ff8a3a',-.12,'#8a5236'],[250,1805,'#7a4be0',.08,'#ffd9b0'],[840,1805,'#2fae62',-.06,'#c98a5e'],[1005,1690,'#ff5f97',.12,'#ffd9b0']]){g.save();g.translate(x,y);g.rotate(a);for(const[l,k]of[[112,LN],[86,c]])cv('M0 60V480',null,l,k);for(const[l,k]of[[56,LN],[34,p]])cv('M-36 0V-62M0 -6V-84M36 0V-62M-44 20L-78 -14',null,l,k);bola(0,16,62,LN);bola(0,16,51,p);for(const X of[-36,0,36])cv(`M${X} 0V${X?-62:-84}`,null,34,p);g.restore()}
 g.restore();
 txt('3º LUGAR PRA',330,118,'#ffffff');txt('PREFEITO?',510,190,'#ffd21f')};
"""
POSES = {"sorveteria_3d": ("heroina_susto", "camela_gula"), "macaco_tiao": ("tiao_prefeito",)}
NOME = sys.argv[2]
im = {n: "data:image/png;base64," + base64.b64encode((D / f"{n}.png").read_bytes()).decode() for n in POSES[NOME]}
f = base64.b64encode((R / "assets/fontes/ArchivoBlack-Regular.ttf").read_bytes()).decode()
with sync_playwright() as pw:
    b = pw.chromium.launch(); g = b.new_page(); g.set_content(f"<style>@font-face{{font-family:AB;src:url(data:font/ttf;base64,{f})}}</style><script>{JS}</script>")
    Image.open(io.BytesIO(base64.b64decode(g.evaluate("([n,i])=>thumb(n,i)", [NOME, im]).split(",")[1]))).convert("RGB").save(R / "assets/batalha/thumbs" / f"{NOME}.jpg", quality=93)
    b.close()
