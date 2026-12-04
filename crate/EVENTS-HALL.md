# Hallen-Ereignisse (Zufall mit Humor)

Leon, 02.12.2026: zufällige Ereignisse in der Halle, beim Personal, bei Lkw und Wetter, dazu Radio, Whiteboard, Lieferschein-Sprüche und Erfolge.
Test: `node crate/tools/events-hall-test.mjs [ordner]` → `EVENTS-HALL OK` (erzwingt jedes Ereignis, Speichern/Laden mitten drin, Erfolge, Radio, Personal).

## Anbindung an den Planer (`js/events.js`, EVENTS.md)

Gewürfelt wird nur im gemeinsamen Planer `app.randomEvents` (alle 20 s, 16 %, immer nur ein Ereignis, danach 45 s Pause, nie im Tutorial oder bei einer Razzia).
Die Hallen-Ereignisse melden sich dort über die Ablauf-Schicht `js/ev_runner.js` (`app.hallEvents`) an:

```js
app.hallEvents.register({ id, weight, cooldown, when(ctx), start(ctx), update(dt) /* true = vorbei */, end() })
// je id eine Brücke: app.randomEvents.register({ id, weight, cooldown, dur, when, start, update, end, resume })
```

- **Akutphase:** Solange ein Hallen-Ereignis läuft, höchstens `ACUTE[id]` Sekunden lang, belegt es den Planer. In der Zeit startet kein anderes Ereignis.
- **Folge:** Ist die Akutphase vorbei, laufen die Folgen in `ev_runner.js` weiter, bis sie sich erledigen. Beispiele: Tauben auf den Regalen, Strom aus, Leck, Hühner auf dem Hof.
  - Ein ignoriertes Dachleck oder eine offene Hühner-Entscheidung blockiert so nicht alle Laden-Ereignisse.
  - Folgen verschiedener Ereignisse können sich deshalb überlappen. Neu starten kann trotzdem immer nur eins.
- **Akutphase je Ereignis (s):**

  | Ereignis | s |
  |---|---|
  | pigeons | 150 |
  | cat | 160 |
  | power | 120 |
  | leak | 90 |
  | wrongDelivery | 60 |
  | truckStuck | 90 |
  | lostDriver | 120 |
  | storm | 60 |
  | snow | 60 |
  | nap | 75 |
  | cake | 30 |
  | oops | 8 |
  | inspector | 150 |
  | loudRadio | 60 |
- **Wetter** kommt nach Vorhersage, nicht vom Würfel. `ev_weather.js` startet Gewitter und Schnee zur geplanten Zeit direkt (Gewicht 0 beim Planer) und hält dieselben Sperren ein wie der Planer (`blocked()`).
- **Stromausfall durch Blitz** startet ebenfalls direkt.
- **Test/Konsole:**
  - `app.hallEvents.force(id, opt)` startet sofort. Über den Planer geht es mit `app.events_.force(id, opt)`; das beendet dessen laufendes Ereignis.
  - `stop(id)` beendet, `isOn(id)` und `active()` fragen den Stand ab.
- **Signale:** `app.events('randomEvent', { id, phase: 'start' | 'end', hall: true })`.
- **Testautomatik:** Unter `navigator.webdriver` melden die Brücken „nicht möglich“ und das Wetter startet nicht von selbst, damit andere Tests ungestört bleiben. `app.hallEvents.auto = true` schaltet das ab, `app.settings.events === false` schaltet das Würfeln aus.

Der Zustand der Ereignisse liegt in `eco.S.hx` (`ev_common.hx(app)`). Dort stehen: Schmutz- und Nässe-Marken, Reklamationen, Laune, Erfolge, Zähler, Logbuch, Radio, Tauben, Katze, Strom, Leck, Fehllieferung, Lkw, Fahrer, Wetterplan, Prüfer, Nickerchen, Kuchen und Besucher. Alles ist Zustand plus Zeit, also lässt sich jedes Ereignis mitten drin speichern und laden.

**Koop:** Der Host entscheidet. Gäste schicken E-Aktionen über `asActor` und Laptop-Knöpfe über das RPC `evAct`.

**Ersthinweise:** `app.firstTime?.(id)` mit diesen ids:
- `ev.pigeons`, `ev.cat`, `ev.power`, `ev.leak`, `ev.wrongDelivery`
- `ev.inspector`, `ev.truckStuck`, `ev.storm`
- `radio`, `achievements`

## Ereignisse

| id | Gewicht / Pause | Bedingung | Ablauf und Werte |
|---|---|---|---|
| `pigeons` | 10 / 600 s | Tor offen, kein Taubennetz | 3–6 Tauben fliegen in 3,2 s durchs offene Tor und setzen sich auf Regaldächer. Je Taube fällt alle 17 s Kot auf die Ware darunter: sie gilt als schmutzig, bis man sie mit E abwischt. Verscheuchen: E klatscht (alle im Umkreis von 6 m) oder man läuft unter ihnen durch (1,7 m). Nach 330 s fliegen sie von selbst. Ausbau **Taubenschutz-Netz** (`pnet`, 2400 $, Stufe 2) verhindert das Ereignis. |
| `cat` | 7 / 900 s | Stufe ≥ 1, keine Wohnkatze | Katze schleicht herein (0,85 m/s) und wischt Kleinteile aus den unteren Fächern (Physik-Stoß, alle 1,6 s), dann bettelt sie im Pausenraum. E füttert (sie bleibt 70 s), ein zweites E öffnet den Namensdialog → Adoption. Korb und Napf stehen danach im Pausenraum. Die Wohnkatze jagt Tauben. Streicheln mit E (alle 45 s) hebt die Laune des Personals (+8). |
| `power` | 5 / 1100 s | Stufe ≥ 2 | Hallenlicht aus, nur 4 Notleuchten. Automatisierung und Laborlampen stehen still. Taste H: Taschenlampe (F und L sind schon belegt). Am Sicherungskasten mit E die Tür öffnen, dann den Hebel hochlegen. Ereignisse `powerOut` / `powerOn`, Zustand in `app.power {out, on, since}`. Ein Blitz kann den Strom auch auslösen (`cause: 'storm'`). |
| `leak` | 9 / 700 s | Regen > 0,3, Dach nicht geflickt | Tropfen fallen auf ein Regal. Landet Wasser 14 s auf Ware, ist sie wasserbeschädigt; sonst wächst eine Pfütze. Ein Eimer (`t:bucket`) darunter fängt alles auf. Beim ersten Leck wird ein Eimer am Pausenraum bereitgestellt. Dachdecker über die Laptop-Pinnwand: 450 $, kommt als Figur und braucht 30 s; danach ist das Dach 3600 s dicht. |
| `wrongDelivery` | 6 / 1500 s | Stufe ≥ 2, eine Bestellung unterwegs | Statt der Bestellung kommen 40 Gummihühner (`x:rubberchicken`). **Behalten:** 60 % Erstattung; die Hühner gehen über den Laden (Verkauf 15 $, eigene kleine Nachfrage, nur aus dem Regal). **Zurückschicken:** Hühner werden abgeholt (8 $ je fehlendem Huhn) und die richtige Lieferung kommt 60 s später. Die Hühner quietschen beim Werfen und bei E. |
| `truckStuck` | 6 / 1200 s | Stufe ≥ 2 | Beim nächsten Losschicken bleibt der Lkw nach 1,2 s im Tor stehen, entweder Batterie leer oder Tor klemmt. **Anschieben:** E 3,5 s halten (Koop-Gast +1 s je Druck). **Starthilfe:** 200 $ über die Pinnwand, Mechaniker kommt, 22 s. Nach 240 s löst er sich von selbst. Die Fahrzeit verschiebt sich. |
| `lostDriver` | 7 / 900 s | Lieferung in 8–150 s | Die Lieferung verspätet sich um 40–90 s. Bei Ankunft hupt der Fahrer und hat eine Ausrede. |
| `storm` | Wetterplan / 600 s | geplante Zeit (alle 1800–3600 s) | 150 s Starkregen. Blitze (Bildschirm-Blitz und kurzes Hemi-Licht), Donner 0,5–6 s später, Hallenlicht flackert. Mit 15 % Chance fällt der Strom aus, höchstens einmal pro Gewitter. |
| `snow` | Wetterplan / 900 s | geplante Zeit (alle 2600–5200 s) | 240 s Schneefall, danach 160 s Schmelze. Draußen glatt: der Spieler rutscht nach, Stapler und Hubwagen driften. Schippen mit E oder E halten (Radius 1,25 m, bis 24 freie Stellen). |
| `nap` | 7 / 700 s | freie Figur | Eine Figur legt sich auf den obersten freien Palettenstapel (Hubwagen-Ausbau), ohne Paletten auf den Boden im Pausenraum. Zs steigen auf, Schnarchen. E weckt (Laune −3); nach 75 s wacht sie von selbst auf. |
| `cake` | 3 / 2400 s | ≥ 2 Figuren | Geburtstagstorte im Pausenraum: alle feiern 25 s, Kerzen flackern, Laune +25. |
| `oops` | 8 / 420 s | Figur trägt Ware | Die Figur lässt alles fallen; ein Lagerist räumt es wieder ein. |
| `inspector` | 5 / 2400 s | Stufe ≥ 2 | Prüfer mit Helm und Klemmbrett läuft 6 Stationen ab und kommentiert trocken in Untertiteln. Geprüft werden: Ware am Boden, zugestellte Wege und Türen, Flecken und Pfützen, kaputte Lampe, Stapler falsch geparkt, Glätte im Hof. Ohne Mängel: Bonus 400 $ und 40 XP. Sonst 150 $ je Mangel (höchstens 4), jeder einzeln im Logbuch. |
| `loudRadio` | 4 / 1200 s | Personal da | Jemand dreht das Pausenradio voll auf. Mit E leiser drehen; die Laune sinkt etwas. |

**Laune** (0–100, Start 60, wandert 1 Punkt pro 30 s zur Mitte): Arbeitstempo × (0,9 + Laune · 0,002).
- hebt die Laune: Kuchen, Katze, Radio, bestandene Prüfung
- senkt die Laune: Stromausfall, „Ups“, Radio aus

Dazu kommen Sprüche etwa alle 37 s.

**Reklamationen:** Wird ein Auftrag mit schmutziger oder nasser Ware versiegelt, kostet das bei Bezahlung 10 % (schmutzig) bzw. 25 % (nass) des Warenwerts. Das wird als `event:complaint` verbucht.

**Neonröhre:** Die flackernde Röhre über den Regalen lässt sich über die Pinnwand tauschen: 60 $, hält 7200 s.

## Radio, Whiteboard, Lieferscheine

**Radios** (`p_radio`) stehen anfangs im Pausenraum und im Büro (Leon, 04.12.2026: Radio mit aktuellen Liedern, mitnehmen, lauter/leiser).
- Blick aufs Radio: E an/aus · R nächster Sender · Mausrad (oder +/−) lauter/leiser (0–100 %, Start 60 %) · Linksklick mitnehmen (leere Hände).
- Getragen: Musik läuft in der Hand weiter. Geisterbild grün/rot zeigt den Platz, Linksklick stellt ab (jede ebene, freie Fläche in Halle 1/2 und Labor; steht ganz auf, nicht vor Türen/Arbeitsplätzen), R dreht, Rechtsklick stellt zurück.
- Sechs Sender (`js/radiomusic.js`): Lagerwelle 88,4 (Pop) · Radio Gabelstapler 101,7 (Country) · Kanal Kai 93,1 (Talk) · Beton FM 104,2 (Hip-Hop) · Rost & Riffs 99,9 (Rock) · Neonwelle 97,3 (Synthwave).
- Je Musiksender 4 eigene Lieder (frei erfundene Titel/Künstler, im Spiel synthetisiert: Akkorde, Bass, Schlagzeug, Gesang über Formantfilter, Rap). Jeder Sender läuft „live“ weiter, auch wenn niemand zuhört.
- Raumklang: leiser mit Entfernung, Panorama nach Richtung, Wand dazwischen dämpft (ein Strahl alle 0,25 s), Hall nach Entfernung. Erzeugt wird nur, was hörbar ist (≈ 0,6 ms je Takt). Die Hintergrundmusik wird nahe am Radio leiser.
- Bei jedem neuen Lied in Hörweite (10 m): Jingle, Moderation als Untertitel und „Jetzt: Titel von Künstler“. Kanal Kai spricht etwa alle 22 s.
- Er bringt Nachrichten zu dem, was im Spiel passiert: Gummihühner, Razzia, VIP, Einbruch, Prüfung, Sturm, Stromausfall, Katze. Dazu Werbung und Plaudereien.
- Zustand `hx.radio`: `on`, `vol`, `pos` (`[x, y, z, ry]`, fehlt = Ausgangsplatz), `sel` (zuletzt gehörter Sender). Alte Spielstände laden mit Standardwerten.
- Test: `node crate/tools/radio-test.mjs [ordner]` → `RADIO OK`.

**Whiteboard** (`p_whiteboard`): Personal-Notizen, die jede Spielstunde wechseln, dazu Notizen zu Ereignissen.

**Lieferscheine:** Bei etwa jeder dritten Lieferung (35 %) kommt ein Spruch vom Lieferschein als Meldung.

## Erfolge (36, `js/achievements.js`)

- Meldung als Toast mit Fanfare, XP (mit Stufenaufstieg), Ereignis `achievement`.
- Werden gespeichert und auf der Laptop-Pinnwand mit Fortschritt angezeigt.
- Titel stehen in `ach.<id>`, Bedingungen in `achd.<id>` (`js/i18n_hall.js`).

## Laptop-Pinnwand (`js/ev_board.js`)

Die Pinnwand ist ein eigener Reiter (über `ui.extTabs` / `ui.extActs`). Sie zeigt:
- Wettervorhersage
- laufende Vorfälle mit Knöpfen: Dachdecker, Hühner behalten/zurück, Starthilfe, Neonröhre
- letzten Prüfbericht
- Lagerkatze
- Vorfall-Logbuch
- Erfolge

## Dateien

- `js/ev_runner.js`: Ablauf-Schicht, Brücke zum Planer `events.js`
- `js/ev_common.js`: Zustand, Hilfen
- `js/animals.js`: Taube und Katze als animierte Code-Figuren
- `js/ev_visit.js`: Besucher (Prüfer, Dachdecker, Mechaniker)
- `js/ev_hall.js`: Tauben, Katze, Strom, Taschenlampe (H), Leck, Reklamationen, Röhre
- `js/ev_truck.js`: Fehllieferung, Lkw, Fahrer, Gummihuhn
- `js/ev_weather.js`: Gewitter, Schnee, Vorhersage
- `js/ev_staff.js`: Laune, Nickerchen, Kuchen, Ups, Sprüche
- `js/ev_inspect.js`: Prüfer
- `js/radio.js`: Radio, Whiteboard, Lieferscheine
- `js/achievements.js`: Erfolge
- `js/ev_board.js`: Laptop-Pinnwand
- `js/i18n_hall.js`: Texte DE/EN
- `js/sfx_events.js`: Geräusche
- `blender/b_events_hall.py` → `assets/events_hall.glb`

Kleine, kommentierte Ergänzungen in fremden Modulen:
- `data.js`: Waren `x:rubberchicken` / `t:bucket`, Ausbau `pnet`
- `assets.js`
- `interact.js`
- `economy.js`: Laden für `x:`
- `staff.js`: `poses`
- `life.js`: Röhre
- `ui.js`: `extTabs`
- `coopsync.js`: `evAct`
- `main.js`
- `i18n.js`
- `tools/rules.mjs`
- `AUSBAU.md`

## Marken in `hall.glb` (Hallen-Umbau 03.12.2026)

| Marke | Lage (Blender x, y, z; three = x, z, −y) |
|---|---|
| `spot_fusebox` | −14,55, 10,88, 0, Nordwand links neben der Personaltür, Front nach Süden (wie bisher der Ersatzplatz) |
| `spot_emerg_1` | −12,4, 10,88, 2,55, über der Personaltür Nord |
| `spot_emerg_2` | −15,88, −1,3, 2,7, Westwand über der Küchenzeile |
| `spot_emerg_3` | 15,88, 9,35, 2,45, Ostwand innen neben der Hoftür |
| `spot_emerg_4` | 15,62, −3,0, 4,2, Ostwand zwischen Tor 1 und Tor 2 |
| `spot_radio_break` | −13,9, −1,98, 0,76, Nordende des Pausentischs, Front zu den Stühlen |
| `spot_cake` | −13,9, −2,42, 0,76, Tischmitte (Pizza/Zeitung vom Tisch genommen) |
| `spot_whiteboard` | −15,93, −2,35, 0, Westwand der Pausenecke, 1,2 m frei zwischen Feuerlöscher und Küchenzeile; Bier-Neon und Rauchverbot darüber |
| `spot_catbed` / `spot_catbowl` | −14,2, −4,12 / −13,45, −4,2, vor der Büro-Glaswand südlich der Stühle |
| `spot_radio_office` | −15,5, −10,1, 1,5, oben auf dem Tresor |
| `spot_sink` | 9,6, −10,62, 0 (Beckenmitte), Südwand im Stichgang zwischen Werkstatt und Packplatz 3, Front nach Norden |
| `spot_dumpster` | 17,0, 15,0, 0, Hof hinter dem Pflanzkübel, Front nach Osten |

## Ersatzplätze (nur ohne Marke in `hall.glb`)

| Marke | Ersatz [x, y, z, Gier] | Datei |
|---|---|---|
| `spot_fusebox` | −14,55, 0, −10,88, 0 (Nordwand neben der Tür) | ev_hall.js |
| `spot_emerg_1..4` | (−12,4, 2,55, −10,88) · (−15,88, 2,7, 1,3) · (15,62, 4,2, 3,0) · (1,2, 3,1, −10,88) | ev_hall.js |
| `spot_radio_break` | −14,15, 0,76, 1,95, π/2 (Pausentisch) | radio.js |
| `spot_radio_office` | −15,5, 1,5, 10,1, π/2 (Büro) | radio.js |
| `spot_whiteboard` | −15,88, 0,45, 1,25, π/2, 80 % groß (über Mikrowelle/Kaffeemaschine) | radio.js |
| `spot_catbed` / `spot_catbowl` | erster freier Platz aus `CAT_SPOTS` im Pausenraum, Napf 0,75 m daneben | ev_hall.js |
| `spot_cake` | −13,9, 0,76, 2,4 (Pausentisch) | ev_staff.js |
