// Cenários do canal 3. Luz quente de cinema, sombras suaves, objetos simples com cor sólida.
import {interpolate, useCurrentFrame} from "remotion";

export const Quarto: React.FC<{luzDia?: number}> = ({luzDia = 0.2}) => {
  const f = useCurrentFrame();
  return (
    <group>
      {/* chão de madeira e paredes */}
      <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow>
        <planeGeometry args={[30, 30]} />
        <meshStandardMaterial color="#8a5a3c" roughness={0.8} />
      </mesh>
      <mesh position={[0, 5, -3]} receiveShadow>
        <planeGeometry args={[30, 12]} />
        <meshStandardMaterial color="#6f7fb8" roughness={0.95} />
      </mesh>
      <mesh position={[-7, 5, 4]} rotation={[0, Math.PI / 2, 0]}>
        <planeGeometry args={[16, 12]} />
        <meshStandardMaterial color="#4f6197" roughness={0.95} />
      </mesh>
      {/* janela com o céu do amanhecer */}
      <mesh position={[2.6, 3.4, -2.95]}>
        <planeGeometry args={[2.4, 2]} />
        <meshBasicMaterial color={luzDia > 0.5 ? "#ffd27a" : "#2b3b7a"} />
      </mesh>
      <mesh position={[2.6, 3.4, -2.94]}>
        <boxGeometry args={[2.6, 0.08, 0.05]} />
        <meshStandardMaterial color="#f2efe6" />
      </mesh>
      <mesh position={[2.6, 3.4, -2.94]}>
        <boxGeometry args={[0.08, 2.2, 0.05]} />
        <meshStandardMaterial color="#f2efe6" />
      </mesh>
      {/* cama */}
      <group position={[-0.75, 0, -0.6]}>
        <mesh position={[0, 0.35, 0]} castShadow receiveShadow>
          <boxGeometry args={[2.8, 0.7, 2.2]} />
          <meshStandardMaterial color="#6b4630" roughness={0.7} />
        </mesh>
        <mesh position={[0, 0.82, 0]} castShadow receiveShadow>
          <boxGeometry args={[2.7, 0.3, 2.1]} />
          <meshStandardMaterial color="#f4f1ea" roughness={0.9} />
        </mesh>
        <mesh position={[-0.95, 1.1, 0]} castShadow>
          <boxGeometry args={[0.7, 0.3, 1.4]} />
          <meshStandardMaterial color="#ffffff" roughness={0.9} />
        </mesh>
        <mesh position={[0.75, 1.0, 0.05]} castShadow>
          <boxGeometry args={[1.3, 0.18, 2.15]} />
          <meshStandardMaterial color="#3fa7a0" roughness={0.85} />
        </mesh>
        <mesh position={[-1.45, 1.1, 0]}>
          <boxGeometry args={[0.15, 1.5, 2.3]} />
          <meshStandardMaterial color="#5a3a26" />
        </mesh>
      </group>
      {/* criado-mudo */}
      <mesh position={[1.15, 0.45, -0.9]} castShadow receiveShadow>
        <boxGeometry args={[0.8, 0.9, 0.8]} />
        <meshStandardMaterial color="#7a4e34" roughness={0.75} />
      </mesh>
      {/* poeira no feixe de luz da janela */}
      {Array.from({length: 18}).map((_, i) => {
        const x = 1.6 + ((i * 0.37) % 2) + Math.sin((f + i * 20) / 40) * 0.2;
        const y = 1.5 + ((i * 0.61) % 2.5) + Math.sin((f + i * 13) / 55) * 0.3;
        return (
          <mesh key={i} position={[x, y, -1.5 + (i % 5) * 0.4]}>
            <sphereGeometry args={[0.02, 6, 6]} />
            <meshBasicMaterial color="#fff3c4" transparent opacity={0.25 + luzDia * 0.4} />
          </mesh>
        );
      })}
    </group>
  );
};

export const Luzes: React.FC<{luzDia?: number}> = ({luzDia = 0.2}) => (
  <>
    <ambientLight intensity={0.35 + luzDia * 0.35} color="#b9c6ff" />
    <directionalLight position={[4, 6, 3]} intensity={1.4 + luzDia} color={luzDia > 0.5 ? "#ffd9a0" : "#c9d4ff"} castShadow
      shadow-mapSize-width={1024} shadow-mapSize-height={1024} />
    <pointLight position={[-3, 3, 3]} intensity={6} distance={12} color="#ff9e6b" />
    <hemisphereLight args={["#9fb4ff", "#5a3a26", 0.35]} />
  </>
);

// Linhas de velocidade (para a corrida): faixas que passam rápido no fundo.
export const LinhasVelocidade: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <group position={[0, 2, -1]}>
      {Array.from({length: 14}).map((_, i) => {
        const x = 8 - ((f * 0.9 + i * 1.7) % 16);
        return (
          <mesh key={i} position={[x, (i % 7) * 0.55 - 1.5, 0.5 + (i % 3) * 0.3]}>
            <boxGeometry args={[1.4 + (i % 3) * 0.6, 0.04, 0.02]} />
            <meshBasicMaterial color="#ffffff" transparent opacity={interpolate(i % 4, [0, 3], [0.5, 0.2])} />
          </mesh>
        );
      })}
    </group>
  );
};
