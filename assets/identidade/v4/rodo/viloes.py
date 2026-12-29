"""Escada do medo: python3 vilaos.py pasta_dos_recortes"""
import sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageFilter
D=sys.argv[1];A=Path(__file__).resolve().parent;F=str(A.parents[2]/'fontes')+'/';f=lambda n,t:ImageFont.truetype(F+n,t)
S=Image.new('RGB',(1920,2240),'#120e1a');d=ImageDraw.Draw(S)
d.text((960,70),'QUEM MANDA EM QUEM',font=f('ArchivoBlack-Regular.ttf',74),fill='#ffeed6',anchor='mm')
C=[('muralha','MURALHA','a força','#a8434f'),('rei','O REI','o predador','#c08a24'),('gancho','GANCHO','quem manda','#5d3a86')]
for r,(pre,tit) in enumerate((('r','NO RINGUE'),('d','NO DIA A DIA'))):
    y=1120+r*1060
    d.text((960,y-960),tit,font=f('Poppins-Bold.ttf',38),fill='#cbbfd8',anchor='mm')
    for i,(n,a,b,c) in enumerate(C):
        x=320+i*640;d.rounded_rectangle((x-306,y-920,x+306,y+90),36,fill=c);d.ellipse((x-230,y-70,x+230,y-22),fill='#2a2036')
        im=Image.open(f'{D}/{pre}_{n}.png');k=.505;im=im.resize((int(im.width*k),int(im.height*k)),Image.LANCZOS);S.paste(im,(x-im.width//2,y-42-im.height),im)
        d.text((x,y+14),a,font=f('ArchivoBlack-Regular.ttf',44),fill='#ffeed6',anchor='mm');d.text((x,y+58),b,font=f('Poppins-Bold.ttf',28),fill='#ffeed6',anchor='mm')
S.save(A/'viloes_rodo.png')
