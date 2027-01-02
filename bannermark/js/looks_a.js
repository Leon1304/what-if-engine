// Landschaften der Karten aus maps_a.js, in der Reihenfolge ihrer Einträge in LOOKS (data.js): ruins, border, terrace, polar. Nur Farben und Pflanzenlisten; terrain.js, flora.js und minimap.js hängen sie hinten an ihre Tabellen.
// pal: Bodenfarben [Wiese, Wiese 2, trocken, Waldboden, Ufer, Fels, Weg] · sea: Wasser [flach, tief] · dry: Anteil trockener Flecken · mini / wood: Farben der Kartenübersicht
// woods: Bäume mit Häufigkeit · under: g Gräser, b Büsche, f Blumen, m wie viel am Waldrand wächst · rock: [Steinfarbe, Moos 0/1]
export const LOOKS_A = [
  { pal: ['#426640', '#4e7346', '#5f7044', '#48573a', '#ab9a70', '#8d8974', '#a08b64'], sea: ['#6cb896', '#154e50'], dry: .05, mini: [70, 118, 66], wood: [28, 72, 44], rock: [0x8f8e7c, 1],
    woods: [['ceibaA', 3], ['figA', 4], ['jungle', 3], ['treefernA', 3], ['mango', 2], ['palm2', 1], ['banana', 2]], under: { g: ['tall', 'grass', 'fern'], b: ['fern', 'treefernA', 'hedge', 'orchidA'], f: 'flowerOrchidA', m: 1.6 } },
  { pal: ['#7d7a44', '#8c834a', '#a68a56', '#766d42', '#cbb080', '#a29280', '#a27c50'], sea: ['#66c2b0', '#16586e'], dry: .4, mini: [172, 152, 90], wood: [92, 104, 54], rock: [0xa8957e, 0],
    woods: [['pineA', 5], ['tamarA', 4], ['cypress', 2], ['olive', 2], ['larch', 2]], under: { g: ['dryg', 'dryl', 'grass'], b: ['sageA', 'thorn', 'sageA'], f: 'flowerHeathA', m: 1.1 } },
  { pal: ['#4a6e42', '#587c4a', '#6d7c4a', '#4b603e', '#aca584', '#828a82', '#a48e6a'], sea: ['#66c4b6', '#125a6c'], dry: .06, mini: [88, 140, 80], wood: [42, 92, 56], rock: [0x838a80, 1],
    woods: [['bambooA', 6], ['hinokiA', 5], ['fig', 1], ['pineA', 2], ['treefernA', 1]], under: { g: ['grass', 'tall', 'fern'], b: ['azaleaA', 'fern', 'azaleaA', 'bush2'], f: 'flower', m: 1.4 } },
  { pal: ['#93a096', '#a5aea4', '#9f9482', '#8b9688', '#c2c4c0', '#929cab', '#a39480'], sea: ['#8accd6', '#1a5274'], dry: .2, mini: [220, 228, 230], wood: [88, 116, 114], rock: [0x87909c, 0],
    woods: [['snowy', 4], ['krumA', 4], ['snowy2', 3], ['dwarfA', 3], ['bare3', 1]], under: { g: ['dryl', 'dryg'], b: ['dwarfA', 'cushionA', 'cushionA'], f: 'flowerCottonA', m: .9 } }];
// Kartenübersicht: Farbe einer Zelle, die es nur auf diesen Karten gibt (Ruinen, Mauer, Eis, Wasserfall), sonst null
const SKIN = [null, [196, 186, 152], [222, 210, 170], [206, 196, 160], [132, 98, 62]], ICE = [214, 234, 242], OPEN = [46, 104, 134], CRACK = [134, 182, 204], FALL = [236, 246, 250], RUBBLE = [198, 172, 128];
export function miniA(M, i) { const x = M.ex; if (!x) return null; if (x.skin?.[i]) return SKIN[x.skin[i]]; if (x.ice?.[i]) return ICE; if (x.slow?.[i] === 2) return RUBBLE; if (x.falls && M.ter[i] === 1) { const X = i % M.N + .5, Y = ((i / M.N) | 0) + .5; for (const f of x.falls) if (Math.hypot(X - f[0] - f[2] * .8, Y - f[1] - f[3] * .8) < 1.9) return FALL; } return null; }
export const miniIce = st => (st === 1 ? CRACK : st === 2 ? OPEN : ICE);
