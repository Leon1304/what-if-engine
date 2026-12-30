// Streugut der Landschaft (Bäume, Felsen, Halme, Kleinkram an den Häusern): ein Zeichenaufruf je Modellteil statt einer je Kachel und Modell. Die Exemplare liegen nach Kacheln sortiert bereit; ins Zeichenfeld kommen nur die Kacheln,
// die im Bild stehen oder deren Schatten hineinfallen kann. Kacheln kommen mit Vorlauf (RAND) und dann häppchenweise nach, nur was sonst fehlen würde, sofort: Es ploppt nichts auf, und kein Schwenk muss viel auf einmal umräumen
import * as THREE from 'three';
const K = 18, RAND = 5, HAPPEN = 1500, PV = new THREE.Matrix4(), P = new THREE.Vector3(), Q = new THREE.Matrix4(), WHITE = new THREE.Color(1, 1, 1);
// Sechs Ebenen einer Kamera, nach innen gerichtet
function planes(m, out) { const e = m.elements; for (let i = 0; i < 6; i++) { const r = i >> 1, s = i & 1 ? -1 : 1, a = e[3] + s * e[r], b = e[7] + s * e[4 + r], c = e[11] + s * e[8 + r], d = e[15] + s * e[12 + r], l = Math.hypot(a, b, c) || 1; out[i * 4] = a / l; out[i * 4 + 1] = b / l; out[i * 4 + 2] = c / l; out[i * 4 + 3] = d / l; } }
// 2 = im Bild, 1 = knapp daneben, 0 = weit weg
function seen(F, B, i) { let r = 2; for (let k = 0; k < 24; k += 4) { const a = F[k], b = F[k + 1], c = F[k + 2], d = a * B[i + (a > 0 ? 3 : 0)] + b * B[i + (b > 0 ? 4 : 1)] + c * B[i + (c > 0 ? 5 : 2)] + F[k + 3]; if (d < -RAND) return 0; if (d < 0) r = 1; } return r; }
// Alle Felder einer Landschaft und ihr Kachelraster
export class Streu {
  constructor(ter, scene, root, size) { this.ter = ter; this.scene = scene; this.root = root; const n = this.n = Math.ceil(size / K); this.box = new Float32Array(n * n * 6); for (let i = 0; i < n * n; i++) this.box.set([1e9, 1e9, 1e9, -1e9, -1e9, -1e9], i * 6); this.v = new Uint8Array(n * n); this.s = new Uint8Array(n * n); this.d = new Float32Array(n * n); this.F = []; this.a = new Float32Array(24); this.b = new Float32Array(24); this.wach = true; this.on = (r, s, cam) => this.cull(r, cam); scene.onBeforeRender = this.on; }
  tile(x, z) { const n = this.n; return Math.min(n - 1, Math.max(0, Math.floor(z / K))) * n + Math.min(n - 1, Math.max(0, Math.floor(x / K))); }
  // Kacheln, die in eine neue Schattenkarte gehören (schatten.js: _beginn); gelten bis zur nächsten Karte
  sonne(cam) { const { b, s, box } = this; planes(PV.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse), b); for (let i = 0; i < s.length; i++) s[i] = box[i * 6] <= box[i * 6 + 3] && seen(b, box, i * 6) ? 1 : 0; this.wach = true; }
  // Läuft vor jedem Zeichnen der Szene, wenn die Kamera feststeht
  cull(r, cam) {
    const { a, v, s, box, d } = this, n = v.length; planes(PV.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse), a);
    let ch = this.wach; for (let i = 0; i < n; i++) { if (box[i * 6] > box[i * 6 + 3]) continue; const p = seen(a, box, i * 6); if (p !== v[i]) { v[i] = p; ch = true; } } if (!ch) return; this.wach = false;
    P.setFromMatrixPosition(cam.matrixWorld); for (let i = 0; i < n; i++) if (v[i] || s[i]) d[i] = ((box[i * 6] + box[i * 6 + 3]) / 2 - P.x) ** 2 + ((box[i * 6 + 2] + box[i * 6 + 5]) / 2 - P.z) ** 2; let left = HAPPEN; for (const f of this.F) if (!f.hid) { const w = f.want(v, s); if (w > 1 || w && left > 0) left -= f.fill(v, s, d); else if (w) this.wach = true; }
  }
  drop() { if (this.scene.onBeforeRender === this.on) this.scene.onBeforeRender = () => {}; for (const f of this.F) f.m.dispose(); this.F.length = 0; }
}
// Alle Exemplare eines Modellteils auf der ganzen Karte. Neu füllen: begin(), put(…), end(); einzelne ändern: set(…), tint(…). Die Nummer bleibt die Reihenfolge beim Füllen, wenn schon nach Kacheln sortiert gefüllt wird
export class Feld {
  constructor(st, geo, mat, cap, o = {}) { this.st = st; this.geo = geo; this.mat = mat; this.o = o; this.cast = !!o.cast; this.pad = o.pad ?? .5; this.hid = false; this.n = this.len = this.main = this.all = this.ver = 0; this.src = new Float32Array(cap * 16); this.col = o.color ? new Float32Array(cap * 3) : null; this.T = []; this._make(cap); st.F.push(this); }
  _make(cap) { const old = this.m, m = this.m = new THREE.InstancedMesh(old?.geometry || this.geo, this.mat, cap); this.cap = cap; m.feld = this; m.frustumCulled = false; m.castShadow = this.cast; m.receiveShadow = true; m.matrixAutoUpdate = false; m.instanceMatrix.setUsage(THREE.DynamicDrawUsage); if (this.col) this._hue(); m.count = 0; m.visible = false; m.onBeforeShadow = () => { m.count = this.all; }; m.onAfterShadow = () => { m.count = this.main; }; if (old) { old.removeFromParent(); old.dispose(); } this.st.root.add(m); }
  _hue() { this.m.instanceColor = new THREE.InstancedBufferAttribute(new Float32Array(this.cap * 3).fill(1), 3).setUsage(THREE.DynamicDrawUsage); }
  begin() { this.n = 0; }
  put(M, c) { if (this.n >= this.cap) { const s = this.src, q = this.col; this._make(this.cap * 2); this.src = new Float32Array(this.cap * 16); this.src.set(s); if (q) { this.col = new Float32Array(this.cap * 3); this.col.set(q); } } const i = this.n++; this.src.set(M.elements, i * 16); if (this.col) (c || WHITE).toArray(this.col, i * 3); return i; }
  // Nach Kacheln ordnen und die Hüllen der Kacheln mitwachsen lassen
  end() {
    const { st, n, src, col } = this, B = st.box, L = new Map(), g = this.geo.boundingSphere || (this.geo.computeBoundingSphere(), this.geo.boundingSphere); let last = -1, flat = true; for (let i = 0; i < n; i++) { const o = i * 16, k = st.tile(src[o + 12], src[o + 14]); if (k < last) flat = false; last = k; let l = L.get(k); if (!l) L.set(k, l = []); l.push(i); const s = Math.hypot(src[o], src[o + 1], src[o + 2]); if (!s) continue; P.copy(g.center).applyMatrix4(Q.fromArray(src, o)); const r = g.radius * s + this.pad, b = k * 6; B[b] = Math.min(B[b], P.x - r); B[b + 1] = Math.min(B[b + 1], P.y - r); B[b + 2] = Math.min(B[b + 2], P.z - r); B[b + 3] = Math.max(B[b + 3], P.x + r); B[b + 4] = Math.max(B[b + 4], P.y + r); B[b + 5] = Math.max(B[b + 5], P.z + r); }
    if (!flat) { const s = src.slice(0, n * 16), c = col?.slice(0, n * 3); let j = 0; for (const l of L.values()) for (const i of l) { src.set(s.subarray(i * 16, i * 16 + 16), j * 16); if (c) col.set(c.subarray(i * 3, i * 3 + 3), j * 3); j++; } }
    // k Kachel, a erstes Exemplar, n Anzahl, at Platz im Zeichenfeld (-1 = nicht drin), on 0 fehlt, 1 nur für den Schatten, 2 für Bild und Schatten
    let a = 0; this.T = [...L].map(([k, l]) => { const t = { k, a, n: l.length, at: -1, on: 0 }; a += l.length; return t; }); this.len = n; this.main = this.all = this.m.count = 0; this.m.visible = false; this.neu = true; this.ver++; this.ref = this.cast ? src.slice(0, n * 16) : null; st.wach = true;
  }
  // 2 = es fehlt etwas Sichtbares, 1 = Vorlauf oder Ballast, 0 = alles da
  want(v, s) { let r = this.neu ? 1 : 0; for (const t of this.T) { const p = v[t.k], q = this.cast ? s[t.k] : 0; if (p === 2 && t.on < 2 || q === 2 && !t.on) return 2; if (t.on !== (p ? 2 : q ? 1 : 0)) r = 1; } return r; }
  fill(v, s, d) {
    const m = this.m, A = m.instanceMatrix, c = m.instanceColor, L = []; this.neu = false; for (const t of this.T) { t.on = v[t.k] ? 2 : this.cast && s[t.k] ? 1 : 0; t.at = -1; if (t.on) L.push(t); } L.sort((p, q) => q.on - p.on || d[p.k] - d[q.k]); let n = 0; this.main = 0;
    for (const t of L) { t.at = n; A.array.set(this.src.subarray(t.a * 16, (t.a + t.n) * 16), n * 16); if (c && this.col) c.array.set(this.col.subarray(t.a * 3, (t.a + t.n) * 3), n * 3); n += t.n; if (t.on > 1) this.main = n; }
    this.all = n; m.count = this.main; m.visible = n > 0 && !this.hid; if (n) for (const [b, w] of [[A, 16], [c, 3]]) if (b) { b.clearUpdateRanges(); b.addUpdateRange(0, n * w); b.needsUpdate = true; } return n;
  }
  // Vor dem Zeichnen in die Schattenkarte: Alle ihre Kacheln müssen im Zeichenfeld stehen
  sorge() { const { v, s, d } = this.st; if (this.neu || this.T.some(t => s[t.k] && !t.on)) this.fill(v, s, d); }
  hide(on) { if (on === this.hid) return; this.hid = on; this.m.visible = !on && this.all > 0; this.st.wach = true; }
  // Platz von Exemplar i im Zeichenfeld
  _at(i) { let a = 0, b = this.T.length - 1; while (a < b) { const k = (a + b + 1) >> 1; if (this.T[k].a <= i) a = k; else b = k - 1; } const t = this.T[a]; return t && t.at >= 0 ? t.at + i - t.a : -1; }
  _up(b, i, w) { b.addUpdateRange(i * w, w); b.needsUpdate = true; }
  // ver zählt Änderungen, die man im Schatten sieht; Zittern beim Hacken nicht
  set(i, M) { this.src.set(M.elements, i * 16); const R = this.ref; if (R) for (let k = 0; k < 16; k++) if (Math.abs(R[i * 16 + k] - M.elements[k]) >= .08) { R.set(M.elements, i * 16); this.ver++; break; } const k = this._at(i); if (k < 0) return; M.toArray(this.m.instanceMatrix.array, k * 16); this._up(this.m.instanceMatrix, k, 16); }
  tone(i, c) { return this.col ? c.fromArray(this.col, i * 3) : c.set(1, 1, 1); }
  tint(i, c) { if (!this.col) { this.col = new Float32Array(this.cap * 3).fill(1); this._hue(); } c.toArray(this.col, i * 3); const k = this._at(i); if (k < 0) return; c.toArray(this.m.instanceColor.array, k * 3); this._up(this.m.instanceColor, k, 3); }
  // Leeres Feld einmal zeigen: legt Netz und Zeichenfeld schon in der Grafikkarte an
  warm(on) { if (!this.all || this.hid) this.m.visible = on; if (on && this.hid) this.m.count = 0; else if (!on) this.m.count = this.main; }
  drop() { const i = this.st.F.indexOf(this); if (i >= 0) this.st.F.splice(i, 1); this.m.removeFromParent(); this.m.dispose(); }
}
