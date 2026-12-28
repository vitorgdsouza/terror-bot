"""Thumb da sorveteria no traço da identidade nova. python3 thumb_sorveteria.py pasta_recortes (heroina_susto, camela_gula)"""
import sys, base64, io
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
A = Path(__file__).resolve().parent; R = A.parents[2]; D = Path(sys.argv[1])
JS = (A / "arte.py").read_text().split('JS = r"""')[1].split('"""\nim = ')[0]
JS += r"""
function txt(t,y,tam,cor){g.save();g.font=`${tam}px AB`;while(g.measureText(t).width>940)g.font=`${--tam}px AB`;g.textAlign='center';g.lineJoin='round';g.lineWidth=tam*.26;g.strokeStyle=LN;g.strokeText(t,540,y+8);g.strokeText(t,540,y);g.fillStyle=cor;g.fillText(t,540,y);g.restore()}
window.thumb=async(im)=>{await document.fonts.load('40px AB');for(const k in im){const i=new Image;i.src=im[k];await i.decode();I[k]=i}const k=document.createElement('canvas');W=k.width=1080;H=k.height=1920;g=k.getContext('2d');g.imageSmoothingQuality='high';
 const sx=560,sy=760;g.fillStyle=rg(sx,sy,1250,'#fffbd0','#ffe05a','#ffa531','#ff6a2e','#e8344a');g.fillRect(0,0,W,H);raios(sx,sy,22,380,1700,'rgba(255,248,180,.60)',4,.055);bola(sx,sy,424,LN);bola(sx,sy,412,'#fff0a0');bola(sx,sy,360,'#fff9d6');
 cv('M-20 1290C180 1180 380 1190 560 1260C760 1170 960 1160 1100 1230V1940H-20Z','#f7b04a',12);cv('M-20 1520C240 1400 560 1450 1100 1400V1940H-20Z','#e08a30');
 for(const[x,y,e]of[[70,1330,1.25],[1010,1330,.9]]){g.save();g.translate(x,y);g.scale(e,e);for(const[l,c]of[[84,LN],[62,'#3fae5a']])cv('M0 60V-190M0 -30H-74V-100M0 -70H74V-140',null,l,c);cv('M-14 40V-190',null,9,'#8be28f');g.restore()}
 per('camela_gula',1012,515,1230,{b:'rgba(255,255,255,.9)',bb:22});
 cv('M380 1940C520 1700 800 1640 1110 1660V1940Z','#f7b04a',12);g.save();g.translate(112,-2);cv('M556 846C540 900 556 968 604 972C650 974 660 916 640 852Z','#ff7f9c',9);cv('M598 862C594 900 598 928 604 946',null,6,'#d44d72');gota(520,990,15,.1,'#c8f3ff');g.restore();
 per('heroina_susto',452,800,1420,{b:'#fffbe0',bb:36});
 for(const[x,y,r,a]of[[600,1730,30,0],[880,1650,26,0],[745,1740,20,0]])gota(x,y,r,a,x===745?'#fff2c8':'#ff8fbb');gota(70,900,26,-.9,'#9fe8ff');gota(140,790,20,-.5,'#9fe8ff');
 txt('SORVETERIA NO',330,118,'#ffffff');txt('DESERTO?',510,190,'#ffd21f');return k.toDataURL('image/png')}
"""
im = {n: "data:image/png;base64," + base64.b64encode((D / f"{n}.png").read_bytes()).decode() for n in ("heroina_susto", "camela_gula")}
f = base64.b64encode((R / "assets/fontes/ArchivoBlack-Regular.ttf").read_bytes()).decode()
with sync_playwright() as pw:
    b = pw.chromium.launch(); g = b.new_page(); g.set_content(f"<style>@font-face{{font-family:AB;src:url(data:font/ttf;base64,{f})}}</style><script>{JS}</script>")
    Image.open(io.BytesIO(base64.b64decode(g.evaluate("i=>thumb(i)", im).split(",")[1]))).convert("RGB").save(R / "assets/batalha/thumbs/sorveteria_3d.jpg", quality=93)
    b.close()
