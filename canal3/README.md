# Canal 3: animação 3D em código

Shorts animados em 3D feitos 100% em código: **Remotion** (vídeo em React) + **Three.js** (cena 3D, via `@remotion/three`). Separado do "Você Escaparia?" e do "E Se Fosse Real?": não usa nem mexe nos arquivos deles.

- Regras e fluxo de criação: `SKILL.md` (a skill "Diretor de Animação 3D").
- Roteiros: `roteiros/*.json`. Personagens: `src/Personagens.tsx` (Bolota e o despertador Tic). Cenários: `src/Cenarios.tsx`.
- Render: workflow **Canal 3 (animação 3D)** (`.github/workflows/canal3.yml`) com o caminho do roteiro. Ele gera a voz, as prévias, o MP4 e manda no Telegram para assistir.
- Prévias: `previas/<roteiro>.jpg`.

## Diário
- **10/12/2026:** projeto montado e piloto "A soneca mais cara do mundo" renderizado (27,7 s, 1080x1920, voz neural, legendas, 7 cenas). No GitHub (sem GPU) o render é em software: `--gl=swangle`, cerca de 12 min por vídeo. Enviado ao Vitor no Telegram. Falta: o Vitor criar o canal no YouTube; depois, ligar o agendamento.
