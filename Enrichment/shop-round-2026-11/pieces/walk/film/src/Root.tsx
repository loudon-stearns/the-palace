import { Composition } from "remotion";
import { Walk } from "./Walk";
import cues from "../public/cues.json";

// Drawn in 1280x720 units. Sketch renders at scale 1; Study at --scale=1.5, which is 1920x1080.
export const Root: React.FC = () => (
  <Composition id="Walk" component={Walk} durationInFrames={cues.frames} fps={cues.fps} width={1280} height={720} defaultProps={{ sound: true }} />
);
