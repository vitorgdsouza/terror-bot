# Vídeo longo do terror: "As Fitas da Madrugada"

**Aprovado pelo Vitor em 26/11, às 21h19** ("As Fitas da Madrugada é uma boa, bora pra cima"). **Post: sex 4/12, às 20h**, agendado direto no YouTube.

## A ideia
- **Formato:** horizontal 16:9, de 8 a 10 min. Conta para as 4 mil horas da monetização.
- **Conceito:** um narrador (você, em 2ª pessoa) acha uma **caixa de fitas VHS** num brechó, ou no porão de um prédio. Cada fita é um capítulo. Entre as fitas, pistas de que **todas foram gravadas no mesmo lugar**. Na **última fita, inédita**, aparece quem estava gravando, e a câmera vira para quem está assistindo.
- **Capítulos (proposta):**
  1. Abertura, a caixa;
  2. Fita da Farmácia (03:17);
  3. Fita do Terreiro (02:51);
  4. CAM 04 (03:13);
  5. CAM 02 Garagem;
  6. Fita sem etiqueta (final inédito);
  7. Fim, com gancho e "se inscreve".
- **Não é colagem dos Shorts:** narração e cenas novas que ligam as fitas, e cada fita recontada com material novo. Colagem é "conteúdo reutilizado" e prejudica a monetização.
- **Regras da casa (DIRECAO.md, seção 3):** sem gore, bichos nunca feridos, sem marcas ou pessoas reais, terror de suspense.

## Visual
- Os cenários do terror são verticais (9:16). No 16:9, cada fita aparece numa **TV de tubo 4:3** no centro, com moldura de VHS: REC, contador da fita, tracking e barras de chiado. Nos lados, o quarto escuro de quem assiste, com o cenário desfocado.
- Entre as fitas, a "mão" tira e põe a fita no videocassete, com som de mecanismo, e aparece o título do capítulo.
- **Motor:** adaptar `src/longo.py` do E Se Fosse Real? (blocos, narração guardada, capítulos, `reusar_narracao`) num módulo próprio do terror (`src/longo_terror.py`). Os canais são separados: não mexer no módulo do E Se Fosse Real? sem necessidade.
- **Voz:** Enceladus (terror), na cota do projeto Gemini do terror, separada da do E Se Fosse Real?.
- **Thumb 16:9:** TV de tubo com uma silhueta na tela, a pilha de fitas e a frase "AS FITAS DA MADRUGADA", em vermelho e VHS (identidade nova).
- **Regra do Vitor (28/11): thumb de vídeo longo é SEMPRE 16:9 (1280x720), igual à dos planetas depois da correção.** Nunca espremida nem em formato de Short. O envio (`src/thumb_youtube.py` `_jpg`) já mantém imagem horizontal em 1280x720; antes de agendar, gere a thumb, olhe com Read e confira que está 1280x720.

## Calendário
- **Sáb 29/11:** o Roteirista escreve o roteiro (`roteiros/longo_terror_01_fitas.json`) e manda para aprovação do Vitor (tipo roteiro).
- **Seg 30/11 a ter 1/12:** motor horizontal do terror e render de prova da abertura e da 1ª fita, com a prévia para o Vitor.
- **Qui 3/12:** render completo e revisão.
- **Sex 4/12, 20h:** post agendado (`agendar`), com capítulos na descrição.

## Andamento
- **28/11, 07h42:** o roteiro está pronto (`roteiros/longo_terror_01_fitas.json`: 7 capítulos, 1.301 palavras, cerca de 9:50) e é o **nº 29 na Mesa**, esperando o Vitor. Os prompts das 3 imagens novas (`caixa_fitas`, `esp_gravador`, `esp_gravador_lente`) foram mandados ao Vitor (run 46136627995). Até as imagens chegarem, o motor usa o `cenario_reserva` de cada cena.
- **29/11, 14h30: o motor está pronto.** `src/longo_terror.py` usa o quadro vertical do motor de Shorts (`animacao.quadro`) dentro da TV de tubo 4:3, com gabinete, videocassete com visor verde e etiqueta, e VHS na tela (PLAY, data, contador correndo, tracking, grão e cores separadas). Em volta fica a sala escura com a luz da TV. A moldura "quarto" e `fora_da_fita` aparecem em tela cheia 16:9. Há cartão de título por capítulo, com a etiqueta da fita, e o contador embaralha (`??:??:??`) no fim de cada fita. A montagem é a do `src/longo.py`, agora com `canal` e prefixo do Telegram por canal. Workflow: `longo-terror.yml` (artefatos `video-longo-terror` e `narracao-longo-terror`). Prova local: `python -m src.longo_terror prova` e `... thumb`.
- **Falta:** sons por cena (`som` do roteiro), que a montagem do longo ainda ignora; o render de prova de um capítulo depois da aprovação do roteiro; e as 3 imagens novas.

## Lição do longo dos planetas (E Se Fosse Real?)
- Ele estreou com quase 0 views no primeiro dia. Num canal de Shorts, o vídeo longo não recebe público sozinho: quem chega é pelos Shorts.
- **Para o terror:**
  1. um **Short-trailer**, uma isca "Fita 5" que termina com "a fita inteira está no canal", ligada ao longo como vídeo relacionado, postado no mesmo dia;
  2. ligar o longo como **vídeo relacionado** nas iscas das Fitas que já estão no ar (Farmácia, Terreiro e CAM 04), porque quem gostou delas é o público certo;
  3. post na sexta às 20h e uma **thumb 16:9 forte**, com a lente do Gravador assim que a imagem chegar.
