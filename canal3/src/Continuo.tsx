// Vídeo em plano contínuo (Macaco Tião). A cena 3D vem do motor da Oficina 3D (public/oficina), desenhada quadro a quadro
// a partir de useCurrentFrame(); o Remotion cuida do tempo, da legenda e da montagem.
import {useLayoutEffect, useRef, useState} from "react";
import {AbsoluteFill, continueRender, delayRender, interpolate, staticFile, useCurrentFrame} from "remotion";
import dados from "./gerado.json";

type P = {t: string; i: number; f: number; g: number; forte?: boolean};
const D = dados as unknown as {S: number[]; palavras: P[]};
let carga: Promise<void> | null = null;
const script = (src: string) => new Promise<void>((ok, erro) => {
  const s = document.createElement("script"); s.src = src; s.onload = () => ok(); s.onerror = () => erro(new Error("não carregou " + src)); document.head.appendChild(s);
});
const carregar = () => (carga ??= (async () => {
  const f = new FontFace("AB", `url(${staticFile("fontes/ArchivoBlack-Regular.ttf")})`); await f.load(); document.fonts.add(f);
  const g = new FontFace("PO", `url(${staticFile("fontes/Poppins-Bold.ttf")})`); await g.load(); document.fonts.add(g);
  const c = document.createElement("canvas"); c.id = "saida"; c.style.display = "none"; document.body.appendChild(c);
  (window as any).OF3D = {w: 1080, h: 1920, ss: 1.4};
  await script(staticFile("oficina/motor.js")); await script(staticFile("oficina/cena.js"));
})());

const Legenda: React.FC = () => {
  const f = useCurrentFrame() / 30; const p = D.palavras;
  let k = -1; p.forEach((x, i) => { if (f >= x.i - 0.03) k = i; });
  if (k < 0 || f > p[k].f + 0.45) return null;
  const grupo = p.map((x, i) => ({...x, n: i})).filter((x) => x.g === p[k].g);
  const e = interpolate(f - grupo[0].i, [0, 0.12, 0.2], [0.8, 1.06, 1], {extrapolateLeft: "clamp", extrapolateRight: "clamp"});
  return (
    <div style={{position: "absolute", top: 1370, left: 60, right: 60, textAlign: "center", transform: `scale(${e})`, lineHeight: 1.12}}>
      {grupo.map((x) => (
        <span key={x.n} style={{fontFamily: "PO", fontSize: 84, margin: "0 11px", display: "inline-block", color: x.forte ? "#F8CC54" : "#ffffff",
          WebkitTextStroke: "16px #241A19", paintOrder: "stroke fill"}}>{x.t}</span>
      ))}
    </div>
  );
};

export const Continuo: React.FC = () => {
  const f = useCurrentFrame(); const ref = useRef<HTMLCanvasElement>(null); const [ok, setOk] = useState(false);
  const [inicio] = useState(() => delayRender("carregar o motor 3D", {timeoutInMilliseconds: 120000}));
  useLayoutEffect(() => { carregar().then(() => { setOk(true); continueRender(inicio); }); }, [inicio]);
  useLayoutEffect(() => {
    if (!ok || !ref.current) return;
    (window as any).quadro(f / 30, D.S);
    ref.current.getContext("2d")!.drawImage(document.getElementById("saida") as HTMLCanvasElement, 0, 0);
  }, [f, ok]);
  return (<AbsoluteFill style={{backgroundColor: "#000"}}><canvas ref={ref} width={1080} height={1920} /><Legenda /></AbsoluteFill>);
};
