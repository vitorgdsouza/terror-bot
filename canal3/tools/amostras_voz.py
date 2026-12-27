"""Amostras de narrador (vozes neurais prontas, nenhuma imitação) com a abertura do Tião. python amostras_voz.py pasta"""
import asyncio, sys
from pathlib import Path
import edge_tts
T = "Imagina contar os votos, e um chimpanzé ficar em terceiro lugar! Isso aconteceu, no Rio de Janeiro, em 1988. Só que o nome dele nem estava na cédula."
V = [("1_Antonio_atual", "pt-BR-AntonioNeural", "+8%"), ("2_Andrew", "en-US-AndrewMultilingualNeural", "+10%"), ("3_Brian", "en-US-BrianMultilingualNeural", "+10%"), ("4_Remy", "fr-FR-RemyMultilingualNeural", "+10%"), ("5_Thalita", "pt-BR-ThalitaMultilingualNeural", "+10%"), ("6_Francisca", "pt-BR-FranciscaNeural", "+8%")]
d = Path(sys.argv[1]); d.mkdir(parents=True, exist_ok=True)
async def main():
    for n, v, r in V:
        try: await edge_tts.Communicate(T, v, rate=r).save(str(d / f"{n}.mp3")); print("ok", n)
        except Exception as e: print("falhou", n, e)
asyncio.run(main())
