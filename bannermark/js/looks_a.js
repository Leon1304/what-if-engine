// Landschaften der Karten aus maps_a.js, in der Reihenfolge ihrer Einträge in LOOKS (data.js): ruins, border, terrace, polar. Nur Farben und Pflanzenlisten; terrain.js, flora.js und minimap.js hängen sie hinten an ihre Tabellen.
// pal: Bodenfarben [Wiese, Wiese 2, trocken, Waldboden, Ufer, Fels, Weg] · sea: Wasser [flach, tief] · dry: Anteil trockener Flecken · mini / wood: Farben der Kartenübersicht
// woods: Bäume mit Häufigkeit · under: g Gräser, b Büsche, f Blumen, m wie viel am Waldrand wächst · rock: [Steinfarbe, Moos 0/1]
export const LOOKS_A = [
  { pal: ['#4f7a42', '#6c9150', '#8d9159', '#5f6f42', '#a59a76', '#8f8d78', '#9f946f'], sea: ['#6fa088', '#1f4a44'], dry: .05, mini: [84, 138, 78], wood: [30, 80, 48], rock: [0x8f8e7c, 1],
    woods: [['ceibaA', 3], ['figA', 4], ['jungle', 3], ['treefernA', 3], ['mango', 2], ['palm2', 1], ['banana', 2]], under: { g: ['tall', 'grass', 'fern'], b: ['fern', 'treefernA', 'hedge', 'orchidA'], f: 'flowerOrchidA', m: 1.6 } },
  { pal: ['#94985a', '#aca566', '#c0a673', '#8c8757', '#d0b98c', '#a08f78', '#b39768'], sea: ['#6aa39a', '#1c5264'], dry: .4, mini: [186, 172, 104], wood: [92, 110, 62], rock: [0xa8957e, 0],
    woods: [['pineA', 5], ['tamarA', 4], ['cypress', 2], ['olive', 2], ['larch', 2]], under: { g: ['dryg', 'dryl', 'grass'], b: ['sageA', 'thorn', 'sageA'], f: 'flowerHeathA', m: 1.1 } },
  { pal: ['#5f9150', '#7fa75c', '#99a066', '#66804a', '#a9a68a', '#80877e', '#a89a78'], sea: ['#6db5a8', '#145a66'], dry: .06, mini: [112, 166, 92], wood: [48, 104, 60], rock: [0x838a80, 1],
    woods: [['bambooA', 6], ['hinokiA', 5], ['fig', 1], ['pineA', 2], ['treefernA', 1]], under: { g: ['grass', 'tall', 'fern'], b: ['azaleaA', 'fern', 'azaleaA', 'bush2'], f: 'flower', m: 1.4 } },
  { pal: ['#a3b0a0', '#b9c2b8', '#a99a86', '#97a295', '#c4cacb', '#8e98a4', '#a9a7a0'], sea: ['#86b4c4', '#1f4f68'], dry: .2, mini: [220, 228, 230], wood: [88, 116, 114], rock: [0x87909c, 0],
    woods: [['snowy', 4], ['krumA', 4], ['snowy2', 3], ['dwarfA', 3], ['bare3', 1]], under: { g: ['dryl', 'dryg'], b: ['dwarfA', 'cushionA', 'cushionA'], f: 'flowerCottonA', m: .9 } }];
// Kartenübersicht: Farbe einer Zelle, die es nur auf diesen Karten gibt (Ruinen, Mauer, Eis, Wasserfall), sonst null
const SKIN = [null, [196, 186, 152], [222, 210, 170], [206, 196, 160], [132, 98, 62]], ICE = [214, 234, 242], OPEN = [46, 104, 134], CRACK = [134, 182, 204], FALL = [236, 246, 250], RUBBLE = [198, 172, 128];
export function miniA(M, i) { const x = M.ex; if (!x) return null; if (x.skin?.[i]) return SKIN[x.skin[i]]; if (x.ice?.[i]) return ICE; if (x.slow?.[i] === 2) return RUBBLE; if (x.falls && M.ter[i] === 1) { const X = i % M.N + .5, Y = ((i / M.N) | 0) + .5; for (const f of x.falls) if (Math.hypot(X - f[0] - f[2] * .8, Y - f[1] - f[3] * .8) < 1.9) return FALL; } return null; }
export const miniIce = st => (st === 1 ? CRACK : st === 2 ? OPEN : ICE);
