# Eonvale

Idle-Aufbauspiel in der Draufsicht: ein Tal, drei Zeitalter (Steinzeit → Antike → Mittelalter), allein oder im Koop mit bis zu 6 Spielern.
Statische Seite ohne Build und ohne eigenen Server (Three.js 0.170 per Importmap), Deutsch/Englisch, Maus, Tastatur und Touch.

## Spielablauf
- **Sammeln:** Ein Klick auf einen Ort, und die eigene Figur arbeitet dort, bis man noch einmal klickt (Tasten 1–6, F = Feuer/Fest). Mehrere am selben Ort: Bonus je Mitspieler. Wer in der Steinzeit am Feuer erzählt, hält es am Brennen.
- **Bauen:** Gebäude selbst platzieren. Das Raster zeigt Grün (passt), Gold (das, was daneben sein muss, z. B. Bäume) und Rot (geht nicht, mit Begründung); das weiße Feld ist die Tür, R oder Rechtsklick dreht. Regeln: Holzplatz am Wald, Steingrube neben Felsen, Feld auf braunem Boden, Mine neben Erz, Schmiede am Wasser, Mühle beim Feld, Bäckerei bei Häusern, Häuser beim Dorf, Wissen nur in Ruhe. Türen, Wege und vier Gassen am Dorfplatz bleiben immer frei.
- **Baustellen:** Ein neues Haus ist erst eine Baustelle. Träger bringen das Material, Bauleute (und alle, die anklicken) bauen. Ausbau und Wiederaufbau laufen genauso; während des Ausbaus arbeitet das Haus weiter. Abbrechen gibt das Material zurück.
- **Waren:** Was ein Haus herstellt, liegt zuerst davor. Es zählt erst, wenn es jemand zum Dorfplatz oder in ein Lager getragen hat; Werkstätten bekommen ihren Rohstoff ebenso gebracht. Wer keine Aufgabe hat, ist Träger; Spieler können mittragen. Ist der Stapel voll, stockt die Arbeit, und das Haus sagt warum. Vorrang (gemischt, Baustellen, Waren) im Reiter „Waren“.
- **Lager und Straßen:** Ein Lager neben Wald oder Feld spart Wege. Steinstraßen machen sie schneller, und auf einem ganz gepflasterten Weg fahren Handkarren mit dreifacher Last. Ab der Antike bringt jede Ausbaustufe eines Lagers einen Esel mit Karren.
- **Ketten:** Holz → Sägewerk → Bretter (ab Antike, für Bauwerke und Ausbau). Korn → Mühle → Bäckerei → Brot, Erz + Holz → Schmiede → Werkzeug (Mittelalter). Waffenmacher rüsten Krieger und Bogenschützen aus; wer ohne Waffe dasteht, kämpft schwächer.
- **Verpflegen:** Je Arbeitsstätte einschaltbar: Die Leute dort essen aus dem Lager und schaffen dafür 60 % mehr.
- **Gebiete:** Das Tal hat sechs Gebiete, eines gehört euch von Anfang an. Weitere erschließt man mit einem Vorposten auf einem von drei Wegen: Siedler (Material), Wissen und Geschenke oder Krieger (Waffen). Das Gebiet des großen Bauwerks braucht man für das nächste Zeitalter. Platzieren und pflastern geht nur auf eigenem Land.
- **Ausbauen:** Jedes Gebäude hat je Zeitalter drei Stufen und drei Varianten (zufällig). Ausbau ersetzt das Aussehen, es werden nicht mehr. Zwischen benachbarten Gebäuden entstehen von selbst Hecken, Lauben, Wäscheleinen, gedeckte Gänge und Stege über den Bach.
- **Leute:** Jede Person hat Namen und Talent (+50 %). Aufgaben einzeln oder je Beruf verteilen, oder automatisch. Verteidigung: Krieger, Bogenschützen, Späher (mehr Vorwarnzeit); Bauleute reparieren.
- **Überfälle:** Wölfe, fremder Stamm, Seeräuber, Reiterhorde, Raubritter, Drache. Etwa alle fünf bis sechs Minuten einer, der erste nach gut vier Minuten (`RAIDS` in `js/sim.js`). Mindestens 35 s Vorwarnung mit Richtung. Gebäude können abbrennen und werden für einen Teil des Preises wieder aufgebaut. Solange niemand spielt, gibt es keine Überfälle.
- **Ereignisse:** 22 Stück: Gelegenheiten (hinlaufen und anpacken), Gefahren, Entscheidungen mit Abstimmung, Wetter.
- **Nächstes Zeitalter:** großes Bauwerk, genug Leute, Schlüsselforschung. Dann stimmen alle über den Weg ab: Handel, Wissen oder Krieg. Alte Bauwerke bleiben stehen und wirken weiter. Am Ende beginnt ein neues Tal mit einem Erbstück.
- Niemand da: Das Lager füllt sich weiter, höchstens so viel wie in 10 Minuten Spielzeit.

## Koop
Je Mitspieler kostet alles 20 % mehr (`COOP` in `js/sim.js`), sonst wäre eine Partie zu viert nach 8 Minuten vorbei; zusammen ist man trotzdem schneller als allein. Verlorene Überfälle machen den nächsten schwächer.

Reiter „Freunde“ → „Tal für Freunde öffnen“ → Link oder 5-stelligen Code schicken. Kein Konto.
- Die Browser sprechen direkt miteinander (PeerJS/WebRTC, Vermittlung über den öffentlichen PeerJS-Dienst). Ein Spieler ist Host und rechnet; alle Aktionen laufen durch `act()` in `js/sim.js` und werden dort geprüft.
- Jeder behält eine Kopie des Tals. Geht der Host, übernimmt automatisch ein Gast unter demselben Code; kommt jemand mit einem weiter gespielten Stand zurück (`rev`), gilt der weitere. Der andere liegt als `.bak` daneben.
- Grenzen: In streng gefilterten Netzen (Firma, Schule, manches Mobilfunknetz) kann die Direktverbindung scheitern. Mitspieler können technisch die IP-Adresse der anderen sehen. Alle brauchen dieselbe Spielversion (`PROTO`).

## Dateien
| Datei | Inhalt |
|---|---|
| `js/sim.js` | Spielregeln und Balancing, ohne DOM/Grafik/Netz; liefert nur Ids und Zahlen |
| `js/haul.js` | Warenfluss: Träger, Fuhren, Stapel, Baustellen, Werkstätten, Verpflegung (DOM-frei; Aufbau der Felder in der Kopfzeile) |
| `js/grid.js`, `js/raid.js`, `js/events.js` | Platzregeln, Gebiete, Wegsuche, Straßen · Überfälle · Ereignisse (ebenfalls DOM-frei) |
| `js/map.js` | Karte: Raster, Höhen, Natur (erzeugt von `blender/layout.py`, nicht von Hand ändern) |
| `js/lang.js` | alle Texte `[de, en]` |
| `js/session.js`, `js/net.js` | allein / Host / Gast, Übernahme, Speichern · PeerJS und lokaler Testkanal |
| `js/scene.js` | Kamera, Eingabe, Gebäude, Raster · `land.js` Gelände und Verbindungen · `folk.js` Bewohner, Spieler, Angreifer, Tiere · `fxs.js` Licht, Wetter, Feuer, Pfeile · `assets.js` Laden und Materialien |
| `js/ui.js`, `js/icons.js`, `js/audio.js`, `style.css` | Oberfläche, gezeichnete Symbole, erzeugte Klänge |
| `js/main.js` | Verdrahtung, Startbild |
| `assets/*.glb` | Modelle: `common` + je Zeitalter eine Datei, zusammen rund 14 MB; geladen wird nur das nötige Zeitalter |

Spielstände: localStorage `eonvale.v.<CODE>` (dazu `eonvale.me`, `eonvale.lang`, `eonvale.sound`, `eonvale.tips`). Stände der Versionen 1 (ohne Raster) und 2 (ohne Waren und Gebiete) rechnet `load()` um; Gebiete, in denen schon etwas steht, gehören einem dann gleich.

## Modelle in Blender
Alles entsteht aus Python-Skripten in `blender/`: `kit.py` (Werkzeuge), `parts.py` (Bauteile), `age0–2.py` (Gebäude und Bauwerke), `extra.py` (Ruinen, Verbindungen), `settle.py` (Lager, Sägewerk, Waffenmacher, Vorposten, Grenzsteine, Baustellen, Karren, Waren), `life.py` (Menschen, Tiere, Angreifer), `nature.py`, `layout.py` (Karte).
```
/Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python eonvale/blender/build_all.py
node eonvale/tools/pack.mjs        (einmalig vorher die Pakete aus der Kopfzeile der Datei installieren)
```
Das schreibt auch `blender/eonvale.blend` zum Ansehen (rund 28 MB, nicht im Repo). Modellnamen: `<typ>_<zeitalter>_<stufe>_<variante>`.
Vorderseite +z, eine Rasterzelle = 1,5, ein Mensch = 0,62 hoch.

## Prüfen
```
node eonvale/tools/rules.mjs                  → RULES OK   Regeln, Raster, Baustellen, Warenfluss, Straßen, Gebiete, Überfälle, Ereignisse, Texte, Spielstände, Bot-Partien (Balancing: tools/bot.mjs)
node eonvale/tools/play.mjs <ordner>          → PLAY OK    ganze Partie in der Oberfläche, Neuladen, Englisch, Handy
node eonvale/tools/phones.mjs <ordner>        → PHONES OK  Safari-Technik: iPhone hoch/quer, iPad, Mac (einmalig: npx playwright install webkit)
node eonvale/tools/coop.mjs <ordner> [--peer] → COOP OK    drei Spieler; --peer nimmt den echten Weg übers Internet
```
Lokal ansehen: `node tools/site/build.mjs --serve` → http://localhost:8080/eonvale/. Koop allein ausprobieren: zwei Fenster mit `?net=local&me=a` und `?net=local&me=b`.

## Ideen für später
Industriezeit und Moderne (der Sprung am Ende führt bisher in ein neues Tal), Mauern und Tore, weitere Erbstücke, Musik.
