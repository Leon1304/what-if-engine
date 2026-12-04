# Crate & Caliber – Tutorial und Erstmals-Hinweise

Drei Bausteine erklären das Spiel:

| Baustein | Datei | Wann |
|---|---|---|
| Geführter erster Auftrag | `js/tutorial.js` (Texte `tut.*` / `tuth.*`) | neues Spiel, Karte oben in der Mitte, 14 Schritte vom PC bis zum ersten Ausbau |
| PC-Führung | `js/pctour.js` (Texte `tour.*`) | erstes Öffnen des Laptops im Tutorial, jederzeit über „?“ |
| **Erstmals-Hinweise** | `js/firsttime.js` (Texte `ft.*` / `ftx.*`) | das erste Mal, dass man etwas tut – kleine Karte links in der Mitte |

## Erstmals-Hinweise (Leons Wunsch: „Wenn man das erste Mal eine Sache macht, wird sie erklärt.“)

- `app.firstTime(id, vars?)` zeigt beim ersten Auslösen eine Erklärkarte (Symbol, Titel, 1–3 Sätze, Tasten als Symbole wie im HUD).
- Nicht modal: das Spiel läuft weiter. Eine Karte zur Zeit, der Rest wartet in einer Schlange (höchstens 5). Die Karte bleibt 6,5–13 s
  (nach Textlänge) oder schließt nach mindestens 3 s, sobald die passende nächste Aktion kommt (`done` in `HINTS`).
- Wartet im Menü/Pause, im Laptop, während der Intro-Kamerafahrt, im Ansehen-Modus (V) und bei Bestätigungsfenstern.
- **Kein Doppeln mit dem Tutorial:** Hat ein Hinweis `tut: '<Schritt>'` und das geführte Tutorial läuft, gilt er als gesehen, sobald der
  Schritt erreicht ist (das Tutorial erklärt es gerade), und erscheint gar nicht, solange der Schritt noch kommt. Die PC-Führung deckt `laptop` ab.
  Wer das Tutorial überspringt, bekommt alles über die Hinweise erklärt.
- **Gesehen-Liste** im Spielstand (`mods.firsttime.seen`, Namen). Gesehen ist ein Hinweis erst, wenn die Karte wirklich erschien.
  Alte Stände ohne Liste: wer schon geliefert hat, kennt die Grundlagen (`basic: true`), alles andere kommt noch.
- **Einstellungen** (Optionsmenü, Gruppe „Hinweise“): an/aus (`settings.hints`, aus = nichts wird angezeigt oder gemerkt) und „Hinweise zurücksetzen“.
- **Koop:** jeder Spieler hat eigene Hinweise. Gast-Aktionen laufen beim Host (`app.remoteActor`) – der Host schickt den Hinweis an diesen
  Gast (`{t:'ft', id}`, einmal je Sitzung), zeigt ihn selbst nicht. Ereignisse für alle (`global: true`: Ruf-Stufe, Razzia, Lieferung …) gehen
  zusätzlich an alle Gäste. Gäste speichern nie → ihre Liste liegt in `localStorage` unter `crate.hints.<Spielername>`.

### Einem neuen Feature einen Hinweis geben (3 Schritte)

1. **Eintrag** in `HINTS` (`js/firsttime.js`):
   ```js
   recycle: { ic: 'cycle' },            // ic = Symbol (IC in firsttime.js), optional: tut, done, global
   ```
2. **Texte** in `js/i18n.js` (Block „Erstmals-Hinweise“), Deutsch + Englisch, kurz, freundlich, gern mit trockenem Humor:
   ```js
   'ft.recycle': ['Recycling-Station', 'Recycling station'],
   'ftx.recycle': ['Ware hineinlegen, [E] startet …', 'Put goods in, [E] starts …'],
   ```
   Tasten in eckigen Klammern: `[E]`, `[LMB]`, `[RMB]`, `[Tab]`, `[W][A][S][D]` – werden als Tastenkappe bzw. Maus gezeichnet.
   `node crate/tools/i18n.mjs` prüft, dass jede id in `HINTS` beide Texte in beiden Sprachen hat.
3. **Auslöser** – eine Zeile an der Stelle, an der man es zum ersten Mal *tut*:
   ```js
   this.app.firstTime?.('recycle');
   ```
   Besser noch: gibt es schon ein Ereignis (`app.events('recycled', …)`), in `FirstTime.onEvent` einen `case` ergänzen
   (`case 'recycled': F('recycle'); break;`). Aktionen von Personal/Automaten (`d.staff`, `d.auto`) lösen nichts aus.

Für diese Funktionen aus anderen Zweigen stehen Eintrag und Texte schon bereit (`future: true`), es fehlt nur Schritt 3:

| id | gedachter Auslöser |
|---|---|
| `recycle` | erste Ware in die Recycling-Station |
| `carryStack` | erster Stapel mit beiden Händen (bzw. erstes „Halten zum Einsammeln“) |
| `vault` | geheimen Waffenraum im Büro zum ersten Mal betreten |
| `vaultSwitch` | versteckten Schalter des Waffenraums zum ersten Mal benutzen |
| `burglars` | erster Einbruch beginnt (`global: true` setzen, damit Gäste ihn auch bekommen) – **eingebunden** (crate-defense: Ereignis `burglaryStart`) |
| `reload` | erstes Nachladen – **eingebunden** (crate-defense: Ereignis `reloadStart`) |
| `magFill` | erstes Magazin füllen – **eingebunden** (crate-defense: Ereignis `fillStart`) |
| `vest` | Weste zum ersten Mal anziehen – **eingebunden** (crate-defense: Ereignis `vestOn`) |
| `mop` | erster Blutfleck aufgewischt – **eingebunden** (crate-defense: Ereignis `wipe`) |
| `bodyDump` | erstes Mal etwas in den Hof-Container gebracht – **eingebunden** (crate-defense: Ereignis `bodyDumped`) |
| `yardDoor` | Tür zum Lkw-Parkplatz zum ersten Mal benutzt – **eingebunden** (halldoor.js: Spieler öffnet die geschlossene Tür, Ereignis `yardDoor`) |

### Vorhandene Hinweise und Auslöser

| id | Auslöser (Ereignis in `onEvent` bzw. Abfrage in `update`) |
|---|---|
| `pick` | erstes Aufheben (`pick`) |
| `throw` | erstes Werfen (`throw`) |
| `rack` | erstes Ablegen in ein Regalfach (`put` auf Regal/Hochregal/Fach) |
| `pack` | erstes Ablegen in eine offene Auftragskiste (`put` mit Kisten-Magnet) · Tutorial `pack` |
| `seal` | erste selbst versiegelte Kiste (`sealed`) · Tutorial `seal` |
| `carryCase` | erste Kiste getragen (`carry`) · Tutorial `carry` |
| `truckLoad` | erste Kiste auf eine Lkw-Pritsche gestellt (`placeCase`) · Tutorial `load` |
| `dispatch` | erster Lkw losgeschickt (`dispatched`) · Tutorial `dispatch` |
| `kit` | erstes Teilesatz-Tablett aufgehoben (`pick k:`) oder an der Werkbank aufgeklappt (`kit`) · Tutorial `kit` |
| `parts` | erstes Einzelteil (`pick p:` / `part`) |
| `built` | erste selbst montierte Waffe (`built`) · Tutorial `build` |
| `modTray` | erster Aufsatz in die Mod-Schale (`modTray`) |
| `attach` | erster Aufsatz angebaut (`attach` / `modded`) · Tutorial `mod` |
| `empties` | erstes Leergut aufgehoben (`pick e:`) oder abgegeben (`returnEmpties`) |
| `laptop` | erstes Öffnen des PCs (`laptop`), erscheint nach dem Schließen · PC-Führung / Tutorial `pc` |
| `accept` | erster Auftrag angenommen (`accept`) · Tutorial `accept` |
| `order` | erste Bestellung (`order`) · Tutorial `order` |
| `chute` | erste Lieferung im Schacht (`deliveryReady` / `lever`) · Tutorial `lever` |
| `upgrade` | erster Ausbau (`upgrade`) · Tutorial `upgrade` |
| `belt` / `drone` / `assembler` / `robot` / `software` | Ausbau gekauft (belt / sorter / assembler / modbot, packbot / sw_*), `assembler` auch erster Bausatz in den Trichter (`asmIn`) |
| `hire` | erste Person eingestellt (`hire`) |
| `strike` | erster Streik (`strike` an) |
| `padFull` | Abladefläche voll, Lieferung wartet (`padFull`) |
| `bigDelivery` | erste Großlieferung (`bigDelivery`, Text je nach Lieferwagen/Schacht) |
| `tote` | Sammelkiste zum ersten Mal getragen (`toteCarry`) |
| `woodcrate` / `wcStore` | erste Ware in eine Holzkiste (`wcPut`) / erste Holzkiste eingelagert (`wcStored`) |
| `buyer` | erste Holzkiste für den Großabnehmer markiert (`wcMark`, Taste M) |
| `handTruck` / `palletJack` / `forklift` | Sackkarre / Hubwagen geschoben (`vehicleGrab`, `cartLoad`, `palletLift`) / in den Stapler gestiegen (`forkliftIn`) |
| `logiLights` / `logiGuide` | erstes Fach leuchtet für einen Auftrag (`logistics._scan`) / Wegweiser zum Etikett-Fach für die Ware in der Hand |
| `logiBoard` / `logiSheet` | Blick auf die Bau-Tafel über der Werkbank / offene Kiste mit Lieferschein im Deckel in der Nähe |
| `directpack` | Ausbau „Direkt in die Kiste“ gekauft (`UP_HINT`) |
| `range` | mit Waffe in der Hand am Schießstand (Abfrage `canShoot`) |
| `safe` | Tresor zum ersten Mal angesehen (Abfrage Ziel `safe`) |
| `moneyButton` | geheimer Geldknopf gefunden und gedrückt (`secret`) |
| `shop` | erste Kundschaft am Laden (`customer`) |
| `lab` / `labSwitch` | erste Labor-Station benutzt (`labInsert` / `labStart`) / Schalter der Labortür (`labSwitch`) |
| `heat` / `raid` | Hitze-Warnung (`heatWarn`) / Razzia (`raid`, `raidStart`) |
| `robbery` / `incident` | Lkw-Überfall / Kontrolle oder Panne unterwegs (`tripEvent`) |
| `levelUp` | erste neue Ruf-Stufe (`levelUp`) |
| `night` / `rain` | erste Nacht (Abfrage `light.night`) / erster Regen (Abfrage `weather.rain`) |

Test: `node crate/tools/firsttime-test.mjs [ausgabeordner]` → `FIRSTTIME OK` (erstes/zweites Mal, Laden, Schlange, Pause/Laptop, an/aus und
Zurücksetzen per Klick, Tutorial ohne Dopplung/Überlappung, alte Stände, Koop-Weiterleitung, Bilder DE/EN).
