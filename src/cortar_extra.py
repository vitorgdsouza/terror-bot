"""Corta de um vídeo pronto uma fala que NÃO está no roteiro (ex.: o Gemini falou uma frase a mais numa voz).
O Whisper ouve o vídeo, as palavras são comparadas com o roteiro e só o trecho extra colado na fala indicada
(`perto`) é removido (áudio e imagem juntos). Nada é cortado se o trecho achado for estranho (> 8 s ou longe).
Uso: python -m src.cortar_extra <video.mp4> <roteiro.json> "<fala perto do erro>" <saida.mp4>"""
import difflib, json, re, subprocess, sys, unicodedata
from pathlib import Path

from .voz_gemini import _tempos_whisper


def _n(p: str) -> str:
    p = unicodedata.normalize("NFD", p.lower())
    p = "".join(c for c in p if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]", "", p)


def main() -> None:
    video, rot, perto, saida = Path(sys.argv[1]), json.loads(Path(sys.argv[2]).read_text()), sys.argv[3], Path(sys.argv[4])
    wav = saida.with_suffix(".wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(video), "-ac", "1", "-ar", "16000", str(wav)], check=True)
    ouv = [w for w in _tempos_whisper(wav) if _n(w["t"])]
    roteiro = [_n(p) for c in rot["cenas"] for p in c["narracao"].split() if _n(p)]
    alvo = [_n(p) for p in perto.split() if _n(p)]
    a = [_n(w["t"]) for w in ouv]
    print("ouvido:", " ".join(a))
    sm = difflib.SequenceMatcher(None, a, roteiro, autojunk=False)
    # onde a fala indicada está no que foi ouvido
    sm2 = difflib.SequenceMatcher(None, a, alvo, autojunk=False)
    m = max(sm2.get_matching_blocks(), key=lambda b: b.size)
    if m.size < max(2, len(alvo) // 2):
        sys.exit(f"não achei a fala '{perto}' no áudio")
    ini_fala, fim_fala = m.a, m.a + m.size - 1
    print(f"fala indicada: palavras {ini_fala}..{fim_fala} ({ouv[ini_fala]['i']:.2f}s a {ouv[fim_fala]['f']:.2f}s)")
    cortes = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        extra = (i2 - i1) - (j2 - j1)
        if tag in ("delete", "replace") and extra >= 3:
            perto_ok = abs(i1 - (fim_fala + 1)) <= 3 or abs(i2 - ini_fala) <= 3
            if not perto_ok:
                print(f"ignorado (longe da fala): {' '.join(a[i1:i2])}")
                continue
            if tag == "replace":                      # mantém as palavras do roteiro que estão no começo do trecho
                i1 = i1 + (j2 - j1)
            while i1 > 0 and a[i1 - 1] == a[i2 - 1]:  # "cima E vida ... sobreviver E ninguém": o 1º "e" é o extra
                i1, i2 = i1 - 1, i2 - 1
            t0 = (ouv[i1 - 1]["f"] + 0.05) if i1 > 0 else 0.0
            t1 = (ouv[i2]["i"] - 0.08) if i2 < len(ouv) else ouv[i2 - 1]["f"] + 0.3
            print(f"EXTRA: '{' '.join(a[i1:i2])}' de {t0:.2f}s a {t1:.2f}s")
            cortes.append((t0, t1))
    if not cortes:
        sys.exit("nenhuma fala extra encontrada perto da fala indicada")
    if sum(t1 - t0 for t0, t1 in cortes) > 8:
        sys.exit("trecho extra grande demais (> 8 s): não corto sozinho")
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(video)],
                               capture_output=True, text=True).stdout)
    partes, t = [], 0.0
    for t0, t1 in sorted(cortes):
        partes.append((t, t0))
        t = t1
    partes.append((t, dur))
    fc, n = "", 0
    for k, (s0, s1) in enumerate(partes):
        if s1 - s0 < 0.05:
            continue
        fc += f"[0:v]trim={s0:.3f}:{s1:.3f},setpts=PTS-STARTPTS[v{n}];[0:a]atrim={s0:.3f}:{s1:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.02[a{n}];"
        n += 1
    fc += "".join(f"[v{k}][a{k}]" for k in range(n)) + f"concat=n={n}:v=1:a=1[v][a]"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(video), "-filter_complex", fc, "-map", "[v]", "-map", "[a]",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "23", "-maxrate", "4M", "-bufsize", "8M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
                    "-movflags", "+faststart", str(saida)], check=True)
    novo = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(saida)],
                                capture_output=True, text=True).stdout)
    print(f"cortado: {dur:.2f}s -> {novo:.2f}s")


if __name__ == "__main__":
    main()
