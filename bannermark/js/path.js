// Wegfindung auf dem Zellraster: A* für einzelne, Flussfelder für Gruppen und weite Wege.
// block: 0 frei · 1 Wasser oder Fels · 2 Rohstoff · 3 Gebäude · 4 Spieße (sperren nur fremde Reiter). gate: Team + 1 = dieses Team darf durch, 255 = alle
// team = Teamnummer, für Reiter + 32 (siehe World.pt)
import { C } from './data.js';
export class Paths {
  constructor(N) { this.N = N; this.block = new Uint8Array(N * N); this.gate = new Uint8Array(N * N); this.g = new Float64Array(N * N); this.from = new Int32Array(N * N); this.mark = new Int32Array(N * N); this.run = 0; this.heap = new Int32Array(N * N * 8 + 16); this.key = new Float64Array(N * N * 8 + 16); this.flows = new Map(); this.ver = 0; this.cut = 0; this.bk = []; this.fast = null; this.cheap = 1; this.kin = null; }      // fast = 1 auf der Kaiserstraße (land.js), cheap = Kosten je Zelle dort
  pass(i, team) { const b = this.block[i]; return !b || (b === 4 ? team < 32 || this.gate[i] === team - 31 || (this.kin !== null && this._kin(i, team)) : this.gate[i] === (team & 31) + 1 || this.gate[i] === 255 || (this.kin !== null && this._kin(i, team))); }
  _kin(i, team) { const g = this.gate[i]; return g > 0 && g < 255 && this.kin[team & 31]?.[g - 1] === 2; }      // Tore und Spieße von Verbündeten (diplo.js); ohne Diplomatie ist kin null
  free(x, y, team) { const N = this.N; return x >= 0 && y >= 0 && x < N && y < N && this.pass(y * N + x, team); }
  cell(x, y) { const N = this.N; return Math.min(N - 1, Math.max(0, Math.floor(y / C))) * N + Math.min(N - 1, Math.max(0, Math.floor(x / C))); }
  // Nächste freie Zelle um (x, y), ringförmig gesucht
  near(x, y, team, max = 40, from = -1) { if (this.wide) return this._nearOpen(x, y, team, max, from); if (this.free(x, y, team)) return y * this.N + x; for (let r = 1; r <= max; r++) { let b = -1, bd = 1e9; for (let j = -r; j <= r; j++) for (let i = -r; i <= r; i++) { if (Math.max(Math.abs(i), Math.abs(j)) !== r || !this.free(x + i, y + j, team)) continue; const d = i * i + j * j; if (d < bd) { bd = d; b = (y + j) * this.N + x + i; } } if (b >= 0) return b; } return -1; }
  // Karten mit eigenen Regeln (wide, land.js): wie near(), überspringt aber abgeschlossene Lücken zwischen Gebäuden, Wald, Fels und Lava. Sonst gälte ein Ziel dort als unerreichbar und ein ganzes Heer bliebe stehen. from = Zelle, von der jemand kommt: Steht er selbst in der Lücke, gilt sie
  _nearOpen(x, y, team, max, from) { const me = from >= 0 && this.pass(from, team) ? this.pocket(from, team) : 0, ok = c => { const q = this.pocket(c, team); return !q || q === me; }; let first = -1; if (this.free(x, y, team)) { first = y * this.N + x; if (ok(first)) return first; } for (let r = 1; r <= max; r++) { let b = -1, bd = 1e9; for (let j = -r; j <= r; j++) for (let i = -r; i <= r; i++) { if (Math.max(Math.abs(i), Math.abs(j)) !== r || !this.free(x + i, y + j, team)) continue; const d = i * i + j * j, c = (y + j) * this.N + x + i; if (first < 0) first = c; if (d < bd && ok(c)) { bd = d; b = c; } } if (b >= 0) return b; } return first; }
  // Nummer der abgeschlossenen Lücke (weniger als 400 Zellen), in der die begehbare Zelle c liegt; 0 = offenes Land. Gemerkt, bis sich am Boden etwas ändert
  pocket(c, team) {
    if (!this.pass(c, team)) return 0; const N = this.N, K = this.pk ||= new Map(); let k = K.get(team); if (!k) K.set(team, k = { ver: '', a: new Int32Array(N * N), id: 0, base: 0 }); const ver = this.ver + this.cut * 1e7; if (k.ver !== ver) { k.ver = ver; k.base = k.id; } const A = k.a; if (A[c] > k.base) return A[c] & 1 ? 0 : A[c];
    const id = k.id += 2, Q = [c]; A[c] = id; let open = false; for (let h = 0; h < Q.length && !open; h++) { const i = Q[h], x = i % N; for (const j of [x ? i - 1 : -1, x < N - 1 ? i + 1 : -1, i - N, i + N]) if (j >= 0 && j < N * N && A[j] !== id && this.pass(j, team)) { if (A[j] > k.base || Q.length >= 400) { open = true; break; } A[j] = id; Q.push(j); } }
    if (!open) return id; k.id += 2; for (const i of Q) A[i] = id + 1; return 0;
  }
  // Freie Sicht für den Boden: darf eine Figur geradeaus laufen? (Welteinheiten)
  clear(ax, ay, bx, by, team, w = .34) { const dx = bx - ax, dy = by - ay, L = Math.sqrt(dx * dx + dy * dy); if (L < .01) return true; const n = Math.ceil(L / .5), px = -dy / L * w, py = dx / L * w; for (let i = 0; i <= n; i++) { const x = ax + dx * i / n, y = ay + dy * i / n; if (!this.pass(this.cell(x + px, y + py), team) || !this.pass(this.cell(x - px, y - py), team)) return false; } return true; }
  // A*: von Zelle s zum Rechteck R = [x0, y0, x1, y1]; adj = 1: daneben stehen genügt. Findet nichts: Weg zum nächstgelegenen Punkt, part = true (cut = nur abgebrochen, weil es weit ist)
  find(s, R, team, adj = 0, cap = 9000) {
    const { N, g, from, mark, heap, key } = this, run = ++this.run, [x0, y0, x1, y1] = [R[0] - adj, R[1] - adj, R[2] + adj, R[3] + adj]; let n = 0, best = s, bh = 1e9, used = 0;
    const hx = i => { const x = i % N, y = (i / N) | 0, dx = x < x0 ? x0 - x : x > x1 ? x - x1 : 0, dy = y < y0 ? y0 - y : y > y1 ? y - y1 : 0; return dx > dy ? dx + dy * .414 : dy + dx * .414; }, F = this.fast, ck = this.cheap;
    const push = (i, f) => { let k = n++; while (k) { const p = (k - 1) >> 1; if (key[p] <= f) break; key[k] = key[p]; heap[k] = heap[p]; k = p; } key[k] = f; heap[k] = i; };
    const pop = () => { const t = heap[0], i = heap[--n], f = key[n]; let k = 0; for (;;) { let c = k * 2 + 1; if (c >= n) break; if (c + 1 < n && key[c + 1] < key[c]) c++; if (key[c] >= f) break; key[k] = key[c]; heap[k] = heap[c]; k = c; } key[k] = f; heap[k] = i; return t; };
    g[s] = 0; from[s] = -1; mark[s] = run * 2; push(s, F ? hx(s) * ck : hx(s));
    while (n) {
      const i = pop(); if (mark[i] === run * 2 + 1) continue; mark[i] = run * 2 + 1; const h = hx(i); if (h < bh) { bh = h; best = i; } if (h < .01) break; if (++used > cap) break;
      const x = i % N, y = (i / N) | 0, l = x > 0 && this.pass(i - 1, team), r = x < N - 1 && this.pass(i + 1, team), u = y > 0 && this.pass(i - N, team), d = y < N - 1 && this.pass(i + N, team);
      const go = (j, c) => { if (mark[j] === run * 2 + 1) return; const v = g[i] + (F && F[j] ? c * ck : c); if (mark[j] === run * 2 && g[j] <= v) return; mark[j] = run * 2; g[j] = v; from[j] = i; push(j, F ? v + hx(j) * ck : v + hx(j)); };
      if (l) go(i - 1, 1); if (r) go(i + 1, 1); if (u) go(i - N, 1); if (d) go(i + N, 1);
      if (l && u && this.pass(i - N - 1, team)) go(i - N - 1, 1.414); if (r && u && this.pass(i - N + 1, team)) go(i - N + 1, 1.414); if (l && d && this.pass(i + N - 1, team)) go(i + N - 1, 1.414); if (r && d && this.pass(i + N + 1, team)) go(i + N + 1, 1.414);
    }
    const o = []; for (let i = best; i >= 0 && i !== s; i = from[i]) o.push(i); o.reverse(); o.part = bh >= .01; o.cut = used > cap; o.used = used; o.end = best; return o;
  }
  // Wegpunkte (Welteinheiten) aus Zellen, Umwege geglättet
  pull(list, ax, ay, team, w) { const N = this.N, P = list.map(i => [(i % N + .5) * C, (((i / N) | 0) + .5) * C]), o = []; let x = ax, y = ay, i = 0; while (i < P.length) { let k = i; for (let j = Math.min(P.length - 1, i + 14); j > i; j--) if (this.clear(x, y, P[j][0], P[j][1], team, w) && (!this.fast || this._keeps(list, i, j, x, y, P[j]))) { k = j; break; } o.push(P[k][0], P[k][1]); [x, y] = P[k]; i = k + 1; } return o; }
  // Führt der Weg über die Straße, darf die Abkürzung sie nicht verlassen
  _keeps(list, i, j, x, y, q) { let on = false; for (let k = i; k <= j && !on; k++) on = !!this.fast[list[k]]; if (!on) return true; const L = Math.sqrt((q[0] - x) * (q[0] - x) + (q[1] - y) * (q[1] - y)), n = Math.ceil(L / .7); let off = 0; for (let k = 1; k <= n; k++) if (!this.fast[this.cell(x + (q[0] - x) * k / n, y + (q[1] - y) * k / n)]) off++; let miss = 0; for (let k = i; k <= j; k++) if (!this.fast[list[k]]) miss++; return off / n <= miss / (j - i + 1) + .05; }
  // Entfernung jeder Zelle zum Ziel (10 gerade, 14 schräg). Wird zwischengespeichert, solange nichts Neues im Weg steht
  flow(goal, team, t) {
    const k = goal * 64 + team, c = this.flows.get(k); if (c && (c.ver === this.ver || t - c.t < 12)) { c.use = t; return c.D; }
    const { N } = this, F = this.fast, c10 = Math.round(10 * this.cheap), c14 = Math.round(14 * this.cheap), D = c?.D || new Int32Array(N * N); D.fill(1e9); D[goal] = 0; const B = this.bk; for (let i = 0; i < 16; i++) (B[i] ||= []).length = 0; B[0].push(goal); let left = 1;
    for (let v = 0; left; v++) { const q = B[v & 15]; for (let h = 0; h < q.length; h++) { const i = q[h]; left--; if (D[i] !== v) continue; const x = i % N, y = (i / N) | 0, l = x > 0 && this.pass(i - 1, team), r = x < N - 1 && this.pass(i + 1, team), u = y > 0 && this.pass(i - N, team), d = y < N - 1 && this.pass(i + N, team);
      const go = (j, c) => { if (F && F[i]) c = c === 10 ? c10 : c14; if (D[j] > v + c) { D[j] = v + c; B[(v + c) & 15].push(j); left++; } }; if (l) go(i - 1, 10); if (r) go(i + 1, 10); if (u) go(i - N, 10); if (d) go(i + N, 10); if (l && u && this.pass(i - N - 1, team)) go(i - N - 1, 14); if (r && u && this.pass(i - N + 1, team)) go(i - N + 1, 14); if (l && d && this.pass(i + N - 1, team)) go(i + N - 1, 14); if (r && d && this.pass(i + N + 1, team)) go(i + N + 1, 14); } q.length = 0; }
    this.flows.set(k, { D, ver: this.ver, t, use: t }); if (this.flows.size > 26) { let o = null, ot = 1e9; for (const [k, f] of this.flows) if (f.use < ot) { ot = f.use; o = k; } this.flows.delete(o); } return D;
  }
  // Nächster Schritt bergab im Flussfeld
  down(D, i, team) { const N = this.N, x = i % N, y = (i / N) | 0; let b = i, bv = D[i]; const l = x > 0 && this.pass(i - 1, team), r = x < N - 1 && this.pass(i + 1, team), u = y > 0 && this.pass(i - N, team), d = y < N - 1 && this.pass(i + N, team), t = j => { if (D[j] < bv) { bv = D[j]; b = j; } };
    if (l) t(i - 1); if (r) t(i + 1); if (u) t(i - N); if (d) t(i + N); if (l && u && this.pass(i - N - 1, team)) t(i - N - 1); if (r && u && this.pass(i - N + 1, team)) t(i - N + 1); if (l && d && this.pass(i + N - 1, team)) t(i + N - 1); if (r && d && this.pass(i + N + 1, team)) t(i + N + 1); return b; }
}
