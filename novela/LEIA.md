# Fora da Chamada (novela de bonecos palito)
- Documento-mestre (história, spoilers, 10 episódios, prompt): https://claude.ai/artifact/NLubgmdZbyHxhMmCCFUYj6
- Leis do Vitor (26/12): contada só por DIÁLOGO e ação, sem narrador; câmera de cinema variada; cada personagem único; nada de votação A ou B; nada copiado do vídeo de referência (sem cicatriz, sem cachecol). Nada é publicado sem o ok dele. Canal ainda não escolhido.
- `motor.js` = elenco e esqueleto (`boneco(id,{pe,br,F,...},t)`), `cena_teste.js` = corredor, câmera e corrida, `ficha.html` = ficha do elenco, `render.py folha|video`.

## Vozes (26/12, em teste: esperando o Vitor ouvir)
- Uma voz fixa por personagem, em `novela/vozes.py` (voz do Gemini + direção de atuação). Só mudar se o Vitor pedir.
- Binho Fenrir, Rê Kore, Pudim Umbriel (ALÍVIO CÔMICO, lei do Vitor), Gi Zephyr, Zero Algenib, Téo Sadachbia, Lua Achernar.
- Gerar: workflow `novela-vozes.yml` (ids opcionais). Vídeo com boca sincronizada: `python3 novela/monta_vozes.py trilha.wav` e `FILME=filme_vozes.html python3 novela/render.py video saida.mp4 trilha.wav`.

## Decisão do Vitor, 27/12 às 20h: novela em 2D
- "eu quero em animação mesmo, não quero 3D". O teste em 3D (`oficina3d/turma.js`) fica guardado e não é usado.
- **Padrão de movimento aprovado:** a prévia 2D v2 (`previa/`), "Gostei muito dessa prévia!!!" (20h08, logo depois de recebê-la). Todo episódio carrega `vida.js` por último: mola nos braços, tronco e cabelo, expressão com bounce de 0,40 s, câmera com `camKs`, desfoque nos chicotes, linhas de impacto e piada física.
- Ver: `python3 novela/previa/som.py trilha.wav` e `bash novela/video.sh filme_previa.html trilha.wav saida.mp4`. A mola depende do quadro anterior: para tirar um quadro solto, desenhe antes os 8 anteriores.

## Episódio 2 "Chamada" (19h), feito em 27/12 à noite
- `ep2/falas.json`, `ep2/cena.js`, `ep2/monta.py` (aproveita os sons do ep1). Ver: `python3 novela/ep2/monta.py trilha.wav` e `bash novela/video.sh filme_ep2.html trilha.wav saida.mp4`.
- Vozes gravadas em 28/12 cedo (a contagem f3 ficou muda, de propósito: só os números na tela). Render final: run 52258213976. Falta o ok do Vitor.
- Pista escondida (não comentar em legenda nem descrição): a água borra o traço de todos, menos o do Binho.
- **Equilíbrio (Vitor, 28/12):** a 1ª versão estava parada ("Cadê aquele dinamismo?"), a 2ª exagerada ("quero dinamismo, mas que não afete na voz e na trama"). Regra: a ação forte acontece ENTRE as falas (0,5 a 1 s de respiro), uma piada física por personagem; quem fala fica com o rosto limpo no quadro, sem nada voando na frente; efeitos caem 65% sob a voz; pistas e tensão são sérias e legíveis.
