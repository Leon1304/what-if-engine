// Spielstände: localStorage 'crate.save.<platz>' (Plätze: auto, 1, 2, 3, coop = Koop-Kopie eines Gasts), Einstellungen 'crate.settings', Datei-Export/-Import (.crate.json).
// Ältere Versionen werden über migrate() angehoben; unbekannte Felder bleiben erhalten (Economy füllt Fehlendes auf).
import { SAVE_VERSION, WEAPONS, PISTOL_MOD, SMG_MOD } from './data.js';

// Etiketten der alten 3-Fach-Regale ('…:slot_<ebene>_<0|1|2>') → 2 Fächer: links bleibt links, rechts wird 1, die Mitte nimmt ein freies Fach
export function remapRackLabels(L) {
  const out = {}, mid = [];
  for (const [id, k] of Object.entries(L)) {
    const m = /^(.*:slot_\d)_(\d)$/.exec(id);
    if (!m) { out[id] = k; continue; }
    if (m[2] === '0') out[m[1] + '_0'] = k; else if (m[2] === '2') out[m[1] + '_1'] = k; else mid.push([m[1], k]);
  }
  for (const [b, k] of mid) { if (!out[b + '_0']) out[b + '_0'] = k; else if (!out[b + '_1']) out[b + '_1'] = k; }
  return out;
}
export const SLOTS = ['auto', '1', '2', '3', 'coop'];
const K = s => 'crate.save.' + s;
function ls() { try { return window.localStorage; } catch (e) { return null; } }

export function migrate(d) {
  if (!d || typeof d !== 'object') return null;
  d.v = d.v || 1;
  if (d.v < 4) {   // v4 (02.12.2026): Regale mit 2 breiten Fächern je Ebene statt 3 → Etiketten umziehen, Ware nach dem Laden neu einräumen; lose Waffenteile → Tabletts
    const L = d.eco?.labels; if (L) d.eco.labels = remapRackLabels(L);
    d.rackMig = 1; d.trayMig = 1; d.v = 4;
  }
  if (d.v < 5) {   // v5 (02.12.2026): Hallen-Umbau Vorschlag A – Galerie entfällt → Ausbau „Kistenlager Halle 2“ (ohne Erstattung);
    // nach dem Laden Ware/Kisten/Fahrzeuge von neu belegten Flächen holen (main.js hallMigrate)
    const U = d.eco?.upgrades; if (U && U.gallery) { delete U.gallery; U.cratestore = true; }
    d.hallMig = 1; d.v = 5;
  }
  if (d.v < 6) { remapPistolMods(d); d.v = 6; }   // v6 (03.12.2026): Pistolen haben eigene Aufsätze → Mod-Ids an Pistolen/MPs umschreiben
  return d;
}
// v6: an Pistolen laser/light/comp/extmag → …_p, an MPs supp_p → supp_s. Durchläuft den ganzen Stand: Objekte mit key ('w:'/'k:') bzw. wid
// und mods (Ware, Hand, Aufträge, Personal, Werkbank) sowie Warenart-Kennungen 'w:<waffe>|<mods>' als Wert oder Schlüssel (Regal-Etiketten …).
// Lose Aufsätze ('m:laser' im Regal) bleiben, was sie sind. Unbekanntes bleibt unverändert.
const modMap = wid => WEAPONS[wid]?.cls === 'pistol' ? PISTOL_MOD : WEAPONS[wid]?.cls === 'smg' ? SMG_MOD : null;
const mapMods = (wid, mods) => { const M = modMap(wid); return M ? [...new Set(mods.map(m => M[m] || m))].sort() : mods; };
const KID = /^([wk]):([a-z0-9]+)\|(.+)$/;
const mapKid = s => { const m = KID.exec(s); return m && modMap(m[2]) ? `${m[1]}:${m[2]}|${mapMods(m[2], m[3].split(',')).join(',')}` : s; };
export function remapPistolMods(o, depth = 0) {
  if (!o || typeof o !== 'object' || depth > 40) return o;
  if (Array.isArray(o)) { for (let i = 0; i < o.length; i++) { if (typeof o[i] === 'string') o[i] = mapKid(o[i]); else remapPistolMods(o[i], depth + 1); } return o; }
  if (Array.isArray(o.mods) && o.mods.every(m => typeof m === 'string')) {
    const wid = typeof o.key === 'string' && /^[wk]:/.test(o.key) ? o.key.slice(2) : typeof o.wid === 'string' ? o.wid : null;
    if (wid) o.mods = mapMods(wid, o.mods);
  }
  for (const k of Object.keys(o)) {
    const v = o[k], nk = mapKid(k);
    if (typeof v === 'string') o[k] = mapKid(v); else remapPistolMods(v, depth + 1);
    if (nk !== k) { o[nk] = o[k]; delete o[k]; }
  }
  return o;
}
// last = als „Weiterspielen“-Platz merken (Koop-Kopie nicht: die ist nur ein Angebot)
export function write(slot, data, last = true) {
  const s = ls(); if (!s) return false;
  try { s.setItem(K(slot), JSON.stringify(data)); if (last) s.setItem('crate.last', slot); return true; } catch (e) { console.warn('[save]', e); return false; }
}
export function read(slot) {
  const s = ls(); if (!s) return null;
  try { const raw = s.getItem(K(slot)); return raw ? migrate(JSON.parse(raw)) : null; } catch (e) { console.warn('[save] kaputt', slot, e); return null; }
}
export function remove(slot) { try { ls()?.removeItem(K(slot)); } catch (e) { /* egal */ } }
export function last() { try { return ls()?.getItem('crate.last') || null; } catch (e) { return null; } }
// Kurzinfo für die Platzliste
export function info(slot) {
  const d = read(slot); if (!d) return null;
  return { at: d.at, money: d.eco?.money ?? 0, xp: d.eco?.xp ?? 0, time: d.eco?.time ?? 0, done: d.eco?.stats?.delivered ?? 0 };
}
export function download(data) {
  const blob = new Blob([JSON.stringify(data)], { type: 'application/json' }), a = document.createElement('a');
  const d = new Date(); a.href = URL.createObjectURL(blob); a.download = `crate-caliber-${d.toISOString().slice(0, 10)}.crate.json`;
  document.body.appendChild(a); a.click(); setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 500);
}
export async function fromFile(file) {
  try { const d = migrate(JSON.parse(await file.text())); return d && d.eco ? d : null; } catch (e) { return null; }
}
export function loadSettings() { try { return JSON.parse(ls()?.getItem('crate.settings') || '{}'); } catch (e) { return {}; } }
export function saveSettings(s) { try { ls()?.setItem('crate.settings', JSON.stringify(s)); } catch (e) { /* egal */ } }
export { SAVE_VERSION };
