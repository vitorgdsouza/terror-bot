import {Composition} from "remotion";
import {Video} from "./Video";
import {Continuo} from "./Continuo";
import dados from "./gerado.json";

export const RemotionRoot: React.FC = () => (<>
  <Composition id="Video" component={Video} durationInFrames={Math.max(30, dados.total)} fps={30} width={1080} height={1920} />
  <Composition id="Continuo" component={Continuo} durationInFrames={Math.max(30, dados.total)} fps={30} width={1080} height={1920} />
</>);
