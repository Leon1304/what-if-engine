// v3.60 body limits kit: diveSled() with a freediver (costume freediver, xray lungs that shrink) under SKY 'underwater' · centrifuge() with the rider's faceFx 'gforce'
// and vision() greyout/tunnel · rocketSled() firing and braking on its water brake · interior({ kind: 'sauna' }) with saunaPour(), the dial thermometer, and thermoSign()
const CFG = { dur: 9, seed: 23, locale: 'en-US', kind: 'explain', accent: 'red', filter: 'film', grain: 0.02, vignette: 0.3, saturation: 1.05, contrast: 1.05,
  shadows: true, area: 40, renderScale: 0.75, msaa: 2, sunAz: 30, handheld: 0, coverT: 1, karaoke: true, voice: false, series: null, cast: {}, transition: 'cut' };
const LIVE = {};
const BEATS = [{ t: 0, dur: 0.2, text: ' ', instant: true }];
const CAM = [
  { t: 0, p: [3002.6, -14.2, 3.2], l: [3000, -15.0, 0], fov: 50 }, { t: 2.2, p: [3002.4, -20.5, 3.0], l: [3000, -20.6, 0], fov: 50 },
  { t: 2.2, cut: true, p: [4, 4.5, 9], l: [0, 1.8, 0], fov: 60 }, { t: 3.4, p: [4.5, 4.8, 8.6], l: [0, 1.8, 0], fov: 60 },
  { t: 3.4, cut: true, p: t => LIVE.podP(t), l: t => LIVE.podL(t), fov: 50 }, { t: 4.5, p: t => LIVE.podP(t), l: t => LIVE.podL(t), fov: 50 },
  { t: 4.5, cut: true, p: [-74, 3, -60], l: [-80, 1, -10], fov: 50 }, { t: 6.7, p: [-74, 3, -60], l: t => [-80, 1, -200 + LIVE.sledS(t)], fov: 50 },
  { t: 6.7, cut: true, p: [71.3, 1.5, 41.2], l: [69.6, 1.0, 38.8], fov: 60 }, { t: 9, p: [71.2, 1.45, 41.1], l: [69.6, 1.0, 38.8], fov: 60 }];
const SHAKES = [], FLASHES = [], SKY = [[0, 'underwater'], [2.15, 'underwater'], [2.2, 'day']], PHASES = t => 'Body', STATS = [];
const END = { t: 8.9, q: 'Test?', opts: ['A', 'B'], cta: 'x' };
const AUDIO = { mood: 'none', music: 0, sfx: 0.5, hits: [] };
const THUMB = { t: 1, text: '*Limits*' };
const QA_OK = [[/QA: (DARK|PACING|HOOK|SPARSE|VOID|CAMCLIP|HEADCUT|CAPFACE|FLOAT|GHOST|HIDDEN|INSIDE|HEADCLIP|LENSFX|WASHOUT|EMPTY)/, 'kit test scene']];
