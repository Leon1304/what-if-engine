# Crate & Caliber – Asset-Vorgaben (Blender → GLB → three.js)

Alle Modelle entstehen headless in Blender aus Bauskripten `crate/blender/b_<datei>.py` mit den Hilfen aus `crate/blender/core.py`
und landen als `crate/assets/<datei>.glb`. Das Spiel liest Objektnamen, Custom Properties (→ `userData`) und Marken (Empties).

```
/Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python crate/blender/b_weapons.py
```
Vorschaubilder: `preview()` → `work/crate-preview/<name>.png` (immer **nach** `export_lib()` aufrufen).

## Look (verbindlich)
Stilisiertes Low Poly wie ein moderner Indie-Lagersimulator, **eigene Entwürfe**, keine Kopie fremder Spiele:
- **Weiche Kanten**: jede harte Form gefast (`obj(..., bev=(breite, 2))`), glatt schattiert, harte Kanten erst ab ~40°.
  Waffen/Mods: Fase 2–4 mm. Kisten/Möbel: 8–20 mm. Halle: 15–40 mm.
- **Flächenfarben** aus der Palette `PAL` (`M('gun_black')` …), **keine Texturen**. Eigene Farbe nötig → im eigenen Skript
  `PAL['wpn_xyz'] = ('#hex', rauheit, metall)` mit Präfix der Datei (wpn_/mod_/prop_/hall_), `core.py` nicht ändern.
- **AO** als Vertexfarbe (`bake_lib()`), danach **gemalte Abnutzung** (`wear()`): unten dunkler, leichte Flecken.
- **Detail**: echte Proportionen, Fasen, Aussparungen, Schrauben, Rippen, Schienen, Gebrauchsspuren, Kleinteile. Keine Grundvarianten.
- Budget: Waffe 3–9 k Dreiecke (Prüfung im Bauskript: 2–12 k), Mod 0,3–1,5 k, Möbel 1–8 k, Halle gesamt ≤ 250 k.

## Achsen und Einheiten
Meter. Blender: x rechts, y hinten, z oben. Im GLB/three.js: x, y = oben, z = vorn (= Blender −y).

## weapons.glb – alle Waffen aus `crate/js/data.js` (WEAPONS)
- Wurzel: Empty `w_<id>` (z. B. `w_falcon`), Props `cls`, `name`.
- **Lage**: Mündung zeigt nach **+x**, oben ist **+z**, linke Waffenseite schaut nach **−y** (zur Vorschaukamera).
  **Ursprung der Wurzel = Griffpunkt** (Mitte des Pistolengriffs, direkt hinter dem Abzug, auf Höhe der Abzugszunge).
- Kinder = Bauteile, je ein Mesh `w_<id>.<teil>` (mehrere Materialien erlaubt, per `join()`), Prop `part` = Teilname:
  `receiver` (Pflicht: Gehäuse inkl. Abzug, Griff falls fest), `barrel`, `handguard`, `stock`, `grip`, `mag`, `sight` (Kimme/Korn, Tragegriff), `extra`.
  Die Teile sitzen zusammengebaut an ihrem Platz (die Werkbank fliegt sie aus der Explosionsansicht zusammen).
- `w_<id>.mag`: **Ursprung genau an `m_mag`** (Magazinschacht unten), Magazin hängt nach −z (bzw. Trommel/Gurtkasten).
- Marken (Empties, Kinder der Wurzel) nur für die `mounts` der Waffe:
  `m_optic` (Oberseite Schiene, wo der Fuß der Optik sitzt), `m_muzzle` (**Laufende**, Richtung +x – bei fest montierter Mündung
  deren Anfang, nicht ihre Spitze), `m_under` (Unterseite Handschutz, Mitte der Schiene), `m_side` (linke Seite des Handschutzes, −y-Fläche), `m_mag`.
  Waffen ohne `mag`-Mount, aber mit Magazin bekommen trotzdem `m_mag` + `.mag`-Teil, wenn sie ein Magazin haben.
- **Gedrehte Marken** (`g.mark(k, at, rot=(rx, ry, rz))`, Grad): der Aufsatz übernimmt die Drehung der Marke. Pistolen: `m_side` an der
  Unterschiene vor dem Abzugbügel mit `rot=(90, 0, 0)` (Seitenaufsatz hängt nach −z statt −y), `m_mag` folgt dem Griffwinkel
  (`mag(…, mrot=True)` → `rot=(0, −Neigung, 0)`, verlängertes Magazin verlängert den Griff in seiner Flucht).
  Marken-Prop `var` wählt eine Modellvariante `mod_<id>_<var>`, falls vorhanden (Viper: `m_mag var=long` → `mod_extmag_p_long`).
- **Fest montierte Mündung** (Feuerdämpfer, Mündungsbremse, Kompensator ab Werk): eigenes Mesh `w_<id>.mdev`, Prop `mdev = 1`
  (kein `part`), Kind des Lauf-Objekts. `kind()` lässt es weg, sobald ein Mündungsaufsatz dran ist (Schalldämpfer sitzt direkt am Lauf,
  `m_muzzle` = Laufende), Werkbank-Montage blendet es aus, wenn der Aufsatz anfliegt; beim Abnehmen ist es wieder da.
- **Feindetail (v2, 02.12.2026)**: nach dem Grundbau je Waffe `fine_<id>(g)` (abschaltbar mit `-- --plain`): Gravuren/Seriennummer
  (`markings`, `sn`, `engrave` – Text als flaches Mesh), Auswurffenster mit Verschluss (`port`), M-LOK-Schlitze (`mlok`), gerändelte Knöpfe
  (`knurl_y`/`knurl_x`), Kühlrippen (`fins`), Feuerwahl-Markierung (`sel_marks`), Schaftkappen-Rillen (`pad_ribs`), Holzmaserung (`grain`),
  Fischhaut (`hatch`), Stippung (`stipple`), Abrieb an Kanten (`worn`). Flache Auflagen liegen 0,4 mm über der Fläche (`OFF`) und nutzen **nur
  Materialien, die das Teil schon hat**: Das Spiel zeichnet je Warenart und Teil×Material einen InstancedMesh (+ Schatten). `PART_MATS` im
  Bauskript hält die Liste je Teil fest; `build()` legt Fremdes per `SUBST` auf ein vorhandenes Material um oder lässt es weg. Außenmaße,
  Teile, Marken und Drehpunkte bleiben gleich. Nahansichten: `… b_weapons.py -- close [ids=falcon,vexp9]` → `work/crate-preview/wclose-<id>-l|r|z.png`.

## mods.glb – Mods, Munition, Bausätze, Kisten, Wertsachen
- Mods: Wurzel `mod_<id>` (alle aus MODS). Ursprung = Befestigungspunkt:
  optic → Mitte Unterseite des Fußes (Optik ragt nach +z, Okular hinten −x);
  muzzle → hinterer Gewindeanfang, ragt nach +x; under → Mitte Oberseite, hängt nach −z;
  side → Mitte der Anlagefläche, ragt nach −y; extmag/drum → Mitte Oberseite (wird in `m_mag` gesteckt), hängt nach −z.
- **Pistolen-Aufsätze** (eigene MODS mit `fits: ['pistol']`, Langwaffen-Gegenstücke ohne Pistole): `rmr` (Mini-Dot), `supp_p` (kurzer
  Pistolen-Schalldämpfer, Ø 27 mm, Innengewinde über dem Laufgewinde), `comp_p` (Kompensator im Schlittenprofil, 30 mm),
  `light_p` / `laser_p` / `combo_p` (kompakte Lampe, Laser, Lampe + Laser für die Unterschiene; im Hilfsrahmen gebaut – Schienenfläche z = 0,
  sichtbare Seite +y – und mit `pistol_side()` auf die übliche side-Lage gedreht, Schrift per `ptext()` lesbar), `extmag_p` (+5 mit
  Alu-Bodenplatte) und `extmag_p_long` (Viper, 33 Schuss). Der alte MP-Schalldämpfer heißt jetzt `supp_s`. Spielwirkung über `fx`
  (`supp`, `comp`, `laser`, `light`; `hasFx(mods, fx)` in data.js). Alte Spielstände: `SAVE_VERSION 6`, `remapPistolMods()` in save.js.
- **Jeder Aufsatz muss an jeder passenden Waffe sichtbar sein** (`fitsMod`): nicht im Lauf/Gehäuse/Handschutz versteckt, nicht schwebend,
  und farblich von der Waffe abgesetzt. Seitenaufsätze liegen flach auf dem Handschutz, daher eigene Farben, die sich von Schwarz, Sand (FDE),
  Oliv, Holz und Stahl abheben: Laser `mod_laser` (Wolfsgrau), Lampe `mod_alu` (Alu natur, Kopf schwarz).
  Prüfung: `node crate/tools/modvis-test.mjs [ordner] [ids=…]` → `MODVIS OK` (ID-Render aus 8 Blickwinkeln je Waffe × Aufsatz und je Halterung
  einer kombiniert, Lage/Richtung/Anlage an der Marke – im Rahmen gedrehter Marken –, Farbabstand; Pistolen-Aufsätze zusätzlich
  Durchdringung Dreieck × Dreieck außerhalb der Anlage; fest montierte Mündung da/weg/zurück; Kontaktbögen `modvis-<waffe>.png`;
  dazu Hand, Werkbank, Tablett-Montage, Koop-Gast).
- Munition: Wurzel `ammo_<id>` (alle aus AMMO), Ursprung Mitte Unterseite. Je Kaliber eigenes Aussehen
  (Karton-Schachteln mit farbigem Band, olive Munitionsdosen mit Schablonenschrift-Band, Schrot-Schachtel, große .50-Dose, 40-mm-Kiste).
  **Öffnen beim Magazinfüllen** (Leon 03.12.2026, `crate/js/ammobox.js`): Schachteln/Dosen sind hohl; Deckel = Teil `lid` (Ursprung im
  Scharnier, Props `axis`/`open`: Karton Falz hinten, Achse x; Dosen Scharnier +x, Achse y), Dosen zusätzlich Verschlusshebel `latch`.
  Innenleben (Einsatz, Löcher, Pappe) = Teil `inner` – die Lager-Instanz lässt es weg, nur die offene Darstellung zeigt es.
  Marke `m_rounds`: Mitte der untersten Patronenlage, Props `nx ny nz px py pz spin` (Raster in Blender-Achsen), Drehung der Marke = Lage
  der Patrone (Schrot kopfüber, .50 liegend). Einzelpatrone je Kaliber `round_<id>` (Ursprung Mitte Boden, Achse +z, ohne AO).
  Offene Schrot-/40-mm-Kisten tragen die volle Füllung als Teil `fill` (gleiche Patronen; die offene Darstellung blendet es aus).
  Vorschau: `… b_mods.py -- --ammo` → `work/crate-preview/mods-ammo-*.png` (zu, offen mit 65 % Füllung, Einzelpatronen).
- Bausatz: `kit_box` (0,60 × 0,32 × 0,16 m) und `kit_box_long` (1,05 × 0,32 × 0,16 m): Karton mit Klebeband, Etikettenfläche,
  Marke `m_label` (Mitte Deckel). Ursprung Mitte Unterseite.
- Auftragskiste `case_contract`: olive Hartschalenkiste, außen ca. 1,30 × 0,80 × 0,62 m, **hohl**, Innenmaß mind. 1,12 × 0,62 × 0,44 m.
  Kind `case_contract.lid` (Prop `part = lid`, Ursprung auf der Scharnierlinie hinten oben, geschlossen in Ruhelage).
  Marken `m_inside` (Mitte Innenboden), `m_label` (Mitte Vorderseite außen). Griffe, Verschlüsse, Rippen, Stapelecken.
- Deko-Kisten: `case_pistol`, `case_rifle` (Hartschalenkoffer, Deckel als Teil `lid`), `crate_wood` (Holzkiste mit Deckel `lid`).
- Tresor-Inhalt: `cash_stack` (Bündel mit Banderole), `gold_bar`.

## props.glb – Einrichtung, die das Spiel aufstellt (Ausbauten!)
Wurzel `p_<name>`, Ursprung Mitte Unterseite, **Vorderseite (Bedienseite) zeigt nach −y**. Kollisionsquader: Kind-Mesh
`p_<name>.col` (einfacher Quader, Prop `col = 1`, wird im Spiel unsichtbar). Bewegliche Teile als Kind mit Prop `part` und Ursprung auf dem Drehpunkt.
| Name | Inhalt / Marken |
|---|---|
| `p_rack` | Schwerlastregal 3,1 × 0,85 × 2,4 m, 3 Böden (Oberkanten 0,12 / 0,88 / 1,64 m), je 3 Fächer à 1,0 m. Marken `slot_<ebene>_<fach>` (`slot_0_0` … `slot_2_2`) Mitte Fachboden, Props `w = 1.0, d = 0.75, h = 0.62` |
| `p_bench` | Werkbank 2,0 × 0,8 m, Platte 0,92 m hoch, Lochwand mit Werkzeug, Schraubstock, Lampe, Schubladen. Marken `m_tray` (links), `m_vise` (Mitte, Montageplatz), `m_out` (rechts) auf der Platte |
| `p_pack` | Packplatz: Palette mit Rollenbahn-Tisch, Klebebandabroller, Etikettendrucker. Marke `m_case` (wo die Kiste steht) |
| `p_desk` | Bürotisch mit Monitor, Tastatur, Tower, Lampe, Stuhl. Kind `p_desk.screen` (Material `screen`), Marke `m_screen` |
| `p_safe` | Tresor 0,9 × 0,7 × 1,5 m, Tür als Teil `door` (Scharnier links), Marken `m_shelf_0..2` (Innenböden) |
| `p_chute` | Lieferschacht: kantiger gelb-schwarzer Stahlschacht von der Decke (Mündung 3,2 m hoch), Klappe als Teil `flap`. Marke `m_drop` (Mündung) |
| `p_chute_panel` | Schaltpult des Lieferschachts 0,9 × 0,6 × 1,4 m (Standfuß, Bedienfeld 24° schräg, Instrumentenbrücke). Teil `lever` (Ursprung im Drehgelenk, Props `axis = x`, `pull` = Winkel „gezogen“, positiv = Knauf zum Spieler), Teil `lamp` (Signalsäule, Materialien `prop_sig_g`/`prop_sig_y` mit Glow, das Spiel schaltet sie). Marken `m_lever` (Knauf), `m_lamp`, `m_stand` (Standplatz des Spielers) |
| `p_pegwall` | Ausstellungs-Lochwand 3,2 × 1,9 m im Rahmen. Marken `hook_0..11` (Mitte je Waffe, Waffe hängt parallel zur Wand) |
| `p_range` | Schießstand-Bahn: Kabine mit Ablage, Seitenwände, Kugelfang, Zielscheibe als Teil `target`. Marken `m_shooter`, `m_target` |
| `p_truck` | Eigener 4×4/6×6-Lkw (Front zeigt nach **+x**), Pritsche mit Bordwänden, Teile `wheel_<n>` (Ursprung Nabe, Prop `part = wheel`). Marken `bed_0..3` (Kistenplätze auf der Pritsche, 0/1 vorn), `light_l`, `light_r` |
| `p_shutter` | Rolltor-Panzer 3,6 × 3,6 m (Ursprung oben Mitte, hängt nach −z) |
| `p_neon` | Leuchtschild „CRATE & CALIBER“ (Text als Mesh, Material `neon`) auf Rückwand |
| `p_lamp` | Hallen-Pendelleuchte, Leuchtfläche `light_warm`, Marke `light_0` |

## bench.glb – Werkbank, Packplatz, Sammelkiste, Leergut-Rückgabe (`crate/blender/b_bench.py`)
Wie props.glb (Ursprung Mitte unten, Bedienseite −y, col-Quader). Inhalt und Marken stehen im Kopf von `b_bench.py`.
- `p_returns`: Leergut-Rückgabe, verzinkte Gitterbox 1,0 × 0,75 × 0,85 m (Kufen, gelbe Eckpfosten, Drahtgitter, Frontklappe 150° offen an Ketten),
  Schild „EMPTIES RETURN · LEERGUT · DEPOSIT“ mit Pfand-Band. Marken `m_in` (Einwurf oben, w/d), `m_pile` (Boden innen, w/d/h; dort stapelt
  `js/returns.js` die abgegebenen Tabletts). Aufgestellt an `spot_returns` (fehlt die Marke: westlich neben `spot_chute_panel`). Test: `tools/returns-test.mjs`.

## hall.glb – die Halle mit Hof
Wurzel `hall`. Innen ca. 32 × 22 m, Hallenboden z = 0. Statisch; Kollision über `col_*`-Quader (Prop `col = 1`).
Plätze als Marken (Kinder von `hall`, rz = Blickrichtung der Bedienseite):
`spot_spawn`, `spot_rack_1..6`, `spot_bench_1..2`, `spot_pack_1..3`, `spot_bay_1..3` (Lkw-Stellplatz: Pritsche zum Tor),
`spot_shutter_1..3` (Rolltor oben Mitte), `spot_desk`, `spot_safe`, `spot_chute`, `spot_pad` (Mitte Abladefläche, Prop `r`),
`spot_pegwall_1..2`, `spot_range`, `spot_neon`, `spot_chute_panel` (Schaltpult vor dem Südgeländer der Abladefläche), Lichter `light_*` (Props `color`, `power`, `kind = point|spot`).
Hallen-Ordnung (Vorschlag A, 02.12.2026; Marken-Liste in AUSBAU.md §5): Füll-/Bereitstellungs-/Leergut-/Recycling-Plätze, Packroboter `spot_packbot_<n>`,
Geheimraum-Rohbau hinter der Büro-Westwand (4,0 × 3,0 m, Tür in der 4-m-Wand; `spot_vault`, `spot_vault_door` mit Prop t, Öffnung 1,0 × 2,1 m; Innenausbau + Geheimtür `vault.glb`),
Teil `door_yard` = Blatt der Personentür zum Hof (Ursprung am Band, Prop `open` in rad, col-Kind dreht mit; `js/halldoor.js`), Müllcontainer `spot_dumpster` (Hof nördlich hinter dem Pflanzkübel, Rücken an der Nachbarwand, Front nach Osten), Putzecke `spot_sink`
(Südwand im Stichgang zwischen Werkstatt und Packplatz 3, Front nach Norden), Ereignis-Marken `spot_fusebox`, `spot_emerg_1..4`, `spot_radio_break`,
`spot_radio_office`, `spot_whiteboard`, `spot_catbed`, `spot_catbowl`, `spot_cake` (Lage siehe EVENTS-HALL.md).

## decor.glb – statische Deko in Welt-Koordinaten (`crate/blender/b_decor.py` + `b_decor_mid.py`)
- Wände/Ecken (Lounge, Pausenecke, Plakate, Graffiti, Kameras, Ventilatoren, Rohre) und seit 01.12.2026 die **Hallenmitte**: drei Inseln zwischen den Laufwegen
  (A Umschlagplatz mit Paletten/Munition/Waffenkisten, B Kleinwagen unter Plane, D Lkw-Werkstatt mit Motorkran/Reifen/Werkzeugwagen).
  Seit Vorschlag A (02.12.2026) stehen A und B mit Lagerfeuer und Kistenstapel auf der Nutz-Insel in Halle 2 (x −33,6…−22,4, y −4,4…2,8), D südlich der
  Bereitstellung (`moved()` in b_decor_mid.py dreht/verschiebt eine Insel samt Kollision).
- **Neon** als echte Röhren (`neon_bm`: Schriftkontur mit `bevel_depth`, ohne Füllung; `neon_line` für freie Formen): außen Giebel-Logo, OPEN-Ausleger, LOADING-Pfeile (Ost),
  Revolver + ARMS · PARTS · AMMO (Süd); innen ALL SALES / FINAL (Nord), CASH ONLY (Ost). Außen alles über z 4,6 (Hof-Sperrfläche `yard`).
- `check()` prüft: ≥ 0,8 m zu jeder nav-Kante, keine Spots/Bänder/Bauzäune, nicht in der Hallenhülle, Bodengruppen gegen `hall_free.json` (Rechtecke + Laufweg-Strecken mit Breite),
  ≤ 125 000 Dreiecke. Schräge Kollision in mehrere Stücke teilen (die Prüfung rechnet mit achsparallelen Hüllen). Danach `node crate/tools/compress.mjs crate/assets/decor.glb`.

## hands.glb – eigene Hände in der Ich-Sicht (`crate/blender/b_hands.py`, Spiel: `crate/js/hands.js`)
Zwei Arme (Wurzeln `fp_r`, `fp_l`; links = gespiegelt) in dunkelbrauner Lederjacke (Stauchfalten, Nähte, Ärmel-Reißverschluss) mit taktischen
Handschuhen (Knöchelschale mit Höckern und Lüftungsschlitzen, gesteppte Handrücken-Polster, Klett-Riegel mit Zuglasche, Handfläche/Fingerkuppen
sandfarben). Maße in three.js-Achsen: Finger nach −z, Handfläche nach −y, Daumen der rechten Hand nach −x; Teile unrotiert, Ursprung = Drehpunkt:
`upper` (Ellenbogen, Ärmel +z zur Schulter, 0,30 m + 16 cm Überstand) · `fore` (Handgelenk, Ärmel +z zum Ellenbogen, 0,27 m) · `hand` (Handgelenk)
mit `thumb1→thumb2`, `index1→index2`, `middle…`, `ring…`, `pinky…` (Glied 1 = Grundglied am Knöchel, Glied 2 = Mittel+Endglied). Beugen = Drehung um
lokales x (negativ = zur Handfläche). Das Spiel fasst die Teile je Material zu SkinnedMeshes zusammen (ein Knochen je Teil, starre Gewichte).
Budget ≈ 7 k Dreiecke je Arm. Fehlt die Datei, läuft das Spiel ohne Hände weiter.
Haltungen (`hands.js`): eine Waffe quer vor dem Körper (Mündung rechts) – linke Faust am Pistolengriff (Ursprung der Waffe), rechte Faust am
Vordergriff bzw. rechte Hand von unten um den Handschutz (Stelle per Strahl hinter `m_under`); Pistole nur links, rechte Hand locker. Kiste: beide
Hände an der Vorderkante, im Bild. Mopp (`c:mop`): beide Fäuste am Stiel, geradeaus schräg getragen, beim Blick nach unten Kopf am Boden
(Fransen x > .47 klappen am Gelenk flach), Ereignis `wipe` schwenkt ihn, `dip` stößt ihn zweimal auf und ab; Eimer (`c:bucket`): rechte Faust am Henkelgriff (y ≈ .43), hängt senkrecht.
Bedienen: E an allem, wofür die Hinweiszeile E zeigt → Zeigefinger zum Zielpunkt (`hands.poke`, aus `interact`). Verzehren (`consume`):
Becher/Dose/Flasche seitlich gegriffen zum Mund gekippt, Riegel/Tüte/Döner zweimal abgebissen, Pizza: ein Stück (eigenes Modell in `hands.js`,
Käse oben) flach auf der Hand zum Mund, Karton bleibt; Verbandskasten: rechte Hand hebt ihn vor die Brust, linke greift hinein; Zigarette/Zigarre (`v_cig`/`v_cigar`) zwischen
Zeige- und Mittelfinger mit Zügen; Dart: Pfeil (`v_dart`) zwischen Daumen und Zeigefinger, solange `consume.dartReady`, Wurf = `throw`.
Prüfung: `node crate/tools/hands-shots.mjs` → `HANDS OK`.
**Eigener Körper** (`js/egobody.js`): Figur `f_cust_1` aus `people.glb` (Jacke im Braun der Ärmel), Kopf und Arme aus (Kopf wirft nur Schatten);
beim Blick nach unten rückt sie leicht zurück und lehnt sich um die Füße zurück → Beine und Schuhe im Bild; Gürtel/Weste (`defense.js`) folgen.

## Physik (Rapier) – Kollisionsquader `col`
Das Spiel simuliert echte Physik (Ware fällt aus dem Schacht, stapelt sich, wird in Kisten geworfen, Kisten auf die Pritsche).
Jede feste Fläche, auf der etwas liegen oder an der etwas abprallen soll, braucht einen **unsichtbaren Quader**: Kind-Mesh
`<wurzel>.col_<n>` mit Prop `col = 1`, ein einfacher (auch gedrehter) Quader aus 8 Ecken (`box()` ohne Fase). Er gilt für Ware UND Spielfigur.
- `p_rack`: jeder Regalboden einzeln (3), die 4 Pfosten, Rückwand-Streben; Fächer nach vorn offen.
- `p_bench`: Platte, Beine/Unterbau als ein Quader, Lochwand, Schraubstock. `p_pack`: Palette + Tisch.
- `p_truck`: Pritschenboden, 3 Bordwände (hinten offen oder klappbar), Kabine, Fahrgestell. `p_safe`: Korpus als 5 Wände + Böden (innen hohl), Tür.
- `p_pegwall`, `p_desk`, `p_range`, `p_chute` (Schachtwände, damit Ware am Ende herausfällt), `p_lamp`: grobe Quader.
- `case_contract`: Boden + 4 Wände (hohl!) und Deckel (`case_contract.lid.col_0`, Kind des Deckels). Kleine Dinge (Mods, Munition, Bausätze, Koffer): ein Quader genügt, sonst nimmt das Spiel die Bounding Box.
- `hall`: `col_*` wie gehabt (Wände, Pfeiler, Geländer, Schwellen, Deko); Boden ist automatisch eine Ebene bei z = 0.
- Waffen brauchen keine `col`: das Spiel baut die Form aus den Bounding Boxes der Bauteile `w_<id>.<teil>`.
- **Fehlende `col` ergänzt das Spiel selbst** (`js/autocol.js`, beim Laden, ca. 0,3 s): jedes sichtbare, zusammenhängende Stück einer statischen
  Vorlage in Greifhöhe (0,12–2,0 m), das zu weniger als 55 % von vorhandenen `col` abgedeckt ist, bekommt einen gedrehten Quader `autocol`.
  Ausgenommen: Ware, bewegliche Behälter, Figuren, Fahrzeuge, Ereignisse, Waffenraum (`vault*`), Glas/Licht/Pflanzen/Schilder (Materialname).
  Eine Vorlage ganz ausnehmen: Prop `noAutoCol = 1` an der Wurzel oder an einem Teil. Besser bleibt eine echte `col` im Bauskript.
- **Sicherheitsnetz für Ware** (`js/rescue.js`): Ware, die unter den Boden fällt, in fester Geometrie steckt oder ruhend an einer Stelle liegt,
  die man von keinem begehbaren Punkt aus sehen/greifen kann (hinter Regalen, über Zäunen), wird an die nächste begehbare Stelle gelegt.
  Prüfung: `node crate/tools/qa-test.mjs [--report]` (Würfe/Ausschütten von ~2000 Standpunkten × 8 Richtungen, Hitbox-Abdeckung je Eckpunkt) → `QA OK`.
  Bildzeit je Grafikstufe und Ort: `node crate/tools/fps-test.mjs [--only=high] [--fixed]` → `FPS OK`.
- **Leistung (Stand 03.12.2026)**: Punktlichter außer Reichweite überspringt der Shader (`lightpool.js`, Bild unverändert, +20–30 % bei vielen
  Lampen). „Auflösung automatisch“ (Einstellung `autoRes`, alle Stufen an, `main.js autoRes`) senkt das Pixelverhältnis in 0,125-Schritten,
  wenn das Bild 2 s unter 48 fps liegt, und hebt es wieder, wenn es 4 s über 57 fps hält. Engpass auf Hoch ist die Pixelarbeit (Retina × 1,5),
  nicht die Zahl der Zeichenaufrufe (gemessen: Bündelzellen 12/24/40 m ohne Unterschied).
- **Schärfe (Stand 05.12.2026, Leon: „bei allen Grafikeinstellungen alles scharf, auch was weiter weg ist“)**: jede Stufe rendert in voller
  Bildschirmauflösung (Pixelverhältnis bis 2; die Automatik geht höchstens auf 75 %), Mittel/Hoch mit SMAA, ohne Retina zusätzlich MSAA 4× für die Szene (auf Retina gemessen ohne Gewinn; die Automatik schaltet es bei Rucklern zuerst ab),
  Filmkorn erst NACH SMAA (sonst flackern Säume an allen feinen Kanten), kein Randfarbsaum, kein Klemmen vor AgX (dunkelblaue Kantenpunkte),
  Lichtstrahlen ohne Punktraster (Versatz nur mit TAA), Raumdunst .0045/m, breite Bloom-Stufen schwach, Glas klar (Deckkraft .12),
  Texturen mit höchster anisotroper Filterung. Prüfung: `node crate/tools/sharp-shots.mjs [ordner] [--dpr=2]` → `SHARP OK`
  (Schärfe/Schleier je Entfernung gegen eine doppelt fein gerenderte Referenz, Flacker-Prüfung bei stillstehender Kamera).

## Packen (letzter Schritt nach jedem Blender-Export)
Alle GLBs werden zusätzlich mit EXT_meshopt_compression gepackt (verlustfrei, ca. −40 % Datei, −40 % Übertragung).
Nach dem Bauen: `node crate/tools/compress.mjs` (packt alle noch ungepackten crate/assets/*.glb; einmalig vorher `cd crate && npm install`).
Bauskripte, die eine GLB nach dem Export noch mit gltf-transform bearbeiten, müssen das VOR dem Packen tun.
Das Spiel liest beides (gepackt und ungepackt).

## Lightmaps (vorberechnetes indirektes Licht) – hall, hall2, lab, shop
Nach jedem Neubau einer dieser vier GLBs (Bauskript + Packen) die Lightmaps neu backen, sonst fehlt die zweite UV:
```
node crate/tools/gi.mjs all            # prep → Blender (crate/blender/bake_gi.py, Cycles/Metal) → apply; ~30–40 min
node crate/tools/gi-shots.mjs          # Vorher/Nachher-Bilder nach work/crate-gi/, endet mit GI OK
```
- `bake_gi.py` legt je Datei ebene Stellvertreter-Rechtecke vor Wände/Böden/Decken (Gruppen nach Achse und Ebene), packt sie in
  einen Atlas (hall 2048², sonst 1024²) und backt getrennt: `sky` (Himmel direkt+indirekt), `sun` (Sonne nur indirekt),
  `lamp` (Lampen-Bounce), `night` (Außenlampen, nur hall). Alle Flächen der Empfänger bekommen die UV ihres (nächsten) Rechtecks.
- `gi.mjs apply` schreibt nur `TEXCOORD_1` in die vorhandenen GLBs (Knotenliste wird verglichen, Marken/col/Props bleiben),
  Karten als JPEG nach `crate/assets/gi/`, Liste `crate/assets/gi.json`. Empfänger-Regeln: `receiver()` in `bake_gi.py`.
- Im Spiel: `js/gi.js` mischt die Kanäle je Tageszeit/Ausbau zu einer Lightmap je Datei (Grafik-Schalter `gi`).

## woodcrate.glb – Holzkisten mit Füllplatz (Bauskript `blender/b_woodcrate.py`, Logik `js/woodcrate.js`)
| Name | Inhalt / Marken |
|---|---|
| `wcrate_w` | Waffenkiste (5 Waffen), außen 1,30 × 0,52 × 0,98 m (B × H × T), Innenraum 1,22 × 0,34 × 0,90 m. Kufen mit Gabeltaschen nach vorn (+z, Stapler und Hubwagen), Teil `lid` (Drehpunkt hinten oben, Achse x). Marken `m_inside`, `m_fork`, `m_grip_l/r`, `m_label`, `m_top` |
| `wcrate_a` | Munitionskiste (12 Schachteln jeder Sorte), außen 0,86 × 0,62 × 0,62 m, Innenraum 0,78 × 0,44 × 0,54 m, sonst wie `wcrate_w` |
| `wcrate_mark_w/a` | Bodenmarkierung des Füllplatzes (12 cm Rand, 0,9 m Anfahrfeld vorn), Marke `m_sign` |
| `wcrate_sign_w/a` | Schild „WEAPON CRATES“ / „AMMO CRATES“ hinter dem Füllplatz |

Füllplätze kommen aus den Hallen-Marken `spot_fill_w` / `spot_fill_a` (lokale +z = Vorderseite zum Bedienweg), ohne Marke aus `FILL[k].def` in `js/woodcrate.js`.
Kistenlager (Ausbau `cratestore`): Kisten der passenden Art rasten auf `spot_crate_<w|a>_<n>` ein (≤ 0,45 m / 26° daneben, Boden- oder Stapelhöhe,
Prop `stack` = höchstens so viele übereinander) und werden feste Körper; untere Kisten bleiben zu. Ersatz am Füllplatz, solange weniger als 3 leere
Kisten je Art herumstehen. Darstellung: je Art und Teil-Mesh ein InstancedMesh (Waffenkiste 18 Teile / ~16 400 Dreiecke, Munitionskiste 21 / ~15 000) –
Zeichenaufrufe hängen nicht von der Kistenzahl ab (`woodcrate.stats()`).

## recycle.glb – Recycling-Station (Bauskript `blender/b_recycle.py`, Logik `js/recycle.js`)
`p_recycle`: Schredder mit Einwurftrichter (Gummilamellen, Warnstreifen), Schneidkammer mit Sichtfenster und zwei Messerwalzen, Bedienpult
(Not-Aus, Display, Taster), Motor hinten, Schild „RECYCLING · SCRAP“ / „Wertstoffe · Metall“, Rutsche mit Pendelklappe in eine Gitterbox für Schrott,
Kabel, Ölflecken, Rost, Gebrauchsspuren, AO (~19 600 Dreiecke, 1,63 × 1,43 × 1,74 m, Vorderseite −y in Blender). Materialien mit Präfix `rcy_`.
- Teile (`part`, Drehpunkt; die Engine animiert): `roll_l` / `roll_r` (Walzen, `axis=y`, `dir=±1`), `flap` (Pendelklappe, `axis=y`, `open`),
  `beacon` (Rundumleuchte, `axis=z`, Glühlampe `rcy_bulb`), `scrap` (Schrotthaufen in der Gitterbox, hebt sich mit dem Füllstand).
- Marken: `m_in` (Trichteröffnung, `w`/`d`/`h` → geworfene Ware darin wird verwertet), `m_stand` (Bedienplatz), `m_out` (Rutschenmündung, Staub),
  `m_win` (Sichtfenster, Funken), `m_bin` (Gitterbox, `w`/`d`/`h`), `light_warn` (Punktlicht der Warnleuchte, `color`, `power`).
- 13 col-Quader (Gehäuse, Motor, Pult, Gitterbox, Rutsche, Trichterboden + 4 schräge Trichterwände, Schild, Leuchtenmast).
Platz: Hallen-Marke `spot_recycle` (lokale +z = Bedienseite); ohne Marke relativ zu `spot_bench_1` (heute (0, 0, 9), Rückseite zur Nordwand
vor der Kabeltrommel). Von Anfang an da, kostenlos (kein Ausbau). Test: `node crate/tools/recycle-test.mjs`.

## consume.glb – Konsumgüter & Pausenecke (Bauskript `blender/b_consume.py`, Logik `js/consume.js`, Regeln `CONSUME.md`)
37 Modelle, ~76 700 Dreiecke, volle Detailstufe (Fasen, Kratzer, Aufkleber, Kleinteile, AO), Vorderseite −y in Blender, Ursprung unten Mitte.
- Stationen: `p_vend_cig` (Zigarettenautomat, Klappe `flap`, Leuchtschild), `p_vend_drink` / `p_vend_snack` (Glasfront, Ausgabeklappe `flap`, Innenlicht),
  `p_coffee` (Marken `m_cup`, `m_steam`), `p_water` (Teil `water` = Füllstand), `p_fridge` (Glastür `door`, Band rechts, `open` +1,6; 12 Shakes `s_0..11`),
  `p_firstaid` (Wandschrank, Ursprung hinten, Tür `door`, `kit_0..3`, `pill_0..3`), `p_humidor` (Deckel `lid`, Zigarren `c_0..9`), `p_whisky` (Tablett, Flasche mit
  Füllstand `fill`), `p_gum` (Thekendisplay, `g_0..11`), `p_dartboard` (Scheibe mit Sektoren/Draht, Lampe, Ablage mit Pfeilen `d_0..2`; Marke `m_face` = Scheibenmitte,
  `r` = Radius), `p_scooter` (Lieferroller, Räder/Lenker/Box als Teile), `p_moto_helmet` (Kurierhelm).
- Waren (Wurzel `food_<id>` / `refill_<id>`, Maße wie `data.js` CONSUME/REFILL): 14 Portionen, 5 Nachfüllsets. Ansicht: `v_cig`, `v_cigar` (Teil `ember`), Pfeile `v_dart`, `v_dart_b`, `v_dart_y` (Spitze im Ursprung, Körper entlang +y).
Plätze (Hallen-Marken in `b_hall.py`): `spot_fridge` (Westwand, Front nach Osten), `spot_coffee` (kurze Küchenzeile), `spot_water`, `spot_vend_cig/drink/snack`
(Nordrand, Rücken bei y −0,62 vor der Abladefläche, Freihaltefläche `break_vend` davor), `spot_dartboard` + `spot_oche` (Südrand, Freihaltefläche `dart_lane`),
`spot_whisky` (Büro-Sideboard), `spot_firstaid` (Werkstattgitter am Fußweg Süd); Humidor auf der Vault-Marke `m_humidor`, Kaugummi neben `spot_shop_counter`.
Test: `node crate/tools/consume-test.mjs` → `CONSUME OK`.

## vault.glb – geheimer Waffenraum hinter dem Büro (Bauskript `blender/b_vault.py`, Logik `js/vault.js`)
Zwei Wurzeln, beide Ursprung Mitte unten, lokale +y (Blender) = Richtung Tür bzw. ins Büro.
| Wurzel | Inhalt |
|---|---|
| `vault` | Raum-Ausbau 4,0 × 3,0 × 2,6 m (Verkleidung 2,5 cm vor dem Rohbau): zwei abschließbare Glas-Waffenschränke (Teile `cab<i>_wl/wr`, Marken `hook_0…7` = Reihen), Regal für Munition/Mods (`slot_<ebene>_<i>`), Geldkäfig mit Palette (`m_cash`), Westenständer (`vest_0…3`), Putzecke mit Tisch und Kisten (`box_lid_*`), Leuchten (`light_vault_0/1`). Teil `shell` (Rohbau-Wände/Decke) nur im Ersatzplatz. col-Gruppen `wall`, `ceil`, `cab0/1`, `shelf`, `cage`, `vest`, `bench` |
| `vault_door` | Geheimtür als Bücherregal 1,0 × 2,1 m: `reveal` (Laibung, wird auf die Wandstärke skaliert), `casing_o`/`casing_v` (Zarge außen/innen, innen mit Schaltkasten), `leaf` (Regal-Türblatt, dreht um z, Marke `hinge`) mit Kindteil `book` (Schalter-Buch, kippt um x, Marke `m_book`), `lever` (Hebel innen, Marke `m_lever`) |

Aufstellung an den Hallen-Marken `spot_vault` (Raummitte Boden, +z zur Tür) und `spot_vault_door` (Mitte der Öffnung, +z ins Büro); ohne Marken
Ersatzplatz südlich der Bürowand (`FB` in `js/vault.js`, mit eigener Hülle, Loch in Wand-Kollision und Wandgrafik per Clipping). Test: `tools/vault-test.mjs`.

## events_hall.glb – Hallen-Ereignisse (Bauskript `blender/b_events_hall.py`, Logik siehe `EVENTS-HALL.md`)

Die Tiere (Tauben und Katze) sind keine Modelle, sondern animierte Code-Figuren in `js/animals.js`.

| Name | Inhalt / Teile / Marken |
|---|---|
| `p_fusebox` | Sicherungskasten an der Wand. Ursprung: Boden an der Wandfläche, Kasten 1,12–1,92 m hoch. Teile `door` (Scharnier links) und `lever` (Hauptschalter). Marken `m_lever`, `m_led`, `m_stand` |
| `p_emerg` | Notleuchte (Wandkasten, zwei Strahler, Fluchtweg-Piktogramm), Marke `light_0` |
| `p_radio` | Kofferradio. Teile `dial` und `antenna`, Marken `m_lcd` (Display, Spiel schreibt den Sender drauf) und `m_spk` |
| `p_whiteboard` | Wandtafel 1,2 × 0,8 m (Unterkante 1,0 m). Marke `m_board`: Fläche für die Notiz-Textur |
| `p_catbed` / `p_catbowl` | Katzenkorb (Marke `m_lie`) und Doppelnapf (Marken `m_food`, `m_water`) |
| `p_cake` | Geburtstagstorte mit 6 Kerzen, Marken `m_flame_0..5` |
| `p_hardhat` / `p_clipboard` | Helm und Klemmbrett des Prüfers |
| `x_rubberchicken` / `t_bucket` | Waren `x:rubberchicken` (Gummihuhn) und `t:bucket` (Auffangeimer, eigenes Modell) |

**Hallen-Marken** (`hall.glb`, seit dem Hallen-Umbau gesetzt; die Ersatzplätze im Code greifen nur noch ohne Marke, Tabelle in `EVENTS-HALL.md`).
Die Ausrichtung ist bei allen gleich: lokale +z zeigt in den Raum.

- `spot_fusebox`: Sicherungskasten, Boden an der Wand
- `spot_emerg_1..4`: Notleuchten, Befestigungspunkt an der Wand
- `spot_radio_break`, `spot_radio_office`: Radios, Unterseite auf Tisch bzw. Regal
- `spot_whiteboard`: Boden an der Wand. Ein freies Wandstück ≥ 1,3 m im Pausenraum; der Ersatzplatz liegt über der Küchenzeile und ist auf 80 % verkleinert
- `spot_catbed`, `spot_catbowl`: Boden im Pausenraum
- `spot_cake`: Tischplatte im Pausenraum

## hdecor.glb – Deko zum Selbst-Aufstellen (Bauskript `blender/b_hdecor.py`, Logik `js/hdecor.js`, Laptop „Gestalten“)
Wurzel `hd_<id>`, Props `kind` (`floor` = Ursprung Mitte Unterseite, `wall` = Ursprung Mitte der Rückseite an der Wand, Stück ragt nach −y),
`w`, `d`, `h` (Maße fürs Platzieren), `noAutoCol = 1` (alle `col` im Skript), Teppich zusätzlich `flat = 1` (keine Kollision, begehbar), Banner `top` (Stange über dem Ursprung).
Vorderseite −y. Prüfung im Skript: Wandstücke ragen nicht hinter y = 0, Bodenstücke nicht unter z = 0, ≤ 14 k Dreiecke je Stück.
| Name | Inhalt / Teile / Marken |
|---|---|
| `hd_plant` | Monstera am Kokosstab (Schnur, Hauptstamm mit Knoten, Luftwurzeln) im Betonkübel mit Wulstrand, Untersetzer, Mulch und Kiesel; 12 Blätter mit Buchten, Schlitzen und Mittelrippe an gebogenen Stielen, gerolltes neues Blatt, Pflanzstecker, abgefallenes Blatt |
| `hd_sofa` | Chesterfield-Ledersofa: Rollarmlehnen mit Knopfheftung, 3 Sitz- und Rückenkissen mit Keder, Abrieb, gedrechselte Füße, Wolldecke mit Streifen |
| `hd_table` | Palettentisch auf 4 Lenkrollen, Glasplatte auf Gummipuffern, Nagelköpfe, Magazine, Becher, Aschenbecher, Spielkarten |
| `hd_coffee` | Stahlschrank mit Butcher-Block-Platte, Siebträgermaschine (2 Brühgruppen, Manometer, Dampflanze, Tassenwärmer), Mühle, Kännchen, Kreidetafel |
| `hd_vending` | Getränkeautomat: Warenschacht als Hohlraum mit 5 Fächern, je 2 Reihen Flaschen/Dosen mit Etikett, Förderspiralen und Preisschildern, Leuchtkopf „ICE COLD“, Seitendekor, Deckel mit Lüftung, Tastenfeld, Anzeige, Münz-/Scheineinwurf, Ausgabeklappe. Marke `light_glow` |
| `hd_arcade` | Spielautomat „OVERDRIVE“ (eigener Entwurf): Seitenwände mit T-Profil und Blitzstreifen, Pixelbild, Joystick, Tasten, Münztür, Leuchtkopf. Marke `light_glow` |
| `hd_bag` | Boxsack-Ständer mit Hantelscheiben, Mast, Ausleger, Handschuhe; Teil `bag` (Ursprung = Aufhängung, schwingt nach Schlag) |
| `hd_trophy` | Pokalvitrine mit Glastüren, Glasböden, LED-Leiste, Filzrückwand; Teile `t0`…`t11` (je Erfolg einer sichtbar). Marke `light_glow` |
| `hd_rug` | Teppich 2,4 × 1,6 m mit Bordüre, Medaillon, Eckmotiven, Fransen (`flat`) |
| `hd_clock` | Wanduhr: Gehäuse, Zifferblatt mit 60 Strichen und Ziffern, Lünette, Glas; Teile `hand_h`, `hand_m`, `hand_s` (axis y, Spielzeit) |
| `hd_dart` | Dartscheibe im Schrank mit offenen Türen (Kreidetafeln), 20 Segmente, Doppel/Triple, Draht, 3 Pfeile |
| `hd_poster` | Poster „SAFETY – ALWAYS ON“ (eigenes Motiv) im Alurahmen hinter Glas |
| `hd_banner` | Banner an Messingstange mit Wandhaltern und Fransen; Tuchvorderseite Material `hd_banner` (das Spiel legt das Firmenlogo darauf, UV planar) |
| `hd_neon` | Neonschild: Pistole aus gebogenen Röhren (Umriss, Schlittenfuge, Abzug, Spann- und Griffrillen, Mündungsblitz), „OPEN“ als Röhrenbuchstaben im Rahmen, Acrylplatte mit runden Ecken, Röhrenhalter, Trafo mit Typenschild, Zugschalter, Kabel. Marke `light_glow` |
Prüfung im Spiel: `node tools/decor-test.mjs` → `DECOR OK`.

## cars.glb – fahrbare Luxusautos (Bauskript `blender/b_cars.py`, Logik `js/cars.js`, siehe `EMPIRE.md` Phase 3)
Wurzeln `car_coupe`, `car_muscle`, `car_suv`, `car_hyper`; Front +x (Blender), Boden z = 0. Lädt nicht mit dem Spielstart, sondern bei Bedarf (`assets.loadFile('cars')`); autocol überspringt die Datei.
Props der Wurzel: `kind = car`, `id`, `name`, `plate`, `cost`, `wheelbase`, `track`, `track_r`, `wheel_r`, `wheel_r_r`, `drive` (rwd/awd), `doors` (swing/gull).
| Teil / Marke | Bedeutung |
|---|---|
| `body`, `glass` | Karosserie, Scheiben (statisch, im Spiel gebündelt je Auto) |
| `col_0…` | Kollisionsquader der Karosserie (Abfragen im Spiel ab 12 cm Höhe) |
| `wheel_0…3` | `part = wheel`, `axis = y`, `radius`, `idx`, `steer` (1 = vorn), `drive`; eigenes `col_0` |
| `brake_0…3` | `part = brake_<i>`, `wheel`, `steer` – Bremssattel lenkt mit, rollt nicht |
| `steer` | Lenkrad, dreht um seine lokale Säulenachse |
| `door_l`, `door_r` | `part`, `axis` (z Drehtür, x Flügeltür), `open` (rad, aus der GLB gelesen; Stiletto X ±1,75), `kind`; Kinder `col_0`, `glass` |
| `light_head_l/r` | Scheinwerfer (`aim`, `angle`, `power`) |
| `light_tail_l/r` | Rücklicht (Punkt, rot) – Bremslicht/Rückfahrlicht sitzen daneben |
| `m_seat`, `m_eye`, `m_exit_l`, `m_exhaust_*` | Fahrersitz, Augpunkt der Cockpit-Kamera, Aussteigepunkt links (rechts gespiegelt), Auspuff |
Leuchtenmaterialien: `car_led` (Tagfahr-/Scheinwerfer), `car_tail` (Rück-/Bremslicht, 3. Bremsleuchte), `car_refl` (hintere Segmente = Rückfahrlicht im Spiel), `car_amber`, `car_lens`.

