"""Ficha do elenco: python3 ficha.py pasta_dos_recortes [dia]"""
import sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
D=sys.argv[1];DIA='dia' in sys.argv;A=Path(__file__).resolve().parent;F=str(A.parents[2]/'fontes')+'/';f=lambda n,t:ImageFont.truetype(F+n,t)
S=Image.new('RGB',(1920,2000),'#ffeed6');d=ImageDraw.Draw(S)
d.text((960,62),'RODO: NO DIA A DIA' if DIA else 'RODO: O ELENCO',font=f('ArchivoBlack-Regular.ttf',72),fill='#1b1026',anchor='mm')
L=[[('r_voce','VOCÊ','defende o que é seu',480,'#20b5a6'),('r_rodo','O PAI (RODO)','o faxineiro que já foi lenda',480,'#4f8fe0'),('r_risco','TIO RISCO','o pixador',480,'#ffcf2e'),('r_gancho','GANCHO','quer vingança contra o Rodo',480,'#9a5fd0')],[('r_rei','O REI','parece mandar, mas obedece',430,'#f7bd2f'),('r_muralha','MURALHA','o guarda-costas do Rei',590,'#e0566a'),('r_gongo','GONGO','fica no seu canto do ringue',450,'#ff5f8f'),('r_balde','BALDE','narra as lutas',450,'#4fa8e8')]]
FR=dict(voce='desenha em tudo, em todo canto',rodo='em casa, sem o uniforme',risco='treinando na laje',gancho='diretor de esportes do campus',rei='o mais admirado do campus',muralha='segurança do Rei, nunca fala',gongo='sempre de bom humor',balde='Téo, o seu melhor amigo')
if DIA:L=[[('d'+n[1:],a,FR[n[2:]],w,c) for n,a,b,w,c in l] for l in L]
for r,linha in enumerate(L):
    y=930+r*935;k=.45;x0=0
    for n,a,b,w,c in linha:
        x=x0+w//2;im=Image.open(f'{D}/{n}.png');im=im.resize((int(im.width*k),int(im.height*k)),Image.LANCZOS)
        d.rounded_rectangle((x0+14,y-795,x0+w-14,y+100),36,fill=tuple(int(p*.32+v*.68) for p,v in zip(bytes.fromhex(c[1:]),(255,238,214))));d.ellipse((x-180,y-32,x+180,y+12),fill='#cdb8a6')
        S.paste(im,(x-im.width//2,y-im.height),im);d.text((x,y+38),a,font=f('ArchivoBlack-Regular.ttf',40),fill='#1b1026',anchor='mm');d.text((x,y+78),b,font=f('Poppins-Bold.ttf',23),fill='#5a4660',anchor='mm');x0+=w
S.save(A/('ficha_rodo_dia.png' if DIA else 'ficha_rodo.png'))
