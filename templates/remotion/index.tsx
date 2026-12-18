import React from "react";
import { Composition, registerRoot, staticFile } from "remotion";
import { Starter, StarterProps } from "./Starter";

// Every episode: <Composition id="<Name><NN>" ... /> with durationInFrames from its timeline.json.
const Root: React.FC = () => (
  <>
    <Composition
      id="Starter"
      component={Starter}
      width={1080}
      height={1920}
      fps={30}
      durationInFrames={300}
      defaultProps={{ ep: "ep-demo" } as StarterProps}
      calculateMetadata={async ({ props }) => {
        try {
          const t = await (await fetch(staticFile(`${props.ep}/timeline.json`))).json();
          return { durationInFrames: t.frames, props: { ...props, timeline: t } };
        } catch {
          return { durationInFrames: 300 };
        }
      }}
    />
  </>
);
registerRoot(Root);
