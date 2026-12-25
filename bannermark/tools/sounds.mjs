// Geräusche mit ElevenLabs (eleven_text_to_sound_v2): erzeugen, packen, prüfen
//   node tools/sounds.mjs          prüfen: Pegel, Länge, Schleifennähte; dann spielt jeder Klang kopflos und stumm (OfflineAudioContext), auch ohne Dateien → SOUNDS OK
//   node tools/sounds.mjs --get    fehlende Aufnahmen holen (ELEVENLABS_API_KEY, kostet Guthaben: rund 11 Zeichen je Sekunde) und packen
//   node tools/sounds.mjs --pack   nur packen: assets/sounds.mp3 + assets/amb/*.mp3 + js/sounds.js. Rohaufnahmen liegen in assets/raw/sfx (nicht im Repo); dort auch „aus“ = ausgemusterte.
// Die Musik (assets/music, erzeugt mit tools/music.mjs) prüft der Lauf ohne Schalter mit: Dateien, Nähte, Lautheit, Wechsel Aufbau → Kampf → Aufbau, Fanfare, Ersatz ohne Dateien
import { mkdirSync, existsSync, writeFileSync, readFileSync, statSync } from 'node:fs'; import { spawnSync } from 'node:child_process'; import { fileURLToPath } from 'node:url';
const R = fileURLToPath(new URL('..', import.meta.url)), DIR = R + 'assets/raw/sfx/', DA = R + 'assets/amb/', MARK = .1;
// Name → [Aufnahmen, Sekunden beim Erzeugen, Höchstlänge im Spiel, Text oder [Texte reihum]]
const FX = {
  1: [6, 0.8, 0.34, ['Loud axe chop into wood', 'Axe chopping into a tree trunk once, solid woody chop, dry close', 'Lumberjack chopping a tree with an axe, one hit']],
  2: [5, .8, .42, ['Pickaxe striking rock once in a mine, bright metallic clink, dry close', 'Pickaxe hitting a gold vein, bright ringing metallic ping, mine']],
  3: [5, .8, .36, ['Pickaxe hitting hard stone, dull crack, small stone chips falling', 'Stone chisel and hammer hitting a stone block once, dull hard chip, dry close']],
  4: [3, 1, 0.88, ['Rustling leaves of a bush while picking berries', 'Hand picking berries from a bush, one short rustle of leaves, close']],
  5: [3, 0.7, 0.4, 'Butcher knife cutting meat once, short wet slice, dry close'],
  6: [4, 1, .9, ['Scythe swinging through dry wheat, swish', 'Scythe cutting grass, one swish']],
  sow: [3, 1, .9, 'Handful of seeds scattered onto dry soil, soft patter'],
  7: [6, 0.7, 0.22, ['Hammer hitting a nail, carpentry, one hit', 'Carpenter hammer hitting a nail into wood once, dry close']],
  clash: [7, 0.8, 0.44, ['One heavy sword parry, steel blade hitting steel blade once, short scrape and ring, dry close', 'Single clash of two steel swords striking each other once, close, sharp metallic ring, dry', 'Quick sword strike against an axe head, one metallic clank, dry close']],
  shield: [4, 0.8, 0.28, ['Axe slamming into an iron rimmed wooden shield once, heavy thud, dry close', 'Sword striking a wooden shield once, hard dull wooden impact, dry close', 'Sword hits a wooden shield hard']],
  flesh: [6, 0.7, 0.54, ['Sword slash into flesh, wet squelch', 'Sword slash cutting into a body through leather, one short wet impact, dry close', 'Blade stabbing flesh once, short wet thud, dry close']],
  armor: [4, 0.7, 0.32, ['Sword blow glancing off a steel breastplate once, short metallic impact with chain mail rattle', 'Mace hitting plate armour once, one heavy dull metal clank, dry close']],
  spear: [3, 0.7, 0.4, ['Spear thrust, fast whoosh followed by one dull stab impact, dry close', 'Wooden spear shaft striking and piercing through chain mail once, dry close']],
  bow: [5, 1, .7, ['Bow and arrow shot, loud bowstring twang and arrow whoosh', 'Bowstring twang, arrow released', 'Thwip, arrow leaves the bow, short whoosh', 'Medieval archer shoots an arrow, string pluck and swoosh']],
  xbow: [4, 0.8, 0.36, ['Crossbow firing, loud snap and thwip', 'Single crossbow shot, heavy mechanical trigger clack and hard string snap, dry close']],
  blow: [2, 0.6, 0.28, 'Blowgun shot, quick puff of air'],
  arrow: [3, 0.9, 0.34, 'Single arrow flying past very fast, whistling whoosh, dry'],
  awood: [3, 0.6, 0.32, 'Single arrow hitting a wooden plank, hard thock with short vibration, dry close'],
  adirt: [3, .8, .45, ['Arrow impact in grass, soft thump', 'Stick stabbed into soil, dull thud', 'Arrow thuds into the ground']],
  abody: [4, 0.6, 0.3, 'Single arrow hitting a body, short dull meaty thud, dry close'],
  musk: [6, 1.5, 1, ['Old black powder gun shot, loud bang with smoke hiss', 'Loud musket gunshot', 'Flintlock rifle fired, loud gunshot crack outdoors']],
  volley: [3, 2.4, 1.5, 'Volley of thirty muskets fired almost at once by a line of infantry outdoors, dense crackling gunshots, short echo'],
  can: [4, 2.4, 1.34, ['One old artillery cannon shot, punchy low blast, rolling tail, outdoors', 'Single black powder field cannon firing once outdoors, loud deep boom with short echo']],
  bomb: [2, 3.2, 2.02, 'Giant siege bombard cannon firing once, enormous deep thunderous boom, long rolling echo outdoors'],
  gren: [4, 1.7, 1.12, 'Loud grenade explosion, sharp blast with debris'],
  boom: [4, 2.6, 1.48, 'Barrel of gunpowder exploding, massive deep blast, wooden debris raining down, outdoors'],
  bdirt: [4, 1.4, 1.2, 'Boulder crashing into the ground, earth and rocks flying'],
  bwall: [4, 1.5, 0.88, 'Cannonball smashing into a stone wall once, loud crack, stones and rubble falling'],
  bwater: [3, 1.5, 1.16, 'Cannonball plunging into deep water once, big heavy splash'],
  fling: [4, 1.4, 0.78, ['Catapult launch, wooden arm swings and slams, rope creaks', 'Medieval catapult firing once, rope tension snap and wooden arm slamming against the crossbeam']],
  treb: [2, 2.4, 1.8, ['Giant wooden trebuchet swinging and releasing once, heavy creaking timber, huge low whoosh of the long arm', 'Huge wooden beam swinging fast, deep whoosh, creaking timber']],
  bal: [3, 1, 0.66, 'Giant crossbow ballista firing, loud string snap and whoosh'],
  ram: [4, 1.2, 0.7, 'Battering ram hitting a heavy wooden castle gate once, deep booming wooden impact'],
  fire: [4, 1.5, 1.12, ['Clay pot of burning oil shattering on the ground, flames whooshing up once', 'Fire pot breaking, flames burst']],
  burn: [2, 2.4, 1.68, 'Wooden roof suddenly catching fire, big flame whoosh then crackling'],
  ruin: [2, 3.2, 2.24, 'Wooden house collapsing, beams snapping, planks and roof crashing down, dust settling'],
  ruins: [2, 3.6, 2.94, 'Large stone castle wall collapsing, heavy avalanche of stone blocks and rubble, deep rumble'],
  crack: [3, 1.4, .95, ['Large tree trunk creaking then cracking and splitting, wood fibres snapping, starting to fall, close', 'Tree about to fall, slow wooden creak, loud cracks, leaves rushing through the air']],
  trunk: [3, 1.6, .9, 'Huge tree trunk crashing onto the forest floor, one heavy thump with breaking branches and leaves'],
  saw: [2, 1.2, 1.14, 'Hand saw cutting through a wooden plank, two strokes, close'],
  dig: [3, 0.9, 0.68, 'Shovel digging into soil once and throwing the earth aside, close'],
  net: [2, 1.2, 0.92, 'Fishing net pulled out of the water, dripping and small splashes, close'],
  cart: [2, 2.6, 2.5, 'Wooden ox cart rolling slowly over a bumpy dirt road, wheels creaking and rattling'],
  gallop: [2, 2.2, 2.2, 'Several horses galloping past on grass, fast heavy hoofbeats'],
  neigh: [2, 1.7, 1.6, 'Single horse neighing loudly once, close'],
  march: [1, 2.6, 2.38, 'Group of soldiers marching in step on a dirt road, heavy boots and light armour rattle'],
  gate: [2, 2, 1.86, 'Big wooden door creaking open, iron hinges'],
  gate0: [2, 1.6, 0.88, 'Heavy wooden castle gate slamming shut once, wooden bar dropping into place'],
  iron: [2, 2.2, 2.04, 'Medieval portcullis gate raised, heavy chains clanking loudly'],
  iron0: [2, 1.6, 0.96, 'Heavy iron portcullis dropping down and slamming onto stone once, metal clang and chains'],
  oil: [2, 2, 2, 'Pouring boiling oil, loud sizzling'],
  trap: [2, 1.4, 0.78, 'Pit trap collapsing, thin branches snapping and earth falling into a hole, one dull thump'],
  snap: [3, 0.8, 0.32, 'Bear trap snapping shut, loud metal clack'],
  mill: [1, 4.5, 3.76, 'Gunpowder factory exploding, gigantic chain of blasts, long thunderous rumble, beams and stones raining down, outdoors'],
  douse: [2, 1.6, 1.44, 'Bucket of water thrown on a fire, loud hissing steam, flames going out'],
  cow: [2, 1.8, 1.6, 'Single cow mooing once, pasture'],
  sheep: [2, 1.2, 1.1, 'Single sheep bleating once, pasture'],
  eleph: [2, 2.2, 1.9, 'Single war elephant trumpeting loudly once, outdoors'],
  estep: [3, 0.9, 0.58, 'Single very heavy elephant footstep on dry earth, deep low thump, dry close'],
  sail: [2, 1.6, 1.48, 'Large canvas ship sail flapping and catching the wind'],
  oar: [3, 1.4, 1.26, 'Wooden rowing oars pulling through the water once, gentle swoosh and drip'],
  splash: [3, 1, 0.92, 'Man falling into water, one splash'],
  creak: [2, 1.8, 1.7, 'Old wooden sailing ship hull creaking slowly on the water'],
  wreck: [2, 3.6, 2.86, ['Ship sinking, water gushing and bubbling, wood creaking', 'Shipwreck, large wooden ship breaking, wood groaning and water pouring in']],
  wolf: [2, 2.8, 2.54, 'Single wolf howling at night, long howl, outdoors'],
  growl: [2, 1.2, 1, ['Angry dog snarling and biting', 'Angry wolf snarling and biting, close']],
  deer: [2, 1.2, 1.18, ['Single deer calling, one short bleat, forest', 'Stag roaring in the forest']],
  coin: [4, 0.7, 0.56, 'A few gold coins dropped into a leather pouch, short bright clink, close'],
  chest: [2, 1.6, 1.54, ['Wooden treasure chest creaking open', 'Old wooden treasure chest opening, iron latch and creaking lid, then gold coins glittering']],
  horn: [3, 2.4, 1.82, 'Single low medieval war horn blast, one long note, outdoors, no drums, no voices'],
  drum: [4, 1.2, 0.88, 'Loud big war drum hit, one boom'],
  drums: [2, 2.8, 2.74, 'War drums pounding a steady marching rhythm, deep, no melody, no voices'],
  bell: [2, 2.8, 2.2, 'Church bell ringing quickly'],
  thunder: [2, 3.8, 3.68, 'Single loud thunder crack followed by deep rolling rumble, outdoors'],
  click: [3, 0.5, 0.16, 'Very short soft tap on a small hollow wooden block, user interface click, dry'],
  sel: [3, 0.5, 0.16, ['Soft wooden click', 'Gentle tap on wood, game interface', 'Very short soft wooden tick with a light leather touch, user interface select, dry']],
  order: [3, 0.5, 0.22, 'Short double wooden tap, two quick light knocks, user interface confirm, dry'],
  war: [3, 0.7, 0.54, 'Sword drawn quickly from its scabbard, short metallic shing, dry close'],
  place: [3, 0.7, 0.34, 'Heavy wooden beam set down on the ground once, solid warm thud, dry close'],
  done: [2, 1.6, 1.34, 'Cheerful short glockenspiel chime, building finished'],
  no: [2, 0.5, 0.36, 'Dull muted low double knock on thick wood, refusal, user interface, dry'],
  born: [3, 0.8, 0.48, 'Two soft marimba notes, pleasant game notification'],
  tech: [2, 1.8, 1.14, 'Gentle discovery chime, soft bells, strategy game research complete'],
  free: [2, 1.8, 1.3, ['Small bright hand bell rung twice and a soft harp pluck, cheerful game notification', 'Small bright hand bell ringing twice']],
  ship: [2, 3, 2.74, 'Horse drawn wooden wagon arriving, horse snorting, wheels rolling to a stop'],
  chat: [1, 0.6, 0.44, 'Small glass bell ping, message notification'],
  alarm: [2, 2.4, 1.56, 'Two urgent short war horn blasts, warning signal, outdoors, no voices'],
  warn: [2, 1, 0.62, ['Two quick sharp hand bell strikes, urgent short warning signal, strategy game alert notification', 'Short urgent alert: two fast bright metallic gong taps, warning, game notification']],
  mark: [1, 2.2, 1.7, 'One proud short brass horn call of two rising notes, medieval signal, no voices'],
  age: [2, 4.5, 2.06, 'Majestic short medieval brass fanfare with one deep bell strike and light cymbal, a new era begins, no voices'],
  win: [1, 5.5, 3.78, 'Triumphant medieval victory fanfare, trumpets and big drums, ends on a strong final chord, no voices'],
  lose: [1, 5, 3.7, 'Slow mournful low horn and one deep drum, defeat, sad ending, no voices'],
  up: [2, 1.6, 0.92, 'Hammer on anvil twice then a warm bell, upgrade complete'],
  rumor: [1, 1.6, 0.98, 'A coin sliding across a wooden tavern table, a mug set down, then paper map unfolding, close'],
};
// Zusammengesetzt: Name → [Teil, Beginn, Stärke]. Der Stamm schlägt genau 1,1 s nach dem ersten Knacken auf (so lange fällt der Baum im Bild)
const JOIN = { tree: [['crack', 0, .75], ['4', .3, .25], ['4', .62, .4], ['trunk', 1.1, 1]] }, PART = ['crack', 'trunk'];
// Hufschlag eines einzelnen Reiters (hoof, hear.js): saubere Einzeltritte aus den Galopp-Aufnahmen [Rohdatei, Sekunde der Spitze] (gallop und ausgemusterte Fassung aus/gallop_2: viele Pferde, aber einzelne Tritte stehen frei),
// neu gesetzt im Dreitakt des Galopps [Zeit im Sprung, Stärke], zwei Sprünge je Clip, drei Fassungen. Ein Sprung dauert STRIDE s; hear.js setzt den nächsten Clip genau 2 · STRIDE nach dem vorigen an (js/sounds.js: HOOF)
const HOOF = [['aus/gallop_2', .2943], ['aus/gallop_2', .4116], ['aus/gallop_2', .6585], ['aus/gallop_2', 1.6238], ['aus/gallop_2', .898], ['gallop_1', 2.0828], ['aus/gallop_2', 1.1474], ['gallop_0', .2345], ['aus/gallop_2', .5388]], BEAT = [[0, .75], [.105, 1], [.21, .85]], STRIDE = .575;
// Dauerklänge (Schleifen): Name → [Sekunden, Text, Hochpass in Hz]
const LOOP = {
  day: [22, 'Songbirds chirping in a peaceful countryside on a summer day, light breeze, natural field recording', 180],
  night: [20, 'Night ambience, many crickets, quiet countryside', 400],
  jungle: [22, 'Dense tropical rainforest ambience, exotic birds calling, insects buzzing, frogs, natural field recording', 150],
  wind: [18, 'Wind blowing', 60],
  snow: [18, 'Cold winter wind over a snowy plain, low hollow airy howl, natural field recording', 60],
  rain: [14, 'Rain falling, steady rain ambience', 120],
  river: [14, 'Small river flowing gently along its bank, soft babbling water, natural field recording', 120],
  sea: [20, 'Calm sea waves rolling onto a beach, soft surf, natural field recording', 60],
  battle: [20, 'Huge medieval battle in the distance, armies fighting, metal clashing, screams', 70],
  fire: [12, 'Large wooden fire burning, steady roaring and crackling flames, close, natural field recording', 60],
  march: [10, 'Large army marching in step on a dirt road, hundreds of boots and light armour rattle, steady rhythm, no drums', 60],
  ride: [10, 'Large group of horses galloping steadily over grassland, dense rolling hoofbeats', 45],
  tavern: [18, 'Busy medieval tavern interior ambience, crowd murmuring, mugs clinking', 110],
  windmill: [14, 'Old wooden windmill turning slowly, soft rhythmic wooden creaking and cloth sails swooshing in light wind, quiet', 60],
  // Küste und Landschaft (hear.js: Kamera nahe am Meeresufer → surf und gulls; look → breeze, crickets, leaves)
  surf: [20, 'Ocean waves breaking on a sandy beach right at the shoreline, rolling surf, white foam hissing up the sand and draining back, natural field recording', 45],
  gulls: [20, 'Seagulls calling over a quiet beach, a few gulls crying near and far with pauses between calls, soft distant sea, natural field recording', 220],
  breeze: [18, 'Light warm tropical sea breeze rustling palm leaves, soft airy gusts, natural field recording', 80],
  crickets: [18, 'Dry grassland on a hot summer afternoon, many grasshoppers and cicadas chirping, light wind over the steppe, natural field recording', 300],
  leaves: [18, 'Autumn wind blowing through trees, dry leaves rustling and tumbling over the ground, natural field recording', 70],
};
const arg = k => process.argv.includes(k), K = process.env.ELEVENLABS_API_KEY, ff = a => spawnSync('ffmpeg', ['-v', 'error', '-y', ...a], { maxBuffer: 1 << 29 }), pcm = (f, sr, af) => { const b = ff(['-i', f, ...(af ? ['-af', af] : []), '-ac', '1', '-ar', String(sr), '-f', 'f32le', '-']).stdout; return new Float32Array(b.buffer.slice(b.byteOffset, b.byteOffset + (b.length & ~3))); };
const rms = (x, a, n) => { let s = 0; for (let i = a; i < a + n; i++) s += (x[i] || 0) ** 2; return Math.sqrt(s / n); }, loud = (x, w) => { let m = 0; for (let i = 0; i + w <= x.length; i += w >> 1) m = Math.max(m, rms(x, i, w)); return m || rms(x, 0, x.length); }, mp3 = (x, sr, rate, f) => { const r = spawnSync('ffmpeg', ['-v', 'error', '-y', '-f', 'f32le', '-ar', String(sr), '-ac', '1', '-i', '-', '-ar', '32000', ...(rate[0] === 'q' ? ['-q:a', rate.slice(1)] : ['-b:a', rate]), f], { input: Buffer.from(x.buffer), maxBuffer: 1 << 28 }); if (r.status) throw Error(String(r.stderr)); };
if (arg('--get')) {
  if (!K) { console.error('ELEVENLABS_API_KEY fehlt'); process.exit(1); } mkdirSync(DIR, { recursive: true }); let cost = 0, bad = 0;
  const post = async b => { for (let i = 0; i < 5; i++) { const r = await fetch('https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_128', { method: 'POST', headers: { 'xi-api-key': K, 'content-type': 'application/json' }, body: JSON.stringify({ model_id: 'eleven_text_to_sound_v2', ...b }) }); if (r.ok) { cost += +r.headers.get('character-cost') || 0; return Buffer.from(await r.arrayBuffer()); } const t = (await r.text()).slice(0, 200); if (r.status !== 429 && r.status < 500) throw Error(r.status + ' ' + t); await new Promise(q => setTimeout(q, 2500 * (i + 1))); } throw Error('zu oft abgewiesen'); };
  const Q = []; for (const [n, [k, d, , p]] of Object.entries(FX)) for (let i = 0; i < k; i++) { const t = Array.isArray(p) ? p[i % p.length] : p; Q.push([`${n}_${i}`, { text: t + (/no voices|interface|notification|chime|bell/.test(t) ? '' : ', no music, no voices'), duration_seconds: d, prompt_influence: .5 }]); } for (const [n, [d, p]] of Object.entries(LOOP)) Q.push([`amb_${n}_0`, { text: p + ', no music', duration_seconds: d, prompt_influence: .4, loop: true }]);
  const L = Q.filter(([f]) => !existsSync(DIR + f + '.mp3')), run = async () => { for (let j; (j = L.shift());) try { writeFileSync(DIR + j[0] + '.mp3', await post(j[1])); } catch (e) { bad++; console.log('FEHLT', j[0], e.message); } }; console.log(L.length, 'Aufnahmen fehlen'); await Promise.all([run(), run(), run(), run()]); console.log('verbraucht', cost, 'Zeichen'); if (bad) process.exitCode = 1;
}
if (arg('--get') || arg('--pack')) {
  // Einzelklänge: Stille weg, gleich laut (lauteste 40 ms), Spitzen weich begrenzt, Ausklang; vorn ein Messton, mit dem audio.js den MP3-Vorlauf des Browsers ausgleicht
  const SR = 44100, T = {}, out = [new Float32Array(SR * .5)]; let pos = out[0].length; for (let i = 0; i < 177; i++) out[0][SR * MARK + i | 0] = .95 * Math.sin(i / SR * 4000 * Math.PI);
  const soft = v => { const b = Math.abs(v); return b > .6 ? Math.sign(v) * (.6 + .32 * Math.tanh((b - .6) / .32)) : v; }, put = (n, y) => { (T[n] ||= []).push([+(pos / SR).toFixed(3), +(y.length / SR).toFixed(3)]); out.push(y, new Float32Array(SR * .06)); pos += y.length + SR * .06; }, C = {};
  for (const [n, [k, , max]] of Object.entries(FX)) for (let i = 0; i < k; i++) {
    const f = `${DIR}${n}_${i}.mp3`; if (!existsSync(f)) { console.log('FEHLT', n, i); continue; } const x = pcm(f, SR, 'highpass=f=38'), w = SR * .01 | 0, e = []; for (let j = 0; j + w <= x.length; j += w) e.push(rms(x, j, w)); const m = Math.max(...e), a = Math.max(0, e.findIndex(v => v > m * .03) * w - w / 2 | 0), z = Math.min(x.length, (e.findLastIndex(v => v > m * .012) + 2) * w, a + (max * SR | 0)), y = x.slice(a, z), g = .3 / loud(y, SR * .04 | 0), fi = 40, fo = Math.min(y.length * .4, SR * (z < x.length - w ? .12 : .06)) | 0;
    for (let j = 0; j < y.length; j++) y[j] = soft(y[j] * g) * Math.min(1, j / fi, (y.length - j) / fo); (C[n] ||= []).push(y); if (!PART.includes(n)) put(n, y);
  }
  for (const [n, P] of Object.entries(JOIN)) for (let i = 0; i < C[P[0][0]].length; i++) { const L = P.map(([p, t, g]) => [C[p][i % C[p].length], t * SR | 0, g]), y = new Float32Array(Math.max(...L.map(([c, t]) => c.length + t))); for (const [c, t, g] of L) for (let j = 0; j < c.length; j++) y[t + j] += c[j] * g; put(n, y.map(soft)); }
  if (HOOF.some(([f]) => !existsSync(DIR + f + '.mp3'))) console.log('FEHLT Hufschlag: Rohdateien', HOOF.map(q => q[0]).filter((f, i, L) => L.indexOf(f) === i).join(' ')); else { const hit = HOOF.map(([f, t]) => { const x = pcm(DIR + f + '.mp3', SR, 'highpass=f=38'), a = (t - .008) * SR | 0, y = x.slice(a, a + (.064 * SR | 0)), p = y.reduce((m, v) => Math.max(m, Math.abs(v)), 0), fo = .025 * SR | 0; return y.map((v, j) => v / p * Math.min(1, j / 40, (y.length - j) / fo)); });
    for (let k = 0; k < 3; k++) { const y = new Float32Array((STRIDE + BEAT.at(-1)[0] + .07) * SR | 0); for (let s = 0; s < 2; s++) BEAT.forEach(([t, g], b) => { const c = hit[(k * 4 + s * 3 + b) % hit.length], o = (s * STRIDE + t) * SR | 0; for (let j = 0; j < c.length; j++) y[o + j] += c[j] * g; }); const g = .3 / loud(y, SR * .04 | 0); put('hoof', y.map(v => soft(v * g))); } }
  // Einzelklänge als VBR (-q:a 7, im Mittel um 45 kbit/s) statt 56 kbit/s fest: ein Fünftel kleiner, voller Frequenzgang, weniger Vorecho vor Schlägen (gemessen an allen Marken)
  const all = new Float32Array(pos); let o = 0; for (const p of out) { all.set(p, o); o += p.length; } mp3(all, SR, 'q7', R + 'assets/sounds.mp3');
  // Schleifen: Ende in den Anfang überblenden (an der Stelle mit dem ähnlichsten Verlauf, damit Schritte im Takt bleiben) und vorn wie hinten .3 s weiterführen: jedes Fenster der Länge L ist dann nahtlos, egal wie viel Vorlauf das MP3 hat
  mkdirSync(DA, { recursive: true }); const SL = 32000, L = {}; for (const [n, [, , hp]] of Object.entries(LOOP)) {
    const f = `${DIR}amb_${n}_0.mp3`; if (!existsSync(f)) { console.log('FEHLT', n); continue; } const x = pcm(f, SL, `highpass=f=${hp},lowpass=f=13500,dynaudnorm=f=800:g=11:p=.7:m=3`), X = SL * .8 | 0, w = 320, e = []; for (let j = 0; j + w <= x.length; j += w) e.push(Math.log(rms(x, j, w) + 1e-5)); const q = X / w | 0; let best = -2, len = 0; for (let c = e.length - q - 250; c <= e.length - q; c++) { let a = 0, b = 0, s = 0, u = 0, v = 0; for (let i = 0; i < q; i++) { a += e[i] / q; b += e[c + i] / q; } for (let i = 0; i < q; i++) { const A = e[i] - a, B = e[c + i] - b; s += A * B; u += A * A; v += B * B; } const r = s / Math.sqrt(u * v + 1e-9) - Math.abs(a - b) * .5; if (r > best) { best = r; len = c * w; } }
    const y = x.slice(0, len); for (let i = 0; i < X; i++) { const t = i / X * Math.PI / 2; y[i] = x[i] * Math.sin(t) + x[len + i] * Math.cos(t); } const pk = y.reduce((a, v) => Math.max(a, Math.abs(v)), 0), g = Math.min(.1 / rms(y, 0, len), 1.6 / pk), E = SL * .3, p = new Float32Array(len + 2 * E); for (let i = 0; i < p.length; i++) p[i] = soft(y[(i - E + len) % len] * g); mp3(p, SL, '48k', DA + n + '.mp3'); L[n] = +(len / SL).toFixed(4);
  }
  writeFileSync(R + 'js/sounds.js', `// Erzeugt von tools/sounds.mjs: Stellen der Geräusche in assets/sounds.mp3 (Name → [[Beginn, Dauer], …] in Sekunden), Länge der Schleifen assets/amb/<name>.mp3, Stelle des Messtons, Abstand der Hufschlag-Clips\nexport const SFX = ${JSON.stringify(T)};\nexport const AMB = ${JSON.stringify(L)}, MARK = ${MARK}, HOOF = ${2 * STRIDE};\n`);
  console.log('gepackt:', Object.values(T).flat().length, 'Geräusche', (pos / SR).toFixed(0), 's', Math.round(statSync(R + 'assets/sounds.mp3').size / 1024), 'KB,', Object.keys(L).length, 'Schleifen', Math.round(Object.keys(L).reduce((s, n) => s + statSync(DA + n + '.mp3').size, 0) / 1024), 'KB');
}

if (process.argv.length < 3) {
  const { SFX, AMB } = await import('../js/sounds.js'), { CLIPS, CLIPS_DE } = await import('../js/voices.js'), { TAUNTS, TAUNTS_DE } = await import('../js/taunts.js'), one = T => Object.fromEntries(Object.entries(T).map(([k, v]) => [k, [v]])), { serve, browser } = await import('./lib.mjs'), bad = [], SR = 32000, db = v => (20 * Math.log10(v + 1e-9)).toFixed(1), chk = (ok, t) => { if (!ok) bad.push(t); };
  // Dateien (auch die Sprüche der Computergegner, bis 7 s): jeder Clip hörbar, sauber getrennt, Spitzen im Rahmen (über 1 schadet nicht: WebAudio rechnet mit Kommazahlen, begrenzt wird erst am Ende); Schleifen laufen an der Naht genau weiter und haben kein Loch
  for (const [f, T, top = 4.6] of [['sounds', SFX], ['voices', CLIPS], ['voices_de', CLIPS_DE], ['taunts', one(TAUNTS), 7], ['taunts_de', one(TAUNTS_DE), 7]]) { const x = pcm(R + `assets/${f}.mp3`, SR); let at = 0; while (Math.abs(x[at]) < .3 && at < SR * .4) at++; const o = at / SR - MARK; let lo = 9, hi = 0, pk = 0, end = 0; chk(Math.abs(o) < .06, f + ': Messton bei ' + at / SR); for (const [n, t, d] of Object.entries(T).flatMap(([n, L]) => L.map(q => [n, ...q])).sort((a, b) => a[1] - b[1])) { const c = x.subarray((t + o) * SR | 0, (t + o + d) * SR | 0), l = loud(c, Math.min(c.length, SR * .04 | 0)), p = c.reduce((a, v) => Math.max(a, Math.abs(v)), 0), gap = rms(x, (t + o + d + .012) * SR | 0, SR * .03 | 0); lo = Math.min(lo, l); hi = Math.max(hi, l); pk = Math.max(pk, p); chk(l > .1 && p < 1.6 && d > .06 && d < top && t >= end && gap < .02, `${f}/${n}@${t}: laut ${db(l)} Spitze ${db(p)} Dauer ${d} danach ${db(gap)}`); end = t + d; } console.log(`${f}: ${Object.values(T).flat().length} Clips, lauteste 40 ms ${db(lo)} bis ${db(hi)} dB, Spitze ${db(pk)} dB, Vorlauf ${(o * 1000).toFixed(1)} ms`); }
  for (const [n, len] of Object.entries(AMB)) { const x = pcm(DA + n + '.mp3', SR), a = MARK * SR | 0, N = SR * .15 | 0, l = len * SR | 0; let s = 0, u = 0, v = 0; for (let i = 0; i < N; i++) { const p = x[a + i], q = x[a + l + i]; s += p * q; u += p * p; v += q * q; } const c = s / Math.sqrt(u * v + 1e-12), m = rms(x, a, l); let low = 9; for (let i = a; i + SR < a + l; i += SR / 2) low = Math.min(low, rms(x, i, SR) / m); chk(c > .75 && low > .08 && x.length >= a + l + N, `Schleife ${n}: Naht ${c.toFixed(3)}, leiseste Sekunde ${db(low)} dB`); console.log(`Schleife ${n.padEnd(8)} ${len.toFixed(1)} s, Naht ${c.toFixed(3)}, ${db(m)} dB, leiseste Sekunde ${db(low)} dB`); }
  // Musik: alle Stücke da, zusammen höchstens 4,5 MB; Schleifen: um loopEnd klingt es genau wie um loopStart (dort setzt das Abspielen wieder an); Lautheit wie in tools/music.mjs verlangt
  const { LOOPS, STINGS } = await import('../js/tunes.js'), { TUNES } = await import('./music.mjs'), DM = R + 'assets/music/', lufs = (f, ss, t) => { const r = spawnSync('ffmpeg', ['-hide_banner', '-nostats', '-ss', String(ss), '-t', String(t), '-i', f, '-af', 'ebur128', '-f', 'null', '-']); const m = String(r.stderr).match(/I:\s+(-?[\d.]+) LUFS/g); return m ? +m.at(-1).match(/-?[\d.]+/)[0] : -70; }; let mb = 0;
  // Startbild: Einsätze der Musik auf Wachsen (1,55 s), Siegel (5,55 s) und Sturzflug (9,55 s)
  { const { ONCE } = await import('../js/tunes.js'), f = DM + 'intro.mp3', x = existsSync(f) ? pcm(f, 44100) : [], q = 4410, e = Array.from({ length: Math.floor(x.length / q) }, (_, i) => db(rms(x, i * q, q))); mb += x.length ? statSync(f).size : 0; const at = t => { const i = Math.round(t * 10); return Math.max(e[i], e[i + 1]) - Math.min(e[i - 1], e[i - 2]); }; chk(x.length && Math.abs(x.length / 44100 - ONCE.intro) < .2 && [1.55, 5.55, 9.55].every(t => at(t) > 5), 'Musik Startbild: Einsätze ' + [1.55, 5.55, 9.55].map(at)); console.log('Musik Startbild', ONCE.intro, 's, Einsätze um dB:', [1.55, 5.55, 9.55].map(t => at(t).toFixed(0)).join(' ')); }
  chk(['calm0', 'calm1', 'war', 'siege'].every(k => LOOPS[k]) && ['age', 'win', 'lose'].every(k => STINGS[k]), 'Musikstücke fehlen in js/tunes.js');
  for (const [n, [a, len]] of Object.entries(LOOPS)) { const f = DM + n + '.mp3'; if (!existsSync(f)) { chk(false, 'Musik fehlt: ' + n); continue; } mb += statSync(f).size; const x = pcm(f, 44100), N = 44100 * .25 | 0, A0 = a * 44100 | 0, E0 = (a + len) * 44100 | 0; let s = 0, u = 0, v = 0; for (let i = -N; i < N; i++) { const p = x[A0 + i], q = x[E0 + i]; s += p * q; u += p * p; v += q * q; } const c = s / Math.sqrt(u * v + 1e-12), L = lufs(f, a, len), want = TUNES[n][4], d = x.length / 44100 - a - len; chk(c > .9 && Math.abs(L - want) < 1.5 && d > .2 && len > 25, `Musik ${n}: Naht ${c.toFixed(3)}, ${L} LUFS statt ${want}, hinter der Schleife ${d.toFixed(2)} s`); console.log(`Musik ${n.padEnd(6)} Vorspiel ${a.toFixed(1)} s + Schleife ${len.toFixed(1)} s, Naht ${c.toFixed(3)}, ${L} LUFS, ${Math.round(statSync(f).size / 1024)} KB`); }
  for (const [n, d] of Object.entries(STINGS)) { const f = DM + n + '.mp3'; if (!existsSync(f)) { chk(false, 'Musik fehlt: ' + n); continue; } mb += statSync(f).size; const x = pcm(f, 44100), L = lufs(f, 0, 30), want = TUNES[n][4], dd = x.length / 44100; chk(Math.abs(L - want) < 2 && Math.abs(dd - d) < .2 && d >= 3 && d <= 10 && rms(x, 0, 44100 * .3 | 0) > .01, `Musik ${n}: ${L} LUFS statt ${want}, ${dd.toFixed(2)} s statt ${d}`); console.log(`Musik ${n.padEnd(6)} ${d.toFixed(1)} s, ${L} LUFS, ${Math.round(statSync(f).size / 1024)} KB`); }
  chk(mb <= 4.5 * 1048576, 'Musik zu groß: ' + mb); console.log(`Musik zusammen ${(mb / 1048576).toFixed(2)} MB`);
  // Im Browser: audio.js rechnet in einen OfflineAudioContext (den gibt kein Lautsprecher wieder, darum ohne hush: das würde die Messung stummschalten). Erst ohne Dateien (Ersatztöne), dann mit
  const S = await serve(), b = await browser(), run = async (files, fn, arg) => { const c = await b.newContext(), p = await c.newPage(); p.on('pageerror', e => bad.push('Fehler ' + e.message)); if (!files) await p.route('**/*.mp3', r => r.abort()); await p.goto(S.url + 'game.json'); await p.evaluate(() => { window.mk = async (sec, files) => { const C = new OfflineAudioContext(2, 44100 * sec, 44100); window.AudioContext = function () { return C; }; const M = await import('/bannermark/js/audio.js'); M.vol.sfx = M.vol.voice = M.vol.amb = 1; M.vol.music = 0; M.unlock(); for (let i = 0; i < 200 && files && !(M.state().sounds && M.state().voices); i++) await new Promise(r => setTimeout(r, 50)); const at = (t, f) => C.suspend(t).then(async () => { try { await f(); } catch (e) { setTimeout(() => { throw e; }); } C.resume(); }); return { C, M, at }; }; window.lev = (r, a, d) => { let m = 0, s = 0; const n = Math.min(r.length, (a + d) * 44100 | 0); for (let c = 0; c < 2; c++) { const x = r.getChannelData(c); for (let i = a * 44100 | 0; i < n; i++) { m = Math.max(m, Math.abs(x[i])); s += x[i] * x[i]; } } return [m, Math.sqrt(s / 2 / d / 44100)]; }; }); const r = await p.evaluate(fn, arg); await c.close(); return r; };
  const each = async ([L, files]) => { const { C, M, at } = await mk(L.length * 4 + 4, files), res = []; L.forEach(([f, n, o], i) => at(i * 4 + .5, () => { res[i] = f === 'play' ? M.play(n, 1) : M.say(n, o); })); const r = await C.startRendering(); return { on: M.state(), L: L.map(([f, n], i) => [f + ' ' + n, res[i], ...lev(r, i * 4 + .5, 3.9)]) }; };
  const names = ['1', '2', '3', '4', '5', '6', '7', ...'clash bow thud boom fling ram fire ruin tree die sel order war click no place done born tech coin alarm age mark bell win lose chat'.split(' ')], syn = await run(false, each, [names.map(n => ['play', n]), false]); for (const [n, ok, p, l] of syn.L) chk(ok && p > .01 && p <= 1, `Ersatz ${n}: ${ok} ${p}`); chk(!syn.on.sounds, 'Ersatz lief mit Dateien');
  const all = [...new Set([...names, ...Object.keys(SFX)])].map(n => ['play', n]).concat(Object.keys(CLIPS).map(n => ['say', n, {}]), [['say', 'work', { f: 1 }], ['say', 'die', { f: 1 }]]), real = await run(true, each, [all, true]); for (const [n, ok, p, l] of real.L) chk(ok && p > .02 && p <= 1, `${n}: ${ok} Spitze ${p}`); console.log(`Ersatztöne ${syn.L.length}, mit Dateien ${real.L.length} Namen gespielt; Spitzen ${db(Math.min(...real.L.map(q => q[2])))} bis ${db(Math.max(...real.L.map(q => q[2])))} dB`); if (process.env.LAUT) for (const q of real.L) console.log(q[0].padEnd(14), db(q[2]), db(q[3]));
  // Deutsch: mit voiceLang('de') kommt jede Gruppe aus voices_de.mp3; Gruppen mit Worten haben eine eigene deutsche Aufnahme
  const dl = await run(true, async G => { const C = new OfflineAudioContext(2, 44100 * (G.length * 1.2 + 2), 44100); window.AudioContext = function () { return C; }; const M = await import('/bannermark/js/audio.js'); M.voiceLang('de'); M.vol.voice = 1; M.unlock(); for (let i = 0; i < 200 && !(M.state().voices && M.state().vfile === 'de'); i++) await new Promise(r => setTimeout(r, 50)); const o = []; G.forEach((g, i) => C.suspend(i * 1.2 + .5).then(() => { o.push([g, M.say(g, {}), ...(M.state().said || [])]); C.resume(); })); await C.startRendering(); return { vf: M.state().vfile, o }; }, Object.keys(CLIPS_DE));
  chk(dl.vf === 'de', 'deutsche Datei nicht geladen'); for (const [g, ok, n, l] of dl.o) chk(ok && n === g && l === 'de', `Deutsch ${g}: ${ok} ${n} ${l}`); const WORDS = (await import('node:fs')).readFileSync(R + 'tools/voices.mjs', 'utf8').match(/const SAY_DE = \{([\s\S]*?)\n\};/)[1].match(/^\s+(\w+):/gm).map(q => q.trim().slice(0, -1)); for (const g of WORDS) chk(CLIPS_DE[g]?.length >= (CLIPS[g]?.length || 1) - 1, 'keine deutsche Aufnahme: ' + g); console.log(`Deutsch: ${dl.o.filter(q => q[1] && q[3] === 'de').length}/${dl.o.length} Gruppen aus voices_de.mp3, ${WORDS.length} Gruppen mit eigenen deutschen Sätzen`);
  // Getümmel: 6 s lang alles auf einmal, dazu Dauerklänge; danach Ruhe
  const mix = await run(true, async L => { const { C, M, at } = await mk(22, true); let top = 0, n = 0, amb = 0; const A = { night: .3, rain: 1, water: 1, forest: 1, battle: 1, zoom: 60, look: 3, sea: .5, fire: 1, march: 1, ride: 1, tavern: 1, windmill: 1 }; at(.2, async () => { for (let i = 0; i < 100; i++) { M.ambient(A); await new Promise(r => setTimeout(r, 60)); if (M.state().amb.length >= 11) break; } amb = M.state().amb.length; }); for (let t = 1; t < 10; t += .5) at(t + .013, () => M.ambient(A)); at(6.011, () => { M.battle(1); }); for (let i = 0; i < 240; i++) at(4.5 + i * .025, () => { for (let k = 0; k < 6; k++) { const q = L[Math.random() * L.length | 0]; n += M[q[0]](q[1], q[0] === 'play' ? .3 + Math.random() * .8 : { v: 1 }) ? 1 : 0; } top = Math.max(top, M.state().live); }); for (let t = 10; t < 22; t += .5) at(t + .027, () => M.ambient({})); at(21.6, () => { amb += '→' + M.state().amb.join('/'); }); const r = await C.startRendering(); return { top, n, amb, ruhe: lev(r, 2, 2), voll: lev(r, 5, 5), aus: lev(r, 20, 1.5) }; }, all.filter(q => !/win|lose|age|mark/.test(q[1])));
  chk(mix.top <= 24 && mix.top > 15, 'Stimmen ' + mix.top); chk(mix.voll[0] <= 1, 'übersteuert ' + mix.voll[0]); chk(mix.ruhe[1] > .003, 'Dauerklänge stumm'); chk(mix.aus[1] < mix.ruhe[1], 'verklingt nicht'); console.log(`Getümmel: ${mix.n} Klänge in 6 s, höchstens ${mix.top} zugleich, Spitze ${db(mix.voll[0])} dB, Mittel ${db(mix.voll[1])} dB; Schleifen ${mix.amb}, allein ${db(mix.ruhe[1])} dB, nach dem Abklingen ${db(mix.aus[1])} dB`);
  // Hufschlag einzelner Reiter (hear.js trot, Uhr der Ohren = Uhr der Klänge): 0–4 s ein laufender Reiter, 4–8 s drei laufende, ein stehender Reiter und ein Elefant, 8–12 s hundert Reiter (dann nur die Schleife ride)
  const { HOOF } = await import('../js/sounds.js'); chk(SFX.hoof?.length === 3 && SFX.hoof.every(([, d]) => d > .5 && d < HOOF), 'Hufschlag-Clips: ' + JSON.stringify(SFX.hoof));
  const hf = await run(true, async () => { const { C, M, at } = await mk(13, true), { Ears } = await import('/bannermark/js/hear.js'); performance.now = () => C.currentTime * 1000;
    const v = { sees: () => true, tx: 60, tz: 60, zoom: 40, w: 1000, screen: x => [x * 8] }, E = new Ears({ view: v, me: 0 }), mkW = L => { const U = L.map(([t, mv], i) => ({ id: i + 1, t, p: 0, x: 58 + (i % 10) * 1.2, y: 58 + (i / 10 | 0) * 1.2, mv })), N = 80; return { U, id: new Map(U.map(u => [u.id, u])), ev: [], N, ter: new Uint8Array(N * N), res: new Uint8Array(N * N), E: { burn: [] }, B: [], M: {}, cfg: {} }; };
    const S = [mkW([['rider', 1]]), mkW([['rider', 1], ['knight', 1], ['pathr', 1], ['rider', 0], ['f11', 1]]), mkW(Array.from({ length: 100 }, () => ['rider', 1]))], n = [], top = [0, 0, 0];
    for (let t = .05; t < 12.6; t += .1) at(t, () => { const k = Math.min(2, t / 4 | 0), W = S[k]; E.air(W); E.tick(W); top[k] = Math.max(top[k], M.state().live); if (Math.abs(t % 4 - 3.95) < .05) n.push(M.state().n.hoof || 0); }); at(12.52, async () => { for (let i = 0; i < 80 && !M.state().amb.includes('ride'); i++) { E.next = 0; E.air(S[2]); await new Promise(r => setTimeout(r, 50)); } }); await C.startRendering(); return { n, top, ride: M.state().amb.includes('ride') }; });
  const [h1, h2, h3] = hf.n, solo = h1, three = h2 - h1; chk(solo >= 3 && solo <= 4 && three >= 6 && three <= 8 && hf.top[1] <= 3 && h3 - h2 <= 1 && hf.ride, `Hufschlag: ein Reiter ${solo} Clips in 4 s, drei Reiter ${three} (höchstens ${hf.top[1]} Stimmen), hundert Reiter ${h3 - h2}, Schleife ride ${hf.ride}`);
  console.log(`Hufschlag: ein Reiter ${solo} Clips in 4 s (alle ${HOOF} s), drei Reiter ${three} Clips von den zwei nächsten, höchstens ${hf.top[1]} Stimmen zugleich, hundert Reiter ${h3 - h2} neue (Schleife ride ${hf.ride ? 'an' : 'aus'})`);
  // Musik im Spiel (110 s im OfflineAudioContext): Aufbau calm0 → Treffer auf ein Gebäude → Kampf → nach 15 s Ruhe calm1 → Fanfare mit Absenkung → Menü leiser → nach einem Durchgang wieder calm0 → Regler auf 0 still
  const ms = await run(true, async () => { const C = new OfflineAudioContext(2, 44100 * 110, 44100); window.AudioContext = function () { return C; }; const M = await import('/bannermark/js/audio.js'); M.vol.sfx = M.vol.voice = M.vol.amb = 0; M.vol.music = 1; M.unlock(); M.level();
    for (let i = 0; i < 400 && M.state().tunes.length < 7; i++) { M.music('play'); await new Promise(r => setTimeout(r, 50)); } M.music('play'); const o = { loaded: M.state().tunes.join(), first: M.state().tune }, log = {}, at = (t, f) => C.suspend(t).then(() => { try { f(); } catch (e) { setTimeout(() => { throw e; }); } C.resume(); });
    for (let t = .25; t < 110; t += .25) { const q = +t.toFixed(2); at(q, () => { M.music(q >= 60 && q < 64 ? 'menu' : 'play'); log[q] = M.state().tune; }); } for (const t of [8, 8.4, 8.8, 9.2]) at(t + .01, () => M.hurt(1)); at(32.01, () => { o.age = M.sting('age'); }); at(32.7, () => { o.duck = M.state().duck; }); at(39.01, () => { o.back = M.state().duck; }); at(106.01, () => { M.vol.music = 0; M.level(); }); at(3.01, () => { o.win = M.sting('nix'); });
    const r = await C.startRendering(), w = []; for (let t = 1; t < 31; t += .25) w.push(lev(r, t, .25)[1]); w.sort((a, b) => a - b); return { o, log, calm: lev(r, 3, 4), war: lev(r, 13, 4), calm1: lev(r, 27, 4), sting: lev(r, 32.1, 3), loud: lev(r, 55, 3), menu: lev(r, 61, 2.5), all: lev(r, 0, 106), quiet: lev(r, 108.5, 1.4), gap: w[0] / w[w.length >> 1] }; });
  const tl = ms.log, seq = [5, 12, 23, 27, 62, 98, 104, 109].map(t => tl[t]).join(); chk(ms.o.first === 'calm0' && ms.o.loaded.split(',').length === 7, 'Musik nicht geladen: ' + ms.o.loaded); chk(seq === 'calm0,war,war,calm1,calm1,calm1,calm0,', 'Musikfolge ' + seq); chk(ms.o.age && !ms.o.win && ms.o.duck < .5 && ms.o.back > .9, `Fanfare ${ms.o.age}, Absenkung ${ms.o.duck} → ${ms.o.back}`);
  chk(ms.calm[1] > .02 && ms.war[1] > .02 && ms.calm1[1] > .02 && ms.all[0] <= 1 && ms.sting[0] > ms.calm1[0] && ms.menu[1] < ms.loud[1] * .75 && ms.quiet[1] < .002 && ms.gap > .2, `Musikpegel: Aufbau ${db(ms.calm[1])} Kampf ${db(ms.war[1])} calm1 ${db(ms.calm1[1])} Menü ${db(ms.menu[1])}/${db(ms.loud[1])} Fanfare ${db(ms.sting[0])} Spitze ${db(ms.all[0])} still ${db(ms.quiet[1])} Lücke ${ms.gap.toFixed(2)}`);
  console.log(`Musikfolge ${seq} · Aufbau ${db(ms.calm[1])} dB, Kampf ${db(ms.war[1])} dB, Menü ${db(ms.menu[1] / ms.loud[1])} dB leiser, Fanfare Spitze ${db(ms.sting[0])} dB, Absenkung auf ${ms.o.duck.toFixed(2)}, leisestes Viertel ${db(ms.gap)} dB unter dem Mittel`);
  // Sturm auf feindliche Gebäude: ein einzelner Pfeil nicht, vier Treffer schon; die Hymne geht dem Kampfstück vor und weicht nach 15 s Ruhe; ein Kanonenschuss genügt
  const sg = await run(true, async () => { const C = new OfflineAudioContext(2, 44100 * 62, 44100); window.AudioContext = function () { return C; }; const M = await import('/bannermark/js/audio.js'); M.vol.sfx = M.vol.voice = M.vol.amb = 0; M.vol.music = 1; M.unlock(); M.level(); for (let i = 0; i < 400 && M.state().tunes.length < 7; i++) { M.music('play'); await new Promise(r => setTimeout(r, 50)); } M.music('play');
    const log = {}, at = (t, f) => C.suspend(t).then(() => { try { f(); } catch (e) { setTimeout(() => { throw e; }); } C.resume(); }); for (let t = .25; t < 62; t += .25) { const q = +t.toFixed(2); at(q, () => { M.music('play'); log[q] = M.state().tune; }); } at(3.01, () => M.storm()); for (const t of [6, 6.4, 6.8, 7.2]) at(t + .01, () => M.hurt(1)); for (const t of [10, 10.3, 10.6, 10.9]) at(t + .01, () => M.storm()); at(45.01, () => M.storm(1)); const r = await C.startRendering(); return { log, calm: lev(r, 3, 3), siege: lev(r, 15, 6), all: lev(r, 0, 61) }; });
  const sq = [5, 9, 12, 24, 28, 44, 47, 58].map(t => sg.log[t]).join(); chk(sq === 'calm0,war,siege,siege,calm1,calm1,siege,siege', 'Sturmhymne ' + sq); chk(sg.siege[1] > sg.calm[1] && sg.all[0] <= 1, `Sturmhymne: ${db(sg.siege[1])} dB gegen ${db(sg.calm[1])}, Spitze ${db(sg.all[0])}`); console.log(`Sturmhymne ${sq}, ${db(sg.siege[1])} dB (Aufbau ${db(sg.calm[1])})`);
  // Ohne Musikdateien (offline): kein Stück, der synthetische Ersatz übernimmt; die Fanfare kommt dann aus sounds.mp3
  const off = await run(false, async () => { const C = new OfflineAudioContext(2, 44100, 44100); window.AudioContext = function () { return C; }; const M = await import('/bannermark/js/audio.js'); M.vol.music = 1; M.unlock(); M.level(); for (let i = 0; i < 100 && !M.state().lost; i++) { M.music('play'); await new Promise(r => setTimeout(r, 50)); } return { s: M.state(), age: M.sting('age') }; });
  chk(off.s.synth && off.s.tune === '' && !off.age, `Ersatzmusik: ${JSON.stringify(off.s)}`); console.log(`Ohne Musikdateien: Ersatz ${off.s.synth}, ${off.s.lost} Abrufe gescheitert`);
  await b.close(); S.close(); console.log(bad.length ? bad.slice(0, 30).join('\n') + '\nSOUNDS FEHLER ' + bad.length : 'SOUNDS OK'); if (bad.length) process.exitCode = 1;
}
