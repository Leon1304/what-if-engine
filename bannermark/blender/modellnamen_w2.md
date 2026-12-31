# Modellnamen und bewegliche Teile der Welle 2, Völker 45–53 (Gerüst-Agent, verbindlich)

Grundlage sind modellnamen.md und modellnamen_w1.md (Namensschema 27 → N, alle Gruppen nN, lN, vN, mN, hiN wie dort). Hier stehen nur Abweichungen und Zusätze. Basis zum Abzweigen: Branch bm-geruest3.
Die Bauskripte (build_all.py, fein.py, pack.mjs) sind für alle neun Völker schon eingetragen; Modell-Agenten ändern daran nichts. Dateien je Volk: `blender/<k>.py`, `volk_<k>.py`, `annex_<k>.py`, `eigen_<k>.py`, `schiffe_<k>.py`, mit k = pestaerzte, waldgeister, schattenorden, atlanter, terrakotta, drachenreiter, himmelsflotte, uhrwerker, zwerge.
Solange ein Modell fehlt, zeigt das Spiel den gemeinsamen Ersatz. Teile einzeln zu liefern stört nicht.

Für jedes Volk N gleich:
- **nN.glb:** hall_0_N … hall_2_N · fhome_N_{0,1,2} jeweils ohne Zusatz, _b, _c · uniq_N · nN_{barracks,range,stable,market,temple,tower}_{0,1} · nN_{arms,know,siege,castle,store,wood,stone,harbor}_0 · nN_walls_c, nN_walls_a, nN_gates (Teil `door`) · u_{worker,scout,spear,sword,archer,xbow,rider,knight,healer,banner,gunner,musk,skirm,gren,drag,keg}_fN, dazu _1 für worker, spear, sword, archer, rider · u_fN
- **lN.glb:** l4_/l5_ vor hall_2_N, fhome_N_{0,1,2}{,_b,_c}, nN_{barracks,market,range,stable,temple}_1, nN_{know,castle,siege,arms,tower}_0, nN_tower_1 · u_{guard,rep,cuir}_fN
- **vN.glb:** u_{xbow,musk,guard,skirm,gren,cuir}_vN · u_spNa_vN · u_spNb_vN · Zubehör laut Tabelle
- **mN.glb:** u_{war,cog,troop}_vN, Teile `mast`, `oarL`, `oarR` (alle drei Pflicht, auch ohne Segel oder Riemen: dann etwas Kleines)
- **hiN.glb:** macht blender/fein.py von selbst

Regeln wie bisher: Fußfigur = leg0, leg1, armR, armL. Reiter = leg0–leg3, armR, armL. Blick nach +z, Füße bei y = 0, 1 Einheit = 1 m, Schild auf der −x-Seite. leg-Teile untereinander und wheel-Teile untereinander mit gleicher Eckenzahl. Spielerfarbe (`t`) groß an jeder Figur, jedem Gebäude (außer walls_a) und jedem Schiff. Geschosse und Zubehör (`p_…`) sind ein Netz ohne Teile.
Stil: Low Poly, freundlich lesbar. Nichts Ekliges oder Grausames: keine Beulen, keine Leichen, keine Skelette.

## 45–49 (Teil A): eigene Einheiten und Zusatzmodelle
| Volk | Eigene Einheit | spNa | spNb | Zusätzliche Modelle (Pflicht) |
|---|---|---|---|---|
| 45 pestaerzte | u_f45 Fuß: Schnabelmaske, breiter Hut, langer Mantel, Gürtel voller Phiolen, eine grüne Phiole in armR | Fuß: Flöte in armR, bunter Umhang, zwei Ratten fest am Rocksaum | u_sp45b_v45 Fuß mit **Schubkarren** vor sich: leg0, leg1, wheel0, wheel1, armR, armL; Karren (Laterne, Schaufel, Decke; keine Körper) fest im Rumpf, Gesamtlänge höchstens 1,5 | **p_phiole** in v45: bauchige Flasche mit grünem Sud, Länge um 0,22, Mitte im Ursprung · **p_ratten** in v45: Gruppe aus fünf laufenden Ratten, Blick +z, Durchmesser um 0,9, höchstens 0,16 hoch |
| 46 waldgeister | u_f46 **Baumhirte**: gehender Baum, 1,9 bis 2,2 hoch, Teile leg0, leg1 (Wurzelfüße), armR, armL (Äste), Gesicht in der Rinde, Krone mit Schärpe in Spielerfarbe | Fuß, klein (0,75-fach), knorrig, Blätterschopf | u_sp46b_v46 **Irrlicht**: schwebende Lichtkugel mit Blätterkranz, Unterkante y 0,35, Mitte y 0,65, nur armR und armL (kleine Lichtschweife), **keine Beine** | **u_f46_1** in n46: derselbe Baumhirte **verwurzelt**: Füße als breites Wurzelwerk im Boden, Durchmesser um 1,3, dieselben vier Teile · **p_irrlicht** in v46: Lichtfunke mit Schweif nach −z, Länge 0,3 · **p_wurzel** in v46: Wurzelschlinge um einen Festgehaltenen, Ring mit Halbmesser 0,34, bis 0,4 hoch · **p_schoessling** in v46: Keimling mit zwei Blättern und Erdhügel, 0,35 hoch (steht auf wachsenden Baustellen) |
| 47 schattenorden | u_f47 Fuß: Kapuze, Halstuch in Spielerfarbe, Dolch in jeder Hand | Fuß: Sack auf dem Rücken, Seil am Gürtel, kurzer Dolch in armR | Fuß: langer Mantel, Stab mit dunkler Kugel in armR | **p_schatten** in v47: dunkelviolette Kugel mit Schweif nach −z, Länge 0,35 |
| 48 atlanter | u_f48 Fuß: Dreizack in armR (1,5 lang), Muschelschild an armL, Helm mit Flosse | Fuß: großes Schneckenhorn in armR, das zum Mund reicht | Fuß: Kristallwerfer beidhändig, leuchtender Kristall vorn, Wassertank auf dem Rücken | **p_strahl** in v48: Wasserstrahl, Länge 0,8 nach +z, Dicke 0,08 · **p_welle** in v48: Wellenkamm, 0,9 breit (x), 0,35 hoch, Kamm nach +z |
| 49 terrakotta | u_f49 Fuß: Schuppenpanzer aus Ton, Haarknoten, Hellebarde (Ge) in armR; Haut und Rüstung tonfarben, Tuch und Schulterband in Spielerfarbe | Fuß, Armbrust im Anschlag | u_sp49b_v49 **Bronzewagen**: leg0–leg3 (je Teil zwei Pferdebeine der vier Pferde nebeneinander), wheel0, wheel1, armR, armL (Arme des Armbrusters); Lenker und Hellebardier fest im Modell; Schirm in Spielerfarbe; Länge samt Pferden höchstens 2,7, Breite höchstens 1,5 | **p_scherben** in v49: Häufchen aus Tonscherben mit Helmstück, Durchmesser um 0,6, höchstens 0,18 hoch (liegt statt eines Gefallenen) |

Hautton: Terrakotta-Krieger sind überall aus Ton (auch Hände und Gesicht), Waldgeister aus Rinde und Laub, Atlanter leicht bläulich mit Flossenohren. Pestärzte tragen immer die Maske, der Schattenorden immer Kapuze oder Tuch vor dem Gesicht.
Reiter: 46 Hirsch, Elch und Reh statt Pferd · 48 Pferd mit Flossenmähne und Schuppen · 49 Pferd aus Ton · 45 und 47 dunkle Pferde mit Decke. Alle mit denselben Teilen wie ein Pferd.

### Haltung, für die die Arme gebaut werden (Vorbild in Klammern)
- f45 wirft mit armR (u_gren) · sp45a schlägt mit der Flöte (u_sword ohne Schild) · sp45b beide Hände vorn an den Holmen, schlägt mit der Schaufel (u_sword ohne Schild)
- f46 schwere Schläge von oben (u_sword) · sp46a Klauenhieb (u_sword ohne Schild) · sp46b armR nach vorn (u_archer)
- f47 zwei Dolche (u_sword ohne Schild) · sp47a Dolch (u_sword ohne Schild) · sp47b Stab nach vorn (u_archer)
- f48 stößt mit dem Dreizack (u_spear mit Schild) · sp48a Horn am Mund (u_archer) · sp48b im Anschlag (u_xbow)
- f49 stößt und hackt (u_spear ohne Schild) · sp49a im Anschlag (u_xbow) · sp49b Armbrust im Anschlag vom Wagen (u_f18)

### Bauweise und Bauten
- **45:** Fachwerk mit hellgrauem Putz, steile dunkelgrüne Schieferdächer, Räucherschalen an den Türen, Kräuterbündel unter der Traufe, Fahnen in Spielerfarbe. **uniq_45 Siechenhaus:** langes Hospital mit Laterne auf dem First, Arkadengang, davor vier Kräuterbeete und ein Brunnen. **Schiff Quarantäneschiff:** Kogge mit gelber Flagge und vier Räucherpfannen an der Reling.
- **46:** nichts ist gezimmert: Stämme, geflochtene Äste, Pilz- und Blätterdächer, Moos, kleine Lichter. Mauern = lebende Hecke mit Dornen, Tor aus zwei gebogenen Stämmen. Kein Mauerwerk. **uniq_46 Weltenbaum:** gewaltiger Baum, 6 bis 7 hoch, Wurzelbögen als Eingang, Plattformen, Lampions und Bänder in Spielerfarbe. **Wurzelschiff:** gewachsener Rumpf, Blattsegel, Wurzeln als Rammsporn.
- **47:** schwarzer Stein und dunkles Holz, spitze Türme, schmale violette Fenster, schlichte Vorhänge in Spielerfarbe. **uniq_47 Verborgene Zitadelle:** gedrungene Festung, halb im Fels, Dach mit Felsen und Büschen getarnt, ein schmaler Turm. **Schleichschiff:** flach, schwarz, zwei schwarze Dreieckssegel mit Streifen in Spielerfarbe, umwickelte Riemen.
- **48:** heller Muschelkalk, runde Kuppeln aus Perlmutt, Säulen mit Korallen, türkise Kristalle. Muss auf trockenem Land stimmen. **uniq_48 Kristallbrunnen:** großer Kristall über einer Schale, drei Wasserbögen, Säulenring; das Becken ringsum zeichnet das Spiel. **Walkampfschiff:** Wal mit Panzerplatten und hölzernem Turm, Rücken über Wasser, Schwanzflosse als `oarL`/`oarR` geteilt, Fahnenstange als `mast`; Rumpf höchstens 1,25-mal so breit wie üblich.
- **49:** gestampfter Lehm, rote Holzsäulen, graue Ziegeldächer, Tonfiguren neben den Türen. **uniq_49 Grabhügel des Kaisers:** abgestufter Grashügel (Pyramidenstumpf, drei Stufen, 3 bis 3,5 hoch), Eingang mit zwei Wächterfiguren nach +z, davor eine offene Grube mit Reihen von Tonkriegern. **Tonkrieger-Dschunke:** Lattensegel, bronzener Drachenkopf, Tonkrieger an der Reling.
- Grundfläche jedes uniq wie bei den anderen Völkern (siehe uniq_37 bis uniq_44).

## 50–53 (Teil B ergänzt diesen Abschnitt; Namen und Teile sind schon in den Bauskripten)
| Volk | Eigene Einheit | spNa | spNb | Zusätzliche Modelle |
|---|---|---|---|---|
| 50 drachenreiter | u_f50 Drache (Flieger): flapL, flapR, neck, tail, claw, wie u_drache | u_sp50a_v50 Fuß, Speer | u_sp50b_v50 Jungdrache am Boden: leg0–leg3, head, tail | – |
| 51 himmelsflotte | u_f51 Luftschiff (Flieger): prop, prop1, prop2, rudder, basket, bag | u_sp51a_v51 Ballon (Flieger): basket, bag, wie u_ballon | u_sp51b_v51 Fuß | **u_sp51b_v51_1** in v51: am offenen Fallschirm |
| 52 uhrwerker | u_f52 Koloss: leg0, leg1, armR, armL | Fuß | Fuß | – |
| 53 zwerge | u_f53 Fuß, breiter Schild | Fuß | Fuß | **p_erdhaufen** in v53: Erdhaufen am Tunnelende |

Reiter der Zwerge: Widder (rider) und Keiler (knight, drag, cuir), Teile wie beim Pferd. Flieger haben kein Nahmodell.
uniq_50 Drachenhorst · uniq_51 Ankerturm · uniq_52 Große Uhr · uniq_53 Runenschmiede. Schiffe: Drachenkopfschiff, Fesselballonschiff, Schaufelraddampfer, Eisenklad.

Gruppen in build_all.py (WELLE2): p_phiole, p_ratten → v45 · u_f46_1 → n46 · p_irrlicht, p_wurzel, p_schoessling → v46 · p_schatten → v47 · p_strahl, p_welle → v48 · p_scherben → v49 · u_sp51b_v51_1 → v51 · p_erdhaufen → v53.
Dreiecksgrenzen wie bisher (tools/pack.mjs, Grenze der Figuren in tools/features.mjs; u_guard_fN wird leicht zu schwer).
