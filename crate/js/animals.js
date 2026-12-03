// Tiere der Hallen-Ereignisse als eigene, animierte Funktionen (keine fremden Pakete, keine GLB): Taube und Katze.
//   makePigeon() → P  ·  posePigeon(P, mode, t, o)   mode: 'sit' | 'peck' | 'walk' | 'fly' | 'glide' | 'startle'
//   makeCat(coat) → C ·  poseCat(C, mode, t, o)        mode: 'walk' | 'run' | 'sit' | 'lie' | 'sleep' | 'swipe' | 'eat' | 'beg' | 'pounce'
// Posen sind reine Funktionen von t (und o.dist = gelaufene Strecke für den Gang); nichts wird von Bild zu Bild aufsummiert.
// Maße: Taube ~0,32 m lang (Kopf +z), Katze ~0,75 m mit Schwanz, Schulterhöhe ~0,27 m (Kopf +z). Ursprung = Boden unter der Körpermitte.
import * as THREE from 'three';

const MATS = new Map();
const mat = (name, hex, rough = .75, metal = 0, extra = {}) => {
  if (!MATS.has(name)) MATS.set(name, new THREE.MeshStandardMaterial({ name, color: hex, roughness: rough, metalness: metal, flatShading: true, ...extra }));
  return MATS.get(name);
};
const GEO = new Map();
const geo = (key, f) => { if (!GEO.has(key)) GEO.set(key, f()); return GEO.get(key); };
const sph = (r, w = 10, h = 8) => geo(`s${r}|${w}|${h}`, () => new THREE.SphereGeometry(r, w, h));
const cyl = (r1, r2, h, s = 8) => geo(`c${r1}|${r2}|${h}|${s}`, () => new THREE.CylinderGeometry(r1, r2, h, s));
const cone = (r, h, s = 8) => geo(`k${r}|${h}|${s}`, () => new THREE.ConeGeometry(r, h, s));
const bx = (x, y, z) => geo(`b${x}|${y}|${z}`, () => new THREE.BoxGeometry(x, y, z));
function M(g, m, p = [0, 0, 0], s = [1, 1, 1], r = [0, 0, 0]) {
  const o = new THREE.Mesh(g, m); o.position.set(...p); o.scale.set(...s); o.rotation.set(...r); o.castShadow = true; o.receiveShadow = true; return o;
}
const G = (p = [0, 0, 0]) => { const g = new THREE.Group(); g.position.set(...p); return g; };

// ======================================================================== Taube
// Stadttaube: blaugrauer Körper, schillernder Hals (grün/violett), zwei schwarze Flügelbinden, dunkle Schwanzbinde, orange Augen,
// weiße Wachshaut über dem Schnabel, rosa Füße mit je drei Zehen. Teile: body · neck · head · wing_l/r (je covert/sec/prim) · tail · leg_l/r
export function makePigeon(variant = 0) {
  const grey = mat('pg_grey', [0x8d95a3, 0x7c8392, 0x9aa0a8, 0x5f646e][variant % 4], .8), dark = mat('pg_dark', 0x3b3f47, .85), lite = mat('pg_lite', 0xb7bcc6, .8);
  const neckM = mat('pg_neck', 0x4f7a6a, .35, .45), neckV = mat('pg_neckv', 0x6d4d82, .35, .45), black = mat('pg_black', 0x1e2024, .7);
  const beak = mat('pg_beak', 0x2c2c30, .5), cere = mat('pg_cere', 0xe9e6dc, .7), eye = mat('pg_eye', 0xe58a1e, .3), pink = mat('pg_pink', 0xc8737a, .7);
  const obj = G(), root = G([0, .11, 0]); obj.add(root);
  const P = { obj, root, parts: {} };
  // Rumpf: Brust vorn voller, Rücken, Bauch heller
  const body = G(); root.add(body); P.parts.body = body;
  body.add(M(sph(1, 12, 9), grey, [0, 0, 0], [.068, .062, .115]));
  body.add(M(sph(1, 10, 8), lite, [0, -.022, .02], [.055, .04, .085]));
  body.add(M(sph(1, 10, 8), grey, [0, .012, .055], [.06, .058, .06]));                   // Brust
  // Hals mit Schiller (zwei Ringe)
  const neck = G([0, .035, .075]); body.add(neck); P.parts.neck = neck;
  neck.add(M(sph(1, 10, 8), neckM, [0, .018, .006], [.043, .05, .042]));
  neck.add(M(sph(1, 10, 8), neckV, [0, .002, .012], [.047, .036, .044]));
  // Kopf: rund, Schnabel mit Wachshaut, Augen mit Pupille
  const head = G([0, .055, .018]); neck.add(head); P.parts.head = head;
  head.add(M(sph(1, 10, 8), grey, [0, 0, 0], [.032, .032, .036]));
  head.add(M(cone(.0075, .03, 6), beak, [0, -.006, .045], [1, 1, 1], [Math.PI / 2, 0, 0]));
  head.add(M(sph(1, 6, 5), cere, [0, .002, .033], [.008, .007, .01]));
  for (const s of [-1, 1]) {
    head.add(M(sph(1, 8, 6), eye, [s * .026, .008, .012], [.008, .009, .009]));
    head.add(M(sph(1, 6, 5), black, [s * .031, .008, .014], [.0035, .004, .004]));
  }
  // Flügel: Drehpunkt an der Schulter; drei Lagen (Deckfedern mit zwei schwarzen Binden, Armschwingen, Handschwingen dunkel)
  for (const s of [-1, 1]) {
    const w = G([s * .055, .028, .045]); body.add(w); P.parts[s < 0 ? 'wing_l' : 'wing_r'] = w;
    const cov = G(); w.add(cov);
    cov.add(M(bx(.05, .012, .1), grey, [s * .02, 0, -.05]));
    for (const k of [0, 1]) cov.add(M(bx(.048, .013, .012), black, [s * .02, .001, -.075 - k * .022]));
    const sec = G([s * .044, -.002, 0]); cov.add(sec);
    sec.add(M(bx(.06, .008, .12), lite, [s * .028, 0, -.07]));
    const prim = G([s * .058, 0, 0]); sec.add(prim);
    for (let k = 0; k < 5; k++) prim.add(M(bx(.02, .006, .13 - k * .012), k < 3 ? dark : grey, [s * (.01 + k * .017), 0, -.07 + k * .004], [1, 1, 1], [0, s * (.18 - k * .06), 0]));
    w.userData = { s, cov, sec, prim };
  }
  // Schwanz: Fächer aus 7 Federn mit dunkler Endbinde
  const tail = G([0, .012, -.1]); body.add(tail); P.parts.tail = tail;
  for (let k = 0; k < 7; k++) {
    const a = (k - 3) * .09, f = G(); f.rotation.y = a; tail.add(f);
    f.add(M(bx(.022, .006, .09), grey, [0, 0, -.045])); f.add(M(bx(.023, .007, .02), black, [0, 0, -.085]));
  }
  // Beine: Lauf + drei Zehen nach vorn, eine nach hinten
  for (const s of [-1, 1]) {
    const L = G([s * .022, -.045, .012]); root.add(L); P.parts[s < 0 ? 'leg_l' : 'leg_r'] = L;
    L.add(M(cyl(.005, .004, .06, 5), pink, [0, -.03, 0]));
    for (const a of [-.45, 0, .45]) L.add(M(bx(.005, .004, .032), pink, [Math.sin(a) * .014, -.06, Math.cos(a) * .014], [1, 1, 1], [0, a, 0]));
    L.add(M(bx(.004, .004, .018), pink, [0, -.06, -.01]));
  }
  return P;
}
// Pose. o: { look (Kopfdrehung), dist (Gang), bank (Schräglage im Flug) }
export function posePigeon(P, mode, t, o = {}) {
  const pr = P.parts, wl = pr.wing_l, wr = pr.wing_r, seed = o.seed || 0;
  let bodyX = 0, headX = 0, headY = (o.look || 0), neckZ = 0, legK = 1, flap = 0, fold = 1, tailY = 0, rootY = .11;
  if (mode === 'sit') {          // ruhig: Kopf ruckt, ab und zu putzen
    const c = (t + seed * 3.1) % 7; headY += Math.sin(Math.floor(t * 1.3 + seed) * 2.3) * .5; neckZ = c > 5.6 ? -.25 * Math.sin((c - 5.6) / 1.4 * Math.PI) : 0;
    headX = c > 5.6 ? .7 * Math.sin((c - 5.6) / 1.4 * Math.PI) : 0; rootY = .1; legK = .6; tailY = Math.sin(t * .7 + seed) * .05;
  } else if (mode === 'peck') {  // pickt: Kopf vor und runter
    const c = (t * 2.2 + seed) % 2, k = c < .5 ? Math.sin(c / .5 * Math.PI) : 0; bodyX = .35 * k; headX = .9 * k; neckZ = .02 * k;
  } else if (mode === 'walk') {  // Kopfnicken im Schritt (Kopf bleibt stehen, Körper zieht nach)
    const ph = (o.dist || 0) / .09 * Math.PI; headX = .15 * Math.sin(ph * 2); pr.head.position.z = .018 + .012 * Math.sin(ph * 2);
    pr.leg_l.rotation.x = Math.sin(ph) * .5; pr.leg_r.rotation.x = -Math.sin(ph) * .5; rootY = .11 + Math.abs(Math.sin(ph)) * .006;
  } else if (mode === 'fly' || mode === 'startle') {
    const f = mode === 'startle' ? 15 : 11; flap = Math.sin(t * f + seed * 5); fold = 0; legK = 0; bodyX = -.12; headX = -.25 + .05 * flap;
  } else if (mode === 'glide') { flap = .35 + .05 * Math.sin(t * 3); fold = 0; legK = 0; bodyX = -.05; }
  P.root.position.y = rootY; P.root.rotation.set(bodyX, 0, o.bank || 0);
  pr.neck.rotation.set(neckZ, 0, 0); pr.head.rotation.set(headX, headY, 0);
  if (mode !== 'walk') { pr.head.position.z = .018; pr.leg_l.rotation.x = pr.leg_r.rotation.x = (1 - legK) * 1.2; }
  pr.leg_l.visible = pr.leg_r.visible = legK > .01 || mode === 'walk';
  pr.tail.rotation.set(fold ? -.08 : .1, tailY, 0); pr.tail.scale.x = fold ? 1 : 1.4;
  for (const w of [wl, wr]) {
    const s = w.userData.s;
    // gefaltet: Flügel liegt am Körper, Spitzen über dem Schwanz; offen: Schlag um die Längsachse (z), Hand knickt nach
    w.rotation.set(fold * .05, fold * -s * .12, -s * (fold * -.08 + (1 - fold) * (.25 + 1.05 * flap)));
    w.userData.cov.rotation.set(0, fold * s * .95, 0);
    w.userData.sec.rotation.set(0, fold * s * .9, -s * (1 - fold) * .25 * flap);
    w.userData.prim.rotation.set(0, fold * s * .55, -s * (1 - fold) * .45 * flap);
  }
}

// ======================================================================== Katze
// Rote Tigerkatze (coat 0) / grau getigert (1) / schwarz-weiß (2): Rumpf mit hellem Bauch, Streifen, Kopf mit Ohren (innen rosa), grüne Augen mit Schlitz,
// Schnauze weiß, Schnurrhaare, vier Beine je Ober-/Unterteil + Pfote (weiße Socken), Schwanz aus 9 Gliedern (geringelt).
// Teile: torso · chest · neck · head · ear_l/r · jaw · leg_fl/fr/bl/br (je .upper .lower .paw) · tail[0..8]
const COATS = [
  { base: 0xd9822f, dark: 0x9c4e1a, belly: 0xf2dcc0 },
  { base: 0x8b8a86, dark: 0x4c4b48, belly: 0xdcd8cf },
  { base: 0x24262a, dark: 0x111214, belly: 0xeeeeea },
];
export function makeCat(coat = 0) {
  const C0 = COATS[coat % COATS.length];
  const base = mat('cat_base' + coat, C0.base, .85), dark = mat('cat_dark' + coat, C0.dark, .85), belly = mat('cat_belly' + coat, C0.belly, .9);
  const pink = mat('cat_pink', 0xe39aa0, .7), eyeM = mat('cat_eye', 0x8fd14f, .25, 0, { emissive: 0x1c3a08, emissiveIntensity: .6 }), black = mat('cat_black', 0x0d0d0f, .4);
  const white = mat('cat_white', 0xf4f2ec, .6);
  const obj = G(), root = G([0, .27, 0]); obj.add(root);
  const C = { obj, root, parts: {}, legs: {}, tail: [] };
  // Rumpf (Kopf +z)
  const torso = G(); root.add(torso); C.parts.torso = torso;
  torso.add(M(sph(1, 14, 10), base, [0, 0, 0], [.1, .095, .2]));
  torso.add(M(sph(1, 12, 8), belly, [0, -.04, .02], [.075, .06, .16]));
  for (let k = 0; k < 6; k++) {   // Streifen quer über den Rücken
    const z = -.15 + k * .055, w = .1 * Math.sqrt(Math.max(.15, 1 - (z / .2) ** 2));
    torso.add(M(bx(w * 2.04, .012, .02), dark, [0, .089 * Math.sqrt(Math.max(.15, 1 - (z / .2) ** 2)), z], [1, 1, 1], [0, 0, 0]));
    for (const s of [-1, 1]) torso.add(M(bx(.012, .05, .018), dark, [s * w * .98, .045, z], [1, 1, 1], [0, 0, s * .45]));
  }
  // Brust + Hals + Kopf
  const chest = G([0, .01, .15]); torso.add(chest); C.parts.chest = chest;
  chest.add(M(sph(1, 12, 9), base, [0, 0, 0], [.085, .09, .085])); chest.add(M(sph(1, 10, 8), belly, [0, -.02, .05], [.06, .07, .045]));
  const neck = G([0, .05, .05]); chest.add(neck); C.parts.neck = neck;
  const head = G([0, .06, .045]); neck.add(head); C.parts.head = head;
  head.add(M(sph(1, 14, 10), base, [0, 0, 0], [.07, .062, .065]));
  head.add(M(sph(1, 10, 8), base, [0, -.012, -.01], [.074, .05, .055]));   // Wangen
  for (const s of [-1, 1]) {   // Schnauze: zwei Polster, Kinn
    head.add(M(sph(1, 8, 6), white, [s * .017, -.022, .055], [.022, .018, .018]));
    const ear = G([s * .038, .045, -.004]); ear.rotation.set(-.1, 0, s * -.32); head.add(ear); C.parts[s < 0 ? 'ear_l' : 'ear_r'] = ear;
    ear.add(M(cone(.026, .05, 4), base, [0, .02, 0])); ear.add(M(cone(.016, .036, 4), pink, [0, .016, .006]));
    head.add(M(sph(1, 10, 8), eyeM, [s * .028, .012, .052], [.014, .013, .008]));
    head.add(M(bx(.004, .018, .004), black, [s * .028, .012, .06]));                                            // Schlitzpupille
    head.add(M(bx(.012, .003, .003), dark, [s * .03, .038, .045], [1, 1, 1], [0, 0, s * .3]));                    // Stirnstreifen
    for (const k of [-1, 0, 1]) head.add(M(bx(.075, .0012, .0012), white, [s * .052, -.02 + k * .005, .056], [1, 1, 1], [0, s * .15, k * .12 * s]));   // Schnurrhaare
  }
  head.add(M(bx(.008, .022, .003), dark, [0, .045, .05]));
  head.add(M(sph(1, 6, 5), pink, [0, -.006, .068], [.01, .007, .007]));                                         // Nase
  const jaw = G([0, -.03, .03]); head.add(jaw); C.parts.jaw = jaw; jaw.add(M(sph(1, 8, 6), white, [0, -.006, .018], [.022, .012, .022]));
  // Beine: vorn unter der Brust, hinten unter dem Becken (Oberschenkel kräftiger)
  const legDef = { fl: [-.055, .02, .15], fr: [.055, .02, .15], bl: [-.06, .01, -.13], br: [.06, .01, -.13] };
  for (const [n, p] of Object.entries(legDef)) {
    const back = n[0] === 'b', up = G(p); torso.add(up);
    up.add(M(sph(1, 8, 6), base, [0, -.05, back ? -.01 : 0], back ? [.045, .08, .06] : [.032, .075, .035]));
    const lo = G([0, -.13, back ? -.02 : 0]); up.add(lo);
    lo.add(M(cyl(.019, .016, .12, 7), base, [0, -.05, 0]));
    if (n === 'fl' || n === 'br') lo.add(M(bx(.04, .012, .04), dark, [0, -.02, 0]));
    const paw = G([0, -.115, .012]); lo.add(paw); paw.add(M(sph(1, 8, 6), coat === 2 ? white : belly, [0, 0, 0], [.024, .015, .03]));
    C.legs[n] = { up, lo, paw, back };
  }
  // Schwanz: Kette aus 9 Gliedern ab dem Becken (geringelt)
  let parent = torso, z0 = -.19;
  for (let k = 0; k < 9; k++) {
    const g = G(k === 0 ? [0, .04, z0] : [0, 0, -.045]); parent.add(g);
    g.add(M(cyl(.019 - k * .0011, .021 - k * .0011, .05, 7), k % 2 ? dark : base, [0, 0, -.022], [1, 1, 1], [Math.PI / 2, 0, 0]));
    C.tail.push(g); parent = g;
  }
  C.tail[8].add(M(sph(1, 7, 6), dark, [0, 0, -.046], [.012, .012, .02]));
  return C;
}
// Pose. o: { dist (Gang), look (Kopf), k (Übergang 0..1), seed }
export function poseCat(C, mode, t, o = {}) {
  const L = C.legs, tl = C.tail, pr = C.parts, seed = o.seed || 0;
  let rootY = .27, rootX = 0, torsoX = 0, chestX = 0, neckX = 0, headX = 0, headY = o.look || 0, headZ = 0, jaw = 0;
  const leg = { fl: [0, 0], fr: [0, 0], bl: [0, 0], br: [0, 0] };   // [Oberteil x, Unterteil x]
  const breath = Math.sin(t * 1.6 + seed) * .006;
  let tailBase = -.5, tailWave = .25, tailCurl = .12, tailF = 1.3;
  if (mode === 'walk' || mode === 'run') {
    const run = mode === 'run', ph = (o.dist || 0) / (run ? .62 : .42) * Math.PI * 2, A = run ? .75 : .45;
    const s = x => Math.sin(ph + x);
    // Diagonalgang: vorne links + hinten rechts zusammen (Schritt), Galopp im Rennen
    leg.fl = [s(0) * A, Math.max(0, -Math.cos(ph)) * .9]; leg.br = [s(run ? .6 : 0) * A, Math.max(0, Math.cos(ph + (run ? .6 : 0))) * .7];
    leg.fr = [s(Math.PI) * A, Math.max(0, Math.cos(ph)) * .9]; leg.bl = [s(Math.PI + (run ? .6 : 0)) * A, Math.max(0, -Math.cos(ph + (run ? .6 : 0))) * .7];
    rootY = .27 + Math.abs(Math.cos(ph)) * (run ? .03 : .01); torsoX = run ? Math.sin(ph) * .08 : 0; headX = run ? .1 : .05 + Math.sin(ph * 2) * .03;
    tailBase = run ? -.1 : -.35; tailWave = .15; tailF = run ? 5 : 2;
  } else if (mode === 'sit') {      // sitzt aufrecht: Hinterteil unten, Vorderbeine gerade, Schwanz um die Pfoten
    rootY = .2; rootX = -.75; leg.bl = [-.9 + .75, 2.1]; leg.br = [-.9 + .75, 2.1]; leg.fl = [.75, 0]; leg.fr = [.75, 0];
    chestX = 0; neckX = .2; headX = .35 + Math.sin(t * .5 + seed) * .05; headY += Math.sin(t * .31 + seed) * .4; tailBase = -1.3; tailWave = .08; tailCurl = .32; tailF = .8;
  } else if (mode === 'beg') {      // sitzt und schaut hoch (bettelt um Futter), Schwanzspitze zuckt
    rootY = .2; rootX = -.85; leg.bl = [-.8 + .85, 2.1]; leg.br = [-.8 + .85, 2.1]; leg.fl = [.85, 0]; leg.fr = [.85, 0];
    neckX = .3; headX = .05; headZ = Math.sin(t * 1.3) * .18; tailBase = -1.2; tailWave = .2; tailCurl = .2; tailF = 6; jaw = Math.max(0, Math.sin(t * 2.4)) * .3;
  } else if (mode === 'lie' || mode === 'sleep') {   // eingerollt: Beine untergeschlagen, Kopf auf den Pfoten, Schwanz um den Körper
    const sl = mode === 'sleep'; rootY = .1 + breath * (sl ? 1.4 : 1);
    for (const n of ['fl', 'fr']) leg[n] = [1.45, -1.6]; for (const n of ['bl', 'br']) leg[n] = [-1.35, 2.3];
    neckX = .55; headX = sl ? .55 : .1; headY += sl ? .35 : Math.sin(t * .4 + seed) * .5; tailBase = -1.45; tailWave = sl ? .02 : .1; tailCurl = .45; tailF = .6;
  } else if (mode === 'swipe') {    // richtet sich auf, Pfote wischt nach vorn (Zeug vom Regal)
    const c = (t % 1.6) / 1.6, k = Math.sin(Math.min(1, c / .25) * Math.PI / 2), sw = c > .25 && c < .55 ? Math.sin((c - .25) / .3 * Math.PI) : 0;
    rootY = .27 + .1 * k; rootX = -.55 * k; leg.bl = [-.5 * k + .55 * k, .8 * k]; leg.br = [-.5 * k + .55 * k, .8 * k];
    leg.fr = [.55 * k - 1.8 * k - .6 * sw, -.4 - .5 * sw]; leg.fl = [.55 * k - .9 * k, .3]; headX = .25; neckX = .1; tailBase = -.2; tailWave = .35; tailF = 4;
  } else if (mode === 'eat') {      // frisst: Kopf tief, Kauen
    rootY = .24; torsoX = .12; neckX = .75; headX = .35; jaw = Math.max(0, Math.sin(t * 7)) * .35; leg.fl = [-.15, .1]; leg.fr = [-.15, .1]; leg.bl = [.25, -.3]; leg.br = [.25, -.3];
    tailBase = -.4; tailWave = .12; tailF = 1.2;
  } else if (mode === 'pounce') {   // geduckt, Hinterteil wackelt
    rootY = .17; torsoX = .1; leg.fl = [-.4, 1.1]; leg.fr = [-.4, 1.1]; leg.bl = [-.6, 1.5]; leg.br = [-.6, 1.5]; neckX = -.2; headX = -.15;
    C.root.position.x = Math.sin(t * 9) * .012; tailBase = -.15; tailWave = .3; tailF = 7;
  }
  if (mode !== 'pounce') C.root.position.x = 0;
  C.root.position.y = rootY; C.root.rotation.set(rootX, 0, 0);
  pr.torso.rotation.set(torsoX, 0, 0); pr.torso.scale.y = 1 + breath * 3;
  pr.chest.rotation.set(chestX, 0, 0); pr.neck.rotation.set(-neckX * .5 + (mode === 'sit' || mode === 'beg' ? -rootX : 0), 0, 0);
  pr.head.rotation.set(headX + (mode === 'sit' || mode === 'beg' ? .0 : 0), headY, headZ); pr.jaw.rotation.x = jaw;
  pr.ear_l.rotation.x = -.1 + Math.max(0, Math.sin(t * 2.3 + seed * 7)) ** 30 * .5; pr.ear_r.rotation.x = -.1 + Math.max(0, Math.sin(t * 1.9 + seed * 3)) ** 30 * .5;
  for (const n of ['fl', 'fr', 'bl', 'br']) { L[n].up.rotation.set(leg[n][0], 0, 0); L[n].lo.rotation.set(leg[n][1], 0, 0); L[n].paw.rotation.set(-leg[n][0] - leg[n][1] - (mode === 'sit' || mode === 'beg' ? rootX : 0), 0, 0); }
  // Schwanz: Grundwinkel + Welle (Phase wandert zur Spitze), Einrollen zur Spitze hin
  for (let k = 0; k < tl.length; k++) {
    const g = tl[k], f = k / (tl.length - 1);
    g.rotation.set(k === 0 ? tailBase : -.05 + tailCurl * f * .5, tailWave * Math.sin(t * tailF - k * .55 + seed), (mode === 'lie' || mode === 'sleep' || mode === 'sit') ? tailCurl * .9 : 0);
  }
}
