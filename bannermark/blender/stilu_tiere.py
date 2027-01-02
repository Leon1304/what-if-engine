# Neuer Bildstil: alle Tiere (Wild, Vieh, Hoftiere, Vögel, Mammut) und die beiden Flieger aus luft.glb. Runde, kräftige Körper, großer Kopf, dicke Beine, wenige große Fellflächen
#   Vorschau:  Blender -b --factory-startup --python bannermark/blender/stilu_tiere.py -- bild.png [namen …]
#   Bauen:     Blender -b --factory-startup --python bannermark/blender/stilu_tiere.py -- bauen [namen …]      schreibt assets/raw/um/tiere.glb
#   Einsetzen: node bannermark/tools/einsetzen.mjs assets/raw/um/tiere.glb
# Teile, Drehpunkte, Maße und Blickrichtung (+z) wie bei den alten Modellen (common, sea, civic, karten1, lands_b, karten4, dorf2, karte_himmel, luft): Der Spielcode bewegt sie mit denselben Gelenkwerten.
# Tiere kommen oft vor: Deshalb eigene sparsame Bauteile (schlauch, blatt, zacke) statt rohr und kugel; die Rundung macht die weiche Schattierung (extras.stoff = glatt)
import sys, os, contextlib; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
SCHW, HUF, HORN, WEIS = 0x17100c, 0x2c211b, 0xe6d8b6, 0xf6eedd
oben = lambda h: math.sin(h)
def fl(k, P, c, m='v'): faces(k, P, [tuple(range(len(P)))], [rgb(c)], m)
def schlauch(k, P, c, n=8, up=(0, 1, 0), pol=(.55, .55), m='v', fold=None, ph=-.5):
    """Schlauch durch die Ringe P = [(x, y, z, quer, hoch)]. c = Farbe oder f(Ring, Winkel): Winkel 0 rechts, pi/2 oben; Ring -1 und len-1 sind die Kuppen. pol = Wölbung der Enden (None offen). Gibt f(u, Winkel, Abstand) für Punkte auf der Haut"""
    N = len(P); R = []; u = Vector(up); V, F, C = [], [], []; f_ = c if callable(c) else (lambda j, h: c)
    for i, p in enumerate(P):
        d = (Vector(P[min(N - 1, i + 1)][:3]) - Vector(P[max(0, i - 1)][:3])).normalized(); x = u.cross(d); x = x.normalized() if x.length > .05 else Vector((1, 0, 0)); R.append((Vector(p[:3]), x, d.cross(x), d, p[3], p[4]))
    def pt(i, h, o=0.): a, x, z, d, r, s = R[i]; w = fold(i / (N - 1), h) if fold else 1; return a + x * (math.cos(h) * (r * w + o)) + z * (math.sin(h) * (s * w + o))
    for i in range(N): V += [tuple(pt(i, (w + ph) / n * TAU)) for w in range(n)]
    farbe = lambda j, h: rgb(f_(j, h))
    for i in range(N - 1):
        for w in range(n): v = (w + 1) % n; F.append((i * n + w, i * n + v, (i + 1) * n + v, (i + 1) * n + w)); C.append(farbe(i, w / n * TAU))
    for e, i, s in ((pol[0], 0, -1), (pol[1], N - 1, 1)):
        if e is None: continue
        a, x, z, d, r, t = R[i]; V.append(tuple(a + d * (s * e * min(r, t)))); q = len(V) - 1
        for w in range(n): v = (w + 1) % n; F.append((i * n + v, i * n + w, q) if s < 0 else (i * n + w, i * n + v, q)); C.append(farbe(-1 if s < 0 else N - 1, w / n * TAU))
    faces(k, V, F, C, m)
    def haut(t, h, o=0.): t = max(0., min(N - 1.001, t)); i = int(t); return pt(i, h, o).lerp(pt(i + 1, h, o), t - i)
    return haut
def blatt(k, c, a, b, q, w, d, t=.45, m='v', c2=None):
    """Blattform mit acht Flächen von a nach b: q = Richtung der Breite w, d = halbe Dicke, t = breiteste Stelle. Ohr, Flosse, Fellspitze"""
    a, b, q = Vector(a), Vector(b), Vector(q); x = (b - a).normalized(); q = (q - x * q.dot(x)).normalized(); z = x.cross(q); M_ = a.lerp(b, t); V = [a, b, M_ + q * w, M_ - q * w, M_ + z * d, M_ - z * d]; mi = sum((Vector(v) for v in V), Vector()) / 6; F = []
    for s in (4, 5):
        for f in ((0, 2, s), (2, 1, s), (1, 3, s), (3, 0, s)): A, B, C_ = (V[i] for i in f); F.append(f if (B - A).cross(C_ - A).dot((A + B + C_) / 3 - mi) > 0 else f[::-1])
    faces(k, [tuple(v) for v in V], F, [rgb(c)] * 4 + [rgb(c2 or tint(c, .86))] * 4, m)
def auge(k, x, y, z, r=.013, c=SCHW, c2=None):
    """Beide Augen; c2 = helle Iris dahinter"""
    for s in (1, -1):
        if c2: blatt(k, c2, (s * x, y - r * 1.15, z), (s * x, y + r * 1.15, z), (0, 0, 1), r * 1.25, r * .6, .5, c2=c2)
        blatt(k, c, (s * (x + (r * .55 if c2 else 0)), y - r, z + (r * .25 if c2 else 0)), (s * (x + (r * .55 if c2 else 0)), y + r, z + (r * .25 if c2 else 0)), (0, 0, 1), r * (.8 if c2 else .95), r * .7, .5, c2=c)
def zacke(k, c, a, b, r, n=3, quer=None):
    """Spitze ohne Boden: Geweihsprosse, Stachel, Kralle"""
    a, b = Vector(a), Vector(b); d = (b - a).normalized(); x = d.cross(Vector(quer or (0, 1, 0) if abs(d.y) < .9 else (1, 0, 0))).normalized(); z = d.cross(x); V = [a + x * math.cos(i / n * TAU) * r + z * math.sin(i / n * TAU) * r for i in range(n)] + [b]; faces(k, [tuple(v) for v in V], [(i, (i + 1) % n, n) for i in range(n)], [rgb(c)] * n)
def fleck(k, haut, u, h, a, b, c, n=6, o=.004):
    """Fellfleck auf der Haut: a = halbe Länge in Ringen, b = halbe Breite im Winkel"""
    P = [haut(u + math.cos(i / n * TAU) * a, h + math.sin(i / n * TAU) * b, o) for i in range(n)]; N_ = (P[2] - P[0]).cross(P[4 % n] - P[0]); mi = haut(u, h, .1) - haut(u, h); fl(k, [tuple(p) for p in (P if N_.dot(mi) > 0 else P[::-1])], c)
def beine(k, S, y, r, c, lo, hu, n=5, tatze=0., dick=1.35, hz=.0, knie=.5, kn=.84, fessel=.66):
    """Vier gleich gebaute Beine leg0…3. S = Hüftpunkte (x, z), y = Hüfthöhe, hz = so weit steht das hintere Knie zurück"""
    for i, (x, z) in enumerate(S):
        v = z > 0; b = -.0 if v else -hz
        with k.part(f'leg{i}', (x, y, z)): schlauch(k, [(0, y * .28, 0, r * dick, r * (1.5 if v else 1.95)), (0, -y * .12, b * .35, r * 1.18, r * (1.28 if v else 1.6)), (0, -y * knie, b, r * kn, r * .95), (0, -y * .8, b * .25, r * fessel, r * .74), (0, -y, .004 + tatze * .6, r * 1.02, r * 1.12 + tatze)], lambda j, h: (c, c, lo, hu, hu)[j], n, (0, 0, 1), (None, .0))
@contextlib.contextmanager
def haupt(k, p, s=1.):
    """Teil head am Drehpunkt p, alles darin um s vergrößert (großer, klarer Kopf)"""
    with k.part('head', p):
        with k.at((0, 0, 0), 0, s): yield
LZ = lambda x, v, h, x2=None: ((x, v), (-x, v), (x2 or x, -h), (-(x2 or x), -h))
# ====================================================================== Wild
def hirsch(c, d, hell, hl, x, zv, zh, y, kopf_, r, geweih, flecken=False, s=1., nase=SCHW):
    def f(k):
        beine(k, LZ(x, zv, zh), y, r, c, d, HUF, hz=.022)
        H = y + .095 * s; col = lambda j, h: WEIS if j < 0 or j == 0 and abs(math.cos(h)) < .75 and oben(h) > -.9 else hell if oben(h) < -.5 and j < 4 else d if flecken and oben(h) > .96 else c
        L = zv + zh; zz = lambda t: -zh - .085 * s + t * (L + .16 * s); P = [(0, H + .02 * s, zz(0), .05 * s, .058 * s), (0, H + .01 * s, zz(.14), .098 * s, .104 * s), (0, H - .005 * s, zz(.4), .104 * s, .104 * s), (0, H, zz(.68), .106 * s, .116 * s), (0, H + .035 * s, zz(.9), .083 * s, .104 * s), (0, H + .06 * s, zz(1), .045 * s, .06 * s)]; haut = schlauch(k, P, col, 10)
        if flecken: [fleck(k, haut, .9 + .62 * i + .3 * (j % 2), PI / 2 + e * (.42 + .5 * j), .13, .13, hell, 4) for e in (1, -1) for j in range(2) for i in range(5)]
        ky, kz = kopf_; A = Vector((0, H + .03 * s, zz(.84))); B = Vector((0, ky, kz)); m_ = A.lerp(B, .5) + Vector((0, -.008, .012)); schlauch(k, [(*A, .07 * s, .088 * s), (*m_, .052 * s, .064 * s), (*B, .046 * s, .05 * s)], lambda j, h: hell if oben(h) < -.8 else c, 8, (0, 1, .2), (None, .5))
        blatt(k, WEIS if not flecken else c, (0, H + .045 * s, zz(.02)), (0, H - .03 * s, zz(0) - .055 * s), (1, 0, 0), .024 * s, .014, .6, c2=c)
        with k.part('head', (0, ky, kz)):
            schlauch(k, [(0, .012 * hl, -.05 * hl, .042 * hl, .046 * hl), (0, .02 * hl, .0, .06 * hl, .062 * hl), (0, .008 * hl, .05 * hl, .051 * hl, .052 * hl), (0, -.018 * hl, .1 * hl, .034 * hl, .035 * hl), (0, -.027 * hl, .135 * hl, .027 * hl, .028 * hl)], lambda j, h: nase if j == 4 else WEIS if j == 3 or j == 2 and oben(h) < -.3 else d if oben(h) > .9 and j > 0 else c, 8)
            for e in (1, -1): blatt(k, c, (e * .034 * hl, .05 * hl, -.02 * hl), (e * .128 * hl, .062 * hl, -.035 * hl), (0, .7, 1), .032 * hl, .014, .5, c2=mix(c, hell, .3)); geweih(k, e, hl)
            auge(k, .053 * hl, .03 * hl, .035 * hl, .0135 * hl)
    return f
def geweih_(c, hoch=1., weit=1., r=.0135):
    def g(k, e, s):
        P = [(e * .024, .055, -.006), (e * .07 * weit, .12 * hoch, -.05), (e * .12 * weit, .2 * hoch, -.05), (e * .105 * weit, .285 * hoch, .0)]; schlauch(k, [(*p, q, q) for p, q in zip(P, (r * 1.1, r, r * .9, r * .4))], lambda j, h: tint(c, .85 + .12 * j), 4, (0, 0, 1), (None, 1.))
        for a, b in ((P[1], (e * .055 * weit, .165 * hoch, .035)), (P[2], (e * .175 * weit, .25 * hoch, -.085)), (P[2], (e * .135 * weit, .235 * hoch, .02))): zacke(k, tint(c, 1.15), a, b, r * .8)
    return g
deer = hirsch(0xab6f3e, 0x7c4a2a, 0xf0dcb8, 1.34, .05, .12, .12, .28, (.58, .25), .0305, geweih_(0xd6b27c, .74, .95), s=1.03)
sika = hirsch(0xb0673a, 0x6c3e22, 0xfaeeda, 1.32, .06, .18, .2, .36, (.68, .33), .0315, geweih_(0xd2ad78, 1.0, 1.15), True, 1.1)
def oryx(k):
    """Spießbock: heller Leib mit schwarzem Flankenband, schwarz-weiße Maske, lange gerade Hörner"""
    C, D, L = 0xdcc398, 0x33261f, 0xf7eedb; beine(k, LZ(.075, .22, .24, .07), .4, .036, C, L, D, hz=.028)
    schlauch(k, [(0, .52, -.335, .06, .075), (0, .5, -.25, .12, .13), (0, .485, -.06, .13, .13), (0, .495, .12, .132, .145), (0, .54, .26, .1, .125), (0, .57, .33, .055, .07)], lambda j, h: L if oben(h) < -.3 else D if 0 < j < 4 and abs(oben(h)) < .1 else C, 14)
    schlauch(k, [(0, .55, .22, .085, .105), (0, .65, .335, .062, .076), (0, .76, .41, .052, .056)], lambda j, h: D if oben(h) < -.8 else C, 8, (0, 1, .2), (None, .5)); schlauch(k, [(0, .55, -.33, .018, .018), (0, .44, -.41, .014, .014), (0, .36, -.415, .034, .034)], lambda j, h: C if j < 1 else D, 4, (0, 0, 1), (None, 1.6))
    with haupt(k, (0, .76, .41), 1.2):
        schlauch(k, [(0, .012, -.055, .046, .05), (0, .022, .0, .065, .068), (0, .0, .065, .054, .056), (0, -.035, .13, .037, .038), (0, -.05, .175, .031, .031)], lambda j, h: D if j == 4 else L if j in (0, 3) else D if j == 2 else (D if abs(math.cos(h)) > .6 else L), 8); auge(k, .058, .034, .035, .0135)
        for s in (1, -1): schlauch(k, [(s * .028, .062, -.015, .021, .021), (s * .05, .25, -.08, .016, .016), (s * .066, .46, -.19, .007, .007)], lambda j, h: D if j else 0x4a3a30, 5, (0, 0, 1), (None, 3)); blatt(k, C, (s * .04, .045, -.03), (s * .135, .06, -.06), (0, .4, 1), .028, .012, .5, c2=L)
def ibex(k):
    """Steinbock: gedrungen, Ziegenbart, riesige nach hinten gebogene Hörner mit Wülsten"""
    C, D, L = 0xa9835a, 0x5c4331, 0xe6d3ac; beine(k, LZ(.07, .17, .17), .27, .032, C, D, HUF, hz=.02)
    schlauch(k, [(0, .385, -.26, .05, .06), (0, .375, -.19, .105, .115), (0, .36, -.03, .115, .115), (0, .37, .11, .116, .128), (0, .41, .215, .085, .105), (0, .44, .265, .05, .06)], lambda j, h: L if oben(h) < -.5 else D if oben(h) > .95 or j < 0 else C, 12)
    schlauch(k, [(0, .42, .18, .078, .095), (0, .48, .25, .06, .072), (0, .53, .3, .05, .054)], lambda j, h: D if oben(h) < -.8 else C, 8, (0, 1, .2), (None, .5)); blatt(k, D, (0, .44, .27), (0, .26, .275), (1, 0, 0), .05, .035, .3)
    with haupt(k, (0, .53, .3), 1.22):
        schlauch(k, [(0, .012, -.05, .043, .047), (0, .022, .0, .06, .063), (0, .005, .055, .051, .051), (0, -.025, .105, .036, .035), (0, -.035, .135, .029, .027)], lambda j, h: SCHW if j == 4 else L if j == 3 else D if oben(h) > .9 else C, 8); auge(k, .053, .034, .035, .0125, 0x1a120c, 0xe8c060); blatt(k, D, (0, -.04, .075), (0, -.17, .07), (1, 0, 0), .026, .02, .3)
        for q in (1, -1):
            P = [(.026, .05, .005, .034), (.045, .15, -.015, .033), (.064, .225, -.075, .029), (.082, .265, -.16, .024), (.092, .25, -.25, .018), (.095, .19, -.315, .009)]; schlauch(k, [(q * x, y, z, r, r) for x, y, z, r in P], lambda j, h: 0x9a835e if j % 2 else 0x7a6546, 6, (1, 0, 0), (None, 1.2))
            for j in range(4):
                for t in (.25, .75): a, b = Vector(P[j][:3]), Vector(P[j + 1][:3]); p = a.lerp(b, t); d = (b - a).normalized() * .008; r = (P[j][3] + (P[j + 1][3] - P[j][3]) * t) * 1.16; M_ = Vector((q, 1, 1)); p, d = Vector((p.x * q, p.y, p.z)), Vector((d.x * q, d.y, d.z)); schlauch(k, [(*(p - d), r, r), (*(p + d), r, r)], 0x5c4a33, 6, (1, 0, 0), (.0, .0))
            blatt(k, C, (q * .045, .04, -.025), (q * .12, .03, -.045), (0, .4, 1), .024, .011, .5, c2=L)
    with k.part('tail', (0, .38, -.27)): blatt(k, D, (0, .02, .02), (0, .035, -.07), (1, 0, 0), .024, .016, .5)
def horn_(k, q, P, c, n=5, up=(0, 0, 1)): schlauch(k, [(q * x, y, z, r, r) for x, y, z, r in P], c, n, up, (None, 2.))
def bison(k):
    """Bison: gewaltiger dunkler Buckel, schmaler hellerer Hinterleib, Bart und kurze Hörner"""
    C, D, M_, L = 0x96643c, 0x46301f, 0x6b452a, 0x7d5636; beine(k, LZ(.12, .24, .3, .1), .27, .05, M_, D, HUF, dick=1.45, hz=.025)
    schlauch(k, [(0, .39, -.47, .07, .09), (0, .385, -.38, .15, .155), (0, .38, -.18, .17, .165), (0, .415, .02, .195, .215), (0, .455, .17, .215, .255), (0, .43, .32, .185, .21), (0, .4, .41, .1, .12)], lambda j, h: D if j > 2 else M_ if oben(h) > .6 or j < 0 else C, 11)
    n = 9      # Zottelkragen hinter dem Buckel: ausgefranster Rand über dem helleren Leib
    schlauch(k, [(0, .415, -.02, .2, .222), (0, .44, .09, .218, .252), (0, .46, .18, .222, .268)], lambda j, h: M_ if j < 1 else D, 12, pol=(None, None), fold=lambda t, h: 1 + (1 - t) * .05 * math.cos(h * 6)); [blatt(k, D, (q * x, .34, z), (q * x * .96, .11 + .03 * (i % 2), z - .01), (0, 0, 1), .06, .035, .35) for q in (1, -1) for i, (x, z) in enumerate(((.15, .3), (.17, .2), (.165, .1)))]
    schlauch(k, [(0, .43, -.46, .022, .022), (0, .31, -.53, .016, .016), (0, .24, -.53, .034, .034)], lambda j, h: M_ if j < 1 else D, 4, (0, 0, 1), (None, 1.4))
    with haupt(k, (0, .42, .38), 1.08):
        schlauch(k, [(0, .03, -.05, .115, .13), (0, .02, .04, .145, .155), (0, -.045, .13, .112, .115), (0, -.1, .195, .076, .072)], lambda j, h: 0x241811 if j == 3 else L if j == 2 else D, 9, pol=(.3, .5)); schlauch(k, [(0, .12, -.03, .09, .05), (0, .135, .04, .115, .075), (0, .085, .115, .07, .045)], tint(D, 1.25), 8); blatt(k, D, (0, -.06, .1), (0, -.27, .08), (1, 0, 0), .075, .06, .25)
        for q in (1, -1): horn_(k, q, ((.1, .075, .03, .036), (.185, .09, .035, .03), (.215, .17, .05, .018)), lambda j, h: HORN if j else 0xb8a680); blatt(k, M_, (q * .12, .03, -.005), (q * .2, .0, -.03), (0, .3, 1), .03, .015, .5)
        auge(k, .118, .0, .1, .016)
def rind(k):
    """Rind: weiß mit großen braunen Flecken, rosa Maul, kurze Hörner"""
    W, B, N = 0xf7edd9, 0x9a5226, 0xe8a495; beine(k, LZ(.08, .18, .21, .085), .26, .037, W, W, HUF, n=4, dick=1.4, hz=.02)
    haut = schlauch(k, [(0, .37, -.31, .07, .08), (0, .365, -.25, .145, .14), (0, .35, -.07, .168, .158), (0, .35, .1, .164, .156), (0, .38, .22, .125, .138), (0, .41, .29, .07, .085)], W, 9)
    for u, h, a, b in ((1.0, 1.05, .75, .8), (3.0, 2.3, .85, .75), (1.9, 3.35, .7, .5), (3.1, .1, .6, .55)):      # Flecken: gewölbte Kappen auf der Haut
        p = haut(u, h, -.012); r = haut(u, h, .1) - haut(u, h); r.normalize(); q = r.cross(Vector((0, 0, 1))).normalized(); z = q.cross(r); K_ = [(haut(u + math.cos(w / 7 * TAU) * a * .85, h + math.sin(w / 7 * TAU) * b * .85, .004)) for w in range(7)]; m_ = haut(u, h, .02); F = [(w, (w + 1) % 7, 7) for w in range(7)]; n_ = (K_[1] - K_[0]).cross(m_ - K_[0]); faces(k, [tuple(v) for v in K_ + [m_]], [f if n_.dot(r) > 0 else f[::-1] for f in F], [rgb(B)] * 9)
    schlauch(k, [(0, .4, .22, .085, .1), (0, .46, .29, .068, .075)], W, 6, (0, 1, .2), (None, .4)); schlauch(k, [(0, .41, -.31, .016, .016), (0, .29, -.37, .012, .012), (0, .2, -.37, .03, .03)], lambda j, h: W if j < 1 else B, 3, (0, 0, 1), (None, 1.6)); blatt(k, N, (0, .215, -.06), (0, .215, -.2), (1, 0, 0), .055, .035, .5)
    with haupt(k, (0, .46, .29), 1.16):
        schlauch(k, [(0, .035, -.03, .062, .062), (0, .04, .035, .088, .08), (0, .005, .11, .07, .066), (0, -.022, .165, .064, .056), (0, -.028, .195, .05, .044)], lambda j, h: N if j > 2 else W if abs(math.cos(h)) < .45 and oben(h) > 0 else B, 7); auge(k, .078, .045, .075, .0145)
        for q in (1, -1): blatt(k, B, (q * .06, .07, .0), (q * .165, .05, -.02), (0, .4, 1), .032, .014, .5, c2=N); horn_(k, q, ((.04, .1, .005, .022), (.1, .125, .005, .018), (.115, .18, .03, .008)), lambda j, h: HORN, 3); blatt(k, 0x8a4a44, (q * .024, -.016, .205), (q * .034, .0, .2), (0, 0, 1), .007, .006, .5)
def schaf(k):
    """Schaf: dicke Wollwolke, dunkles Gesicht, Schopf"""
    W, D = 0xf6efdf, 0x3a2f2c; beine(k, LZ(.06, .1, .1), .14, .024, W, D, 0x1f1815, dick=1.5)
    schlauch(k, [(0, .25, -.185, .075, .08), (0, .25, -.135, .128, .118), (0, .245, -.06, .125, .115), (0, .25, .02, .137, .124), (0, .255, .095, .124, .117), (0, .275, .16, .085, .09)], lambda j, h: W, 11, fold=lambda t, h: 1 + .055 * math.cos(h * 5.5 + t * 20)); schlauch(k, [(0, .25, -.2, .034, .034), (0, .22, -.225, .03, .03)], W, 5, (0, 0, 1), (.5, .8))
    with haupt(k, (0, .3, .2), 1.22):
        schlauch(k, [(0, .005, -.045, .05, .05), (0, .01, .01, .054, .056), (0, -.016, .065, .041, .042), (0, -.03, .095, .03, .03)], D, 7); schlauch(k, [(0, .035, -.045, .055, .035), (0, .048, -.005, .062, .042), (0, .045, .035, .038, .026)], W, 7, fold=lambda t, h: 1 + .1 * math.cos(h * 3.5 + t * 9)); auge(k, .046, .01, .035, .0115, SCHW, 0xf3e3bc)
        for q in (1, -1): blatt(k, D, (q * .038, .015, -.01), (q * .11, -.018, -.015), (0, .3, 1), .022, .012, .5)
def wasserbueffel(k):
    """Wasserbüffel: graubraun, weit ausladende flache Hörner"""
    C, D, L = 0x6a6058, 0x453c37, 0x9a8b7c; beine(k, LZ(.11, .23, .25), .24, .047, C, L, 0x241d19, dick=1.45, hz=.02)
    schlauch(k, [(0, .38, -.41, .08, .095), (0, .375, -.33, .155, .155), (0, .365, -.13, .185, .175), (0, .37, .06, .185, .178), (0, .39, .22, .158, .165), (0, .4, .33, .1, .115)], lambda j, h: L if oben(h) < -.8 else C, 11); schlauch(k, [(0, .4, .24, .12, .13), (0, .41, .34, .1, .11), (0, .41, .42, .078, .082)], C, 8, pol=(None, .4))
    with haupt(k, (0, .41, .42), 1.1):
        schlauch(k, [(0, .02, -.055, .078, .085), (0, .025, .02, .1, .096), (0, -.03, .105, .074, .074), (0, -.062, .17, .062, .055), (0, -.072, .205, .046, .04)], lambda j, h: 0x241d19 if j == 4 else L if j == 3 else D if oben(h) > .8 else C, 9); auge(k, .09, .03, .065, .0145, SCHW, 0xd9b27a)
        for q in (1, -1): horn_(k, q, ((.05, .085, .0, .043), (.17, .105, -.025, .04), (.285, .115, -.09, .032), (.345, .135, -.19, .021), (.33, .165, -.27, .009)), lambda j, h: (0xa89878, 0xb8a684, 0xcdbb94, 0xe2d2aa, HORN)[j], 6, (0, 1, 0)); blatt(k, C, (q * .085, .02, -.02), (q * .19, -.005, -.03), (0, .3, 1), .034, .015, .5, c2=L)
    with k.part('tail', (0, .4, -.42)): schlauch(k, [(0, .02, .03, .022, .022), (0, -.12, -.045, .014, .014), (0, -.19, -.045, .03, .03)], lambda j, h: C if j < 1 else D, 4, (0, 0, 1), (None, 1.8))
def moschus(k):
    """Moschusochse: bodenlanger Zottelrock, heller Sattel, helle Hornplatte"""
    C, D, L, H = 0x5c3f2a, 0x3a281c, 0xb39466, 0xcbb88e; beine(k, LZ(.1, .2, .23), .2, .044, D, 0xd6c6a0, 0x241d19, dick=1.3)
    schlauch(k, [(0, .36, -.4, .08, .1), (0, .365, -.33, .16, .165), (0, .375, -.14, .185, .185), (0, .4, .05, .19, .2), (0, .42, .2, .175, .185), (0, .4, .32, .11, .13)], lambda j, h: L if oben(h) > .75 and j in (1, 2) else D if oben(h) > .8 else C, 11)
    n = 18; B = [(-.43, .0)]; R0 = [(math.cos(i / n * TAU) * .172, .37, math.sin(i / n * TAU) * .37 - .03) for i in range(n)]; R1 = [(math.cos(i / n * TAU) * .212, .2 + .02 * (i % 2), math.sin(i / n * TAU) * .41 - .03) for i in range(n)]; R2 = [(math.cos(i / n * TAU) * (.2 if i % 2 else .218), .1 if i % 2 else .045, math.sin(i / n * TAU) * (.395 if i % 2 else .415) - .03) for i in range(n)]      # Zottelrock mit gezacktem Saum
    F = [f for a in (0, n) for i in range(n) for f in [(a + i, a + (i + 1) % n, a + n + (i + 1) % n, a + n + i)]]; C_ = [tuple(x * (1.12 if i % 2 else .92) for x in rgb(C if a == 0 else mix(C, D, .45))) for a in (0, n) for i in range(n)]; faces(k, R0 + R1 + R2, F, C_)
    with haupt(k, (0, .38, .37), 1.08):
        schlauch(k, [(0, .02, -.06, .09, .105), (0, .02, .02, .112, .11), (0, -.045, .09, .085, .083), (0, -.085, .135, .062, .057)], lambda j, h: L if j == 3 else D if j < 2 else C, 9); auge(k, .095, .005, .065, .014, SCHW, 0xd9a860); schlauch(k, [(-.09, .085, .0, .018, .05), (-.022, .108, .01, .022, .06), (.022, .108, .01, .022, .06), (.09, .085, .0, .018, .05)], H, 6, (0, 0, 1), (.3, .3)); blatt(k, D, (0, -.05, .06), (0, -.21, .04), (1, 0, 0), .07, .05, .25)
        for q in (1, -1): horn_(k, q, ((.07, .085, .005, .036), (.118, .03, .02, .032), (.14, -.045, .05, .026), (.165, -.055, .11, .017), (.18, -.005, .15, .007)), lambda j, h: (H, H, 0xd0bd90, 0x8a7450, 0x5c4a33)[j], 6)
    with k.part('tail', (0, .34, -.4)): blatt(k, C, (0, .04, .02), (0, -.11, -.05), (1, 0, 0), .05, .03, .5)
def tapir(k):
    """Tapir: schwarz mit breitem weißem Sattel, kurzer Rüssel"""
    C, W, D = 0x3d3736, 0xeee6d6, 0x2a2523; beine(k, LZ(.085, .19, .2), .2, .038, C, C, 0x8a7a6c, dick=1.4, hz=.012)
    schlauch(k, [(0, .3, -.33, .07, .08), (0, .295, -.26, .125, .125), (0, .29, -.1, .145, .142), (0, .29, .04, .142, .142), (0, .3, .17, .126, .13), (0, .32, .27, .085, .095), (0, .33, .33, .066, .07)], lambda j, h: W if j < 3 and (j > 0 or oben(h) > -.3) else C, 10)
    with haupt(k, (0, .33, .32), 1.12):
        schlauch(k, [(0, .01, -.05, .066, .07), (0, .018, .03, .078, .076), (0, -.008, .105, .058, .058), (0, -.04, .165, .037, .038), (0, -.075, .21, .029, .03), (0, -.105, .222, .022, .022)], lambda j, h: tint(C, 1.3) if j > 2 else C, 8); auge(k, .069, .025, .07, .013, SCHW, 0xd8b888)
        for q in (1, -1): blatt(k, C, (q * .045, .06, -.01), (q * .07, .135, -.02), (1, 0, .2), .027, .012, .5); blatt(k, W, (q * .058, .105, -.012), (q * .073, .142, -.02), (1, 0, .2), .014, .013, .5, c2=W)
    with k.part('tail', (0, .29, -.33)): blatt(k, C, (0, .02, .02), (0, -.03, -.05), (1, 0, 0), .022, .016, .4)
def wildschwein(k):
    """Keiler: Keil mit hoher Schulter, Borstenkamm, Rüssel und Hauer"""
    C, D, L = 0x7a5640, 0x33251d, 0xa37c5a; beine(k, LZ(.075, .17, .2, .07), .2, .034, C, D, 0x1c1512, dick=1.45, hz=.015)
    schlauch(k, [(0, .32, -.31, .05, .065), (0, .32, -.24, .118, .125), (0, .315, -.08, .14, .145), (0, .34, .08, .146, .172), (0, .345, .2, .128, .155), (0, .33, .28, .09, .11)], lambda j, h: L if oben(h) < -.5 else C, 10)
    Z = [(-.22, .43, .05), (-.1, .45, .065), (.02, .49, .08), (.13, .505, .085), (.23, .475, .07)]; [blatt(k, D, (0, y - .05, z + .07), (0, y + h * .6, z - .09), (1, 0, 0), .034, .05, .4) for z, y, h in Z]; schlauch(k, [(0, .36, -.32, .013, .013), (.02, .33, -.37, .011, .011), (.0, .29, -.375, .02, .02)], D, 4, (0, 0, 1), (None, 1.5))
    with haupt(k, (0, .32, .27), 1.14):
        schlauch(k, [(0, .015, -.05, .095, .11), (0, .005, .03, .094, .1), (0, -.035, .115, .064, .066), (0, -.057, .18, .046, .045), (0, -.06, .222, .046, .046)], lambda j, h: 0xc98a78 if j == 4 else D if oben(h) > .5 and j < 2 else tint(C, .88) if j == 2 else C, 8, pol=(.3, .1)); auge(k, .078, .02, .075, .0125, SCHW, 0xe0a850); [blatt(k, 0x2a1a16, (s * .015, -.075, .227), (s * .015, -.045, .227), (1, 0, 0), .009, .006, .5) for s in (1, -1)]
        for s in (1, -1): horn_(k, s, ((.04, -.08, .155, .0155), (.072, -.07, .18, .014), (.076, -.015, .185, .006)), 0xfaf0d8, 4); blatt(k, D, (s * .06, .07, -.02), (s * .095, .165, -.035), (1, 0, .3), .034, .015, .4, c2=C)
def waran(k):
    """Waran: flach, breiter Kopf, heller Bauch, dunkle Bänder bis in den langen Schwanz"""
    C, D, L, G = 0xa8955a, 0x564528, 0xe2d6a2, 0xd9c272; haut = schlauch(k, [(0, .115, -.3, .05, .045), (0, .12, -.22, .084, .066), (0, .128, -.05, .108, .082), (0, .132, .1, .1, .078), (0, .145, .19, .066, .058), (0, .15, .23, .052, .046)], lambda j, h: L if oben(h) < -.3 else D if j % 2 else C, 9)
    [fleck(k, haut, u, PI / 2 + e, .2, .2, G, 4) for u in (.9, 1.9, 2.9) for e in (-.62, 0, .62)]
    for i, (x, z) in enumerate(((.08, .13), (-.08, .13), (.075, -.17), (-.075, -.17))):
        s = 1 if x > 0 else -1
        with k.part(f'leg{i}', (x, .11, z)): schlauch(k, [(-s * .02, .0, 0, .036, .036), (s * .1, -.012, .015, .032, .03), (s * .125, -.085, .035, .024, .024)][::s], C, 5, (0, 0, 1), (.3, .3)); [zacke(k, D, (s * .125 + a * .018, -.098, .04), (s * .13 + a * .045, -.106, .1), .013) for a in (-1, 0, 1)]
    schlauch(k, [(0, .115, -.28, .055, .05), (.015, .1, -.4, .042, .04), (-.01, .08, -.53, .032, .031), (-.02, .055, -.66, .023, .023), (.045, .03, -.8, .01, .012)], lambda j, h: L if oben(h) < -.5 else D if j % 2 else C, 7, pol=(None, 2.))
    with haupt(k, (0, .15, .21), 1.2):
        schlauch(k, [(0, .0, -.04, .046, .042), (0, .012, .025, .064, .05), (0, .006, .095, .05, .036), (0, -.003, .15, .034, .023)], lambda j, h: L if oben(h) < -.3 else D if j == 0 else C, 8, pol=(None, .6)); auge(k, .052, .03, .05, .011, SCHW, 0xf0b440); [blatt(k, 0xc8405e, (0, -.006, .165), (s * .016, -.01, .225), (1, 0, 0), .006, .003, .3) for s in (1, -1)]
def kaiman(k):
    """Kaiman halb im Wasser: breiter Rücken mit zwei Kämmen, lange Schnauze mit Zähnen"""
    C, D, L = 0x6d8a40, 0x44602e, 0xdcd69c; B = lambda j, h: L if oben(h) < -.3 else D if oben(h) > .6 else C
    schlauch(k, [(0, .0, -.3, .055, .05), (0, .005, -.2, .1, .075), (0, .012, -.02, .135, .092), (0, .01, .14, .112, .08), (0, .01, .25, .07, .058)], B, 9); [blatt(k, tint(D, .8), (s * x, y, z + .05), (s * x, y + .05, z - .05), (1, 0, 0), .022, .03, .5) for z, x, y in ((-.18, .045, .055), (-.08, .055, .078), (.03, .055, .08), (.13, .045, .062)) for s in (1, -1)]
    for q in (1, -1):
        for z, d in ((.13, .05), (-.16, -.03)): schlauch(k, [(q * .08, .0, z, .038, .034), (q * .185, -.03, z + d, .032, .026), (q * .23, -.055, z + d + .05, .034, .014)][::q], C, 5, (0, 1, 0), (.4, .4))
    with k.part('head', (0, .015, .24)):
        schlauch(k, [(0, .015, -.04, .068, .05), (0, .025, .035, .086, .05), (0, .016, .1, .062, .036), (0, .012, .22, .044, .027), (0, .018, .3, .05, .031)], lambda j, h: L if oben(h) < -.5 else D if oben(h) > .6 and j < 2 else C, 8, pol=(None, .5)); schlauch(k, [(0, -.03, .0, .06, .026), (0, -.028, .09, .05, .02), (0, -.024, .29, .034, .016)], L, 6, pol=(None, .6))
        for q in (1, -1): blatt(k, C, (q * .05, .05, .01), (q * .05, .085, .065), (1, 0, 0), .028, .025, .55); blatt(k, 0xf2cc48, (q * .062, .06, .06), (q * .064, .09, .062), (0, 0, 1), .014, .013, .5, c2=0xf2cc48); blatt(k, D, (q * .018, .04, .27), (q * .022, .05, .315), (1, 0, 0), .015, .013, .5); [zacke(k, 0xfbf3dc, (q * x, .004, z), (q * (x + .004), -.03, z), .009) for x, z in ((.06, .1), (.05, .16), (.044, .22), (.048, .29))]
    with k.part('tail', (0, .0, -.28)):
        schlauch(k, [(0, 0, .03, .06, .055), (.005, 0, -.12, .05, .05), (.03, 0, -.28, .034, .037), (.085, 0, -.44, .012, .02)], B, 7, pol=(None, 1.4)); [blatt(k, tint(D, .8), (x, y, z + .05), (x, y + .055, z - .04), (1, 0, 0), .014, .03, .5) for z, y, x in ((-.05, .04, .003), (-.15, .035, .012), (-.25, .028, .027), (-.34, .018, .05))]
def raub(C, D, L, schnauze, iris, katze=False):
    """Wolf und Jaguar: gleiche Gelenke"""
    def f(k):
        beine(k, LZ(.055, .16, .17), .21, .03 if not katze else .033, C, L if not katze else C, L, dick=1.4, tatze=.012, hz=.022, fessel=.74); hoch = 0 if katze else .01
        P = [(0, .295, -.245, .045, .055), (0, .292, -.18, .084, .088), (0, .28, -.05, .078, .08), (0, .288, .07, .088, .098), (0, .315, .16, .09, .102 + hoch), (0, .345, .215, .062, .072)]; haut = schlauch(k, P, lambda j, h: L if oben(h) < -.5 else D if oben(h) > .5 and not katze and j >= 0 else C, 10)
        schlauch(k, [(0, .33, .15, .08, .09), (0, .36, .21, .07, .074), (0, .375, .25, .06, .06)], lambda j, h: D if oben(h) > .5 and not katze else L if oben(h) < -.5 else C, 8, (0, 1, .2), (None, .4))
        if katze:
            for e in (1, -1):
                for i, (u, a) in enumerate([(.8 + .72 * i, .5 + .62 * j + .25 * (i % 2)) for j in range(2) for i in range(5)]): fleck(k, haut, u, PI / 2 + e * a, .25, .24, D, 5); i % 2 and fleck(k, haut, u, PI / 2 + e * a, .11, .1, 0xc07c30, 4, .006)
            schlauch(k, [(0, .31, -.24, .027, .027), (0, .24, -.335, .025, .025), (0, .18, -.41, .024, .024), (0, .2, -.49, .026, .026)], lambda j, h: D if j % 2 else C, 5, (0, 0, 1), (None, .8))
        else:
            schlauch(k, [(0, .305, -.23, .03, .03), (0, .27, -.31, .052, .052), (0, .2, -.385, .042, .042)], lambda j, h: D if j < 1 else C if j < 2 else L, 6, (0, 0, 1), (None, 1.5)); schlauch(k, [(0, .312, .045, .09, .102), (0, .335, .13, .108, .122), (0, .36, .2, .085, .095)], lambda j, h: L if oben(h) < -.5 else D, 10, pol=(None, None), fold=lambda t, h: 1 + (1 - t) * .1 * math.cos(h * 5 + PI / 2))
        with haupt(k, (0, .37, .24), (1.3, 1.3, 1.3) if katze else (1.42, 1.42, 1.14)):
            if katze: schlauch(k, [(0, .01, -.045, .06, .06), (0, .025, .015, .084, .076), (0, .008, .07, .06, .052), (0, -.01, .105, .038, .034)], lambda j, h: 0x3a241c if j == 3 else L if j == 2 or oben(h) < -.5 else C, 9); [(blatt(k, C, (q * .045, .07, .005), (q * .066, .125, -.005), (1, 0, 0), .028, .016, .4, c2=D), fleck_(k, D, (q * .03, .096, .03)), fleck_(k, D, (q * .066, .055, .02))) for q in (1, -1)]
            else:
                schlauch(k, [(0, .015, -.045, .062, .064), (0, .028, .015, .078, .072), (0, .01, .065, .052, .048), (0, -.008, .12, .032, .03), (0, -.01, .155, .025, .023)], lambda j, h: 0x1c1512 if j == 4 else L if oben(h) < .1 and j > 0 else D if oben(h) > .5 else C, 8); [(blatt(k, D, (q * .042, .055, -.005), (q * .062, .165, -.02), (1, 0, 0), .04, .024, .35, c2=C), blatt(k, L, (q * .055, .015, .02), (q * .1, -.03, -.04), (0, 1, 0), .03, .016, .4)) for q in (1, -1)]
            auge(k, .05 if not katze else .054, .042, .062, .0105, SCHW, iris)
    return f
def fleck_(k, c, p, r=.012): blatt(k, c, (p[0] - r, p[1], p[2]), (p[0] + r, p[1], p[2]), (0, 0, 1), r, r * .6, .5, c2=c)
# ====================================================================== Hof
def huhn(c, c2, schwanz):
    def f(k):
        for s in (1, -1): schlauch(k, [(s * .024, .065, 0, .0085, .0085), (s * .024, .008, .004, .007, .007)], 0xe8a22c, 4, (0, 0, 1), (None, None)); [zacke(k, 0xe8a22c, (s * .024, .006, .0), (s * .024 + a, .004, z), .008) for a, z in ((-.018, .032), (.018, .032), (0, -.022))]
        schlauch(k, [(0, .15, -.105, .016, .026), (0, .12, -.07, .048, .05), (0, .1, -.015, .066, .057), (0, .11, .04, .053, .053), (0, .145, .062, .032, .034)], lambda j, h: c, 10, pol=(.6, .5))
        for s in (1, -1): blatt(k, c2, (s * .05, .115, .045), (s * .066, .115, -.085), (0, 1, 0), .034, .014, .4)
        for i, x in enumerate((-.022, 0, .022)): schlauch(k, [(x, .125, -.075, .014, .016), (x * 1.5, .185, -.115, .016, .02), (x * 1.8, .2, -.15, .01, .013)], schwanz, 5, (1, 0, 0), (None, 1.2))
        with k.part('head', (0, .135, .055)):
            schlauch(k, [(0, -.022, -.01, .034, .034), (0, .02, .002, .026, .028), (0, .05, .01, .033, .034), (0, .074, .01, .022, .024)], c, 8, (0, 0, 1), (.4, .5)); zacke(k, 0xf0a830, (0, .05, .034), (0, .04, .074), .013, 4); blatt(k, 0xd8342c, (0, .066, .034), (0, .098, -.02), (0, 1, 0), .02, .008, .5, c2=0xd8342c); blatt(k, 0xd8342c, (0, .04, .04), (0, .006, .04), (0, 0, 1), .011, .009, .6, c2=0xd8342c); auge(k, .03, .058, .024, .0062)
    return f
def hund(c, c2, ohr):
    def f(k):
        beine(k, ((.034, .07), (-.034, .07), (.034, -.095), (-.034, -.095)), .15, .0195, c, c, c2, 6, .009, dick=1.25, hz=.012, fessel=.8)
        schlauch(k, [(0, .175, -.135, .03, .036), (0, .172, -.095, .054, .056), (0, .166, -.02, .052, .053), (0, .168, .045, .06, .064), (0, .185, .09, .05, .054), (0, .2, .11, .036, .038)], lambda j, h: c2 if oben(h) < -.5 and j > 1 else ohr if oben(h) > .8 and 0 < j < 3 else c, 10); blatt(k, c2, (0, .195, .125), (0, .115, .1), (1, 0, 0), .034, .02, .4, c2=c2)
        with k.part('head', (0, .2, .1)):
            schlauch(k, [(0, -.035, -.022, .042, .044), (0, .008, .008, .037, .039)], c, 8, (0, 0, 1), (None, None)); schlauch(k, [(0, .04, -.015, .042, .04), (0, .05, .025, .056, .05), (0, .038, .06, .038, .034), (0, .028, .095, .026, .024), (0, .028, .115, .019, .017)], lambda j, h: c2 if j > 1 or oben(h) < -.4 or abs(math.cos(h)) < .4 and oben(h) > 0 and j > 0 else c, 9); blatt(k, 0x1a1412, (-.013, .038, .122), (.013, .038, .122), (0, 1, 0), .009, .011, .5, c2=0x1a1412); auge(k, .037, .062, .052, .0085)
            for s in (1, -1): blatt(k, ohr, (s * .034, .088, .008), (s * .066, .018, .028), (0, 0, 1), .024, .011, .6)
            schlauch(k, [(0, -.022, -.014, .0475, .05), (0, -.004, .0, .0465, .049)], T, 10, (0, 0, 1), (.0, .0), 't')
        with k.part('tail', (0, .18, -.12)): schlauch(k, [(0, -.006, .015, .019, .019), (0, .035, -.035, .018, .018), (0, .085, -.05, .017, .017), (0, .115, -.035, .01, .01)], lambda j, h: c2 if j > 1 else c, 6, (0, 0, 1), (None, 1.2))
    return f
def katze(c, c2, ring=None):
    def f(k):
        schlauch(k, [(0, .008, -.03, .05, .046), (0, .045, -.032, .055, .052), (0, .088, -.01, .043, .042), (0, .12, .01, .031, .032)], lambda j, h: ring if ring and j == 1 and oben(h) < .2 else c, 10, (0, 0, 1), (None, None)); blatt(k, c2, (0, .122, .034), (0, .03, .034), (1, 0, 0), .026, .02, .35, c2=c2)
        for s in (1, -1): schlauch(k, [(s * .019, .085, .018, .016, .018), (s * .018, .03, .032, .0125, .013), (s * .018, .006, .04, .015, .019)], lambda j, h: c if j < 1 else c2, 6, (0, 0, 1), (None, .0)); blatt(k, c, (s * .042, .004, -.045), (s * .042, .04, .03), (0, 1, 0), .024, .018, .5)
        with k.part('head', (0, .125, .014)):
            schlauch(k, [(0, .022, -.028, .032, .03), (0, .028, .004, .045, .039), (0, .022, .034, .033, .028), (0, .016, .046, .019, .016)], lambda j, h: 0xe08a7e if j == 3 and oben(h) > .5 else c2 if j > 1 or oben(h) < -.5 else ring if ring and j == 1 and oben(h) > .8 else c, 9); auge(k, .026, .034, .0335, .0062, SCHW, 0xb8d85a)
            for s in (1, -1): blatt(k, ring or c, (s * .026, .05, .0), (s * .037, .088, -.004), (1, 0, 0), .017, .009, .35, c2=0xe0a090)
        with k.part('tail', (0, .016, -.06)): schlauch(k, [(0, 0, .015, .017, .017), (.035, .0, -.032, .0165, .0165), (.082, .0, -.03, .0155, .0155), (.1, .002, .008, .011, .011)], lambda j, h: (ring or c) if j % 2 == 0 else c, 6, (0, 1, 0), (None, 1.))
    return f
TA, TA2, TA3, TA4 = 0xaab6c4, 0x6c7c94, 0x3f7a70, 0xd6dee6
def taube(k):
    for s in (1, -1): schlauch(k, [(s * .014, .034, 0, .0055, .0055), (s * .014, 0, .005, .0065, .0085)], 0xd0654a, 4, (0, 0, 1), (None, None))
    schlauch(k, [(0, .056, -.055, .018, .014), (0, .06, -.025, .036, .033), (0, .066, .012, .04, .039), (0, .085, .035, .026, .028)], TA, 9); blatt(k, TA2, (0, .056, -.035), (0, .046, -.125), (1, 0, 0), .026, .009, .7)
    for s in (1, -1): blatt(k, TA2, (s * .034, .075, .025), (s * .028, .058, -.085), (0, 1, 0), .022, .01, .4); blatt(k, 0x3c4658, (s * .041, .068, -.022), (s * .034, .06, -.06), (0, 1, 0), .014, .008, .5)
    with k.part('head', (0, .08, .034)): schlauch(k, [(0, -.012, -.004, .027, .027), (0, .012, .004, .02, .021)], TA3, 8, (0, 0, 1), (None, None)); schlauch(k, [(0, .014, .006, .019, .019), (0, .032, .01, .0225, .0235), (0, .046, .01, .013, .014)], TA2, 8, (0, 0, 1), (None, .5)); zacke(k, 0x3a3230, (0, .03, .028), (0, .024, .05), .0065, 4); auge(k, .0205, .035, .018, .0045, SCHW, 0xf08a34)
def schwinge(k, s, L, c, c2, c3, h=.008, d=.012):
    """Flügel aus gewölbten Streifen (x, z vorn, z hinten, Höhe), beidseitig; Farben innen, Mitte, Spitze"""
    V = []; [V.extend([(s * x, y + d * (i < len(L) - 1), (v * .6 + hi * .4)), (s * x, y, v), (s * x, y, hi)]) for i, (x, v, hi, y) in enumerate(L)]; F, C = [], []
    for i in range(len(L) - 1):
        a, b = 3 * i, 3 * i + 3; col = (c, c2, c3)[min(2, i)]
        for f, q in (((a + 1, b + 1, b, a), 1), ((a, b, b + 2, a + 2), .9), ((a + 1, a + 2, b + 2, b + 1), .7)): F.append(f[::-1] if s > 0 else f); C.append(tuple(x * q for x in rgb(col)))
    A = [Vector(V[i]) for i in F[0][:3]]; n_ = (A[1] - A[0]).cross(A[2] - A[0]); F = F if n_.y > 0 else [f[::-1] for f in F]; faces(k, V, F, C)
def taubef(k):
    schlauch(k, [(0, 0, -.05, .018, .014), (0, 0, -.015, .035, .031), (0, .004, .025, .035, .034), (0, .012, .055, .022, .023)], lambda j, h: TA3 if j == 2 else TA, 9); schlauch(k, [(0, .014, .06, .021, .021), (0, .014, .08, .019, .019)], TA2, 7, pol=(None, .6)); blatt(k, TA4, (0, 0, -.045), (0, 0, -.125), (1, 0, 0), .045, .007, .8); zacke(k, 0x3a3230, (0, .012, .088), (0, .008, .108), .006, 4)
    for s, n in ((1, 'wingL'), (-1, 'wingR')):
        with k.part(n, (s * .02, .012, 0)): schwinge(k, s, [(0, .036, -.036, 0), (.08, .05, -.05, .01), (.15, .02, -.055, .006), (.19, -.03, -.055, 0)], TA4, TA, 0x4a566a)
def vogel(k):
    """Vogel aus dem Wald: dunkel, heller Bauch, klarer Umriss aus der Ferne"""
    schlauch(k, [(0, 0, -.04, .012, .012), (0, 0, .005, .026, .025), (0, .004, .045, .02, .021)], lambda j, h: 0xd9a070 if oben(h) < -.3 else 0x46586c, 6); zacke(k, 0xf0a830, (0, .003, .06), (0, .0, .092), .008); blatt(k, 0x34424f, (0, .002, -.035), (0, .002, -.09), (1, 0, 0), .024, .005, .8)
    for s in (1, -1):
        with k.part('wingL' if s > 0 else 'wingR', (s * .02, .01, 0)): schwinge(k, s, [(0, .036, -.032, 0), (.075, .044, -.04, .006), (.165, -.01, -.03, 0)], 0x5c7086, 0x34424f, 0x34424f, d=.008)
def himmelsvogel(k):
    """Weißer Vogel der Himmelsinseln; der Flügelschlag kommt aus dem Bild"""
    W, G, D = 0xfbf8f0, 0xdfe3e6, 0x4a5560; schlauch(k, [(0, .0, -.24, .04, .035), (0, .0, -.08, .1, .088), (0, .01, .12, .095, .088), (0, .045, .27, .06, .062), (0, .055, .34, .05, .052)], W, 8); zacke(k, 0xf2a53c, (0, .05, .36), (0, .035, .5), .032, 4); blatt(k, G, (0, .01, -.2), (0, .01, -.5), (1, 0, 0), .12, .015, .85); auge(k, .047, .07, .335, .012)
    for s in (1, -1): schwinge(k, s, [(.04, .15, -.13, .03), (.5, .17, -.13, .05), (.92, .05, -.15, .042), (1.15, -.08, -.14, .034)], W, G, D, d=.03)
# ====================================================================== Mammut
def mammut(k):
    """Mammut, Schulterhöhe 2,5: Kuppelkopf, Höcker, bodenlanges Zottelkleid, große geschwungene Stoßzähne. Teile leg0…3, head, trunk"""
    F, F1, F2, F3 = 1.55, FELL_BRAUN, tint(FELL_BRAUN, .7), tint(FELL_BRAUN, 1.45)
    for i, (x, z) in enumerate(((.27, .42), (-.27, .42), (.27, -.42), (-.27, -.42))):
        with k.part(f'leg{i}', (x * F, .82 * F, z * F)): schlauch(k, [(0, .2, 0, .34, .38), (0, -.35, 0, .28, .3), (0, -.72, 0, .24, .26), (0, -1.1, .0, .235, .25), (0, -1.27, .01, .27, .285)], lambda j, h: F1 if j < 2 else F2, 10, (0, 0, 1), (None, .0), fold=lambda t, h: 1 + (.06 * math.cos(h * 5) if .2 < t < .6 else 0)); [blatt(k, 0xd9c8a8, (a * .3 - .05, -1.235, .01 + math.cos(a) * .27), (a * .3 + .05, -1.235, .01 + math.cos(a) * .27), (0, 1, 0), .045, .03, .5, c2=0xd9c8a8) for a in (-.6, 0, .6)]
    S_ = [(0, 1.58, -1.3, .22, .3), (0, 1.62, -1.08, .54, .58), (0, 1.74, -.6, .72, .72), (0, 1.92, 0, .74, .8), (0, 2.14, .52, .7, .86), (0, 2.18, .86, .52, .68), (0, 2.2, 1.1, .32, .42)]; schlauch(k, S_, lambda j, h: F1, 16, fold=lambda t, h: 1 + .018 * math.cos(h * 7 + t * 9))
    n = 36; E_ = lambda a, rx, rz, y, dz=-.1: (math.cos(a) * rx, y, math.sin(a) * rz + dz)      # Zottelkleid in zwei Lagen, gezackter Saum
    for (rx, rz, y0), (qx, qz, y1, y2), c, o in (((.66, 1.14, 1.5), (.82, 1.3, 1.02, .78), F2, 0), ((.7, 1.12, 1.92), (.84, 1.28, 1.52, 1.3), F1, .5)):
        A = [E_((i + o) / n * TAU, rx, rz, y0 + .12 * math.sin((i + o) / n * TAU)) for i in range(n)]; M_ = [E_((i + o) / n * TAU, (rx + qx) / 2 + .05, (rz + qz) / 2 + .05, (y0 + y1) / 2 + .08 * math.sin((i + o) / n * TAU)) for i in range(n)]; B = [E_((i + o) / n * TAU, qx * (.96 if i % 2 else 1), qz * (.96 if i % 2 else 1), (y1 if i % 2 else y2) + .06 * math.sin((i + o) / n * TAU)) for i in range(n)]
        faces(k, A + M_ + B, [(a + i, a + (i + 1) % n, a + n + (i + 1) % n, a + n + i) for a in (0, n) for i in range(n)], [tuple(x * (1.06 if i % 2 else .94) for x in rgb(c)) for a in (0, n) for i in range(n)])
    schlauch(k, [(0, 1.8, -1.28, .07, .07), (0, 1.3, -1.45, .05, .05), (0, 1.05, -1.46, .09, .09)], lambda j, h: F1 if j < 1 else F2, 6, (0, 0, 1), (None, 2.))
    with k.part('head', (0, 2.418, 1.085)):
        schlauch(k, [(0, .05, -.2, .36, .5), (0, .14, .12, .47, .6), (0, .08, .44, .42, .52), (0, -.1, .68, .27, .36)], lambda j, h: F1, 12, pol=(None, .5)); schlauch(k, [(0, .6, -.16, .26, .14), (0, .7, .04, .34, .2), (0, .6, .27, .27, .15)], F2, 9); [blatt(k, tint(F2, 1.15 - .25 * (i % 2)), (math.sin(a) * .07, .86, .05 + math.cos(a) * .07), (math.sin(a) * .47, .44 - .1 * math.cos(a), .06 + math.cos(a) * .5), (math.cos(a), 0, -math.sin(a)), .17, .07, .5) for i, a in enumerate([j / 9 * TAU for j in range(9)])]
        auge(k, .415, .12, .44, .045, 0x17100c, 0xe8c890)
        for s in (1, -1):
            ohr_ = [(0, .2, .05), (.2, .25, -.04), (.37, .1, -.14), (.36, -.16, -.17), (.22, -.38, -.12), (.06, -.32, 0), (0, -.08, .05)]; M_ = (.17, -.04, .0); gitter(k, [[(s * (.34 + M_[0] + (x - M_[0]) * q), .14 + M_[1] + (y - M_[1]) * q, M_[2] + (z - M_[2]) * q) for x, y, z in ohr_] for q in (.02, .6, 1)], lambda j, i: (F2, 1.15), True, (0, 0, 1), True, .85)
            Z = [(.22, -.28, .5, .135), (.36, -.62, .9, .125), (.56, -.72, 1.4, .11), (.6, -.42, 1.86, .09), (.38, .1, 2.1, .062), (.1, .42, 2.0, .02)]; Z2 = [S.cr(Z[max(0, a - 1)], Z[a], Z[a + 1], Z[min(5, a + 2)], t) for a in range(5) for t in (0, .5)] + [Z[-1]]; schlauch(k, [(s * x, y, z, w, w) for x, y, z, w in Z2][::s], lambda j, h: 0xd8c298 if j < 1 else 0xf4e6c4, 7, (0, 1, .3), (.2, .2)); blatt(k, F2, (s * .3, -.15, .42), (s * .36, -.72, .3), (0, 0, 1), .16, .08, .35)
        blatt(k, F2, (0, -.25, .4), (0, -.85, .3), (1, 0, 0), .22, .12, .3)
    with k.part('trunk', (0, 2.325, 1.798)): schlauch(k, [(0, .1, -.12, .25, .27), (0, -.3, .1, .2, .2), (0, -.8, .17, .155, .15), (0, -1.28, .18, .12, .115), (0, -1.58, .3, .098, .095), (0, -1.58, .46, .07, .07)], lambda j, h: F1 if j < 1 else tint(0x7f5a40, 1 if j % 2 else .85), 9, (0, 0, 1), (None, .3)); blatt(k, F2, (0, .12, .1), (0, -.55, .26), (1, 0, 0), .2, .07, .35)
# ====================================================================== Flieger
ROTD, ROTD2, BAUCH, HAUTM, KNO = 0xb23c26, 0x6e2018, 0xf0c880, 0xe08a4a, 0xf3e4bc
def mann(k, p, s=1., arme_=((.13, .33, .16), (-.13, .33, .16)), sitzt=True, hut_='eisen', ry=0.):
    """Reiter und Mannschaft aus den Bausteinen der Truppen"""
    alt = (S.SPAR[0], S.FEIN[0]); S.SPAR[0], S.FEIN[0] = True, False
    with k.at(p, ry, s):
        hemd(k, T); k.schutz = 0; rohr(k, LED2, [(0, .268, 0, .118, .1), (0, .3, 0, .118, .1)], 14, 1)
        if sitzt: [rohr(k, 0x6b533c, [(e * .05, .26, .02, .055, .055), (e * .16, .22, .1, .05, .05), (e * .2, .06, .07, .04, .04)], 8, 1) for e in (1, -1)]; [rohr(k, LED2, [(e * .2, .09, .065, .046, .048), (e * .205, -.03, .07, .044, .048), (e * .205, -.045, .1, .046, .075)], 8, 1, up=(0, 0, 1)) for e in (1, -1)]
        else: rohr(k, T, [(0, .1, 0, .15, .13), (0, .27, 0, .11, .095)], 12, 1, 't')
        for e, (x, y, z) in zip((1, -1), arme_): rohr(k, T, [(e * SX, SHO - .01, 0, .05, .052), (e * (SX + .05), SHO - .12, .04, .044, .044), (x, y, z - .03, .036, .036)], 9, 1, 't'); kugel(k, HAUT, (x, y, z), .038, 8)
        kopf(k); eisenhut(k) if hut_ == 'eisen' else kappe_(k)
    S.SPAR[0], S.FEIN[0] = alt
def kappe_(k):
    """Fliegerkappe aus Leder mit Brille"""
    with im_kopf(k):
        dreh(k, [LED, LED, LED], [(.084, .09), (.086, .13), (.062, .168), (0, .182)], 14, 'v', (0, 0, -.008)); [kugel(k, LED, (e * .074, .07, .0), (.02, .045, .034), 8) for e in (1, -1)]; rohr(k, 0x3a2a1c, [(0, .128, -.006, .09, .09), (0, .144, -.006, .088, .088)], 14, 1); [dreh(k, [GOLD, 0x8fd0ea], [(.03, 0), (.028, .014), (0, .016)], 10, 'v', (e * .034, .14, .072), (PI / 2 - .2, e * .3, 0)) for e in (1, -1)]
def fluegel(k, s):
    """Schwinge: dicker Armknochen, Finger, gewölbte Flughaut mit Streifen in Spielerfarbe. Der Code biegt sie längs x, darum acht Streifen"""
    P = [(0, .36, -.5, 0), (.4, .5, -.66, .05), (.8, .62, -.7, .09), (1.2, .68, -.86, .11), (1.6, .62, -.8, .1), (2.0, .46, -.96, .07), (2.35, .2, -.8, .03), (2.6, -.1, -.78, -.01), (2.78, -.5, -.72, -.05)]; R = 4; V, FT, FV, CT, CV = [], [], [], [], []
    def pt(i, j, u=0.):
        x, v, h, y = P[i]; t = j / R; bau = .09 * math.sin(t * PI) * (1 - .4 * i / 8); saum = .12 * math.sin(t * PI / 2) ** 4 * (1 if i % 2 else 0); return (s * x, y + bau - .04 * t + u, v + (h + saum - v) * t)
    for u in (0., -.018):
        o = len(V); V += [pt(i, j, u) for i in range(9) for j in range(R + 1)]
        for i in range(8):
            for j in range(R):
                a = o + i * (R + 1) + j; f = (a, a + R + 1, a + R + 2, a + 1); f = f if (u == 0) == (s > 0) else f[::-1]; team = i in (2, 3, 6) ; e = (1.08 - .07 * j) * (1 if u == 0 else .72); (FT if team else FV).append(f); (CT if team else CV).append(tuple(min(1, x * e) for x in rgb(T if team else HAUTM if i % 2 else tint(HAUTM, .9))))
    A = [Vector(V[q]) for q in FV[0][:3]]; fl_ = (A[1] - A[0]).cross(A[2] - A[0]).y < 0; w = lambda L: [f[::-1] for f in L] if fl_ else L; faces(k, V, w(FV), CV); faces(k, V, w(FT), CT, 't')
    schlauch(k, [(s * x, y + .02, v, r, r) for (x, v, h, y), r in zip(P, (.125, .11, .098, .085, .072, .058, .045, .032, .015))][::1], lambda j, h: ROTD, 8, (0, 1, 0), (.4, 1.5))
    for i in (1, 3, 5, 7): r = (.05, .046, .04, 0.03)[i // 2]; schlauch(k, [(*(Vector(pt(i, j)) + Vector((0, .005, 0))), r * (1 - .2 * j), r * (1 - .2 * j)) for j in range(R + 1)], ROTD2, 5, (0, 1, 0), (None, .8))
    schlauch(k, [(s * 1.18, .16, .68, .05, .05), (s * 1.24, .24, .8, .035, .035), (s * 1.22, .28, .92, .008, .008)], KNO, 5, (0, 1, 0), (None, 1))
def drache(k):
    """Drache: dicker Leib mit hellen Bauchplatten, großer Kopf mit geschwungenen Hörnern, Rückenzacken, Sattel und Reiter"""
    B = lambda j, h: BAUCH if oben(h) < -.45 else ROTD2 if oben(h) > .93 else ROTD
    schlauch(k, [(0, .86, -.92, .2, .22), (0, .84, -.68, .3, .32), (0, .8, -.3, .37, .38), (0, .82, .1, .42, .44), (0, .88, .46, .37, .39), (0, .92, .72, .26, .28), (0, .93, .86, .2, .22)], B, 16)
    for i, (y, z, r, h) in enumerate(((.5, -.5, .25, .34), (.44, -.24, .3, .38), (.41, .02, .33, .41), (.43, .28, .31, .4), (.52, .52, .26, .36))): schlauch(k, [(0, y + .03, z - .13, r * .9, .07), (0, y, z + .07, r, .085), (0, y + .02, z + .15, r * .8, .05)], tint(BAUCH, 1. if i % 2 else .93), 10, pol=(.2, .2))      # Bauchplatten
    for i, (y, z, h) in enumerate(((1.08, -.78, .17), (1.12, -.55, .2), (1.16, -.3, .2), (1.2, .62, .2), (1.16, .82, .17))): blatt(k, tint(BAUCH, .85) if i % 2 else HAUTM, (0, y - .1, z + .1), (0, y + h, z - .12), (0, 0, 1), .12, .045, .4)
    mann(k, (0, 1.02, .1), .98, ((.1, .36, .25), (-.1, .36, .25))); schlauch(k, [(0, 1.24, -.16, .17, .05), (0, 1.27, -.08, .19, .07), (0, 1.235, .1, .18, .05), (0, 1.27, .26, .15, .07), (0, 1.24, .32, .1, .04)], LED, 10)
    n = 12; De = lambda a, z, o=0.: (math.sin(a) * (.425 + o), .82 + math.cos(a) * (.445 + o), z)      # Sattelschabracke
    for c, z0, z1, o, m in ((T, -.2, .38, .012, 't'), (GOLD, -.235, -.19, .016, 'v'), (GOLD, .37, .415, .016, 'v')): V = [De(-1.75 + 3.5 * i / n, z, o) for z in (z0, z1) for i in range(n + 1)]; faces(k, V, [(i, n + 1 + i, n + 2 + i, i + 1) for i in range(n)], [rgb(c)] * n, m)
    for e in (1, -1): schlauch(k, [(e * .1, 1.36, .36, .012, .012), (e * .2, 1.32, .6, .012, .012), (e * .17, 1.35, .86, .012, .012)], LED2, 4, (0, 1, 0), (None, None))
    with k.part('neck', (0, .92, .72)):
        N_ = [(0, -.04, -.12, .27, .29), (0, .12, .12, .225, .245), (0, .32, .28, .18, .2), (0, .47, .42, .155, .165), (0, .52, .58, .15, .15)]; schlauch(k, N_, B, 12, (0, 1, .3), (None, .4)); [blatt(k, tint(BAUCH, .85) if i % 2 else HAUTM, (0, y - .06, z + .08), (0, y + h, z - .1), (0, 0, 1), .09, .035, .4) for i, (y, z, h) in enumerate(((.27, .0, .15), (.43, .12, .15), (.58, .27, .14)))]
        schlauch(k, [(0, .5, .5, .16, .15), (0, .53, .64, .215, .195), (0, .5, .8, .19, .165), (0, .445, .96, .14, .11), (0, .42, 1.1, .13, .1), (0, .415, 1.17, .1, .08)], lambda j, h: ROTD2 if oben(h) > .93 and j < 3 else ROTD, 12); schlauch(k, [(0, .37, .64, .15, .07), (0, .33, .84, .13, .055), (0, .3, 1.06, .1, .045)], BAUCH, 9, pol=(.3, .6))      # Schädel und Unterkiefer
        for e in (1, -1):
            schlauch(k, [(e * .1, .67, .62, .065, .065), (e * .17, .82, .46, .055, .055), (e * .24, .9, .25, .04, .04), (e * .25, .88, .08, .014, .014)], lambda j, h: (KNO, tint(KNO, .9), tint(KNO, .8), KNO)[j], 7, (1, 0, 0), (None, 1.5)); blatt(k, HAUTM, (e * .17, .55, .62), (e * .38, .6, .4), (0, 1, 0), .13, .03, .5, c2=ROTD2); schlauch(k, [(e * .11, .67, .72, .04, .03), (e * .175, .64, .84, .045, .035), (e * .165, .58, .92, .03, .025)], ROTD2, 6, (0, 1, 0), (.5, .5))      # Hörner, Ohrflosse, Braue
            blatt(k, 0xffd23e, (e * .165, .555, .8), (e * .155, .555, .9), (0, 1, 0), .038, .03, .5, 'g', 0xffd23e); blatt(k, 0x1a0c08, (e * .186, .525, .85), (e * .186, .587, .85), (0, 0, 1), .014, .012, .5, c2=0x1a0c08); blatt(k, ROTD2, (e * .06, .5, 1.1), (e * .07, .5, 1.19), (1, 0, 0), .035, .03, .5); [zacke(k, 0xfff6de, (e * x, .36, z), (e * x, .36 - h, z + .01), .022, 4) for x, z, h in ((.1, 1.14, .1), (.125, 1.02, .07), (.135, .92, .06))]
        blatt(k, 0x3a0f0c, (0, .355, .8), (0, .35, 1.14), (1, 0, 0), .1, .02, .5, c2=0x3a0f0c)
    with k.part('tail', (0, .86, -.8)):
        Q_ = [(0, 0, .12, .25, .27), (0, -.03, -.2, .2, .21), (0, -.05, -.55, .15, .155), (0, -.04, -.9, .11, .11), (0, .03, -1.25, .075, .075), (0, .1, -1.55, .04, .04)]; schlauch(k, Q_, B, 10, pol=(None, 1)); [blatt(k, tint(BAUCH, .85) if i % 2 else HAUTM, (0, y - .05, z + .08), (0, y + h, z - .09), (0, 0, 1), .085, .032, .4) for i, (y, z, h) in enumerate(((.23, -.02, .16), (.16, -.28, .15), (.1, -.54, .14), (.07, -.79, .12), (.09, -1.03, .1)))]
        blatt(k, HAUTM, (0, .07, -1.42), (0, .16, -1.98), (1, 0, 0), .24, .035, .45, c2=ROTD); blatt(k, ROTD2, (0, .09, -1.45), (0, .18, -1.9), (1, 0, 0), .05, .05, .4)
    with k.part('claw', (0, .66, -.1)):
        for e in (1, -1):
            for z in (.38, -.36): schlauch(k, [(e * .2, .1, z - .02, .16, .2 if z < 0 else .16), (e * .27, -.1, z + .02, .14, .17 if z < 0 else .14), (e * .29, -.34, z - .03, .09, .095), (e * .28, -.54, z, .085, .095), (e * .28, -.63, z + .06, .12, .17)], lambda j, h: ROTD if j < 3 else ROTD2, 9, (0, 0, 1), (.3, .0)); [zacke(k, KNO, (e * .28 + d * .8, -.605, z + .1), (e * .28 + d * 1.2, -.645, z + .35), .05, 4) for d in (-.08, 0, .08)]
    for s, n in ((1, 'flapL'), (-1, 'flapR')):
        with k.part(n, (s * .27, 1.02, .22)): fluegel(k, s)
def ballon(k):
    """Fesselloser Ballon: pralle Hülle mit gewölbten Bahnen, goldene Bordüre mit Sternen, Netz, geflochtener Korb mit zwei Mann, Brenner"""
    y0 = 1.75; KORB, KORB2 = 0xb98a4c, 0x8a5c30; MESS = M_GOLD
    dreh(k, [STAHL2, M_KUPFER, MESS], [(.1, 1.14), (.15, 1.18), (.13, 1.3), (.07, 1.34)], 12, p=(0, 0, 0)); schlauch(k, [(0, 1.32, 0, .07, .07), (0, 1.46, 0, .12, .12), (0, 1.6, 0, .06, .06)], 0xffa83a, 8, (0, 0, 1), (None, 2.), 'g'); [schlauch(k, [(s * .52, 1.22, 0, .02, .02), (s * .12, 1.22, 0, .02, .02)][::-s], STAHL2, 5, (0, 1, 0), (.3, .3)) for s in (1, -1)]
    with k.part('basket', (0, y0, 0)):
        with k.at((0, -y0, 0)):
            n = 16; R = [(.42, .03), (.49, .08), (.52, .16), (.55, .24), (.57, .32), (.585, .4), (.59, .48)]; V = [(math.sin(w / n * TAU) * r * (1 + .025 * (-1) ** (w + j)), y, math.cos(w / n * TAU) * r * (1 + .025 * (-1) ** (w + j))) for j, (r, y) in enumerate(R) for w in range(n)]      # Flechtwerk: jede zweite Masche tritt vor
            faces(k, V, [(j * n + w, j * n + (w + 1) % n, (j + 1) * n + (w + 1) % n, (j + 1) * n + w) for j in range(len(R) - 1) for w in range(n)], [rgb(KORB if (w + j) % 2 else tint(KORB, .78)) for j in range(len(R) - 1) for w in range(n)])
            dreh(k, [0x2e2016, 0x2e2016], [(0, .03), (.42, .03)], n); dreh(k, [KORB2] * 5, [(.555, .47), (.63, .47), (.645, .53), (.6, .575), (.53, .55)], n); dreh(k, 0x4a3420, [(.53, .55), (.5, .5), (0, .48)], n); dreh(k, [LED] * 3, [(.44, .02), (.53, .05), (.54, .1), (.5, .12)], n)
            dreh(k, [MESS, T, T, MESS], [(.585, .25), (.598, .27), (.606, .34), (.612, .41), (.6, .43)], n, 't')
            for i in range(8): a = i / 8 * TAU + .2; schlauch(k, [(math.sin(a) * .5, 1.74, math.cos(a) * .5, .017, .017), (math.sin(a) * .575, .55, math.cos(a) * .575, .017, .017)], ROPE_, 4, (1, 0, 0) if abs(math.sin(a)) < .7 else (0, 0, 1), (None, None))
            for a in (.5, 1.55, 2.6, 3.65, 4.7, 5.75): x, z = math.sin(a), math.cos(a); schlauch(k, [(x * .67, .46, z * .67, .03, .03), (x * .7, .36, z * .7, .085, .085), (x * .69, .22, z * .69, .1, .1), (x * .66, .16, z * .66, .06, .06)], 0xcdb07c, 7, (1, 0, 0), (1., .3)); rohr(k, LED2, [(x * .67, .4, z * .67, .05, .05), (x * .67, .425, z * .67, .045, .045)], 6, 1)
            mann(k, (.2, .42, .16), 1., ((.16, .36, .17), (-.1, .34, .17)), False, 'kappe', .5); mann(k, (-.21, .4, -.12), .98, ((.2, .56, .06), (-.14, .34, .16)), False, 'eisen', -.7)
            for e in (1, -1): schlauch(k, [(e * .6, .5, .05, .018, .018), (e * .78, .62, .05, .018, .018)][::e], HOLZ2, 5, (0, 1, 0), (.3, .3)); V = [(e * .78, .6, .05), (e * .78, .3, .05), (e * .8, .3, -.16), (e * .8, .6, -.16)]; faces(k, V, [(0, 1, 2, 3), (3, 2, 1, 0)], [rgb(T)] * 2, 't')
    with k.part('bag', (0, y0, 0)):
        R = [(.44, -.02), (.6, .1), (.92, .4), (1.2, .78), (1.38, 1.18), (1.455, 1.55), (1.42, 1.94), (1.25, 2.32), (.94, 2.62), (.52, 2.82), (.16, 2.88)]; B = 16; U = 3; n = B * U; V = []
        for r, y in R: V += [(math.sin(w / n * TAU) * r * f, y, math.cos(w / n * TAU) * r * f) for w in range(n) for f in [1 if w % U == 0 else 1.045]]
        FT, FV, CT, CV = [], [], [], []
        for j in range(len(R) - 1):
            for w in range(n): f = (j * n + w, j * n + (w + 1) % n, (j + 1) * n + (w + 1) % n, (j + 1) * n + w); t = (w // U) % 2 == 0 and j > 0; e = .8 + .28 * j / 9; (FT if t else FV).append(f); (CT if t else CV).append(tuple(min(1, x * e) for x in rgb(T if t else LED3 if j == 0 else 0xf6e7c6)))
        faces(k, V, FT, CT, 't'); faces(k, V, FV, CV); dreh(k, [LED2, LED2, LED2], [(.44, -.08), (.52, -.05), (.52, .03), (.44, .04)], 16); dreh(k, [MESS, MESS, MESS], [(.17, 2.86), (.2, 2.9), (.1, 2.95), (0, 2.96)], 10)
        dreh(k, [MESS, 0xa8322a, 0xa8322a, MESS], [(1.462 * 1.03, 1.34), (1.49 * 1.03, 1.38), (1.5 * 1.03, 1.55), (1.49 * 1.03, 1.72), (1.455 * 1.03, 1.76)], 32)
        for i in range(8): a = (i + .5) / 8 * TAU; platte(k, MESS, stern(.14, 5 if i % 2 else 8), .03, (math.sin(a) * 1.55, 1.55, math.cos(a) * 1.55), (0, a, 0), wolb=.02)
        for i in range(8):      # Seile über die Hülle, darunter bis zum Ring
            a = i / 8 * TAU; schlauch(k, [(math.sin(a) * (r + .022), y, math.cos(a) * (r + .022), .019, .019) for r, y in R], ROPE_, 4, (math.cos(a), 0, -math.sin(a)), (None, None))
        for i in range(16): a, b = i / 16 * TAU, (i + 1) / 16 * TAU; m_ = (a + b) / 2; V = [(math.sin(a) * 1.5, 1.32, math.cos(a) * 1.5), (math.sin(b) * 1.5, 1.32, math.cos(b) * 1.5), (math.sin(m_) * 1.47, 1.14, math.cos(m_) * 1.47)]; faces(k, V, [(2, 1, 0), (0, 1, 2)], [rgb(GOLD)] * 2)      # Zackensaum unter der Bordüre
ROPE_ = 0xd9c79a
HUHN = {'a_huhn': huhn(0xfaf1de, 0xe2cfa8, 0xf6ead0), 'a_huhn1': huhn(0xb8602c, 0x7c3c20, 0x2f4a40), 'a_hen': huhn(0xfaf1de, 0xe2cfa8, 0xf6ead0)}
ALLE = {'a_deer': deer, 'a_sheep': schaf, 'a_hen': HUHN['a_hen'], 'a_bird': vogel, 'a_bison': bison, 'a_cow': rind, 'a_croc': kaiman, 'u_wolf': raub(tint(FELL_GRAU, .62), tint(FELL_GRAU, .2), FELL_HELL, 0, 0xf6c93c), 'u_puma': raub(0xe2a04a, 0x4a2e1a, 0xf7e6c0, 0, 0xa8d850, True), 'a_huhn': HUHN['a_huhn'], 'a_huhn1': HUHN['a_huhn1'],
        'a_hund': hund(0xb87a3e, 0xf2e0ba, 0x6e4422), 'a_hund1': hund(0x77706a, 0xeae2d2, 0x3a3532), 'a_katze': katze(0xdf8f40, 0xfbeed6, 0xae5f26), 'a_katze1': katze(0x403a38, 0xf4eee0), 'a_taube': taube, 'a_taubef': taubef, 'a_tapir': tapir, 'a_ibex': ibex, 'a_buffalo': wasserbueffel, 'a_muskox': moschus, 'a_oryx': oryx, 'a_sika': sika, 'a_boar': wildschwein, 'a_varan': waran, 'sk_vogel': himmelsvogel, 'u_mammut': mammut, 'u_drache': drache, 'u_ballon': ballon}
def schatten(obs, t=.17):
    """Weicher Verlauf je Ecke: Bauch dunkler, Rücken heller (statt je Fläche, das gäbe Streifen)"""
    for o in obs:
        me = o.data; ca = me.color_attributes.active_color
        for p in me.polygons:
            for li in p.loop_indices:
                c = ca.data[li].color; e = 1 + t * (me.vertices[me.loops[li].vertex_index].normal.z * .9 + .1); ca.data[li].color = (min(1, c[0] * e), min(1, c[1] * e), min(1, c[2] * e), 1)
def setzen(A):
    import bpy; RAW = os.path.join(HERE, '..', 'assets', 'raw', 'um'); os.makedirs(RAW, exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); S.SPAR[0], S.FEIN[0] = False, True; coll = bpy.data.collections.new('tiere'); bpy.context.scene.collection.children.link(coll)
    for n, b in A.items():
        k = Kit(1); k.ao = .5 if n in ('u_drache', 'u_ballon', 'u_mammut') else .0 if n in ('a_bird', 'a_taubef', 'sk_vogel') else .14; k.aos = .7; k.jit = 0; k.cull = False; b(k); print(n, sum(len(x) - 2 for _, F, _, _ in k.L.values() for x in F), 'Dreiecke', flush=True); alt = set(coll.objects); o = k.build(n, coll); S.malen([p for p in coll.objects if p not in alt]); schatten([p for p in coll.objects if p not in alt]); [setattr(p, 'parent', o) for p in coll.objects if p.get('part') and p.parent is None and p.get('m') == o['m']]; o['stoff'] = 'glatt'
    S.export(os.path.join(RAW, 'tiere.glb'), coll)
if __name__ == '__main__':
    A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else ['bauen']; W = A[1:]; L = {n: b for n, b in ALLE.items() if not W or n in W}
    if A[0] == 'bauen': setzen(L)
    else:
        def roh_(b):
            def g(k): S.SPAR[0], S.FEIN[0] = False, True; b(k)
            return g
        S.kuerzen = lambda k, g: (lambda t: (t, t))(sum(len(x) - 2 for _, F, _, _ in k.L.values() for x in F)); schau({n: roh_(b) for n, b in L.items()}, A[0], True, 5 if len(L) > 5 else len(L), .85)
