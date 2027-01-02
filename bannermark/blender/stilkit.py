"""Baukasten für die Truppen aller Völker im neuen Bildstil. Er setzt auf den Werkzeugen aus stil.py auf und reicht sie mit durch.

EIN VOLK BEGINNEN: blender/stilf_<f>.py (Beispiele in voller Länge: stilf_0.py, stilrom.py; je Kulturkreis eine Musterfigur am Ende dieser Datei)
    import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from stilkit import *
    S.GOLD = M_GOLD                                     # Schnallen und Borten aus stil.py glänzen auch
    def musketier(k):
        uniformrock(k, T, ROT, weste=WEISS)             # 1. Körper: genau ein Grundkleid, darüber Rüstung, Gürtel, Kragen
        stiefelbeine(k, WEISS)                          # 2. Beine (Teile leg0, leg1) – immer genau ein Beinpaar
        kopf(k, HAUT, None, 'schnurr', haare=False)     # 3. Kopf, dann Hut oder Helm darauf; haare=False unter Helmen
        tschako(k)
        arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=T, auf=ROT)      # 4. Arme samt Waffen (Teile armR, armL)
    def kamelreiter(k):
        kamel(k)
        with reiter(k, KAMEL):                          # nur beim Kamel; auf dem Pferd entfällt die Zeile
            reitbeine(k, WEISS, LED)
            with sitz(k): hemd(k, T); kopf(k); turban(k)     # Körper, Kopf und Rüstung wie zu Fuß
            arme_reiter(k, 'reiter', lambda k, H: stange(k, H), lambda k, H: schild(k, (-.1, H[1], H[2]), ry=-1.05))
    FIG = volk(u_musk_f9=musketier, u_scout_f9=kamelreiter)
    if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 4, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(9, FIG)
  Vorschau ohne Spiel (1 Minute):  Blender -b --factory-startup --python blender/stilf_9.py -- bild.png [fern] [musk …]
  Bauen und ins Spiel (4 Minuten): Blender -b --factory-startup --python blender/stilf_9.py; node tools/pack.mjs st9 sh9; node tools/stilbild.mjs <ordner> 9 figuren

MASSE  y hoch, Front +z, rechte Hand +x. Boden -.05, Hüfte .27, Schulter .495, Kopfmitte .62. Im Kopfmaß (with im_kopf(k)): Scheitel .165, Brauen .12, Augen .097.
FARBEN T = Spielerfarbe (kräftig an mindestens drei Stellen). M_GOLD M_BRONZE M_KUPFER glänzen als Metall, FELL_BRAUN FELL_GRAU FELL_HELL zotteln, HAUT HAUT2 HAUT_OLIV HAUT_BRAUN HAUT_ROTBRAUN HAUT_DUNKEL HAUT_TIEF
       bleiben Haut (dunkle Farbzahlen hielte das Spiel für Leder). HAAR[0] Haar, HAAR[1:] Bartformen: das Spiel gibt jedem Mann eigene Haarfarbe und Bart. Marken darf man mit tint() tönen, nie mit mix() mischen.
       STAHL STAHL2 KETTE LED LED2 LED3 HOLZ LEIN WEISS ROT GRUEN STROH STEPP ELFEN SCHWARZ …; eigene Farben als 0xrrggbb, nicht zu dunkel (unter 0x28 wirkt es als Loch).
WICHTIG Bewegung macht js/pose.js nach dem Typ der Einheit: Schützen mit Feuerwaffe (musk skirm gunner drag guard rep) brauchen HALTUNG 'gewehr', gren 'wurf', keg 'fass', Bogen 'bogen', Armbrust 'armbrust', alles andere 'steht' oder 'locker'.
       Waffen zeigen in Ruhe nach oben und leicht nach vorn (an=…), dann gehen sie nicht durch den Kopf. Glut (m='g') bei Fässern rechts der Mitte (x > .04).
       Obergrenzen: fern 1800 Dreiecke, Reiter 2600; nah 9000 / 13000. bauen kürzt zu viel Kleinkram selbst weg und meldet „ÜBER DER GRENZE"; with wichtig(k): schützt ein Teil davor. q(nah, fern) wählt je Fassung.

GRUNDLAGEN rohr kugel dreh platte (stil.py) · gitter tuch strang knopf scheibe · im_kopf(k) sitz(k) vorn_z(y) q(nah, fern) wichtig(k) tint(c, f) mt(c)
KLEIDUNG   hemd(c, w, d) schoss(c, y, w, falten, saum) hemdrock(c, saum) robe(c, saum, l, mitte=) mantelkleid(c, c2, weste=) Kaftan · kimono(c, c2, hakama=) karorock Kilt · poncho(c, c2, muster) wickelrock(c, saum) nackt(haut, rock)
           uniformrock(c, auf, riemen_='kreuz', weste=, revers=) feldmantel(c, kragen=, cape=) · rumpf umhang riemen (stil.py) · halstuch schulterkragen(c, r, y, zacken, saum) perlenkragen guertel schaerpe schuerze fellweste fellumhang
BEINE      beine(hose, stiefel, stulpe, metall) sandalen(haut, schiene, hose) barfuss(haut, hose, reif, schuh, bemalt) pluderhose(c, stiefel) stiefelbeine(hose, stiefel, stulpe, streifen_, gamasche) · reitbeine(hose, stiefel)
RÜSTUNG    kettenhemd(c, y, saum, haube) lamellen(c, schnur) schuppen(c, c2) schienen muskel(c) kuerass(c, rand, tassetten) lederpanzer steppwams leinenpanzer do_ruestung streifen(c, spitze)
           Schulterstücke, in beide= der Arme: schulter(k, s, c) schulterband(k, s, c) sode(k, s) epaulette(k, s, c) schulterfell(k, s, c)
KOPF       kopf(haut, None, bart 'voll' | 'schnurr' | None, haare=) haar(art kurz lang zopf dutt locken kraus kamm schopf glatze, band=)
  Helme    topfhelm eisenhut kettenhaube (stil.py) galea(c, z, busch, quer) spitzhelm nasenhelm huegelhelm morion zischaegge raupenhelm korinther phrygerhelm spitzkappe(c, pelz=, behang=, schweif=) kabuto(horn='gabel'|'mond'|'sonne', maske_=) gladiatorhelm maske
  Hüte     hut (stil.py) schlapphut kegelhut(c, r, h) gat turban(c, c2, feder, juwel, helm) kopftuch schleier pharaonentuch kapuze(c, spitz=) pelzmuetze(haengend=) fellmuetze grenadiermuetze tschako kappi dreispitz zweispitz barett
  Schmuck  federschmuck(C, n, art 'kranz' | 'krone' | 'busch' | 'schleppe') federn([(Farbe, x, y, z, Länge)]) tierkopf('wolf' | 'loewe' | 'baer' | 'jaguar') krone lorbeer eichenlaub reifband(c) buerste busch_; neu bauen mit haube(c, [(Radius, Höhe) …])
SCHILDE    schild(k, p, form, (w, h), farben=muster(art, c, c2, c3), rand, wolb, buckel, zeichen, biegung) · Formen rund oval eck wappen drachen mond zulu acht tartsche
           Muster glatt halb quer viertel balken pfahl streifen querstreifen schraeg kreuz andreas sparren ringe ring sonne rad wirbel zacken mitte flecken geflecht · fertig: zulu_schild flechtschild pelta scutum rundschild wappenschild
           p zu Fuß (-.045, H[1], H[2] + .05), zu Pferd (-.1, H[1], H[2]) mit ry=-1.05
WAFFEN     (k, H) schwert(L, art gerade breit blatt saebel krumm sichel katana hauer degen dolch) zweihaender axt(L, art bart breit tomahawk bardiche hacke, doppel=) keule(L, art kolben stachel stein knauf macuahuitl kanabo hammer kriegsflegel)
           stange(art blatt breit lang widerhaken fluegel partisane nadel naginata glefe guandao sense bardiche dreizack gabel hellebarde, L, tief, quaste=) wurfspeere sarissa speer gladius hasta
           bogen (lang) rueckbogen(c) pfeil armbrust · gewehr(art muskete buechse karabiner jezail lunte repetier donner fernrohr, bajonett=) pistole blasrohr · granate topf fackel flamme pulverfass(k) amphore(k) netz horn trommel
AM MANN    tasche rolle koecher (stil.py) scheide patronengurt pulverhorn tornister spaten wimpel
REITTIERE  pferd(fell, maehne) decke(c, saum, l, zacken) schabracke panzerdecke rossstirn brustgurt(c, zier, quaste) holster satteltaschen sattel · kamel(c, sattel_=) · elefant(c, decke_, stirn=) turm
BANNER     banner(k, H, art quer spitz gerade zungen nobori fahne wimpel rossschweif, w, h, zeichen=lambda k: …, spitze=, c2=) eichenblatt(c, s) als Beispiel für ein Zeichen
HEILER     heilstab(k, H, art licht schlange krumm ast kreuz) korb buch heilertasche   (das grüne Licht LICHT bleibt bei allen Völkern gleich)
ARME       arme(k, haltung, rechts_, links_, beide=, c Ärmel, auf Aufschlag, haut, hand Handschuh, schiene Armband, w Körperbreite) · HALTUNG steht locker haengt gewehr blasrohr bogen armbrust wurf fass reiter zuegel
"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stil import *
import stil as S
q = S.q; GOLD = M_GOLD      # Zierrat glänzt (Farbmarke); Werkzeuge aus stil.py nehmen S.GOLD, darum im Volk: S.GOLD = M_GOLD
ROT, WEISS, EISEN, MESSING, BRONZE, BRONZE2 = 0xa8322d, 0xf0e6cc, 0x8f99a4, M_GOLD, M_BRONZE, tint(M_BRONZE, .5)
LAUF, STROH, ELFEN = 0x6d7680, 0xd9b45c, 0xefe2c2      # Gewehrlauf, Stroh und Bast, Elfenbein und Knochen
GLUT, LICHT = 0xffb04a, 0x8ff0c8      # leuchten mit m='g'; LICHT ist das Heilerlicht, bei allen Völkern gleich
# ====================================================================== Grundlagen
def gitter(k, R, farbe, rund=True, vorn=None, beide=False, innen=.55):
    """Netz aus Punktreihen R mit eigener Farbe je Feld: farbe(Reihe, Spalte) → Farbe (T = Spielerfarbe). rund: Spalten schließen sich. vorn = Richtung der Vorderseite, sonst zeigt außen nach außen"""
    nj, ni = len(R), len(R[0]); V = [tuple(p) for z in R for p in z]; sp = ni if rund else ni - 1; F = [(j * ni + i, j * ni + (i + 1) % ni, (j + 1) * ni + (i + 1) % ni, (j + 1) * ni + i, j, i) for j in range(nj - 1) for i in range(sp)]
    mi = sum((Vector(p) for p in V), Vector()) / len(V); su = 0
    for a, b, c, d, *_ in F: A, B, C = Vector(V[a]), Vector(V[b]), Vector(V[c]); su += (B - A).cross(C - A).dot(Vector(vorn) if vorn else (A + B + C) / 3 - mi)
    for m in 'tv':
        G = [(f[:4] if su > 0 else f[3::-1], farbe(f[4], f[5])) for f in F]; G = [(f, c[1] if isinstance(c, tuple) and len(c) == 2 else 1, c[0] if isinstance(c, tuple) and len(c) == 2 else c) for f, c in G]; G = [g for g in G if (mt(g[2]) == m)]
        if not G: continue
        for hinten in ((0, 1) if beide else (0,)): U = sorted({a for f, *_ in G for a in f}); N = {a: i for i, a in enumerate(U)}; faces(k, [V[a] for a in U], [tuple(N[a] for a in (f[::-1] if hinten else f)) for f, *_ in G], [tint(c, h * (innen if hinten else 1)) for f, h, c in G], m)
def tuch(k, c, f, nu=10, nv=8, farbe=None, innen=.6):
    """Stoffbahn: f(u, v) → Punkt, u und v von 0 bis 1; beidseitig. farbe(u, v) → Farbe für Muster"""
    nu, nv = q(nu, max(2, round(nu * .5))), q(nv, max(2, round(nv * .45))); gitter(k, [[f(i / nu, j / nv) for i in range(nu + 1)] for j in range(nv + 1)], lambda j, i: farbe((i + .5) / nu, (j + .5) / nv) if farbe else (c, 1.05 - .25 * (j + .5) / nv), False, (0, 0, 1), True, innen)
def strang(k, c, P, r=.006, n=6, m=None, up=(0, 0, 1), g=(1., 1.)): rohr(k, c, [(*p, r, r) for p in P], n, 2, m or mt(c), g, up=up)      # Schnur, Borte, Kette
def knopf(k, c, p, r=.008, d=(0, 0, 1)): kugel(k, c, p, r, 7)
def scheibe(k, c, p, r, dick=.01, rx=0., ry=0., c2=None): dreh(k, [c2 or c, c, c], [(r, 0), (r, dick * .6), (r * .7, dick), (0, dick)], 16, mt(c), p, (PI / 2 + rx, ry, 0))      # runde Zierplatte, Blick nach vorn
def im_kopf(k): return k.at((0, .525, 0), 0, 1.1, -.34)      # Kopfmaß: Scheitel y .165, Brauen y .12 z .08, Augen y .097, Ohren x ±.075 y .09, Nacken y .03 z -.06
def sitz(k): return k.at((0, DY, SZ))      # alles darin sitzt auf dem Reittier (Körper, Kopf, Rüstung wie zu Fuß bauen)
def vorn_z(y, d=1.1): a, b, z = rad(y); return b * d + z      # Tiefe der Brust auf Höhe y, zum Auflegen von Knöpfen und Zeichen
# ====================================================================== Kleidung
def hemd(k, c, w=1.06, d=1.08, g=(.72, 1.12), unten=None, hals=True, fold=None):
    """Zweite Haut über dem Rumpf (Wams, Panzer, Weste): w quer, d tief; unten = Höhe, ab der es beginnt"""
    P = [(0, y, z, a * w, b * d) for y, a, b, z in S.RUMPF[:-1] if unten is None or y >= unten]; rohr(k, c, P + ([(0, .518, -.004, .072, .062)] if hals else []), 24, 3, mt(c), g, fold=fold)
def schoss(k, c, y=.17, w=.14, oben=.285, falten=9, tief=.06, saum=None, g=(.66, .98), breit=.018, d=.86):
    """Rock ab Gürtel bis Höhe y (Boden -.05), unten halb so breit wie w·2; falten = Zahl der Falten, 0 = glatt"""
    f = (lambda t, h: 1 + (1 - t) * tief * math.cos(h * falten + .6)) if falten else None; m = .3 * w + .7 * .104
    rohr(k, c, [(0, y, .004, w, w * d), (0, y + (oben - y) * .45, .003, (w + m) / 2, (w + m) / 2 * d), (0, max(y + .01, oben - .03), 0, .106, .091), (0, oben, 0, .1, .086)], 32, 2, mt(c), g, fold=f)
    if saum: rohr(k, saum, [(0, y - .002, .004, w * 1.02 + .002, w * d * 1.02 + .002), (0, y + breit, .004, w * 1.005 - breit * .1 + .002, w * d * 1.005 - breit * .1 + .002)], 32, 1, mt(saum), fold=f and (lambda t, h: 1 + tief * math.cos(h * falten + .6)))
def hemdrock(k, c=T, saum=WEISS, kragen=None, guertel_=None): rumpf(k, c, kragen=kragen, offen=False, saum=saum, guertel=guertel_)      # schlichtes Hemd mit kurzem Rock
waffenrock = hemdrock
def robe(k, c, saum=None, l=.0, c2=None, mitte=None, w=.155, guertel_=None, falten=9):
    """Langes Gewand bis Höhe l; c2 = Oberteil in anderer Farbe, mitte = Streifen vorn (Stola, Schürze)"""
    hemd(k, c2 or c, 1.04, 1.05); schoss(k, c, l, w, .29, falten, .05, saum)
    if mitte: y = lambda t: .47 - (.455 - l) * t; z = lambda t: max(vorn_z(max(.262, y(t)), 1.06) if y(t) > .262 else 0, .09 + (w * .9 - .09) * max(0, (.29 - y(t)) / (.29 - l))) + .009; tuch(k, mitte, lambda u, v: ((u - .5) * (.075 + .03 * v), y(v), z(v) - abs(u - .5) * .018), 2, 7)
    if guertel_: guertel(k, guertel_, None)
def mantelkleid(k, c, c2=GOLD, l=.06, w=.15, weste=None, guertel_=ROT, kragen=True, schraeg=False):
    """Kaftan, Deel, Hanfu, Áo: vorn offen mit Borten c2, darunter weste; schraeg = rechts über links geschlagen"""
    hemd(k, c, 1.05, 1.06); schoss(k, c, l, w, .29, 8, .045, c2); x = .016 if not schraeg else 0
    if weste: tuch(k, weste, lambda u, v: ((u - .5) * .052 * (1 - v * .2), .5 - .22 * v, vorn_z(max(.263, .5 - .22 * v), 1.07) + .005), 2, 4)
    for s in ((1, -1) if not schraeg else (1,)):
        P = [(-.055, .508, .06), (-.03, .48, .088), (.018, .43, .106), (.062, .37, .092), (.082, .3, .06)] if schraeg else [(s * .055, .512, .058), (s * (x + .018), .48, .086), (s * (x + .012), .42, .106), (s * x, .34, .098), (s * x, .29, .097)]; rohr(k, c2, [(*p, .0115, .006) for p in P], 6, 2, mt(c2), up=(0, .3, 1))
    if not schraeg: rohr(k, c2, [(0, .285, .094, .011, .006), (0, (l + .29) / 2, .094 + (w * .9 - .094) * .5, .012, .006), (0, l + .01, w * .9, .013, .006)], 6, 2, mt(c2))
    if kragen: rohr(k, c2, [(0, .505, 0, .078, .068), (0, .532, -.002, .062, .056)], 18, 1, mt(c2), (.9, 1.1))
    if guertel_: schaerpe(k, guertel_)
def kimono(k, c, c2=WEISS, hakama=None, obi=LED2, l=.03):
    """Kimono mit V-Ausschnitt; hakama = Farbe der weiten Faltenhose (sonst langer Rock)"""
    hemd(k, c, 1.06, 1.07); schoss(k, hakama or c, l, .158 if hakama else .135, .3, 7 if hakama else 4, .09 if hakama else .03, None if hakama else c2)
    for s in (-1, 1): rohr(k, c2, [(s * .062, .516, .045, .012, .008), (s * .05, .495, .075, .013, .007), (s * .012, .44, .105, .013, .007), (-s * .03, .385, .104, .013, .006)], 7, 2, mt(c2), up=(0, .3, 1))
    rohr(k, obi, [(0, .268, 0, .105, .092), (0, .274, 0, .111, .098), (0, .312, 0, .111, .098), (0, .318, 0, .106, .092)], 20, 1, mt(obi), (.85, 1.1)); rohr(k, obi, [(-.03, .295, .1, .012, .01), (0, .293, .108, .014, .013), (.03, .297, .1, .012, .01)], 7, 2, mt(obi))
def karorock(k, c=T, c2=0x2f4a34, c3=WEISS, y=.13, w=.145, felltasche=True):
    """Kilt mit eingewebtem Karo; c3 = dünner Überfaden"""
    n, m = q(36, 12), q(6, 3); ring = lambda j, i: (lambda t, h: (math.sin(h) * (.1 + (w - .1) * t ** .8) * (1 + .05 * t * math.cos(h * 9)), .288 - (.288 - y) * t, math.cos(h) * (.086 + (w * .87 - .086) * t ** .8) * (1 + .05 * t * math.cos(h * 9))))(j / m, i / n * TAU)
    gitter(k, [[ring(j, i) for i in range(n)] for j in range(m + 1)], lambda j, i: ((c if (i // q(2, 1) + j) % 2 else c2) if i % q(4, 4) and (j + 1) % 3 else c3 if i % q(4, 4) == 0 and (j + 1) % 3 == 0 else tint(c2, .8), 1.05 - .3 * j / m))
    if felltasche: kugel(k, FELL_HELL, (0, .215, .122), (.032, .034, .014), 12); [strang(k, 0x2a211c, [(x, .2, .134), (x, .165, .139)], .006, 5) for x in (-.014, .014)]; rohr(k, MESSING, [(-.024, .243, .117, .006, .008), (.024, .243, .117, .006, .008)], 6, 1)
def poncho(k, c=T, c2=WEISS, muster=ROT, l=.3, w=.17):
    """Viereckiger Umhang mit Spitze vorn und hinten, quer gestreift"""
    n, m = q(28, 12), q(7, 4)
    def P(j, i): h = i / n * TAU; t = j / m; r = .07 + (w - .07) * math.sin(min(1, t * 1.5) * PI / 2); tief = .5 + .5 * abs(math.cos(h)) ** 1.6; return (math.sin(h) * r * 1.02, .528 - .03 * min(1, t * 3) - l * max(0, t - .18) * tief * 1.15, math.cos(h) * r * .84 - .002)
    gitter(k, [[P(j, i) for i in range(n)] for j in range(m + 1)], lambda j, i: (c if j % 4 in (0, 1) else muster if j % 4 == 2 and i % 2 else c2, 1.05 - .22 * j / m), beide=True)
def wickelrock(k, c, saum=None, y=.1, w=.13, c2=None):
    """Sarong, Dhoti, Lendenrock: vorn überlappend mit langer Falte"""
    schoss(k, c, y, w, .285, 5, .035, saum); rohr(k, c2 or c, [(0, .285, .088, .03, .01), (.008, .2, .112, .036, .012), (.012, y - .015, w * .9, .045, .009)], 9, 2, mt(c2 or c), (1.08, .8)); rohr(k, c2 or c, [(0, .268, 0, .104, .09), (0, .292, 0, .106, .092)], 20, 1, mt(c2 or c))
def nackt(k, haut, rock=None, brust=True):
    """Bloßer Oberkörper (Rumpf in Hautfarbe) mit Brust und Bauch"""
    rohr(k, haut, [(0, y, z, a, b) for y, a, b, z in S.RUMPF], 20, 3, 'v', (.82, 1.05))
    if brust: [kugel(k, tint(haut, 1.04), (s * .046, .435, .066), (.046, .034, .024), 12) for s in (1, -1)]; q(1, 0) and [kugel(k, tint(haut, 1.02), (s * .023, .377 - i * .033, .0775 - i * .003), (.022, .016, .01), 9) for s in (1, -1) for i in range(2)]
    if rock: schoss(k, rock, .17, .135, .285, 7, .05)
def uniformrock(k, c=T, auf=WEISS, knopf_=MESSING, riemen_='kreuz', rc=WEISS, schoesse=True, weste=None, kragen=None, l=.12, w=1., revers=True):
    """Soldatenrock mit Aufschlägen, zwei Knopfreihen und Schößen. riemen_ kreuz | einzel | None, rc = Riemenfarbe, weste = Farbe des offenen Brustteils, revers=False unter einem Brustpanzer"""
    hemd(k, c, 1.03 * w, 1.05); m = mt(c)
    if schoesse: schoss(k, c, l, .146, .29, 6, .05, auf, breit=.012); [rohr(k, auf, [(s * .05, .262, .093, .014, .006), (s * .062, .2, .111, .024, .006), (s * .06, l + .012, .126, .034, .006)], 6, 1, mt(auf)) for s in (1, -1)]      # umgeschlagene Schoßecken
    else: schoss(k, c, .215, .114, .285, 0)
    if weste: tuch(k, weste, lambda u, v: ((u - .5) * (.085 - .025 * v), .495 - .215 * v, vorn_z(max(.263, .495 - .215 * v), 1.06) + .011 - abs(u - .5) * .02), 2, 5)
    for s in ((1, -1) if revers else ()): rohr(k, auf, [(s * .038, .495, .083, .016, .009), (s * .045, .44, .107, .022, .009), (s * .034, .36, .106, .016, .009), (s * .026, .3, .1, .012, .009)], 7, 2, mt(auf), (.9, 1.08)); [kugel(k, knopf_, (s * (.047 - i * .006), .462 - i * .047, vorn_z(.462 - i * .047, 1.06) + .0165), (.0085, .0085, .005), 7) for i in range(q(4, 2))]
    rohr(k, kragen or auf, [(0, .5, 0, .075, .066), (0, .522, 0, .066, .06), (0, .536, .0, .06, .055)], 18, 1, mt(kragen or auf), (.9, 1.1))
    if riemen_: riemen(k, 1, rc, .03, o=.022); riemen_ == 'kreuz' and (riemen(k, -1, rc, .03, o=.025), platte(k, knopf_, [(-.016, -.018), (.016, -.018), (.016, .018), (-.016, .018)], .01, (0, .395, vorn_z(.395) + .024)))
def feldmantel(k, c, l=.04, knopf_=MESSING, kragen=T, guertel_=LED2, cape=None):
    """Langer Soldatenmantel, zweireihig; cape = Farbe eines Schulterkragens"""
    hemd(k, c, 1.07, 1.1); schoss(k, c, l, .156, .29, 5, .035); rohr(k, tint(c, .7), [(0, .285, .094, .004, .004), (0, l + .01, .143, .004, .004)], 4, 1); rohr(k, kragen, [(0, .5, 0, .084, .074), (0, .516, 0, .088, .08), (0, .54, -.004, .068, .064)], 20, 1, mt(kragen), (.85, 1.1))
    [kugel(k, knopf_, (s * (.036 - i * .003), .465 - i * .05, vorn_z(.465 - i * .05, 1.1) + .002), (.009, .009, .005), 7) for i in range(q(4, 2)) for s in (1, -1)]; guertel_ and guertel(k, guertel_)
    if cape: dreh(k, cape, [(.158, .415), (.15, .46), (.11, .505), (.07, .53)], 24, mt(cape), s=(1, 1, .84), g=(.75, 1.08))
def halstuch(k, c=ROT): rohr(k, c, [(0, .494, .002, .093, .078), (0, .508, .002, .098, .084), (0, .528, .002, .083, .074), (0, .545, 0, .062, .056)], 18, 1, mt(c), (.72, 1.1), fold=lambda t, h: 1 + .045 * math.cos(h * 7 + t * 3)); q(1, 0) and kugel(k, c, (.012, .497, .088), (.02, .017, .014), 10, mt(c))
def schulterkragen(k, c=T, r=.16, y=.4, zacken=0, saum=None):
    """Gugelkragen, Federkragen, Perlenkragen: liegt auf den Schultern; zacken = Spitzen am Saum"""
    f = (lambda h, R, yy: (R, yy - (.022 * math.cos(h * zacken) if yy < y + .002 else 0))) if zacken else None; dreh(k, c, [(r, y), (r * .92, y + .05), (r * .68, y + .098), (.066, y + .135)], 30 if zacken else 22, mt(c), s=(1, 1, .84), g=(.72, 1.1), defo=f)
    if saum: dreh(k, saum, [(r * 1.015, y + .002), (r * 1.01, y + .016)], 30 if zacken else 22, mt(saum), s=(1, 1, .84), defo=(lambda h, R, yy: (R, yy - .022 * math.cos(h * zacken))) if zacken else None)
def perlenkragen(k, C=(T, WEISS, ROT, MESSING), r=.13): n = len(C); [rohr(k, c, [(0, .476 + i * .045 / n, .002, r - i * .055 / n, (r - i * .055 / n) * .84), (0, .476 + (i + 1.1) * .045 / n, .002, r - (i + 1) * .055 / n, (r - (i + 1) * .055 / n) * .84)], 26, 1, mt(c)) for i, c in enumerate(C)]
def guertel(k, c=LED2, zier='auto', b=.031):
    """Gürtel mit Beschlägen; zier=None ohne Metall"""
    rohr(k, c, [(0, .258, 0, .104, .091), (0, .263, 0, .11, .097), (0, .258 + b, 0, .11, .097), (0, .263 + b, 0, .104, .091)][q(0, 1):q(4, 3)], 22, 1, mt(c), (.9, 1.1), (FEIN[0],) * 2); zier and [platte(k, GOLD if zier == 'auto' else zier, [(-.014, -.012), (.014, -.012), (.014, .012), (-.014, .012)], .01, (math.sin(a) * .108, .276, math.cos(a) * .096), (0, a, 0)) for a in (q((-1.0, -.5, 0, .5, 1.0), (0,)))]
def schaerpe(k, c=T, ende=True, y=.28):
    """Gewickelte Bauchbinde, Knoten und Enden an der Hüfte"""
    rohr(k, c, [(0, y - .024, 0, .105, .091), (0, y - .016, 0, .113, .1), (0, y + .016, 0, .114, .1), (0, y + .026, 0, .106, .092)], 22, 1, mt(c), (.8, 1.1), fold=lambda t, h: 1 + .02 * math.cos(h * 5 + t * 6))
    if ende: kugel(k, c, (-.088, y, .062), (.02, .018, .016), 9, mt(c)); [rohr(k, c, [(-.09, y - .005, .066, .012, .007), (-.097 - i * .012, y - .07, .086, .018, .006), (-.1 - i * .02, y - .13 + i * .02, .1, .02, .005)], 7, 2, mt(c), (1, .75)) for i in range(q(2, 1))]
def schuerze(k, c, w=.07, h=.11, y=.228, z=.113): platte(k, c, [(-w, -h), (w, -h), (w * .8, h), (-w * .8, h)], .012, (0, y, z), (-.14, 0, 0), m=mt(c))
def fellweste(k, c=FELL_BRAUN, unten=.262, zottig=.06): hemd(k, c, 1.13, 1.16, (.7, 1.15), unten, fold=lambda t, h: 1 + zottig * math.cos(h * 11 + math.sin(t * 9) * 2)); rohr(k, c, [(0, .478, 0, .125, .098), (0, .505, -.002, .115, .092), (0, .535, -.006, .078, .068)], 24, 2, 'v', (.9, 1.2), fold=lambda t, h: 1 + .08 * math.cos(h * 9 + t * 5))
def fellumhang(k, c=FELL_GRAU, l=.34, pranken=True):
    """Tierfell über Schultern und Rücken, auf Wunsch mit Pfoten vor der Brust"""
    umhang(k, c, l, kragen=False, w=.125, off=.014); rohr(k, c, [(.05, .5, .078, .03, .026), (.11, .512, .03, .042, .034), (.1, .527, -.045, .046, .04), (0, .532, -.084, .046, .042), (-.1, .527, -.045, .046, .04), (-.11, .512, .03, .042, .034), (-.05, .5, .078, .03, .026)], 11, 3, 'v', (1, 1), up=(0, 1, 0), fold=lambda t, h: 1 + .13 * math.cos(h * 4 + t * 34))
    if pranken: [rohr(k, c, [(s * .05, .5, .088, .022, .016), (s * .036, .44, .108, .02, .013), (s * .034, .385, .11, .023, .014)], 8, 2) for s in (1, -1)]; kugel(k, GOLD, (0, .495, .1), (.016, .016, .009), 9)
# ---------- Beine (Teile leg0/leg1) ----------
def sandalen(k, haut=HAUT, schiene=None, hose=None):
    """Nackte Beine in Riemensandalen, auf Wunsch kurze Hose oder Beinschiene"""
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * HX, HIP, 0)), k.at((0, 0, 0), 0, (.94, (HIP + UP) / HIP, 1)):
            x = s * .004; rohr(k, haut, [(0, .02, 0, .05, .054), (s * .003, -.05, .006, .05, .052), (x, -.1, .008, .041, .043), (x, -.125, .008, .039, .042), (x, -.165, -.004, .041, .044), (x, -.21, -.002, .031, .034), (x, -.245, .0, .031, .036)][::q(1, 3)], 11, 1, 'v', (.82, 1.03), (FEIN[0],) * 2); hose and rohr(k, hose, [(0, .02, 0, .054, .058), (s * .003, -.06, .006, .055, .057), (x, -.11, .007, .05, .052), (x, -.115, .007, .042, .044)][::q(1, 2)], 14, 2, mt(hose), (.75, 1.), (FEIN[0], True))
            rohr(k, tint(haut, .96), [(x, -.24, -.045, .018, .016), (x, -.236, -.03, .032, .027), (s * .006, -.236, .005, .036, .031), (s * .009, -.245, .05, .04, .022), (s * .011, -.25, .084, .034, .015), (s * .011, -.253, .098, .014, .008)] if FEIN[0] else [(x, -.24, -.042, .027, .022), (s * .009, -.242, .04, .04, .027), (s * .011, -.252, .097, .02, .01)], 10, 1, up=(0, 1, 0)); platte(k, LED2, [(-.04, -.052), (.042, -.052), (.052, .05), (.038, .1), (-.024, .1), (-.038, .05)] if FEIN[0] else [(-.04, -.052), (.042, -.052), (.044, .1), (-.03, .1)], .016, (s * .006, -.262, 0), (PI / 2, 0, 0))
            for z, a, b in q(((-.022, .036, .031), (.018, .039, .031), (.052, .042, .0235)), ((.025, .041, .032),)): rohr(k, LED, [(s * .007, -.241 if z < .04 else -.246, z - .009, a, b), (s * .008, -.241 if z < .04 else -.246, z + .009, a + .001, b - .001)], 8, 1, up=(0, 1, 0))
            if schiene: rohr(k, schiene, [(x, -.235, .004, .036, .042), (x, -.23, .004, .04, .046), (x, -.165, .0, .0475, .051), (x, -.12, .008, .046, .05), (x, -.108, .008, .041, .045)][q(0, 1)::q(1, 3)], 14, 2, 'v', (.8, 1.15)); q(1, 0) and kugel(k, tint(schiene, 1.12), (x, -.105, .042), (.03, .03, .02), 12)
            else: [rohr(k, LED, [(x, y - .006, .0, r, r + .004), (x, y + .006, .0, r, r + .004)], 8, 1) for y, r in q(((-.222, .0345), (-.198, .0375), (-.174, .0435)), ())]
def barfuss(k, haut, hose=None, reif=None, schuh=None, bemalt=None):
    """Nackte Beine und Füße; hose = knielange Hose, reif = Fußreif, schuh = flacher Schuh (Mokassin, Bundschuh), bemalt = Farbe für Streifen"""
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * HX, HIP, 0)), k.at((0, 0, 0), 0, (.94, (HIP + UP) / HIP, 1)):
            x = s * .004; rohr(k, haut, [(0, .02, 0, .05, .054), (s * .003, -.05, .006, .05, .052), (x, -.1, .008, .041, .043), (x, -.125, .008, .039, .042), (x, -.165, -.004, .041, .044), (x, -.21, -.002, .031, .034), (x, -.245, .0, .031, .036)], 14, 2, 'v', (.85, 1.03)); c = schuh or tint(haut, .97); rohr(k, c, [(x, -.25, -.048, .02, .016), (x, -.243, -.03, .035, .028), (s * .006, -.242, .01, .037, .03), (s * .01, -.252, .055, .042, .019), (s * .012, -.256, .088, .036, .013), (s * .012, -.258, .1, .016, .007)], 12, 2, mt(c), up=(0, 1, 0))
            hose and rohr(k, hose, [(0, .02, 0, .054, .058), (s * .003, -.06, .006, .057, .059), (x, -.12, .007, .054, .056), (x, -.127, .007, .044, .046)], 14, 2, mt(hose), (.75, 1.)); reif and rohr(k, reif, [(x, -.222, 0, .037, .041), (x, -.206, 0, .037, .041)], 12, 1, mt(reif)); bemalt and [rohr(k, bemalt, [(x, y, 0, r, r + .003), (x, y + .01, 0, r, r + .003)], 12, 1, mt(bemalt)) for y, r in ((-.17, .043), (-.19, .0395))]
def pluderhose(k, c, stiefel=LED2, spitz=True, weite=1.):
    """Weite Hose, am Knöchel gebunden; spitz = hochgezogene Schuhspitze"""
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * HX, HIP, 0)), k.at((0, 0, 0), 0, (.94, (HIP + UP) / HIP, 1)):
            x = s * .006; rohr(k, c, [(0, .025, 0, .052, .056), (x, -.05, .006, .06 * weite, .064 * weite), (x, -.13, .008, .066 * weite, .07 * weite), (x, -.185, .004, .05 * weite, .054 * weite), (x, -.205, 0, .034, .038)], 18, 2, mt(c), (.72, 1.05), fold=lambda t, h: 1 + .05 * math.sin(t * PI) * math.cos(h * 7))
            rohr(k, stiefel, [(x, -.195, 0, .036, .04), (x, -.235, .002, .037, .042), (x, -.25, .004, .038, .044)], 12, 1, mt(stiefel), (1.1, .9)); rohr(k, stiefel, [(x, -.243, -.046, .02, .016), (x, -.24, -.03, .036, .029), (x, -.242, .01, .038, .032), (x, -.25, .055, .04, .022), (x, -.25, .09, .026, .014)] + ([(x, -.225, .115, .009, .009)] if spitz else [(x, -.254, .1, .012, .008)]), 12, 2, mt(stiefel), up=(0, 1, 0)); q(1, 0) and platte(k, LED2, [(-.036, -.048), (.038, -.048), (.044, .05), (.026, .095), (-.026, .095), (-.036, .05)], .012, (x, -.264, 0), (PI / 2, 0, 0))
def stiefelbeine(k, hose, stiefel=SCHWARZ, stulpe=None, streifen_=None, gamasche=None):
    """Enge Hose in hohen Stiefeln (stulpe = umgeschlagener Rand) oder weiße gamasche mit Knöpfen; streifen_ = Biese an der Hose"""
    beine(k, hose, gamasche or stiefel, gamasche or stulpe or stiefel)
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * HX, HIP, 0)), k.at((0, 0, 0), 0, (.94, (HIP + UP) / HIP, 1)):
            if streifen_: rohr(k, streifen_, [(s * .049, .0, 0, .005, .012), (s * .0535, -.05, .006, .005, .012), (s * .046, -.11, .007, .005, .011)], 5, 1, mt(streifen_))
            if gamasche: q(gamasche != stiefel, gamasche == WEISS) and rohr(k, stiefel, [(s * .005, -.243, -.052, .021, .016), (s * .005, -.24, -.034, .0375, .03), (s * .006, -.24, .005, .042, .032), (s * .009, -.246, .05, .0455, .026), (s * .011, -.253, .086, .037, .018), (s * .011, -.256, .101, .016, .009)][::q(1, 2)], 12, 2, up=(0, 1, 0)); q(1, 0) and [kugel(k, 0x2a211c, (s * .047, -.14 - j * .022, .018), .0055, 5) for j in range(4)]
# ====================================================================== Rüstung
def reif(k, c, y0, y1, w=1.06, d=1.1, aus=.006, n=24, m='v', fold=None, g=(.72, 1.16)):
    """Ring um den Rumpf, unten etwas weiter als oben: liegt wie eine Schiene über dem nächsten"""
    P = []
    for t in (0, .12, .55, 1): y = y0 + (y1 - y0) * t; a, b, z = rad(y); o = aus * (1 - t); P.append((0, y, z, a * w + o - (.005 if t == 0 else 0), b * d + o - (.005 if t == 0 else 0)))
    rohr(k, c, P, n, 1, m, g, fold=fold)
def schienen(k, c=STAHL):
    """Schienenpanzer: fünf Reifen, Brustplatten, Messingschnallen"""
    [reif(k, c if i % 2 else tint(c, 1.08), .292 + i * .034, .333 + i * .034, 1.05 + .01 * (i > 2)) for i in range(5)]
    rohr(k, tint(c, 1.1), [(0, .452, 0, .131, .096), (0, .458, 0, .135, .1), (0, .487, -.002, .117, .088), (0, .508, -.004, .088, .07), (0, .516, -.004, .078, .064)], 24, 2, 'v', (.8, 1.18))
    if q(1, 0): [platte(k, GOLD, [(-.012, -.008), (.012, -.008), (.012, .008), (-.012, .008)], .008, (0, .312 + i * .034, rad(.312 + i * .034)[1] * 1.1 + .006)) for i in range(5)]; [kugel(k, GOLD, (s * .05, .472, .091), (.01, .01, .006), 8) for s in (1, -1)]
def schuppen(k, c, c2, y0=.27, y1=.5, n=5, w=1.05, zahn=16):
    """Schuppenhemd: Reihen mit gezacktem Saum"""
    h = (y1 - y0) / n; [reif(k, c if i % 2 else c2, y0 + i * h, y0 + (i + 1.35) * h if i < n - 1 else y1, w, 1.09, .008, 32, fold=lambda t, a, i=i: 1 + (1 - t) * .03 * math.cos(a * zahn + PI * (i % 2)), g=(.66, 1.14)) for i in range(n)]
def muskel(k, c=BRONZE):
    """Muskelpanzer aus Bronze mit Brust, Bauch und Medaillon"""
    rohr(k, c, [(0, y, z, a * 1.07, b * 1.1) for y, a, b, z in S.RUMPF[:-1]] + [(0, .516, -.004, .075, .064)], 24, 3, 'v', (.72, 1.16)); q(1, 0) and rohr(k, GOLD, [(0, .265, 0, .099, .087), (0, .272, 0, .104, .092), (0, .284, 0, .103, .09)], 24, 1)
    for s in (1, -1): kugel(k, tint(c, 1.08), (s * .047, .437, .073), (.049, .04, .03), q(14, 5)); q(1, 0) and [kugel(k, tint(c, 1.02), (s * .024, .382 - i * .034, .0845 - i * .004), (.023, .017, .013), 10) for i in range(2)]
    dreh(k, GOLD, [(.024, 0), (.024, .008), (.012, .014), (0, .015)], 14, p=(0, .468, .088), r=(PI / 2 - .3, 0, 0))
def streifen(k, c=LED, spitze=GOLD, n=13, y=.226, l=.05, w=1.):
    """Lederstreifen mit Beschlag über dem Rock"""
    n = q(n, 12)
    if not FEIN[0]: gitter(k, [[(math.sin(i / n * TAU) * a * w, yy, math.cos(i / n * TAU) * a * .87 * w + .002) for i in range(n)] for yy, a in ((y + l, .108), (y - l + .02, .131), (y - l, .134))], lambda j, i: spitze if j else tint(c, 1.05 if i % 2 else .8)); return
    for i in range(n):
        a = i / n * TAU; b = .0215 * 15 / n
        with k.at((math.sin(a) * .121 * w, y, math.cos(a) * .105 * w + .002), a, 1, -.24): gitter(k, [[(x * b * f, yy, .007 - abs(x) * .007 + o) for x in (-1, 0, 1)] for yy, f, o in ((l, .86, 0), (-l + .024, .97, 0), (-l + .0235, 1.04, .004), (-l, 1.04, .004))], lambda j, i_: (spitze, 1.) if j else (c, .82 + .2 * (i % 2)), False, (0, 0, 1), True, .6)
def schulterband(k, s, c=STAHL, rand=GOLD):
    """Drei überlappende Schienen über der Schulter"""
    with k.at((s * .006, .012, 0), 0, 1, 0, -s * .46):
        if not FEIN[0]: dreh(k, [tint(c, .75), c, tint(c, .8), tint(c, 1.1)], [(.08, -.04), (.076, .0), (.056, .034), (0, .056)], 18, s=(1, 1, 1.07)); return
        for P, cc in ((((.072, -.044), (.079, -.04), (.079, -.018), (.07, -.01)), tint(c, .92)), (((.072, -.02), (.0785, -.015), (.075, .006), (.064, .014)), tint(c, 1.02)), (((.066, .006), (.072, .011), (.06, .034), (.034, .05), (0, .056)), tint(c, 1.1))): dreh(k, cc, P, 15, s=(1, 1, 1.07), g=(.85, 1.15))
        q(1, 0) and [kugel(k, rand, (math.sin(a) * .078, -.029, math.cos(a) * .083), .0055, 6) for a in [i / 8 * TAU for i in range(8)]]
def kettenhemd(k, c=KETTE, y=.2, saum=None, haube=False):
    """Kettenhemd bis Höhe y; haube = mit Kettenhaube"""
    schoss(k, c, y, .126, .285, 12, .05, saum, (.6, .95)); hemd(k, c, 1.06, 1.08); haube and kettenhaube(k)
def lamellen(k, c=STAHL2, schnur=T, n=6, y0=.262, y1=.5, schurz=True):
    """Lamellenpanzer: Plättchenreihen, dazwischen Schnur; schurz = drei Lappen über dem Rock"""
    h = (y1 - y0) / n; m = q(22, 9)
    for i in range(n):
        R = []
        for t, o in ((0, .010), (1.25 if i < n - 1 else 1, .002)): y = min(y1, y0 + (i + t) * h); a, b, z = rad(y); R.append([(math.sin(j / m * TAU) * (a * 1.06 + o), y, z + math.cos(j / m * TAU) * (b * 1.09 + o)) for j in range(m)])
        gitter(k, R, lambda r, j, i=i: (c, .84 + .2 * ((i + j) % 2) + .03 * i))
        if schnur and i % 2 and q(1, 0): a, b, z = rad(y0 + i * h); rohr(k, schnur, [(0, y0 + i * h + .003, z, a * 1.06 + .0125, b * 1.09 + .0125), (0, y0 + i * h + .011, z, a * 1.06 + .0115, b * 1.09 + .0115)], 22, 1, mt(schnur))
    hemd(k, c, 1.05, 1.06, unten=.47)
    if schurz:
        for a, w in ((0, .5), (2.1, .55), (-2.1, .55)):
            R = [[(math.sin(a + (u - .5) * 2 * w) * (.112 + .03 * v), .282 - .125 * v, math.cos(a + (u - .5) * 2 * w) * (.098 + .028 * v)) for u in [i / 6 for i in range(7)]] for v in (0, .33, .34, .66, .67, 1)]; gitter(k, R, lambda j, i: (schnur or c, .9) if j % 2 and j < 5 else (c, .84 + .2 * ((i + j) % 2)), False, (math.sin(a), 0, math.cos(a)), True)
def kuerass(k, c=STAHL, rand=None, tassetten=True, grat=True):
    """Blanker Brustpanzer mit Grat und Rand (Ritter, Pikenier, Kürassier)"""
    rand = rand or GOLD; rohr(k, c, [(0, .27, .001, .1, .09), (0, .3, .002, .102, .092), (0, .36, .01, .116, .105), (0, .42, .01, .132, .114), (0, .462, .003, .134, .101), (0, .492, -.002, .11, .082), (0, .508, -.003, .086, .07)], 24, 3, mt(c), (.72, 1.2)); rohr(k, rand, [(0, .264, 0, .103, .092), (0, .27, 0, .107, .096), (0, .283, 0, .106, .095)], 24, 1); rohr(k, rand, [(0, .5, -.003, .084, .07), (0, .512, -.003, .078, .066)], 20, 1)
    grat and rohr(k, tint(c, 1.15), [(0, .285, .094, .004, .003), (0, .36, .115, .005, .004), (0, .42, .121, .005, .004), (0, .47, .096, .004, .003)], 6, 2)
    if tassetten: [platte(k, tint(c, 1.02 - .06 * j), [(-.046, -.03), (.046, -.03), (.042, .03), (-.042, .03)], .014, (s * (.056 + .006 * j), .245 - .042 * j, .1 + .009 * j), (-.2, s * .45, 0), wolb=.006) for s in (1, -1) for j in range(2)]
def lederpanzer(k, c=LED, naht=LED2, nieten=True):
    """Hartes Leder mit Querbändern und Nieten"""
    hemd(k, c, 1.09, 1.12); [reif(k, tint(c, .7), y, y + .014, 1.105, 1.14, .001) for y in q((.33, .385, .44), ())]; nieten and q(1, 0) and [kugel(k, GOLD, (math.sin(a) * rad(y)[0] * 1.11, y + .007, math.cos(a) * rad(y)[1] * 1.15 + rad(y)[2]), .006, 5) for y in (.33, .44) for a in (-1, -.5, 0, .5, 1)]
def steppwams(k, c=STEPP, saum=LED3, l=.17, vertikal=True):
    """Gepolsterter Rock, senkrecht gesteppt"""
    f = lambda t, h: 1 + .022 * abs(math.cos(h * 9)) ** .5; hemd(k, c, 1.07, 1.1, fold=f); schoss(k, c, l, .138, .29, 9, .05, saum)
def leinenpanzer(k, c=WEISS, rand=T, stern_=None, streifen_=True):
    """Linothorax: glatter Leinenpanzer mit Schulterklappen und Streifen über dem Rock"""
    rohr(k, c, [(0, .268, 0, .104, .092), (0, .33, .002, .108, .094), (0, .42, .005, .124, .1), (0, .465, .0, .126, .09), (0, .5, -.004, .098, .072)], 22, 2, mt(c), (.78, 1.1)); [rohr(k, rand, [(0, y, z, a, b), (0, y + .018, z, a, b)], 22, 1, mt(rand)) for y, z, a, b in ((.272, 0, .108, .0955), (.35, .003, .114, .0985))]
    for s in (1, -1): rohr(k, c, [(s * .078, .5, -.05, .028, .012), (s * .08, .522, .0, .03, .012), (s * .07, .495, .065, .028, .012), (s * .052, .44, .104, .024, .01)], 8, 3, mt(c), up=(1, 0, 0)); kugel(k, GOLD, (s * .052, .446, .112), (.011, .011, .006), 8)
    if stern_: platte(k, stern_, stern(.036)[::-1], .009, (0, .395, .107), (-.06, 0, 0), wolb=.004)
    streifen_ and streifen(k, c if c != T else WEISS, rand, l=.045)
def do_ruestung(k, c=0x2c2a33, schnur=T, rand=None):
    """Samurai-Panzer: waagrechte Bahnen, Brustplatte, Schurz aus vier Lappen (Kusazuri)"""
    rand = rand or GOLD; hemd(k, c, 1.05, 1.07); [(reif(k, c, .268 + i * .038, .304 + i * .038, 1.07, 1.1, .005), reif(k, schnur, .296 + i * .038, .307 + i * .038, 1.085, 1.115, .002, m=mt(schnur))) for i in range(4)]; platte(k, c, [(-.07, -.035), (.07, -.035), (.08, .03), (-.08, .03)], .014, (0, .457, .083), (-.25, 0, 0), wolb=.006); rohr(k, rand, [(-.078, .488, .077, .006, .006), (.078, .488, .077, .006, .006)], 6, 1)
    for a in (-.62, .62, 2.2, -2.2, 0 + PI):
        for j in range(3): r = .118 + .012 * j; platte(k, schnur if j == 1 else c, [(-.046, -.025), (.046, -.025), (.042, .025), (-.042, .025)], .012, (math.sin(a) * r, .245 - .043 * j, math.cos(a) * r * .88), (-.18, a, 0), m=mt(schnur if j == 1 else c))
def sode(k, s, c=0x2c2a33, schnur=T):
    """Große rechteckige Schulterplatte der Samurai (im Arm-Teil aufrufen)"""
    with k.at((s * .05, -.02, 0), 0, 1, 0, s * .16): [platte(k, schnur if j % 2 else c, [(-.056, -.02), (.056, -.02), (.054, .021), (-.054, .021)], .012, (s * .004 * j, .035 - j * .036, 0), (0, s * PI / 2, 0), m=mt(schnur if j % 2 else c)) for j in range(4)]
def epaulette(k, s, c=MESSING, fransen=True):
    """Achselstück mit Fransen (im Arm-Teil aufrufen)"""
    with k.at((s * .004, .03, 0), 0, 1, 0, -s * .3): dreh(k, c, [(.056, 0), (.058, .012), (.045, .024), (0, .028)], 16, mt(c)); fransen and [rohr(k, c, [(math.sin(a) * .054, .004, math.cos(a) * .054, .009, .006), (math.sin(a) * .063, -.034, math.cos(a) * .063, .008, .006)], 5, 1, mt(c), (1.1, .8)) for a in [s * (.15 + i / 6 * (PI - .3)) for i in range(7)] if FEIN[0]]; fransen and not FEIN[0] and dreh(k, tint(c, .85), [(.066, -.03), (.056, .002)], 12, mt(c))
def schulterfell(k, s, c=FELL_BRAUN): kugel(k, c, (s * .004, .014, 0), (.068, .05, .072), 14); rohr(k, c, [(s * .01, .03, 0, .05, .055), (s * .016, -.01, 0, .071, .075), (s * .02, -.05, 0, .062, .066)], 16, 2, 'v', (1.1, .75), fold=lambda t, h: 1 + .1 * t * math.cos(h * 7))
# ====================================================================== Köpfe: alles im Kopfmaß, sitzt auf kopf(k, haut, None, bart, haare=False)
def haube(k, c, P, tief=.05, ab=.15, n=26, s=(1, 1, 1.03), g=(.8, 1.16), defo=None):
    """Kopfbedeckung als Drehkörper aus (Radius, Höhe); hinten zieht sie um tief bis in den Nacken. c = Farbe oder Liste je Ring"""
    f = lambda h, R, y: (R, y - tief * max(0, -math.cos(h)) ** 1.6 * max(0, min(1, (ab - y) / .04))); c0 = c[0] if isinstance(c, list) else c; dreh(k, c, P, n, mt(c0), s=s, g=g, defo=(lambda h, R, y: f(h, *defo(h, R, y))) if defo else f)
def reifband(k, c, y=.116, r=.086, b=.014, hinten=0.): dreh(k, c, [(r, y), (r + .005, y + .002), (r + .005, y + b - .002), (r, y + b)], 24, mt(c), s=(1, 1, 1.03), defo=lambda h, R, yy: (R, yy - hinten * max(0, -math.cos(h))))      # Band, Stirnreif, Borte
def nackenschutz(k, c, l=.14, a=.5, n=12, ab=.11, weit=.014, m=None, r=.085):
    """Tuch, Ketten- oder Lamellenbehang vom Helmrand, a = Öffnung vorn (× PI)"""
    nn, z = q(n, 7), q(4, 2); R = [[(math.sin(w) * (r + weit * 3 * j / z), ab - l * j / z, math.cos(w) * (r + weit * 3 * j / z)) for w in [PI * a + PI * (2 - 2 * a) * i / nn for i in range(nn + 1)]] for j in range(z + 1)]; gitter(k, R, lambda j, i: (c, 1.05 - .1 * j + .06 * ((i + j) % 2)), False, (0, .2, -1), True)
def wangen(k, c, z=None):
    for s in (1, -1): platte(k, c, [(-.027, .047), (.022, .047), (.026, .0), (.013, -.044), (-.01, -.05), (-.026, -.012)], .012, (s * .0755, .05, .024), (0, s * 1.18, 0), wolb=.005, m=mt(c)); z and kugel(k, z, (s * .091, .098, .006), (.006, .012, .012), 8)
def buerste(k, c=T, quer=False, y=.118, r=.137, hoch=.042, a0=1.02, a1=-1.55):
    """Helmbusch: dichte Bürste auf einer Messingschiene, längs oder quer"""
    if quer: a0, a1 = 1.45, -1.45
    with k.at((0, y, -.006), PI / 2 if quer else 0):
        W = lambda n, R, e: [(0, math.cos(a) * R, math.sin(a) * R * 1.02, *e(i / n)) for i, a in enumerate([a0 + (a1 - a0) * i / n for i in range(n + 1)])]
        q(1, 0) and rohr(k, GOLD, W(8, r - hoch * .96, lambda t: (.007, .014)), 8, 2, up=(1, 0, 0)); rohr(k, c, W(q(8, 6), r, lambda t: (hoch * (.72 + .28 * math.sin(PI * min(1, t * 1.15 + .12))), .024)), 10, q(4, 1), mt(c), (1.02, .82), up=(1, 0, 0), fold=lambda t, h: 1 + .05 * math.cos(t * 95) * max(0, abs(math.cos(h))))
def galea(k, c=STAHL, z=GOLD, busch=None, quer=False, federn=False):
    """Legionshelm: Kalotte bis in den Nacken, Stirnbügel, Wangenklappen, breiter Nackenschirm"""
    with im_kopf(k):
        tief = lambda h, R, y: (R, y - .062 * max(0, -math.cos(h)) ** 1.6 * max(0, 1 - (y - .1) / .05)); dreh(k, [tint(c, .8), tint(c, 1.15), c, c, c, c, c], [(.083, .104), (.0885, .106), (.0895, .114), (.0885, .13), (.079, .158), (.056, .181), (.026, .192), (0, .194)], 28, g=(.8, 1.18), s=(1, 1, 1.03), defo=tief)
        rohr(k, z, [(-.088, .104, .012, .006, .009), (-.07, .118, .06, .007, .012), (-.036, .126, .09, .007, .0135), (0, .129, .098, .007, .0145), (.036, .126, .09, .007, .0135), (.07, .118, .06, .007, .012), (.088, .104, .012, .006, .009)][::q(1, 3)], 8, 3, up=(0, 1, 0))
        n = q(10, 5); V = []                                                                                                # Nackenschirm
        for R, y in ((.085, .052), (.108, .036), (.128, .026), (.128, .02), (.084, .044))[::q(1, 2)]: V += [(math.sin(a) * R, y + .012 * math.cos(a * 2) * (R > .1), math.cos(a) * R) for a in [PI * .6 + PI * .8 * i / n for i in range(n + 1)]]
        F = [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(q(4, 2)) for i in range(n)]; C = [rgb(tint(c, (1.0, 1.15, 1.2, .55)[j])) for j in range(q(4, 2)) for i in range(n)]; faces(k, V, F, C); faces(k, V, [f[::-1] for f in F], C)
        for s in (1, -1): platte(k, tint(c, 1.06), [(-.027, .047), (.022, .047), (.026, .0), (.013, -.044), (-.01, -.05), (-.026, -.012)][::1], .012, (s * .0755, .05, .024), (.0, s * 1.18, s * .0), wolb=.005); q(1, 0) and kugel(k, z, (s * .091, .098, .006), (.006, .012, .012), 8)
        if busch is not None: buerste(k, busch, quer)
        else: dreh(k, z, [(.014, .19), (.01, .2), (.014, .208), (0, .218)], 10)
        if federn: [rohr(k, T, [(s * .07, .145, 0, .005, .005), (s * .088, .2, -.01, .017, .006), (s * .096, .262, -.03, .018, .006), (s * .09, .3, -.055, .004, .003)], 8, 3, 't', (.75, 1.1)) for s in (1, -1)]; rohr(k, T, [(0, .2, 0, .012, .012), (0, .25, -.012, .018, .02), (0, .26, -.055, .024, .026), (0, .2, -.11, .025, .024), (0, .11, -.135, .006, .006)], 10, 3, 't', (1.05, .75), fold=lambda t, h: 1 + .1 * math.cos(h * 5 + t * 8))
def spitzhelm(k, c=STAHL, z=GOLD, busch=False):
    """Spitzhelm der Bogenschützen aus dem Osten, mit Nackentuch"""
    with im_kopf(k):
        dreh(k, [z, z, c, c, c, c, z, z], [(.082, .1), (.0915, .102), (.0915, .118), (.0865, .124), (.074, .16), (.044, .205), (.014, .24), (.012, .252), (0, .268)], 24, g=(.82, 1.16), s=(1, 1, 1.03)); n = q(14, 7); V = []
        for j in range(4): V += [(math.sin(a) * (.084 + .012 * j + .004 * math.cos(i * 2.2) * j), .11 - .047 * j, math.cos(a) * (.084 + .014 * j)) for i, a in enumerate([PI * .5 + PI * i / n for i in range(n + 1)])]
        F = [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(3) for i in range(n)]; C = [tuple(x * (1 - .14 * j) for x in rgb(T)) for j in range(3) for i in range(n)]; faces(k, V, F, C, 't'); faces(k, V, [f[::-1] for f in F], C, 't')
        if busch: rohr(k, T, [(0, .255, 0, .006, .006), (0, .295, -.012, .017, .019), (0, .28, -.055, .021, .021), (0, .225, -.085, .005, .005)], 10, 3, 't', (.8, 1.08), fold=lambda t, h: 1 + .1 * math.cos(h * 5 + t * 8))
def gladiatorhelm(k, c=BRONZE, feder=(T, WEISS)):
    """Geschlossener Helm mit breiter Krempe, Gittervisier und hohem Federkamm"""
    with im_kopf(k):
        haube(k, c, [(.088, .1), (.091, .12), (.084, .15), (.06, .182), (0, .197)], .07); dreh(k, [tint(c, .6), c, tint(c, 1.15), c], [(.08, .122), (.128, .118), (.13, .124), (.086, .134)], 26, defo=lambda h, R, y: (R, y + max(0, R - .088) * (.35 * math.cos(h) - .25 * abs(math.sin(h)))))
        with wichtig(k): rohr(k, tint(c, .9), [(0, -.01, .012, .05, .056), (0, .03, .016, .074, .08), (0, .08, .016, .086, .085), (0, .125, .008, .085, .084)], 20, 2, 'v', (.8, 1.1)); [platte(k, 0x1a1412, [(-.022, -.02), (.022, -.02), (.024, .018), (-.024, .018)], .012, (s * .038, .088, .091), (0, s * .45, 0)) for s in (1, -1)]
        q(1, 0) and [strang(k, tint(c, 1.2), [(s * x, .068, .104 - x * .34), (s * x, .108, .104 - x * .34)], .0035, 4) for s in (1, -1) for x in (.022, .034, .046, .058)]; rohr(k, tint(c, 1.15), [(0, .0, .07, .006, .008), (0, .06, .102, .007, .009), (0, .13, .1, .007, .009)], 6, 2, up=(1, 0, 0)); rohr(k, tint(c, 1.1), [(0, .15, .075, .008, .014), (0, .205, .035, .009, .024), (0, .2, -.045, .009, .022), (0, .14, -.088, .007, .012)], 7, 3, up=(1, 0, 0))
        n = q(9, 5)
        for i in range(n): a = .75 - 2.0 * i / (n - 1); cc = feder[i % len(feder)]; u = (0, math.cos(a), math.sin(a)); o = lambda r: (0, .11 + u[1] * r, -.005 + u[2] * r); rohr(k, cc, [(*o(.095), .006, .008), (*o(.135), .009, .019), (*o(.17), .008, .017), (*o(.188), .003, .004)], 7, 2, mt(cc), (.75, 1.15), up=(1, 0, 0))
def manica(k, s, E, H, c=BRONZE):
    """Geschiente Armwicklung des Gladiators: nach arm() im Arm-Teil aufrufen"""
    E, H = Vector(E), Vector(H); n = q(4, 2)
    for a, b, r in ((Vector((s * .004, -.01, 0)), E, .047), (E, H, .04)): [rohr(k, tint(c, 1.1 if i % 2 else .9), [(*a.lerp(b, (i + .05) / (n + .4)), r * (1.1 - .06 * i), r * (1.1 - .06 * i)), (*a.lerp(b, (i + 1.05) / (n + .4)), r * (1.02 - .06 * i), r * (1.02 - .06 * i))], 10, 1) for i in range(n)]
def maske(k):
    """Gesichtsmaske des Kataphrakten: ruhiges Gesicht aus vergoldeter Bronze"""
    with im_kopf(k), wichtig(k): rohr(k, GOLD, [(0, .004, .03, .036, .038), (0, .03, .026, .062, .062), (0, .07, .022, .073, .071), (0, .112, .014, .077, .077)], 18, 2, 'v', (.8, 1.1)); rohr(k, tint(GOLD, 1.15), [(0, .1, .089, .006, .006), (0, .075, .1, .01, .009), (0, .066, .092, .009, .006)], 8, 2); [platte(k, 0x1a100a, [(-.0135, 0), (0, -.006), (.0135, 0), (0, .006)], .008, (s * .029, .094, .0905), (0, s * .32, 0)) for s in (1, -1)]; platte(k, 0x1a100a, [(-.016, 0), (0, -.005), (.016, 0), (0, .004)], .008, (0, .046, .0925))
def nasenhelm(k, c=STAHL, z=None, nase=True, kettenkragen=True, spitz=.2):
    """Normanne, Rus, Wikinger: kegeliger Helm mit Naseneisen und Spangen"""
    z = z or GOLD
    with im_kopf(k):
        haube(k, [z, c, c, c, c], [(.0885, .108), (.0905, .124), (.083, .15), (.052, .185), (.016, spitz + .01), (0, spitz + .018)], .03); rohr(k, z, [(0, .125, .093, .007, .005), (0, .16, .078, .007, .005), (0, .195, .048, .006, .005), (0, spitz + .012, .006, .005, .004)], 6, 2, up=(1, 0, 0)); nase and platte(k, z, [(-.008, -.03), (.008, -.03), (.011, .026), (-.011, .026)], .009, (0, .102, .099), (-.06, 0, 0)); kettenkragen and nackenschutz(k, KETTE, .14, .42)
def huegelhelm(k, c=STAHL, z=None, flosse=T):
    """Wikinger-Brillenhelm mit Brauenbogen"""
    with im_kopf(k): haube(k, c, [(.086, .104), (.0905, .112), (.086, .14), (.066, .172), (.03, .19), (0, .194)], .05); z = z or GOLD; [rohr(k, z, [(0, .104, .1, .006, .007), (s * .03, .128, .096, .006, .008), (s * .06, .116, .074, .006, .007), (s * .07, .09, .06, .005, .006)], 7, 2, up=(0, 1, 0)) for s in (1, -1)]; rohr(k, z, [(0, .125, .09, .007, .009), (0, .17, .066, .007, .009), (0, .197, .0, .007, .009), (0, .17, -.066, .007, .009), (0, .12, -.092, .006, .007)], 7, 2, up=(1, 0, 0)); nackenschutz(k, KETTE, .12, .5)
def morion(k, c=STAHL, rand=None, feder=T):
    """Morion: hoher Kamm, Krempe vorn und hinten hochgezogen (Konquistador, Pikenier)"""
    with im_kopf(k):
        K = lambda h, R, y: (R * (1 - max(0, R - .088) * 3 * abs(math.sin(h)) ** 2 * 0), y + max(0, R - .088) * (1.25 * math.cos(h) ** 2 - .55 * math.sin(h) ** 2)); dreh(k, [tint(c, .55), rand or GOLD, tint(c, 1.1), c, c, c, c], [(.08, .108), (.134, .1), (.136, .105), (.09, .118), (.086, .145), (.064, .182), (.03, .2), (0, .204)], 28, s=(1, 1, 1.04), g=(.82, 1.15), defo=K)
        rohr(k, tint(c, 1.1), [(0, .13, .088, .006, .006), (0, .185, .075, .007, .022), (0, .222, .03, .007, .028), (0, .226, -.02, .007, .028), (0, .18, -.075, .007, .02), (0, .13, -.09, .006, .006)], 7, 3, up=(1, 0, 0)); feder and federn(k, [(feder, -.07, .13, -.05, 1.)])
def zischaegge(k, c=STAHL, z=None, kamm=None):
    """Helm der Reiter des 17. Jahrhunderts: geripptes Dach, Augenschirm, Naseneisen, Nackenschienen"""
    z = z or GOLD
    with im_kopf(k): haube(k, c, [(.086, .11), (.0905, .12), (.083, .15), (.058, .182), (.02, .197), (0, .2)], .02, n=24, defo=lambda h, R, y: (R * (1 + .025 * math.cos(h * 8)), y)); schirm(k, c, .128, .036); [nackenschutz(k, tint(c, 1 - .08 * i), .05, .6, ab=.1 - i * .032, weit=.008 + .002 * i, r=.088 + .007 * i) for i in range(3)]; wangen(k, c, z); platte(k, z, [(-.006, -.03), (.006, -.03), (.008, .03), (-.008, .03)], .009, (0, .112, .108), (-.1, 0, 0)); dreh(k, z, [(.012, .196), (.008, .208), (.013, .216), (0, .226)], 9); kamm is not None and busch_(k, kamm, .215)
def raupenhelm(k, c=STAHL, z=None, schweif=0x1d1512, kamm=T):
    """Helm des Kürassiers und Dragoners: Messingkamm, Rosshaarschweif, Federstutz"""
    z = z or GOLD
    with im_kopf(k):
        haube(k, c, [(.086, .104), (.09, .112), (.086, .145), (.064, .18), (.03, .197), (0, .2)], .05); schirm(k, c, .128, .036); reifband(k, z, .114, .0895, .02, .03); rohr(k, z, [(0, .15, .084, .008, .012), (0, .215, .07, .009, .026), (0, .238, .02, .009, .024), (0, .226, -.045, .009, .02), (0, .17, -.085, .008, .012)], 8, 3, up=(1, 0, 0))
        rohr(k, schweif, [(0, .235, .035, .015, .012), (0, .258, -.02, .02, .022), (0, .215, -.1, .026, .026), (0, .1, -.14, .03, .026), (0, -.03, -.135, .024, .02), (0, -.1, -.125, .005, .005)], 11, 3, mt(schweif), (1.25, .9), fold=lambda t, h: 1 + .1 * math.cos(h * 5 + t * 4)); wangen(k, z); kamm and federn(k, [(kamm, .092, .15, -.01, .9)])
def korinther(k, c=BRONZE, busch=T, quer=False):
    """Korinthischer Helm mit offenem Gesichtsschlitz und großem Rossbusch"""
    with im_kopf(k):
        haube(k, [tint(c, .85), c, c, c, c, c], [(.083, .09), (.0895, .1), (.0895, .13), (.08, .16), (.056, .183), (.026, .195), (0, .197)], .09, ab=.13); rohr(k, tint(c, 1.15), [(-.088, .116, .01, .005, .007), (-.06, .128, .068, .006, .009), (0, .134, .096, .006, .01), (.06, .128, .068, .006, .009), (.088, .116, .01, .005, .007)], 7, 2, up=(0, 1, 0)); platte(k, tint(c, 1.1), [(-.007, -.036), (.007, -.036), (.011, .03), (-.011, .03)], .01, (0, .1, .1), (-.06, 0, 0))
        for s in (1, -1): platte(k, c, [(-.036, .05), (.032, .05), (.03, .0), (.034, -.05), (.012, -.072), (-.02, -.03)], .012, (s * .074, .055, .03), (0, s * 1.02, 0), wolb=.006)
        busch and buerste(k, busch, quer, .12, .14, .046, 1.15, -2.0)
def phrygerhelm(k, c=BRONZE, busch=T):
    """Nach vorn gebogener Helm der Makedonen und Thraker"""
    with im_kopf(k): haube(k, c, [(.084, .1), (.09, .108), (.084, .145), (.068, .172)], .06); rohr(k, c, [(0, .165, -.004, .068, .07), (0, .2, -.008, .05, .056), (0, .228, .008, .032, .036), (0, .236, .034, .022, .022), (0, .226, .048, .01, .01)], 16, 3, 'v', (1, 1.15)); rohr(k, tint(c, 1.15), [(-.088, .112, .01, .005, .008), (0, .13, .096, .006, .012), (.088, .112, .01, .005, .008)], 7, 3, up=(0, 1, 0)); wangen(k, tint(c, 1.05)); busch and federn(k, [(busch, s * .07, .15, 0, 1.) for s in (1, -1)])
def spitzkappe(k, c=STAHL, z=None, pelz=None, behang=KETTE, schweif=None, h=.25):
    """Osten und Steppe: hoher Spitzhelm mit Pelzrand, Ketten- oder Lamellenbehang, Rossschweif"""
    z = z or GOLD
    with im_kopf(k):
        haube(k, [c, c, c, z], [(.088, .116), (.084, .145), (.05, .195), (.014, h - .012), (0, h + .012)], .0); behang is not None and nackenschutz(k, behang, .13, .36); (rohr_pelz(k, pelz) if pelz else reifband(k, z, .108, .086, .016)); schweif and rohr(k, schweif, [(0, h, 0, .008, .008), (0, h + .035, -.02, .018, .02), (0, h - .02, -.075, .02, .02), (0, h - .1, -.1, .004, .004)], 9, 3, mt(schweif), (.8, 1.1), fold=lambda t, a: 1 + .1 * math.cos(a * 4))
def rohr_pelz(k, c=FELL_BRAUN, y=.122, r=.09, d=.022): n = q(20, 9); rohr(k, c, [(math.sin(i / n * TAU) * r, y - .018 * max(0, -math.cos(i / n * TAU)), math.cos(i / n * TAU) * r, d * (1 + .14 * (i % 2)), d * (1 + .14 * (i % 2))) for i in range(n + 1)], 9, 1, mt(c), up=(0, 1, 0), ends=(False, False))      # Pelzrand rund um den Kopf
def pelzmuetze(k, c=T, pelz=FELL_BRAUN, h=.2, haengend=False, feder=None):
    """Kalpak, Kosakenmütze, Papacha; haengend = Zipfel fällt zur Seite"""
    with im_kopf(k): (haube(k, c, [(.086, .12), (.087, .15), (.07, h - .012), (.03, h + .004), (0, h + .006)], 0) if not haengend else rohr(k, c, [(0, .12, 0, .086, .088), (0, .165, 0, .076, .078), (.03, .205, -.01, .05, .05), (.085, .2, -.02, .032, .032), (.118, .15, -.02, .02, .02), (.124, .11, -.02, .006, .006)], 16, 3, mt(c), (.85, 1.1))); rohr_pelz(k, pelz, .124, .088, .026); haengend and kugel(k, GOLD, (.126, .1, -.02), .014, 8); feder and federn(k, [(feder, .07, .15, .03, 1.)])
def fellmuetze(k, c=0x2c2528, schild_=MESSING, feder=T, h=.3, kordel=WEISS):
    """Bärenfellmütze der Garde, vorn ein Messingschild"""
    with im_kopf(k):
        rohr(k, c, [(0, .118, -.006, .086, .086), (0, .138, -.004, .096, .097), (0, .195, -.005, .105, .105), (0, h - .045, -.01, .096, .096), (0, h - .01, -.014, .066, .066), (0, h, -.014, .02, .02)], 24, 3, mt(c), (.85, 1.5), fold=lambda t, a: 1 + .035 * math.cos(a * 13 + t * 12)); schirm(k, 0x2a2427, .13, .02)
        if schild_: platte(k, schild_, [(-.05, -.036), (.05, -.036), (.046, .024), (0, .056), (-.046, .024)], .014, (0, .165, .098), (-.03, 0, 0), wolb=.008)
        if kordel: rohr(k, kordel, [(.09, .2, .055, .006, .006), (.03, .245, .1, .006, .006), (-.06, .225, .088, .006, .006), (-.1, .17, .02, .006, .006)], 6, 2, mt(kordel)); kugel(k, kordel, (-.102, .15, .02), (.014, .022, .014), 8, mt(kordel))
        feder and federn(k, [(feder, .1, .16, .0, 1.25)])
def grenadiermuetze(k, c=T, schild_=MESSING, rand=ROT, h=.3):
    """Mitra der Grenadiere: hohes spitzes Blechschild vor Stoffkappe, Quaste"""
    with im_kopf(k):
        rohr(k, c, [(0, .108, -.006, .085, .086), (0, .15, -.008, .086, .084), (0, .21, .002, .062, .06), (0, h - .015, .03, .016, .018), (0, h, .034, .006, .006)], 18, 3, mt(c), (.75, 1.1)); rohr(k, rand, [(0, .106, -.006, .089, .09), (0, .137, -.006, .089, .09)], 20, 1, mt(rand)); O = [(-.064, -.07), (.064, -.07), (.066, 0), (.042, .075), (0, .118), (-.042, .075), (-.066, 0)]
        platte(k, tint(rand, .9), [(x * 1.13, y * 1.06) for x, y in O], .012, (0, .187, .078), (.16, 0, 0), wolb=.006, m=mt(rand)); platte(k, schild_, O, .014, (0, .187, .084), (.16, 0, 0), wolb=.01); platte(k, c, stern(.038)[::-1], .01, (0, .182, .099), (.16, 0, 0), wolb=.004, m=mt(c)); kugel(k, rand, (0, h + .008, .036), .018, 9, mt(rand))
def schirm(k, c=0x241e20, y=.126, l=.038, w=1.05):
    """Mützenschirm vorn"""
    n = q(12, 6); R = [[(math.sin(a) * (.087 + l * t * max(0, math.cos(a * PI / 2 / w)) ** .6), y - .01 * t * math.cos(a), math.cos(a) * (.088 + l * t * max(0, math.cos(a * PI / 2 / w)) ** .6)) for a in [-w + 2 * w * i / n for i in range(n + 1)]] for t in (0, 1)]; gitter(k, R, lambda j, i: (c, 1.1), False, (0, 1, .2), True, .6)
def tschako(k, c=0x2a2528, z=MESSING, feder=T, band=T, h=.235):
    """Steife Filzmütze mit Schirm, Blech und Federstutz"""
    with im_kopf(k): (dreh(k, c, [(.086, .106), (.0985, h), (.094, h + .004), (0, h + .002)], 24, mt(c), s=(1, 1, 1.02), g=(.95, 1.35)), dreh(k, band or z, [(.088, .112), (.0905, .113), (.0925, .132), (.09, .134)], 24, mt(band or z)), dreh(k, z, [(.097, h - .012), (.1015, h - .01), (.1015, h + .003), (.097, h + .005)], 24, mt(z))); schirm(k); z and platte(k, z, stern(.03, 8, .55)[::-1], .01, (0, .176, .096), (.1, 0, 0), wolb=.004); rohr(k, z, [(-.084, .11, .034, .005, .005), (-.066, .05, .062, .005, .005), (0, .0, .08, .005, .005), (.066, .05, .062, .005, .005), (.084, .11, .034, .005, .005)], 5, 2); feder and rohr(k, feder, [(0, h - .01, .09, .009, .009), (0, h + .035, .096, .018, .018), (0, h + .08, .09, .016, .016), (0, h + .1, .084, .004, .004)], 9, 2, mt(feder), (.8, 1.12))
def kappi(k, c=T, schirm_=0x2a2427, h=.185, band=None, vorn=0.):
    """Käppi, Feldmütze: niedrig, Deckel nach vorn geneigt"""
    with im_kopf(k): rohr(k, c, [(0, .104, -.002, .087, .089), (0, .135, .0, .088, .09), (0, h - .01, .012 + vorn, .08, .078), (0, h, .016 + vorn, .07, .068), (0, h + .002, .016 + vorn, .03, .03)], 22, 1, mt(c), (.8, 1.1)); rohr(k, band or tint(c, .6), [(0, .104, -.002, .0885, .0905), (0, .124, -.001, .0895, .0915)], 22, 1, mt(band or c)); schirm(k, schirm_, .13, .034); kugel(k, MESSING, (0, .15, .096), (.012, .012, .006), 8)
def dreispitz(k, c=0x2a2528, borte=MESSING, kokarde=T, feder=None, r=.155):
    """Dreispitz: drei hochgeschlagene Krempen, Spitze vorn"""
    with im_kopf(k):
        hoch = lambda h: max(0, math.cos((h % (TAU / 3) - TAU / 6) * 1.5)) ** .7; d = lambda h, R, y: (R * (1 - .30 * hoch(h) * (R > .1)), y + (R > .1) * .085 * hoch(h)); dreh(k, [c, tint(c, 1.5), tint(c, 1.5), c], [(.08, .112), (r, .122), (r + .002, .13), (.082, .124), (.08, .13)], q(36, 30), mt(c), defo=d); dreh(k, tint(c, 1.3), [(.084, .12), (.08, .16), (.06, .185), (.03, .194), (0, .195)], 20, mt(c), g=(.9, 1.15))
        n = q(36, 18); borte and rohr(k, borte, [(math.sin(h) * d(h, r, .128)[0] * 1.005, d(h, r, .128)[1], math.cos(h) * d(h, r, .128)[0] * 1.005, .0055, .0055) for h in [i / n * TAU for i in range(n + 1)]], 6, 1, mt(borte), up=(0, 1, 0), ends=(False, False)); kokarde and (scheibe(k, kokarde, (-.066, .175, .066), .024, .012, 0, -.75), knopf(k, MESSING, (-.072, .176, .074), .008)); feder and federn(k, [(feder, -.07, .17, .04, 1.)])
def zweispitz(k, c=0x2a2528, borte=MESSING, feder=T):
    """Zweispitz quer getragen, vorn und hinten hochgeschlagen"""
    with im_kopf(k): dreh(k, tint(c, 1.2), [(.084, .11), (.082, .15), (.06, .18), (0, .19)], 20, mt(c)); [platte(k, tint(c, 1.5 if s > 0 else 1.1), [(-.15, .0), (-.1, -.012), (0, -.016), (.1, -.012), (.15, 0), (.11, .05), (.05, .095), (0, .105), (-.05, .095), (-.11, .05)], .014, (0, .122, s * .088), (-.1 * s, 0, 0), wolb=.01 * s, m=mt(c)) for s in (1, -1)]; rohr(k, borte, [(-.15, .124, .084, .006, .006), (-.11, .172, .08, .006, .006), (-.05, .217, .078, .006, .006), (.05, .217, .078, .006, .006), (.11, .172, .08, .006, .006), (.15, .124, .084, .006, .006)], 6, 2, mt(borte)); feder and federn(k, [(feder, -.06, .19, .08, .9)])
def barett(k, c=T, feder=WEISS, band=None):
    """Weiches Landsknecht-Barett mit Straußenfeder"""
    with im_kopf(k): dreh(k, c, [(.082, .116), (.125, .128), (.138, .146), (.118, .17), (.06, .183), (0, .18)], 26, mt(c), (.012, .004, -.012), (.0, 0, .12), g=(.7, 1.12), defo=lambda h, R, y: (R * (1 + .04 * math.cos(h * 7) * (R > .1)), y)); reifband(k, band or tint(c, .55), .108, .083, .018); feder and rohr(k, feder, [(-.07, .165, .09, .006, .006), (-.12, .2, .05, .016, .03), (-.14, .215, -.03, .018, .042), (-.11, .2, -.11, .017, .038), (-.06, .15, -.15, .006, .012)], 9, 3, mt(feder), (.85, 1.1), up=(1, .3, 0), fold=lambda t, h: 1 + .1 * math.cos(t * 30))
def schlapphut(k, c=0x6a4526, band=T, feder=T, r=.16):
    """Breiter Hut, eine Seite hochgeschlagen (Musketier, Siedler, Jäger)"""
    with im_kopf(k): dreh(k, [tint(c, .55), tint(c, .55), tint(c, 1.25), c, c], [(.07, .118), (r * .8, .116), (r, .12), (r, .127), (r * .75, .127), (.074, .13)], 30, mt(c), (0, 0, -.008), defo=lambda h, R, y: (R * (1 - .2 * max(0, math.cos(h)) * (R > .1)), y + max(0, R - .08) * (1.25 * max(0, math.sin(h)) ** 3 - .25 * max(0, -math.cos(h)) - .1 * max(0, -math.sin(h))))); dreh(k, c, [(.081, .122), (.079, .16), (.068, .192), (.04, .202), (0, .197)], 22, mt(c), (0, 0, -.008), g=(.88, 1.14)); reifband(k, band, .127, .0805, .022); feder and rohr(k, feder, [(.078, .15, .0, .006, .006), (.085, .205, -.04, .013, .026), (.06, .23, -.11, .014, .036), (.02, .2, -.18, .012, .03), (.0, .15, -.21, .004, .006)], 9, 3, mt(feder), (.85, 1.12), up=(1, 0, 0), fold=lambda t, h: 1 + .1 * math.cos(t * 30))
def kegelhut(k, c=STROH, r=.17, h=.12, rand=None, band=T, kinn=True):
    """Kegeliger Strohhut Ostasiens; mit Lackfarbe auch Jingasa (flacher Kriegerhut, h=.07)"""
    with im_kopf(k): d = lambda a, R, y: (R * (1 - .16 * max(0, math.cos(a))), y - .01 * math.cos(a) * 0); dreh(k, [tint(c, .5), tint(c, .8)] + [c, tint(c, 1.12), c, tint(c, 1.15)], [(.04, .15), (r * .985, .116), (r, .121), (r * .7, .121 + h * .36), (r * .42, .121 + h * .66), (r * .18, .121 + h * .9), (0, .121 + h)], 28, mt(c), (0, 0, -.008), defo=d); rand and rohr(k, rand, [(math.sin(a) * r * (1 - .16 * max(0, math.cos(a))), .12, math.cos(a) * r * (1 - .16 * max(0, math.cos(a))) - .008, .006, .006) for a in [i / q(28, 14) * TAU for i in range(q(28, 14) + 1)]], 5, 1, mt(rand), up=(0, 1, 0), ends=(False, False)); band and dreh(k, band, [(r * .52, .123 + h * .55), (r * .5, .127 + h * .585), (r * .4, .127 + h * .69), (r * .38, .123 + h * .7)], 22, mt(band), (0, 0, -.008)); kinn and [rohr(k, LED2, [(s * .078, .125, .02, .004, .006), (s * .068, .05, .05, .004, .006), (s * .02, .01, .075, .004, .005)], 5, 2) for s in (1, -1)]
def gat(k, c=0x26222a, r=.16, feder=T): 
    """Joseon: flacher breiter Hut mit zylindrischer Krone und Perlenband"""
    with im_kopf(k): dreh(k, [tint(c, .7), c, tint(c, 1.5), c, tint(c, 1.3), tint(c, 1.3)], [(.06, .124), (r, .12), (r, .126), (.07, .134), (.062, .2), (.055, .206), (0, .206)], 26, mt(c), (0, 0, -.006), defo=lambda a, R, y: (R * (1 - .18 * max(0, math.cos(a)) * (R > .1)), y)); dreh(k, T, [(.071, .136), (.073, .137), (.0715, .152), (.069, .153)], 20, 't', (0, 0, -.006)); [kugel(k, MESSING if i % 2 else ROT, (s * (.076 - .012 * i), .09 - i * .024, .045 + i * .012), .0075, 6) for s in (1, -1) for i in range(q(4, 0))]; feder and federn(k, [(feder, .04, .2, -.02, .9)])
def turban(k, c=WEISS, c2=T, feder=None, juwel=None, helm=None, tuch_=None, h=1.):
    """Gewickelter Turban; helm = Spitze eines Helms darin, tuch_ = hängendes Ende, feder und juwel vorn"""
    with im_kopf(k):
        dreh(k, c2, [(.084, .118), (.082, .15), (.058, .182), (0, .195)] if not helm else [(.084, .118), (.07, .16)], 20, mt(c2)); helm and haube(k, [helm, helm, MESSING], [(.074, .16), (.045, .2), (.012, .236), (0, .262)], 0)
        for i, (y, r, d, cc, a) in enumerate(((.128, .092, .028, c, .16), (.15, .09, .027, c, -.2), (.17, .074, .024, c if not c2 else c2, .12))[:3 if h >= 1 else 2]):
            n = q(18, 9); rohr(k, cc, [(math.sin(w) * r, y + math.sin(w + i) * r * a, math.cos(w) * r, d * 1.05, d) for w in [j / n * TAU for j in range(n + 1)]], 9, 1, mt(cc), up=(0, 1, 0), ends=(False, False), fold=lambda t, x: 1 + .05 * math.cos(x * 4 + t * 20))
        if tuch_: rohr(k, tuch_, [(-.05, .13, -.1, .024, .012), (-.055, .05, -.13, .03, .012), (-.05, -.06, -.135, .032, .012), (-.05, -.1, -.135, .028, .008)], 8, 2, mt(tuch_), (1, .8))
        if juwel: platte(k, MESSING, stern(.026, 6, .6)[::-1], .012, (0, .152, .118), wolb=.004); kugel(k, juwel, (0, .152, .128), (.011, .013, .008), 8, mt(juwel))
        if feder: federn(k, [(feder, 0, .175, .1, 1.)])
def kopftuch(k, c=WEISS, kordel=0x2a2427, l=.2, rand=None):
    """Ghutra, Beduinentuch: fällt auf die Schultern, mit Kordelring"""
    with im_kopf(k): haube(k, c, [(.083, .112), (.088, .13), (.08, .16), (.05, .184), (0, .192)], .03); nackenschutz(k, c, l, .36, 14, .13, .02, mt(c), .088); rand and nackenschutz(k, rand, .03, .36, 14, .13 - l, .002, mt(rand), .088 + .06); kordel and [rohr(k, kordel, [(math.sin(w) * .09, y - .012 * max(0, -math.cos(w)), math.cos(w) * .092, .0085, .0085) for w in [i / q(18, 9) * TAU for i in range(q(18, 9) + 1)]], 7, 1, mt(kordel), up=(0, 1, 0), ends=(False, False)) for y in q((.138, .153), (.146,))]
def schleier(k, c=T, augen=.02):
    """Tuch vor Mund und Nase (Tuareg, Schattenorden)"""
    with im_kopf(k): rohr(k, c, [(0, -.03, .012, .07, .07), (0, .0, .016, .07, .072), (0, .03, .018, .074, .077), (0, .052, .016, .0765, .079), (0, .062, .01, .0755, .073)], 20, 2, mt(c), (.72, 1.08), fold=lambda t, h: 1 + .025 * math.cos(h * 7 + t * 5))
def pharaonentuch(k, c=T, c2=MESSING, schlange=True):
    """Nemes: gestreiftes Kopftuch mit Lappen auf der Brust, Stirnband, Uräus"""
    with im_kopf(k):
        n, m = q(20, 8), 5; R = [[(math.sin(a) * r * (1.02 + .0 * j), y, math.cos(a) * r - .004) for a in [i / n * TAU for i in range(n)]] for j, (r, y) in enumerate(((.09, .112), (.092, .135), (.084, .16), (.058, .184), (.002, .194)))]; gitter(k, R, lambda j, i: c if i % 2 else c2)
        for s in (1, -1): R = [[(s * (.03 + .062 * u + (.02 + .018 * v) * u), .125 - .17 * v, .012 + .062 * (1 - u) * v ** .5 + .01) if v > .0 else (s * (.086 + .004 * u), .125, .012 - .05 * u) for u in (0, .5, 1)] for v in [i / q(7, 4) for i in range(q(7, 4) + 1)]]; gitter(k, R, lambda j, i: c if j % 2 else c2, False, (s * .5, 0, 1), True, .7)
        nackenschutz(k, c, .17, .55, 10, .13, .008, mt(c), .09); reifband(k, c2, .114, .0875, .016); schlange and rohr(k, c2, [(0, .12, .094, .008, .006), (0, .15, .106, .013, .007), (0, .172, .104, .01, .007), (0, .178, .118, .005, .004)], 7, 2, up=(1, 0, 0))
def federn(k, L, n=8):
    """Federn im Kopfmaß: Liste aus (Farbe, x, y, z, Länge)"""
    for c, x, y, z, l in L: sx = .25 if x > 0 else -.25 if x < 0 else 0; rohr(k, c, [(x, y, z, .004, .004), (x * 1.1 + sx * .04 * l, y + .055 * l, z - .012, .015, .007), (x * 1.15 + sx * .08 * l, y + .11 * l, z - .035, .018, .008), (x * 1.15 + sx * .1 * l, y + .15 * l, z - .07, .004, .003)], n, 3, mt(c), (.78, 1.15))
def federschmuck(k, C=(T, WEISS, ROT), n=11, art='kranz', l=.15, band=ROT):
    """Federkopfschmuck: kranz = Fächer rundum (Plains, Maya, Mexica), krone = stehende Federn vorn, busch = Bündel hinten, schleppe = Kranz mit langer Reihe über den Rücken"""
    with im_kopf(k):
        reifband(k, band, .112, .0835, .024); q(1, 0) and [kugel(k, MESSING if i % 2 else C[1], (math.sin(a) * .0895, .124, math.cos(a) * .092), .006, 5) for i, a in enumerate([-.9 + i * .3 for i in range(7)])]; n = q(n, max(5, n * 2 // 3))
        def feder(c, a, L, kipp, y0=.13, r0=.084, b=.019): p = lambda t: (math.sin(a) * (r0 + L * t * math.sin(kipp)), y0 + L * t * math.cos(kipp), math.cos(a) * (r0 + L * t * math.sin(kipp))); nn = (math.cos(a), 0, -math.sin(a)); rohr(k, c, [(*p(0), .005, .004), (*p(.35), b * .9, .005), (*p(.72), b, .005), (*p(.93), b * .6, .004), (*p(1), .002, .002)], 6, 1, mt(c), (.75, 1.12), up=(math.sin(a), .01, math.cos(a))); q(1, 0) and rohr(k, tint(C[1], .9) if c != C[1] else 0x3a2a20, [(*p(.88), b * .72, .0056), (*p(1.02), .002, .003)], 6, 1, mt(C[1]) if c != C[1] else 'v', up=(math.sin(a), .01, math.cos(a)))
        if art in ('kranz', 'schleppe'): [feder(C[i % len(C)], a, l * (1 - .12 * abs(a) / 2), .42) for i, a in enumerate([-2.15 + 4.3 * i / (n - 1) for i in range(n)])]
        if art == 'krone': [feder(C[i % len(C)], a, l * (1.15 - .35 * abs(a)), .22) for i, a in enumerate([-1.15 + 2.3 * i / (n - 1) for i in range(n)])]
        if art == 'busch': [feder(C[i % len(C)], PI + a, l * 1.1, .55 + .12 * (i % 2), .12, .07) for i, a in enumerate([-.8 + 1.6 * i / (n - 1) for i in range(n)])]
    if art == 'schleppe': [[rohr(k, C[(i + j) % len(C)], [(s * .03, .5 - i * .05, -.135 - i * .006, .005, .004), (s * .075, .49 - i * .05, -.15 - i * .006, .01, .02), (s * .125, .475 - i * .05, -.15 - i * .006, .003, .004)], 6, 2, mt(C[(i + j) % len(C)])) for j, s in enumerate((1, -1))] for i in range(q(8, 5))]
def busch_(k, c=T, y=.2, s=1.):
    """Federbusch oben auf einem Helm, im Kopfmaß"""
    for a, l in ((0, 1.1), (1, .9), (-1, .9)): rohr(k, c, [(0, y, 0, .009, .01), (a * .014 * s, y + .055 * l * s, .004, .018 * s, .023 * s), (a * .03 * s, y + .085 * l * s, -.04, .021 * s, .027 * s), (a * .038 * s, y + .06 * l * s, -.1, .019 * s, .021 * s), (a * .04 * s, y - .005, -.13, .005, .005)], 11, 3, mt(c), (.72, 1.08), fold=lambda t, h: 1 + .1 * math.cos(h * 5 + t * 9))
def kabuto(k, c=0x2c2a33, z=None, horn='gabel', schnur=T, maske_=False):
    """Samurai-Helm: gerippte Schale, Nackenschirm aus Bahnen, Helmzier gabel | mond | sonne | None"""
    z = z or GOLD
    with im_kopf(k):
        dreh(k, c, [(.087, .112), (.09, .12), (.086, .15), (.064, .182), (.02, .197), (0, .2)], 24, mt(c), s=(1, 1, 1.05), g=(.9, 1.5), defo=lambda h, R, y: (R * (1 + .025 * math.cos(h * 10)), y)); schirm(k, c, .126, .034); [nackenschutz(k, cc, .04, .33 + .03 * i, 12, .115 - .03 * i, .011, mt(cc), .09 + .024 * i) for i, cc in enumerate((c, schnur, c))]; dreh(k, z, [(.014, .196), (.01, .205), (0, .208)], 9)
        for s in (1, -1): platte(k, schnur, [(-.016, -.03), (.02, -.026), (.022, .026), (-.014, .026)], .01, (s * .096, .125, .05), (0, s * .9, 0), m=mt(schnur))
        if horn == 'gabel': [rohr(k, z, [(s * .008, .14, .106, .012, .005), (s * .045, .165, .112, .013, .005), (s * .075, .22, .106, .011, .004), (s * .082, .29, .09, .003, .002)], 7, 3) for s in (1, -1)]
        elif horn == 'mond': rohr(k, z, [(math.sin(a) * .085, .225 - math.cos(a) * .085, .1, .002 + .012 * max(.1, math.cos(a * .78)), .005) for a in [-2.0 + i * .4 for i in range(11)]], 7, 1)
        elif horn == 'sonne': scheibe(k, z, (0, .185, .1), .045, .01, -.1)
        kugel(k, z, (0, .14, .108), (.014, .014, .008), 8)
    if maske_:
        with im_kopf(k): rohr(k, tint(c, 1.5), [(0, -.005, .02, .05, .055), (0, .03, .024, .066, .066), (0, .06, .024, .074, .07), (0, .078, .018, .077, .068)], 18, 2, mt(c), (.8, 1.2)); [rohr(k, WEISS, [(s * .004, .055, .1, .004, .004), (s * .035, .046, .092, .005, .005), (s * .055, .03, .075, .002, .002)], 6, 2) for s in (1, -1)]
def kapuze(k, c=T, kragen=True, spitz=0., weit=1.):
    """Kapuze, Gesicht frei; kragen = Gugel auf den Schultern, spitz = Länge des Zipfels"""
    kragen and schulterkragen(k, c, .15, .42)
    with im_kopf(k):
        n, m = q(20, 9), q(8, 4); R = []
        for j in range(m + 1):
            t = j / m; y = -.03 + .205 * t; r = (.066 + .034 * math.sin(min(1, t * 1.3) * PI / 2)) * (1 if t < .75 else math.sqrt(max(.02, 1 - ((t - .75) / .25) ** 2))) * weit; a0 = (.72 + .3 * math.sin(t * PI)) * (1 if t < .68 else max(0, 1 - (t - .68) / .22)); R.append([(math.sin(a) * r, y, math.cos(a) * r * 1.02 + .004) for a in [a0 + (TAU - 2 * a0) * i / n for i in range(n + 1)]])
        gitter(k, R, lambda j, i: (c, .85 + .3 * j / m), False, (0, 0, -1), True, .45); rohr(k, c, [(-.06, .0, .055, .014, .014), (-.083, .07, .05, .013, .013), (-.06, .135, .07, .013, .013), (0, .156, .078, .013, .013), (.06, .135, .07, .013, .013), (.083, .07, .05, .013, .013), (.06, .0, .055, .014, .014)], 8, 3, mt(c), (1.05, 1.05), up=(0, .2, 1)); spitz and rohr(k, c, [(0, .14, -.07, .05, .05), (0, .13, -.12, .03, .03), (0, .09 - spitz * .3, -.15, .018, .018), (0, .08 - spitz, -.155, .004, .004)], 10, 2, mt(c))
def tierkopf(k, art='wolf', c=None):
    """Tierschädel mit Fell über dem Helm: wolf | loewe | baer | jaguar. Gesicht des Mannes bleibt frei"""
    c = c or dict(wolf=FELL_GRAU, loewe=0xc08a3e, baer=FELL_BRAUN, jaguar=0xd8a24c)[art]; h = tint(c, 1.25)
    with im_kopf(k), wichtig(k):
        rohr(k, c, [(0, .03, -.085, .07, .05), (0, .11, -.05, .092, .08), (0, .158, .0, .09, .062), (0, .168, .055, .066, .042), (0, .158, .1, .042, .03), (0, .15, .135, .034, .024), (0, .147, .15, .014, .01)], 16, 3, mt(c), (.85, 1.1), up=(0, 1, .4), fold=lambda t, a: 1 + (.03 if t < .6 else 0) * math.cos(a * 9 + t * 9)); kugel(k, 0x1c1512, (0, .158, .153), (.014, .011, .009), 8)
        for s in (1, -1): (kugel(k, c, (s * .062, .208, .0), (.02, .022, .012), 9) if art != 'wolf' else rohr(k, c, [(s * .05, .19, -.005, .02, .012), (s * .06, .225, -.01, .014, .008), (s * .064, .252, -.012, .003, .002)], 7, 1)); kugel(k, 0xf0c040, (s * .037, .182, .085), (.0095, .009, .008), 8); kugel(k, 0x150e0a, (s * .038, .183, .0915), (.005, .006, .004), 6); q(1, 0) and [rohr(k, WEISS, [(s * x, .135, z, .006, .006), (s * x, .116, z + .002, .001, .001)], 5, 1) for x, z in q(((.022, .138), (.034, .112), (.042, .09)), ())]
        if art == 'loewe': rohr(k, 0x8a5426, [(0, .185, -.04, .07, .05), (0, .14, -.06, .118, .06), (0, .06, -.07, .128, .062), (0, -.01, -.09, .115, .05)], 16, 1, fold=lambda t, a: 1 + .12 * math.cos(a * 8 + t * 5))
        if art == 'jaguar': [kugel(k, 0x3a2416, (x, y, z), (.011, .006, .011), 6) for x, y, z in ((.03, .214, .02), (-.035, .212, .0), (0, .218, -.03), (.055, .185, .045), (-.055, .185, .05), (.0, .207, .06))]
    [rohr(k, c, [(s * .085, .53, -.03, .034, .024), (s * .092, .5, .045, .03, .02), (s * .06, .44, .1, .026, .013), (s * .056, .4, .108, .03, .012)], 9, 3, mt(c)) for s in (1, -1)]
def haar(k, art='kurz', c=None, band=None):
    """Frisuren mit der Haar-Kennfarbe (jeder Mann anders): kurz | lang | zopf | dutt | locken | kraus | kamm | schopf | glatze. band = Stirnband"""
    c = c or HAAR[0]
    with im_kopf(k):
        if art not in ('glatze', 'kamm', 'schopf'): w = dict(kurz=(.05, 9), lang=(.04, 10), zopf=(.03, 12), dutt=(.03, 12), locken=(.09, 7), kraus=(.04, 15))[art]; d = .012 if art == 'kraus' else .006 if art == 'locken' else 0; haube(k, c, [(.073 + d, .108), (.079 + d, .122), (.077 + d, .145), (.058 + d, .172 + d), (.024, .183 + d * 1.4), (0, .184 + d * 1.4)], .085 if art != 'kraus' else .07, ab=.15, defo=lambda h, R, y: (R * (1 + w[0] * math.cos(h * w[1] + y * 40)), y + (.008 * math.cos(h * 5) if y < .11 else 0)))
        if art == 'lang': rohr(k, c, [(0, .1, -.035, .078, .05), (0, .03, -.05, .082, .045), (0, -.05, -.062, .078, .038), (0, -.11, -.07, .05, .02)], 20, 3, 'v', (1.05, .8), fold=lambda t, h: 1 + .06 * math.cos(h * 9 + t * 3))
        if art == 'zopf': rohr(k, c, [(0, .09, -.075, .026, .024), (0, .03, -.1, .025, .024), (0, -.06, -.115, .022, .021), (0, -.14, -.12, .018, .018), (0, -.17, -.12, .004, .004)], 10, 4, 'v', (1.05, .85), fold=lambda t, h: 1 + .14 * math.cos(t * 42)); kugel(k, band or ROT, (0, -.135, -.12), (.024, .012, .024), 8, mt(band or ROT))
        if art == 'dutt': kugel(k, c, (0, .2, -.025), (.03, .028, .03), 12); rohr(k, band or ROT, [(0, .176, -.022, .022, .022), (0, .186, -.023, .022, .022)], 10, 1, mt(band or ROT)); strang(k, MESSING, [(-.05, .2, -.03), (.05, .206, -.03)], .004, 5)
        if art == 'kamm': haube(k, tint(c, .35), [(.0725, .115), (.076, .13), (.06, .164), (0, .175)], .05); rohr(k, c, [(0, .14, .072, .01, .014), (0, .195, .045, .016, .03), (0, .215, -.01, .018, .034), (0, .18, -.07, .017, .03), (0, .11, -.1, .01, .016)], 9, 3, 'v', (1.1, .9), up=(1, 0, 0), fold=lambda t, h: 1 + .08 * math.cos(t * 50))
        if art == 'schopf': rohr(k, c, [(.0, .155, -.01, .03, .03), (.03, .195, -.01, .022, .022), (.075, .175, -.01, .018, .018), (.095, .11, -.005, .012, .012), (.097, .07, 0, .003, .003)], 9, 3, 'v', (1.05, .9))
        band and art not in ('zopf', 'dutt') and reifband(k, band, .11, .08, .02, .03)
def krone(k, z=None, zacken=7, juwel=ROT, h=.04):
    z = z or GOLD
    with im_kopf(k): reifband(k, z, .12, .085, .022); [platte(k, z, [(-.016, 0), (.016, 0), (.004, h), (-.004, h)], .008, (math.sin(a) * .09, .138, math.cos(a) * .092), (0, a, 0)) for a in [i / zacken * TAU for i in range(zacken)]]; juwel and [kugel(k, juwel, (math.sin(a) * .093, .131, math.cos(a) * .095), .008, 7, mt(juwel)) for a in q((-.9, 0, .9), (0,))]
def lorbeer(k, c=0x6f9a3c):
    with im_kopf(k): rohr(k, c, [(math.sin(a) * .084, .128 - .012 * max(0, -math.cos(a)), math.cos(a) * .086, .006, .006) for a in [i / 12 * TAU for i in range(13)]], 5, 1, up=(0, 1, 0)); n = q(18, 7); [platte(k, c if i % 2 else tint(c, 1.3), [(0, -.006), (.011, .012), (0, .036), (-.011, .012)], .006, (math.sin(a) * .09, .13 - .012 * max(0, -math.cos(a)), math.cos(a) * .092), (-.2, a, .7 if i % 2 else -.7)) for i, a in enumerate([.25 + (TAU - .5) * i / (n - 1) for i in range(n)])]
# ====================================================================== Schilde
FORMEN = {      # Umriss 0…1 um die Mitte; schild(form=…)
    'rund': [(math.sin(i / 24 * TAU), math.cos(i / 24 * TAU)) for i in range(24)], 'oval': [(math.sin(i / 24 * TAU), math.cos(i / 24 * TAU)) for i in range(24)], 'eck': [(-1, 1), (-.33, 1), (.33, 1), (1, 1), (1, .33), (1, -.33), (1, -1), (.33, -1), (-.33, -1), (-1, -1), (-1, -.33), (-1, .33)][::1],
    'wappen': [(-1, .95), (-.5, .97), (0, 1), (.5, .97), (1, .95), (1, .4), (.99, -.1), (.86, -.5), (.5, -.83), (0, -1.05), (-.5, -.83), (-.86, -.5), (-.99, -.1), (-1, .4)], 'drachen': [(-.5, .9), (0, 1), (.5, .9), (.88, .68), (1, .36), (.92, 0), (.7, -.4), (.36, -.8), (0, -1.1), (-.36, -.8), (-.7, -.4), (-.92, 0), (-1, .36), (-.88, .68)],
    'mond': [(-.55, .55), (0, .34), (.55, .55), (.9, .7), (1, .2), (.9, -.3), (.6, -.72), (0, -.95), (-.6, -.72), (-.9, -.3), (-1, .2), (-.9, .7)], 'zulu': [(0, 1.1), (.45, .8), (.85, .35), (.95, 0), (.85, -.35), (.45, -.8), (0, -1.1), (-.45, -.8), (-.85, -.35), (-.95, 0), (-.85, .35), (-.45, .8)], 'acht': [(0, 1), (.6, .9), (.9, .55), (.62, .1), (.62, -.1), (.95, -.55), (.6, -.92), (0, -1), (-.6, -.92), (-.95, -.55), (-.62, -.1), (-.62, .1), (-.9, .55), (-.6, .9)], 'tartsche': [(-1, .9), (-.3, 1), (.35, .92), (.62, .74), (.72, .5), (1, .62), (1, -.3), (.7, -.8), (0, -1.02), (-.7, -.8), (-1, -.3), (-1, .35)]}
def zonen_(art, a, b):
    """Gerade Muster als Felder aus Halbebenen (u, v, w): u·x + v·y + w ≥ 0, damit die Kanten sauber sind"""
    def bahn(u, v, K, C): K = [-9] + K + [9]; return [(C[i % len(C)], [(u, v, -K[i]), (-u, -v, K[i + 1])]) for i in range(len(K) - 1)]
    def kreuz(u, v, o, w): return [(b, [(u, v, w), (-u, -v, w)])] + [x for e in (1, -1) for x in [(b, [(e * u, e * v, -w), (-v, u, w - o), (v, -u, w + o)]), (a, [(e * u, e * v, -w), (-v, u, -w - o)]), (a, [(e * u, e * v, -w), (v, -u, -w + o)])]]
    h = .7071; return {'halb': lambda: bahn(1, 0, [0], (b, a)), 'quer': lambda: bahn(0, 1, [0], (b, a)), 'viertel': lambda: [(a if e * f > 0 else b, [(e, 0, 0), (0, f, 0)]) for e in (1, -1) for f in (1, -1)], 'balken': lambda: bahn(0, 1, [-.3, .3], (a, b)), 'pfahl': lambda: bahn(1, 0, [-.28, .28], (a, b)), 'streifen': lambda: bahn(1, 0, [-.66, -.33, 0, .33, .66], (b, a)), 'querstreifen': lambda: bahn(0, 1, [-.66, -.33, 0, .33, .66], (b, a)), 'schraeg': lambda: bahn(h, h, [-.6, -.2, .2, .6], (a, b)), 'kreuz': lambda: kreuz(1, 0, .12, .17), 'andreas': lambda: kreuz(h, h, 0, .16), 'sparren': lambda: [(c, [(e, 0, 0)] + H) for e in (1, -1) for c, H in bahn(e * .9, 1, [-.25, .2], (a, b))]}[art]()
def muster(art, c=T, c2=WEISS, c3=ROT):
    """Schildmuster: glatt halb quer viertel balken pfahl streifen querstreifen schraeg kreuz andreas sparren | ringe ring sonne rad wirbel zacken mitte flecken geflecht. Eigenes: f(r 0…1, Winkel 0…TAU ab oben, x, y) → Farbe"""
    if art in ('halb', 'quer', 'viertel', 'balken', 'pfahl', 'streifen', 'querstreifen', 'schraeg', 'kreuz', 'andreas', 'sparren'): return zonen_(art, c, c2)
    return {'glatt': lambda r, a, x, y: c, 'ringe': lambda r, a, x, y: (c, c2, c, c3)[int(min(.99, r) * 4)], 'ring': lambda r, a, x, y: c2 if .5 < r < .75 else c, 'sonne': lambda r, a, x, y: c2 if int(a / TAU * 16) % 2 and r > .4 or r < .2 else c, 'rad': lambda r, a, x, y: (c, c2, c3)[int(a / TAU * 6) % 3], 'wirbel': lambda r, a, x, y: c if int(a / TAU * 8 + r * 2.2) % 2 else c2, 'zacken': lambda r, a, x, y: c2 if r > .62 and int(a / TAU * 24) % 2 or r > .88 else c, 'flecken': lambda r, a, x, y: c2 if math.sin(x * 5.1 + 1) * math.cos(y * 4.3 + x * 2) > .25 else c, 'geflecht': lambda r, a, x, y: (c, c2)[(int(a / TAU * 24) + int(r * 6)) % 2], 'mitte': lambda r, a, x, y: c2 if r < .5 else c}[art]
def schild(k, p, form='rund', g=(.15, .15), ry=-.4, rx=-.1, farben=None, rand=STAHL2, wolb=.04, buckel=STAHL, zeichen=None, hinten=HOLZ2, biegung=0., rb=.045):
    """Schild in jeder Form: g = halbe Breite und Höhe, farben = muster(…) oder Farbe, wolb = Wölbung, biegung = um die Senkrechte gerollt (Turmschild), rand und buckel dürfen None sein, zeichen(k) malt um die Mitte (Blick +z)"""
    O = FORMEN[form]; f = farben if callable(farben) else (lambda r, a, x, y: farben or T); W, H = g; nr = q(4, 2); N = q(24, 12) if form in ('rund', 'oval') else None; U = [(math.sin(i / N * TAU), math.cos(i / N * TAU)) for i in range(N)] if N else ([((O[i][0] * (1 - t) + O[(i + 1) % len(O)][0] * t), (O[i][1] * (1 - t) + O[(i + 1) % len(O)][1] * t)) for i in range(len(O)) for t in q((0, .5), (0,))])
    Z = lambda x, y, r: wolb * (1 - min(1, r) ** 2) - biegung * abs(x) ** 2; n = len(U); pt = lambda x, y, r, o=0.: (x * W * r, y * H * r, Z(x * r, y * r, r) + o)
    with k.at(p, ry, 1, rx):
        if isinstance(farben, list):
            G = {}
            for j in range(nr):
                for i in range(n):
                    (x0, y0), (x1, y1) = U[i], U[(i + 1) % n]; r0, r1 = j / nr, (j + 1) / nr; Q = [(x0 * r1, y0 * r1), (x1 * r1, y1 * r1)] + ([(x1 * r0, y1 * r0), (x0 * r0, y0 * r0)] if j else [(0, 0)])
                    for c, H_ in farben:
                        R = Q
                        for u, v, w in H_:
                            N_ = []
                            for a_, b_ in zip(R, R[1:] + R[:1]):
                                da, db = a_[0] * u + a_[1] * v + w, b_[0] * u + b_[1] * v + w
                                if da >= -1e-9: N_.append(a_)
                                if (da > 1e-9 and db < -1e-9) or (da < -1e-9 and db > 1e-9): t = da / (da - db); N_.append((a_[0] + (b_[0] - a_[0]) * t, a_[1] + (b_[1] - a_[1]) * t))
                            R = N_
                            if len(R) < 3: break
                        if len(R) >= 3 and abs(sum(a_[0] * b_[1] - b_[0] * a_[1] for a_, b_ in zip(R, R[1:] + R[:1]))) > 1e-4: V_, F_, C_ = G.setdefault(c, ({}, [], [])); ids = [V_.setdefault((round(x, 4), round(y, 4)), len(V_)) for x, y in R]; ids = [a_ for a_, b_ in zip(ids, ids[1:] + ids[:1]) if a_ != b_]; len(ids) > 2 and (F_.append(tuple(ids[::-1])), C_.append(tint(c, 1.08 - .2 * (j + .5) / nr)))
            for c, (V_, F_, C_) in G.items(): faces(k, [(x * W, y * H, wolb * (1 - min(1, x * x + y * y)) - biegung * x * x) for x, y in V_], F_, C_, mt(c))
        else: gitter(k, [[pt(x, y, max(.02, j / nr)) for x, y in U] for j in range(nr + 1)], lambda j, i: (lambda r, x, y: (f(r, math.atan2(x, y) % TAU, x * r, y * r), 1.08 - .2 * r))((j + .5) / nr, (U[i][0] + U[(i + 1) % n][0]) / 2, (U[i][1] + U[(i + 1) % n][1]) / 2), True, (0, 0, 1)); gitter(k, [[pt(x, y, max(.02, r), -.01) for x, y in U] for r in (0, 1)], lambda j, i: (hinten, .8), True, (0, 0, -1))
        if rand: w = 1 + rb / max(W, H); gitter(k, [[pt(x, y, r, o) for x, y in U] for r, o in ((.95, .004), (w, .004), (w, -.014), (.95, -.013))], lambda j, i: (rand, (1.15, .9, .6)[j]), True, (0, 0, 1))
        if buckel: dreh(k, [buckel, buckel, tint(buckel, 1.1), tint(buckel, 1.15)], [(.05, wolb - .006), (.05, wolb + .006), (.038, wolb + .02), (.018, wolb + .032), (0, wolb + .034)], 16, mt(buckel), r=(PI / 2, 0, 0), g=(.85, 1.2)); q(1, 0) and [kugel(k, tint(buckel, 1.15), (x * W * .97, y * H * .97, Z(x, y, .97) + .006), .006, 5) for x, y in U[::3]]
        if zeichen:
            with k.at((0, 0, wolb + .004)), wichtig(k): zeichen(k)
def zulu_schild(k, p, c=WEISS, c2=T, ry=-.4, g=(.11, .24)): schild(k, p, 'zulu', g, ry, 0, muster('flecken', c, c2), None, .03, None); [rohr(k, LED2, [(p[0], p[1] - g[1] * 1.25, p[2] - .02, .007, .007), (p[0], p[1] + g[1] * 1.25, p[2] - .02, .007, .007)], 6, 1), kugel(k, FELL_BRAUN, (p[0], p[1] + g[1] * 1.28, p[2] - .02), (.014, .03, .014), 7)]      # langer Fellschild mit Stock
def flechtschild(k, p, g=(.13, .2), ry=-.4, c=STROH, rand=T): schild(k, p, 'eck', g, ry, -.05, muster('geflecht', c, tint(c, .7)), rand, .012, None, biegung=.03)      # Perser, Babylonier
def pelta(k, p, r=.14, ry=-.4, c=T, c2=WEISS): schild(k, p, 'mond', (r, r), ry, -.1, muster('mitte', c, c2), LED, .02, None)
def scutum(k, p, w=.95, h=.235, ry=-.3, rx=0., R=.178, oval=False):
    """Großer gewölbter Schild: Spielerfarbe, Messingrand, Buckel, Adlerschwingen und Blitze"""
    nu, nv = q(12, 6), q(6, 2); kante = lambda u, v: (1 - .3 * abs(v) ** 2.6) if oval else 1 - .05 * abs(v) ** 6
    def P(u, v, o=0.): a = u * w * kante(u, v); return (math.sin(a) * (R + o), v * h * (1 - (.05 if not oval else .1) * abs(u) ** 4), math.cos(a) * (R + o) - R)
    with k.at(p, ry, 1, rx), wichtig(k):
        for c, o, hinten in ((T, .0, False), (HOLZ2, -.012, True)):
            V = [P(-1 + 2 * i / nu, -1 + 2 * j / nv, o) for j in range(nv + 1) for i in range(nu + 1)]; F = [(j * (nu + 1) + i, j * (nu + 1) + i + 1, (j + 1) * (nu + 1) + i + 1, (j + 1) * (nu + 1) + i) for j in range(nv) for i in range(nu)]; F = [f[::-1] for f in F] if hinten else F; faces(k, V, F, [tuple(x * (.82 + .26 * (i // nu) / nv) for x in rgb(c)) for i in range(len(F))], mt(c))
        L = [(-1 + 2 * i / 6, -1) for i in range(6)] + [(1, -1 + 2 * i / 4) for i in range(4)] + [(1 - 2 * i / 6, 1) for i in range(6)] + [(-1, 1 - 2 * i / 4) for i in range(5)]; n = len(L); V, F, C = [], [], []                # Rand: kantiges Band rundum
        for u, v in L: e = 1.0; a, b, c_, d = P(u * .93, v * .955, .007), P(u * 1.03, v * 1.025, .006), P(u * 1.03, v * 1.025, -.017), P(u * .93, v * .955, -.016); V += [a, b, c_, d]
        for i in range(n - 1):
            for j in range(4): F.append((i * 4 + j, i * 4 + (j + 1) % 4, i * 4 + 4 + (j + 1) % 4, i * 4 + 4 + j)); C.append(tuple(x * (1.1, .95, .6, .5)[j] for x in rgb(GOLD)))
        A, B, D = (Vector(V[F[0][i]]) for i in (0, 1, 2)); F = [f[::-1] for f in F] if (B - A).cross(D - A).z < 0 else F; faces(k, V, F, C)
        def zier(Q, c=GOLD, o=.006):                                                                                         # Zierfläche aus Vierecken (u, v) auf der Wölbung
            for a in Q: V = [P(u, v, o) for u, v in a]; A, B, D = map(Vector, V[:3]); f = tuple(range(len(V))); faces(k, V, [f if (B - A).cross(D - A).z > 0 else f[::-1]], [rgb(c)])
        zier([[(-.045, s * .26), (.045, s * .26), (.045, s * .84), (-.045, s * .84)] for s in (1, -1)])
        for s in (1, -1):
            for t in (1, -1): zier([[(s * (.2 + .2 * i), t * (.06 + .11 * j + .07 * i)), (s * (.4 + .2 * i), t * (.13 + .11 * j + .07 * i)), (s * (.4 + .2 * i), t * (.13 + .11 * j + .07 * i + .065 * (1 - i / 3.2))), (s * (.2 + .2 * i), t * (.06 + .11 * j + .07 * i + .075 * (1 - i / 4)))] for j in range(3) for i in range(3 - j if j else 3)])
            q(1, 0) and zier([[(s * .12, t * .5), (s * .2, t * .5), (s * .34, t * .68), (s * .24, t * .68)] for t in (1, -1)] + [[(s * .2, t * .64), (s * .34, t * .64), (s * .5, t * .86), (s * .46, t * .86)] for t in (1, -1)])
        dreh(k, [GOLD, GOLD, STAHL, STAHL, STAHL], [(.058, .002), (.058, .01), (.043, .013), (.036, .034), (.018, .047), (0, .05)], 18, r=(PI / 2, 0, 0), g=(.9, 1.2))
def gladius(k, H, L=.27, c=GOLD, an=.72):
    with k.at(H, 0, 1, an):
        with k.at((0, 0, 0), PI / 2), fern_fest(k): platte(k, STAHL, [(0, L + .07), (-.022, L + .015), (-.019, L * .6), (-.023, .055), (.023, .055), (.019, L * .6), (.022, L + .015)], .013, wolb=.004, c2=0xf2f5f8); platte(k, c, [(-.036, .038), (.036, .038), (.036, .058), (-.036, .058)], .03)
        with fern_fest(k): rohr(k, HOLZ2, [(0, -.045, 0, .013, .013), (0, 0, 0, .0155, .0155), (0, .04, 0, .013, .013)], 9, 2)
        kugel(k, c, (0, -.058, 0), .021, 10)
def hasta(k, H, L=1.06, tief=.3):
    b = schaft(k, H, L, tief, HOLZ, .0135)
    with k.at(tuple(b), 0, 1, .1):
        dreh(k, GOLD, [(.014, -.05), (.02, -.045), (.017, .01), (.01, .03)], 10)
        with fern_fest(k): platte(k, STAHL, [(0, .2), (-.02, .11), (-.03, .05), (-.016, .012), (.016, .012), (.03, .05), (.02, .11)], .015, wolb=.005, c2=0xf2f5f8)
        dreh(k, T, [(.016, -.12), (.0215, -.115), (.0215, -.07), (.016, -.065)], 10, 't')
# ====================================================================== Waffen: alle (k, H), H = Mitte der Faust; im Arm-Teil aufrufen. Ruhelage zeigt nach oben, pose.js dreht
def griff(k, c=LED2, knauf=None, l=.045, r=.0145):
    with fern_fest(k): rohr(k, c, [(0, -l, 0, r * .9, r * .9), (0, 0, 0, r * 1.05, r * 1.05), (0, .04, 0, r * .9, r * .9)], 8, 1)
    knauf and kugel(k, knauf, (0, -l - .012, 0), .019, 9)
KLINGEN = {'gerade': [(0, 1.), (-.05, .93), (-.062, .2), (.062, .2), (.05, .93)], 'breit': [(0, 1.), (-.1, .84), (-.072, .5), (-.085, .2), (.085, .2), (.072, .5), (.1, .84)], 'blatt': [(0, 1.), (-.06, .88), (-.105, .66), (-.05, .36), (-.06, .2), (.06, .2), (.05, .36), (.105, .66), (.06, .88)], 'saebel': [(-.24, 1.), (-.1, .8), (-.03, .5), (-.035, .2), (.045, .2), (.055, .5), (-.01, .78), (-.13, .95)], 'krumm': [(-.42, .98), (-.2, .84), (-.02, .55), (-.03, .2), (.05, .2), (.1, .55), (-.02, .82), (-.2, .96)], 'sichel': [(-.1, 1.), (.04, .96), (.16, .78), (.1, .58), (-.03, .5), (-.04, .2), (.04, .2), (.03, .44), (.2, .54), (.27, .78), (.14, 1.02)], 'katana': [(-.12, 1.), (-.05, .7), (-.03, .2), (.035, .2), (.02, .7), (-.06, .97)], 'hauer': [(-.03, 1.), (-.12, .86), (-.14, .7), (-.04, .45), (-.04, .2), (.05, .2), (.05, .96)], 'degen': [(0, 1.), (-.018, .95), (-.024, .2), (.024, .2), (.018, .95)], 'dolch': [(0, 1.), (-.12, .6), (-.13, .25), (.13, .25), (.12, .6)]}
def schwert(k, H, L=.42, art='gerade', c=STAHL, parier=None, griff_=LED2, an=.72, dick=.014, seite=1):
    """Hiebwaffe: art aus KLINGEN (gerade breit blatt saebel krumm sichel katana hauer degen dolch), L = Länge ab Faust, an = Neigung nach vorn (.72 bleibt im Blickfeld und geht nicht durch den Kopf)"""
    z = parier or GOLD
    with k.at(H, 0, 1, an):
        griff(k, griff_, z if art not in ('katana', 'krumm') else None, .06 if art != 'katana' else .09)
        with k.at((0, 0, 0), PI / 2 * seite), fern_fest(k): platte(k, c, [(x * L, y * L) for x, y in KLINGEN[art]], dick, wolb=.004, c2=0xf2f5f8 if c == STAHL else tint(c, 1.3)); art == 'katana' and rohr(k, z, [(0, .046, 0, .03, .026), (0, .056, 0, .03, .026)], 10, 1); art not in ('katana', 'dolch') and platte(k, z, [(-.045, .04), (.045, .04), (.05, .056), (-.05, .056)], .024)
        if art in ('saebel', 'degen', 'krumm'): rohr(k, z, [(0, -.055, .0, .006, .006), (0, -.03, .04, .006, .01), (0, .03, .04, .006, .01), (0, .05, .01, .006, .006)], 6, 2, up=(1, 0, 0))      # Bügel vor den Fingern
def zweihaender(k, H, L=.66, c=STAHL): schwert(k, H, L, 'gerade', c, None, LED2, .5, .016)
AEXTE = {'bart': [(-.02, .05), (-.02, -.035), (.06, -.05), (.1, -.12), (.15, -.06), (.155, .03), (.13, .09), (.06, .045)], 'breit': [(-.02, .05), (-.02, -.05), (.05, -.05), (.12, -.13), (.17, -.05), (.17, .05), (.12, .13), (.05, .05)], 'tomahawk': [(-.05, .02), (-.05, -.015), (.02, -.02), (.08, -.05), (.1, .0), (.095, .05), (.02, .025)], 'bardiche': [(-.018, .12), (-.018, -.1), (.02, -.1), (.05, -.2), (.1, -.1), (.12, .05), (.1, .17), (.04, .24), (.03, .12)], 'hacke': [(-.02, .03), (-.02, -.02), (.06, -.02), (.16, -.07), (.1, .02)]}
def axt(k, H, L=.34, art='bart', c=STAHL, stiel=HOLZ, an=.55, doppel=False, s=1., tief=.1, band=T):
    """Axt: art bart | breit | tomahawk | bardiche | hacke, doppel = zweite Schneide"""
    with k.at(H, 0, 1, an):
        with fern_fest(k): rohr(k, stiel, [(0, -tief, 0, .0125, .0125), (0, L * .5, 0, .0145, .0145), (0, L + .03, 0, .013, .013)], 8, 1, 'v', (.8, 1.1))
        band and rohr(k, band, [(0, L - .1, 0, .017, .017), (0, L - .075, 0, .0175, .0175)], 8, 1, mt(band))
        with k.at((0, L, 0), -PI / 2), fern_fest(k): [platte(k, c, [(x * e * s, y * s) for x, y in AEXTE[art]], .018, wolb=.003, c2=0xf2f5f8 if c == STAHL else tint(c, 1.3)) for e in ((1, -1) if doppel else (1,))]
def keule(k, H, L=.3, art='kolben', c=STAHL2, stiel=HOLZ, an=.6, tief=.08):
    """Schlagwaffe: kolben (Flügel) | stachel (Morgenstern) | stein | knauf (Iwisa) | macuahuitl (Obsidian) | kanabo | hammer | kriegsflegel"""
    with k.at(H, 0, 1, an):
        if art == 'macuahuitl': platte(k, stiel, [(-.02, -.07), (.02, -.07), (.022, .08), (.05, .12), (.055, L + .1), (-.055, L + .1), (-.05, .12), (-.022, .08)], .03, r=(0, PI / 2, 0)); [platte(k, 0x2a2a33, [(-.013, 0), (.013, 0), (.016, .032), (-.016, .032)], .012, (0, .135 + i * (L - .05) / 4, s * .056), (0, 0, 0)) for i in range(5) for s in (1, -1)]; platte(k, T, [(-.02, -.022), (.02, -.022), (.02, .022), (-.02, .022)], .036, (0, .17, 0), (0, PI / 2, 0), m='t'); return
        if art == 'kanabo': dreh(k, [stiel, LED2, c, c], [(.012, -tief), (.015, .05), (.018, .1), (.036, L + .12), (0, L + .135)], 8, g=(.9, 1.2)); [kugel(k, STAHL, (math.sin(a) * (.02 + .004 * j), .14 + j * .05, math.cos(a) * (.02 + .004 * j)), .008, 5) for j in range(q(5, 2)) for a in [(i + .5 * (j % 2)) / 4 * TAU for i in range(4)]]; return
        with fern_fest(k): rohr(k, stiel, [(0, -tief, 0, .0125, .0125), (0, L, 0, .0135, .0135)], 8, 1, 'v', (.8, 1.1))
        rohr(k, LED2, [(0, -.035, 0, .0165, .0165), (0, .045, 0, .0165, .0165)], 8, 1)
        if art == 'kolben': dreh(k, c, [(.016, L - .03), (.022, L), (.018, L + .06), (0, L + .085)], 10); [platte(k, tint(c, 1.15), [(.01, -.035), (.05, -.008), (.05, .018), (.01, .045)], .012, (0, L + .02, 0), (0, a, 0)) for a in [i / 6 * TAU for i in range(6)]]
        if art == 'stachel': kugel(k, c, (0, L + .03, 0), .044, 12); [dreh(k, tint(c, 1.3), [(.011, .036), (0, .068)], 5, p=(0, L + .03, 0), r=(a, b, 0)) for a, b in ((0, 0), (1.57, 0), (1.57, 1.57), (1.57, 3.14), (1.57, 4.71), (.8, .8), (.8, 2.4), (.8, 3.9), (.8, 5.5))]
        if art == 'stein': kugel(k, c, (0, L + .01, 0), (.036, .04, .058), 9); rohr(k, LED, [(0, L - .02, 0, .038, .026), (0, L + .04, 0, .038, .026)], 8, 1)
        if art == 'knauf': kugel(k, stiel, (0, L + .02, 0), .046, 12)
        if art == 'hammer': platte(k, c, [(-.035, -.035), (.035, -.035), (.035, .035), (-.035, .035)], .13, (0, L + .01, 0)); rohr(k, GOLD, [(0, L - .04, 0, .018, .018), (0, L - .025, 0, .018, .018)], 8, 1)
        if art == 'kriegsflegel': dreh(k, STAHL2, [(.018, L - .05), (.021, L - .04), (.021, L + .005), (.01, L + .02)], 10); strang(k, EISEN, [(0, L + .01, 0), (.004, L + .035, .03), (.01, L + .02, .055)], .009, 6); rohr(k, HOLZ2, [(.01, L + .02, .055, .018, .018), (.014, L - .04, .075, .03, .03), (.02, L - .2, .1, .032, .032), (.022, L - .225, .104, .02, .02)], 9, 1, 'v', (1.1, .85)); [rohr(k, EISEN, [(.014 + i * .003, L - .05 - i * .07, .077 + i * .011, .034, .034), (.0145 + i * .003, L - .066 - i * .07, .08 + i * .011, .034, .034)], 9, 1) for i in range(3)]; [dreh(k, 0xe6eaee, [(.01, .028), (0, .056)], 5, p=(.016 + i * .003, L - .09 - i * .05, .084 + i * .008), r=(1.57, a + i, 0)) for i in range(q(3, 1)) for a in (0, 1.57, 3.14, 4.71)]
SPITZEN = {'blatt': [(0, .17), (-.026, .06), (-.019, .018), (0, .004), (.019, .018), (.026, .06)], 'breit': [(0, .22), (-.042, .1), (-.03, .03), (0, .004), (.03, .03), (.042, .1)], 'lang': [(0, .26), (-.016, .2), (-.02, .05), (0, .004), (.02, .05), (.016, .2)], 'widerhaken': [(0, .17), (-.02, .09), (-.045, .02), (-.012, .05), (0, .004), (.012, .05), (.045, .02), (.02, .09)], 'fluegel': [(0, .2), (-.03, .09), (-.014, .03), (-.05, .024), (-.05, .008), (0, .0), (.05, .008), (.05, .024), (.014, .03), (.03, .09)], 'partisane': [(0, .24), (-.03, .12), (-.032, .07), (-.075, .1), (-.045, .03), (0, .0), (.045, .03), (.075, .1), (.032, .07), (.03, .12)], 'nadel': [(0, .2), (-.011, .04), (-.01, 0), (.01, 0), (.011, .04)],
           'naginata': [(-.1, .3), (-.03, .2), (-.014, .1), (-.016, 0), (.018, 0), (.02, .12), (-.02, .24)], 'glefe': [(-.02, .28), (-.02, 0), (.018, 0), (.05, .1), (.045, .2)], 'guandao': [(-.02, .3), (-.03, .14), (-.06, .16), (-.022, .05), (-.016, 0), (.016, 0), (.03, .05), (.1, .1), (.105, .2), (.05, .3)], 'sense': [(-.02, .02), (-.02, .05), (.1, .1), (.22, .08), (.3, .0), (.2, .045), (.1, .055), (.02, 0)], 'bardiche': [(-.018, .2), (-.018, -.1), (.02, -.1), (.05, -.2), (.1, -.1), (.12, .05), (.1, .17), (.04, .28), (.03, .2)]}
def stange(k, H, art='blatt', L=.92, tief=.27, c=STAHL, holz=HOLZ, r=.0125, band=T, s=1., quaste=None, lehn=.1):
    """Speer und Stangenwaffe: art aus SPITZEN, dazu dreizack | gabel | hellebarde. band = Tuch am Schaft, quaste = Büschel unter der Spitze (auch T)"""
    if art == 'hellebarde': hellebarde(k, H); return
    b = schaft(k, H, L, tief, holz, r, lehn)
    with k.at(tuple(b), 0, 1, lehn):
        dreh(k, STAHL2 if c == STAHL else tint(c, .8), [(r * 1.15, -.05), (r * 1.5, -.045), (r * 1.3, .01), (r * .8, .03)], 9); hell = 0xf2f5f8 if c == STAHL else tint(c, 1.3)
        if art in ('dreizack', 'gabel'):
          with fern_fest(k):
            rohr(k, c, [(-.072, .05, 0, .008, .008), (-.045, .015, 0, .01, .01), (0, .004, 0, .012, .012), (.045, .015, 0, .01, .01), (.072, .05, 0, .008, .008)], 7, 2); [(rohr(k, c, [(x, .02 if not x else .045, 0, .009, .009), (x, h, 0, .0075, .0075)], 7, 1), platte(k, c, [(0, .07), (-.02, .0), (0, .012), (.02, 0)], .012, (x, h - .012, 0), wolb=.003, c2=hell)) for x, h in (((-.072, .15), (0, .19), (.072, .15)) if art == 'dreizack' else ((-.072, .17), (.072, .17)))]
        elif art in ('naginata', 'glefe', 'guandao', 'sense', 'bardiche'):
            with k.at((0, 0, 0), -PI / 2), fern_fest(k): platte(k, c, [(x * s, y * s) for x, y in SPITZEN[art]], .015, wolb=.004, c2=hell)
        else:
          with fern_fest(k): platte(k, c, [(x * s, y * s) for x, y in SPITZEN[art]], .015, wolb=.005, c2=hell)
        band and dreh(k, band, [(r * 1.35, -.11), (r * 1.75, -.105), (r * 1.75, -.07), (r * 1.35, -.065)], 9, mt(band)); quaste and rohr(k, quaste, [(0, -.03, 0, .014, .014), (0, -.055, 0, .03, .03), (0, -.1, .004, .034, .034), (0, -.135, .008, .02, .02)], 11, 2, mt(quaste), (1.1, .75), fold=lambda t, h: 1 + .12 * t * math.cos(h * 5))
def wimpel(k, b, c=T, l=.2, h=.1, an=.1):
    """Lanzenwimpel an der Stangenspitze b, weht nach hinten"""
    with k.at(tuple(b), 0, 1, an): tuch(k, c, lambda u, v: (.012 * math.sin(u * 5), -.03 - h * v - (.5 - v) * h * u * .9 * 1 - .0, -.01 - l * u), 5, 2)
def wurfspeere(k, H, n=3, L=.7): [stange(k, (H[0] + (i - 1) * .016, H[1] + .01 * i, H[2] + (i % 2) * .018), 'nadel', L - i * .05, .28, band=None, lehn=.08 + .03 * i) for i in range(n)]
def sarissa(k, H): stange(k, H, 'blatt', 1.35, .36, r=.014, holz=HOLZ2)
def rueckbogen(k, H, L=.31, c=ROT, horn=GOLD, z=0.):
    """Kurzer Reflexbogen (Steppe, Orient): Enden schwingen nach vorn"""
    with k.at(H, 0, 1, 0, .2):
        with fern_fest(k): rohr(k, c, [(0, -L, .0, .006, .006), (0, -L * .92, -.055, .009, .008), (0, -L * .65, -.055, .0155, .012), (0, -L * .32, .012, .0165, .0135), (0, 0, -.006, .0145, .0145), (0, L * .32, .012, .0165, .0135), (0, L * .65, -.055, .0155, .012), (0, L * .92, -.055, .009, .008), (0, L, .0, .006, .006)], 9, 3, up=(1, 0, 0))
        rohr(k, WEISS, [(0, -L * .92, -.06, .0028, .0028), (0, L * .92, -.06, .0028, .0028)], 5, 1, up=(1, 0, 0)); [kugel(k, horn, (0, e * L, .004), .011, 8) for e in (1, -1)]; rohr(k, horn, [(0, -.032, -.004, .018, .018), (0, .032, -.004, .018, .018)], 9, 1, up=(1, 0, 0))
def pfeil(k, H, feder=WEISS):
    with fern_fest(k): rohr(k, HOLZ, [(H[0] + .01, H[1], H[2] - .03, .005, .005), (H[0] - .2, H[1] + .014, H[2] + .28, .005, .005)], 6, 1)      # aufgelegter Pfeil in der rechten Hand, zum Bogen links
GEWEHR = dict(muskete=(.56, .0125, .7), buechse=(.5, .0155, .62), karabiner=(.36, .0125, .7), jezail=(.66, .0105, .55), lunte=(.5, .0165, .62), repetier=(.46, .013, .5), donner=(.34, .0135, .6), fernrohr=(.56, .013, .7))
def gewehr(k, H, art='muskete', holz=HOLZ2, z=None, lauf=LAUF, bajonett=False, L=None):
    """Feuerwaffe in der Haltung GEWEHR_R: muskete | buechse (kurz, dick) | karabiner | jezail (lang, geschwungener Kolben) | lunte (Luntenschloss) | repetier (Messingkasten, Bügel) | donner (Trichter) | fernrohr. z = Beschlagfarbe"""
    z = z or GOLD; L0, r, vs = GEWEHR[art]; L = L or L0
    with k.at(H):
        if art == 'jezail': rohr(k, holz, [(0, -.075, -.15, .012, .03), (0, -.05, -.135, .013, .03), (0, -.02, -.08, .013, .018), (0, 0, -.01, .0175, .019), (0, .002, .2, .017, .0165), (0, .004, L * vs, .0145, .014)], 10, 2, up=(0, 1, 0))
        else: rohr(k, holz, [(0, -.032, -.152, .0145, .04), (0, -.026, -.11, .0155, .033), (0, -.008, -.045, .0155, .019), (0, 0, .03, .0195, .022), (0, .001, .16, .0185, .019), (0, .003, L * vs, .016, .0155)], 10, 2, up=(0, 1, 0)); rohr(k, z, [(0, -.033, -.158, .0125, .037), (0, -.032, -.148, .0155, .042)], 9, 1, up=(0, 1, 0))
        rohr(k, lauf, [(0, .022, .015, r * 1.25, r * 1.25), (0, .022, L * .5, r, r), (0, .022, L - .012, r * .92, r * .92), (0, .022, L, r * .92, r * .92)] if art != 'donner' else [(0, .022, .015, r * 1.2, r * 1.2), (0, .022, L * .75, r, r), (0, .022, L, r * 2.4, r * 2.4)], 9, 1, up=(0, 1, 0)); kugel(k, 0x15110f, (0, .022, L), (r * (.6 if art != 'donner' else 1.9), r * (.6 if art != 'donner' else 1.9), .004), 7)
        [rohr(k, z, [(0, .011, t, .0195, .0255), (0, .011, t + .014, .0195, .0255)], 9, 1, up=(0, 1, 0)) for t in q((L * .34, L * vs - .02), (L * vs - .02,))]
        if art == 'repetier': platte(k, z, [(-.05, -.026), (.05, -.026), (.05, .03), (-.05, .03)], .042, (0, .006, .025), (0, PI / 2, 0)); rohr(k, lauf, [(0, -.002, .07, .011, .011), (0, -.002, L * .9, .011, .011)], 8, 1, up=(0, 1, 0)); strang(k, lauf, [(0, -.02, .03), (0, -.055, .02), (0, -.055, -.035), (0, -.02, -.045)], .006, 5, up=(1, 0, 0))
        else:
            q(1, 0) and strang(k, z, [(0, -.018, .03), (0, -.04, .012), (0, -.018, -.022)], .0045, 5, up=(1, 0, 0)); platte(k, tint(lauf, 1.3) if art != 'lunte' else lauf, [(-.032, -.01), (.03, -.01), (.03, .012), (-.024, .014)], .01, (.018, .012, .015), (0, PI / 2, 0)); rohr(k, lauf, [(.021, .02, -.004, .006, .006), (.022, .044, -.012, .007, .006), (.021, .05, .008, .005, .005)], 6, 1, up=(1, 0, 0))
            if art == 'lunte': strang(k, 0xd9c79a, [(.022, .05, .008), (.045, .04, -.03), (.04, -.01, -.06), (.03, -.07, -.05)], .005, 5); kugel(k, GLUT, (.0215, .054, .012), .0085, 6, 'g')
        if art == 'fernrohr': rohr(k, z, [(0, .052, -.02, .0125, .0125), (0, .052, .15, .0125, .0125)], 9, 1, up=(0, 1, 0))
        if bajonett: rohr(k, STAHL2, [(0, .022, L - .045, .016, .016), (0, .022, L - .01, .016, .016)], 8, 1, up=(0, 1, 0)); platte(k, 0xe6eaee, [(-.011, 0), (.011, 0), (.009, .17), (0, .215), (-.009, .17)], .009, (.004, .012, L - .02), (PI / 2, 0, 0), wolb=.003)
def pistole(k, H, an=0., L=.17, holz=HOLZ2, z=None):
    z = z or GOLD
    with k.at(H, 0, 1, an): rohr(k, holz, [(0, -.05, -.02, .014, .018), (0, -.01, 0, .0125, .015), (0, .016, .03, .014, .014), (0, .018, L * .7, .012, .012)], 8, 2, up=(1, 0, 0)); kugel(k, z, (0, -.058, -.024), (.018, .014, .02), 8); rohr(k, LAUF, [(0, .032, .01, .0115, .0115), (0, .032, L, .0105, .0105)], 8, 1, up=(0, 1, 0)); kugel(k, 0x15110f, (0, .032, L), (.006, .006, .003), 6); rohr(k, LAUF, [(.014, .03, .01, .005, .005), (.015, .05, .0, .006, .005)], 5, 1)
def blasrohr(k, H, L=.62, c=STROH, band=T):
    """Blasrohr vor dem Mund, Haltung 'blasrohr'"""
    x, y, z = H; rohr(k, c, [(-SX, y + .004, z - .08, .0165, .0165), (x, y, z, .0135, .0135), (x, y - .01, z + L, .0125, .0125)], 8, 1, up=(0, 1, 0)); [rohr(k, band, [(x, y - .01 * t, z + L * t, .0165, .0165), (x, y - .01 * t, z + L * t + .03, .0165, .0165)], 8, 1, mt(band), up=(0, 1, 0)) for t in (.35, .9)]
def granate(k, H, r=.034, c=0x34323a, glut=True):
    """Eisenkugel mit brennender Lunte"""
    x, y, z = H[0], H[1] + .012, H[2] + .03
    with wichtig(k): kugel(k, c, (x, y, z), r, 14, g=(.9, 1.5)); glut and kugel(k, GLUT, (x + .024, y + r + .034, z + .012), .012, 7, 'g')
    dreh(k, GOLD, [(.012, 0), (.012, .012), (0, .014)], 8, p=(x, y + r * .94, z)); strang(k, 0xd9c79a, [(x, y + r, z), (x + .008, y + r + .02, z + .004), (x + .02, y + r + .03, z + .01)], .0045, 5)
def topf(k, H, c=0xc2703e, band=T, r=.048):
    """Brandtopf aus Ton mit Tuch und Flamme"""
    x, y, z = H[0], H[1] + .005, H[2] + .035; dreh(k, [c, c, band, c, c, c], [(0, -r), (r * .7, -r * .95), (r * 1.05, -r * .1), (r * 1.02, r * .25), (r * .55, r * .8), (r * .62, r * 1.02), (r * .4, r * 1.04)], 14, mt(c), (x, y, z), g=(.8, 1.1)) if band != T else (dreh(k, c, [(0, -r), (r * .7, -r * .95), (r * 1.05, -r * .1), (r * 1.02, r * .25), (r * .55, r * .8), (r * .62, r * 1.02), (r * .4, r * 1.04)], 14, 'v', (x, y, z), g=(.8, 1.1)), dreh(k, T, [(r * 1.07, -r * .12), (r * 1.1, -r * .1), (r * 1.07, r * .22), (r * 1.0, r * .24)], 14, 't', (x, y, z))); dreh(k, WEISS, [(r * .5, r * .9), (r * .36, r * 1.25), (0, r * 1.35)], 9, p=(x, y, z)); flamme(k, (x + .004, y + r * 1.25, z), .6)
def flamme(k, p, s=1.): x, y, z = p; rohr(k, GLUT, [(x, y, z, .012 * s, .012 * s), (x, y + .03 * s, z, .026 * s, .026 * s), (x + .006 * s, y + .065 * s, z - .004, .016 * s, .016 * s), (x + .01 * s, y + .1 * s, z - .008, .002, .002)], 8, 2, 'g', (1.15, .8)); q(1, 0) and rohr(k, 0xfff0a0, [(x, y + .004, z + .012 * s, .008 * s, .008 * s), (x, y + .03 * s, z + .016 * s, .014 * s, .014 * s), (x + .003, y + .058 * s, z + .01 * s, .002, .002)], 7, 2, 'g')
def fackel(k, H, L=.24): b = schaft(k, H, L, .09, HOLZ2, .0125); rohr(k, LED2, [(*(b + Vector((0, -.04, -.004))), .018, .018), (*b, .024, .024)], 8, 1); flamme(k, tuple(b), 1.)
def pulverfass(k, p=(0, .33, .2), r=.088, h=.19, c=0xa4713c, reif_=STAHL2, band=T, lunte=True, rx=0., rz=0.):
    """Fass mit Reifen, Band in Spielerfarbe und glimmender Lunte (Sprengmeister trägt es vor dem Bauch, pose 'fass')"""
    with k.at(p, 0, 1, rx, rz):
        dreh(k, [tint(c, .6), c, c, c, c, tint(c, 1.15)], [(0, -h / 2 + .01), (r * .82, -h / 2), (r * .96, -h * .22), (r, 0), (r * .96, h * .22), (r * .82, h / 2), (0, h / 2 - .01)], 18, defo=lambda a, R, y: (R * (1 + .012 * math.cos(a * 14)), y)); [dreh(k, reif_, [(r * a, y - .009), (r * a + .006, y - .007), (r * b_ + .006, y + .007), (r * b_, y + .009)], 18) for y, a, b_ in ((-h * .36, .885, .91), (h * .36, .91, .885))]; band and dreh(k, band, [(r * .985, -h * .15), (r * 1.03, -h * .13), (r * 1.03, h * .13), (r * .985, h * .15)], 18, mt(band))
        if lunte: kugel(k, 0x3a2a1e, (.03, h / 2, .0), (.018, .01, .018), 8); strang(k, 0xd9c79a, [(.03, h / 2, 0), (.05, h / 2 + .04, .0), (.085, h / 2 + .03, .02), (.11, h / 2 + .05, .04)], .007, 6); kugel(k, GLUT, (.115, h / 2 + .055, .043), .019, 8, 'g')
def horn(k, H, c=ELFEN, z=None, s=1.):
    """Signalhorn, Trichter nach vorn oben"""
    z = z or GOLD; x, y, w = H; rohr(k, c, [(x + .02, y - .02 * s, w - .05 * s, .007, .007), (x + .004, y - .012 * s, w, .014 * s, .014 * s), (x - .004, y + .025 * s, w + .06 * s, .022 * s, .022 * s), (x - .008, y + .085 * s, w + .095 * s, .034 * s, .034 * s)], 11, 3, 'v', (.8, 1.1), up=(1, 0, 0)); rohr(k, z, [(x - .0078, y + .08 * s, w + .093 * s, .036 * s, .036 * s), (x - .009, y + .096 * s, w + .1 * s, .04 * s, .04 * s)], 11, 1, up=(1, 0, 0)); 
    with wichtig(k): kugel(k, 0x1c1410, (x - .009, y + .094 * s, w + .0985 * s), (.03 * s, .012 * s, .03 * s), 9)
def trommel(k, p=(0, .3, .17), r=.08, h=.1, c=T, rand=GOLD, rx=.35):
    with k.at(p, 0, 1, rx): dreh(k, c, [(r, -h / 2), (r, h / 2)], 18, mt(c)); [dreh(k, rand, [(r, y - .01), (r + .008, y - .008), (r + .008, y + .008), (r, y + .01)], 18) for y in (-h / 2, h / 2)]; dreh(k, WEISS, [(r * .98, h / 2 + .004), (0, h / 2 + .006)], 18)
def amphore(k, p=(0, .31, .2), r=.085, h=.2, c=0xc2703e, band=T, lunte=True):
    """Bauchiger Krug mit Brandsatz statt Pulverfass (pose 'fass')"""
    with k.at(p):
        dreh(k, [tint(c, .7), c, c, c, c, tint(c, 1.15), c, c], [(0, -h * .55), (r * .45, -h * .55), (r * .95, -h * .16), (r, h * .08), (r * .8, h * .34), (r * .42, h * .5), (r * .5, h * .62), (r * .34, h * .62)], 18, g=(.85, 1.12)); band and dreh(k, band, [(r * .985, -h * .1), (r * 1.04, -h * .07), (r * 1.05, h * .1), (r * 1.0, h * .13)], 18, mt(band)); [rohr(k, tint(c, 1.1), [(s * r * .42, h * .55, 0, .011, .011), (s * r * .85, h * .56, 0, .012, .012), (s * r * .86, h * .3, 0, .011, .011)], 7, 2, up=(0, 0, 1)) for s in (1, -1)]
        if lunte:
            kugel(k, WEISS, (0, h * .62, 0), (r * .36, .014, r * .36), 9); strang(k, 0xd9c79a, [(.0, h * .64, 0), (.03, h * .64 + .04, .0), (.07, h * .64 + .03, .015), (.09, h * .64 + .05, .02)], .0075, 6)
            with wichtig(k): kugel(k, GLUT, (.093, h * .64 + .057, .022), .019, 8, 'g')
def netz(k, H, c=0xcdb684):
    """Wurfnetz, hängt aus der linken Faust, mit Bleigewichten"""
    x, y, z = H; n, m_ = q(8, 5), q(5, 3); P = lambda i, j: (x + math.sin(i / n * TAU) * (.012 + .062 * (j / m_) ** .8), y - .03 - .27 * j / m_, z + .01 + math.cos(i / n * TAU) * (.012 + .05 * (j / m_) ** .8))
    [strang(k, c, [P(i + (j % 2) * .5 * e, j) for j in range(m_ + 1)], .0055, 4) for i in range(n) for e in q((1, -1), (1,))]; [strang(k, c, [P(i, j) for i in range(n + 1)], .006, 4, up=(0, 1, 0)) for j in q((3, 5), (3,))]; [kugel(k, STAHL2, P(i, m_), .0125, 6) for i in range(n)]; kugel(k, c, (x, y + .035, z + .005), (.03, .02, .03), 8)
# ---------- Heiler ----------
def heilstab(k, H, L=.62, art='licht', holz=HOLZ, z=None):
    """Stab des Heilers mit dem grünen Licht, an dem man ihn erkennt: licht | schlange | krumm | ast | kreuz"""
    z = z or GOLD; b = schaft(k, H, L, .24, holz, .0145, .06); x, y, w = b
    if art == 'schlange': rohr(k, 0x6f9a3c, [(x + math.sin(i * 1.15) * .026, y - .36 + i * .035, w - .02 + math.cos(i * 1.15) * .026, .009 + .002 * (i > 3), .009 + .002 * (i > 3)) for i in range(11)] + [(x + .03, y + .03, w + .04, .012, .01)], 7, 2, 'v', (.85, 1.2))
    if art == 'krumm': rohr(k, z, [(x, y - .02, w, .014, .014), (x, y + .06, w, .014, .014), (x, y + .13, w + .03, .013, .013), (x, y + .13, w + .085, .012, .012), (x, y + .08, w + .1, .012, .012)], 8, 3, up=(1, 0, 0))
    if art == 'ast': [rohr(k, holz, [(x, y - .03, w, .013, .013), (x + s * .035, y + .03, w, .011, .011), (x + s * .05, y + .1, w, .006, .006)], 7, 2) for s in (1, -1)]; [platte(k, 0x7fb04a, [(0, -.01), (.016, .016), (0, .05), (-.016, .016)], .006, (x + s * .056, y + .1 * j + .02, w), (0, 0, -s * (.7 + j))) for s in (1, -1) for j in range(q(2, 1))]
    if art in ('licht', 'kreuz'): dreh(k, z, [(.015, -.03), (.024, -.02), (.03, .006), (.02, .012)], 10, p=(x, y, w)); [rohr(k, z, [(x + s * .026, y, w, .006, .006), (x + s * .048, y + .05, w, .006, .006), (x + s * .03, y + .1, w, .003, .003)], 6, 2) for s in (1, -1)]
    kugel(k, LICHT, (x, y + (.05 if art != 'krumm' else .06), w + (0 if art != 'krumm' else .048)), .034, 12, 'g', (1, 1.1))
def korb(k, H, c=STROH, inhalt=((0x6f9a3c, 0), (0xd95f7a, 1), (0xf0d060, 2), (0x8fbf5a, 3))):
    """Kräuterkorb am Arm"""
    x, y, z = H[0], H[1] - .045, H[2] + .03; dreh(k, c, [(0, -.035), (.045, -.035), (.064, .03), (.06, .032), (.045, .015), (0, .015)], 14, p=(x, y, z), defo=lambda a, R, yy: (R * (1 + .03 * math.cos(a * 8)), yy)); strang(k, tint(c, .7), [(x - .06, y + .03, z), (x - .04, y + .075, z), (x + .04, y + .075, z), (x + .06, y + .03, z)], .006, 5); [(platte(k, a, [(0, 0), (.016, .025), (0, .06), (-.016, .025)], .007, (x - .03 + (i % 2) * .05, y + .018, z - .02 + (i // 2) * .035), (.3 * (i // 2), i * 1.4, .3 - .5 * (i % 2)))) for a, i in inhalt]
def buch(k, H, c=ROT, z=None): x, y, w = H; platte(k, c, [(-.055, -.04), (.055, -.04), (.055, .04), (-.055, .04)], .016, (x, y + .03, w + .03), (-1.1, 0, 0), m=mt(c)); [platte(k, WEISS, [(-.024, -.034), (.024, -.034), (.024, .034), (-.024, .034)], .012, (x + s * .026, y + .042, w + .026), (-1.1, 0, s * .0), wolb=.005) for s in (1, -1)]
def heilertasche(k, c=LED3, kreuz_=LICHT): tasche(k); platte(k, WEISS, [(-.032, -.026), (.032, -.026), (.032, .026), (-.032, .026)], .01, (-.142, .228, .034), (0, -1.45, 0)); platte(k, kreuz_, [(-.006, -.018), (.006, -.018), (.006, -.006), (.018, -.006), (.018, .006), (.006, .006), (.006, .018), (-.006, .018), (-.006, .006), (-.018, .006), (-.018, -.006), (-.006, -.006)], .008, (-.149, .228, .034), (0, -1.45, 0), m='g')
# ---------- Banner ----------
def banner(k, H, art='quer', w=.5, h=.46, zeichen=None, spitze=None, c=T, saum=None, L=1.3, holz=HOLZ2, tief=.24, c2=None, seite=-1):
    """Banner des Trägers: quer (an der Querstange, schwalbe unten) | spitz | gerade | zungen | fahne (weht zur Seite) | wimpel (lang, spitz) | nobori (hoch, schmal) | rossschweif. zeichen(k) malt um die Mitte, spitze(k) auf die Stange, c2 = zweite Farbe (Streifen)"""
    z = GOLD; b = Vector((H[0], H[1] - tief + L, H[2])); rohr(k, holz, [(H[0], H[1] - tief, H[2], .0165, .0165), (*b, .0145, .0145)], 9, 1, 'v', (.8, 1.1)); x, y, w0 = b; saum = saum or z
    with k.at((x, y, w0)):
        if spitze: spitze(k)
        else: dreh(k, z, [(.016, -.02), (.026, -.008), (.014, .006), (.022, .02), (.016, .05), (0, .095)], 10)
        def seiten(f):      # Zeichen auf beiden Seiten
            for s in (1, -1):
                with k.at(f[0], f[1] + (0 if s > 0 else PI)), k.at((0, 0, .012)), wichtig(k): zeichen(k)
        if art in ('quer', 'spitz', 'gerade', 'zungen', 'nobori'):
            y0 = -.07; W = w if art != 'nobori' else .17; Hh = h if art != 'nobori' else .62; ox = 0 if art != 'nobori' else seite * (W / 2 + .012); rohr(k, z, [(ox - W / 2 - .03, y0, .022, .011, .011), (ox + W / 2 + .03, y0, .022, .011, .011)], 8, 1, up=(0, 1, 0)); art != 'nobori' and [kugel(k, z, (s * (W / 2 + .035), y0, .022), .019, 9) for s in (1, -1)]
            unten = lambda u: {'quer': .2 * abs(u * 2 - 1) - .05, 'spitz': .2 * (1 - abs(u * 2 - 1)), 'gerade': 0, 'nobori': 0, 'zungen': .14 * abs(math.sin(u * PI * 3))}[art] * Hh; P = lambda u, v, o=0.: (ox + (u - .5) * W * (1 - .05 * v), y0 - v * (Hh + unten(u)), .024 + o + .018 * math.sin(u * 7 + v * 3) * v + .035 * v * v)
            n = q(12 if art == 'zungen' else 8, 6); us = [0, .045] + [.045 + .91 * i / n for i in range(1, n)] + [.955, 1]; vs = [i / q(6, 3) * .93 for i in range(q(6, 3) + 1)] + [1]; f = lambda j, i: (saum if saum and (i in (0, n + 1) and art != 'zungen' or j == len(vs) - 2) else c2 if c2 and int((vs[j] + vs[j + 1]) / 2 * 5) % 2 else c, 1.05 - .22 * vs[j]); gitter(k, [[P(u, v) for u in us] for v in vs], f, False, (0, 0, 1), True, .8)
            zeichen and seiten(((ox, y0 - Hh * .48, .032), 0))
        elif art == 'rossschweif': [dreh(k, z, [(.02, y_), (.03, y_ + .01), (.02, y_ + .02)], 10) for y_ in (-.06, -.3)]; [rohr(k, c, [(math.sin(a) * .016, -.05, math.cos(a) * .016, .016, .016), (math.sin(a) * .06, -.1, math.cos(a) * .06, .02, .02), (math.sin(a) * .066, -.26, math.cos(a) * .066, .019, .019), (math.sin(a) * .05, -.36, math.cos(a) * .05, .004, .004)], 7, 2, mt(c), (1.1, .75)) for a in [i / q(7, 4) * TAU for i in range(q(7, 4))]]
        else:      # fahne, wimpel: weht nach seite (−1 = über den Rücken der Reihe) und etwas nach hinten
            sp = {'fahne': .0, 'wimpel': .85}[art]; W = w * (1. if art == 'fahne' else 1.25); P = lambda u, v: (seite * (.012 + W * u), -.04 - h * .5 - h * (.5 - v) * -1 * (1 - sp * u) - .03 * u, -.03 * u + .035 * math.sin(u * 6.5) * u ** .5); tuch(k, c, P, 10, 5, (lambda u, v: c2 if int(v * 3) == 1 else c) if c2 else None, .85); saum and tuch(k, saum, lambda u, v: (lambda p: (p[0], p[1], p[2]))(P(.955 + .05 * u, v)), 1, 5, None, .85); rohr(k, tint(holz, .7), [(0, -.03, 0, .019, .019), (0, -.05 - h, 0, .019, .019)], 8, 1)
            if zeichen:
                for s in (1, -1):
                    with k.at((seite * W * .42, -.05 - h * .5, .012 + s * .03), 0 if s > 0 else PI), wichtig(k): zeichen(k)
# ---------- Kleinzeug am Mann ----------
def scheide(k, L=.3, c=LED2, griff_=True, krumm=0., s=-1):
    """Seitenwaffe im Gehänge an der linken Hüfte, nach hinten geneigt"""
    rohr(k, c, [(s * .116, .29, .03, .012, .02), (s * .13, .29 - L * .35, -.04 - krumm * .3, .012, .019), (s * .14, .29 - L * .62, -.13, .01, .016), (s * .145, .29 - L * .7 + krumm, -.17, .006, .008)], 8, 2, mt(c)); rohr(k, GOLD, [(s * .145, .292 - L * .69 + krumm, -.165, .009, .012), (s * .146, .29 - L * .72 + krumm, -.185, .004, .006)], 7, 1)
    if griff_: rohr(k, LED, [(s * .114, .295, .035, .01, .011), (s * .108, .33, .07, .01, .011)], 7, 1); kugel(k, GOLD, (s * .107, .337, .077), .015, 8); strang(k, GOLD, [(s * .114, .285, .055), (s * .112, .3, .085), (s * .108, .335, .08)], .006, 5)
def patronengurt(k, s=1, c=LED, hg=GOLD, n=7): riemen(k, s, c, .034, o=.018); [rohr(k, hg, [(x + s * .0, y - .014, vorn_z(y) + .026, .0065, .0065), (x, y + .016, vorn_z(y) + .024, .0065, .0065)], 6, 1, up=(0, 0, 1)) for x, y in [(s * (.066 - .135 * i / (n - 1)), .466 - .15 * i / (n - 1)) for i in range(q(n, 4))]]
def pulverhorn(k, c=ELFEN, s=-1): rohr(k, c, [(s * .1, .3, .085, .024, .026), (s * .118, .27, .07, .022, .023), (s * .135, .255, .035, .015, .016), (s * .145, .27, .005, .006, .006)], 10, 2, 'v', (.85, 1.1)); rohr(k, GOLD, [(s * .095, .307, .088, .026, .028), (s * .1, .299, .084, .026, .028)], 10, 1)
def tornister(k, c=LED2, rolle_=LEIN): platte(k, c, [(-.082, -.06), (.082, -.06), (.082, .066), (-.082, .066)], .07, (0, .385, -.145), (0, PI, 0), wolb=.012, m=mt(c)); platte(k, tint(c, 1.35), [(-.084, -.02), (.084, -.02), (.084, .03), (-.084, .03)], .076, (0, .42, -.146), (0, PI, 0), wolb=.012, m=mt(c)); [platte(k, LED3, [(-.008, -.05), (.008, -.05), (.008, .05), (-.008, .05)], .01, (x, .385, -.196), (0, PI, 0)) for x in (-.045, .045)]; rolle_ and rohr(k, rolle_, [(-.1, .478, -.145, .024, .024), (-.092, .478, -.145, .036, .036), (.092, .478, -.145, .036, .036), (.1, .478, -.145, .024, .024)], 11, 1, mt(rolle_), up=(0, 1, 0))
def spaten(k, c=STAHL2): rohr(k, HOLZ, [(-.1, .62, -.15, .012, .012), (.055, .33, -.165, .012, .012)], 7, 1); rohr(k, HOLZ2, [(-.13, .605, -.15, .011, .011), (-.07, .637, -.15, .011, .011)], 7, 1); platte(k, c, [(-.045, .05), (.045, .05), (.045, -.04), (0, -.09), (-.045, -.04)], .014, (.085, .275, -.168), (0, PI, .5), wolb=.008)      # quer auf dem Rücken
def eichenblatt(k, c=GOLD, s=1.): O = [(0, -.14), (.016, -.085), (.055, -.085), (.045, -.05), (.088, -.03), (.066, .005), (.092, .045), (.05, .06), (.05, .105), (.018, .1), (0, .14)] if FEIN[0] else [(0, -.14), (.085, -.045), (.085, .05), (0, .14)]; platte(k, c, [(x * s, y * s) for x, y in O] + [(-x * s, y * s) for x, y in O[-2:0:-1]], .012, wolb=.006, m=mt(c)); q(1, 0) and platte(k, tint(c, .6), [(-.004 * s, -.13 * s), (.004 * s, -.13 * s), (0, .11 * s)], .006, (0, 0, .011))      # Wappen Aldermarks, um die Mitte
def eichenlaub(k, c=0x56782f):
    """Kranz aus Eichenblättern um Hut oder Helm"""
    n = q(10, 6); O = [(0, -.01), (.015, .008), (.009, .018), (.014, .03), (0, .052), (-.014, .03), (-.009, .018), (-.015, .008)] if FEIN[0] else [(0, -.014), (.02, .016), (0, .054), (-.02, .016)]
    with im_kopf(k), wichtig(k): [platte(k, c if i % 2 else tint(c, 1.35), O, .007, (math.sin(a) * .094, .128, math.cos(a) * .096), (-.35, a, .95 if i % 2 else -.95), wolb=.003) for i, a in enumerate([-1.5 + i * 3. / (n - 1) for i in range(n)])]
# ====================================================================== Reittiere (Teile und Drehpunkte wie bei den alten Modellen)
KAMEL = .2      # so viel höher sitzt man auf dem Kamel: with reiter(k, KAMEL)
def reiter(k, mehr=0.): return k.at((0, mehr, 0))      # umschließt reitbeine, sitz und arme eines Reiters; mehr = Höhe über dem Pferderücken
def decke(k, c=T, saum=None, l=.2, zacken=0, vorn=.11, hinten=-.2, quasten=None):
    """Satteldecke über dem Pferderücken, hängt seitlich um l herab; zacken am Saum, quasten in Farbe"""
    n, m = q(18, 8), q(5, 2); saum = GOLD if saum is None else saum
    def P(u, v, o=0.): a = (u - .5) * 2; s = 1 if a > 0 else -1; w = abs(a); z = hinten + (vorn - hinten) * v; r = .124 + o; (x, y) = (math.sin(w * 2.6) * r, .472 + math.cos(w * 2.6) * (.106 + o)) if w < .6 else (r + .012 * (w - .6), .472 - (w - .6) / .4 * l); y += .018 * abs(math.sin(v * PI * zacken)) if zacken and w > .95 else 0; return s * x, y, z + .05 * (w - .6) * (v - .5) * (w > .6)
    gitter(k, [[P(i / n, j / m) for i in range(n + 1)] for j in range(m + 1)], lambda j, i: (c, 1.05 - .3 * abs(i / n - .5)), False, (0, 1, 0), True)
    if saum: [gitter(k, [[P(i / n, v, .003) for i in range(n + 1)] for v in V], lambda j, i: saum, False, (0, 1, 0), True) for V in ((0, .07), (.93, 1))]; [gitter(k, [[P(u, j / m, .003) for u in U] for j in range(m + 1)], lambda j, i: saum, False, (1 if U[0] > .5 else -1, .1, 0), True) for U in ((0, .025), (.975, 1))]
    if quasten: [rohr(k, quasten, [(s * .14, .472 - l, z, .007, .007), (s * .142, .455 - l, z, .013, .013), (s * .142, .425 - l, z, .009, .009)], 6, 1, mt(quasten)) for s in (1, -1) for z in [hinten + (vorn - hinten) * (i + .5) / 4 for i in range(4)]]
def brustgurt(k, c=LED2, zier=None, quaste=None):
    """Riemen vor der Pferdebrust, mit Zierscheiben oder Quasten"""
    rohr(k, c, [(0, .44, .2, .113, .125), (0, .443, .222, .108, .12)], 18, 1, mt(c), up=(0, 1, 0)); zier and [dreh(k, zier, [(.019, 0), (.019, .007), (0, .012)], 10, mt(zier), (x, .43, .318 - abs(x)), (PI / 2, x * 9, 0)) for x in (-.06, 0, .06)]; quaste and [rohr(k, quaste, [(x, .425, .33 - abs(x) * .9, .008, .008), (x, .395, .335 - abs(x) * .9, .017, .017), (x, .35, .33 - abs(x) * .9, .01, .01)], 7, 1, mt(quaste)) for x in (-.07, 0, .07)]
def satteltaschen(k, c=LED3, rolle_=LEIN): [(rohr(k, c, [(s * .14, .37, -.2, .035, .05), (s * .145, .4, -.2, .042, .062), (s * .14, .46, -.2, .034, .056)], 10, 2, mt(c)), platte(k, LED2, [(-.045, -.022), (.045, -.022), (.045, .022), (-.045, .022)], .012, (s * .184, .44, -.2), (0, s * PI / 2, 0))) for s in (1, -1)]; rolle_ and rohr(k, rolle_, [(-.12, .555, -.215, .03, .03), (-.11, .556, -.215, .04, .04), (.11, .556, -.215, .04, .04), (.12, .555, -.215, .03, .03)], 12, 1, mt(rolle_), up=(0, 1, 0))
def holster(k, c=LED3): [(rohr(k, c, [(s * .125, .37, .17, .02, .026), (s * .135, .45, .15, .03, .036), (s * .13, .505, .135, .03, .034)], 9, 1, mt(c)), rohr(k, HOLZ2, [(s * .13, .5, .136, .014, .016), (s * .13, .54, .115, .013, .017), (s * .128, .552, .09, .016, .018)], 7, 1)) for s in (1, -1)]
def panzerdecke(k, c, c2):
    """Schuppendecke des Kataphrakten: gezackte Reihen um Rumpf und Hals des Pferdes"""
    def ring(t): h_ = .552 - .1 * min(1, t * 2.2) ** 2 - .27 * max(0, t - .18); r = min(1, .18 + 1.1 * math.sin(min(1, t * 2.6) * PI / 2)); return h_, (.15 + .026 * t) * r, .342 * r
    n, R = q(32, 20), q(7, 4)
    for j in range(R):
        V, F, C = [], [], []; cc = rgb(c if j % 2 else c2)
        for t, o in ((j / R, .0), (min(1.02, (j + 1.3) / R), .009)):
            y, a, b = ring(t)
            for i in range(n): h = i / n * TAU; sx, cz = math.sin(h), math.cos(h); e = (abs(sx) ** 2.6 + abs(cz) ** 2.6) ** (-1 / 2.6); z = o * (1 if (i + j) % 2 else -.1); V.append((sx * e * (a + o), y - z * 1.1, cz * e * (b + o) - .01))
        F = [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)]; C = [tuple(x * (1.05 - .3 * j / R) * (1.06 if i % 2 else .94) for x in cc) for i in range(n)]; faces(k, V, F, C); faces(k, V, [f[::-1] for f in F], [tuple(x * .5 for x in y) for y in C])
    for i in range(q(6, 3)): t = i / q(6, 3); u = (i + 1.25) / q(6, 3); P = lambda t, o: (0, .5 + .215 * t, .2 + .137 * t - .02 * math.sin(t * PI) * 0, .092 - .036 * t + o, .12 - .05 * t + o); rohr(k, c if i % 2 else c2, [P(t, .008), P((t + u) / 2, .004), P(u, 0)], 18, 1, 'v', (.72, 1.12), fold=lambda a, h: 1 + (1 - a) * .03 * math.cos(h * 9))
def kamel(k, c=0xcfa56a, c2=0x9a7040, sattel_=T, saum=None):
    """Einhöckriges Reitkamel mit Decke und Sattel; Beine leg0…3. Reiter in reiter(k, KAMEL)"""
    for i, (x, v) in enumerate(((.078, 1), (-.078, 1), (.078, -1), (-.078, -1))):
        with k.part(f'leg{i}', (x, .48, v * .2)): rohr(k, c, [(0, .06, 0, .056, .07), (0, -.06, .0, .046, .054), (0, -.18, .004, .03, .034), (0, -.215, .006, .035, .037), (0, -.25, .004, .026, .028), (0, -.4, 0, .021, .023), (0, -.44, .004, .027, .03)], 12, 2, 'v', (1.02, .82)); rohr(k, tint(c, .7), [(0, -.435, .004, .028, .032), (0, -.476, .012, .044, .052)], 12, 1)
    rohr(k, c, [(0, .6, -.33, .03, .04), (0, .6, -.29, .08, .09), (0, .6, -.18, .112, .125), (0, .605, -.02, .122, .135), (0, .6, .14, .115, .132), (0, .59, .25, .085, .105), (0, .585, .31, .04, .05)], 18, 3, 'v', (.95, 1.05), up=(0, 1, 0)); rohr(k, c, [(0, .66, -.05, .1, .15), (0, .74, -.05, .074, .105), (0, .785, -.05, .04, .05), (0, .795, -.05, .01, .014)], 16, 2, 'v', (.9, 1.1))
    rohr(k, c, [(0, .58, .22, .068, .09), (0, .55, .33, .056, .068), (0, .59, .42, .047, .054), (0, .7, .46, .042, .047), (0, .82, .47, .04, .045), (0, .89, .48, .034, .036)], 14, 3, 'v', (.95, 1.06), up=(0, 1, .3)); rohr(k, c, [(0, .9, .43, .025, .026), (0, .895, .47, .042, .046), (0, .875, .54, .036, .037), (0, .85, .6, .033, .03), (0, .838, .63, .03, .027), (0, .835, .645, .014, .013)], 14, 3, 'v', (1.05, .95), up=(0, 1, 0))
    for s in (1, -1): rohr(k, c, [(s * .03, .925, .455, .011, .008), (s * .038, .95, .45, .01, .007), (s * .04, .965, .448, .002, .002)], 7, 1); kugel(k, 0x160e0a, (s * .036, .897, .515), (.007, .011, .011), 8); q(1, 0) and kugel(k, 0x160e0a, (s * .014, .85, .64), (.006, .005, .004), 6)
    rohr(k, c2, [(0, .935, .44, .024, .024), (0, .9, .41, .02, .028), (0, .8, .42, .015, .02)], 9, 2, fold=lambda t, h: 1 + .1 * math.cos(h * 3 + t * 15)); rohr(k, c2, [(0, .6, -.32, .012, .012), (0, .5, -.36, .012, .012), (0, .4, -.36, .022, .022), (0, .34, -.355, .004, .004)], 8, 2)
    z = ROT; rohr(k, z, [(0, .862, .575, .037, .037), (0, .857, .587, .036, .036)], 12, 1, up=(0, 1, 0)); [strang(k, z, [(s * .036, .86, .58), (s * .07, .8, .42), (s * .05, .76, .2)], .005, 5) for s in (1, -1)]; kugel(k, sattel_, (0, .8, .515), (.018, .03, .014), 8, mt(sattel_))
    if sattel_: kameldecke(k, sattel_, saum)
def kameldecke(k, c=T, saum=None):
    """Decke und Sitz auf dem Höcker (in kamel schon dabei)"""
    saum = GOLD if saum is None else saum; n = q(16, 8)
    def P(u, t, o=0.): a = (u - .5) * 2; w = abs(a); z = -.19 + .3 * t; top = .665 + .145 * max(0, 1 - ((z + .05) / .19) ** 2); r = .126 + o; return (1 if a > 0 else -1) * (math.sin(min(1, w / .55) * PI / 2) * r + .012 * max(0, w - .55)), top - (top - .64) * (1 - math.cos(min(1, w / .55) * PI / 2)) - max(0, w - .55) / .45 * .22 + o, z
    gitter(k, [[P(i / n, j / 3) for i in range(n + 1)] for j in range(4)], lambda j, i: (c, 1.05 - .3 * abs(i / n - .5)), False, (0, 1, 0), True); [gitter(k, [[P(i / n, v, .004) for i in range(n + 1)] for v in V], lambda j, i: saum, False, (0, 1, 0), True) for V in ((0, .08), (.92, 1))]; rohr(k, LED, [(0, .76, -.2, .07, .02), (0, .79, -.17, .075, .03), (0, .79, -.05, .07, .026), (0, .79, .04, .06, .026), (0, .83, .07, .03, .02)], 12, 2, up=(0, 1, 0))
def elefant(k, c=0x8f8883, decke_=T, saum=None, zaehne=ELFEN, stirn=None, gross=1.):
    """Kriegselefant, Schulterhöhe 1,35: Beine leg0…3, Teile head, trunk, armR/armL = Ohren. Turm, Haudah und Mannschaft setzt man bei y 1.5 auf (turm)"""
    saum = GOLD if saum is None else saum; d = tint(c, .8)
    for i, (x, z) in enumerate(((.24, .4), (-.24, .4), (.24, -.42), (-.24, -.42))):
        with k.part(f'leg{i}', (x, .78, z)): rohr(k, c, [(0, .1, 0, .16, .19), (0, -.1, 0, .15, .17), (0, -.34, 0, .118, .125), (0, -.5, 0, .115, .12), (0, -.7, 0, .13, .138), (0, -.78, .01, .14, .15)], 16, 2, 'v', (1, .82)); [kugel(k, 0xe0d4be, (math.sin(a) * .135, -.745, .01 + math.cos(a) * .145), (.03, .03, .014), 7) for a in q((-.6, 0, .6), ())]
    rohr(k, c, [(0, 1.0, -.8, .06, .08), (0, 1.02, -.72, .24, .28), (0, 1.03, -.5, .36, .4), (0, 1.03, -.1, .41, .43), (0, 1.07, .3, .37, .4), (0, 1.14, .55, .25, .31), (0, 1.17, .66, .12, .16)], 22, 3, 'v', (.95, 1.05), up=(0, 1, 0)); rohr(k, d, [(0, 1.16, -.76, .03, .03), (0, .95, -.86, .024, .024), (0, .72, -.87, .02, .02), (0, .66, -.865, .038, .03), (0, .55, -.86, .006, .006)], 9, 2)
    if decke_:
        n = q(22, 10); P = lambda u, t, o=0.: (lambda a: (math.sin(a) * (.435 + o) if abs(a) < 1.57 else math.copysign(.435 + o + .03 * (abs(a) - 1.57), a), 1.05 + (math.cos(a) * (.445 + o) if abs(a) < 1.57 else -(abs(a) - 1.57) * .33), -.55 + .88 * t))((u - .5) * 4.9)
        gitter(k, [[P(i / n, j / 4) for i in range(n + 1)] for j in range(5)], lambda j, i: (decke_, 1.06 - .4 * abs(i / n - .5)), False, (0, 1, 0), True); [gitter(k, [[P(i / n, v, .008) for i in range(n + 1)] for v in V], lambda j, i: saum, False, (0, 1, 0), True) for V in ((0, .07), (.93, 1))]; [gitter(k, [[P(u, j / 4, .008) for u in U] for j in range(5)], lambda j, i: saum, False, (1 if U[0] > .5 else -1, 0, 0), True) for U in ((0, .035), (.965, 1))]
    with k.part('head', (0, 1.24, .6)):
        rohr(k, c, [(0, .02, -.08, .2, .26), (0, .06, .08, .235, .29), (0, .05, .24, .2, .26), (0, .0, .36, .13, .17), (0, -.02, .4, .06, .08)], 18, 3, 'v', (1, 1.05), up=(0, 1, 0)); [kugel(k, tint(c, 1.05), (s * .09, .26, .1), (.12, .09, .15), 12) for s in (1, -1)]
        for s in (1, -1): kugel(k, 0xf6e8c8, (s * .2, .06, .22), (.02, .026, .03), 9); kugel(k, 0x120c08, (s * .212, .06, .228), (.012, .017, .018), 8); rohr(k, zaehne, [(s * .11, -.12, .28, .05, .05), (s * .16, -.27, .44, .044, .044), (s * .17, -.31, .62, .034, .034), (s * .14, -.22, .82, .006, .006)], 10, 4, 'v', (.9, 1.1), up=(0, 1, 0)); rohr(k, saum, [(s * .158, -.262, .43, .05, .05), (s * .164, -.285, .47, .05, .05)], 10, 1)
        if stirn: platte(k, stirn, [(-.13, .15), (.13, .15), (.11, -.08), (0, -.2), (-.11, -.08)], .05, (0, .115, .435), (-.7, 0, 0), wolb=.02, m=mt(stirn)); scheibe(k, decke_ or ROT, (0, .125, .46), .05, .03, -.7)
    with k.part('trunk', (0, 1.17, 1.0)): rohr(k, c, [(0, .04, -.1, .15, .16), (0, -.14, .02, .125, .125), (0, -.38, .06, .095, .09), (0, -.6, .05, .075, .07), (0, -.76, .1, .06, .056), (0, -.8, .2, .048, .046), (0, -.76, .27, .034, .034)], 14, 3, 'v', (1.05, .9), fold=lambda t, h: 1 + .025 * math.cos(t * 90))
    for s, n in ((1, 'armR'), (-1, 'armL')):
        with k.part(n, (s * .19, 1.3, .65)): U = [(0, .17, .03), (.2, .25, -.06), (.4, .16, -.17), (.44, -.08, -.2), (.33, -.32, -.16), (.15, -.4, -.05), (.03, -.2, .03)]; M_ = (.2, -.05, -.02); gitter(k, [[(s * (M_[0] + (x - M_[0]) * r), M_[1] + (y - M_[1]) * r, M_[2] + (z - M_[2]) * r) for x, y, z in U] for r in (.02, .6, 1)], lambda j, i: (c, 1.05) if not j else (tint(c, 1.1), .95), True, (0, 0, 1), True, .85)
def turm(k, c=HOLZ, c2=T, y=1.47, w=.3, d=.36, h=.3):
    """Kampfturm auf dem Elefanten, mit Schilden in Spielerfarbe"""
    with k.at((0, y, -.12)): [platte(k, c, [(-a, 0), (a, 0), (a, h), (-a, h)], .035, (math.sin(r) * b, 0, math.cos(r) * b), (0, r, 0)) for r, a, b in ((0, w, d), (PI, w, d), (PI / 2, d, w), (-PI / 2, d, w))]; [rohr(k, tint(c, .7), [(x * w, -.05, z * d, .025, .025), (x * w, h + .06, z * d, .025, .025)], 7, 1) for x in (1, -1) for z in (1, -1)]; platte(k, tint(c, .8), [(-w, -d), (w, -d), (w, d), (-w, d)], .03, (0, .01, 0), (PI / 2, 0, 0)); [dreh(k, [GOLD, c2, c2], [(.11, 0), (.1, .016), (.05, .03), (0, .034)], 16, mt(c2), (math.sin(r) * (b + .02), h * .5, math.cos(r) * (b + .02)), (PI / 2, r, 0)) for r, b in ((0, d), (PI / 2, w), (-PI / 2, w))]
# ====================================================================== Haltungen: Ellbogen und Faust im Arm-Teil (rechts, links). pose.js dreht beide Arme um die Schulter
HALTUNG = {'steht': ((ER, HR), (EL, HL)), 'locker': ((ER, HR), ((-.045, -.11, -.005), (-.03, -.215, .05))), 'haengt': (((.035, -.105, .0), (.01, -.21, .045)), ((-.035, -.105, .0), (-.01, -.21, .045))),
           'gewehr': (((.055, -.095, .03), (-.03, .02, .125)), ((.045, -.1, .12), (.2, -.012, .25))),      # Kolben an der rechten Schulter, Lauf neben der Wange, linke Hand unter dem Schaft
           'bogen': (((.07, -.095, -.02), (-.04, -.06, .11)), ((-.04, -.065, .1), (-.006, -.05, .225))), 'armbrust': ((ER, (.0, -.15, .12)), ((-.045, -.12, .03), (.045, -.14, .185))), 'blasrohr': (((.045, -.07, .09), (-.11, .108, .155)), ((-.03, -.04, .12), (.112, .1, .26))), 'wurf': ((ER, HR), ((-.045, -.1, .03), (.055, -.11, .125))), 'fass': (((.05, -.115, .05), (-.012, -.165, .19)), ((-.05, -.115, .05), (.012, -.165, .19))), 'reiter': ((ER, HR), (EL, (-.05, -.16, .11))), 'zuegel': ((ER, HR), ((-.035, -.12, .02), (.05, -.15, .16)))}
def arme(k, haltung='steht', rechts_=None, links_=None, w=1., beide=None, hoch=0., tief=0., rhaut=None, **kw):
    """Beide Arme als Teile armR und armL. rechts_(k, H) und links_(k, H) zeichnen, was die Faust hält; beide(k, s) die Schulterstücke. kw geht an arm(): c Ärmel, auf Aufschlag, haut, hand, schiene, w Dicke. Reiter: hoch=DY, tief=SZ"""
    dick = kw.pop('dick', .94); kw.get('c') is not None and kw.get('c') == kw.get('haut') and kw.setdefault('auf', kw['haut'])      # nackte Arme ohne weißen Aufschlag
    for s, n, (E, H), f in zip((1, -1), ('armR', 'armL'), HALTUNG[haltung], (rechts_, links_)):
        with k.part(n, (s * SX * w, SHO + hoch, tief)): h = arm(k, s, E, H, w=dick, **kw); f and f(k, h); beide and beide(k, s)
def arme_reiter(k, haltung='reiter', *a, **kw): arme(k, haltung, *a, hoch=DY, tief=SZ, **kw)
# ====================================================================== Vorschau ohne Spiel: Bild aller Figuren in Sekunden (eine Datei mit Nah- oder Fernfassung)
def schau(ALLE, datei, fein=True, spalten=8, dreh_=.35, nur=None, T_=0x2f6fd6, gelenke=None):
    """Zeichnet die Figuren mit EEVEE ohne Fenster nach datei (png). Marken sind in echte Farben übersetzt, Spielerfarbe ist T_. gelenke = {Teil: Winkel um x} zeigt Haltungen, z. B. {'armR': -.9, 'armL': -.9} Gewehr geschultert"""
    import bpy; from mathutils import Matrix; bpy.ops.wm.read_factory_settings(use_empty=True); S.SPAR[0] = True; S.FEIN[0] = fein; sc = bpy.context.scene; L = [(n, b) for n, b in ALLE.items() if not nur or any(x in n for x in nur)]; sp = min(spalten, len(L)); zl = (len(L) + sp - 1) // sp
    DECK = {'A': ((0xe8b23c, 1), (0xc9962f, 1), (0xc07045, 1), (0x6a4630, 0), (0x8d8a88, 0), (0xe4d9c2, 0)), 'B': ((0xc08a58, 0), (0xa86f42, 0), (0x8a5632, 0), (0x6a3f27, 0), (0x4d2d1e, 0))}
    def echt(c):
        for a, A in (('A', c[1]), ('B', c[0])):
            if (c[0] if a == 'A' else c[2]) <= 1e-5 and A > .004: i = min(range(len(DECK[a])), key=lambda j: abs((1., .85, .7, .55, .4, .25)[j] - math.sqrt((c[2] if a == 'A' else c[1]) / A))); h, me = DECK[a][i]; return tuple(x * A / .5 for x in rgb(h)), me
        if c[1] < c[0] * .06 and c[2] > c[0] * .2: return (c[0] * .31, c[0] * .11, c[0] * .034), 0
        return c, 0
    mats = {}
    for me in (0, 1): mm = mats[me] = bpy.data.materials.new('m%d' % me); mm.use_nodes = True; bs = next(n for n in mm.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); vc = mm.node_tree.nodes.new('ShaderNodeVertexColor'); vc.layer_name = 'Col'; mm.node_tree.links.new(vc.outputs[0], bs.inputs['Base Color']); bs.inputs['Roughness'].default_value = .35 if me else .75; bs.inputs['Metallic'].default_value = .55 if me else 0; mm.use_backface_culling = True
    for i, (n, b) in enumerate(L):
        k = Kit(1); k.jit = 0; k.cull = False; b(k); g = GRENZE_[fein]['leg2' in k.L]; a, t = S.kuerzen(k, g); print('SCHAU', n, t, 'Dreiecke' + (f', gekürzt von {a}' if a != t else '') + (' ÜBER DER GRENZE' if t > g else ''), flush=True); bu = Matrix.Translation(((i % sp - (sp - 1) / 2) * 1.0, 0, (i // sp) * 1.5)) @ Matrix.Rotation(dreh_, 4, 'Y')
        for nm, (V, F, C, MM) in k.L.items():
            p = k.parts.get(nm, {'p': (0, 0, 0)})['p']; A = bu @ Matrix.Translation(p) @ Matrix.Rotation((gelenke or {}).get(nm, 0), 4, 'X'); W = [A @ Vector(v) for v in V]; me = bpy.data.meshes.new(n); me.from_pydata([(v.x, -v.z, v.y) for v in W], [], F); me.materials.append(mats[0]); me.materials.append(mats[1]); ca = me.color_attributes.new('Col', 'FLOAT_COLOR', 'CORNER'); me.update(); tc = rgb(T_); tb = rgb(T)
            for po in me.polygons:
                c, met = echt(C[po.index]); m = MM[po.index]; c = tuple(x * y / z for x, y, z in zip(c, tc, tb)) if m == 't' else tuple(x * 2.5 for x in c) if m == 'g' else c; gr = max(c) - min(c) < .09 * max(c) and max(c) > .1; po.material_index = 1 if met or gr and m == 'v' else 0; po.use_smooth = True
                for li in po.loop_indices: ca.data[li].color = (*c, 1)
            o = bpy.data.objects.new(n, me); sc.collection.objects.link(o); me.set_sharp_from_angle(angle=.9)
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (.55, .62, .7, 1); bg.inputs[1].default_value = .55
    for r, e, co in (((.75, .1, .6), 3.6, (1, .93, .82)), ((.9, 0, -1.2), 1.0, (.8, .9, 1))): l = bpy.data.lights.new('l', 'SUN'); l.energy = e; l.color = co; o = bpy.data.objects.new('l', l); o.rotation_euler = r; sc.collection.objects.link(o)
    me = bpy.data.meshes.new('b'); me.from_pydata([(-40, -40, 0), (40, -40, 0), (40, 40, 0), (-40, 40, 0)], [], [(0, 1, 2, 3)]); bm = bpy.data.materials.new('b'); bm.use_nodes = True; next(n for n in bm.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Base Color'].default_value = (.12, .19, .06, 1); me.materials.append(bm); sc.collection.objects.link(bpy.data.objects.new('b', me))
    ca = bpy.data.cameras.new('c'); ca.type = 'ORTHO'; cam = bpy.data.objects.new('c', ca); sc.collection.objects.link(cam); sc.camera = cam; an = .82; mi = Vector((0, -(zl - 1) * .75, .42)); cam.location = mi + Vector((0, -math.cos(an), math.sin(an))) * 20; cam.rotation_euler = (PI / 2 - an, 0, 0); B = sp * 1.0 + .2; Ho = (zl - 1) * 1.5 * math.sin(an) + 1.35; sc.render.resolution_x = min(1800, 460 * sp); sc.render.resolution_y = int(sc.render.resolution_x * Ho / B); ca.ortho_scale = max(B, Ho); sc.render.engine = 'BLENDER_EEVEE'; sc.view_settings.view_transform = 'Standard'; sc.render.filepath = datei; bpy.ops.render.render(write_still=True); print('BILD', datei, flush=True)
GRENZE_ = S.GRENZE
# ====================================================================== Musterfiguren: je Kulturkreis eine, zum Abschauen. Bild: Blender -b --factory-startup --python blender/stilkit.py -- /pfad/muster.png [fern]
def samurai(k): hemdrock(k, T, WEISS); do_ruestung(k); pluderhose(k, 0x3a3540, 0x2a2428); kopf(k, HAUT, None, 'schnurr', haare=False); kabuto(k, horn='gabel'); arme(k, 'steht', lambda k, H: schwert(k, H, .46, 'katana'), None, c=T, auf=WEISS, schiene=0x2c2a33, beide=lambda k, s: sode(k, s))
def ashigaru(k): kimono(k, T, WEISS, 0x4a4650); kopf(k, HAUT, None, None, haare=False); kegelhut(k, 0x2c2a33, .16, .07, GOLD); arme(k, 'steht', lambda k, H: stange(k, H, 'naginata'), None, c=T, auf=WEISS)
def zulu(k): nackt(k, HAUT_DUNKEL, FELL_BRAUN); barfuss(k, HAUT_DUNKEL, None, FELL_HELL); perlenkragen(k); kopf(k, HAUT_DUNKEL, None, None, haare=False); haar(k, 'kraus'); federschmuck(k, (T, WEISS), 5, 'krone', .12, FELL_BRAUN); arme(k, 'steht', lambda k, H: stange(k, H, 'breit', .8), lambda k, H: zulu_schild(k, (-.04, H[1], H[2] + .04)), c=HAUT_DUNKEL, haut=HAUT_DUNKEL, schiene=FELL_HELL)
def azteke(k): nackt(k, HAUT_BRAUN, T); steppwams(k, WEISS, T, .2); barfuss(k, HAUT_BRAUN, schuh=LED); kopf(k, HAUT_BRAUN, None, None, haare=False); tierkopf(k, 'jaguar'); arme(k, 'steht', lambda k, H: keule(k, H, .3, 'macuahuitl'), lambda k, H: schild(k, (-.04, H[1], H[2] + .04), 'rund', (.15, .15), farben=muster('zacken', T, WEISS), rand=MESSING), c=WEISS, haut=HAUT_BRAUN)
def prairie(k): nackt(k, HAUT_ROTBRAUN, LED3); barfuss(k, HAUT_ROTBRAUN, LED3, schuh=LED); kopf(k, HAUT_ROTBRAUN, None, None, haare=False); haar(k, 'zopf'); federschmuck(k, (WEISS, T), 11, 'schleppe'); arme(k, 'steht', lambda k, H: axt(k, H, .26, 'tomahawk'), lambda k, H: schild(k, (-.04, H[1], H[2] + .04), 'rund', (.13, .13), farben=muster('sonne', WEISS, T), rand=LED, buckel=None), c=HAUT_ROTBRAUN, haut=HAUT_ROTBRAUN)
def normanne(k): kettenhemd(k, KETTE, .14, T); beine(k); kopf(k); nasenhelm(k); umhang(k, T, .3); arme(k, 'steht', lambda k, H: schwert(k, H), lambda k, H: schild(k, (-.045, H[1] - .04, H[2] + .05), 'drachen', (.12, .22), farben=muster('kreuz', T, WEISS)), c=KETTE, auf=LED)
def rus(k): hemdrock(k, ROT, GOLD); lamellen(k); pluderhose(k, 0x3b4a66); kopf(k); spitzkappe(k, STAHL, schweif=T); umhang(k, T, .3); arme(k, 'steht', lambda k, H: axt(k, H, .34, 'bart'), lambda k, H: schild(k, (-.045, H[1], H[2] + .05), 'rund', (.16, .16), farben=muster('wirbel', T, WEISS)), c=ROT, auf=GOLD)
def osmane(k): mantelkleid(k, T, GOLD, weste=ROT); pluderhose(k, WEISS, ROT); kopf(k, HAUT_OLIV, None, 'schnurr', haare=False); turban(k, WEISS, T, ROT, ROT); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail'), None, c=T, auf=GOLD, haut=HAUT_OLIV)
def beduine(k): robe(k, WEISS, T, .0, guertel_=LED); stiefelbeine(k, WEISS, LED); kopf(k, HAUT_BRAUN, None, None, haare=False); kopftuch(k, WEISS, rand=T); schleier(k, T); arme(k, 'steht', lambda k, H: schwert(k, H, .42, 'krumm'), None, c=WEISS, auf=T, haut=HAUT_BRAUN)
def aegypter(k): nackt(k, HAUT_BRAUN); wickelrock(k, WEISS, T); perlenkragen(k); barfuss(k, HAUT_BRAUN, reif=GOLD); kopf(k, HAUT_BRAUN, None, None, haare=False); pharaonentuch(k); arme(k, 'steht', lambda k, H: schwert(k, H, .4, 'sichel', BRONZE), lambda k, H: schild(k, (-.045, H[1], H[2] + .05), 'wappen', (.13, .19), farben=muster('flecken', WEISS, 0x6a4225), rand=LED), c=HAUT_BRAUN, haut=HAUT_BRAUN, schiene=GOLD)
def hoplit(k): hemdrock(k, T, WEISS); muskel(k, BRONZE); streifen(k, WEISS, GOLD); sandalen(k, HAUT, BRONZE); umhang(k, T, .3); kopf(k, HAUT, None, None, haare=False); korinther(k); arme(k, 'steht', lambda k, H: stange(k, H, 'blatt'), lambda k, H: schild(k, (-.045, H[1], H[2] + .05), 'rund', (.17, .17), farben=muster('sonne', T, GOLD), rand=BRONZE, wolb=.05, buckel=None), c=T, auf=GOLD)
def perser(k): robe(k, T, GOLD, .08, mitte=ROT); schuppen(k, BRONZE, tint(BRONZE, 1.2)); pluderhose(k, ROT); kopf(k, HAUT_OLIV, None, 'voll', haare=False); pelzmuetze(k, WEISS, GOLD, .2); arme(k, 'steht', lambda k, H: wurfspeere(k, H), lambda k, H: flechtschild(k, (-.045, H[1], H[2] + .05)), c=T, auf=GOLD, haut=HAUT_OLIV)
def husar(k): uniformrock(k); stiefelbeine(k, WEISS, streifen_=T); schaerpe(k, ROT); kopf(k, HAUT, None, 'schnurr', haare=False); tschako(k); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=T, auf=WEISS, beide=lambda k, s: epaulette(k, s))
def dreimaster(k): uniformrock(k, T, ROT, weste=WEISS); stiefelbeine(k, WEISS, gamasche=WEISS); kopf(k, HAUT, None, None, haare=False); haar(k, 'zopf', WEISS); dreispitz(k); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=T, auf=ROT)
def grenadier(k): uniformrock(k, T, ROT); stiefelbeine(k, WEISS, gamasche=SCHWARZ); kopf(k, HAUT, None, 'schnurr', haare=False); grenadiermuetze(k); arme(k, 'wurf', granate, None, c=T, auf=ROT)
def landsknecht(k): steppwams(k, T, WEISS); kuerass(k); pluderhose(k, ROT, LED2, False); kopf(k); barett(k); arme(k, 'steht', lambda k, H: stange(k, H, 'hellebarde'), None, c=T, auf=ROT)
def highlander(k): hemd(k, WEISS); karorock(k); beine(k, HAUT, LED2); kopf(k, HAUT, None, "voll", haare=False); barett(k, T, FELL_HELL, ROT); fellweste(k, LED); arme(k, 'steht', zweihaender, None, c=WEISS)
def waldlaeufer(k): kapuze(k); hemdrock(k, LED3, LED); umhang(k, T, .34, kragen=False); beine(k); kopf(k, haare=False); arme(k, 'bogen', pfeil, rueckbogen, c=LED3)
def minengraeber(k): hemd(k, LEIN); schoss(k, LEIN); schuerze(k, LED); beine(k); kopf(k); kappi(k); arme(k, 'fass', None, None, c=LEIN); pulverfass(k)
def medicus(k): robe(k, WEISS, T, mitte=T); heilertasche(k); stiefelbeine(k, WEISS, LED); kopf(k, bart='voll'); lorbeer(k); arme(k, 'locker', heilstab, korb, c=WEISS, auf=T)
def traeger(k): hemdrock(k); lederpanzer(k); beine(k); kopf(k, haare=False); tierkopf(k, 'baer'); arme(k, 'steht', lambda k, H: banner(k, H, 'quer', zeichen=lambda k: platte(k, GOLD, stern(.09), .01, m='v')), horn, c=T, auf=GOLD)
def wikinger(k): kettenhemd(k); fellumhang(k); beine(k); kopf(k); huegelhelm(k); arme(k, 'steht', lambda k, H: axt(k, H, .4, 'breit'), lambda k, H: schild(k, (-.045, H[1], H[2] + .05), 'rund', (.16, .16), farben=muster('viertel', T, WEISS)), c=LED, auf=FELL_BRAUN)
def jaeger(k): nackt(k, HAUT_ROTBRAUN, T); barfuss(k, HAUT_ROTBRAUN, reif=T); perlenkragen(k); kopf(k, HAUT_ROTBRAUN, None, None, haare=False); haar(k, 'lang', band=ROT); federschmuck(k, (T, ROT, WEISS), 7, 'busch'); arme(k, 'blasrohr', blasrohr, None, c=HAUT_ROTBRAUN, haut=HAUT_ROTBRAUN, schiene=T)
def joseon(k): kimono(k, WEISS, T, l=.0); kopf(k, HAUT, None, 'schnurr', haare=False); gat(k); arme(k, 'locker', lambda k, H: keule(k, H, .3, 'kriegsflegel'), buch, c=WEISS, auf=T)
def tercio(k): uniformrock(k, ROT, GOLD, riemen_=None, revers=False); kuerass(k); stiefelbeine(k, ROT, LED, LED); kopf(k); morion(k); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte'), None, c=ROT, auf=WEISS)
def kamelreiter(k):
    kamel(k)
    with reiter(k, KAMEL):
        reitbeine(k, WEISS, LED)
        with sitz(k): hemd(k, WEISS); schaerpe(k); kopf(k, HAUT_BRAUN, None, 'voll', haare=False); kopftuch(k, T, rand=WEISS)
        arme_reiter(k, 'reiter', lambda k, H: stange(k, H, 'blatt', quaste=ROT), lambda k, H: schild(k, (-.1, H[1], H[2]), 'rund', (.13, .13), -1.05, farben=muster('ringe'), rand=MESSING), c=WEISS, auf=T, haut=HAUT_BRAUN)
def dragoner(k):
    pferd(k, 0x3a2a26, 0x1c1512); decke(k, zacken=3); brustgurt(k, LED2, GOLD); satteltaschen(k); sattel(k); reitbeine(k, WEISS, SCHWARZ)
    with sitz(k): uniformrock(k, schoesse=False); kopf(k, HAUT, None, 'schnurr', haare=False); raupenhelm(k)
    arme_reiter(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner'), None, c=T, auf=ROT)
def mahut(k): elefant(k, stirn=GOLD); turm(k)
def volk(reiter=(), **D):
    """Aus Funktionen das Verzeichnis für bauen(): volk(u_musk_f8=musketier, …). Berittene stehen auf den Hufen, Fußvolk wird von fuss() auf die Beine gestellt. reiter = weitere Namen mit Reittier (z. B. Kamelschützen u_archer_f9)"""
    return {n: f if n in reiter or n.split('_')[1] in ('scout', 'drag', 'cuir', 'knight', 'rider', 'cata') else fuss(f) for n, f in D.items()}
MUSTER = {f.__name__: fuss(f) for f in (samurai, ashigaru, zulu, azteke, prairie, normanne, rus, osmane, beduine, aegypter, hoplit, perser, husar, dreimaster, grenadier, landsknecht, highlander, waldlaeufer, minengraeber, medicus, traeger, wikinger, jaeger, joseon, tercio, kamelreiter, dragoner, mahut)}; MUSTER.update(kamelreiter=kamelreiter, dragoner=dragoner, mahut=mahut)
if __name__ == '__main__':
    A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(MUSTER, A[0], 'fern' not in A, nur=[a for a in A[1:] if a != 'fern'] or None)
