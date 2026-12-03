# Zufallsereignisse (`js/events.js`)

Ein kleiner Ereignis-Planer plus die Ereignisse „Laden & Unterwelt“. Andere Module (z. B. Halle, Wetter, Personal) melden ihre Ereignisse über dieselbe Schnittstelle an.

## Planer

- Alle **20 s Spielzeit** ein Wurf (`SLOT`). Mit **16 %** Chance (`CHANCE`) startet ein Ereignis. Das Ereignis wird gewichtet aus allen gewählt, deren Abklingzeit vorbei ist und deren `when(ctx)` wahr ist.
- **Nie im Tutorial** (`S.tut < TUT_STEPS.length`), **nie während einer Razzia** (`police.R` / `S.raid`), immer nur **ein** Ereignis gleichzeitig. Danach folgen **45 s Pause** (`GAP`) und die Abklingzeit des Ereignisses.
- Deterministisch: Der Wurf ist eine reine Funktion von `S.seed`, Zeitschlitz und Spielzeit. Ein gespeicherter Spielstand würfelt also gleich weiter.
- Zustand in `app.eco.S.evs`. Er wird mitgespeichert und im Koop an die Gäste gespiegelt: `{ slot, gap, cd, cnt, n, cur, say, fake, hot, rival, log }`.
- Häufigkeit (Test, 3 Spieltage, Laden offen, Stufe 6): etwa 3–5 Ereignisse pro Spieltag.

## Schnittstelle

```js
app.randomEvents.register({
  id: 'meinEreignis',        // eindeutig; auch i18n-Schlüssel 'ev.<id>' (Titel) und app.firstTime?.('ev.<id>')
  weight: 1,                 // Gewicht bei der Auswahl
  cooldown: 300,             // s Spielzeit bis zum nächsten Mal
  dur: 120,                  // geschätzte Dauer (nur für dryRun)
  when(ctx) { return ctx.hour > 8; },   // Bedingung
  start(ctx, opts) { … },    // false = doch nicht (kurze Sperre 30 s); Daten in ctx.E.cur ablegen (wird gespeichert)
  update(dt, ctx) { … },     // nur Host; Rückgabe truthy = Ende mit diesem Ergebnis
  end(ctx, result) { … },    // aufräumen
  save() { return {…}; },    // eigene Daten außerhalb von E.cur (optional)
  load(d) { … },             // nach dem Laden; danach resume(ctx) oder Abbruch
  resume(ctx) { … },         // optional: läuft ein Ereignis beim Laden, false = sauber abbrechen
});
```

`ctx` = `{ app, eco, S, E, t, hour, night, level, rep, heat, shop, lab, raid, queue, truce, has(id), u(key), rng(...k), say(who, key, vars), done(result) }`.

Eingebaute Ereignisse halten ihren Zustand vollständig in `E.cur`. Fremde Ereignisse ohne `resume` laufen nach dem Laden weiter, wenn sie `save`/`load` haben.

- **Entwicklung/Test:** `app.events_.force('<id>', opts)`, `app.events_.list()`, `app.events_.state()`, `app.randomEvents.dryRun(t0, t1, flags)`.
- **Signale:** `app.events('randomEvent', { id, phase: 'start' | 'end', r })`.
- **Hinweise beim ersten Mal:** `app.firstTime?.('ev.<id>')` (Text `evh.<id>`).
- **Untertitel:** `ctx.say(who, key, vars)` zeigt `ev.who.<who>` und `ev.say.<key>` unten im Bild (6,5 s). Der Countdown oben erscheint, solange `E.cur.dl` gesetzt ist.
- **Koop:** Die Logik läuft nur beim Host (`update`). Bilder (Lieferwagen, Lampe, Scheine, Graffiti, Anzeigen) sind reine Funktionen von `S.evs` + Spielzeit und laufen in `frame` auch beim Gast. Gast-Tasten (E/F/RMB) gehen über `coop.js` an den Host. Der Händler am Lieferwagen kommt über `figs()` in die Figurensynchronisation.

## Ereignisse Laden & Unterwelt

| id | Gewicht / Abklingzeit | Bedingung | Ablauf |
|---|---|---|---|
| `oddCustomer` | 3 / 240 s | Laden offen, < 4 in der Schlange | Einer von 10 Sonderkunden mit eigener Figur (`people.LOOKS`, Requisiten aus `events.glb`) und Sonderbestellung. Ware mit RMB übergeben (auch in Teilen). Bezahlt Warenwert × Faktor + Trinkgeld, Ruf +2. |
| `vip` | 1,2 / 600 s | Laden, ab 10 Uhr, Stufe ≥ 2 | Drängelt vor, 2–3 Posten, Frist 150–240 s (Uhr oben). Pünktlich: Ware + Bonus max(800, 60 % der Ware), Ruf +6. Bis 60 s zu spät: Bonus sinkt linear auf 0, Ruf +2. Danach geht er: Ruf −8, Rechnung $500 (`event:vipFee`); schon gelieferte Ware wird bezahlt. |
| `fakeMoney` | 1,5 / 400 s | Laden | Kunde zahlt bar, Scheine liegen am Fenster. 72 % Blüten. E auf die UV-Lampe: Bei echten Scheinen leuchtet der Sicherheitsfaden, bei Blüten fehlt er und die LED blinkt rot. F = ablehnen: Bei Blüten flucht der Kunde und geht, +15 XP; bei echtem Geld Ruf −3 (plus der übliche Verlust für einen verärgerten Kunden). Verkauf mit Blüten: erst bezahlt, 90–180 s später bucht die Bank 45–100 % wieder ab (`event:counterfeit`). Ausbau **Geldprüfgerät** (`shop_uv`, $1800, Stufe 3) prüft von selbst. |
| `undercover` | 1,2 / 500 s | Laden, Hitze ≥ 15 oder Labor, Hitze < 85 | Will Droge aus dem Lager oder Pistole. 72 % echter Fahnder: Ohrhörer, Funkgerät am Gürtel (knistert in < 6 m, Untertitel), strahlend weiße neue Schuhe, liest vom Zettel, Preisschild am Ärmel. Sonst nervöser Zahnarzt (Zettel + Preisschild, kein Funk). Verkaufen an den Fahnder: Hitze +35. F: „Gute Nase“ +25 XP. F beim Zahnarzt: Ruf −3 (plus verärgerter Kunde). |
| `blackMarket` | 1,4 / 900 s | nachts (21–4 Uhr), Stufe ≥ 2, keine Razzia | Lieferwagen „FRESH FISH“ fährt durchs Tor und parkt im Hof. Die Hecktüren gehen auf, der Händler steht dahinter. 4–6 Waren (seltene Waffen, auch über der eigenen Stufe, und Anbauteile) zu 55–75 % des Werts, E = kaufen. Die Ware fällt hinter den Wagen, ist einen Spieltag **heiß** (Hitze +4…8 je Kauf) und wird bei einer Razzia beschlagnahmt (`police.contraband`). Der Wagen fährt nach 150 s, bei Tagesanbruch, Razzia, Ausverkauf oder F auf den Händler wieder ab. |
| `rivals` | 0,8 / 1200 s | Laden, Stufe ≥ 4, keine Waffenruhe | Don Waschbär am Fenster. 60 % **Deal**: E = annehmen, dann 3 min Zeit für die Ware zu 70 % des Preises → Ruf +10, 2 Spieltage Ruhe. Sonst **Schutzgeld** 2 % des Kontos ($500–5000): E = zahlen → 2 Tage Ruhe. Ablehnen (F), 45 s ignorieren, Frist verpasst oder kein Geld → nach 60–150 s **Sabotage**: *Reifen* (nächster ausfahrender Lkw bekommt den Vorfall `sabotage`, +45 s) oder *Graffiti* an der Ladenwand (Ruf −0,5 pro Minute, 4× E zum Abschrubben, danach Ruf +1). |

### Ereignisse anderer Module

| id | Modul | Gewicht / Abklingzeit | Bedingung | Ablauf |
|---|---|---|---|---|
| `burglary` | `burglars.js` (AUSBAU.md §6) | 6 / 400 s | 21:30–4 Uhr, Stufe ≥ 2, Spielzeit ≥ 900 s, höchstens einer je Nacht, Nacht-Wurf < Einbruchchance | 2–4 Einbrecher brechen ein Tor auf, holen Tresorgeld und Ware. Ende, sobald alle am Boden oder geflohen sind. Nach dem Laden beginnt ein laufender Einbruch neu. |

### Sonderkunden

| Typ | Figur | Bestellung | Bonus |
|---|---|---|---|
| granny | Oma Hilde (Glockenhut, Brille, Perlen, Handtasche, Stock) | 2× Schrot „gegen die Tauben“ | 50 % Trinkgeld |
| prepper | Gasmaske, Rucksack | 2× 9 mm, 1× Schrot, Taschenlampe | 25 % |
| hero | Stirnband, Pilotenbrille | 2× dieselbe Pistole („eine für jede Hand“) | 30 % |
| collector | Melone, Monokel | Waffe mit genau 1 Anbauteil | × 1,6 |
| yogi | Yogamatte, Stirnband | Pistolen-Schalldämpfer („innere Ruhe“) | 20 % |
| tourist | Fischerhut, Kamera | irgendeine Munition | 100 % |
| bureaucrat | Brille, Klemmbrett | genau 3× 9 mm | 15 % |
| knight | Ritterhelm, Schild | 2× .45 | 30 % |
| influencer | Selfiestick, Pilotenbrille | Waffe mit Laser | × 1,5, Ruf +4 extra |
| neighbor | Bademantel, Tasse, Brille | Schalldämpfer – bringt ihn nach 3,5 s zurück | zahlt 25 % „Beratung“ |

## Dateien

- `js/events.js`: Planer, Ereignisse, Sonderfiguren (`LOOKS`), Anzeigen, Geräusche (`s_ev_*`).
- `blender/b_events.py` → `assets/events.glb`: UV-Prüflampe `p_uvlamp`, Geldbündel `ev_cash` (Teil `strip`), Eimer `ev_bucket`, Lieferwagen `ev_van` (Türen, Räder, Warenplätze, Händler-/Abwurfpunkt), 29 Requisiten `acc_*`.
- Kleine Haken in `people.js` (`LOOKS`, `dress`), `shop.js` (Sonderkunden), `police.js` (heiße Ware), `coopsync.js` (Händler-Figur), `data.js` (`shop_uv`).
- Test: `node crate/tools/events-shop-test.mjs [ordner]` → `EVENTS-SHOP OK`.

## Hallen-Ereignisse

Die Hallen-Ereignisse melden sich über `js/ev_runner.js` (`app.hallEvents`) bei diesem Planer an. Das sind: Tauben, Katze, Stromausfall, Dachleck, Fehllieferung, Lkw, verirrter Fahrer, Gewitter, Schnee, Nickerchen, Kuchen, „Ups“, Prüfer und lautes Radio.
Sie belegen den Planer nur während ihrer Akutphase; die Folgen laufen dort weiter. Gewitter und Schnee kommen nach Vorhersage (Gewicht 0, nur `force`).
Details stehen in `EVENTS-HALL.md`, der Test ist `node crate/tools/events-hall-test.mjs` → `EVENTS-HALL OK`.
