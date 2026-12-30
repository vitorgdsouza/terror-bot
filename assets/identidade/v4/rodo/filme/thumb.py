"""Thumb do filme Rodo. python3 thumb.py peças_da_thumb saida.jpg"""
import base64, json, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
T = Path(sys.argv[1]); R = Path(__file__).resolve().parents[5]; u = lambda p, m: f"data:{m};base64," + base64.b64encode(p.read_bytes()).decode()
M = {k: json.loads((T / f"{k}.json").read_text()) for k in ("th_m", "th_v")}; I = {k: u(T / f"{k}_00.png", "image/png") for k in M}
JS = r"""async([M,I])=>{await document.fonts.load('100px AB');const c=document.querySelector('canvas'),g=c.getContext('2d'),W=1920,H=1080;const im={};for(const k in I){im[k]=new Image();im[k].src=I[k];await im[k].decode()}
const R=(x,y,r,...s)=>{const q=g.createRadialGradient(x,y,0,x,y,r);s.forEach((v,i)=>q.addColorStop(i/(s.length-1),v));return q},rn=x=>{const s=Math.sin(x*127.1+3.7)*43758.5453;return s-Math.floor(s)};
g.fillStyle='#050b10';g.fillRect(0,0,W,H);g.fillStyle=R(1290,300,1250,'#c98a35','#5f4a34','#17303a','#060d12');g.fillRect(0,0,W,H);
g.strokeStyle='rgba(0,0,0,.30)';g.lineWidth=5;for(let x=0;x<W;x+=120){g.beginPath();g.moveTo(x,0);g.lineTo(x,H);g.stroke()}for(let y=0;y<H;y+=120){g.beginPath();g.moveTo(0,y);g.lineTo(W,y);g.stroke()}
g.save();g.translate(1290,330);for(let i=0;i<34;i++){const a=i/34*6.283+rn(i)*.1,w=.012+rn(i+9)*.03;g.fillStyle='rgba(255,206,130,.10)';g.beginPath();g.moveTo(0,0);g.lineTo(Math.cos(a-w)*2200,Math.sin(a-w)*2200);g.lineTo(Math.cos(a+w)*2200,Math.sin(a+w)*2200);g.fill()}g.restore();
const put=(k,x,y,s,cor,e,bl,br=1.10)=>{const m=M[k],w=m.w*s,h=m.h*s,X=x+m.x*s,Y=y+m.y*s;const d=document.createElement('canvas');d.width=W;d.height=H;const q=d.getContext('2d');q.drawImage(im[k],X,Y,w,h);q.globalCompositeOperation='source-in';q.fillStyle=cor;q.fillRect(0,0,W,H);g.save();g.shadowColor=cor;g.shadowBlur=bl;for(let i=0;i<28;i++){const a=i/28*6.283;g.drawImage(d,Math.cos(a)*e,Math.sin(a)*e);if(i===0)g.shadowBlur=0}g.restore();g.filter=`brightness(${br}) saturate(1.22) contrast(1.04)`;g.drawImage(im[k],X,Y,w,h);g.filter='none'};
put('th_m',...CFG_M,'#ffd48a',5,60);g.save();g.globalCompositeOperation='lighter';for(const[x,y]of[[1152,424],[1297,424]]){g.fillStyle=R(x,y,95,'rgba(255,40,30,.85)','rgba(255,20,20,.25)','rgba(255,0,0,0)');g.fillRect(x-95,y-95,190,190)}g.restore();
g.fillStyle=(()=>{const q=g.createLinearGradient(0,620,0,H);q.addColorStop(0,'rgba(4,10,14,0)');q.addColorStop(1,'rgba(4,10,14,.75)');return q})();g.fillRect(0,600,W,480);
put('th_v',...CFG_V,'#ffffff',9,40,1.0);
const txt=(t,x,y,z,c1,c2,b)=>{g.save();g.translate(x,y);g.rotate(-.05);g.font=`${z}px AB`;g.lineJoin='round';g.lineWidth=z*.36;g.strokeStyle=b;g.shadowColor='rgba(0,0,0,.7)';g.shadowBlur=30;g.strokeText(t,0,0);g.shadowBlur=0;g.lineWidth=z*.20;g.strokeStyle='#0c0a10';g.strokeText(t,0,0);const q=g.createLinearGradient(0,-z*.75,0,0);q.addColorStop(0,c1);q.addColorStop(1,c2);g.fillStyle=q;g.fillText(t,0,0);g.restore()};
txt('NÃO',60,205,170,'#ffffff','#ffe9d2','#c4142c');txt('CAIA',60,385,200,'#fff2a0','#ffb51e','#c4142c');
return c.toDataURL('image/jpeg',.95)}"""
JS = JS.replace("...CFG_M", sys.argv[3] if len(sys.argv) > 3 else "105,-188,1.3").replace("...CFG_V", sys.argv[4] if len(sys.argv) > 4 else "-440,250,1.0")
with sync_playwright() as pw:
    b = pw.chromium.launch(); g = b.new_page(); g.set_content(f"<style>@font-face{{font-family:AB;src:url({u(R / 'assets/fontes/ArchivoBlack-Regular.ttf', 'font/ttf')})}}</style><canvas width=1920 height=1080></canvas>")
    Path(sys.argv[2]).write_bytes(base64.b64decode(g.evaluate(JS, [M, I]).split(",")[1])); b.close()
