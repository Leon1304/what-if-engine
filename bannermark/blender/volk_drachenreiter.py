# Trachten des Volkes 50 Drachenreiter (siehe tracht.py): Leder und Drachenschuppen, Hauben mit Stachelkamm und zurückgebogenen Hörnern, Umhänge mit Zipfeln wie eine Flughaut,
# Schilde in Form einer Drachenschuppe, Speere mit Krallenspitze, Bögen aus Drachenhorn, Glut in Orange. Bergpferde mit Zottelfell und Schuppendecke. Kein Rundschild, keine Zopfbärte: das sind die Nordvölker.
# Dazu die eigene Einheit u_f50: der Kriegsdrache mit Reiter. Sein Körper ist hier von Grund auf gebaut (wurm, schwinge), denn er hat kein eigenes Nahmodell.
from tracht import *
from neuvolk import spaete, sparsam
from schlank import schlauch, stange, rohr, kiste, perle
from eigen import Neu, NIX, horn_, beutel, deckenrolle, brandkrug
import spaet as SP
H50, HA50, HA2, HA3 = 0xd9a27c, 0x241b1a, 0x6b2f1c, 0x9a928a
SCHU, SCHU2, SCHU3, GLUT, FLAM = 0x9c3826, 0x5c211b, 0xb9553a, 0xf08a30, 0xffb347
LED, LED2_, KOHLE, BAS, BEIN = 0x7a4b30, 0x3b2720, 0x2b2729, 0x4a4850, 0xe9dcc0
STAHL, EISEN, BRO, HOL, HOL2, FELL = 0xb3bac2, 0x5a5f68, 0xc68c3c, 0x8a5f3c, 0x563824, 0xa8967c
L3 = lambda a, b, t: tuple(p + (q - p) * t for p, q in zip(a, b))
# ====================================================================== Drachenleib
def wurm(k, P, col, n=8, caps=(True, True), jit=.05, m='v'):
    """Leib entlang der Mittelebene x = 0 von hinten nach vorn: P = [(y, z, halbe Breite, halbe Höhe), …], col(j, i) → Farbe; i = 0 liegt bei +x, n/4 oben, 3n/4 unten.
    Gibt die Oberfläche als f(Winkel, j, Abstand) zurück"""
    N = len(P); D = []
    for j in range(N): a, b = P[max(0, j - 1)], P[min(N - 1, j + 1)]; y, z = b[0] - a[0], b[1] - a[1]; l = math.hypot(y, z); D.append((z / l, -y / l))
    g = lambda j, a, o=0: (math.cos(a) * (P[j][2] + o), P[j][0] + math.sin(a) * (P[j][3] + o) * D[j][0], P[j][1] + math.sin(a) * (P[j][3] + o) * D[j][1])
    for j in range(N - 1):
        for i in range(n):
            a, b = (i - .5) / n * TAU, (i + .5) / n * TAU; k.add([g(j, a), g(j, b), g(j + 1, b), g(j + 1, a)], [(0, 1, 2, 3)], col(j, i), m, jit=jit)
    if caps[0]: k.add([g(0, (i - .5) / n * TAU) for i in range(n)], [tuple(range(n))[::-1]], col(0, 0), m, jit=jit)
    if caps[1]: k.add([g(N - 1, (i - .5) / n * TAU) for i in range(n)], [tuple(range(n))], col(N - 2, 0), m, jit=jit)
    def f(a, u, o=0.): j = min(int(u), N - 2); t = u - j; return L3(g(j, a, o), g(j + 1, a, o), t)
    return f
def fell_(n, ruecken=SCHU2, seite=SCHU, bauch=0xe2b27c, breit=1):
    """Farben rund um den Leib: dunkler Rücken, rote Flanken, helle Bauchplatten in zwei Tönen"""
    def col(j, i):
        i %= n
        if min(abs(i - n // 4), n - abs(i - n // 4)) < breit: return ruecken
        if min(abs(i - 3 * n // 4), n - abs(i - 3 * n // 4)) <= breit: return bauch if j % 2 else tint(bauch, .87)
        return seite if (i + j) % 2 else tint(seite, .9)
    return col
def auge(k, f, a, u, r, ru, C=(0xffd23c, 0x1c1214), rand=None, n=7, o=.012, schlitz=.3, licht=None):
    """Zwei Augen auf dem Leib f (aus wurm): Winkel a, Stelle u, halbe Größe r (Winkel) und ru (Stelle); schlitz = Breite der Pupille"""
    for s in (1, -1):
        O = lambda q, qu, o, da=0., du=0.: [f((lambda w: w if s > 0 else PI - w)(a + da + r * q * math.cos(i / n * TAU)), u + du + ru * qu * math.sin(i / n * TAU), o) for i in range(n)]; F = [tuple(range(n))[::s]]
        if rand: k.add(O(1.28, 1.28, o * .6), F, rand, jit=0)
        k.add(O(1, 1, o), F, C[0], 'g', jit=0); k.add(O(.86, schlitz, o * 1.35, 0, .12 * ru), F, C[1], jit=0)
        if licht: k.add(O(.26, .26, o * 1.7, .4 * r, .3 * ru), F, licht, 'g', jit=0)
def zacke(k, p, h, l, c=KOHLE, w=.02, neig=.6):
    """Rückenstachel: schmale Pyramide, nach hinten geneigt; p = Fußpunkt, h Höhe, l Länge"""
    x, y, z = p; k.add([(x - w, y, z), (x, y, z + l * .5), (x + w, y, z), (x, y, z - l * .5), (x, y + h, z - l * .5 - h * neig)], [(1, 0, 4), (2, 1, 4), (3, 2, 4), (0, 3, 4)], c, jit=.05)
def bh(k, P, c, m='v', unten=.78, s=1, jit=.03):
    """Haut von beiden Seiten, Unterseite dunkler"""
    k.add(P, [tuple(range(len(P)))[::-s]], c, m, jit=jit); k.add(P, [tuple(range(len(P)))[::s]], tint(c, unten), m, jit=jit)
def schwinge(k, s, haut=0xc9653a, haut2=0xa8482c, arm_=SCHU):
    """Schwinge am Schultergelenk (Ursprung): Oberarm, Unterarm, vier Finger ab dem Handgelenk, dazwischen gewölbte Flughaut mit Bogenkante und einem Streifen Kriegsfarbe in Spielerfarbe.
    Knochen und Haut haben ihre Punkte an denselben Stellen, damit nichts abreißt, wenn js/figs.js die Schwinge nach außen durchbiegt"""
    q = lambda p: (s * p[0], p[1], p[2]); S, E, W = (0, .0, .1), (.56, .1, -.08), (1.06, .17, .42); F = [(2.44, .0, .16), (2.38, -.04, -.58), (1.8, -.05, -1.08), (1.08, -.05, -1.18)]; T1, T2 = .4, .66
    G = lambda i, t: (lambda p: (p[0], p[1] + .1 * math.sin(PI * t), p[2]))(L3(W, F[i], t)); C = [(lambda a, b: (lambda m: L3((m[0], m[1] + .02, m[2]), W, .2))(L3(a, b, .5)))(F[i], F[i + 1]) for i in range(3)]; R1, R2, B = (.02, 0, -.34), (.02, 0, -.6), (.02, -.01, -.98); Cb = L3(L3(F[3], B, .5), W, .16)
    H = lambda P, c, m='v': bh(k, [q(p) for p in P], c, m, s=s)
    for i in range(3): H([W, G(i, T1), G(i + 1, T1)], haut2 if i % 2 else tint(haut2, 1.1)); H([G(i, T1), G(i, T2), G(i + 1, T2), G(i + 1, T1)], T, 't'); H([G(i, T2), F[i], C[i], F[i + 1], G(i + 1, T2)], haut if i % 2 else tint(haut, 1.08))
    H([W, G(3, T1), E], haut2); H([E, G(3, T1), R1], tint(haut2, 1.08)); H([E, R1, S], haut2); H([G(3, T1), G(3, T2), R2, R1], T, 't'); H([G(3, T2), F[3], Cb, B, R2], haut); H([(0, .02, .3), W, E, S], tint(haut2, 1.12))
    schlauch(k, arm_, [q((-.06, 0, .1)), q(E), q(W)], [.105, .08, .055], 6, anfang=True, ende=True); k.ball(arm_, q(E), .088, 0); k.ball(SCHU2, q(W), .07, 0)
    for i in range(4): P = [q(p) for p in (W, G(i, T1), G(i, T2), L3(W, F[i], 1.02))]; schlauch(k, [SCHU2, SCHU2, KOHLE], P, [.044, .034, .026, .004], 4)
    k.cone(BEIN, q((W[0], W[1] + .03, W[2])), .035, .2, 5, (PI / 2.6, 0, -s * .3)); k.cone(BEIN, q((E[0], E[1] + .02, E[2] - .03)), .03, .13, 4, (-PI / 2.4, 0, 0))
def drachenbein(k, s, hue, knie, fuss, r=.13, c=SCHU, kr=3, hinten=False):
    """Bein von der Hüfte über das Knie zum Fuß, Krallen aus Bein"""
    k.ball(c, hue, (r * .95, r * 1.35, r * 1.25), 1, 0, (0, 0, 0)); schlauch(k, [c, SCHU2], [hue, knie, fuss], [r * .95, r * .6, r * .42], 6); x, y, z = fuss
    k.add([(x - .06, y - .035, z - .07), (x + .06, y - .035, z - .07), (x + .085, y - .035, z + .09), (x - .085, y - .035, z + .09), (x - .04, y + .03, z - .04), (x + .04, y + .03, z - .04), (x + .06, y + .015, z + .07), (x - .06, y + .015, z + .07)], [(0, 1, 2, 3), (4, 7, 6, 5), (3, 2, 6, 7), (1, 0, 4, 5), (2, 1, 5, 6), (0, 3, 7, 4)], SCHU2)
    for d in (-.055, 0, .055): stange(k, BEIN, (x + d, y - .005, z + .07), (x + d * 1.25, y - .032, z + .19), .026, 4, 0)
    stange(k, BEIN, (x, y, z - .05), (x, y - .03, z - .15), .022, 4, 0)
def drachenkopf(k):
    """Kopf, Ursprung am Genick, Blick +z, Maul bei (0, −.12, .62): offene Kiefer mit Zähnen und Glut im Rachen, geschwungene Hörner, Wangenfächer, Brauenwulst"""
    co = fell_(8, SCHU2, SCHU, SCHU3)
    f = wurm(k, [(0, -.12, .13, .13), (.03, .06, .165, .15), (.025, .2, .155, .13), (-.01, .34, .105, .085), (-.025, .5, .09, .068), (-.04, .6, .06, .045)], co, 8, (False, True)); auge(k, f, .36, 2.42, .27, .36, rand=KOHLE, schlitz=.32)
    wurm(k, [(-.1, .06, .125, .05), (-.15, .22, .1, .038), (-.185, .42, .072, .03), (-.19, .56, .04, .02)], lambda j, i: 0xe2b27c if i in (5, 6, 7) else SCHU2, 8, (False, True)); k.add([(-.07, -.09, .2), (.07, -.09, .2), (.055, -.125, .5), (-.055, -.125, .5)], [(0, 3, 2, 1)], GLUT, 'g'); k.add([(-.045, -.118, .2), (.045, -.118, .2), (.03, -.158, .5), (-.03, -.158, .5)], [(0, 3, 2, 1)], 0xd8482a, 'g')
    for s in (1, -1):
        schlauch(k, [KOHLE, KOHLE, BEIN], [(s * .085, .12, .06), (s * .16, .24, -.08), (s * .2, .3, -.26), (s * .17, .4, -.42)], [.05, .042, .028, 0], 5)
        B = [(s * .09, .135, .13), (s * .175, .105, .12), (s * .185, .085, .24), (s * .125, .075, .4), (s * .085, .1, .36)]; bh(k, B, KOHLE, s=-s); k.add([B[1], B[2], (s * .15, .06, .23), (s * .15, .07, .13)], [(0, 1, 2, 3)[::s]], KOHLE); k.add([B[2], B[3], (s * .1, .05, .38), (s * .15, .06, .23)], [(0, 1, 2, 3)[::s]], KOHLE)
        A = (s * .13, -.02, .02); B = [(s * .3, .13, -.14), (s * .33, .0, -.2), (s * .28, -.14, -.16)]; D = [(s * .235, .045, -.1), (s * .235, -.055, -.1)]; bh(k, [A, B[0], D[0], B[1]], SCHU3, s=s); bh(k, [A, B[1], D[1], B[2]], GLUT, s=s)
        perle(k, KOHLE, (s * .04, .012, .57), .018)
        for z, y, x, h in ((.57, -.06, .048, -.06), (.47, -.068, .074, -.045), (.38, -.066, .08, -.04)): stange(k, BEIN, (s * x, y, z), (s * x, y + h, z + .004), .014, 3, 0)
        for z, y, x in ((.53, -.178, .035), (.43, -.17, .06)): stange(k, BEIN, (s * x, y, z), (s * x, y + .045, z), .012, 3, 0)
    for z, y in ((.1, .175), (.0, .15)): zacke(k, (0, y, z), .1, .1)
    k.cone(BEIN, (0, .045, .5), .022, .09, 4, (-.35, 0, 0)); k.cone(KOHLE, (0, -.17, .4), .02, -.09, 4, (.3, 0, 0))
# ====================================================================== Tracht
# ---------- Rumpf ----------
def zipfel(k, y, r, l, c=T, n=8, w=1., out=.012, ph=0., bis=None, sq=.82):
    """Reihe hängender Schuppen: n Spitzen rundum, Oberkante y, Halbmesser r, Länge l; bis = nur vorn/hinten auslassen: halber Winkel der Lücke vorn"""
    V = []; F = []
    for i in range(n):
        a, b = ph + i / n * TAU, ph + (i + 1) / n * TAU; m = (a + b) / 2
        if bis and math.cos(m) > math.cos(bis): continue
        j = len(V); V += [(math.sin(a) * r * w, y, math.cos(a) * r * w * sq), (math.sin(m) * (r + out) * w, y - l, math.cos(m) * (r + out) * w * sq), (math.sin(b) * r * w, y, math.cos(b) * r * w * sq)]; F.append((j, j + 1, j + 2))
    k.add(V, F, c, mt(c), jit=.05)
def leib(k, c=T, rock=T, w=1., l=.125, gurt_=LED2_, schnalle=BRO):
    """Wams mit kurzem Rock, Gürtel mit Bronzeschnalle"""
    lat(k, [(.13 * w, .19 - l + .045), (.112 * w, .2), (.101 * w, .238)], rock, 8, ph=PI / 8, s=(1, 1, .84), cap=False, m=mt(rock)); lat(k, [(.101 * w, .236), (.106 * w, .33), (.1 * w, .4), (.055, .443)], c, 8, ph=PI / 8, s=(1, 1, .8), m=mt(c)); lat(k, [(.113 * w, .212), (.108 * w, .244)], gurt_, 8, ph=PI / 8, s=(1, 1, .84), cap=False)
    if schnalle: k.add([(-.022, .21, .101 * w), (.022, .21, .101 * w), (.022, .246, .097 * w), (-.022, .246, .097 * w)], [(0, 1, 2, 3)], schnalle, jit=0)
def wams(k, c=T, unter=LED, w=1., reihen=2, rock=1):
    """Lederwams, darüber Reihen spitzer Drachenschuppen"""
    leib(k, unter, unter, w)
    for i in range(reihen): zipfel(k, .425 - .055 * i, .094 + .014 * i - .02 * (i == 0), .085, c if i % 2 == 0 or c != T else c, 8, w, .024, PI / 8 * (i % 2))
    for i in range(rock): zipfel(k, .222 - .03 * i, .114 + .008 * i, .085, c, 8, w, .03, PI / 8 * (i % 2))
def schuppenrock(k, c=T, c2=None, w=1.05, lang=.05, g=LED2_, gl=BRO):
    """Langer Mantel aus vier Schuppenreihen, jede fällt über die nächste"""
    c2 = c2 or c; leib(k, c, c, w, .15, g, gl); q = lambda c: tint(c, .82)
    zipfel(k, .205 - lang * .3, .121, .09, c2, 9, w, .026); zipfel(k, .225, .112, .06, c, 9, w, .03, PI / 9)
    for i, (y, r) in enumerate(((.312, .104), (.365, .1), (.42, .082))): zipfel(k, y, r, .078, (c, c2, c)[i], 9, w, .02, PI / 9 * (i % 2))
def kittel(k, c=T, w=1., vorn=LED, saum=None): leib(k, c, c, w); two(k, [(-.03, .434, .06), (.03, .434, .06), (0, .35, .092 * w)], [(0, 2, 1)], vorn); saum and lat(k, [(.132 * w, .11), (.127 * w, .133)], saum, 8, ph=PI / 8, s=(1, 1, .84), cap=False, m=mt(saum))
def fellkragen(k, c=FELL, r=.13): lat(k, [(r, .362), (r * .98, .395), (.066, .447)], c, 9, s=(1, 1, .84), cap=False, jit=.14)
def dornen(k, c=KOHLE, w=1.):
    """Schulterstücke aus Schuppen mit einem Dorn"""
    for s in (1, -1): k.add([(s * .06, .45, .0), (s * .115 * w, .43, .06), (s * .165 * w, .385, .0), (s * .115 * w, .43, -.06), (s * .12 * w, .465, 0)], [f[::s] for f in ((1, 2, 4), (2, 3, 4), (3, 0, 4), (0, 1, 4))], c, mt(c)); stange(k, BEIN, (s * .125 * w, .445, 0), (s * .195 * w, .49, -.02), .017, 4, 0)
def flughaut(k, c=T, l=.3, w=.125, y=.42, rip=LED2_, weit=1.5):
    """Umhang, geschnitten wie eine Drachenschwinge: vier Zipfel unten, drei Rippen"""
    z = -.062; O = [(x * w * .85, y, z - .02 * (1 - abs(x))) for x in (-1, -.33, .33, 1)]; M = [(x * w * 1.2, y - l * .5, z - .045 - .03 * (1 - abs(x))) for x in (-1, -.33, .33, 1)]; U_ = [(x * w * weit, y - l * (1 if abs(x) < .5 else .93), z - .1 - .03 * (1 - abs(x))) for x in (-1, -.33, .33, 1)]; Z = [L3(L3(U_[i], U_[i + 1], .5), L3(M[i], M[i + 1], .5), .3) for i in range(3)]
    for i in range(3): two(k, [O[i], O[i + 1], M[i + 1], M[i]], [(0, 1, 2, 3)], c, mt(c)); two(k, [M[i], M[i + 1], U_[i + 1], Z[i], U_[i]], [(0, 1, 2, 3, 4)], c, mt(c))
    if rip:
        for i in (1, 2): a, b, d = O[i], M[i], U_[i]; e = .009; k.add([(a[0] - e, a[1], a[2] - .006), (a[0] + e, a[1], a[2] - .006), (b[0] + e, b[1], b[2] - .007), (b[0] - e, b[1], b[2] - .007), (d[0], d[1] - .01, d[2] - .008)], [(0, 3, 2, 1), (3, 4, 2)], rip, jit=0)
def riemen_(k, c=LED2_, s=1, w=1.): strap(k, s, c, .026, f=1.03 * w, o=.006)
def zahnkette(k, n=5, w=1.):
    """Halskette aus Drachenzähnen"""
    for i in range(n): a = (i - (n - 1) / 2) * .38; x, z = math.sin(a) * .1 * w, math.cos(a) * .088 * w; stange(k, BEIN, (x, .392 - .014 * math.cos(a * 1.4), z), (x * 1.05, .345 - .014 * math.cos(a * 1.4), z + .012), .012, 3, 0)
# ---------- Beine ----------
def stiefel(k, c, boot=LED2_, w=1., schuppe=None, knie=None):
    """Lederhose in hohen Stiefeln, Schuppen über dem Schaft, spitze Kappe"""
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * .052, HIP, 0)):
            stange(k, c, (0, -.085, 0), (0, .012, 0), .046 * w, 5, 1.05, m=mt(c)); stange(k, boot, (0, -.17, 0), (0, -.075, 0), .035, 5, 1.28); kiste(k, boot, (0, -.19, .02), (.066, .046, .12))
            schuppe and k.add([(-.043, -.075, .03), (.043, -.075, .03), (0, -.15, .056), (0, -.07, .052)], [(0, 2, 3), (2, 1, 3)], schuppe, mt(schuppe)); knie and stange(k, BEIN, (0, -.08, .04), (0, -.055, .075), .014, 3, 0)
# ---------- Kopf ----------
def kopf50(k, haar=HA50, bart_=None, hairs=False):
    head(k, H50, haar, None, hairs=hairs); not hairs and k.ball(haar, (0, .5, -.034), (.082, .058, .06), 0, 0, (0, 0, 0))
    if bart_: k.cone(bart_, (0, .474, .05), .04, -.055, 4, (.3, 0, 0))
def hoerner(k, y=.62, l=1., c=KOHLE, x=.078, spitze=BEIN, hoch=1., z=.0):
    """Zwei Hörner, die dicht am Kopf nach hinten schwingen"""
    for s in (1, -1): schlauch(k, [c, spitze], [(s * x, y, z), (s * (x + .036 * l), y + .038 * l * hoch, z - .085 * l), (s * (x + .022 * l), y + .068 * l * hoch, z - .215 * l)], [.026, .019, 0], 4)
def kamm50(k, P, c=GLUT, h=.055, l=.06):
    for y, z in P: zacke(k, (0, y, z), h, l, c, .012, .7)
def maul(k, c, y=.585, l=.11, zahn=True, auge=FLAM):
    """Schnauze eines Drachen über der Stirn, glühende Augen, zwei Reißzähne"""
    z = .07; k.add([(-.07, y, z), (.07, y, z), (.036, y - .008, z + l), (-.036, y - .008, z + l), (-.058, y + .055, z - .01), (.058, y + .055, z - .01), (.024, y + .025, z + l * .95), (-.024, y + .025, z + l * .95)], [(0, 3, 2, 1)[::-1], (0, 1, 2, 3)[::-1], (4, 7, 6, 5), (3, 2, 6, 7), (1, 5, 6, 2), (0, 3, 7, 4)][1:], c, mt(c))
    for s in (1, -1):
        zahn and stange(k, BEIN, (s * .03, y - .004, z + l * .86), (s * .03, y - .045, z + l * .84), .011, 3, 0); k.add([(s * .064, y + .032, z + .012), (s * .05, y + .03, z + l * .45), (s * .046, y + .05, z + l * .3)], [(0, 1, 2)[::s]], auge, 'g', jit=0)
def haube(k, c=LED, haar=HA50, horn=1., kamm=GLUT, schnauze=True, nacken=True, bart_=None, r=1., tuch_=None):
    """Drachenhaube: Lederkappe mit Schnauze über der Stirn, Hörnern nach hinten, Rückenkamm und Nackenschutz aus Schuppen"""
    kopf50(k, haar, bart_); glocke(k, [(.1 * r, .55), (.106 * r, .59), (.08 * r, .642), (0, .665)], c, 8, cap=False, m=mt(c))
    schnauze and maul(k, c); horn and hoerner(k, .615, horn); kamm and kamm50(k, ((.66, .02), (.65, -.045), (.61, -.09)), kamm)
    if nacken: t = tuch_ or c; nackentuch(k, t, .565, .16, .1, .132, .03, 5, 1.0); zipfel(k, .43, .125, .06, t, 8, 1.05, .02, 0, 1.2, .95)
def helm50(k, c=STAHL, haar=HA50, horn=1.2, kamm=T, rand=BRO, wange=True, bart_=None):
    """Spitzer Stahlhelm mit Drachenkamm von vorn bis in den Nacken und Hörnern, die nach hinten schwingen"""
    kopf50(k, haar, bart_); glocke(k, [(.101, .545), (.103, .59), (.07, .655), (0, .695)], c, 8, cap=False); lat(k, [(.106, .548), (.106, .572)], rand, 8, (0, 0, -.004), PI / 8, cap=False, m=mt(rand)); kiste(k, rand, (0, .515, .098), (.014, .055, .012), ohne=(0, 3))
    if kamm is not None: two(k, [(0, .6, .105), (0, .7, .085), (0, .672, .045), (0, .765, .01), (0, .715, -.03), (0, .75, -.09), (0, .66, -.09), (0, .66, -.15), (0, .56, -.1), (0, .65, -.02)], [(0, 1, 2, 9), (2, 3, 4, 9), (4, 5, 6, 9), (6, 7, 8, 9)], kamm, mt(kamm))
    horn and hoerner(k, .6, horn, KOHLE, .09)
    if wange:
        for s in (1, -1): two(k, [(s * .1, .553, .045), (s * .102, .553, -.035), (s * .084, .44, .0), (s * .076, .47, .05)], [(0, 1, 2, 3)], c)
def flugkappe(k, c=LED, haar=HA50, kamm=None, glas=GLUT, schal_=T, bart_=None):
    """Lederkappe der Drachenflieger: runde Schutzbrille auf der Stirn, Ohrenklappen, wehender Schal"""
    kopf50(k, haar, bart_); glocke(k, [(.098, .55), (.103, .59), (.075, .64), (0, .66)], c, 8, cap=False); lat(k, [(.104, .572), (.1065, .596)], LED2_, 8, (0, 0, -.004), PI / 8, cap=False)
    for s in (1, -1): rohr(k, BRO, (s * .042, .586, .088), .031, .022, 6, 1, (PI / 2, 0, 0)); k.add([(s * .042 + math.sin(i / 7 * TAU) * .021, .586 + math.cos(i / 6 * TAU) * .021, .1105) for i in range(6)], [tuple(range(6))[::-1]], glas, jit=0); two(k, [(s * .1, .557, .035), (s * .1, .557, -.045), (s * .085, .46, .005)], [(0, 1, 2)], c)
    kamm is not None and kamm50(k, ((.655, .015), (.64, -.05), (.6, -.095)), kamm, .06)
    if schal_ is not None: rohr(k, schal_, (0, .395, 0), .108, .05, 8, .62, m=mt(schal_), sq=.86, oben=False); two(k, [(.02, .43, -.075), (.07, .42, -.07), (.13, .3, -.2), (.08, .28, -.21)], [(0, 1, 2, 3)], schal_, mt(schal_))
def stirnband(k, haar=HA2, band=T, bart_=None, zopf_=True):
    """Offenes Haar mit Band in Spielerfarbe und Drachenzahn auf der Stirn, Schopf nach hinten"""
    head(k, H50, haar, None, hairs=True); lat(k, [(.094, .553), (.094, .58)], band, 8, (0, 0, -.006), PI / 8, cap=False, m=mt(band)); stange(k, BEIN, (0, .57, .083), (0, .605, .1), .012, 3, 0); bart_ and k.cone(bart_, (0, .474, .05), .04, -.055, 4, (.3, 0, 0))
    zopf_ and schlauch(k, haar, [(0, .6, -.05), (0, .655, -.1), (0, .57, -.165), (0, .45, -.16)], [.035, .04, .03, 0], 5)
def flechten(k, haar=HA2, tuch_=T):
    """Frauen: langer Zopf nach vorn über die Schulter, Tuch in Spielerfarbe mit Zackenkamm"""
    head(k, H50, haar, None, hairs=True); glocke(k, [(.096, .565), (.09, .62), (0, .655)], tuch_, 8, m=mt(tuch_), cap=False); kamm50(k, ((.65, .0), (.62, -.06)), BEIN, .05); schlauch(k, haar, [(.05, .53, -.07), (.105, .45, -.02), (.09, .35, .085), (.075, .25, .115)], [.036, .034, .028, 0], 5)
def hornkranz(k, haar=HA3):
    """Schmuck der Glutwächterin: Kranz aus kleinen Hörnern über langem hellem Haar"""
    head(k, H50, haar, None, hairs=True); lat(k, [(.095, .56), (.095, .585)], BRO, 8, (0, 0, -.004), PI / 8, cap=False)
    for i in range(7): a = (i - 3) * .62; k.cone(BEIN if i % 2 else KOHLE, (math.sin(a) * .09, .575, math.cos(a) * .088 - .004), .018, .085 + .03 * (i == 3), 4, (math.cos(a) * .25, 0, -math.sin(a) * .25))
    two(k, [(-.07, .57, -.075), (.07, .57, -.075), (.085, .4, -.1), (.05, .3, -.135), (-.05, .3, -.135), (-.085, .4, -.1)], [(0, 1, 2, 5), (5, 2, 3, 4)], haar)
# ---------- Schild und Waffen ----------
SCHUPPE = lambda w, h: [(-w * .62, h * .8), (-w, h * .3), (-w * .82, -h * .3), (0, -h), (w * .82, -h * .3), (w, h * .3), (w * .62, h * .8), (0, h * .92)]
def schuppenschild(k, p, ry, w=.115, h=.17, c=T, rand=KOHLE, kerben=BEIN):
    """Schild aus einer einzigen großen Drachenschuppe: spitz nach unten, Grat in der Mitte, drei Krallenspuren"""
    form(k, p, ry, SCHUPPE(w, h), c, rand, 1.12, .04, LED, .02)
    with k.at(p, ry):
        for i, x in enumerate((-.045, .0, .045)) if kerben is not None else (): a, b = (x + .018, .075 - .02 * abs(i - 1)), (x - .014, -.055); zz = lambda x, y: .043 - .36 * max(abs(x) * 1., abs(y - .02) * .33) ; k.add([(a[0], a[1], zz(*a) + .004), (x - .013, .01, zz(x - .013, .01) + .004), (b[0], b[1], zz(*b) + .004), (x + .012, .01, zz(x + .012, .01) + .004)], [(0, 1, 2, 3)], kerben, mt(kerben), jit=0)
def krallenspeer(k, H, L=1.0, low=-.26, wimp=None, s=1., c=STAHL):
    """Speer mit langer Spitze zwischen zwei gebogenen Krallen"""
    b, a = schaft(k, H, L, low, HOL2, .0135); klinge_(k, b, a, [(-.014, -.03), (.014, -.03), (.034 * s, .06 * s), (0, .19 * s), (-.034 * s, .06 * s)], c, .013); x, y, z = b
    for q in (1, -1): schlauch(k, BEIN, [(x, y - .05, z), (x + q * .06 * s, y - .01, z + .01), (x + q * .055 * s, y + .075 * s, z + .03)], [.013, .015, 0], 4)
    k.cone(T, (x, y - .05, z), .032, -.075, 5, m='t')
    if wimp is not None: two(k, [(x, y - .1, z - .007), (x, y - .3, z - .03), (x - .02, y - .34, z - .16), (x - .01, y - .24, z - .17), (x - .02, y - .23, z - .3), (x - .01, y - .15, z - .2), (x - .02, y - .08, z - .28)], [(0, 1, 2, 3), (0, 3, 4, 5), (0, 5, 6)], wimp, mt(wimp))
def zahnklinge(k, H, L=.42, c=STAHL, s=1., griff=LED2_):
    """Breites Schwert, der Rücken gezackt wie ein Drachenkamm"""
    with k.at(H, 0, s, .42): k.rod(griff, (0, -.075, 0), (0, .045, 0), .016, 5); perle(k, BEIN, (0, -.09, 0), .024); kiste(k, BRO, (0, .04, .005), (.036, .022, .105), ohne=()); plate(k, [(-.026, .06), (.03, .06), (.046, L * .55), (.035, L * .85), (-.004, L * 1.08), (-.02, L * .82), (-.052, L * .78), (-.024, L * .62), (-.054, L * .55), (-.024, L * .4), (-.05, L * .32), (-.024, L * .2)], .018, c)
def hornarmbrust(k, H):
    """Armbrust mit einem Bogen aus zwei Drachenhörnern"""
    with k.at((H[0] - .02, H[1] + .03, H[2])): kiste(k, HOL2, (0, -.02, .05), (.04, .045, .42), ohne=()); [schlauch(k, [KOHLE, BEIN], [(0, .02, .24), (q * .11, .02, .245), (q * .21, .02, .14)], [.022, .019, .004], 4) for q in (1, -1)]; [k.rod(BEIN, (q * .2, .02, .15), (0, .034, .03), .004, 3) for q in (1, -1)]; k.rod(STAHL, (0, .04, .06), (0, .034, .33), .008, 4); k.rod(T, (0, 0, .13), (0, 0, .175), .036, 5, m='t')
def zeichen50(k, s=1., c=BEIN):
    """Zeichen des Volkes: Drachenauge zwischen zwei Schwingen, Blick +z"""
    A = lambda P, c, m=None: k.add([(x * s, y * s, .004) for x, y in P], [tuple(range(len(P)))], c, m or mt(c), jit=0)
    for q in (1, -1): [A([(q * x, y) for x, y in P][::q], c) for P in ([(.028, .0), (.105, .095), (.1, .035), (.045, -.03)], [(.045, -.03), (.1, .035), (.082, -.01)], [(.03, -.045), (.075, -.018), (.05, -.06)])]
    A([(-.028, 0), (0, -.048), (.028, 0), (0, .048)], GLUT, 'g')
def banner50(k, H):
    """Feldzeichen: eine Drachenschwinge in Spielerfarbe an gebogenen Rippen, darüber ein kleiner Drachenschädel"""
    x, y, z = mast_(k, H, 1.2, c=HOL2, knauf=None); k.ball(BEIN, (x, y + .015, z), (.038, .035, .045), 0, 0, (0, 0, 0)); k.cone(BEIN, (x, y + .005, z + .02), .026, .085, 4, (PI / 2, 0, 0)); [stange(k, KOHLE, (x + q * .022, y + .035, z - .01), (x + q * .06, y + .1, z - .06), .014, 4, 0) for q in (1, -1)]
    w = (x, y - .05, z); F = [(x - .5, y - .06, z - .1), (x - .52, y - .3, z - .13), (x - .36, y - .48, z - .1), (x - .13, y - .52, z - .04)]; R = (x, y - .42, z)
    for i in range(3): m = L3(L3(F[i], F[i + 1], .5), w, .2); two(k, [w, F[i], m, F[i + 1]], [(0, 1, 2, 3)], T if i != 1 else tint(T, .9), 't')
    m = L3(L3(F[3], R, .5), w, .15); two(k, [w, F[3], m, R], [(0, 1, 2, 3)], T, 't')
    for f in F: stange(k, HOL2, w, L3(w, f, 1.04), .013, 4, .3)
    for e in (1, -1): k.st.append(k.st[-1] @ Matrix.Translation((x - .25, y - .24, z - .07 + e * .022)) @ Matrix.Rotation(-.22 if e > 0 else PI - .22, 4, 'Y')); zeichen50(k, 1.15); k.st.pop()
def glutstab(k, H):
    """Heilstab: eine Drachenkralle hält das Licht"""
    x, y, z = stab_(k, H, .64, c=HOL2)
    for i in range(3): a = i * TAU / 3 + .5; schlauch(k, BEIN, [(x, y - .01, z), (x + math.sin(a) * .055, y + .035, z + math.cos(a) * .055), (x + math.sin(a) * .02, y + .115, z + math.cos(a) * .02)], [.014, .013, 0], 4)
    licht(k, (x, y + .055, z), .045); two(k, [(x, y - .04, z + .014), (x + .05, y - .1, z + .03), (x + .04, y - .19, z + .03), (x, y - .1, z + .016)], [(0, 1, 2, 3)], T, 't')
def schale(k, H): lat(k, [(.025, -.03), (.058, .0), (.05, .025)], BRO, 7, (H[0], H[1] + .01, H[2] + .02), cap=0x6b8f3e)
def glutei(k, H, r=1.):
    """Brandtopf in Form eines Dracheneis, durch die Sprünge leuchtet die Glut"""
    x, y, z = H; p = (x, y - .005, z + .055); k.ball(KOHLE, p, (.05 * r, .062 * r, .05 * r), 1, 0, (0, 0, 0))
    for a in (.3, 1.7, 3.1, 4.4): q = lambda b, h: (p[0] + math.sin(b) * .053 * r * math.cos(h), p[1] + math.sin(h) * .066 * r, p[2] + math.cos(b) * .053 * r * math.cos(h)); two(k, [q(a, .8), q(a + .24, .15), q(a - .04, -.6), q(a - .16, .1)], [(0, 1, 2, 3)], GLUT, 'g')
    k.rod(ROPE, (p[0], p[1] + .055 * r, p[2]), (p[0] + .015, p[1] + .1 * r, p[2]), .008, 3); k.ball(FLAM, (p[0] + .016, p[1] + .105 * r, p[2]), .02, 0, m='g')
def koecher50(k, n=4):
    """Köcher aus einem Schuppenschwanz auf dem Rücken"""
    rohr(k, LED2_, (.045, .22, -.105), .036, .2, 6, 1.2, (-.1, 0, -.35), oben=True); rohr(k, T, (.1, .36, -.122), .047, .035, 6, 1.02, (-.1, 0, -.35), m='t'); [kiste(k, FLAM if i % 2 else BEIN, (.115 + i * .02, .425 + (i % 2) * .015, -.12 + (i % 2) * .02), (.014, .055, .014), (0, 0, -.35)) for i in range(n)]
# ---------- Reittier ----------
def bergpferd(k, c=0x7a5a40, mane=0x2e221c, saum=LED2_, lang=False, zeug=LED2_, stirn=None, reihen=2, leicht=False, **kw):
    """Zottiges Bergpferd: dichte Mähne, Behang bis über die Hufe, Fellfransen am Bauch, Decke aus Drachenschuppen in Spielerfarbe"""
    pferd(k, c, mane, maehne='voll', zottel=None if leicht else tint(c, 1.18), dick=kw.pop('dick', 1.07), **kw); two(k, [(0, .8, .34), (-.034, .75, .4), (0, .69, .475), (.034, .75, .4)], [(0, 1, 2, 3)], mane)
    F = tint(c, .85); [k.add([(s * .1, .37, z - .05), (s * .1, .37, z + .05), (s * .075, .285, z - .01)], [(0, 2, 1), (0, 1, 2)], F, jit=.1) for s in (1, -1) for z in (-.1, 0, .1) if not leicht]
    if lang:
        k.st.append(k.st[-1] @ Matrix.Diagonal((1, 1.055, 1, 1))); decke(k, [(-.33, .12), (-.24, .147), (-.1, .143), (.0, .136), (.16, .141)], .3, T, None, T); k.st.pop(); Z = [(-.31, .16), (.15, .16)]
    else: decke(k, [(-.24, .126), (-.02, .13), (.13, .13)], .34, T, None, T); Z = [(-.23, .14), (.12, .14)]
    for s in (1, -1):                                                  # Schuppenreihen auf der Decke
        for r in range(reihen):
            y = .435 - .07 * r if not lang else .47 - .085 * r; n = 4 if lang else 3; (z0, w), (z1, _) = Z; b = (z1 - z0) / n; X = w + (.036 if lang else .024) + .008 * r
            for i in range(n): z = z0 + b * (i + .5 * (r % 2) * .0); k.add([(s * (X - .008), y, z), (s * (X - .008), y, z + b), (s * (X + .012), y - .075, z + b / 2)], [(0, 1, 2)[::-s]], (SCHU, KOHLE)[r % 2] if lang else saum, jit=.06)
    zaum(k, zeug, BRO); gurt(k, zeug, None if leicht else BEIN, 5)
    if stirn is not None: rossstirn(k, stirn); kamm50(k, ((.79, .36), (.75, .42)), GLUT, .06); [stange(k, BEIN, (q * .03, .765, .4), (q * .06, .85, .33), .015, 4, 0) for q in (1, -1)]
    return SY
bn = lambda c, b=LED2_, w=1., s=None, kn=None: lambda k: stiefel(k, c, b, w, s, kn)
ae = lambda s=LED2_, c=T, w=1.: a_(c, None, w, stulpe(s, 1.08))        # Ärmel mit Lederstulpe
nackt = lambda s=LED: a_(H50, None, 1.04, stulpe(s, 1.12, .3, .75))
def schurz50(k, c=LED): two(k, [(-.06, .235, .102), (.06, .235, .102), (.075, .1, .125), (0, .06, .132), (-.075, .1, .125)], [(0, 4, 3, 2, 1)], c)
V50 = Volk(50, H50,
    bein={'*': bn(LED), 'worker': bn(FELL, LED), 'worker_1': bn(LED2_, LED), 'scout': bn(LED, LED2_), 'spear': bn(FELL, LED2_), 'spear_1': bn(LED, KOHLE, 1., SCHU), 'sword': bn(LED2_, LED), 'sword_1': bn(LED2_, KOHLE, 1.05, SCHU, True), 'archer': bn(LED, LED2_), 'archer_1': bn(KOHLE, LED), 'xbow': bn(LED2_, KOHLE, 1., LED), 'healer': bn(BEIN, LED), 'banner': bn(LED2_, KOHLE, 1.03, BRO), 'gunner': bn(FELL, KOHLE), 'musk': bn(LED, KOHLE, 1., SCHU), 'skirm': bn(LED2_, LED), 'gren': bn(LED, KOHLE, 1.06), 'keg': bn(FELL, LED2_, 1.06)},
    arm={'*': ae(), 'worker': nackt(), 'worker_1': ae(LED), 'scout': ae(LED), 'spear': ae(LED), 'spear_1': ae(SCHU), 'sword': nackt(LED2_), 'sword_1': ae(STAHL, T, 1.04), 'archer': nackt(LED2_), 'archer_1': ae(LED2_), 'xbow': ae(KOHLE), 'healer': a_(BEIN, None, 1.05, stulpe(T, 1.1)), 'banner': ae(BRO), 'knight': ae(STAHL, T, 1.04), 'rider': nackt(), 'rider_1': ae(SCHU), 'gunner': ae(LED2_), 'musk': ae(LED), 'skirm': ae(FELL), 'gren': nackt(KOHLE), 'keg': nackt(LED), 'drag': ae(LED2_)},
    rumpf={'*': lambda k: wams(k), 'worker': lambda k: (kittel(k, T, 1.), schurz50(k)), 'worker_1': lambda k: (kittel(k, T, .97, BEIN), schurz50(k, BEIN), zahnkette(k, 5)), 'scout': lambda k: (kittel(k, T, 1., LED), riemen_(k)), 'spear': lambda k: wams(k, T, LED, 1., 2, 1), 'spear_1': lambda k: schuppenrock(k, T, None, 1.04), 'sword': lambda k: (wams(k, T, LED2_, 1.02, 1, 2), riemen_(k), zahnkette(k, 5)), 'sword_1': lambda k: (schuppenrock(k, T, SCHU, 1.07), dornen(k, SCHU, 1.03)),
           'archer': lambda k: (kittel(k, T, .98, LED), riemen_(k, LED)), 'archer_1': lambda k: (wams(k, T, LED2_, 1., 2, 1), riemen_(k)), 'xbow': lambda k: (wams(k, T, KOHLE, 1.03, 3, 1), beutel(k, LED2_)), 'healer': lambda k: (torso(k, BEIN, 'v', BEIN, 'v', LED2_, 1., True), lat(k, [(.152, .055), (.146, .09)], T, 8, s=(1, 1, .82), cap=False), zipfel(k, .44, .07, .13, T, 8, 1.1, .07), zahnkette(k, 5, 1.12)), 'banner': lambda k: (schuppenrock(k, T, BRO, 1.05), dornen(k, BRO)),
           'knight': lambda k: (schuppenrock(k, STAHL, T, 1.06), dornen(k, T, 1.03)), 'rider': lambda k: (wams(k, T, LED, 1., 2, 1), riemen_(k)), 'rider_1': lambda k: (schuppenrock(k, T, None, 1.04), fellkragen(k, 0x5a4a40)),
           'gunner': lambda k: (kittel(k, T, 1.03, LED), schurz50(k, KOHLE), riemen_(k, LED2_), horn_(k)), 'musk': lambda k: (wams(k, T, LED2_, 1.03, 2, 2), riemen_(k, BEIN), horn_(k)), 'skirm': lambda k: (kittel(k, T, 1., LED2_), fellkragen(k), horn_(k), beutel(k, LED)), 'gren': lambda k: (wams(k, T, LED2_, 1.08, 2, 2), riemen_(k, LED, -1, 1.06), tasche(k, KOHLE, -1)), 'drag': lambda k: (wams(k, T, LED, 1.03, 2, 1), riemen_(k, BEIN)), 'keg': lambda k: (kittel(k, T, 1.07, LED), schurz50(k, LED2_))},
    kopf={'*': lambda k: haube(k), 'worker': lambda k: stirnband(k, HA50, T, HA50, False), 'worker_1': flechten, 'scout': lambda k: flugkappe(k, LED, HA2), 'spear': lambda k: haube(k, LED, horn=.8, tuch_=T), 'spear_1': lambda k: helm50(k, STAHL, HA50, 1.1, T, BRO), 'sword': lambda k: stirnband(k, HA2, T, HA2), 'sword_1': lambda k: haube(k, SCHU, HA50, 1.35, FLAM, bart_=HA50), 'archer': lambda k: haube(k, T, HA50, 0, BEIN, False), 'archer_1': lambda k: haube(k, KOHLE, HA2, .8, T, tuch_=T), 'xbow': lambda k: helm50(k, EISEN, HA2, 0, T, LED2_),
          'healer': hornkranz, 'banner': lambda k: haube(k, BRO, HA50, 1.4, T, tuch_=T), 'knight': lambda k: (helm50(k, STAHL, HA50, 1.45, T, BRO), maul(k, STAHL, .565, .06)), 'rider': lambda k: flugkappe(k, LED2_, HA50, BEIN, FLAM), 'rider_1': lambda k: haube(k, SCHU2, HA2, 1.1, T, tuch_=SCHU2),
          'gunner': lambda k: flugkappe(k, KOHLE, HA3, None, FLAM, None, HA3), 'musk': lambda k: haube(k, SCHU2, HA50, .9, T, tuch_=LED2_), 'skirm': lambda k: haube(k, FELL, HA3, 0, T, False, bart_=HA3), 'gren': lambda k: stirnband(k, HA50, T, HA50), 'drag': lambda k: flugkappe(k, LED, HA50, T, GLUT), 'keg': lambda k: flugkappe(k, LED2_, HA2, GLUT, BEIN, None, HA2)},
    ruecken={'*': lambda k: None, 'worker': lambda k: deckenrolle(k, FELL), 'scout': lambda k: ruecklast(k, LED, (.12, .1, .05), .25), 'spear_1': lambda k: flughaut(k, LED2_, .22, .11, rip=GLUT), 'sword_1': lambda k: flughaut(k, T, .33, .13), 'archer': lambda k: koecher50(k, 3), 'archer_1': lambda k: (koecher50(k, 4), flughaut(k, SCHU2, .24, .11, rip=None)), 'xbow': lambda k: ruecklast(k, LED2_, (.13, .13, .05), .24), 'healer': lambda k: None, 'banner': lambda k: flughaut(k, T, .32, .13, rip=BRO), 'knight': lambda k: flughaut(k, T, .34, .14, rip=STAHL, weit=1.7), 'rider': lambda k: deckenrolle(k, FELL), 'rider_1': lambda k: flughaut(k, T, .28, .125, rip=KOHLE), 'gunner': lambda k: ruecklast(k, LED, (.13, .12, .06), .24), 'musk': lambda k: flughaut(k, T, .22, .11), 'skirm': lambda k: flughaut(k, LED2_, .28, .125, rip=FELL), 'gren': lambda k: ruecklast(k, LED2_, (.15, .14, .06), .24), 'drag': lambda k: flughaut(k, SCHU2, .27, .12, rip=T)},
    schild={'*': lambda k, p, ry: schuppenschild(k, p, ry), 'spear': lambda k, p, ry: schuppenschild(k, p, -.36, .1, .155, T, LED2_, None), 'spear_1': lambda k, p, ry: schuppenschild(k, p, -.36, .12, .185), 'sword': lambda k, p, ry: schuppenschild(k, p, -.36, .105, .15, T, SCHU, None), 'sword_1': lambda k, p, ry: schuppenschild(k, p, -.36, .125, .18, T, SCHU, GLUT), 'rider': lambda k, p, ry: schuppenschild(k, p, ry, .09, .135, T, LED2_, None), 'rider_1': lambda k, p, ry: schuppenschild(k, p, ry, .105, .155), 'knight': lambda k, p, ry: schuppenschild(k, p, ry, .11, .165, T, STAHL, BEIN)},
    speer={'*': krallenspeer, 'spear': lambda k, H: krallenspeer(k, H, 1.0, s=.9), 'spear_1': lambda k, H: krallenspeer(k, H, 1.2, -.27, T, 1.15), 'rider': lambda k, H: krallenspeer(k, H, 1.08, -.36), 'rider_1': lambda k, H: krallenspeer(k, H, 1.28, -.42, T, 1.1)}, klinge={'*': zahnklinge, 'sword_1': lambda k, H: zahnklinge(k, H, .46, STAHL, 1.12)}, lanze=lambda k, H: krallenspeer(k, H, 1.48, -.5, T, 1.35),
    bogen=dict(L=.3, wood=KOHLE, rec=True, tip=BEIN), armbrust=hornarmbrust, signal=horn, stab=glutstab, linke={'healer': schale, '*': lambda k, H: None}, fahne=banner50, bombe=glutei,
    gewehr={'gunner': dict(L=.56, r=.021, lunte=True, stock=HOL2, metal=BRO), 'musk': dict(L=.74, r=.016, lunte=True, stock=HOL2), 'skirm': dict(L=.86, r=.012, stock=HOL2), 'drag': dict(L=.46, r=.017, stock=HOL2, metal=BRO)},
    fass=lambda k: (lat(k, [(.085, 0), (.118, .06), (.12, .15), (.088, .22)], [HOL2, T, HOL2], 9, cap=KOHLE), [k.cyl(BRO, (0, y, 0), r, .018, 9) for y, r in ((.03, .108), (.175, .111))], funke(k, LUNTE)),
    ross={'*': bergpferd, 'scout': lambda k: bergpferd(k, 0x9a8468, 0x4a3a2c, LED, leicht=True), 'rider': lambda k: bergpferd(k, 0x6a4a34, 0x241a16), 'rider_1': lambda k: bergpferd(k, 0x4a4446, 0x1c1819, SCHU, sock=0x8a8480), 'knight': lambda k: bergpferd(k, 0xb9b0a6, 0x6d6660, SCHU, True, stirn=STAHL, leicht=True), 'drag': lambda k: bergpferd(k, 0x7d5536, 0xd8c39c, KOHLE)},
    sitz={'*': (LED, LED2_), 'scout': (FELL, LED), 'rider': (LED, LED2_), 'rider_1': (LED2_, KOHLE), 'knight': (LED2_, STAHL), 'drag': (LED2_, LED)})
G50 = globals()
# ====================================================================== eigene Einheit: der Kriegsdrache
def drachenreiter(k):
    """Reiter im Sattel, Hüfte bei y .19 wie units.py: Schuppenwams und Schwingenumhang in Spielerfarbe, Hörnerhaube, beide Fäuste am Zügel"""
    schuppenrock(k, T, None, 1.04, 0.); haube(k, SCHU2, HA50, .95, FLAM); flughaut(k, T, .27, .125); dornen(k, BRO)
    for s in (1, -1):
        stange(k, LED, (s * .06, .185, .02), (s * .2, .13, .17), .052, 5, .9, ende=True); stange(k, LED2_, (s * .2, .14, .165), (s * .235, -.04, .08), .04, 5, .95, anfang=True); kiste(k, LED2_, (s * .238, -.075, .1), (.06, .05, .13), ohne=())
        E, H = (s * .15, .3, .07), (s * .06, .29, .2); stange(k, T, (s * SX, SHO, 0), E, .042, 5, .9, m='t', anfang=True); stange(k, LED2_, E, H, .032, 5, anfang=True); k.ball(H50, H, .036, 0)
def u_f50(k):
    """Kriegsdrache mit Reiter. Ursprung am Boden zwischen den Füßen, Maul bei y 1.35, z 1.75"""
    k.cull = False; k.ao = .5; k.jit = .05
    S = [(.93, -.98, .13, .13), (.9, -.74, .25, .26), (.86, -.42, .33, .35), (.83, -.05, .4, .42), (.86, .34, .4, .43), (.95, .64, .29, .33), (1.03, .8, .15, .17)]; f = wurm(k, S, fell_(10), 10); at = lambda z: next(j + (z - S[j][1]) / (S[j + 1][1] - S[j][1]) for j in range(6) if S[j][1] <= z <= S[j + 1][1])
    for z, h in ((.7, .17), (.54, .15), (-.6, .15), (-.76, .16), (-.92, .14)): zacke(k, f(PI / 2, at(z), -.02), h, .17, neig=.75)
    def platte(a, z, b, l, c, o=.012): u = lambda z: at(max(-.97, min(.79, z))); P = [f(a, u(z + l * .55), -.004), f(a - b, u(z), o), f(a, u(z - l * .75), o * 1.7), f(a + b, u(z), o)]; k.add(P, [(0, 1, 2), (0, 2, 3)] if math.cos(a) > 0 else [(0, 1, 2), (0, 2, 3)], c, jit=.07)
    for s in (0, 1):                                                   # Schuppen auf Schulter, Flanke und Kruppe
        for i, (a, z) in enumerate(((.5, .6), (.16, .56), (-.2, .55), (.33, .42), (-.04, .4), (.5, -.62), (.1, -.62), (.32, -.8), (-.08, -.8), (.75, .5))): platte(PI - a if s else a, z, .17 if z > 0 else .24, .16, (SCHU2, SCHU3, SCHU2)[i % 3])
    def bahn(A, Z, c, o=.022, m=None):
        for i in range(len(Z) - 1):
            for j in range(len(A) - 1): k.add([f(A[j], at(Z[i]), o), f(A[j + 1], at(Z[i]), o), f(A[j + 1], at(Z[i + 1]), o), f(A[j], at(Z[i + 1]), o)], [(0, 1, 2, 3)], c if (i + j) % 2 or c != T else tint(c, .93), m or mt(c), jit=.02)
    A = [PI / 2 + a for a in (-.943, -.3142, .3142, .943)]; bahn(A, (-.52, -.42, -.05, .34, .46), T); bahn([A[0] - .02, A[0] + .1], (-.52, -.42, -.05, .34, .46), BRO, .027); bahn([A[-1] - .1, A[-1] + .02], (-.52, -.42, -.05, .34, .46), BRO, .027)
    for q in (0, 1):                                                   # Tuch mit Schuppensaum hinter den Flügeln, Flankentuch darunter, Bauchgurte
        w = lambda a: PI - a if q else a; v = lambda *P: P[::-1] if q else P
        bahn(sorted([w(-.42), w(-.05), w(.3)]), (-.5, -.42, -.05, .16), T, .02)
        for i in range(4): z = -.5 + .165 * i; k.add(v(f(w(-.42), at(z), .02), f(w(-.42), at(z + .165), .02), f(w(-.72), at(z + .0825), .03)), [(0, 1, 2)], T, 't'); k.add(v(f(w(-.42), at(z), .026), f(w(-.42), at(z + .165), .026), f(w(-.55), at(z + .0825), .034)), [(0, 1, 2)], BRO)
    for z in (-.3, .14): bahn([-PI + .72 + i * (PI - 1.44) / 5 for i in range(6)], (z - .03, z + .03), LED2_, .012)
    k.add([f(PI / 2 + a, at(z), o) for z, a, o in ((.46, -.5, .024), (.46, .5, .024), (.62, .32, .024), (.62, -.32, .024))], [(3, 2, 1, 0)], T, 't')
    with k.at((0, 1.275, .06)):                                        # Sattel mit Vorder- und Hinterzwiesel, Rolle und Taschen
        lat(k, [(.17, -.03), (.16, .045)], LED2_, 8, ph=PI / 8, s=(1, 1, 1.25), cap=LED); kiste(k, LED, (0, .02, -.2), (.26, .12, .05), (-.3, 0, 0), ohne=(0,)); kiste(k, BRO, (0, .13, -.236), (.27, .025, .055), (-.3, 0, 0), ohne=(0,)); schlauch(k, KOHLE, [(0, .02, .2), (0, .13, .235), (0, .17, .3)], [.035, .028, 0], 5); k.rod(FELL, (-.15, .035, -.31), (.15, .035, -.31), .055, 6)
        k.at((0, -.145, .02)).__enter__(); drachenreiter(k); k.st.pop()
        for s in (1, -1): k.tube(LED2_, [(s * .06, .145, .22), (s * .12, .08, .42), (s * .13, .02, .58)], .009, 3)
    with k.part('neck', (0, 1.0, .66)):
        N = [(-.03, -.2, .2, .23), (.03, -.04, .225, .25), (.13, .1, .2, .225), (.27, .25, .165, .19), (.43, .37, .14, .16), (.52, .5, .13, .14)]; g = wurm(k, N, fell_(8), 8, (True, True))
        for u in (1.9, 2.6, 3.3, 3.9, 4.5): zacke(k, g(PI / 2, u, -.015), .14, .14, neig=.9)
        for i in range(8): a, b = (i - .5) / 8 * TAU, (i + .5) / 8 * TAU; k.add([g(a, 2.75, .014), g(b, 2.75, .014), g(b, 3.0, .014), g(a, 3.0, .014)], [(0, 1, 2, 3)], T, 't'); k.add([g(a, 3.0, .014), g(b, 3.0, .014), g(b, 3.4, .014), g(a, 3.4, .014)], [(0, 1, 2, 3)], T, 't')      # Halsband in Spielerfarbe
        with k.at((0, .49, .5)): drachenkopf(k)
    with k.part('tail', (0, .92, -.86)):
        Z = [(.12, -1.62, .02, .02), (.02, -1.3, .045, .045), (-.05, -.95, .075, .075), (-.06, -.55, .11, .11), (-.02, -.15, .16, .17), (.0, .1, .17, .18)]; g = wurm(k, Z, fell_(8), 8, (True, True))
        for u in (1.3, 1.85, 2.4, 2.95, 3.5, 4.1): zacke(k, g(PI / 2, u, -.012), .06 + .02 * u, .13, neig=.9)
        for s in (1, -1): bh(k, [(0, .045, -1.28), (s * .2, .07, -1.36), (s * .13, .09, -1.46), (0, .1, -1.5)], GLUT, s=s); bh(k, [(0, .1, -1.5), (s * .13, .09, -1.46), (s * .17, .13, -1.6), (0, .14, -1.72)], SCHU3, s=s)
    with k.part('claw', (0, .74, -.06)):
        for s in (1, -1): drachenbein(k, s, (s * .29, .03, .34), (s * .37, -.33, .27), (s * .36, -.7, .38), .115); drachenbein(k, s, (s * .28, -.11, -.33), (s * .4, -.34, -.2), (s * .37, -.7, -.36), .15)
    for s, n in ((1, 'flapL'), (-1, 'flapR')):
        with k.part(n, (s * .25, 1.06, .26)): schwinge(k, s)
def g50(k): haube(k, BRO, HA50, 1.5, T, tuch_=T); kamm50(k, ((.69, .03), (.68, -.05)), FLAM, .09, .07)
ALL = {n: U(sparsam(figur(V50, r), G50)) for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f50{'_1' if r.endswith('_1') else ''}"]} | {'u_f50': u_f50} | spaete(V50, g50, STAHL, BEIN, G50)
