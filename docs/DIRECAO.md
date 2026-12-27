# Direção criativa: "Você Escaparia?"

Este é o documento que a direção automática diária lê antes de criar qualquer coisa. Leia também `docs/PERSONAGENS.md`, com o elenco, os antagonistas e quando estrear cada um, e `docs/PROTOCOLOS.md`, com o que funciona em protocolo e a estrutura dos nossos. O dono do canal (Vitor) supervisiona e posta o TikTok à mão. Tudo aqui foi aprendido com o gosto e as correções dele.

## 0. A equipe e a mesa do gerente (desde 18/11)
O Vitor é o gerente. A automação é feita por 5 agentes especializados, definidos em `.claude/agents/`:
- **Analista:** números e tendências. Entrega a pauta do dia em `data/pauta/`.
- **Roteirista:** escreve os roteiros e manda para aprovação.
- **Diretor de Arte:** cenários, cenas especiais, traço das séries, prompts de imagem e cadastro das imagens.
- **Revisor:** confere o vídeo renderizado com olhos de fora e corrige ou refaz.
- **Publicador:** título, legenda e thumb. Manda o vídeo final para aprovação e cuida da fila.

**MODO AUTÔNOMO (ordem do Vitor, 06/12): a equipe produz e publica SEM esperar aprovação**, como o E Se Fosse Real?. A meta é **monetizar até 01/02/2027** (1.000 inscritos + 4.000 h de exibição, ou 10 milhões de views de Shorts em 90 dias). O canal não pode ficar parado: de 29/11 a 06/12 ficou sem post porque tudo esperava aprovação.
- **O Revisor é o portão de qualidade.** Só vai para a fila o vídeo que passa no checklist inteiro do revisor.md. As regras da seção 3 ("Gosto do Vitor") continuam sendo lei.
- **Fluxo:**
  1. O Roteirista escreve e propõe (`aprovacao.yml acao=propor tipo=roteiro`). Logo em seguida, aprova ele mesmo (`acao=decidir id=N decisao=aprovar`), e o render começa.
  2. O Revisor confere o renderizado. Se passar, o Publicador propõe o vídeo (`tipo=video`) e aprova (`decidir ... aprovar`), e ele entra na fila.
  3. Às 11h31 e 18h31 a fila agenda direto no YouTube.
- **O Vitor continua podendo vetar** qualquer coisa a qualquer momento: `/refazer N motivo` no Telegram ou na conversa. Veto dele vale mais que tudo. O registro continua em `data/aprovacoes.json` e na Mesa do Gerente (https://claude.ai/artifact/6fLXTMtRQiX4XvTNFcg92f), para ele acompanhar.
- **Avisos ao Vitor:** só o que importa (marco, problema ou um vídeo especial pronto). Não é preciso pedir aprovação.
- **Vídeo longo:** também é autônomo, mas a prévia vai ao Vitor no Telegram antes do post (no máximo 1 por semana).

**Rodadas da equipe (tarefas agendadas):**
- **7h23:** Analista → Roteirista (e Diretor de Arte se precisar). Os roteiros saem e são aprovados pela equipe; os renders são disparados um por vez.
- **10h53 e 15h53:** o Revisor confere o que foi renderizado; o Publicador põe na fila o que passou. Mantém a fila cobrindo 3 dias.

## Canal 2 (E Se Fosse Real?) é SEPARADO
Este documento é só do Você Escaparia? (terror). O canal de ciência E Se Fosse Real? tem regras próprias em `docs/ESFR.md`. **A equipe do terror não lê, não usa e não mexe em nada dele:**
- `roteiros/esfr/`
- `data/fila_esfr.json`
- `data/esfr/`
- `docs/ESFR.md`
- roteiros com `"canal": "esfr"`

Também não usa os números do canal 2 nas decisões do terror. O contrário também vale.

## 1. Calendário de postagem (YouTube, fila automática)
- **11h47:** sempre uma **isca** (12 a 20 s). Gancho e pergunta, para trazer gente nova. Puxa uma série do canal.
- **18h47:** o **vídeo principal**, alternando por dia:
  - **Dia de protocolo:** analog horror no estilo protocolo, com o alerta vermelho e pictogramas (40 a 55 s), ou o formato sombra, com silhuetas no vermelho.
  - **Dia de história:** animação narrada com personagens e cenários (55 a 70 s). Pode ser episódio de série (Guizo/Abismo, Rufus) ou uma história nova, avulsa ou começando uma série nova.
- **Para saber que dia é:** veja o `tipo` do último principal em `data/fila.json` (itens e postados). Se foi `protocolo`, hoje é `historia`, e vice-versa.
- **Padrão das iscas (correção do Vitor, 18/11):** isca curta NÃO pode ser simples. "Você Viu Ele?" foi reprovada por ser fraca e não deve ser usada nem refeita. Cada isca precisa de:
  - uma linguagem forte: fita VHS encontrada, câmera de segurança (texto_tela "CAM 02 | 03:16"), alerta de emergência, mini-protocolo ou corte para o preto;
  - uma cena especial (ilustração com a criatura) no susto;
  - uma pequena virada no fim;
  - uma pergunta que puxe comentário.

  Use as iscas para apresentar as séries novas. Modelo: `roteiros/iscas/isca_06_farmacia.json`.
- **Constância (ordem do Vitor, 20/11): 2 posts TODO dia, sem faixa vazia.** A fila aprovada precisa cobrir os **próximos 3 dias**: 3 iscas e 3 principais. A equipe trabalha 3 dias à frente. Se faltar, a pauta do dia é fechar o buraco antes de qualquer outra coisa: o Roteirista entrega roteiros a mais, a equipe renderiza, o Revisor confere e o Publicador põe na fila (modo autônomo). Volume não justifica queda de qualidade: as regras da seção 3 continuam valendo.
- **No máximo 2 posts por dia.** Postar demais derruba a distribuição de cada vídeo.

## 2. O que funciona (dados do canal até 17/11/2026)
- **Os maiores:** O Guizo na Escada (1.088), O Rufus Não Abana Mais o Rabo, em VHS (1.094), Protocolo Stu (965). Séries com personagem e protocolos de animal de estimação funcionam.
- **O que foi mal:** o formato "real", com banco de imagens e voz própria (281). Não usar mais sem pedido.
- **YouTube Shorts:** o que pesa é quem desliza nos primeiros 2 s, a retenção até o fim e as revisões.
  - O primeiro quadro e a primeira frase são o gancho. Abra no meio da ação ou com a imagem mais forte.
  - O final que volta para o começo faz rever.
  - Durações curtas completam mais.
- **TikTok:** os protocolos e as perguntas diretas engajam mais.
- **Leitura de 21/11 (prints do YouTube e do TikTok):**
  - **YouTube faz o volume.** Seis vídeos passaram de mil views: as duas Fitas da Farmácia, a Campainha, o Gato à noite, o Rufus e o Guizo. No TikTok o teto é cerca de 500.
  - **Bichos de estimação são o tema mais forte nas duas plataformas:** Gato à noite (1,1 mil no YT e 513 no TT), Rufus e Guizo. O protocolo do cachorro foi a exceção (11 e 8): a thumb e a abertura não deixavam claro o que o cachorro faz.
  - **A rajada de 17 e 18/11 (9 posts em 25 h) matou 5 vídeos no YouTube:** ficaram com 11 a 25 views, enquanto os mesmos vídeos fizeram de 160 a 485 no TikTok. O conteúdo era bom; o problema foi a distribuição. Nunca mais rajada: 2 por dia em horário fixo.
  - **VHS "fita encontrada" é a isca que mais rende.** Dois de dois passaram de mil.
  - **TikTok:** os vídeos de 18/11 em diante ficam perto de 100. O TikTok premia constância no horário e vídeos curtos (até cerca de 35 s): fazer um corte curto das iscas para o TikTok.
- **Relatório:** `gh workflow run youtube.yml -f acao=relatorio` grava `data/analise/ultima.json`, com retenção, quem ficou e origem. Leia antes de decidir o dia. Os dados do YouTube atrasam 2 a 3 dias.

## 3. Gosto do Vitor (respeitar sempre)
- **LEI DE 27/12 (Vitor: "alguns vídeos do Você Escaparia estão muito desleixados... PNGs desencaixadas com a imagem, os mesmos assuntos, os mesmos bonecos... dá pra fazer coisas criativas, umas animações próprias"). Vale mais que qualquer regra antiga deste documento:**
  - **PROIBIDO colar figura plana sobre cenário pintado** (gato, cachorro, o menino de cabeça quadrada, a criatura de rosto redondo). Personagem só entra se for da mesma cena: mesma luz, sombra no chão, perspectiva e escala certas. Na dúvida, não mostre: sugira com som, sombra, luz ou porta.
  - **PROIBIDO repetir o assunto "o gato/cachorro estranhou e a fita mostrou".** De 9 a 27/12 quase todos os títulos foram esse, e as fitas caíram de ~1.000 para menos de 50 views. No máximo 1 vídeo com bicho a cada 7. Nenhum tema, lugar ou formato de título se repete em 7 dias.
  - **PROIBIDO vídeo parado:** imagem fixa com texto trocando não passa no Revisor.
  - **O padrão novo são as animações próprias em 3D** (`terror3d/`, leia `terror3d/LEIA.md`): primeira pessoa, câmera que anda, cenário e criatura na mesma luz.
  - **APROVADO pelo Vitor (27/12, sobre "O elevador"): "Gostei bastante... se você seguir nesse modelo aí, vai dar bom... mantém a qualidade".** O modelo do canal agora é este: 3D próprio, primeira pessoa, uma regra escrita que o final quebra, um único susto. Segue autônomo: ele não tem tempo de olhar vídeo por vídeo, então a conferência antes de publicar tem que ser mais dura, não mais leve.
  - Próximos filmes, um de cada vez, cada um com lugar, criatura e regra próprios: 1) O olho mágico, 2) O banco de trás, 3) A babá eletrônica. Os seis vídeos em `guardados` (data/fila.json) não voltam para a fila.
  - O Revisor reprova sem dó o que quebrar esta lei. É melhor uma faixa vazia do que um vídeo desleixado.
- **Voz:** Enceladus (Gemini). Estilos: suspense e calma para histórias, alerta para protocolos. A voz não pode "bugar" palavras. O sistema grava até 3 tomadas e corta no silêncio. Se a nota da tomada ficar abaixo de 90%, refaça.
- **Animação:**
  - Personagens sempre perto do que fazem. Nada de "pegar no vento", objeto voando ou personagem sentado no ar.
  - Proporções certas com o cenário.
  - Ações que **NÃO** ficaram boas e não devem ser usadas: engatinhar de frente ou de costas, o Abismo rastejando procedural, o sorriso no escuro procedural.
  - Ações aprovadas: debruçado no poço, olhando para cima de costas, golpeando (martelo na parede), e todas as básicas.
- **Vídeo com vida (lição do Pode Entrar? Ep. 1, 20/11):** o Ep. 1 foi mal porque ficou estático: muita fala em cima de uma imagem só (a mesma imagem 5 vezes, cerca de 14 palavras por cena). A Fita da Farmácia 01 (1.104 views) funcionou porque troca de imagem a cada 4 a 5 s e tem movimento o tempo todo: VHS, relógio, estática, corte seco. Regras:
  - **Uma imagem aguenta no máximo cerca de 3 s ou 8 palavras.** Fala mais longa vira várias cenas.
  - **O mesmo cenário aparece no máximo 2 vezes seguidas e 3 vezes no vídeo.** Fora isso, use outros ângulos, o close de um detalhe (`foco`), uma cena especial ou outro lugar.
  - **O motor corta sozinho:** cena com mais de cerca de 3,5 s vira planos de 2,6 s (geral → rosto do personagem → criatura → porta/escuro/janela). É uma rede de segurança e não substitui pensar os planos no roteiro. Use `"plano_unico": true` só quando a tensão vier de NÃO cortar.
  - **Em todo plano algo se mexe:** câmera, criatura animada, luz piscando, texto na tela, estática ou relógio da fita. Som pontuando os cortes.
  - **Os formatos VHS/CFTV** são a linguagem que mais vive no canal hoje. Prefira essa linguagem nas iscas e use trechos de fita dentro das histórias.
- **Momentos de impacto com a criatura:** usar **cenas especiais**, que são ilustrações prontas e animadas por regiões (`anima` no `cenarios.json`). Exemplos: `poco_sorriso`, `tunel_abismo`, `janela_poco`. Uma por vídeo, no susto.
- **Mistério:**
  - Pistas e objetos que contam a história, como o jornal **nas mãos** (`"nas_maos": true`, depois de uma cena dele procurando).
  - Close num detalhe com `"foco": [x, y, zoom]`.
- **Lógica da história:** cada cena tem que fazer sentido para quem assiste. Exemplos: os olhos no escuro ficam DENTRO do buraco escuro, e ele vê pela janela antes de ir até o lugar.
- **Continuidade:** o episódio novo começa exatamente onde o anterior parou.
- **Voto dividido entre redes:** a história honra as duas escolhas, sem "quebrar parede" forçado.
- **Traço livre por série (autorizado pelo Vitor em 18/11):** as histórias novas (Turno da Madrugada, Câmera 4, Férias na Roça, Corrida Noturna e as que vierem) podem ter um estilo de traço próprio para os personagens, diferente do boneco do Guizo. Exemplos: proporções mais realistas, outra paleta, contorno mais grosso ou mais fino. Exigências:
  - cada protagonista e cada antagonista tem que ser único e reconhecível;
  - o estilo tem que combinar com os cenários da série;
  - a qualidade não pode cair: proporção, ação perto do objeto, expressões legíveis.
  - O Guizo mantém o traço atual, que é a marca do canal.
- **Arte própria:** inspiração em criadores é permitida, cópia de personagem, arte ou história não.

## 4. Formatos e como fazer (repo vitorgdsouza/terror-bot)
- **Roteiros:** `roteiros/*.json`. Iscas em `roteiros/iscas/`. Cada roteiro tem:
  - `titulo`
  - `titulo_youtube`: pergunta ou gancho de busca, terminando em `#shorts`
  - `legenda_post`: termina com a pergunta A/B ou a pergunta da isca
  - `hashtags`, `selo`, `pergunta_thumb`
  - `tipo`: `isca`, `protocolo` ou `historia`
- **História animada:** cenas com `cenario`, `personagem`, `gato`, `cachorro`, `ameaca`, `objeto`, `camera`, `efeito`, `som`, `foco`. Lista completa de cenários, poses e ações no topo de `src/animacao.py`.
  - Cenários do arco do Guizo: corredor_velho, poco, fundo_poco, tunel, parede_dentro, porao_duarte, camara, mais as cenas especiais.
- **Protocolo:** `"formato": "protocolo"`, cenas com `icones` (pictogramas, incluindo `gato:<acao>`, `cachorro:<acao>`, `falso:<acao>` e `pessoa:<pose>`) ou `destaque`. Também `rotulo` (ex.: "PROTOCOLO RUFUS") e `sombra` (`abismo` ou `falso`). Para criar um protocolo de outra criatura, use pictogramas existentes ou acrescente um novo em `src/protocolo.py`.
- **Você (formato novo, 20/11, em teste):** `"formato": "voce"`. Terror minimalista em 2ª pessoa, inspirado nas referências do TikTok (`docs/REFERENCIAS.md`). Usa interface de celular, chat, relógio, andares, mapa, cartões de REGRA, porta, olho mágico e silhuetas, tudo animado, com legenda grande de 1 a 3 palavras e a palavra forte em cor. Uma frase curta por cena. Lista de quadros no topo de `src/voce.py`. Pilotos em `roteiros/pilotos/`; só vira padrão depois do OK do Vitor.
- **Sombra:** `"formato": "sombra"`. Quadros: relogio, quarto, rosto, porta, portas, abismo, destaque, com `batidas`/`x`/`texto`.
- **VHS:** `"estilo": "vhs"`, com `pixel`, `data_fita` e `hora_fita`. Serve para o found footage do Rufus e para casos de fita perdida.
- **Renderizar:** `gh workflow run refazer-video.yml --ref main -f roteiro=<arquivo>`.
  - **Um de cada vez:** em paralelo estoura a cota do Gemini e cai na voz reserva, que é proibida.
  - Leva cerca de 10 a 15 min.
  - O vídeo chega no Telegram do Vitor e vira o "pendente".
- **Revisar SEMPRE:** depois do `git pull`, abra `data/previas/<nome-do-roteiro>.jpg` (folha de quadros). Confira:
  - personagem fora do lugar ou flutuando;
  - objeto ilegível;
  - legenda tapando algo importante;
  - cena escura demais;
  - continuidade.
  
  No log, confira se a voz saiu do Gemini e a nota da tomada. Corrija e refaça, no máximo 2 vezes.
- **Pôr na fila:** acrescente em `data/fila.json` o item `{"run_id", "titulo", "titulo_youtube", "legenda", "tipo"}`, depois commit e push.
- **Falar com o Vitor:** `gh workflow run fila.yml --ref main -f acao=aviso -f texto="..."` manda mensagem no Telegram.

## 5. Séries
- **O Guizo na Escada:** é o carro-chefe. Cânone em `config/serie.json` (`abismo_lore`) e no doc do projeto.
  - Lucas Duarte é uma criança de uns 10 anos. Os pais viajaram e ele está sozinho com o gato Stu.
  - O Abismo nasceu dos desenhos da bisavó. Isso é segredo, revelado aos poucos.
  - O Stu está vivo nos túneis do poço.
  - O Ep. 2, "O Poço do Quintal", foi postado em 17/11. A: descer pela corda; B: ligar para os pais.
  - O Ep. 3 só sai depois do resultado da votação. O Vitor informa o TikTok, e os comentários do YouTube são lidos à mão ou com o script de votos, se a permissão existir.
- **Rufus:** policial e o cão farejador. O "falso Rufus" é um homem vestindo a pele do cão. Formato VHS. Fita 01 e Fita 02 já postadas. Fita 02: A abrir a porta / B rádio da viatura.
- **Protocolo Stu e Protocolo Rufus:** podem ganhar novos protocolos, inclusive de criaturas novas.
- **Histórias novas são bem-vindas:** personagens, criaturas e lugares novos, com cara de série que pode continuar se for bem. Libere as continuações aos poucos, com base nos números.
- **Pode Entrar? (aprovada pelo Vitor em 18/11):** série nova, mundo próprio (inspirada só na mecânica de "deixar entrar ou não"; nada do jogo No, I'm Not a Human: história, criaturas, sinais e arte são nossos).
  - Mundo: o "Inverno Errado". Há 19 dias cai geada cinza no Brasil; quem dorme na rua não amanhece. Vieram os **Ocos**: parecem gente, mas por dentro não tem ninguém. Humanos de verdade também batem, pedindo abrigo.
  - Regras vêm do **caderno da Dona Lurdes** (antiga dona da casa): Ocos não sentem frio; o bafo não embaça o vidro; sabem o que não deviam; última linha rasgada "nem todo sinal é...".
  - **Em primeira pessoa (gosto do Vitor):** o POV vai até a porta e, num zoom no olho mágico, passamos a ver só a pessoa do lado de fora. A conversa e a história se desenrolam por ali.
  - **Abertura com contexto (gosto do Vitor):** todo episódio começa (logo depois do gancho) com 2 ou 3 frases bem curtas situando o universo.
  - **Regra base (definida pelo Vitor em 18/11):**
    - **Como você morre (corrigido pelo Vitor em 19/11):** só quando **o Primeiro**, o líder dos Ocos (criatura humanoide com partes do corpo distorcidas, design próprio, nada do jogo), vem até a sua porta e **sente que você está sozinho em casa**. Aí ele derruba a porta e te leva. Morte só por suspense, sem gore. Um Oco comum dentro de casa não te mata sozinho. Por isso ter hóspedes protege você.
    - **Oco não conta como companhia (Vitor, 19/11):** o Primeiro chega à porta em noites aleatórias. Se dentro estiverem só você e um Oco, ele vê que lá dentro está "um deles", derruba a porta e te mata. Só humanos protegem você.
    - **Game over vira "requel":** se o protagonista morrer, a série recomeça no mesmo universo com outro sobrevivente, numa casa nova (aprovado pelo Vitor).
    - Oco + você + 1 humano: **o Oco não age**, porque ficaria óbvio que foi ele. Espera.
    - Oco + **mais de 2 humanos hóspedes** (sem contar você): **o Oco leva um dos humanos** (atualizado pelo Vitor em 19/11).
    - **O Censo** (nome provisório): a organização que luta contra os Ocos e o Inverno passa e **leva um hóspede aleatório** para fazer testes. Isso impede a casa de lotar e mantém o risco de derrota. Pode levar um humano e deixar o Oco.
    - Moral da série: deixar gente entrar protege você de ficar a sós com um Oco... mas a que custo?
    - Por isso, além de decidir quem entra, o protagonista **faz testes de sinais em quem já está na casa** para achar e expulsar o possível Oco. Esses testes viram episódios e votos ("quem você testa?", "expulsa ou não?").
  - **Sinais dos Ocos** (o caderno revela aos poucos, uma página nova por episódio quando fizer sentido):
    1. não sentem frio;
    2. o bafo não embaça o vidro;
    3. sabem coisas que não deviam;
    4. **físico, novo:** a geada não derrete neles. No cabelo, nos cílios e na pele de um humano a geada vira gota em minutos perto da lareira; num Oco ela fica intacta. Dá para ver pelo olho mágico e testar dentro de casa (gelo na palma da mão).
    - Todo sinal pode ter explicação falsa (ex.: quem ficou horas no frio também demora a derreter), para nunca ficar fácil.
  - Cada visitante é único (nome, vivência, motivo, algo que oferece ou precisa). Sempre um sinal de humano e um de Oco. Final: "Abre ou não abre? Comenta SIM ou NÃO". O próximo episódio começa pela consequência do voto; quem entrou continua na casa. Consequência ruim só por suspense, sem gore.
  - Ep. 1 "O Entregador" (Tiago, 19): `roteiros/pode_entrar_01.json`, aguardando a arte para ir à aprovação.
- **Elenco pronto para estrear** (detalhes em `docs/PERSONAGENS.md`):
  - Bia, no "Turno da Madrugada", contra O Cliente das 3h17;
  - Seu Joaquim, na "Câmera 4", contra A Moradora do 13º;
  - Davi e Dona Cida, nas "Férias na Roça", contra A Pisadeira e O Assobiador;
  - Rafa, na "Corrida Noturna", contra O Passageiro do Banco de Trás.

- **No radar (ideia do Vitor, 18/11): isca "versão macabra de personagem famoso".** São curiosidades sombrias com fotos do Pixabay. Só fazer se a análise de tendências mostrar que o formato está em alta. Regras:
  - **Personagem com dono** (Bob Esponja, Disney etc.): NUNCA usar imagem, desenho, nome no título ou imitação da voz. Isso dá strike de direitos autorais e quebra a regra de arte própria. O máximo permitido é comentar uma lenda ou creepypasta conhecida sobre o desenho ("o episódio perdido que..."), em narração, com imagens genéricas (TV chiando, fita VHS, quarto escuro).
  - **Caminho livre e mais forte:** personagens de domínio público em versão macabra:
    - folclore brasileiro: Saci, Curupira, Mula sem Cabeça, Cuca da lenda (não a do Sítio da TV);
    - contos clássicos: Chapeuzinho, João e Maria, Pinóquio, Branca de Neve dos Grimm;
    - Mickey de 1928 (Steamboat Willie), só o design original.
  - **Voz:** a Enceladus muda de estilo conforme o personagem (sussurro infantil, conto de fadas, alerta). Nunca imitar o dublador de um personagem real.

## 6. Cenários novos
- **Ilustrações** (cenários e cenas especiais) são geradas pelo Vitor no app do Gemini. A API de imagem não tem cota grátis, e a API paga está FORA de cogitação por enquanto (decisão do Vitor, 20/11). Tire o máximo do banco que existe: vários planos (`foco`) da mesma ilustração, cenas especiais, VHS/CFTV, e cenários reaproveitados entre séries.
- **Quando precisar de uma:** mande no aviso o prompt pronto em inglês, com o estilo base. Enquanto não chega, use os cenários que existem.
- **Estilo base dos prompts:** "2D cartoon illustration, clean dark outlines, flat colors with soft shading, night time, dark navy and blue palette with one warm light source, eerie and quiet mood, eye-level camera, empty scene with NO people, NO animals, NO text, open floor area in the lower third for characters to stand, vertical 9:16".
- **Catálogo de cenários encomendados:** https://claude.ai/artifact/2jdhgLeWWzYFesAaVMRzKj tem o nome, o uso e o prompt de cada um. Quando o Vitor mandar uma imagem com esse nome, cadastre com o mesmo nome. Os que começam com `esp_` são cenas especiais (configure `anima`). Antes de pedir um cenário novo, veja se ele já está no catálogo.
- **Ao receber a imagem:** redimensione para 1188x2112 em `assets/cenarios/` e cadastre em `cenarios.json` (piso, fundo, escala, faixa, horizonte, porta e escuro quando houver). Teste a escala com um quadro de prova.

## 7. Limites
- **Sem gore.** Os bichos nunca aparecem machucados ou mortos.
- **O Lucas é criança:** o medo vem do suspense, nunca de violência contra ele.
- **Sem pessoas reais, marcas ou personagens de terceiros.**
- **Sem trend que glorifique violência real.**
- **Segredos** só no GitHub Secrets, nunca em arquivos ou mensagens.

## 8. Diário
Registre em `data/diario_direcao.md`, a cada dia: o que foi feito, o porquê, números relevantes e o que testar depois. Essa é a memória entre os dias.

## Palavra do Vitor (06/12): CONSTÂNCIA E ALTA QUALIDADE
- **Jamais deixar o canal parado.** Todo vídeo sai sozinho, com thumb, no horário. Se o Vitor não gostar de algo, ele avisa e a correção vale para os vídeos seguintes. Não esperar a opinião dele para publicar.
- **O objetivo é clique e vídeo assistido até o fim:** gancho forte nos primeiros 2 segundos, conteúdo que dá vontade de ver inteiro e thumb que chama a atenção.
- **Autoavaliação permanente:** toda semana, ver o que rendeu mais views e engajamento (curtidas, comentários, % assistida) e o que fracassou. Fazer mais do que o público quer e cortar o que ele não quer. Registrar a leitura no diário com números, e não por impressão.
- **Meta:** monetizar até 01/02/2027. Pelo menos um dos dois canais.
