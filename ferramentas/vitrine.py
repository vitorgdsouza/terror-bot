"""Vitrine dos bichos 3D: python3 ferramentas/vitrine.py saida.jpg urso leao lobo ...  (frente em cima, lado embaixo)
Regra do Vitor (26/12): antes de renderizar, olhe esta folha ao lado de fotos reais. Se não der para dizer o nome do bicho, refaça."""
import sys, json
from io import BytesIO
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from PIL import Image
from src.batalha import Palco, preparar

saida, nomes = sys.argv[1], sys.argv[2:]
grupos = [nomes[i:i + 4] for i in range(0, len(nomes), 4)]
fotos = []
for g in grupos:
    for lado in (0, 1):
        r = {"formato": "batalha3d", "canal": "esfr", "ambiente": "fazenda", "titulo": "x", "prazo_h": 24,
             "inimigo": {"bicho": "lobo", "na_tela": 10}, "heroi": {"bicho": "galinha"}, "textos": {},
             "cenas": [{"narracao": "teste de bicho", "plano": "vitrine", "sem_legenda": True, "bichos": g, "lado": lado, "espaco": float(__import__("os").environ.get("ESP","3.9")), "fov": float(__import__("os").environ.get("FOV","46"))}]}
        p = Palco(preparar(r), (1600, 900))
        fotos.append(Image.open(BytesIO(p.quadro(.4))).convert("RGB"))
        try: p.nav.close(); p.pw.stop()
        except Exception: pass
w, h = fotos[0].size
f = Image.new("RGB", (w, h * len(fotos)))
for i, x in enumerate(fotos): f.paste(x, (0, i * h))
f.save(saida, quality=88)
print(saida, f.size)
