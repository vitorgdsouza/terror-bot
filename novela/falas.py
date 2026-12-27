"""Grava as falas de um episódio: python -m novela.falas ep1 [personagens...]
Uma gravação por personagem (a voz fica igual do começo ao fim), cortada fala a fala pelo Whisper. Fala que não bater é regravada sozinha.
Saída: novela/<ep>/voz/<id>.mp3 e novela/<ep>/voz/tempos.json {id:{personagem,texto,ouvido,nota,palavras:[{t,i,f}]}}"""
import difflib, json, subprocess, sys, tempfile, time
from pathlib import Path
from src.voz_gemini import sintetizar, _norm, _tempos_whisper
from .vozes import BASE, VOZES

R = Path(__file__).resolve().parent


NUM = {"1": "um", "2": "dois", "3": "tres", "4": "quatro", "5": "cinco", "6": "seis", "7": "sete", "13": "treze"}
_n0 = _norm


def _norm(t):  # o Whisper escreve "7" onde a fala diz "sete"
    t = _n0(t); return " ".join(NUM.get(w, w) for w in t.split()) if " " in t else NUM.get(t, t)


def nota(a, b):
    return difflib.SequenceMatcher(None, _norm(a), _norm(b)).ratio()


def cortar(wav, ini, fim, dest):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(wav), "-ss", f"{max(0, ini):.3f}", "-to", f"{fim:.3f}", "-ar", "24000", "-ac", "1", "-b:a", "128k", str(dest)], check=True)


def silencio(wav, a, b):
    """Meio do trecho mais quieto entre a e b."""
    import numpy as np
    x = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(wav), "-f", "s16le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout, np.int16).astype(float)
    a, b = max(0, a), max(a + .05, b)
    n = 320
    q = [(abs(x[k:k + n]).mean(), k) for k in range(int(a * 16000), max(int(a * 16000) + 1, int(b * 16000) - n), 160)]
    if not q:
        return (a + b) / 2
    m = min(v for v, _ in q)
    ks = [k for v, k in q if v <= m * 1.6 + 15]
    return ks[len(ks) // 2] / 16000 + .01


def achar(palavras, falas):
    """Casa a sequência de palavras ouvidas com as falas. Devolve [(i0,i1)] índices em palavras, ou None."""
    esp = [(k, _norm(w)) for k, f in enumerate(falas) for w in f[2].split() if _norm(w)]
    ouv = [_norm(p["t"]) for p in palavras]
    n, m = len(esp), len(ouv)
    D = [[0.0] * (m + 1) for _ in range(n + 1)]
    for i in range(n - 1, -1, -1):
        for j in range(m - 1, -1, -1):
            s = difflib.SequenceMatcher(None, esp[i][1], ouv[j]).ratio()
            D[i][j] = max(D[i + 1][j], D[i][j + 1], D[i + 1][j + 1] + (s if s > .5 else -1))
    i = j = 0
    r = [None] * len(falas)
    while i < n and j < m:
        s = difflib.SequenceMatcher(None, esp[i][1], ouv[j]).ratio()
        s = s if s > .5 else -1
        if s > 0 and abs(D[i][j] - (D[i + 1][j + 1] + s)) < 1e-6:
            k = esp[i][0]
            r[k] = (j if r[k] is None else r[k][0], j)
            i += 1; j += 1
        elif D[i][j] == D[i + 1][j]:
            i += 1
        else:
            j += 1
    return r


def main():
    ep, quais = sys.argv[1], sys.argv[2:]
    falas = json.loads((R / ep / "falas.json").read_text())
    out = R / ep / "voz"; out.mkdir(exist_ok=True)
    tj = out / "tempos.json"; T = json.loads(tj.read_text()) if tj.exists() else {}
    tmp = Path(tempfile.mkdtemp())
    for p in quais or list(dict.fromkeys(f[1] for f in falas)):
        so = None
        if p in {f[0] for f in falas}:              # só uma fala
            so = [f for f in falas if f[0] == p]; p = so[0][1]
        minhas = so or [f for f in falas if f[1] == p and f[0] not in T]   # só o que falta
        if not minhas:
            continue
        voz, dirc = VOZES[p]
        if not so and all(f[0] in T for f in minhas):
            continue                                 # já gravado
        falta = minhas
        if len(minhas) > 1:
            como = "; ".join(f"{n}ª fala: {f[3]}" for n, f in enumerate(minhas, 1))
            ins = f"{BASE}{dirc}. São {len(minhas)} falas soltas de um episódio, cada uma num momento diferente. Atuação de cada uma: {como}. Faça uma pausa de DOIS SEGUNDOS de silêncio entre uma fala e outra. Diga somente as falas abaixo, uma por linha"
            w = tmp / f"{p}.wav"
            try:
                sintetizar("\n\n".join(f[2] for f in minhas), w, voz=voz, estilo=ins)
                cortar(w, 0, 999, out / f"bruto_{p}.mp3")
                pal = _tempos_whisper(w); r = achar(pal, minhas); falta = []
                print(p, "ouvi:", " ".join(x["t"] for x in pal))
                for k, f in enumerate(minhas):
                    if not r[k]:
                        falta.append(f); continue
                    a, b = r[k]
                    # palavra solta entre duas falas pertence à vizinha mais perto (o corte nunca come começo nem fim)
                    ant = r[k - 1][1] if k and r[k - 1] else -1; dep = next((r[q][0] for q in range(k + 1, len(r)) if r[q]), len(pal))
                    while b + 1 < dep and pal[b + 1]["i"] - pal[b]["f"] < .45: b += 1
                    while a - 1 > ant and pal[a]["i"] - pal[a - 1]["f"] < .45: a -= 1
                    ini = silencio(w, pal[a - 1]["f"] - .05, pal[a]["i"] + .05) if a else 0
                    fim = silencio(w, pal[b]["f"] - .05, pal[b + 1]["i"] + .05) if b + 1 < len(pal) else 999
                    ouv = " ".join(x["t"] for x in pal[a:b + 1]); q = nota(f[2], ouv)
                    if q < .72:
                        falta.append(f); print("  fraca", f[0], round(q, 2), ouv); continue
                    cortar(w, ini, fim, out / f"{f[0]}.mp3")
                    T[f[0]] = dict(personagem=p, texto=f[2], ouvido=ouv, nota=round(q, 2), palavras=[dict(t=x["t"], i=round(x["i"] - ini, 3), f=round(x["f"] - ini, 3)) for x in pal[a:b + 1]])
            except RuntimeError as e:
                print("FALHOU lote", p, str(e)[-1500:])
                break                                # cota do dia acabou: não insiste, guarda o que já tem
        for f in falta:
            melhor = None
            for v in range(2):
                w = tmp / f"{f[0]}_{v}.wav"
                try:
                    sintetizar(f[2], w, voz=voz, estilo=f"{BASE}{dirc}. Nesta fala: {f[3]}. Diga somente a fala abaixo")
                except RuntimeError as e:
                    print("FALHOU", f[0], str(e)[:200]); break
                pal = _tempos_whisper(w); ouv = " ".join(x["t"] for x in pal); q = nota(f[2], ouv)
                if not melhor or q > melhor[0]:
                    melhor = (q, w, pal, ouv)
                if q > .8:
                    break
            if melhor:
                q, w, pal, ouv = melhor
                cortar(w, 0, 999, out / f"{f[0]}.mp3")
                T[f[0]] = dict(personagem=p, texto=f[2], ouvido=ouv, nota=round(q, 2), palavras=[dict(t=x["t"], i=round(x["i"], 3), f=round(x["f"], 3)) for x in pal])
        tj.write_text(json.dumps(T, ensure_ascii=False, indent=1))
        time.sleep(3)
    for f in falas:
        x = T.get(f[0]); print("RES", f[0], x and x["nota"], x and x["ouvido"])


main()
