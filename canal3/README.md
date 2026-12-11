# Canal 3: animação 3D em código

Shorts animados em 3D feitos 100% em código: **Remotion** (vídeo em React) + **Three.js** (cena 3D, via `@remotion/three`). Separado do "Você Escaparia?" e do "E Se Fosse Real?": não usa nem mexe nos arquivos deles.

- Regras e fluxo de criação: `SKILL.md` (a skill "Diretor de Animação 3D").
- Roteiros: `roteiros/*.json`. Personagens: `src/Personagens.tsx` (Bolota e o despertador Tic). Cenários: `src/Cenarios.tsx`.
- Render: workflow **Canal 3 (animação 3D)** (`.github/workflows/canal3.yml`) com o caminho do roteiro. Ele gera a voz, as prévias, o MP4 e manda no Telegram para assistir.
- Prévias: `previas/<roteiro>.jpg`.
