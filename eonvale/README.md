# Eonvale

Idle-Aufbauspiel in der Draufsicht: ein Tal, drei Zeitalter (Steinzeit → Antike → Mittelalter), allein oder im Koop mit bis zu 6 Spielern.
Statische Seite ohne Build und ohne eigenen Server (Three.js 0.170 per Importmap), Deutsch/Englisch, Maus, Tastatur und Touch.

## Spielablauf
- Orte antippen oder gedrückt halten sammelt von Hand (Tasten 1–6, F = Feuer/Fest). Mehrere am selben Ort: bis zu +25 % je Mitspieler.
- Jedes Zeitalter bringt eine neue Mechanik: **Feuer** hüten → **Leute** auf Berufe verteilen → **Produktionsketten** (Korn → Mehl → Brot, Erz → Werkzeug).
- Nächstes Zeitalter: großes Bauwerk, genug Einwohner, Schlüsselforschung. Dann stimmen alle über den Weg ab: Handel, Wissen oder Krieg (Boni, eigene Fähigkeit, anderes Bauwerk im Mittelalter).
- Alte Bauwerke bleiben als Ruine stehen und wirken weiter. Am Ende beginnt ein neues Tal mit einem Erbstück.
- Niemand da: Das Lager füllt sich weiter, höchstens so viel wie in 10 Minuten Spielzeit.

## Koop
Reiter „Freunde“ → „Tal für Freunde öffnen“ → Link oder 5-stelligen Code schicken. Kein Konto.
- Die Browser sprechen direkt miteinander (PeerJS/WebRTC, Vermittlung über den öffentlichen PeerJS-Dienst). Ein Spieler ist Host und rechnet; alle Aktionen laufen durch `act()` in `js/sim.js` und werden dort geprüft.
- Jeder behält eine Kopie des Tals. Geht der Host, übernimmt automatisch ein Gast unter demselben Code; kommt jemand mit einem weiter gespielten Stand zurück (`rev`), gilt der weitere. Der andere liegt als `.bak` daneben.
- Grenzen: In streng gefilterten Netzen (Firma, Schule, manches Mobilfunknetz) kann die Direktverbindung scheitern. Mitspieler können technisch die IP-Adresse der anderen sehen.

## Dateien
| Datei | Inhalt |
|---|---|
| `js/sim.js` | Spielregeln und Balancing, ohne DOM/Grafik/Netz; liefert nur Ids und Zahlen |
| `js/lang.js` | alle Texte `[de, en]` |
| `js/session.js`, `js/net.js` | allein / Host / Gast, Übernahme, Speichern · PeerJS und lokaler Testkanal |
| `js/scene.js`, `js/models.js`, `js/kit.js` | Tal, Kamera, Bewohner · prozedurale Low-Poly-Modelle (keine GLB) |
| `js/ui.js`, `js/icons.js`, `js/audio.js`, `style.css` | Oberfläche, gezeichnete Symbole, erzeugte Klänge |
| `js/main.js` | Verdrahtung, Startbild |

Spielstände: localStorage `eonvale.v.<CODE>` (dazu `eonvale.me`, `eonvale.lang`, `eonvale.sound`).

## Prüfen
```
node eonvale/tools/rules.mjs                  → RULES OK   Regeln, Texte, Spielstände, Bot-Partien (Balancing: tools/bot.mjs)
node eonvale/tools/play.mjs <ordner>          → PLAY OK    ganze Partie in der Oberfläche, Neuladen, Englisch, Handy
node eonvale/tools/coop.mjs <ordner> [--peer] → COOP OK    drei Spieler; --peer nimmt den echten Weg übers Internet
```
Lokal ansehen: `node tools/site/build.mjs --serve` → http://localhost:8080/eonvale/. Koop allein ausprobieren: zwei Fenster mit `?net=local&me=a` und `?net=local&me=b`.

## Ideen für später
Industriezeit und Moderne (der Sprung am Ende führt bisher in ein neues Tal), mehr Ereignisse je Zeitalter, weitere Erbstücke, Musik.
