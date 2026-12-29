"""Três quadros de cinema do "Rodo": cidade, Piscina e corredor. python3 cenas_noir.py pasta_recortes pasta_saida"""
import base64, io, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path(__file__).resolve().parent)); from noir import nevoa
D, O = Path(sys.argv[1]), Path(sys.argv[2]); O.mkdir(parents=True, exist_ok=True); W, H, BAR = 1920, 1080, 138
F = Path(__file__).resolve().parents[3] / "fontes"
JS = r"""
const k=document.createElement('canvas');k.width=1920;k.height=1080;const g=k.getContext('2d');const N1=x=>{const s=Math.sin(x*127.1+3.7)*43758.5453;return s-Math.floor(s)};
const LG=(x0,y0,x1,y1,...c)=>{const q=g.createLinearGradient(x0,y0,x1,y1);c.forEach((v,i)=>q.addColorStop(i/(c.length-1),v));return q},RG=(x,y,r,...c)=>{const q=g.createRadialGradient(x,y,0,x,y,r);c.forEach((v,i)=>q.addColorStop(i/(c.length-1),v));return q};
const sai=()=>{const u=k.toDataURL('image/png');g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.filter='none';g.clearRect(0,0,1920,1080);return u};
// torre gótica: corpo com recuos, pináculos, janelas em arco, contrafortes
function torre(x,w,h,cor,luz,s,base=1080){const y=base-h;g.fillStyle=cor;g.fillRect(x,y,w,h);const t=Math.floor(N1(s)*4);
 if(t===0){for(let i=0;i<3;i++){const q=w*(.5-.13*i),yy=y-h*.07*(i+1);g.fillRect(x+w/2-q/1,yy,q*2,h*.08)}g.beginPath();g.moveTo(x+w*.36,y-h*.20);g.lineTo(x+w/2,y-h*.46);g.lineTo(x+w*.64,y-h*.20);g.fill()}
 else if(t===1){for(const p of[0,.27,.55,.82]){g.beginPath();g.moveTo(x+w*p,y+2);g.lineTo(x+w*(p+.09),y-h*(.12+.08*N1(s+p*9)));g.lineTo(x+w*(p+.18),y+2);g.fill()}}
 else if(t===2){g.fillRect(x+w*.2,y-46,w*.34,50);g.beginPath();g.moveTo(x+w*.16,y-46);g.lineTo(x+w*.37,y-78);g.lineTo(x+w*.58,y-46);g.fill();g.fillRect(x+w*.22,y-10,5,12);g.fillRect(x+w*.5,y-10,5,12);g.fillRect(x+w*.80,y-120,4,122)}
 else{g.beginPath();g.moveTo(x,y+1);g.lineTo(x+w*.5,y-h*.14);g.lineTo(x+w,y+1);g.fill();g.fillRect(x+w*.485,y-h*.27,w*.03,h*.15);g.fillRect(x+w*.43,y-h*.235,w*.14,w*.025)}
 for(let i=0;i<=3;i++){g.fillRect(x-5+i*(w-0)/3-2,y+18,9,h)}
 const nx=Math.max(2,Math.floor(w/30)),ny=Math.floor(h/44);for(let i=0;i<nx;i++)for(let j=0;j<ny;j++){const r=N1(s*7+i*13+j*31),a=x+(i+.5)*w/nx-6,b=y+34+j*44;const on=r<luz;g.fillStyle=on?`rgba(255,${180+40*N1(r*99)|0},${90+40*N1(r*55)|0},${.35+.5*N1(r*77)})`:'rgba(0,0,0,.20)';g.beginPath();g.moveTo(a,b+20);g.lineTo(a,b+6);g.quadraticCurveTo(a+6,b-5,a+12,b+6);g.lineTo(a+12,b+20);g.fill();if(on){g.fillStyle=RG(a+6,b+8,34,'rgba(255,180,90,.22)','rgba(255,180,90,0)');g.fillRect(a-30,b-30,72,72)}}}
const camada=(n,s,hm,hv,cor,luz,wm=120,pula=[-1,-1])=>{let x=-40;for(let i=0;i<n;i++){const w=wm*(.6+N1(s+i)*.9);if(!(x+w>pula[0]&&x<pula[1]))torre(x,w,hm+hv*N1(s*3+i*5),cor,luz,s+i*17);x+=w+N1(s+i*2)*16-4}};
// letra de pixo: traço reto, alto e magro
const PX={O:[[[.1,.02],[.92,.0],[.88,.98],[.06,1],[.1,.02]]],R:[[[.1,1],[.12,.0],[.9,.05],[.86,.46],[.12,.52]],[[.40,.52],[.95,1.04]]],D:[[[.1,1],[.12,.0],[.66,.03],[.94,.30],[.90,.74],[.62,.98],[.1,1]]],T:[[[-.02,.03],[1.0,.0]],[[.50,.02],[.46,1.06]]]};
const pixo=(t,x,y,w,h,e,cor,esc=1)=>{g.lineCap='butt';g.lineJoin='miter';let q=x;[...t].forEach((c,i)=>{if(c===' '){q+=w*.62;return}for(const l of PX[c]){g.beginPath();l.forEach((p,j)=>{const X=q+p[0]*w,Y=y+p[1]*h+(N1(i*9+j)-.5)*h*.03;j?g.lineTo(X,Y):g.moveTo(X,Y)});g.lineWidth=e;g.strokeStyle=cor;g.stroke()}for(let d=0;d<3;d++){const X=q+w*(.12+.8*N1(i*7+d)),L=h*(.10+.42*N1(i*5+d*3));g.globalAlpha=.75;g.fillStyle=cor;g.fillRect(X,y+h*.96,e*.26,L);g.globalAlpha=1}q+=w*1.34})};
const EST={
 cidade_fundo(){g.fillStyle=LG(0,100,0,960,'#0b1016','#1c2831','#43525a','#6d6a5e');g.fillRect(0,0,1920,1080);g.fillStyle=RG(560,330,520,'rgba(196,216,222,.55)','rgba(150,180,192,.20)','rgba(120,150,165,0)');g.fillRect(0,0,1920,1080);g.filter='blur(7px)';g.fillStyle='rgba(222,232,232,.80)';g.beginPath();g.arc(560,330,66,0,7);g.fill();g.filter='blur(3px)';camada(24,11,330,250,'#3d4b53',.02,90);g.filter='none'},
 cidade_meio(){camada(18,41,320,330,'#26323a',.06,120,[1130,1640])},
 cidade_predio(){ // o prédio mais alto, com a frase
  const x=1150,w=430;g.fillStyle=LG(x,0,x+w,0,'#2a353c','#1a2228','#0e1317');g.fillRect(x,250,w,900);g.fillRect(x+36,206,w-72,60);g.fillRect(x+110,150,w-220,70);g.beginPath();g.moveTo(x+140,152);g.lineTo(x+w/2,-30);g.lineTo(x+w-140,152);g.fill();for(const p of[0,.085,.86,.945]){g.beginPath();g.moveTo(x+w*p,256);g.lineTo(x+w*(p+.028),168);g.lineTo(x+w*(p+.056),256);g.fill()}
  g.fillStyle='rgba(0,0,0,.28)';for(let i=0;i<7;i++)g.fillRect(x+8+i*68,470,8,700);for(let i=0;i<6;i++)for(let j=0;j<9;j++){const r=N1(i*13+j*7),a=x+30+i*68,b=520+j*62;g.fillStyle=r<.10?'rgba(255,190,100,.8)':'rgba(0,0,0,.38)';g.beginPath();g.moveTo(a,b+36);g.lineTo(a,b+10);g.quadraticCurveTo(a+14,b-8,a+28,b+10);g.lineTo(a+28,b+36);g.fill()}
  g.fillStyle='rgba(120,140,146,.16)';g.fillRect(x,262,w,190);g.fillStyle=RG(x+w*.42,360,300,'rgba(255,214,150,.42)','rgba(255,190,110,.10)','rgba(255,190,110,0)');g.fillRect(x-60,120,w+120,460);
  g.save();g.shadowColor='rgba(255,235,205,.55)';g.shadowBlur=20;pixo('O RODO T',x+24,298,40,112,10,'#f4efe2');g.restore()},
 cidade_frente(){camada(9,83,150,230,'#121a20',.09,210,[700,1700]);g.fillStyle='#121a20';g.fillRect(0,900,1920,200)},
 cidade_laje(){g.fillStyle=LG(0,800,0,1080,'#0b0f14','#05070a');g.beginPath();g.moveTo(0,806);g.lineTo(1010,846);g.lineTo(1090,1080);g.lineTo(0,1080);g.fill();g.fillStyle='#1a232a';g.beginPath();g.moveTo(0,796);g.lineTo(1006,838);g.lineTo(1010,850);g.lineTo(0,810);g.fill();
  // antena, caixa d'água, varal
  g.strokeStyle='#05070a';g.lineWidth=9;g.beginPath();g.moveTo(118,806);g.lineTo(118,380);g.stroke();g.lineWidth=5;for(const y of[400,440,484]){g.beginPath();g.moveTo(58,y);g.lineTo(178,y+6);g.stroke()}g.lineWidth=3;g.beginPath();g.moveTo(118,470);g.quadraticCurveTo(520,660,980,520);g.stroke();for(const[x,w,h]of[[300,64,92],[392,50,70]]){g.fillStyle='#070a0e';g.beginPath();const y=560+(x-300)*.22;g.moveTo(x,y);g.lineTo(x+w,y+9);g.lineTo(x+w-6,y+h);g.lineTo(x+4,y+h-4);g.fill()}g.lineWidth=8;g.beginPath();g.moveTo(980,846);g.lineTo(980,500);g.stroke();
  for(const[x,y,r]of[[560,960,230],[250,900,120]]){g.fillStyle='rgba(120,160,175,.16)';g.beginPath();g.ellipse(x,y,r,r*.10,0,0,7);g.fill()}},
 piscina_fundo(){g.fillStyle='#070b10';g.fillRect(0,0,1920,1080);g.fillStyle=LG(0,250,0,800,'#0d171d','#1a2f38','#142730');g.fillRect(0,250,1920,560);g.save();g.translate(960,560);g.lineCap='round';g.globalAlpha=.55;for(const[w,c]of[[70,'#0a0f16'],[44,null]])for(const[q,d]of[['#8e2446','M-700 130C-560 -190 -330 -230 -130 -50C50 110 280 100 460 -110'],['#a88428','M-640 190C-480 -50 -300 -110 -110 60C80 210 350 180 580 -70']]){g.lineWidth=w;g.strokeStyle=c||q;g.stroke(new Path2D(d))}g.font='230px AB';g.textAlign='center';g.transform(1,0,-.2,1,0,0);g.lineJoin='round';g.lineWidth=50;g.strokeStyle='#0a0f16';g.strokeText('RISCO',10,140);g.fillStyle='#c9c3b2';g.fillText('RISCO',10,140);g.restore();
  g.strokeStyle='rgba(0,0,0,.42)';g.lineWidth=4;for(let x=0;x<1920;x+=64){g.beginPath();g.moveTo(x,250);g.lineTo(x,810);g.stroke()}for(let y=250;y<810;y+=64){g.beginPath();g.moveTo(0,y);g.lineTo(1920,y);g.stroke()}for(let i=0;i<40;i++){const x=Math.floor(N1(i)*30)*64+2,y=250+Math.floor(N1(i+50)*8)*64+2;g.fillStyle=`rgba(0,0,0,${.25+.35*N1(i+9)})`;g.fillRect(x,y,60,60)}for(let i=0;i<26;i++){g.fillStyle='rgba(0,0,0,.30)';g.fillRect(N1(i+70)*1920,250,3+N1(i)*7,120+N1(i+3)*340)}
  g.fillStyle='#39474d';g.fillRect(0,234,1920,20);
  for(let i=0;i<34;i++){const x=i*60+N1(i)*30,y=208+N1(i*3)*24;g.fillStyle='#030507';g.beginPath();g.arc(x,y-44,23,0,7);g.fill();g.beginPath();g.ellipse(x,y+26,42,56,0,0,7);g.fill();if(N1(i*7)>.80){g.fillStyle=RG(x+22,y-14,70,'rgba(255,240,205,.95)','rgba(255,225,170,.20)','rgba(255,225,170,0)');g.fillRect(x-50,y-90,150,150)}}
  g.fillStyle=LG(0,810,0,1080,'#142832','#2b4c58','#0c151b');g.fillRect(0,810,1920,270);g.strokeStyle='rgba(0,0,0,.34)';for(let i=-30;i<=30;i++){g.beginPath();g.moveTo(960+i*64,810);g.lineTo(960+i*190,1080);g.stroke()}for(const y of[832,864,908,970,1050]){g.beginPath();g.moveTo(0,y);g.lineTo(1920,y);g.stroke()}g.fillStyle='rgba(200,230,235,.12)';for(const[x,y,r]of[[960,900,520],[1400,980,300],[420,960,260]]){g.beginPath();g.ellipse(x,y,r,r*.09,0,0,7);g.fill()}},
 piscina_luz(){for(const[x,w,a]of[[960,520,.36],[330,260,.10],[1590,260,.10]]){g.fillStyle=LG(0,60,0,900,`rgba(255,226,176,${a})`,`rgba(255,210,150,${a*.35})`,'rgba(255,210,150,0)');g.beginPath();g.moveTo(x-26,60);g.lineTo(x+26,60);g.lineTo(x+w,1000);g.lineTo(x-w,1000);g.fill()}},
 piscina_lampada(){g.fillStyle='#030406';g.fillRect(957,0,6,150);g.beginPath();g.moveTo(916,176);g.lineTo(940,138);g.lineTo(980,138);g.lineTo(1004,176);g.fill();g.fillStyle=RG(960,184,170,'rgba(255,246,220,1)','rgba(255,220,150,.35)','rgba(255,220,150,0)');g.fillRect(780,150,360,220)},
 corredor_fundo(){g.fillStyle='#05080b';g.fillRect(0,0,1920,1080);const P=[700,520],q=(a,b,c,d,f)=>{g.fillStyle=f;g.beginPath();g.moveTo(...a);g.lineTo(...b);g.lineTo(...c);g.lineTo(...d);g.fill()};q([0,0],[1920,0],[790,440],[620,440],'#070b0f');q([0,1080],[1920,1080],[790,640],[620,640],LG(0,640,0,1080,'#101a20','#1c2c34'));q([0,0],[620,440],[620,640],[0,1080],LG(0,0,620,0,'#080d11','#141f26'));q([1920,0],[790,440],[790,640],[1920,1080],LG(790,0,1920,0,'#1a262d','#0c1216'));g.fillStyle='#1a262c';g.fillRect(620,440,170,200);
  // armários à esquerda
  const L=(t,v)=>{const x=620-620*t;return[x,(440-440*t)+(200+880*t)*v]};for(const t of[.05,.12,.21,.33,.49,.72,1])for(const[v0,v1]of[[.18,.58],[.58,.98]]){const t0=t*.72,a=L(t0,v0),b=L(t,v0),c=L(t,v1),d=L(t0,v1);q(a,b,c,d,'#0f1a20');g.strokeStyle='#04070a';g.lineWidth=2+5*t;g.stroke()}
  // janelas góticas à direita, com a cidade
  const R=(t,v)=>{const x=790+1130*t;return[x,(440-440*t)+(200+880*t)*v]};for(const[t0,t1]of[[.015,.05],[.075,.135],[.18,.30],[.38,.66]]){const p=[R(t0,.74),R(t0,.26),R((t0+t1)/2,.07),R(t1,.26),R(t1,.74)];g.save();g.beginPath();p.forEach((a,i)=>i?g.lineTo(...a):g.moveTo(...a));g.closePath();g.fillStyle=LG(0,p[2][1],0,p[4][1],'#5e7680','#a7b9bb','#8d8a78');g.fill();g.clip();if(t0>.3){g.globalAlpha=.92;const x=p[0][0],w=p[4][0]-x;g.fillStyle='#61757c';for(let i=0;i<9;i++){const h=60+150*N1(i+5);g.fillRect(x+i*w/8-10,p[0][1]-h,w/9,h+90)}g.fillStyle='#33444c';const bx=x+w*.34,bw=w*.40,by=p[2][1]+150;g.fillRect(bx,by,bw,900);g.beginPath();g.moveTo(bx+bw*.3,by+2);g.lineTo(bx+bw/2,by-120);g.lineTo(bx+bw*.7,by+2);g.fill();pixo('O RODO T',bx+8,by+22,bw*.094,42,4,'#f4efe2')}g.restore();g.strokeStyle='#070c10';g.lineWidth=4+18*t1;g.beginPath();p.forEach((a,i)=>i?g.lineTo(...a):g.moveTo(...a));g.closePath();g.stroke();g.lineWidth=3+9*t1;const m=R((t0+t1)/2,.07),n=R((t0+t1)/2,.74);g.beginPath();g.moveTo(...m);g.lineTo(...n);g.moveTo(...R(t0,.44));g.lineTo(...R(t1,.44));g.stroke()}
  // reflexo das janelas no chão molhado
  g.globalAlpha=.42;for(const[a,b,c,d]of[[[830,700],[935,740],[640,850],[520,790]],[[1010,770],[1230,860],[760,1080],[430,1000]]])q(a,b,c,d,LG(a[0],a[1],d[0],d[1],'#a9bcbf','#3a4d56'));g.globalAlpha=1},
 corredor_luz(){for(const[a,b,c,d,o]of[[[1220,250],[1530,130],[900,1080],[330,1010],.17],[[994,360],[1128,310],[700,900],[470,840],.13]]){g.fillStyle=LG(a[0],a[1],d[0],d[1],`rgba(190,215,220,${o*1.5})`,`rgba(170,200,208,${o*.3})`);g.beginPath();g.moveTo(...a);g.lineTo(...b);g.lineTo(...c);g.lineTo(...d);g.fill()}},
};
const pinta=n=>{EST[n]();return sai()};
"""
def ler(u): return np.asarray(Image.open(io.BytesIO(base64.b64decode(u.split(",")[1]))).convert("RGBA")).astype(np.float32) / 255
class Tela:
    def __init__(s, base): s.a = base[..., :3].copy()
    def por(s, im, op=1.0): f = im[..., 3:] * op; s.a = s.a * (1 - f) + im[..., :3] * f
    def soma(s, im, op=1.0): s.a = 1 - (1 - s.a) * (1 - im[..., :3] * im[..., 3:] * op)
    def nevoa(s, seed, cor, forca, y0, y1, pot=1.6):  # neblina que mora entre as camadas
        n = nevoa(H, W, seed) ** pot; y = np.arange(H)[:, None]; m = np.clip((y - y0) / (y1 - y0), 0, 1); f = (n * m * forca)[..., None]; s.a = s.a * (1 - f) + np.array(cor, np.float32) * f
    def pers(s, nome, x, y, h, esc=1.0, sat=.72, cor=(1, 1, 1), some=0.0, cn=(.30, .37, .41), borra=0, espelha=False, reflexo=0):
        im = Image.open(D / f"{nome}_noir.png"); k = h / im.height; im = im.resize((int(im.width * k), int(h)), Image.LANCZOS)
        if espelha: im = im.transpose(Image.FLIP_LEFT_RIGHT)
        if borra: im = im.filter(ImageFilter.GaussianBlur(borra))
        T = Image.new("RGBA", (W, H)); T.paste(im, (int(x - im.width / 2), int(y - h))); t = np.asarray(T).astype(np.float32) / 255; c = t[..., :3]; L = c.mean(2, keepdims=True); c = (L + (c - L) * sat) * esc * np.array(cor, np.float32)
        yy = np.arange(H)[:, None]; m = np.clip((yy - (y - h * some)) / max(1, h * some), 0, 1)[..., None] ** 1.3 if some else 0
        if reflexo:
            R = Image.new("RGBA", (W, H)); R.paste(im.transpose(Image.FLIP_TOP_BOTTOM).filter(ImageFilter.GaussianBlur(5)), (int(x - im.width / 2), int(y - 8))); r = np.asarray(R).astype(np.float32) / 255; r[..., 3] *= reflexo * np.clip(1 - (yy - y) / (h * .45), 0, 1); r[..., :3] *= esc * .8; s.por(r)
        c = c * (1 - .85 * m) + np.array(cn, np.float32) * .85 * m if some else c; s.por(np.dstack([c, t[..., 3]]))
    def chuva(s, seed, n=900, ang=.16, op=.20, tam=(26, 90)):
        r = np.random.default_rng(seed); from PIL import ImageDraw; im = Image.new("L", (W, H)); d = ImageDraw.Draw(im)
        for _ in range(n): x, y, l = r.uniform(-100, W + 100), r.uniform(-60, H), r.uniform(*tam); d.line((x, y, x - l * ang, y + l), fill=int(r.uniform(50, 230)), width=1 if l < 60 else 2)
        m = np.asarray(im.filter(ImageFilter.GaussianBlur(.7))).astype(np.float32)[..., None] / 255 * op; s.a = 1 - (1 - s.a) * (1 - m * np.array([.80, .92, 1.0]))
    def fim(s, nome, seed=5, gam=1.0):
        g = np.asarray(Image.fromarray((np.clip(s.a, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(26))).astype(np.float32) / 255; a = 1 - (1 - s.a) * (1 - np.clip(g - .32, 0, 1) * .55)
        y, x = np.mgrid[0:H, 0:W]; v = 1 - .62 * np.clip(((x - W / 2) / (W * .62)) ** 2 + ((y - H / 2) / (H * .66)) ** 2, 0, 1) ** 1.2; a = a * v[..., None]
        L = a.mean(2, keepdims=True); a = a + np.array([-.012, .004, .016]) * (1 - L) + np.array([.022, .008, -.016]) * L
        a = np.clip(a, 0, 1) ** gam + np.random.default_rng(seed).normal(0, .016, (H, W, 1)); a[:BAR] = 0; a[-BAR:] = 0
        Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).save(O / f"{nome}.jpg", quality=93); print(nome)
with sync_playwright() as pw:
    b = pw.chromium.launch(); p = b.new_page(); p.set_content(f"<style>@font-face{{font-family:AB;src:url(data:font/ttf;base64,{base64.b64encode((F / 'ArchivoBlack-Regular.ttf').read_bytes()).decode()})}}</style><p style='font-family:AB'>RISCO</p>"); p.evaluate("()=>document.fonts.load('100px AB','RISCO')"); p.add_script_tag(content=JS)
    C = {n: ler(p.evaluate("n=>pinta(n)", n)) for n in ("cidade_fundo", "cidade_meio", "cidade_predio", "cidade_frente", "cidade_laje", "piscina_fundo", "piscina_luz", "piscina_lampada", "corredor_fundo", "corredor_luz")}; b.close()
fr = (.33, .41, .45)
t = Tela(C["cidade_fundo"]); t.nevoa(1, (.44, .50, .52), .80, 380, 860); t.por(C["cidade_meio"]); t.nevoa(2, fr, .85, 420, 900); t.por(C["cidade_predio"]); t.nevoa(3, (.36, .43, .46), .95, 470, 860); t.por(C["cidade_frente"]); t.nevoa(4, (.24, .31, .35), .90, 620, 980)
t.chuva(1, 700, op=.14, tam=(14, 40)); t.por(C["cidade_laje"]); t.pers("c_voce_costas", 640, 905, 470, .80, .62, reflexo=.35, some=.10, cn=(.12, .16, .19)); t.nevoa(6, (.30, .38, .42), .42, 780, 1000, 2.2); t.chuva(2, 900, op=.26); t.fim("cena_1_cidade")
t = Tela(C["piscina_fundo"]); t.a *= .92; t.nevoa(11, (.22, .30, .33), .70, 300, 800); t.pers("r_gancho", 1330, 850, 640, .26, .55, some=.55, cn=(.13, .19, .22), borra=1.2); t.nevoa(12, (.20, .28, .31), .60, 420, 820)
t.pers("r_muralha", 585, 900, 575, .72, .66, some=.22, cn=(.15, .21, .24), reflexo=.25); t.pers("r_rei", 985, 905, 640, 1.0, .74, some=.16, cn=(.18, .24, .27), reflexo=.35); t.soma(C["piscina_luz"], .85); t.por(C["piscina_lampada"]); t.nevoa(13, (.34, .42, .44), .55, 700, 980, 1.8)
t.pers("c_voce_luta", 1610, 1075, 640, .34, .5, borra=2.2); t.fim("cena_2_piscina")
t = Tela(C["corredor_fundo"]); t.nevoa(21, (.26, .34, .38), .55, 300, 760); t.pers("c_rodo", 800, 925, 520, .86, .62, some=.08, cn=(.12, .17, .20), reflexo=.40); t.soma(C["corredor_luz"], .9); t.nevoa(22, (.34, .43, .47), .50, 560, 1000, 2.0); t.fim("cena_3_corredor")
