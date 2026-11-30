# Crate & Caliber – Ausbau (Fortschritt durch Geld + Ruf-Stufe)

Verbindliche Planung für alle Beteiligten (Blender-Modelle, Wirtschaft, Spielcode, Oberfläche). Leons Wahl (30.11.2026):
Hallenzonen + Halle 2, Tragen & Transport, Werkzeuge + Automaten, Personal + Flotte. Look/Achsen/Namen wie in `ASSETS.md`.

## 1. Ausbau-Liste (ids für `economy.js`, Texte in `i18n.js` als `up.<id>` / `up.<id>.d`)
`cat` = Reiter im Laptop. Alte ids (rack3…6, bench2, pack2/3, wall2, range, neon, truck2/3, bigtruck, carry1/2, express, driver) bleiben gültig (Spielstände!), bekommen aber die neuen Voraussetzungen.

| id | cat | Kosten | Stufe | braucht | Wirkung |
|---|---|---|---|---|---|
| z_racks | hall | 1 500 | 1 | – | Regalgasse freiräumen (Bauzaun weg) → rack3…6 kaufbar |
| rack3 / rack4 / rack5 / rack6 | hall | 700 / 1 100 / 1 600 / 2 200 | 1/2/3/4 | z_racks (+ vorheriges Regal) | weiteres Regal |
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
| gallery | hall | 12 000 | 6 | hall2 | Galerie mit Treppe in Halle 2 (Lagerfläche oben) |
| carry1 | carry | 400 | 1 | – | Handschuhe: Hand 8 Plätze |
| carry2 | carry | 1 500 | 2 | carry1 | Tragegurt: 12 |
| carry3 | carry | 4 000 | 3 | carry2 | Rucksack: 16 |
| cart | carry | 1 200 | 2 | – | Sackkarre: 2 Kisten übereinander schieben |
| jack | carry | 4 500 | 3 | – | Hubwagen + 6 Europaletten |
| forklift | carry | 15 000 | 5 | jack | Gabelstapler (fahrbar, Hochregal, Lkw beladen) |
| express | tools | 1 000 | 2 | – | Lieferung 10 s → 4 s |
| driver | tools | 1 400 | 2 | – | Akkuschrauber: Bausatz mit einem Druck |
| air | tools | 3 500 | 3 | driver | Druckluftstation: Montage doppelt so schnell |
| modjig | tools | 2 500 | 3 | – | Mod-Lehre: Mod an alle passenden Waffen eines Regalfachs |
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

## 2. Personal (Laptop-Reiter „Personal“, je Rolle 1 Person, später 2)
| id | Einstellen | Lohn / min | Stufe | braucht | Tut |
|---|---|---|---|---|---|
| stocker | 2 000 | 30 | 3 | – | Lagerist: Ware vom Abladeplatz/Band in die etikettierten Regalfächer |
| fitter | 3 000 | 45 | 4 | – | Monteur: Bausätze aus Regalen an die Werkbank, montieren, Mods nach Auftrag |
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
  Marken: `spot_hrack_1..8`, `spot_gallery`, Lichter `light_h2_*`, `nav_*`.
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
