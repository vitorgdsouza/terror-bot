// Vídeo do canal 3: uma Sequence por cena, cada uma com a sua cena 3D, a voz e a legenda.
import {AbsoluteFill, Audio, Easing, interpolate, Sequence, staticFile, useCurrentFrame} from "remotion";
import {ThreeCanvas} from "@remotion/three";
import {useThree} from "@react-three/fiber";
import dados from "./gerado.json";
import {Bolota, Despertador, Emocao} from "./Personagens";
import {LinhasVelocidade, Luzes, Quarto} from "./Cenarios";

type Palavra = {t: string; i: number; f: number};
type Cena = {inicio: number; dur: number; fala: string; voz: string; palavras: Palavra[]; acao: string; camera?: string; emocao?: string; fala_personagem?: boolean};

const suave = {extrapolateLeft: "clamp" as const, extrapolateRight: "clamp" as const, easing: Easing.inOut(Easing.cubic)};

// Câmera animada pelo quadro: posição de/para e ponto para onde olha (com tremida opcional).
const Camera: React.FC<{de: number[]; para: number[]; olha: number[]; dur: number; tremor?: number}> = ({de, para, olha, dur, tremor = 0}) => {
  const f = useCurrentFrame();
  const {camera} = useThree();
  const t = interpolate(f, [0, dur], [0, 1], suave);
  const sx = tremor ? Math.sin(f * 1.9) * tremor : 0;
  const sy = tremor ? Math.cos(f * 2.3) * tremor : 0;
  camera.position.set(de[0] + (para[0] - de[0]) * t + sx, de[1] + (para[1] - de[1]) * t + sy, de[2] + (para[2] - de[2]) * t);
  camera.lookAt(olha[0], olha[1], olha[2]);
  return null;
};

const CAMA: [number, number, number] = [0.45, 1.6, -0.45];   // pés do Bolota deitado; a cabeça fica no travesseiro
const MESA: [number, number, number] = [1.15, 1.48, -0.9];

const Cena3D: React.FC<{c: Cena}> = ({c}) => {
  const f = useCurrentFrame();
  const emo = (c.emocao || "neutro") as Emocao;
  const falando = !!c.fala_personagem && f < c.dur - 8;
  const deitado = (
    <group position={CAMA} rotation={[0, 0, Math.PI / 2]}>
      <Bolota emocao={emo} falando={falando} />
    </group>
  );
  switch (c.acao) {
    case "dormindo":
      return (<>
        <Camera de={[-0.1, 3.4, 9.6]} para={[-0.1, 2.9, 8.0]} olha={[-0.1, 1.9, -0.6]} dur={c.dur} />
        <Quarto luzDia={0.1} /><Luzes luzDia={0.1} />{deitado}
        <group position={MESA}><Despertador /></group>
      </>);
    case "toca":
      return (<>
        <Camera de={[1.9, 2.0, 4.2]} para={[1.5, 1.8, 3.0]} olha={[1.15, 1.9, -0.9]} dur={c.dur} />
        <Quarto luzDia={0.2} /><Luzes luzDia={0.2} />{deitado}
        <group position={MESA}><Despertador tocando forca={1} /></group>
      </>);
    case "soneca": {
      const braco = interpolate(f, [8, 22, 34, 48], [0, 1, 1, 0], suave);
      return (<>
        <Camera de={[0.0, 3.0, 8.2]} para={[0.0, 2.8, 7.2]} olha={[0.0, 1.9, -0.6]} dur={c.dur} />
        <Quarto luzDia={0.25} /><Luzes luzDia={0.25} />
        <group position={CAMA} rotation={[0, 0, Math.PI / 2]}><Bolota emocao="sono" braco={braco} /></group>
        <group position={MESA}><Despertador tocando={f < 22} /></group>
      </>);
    }
    case "de_novo":
      return (<>
        <Camera de={[2.0, 2.2, 4.4]} para={[1.4, 1.9, 2.8]} olha={[1.15, 1.95, -0.9]} dur={c.dur} tremor={0.04} />
        <Quarto luzDia={0.5} /><Luzes luzDia={0.5} />
        <group position={CAMA} rotation={[0, 0, Math.PI / 2]}><Bolota emocao="bravo" /></group>
        <group position={MESA}><Despertador tocando forca={2} /></group>
      </>);
    case "hora": {
      const levanta = interpolate(f, [0, 12], [0, 1], {...suave, easing: Easing.out(Easing.back(2))});
      return (<>
        <Camera de={[-0.4, 2.4, 6.2]} para={[-0.6, 2.3, 4.9]} olha={[-0.6, 2.2, -0.5]} dur={c.dur} tremor={0.02} />
        <Quarto luzDia={1} /><Luzes luzDia={1} />
        <group position={[-0.6, 0.95 + levanta * 0.1, -0.4]} rotation={[0, 0, (1 - levanta) * Math.PI / 2]}>
          <Bolota emocao="panico" olharX={1} />
        </group>
        <group position={MESA}><Despertador tocando forca={1.5} /></group>
      </>);
    }
    case "corrida": {
      const x = interpolate(f, [0, c.dur], [-3.5, 4.5]);
      const pulo = Math.abs(Math.sin(f / 3)) * 0.35;
      return (<>
        <Camera de={[x - 0.3, 2.4, 6.6]} para={[x - 0.3, 2.4, 6.6]} olha={[x + 0.4, 1.9, 0.8]} dur={c.dur} tremor={0.03} />
        <Quarto luzDia={1} /><Luzes luzDia={1} /><LinhasVelocidade />
        <group position={[x, pulo, 0.8]} rotation={[0, 0, -0.18]}><Bolota emocao="panico" correndo /></group>
      </>);
    }
    default: {
      const ang = interpolate(f, [0, c.dur], [-0.35, 0.35]);
      return (<>
        <Camera de={[Math.sin(ang) * 6, 2.5, 0.8 + Math.cos(ang) * 6]} para={[Math.sin(ang) * 5.2, 2.4, 0.8 + Math.cos(ang) * 5.2]} olha={[0, 2.0, 0.8]} dur={c.dur} />
        <Quarto luzDia={1} /><Luzes luzDia={1} />
        <group position={[0, 0, 0.8]}><Bolota emocao={emo === "neutro" ? "feliz" : emo} falando={falando} /></group>
      </>);
    }
  }
};

// Legenda: até 3 palavras por vez, grandes, a palavra falada em amarelo.
const Legenda: React.FC<{palavras: Palavra[]}> = ({palavras}) => {
  const f = useCurrentFrame();
  const atual = palavras.findIndex((p) => f >= p.i && f < p.f + 4);
  const idx = atual < 0 ? palavras.findIndex((p) => p.i > f) - 1 : atual;
  if (idx < 0) return null;
  const ini = Math.floor(idx / 3) * 3;
  const grupo = palavras.slice(ini, ini + 3);
  const pulo = interpolate(f - palavras[ini].i, [0, 5], [0.85, 1], {extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.out(Easing.back(3))});
  return (
    <AbsoluteFill style={{justifyContent: "flex-start", alignItems: "center", paddingTop: 170}}>
      <div style={{transform: `scale(${pulo})`, textAlign: "center", maxWidth: 940, lineHeight: 1.05}}>
        {grupo.map((p, k) => (
          <span key={k} style={{
            fontFamily: "'DejaVu Sans', Arial, sans-serif", fontWeight: 900, fontSize: 96, margin: "0 14px",
            color: ini + k === idx ? "#ffd400" : "#ffffff", WebkitTextStroke: "10px #111", paintOrder: "stroke fill",
            textTransform: "uppercase", display: "inline-block",
          }}>{p.t}</span>
        ))}
      </div>
    </AbsoluteFill>
  );
};

const Sobreposicao: React.FC<{c: Cena}> = ({c}) => {
  const f = useCurrentFrame();
  if (c.acao === "dormindo") {
    return (<AbsoluteFill>
      {[0, 1, 2].map((k) => {
        const t = ((f + k * 15) % 45) / 45;
        return <div key={k} style={{position: "absolute", left: 380 + k * 40 + t * 60, top: 1050 - t * 220, opacity: 1 - t,
          fontSize: 70 + k * 18, fontWeight: 900, color: "#cfe0ff", fontFamily: "'DejaVu Sans', sans-serif"}}>Z</div>;
      })}
    </AbsoluteFill>);
  }
  if (c.acao === "hora") {
    const pulsa = 1 + Math.abs(Math.sin(f / 4)) * 0.08;
    return (<AbsoluteFill style={{justifyContent: "flex-end", alignItems: "center", paddingBottom: 380}}>
      <div style={{transform: `scale(${pulsa})`, background: "#111", color: "#ff2b2b", fontFamily: "'DejaVu Sans Mono', monospace",
        fontWeight: 900, fontSize: 190, padding: "10px 50px", borderRadius: 30, border: "8px solid #ff2b2b"}}>7:30</div>
    </AbsoluteFill>);
  }
  return null;
};

export const Video: React.FC = () => {
  const cenas = dados.cenas as Cena[];
  return (
    <AbsoluteFill style={{backgroundColor: "#0b0f24"}}>
      {cenas.map((c, i) => (
        <Sequence key={i} from={c.inicio} durationInFrames={c.dur}>
          <AbsoluteFill>
            <ThreeCanvas width={1080} height={1920} shadows camera={{fov: 45, position: [0, 2, 8]}}>
              <Cena3D c={c} />
            </ThreeCanvas>
          </AbsoluteFill>
          <AbsoluteFill style={{background: "radial-gradient(ellipse at center, rgba(0,0,0,0) 55%, rgba(0,0,0,0.45) 100%)"}} />
          <Sobreposicao c={c} />
          <Legenda palavras={c.palavras} />
          {c.voz ? <Audio src={staticFile(c.voz)} /> : null}
          <Flash />
        </Sequence>
      ))}
    </AbsoluteFill>
  );
};

// Clarão curto no corte de cena (dá ritmo).
const Flash: React.FC = () => {
  const f = useCurrentFrame();
  const o = interpolate(f, [0, 4], [0.35, 0], {extrapolateRight: "clamp"});
  return <AbsoluteFill style={{backgroundColor: "white", opacity: o}} />;
};
