# Neuer Bildstil: Arbeitsanweisung für alle Völker

Ziel: **alle** Figuren und **alle** Gebäude der 68 Völker im Stil von Aldermark (0) und Römern (8), dazu der Startbildschirm. Nur Bild, keine Regeln.
Muster zum Ansehen: `stil.py` (Figuren, Werkzeuge), `stilrom.py` (Volk auf Basis der Werkzeuge), `stilbau.py` (Gebäude).

## Woran man den Stil erkennt
- Runde, kräftige Formen mit weichen Flächen, klare Silhouette aus der Ferne. Jede Truppe ist an Kopfbedeckung, Waffe und Umriss zu erkennen, nicht nur an der Farbe.
- Spielerfarbe `T` (Netz `t`) auf großen, ruhigen Flächen: Waffenrock, Schild, Umhang, Dach oder Dachteil. Nicht jedes Dach ganz in `T`: Nebendächer in Stroh, Holz, Ton.
- Kulturgerecht: Tracht, Rüstung, Bauweise und Dachform des Volkes erkennbar und respektvoll. Vorlage für Inhalt und Umriss ist das alte Modell (`volk_*.py`, `eigen_*.py`, `empires.py`, `nations.py`, `tribes*.py` …), nicht der Aldermark-Look mit anderem Hut.
- Gesichter frei und von schräg oben lesbar, Augen sichtbar. Keine flimmernden, durchstoßenden oder schwebenden Teile.

**Abgenommen am 01.01.2027:** Der Look von Aldermark (Figuren und Gebäude) und den römischen Gebäuden ist der Maßstab für alle Völker. Das warme, tiefe Licht bleibt, wie es ist; Modelle nicht dagegen aufhellen.

## Vertrag mit dem Spiel
- Namen, Teile (`armL`, `armR`, `leg0…3`, sonstige), Drehpunkte, Grundfläche, Höhe, Front (+z), Rauchpunkte und Markierungen wie beim alten Modell. Eine Figur ohne eigenes `_1`-Modell bekommt auch keines.
- Dateien: `st<f>` Figuren fern, `sh<f>` nah, `sb<f>` Gebäude samt Anbauten `l4_`/`l5_`. Je Volk ein Skript für Figuren `blender/stilf_<f>.py` (endet mit `bauen(f, {…})` aus `stil.py`) und eines für Gebäude `blender/stilb_<f>.py` (`bauen(f, {…})` aus `stilbau.py`); Ausnahmen: 0 in `stil.py`/`stilbau.py`, 8 Figuren in `stilrom.py`. `bauen` schreibt auch die Modell-Liste `blender/neustil/<f>f.json` bzw. `<f>b.json`; `tools/pack.mjs` liest sie und schreibt `js/stil_liste.js`, von Hand wird nichts eingetragen.
- Nur eigene Dateien ändern. Werkzeugfehler melden statt kopieren oder umbauen.

## Leben am Haus
- Jedes Wohnhaus in allen Stufen und Varianten hat eine sichtbare Rauchstelle mit `k.mark('smoke', (x, y, z))` genau an ihrer Öffnung: Schornstein, Rauchloch im First, offene Herdstelle oder Kohlebecken, je nach Kultur. Ebenso Halle, Schmiede, Kaserne, Taverne, Backofen. Die wichtigste Stelle zuerst, `js/site.js` nimmt sie.
- Hof und Fassade zeigen, dass hier jemand wohnt: Wäscheleine, Feuerholz, Blumenkästen, Gemüsebeet, Bank, Werkzeug, Körbe, Krüge, je Variante anders. Fenster erkennbar, damit sie abends leuchten.

## Belagerungsgeräte je Volk
Bisher teilen sich alle Völker dieselben acht Modelle (`s_ram`, `s_cat`, `s_bal`, `s_treb`, `s_can`, `s_bomb`, `s_how`, `s_gat`). Jedes Volk bekommt eigene im neuen Stil: `u_ram_f<f>`, `u_cat_f<f>`, `u_bal_f<f>`, `u_treb_f<f>`, `u_can_f<f>`, `u_bomb_f<f>`, `u_how_f<f>`, `u_gat_f<f>` (`unitModel` in `js/view.js` nimmt sie von selbst vor den gemeinsamen). Nur Geräte, die das Volk im Spiel bauen kann.
- Skript `blender/stilg_<f>.py`, Datei `sg<f>.glb`, Liste `blender/neustil/<f>g.json`; Bausteine in `blender/stilgkit.py`.
- Teile (`arm`, `ram`, `wheel0…3` …), Drehpunkte, Abschusspunkt, Länge und Radstand wie beim gemeinsamen Gerät, damit Bewegung, Geschoss und Mannschaft passen.
- Am Umriss zu erkennen, nicht nur an der Farbe: Bauweise, Holz, Bespannung, Schutzdach, Räder, Zier (Rammkopf, Drachenmaul, Adler, Schnitzwerk, Fell, Messing). Spielerfarbe an Dach, Schild oder Wimpel. Die Art des Geräts bleibt auf einen Blick klar.
- Höchstens 4.000 Dreiecke je Gerät, `sg` ≤ 0,8 MB.

## Schiffe
Alle 192 Schiffe entstehen in einem Lauf: `stils_alle.py` (Aufruf oben in der Datei), Dateien `ss.glb` (gemeinsame) und `ss<f>.glb`, Listen `neustil/s.json` und `<f>s.json`, danach `node tools/pack.mjs ss ss0 …`.
- Ausstattung je Volk als Tabelle: `stils_krieg.py` (Kriegsschiffe), `stils_last.py` (Last- und Truppenschiff aus einem Eintrag), `stils_gemein.py` (Boot, Kanu, Brander, Kanonenschiff, Panzerdampfer …). Was die Schlüssel bedeuten, steht in `stils_bau.py`, Bauteile (Rumpfformen, Segel, Steven, Figuren, Ladung) in `stilskit.py`.
- `schiffe.json` hält Drehpunkte, Hülle, Standplätze der Mannschaft und Rauchstellen der alten Schiffe fest. Nur die Teile `mast`, `oarL`, `oarR`, `schlot`, `wheel0/1`, `fessel` bewegen sich, mit denselben Drehpunkten. Die Decksmitte bleibt frei, dort stehen die Passagiere.
- Grenzen: 4.000 Dreiecke, Boot und Kanu 1.500, 400 KB je Datei. Der Stoff (Holz, Matten, Tuch, Lack) folgt im Spiel nur aus Farbton und Sättigung: `planken()` in `js/assets.js`.
- Ansehen: `node tools/schiffbild.mjs <ordner> 8,24 [--phase=fahrt,schuss,brand,untergang] [--voll] [--hafen]`.

## Obergrenzen (Ladezeit und Bildrate)
| | Dreiecke | Datei je Volk |
|---|---|---|
| Figur fern / Reiter fern | 1.800 / 2.600 | `st` ≤ 0,9 MB |
| Figur nah / Reiter nah | 9.000 / 13.000 | `sh` ≤ 2,6 MB |
| Haus, kleine Gebäude | 4.000 | |
| Kaserne, Markt, Tempel … | 8.000 | |
| Haupthalle, Burg, Sonderbau | 14.000 | `sb` ≤ 3,5 MB |

## Prüfen
Bilder ohne sichtbares Fenster mit `tools/shots.mjs` oder `node tools/stilbild.mjs <ordner> <volk> figuren|bauten [--alt] [--zoom=n] [--nur=…] [--alter=0…5]` rendern und **selbst ansehen**, aus Spielabstand und nah. Fertig heißt: gesehen, korrigiert, `node tools/pack.mjs <dateien>` meldet `MODELS OK`.
