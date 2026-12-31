// Charaktere der Computergegner: Art (TRAITS, die Gewichte dazu stehen in ai.js: MOOD), Name je Volk (NAMES) und kurze Sprüche (SAYS, Deutsch und Englisch).
// Rechnet ohne Zufall: Art und Name folgen aus Kartennummer und Platz, sind also auf jedem Gerät gleich (Netzspiel). Die Aufnahmen der Sprüche macht tools/voices.mjs --ki.
import { NAMES_W1 } from './voelker_w1.js'; import { NAMES_W2 } from './voelker_w2.js';
import { hash } from './num.js';
// v = Stimme (f Frau, m Mann): danach richtet sich der Name. Index 0 gilt, wo nichts bekannt ist
export const TRAITS = [
  { k: 'even', n: ['Ausgewogen', 'Balanced'], d: ['Von allem etwas', 'A bit of everything'], v: 'f' },
  { k: 'bold', n: ['Angriffslustig', 'Aggressive'], d: ['Greift früher an, schickt öfter Reiter gegen Siedler', 'Attacks earlier, sends riders against settlers more often'], v: 'm' },
  { k: 'wary', n: ['Vorsichtig', 'Cautious'], d: ['Mehr Türme und Fallen, greift spät, aber mit großem Heer an', 'More towers and traps, attacks late but in force'], v: 'm' },
  { k: 'trade', n: ['Händlerin', 'Trader'], d: ['Markt, Händler und Söldner, viel Gold', 'Market, traders and mercenaries, plenty of gold'], v: 'f' },
  { k: 'build', n: ['Baumeister', 'Builder'], d: ['Mehr Siedler, schneller in die nächste Zeit', 'More settlers, faster into the next age'], v: 'm' },
];
// Je Volk drei Frauen- und drei Männernamen, wie sie dort heute noch üblich sind. Bewusst keine bekannten Herrscher, Feldherren oder Götter
export const NAMES = [
  ['Maren', 'Tilda', 'Hedda', 'Oswin', 'Bertram', 'Wendel'], ['Zahra', 'Samira', 'Nadia', 'Tarek', 'Idris', 'Karim'], ['Runa', 'Ylva', 'Solveig', 'Kjell', 'Torben', 'Arne'],
  ['Mirea', 'Kelda', 'Vesna', 'Borin', 'Radko', 'Dobran'], ['Sela', 'Mira', 'Tavi', 'Orun', 'Karu', 'Dovan'], ['Moema', 'Potira', 'Jandira', 'Cauã', 'Guaraci', 'Ubiratã'],
  ['Itzel', 'Nikte', 'Saasil', 'Balam', 'Yaxkin', 'Ikal'], ['Hester', 'Maud', 'Wilma', 'Corwin', 'Jasper', 'Edgar'], ['Marcella', 'Flavia', 'Tertia', 'Decimus', 'Quintus', 'Sextus'],
  ['Damaris', 'Eudora', 'Melitta', 'Nikandros', 'Kallias', 'Theron'], ['Akemi', 'Chiyo', 'Sayuri', 'Haruki', 'Masaru', 'Kenji'], ['Sapanit', 'Arishat', 'Batnoam', 'Abdeshmun', 'Yadamilk', 'Gerashtart'],
  ['Aylin', 'Leyla', 'Defne', 'Emre', 'Kaan', 'Kerem'], ['Thandi', 'Nomsa', 'Zanele', 'Sipho', 'Mandla', 'Themba'], ['Sigrid', 'Astrid', 'Gunnhild', 'Halvar', 'Torvald', 'Bjarni'],
  ['Saran', 'Bolor', 'Tuya', 'Altan', 'Ganbaatar', 'Arslan'], ['Killa', 'Chaska', 'Illa', 'Kusi', 'Waman', 'Kuntur'], ['Citlali', 'Xochitl', 'Yaretzi', 'Cuauhtli', 'Itzli', 'Mazatl'],
  ['Neferet', 'Meryt', 'Henut', 'Sabu', 'Ankhu', 'Hori'], ['Fanta', 'Awa', 'Kadiatou', 'Seydou', 'Bakary', 'Sekou'],
  ['Greta', 'Hanna', 'Ilse', 'Konrad', 'Egon', 'Gustav'],                         // Test-Volk 20: spielt nie der Computer, Namen nur der Vollständigkeit halber
  ['Seoyeon', 'Mirae', 'Eunji', 'Jihun', 'Taeyang', 'Dohyun'], ['Agnieszka', 'Danuta', 'Rūta', 'Zbyszek', 'Wojtek', 'Mindaugas'], ['Roxane', 'Anahita', 'Parisa', 'Dareios', 'Kambiz', 'Bahram'], ['Meilin', 'Xiulan', 'Yuehua', 'Weiming', 'Guofeng', 'Zhiyuan'], ['Ailsa', 'Morag', 'Isobel', 'Hamish', 'Alasdair', 'Lachlan'], ['Theodora', 'Zoe', 'Eudokia', 'Nikephoros', 'Alexios', 'Konstantin'], ['Verena', 'Regula', 'Vreni', 'Werner', 'Arnold', 'Niklaus'],
  ['Jehanne', 'Margot', 'Isabeau', 'Gaston', 'Philippe', 'Étienne'],
  ['Eleanor', 'Winifred', 'Rosamund', 'Geoffrey', 'Harold', 'Edmund'],
  ['Inés', 'Leonor', 'Beatriz', 'Rodrigo', 'Hernán', 'Gonzalo'],
  ['Luise', 'Friederike', 'Charlotte', 'Leopold', 'Joachim', 'Albrecht'],
  ['Olga', 'Wassilissa', 'Ludmila', 'Igor', 'Jaroslaw', 'Boris'],
  ['Dorothea', 'Jutta', 'Barbara', 'Hermann', 'Ulrich', 'Winrich'],
  ['Onomaris', 'Camma', 'Gyptis', 'Brennus', 'Ambiorix', 'Luctérios'],
  ['Sammu', 'Naqia', 'Atalja', 'Aschur', 'Sargon', 'Tiglat'],
  ['Zubaida', 'Rabia', 'Layla', 'Harun', 'Yusuf', 'Tariq'],
  ...NAMES_W1, ...NAMES_W2,
];
// Art aus Kartennummer und Platz (Platz = Nummer im Menü bzw. Spielernummer in der Welt)
export const traitOf = (seed, i) => Math.floor(hash(seed | 0, i | 0, 4111) * TRAITS.length) % TRAITS.length;
export const traitOk = v => Number.isInteger(v) && v >= 0 && v < TRAITS.length;
// Namen und Arten aller Computer-Plätze im Menü: q.trait −1 oder fehlt = Zufall. Kein Name doppelt; reichen die drei Namen nicht, kommt eine Zahl dazu
const ROMAN = ['', '', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII'];
export function cast(seed, slots) {
  const used = new Set(); return slots.map((q, i) => { if (q?.w !== 'ai') return null; const trait = traitOk(q.trait) ? q.trait : traitOf(seed, i), all = NAMES[q.f] || NAMES[0], L = TRAITS[trait].v === 'f' ? all.slice(0, 3) : all.slice(3), s = Math.floor(hash(seed | 0, i, 911) * 3); let name = ''; for (let k = 0; k < 3 && !name; k++) if (!used.has(L[(s + k) % 3])) name = L[(s + k) % 3]; for (let k = 2; !name; k++) if (!used.has(`${L[s]} ${ROMAN[k] || k}`)) name = `${L[s]} ${ROMAN[k] || k}`; used.add(name); return { trait, name }; });
}
// Sprüche: je Art und Anlass zwei bis drei Sätze [Deutsch, English]. first = erster Angriff auf dich, big = großer Angriff, age = neues Zeitalter, hall = Halle verloren, quit = gibt auf, win = Sieg
export const SAYS = [
  { // Ausgewogen
    first: [['Mal sehen, wie du dich bei einer echten Prüfung schlägst.', "Let's see how you handle a real test."], ['Zeit, unsere Kräfte zu messen.', 'Time to measure our strength.'], ['Nichts für ungut, aber jetzt komme ich.', 'No hard feelings, but here I come.']],
    big: [['Das ist meine ganze Stärke, zeig mir deine!', 'This is my full strength, now show me yours!'], ['Alles, was ich habe, steht vor deiner Tür.', 'Everything I have is at your door.'], ['Jetzt wird es ernst.', 'Now it gets serious.']],
    age: [['Für mein Volk bricht ein neues Zeitalter an.', 'A new age dawns for my people.'], ['Mit jedem Zeitalter werden wir stärker.', 'We grow stronger with every age.']],
    hall: [['Du hast meine Halle genommen, aber ich bin noch nicht fertig.', "You took my hall, but I'm not done yet."], ['Das tat weh, aber wir machen weiter.', 'That hurt, but we carry on.']],
    quit: [['Gut gekämpft, ich gebe mich geschlagen.', 'Well fought, I concede.'], ['Heute hast du besser geführt, ich gebe auf.', 'You led better today, I yield.']],
    win: [['Eine gute Partie, danke für den Kampf.', 'A good match, thank you for the battle.'], ['Der Sieg gehört uns, gut gekämpft!', 'Victory is ours, well fought!']],
  },
  { // Angriffslustig
    first: [['Deine Mauern sehen dünn aus, mal sehen, ob sie halten!', "Your walls look thin, let's see if they hold!"], ['Lange genug gewartet, jetzt komme ich!', "I've waited long enough, here I come!"], ['Schärf deine Klingen, wir stehen vor deiner Tür!', "Sharpen your blades, we're at your door!"]],
    big: [['Jede Klinge, die ich habe, marschiert auf dich zu!', 'Every blade I own is marching on you!'], ['Diesmal bringe ich alle mit!', "This time I'm bringing everyone!"], ['Hörst du die Trommeln, das sind wir alle!', 'Those drums you hear are all of us!']],
    age: [['Ein neues Zeitalter, und schärfere Schwerter dazu!', 'A new age, and sharper swords to go with it!'], ['Neue Zeit, größeres Heer, und du bist als Nächstes dran!', "New age, bigger army, and you're next!"]],
    hall: [['Dafür, dass du meine Halle verbrannt hast, wirst du bezahlen!', "You'll pay for burning my hall!"], ['Gut, dann kämpfe ich eben aus der Asche!', "Fine, I'll fight from the ashes!"]],
    quit: [['Genug, diese Runde geht an dich, aber ich komme wieder!', "Enough, this round is yours, but I'll be back!"], ['Meine Krieger sind am Ende, das Feld gehört dir.', 'My warriors are spent, the field is yours.']],
    win: [['Ha, gegen meinen Ansturm hält keiner stand!', 'Ha, nobody stands against my charge!'], ['So gewinnt man eine Schlacht!', "That's how a battle is won!"]],
  },
  { // Vorsichtig
    first: [['Ich habe dich lange genug beobachtet, jetzt handeln wir.', "I've watched you long enough, now we act."], ['Meine Späher kennen deine Wege, jetzt nutzen wir sie.', 'My scouts know your roads, and now we use them.'], ['Meine Geduld ist zu Ende, die Truppen sind unterwegs.', 'My patience is over, my troops are on their way.']],
    big: [['Alles, was ich aufgebaut habe, kommt jetzt auf einmal.', "Everything I've built up is coming at once."], ['Lange vorbereitet, jetzt marschiert mein ganzes Heer.', 'Long prepared, now my whole army marches.'], ['Langsam und gründlich gebaut, jetzt bekommst du es zu spüren.', "Built slow and steady, and now you'll feel it."]],
    age: [['Ein neues Zeitalter, und meine Mauern wachsen weiter.', 'A new age, and my walls grow taller still.'], ['Schritt für Schritt, und immer sicher voraus.', 'Step by step, and always safely ahead.']],
    hall: [['Meine Halle ist gefallen, ich hätte mehr Türme bauen sollen.', 'My hall has fallen, I should have built more towers.'], ['Ein Rückschlag, ich sammle mich hinter meinen Mauern.', 'A setback, I will regroup behind my walls.']],
    quit: [['Ich weiß, wann eine Stellung verloren ist, ich ziehe mich zurück.', 'I know when a position is lost, I withdraw.'], ['Es gibt nichts mehr zu verteidigen, ich gebe auf.', "There's nothing left to defend, I surrender."]],
    win: [['Sorgfältige Planung zahlt sich am Ende immer aus.', 'Careful planning always pays off in the end.'], ['Keine Eile, keine Fehler, und am Ende der Sieg.', 'No hurry, no mistakes, and victory in the end.']],
  },
  { // Händlerin
    first: [['Die Geschäfte laufen schlecht, mal sehen, was deine Lager hergeben.', "Business is slow, let's see what your storehouses hold."], ['Betrachte das als feindliche Übernahme.', 'Consider this a hostile takeover.'], ['Ich komme, um einzutreiben, was du mir schuldest.', "I've come to collect what you owe me."]],
    big: [['Ich habe gutes Gold für dieses Heer bezahlt, jetzt soll es sich lohnen.', 'I paid good gold for this army, now it earns its keep.'], ['Jede Münze, die ich verdient habe, marschiert auf dich zu.', "Every coin I've made is marching your way."], ['Große Anlage, großer Ertrag, jetzt geht es los.', 'Big investment, big returns, here it comes.']],
    age: [['Ein neues Zeitalter heißt neue Märkte und neue Gewinne.', 'A new age means new markets and new profits.'], ['Die Preise steigen, und ich mit ihnen.', 'Prices are rising, and so am I.']],
    hall: [['Meine Halle, weißt du, was die gekostet hat?', 'My hall, do you know what that cost?'], ['Die Halle war nicht versichert!', 'That hall was not insured!']],
    quit: [['Schlechtes Geschäft, ich schließe den Laden.', "Bad deal, I'm closing the shop."], ['Die Bücher lügen nicht, ich steige aus.', "The books don't lie, I'm out."]],
    win: [['Es war mir ein Vergnügen, mit dir Geschäfte zu machen.', 'A pleasure doing business with you.'], ['Am Ende gewinnt immer das Gold.', 'In the end, gold always wins.']],
  },
  { // Baumeister
    first: [['Meine Werkstätten sind fertig, mal sehen, woraus deine gemacht sind.', "My workshops are done, let's see what yours are made of."], ['Ich habe genug gebaut, jetzt prüfe ich deine Gebäude.', "I've built enough, now I'll test your buildings."], ['Mein Fundament steht, jetzt komme ich zu deinem.', "My foundations are laid, now I'm coming for yours."]],
    big: [['Mit Sorgfalt gebaut, mit Wucht geschickt, jetzt kommt es!', 'Built with care, sent with force, here it comes!'], ['Mein bestes Werk bisher ist ein ganzes Heer.', 'My finest work yet is a whole army.'], ['Jeder Hammer in meinem Reich hat an diesem Heer gearbeitet.', 'Every hammer in my realm worked on this army.']],
    age: [['Wieder ein Großes Werk vollendet, bewundere es, solange du kannst.', 'Another great work completed, admire it while you can.'], ['Ein neues Zeitalter, Stein für Stein errichtet.', 'A new age, raised stone by stone.']],
    hall: [['Meine schöne Halle, ich baue sie wieder auf, noch besser!', "My beautiful hall, I'll rebuild it even better!"], ['Stein lässt sich wieder aufbauen, du wirst sehen.', "Stone can be rebuilt, you'll see."]],
    quit: [['Mein Gerüst ist eingestürzt, ich lege das Werkzeug nieder.', 'My scaffolding has fallen, I lay down my tools.'], ['Auf Trümmern kann ich nicht bauen, du hast gewonnen.', "I can't build on ruins, you win."]],
    win: [['Für die Ewigkeit gebaut, anders als dein Reich.', 'Built to last, unlike your realm.'], ['Starke Fundamente gewinnen Kriege.', 'Strong foundations win wars.']],
  },
];
export const SAY_KEYS = ['first', 'big', 'age', 'hall', 'quit', 'win'];
// Welcher Satz kommt: aus Kartennummer, Takt, Spieler und Anlass, also auf allen Rechnern derselbe (Netzspiel). Gewählt wird bei jedem Anlass einer KI, auch wenn dieser Rechner ihn
// nicht zeigt (gilt einem anderen, oder die 90 s sind noch nicht um): so bleibt das Gedächtnis m (je Welt, Spieler und Anlass der zuletzt gewählte Satz) überall gleich, und derselbe Satz kommt nie zweimal hintereinander.
// Anlässe aus W.ev: taunt (ai.js), age (sim.js), over → win für die erste lebende KI im Siegerteam. → [[spieler, anlass, nr, ereignis], …]
export function sayPicks(W, m) {
  const o = [], s = W.cfg.seed | 0; for (const e of W.ev) { const k = e[0], what = k === 'taunt' ? e[2] : k === 'age' ? 'age' : k === 'over' ? 'win' : ''; if (!what) continue;
    const p = k === 'over' ? W.P.find(q => q.ai >= 0 && q.team === e[1] && q.alive)?.i ?? -1 : e[1], Q = W.P[p], L = Q && Q.ai >= 0 && SAYS[traitOk(Q.trait) ? Q.trait : 0][what]; if (!L?.length) continue;
    const j = p * 8 + SAY_KEYS.indexOf(what), n = L.length; let i = Math.floor(hash(W.t, j, s) * n); if (n > 1 && i === m[j]) i = (i + 1 + Math.floor(hash(W.t, j, s + 7919) * (n - 1))) % n; m[j] = i; o.push([p, what, i, e]); }
  return o;
}
