# Konsumgüter, Pausenecke, Dart (Leon 04.12.2026)

Logik `js/consume.js` (`app.consume`), Daten `js/data.js` (`CONSUME`, `REFILL`, `BUFFS`, `DART`), Texte `js/i18n_consume.js`, Modelle `consume.glb` (siehe ASSETS.md).
Test: `node crate/tools/consume-test.mjs` → `CONSUME OK`.

## Bedienung
- **E** an einer Station: Ware in die Hand (Automat kostet, sonst kostenlos aus dem Vorrat). Kaffee und Wasser brauchen kurz.
- **F** mit Ware in der Hand: verzehren. Pizza hat 8 Stück; jedes Stück ist ein F.
- **E** mit Nachfüllset in der Hand an der passenden Station: auffüllen.
- Wirkungen oben links im HUD mit Symbol, Name und Restzeit (rot = Nachteil).

## Wirkungen (Dauer in Sekunden Spielzeit, max = Obergrenze beim Verlängern)
Gleiche Wirkung erneut verlängert die Dauer bis max, **nie stärker**.

| Ware | Quelle | Preis | Wirkung | Nachteil |
|---|---|---|---|---|
| Zigarette | Zigarettenautomat (Pausenecke) | 12 | 150 s (max 300): Streuung ×0,7, Nachladen ×1,25 | Husten beim Sprint (kurz langsamer) |
| Kaffee | Kaffeemaschine | 0 | 180 s (max 360): Werkbank, Sammeln/Ablegen, Magazine ×1,25 | 3. Tasse in 4 min → Zittern 60 s (Streuung ×1,4) |
| Wasser | Wasserspender | 0 | hebt Zittern, Absturz, satt auf; kein Schwanken/Husten bis Wirkungsende | – |
| VOLT Energy | Getränkeautomat (Pausenecke) | 6 | 120 s (max 240): Sprint ×1,25, Gehen ×1,1 | danach Absturz 40 s (×0,8) |
| Riegel / Chips | Snackautomat (Pausenecke) | 4 / 5 | +15 Leben, 120 s langsame Erholung | – |
| Pizza / Döner | Laptop-Lieferdienst (+5 $ Gebühr, ~45 s) | 38 / 14 | 240 s (max 480): +4 Tragen | 30 s pappsatt (×0,85) |
| Proteinshake | Kühlschrank (Pausenecke, Vorrat 12) | 0 | 240 s (max 480): Stapel +1, Tragen +2 | – |
| Kaugummi | Display an der Ladenkasse (Laden, Vorrat 12) | 0 | 180 s (max 360): Ladenkunden zahlen ×1,1 | – |
| Zigarre | Humidor im Geheimraum (Ausbau, Vorrat 10) | 0 | 240 s (max 480): VIP und Großabnehmer ×1,15 | – |
| Whisky | Büro-Tablett (Vorrat 12) | 0 | 150 s (max 300): Schaden ×0,7 | Schwanken, Stapler lenkt schlechter |
| Verbandskasten | Erste-Hilfe-Schrank (Vorrat 4) | 0 | +60 Leben sofort | – |
| Schmerztabletten | Erste-Hilfe-Schrank (Vorrat 4) | 0 | 120 s: Erholung doppelt so schnell, früher | – |

Preise (Kaugummi, Zigarre) gelten, wenn irgendein Spieler die Wirkung hat. Tragen/Stapel gelten für die Figur, die trägt.

## Freischalten
- Grundausstattung (immer da): Kaffeemaschine, Wasserspender, Erste-Hilfe-Schrank, Whisky im Büro, Dartscheibe.
- Ausbau **Pausenecke** (`breakroom`, Halle, 2 500 $, Stufe 2): drei Automaten + Protein-Kühlschrank.
- Ausbau **Humidor** (`humidor`, Halle, 3 000 $, Stufe 4): Zigarrenkiste im Geheimraum.
- Laden (`shop`): Kaugummi-Display auf der Theke.

## Nachfüllen
Laptop-Reiter **Pause** oder Laden-Kategorie **Pause**: Nachfüllsets `r:firstaid` (90 $), `r:shake` (60 $), `r:cigar` (240 $), `r:whisky` (120 $), `r:gum` (30 $).
Sie kommen mit der normalen Lieferung. Ein Lagerist bringt sie selbst zur Station (Humidor nur bei offener Geheimtür); ohne Lagerist trägt man sie hin und drückt E.
Alte Spielstände ohne Vorrat starten voll.

## Dart
Scheibe an der Westwand der Pausenecke, gelbe Abwurflinie 2,37 m davor. Hinter der Linie mit leeren Händen auf die Scheibe zielen, **LMB** wirft
(Streuung 2,8 cm; Zigarette ruhiger, Zittern/Whisky wilder). Drei Pfeile je Durchgang, dann kurz Pfeile holen.
- **501** (Double-Out): genau auf 0, letzter Pfeil ein Double; Überwerfen setzt den Durchgang zurück.
- **Rund um die Uhr**: 1 bis 20 der Reihe nach, dann Bull.
- **E** an der Scheibe wechselt die Spielart. Bestwerte (wenigste Pfeile) und gewonnene Spiele im Spielstand, je Spieler.
- Personal wirft in der Pause ein paar Pfeile.

## Personal
Pausen (alle 2–4 min, wenn nichts zu tun ist): Kaffee, Wasser, Automaten, Dart. Lagerist räumt Nachfüllsets ein.

## Koop
Jeder Spieler hat eigene Wirkungen und eigene Dart-Stände (`eco.S.consume.buffs[aid]`, `dart[aid]`). Der Host rechnet, Gäste sehen den Spiegel.
Laptop-Knöpfe des Gasts gehen per RPC `consAct` an den Host.

## Spielstand
`eco.S.consume = { stock, buffs, cups, ord, dart, n, nid, staffDarts }`. Neue Felder bekommen Standardwerte, alte Stände laden ohne Änderung.
