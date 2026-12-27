# "Batalha Impossível": o formato do E Se Fosse Real? desde 22/12/2026 (decisão do Vitor)

O Vitor mandou um vídeo de referência (Instagram, 109 mil curtidas, 5,3 mil comentários) e pediu esse formato, identidade, tipo de
voz, animais, ambientes e criaturas. Aprendemos o **formato**. Os **personagens, nomes, textos e piadas são nossos**: não usar
capivara com laranja, "Dona Cida", 100 mil jacarés nem frases do vídeo de referência. Nada de clonar a voz do narrador de lá.

## A receita (45 a 58 s, 115 a 140 palavras, 11 a 14 cenas)
1. **0 a 3 s, gancho:** "N bichos contra 1" com a câmera voando sobre o exército e o título entrando palavra por palavra (`enxame`).
2. **Tamanho do perigo:** exército até o horizonte (`horizonte`) e um detalhe assustador e VERDADEIRO do inimigo (`boca`).
3. **O herói improvável:** nome próprio, peso, um acessório bobo, ficha na tela (`heroi_frente`). Ele não se abala (`cerco`, `heroi_lado`).
4. **Fato real** com o selo verde "É REAL!" (é o que faz disto o E Se Fosse Real?). Conferir na web e pôr a fonte na legenda.
5. **Prazo:** relógio de 24 h (`marcha`), "sozinho ele vira [comida]", "o exército é você".
6. **Regra do jogo:** curtida +1, comentário +2, inscrição +10; o bando cresce na tela (`recruta`).
7. **Virada:** bando sem plano vira [comida] (`cerco`), então comenta o plano: 3 ideias absurdas em balões (`planos`).
8. **Promessa:** o comentário mais curtido acontece na parte 2 (`frente_a_frente` + `cartao`).
9. **Final com surpresa** que faz comentar e rever (`surpresa`).

**Promessa é dívida:** a parte 2 usa o comentário mais curtido DE VERDADE (sem o nome da pessoa) e o placar com os números reais do
vídeo (curtidas + 2 × comentários + 10 × inscritos ganhos). Parte 2 sai 24 a 48 h depois. Se a parte 1 travar, uma nova batalha.

**Tom:** narrador sério contando um absurdo; frases curtas; deboche seco no fim. Sem sangue, sem morte, sem bicho ferido: quem
perde foge, dorme, vira amigo ou leva um susto. Bicho de estimação nunca é inimigo nem se machuca. Sem marcas nem personagens de terceiros.

## Como fazer
- Copie `roteiros/esfr/esfr_100_trex_galinha.json` e troque tudo. `"formato": "batalha3d"`, `"voz": "Puck"`, `"clima": "locutor"`.
- Bichos (`batalha3d/bichos.js`, ELENCO): trex, raptor, galinha, pato, pinguim, corvo, leao, urso, lobo, elefante, touro, bode, preguica,
  formiga. Cores e acessórios em `visual` (`{"chapeu":"panela"}`, `cor`, `cor2`...). Bicho novo: função em BICHOS + ficha em ELENCO.
- Ambientes (`batalha3d/cenario.js`): fazenda, lagoa, savana, neve, deserto, vulcao.
- Planos: enxame, horizonte, boca, heroi_frente, heroi_lado, heroi_lar, cerco, poster, marcha, recruta, planos, frente_a_frente, surpresa.
- `atua` do herói: brava, mastiga, grita, bate_asa, esforco, dorme, danca, susto. Sons: rugido, cacarejo, pop, sino, pancada, vento, racha.
- `quando` = a palavra da narração que dispara o texto/som (como está escrita, sem pontuação) ou segundos.
- Teste sempre: `python -m src.batalha previa roteiros/esfr/x.json` (olhe a folha) e `python -m src.batalha thumb roteiros/esfr/x.json`
  (gera a thumb em `assets/batalha/thumbs/`, que vai no commit). Render: `refazer-video.yml`, como os outros.
- Pauta: inimigo assustador em número absurdo contra 1 herói fofo e teimoso; ambiente diferente a cada vídeo.


## Estudo do bicho antes do design (lei do Vitor, 26/12)
1. Abra fotos reais no navegador (truque leve: `https://commons.wikimedia.org/wiki/Special:FilePath/<arquivo>.jpg?width=700`), de lado e de frente.
2. Escreva os 5 traços que fazem reconhecer o animal pela silhueta (ex.: urso = corcova, orelha redonda, focinho curto claro, garras, sem rabo).
3. Modele a ANATOMIA (`esp` no `quadrupede`, ou um construtor próprio como `pinguim`, `pato`, `preguica`). Só trocar a cor de outro bicho é proibido.
4. `python3 ferramentas/vitrine.py saida.jpg <bicho> <bicho>...` mostra frente e lado. Sem legenda, dá para dizer o nome? Se não, volte ao passo 3.
Já estudados em 26/12: pinguim-africano, pinguim, pato-real, preguiça, megatério, urso, leão, lobo, bode, touro, elefante. T-Rex, galinha e galo foram aprovados pelo Vitor (não mexer).

## Continuações primeiro (Vitor, 27/12, 15h54)
"A gente tem que separar bem para sair as continuações" e "dar foco nas que estão saindo melhor". Batalha NOVA só entra quando não atropela uma continuação devida; quem tem mais views passa na frente.
Devidas em 27/12 (views da parte 1): leões vs pinguim 4.348 (parte 2 em 28/12, 12h17) · T-Rex, parte 4 (parte 1: 3.935; parte 3: 1.117) · lobos vs bode 1.179 · ursos vs preguiça (sai em 27/12, 20h17: medir em 24 h).
Touros vs pato é parte 1 nova: proposta ao Vitor de esperar as continuações (ele tinha dito 29/12).
