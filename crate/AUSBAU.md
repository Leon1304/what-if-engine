# Crate & Caliber – Ausbau (Fortschritt durch Geld + Ruf-Stufe)

Verbindliche Planung für alle Beteiligten (Blender-Modelle, Wirtschaft, Spielcode, Oberfläche). Leons Wahl (30.11.2026):
Hallenzonen + Halle 2, Tragen & Transport, Werkzeuge + Automaten, Personal + Flotte. Look/Achsen/Namen wie in `ASSETS.md`.

## 1. Ausbau-Liste (ids für `economy.js`, Texte in `i18n.js` als `up.<id>` / `up.<id>.d`)
`cat` = Reiter im Laptop. Alte ids (rack3…6, bench2, pack2/3, wall2, range, neon, truck2/3, bigtruck, carry1/2, express, driver) bleiben gültig (Spielstände!), bekommen aber die neuen Voraussetzungen.

| id | cat | Kosten | Stufe | braucht | Wirkung |
|---|---|---|---|---|---|
| z_racks | hall | 1 500 | 1 | – | Regalgasse freiräumen (Bauzaun weg) → rack3…6 kaufbar |
| rack3 / rack4 / rack5 / rack6 | hall | 700 / 1 100 / 1 600 / 2 200 | 1/2/3/4 | z_racks (+ vorheriges Regal) | weiteres Regal |
| pnet | hall | 2 400 | 2 | – | Taubenschutz-Netz vor den Rolltoren: keine Tauben-Ereignisse mehr (EVENTS-HALL.md) |
| breakroom | hall | 2 500 | 2 | – | Pausenecke: Zigaretten-, Getränke-, Snackautomat + Protein-Kühlschrank (CONSUME.md) |
| humidor | hall | 3 000 | 4 | – | Humidor im Geheimraum: Zigarren, VIP/Großabnehmer zahlen 15 % mehr (CONSUME.md) |
| z_workshop | hall | 3 000 | 2 | – | Werkstatt-Ecke frei → bench2, Werkzeuge |
| bench2 | hall | 1 500 | 2 | z_workshop | 2. Werkbank |
| z_dock2 | hall | 5 000 | 2 | – | Tor 2 + Packplatz 2 frei |
| pack2 / truck2 | hall / fleet | 1 200 / 6 000 | 2 / 3 | z_dock2 | 2. Packplatz / 2. Lkw |
| z_dock3 | hall | 8 000 | 4 | z_dock2 | Tor 3 + Packplatz 3 frei |
| pack3 / truck3 | hall / fleet | 2 600 / 9 500 | 4 / 5 | z_dock3 | 3. Packplatz / 3. Lkw |
| z_showroom | hall | 4 000 | 2 | – | Schauraum frei → wall2, neon |
| wall2 / neon | hall | 900 / 2 500 | 2 | z_showroom | 2. Ausstellungswand / Leuchtschild |
| z_range | hall | 3 500 | 3 | – | Schießstand-Bucht frei → range |
| range | hall | 2 000 | 3 | z_range | Schießstand |
| hall2 | hall | 40 000 | 5 | z_racks | Anbau Halle 2 (Wand öffnet sich) mit Platz für 8 Hochregale |
| hrack1…hrack8 | hall | 2 500 je | 5 | hall2 (+ vorheriges) | Hochregal (Paletten, 4 Ebenen) |
| cratestore | hall | 12 000 | 6 | hall2 | Kistenlager Halle 2: 17 Bodenplätze für Holzkisten (je 2 hoch), Schilder, Leuchte (ersetzt seit Spielstand v5 die Galerie) |
| carry1 | carry | 400 | 1 | – | Handschuhe: 8 Plätze in den Händen, Waffen-Bündel +1 (Pistolen +2) |
| carry2 | carry | 1 500 | 2 | carry1 | Tragegurt: 12, Bündel wie carry1 nochmal |
| carry3 | carry | 4 000 | 3 | carry2 | Rucksack: 16, Bündel wie carry1 nochmal |

Tragen (Leon 02.12.2026): ein Stapel zwischen beiden Händen, nur eine Warenart. Gleiche Waffen (Mods egal) als Bündel: erste belegt `HAND_W`, jede weitere `BUNDLE_W` (Pistole .7, MP .8, Gewehr/Flinte .75, Präzision 1, schwer 1,5), höchstens `BUNDLE_MAX` (8/6/5/5/4/3) + `BUNDLE_UP` je Trage-Ausbau → Grundausstattung 8 Pistolen, 6 MPs, 5 Gewehre, 3 Präzisionsgewehre, 1 schwere Waffe. LMB halten sammelt gleiche Ware aus derselben Umgebung nach (`interact.gatherStep`).
| cart | carry | 1 200 | 2 | – | Sackkarre: 2 Kisten übereinander schieben |
| jack | carry | 4 500 | 3 | – | Hubwagen + 6 Europaletten |
| forklift | carry | 15 000 | 5 | jack | Gabelstapler (fahrbar, Hochregal, Lkw beladen) |
| express | tools | 1 000 | 2 | – | Lieferung 10 s → 4 s |
| driver | tools | 1 400 | 2 | – | Akkuschrauber: Bausatz mit einem Druck |
| air | tools | 3 500 | 3 | driver | Druckluftstation: Montage doppelt so schnell |
| modjig | tools | 2 500 | 3 | – | Mod-Lehre: Mod an alle passenden Waffen eines Regalfachs |
| directpack | tools | 4 500 | 3 | – | Direkt in die Kiste: fertige Waffe für einen offenen Auftrag landet gleich in dessen Kiste (logistics.js) |
| belt | auto | 9 000 | 4 | z_racks | Förderband Schacht → Sortierer (Ware landet auf dem Band statt auf dem Haufen) |
| sorter | auto | 14 000 | 5 | belt | Sortierer: Ware fährt in das Regalfach mit passendem Etikett |
| assembler | auto | 18 000 | 5 | z_workshop | Montageautomat: Bausatz rein → Waffe raus (12 s, mit air 6 s) |
| modbot | auto | 22 000 | 6 | assembler | Mod-Roboter: rüstet Waffen nach offenem Auftrag aus |
| packbot | auto | 25 000 | 6 | sorter | Packroboter am Packplatz: holt Ware aus Regalen in die Kiste, schließt den Deckel |
| loader | auto | 16 000 | 6 | z_dock2 | Verladeband: versiegelte Kisten fahren auf den Lkw |
| sw_dispatch | auto | 4 000 | 3 | – | Software: Lkw fährt los, sobald voll (oder nach Wartezeit) |
| sw_reorder | auto | 6 000 | 4 | – | Software: Mindestbestand je Ware → automatisch nachbestellen |
| sw_accept | auto | 8 000 | 5 | – | Software: Aufträge nach Filter automatisch annehmen |
| bigtruck | fleet | 3 800 | 3 | – | alle Lkw: 4 Kisten |
| heavytruck | fleet | 12 000 | 6 | bigtruck | alle Lkw: 6 Kisten (großes Modell) |
| turbo | fleet | 7 000 | 4 | – | Fahrzeit −25 % |
| armor | fleet | 9 000 | 5 | – | gepanzerte Lkw: kein Überfall |
| insurance | fleet | 2 000 | 3 | – | Versicherung freigeschaltet (Prämie 4 % je Fahrt, ersetzt 80 % bei Verlust) |
| alarm | sec | 1 800 | 2 | – | Alarmanlage: 25 s Vorwarnung vor einem Einbruch (Sirene), sonst nur 5 s Geräusch |
| cams | sec | 3 500 | 3 | alarm | Kameras: Einbrecher als rote Punkte auf der Kamerakarte (HUD) |
| gates | sec | 6 000 | 3 | – | verstärkte Tore: Einbruchchance halbiert, Aufhebeln 9 statt 3 s |
| burg_ins | sec | 2 500 | 2 | – | Einbruchversicherung: ersetzt 70 % des Schadens minus 300 $ Selbstbeteiligung |
| guardhouse | sec | 15 000 | 4 | – | Wachhaus am Hoftor: Sicherheitsdienst im Imperium (bis 3 Wachleute, Einbrüche seltener; EMPIRE.md) |
| lot_south | lux | 60 000 | 4 | – | Grundstück Süd: Gasse hinter den Hallen als Privatgelände, Tor vom Hof (EMPIRE.md) |
| garage3 | lux | 45 000 | 5 | lot_south | Garage mit 3 Stellplätzen, Autos im Imperium |
| lounge | lux | 120 000 | 6 | lot_south | Chef-Lounge: Bar, Billard, Spielautomat, Sofa/TV, Trophäenwand |

Luxus und Wachhaus im Spiel: `estate.glb` (`js/estate.js`) blendet Grundstück Süd (vorher verwilderte Gasse, Tor + Hallentür `door_lot` abgeschlossen), Garage, Lounge und Wachhaus je Ausbau ein (EMPIRE.md Phase 2).

## 2. Personal (Laptop-Reiter „Personal“, je Rolle 1 Person, später 2)
| id | Einstellen | Lohn / min | Stufe | braucht | Tut |
|---|---|---|---|---|---|
| stocker | 2 000 | 30 | 3 | – | Lagerist: Ware vom Abladeplatz/Band in die etikettierten Regalfächer |
| fitter | 3 000 | 45 | 4 | – | Monteur: Bausätze aus Regalen an die Werkbank, montieren, Mods nach Auftrag; baut nur für offene Aufträge (Regel `fitter.orders`, Standard an, Schalter in der Personal-Karte) |
| packer | 4 000 | 50 | 5 | – | Packer: Ware aus Regalen in Auftragskisten, versiegeln |
| trucker | 3 000 | 35 | 5 | – | Fahrer: versiegelte Kisten auf den Lkw, losschicken |
Lohn wird laufend abgezogen (Spielzeit). Bei Geld < 0 streikt das Personal (pausiert). Kündigen jederzeit.

## 3. Flotte unterwegs
Je Fahrt ein Ereignis (Seed): 70 % nichts, 15 % Zollkontrolle (+30 s), 10 % Panne (+45 s), 5 % Überfall (Ladung weg; armor → nie; insurance → 80 % Erstattung).
Mengenrabatt im Großhandel: ab 20 Stück einer Ware −8 %, ab 50 −15 %.

## 4. Regal-Etiketten (für Sortierer, Lagerist, Packroboter)
Taste **L** auf ein Regalfach: Etikett = Warenart in der Hand (leer → Etikett entfernen). Etiketten speichern: `S.labels = { 'rack_1:slot_0_2': 'a:a9', … }`.
Hochregale: Etikett je Palettenplatz.

## 5. Modelle (neue GLBs in crate/assets/)
- **hall2.glb** (Wurzel `hall2`, gleiche Weltkoordinaten wie hall.glb) + in **hall.glb** ein Wandstück als Teil `annex_wall` (Prop part, eigene col), das beim Kauf hochfährt/verschwindet.
  Marken: `spot_hrack_1..8`, Kistenlager (Teil `cratestore`) `spot_crate_w_1..9` / `spot_crate_a_1..8` (Kistenmitte, +z three = Vorderseite zum Fahrweg, Prop stack = 2),
  `spot_cratestore`, Stapler-Parkplatz an der Ladestation `spot_forklift_h2`, Bereitstellung `spot_stage_h2_1..3`, Lichter `light_h2_*`, `nav_*`.
- **Hallen-Ordnung (Vorschlag A, 02.12.2026)** in hall.glb: Nordachse = Staplerweg (y 4,4…7,45), grüne Fußwege (West, Süd, Mitte) mit Zebrastreifen,
  Werkstatt mit 1,8-m-Gitterwänden (Westteil frei, Ostteil Zone `z_workshop`, Zaunfelder mit Prop `len`), Füllplätze `spot_fill_w` / `spot_fill_a`
  (+ `_spare`, Front nach Süden, Stapler nimmt von Norden), Bereitstellung `spot_stage_1..4` (Prop pallet), Leergut `spot_returns`, Recycling `spot_recycle`
  (Prop foot, stand), Packroboter an der Wand `spot_packbot_<n>` (Prop pack), Mod-Lehre `spot_jig`, Werkbänke `spot_bench_1/2`, A2-Trasse frei
  (hall_free.json `a2_post_*`, `a2_steep`).
  Geheimraum hinter der Büro-Westwand (Rohbau in hall.glb, Innenausbau/Bücherregal-Tür `vault.glb` + `js/vault.js`): Halle 2 x −19,36…−16,36,
  y −10,94…−6,94 (w 4,0 entlang der Türwand × d 3,0, lichte Höhe 2,75 m), `spot_vault` (Raummitte, +z zur Geheimtür, w/d/h, Prop room),
  `spot_vault_door` (Öffnung 1,0 × 2,1 m mittig, +z ins Büro, Prop t = 0,42 Wandstärke, Prop opening), vor der Tür im Büro 1,2 m frei;
  außen wie die Hallenwand verkleidet (Backstein, Abdeckung, Trapezblech bis unters Dach, Eckstütze) plus Fachbodenregal und Feuerlöscher-Kasten; Sackgassen-Knoten nav (Stationen `vault_door`, `vault`). Büro: zweite Lampe `light_office_2`.
  Personentür zum Lkw-Hof: Teil `door_yard` (Drehpunkt am Band, axis z, Prop open, col dreht mit; js/halldoor.js; von Anfang an offen, Gang zwischen Bauzaun Tor 3 und
  Schießstand-Bucht ≥ 1 m frei, nav-Knoten `DW`/`DA`), `spot_door_yard`,
  Licht `light_door_yard` (außen) und `light_door_aisle` (Käfig-Langfeldleuchte über dem Gang innen, Echtzeit-Licht in light.js, GI nur indirekt); Müllcontainer-Platz `spot_dumpster` (Hof, 4,75 m nördlich der Tür an der Nachbarwand, Front nach Osten, nav-Knoten `dumpster`),
  Putzecke `spot_sink` (Südwand zwischen Werkstatt und Packplatz 3), Ereignis-Marken wie in EVENTS-HALL.md.
- **hall.glb** zusätzlich: Bauzaun-Linien je Zone `zone_<id>_<n>` (Marke = Mitte eines 2,4-m-Zaunfelds, rz = Richtung), Maschinenplätze
  `spot_belt_0..n` (Bandverlauf vom Abladeplatz zum Sortierer, Höhe Bandoberkante 0,8 m), `spot_sorter`, `spot_assembler`, `spot_modbot`,
  `spot_loader_<bay>_0..n` (Band vom Packplatz zum Tor), `spot_server` (Büro), `spot_air` (Werkstatt), Parkplätze `spot_cart`, `spot_jack`, `spot_forklift`, `spot_pallets`,
  Pausenecke `spot_staff_1..4`, Laufwege-Netz `nav_<n>` mit Prop `links` (Liste der Nachbar-Namen, JSON) – alle wichtigen Stationen erreichbar, Gänge ≥ 1,2 m.
- **auto.glb** (Wurzeln `p_…`, Bedienseite −y, Ursprung Mitte unten, col-Quader wie in ASSETS.md):
  `p_belt` (1,0 m Bandstück, Oberkante 0,8 m, Rollen, Seitenführung, Beine; Marken `m_in`, `m_out`), `p_belt_end` (Endkappe mit Motor),
  `p_sorter` (Scanner-Bogen, Weiche, Bildschirm; `m_in`, `m_out`), `p_assembler` (Maschine mit Trichter `m_in`, Sichtfenster, Ausgabe `m_out`, Teil `press`),
  `p_robot` (Industriearm: Teile `base`, `arm1`, `arm2`, `wrist`, `grip` mit Drehpunkten, Marke `m_tcp`), `p_server` (Serverschrank mit Bildschirm, LEDs),
  `p_air` (Kompressor mit Schlauchtrommel), `p_jig` (Mod-Lehre auf Wagen), `p_hrack` (Hochregal 2,8 × 1,1 × 5,2 m, 4 Ebenen × 2 Paletten, Marken `pal_<ebene>_<i>`),
  `p_pallet` (Europalette 1,2 × 0,8 × 0,144, col), `p_fence` (Bauzaunfeld 2,4 × 2,0 m mit Füßen, Plane „KEEP OUT / COMING SOON“), `p_sign_locked` (Schild mit Schloss, Feld für Preis).
- **vehicles.glb**: `v_cart` (Sackkarre: Teile `wheel_l`, `wheel_r`; Marken `m_grip`, `m_load_0`, `m_load_1`), `v_jack` (Hubwagen: Teil `forks` (hebt), `handle`; `m_grip`, `m_fork`),
  `v_forklift` (Gabelstapler: Teile `mast`, `carriage` (hebt), `wheel_0..3`, `steer`; Marken `m_seat`, `m_eye`, `m_fork`), `p_truck_heavy` (6 Kistenplätze `bed_0..5`, sonst wie p_truck), `p_truck_armor` (gepanzerte Variante, 4 Plätze).
- **staff.glb**: 4 Figuren `f_stocker`, `f_fitter`, `f_packer`, `f_trucker` (eigene stilisierte Low-Poly-Figuren im Spiel-Look, ca. 1,78 m),
  Teile mit Drehpunkten: `hips` (Wurzel-Teil), `torso`, `head`, `arm_l`, `forearm_l`, `arm_r`, `forearm_r`, `leg_l`, `shin_l`, `leg_r`, `shin_r`; Marken `m_hand_l`, `m_hand_r`, `m_carry` (vor der Brust).
  Rollen klar erkennbar (Warnweste orange / Overall blau / Schürze grau / Jacke + Kappe).

## 6. Verteidigung (defense.js, burglars.js, blood.js – Leon 02.12.2026)
- **Einbrüche** sind ein Ereignis `burglary` im gemeinsamen Planer (`events.js`, EVENTS.md: nie zusammen mit einem anderen Ereignis, nie im Tutorial, nie während einer Razzia),
  nachts zwischen 21:30 und 4 Uhr, höchstens einer je Nacht, erst ab Spielzeit 900 s und Ruf-Stufe 2. Ob in einer Nacht eingebrochen werden *darf*, entscheidet ein fester Wurf
  je Nacht: 0,25 + Lagerwert / 90 000 + 0,04 je Stufe über 2 (höchstens 0,7; mit `gates` halbiert); der Planer startet ihn dann im nächsten freien Zeitschlitz (Gewicht 6). 2–4 maskierte Einbrecher (`f_burglar_0..2`, people.glb)
  brechen ein Tor auf (3 s, mit `gates` 9 s), holen zuerst Tresorgeld (12 %, höchstens 4 000 $), dann Ware (je 4 Teile), und fliehen. Personal versteckt sich in der Pausenecke.
  `alarm`: 25 s Vorwarnung mit Sirene (sonst 5 s Geräusch) · `cams`: Einbrecher als Punkte auf der Kamerakarte · `burg_ins`: 70 % des Schadens − 300 $.
- **Anschlag** (ersetzt die frühere Schusshaltung; das Tragen bleibt quer): H zieht genau eine Waffe aus dem Stapel bzw. aus dem Holster in den Anschlag
  (Mündung nach vorn, Aufsätze sichtbar), der Rest des Stapels wird vor dem Spieler abgestellt. Während eines Einbruchs und am Schießstand reicht LMB mit
  einer Waffe in der Hand. LMB im Anschlag schießt (hat Vorrang vor „halten = einsammeln“), RMB zielt (Visierlinie in die Bildmitte; Leuchtpunkt/Holo: roter
  Punkt, Zielfernrohr: Absehen mit schwarzem Rand), R lädt nach, H steckt ins Holster. Schießstand: ohne eigene Munition Hausmunition (kein Bestand).
- **Magazine** `g:<familie>` (p9, p45, s9, s45, r556, r762, d762, x50, sg12, b556 Gurtkasten) mit Kapazität je Familie; E halten an einer passenden
  Munitionsschachtel füllt 7 Patronen/s (leere Schachtel verschwindet). Röhren-/Trommel-/Kipplaufwaffen laden Patrone für Patrone aus einer Schachtel am Gürtel.
  B: Magazine/Schachteln in die 4 Gürteltaschen (bzw. mit leeren Händen zurück). Verbrauch = echter Bestand.
- **Westen** `v:light/medium/heavy` (50/100/150 Panzerpunkte, fangen 70/80/90 % ab und nutzen sich ab): K anziehen (eigener Platz, sichtbar in der Ich-Sicht
  und am Koop-Avatar), K ausziehen (Ware mit Zustand in %). Westenständer im Waffenraum (`vault.js`, Bügel `vest_0..3`): E am Bügel zieht an (Ereignis `vestEquip`).
- **Lebenspunkte** 100, Erholung nach 6 s ohne Treffer. Bei 0: bewusstlos, Einbrecher nehmen höchstens 12 % des Lagerwerts (≤ 8 000 $), Aufwachen im Büro mit
  60 LP und Bericht. Kein Spielende.
- **Körper** bleiben liegen (Lache, Hitze +2,5/min je Körper), LMB über die Schulter (langsamer), RMB/E am Hof-Container (`spot_dumpster`) hinein;
  Müllabfuhr leert ihn morgens. Razzia mit Körpern/Blut: 2 500 $ je Körper + 250 $ je Fleck (höchstens 20).
- **Blut & Putzen**: Spritzer, Lachen, Tropfspur beim Tragen. Putzecke (`spot_sink`, sonst Ostwand zwischen Tor 2 und 3) mit Waschbecken, je ein Mopp und Eimer ab Spielbeginn.
  Eimer kommt gefüllt, am Becken ausleeren/neu füllen (E). Wischen (LMB/E halten): ein Zug nimmt alle Flecken im Umkreis ~0,45 m mit, ein voller Fleck ist nach ~5 Zügen
  (< 1 s) weg, Reste unter 10 % verschwinden. Trockener/blutiger Mopp taucht von selbst in einen Eimer mit Wasser im Umkreis 3,2 m (abgestellt oder in der Hand; E dort ebenso),
  am Waschbecken wird er ausgewaschen. Das Wasser wird langsam rot.
  Kundschaft, die Blut sieht, kostet Ruf; Personal macht einen Bogen.

## 7. Logistik-Hilfen (logistics.js – Leon 03.12.2026)
Alles nur Anzeige/Rechnung, kein eigener Spielstand (Mindestbestand = Regel `reorder`, Ausbau `directpack` = eco). Test: `node crate/tools/logi-test.mjs` → `LOGI OK`.
- **Fachleuchten** (Leiste an der Fachkante, Fachlicht getönt): grün = Ware für offene Aufträge (bei gewähltem Auftrag nur dieser), gelb = Rohware dafür (Bausatz, Waffe ohne Aufsätze, nötiger Mod), rot = Etikett, aber leer (nur Leiste), blau = gesucht.
- **Füllstand** beim Blick aufs Fach: Stückzahl, Platz für weitere, Mindestbestand (`zones.fillInfo`).
- **Laptop-Reiter „Lager“**: Bestand je Ware mit Fächern, Suche, „Zeigen“ (Fach leuchtet 2 min, Wegweiser), Mindestbestand ± (wirkt mit `sw_reorder`), „Fehlendes in den Warenkorb“.
- **Wegweiser**: gesuchte Ware oder Ware in der Hand mit Etikett-Fach → Pfeil im HUD (Name, Entfernung) + Markierung am Fach.
- **Bau-Tafel** über jeder Werkbank: aktives Tablett, nächste Tablett-Fächer (für Auftrag #n oder Lager), Mod-Schale, was fehlt; E darauf = Fehlendes in den Warenkorb (Lager, Werkbank, Hände und Bestelltes werden abgezogen).
- **Lieferschein** innen am Kistendeckel: je Zeile ✓ oder n/m und das Fach, in dem die Ware liegt.
- **Lkw-Ladeplan**: Geister-Kisten auf freien Pritschenplätzen, Ladung „n / max“ und Abfahrt-Countdown (Software „Auto-Abfahrt“).
- **Ausbau „Direkt in die Kiste“** (`directpack`, Werkzeuge, 4 500 $, Stufe 3): fertige Waffe für einen offenen Auftrag landet gleich in dessen Kiste statt an der Lochwand.
