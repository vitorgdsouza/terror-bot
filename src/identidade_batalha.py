"""Logo e banner do E Se Fosse Real? no estilo Batalha Impossível (22/12/2026). Mascote: a Jurema.
    python -m src.identidade_batalha   -> assets/identidade/esfr_logo_v3.png (800x800) e esfr_banner_v3.jpg (2560x1440)
No banner, o celular mostra só a faixa central de 1546x423: tudo que importa fica nela."""
import base64
import json

from .batalha import Palco, preparar
from .util import RAIZ

LOGO = r"""() => {
 const v=new Malha();v.cx(0,-50,0,.1,.1,.1,'#ffffff');CEN={th:{ceu:'#4a1fb8',ceuB:'#8f4dff',luz:'#fff6e6'},m:v.fim()};
 const cam={e:[.35,1.66,4.1],c:[.03,1.63,.32],fov:28,raio:9,sol:[-.42,.62,.66]};
 mundo(1.0,cam,[{m:HER,lista:[[0,0,0,-.06,1,0,0,0]],pm:pose(HER,'brava',1.0),vel:0}]);
 g.setTransform(1,0,0,1,0,0);g.drawImage(tela,0,0);
 const p=naTela(cam,[.0,2.0,.8]);txt('?',p[0],p[1]-4,185,AM,{rot:-.06});
 return saida.toDataURL('image/png')}"""

BANNER = r"""() => {
 const ie=INI.esp,L=horda.map(i=>[i[0],0,i[2]-ie*2.3,i[3]*.6,i[4],i[5],.6,i[7]]);
 const cam={e:[0,1.62,9.6],c:[0,1.74,0],fov:40,raio:46,sol:[-.4,.72,.6],sombra:[0,0,-4]},T=1.0;
 const pt=pose(INI,'',T,{boca:.4,palp:-.3}),px=pose(INI,'',T,{boca:.42,palp:-.35,cab:[.02,.1,0]});
 const al=[[3.75,0,.7,-.35,.95],[4.7,0,1.2,-.4,1],[4.5,0,-.6,-.35,.9],[5.7,0,.3,-.45,.95],[3.3,0,-1.2,-.3,.88],[5.4,0,-2,-.35,.9],[6.6,0,-.8,-.5,.92]].map((a,q)=>[...a,q,0,0]);
 const tr=[[-3.0,0,.9,.38,.335],[-4.3,0,.2,.4,.36],[-5.5,0,.9,.5,.35],[-3.9,0,-1.8,.3,.37],[-6.1,0,-1.4,.4,.38]].map((a,q)=>[...a,q,0,(q%3-1)*.08]);
 mundo(T,cam,[{m:INI,lod:INIL,mini:INIM,longeMini:ie*14,lista:L,pm:pt,vel:INI.passo,perto:ie*6},{m:INI,lista:tr,pm:px,vel:0},{m:HER,lista:[[2.62,0,1.6,-.28,1,0,0,0]],pm:pose(HER,'brava',T),vel:0},{m:ALI,lista:al,pm:pose(ALI,'',T,{palp:-.2}),vel:0}]);
 g.setTransform(1,0,0,1,0,0);g.drawImage(tela,0,0);
 txt('E SE FOSSE',W/2-20,612,142,BR);txt('REAL?',W/2-20,752,170,AM);placa('BATALHAS IMPOSSÍVEIS · VÍDEO NOVO TODO DIA',W/2-20,876,33,VM,BR);
 return saida.toDataURL('image/png')}"""


def _foto(js: str, tam: tuple) -> bytes:
    r = json.loads((RAIZ / "roteiros/esfr/esfr_100_trex_galinha.json").read_text(encoding="utf-8"))
    p = Palco(preparar(r), tam)
    d = p.pg.evaluate(js)
    p.fechar()
    return base64.b64decode(d.split(",", 1)[1])


def main():
    from io import BytesIO

    from PIL import Image
    d = RAIZ / "assets" / "identidade"
    d.mkdir(parents=True, exist_ok=True)
    Image.open(BytesIO(_foto(LOGO, (800, 800)))).convert("RGB").save(d / "esfr_logo_v3.png")
    Image.open(BytesIO(_foto(BANNER, (2560, 1440)))).convert("RGB").save(d / "esfr_banner_v3.jpg", quality=92)


if __name__ == "__main__":
    main()
