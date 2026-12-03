// Prüft die Übersetzungen: alle t('…')-Schlüssel und Schlüssel-Literale in crate/js/*.js müssen in i18n.js stehen, Deutsch + Englisch, nicht leer.
// Dynamische Schlüssel ('client.' + id …) werden über die Listen aus data.js / economy.js / tutorial.js bzw. DYN in i18n.js geprüft.
//   node crate/tools/i18n.mjs   → endet mit I18N OK
import fs from 'fs'; import path from 'path'; import { fileURLToPath, pathToFileURL } from 'url';
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..'), JS = path.join(ROOT, 'js');
const imp = f => import(pathToFileURL(path.join(JS, f)).href);
const { S, DYN } = await imp('i18n.js');
const D = await imp('data.js'), { STATUSES } = await imp('economy.js'), { TUT_STEPS } = await imp('tutorial.js');
const { TOUR } = await imp('pctour.js');
const { HINT_IDS } = await imp('firsttime.js');   // Erstmals-Hinweise: 'ft.<id>' + 'ftx.<id>'

// Listen für dynamische Präfixe
const LISTS = {
  'empty.': D.EMPTY_IDS, 'client.': D.CLIENT_IDS, 'region.': D.REGION_IDS, 'mod.': D.MOD_IDS, 'up.': D.UPGRADE_IDS, 'upd.': D.UPGRADE_IDS, 'cls.': D.CLASSES, 'mslot.': D.SLOTS,
  'st.': ['rack', 'bench', 'pack', 'desk', 'safe', 'chute', 'chutepanel', 'pegwall', 'range', 'neon'], 'status.': STATUSES,
  'tut.': TUT_STEPS.map(s => s.id), 'tuth.': TUT_STEPS.map(s => s.id), 'tour.': TOUR.flatMap(s => [s.id, ...Array.from({ length: s.n }, (_, k) => `${s.id}.${k + 1}`)]), 'lt.cat.': ['w', 'k', 'a', 'm'], 'ft.': HINT_IDS, 'ftx.': HINT_IDS,
  ...(DYN || {}),
};
let fails = 0; const bad = m => { console.log('✗ ' + m); fails++; };
const has = k => { const e = S[k]; if (!e) return false; return e.length === 2 && e.every(x => typeof x === 'function' ? String(x({ n: 1, name: 'X', cap: 2, a: 1, b: 2, slot: '1', mod: 'M', gun: 'G' })).trim() : String(x).trim()); };
const nsSet = new Set(Object.keys(S).filter(k => k.includes('.')).map(k => k.split('.')[0]));

// Einträge selbst: genau [de, en], beide nicht leer
for (const [k, e] of Object.entries(S)) if (!has(k)) bad(`Eintrag unvollständig: ${k}`);

const files = fs.readdirSync(JS).filter(f => f.endsWith('.js'));
const used = new Map(), prefixes = new Map();
for (const f of files) {
  const src = fs.readFileSync(path.join(JS, f), 'utf8').replace(/^\s*\/\/.*$/gm, '');
  // 1) Argumente aller t(…)-Aufrufe
  const re = /(?:^|[^\w$])t\(/g; let m;
  while ((m = re.exec(src))) {
    let i = m.index + m[0].length, depth = 1, arg = '';
    for (; i < src.length && depth; i++) { const c = src[i]; if (c === '(') depth++; else if (c === ')') depth--; else if (c === ',' && depth === 1) break; if (depth) arg += c; }
    for (const lm of arg.matchAll(/'([^'\\\n]*)'(\s*\+)?/g)) {
      const k = lm[1]; if (!k) continue;
      if (lm[2]) { if (!k.includes('.')) continue; (prefixes.get(k) || prefixes.set(k, new Set()).get(k)).add(f); continue; }
      if (k.includes('.') || S[k]) (used.get(k) || used.set(k, new Set()).get(k)).add(f);
    }
  }
  // 2) Schlüssel-Literale außerhalb von t() (z. B. in Listen): 'ns.rest' mit bekanntem Namensraum
  for (const lm of src.matchAll(/'([a-z]+)\.([A-Za-z0-9_.]+)'(\s*\+)?/g)) {
    if (!nsSet.has(lm[1]) || /\.(js|glb|json|png|html)$/.test(lm[0])) continue;
    const k = lm[1] + '.' + lm[2];
    if (lm[3] || k.endsWith('.')) continue;
    (used.get(k) || used.set(k, new Set()).get(k)).add(f);
  }
}
for (const [k, fs_] of used) if (!has(k)) bad(`fehlt/leer: '${k}' (${[...fs_].join(', ')})`);
for (const [p, fs_] of prefixes) {
  const list = LISTS[p];
  if (!list) { bad(`dynamischer Präfix ohne Liste: '${p}' (${[...fs_].join(', ')})`); continue; }
  for (const id of list) if (!has(p + id)) bad(`fehlt/leer: '${p}${id}' (dynamisch, ${[...fs_].join(', ')})`);
}
console.log(`${Object.keys(S).length} Einträge · ${used.size} feste Schlüssel · ${prefixes.size} dynamische Präfixe geprüft`);
console.log(fails ? `I18N FAIL (${fails})` : 'I18N OK');
process.exit(fails ? 1 : 0);
