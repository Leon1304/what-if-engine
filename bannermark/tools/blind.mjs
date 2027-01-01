// Welche Dreiecke eines Gebäudes sind aus keiner Spielkamera zu sehen (Unterseiten, Überlapptes, Inneres)? Gezeichnet wird das Modell im Rechner aus allen Blickrichtungen in einen Tiefenpuffer.
// pack.mjs schreibt je Dreieck ein Bit (base64) als extras.b an das Netz; figs.js lässt sie in der mittleren und fernen Fassung weg. Gelöscht wird nichts
// P = Punkte in m (x, y, z …), I = Ecken je Dreieck → Uint8Array, 1 = unsichtbar
const GRAD = Math.PI / 180, RICHT = []; for (let q = 0; q < 4; q++) for (const d of [-20, 20]) for (const e of [14, 34, 52, 68]) RICHT.push([(q * 90 + d) * GRAD, e * GRAD]);      // vier Vierteldrehungen, Rand des Bildes links und rechts, flach (Kameraflüge) bis steil
export function blind(P, I, px = .018) {
  const n = I.length / 3, N = P.length / 3, out = new Uint8Array(n).fill(1), X = new Float32Array(N), Y = new Float32Array(N), Z = new Float32Array(N);
  for (const [a, e] of RICHT) {
    const ca = Math.cos(a), sa = Math.sin(a), ce = Math.cos(e), se = Math.sin(e); let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9;
    for (let i = 0; i < N; i++) { const x = P[i * 3], y = P[i * 3 + 1], z = P[i * 3 + 2], h = x * sa + z * ca; X[i] = (x * ca - z * sa) / px; Y[i] = (y * ce - h * se) / px; Z[i] = y * se + h * ce; if (X[i] < x0) x0 = X[i]; if (X[i] > x1) x1 = X[i]; if (Y[i] < y0) y0 = Y[i]; if (Y[i] > y1) y1 = Y[i]; }
    const W = Math.ceil(x1 - x0) + 2, H = Math.ceil(y1 - y0) + 2, D = new Float32Array(W * H).fill(-1e9), T = new Int32Array(W * H).fill(-1);
    for (let t = 0; t < n; t++) {
      const a = I[t * 3], b = I[t * 3 + 1], c = I[t * 3 + 2], ax = X[a] - x0, ay = Y[a] - y0, bx = X[b] - x0, by = Y[b] - y0, cx = X[c] - x0, cy = Y[c] - y0, d = (bx - ax) * (cy - ay) - (by - ay) * (cx - ax); if (d <= 1e-9) continue;      // abgewandt
      const l = Math.ceil(Math.min(ax, bx, cx)), r = Math.floor(Math.max(ax, bx, cx)), u = Math.ceil(Math.min(ay, by, cy)), o = Math.floor(Math.max(ay, by, cy));
      for (let y = u; y <= o; y++) for (let x = l; x <= r; x++) { const p = ((bx - x) * (cy - y) - (by - y) * (cx - x)) / d, q = ((cx - x) * (ay - y) - (cy - y) * (ax - x)) / d; if (p < 0 || q < 0 || p + q > 1) continue; const z = p * Z[a] + q * Z[b] + (1 - p - q) * Z[c], k = y * W + x; if (z > D[k]) { D[k] = z; T[k] = t; } }
    }
    for (const t of T) if (t >= 0) out[t] = 0;
  } return out;
}
// Alle Gebäude eines gltf-transform-Dokuments: extras.b setzen. Mauern und Tore bleiben, sie stehen auch schräg
export function merke(doc) {
  const war = new Set();
  for (const r of doc.getRoot().listScenes()[0].listChildren()) {
    if (/_(walls|wallw|gates|gatew)/.test(r.getExtras().m || r.getName())) continue; const P = [], I = [], L = [];
    r.traverse(k => { const m = k.getMesh(); if (!m) return; const w = k.getWorldMatrix(); for (const p of m.listPrimitives()) { const a = p.getAttribute('POSITION'), e = [], o = P.length / 3, X = p.getIndices().getArray(); for (let i = 0; i < a.getCount(); i++) { a.getElement(i, e); for (let d = 0; d < 3; d++) P.push(w[d] * e[0] + w[4 + d] * e[1] + w[8 + d] * e[2] + w[12 + d]); } L.push([p, I.length / 3, X.length / 3]); for (const i of X) I.push(i + o); } });
    const b = blind(P, I); for (const [p, von, n] of L) { const q = Buffer.alloc(Math.ceil(n / 8)); for (let t = 0; t < n; t++) if (b[von + t]) q[t >> 3] |= 1 << (t & 7); if (war.has(p)) { const a = Buffer.from(p.getExtras().b, 'base64'); for (let i = 0; i < q.length; i++) q[i] &= a[i]; } war.add(p); p.setExtras({ ...p.getExtras(), b: q.toString('base64') }); }      // ein Netz an zwei Stellen: nur, was an keiner zu sehen ist
  }
}
