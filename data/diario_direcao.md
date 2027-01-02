# Diário da direção criativa

## 2026-11-17 (montagem)
- Calendário definido pelo Vitor: 11h47 isca; 18h47 alterna protocolo / história.
- Fila inicial de iscas: Conte as Batidas, Seu Cachorro Abana o Rabo?, Qual Porta Você Abre?, Você Viu Ele? (esta refeita na manhã de 18/11).
- Números: Guizo Ep.1 1.088, Rufus Fita 01 1.094, Protocolo Stu 965, 3 Coisas (real) 281; os 6 postados no fim da tarde de 17/11 ficaram com < 10 views em 12 h (postamos demais no mesmo dia).
- Guizo Ep. 2 "O Poço do Quintal" postado 17/11 à noite (A descer pela corda / B ligar para os pais). Aguardar votos.
- 18/11 é dia de PROTOCOLO (o primeiro principal da fila nova).
- Ideias a testar: protocolo de criatura nova (não só Stu/Rufus); história avulsa nova com cara de série; iscas que fazem rever (detalhe escondido, contar algo).

## 18/11 (madrugada): diagnóstico da queda de views
- **Os 4 primeiros vídeos**, de 16/11 à noite até 17/11 de madrugada, fizeram cerca de 1.000 views cada.
- **Tudo o que saiu a partir das 11h37 de 17/11** ficou com 4 a 8 views. Isso vale tanto para os posts manuais quanto para os do Upload-Post, então a forma de postar não é a causa.
- **Status checado pela API:** todos estão públicos, processados, sem "para crianças" e sem restrição de região.
- **Provável causa:**
  - fim do "teste inicial" que o YouTube dá a canais novos, com a retenção dos primeiros decidindo o resto;
  - 9 Shorts em cerca de 25 h.
- **Plano:**
  - no máximo 2 posts por dia, já garantido pela fila;
  - histórias com 50 a 60 s;
  - gancho visual no 1º segundo;
  - ler a retenção dos vídeos de 1.000 views quando os dados chegarem (19 a 20/11) e ajustar a partir dela.
- Os uploads manuais saíram com idioma pt-PT. Vale trocar o padrão do canal para pt-BR.

## 18/11 (manhã): dia de PROTOCOLO
- **Dia:** o último principal foi o Guizo Ep. 2 (história, 17/11), então hoje é protocolo. A fila tinha 4 iscas (Farmácia 03:17 sai às 11h47; ficam 3), então não precisou de isca nova.
- **Números (relatório de hoje):** canal com 3.470 views e 16 inscritos. Os 4 primeiros seguem perto de 1.100 (Rufus Fita 01 1.097, Protocolo Stu 1.104, Guizo Ep. 1 1.104; Fatos do sono 401). Tudo o que saiu em 17/11 está com 1 a 8 views. O relatório ainda não traz retenção nem origem (atraso de 2 a 3 dias): reler em 19 ou 20/11.
- **Tendências:** analog horror segue firme no vídeo curto, com imitadores e protocolos de cotidiano. A "versão macabra de personagem de domínio público" aparece em filmes (a onda dos clássicos infantis que viraram terror), mas não achei sinal de que esteja em alta nos Shorts: continua no radar, sem teste.
- **Feito:** "Se a Campainha Tocar Duas Vezes" (`roteiros/protocolo_03_cliente.json`, rótulo PROTOCOLO 3H17), a primeira criatura nova em protocolo. É o par da isca da manhã: a isca pergunta "o que ele pede?" e o protocolo das 18h47 responde (hortelã e esparadrapo). Também estreia o Cliente das 3h17 antes da série Turno da Madrugada. O tema é o de imitador (a ligação de quem você ama), que é o mais forte do gênero. Fecha com "Quantas vezes a campainha tocou?", que puxa revisão e comentário.
- **Código novo:** os ícones sino, camera, celular e cliente; a sombra de fundo `cliente`; e a cena especial ilustrada dentro do protocolo (`cenario` numa cena, com o alerta por cima), usada no susto com `esp_cliente_balcao2`.
- **Controle de qualidade:**
  - 1ª tomada (run 44285752913): voz Enceladus no Gemini, nota de 97%, mas 66 s, acima do limite de 55. Reprovada; enxuguei o texto.
  - 2ª tomada (run 44286464253): Enceladus no Gemini, nota de 98%, 54 s. Pictogramas legíveis, a cena especial clara e com o texto no rodapé sem tapar o rosto. Cânone conferido: não aparece na câmera, só entra se convidado, hortelã e esparadrapo, imita quem você ama. Aprovado e na fila das 18h47.
- **Testar depois:**
  - comparar o par isca + protocolo do mesmo tema com os dias soltos;
  - ver nos comentários se a pergunta da campainha gera resposta;
  - se o Cliente for bem, estrear o Turno da Madrugada (Bia) no próximo dia de história.
  - Votos do Guizo Ep. 2 e da Fita 02 ainda sem resultado do Vitor, então nada de continuação.

## 18/11 (tarde): a isca das 11h47 não saiu
- O GitHub não disparou o agendamento das 11h47 (cron 14:47 UTC). Nenhuma execução da fila foi criada. É uma falha conhecida do `schedule` do GitHub, que atrasa ou pula disparos em horário de pico.
- Com o OK do Vitor, rodei a fila à mão às 12h28 (turno manhã): a Fita da Farmácia 03:17 saiu no YouTube pelo Upload-Post.
- Trava nova em `src/fila.py`: um agendamento que chegue atrasado não posta se a faixa dele já saiu no dia, nem se já houver 2 posts no dia.
- O protocolo das 18h47 continua dependendo do agendamento. Se não sair até umas 19h15, rodar `fila.yml` com `turno=tarde`.

## 18/11 (tarde): primeiro sinal de recuperação
- A "Fita da Farmácia 03:17", isca no padrão novo, tinha **192 views 4 h depois de sair**. Os vídeos do dia 17 estavam parados em 4 a 8.
- **O que ela tinha de diferente:**
  - VHS de câmera de segurança, com o relógio virando 03:17 no susto;
  - cena especial com o rosto do Cliente;
  - thumb com o rosto da criatura em close;
  - pergunta aberta na legenda;
  - personagem novo (série nova).
- **Hipóteses para testar:**
  - thumb com rosto de criatura > thumb com pictograma ou com o Lucas;
  - linguagem VHS/CFTV segura melhor o início.
- Comparar a retenção dela com a das outras quando os dados de analytics chegarem.

## 18/11 (15h23): rodada do Revisor e do Publicador
- `data/aprovacoes.json` ainda não existe: nenhuma aprovação passou pela Mesa. Não há item "renderizado", "renderizando" nem "refazer", então o Revisor e o Roteirista não tiveram o que fazer.
- Nenhum render novo depois do Protocolo 3h17 revisado (run 44345291582, concluído às 16h19 UTC).
- **Fila:** o principal das 18h47 de hoje está garantido ("Se a Campainha Tocar Duas Vezes", protocolo). Há 3 iscas na fila (Conte as Batidas, Seu Cachorro Abana o Rabo?, Qual Porta Você Abre?), acima do mínimo de 2. Nada a avisar.
- **Mesa do Gerente:** já estava certa (nada aguardando, sem decisão nova). Não mexi.
- **Nota técnica:** nesta sessão o `gh` CLI veio com token inválido. Para disparar workflows, usar as ferramentas do GitHub (MCP) em vez do `gh`.

## 18/11 (noite): série nova "Pode Entrar?" (Roteirista, conversa com o Vitor)
- O Vitor pediu uma série de episódios em que o público decide se deixa um visitante entrar em casa, inspirada só na mecânica de No, I'm Not a Human. Ficou combinado: mundo próprio, sem o cânone do Cliente e sem nada do jogo (história, criaturas, sinais, arte).
- Premissa aprovada pelo Vitor: o Inverno Errado (geada cinza há 19 dias), os Ocos e o caderno da Dona Lurdes. Detalhes em DIRECAO §5 e PERSONAGENS.
- Gosto novo do Vitor: POV vai até a porta e o zoom no olho mágico passa a mostrar só quem está lá fora; todo episódio abre com um contexto rápido do universo.
- Ep. 1 "O Entregador" escrito em `roteiros/pode_entrar_01.json` (11 cenas, ~148 palavras, mira 55 a 60 s). NÃO foi proposto ainda: depende de 5 cenários novos.
- **Pedido ao Diretor de Arte:** criar o traço da série e os prompts de `olho_tiago`, `inverno_rua`, `caderno_lurdes`, `esp_tiago_vidro` e `olho_tiago_celular` (descrições em PERSONAGENS), e conferir o ponto do olho mágico em `porta_entrada` (usei foco [0.3, 0.38, 3.5]). Assim que as imagens forem cadastradas, o Roteirista propõe o Ep. 1.

## 18/11 (noite): traço e arte do "Pode Entrar?" (Diretor de Arte)
- **Traço da série:** pintura digital semi-realista, limpa e nítida, paleta fria de geada (cinza, azul-ardósia, prata) com o âmbar da lareira como única cor quente; visitantes vistos pelo olho mágico (círculo com leve olho de peixe, preto em volta). Sem granulado, ruído, glitch ou rosto deformado, para ficar longe do visual do No, I'm Not a Human. O medo vem do "certo demais", não de monstro. Bloco de estilo e marca visual do Tiago (cachecol laranja, jaqueta verde-petróleo com faixas prateadas, argola na orelha esquerda) em `docs/PERSONAGENS.md`.
- **Prompts entregues ao Vitor pela conversa (sem aviso no Telegram, a pedido do Roteirista):** `olho_tiago`, `inverno_rua`, `caderno_lurdes`, `esp_tiago_vidro` e `olho_tiago_celular`, mais o opcional `porta_inverno`. Todos no catálogo de cenários, seção "Pode Entrar?". Gerar o `olho_tiago` primeiro e usá-lo como referência nos outros com o Tiago.
- **Aprovação do traço:** o `olho_tiago`, com quadro de prova, é o quadro de teste. O traço só estreia depois de o Vitor aprovar.
- **Olho mágico do `porta_entrada`:** fica em (0,329; 0,346) da imagem. O motor corta 1188→1080 e soma o zoom da câmera, então no quadro ele cai em x≈0,30 e y≈0,32. O foco da cena 5 foi de [0.3, 0.38, 3.5] para [0.3, 0.32, 3.5]. Com 0.38 o olho mágico ficava no terço de cima do quadro e subia durante a cena; com 0.32 fica no centro (conferido com quadros de prova no início, meio e fim). O zoom 3.5 mantém a moldura da porta visível; 5.0 vira um ponto num fundo liso.
- **Atenção:** o `porta_entrada` está no traço cartoon do Guizo. Para a série ficar coerente, sugeri o `porta_inverno` (porta por dentro com lareira, no traço novo). Se o Vitor gerar, troca-se o cenário da cena 5 e recalcula-se o foco.
- **`anima` sugerida para `esp_tiago_vidro`:** `partes` com o rosto em `balanco` e o pivô no queixo (a cabeça inclina devagar). O motor não tem piscar de olhos; as regiões exatas são medidas quando a imagem chegar.
- **Ao receber cada imagem:** medir a posição do rosto e da bag no `olho_tiago` e ajustar os focos das cenas 7 ([0.5, 0.62, 1.8]) e 8 ([0.5, 0.42, 2.4]).
- **18/11 (noite, depois):** os prompts do Ep. 1 não estavam salvos no catálogo. Reescrevi os 6 (`olho_tiago`, `inverno_rua`, `caderno_lurdes`, `esp_tiago_vidro`, `olho_tiago_celular` e o opcional `porta_inverno`) e gravei na seção "Pode Entrar?" do catálogo de cenários. Mandados ao Vitor pela conversa. No `olho_tiago` ele segura a bag no peito (cena 7) e não sai vapor da boca.
- **`olho_tiago` recebido (18/11, noite):** veio em 3:4 (896x1200), então em vez de corte de cobertura completei com preto em cima e embaixo até 1188x2112 (o fundo já é preto, e o aro do olho mágico fica inteiro). O Gemini desenhou uma nuvem de vapor saindo da boca, o que quebraria a pista do episódio; apaguei com um remendo do fundo ao lado. Cadastrado em `cenarios.json` e no guia do `src/animacao.py`. Focos ajustados no roteiro: cena 7 [0.5, 0.55, 1.8] (rosto e bag) e cena 8 [0.5, 0.37, 2.6] (rosto e lábios). Quadro de teste do traço enviado ao Vitor; o traço só estreia com a aprovação dele.
- **`olho_tiago_celular` recebido (18/11, noite):** veio em 9:16 (768x1376); fiz corte de cobertura para 1188x2112. O Gemini pôs vapor de novo ao lado do rosto; apaguei. Cadastrado em `cenarios.json` e no guia. Prova da cena 10 ok: a tela do celular fica grande e legível no centro, com barras vazias onde cabe um `texto_tela` (sugestão ao Roteirista: "PEDIDO #… · há 19 dias"). Faltam `inverno_rua`, `caderno_lurdes`, `esp_tiago_vidro` (e o opcional `porta_inverno`).
- **`inverno_rua` recebido (18/11, noite):** veio em 3:4; corte de cobertura para 1188x2112, deslocado um pouco à direita para manter o carro e a casa da chaminé. A janela acesa com fumaça ao fundo ficou boa: é a única casa "viva" da rua. Prova das cenas 2 (pan) e 3 (zoom na casa) ok. Faltam `caderno_lurdes` e `esp_tiago_vidro` (e o opcional `porta_inverno`).
- **`caderno_lurdes` recebido (18/11, noite):** o Gemini escreveu palavras legíveis em INGLÊS ("door in peephole", "Fogged window"), o que não combina com o caderno de uma senhora brasileira e quebraria a regra de texto só por cima. Cobri as duas linhas com rabiscos clonados de linhas ilegíveis da mesma página (alinhados às pautas e com a luz corrigida). Corte 9:16 puxado para a direita para manter a vela. Prova da cena 4 ok. Falta só `esp_tiago_vidro` (e o opcional `porta_inverno`).
- **`esp_tiago_vidro` recebido (18/11, noite):** sem vapor e com o vidro limpo, como pedido. Completado com preto até 1188x2112 (aro inteiro). `anima`: `partes` com o rosto em `balanco` e o pivô no queixo, então a cabeça inclina devagar sem rasgar a imagem (prova em 4 instantes ok). **As 5 artes obrigatórias do Ep. 1 estão cadastradas.** Recado ao Roteirista: o Ep. 1 "O Entregador" já pode ser proposto ao Vitor; sugestão de `texto_tela` na cena 10 sobre as barras vazias do app ("PEDIDO · há 19 dias"). O `porta_inverno` (opcional) não chegou, então a cena 5 segue no `porta_entrada` cartoon. O traço da série ainda espera a aprovação do Vitor no quadro de teste do `olho_tiago`.
- **`porta_inverno` recebido (18/11, noite):** a porta por dentro no traço da série, com as latas de comida contadas na prateleira (bom detalhe da premissa). Corte 9:16 puxado para a esquerda para manter a lareira, que é a única luz quente. Cena 5 trocada de `porta_entrada` para `porta_inverno`, com foco [0.55, 0.265, 2.4]: mostra a porta, a corrente e a cadeira e aproxima do olho mágico (com 3.5 vira só madeira lisa). **Todas as artes do Ep. 1 estão prontas.**

## 18/11 (noite): regra base do "Pode Entrar?" (Roteirista)
- Regra do Vitor: Oco + só você na casa → você morre pelo Primeiro (líder dos Ocos, humanoide distorcido). Oco + 2 humanos (fora você) → o Oco leva um humano. O protagonista testa quem está dentro para expulsar o Oco. Registrado em DIRECAO §5 e PERSONAGENS.
- Sinal físico novo proposto: a geada não derrete nos Ocos. Ainda não entra no Ep. 1 (que já está equilibrado em 2 sinais de cada lado); estreia numa página nova do caderno.
- Ep. 1: a fala do caderno agora avisa "se um entrar... o Primeiro vem buscar você" (aumenta o peso do voto). 153 palavras: o Revisor confere se passa de 60 s.
- Decisão do Vitor: o Ep. 1 mantém o voto SIM/NÃO, mas o Tiago é humano em qualquer caso (segredo da equipe, explicações em PERSONAGENS). Ep. 1 enviado para aprovação.

## 18/11 (noite): plano do Ep. 2 do "Pode Entrar?" (Roteirista, rascunho, não proposto)
- Duas versões prontas para quando o Vitor informar o voto. A visitante nova é a mesma nas duas (economiza arte): **Lia, 34, técnica de enfermagem**, com uma maleta de remédios; a sua tosse começou ontem.
  - Sinal de humano: o bafo dela embaça o vidro. Sinal de Oco: a geada nos cílios não derrete (sinal novo, página 2 do caderno). Mais um: ela sabe o seu nome.
- **Versão SIM:** abre no Tiago dentro de casa, perto da lareira, dividindo a comida. Ele acha o caderno sozinho ("como ele sabia onde estava?"). Página 2 revela a geada. Batida: Lia. Voto: abre para a Lia?
- **Versão NÃO:** abre com as batidas parando. De manhã não amanhece; pelo olho mágico, a varanda vazia e a bag do Tiago encostada na porta. Batida: Lia, usando o cachecol laranja do Tiago. Voto: abre?
- Arte a encomendar depois do OK do Vitor: `sala_lareira_tiago`, `caderno_lurdes2`, `olho_bag`, `olho_lia`, `olho_lia_cachecol`, `esp_lia_cilios`.

## 18/11 (noite): o protocolo das 18h47 também não saiu sozinho
- O agendamento das 18h47 (cron 21:47 UTC) não disparou de novo. É a segunda falha do `schedule` do GitHub no dia.
- Com o OK do Vitor, o Publicador rodou `fila.yml` com `turno=tarde` às 19h15 (run 44409859984). "Se a Campainha Tocar Duas Vezes" saiu no YouTube pelo Upload-Post (status completed, 22:19 UTC).
- Fila agora: 3 iscas e **nenhum principal**. É preciso aprovar um principal (história) para 19/11.
- Sugestão: o `schedule` do GitHub falhou nas duas faixas de hoje. Vale ter um disparo de reserva (por exemplo, uma tarefa agendada que confere e roda a fila uns 20 min depois de cada faixa).

## 18/11 (noite): erro meu na fila (Roteirista)
- Rodei `fila.yml` à mão (turno tarde) para soltar o protocolo, sem conferir que o Publicador já tinha postado às 22h19 UTC. Como a fila não tinha mais principal, ela postou a isca "Conte as Batidas" às 22h27 UTC. O Vitor apagou o vídeo.
- Corrigido: "Conte as Batidas" voltou para o topo da fila. O Ep. 1 do Pode Entrar? entrou na fila (aprovado pelo Vitor) para 19/11 às 18h47. `pendente.json` marcado como resolvido para o /postar antigo não publicar o Ep. 1 antes da hora.
- **Lição:** antes de rodar a fila à mão, `git pull` e conferir `postados`. Ponto fraco: a trava de `src/fila.py` só vale para o agendamento; a execução manual passa por cima dela e, sem principal, cai numa isca.
- O Vitor vai postar o protocolo à mão no TikTok. Plano de 19/11: uma isca no padrão da Fita da Farmácia às 11h47 e o Ep. 1 às 18h47.

## 19/11 (madrugada): isca da campainha (Roteirista)
- Print do Vitor às 23h52: protocolo da campainha 597 views em ~4 h, Farmácia 961, Poço do Quintal (thumb do Lucas) 18. Reforça: thumb com rosto de criatura ou pictograma + pergunta.
- O Vitor tirou "Conte as Batidas" da fila (removida).
- Isca nova "Câmera da Campainha 01:58" (`roteiros/iscas/isca_07_campainha.json`), no padrão da Farmácia: VHS da campainha, o Tiago 2 min parado antes de bater, sem vapor na boca a -9 °C. Pergunta: "O que tem de errado nele?". Decisão do Vitor: sai DEPOIS do Ep. 1 (que vai em 19/11 18h47) para puxar o público até ele, então mira 20/11 11h47.
- Pedido de arte: `campainha_cftv` e `esp_tiago_campainha`. Propor para aprovação quando as imagens estiverem cadastradas.

## 19/11: arte da isca "Câmera da Campainha 01:58" (Diretor de Arte)
- **O pedido:** prompts de `campainha_cftv` e `esp_tiago_campainha` para `roteiros/iscas/isca_07_campainha.json`, que vai ao ar em 20/11 como trailer do Pode Entrar? Ep. 1. Os dois estão no catálogo de cenários, na subseção da isca dentro de "Pode Entrar?", e foram entregues ao Vitor pela conversa, sem Telegram.
- **Traço:** o mesmo da série, com o `olho_tiago` anexado como referência. A imagem sai limpa: o VHS (`pixel` 6), o carimbo e o `texto_tela` entram por cima, no vídeo. O `campainha_cftv` deixa livre o quinto de cima para o `texto_tela` e põe o Tiago um pouco abaixo do centro, longe da legenda.
- **`anima` sugerida para `esp_tiago_campainha`:** `partes` com o rosto em `tremor` e o pivô no pescoço. É um tremor de frio humano, coerente com o segredo da equipe. Não usar `estalo`, para ele não parecer monstro. As regiões são medidas quando a imagem chegar.
- **Ordem de geração:** `olho_tiago` → `campainha_cftv` → `esp_tiago_campainha`. Se o `olho_tiago` não chegar antes, o `campainha_cftv` vira a referência do rosto.

## 19/11: regras do Vitor para o Pode Entrar? (Roteirista)
- Oco + você + 1 humano: o Oco espera (seria óbvio). Só mata com mais de 2 humanos hóspedes. A organização (O Censo, nome provisório) leva um hóspede aleatório para testes, para a casa não lotar. Registrado em DIRECAO §5.

## 19/11: imagens da isca "Câmera da Campainha 01:58" cadastradas (Diretor de Arte)
- **Formato:** `campainha_cftv` e `esp_tiago_campainha` chegaram em 896x1200 (3:4). O corte de cobertura para 1188x2112 tira cerca de 12% de cada lado. Nada importante se perdeu: o Tiago, a porta, o guarda-corpo e o rosto inteiro ficaram no quadro.
- **Cadastro:** as duas estão em `cenarios.json` e no guia de `src/animacao.py`. A `anima` do `esp_tiago_campainha` é `partes` com `tremor` na cabeça (região [0.18, 0.17, 0.62, 0.4], pivô no pescoço [0.48, 0.56]): um tremor de frio humano.
- **Quadro de prova** (VHS com `pixel` 6, as 4 cenas da isca):
  - o "CAM PORTA -9°C" cai no teto da varanda sem tapar nada;
  - a legenda da fita, a 70% da altura, pega só os pés e o capacete na câmera de cima, e só o cachecol no close;
  - a boca roxa fica legível logo acima da legenda, no "Repara na boca dele";
  - o REC, a data e a hora ficam livres.
  - Não precisou mexer em foco nem no texto da isca.
- **Focos de referência para usos futuros:** rosto no `campainha_cftv` = [0.5, 0.33, 2.6]; boca no `esp_tiago_campainha` = [0.5, 0.58, 2.2].
- **Continuidade das argolas:** o `olho_tiago` já mostra argolinhas nas DUAS orelhas, então o close bate com ele. O que estava errado era a ficha, que dizia só na esquerda. `docs/PERSONAGENS.md` foi corrigido.

## 19/11: Ep. 2 do Pode Entrar? em rascunho (Roteirista)
- O Vitor decidiu: a Lia é Oca (segredo em PERSONAGENS). A isca da campainha sai DEPOIS do Ep. 1 (20/11 11h47), para levar público ao episódio.
- Rascunhos: `roteiros/pode_entrar_02_sim.json` e `roteiros/pode_entrar_02_nao.json` (A Enfermeira). Só propor depois do resultado do voto.
- Arte em comum às duas versões: `caderno_lurdes2`, `olho_lia`, `esp_lia_cilios`. Só da versão SIM: `sala_lareira_tiago`. Só da NÃO: `olho_bag`, `olho_lia_cachecol`.
- Pendente com o Vitor: o que acontece num "game over" (proposta: recomeçar com outro sobrevivente numa casa nova, com o caderno).

## 19/11: prompts do Pode Entrar? Ep. 2 "A Enfermeira" (Diretor de Arte)
- **Seis prompts no catálogo** (subseção "Ep. 2, A Enfermeira (Lia)"):
  - para as duas versões: `olho_lia`, `esp_lia_cilios` e `caderno_lurdes2`;
  - só SIM: `sala_lareira_tiago`;
  - só NÃO: `olho_bag` e `olho_lia_cachecol`.
  - Entregues pela conversa, sem Telegram.
- **Visual da Lia** (marca em `docs/PERSONAGENS.md`):
  - cores próprias: gorro bordô, sobretudo cinza-chumbo e pijama hospitalar azul-claro, para não brigar com o verde-petróleo e o laranja do Tiago;
  - pinta embaixo do olho esquerdo e maleta branca com cartelas;
  - a boca sempre coberta (máscara; no NÃO, o cachecol do Tiago), assim a imagem não entrega o vapor;
  - o sinal físico: geada intacta e cristalina nos cílios.
- **`anima` sugerida para `esp_lia_cilios`:** `tremor` só na metade de baixo (máscara, queixo e ombros) e a faixa dos olhos parada: o rosto finge frio, os olhos não.
- **SIM:** no `sala_lareira_tiago`, a geada do cabelo dele começa a derreter, com uma gota caindo, que é o sinal de humano da cena 5. A composição segue os focos do roteiro: caderno em [0.5, 0.55], cabelo em [0.5, 0.35]. Confiro quando a imagem chegar.
- **Ordem de geração:** `olho_lia` → `esp_lia_cilios` → `caderno_lurdes2` e, depois do voto, `sala_lareira_tiago` (SIM) ou `olho_bag` + `olho_lia_cachecol` (NÃO).
- **Referências para anexar:** o `olho_tiago` para a moldura e o traço, o `olho_lia` para o rosto dela e o `caderno_lurdes` para o caderno.
- Correção do Vitor: Oco sozinho com você não mata. Você só morre se o Primeiro vier à porta e sentir que você está sozinho em casa (derruba a porta). Game over = requel com outro sobrevivente no mesmo universo. Em aberto: o Oco dentro de casa conta como "companhia" para o Primeiro?
- Fechado com o Vitor: Oco não conta como companhia. O Primeiro chega em noites aleatórias; se encontrar só você e um Oco, derruba a porta. Ep. 2 NÃO ganhou a fala "quem passa a noite sozinho... o Primeiro sente".

## 19/11 (00h50): agenda nova do Vitor (Roteirista)
- Rufus descansa por enquanto (já tem 2 eps e protocolo). "Seu Cachorro Abana o Rabo?" saiu da fila.
- Agenda: 19/11 11h47 Fita da Farmácia 02 (`roteiros/iscas/isca_08_farmacia2.json`, só com artes que já existem: a mãe liga pedindo para abrir a porta dos fundos, o Cliente no fim do corredor); 19/11 18h47 Pode Entrar? Ep. 1; 20/11 11h47 Câmera da Campainha.

## 19/11 (01h40): Fita da Farmácia 02 reprovada pelo Revisor (Publicador)
- Render da aprovação nº 3 (run 44456653956): voz Enceladus em 91%, sem palavras bugadas, mas o vídeo tem ~32 s (o alvo da isca é de 12 a 20 s).
- Lógica/cânone: a fala diz "a câmera não mostra ele" e a tela mostra o Cliente com o REC por cima; ele aparece DENTRO do estoque (só entra se convidado); falta telefone no balcão; hortelã e esparadrapo não aparecem.
- O Publicador já trocou o título ("A mãe dela ligou às 3h17... 📼 #shorts") e a legenda (a pergunta logo antes das hashtags).
- Para o Roteirista: cortar a narração para 25 a 30 palavras, abrir com o telefone, resolver a cena do susto (ele do lado de fora, ou a cena sem o REC). Depois disso, o render volta a pedir a aprovação do Vitor.
- Render da Câmera da Campainha (nº 2) rodando (run 44459126756).

## 19/11 (07h25): rodada da manhã da equipe
- **Analista:** pauta em `data/pauta/2026-11-19.md` (relatório run 44505343743). Canal com 3.809 views (+339) e 22 inscritos (+6). O Protocolo Stu (54 s) segura mais: 61,7% assistido. Histórias de 99 a 100 s ficam em 28 a 35%. Farmácia 01 com 1.104 views e o protocolo da campainha com 819 em menos de 12 h. Os 5 posts de 17/11 à tarde/noite ficaram entre 13 e 23 views, o que confirma o máximo de 2 por dia.
- **18h47 de hoje:** coberto pelo Ep. 1 "O Entregador" (já na fila). Nenhum principal novo escrito.
- **Iscas:** só 1 na fila ("Qual Porta", sai às 11h47). As 2 que faltam vêm da Câmera da Campainha (render pronto, espera o Revisor) e da Fita da Farmácia 02.
- **Roteirista:** Fita da Farmácia 02 refeita seguindo a reprovação do Revisor: 29 palavras (~23 s), abre com o telefone, o Cliente fica do lado de fora do vidro (`esp_cliente_porta`) e a virada é o "boa noite, mãe" (o convite, pelo cânone). Sem hortelã/esparadrapo e sem arte nova. Proposta como **nº 4**. Ressalva para o Revisor: o REC da fita aparece também na cena do Cliente (que "não aparece na câmera"); a cena não tem texto "CAM", como na Fita 01.
- **Diretor de Arte:** não precisou, nenhuma imagem nova.
- **Mesa do Gerente:** nº 4 em "Aguardando"; histórico com os nº 1, 2 e 3. A frase "Nada esperando agora" acima da tabela não foi mexida (a rodada só muda as tabelas): vale atualizar à mão ou liberar a mudança.
- **Pendências:** o protocolo de 20/11 18h47 ainda não tem roteiro (o Analista sugere "Protocolo Geada", do Pode Entrar?, 45 a 55 s). Os itens nº 1, 2 e 3 seguem com status "renderizando" em `aprovacoes.json`, embora os renders tenham terminado.
- **Ferramenta:** o gh CLI estava sem token nesta sessão; os workflows foram disparados pelo conector do GitHub.

## 19/11 (14h): Protocolo Geada para 20/11 18h47 (Roteirista)
- **Pedido do Vitor:** protocolo do universo Pode Entrar?: como saber se quem bate é humano ou Oco; se der ruim, o Primeiro te mata. `roteiros/protocolo_04_geada.json`, rótulo PROTOCOLO GEADA, `sombra: primeiro`. 116 palavras em 18 cenas (o Protocolo Stu tem 116 palavras e 54 s): mira 50 a 55 s. Revisor, confira a duração.
- **Estrutura:** gancho com ameaça ("Se baterem na sua porta durante a geada... pode não ser gente. Você está sozinho.") → 3 sinais físicos do cânone: vapor na boca, o olho mágico que embaça (contar até cinco), a geada que vira gota no humano e nunca derrete no Oco → regra estranha "não deixe ele perceber que você está olhando" → virada: "Oco não conta como companhia. Se ficarem só você e ele... o Primeiro sente." → `porta_inverno` (a porta com a cadeira escorada, vista de dentro) com tremor e corte para o preto: "Ele não bate. Ele derruba a porta." → alerta com a porta derrubada e a pergunta "Qual sinal você testa primeiro? Vapor, vidro... ou geada?". Sem gore e sem arte nova.
- **Segredo da Lia protegido:** o protocolo não usa "não sentem frio"/tremor (ela treme), não fala de cílios nem de "saber o seu nome", e não diz que comportamento se finge. Também não dá a explicação do Tiago (prender a respiração).
- **Pictogramas novos em `src/protocolo.py`** (testados com quadro de prova): `vapor`, `olho_magico`, `vidro_embacado`, `geada`, `oco` (contorno de pessoa vazio por dentro), `primeiro` e `porta_derrubada`, mais a sombra de fundo `primeiro`. Thumb: o pictograma do Primeiro, com "É gente ou é Oco?".
- **Para o Diretor de Arte:** o pictograma do Primeiro é só uma silhueta provisória (alto, curvado, cabeça tombada, um braço com cotovelo a mais). Quando o design oficial for encomendado, dá para alinhar o ícone a ele.
- Proposto para aprovação; o render só começa quando o Vitor aprovar.

## 19/11 (11h20): rodada do Revisor e do Publicador
- **Câmera da Campainha (nº 2): aprovada pelo Revisor depois de 2 refações.**
  - Render das 04h44 (run 44459126756) reprovado: 28 s (alvo da isca até 25 s) e uma só tomada com 78% (a cota do Gemini deu 429). A fala "às duas em ponto" brigava com o relógio da fita, que mostrava 01:58.
  - Refação 1 (run 44538486327): narração de 32 para 23 palavras ("Uma e cinquenta e oito. Nove graus negativos. / Dois minutos parado ali. Sem bater. / Repara na boca dele. / Então ele bateu. Você abriria?"). Saiu com 18 s e 100%, mas sem som de batida: o Freesound não acha "heavy knocking on wooden door", e o "vento" era o som de um carro passando.
  - Refação 2 (run 44539327937): buscas trocadas para "door knock", "wind howling" e "horror stinger hit". Ficou com Enceladus/Gemini, 100% na 2ª tomada, 19 s, batida na porta com som e a legenda abaixo da boca no close.
  - **Publicador:** legenda termina na pergunta, com "(história de ficção)" e #podeentrar. Mandado ao Vitor como **nº 5** (vídeo), para sair 20/11 às 11h47.
- **Fita da Farmácia 02 (nº 4):** o Vitor aprovou às 11h02, no lugar da Qual Porta, que ele tirou da fila. O render (run 44539513525) ficou **sem a voz Enceladus**: a cota diária do Gemini TTS acabou, a voz reserva entrou e também falhou ("No audio"). **Reprovado.** Renderizar de novo depois que a cota voltar (~05h). O Vitor foi avisado para não postar o vídeo que chegou no Telegram.
  - Causa provável: 3 renders entre 10h56 e 11h17 (as 2 refações da Campainha mais a Fita 02, esta começando em paralelo com a 2ª refação). Lição: com cota curta, refação de detalhe (som) espera a rodada seguinte.
- **Fila:** só "O Entregador" (hoje 18h47). **A faixa das 11h47 de hoje fica vazia.** Iscas aprovadas na fila: 0 (o mínimo é 2). A Campainha (nº 5) e a Fita 02 cobrem 20/11 e 21/11 se forem aprovadas.
- **Protocolo Geada (nº 6):** o Roteirista o propôs às 11h16 para 20/11 18h47. Se for aprovado hoje, o render cai sem voz; o aviso pediu para aprovar depois das ~05h.
- **Correções de sistema:**
  - `aprovacoes.json`: nº 1 → na_fila (run 44400389600), nº 2 com o run, nº 3 → "substituido" (status novo, some de /pendentes).
  - `refazer-video.yml`: o "renderizado" nunca gravava porque o render começa antes de a Mesa salvar o "renderizando". Agora o workflow traz só o `data/aprovacoes.json` do main antes de marcar. A 1ª versão (git pull com autostash) deixou marcas de conflito no `pendente.json` no render da Fita 02. Isso foi consertado e trocado por um checkout só desse arquivo.
- **Mesa do Gerente:** "Aguardando" com os nº 6 e 5. O histórico ganhou o nº 4 e a saída da Qual Porta.
- **Ferramenta:** o gh CLI seguiu sem token, então tudo foi feito pelo conector do GitHub. Nesta rodada não usei subagentes: segui os arquivos do Revisor, do Publicador e do Roteirista um de cada vez. Não havia nada com status "refazer".

## 19/11 (12h31): Fita da Farmácia 02 postada (Publicador)
- O Roteirista refez a Fita 02 (29 palavras, o Cliente do lado de fora do vidro, a virada "boa noite é convite"). Render 44542181080: Enceladus 93%, 19 s, revisado e aprovado pelo Revisor.
- O Vitor aprovou na conversa com o Publicador ("passe a correção e depois publique"). Aprovação nº 7 → fila → postada à mão no turno da manhã (run 44555530468, Upload-Post completed).
- Hoje: 1 post. Às 18h47 sai O Entregador (Pode Entrar? Ep. 1). Fila de iscas vazia depois disso; a Câmera da Campainha (nº 5) espera o Vitor para 20/11 11h47.

## 19/11 (15h55): rodada do Revisor e do Publicador
- **Nada novo para revisar.** Os dois itens com status "renderizado" já tinham sido tratados: a Câmera da Campainha (nº 2) foi revisada e está com o Vitor como vídeo nº 5; a Fita da Farmácia 02 (nº 4) foi aprovada (nº 7) e postada às 12h33. Nenhum render rodando nem item "renderizando" (último render: 44542181080, às 11h17).
- **Correção:** `aprovacoes.json` nº 2 → "revisado" (status novo, some de /pendentes) e nº 4 → "na_fila", para não aparecerem como "com o Revisor".
- **Roteirista:** nada com status "refazer".
- **Fila:** o principal das 18h47 de hoje está coberto ("O Entregador", Pode Entrar? Ep. 1). Iscas aprovadas na fila: 0. Esperam o Vitor: nº 5 (Campainha, 20/11 11h47) e nº 6 (roteiro do Protocolo Geada, 20/11 18h47; aprovar depois de ~05h por causa da cota do Gemini).
- **Mesa do Gerente:** "Aguardando" segue com nº 6 e nº 5; o histórico ganhou o nº 7.
- **Aviso no Telegram:** não mandado; não há decisão nova (nº 5 e nº 6 já foram avisados).

## 19/11 (19h23): O Entregador postado à mão (Publicador)
- O agendamento das 18h47 falhou de novo (3ª vez em 2 dias). Rodei `fila.yml` turno=tarde (run 44626363969): Upload-Post completed, vídeo lAaMldaxFs4. A thumb entrou logo depois do post (marcada em `thumbs_feitas.json`).
- Lembrete: no feed de Shorts o YouTube mostra o próprio vídeo, não a thumb; ela aparece na página do canal, na busca e nas inscrições.
- Fila vazia. Para 20/11: a Câmera da Campainha (nº 5) e o Protocolo Geada (nº 6) esperam o Vitor.

## 20/11 (07h25): rodada da manhã da equipe
- **Analista:** pauta em `data/pauta/2026-11-20.md` (relatório run 44719126452). Canal com 6.374 views (+2.565) e 24 inscritos (+2). Protocolo Stu segue no topo da retenção (60,9% assistido, 43% no fim); histórias de 100 s ficam em 31 a 36%. Views públicas: Farmácia 01 1.254, protocolo da campainha 1.042 (o que mais cresceu), Fita 02 654 em ~16 h, **Pode Entrar? Ep. 1 só 117 em ~9 h** (87 s, estático: confirma a lição do "vídeo com vida"). Pesquisa web: CFTV/VHS/found footage seguem fortes; "personagem famoso macabro" sem sinal de alta.
- **18h47 de hoje (protocolo):** coberto pelo nº 6 Protocolo Geada, ainda pendente com o Vitor. Só sai hoje se for aprovado até ~14h (render + Revisor + aprovação do vídeo). Não há protocolo reserva; não escrevi outro para não duplicar.
- **Iscas:** fila com 0 aprovadas. O nº 5 (Câmera da Campainha) cobre só hoje 11h47, se aprovado. Roteirista escreveu 2 novas no padrão novo (só artes que já existem, sem pedido ao Diretor de Arte):
  - **nº 8 "Dashcam 04:02"** (`roteiros/iscas/isca_10_dashcam.json`, estreia da Corrida Noturna): 32 palavras, ~20 s, susto `esp_passageiro`, virada: o cinto de trás continua afivelado no portão do cemitério. Pergunta: "Você olharia no retrovisor?".
  - **nº 9 "CAM 04 | 03:13"** (`roteiros/iscas/isca_09_camera4.json`, estreia da Câmera 4): 33 palavras, ~21 s, susto `esp_moradora`, virada: o elevador para no 13º num prédio de 12 andares e ela passa para a câmera da portaria.
  - Sugestão: postar a Dashcam antes da CAM 04, porque o piloto "Grupo do Prédio" (formato voce, renderizado às 04h25, em `pendente.json`) também é de prédio.
- **Ressalvas para o Revisor/Vitor:**
  - CAM 04: o 1º quadro (`elevador_porta`) saiu escuro na prova; e a fala "Apareceu na câmera um" fecha num plano da portaria sem ela visível. Conferir se o susto final lê bem ou se precisa de um sinal dela no monitor.
  - Dashcam: a ficha diz que o Passageiro "não aparece no retrovisor", mas a única arte (`esp_passageiro`) é ele pelo retrovisor. O roteiro trata como Rafa quebrando a regra ("Ele olhou."). Se o Vitor quiser o cânone estrito, falta uma `esp_` dele direto no banco de trás.
  - `planta_andar` é a planta da casa do Guizo; não serve para prédio.
- **Refazer:** nada com status "refazer" em `aprovacoes.json`.
- **Mesa do Gerente:** "Aguardando" com nº 9, 8, 6 e 5 (o texto do nº 6 agora diz que a cota já voltou). Histórico sem decisões novas desde o nº 7 (19/11).
- **Ferramenta:** gh CLI segue sem token; workflows pelo conector do GitHub. Analista e Roteirista rodaram como subagentes.

## 20/11 (10h55): rodada do Revisor e do Publicador
- **Revisor:** nada para revisar. Nenhum item com status "renderizado" ou "renderizando" em `aprovacoes.json`, e nenhum render de `refazer-video.yml` rodando (os últimos foram os pilotos do formato voce, às 04h08–04h25, que estão em `pendente.json` e não passam pela Mesa).
- **Publicador:** nenhum vídeo novo para mandar. Continua com o Vitor o nº 5 (Câmera da Campainha, vídeo final): se não for aprovado até ~11h40, a faixa das 11h47 de hoje fica vazia e ela passa para a próxima faixa de isca.
- **Fila:** 0 itens. O principal das 18h47 de hoje é o nº 6 (roteiro do Protocolo Geada), ainda esperando o Vitor (aprovar até ~14h). Como há item esperando aprovação, não mandei aviso novo. Iscas aprovadas na fila: 0 (o mínimo é 2); os nº 8 (Dashcam) e nº 9 (CAM 04) esperam o Vitor.
- **Roteirista:** nada com status "refazer".
- **Mesa do Gerente:** sem mudança. "Aguardando" já tem só os nº 9, 8, 6 e 5; nenhuma decisão nova do Vitor para o histórico.
- **Aviso no Telegram:** não mandado (nada novo desde a rodada da manhã).
- **Ferramenta:** gh CLI segue com token inválido; consultas pelo conector do GitHub. Sem subagentes nesta rodada (não havia trabalho para eles).

## 20/11 (15h55): rodada do Revisor e do Publicador
- **Revisor:** nada para revisar. Nenhum item "renderizado" ou "renderizando" em `aprovacoes.json`. O único render de `refazer-video.yml` rodando agora (44796429840) é do E Se Fosse Real? (`esfr_02`), que não é da equipe do terror.
- **Publicador:** nenhum vídeo novo para mandar. Desde a rodada das 10h55 o Vitor aprovou (11h17) a CAM 04 (nº 9, fila 21/11 11h47), a Dashcam (nº 8, fila 22/11 11h47) e os pilotos do formato Você ("Pode Entrar? versão Você" postado às 14h38; "Grupo do Prédio (Parte 1)" na fila).
- **Fila:** o principal das 18h47 de hoje está coberto pelo Grupo do Prédio (história). Iscas na fila: 2 (mínimo atendido). Hoje: 2 posts no máximo (Pode Entrar? Você + Grupo do Prédio).
- **Esperam o Vitor:** nº 5 (vídeo final da Câmera da Campainha; a faixa de 20/11 11h47 passou, próxima livre 23/11 11h47) e nº 6 (roteiro do Protocolo Geada; o 18h47 de hoje ficou com o Grupo do Prédio, então vai para o próximo dia de protocolo).
- **Roteirista:** nada com status "refazer".
- **Mesa do Gerente:** "Aguardando" ficou só com nº 6 e nº 5 (textos de data atualizados); o histórico ganhou nº 8, nº 9 e os pilotos do formato Você.
- **Aviso no Telegram:** não mandado (nada novo para decidir; nº 5 e nº 6 já foram avisados).
- **Ferramenta:** gh CLI segue com token inválido; consultas pelo conector do GitHub. Sem subagentes (não havia trabalho para eles).

## 21/11 (07h25): rodada da manhã da equipe
- **Analista:** pauta em `data/pauta/2026-11-21.md` (relatório run 44894280257). Canal com 7.475 views (+1.101) e 29 inscritos (+5). A Fita da Farmácia 01 virou a melhor retenção do canal (68,8% assistido, 38% no fim); a Fita 02 foi de 654 para 1.117 views. Os 3 vídeos de bicho somam 3.324 views e 17 dos 29 inscritos. Pode Entrar? (versão Você): 368 views em ~20 h, 3x o ritmo do Ep. 1.
- **Furo de 20/11 18h47:** o Grupo do Prédio Pt 1 não saiu. O agendamento (run 44824933560) pulou porque `_ja_postou` viu o "Pode Entrar? (versão Você)" (tipo historia, postado à mão às 14h38 UTC) e considerou a faixa do principal já usada. Ele é o único principal na fila e sai hoje 18h47 sozinho; com isso são duas histórias seguidas. Fila não mexida. A testar: a trava podia olhar a faixa pelo horário do post, não pelo tipo.
- **Mapa:** 21/11 CAM 04 + Grupo Pt 1 (fila); 22/11 Dashcam (fila) + Geada nº 10 (espera); 23/11 Campainha nº 5 + Grupo Pt 2 nº 11 (esperam); 24/11 vazio.
- **Roteirista** (pauta pediu 24/11; skills protocolo-analog-horror e video-making carregadas; só arte que já existe):
  - **nº 12 "Fita do Terreiro 02:51"** (`roteiros/iscas/isca_11_terreiro.json`): isca VHS da Férias na Roça, 7 cenas, 37 palavras, ~23 s, susto `esp_pisadeira` (estreia), o cachorro Tição foge para dentro e fica bem. Faixa 24/11 11h47.
  - **nº 13 "Protocolo Pisadeira"** (`roteiros/protocolo_05_pisadeira.json`): "Se o Seu Gato Encarar o Teto", 15 cenas, 94 palavras, ~43 s, 4 regras + "a parte mais importante", corte seco em `esp_pisadeira`. Faixa 24/11 18h47.
- **Ressalvas para o Revisor/Vitor:** o cachorro usa o desenho do Rufus (`de_pe` vira o falso Rufus, então usei `levantando_cabeca`/`correndo`); sem `sombra`, o motor desenha o Abismo apagado no fundo do protocolo (pode confundir a criatura); `gato:olhos_escuro` sai como gato em pé; tesoura vai como `destaque`. Diretor de Arte não acionado (o roteiro roda com o banco atual); se o Vitor quiser, uma silhueta da Pisadeira resolveria o fundo.
- **Refazer:** nada com status "refazer".
- **Mesa do Gerente:** "Aguardando" com nº 13, 12, 11, 10 e 5 (o nº 6 saiu, substituído pelo nº 10); histórico ganhou o nº 6.
- **Aprendizado (Analista):** protocolo de 40 a 45 s, no máximo 5 regras, corte seco depois da última; isca até 25 s para caber no TikTok.
- **Ferramenta:** gh CLI segue com token inválido; workflows pelo conector do GitHub. Analista e Roteirista rodaram como subagentes.

## 21/11 (10h55): rodada do Revisor e do Publicador
- **Revisor:** nada para revisar. Nenhum item "renderizado" ou "renderizando" em `aprovacoes.json`. Os renders de `refazer-video.yml` de hoje (44905839296 a 44907278914) são todos do E Se Fosse Real? e já terminaram; nenhum do terror rodando.
- **Publicador:** nenhum vídeo novo para mandar. Fila: CAM 04 (isca, hoje 11h47), Grupo do Prédio Pt 1 (principal, hoje 18h47) e Dashcam (isca, 22/11 11h47). O principal das 18h47 de hoje está coberto.
- **Esperam o Vitor:** nº 13 e 12 (roteiros Pisadeira, 24/11), nº 11 (Grupo Pt 2), nº 10 (Protocolo Geada, 22/11 18h47) e nº 5 (Campainha, 23/11 11h47). Sem decisão nova desde a rodada das 07h25.
- **Roteirista:** nada com status "refazer".
- **Mesa do Gerente:** sem mudança (o "Aguardando" já tem só nº 13, 12, 11, 10 e 5; histórico sem decisão nova).
- **Aviso no Telegram:** não mandado (nada novo para decidir).
- **Ferramenta:** gh CLI funcionou nesta rodada para leitura (`gh run list`). Sem subagentes (não havia trabalho para eles).

## 21/11 (12h10): reserva da fila (Publicador)
- **Furo de 21/11 11h47:** o agendamento do fila.yml não disparou. Postagem à mão da CAM 04 (run 44917640341) **falhou**: Upload-Post recusou (429, `monthly_limit_reached`, 10 de 10 usados; o ciclo começou em 17/11 e reinicia por volta de 17/12). A conta é a mesma dos dois canais.
- Fila intacta (CAM 04 segue em primeiro). Não tentei de novo. Nada sai no 18h47 de hoje (Grupo do Prédio Pt 1) até o Vitor decidir: plano pago do Upload-Post ou conta separada para o E Se Fosse Real?.

## 21/11 (13h40): post manual do Vitor
- Com o Upload-Post no limite, o Vitor postou à mão no YouTube o **Protocolo Geada** (run 44816462692, aprovações nº 10), por volta das 13h35. Às 13h39 já tinha 178 visualizações. Registrado em `postados` em `data/fila.json`. Os itens da fila não mudaram: CAM 04, Grupo do Prédio Pt 1 e Dashcam continuam esperando.

## 21/11 (15h55): rodada do Revisor e do Publicador
- **Revisor:** nada para revisar. Nenhum item "renderizado", "renderizando" ou "refazer" em `aprovacoes.json`. Os últimos renders de `refazer-video.yml` (44905839296 a 44907278914) são do E Se Fosse Real? e já terminaram.
- **Publicador:** nenhum vídeo novo para mandar. O principal de hoje já saiu: o Vitor postou o Protocolo Geada à mão (~13h35). Marquei o nº 10 como `na_fila` em `aprovacoes.json` (com o motivo), para ele sair do /pendentes.
- **Fila:** CAM 04, Grupo do Prédio Pt 1 e Dashcam seguem parados porque o Upload-Post está no limite do mês (10/10, volta ~17/12). Hoje: 1 post (Geada); a isca das 11h47 não saiu. Esse problema já está com o Vitor (registro das 12h10), então não mandei aviso novo.
- **Esperam o Vitor:** nº 13 e 12 (roteiros Pisadeira, 24/11), nº 11 (Grupo Pt 2) e nº 5 (Campainha).
- **Mesa do Gerente:** saiu o nº 10 do "Aguardando"; o histórico ganhou "21/11 #10 Protocolo Geada, postado à mão pelo Vitor".
- **Aviso no Telegram:** não mandado (nada novo para decidir).
- **Ferramenta:** gh CLI funcionou para leitura (`gh run list`), apesar de `gh auth status` dizer token inválido. Sem subagentes (não havia trabalho).

## 22/11 (07h25): rodada da manhã da equipe
- **Analista:** pauta em `data/pauta/2026-11-22.md`. Números iguais aos de ontem (o `ultima.json` ainda é o relatório de 21/11: 7.475 views, 29 inscritos); o commit 693be22 de hoje foi só a rodada de thumbs. Próximo relatório automático: 23/11.
- **Grupo do Prédio Pt 1 parece postado:** a rodada de thumbs de hoje achou um Short novo (`_9eTAbgUSrs`) e pôs nele a thumb do "Grupo do Prédio". Provavelmente o Vitor postou à mão na noite de 21/11. `data/fila.json` ainda tem o Pt 1 em `itens`; não mexi (falta o Vitor confirmar que está público, aí o Publicador passa para `postados`).
- **Hoje (22/11) vira dia de protocolo** (último principal: Pt 1, história). Não há protocolo aprovado na fila; o candidato é o nº 13 (Pisadeira, roteiro). Se não ficar pronto até ~17h, a reserva é o Pt 2 (nº 11, vídeo pronto, continuação direta).
- **Mapa:** 22/11 CAM 04 + Pisadeira nº 13 (espera); 23/11 Dashcam + Pt 2 nº 11 (espera); 24/11 Campainha nº 5 (espera) + protocolo novo nº 14; 25/11 Terreiro nº 12 + vazio (história).
- **Roteirista** (skills protocolo-analog-horror e video-making carregadas; só arte que já existe): **nº 14 "Protocolo Assobiador"** (`roteiros/protocolo_06_assobiador.json`), "Se o Seu Gato Eriçar Pra Janela e Alguém Assobiar", 15 cenas, 93 palavras, ~43 s, 4 regras, gato eriçado na cena 1, corte seco em `esp_assobiador` (estreia), fecho "quantos assobios você ouviu?". O gato termina calmo. Iscas novas: 0 (fila com 2).
- **Ressalvas para o Revisor/Vitor (nº 14):** sem `sombra` própria o motor desenha o Abismo apagado no fundo (mesma ressalva da Pisadeira; uma silhueta `assobiador` em `src/protocolo.py` resolveria); `pessoa:encolhida` não existe, usei `pessoa:silencio`; conferir se os 3 assobios dos sons se ouvem e não parecem apito, e a duração (40 a 45 s).
- **Diretor de Arte:** não acionado (nenhuma imagem faltando).
- **Refazer:** nada com status "refazer". Nenhuma decisão nova do Vitor em `aprovacoes.json` desde 21/11 13h35, então o histórico da Mesa não mudou; o "Aguardando" ganhou o nº 14.
- **Ferramenta:** gh CLI com token inválido; workflows pelo conector do GitHub. Analista e Roteirista rodaram como subagentes.

## 22/11 (10h55): rodada do Revisor e do Publicador
- **Revisor:** nada para revisar. Nenhum item "renderizado" ou "renderizando" em `aprovacoes.json`. Os renders de `refazer-video.yml` de hoje (45024118569 a 45025849302) são todos do E Se Fosse Real? e já terminaram; nenhum do terror rodando.
- **Publicador:** nenhum vídeo novo para mandar. Fila sem mudança: Grupo do Prédio Pt 1 (provavelmente já postado à mão, falta o Vitor confirmar), CAM 04 e Dashcam, todos parados pelo limite do Upload-Post (10/10, volta ~17/12; já com o Vitor desde 21/11 12h10).
- **Principal de hoje (22/11 18h47, dia de protocolo):** não há vídeo aprovado na fila, mas há coisa esperando o Vitor (nº 11 Grupo Pt 2, vídeo pronto, reserva; nº 13 Pisadeira, roteiro), então não mandei aviso.
- **Esperam o Vitor:** nº 14, 13 e 12 (roteiros), nº 11 (Grupo Pt 2) e nº 5 (Campainha). Nenhuma decisão nova desde 21/11 13h35.
- **Roteirista:** nada com status "refazer".
- **Mesa do Gerente:** sem mudança (o "Aguardando" já tem só nº 14, 13, 12, 11 e 5; histórico sem decisão nova).
- **Aviso no Telegram:** não mandado (nada novo para decidir).
- **Ferramenta:** gh CLI funcionou para leitura (`gh run list`, `gh run view`) apesar de `gh auth status` dizer token inválido. Sem subagentes (não havia trabalho).

## 22/11 (15h55): rodada do Revisor e do Publicador
- **Revisor:** nada para revisar. Nenhum item "renderizado" ou "renderizando" em `aprovacoes.json`. Nenhum render novo de `refazer-video.yml` desde 13h07 UTC (os de hoje são todos do E Se Fosse Real? e terminaram).
- **Publicador:** nenhum vídeo novo para mandar. Às 14h41 UTC rodou um `fila.yml` manual em modo Telegram (run 45034176843) com a CAM 04 (próxima da fila) para post à mão; a fila não mudou. Grupo do Prédio Pt 1, CAM 04 e Dashcam seguem parados pelo limite do Upload-Post (já com o Vitor desde 21/11 12h10).
- **Principal de hoje (22/11 18h47):** sem vídeo aprovado na fila, mas há coisa esperando o Vitor (nº 11 Grupo Pt 2, vídeo pronto; nº 13 e 14, roteiros de protocolo), então não mandei aviso.
- **Esperam o Vitor:** nº 14, 13 e 12 (roteiros), nº 11 (Grupo Pt 2) e nº 5 (Campainha). Nenhuma decisão nova desde 21/11 13h35.
- **Roteirista:** nada com status "refazer".
- **Mesa do Gerente:** sem mudança.
- **Aviso no Telegram:** não mandado (nada novo para decidir).
- **Ferramenta:** gh CLI funcionou para leitura apesar de `gh auth status` dizer token inválido. Sem subagentes (não havia trabalho).

## 22/11 (19h08): reserva da fila, turno tarde
- **Agendado das 18h47:** `fila.yml` (run 45068642443, 20:49 UTC) falhou no upload do Grupo do Prédio Pt 1: Upload-Post 429 `monthly_limit_reached` (10/10, período começou em 17/11).
- **Reserva:** não postei à mão. O mesmo limite bloquearia o upload; não insisti. Fila intacta (Grupo Pt 1, CAM 04, Dashcam). Nenhum post hoje.
- **Aviso:** Vitor avisado por notificação.

## 22/11 (noite): requel em bunker (Roteirista, conversa com o Vitor)
- Referência do Vitor: "Sobrevivendo 1 Ano Trancado num Bunker | FILME COMPLETO" (@leonofimdomundo, 66 mil em 3 dias): boneco fixo + fundos ilustrados, sobrevivência dia a dia, Shorts que viram um filme longo. Nada do personagem, nome ou história deles.
- O Vitor escolheu: requel do Pode Entrar? com o protagonista trancado num bunker.
- Rascunho (não proposto): série "O Bunker do Vô", `roteiros/bunker_01.json` (Dia 1: A Escotilha, 18 cenas, 112 palavras). Nando se tranca no bunker que o avô fez para o bug do milênio no Dia 1 da geada; o vizinho Seu Jair bate às 3h, descalço e sem tremer. Segue a regra do vídeo com vida (até 8 palavras por cena, cenário no máximo 3 vezes).
- Depende do OK do Vitor e de arte nova (boneco do Nando, 8 cenários e 1 cena especial, contador de dias/latas na tela).

## 23/11 (07h25): rodada da manhã da equipe
- **Analista** (subagente): pauta em `data/pauta/2026-11-23.md`, com relatório novo (run 45155830250). Canal com 8.220 views (+745 desde 21/11) e 35 inscritos (+6). % assistido cai com a duração: fitas de 20 a 27 s ficam em 69 a 76%, protocolos de 54 s em 50 a 61%, histórias de 73 a 100 s em 31 a 36%. Feed de Shorts = 92 a 96% do tráfego.
- **Descobertas no relatório:**
  - **CAM 04 já foi postada** (`atlITzZFEtU`, 22/11): 1.131 views em ~1 dia, a largada mais rápida do canal.
  - **Grupo do Prédio Pt 1** (`_9eTAbgUSrs`, 21/11, 73 s) tem só 4 views; o Geada, no mesmo período, fez 1.386. Precisa o Vitor conferir se está público.
  - `data/fila.json` ainda tem CAM 04 e Pt 1 em `itens` (não mexi; é do Publicador, com confirmação do Vitor). Com isso só a Dashcam é isca aprovada de verdade.
- **Hoje 23/11 = protocolo** (último principal postado: Pt 1, história). Sem protocolo aprovado; candidatos nº 14 Assobiador (preferido, tem gato) e nº 13 Pisadeira, com o Vitor.
- **Mapa:** 23/11 Dashcam + nº 14/13; 24/11 nº 5 Campainha + nº 11 Pt 2 (só se o Pt 1 estiver público); 25/11 nº 12 Terreiro + o protocolo que sobrar; 26/11 vazio → coberto pelos roteiros de hoje.
- **Roteirista** (subagente; skills video-making e protocolo-analog-horror carregadas; só arte que já existe):
  - **nº 15 "Câmera 4, Ep. 1: O 13º Andar"** (`roteiros/camera4_01.json`), história para 26/11 18h47: 16 cenas, 89 palavras, ~50 s, VHS/CFTV em 12 cenas, susto `esp_moradora`, voto A escada / B elevador. Começa onde a CAM 04 parou.
  - **nº 16 "Fita da Farmácia 03"** (`roteiros/iscas/isca_12_farmacia3.json`), isca para 26/11 11h47: 6 cenas, 32 palavras, ~22 s, susto `esp_cliente_estoque` (estreia), virada: a câmera mostra o corredor vazio.
- **Ressalvas para o Revisor/Vitor:** o boneco `adulto` tem cara de criança, então o Seu Joaquim só aparece de costas e pequeno (cena 15); não há arte de interfone (close no painel de latão da portaria); `elevador_porta` e `farmacia_corredor2` saem escuros na prova; o 8º andar reaproveita o desenho do `corredor_camera4`. Se a história passar de 55 s: `"ritmo": 1.05` ou cortar a cena 4.
- **Diretor de Arte:** não acionado (os roteiros rodam com o banco atual). Para o futuro: boneco próprio do Seu Joaquim (idoso, cabelo branco, uniforme) e arte do interfone.
- **Refazer:** nada com status "refazer". Nenhuma decisão nova do Vitor em `aprovacoes.json` desde 21/11.
- **Mesa do Gerente:** "Aguardando" ganhou nº 16 e 15, e as faixas dos nº 5, 11, 12, 13 e 14 foram atualizadas pelo mapa novo; histórico ganhou "22/11 #9 CAM 04 postada à mão".
- **Aprendizado (Analista):** cada meio minuto a mais custa ~15 pontos de % assistido. História até 50 s, isca até 25 s; se não couber, vira 2 episódios.
- **Ferramenta:** gh CLI funcionou para disparar workflows nesta rodada (apesar de `gh auth status` dizer token inválido).

## 23/11 (13h55 UTC): rodada do Revisor e do Publicador
- **Revisor:** nada para revisar. Nenhum item "renderizado" ou "renderizando" em `aprovacoes.json`. Os renders de hoje em `refazer-video.yml` são todos do E Se Fosse Real? (último 13:08 UTC, terminado).
- **Publicador:** nenhum vídeo novo para mandar. Fila sem mudança (Grupo Pt 1, CAM 04, Dashcam; CAM 04 e Pt 1 já postados segundo o Analista, aguardando o Vitor confirmar a limpeza).
- **Principal de hoje (23/11 18h47, protocolo):** sem protocolo aprovado na fila, mas nº 13 Pisadeira e nº 14 Assobiador esperam o Vitor, então não mandei aviso.
- **Esperam o Vitor:** nº 16, 15, 14, 13, 12 (roteiros), nº 11 (Grupo Pt 2) e nº 5 (Campainha). Nenhuma decisão nova desde 21/11 13h35.
- **Roteirista:** nada com status "refazer".
- **Mesa do Gerente:** sem mudança (já estava em dia desde a rodada das 07h25).
- **Aviso no Telegram:** não mandado (nada novo para decidir).
- **Ferramenta:** gh CLI funcionou para leitura apesar de `gh auth status` dizer token inválido. Sem subagentes (não havia trabalho).

## 23/11 (15h10 UTC): reserva da fila, turno manhã
- **Agendamento das 11h47 não disparou** (nenhuma execução `schedule` do fila.yml hoje de manhã; as duas últimas agendadas, 22/11 20h49 e 23/11 01h58 UTC, falharam).
- **Não postei à mão:** a primeira isca em `itens` é a CAM 04, que já saiu em 22/11 (`atlITzZFEtU`). Disparar o fila.yml postaria a CAM 04 de novo. A Dashcam só sai depois que a CAM 04 e o Pt 1 forem tirados de `itens` (limpeza que espera o Vitor).
- Aviso mandado ao Vitor por notificação.

## 23/11 (18h55 UTC): rodada do Revisor e do Publicador
- **Revisor:** nada para revisar. Nenhum item "renderizado" ou "renderizando" em `aprovacoes.json`. Nenhum render do terror em `refazer-video.yml` hoje (os de hoje são do E Se Fosse Real?, todos terminados).
- **Publicador:** nenhum vídeo novo para mandar. Fila já limpa (commit 6f8a0a9): só a Dashcam em `itens`. Às 15h47 UTC rodou um `fila.yml` manual (run 45209246875); a fila não mudou.
- **Principal de hoje (23/11 18h47, protocolo):** sem protocolo aprovado na fila, mas nº 14 Assobiador e nº 13 Pisadeira esperam o Vitor, então não mandei aviso.
- **Esperam o Vitor:** nº 16, 15, 14, 13, 12 (roteiros), nº 11 (Grupo Pt 2) e nº 5 (Campainha). Nenhuma decisão nova desde 21/11 13h35.
- **Roteirista:** nada com status "refazer".
- **Mesa do Gerente:** sem mudança (nada novo pendente nem decidido desde a rodada das 07h25).
- **Aviso no Telegram:** não mandado (nada novo para decidir).
- **Ferramenta:** gh CLI funcionou para leitura apesar de `gh auth status` dizer token inválido. Sem subagentes (não havia trabalho).

## 23/11 (22h10 UTC): reserva da fila, turno tarde
- **Agendamento das 18h47 não disparou** (nenhuma execução `schedule` do fila.yml hoje).
- **Não postei à mão:** o Grupo do Prédio (Parte 2) já está no YouTube (`iseuGKOPE5M`, thumb às 21h38 UTC), postado pelo Vitor depois do envio pelo Telegram (run 45261575576).
- **Atenção:** o Pt 2 continua em `itens` do `data/fila.json`. O próximo fila.yml da tarde postaria de novo. A limpeza espera o Vitor. A Dashcam 04:02 (isca) também segue em `itens` e não aparece no YouTube.

## 24/11 (07h25): rodada da manhã da equipe
- **Analista** (subagente): pauta em `data/pauta/2026-11-24.md`, com o relatório de hoje (já gravado pela rodada automática; não rodei o youtube.yml de novo). Canal com 9.619 views (+1.399 desde 23/11) e 36 inscritos (+1). Retenção nova só do Protocolo Geada (58 s): 48,9% assistido, 100% / 44% / 23%, 8 inscritos (2º do canal, atrás do Guizo). CAM 04 em 1.114 views, ainda sem retenção.
- **Fila desatualizada de novo:** os dois itens em `itens` de `data/fila.json` já estão no YouTube: **Dashcam 04:02** (`vp0on5WliLU`, 23/11, 188 views no 1º dia; o render saiu com 35 s) e **Grupo do Prédio Pt 2** (`iseuGKOPE5M`, 23/11, 28 views). A fila aprovada de verdade está vazia. Risco de o `fila.yml` repostar. Não mexi (é do Publicador, com o Vitor). O Pt 1 segue com 5 views (conferir se está público); a pauta não pede Pt 3.
- **Hoje 24/11 = protocolo** (último principal: Pt 2, história). Sem protocolo aprovado; candidatos nº 14 Assobiador (preferido, tem gato) e nº 13 Pisadeira, com o Vitor. Aprovar até ~15h.
- **Mapa:** 24/11 Campainha nº 5 + nº 14/13; 25/11 Terreiro nº 12 + Câmera 4 Ep. 1 nº 15 (adiantado de 26/11); 26/11 Farmácia 03 nº 16 + o protocolo que sobrar; 27/11 vazio → coberto pelos roteiros de hoje.
- **Roteirista** (subagente; skill video-making carregada; só arte que já existe):
  - **nº 17 "Turno da Madrugada, Ep. 1: Duas Vezes"** (`roteiros/turno_01.json`), história para 27/11 18h47: 15 cenas, 71 palavras, ~45 a 49 s (`ritmo` 1.08), VHS com 5 cenas de CFTV, susto `esp_cliente_balcao2`. Continua da Fita 03 e honra as duas escolhas (tranca os fundos e depois foge pela frente). Voto A voltar pela irmã / B ligar para casa.
  - **nº 18 "CAM 02 | GARAGEM | 03:13"** (`roteiros/iscas/isca_13_garagem.json`), isca para 27/11 11h47: 6 cenas, 27 palavras, ~20 a 23 s, susto `esp_moradora`, 19/11/1998, noite anterior ao Ep. 1 (não toca no voto). Virada: planta antiga com 13 andares. Pergunta "Quem morava no treze?".
- **Ressalvas para o Revisor/Vitor:** a Bia não aparece (o boneco "mulher" destoa), como nas Fitas; `telefone_casa` é uma cozinha, close no telefone para esconder o fogão; a planta de 1979 com 13 andares é cânone novo (precisa do OK do Vitor); CAM 09 criada para o subsolo; se a isca passar de 25 s, cortar a cena 2; se a história passar de 50 s, ritmo 1.1 ou cortar a cena 3.
- **Diretor de Arte:** não acionado (nenhuma imagem faltando).
- **Refazer:** nada com status "refazer".
- **Mesa do Gerente:** "Aguardando" ganhou nº 18 e 17, saiu o nº 11 (decidido) e as faixas dos nº 13, 14 e 15 foram atualizadas pelo mapa novo; histórico ganhou "23/11 #11 Grupo Pt 2 aprovado e postado à mão" e "23/11 #8 Dashcam postada à mão".
- **Aprendizado (Analista):** o que conta é a duração do render, não a do roteiro. A Dashcam (32 palavras) deu 35 s e largou 6 vezes pior que a CAM 04 (33 palavras, 26 s). Conte pausas e sons; isca acima de 25 s no render é cortada antes de ir ao Vitor.
- **Ferramenta:** gh CLI funcionou para disparar workflows apesar de `gh auth status` dizer token inválido. Repo usado em /home/claude/terror-bot (clone já existente). Analista e Roteirista rodaram como subagentes.

## 24/11 (13h55 UTC): rodada do Revisor e do Publicador
- **Revisor:** nada para revisar. Nenhum item "renderizado" ou "renderizando" em `aprovacoes.json`. Os renders de hoje em `refazer-video.yml` são todos do E Se Fosse Real? (último 13:13 UTC, terminado).
- **Publicador:** nenhum vídeo novo para mandar.
- **Principal de hoje (24/11 18h47, protocolo):** sem protocolo aprovado, mas nº 14 Assobiador e nº 13 Pisadeira esperam o Vitor. A isca das 11h47 (nº 5 Campainha) também espera.
- **Fila com risco de repost:** Dashcam 04:02 e Grupo do Prédio Pt 2 já estão no YouTube, mas seguem em `itens` de `data/fila.json`. A trava do `fila.py` só conta posts do dia, não confere o YouTube, então o agendamento das 11h47/18h47 pode repostar. Não mexi na fila (espera o OK do Vitor).
- **Esperam o Vitor:** nº 18, 17, 16, 15, 14, 13, 12 (roteiros) e nº 5 (Campainha). Nenhuma decisão nova desde 23/11 20h38 (nº 11).
- **Roteirista:** nada com status "refazer".
- **Mesa do Gerente:** sem mudança (já em dia desde a rodada das 07h25).
- **Aviso no Telegram:** mandado (run 45408419989), pedindo o OK para mover Dashcam e Pt 2 para `postados`.
- **Ferramenta:** clone novo em /home/claude/terror-bot-git. gh CLI funcionou apesar de `gh auth status` dizer token inválido. Sem subagentes (não havia trabalho).

## 24/11 manhã (reserva da fila, 12h09)
- O agendado das 11h47 não disparou. Rodei fila.yml à mão (turno manha, run 45422379091) para a isca "Dashcam 04:02": falhou. Upload-Post recusou (429, monthly_limit_reached): 10 de 10 envios do plano grátis usados, contagem desde 17/11. Nada saiu e o item continua na fila. Não tentei de novo. **Erro meu:** não li o diário antes; a Dashcam já está no YouTube (vp0on5WliLU, 23/11), então eu teria repostado. A falha do Upload-Post evitou o repost. Os dois itens em `itens` (Dashcam e Pt 2) já saíram: a fila aprovada real está vazia e o próximo fila.yml tentaria repostar. Precisa do Vitor: limpar a fila (mover os dois para `postados`) e decidir o Upload-Post (plano pago ou postar direto pela API do YouTube).

## 24/11 (13h, conversa com o Vitor)
- **nº 5 Câmera da Campainha 01:58** aprovada e postada à mão pelo Vitor. Registrada em `aprovacoes.json` e em `postados` de `data/fila.json`.
- Dashcam e Grupo Pt 2 seguem em `itens` (já no ar); a limpeza ainda espera o OK do Vitor.
- Com o OK do Vitor, Dashcam 04:02 (`vp0on5WliLU`) e Grupo do Prédio Pt 2 (`iseuGKOPE5M`) saíram de `itens` e foram para `postados`. A fila aprovada ficou vazia; não há mais risco de repost.

## 24/11 (19h00 UTC): rodada do Revisor e do Publicador
- **Revisor:** nada para revisar. Nenhum item "renderizado" ou "renderizando" em `aprovacoes.json`. Os renders de hoje em `refazer-video.yml` são todos do E Se Fosse Real? (último 15:46 UTC, terminado).
- **Publicador:** nenhum vídeo novo para mandar. Fila aprovada (`itens`) vazia; Campainha, Dashcam e Grupo Pt 2 já em `postados`.
- **Principal de hoje (24/11 18h47, protocolo):** sem protocolo aprovado, mas nº 14 Assobiador e nº 13 Pisadeira esperam o Vitor, então não mandei aviso. Lembrete: o Upload-Post segue no limite do mês, então mesmo aprovado o vídeo sai à mão.
- **Esperam o Vitor:** nº 18, 17, 16, 15, 14, 13, 12 (roteiros). Decisões novas desde a última rodada: nº 5 Campainha aprovada e postada à mão (~13h) e a limpeza da fila (Dashcam e Pt 2 para `postados`).
- **Roteirista:** nada com status "refazer".
- **Mesa do Gerente:** saiu o nº 5 de "Aguardando"; o Histórico ganhou "24/11 #5 Campainha aprovada e postada à mão" e "24/11 Fila: Dashcam e Pt 2 para postados".
- **Aviso no Telegram:** não mandado (nada novo para decidir).
- **Ferramenta:** clone novo em /home/claude/terror-bot-git. gh CLI funcionou apesar de `gh auth status` dizer token inválido. Sem subagentes (não havia trabalho).

## 25/11 (07h25): rodada da manhã da equipe
- **Regra nova do Vitor (25/11):** 2 posts todo dia (11h47 e 18h47). Em 24/11 só saiu 1 (sem principal), porque os roteiros esperavam aprovação e ninguém cobrou.
- **Decisões do Vitor desde a última rodada:** aprovou os roteiros nº 12 Terreiro (07h02), nº 13 Pisadeira (07h08), nº 16 Farmácia 03 (07h12) e nº 15 Câmera 4 Ep. 1 (07h19). Renders: 12 e 13 prontos e já mandados como vídeos nº 19 e nº 20; 16 renderizado (falta o Revisor); 15 renderizando (run 45593828707).
- **Analista** (subagente): pauta em `data/pauta/2026-11-25.md`, relatório novo (run 45594935642). Canal com 11.905 views (+2.286) e 39 inscritos (+3). CAM 04 com retenção: 68,0% assistido, 125% / 62% / 39%, mas só 1 inscrito (isca puxa view, protocolo traz inscrito: Geada 8). Campainha 01:58 (20 s) fez 1.194 views em menos de 1 dia, o melhor 1º dia do canal. Dashcam (35 s) em 522. Geada virou o vídeo com mais views (1.392). Grupo Pt 1 está público (4 views no Analytics), só não teve distribuição.
- **Alternância:** último principal postado foi história (Grupo Pt 2, 23/11) → hoje protocolo, 26 história, 27 protocolo, 28 história. Por isso o nº 17 Turno Ep. 1 (história) passou de 27/11 para 28/11 e o nº 14 Assobiador ocupa 27/11 18h47.
- **Mapa:** 25/11 nº 19 Terreiro + nº 20 Pisadeira (vídeos, esperam o Vitor) | 26/11 nº 16 Farmácia 03 (renderizada) + nº 15 Câmera 4 Ep. 1 (renderizando) | 27/11 nº 18 Garagem + nº 14 Assobiador (roteiros) | 28/11 11h47 **vazia**, 18h47 nº 17 Turno Ep. 1. Fila aprovada: 0 de 6 faixas.
- **Roteirista:** 0 roteiros hoje. As 6 faixas de 25 a 27/11 têm candidato e a regra é não acumular o que o Vitor não viu. Nada com status "refazer". Amanhã: isca de 28/11 11h47 (sugestão do Analista: nova noite da Câmera da Campainha, 20 s no render).
- **Riscos para o Vitor/Revisor:** Terreiro com 27 s (teto 25) e voz 89% (seção 3 pede 90%); Pisadeira com 59 s (teto 55).
- **Diretor de Arte:** não acionado (nenhuma imagem faltando).
- **Mesa do Gerente:** "Aguardando" agora tem nº 20, 19, 18, 17 e 14 com as faixas novas (saíram 12, 13, 15 e 16, já aprovados); o Histórico ganhou as 4 aprovações de hoje.
- **Aviso no Telegram:** mandado (run 45595485206) com /aprovar 19 e 20 para hoje e 18, 14 e 17 para 27 e 28/11.
- **Aprendizado (Analista):** escrever a isca para 18 s, porque o render soma 5 a 15 s (20 s → 1.194 views; 26 s → 1.114; 35 s → 522).
- **Ferramenta:** clone novo em /home/claude/terror-bot-git. gh CLI funcionou apesar de `gh auth status` dizer token inválido.

## 25/11 (10h55): rodada do Revisor e do Publicador
- **Revisor:** conferiu os 5 renders novos (nº 14, 15, 16, 17 e 18), com a folha de quadros e o log de cada um. Os nº 12 e 13 já estavam com o Vitor como vídeos nº 19 e 20 (as ressalvas de duração e voz seguem no resumo deles).
  - **nº 15 Câmera 4 Ep. 1:** passou. 55 s, Gemini 88% (a nota baixa vem de 1301, "treze zero" e Seu Joaquim; as legendas estão certas). Cenário no máximo 3x, susto esp_moradora. Ressalva: o close de costas do Seu Joaquim na escada é grande.
  - **nº 17 Turno Ep. 1:** passou. 44 s, Gemini 96%. Ressalva: abaixo do alvo de 50 s de história.
  - **nº 16 Farmácia 03:** reprovada por 26 s (teto da isca 25 s). Refeita com `ritmo` 1.1 e `pausa_extra` 0.5 no susto (run 45628901016): **23 s, Gemini 91%**, aprovada.
  - **nº 18 Garagem:** reprovada. O render saiu sem a Enceladus (429 no Gemini; a reserva Edge também falhou). A busca "slow footsteps concrete" virou "slow footsteps". O 2º render (run 45630752976) também falhou: a **cota diária do Gemini TTS acabou** ("You exceeded your current quota", flash e pro). Não mandei ao Vitor.
  - **nº 14 Assobiador:** reprovado. 51 s, Gemini 92%, mas o Freesound não achou os assobios das cenas 2 e 13, e o da cena 6 virou "Whistle and Explosion Single_Firework" (som de fogos). O final "Você contou quantos assobios ouviu?" ficaria sem sentido. As buscas viraram "human whistling" (as 3), "footsteps leaves" e "window close". **Não renderizei de novo** porque a cota do Gemini acabou. Falta 1 refação para cada um.
- **Publicador:** títulos e legendas afinados: Câmera 4 com "Ela aparece mais perto a cada câmera... escada ou elevador?" e Turno mais curto; as duas legendas agora dizem qual é o A e qual é o B. Propostos ao Vitor: **nº 21 Câmera 4 Ep. 1 (Qui 26/11 18h47)**, **nº 22 Farmácia 03 (Qui 26/11 11h47)** e **nº 23 Turno Ep. 1 (Sáb 28/11 18h47)**.
- **Erro meu (corrigido):** mandei as propostas da Câmera 4 e do Turno com 20 s de intervalo. As duas pegaram o nº 21; a do Turno não gravou (conflito no push), mas a mensagem com botões "/aprovar 21" chegou ao Vitor. Reenviei o Turno como nº 23 e avisei. **Regra:** mandar uma proposta por vez e esperar o aprovacao.yml terminar antes da próxima.
- **Fila:** `itens` vazia. Hoje 11h47 (nº 19) e 18h47 (nº 20) esperam o Vitor, então não mandei aviso de faixa vazia. Mapa: 26/11 nº 22 + nº 21; 27/11 Garagem + Assobiador (re-render pendente); 28/11 11h47 **vazia**, 18h47 nº 23.
- **Próximo passo:** a cota do Gemini volta por volta das 05h (meia-noite do Pacífico). A rodada das 07h23 de 26/11 deve renderizar **primeiro a Garagem (nº 18) e depois o Assobiador (nº 14)**, um por vez, conferir a voz no log e se os sons dos assobios são de assobio humano. Na rodada das 15h23 de hoje, a cota provavelmente ainda não voltou: não renderizar.
- **Roteirista:** nada com status "refazer".
- **Mesa do Gerente:** "Aguardando" tem agora os nº 23, 22, 21, 20 e 19 (saíram os roteiros 18, 17 e 14, já aprovados). O Histórico ganhou as aprovações dos nº 18 (07h30), 17 (07h40) e 14 (07h49).
- **Ferramenta:** clone novo em /home/claude/terror-bot-git. gh CLI funcionou apesar de `gh auth status` dizer token inválido. Sem subagentes; os papéis foram feitos em sequência.
- 25/11 13h26: **o Vitor postou o Protocolo Assobiador (nº 14) à mão**, na faixa das 11h47. NÃO re-renderizar: o nº 14 está como "postado". Mapa novo: hoje 18h47 Pisadeira (nº 20); 26/11 Farmácia 03 (nº 22) e Câmera 4 (nº 21); 27/11 Garagem (nº 18) e Turno (nº 23); 28/11 11h47 Fita do Terreiro (nº 19, que fecha o buraco).

## 25/11 (15h55): rodada do Revisor e do Publicador
- **Revisor:** o único item "renderizado" sem vídeo proposto é o nº 18 Garagem (run 45630752976). O log confirma: 429 "You exceeded your current quota" no flash e no pro, então saiu sem a Enceladus. Não renderizei de novo: a cota ainda está esgotada (o render do canal 2 às 18h28 UTC bateu no mesmo limite). Falta 1 refação; fazer na rodada das 07h23 de 26/11. Os outros "renderizado" (12, 13, 15, 16, 17) já estão com o Vitor como vídeos 19 a 23. Nada "renderizando".
- **Publicador:** nenhum vídeo novo para mandar. `itens` da fila vazia.
- **Principal de hoje (25/11 18h47):** a Pisadeira (nº 20) espera o /aprovar, então não é faixa sem candidato.
- **Faixa vazia nova:** Sex 27/11 18h47 (protocolo). O Assobiador, que ocupava a faixa, saiu hoje à mão às 11h47. Mapa: 26/11 nº 22 + nº 21 | 27/11 nº 18 Garagem (re-render) + **vazia** | 28/11 nº 19 Terreiro + nº 23 Turno. Fila aprovada: 0 de 6.
- **Roteirista:** nada com status "refazer". Pauta de 26/11: um protocolo para 27/11 18h47 (ou o Vitor põe o Turno nela e a vaga vira 28/11).
- **Mesa do Gerente:** no "Aguardando", o nº 19 passou para a faixa Sáb 28/11 11h47. O Histórico ganhou "25/11 #14 Assobiador postado à mão às 13h26".
- **Aviso no Telegram:** mandado (run 45680224105): faixa de 27/11 18h47 vazia + lembrete do /aprovar 20.
- **Ferramenta:** clone novo em /home/claude/terror-bot-git. gh CLI funcionou apesar de `gh auth status` dizer token inválido. Sem subagentes; os papéis foram feitos em sequência.

## 25/11 (18h35): reserva da fila (Publicador, turno tarde)
- Hoje saiu 1 post (Assobiador, à mão às 13h26). `itens` da fila vazia: sem principal para 18h47. Não mandei outro tipo no lugar.
- Aviso mandado (run 45705540453 + push) com /aprovar 20 (Pisadeira), 21 (Câmera 4 Ep. 1) ou 23 (Turno Ep. 1). Upload-Post segue no limite: aprovado, vai pelo Telegram.

## 26/11 (07h25): rodada da manhã da equipe
- **Analista** (subagente): pauta em `data/pauta/2026-11-26.md`, relatório novo (run 45801155470, ~13 min por causa da instalação do FFmpeg). Canal com 13.702 views (+1.797) e 45 inscritos (+6), 21 vídeos. Assobiador com 938 views em menos de 1 dia (provável fonte dos +6). Retenção nova: Dashcam (35 s) 43,0% assistido e 39% no início (CFTV fixa: 59 a 61%), 0 inscrito; Grupo Pt 2 (64 s) 30,5%. Pisadeira e Terreiro **não** estão no ar (o canal bate com `aprovacoes.json`).
- **Em 25/11 saiu só 1 post** (Assobiador, à mão, faixa 11h47); 18h47 ficou vazia (Pisadeira nº 20 sem /aprovar).
- **Alternância:** último principal = Assobiador (protocolo) → Qui 26 história, Sex 27 protocolo, Sáb 28 história.
- **Mapa:** Qui 26/11 nº 22 Farmácia 03 + nº 21 Câmera 4 Ep. 1 | Sex 27/11 nº 18 Garagem (roteiro aprovado, falta render válido) + nº 20 Pisadeira (passou de 25/11) | Sáb 28/11 nº 19 Terreiro + nº 23 Turno Ep. 1. Fila aprovada: 0 de 6. Próximas faixas vazias: Dom 29/11 (isca e protocolo), prioridade da rodada de amanhã.
- **Roteirista:** 0 roteiros hoje (as 6 faixas têm candidato; regra de não acumular o que o Vitor não viu). Nada com status "refazer". Reserva para Dom 29/11 11h47: nova noite da Câmera da Campainha (18 s no roteiro), confirmar com a retenção da 01:58.
- **Render:** não renderizei (a rodada da manhã não renderiza). **A Garagem (nº 18) precisa ser refeita pelo Revisor na rodada das 10h53**, com a cota do Gemini já renovada, conferindo a Enceladus no log.
- **Diretor de Arte:** não acionado (nenhuma imagem faltando).
- **Mesa do Gerente:** "Aguardando" com as faixas novas (nº 22 e 21 HOJE com prazo, nº 20 para Sex 27/11 18h47, nº 19 Sáb 28/11 11h47). Histórico sem linha nova: nenhuma decisão do Vitor desde o Assobiador (25/11 13h26, já registrado).
- **Aviso no Telegram:** mandado (run 45803727688) com /aprovar 22 e 21 para hoje, 20 para amanhã 18h47, 19 e 23 para sábado.
- **Aprendizado (Analista):** o primeiro segundo decide e câmera fixa ganha: o 1º quadro precisa do carimbo de lugar e horário e de algo errado à vista antes da primeira fala.
- **Ferramenta:** clone novo em /home/claude/terror-bot-git. gh CLI funcionou apesar de `gh auth status` dizer token inválido. Analista como subagente; os outros papéis feitos em sequência.

## 26/11 (10h55): rodada do Revisor e do Publicador
- **Decisões do Vitor desde a manhã:** nenhuma. Os vídeos nº 19 a 23 continuam pendentes.
- **Revisor:** o único "renderizado" sem vídeo proposto era o nº 18 Garagem. Com a cota do Gemini renovada, fiz a 2ª e última refação (run 45833867073): **voz Enceladus (gemini-2.5-flash-preview-tts), tomada 2 com 100%** (a tomada 1 tinha 52% e foi descartada), **24 s**, 6 cenas. Checklist: garagem e elevador 2x cada; susto esp_moradora no 13º; legenda sem tapar o rosto; sem personagem, então nada flutuando; sem gore. **Passou**, com ressalvas: o "elevator ding" virou "snd_elevator_power_down" (som de elevador desligando, não um ding); a planta_andar escurece no último segundo; 24 s fica perto do teto de 25 s; o 1º quadro não mostra nada errado antes da fala (aprendizado de hoje do Analista). Nada "renderizando" e nenhum render de mais de 40 min.
- **Publicador:** título trocado para "3h13: o elevador subiu sozinho até o 13º... o prédio só tem 12 📼 #shorts", que repete o gancho da CAM 04 (1.131 views); legenda mantida. Proposto como **vídeo nº 24** (run 45834926885), faixa **Sex 27/11 11h47**.
- **Fila:** `itens` vazia. As duas faixas de hoje têm candidato esperando o Vitor (nº 22 às 11h47 e nº 21 às 18h47), então o principal de hoje não está "sem nada". Mapa: Qui 26/11 nº 22 + nº 21 | Sex 27/11 nº 24 Garagem + nº 20 Pisadeira | Sáb 28/11 nº 19 Terreiro + nº 23 Turno. Faltam Dom 29/11 (isca e protocolo), para a rodada de amanhã às 07h23.
- **Roteirista:** nada com status "refazer".
- **Mesa do Gerente:** "Aguardando" ganhou o nº 24 em cima, e o prazo do nº 22 passou para ~11h30. Histórico sem linha nova (nenhuma decisão do Vitor).
- **Aviso no Telegram:** mandado, com o nº 24 novo e a lembrança do nº 22, que sai às 11h47.
- **Ferramenta:** clone novo em /home/claude/terror-bot-git. gh CLI funcionou apesar de `gh auth status` dizer que o token é inválido. Sem subagentes; os papéis foram feitos em sequência.

## 26/11 (11h35): reserva da fila (Publicador, turno manhã)
- Nenhum post hoje ainda. `itens` da fila vazia: sem isca para 11h47. Não mandei outro tipo no lugar.
- Aviso mandado (run 45840318065 + push) com /aprovar 22 (Farmácia 03, faixa de hoje), 24 (Garagem, Sex 27/11) e 19 (Terreiro, Sáb 28/11). Upload-Post segue no limite: aprovado, vai pelo Telegram.

## 26/11 (15h58): rodada do Revisor e do Publicador (tarde)
- **Decisões do Vitor desde as 10h55:** nenhuma. Os vídeos nº 19 a 24 continuam pendentes; nada com status "refazer".
- **Revisor:** todos os "renderizado" (12, 13, 15, 16, 17, 18) já têm vídeo proposto (19 a 24). Nada "renderizando" e nenhum render de mais de 40 min (último refazer-video: 45833867073, ok). Nada a refazer.
- **Publicador:** nenhum vídeo novo. `itens` da fila vazia. A faixa de hoje 11h47 passou sem isca (nº 22 sem /aprovar). O principal de hoje 18h47 tem candidato esperando (nº 21), então não é "faltando sem nada pendente". Mapa: Sex 27/11 nº 24 + nº 20 | Sáb 28/11 nº 19 + nº 23 | Dom 29/11 o nº 22 pode cobrir a isca; falta o protocolo de Dom 29/11 (rodada de amanhã 07h23).
- **Mesa do Gerente:** no "Aguardando", o nº 22 passou para "próxima isca livre: Dom 29/11 11h47". Histórico sem linha nova.
- **Aviso no Telegram:** não mandado (nada novo; os lembretes do nº 21 e do nº 22 já foram às 10h55 e 11h35).
- **Ferramenta:** clone novo em /home/claude/terror-bot-git; gh CLI funcionou. Sem subagentes; papéis em sequência.

## 26/11 (18h34): reserva da fila (Publicador, turno tarde)
- Nenhum post hoje (11h47 passou sem isca). `itens` da fila vazia: sem principal para 18h47. Não mandei outro tipo no lugar.
- Aviso mandado (run 45899024960 + push) com /aprovar 21 (Câmera 4 Ep. 1, faixa de hoje), 23 (Turno Ep. 1) ou 20 (Pisadeira). Upload-Post segue no limite: aprovado, vai pelo Telegram.
- 26/11 19h: **o Vitor aprovou o agendamento direto no YouTube para o terror.** O fila.yml roda às 11h31 e 18h31 (cron) com `agendar`: o vídeo sobe privado e sai sozinho às 11h47 e 18h47. O Publicador confere às 11h40 e 18h40. O Telegram fica só como plano B (cota da API). A aprovação do Vitor continua obrigatória para entrar na fila.

## 27/11 (07h25): rodada da manhã da equipe
- **Decisões do Vitor desde a última rodada:** em 26/11 às 19h00 aprovou o nº 20 Pisadeira, que saiu às 19h01. Também postou à mão a **Garagem (nº 24)** em 26/11, com 1.159 views em menos de 1 dia. Marquei o nº 24 como "postado" em `aprovacoes.json` para não sair duplicado. Nada com status "refazer".
- **Analista** (papel feito por mim, sem subagente): pauta em `data/pauta/2026-11-27.md`, com relatório novo. Canal com 15.014 views (+1.312), 52 inscritos (+7) e 23 vídeos. A Campainha 01:58 teve 68,7% assistido e 4 inscritos. Assobiador com 1.084 views; Pisadeira com 577 em ~12 h.
- **Alternância:** o último principal foi a Pisadeira (protocolo) → Sex 27 história, Sáb 28 protocolo, Dom 29 história.
- **Mapa:** Sex 27/11 nº 22 Fita 03 + nº 21 Câmera 4 Ep. 1 | Sáb 28/11 nº 19 Terreiro + **nº 25 Protocolo 13º Andar** | Dom 29/11 **nº 26 Fita 00** + nº 23 Turno Ep. 1. Fila aprovada: 0 de 6, mas todas as faixas têm candidato.
- **Roteirista:** 2 roteiros, para as 2 faixas sem candidato.
  - **nº 25 Protocolo 13º Andar** (`roteiros/protocolo_07_13andar.json`): 14 cenas e 92 palavras, sombra "moradora". Criei os ícones novos `elevador`, `interfone` e `moradora` em `src/protocolo.py`, testados num quadro de prova.
  - **nº 26 Fita 00** (`roteiros/iscas/isca_14_farmacia0.json`): prequel com 30 palavras e só arte que já existe.
  - Não acumulei além das 6 faixas.
- **Render:** não renderizei. Os nº 25 e 26 renderizam sozinhos quando o Vitor aprovar, um por vez. O nº 25 precisa de aprovação até Sáb ~15h.
- **Diretor de Arte:** não acionado (nenhuma imagem faltando).
- **Mesa do Gerente:** "Aguardando" refeita com a coluna "Faixa" (22, 21, 19, 25, 26, 23); a Garagem saiu. O Histórico ganhou o nº 20 (aprovado e postado) e o nº 24 (postado à mão).
- **Lembrete:** o roteiro do vídeo longo "As Fitas da Madrugada" é escrito amanhã, Sáb 28/11 (`docs/LONGO_TERROR.md`).
- **Ferramenta:** clone em /home/claude/terror-bot-git. Workflows disparados pelo GitHub MCP (actions_run_trigger), em vez do gh CLI.

## 27/11 (10h55): rodada do Revisor e do Publicador
- **Decisões do Vitor desde as 07h25:** nenhuma. Os vídeos nº 19, 21, 22 e 23 e os roteiros nº 25 e 26 continuam pendentes; nada com status "refazer".
- **Revisor:** todos os "renderizado" (12, 13, 15, 16, 17, 18) já têm vídeo proposto ou postado (19 a 24). Nada "renderizando". Último refazer-video do terror: 45833867073 (26/11, ok); nenhum render em andamento. Nada a revisar nem refazer.
- **Publicador:** nenhum vídeo novo para mandar. `itens` da fila vazia. As duas faixas de hoje têm candidato esperando o Vitor (nº 22 às 11h47, nº 21 às 18h47), então o principal de hoje não está "faltando sem nada pendente". O agendamento das 11h31 só sobe a isca se o nº 22 for aprovado antes. Mapa sem mudança: Sex 27/11 nº 22 + nº 21 | Sáb 28/11 nº 19 + nº 25 (roteiro) | Dom 29/11 nº 26 (roteiro) + nº 23.
- **Roteirista:** nada com status "refazer".
- **Mesa do Gerente:** no "Aguardando", o prazo do nº 22 passou de ~10h30 para ~11h30 (quando o agendamento roda). Histórico sem linha nova.
- **Aviso no Telegram:** não mandado (nada novo; a reserva das 11h35 lembra o nº 22 se ainda faltar).
- **Ferramenta:** clone novo em /home/claude/terror-bot-git. `gh` com token inválido; leitura das runs pelo GitHub MCP. Sem subagentes; papéis em sequência.

## 27/11 (11h45): conferência do agendamento da manhã (Publicador)
- O cron das 11h31 do fila.yml ainda não tinha rodado às 11h41 (atraso do GitHub). `itens` da fila vazia: nenhuma isca aprovada.
- Faixa das 11h47 vazia. Não mandei outro tipo. Avisei o Vitor (push + Telegram via `acao=aviso`): `/aprovar 22` (Fita 03) ou `/aprovar 19` (Terreiro).

## 27/11 (15h55): rodada do Revisor e do Publicador (tarde)
- **Decisões do Vitor desde as 10h55** (horários de Brasília; o bot grava em UTC): aprovou o nº 22 Fita 03 (12h25), o nº 21 Câmera 4 Ep. 1 (12h25), o nº 23 Turno Ep. 1 (12h27) e o nº 19 Terreiro (12h28). O /aprovar 24 (12h26) foi ignorado pela Mesa porque a Garagem já estava postada: sem duplicado. A Fita 03 foi agendada às 12h29 e saiu no YouTube às 12h39 (WI8oUod9U4E). Nada com status "refazer".
- **Revisor:** todos os "renderizado" (12, 13, 15, 16, 17, 18) já têm vídeo aprovado, na fila ou postado. Nenhum render novo desde 45833867073 (26/11) e nada "renderizando". Nada a revisar.
- **Publicador:** nenhum vídeo novo para mandar. Fila `itens`: Câmera 4 Ep. 1 (história), Turno Ep. 1 (história) e Terreiro (isca). O principal de hoje 18h47 está garantido (Câmera 4, agendamento das 18h31).
- **Atenção à ordem:** o `fila.py` pega o primeiro principal da lista. Sem mexer, o Turno sai Sáb 28/11 18h47 (2 histórias seguidas, quebrando a alternância), e o nº 25 Protocolo 13º Andar, se aprovado, entra depois e vai para Dom 29/11. Não reordenei: o Vitor decide. Mapa: Sex 27 Fita 03 (postada) + Câmera 4 | Sáb 28 Terreiro + Turno (ou nº 25) | Dom 29 nº 26 (roteiro) + nº 25 ou Turno. Seg 30/11 sem candidato (rodada de amanhã 07h23).
- **Roteirista:** nada com status "refazer".
- **Mesa do Gerente:** "Aguardando" ficou só com os roteiros nº 25 e 26 (a faixa do nº 25 explica a ordem). Histórico ganhou 5 linhas de 27/11 (19, 23, 24, 21, 22).
- **Aviso no Telegram:** mandado, com a questão da ordem e os nº 25 e 26 pendentes.
- **Ferramenta:** clone novo em /home/claude/terror-bot-git; gh CLI funcionou. Sem subagentes; papéis em sequência.

## 27/11 (18h55): conferência do agendamento da tarde (Publicador)
- O cron das 18h31 do fila.yml não tinha rodado às 18h41 (atraso do GitHub). Disparei `acao=agendar turno=tarde` (run 46071943734): a Câmera 4 Ep. 1 (nº 21) subiu como xo2vmMFveMg, agendada para 18h52 (faixa já perto, +10 min), saiu pública e a thumb foi reaplicada. Se o cron atrasado rodar depois, a trava do `fila.py` barra o 2º principal do dia.

## 28/11 (07h25): rodada da manhã da equipe
- **Decisões do Vitor desde a última rodada (27/11 18h55):** nenhuma. Os roteiros nº 25 e 26 seguem pendentes; nada com status "refazer". A Câmera 4 Ep. 1 (nº 21) saiu em 27/11 às 18h52 (xo2vmMFveMg). Histórico da Mesa sem linha nova.
- **Analista** (papel feito por mim; relatório novo, run 46135071248): pauta em `data/pauta/2026-11-28.md`. Canal com 16.978 views (+1.964), 56 inscritos (+4) e 25 vídeos. Iscas VHS/CFTV e protocolos passam de mil: Fita 03 com 1.103 em ~1 dia, Pisadeira com 1.096, Assobiador com 1.184 (49,4% assistido, 8 inscritos), Geada com 1.407 (8 inscritos). **As histórias ficam para trás:** Câmera 4 Ep. 1 com 210 em ~15 h e Grupo pt. 2 com 101. A Dashcam é a isca mais fraca (580 views, 0 inscrito), então a Corrida Noturna descansa.
- **Mapa:** Sáb 28 nº 19 Terreiro + nº 23 Turno (os dois **aprovados na fila**) | Dom 29 nº 26 Fita 00 + nº 25 Protocolo 13º (roteiros, esperam o Vitor) | Seg 30 nº 27 + nº 28 (roteiros novos). Fila aprovada: 2 de 6.
- **Alternância:** hoje saem 2 histórias seguidas (Câmera 4 → Turno), porque o Turno é o único principal aprovado. Não mexi na fila. O protocolo nº 25 fica para domingo.
- **Roteirista:** 2 roteiros, só para as faixas de segunda, que estavam sem candidato. Antes, carreguei a skill video-making e fiz quadros de prova.
  - **nº 27 Fita do Canil 01:40** (`roteiros/iscas/isca_15_canil.json`): prequel do Rufus, 33 palavras e 6 cenas, com o falso Rufus no 1º quadro. O Rufus de verdade ficou cortado no "perto", então troquei para "medio" no pé da cama.
  - **nº 28 Férias na Roça Ep. 1: A Tesoura Aberta** (`roteiros/roca_01.json`): VHS, 17 cenas e 95 palavras (~58 s). Continua do Terreiro. A narração da tesoura foi ajustada para "No travesseiro", porque a arte mostra a tesoura em cima do travesseiro.
  - Os dois usam só arte que já existe.
- **Vídeo longo:** o Roteirista (subagente) escreveu "As Fitas da Madrugada" (`roteiros/longo_terror_01_fitas.json`): 1.301 palavras, ~9:50, 7 capítulos, 214 cenas. Proposto como **nº 29**. Tem campos novos para o motor de segunda (`notas_motor`).
  - O `tv_estatica`/`tv_estatica2` se repetem de propósito: é a pista da sala.
- **Diretor de Arte:** os Shorts não precisam de imagem nova. O longo pede 3: `caixa_fitas`, `esp_gravador` e `esp_gravador_lente`. Conferi que nenhuma está no catálogo e mandei os prompts ao Vitor (run 46136627995), cada uma com cenário reserva.
- **Render:** não renderizei.
- **Mesa do Gerente:** no "Aguardando", o nº 25 passou para Dom 29/11 18h47 e o nº 26 ganhou prazo (hoje). Entraram o nº 27 (Seg 11h47), o nº 28 (Seg 18h47) e o nº 29 (longo, sex 4/12 20h).
- **Aviso no Telegram:** mandado (run 46136618354). Domingo está sem vídeo aprovado, com /aprovar 26 e 25 hoje, depois 27, 28 e 29.
- **Aprendizado (Analista):** a história precisa abrir como isca (carimbo, algo errado à vista, frase de 5 a 6 palavras) e ficar perto de 50 s.
- **Ferramenta:** clone novo em /home/claude/terror-bot-git. O gh CLI funcionou apesar de `gh auth status` dizer token inválido. O longo foi feito pelo subagente roteirista; os outros papéis, em sequência.

## 28/11 (10h55): rodada do Revisor e do Publicador
- **Decisões do Vitor desde as 07h25:** nenhuma. Os roteiros nº 25, 26, 27, 28 e 29 seguem pendentes; nada com status "refazer".
- **Revisor:** os "renderizado" (12, 13, 15, 16, 17, 18) já têm vídeo na fila ou postado (19 a 24). Nenhum refazer-video do terror desde 45833867073 (26/11) e nada "renderizando". Nada a revisar.
- **Publicador:** nenhum vídeo novo para mandar. Fila `itens`: nº 23 Turno Ep. 1 (história) e nº 19 Terreiro (isca). As duas faixas de hoje estão cobertas (Terreiro 11h47, Turno 18h47), então o principal de hoje não está faltando. Domingo 29/11 continua sem vídeo aprovado (nº 26 e nº 25 esperam o Vitor; o nº 25 precisa de OK até ~15h).
- **Roteirista:** nada com status "refazer".
- **Mesa do Gerente:** sem mudança. O "Aguardando" já tinha só os nº 25 a 29, e o Histórico não ganhou linha nova.
- **Aviso no Telegram:** não mandado (nada novo; o aviso das 07h25 já pediu /aprovar 26 e 25).
- **Ferramenta:** clone novo em /home/claude/terror-bot-git; gh CLI funcionou. Sem subagentes; papéis em sequência.

## 28/11 (11h55): conferência do agendamento da manhã (Publicador)
- O cron das 11h31 do fila.yml não tinha rodado às 11h41 (atraso do GitHub, como ontem à tarde). Disparei `acao=agendar turno=manha` (run 46155962454): a Fita do Terreiro 02:51 (nº 19) subiu como CTP1GMtRfJk, agendada para 11h52 (+10 min), saiu pública e a thumb foi reaplicada. Fila: resta o nº 23 Turno para as 18h47. Se o cron atrasado rodar depois, a trava do `fila.py` barra a 2ª isca.

## 28/11 (15h55): rodada do Revisor e do Publicador
- **Decisões do Vitor desde as 11h55:** nenhuma. Os roteiros nº 25 a 29 seguem pendentes; nada com status "refazer".
- **Revisor:** os "renderizado" (12, 13, 15, 16, 17, 18) já têm vídeo na fila ou postado (19 a 24). Nenhum refazer-video do terror desde 45833867073 (26/11); os renders de hoje são todos do ESFR. Nada "renderizando". Nada a revisar.
- **Publicador:** nenhum vídeo novo para mandar. Fila `itens`: só o nº 23 Turno Ep. 1, para hoje 18h47, então o principal de hoje não está faltando. Domingo 29/11 segue sem vídeo aprovado (nº 26 e nº 25 são roteiros esperando o Vitor; o prazo do nº 25 para sair domingo já ficou apertado).
- **Roteirista:** nada com status "refazer".
- **Mesa do Gerente:** sem mudança (nada novo no "Aguardando" nem no Histórico).
- **Aviso no Telegram:** não mandado (nada novo; o aviso das 07h25 já pediu /aprovar 26 e 25).
- **Ferramenta:** clone em /home/claude/terror-bot-git; gh CLI funcionou. Sem subagentes; papéis em sequência.

## 28/11 (18h50): conferência do agendamento da tarde (Publicador)
- O cron das 18h31 do fila.yml não tinha rodado às 18h40. Disparei `acao=agendar turno=tarde` (run 46192832082): o Turno da Madrugada Ep. 1 (nº 23) subiu como yF2SbnlGYmY, agendado para 18h47, saiu público e a thumb foi reaplicada. Fila de itens vazia. Domingo 29/11 segue sem vídeo aprovado (nº 25 e 26 esperam o Vitor).

## 29/11 (07h35): rodada da manhã da equipe
- **Decisões do Vitor desde a última rodada (28/11 18h50):** nenhuma. Os roteiros nº 25 a 29 seguem pendentes; nada com status "refazer". O Turno Ep. 1 saiu em 28/11 às 18h47 (yF2SbnlGYmY). Histórico da Mesa sem linha nova.
- **Analista** (papel feito por mim; relatório novo, run 46252177546): pauta em `data/pauta/2026-11-29.md`. Canal com 18.951 views (+1.973), 60 inscritos (+4), 27 vídeos. Fita do Terreiro com 1.058 em ~20 h: 7ª isca VHS/CFTV acima de mil. Assobiador é o que mais traz inscritos (9). Histórias param em ~300 (Turno Ep. 1 com 322 em ~12 h; Câmera 4 Ep. 1 com 311 em ~2 dias).
- **Mapa:** Dom 29 nº 26 + nº 25 | Seg 30 nº 27 + nº 28 | Ter 1/12 nº 30 + nº 31. Todas as 6 faixas esperam o Vitor. **Fila aprovada: 0 de 6.** Hoje é dia de protocolo (último principal: Turno, história).
- **Roteirista:** 2 roteiros, só para as faixas de terça, que estavam sem candidato. Skills protocolo-analog-horror e video-making carregadas; quadros de prova feitos.
  - **nº 30 Fita da Porteira 23:40** (`roteiros/iscas/isca_16_porteira.json`): VHS de 1998 no sítio da Dona Cida, prequel das Férias na Roça. Quem filmava responde a um assobio; ele vai ficando mais longe, mas o microfone grava ele do lado. 37 palavras, 7 cenas, susto esp_assobiador. Não revela o trato da vó nem quem filmava.
  - **nº 31 Protocolo Loira do Banheiro** (`roteiros/protocolo_08_loira.json`): folclore de escola, versão nossa. 100 palavras, 16 cenas (~45 s), sombra nova `loira`. Detalhe para rever: ela pequena no espelho da cena 2 (`espelho:ela`).
  - **Código:** ícones novos em `src/protocolo.py` (torneira, loira, espelho e espelho:ela, cabine, cabines) e a sombra `loira`. Testados num quadro de prova.
- **Diretor de Arte:** o nº 31 usa o banheiro_escola (estreia do cenário) com close no espelho vazio no susto. Pedi a cena especial `esp_loira_espelho` ao Vitor (run 46252749748). Quando chegar: cadastrar com `anima` e trocar o `cenario` da cena 14 do nº 31.
- **Render:** não renderizei.
- **Mesa do Gerente:** no "Aguardando", o nº 25 e o nº 26 passaram a "HOJE" com prazo; entraram o nº 30 (Ter 11h47) e o nº 31 (Ter 18h47). Histórico sem mudança.
- **Aviso no Telegram:** mandado (run 46252718478). Hoje sem vídeo aprovado: /aprovar 26 até 10h30 e /aprovar 25 até ~16h, depois 27, 28, 30, 31 e 29.
- **Aprendizado (Analista):** a pergunta final que vem da vida de quem assiste puxa comentário ("na sua escola também contavam?").
- **Ferramenta:** clone novo em /home/claude/terror-bot-git. O gh CLI funcionou apesar de `gh auth status` dizer token inválido. Sem subagentes; papéis em sequência.

## 29/11 (10h55): rodada do Revisor e do Publicador
- **Decisões do Vitor desde as 07h35:** nenhuma. Os roteiros nº 25 a 31 seguem pendentes; nada com status "refazer". Histórico da Mesa sem linha nova.
- **Revisor:** os "renderizado" (12, 13, 15, 16, 17, 18) já têm vídeo na fila ou postado (19 a 24). Nenhum refazer-video do terror desde 45833867073 (26/11); os renders de hoje (46264355263 a 46265565013) são todos do ESFR. Nada "renderizando". Nada a revisar.
- **Publicador:** nenhum vídeo novo para mandar. Fila `itens` vazia: **hoje (Dom 29/11) as duas faixas estão sem vídeo aprovado.** A isca das 11h47 (nº 26) já perdeu o prazo das 10h30 e só sai atrasada se o Vitor aprovar; o principal das 18h47 depende de /aprovar 25 até ~16h. Como há roteiros esperando aprovação e o aviso das 07h35 (run 46252718478) já pediu isso, não mandei aviso novo.
- **Roteirista:** nada com status "refazer".
- **Mesa do Gerente:** "Aguardando" continua com os nº 25 a 31; só a faixa do nº 26 mudou (prazo das 10h30 passou, sai atrasada). Histórico sem mudança.
- **Aviso no Telegram:** não mandado (nada novo para decidir além do já pedido às 07h35).
- **Ferramenta:** clone novo em /home/claude/terror-bot-git; gh CLI funcionou apesar de `gh auth status` dizer token inválido. Sem subagentes; papéis em sequência.

## 29/11 (11h45): conferência do agendamento da manhã (Publicador)
- O cron das 11h31 do fila.yml não tinha rodado às 11h41, e a fila `itens` está vazia: nenhuma isca aprovada. Não pus outro tipo no lugar. Avisei o Vitor (push + Telegram, run 46274250047) que a faixa das 11h47 ficou vazia: /aprovar 26 (ou 27, 30) e /aprovar 25 para as 18h47 até ~16h.
- 29/11 14h30: **o motor do vídeo longo do terror está pronto** (src/longo_terror.py e longo-terror.yml), com a TV de tubo 4:3, o VHS e a sala. Prova local aprovada internamente. O roteiro (nº 29) espera o Vitor. Detalhes e a lição do longo dos planetas em docs/LONGO_TERROR.md.

## 29/11 (15h55): rodada do Revisor e do Publicador
- **Decisões do Vitor desde as 11h45:** nenhuma. Os roteiros nº 25 a 31 seguem pendentes; nada com status "refazer". Histórico da Mesa sem linha nova.
- **Revisor:** os "renderizado" (12, 13, 15, 16, 17, 18) já têm vídeo na fila ou postado (19 a 24). Nenhum refazer-video do terror desde 45833867073 (26/11); os renders de hoje são todos do ESFR. Nada "renderizando". Nada a revisar.
- **Publicador:** nenhum vídeo novo para mandar. Fila `itens` vazia: o principal de hoje (18h47) continua sem vídeo aprovado e a isca das 11h47 ficou vazia. Há roteiros esperando o Vitor (o nº 25 é o candidato das 18h47, prazo ~16h), e o aviso das 11h45 (run 46274250047) já pediu /aprovar 25. Sem aprovação até ~16h, o render + revisão não cabe antes das 18h47 com folga; a faixa pode ficar vazia.
- **Roteirista:** nada com status "refazer".
- **Mesa do Gerente:** sem mudança ("Aguardando" já tem só os nº 25 a 31; Histórico sem decisão nova).
- **Aviso no Telegram:** não mandado (nada novo para decidir além do já pedido às 07h35 e 11h45).
- **Ferramenta:** clone novo em /home/claude/terror-bot-git; gh CLI funcionou apesar de `gh auth status` dizer token inválido. Sem subagentes; papéis em sequência.

## 29/11 (18h45): conferência do agendamento da tarde (Publicador)
- O cron das 18h31 do fila.yml não rodou, e a fila `itens` está vazia: nenhum protocolo ou história aprovado. Não pus outro tipo no lugar. Avisei o Vitor (push + Telegram) que a faixa das 18h47 ficou vazia: /aprovar 25, 31 ou 28 para o principal e /aprovar 26, 27 ou 30 para a isca.

## 30/11 (07h45): rodada da manhã da equipe
- **Decisões do Vitor desde a última rodada (29/11 18h45):** nenhuma. Os roteiros nº 25 a 31 seguem pendentes; nada com status "refazer". **Domingo 29/11 ficou sem nenhum post** (as duas faixas vazias). Histórico da Mesa sem linha nova.
- **Analista** (papel feito por mim; relatório novo, run 46399771461): pauta em `data/pauta/2026-11-30.md`. Canal com 19.652 views (+701, contra +1.973 na véspera com 2 posts), 61 inscritos (+1). Fita 03 com 61,7% assistido e 5 inscritos; Turno Ep. 1 subiu para 528 (+206); Câmera 4 Ep. 1 parada em 339 (38,6%, só 57% continuam aos 11 s).
- **Dia do principal:** último principal postado foi o Turno (história, 28/11) e domingo nada saiu, então **hoje é protocolo** (nº 25). O mapa mudou: Roça Ep. 1 (nº 28) passou para terça e o Loira (nº 31) para quarta.
- **Mapa:** Seg 30 nº 26 + nº 25 | Ter 1/12 nº 27 + nº 28 | Qua 2/12 nº 30 + nº 31. Fila aprovada: 0 de 6; todas as 6 faixas têm roteiro esperando o Vitor.
- **Roteirista:** 0 roteiros novos (os 6 pendentes cobrem os 3 dias; não acumular). Nada com "refazer".
- **Diretor de Arte:** nada novo. A cena `esp_loira_espelho` do nº 31 segue pedida (run 46252749748); o nº 31 tem o close no espelho vazio como reserva.
- **Render:** não renderizei.
- **Mesa do Gerente:** coluna "Faixa" do "Aguardando" atualizada para o mapa novo (25 e 26 HOJE com prazo; 27 e 28 terça; 30 e 31 quarta). Histórico sem mudança.
- **Aviso no Telegram:** mandado (run 46400181869): /aprovar 26 até 10h30 e /aprovar 25 até ~16h; depois 27, 28, 30, 31 e 29.
- **Aprendizado (Analista):** os primeiros 20% decidem; na próxima história, a imagem da fita com a criatura vem na primeira cena.
- **Ferramenta:** clone novo em /home/claude/terror-bot-git; gh CLI funcionou. Sem subagentes; papéis em sequência.

## 30/11 (10h55): rodada do Revisor e do Publicador
- **Decisões do Vitor desde as 07h45:** nenhuma. Os roteiros nº 25 a 31 seguem pendentes; nada com status "refazer". Histórico da Mesa sem linha nova.
- **Revisor:** os "renderizado" (12, 13, 15, 16, 17, 18) já foram postados. Nenhum refazer-video do terror desde 45833867073 (26/11); os renders de hoje (46422788430, 46423578222, 46424291868) são do ESFR. Nada "renderizando". Nada a revisar.
- **Publicador:** nenhum vídeo novo para mandar. Fila `itens` vazia: hoje (Seg 30/11) as duas faixas estão sem vídeo aprovado. A isca das 11h47 (nº 26) perdeu o prazo das 10h30; o principal das 18h47 (nº 25, protocolo) depende de /aprovar 25 até ~16h. Há roteiros esperando o Vitor e o aviso das 07h45 (run 46400181869) já pediu isso, então não mandei aviso novo.
- **Roteirista:** nada com status "refazer".
- **Mesa do Gerente:** sem mudança ("Aguardando" já tem só os nº 25 a 31; Histórico sem decisão nova).
- **Aviso no Telegram:** não mandado.
- **Ferramenta:** clone novo em /home/claude/terror-bot-git; gh CLI funcionou. Sem subagentes; papéis em sequência.

## 30/11 (11h45): conferência do agendamento da manhã (Publicador)
- O cron das 11h31 do fila.yml não rodou até 11h45 e a fila `itens` está vazia: nenhuma isca aprovada. Não pus outro tipo no lugar. Avisei o Vitor (push + Telegram, run 46441898152) que a isca das 11h47 ficou vazia: /aprovar 26, 27 ou 30 (roteiros, precisam de render) e /aprovar 25 até ~16h para as 18h47.

## 30/11 (15h55): rodada do Revisor e do Publicador
- **Decisões do Vitor desde as 11h45:** nenhuma. Os roteiros nº 25 a 31 seguem pendentes; nada com status "refazer". Histórico da Mesa sem linha nova.
- **Revisor:** os "renderizado" (12, 13, 15, 16, 17, 18) já foram postados (vídeos 19 a 24). Nenhum refazer-video do terror desde 45833867073 (26/11); os renders de hoje são do ESFR. Nada "renderizando". Nada a revisar.
- **Publicador:** nenhum vídeo novo para mandar. Fila `itens` vazia: a isca das 11h47 de hoje ficou vazia e o principal das 18h47 (nº 25, protocolo) ainda depende de /aprovar 25; o prazo de ~16h para render + revisão com folga está vencendo agora. Há roteiros esperando o Vitor e os avisos das 07h45 (run 46400181869) e 11h45 (run 46441898152) já pediram isso, então não mandei aviso novo. A conferência das 18h45 avisa se a faixa ficar vazia.
- **Roteirista:** nada com status "refazer".
- **Mesa do Gerente:** sem mudança ("Aguardando" já tem só os nº 25 a 31; Histórico sem decisão nova).
- **Aviso no Telegram:** não mandado.
- **Ferramenta:** clone novo em /home/claude/terror-bot-git (add_repo não existe na sessão; o clone funcionou direto). Sem subagentes; papéis em sequência.

## 30/11 (18h45): conferência do agendamento da tarde (Publicador)
- O cron das 18h31 do fila.yml não rodou até 18h45 e a fila `itens` está vazia: nenhum protocolo/história aprovado. Não pus outro tipo no lugar. Avisei o Vitor (push + Telegram, run 46519347744) que a faixa das 18h47 ficou vazia: /aprovar 25, 31 ou 28 (roteiros, precisam de render); amanhã as duas faixas também estão vazias (iscas 26, 27, 30).

## 01/12 (07h40): rodada da manhã da equipe
- **Decisões do Vitor desde a última rodada (30/11 18h45):** nenhuma. Os roteiros nº 25 a 31 seguem pendentes (o mais antigo desde 27/11); nada com status "refazer". **Segunda 30/11 também ficou sem post**: são 3 dias sem vídeo (29, 30/11 e hoje até agora). Histórico da Mesa sem linha nova.
- **Analista** (papel feito por mim; relatório novo, run 46626170469): pauta em `data/pauta/2026-12-01.md`. Canal com 19.766 views (**+114** em 1 dia, contra +1.973 no último dia com 2 posts), 61 inscritos (+0). Fita do Terreiro: 1.115 views, 59,5% assistido. Turno Ep. 1 em 553 (+25), 39,2%. Tendências: nada novo.
- **Dia do principal:** último principal postado foi o Turno (história, 28/11), então **hoje é protocolo** (nº 25). O mapa andou um dia: Roça Ep. 1 (nº 28) para quarta e Loira (nº 31) para quinta.
- **Mapa:** Ter 1/12 nº 26 + nº 25 | Qua 2/12 nº 27 + nº 28 | Qui 3/12 nº 30 + nº 31. Fila aprovada: 0 de 6; todas as 6 faixas têm roteiro esperando o Vitor.
- **Roteirista:** 0 roteiros novos (os 6 pendentes cobrem os 3 dias; não acumular). Nada com "refazer". Skills de roteiro não carregadas porque nada foi escrito.
- **Diretor de Arte:** nada novo. A cena `esp_loira_espelho` do nº 31 segue pedida (run 46252749748), com o close no espelho vazio de reserva.
- **Render:** não renderizei.
- **Mesa do Gerente:** coluna "Faixa" do "Aguardando" atualizada para o mapa novo (25 e 26 HOJE; 27 e 28 quarta; 30 e 31 quinta). Histórico sem mudança.
- **Aviso no Telegram:** mandado (run 46626731276): /aprovar 26 até 10h30 e /aprovar 25 até ~16h; depois 27, 28, 30, 31 e 29.
- **Aprendizado (Analista):** iscas de ~25 s seguram ~60%; histórias de 45 a 55 s seguram ~40%. Manter o teto de ~35 palavras nas iscas.
- **Ferramenta:** clone novo em /home/claude/terror-bot-git; gh CLI funcionou. Sem subagentes; papéis em sequência.

## 01/12 (10h55): rodada do Revisor e do Publicador
- **Decisões do Vitor desde as 07h40:** nenhuma. Os roteiros nº 25 a 31 seguem pendentes; nada com status "refazer". Histórico da Mesa sem linha nova.
- **Revisor:** os "renderizado" (12, 13, 15, 16, 17, 18) já foram postados (vídeos 19 a 24). Nenhum refazer-video do terror desde 45833867073 (26/11); os renders de hoje (46650454239, 46651400889, 46652369703) são do ESFR. Nada "renderizando". Nada a revisar.
- **Publicador:** nenhum vídeo novo para mandar. Fila `itens` vazia: a isca das 11h47 de hoje (nº 26) perdeu o prazo das 10h30; o principal das 18h47 (nº 25, protocolo) depende de /aprovar 25 até ~16h. Há roteiros esperando o Vitor e o aviso das 07h40 (run 46626731276) já pediu isso, então não mandei aviso novo.
- **Roteirista:** nada com status "refazer".
- **Mesa do Gerente:** sem mudança ("Aguardando" já tem só os nº 25 a 31; Histórico sem decisão nova).
- **Aviso no Telegram:** não mandado.
- **Ferramenta:** clone novo em /home/claude/terror-bot-git (add_repo não existe na sessão; o clone funcionou direto). Sem subagentes; papéis em sequência.

## 01/12 (11h41): conferência do agendamento da manhã (Publicador)
- O cron das 11h31 do fila.yml não rodou até 11h41 e a fila `itens` está vazia: nenhuma isca aprovada. Não pus outro tipo no lugar. Avisei o Vitor (push + Telegram, run 46670337593): /aprovar 26, 27 ou 30 (roteiros, precisam de render); para as 18h47, /aprovar 25 até ~16h.

## 01/12 (15h55): rodada do Revisor e do Publicador
- **Decisões do Vitor desde as 11h41:** nenhuma. Os roteiros nº 25 a 31 seguem pendentes; nada com status "refazer". Histórico da Mesa sem linha nova.
- **Revisor:** os "renderizado" (12, 13, 15, 16, 17, 18) já foram postados (vídeos 19 a 24). Nenhum refazer-video do terror desde 45833867073 (26/11); os últimos renders (46650454239, 46651400889, 46652369703) são do ESFR. Nada "renderizando". Nada a revisar.
- **Publicador:** nenhum vídeo novo para mandar. Fila `itens` vazia: a isca das 11h47 de hoje ficou vazia e o principal das 18h47 (nº 25, protocolo) ainda depende de /aprovar 25; o prazo de ~16h para render + revisão com folga está vencendo agora. Há roteiros esperando o Vitor e os avisos das 07h40 (run 46626731276) e 11h41 (run 46670337593) já pediram isso, então não mandei aviso novo. A conferência das 18h45 avisa se a faixa ficar vazia.
- **Roteirista:** nada com status "refazer".
- **Mesa do Gerente:** sem mudança ("Aguardando" já tem só os nº 25 a 31; Histórico sem decisão nova).
- **Aviso no Telegram:** não mandado.
- **Ferramenta:** clone novo em /home/claude/terror-bot-git (o clone funcionou direto, sem add_repo). Sem subagentes; papéis em sequência.

## 01/12 (18h41): conferência do agendamento da tarde (Publicador)
- O cron das 18h31 do fila.yml não rodou até 18h41 e a fila `itens` está vazia: nenhum protocolo/história aprovado. Não pus outro tipo no lugar. Avisei o Vitor (push + Telegram, run 46751656224): /aprovar 25, 28 ou 31 (roteiros, precisam de render).

## 02/12 (07h40): rodada da manhã da equipe
- **Decisões do Vitor desde a última rodada (01/12 18h41):** nenhuma. Os roteiros nº 25 a 31 seguem pendentes (o mais antigo desde 27/11); nada com status "refazer". **Terça 01/12 também ficou sem post**: são 4 dias sem vídeo (29/11 a hoje). Histórico da Mesa sem linha nova.
- **Analista** (papel feito por mim; relatório novo, run 46860888725): pauta em `data/pauta/2026-12-02.md`. Canal com 19.790 views (**+24** em 1 dia), 62 inscritos (+1). Iscas de 20 s seguram 70 a 75% (Fita 02 75,4%, Campainha 69,7%); Turno Ep. 1 parado em 556 (38,6%). Tendências: nada novo.
- **Dia do principal:** último principal postado foi o Turno (história, 28/11), então **hoje é protocolo** (nº 25). O mapa andou um dia: Roça Ep. 1 (nº 28) para quinta e Loira (nº 31) para sexta.
- **Mapa:** Qua 2/12 nº 26 + nº 25 | Qui 3/12 nº 27 + nº 28 | Sex 4/12 nº 30 + nº 31. Fila aprovada: 0 de 6; todas as 6 faixas têm roteiro esperando o Vitor.
- **Roteirista:** 0 roteiros novos (os 6 pendentes cobrem os 3 dias; não acumular). Nada com "refazer". Skills de roteiro não carregadas porque nada foi escrito.
- **Diretor de Arte:** nada novo. A cena `esp_loira_espelho` do nº 31 segue pedida (run 46252749748), com o close no espelho vazio de reserva.
- **Render:** não renderizei.
- **Mesa do Gerente:** coluna "Faixa" do "Aguardando" atualizada para o mapa novo (25 e 26 HOJE; 27 e 28 quinta; 30 e 31 sexta). Histórico sem mudança.
- **Aviso no Telegram:** mandado (run 46861287387): /aprovar 26 até 10h30 e /aprovar 25 até ~16h; depois 27, 28, 30, 31 e 29.
- **Aprendizado (Analista):** quanto mais curta a isca, mais segura (20 s ≈ 70 a 75%; 25 a 27 s ≈ 60%). Ajuste de isca começa cortando para ~30 palavras.
- **Ferramenta:** clone novo em /home/claude/terror-bot-git (add_repo não existe na sessão; o clone funcionou direto). Sem subagentes; papéis em sequência.

## 02/12 (10h55): rodada do Revisor e do Publicador
- **Decisões do Vitor desde as 07h40:** nenhuma. Os roteiros nº 25 a 31 seguem pendentes; nada com status "refazer". Histórico da Mesa sem linha nova.
- **Revisor:** os "renderizado" (12, 13, 15, 16, 17, 18) já foram postados (vídeos 19 a 24). Nenhum refazer-video do terror desde 45833867073 (26/11); os renders de hoje (46885685413, 46886363520, 46887313986) são do ESFR. Nada "renderizando". Nada a revisar.
- **Publicador:** nenhum vídeo novo para mandar. Fila `itens` vazia: a isca das 11h47 de hoje (nº 26) perdeu o prazo das 10h30; o principal das 18h47 (nº 25, protocolo) depende de /aprovar 25 até ~16h. Há roteiros esperando o Vitor e o aviso das 07h40 (run 46861287387) já pediu isso, então não mandei aviso novo.
- **Roteirista:** nada com status "refazer".
- **Mesa do Gerente:** conferida, sem mudança ("Aguardando" já tem só os nº 25 a 31; Histórico sem decisão nova).
- **Aviso no Telegram:** não mandado.
- **Ferramenta:** clone novo em /home/claude/terror-bot-git (add_repo não existe na sessão; o clone funcionou direto). Sem subagentes; papéis em sequência.

## 02/12 (11h41): conferência do agendamento da manhã (Publicador)
- Fila `itens` vazia; a execução agendada (run 46882280697) deu "Próximo da fila: (vazia)". Nenhuma isca aprovada, então a faixa das 11h47 ficou vazia; não pus outro tipo no lugar. Avisei o Vitor (push + Telegram, run 46905681992): /aprovar 26, 27 ou 30 (roteiros, precisam de render) e /aprovar 25 até ~16h para as 18h47.

## 02/12 (15h55): rodada do Revisor e do Publicador
- **Decisões do Vitor desde as 11h41:** nenhuma. Os roteiros nº 25 a 31 seguem pendentes; nada com status "refazer". Histórico da Mesa sem linha nova.
- **Revisor:** os "renderizado" (12, 13, 15, 16, 17, 18) já foram postados (vídeos 19 a 24). Nenhum refazer-video do terror desde 45833867073 (26/11); os últimos renders (46885685413, 46886363520, 46887313986) são do ESFR. Nada "renderizando". Nada a revisar.
- **Publicador:** nenhum vídeo novo para mandar. Fila `itens` vazia: a isca das 11h47 de hoje ficou vazia e o principal das 18h47 (nº 25, protocolo) ainda depende de /aprovar 25; o prazo de ~16h para render + revisão com folga está vencendo agora. Há roteiros esperando o Vitor e os avisos das 07h40 (run 46861287387) e 11h41 (run 46905681992) já pediram isso, então não mandei aviso novo. A conferência das 18h45 avisa se a faixa ficar vazia.
- **Roteirista:** nada com status "refazer".
- **Mesa do Gerente:** sem mudança ("Aguardando" já tem só os nº 25 a 31; Histórico sem decisão nova).
- **Aviso no Telegram:** não mandado.
- **Ferramenta:** clone novo em /home/claude/terror-bot-git (o clone funcionou direto, sem add_repo). Sem subagentes; papéis em sequência.

## 02/12 (18h41): conferência do agendamento da tarde (Publicador)
- Fila `itens` vazia e a execução das 18h31 ainda não tinha rodado (atraso do cron). Nenhum protocolo/história aprovado, então a faixa das 18h47 ficou vazia; não pus outro tipo no lugar. Dia fechou com 0 posts. Avisei o Vitor (push + Telegram, run 46976995955): /aprovar 25, 31 ou 28 para o principal e 27 para a isca (roteiros, precisam de render).

## 03/12 (07h40): rodada da manhã da equipe
- **Decisões do Vitor desde a última rodada (02/12 18h41):** nenhuma. Os roteiros nº 25 a 31 seguem pendentes (o mais antigo desde 27/11); nada com status "refazer". **Quarta 02/12 também ficou sem post**: são 5 dias sem vídeo (29/11 a hoje). Histórico da Mesa sem linha nova.
- **Analista** (papel feito por mim; relatório novo, run 47085761556): pauta em `data/pauta/2026-12-03.md`. Canal com 19.797 views (**+7** em 1 dia), 62 inscritos (+0). Protocolos de folclore trazem 8 inscritos cada; iscas de 20 a 27 s seguem com 60 a 70% assistido; histórias em ~41%. Tendências: nada novo.
- **Dia do principal:** último principal postado foi o Turno (história, 28/11), então **hoje é protocolo** (nº 25). O mapa andou um dia: Roça Ep. 1 (nº 28) para sexta e Loira (nº 31) para sábado.
- **Mapa:** Qui 3/12 nº 26 + nº 25 | Sex 4/12 nº 27 + nº 28 | Sáb 5/12 nº 30 + nº 31. Fila aprovada: 0 de 6; todas as 6 faixas têm roteiro esperando o Vitor.
- **Roteirista:** 0 roteiros novos (os 6 pendentes cobrem os 3 dias; não acumular). Nada com "refazer". Skills de roteiro não carregadas porque nada foi escrito.
- **Diretor de Arte:** nada novo. A cena `esp_loira_espelho` do nº 31 segue pedida (run 46252749748), com o close no espelho vazio de reserva.
- **Render:** não renderizei.
- **Mesa do Gerente:** coluna "Faixa" do "Aguardando" atualizada para o mapa novo (25 e 26 HOJE; 27 e 28 sexta; 30 e 31 sábado). Histórico sem mudança.
- **Aviso no Telegram:** mandado (run 47086453859): /aprovar 26 até 10h30 e /aprovar 25 até ~16h; depois 27, 28, 30, 31 e 29.
- **Aprendizado (Analista):** protocolo traz inscrito, isca traz view. Se o Vitor só puder aprovar um hoje, o de maior retorno é o nº 25.
- **Ferramenta:** clone novo em /home/claude/terror-bot-git (o clone funcionou direto, sem add_repo). Sem subagentes; papéis em sequência.

## 03/12 (10h55): rodada do Revisor e do Publicador
- **Decisões do Vitor desde as 07h40:** nenhuma. Os roteiros nº 25 a 31 seguem pendentes; nada com status "refazer". Histórico da Mesa sem linha nova.
- **Revisor:** os "renderizado" (12, 13, 15, 16, 17, 18) já foram postados (vídeos 19 a 24). Nenhum refazer-video do terror desde 45833867073 (26/11); os renders de hoje (47110304031, 47110935573, 47111847911, 47112693780) são do ESFR. Nada "renderizando". Nada a revisar.
- **Publicador:** nenhum vídeo novo para mandar. Fila `itens` vazia: a isca das 11h47 de hoje (nº 26) perdeu o prazo das 10h30; o principal das 18h47 (nº 25, protocolo) depende de /aprovar 25 até ~16h. Há roteiros esperando o Vitor e o aviso das 07h40 (run 47086453859) já pediu isso, então não mandei aviso novo.
- **Roteirista:** nada com status "refazer".
- **Mesa do Gerente:** sem mudança ("Aguardando" já tem só os nº 25 a 31, atualizado às 07h40; Histórico sem decisão nova).
- **Aviso no Telegram:** não mandado.
- **Ferramenta:** clone novo em /home/claude/terror-bot-git (o clone funcionou direto, sem add_repo). Sem subagentes; papéis em sequência.

## 03/12 (11h41): conferência do agendamento da manhã (Publicador)
- Fila `itens` vazia e a execução das 11h31 ainda não tinha rodado (atraso do cron). Nenhuma isca aprovada, então a faixa das 11h47 ficou vazia; não pus outro tipo no lugar. Avisei o Vitor (push + Telegram, run 47129565830): /aprovar 26, 27 ou 30 para a isca e /aprovar 25 até ~16h para o protocolo das 18h47.

## 03/12 (15h55): rodada do Revisor e do Publicador
- **Decisões do Vitor desde as 11h41:** nenhuma (`data/aprovacoes.json` e `data/fila.json` sem mudança desde 29/11). Os roteiros nº 25 a 31 seguem pendentes; nada com status "refazer". Histórico da Mesa sem linha nova.
- **Revisor:** os "renderizado" (12, 13, 15, 16, 17, 18) já foram postados (vídeos 19 a 24). Nenhum refazer-video do terror desde 45833867073 (26/11); os últimos renders (47110304031 a 47112693780) são do ESFR. Nada "renderizando". Nada a revisar.
- **Publicador:** nenhum vídeo novo para mandar. Fila `itens` vazia: o principal das 18h47 (nº 25, protocolo) ainda depende de /aprovar 25 e o prazo de ~16h para render + revisão com folga está vencendo agora. Há roteiros esperando o Vitor e os avisos das 07h40 (run 47086453859) e 11h41 (run 47129565830) já pediram isso, então não mandei aviso novo. A conferência das 18h45 avisa se a faixa ficar vazia.
- **Roteirista:** nada com status "refazer".
- **Mesa do Gerente:** sem mudança ("Aguardando" já tem só os nº 25 a 31; Histórico sem decisão nova).
- **Aviso no Telegram:** não mandado.
- **Ferramenta:** clone novo em /home/claude/terror-bot-git (o clone funcionou direto, sem add_repo). Sem subagentes; papéis em sequência.

## 03/12 (18h41): conferência do agendamento da tarde (Publicador)
- Fila `itens` vazia e a execução das 18h31 ainda não tinha rodado (atraso do cron). Nenhum protocolo/história aprovado, então a faixa das 18h47 ficou vazia; não pus outro tipo no lugar. Dia fechou com 0 posts. Avisei o Vitor (push + Telegram, run 47209318481): /aprovar 25, 31 ou 28 para o principal (roteiros, precisam de render).

## 04/12 (07h25): rodada da manhã da equipe
- **Decisões do Vitor desde a última rodada (03/12 18h41):** nenhuma. Os roteiros nº 25 a 31 seguem pendentes (o mais antigo desde 27/11); nada com status "refazer". **Quinta 03/12 também ficou sem post**: são 6 dias sem vídeo (29/11 a hoje). Histórico da Mesa sem linha nova.
- **Analista** (papel feito por mim; relatório novo, run 47315565829): pauta em `data/pauta/2026-12-04.md`. Canal com 19.801 views (**+4** em 1 dia), 62 inscritos (+0). O mais visto é um protocolo (Três sinais, 1.408, 8 inscritos); iscas de 20 a 27 s seguem com 62 a 75% assistido; histórias em ~41%. Tendências: nada novo.
- **Dia do principal:** último principal postado foi o Turno (história, 28/11), então **hoje é protocolo** (nº 25). O mapa andou um dia: Roça Ep. 1 (nº 28) para sábado e Loira (nº 31) para domingo.
- **Mapa:** Sex 4/12 nº 26 + nº 25 | Sáb 5/12 nº 27 + nº 28 | Dom 6/12 nº 30 + nº 31. Fila aprovada: 0 de 6; todas as 6 faixas têm roteiro esperando o Vitor.
- **Roteirista:** 0 roteiros novos (os 6 pendentes cobrem os 3 dias; não acumular). Nada com "refazer". Skills de roteiro não carregadas porque nada foi escrito.
- **Diretor de Arte:** nada novo. A cena `esp_loira_espelho` do nº 31 segue pedida (run 46252749748), com o close no espelho vazio de reserva.
- **Render:** não renderizei.
- **Mesa do Gerente:** coluna "Faixa" do "Aguardando" atualizada para o mapa novo (25 e 26 HOJE; 27 e 28 sábado; 30 e 31 domingo). Histórico sem mudança. O nº 29 (longo) ainda diz "Sex 4/12 20h"; não mexi porque depende do OK do Vitor e do motor horizontal.
- **Aviso no Telegram:** mandado (run 47315912338): /aprovar 26 até 10h30 e /aprovar 25 até ~16h; depois 27, 28, 30, 31 e 29.
- **Aprendizado (Analista):** o vídeo mais visto do canal é um protocolo; quando voltar a postar, o protocolo é o que mais converte.
- **Ferramenta:** clone novo em /home/claude/terror-bot-git (add_repo não existe na sessão; o clone funcionou direto). Sem subagentes; papéis em sequência.

## 04/12 (10h54): rodada do Revisor e do Publicador
- **Decisões do Vitor desde as 07h25:** nenhuma (`data/aprovacoes.json` e `data/fila.json` sem mudança desde 29/11). Os roteiros nº 25 a 31 seguem pendentes; nada com status "refazer". Histórico da Mesa sem linha nova.
- **Revisor:** os "renderizado" (12, 13, 15, 16, 17, 18) já foram postados (vídeos 19 a 24). Nenhum refazer-video do terror desde 45833867073 (26/11); os renders de hoje (47338303705, 47338964300, 47339710112) são do ESFR. Nada "renderizando". Nada a revisar.
- **Publicador:** nenhum vídeo novo para mandar. Fila `itens` vazia: a isca das 11h47 de hoje (nº 26) perdeu o prazo das 10h30; o principal das 18h47 (nº 25, protocolo) depende de /aprovar 25 até ~16h. Há roteiros esperando o Vitor e o aviso das 07h25 (run 47315912338) já pediu isso, então não mandei aviso novo.
- **Roteirista:** nada com status "refazer".
- **Mesa do Gerente:** sem mudança ("Aguardando" já tem só os nº 25 a 31; Histórico sem decisão nova).
- **Aviso no Telegram:** não mandado.
- **Ferramenta:** clone novo em /home/claude/terror-bot-git (o clone funcionou direto, sem add_repo). Sem subagentes; papéis em sequência.

## 04/12 (11h41): conferência do agendamento da manhã (Publicador)
- Fila `itens` vazia e a execução das 11h31 ainda não tinha rodado (atraso do cron). Nenhuma isca aprovada, então a faixa das 11h47 ficou vazia; não pus outro tipo no lugar. Avisei o Vitor (push + Telegram, run 47356629400): /aprovar 25 até ~16h para o protocolo das 18h47; iscas pendentes 26, 27 e 30.

## 04/12 (15h55): rodada do Revisor e do Publicador
- **Decisões do Vitor desde as 11h41:** nenhuma (`data/aprovacoes.json` e `data/fila.json` sem mudança desde 29/11). Os roteiros nº 25 a 31 seguem pendentes; nada com status "refazer". Histórico da Mesa sem linha nova.
- **Revisor:** os "renderizado" (12, 13, 15, 16, 17, 18) já foram postados (vídeos 19 a 24). Nenhum refazer-video do terror desde 45833867073 (26/11); os renders de hoje (47338303705, 47338964300, 47339710112) são do ESFR. Nada "renderizando". Nada a revisar.
- **Publicador:** nenhum vídeo novo para mandar. Fila `itens` vazia: o principal das 18h47 (nº 25, protocolo) ainda depende de /aprovar 25, e o prazo de ~16h para render + revisão com folga está vencendo agora. Há roteiros esperando o Vitor e os avisos das 07h25 (run 47315912338) e 11h41 (run 47356629400) já pediram isso, então não mandei aviso novo. A conferência das 18h45 avisa se a faixa ficar vazia.
- **Roteirista:** nada com status "refazer".
- **Mesa do Gerente:** sem mudança ("Aguardando" já tem só os nº 25 a 31; Histórico sem decisão nova).
- **Aviso no Telegram:** não mandado.
- **Ferramenta:** clone novo em /home/claude/terror-bot-git (add_repo não existe na sessão; o clone funcionou direto). Sem subagentes; papéis em sequência.

## 04/12 (18h41): conferência do agendamento da tarde (Publicador)
- Fila `itens` vazia e a execução das 18h31 ainda não tinha rodado. Nenhum protocolo/história aprovado, então a faixa das 18h47 ficou vazia; não pus outro tipo no lugar. Avisei o Vitor (push + Telegram, run 47431020530): pendentes /aprovar 25, 28 e 31. Hoje o canal ficou sem post nas duas faixas.

## 05/12 (07h27): rodada da manhã da equipe
- **Decisões do Vitor desde a última rodada (04/12 18h41):** nenhuma. Os roteiros nº 25 a 31 seguem pendentes (o mais antigo desde 27/11); nada com status "refazer". **Sexta 04/12 também ficou sem post**: são 7 dias sem vídeo (29/11 a hoje). Histórico da Mesa sem linha nova.
- **Analista** (subagente analista; relatório novo, run 47509201206): pauta em `data/pauta/2026-12-05.md`. Canal com 19.806 views (**+5** em 1 dia), 62 inscritos (+0). Sem post o canal fica parado (+7, +4, +5 por dia contra +1.973 no último dia com 2 posts). Iscas de 20 a 27 s seguem com 67 a 75% assistido; protocolos trazem 8 inscritos cada; histórias em ~41%. Tendências: nada novo.
- **Dia do principal:** último principal postado foi o Turno (história, 28/11), então **hoje é protocolo** (nº 25). O mapa andou um dia: Roça Ep. 1 (nº 28) para domingo e Loira (nº 31) para segunda.
- **Mapa:** Sáb 5/12 nº 26 + nº 25 | Dom 6/12 nº 27 + nº 28 | Seg 7/12 nº 30 + nº 31. Fila aprovada: 0 de 6; todas as 6 faixas têm roteiro esperando o Vitor.
- **Roteirista:** 0 roteiros novos (os 6 pendentes cobrem os 3 dias; não acumular). Nada com "refazer". Skills de roteiro não carregadas porque nada foi escrito.
- **Diretor de Arte:** nada novo. A cena `esp_loira_espelho` do nº 31 segue pedida (run 46252749748), com o close no espelho vazio de reserva.
- **Render:** não renderizei.
- **Mesa do Gerente:** coluna "Faixa" do "Aguardando" atualizada para o mapa novo (25 e 26 HOJE; 27 e 28 domingo; 30 e 31 segunda). O nº 29 (longo) passou de "Sex 4/12 20h" para "Sem data", porque a data venceu. Histórico sem mudança.
- **Aviso no Telegram:** mandado (run 47509419096): /aprovar 26 até 10h30 e /aprovar 25 até ~16h; depois 27, 28, 30, 31 e 29.
- **Aprendizado (Analista):** o Turno Ep. 1 perde cerca de 40% do público nos primeiros ~9 s; nas histórias o gancho precisa pagar antes disso.
- **Ferramenta:** clone novo em /home/claude/terror-bot-git (add_repo não existe na sessão; o clone funcionou direto). Analista como subagente; Roteirista e Diretor de Arte sem trabalho, então não foram chamados.

## 05/12 (10h55): rodada do Revisor e do Publicador
- **Decisões do Vitor desde as 07h27:** nenhuma (`data/aprovacoes.json` e `data/fila.json` sem mudança desde 29/11). Os roteiros nº 25 a 31 seguem pendentes; nada com status "refazer". Histórico da Mesa sem linha nova.
- **Revisor:** os "renderizado" (12, 13, 15, 16, 17, 18) já foram postados (vídeos 19 a 24). Nenhum refazer-video do terror desde 45833867073 (26/11); os renders de hoje (47521902022, 47522327378, 47522686061) são do ESFR. Nada "renderizando". Nada a revisar.
- **Publicador:** nenhum vídeo novo para mandar. Fila `itens` vazia: a isca das 11h47 de hoje (nº 26) perdeu o prazo das 10h30; o principal das 18h47 (nº 25, protocolo) depende de /aprovar 25 até ~16h. Há roteiros esperando o Vitor e o aviso das 07h27 (run 47509419096) já pediu isso, então não mandei aviso novo.
- **Roteirista:** nada com status "refazer".
- **Mesa do Gerente:** sem mudança ("Aguardando" já tem só os nº 25 a 31; Histórico sem decisão nova).
- **Aviso no Telegram:** não mandado.
- **Ferramenta:** clone novo em /home/claude/terror-bot-git (add_repo não existe na sessão; o clone funcionou direto). Sem subagentes; papéis em sequência.

## 05/12 (11h41): conferência do agendamento da manhã (Publicador)
- Fila `itens` vazia e a execução das 11h31 ainda não tinha rodado. Nenhuma isca aprovada, então a faixa das 11h47 ficou vazia; não pus outro tipo no lugar. Avisei o Vitor (push + Telegram, run 47531892685): iscas pendentes /aprovar 26, 27 e 30; protocolo /aprovar 25 até ~16h.

## 05/12 (15h53): rodada do Revisor e do Publicador
- **Decisões do Vitor desde as 11h41:** nenhuma (`data/aprovacoes.json` e `data/fila.json` do terror sem mudança desde 29/11). Os roteiros nº 25 a 31 seguem pendentes; nada com status "refazer". Histórico da Mesa sem linha nova.
- **Revisor:** os "renderizado" (12, 13, 15, 16, 17, 18) já foram postados (vídeos 19 a 24). Nenhum refazer-video do terror desde 45833867073 (26/11); os renders da tarde (47539617626, 47540033042, 47540606444) são do ESFR. Nada "renderizando". Nada a revisar.
- **Publicador:** nenhum vídeo novo para mandar. Fila `itens` vazia: o principal das 18h47 (nº 25, protocolo) ainda depende de /aprovar 25, e o prazo de ~16h para render + revisão com folga vence agora. Há roteiros esperando o Vitor e os avisos das 07h27 (run 47509419096) e 11h41 (run 47531892685) já pediram isso, então não mandei aviso novo. A conferência das 18h45 avisa se a faixa ficar vazia.
- **Roteirista:** nada com status "refazer".
- **Mesa do Gerente:** sem mudança ("Aguardando" já tem só os nº 25 a 31; Histórico sem decisão nova).
- **Aviso no Telegram:** não mandado.
- **Ferramenta:** clone novo em /home/claude/terror-bot-git (add_repo não existe na sessão; o clone funcionou direto). Sem subagentes; papéis em sequência.

## 05/12 (18h41): conferência do agendamento da tarde (Publicador)
- Fila `itens` vazia e a execução das 18h31 ainda não tinha rodado. Nenhum protocolo/história aprovado, então a faixa das 18h47 ficou vazia; não pus outro tipo no lugar. Avisei o Vitor (push + Telegram, run 47572561763): /aprovar 25, 28 ou 31 (roteiros; precisam de render).

## 06/12 (07h25): rodada da manhã da equipe
- **Decisões do Vitor desde a última rodada (05/12 18h41):** nenhuma. Os roteiros nº 25 a 31 seguem pendentes (o mais antigo desde 27/11); nada com status "refazer". **Sábado 05/12 também ficou sem post**: são 8 dias sem vídeo (29/11 a hoje). Histórico da Mesa sem linha nova.
- **Analista** (papel feito por mim; relatório novo, run 47638261729): pauta em `data/pauta/2026-12-06.md`. Canal com 19.813 views (**+7** em 1 dia) e **61 inscritos (−1, primeira perda)**. Protocolos seguem trazendo 8 inscritos cada; iscas VHS de 20 a 27 s com 62 a 70% assistido. Tendências: nada novo.
- **Dia do principal:** último principal postado ainda é o Turno (história, 28/11), então **hoje é protocolo** (nº 25). O mapa andou um dia.
- **Mapa:** Dom 6/12 nº 26 + nº 25 | Seg 7/12 nº 27 + nº 28 | Ter 8/12 nº 30 + nº 31. Fila aprovada: 0 de 6; todas as 6 faixas têm roteiro esperando o Vitor.
- **Roteirista:** 0 roteiros novos (os 6 pendentes cobrem os 3 dias; não acumular). Nada com "refazer". Skills de roteiro não carregadas porque nada foi escrito.
- **Diretor de Arte:** nada novo. A cena `esp_loira_espelho` do nº 31 segue pedida (run 46252749748), com o close no espelho vazio de reserva.
- **Render:** não renderizei.
- **Mesa do Gerente:** coluna "Faixa" do "Aguardando" atualizada para o mapa novo (25 e 26 HOJE; 27 e 28 segunda; 30 e 31 terça). Histórico sem mudança.
- **Aviso no Telegram:** mandado (run 47638449897): /aprovar 26 até 10h30 e /aprovar 25 até ~16h; depois 27, 28, 30, 31 e 29.
- **Aprendizado (Analista):** parado, o canal começou a perder inscrito; na volta, isca VHS de manhã e protocolo à noite são o que converte.
- **Ferramenta:** clone novo em /home/claude/terror-bot-git (add_repo não existe na sessão; o clone funcionou direto). Sem subagentes; papéis em sequência.

## 06/12 (10h55): rodada do Revisor e do Publicador
- **Decisões do Vitor desde as 07h25:** nenhuma (`data/aprovacoes.json` sem mudança desde 29/11 e `data/fila.json` desde 28/11). Os roteiros nº 25 a 31 seguem pendentes; nada com status "refazer". Histórico da Mesa sem linha nova.
- **Revisor:** os "renderizado" (12, 13, 15, 16, 17, 18) já foram postados (vídeos 19 a 24). Nenhum refazer-video do terror desde 45833867073 (26/11); os 9 renders de hoje (47649102652 a 47655928317) são do ESFR. Nada "renderizando". Nada a revisar.
- **Publicador:** nenhum vídeo novo para mandar. Fila `itens` vazia: a isca das 11h47 de hoje (nº 26) perdeu o prazo das 10h30; o principal das 18h47 (nº 25, protocolo) depende de /aprovar 25 até ~16h. Há roteiros esperando o Vitor e o aviso das 07h25 (run 47638449897) já pediu isso, então não mandei aviso novo.
- **Roteirista:** nada com status "refazer".
- **Mesa do Gerente:** sem mudança ("Aguardando" já tem só os nº 25 a 31; Histórico sem decisão nova).
- **Aviso no Telegram:** não mandado.
- **Ferramenta:** clone novo em /home/claude/terror-bot-git (add_repo não existe na sessão; o clone funcionou direto). Sem subagentes; papéis em sequência.

## 06/12 (11h41): conferência do agendamento da manhã (Publicador)
- Fila `itens` vazia e a execução das 11h31 ainda não tinha rodado. Nenhuma isca aprovada, então a faixa das 11h47 ficou vazia; não pus outro tipo no lugar. Avisei o Vitor (push + Telegram, run 47662308602): /aprovar 26, 27 ou 30 (roteiros; precisam de render) e /aprovar 25 até ~16h para as 18h47.

## 06/12 (15h53): rodada do Revisor e do Publicador
- **Decisões do Vitor desde as 11h41:** nenhuma (`data/aprovacoes.json` sem mudança desde 29/11 e `data/fila.json` desde 28/11). Os roteiros nº 25 a 31 seguem pendentes; nada com status "refazer". Histórico da Mesa sem linha nova.
- **Revisor:** os "renderizado" (12, 13, 15, 16, 17, 18) já foram postados (vídeos 19 a 24). Nenhum refazer-video do terror desde 45833867073 (26/11); os renders de hoje são todos do ESFR (último 47655928317). Nada "renderizando". Nada a revisar.
- **Publicador:** nenhum vídeo novo para mandar. Fila `itens` vazia: o principal das 18h47 (nº 25, protocolo) ainda depende de /aprovar 25, e o prazo de ~16h para render + revisão com folga vence agora. Há roteiros esperando o Vitor e os avisos das 07h25 (run 47638449897) e 11h41 (run 47662308602) já pediram isso, então não mandei aviso novo. A conferência das 18h45 avisa se a faixa ficar vazia.
- **Roteirista:** nada com status "refazer".
- **Mesa do Gerente:** sem mudança ("Aguardando" já tem só os nº 25 a 31; Histórico sem decisão nova).
- **Aviso no Telegram:** não mandado.
- **Ferramenta:** clone novo em /home/claude/terror-bot-git (add_repo não existe na sessão; o clone funcionou direto). Sem subagentes; papéis em sequência.

## 06/12 (18h41): conferência do agendamento da tarde (Publicador)
- Fila `itens` vazia e a execução das 18h31 ainda não tinha rodado. Nenhum protocolo/história aprovado, então a faixa das 18h47 ficou vazia; não pus outro tipo no lugar. Avisei o Vitor (push + Telegram, run 47705403797): /aprovar 25, 28 ou 31 (roteiros; precisam de render).

## 07/12 (07h24): rodada da manhã da equipe (modo autônomo)
- **Situação:** ontem à noite (06/12, ~22h) a equipe aprovou em modo autônomo os roteiros nº 25 a 28, 30 e 31, renderizou e pôs na fila os vídeos nº 32 a 37. **Hoje o canal volta a postar** depois de 9 dias parado. Nada com status "refazer"; nenhum veto do Vitor.
- **Analista** (papel feito por mim; relatório run 47799867324): pauta em `data/pauta/2026-12-07.md`. Canal com 19.815 views (+2) e 61 inscritos (+0). Turno Ep. 1 (história, 41% assistido) cai de 103% para 59% entre ~5 e 9 s; iscas VHS/CFTV de 20 a 27 s seguem em 60–70%; protocolos trazem até 8 inscritos. Sem pesquisa de tendência nova.
- **Roteirista** (subagente roteirista): 2 roteiros para **qui 10/12** (dia de história): isca `roteiros/iscas/isca_17_rua.json` (CAM Rua Sem Saída 04:01, gato chama carro de app, nº 38) e `roteiros/corrida_01.json` (Corrida Noturna Ep. 1, estreia da série em história, gato em perigo e nunca ferido, nº 39). Propostos e aprovados pela equipe; renders um por vez.
- **Revisor:**
  - Isca: 1º render (47801080788) com a legenda em cima do rosto do gato (cenas 1 e 4, gato "perto" no centro). Corrigido com `foco [0.5, 0.78, 1.4]` (testado com quadro de prova). 2º render (47804203437) saiu com 27 s; 3º e último (47808017130) com ritmo 1.15 e pausa do susto 0.4: **23 s, voz Enceladus 97%**. Passou.
  - História: 1º render (47802458521) com o mesmo problema nas cenas 1 e 5; corrigido igual. 2º render (47805485184): **58 s, voz Enceladus 95%**, cenários dentro do limite, esp_passageiro no susto. Passou. Ressalva: na cena 11 (gato escondido) a legenda encosta nas orelhas, sem tapar o rosto.
- **Publicador:** vídeos nº 40 (Corrida Ep. 1) e nº 41 (CAM Rua Sem Saída) propostos e aprovados. **Fila com 8 itens: cobre seg 7/12 a qui 10/12**, 2 por dia, alternando protocolo e história.
- **Diretor de Arte:** sem imagem nova (só arte existente). A cena `esp_loira_espelho` segue pedida; o Loira já está renderizado com a reserva.
- **Mesa do Gerente:** "Aguardando" ficou só com o nº 29 (longo, sem data); os nº 25 a 28, 30 e 31 saíram de lá. No Histórico entraram as linhas de 06/12 (roteiros 25 a 31 e vídeos 32 a 37) e de 07/12 (38 a 41).
- **Aviso no Telegram:** não mandado (sem problema, sem imagem faltando).
- **Aprendizado (Revisor):** o gato em `tamanho: perto` e `posicao: centro` fica com o rosto na altura da legenda (y ≈ 0,72). Nas cenas com gato de perto, use `foco [0.5, 0.78, 1.4]` para levantar o rosto; no carro o motor força "perto" mesmo pedindo "medio".
- **Ferramenta:** clone novo em /home/claude/terror-bot-git (add_repo não existe na sessão; o clone funcionou direto). Roteirista como subagente; os outros papéis em sequência.

## 07/12 (10h54): rodada do Revisor e do Publicador
- **Vetos do Vitor:** nenhum (nada com status "refazer" em `data/aprovacoes.json`).
- **Revisor:** os 14 roteiros "renderizado" já têm vídeo aprovado (nº 19 a 24 e 32 a 41); nada novo para conferir. Nada "renderizando"; o último render do terror foi 47808017130 (isca 17, já revisada às 07h24). Os renders depois disso são do ESFR.
- **Publicador:** nenhum vídeo novo. **Fila com 8 itens:** hoje (Fita 00 às 11h47 e Protocolo 13º Andar às 18h47) e mais **ter 8 a qui 10/12** cobertos, 2 por dia, alternando protocolo e história. Os 3 dias seguintes estão garantidos, então não disparei render novo; o único roteiro pendente é o longo nº 29 (sem data, prévia vai ao Vitor antes).
- **Roteirista:** nada a refazer.
- **Mesa do Gerente:** sem mudança (nada entrou na fila nesta rodada).
- **Aviso no Telegram:** não mandado.
- **Para a rodada das 07h23 de amanhã:** a fila acaba na qui 10/12; produzir os roteiros de **sex 11/12** (isca + protocolo, já que qui é história).

## 07/12 (11h55): conferência do agendamento da manhã (Publicador)
- O cron das 11h31 não tinha rodado até 11h41 (atraso do GitHub). Disparei `agendar` turno manha (run 47844922921): **Fita da Farmácia 03:17 (Fita 00)** subiu (le9Xea9rwbg) e foi agendada para **11h52** (a faixa das 11h47 já estava a menos de 5 min). Se o cron atrasado rodar depois, a trava `_ja_postou` impede post duplo.

## 07/12 (15h54): rodada do Revisor e do Publicador
- **Vetos do Vitor:** nenhum (nada com status "refazer" em `data/aprovacoes.json`).
- **Revisor:** os 14 roteiros "renderizado" já têm vídeo aprovado (nº 19 a 24 e 32 a 41); nada novo para conferir. Nada "renderizando". Nenhum render do terror desde 47808017130; os de hoje à tarde são do ESFR.
- **Publicador:** nenhum vídeo novo. **Fila com 7 itens:** hoje às 18h47 (Protocolo 13º Andar) e **ter 8 a qui 10/12** completos (iscas Canil, Porteira e Rua Sem Saída; principais Roça Ep. 1, Loira e Corrida Ep. 1, alternando história e protocolo). Os 3 dias seguintes estão cobertos, então não disparei render; o único pendente é o longo nº 29 (sem data, a prévia vai ao Vitor antes).
- **Roteirista:** nada a refazer.
- **Mesa do Gerente:** sem mudança (nada entrou na fila nesta rodada).
- **Aviso no Telegram:** não mandado.
- **Para a rodada das 07h23 de amanhã:** produzir **sex 11/12** (isca + protocolo).

## 07/12 (18h41): conferência do agendamento da tarde (Publicador)
- O cron das 18h31 não tinha rodado até 18h40 (atraso do GitHub, igual ao da manhã). Disparei `agendar` turno tarde (run 47925640678): **Protocolo 13º Andar** subiu (QYbvBWFSRBY) e foi agendado para **18h47**. Se o cron atrasado rodar depois, a trava `_ja_postou` impede post duplo.

## 08/12 (07h24): rodada da manhã da equipe (modo autônomo)
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Analista** (papel feito por mim; relatório de hoje em `data/analise/ultima.json`, sem retenção por vídeo): pauta em `data/pauta/2026-12-08.md`. Canal com 19.817 views (+2) e 61 inscritos (+0); os posts de ontem ainda sem views no relatório. Iscas VHS/CFTV de 20 a 27 s seguem acima de 1.100 views; protocolos com gato em ~1.200. A dashcam de 35 s sem bicho no gancho ficou em 585. Sem pesquisa de tendência nova.
- **Dia do principal:** último principal postado foi o Protocolo 13º Andar, então hoje é história (Roça Ep. 1, na fila). Sexta 11/12 é dia de protocolo.
- **Roteirista** (subagente roteirista, skills protocolo-analog-horror e video-making carregadas): `roteiros/iscas/isca_18_garagem_app.json` (CAM Garagem 03:58: gato encara carro de app, cinto de trás clica; esp_passageiro; nº 42) e `roteiros/protocolo_09_banco_tras.json` (Protocolo do Banco de Trás, da Corrida Noturna, com o gato como sinal e nunca ferido; "PARADA 2 DE 7"; nº 43). Propostos e aprovados pela equipe; renders um por vez.
- **Revisor:**
  - Isca (run 48040289348): **24 s, voz Enceladus 97%**, 7 cenas, garagem 2x, rosto do gato acima da legenda, sons de cinto e chiado certos. Passou de primeira. Ressalva: o 1º plano do gato dura ~4 s (com animação).
  - Protocolo: 1º render (48041536235) **caiu na voz reserva** (o gemini-2.5-flash-preview-tts não respondeu por ~2 min e o pro-preview dá 429 sem cota) e saiu com 58 s: reprovado. Refeito 1x (48043245166): **44 s, voz Enceladus 97%**, pictogramas legíveis, esp_passageiro na virada. Passou.
- **Publicador:** vídeos nº 44 (CAM Garagem 03:58) e nº 45 (Protocolo do Banco de Trás) propostos e aprovados. A 1ª proposta do nº 44 falhou por conflito de push com o render que gravava ao mesmo tempo (run 48041520165); repetida e ok. **Fila com 7 itens: cobre ter 8/12 (18h47) a sex 11/12**, 2 por dia, alternando história e protocolo.
- **Diretor de Arte:** sem imagem nova (só arte existente).
- **Mesa do Gerente:** 3 linhas novas no Histórico (roteiros 42 e 43; vídeos 44 e 45).
- **Aviso no Telegram:** não mandado (sem marco, problema pendente ou imagem faltando).
- **Aprendizado (Revisor):** quando o flash TTS demora, o motor cai na voz reserva sem avisar no fim; sempre conferir no log "Voz Enceladus ... gerada" antes de passar. Não propor vídeo enquanto um render grava em `data/aprovacoes.json` (dá conflito de push no aprovacao.yml).
- **Para a rodada das 07h23 de amanhã:** produzir **sáb 12/12** (isca + história).
- **Ferramenta:** clone novo em /home/claude/terror-bot-git (add_repo não existe na sessão; o clone funcionou direto). Roteirista como subagente; os outros papéis em sequência.

## 08/12 (10h54): rodada do Revisor e do Publicador
- **Vetos do Vitor:** nenhum (nada com status "refazer" em `data/aprovacoes.json`).
- **Revisor:** os 16 roteiros "renderizado" já têm vídeo aprovado (nº 19 a 24, 32 a 41, 44 e 45); nada novo para conferir. Nada "renderizando". Último render do terror: 48043245166 (Protocolo do Banco de Trás, revisado às 07h24); os renders depois disso são do ESFR.
- **Publicador:** nenhum vídeo novo. **Fila com 7 itens:** hoje às 18h47 (Roça Ep. 1) e **qua 9 a sex 11/12** completos (iscas Porteira, Rua Sem Saída e Garagem 03:58; principais Loira, Corrida Ep. 1 e Banco de Trás, alternando protocolo e história). Os 3 dias seguintes estão cobertos, então não disparei render; o único pendente é o longo nº 29 (sem data, a prévia vai ao Vitor antes).
- **Roteirista:** nada a refazer.
- **Mesa do Gerente:** sem mudança (nada entrou na fila nesta rodada).
- **Aviso no Telegram:** não mandado.
- **Para a rodada das 07h23 de amanhã:** produzir **sáb 12/12** (isca + história).

## 08/12 (15h54): rodada do Revisor e do Publicador
- **Vetos do Vitor:** nenhum (nada com status "refazer" em `data/aprovacoes.json`).
- **Revisor:** os 16 roteiros "renderizado" já têm vídeo aprovado (nº 19 a 24, 32 a 41, 44 e 45); nada novo para conferir. Nada "renderizando". Último render do terror segue sendo 48043245166 (Banco de Trás); os renders de hoje à tarde são do ESFR.
- **Publicador:** nenhum vídeo novo. A isca das 11h47 (Fita do Canil 01:40) foi postada. **Fila com 7 itens:** hoje às 18h47 (Roça Ep. 1) e **qua 9 a sex 11/12** completos (iscas Porteira, Rua Sem Saída e Garagem 03:58; principais Loira, Corrida Ep. 1 e Banco de Trás). Os 3 dias seguintes estão cobertos, então não disparei render; o único pendente é o longo nº 29 (sem data, a prévia vai ao Vitor antes).
- **Roteirista:** nada a refazer.
- **Mesa do Gerente:** sem mudança (nada entrou na fila nesta rodada).
- **Aviso no Telegram:** não mandado.
- **Para a rodada das 07h23 de amanhã:** produzir **sáb 12/12** (isca + história).

## 08/12 (18h53): conferência do agendamento da tarde (Publicador)
- O cron das 18h31 não rodou até 18h41 (só houve o da manhã, às 00h41). Disparei `agendar` turno tarde (run 48167991027): **Férias na Roça, Ep. 1** subiu (LeVhlLYIFRY) e ficou agendado para **18h52** (a faixa das 18h47 já tinha passado quando o vídeo subiu). Se o cron atrasado rodar depois, a trava `_ja_postou` impede post duplo.

## 09/12 (07h24): rodada da manhã da equipe (modo autônomo)
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Analista** (papel feito por mim; relatório run 48280711456, só views públicas): pauta em `data/pauta/2026-12-09.md`. Canal com **20.150 views (+333 em um dia, depois de dias com +2)** e 61 inscritos (+0). Posts da volta: Protocolo 13º Andar 271 em ~36 h (o maior), Fita 00 105, Fita do Canil 40, Roça Ep. 1 6 (menos de 1 dia). Sem pesquisa de tendência nova.
- **Dia do principal:** último principal postado foi a Roça Ep. 1 (história), então hoje é protocolo (Loira, na fila). Sábado 12/12 é dia de história.
- **Roteirista** (subagente roteirista, skills video-making e protocolo-analog-horror): `roteiros/iscas/isca_19_campet.json` (CAM Pet 03:13, nº 46) e `roteiros/campet_01.json` (**série nova "A Câmera do Pet", Ep. 1: Ele Lembra Dela**, no prédio da Câmera 4, com a Moradora do 13º e o gato da Nina, que nunca é ferido; voto A escada / B porteiro; nº 47). Escolheu série nova porque a Roça Ep. 2 depende do voto do Ep. 1, que ainda não veio. Só cenários existentes. Propostos e aprovados pela equipe; renders um por vez (esperei o render do ESFR que estava rodando).
- **Revisor:**
  - Isca: 1º render (48282033390) com a legenda nos olhos do gato deitado de perto na cena 6 (sala). Corrigido para gato sentado (testado com quadro de prova). 2º render (48285531002): **21 s, voz Enceladus 89%** nas 3 tomadas por causa do número "3h13" (a legenda saiu certa). Passou, com ressalva: a legenda passa na altura da boca do gato na cena 6, olhos livres.
  - História: 1º render (48283846649, 53 s, 96%) com a cena 9 ("e a porta abriu") na sala, escura demais no VHS e com o gato sumindo. Trocada para `porta_entrada`. 2º render (48287990905): **50 s, voz Enceladus 96%**. Passou. Ressalva: gato pequeno nas cenas do elevador, mas visível.
- **Publicador:** vídeos nº 48 (CAM Pet 03:13) e nº 49 (A Câmera do Pet Ep. 1) propostos e aprovados. **Fila com 7 itens: cobre hoje 18h47 a sáb 12/12**, 2 por dia, alternando protocolo e história.
- **Diretor de Arte:** sem imagem nova (só arte existente).
- **Mesa do Gerente:** 3 linhas novas no Histórico (roteiros 46 e 47; vídeos 48 e 49).
- **Aviso no Telegram:** não mandado (sem marco, problema pendente ou imagem faltando).
- **Atenção:** no 2º render da isca (10h59 UTC) a 3ª tomada deu "quota exceeded" no Gemini TTS; o render da história logo depois saiu normal com a Enceladus. Se as rodadas seguintes caírem na voz reserva, é a cota do dia (o ESFR também usa).
- **Aprendizado (Revisor):** gato `deitado` + `perto` deixa os olhos na altura da legenda mesmo com `foco [0.5, 0.78, 1.4]`; use `sentado`. A `sala` no estilo VHS fica escura demais para um gato `medio`; prefira `porta_entrada` ou um cenário mais claro.
- **Para a rodada das 07h23 de amanhã:** produzir **dom 13/12** (isca + protocolo).
- **Ferramenta:** clone novo em /home/claude/terror-bot-git (add_repo não existe na sessão; o clone funcionou direto). Roteirista como subagente; os outros papéis em sequência.

## 09/12 (10h53): rodada de revisão e fila (modo autônomo)
- **Revisor:** nenhum render novo. Todos os roteiros "renderizado" já têm vídeo na fila (os últimos, nº 46 e 47, viraram os vídeos 48 e 49 na rodada da manhã). Nada "renderizando"; os últimos runs do `refazer-video.yml` são do ESFR, todos concluídos.
- **Publicador:** nada novo para pôr na fila. **Fila com 7 itens (3 iscas e 4 principais): cobre hoje às 18h47 até sáb 12/12.** Os 3 dias estão cobertos, então não disparei render. O único pendente continua sendo o longo nº 29 (sem faixa; a prévia vai ao Vitor antes).
- **Roteirista:** nada a refazer (sem veto do Vitor).
- **Mesa do Gerente:** sem mudança (nada entrou na fila).
- **Aviso no Telegram:** não mandado.
- **Para a rodada das 07h23 de amanhã:** produzir **dom 13/12** (isca + protocolo).

## 09/12 (15h54): rodada de revisão e fila (modo autônomo)
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Revisor:** nenhum render novo do terror. Todos os roteiros "renderizado" já têm vídeo na fila ou postado (os últimos, nº 46 e 47, são os vídeos 48 e 49). Nada "renderizando"; os runs do `refazer-video.yml` desde a manhã são todos do ESFR e já terminaram.
- **Publicador:** nada novo para pôr na fila. **Fila com 7 itens (3 iscas e 4 principais): cobre hoje às 18h47 (Protocolo Loira) até sáb 12/12.** Os 3 dias seguintes estão cobertos, então não disparei render. Único pendente: o longo nº 29 (sem faixa; a prévia vai ao Vitor antes).
- **Roteirista:** nada a refazer.
- **Mesa do Gerente:** sem mudança (nada entrou na fila).
- **Aviso no Telegram:** não mandado.
- **Para a rodada das 07h23 de amanhã:** produzir **dom 13/12** (isca + protocolo). Conferir se o agendamento das 18h31 de hoje rodou (ontem atrasou).

## 09/12 (18h55): conferência do agendamento da tarde (Publicador)
- O cron das 18h31 não rodou (o GitHub atrasa o `schedule`). Às 18h33 houve um disparo manual com `acao=postar` e `turno=manha` (run 48410514608) que tentou postar a isca CAM Rua Sem Saída 04:01 pelo Upload-Post e **falhou: limite mensal de 10 uploads do Upload-Post atingido** (renova ~17/12). A fila não mudou.
- Disparei `agendar` + `tarde` (run 48412008826): **Protocolo Loira do Banheiro subiu (u2Eklft2tOY) e sai às 18h52** (a faixa das 18h47 já tinha passado).
- Atenção: até ~17/12 o caminho `postar` (Upload-Post) não funciona; usar só `agendar` ou `telegram`.

## 10/12 (07h24): rodada da manhã da equipe (modo autônomo)
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Analista** (papel feito por mim; relatório novo, run 48524650501, só views públicas): pauta em `data/pauta/2026-12-10.md`.
  - Canal com **20.470 views** (+320) e 61 inscritos (+0).
  - **Fita da Porteira: 309 em 1 dia** (a melhor largada da volta). Protocolo 13º Andar 310, Fita 00 119, Loira 96 (menos de 1 dia), Canil 74.
  - **Férias na Roça Ep. 1 (60 s): só 12 em 2 dias.** Decisão: histórias em até ~50 s, com bicho ou criatura no 1º quadro.
- **Dia do principal:** o último principal postado foi o Protocolo Loira, então hoje é história (Corrida Ep. 1, na fila). Domingo 13/12 é dia de protocolo.
- **Roteirista** (subagente roteirista, skills protocolo-analog-horror e video-making): escreveu a dupla do Abismo, que é o 1º protocolo do carro-chefe.
  - `roteiros/iscas/isca_20_ralo.json` (nº 50): Fita do Porão 03:16, VHS 1987, porão dos Duarte, `poco_sorriso`.
  - `roteiros/protocolo_10_ralo.json` (nº 51): Protocolo do Ralo, com as regras de contar as respirações, não chamar o gato pelo nome e usar a lanterna; `esp_abismo_teto` com "ELE JÁ SUBIU".
  - Os dois batem com o cânone (1987, o porão trancado por dentro, a lanterna faz recuar e ele imita o miado). O gato nunca é ferido. Renders um por vez.
- **Revisor:**
  - Protocolo (run 48527834619): **53 s, Enceladus 99%**, pictogramas legíveis. Passou de primeira.
  - Isca: 1º render (48525753443) com 31 s. Cortei a cena da filmadora e subi o ritmo para 1.25. O 2º render (48528997674) saiu com 27 s. Encurtei a virada ("De manhã, trancado. Por dentro."), subi o ritmo para 1.35 e troquei o som do ralo chamando (a busca "whisper echo" tinha virado um grito). O 3º render (48530701130) saiu com **24 s, Enceladus 100%** e passou. Ressalvas: a legenda fica na altura da boca do gato (olhos livres), e o plano do ralo é escuro de propósito.
- **Publicador:** vídeos nº 52 (Protocolo do Ralo) e nº 53 (Fita do Porão 03:16) propostos e aprovados. **Fila com 7 itens: cobre hoje às 18h47 (Corrida Ep. 1) até dom 13/12**, 2 por dia, alternando história e protocolo.
- **Diretor de Arte:** sem imagem nova (só arte existente).
- **Mesa do Gerente:** 3 linhas novas no Histórico (roteiros 50 e 51; vídeos 52 e 53).
- **Aviso no Telegram:** não mandado (sem marco, problema pendente ou imagem faltando).
- **Aprendizado (Revisor):**
  - Isca VHS com a voz em suspense fica em ~1,9 palavra/s mesmo com ritmo 1.15. Para caber em 25 s: no máximo ~40 palavras e ritmo 1.3 a 1.35.
  - A busca de som "whisper echo" pode trazer um grito; prefira "creepy whisper".
- **Para a rodada das 07h23 de amanhã:** produzir **seg 14/12** (isca + história, até ~50 s, com bicho no gancho).
- **Ferramenta:** clone novo em /home/claude/terror-bot-git (o add_repo não existe na sessão). O Roteirista rodou como subagente; os outros papéis, em sequência.

## 10/12 (10h53): rodada de revisão e fila (modo autônomo)
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Revisor:** nenhum render novo do terror para conferir. Todos os roteiros "renderizado" já têm vídeo na fila ou postado (os últimos, nº 50 e 51, são os vídeos 52 e 53).
- **"Renderizando" há mais de 40 min:**
  - **nº 29, longo As Fitas da Madrugada:** o `refazer-video.yml` (48543597767) falhou em 39 s porque o longo não passa por ele; o render certo é o `longo-terror.yml`, run 48543765216, **em andamento desde 12h16 UTC** (passo "Montar o vídeo longo", ~2 h até agora; timeout 300 min).
  - **nº 54, isca-trailer Fita 5:** o render (48544534863) ficou na espera atrás do longo e foi **cancelado às 12h44 UTC** quando o render do ESFR (48548653871) entrou no mesmo grupo `video` (o GitHub só guarda 1 run na espera por grupo; o novo cancela o antigo). **A Fita 5 não tem render.** Não redisparei agora porque isso cancelaria o render do ESFR que está na espera (canal separado). Acompanhei até 14h12 UTC: longo ainda rodando, ESFR ainda na espera.
- **Publicador:** nada novo para pôr na fila. **Fila com 7 itens: cobre hoje às 18h47 (Corrida Ep. 1) até dom 13/12.** Os 3 dias estão cobertos.
  - **Problema de agenda:** a Fita 5 era para sex 11/12 às 11h47 (mesmo dia do longo, sex 20h), mas a fila é por ordem de chegada: aprovada agora, cairia em seg 14/12, e a legenda dela fala em "estreia sex 11/12". A faixa de sex 11h47 está com a CAM Garagem 03:58. Sem reordenar a fila (regra do Publicador: não mexer à mão), o trailer não sai na sexta.
- **Roteirista:** nada a refazer.
- **Mesa do Gerente:** sem mudança (nada entrou na fila).
- **Aviso no Telegram:** mandado (render da Fita 5 cancelado e longo ainda rodando; pede decisão sobre a sexta).
- **Para a próxima rodada (15h53):** se o longo e o ESFR já terminaram e o grupo `video` está livre, disparar o render da Fita 5 (`refazer-video.yml`, roteiro `roteiros/iscas/isca_21_fita5.json`) e conferir a prévia do longo. Antes de disparar, ver `gh run list --workflow refazer-video.yml` e os runs `longo-*` para não cancelar ninguém na espera.
- **Aprendizado:** o grupo de concorrência `video` (Shorts, longo do terror e do ESFR) só segura **um** run na espera. Disparar um render enquanto outro espera cancela o que estava esperando. Antes de disparar, confira se já há algo "pending".

## 10/12 (12h05): conferência da Fita 5 e do longo (continuação da rodada das 10h53)
- **Longo nº 29:** o run 48543765216 **falhou depois de 2h25**. Outra sessão ajustou o ritmo (commit ae826d2: ritmo 1.27 e pausas curtas, porque a narração dava ~14 min contra um alvo de ~10:40) e rodou o `longo-terror.yml` de novo com o parâmetro "6" (run 48571221456, sucesso em 15 min). A prévia `data/previas/roteiro_longo_terror.jpg` tem só 11 quadros: TV com estática, sala, porta, caixa de fitas e o fecho "Comenta a hora que você assistiu". Parece ser só o trecho final (cap. 6), não o vídeo inteiro. A conferência do longo completo continua com a sessão que cuida dele, e a prévia vai ao Vitor antes do post.
- **Fita 5 nº 54:** o render já tinha sido disparado de novo por outra sessão às 14h59 UTC (run 48574483319, na espera do grupo `video`). **Não disparei outro**, para não cancelar esse run. A próxima rodada (15h53) confere o render e decide a faixa.
- **Aviso:** nenhum novo (o Vitor já foi avisado às 11h14).

## 10/12 (14h): 1º vídeo longo do terror agendado (equipe, modo autônomo)
- **As Fitas da Madrugada** (nº 29, aprovado pela equipe): render final no run 48577377288, **10,7 min**, voz de 92,9% a 97,7% em todos os blocos. **Agendado para sex 11/12 às 20h**: https://studio.youtube.com/video/6DUuYXQ4Oc0/edit
  - O 1º render morreu por 429 no último bloco. O bloco foi narrado à parte e o render final reaproveitou as narrações.
  - O roteiro dava ~14 min com a voz real. Usei `ritmo` 1.27 e pausas curtas no motor do terror, sem gastar cota.
- **Isca-trailer "Fita 5: Sem Etiqueta"** (roteiro nº 54, vídeo nº 55, run 48574483319): 23 s, Enceladus 100%. Ressalva: o "●" do REC saiu como quadradinho no plano "é a sua". O re-render corrigido teve voz 84% e foi reprovado; a cota acabou. **Na fila para sex 11/12 às 11h47**, com o link do longo.
- **Fila reordenada:** Fita 5 na sexta. A CAM Garagem 03:58 foi para o fim (seg 14/12, 11h47), para manter os pares de sábado (CAM Pet + Câmera do Pet) e de domingo (Fita do Porão + Protocolo do Ralo).
  - **Para a rodada das 07h23 de amanhã:** a isca de seg 14/12 já existe (CAM Garagem); falta só a **história** de segunda.
- **Ferramentas novas:** `fila.yml acao=agendar_longo` (longo do terror com o token do terror) e `subir_longo` genérico (categoria 24 no terror e 28 no ESFR; o ESFR continua igual).
- **Lições:**
  - A Enceladus em suspense fala ~1,7 palavra/s. Longo de 10 min = ~1.000 palavras, ou `ritmo` 1.27 para 1.300.
  - O símbolo "●" não existe na fonte do `texto_tela`.
  - O grupo `video` é dividido com o ESFR. Disparo novo cancela o pendente.
- **Para sex 11/12 (depois das 20h):** conferir se o longo ficou público com a thumb 16:9 (`fila-esfr` não mexe; `thumbs-pos` reaplica) e ligar o longo como vídeo relacionado nas iscas das Fitas no Studio.

## 10/12 (15h53): rodada de revisão e fila (modo autônomo)
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Revisor:** nenhum render novo para conferir. Todos os roteiros "renderizado" já têm vídeo na fila ou postado (o último, nº 54 Fita 5, é o vídeo nº 55). Nenhum render rodando ou na espera (`gh run list`).
- **"Renderizando" há mais de 40 min:** só o nº 29 (longo As Fitas da Madrugada). O render final terminou (run 48577377288) e o longo já está agendado para sex 11/12 20h (6DUuYXQ4Oc0). O status em `aprovacoes.json` ficou "renderizando" porque o longo não passa pelo fluxo de vídeo da Mesa; não mexi à mão.
- **Publicador:** nada novo para pôr na fila. **Fila com 8 itens:** hoje 18h47 Corrida Ep. 1; sex 11/12 Fita 5 + Banco de Trás; sáb 12/12 CAM Pet + Câmera do Pet; dom 13/12 Fita do Porão + Protocolo do Ralo; seg 14/12 11h47 CAM Garagem. **Os 3 dias estão cobertos.** Não há roteiro "pendente" ou "aprovado" sem render.
- **Roteirista:** nada a refazer.
- **Mesa do Gerente:** 2 linhas novas no Histórico (Fita 5 nº 54/55 na fila de sex 11h47; longo nº 29 agendado sex 20h). Tirei o nº 29 da tabela "Aguardando", porque já foi decidido.
- **Aviso no Telegram:** não mandado (sem problema novo nem vídeo especial pronto nesta rodada).
- **Para a rodada das 07h23 de amanhã:** falta só a **história de seg 14/12** (até ~50 s, bicho ou criatura no 1º quadro). Lembrete: o Upload-Post segue no limite até ~17/12; usar `agendar`.

## 10/12 (18h41): conferência da faixa das 18h47 (Publicador)
- O cron das 18h31 do `fila.yml` **não tinha rodado** até 18h40 (atraso do GitHub). Disparei `agendar` turno tarde (run 48654137006): **Corrida Noturna Ep. 1** subiu (bCVteiaxS_A) e ficou agendada para hoje 18h47. Se o cron atrasado rodar depois, a trava `_ja_postou` segura.

## 11/12 (07h24): rodada da manhã da equipe (modo autônomo)
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Analista** (papel feito por mim; relatório run 48763311287, só views públicas nos posts recentes): pauta em `data/pauta/2026-12-11.md`.
  - Canal com **20.776 views** (+306) e 61 inscritos (+0).
  - Porteira 387 (era 309), 13º Andar 317, Fita 00 119, Loira 94, Canil 80.
  - **Fracassos:** Férias na Roça Ep. 1 (60 s) 13 em 3 dias; Corrida Ep. 1 (59 s) 6 na largada; **CAM Rua Sem Saída 04:01 (CFTV de carro, sem bicho na thumb) só 1 view em 1 dia**. A CAM Garagem de seg 14/12 é do mesmo tipo: acompanhar.
  - **Leitura:** o público quer fita VHS + bicho + regra. Histórias devem nascer com cara de fita e ficar em até ~45 s.
- **Dia do principal:** o último principal postado foi a Corrida Ep. 1 (história), então hoje é protocolo (Banco de Trás, na fila). Seg 14/12 é história.
- **Roteirista** (subagente roteirista, skills video-making e protocolo-analog-horror): `roteiros/pipoca_01.json` (nº 56), **A Fita da Pipoca 03:12**. Fita caseira de 1999: a gata Pipoca bufa para a porta, vem um miado igual ao dela e a "voz da mãe" (que mora em outra cidade); a Pipoca não deixa a Carol abrir; susto `esp_pele_corredor`; virada: a coisa chama a Pipoca com a voz da Carol. A janela / B esperar o dia. Trocou cachorro por gata porque o cachorro do motor fica com a cabeça na altura da legenda VHS em qualquer tamanho.
- **Revisor:** render 48764779274 passou de primeira: **39 s, Enceladus 99%** (1ª tomada), 14 cenas, nenhum cenário mais de 3 vezes. Ressalvas: no gancho a legenda passa na boca da gata (pose `assustado` com a pata meio estranha); nas cenas 8 e 12 a legenda passa no queixo da Carol (olhos livres); gata pequena nas cenas 4 e 8. Não refiz para não gastar cota de voz num detalhe que já foi aceito antes (CAM Pet).
- **Publicador:** vídeo nº 57 proposto e aprovado. **Fila com 8 itens: cobre hoje (Fita 5 + Banco de Trás) até seg 14/12** (CAM Garagem + Fita da Pipoca), 2 por dia, alternando protocolo e história.
- **Diretor de Arte:** sem imagem nova (só arte existente).
- **Mesa do Gerente:** 2 linhas novas no Histórico (roteiro 56 e vídeo 57).
- **Aviso no Telegram:** não mandado (sem marco novo, problema pendente ou imagem faltando; o longo de hoje às 20h já foi avisado).
- **Aprendizado (Roteirista/Revisor):** o cachorro do motor não cabe no VHS sem a cabeça cair na legenda (y ≈ 0,70); para pet em VHS, use gato `medio`. O `quarto_porta_fechada` força o bicho para `perto`.
- **Para a rodada das 07h23 de amanhã:** produzir **ter 15/12** (isca + protocolo). Depois das 20h de hoje: conferir se o longo ficou público com a thumb 16:9.
- **Ferramenta:** clone novo em /home/claude/terror-bot-git. Roteirista como subagente; os outros papéis em sequência.

## 11/12 (10h53): rodada de revisão e fila (modo autônomo)
- **Problema encontrado e corrigido:** o agendamento automático das 04h12 (cron atrasado) **subiu e agendou a Fita 5 no YouTube (73kKSSEtmrM, sai hoje 11h47)**, mas caiu no aviso do Telegram (conexão resetada) logo depois do upload. Com isso o `fila feito` não rodou e a Fita 5 continuou como 1º item: o cron das 11h31 ia subir a mesma Fita 5 de novo (vídeo duplicado).
  - Correção: tirei a Fita 5 da fila e pus em "postados" (postado_em 11/12 07:13, com o video_id) e registrei em `data/agendados.json` para a thumb ser reaplicada depois de pública. Simulei o `fila proximo`: às 11h31 pula ("a faixa da isca já foi postada hoje"); às 18h31 sai o Protocolo do Banco de Trás.
  - Causa tratada no código: `src/agendar_yt.py` agora não derruba o job se o aviso do Telegram falhar depois do upload.
  - O Vitor não recebeu o "No YouTube, pronto" da Fita 5 (a mensagem caiu): mandei aviso.
- **Revisor:** nenhum render novo para conferir. Todos os "renderizado" de `aprovacoes.json` já têm vídeo na fila ou postado (o último foi a Fita da Pipoca, conferida de manhã).
  - Pendência de registro: o nº 29 (longo das Fitas) segue "renderizando" sem run_id, mas o longo já foi renderizado e agendado (6DUuYXQ4Oc0) em 10/12. Não há render rodando (`gh run list` só tem renders concluídos).
- **Publicador:** nada novo entrou na fila. **Fila com 7 itens, cobre até seg 14/12:** sex 18h47 Banco de Trás; sáb CAM Pet 03:13 + Câmera do Pet Ep. 1; dom Fita do Porão + Protocolo do Ralo; seg CAM Garagem + Fita da Pipoca. Falta produzir ter 15/12 (isca + protocolo) na rodada das 07h23.
- **Roteirista:** nenhum "refazer" (sem veto do Vitor).
- **Mesa do Gerente:** sem linha nova (nada entrou na fila).
- **Aprendizado:** depois de qualquer "Fila de postagem" com falha, conferir se o vídeo subiu ("Subiu:" no log) e se o item saiu da fila.

## 11/12 (15h53): rodada de revisão e fila (modo autônomo)
- **Revisor:** nenhum render novo de terror para conferir. Os renders de hoje depois da Fita da Pipoca (run 48764779274, conferida de manhã) são todos do outro canal; não mexi neles. Nenhum render rodando. O nº 29 (longo) segue com status "renderizando", mas o render já terminou e o vídeo está agendado (é só registro, como anotado às 10h53).
- **Publicador:** nada novo entrou na fila. **Fila com 7 itens, cobre até seg 14/12:** hoje 18h47 Banco de Trás; sáb CAM Pet + Câmera do Pet Ep. 1; dom Fita do Porão + Protocolo do Ralo; seg CAM Garagem + Fita da Pipoca. Não há roteiro "pendente" ou "aprovado" sem render.
- **Roteirista:** nenhum "refazer" (sem veto do Vitor).
- **Mesa do Gerente:** sem linha nova (a Pipoca nº 56/57 já estava no Histórico).
- **Aviso no Telegram:** não mandado (sem problema novo nem vídeo especial).
- **Para a rodada das 07h23 de amanhã:** produzir ter 15/12 (isca + protocolo). Conferir se o cron das 18h31 de hoje agendou o Banco de Trás (e se o longo das 20h ficou público com a thumb).

## 11/12 (18h55): conferência do agendamento da tarde (Publicador)
- O cron das 18h31 não rodou até as 18h40 (o fila.yml também não tinha rodado às 11h31; a Fita 5 já tinha saído pelo cron das 04h12). Disparei `agendar` turno `tarde` (run 48881690419): **Protocolo do Banco de Trás subiu (f4Ei0Gx7JR8) e saiu às 18h52**, thumb reaplicada, item tirado da fila. Se o cron atrasado rodar depois, o `fila proximo` pula (faixa já postada).

## 12/12 (07h23): rodada da manhã da equipe (modo autônomo)
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Analista** (subagente; relatório run 48963083412): pauta em `data/pauta/2026-12-12.md`.
  - Canal com **20.869 views (+93, contra ~+300/dia antes)** e 61 inscritos (+0).
  - Rendeu: Porteira 394 (49% assistido), 13º Andar 319 (50%), **Banco de Trás 174 em menos de 1 dia** (melhor largada da volta).
  - Fracassou: histórias de ~60 s (Roça 13, 9% assistido; Corrida 11), CAM Rua Sem Saída 2, longo das Fitas 2, Fita 5 20. A queda do dia vem desses 3 posts fracos seguidos.
  - Regra nova: se a CAM Pet (hoje) e a CAM Garagem (seg) ficarem abaixo de 30 views em 24 h, a CFTV sai da pauta das iscas.
- **Roteirista** (subagente, skills video-making e protocolo-analog-horror): faixa vazia de **ter 15/12** coberta.
  - nº 58 `roteiros/iscas/isca_22_quintal.json`, **Fita do Quintal 02:22**: VHS de 2004, a gata Nina não deixa a dona abrir o quintal; alguém assobia o nome dela (`esp_assobiador`); virada: a última imagem é a janela dela filmada do quintal. "Quem filmou?". 1º render (31 s) descartado por duração.
  - nº 59 `roteiros/protocolo_11_guarda_roupa.json`, **Protocolo do Guarda-Roupa**: o cachorro rosna para o guarda-roupa aberto; regra 1 em ~2 s; o Abismo imita a sua voz; a regra certa salva o cachorro (`esp_abismo_teto`). "Quantas vezes você chamou o seu cachorro hoje?".
- **Revisor** (subagente): reprovou os dois primeiros renders e refez.
  - Protocolo: cena do `armario` escura com o close no lugar errado, e **a busca "dog whimper" tinha caído num som "Dog death cry"** (fere o limite do bicho). Trocado por rosnado e passos. Final: run 48965859314, 50 s, voz 97%. PASSOU.
  - Isca: mão "no vento" ao lado da porta (pose `abrindo_porta`); a pose de costas no VHS virou "tigela" bege. Final: run 48966922144, 23 s, voz 95%. PASSOU com ressalva (23 s, acima dos 12-20 s da DIRECAO; dentro dos 15-25 s da ficha do Roteirista).
- **Publicador:** vídeos nº 60 (isca) e nº 61 (protocolo) aprovados e na fila. Hashtags passaram para dentro da `legenda_post` (o `agendar_yt.py` não junta o campo `hashtags`).
  - **Fila (cobre 13 a 15/12):** hoje 18h47 Câmera do Pet Ep. 1; dom Fita do Porão + Protocolo do Ralo; seg CAM Garagem + Fita da Pipoca; ter Fita do Quintal + Protocolo do Guarda-Roupa.
- **Correção de legenda:** a CAM Garagem (seg 14/12) anunciava "Hoje às 18h47, o Protocolo do Banco de Trás", que já saiu em 11/12. Troquei por "O Protocolo do Banco de Trás já está no canal." em `data/fila.json` e no roteiro (só texto da legenda; o vídeo não fala do horário).
- **Diretor de Arte:** sem imagem nova.
- **Mesa do Gerente:** 4 linhas novas no Histórico (nº 58 a 61).
- **Aviso no Telegram:** não mandado (sem marco, problema aberto ou imagem faltando).
- **Aprendizados:**
  - A busca de som no Freesound pode trazer som de bicho ferido ("whimper" → "death cry"). Nos roteiros com bicho, prefira buscas como "dog growl", "cat hiss" e confira o nome do som no log.
  - Duas "Ninas" no canal: a dona do gato (CAM Pet, Câmera do Pet) e a gata (Fita do Quintal). Não repetir nomes entre séries.
  - DIRECAO (isca 12-20 s) e ficha do Roteirista (15-25 s) divergem; seguimos 15-25 até o Vitor decidir.
- **Para a rodada das 07h23 de amanhã:** produzir **qua 16/12** (isca + **história**, até ~45 s, com cara de fita). Conferir a CAM Pet e a Câmera do Pet (< 30 views em 24 h derruba a CFTV).

## 12/12 (10h53): rodada de revisão e fila (modo autônomo)
- **Revisor:** nenhum render novo de terror para conferir. Os renderizados de hoje (Fita do Quintal nº 58 e Guarda-Roupa nº 59) já foram conferidos às 07h23 e estão na fila (nº 60 e 61). Os renders seguintes são do outro canal; não mexi neles. Nenhum render rodando. O nº 29 (longo) segue "renderizando" só no registro (já saiu em 11/12, 6DUuYXQ4Oc0).
- **Publicador:** nada novo entrou na fila. **Fila com 7 itens, cobre até ter 15/12:** hoje 11h47 CAM Pet (já agendada) e 18h47 Câmera do Pet Ep. 1; dom Fita do Porão + Protocolo do Ralo; seg CAM Garagem + Fita da Pipoca; ter Fita do Quintal + Protocolo do Guarda-Roupa. Não há roteiro "pendente" ou "aprovado" sem render.
- **Problema achado e corrigido: as thumbs não estavam sendo reaplicadas desde 12/12 07h17 UTC** (5 runs seguidos do "Thumbs depois de publicar" falharam). Causa: depois que o longo das Fitas ficou público, o `reaplicar` tentava gerar a thumb dele em `trabalho/thumbs/`, pasta que não existe no runner limpo, e o erro derrubava o laço inteiro. Pendentes: o longo (6DUuYXQ4Oc0), a Fita 5 (73kKSSEtmrM) e a CAM Pet de hoje (Dc1GOsc_aZ0).
  - Correção em `src/agendar_yt.py`: `_thumb_longo` cria a pasta, e um vídeo com erro não trava mais os outros (registra "ERRO" no log e tenta de novo no próximo run). Testei localmente: a thumb do longo sai certa (TV com estática, "AS FITAS DA MADRUGADA" em branco e vermelho).
  - O próximo run agendado (14h50 UTC, logo depois de a CAM Pet ficar pública) deve reaplicar as 3. O mesmo código serve ao job do outro canal, que também caía; não mexi em arquivo dele.
- **Fila de postagem com falha às 13h18 UTC (run 48978962002):** foi só um `acao=aviso` cujo envio ao Telegram caiu por conexão (reset). Não postou nem tirou nada da fila do terror.
- **Roteirista:** nenhum "refazer" (sem veto do Vitor).
- **Mesa do Gerente:** sem linha nova (nada entrou na fila).
- **Aviso no Telegram:** não mandado (o problema das thumbs foi corrigido nesta rodada).
- **Para a rodada das 15h53:** conferir no "Thumbs depois de publicar" se saiu "REAPLICADA" para 6DUuYXQ4Oc0, 73kKSSEtmrM e Dc1GOsc_aZ0.

## 12/12 (15h53): rodada de revisão e fila (modo autônomo)
- **Revisor:** nenhum render novo de terror para conferir (todos os "renderizado" já têm vídeo na fila ou postado). Nenhum render rodando. O nº 29 (longo) segue "renderizando" só no registro (já saiu em 11/12).
- **Publicador:** nada novo entrou na fila. **Fila com 7 itens, cobre até ter 15/12:** hoje 18h47 Câmera do Pet Ep. 1; dom Fita do Porão + Protocolo do Ralo; seg CAM Garagem + Fita da Pipoca; ter Fita do Quintal + Protocolo do Guarda-Roupa. Nenhum roteiro "pendente" ou "aprovado" sem render.
- **Thumbs (pendência das 10h53) resolvida:** os crons das 14h50 e 15h20 UTC do "Thumbs depois de publicar" não tinham rodado até 18h54 UTC (atraso do agendador do GitHub). Disparei à mão (run 49012841120): **REAPLICADA** para 6DUuYXQ4Oc0 (longo), 73kKSSEtmrM (Fita 5) e Dc1GOsc_aZ0 (CAM Pet). A correção do `_thumb_longo` funcionou; os dois canais passaram.
- **Roteirista:** nenhum "refazer" (sem veto do Vitor).
- **Mesa do Gerente:** sem linha nova (nada entrou na fila).
- **Aviso no Telegram:** não mandado (sem problema aberto).
- **Atenção:** ontem o cron das 18h31 do `fila.yml` não rodou na hora. Se a Câmera do Pet não estiver agendada até ~18h40, disparar `agendar` turno `tarde` à mão.

## 12/12 (18h53): conferência da faixa das 18h47 (Publicador)
- O cron das 18h31 do `fila.yml` **não rodou de novo** (2º dia seguido). Disparei `agendar` turno `tarde` à mão (run 49029777684): **Câmera do Pet Ep. 1** subiu (SJLLqiPIEKk) e saiu às 18h52, com thumb reaplicada.
- Se o cron da tarde falhar de novo amanhã, vale mover o horário do cron (o agendador do GitHub atrasa perto do minuto cheio/fim de tarde).

## 13/12 (07h23): rodada da manhã da equipe (modo autônomo)
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Analista** (subagente; relatório run 49098015401): pauta em `data/pauta/2026-12-13.md`.
  - Canal com **22.248 views (+1.379, melhor dia da volta)** e 66 inscritos (+5).
  - Rendeu: **CAM Pet 903 views em menos de 1 dia** (a regra "CFTV < 30 views" não dispara; a CFTV fica, mas só câmera dentro de casa). Banco de Trás foi de 174 para 520. Câmera do Pet Ep. 1: 76 em ~12 h.
  - Fracassou: histórias de 60 s (Corrida 8%, Roça 16% assistido); a única história que pegou tem 45 s ("Ela trancou os fundos", 559 views, 41%). Longo: 12 views em 2 dias.
  - Tendência: terror de Natal em dezembro; VHS/analog horror seguem fortes.
- **Roteirista** (subagente): faixa vazia de **qua 16/12** coberta. Temas ajustados ao banco (não há árvore de Natal nem sala de jantar).
  - nº 62 `roteiros/iscas/isca_23_camsala.json`, **CAM Sala 02:14**: câmera do pet na noite de Natal, o cachorro Bento rosna; passos no telhado; a Pisadeira (`esp_pisadeira`); "Você vai dormir de barriga cheia nesse Natal?".
  - nº 63 `roteiros/ceia_1996.json`, **A Fita da Ceia de 1996**: VHS na cozinha da roça; o gato chia para o lugar vazio do vô; o Assobiador responde ao tio (`esp_assobiador`); nove na mesa, dez na fita; "Quantos estavam na sua ceia?".
- **Revisor** (subagente): refez a isca 1 vez e a Ceia 2 vezes (limite).
  - Isca: 26 s e fala sem imagem ("pisca-pisca" que não existe no banco → TV acesa), cena do telhado muda (rangido de madeira do cache). Final: run 49102611960, 21 s, voz 97%. PASSOU (ressalva: 21 s, 1 s acima da DIRECAO).
  - Ceia: relógio VHS marcava "11:41 AM" às 23h41; "whistling" trouxe apito de rojão. Final: run 49103249484, 52 s, voz 93%. PASSOU (ressalva: a pauta pedia ~45 s).
  - **Código:** `src/vhs.py` (AM/PM certo; madrugada sai igual a antes), `src/montagem.py` (cena VHS pode ter `hora_fita`/`data_fita` próprios, corte na fita), `src/sons.py` (`som.busca` aceita lista de buscas em ordem). Compatível com os roteiros antigos.
- **Publicador:** vídeos nº 64 (isca) e nº 65 (história) aprovados e na fila. **Fila com 7 itens, cobre até qua 16/12:** hoje 18h47 Protocolo do Ralo; seg CAM Garagem + Fita da Pipoca; ter Fita do Quintal + Protocolo do Guarda-Roupa; qua CAM Sala + Fita da Ceia.
- **Diretor de Arte:** sem imagem nova.
- **Mesa do Gerente:** 4 linhas novas no Histórico (nº 62 a 65).
- **Aviso no Telegram:** não mandado (sem marco, problema aberto ou imagem faltando).
- **Aprendizados:**
  - Buscas que não funcionam no Freesound: "clock ticking", "footsteps roof", "eerie whistling melody", "vhs pause glitch", "distant whistle night forest"; "whistling" traz apito de rojão. Use lista de buscas e deixe por último um som que já está em `data/sons/`.
  - Não escrever fala sobre objeto que o cenário não mostra (o pisca-pisca).
  - A Porteira (23h40) foi postada com o relógio em AM; o erro está corrigido daqui para a frente.
- **Para a rodada das 07h23 de amanhã:** produzir **qui 17/12** (isca + **protocolo**). Às 18h40 de hoje, se o cron das 18h31 falhar de novo (3º dia), disparar `agendar` turno `tarde` à mão e considerar mover o horário do cron.

## 13/12 (10h53): rodada de revisão e fila (modo autônomo)
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Revisor:** nenhum render novo de terror para conferir. Os renderizados de hoje (CAM Sala nº 62 e Ceia de 1996 nº 63) já foram conferidos às 07h23 e estão na fila (nº 64 e 65). Os renders seguintes (13h02 a 13h20 UTC) são do outro canal; não mexi neles. Nenhum render rodando. O nº 29 (longo) segue "renderizando" só no registro (já saiu em 11/12, 6DUuYXQ4Oc0).
- **Publicador:** nada novo entrou na fila. **Fila com 7 itens, cobre até qua 16/12:** hoje 18h47 Protocolo do Ralo; seg CAM Garagem + Fita da Pipoca; ter Fita do Quintal + Protocolo do Guarda-Roupa; qua CAM Sala + Fita da Ceia. Nenhum roteiro "pendente" ou "aprovado" sem render; não disparei render.
- **Saúde:** fila das 11h31 (05h41 UTC) e thumbs (último run 10h00 UTC) com sucesso.
- **Mesa do Gerente:** sem linha nova (nada entrou na fila nesta rodada).
- **Aviso no Telegram:** não mandado (sem problema nem vídeo especial).
- **Pendente:** às 18h40, conferir se o cron das 18h31 agendou o Protocolo do Ralo (ver nota das 07h23). Amanhã 07h23: produzir **qui 17/12** (isca + protocolo).

## 13/12 (15h53): rodada de revisão e fila (modo autônomo)
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Revisor:** nenhum render novo de terror desde as 10h53 (os runs depois disso são do outro canal e do bot do Telegram). Nada rodando. O nº 29 (longo) segue "renderizando" só no registro (já saiu em 11/12).
- **Publicador:** nada novo entrou na fila. **Fila com 7 itens, cobre até qua 16/12:** hoje 18h47 Protocolo do Ralo; seg CAM Garagem + Fita da Pipoca; ter Fita do Quintal + Protocolo do Guarda-Roupa; qua CAM Sala + Fita da Ceia. Nenhum roteiro "pendente" ou "aprovado" sem render; não disparei render.
- **Saúde:** o cron das 11h31 (14h31 UTC) do `fila.yml` não rodou hoje; a faixa das 11h47 já estava coberta pelo run atrasado das 05h41 UTC (Fita do Porão). O cron das 18h31 ainda não chegou na hora.
- **Mesa do Gerente:** sem linha nova (nada entrou na fila).
- **Aviso no Telegram:** não mandado (sem problema nem vídeo especial).
- **Pendente:** às 18h40, conferir se o Protocolo do Ralo foi agendado; se o cron falhar (3º dia), disparar `agendar` turno `tarde` à mão. Amanhã 07h23: produzir **qui 17/12** (isca + protocolo).

## 13/12 (18h40): conferência do agendamento (Publicador)
- O cron das 18h31 do `fila.yml` não rodou (3º dia seguido sem o cron da tarde). Disparei `agendar` turno `tarde` à mão (run 49167572335): **Protocolo do Ralo** subiu (N0zsFkArQeA) e sai sozinho hoje às 18h47.
- **Pendente:** o cron do GitHub está falhando nas faixas; considerar adiantar os horários do cron no `fila.yml` (ex.: 10h e 17h) para ter folga.

## 14/12 (07h23): rodada da manhã da equipe (modo autônomo)
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Analista** (subagente; relatório run 49264592108, que só falhou no aviso ao Telegram): pauta em `data/pauta/2026-12-14.md`.
  - Canal com **23.693 views (+1.445, de novo o melhor dia da volta)** e **80 inscritos (+14, recorde)**.
  - Rendeu: **Protocolo do Ralo 1.016 views em ~12 h** (maior largada do canal) e **Fita do Porão 967 em ~20 h**: gato encarando um buraco da casa, nos dois formatos. CAM Pet 1.181, Banco de Trás 652, Câmera do Pet Ep. 1 226.
  - Fracassou: longo (15), CAM Rua (7), Corrida (69), Fita 5 (78; sem bicho no título, 17 de 20 views vieram da busca).
  - CAM Garagem (câmera de carro) saiu hoje: se ficar abaixo de 30 views em 24 h, câmera de carro sai da pauta.
- **Roteirista** (subagente, skills video-making e protocolo-analog-horror): faixa vazia de **qui 17/12** coberta.
  - nº 66 `roteiros/iscas/isca_24_sotao.json`, **Fita do Sótão 01:09**: VHS de OUT 1987 no sótão da bisavó; algo na fresta tenta puxar o gato, ele escapa e fica bem (`esp_abismo_teto`); liga com a Fita do Porão. "Por que o gato primeiro?". 1º render caiu no apt (403 da Microsoft, infra); 2º deu 29 s e foi encurtado.
  - nº 67 `roteiros/protocolo_12_janela.json`, **Protocolo da Janela**: gato encara a janela de madrugada; 3 regras + "não responda ao miado lá fora"; virada "o próximo miado vem do corredor". "Quantos passos do seu quarto até o corredor?".
- **Revisor** (subagente): refez cada um 1 vez.
  - Isca: relógio VHS fixo em "OUT 30 1987 01:09" em todas as datas; relógio tapando o gato na escada. Final: run 49271440482, 21 s, voz 100%. PASSOU (ressalva: 21 s; gato usa o desenho do Stu).
  - Protocolo: ícone `pessoa:com_gato` sem gato (corrigido em `src/protocolo.py`, `_ic_pessoa` recorta o gato); a Moradora do 13º fugia do cânone (só aparece no prédio da Câmera 4) e foi trocada pelo Abismo (`esp_abismo_teto`, "ELE JÁ ENTROU"); miados no som já aprovado "cat meow". Final: run 49272767162, 46 s, voz 98%. PASSOU.
- **Publicador:** títulos tinham 101 caracteres (o `agendar_yt.py` corta em 100 e sairia "#short"); encurtados para 90 e 93. Vídeos nº 68 (isca) e nº 69 (protocolo) aprovados e na fila.
  - **Fila com 7 itens, cobre até qui 17/12:** hoje 18h47 Fita da Pipoca; ter Fita do Quintal + Protocolo do Guarda-Roupa; qua CAM Sala + Fita da Ceia; qui Fita do Sótão + Protocolo da Janela.
- **Diretor de Arte:** sem imagem nova.
- **Mesa do Gerente:** 4 linhas novas no Histórico (nº 66 a 69).
- **Aviso no Telegram:** não mandado (sem marco, problema aberto ou imagem faltando).
- **Aprendizados:**
  - Título com mais de 100 caracteres é cortado no YouTube: conferir o tamanho antes de propor.
  - Criatura tem dono de série: a Moradora do 13º é da Câmera 4; em protocolo de bicho com miado imitado, o Abismo.
  - Atenção: `esp_abismo_teto` já apareceu no Guarda-Roupa (ter), na Fita do Sótão e no Protocolo da Janela (qui). Na próxima rodada, variar a cena especial.
- **Para a rodada das 07h23 de amanhã:** produzir **sex 18/12** (isca + **história**, até ~45 s, com bicho encarando um buraco da casa). Às 18h40 de hoje, conferir se o cron das 18h31 agendou a Fita da Pipoca (falhou 3 dias seguidos).

### 14/12, rodada das 10h53 (Revisor + Publicador)
- **Revisor:** nenhum render novo de terror para conferir. Os renderizados de hoje (Fita do Sótão nº 66 e Protocolo da Janela nº 67) já foram conferidos às 07h23 e estão na fila (nº 68 e 69). Os renders seguintes (12h49 e 12h56 UTC) são do outro canal; não mexi neles. Nada rodando. O nº 29 (longo) segue "renderizando" só no registro (já saiu em 11/12).
- **Publicador:** nada novo para pôr na fila. Fila com 7 itens, cobre até qui 17/12 (hoje 18h47 Fita da Pipoca; ter Quintal + Guarda-Roupa; qua CAM Sala + Ceia; qui Sótão + Janela). Sem roteiro "pendente" ou "aprovado" esperando render.
- **Roteirista:** nenhum item "refazer" (sem veto do Vitor).
- **Mesa do Gerente:** sem linha nova (nada entrou na fila nesta rodada).
- **Aviso no Telegram:** não mandado (sem problema nem vídeo especial).
- **Para a rodada das 07h23 de amanhã:** produzir sex 18/12 (isca + história curta, ~45 s), variando a cena especial (evitar `esp_abismo_teto`). Às 18h40 de hoje, conferir se o cron das 18h31 agendou a Fita da Pipoca.

### 14/12, rodada das 15h53 (Revisor + Publicador)
- **Revisor:** nenhum render novo de terror desde a rodada das 10h53 (últimos runs do `refazer-video.yml` são do outro canal, 12h49 e 12h56 UTC; não mexi). Nada rodando. O nº 29 (longo) segue "renderizando" só no registro (saiu em 11/12).
- **Publicador:** nada novo para pôr na fila. Fila com 7 itens, cobre os próximos 3 dias (hoje 18h47 Fita da Pipoca; ter Quintal + Guarda-Roupa; qua CAM Sala + Ceia; qui Sótão + Janela). Sem roteiro "pendente" ou "aprovado" esperando render.
- **Roteirista:** nenhum item "refazer" (sem veto do Vitor).
- **Mesa do Gerente:** sem linha nova (nada entrou na fila).
- **Aviso no Telegram:** não mandado (sem problema novo nem vídeo especial).
- **Saúde:** o `fila.yml` só rodou por cron às 05h10 UTC hoje (o das 14h31 UTC não apareceu de novo). Às 18h40, conferir se a Fita da Pipoca foi agendada; se não, disparar `agendar` turno `tarde` à mão.
- **Para as 07h23 de amanhã:** produzir sex 18/12 (isca + história curta, ~45 s), variando a cena especial (evitar `esp_abismo_teto`).

### 14/12, conferência das 18h40 (Publicador)
- O cron das 18h31 do `fila.yml` não rodou de novo (4º dia; só o das 05h10 UTC apareceu hoje). Disparei `agendar` turno `tarde` à mão: run 49399776635, sucesso. A Fita da Pipoca (história, aprovação nº 57) subiu como YWRtP6BIOfw e sai sozinha hoje às 18h47.
- Pendência: o cron das 21h31 UTC segue falhando; vale trocar o horário (ex.: minuto fora do :31) ou checar o agendamento do Actions.

## 15/12 (07h23): rodada da manhã da equipe (modo autônomo)
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Faixa das 11h47 de hoje salva:** o cron das 18h31 de ontem (21h31 UTC) não rodou, e por isso a "carona" da madrugada que agendava a isca da manhã também não aconteceu. Disparei `agendar` turno `manha` à mão (run 49518145451): **Fita do Quintal** agendada para hoje às 11h47. O cron tem trava (`_ja_postou`) contra agendar duas vezes na mesma faixa.
- **Analista** (subagente; relatório run 49515252932): pauta em `data/pauta/2026-12-15.md`.
  - Canal com 25.188 views e 82 inscritos (+2). Vídeo por vídeo, o dia rendeu só +333: **o feed esfriou** (o contador tinha atrasado ontem).
  - Rendeu: Fita da Pipoca, 179 em ~12 h (melhor largada de história da volta); CAM Pet com 1.184 e **72,9% assistido** (melhor retenção).
  - Parou: Protocolo do Ralo 1.069 (+53) e Fita do Porão 969 (+2). O feed empurra ~24 h e larga.
  - Fracassou: Câmera do Pet Ep. 1, 278 views mas 34,5% assistido (metade sai nos primeiros 15%).
  - **CAM Garagem reprovada: 3 views em ~19 h. Câmera de carro sai da pauta;** CFTV só dentro de cômodo da casa.
- **Roteirista** (subagente, skill video-making): faixa de **sex 18/12** escrita.
  - nº 70 `roteiros/iscas/isca_25_camquarto.json`, **CAM Quarto 02:51**: o cachorro Paçoca late para debaixo da cama, na 7ª noite recua e foge ileso; dois olhos se abrem (`poco_sorriso` em close); virada: pés do outro lado da porta, "o Paçoca tem quatro patas". "Cama ou porta?".
  - nº 71 `roteiros/turno_02.json`, **Turno da Madrugada Ep. 2: A gata da farmácia** (`esp_cliente_estoque`, gata Bula sempre bem).
- **Revisor** (subagente):
  - Isca: 1 refação. "sinister laugh" automático em toda cena `poco_sorriso` trazia **"clown laugh"** e miados de gato (do Guizo) — `src/sons.py` agora aceita `"som_especial": false` na cena. Close a 4,8 (só breu, olhos e sorriso; a 2,4 aparecia a pedra do poço). Final: run 49525524311, 20 s, voz 91%. PASSOU (ressalvas: legenda encosta nos dentes no close; o Paçoca usa o boneco do Rufus).
  - História: 2 refações (limite). Abre onde o Ep. 1 parou (telefone, a irmã estava em casa), Bia em close fora da legenda, "Boa noite, Bia" com o Cliente na cena especial, `plano_unico` no close da Bula. Final: run 49530557387, 51 s, voz 92%.
- **Coordenação: a história NÃO foi para a fila.** Olhei a folha de prévia: os primeiros ~4 s são o telefone na parede com "A Bia ligou pra casa", depois a fachada da farmácia por mais ~5 s. É exatamente o que derrubou a Câmera do Pet Ep. 1 (metade sai nos primeiros 15%) e contraria o aprendizado da pauta de hoje (bicho e horário no 1º segundo). Com 2 refações já usadas, não refiz de novo nesta rodada.
- **Publicador:** vídeo nº 72 (CAM Quarto) aprovado e na fila. **Fila com 6 itens, cobre até sex 18/12 11h47:** hoje 18h47 Protocolo do Guarda-Roupa; qua CAM Sala + Fita da Ceia; qui Fita do Sótão + Protocolo da Janela; sex CAM Quarto + **(vazio 18h47)**.
- **Diretor de Arte:** sem imagem nova.
- **Mesa do Gerente:** 3 linhas novas no Histórico (nº 70, 71 e 72).
- **Aviso no Telegram:** não mandado (a faixa vazia é sex 18h47, 3 dias à frente, com plano para amanhã).
- **Aprendizados:**
  - Em episódio de série, "começar onde o anterior parou" vem DEPOIS do gancho (como na Pode Entrar?): 1º segundo = imagem mais forte; o resumo entra em 2 ou 3 frases curtas logo em seguida.
  - `poco_sorriso` puxa sons automáticos (risada + miados); fora do Guizo, use `"som_especial": false`.
  - Duração da história: a DIRECAO diz 55-70 s, a ficha do Roteirista 50-60 s e os números pedem ~45 s. O Revisor reprovou 51 s pela DIRECAO; tratamos 45-55 s como alvo até o Vitor decidir.
- **Para a rodada das 07h23 de amanhã (PRIORIDADE 1):** fechar **sex 18/12 18h47** com o Turno Ep. 2: reordenar `roteiros/turno_02.json` para abrir com a gata encarando os fundos às 03:17 (CFTV/close da Bula) e só depois o resumo do Ep. 1 em 2-3 frases; `ritmo` ~0,94; novo propor/aprovar (render novo conta como tentativa nova). A legenda da CAM Quarto já anuncia "Hoje às 18h47: A gata da farmácia". Depois, produzir **sáb 19/12** (isca + protocolo).

## 16/12 (07h23): rodada da manhã da equipe (modo autônomo)
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **FURO: a faixa de ter 15/12 18h47 ficou VAZIA.** O cron das 18h31 (21h31 UTC) do `fila.yml` falhou pelo 5º dia e ninguém disparou à mão (a conferência das 18h40 de 15/12 não aconteceu). O Protocolo do Guarda-Roupa não saiu. A isca de hoje (CAM Sala, 11h47) saiu pelo cron atrasado das 07h04 UTC.
- **Correção já feita:** fila reordenada e **Fita da Ceia agendada AGORA para hoje 18h47** (`agendar` turno `tarde` às 10h25 UTC, run 49774603598; o `agendar` aceita horário futuro do mesmo dia, então não depende do cron da tarde). O Guarda-Roupa foi para sáb 19/12 18h47 (título tinha 105 caracteres; encurtado para 79). Assim, todas as legendas que anunciam o "Hoje às 18h47" continuam certas (Sótão → Janela, CAM Quarto → Turno Ep. 2, CAM Corredor → Guarda-Roupa).
- **Analista** (subagente; relatório run 49774698762): pauta em `data/pauta/2026-12-16.md`. Canal com **26.540 views (+1.352) e 85 inscritos (+3)**; o feed voltou a empurrar. Rendeu: Fita do Quintal 917 em ~20 h (melhor 1º dia de isca da semana), Fita da Pipoca 382 (+203), Protocolo do Ralo 1.084 com 13 inscritos (o que mais converte). Fracassou: CAM Garagem 4 views; Câmera do Pet Ep. 1 com 35% assistido (abriu com contexto).
- **Roteirista** (subagente, skills video-making e protocolo-analog-horror):
  - nº 73/74 `roteiros/turno_02.json` refeito: abre na Bula encarando os fundos às 03:17 e só depois o resumo do Ep. 1 em 3 frases; fecho volta à Bula (loop). 1º render (nº 73) saiu com 68 s (tomada lenta) e foi descartado; `ritmo` 1,12.
  - nº 75 `roteiros/iscas/isca_26_camcorredor.json`, **CAM Corredor 04:04** (sáb 19/12 11h47): a gata do CFTV não é a Mel; `esp_pele_corredor`; a voz da dona chama a Mel; a Mel fica no colo, ilesa. "Qual das duas é a sua gata?".
- **Revisor** (subagente): os dois PASSARAM, cada um com 2 refações (limite).
  - Turno Ep. 2: run final 49785600881, ~52 s, voz 96%. Bula grande e inteira no 1º quadro (estava cortada sob o carimbo da data); CAM 02 sempre FUNDOS; cena do colo clareada. Ressalvas pequenas: "Bula, vem cá!" mostra a Bia sem a gata logo após o close com ela no colo; o Cliente está no corredor, não "na porta".
  - CAM Corredor: run final 49788199230, ~23 s, voz 96%. Mel saiu de cima do carimbo e a legenda dos olhos. Ressalvas: um pouco acima de 20 s; a dona usa o boneco da Bia.
  - Coordenação conferiu as duas folhas de prévia: o Turno abre na gata (o problema de ontem resolvido).
- **Publicador:** vídeos nº 76 (Turno Ep. 2) e nº 77 (CAM Corredor) aprovados e na fila; Turno posto antes do Guarda-Roupa.
  - **Fila com 6 itens, cobre até sáb 19/12:** hoje 11h47 CAM Sala (saiu) + 18h47 Fita da Ceia (agendada); qui Fita do Sótão + Protocolo da Janela; sex CAM Quarto + Turno Ep. 2; sáb CAM Corredor + Protocolo do Guarda-Roupa.
- **Diretor de Arte:** sem imagem nova.
- **Mesa do Gerente:** 5 linhas novas no Histórico (nº 73 a 77 e a reordenação da fila).
- **Aviso no Telegram:** mandado (faixa vazia de 15/12 e o cron da tarde falhando).
- **Aprendizados:**
  - **O cron das 18h31 não é confiável (5 dias seguidos).** A partir de hoje, a rodada das 07h23 agenda também o principal do dia (`gh workflow run fila.yml -f acao=agendar -f turno=tarde`), já que o `agendar` sobe com horário futuro. A trava `_ja_postou` impede post duplo se o cron rodar depois.
  - Tomada de voz lenta estoura a duração: conferir a duração do render antes de mandar ao Revisor.
- **Para a rodada das 07h23 de amanhã:** 1) disparar `agendar` turno `tarde` logo cedo (Protocolo da Janela) e conferir que a isca das 11h47 (Fita do Sótão) foi agendada; 2) produzir **dom 20/12** (isca + história, a história abrindo no bicho/no gancho).

## 16/12 · Por que a faixa das 18h47 de 15/12 ficou vazia
- O cron do GitHub das 18h31 de 15/12 não rodou (o GitHub atrasa ou pula crons; o das 11h31 de hoje só rodou às 04h04) e a conferência do Publicador das 18h40 falhou por limite de uso do Claude. A das 11h47 de 15/12 saiu (Fita do Quintal); as duas de hoje (CAM Sala 11h47, Fita da Ceia 18h47) já estão agendadas.
- **Correção no `fila.yml`:** mais 4 crons de reserva (08h05, 10h05, 14h05, 17h05), turno pelo horário (antes das 12h de Brasília = isca; depois = principal, agendada ADIANTADA para as 18h47) e, se o cron chegar com a faixa passada há mais de 1 h, ele pula (não posta de madrugada nem tira da fila). A trava contra duplicado (`_ja_postou`) segue valendo.

## 16/12 (10h53): rodada de produção (Revisor + Publicador)
- **Revisor:** nenhum render novo de terror para conferir. Os renderizados de hoje (Turno Ep. 2, nº 74, run 49785600881, e CAM Corredor, nº 75, run 49788199230) já foram conferidos às 07h23 e estão na fila (nº 76 e 77). Os renders seguintes (12h49 a 13h23 UTC) são do outro canal; não mexi neles. Nada rodando. O nº 29 (longo) segue "renderizando" só no registro (saiu em 11/12).
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Publicador:** fila com 6 itens (3 iscas + 3 principais), cobre qui 17 a sáb 19/12, alternância certa (Ceia/história hoje → Janela/protocolo → Turno Ep. 2/história → Guarda-Roupa/protocolo). Nada novo para pôr na fila; nenhum roteiro pendente sem render.
- **Mesa do Gerente:** sem mudança (nada entrou na fila nesta rodada).
- **Aviso no Telegram:** não precisou.
- **Para a rodada das 07h23 de amanhã:** segue o combinado: agendar `tarde` cedo (Protocolo da Janela), conferir a isca das 11h47 (Fita do Sótão) e produzir dom 20/12 (isca + história).

## 16/12 (15h53): rodada de produção (Revisor + Publicador)
- **Revisor:** nenhum render novo de terror para conferir. Os últimos runs do `refazer-video.yml` de terror são os de hoje cedo (Turno Ep. 2, run 49785600881, e CAM Corredor, run 49788199230), já conferidos e na fila (nº 76 e 77). Os runs seguintes são do outro canal; não mexi neles. Nada rodando. Os nº 54, 71 e 73 são renders antigos que outros substituíram. O nº 29 (longo) segue "renderizando" só no registro (saiu em 11/12).
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Publicador:** a fila tem 6 itens e cobre de qui 17 a sáb 19/12 (Sótão + Janela; CAM Quarto + Turno Ep. 2; CAM Corredor + Guarda-Roupa). A Fita da Ceia de hoje, às 18h47, já está agendada; o job da thumb na hora exata está rodando. Não há roteiro pendente nem aprovado sem render.
- **Mesa do Gerente:** sem mudança (nada entrou na fila).
- **Aviso no Telegram:** não precisou.
- **Para a rodada das 07h23 de amanhã:** agendar a `tarde` cedo (Protocolo da Janela), conferir a isca das 11h47 (Fita do Sótão) e produzir dom 20/12 (isca + história).

## 17/12 (07h23): rodada da manhã da equipe (modo autônomo)
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Faixas de hoje garantidas cedo:** `agendar` manhã (run 50030965325) → **Fita do Sótão 01:09** às 11h47; `agendar` tarde (run 50031698194) → **Protocolo da Janela** às 18h47. Não depende do cron da tarde.
- **Analista** (subagente; relatório run 50031028412): pauta em `data/pauta/2026-12-17.md`. Canal com 26.715 views (+175) e 86 inscritos (+1).
  - Rendeu: **A Fita da Ceia de 1996, 1.069 views em < 1 dia** (melhor 1º dia de história do canal). Pipoca: 48% assistido, 0 inscritos. Protocolo do Ralo segue o que mais converte (14 inscritos).
  - Fracassou: **CAM Sala 02:14, 9 views** (título abria com "noite de Natal" e não com o bicho; árvore no CFTV sem cara de fita). Atenção ao cachorro: se a CAM Quarto (sex) ficar abaixo de 50 views, cachorro vira risco.
- **Roteirista** (subagente, skills video-making e protocolo-analog-horror):
  - nº 78 `roteiros/iscas/isca_27_baba.json`, **Babá Eletrônica 03:03** (dom 20/12 11h47): a gata encara o armário do quarto vazio do bebê; a voz chama pela babá; virada: a gata está no colo e mesmo assim sai um miado da babá. O bebê dorme com os pais, nunca em risco. `poco_sorriso` com `som_especial: false`.
  - nº 79 `roteiros/ceia_1997.json`, **A Fita da Ceia, 1997** (Fitas de Natal Ep. 2, dom 20/12 18h47): abre no gato chiando para o lugar vazio (NATAL 1997 | 23:58); prato a mais para o vô; `esp_assobiador`; loop no gato.
- **Revisor** (subagente): os dois PASSARAM com 1 refação cada.
  - Babá: run final 50036320780, 21 s, voz 94%. Refeito porque a gata saía minúscula sob o relógio na cena 5 e o 1º render deu 24 s. Ressalvas: "creepy humming" trouxe um drone, não alguém cantarolando; legenda encosta nos dentes do close.
  - Ceia 1997: run final 50038067107, 50 s, voz 94%. Refeito porque o carimbo mostrava DEZ 24 1996 nas cenas de 1997 (`data_fita` agora na cena 5). Ressalva: cozinha em 7 de 17 cenas (três arquivos diferentes).
  - Coordenação conferiu a folha da Ceia: abre no gato com o carimbo certo.
- **Publicador:** vídeos nº 80 (Babá) e nº 81 (Ceia 1997) aprovados e na fila. Legenda da Babá trocou "cantarolou Noite Feliz" por "murmúrio grave" (o som não entrega canção). **Fila com 6 itens, cobre até dom 20/12:** sex CAM Quarto + Turno Ep. 2; sáb CAM Corredor + Guarda-Roupa; dom Babá + Ceia 1997.
- **Diretor de Arte:** sem imagem faltando. Prompt opcional para a série (`ceia_mesa_ponta`, mesa de ceia com cadeira vazia na cabeceira) guardado no relatório do Roteirista; não é urgente.
- **Mesa do Gerente:** 4 linhas novas no Histórico (nº 78 a 81).
- **Aviso no Telegram:** não mandado (sem faixa vazia, sem problema).
- **Aprendizados:**
  - Em fita VHS com dois anos, ponha `data_fita` na primeira cena de cada ano: a data da cena anterior vale nas seguintes.
  - Busca de som "creepy humming" não traz cantarolar; não prometa canção no texto sem conferir o som.
  - Natal entra pelo carimbo da fita ou som, não pela decoração; título começa pelo bicho.
- **Para a rodada das 07h23 de amanhã:** 1) `agendar` manhã (CAM Quarto) e tarde (Turno Ep. 2) logo cedo; 2) produzir **seg 21/12** (isca + protocolo; ideias do Analista: Fita do Embrulho 1991 e Protocolo do Pisca-Pisca); 3) olhar os números da CAM Quarto (risco do cachorro).

## 17/12 (10h53): rodada de produção (Revisor + Publicador)
- **Revisor:** nenhum render novo de terror para conferir. Os últimos runs de terror do `refazer-video.yml` (Babá, run 50036320780, e Ceia 1997, run 50038067107) já foram conferidos às 07h23 e estão na fila (nº 80 e 81). Os runs seguintes (12h58 a 13h17 UTC) são do outro canal; não mexi neles. Nada rodando. Os nº 54, 71 e 73 são renders antigos que outros substituíram. O nº 29 (longo) segue "renderizando" só no registro (saiu em 11/12).
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Publicador:** a fila tem 6 itens e cobre sex 18 a dom 20/12 (CAM Quarto + Turno Ep. 2; CAM Corredor + Guarda-Roupa; Babá + Ceia 1997). Alternância certa (hoje protocolo → sex história → sáb protocolo → dom história). As duas faixas de hoje já foram agendadas cedo. Não há roteiro pendente nem aprovado sem render.
- **Mesa do Gerente:** sem mudança (nada entrou na fila nesta rodada).
- **Aviso no Telegram:** não precisou.
- **Para a rodada das 07h23 de amanhã:** segue o plano da manhã (agendar CAM Quarto e Turno Ep. 2 cedo; produzir seg 21/12, isca + protocolo; olhar a CAM Quarto).

## 17/12 (15h53): rodada de produção (Revisor + Publicador)
- **Revisor:** nenhum render novo de terror para conferir. Os últimos runs de terror do `refazer-video.yml` (Babá, run 50036320780, e Ceia 1997, run 50038067107) já foram conferidos às 07h23 e estão na fila (nº 80 e 81). Os runs seguintes são do outro canal; não mexi neles. Nada rodando. O nº 29 (longo) segue "renderizando" só no registro (saiu em 11/12).
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Publicador:** as duas faixas de hoje estão agendadas (Fita do Sótão 11h47, Protocolo da Janela 18h47; o job da thumb na hora exata está rodando). A fila tem 6 itens e cobre sex 18 a dom 20/12 (CAM Quarto + Turno Ep. 2; CAM Corredor + Guarda-Roupa; Babá + Ceia 1997). Não há roteiro pendente nem aprovado sem render.
- **Mesa do Gerente:** sem mudança (nada entrou na fila).
- **Aviso no Telegram:** não precisou.
- **Para a rodada das 07h23 de amanhã:** agendar CAM Quarto e Turno Ep. 2 cedo; produzir seg 21/12 (isca + protocolo); olhar os números da CAM Quarto (risco do cachorro).

## 18/12 (15h53): rodada de produção (Revisor + Publicador)
- **Achado:** a rodada da manhã disparou os renders de seg 21/12 (nº 83 Pisca-Pisca e nº 84 Embrulho, refação 1 do nº 82) mas parou antes da revisão e do diário; a rodada das 10h53 também não deixou registro. A fila estava com 4 itens (só até dom 20/12).
- **Revisor:**
  - **Protocolo do Pisca-Pisca** (nº 83, run 50282900871): PASSOU de primeira. Voz Enceladus (alerta, Gemini), tomada 96%, 47 s, 18 cenas, `janela_poco` no susto com o texto acima do rosto, gato só assustado/sentado. Folha no mesmo padrão do Protocolo da Janela.
  - **Fita do Embrulho 1991** (nº 84): o render 2 (run 50281643899, 19 s, voz 98%) FALHOU: a legenda do VHS (altura fixa 0,70) passava em cima da cara do gato no 1º quadro, das orelhas do gato no colo e da palavra ASSISTINDO da etiqueta, que é a virada. **Correção:** campo novo de cena `legenda_y` em `src/vhs.py` (padrão 0,70, nada muda nos outros vídeos), testado com quadro de prova local; na isca, 0,80 na cena 1, 0,09 na cena 5 e 0,25 na etiqueta. Refação 2 (run 50365840701): 20 s, voz 98%, legenda fora do rosto e da etiqueta. PASSOU. Ressalva: o gato do 1º quadro é um close bem grande, na frente do presente.
- **Publicador:** título do Pisca-Pisca tinha 108 caracteres (o YouTube corta em 100 e o `#shorts` sumia) → "Se o seu gato chiar pro pisca-pisca que respira... não tire da tomada 🐈 #shorts" (79). Vídeos nº 85 (Pisca-Pisca, seg 21/12 18h47) e nº 86 (Embrulho, seg 21/12 11h47) propostos e aprovados. **Fila com 6 itens, cobre sáb 19 a seg 21/12:** CAM Corredor + Guarda-Roupa; Babá + Ceia 1997; Embrulho + Pisca-Pisca. Alternância certa (dom história → seg protocolo).
- **Vetos do Vitor:** nenhum (nada com status "refazer"). O nº 29 (longo) segue "renderizando" só no registro (saiu em 11/12).
- **Mesa do Gerente:** 3 linhas novas no Histórico (roteiros nº 83/84, vídeos nº 85 e 86).
- **Aviso no Telegram:** não mandado (sem faixa vazia, sem problema para o Vitor resolver).
- **Aprendizado:** em VHS, confira onde a legenda (0,70 da altura) cai em cima de rosto ou de texto da virada; use `legenda_y` na cena (ex.: 0,25 em cima, 0,80 embaixo, acima do carimbo da data). Título do YouTube: no máximo 100 caracteres contando o `#shorts`.
- **Para a rodada das 07h23 de amanhã:** agendar CAM Corredor e Guarda-Roupa cedo; produzir **ter 22/12** (isca + história); conferir se a rodada chega até o diário.

## 19/12 (07h23): rodada da manhã da equipe (modo autônomo)
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Faixa de hoje garantida cedo:** `agendar` tarde (run 50475975348) → **Protocolo do Guarda-Roupa** às 18h47. A isca das 11h47 (CAM Corredor 04:04) já tinha sido agendada pelo cron das 00h45 UTC.
- **Analista** (subagente; relatório run 50476011803): pauta em `data/pauta/2026-12-19.md`. Canal com **29.172 views (+994) e 90 inscritos (+1)**.
  - Rendeu: Protocolo da Janela 1.015 em 2 dias (ritmo do Ralo; protocolo com gato segue o que mais traz inscritos). Fita da Ceia 1996 1.072 (quase tudo do feed), mas só 33,5% assistido: o tema chama, a história não segura.
  - Fracassou: **Turno da Madrugada Ep. 2, 43 views em ~15 h** (Ep. 1 fez 562) → **Ep. 3 em pausa**. CAM Quarto (cachorro) 62 em ~22 h: passou da linha de 50, mas as 2 últimas iscas CFTV com cachorro somam 77. O Guarda-Roupa (cachorro) de hoje fecha o teste. Fita do Sótão parada em 320.
  - Hipótese do dia 18 fraco: os dois títulos abriam pela hora ("2h51:", "3h17:"). Os que passam de mil abrem no bicho ou em "Se o seu gato...".
- **Roteirista** (subagente, skills video-making e protocolo-analog-horror):
  - nº 87 `roteiros/iscas/isca_29_telefone.json`, **Fita do Telefone 1994** (ter 22/12 11h47): a gata chia para o telefone; a secretária grava "Feliz Natal, filho... abre a porta"; `esp_tiago_vidro` no olho mágico; virada: a voz era do pai, que estava filmando calado. "Você atenderia?".
  - nº 88 `roteiros/ceia_1998.json`, **A Fita da Véspera, 1998** (Fitas de Natal Ep. 3, ter 22/12 18h47): fita de Natal para o tio Beto; o tio liga em janeiro: "quem é o homem atrás da câmera?"; `esp_cliente_porta` em close fechado (sem farmácia); loop no gato.
- **Revisor** (subagente):
  - Telefone: PASSOU de primeira. Run 50476844416, 20 s, voz 98%.
  - Véspera 1998: 2 refações (limite). 1º render 41 s e voz 89% (Roteirista: "tava"→"estava", ritmo 1,25). 2º render (53 s, 96%) reprovado: legenda nos olhos do gato no 1º quadro e no fecho, virada em `escada_cima` quase preta, e "TAVA" na tela contra "estava" na voz. Corrigido (legenda_y 0,30, `escritorio` na virada, close mais fechado). Final: run 50480472157, 45 s, voz 93%.
  - Coordenação conferiu a folha da Véspera: abre no gato com o carimbo NATAL 1998, susto legível, loop certo.
- **Publicador:** vídeos nº 89 (Telefone) e nº 90 (Véspera 1998) aprovados e na fila. Legenda da isca agora anuncia "Hoje às 18h47: A Fita da Véspera, 1998." e ganhou `#natal`. Ordem da fila acertada (Embrulho antes do Pisca-Pisca; só visual, o `fila.py` escolhe pelo tipo).
  - **Fila com 6 itens, cobre dom 20 a ter 22/12:** Babá + Ceia 1997; Embrulho + Pisca-Pisca; Telefone + Véspera 1998.
- **Diretor de Arte:** sem imagem faltando.
- **Mesa do Gerente:** 3 linhas novas no Histórico (roteiros nº 87/88, vídeos nº 89 e 90).
- **Aviso no Telegram:** não mandado (sem faixa vazia, sem problema).
- **Ressalvas:** a busca de sons trocou "cold wind howling" por "Skoda passing by" e "low eerie drone hit" por "engine noise" na isca do Telefone; ninguém ouviu. O rosto do olho mágico é o boneco do Tiago e o homem da Véspera é o do Cliente das 3h17, ambos sem nome. A Véspera ficou com 45 s, no piso.
- **Aprendizados:**
  - Título começa pelo bicho, nunca pela hora.
  - Em VHS com close de gato, a legenda a 0,80 cai nos olhos; use 0,30 (entre o carimbo e o rosto).
  - Texto na tela tem que bater palavra por palavra com a narração ("tava" x "estava").
  - Respiração e canto não vêm da busca de sons: não construa a virada em cima deles.
- **Para a rodada das 07h23 de amanhã:** 1) agendar Babá (manhã) e Ceia 1997 (tarde) cedo; 2) produzir **qua 23/12** (isca + protocolo; protocolo com gato é o que converte); 3) olhar o Guarda-Roupa (teste do cachorro) e a largada da Ceia 1997 (< 300 no 1º dia = Fitas de Natal sai sem selo de série).

## 19/12 (10h53): rodada de produção (Revisor + Publicador)
- **Revisor:** nenhum render novo de terror para conferir. Os renders de hoje (Fita do Telefone 1994, run 50476844416, e A Fita da Véspera, 1998, run 50480472157) já foram conferidos às 07h23 e estão na fila (nº 89 e 90). Os runs seguintes do `refazer-video.yml` (12h46 a 13h39 UTC) são todos do outro canal; não mexi neles. Nada rodando. Os nº 54, 71, 73 e 82 são renders antigos que outros substituíram. O nº 29 (longo) segue "renderizando" só no registro (saiu em 11/12).
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Publicador:** as duas faixas de hoje já estão garantidas (CAM Corredor 11h47; Protocolo do Guarda-Roupa 18h47, agendado às 07h23). A fila tem 6 itens e cobre dom 20 a ter 22/12 (Babá + Ceia 1997; Embrulho + Pisca-Pisca; Telefone + Véspera 1998). Alternância certa (sáb protocolo → dom história → seg protocolo → ter história). Não há roteiro pendente nem aprovado sem render.
- **Mesa do Gerente:** sem mudança (nada entrou na fila nesta rodada).
- **Aviso no Telegram:** não precisou.
- **Para a rodada das 07h23 de amanhã:** segue o plano da manhã (agendar Babá e Ceia 1997 cedo; produzir qua 23/12, isca + protocolo com gato; olhar o Guarda-Roupa e a largada da Ceia 1997).

## 19/12 (15h53): rodada de produção (Revisor + Publicador)
- **Revisor:** nenhum render novo de terror. Os últimos runs do `refazer-video.yml` (13h12 a 13h39 UTC) são todos do outro canal; não mexi neles. Nada rodando. Telefone (nº 89) e Véspera 1998 (nº 90) já conferidos às 07h23 e na fila. O nº 29 (longo) segue "renderizando" só no registro (saiu em 11/12).
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Publicador:** fila sem mudança, 6 itens, cobre dom 20 a ter 22/12 (Babá + Ceia 1997; Embrulho + Pisca-Pisca; Telefone + Véspera 1998). Faixa das 18h47 de hoje já agendada (Protocolo do Guarda-Roupa). Não há roteiro pendente nem aprovado sem render.
- **Mesa do Gerente:** sem mudança (nada entrou na fila).
- **Aviso no Telegram:** não precisou.
- **Para a rodada das 07h23 de amanhã:** segue o plano (agendar Babá e Ceia 1997 cedo; produzir qua 23/12, isca + protocolo com gato; olhar o Guarda-Roupa e a largada da Ceia 1997).

## 20/12 (07h23): rodada da manhã da equipe (modo autônomo)
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Faixas de hoje garantidas cedo:** o cron das 23h56 UTC pulou (faixa passada). `agendar` manhã (run 50613053609) → **Babá Eletrônica 03:03** às 11h47; `agendar` tarde (run 50613207050) → **A Fita da Ceia, 1997** às 18h47.
- **Analista** (subagente; relatório run 50613384435): pauta em `data/pauta/2026-12-20.md`. Canal com **29.602 views (+430) e 91 inscritos (+1)**, 53 vídeos. O crescimento caiu (+994 no dia anterior).
  - **Teste do cachorro encerrado: o cachorro sai.** Protocolo do Guarda-Roupa 33 views em ~13 h, contra 887 da Janela (gato) no 1º dia; CAM Quarto 111, CAM Sala 15.
  - **Título que abre na hora perde:** CAM Corredor ("4h04:", gata) 210 em ~20 h; Turno Ep. 2 em 58 (Ep. 3 segue em pausa).
  - Fita do Sótão: melhor retenção da semana (76,4% assistido, 1º seg 1,42), mas 325 views; o título repetia o molde do Porão. Ceia 1996 estável em 1.073 (33,6%).
- **Roteirista** (subagente, skills video-making e protocolo-analog-horror):
  - nº 91 `roteiros/iscas/isca_30_porta.json`, **Fita da Porta 1995** (qua 23/12 11h47): VHS DEZ 23 1995; a gata se arrepia na porta, a campainha toca duas vezes e não há ninguém; a gata olha pro teto: a Pisadeira (`esp_pisadeira`) no telhado; virada: os braços dela alcançavam a campainha. Puxa o protocolo da noite.
  - nº 92 `roteiros/protocolo_14_campainha.json`, **Protocolo da Campainha** (qua 23/12 18h47): olho mágico uma vez só; não responder ao nome; "feliz Natal" com voz de alguém da casa → conte quem dorme; não tire o gato do esconderijo. `esp_tiago_campainha` na regra 1; fecho "Você acabou de olhar duas vezes" (loop).
- **Revisor** (subagente): os dois PASSARAM na refação 1.
  - Porta: 1º render (run 50614187601) reprovado: virada só falada sobre a casa vazia, gata pequena no corredor, som do teto era motor. Corrigido (close nas garras da Pisadeira, `foco` na gata, passos rangendo). Final: run 50615604080, 19 s, voz 98%.
  - Campainha: 1º render (run 50614937668) reprovado: a busca "sleigh bells jingle" trouxe **"Ho Ho Ho, Merry Christmas!"** (voz em inglês). Trocado por "small bell jingle" do cache. Final: run 50616138059, 48 s, voz alerta 99%.
  - Coordenação conferiu as duas folhas: gancho na gata com NATAL 1995, susto legível; protocolo no padrão da Janela.
- **Publicador:** vídeos nº 93 (Porta) e nº 94 (Campainha) propostos e aprovados. **Fila com 6 itens, cobre seg 21 a qua 23/12:** Embrulho + Pisca-Pisca; Telefone + Véspera 1998; Porta + Campainha. Alternância certa (ter história → qua protocolo).
- **Diretor de Arte:** sem imagem faltando. Nota: `esp_gravador` e `esp_lia_cilios` (citadas como livres) não existem em `cenarios.json`.
- **Mesa do Gerente:** 3 linhas novas no Histórico (roteiros nº 91/92, vídeos nº 93 e 94).
- **Aviso no Telegram:** não mandado (sem faixa vazia, sem problema).
- **Ressalvas:** o rosto do Tiago aparece no olho mágico em ter 22 (Telefone) e qua 23 (Campainha), dois dias seguidos; não há outro rosto de olho mágico no banco. O plano do menino com a gata no colo também se repete em ter e qua. Ninguém ouviu os MP4 (o proxy bloqueia os artefatos); os sons foram julgados pelo nome no log.
- **Aprendizados:**
  - Busca de som "sleigh bells" traz voz de Papai Noel em inglês: use o sininho do cache ("small bell jingle").
  - Virada não pode ser só falada: o que a narração revela tem que estar na imagem.
  - Título com molde repetido derruba até vídeo que segura bem (Sótão). Verbo novo no gato a cada título.
- **Para a rodada das 07h23 de amanhã:** 1) agendar Embrulho (manhã) e Pisca-Pisca (tarde) cedo; 2) produzir **qui 24/12** (isca + história, véspera de Natal); 3) ver a largada da Ceia 1997 (< 300 no 1º dia = Véspera 1998 sai sem selo de série); 4) pedir ao Diretor de Arte um rosto novo de olho mágico se o recurso continuar.

## 20/12 (10h53): rodada de produção (Revisor + Publicador)
- **Revisor:** nenhum render novo de terror para conferir. Os renders de hoje (Fita da Porta 1995, run 50615604080, e Protocolo da Campainha, run 50616138059) já foram conferidos às 07h23 e estão na fila (nº 93 e 94). Os runs seguintes do `refazer-video.yml` (12h56 a 13h26 UTC) são todos do outro canal; não mexi neles. Nada rodando. Os nº 54, 71, 73 e 82 são renders antigos que outros substituíram. O nº 29 (longo) segue "renderizando" só no registro (saiu em 11/12).
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Publicador:** as faixas de hoje já estão agendadas (Babá Eletrônica 11h47; A Fita da Ceia, 1997 18h47). A fila tem 6 itens e cobre seg 21 a qua 23/12 (Embrulho + Pisca-Pisca; Telefone + Véspera 1998; Porta + Campainha). Não há roteiro pendente nem aprovado sem render.
- **Mesa do Gerente:** sem mudança (nada entrou na fila nesta rodada).
- **Aviso no Telegram:** não precisou.
- **Para a rodada das 07h23 de amanhã:** segue o plano (agendar Embrulho e Pisca-Pisca cedo; produzir qui 24/12, isca + história de véspera de Natal; ver a largada da Ceia 1997; rosto novo de olho mágico com o Diretor de Arte).

## 20/12 (15h53): rodada de produção (Revisor + Publicador)
- **Revisor:** nenhum render novo de terror. O último run de terror do `refazer-video.yml` é o Protocolo da Campainha (run 50616138059, já na fila como nº 94); os seguintes (12h56 a 13h26 UTC) são do outro canal e não mexi neles. Nada rodando. Os nº 54, 71, 73 e 82 são renders antigos já substituídos; o nº 29 (longo) segue "renderizando" só no registro (saiu em 11/12).
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Publicador:** faixas de hoje já agendadas (Babá Eletrônica 11h47; A Fita da Ceia, 1997 18h47). Fila com 6 itens, cobre seg 21 a qua 23/12 (Embrulho + Pisca-Pisca; Telefone + Véspera 1998; Porta + Campainha). Sem roteiro pendente ou aprovado sem render.
- **Mesa do Gerente:** sem mudança (nada entrou na fila). **Telegram:** não precisou.
- **Para a rodada das 07h23 de amanhã:** agendar Embrulho e Pisca-Pisca cedo; produzir qui 24/12 (isca + história de véspera de Natal); ver a largada da Ceia 1997; rosto novo de olho mágico com o Diretor de Arte.

## 21/12 (07h23): rodada da manhã da equipe (modo autônomo)
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Faixas de hoje:** a Fita do Embrulho 1991 já tinha sido agendada pelo cron das 00h33 UTC (11h47). `agendar` tarde (run 50779781201) → **Protocolo do Pisca-Pisca** às 18h47.
- **Analista** (subagente; relatório run 50779843544): pauta em `data/pauta/2026-12-21.md`. Canal com **29.844 views (+242) e 92 inscritos (+1)**. O crescimento diário cai há 4 dias: +1.463, +994, +430, +242.
  - **Ceia 1997: 39 views em ~13 h** (a Ceia 1996 fez 1.069 no mesmo tempo) → abaixo de 300, a regra vale: **Véspera 1998 sai sem selo de série**.
  - Babá 03:03: 54 em ~20 h. Guarda-Roupa: 69 em ~37 h (cachorro confirmado fora). CAM Corredor parou em 220. Fita do Sótão parou em 325 com a melhor retenção do mês (76,1%). Janela 1.049 (59,5%, 4 inscritos).
  - **Leitura:** 6 posts seguidos abaixo de 230, inclusive com gato; a queda não é só do cachorro. Títulos repetiam molde ("chiar" em Embrulho, Pisca-Pisca, Telefone e Véspera); título de continuação não abre; a história perde metade do público entre 5 e 8 s.
- **Publicador (fila já existente):** tirado "Fitas de Natal, Ep. 3" da legenda da Véspera 1998 (roteiro e item da fila). Títulos de ter 22 sem "chiar": Telefone → "A gata fugiu do telefone tocando... a secretária eletrônica gravou a voz de quem filmava 📼 #shorts"; Véspera → "O gato bufava pra janela da cozinha... a fita de Natal gravou alguém a mais 📼 #shorts".
- **Roteirista** (subagente, skill video-making):
  - nº 95 `roteiros/iscas/isca_31_escada.json`, **Fita da Escada 1993** (qui 24/12 11h47): as crianças esperam o Papai Noel no alto da escada; o gato não deixa descer; passos na sala; "lá embaixo, alguém olhou pra cima" (`esp_cliente_balcao2`); virada às 03:02: ele ainda esperava lá embaixo. Puxa a história da noite. 3 renders (virada invisível; 26 s).
  - nº 96 `roteiros/missa_do_galo_1989.json`, **A Fita da Missa do Galo, 1989** (qui 24/12 18h47): a família foi à missa e deixou a câmera ligada; às 00h41 "a gente" entra rindo baixinho; a de verdade só chegou à 1h30 e a porta estava trancada por dentro; homem na porta do fundo (`esp_cliente_estoque`); gato escondido e ileso; loop no 1º quadro. Avulsa.
- **Revisor** (subagente): os dois PASSARAM na refação 1.
  - Escada: legenda da virada em 0,76 (estava em cima do "03:02"), escada com foco 1,3 (estava quase preta). Final: run 50787533810, 24 s, voz 97%.
  - Missa do Galo: carimbo junto em uma linha "NATAL 1989 - 00:41" (estava borrado). Final: run 50788616726, 58 s, voz 96%.
  - Coordenação conferiu as duas folhas: isca abre no gato com NATAL 1993; história legível, virada na imagem.
- **Publicador:** vídeos nº 97 (Escada) e nº 98 (Missa do Galo) propostos e aprovados. **Fila com 6 itens, cobre ter 22 a qui 24/12:** Telefone + Véspera 1998; Porta + Campainha; Escada + Missa do Galo. Alternância certa (qua protocolo → qui história).
- **Diretor de Arte:** sem imagem faltando.
- **Mesa do Gerente:** 3 linhas novas no Histórico (roteiros nº 95/96, vídeos nº 97 e 98).
- **Aviso no Telegram:** não mandado (sem faixa vazia, sem problema para o Vitor resolver).
- **Ressalvas:** terceiro dia seguido com rosto da farmácia (Cliente das 3h17 / encapuzado), sempre sem nome. Na isca, o susto e a virada usam a mesma cena especial. Na história, uma cena de corredor é bem escura e o 1º quadro (olhos do gato no escuro) é discreto como gancho. Sons de busca sem nome em parte; ninguém ouviu os MP4.
- **Aprendizados:**
  - O banco não tem figura de gorro/saco nem família no sofá: tema que depende de figura nova precisa do Diretor de Arte antes.
  - Carimbo VHS em duas linhas (título + hora) borra; junte em uma linha.
  - Verbo do gato no título: já usados chiar, se arrepiar, encarar, bufar, fugir, não deixar, se esconder.
- **Para a rodada das 07h23 de amanhã:** 1) agendar Telefone (manhã) e Véspera 1998 (tarde) cedo; 2) produzir **sex 25/12** (isca + protocolo com gato; dia de Natal); 3) ver os números de Embrulho e Pisca-Pisca; 4) com a queda de 4 dias, testar gancho mais forte nos 2 primeiros segundos das histórias (ameaça na imagem antes de 3 s) e pedir ao Diretor de Arte um rosto/antagonista novo para sair do rodízio da farmácia.

## 21/12 (10h53): rodada de produção (Revisor + Publicador)
- **Revisor:** nenhum render novo de terror para conferir. Os renders de hoje (Fita da Escada 1993, run 50787533810, e A Fita da Missa do Galo, 1989, run 50788616726) já foram conferidos na rodada das 07h23 e estão na fila (nº 97 e 98). Os runs seguintes do `refazer-video.yml` (12h48 a 13h05 UTC) são do outro canal; não mexi neles. Nada rodando. Os itens de roteiro "renderizado" antigos já têm vídeo na fila ou foram substituídos. O nº 29 (longo) segue "renderizando" só no registro (saiu em 11/12).
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Publicador:** faixas de hoje já agendadas (Fita do Embrulho 1991 11h47; Protocolo do Pisca-Pisca 18h47). Fila com 6 itens, cobre ter 22 a qui 24/12 (Telefone + Véspera 1998; Porta + Campainha; Escada + Missa do Galo). Alternância certa. Sem roteiro pendente ou aprovado sem render.
- **Mesa do Gerente:** sem mudança (nada novo entrou na fila nesta rodada). **Telegram:** não precisou.
- **Para a rodada das 07h23 de amanhã:** segue o plano da manhã (agendar Telefone e Véspera 1998 cedo; produzir sex 25/12, isca + protocolo com gato; ver Embrulho e Pisca-Pisca; gancho mais forte nos 2 primeiros segundos; rosto novo com o Diretor de Arte).

## 21/12 (15h53): rodada de produção (Revisor + Publicador)
- **Revisor:** nenhum render novo de terror. O último run de terror do `refazer-video.yml` é A Fita da Missa do Galo, 1989 (run 50788616726, já na fila como nº 98); os seguintes (12h48 a 13h05 UTC) são do outro canal e não mexi neles. Nada rodando. O nº 29 (longo) segue "renderizando" só no registro (saiu em 11/12); o nº 2 "revisado" é antigo (19/11).
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Publicador:** faixas de hoje já agendadas (Fita do Embrulho 1991 11h47; Protocolo do Pisca-Pisca 18h47). Fila com 6 itens, cobre ter 22 a qui 24/12 (Telefone + Véspera 1998; Porta + Campainha; Escada + Missa do Galo). Sem roteiro pendente ou aprovado sem render.
- **Mesa do Gerente:** sem mudança (nada entrou na fila nesta rodada). **Telegram:** não precisou.
- **Para a rodada das 07h23 de amanhã:** segue o plano (agendar Telefone e Véspera 1998 cedo; produzir sex 25/12, isca + protocolo com gato; ver Embrulho e Pisca-Pisca; gancho mais forte nos 2 primeiros segundos; rosto novo com o Diretor de Arte).

## 22/12 (07h23): rodada da manhã da equipe (modo autônomo)
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Faixas de hoje garantidas cedo:** `agendar` manhã (run 51033383775) → **Fita do Telefone 1994** às 11h47; `agendar` tarde (run 51033686455) → **A Fita da Véspera, 1998** às 18h47.
- **Analista** (subagente; relatório run 51033758819): pauta em `data/pauta/2026-12-22.md`. Canal com **30.077 views (+233) e 95 inscritos (+3)** (contador atrasado).
  - **Protocolo do Pisca-Pisca: 982 views em ~13 h**, no ritmo da Ceia 1996 (1.069) e acima da Janela (887 no 1º dia). O molde "Se o seu gato... não..." reabriu o feed.
  - Embrulho 1991: 196 em ~20 h (3,6× a Babá, mas fraco). Ceia 1997: 39 em 13 h, 82 em 37 h → fracasso confirmado (título de sequência não abre).
  - CAM Corredor: 79,8% assistido e parou em 226 → hora na frente do título derruba até isca que segura.
- **Roteirista** (subagente, skills video-making e protocolo-analog-horror):
  - nº 99 `roteiros/iscas/isca_32_parede.json`, **Fita da Parede 1992** (sex 25/12 11h47): NATAL 1992 - 05:58; a gata arranha a parede e algo arranha de volta no mesmo ritmo; virada às 06:02: o Abismo de pé dentro da parede (`parede_dentro`); gata foge ilesa; puxa o protocolo da noite. Sem cena especial (as livres estavam no rodízio).
  - nº 100 `roteiros/protocolo_15_fita_natal.json`, **Protocolo da Fita de Natal** (sex 25/12 18h47): 4 regras (não pausar nem rebobinar; olhar só pra TV; contar quem está no sofá; tirar da tomada); susto REC → `esp_moradora` no corredor; gato encolhido no tapete, ileso; fecho em loop. Título no molde do Pisca-Pisca, verbo novo "sair".
- **Revisor** (subagente): os dois PASSARAM na refação 1.
  - Parede: 1º render (run 51035509672) reprovado: a busca "scratching wood" trouxe som de **cortar lenha** (3×, inclusive no gancho) e o miado era "Cat scared at vet" (risco de fala). Trocados por sons do cache. Final: run 51038144975, 22 s, voz 100%.
  - Fita de Natal: 1º render (run 51036830443) reprovado: fala "conte o sofá da fita" estranha, gato cortado sob a legenda, sussurro "Phantoms' Whispers" com risco de inglês. Final: run 51039334160, 49 s, voz alerta 97%, 19 cenas.
  - Coordenação conferiu as duas folhas: carimbo legível, virada na imagem, gato ileso nos dois.
- **Publicador:** vídeos nº 101 (Parede) e nº 102 (Fita de Natal) propostos e aprovados. **Fila com 6 itens, cobre qua 23 a sex 25/12:** Porta + Campainha; Escada + Missa do Galo; Parede + Fita de Natal. Alternância certa (qui história → sex protocolo).
- **Diretor de Arte:** sem imagem faltando.
- **Mesa do Gerente:** 3 linhas novas no Histórico (roteiros nº 99/100, vídeos nº 101 e 102).
- **Aviso no Telegram:** não mandado (sem faixa vazia, sem problema).
- **Ressalvas:** na isca a ameaça entra ~3,5 s e a cena dentro da parede é escura (legível); no protocolo a ameaça na imagem entra ~3,7 s. Ninguém ouviu os MP4 (proxy bloqueia); sons julgados pelo nome no log. A trilha dos protocolos é sempre a mesma.
- **Aprendizados:**
  - Buscas de som com "wood" trazem lenha/serra: para arranhão use "Wood Surface Scratching" do cache. Miado: evite resultados com "vet" (gente falando).
  - O molde "Se o seu gato... não..." é o que mais abre hoje (Pisca-Pisca 982 em 13 h): manter nos protocolos, com verbo novo a cada vez.
- **Para a rodada das 07h23 de amanhã:** 1) agendar Porta (manhã) e Campainha (tarde) cedo; 2) produzir **sáb 26/12** (isca + história; pós-Natal, sem selo de sequência e sem hora na frente do título); 3) ver Telefone e Véspera 1998; 4) gancho com ameaça antes de 3 s; rosto/antagonista novo com o Diretor de Arte se o rodízio continuar.

## 22/12 (10h53): rodada de produção (Revisor + Publicador)
- **Revisor:** nenhum render novo de terror para conferir. Os renders de hoje (Fita da Parede 1992, run 51038144975, e Protocolo da Fita de Natal, run 51039334160) já foram conferidos na rodada das 07h23 e estão na fila (nº 101 e 102). Os runs seguintes do `refazer-video.yml` (12h49 a 13h42 UTC) são do outro canal; não mexi neles. Nada rodando. Os roteiros "renderizado" antigos já têm vídeo na fila ou foram substituídos. O nº 29 (longo) segue "renderizando" só no registro (saiu em 11/12).
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Publicador:** faixas de hoje já agendadas (Fita do Telefone 1994 11h47; A Fita da Véspera, 1998 18h47). Fila com 6 itens, cobre qua 23 a sex 25/12 (Porta + Campainha; Escada + Missa do Galo; Parede + Fita de Natal). Alternância certa. Sem roteiro pendente ou aprovado sem render.
- **Mesa do Gerente:** sem mudança (nada novo entrou na fila nesta rodada). **Telegram:** não precisou.
- **Para a rodada das 07h23 de amanhã:** segue o plano da manhã (agendar Porta e Campainha cedo; produzir sáb 26/12, isca + história pós-Natal, sem selo de sequência e sem hora na frente do título; ver Telefone e Véspera 1998; ameaça antes de 3 s; rosto novo com o Diretor de Arte).

## 22/12 (15h53): rodada de produção (Revisor + Publicador)
- **Revisor:** nenhum render novo de terror. O último run de terror do `refazer-video.yml` é o Protocolo da Fita de Natal (run 51039334160, já na fila como nº 102); os seguintes (12h59 a 13h42 UTC) são do outro canal e não mexi neles. Nada rodando. Os roteiros "renderizado" antigos já têm vídeo na fila ou foram substituídos; o nº 29 (longo) segue "renderizando" só no registro (saiu em 11/12).
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Publicador:** faixas de hoje já agendadas (Fita do Telefone 1994 11h47; A Fita da Véspera, 1998 18h47). Fila com 6 itens, cobre qua 23 a sex 25/12 (Porta + Campainha; Escada + Missa do Galo; Parede + Fita de Natal). Alternância certa. Sem roteiro pendente ou aprovado sem render.
- **Mesa do Gerente:** sem mudança (nada entrou na fila nesta rodada). **Telegram:** não precisou.
- **Para a rodada das 07h23 de amanhã:** segue o plano (agendar Porta e Campainha cedo; produzir sáb 26/12, isca + história pós-Natal, sem selo de sequência e sem hora na frente do título; ver Telefone e Véspera 1998; ameaça antes de 3 s; rosto novo com o Diretor de Arte).

## 23/12 (07h23): rodada da manhã da equipe (modo autônomo)
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Faixas de hoje:** a Fita da Porta 1995 já tinha sido agendada pelo cron da madrugada (11h47). `agendar` tarde (run 51308719549) → **Protocolo da Campainha** às 18h47.
- **Analista** (subagente; relatório run 51308789643): pauta em `data/pauta/2026-12-23.md`. Canal com **31.434 views (+1.357, mas ~950 disso é o contador recuperando atraso; nos vídeos foram ~+400) e 95 inscritos (=)**.
  - Fita do Telefone 1994: 171 em ~20 h (igual ao Embrulho). Véspera 1998: 60 em ~13 h (fraca; acima da Ceia 1997).
  - Pisca-Pisca parou em 1.058 (+76 em 24 h). **Teto dos protocolos ~1.000–1.100** (Ralo 1.105, Ceia 1996 1.074, Janela 1.060): o feed mostra a ~mil e para; passar disso pede mais % assistido.
  - Ceia 1997 (analytics chegou): 21,8% assistido, cai para 67% no 5º s e 17% na metade → o problema é o começo. Babá: 78,7% assistido.
  - ~97% do tráfego é feed de Shorts. Histórias com "Natal" no título fizeram 88 e 60: tirar Natal do título.
- **Roteirista** (subagente, skill video-making):
  - nº 103 `roteiros/iscas/isca_33_porao.json`, **Fita do Porão 1990** (sáb 26/12 11h47): DEZ 26 1990 - 23:40; a gata trava no degrau do porão; o pai guarda os enfeites e alguém no escuro empilha caixas no mesmo ritmo; virada às 23:58: o pai já subiu e a pilha cresce. Sem cena especial (Abismo do motor entre os lençóis).
  - nº 104 `roteiros/gata_nao_quis_entrar.json`, **A gata não quis entrar** (sáb 26/12 18h47): volta de viagem, gata trava na calçada com o vulto na janela já no 1º quadro; a fita da sala mostra alguém morando na casa (TV, prato lavado, cama); `esp_pele_corredor` no susto; gata no colo da mãe, ilesa; fecho volta à janela. Sem selo, sem hora e sem Natal no título.
  - 1º render da isca trouxe sons errados da busca ("urban rave" no ambiente, "Box_Shatter" de vidro, "Hiss Roar"); trocados por sons do cache.
- **Revisor** (subagente): os dois PASSARAM.
  - Porão: 2 refações (o máximo). O Abismo só mostra o rosto em "encarando/aproximando/perto"; em silhueta pequena some no escuro (gancho sem ameaça). Pai agachado pegava no vento. Final: run 51324309458, 21 s, voz 96%.
  - Gata: 1 refação (legendas em cima dos rostos nas cenas 3, 15 e 16; frase "a três passos da TV" sem lógica). Final: run 51320422470, 54 s, voz 96%.
  - Erro do Revisor: disparou um render enquanto um do ESFR rodava; cancelou aos 13 s, sem efeito.
  - Coordenação conferiu as duas folhas: carimbo legível, ameaça no 1º quadro, gata ilesa nos dois.
- **Publicador:** vídeos nº 105 (Porão) e nº 106 (Gata) propostos e aprovados. **Fila com 6 itens, cobre qui 24 a sáb 26/12:** Escada + Missa do Galo; Parede + Fita de Natal; Porão + Gata. Alternância certa (sex protocolo → sáb história).
- **Diretor de Arte:** faltou uma cena especial de porão para a isca (usados os reservas `porao`, `porao_duarte`, `farmacia_deposito`). Prompt pronto para `esp_porao_caixas` mandado ao Vitor no aviso.
- **Mesa do Gerente:** 3 linhas novas no Histórico (roteiros nº 103/104, vídeos nº 105 e 106).
- **Ressalvas:** isca sem `esp_` no susto e vulto do gancho só em silhueta; `esp_pele_corredor` em 2 cenas seguidas; som da gata subindo é passo de sapato; o pai é o boneco padrão. Ninguém ouviu os MP4.
- **Aprendizados:**
  - Abismo do motor: para aparecer, use ação "encarando/aproximando/perto"; silhueta pequena no escuro some no render. Em gancho, silhueta grande e recortada contra área clara.
  - A gata só pode ficar no chão do cenário (não em capacho/degrau elevado); escreva a narração de acordo.
  - Busca de sons segue arriscada: prefira buscas que já estão em `data/sons`.
- **Para a rodada das 07h23 de amanhã:** 1) agendar Escada (manhã) e Missa do Galo (tarde) cedo; 2) produzir **dom 27/12** (isca + protocolo com gato, molde "Se o seu gato... não...", verbo novo); 3) ver Porta e Campainha; 4) se o Vitor mandar `esp_porao_caixas`, cadastrar.

## 23/12 (10h53): rodada de produção (Revisor + Publicador)
- **Revisor:** nenhum render novo de terror. Os renders de hoje (Fita do Porão 1990, run 51324309458, e A gata não quis entrar, run 51320422470) já foram conferidos na rodada das 07h23 e estão na fila (nº 105 e 106). Os runs seguintes do `refazer-video.yml` (12h49 a 13h25 UTC) são do outro canal; não mexi neles. Nada rodando. Os roteiros "renderizado" antigos já têm vídeo na fila ou foram substituídos; o nº 29 (longo) segue "renderizando" só no registro (saiu em 11/12).
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Publicador:** faixas de hoje já agendadas (Fita da Porta 1995 11h47; Protocolo da Campainha 18h47). Fila com 6 itens, cobre qui 24 a sáb 26/12 (Escada + Missa do Galo; Parede + Fita de Natal; Porão + Gata). Alternância certa. Sem roteiro pendente ou aprovado sem render.
- **Mesa do Gerente:** sem mudança (nada novo entrou na fila nesta rodada). **Telegram:** não precisou.
- **Para a rodada das 07h23 de amanhã:** segue o plano da manhã (agendar Escada e Missa do Galo cedo; produzir dom 27/12, isca + protocolo com gato; ver Porta e Campainha; cadastrar `esp_porao_caixas` se o Vitor mandar).

## 23/12 (15h53): rodada de produção (Revisor + Publicador)
- **Revisor:** nenhum render novo de terror. O último run de terror do `refazer-video.yml` segue sendo a Fita do Porão 1990 (run 51324309458, na fila como nº 105); os seguintes (12h49 e 13h25 UTC) são do outro canal e não mexi neles. Nada rodando. Os roteiros "renderizado" antigos já têm vídeo na fila ou foram substituídos; o nº 29 (longo) segue "renderizando" só no registro (saiu em 11/12).
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Publicador:** fila com 6 itens, cobre qui 24 a sáb 26/12 (Escada + Missa do Galo; Parede + Fita de Natal; Porão + Gata). Alternância certa. Sem roteiro pendente ou aprovado sem render.
- **Mesa do Gerente:** sem mudança (nada novo entrou na fila). **Telegram:** não precisou.
- **Para a rodada das 07h23 de amanhã:** segue o plano (agendar Escada e Missa do Galo cedo; produzir dom 27/12, isca + protocolo com gato; ver Porta e Campainha; cadastrar `esp_porao_caixas` se o Vitor mandar).

## 24/12 (07h23): rodada da manhã da equipe (modo autônomo)
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Faixas de hoje:** a Fita da Escada 1993 já tinha sido agendada pelo cron da madrugada (11h47). `agendar` tarde (run 51565024386) → **A Fita da Missa do Galo, 1989** às 18h47 (y3OsZb3G7jk).
- **Analista** (subagente; relatório run 51565164495, que saiu "failure" só porque o aviso do Telegram perdeu a conexão; o run das 06h44 só fez thumbs): pauta em `data/pauta/2026-12-24.md`. Canal com **31.710 views (+276) e 102 inscritos (+7, melhor dia do mês)**.
  - **Protocolo da Campainha: 727 views em ~13 h**, rumo ao teto de ~1.000; provável fonte dos +7 inscritos.
  - **Fita da Porta 1995: 15 views em ~20 h, a pior isca do canal.** Hipótese: mesmo gancho do principal do dia ("a campainha tocou duas vezes") e 4º vídeo de campainha.
  - Pisca-Pisca 1.079 (54,5% assistido, 3 inscritos; perde 40% entre 5 e 14 s). Telefone 227, Véspera 1998 101, Embrulho 286. Iscas de dezembro não passam de 300; as de novembro, com título curto de impossibilidade, fizeram 1.170–1.307.
- **Roteirista** (subagente, skills video-making e protocolo-analog-horror):
  - nº 107 `roteiros/iscas/isca_34_garagem_fita.json`, **Fita da Garagem 1996** (dom 27/12 11h47): DEZ 27 1996 - 22:10; quatro voltam de viagem, a fita mostra cinco; `esp_passageiro` no retrovisor; virada "a câmera foi atrás"; "quem filmou?". Gancho diferente do protocolo do dia.
  - nº 108 `roteiros/protocolo_16_quarto_hospedes.json`, **Protocolo do Quarto de Hóspedes** (dom 27/12 18h47): "Se o seu gato recuar da porta do quarto de hóspedes... não arrume a cama" (verbo novo: recuar); 3 regras + "não olhe pra cima"; `esp_abismo_teto` no susto; gato ileso.
- **Revisor** (subagente): os dois PASSARAM na refação 1.
  - Garagem: 1º render (run 51566697072) com 25,2 s e cena 4 sem som ambiente; ritmo 1.55 → 1.7 e grilos do cache. Final: run 51568917808, 24 s, voz 100%.
  - Quarto de Hóspedes: 1º render (run 51567635036) trouxe de novo o sussurro "Phantoms' Whispers" (risco de inglês); trocado por arranhão do cache. Final: run 51570067369, 45 s, voz 97%.
  - Coordenação conferiu as duas folhas: carimbo legível, ameaça no 1º quadro, susto especial, gato ileso.
- **Publicador:** vídeos nº 109 (Garagem) e nº 110 (Quarto de Hóspedes) propostos e aprovados. **Fila com 6 itens, cobre sex 25 a dom 27/12:** Parede + Fita de Natal; Porão + Gata; Garagem + Quarto de Hóspedes. Alternância certa (sáb história → dom protocolo).
- **Diretor de Arte:** sem imagem faltando. `esp_porao_caixas` ainda não chegou.
- **Mesa do Gerente:** 3 linhas novas no Histórico (roteiros nº 107/108, vídeos nº 109 e 110).
- **Aviso no Telegram:** não mandado (sem faixa vazia, sem problema).
- **Ressalvas:** isca no limite de cima (24 s; a voz sai lenta mesmo com ritmo 1.7); na cena 4 da isca o carimbo passa sobre as costas da gata; `esp_abismo_teto` tem fundo de túnel num protocolo de quarto (já usado assim em Ralo, Guarda-roupa e Janela); patas do gato sob a legenda no 1º quadro do protocolo. Ninguém ouviu os MP4.
- **Aprendizados:**
  - Isca e principal do mesmo dia com ganchos diferentes (objeto, lugar, som): a Porta repetiu a Campainha e fez 15 contra 727.
  - Busca "creepy whisper" sempre traz "Phantoms' Whispers": não usar; prefira os sons do cache.
  - Isca de ~54 palavras passa de 24 s: mire em ~45 palavras.
- **Para a rodada das 07h23 de amanhã:** 1) agendar Parede (manhã) e Fita de Natal (tarde) cedo; 2) produzir **seg 28/12** (isca + história; título curto de impossibilidade na isca, sem "Natal" e sem hora na frente); 3) ver Escada e Missa do Galo; 4) cadastrar `esp_porao_caixas` se o Vitor mandar.

## 24/12 (10h53): rodada de produção (Revisor + Publicador)
- **Revisor:** nenhum render novo de terror. Os renders de hoje (Fita da Garagem 1996, run 51568917808, e Protocolo do Quarto de Hóspedes, run 51570067369) já foram conferidos na rodada das 07h23 e estão na fila (nº 109 e 110). Os runs seguintes do `refazer-video.yml` (11h44 a 13h35 UTC) são do outro canal; não mexi neles. Nada rodando. Os roteiros "renderizado" antigos já têm vídeo na fila ou foram substituídos; o nº 29 (longo) segue "renderizando" só no registro (saiu em 11/12).
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Publicador:** faixas de hoje já agendadas (Fita da Escada 1993 11h47; Missa do Galo 1989 18h47). O "Thumb na hora da publicação" está rodando, à espera do horário. Fila com 6 itens, cobre sex 25 a dom 27/12 (Parede + Fita de Natal; Porão + Gata; Garagem + Quarto de Hóspedes). Alternância certa. Sem roteiro pendente ou aprovado sem render.
- **Mesa do Gerente:** sem mudança (nada novo entrou na fila). **Telegram:** não precisou.
- **Para a rodada das 07h23 de amanhã:** segue o plano (agendar Parede e Fita de Natal cedo; produzir seg 28/12, isca + história, isca com título curto de impossibilidade; ver Escada e Missa do Galo; cadastrar `esp_porao_caixas` se o Vitor mandar).

## 24/12 (15h53): rodada de produção (Revisor + Publicador)
- **Revisor:** nenhum render novo de terror desde as 10h53. Últimos do `refazer-video.yml` são do outro canal (não mexi). Nada rodando nem "renderizando" há mais de 40 min (o nº 29, longo, segue só no registro).
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Publicador:** fila com 6 itens, cobre sex 25 a dom 27/12 (Parede + Fita de Natal; Porão + Gata; Garagem + Quarto de Hóspedes). Missa do Galo 1989 agendada para 18h47 de hoje; o "Thumb na hora da publicação" (run 51614569664) segue esperando o horário. Sem roteiro pendente ou aprovado sem render.
- **Mesa do Gerente:** sem mudança (nada novo entrou na fila). **Telegram:** não precisou.
- **Para a rodada das 07h23 de amanhã:** segue o plano (agendar Parede e Fita de Natal cedo; produzir seg 28/12, isca + história; ver Escada e Missa do Galo; cadastrar `esp_porao_caixas` se o Vitor mandar).

## 25/12 (07h23): rodada da manhã da equipe (modo autônomo)
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Faixas de hoje:** a Fita da Parede 1992 já tinha sido agendada pelo cron da madrugada (11h47). `agendar` tarde (run 51770041555) → **Protocolo da Fita de Natal** às 18h47 (ye3jpmooeCE, thumb ok).
- **Analista** (subagente; relatório run 51770096533): pauta em `data/pauta/2026-12-25.md`. Canal com **32.684 views (+974) e 104 inscritos (+2)**, 63 vídeos.
  - **Fita da Escada 1993: 4 views em ~20 h (pior isca do canal). Missa do Galo 1989: 6 em ~13 h.** Hipótese: véspera de Natal tira gente do feed e o tema de festa cansou (os 8 últimos com Natal/véspera no título somam 788 views; só a Ceia 1996 passou de mil). O canal não caiu: a Campainha ganhou +260 no mesmo dia (987, rumo ao teto de ~1.000).
  - % assistido (até 22/12): Pisca-Pisca 55%, Telefone 58,5%, Véspera 38% (perde 58% até ~14 s). Histórias: 6 das 7 últimas entre 6 e 460 views, 33–42% assistido.
  - Decisão: daqui em diante nada de festa no título; histórias mais curtas, bicho e ameaça no 1º quadro.
- **Roteirista** (subagente, skills video-making e protocolo-analog-horror):
  - nº 111 `roteiros/iscas/isca_35_elevador.json`, **Fita do Elevador 1994** (seg 28/12 11h47): CFTV de prédio; "O elevador desceu vazio... a fita mostra alguém saindo no 7º"; gato do porteiro recua, ileso; virada: o 7º está desocupado.
  - nº 112 `roteiros/fita_mudanca.json`, **A Fita da Mudança, 1995** (seg 28/12 18h47): casa nova, gata debaixo da cama (o motor não tem caixa de transporte); pote de ração que não é deles era isca do Abismo, que mia imitando gato; `tunel_abismo` no susto; gata ilesa; "ficava ou devolvia as chaves?".
- **Revisor** (subagente): os dois PASSARAM na refação 1.
  - Elevador: 1º render (run 51771657792) com o Abismo em silhueta invisível no VHS e duas criaturas misturadas. Agora abre na Moradora saindo no 7º (CAM 07) e rebobina. Final: run 51775249015, 19 s, voz 98%.
  - Mudança: 1º render (run 51772697677) com gancho invisível e tigela que saía como copo azul gigante. Final: run 51775852224, 51 s, voz 94%.
  - Código novo no motor (commit e9f3da6): `"rosto": true` na ameaça (mostra o rosto já naquela cena) e objeto `pote_racao` + `escala` para objetos em close.
  - Coordenação conferiu as duas folhas: ameaça visível no 1º quadro, carimbo legível, gatos ilesos.
- **Publicador:** vídeos nº 113 (Elevador) e nº 114 (Mudança) propostos e aprovados. **Fila com 6 itens, cobre sáb 26 a seg 28/12:** Porão + Gata; Garagem + Quarto de Hóspedes; Elevador + Mudança. Alternância certa (dom protocolo → seg história).
- **Diretor de Arte:** sem imagem faltando. `esp_porao_caixas` ainda não chegou. Faltam no motor: caixa de transporte de gato (objeto) e gato de costas.
- **Mesa do Gerente:** 3 linhas novas no Histórico (roteiros nº 111/112, vídeos nº 113 e 114).
- **Aviso no Telegram:** não mandado (sem faixa vazia; a queda da véspera parece efeito do feriado).
- **Ressalvas:** história com 51 s (abaixo dos 55–70 s da DIRECAO, perto dos ~45 s da pauta: teste deliberado); na Mudança o plano "Não era nosso." e o fim do porão ficam bem escuros e o corte automático corta o topo da cabeça do Abismo em 2 quadros; na isca a cena especial só aparece no gancho. Ninguém ouviu os MP4.
- **Aprendizados:**
  - Ameaça no 1º quadro: use `"rosto": true` ou abra com a cena especial; silhueta no VHS some.
  - Uma criatura por isca (não misturar Abismo e Moradora).
- **Para a rodada das 07h23 de amanhã:** 1) agendar Porão (manhã) e Gata (tarde) cedo; 2) produzir **ter 29/12** (isca + protocolo; ideias da pauta: "Protocolo da Mala", verbo "rondar", e isca "Fita da Piscina 1993"); 3) ver se Escada/Missa do Galo e Parede/Fita de Natal se recuperam depois do feriado (se a Parede e a Fita de Natal também ficarem abaixo de 30, investigar distribuição); 4) cadastrar `esp_porao_caixas` se o Vitor mandar.

## 25/12 (10h53): rodada de produção (Revisor + Publicador)
- **Revisor:** nenhum render novo de terror. Os renders de hoje (Fita do Elevador 1994, run 51775249015, e A Fita da Mudança, 1995, run 51775852224) já foram conferidos na rodada das 07h23 e estão na fila (nº 113 e 114). Os runs seguintes do `refazer-video.yml` (12h53 e 13h24 UTC) são do outro canal; não mexi neles. Nada rodando. O nº 29 (longo) segue "renderizando" só no registro (saiu em 11/12).
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Publicador:** faixas de hoje já agendadas (Fita da Parede 1992 11h47; Protocolo da Fita de Natal 18h47). Fila com 6 itens, cobre sáb 26 a seg 28/12 (Porão + Gata; Garagem + Quarto de Hóspedes; Elevador + Mudança). Alternância certa. Sem roteiro pendente ou aprovado sem render.
- **Mesa do Gerente:** sem mudança (nada novo entrou na fila). **Telegram:** não precisou.
- **Para a rodada das 07h23 de amanhã:** segue o plano (agendar Porão e Gata cedo; produzir ter 29/12, isca + protocolo; ver se Escada/Missa do Galo e Parede/Fita de Natal se recuperam depois do feriado; cadastrar `esp_porao_caixas` se o Vitor mandar).

## 25/12 (15h53): rodada de produção (Revisor + Publicador)
- **Revisor:** nenhum render novo de terror desde as 10h53. Os últimos runs do `refazer-video.yml` (12h53 e 13h24 UTC) são do outro canal; não mexi neles. Nada rodando. O nº 29 (longo) segue "renderizando" só no registro (saiu em 11/12).
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Publicador:** Fita da Parede 1992 saiu às 11h47; Protocolo da Fita de Natal agendado para 18h47 (o "Thumb na hora da publicação" está rodando e espera o horário). Fila com 6 itens, cobre sáb 26 a seg 28/12 (Porão + Gata; Garagem + Quarto de Hóspedes; Elevador + Mudança). Não há roteiro pendente ou aprovado sem render.
- **Mesa do Gerente:** sem mudança (nada novo entrou na fila). **Telegram:** não precisou.
- **Para a rodada das 07h23 de amanhã:** segue o plano (agendar Porão e Gata cedo; produzir ter 29/12, isca + protocolo; ver se Escada/Missa do Galo e Parede/Fita de Natal se recuperam depois do feriado; cadastrar `esp_porao_caixas` se o Vitor mandar).

## 26/12 (07h23): rodada da manhã da equipe (modo autônomo)
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Faixas de hoje e ERRO no agendamento:** a Fita do Porão 1990 já tinha sido agendada pelo cron da madrugada (11h47). A coordenação disparou `fila.yml acao=agendar` SEM `-f turno=tarde` (o padrão é manhã, e às 10h24 UTC o turno é manhã). Resultado: a **Fita da Garagem 1996** (de dom 27/12) foi agendada no YouTube para **hoje 11h47** (cBzuM6uRx7w, run 51934281784), junto com o Porão.
  - Tentativa de correção: nova ação `fila.yml acao=reagendar` (texto = "<video_id> <publishAt>") e `src.agendar_yt reagendar` (commit d354f6c). **Falhou com 403 "insufficient authentication scopes"** (run 51934640582): o token do terror só tem escopo de upload e não altera vídeo. A ação fica no código para quando o token tiver o escopo `youtube`.
  - Em `data/fila.json`, o `postado_em` da Garagem foi mudado para "2026-12-27 14:47" (com nota). Efeito: o cron das 18h31 de hoje agenda A gata não quis entrar, e o de dom 11h31 não sobe outra isca.
  - **Vitor avisado (Telegram + notificação)** para mudar a data no Studio para dom 27/12 11h47. Se ninguém mexer: hoje saem 2 iscas juntas às 11h47 + a Gata às 18h47, e domingo fica sem isca.
  - **Lição:** na rodada das 07h23, o agendamento da tarde é SEMPRE `gh workflow run fila.yml --ref main -f acao=agendar -f turno=tarde`.
- **Analista** (subagente; relatório run 51934284105): pauta em `data/pauta/2026-12-26.md`. Canal com **32.863 views (+179) e 108 inscritos (+4)**.
  - Protocolo da Fita de Natal: 1.012 em ~13 h (5 de 5 protocolos com gato entre 987 e 1.107). Parede 66 em ~20 h. Escada 11 e Missa do Galo 10 não se recuperaram. Parede e Fita de Natal acima de 30 → distribuição normal; o 24/12 foi véspera + tema gasto.
  - Campainha (analytics): 55,8% assistido, 5 inscritos. Iscas desde 21/12 abaixo de 300 com boa retenção inicial: o feed testa pouco.
- **Roteirista** (subagente, skills video-making e protocolo-analog-horror):
  - nº 115 `roteiros/iscas/isca_36_fogao.json`, **Fita do Fogão 1993** (ter 29/12 11h47).
  - nº 116 `roteiros/protocolo_17_banheiro.json`, **Protocolo do Banheiro** (ter 29/12 18h47): "Se o seu gato rondar a porta do banheiro de madrugada... não puxe a cortina do box" (verbo novo: rondar).
  - O cenário `cozinha_fogao` é fogão a lenha (sem botijão): virada trocada para "o fogo foi apagado às seis".
- **Revisor** (subagente):
  - Fogão: 1º render (run 51935524089) com gancho fraco (boneco "idosa" de costas virou cúpula cinza) e narração "a dona dormia" com cama vazia. Agora abre no `esp_pisadeira` no telhado; "a cama da dona estava vazia". Refação 1 (run 51937346380) com voz em 85% nas 3 tomadas. Final: run 51937971416, 16 s, voz 90% (no limite).
  - Banheiro: 1º render (run 51936210586) com a legenda tapando o gato no 1º quadro. `src/protocolo.py` aceita `legenda_y` nas cenas ilustradas. Final: run 51939159868, 51 s, voz 100%.
  - Coordenação conferiu as duas folhas: ameaça no 1º quadro, carimbos legíveis, gato e gata ilesos.
- **Publicador:** vídeos nº 117 (Fogão) e nº 118 (Banheiro) propostos e aprovados. **Fila com 6 itens:** Gata (hoje 18h47); Quarto de Hóspedes (dom, com a Garagem já no YouTube); Elevador + Mudança (seg); Fogão + Banheiro (ter). Cobre até ter 29/12. Alternância certa (seg história → ter protocolo).
- **Diretor de Arte:** sem imagem faltando. Faltam no banco uma cena especial de banheiro e uma de cozinha (o `esp_abismo_teto`, de túnel, repete o susto do Quarto de Hóspedes de dom).
- **Mesa do Gerente:** 4 linhas novas no Histórico (o erro da Garagem, roteiros nº 115/116, vídeos nº 117 e 118).
- **Ressalvas:** a voz da isca ficou em 90%, no limite. A abertura com cena especial lembra a do Elevador da véspera. O protocolo repete o molde e o susto do domingo. Ninguém ouviu os MP4 (o proxy bloqueia o download dos artefatos).
- **Para a rodada das 07h23 de amanhã:** 1) conferir se a Garagem foi para dom 11h47 (se não, ela saiu hoje e dom fica sem isca: o cron das 11h31 pula, porque o registro a conta no dia 27); 2) agendar a tarde com `-f turno=tarde` (Quarto de Hóspedes); 3) produzir **qua 30/12** (isca + história); 4) pedir ao Diretor de Arte cenas especiais de banheiro e de cozinha se o tema voltar.

## 26/12 (10h53): rodada de produção (Revisor + Publicador)
- **Revisor:** nenhum render novo de terror. Os de hoje (Fita do Fogão 1993, run 51937971416, e Protocolo do Banheiro, run 51939159868) já foram conferidos às 07h23 e estão na fila (nº 117 e 118). Os runs seguintes do `refazer-video.yml` (12h56 e 13h04 UTC, cancelados) são do outro canal; não mexi neles. Nada rodando. O nº 29 (longo) segue "renderizando" só no registro (saiu em 11/12). Os itens 54, 71, 73 e 82 "renderizado" sem vídeo são renders antigos substituídos (o mesmo roteiro tem vídeo de outro run).
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Publicador:** fila com 6 itens, cobre sáb 26 a ter 29/12: Gata (hoje 18h47); Quarto de Hóspedes (dom, com a Garagem já no YouTube); Elevador + Mudança (seg); Fogão + Banheiro (ter). Alternância certa. Sem roteiro pendente ou aprovado sem render.
- **Garagem:** o aviso ao Vitor (mudar a data no Studio para dom 27/12 11h47) já saiu às 07h23; não repeti.
- **Mesa do Gerente:** sem mudança (nada novo entrou na fila). **Telegram:** não precisou.
- **Para a rodada das 07h23 de amanhã:** segue o plano (conferir se a Garagem foi para dom 11h47; agendar a tarde com `-f turno=tarde`; produzir qua 30/12, isca + história; cenas especiais de banheiro e cozinha se o tema voltar).

## 26/12 (15h53): rodada de produção (Revisor + Publicador)
- **Revisor:** nenhum render novo de terror desde as 10h53. Todos os runs recentes do `refazer-video.yml` são do outro canal (não mexi). Nada rodando. Todo item "renderizado" já tem vídeo na fila ou postado; o nº 29 (longo) segue "renderizando" só no registro (saiu em 11/12).
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Publicador:** A gata não quis entrar foi agendada para hoje 18h47. Fila com 5 itens, cobre dom 27 a ter 29/12: Quarto de Hóspedes (dom, com a Garagem já no YouTube); Elevador + Mudança (seg); Fogão + Banheiro (ter). Sem roteiro pendente ou aprovado sem render.
- **Mesa do Gerente:** sem mudança (nada novo entrou na fila). **Telegram:** não precisou.
- **Para a rodada das 07h23 de amanhã:** conferir se a Garagem foi para dom 11h47; agendar a tarde com `-f turno=tarde`; produzir **qua 30/12** (isca + história); cenas especiais de banheiro e cozinha se o tema voltar.

## 27/12 (07h23): rodada da manhã da equipe (modo autônomo)
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Garagem 1996 confirmada como saída em 26/12** (relatório: publicada 26/12, 9 views; Porão 31). Ninguém mudou a data no Studio. O registro em `data/fila.json` foi corrigido para "2026-12-26 14:47" (commit f791a97); assim o cron das 11h31 de hoje sobe uma isca e a faixa não fica vazia.
- **Tarde de hoje:** Protocolo do Quarto de Hóspedes agendado para 18h47 com `-f turno=tarde` (run 52094520878).
- **Cartões "HOJE 18H47":** cada isca anuncia o principal do dia para o qual foi feita. Com a Garagem antecipada, a ordem desalinhava tudo. Reordenei a fila (commit c34e488): **Fogão hoje** (anuncia o Banheiro, mas hoje sai o Quarto de Hóspedes: único anúncio errado), **Elevador seg** (Mudança ✓), **Fogos ter** (Banheiro ✓), **Farmácia qua** (Gata do quintal ✓).
- **Analista** (relatório run 52094565588): pauta em `data/pauta/2026-12-27.md`. Canal com **34.011 views (+1.148) e 109 inscritos (+1)**. Protocolos com gato: 6 de 6 entre 987 e 1.107. Histórias fracas (A gata não quis entrar 43 em ~13 h; retenção aos 25% de 0,39–0,53 contra 0,58–0,70 dos protocolos). Iscas seguram o começo, mas nenhuma passa de 300 desde 21/12.
- **Roteirista:** nº 119 `isca_37_fogos.json` (Fita dos Fogos 1995, ter 29/12), nº 120 `isca_38_farmacia4.json` (Fita da Farmácia 03:17, Fita 04, qua 30/12), nº 121 `gata_do_quintal.json` (história, qua 30/12 18h47; "protocolo disfarçado", Assobiador).
- **Revisor:**
  - Fogos: 1º render (52096304988) reprovado (texto CAM tapava o rosto no gancho/thumb). Final run 52097727185: 21 s, Enceladus 98%.
  - Farmácia: run 52097197877 passou de primeira, 17 s, Enceladus 96%. Ressalva: cena da campainha escura mas legível.
  - **Gata do quintal: SEM vídeo bom.** 1º render (52098680172, 54 s, 99%) reprovado: legenda sobre o rótulo CAM 02, Nina quase invisível na sala, céu limpo na janela durante a chuva. Corrigido (legenda_y 0.32, gata no centro, chuva na janela, `plano_unico` na cena da sala; commit 0b7c943). Refação 1 (52100189265) saiu com a **voz reserva Edge** (Gemini 429, cota esgotada) e 66 s: reprovada. O item 121 aponta para esse run: **não usar**. Resta 1 refação.
- **Publicador:** vídeos nº 122 (Fogos) e nº 123 (Farmácia) propostos e aprovados. **Fila:** Fogão (hoje 11h47); Elevador + Mudança (seg); Fogos + Banheiro (ter); Farmácia (qua 11h47). **Faixa vazia: qua 30/12 18h47** até a Gata do quintal sair.
- **Mesa do Gerente:** 4 linhas novas no Histórico.
- **Ressalvas:** o Pele repete o susto de 26/12 na Fita dos Fogos; a Fogão vai com o anúncio do Banheiro num dia de Quarto de Hóspedes. Ninguém ouviu os MP4.
- **Para a rodada das 07h23 de amanhã:** 1) **antes de tudo**, refazer a Gata do quintal (`refazer-video.yml -f roteiro=roteiros/gata_do_quintal.json`; a cota do Gemini zera ~08h UTC), conferir "Voz Enceladus" no log e a Nina visível na sala, e pôr na fila para qua 18h47 (última refação; se falhar, plano B: um protocolo com gato, mas o cartão da Farmácia anuncia a Gata); 2) agendar a tarde com `-f turno=tarde` (Mudança); 3) produzir **qui 31/12** (isca + protocolo).

## 27/12 (10h53): rodada de produção (Revisor + Publicador)
- **Contexto:** às 10h46 entrou a **LEI DE 27/12** do Vitor (DIRECAO.md, seção 3): proibido figura plana colada, proibido repetir "o bicho estranhou e a fita mostrou" (no máximo 1 vídeo com bicho a cada 7), proibido vídeo parado; o padrão novo é 3D (`terror3d/`). Os 6 itens da fila foram para `guardados`. **Fila de terror: vazia.**
- **Revisor:** único item "renderizado" sem vídeo: nº 121, A gata do quintal (run 52100189265). **Reprovado** (decidir 121 refazer, run 52118739563): menino de cabeça quadrada e gata colados como figura plana; tema de gato repetido (os últimos 7 posts têm bicho); e esse run já tinha saído com a voz reserva Edge. Não re-renderizei: o defeito é o formato e o tema, não um ajuste; outro render no motor 2D quebraria a lei de novo.
- **Renders:** nada rodando no `refazer-video.yml` para o terror (os runs recentes são do outro canal). O nº 29 (longo) segue "renderizando" só no registro.
- **Publicador:** nada passou, nada entrou na fila. Nenhum roteiro "pendente" ou "aprovado" sem render.
- **3D:** `terror3d/` tem o motor do Elevador (`cena.c`) e as falas, mas ainda não há `LEIA.md` nem workflow de render de vídeo; não mexi (está em construção na conversa com o Vitor).
- **Mesa do Gerente:** sem mudança (nada novo entrou na fila).
- **Telegram:** avisado o Vitor (fila vazia, 121 reprovado).
- **Para a rodada das 07h23 de amanhã:** não produzir no motor 2D com figuras coladas; Roteirista refaz o nº 121 com tema novo, sem bicho, de preferência no 3D assim que houver render; ver se o Vitor quer faixa vazia até lá.

## 27/12 (11h40): conferência do Publicador (manhã)
- Cron das 11h31 sem item: a fila não tem isca (as 6 antigas estão em `guardados` pela lei de 27/12) e não há vídeo pendente em `aprovacoes.json`. **Faixa das 11h47 vazia.** Não mandei outro tipo no lugar.
- Avisado o Vitor (push + Telegram, run 52124424464). Tarde: Quarto de Hóspedes já agendado para 18h47; o Elevador 3D (protocolo) fica na fila.

## 27/12 (15h53): rodada de produção (Revisor + Publicador)
- **Revisor:** nenhum render novo de terror no `refazer-video.yml` desde as 10h53 (os 3 runs de hoje são do outro canal; não mexi). Nada rodando. Único "renderizado" sem vídeo continua sendo o nº 121 (Gata do quintal), já reprovado às 10h53 pela lei de 27/12 (o registro ainda mostra "renderizado"; a decisão saiu no run 52118739563). O nº 29 (longo) segue "renderizando" só no registro.
- **3D:** os renders `terror3d-render.yml` de 15h05 e 15h17 (runs 52149691806 e 52151195079) são do Elevador, testes do render por cena feitos na conversa com o Vitor. A fila segue com o run 52121430817, o que ele aprovou; não troquei.
- **Vetos do Vitor:** nenhum item "refazer".
- **Publicador:** o cron das 14h18 pulou certo (a faixa principal de hoje já tem o Quarto de Hóspedes agendado para 18h47). **Fila com 1 item:** O elevador (protocolo 3D), seg 28/12 18h47. **Vazias:** seg 11h47, ter 29/12 (as duas) e qua 30/12 (as duas). Não há roteiro "pendente" ou "aprovado" sem render; nada para disparar. Não produzi no motor 2D (a lei proíbe) e não comecei filme 3D nesta rodada: o motor está sendo mexido agora na conversa com o Vitor.
- **Mesa do Gerente:** sem mudança (nada novo entrou na fila). **Telegram:** não repeti; o Vitor já foi avisado às 10h53 e 11h40 da fila vazia.
- **Ressalva:** hoje às 18h47 sai o Protocolo do Quarto de Hóspedes (2D, gato), agendado antes da lei. Ficou como estava.
- **Para a rodada das 07h23 de amanhã:** fechar o buraco com o próximo filme 3D da lista (1. O olho mágico: lugar, criatura e regra novos, sem bicho), copiando `CENAS` e `motor()` do elevador; isca de seg 11h47 provavelmente fica vazia.

## 28/12 (07h23): rodada da manhã da equipe (modo autônomo)
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Analista:** pauta em `data/pauta/2026-12-28.md` (relatório de 27/12; 34.011 views, 109 inscritos). Protocolos com gato seguem entre 987 e 1.107; as fitas "o bicho estranhou" morreram (4 a 116). Ressalva: o protocolo da Campainha (23/12) já tinha "olho mágico" no título; o filme de hoje segue porque é o 1º da lista do Vitor, com outro ângulo.
- **Roteirista + Diretor de Arte (3D): O olho mágico** (`terror3d/olho/`), 2º filme 3D próprio. Motor novo (`olho/cena.c`): hall do apartamento, porta com bilhete e lente olho de peixe, corredor do prédio visto por ela, rosto colado com um olho grande. Regra escrita no bilhete ("olhe pelo olho mágico, nunca abra, ele não vê você"); o final quebra a última linha ("ELE VIU VOCÊ"). Um susto só, sem sangue, sem bicho, sem figura colada.
  - Narração Enceladus/Gemini (`terror3d-voz.yml`, runs 52276068800 e 52278021060 para a n6 nova), notas 0,97 a 1,0.
  - `cenas.py` aceita `FONTES` por filme (o elevador continua com a mesma chave de cache). `filme.py` do olho tem `aperta()`, que encurta pausas longas no meio de uma fala (a n6 veio com 2,8 s de silêncio).
- **Revisor** (subagente, olhos de fora):
  - 1º render (run 52276642371, 35 s) **reprovado**: a lente ficava ~13 s na mesma composição, 5 s de tela preta, cartela parada 3,4 s, corredor de piso xadrez com luz fluorescente igual ao elevador, pele "de pedra".
  - Refação 1 (commit 56c5134, run **52278456242**, 35 s) **passou**: corredor de carpete com globos quentes e portas numeradas (a do fim se abre), luzes apagadas pelo sensor de presença, 3 cortes para dentro (porta tremendo, fresta piscando, bilhete), preto de 1,4 s, olho aberto 1,25 s, cartela tremendo com 3 batidas. Maior trecho parado: 1,5 s.
  - Ressalvas: o rosto lê como "olho enorme", não como pele realista; a porta do fim abrindo mal se nota no celular; o clímax (luzes apagam → cara colada → preto e cartela) tem o mesmo esqueleto do elevador; 35 s é curto para história.
- **Publicador:** vídeo nº 124 proposto e aprovado; na fila para **ter 29/12 18h47** (tipo história; o elevador de hoje é protocolo). Thumb `terror_olho_magico` com o olho meio aberto ("ELE NÃO VÊ VOCÊ?").
- **Fila:** Elevador (hoje 18h47), Olho mágico (ter 18h47). **Vazias:** seg 28, ter 29 e qua 30 às 11h47 (não há modelo de isca 3D) e qua 30/12 18h47.
- **Mesa do Gerente:** 2 linhas novas no Histórico. **Telegram:** aviso das faixas vazias.
- **Ninguém ouviu o MP4 do GitHub** (o proxy bloqueia o artefato); o Revisor conferiu o render local, que sai do mesmo código e da mesma voz.
- **Para a rodada das 07h23 de amanhã:** 1) fazer **O banco de trás** (3º da lista) para qua 30/12 18h47, com clímax de OUTRO tipo (nada de "luz apaga e a cara aparece colada"), lugar e regra próprios; copiar `CENAS`, `motor()`, `aperta()` e o esquema de cortes do olho; 2) decidir com dados se vale um modelo de isca 3D curto (12 a 20 s), um lugar por isca.

## 28/12 (10h53): rodada de produção (Revisor + Publicador)
- **Revisor:** nenhum render novo de terror desde a rodada das 07h23. `terror3d-render.yml`: o último é o run 52278456242 (O olho mágico), já revisado e na fila como nº 124. `refazer-video.yml`: só runs do outro canal (não mexi). Os itens "renderizado" do registro já têm vídeo na fila ou postado, menos o nº 121 (Gata do quintal), reprovado em 27/12 (run 52118739563). O nº 29 (longo) segue "renderizando" só no registro (saiu em 11/12).
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Publicador:** nada novo passou, nada entrou na fila. **Fila:** Elevador (hoje 18h47), Olho mágico (ter 29/12 18h47). **Vazias:** 11h47 de seg, ter e qua; qua 30/12 18h47. Nenhum roteiro "pendente" ou "aprovado" sem render, então não disparei nada. Não produzi no motor 2D (a lei de 27/12 proíbe).
- **Mesa do Gerente:** sem mudança. **Telegram:** não repeti; o Vitor foi avisado das faixas vazias na rodada das 07h23.
- **Para a rodada das 07h23 de amanhã:** seguem os pontos da manhã: O banco de trás para qua 30/12 18h47 (clímax de outro tipo) e decidir o modelo de isca 3D curta.

## 28/12 (11h40): conferência do Publicador (manhã)
- O cron das 11h31 ainda não tinha rodado. Na fila não há isca (só Elevador, hoje 18h47, e Olho mágico, ter 18h47) nem isca pendente em `aprovacoes.json`: **a faixa das 11h47 ficou vazia**. Não mandei outro tipo no lugar.
- Avisei o Vitor (push e Telegram, run 52317656860).

## 28/12 (15h53): rodada de produção (Revisor + Publicador)
- **Revisor:** nenhum render novo de terror desde as 10h53. `terror3d-render.yml`: o último continua sendo o run 52278456242 (O olho mágico, nº 124, já na fila). `refazer-video.yml`: só os 2 runs do ESFR (banho na Antártida 3D), do outro canal; não mexi. Nada "renderizando" de verdade (o nº 29, longo, segue assim só no registro).
- **Vetos do Vitor:** nenhum item "refazer".
- **Publicador:** nada novo passou, nada entrou na fila. **Fila:** Elevador (hoje 18h47, o cron das 18h31 agenda) e Olho mágico (ter 29/12 18h47). **Vazias:** 11h47 de ter 29 e qua 30; qua 30/12 18h47. Nenhum roteiro "pendente" ou "aprovado" sem render, nada para disparar. Não produzi no motor 2D (lei de 27/12).
- **Mesa do Gerente:** sem mudança. **Telegram:** não repeti; o Vitor já foi avisado das faixas vazias às 07h23 e às 11h40.
- **Para a rodada das 07h23 de amanhã:** O banco de trás para qua 30/12 18h47 (clímax de outro tipo, lugar e regra próprios) e decidir o modelo de isca 3D curta (12 a 20 s) para voltar a cobrir as 11h47.

## 29/12 (07h23): rodada da manhã da equipe (modo autônomo)
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Analista:** pauta em `data/pauta/2026-12-29.md` (relatório de 28/12): **34.843 views (+832) e 110 inscritos (+1)**. O Protocolo do Quarto de Hóspedes (27/12) já tem 789 views; as histórias 2D "o bicho estranhou" seguem mortas (A gata não quis entrar 70, Garagem 17, Porão 36). O elevador 3D ainda sem número.
- **Roteirista + Diretor de Arte (3D): O banco de trás** (`terror3d/banco/`), 3º filme 3D próprio, cânone da Corrida Noturna (docs/PERSONAGENS.md). Motor novo (`banco/cena.c`): interior de carro com vidros (atravessa e embaça), retrovisor que reflete, para-sol que gira, cintos que se esticam sozinhos, avenida com postes de luz laranja passando e sombras entrando pelas janelas. Texturas próprias (`texturas.py`): aviso, painel dos cintos, tela do app.
  - Regra no para-sol: "se o cinto de trás fizer clique: não olhe no retrovisor, não pare o carro, ele desce sozinho". O app finaliza, você para (quebra a regra), a porta de trás abre e fecha, a luz do cinto apaga... e ele desce para o banco do seu lado. Clímax sem rosto (diferente do elevador e do olho): o cinto do passageiro se estica sozinho sobre o nada e o bafo cobre a tela. Cartela "ELE SENTOU DO SEU LADO".
  - Narração Enceladus/Gemini (`terror3d-voz.yml`, run 52501982472): notas 0,89–1,0 (o 0,89 do n3 é só o Whisper escrevendo "click"). O n7 veio com ~24 s de ruído no fim do arquivo: `filme.py` agora corta o áudio 0,45 s depois da última palavra.
- **Revisor** (subagente, olhos de fora), 2 refações:
  - Rodada 1 **reprovada**: reveal ilegível, bafo virando tela bege chapada, sem silêncio antes do susto, mostradores do painel parecendo a cabeça do Mickey (risco de marca), pino do suporte tapando "PASSAGEIRO", a parada do carro fora de quadro, planos longos. Tudo corrigido (commit e65b626).
  - Rodada 2 **reprovada** só pelo reveal (o cinto de perfil). Câmera nova: você se inclina e olha o banco de cima; o cinto sai do pino em dois trancos e fica esticado no ar. **Passou** (commit do reveal; render final run **52507482411**, 37,7 s, 905 quadros, 43 min no GitHub).
  - Ressalvas: o cinto parece faixa rígida, o banco afundando quase não aparece, o retrovisor mostra pouco do banco vazio. Ninguém viu o MP4 do GitHub (o proxy bloqueia o artefato); conferido pelo render local do mesmo código.
- **Publicador:** vídeo nº 125 proposto e aprovado; na fila para **qua 30/12 18h47** (protocolo; o olho de hoje é história). Thumb `terror_banco_de_tras` ("QUEM SENTOU DO SEU LADO?").
- **Fila:** Olho mágico (hoje 18h47), Banco de trás (qua 18h47). **Vazias:** 11h47 de ter, qua e qui; qui 31/12 18h47.
- **Mesa do Gerente:** 2 linhas no Histórico. **Telegram:** aviso das faixas vazias.
- **Lição técnica:** este motor é pesado (vidro + 4 postes com sombra): 43 min de render contra 3 min do olho. Para o próximo, sombra só do poste mais perto e no máximo 2 passagens de vidro.
- **Para a rodada das 07h23 de amanhã:** 1) **A babá eletrônica** (4º da lista) para qui 31/12 18h47 (história), com clímax de outro tipo de novo e um motor mais leve; 2) iscas 11h47: decidir o modelo de isca 3D curta (15 s, um plano forte + pergunta), porque as manhãs estão vazias desde 27/12.

## 29/12 (10h53): rodada de produção (Revisor + Publicador)
- **Revisor:** nenhum render novo de terror desde as 07h23. `terror3d-render.yml`: o último é o run 52507482411 (O banco de trás, nº 125, já na fila). `refazer-video.yml`: só o run 52525872560 do outro canal (ESFR, escorpiões), em andamento; não mexi. Os "renderizado" do registro já têm vídeo na fila ou postado, menos o nº 121 (Gata do quintal), reprovado em 27/12. O nº 29 (longo) segue "renderizando" só no registro.
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Publicador:** nada novo passou, nada entrou na fila. **Fila:** Olho mágico (hoje 18h47) e Banco de trás (qua 30/12 18h47). **Vazias:** 11h47 de ter, qua e qui; qui 31/12 18h47. Nenhum roteiro "pendente" ou "aprovado" sem render, então não disparei nada. Não produzi no motor 2D (lei de 27/12).
- **Mesa do Gerente:** sem mudança. **Telegram:** não repeti; o Vitor foi avisado das faixas vazias às 07h23.
- **Para a rodada das 07h23 de amanhã:** seguem os pontos da manhã: A babá eletrônica (qui 31/12 18h47, motor mais leve, clímax de outro tipo) e o modelo de isca 3D curta para as 11h47.

## 29/12 (11h40): conferência do agendamento (Publicador, manhã)
- Sem isca na fila e nenhuma isca pendente em `data/aprovacoes.json`: a 11h47 de hoje ficou vazia. Não mandei outro tipo no lugar.
- Avisei o Vitor por notificação; não repeti o Telegram (o aviso das faixas vazias já saiu às 08h55).

## 29/12 (15h53): rodada de produção (Revisor + Publicador)
- **Revisor:** nenhum render novo de terror desde as 07h23. `terror3d-render.yml`: o último continua sendo o run 52507482411 (O banco de trás, nº 125, já na fila). `refazer-video.yml`: só runs do outro canal (ESFR 117 e 118); não mexi. Os "renderizado" do registro já têm vídeo na fila ou postado, menos o nº 121 (Gata do quintal), reprovado em 27/12. O nº 29 (longo) segue "renderizando" só no registro.
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Publicador:** nada novo passou, nada entrou na fila. O Olho mágico já saiu da fila (agendado para hoje 18h47). **Fila:** só Banco de trás (qua 30/12 18h47). **Vazias nos próximos 3 dias:** 11h47 de qua, qui e sex; 18h47 de qui 31/12 e sex 01/01. Nenhum roteiro "pendente" ou "aprovado" sem render, então não disparei nada. Não produzi no motor 2D (lei de 27/12).
- **Mesa do Gerente:** sem mudança. **Telegram:** não repeti; o Vitor já foi avisado das faixas vazias hoje.
- **Para a rodada das 07h23 de amanhã:** A babá eletrônica (qui 31/12 18h47, motor mais leve, clímax de outro tipo), o principal de sex 01/01 e o modelo de isca 3D curta para as 11h47.

## 30/12 (07h23): rodada da manhã da equipe (modo autônomo)
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Analista:** a pauta está em `data/pauta/2026-12-30.md` (relatório de 30/12).
  - Canal: **35.875 views (+1.032) e 118 inscritos (+8)**, o melhor salto de inscritos da semana.
  - O elevador e o olho ainda saem sem número por vídeo no relatório.
  - Quarto de Hóspedes: 711 views. As histórias 2D "o bicho estranhou" seguem mortas.
- **Roteirista + Diretor de Arte (3D): A babá eletrônica** (`terror3d/baba/`), 4º filme 3D próprio e último da lista do Vitor.
  - **História:** a babá eletrônica veio com a casa, e na casa não tem criança (nenhuma criança aparece). Às 3h17 a tela acende sozinha, o móbile gira, os LEDs acendem sem som e alguém cantarola (notas sorteadas, sem melodia conhecida).
  - **Regra** na fita crepe atrás do receptor: "SE OUVIR CANTAR: NÃO RESPONDA. NÃO VÁ ATÉ O QUARTO. ELE NÃO SAI DE LÁ." Você aperta FALAR e sussurra "quem tá aí?", e a cantoria para.
  - **Clímax de outro tipo, sem rosto:** a câmera vira sozinha ("◀◀ MOTOR") e mostra a SUA porta por fora, e a maçaneta desce. Corte para o real: a maçaneta desce e a porta abre. No escuro aparece só o LED vermelho da câmera do quarto da frente. Cartela "ELE SAIU DO QUARTO".
  - **Motor leve:** luar e luz de tomada, sem sombra por passos. A telinha mostra a câmera ao vivo, feita no mesmo motor. O render levou **4 min** (o banco levou 43).
  - **Voz Enceladus:** run 52730974533, e o n2 a n9 saíram com nota 1,0. O n1 foi regravado no run 52731696541, mas a regravação caiu em 429 de cota.
- **Revisor** (subagente, olhos de fora):
  - **1º render (run 52734657351) reprovado:** o "babá" do n1 soava "papá". A medição mostrou que o B saía sem vozeamento.
  - **Refação 1:**
    - o n1 voltou para a tomada anterior (commit 9ddaedf), que tem o B vozeado (medido; Whisper "3 e 17. A baba", nota 0,78 só pelo número);
    - uma regravação nova (run 52737225809) foi descartada porque o TTS falou "13";
    - o receptor subiu para os LEDs ficarem acima da legenda;
    - o título trocou de molde para não repetir "às 3h" nem "...mas ninguém".
  - O render final da refação, run **52737592861**, 42,3 s, **passou**.
  - **Ressalvas:** a mão é simples; a imagem da câmera aparece muitas vezes, com enquadramentos variados; tem 42 s, curto para história, mas dentro do padrão 3D. Ninguém viu o MP4 do GitHub (o proxy bloqueia o artefato), então a conferência foi pelos quadros do mesmo código.
- **Publicador:** o vídeo nº 126 foi proposto e aprovado e está na fila para **qui 31/12 18h47** (história). Título: "Atrás da babá eletrônica tinha um aviso: se ouvir cantar, não responda 🌙 #shorts". Thumb `terror_baba_eletronica` ("QUEM CANTA NO QUARTO VAZIO?").
- **Fila:** Banco de trás (hoje 18h47) e Babá (qui 18h47). **Vazias:** 11h47 de qua, qui e sex, e a sex 01/01 às 18h47.
- **Mesa do Gerente:** 1 linha nova no Histórico. **Telegram:** aviso das faixas vazias e do filme novo.
- **Para a rodada das 07h23 de amanhã:**
  1. o 5º filme 3D (a lista do Vitor acabou: lugar, criatura, regra e clímax novos; protocolo) para sex 01/01 18h47;
  2. um modelo de isca 3D curta (15 s, lugar novo) para voltar a cobrir as 11h47;
  3. ler os primeiros números do elevador e do olho.

## 30/12 (10h53): rodada de produção (Revisor + Publicador)
- **Revisor:** nenhum render novo de terror desde a rodada das 07h23. `terror3d-render.yml`: o último é o run 52737592861 (A babá eletrônica, nº 126, já na fila). `refazer-video.yml`: só o run 52754422343 do outro canal (ESFR), em andamento; não mexi. Os "renderizado" do registro já têm vídeo na fila ou postado, menos o nº 121 (Gata do quintal), reprovado em 27/12. O nº 29 (longo) segue "renderizando" só no registro.
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Publicador:** nada novo passou, nada entrou na fila. **Fila:** Banco de trás (hoje 18h47) e Babá eletrônica (qui 31/12 18h47). **Vazias nos próximos 3 dias:** 11h47 de qua, qui e sex; 18h47 de sex 01/01. Nenhum roteiro "pendente" ou "aprovado" sem render, então não disparei nada. Não produzi no motor 2D (lei de 27/12).
- **Mesa do Gerente:** sem mudança. **Telegram:** não repeti; o Vitor já foi avisado das faixas vazias às 07h23.
- **Para a rodada das 07h23 de amanhã:** seguem os pontos da manhã: o 5º filme 3D (protocolo) para sex 01/01 18h47, o modelo de isca 3D curta para as 11h47 e os primeiros números do elevador e do olho.

## 30/12 (11h40): conferência da faixa das 11h47 (Publicador)
- O cron das 11h31 ainda não tinha rodado, e a fila não tem isca (só o Banco de trás, hoje 18h47, e a Babá, qui 18h47). Nenhuma isca pendente em `aprovacoes.json`. Não mandei outro tipo no lugar.
- Avisei o Vitor pelo push que a faixa das 11h47 de hoje ficou vazia. O aviso no Telegram (run 52772360498) falhou: a conexão com o Telegram caiu (connection reset). Não repeti.

## 30/12 (15h53): rodada de produção (Revisor + Publicador)
- **Revisor:** nenhum render novo de terror desde a rodada das 07h23. `terror3d-render.yml`: o último continua sendo o run 52737592861 (A babá eletrônica, nº 126, já na fila). `refazer-video.yml`: só runs do outro canal (ESFR 119 e 120, o 52798442352 em andamento); não mexi. Os "renderizado" do registro já têm vídeo na fila ou postado, menos o nº 121 (Gata do quintal), reprovado em 27/12. O nº 29 (longo) segue "renderizando" só no registro.
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Publicador:** nada novo passou, nada entrou na fila. O Banco de trás já saiu da fila (agendado às 18h20 UTC para hoje 18h47). **Fila:** só a Babá eletrônica (qui 31/12 18h47). **Vazias nos próximos 3 dias:** 11h47 de qui, sex e sáb; 18h47 de sex 01/01 e sáb 02/01. Nenhum roteiro "pendente" ou "aprovado" sem render, então não disparei nada. Não produzi no motor 2D (lei de 27/12).
- **Mesa do Gerente:** sem mudança. **Telegram:** não repeti; o Vitor já foi avisado das faixas vazias hoje.
- **Para a rodada das 07h23 de amanhã:** fechar o buraco antes de tudo: o 5º filme 3D (protocolo) para sex 01/01 18h47, um 6º para sáb 02/01 18h47 e o modelo de isca 3D curta para as 11h47.

## 31/12 (07h23): rodada da manhã da equipe (modo autônomo)
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Analista:** pauta em `data/pauta/2026-12-31.md` (relatório de 31/12): **36.896 views (+1.021) e 122 inscritos (+4)**.
  - O banco de trás fez 819 views em ~13 h, a largada mais rápida do canal. O olho mágico tem 903 em ~37 h. O elevador tem 1.014 e é o único 3D com retenção no relatório: 60% assistido, 0,57 do público na metade (o Quarto de Hóspedes tem 0,30). 96% das views do elevador vêm do feed de Shorts.
  - Ponto fraco dos 3D: interação (elevador com 9 curtidas e 0 comentários em 865 views). Aprendizado: a briga se decide entre 10% e 25% do vídeo; regra escrita na tela até 3 s e pergunta de escolha concreta no fim.
- **Roteirista + Diretor de Arte (3D): A escada de incêndio** (`terror3d/escada/`), 5º filme 3D próprio, protocolo, primeiro fora da lista do Vitor.
  - **Lugar:** escada em U de um prédio de 10 andares, com vão no meio, porta corta-fogo, número pintado em cada andar, luz de sensor por andar, placa verde de saída e janela do patamar com fogos lá fora (virada).
  - **Regra** na folha colada na porta do térreo: "a luz dura 10 segundos; ouviu passos no seu ritmo? não pare; nunca olhe pelo vão". No 4º começam passos lá embaixo, no seu ritmo; no 8º você para (quebra a 2), a luz apaga e você olha pelo vão (quebra a 3).
  - **Clímax de luz, sem rosto:** a luz do térreo acende e vem subindo andar por andar, cada vez mais rápido; a luz do SEU andar acende e, ao seu lado, uma mão cinza de dedos longos segura o corrimão, com o braço descendo pelo vão. Cartela "ELE SABE O SEU ANDAR".
  - Motor leve (sem sombra marchada): render de ~8,5 min no GitHub.
  - **Voz Enceladus:** run 52949456977, n1–n8 com nota 1,0 e n9 0,95 (o Whisper ouviu "afende").
  - **Bug pego no caminho:** o 1º render saiu MUDO (um NaN no som dos passos do clímax contaminava o reverb). Corrigido antes da revisão.
- **Revisor** (subagente, olhos de fora), 2 refações:
  - Rodada 1 **reprovada**: ~8 s de tela quase preta e parada no vão (24–32 s), luzes subindo ilegíveis no celular, mão "de cano de PVC", aviso com pouco tempo, gancho fraco, sem silêncio antes do susto. Corrigido: luz ambiente (placa verde, luar), o vão virou 4 planos (inclusive um lateral por cima do corrimão), luzes mais rápidas, aviso 3 s com a regra 3 em vermelho, "NUNCA OLHE PELO VÃO" na tela desde o quadro 0, silêncio total 0,35 s antes do susto, "30 segundos" virou "10 segundos".
  - Rodada 2 **reprovada** só pela mão (cápsulas, emendas, pinos de unha). Mão refeita com misturas suaves, palma achatada, dedos afinando, pulso fino, meia luz, quadro só da mão. **Passou** (commit 5e72947, render final run **52954694306**, 36,7 s, 881 quadros).
  - Ressalvas: n9 95%; o vão é escuro de propósito; a lâmpada do sensor fica quase estourada ~1 s; de novo um prédio com andares, 4 dias depois do elevador (lugar e regra outros); as pontas dos dedos sob o corrimão parecem um pouco soltas. Ninguém ouviu o MP4 do GitHub (o proxy bloqueia o artefato); conferido pelo render local do mesmo código, com o som medido.
- **Publicador:** vídeo nº 127 proposto e aprovado; na fila para **sex 01/01 18h47** (protocolo; a babá de hoje é história). Título: "A luz da escada acendeu no térreo... e foi subindo, andar por andar 🔦 #shorts". Thumb `terror_escada_vao` ("A LUZ ESTÁ SUBINDO SOZINHA?"). Legenda puxa a virada e fecha com "Em que andar você teria parado?".
- **2º filme do dia: A piscina** (`terror3d/piscina/`), 6º filme 3D próprio, **história** para **sáb 02/01 18h47**.
  - Piscina do condomínio às 2h: você desce para buscar o celular esquecido na espreguiçadeira. Placa do portão, com a parte de baixo escrita à mão: "se ouvir alguém nadando: não acenda a luz; não chame ninguém". Uma braçada atrás de você, a água mexe e não tem ninguém. Você acende a luz (quebra a regra): vazia. As ondas vão para a borda do seu lado e 12 pegadas molhadas saem da água e vêm até você; no susto, contraplano: a água estoura na lente e a luz da piscina morre. Cartela "ELE ESPERAVA A LUZ".
  - Motor novo (`piscina/cena.c`): água com anéis, reflexo e refração analíticos, luz de dentro com cáustica, pegadas no deck. Render de ~2,5 min.
  - **Voz:** a 1ª tentativa caiu em **429 do Gemini TTS** (o modelo pro está sem cota hoje); a 2ª (run 52957592716) saiu no flash, Enceladus. Notas 1,0, menos n3 0,95 ("espreguiçadeira") e n4 0,98 ("uma braçada").
  - **Revisor** (subagente novo): rodada 1 **reprovada** (susto invisível no piso, 33,9 s, 4 planos de portão); refação 1 **passou** (commit 1ef25dc, run **52958778300**, 36,7 s). Ressalvas: o tema da luz e o recurso "regra na tela no 1º quadro" repetem o 01/01.
  - **Publicador:** nº 128 na fila para **sáb 02/01 18h47**. Título: "Esqueci o celular na piscina do prédio às 2h. Alguém estava nadando no escuro 🏊 #shorts". Thumb `terror_piscina_vazia`.
- **1ª isca 3D: A lavanderia** (`terror3d/lavanderia/`), 19,5 s, para **hoje 11h47** (a faixa estava vazia desde 27/12).
  - A máquina do meio liga sozinha de madrugada; o aviso na tampa diz "não abra a porta, espere acabar". O visor chega a 0:00 e ela não para: treme, anda aos trancos na sua direção e uma palma bate por dentro e trinca o vidro. Cartela "TEM ALGUÉM LÁ DENTRO / VOCÊ ABRIRIA?".
  - Voz Enceladus (run 52959620487); n4 veio com ~5 s de ruído antes da fala: o `filme.py` dela corta o começo pela 1ª palavra.
  - **Revisor:** rodada 1 **reprovada** (trinca parecia desenho, a máquina andando não lia porque a câmera recuava junto, título no formato "aviso: ordem" da babá, roupa parecendo pedra, moiré no tambor); refação 1 **passou** (commit 2afb9b3, run **52960667529**). Ressalvas: a mão é chapada; parte da roupa ainda parece pedra; 4º cenário "de prédio" em 7 dias.
  - **Publicador:** nº 129 na fila (isca). Título: "A máquina da lavanderia ligou sozinha de madrugada... e não parou no 0:00 🧺 #shorts". Thumb `terror_lavanderia`.
- **Fila agora:** Lavanderia (hoje 11h47), Babá (hoje 18h47), Escada (sex 18h47), Piscina (sáb 18h47). **Vazias:** 11h47 de sex 01/01 e sáb 02/01; dom 03/01 (as duas).
- **Mesa do Gerente:** 3 linhas novas no Histórico (#127, #128, #129). **Telegram:** aviso do dia.
- **Lições:** (1) checar o som do render (o 1º da escada saiu mudo por um NaN; agora o som da piscina e da lavanderia usa `nan_to_num`); (2) o Revisor reprova sempre o susto que "não aparece na imagem": o susto precisa de um plano próprio, de perto, com 1 s limpo antes do preto; (3) a cota do Gemini TTS pro acabou hoje; o flash segurou.
- **Para a rodada das 07h23 de amanhã:** 1) iscas 3D para sex 01/01 e sáb 02/01 11h47 (o modelo da lavanderia: 1 lugar, 1 regra, 1 coisa que quebra, pergunta na cartela), FORA de prédio (rua, ponto de ônibus, estrada, mato); 2) o principal de dom 03/01 18h47 (protocolo), sem luz como eixo e sem "regra na tela no 1º quadro" de novo; 3) ler os primeiros números da babá e da lavanderia.

## 31/12 (10h53): rodada de produção (Revisor + Publicador)
- **Revisor:** nenhum render novo de terror desde a rodada das 07h23. `terror3d-render.yml`: o último é o run 52960667529 (A lavanderia, nº 129, já na fila). `refazer-video.yml`: só o ESFR 118 em andamento (run 52967740913), do outro canal; não mexi. Os "renderizado" do registro já têm vídeo na fila ou postado, menos o nº 121 (Gata do quintal, reprovado em 27/12). O nº 29 (longo) segue "renderizando" só no registro, sem run.
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Publicador:** nada novo passou, nada entrou na fila. **Fila:** Lavanderia (hoje 11h47), Babá (hoje 18h47), Escada (sex 01/01 18h47), Piscina (sáb 02/01 18h47). **Vazias:** 11h47 de sex 01/01 e sáb 02/01; dom 03/01 (as duas). Nenhum roteiro "pendente" ou "aprovado" sem render, então não disparei nada.
- **Mesa do Gerente:** sem mudança. **Telegram:** não repeti; o aviso do dia já saiu às 07h23.
- **Para a rodada das 07h23 de amanhã:** segue o plano da manhã (iscas 3D fora de prédio para sex e sáb 11h47; protocolo de dom 03/01 sem luz como eixo; primeiros números da babá e da lavanderia).

## 31/12 (11h40): conferência do agendamento (Publicador, manhã)
- O cron das 11h31 e as reservas das 08h05/10h05 não rodaram (GitHub pulou). Disparei `fila.yml` (agendar, manha), run 52983737911: **Subiu z2SoytAGDjQ** (A lavanderia, isca), agendado para **hoje 11h52** (5 min depois da faixa).

## 31/12 (15h53): rodada de produção (Revisor + Publicador)
- **Revisor:** nenhum render novo de terror desde a rodada das 07h23. `terror3d-render.yml`: o último continua sendo o run 52960667529 (A lavanderia, nº 129, já postada). `refazer-video.yml`: só runs do outro canal (ESFR 118 e 121, concluídos); não mexi. Os "renderizado" do registro já têm vídeo na fila ou postado, menos o nº 121 (Gata do quintal, reprovado em 27/12). O nº 29 (longo) segue "renderizando" só no registro, sem run.
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Publicador:** nada novo passou, nada entrou na fila. A Babá eletrônica já saiu da fila para o agendamento de hoje 18h47. **Fila:** Escada (sex 01/01 18h47) e Piscina (sáb 02/01 18h47). **Vazias nos próximos 3 dias:** 11h47 de sex 01/01 e sáb 02/01; dom 03/01 (as duas). Nenhum roteiro "pendente" ou "aprovado" sem render, então não disparei nada. Não produzi no motor 2D (lei de 27/12).
- **Mesa do Gerente:** sem mudança. **Telegram:** não repeti; o aviso do dia já saiu às 07h23.
- **Para a rodada das 07h23 de amanhã (01/01):** fechar o buraco antes de tudo: isca 3D para hoje mesmo, sex 01/01 11h47 (a rodada sai às 07h23, dá tempo), e para sáb 02/01 11h47, fora de prédio; o protocolo de dom 03/01 18h47 sem luz como eixo; a isca de dom 03/01 11h47; primeiros números da babá e da lavanderia.

## 01/01 (07h23): rodada da manhã da equipe (modo autônomo)
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Analista** (subagente): pauta em `data/pauta/2027-01-01.md`. **37.931 views (+1.035) e 133 inscritos (+11, o melhor dia da fase 3D).**
  - A babá eletrônica fez 1.685 views em ~10 h, o dobro da largada do banco de trás.
  - O olho mágico travou em 914 (+11 em 24 h), mesmo com a melhor retenção do canal (75,7% assistido).
  - A lavanderia (1ª isca 3D) fez 253 em ~17 h, o teto normal de isca.
  - **Meta:** faltam 867 inscritos em 31 dias (~28/dia; hoje fazemos 4 a 11). No ritmo atual, 01/02 não sai.
  - **Lição:** os 3D param em ~1.000 por falta de interação, não de retenção. Pergunta de escolha na cartela e na legenda, e comentário fixado com ela. Principal entre 35 e 38 s.
- **Produção em paralelo:** 4 Roteiristas (subagentes, cada um também Diretor de Arte no motor 3D), um filme cada, todos fora de prédio. Depois, 4 Revisores de fora, um por filme.
  1. **O orelhão** (`terror3d/orelhao/`, isca, 18,3 s, rua). Aviso no aparelho: se ele tocar, não atenda, não fale nada perto dele. Ele para e o fone sai do gancho sozinho, respirando. O susto é a grade do fone na lente.
     - Revisor: rodada 1 **reprovada** (o S do papel bugado, o pé do orelhão tapando o fone, a grade "de desenho", a thumb prometendo "NEM RESPIRE"). Refação 1 **passou** (run **53128868459**).
     - **Nº 130 na fila para hoje, sex 01/01, 11h47.**
  2. **O espantalho** (`terror3d/espantalho/`, isca, 19,9 s, roça). Na tábua: se ele estiver virado pra estrada, não olhe, continue andando. Ele vira, a cruz fica vazia e ele está atrás de você.
     - Revisor: rodada 1 **reprovada** (criatura de "abajur e caramelo", milho de cerca viva, cruz vazia escura, 6 planos seguidos dele, gancho sem nada errado, 20,5 s). Refação 1 **passou** (run **53131278423**).
     - **Nº 131 para sáb 02/01 11h47.**
  3. **O parquinho** (`terror3d/parquinho/`, isca, 20,0 s, praça com neblina). O balanço vai sozinho, o outro começa junto, os dois param no alto e o assento vem na lente.
     - Revisor: 2 refações (a cartela contradizia "sua vez", o puxão não lia, a pergunta ficava 0,4 s). **Passou** (run **53134715723**).
     - **Nº 132 para dom 03/01 11h47.**
  4. **A barraca** (`terror3d/barraca/`, protocolo, 39,3 s, acampamento, sem luz como eixo nem regra no quadro 0). 3 regras do guarda-parque. Você responde ao chamado do seu nome e o zíper abre sozinho.
     - Revisor: 2 refações pela mão, que saiu "salsichas" e depois "ancinho de encanamento". Virou só as pontas ossudas dobrando na lona, com a palma no escuro. **Passou** (run **53135338444**).
     - **Nº 133 para dom 03/01 18h47.**
- **Vozes:** todas Enceladus (o pro deu 429 de novo; o flash gravou). Notas 1,0, menos orelhão n2 0,96 e barraca n10 0,87, só pelo "3". O espantalho gastou 2 regravações (n5 bugou "E a cruz?").
- **Fila agora:** Orelhão (hoje 11h47), Escada (hoje 18h47), Espantalho (sáb 11h47), Piscina (sáb 18h47), Parquinho (dom 11h47), Barraca (dom 18h47). **Nenhuma faixa vazia até dom 03/01.**
- **Mesa do Gerente:** 4 linhas novas no Histórico (#130 a #133). **Telegram:** aviso do dia.
- **Ressalvas honestas:**
  - Ninguém ouviu os MP4 do GitHub (o proxy bloqueia); o som foi medido no render local do mesmo código.
  - As pegadas na areia do parquinho repetem a ideia da piscina (17 h antes).
  - O sussurro "sua vez" é o narrador filtrado.
  - Os 4 filmes repetem o molde "aviso escrito → quebra → pergunta".
- **Lições:**
  1. Produzir em paralelo funcionou: 4 filmes em ~1h50, com o Revisor separado de cada autor.
  2. O Revisor de fora pegou em todos os 4 algo que o autor não viu (letra bugada, cartela contraditória, mão de cano). Manter sempre.
  3. Mão e corpo de criatura continuam sendo o ponto fraco do motor: mostrar pouco e na penumbra passa melhor que modelar muito.
  4. Scratchpad compartilhado entre agentes: cada um usa a própria subpasta.
- **Para a rodada das 07h23 de amanhã (02/01):**
  1. Seg 04/01: isca + história, fora dos temas dos últimos 7 dias. O Analista sugere a isca "O caixa eletrônico 24 h" e a história "A casa de praia alugada"; o plano B é a rodoviária de madrugada.
  2. Variar o molde: uma sem aviso escrito.
  3. Fixar um comentário com a pergunta em cada 3D novo.
  4. Ler os primeiros números do orelhão e da escada.

## 01/01 (10h53): rodada de produção (Revisor + Publicador)
- **Revisor:** nenhum render novo de terror desde a rodada das 07h23. `terror3d-render.yml`: o último é o run 53135338444 (A barraca, nº 133, já na fila). `refazer-video.yml`: só o run 53140690913 do outro canal (ESFR 120), em andamento; não mexi. Os "renderizado" do registro já têm vídeo na fila ou postado, menos o nº 121 (Gata do quintal, reprovado em 27/12). O nº 29 (longo) segue "renderizando" só no registro, sem run.
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Publicador:** nada novo passou, nada entrou na fila. **Fila (6 itens, 3 iscas + 3 principais):** Orelhão (hoje 11h47), Escada (hoje 18h47), Espantalho (sáb 11h47), Piscina (sáb 18h47), Parquinho (dom 11h47), Barraca (dom 18h47). **Nenhuma faixa vazia até dom 03/01.** Nenhum roteiro "pendente" ou "aprovado" sem render, então não disparei nada.
- **Mesa do Gerente:** sem mudança (nada entrou na fila). **Telegram:** sem aviso (nenhum problema do terror).
- **Para a rodada das 15h53 / 07h23 de amanhã:** segue o plano da manhã (seg 04/01: isca + história fora dos temas dos últimos 7 dias, uma sem aviso escrito; ler os primeiros números do orelhão e da escada).

## 01/01 (11h40): conferência da faixa das 11h47 (Publicador)
- O cron das 11h31 e as reservas das 08h05 e 10h05 não rodaram (GitHub pulou). Disparei `fila.yml` agendar/manha (run 53153350235): subiu **O orelhão** (Fa7lWaPxzvk), público às 11h52 (faixa a menos de 5 min, o workflow empurrou), thumb reaplicada (200). Faixa da manhã coberta.

## 01/01 (15h53): rodada de produção (Revisor + Publicador)
- **Revisor:** nenhum render novo de terror desde a rodada das 07h23. `terror3d-render.yml`: o último ainda é o run 53135338444 (A barraca, nº 133, na fila). `refazer-video.yml`: só renders do ESFR (53140690913, 53159969346, 53167931975), todos concluídos; não mexi. Nenhum item "renderizando" de terror com run aberto (o nº 29, longo, segue "renderizando" só no registro, sem run).
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Publicador:** nada novo passou, nada entrou na fila. A Escada foi agendada pela fila das 18h31 (vídeo r1Zhsz95i2I, faixa de hoje 18h47). **Fila (4 itens):** Espantalho (sáb 02/01 11h47), Piscina (sáb 18h47), Parquinho (dom 03/01 11h47), Barraca (dom 18h47). Sábado e domingo cobertos; seg 04/01 ainda vazia, sem roteiro "pendente" ou "aprovado" para renderizar, então não disparei nada.
- **Mesa do Gerente:** sem mudança. **Telegram:** sem aviso.
- **Para a rodada das 07h23 de amanhã (02/01):** fechar seg 04/01 (isca + história fora dos temas dos últimos 7 dias, uma sem aviso escrito) e, se der, ter 05/01; ler os primeiros números do orelhão e da escada.

## 02/01 (07h23): rodada da manhã da equipe (modo autônomo)
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Analista** (subagente): pauta em `data/pauta/2027-01-02.md` (relatório novo, run 53284365387). **41.163 views (+3.232 em 24 h, o maior salto diário do canal) e 137 inscritos (+4).** Faltam 863 inscritos em 30 dias (~29/dia); no ritmo atual a meta de 01/02 não sai.
  - A babá eletrônica: 2.301 views (+616), a maior da fase 3D e ainda subindo.
  - O orelhão: 782 em ~20 h, **recorde de isca 3D** (3x a lavanderia, 412).
  - A escada de incêndio: 809 em ~13 h, igual à largada do banco de trás.
  - **Leitura:** título que nomeia um objeto com aviso escrito (babá, orelhão) rende mais que título de acontecimento (lavanderia, escada). A retenção está resolvida (0,64 a 0,71 na metade); o que falta é comentário (0 ou 1 por vídeo).
- **Produção em paralelo:** 4 Roteiristas (subagentes, cada um em um clone próprio), um filme cada; depois 4 Revisores de fora. Todos passaram com 1 refação.
  1. **O caixa 24 h** (`terror3d/caixa/`, isca, 19,9 s). Adesivo: se a tela pedir pra olhar pra câmera, cancele. O comprovante sai com uma silhueta atrás de você. Revisor: o rosto na foto parecia manequim, legenda sobre a tela, "IMPRIMINDO" cortado. Run **53295589880**. **Nº 134, seg 04/01 11h47.**
  2. **A casa de praia alugada** (`terror3d/praia/`, história, 38,0 s, **sem aviso escrito**: a regra vem num áudio do dono). Vidro da varanda vira espelho; ela colada no seu ombro; a cortina corre sozinha. Motor novo de reflexo traçado. Revisor: o seu rosto no reflexo, a cortina "de estática", texto do gancho. Run **53295894779**. **Nº 135, seg 04/01 18h47.**
  3. **A rodoviária de madrugada** (`terror3d/rodoviaria/`, isca, 19,95 s). O ônibus das 3h10 para vazio; na última janela, alguém com a sua mochila vira sem rosto. Revisor: "é você" não lia (entrou o banco vazio sem a mochila), capuz de boneco, legenda tapando o papel. Run **53296194874**. **Nº 136, ter 05/01 11h47.**
  4. **O posto de estrada** (`terror3d/posto/`, protocolo, 38,7 s, abre no monitor, sem regra no quadro 0). 3 regras em fita crepe; a CAM 4 mostra alguém no vidro. Revisor: o susto era uma nuvem sem forma; virou a marca de um rosto colado no vidro pelo bafo. Run **53295732583**. **Nº 137, ter 05/01 18h47.**
- **Vozes:** todas Enceladus (flash; o pro deu 429). Notas 1,0, menos praia n6 0,97 e n7 0,91 e posto n7 0,9 (o "3"). A praia gastou 2 regravações por cota e por falas de uma palavra que bugaram ("Fechada.", "Ninguém."); a n11 caiu e o plano ficou em silêncio.
- **Fila agora:** Piscina (hoje 18h47), Parquinho (dom 11h47), Barraca (dom 18h47), Caixa (seg 11h47), Praia (seg 18h47), Rodoviária (ter 11h47), Posto (ter 18h47). **Nenhuma faixa vazia até ter 05/01.**
- **Mesa do Gerente:** 4 linhas novas no Histórico (#134 a #137). **Telegram:** aviso do dia.
- **Ressalvas honestas:** ninguém assistiu aos MP4 do GitHub (o proxy bloqueia; som medido no render local do mesmo código). Caixa e posto dividem "3h, cabine de vidro, câmera mostra um a mais" (ficaram em seg 11h47 e ter 18h47, longe um do outro). Três dos quatro seguem o molde "aviso escrito → quebra → pergunta". Figuras humanas ainda são lisas; passam só na penumbra.
- **Lições:**
  1. Cada agente num clone próprio (`/home/claude/wt-<filme>`, `rev-<filme>`): nenhum conflito de git com 8 agentes.
  2. A cota do Gemini TTS é o gargalo com 4 vozes ao mesmo tempo (a praia levou ~1h30). Falas de uma palavra só bugam: sempre 2+ palavras.
  3. O Revisor de fora de novo pegou em todos os 4 algo que o autor não viu.
- **Para a rodada das 07h23 de amanhã (03/01):** fechar qua 06/01 (isca + história, porque o posto é protocolo); variar o molde (2 sem aviso escrito); há espaço para 1 filme com bicho (nenhum nos últimos 7), sem nunca machucar o bicho; evitar cabine de vidro e "3h da manhã"; ler os números do espantalho e da piscina.

## 02/01 (10h53): rodada de produção (Revisor + Publicador)
- **Revisor:** nenhum render novo de terror desde a rodada das 07h23. `terror3d-render.yml`: os últimos são os runs 53295589880, 53295732583, 53295894779 e 53296194874 (caixa, posto, praia, rodoviária; nº 134 a 137, já revisados e na fila). `refazer-video.yml`: só renders do ESFR, todos concluídos; não mexi. Os "renderizado" do registro já têm vídeo na fila ou postado, menos o nº 121 (reprovado em 27/12). O nº 29 (longo) segue "renderizando" só no registro, sem run.
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Publicador:** nada novo passou, nada entrou na fila. O espantalho saiu hoje 11h47. **Fila (7 itens):** Piscina (hoje 18h47), Parquinho (dom 11h47), Barraca (dom 18h47), Caixa (seg 11h47), Praia (seg 18h47), Rodoviária (ter 11h47), Posto (ter 18h47). **Os próximos 3 dias estão cobertos**, sem roteiro "pendente" ou "aprovado" para renderizar, então não disparei nada.
- **Mesa do Gerente:** sem mudança. **Telegram:** sem aviso.
- **Para a rodada das 07h23 de amanhã (03/01):** segue o plano da manhã (fechar qua 06/01 com isca + história, 2 sem aviso escrito, espaço para 1 filme com bicho sem machucá-lo, evitar cabine de vidro e "3h da manhã"; ler os números do espantalho e da piscina).

## 02/01 (15h53): rodada de produção (Revisor + Publicador)
- **Revisor:** nenhum render novo de terror desde a rodada das 07h23. `terror3d-render.yml`: os últimos seguem os runs 53295589880, 53295732583, 53295894779 e 53296194874 (caixa, posto, praia, rodoviária; nº 134 a 137, já revisados e na fila). `refazer-video.yml`: só renders do ESFR, todos concluídos; não mexi. Os "renderizado" do registro são antigos e já têm vídeo na fila ou postado, menos o nº 121 (reprovado em 27/12). O nº 29 (longo) segue "renderizando" só no registro, sem run.
- **Vetos do Vitor:** nenhum (nada com status "refazer").
- **Publicador:** nada novo passou, nada entrou na fila. A piscina já subiu agendada para hoje 18h47. **Fila (6 itens):** Parquinho (dom 03/01 11h47), Barraca (dom 18h47), Caixa (seg 04/01 11h47), Praia (seg 18h47), Rodoviária (ter 05/01 11h47), Posto (ter 18h47). **Os próximos 3 dias estão cobertos**, sem roteiro "pendente" ou "aprovado" para renderizar, então não disparei nada.
- **Mesa do Gerente:** sem mudança. **Telegram:** sem aviso.
- **Para a rodada das 07h23 de amanhã (03/01):** segue o plano (fechar qua 06/01 com isca + história, 2 sem aviso escrito, espaço para 1 filme com bicho sem machucá-lo, evitar cabine de vidro e "3h da manhã"; ler os números do espantalho e da piscina).
