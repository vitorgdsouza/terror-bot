"""python -m novela.ouvir pasta  -> pasta/ouvido.json {arquivo:[{t,i,f}]} (Whisper; não gasta cota de voz)"""
import json, sys
from pathlib import Path
from src.voz_gemini import _tempos_whisper
p = Path(sys.argv[1]); d = {}
for a in sorted(p.glob("*.mp3")):
    d[a.stem] = [dict(t=x["t"], i=round(x["i"], 2), f=round(x["f"], 2)) for x in _tempos_whisper(a)]
(p / "ouvido.json").write_text(json.dumps(d, ensure_ascii=False, indent=0))
