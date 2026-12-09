import React from "react";
import {
  AbsoluteFill,
  interpolate,
  useCurrentFrame,
  spring,
  useVideoConfig,
} from "remotion";
import { ThreeCanvas } from "./three-scene";

export const StudioVideo: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const entrance = spring({
    frame,
    fps,
    config: { damping: 12 },
  });

  const rotation = interpolate(frame, [0, 150], [0, 360]);

  return (
    <AbsoluteFill
      style={{
        background:
          "linear-gradient(160deg, #18243b, #584b75, #e6a7a3)",
        justifyContent: "center",
        alignItems: "center",
        overflow: "hidden",
      }}
    >
      <div
        style={{
          position: "absolute",
          top: 130,
          color: "white",
          fontSize: 54,
          fontWeight: 800,
          fontFamily: "Arial",
          letterSpacing: 3,
        }}
      >
        AI VIDEO STUDIO
      </div>

      <div
        style={{
          width: 500,
          height: 500,
          transform: `scale(${entrance}) rotate(${rotation * 0.03}deg)`,
        }}
      >
        <ThreeCanvas frame={frame} />
      </div>

      <div
        style={{
          position: "absolute",
          bottom: 170,
          color: "white",
          fontSize: 34,
          fontFamily: "Arial",
          fontWeight: 600,
        }}
      >
        YOUR CREATIVE WORLD
      </div>
    </AbsoluteFill>
  );
};
