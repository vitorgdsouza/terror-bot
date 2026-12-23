# "E Se Você Construísse?" (formato "oficina"): a segunda linha do E Se Fosse Real? (Vitor, 22/12/2026)

O Vitor mandou um Short de referência (248 mil curtidas) de uma construção vista em corte e pediu para manter **formato, estilo e
dinâmica**. Junto com as batalhas 3D (`docs/BATALHAS.md`), é o carro-chefe do canal. Aprendemos o formato; **tema, personagem, falas e
piadas são nossos**: nada de lago de patos, menino de chapéu de palha e macacão, minhoca de canudinho nem as frases daquele vídeo.

## A receita (75 a 100 s, 180 a 250 palavras, 14 a 18 cenas)
1. **Gancho:** "E se você [morasse/tivesse/construísse]...? É só [3 passos fáceis demais]!" com algo acontecendo desde o quadro 1.
2. **Corrente problema -> solução:** "Só que..." (dá errado, com piada visual) -> "Então você..." (solução de verdade, com nome na tela)
   -> a solução cria o próximo problema. De 5 a 7 voltas. Cada volta dura de 8 a 12 s e muda o cenário PARA SEMPRE: tudo fica construído.
3. **Fato com selo "É REAL!"** no primeiro terço, conferido na web e com fonte na legenda.
4. **Pergunta constrangedora** no meio ("e o cocô?"): é onde o vídeo costuma cair, então entra a melhor piada.
5. **Ciclo fechado:** câmera abre, tudo aparece funcionando junto e as setas mostram como uma coisa alimenta a outra.
6. **Problema sem solução** (piada) + pergunta para comentar.

**Tom:** amigo contando uma novidade; números concretos; engenharia correta. Sem marcas, sem finanças, sem conselho de saúde.
Obra, eletricidade, gás ou escavação: aviso na legenda de que é animação e precisa de profissional.
**Elenco fixo:** "você" (capacete amarelo com lanterna, moletom laranja) e o **Seu Tatu**, vizinho que reclama e aparece em todo problema.

## Como fazer
- Motor: `oficina/pincel.js` (desenho, câmera, personagens, água, setas, canos, céu, solo). **Não duplique: melhore ali.**
- Cada vídeo tem a sua cena em `oficina/cenas/<nome>.js`, com 3 funções: `desenharMundo(cam,t)`, `sobreTela(t)` e `capa()`.
  Use `oficina/cenas/casa_subterranea.js` como modelo. O roteiro aponta para ela em `"cena_js"`.
- No roteiro: `"formato": "oficina"`, `"clima": "construtor"`, `"voz": "Puck"`, `"trilha_estilo": "oficina"`.
  `eventos`: `"nome": [cena, "palavra" ou segundos, ajuste]`. A palavra precisa existir na narração da cena; número é em segundos.
  No desenho: `ha('nome')` já aconteceu; `k('nome', dur)` vai de 0 a 1; `entre('a','b')`; `de('nome')` segundos desde o evento.
  `camera`: enquadramentos por evento (x, y do centro, z = zoom). A câmera nunca corta: ela viaja.
- Legenda na altura 1395: não ponha nada essencial entre y 1330 e 1460 da tela.
- Prévia: `python -m src.batalha previa roteiros/esfr/x.json`; thumb: `python -m src.batalha thumb roteiros/esfr/x.json`.
- Ideias: casa na árvore gigante, ilha flutuante de garrafas, base na Lua, geladeira sem energia, casa dentro de um vulcão extinto,
  submarino caseiro, castelo de gelo no Brasil, estufa em Marte, trem movido a vento, cidade embaixo do mar.
