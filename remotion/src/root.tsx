import React from "react";
import { Composition } from "remotion";
import { StudioVideo } from "./video";

export const RemotionRoot: React.FC = () => {
  return (
    <Composition
      id="StudioVideo"
      component={StudioVideo}
      durationInFrames={150}
      fps={30}
      width={720}
      height={1280}
    />
  );
};
