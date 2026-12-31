# E Se Fosse Real?: direção do canal 2

> **LEI DO VITOR (26/12/2026), acima de tudo neste arquivo:**
> 1. **Nada sai sem o ok dele.** Item da fila nasce com `"aprovado": false`; só vira `true` na conversa, depois de ele ver no Telegram e dizer sim. Rotina nenhuma marca, agenda ou contorna.
> 2. **Estude o bicho antes de modelar.** Olhe fotos de verdade (corpo inteiro, frente e lado), liste 5 traços que fazem reconhecer o animal só pela silhueta e só então modele. Trocar a cor de outro bicho NÃO serve (a "preguiça" era um urso; o "pinguim" era uma galinha preta). Teste: a folha de bichos sem legenda, dá para dizer o nome de cada um?
> 3. **Construção tem que ser dinâmica.** Personagem inteiro na tela, com braços visíveis e FAZENDO a tarefa; algo novo acontece a cada 2 a 3 s; ninguém fica parado de braço para cima.

> **MUDANÇA DE CONTEÚDO (Vitor, 22/12/2026): "O canal estagnou... vamos mudar o conteúdo para como os do vídeo anexado".**
> O formato principal agora é a **Batalha Impossível** (3D em blocos, `"formato": "batalha3d"`): leia `docs/BATALHAS.md` antes de criar.
> A segunda linha é **E Se Você Construísse?** (construção em corte, `"formato": "oficina"`): leia `docs/OFICINA.md`.
> **Os planetas continuam (Vitor, 23/12):** "Não podemos esquecer do que já fomos, os planetas são importantes". Grade diária: 12h17 batalha, 16h17 construção, 20h17 conversa de astros (astro famoso, pergunta de ameaça ou mudança). Os antigos "E se você..." com quadros soltos não voltam.

É um canal **separado** do Você Escaparia?. As regras do terror (`docs/DIRECAO.md`) não valem aqui, e as daqui não valem lá. O Claude tem controle total de tendências e disparos neste canal, a pedido do Vitor (20/11/2026). O objetivo é monetizar antes do canal de terror.

## Identidade
- **Assunto:** ciência e curiosidades em segunda pessoa ("E se você...?").
- **Formato:** `voce` (`src/voce.py`), paleta `ciencia` (azul, amarelo e ciano), selo "E SE..." no canto, sem relógio de terror.
- **Voz:** Puck, no estilo `curioso` (`"voz": "Puck", "clima": "curioso"`). A chave da voz é `GEMINI_API_KEY_ESE`, se existir, para ter cota separada do terror.
- **Trilha:** `"trilha": "propria"`. Desde 28/11 são 3 trilhas próprias sintetizadas (`src/trilha_esfr2.py`, aprovadas pelo Vitor): **orbita** (rápida, moderna), **laboratorio** (marimba curiosa) e **gravidade** (lenta, coração, para temas de ameaça). O motor escolhe sozinho: tema de ameaça (asteroide, explosão, tsunami, Sol apagando...) → gravidade; o resto alterna órbita e laboratório. Para forçar uma, ponha `"trilha_estilo": "orbita"` no roteiro. A trilha antiga (`src/trilha_esfr.py`) não é mais usada.
- **Todo roteiro leva `"canal": "esfr"`.** É isso que o separa do terror no render, no Telegram e nas thumbs.

## Onde fica cada coisa
- **Roteiros:** `roteiros/esfr/`
- **Fila:** `data/fila_esfr.json`, postada às 12h17, 16h17 e 20h17 (até 3 por dia, 2 h de intervalo) por `.github/workflows/fila-esfr.yml` (segredos `YT_REFRESH_TOKEN_ESE` e `UPLOAD_POST_USER_ESE`)
- **Diário:** `data/esfr/diario.md`

## Thumbs (em teste desde 24/11)
- **Thumb própria em teste:** o buraco negro (08) foi o primeiro com arte feita só para a thumb (`thumb_arte`): o objeto gigante, um personagem com emoção (astronauta com `medo`) e a seta vermelha. A ideia veio do Vitor, que achou as thumbs de quadro do vídeo "simples".
- **Como decidir:** quando o 08 tiver uns 3 dias no ar (os dados do YouTube atrasam 2 a 3 dias), compare as views das primeiras 48 h e, se o relatório trouxer, a taxa de cliques das impressões com as dos vídeos de thumb simples (Lua, Terra, Espaço, anéis). Se o 08 for melhor, isso vira o padrão: todo roteiro novo ganha uma `thumb_arte` própria nesse molde. Se não for, volte à thumb de quadro (já centralizada).
- Até a decisão, os roteiros novos podem continuar com a thumb de quadro.

## Regras de conteúdo
- **Fatos checados**, com as fontes na descrição. Número só com fonte.
- **Nada de saúde nem finanças.** A política de "conteúdo inautêntico" do YouTube corta a monetização de personas de IA nesses temas.
- **Cada vídeo com assunto e roteiro únicos.** Molde repetido com troca de palavras não serve, porque o YouTube não monetiza conteúdo produzido em massa.
- **Ritmo:** de 45 a 60 s, uma frase curta por cena, algo se mexendo sempre, pergunta no final.
- **Um vídeo longo por semana** (compilação de 8 a 12 min) para somar horas assistidas.

## Meta de monetização
- **Até 31/01/2027:** 1.000 inscritos e (10 milhões de views em Shorts em 90 dias OU 4.000 horas assistidas em 12 meses).
- **A partir de 01/02/2027**, a barra dobra para 8.000 horas ou 20 milhões de views.


## Lição de 26/11 (Fermi)
- **Duração:** 35 a 45 s, no máximo cerca de 100 palavras.
- **Gancho:** a 1ª frase põe um objeto concreto em perigo, agora e com você (a Lua sumindo, o Sol apagando, você sem traje). Tema abstrato só funciona traduzido para uma ameaça concreta.
- **Uma ideia por vídeo.** Hipóteses múltiplas viram uma série, com um vídeo para cada uma.

## Padrão de thumb (Vitor, 26/11: "fora dos padrões")
- **LEI NOVA (Vitor, 28/12 às 21h05, "Quero sim"): toda thumb nova do canal sai no traço da identidade nova** (contorno grosso, sombra em 2 tons, o mesmo da foto e do banner). Como fazer: poses em `assets/identidade/v4/recortes_toon.py`, cena em `assets/identidade/v4/thumbs_toon.py`, sai em `assets/batalha/thumbs/<thumb_arte>.jpg`. Modelos no ar: `sorveteria_3d` e `macaco_tiao`. Fórmula: um personagem grande com emoção forte, um segundo elemento engraçado, fundo com raios, título em 2 linhas (branco e amarelo) entre y 215 e 520, porque a grade corta 150 px em cima e embaixo.
- **NÍVEL MÍNIMO de toda thumb, Short ou longo (Vitor, 31/12 às 18h44: "Agora sim, uma thumb digna, quero thumbs nesse nível"):** modelo `assets/identidade/v4/longo/short_laje_capa.jpg`, feito por `assets/identidade/v4/thumb_laje.py`. Antes disso ele reprovou a versão que era um quadro do vídeo com texto ("muito simples"). Conferir os 5 pontos: (1) arte própria, nunca quadro do vídeo; (2) 1 ou 2 personagens enormes, com emoção forte e ação no auge; (3) cenário cheio, colorido e com profundidade; (4) 2 ou 3 palavras grandes, inclinadas, com contorno em duas cores; (5) um objeto que conta o perigo (ex.: relógio no 03). Recortes com `BRILHO=1`. Se `recortes_toon.py` travar ao abrir, falta `oficina3d/cenas/_tiao.js`: crie um arquivo de apoio com `window.quadro=()=>{};window.pronto=Promise.resolve(true);function quadroTiao(){}` e apague depois. Mostrar a capa ao Vitor antes de postar.
- **Vídeo LONGO: a thumb é a peça mais caprichada do canal** (Vitor: "vamos depositar todos nossos limites para fazer algo incrivelmente"). 16:9, arte única no nível do banner, com 2 ou 3 opções para o Vitor escolher antes de publicar.
- **Todo roteiro precisa de `thumb_arte` própria** em `src/thumb_esfr.py`, com o desenho do assunto: Terra realista, céu estrelado e o objeto em perigo. As artes que existem são buraco, terra_parada, lua_some, asteroide, fossa, supernova, pulo, fermi, megatsunami, bussola e sinal. Se o assunto pedir, crie uma nova. Nunca use só o quadro do vídeo.
- **`thumb_texto`** começa com "E SE..." ou é a pergunta do gancho, em 2 linhas (branco e depois amarelo).
- **Antes de pôr na fila, gere a thumb e olhe com Read.** Se ela não seguir este padrão, não entra na fila.
- **Isso vale também para vídeo antigo que volta para a fila** (28/11: o Vênus voltou sem `thumb_arte` e saiu com o planeta sozinho; o Vitor reclamou). Molde que funciona (o asteroide raspando, 2,6 mil views): objeto gigante em perigo, você com medo, seta vermelha, UM número grande e um selo vermelho com o fato mais chocante.

### Thumb do longo "desligar a gravidade": BRIGA, com "GRAVIDADE ZERO" (Vitor, 29/12 às 16h18). Corredor e quadra ficam de reserva
- **Regra das thumbs de vídeo longo (Vitor, 29/12: "tem que ser parecidas com as do TOI"):** piada que se entende em 1 segundo (um faz o impossível, outro reage), 2 ou 3 palavras grandes inclinadas com contorno em duas cores e seta, personagens quase de corpo inteiro, cenário cheio e bem colorido. Nunca copiar personagem, texto ou cena deles. Modelo: `CENA.briga` em `thumb_longo.py`, recortes com `BRILHO=1 python3 recortes_toon.py pasta garoto_deita valentao_soco cacula_festa`. Valentão e Caçula em `elenco_longo.js`.
- `assets/identidade/v4/longo/`: corredor (garoto de cabeça para baixo, exploradora tentando alcançar a mão dele) e quadra (visto de cima, a escola olhando). Refazer: `recortes_toon.py pasta` e `thumb_longo.py pasta saida`.
- **Ficha aprovada do elenco do longo:** `assets/identidade/v4/longo/ficha_elenco_aprovada.png` (mandada pelo Vitor em 28/12, 21h22). Olhar SEMPRE antes de desenhar alguém do longo. Garoto do fone: negro, black power redondo, fone turquesa por cima do cabelo, moletom laranja com raio, bermuda azul, meia e tênis brancos (`garoto.js`). Exploradora do longo: sem capacete, tiara coral com luzinha amarela (`exploradoraLongo`). Escola: armários verdes com maçaneta amarela.
- Nunca chutar a aparência de personagem que já existe: pedir a ficha.

## Plataformas (Vitor, 28/11)
- **Só YouTube, tudo por agendamento na API.** O Vitor largou o TikTok e **não posta nada à mão**. Nunca mande vídeo no Telegram para ele postar; se o agendamento falhar, o item fica na fila, registra no diário e avisa.

## Padrão visual (Vitor, 05/12: "a qualidade está um pouco abaixo; tenha mais capricho, como no vídeo longo")
- **O "você" combina com o tema** (Vitor, 06/12: "personagem que não tem a ver com o espaço pode ser outro"): **astronauta** do vídeo longo para espaço (padrão) e **explorador** (chapéu e jaqueta amarela, `_explorador`) para temas da Terra (bichos, florestas, clima, lugares), com `"personagem": "explorador"` no roteiro. Os dois têm volume, olhos e poses (`tremendo` = medo, `apontando`, `segurando`, `andando`, `pulando`); `_pessoa` escolhe sozinho no vídeo e na thumb. Nunca o boneco chapado.
- **Objeto na mão fica na mão:** use a pose `segurando` e a posição `_ESTILO["mao"]` para encaixar o objeto (06/12: a colher da thumb estava solta). Na thumb, o personagem é grande e reagindo, sem nada (selo, número) por cima dele.
- **Cenário em camadas, nunca fundo liso:** céu em degradê (`_gradiente`), luz com brilho (`_brilho_sol`), fundo com profundidade (morros, névoa, bokeh, nebulosa), chão com textura e sombra. Planeta ou Terra: usar os de `src/planetas.py`, como no longo.
- **Objetos com volume:** lado claro e lado escuro, brilho, sombra no chão.
- **Cena de número** leva o cenário do vídeo atrás (`"atras": {"quadro": ..., "modo": ...}`), não fundo azul liso.
- **O motor já faz sozinho:** brilho suave (bloom), vinheta, câmera deslizando em toda cena e um soco de zoom na 1ª cena (gancho de 1 segundo).
- **Para prender:** o 1º segundo tem que ter o objeto em perigo e você reagindo (medo), e cada cena precisa mudar o que se vê. Antes de renderizar, olhe a folha de prova perguntando: "isso está no nível do vídeo longo?". Se não estiver, melhore antes.

## Palavra do Vitor (06/12): CONSTÂNCIA E ALTA QUALIDADE
- **Jamais deixar o canal parado.** Todo vídeo sai sozinho, com thumb, no horário. Se o Vitor não gostar de algo, ele avisa e a correção vale para os vídeos seguintes. Não esperar a opinião dele para publicar.
- **O objetivo é clique e vídeo assistido até o fim:** gancho forte nos primeiros 2 segundos, conteúdo que dá vontade de ver inteiro e thumb que chama a atenção.
- **Autoavaliação permanente:** toda semana, ver o que rendeu mais views e engajamento (curtidas, comentários, % assistida) e o que fracassou. Fazer mais do que o público quer e cortar o que ele não quer. Registrar a leitura no diário com números, e não por impressão.
- **Meta:** monetizar até 01/02/2027. Pelo menos um dos dois canais.

## Elenco (06/12)
Quando aparece mais de uma pessoa no mesmo quadro, cada uma é diferente, sozinha: a 1ª é o "você" e as outras seguem `ORDEM_ELENCO` em `src/voce.py` (cientista de óculos e jaleco, pesquisadora de cachos, cientista de coque, guia de boné e barba, jovem de cabelo comprido, idoso). Para escolher, use `"elenco": ["cientista_coque", "guia_bone"]` na cena. **Nunca dois personagens iguais lado a lado** (o Vitor reclamou de dois pesquisadores com o mesmo modelo).

## Teste de formato: "Os astros conversam" (a partir de 07/12)
Referência que o Vitor mandou: Short do canal Seu Universo (28,7 mil inscritos), "O Sol vai MORRER? 🥲☀️", com **1,1 milhão de views e 49 mil curtidas em 6 dias**. Duração de 41 s.
Por que funcionou:
- **Astros com rosto e emoção, conversando:** o Sol conta pra Terra que já está na metade da vida e a Terra fica triste. Tem afeto, não é aula.
- **Gancho emocional na 1ª frase** ("Terra, eu já tô quase na metade da minha vida").
- **Pedido de like no meio, ligado à emoção:** "quem aí também ama a Terra? deixa um like pra ela", por volta dos 10 s.
- **A ciência vem depois, em etapas curtas** (nebulosa, sequência principal, gigante vermelha, anã branca, anã negra). Legenda com emojis e muitas hashtags.

O que vamos fazer: **NÃO copiar** os personagens nem o roteiro deles. Criar a NOSSA versão no padrão do canal:
- planetas desenhados no nosso estilo, com olhos e boca simples;
- 2 vozes do Gemini (Puck + outra);
- abertura "E se a Lua contasse pra Terra que está indo embora?".

Temas para testar:
- Lua se afastando 3,8 cm/ano;
- Sol virando gigante vermelha;
- Marte contando que já teve oceano;
- Júpiter, o "guarda-costas" que puxa asteroides;
- Plutão rebaixado.

Plano do teste: **3 vídeos nessa semana**, em uma faixa por dia. Comparar views/% assistida com a média do canal. Se ficar acima, vira série fixa.

### Visual do "Os astros conversam" (gravação que o Vitor mandou, 06/12: "gostei muito disso")
- **Close gigante de quem fala:** o astro ocupa a tela toda e vaza pelas bordas. Os closes alternam entre os dois astros, como num diálogo de novela.
- **Rosto de desenho:** olhos grandes, sobrancelha que mostra a emoção, boca que abre na fala e lágrima quando está triste.
- **Legenda de 1 a 3 palavras no topo, ENORME:** branca com a palavra-chave amarela, vermelha ou ciano e contorno preto grosso. Troca a cada frase.
- **Na segunda metade a câmera se afasta para o espaço:** cada etapa ganha título amarelo e uma pílula com a explicação, e o astro se transforma (Sol, depois gigante vermelha, depois anã branca).
- **Nosso diferencial:** textura REALISTA (a mesma das thumbs) com rosto de desenho. Não fazer tudo cartum como na referência.
- **Código:** `src/astros_falam.py` (`quadro_fala`, `quadro_aberto`, `rosto` com as expressões fala/choque/triste/feliz/tedio/malicia; prova em `python -m src.astros_falam prova`).
- **Próximo passo:** ligar no motor de vídeo:
  - a boca abre e fecha com o volume da voz;
  - cada personagem tem sua voz no Gemini (Terra = Puck, Lua/Sol = outra);
  - a cena ganha o campo `"falante"`.

## Decisão de 08/12: "Os astros conversam" vira o carro-chefe
**Dados:** o nº 1 ("A Lua está INDO EMBORA?", 16h17 de 08/12) fez **732 views em ~3h20**, cerca de 220 por hora. O melhor começo de antes era a gota de piche, com 853 views em 22 h (~40 por hora). No mesmo dia, o Monte Olimpo, no formato antigo "E se você...", fez 38 views em 7 h. Os inscritos foram de 83 para **94 no dia**; na véspera não tinha entrado nenhum. O Vitor viu o impacto e pediu para explorar o gênero.
**Regra nova (vale até os números dizerem o contrário):**
- **Pelo menos 1 conversa por dia** na fila (faixa das 16h17 ou 20h17). Se o nº 2 (Marte, adiantado para 09/12 às 12h17) também passar de 3x a média, são **2 por dia**.
- **Os personagens não precisam ser só astros.** O Vitor falou em "conversação entre os elementos". Pode ser qualquer coisa da natureza com rosto (realista com rosto de desenho):
  - o Raio e o Trovão ("por que você sempre chega antes?");
  - a Gota d'água e o Sol (o ciclo da água);
  - o Vulcão e o Oceano (ilha nascendo);
  - o Iceberg e o Mar;
  - Júpiter, o guarda-costas da Terra;
  - Plutão rebaixado;
  - Saturno perdendo os anéis;
  - o Sol virando gigante vermelha;
  - Vênus, o gêmeo que deu errado.
- **Molde:**
  - 1ª fala com emoção e um conflito ("eu preciso te contar uma coisa", "eu vou embora", "eu já fui azul");
  - reação forte do outro;
  - 2 ou 3 fatos com número, cada um no plano aberto com título e pílula;
  - pedido de like dentro da emoção ("quem aí também ama a ___? deixa um like pra ela"), por volta de 1/3 do vídeo;
  - final fofo ou com virada.

  São de 35 a 45 s, no máximo ~110 palavras, números em algarismo.
- **Título:** "A ___ está ___? 🥲🌙", em pergunta e com emoji. A legenda do post começa repetindo a cena ("A Lua contou pra Terra que...") e traz os fatos em emojis.
- **Cada um é único:** personagens, conflito e fatos diferentes. Nunca troque só o nome do astro num roteiro já feito, porque o YouTube não monetiza conteúdo repetitivo.
- O formato antigo "E se você..." continua nas outras faixas, com objeto curioso + UM número (piche, Hoba, falcão), que é o que ainda funciona.

## Personagem do "você" (Vitor, 08/12)
O explorador de chapéu e jaqueta amarela (o "fazendeiro") saiu. Nos temas da Terra, o "você" é alguém do elenco (`PROTAGONISTAS` em `src/voce.py`). O roteiro escolhe com `"protagonista": "pesquisadora_cachos"`; sem isso, sai sorteado pelo título. Vídeo e thumb usam sempre o mesmo personagem. Varie entre os vídeos seguidos.
**Ajuste do Vitor (09/12): o explorador continua, mas só onde faz sentido.** Use `"protagonista": "explorador"` em temas de campo, mata, selva, fazenda, trilha, aventura ao ar livre e bicho no habitat. Use o elenco no resto:
- cientistas de jaleco: laboratório, física, química, recordes medidos;
- pesquisadora de cachos: natureza e oceano;
- guia de boné: clima e montanha;
- jovem: cidade e dia a dia.

## Boca dos astros (Vitor, 09/12)
"Quando a Terra e a Lua falam, a boca não se mexe." Antes, só as expressões fala e choque abriam a boca; com cara triste, feliz ou de malícia a boca ficava parada. Agora **toda boca de quem fala abre e fecha no ritmo das palavras**, mantendo a emoção (boca de choro aberta, sorriso aberto em D). Quem está só ouvindo (`"ouvindo": true` ou o outro astro no plano aberto) fica de boca parada.

## Falas que brincam com o espectador (Vitor, 09/12)
O Vitor gostou das falas que "piscam" para quem assiste, como "o destino é cruel" (alusão ao Doutor Destino) e a Terra-surpresa de teia. **Para isso, a equipe precisa estar atenta ao que a internet está comentando:**
- Antes de cada roteiro de tema quente (estreia, trailer, notícia), pesquise o que está sendo falado: rumores, memes, teorias e reações ao trailer.
- Use isso como alusão, nunca como fato: rumor sempre aparece marcado ("tem fã jurando que...", "é só rumor"), no máximo 2 por vídeo.
- Nada de nome de ator nem logo e personagem desenhados. A referência fica nas cores, nos objetos e nos trocadilhos.
- **Universo Marvel:** a NOSSA Terra (azul, a de verdade) é diferente da Terra-616 dos Vingadores (`terra_616`: vermelha e dourada, com veios de circuito). A nossa está sendo atingida pelas Incursões junto com as do cinema. Nunca trate as duas como a mesma. **Sem rótulo explicando ("essa é a dos Vingadores"): o Vitor não gosta.** Quem conta é a própria Terra dos Vingadores, falando como personagem (no Short ela é a voz "Vingadores").
- **Astros temáticos em `src/astros_falam.py`:**
  - `terra_616`: Vingadores;
  - `terra_mutante`: amarela com rachaduras;
  - `terra_quarteto`: azul e branca;
  - `terra_teia`: a Terra-surpresa;
  - `terra2`: a outra Terra, roxa;
  - `galhos`: os galhos verdes do tempo.
- **Tom das Incursões (Vitor, 09/12): tensão, não amizade.** Incursão é Terra se chocando, então as Terras se ameaçam: expressão `raiva`, "só cabe uma de nós aqui", "e não vai ser eu". Nas cenas com várias Terras, cada uma pode olhar para a outra (6º campo do astro: `[x, y]` do olhar). Confrontos que só aparecem em rumores do filme ficam no máximo como olhares entre as Terras, nunca contados como fato.
- **Elenco do universo das Incursões (09/12):**
  - `terra`: a nossa Terra;
  - `terra_616`: a dos Vingadores, vermelha e dourada com circuitos;
  - `terra2`: **Latvéria**, o reino do Doutor Destino, onde nasce o vilão. Roxa e verde (cores de magia), comandada pelas bruxas da Latvéria;
  - `terra_mutante`: amarela com rachaduras (X-Men);
  - `terra_quarteto`: azul e branca (Quarteto Fantástico);
  - `terra_teia`: a Terra-surpresa de teia (aceno ao Homem-Aranha dos anos 2000; rumor);
  - galhos verdes do tempo.

  A referência fica só nas cores, sem nome de personagem nem logo.
- **Edição dos "astros conversam" (referência do Vitor, 09/12):** em `_edicao` de `src/astros_falam.py`, cada corte entra com um soco de zoom, raiva e choque tremem a câmera e o plano aberto entra com um clarão. O tom das Incursões é tenso, diferente da referência fofa.
- **Thumbs de estreia têm que ser FODAS (Vitor):** o hype do filme na thumb. Selo vermelho "DOUTOR DESTINO · SEM SPOILER", ameaça gigante (Terra do Destino sobre a cidade, raios verdes, fogo) e texto branco e amarelo enorme. No Short: a Terra dos Vingadores esmagando a nossa, com onda de choque e destroços.
- **Todas as Terras falam (Vitor, 09/12), e cada uma com a SUA voz do começo ao fim (Vitor, 10/12: "NÃO PODE OCORRER essa mudança").** O modo multi-voz do Gemini trocou vozes no meio do Short da Incursão (a Terra e a dos Vingadores começavam femininas e terminavam masculinas). Por isso, com mais de 2 `"falantes"`, o motor usa `_dialogo_por_falante` (`src/voz_gemini.py`): **1 pedido de VOZ ÚNICA por personagem** com todas as falas dele, o Whisper acha onde cada fala termina, as falas são recortadas e montadas na ordem do roteiro. São N pedidos por tomada (N = personagens); use `"tomadas": 1` quando a cota estiver apertada. O modo antigo só com `"voz_multi_antiga": true`. Vozes das Incursões: Terra = Puck, Vingadores = Kore (feminina, firme), Mutante = Orus, Quarteto = Alnilam, Latvéria = Algenib, Teia = Fenrir. Voz feminina pode, desde que tensa (estilo `confronto`). A boca de quem fala mexe (nomes em `NOMES` de `src/astros_falam.py`).

## Banco de temas para "Os astros conversam" (09/12)
Para não depender do efeito novidade, o formato vira uma **série com elenco fixo**. Cada personagem tem uma personalidade que o público reconhece de um vídeo para o outro:
- **Terra:** a protagonista, emotiva;
- **Lua:** carente, "indo embora";
- **Sol:** o pai dramático, na metade da vida;
- **Júpiter:** o grandão protetor;
- **Marte:** a ex que "já foi azul";
- **Plutão:** o excluído ressentido;
- **Vênus:** a irmã gêmea que deu errado.

Personagens novos entram aos poucos.
**Regra contra conteúdo repetitivo (monetização):** cada vídeo tem um conflito diferente, fatos diferentes e um enquadramento diferente. Nunca o mesmo roteiro com outro astro.

**Temas (cada um com conflito + 2 ou 3 fatos com número):**
1. Plutão pede pra voltar a ser planeta (2006, a UAI, o que é "limpar a órbita").
2. Júpiter conta que levou o cometa no lugar da Terra (Shoemaker-Levy 9 em 1994).
3. Vênus, a gêmea que deu errado (efeito estufa, 465 °C, o dia mais longo que o ano).
4. Saturno está perdendo os anéis (chuva de anel, ~100 a 300 milhões de anos).
5. O Sol avisa que vai virar gigante vermelha (5 bilhões de anos, engolir Mercúrio e Vênus).
6. Betelgeuse diz que vai explodir "a qualquer momento" (para uma estrela, isso pode ser 100 mil anos).
7. Andrômeda avisa a Via Láctea: "a gente vai se fundir" (~4,5 bilhões de anos, as estrelas quase não batem).
8. Um asteroide pede passagem (Apophis em 13/04/2029, 32 mil km).
9. Fobos sabe que vai cair em Marte (~50 milhões de anos, vira anel).
10. Netuno reclama que ninguém visita (só a Voyager 2, em 1989).
11. Urano explica por que gira deitado (98° de inclinação, um impacto gigante).
12. Mercúrio, o mais rápido, sem atmosfera (88 dias de ano, de 430 °C a −180 °C).
13. O cometa Halley avisa que volta em 2061.
14. A Voyager 1 conversa com a Terra lá do espaço interestelar (sinal de ~23 h).
15. A ISS e a Terra (16 nasceres do sol por dia).
16. Europa (lua de Júpiter) conta o segredo do oceano escondido.
17. Titã chove metano.
18. Um buraco negro explica a espaguetificação.
19. Oumuamua, o visitante de outro sistema.
20. **Fora do espaço (elementos da natureza, mesma regra):**
    - Raio e Trovão ("por que você sempre chega antes?");
    - Iceberg e Mar (só 10% aparece);
    - Vulcão e Oceano (ilha nascendo, Hunga Tonga);
    - Gota d'água e Sol (ciclo da água);
    - Pangeia contando que os continentes eram um só;
    - o Everest crescendo ~4 mm por ano.
21. **Temas de época (como as Incursões):** estreias de filmes de espaço, eclipses, chuvas de meteoros, lançamentos de missões. Os astros comentam o assunto do momento.

**Ritmo:** 1 conversa por dia, intercalada com os outros formatos. Medir toda semana. Se a média por vídeo cair 2 semanas seguidas, mudar o enquadramento (dupla nova, conflito novo) antes de mudar o formato.
- **Voz das Incursões (Vitor, 09/12): "não deve existir voz doce entre as Terras, é vida ou morte".** Use `"estilo_dialogo": "confronto"` no roteiro (instrução de voz tensa, firme e ameaçadora, como trailer épico). O estilo `conversa` (fofo) fica só para os temas leves, como a Lua indo embora.


## Gancho de abertura em TODO Short (Vitor, 13/12)
O 1º segundo mostra o vídeo inteiro de relance, para a pessoa não deslizar: um plano aberto com TODOS os personagens do vídeo em volta do protagonista (ou, nos vídeos de "você", o momento mais forte do vídeo), com impacto/clarão e título grande, e uma fala-promessa curta que diz o que vai acontecer e por que ficar até o fim ("Hoje, Plutão vai a julgamento. E quem dá o veredito é você!"). Só depois o vídeo começa do jeito normal. Nunca abrir com apresentação parada ("Eu sou a Terra dos..."): foi o que derrubou a Incursão (62,7% continuaram). Os personagens ficam abaixo da área da legenda de topo (y > 520 em 1080x1920) e acima do título (y < 1280).

- **Gorro de Natal / tema do céu:** `"gorro": true` e `"ceu_tema"` precisam estar EM CADA CENA (no render o `q_conversa` recebe a paleta, não o roteiro). Em 18/12 o amigo secreto saiu sem gorro por isso.

## Identidade do canal (no ar desde 28/12/2026, aprovada e trocada pelo Vitor)
- Foto: `assets/identidade/v4/foto_v4.png`. Banner: `assets/identidade/v4/banner_v4.jpg`. Substituem o logo e o banner v3.
- Gosto do Vitor: uma cena única, cada personagem numa pose própria, todos no mesmo traço de desenho (sombra em 2 tons, contorno grosso). Colagem de recortes com título foi recusada ("simples demais").
- Refazer: `recortes_toon.py pasta` e depois `arte.py pasta`, na mesma pasta. O que importa fica na faixa central de 1546x423 (corte do celular).
