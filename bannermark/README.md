# Bannermark

Echtzeitstrategie in 3D (Draufsicht, Low Poly): Dorf aufbauen, durch sechs Zeitalter aufsteigen, Heere führen, Mauern und Burgen einreißen. Allein gegen bis zu 7 Computergegner oder mit Freunden über einen Link.
Statische Seite ohne Build und ohne eigenen Server (Three.js 0.170 per Importmap), Deutsch/Englisch, Maus, Tastatur und Touch. Name, Modelle, Karten, Klänge und Texte sind eigen; übernommen ist nur das Spielprinzip des Genres. Grafik: helle Low-Poly-Modelle auf leicht strukturiertem Boden, schmale Trampelpfade, ab der Bannerzeit Kopfsteinpflaster, ab der Kaiserzeit Laternen, in der Dampfzeit Gehsteige.

## Spiel
- **Rohstoffe:** Nahrung, Holz, Gold, Stein. Was ein Siedler sammelt, zählt sofort; nahe am passenden Lager geht es schneller (in den Regeln auf „Zum Lager tragen“ umstellbar). Vorkommen sind endlich, weiter draußen liegen größere, oft bewachte.
- **Zeitalter:** Lagerzeit → Säulenzeit → Burgenzeit → Bannerzeit → Kaiserzeit → Dampfzeit. Der Aufstieg ist ein Großes Werk, je Stufe eines von dreien (Wirtschaft, Heer, Schutz) mit bleibendem Vorteil. Kaiserzeit: Reichsbank, Große Akademie, Sternfeste; Dampfzeit: Große Fabrik, Glaspalast, Geschützwerk. Dörfer sehen in beiden Zeitaltern anders aus (Putz und Schiefer, dann Ziegel, Schornsteine und Wassertanks, je Volk in seiner eigenen Bauweise). Schmiede und Truppenstufen gehen bis V.
- **Völker (14):** Aldermark, Sonnharen, Frostgard, Glutmoor, Weitgras, Grünstrom, Jadehöh, Sturmküste, Römer, Spartaner, Samurai, Karthager, Osmanen, Zulu. Je drei Boni, eigenes Gebäude, eigene Einheit, eigene Bauten in jedem Zeitalter; einige mit eigenen Formationen (Schildkröte, Dreifache Schlachtreihe, Schildring, Schildkeil, Phalanx, Schildburg …).
- **Gebäude:** dazu Vorposten, Wirtshaus (Söldner, Gerüchte), Viehweide, Windmühle, Brunnen, Leuchtturm, Pulvermühle, Spieße, Fußangeln, Fallgruben, Bolzenfallen, Rollstämme, Sprengfässer (alle ausrichtbar und ausbaubar, außer dem Fass ohne Richtung). Wohnhaus und Wachturm lassen sich ausbauen, Mauern laufen gerade in jedem Winkel, Tore schließen auch in schrägen an, Schützen stehen auf Mauern, Tore öffnen von selbst für eigene und verbündete Truppen.
- **Wasser:** Hafen, Fischer, Transport- und Kriegsschiffe, Brücken.
- **Heimatstadt:** Sammeln, Bauen und Kämpfen bringt Erfahrung; jede volle Leiste schenkt eine Lieferung aus dem eigenen Stapel von 12 Karten.
- **Welt:** Tag und Nacht mit Fackeln, Unwetter, Hochwasser, Waldbrand, Wölfe, Plünderer, versteckte Schätze und Banditen (alles in den Regeln einstellbar).
- **Truppen:** Speer > Reiter > Schützen > leichtes Fußvolk; Schildkämpfer, Armbrust, Heiler, Bannerträger; Ramme, Katapult, Speerschleuder, Blide; später Musketiere, Plänkler und Kanonen; in der Kaiserzeit Gardist (hält Reiter und leichtes Volk auf), Kürassier (überrennt Schützen und Geschütze) und Haubitze (Bogenschuss in dichte Haufen und Gebäude); in der Dampfzeit Repetierschütze (schnelle Schüsse, wenig Panzerung), Drehkanone (Dauerfeuer gegen Fußvolk, kaum Wirkung an Gebäuden) und Panzerdampfer (Breitseite). Speerträger halten auch Kürassiere auf. Formationen, Gruppen auf 1–9 und 0, Haltung, Streife, Besatzung, Glocke, Händler, Markt, Forschung, Veteranenstufen.
- **Sieg:** alle Haupthallen, Burgen und Großen Werke der Gegner zerstören · alle Marksteine 7 Minuten halten · Himmelsbanner 8 Minuten verteidigen (beides abschaltbar).
- **Anhöhen und Schluchten:** Auf elf der 17 Karten liegen ebene Hochflächen mit Felswänden und Rampen, dazwischen Schluchten. Oben kann man bauen und kämpfen, hinauf geht es nur über die Rampen (dort stehen höchstens Mauern, Tore und Fallen). Wer oben steht, sieht zwei Felder weiter, schießt weiter und trifft 20 % härter; Schüsse von unten richten 15 % weniger an; Nahkampf geht nicht über die Kante. Schalter `relief` in den Regeln (Standard an). Ohne `cfg.relief` muss `generate()` Byte für Byte die alte Karte liefern (alte Spielstände, `assets/demo.bin`); das prüft `features.mjs` mit Prüfsummen.
- **Neue Partie:** Karte (17), Größe, Landschaft (Sommer, Herbst, Winter, Steppe, Regenwald), Kartennummer, Volk/Team/Farbe/Stufe je Platz, Startvorrat, Schonfrist, Karte erkundet, Anhöhen und Schluchten, Siegbedingungen, **Cheats erlauben** (Standard aus; nur dann gibt es im Spiel die Cheat-Leiste, der Computer cheatet nie).
- **Physik:** Jede Figur hat einen Körper. Niemand läuft durch Wasser, Fels, Wald, Häuser oder fremde Tore; über Flüsse geht es nur an Furten, über Brücken oder mit Schiffen. Gebäude nehmen sichtbar Schaden, brennen und stürzen ein; durch die Bresche kann man durch.

## Mehrspieler
„Mit Freunden spielen“ → „Partie eröffnen“ → Link schicken. Bis 8 Völker, gemischt mit Computergegnern. Jeder Browser rechnet dieselbe Welt; der Gastgeber gibt alle 0,2 s die Reihenfolge der Befehle vor (Lockstep). Prüfsummen alle 5 s; weicht jemand ab, gleicht der Spielstand des Gastgebers ab. Geht ein Gast, übernimmt der Computer; mit demselben Tab kann er wieder einsteigen. Geht der Gastgeber, spielt jeder für sich gegen den Computer weiter. Verbindung direkt zwischen den Browsern (PeerJS); in streng gefilterten Netzen kann sie scheitern. Netzpartien werden nicht gespeichert.

## Dateien
| Datei | Inhalt |
|---|---|
| `js/data.js` | alle Zahlen und Namen: Einheiten, Gebäude, Völker, Große Werke, Forschung, Karten, KI-Stufen |
| `js/sim.js` | Spiellogik, 10 Takte/s, ohne DOM und ohne Zufall/`Math.sin` (muss überall gleich rechnen). Änderungen nur über `act(spieler, befehl)` |
| `js/path.js`, `js/mapgen.js`, `js/relief.js`, `js/ai.js` | Wege · Karten aus der Kartennummer · Anhöhen, Rampen und Schluchten · Computergegner |
| `js/session.js`, `js/net.js`, `js/store.js` | Takt, Lockstep, Lobby · PeerJS und lokaler Testkanal (`?net=local`) · Spielstände (`bannermark.`, gepackt) |
| `js/events.js`, `js/home.js` | Ereignisse der Welt · Heimatstadt und Lieferungen |
| `js/view.js`, `assets.js`, `terrain.js`, `cliffs.js`, `flora.js`, `roads.js`, `light.js` | 3D-Ansicht, Laden und Materialien, Gelände, Felswände, Pflanzen, Wege, Tageslicht |
| `js/figs.js`, `pose.js`, `walls.js`, `field.js`, `fx.js`, `gore.js`, `bars.js` | Figuren und Haltungen, Mauern, Felder, Effekte, Blut, abgetrennte Glieder (`_sever`, Schnitt durch den Rumpf über `CUT` in figs.js, nur bei Blut „Voll“) und Trümmer, Lebensanzeigen |
| Fallen | Daten `face`, `lane`, `trap` in `data.js` (Ausbau in `UPS`), Logik `_snare`/`_sprung` in `sim.js`: `b.dir` = Blickrichtung in Achteln (`D8`), `b.sp` = Takt des Auslösens. Bild `_sprung`/`lane` in `view.js`, Zielen und Drehen in `input.js` (`dirs`, `hold`, `turn`), Modelle in `blender/civic.py` |
| `js/ruin.js` | Gebäude zerfallen: Würfel mit fester Bruchgrenze, Löcher im Shader (`STAIN[3]` in `figs.js`, dieselbe Rechnung), fallende Stücke `_chunk`/`_bits` in `view.js`. Fackeln und Feuer in der Logik: `TORCH`, `_torch`, `_kindle` (`b.he` = Größe des Feuers) in `sim.js` |
| `js/input.js`, `plan.js`, `ui.js`, `menu.js`, `city.js`, `minimap.js`, `spots.js`, `icons.js`, `lang.js` | Bedienung, Bauvorschau, Leiste, Menü, Heimat-Fenster, Minikarte, Hinweise, Symbole, Texte `[de, en]` |
| `js/audio.js`, `hear.js`, `sounds.js`, `voices.js` + `assets/*.mp3` | Klang: Geräusche und englische Rufe, einmalig mit ElevenLabs erzeugt (`tools/sounds.mjs`, `tools/voices.mjs`, Schlüssel nur aus der Umgebung). Im Spiel wird nichts nachgeladen |
| Figuren je Volk | `blender/tracht.py` = Baukasten (Vorlage je Einheit, Trachtenteile), `volk_a.py`, `volk_b.py`, `volk_c.py` = eine Tracht je Volk. Namen `u_<einheit>_f<volk>`, zweite Stufe mit `_1`, liegen in `assets/n<volk>.glb`. Gardist, Repetierschütze und Kürassier baut `spaet.py` aus denselben Trachten; sie liegen in `assets/l<volk>.glb`. Auswahl in `unitModel` (`view.js`), Schiffsbesatzung `CREW` (`pose.js`). Gelenke wie bei den alten Figuren lassen; `features.mjs` prüft, dass keine Figur fehlt oder doppelt ist |
| Verbesserungen sieht man | `js/gear.js` legt Ausrüstung über die Figuren: Schmiede `plate` → Panzer, `mail` → Halsschutz und Schurz, `melee`/`shot` → Farbe der Waffe (`BLADE` in `figs.js`), Truppenstufe `p.up` → Umhang, Fahnen, Pferdedecke, beim Elefanten Decken und Schilde, beim Kriegsschiff Wimpel und Heckbanner. Modelle `k_<art>_<stil>_<1–5>` aus `blender/ruestung.py` in `assets/gear.glb`; Stil je Volk in `STIL` (Stahl, Bronze, Lamellen, Fell und Perlen) |
| Späte Zeitalter | `js/late.js` setzt die Gebäude der Kaiser- und Dampfzeit beim ersten Anzeigen zusammen: altes Modell + Anbau `l4_<name>` (+ `l5_<name>`), dazu neue Dach- und Wandfarben je Volk in `SKIN`. Anbauten in `blender/annex.py` (`assets/l<volk>.glb`, erst ab der Bannerzeit geladen), Große Werke, Geschütze und Dampfer in `blender/late.py` (`assets/late.glb`). Wer ein Grundgebäude ändert, baut danach die Gruppe `l<volk>` neu |
| `blender/*.py` → `tools/pack.mjs` → `assets/*.glb` | Modelle: `Blender -b --factory-startup --python bannermark/blender/build_all.py`, dann `node bannermark/tools/pack.mjs` |

## Prüfen
- `node tools/physics.mjs` → `PHYSICS OK` (Hindernisse, Furten, Tore, Zerstörungszeiten, Gedränge, gleicher Ablauf, Laden, Cheat-Sperre)
- `node tools/features.mjs` → `FEATURES OK` (Karten, Anhöhen und Schluchten, Völker, Formationen, Ereignisse, Schätze, Heimat, Schiffe, Aufstieg bis in die Dampfzeit, Konter der späten Truppen, ältere Spielstände)
- `node tools/play.mjs <ordner>` → `PLAY OK` (Bedienung im Browser, Cheats an/aus, Speichern, Handy, Netzspiel zu zweit; lautlos)
- `node tools/mass.mjs` → `MASS OK` (Rechenzeit großer Schlachten), `node tools/mass.mjs spiel 600 8` (wie groß Heere und Schlachten in echten Partien je Armeegröße werden; `HOSTS` in `js/data.js`)
- `node tools/ladder.mjs 8` → `LADDER OK` (jede KI-Stufe schlägt die darunter), `node tools/nations.mjs 12` (Siegquoten der Völker), `node tools/duel.mjs karten` (jede Karte wird entschieden)
- `node tools/shots.mjs <ordner> '[["name","min=14&f=0,1&hour=.45","__v.zoom=30",2500]]'` (Bilder einer KI-Partie ohne Bedienung, meldet Konsolenfehler)
- Nach Änderungen an Logik oder Daten `node tools/demo.mjs` (Partie hinter dem Menü) und bei neuem Speicherformat `VERSION` in `sim.js` erhöhen. `tools/stage.html?min=12&seed=1` zeigt eine KI-Partie ohne Bedienung.

## Was es (noch) nicht gibt
Kampagne und Filmszenen, Ranglisten, Zuschauer- und Wiederholungsmodus.
