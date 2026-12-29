"""Junta os recortes numa folha rápida: python3 folha.py pasta saida nomes..."""
import sys
from PIL import Image
D,O,*N=sys.argv[1:]
I=[Image.open(f'{D}/{n}.png') for n in N];h=max(i.height for i in I);k=760/h
I=[i.resize((int(i.width*k),int(i.height*k)),Image.LANCZOS) for i in I]
S=Image.new('RGB',(sum(i.width for i in I)+20*(len(I)+1),820),'#ffeed6');x=20
for i in I:S.paste(i,(x,800-i.height),i);x+=i.width+20
S.save(O)
