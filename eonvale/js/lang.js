// Texte Deutsch/Englisch. Neue Texte immer in beiden Sprachen: [de, en]. Werte in {klammern}.
const D = {
  // Start
  'title.sub': ['Ein Tal, drei Zeitalter. Allein oder mit Freunden.', 'One valley, three ages. Alone or with friends.'],
  'menu.name': ['Dein Name', 'Your name'], 'menu.role': ['Deine Aufgabe', 'Your job'], 'menu.color': ['Deine Farbe', 'Your colour'],
  'menu.new': ['Neues Tal gründen', 'Found a new valley'], 'menu.continue': ['Weiterspielen', 'Continue'], 'menu.mine': ['Deine Täler', 'Your valleys'],
  'menu.join': ['Beitreten', 'Join'], 'menu.code': ['Code vom Freund', 'Friend’s code'], 'menu.codeBad': ['Der Code hat 5 Zeichen.', 'The code has 5 characters.'],
  'menu.del': ['Tal löschen', 'Delete valley'], 'menu.delQ': ['Wirklich löschen?', 'Really delete?'], 'menu.invited': ['Einladung ins Tal {code}', 'Invitation to valley {code}'],
  'menu.valley': ['Tal {code}', 'Valley {code}'], 'menu.loading': ['Das Tal erwacht …', 'The valley awakens …'],
  // Netz
  'net.joining': ['Verbinde mit dem Tal …', 'Connecting to the valley …'], 'net.sleeping': ['Gerade ist niemand im Tal {code}. Sobald ein Freund es öffnet, bist du automatisch dabei.', 'Nobody is in valley {code} right now. As soon as a friend opens it, you will join automatically.'],
  'net.cancel': ['Abbrechen', 'Cancel'], 'net.fail': ['Keine Verbindung möglich. Prüfe das Internet und versuch es noch einmal.', 'Could not connect. Check your internet and try again.'],
  'net.full': ['Das Tal ist voll (höchstens 6).', 'The valley is full (6 at most).'], 'net.version': ['Ihr habt verschiedene Spielversionen. Ladet beide die Seite neu.', 'You have different game versions. Both reload the page.'],
  'net.open': ['Für Freunde geöffnet', 'Open to friends'], 'net.opening': ['Öffne das Tal …', 'Opening the valley …'], 'net.takeover': ['Verbindung wechselt …', 'Handing over …'], 'net.youHost': ['Du führst das Tal jetzt weiter.', 'You are now hosting the valley.'],
  'net.lost': ['Verbindung verloren. Versuche es weiter …', 'Connection lost. Still trying …'], 'net.newer': ['Neuerer Stand von {who} übernommen.', 'Loaded a newer save from {who}.'],
  'inv.title': ['Freunde einladen', 'Invite friends'], 'inv.text': ['Schick diesen Link. Ein Konto braucht niemand.', 'Send this link. Nobody needs an account.'], 'inv.copy': ['Link kopieren', 'Copy link'], 'inv.copied': ['Kopiert', 'Copied'],
  'inv.open': ['Tal für Freunde öffnen', 'Open valley to friends'], 'inv.code': ['Code', 'Code'],
  'inv.how': ['Ihr spielt direkt von Browser zu Browser. Jeder behält eine Kopie des Tals und kann es später weiterführen.', 'You play directly from browser to browser. Everyone keeps a copy of the valley and can carry it on later.'],
  'inv.service': ['Für den Verbindungsaufbau dient der öffentliche Dienst PeerJS. Dabei sehen Mitspieler technisch bedingt deine IP-Adresse.', 'The public PeerJS service sets up the connection. For technical reasons fellow players can see your IP address.'],
  // Zeitalter
  'age.0': ['Steinzeit', 'Stone Age'], 'age.1': ['Antike', 'Antiquity'], 'age.2': ['Mittelalter', 'Middle Ages'], 'age.3': ['Industriezeit', 'Industrial Age'],
  'age.in.1': ['Deine Leute arbeiten jetzt selbst. Verteile sie auf Felder, Wald, Steinbruch und Schule.', 'Your people now work on their own. Assign them to fields, forest, quarry and school.'],
  'age.in.2': ['Korn wird zu Mehl, Mehl zu Brot. Nur wer Brot hat, zieht noch neue Leute an.', 'Grain becomes flour, flour becomes bread. Only bread attracts new people now.'],
  'age.in.0': ['Sammle von Hand, halte das Feuer am Brennen und errichte den Steinkreis.', 'Gather by hand, keep the fire burning and raise the stone circle.'],
  // Rohstoffe
  'r.food': ['Nahrung', 'Food'], 'r.grain': ['Korn', 'Grain'], 'r.wood': ['Holz', 'Wood'], 'r.stone': ['Stein', 'Stone'], 'r.know': ['Wissen', 'Knowledge'], 'r.flour': ['Mehl', 'Flour'], 'r.bread': ['Brot', 'Bread'], 'r.ore': ['Erz', 'Ore'], 'r.tools': ['Werkzeug', 'Tools'],
  'pop': ['Leute', 'People'], 'fire': ['Lagerfeuer', 'Campfire'],
  // Gebäude je Zeitalter
  'b.home.0': ['Fellhütte', 'Hide hut'], 'b.home.1': ['Lehmhaus', 'Clay house'], 'b.home.2': ['Fachwerkhaus', 'Timbered house'],
  'b.food.0': ['Trockengestell', 'Drying rack'], 'b.food.1': ['Feld', 'Field'], 'b.food.2': ['Kornacker', 'Grain field'],
  'b.wood.0': ['Holzstapel', 'Wood pile'], 'b.wood.1': ['Holzlager', 'Lumber camp'], 'b.wood.2': ['Sägewerk', 'Sawmill'],
  'b.stone.0': ['Steingrube', 'Stone pit'], 'b.stone.1': ['Steinbruch', 'Quarry'], 'b.stone.2': ['Steinmetzhof', 'Stonemason’s yard'],
  'b.know.1': ['Schule', 'School'], 'b.know.2': ['Kloster', 'Monastery'],
  'b.mill.2': ['Windmühle', 'Windmill'], 'b.bakery.2': ['Bäckerei', 'Bakery'], 'b.mine.2': ['Erzmine', 'Ore mine'], 'b.smith.2': ['Schmiede', 'Smithy'],
  'bi.home': ['Platz für {n} Leute mehr', 'Room for {n} more people'], 'bi.passive': ['Bringt von selbst etwas {r}', 'Slowly brings {r} by itself'], 'bi.slots': ['{n} Arbeitsplätze: {r}', '{n} workplaces: {r}'],
  'bi.mill': ['{n} Arbeitsplätze: Korn → Mehl', '{n} workplaces: grain → flour'], 'bi.bakery': ['{n} Arbeitsplätze: Mehl → Brot', '{n} workplaces: flour → bread'], 'bi.smith': ['{n} Arbeitsplätze: Erz + Holz → Werkzeug', '{n} workplaces: ore + wood → tools'],
  // Bauwerke
  'm.circle': ['Steinkreis', 'Stone circle'], 'm.temple': ['Tempel', 'Temple'], 'm.great': ['Großes Bauwerk', 'Great work'], 'm.great.trade': ['Markthalle', 'Market hall'], 'm.great.lore': ['Kathedrale', 'Cathedral'], 'm.great.war': ['Burg', 'Castle'],
  'm.stage': ['Bauabschnitt {a} von {b}', 'Stage {a} of {b}'], 'm.pay': ['Material liefern', 'Deliver materials'], 'm.work': ['Anpacken', 'Lend a hand'], 'm.done': ['Fertig', 'Finished'],
  'm.hint': ['Tippt zusammen auf die Baustelle. Gemeinsam geht es schneller.', 'Tap the building site together. Teamwork is faster.'],
  // Wissen
  't.handaxe': ['Faustkeil', 'Hand axe'], 'ti.handaxe': ['Handarbeit bringt doppelt so viel', 'Work by hand yields twice as much'], 't.spear': ['Speere', 'Spears'], 'ti.spear': ['Nahrung +40 %, von Hand noch mehr', 'Food +40%, even more by hand'],
  't.embers': ['Glut bewahren', 'Keeping embers'], 'ti.embers': ['Das Feuer brennt doppelt so lange', 'The fire burns twice as long'], 't.speech': ['Sprache', 'Speech'], 'ti.speech': ['Wissen +50 %', 'Knowledge +50%'],
  't.farming': ['Ackerbau', 'Farming'], 'ti.farming': ['Öffnet den Weg in die Antike', 'Opens the way to Antiquity'], 't.plough': ['Pflug', 'Plough'], 'ti.plough': ['Felder +50 %', 'Fields +50%'],
  't.bronze': ['Bronze', 'Bronze'], 'ti.bronze': ['Holz und Stein +40 %', 'Wood and stone +40%'], 't.writing': ['Schrift', 'Writing'], 'ti.writing': ['Wissen +50 %', 'Knowledge +50%'],
  't.coins': ['Münzen', 'Coins'], 'ti.coins': ['Rohstoffe tauschen', 'Trade resources'], 't.masonry': ['Baukunst', 'Masonry'], 'ti.masonry': ['Öffnet den Weg ins Mittelalter, Anpacken +50 %', 'Opens the way to the Middle Ages, building +50%'],
  't.rotation': ['Dreifelderwirtschaft', 'Crop rotation'], 'ti.rotation': ['Korn +50 %', 'Grain +50%'], 't.wheel': ['Wasserrad', 'Water wheel'], 'ti.wheel': ['Mühlen und Schmieden +60 %', 'Mills and smithies +60%'],
  't.guilds': ['Zünfte', 'Guilds'], 'ti.guilds': ['Alle Handwerke +30 %', 'All crafts +30%'], 't.print': ['Buchdruck', 'Printing'], 'ti.print': ['Wissen +80 %', 'Knowledge +80%'], 't.steam': ['Dampfkraft', 'Steam power'], 'ti.steam': ['Öffnet den Weg in die Industriezeit', 'Opens the way to the Industrial Age'],
  // Aufgaben der Spieler
  'role.harvest': ['Ernte', 'Harvest'], 'role.craft': ['Handwerk', 'Craft'], 'role.wisdom': ['Wissen', 'Wisdom'], 'role.spirit': ['Gemeinschaft', 'Community'],
  'ri.harvest': ['Nahrung, Mehl und Brot: von Hand doppelt, sonst +15 %', 'Food, flour and bread: double by hand, +15% otherwise'], 'ri.craft': ['Holz, Stein, Erz und Bauwerke: von Hand doppelt, sonst +15 %', 'Wood, stone, ore and great works: double by hand, +15% otherwise'],
  'ri.wisdom': ['Wissen: von Hand doppelt, sonst +15 %', 'Knowledge: double by hand, +15% otherwise'], 'ri.spirit': ['Feuer, Feste und Besucher: stärker und länger', 'Fire, feasts and visitors: stronger and longer'],
  // Handeln
  'a.food.0': ['Beeren', 'Berries'], 'a.food.1': ['Ernten', 'Harvest'], 'a.food.2': ['Korn', 'Grain'], 'a.wood': ['Holz', 'Wood'], 'a.stone': ['Stein', 'Stone'], 'a.know.0': ['Erzählen', 'Tell stories'], 'a.know.1': ['Lehren', 'Teach'], 'a.know.2': ['Schreiben', 'Write'],
  'a.fire': ['Holz nachlegen', 'Feed the fire'], 'a.fest': ['Fest feiern', 'Hold a feast'], 'a.dance': ['Mittanzen', 'Join the dance'], 'a.festOn': ['Fest: alles doppelt', 'Feast: double output'], 'a.build': ['Anpacken', 'Build'],
  'p.trade': ['Karawane', 'Caravan'], 'p.lore': ['Geistesblitz', 'Bright idea'], 'p.war': ['Raubzug', 'Raid'], 'pi.trade': ['Bringt viel vom knappsten Rohstoff', 'Brings plenty of your scarcest resource'], 'pi.lore': ['Sofort viel Wissen', 'A burst of knowledge'], 'pi.war': ['30 Sekunden weniger Arbeit, dann Beute', '30 seconds of less work, then loot'],
  // Panel
  'tab.build': ['Bauen', 'Build'], 'tab.know': ['Wissen', 'Knowledge'], 'tab.people': ['Leute', 'People'], 'tab.friends': ['Freunde', 'Friends'],
  'goal.title': ['Weg in die nächste Zeit', 'Way to the next age'], 'goal.mon': ['{m} bauen', 'Build the {m}'], 'goal.pop': ['{n} Leute', '{n} people'], 'goal.tech': ['{t} erforschen', 'Research {t}'],
  'goal.leap': ['Sprung in die {age}', 'Leap to {age}'], 'goal.leap.2': ['Sprung ins Mittelalter', 'Leap to the Middle Ages'],
  'people.auto': ['Automatisch verteilen', 'Assign automatically'], 'people.autoOn': ['Wird automatisch verteilt', 'Assigned automatically'], 'people.free': ['{n} ohne Arbeit', '{n} without work'], 'people.grow': ['Nächster Zuzug kostet {c}', 'Next arrival costs {c}'], 'people.full': ['Kein Platz mehr: baue {b}', 'No room left: build {b}'],
  'people.chain': ['Produktionskette', 'Production chain'], 'people.slow': ['wartet auf {r}', 'waiting for {r}'], 'people.later': ['Ab der Antike arbeiten deine Leute selbstständig und du teilst sie hier ein.', 'From Antiquity on your people work on their own and you assign them here.'],
  'trade.title': ['Tauschen', 'Trade'], 'trade.rate': ['{a} gegen 1', '{a} for 1'], 'trade.do': ['Viertel des Vorrats tauschen', 'Trade a quarter of the stock'], 'trade.from': ['Gib', 'Give'], 'trade.to': ['Erhalte', 'Get'],
  'fr.calls': ['Zurufen', 'Call out'], 'fr.log': ['Was geschah', 'What happened'], 'fr.you': ['du', 'you'], 'fr.host': ['führt das Tal', 'hosting'], 'fr.off': ['zuletzt {t}', 'last seen {t}'], 'fr.alone': ['Noch bist du allein im Tal.', 'You are alone in the valley so far.'],
  'call.food': ['Wir brauchen Nahrung!', 'We need food!'], 'call.wood': ['Wir brauchen Holz!', 'We need wood!'], 'call.stone': ['Wir brauchen Stein!', 'We need stone!'], 'call.monument': ['Alle zur Baustelle!', 'Everyone to the building site!'], 'call.thanks': ['Danke!', 'Thank you!'], 'call.brb': ['Bin gleich zurück', 'Be right back'],
  'together': ['Gemeinsam ×{m}', 'Together ×{m}'], 'max': ['voll ausgebaut', 'fully built'], 'known': ['Bekannt', 'Known'],
  // Wahl
  'v.path': ['Welchen Weg geht euer Tal?', 'Which way will your valley go?'], 'v.path1': ['Welchen Weg geht dein Tal?', 'Which way will your valley go?'], 'v.heir': ['Welches Erbstück nehmt ihr mit?', 'Which heirloom will you take along?'], 'v.heir1': ['Welches Erbstück nimmst du mit?', 'Which heirloom will you take along?'], 'v.wait': ['Warte auf die anderen … {n} s', 'Waiting for the others … {n}s'], 'v.rule': ['Die Mehrheit entscheidet, bei Gleichstand das Los.', 'The majority decides, ties are drawn by lot.'],
  'w.trade': ['Handel', 'Trade'], 'w.lore': ['Wissen', 'Lore'], 'w.war': ['Krieg', 'War'], 'wi.trade': ['Gebäude 15 % billiger, bessere Tauschkurse. Neu: Karawane', 'Buildings 15% cheaper, better trade rates. New: caravan'], 'wi.lore': ['Wissen +40 %, Forschung 20 % billiger. Neu: Geistesblitz', 'Knowledge +40%, research 20% cheaper. New: bright idea'], 'wi.war': ['Handarbeit +50 %. Neu: Raubzug mit Beute', 'Work by hand +50%. New: raid for loot'],
  'h.flint': ['Alter Feuerstein', 'Old flint'], 'h.coin': ['Goldene Münze', 'Golden coin'], 'h.book': ['Buch der Ahnen', 'Book of ancestors'], 'hi.flint': ['Handarbeit +50 %', 'Work by hand +50%'], 'hi.coin': ['Tauschen von Anfang an', 'Trade right from the start'], 'hi.book': ['Ihr kennt schon Faustkeil und Sprache', 'Hand axe and speech already known'], 'hi.all': ['Dazu alles +12 %', 'Plus +12% to everything'],
  // Ende
  'end.title': ['Am Horizont steigt Rauch auf', 'Smoke rises on the horizon'], 'end.text': ['Die Industriezeit beginnt. Hier endet dieser Prototyp, aber euer Tal hat eine Geschichte:', 'The Industrial Age begins. This prototype ends here, but your valley has a story:'],
  'end.again': ['Neues Tal mit Erbstück', 'New valley with an heirloom'], 'end.time': ['Spielzeit', 'Time played'], 'end.pop': ['Leute', 'People'], 'end.hits': ['{n} Handgriffe', '{n} strokes'], 'end.built': ['{n} Bauten', '{n} buildings'],
  'n.trade.trade': ['Stadt der Kaufleute', 'City of merchants'], 'n.lore.lore': ['Stadt der Gelehrten', 'City of scholars'], 'n.war.war': ['Festung im Tal', 'Fortress of the valley'], 'n.lore.trade': ['Hafen der Entdecker', 'Haven of explorers'], 'n.trade.war': ['Stolze Zollburg', 'Proud toll castle'], 'n.lore.war': ['Orden der Baumeister', 'Order of master builders'],
  // Besucher
  'ev.mammoth': ['Ein Mammut!', 'A mammoth!'], 'ev.caravan': ['Eine Händlerkarawane!', 'A merchant caravan!'], 'ev.fair': ['Der Jahrmarkt kommt!', 'The fair is coming!'], 'ev.tap': ['Schnell antippen!', 'Tap it quickly!'],
  // Chronik
  'l.join': ['{who} ist da', '{who} is here'], 'l.part': ['{who} ist gegangen', '{who} left'], 'l.build': ['{who} baut: {a}', '{who} builds: {a}'], 'l.tech': ['{who} entdeckt {a}', '{who} discovers {a}'], 'l.pay': ['{who} liefert Material: {a}', '{who} delivers materials: {a}'], 'l.stage': ['{a}: Abschnitt geschafft', '{a}: stage complete'], 'l.monument': ['{a} ist vollendet', '{a} is complete'],
  'l.fest': ['{who} lädt zum Fest', '{who} calls a feast'], 'l.dance': ['{who} tanzt mit', '{who} joins the dance'], 'l.raid': ['{who} führt einen Raubzug an', '{who} leads a raid'], 'l.raidBack': ['Der Raubzug ist zurück: +{v}', 'The raid is back: +{v}'], 'l.idea': ['{who} hat einen Geistesblitz: +{v}', '{who} has a bright idea: +{v}'], 'l.caravanBack': ['{who} schickt eine Karawane: +{v} {a}', '{who} sends a caravan: +{v} {a}'],
  'l.ev': ['{a}', '{a}'], 'l.evGone': ['Weitergezogen, ohne Beute', 'Moved on, no bounty'], 'l.evWin': ['Geschafft: +{v} Vorräte', 'Success: +{v} supplies'], 'l.leap': ['Neue Zeit, Weg: {a}', 'New age, way: {a}'], 'l.newValley': ['Neues Tal mit {a}', 'New valley with {a}'], 'l.over': ['Die Industriezeit beginnt', 'The Industrial Age begins'],
  // Rückkehr
  'back.title': ['Willkommen zurück', 'Welcome back'], 'back.text': ['Während {t} Ruhe im Tal hat sich angesammelt:', 'During {t} of quiet the valley gathered:'], 'back.pop': ['{n} neue Leute', '{n} new people'], 'back.news': ['Seit deinem letzten Besuch', 'Since your last visit'], 'back.ok': ['Ans Werk', 'Let’s go'],
  // Allgemein
  'set.sound': ['Ton', 'Sound'], 'set.on': ['an', 'on'], 'set.off': ['aus', 'off'], 'set.menu': ['Zum Startbild', 'Main menu'], 'set.hub': ['Alle Spiele', 'All games'], 'zoom.in': ['Näher', 'Zoom in'], 'zoom.out': ['Weiter weg', 'Zoom out'], 'hour': ['{n} Std.', '{n} h'], 'min': ['{n} Min.', '{n} min'], 'ago': ['vor {t}', '{t} ago'], 'gpu': ['Dein Browser zeigt kein 3D (WebGL ist aus).', 'Your browser cannot show 3D (WebGL is off).'], 'close': ['Schließen', 'Close'],
};
export const KEYS = Object.keys(D), RAW = D;
let L = 0;
export const getLang = () => (L ? 'en' : 'de');
export function setLang(l) { L = l === 'en' ? 1 : 0; if (typeof document !== 'undefined') document.documentElement.lang = getLang(); }
export function t(k, v) { const e = D[k]; if (!e) return k; let s = e[L]; if (v) for (const x in v) s = s.replaceAll('{' + x + '}', v[x]); return s; }
export const has = k => k in D;
// Kurze Zahlen: 950 · 1.250 · 12,4k
export function num(v, dec = 0) {
  const loc = L ? 'en' : 'de'; if (v < 10 && dec) return v.toLocaleString(loc, { maximumFractionDigits: dec });
  if (v < 1e4) return Math.floor(v).toLocaleString(loc); if (v < 1e6) return (v / 1e3).toLocaleString(loc, { maximumFractionDigits: v < 1e5 ? 1 : 0 }) + 'k'; return (v / 1e6).toLocaleString(loc, { maximumFractionDigits: 2 }) + 'M';
}
export const dur = s => (s >= 5400 ? t('hour', { n: Math.round(s / 3600) }) : t('min', { n: Math.max(1, Math.round(s / 60)) }));
export const resName = (r, age) => t(r === 'food' && age === 2 ? 'r.grain' : 'r.' + r);
