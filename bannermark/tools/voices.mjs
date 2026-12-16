// Rufe und Schreie mit ElevenLabs erzeugen und je Sprache zu einer Datei packen: assets/voices.mp3 (Englisch), assets/voices_de.mp3 (Deutsch) + js/voices.js
//   node tools/voices.mjs          fehlende Aufnahmen holen und packen (braucht ELEVENLABS_API_KEY, kostet Guthaben)
//   node tools/voices.mjs --ki     nur die Sprüche der Computergegner (js/persona.js, SAYS): fehlende holen, nach assets/taunts.mp3 + taunts_de.mp3 und js/taunts.js packen; voices.mp3 bleibt unberührt
//   node tools/voices.mjs --pack   nur neu packen. Rohaufnahmen liegen in assets/raw/voice (nicht im Repo), deutsche als de_<gruppe>_t<n>.mp3.
import { mkdirSync, existsSync, writeFileSync, readFileSync } from 'node:fs'; import { spawnSync } from 'node:child_process'; import { fileURLToPath } from 'node:url';
const R = fileURLToPath(new URL('..', import.meta.url)), DIR = R + 'assets/raw/voice/'; mkdirSync(DIR, { recursive: true });
// Stimmen aus dem Konto. helmut und wolf sprechen von Haus aus Deutsch (nur in SAY_DE)
const V = { harry: 'SOYHLrjzK2X1ezoPC6cr', callum: 'N2lVS1w4EtoT3dr4eOWO', charlie: 'IKne3meq5aSn9XLyUdCD', daniel: 'onwK4e9ZLuTAKqWW03F9', bill: 'pqHfZKP75CvOlQylNhV4', sarah: 'EXAVITQu4vr4xnSDxMaL', lily: 'pFZP5JQG7iQjIQuC4Bku', adam: 'pNInz6obpgDQGcFmaJgB', helmut: 'JiW03c2Gt43XNUQAumRP', wolf: '2OcnG4mH3jIMtWz3vKus' }, WOMEN = ['sarah', 'lily'];
// Gesprochenes: Gruppe → [Stimme, Text]
const SAY = {
  sel: [['harry', '[firm] Ready!'], ['callum', '[gruff] Your orders?'], ['charlie', '[loud] At your command!'], ['daniel', '[firm] Yes, commander?'], ['adam', '[firm] We stand ready.'], ['harry', '[gruff] Say the word!']],
  go: [['harry', '[shouting] On the move!'], ['callum', '[gruff] Moving out!'], ['charlie', '[shouting] Forward, march!'], ['daniel', '[firm] As you command!'], ['adam', '[loud] Right away!']],
  war: [['harry', '[shouting] [angry] CHARGE!'], ['callum', '[shouting] [angry] Attack!'], ['charlie', '[shouting] To battle!'], ['daniel', '[shouting] For our banner!'], ['adam', '[shouting] [angry] Cut them down!'], ['harry', '[shouting] [angry] No mercy!'], ['charlie', '[shouting] Break their line!']],
  yell: [['harry', '[screaming battle cry] RAAAAAH!'], ['charlie', '[screaming battle cry] YAAAAAH!'], ['callum', '[angry roar] HRAAAAGH!'], ['adam', '[screaming] For glory!'], ['harry', '[screaming] [angry] Die, you dog!'], ['daniel', '[shouting] Hold the line!'], ['callum', '[shouting] Come on, then!'], ['charlie', '[shouting] Push them back!']],
  hit: [['harry', '[in pain] Aargh!'], ['callum', '[grunts in pain] Ugh!'], ['charlie', '[in pain] Urgh!'], ['daniel', '[in pain] Agh!']],
  die: [['harry', '[screaming in agony] AAAAARGH!'], ['callum', '[dying scream] Aaaagh... [gasps]'], ['charlie', '[screaming in agony] NOOO! Aaagh!'], ['adam', '[screaming in pain] AAAAGH!']],
  last: [['daniel', '[dying] Ugh... I am done...'], ['bill', '[dying, gasping] Aagh... tell them... I fought...']],
  down: [['daniel', '[shouting] Man down!'], ['charlie', '[shouting] Fall back! Fall back!'], ['callum', '[shouting] We are losing men!']],
  fire: [['daniel', '[shouting] FIRE!'], ['harry', '[shouting] Take aim... FIRE!'], ['adam', '[shouting] Light the fuse!']],
  arrows: [['charlie', '[shouting] Loose!'], ['callum', '[shouting] Archers, loose!']],
  work: [['bill', '[friendly] Ready to work.'], ['sarah', '[friendly] Yes?'], ['lily', '[friendly] What needs doing?'], ['callum', '[friendly] Aye?']],
  job: [['bill', '[friendly] Right away.'], ['sarah', '[cheerful] I am on it!'], ['lily', '[cheerful] Off I go.'], ['callum', '[friendly] Consider it done.']],
  build: [['bill', '[cheerful] Time to build!'], ['sarah', '[cheerful] Hand me the hammer!'], ['callum', '[cheerful] Let us raise it up!']],
  done: [['bill', '[cheerful] It is finished!'], ['sarah', '[cheerful] The building is ready!']],
  help: [['sarah', '[screaming in fear] Help! Help us!'], ['lily', '[screaming in fear] They are here! Run!'], ['bill', '[shouting] To arms! We are under attack!']],
  wdie: [['sarah', '[screaming in agony] Aaaah!'], ['lily', '[screaming in agony] No! Aaagh!'], ['bill', '[dying] Aaagh...']],
  sail: [['callum', '[shouting] Aye, captain!'], ['charlie', '[shouting] Set sail!'], ['harry', '[shouting] All hands on deck!']],
  sink: [['charlie', '[screaming] We are going down!'], ['callum', '[screaming] Abandon ship!']],
  gold: [['callum', '[excited] Treasure! We found treasure!'], ['harry', '[excited] Gold! Look at all that gold!']],
  bandit: [['callum', '[menacing] That gold is ours!'], ['harry', '[menacing, shouting] Get them, boys!'], ['adam', '[menacing laugh] Fresh meat!']],
  hunt: [['charlie', '[calm] The hunt is on.'], ['bill', '[calm] Meat for the winter.']],
  won: [['daniel', '[triumphant, shouting] Victory is ours!']], lost: [['bill', '[sad] All is lost...']], age: [['daniel', '[proud, loud] A new age begins!']],
  // Antworten je Truppenart (hear.js: TROOP): Anklicken, Bewegen, Angreifen. Schiffe antworten beim Anklicken mit sail
  cav_sel: [['charlie', '[confident] Horses saddled!'], ['adam', '[firm] Riders ready!'], ['harry', '[eager] Where do we ride?'], ['daniel', '[firm] Mounted and waiting.']],
  cav_go: [['charlie', '[shouting] Onward, riders!'], ['harry', '[firm] At the gallop!'], ['adam', '[loud] Spurs in!']],
  cav_war: [['harry', '[shouting] [angry] Ride them down!'], ['charlie', '[shouting] Lances low, charge!'], ['adam', '[shouting] Trample them!']],
  rng_sel: [['daniel', '[firm] Eyes on the field.'], ['callum', '[calm] Sights are clear.'], ['charlie', '[confident] Give us a target.'], ['adam', '[firm] Ready to shoot.']],
  rng_go: [['daniel', '[firm] Keeping our range!'], ['charlie', '[loud] New position!'], ['callum', '[gruff] Moving, eyes open.']],
  rng_war: [['harry', '[shouting] Pick your targets!'], ['daniel', '[shouting] On my word... now!'], ['adam', '[shouting] Make every shot count!']],
  crew_sel: [['adam', '[firm] Engine crew, ready!'], ['bill', '[gruff] Show us a wall.'], ['callum', '[gruff] Crew standing by.'], ['charlie', '[eager] Something needs knocking down?']],
  crew_go: [['bill', '[strained] Heave! Push it along!'], ['callum', '[gruff] Wheels turning!'], ['adam', '[firm] Hauling forward!']],
  crew_war: [['adam', '[shouting] Bring it down!'], ['callum', '[shouting] Break it open!'], ['charlie', '[shouting] Knock it flat!']],
  sea_go: [['charlie', '[shouting] Hoist the sails!'], ['daniel', '[firm] Steady as she goes!'], ['callum', '[loud] Hard to starboard!']],
  sea_war: [['harry', '[shouting] Broadside, now!'], ['adam', '[shouting] Sink them all!'], ['daniel', '[shouting] Prepare to engage!']],
  hero_sel: [['callum', '[confident] Right here, chief.'], ['callum', '[calm] Rifle clean, boots dry.'], ['callum', '[curious] Somewhere new?'], ['callum', '[confident] I know the way.']],
  hero_go: [['callum', '[confident] I will scout ahead.'], ['callum', '[calm] Leave it to me.'], ['callum', '[cheerful] Off the beaten path!']],
  hero_war: [['callum', '[firm] Bayonet ready!'], ['callum', '[shouting] Have at you!'], ['callum', '[confident] They will not see me coming.']],
  merc_sel: [['harry', '[gruff] You paid, we listen.'], ['callum', '[sly] Gold first, questions later.'], ['bill', '[bored] What is the job?'], ['adam', '[gruff] Coin is good. Orders?']],
  merc_go: [['adam', '[gruff] Your coin, your road.'], ['callum', '[sly] Moving, boss.'], ['bill', '[gruff] On our way. For now.']],
  merc_war: [['harry', '[shouting] Earn your pay, lads!'], ['adam', '[shouting] Leave nothing standing!'], ['callum', '[menacing] Time to collect.']],
};
SAY.sail.push(['bill', '[gruff] Wind is in our favour.']);
// Deutsch: eigene, gleich kurze Sätze (keine wörtliche Übersetzung). ['=', datei] übernimmt eine englische Aufnahme ohne Worte.
// Gruppen ohne Worte (hit, die, wdie, eff, horde, cheer) fehlen hier: das Packen übernimmt sie aus dem Englischen, ebenso jede Gruppe ohne deutsche Aufnahme
const SAY_DE = {
  sel: [['harry', '[firm] Zur Stelle!'], ['callum', '[gruff] Befehle?'], ['charlie', '[loud] Zu Befehl!'], ['helmut', '[firm] Ja, Kommandant?'], ['adam', '[firm] Wir stehen bereit.'], ['harry', '[gruff] Ein Wort genügt!']],
  go: [['harry', '[shouting] Wir rücken aus!'], ['callum', '[gruff] Abmarsch!'], ['charlie', '[shouting] Vorwärts, marsch!'], ['helmut', '[firm] Wie befohlen!'], ['adam', '[loud] Sofort!']],
  war: [['harry', '[shouting] [angry] Angriff!'], ['callum', '[shouting] [angry] Drauf!'], ['charlie', '[shouting] In die Schlacht!'], ['helmut', '[shouting] Für unser Banner!'], ['adam', '[shouting] [angry] Streckt sie nieder!'], ['harry', '[shouting] [angry] Keine Gnade!'], ['charlie', '[shouting] Durchbrecht ihre Reihen!']],
  yell: [['=', 'yell_t0'], ['=', 'yell_t1'], ['=', 'yell_t2'], ['adam', '[screaming] Für den Ruhm!'], ['harry', '[screaming] [angry] Stirb, du Hund!'], ['helmut', '[shouting] Haltet die Linie!'], ['callum', '[shouting] Na los doch!'], ['charlie', '[shouting] Drängt sie zurück!']],
  last: [['helmut', '[dying] Ugh... es ist vorbei...'], ['bill', '[dying, gasping] Aagh... sagt ihnen... ich hab gekämpft...']],
  down: [['helmut', '[shouting] Mann am Boden!'], ['charlie', '[shouting] Rückzug! Rückzug!'], ['callum', '[shouting] Wir verlieren Leute!']],
  fire: [['helmut', '[shouting] FEUER!'], ['helmut', '[shouting] Anlegen... FEUER!'], ['wolf', '[shouting] Zündet die Lunte!']],
  arrows: [['charlie', '[shouting] Lasst die Pfeile fliegen!'], ['callum', '[shouting] Bogenschützen, schießt!']],
  work: [['bill', '[friendly] Ich pack mit an.'], ['sarah', '[friendly] Ja?'], ['lily', '[friendly] Was soll ich tun?'], ['callum', '[friendly] Jawohl?']],
  job: [['bill', '[friendly] Mach ich.'], ['sarah', '[cheerful] Bin schon dabei!'], ['lily', '[cheerful] Ich geh ja schon.'], ['callum', '[friendly] Wird erledigt.']],
  build: [['bill', '[cheerful] An die Arbeit!'], ['sarah', '[cheerful] Gib mir den Hammer!'], ['callum', '[cheerful] Das stellen wir auf!']],
  done: [['bill', '[cheerful] Geschafft, es steht!'], ['sarah', '[cheerful] Das Gebäude ist fertig!']],
  help: [['sarah', '[screaming in fear] Hilfe! Helft uns!'], ['lily', '[screaming in fear] Sie sind da! Lauft!'], ['bill', '[shouting] Zu den Waffen! Wir werden angegriffen!']],
  sail: [['callum', '[shouting] Jawohl, Kapitän!'], ['charlie', '[shouting] Segel setzen!'], ['harry', '[shouting] Alle Mann an Deck!'], ['bill', '[gruff] Der Wind steht gut.']],
  sink: [['charlie', '[screaming] Wir gehen unter!'], ['callum', '[screaming] Verlasst das Schiff!']],
  gold: [['callum', '[excited] Ein Schatz! Wir haben einen Schatz!'], ['harry', '[excited] Gold! Seht euch all das Gold an!']],
  bandit: [['callum', '[menacing] Das Gold gehört uns!'], ['harry', '[menacing, shouting] Schnappt sie euch, Jungs!'], ['adam', '[menacing laugh] Frischfleisch!']],
  hunt: [['charlie', '[calm] Die Jagd beginnt.'], ['bill', '[calm] Fleisch für den Winter.']],
  won: [['helmut', '[triumphant, shouting] Der Sieg ist unser!']], lost: [['bill', '[sad] Alles ist verloren...']], age: [['helmut', '[proud, loud] Ein neues Zeitalter beginnt!']],
  cav_sel: [['charlie', '[confident] Die Pferde sind gesattelt!'], ['adam', '[firm] Reiter bereit!'], ['harry', '[eager] Wohin reiten wir?'], ['helmut', '[firm] Aufgesessen und bereit.']],
  cav_go: [['charlie', '[shouting] Reitet los!'], ['wolf', '[firm] Im Galopp, los!'], ['adam', '[loud] Gebt ihnen die Sporen!']],
  cav_war: [['harry', '[shouting] [angry] Reitet sie nieder!'], ['helmut', '[shouting] Lanzen runter, Attacke!'], ['adam', '[shouting] Überrennt sie!']],
  rng_sel: [['helmut', '[firm] Das Feld im Blick.'], ['callum', '[calm] Freies Schussfeld.'], ['charlie', '[confident] Gebt uns ein Ziel.'], ['adam', '[firm] Schussbereit.']],
  rng_go: [['helmut', '[firm] Wir halten Abstand!'], ['charlie', '[loud] Stellungswechsel!'], ['callum', '[gruff] Unterwegs, Augen auf.']],
  rng_war: [['harry', '[shouting] Sucht euch Ziele!'], ['helmut', '[shouting] Auf mein Wort... jetzt!'], ['adam', '[shouting] Jeder Schuss ein Treffer!']],
  crew_sel: [['adam', '[firm] Mannschaft am Gerät!'], ['bill', '[gruff] Zeigt uns eine Mauer.'], ['callum', '[gruff] Die Mannschaft wartet.'], ['wolf', '[eager] Soll was einstürzen?']],
  crew_go: [['bill', '[strained] Hau ruck! Schieben!'], ['callum', '[gruff] Die Räder rollen!'], ['adam', '[firm] Wir ziehen nach vorn!']],
  crew_war: [['adam', '[shouting] Reißt es ein!'], ['callum', '[shouting] Brecht es auf!'], ['charlie', '[shouting] Macht es dem Erdboden gleich!']],
  sea_go: [['charlie', '[shouting] Leinen los!'], ['helmut', '[firm] Kurs halten!'], ['helmut', '[loud] Hart Steuerbord!']],
  sea_war: [['harry', '[shouting] Breitseite, jetzt!'], ['adam', '[shouting] Versenkt sie alle!'], ['helmut', '[shouting] Klar zum Gefecht!']],
  hero_sel: [['callum', '[confident] Der Kundschafter ist da.'], ['callum', '[calm] Büchse sauber, Stiefel trocken.'], ['callum', '[curious] Neues Gelände?'], ['callum', '[confident] Ich kenne den Weg.']],
  hero_go: [['callum', '[confident] Ich sehe mich um.'], ['callum', '[calm] Überlass das mir.'], ['callum', '[cheerful] Abseits der Wege!']],
  hero_war: [['callum', '[firm] Bajonett bereit!'], ['callum', '[shouting] Jetzt bist du dran!'], ['callum', '[confident] Die sehen mich nicht kommen.']],
  merc_sel: [['wolf', '[gruff] Du zahlst, wir hören.'], ['callum', '[sly] Erst das Gold, dann die Fragen.'], ['bill', '[bored] Was ist der Auftrag?'], ['wolf', '[gruff] Die Münze stimmt. Befehle?']],
  merc_go: [['wolf', '[gruff] Dein Gold, dein Weg.'], ['callum', '[sly] Wird gemacht, Chef.'], ['bill', '[gruff] Unterwegs. Vorerst.']],
  merc_war: [['wolf', '[shouting] Verdient euren Sold, Jungs!'], ['adam', '[shouting] Lasst nichts stehen!'], ['callum', '[menacing] Jetzt wird abgerechnet.']],
};
// Schreie von vielen und kurze Körperlaute: Geräusch-Modell, [Text, Sekunden]
const FX = {
  horde: [['Large medieval army of hundreds of men roaring a battle cry together as they charge, human voices only, no music', 3.5], ['Viking warband shouting in unison, deep aggressive war cry, human voices only, no music', 3], ['Crowd of soldiers yelling and screaming while charging into battle, human voices only', 3.2]],
  cheer: [['Army of men cheering in victory, shouting hurrah, human voices only, no music', 3.2]],
  die: [['Single man short death scream, stabbed in battle, close dry recording, no music', 1.3], ['Single male warrior dying groan, exhaling last breath, close dry recording', 1.4], ['Single man screaming in agony, short, close dry recording, no music', 1.2], ['Single soldier choking gurgling death rattle, short, close', 1.4], ['Single man short painful yell when hit by an arrow, then falls, voice only', 1.1]],
  hit: [['Single man short grunt of pain, punched in the stomach, dry close', .6], ['Single male short pain yelp, dry close', .6], ['Single man grunts when hit by sword, very short, dry', .6]],
  eff: [['Single male warrior short effort grunt swinging a heavy sword, dry close', .6], ['Single man short aggressive attack shout hah, dry close', .6], ['Single warrior short angry growl while striking, dry close', .7], ['Single man short exertion yell, axe swing, dry close', .6]],
};
const K = process.env.ELEVENLABS_API_KEY; let cost = 0; const post = async (p, b) => { for (let i = 0; i < 4; i++) { const r = await fetch('https://api.elevenlabs.io/v1' + p + '?output_format=mp3_44100_128', { method: 'POST', headers: { 'xi-api-key': K, 'content-type': 'application/json' }, body: JSON.stringify(b) }); if (r.ok) { cost += +r.headers.get('character-cost') || 0; return Buffer.from(await r.arrayBuffer()); } const t = (await r.text()).slice(0, 220); if (r.status !== 429 && r.status < 500) throw Error(r.status + ' ' + t); await new Promise(q => setTimeout(q, 3000 * (i + 1))); } throw Error('zu oft abgewiesen'); };
// Aufträge: g = Gruppe, f = Rohdatei, w = Frauenstimme. Deutsch mit language_code, damit das Modell nicht ins Englische kippt
const jobs = [], de = []; for (const [g, L] of Object.entries(SAY)) L.forEach(([v, text], i) => jobs.push({ g, w: WOMEN.includes(v), f: `${g}_t${i}`, go: () => post('/text-to-speech/' + V[v], { text, model_id: 'eleven_v4' }) })); for (const [g, L] of Object.entries(FX)) L.forEach(([text, d], i) => jobs.push({ g, f: `${g}_x${i}`, go: () => post('/sound-generation', { text, duration_seconds: d, prompt_influence: .55, model_id: 'eleven_text_to_sound_v2' }) }));
for (const [g, L] of Object.entries(SAY_DE)) L.forEach(([v, text], i) => de.push(v === '=' ? { g, f: text, w: jobs.find(j => j.f === text).w } : { g, w: WOMEN.includes(v), f: `de_${g}_t${i}`, go: () => post('/text-to-speech/' + V[v], { text, model_id: 'eleven_v4', language_code: 'de' }) }));
const KI = process.argv.includes('--ki'); if (!process.argv.includes('--pack') && !KI) { if (!K) { console.error('ELEVENLABS_API_KEY fehlt'); process.exit(1); } const L = [...jobs, ...de].filter(j => j.go && !existsSync(DIR + j.f + '.mp3')); let bad = 0; console.log(L.length, 'Aufnahmen fehlen'); const run = async () => { for (let j; (j = L.shift());) try { writeFileSync(DIR + j.f + '.mp3', await j.go()); } catch (e) { bad++; console.log('FEHLT', j.f, e.message); } }; await Promise.all([run(), run(), run()]); console.log('verbraucht', cost, 'Zeichen'); if (bad) process.exitCode = 1; }
// Packen: Stille vorn und hinten weg, gleiche Lautheit, hintereinander mit Pause, vorn ein Messton (gleicht den MP3-Vorlauf je Browser aus); Tabelle Gruppe → [[Beginn, Dauer, 1 = Frau], …]
// Kodiert für Sprache: Mono, 32 kHz, VBR (-q:a 8, im Mittel 40–48 kbit/s) bis 11 kHz; darüber liegt bei den Stimmen nur noch etwa −25 dB der Energie. Spart gut ein Fünftel gegenüber 56 kbit/s fest, Hüllkurve und Lage an allen Marken bleiben gleich
// Deutsch: jede Gruppe ohne deutsche Aufnahme kommt aus dem Englischen (Schreie, Stöhnen, Rufe vieler), so lädt jeder nur eine Datei
const ff = a => spawnSync('ffmpeg', ['-v', 'error', '-y', ...a], { maxBuffer: 1 << 28 }), SR = 44100, MARK = .1, SPEECH = ['-ar', '32000', '-q:a', '8', '-cutoff', '11000'], TALK = /^(sel|go|war|work|job|build|done|gold|bandit|hunt|down|help|won|lost|age|sail|sink|fire)$|_(sel|go|war)$/;
function pack(list, out) {
  const head = new Int16Array(SR * .5), parts = [Buffer.from(head.buffer)], T = {}; for (let i = 0; i < 177; i++) head[SR * MARK + i | 0] = 31000 * Math.sin(i / SR * 2000 * 2 * Math.PI); let pos = head.length;
  for (const j of list) { const f = DIR + j.f + '.mp3'; if (!existsSync(f)) continue; const crowd = j.g === 'horde' || j.g === 'cheer', max = (j.max || (crowd ? 3.4 : TALK.test(j.g) ? 2.8 : j.g === 'last' ? 4.4 : /die/.test(j.g) ? 2.5 : 1.8)) + (j.f.startsWith('de_') ? .4 : 0), r = ff(['-i', f, '-af', `silenceremove=start_periods=1:start_threshold=-42dB,areverse,silenceremove=start_periods=1:start_threshold=-40dB,areverse,highpass=f=90,atrim=0:${max},dynaudnorm=f=120:g=5:p=0.8:m=12`, '-ar', String(SR), '-ac', '1', '-f', 's16le', '-']); const b = r.stdout; if (!b || b.length < SR * .16) { console.log('LEER', j.f, String(r.stderr).slice(0, 120)); continue; } const n = b.length >> 1, s = new Int16Array(b.buffer.slice(b.byteOffset, b.byteOffset + n * 2)); let e = 0, p = 1; for (const v of s) { e += v * v; p = Math.max(p, Math.abs(v)); } const g = Math.min(30000 / p, 32767 * .16 / Math.sqrt(e / n)), fade = Math.min(n, SR * (n > SR * (max - .02) ? .35 : .05) | 0); for (let i = 0; i < n; i++) s[i] = s[i] * g * (i > n - fade ? (n - i) / fade : 1); (T[j.g] ||= []).push([+(pos / SR).toFixed(3), +(n / SR).toFixed(3), ...(j.w ? [1] : [])]); parts.push(Buffer.from(s.buffer), Buffer.alloc(Math.round(SR * .12) * 2)); pos += n + Math.round(SR * .12); }
  const raw = DIR + out.replace(/mp3$/, 'pcm'); writeFileSync(raw, Buffer.concat(parts)); const r = ff(['-f', 's16le', '-ar', String(SR), '-ac', '1', '-i', raw, ...SPEECH, R + 'assets/' + out]); if (r.status) { console.error(String(r.stderr)); process.exit(1); }
  console.log('VOICES OK', out, Object.values(T).flat().length, 'Rufe,', (pos / SR).toFixed(1), 's,', Math.round(readFileSync(R + 'assets/' + out).length / 1024), 'KB'); return T;
}
// Sprüche der Computergegner: je Art eine Stimme [englisch, deutsch], Ton je Anlass. Eine Gruppe je Satz (<art>_<anlass>_<nr>), damit eine fehlende Aufnahme nichts verschiebt
if (KI) {
  const { SAYS, TRAITS, SAY_KEYS } = await import('../js/persona.js'), VK = { even: ['sarah', 'sarah'], bold: ['harry', 'wolf'], wary: ['daniel', 'helmut'], trade: ['lily', 'lily'], build: ['bill', 'bill'] };
  const TONE = { even: ['[confident]', '[firm]', '[proud]', '[serious]', '[respectful]', '[warm]'], bold: ['[menacing]', '[shouting]', '[cocky]', '[furious]', '[frustrated]', '[laughs] [triumphant]'], wary: ['[calm, cold]', '[grim]', '[satisfied]', '[bitter]', '[resigned]', '[calm, satisfied]'], trade: ['[sly]', '[smug]', '[pleased]', '[outraged]', '[sighs]', '[smug]'], build: ['[confident]', '[proud]', '[proud]', '[upset]', '[tired]', '[proud]'] };
  const J = []; TRAITS.forEach((r, a) => SAY_KEYS.forEach((k, e) => SAYS[a][k].forEach(([de, en], i) => { const g = `${r.k}_${k}_${i}`, tone = TONE[r.k][e]; J.push({ g, max: 6.6, l: 'en', f: `ki_${g}`, w: r.v === 'f', go: () => post('/text-to-speech/' + V[VK[r.k][0]], { text: `${tone} ${en}`, model_id: 'eleven_v4' }) }, { g, max: 6.6, l: 'de', f: `de_ki_${g}`, w: r.v === 'f', go: () => post('/text-to-speech/' + V[VK[r.k][1]], { text: `${tone} ${de}`, model_id: 'eleven_v4', language_code: 'de' }) }); })));
  if (!process.argv.includes('--pack')) { if (!K) { console.error('ELEVENLABS_API_KEY fehlt'); process.exit(1); } const L = J.filter(j => !existsSync(DIR + j.f + '.mp3')); console.log(L.length, 'Sprüche fehlen'); let bad = 0; const run = async () => { for (let j; (j = L.shift());) try { writeFileSync(DIR + j.f + '.mp3', await j.go()); } catch (e) { bad++; console.log('FEHLT', j.f, e.message); } }; await Promise.all([run(), run(), run()]); console.log('verbraucht', cost, 'Zeichen'); if (bad) process.exitCode = 1; }
  const T = pack(J.filter(j => j.l === 'en'), 'taunts.mp3'), T_DE = pack(J.filter(j => j.l === 'de'), 'taunts_de.mp3'), one = o => Object.fromEntries(Object.entries(o).map(([k, v]) => [k, v[0]]));
  writeFileSync(R + 'js/taunts.js', `// Erzeugt von tools/voices.mjs --ki: Stellen der Sprüche in assets/taunts.mp3 (TAUNTS, Englisch) und assets/taunts_de.mp3 (TAUNTS_DE, Deutsch), <art>_<anlass>_<nr> → [Beginn, Dauer] in Sekunden\nexport const TAUNTS = ${JSON.stringify(one(T))};\nexport const TAUNTS_DE = ${JSON.stringify(one(T_DE))};\n`); process.exit(process.exitCode || 0);
}
const has = j => existsSync(DIR + j.f + '.mp3'), en = pack(jobs, 'voices.mp3'), mine = new Set(de.filter(j => !j.f.startsWith('de_') || has(j)).map(j => j.g)), lack = Object.keys(SAY_DE).filter(g => !de.some(j => j.g === g && j.f.startsWith('de_') && has(j)));
if (lack.length) console.log('ohne deutsche Aufnahme (englisch gepackt):', lack.join(' ')); const T_DE = pack([...de.filter(j => mine.has(j.g) && !lack.includes(j.g)), ...jobs.filter(j => !mine.has(j.g) || lack.includes(j.g))], 'voices_de.mp3');
writeFileSync(R + 'js/voices.js', `// Erzeugt von tools/voices.mjs: Stellen der Rufe in assets/voices.mp3 (CLIPS, Englisch) und assets/voices_de.mp3 (CLIPS_DE, Deutsch), Gruppe → [[Beginn, Dauer, 1 = Frau], …] in Sekunden\nexport const CLIPS = ${JSON.stringify(en)};\nexport const CLIPS_DE = ${JSON.stringify(T_DE)};\n`);
