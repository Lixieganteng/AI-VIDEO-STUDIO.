
import React from "react";
import { ThreeCanvas as RemotionThreeCanvas } from "@remotion/three";
import { Icosahedron } from "@react-three/drei";

type Props = {
  frame: number;
};

export const ThreeCanvas: React.FC<Props> = ({ frame }) => {
  const rotation = frame / 30;

  return (
    <RemotionThreeCanvas
      width={500}
      height={500}
      camera={{ position: [0, 0, 5], fov: 45 }}
    >
      <ambientLight intensity={1.5} />
      <directionalLight position={[3, 5, 5]} intensity={3} />

      <Icosahedron
        args={[1.5, 3]}
        rotation={[rotation * 0.4, rotation, 0]}
      >
        <meshStandardMaterial
          color="#55d6c2"
          roughness={0.25}
          metalness={0.35}
        />
      </Icosahedron>
    </RemotionThreeCanvas>
  );
};
