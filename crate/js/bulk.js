// Großlieferungen (Leon 01.12.2026: „teilweise größere Lieferungen, sowohl als Lkw als auch Schacht abwechselnd“).
// Eine Bestellung ab BIG.min Stück (40, Leon 04.12.2026; vorher 20) ist eine Großlieferung; sie kommt abwechselnd (eco.S.bigNext)
//   'truck' – ein Lieferwagen fährt durch die Hofeinfahrt, setzt eine oder mehrere Europaletten mit der Ware neben sich ab und fährt rückwärts wieder hinaus
//             (Ware liegt geordnet auf den Paletten; abholen per Hand, Hubwagen oder Stapler – vehicles.js koppelt, was auf einer Palette liegt)
//   'chute' – Sammellieferung im Schacht: alles fällt in einem Schwall (stations.js, Einträge mit bulk: true)
// Lieferwagen ohne Physik (nur Bild), Lage = Funktion der Spielzeit seit Ankunft (eco.S.time). Modul (app.use): name · init · update · save/load/clear.
// Schnittstelle: arrive(order) → 'truck' | 'chute' | null (stations.queueDelivery fragt vorher) · runs (Tests)
import * as THREE from 'three';
import { makeVehicle } from './people.js';
import { expandKit, restQuat } from './stations.js';
import { kindOf } from './data.js';

export const BIG = { min: 40, tIn: 9, tUn: 4.5, tOut: 8, drop: 1.4 };
const STREET = new THREE.Vector3(52, 0, -3.8), GATE = new THREE.Vector3(41.6, 0, -3.8), STOP = new THREE.Vector3(22.5, 0, -10.0);   // freie Hofecke nördlich der Lkw-Buchten (≥ 0,4 m an Bucht 3)   // three-Koordinaten (Hof östlich der Halle)
const PAL_AREA = { w: 1.18, d: .78, h: 1.2 };   // fast die ganze Europalette (1,2 × 0,8): lange Waffen (bis 1,11 m) passen längs; Höhenraster sorgt fürs Aufliegen
// Beladen per Höhenraster (Leon 04.12.2026 „Ware auf der Palette verbuggt“: vorher Schichten – kleine Kisten schwebten über Lücken und hingen über Stapelkanten):
// jedes Teil kommt auf die niedrigste Stelle, an der es fast ganz aufliegt (≥ PAL_SUP der Fläche auf gleicher Höhe), nie über den Rand und nie über PAL_AREA.h.
const CELL = .04, PAL_SUP = .85, PAL_GAP = .02, PAL_GUNS = 4, PAL_TALL = 4;   // Turm höchstens PAL_TALL × so hoch wie sein schmalstes Teil breit (sonst kippt er)
class PalLoad {
  constructor(a) { this.a = a; this.nx = Math.floor(a.w / CELL); this.nz = Math.floor(a.d / CELL); this.H = new Float32Array(this.nx * this.nz); this.B = new Float32Array(this.nx * this.nz).fill(9); this.list = []; this.cols = []; }
  // f = { fx, fz, fh } (Maße in Ruhelage) → { x, z, y, ry } oder null (passt nicht mehr)
  // Waffen (lose, unregelmäßige Form: rutschen auf allem außer der gleichen Waffe): nur auf den Palettenboden oder genau auf die gleiche Waffe (bis PAL_GUNS hoch);
  // auf Waffen kommt sonst nichts (Raster dort gesperrt)
  place(f, key) {
    const gun = key?.startsWith('w:');
    if (gun) {
      const c = this.cols.find(c => c.key === key && c.n < PAL_GUNS && c.top + f.fh <= this.a.h);
      if (c) { const ps = { ...c.ps, y: c.top }; c.top += f.fh + .004; c.n++; return ps; }
    }
    let best = null;
    for (const rot of [0, 1]) {
      const fx = rot ? f.fz : f.fx, fz = rot ? f.fx : f.fz, cx = Math.ceil((fx + PAL_GAP) / CELL), cz = Math.ceil((fz + PAL_GAP) / CELL);
      if (cx > this.nx || cz > this.nz) continue;
      for (let iz = 0; iz + cz <= this.nz; iz++) for (let ix = 0; ix + cx <= this.nx; ix++) {
        let top = 0; for (let z = iz; z < iz + cz; z++) for (let x = ix; x < ix + cx; x++) top = Math.max(top, this.H[z * this.nx + x]);
        if (top + f.fh > this.a.h || (gun && top > 0) || (best && top > best.top + 1e-4)) continue;
        let sup = 0, base = Math.min(fx, fz); for (let z = iz; z < iz + cz; z++) for (let x = ix; x < ix + cx; x++) { const j = z * this.nx + x; if (this.H[j] >= top - .01) { sup++; if (top > 0) base = Math.min(base, this.B[j]); } }
        if (sup < PAL_SUP * cx * cz || top + f.fh > PAL_TALL * base) continue;
        if (!best || top < best.top - 1e-4) best = { top, ix, iz, cx, cz, fx, fz, rot, base };
      }
    }
    if (!best) return null;
    const { top, ix, iz, cx, cz, fx, fz, rot, base } = best;
    for (let z = iz; z < iz + cz; z++) for (let x = ix; x < ix + cx; x++) { const j = z * this.nx + x; this.H[j] = gun ? this.a.h + 1 : top + f.fh + .004; this.B[j] = base; }
    // Raster mittig auf der Ladefläche: Rest am Rand gleichmäßig verteilt
    const ox = (this.a.w - this.nx * CELL) / 2, oz = (this.a.d - this.nz * CELL) / 2;
    const ps = { x: -this.a.w / 2 + ox + ix * CELL + (cx * CELL) / 2, z: -this.a.d / 2 + oz + iz * CELL + (cz * CELL) / 2, y: top, ry: rot ? Math.PI / 2 : 0, fx, fz };
    if (gun) this.cols.push({ key, ps, top: top + f.fh + .004, n: 1 });
    return ps;
  }
}
const restSize = it => { const f = it.K.size; return kindOf(it.key).rest === 'side' ? { fx: f.x, fz: f.y, fh: f.z } : { fx: f.x, fz: f.z, fh: f.y }; };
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
    // Ware anlegen und verteilen: große Teile zuerst, gleiche Art beieinander; passt ein Teil auf keine Palette mehr → neue Palette
    const its = run.keys.map(k => this.app.items.create(k.key || k, k.mods || [])).filter(Boolean);
    const sz = new Map(its.map(it => [it, restSize(it)]));
    its.sort((a, b) => { const A = sz.get(a), B = sz.get(b); return (B.fx * B.fz - A.fx * A.fz) || (a.key < b.key ? -1 : a.key > b.key ? 1 : 0); });
    const loads = [];
    for (const it of its) {
      let L = null, ps = null; for (const l of loads) if ((ps = l.place(sz.get(it), it.key))) { L = l; break; }
      if (!L) { L = new PalLoad(PAL_AREA); loads.push(L); ps = L.place(sz.get(it), it.key) || { x: 0, z: 0, y: 0, ry: 0, over: true }; }
      L.list.push([it, ps]);
    }
    let slot = 0;
    for (const L of loads) {
      let p = null; for (; slot < 9 && !p; slot++) { const c = this._spot(slot).setY(.005); if (!this.app.phys.overlaps(V._palTpl().boxes, c.clone().setY(.05), q)) p = c; }
      if (!p) p = this._spot(slot++).setY(.005 + 1.5);   // alles belegt: oben drauf (fällt dann)
      const pal = V._makePallet(p, q, null, true); pal.del = true;
      const floor = p.clone().setY(p.y + .144);
      for (const [it, ps] of L.list) {
        const qq = q.clone().multiply(restQuat(it.key, ps.ry)), hh = sz.get(it).fh / 2;
        const pos = new THREE.Vector3(ps.x, ps.y + hh + .006, ps.z).applyQuaternion(q).add(floor).sub(it.K.center.clone().applyQuaternion(qq));
        this.app.items.free(it, pos, qq, { sleep: !ps.over });
      }
    }
    run.dropped = true; this.app.audio?.play('hydraulic'); this.app.events?.('bigUnloaded', { pallets: loads.length });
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
    const P = this._path(), T1 = BIG.tIn, T2 = T1 + BIG.tUn, T3 = T2 + BIG.tOut;
    const sOf = x => x < T1 ? P.L * smooth(x / T1) : x < T2 ? P.L : P.L * (1 - smooth(Math.min(1, (x - T2) / BIG.tOut)));
    // Luxusauto im Weg → Lieferwagen bremst/wartet (cars.pathTime: gezeigte Zeit läuft langsamer)
    const t = van && this.app.cars?.pathTime ? this.app.cars.pathTime('bulk', S.time - r.t0, x => { const a = this._at(sOf(x)); return { x: a.p.x, z: a.p.z, ry: Math.atan2(-a.dir.z, a.dir.x) }; }, { obj: van.obj }) : S.time - r.t0;
    if (!r.dropped && t >= T1 + BIG.drop) this._drop(r);
    if (t >= T3) { this.runs.shift(); if (van) van.obj.visible = false; return; }
    if (!van) return;
    const s = sOf(t);
    const { p, dir } = this._at(s);
    van.obj.visible = true; van.obj.position.copy(p); van.obj.rotation.set(0, Math.atan2(-dir.z, dir.x), 0);
    const roll = s / .36; for (const w of van.wheels || []) w.quaternion.copy(w.userData.rest).multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 0, 1), -roll));
  }
  save() { return { runs: this.runs.map(r => ({ keys: r.keys, t0: r.t0, dropped: r.dropped })) }; }
  load(d) { this.runs = (d?.runs || []).map(r => ({ keys: r.keys || [], t0: +r.t0 || 0, dropped: !!r.dropped })); }
  clear() { this.runs = []; if (this.van) this.van.obj.visible = false; }
}
