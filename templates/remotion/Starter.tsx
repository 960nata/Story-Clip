// Starter composition for the clip-studio skill. It shows the contract, not a finished look:
//   public/<ep>/timeline.json + mix.mp3 (from mix.py) -> shots, captions and one audio track.
//   Realistic world (three.js sea + fog) and a 2D paper-cut card standing in it, which keeps idling (never frozen).
// Replace the scene per shot. Keep: one <Audio>, captions above the bottom 25 %, eased camera.
import React, { useMemo } from "react";
import { AbsoluteFill, Audio, Easing, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import * as THREE from "three";

type Shot = { id: string; start: number; end: number; a: number; b: number; speaker?: string; text?: string; speech?: [number, number] };
export type StarterProps = { ep: string; timeline?: { fps: number; frames: number; mix: string; shots: Shot[] } };

const seaVert = `uniform float uT; varying float vH; varying vec3 vW;
void main(){ vec3 p=position; float h=sin(p.x*.35+uT*1.1)*.22+sin(p.y*.5+uT*.8)*.16+sin((p.x+p.y)*1.3+uT*2.)*.05;
p.z+=h; vH=h; vec4 w=modelMatrix*vec4(p,1.); vW=w.xyz; gl_Position=projectionMatrix*viewMatrix*w; }`;
const seaFrag = `varying float vH; varying vec3 vW; uniform vec3 uFog;
void main(){ vec3 deep=vec3(.03,.09,.12), crest=vec3(.25,.35,.38); vec3 c=mix(deep,crest,smoothstep(-.2,.35,vH));
float f=smoothstep(8.,70.,length(vW-cameraPosition)); gl_FragColor=vec4(mix(c,uFog,f),1.); }`;

const Sea: React.FC<{ t: number }> = ({ t }) => {
  const mat = useMemo(() => new THREE.ShaderMaterial({ vertexShader: seaVert, fragmentShader: seaFrag,
    uniforms: { uT: { value: 0 }, uFog: { value: new THREE.Color("#7d8a90") } } }), []);
  mat.uniforms.uT.value = t;
  return <mesh rotation={[-Math.PI / 2, 0, 0]} material={mat}><planeGeometry args={[200, 200, 200, 200]} /></mesh>;
};

// paper-cut card: white margin + body; breathes and sways so nobody is ever frozen
const Card: React.FC<{ t: number; x: number }> = ({ t, x }) => (
  <group position={[x, 1.1 + Math.sin(t * 2.1) * 0.015, -4]} rotation={[0, 0, Math.sin(t * 1.3) * 0.02]}>
    <mesh><planeGeometry args={[0.95, 2.05]} /><meshBasicMaterial color="#f4efe4" /></mesh>
    <mesh position={[0, 0, 0.01]}><planeGeometry args={[0.8, 1.9]} /><meshStandardMaterial color="#4b5a3a" /></mesh>
  </group>
);

export const Starter: React.FC<StarterProps> = ({ ep, timeline }) => {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const t = frame / fps;
  const shots = timeline?.shots ?? [];
  const shot = shots.find((s) => frame >= s.a && frame < s.b);
  const k = shot ? (frame - shot.a) / Math.max(shot.b - shot.a, 1) : 0;
  const ease = Easing.inOut(Easing.cubic);
  const camZ = interpolate(k, [0, 1], [6, 4.6], { easing: ease });          // eased push-in per shot
  const camY = interpolate(k, [0, 1], [1.6, 1.4], { easing: ease });
  const line = shots.find((s) => s.speech && t >= s.speech[0] && t <= s.speech[1]);
  return (
    <AbsoluteFill style={{ background: "#7d8a90" }}>
      {timeline && <Audio src={staticFile(`${ep}/${timeline.mix}`)} />}
      <ThreeCanvas width={width} height={height} camera={{ fov: 40, position: [0, camY, camZ] }}>
        <fog attach="fog" args={["#7d8a90", 10, 60]} />
        <ambientLight intensity={0.6} />
        <directionalLight position={[-5, 6, 3]} intensity={1.4} />
        <Sea t={t} />
        <Card t={t} x={-0.6} />
        <Card t={t + 1.7} x={0.7} />
      </ThreeCanvas>
      {/* film grain + vignette */}
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at center, transparent 55%, rgba(0,0,0,.55))" }} />
      {line?.text && (
        <div style={{ position: "absolute", left: "6%", right: "18%", bottom: "26%", textAlign: "center", color: "white",
          font: "700 46px Georgia, serif", textShadow: "0 3px 10px rgba(0,0,0,.8)" }}>
          {line.speaker && line.speaker !== "narrator" ? `[${line.speaker}] ` : ""}{line.text}
        </div>
      )}
      {!timeline && <div style={{ position: "absolute", top: "12%", width: "100%", textAlign: "center", color: "white", font: "600 40px sans-serif" }}>
        put public/{ep}/timeline.json + mix.mp3 (mix.py)</div>}
    </AbsoluteFill>
  );
};
