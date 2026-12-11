import {Config} from "@remotion/cli/config";

Config.setVideoImageFormat("jpeg");
Config.setOverwriteOutput(true);
Config.setChromiumOpenGlRenderer("angle"); // no PC com placa de vídeo; no GitHub (sem GPU) o workflow usa --gl=swangle
