"""Baukasten für die acht Belagerungsgeräte je Volk im neuen Bildstil (Ramme, Katapult, Speerschleuder, Blide, Feldkanone, Bombarde, Haubitze, Drehkanone).

ABLAUF für Volk f
  1. blender/stilg_<f>.py schreiben (Muster unten, fertige Beispiele stilg_0.py und stilg_8.py). Alle 68 Völker können alle acht Geräte bauen (blender/geraete.json)
  2. Ansehen:  Blender -b --factory-startup --python blender/stilg_<f>.py -- bild.png [ram cat …]      wenige Sekunden, ohne Fenster
  3. Bauen:    dasselbe ohne „-- …“ → assets/raw/sg<f>.glb und blender/neustil/<f>g.json, meldet Dreiecke und Maße (ACHTUNG = außerhalb der Grenzen)
  4. Packen:   node tools/pack.mjs sg<f>      danach node tools/stil.mjs <f>
  5. Im Spiel: node tools/stilbild.mjs <ordner> <f> geraete [--phase=stand,fahrt,laden,schuss] [--nur=ram,cat] [--zoom=6]      --alt zeigt die alten Geräte

MUSTER
  import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
  from stilgkit import *
  A = Art(holz=0x6b4428, balken='rund', rad='scheibe', schild='rund', zeichen=sonne_, fahne='schweif')
  GER = dict(ram=lambda k: ramme(k, A, kopf_tier('eber', .17, M_BRONZE), 'zelt', D_LEDER, auf=auf_fellen()), cat=lambda k: katapult(k, A, 'joch', 'fell', 'flecht', 'korb'), bal=lambda k: speerschleuder(k, A, 'rueck'),
      treb=lambda k: blide(k, A, 'dreibein', 'steine', 'fell'), can=lambda k: kanone(k, A, 'vase'), bomb=lambda k: bombarde(k, A, 'stab', EISEN), how=lambda k: haubitze(k, A, 'glocke'), gat=lambda k: drehkanone(k, A, 6, schild_='rund'))
  if __name__ == '__main__': los(13, GER)

WAS DIE GERÜSTE FESTHALTEN (nicht ändern, sonst passen Mannschaft, Schuss und Räder nicht): Achsen y oben, +z vorn, +x rechts; bewegte Teile und Drehpunkte in TEILE, Räder wheel0… in der Reihenfolge von raeder(), Mündungen can z .95/y .54, bomb .8/.66, how .62/.95, gat .9/.54.
  Die Mannschaft steht hinten (z um −1) und seitlich (x ±.45 bis ±.86): dort nichts Breites anbauen. Grenzen: 4000 Dreiecke je Gerät, Breite und Länge ×.77 bis 1.28, Höhe ×.72 bis 1.38 gegen MASSE, alle Räder eines Geräts gleich und ohne Zufall.
ART (Felder für das ganze Volk): holz holz2 holz3 (Rahmen, Zweitfarbe, dunkel) · hell (Stamm, Arm, Stirnholz) · eisen (Beschlag; Metallgrau immer leicht bläulich, sonst wird es im Spiel Stein) · zier (M_GOLD, M_BRONZE, M_KUPFER) · seil
  balken = kant | rund | bambus | schnitz | stein | knorrig · rad = speichen | scheibe | rolle | kreuz | stein | guss | zahn | sonne · speichen (Zahl) radfarbe nabe · schild = Form aus stilkit.FORMEN (rund oval eck wappen drachen mond zulu acht tartsche) · muster (Farbliste statt Spielerfarbe, T erlaubt) rand
  zeichen = Funktion (k, r): stern_ scheibe_ kreuz_ halbmond_ sonne_ adler_ oder eigene aus bild(k, r, Umriss, Farbe) · fahne = schwalbe vexillum spitz gerade nobori schweif federn keine · spitze(k) = Aufsatz der Stange. A.neu(feld=…) für ein einzelnes Gerät
GERÄTE (alle Parameter stehen in der Funktionszeile und ihrer Beschreibung)
  ramme(k, A, kopf, form, deck, …)   kopf: kopf_faust kopf_spitze kopf_hammer kopf_keil kopf_bohrer kopf_stein kopf_tier(art, r, c, c2) · form: giebel tonne panzer walm asia zelt flach spitz None · deck: D_T (Ziegel in Spielerfarbe) D_LEDER D_SCHILF D_PALME D_STROH D_GRAS D_HOLZ D_SCHIEFER D_STEIN D_BLEI D_KUPFER D_GOLD D_MOENCH D_MOENCH_T D_GLASUR D_TUCH D_TUCH_T
                                     auf: auf_schilde(A, n) auf_fellen() auf_stacheln() · seite: bretter schilde tuch streifen fell matte flecht tafel None
  katapult(k, A, bau, seite, schirm_, becher, …)   bau: bock onager joch gabel saeulen · schirm_: bretter tor schilde flecht tuch streifen fell None oder Funktion · becher: loeffel korb schlinge schale · geschoss: stein topf feuer kugel dorn eis · bock_zier(k) auf dem Querbalken
  speerschleuder(k, A, bogen, gestell, …)   bogen: torsion stahl rueck holz doppel drei · gestell: karren saeule bock · bug(k) Zier vorn, platte_ Schild, bolzen(k) Spitze
  blide(k, A, bau, gewicht, seite, geschoss, …)   bau: bock turm dreibein saeule tor · gewicht: kasten steine blei fass korb fels block · haspel: rad speichen · y-Achse fest auf 1,3
  kanone / bombarde / haubitze(k, A, rohr_, c, maul_=…)   rohr_: feld glatt stab kammer vase glocke saeule · c: M_BRONZE EISEN M_KUPFER M_GOLD oder Holzfarbe (Holzrohr mit Reifen: 'stab', EICH2) · maul_: drache tiger loewe krokodil wolf hai (maulfarbe) · lafette_: wangen schlitten kasten geschnitzt · lc: Farbe (T = Spielerfarbe) · bett (Bombarde): balken schlitten stein
  drehkanone(k, A, laeufe, c, schild_=…)   schild_: Form, zinnen, fluegel, None · trichter: trichter kasten trommel · maul_: Tier unter den Läufen
  extra(k) hängt an jedes Gerät eigene Teile, am_arm(k), am_stamm(k), am_rohr(k) an das bewegte Teil (Ursprung = Drehpunkt)
TEILE ZUM ANBAUEN: daechlein spitzhut schild tuch fahne wand schirm winde tier maul holz balken walze ring beschlag seilrolle leine, aus stilbau dreh koerper knauf, aus stil rohr kugel platte
DREIECKE: Ramme 2800–4700 (Deckung zählt: ms größer = weniger Ziegel, D_MOENCH erst ab ms .9; walm und bambus sind teuer) · Katapult 3000–3900 · Speerschleuder 1700–2500 · Blide 2900–4000 · Kanone 1700–2600 · Bombarde 2700–3500 · Haubitze 1900–2800 · Drehkanone 1700–2500 · tier 430–670 · maul 420–700 · schild 50–130
STOFFE im Spiel (js/stil.js geraet): Marken M_GOLD M_BRONZE M_KUPFER FELL_… und bläuliches Grau werden Metall oder Fell, Braun und Rot Holz, helles sattes Gelb Stroh, Graubraun Stein, 't' Tuch (bläuliche 't'-Ziegel wie ZIEGEL bleiben glatt), 'g' leuchtet

VORSCHLÄGE: ein bis zwei Merkmale je Volk, die schon am Umriss zu erkennen sind. Bei echten Völkern aus Waffenbau, Baukunst und Handwerk, keine heiligen Zeichen und Bilder als Zier. Pulverwaffen hatten viele davon nie, dort gilt: Formensprache des Volkes auf dem Rohr.
  0 Aldermark        gebaut: blaue Ziegeldächer, Sternfaust, Turmhelme auf der Blide
  1 Sonnharen        Sonnensegel (zelt, D_TUCH_T) statt Dach, goldene Sonnenräder (rad sonne), Löwenkopf; Messingrohre mit Sonnenscheibe
  2 Frostgard        Bärenkopf aus Eisen, Felldach mit Schnee auf dem First, Kufen neben den Rädern, Geschoss eis, Runenbretter
  3 Glutmoor         schwarzes knorriges Holz, auf_stacheln, Glutschalen (Geschoss feuer), Rohre als Drachenmaul mit glühendem Schlund
  4 Weitgras         Pferdekopf, Rossschweife, leichte hohe Speichenräder (speichen 10), Felle, Blide als Stangendreibein
  5 Grünstrom        geflochtene Körbe und Schilfdach, Bug wie ein Flusskahn, Krokodilmaul, Stämme als Rollen
  6 Jadehöh          geschweiftes Dach (asia) mit grüner Glasur, Drachenkopf in Jade, dreifacher Bogen, rotes Gestell
  7 Sturmküste       Schiffsplanken und Segeltuch, Haikopf, Anker als Gegengewicht, Rohre auf Schiffslafetten (kleine dicke Räder)
  8 Römer            gebaut: Scutum-Dach (Testudo), bronzener Widder, Onager, Scorpio mit Spannbündeln, Adler
  9 Spartaner        Tonnendach aus runden Bronzeschilden, Helmbusch auf dem Rammkopf, schmucklose Böcke, Lambda als Schildzeichen
 10 Samurai          Nobori-Fahnen, geschwungenes Dach mit schwarzem Lack, Bambusblide, Schildwände (tate) als Schirm, Holzrohr mit Bambusreifen
 11 Karthager        Elefantenkopf mit Stoßzähnen, rotes Zeltdach, schwere Scheibenräder, Steingewicht mit Palme, Rohre mit Schiffsbug
 12 Osmanen          riesige zweiteilige Bronzebombarde (kammer, rr .235), Halbmond auf der Stange, kuppelrundes Dach (tonne, D_BLEI), Rossschweif
 13 Zulu             hohe Ochsenhautschilde als Dach und Schirm (zulu, muster), Büffelkopf mit weiten Hörnern, rundes Grasdach, ungeschältes Rundholz
 14 Nordmänner       Drachensteven als Rammkopf, Dach aus bunten Rundschilden wie am Langschiff, Klinkerplanken, geschnitzte Balken
 15 Mongolen         Filzdach wie eine Jurte (tonne, D_TUCH), Schlepperblide mit Zugseilen, hohe Karrenräder, Rossschweif, rueck-Bogen
 16 Inka             Trapezformen aus genau gefügtem Stein (balken stein, gewicht block), Seilbündel, Goldscheibe ohne Gesicht, Federbanner
 17 Mexica           Holz mit Obsidiankanten (kopf_keil schwarz), Federschilde, Stufenform am Schirm, Jaguarkopf
 18 Ägypter          Lotossäulen (saeulen), Leinensegel mit Streifen, Widderkopf in Gold, schlanke Speichenräder (speichen 4), Steinblock als Gewicht
 19 Mali             Lehmrot mit vorstehenden Holzsprossen (Moschee von Djenné als Bauweise), Goldbeschläge, Lederschilde, Trommel als Trichter
 20 Wehrmacht (Test) schlicht feldgrau, Stahlblech statt Holz, Gummiräder, Schutzschild, keinerlei Abzeichen; eigener Panzer f20p bleibt
 21 Joseon           Schildkrötenschiff als Ramme (panzer, D_HOLZ dunkel, auf_stacheln, Drachenkopf), Hwacha-Kasten am Katapult, Tigermaul
 22 Polen-Litauen    Husarenflügel an den Pfosten (fluegel), karminrote Lafetten, Adlerzeichen, feine Bronzerohre mit Delphinhenkeln
 23 Perser           Säulen mit Stierkapitell, türkise Glasurziegel, Löwenkopf, fünfspeichige Räder, Zackenkante an den Tüchern
 24 Chinesen (Ming)  rotes Gestell, geschweiftes gelbes Glasurdach, Drachenmaul an den Rohren, dreifacher Bogen (drei), Bombarde auf Steinbett
 25 Schotten         Grassodendach (D_GRAS), Karostoff als Tücher, riesiger Steinhammer, Bombarde aus Eisenstäben (Mons Meg: stab, rr .235)
 26 Byzantiner       Feuertopf und Siphon (geschoss feuer, Löwenmaul aus Bronze), Bleidach in Tonnenform, Goldbänder
 27 Schweizer        steiles Schindeldach mit Steinen darauf, Uri-Stier mit Nasenring, weißes Kreuz, Spießbündel an den Seiten
 28 Franzosen        blaue Lafetten, schlanke Bronzerohre (feld) in gleicher Reihe, Spitzhüte auf der Blide, goldene Zier
 29 Engländer        übergroße Blide „Warwolf“, Löwenkopf, Langbogen als Speerschleuder (holz, w .6), Eichenschirm mit Schießscharte
 30 Spanier          rote Mönchziegel (D_MOENCH), Stierkopf mit weiten Hörnern, Eisenstabbombarde auf Schlitten, Aspenkreuz-Form an den Streben
 31 Preußen          preußischblaue Lafetten mit Messing, Haubitze mit langem Schild, gerade knappe Formen, Adler
 32 Russen           Zwiebelhüte auf den Pfosten, Blockhausdach aus Rundstämmen, Bärenkopf, Bombarde im Guss der Zarenkanone mit Rankenbändern
 33 Deutscher Orden  weißes Tuch mit schwarzem Kreuz, Backsteinzinnen als Schirm (tor), Topfhelm als Rammkopf, Eisenstabrohr
 34 Gallier          Eberkopf mit Borstenkamm, Flechtwände, lange ovale Schilde mit Wirbel, Rohre wie eine Carnyx mit Tierhaupt
 35 Assyrer          Turm mit Schießscharten auf der Ramme (extra), Dach aus Flechtwerk und Fell, Keilkopf, Scheibenräder; Belagerungsturm f35 bleibt
 36 Abbasiden        Zugblide (Männer am Seil), schwarzes Banner, achteckige Sterne, Naphtatöpfe, Holzgitter als Wände
 37 Moguln           Elefantenkopf mit Stirnschmuck, Zwiebelkuppel-Dach, Bronzerohr mit Tigermaul, rote Sandsteinfarbe mit weißen Bändern
 38 Makedonen        hoher schmaler Schutzturm auf der Ramme (Helepolis), Torsionsgeschütz mit großen Bündeln, sechzehnstrahlige Sonne, Piken
 39 Hunnen           zerlegte Karren mit hohen Rädern, Fellplanen, Rückbogen mit Knochenplatten, Kesselform als Becher
 40 Venezianer       Galeerenbug mit Sporn, rot-goldene Streifentücher, Markuslöwe als reiner Löwenkopf, Bronze mit Perlbändern
 41 Saporoger        Wagenburg (Tabor): Bretterwand mit Luken, Schilfdach, leichte Kanone auf Karren, Stier- oder Rossschweif
 42 Niederländer     Windmühlenflügel als Haspel der Blide, orangegestreifte Tücher, Deichholz, kurze Coehoorn-Mörser in Reihe
 43 Berber           geflochtene Matten, rautengemusterte Teppiche, Kamelkopf (tier pferd mit Höcker am Dach), Lehmzinnen
 44 Vietnamesen      Bambus überall, Palmdach, Elefantenkopf, Hồ-Bronzerohr mit Drachenmaul, Dornen aus Bambus am Schirm
 45 Pestärzte        Schnabelkopf als Ramme, Wachstuchdach schwarz, Glaskolben und Destille als Geschoss (topf), Laternen mit grünem Licht
 46 Waldgeister      lebendes Holz (knorrig) mit Laub, Hirschgeweih am Rammkopf, Gegengewicht als Wurzelballen mit Moos, Pilze
 47 Schattenorden    dunkles Tuch in Fetzen, sichelförmige Bogenarme, kapuzenspitzes Dach (spitz), violett glühende Linien
 48 Atlanter         Muschel- und Korallenformen, Haikopf, Türkis mit Perlmutt, Dreizack als Rammspitze, gewundene Rohre
 49 Terrakotta-Heer  Ton statt Holz (balken stein, Ziegelfarbe), dreifache Armbrust, Bronzeräder mit vielen Speichen, Wagenschirm als Dach
 50 Drachenreiter    Flughautdach mit Knochenrippen, Drachenschädel, Hörner an allen Ecken, Krallenfüße an der Lafette
 51 Himmelsflotte    Ballonhülle als Dach (tonne, D_TUCH_T), Propeller hinten, Messingstreben, Segelohren
 52 Uhrwerker        Zahnräder (rad zahn), Federwerk am Arm, Bohrer als Rammkopf, Messingkessel, trommel-Trichter
 53 Zwerge           Hammerkopf, Steinrahmen mit Runenband, kurze breite Maße, Bohrer, schwere Rohre mit eckigen Ringen
 54 Khmer            Nagahaube als Bug, Elefantenkopf, Prasat-Stufen auf den Pfosten, Doppelbogen wie im Bayon-Relief (doppel)
 55 Äthiopier        Körbe mit Farbmustern, Rundhütten-Strohdach mit Aufsatz, Löwenkopf, Lederschilde mit Buckeln, Felsblock als Gewicht
 56 Ungarn           Nomadendecke mit Blattranken, Greifvogelkopf (adler), rot-weiße Streifen, schwere Urban-Bombarde
 57 Hethiter         Löwentor-Steine als Wangen, Wagenräder mit sechs Speichen, Keilkopf, Stier, Basaltgrau
 58 Angelsachsen     Eberhelm-Kopf, Strohdach, Rundschilde mit Eisenbuckel, Bretterwände mit Kerbschnitt
 59 Māori            Palisadenpfähle (pā) als Schirm, Flachsmatten, Kanubug-Form in rotem Holz, Federbüschel; geschnitzte Ahnenbilder nicht nachahmen, nur Spiralen im Holz
 60 Portugiesen      Karavellensegel als Dach, gedrehte Taue (manuelinisch) um Rohr und Pfosten, schlanke Hinterlader, Armillarring; Orgelgeschütz sp60b bleibt
 61 Österreicher     weißgraue Lafetten mit gelbem Messing, Kuppelhut wie ein Kirchturm, lange Haubitze, Doppeladler nur als Umriss
 62 Waräger          Langschiffplanken mit Zwiebelhut, zweihändige Axt als Rammkopf, Fell und Rundschilde, Kettenbehang
 63 Babylonier       blaue Glasurziegel mit goldenen Reihen, Stufenzinnen, Schlangendrache als Kopf, Asphaltfeuer als Geschoss
 64 Seldschuken      achteckiges Spitzdach (Türbe), Sternflechtwerk, Zugblide mit Rossschweif, rueck-Bogen, türkise Kacheln
 65 Nubier           riesiger Bogen an der Speerschleuder (holz, w .6), Rinderhautdach, steile Pyramidenspitze, Widder in Gold
 66 Tibeter          Gebetsfahnenfarben als schlichte Wimpelreihe, Yakkopf (bueffel, lange Mähne), weinrote Wände mit weißem Band, Goldaufsatz
 67 Polynesier       Auslegerboot als Fahrgestell, Palmblattdach, gebundene Stangen ohne Metall, Haifischzahn-Kante, Steinkopf im Netz
"""
import sys, os, math, zlib, traceback; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import stil, stilbau as BA, stilbaukit as BK, stilkit as SK
from stil import rohr, kugel, platte, faces, M_GOLD, M_BRONZE, M_KUPFER, FELL_BRAUN, FELL_GRAU, FELL_HELL, LEIN, mt
from stilbau import dreh, koerper, knauf, sternchen, decken, Deck, ZIEGEL
from stilbaukit import *      # D_… Deckungen, Farben
from kit import Kit, export, rgb, tint, mix, Vector, Matrix, PI, TAU
from common import T; from functools import partial
EICH, EICH2, EICH3, HELL = 0x71482a, 0x8b5c33, 0x4f321d, 0xa9743f; EISEN, EISEN2, STAHLB = 0x565d6b, 0x3b404c, 0x8f9bab      # Metallgrau immer leicht bläulich: daran erkennt es das Spiel (js/stil.js geraet)
SEIL, STEINF, DUNKEL, KUGEL = 0xcdb98a, 0xa39c92, 0x17120f, 0x3a3e48; BAMBUS, LACK, LACKS = 0xb9a24e, 0xa8322a, 0x2b2528

class Art:
    """Gemeinsame Eigenschaften aller Geräte eines Volkes. Felder siehe oben; neu(feld=…) gibt eine geänderte Kopie"""
    holz, holz2, holz3, eisen, zier, seil, fell, hell = EICH, EICH2, EICH3, EISEN, M_GOLD, SEIL, 0x9a6a3c, HELL; balken = 'kant'; rad = 'speichen'; speichen = 6; radfarbe = None; nabe = None; zeichen = None; schild = 'wappen'; muster = None; rand = None; fahne = 'schwalbe'; spitze = None
    def __init__(s, **kw): s.__dict__.update(kw)
    def neu(s, **kw): q = Art(**s.__dict__); q.__dict__.update(kw); return q

# ====================================================================== Grundteile
def rahmen(k, a, b, up=(0, 0, 1)):
    """Lokale Achsen: y von a nach b, x quer. Mit k.st.pop() beenden; gibt die Länge"""
    a, b = Vector(a), Vector(b); y = b - a; L = y.length; y /= L; x = y.cross(Vector(up)); x = Vector((1, 0, 0)) if x.length < .05 else x.normalized(); z = x.cross(y); k.st.append(k.st[-1] @ Matrix.Translation(a) @ Matrix((x, y, z)).transposed().to_4x4()); return L
def balken(k, c, a, b, w=.1, d=None, m='v', fase=.24, ende=1.25, up=(0, 0, 1)):
    """Kantholz mit weichen Kanten (28 Dreiecke), dünn (unter 3 cm) oder mit fase=0 als Vierkant (12). w quer, d entlang up, ende = Helligkeit der Stirnseiten"""
    d = d or w; L = rahmen(k, a, b, up); u, v, f = w / 2, d / 2, min(w, d) * fase; c = rgb(c)
    O = [(u, v), (-u, v), (-u, -v), (u, -v)] if max(w, d) < .03 or not fase else [(u, v - f), (u - f, v), (f - u, v), (-u, v - f), (-u, f - v), (f - u, -v), (u - f, -v), (u, f - v)]; n = len(O)
    koerper(k, [(x, 0, z) for x, z in O] + [(x, L, z) for x, z in O], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(range(n)), tuple(range(n, 2 * n))], [c] * n + [tint(c, ende)] * 2, m); k.st.pop()
def walze(k, c, a, b, r, r2=None, n=9, m='v', ende=1.25, mitte=None):
    """Rundholz, Stange, Trommel; mitte = Farbe der Stirnseiten (Jahresringe)"""
    L = rahmen(k, a, b); r2 = r if r2 is None else r2; n = stil.seiten(n, max(r, r2)) if stil.SPAR[0] else n; V = [(math.sin(i / n * TAU) * R, y, math.cos(i / n * TAU) * R) for y, R in ((0, r), (L, max(r2, .0005))) for i in range(n)]; s = rgb(mitte) if mitte is not None else tint(c, ende)
    koerper(k, V, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(range(n)), tuple(range(n, 2 * n))], [rgb(c)] * n + [s] * 2, m); k.st.pop()
def ring(k, c, p, d, r, w, ri=None, n=12, m='v'):
    """Reif um eine Stange: Mitte p, Richtung d, Außenradius r, Breite w"""
    d = Vector(d).normalized(); p = Vector(p); rahmen(k, p - d * w / 2, p + d * w / 2); ri = ri or r * .8; dreh(k, c, [(ri, 0), (r * .96, 0), (r, w * .25), (r, w * .75), (r * .96, w), (ri, w)] if w > .085 else [(ri, 0), (r, 0), (r, w), (ri, w)], n, m); k.st.pop()
def holz(k, A, a, b, w=.1, c=None, d=None, n=3, up=(0, 0, 1)):
    """Balken in der Bauweise des Volkes: A.balken = kant | rund | bambus (Knoten) | schnitz (Kerben in A.zier) | stein | knorrig (gewachsen)"""
    c = A.holz if c is None else c
    if A.balken == 'kant': return balken(k, c, a, b, w, d, up=up)
    if A.balken == 'schnitz': balken(k, c, a, b, w, d, up=up); a, b = Vector(a), Vector(b); e = b - a; return [balken(k, A.zier, a + e * (t - .012), a + e * (t + .012), w * 1.1, (d or w) * 1.1, up=up) for t in (.14, .86)] if e.length > .3 else None
    if A.balken == 'stein': return balken(k, c, a, b, w * 1.1, (d or w) * 1.1, fase=.1, ende=1.1, up=up)
    if A.balken == 'knorrig': a, b = Vector(a), Vector(b); e = b - a; q = e.cross(Vector((.3, .5, .8))).normalized() * w * .35; r = max(w, d or 0) * .56; return rohr(k, c, [(*(a + e * t + q * math.sin(t * 7 + a.x * 5)), r * s, r * s) for t, s in ((0, 1.15), (.33, .9), (.66, 1.05), (1, .8))], 7, 1, g=(.9, 1.1))
    r = max(w, d or 0) * .54; walze(k, c, a, b, r, r * .94, 8, mitte=A.hell)
    if A.balken == 'bambus': a, b = Vector(a), Vector(b); e = b - a; n = n if e.length > .8 else 2; [ring(k, tint(c, 1.25), a + e * (i + .5) / n, e, r * 1.13, .018, r * .9, 6) for i in range(n)]
def beschlag(k, c, a, b, t, w, d=None, l=.045, niete=None):
    """Eisenband um den Balken a–b an der Stelle t (0…1)"""
    a, b = Vector(a), Vector(b); e = (b - a); u = e.normalized(); m = a + e * t; balken(k, c, m - u * l / 2, m + u * l / 2, w * 1.13, (d or w) * 1.13, ende=1.)
    if niete is not None: [knauf(k, niete, (m.x + s * w * .58, m.y, m.z), .016) for s in (1, -1)]
def seilrolle(k, c, a, b, r, n=5):
    """Aufgewickeltes oder verdrilltes Seil: Trommel mit Wülsten"""
    L = rahmen(k, a, b); P = [(r * .8, 0)]; [P.extend(((r, L * (i + .5) / n), (r * .8, L * (i + 1) / n))) for i in range(n)]; spar = stil.SPAR[0]; stil.SPAR[0] = False; dreh(k, [tint(c, 1.1), tint(c, .85)] * n, [(0, 0), *P, (0, L)], 8); stil.SPAR[0] = spar; k.st.pop()
def leine(k, c, a, b, r=.011): walze(k, c, a, b, r, r, 4)
def stern_(k, r): sternchen(k, (0, 0, .004), r, M_GOLD, 8, r * .22)
def scheibe_(k, r, c=M_GOLD): dreh(k, c, [(r, 0), (r * .8, r * .18), (0, r * .24)], 12, r=(PI / 2, 0, 0))
def bild(k, r, O, c=M_GOLD, d=None): platte(k, c, [(x * r, y * r) for x, y in O], d or r * .16)
def kreuz_(k, r, c=DUNKEL): [balken(k, c, (-x * r, -y * r, 0), (x * r, y * r, 0), r * .36, r * .16) for x, y in ((1, 0), (0, 1))]
def halbmond_(k, r, c=M_GOLD): bild(k, r, [(math.cos(a) * (.95 if a < 9 else 0), math.sin(a) * .95) for a in [.7 + i * (TAU - 1.4) / 9 for i in range(10)]] + [(math.cos(a) * .68 + .28, math.sin(a) * .68) for a in [TAU - 1.0 - i * (TAU - 2.0) / 7 for i in range(8)]], c)
def sonne_(k, r, c=M_GOLD): sternchen(k, (0, 0, .002), r, c, 12, r * .1); dreh(k, c, [(r * .5, 0), (r * .42, r * .2), (0, r * .3)], 12, r=(PI / 2, 0, 0))
def adler_(k, r, c=M_GOLD):
    """Adler mit ausgebreiteten Schwingen, flach auf Schild oder Tuch"""
    for e in (1, -1): V = [(0, .3, .05), (e * .45, .62, .04), (e * 1.1, .95, .03), (e * 1.15, .45, .03), (e * .8, .05, .03), (e * .4, -.15, .04), (e * .3, -.75, .03), (0, -.6, .05)]; faces(k, [(x * r, y * r, z * r + .006) for x, y, z in V], [tuple(range(8)) if e < 0 else tuple(reversed(range(8)))], [tint(c, 1.1 if e > 0 else .92)])
    knauf(k, c, (0, r * .55, r * .1), r * .24)
def zeichen_(k, A, r): (A.zeichen or stern_)(k, r)
# ---------- Schilde und Tücher
def schild(k, A, p, g=(.13, .16), ry=0, rx=0, form=None, muster=None, zeichen=True, wolb=.03, rand=None, rz=0):
    """Schild der Besatzung (etwa 90 Dreiecke): Form aus stilkit.FORMEN, muster = None (Spielerfarbe) oder Farbliste im Wechsel um die Mitte (T erlaubt), zeichen = False ohne Zeichen. p = Mitte, schaut nach +z"""
    O = SK.FORMEN[form or A.schild]; O = [(-1, 1), (1, 1), (1, -1), (-1, -1)] if (form or A.schild) == 'eck' else O; O = O[::2] if len(O) > 20 else O; n = len(O); W, H = g; mu = muster or A.muster or [T]; rd = rand if rand is not None else A.rand if A.rand is not None else A.eisen
    with k.at(p, ry, 1, rx, rz):
        platte(k, rd, [(x * W, y * H) for x, y in O], .03, (0, 0, -.004)); cy = sum(y for _, y in O) / n * H
        for c in dict.fromkeys(mu):
            F, C, V = [], [], [(x * W * .87, cy + (y * H - cy) * .87, .014) for x, y in O] + [(0, cy, .014 + wolb)]
            for i in range(n):
                if mu[i * len(mu) // n if len(mu) > 2 else i % len(mu)] == c: F.append((i, (i + 1) % n, n)); C.append(tint(c, .96 + .1 * math.cos(i / n * TAU)))
            if sum(O[i][0] * O[(i + 1) % n][1] - O[(i + 1) % n][0] * O[i][1] for i in range(n)) < 0: F = [f[::-1] for f in F]
            F and faces(k, V, F, C, mt(c))
        if zeichen:
            with k.at((0, cy, .014 + wolb * .8)): zeichen_(k, A, min(W, H) * .56)
def tuch(k, P, c=T, c2=None, n=3, dick=.008):
    """Hängendes Tuch, Fell oder Matte aus vier Ecken (oben links, oben rechts, unten rechts, unten links), beidseitig; c2 = Streifen im Wechsel"""
    a, b, d, e = (Vector(p) for p in P); N = (b - a).cross(e - a).normalized()
    for cc in dict.fromkeys([c, c2 if c2 is not None else c]):
        V, F, C = [], [], []
        for i in range(n):
            if (c if i % 2 == 0 or c2 is None else c2) != cc: continue
            t, u = i / n, (i + 1) / n; z = N * (.012 if i % 2 else -.006); q = [a.lerp(b, t), a.lerp(b, u), e.lerp(d, u) + z, e.lerp(d, t) + z]; o = len(V); V += [x[:] for x in q] + [(x - N * dick)[:] for x in q]; F += [(o + 3, o + 2, o + 1, o), (o + 4, o + 5, o + 6, o + 7), (o + 2, o + 3, o + 7, o + 6)]; C += [tint(cc, 1. if i % 2 else .92), tint(cc, .6), tint(cc, .8)]
        if V: faces(k, V, [f if Vector(V[f[1]]).__sub__(Vector(V[f[0]])).cross(Vector(V[f[2]]) - Vector(V[f[0]])).dot(N * (1 if j % 3 == 0 else -1 if j % 3 == 1 else 0)) >= 0 or j % 3 == 2 else f[::-1] for j, f in enumerate(F)], C, mt(cc))
def fahne(k, A, p, h=.5, w=.34, l=.2, art=None, c=T):
    """Fahne am Mast, weht nach +x (w negativ: nach links). art = schwalbe | vexillum (Querstange, Zeichen nach vorn) | spitz | gerade | nobori (schmal, hoch) | schweif (Rossschweif) | federn | keine. A.spitze(k) setzt etwas auf die Stange (etwa 5 cm groß)"""
    art = art or A.fahne
    if art == 'keine': return
    x, y, z = p; walze(k, A.holz2, p, (x, y + h, z), .016, .011, 5)
    with k.at((x, y + h, z)): A.spitze(k) if A.spitze else knauf(k, A.zier, (0, .015, 0), .03)
    if art == 'schweif': ring(k, A.zier, (x, y + h - .05, z), (0, 1, 0), .035, .03, .012, 7); return rohr(k, FELL_BRAUN if c == T else c, [(x, y + h - .06, z, .03, .03), (x + .03, y + h - .18, z, .05, .045), (x + .05, y + h - .34, z, .035, .03), (x + .05, y + h - .42, z, .004, .004)], 7, 1)
    if art == 'federn': return [platte(k, c if i % 2 == 0 else LEIN, [(-.02, 0), (.02, 0), (.028, .12), (0, .2), (-.028, .12)], .008, (x + (i - 1.5) * .03, y + h - .03, z), (0, 0, -(i - 1.5) * .35), m=mt(c if i % 2 == 0 else LEIN)) for i in range(4)]
    if art == 'vexillum':
        walze(k, A.zier, (x - w / 2 - .03, y + h - .06, z), (x + w / 2 + .03, y + h - .06, z), .012, n=5); tuch(k, [(x - w / 2, y + h - .06, z + .014), (x + w / 2, y + h - .06, z + .014), (x + w / 2, y + h - .06 - l * 1.3, z + .02), (x - w / 2, y + h - .06 - l * 1.3, z + .02)], c, None, 3); balken(k, A.zier, (x - w / 2, y + h - .06 - l * 1.3, z + .02), (x + w / 2, y + h - .06 - l * 1.3, z + .02), .022)
        with k.at((x, y + h - .06 - l * .62, z + .03)): zeichen_(k, A, l * .42)
        return
    if art == 'nobori': w, l = math.copysign(.13, w), h * .72; walze(k, A.holz2, (x, y + h - .02, z), (x + w, y + h - .02, z), .008, .008, 4)
    n = 4; Y = lambda t: l / 2 * (1 - (t * .92 if art == 'spitz' else 0)); Z = lambda t: .035 * math.sin(t * 5.2) * (t + .25); y0 = y + h - .03 - l / 2; V = [(x + w * i / n, y0 + s * Y(i / n) - .02 * math.sin(i / n * PI), z + Z(i / n)) for i in range(n + 1) for s in (1, -1)]; F = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n)]
    if art == 'schwalbe': F.pop(); q = 2 * n - 2; V.append((x + w * .8, y0 - .01, z + Z(.8))); F += [(q, len(V) - 1, q + 2), (q, q + 1, len(V) - 1), (q + 1, q + 3, len(V) - 1)]
    F = F if w > 0 else [f[::-1] for f in F]; C = [tint(c, (1, .86, 1.04, .9)[min(i, n - 1) % 4]) for i in range(len(F))]; faces(k, V, F, C, mt(c)); faces(k, [(a, b, d - .006) for a, b, d in V], [f[::-1] for f in F], [tint(q, .8) for q in C], mt(c))
# ---------- Räder
def rad(k, A, i, p, r=None, w=.06, art=None, n=None):
    """Rad als Teil wheel<i>, Achse x, Radius = Höhe der Achse. art = speichen | scheibe (Bretter) | rolle (dicker Baumstamm) | kreuz (vier breite Speichen) | stein | guss (Eisen) | zahn (Zahnkranz) | sonne (goldene Speichenspitzen)"""
    r = r or p[1]; art = art or A.rad; n = n or A.speichen; c = A.radfarbe if A.radfarbe is not None else A.holz2; na = A.nabe if A.nabe is not None else A.eisen
    with k.part(f'wheel{i}', p), k.at((0, 0, 0), 0, 1, 0, -PI / 2):
        if art == 'rolle': w *= 1.5; return dreh(k, [A.hell, A.holz, A.holz, A.holz, A.hell], [(0, -w / 2), (r * .93, -w / 2), (r, -w * .3), (r, w * .3), (r * .93, w / 2), (0, w / 2)], 12), [ring(k, A.eisen, (0, y, 0), (0, 1, 0), r * 1.02, w * .14, r * .9, 12) for y in (-w * .28, w * .28)]
        if art == 'stein': return dreh(k, [tint(STEINF, .9), STEINF, tint(STEINF, 1.1), STEINF, tint(STEINF, .9)], [(0, -w / 2), (r * .9, -w / 2), (r, -w * .25), (r, w * .25), (r * .9, w / 2), (0, w / 2)], 13), walze(k, na, (0, -w * .85, 0), (0, w * .85, 0), r * .2, n=7)
        eis = art in ('guss', 'zahn'); ri = r * (.86 if eis else .74); cf = A.eisen if eis else c
        if art == 'scheibe': dreh(k, [c, tint(c, 1.12), A.eisen, tint(c, 1.12), c], [(0, -w / 2), (r * .86, -w / 2), (r, -w * .42), (r, w * .42), (r * .86, w / 2), (0, w / 2)], 14); [balken(k, A.holz3, (-r * .8 * math.cos(a), 0, -r * .8 * math.sin(a)), (r * .8 * math.cos(a), 0, r * .8 * math.sin(a)), w * 1.35, r * .16, up=(-math.sin(a), 0, math.cos(a))) for a in (.3, .3 + PI / 2)]
        else:
            dreh(k, [cf, A.eisen, A.eisen, A.eisen, cf, tint(cf, .7)], [(ri, -w / 2), (r * .95, -w / 2), (r, -w * .36), (r, w * .36), (r * .95, w / 2), (ri, w / 2), (ri, -w / 2)], 14); z = 4 if art == 'kreuz' else n
            for j in range(z): a = (j + .5) / z * TAU; s, t = math.sin(a), math.cos(a); balken(k, cf, (s * r * .14, 0, t * r * .14), (s * ri * 1.03, 0, t * ri * 1.03), w * .62, r * (.34 if art == 'kreuz' else .1 if eis else .17), up=(t, 0, -s), ende=1., fase=0 if art != 'kreuz' else .2); art == 'sonne' and ring(k, A.zier, (s * r * .62, 0, t * r * .62), (s, 0, t), r * .13, r * .1, r * .05, 6)
            if art == 'zahn': [balken(k, cf, (math.sin(j / 12 * TAU) * r * .96, 0, math.cos(j / 12 * TAU) * r * .96), (math.sin(j / 12 * TAU) * r * 1.13, 0, math.cos(j / 12 * TAU) * r * 1.13), w * .8, r * .22, fase=0, up=(math.cos(j / 12 * TAU), 0, -math.sin(j / 12 * TAU))) for j in range(12)]
        dreh(k, [na, na, A.zier, na, na], [(0, -w), (r * .13, -w * .95), (r * .22, -w * .5), (r * .22, w * .5), (r * .13, w * .95), (0, w)], 8)
def raeder(k, A, x, z, r, w=.06, **kw):
    """Zwei (z = Zahl) oder vier (z = (vorn, hinten)) Räder in der Reihenfolge des Spiels samt Achsen"""
    Z = z if isinstance(z, tuple) else (z,); [rad(k, A, i, (s * x, r, q), None, w, **kw) for i, (s, q) in enumerate((s, q) for q in Z for s in (1, -1))]; [walze(k, A.holz3, (-x, r, q), (x, r, q), .026, n=6) for q in Z]
# ====================================================================== Köpfe: Rammkopf, Bugzier, Mündungstier
TIERE = {      # Schnauze (Breite, Höhe, Länge), Ohren, Hörner, Zusätze; alles in Kopfgrößen
    'widder': dict(s=(.36, .36, .62), ohr='hang', horn='spirale'), 'stier': dict(s=(.42, .38, .55), ohr='hang', horn='seite'), 'bueffel': dict(s=(.44, .4, .55), ohr='hang', horn='mond'), 'eber': dict(s=(.3, .3, .8), ohr='spitz', hauer=1, kamm=1, nase=1), 'loewe': dict(s=(.42, .36, .5), ohr='rund', maehne=1, maul=1), 'baer': dict(s=(.36, .3, .55), ohr='rund', maul=1),
    'wolf': dict(s=(.28, .26, .75), ohr='spitz', maul=1), 'tiger': dict(s=(.42, .34, .5), ohr='rund', maul=1, streifen=1), 'pferd': dict(s=(.28, .3, .95), ohr='spitz', kamm=1), 'drache': dict(s=(.36, .28, .85), ohr=None, horn='hinten', maul=1, kamm=1, zahn=1), 'schlange': dict(s=(.46, .2, .7), ohr=None, maul=1, zahn=1), 'elefant': dict(s=(.3, .3, .3), ohr='gross', ruessel=1, stoss=1),
    'krokodil': dict(s=(.38, .18, 1.15), ohr=None, maul=1, zahn=1, kamm=1), 'adler': dict(s=(.2, .22, .2), ohr=None, schnabel=1, kamm=1), 'hai': dict(s=(.4, .34, .8), ohr=None, maul=1, zahn=1, flosse=1), 'ziege': dict(s=(.28, .3, .65), ohr='hang', horn='hinten', bart=1)}
def tier(k, art, c, r=.15, p=(0, 0, 0), c2=None, auge=0xf2c84a, ry=0, rx=0, maehne=0x8a5426):
    """Tierkopf, schaut nach +z, r = halbe Kopfgröße (250 bis 450 Dreiecke): widder stier bueffel eber loewe baer wolf tiger pferd drache schlange elefant krokodil adler hai ziege. c2 = Hörner, Zähne, Schnabel"""
    q = TIERE[art]; c2 = c2 if c2 is not None else 0xe8dcbe; w, h, l = q['s']; R = lambda P, c_=None, n=7, sub=1, g=(.95, 1.1): rohr(k, c if c_ is None else c_, [(x, y, z, a, b) for x, y, z, a, b in P], n, sub, mt(c_ if c_ is not None else c), g, up=(0, 1, 0))
    with k.at(p, ry, r, rx):
        kugel(k, c, (0, .1, 0), (.62, .6, .66), 11, mt(c), (.8, 1.1)); R([(0, .05, .2, w * 1.35, h * 1.35), (0, -.03, .45, w * 1.1, h * 1.05), (0, -.08, .35 + l, w * .8, h * .8), (0, -.1, .45 + l, w * .45, h * .45)], n=9)
        for s in (1, -1):
            kugel(k, auge, (s * .36, .32, .46), .12, 6); kugel(k, DUNKEL, (s * .38, .33, .55), .065, 5); balken(k, tint(c, .8), (s * .16, .44, .56), (s * .52, .52, .36), .14, .1); knauf(k, DUNKEL, (s * w * .4, -.02, .42 + l), .055)
            if q.get('ohr') == 'hang': R([(s * .5, .32, -.05, .1, .14), (s * .85, .12, -.05, .07, .17), (s * 1., -.1, .0, .02, .03)], tint(c, .9), 6)
            if q.get('ohr') == 'spitz': k.cone(tint(c, .9), (s * .36, .55, -.1), .17, .5, 5, (-.2, 0, -s * .3), mt(c))
            if q.get('ohr') == 'rund': kugel(k, tint(c, .9), (s * .46, .6, -.05), (.18, .2, .1), 7, mt(c))
            if q.get('ohr') == 'gross': platte(k, tint(c, .9), [(0, .45), (s * .5, .6), (s * .85, .25), (s * .7, -.35), (s * .3, -.55), (0, -.2)], .07, (s * .45, .1, -.1), (0, -s * .5, 0), m=mt(c))
            ho = q.get('horn')
            if ho == 'spirale': R([(s * x, .2 + .62 * f * math.cos(a), -.08 - .62 * f * math.sin(a), g, g) for a, f, x, g in ((-.2, .8, .36, .2), (.6, 1., .6, .24), (1.5, 1.08, .78, .23), (2.5, 1.02, .88, .21), (3.5, .9, .94, .18), (4.5, .78, 1., .13), (5.6, .62, 1.06, .07), (6.3, .5, 1.1, .015))], c2, 8)
            if ho == 'seite': R([(s * .4, .5, -.1, .15, .15), (s * .8, .62, -.05, .12, .12), (s * 1.08, .9, .12, .07, .07), (s * 1.08, 1.15, .22, .01, .01)], c2, 7)
            if ho == 'mond': R([(s * .3, .55, -.1, .17, .15), (s * .85, .55, -.2, .15, .13), (s * 1.25, .85, -.3, .1, .09), (s * 1.1, 1.25, -.35, .01, .01)], c2, 7)
            if ho == 'hinten': R([(s * .3, .55, -.1, .12, .12), (s * .42, .92, -.45, .09, .09), (s * .5, 1.05, -.95, .01, .01)], c2, 6)
            if q.get('hauer'): R([(s * .26, -.22, l + .15, .07, .07), (s * .4, .0, l + .32, .055, .055), (s * .36, .25, l + .3, .005, .005)], c2, 5)
            if q.get('stoss'): R([(s * .3, -.25, .4, .1, .1), (s * .38, -.45, .85, .08, .08), (s * .34, -.3, 1.3, .01, .01)], c2, 6)
            if q.get('zahn'): [k.cone(c2, (s * w * .62, -.17 - h * .35, z), .055, -.2, 4) for z in (.35 + l * .35, .35 + l * .7)]
        if q.get('maul'): R([(0, -.3, .1, w * 1.1, .12), (0, -.42 - h * .3, .3 + l * .5, w * .85, .1), (0, -.44 - h * .3, .36 + l * .9, w * .5, .06)], tint(c, .85), 8); platte(k, 0x8a2a24, [(-w * .7, 0), (w * .7, 0), (w * .5, l * .8), (-w * .5, l * .8)], .05, (0, -.3 - h * .2, .3), (PI / 2, 0, 0))
        if q.get('maehne'): dreh(k, maehne, [(.45, -.42), (1.0, -.3), (1.1, 0), (.66, .3)], 11, r=(PI / 2, 0, 0), defo=lambda a, r_, y: (r_ * (1 + .1 * math.cos(a * 11)), y))
        if q.get('kamm'): [platte(k, maehne if art in ('pferd', 'eber') else tint(c, .75), [(-.16, 0), (.16, 0), (-.1, .34 - i * .05)], .07, (0, .62 - i * .03, .2 - i * .28), (0, PI / 2, 0), m=mt(c) if art not in ('pferd', 'eber') else 'v') for i in range(3)]
        if q.get('nase'): dreh(k, tint(c, 1.2), [(.24, 0), (.24, .07), (0, .08)], 8, mt(c), (0, -.09, .42 + l), (PI / 2, 0, 0))
        if q.get('streifen'): [balken(k, DUNKEL, (s * .1, .68 - j * .05, .1 - j * .3), (s * .55, .42, .12 - j * .3), .05, .09) for s in (1, -1) for j in range(2)]
        if q.get('ruessel'): R([(0, -.05, .55, .24, .24), (0, -.3, .9, .19, .19), (0, -.5, 1.15, .15, .15), (0, -.35, 1.45, .12, .12), (0, -.1, 1.5, .1, .1)], None, 8)
        if q.get('schnabel'): R([(0, .1, .45, .28, .26), (0, .1, .85, .2, .2), (0, -.12, 1.12, .07, .1), (0, -.34, 1.12, .01, .01)], c2, 7)
        if q.get('flosse'): platte(k, c, [(-.3, 0), (.25, 0), (-.35, .6)], .08, (0, .6, -.1), (0, PI / 2, 0), m=mt(c))
        if q.get('bart'): k.cone(tint(c, .7), (0, -.3, .5), .14, -.45, 5)
def kopf_spitze(k, A, c=None): c = c if c is not None else A.eisen; ring(k, c, (0, 0, .02), (0, 0, 1), .135, .12, .08, 10); dreh(k, [c, tint(c, 1.25)], [(.13, .08), (.11, .14), (0, .3)], 4, r=(PI / 2, 0, 0)); [knauf(k, A.zier, (math.sin(a) * .135, math.cos(a) * .135, .02), .022) for a in (.8, 2.4, 3.9, 5.5)]
def kopf_faust(k, A, c=None): c = c if c is not None else A.eisen; ring(k, c, (0, 0, .0), (0, 0, 1), .125, .1, .08, 10); dreh(k, [tint(c, .85), c, tint(c, 1.15), tint(c, 1.2)], [(.1, .04), (.165, .08), (.17, .17), (.12, .23), (0, .25)], 11, r=(PI / 2, 0, 0)); sternchen(k, (0, 0, .245), .115, A.zier, 8, .05)
def kopf_hammer(k, A, c=None): c = c if c is not None else A.eisen; balken(k, c, (0, 0, .04), (0, 0, .24), .3, .26, fase=.18, ende=1.15, up=(0, 1, 0)); [balken(k, A.zier, (0, 0, z), (0, 0, z + .03), .32, .28, fase=.18, up=(0, 1, 0)) for z in (.05, .2)]; ring(k, c, (0, 0, 0), (0, 0, 1), .125, .09, .08, 9)
def kopf_keil(k, A, c=None): c = c if c is not None else A.eisen; ring(k, c, (0, 0, .0), (0, 0, 1), .13, .12, .08, 10); koerper(k, [(x, y, .05) for x in (-.11, .11) for y in (-.13, .13)] + [(0, -.2, .28), (0, .2, .28)], [(0, 1, 3, 2), (0, 1, 5, 4), (2, 3, 5, 4), (0, 2, 4), (1, 3, 5)], [c, tint(c, 1.15), tint(c, 1.1), tint(c, .8), tint(c, 1.3)])
def kopf_bohrer(k, A, c=None): c = c if c is not None else A.zier; ring(k, A.eisen, (0, 0, 0), (0, 0, 1), .14, .1, .08, 10); dreh(k, [c, tint(c, .7)] * 4, [(.15, .05), (.11, .1), (.125, .105), (.08, .16), (.095, .165), (.05, .22), (.06, .225), (.02, .27), (0, .3)], 9, r=(PI / 2, 0, 0))
def kopf_stein(k, A, c=STEINF): k.ball(c, (0, 0, .14), (.17, .165, .15), 1, .12, jit=.06); [ring(k, A.seil, (0, 0, .1), d, .178, .035, .15, 10) for d in ((1, .3, 0), (-.4, 1, 0))]; ring(k, A.seil, (0, 0, 0), (0, 0, 1), .12, .08, .08, 8)
def kopf_tier(art, r=.15, c=None, c2=None, **kw):
    """Rammkopf mit Tier; Nutzung: ramme(k, A, kopf=kopf_tier('widder', c=M_BRONZE))"""
    def f(k, A): cc = c if c is not None else A.eisen; ring(k, cc, (0, 0, 0), (0, 0, 1), .128, .12, .08, 10); tier(k, art, cc, r, (0, 0, .1), c2, **kw)
    return f
# ====================================================================== Schutzdach der Ramme
def dachform(form, L, B, H, kurve=1.25, sag=.04):
    """Fläche S(x, f) einer Dachhälfte (x längs, f = 0 First … 1 Traufe) und halbe Länge W(f): giebel | tonne (rund) | panzer (Schildkröte, an den Enden niedriger) | walm | asia (Ecken hoch) | zelt (Tuch, hängt durch) | flach | spitz (steil)"""
    X = lambda x: 2 * x / L
    if form == 'tonne': return (lambda x, f: (x, H * math.cos(f * PI / 2) ** .8, B * math.sin(f * PI / 2) ** .9 if f > 0 else 0)), (lambda f: L / 2)
    if form == 'panzer': e = lambda x: math.sqrt(max(.05, 1 - .6 * min(1, abs(X(x))) ** 2.6)); return (lambda x, f: (x, H * e(x) * math.cos(f * PI / 2) ** .8, B * (.5 + .5 * e(x)) * math.sin(f * PI / 2) ** .9 if f > 0 else 0)), (lambda f: L / 2)
    if form == 'walm': return (lambda x, f: (x, H * (1 - f) ** 1.1, B * f)), (lambda f: L / 2 * (.5 + .5 * f))
    if form == 'asia': return (lambda x, f: (x, H * (1 - f) ** 1.65 + .09 * abs(X(x)) ** 3 * (.45 + .55 * f), B * f)), (lambda f: L / 2 * (1 + .03 * f))
    if form == 'zelt': return (lambda x, f: (x, H * (1 - f) ** 1.12 - .045 * math.sin((X(x) * .5 + .5) * TAU) ** 2, B * f)), (lambda f: L / 2)
    if form == 'flach': return (lambda x, f: (x, H * (1 - f * f * .6), B * f)), (lambda f: L / 2)
    return (lambda x, f: (x, H * (1 - f) ** (1. if form == 'spitz' else kurve) + sag * X(x) ** 2 * (1 - .7 * f), B * f)), (lambda f: L / 2)
def schutzdach(k, A, p, L, B, H, form='giebel', deck=D_T, ort=None, first=None, giebel=None, zeichen=True, unten=.58, auf=None, ms=.5, fase=.085):
    """Dach längs z über der Ramme. deck = Deckung aus stilbaukit (D_T Ziegel in Spielerfarbe, D_LEDER Felle, D_SCHILF Matten, D_MOENCH, D_STROH, D_BLEI, D_KUPFER, D_TUCH_T …), ms = Maßstab der Deckung gegenüber einem Haus, ort = Farbe der Ortgangbretter (False ohne),
    first = Farbe des Firstbalkens (False ohne), giebel = Farbe der Stirnwände (False offen) ab Höhe unten, auf(k, S, s) belegt jede Seite s = ±1 zusätzlich (siehe auflegen)"""
    S, W = dachform(form, L, B, H); deck = deck.neu(br=deck.br * ms, la=deck.la * ms, dick=deck.dick * ms * 1.15); x, y, z = p; ort = A.holz2 if ort is None else ort; first = A.holz2 if first is None else first; giebel = A.holz if giebel is None else giebel
    with k.at(p):
        for s in (1, -1):
            with k.at((0, 0, 0), s * PI / 2): decken(k, S, W, deck, unten=True)
            if auf:
                with k.at((0, 0, 0), s * PI / 2): auf(k, S, s)
        if form == 'walm':
            for s in (0, PI):
                with k.at((0, 0, 0), s): decken(k, lambda x, f: (x, S(0, f)[1], W(f)), lambda f: B * f, deck, .12, 1., unten=True)
        N = 5 if form in ('tonne', 'panzer') else 3 if form in ('asia', 'giebel') else 1
        for e in (1, -1):
            xe = e * L / 2; P = [(S(xe, i / N)[2], S(xe, i / N)[1]) for i in range(N + 1)]; ze = -xe
            if ort is not False and form != 'walm': [balken(k, ort, (s * a[0], a[1] + .01, ze), (s * b[0], b[1] + .01 - (.03 if i == N - 1 else 0), ze), .05, fase, up=(0, 1, 0)) for s in (1, -1) for i, (a, b) in enumerate(zip(P, P[1:]))]
            if giebel is not False and form != 'walm':
                zg = -e * (L / 2 - .07); u = unten - y; M = 8; ein = .045 if N == 5 else .015; Q = [(S(xe * .9, i / M)[2] * (1 - ein), S(xe * .9, i / M)[1] - ein) for i in range(M + 1)]; Q = [q for q in Q if q[1] > u]; Q = Q + [(Q[-1][0], u)] if len(Q) > 1 else Q
                if len(Q) > 1: O = Q + [(-a, b) for a, b in reversed(Q[1:])]; platte(k, giebel, O, .05, (0, 0, zg))
                if zeichen and e < 0 and len(Q) > 1:
                    with k.at((0, u + (Q[0][1] - u) * .42, zg + .05)): schild(k, A, (0, 0, 0), (min(.13, Q[-1][0] * .5),) * 2, form='rund', wolb=.02) if zeichen is True else zeichen(k)
        if first is not False: l = L * (.5 if form == 'walm' else 1) / 2 + .05; rohr(k, first, [(0, S(q / 1.05, 0)[1] + .02, -q, .045, .04) for q in ((-l, 0, l) if form not in ('panzer', 'asia') else [l * (i / 4 - 1) for i in range(9)])], 7, 1, mt(first), up=(0, 1, 0))
    return S
def auflegen(k, S, x, f, o=.02):
    """Setzt die Achsen auf die Dachfläche: z nach außen, y hangaufwärts. Benutzen in auf=…: with_ = auflegen(…); zeichnen; k.st.pop()"""
    e = .01; p = Vector(S(x, f)); d = (Vector(S(x, max(0, f - e))) - Vector(S(x, min(1, f + e)))).normalized(); n = Vector((1, 0, 0)).cross(d).normalized(); q = n.cross(d) * -1; k.st.append(k.st[-1] @ Matrix.Translation(p + n * o) @ Matrix((d.cross(n), d, n)).transposed().to_4x4())
def auf_schilde(A, n=4, F=(.62,), g=(.13, .17), **kw):
    """auf=auf_schilde(A, 4): Reihe Schilde auf jeder Dachseite (Testudo), F = Höhen auf dem Dach"""
    def auf(k, S, s):
        for j, f in enumerate(F):
            for i in range(n): auflegen(k, S, (i - (n - 1) / 2) * kw.get('ab', 2.06 * g[0]), f, .025 + .012 * (i % 2)); schild(k, A, (0, 0, 0), g, **{a: b for a, b in kw.items() if a != 'ab'}); k.st.pop()
    return auf
def auf_fellen(farben=(FELL_BRAUN, FELL_GRAU, FELL_HELL), n=3):
    """auf=auf_fellen(): ungleiche Felle über der Deckung"""
    def auf(k, S, s):
        for i in range(n): auflegen(k, S, (i - (n - 1) / 2) * .36 + .05 * s, .45 + .12 * ((i + (s > 0)) % 2), .06); c = farben[(i + (s > 0)) % len(farben)]; platte(k, c, [(-.17, .2), (-.06, .17), (.06, .18), (.18, .22), (.14, .05), (.17, -.1), (.2, -.24), (.07, -.16), (-.05, -.2), (-.18, -.25), (-.14, -.08), (-.16, .06)], .025); k.st.pop()
    return auf
def auf_stacheln(c=STAHLB, n=5, F=(.3, .68), h=.11):
    """auf=auf_stacheln(): Eisenspitzen wie am Schildkrötenschiff"""
    def auf(k, S, s):
        for j, f in enumerate(F):
            for i in range(n - j): auflegen(k, S, (i - (n - j - 1) / 2) * .22, f, .02); k.cone(c, (0, 0, 0), .028, h, 4, (PI / 2, 0, 0)); k.st.pop()
    return auf
def daechlein(k, A, p, w=.7, d=.4, h=.2, deck=D_T, form='giebel', posten=0., giebel=False, ms=.42, **kw):
    """Kleines Dach mit First quer (über Querbalken, Winde, Verschluss). p = Mitte auf Traufhöhe, posten > 0: auf vier Pfosten dieser Länge"""
    with k.at(p, PI / 2): schutzdach(k, A, (0, 0, 0), w, d / 2, h, form, deck, giebel=giebel, zeichen=False, unten=0, ms=ms, fase=.05, **kw)
    if posten: [holz(k, A, (p[0] + s * (w / 2 - .09), p[1] - posten, p[2] + e * d * .34), (p[0] + s * (w / 2 - .09), p[1] + h * .25, p[2] + e * d * .34), .05) for s in (1, -1) for e in (1, -1)]
def spitzhut(k, A, p, r=.12, h=.22, n=8, c=ZIEGEL, m='t', kurve=.42):
    """Kegel- oder Pyramidendach (n = 4) auf einem Pfosten, oben ein Knauf; c mit m='v' für feste Farbe"""
    dreh(k, [tint(c, .5), tint(c, .8), c], [(r * .6, .01), (r, 0), (r * kurve, h * .5), (0, h)], n, m, p); knauf(k, A.zier, (p[0], p[1] + h + .01, p[2]), .026)
# ====================================================================== Seitenwände und Schirme
def wand(k, A, art, x, y, z0, z1, h, s=1, n=4):
    """Seitenverkleidung bei x = s·x von z0 bis z1, oben auf y, Höhe h: bretter | schilde | tuch (Spielerfarbe) | streifen | fell | matte (Stroh) | flecht | tafel (in Spielerfarbe mit Zeichen) | None"""
    if not art: return
    X = s * x; r = (z1 - z0) / n
    if art == 'bretter': [balken(k, tint(A.holz2, .9 + .2 * (i % 2)), (X, y - h - .02 * (i % 2), z0 + r * (i + .5)), (X, y + .02 * ((i + 1) % 2), z0 + r * (i + .5)), .035, r * .93) for i in range(n)]
    elif art == 'schilde': b = (z1 - z0) / n / 2; [schild(k, A, (X + s * .02, y - h / 2, z0 + r * (i + .5)), (b * 1.04, h * .55), s * PI / 2, -.08) for i in range(n)]
    elif art == 'tafel':
        O = [(-(z1 - z0) / 2, 0), (-(z1 - z0) / 2 + .03, -h * .8), (-(z1 - z0) / 2 + .1, -h), ((z1 - z0) / 2 - .1, -h), ((z1 - z0) / 2 - .03, -h * .8), ((z1 - z0) / 2, 0)]; kw = dict(p=(X, y, (z0 + z1) / 2), r=(0, s * PI / 2, 0)); platte(k, A.holz2, O, .04, **kw); platte(k, T, [(a * .9, b * .86 - .02) for a, b in O], .03, (X + s * .018, y, (z0 + z1) / 2), (0, s * PI / 2, 0), m='t')
        with k.at((X + s * .037, y - h * .5, (z0 + z1) / 2), s * PI / 2): zeichen_(k, A, h * .34)
    elif art in ('fell', 'matte', 'flecht', 'tuch', 'streifen'):
        c, c2 = {'fell': (FELL_BRAUN, FELL_GRAU), 'matte': (HALM, 0xc9a860), 'flecht': (0xa98a52, 0x8c6f3f), 'tuch': (T, None), 'streifen': (T, LEIN)}[art]; a, b = ((X, y, z1), (X, y, z0)) if s > 0 else ((X, y, z0), (X, y, z1)); tuch(k, [a, b, (X + s * .03, y - h, b[2]), (X + s * .03, y - h, a[2])], c, c2, n); balken(k, A.holz3, (X, y, z0 - .03), (X, y, z1 + .03), .035)
def schirm(k, A, art, z, y0=.24, h=.42, w=.62, rx=-.22):
    """Schutzschirm vorn vor der Mannschaft: bretter (mit Schild) | schilde (drei) | flecht | tuch | tor (Zinnen) | fell | None, oder eine Funktion (k) um die Mitte unten"""
    if not art: return
    with k.at((0, y0, z), 0, 1, rx):
        if callable(art): return art(k)
        if art in ('bretter', 'tor'):
            n = 5; r = w / n; [balken(k, tint(A.holz2, 1.08 - .16 * (i % 2)), ((i - 2) * r, 0, 0), ((i - 2) * r, h * ((1, .86)[i % 2] if art == 'tor' else 1 - .07 * abs(i - 2)), 0), r * .95, .045) for i in range(n)]; [balken(k, A.holz3, (-w * .48, y, -.035), (w * .48, y, -.035), .05, .035, up=(0, 1, 0)) for y in (h * .22, h * .7)]; schild(k, A, (0, h * .48, .03), (h * .36, h * .4))
        elif art == 'schilde': balken(k, A.holz2, (-w / 2, h * .5, -.02), (w / 2, h * .5, -.02), .05); [schild(k, A, ((i - 1) * w * .33, h * .5, .025 if i == 1 else .0), (w * .175, h * .52)) for i in range(3)]
        else: c, c2 = {'flecht': (0xa98a52, 0x8c6f3f), 'tuch': (T, None), 'streifen': (T, LEIN), 'fell': (FELL_BRAUN, FELL_HELL)}[art]; tuch(k, [(-w / 2, h, 0), (w / 2, h, 0), (w * .47, 0, .02), (-w * .47, 0, .02)], c, c2, 5); [balken(k, A.holz2, (s * w / 2, -.02, 0), (s * w / 2, h + .05, 0), .045) for s in (1, -1)]; balken(k, A.holz2, (-w / 2 - .04, h, 0), (w / 2 + .04, h, 0), .045); art != 'fell' and schild(k, A, (0, h * .5, .035), (h * .3, h * .33))
def winde(k, A, z, y, x=.24, r=.055, griff=.13, n=4):
    """Haspel quer am Ende: Seiltrommel und Handspeichen an beiden Seiten, dort greift die Mannschaft"""
    seilrolle(k, A.seil, (-x * .6, y, z), (x * .6, y, z), r, 4); walze(k, A.holz2, (-x - .06, y, z), (x + .06, y, z), r * .55, n=7); [walze(k, A.hell, (s * (x + .02), y - math.cos(a) * griff, z - math.sin(a) * griff), (s * (x + .02), y + math.cos(a) * griff, z + math.sin(a) * griff), .014, n=5) for s in (1, -1) for a in ([.5, .5 + PI / 2] if n > 2 else [.5])]
# ====================================================================== 1 Ramme
def ramme(k, A, kopf=kopf_faust, form='giebel', deck=D_T, L=1.22, B=.46, y=.5, H=.5, seite='schilde', r=.175, auf=None, ort=None, first=None, giebel=None, zeichen=True, mast=(0, -.5), extra=None, stamm=None, am_stamm=None, ms=.5, raeder_=None):
    """Ramme: Fahrgestell, Dach (form, deck, auf, ort, first, giebel wie schutzdach; form=None ohne Dach, nur Bock), schwingender Stamm (Teil ram) mit kopf(k, A), seite = Verkleidung (siehe wand). mast = (x, z) der Fahne oder None"""
    for s in (1, -1): holz(k, A, (s * .26, .25, -.58), (s * .26, .25, .58), .1); balken(k, A.holz3, (s * .24, .27, -.5), (s * .24, .55, -.76), .05)
    balken(k, A.hell, (-.31, .56, -.765), (.31, .56, -.765), .045); [holz(k, A, (-.3, .25, z), (.3, .25, z), .085, A.holz3) for z in (.47, -.47)]; yf = (y + H if form else 1.0) - .05
    hohl = form in ('asia', 'walm', 'zelt'); [holz(k, A, (s * .27, .27, z), (s * .15, y + H * .3, z * (.55 if form == 'walm' else 1)) if hohl else (s * .1, yf - .06, z), .075) for s in (1, -1) for z in (.43, -.43)]; q = .24 if form in ('panzer', 'walm') else L / 2 - .03; yb = yf - (.09 if hohl else .03); holz(k, A, (0, yb, -q), (0, yb, q), .075, A.holz3); [beschlag(k, A.eisen, (s * .26, .25, -.58), (s * .26, .25, .58), t, .1) for s in (1, -1) for t in (.03, .97)]
    if form: schutzdach(k, A, (0, y, 0), L, B, H, form, deck, ort, first, giebel, zeichen, auf=auf, ms=ms)
    for s in (1, -1): wand(k, A, seite, B - (.09 if hohl else .05), y - (.05 if hohl else -.02), -.4, .4, .25 - (.05 if hohl else 0), s, 2 if seite == 'schilde' else 5)
    with k.part('ram', (0, .4, 0)):
        c = A.hell if stamm is None else stamm; walze(k, c, (0, 0, -.62), (0, 0, .62), .088, .096, 9, mitte=HELL); [ring(k, A.eisen, (0, 0, z), (0, 0, 1), .108, .05, .08, 9) for z in (.42, .0, -.42)]; [leine(k, A.seil, (s * .07, .03, z), (s * .03, yf - .45, z), .012) for z in (.3, -.3) for s in (1, -1)]; [ring(k, A.seil, (0, 0, z), (0, 0, 1), .113, .035, .08, 7) for z in (.3, -.3)]
        with k.at((0, 0, .6)): kopf(k, A)
        am_stamm and am_stamm(k)
    raeder(k, A, .36, (.38, -.38), r, .065, **(raeder_ or {})); mast and fahne(k, A, (mast[0], yf, mast[1]), .44, .34, .2); extra and extra(k)
# ====================================================================== 2 Katapult
def katapult(k, A, bau='bock', seite='tafel', schirm_='bretter', becher='loeffel', polster=T, geschoss='stein', r=.175, mast=(.27, -.46), extra=None, am_arm=None, arm=None, bock_zier=None):
    """Katapult mit Löffelarm (Teil arm). bau = bock (schräge Streben) | onager (niedrig, schwere Wangen, dickes Spannbündel) | joch (runder Bogen) | gabel (Dreibein aus Stangen) | saeulen. seite und schirm_ siehe wand, schirm.
    becher = loeffel | korb | schlinge | schale (Metall); geschoss = stein | topf (Ton) | feuer (brennt) | kugel (Eisen) | dorn | eis. bock_zier(k) auf der Mitte des Querbalkens"""
    onager = bau == 'onager'; holzb = lambda a, b, w, **q: holz(k, A, a, b, w, **q)
    for s in (1, -1): holzb((s * .25, .24, -.6), (s * .25, .24, .58), .12 if not onager else .14); [beschlag(k, A.eisen, (s * .25, .24, -.6), (s * .25, .24, .58), t, .12 if not onager else .14, l=.05) for t in (.04, .96)]
    [holzb((-.3, .24, z), (.3, .24, z), .095, c=A.holz3) for z in (.5, -.44)]; winde(k, A, -.58, .33, .2, .05, .12)
    if onager:
        for s in (1, -1): platte(k, A.holz2, [(-.34, 0), (.3, 0), (.3, .1), (.12, .26), (-.12, .26), (-.34, .1)], .1, (s * .25, .26, .05), (0, -PI / 2, 0)); walze(k, A.zier, (s * .29, .36, .05), (s * .36, .36, .05), .105, .09, 12); walze(k, A.eisen, (s * .35, .36, .05), (s * .385, .36, .05), .05, n=8); holzb((s * .22, .3, .5), (s * .2, .7, .22), .075); balken(k, A.holz2, (s * .22, .3, .2), (s * .2, .82, .2), .11, .1)
        holz(k, A, (-.3, .78, .2), (.3, .78, .2), .13, A.holz2, .12)
    elif bau == 'joch': P = [(s_ * .27, .24 + h, .2 - .02 * h, .065, .06) for s_, h in ((-1, 0), (-1.02, .28), (-.72, .5), (0, .58), (.72, .5), (1.02, .28), (1, 0))]; rohr(k, A.holz2, P, 8, 2, up=(0, 0, 1)); [holzb((s * .25, .28, .5), (s * .22, .66, .22), .07) for s in (1, -1)]
    elif bau == 'gabel': [holzb((s * .25, .27, .46), (s * .15, .84, .2), .07) for s in (1, -1)]; [holzb((s * .25, .27, -.2), (s * .2, .82, .19), .06) for s in (1, -1)]; [seilrolle(k, A.seil, (s * .17, .72, .2), (s * .15, .8, .2), .055, 2) for s in (1, -1)]
    elif bau == 'saeulen': [(dreh(k, [A.zier, A.holz2, A.holz2, A.zier], [(.075, .28), (.075, .32), (.055, .36), (.05, .68), (.08, .72)], 9, p=(s * .25, 0, .2)), holzb((s * .25, .28, .52), (s * .24, .6, .24), .065)) for s in (1, -1)]
    else:
        for s in (1, -1): a, b = (s * .25, .28, .44), (s * .23, .8, .2); holzb(a, b, .1); holzb((s * .25, .28, -.24), (s * .23, .7, .17), .08); beschlag(k, A.eisen, a, b, .5, .1)
    if not onager and bau != 'joch': holz(k, A, (-.32, .76, .21), (.32, .76, .21), .12, A.holz2); [ring(k, A.eisen, (s * .3, .76, .21), (1, 0, 0), .085, .04, .05, 8) for s in (1, -1)]
    if polster is not None: rohr(k, polster, [(x, .755, .155, .055, .05) for x in (-.16, 0, .16)], 8, 1, mt(polster), up=(0, 1, 0)); [ring(k, A.seil, (x, .755, .16), (1, 0, 0), .07, .025, .05, 7) for x in (-.11, .11)]
    if bock_zier:
        with k.at((0, .84, .22)): bock_zier(k)
    seilrolle(k, A.seil, (-.24, .33, .05), (.24, .33, .05), .105 if onager else .085, 6)
    for s in (1, -1): wand(k, A, seite, .335, .48, -.3, .32, .2, s, 2 if seite == 'schilde' else 4)
    schirm(k, A, schirm_, .6)
    with k.part('arm', (0, .28, .05)):
        d = Vector((0, .22, -.975)).normalized(); c = A.hell if arm is None else arm; (walze(k, c, d * -.02, d * .62, .052, .04, 8) if A.balken != 'kant' else balken(k, c, d * -.02, d * .62, .085, .075)); [ring(k, A.seil, d * t, d, .062, .05, .035, 8) for t in (.3, .5)]; p = d * .72
        with k.at(p[:], 0, 1, -.22):
            if becher == 'korb': dreh(k, [0x9a7a44, 0xb59458, 0x9a7a44, 0xb59458, 0x6b5330], [(.05, -.07), (.1, -.04), (.115, 0), (.125, .035), (.11, .045), (.0, -.01)], 11)
            elif becher == 'schlinge': [leine(k, A.seil, (s * .03, .0, .12), (s * .09, .03, -.02), .012) for s in (1, -1)]; dreh(k, 0x7a4a28, [(.03, -.05), (.09, -.02), (.11, .03), (.0, -.02)], 9)
            else: cb = A.zier if becher == 'schale' else A.holz2; dreh(k, [tint(cb, .85), cb, tint(cb, 1.15), tint(cb, .7)], [(.05, -.075), (.105, -.045), (.13, .015), (.11, .02), (.0, -.03)], 12)
            {'stein': lambda: k.ball(STEINF, (0, .05, 0), .095, 1, .1, jit=.05), 'topf': lambda: dreh(k, [0xb5623a, 0xc4724a, 0xe8d8b0, 0x8a4a2c], [(.0, -.05), (.09, .02), (.085, .08), (.045, .12), (.05, .15)], 10), 'feuer': lambda: (k.ball(DUNKEL, (0, .05, 0), .085, 1, .1), [k.cone(c_, (x, .08, z), .045, h, 5, (0, 0, x * 2), 'g') for x, z, h, c_ in ((0, 0, .17, 0xffb040), (.04, .02, .11, 0xff7a20), (-.04, -.01, .12, 0xff8a28))]), 'kugel': lambda: kugel(k, KUGEL, (0, .05, 0), .09, 10), 'dorn': lambda: (kugel(k, EISEN2, (0, .05, 0), .075, 8), [k.cone(STAHLB, (x * .06, .05 + y * .06, z * .06), .025, .07, 4, (math.atan2(math.hypot(x, z), y) if z >= 0 else -math.atan2(math.hypot(x, z), y), 0, -math.atan2(x, abs(y) + .01) if not z else 0)) for x, y, z in ((0, 1, 0), (0, .2, 1), (0, .2, -1), (1, .2, 0), (-1, .2, 0))]), 'eis': lambda: k.ball(0x9fd4ea, (0, .05, 0), .1, 1, .2)}[geschoss]()
        am_arm and am_arm(k)
    raeder(k, A, .36, (.38, -.38), r, .065); mast and fahne(k, A, (mast[0], .28, mast[1]), .6, .34, .2); extra and extra(k)
# ====================================================================== 3 Speerschleuder
def speerschleuder(k, A, bogen='torsion', gestell='karren', schirm_=None, platte_=True, r=.225, mast=(-.07, -.5), extra=None, bolzen=None, bug=None, bogenfarbe=None, w=.54):
    """Speerschleuder. bogen = torsion (zwei Seilbündel, gerade Arme) | stahl (flacher Stahlbogen) | rueck (geschwungener Hornbogen) | holz (dicker Stabbogen) | doppel (zwei Bögen hintereinander) | drei (drei Bögen, chinesisch). gestell = karren | saeule (runder Fuß) | bock.
    platte_ = Schild vor den Bündeln (True, Form A.schild) oder Funktion (k); bug(k) = Zier an der Spitze der Schiene (z. B. tier), schirm_ siehe schirm"""
    c = A.holz2 if bogenfarbe is None else bogenfarbe; holz(k, A, (0, .24, -.56), (0, .24, .36), .12, d=.1); holz(k, A, (-.27, r, .2), (.27, r, .2), .1, A.holz3)
    if gestell == 'saeule': dreh(k, [A.zier, A.holz, A.holz2, A.zier], [(.12, .26), (.11, .3), (.07, .34), (.065, .47), (.11, .5)], 10, p=(0, 0, .1)); [balken(k, A.holz3, (s * .16, .25, .1 + .08 * s), (0, .42, .1), .045) for s in (1, -1)]
    elif gestell == 'bock': [holz(k, A, (s * .2, .26, z), (s * .04, .5, .1), .065) for s in (1, -1) for z in (.28, -.12)]
    else: [holz(k, A, (s * .07, .27, .22), (s * .06, .52, .13), .07) for s in (1, -1)]; holz(k, A, (0, .27, -.42), (0, .5, -.02), .07)
    [balken(k, A.holz3, (s * .05, .24, -.5), (s * .17, .05, -.58), .04) for s in (1, -1)]
    with k.at((0, .53, .08), 0, 1, -.1):
        balken(k, A.holz, (0, 0, -.58), (0, 0, .5), .13, .085); balken(k, A.hell, (0, .058, -.56), (0, .058, .5), .07, .035); [beschlag(k, A.eisen, (0, 0, -.58), (0, 0, .5), t, .13, .085) for t in (.05, .35, .97)]; sehne = 0xf2ede0
        def arme_(z, W, b=0.):
            E = (W, .05 + b, z - .2)
            if bogen == 'torsion': [(walze(k, c, (s * .12, .04, z), (s * W, .05, z - .2), .036, .022, 7), ring(k, A.zier, (s * W * .97, .05, z - .19), (1, 0, -.4), .032, .03, .02, 6)) for s in (1, -1)]
            else: P = {'stahl': ((0, .03), (.45, .0), (.8, -.09), (1, -.2)), 'rueck': ((0, .02), (.35, .06), (.7, -.02), (.9, -.2), (1, -.19)), 'holz': ((0, .04), (.5, -.01), (1, -.2))}.get(bogen, ((0, .03), (.5, 0), (1, -.2))); d = (.022, .034) if bogen == 'stahl' else (.034, .036); rohr(k, c, [(s * x * W, .05 + b, z + y, d[0] * (1.25 - .7 * x), d[1] * (1.25 - .65 * x)) for s, Q in ((-1, P[::-1]), (1, P[1:])) for x, y in Q], 7, 2, up=(0, 1, 0)); [knauf(k, A.zier, (s * W, .05 + b, z - .2), .032) for s in (1, -1)]; ring(k, A.seil, (0, .05 + b, z + .03), (1, 0, 0), .06, .09, .03, 8)
            [leine(k, sehne, (s * E[0], E[1], E[2]), (0, .1, -.3), .008) for s in (1, -1)]
        if bogen == 'torsion':
            for s in (1, -1): seilrolle(k, A.seil, (s * .15, -.12, .34), (s * .15, .19, .34), .058, 4); [walze(k, A.zier, (s * .15, y, .34), (s * .15, y + .035, .34), .075, .068, 10) for y in (-.15, .18)]; balken(k, A.holz, (s * .235, -.13, .34), (s * .235, .2, .34), .045, .13)
            [balken(k, A.holz2, (-.27, y, .34), (.27, y, .34), .15, .045, up=(0, 1, 0)) for y in (-.14, .2)]; arme_(.34, w)
        elif bogen == 'doppel': arme_(.38, w); arme_(.1, w * .78, .03)
        elif bogen == 'drei': arme_(.42, w * .9); arme_(.22, w, .02); arme_(-.02, w * .72, .04)
        else: arme_(.36, w)
        walze(k, A.hell, (0, .1, -.3), (0, .1, .5), .019, n=6); k.st.append(k.st[-1] @ Matrix.Translation((0, .1, .49))); bolzen(k) if bolzen else k.cone(STAHLB, (0, 0, 0), .05, .17, 4, (PI / 2, 0, 0)); k.st.pop()
        for a in (0, TAU / 3, -TAU / 3): koerper(k, [(math.sin(a) * u + math.cos(a) * v, .1 + math.cos(a) * u - math.sin(a) * v, z) for v in (.005, -.005) for u, z in ((.015, -.14), (.075, -.24), (.075, -.3), (.015, -.28))], [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6)], T, 't')
        if platte_ is True: schild(k, A, (0, .05 if bogen == 'torsion' else -.02, .42 if bogen == 'torsion' else .5), (.1, .15) if bogen == 'torsion' else (.12, .13), 0, -.05)
        elif platte_: k.st.append(k.st[-1] @ Matrix.Translation((0, .04, .42))); platte_(k); k.st.pop()
        if bug: k.st.append(k.st[-1] @ Matrix.Translation((0, -.01, .55))); bug(k); k.st.pop()
        winde(k, A, -.52, .02, .13, .04, .11)
    schirm(k, A, schirm_, .42, .2, .24, .6); raeder(k, A, .31, .2, r, .06); mast and fahne(k, A, (mast[0], .28, mast[1]), .6, .34, .2); extra and extra(k)
# ====================================================================== 4 Blide
def blide(k, A, bau='bock', gewicht='kasten', seite='schilde', geschoss='stein', r=.175, y=1.3, mast=(.26, 1.36), extra=None, am_arm=None, haspel='rad', deck=None, arm=None):
    """Blide mit langem Wurfarm (Teil arm, Drehpunkt auf y = 1,3). bau = bock (A-Gestell) | turm (Ständer mit Andreaskreuz) | dreibein (Stangenbündel) | saeule (ein Pfosten je Seite) | tor (Querholz oben). gewicht = kasten (Holz mit Eisenband) | steine (Netz) | blei (Walze) | fass | korb | fels | block (Stein, behauen)
    sitzt fest am Arm, damit es nach dem Schuss richtig liegt. haspel = rad (zwei Handräder) | speichen; deck = Deckung für ein kleines Dach auf dem Kasten"""
    for s in (1, -1): holz(k, A, (s * .31, .24, -.8), (s * .31, .24, .74), .12); [beschlag(k, A.eisen, (s * .31, .24, -.8), (s * .31, .24, .74), t, .12, l=.05) for t in (.03, .97)]
    [holz(k, A, (-.36, .24, z), (.36, .24, z), .1, A.holz3) for z in (.62, .1, -.62)]
    for s in (1, -1):
        X = s * .3; Y = s * .25
        if bau == 'turm': [holz(k, A, (X, .28, z), (Y, y + .02, .1 + (z - .1) * .28), .09) for z in (.5, -.3)]; holz(k, A, (s * .3, .34, .44), (s * .27, .92, -.1), .055, A.holz2); holz(k, A, (s * .3, .34, -.24), (s * .27, .92, .3), .055, A.holz2); holz(k, A, (s * .27, 1.0, -.12), (s * .27, 1.0, .32), .07, A.holz3); balken(k, A.holz2, (Y, y - .02, -.04), (Y, y - .02, .24), .1, .12)
        elif bau == 'dreibein': [holz(k, A, (X, .28, z), (s * .25, y + .12, .1 - (z - .1) * .22), .07) for z in (.54, .1, -.34)]; seilrolle(k, A.seil, (s * .25, y - .03, .1), (s * .25, y + .07, .1), .085, 3)
        elif bau == 'saeule': holz(k, A, (X, .28, .1), (Y, y + .06, .1), .14, d=.16); [holz(k, A, (X, .28, z), (s * .28, .86, .1 + (z - .1) * .12), .075, A.holz2) for z in (.52, -.32)]
        else: a, b = (X, .28, .54), (Y, y + .02, .15); holz(k, A, a, b, .105); holz(k, A, (X, .28, -.34), (Y, y + .02, .05), .105); holz(k, A, (s * .29, .7, -.16), (s * .29, .7, .36), .075, A.holz2); [beschlag(k, A.eisen, a, b, t, .105) for t in (.36, .86)]
        walze(k, A.eisen, (s * .2, y, .1), (s * .33, y, .1), .085, n=10); knauf(k, A.zier, (s * .345, y, .1), .05)
    if bau == 'tor': holz(k, A, (-.4, y + .13, .1), (.4, y + .13, .1), .11, A.holz2, .13)
    walze(k, A.eisen, (-.3, y, .1), (.3, y, .1), .035, n=7); wz = -.72; seilrolle(k, A.seil, (-.2, .36, wz), (.2, .36, wz), .06, 5); walze(k, A.holz2, (-.36, .36, wz), (.36, .36, wz), .035, n=7)
    for s in (1, -1):
        if haspel == 'rad': ring(k, A.holz2, (s * .37, .36, wz), (1, 0, 0), .17, .035, .135, 12)
        [walze(k, A.hell, (s * .37, .36 - math.cos(a) * .17, wz - math.sin(a) * .17), (s * .37, .36 + math.cos(a) * .17, wz + math.sin(a) * .17), .014, n=5) for a in (.3, .3 + PI / 2)]; wand(k, A, seite, .385, .62, -.14, .34, .3, s, 1 if seite == 'schilde' else 3)
    with k.part('arm', (0, y, .1)):
        d = Vector((0, -.66, -.75)); c = A.hell if arm is None else arm; (walze if A.balken != 'kant' else balken)(k, c, d * -.3, d * .45, .07 if A.balken != 'kant' else .13); (walze(k, c, d * .4, d * 1.32, .06, .032, 8) if A.balken != 'kant' else [balken(k, c, d * .4, d * .9, .1), balken(k, c, d * .88, d * 1.32, .07)]); [ring(k, A.seil if i % 2 else A.eisen, d * t, d, .088 if t < .6 else .066, .05, .05, 8) for i, t in enumerate((-.12, .2, .45, .9))]
        L = rahmen(k, d * -.2, d * -.64, (1, 0, 0))      # Gegengewicht: y nach außen am Arm, z quer (x der Welt)
        {'kasten': lambda: (balken(k, A.holz2, (0, 0, 0), (0, L, 0), .36, .34, fase=.12), [balken(k, A.eisen, (0, t, 0), (0, t + .045, 0), .385, .365, fase=.12) for t in (L * .12, L * .72)], [schild(k, A, (0, L * .5, e * .18), (.12, .13), 0 if e > 0 else PI, 0) for e in (1, -1)]), 'steine': lambda: ([k.ball(tint(STEINF, .85 + .1 * i), q, .145, 1, .15, jit=.06) for i, q in enumerate(((.1, .1, .05), (-.1, .12, -.05), (.05, .28, -.06), (-.06, .32, .07), (0, .2, 0)))], [ring(k, A.seil, (0, t, 0), (0, 1, 0), .225, .025, .2, 9) for t in (.1, .27)], [ring(k, A.seil, (0, .2, 0), q, .24, .025, .215, 10) for q in ((1, 0, .3), (.3, 0, 1))]), 'blei': lambda: (walze(k, 0x6f7887, (0, 0, 0), (0, L, 0), .19, .19, 12), [ring(k, A.zier, (0, t, 0), (0, 1, 0), .2, .05, .17, 12) for t in (.05, L - .05)]),
         'fass': lambda: (dreh(k, [A.hell, A.holz2, A.eisen, A.holz2, A.holz2, A.eisen, A.holz2, A.hell], [(0, 0), (.15, 0), (.175, .1), (.18, .15), (.19, L / 2), (.18, L - .15), (.175, L - .1), (.15, L), (0, L)], 12)), 'korb': lambda: (dreh(k, [0x8c6f3f, 0xa98a52] * 3 + [STEINF], [(.1, 0), (.16, .03), (.18, .1), (.17, .17), (.2, .24), (.19, .31), (.2, L - .04), (.0, L)], 11)), 'fels': lambda: (k.ball(STEINF, (0, L / 2, 0), (.2, .25, .19), 1, .16, jit=.06), [ring(k, A.seil, (0, t, 0), (0, 1, 0), .205, .035, .17, 10) for t in (.12, .3)]), 'block': lambda: (balken(k, STEINF, (0, 0, 0), (0, L, 0), .36, .34, fase=.08, ende=1.1), [balken(k, A.zier, (0, t, 0), (0, t + .035, 0), .38, .36, fase=.08) for t in (L * .08, L * .84)], [(k.st.append(k.st[-1] @ Matrix.Translation((0, L * .5, e * .172)) @ Matrix.Rotation(0 if e > 0 else PI, 4, 'Y')), zeichen_(k, A, .11), k.st.pop()) for e in (1, -1)])}[gewicht]()
        k.st.pop(); e = d * 1.32; [leine(k, A.seil, (s * .01, e.y, e.z), (s * .07, e.y - .03, e.z + .32), .011) for s in (1, -1)]; platte(k, 0x7a4a28, [(-.1, -.07), (.1, -.07), (.12, .07), (-.12, .07)], .02, (0, e.y - .1, e.z + .4), (PI / 2, 0, 0))
        {'stein': lambda: k.ball(STEINF, (0, e.y - .01, e.z + .4), .105, 1, .1, jit=.05), 'topf': lambda: dreh(k, [0xb5623a, 0xc4724a, 0xe8d8b0], [(.0, -.09), (.1, 0), (.09, .07), (.045, .12)], 10, p=(0, e.y, e.z + .4)), 'feuer': lambda: (k.ball(DUNKEL, (0, e.y, e.z + .4), .09, 1, .1), [k.cone(0xffa030, (x, e.y + .03, e.z + .4), .05, .17, 5, (0, 0, x * 3), 'g') for x in (-.03, .03)]), 'kugel': lambda: kugel(k, KUGEL, (0, e.y, e.z + .4), .1, 10), 'eis': lambda: k.ball(0x9fd4ea, (0, e.y, e.z + .4), .11, 1, .2)}[geschoss](); am_arm and am_arm(k)
    raeder(k, A, .41, (.55, -.55), r, .065); mast and fahne(k, A, (mast[0], mast[1], .1), .5, .44, .27); extra and extra(k)
# ====================================================================== Rohre
ROHRE = {      # Profil: (Anteil der Länge ab Boden, Radius, Farbe ab hier: c Metall, z Zier, h Holz, r Reif)
    'feld': ((0, .92, 'z'), (.03, 1.1, 'c'), (.08, 1.08, 'c'), (.1, 1., 'c'), (.3, .95, 'z'), (.34, .93, 'c'), (.55, .84, 'z'), (.59, .82, 'c'), (.9, .7, 'z'), (.93, .88, 'z'), (.98, .92, 'c'), (1, .8, 'c')),
    'glatt': ((0, .9, 'c'), (.05, 1.12, 'c'), (.3, 1.1, 'c'), (.5, .84, 'c'), (.92, .74, 'c'), (.95, .84, 'c'), (1, .82, 'c')), 'stab': ((0, .95, 'r'), (.05, 1.1, 'r'), (.07, .95, 'c'), (.2, .95, 'r'), (.21, 1.1, 'r'), (.26, 1.1, 'c'), (.27, .95, 'c'), (.45, .95, 'r'), (.46, 1.1, 'r'), (.51, 1.1, 'c'), (.52, .95, 'c'), (.7, .95, 'r'), (.71, 1.1, 'r'), (.76, 1.1, 'c'), (.77, .95, 'c'), (.94, .95, 'r'), (.95, 1.14, 'r'), (1, 1.1, 'r')),
    'kammer': ((0, .6, 'r'), (.04, .68, 'c'), (.33, .62, 'z'), (.36, .8, 'c'), (.42, 1.05, 'z'), (.47, 1.05, 'c'), (.5, 1., 'c'), (.68, 1., 'z'), (.72, 1.06, 'z'), (.76, 1., 'c'), (.93, 1., 'z'), (.95, 1.14, 'z'), (1, 1.1, 'z')), 'vase': ((0, .7, 'z'), (.05, .8, 'c'), (.15, 1.15, 'c'), (.3, 1.2, 'z'), (.35, 1., 'c'), (.5, .72, 'c'), (.9, .7, 'z'), (.93, .95, 'z'), (1, 1.05, 'z')), 'glocke': ((0, .85, 'z'), (.06, 1., 'c'), (.5, .95, 'z'), (.56, 1.04, 'c'), (.62, .98, 'c'), (.9, 1.05, 'z'), (.94, 1.22, 'z'), (1, 1.2, 'z')), 'saeule': ((0, 1.1, 'z'), (.08, 1.1, 'c'), (.1, .9, 'c'), (.88, .8, 'z'), (.91, 1.05, 'z'), (1, 1.1, 'z'))}
def lauf(k, A, art, r, z0, z1, bohr=.5, c=M_BRONZE, zier=None, rx=0., n=14, knauf_=True, zapfen=.13, henkel=True, seiten=None):
    """Geschützrohr längs z von z0 (Boden) bis z1 (Mündung), rx < 0 hebt es an. art: feld (Ringe, Mündungswulst) | glatt (spätes Eisen) | stab (Eisenstäbe mit Reifen) | kammer (Bombarde) | vase (bauchig, früh) | glocke (Mörser) | saeule; Holzrohr: art='stab', c=Holzfarbe. bohr = Bohrung als Anteil, zapfen = halbe Breite der Schildzapfen"""
    zier = A.zier if zier is None else zier; F = {'c': c, 'z': zier, 'r': A.eisen}; P = ROHRE[art]; L = z1 - z0; Rm = P[-1][1] * r
    with k.at((0, 0, 0), 0, 1, rx):
        dreh(k, [F[P[0][2]]] + [F[q[2]] for q in P], [(0, z0)] + [(q[1] * r, z0 + q[0] * L) for q in P] + [(bohr * r, z1)], n, r=(PI / 2, 0, 0))
        dreh(k, [tint(c, .35), DUNKEL], [(bohr * r, z1), (bohr * r * .96, z1 - min(.09, L * .2)), (0, z1 - min(.09, L * .2))], min(n, 14), r=(PI / 2, 0, 0))
        if knauf_: walze(k, c, (0, 0, z0 + .01), (0, 0, z0 - r * .35), r * .28, r * .22, 7); kugel(k, zier, (0, 0, z0 - r * .5), r * .34, 8)
        if zapfen: walze(k, c, (-zapfen, 0, 0), (zapfen, 0, 0), r * .36, n=8)
        if henkel: [rohr(k, zier, [(s * r * .42, r * .8, -.01, .012, .012), (s * r * .46, r * 1.35, .04, .016, .014), (s * r * .42, r * .8, .11, .012, .012)], 5, 1) for s in (1, -1)]
        if art != 'kammer': knauf(k, DUNKEL, (0, r * 1.02, z0 + L * .12), .016)
def maulmass(rohr_, m): return max(m, .86 * max(q[1] for q in ROHRE[rohr_][-4:]))      # der Mündungswulst darf nicht aus dem Maul ragen
def maul(k, art, r, z1, c, c2=None, rx=0., auge=0xf2c84a, horn=None, auge_g=False):
    """Mündung als aufgerissenes Maul um das Rohr (r = Rohrradius dort, z1 = Mündung): drache | tiger | loewe | krokodil | wolf | hai. Rund 250 Dreiecke"""
    c2 = 0xf0e6cc if c2 is None else c2; horn = c2 if horn is None else horn; lang = {'krokodil': 2.3, 'drache': 1.7, 'hai': 1.5, 'wolf': 1.6}.get(art, 1.15); g = mt(c)
    with k.at((0, 0, 0), 0, 1, rx), k.at((0, 0, z1), 0, r):
        rohr(k, c, [(0, .1, -2.2, 1.05, 1.05), (0, .18, -1.3, 1.45, 1.45), (0, .15, -.4, 1.4, 1.35), (0, .1, -.02, 1.25, 1.2)], 11, 1, g, ends=(True, False), up=(0, 1, 0)); rohr(k, c, [(0, .95, -.7, 1.15, .6), (0, 1.0, .2, 1., .48), (0, .92, lang * .7, .8, .4), (0, 1.05, lang, .5, .34)], 9, 1, g, up=(0, 1, 0)); rohr(k, tint(c, .85), [(0, -.85, -.6, 1.05, .45), (0, -1.05, .3, .9, .3), (0, -1.1, lang * .85, .5, .2)], 9, 1, g, up=(0, 1, 0))
        for s in (1, -1):
            kugel(k, auge, (s * .78, 1.25, -.45), .32, 7, 'g' if auge_g else 'v'); kugel(k, DUNKEL, (s * .92, 1.3, -.22), .16, 5); balken(k, tint(c, .8), (s * .35, 1.68, -.2), (s * 1.2, 1.62, -.65), .35, .22, g); knauf(k, DUNKEL, (s * .28, 1.28, lang * .95), .13); [k.cone(c2, (s * (.8 - .22 * i), .68, .15 + lang * .32 * i), .15, -.5, 4) for i in range(3)]; k.cone(c2, (s * .55, -.9, lang * .62), .14, .48, 4)
            if art == 'drache': rohr(k, horn, [(s * .6, 1.5, -1.0, .24, .24), (s * .85, 2.1, -1.9, .18, .18), (s * .9, 2.2, -2.9, .02, .02)], 6, 1); platte(k, tint(c, .9), [(0, .5), (s * .9, .9), (s * .7, .2), (s * 1.1, -.2), (0, -.5)], .12, (s * 1.25, .2, -1.1), (0, -s * .7, 0), m=g)
            elif art not in ('krokodil', 'hai'): kugel(k, tint(c, .9), (s * .95, 1.75, -1.2), (.4, .45, .2), 7, g)
            if art == 'tiger': [balken(k, DUNKEL, (s * .2, 1.58 - .03 * j, -.75 - .5 * j), (s * 1.25, .75, -.75 - .5 * j), .16, .2) for j in range(3)]
        if art == 'loewe': dreh(k, 0x8a5426 if c != M_GOLD else tint(c, .7), [(1.2, -2.1), (2.1, -1.7), (2.15, -1.2), (1.3, -.7)], 12, r=(PI / 2, 0, 0), defo=lambda a, q, y: (q * (1 + .09 * math.cos(a * 12)), y))
        if art in ('drache', 'krokodil'): [platte(k, tint(c, .75), [(-.35, 0), (.35, 0), (-.25, .75 - .1 * i)], .14, (0, 1.45, -.9 - i * .7), (0, PI / 2, 0), m=g) for i in range(3)]
        if art == 'hai': platte(k, c, [(-.6, 0), (.5, 0), (-.7, 1.3)], .18, (0, 1.3, -1.3), (0, PI / 2, 0), m=g)
def lafette(k, A, x=.1, hoch=.46, z=.13, lang=.64, art='wangen', c=None, w=.07, tief=.06):
    """Wandlafette: zwei schräge Wangen mit Schwanz bis z = -lang. art = wangen | schlitten (flacher Block) | kasten (spätes Eisen, schmal) | geschnitzt (gerundeter Schwanz mit Zier). c = T streicht sie in Spielerfarbe"""
    c = A.holz if c is None else c; m = mt(c)
    for s in (1, -1):
        balken(k, c, (s * x, hoch - .09, z + .05), (s * x * .8, tief + .02, -lang), w, .16, m, .16); balken(k, tint(c, 1.06), (s * x, hoch - .26, z), (s * x, hoch + .015, z), w * 1.15, .22, m, .18); balken(k, A.eisen, (s * x, hoch + .03, z - .1), (s * x, hoch + .03, z + .1), w * 1.2, .035, up=(0, 1, 0)); [beschlag(k, A.eisen, (s * x, hoch - .09, z + .05), (s * x * .8, tief + .02, -lang), t, w, .16) for t in (.42, .8)]
        if art == 'geschnitzt': kugel(k, A.zier, (s * x * .8, tief + .05, -lang), .065, 8)
    balken(k, A.holz3 if c != T else A.eisen, (-x, tief + .04, -lang + .05), (x, tief + .04, -lang + .05), .1, .09); balken(k, A.holz3, (-x, .24, z - .16), (x, .24, z - .16), .09); ring(k, A.eisen, (0, tief + .03, -lang - .07), (0, 1, 0), .05, .025, .03, 8)
    if art == 'schlitten': balken(k, A.holz3, (0, tief + .1, -lang + .1), (0, .28, z + .1), x * 1.6, .07)
# ====================================================================== 5 Feldkanone
def kanone(k, A, rohr_='feld', c=M_BRONZE, zier=None, maul_=None, lafette_='wangen', lc=None, seite='schild', r=.235, rr=.108, z1=.66, rx=-.06, mast=(0, -.5), extra=None, am_rohr=None, bohr=.5, maulfarbe=None, raeder_=None):
    """Feldkanone: Lafette, zwei große Räder, Rohr (Teil ram, Zapfen auf y .46). rohr_ siehe lauf, maul_ = Mündungstier (drache, tiger, loewe …), lc = Farbe der Lafette (T erlaubt), seite = schild | None, am_rohr(k) malt am Rohr (Ursprung Zapfen)"""
    lafette(k, A, .1, .46, .13, .62, lafette_, lc); walze(k, A.eisen, (-.25, r, .12), (.25, r, .12), .03, n=7); koerper(k, [(s * .07, y, z) for s in (1, -1) for y, z in ((.3, -.24), (.38, -.24), (.33, -.06), (.3, -.06))], [(0, 1, 2, 3), (4, 5, 6, 7), (1, 2, 6, 5), (0, 1, 5, 4), (2, 3, 7, 6)], A.hell)
    with k.part('ram', (0, .46, .13)): lauf(k, A, rohr_, rr, -.37, z1, bohr, c, zier, rx); maul_ and maul(k, maul_, rr * maulmass(rohr_, .82), z1, c if maulfarbe is None else maulfarbe, rx=rx); am_rohr and am_rohr(k)
    if seite == 'schild': [schild(k, A, (s * .155, .33, -.14), (.105, .12), s * PI / 2, 0) for s in (1, -1)]
    raeder(k, A, .235, .12, r, .06, **(raeder_ or {})); mast and fahne(k, A, (mast[0], .2, mast[1]), .56, .32, .19); extra and extra(k)
# ====================================================================== 6 Bombarde
def bombarde(k, A, rohr_='kammer', c=EISEN, zier=None, maul_=None, bett='balken', seite='schilde', r=.175, rr=.215, rx=-.1, z0=-.5, z1=.52, mast=(-.24, -.5), extra=None, am_rohr=None, bohr=.68, maulfarbe=None, lc=None, schirm_=None):
    """Bombarde: schweres Bett auf vier Rollen, sehr weites Rohr (Teil ram, y .56). bett = balken | schlitten (vorn aufgebogen) | stein | wiege (Halbrund). seite siehe wand, schirm_ siehe schirm"""
    lc = A.holz if lc is None else lc
    if bett == 'stein': balken(k, STEINF, (0, .28, -.6), (0, .28, .56), .5, .16, fase=.12)
    else: [balken(k, tint(lc, .95 + .12 * (i % 2)), ((i - 1.5) * .135, .27, -.62), ((i - 1.5) * .135, .27, .58), .13, .12, mt(lc)) for i in range(4)]
    if bett == 'schlitten': [rohr(k, A.holz2, [(s * .31, .26, -.55, .05, .06), (s * .31, .26, .3, .05, .06), (s * .31, .34, .58, .045, .05), (s * .31, .5, .66, .03, .035)], 7, 1, up=(1, 0, 0)) for s in (1, -1)]
    for z in (.3, -.24): balken(k, A.holz2, (-.27, .36, z), (.27, .36, z), .12, .13); [balken(k, A.holz2, (s * .25, .33, z), (s * .25, .56, z), .09, .13) for s in (1, -1)]; beschlag(k, A.eisen, (-.27, .36, z), (.27, .36, z), .5, .13, .12)
    balken(k, A.holz3, (-.28, .46, -.57), (.28, .46, -.57), .26, .09, up=(0, 1, 0)); [walze(k, A.hell, (s * .27, .34, -.5), (s * .27, .56, -.3), .03, n=6) for s in (1, -1)]
    with k.part('ram', (0, .56, 0)): lauf(k, A, rohr_, rr, z0, z1, bohr, c, zier, rx, 18, False, None, False); maul_ and maul(k, maul_, rr * maulmass(rohr_, .9), z1 - .04, c if maulfarbe is None else maulfarbe, rx=rx); [ring(k, A.eisen, (s * rr * 1.1, .02, z), (0, 0, 1), .05, .025, .03, 7) for s in (1, -1) for z in (.0, .26)]; am_rohr and am_rohr(k)
    for s in (1, -1): wand(k, A, seite, .325, .42, -.44, .44, .24, s, 2 if seite == 'schilde' else 5)
    schirm(k, A, schirm_, .56, .2, .22, .6); raeder(k, A, .37, (.4, -.4), r, .07); mast and fahne(k, A, (mast[0], .3, mast[1]), .78, .36, .22); extra and extra(k)
# ====================================================================== 7 Haubitze
def haubitze(k, A, rohr_='glocke', c=EISEN, zier=None, maul_=None, lafette_='kasten', lc=None, seite='schild', r=.26, rr=.155, rx=-.62, z0=-.3, z1=.43, mast=(-.02, -.6), extra=None, am_rohr=None, bohr=.68, maulfarbe=None, raeder_=None, band=True):
    """Haubitze: kurzes weites Rohr steil nach oben (Teil ram, y .54), hohe Lafette, Richtrad aus Messing. band = Ring in Spielerfarbe um das Rohr"""
    lafette(k, A, .15, .54, .1, .66, lafette_, lc, .075); walze(k, A.eisen, (-.3, r, .08), (.3, r, .08), .032, n=7); ring(k, A.zier, (.29, .36, -.08), (1, 0, 0), .075, .022, .055, 9); walze(k, A.zier, (.17, .36, -.08), (.3, .36, -.08), .014, n=5); balken(k, A.zier, (.29, .3, -.08), (.29, .42, -.08), .018)
    with k.part('ram', (0, .54, .1)):
        lauf(k, A, rohr_, rr, z0, z1, bohr, c, zier, rx, 18, True, .19, False)
        with k.at((0, 0, 0), 0, 1, rx): band and ring(k, T, (0, 0, .07), (0, 0, 1), rr * 1.07, .12, rr * .9, 14, 't')
        maul_ and maul(k, maul_, rr * maulmass(rohr_, .92), z1 - .03, c if maulfarbe is None else maulfarbe, rx=rx); am_rohr and am_rohr(k)
    if seite == 'schild': [schild(k, A, (s * .2, .4, -.16), (.11, .125), s * PI / 2, 0) for s in (1, -1)]
    raeder(k, A, .29, .08, r, .065, **(raeder_ or {})); mast and fahne(k, A, (mast[0], .15, mast[1]), .66, .34, .2); extra and extra(k)
# ====================================================================== 8 Drehkanone
def drehkanone(k, A, laeufe=6, c=0x6f7888, zier=None, schild_='rund', lc=None, lafette_='kasten', r=.25, maul_=None, trichter='trichter', mast=(.04, -.64), extra=None, zeichen=True, muster=None, maulfarbe=None, raeder_=None, schildfarbe=T):
    """Drehkanone: Bündel aus Läufen (Teil sails, dreht sich um z) hinter dem Schutzschild, Kurbel rechts, Trichter oben. schild_ = rund | wappen | eck | zinnen | fluegel | drachen … (Formen aus stilkit.FORMEN) | None; trichter = trichter | kasten | trommel; maul_ = Tier unter den Läufen am Schild"""
    zier = A.zier if zier is None else zier; lafette(k, A, .1, .36, .08, .7, lafette_, lc, .065); walze(k, A.eisen, (-.27, r, .08), (.27, r, .08), .03, n=7); G = A.eisen
    balken(k, zier, (0, .52, -.22), (0, .52, .06), .2, .2, fase=.2); walze(k, G, (0, .52, .05), (0, .52, .11), .12, n=12); walze(k, zier, (0, .52, -.28), (0, .52, -.2), .07, .095, 10); balken(k, A.holz2, (0, .36, -.18), (0, .44, -.18), .16, .24)
    if trichter == 'kasten': balken(k, G, (0, .6, -.06), (0, .82, -.06), .1, .14); balken(k, zier, (0, .82, -.06), (0, .85, -.06), .13, .17)
    elif trichter == 'trommel': walze(k, zier, (-.07, .74, -.06), (.07, .74, -.06), .12, n=12); walze(k, G, (-.085, .74, -.06), (.085, .74, -.06), .05, n=8)
    else: dreh(k, [G, zier, zier, tint(zier, .6), DUNKEL], [(.05, .6), (.055, .68), (.12, .82), (.125, .85), (.1, .83), (.045, .7), (0, .7)], 8, p=(0, 0, -.06))
    rohr(k, G, [(.1, .52, -.14, .016, .016), (.22, .52, -.14, .016, .016), (.23, .42, -.14, .016, .016), (.26, .4, -.14, .016, .016)], 5, 1); walze(k, A.hell, (.25, .4, -.14), (.35, .4, -.14), .024, n=7)
    with k.part('sails', (0, .52, .12)):
        R = .064 if laeufe > 4 else .056; Q = [(math.sin(i / laeufe * TAU) * R, math.cos(i / laeufe * TAU) * R) for i in range(laeufe)]; [walze(k, c, (x, y, -.02), (x, y, .76), .029, .026, 7, mitte=DUNKEL) for x, y in Q]; walze(k, G, (0, 0, 0), (0, 0, .7), .03, n=6); [ring(k, zier if z < .6 else G, (0, 0, z), (0, 0, 1), .108, .045, .05, 12) for z in (.04, .36, .68)]
    if schild_:
        O = SK.FORMEN[schild_ if schild_ not in ('zinnen', 'fluegel') else 'eck'] if schild_ not in ('zinnen', 'fluegel') else [(-1, -1), (1, -1), (1, 1), (.6, 1), (.6, .78), (.25, .78), (.25, 1), (-.25, 1), (-.25, .78), (-.6, .78), (-.6, 1), (-1, 1)] if schild_ == 'zinnen' else [(-.35, -1), (.35, -1), (1.05, -.3), (1.15, .9), (.4, .55), (0, 1), (-.4, .55), (-1.15, .9), (-1.05, -.3)]; O = O[::2] if len(O) > 20 else O; mu = muster or [schildfarbe]; n = len(O)
        for s in (1, -1):      # zwei Hälften mit Schlitz für die Läufe
            H = [(max(.11, s * x * .37) * s, y * .27) for x, y in O if s * x * .37 > -.02]; ys = [b for _, b in H]; cx = s * .24
            if len(H) < 3: continue
            H = sorted(set((round(a, 3), round(b, 3)) for a, b in H), key=lambda q: math.atan2(q[1] - (max(ys) + min(ys)) / 2, (q[0] - cx))); col = mu[(0 if s > 0 else 1) % len(mu)]; platte(k, G, H, .03, (0, .57, .165), (-.08, 0, 0)); my = (max(ys) + min(ys)) / 2; platte(k, col, [(cx + (a - cx) * .86, my + (b - my) * .88) for a, b in H], .03, (0, .57, .18), (-.08, 0, 0), m=mt(col))
            if zeichen:
                with k.at((s * .235, .57, .203), 0, 1, -.08): zeichen_(k, A, .085)
        yo = max(y for _, y in O) * .27; col = mu[0]; balken(k, G, (-.13, .57 + yo * .78, .16), (.13, .57 + yo * .78, .16), yo * .38, .03, up=(0, 0, 1)); balken(k, col, (-.11, .57 + yo * .78, .18), (.11, .57 + yo * .78, .18), yo * .26, .03, mt(col))
    if maul_: tier(k, maul_, zier if maulfarbe is None else maulfarbe, .1, (0, .36, .26))
    raeder(k, A, .285, .08, r, .06, **(raeder_ or {})); mast and fahne(k, A, (mast[0], .12, mast[1]), .68, .32, .2); extra and extra(k)
# ====================================================================== Bauen
NAMEN = ('ram', 'cat', 'bal', 'treb', 'can', 'bomb', 'how', 'gat'); GRENZE = 4000
MASSE = dict(ram=(.8, 1.42, 1.48), cat=(.99, .93, 1.33), bal=(1.06, .93, 1.29), treb=(1.17, 1.96, 1.64), can=(.59, .78, 1.47), bomb=(.8, 1.11, 1.2), how=(.67, .93, 1.33), gat=(.78, .85, 1.67))      # Breite, Höhe, Länge des gemeinsamen Geräts
TEILE = dict(ram={'ram': (0, .4, 0)}, cat={'arm': (0, .28, .05)}, bal={}, treb={'arm': (0, 1.3, .1)}, can={'ram': (0, .46, .13)}, bomb={'ram': (0, .56, 0)}, how={'ram': (0, .54, .1)}, gat={'sails': (0, .52, .12)})
ZAHLR = dict(ram=4, cat=4, bal=2, treb=4, can=2, bomb=4, how=2, gat=2)
def neu(name, volk, samen=0): k = Kit(zlib.crc32(name.encode()) % 9973 + samen); k.jit = .04; k.ao = .3; k.aos = .7; k.cull = False; return k
def pruefen(n, k):
    """Maße gegen das gemeinsame Gerät (Grenzen wie tools/stil.mjs); gibt Liste der Mängel"""
    w = []; P = []; t = k.tris()
    for q, (v, *_) in k.L.items(): o = k.parts.get(q, {'p': (0, 0, 0)})['p']; P += [tuple(a + b for a, b in zip(p, o)) for p in v]
    lo, hi = [min(p[i] for p in P) for i in range(3)], [max(p[i] for p in P) for i in range(3)]; B, H, L = MASSE[n]; f = [(hi[0] - lo[0]) / B, hi[1] / H, (hi[2] - lo[2]) / L]; f[0] > 1.28 and w.append(f'Breite ×{f[0]:.2f}'); f[0] < .77 and w.append(f'Breite nur ×{f[0]:.2f}'); .72 < f[1] < 1.38 or w.append(f'Höhe ×{f[1]:.2f}'); .77 < f[2] < 1.28 or w.append(f'Länge ×{f[2]:.2f}'); t > GRENZE and w.append(f'{t} Dreiecke'); lo[1] < -.02 and w.append(f'ragt {-lo[1]:.2f} in den Boden')
    w += [f'Teil {q} fehlt' for q in [*TEILE[n], *(f'wheel{i}' for i in range(ZAHLR[n]))] if q not in k.L]; w += [f'Teil {q} unbekannt' for q in k.L if q and q not in TEILE[n] and q[:5] != 'wheel']; any('t' in m for *_, m in k.L.values()) or w.append('keine Spielerfarbe')
    return w, [round(x, 2) for x in f]
def bauen(volk, GER):
    """GER = {'ram': Funktion(k), 'cat': …}. Schreibt assets/raw/sg<volk>.glb und blender/neustil/<volk>g.json; danach node tools/pack.mjs sg<volk>"""
    import bpy; RAW = os.path.join(HERE, '..', 'assets', 'raw'); os.makedirs(RAW, exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); stil.SPAR[0] = stil.FEIN[0] = True; coll = bpy.data.collections.new('sg'); bpy.context.scene.collection.children.link(coll); mangel = 0
    for n in NAMEN:
        if n not in GER: print(f'ACHTUNG {n} fehlt', flush=True); mangel += 1; continue
        k = neu(n, volk)
        try: GER[n](k)
        except Exception: traceback.print_exc(); print('FEHLER in', n, flush=True); mangel += 1; continue
        w, f = pruefen(n, k); mangel += bool(w); print(f'{n} {k.tris()} Dreiecke, Breite/Höhe/Länge ×', f, '  ACHTUNG ' + '; '.join(w) if w else '', flush=True); alt = set(coll.objects); o = k.build(f'st_u_{n}_f{volk}', coll); O = [p for p in coll.objects if p not in alt]; stil.malen(O); BA.haengen(O)
    export(os.path.join(RAW, f'sg{volk}.glb'), coll); stil.liste(f'{volk}g', [f'u_{n}_f{volk}' for n in GER]); print(f'Volk {volk}: {len(GER)} Geräte' + (f', {mangel} mit ACHTUNG' if mangel else ', Maße in Ordnung'), flush=True)
def schau(GER, datei, nur=None, spalten=4):
    """Vorschau ohne Spiel (Sekunden): zeichnet die Geräte nach datei (png)"""
    def f(b):
        def g(k):
            b(k)
            for v, *_ in k.L.values(): v[:] = [tuple(x * .6 for x in p) for p in v]
            for q in k.parts.values(): q['p'] = [x * .6 for x in q['p']]
        return g
    SK.schau({n: f(b) for n, b in GER.items() if not nur or n in nur}, datei, True, spalten, .75)
def los(volk, GER):
    """Start eines Volksskripts: ohne Argumente bauen, sonst  -- bild.png [ram cat …]  nur ansehen"""
    A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(GER, A[0], A[1:] or None) if A else bauen(volk, GER)
