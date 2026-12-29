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
// Touros vs pato: poeira de pôr do sol, a manada bufando atrás e o Bené enorme na frente
CENA.touros_pato=()=>{const sx=540,sy=1050;g.fillStyle=rg(sx,sy,1350,'#fff3b0','#ffc44a','#ff7a35','#d8303f','#5c1448');g.fillRect(0,0,W,H);raios(sx,sy,24,380,1900,'rgba(255,244,170,.55)',4,.055);bola(sx,870,330,'#fff3b8');
 cv('M-20 1180C260 1130 760 1130 1100 1180V1940H-20Z','#b5482f',12);
 // manada ao longe: só cabeças e chifres
 for(let f=0;f<2;f++)for(let i=0;i<9;i++){const x=-30+i*140+f*70,y=1075+f*75,e=.75+f*.3;g.save();g.translate(x,y);g.scale(e,e);cv('M-44 -30Q-86 -44 -84 -92M44 -30Q86 -44 84 -92',null,30);cv('M-44 -30Q-86 -44 -84 -92M44 -30Q86 -44 84 -92',null,13,'#ffe9c2');cv('M-58 60V-34H58V60Z','#3a2430',10);for(const k of[-1,1]){bola(k*26,-4,13,'#ffdf5a');bola(k*24,0,6,LN);cv(`M${k*44} -24L${k*10} -10`,null,10)}g.restore()}
 const po=(x,y,e,c1,c2)=>nuvem(x,y,e,c1,c2);
 per('touro_e',118,575,960,{b:'#ffd27a',bb:24});per('touro_e',972,590,960,{b:'#ffd27a',bb:24,v:1});
 // bufada
 for(const[x,y,a]of[[420,905,.55],[500,880,.1],[655,920,2.6],[585,895,3.0]].slice(0,0)){g.save();g.translate(x,y);g.rotate(a);for(const[d,r]of[[26,17],[62,24],[104,32]]){bola(d,0,r+6,LN)}for(const[d,r]of[[26,17],[62,24],[104,32]])bola(d,0,r,'#fff6ea');g.restore()}
 po(130,1700,1.25,'#ffd08a','#e8904a');po(960,1720,1.3,'#ffd08a','#e8904a');
 // capa vermelha ao vento, atrás do pato
 cv('M520 1235C380 1180 270 1290 150 1215C110 1190 70 1200 40 1180C60 1290 20 1350 70 1420C40 1500 90 1540 70 1610C180 1570 250 1650 360 1600C430 1570 500 1600 560 1560Z','#e8263a',13);cv('M480 1290C360 1270 260 1370 110 1310M500 1400C390 1370 280 1480 120 1430M510 1500C420 1470 300 1580 130 1530',null,10,'#a3121d');
 per('pato_heroi',590,905,930,{b:'#fffbe0',bb:46});po(540,1840,1.5,'#ffe0a8','#f0a258');
 for(const[x,y,r,s]of[[60,1560,24,1],[1020,1500,28,2],[330,1720,20,3],[820,1740,24,4]])pedra(x,y,r,s,'#e08a5a','#8a3a2c');
 txt('30 MIL TOUROS',325,118,'#ffffff');txt('VS 1 PATO',515,176,'#ffd21f')};
// Banho na Antártida: ela congelando na banheira, chuveiro virou gelo e o pinguim levando as pedras
CENA.banho_antartida_3d=()=>{const sx=540,sy=950;g.fillStyle=rg(sx,sy,1300,'#ffffff','#c8f4ff','#5cc8f5','#1f7fe0','#1a3fa8');g.fillRect(0,0,W,H);raios(sx,sy,24,380,1900,'rgba(255,255,255,.55)',4,.055);
 for(const[x,w,h]of[[90,520,420],[1000,560,480]])gelo(x,1310,w,h);cv('M-20 1300C260 1250 760 1250 1100 1300V1940H-20Z','#f4fcff',12);cv('M-20 1560C300 1490 700 1530 1100 1480V1940H-20Z','#bfe8fa');
 {const R=rnd(6);for(let i=0;i<70;i++)bola(R()*1080,540+R()*1100,4+R()*9,'#ffffff')}
 // chuveiro congelado
 cv('M930 1420V640H690',null,62);cv('M930 1420V640H690',null,38,'#9aa7bd');cv('M922 1400V650H700',null,9,'#dfe8f5');cv('M600 640H780L820 722H560Z','#c3cede',12);for(const[x,l]of[[580,120],[622,190],[664,150],[706,230],[748,140],[790,100]]){cv(`M${x-19} 722H${x+19}L${x} ${722+l}Z`,'#f2fdff',9);cv(`M${x-7} 734L${x-3} ${722+l*.55}`,null,6,'#ffffff')}
 // ela
 g.save();g.beginPath();g.rect(0,0,W,1450);g.clip();per('heroina_frio',430,690,1490,{b:'#fffbe0',bb:44});g.restore();
 // banheira de barril e água com espuma
 const y0=1400;cv(`M90 ${y0}H780L735 1800C600 1850 270 1850 135 1800Z`,'#c9793a',14);for(const x of[210,325,435,545,660])cv(`M${x} ${y0+30}L${435+(x-435)*.87} 1815`,null,8,'#7a3f22');for(const[y,w]of[[1500,332],[1700,312]]){cv(`M${435-w} ${y}Q435 ${y+44} ${435+w} ${y}`,null,48);cv(`M${435-w} ${y}Q435 ${y+44} ${435+w} ${y}`,null,26,'#7f8aa3')}
 g.beginPath();g.ellipse(435,y0,352,58,0,0,7);g.fillStyle=LN;g.fill();const bo=[[120,1385,48],[195,1362,58],[285,1395,56],[375,1410,60],[470,1412,60],[560,1398,58],[650,1366,60],[735,1388,48]];for(const[x,y,r]of bo)bola(x,y,r+8,LN);for(const[x,y,r]of bo)bola(x,y,r,'#ffffff');for(const[x,y,r]of bo)bola(x+r*.2,y+r*.28,r*.62,'#d8f1fb');for(const[x,y,r]of bo)bola(x-r*.15,y-r*.1,r*.62,'#ffffff');
 // tremida
 for(const[x,s]of[[78,-1],[770,1]])for(let i=0;i<3;i++)cv(`M${x+s*i*30} ${860+i*20}q${s*20} 26 0 52q${-s*20} 26 0 52`,null,10,'#1f6fd0');
 // pedras e o ladrão
 for(const[x,y,r,s]of[[90,1800,56,3],[205,1840,50,4],[330,1862,48,6],[455,1868,46,7]])pedra(x,y,r,s,'#a9b2c4','#69738a');
 per('pinguim_pedra',850,1190,620,{b:'#ffffff',bb:26,v:1});
 txt('BANHO QUENTE NA',330,118,'#ffffff');txt('ANTÁRTIDA?',510,176,'#ffd21f')};
"""
POSES = {"sorveteria_3d": ("heroina_susto", "camela_gula"), "macaco_tiao": ("tiao_prefeito",), "touros_pato": ("touro_e", "pato_heroi"), "banho_antartida_3d": ("heroina_frio", "pinguim_pedra")}
NOME = sys.argv[2]
im = {n: "data:image/png;base64," + base64.b64encode((D / f"{n}.png").read_bytes()).decode() for n in POSES[NOME]}
f = base64.b64encode((R / "assets/fontes/ArchivoBlack-Regular.ttf").read_bytes()).decode()
with sync_playwright() as pw:
    b = pw.chromium.launch(); g = b.new_page(); g.set_content(f"<style>@font-face{{font-family:AB;src:url(data:font/ttf;base64,{f})}}</style><script>{JS}</script>")
    Image.open(io.BytesIO(base64.b64decode(g.evaluate("([n,i])=>thumb(n,i)", [NOME, im]).split(",")[1]))).convert("RGB").save(R / "assets/batalha/thumbs" / f"{NOME}.jpg", quality=93)
    b.close()
