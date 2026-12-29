"""Ficha do elenco: python3 ficha.py pasta_dos_recortes"""
import sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
D=sys.argv[1];A=Path(__file__).resolve().parent;F=str(A.parents[2]/'fontes')+'/';f=lambda n,t:ImageFont.truetype(F+n,t)
S=Image.new('RGB',(1920,2000),'#ffeed6');d=ImageDraw.Draw(S)
d.text((960,62),'RODO: O ELENCO',font=f('ArchivoBlack-Regular.ttf',72),fill='#1b1026',anchor='mm')
L=[[('r_voce','VOCÊ','aprendeu a defender o que é seu',640,'#20b5a6'),('r_rodo','O PAI (RODO)','o faxineiro que ninguém conhece',640,'#4f8fe0'),('r_risco','TIO RISCO','o pixador',640,'#ffcf2e')],[('r_rei','O REI','nunca perdeu',430,'#f7bd2f'),('r_muralha','MURALHA','chora por tudo',590,'#4fc47f'),('r_gongo','GONGO','sua melhor amiga',450,'#ff5f8f'),('r_balde','BALDE','narra as lutas',450,'#4fa8e8')]]
for r,linha in enumerate(L):
    y=930+r*935;k=.47;x0=0
    for n,a,b,w,c in linha:
        x=x0+w//2;im=Image.open(f'{D}/{n}.png');im=im.resize((int(im.width*k),int(im.height*k)),Image.LANCZOS)
        d.rounded_rectangle((x0+14,y-795,x0+w-14,y+100),36,fill=tuple(int(p*.32+v*.68) for p,v in zip(bytes.fromhex(c[1:]),(255,238,214))));d.ellipse((x-180,y-32,x+180,y+12),fill='#cdb8a6')
        S.paste(im,(x-im.width//2,y-im.height),im);d.text((x,y+38),a,font=f('ArchivoBlack-Regular.ttf',40),fill='#1b1026',anchor='mm');d.text((x,y+78),b,font=f('Poppins-Bold.ttf',23),fill='#5a4660',anchor='mm');x0+=w
S.save(A/'ficha_rodo.png')
