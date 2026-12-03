# Crate & Caliber – Drogenlabor, Lager und Hinterhofladen

Leons Wunsch (01.12.2026): „ein extra Raum für ein Drogenlabor, verschiedene Drogen herstellen und verkaufen, ein kleiner Hinterhofladen,
wo man solche Sachen verkaufen kann, Drogen einlagern können.“ Verbindliche Planung für Modelle, Wirtschaft, Spielcode, Oberfläche.

**Spielregel für Inhalte:** Alle Substanzen und Zutaten sind ERFUNDEN (Fantasienamen, keine echten Drogen- oder Chemikaliennamen).
Herstellung ist ein abstrakter Spielablauf (Zutaten einlegen → Station bedienen/Minispiel → Qualität → abpacken), ohne echte Verfahren,
Mengen, Temperaturen oder Anleitungen. Kein Konsum, keine Gewalt-/Gore-Darstellung. Look wie der Rest (ASSETS.md).

## 1. Waren (data.js, Schlüssel wie bisher `t:id`)
| Schlüssel | Name | Art | Herkunft |
|---|---|---|---|
| `i:seeds` | Haze-Setzlinge (Schachtel) | Zutat | Großhandel „Schattenlieferant“ |
| `i:fert` | Nährlösung (Kanister) | Zutat | dto. |
| `i:reag_a` | Reagenz „Azur“ (Kanister blau) | Zutat | dto. |
| `i:reag_b` | Reagenz „Kobalt“ (Kanister grau) | Zutat | dto. |
| `i:cat` | Katalysator-Kapseln (Dose) | Zutat | dto. |
| `i:base` | Pressbasis (Sack weiß) | Zutat | dto. |
| `i:dye` | Farbstoff „Flamingo“ (Flasche) | Zutat | dto. |
| `i:bags` | Verpackung (Karton mit Tütchen/Döschen) | Zutat | dto. |
| `b:haze` | Haze-Ernte, getrocknet (Bündel) | Zwischenprodukt | Growbox → Trockengestell |
| `b:ice` | Blue Ice, Kristallblech | Zwischenprodukt | Reaktor |
| `b:pills` | Pink Panther, Pillenschale | Zwischenprodukt | Pillenpresse |
| `d:haze`, `d:haze_p` | Green Haze (praller Klarsichtbeutel mit Blüten) Standard / Prime | Ware | Packtisch |
| `d:ice`, `d:ice_p` | Blue Ice (Vakuum-Ziegel, durchsichtig, Klebeband) Standard / Prime | Ware | Packtisch |
| `d:pills`, `d:pills_p` | Pink Panther (Zipbeutel mit Pillen, Kopfkarte) Standard / Prime | Ware | Packtisch |
Prime = Minispiel-Qualität ≥ 80 %. 1 Zwischenprodukt + 1 Verpackung → 5 Einheiten Ware. Ware lagert in Regalen/Hochregalen wie alles andere (Etiketten, Bilder).

## 2. Labor-Stationen (Ausbauten, Kategorie `lab`)
| id | Kosten | Stufe | braucht | Station |
|---|---|---|---|---|
| `z_lab` | 20 000 | 5 | hall2 | Geheimer Laborraum (Zugang über Geheimtür hinter einem Regal/einer Lochwand) |
| `growbox1`, `growbox2` | 3 000 je | 5 | z_lab | Growbox (4 Pflanzen, 4 Wachstumsstufen über ~4 Spielminuten; Gießen/Düngen zur rechten Zeit = Qualität) |
| `dryrack` | 1 500 | 5 | z_lab | Trockengestell (Ernte → `b:haze` nach 60 s) |
| `reactor` | 12 000 | 5 | z_lab | Reaktor mit Abzug (Azur + Kobalt + Katalysator → Minispiel „Druck im grünen Bereich halten“ 30 s → `b:ice`) |
| `press` | 8 000 | 5 | z_lab | Pillenpresse (Pressbasis + Farbstoff → Takt-Minispiel → `b:pills`) |
| `packtable` | 2 000 | 5 | z_lab | Packtisch (Zwischenprodukt + Verpackung → 5 Einheiten) |
| `stash` | 6 000 | 5 | z_lab | Versteck (Bodenluke im Labor, Ware darin ist bei Razzien sicher) |

## 3. Hinterhofladen (Ausbauten, Kategorie `shop`)
| id | Kosten | Stufe | braucht | Wirkung |
|---|---|---|---|---|
| `shop` | 15 000 | 3 | – | Kleiner Laden im Hof: Verkaufsfenster/Theke zur Seitengasse, Regal hinter der Theke (Fächer = Verkaufsbestand), Kasse |
| `shop_neon` | 1 200 | 3 | shop | Leuchtschild → mehr Kundschaft |
| `shop_case` | 3 500 | 4 | shop | Vitrine (mehr Fächer, Waffen/Munition sichtbar) |
| `shop_cam` | 2 500 | 4 | shop | Kamera + Klingel: Hinweis, wenn Kundschaft wartet |
Verkauft werden Drogen-Ware, Pistolen, Maschinenpistolen und Munition. Kundschaft (NPC-Figuren) kommt aus der Gasse an das Fenster,
wünscht eine Ware (Sprechblase mit Warenbild + Menge), bezahlt, wenn sie bekommt, was sie will. Preis je Ware im Laptop einstellbar
(70–150 % des Grundpreises): höher = weniger Kundschaft, mehr Gewinn. Ankunftsrate hängt ab von Straßenruf, Uhrzeit (abends mehr),
Leuchtschild, Qualität. Personal `clerk` (Verkäufer, 3 500 + 40 $/min, Stufe 4, braucht shop) bedient selbst.

## 4. Hitze, Razzia, laufende Kosten
- `heat` 0–100: steigt mit Drogenverkäufen (Laden + Aufträge) und Laborbetrieb, sinkt langsam mit der Zeit.
- Ab 70: Warnung; ab 90: Razzia möglich (Polizeiwagen fährt vor, Beamte gehen durch): beschlagnahmt Drogen-Ware und Zwischenprodukte
  außerhalb des Verstecks + Bußgeld 10 % des Geldes. Gegenmittel: Bestechung im Laptop (Geld → heat −30), Ausbau `lawyer` (8 000, Stufe 5: Bußgeld halbiert).
- Laufende Kosten (gegen zu schnellen Reichtum): Miete je Spielstunde nach Hallengröße (Zonen, Halle 2), Strom für Automaten/Labor,
  Löhne wie bisher. Im Laptop sichtbar („Kosten pro Stunde“).
- Aufträge: neue Kunden (z. B. „Nachtclub Velvet“, „Biker-Club Iron Saints“) bestellen ab z_lab auch Drogen-Ware (gemischt mit Waffen möglich).

## 5. Modelle
- **lab.glb** (Wurzel `lab`, Welt-Koordinaten): Laborraum ca. 10 × 8 m als Anbau an einer freien Hallenseite (oder Raum in Halle 2),
  Zugang über Geheimtür (`lab.door`, Teil `door` – getarnt als Regal/Lochwand, schwenkt auf) aus der Halle; im Raum: Fliesen/Folie,
  Abzugshauben, Rohre, Lüftung, UV-/Grow-Licht, Kabel, Planen, Warnschilder (Fantasie-Gefahrstoffzeichen). Marken `spot_lab_door`,
  `spot_growbox_1..2`, `spot_dryrack`, `spot_reactor`, `spot_press`, `spot_packtable`, `spot_stash`, `spot_lab_rack_1..2` (Regale für Ware),
  Lichter `light_lab_*`, nav `nav_lab_*` (mit der Halle verbunden).
  Schleuse (Gang, Trennwand Gangseite, `hazmat_corner()` in b_lab.py): Garderobenleiste mit Doppelhaken, weißer Einweg-Overall und orangefarbener
  Chemikalienschutz-Overall (Kapuze mit Gummizug-Öffnung, Falten, Reißverschluss unter Abdeckleiste, angeklebte Nitrilhandschuhe, Etiketten,
  Flicken/Schmutz), Vollmaske am Haken + zweite Maske auf der Ablage darüber, 4 Gummistiefel (einer umgekippt), Handschuh-/Überschuh-Spender;
  alles in col-Quadern x XP1…+0,42 / y 2,10…3,45 bzw. Spender y 1,69…2,04. Möbel als eigene Wurzeln in **labkit.glb**:
  `p_growbox` (Zelt mit Lampe, Teile `plant_0..3` mit Ursprung am Topf; Wachstum macht das Spiel per Skalierung/Austausch der Stufen-Meshes `stage_0..3` je Pflanze),
  `p_dryrack`, `p_reactor` (Kessel, Teile `lid`, `gauge_needle`, `valve`; Marke m_in, m_out), `p_press` (Teil `ram` hebt/senkt, `lever`), `p_packtable` (Waage, Tütchen-Spender), `p_stash` (Bodenluke, Teil `hatch`).
- **labgoods.glb**: Wurzeln `lab_<id>` für alle Waren aus Abschnitt 1 (Zutaten, Zwischenprodukte, Ware; Prime-Varianten mit Goldetikett).
- **shop.glb** (Wurzel `shop`, Welt-Koordinaten im Hof, Kundengasse zur Straße): kleiner Backsteinanbau/Container-Laden mit Gitterfenster
  und Durchreiche, Theke, Rückwandregal (Marken `shop_slot_*`), Kasse, Hocker, Plakate, Graffiti; Teile `shutter` (Rollgitter am Fenster),
  Marken `spot_shop_counter` (Spielerplatz), `spot_shop_window` (wo Kunden stehen), `spot_shop_queue_1..4`, `spot_shop_spawn` (Gasse/Straße),
  `spot_shop_neon`, `spot_shop_case`, `spot_shop_cam`, nav `nav_shop_*` (Kundenweg, NICHT durch die Halle). Ausbauten-Teile als Wurzeln `p_shop_neon`, `p_shop_case`, `p_shop_cam`.
- **people.glb**: 6 Kundinnen/Kunden `f_cust_0..5` (gleicher Aufbau/Teile/Marken wie staff.glb: hips/torso/head/arm_*/forearm_*/leg_*/shin_*),
  verschiedene Kleidung (Kapuzenpulli, Lederjacke, Trainingsanzug, Anzug, Arbeitsjacke, Jeansjacke), plus `f_clerk` (Verkäufer) und 2 Polizisten `f_cop_0..1`;
  `v_police` (Polizeiwagen, Front +x, Räder wheel_*, Blaulicht-Teil `lightbar`).

## 6. Labor 2.0 (Leon 02.12.2026: „schöner, mehr nutzbare Geräte, mehr Sorten“)
**Raum:** Ausbau `z_lab2` (18 000, Stufe 5, braucht z_lab) öffnet die alte Hintertür West zu einem Anbau (Innen x −54,30…−48,30,
y ±4,05, Decke 2,55; Betonstein außen, schwarze Folie, LED-Leisten cyan/magenta, offene alte Backsteinwand mit Stahlrahmen, Arbeitsinsel,
Sicherheitsschrank, Pinnwand, Augendusche, Pultdach mit Lüfterhaube und Abluftrohr). In lab.glb als Teil `wing` (Prop `show_if: z_lab2`);
die zugeschweißte Tür samt Wandstück ist Teil `backdoor`, das Gerümpel außen Teil `yard` (beide `hide_if: z_lab2`, Kollision je Teil).
Alter Raum: dunklerer Epoxidboden, gelbe Bodenmarkierung um jeden Stationsplatz, LED-Leisten, Abtropfgestell mit Glaswaren.
Lightmap: bake_gi backt `lab.wing`/`lab.backdoor` mit, blendet `lab.yard` aus; Lampen mit Prop `rt` nur indirekt (Echtzeit-Pool in lab.js).

| id | Kosten | braucht | Station / Wirkung |
|---|---|---|---|
| `extractor` | 14 000 | z_lab2, dryrack | Extraktor: 2× Green Haze + Lösemittel „Mist“ → Minispiel Temperatur (E halten = heizen, Zeiger im wandernden Band, 25 s) → `b:wax` |
| `shroom` | 9 000 | z_lab2 | Pilzkammer: Sporen-Set „Mycel“ + Substrat → wächst wie die Growbox (6 Beutel, Pflege = Nebel) → 3× `b:caps` direkt |
| `mixer` | 10 000 | z_lab2 | Mischstation: Grundsirup „Neon“ + Aroma „Citrus Kick“ + Farbstoff → Rühr-Minispiel (Tempo im Band, 20 s) → `b:drops`; **oder Strecken**: beliebiges Zwischenprodukt + Füllstoff „Chalk“ → 2 Stück, Qualität × 0,7 (`CUT_Q`) |
| `sprinkler` | 4 500 | growbox1 | Bewässerung: verpasste Pflege-Fenster zählen halb (Growbox + Pilzkammer) |
| `vacuum` | 3 500 | packtable | Vakuumierer: Abpacken doppelt so schnell, 6 statt 5 Einheiten |
| `analyzer` | 6 500 | z_lab | Analysegerät: Prime schon ab 72 % |
| `climate` | 5 500 | z_lab | Klimagerät (Wandgerät): Wachsen/Trocknen 25 % schneller, +8 % Qualität beim Wachsen |

**Neue Sorten** (je Standard/Prime): Amber Wax (`d:wax` 860 $ / 1 290 $), Violet Cap (`d:caps` 390 / 585), Neon Drops (`d:drops` 470 / 705).
Neue Zutaten: `i:solv`, `i:spores`, `i:substr`, `i:syrup`, `i:flav`, `i:filler` (Großhandel, ab z_lab2). Modelle in labgoods.glb
(`lab_solv` … `lab_b_wax/caps/drops`, `lab_d_wax(_p)` …), Stationen `p_extractor`, `p_shroom`, `p_mixer`, `p_sprinkler`, `p_vacuum`,
`p_analyzer`, `p_climate` in labkit.glb; Marken `spot_<typ>` in lab.glb, nav `nav_lab_13..22` (Zone `z_lab2`).

**Personal:** Laborant `chemist` (5 000 + 55 $/min, braucht z_lab; Figur `f_chemist` im Schutzanzug mit Atemschutz): erntet, pflegt
(ohne Bewässerung), belädt Stationen aus dem Laborregal (aus der Halle nur bei offener Geheimtür), bedient Minispiel-Stationen ohne
Minispiel (feste Qualität 62 %, nie Prime), packt ab, räumt Ware ins Laborregal; wartet an `spot_lab_idle`.
**Laden-Nachschub:** Der Verkäufer (`clerk`) füllt leere/beschriftete Ladenfächer selbst auf – aus Hallenregalen und, bei offener
Geheimtür, aus den Laborregalen und dem offenen Versteck.
Test: `node crate/tools/lab2-test.mjs` → `LAB2 OK` (Bilder work/crate-lab2/).

## 7. Türschalter an der Geheimtür (Leon 02.12.2026: „Schalter, mit dem man die Tür auf- und zumachen kann“)
**Modell:** `p_labswitch` in labkit.glb (b_labkit.py `build_labswitch`): Wandgerät, Ursprung an der Wand, Bedienseite −y – Montageplatte mit
Warnstreifen, Schaltkasten (Deckel, Scharniere, Schrauben, Vorhängeschloss), Schild „DOOR CONTROL“, Kipphebel (Teil `lever`, Achse x,
Ruhelage unten = zu, Prop `open` = Winkel bis oben), Leuchtmelder (Teile `lamp_r`/`lamp_g` = leuchtende Gläser), Kabelrohr mit Abzweigdose;
Marken `m_lever`, `m_front`. **Plätze:** Marken `spot_lab_switch_h` (Halle, Innenfläche der Westwand) und `spot_lab_switch_g` (Gang) in
b_lab.py; solange lab.glb ohne sie exportiert ist (Neuexport braucht ein neues Lightmap-Backen), rechnet lab.js dieselben Plätze aus dem
Prop `opening` von `spot_lab_door` (0,42 m neben der Öffnung auf der Schlossseite, Unterkante 1,0 m).
**Spiel:** E am Schalter (oder wie bisher an der Tür) = Tür auf/zu (`door.open`, gespeichert wie bisher); Hebel fährt weich, Lampe rot = zu,
grün = offen, blinkt, solange die Tür fährt. Koop: Zustand kommt vom Host (`lb.d`, `lb.h`), der Gast schaltet über die normale E-Aktion.
**Personal:** Das Laufnetz ignoriert die Labortür (nav.js); Figuren (Personal, Verkäufer, Polizei), deren Weg in den nächsten Punkten durch die
Öffnung führt oder die im Durchgang stehen, halten die Tür kurz auf (`door.hold`, 1,1 s Nachlauf, nicht gespeichert). Der Laborant holt
Zutaten aus der Halle und der Verkäufer Ware aus dem Labor weiterhin nur bei offener Tür (Schalterstellung).
Test: `node crate/tools/labdoor-test.mjs` → `LABDOOR OK`.
