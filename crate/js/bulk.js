// Großlieferungen (Leon 01.12.2026: „teilweise größere Lieferungen, sowohl als Lkw als auch Schacht abwechselnd“).
// Eine Bestellung ab BIG.min Stück ist eine Großlieferung; sie kommt abwechselnd (eco.S.bigNext)
//   'truck' – ein Lieferwagen fährt durch die Hofeinfahrt, setzt eine oder mehrere Europaletten mit der Ware neben sich ab und fährt rückwärts wieder hinaus
//             (Ware liegt geordnet auf den Paletten; abholen per Hand, Hubwagen oder Stapler – vehicles.js koppelt, was auf einer Palette liegt)
//   'chute' – Sammellieferung im Schacht: alles fällt in einem Schwall (stations.js, Einträge mit bulk: true)
// Lieferwagen ohne Physik (nur Bild), Lage = Funktion der Spielzeit seit Ankunft (eco.S.time). Modul (app.use): name · init · update · save/load/clear.
// Schnittstelle: arrive(order) → 'truck' | 'chute' | null (stations.queueDelivery fragt vorher) · runs (Tests)
import * as THREE from 'three';
import { makeVehicle } from './people.js';
import { expandKit } from './stations.js';
import { pack } from './layout.js';

export const BIG = { min: 20, tIn: 9, tUn: 4.5, tOut: 8, drop: 1.4 };
const STREET = new THREE.Vector3(52, 0, -3.8), GATE = new THREE.Vector3(41.6, 0, -3.8), STOP = new THREE.Vector3(22.5, 0, -10.0);   // freie Hofecke nördlich der Lkw-Buchten (≥ 0,4 m an Bucht 3)   // three-Koordinaten (Hof östlich der Halle)
const PAL_AREA = { w: 1.06, d: .66, h: 1.2 };   // etwas Rand, damit nichts von der Kante rollt
const smooth = x => x <= 0 ? 0 : x >= 1 ? 1 : x * x * (3 - 2 * x);

export class Bulk {
  constructor() { this.name = 'bulk'; this.runs = []; this.van = null; }
  init(app) { this.app = app; app.bulk = this; }
  // Bestellung angekommen: Großlieferung? → Weg wählen (abwechselnd)
  arrive(order) {
    const S = this.app.eco?.S, n = order.lines.reduce((s, l) => s + l.qty, 0);
    if (!S || n < BIG.min) return null;
    const mode = S.bigNext === 'chute' ? 'chute' : 'truck'; S.bigNext = mode === 'truck' ? 'chute' : 'truck';
    const t = this.app.t;
    if (mode === 'truck') {
      const keys = []; for (const l of order.lines) for (let i = 0; i < l.qty; i++) keys.push(...expandKit({ key: l.key, mods: l.mods || [] }));
      this.runs.push({ keys, t0: S.time, dropped: false });
      this.app.ui?.toast(t('bulk.truck', { n }), 'info'); this.app.audio?.play('truck');
    } else this.app.ui?.toast(t('bulk.chute', { n }), 'info');
    this.app.events?.('bigDelivery', { mode, n });
    return mode;
  }
  // ---------- Weg des Lieferwagens: Straße → Einfahrt → Halteplatz (vorwärts), zurück rückwärts ----------
  _path() {
    if (this.P) return this.P;
    const a = STREET, b = GATE, c = STOP, L1 = a.distanceTo(b), L2 = b.distanceTo(c);
    const d1 = b.clone().sub(a).normalize(), d2 = c.clone().sub(b).normalize();
    return this.P = { a, b, c, L1, L2, L: L1 + L2, d1, d2, right: new THREE.Vector3(-d2.z, 0, d2.x) };   // rechts in Fahrtrichtung (Beifahrerseite, weg von den Lkw-Spuren)
  }
  _at(s) {   // Lage bei Weglänge s: Punkt + Blickrichtung (an der Einfahrt weich übergeblendet)
    const P = this._path(), p = s <= P.L1 ? P.a.clone().addScaledVector(P.d1, s) : P.b.clone().addScaledVector(P.d2, Math.min(s, P.L) - P.L1);
    const k = smooth((s - P.L1 + 2.5) / 5), dir = P.d1.clone().lerp(P.d2, k).normalize();
    return { p, dir };
  }
  // Palettenplätze neben dem Halteplatz (rechts, nebeneinander in Fahrtrichtung)
  _spot(i) { const P = this._path(); return STOP.clone().addScaledVector(P.right, 2.1).addScaledVector(P.d2, (i % 3 - 1) * 1.45).addScaledVector(P.right, Math.floor(i / 3) * 1.05); }
  _drop(run) {
    const V = this.app.vehicles; if (!V?._makePallet) { this._fallback(run); return; }
    const P = this._path(), q = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), Math.atan2(-P.d2.z, P.d2.x));
    // Ware auf Paletten verteilen (so viele, wie geordnet daraufpassen)
    const groups = []; let cur = [];
    for (const k of run.keys) { const next = cur.concat(k); if (cur.length && pack(next.map(x => x.key), PAL_AREA).top > PAL_AREA.h) { groups.push(cur); cur = [k]; } else cur = next; }
    if (cur.length) groups.push(cur);
    let slot = 0;
    for (const g of groups) {
      let p = null; for (; slot < 9 && !p; slot++) { const c = this._spot(slot).setY(.005); if (!this.app.phys.overlaps(V._palTpl().boxes, c.clone().setY(.05), q)) p = c; }
      if (!p) p = this._spot(slot++).setY(.005 + 1.5);   // alles belegt: oben drauf (fällt dann)
      const pal = V._makePallet(p, q, null, true); pal.del = true;
      const its = g.map(k => this.app.items.create(k.key, k.mods || []));
      this.app.stations.lay(q, p.clone().setY(p.y + .144), PAL_AREA, its);
    }
    run.dropped = true; this.app.audio?.play('hydraulic'); this.app.events?.('bigUnloaded', { pallets: groups.length });
  }
  _fallback(run) { for (const k of run.keys) this.app.stations.chuteQueue.push(k); run.dropped = true; }   // ohne Paletten-Modul: in den Schacht
  _van() {
    if (this.van !== null) return this.van;
    if (!this.app.world?._meshOf) return (this.van = false);
    try { const V = makeVehicle(this.app, 'v_van'); V.obj.visible = false; this.app.scene.add(V.obj); this.van = V;
      V.obj.traverse(o => { if (o.isMesh && o.material?.name === 'trf_paint') { o.material = o.material.clone(); o.material.color.set('#e8e6de'); } });
    } catch (e) { this.van = false; }
    return this.van;
  }
  update() {
    const S = this.app.eco?.S; if (!S) return;
    const r = this.runs[0], van = this._van();
    if (!r) { if (van) van.obj.visible = false; return; }
    const t = S.time - r.t0, P = this._path(), T1 = BIG.tIn, T2 = T1 + BIG.tUn, T3 = T2 + BIG.tOut;
    if (!r.dropped && t >= T1 + BIG.drop) this._drop(r);
    if (t >= T3) { this.runs.shift(); if (van) van.obj.visible = false; return; }
    if (!van) return;
    const s = t < T1 ? P.L * smooth(t / T1) : t < T2 ? P.L : P.L * (1 - smooth((t - T2) / BIG.tOut));
    const { p, dir } = this._at(s);
    van.obj.visible = true; van.obj.position.copy(p); van.obj.rotation.set(0, Math.atan2(-dir.z, dir.x), 0);
    const roll = s / .36; for (const w of van.wheels || []) w.quaternion.copy(w.userData.rest).multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 0, 1), -roll));
  }
  save() { return { runs: this.runs.map(r => ({ keys: r.keys, t0: r.t0, dropped: r.dropped })) }; }
  load(d) { this.runs = (d?.runs || []).map(r => ({ keys: r.keys || [], t0: +r.t0 || 0, dropped: !!r.dropped })); }
  clear() { this.runs = []; if (this.van) this.van.obj.visible = false; }
}
