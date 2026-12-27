"""Narração em uma tomada só (edge-tts) com o tempo real de cada palavra. python tools/voz_continua.py roteiros/x.json"""
import asyncio, json, re, sys, unicodedata
from pathlib import Path
import edge_tts
R = Path(__file__).resolve().parent.parent
lim = lambda s: re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode())


async def falar(txt, voz, ritmo, arq):
    m = []
    with open(arq, "wb") as f:
        async for c in edge_tts.Communicate(txt, voz, rate=ritmo, boundary="WordBoundary").stream():
            if c["type"] == "audio": f.write(c["data"])
            elif c["type"] == "WordBoundary": m.append((c["text"], c["offset"] / 1e7, (c["offset"] + c["duration"]) / 1e7))
    return m


rot = json.loads(Path(sys.argv[1]).read_text()); (R / "public/voz").mkdir(parents=True, exist_ok=True)
txt = " ".join(c["fala"] for c in rot["cenas"]); m = asyncio.run(falar(rot.get("texto_falado", txt), rot["voz_narrador"], rot.get("ritmo", "+0%"), R / "public/voz/narracao.mp3"))
print("marcas:", m)
# alinha pelas letras: cada letra falada tem um instante
cs = [(c, a + (b - a) * k / max(1, len(lim(w))), a + (b - a) * (k + 1) / max(1, len(lim(w)))) for w, a, b in m for k, c in enumerate(lim(w))]
pal, pos, S, g = [], 0, [], 0; fortes = {lim(x) for x in rot.get("fortes", [])}
for n, c in enumerate(rot["cenas"]):
    ws = c["fala"].split()
    for j, w in enumerate(ws):
        L = len(lim(w)); assert "".join(x[0] for x in cs[pos:pos + L]) == lim(w), (w, "".join(x[0] for x in cs[pos:pos + L]))
        i, f = cs[pos][1], cs[pos + L - 1][2]; pos += L
        if j == 0: S.append(0.0 if n == 0 else round(i - .08, 3)); g += 1; q = 0; let = 0
        if q >= 4 or (q and let + len(w) > 17) or (q and re.search(r"[.,:?!]$", ws[j - 1])): g += 1; q = 0; let = 0
        q += 1; let += len(w) + 1; pal.append(dict(t=w, i=round(i, 3), f=round(f, 3), g=g, forte=lim(w) in fortes))
S.append(round(pal[-1]["f"] + rot.get("respiro_final", 1.1), 3)); tot = int(S[-1] * 30); S[-1] = tot / 30
(R / "src/gerado.json").write_text(json.dumps(dict(titulo=rot["titulo"], total=tot, cenas=[], S=S, palavras=pal), ensure_ascii=False, indent=1)); print("total", S[-1], "s;", S)
