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
- Budget: Waffe 2–6 k Dreiecke, Mod 0,3–1,5 k, Möbel 1–8 k, Halle gesamt ≤ 250 k.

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
  `m_optic` (Oberseite Schiene, wo der Fuß der Optik sitzt), `m_muzzle` (Mündungsspitze, Richtung +x),
  `m_under` (Unterseite Handschutz, Mitte der Schiene), `m_side` (linke Seite des Handschutzes, −y-Fläche), `m_mag`.
  Waffen ohne `mag`-Mount, aber mit Magazin (z. B. Vex P9) bekommen trotzdem `m_mag` + `.mag`-Teil, wenn sie ein Magazin haben.

## mods.glb – Mods, Munition, Bausätze, Kisten, Wertsachen
- Mods: Wurzel `mod_<id>` (alle aus MODS). Ursprung = Befestigungspunkt:
  optic → Mitte Unterseite des Fußes (Optik ragt nach +z, Okular hinten −x);
  muzzle → hinterer Gewindeanfang, ragt nach +x; under → Mitte Oberseite, hängt nach −z;
  side → Mitte der Anlagefläche, ragt nach −y; extmag/drum → Mitte Oberseite (wird in `m_mag` gesteckt), hängt nach −z.
- Munition: Wurzel `ammo_<id>` (alle aus AMMO), Ursprung Mitte Unterseite. Je Kaliber eigenes Aussehen
  (Karton-Schachteln mit farbigem Band, olive Munitionsdosen mit Schablonenschrift-Band, Schrot-Schachtel, große .50-Dose, 40-mm-Kiste).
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

## hall.glb – die Halle mit Hof
Wurzel `hall`. Innen ca. 32 × 22 m, Hallenboden z = 0. Statisch; Kollision über `col_*`-Quader (Prop `col = 1`).
Plätze als Marken (Kinder von `hall`, rz = Blickrichtung der Bedienseite):
`spot_spawn`, `spot_rack_1..6`, `spot_bench_1..2`, `spot_pack_1..3`, `spot_bay_1..3` (Lkw-Stellplatz: Pritsche zum Tor),
`spot_shutter_1..3` (Rolltor oben Mitte), `spot_desk`, `spot_safe`, `spot_chute`, `spot_pad` (Mitte Abladefläche, Prop `r`),
`spot_pegwall_1..2`, `spot_range`, `spot_neon`, `spot_chute_panel` (Schaltpult vor dem Südgeländer der Abladefläche), Lichter `light_*` (Props `color`, `power`, `kind = point|spot`).

## decor.glb – statische Deko in Welt-Koordinaten (`crate/blender/b_decor.py` + `b_decor_mid.py`)
- Wände/Ecken (Lounge, Pausenecke, Plakate, Graffiti, Kameras, Ventilatoren, Rohre) und seit 01.12.2026 die **Hallenmitte**: drei Inseln zwischen den Laufwegen
  (A Umschlagplatz mit Paletten/Munition/Waffenkisten, B Kleinwagen unter Plane, D Lkw-Werkstatt mit Motorkran/Reifen/Werkzeugwagen).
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
