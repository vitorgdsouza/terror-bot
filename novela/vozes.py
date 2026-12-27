"""Vozes da novela Fora da Chamada (Gemini TTS). Roda no GitHub (novela-vozes.yml): python -m novela.vozes [ids...]
Salva novela/vozes/<id>.mp3 no repositório. Cada personagem tem UMA voz fixa até o fim da série (não trocar sem o Vitor pedir)."""
import subprocess, sys, tempfile
from pathlib import Path
from src.voz_gemini import sintetizar

BASE = "Interprete em português do Brasil, como dublagem de desenho animado para adolescentes, atuando de verdade (não leia como locutor). "
VOZES = {
 "binho": ("Fenrir", "Personagem: Binho, 16 anos, garoto ansioso e atrapalhado, engraçado sem querer. Voz jovem, meio aguda, rápida, sem fôlego; tropeça nas palavras, se corrige no meio da frase e a voz falha quando ele fica com medo"),
 "re": ("Kore", "Personagem: Rê, 16 anos, representante de turma mandona. Voz feminina firme, seca, articulada, ritmo exato como um relógio, sem sorrir; ameaça calmamente"),
 "pudim": ("Umbriel", "Personagem: Pudim, 16 anos, o ALÍVIO CÔMICO: gordinho, fofo e guloso, calmo demais para a situação. Voz masculina macia, redonda, meio nasalada e manhosa, fala mole e sem pressa como se estivesse de boca cheia; tempo de comédia perfeito: pausa antes da piada e solta o final bem sério, sem perceber que é engraçado"),
 "gi": ("Zephyr", "Personagem: Gi, 16 anos, influenciadora sem seguidores. Voz feminina brilhante, aguda, cantada, superanimada, esticando as vogais, com cara de quem está ao vivo; muda para desprezo total numa palavra e volta a sorrir"),
 "zero": ("Algenib", "Personagem: Zero, 17 anos, repetente que ninguém encara. Voz masculina grave, rouca, baixa, arrastada, preguiçosa; frases curtíssimas com silêncios longos e ironia seca"),
 "teo": ("Sadachbia", "Personagem: Téo, 16 anos, palhaço da turma. Voz masculina elástica, vibrante, acelerada, imita vozes e ri das próprias piadas; na última frase a graça some e aparece medo de verdade"),
 "lua": ("Achernar", "Personagem: Lua, 16 anos, menina calada e misteriosa. Voz feminina muito suave, quase um sussurro, aérea, lenta, com pausas longas; doce e arrepiante ao mesmo tempo"),
 "narrador": ("Enceladus", "NÃO é desenho animado: é o narrador de um curta de terror psicológico, em segunda pessoa. Voz masculina grave, próxima do microfone, contida, quase íntima; suspense e calma, nunca teatral"),   # canal Você Escaparia?
}
FALAS = {
 "binho": "Eu não tô com medo! Quer dizer... eu tô. Um pouco. Muito! Mas é um medo... organizado. Vocês ouviram isso? Fala que vocês ouviram isso!",
 "re": "São dezoito horas e quatro minutos. Somos sete. A lista diz seis. Alguém nesta sala está mentindo... e eu tenho a noite inteira.",
 "pudim": "Calma, meu bem. A gente tá trancado, sem luz, sem professor... mas tem coxinha. Então, tecnicamente... é uma festa. Alguém vai querer a última? ... Tarde demais. Foi reflexo.",
 "gi": "Oi, geeente! Presa na escola, dia um! A luz tá péssima, o clima tá péssimo, o Zero tá... péssimo. Mas o meu cabelo? O meu cabelo tá liiindo!",
 "zero": "Trancou. ... Não adianta gritar. ... Eu já tentei. ... Ano passado.",
 "teo": "Se a gente morrer aqui, a prova ainda vale nota? Tô perguntando por um amigo! O amigo sou eu! ... Por que ninguém riu? ... Gente... por que ninguém riu?",
 "lua": "Eu desenho vocês... todo dia. Eu conheço cada traço. ... E tem um aqui... que eu nunca desenhei.",
}
OUT = Path(__file__).resolve().parent / "vozes"

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    falhas = []
    for i in (sys.argv[1:] or list(VOZES)):
        voz, dirc = VOZES[i]
        with tempfile.TemporaryDirectory() as d:
            w = Path(d) / "a.wav"
            try:
                sintetizar(FALAS[i], w, voz=voz, estilo=BASE + dirc + ". Diga somente a fala abaixo")
            except Exception as e:
                print("FALHOU", i, str(e)[:300]); falhas.append(i); continue
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(w), "-af", "loudnorm=I=-16:TP=-1.5", "-ar", "24000", "-b:a", "96k", str(OUT / f"{i}.mp3")], check=True)
            print("ok", i, voz)
    if len(falhas) == len(sys.argv[1:] or VOZES):
        sys.exit(1)
