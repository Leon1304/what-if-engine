// Oberflächen der Bauten von Mali (19, Lehm statt Holz) und der Völker 28–44: nicht aus der Farbe geraten (stuff in assets.js), sondern nachgeschlagen. Je Volk stehen hier die Grundfarben aus blender/<volk>.py mit
// ihrem Stoff; eine Fläche bekommt den Stoff der ähnlichsten Grundfarbe (der Farbton zählt, Schatten und Streuung kaum). Was keiner nahe kommt, wird weiter geraten.
// Bis zu vier Buchstaben: steile Fläche, Schräge, waagrechte Fläche, Boden (fehlt einer, gilt der davor); danach die Farben, dahinter wahlweise ein Muster für den Modellnamen.
// Neue Grundfarbe im Blender-Skript → hier eintragen. Ältere Völker stehen nicht darin und bleiben, wie sie sind.
const LAGE = { Q: 7, H: 8, M: 9, S: 10, Z: 11, P: 12, B: 21, G: 1, E: 2, N: 0 };      // Quader, Holz, Bruchstein, Stroh, Dachziegel, Putz (auch Schiefer, Blei, Lehmdach), Backstein (auch Lehmziegel), Gras, Erde, glatt
const HAUS = /fhome_/;
export const STOFF = {
  19: [['PPPE', [0xc08552, 0xa86f45, 0xd29d68, 0x8f5a38, 0xd9b48a, 0xe9dcc2, 0xd9c7a0, 0xc9a06a]], ['H', [0x6a4a2c, 0x7a5a3a, 0x8a6a48, 0x5a3c24, 0x3a2a22, 0x8a6a44]], ['S', [0xc9a45c, 0xc9b07a, 0xb89a5c, 0xd2b468]], ['M', [0x8e7e6c, 0x9a8a78]], ['G', [0x7fae4a]], ['E', [0xc9a876]],
    ['N', [0x34508a, 0xb5482f, 0x4f8a4a, 0xe6b83a, 0xf2b705, 0x8a3a2a]]],
  28: [['Q', [0xf2e8d2, 0xdccfb2, 0xc4b594, 0xa99c82, 0xb5a582]], ['P', [0xf0e4ca, 0xf2e8d2], HAUS], ['P', [0x56687f, 0x47576d, 0x6d7f95, 0x2a3138, 0x8995a3, 0x7a8795, 0x98a4b0]], ['S', [0xb99a5c, 0x9f8248, 0x8a7440]], ['BZ', [0xa8644a, 0x93543d, 0xba7658, 0xb35f48]],
    ['H', [0x6e4a30, 0x543723, 0x8f6440]], ['N', [0x27459a, 0x1c3274, 0x2c2622, 0x6d2342]], ['G', [0x7f9a50]], ['QQQE', [0xd6c8a4]]],
  29: [['H', [0x2c2420, 0x453830, 0x6e523a, 0x94714c]], ['P', [0xfffaec, 0xe8dcc4, 0xe6cf9f, 0x7f8f98, 0x66757f, 0x73838d, 0x8c9ba3]], ['B', [0x9c4d3b, 0x84402f, 0xb4674e, 0x522b2a]], ['Q', [0xdccfb4, 0xc2b498, 0x9d9484, 0xb8ab94, 0xa0937e]],
    ['BZ', [0xa3623f, 0x8a4f35, 0xba7a52]], ['S', [0xc9a75e, 0xb18e4a, 0xdabd78]], ['G', [0x7a9c4e, 0x3f6d3a, 0x568a48]], ['QQQE', [0xc0ac84]], ['N', [0xe08a98]]],
  30: [['P', [0xfff7e2, 0xf0e4c8, 0xcfc2a8, 0xdc9f42, 0xb87c30, 0x8d3f34]], ['BZ', [0xbe6a45, 0xa35337, 0xd68a62, 0xc8713f, 0xe39a62, 0xa4532d]], ['Q', [0xe0c692, 0xc9ab74, 0xa68a5a, 0xe2cfa6]], ['BZB', [0xcf9c6c]], ['QQQE', [0xc2a16c]],
    ['H', [0x5f3d26, 0x84583a, 0xb08050]], ['N', [0x2c64a8, 0xf0bd3c, 0x3f8f6a, 0x33323a, 0x2a1f1a, 0xd8342f, 0xc8232c]]],
  31: [['P', [0xe3b55a, 0xd4a349, 0xf7f1e3, 0xe4dac4, 0x74ab92, 0x5c937c]], ['Q', [0xb9b1a0, 0x9a9386, 0xb3aa9b, 0x8f887c]], ['BZ', [0xa44c37, 0x8a3c2c, 0xbb6248, 0xb8553c, 0xa24632, 0xc96a4a, 0x9a4a36, 0x86402f, 0xad5a42]],
    ['H', [0x3e2e26, 0x523c30, 0x8a6442, 0x6b4a32]], ['QQQE', [0xb5a582]], ['SSSE', [0x988865, 0x82744f, 0x6f6446, 0x97894f, 0x8a7a4c, 0x6e613c]], ['N', [0x2b4470, 0xb23a30, 0x343b40]]],
  32: [['H', [0xb9803f, 0x96622e, 0xd19a55, 0x5a3a1e, 0xe6c48a, 0xb5302a]], ['Q', [0xf2ecdf, 0xd8cfbc, 0xa39b88]], ['B', [0xb2422f, 0x8d3022, 0xc8604a]], ['PZP', [0x3f8a62, 0x33744f, 0x58a27a, 0x3d8258, 0x2a4634]], ['P', [0x2f8f8c, 0x2c5aa6]], ['N', [0xe0a93a]],
    ['MHQ', [0xa3a097, 0x88857c, 0xbdb9ac]], ['G', [0x7f9550]], ['HHHE', [0x8b7d55]]],
  33: [['B', [0x84362a, 0x62281f, 0x9f4c3a, 0x2a2024, 0x211a21]], ['BZ', [0x9a4a33, 0x823b2a, 0xb0603f]], ['P', [0xf0eadb, 0xd8cfbc]], ['M', [0x8d8f92, 0x6f7276, 0xa9a59c]], ['Q', [0x918b82]], ['HSH', [0x7a6650, 0x5c4a38, 0x967f62]], ['H', [0x2f251c]], ['S', [0x8d7f62, 0x77694f, 0xa39474]],
    ['G', [0x7f8a58]], ['HSHE', [0xb7a273]], ['N', [0xd9cdb0, 0xf0a02c]]],
  34: [['S', [0xccab66, 0xb8934f, 0xdcc083, 0x7d6136]], ['P', [0xf0dfba, 0xdcc391, 0xc9803c, 0xf7f0de]], ['H', [0x7a5233, 0x5e3d25, 0x9c7148, 0x3a2618, 0x5b3a2a]], ['NSS', [0xd9963a]], ['N', [0xf0bd5e]], ['M', [0xb0a48e, 0x91866f, 0xc8bda6]], ['G', [0x86a04c, 0xb9cf5a]], ['HSHE', [0xa58c5e]]],
  35: [['BBPE', [0xcf9464, 0xb97c50, 0x8a583a, 0xe0b98c, 0xd8aa80]], ['Q', [0xeee4d2, 0xd3c5ad, 0xa3927a]], ['N', [0x23539f, 0x1b3f7c, 0x55a0cc, 0xf0b52e, 0x2a1e18]], ['P', [0xa8452c, 0x3b302c, 0x2b2320]], ['H', [0xa26c3e, 0x7c4f30, 0x4c3322]], ['BBPE', [0xb08a5a]]],
  36: [['BBP', [0xf2c795, 0xd8a06c, 0xb27a50]], ['P', [0xf6e6cb, 0xe3cba4, 0xf6f1e6]], ['BBPE', [0xcfa070, 0xbb8a5b, 0x966a45]], ['N', [0x2fa89c, 0x1b7f7b, 0x235066, 0x38302e, 0x4d423d, 0x2a1c17, 0xa63f33, 0xe2a93c]], ['H', [0x9c6236, 0x74452a, 0x472a1c]], ['S', [0xd8bd78, 0xb89a55]], ['BBPE', [0xc49a66]]],
  37: [['Q', [0xc2603f, 0xa04a31, 0x7c3827]], ['P', [0xf0c884, 0xd9a65c]], ['P', [0xc98d5b, 0xb07547, 0x8c5835]], ['N', [0xf3eee3, 0xdfd6c6, 0xc6bba8, 0x3f8a68, 0x2b6650, 0xf0982a, 0xcf4a7c, 0x3a4a8c, 0xa8332c, 0x2c1a14]], ['H', [0x94592f, 0x6b3d21, 0x43271a]], ['S', [0xdcb968, 0xb8944e]], ['BBPE', [0xcda472]]],
  38: [['P', [0xf2e2c4, 0xe6cfa6, 0xc98579]], ['Q', [0xcfc2a4, 0xb8a988, 0x968768]], ['N', [0xf6f0e4, 0xdccfba, 0xa89c8a, 0xe9dfcc, 0x2c5cab, 0x1f3f80, 0x6b3a7c, 0xc48a3c, 0xdca658]], ['Z', [0xe4dccb, 0xd3c8b3, 0xf1ebde]], ['M', [0x9d9484, 0x7f786c]], ['H', [0x9c6a3f, 0x75492c, 0x4a3020, 0x8d7a62, 0x776650, 0xa3907a]], ['QQQE', [0x8f9a58]]],
  39: [['P', [0xa85a34, 0xc98d4e, 0x7b4a34, 0xf0dfb8, 0xd9bf90]], ['H', [0xb98149, 0x935f35, 0xd6a266, 0x452c1e]], ['S', [0x9a7350, 0x7c5a40, 0xb89468, 0x5e4433]], ['N', [0xf2b63c, 0xb5202e, 0xb87836, 0xdba052, 0x84571f, 0xa87428, 0x4f8f78, 0x231815]], ['M', [0xb9b0a0, 0xa39a88]], ['BBPE', [0xb3a45e]]],
  40: [['B', [0xb85f4c, 0x984839, 0xcf7f68]], ['Q', [0xf4f0e6, 0xdcd6c8, 0xb8b1a3]], ['P', [0xf0c0aa, 0xd9937c, 0xe58f76, 0xc4694f, 0xf6efe0, 0xe2d6bf, 0x93a3b1, 0x748492]], ['BZ', [0x9a4a3c, 0xb2614c, 0x7a382c]], ['H', [0x82593a, 0x5b3a26, 0x33221a]], ['S', [0xc4a765, 0x9f8548]], ['N', [0x69ab93, 0x4f8c78]], ['QQQE', [0xb3aea8, 0x99948f, 0xc6b28d]]],
  41: [['S', [0xdcb75c, 0xc79f49, 0xeccd7c]], ['P', [0xf8f3e6, 0xeae0cb, 0xc9763c, 0x3f6d9c, 0xb8895a]], ['HSH', [0x7b6146, 0x65503a]], ['H', [0xa97a4c, 0x7d5735, 0x4b3322, 0xc89a64, 0xb08a58, 0x967045]], ['M', [0xb0a48c, 0xa09480, 0xbcb098]], ['Q', [0xd8c49a, 0xc4ae82]], ['G', [0x93a052, 0x86a24a, 0x7a9644, 0x8aa650]], ['PPPE', [0xcdb27c]], ['N', [0xb8342c, 0xf0ba38, 0x34558c, 0x261c17]]],
  42: [['B', [0xc07146, 0xa35a36, 0xd08a5e, 0xa85c3e, 0xd9a85c]], ['P', [0xf7f3e8, 0xdfd8c6, 0x9fb7bd, 0x7f9aa2]], ['Z', [0xd0703c, 0xb95c30, 0xe08850, 0x4e6072, 0x42525f, 0x637686]], ['S', [0xb59c68, 0x9d8556, 0x86714a]], ['H', [0x2f6b52, 0x255743, 0x54748a, 0x2e3036, 0x444850, 0x86694a, 0x5f4a35, 0xb09672]], ['Q', [0x8b949a, 0x737c83, 0xb59a84, 0x9c8370, 0xe3cf98, 0xcdb67c]], ['G', [0x86a052, 0x7a9a48, 0x90ac58]], ['E', [0xa39a86, 0x6d5138, 0x7f6146, 0xb9a878]], ['N', [0x3f8494, 0x74b0ba, 0x26242a, 0x7a5436, 0xe0ae4c, 0xbf4430]]],
  43: [['P', [0xbb6a45, 0xa65939, 0x773b29, 0xd6926a]], ['P', [0xf4ead8, 0xdccbae, 0xd99a70]], ['Z', [0x2f8a55, 0x1f6340, 0x55a873]], ['M', [0x9b8069, 0x7f6757]], ['H', [0x94603a, 0x6b4327, 0x3f2618]], ['S', [0xd2b878, 0xb0934f]], ['N', [0x5a281b, 0x2a1814, 0x2e2725, 0x463b37, 0x9c4a2c, 0x7a3420, 0xa5302a, 0xe5a52e, 0x2a3f7a]], ['PPPE', [0xb98663]]],
  44: [['Q', [0xb5653f, 0x9c5234, 0xc98258, 0x7c4430]], ['B', [0xb8694a, 0xa1573c]], ['P', [0xeadfc6, 0xdcb268, 0xc79a52]], ['Z', [0x87402b, 0xab5a37]], ['S', [0x8f7f52, 0xb3a068, 0x6f6038, 0x7a6a40, 0xcdb27a, 0xb39458]], ['H', [0x4a2f24, 0x6b4430, 0x7d5236, 0x9a6a44, 0xc09a66, 0xa82f22, 0xc4ae62, 0x9aa24e, 0xdcc98a]], ['N', [0xe2aa3c, 0x3f7f56, 0x5fa684, 0x3a5f8f, 0x7f6a34, 0x4f7f66, 0x261a15]], ['QQQE', [0xb58f62]]],
};
for (const f in STOFF) if (f !== '31') STOFF[f].push(['S', [0xc9a24f, 0xb0893e]]);      // Heu und Stroh aus parts.py (bei Preußen gleicht es dem Ockerputz)
for (const f in STOFF) STOFF[f].push(['N', [0xd9b04a]]);      // Gold (common.py): glatt, nicht Stroh
// Farbe wie im Modell gespeichert: Wurzel der linearen Helligkeit (tools/pack.mjs)
const lin = x => Math.sqrt(x > .04045 ? ((x + .055) / 1.055) ** 2.4 : x / 12.92), T = {};
for (const f in STOFF) T[f] = STOFF[f].flatMap(([k, L, re]) => L.map(h => { const [r, g, b] = [16, 8, 0].map(s => lin((h >> s & 255) / 255) * 255), M = Math.max(r, g, b); return { r: r / M, g: g / M, b: b / M, M, h, re, k: [0, 1, 2, 3].map(i => LAGE[k[Math.min(i, k.length - 1)]]) }; }));
export const BAU = /^(?:hall_\d_|fhome_|uniq_|n|l[45]_(?:hall_2_|fhome_|n))(19|28|29|3\d|4[0-4])(?:_|$)/;
/** Lage und Grundfarbe für die Farbe r, g, b (0–255) an einer Fläche mit Steigung ny in der Höhe y, sonst null */
export function stoff(f, r, g, b, ny, y, n = '') {
  const M = Math.max(r, g, b, 1); let best = null, d = .1; r /= M; g /= M; b /= M;
  for (const q of T[f]) { if (q.re && !q.re.test(n)) continue; const h = M / q.M, e = Math.abs(r - q.r) + Math.abs(g - q.g) + Math.abs(b - q.b) + (h > 1.06 ? (h - 1.06) * .6 : h < .45 ? (.45 - h) * .6 : 0) + Math.max(0, 1 - h) * .04 - (q.re ? .02 : 0); if (e < d) { d = e; best = q; } }
  return best && [best.k[ny < .3 ? 0 : ny < .93 ? 1 : y > .2 ? 2 : 3], best.h];
}
/** Setzt die Lage je Dreieck: Farbe und Steigung gelten für das ganze Dreieck. Der Shader liest die Lage der letzten Ecke (flat), daher wird das Dreieck so gedreht, dass dort eine freie oder passende Ecke steht */
export function belege(g, f, n) {
  const p = g.attributes.position.array, c = g.attributes.color.array, I = g.index.array, N = p.length / 3, set = new Int16Array(N).fill(-1), was = c.slice();
  for (let i = 0; i < I.length; i += 3) {
    const v = [I[i], I[i + 1], I[i + 2]], [a, b, d] = v.map(q => q * 3), ux = p[b] - p[a], uy = p[b + 1] - p[a + 1], uz = p[b + 2] - p[a + 2], vx = p[d] - p[a], vy = p[d + 1] - p[a + 1], vz = p[d + 2] - p[a + 2], ny = uz * vx - ux * vz, A = Math.hypot(uy * vz - uz * vy, ny, ux * vy - uy * vx) || 1, m = k => (c[v[0] * 4 + k] + c[v[1] * 4 + k] + c[v[2] * 4 + k]) / 3;
    const s = stoff(f, m(0), m(1), m(2), ny / A, Math.min(p[a + 1], p[b + 1], p[d + 1]), n), L = s ? s[0] : was[v[2] * 4 + 3]; let k = [2, 1, 0].find(k => set[v[k]] === L) ?? [2, 1, 0].find(k => set[v[k]] < 0) ?? 2;
    if (set[v[k]] < 0) { set[v[k]] = L; c[v[k] * 4 + 3] = L; } for (let j = 0; j < 3; j++) I[i + j] = v[(k + 1 + j) % 3];
  }
}
