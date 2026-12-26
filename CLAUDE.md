# terror-bot: canal "Você Escaparia?"

Automação de Shorts de terror em português. O dono é o Vitor, o gerente. **Desde 06/12 a equipe é AUTÔNOMA** (produz, revisa e publica sem esperar aprovação; o Vitor pode vetar com /refazer). Meta: monetizar até 01/02/2027.

- Leia `docs/DIRECAO.md` antes de criar qualquer coisa. A seção 3, "Gosto do Vitor", é lei.
- **Equipe:** as fichas dos agentes estão em `.claude/agents/`. Para conversar com um agente específico, use as skills `/analista`, `/roteirista`, `/diretor-de-arte`, `/revisor` e `/publicador`. Se o Vitor pedir para "falar com o Roteirista" (ou outro), carregue a skill correspondente.
- **Aprovações:** ficam em `data/aprovacoes.json`. A Mesa do Gerente está em https://claude.ai/artifact/6fLXTMtRQiX4XvTNFcg92f. No modo autônomo, a equipe aprova os próprios roteiros e vídeos pelo `aprovacao.yml` (a decisão fica registrada), sempre depois de o Revisor conferir. Veto do Vitor vale mais que tudo.
- **Renders:** são feitos pelo GitHub Actions (`refazer-video.yml`), um de cada vez.
- **Segredos:** só no GitHub Secrets. Nunca em arquivos ou mensagens.

## Dois canais, separados
- **APROVAÇÃO (Vitor, 26/12): no E Se Fosse Real? NADA é publicado sem o ok dele, vídeo por vídeo** ("vou precisar passar por mim esses vídeos"). O item da fila só sai com `"aprovado": true`, e só a conversa com o Vitor põe isso, depois de ele dizer sim àquele vídeo. As rotinas NUNCA marcam. O terror segue autônomo ("pode postar sem eu ver").
- **Você Escaparia? (terror):** `docs/DIRECAO.md`, `data/fila.json`, a equipe de agentes e a Mesa.
- **E Se Fosse Real? (ciência):** `docs/ESFR.md`, `roteiros/esfr/`, `data/fila_esfr.json`, `data/esfr/`. Roteiros com `"canal": "esfr"`.
- **Fora da Chamada (novela de palitos, em criação desde 26/12):** pasta `novela/`, leia `novela/LEIA.md`. Separada dos outros dois.
- **Um não influencia o outro:** regras, números, filas, voz e identidade separados. Ao trabalhar em um, não mexa nos arquivos do outro.
