// Personagens do canal 3, feitos de formas simples. Toda animação vem do número do quadro (nada de useFrame).
import {useCurrentFrame} from "remotion";

export type Emocao = "neutro" | "feliz" | "sono" | "panico" | "surpresa" | "bravo";

const Olho: React.FC<{x: number; emocao: Emocao; pisca: number; olharX: number}> = ({x, emocao, pisca, olharX}) => {
  const grande = emocao === "panico" || emocao === "surpresa" ? 1.35 : 1;
  const aberto = emocao === "sono" ? 0.35 : pisca;
  return (
    <group position={[x, 0, 0]}>
      <mesh scale={[grande, grande * aberto, 0.55 * grande]}>
        <sphereGeometry args={[0.2, 32, 32]} />
        <meshStandardMaterial color="#ffffff" roughness={0.35} />
      </mesh>
      <mesh position={[olharX * 0.06, 0, 0.1]} scale={[1, aberto, 1]}>
        <sphereGeometry args={[emocao === "panico" ? 0.07 : 0.1, 24, 24]} />
        <meshStandardMaterial color="#1b1030" roughness={0.2} />
      </mesh>
      <mesh position={[olharX * 0.06 + 0.035, 0.04, 0.17]} scale={[1, aberto, 1]}>
        <sphereGeometry args={[0.025, 12, 12]} />
        <meshBasicMaterial color="#ffffff" />
      </mesh>
    </group>
  );
};

// Bolota: o protagonista. Corpo em cápsula laranja, olhos grandes, boca que abre ao falar.
export const Bolota: React.FC<{emocao?: Emocao; falando?: boolean; olharX?: number; braco?: number; correndo?: boolean}> = ({
  emocao = "neutro",
  falando = false,
  olharX = 0,
  braco = 0,
  correndo = false,
}) => {
  const f = useCurrentFrame();
  const respira = 1 + Math.sin(f / 11) * 0.02;
  const pisca = f % 97 > 92 ? 0.12 : 1;
  const tremor = emocao === "panico" ? Math.sin(f * 2.1) * 0.03 : 0;
  const bocaAbre = falando ? 0.25 + Math.abs(Math.sin(f / 2.2)) * 0.75 : emocao === "panico" || emocao === "surpresa" ? 0.9 : 0.12;
  const sobrancelha = emocao === "bravo" ? -0.25 : emocao === "panico" || emocao === "surpresa" ? 0.35 : emocao === "sono" ? -0.1 : 0;
  return (
    <group position={[tremor, 0, 0]} scale={[1 / respira, respira, 1]}>
      <mesh position={[0, 1.1, 0]} castShadow>
        <capsuleGeometry args={[0.75, 0.8, 12, 32]} />
        <meshStandardMaterial color="#ff8a3d" roughness={0.55} />
      </mesh>
      {/* barriga mais clara */}
      <mesh position={[0, 0.85, 0.42]} scale={[1, 1.1, 0.6]}>
        <sphereGeometry args={[0.5, 32, 32]} />
        <meshStandardMaterial color="#ffc08a" roughness={0.6} />
      </mesh>
      <group position={[0, 1.55, 0.62]}>
        <Olho x={-0.27} emocao={emocao} pisca={pisca} olharX={olharX} />
        <Olho x={0.27} emocao={emocao} pisca={pisca} olharX={olharX} />
        {[-1, 1].map((l) => (
          <mesh key={l} position={[l * 0.27, 0.3 + sobrancelha * 0.25, 0.05]} rotation={[0, 0, l * sobrancelha * -0.9]}>
            <boxGeometry args={[0.26, 0.05, 0.05]} />
            <meshStandardMaterial color="#5a2a10" />
          </mesh>
        ))}
      </group>
      <mesh position={[0, 1.2, 0.7]} scale={[1, Math.max(0.15, bocaAbre), 0.5]}>
        <sphereGeometry args={[0.15, 24, 24]} />
        <meshStandardMaterial color="#4a1020" />
      </mesh>
      {/* braço direito (para apertar a soneca) */}
      <group position={[0.75, 1.05, 0]} rotation={[0, 0, -0.9 + braco * 1.6]}>
        <mesh position={[0.35, 0, 0]} rotation={[0, 0, Math.PI / 2]}>
          <capsuleGeometry args={[0.13, 0.5, 6, 16]} />
          <meshStandardMaterial color="#ff8a3d" roughness={0.55} />
        </mesh>
      </group>
      <group position={[-0.75, 1.05, 0]} rotation={[0, 0, 0.9]}>
        <mesh position={[-0.35, 0, 0]} rotation={[0, 0, Math.PI / 2]}>
          <capsuleGeometry args={[0.13, 0.5, 6, 16]} />
          <meshStandardMaterial color="#ff8a3d" roughness={0.55} />
        </mesh>
      </group>
      {[-0.35, 0.35].map((x, k) => (
        <mesh key={x} position={[x, 0.12 + (correndo ? Math.max(0, Math.sin(f / 2 + k * Math.PI)) * 0.3 : 0), 0.1 + (correndo ? Math.sin(f / 2 + k * Math.PI) * 0.35 : 0)]}>
          <capsuleGeometry args={[0.16, 0.2, 6, 16]} />
          <meshStandardMaterial color="#d9682a" roughness={0.6} />
        </mesh>
      ))}
    </group>
  );
};

// Tic: o despertador, também um personagem (olhos e sinos que tremem quando toca).
export const Despertador: React.FC<{tocando?: boolean; forca?: number}> = ({tocando = false, forca = 1}) => {
  const f = useCurrentFrame();
  const treme = tocando ? Math.sin(f * 2.6) * 0.12 * forca : 0;
  const pula = tocando ? Math.abs(Math.sin(f * 1.3)) * 0.08 * forca : 0;
  return (
    <group rotation={[0, 0, treme]} position={[0, pula, 0]}>
      <mesh rotation={[Math.PI / 2, 0, 0]}>
        <cylinderGeometry args={[0.55, 0.55, 0.3, 48]} />
        <meshStandardMaterial color="#e0303a" roughness={0.35} metalness={0.2} />
      </mesh>
      <mesh position={[0, 0, 0.16]} rotation={[Math.PI / 2, 0, 0]}>
        <cylinderGeometry args={[0.46, 0.46, 0.02, 48]} />
        <meshStandardMaterial color="#fff8e8" />
      </mesh>
      {[-1, 1].map((l) => (
        <mesh key={l} position={[l * 0.38, 0.55, 0]}>
          <sphereGeometry args={[0.2, 24, 16, 0, Math.PI * 2, 0, Math.PI / 2]} />
          <meshStandardMaterial color="#c9a227" metalness={0.6} roughness={0.3} />
        </mesh>
      ))}
      {[-1, 1].map((l) => (
        <mesh key={l} position={[l * 0.15, 0.08, 0.2]} scale={[1, tocando ? 1.3 : 1, 0.5]}>
          <sphereGeometry args={[0.08, 16, 16]} />
          <meshStandardMaterial color="#1b1030" />
        </mesh>
      ))}
      <mesh position={[0, -0.18, 0.19]} scale={[1, tocando ? 1 : 0.3, 0.4]}>
        <sphereGeometry args={[0.1, 16, 16]} />
        <meshStandardMaterial color="#4a1020" />
      </mesh>
      {[-0.3, 0.3].map((x) => (
        <mesh key={x} position={[x, -0.58, 0]}>
          <cylinderGeometry args={[0.05, 0.07, 0.18, 12]} />
          <meshStandardMaterial color="#222" />
        </mesh>
      ))}
    </group>
  );
};
