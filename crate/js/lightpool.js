// Feste Zahl Punktlichter je Bild (Leon 02.12.2026: „wenn alles freigeschaltet ist, laggt das Spiel unnormal“).
// three.js baut jeden Shader für eine bestimmte Lichterzahl. Labor/Laden schalten ihre Lampen in der Nähe an und aus, Laptop, Blaulicht
// und Rundumleuchte ebenso – jede neue Zahl ließ alle ~120 Shader neu übersetzen (je 50–250 ms → Ruckler beim Herumlaufen).
// Hier wird nur um jedes Szenen-Rendern herum (post.render, Spiegel-Würfel, Vorübersetzen) eingegriffen:
//   apply(cam)  – von allen gewollten Punktlichtern (sichtbar, Stärke > 0) die N wichtigsten zeigen (nah zur Kamera, mit Reichweite),
//                 alle übrigen kurz ausblenden, fehlende Plätze mit unsichtbaren Platzhaltern (Stärke 0) auffüllen → immer genau N
//   restore()   – alles wie vorher (Module sehen ihre eigenen visible/intensity-Werte unverändert)
// N je Qualität (POOL): weniger Lichter je Pixel = auch schneller; weit entfernte Lampen fallen kaum auf (Reichweite 7–18 m).
// Schnittstelle: app.lightPool.apply(cam) / restore() / wrap(fn, cam) · warm() übersetzt alle Shader der Szene vorab (nach Laden/Ausbau)
import * as THREE from 'three';

// Zahl je Qualität: fest, damit three.js nie neu übersetzt (am M4 mit allen Ausbauten: 18 Lichter ≈ 8 Lichter, Bild+GPU ~4 ms)
export const POOL = { low: 10, mid: 14, high: 18 };
// Lichter außer Reichweite überspringen (Leon 03.12.2026, Leistung „Hoch“): three.js rechnet sonst für jedes Pixel alle N Punktlichter
// mit vollem BRDF durch, auch wenn die Abschwächung dort 0 ist (Reichweite überschritten, Platzhalter mit Stärke 0). Ergebnis unverändert,
// weil ein unsichtbares Licht (Farbe 0) ohnehin nichts beiträgt; Richtungslicht ist immer sichtbar. Wirkt auf alle Shader, die nach dem
// Laden dieses Moduls übersetzt werden (auch Kopien des Bausteins wie light.js cloudShader).
{
  const RE = 'RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );';
  const src = THREE.ShaderChunk.lights_fragment_begin;
  if (src.includes(RE) && !src.includes('if ( directLight.visible ) RE_Direct')) THREE.ShaderChunk.lights_fragment_begin = src.split(RE).join('if ( directLight.visible ) ' + RE);
}
const FADE = .45;   // s, Licht weich ein-/ausblenden, wenn es in die nächsten N kommt/herausfällt
const SMALL = .3;   // Radius (m), darunter kein Sonnenschatten
const _p = new THREE.Vector3(), _q = new THREE.Vector3();

export class LightPool {
  constructor(app) {
    this.app = app; this.list = []; this.age = 1e9; this.saved = []; this.scaled = []; this.w = new Map(); this.on = false; this.cur = new Set(); this.prevOn = new Set();
    this.pads = []; this.fresh = []; this.gated = new Map(); this.root = new THREE.Group(); this.root.name = 'lightpool'; app.scene.add(this.root);
    // neues Punktlicht (Ausbau, Ereignis, nachgeladenes Modell) sofort erfassen, nicht erst beim nächsten Einlesen (alle 30 Bilder):
    // bis dahin zählte es zusätzlich (18 → 19) und ließ alle Shader der Szene neu übersetzen – Leon 04.12.2026 „hängt sich beim Kaufen von
    // Verbesserungen auf, Koop wird beendet“ (Neon-Schild: 1,5–20 s Standbild, Gast fliegt nach 10 s ohne Nachricht raus)
    const LP = this, add0 = THREE.Object3D.prototype.add;
    if (!add0.__lp) {
      const add = function (...objs) { const r = add0.apply(this, objs); if (!LP.on) { for (const o of objs) if (o && !o.userData?.pad && (o.isPointLight || (o.children?.length && o.getObjectByProperty('isPointLight', true)))) { LP.age = 1e9; break; } for (const o of objs) if (o?.isObject3D && LP.fresh.length < 4000) LP.fresh.push(o); } return r; };
      add.__lp = true; THREE.Object3D.prototype.add = add;
    }
  }
  get n() { return POOL[this.app.settings?.quality] || POOL.high; }
  _pad(i) {   // Platzhalter: Stärke 0, weit weg, kleine Reichweite – zählt für three.js, leuchtet nicht
    while (this.pads.length <= i) { const L = new THREE.PointLight('#000000', 0, .01, 2); L.position.set(0, -500, 0); L.visible = false; L.userData.pad = true; this.root.add(L); this.pads.push(L); }
    return this.pads[i];
  }
  _visible(o) { for (let x = o; x; x = x.parent) if (x.visible === false) return false; return true; }   // wie three.js (nur false blendet aus)
  _refresh() {
    const cam = this.app.camera;
    this.list = []; this.app.scene.traverse(o => { if (o.isPointLight && !o.userData.pad) this.list.push(o); else if (o.isMesh && o.castShadow && !o.userData.shTrim) this._trim(o, cam); }); this.age = 0;
  }
  // kleine Teile (< 0,3 m) werfen keinen Sonnenschatten: die Schattenkarte deckt das ganze Gelände (~100 × 70 m) ab, ihr Schatten wäre ein
  // Bruchteil eines Texels – sparte aber ~40 % der Zeichenaufrufe im Schatten-Durchlauf. Ausgenommen: Ware/Sammelobjekte (InstancedMesh), Hände, Figuren (Skinned)
  _trim(o, cam) {
    o.userData.shTrim = 1;
    if (o.isInstancedMesh || o.isSkinnedMesh) return;
    for (let x = o.parent; x; x = x.parent) if (x === cam) return;
    const g = o.geometry; if (!g) return; g.boundingSphere || g.computeBoundingSphere();
    if (g.boundingSphere && o.matrixWorld.getMaxScaleOnAxis() * g.boundingSphere.radius < SMALL) o.castShadow = false;
  }
  apply(cam = this.app.camera) {
    if (this.on) return; this.on = true;
    if (++this.age > 30) this._refresh();
    const main = cam === this.app.camera, now = performance.now(), dt = main ? Math.min(.1, (now - (this.tLast || now)) / 1000) : 0; if (main) this.tLast = now;
    const c = cam.getWorldPosition(_p), cand = [], N = this.n, sv = this.saved, sc = this.scaled, cur = this.cur; sv.length = 0; sc.length = 0;
    for (const L of this.list) {
      if (!L.parent || !this._visible(L)) continue;
      if (L.intensity <= 0) { sv.push(L); L.visible = false; continue; }   // aus, zählt aber sonst mit
      const d = L.getWorldPosition(_q).distanceTo(c) - (L.distance > 0 ? L.distance * .6 : 1e3) - (cur.has(L) ? 1.5 : 0) - (L.userData.poolBoost || 0);
      cand.push([d, L]);
    }
    cand.sort((a, b) => a[0] - b[0]);
    let sel;
    if (main) sel = this._main(cand, N, dt, c);
    else sel = new Set(cand.slice(0, N).map(x => x[1]));   // Spiegel-Würfel u. a.: einfach die nächsten
    for (const [, L] of cand) {
      if (!sel.has(L)) { sv.push(L); L.visible = false; continue; }
      const w = main ? this.w.get(L) : 1; if (w < 1) { sc.push([L, L.intensity]); L.intensity *= Math.max(w, 1e-4); }
    }
    for (let i = 0; i < Math.max(N, this.pads.length); i++) { const P = this._pad(i); P.visible = i < N - sel.size; }
  }
  // Hauptbild: feste Belegung der N Plätze (cur), Wechsel nur weich (Leon 04.12.2026: „schwarzes Flackern beim Gehen an der Wand“ –
  // vorher gab es nur einen Platz zum Ausblenden; wechselten an den Regalen mehrere Fachleuchten/Deckenlampen gleichzeitig, gingen die
  // übrigen schlagartig aus → Wandstücke wurden für ein Bild dunkel). Jetzt: ein Licht, das nicht mehr zu den N wichtigsten gehört, blendet
  // aus und gibt seinen Platz erst danach frei; ein neues blendet ein, sobald ein Platz frei ist. Ausnahmen (sofort): gerade eingeschaltete
  // Lampen (letztes Bild noch aus) und Sprünge der Kamera (Teleport, Laden).
  _main(cand, N, dt, c) {
    const W = this.w, cur = this.cur, on = new Set(), prev = this.prevOn;
    for (const [, L] of cand) on.add(L);
    for (const L of [...cur]) if (!on.has(L)) { cur.delete(L); W.set(L, 0); }     // vom Modul ausgeschaltet/entfernt: sofort weg
    const target = new Set(cand.slice(0, N).map(x => x[1])), jump = !this.lastC || this.lastC.distanceTo(c) > 2.5;
    (this.lastC ||= new THREE.Vector3()).copy(c);
    if (jump) {   // Teleport/Laden: Belegung neu, alles sofort voll
      cur.clear(); for (const L of target) { cur.add(L); W.set(L, 1); }
    } else {
      const rank = new Map(cand.map(([d, L]) => [L, d]));
      for (const [, L] of cand) {   // eben eingeschaltet → sofort, notfalls verdrängt es das unwichtigste Licht
        if (!target.has(L) || cur.has(L) || prev.has(L)) continue;
        if (cur.size >= N) { let worst = null; for (const K of cur) if (!worst || rank.get(K) > rank.get(worst)) worst = K; cur.delete(worst); W.set(worst, 0); }
        cur.add(L); W.set(L, 1);
      }
      for (const L of cur) { const w = W.get(L) ?? 0; W.set(L, target.has(L) ? Math.min(1, w + dt / FADE) : Math.max(0, w - dt / FADE)); }
      for (const L of [...cur]) if (!target.has(L) && W.get(L) <= 0) cur.delete(L);
      for (const [, L] of cand) { if (cur.size >= N) break; if (target.has(L) && !cur.has(L)) { cur.add(L); W.set(L, 0); } }   // blendet ab dem nächsten Bild ein
    }
    this.prevOn = on;
    if (this.age === 0) for (const L of W.keys()) if (!L.parent) W.delete(L);
    return cur;
  }
  restore() {
    if (!this.on) return; this.on = false;
    for (const [L, v] of this.scaled) L.intensity = v; this.scaled.length = 0;
    for (const L of this.saved) L.visible = true; this.saved.length = 0;
    for (const P of this.pads) P.visible = false;   // Platzhalter nur beim Rendern
  }
  wrap(fn, cam) { this.apply(cam); try { return fn(); } finally { this.restore(); } }
  // Shader-Schleuse (Leon 04.12.2026 „hängt sich beim Kaufen einer Erweiterung auf“): neu eingehängte Teile (Ausbau, Labor, Ware …) erst
  // zeigen, wenn ihr Shader fertig übersetzt ist. Vorher hat das erste Bild mit dem neuen Teil auf den Grafiktreiber gewartet
  // (getProgramInfoLog/getShaderInfoLog: am M4 0,3 s fürs Labor, auf schwächeren Rechnern/Windows mehrere Sekunden Standbild).
  // Jetzt: übersetzen anstoßen (KHR_parallel_shader_compile, Treiber arbeitet nebenher), Teil bis dahin ausblenden (höchstens 6 s), dann zeigen.
  // Aufruf einmal je Bild vor dem Rendern (post.render). Ohne die Erweiterung (alte Treiber) wie bisher.
  gate() {
    const R = this.app.renderer, now = performance.now();
    if (this.gated.size) for (const [m, g] of this.gated) if (now - g.t0 > 6000 || g.mats.every(x => this._ready(x))) this._show(m, g);
    if (!this.fresh.length) return;
    const roots = new Set(this.fresh.splice(0));
    if (this.par == null) this.par = !!R.extensions?.has?.('KHR_parallel_shader_compile');
    if (!this.par || !R.compile) return;
    // als Menge: hängt ein Modul im selben Bild erst die Gruppe und dann ein Teil darin ein (Werkbank + Bau-Tafel), käme das Teil doppelt –
    // das zweite _hide merkte sich dann „unsichtbar“ als Wunsch, und das Teil blieb für immer weg (Bau-Tafel auf Mittel/Hoch, 06.12.2026)
    const found = new Set(), sc = this.app.scene;
    for (const o of roots) {
      let x = o; while (x.parent) x = x.parent; if (x !== sc) continue;   // (noch) nicht in der Szene
      o.traverse(m => { if ((m.isMesh || m.isPoints || m.isLine || m.isSprite) && m.material && !this.gated.has(m)) found.add(m); });
    }
    const meshes = [...found];
    if (!meshes.length) return;
    // erst prüfen, ob überhaupt ein Material neu ist (billig), sonst gar nicht übersetzen
    const mats = m => Array.isArray(m.material) ? m.material : [m.material];
    if (meshes.every(m => mats(m).every(x => this._ready(x)))) return;
    const fake = { traverse: f => meshes.forEach(f), traverseVisible() {} };   // compile() nimmt Materialien aus traverse, Lichter aus der Szene
    const prev = R.getRenderTarget(), rt = this.app.post?.composer?.readBuffer || null;
    try { R.setRenderTarget(rt); this.wrap(() => R.compile(fake, this.app.camera, sc)); } catch (e) { return; } finally { R.setRenderTarget(prev); }
    for (const m of meshes) { const ms = mats(m); if (!ms.every(x => this._ready(x))) this._hide(m, ms, now); }
  }
  _ready(mat) { const P = this.app.renderer.properties.get(mat).currentProgram; return !!P && (!P.isReady || P.isReady()); }
  _hide(m, mats, t0) {   // sichtbar-Schalter des Teils überbrücken: Module dürfen weiter visible setzen, der Wert gilt ab dem Zeigen
    if (this.gated.has(m)) return;
    const g = { mats, t0, want: m.visible };
    Object.defineProperty(m, 'visible', { configurable: true, enumerable: true, get: () => false, set: v => { g.want = v; } });
    this.gated.set(m, g);
  }
  _show(m, g) { this.gated.delete(m); delete m.visible; m.visible = g.want; }
  // alle Shader der Szene im Hintergrund übersetzen (mit derselben Lichterzahl wie beim Rendern) – danach ruckelt der erste Blick auf Neues nicht
  warm() {   // gesammelt (mehrere Anstöße kurz hintereinander = ein Durchgang); compile() startet die Übersetzung, der Treiber arbeitet parallel (KHR_parallel_shader_compile)
    clearTimeout(this.warmT); this.warmT = setTimeout(() => this._warm(), 120);
  }
  _warm() {
    const R = this.app.renderer; if (!R?.compile) return;
    this.age = 1e9;
    // mit dem Ziel, in das wirklich gerendert wird (Nachbearbeitung: Halbfloat-Puffer → andere Shader-Variante als direkt auf den Bildschirm)
    const prev = R.getRenderTarget(), rt = this.app.post?.composer?.readBuffer || null;
    try { R.setRenderTarget(rt); this.wrap(() => R.compile(this.app.scene, this.app.camera)); } catch (e) { /* Vorübersetzen ist nur Komfort */ } finally { R.setRenderTarget(prev); }
  }
}
