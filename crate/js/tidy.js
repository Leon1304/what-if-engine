// Automatisch einräumen: Behälter (Auftragskiste, Regalfach, Sammelkiste) wird ordentlich sortiert, sobald sich sein Inhalt
// geändert hat und alles ~0,6 s ruhig liegt. Einmal je Inhalt (Signatur aus Teile-ids) → kein Flackern, keine Endlosschleife.
export const REST = .6;
const SPEED = .12;   // m/s – darüber gilt ein Teil als „in Bewegung“

export function moving(it) {
  const b = it.body; if (!b || b.isSleeping()) return false;
  const v = b.linvel(), w = b.angvel();
  return Math.hypot(v.x, v.y, v.z) + .15 * Math.hypot(w.x, w.y, w.z) > SPEED;
}
export class AutoTidy {
  constructor() { this.m = new Map(); }
  // key: Behälter; its: Ware darin; dt: Zeit seit letztem Aufruf; lay(its): einräumen (gibt false zurück = später nochmal)
  step(key, its, dt, lay) {
    let e = this.m.get(key);
    if (!its.length) { if (e) e.sig = ''; return false; }
    if (!e) { e = { sig: null, t: 0, seen: '' }; this.m.set(key, e); }
    const sig = its.map(it => it.id).sort((a, b) => a - b).join(',');
    if (sig !== e.seen) { e.seen = sig; e.t = 0; }
    if (its.some(moving)) { e.t = 0; return false; }
    e.t += dt;
    if (e.t < REST || sig === e.sig) return false;
    if (lay(its) === false) { e.t = REST * .5; return false; }
    e.sig = sig; return true;
  }
  // nach manuellem Einräumen (Taste T, Personal, Roboter): Inhalt gilt als sortiert
  mark(key, its) { const e = this.m.get(key) || { t: 0, seen: '' }; e.sig = e.seen = its.map(it => it.id).sort((a, b) => a - b).join(','); this.m.set(key, e); }
  forget(key) { this.m.delete(key); }
  clear() { this.m.clear(); }
}
