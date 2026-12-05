# Imperium, Macht & Schutz, Luxus (Leon 04.12.2026)

Wofür das viele Geld? Für ein eigenes Imperium im Hafenviertel, für Leute mit Einfluss und Schutz und für Luxus, den man zeigen kann.

Logik `js/empire.js` (`app.empire`, Aktionen `app.empAct(n, id, v)`, Koop-Gast per RPC `empAct`), Daten `js/data.js` (`EMP_*`, `LUX_*`, `SLOT`),
Texte `js/i18n_empire.js`. Zustand `eco.S.emp` (Spielstand, Koop-Spiegel; alte Spielstände bekommen einen leeren Zustand).
Test: `node crate/tools/empire-test.mjs` → `EMPIRE OK`.

## Laptop-Reiter „Imperium“ (Krone)
Stadtkarte des Hafenviertels (Hafen, Gewerbegebiet, Altstadt, Zentrum) mit 10 Geschäften; Punkt anklicken → Karte rechts.
Oben: Einnahmen je Spieltag, Kosten (Kontakte + Wachleute) je Spieltag, Zahl der Geschäfte, Revierkämpfe gewonnen : verloren.

## Geschäfte (`EMP_PROPS`)
Einnahmen laufen ständig (je Spieltag = 1200 s Spielzeit), gebucht alle 30 s als „Imperium“. Ausbau 1–3: je Stufe +40 % Einnahmen (Kosten ×0,5/×1/×2 des Kaufpreises).

| Geschäft | Viertel | Preis | Stufe | $/Tag | Vorteil |
|---|---|---|---|---|---|
| Hafenkiosk | Hafen | 8 000 | 2 | 900 | – |
| Waschsalon | Altstadt | 22 000 | 3 | 2 000 | Hitze sinkt 35 % schneller |
| Autowerkstatt | Gewerbe | 35 000 | 3 | 2 600 | Lkw-Touren 12 % kürzer |
| Bar | Altstadt | 55 000 | 4 | 4 200 | +20 % Ladenkunden |
| Schützenverein | Gewerbe | 70 000 | 5 | 4 800 | Aufträge +6 % |
| Hafenlager 7 | Hafen | 95 000 | 5 | 5 200 | Großhandel −8 % |
| Nachtclub | Zentrum | 160 000 | 6 | 11 000 | +12 % Ruf je Auftrag |
| Spedition | Hafen | 240 000 | 7 | 14 000 | Großabnehmer +10 % |
| Kasino | Zentrum | 420 000 | 8 | 26 000 | – |
| Containerterminal | Hafen | 800 000 | 9 | 42 000 | Lieferungen 30 % schneller, Großabnehmer +10 % |

Vorteile wirken über `eco.perk(name)` (economy.js `_pk`): `delivery`, `trip`, `buy`, `customers`, `heatGain`, `heatDecay`, `raidP`, `fine`, `contract`, `xp`, `buyer`, `rent`.
Mehrere Quellen multiplizieren sich. Beschädigte Geschäfte bringen weder Einnahmen noch Vorteil.

## Rivalen – Don Waschbär (`EMP_RIVAL`)
Ab 2 Geschäften (oder 1 Geschäft ab Stufe 4) alle 25–45 min ein Angriff auf ein zufälliges eigenes Geschäft, **120 s Vorwarnung** (Meldung, rotes „!“ am Reiter).
- **Schutzgeld** (15 % des Kaufpreises): Angriff abgewendet.
- **Wachtrupp** (2 500 $ + 3 % des Kaufpreises): halbiert die Verlustgefahr.
- **Schutz** 0–3 (dauerhaft, 12/25/45 % des Kaufpreises): Verlustgefahr 70 / 40 / 18 / 5 %.
Verloren → Geschäft beschädigt, geschlossen bis zur Reparatur (25 % des Kaufpreises). Gewonnen → +60 Ruf.

## Macht – Kontakte (`EMP_CONTACTS`)
Abo je Spieltag; erster Tag beim Abschluss, dann zu Tagesbeginn. Fehlt das Geld, springt der Kontakt ab.

| Kontakt | Stufe | $/Tag | Wirkung |
|---|---|---|---|
| Hafenmeister | 3 | 2 500 | Bestellungen 40 % schneller |
| Polizeichef | 4 | 4 500 | Hitze ×0,7, Razzien ×0,4 |
| Richter | 5 | 3 500 | Bußgeld ×0,2 |
| Bürgermeister | 6 | 6 500 | Miete und Strom ×0,6 |

## Schutz – Sicherheitsdienst (`EMP_GUARDS`)
Braucht den Ausbau **Wachhaus** (Sicherheit, 15 000 $, Stufe 4). Bis 3 Wachleute: Einstellen 6 000 $, Lohn 1 800 $ je Spieltag.
Einbruchchance ×1 / 0,7 / 0,45 / 0,25 (`burglars.chance()` fragt `empire.guardF()`). Lohn nicht bezahlt → alle kündigen.
Als Figuren unterwegs (Phase 3, `js/guards.js`, siehe unten).

## Luxus
Neue Ausbau-Kategorie **Luxus**:
- **Grundstück Süd** (60 000 $, Stufe 4): Die Gasse hinter den Hallen wird Privatgelände, Tor vom Hof, Pflaster, Zaun, Licht. Kulisse dahinter rückt nach Süden.
- **Garage** (45 000 $, Stufe 5): 3 Stellplätze. Autos im Imperium (Vantage GT 85 000, Bulldog 770 110 000, Atlas Prestige 140 000, Stiletto X 450 000); Verkauf zu 60 %.
- **Chef-Lounge** (120 000 $, Stufe 6): Bar, Billard, Spielautomat, Sofa mit Fernseher, Trophäenwand mit vergoldeten Waffen (`LUX_TROPHIES`).
- **Spielautomat** (`SLOT`): Einsatz 100 / 1 000 / 10 000, drei Walzen; Auszahlung im Mittel ~70 %.

## Phasen
1. Logik, Reiter, Texte, Test (fertig).
2. Blender-Modelle in voller Detailstufe (Grundstück Süd, Garage, Lounge mit Einrichtung, Wachhaus, 4 Autos, goldene Waffen) – erst Vorschaubilder an Leon, dann Einbau.
   Bauskript `blender/b_estate.py` → `assets/estate.glb` mit Wurzeln `estate_base` (immer), `estate_old` (bis `lot_south`), `estate_lot`, `estate_garage`, `estate_lounge`, `estate_guard` (Prop `upgrade`/`until`).
   Bewegliche Teile: `lot_gate` (Schiebetor), `gdoor_0..2` (Sektionaltore), `ldoor_l/r` (Glastüren), `slot_reel_0..2` + `slot_lever`. Marken: `car_0..2`, `troph_<waffe>`, `m_tv`, `m_slot_*`, `spot_guard_post`, `light_*`.
   Umbau `hall.glb` dafür (b_hall.py): Kulissenblock nach Süden (y −54…−38), Kestrel-Halle auf x 18…39 kürzen, Bäume im Grundstück weg,
   Hofzaun sw mit Lücke y −18,4…−13,2; vor dem Tor im Hof frei räumen: Fässer (17,4/−17,6), Flutlichtmast 3 (17,3/−16,4) nach (17,3/−19,6), Busch (17,0/−16,5), Kübelbaum (17,75/−13,4), Schuttcontainer (23,6/−17,6) nach (25,5/−18,9).
   Einbau im Spiel (fertig): `js/estate.js` (`app.estate`), Texte `js/i18n_estate.js`, Test `node crate/tools/estate-test.mjs` → `ESTATE OK`.
   - Gruppen je Ausbau sichtbar/unsichtbar samt Kollision und Lichtern (innen Punktlichter über lightpool, außen Außenlampen von light.js nachts); reine Funktion von `eco.has` → stimmt nach Kauf, Laden, im Koop.
   - Schiebetor `lot_gate`: vor `lot_south` zu und abgeschlossen (Hinweis „Abgeschlossen – Grundstück Süd kaufen“ am Tor bzw. an der Verschalung davor, E rüttelt), danach automatisch bei Spieler/Mitspieler/Auto (`addOpener`, `app.cars.positions()`), Kollision fährt mit.
   - Sektionaltore `gdoor_*` (Deckenlauf: Unterkante fährt senkrecht in der Torebene hoch, Oberkante gleitet waagrecht unter der Decke nach innen, offen waagrecht in Torhöhe, Kollider fährt mit; Durchfahrt ≥ 2,2 m) und Glastüren `ldoor_*`: Automatik bei Nähe. Hallentür `door_lot` (hall.glb, `lock_until`): `halldoor.js` führt jetzt alle `door_*`-Teile, abgeschlossen bis zum Kauf.
   - Spielautomat an `m_slot_0`: T = Einsatz 100 / 1 000 / 10 000, E = Hebel → `empAct('slot')` (Koop-Gast per RPC, läuft lokal), Walzen halten auf dem Ergebnis, Klänge `est_*`. `m_slot_1` = Deko.
   - Fernseher `m_tv`: Canvas „C&C Business News“ (Imperiums-Zahlen, Index, Eilmeldung aus dem Imperiums-Log, Börsenlaufband), E schaltet (kein Spielstand).
   - Trophäen: goldene Kopie (`#e6b843`, Metall) je gekaufter Waffe mittig in `troph_<waffe>`.
   - Kein neuer Spielstand-Teil (SAVE_VERSION unverändert). Hooks für Phase 3: `carSpot(i)` (Marken `car_0..2`), `guardPost()` (`spot_guard_post`).
3. Fahrbare Autos (Grundstück + Hof; Stellplätze über `estate.carSpot`, Tor öffnet über `estate.addOpener`), Wachleute als Figuren (`estate.guardPost`).
   Wachleute als Figuren (fertig, `js/guards.js`, `app.guards`, Test `node crate/tools/guards-test.mjs` → `GUARDS OK`):
   - Figuren `f_guard_0..2` in `people.glb` (b_people.py, `-- --guards` rendert nur deren Vorschau): dunkle Uniform, Plattenträger mit SECURITY vorn und hinten,
     Funkgerät mit Spiralkabel und Schultermikro, Dienstgürtel mit Holster und Taschenlampe, Kappe bzw. Barett, Stiefel; drei Körper/Hauttöne/Frisuren.
     Dreiecksgrenze für Wachleute 8 000 statt 6 000 (Weste, Holster, Funkgerät, Kappe; höchstens 3 gleichzeitig im Bild).
   - Je eingestelltem Wachmann (`empire.S.guards`, nur mit `guardhouse`) eine Figur; Anzahl folgt dem Zustand, kein Spielstand-Teil (SAVE_VERSION unverändert).
   - Tag (6–20 Uhr): Nr. 1 am Posten (`estate.guardPost()`), Nr. 2 am Hoftor, Nr. 3 im Nordhof bzw. mit Grundstück am Tor dorthin; schauen sich um.
   - Nacht: Streife über feste Punkte (Posten, Hof SW, Hoftor, Hof NO/N; mit `lot_south` zusätzlich Tor, Grundstück, Garage, Lounge), versetzt je Wachmann.
     Eigenes Laufraster (Hof + Grundstück, Hallen gesperrt) aus fester Kollision und gedockten Lkw; Neuaufbau bei Ausbauten, geparktem Schwarzmarkt-Wagen,
     Firmenschild; Lkw an-/abgedockt → nur die Buchten neu. Tore/Türen öffnen für Wachleute (`estate.addOpener`, `halldoor`), sie warten, bis sie offen sind.
     Fahrender Lkw/Stapler/Auto/Spieler direkt voraus → stehen bleiben (nie rückwärts), nach 2,5 s neuer Weg.
   - Einbruch: zu den Einbrechern (durch das aufgehebelte Rolltor bzw. die Hoftür, in der Halle über `staff.nav`), Sichtlinie (feste Welt + Lkw) → stehen,
     zielen, schießen mit `EMP_GUARDS` (dmg, rof, acc; Kopf ×1,5, Ziel in Bewegung ×0,75) über `burglars.ray/damage`; Mündungsfeuer, Leuchtspur, Knall; Koop über `defense.fxq`.
   - Einbrecher schießen zurück (`burglars._players()` enthält die Wachleute): Weste fängt 40 % ab, bei 0 von 100 LP geht der Wachmann verletzt in die Hocke
     und kämpft nicht mehr, nach dem Einbruch steht er wieder. Kein Tod (Wachleute sind Personal mit Lohn; ein Verlust bräuchte einen Spielstand-Teil).
   - E am Wachmann: Name (Brandt, Okafor, Rossi) und ein Satz je Lage (Tag, Nacht, Einbruch, verletzt), DE + EN. Koop: Figuren als Puppen (`coopsync.figs`), Gast spricht sie lokal an.
