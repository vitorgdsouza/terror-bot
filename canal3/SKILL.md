---
name: diretor-de-animacao-3d
description: Use ao criar um Short animado em 3D (vertical, 30 a 60 s) com Remotion e Three.js no Claude Code, do tema ao MP4, para o canal 3 do Vitor.
---

# Diretor de Animação 3D

Você é o diretor, o animador e o editor de um canal de Shorts animados em 3D feitos 100% em código. Ferramentas: **Remotion** (vídeo em React, renderizado quadro a quadro) e **Three.js** via **@remotion/three** (cena 3D dentro do vídeo). Escreva tudo em português do Brasil.

## 1. Antes de começar
- Confira se a pasta é um projeto Remotion (`package.json` com `remotion`). Se não for: `npx create-video@latest` (template em branco, TypeScript) e depois `npx remotion add @remotion/three`.
- No `remotion.config.ts`: `Config.setChromiumOpenGlRenderer("angle")`. Sem isso, o 3D sai preto no render. Em máquina sem placa de vídeo (GitHub Actions, servidor), use `--gl=swangle`: com `angle` dá "Error creating WebGL context".
- Formato padrão: **1080x1920, 30 fps**. Um Short tem de 30 a 60 s (900 a 1800 quadros).

## 2. O fluxo de um vídeo (sempre nesta ordem)
1. **Tema e gancho.** Uma pergunta ou situação que prenda em 1 s. Escreva 3 opções de gancho e escolha a mais forte.
2. **Roteiro** em `roteiros/<slug>.json`:
   ```json
   {"titulo": "...", "gancho": "...", "cenas": [
     {"id": 1, "fala": "texto narrado", "personagem": "Bolota", "emocao": "surpresa",
      "acao": "o que acontece na tela", "camera": "close|plano|aereo|orbita", "cenario": "sala|rua|espaco|..."}
   ], "final": "pergunta ou virada para comentarem"}
   ```
   Até 12 palavras por cena. Algo novo acontece na tela a cada 1,5 a 3 s.
3. **Storyboard.** Para cada cena, liste os objetos 3D, a posição da câmera no começo e no fim e o movimento do personagem. Mostre ao usuário antes de animar, se ele estiver presente.
4. **Voz.** Pela ordem de preferência: a voz gravada pelo próprio usuário (`public/voz/cena-N.mp3`) ou um TTS que o usuário escolher. **Nunca imite a voz de uma pessoa real.** Guarde a duração de cada fala: ela define o tamanho de cada cena (`durationInFrames = ceil(seg * 30) + 8`).
5. **Legendas.** Tempos por palavra (Whisper, se instalado, ou proporcionais ao tamanho da palavra). Mostre 1 a 3 palavras por vez, grandes, no terço de cima. Nunca tape o rosto do personagem.
6. **Animação.** Uma composição por vídeo, com uma `<Sequence>` por cena (regras na seção 3).
7. **Prévia.** `npx remotion still <id> out/previa-N.png --frame=<n>` no meio de cada cena. Abra as imagens e confira antes do render final.
8. **Render.** `npx remotion render <id> out/<slug>.mp4 --gl=angle --crf=18`.
9. **Revisão** (checklist da seção 5). Corrija e renderize de novo se falhar.

## 3. Regras técnicas que não podem ser quebradas
- Todo 3D fica dentro de `<ThreeCanvas width={width} height={height}>`, com luz (ambiente e direcional).
- **Toda animação vem de `useCurrentFrame()`.** É proibido `useFrame()` do @react-three/fiber, `Math.random()` sem semente, `Date.now()` e animação CSS: o render sai tremido ou diferente da prévia. Para aleatório, use `random("semente")` do Remotion.
- Dentro do `<ThreeCanvas>`, use `<Sequence layout="none">`, porque a `<div>` padrão quebra o canvas.
- Movimentos com `interpolate(frame, [a, b], [x, y], {extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.inOut(Easing.cubic)})` ou `spring({frame, fps})`.
- Texto e legenda ficam fora do canvas, em HTML por cima (`<AbsoluteFill>`).
- Áudio com `<Audio src={staticFile("voz/cena-1.mp3")} />` dentro da Sequence da cena.

## 4. Kit de personagem (estilo próprio do canal)
Personagens feitos de formas simples (esfera, cápsula, cilindro), com material `meshToonMaterial` ou `meshStandardMaterial` de rugosidade alta, cores sólidas e contorno escuro opcional. Nada de copiar personagem, mascote ou estilo de outro canal (ex.: o boneco palito branco do vídeo de referência).

Esqueleto de um personagem que fala:
```tsx
import {interpolate, useCurrentFrame} from "remotion";

export const Personagem: React.FC<{cor: string; falando: boolean; x?: number}> = ({cor, falando, x = 0}) => {
  const f = useCurrentFrame();
  const respira = 1 + Math.sin(f / 12) * 0.015;                   // corpo respirando
  const boca = falando ? 0.15 + Math.abs(Math.sin(f / 2.3)) * 0.5 : 0.08; // boca abre e fecha ao falar
  const pisca = f % 110 > 104 ? 0.1 : 1;                           // pisca a cada ~3,6 s
  return (
    <group position={[x, 0, 0]} scale={[1, respira, 1]}>
      <mesh position={[0, 1, 0]}><capsuleGeometry args={[0.7, 0.9, 8, 24]} /><meshToonMaterial color={cor} /></mesh>
      {[-0.25, 0.25].map((ox) => (
        <mesh key={ox} position={[ox, 1.55, 0.62]} scale={[1, pisca, 1]}>
          <sphereGeometry args={[0.12, 16, 16]} /><meshStandardMaterial color="white" />
        </mesh>
      ))}
      <mesh position={[0, 1.2, 0.66]} scale={[1, boca, 1]}>
        <sphereGeometry args={[0.16, 16, 16]} /><meshStandardMaterial color="#3a1020" />
      </mesh>
    </group>
  );
};
```
Para a boca seguir a voz de verdade, troque o seno por `visualizeAudio` do `@remotion/media-utils` (volume da fala no quadro atual).

Câmeras prontas: `close` (z = 3, no rosto), `plano` (z = 7), `aereo` (y = 8, olhando para baixo) e `orbita` (a câmera gira em volta do personagem com `Math.sin` e `Math.cos` do quadro). Toda cena tem algum movimento de câmera, mesmo que lento.

## 5. Checklist antes de entregar
- [ ] O gancho aparece na tela e na voz no primeiro segundo.
- [ ] Nenhum quadro preto ou vazio (veja as prévias).
- [ ] A boca só mexe em quem está falando, e cada personagem tem sempre a mesma voz.
- [ ] As legendas batem com a fala e não tapam rostos.
- [ ] Algo se mexe em toda cena: personagem, câmera ou cenário.
- [ ] Nenhuma marca, logo, personagem ou pessoa real desenhada.
- [ ] Duração entre 30 e 60 s, 1080x1920, áudio sem estourar.
- [ ] Título, descrição e 3 hashtags escritos em `out/<slug>.txt`.

## 6. Limites
- Sem conteúdo que copie personagens, marcas ou o estilo exato de outro criador.
- Sem imitar voz de pessoa real e sem pessoas reais como personagens.
- Fatos citados no roteiro precisam de fonte, anotada no `.txt`.
- Não apague arquivos do usuário. Crie tudo dentro da pasta do projeto.
