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

## REGRA DO VITOR (23/12): cada construção é um mundo novo
"As construções têm que ser dinâmicas, mudando ambientes, personagens, tarefas." De um vídeo para o outro mudam SEMPRE os quatro:
1. **Ambiente** (cenário, cores do céu e do chão, clima): nunca o mesmo dos últimos 5 vídeos.
2. **Personagem:** use outro `"personagem"` no roteiro (LOOKS em `oficina/pincel.js`: obra, mergulhadora, astronauta, polar, arqueologa,
   mecanico, crianca) ou crie um. Pode ser também um bicho, um robô ou uma dupla.
3. **Tarefa:** nem tudo é construir casa. Construir, consertar, atravessar, cultivar, resgatar, transportar, sobreviver, abrir um negócio.
4. **Bicho que atrapalha:** o Seu Tatu é só do subsolo. Cada ambiente tem o seu (polvo no mar, pinguim no gelo, gaivota na ilha...).
Dentro do vídeo também: a cada 10 s, novo enquadramento, clima ou lugar. Varie os conectores ("Só que", "Aí", "Beleza, mas", "Resolvido?
Nada!"), o final (nem sempre um ciclo) e o tamanho do título. Se der para trocar só as palavras de um vídeo antigo, está errado.

| Ambiente | Personagem | Tarefa | Bicho que atrapalha |
|---|---|---|---|
| Subsolo (feito, esfr_101) | obra | morar debaixo da terra | tatu |
| Fundo do mar (feito, esfr_102) | mergulhadora | abrir uma pizzaria submarina | polvo |
| Lua | astronauta | plantar uma horta | robô rabugento |
| Gelo da Antártida | polar (cientista) | tomar um banho quente | pinguim ladrão |
| Deserto (feito, esfr_104: sorveteria com yakhchal e qanat) | arqueologa | fazer sorvete sem energia | camela |
| Ilha de lixo no oceano | mecanico | virar o lixo num barco | gaivota |
| Copa de uma árvore gigante | crianca | montar um parque de diversões | preguiça |
| Dentro de um vulcão extinto | mecanico | fabricar energia para a cidade | cabra |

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
  submarino caseiro, castelo de gelo no Brasil, trem movido a vento.
- O Vitor NÃO quer sequência de casas: alterne o tipo de tarefa.


## Dinâmica (lei do Vitor, 26/12: "tá muito parado, preciso dele dinâmico pra prender a atenção")
- Modelo a seguir: `oficina/cenas/horta_lua.js` v2. O personagem faz a tarefa com as mãos (`bracos:[a1,a2,a3,a4]` animado, `mao` = ferramenta, `maoRot`), muda de lugar toda cena, e a câmera vai junto.
- Um acontecimento a cada 2 a 3 s; frases curtas; perseguição, queda, voo, explosão de poeira. Proibido segurar a mesma pose por mais de 2 s.
- Look com capacete-bolha precisa de `manga`, `luva` e `braco` (braço em outra cor e desenhado por cima do capacete), senão os braços somem.
