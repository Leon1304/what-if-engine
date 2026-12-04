# Imperium, Macht & Schutz, Luxus (Leon 04.12.2026)

Wofür das viele Geld? Für ein eigenes Imperium im Hafenviertel, für Leute mit Einfluss und Schutz und für Luxus, den man zeigen kann.

Logik `js/empire.js` (`app.empire`, Aktionen `app.empAct(n, id, v)`, Koop-Gast per RPC `empAct`), Daten `js/data.js` (`EMP_*`, `LUX_*`, `SLOT`),
Texte `js/i18n_empire.js`. Zustand `eco.S.emp` (Spielstand, Koop-Spiegel; alte Spielstände bekommen einen leeren Zustand).
Test: `node crate/tools/empire-test.mjs` → `EMPIRE OK`.

## Laptop-Reiter „Imperium“ (Krone)
Stadtkarte des Hafenviertels (Hafen, Gewerbegebiet, Altstadt, Zentrum) mit 10 Geschäften; Punkt anklicken → Karte rechts.
Oben: Einnahmen je Spieltag, Kosten (Kontakte + Wachleute) je Spieltag, Zahl der Geschäfte, Revierkämpfe gewonnen : verloren.

## Geschäfte (`EMP_PROPS`)
Einnahmen laufen ständig (je Spieltag = 1200 s Spielzeit), gebucht alle 30 s als „Imperium“. Ausbau 1–3: je Stufe +40 % Einnahmen (Kosten ×0,5/×1/×2 des Kaufpreises).

| Geschäft | Viertel | Preis | Stufe | $/Tag | Vorteil |
|---|---|---|---|---|---|
| Hafenkiosk | Hafen | 8 000 | 2 | 900 | – |
| Waschsalon | Altstadt | 22 000 | 3 | 2 000 | Hitze sinkt 35 % schneller |
| Autowerkstatt | Gewerbe | 35 000 | 3 | 2 600 | Lkw-Touren 12 % kürzer |
| Bar | Altstadt | 55 000 | 4 | 4 200 | +20 % Ladenkunden |
| Schützenverein | Gewerbe | 70 000 | 5 | 4 800 | Aufträge +6 % |
| Hafenlager 7 | Hafen | 95 000 | 5 | 5 200 | Großhandel −8 % |
| Nachtclub | Zentrum | 160 000 | 6 | 11 000 | +12 % Ruf je Auftrag |
| Spedition | Hafen | 240 000 | 7 | 14 000 | Großabnehmer +10 % |
| Kasino | Zentrum | 420 000 | 8 | 26 000 | – |
| Containerterminal | Hafen | 800 000 | 9 | 42 000 | Lieferungen 30 % schneller, Großabnehmer +10 % |

Vorteile wirken über `eco.perk(name)` (economy.js `_pk`): `delivery`, `trip`, `buy`, `customers`, `heatGain`, `heatDecay`, `raidP`, `fine`, `contract`, `xp`, `buyer`, `rent`.
Mehrere Quellen multiplizieren sich. Beschädigte Geschäfte bringen weder Einnahmen noch Vorteil.

## Rivalen – Don Waschbär (`EMP_RIVAL`)
Ab 2 Geschäften (oder 1 Geschäft ab Stufe 4) alle 25–45 min ein Angriff auf ein zufälliges eigenes Geschäft, **120 s Vorwarnung** (Meldung, rotes „!“ am Reiter).
- **Schutzgeld** (15 % des Kaufpreises): Angriff abgewendet.
- **Wachtrupp** (2 500 $ + 3 % des Kaufpreises): halbiert die Verlustgefahr.
- **Schutz** 0–3 (dauerhaft, 12/25/45 % des Kaufpreises): Verlustgefahr 70 / 40 / 18 / 5 %.
Verloren → Geschäft beschädigt, geschlossen bis zur Reparatur (25 % des Kaufpreises). Gewonnen → +60 Ruf.

## Macht – Kontakte (`EMP_CONTACTS`)
Abo je Spieltag; erster Tag beim Abschluss, dann zu Tagesbeginn. Fehlt das Geld, springt der Kontakt ab.

| Kontakt | Stufe | $/Tag | Wirkung |
|---|---|---|---|
| Hafenmeister | 3 | 2 500 | Bestellungen 40 % schneller |
| Polizeichef | 4 | 4 500 | Hitze ×0,7, Razzien ×0,4 |
| Richter | 5 | 3 500 | Bußgeld ×0,2 |
| Bürgermeister | 6 | 6 500 | Miete und Strom ×0,6 |

## Schutz – Sicherheitsdienst (`EMP_GUARDS`)
Braucht den Ausbau **Wachhaus** (Sicherheit, 15 000 $, Stufe 4). Bis 3 Wachleute: Einstellen 6 000 $, Lohn 1 800 $ je Spieltag.
Einbruchchance ×1 / 0,7 / 0,45 / 0,25 (`burglars.chance()` fragt `empire.guardF()`). Lohn nicht bezahlt → alle kündigen.
Geplant (Phase 3): Wachleute als Figuren, nachts auf Streife, schießen auf Einbrecher.

## Luxus
Neue Ausbau-Kategorie **Luxus**:
- **Grundstück Süd** (60 000 $, Stufe 4): Die Gasse hinter den Hallen wird Privatgelände, Tor vom Hof, Pflaster, Zaun, Licht. Kulisse dahinter rückt nach Süden.
- **Garage** (45 000 $, Stufe 5): 3 Stellplätze. Autos im Imperium (Vantage GT 85 000, Bulldog 770 110 000, Atlas Prestige 140 000, Stiletto X 450 000); Verkauf zu 60 %.
- **Chef-Lounge** (120 000 $, Stufe 6): Bar, Billard, Spielautomat, Sofa mit Fernseher, Trophäenwand mit vergoldeten Waffen (`LUX_TROPHIES`).
- **Spielautomat** (`SLOT`): Einsatz 100 / 1 000 / 10 000, drei Walzen; Auszahlung im Mittel ~70 %.

## Phasen
1. Logik, Reiter, Texte, Test (fertig).
2. Blender-Modelle in voller Detailstufe (Grundstück Süd, Garage, Lounge mit Einrichtung, Wachhaus, 4 Autos, goldene Waffen) – erst Vorschaubilder an Leon, dann Einbau.
3. Fahrbare Autos (Grundstück + Hof), Wachleute als Figuren, Spielautomat in der Lounge bedienbar.
