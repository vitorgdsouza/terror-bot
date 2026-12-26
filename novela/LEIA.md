# Fora da Chamada (novela de bonecos palito)
- Documento-mestre (história, spoilers, 10 episódios, prompt): https://claude.ai/artifact/NLubgmdZbyHxhMmCCFUYj6
- Leis do Vitor (26/12): contada só por DIÁLOGO e ação, sem narrador; câmera de cinema variada; cada personagem único; nada de votação A ou B; nada copiado do vídeo de referência (sem cicatriz, sem cachecol). Nada é publicado sem o ok dele. Canal ainda não escolhido.
- `motor.js` = elenco e esqueleto (`boneco(id,{pe,br,F,...},t)`), `cena_teste.js` = corredor, câmera e corrida, `ficha.html` = ficha do elenco, `render.py folha|video`.

## Vozes (26/12, em teste: esperando o Vitor ouvir)
- Uma voz fixa por personagem, em `novela/vozes.py` (voz do Gemini + direção de atuação). Só mudar se o Vitor pedir.
- Binho Fenrir, Rê Kore, Pudim Umbriel (ALÍVIO CÔMICO, lei do Vitor), Gi Zephyr, Zero Algenib, Téo Sadachbia, Lua Achernar.
- Gerar: workflow `novela-vozes.yml` (ids opcionais). Vídeo com boca sincronizada: `python3 novela/monta_vozes.py trilha.wav` e `FILME=filme_vozes.html python3 novela/render.py video saida.mp4 trilha.wav`.
