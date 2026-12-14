# Bannermark

Echtzeitstrategie in 3D (Draufsicht, Low Poly): Dorf aufbauen, durch vier Zeitalter aufsteigen, Heere führen, Mauern und Burgen einreißen. Allein gegen bis zu 7 Computergegner oder mit Freunden über einen Link.
Statische Seite ohne Build und ohne eigenen Server (Three.js 0.170 per Importmap), Deutsch/Englisch, Maus, Tastatur und Touch. Name, Völker, Modelle, Karten, Klänge und Texte sind eigen; übernommen ist nur das Spielprinzip des Genres.

## Spiel
- **Rohstoffe:** Nahrung, Holz, Gold, Stein. Siedler gehen zur Arbeit und tragen alles zum nächsten Lager. Kurze Wege lohnen sich.
- **Zeitalter:** Lagerzeit → Säulenzeit → Burgenzeit → Bannerzeit. Der Aufstieg ist ein Großes Werk, je Stufe eines von dreien (Wirtschaft, Heer, Schutz) mit bleibendem Vorteil.
- **Völker:** Aldermark, Sonnharen, Frostgard, Glutmoor. Je drei Boni, ein eigenes Gebäude, eine eigene Einheit, eigene Haupthalle.
- **Truppen:** Speer > Reiter > Schützen > leichtes Fußvolk; Schildkämpfer, Armbrust, Heiler, Bannerträger; Ramme, Katapult, Speerschleuder, Blide. Formationen, Haltung, Streife, Besatzung, Glocke, Händler, Markt, Forschung, Veteranenstufen.
- **Sieg:** alle Haupthallen, Burgen und Großen Werke der Gegner zerstören · alle Marksteine 7 Minuten halten · Himmelsbanner 8 Minuten verteidigen (beides abschaltbar).
- **Neue Partie:** Landschaft (4), Größe (96–216 Felder), Jahreszeit, Kartennummer, Volk/Team/Farbe/Stufe je Platz, Startvorrat, Schonfrist, Karte erkundet, Siegbedingungen, **Cheats erlauben** (Standard aus; nur dann gibt es im Spiel die Cheat-Leiste, der Computer cheatet nie).
- **Physik:** Jede Figur hat einen Körper. Niemand läuft durch Wasser, Fels, Wald, Häuser oder fremde Tore; über Flüsse geht es nur an Furten. Gebäude nehmen sichtbar Schaden, brennen und stürzen ein; durch die Bresche kann man durch.

## Mehrspieler
„Mit Freunden spielen“ → „Partie eröffnen“ → Link schicken. Bis 8 Völker, gemischt mit Computergegnern. Jeder Browser rechnet dieselbe Welt; der Gastgeber gibt alle 0,2 s die Reihenfolge der Befehle vor (Lockstep). Prüfsummen alle 5 s; weicht jemand ab, gleicht der Spielstand des Gastgebers ab. Geht ein Gast, übernimmt der Computer; mit demselben Tab kann er wieder einsteigen. Geht der Gastgeber, spielt jeder für sich gegen den Computer weiter. Verbindung direkt zwischen den Browsern (PeerJS); in streng gefilterten Netzen kann sie scheitern. Netzpartien werden nicht gespeichert.

## Dateien
| Datei | Inhalt |
|---|---|
| `js/data.js` | alle Zahlen und Namen: Einheiten, Gebäude, Völker, Große Werke, Forschung, Karten, KI-Stufen |
| `js/sim.js` | Spiellogik, 10 Takte/s, ohne DOM und ohne Zufall/`Math.sin` (muss überall gleich rechnen). Änderungen nur über `act(spieler, befehl)` |
| `js/path.js`, `js/mapgen.js`, `js/ai.js` | Wege · Karten aus der Kartennummer · Computergegner |
| `js/session.js`, `js/net.js`, `js/store.js` | Takt, Lockstep, Lobby · PeerJS und lokaler Testkanal (`?net=local`) · Spielstände (`bannermark.`, gepackt) |
| `js/view.js`, `terrain.js`, `fx.js`, `assets.js` | 3D-Ansicht, Gelände, Effekte, Laden |
| `js/input.js`, `ui.js`, `menu.js`, `minimap.js`, `icons.js`, `audio.js`, `lang.js` | Bedienung, Leiste, Menü, Minikarte, Symbole, erzeugte Klänge, Texte `[de, en]` |
| `blender/*.py` → `tools/pack.mjs` → `assets/*.glb` | Modelle: `Blender -b --factory-startup --python bannermark/blender/build_all.py`, dann `node bannermark/tools/pack.mjs` |

## Prüfen
- `node tools/physics.mjs` → `PHYSICS OK` (Hindernisse, Furten, Tore, Zerstörungszeiten, Gedränge, gleicher Ablauf, Laden, Cheat-Sperre)
- `node tools/play.mjs <ordner>` → `PLAY OK` (Bedienung im Browser, Cheats an/aus, Speichern, Handy, Netzspiel zu zweit; lautlos)
- `node tools/ladder.mjs 8` → `LADDER OK` (jede KI-Stufe schlägt die darunter), `node tools/nations.mjs 12` (Siegquoten der Völker)
- Nach Änderungen an Logik oder Daten `node tools/demo.mjs` (Partie hinter dem Menü) und bei neuem Speicherformat `VERSION` in `sim.js` erhöhen. `tools/stage.html?min=12&seed=1` zeigt eine KI-Partie ohne Bedienung.

## Was es (noch) nicht gibt
Kampagne und Filmszenen, Schiffe, Brücken (nur Furten), Ranglisten, Zuschauer- und Wiederholungsmodus.
