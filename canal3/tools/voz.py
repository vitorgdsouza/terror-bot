"""Gera a voz de cada cena (edge-tts, vozes neurais prontas; nada de imitar pessoa real), mede a duração e escreve
src/gerado.json com os quadros de cada cena e o tempo de cada palavra da legenda.
Uso: python tools/voz.py roteiros/<arquivo>.json"""
import asyncio, json, math, subprocess, sys
from pathlib import Path

import edge_tts

FPS = 30
RAIZ = Path(__file__).resolve().parent.parent


def duracao(arq: Path) -> float:
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(arq)],
                       capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


async def falar(texto: str, voz: str, ritmo: str, destino: Path) -> None:
    await edge_tts.Communicate(texto, voz, rate=ritmo).save(str(destino))


def main() -> None:
    rot = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    pasta = RAIZ / "public" / "voz"
    pasta.mkdir(parents=True, exist_ok=True)
    cenas, inicio = [], 0
    for i, c in enumerate(rot["cenas"], 1):
        voz = rot["voz_personagem"] if c.get("fala_personagem") else rot["voz_narrador"]
        arq = pasta / f"cena-{i}.mp3"
        asyncio.run(falar(c["fala"], voz, rot.get("ritmo", "+0%"), arq))
        seg = duracao(arq)
        dur = math.ceil(seg * FPS) + 10                       # respiro curto no fim de cada cena
        if c["acao"] in ("hora", "corrida"):
            dur += 12                                          # deixa a ação respirar
        palavras = c["fala"].split()
        pesos = [len(p) + 2 for p in palavras]
        total, t = sum(pesos), 0.0
        tempos = []
        for p, w in zip(palavras, pesos):
            d = seg * FPS * w / total
            tempos.append({"t": p, "i": round(t), "f": round(t + d)})
            t += d
        cenas.append({**c, "inicio": inicio, "dur": dur, "voz": f"voz/cena-{i}.mp3", "palavras": tempos})
        inicio += dur
        print(f"cena {i}: {seg:.2f}s ({voz})")
    saida = {"titulo": rot["titulo"], "total": inicio, "cenas": cenas}
    (RAIZ / "src" / "gerado.json").write_text(json.dumps(saida, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"total: {inicio} quadros ({inicio / FPS:.1f}s)")


if __name__ == "__main__":
    main()
