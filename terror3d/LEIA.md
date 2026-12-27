# Terror 3D: animações próprias do Você Escaparia? (desde 27/12)
Nasceu da lei do Vitor de 27/12 (docs/DIRECAO.md, seção 3): nada de figura colada, tema repetido ou vídeo parado.
- `cena.c`: motor próprio (raymarching). Cabine, corredor, criatura, pessoa, luz, sombra, reflexo. Desenha em 360x640, jeito de videogame antigo.
- `som.py`: todos os sons, sintetizados. `<filme>/filme.py`: câmera, tempo, legenda. `<filme>/falas.json` + `voz/`: narração Enceladus (workflow `terror3d-voz.yml`, uma gravação por vídeo).
- Conferir: `python3 terror3d/<filme>/filme.py folha saida.jpg 60`. Thumb: `... thumb assets/batalha/thumbs/<nome>.jpg`. Final: workflow `terror3d-render.yml` (uns 20 min).
- Regras da linguagem: primeira pessoa, câmera na mão, cada cena acrescenta UMA coisa errada, uma regra escrita que o final quebra, silêncio antes do susto. Sem sangue. Um único susto por vídeo.
- Cada filme novo tem lugar, criatura e regra próprios. Não repetir o elevador nem esta criatura por 7 dias.
