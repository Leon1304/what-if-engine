// Spielstände: localStorage 'crate.save.<platz>' (Plätze: auto, 1, 2, 3, coop = Koop-Kopie eines Gasts), Einstellungen 'crate.settings', Datei-Export/-Import (.crate.json).
// Ältere Versionen werden über migrate() angehoben; unbekannte Felder bleiben erhalten (Economy füllt Fehlendes auf).
import { SAVE_VERSION } from './data.js';

export const SLOTS = ['auto', '1', '2', '3', 'coop'];
const K = s => 'crate.save.' + s;
function ls() { try { return window.localStorage; } catch (e) { return null; } }

export function migrate(d) {
  if (!d || typeof d !== 'object') return null;
  d.v = d.v || 1;
  // zukünftige Versionen: if (d.v < 2) { …; d.v = 2; }
  return d;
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
