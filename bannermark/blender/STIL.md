# Neuer Bildstil: Arbeitsanweisung für alle Völker

Ziel: **alle** Figuren und **alle** Gebäude der 68 Völker im Stil von Aldermark (0) und Römern (8), dazu der Startbildschirm. Nur Bild, keine Regeln.
Muster zum Ansehen: `stil.py` (Figuren, Werkzeuge), `stilrom.py` (Volk auf Basis der Werkzeuge), `stilbau.py` (Gebäude).

## Woran man den Stil erkennt
- Runde, kräftige Formen mit weichen Flächen, klare Silhouette aus der Ferne. Jede Truppe ist an Kopfbedeckung, Waffe und Umriss zu erkennen, nicht nur an der Farbe.
- Spielerfarbe `T` (Netz `t`) auf großen, ruhigen Flächen: Waffenrock, Schild, Umhang, Dach oder Dachteil. Nicht jedes Dach ganz in `T`: Nebendächer in Stroh, Holz, Ton.
- Kulturgerecht: Tracht, Rüstung, Bauweise und Dachform des Volkes erkennbar und respektvoll. Vorlage für Inhalt und Umriss ist das alte Modell (`volk_*.py`, `eigen_*.py`, `empires.py`, `nations.py`, `tribes*.py` …), nicht der Aldermark-Look mit anderem Hut.
- Gesichter frei und von schräg oben lesbar, Augen sichtbar. Keine flimmernden, durchstoßenden oder schwebenden Teile.

## Vertrag mit dem Spiel
- Namen, Teile (`armL`, `armR`, `leg0…3`, sonstige), Drehpunkte, Grundfläche, Höhe, Front (+z), Rauchpunkte und Markierungen wie beim alten Modell. Eine Figur ohne eigenes `_1`-Modell bekommt auch keines.
- Dateien: `st<f>` Figuren fern, `sh<f>` nah, `sb<f>` Gebäude samt Anbauten `l4_`/`l5_`. Je Volk ein Skript für Figuren `blender/stilf_<f>.py` (endet mit `bauen(f, {…})` aus `stil.py`) und eines für Gebäude `blender/stilb_<f>.py` (`bauen(f, {…})` aus `stilbau.py`); Ausnahmen: 0 in `stil.py`/`stilbau.py`, 8 Figuren in `stilrom.py`. `bauen` schreibt auch die Modell-Liste `blender/neustil/<f>f.json` bzw. `<f>b.json`; `tools/pack.mjs` liest sie und schreibt `js/stil_liste.js`, von Hand wird nichts eingetragen.
- Nur eigene Dateien ändern. Werkzeugfehler melden statt kopieren oder umbauen.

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
