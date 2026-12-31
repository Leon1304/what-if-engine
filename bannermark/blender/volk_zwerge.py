# Trachten des Volkes 53 Zwerge: klein, breit, Kopf tief zwischen den Schultern, geflochtene Bärte bis zum Gürtel, dicke Zöpfe bei den Frauen, Eisen mit matt goldenen Runen.
# Schulterhöhe .385 wie bei allen Völkern (Rüstungen und Umhänge aus js/gear.js passen), Schultern bei x ±.128, Scheitel unter .72. Keine Hörner an Helmen, keine Rundschilde: das sind die Nordvölker.
# Reiter auf Widdern (scout, rider) und Keilern (knight, drag, cuir), Teile und Sitzhöhe wie beim Pferd. F(rolle, …) baut eine Figur: Haltung nach Rolle, alles andere aus den Bauteilen hier.
from tracht import *
from schlank import schlauch, stange, rohr, kiste, perle, arm_s, head_s
SX5, HY, KS = .128, .47, 1.1                                            # Schulter, Kopfmitte, Maßstab des Kopfes
HT, HT2, HT3, NAS = 0xe2ab88, 0xc98d68, 0xefc3a4, 0xd98a70
ROS, BLO, SCH, BRN, GRA_, WEI, KUP, KAS = 0xb04c24, 0xd9ac58, 0x2c2524, 0x6b4228, 0x9d9b98, 0xe8e4dc, 0xd4803c, 0x8a3420
EIS, EIS2, STA, GLD, RUN = 0x68707a, 0x444a53, 0x9ea7b1, 0xc4964a, 0xe2ae55
GRAN, LED, LED2_, FEL, WOL, STOF, STOF2 = 0x8b8e93, 0x7a4d2e, 0x40291c, 0x8d7b66, 0xd9cfbc, 0x6a6258, 0x4d5560
L3 = lambda a, b, t: tuple(p + (q - p) * t for p, q in zip(a, b))
def fl(k, P, c, m=None, jit=.02): k.add(P, [tuple(range(len(P)))], c, m or mt(c), jit=jit)
def zw(k, P, c, m=None): two(k, P, [tuple(range(len(P)))], c, m or mt(c))
# ====================================================================== Rumpf
def leib(k, C=T, rock=None, gurt=LED2_, schn=GLD, w=1., saum=.098, ring=None):
    """Tonnenförmiger Rumpf mit kurzem Rock und breitem Gürtel; C = Farbe oder Liste der drei Ringe, ring = Saumstreifen"""
    r = rock or (C[0] if isinstance(C, list) else C); C = C if isinstance(C, list) else [C]
    lat(k, [(.166 * w, saum), (.139 * w, .205)], r, 8, ph=PI / 8, s=(1, 1, .84), cap=False); lat(k, [(.139 * w, .2), (.15 * w, .285), (.144 * w, .368), (.07, .432)], C, 8, ph=PI / 8, s=(1, 1, .82), cap=False)
    lat(k, [(.151 * w, .198), (.153 * w, .24)], gurt, 8, ph=PI / 8, s=(1, 1, .84), cap=False)
    if ring is not None: lat(k, [(.17 * w, saum - .002), (.164 * w, saum + .024)], ring, 8, ph=PI / 8, s=(1, 1, .84), cap=False)
    if schn: z = .119 * w; fl(k, [(-.036, .192, z + .003), (.036, .192, z + .003), (.036, .246, z + .004), (-.036, .246, z + .004)], schn, jit=0); fl(k, [(-.018, .206, z + .006), (.018, .206, z + .006), (.018, .232, z + .007), (-.018, .232, z + .007)], gurt, jit=0)
def kette(k, c=EIS, w=1., saum=.098, rock=None, c2=None, **kw):
    """Kettenhemd: Ringreihen in zwei Tönen"""
    c2 = c2 or tint(c, .8); leib(k, [c, c2, c], rock or c2, w=w, saum=saum, **kw)
def harnisch(k, c=EIS, w=1., rand=GLD, runen_=True):
    """Bauchiger Brustpanzer mit goldenem Halsrand, vorn Runen"""
    lat(k, [(.152 * w, .238), (.163 * w, .295), (.154 * w, .378), (.078, .434)], [tint(c, .86), c, tint(c, 1.1)], 8, ph=PI / 8, s=(1, 1, .84), cap=False); rand and lat(k, [(.084, .428), (.074, .45)], rand, 8, ph=PI / 8, s=(1, 1, .84), cap=False)
    runen_ and runen(k, [(-.105, .3, .116 * w, -.7), (.105, .3, .116 * w, .7)], .05)
def rune(k, i, h, c=RUN, m='g'):
    """Eine Rune um den Ursprung, Blick +z: Stab mit einem oder zwei schrägen Strichen, drei Formen"""
    b = h * .11; s = lambda x0, y0, x1, y1: fl(k, [(x0 * h - b, y0 * h, 0), (x0 * h + b, y0 * h, 0), (x1 * h + b, y1 * h, 0), (x1 * h - b, y1 * h, 0)], c, m, 0)
    [s(*q) for q in (((-.18, -.5, -.18, .5), (-.18, 0, .22, .42)), ((0, -.5, 0, .5), (-.3, .02, 0, .42), (.0, .0, .3, .42)), ((-.22, -.5, -.22, .5), (.22, -.5, .22, .5), (-.22, .28, .22, -.18)))[i % 3]]
def runen(k, P, h=.05, c=RUN, m='g'):
    for i, (x, y, z, ry) in enumerate(P):
        with k.at((x, y, z), ry): rune(k, i, h, c, m)
def schultern(k, c=EIS, rand=GLD, w=1.):
    """Breite Schulterplatten aus zwei Lagen"""
    for s in (1, -1): q = lambda P: [(s * x * w, y, z) for x, y, z in P][::s]; V = q([(.06, .438, .05), (.06, .438, -.05), (.135, .452, -.055), (.135, .452, .055)]); U_ = q([(.2, .385, .062), (.2, .385, -.062)]); A, B = (V[3], V[2]) if s > 0 else (V[0], V[1]); a, b = (U_[0], U_[1]) if s > 0 else (U_[1], U_[0]); f = lambda P, c: k.add(P, [(0, 1, 2, 3)[::s]], c, mt(c), jit=.03); f([(s * .06, .438, .05), (s * .135 * w, .452, .055), (s * .135 * w, .452, -.055), (s * .06, .438, -.05)], c); f([(s * .135 * w, .452, .055), (s * .2 * w, .388, .062), (s * .2 * w, .388, -.062), (s * .135 * w, .452, -.055)], c); f([(s * .2 * w, .388, .062), (s * .204 * w, .366, .064), (s * .204 * w, .366, -.064), (s * .2 * w, .388, -.062)], rand); [k.add([(s * .06, .438, z * .05), (s * .135 * w, .452, z * .055), (s * .2 * w, .388, z * .062), (s * .11, .36, z * .075)], [(0, 3, 2, 1)[::s * z]], tint(c, .85), mt(c), jit=.03) for z in (1, -1)]
def fellkragen(k, c=FEL): lat(k, [(.168, .372), (.162, .415), (.085, .458)], c, 9, s=(1, 1, .8), cap=False, jit=.14)
def bahn(k, c=T, w=.075, y0=.07, y1=.2, z=.13, hinten=True, saum=GLD):
    """Schurz vorn und hinten"""
    for e in (1, -1) if hinten else (1,): P = [(-w * e, y1, e * (z - .008)), (-w * 1.15 * e, y0, e * (z + .022)), (w * 1.15 * e, y0, e * (z + .022)), (w * e, y1, e * (z - .008))]; zw(k, P, c); saum and fl(k, [L3(P[0], P[1], .86)[:2] + (P[1][2] + e * .001,), (P[1][0], P[1][1], P[1][2] + e * .003), (P[2][0], P[2][1], P[2][2] + e * .003), L3(P[3], P[2], .86)[:2] + (P[2][2] + e * .001,)], saum)
def riemen_(k, c=LED2_, s=1, o=1.):
    """Riemen über Brust und Rücken"""
    for e in (1, -1): P = [(s * .1 * o, .418, e * .07 * o), (s * .03, .345, e * .123 * o), (-s * .05, .28, e * .124 * o), (-s * .115 * o, .235, e * .092 * o)]; [zw(k, [(a[0], a[1] - .017, a[2]), (b[0], b[1] - .017, b[2]), (b[0], b[1] + .017, b[2]), (a[0], a[1] + .017, a[2])][::e], c) for a, b in zip(P, P[1:])]
def umhang(k, c=T, l=.33, w=.15, rand=GLD, z=-.118):
    """Schwerer Umhang mit Runenband am Saum"""
    q = lambda t, f, b: [(-w * f, .425 - l * t, z - b), (0, .43 - l * t, z - b - .03), (w * f, .425 - l * t, z - b)]; A, B, C_, D = q(0, .8, -.022), q(.4, 1.05, .024), q(.84, 1.2, .062), q(1, 1.26, .075)
    for X, Y, f in ((A, B, c), (B, C_, c), (C_, D, rand or c)): [two(k, [X[i], X[i + 1], Y[i + 1], Y[i]], [(0, 1, 2, 3)], f, mt(f)) for i in (0, 1)]
def rucksack(k, c=LED, rolle=T): kiste(k, c, (0, .21, -.165), (.19, .19, .1), ohne=()); kiste(k, tint(c, 1.18), (0, .33, -.17), (.2, .08, .115)); rolle and stange(k, rolle, (-.125, .435, -.165), (.125, .435, -.165), .042, 6, m=mt(rolle), anfang=True, ende=True)
def tasche_(k, s=-1, c=LED, z=.03): kiste(k, c, (s * .158, .13, z), (.05, .085, .09), ohne=(0,)); fl(k, [(s * .184, .165, z - .045), (s * .184, .165, z + .045), (s * .184, .213, z + .045), (s * .184, .213, z - .045)][::-s], tint(c, .7))
def pulverhorn(k, s=1): schlauch(k, [WEI, WEI, GLD], [(s * .15, .26, .06), (s * .185, .2, .05), (s * .18, .15, .02), (s * .165, .125, .0)], [.012, .022, .032, .02], 5, ende=True)
def fussel(k, c, y=.1, r=.17, n=8): lat(k, [(r, y - .012), (r * 1.03, y + .01), (r * .94, y + .034)], c, n, ph=PI / n, s=(1, 1, .84), cap=False, jit=.12)
# ====================================================================== Beine und Arme
def beine(k, c=STOF, boot=LED2_, stulp=None, eisen=None):
    """Kurze, stämmige Beine in schweren Stiefeln; eisen = Kappe und Schiene"""
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * .064, HIP, 0)):
            stange(k, c, (0, -.1, 0), (0, .01, 0), .055, 6, 1.12, m=mt(c)); rohr(k, boot, (0, -.17, 0), .05, .09, 6, 1.15); rohr(k, stulp or tint(boot, 1.25), (0, -.094, 0), .064, .028, 6, 1.02, oben=True, m=mt(stulp)); kiste(k, boot, (0, -.19, .02), (.092, .055, .138))
            eisen and kiste(k, eisen, (0, -.19, .078), (.098, .05, .036)); eisen and fl(k, [(-.034, -.15, .062), (.034, -.15, .062), (.038, -.075, .07), (-.038, -.075, .07)], eisen)
def stulpe53(c=LED2_, rand=None, a=.4, b=.74): return lambda k, s, E, H: (lambda p, q: (stange(k, c, p + (q - p) * a, p + (q - p) * b, .05, 6, 1.02, m=mt(c), ende=True), rand and stange(k, rand, p + (q - p) * (a - .09), p + (q - p) * (a + .04), .056, 6, 1.)))(V3(E), V3(H))
def reif53(c=GLD): return lambda k, s, E, H: (lambda p, q: stange(k, c, p + (q - p) * .5, p + (q - p) * .72, .047, 6, .98))(V3(E), V3(H))
def rbeine(k, c=STOF, boot=LED2_, stulp=None):
    for s in (1, -1): stange(k, c, (s * .06, .205, .02), (s * .185, .15, .1), .058, 6, .92, m=mt(c), ende=True); stange(k, boot, (s * .186, .165, .1), (s * .195, .0, .06), .046, 6, .95, anfang=True); kiste(k, boot, (s * .196, -.045, .085), (.075, .05, .13), ohne=()); stulp and rohr(k, stulp, (s * .188, .09, .08), .054, .026, 6)
# ====================================================================== Kopf: Maße um die Kopfmitte, Maßstab KS
from contextlib import contextmanager
@contextmanager
def kopf_(k):
    with k.at((0, HY, .008), 0, KS): yield
def gesicht(k, haut=HT, haar=ROS, oben=True, brau=True, frau=False):
    """Gesicht mit Knollennase und buschigen Brauen"""
    with kopf_(k):
        head_s(k, haut, haar, None, -.105, oben); perle(k, NAS if haut != HT2 else 0xb8705a, (0, -.012, .092), .024 if not frau else .017)
        if brau: [fl(k, [(s * .008, .03, .087), (s * .058, .038, .074), (s * .056, .054, .07), (s * .01, .048, .083)][::s], haar) for s in (1, -1)]
BART = [(.432, .075, .098), (.395, .094, .128), (.335, .082, .156)]      # y, halbe Breite, z vorn
def flechte(k, c, P, r, ring=GLD, m='v', n=4):
    """Dicker Zopf entlang P: Wülste wechseln, unten Reif und Pinsel"""
    P = [V3(p) for p in P]; L = [0]; [L.append(L[-1] + (b - a).length) for a, b in zip(P, P[1:])]; N = max(3, round(L[-1] / (r * 1.25))); at = lambda t: next(P[i] + (P[i + 1] - P[i]) * ((t * L[-1] - L[i]) / (L[i + 1] - L[i])) for i in range(len(P) - 1) if t * L[-1] <= L[i + 1] + 1e-6)
    Q = [at(i / N) for i in range(N + 1)]; R_ = [r * (1.12 if i % 2 else .8) * (1 - .3 * i / N) for i in range(N + 1)]; schlauch(k, [c if i % 2 else tint(c, .86) for i in range(N)], Q, R_, n); e = Q[-1]; d = (Q[-1] - Q[-2]).normalized(); stange(k, ring, e - d * .012, e + d * .02, r * .92, n + 1, 1., ende=False); stange(k, c, e + d * .016, e + d * .062, r * .8, n, 0)
def bart53(k, c=ROS, stil='breit', ring=GLD, l=1.):
    """Bart bis zum Gürtel; stil breit | zopf | zwei | drei | gabel | spitz | kurz"""
    S = list(BART); S = {'breit': S + [(.262, .058, .168), (.222, .02, .165)], 'spitz': S + [(.25, .045, .166), (.2, .008, .165)], 'gabel': S, 'kurz': S[:2] + [(.352, .05, .14)]}.get(stil, S[:2] + [(.352, .072, .15)]); q = lambda y, w, z: [(-w, y, z - .062), (-w * .5, y - .006, z - .008), (0, y - .01, z), (w * .5, y - .006, z - .008), (w, y, z - .062)]
    for j, (a, b) in enumerate(zip(S, S[1:])):
        A, B = q(*a), q(*b); [fl(k, [A[i], B[i], B[i + 1], A[i + 1]], c if (i + j) % 2 else tint(c, .88), jit=.03) for i in range(4)]
    y, w, z = S[-1]; E = q(y, w, z); fl(k, [E[0], (0, y - .004, z - .08), E[4], E[3], E[2], E[1]], tint(c, .7)); k.add([(-.094, .395, .066), (-.08, .335, .09), (.08, .335, .09), (.094, .395, .066), (.06, .432, .02), (-.06, .432, .02)], [(0, 1, 5), (3, 4, 2)], c, jit=.03)
    if stil == 'zopf': flechte(k, c, [(0, .365, .118), (0, .29, .15), (0, .235, .155)], .043, ring, n=5)
    if stil == 'zwei': [flechte(k, c, [(s * .045, .37, .112), (s * .058, .29, .148), (s * .052, .23, .152)], .032, ring) for s in (1, -1)]
    if stil == 'drei': [flechte(k, c, [(x, .37, .115), (x * 1.25, .3 - .01 * (x == 0), .15), (x * 1.3, .255 - .03 * (x == 0), .152)], .027, ring) for x in (-.06, 0, .06)]
    if stil == 'gabel': [stange(k, c, (s * .038, .355, .12), (s * .075, .215, .152), .045, 5, 0) for s in (1, -1)]; [stange(k, ring, (s * .054, .298, .135), (s * .059, .276, .14), .034, 5, .9) for s in (1, -1)]
    for s in (1, -1): stange(k, tint(c, 1.1), (s * .004, .45, .11), (s * .092, .405, .112), .023, 4, 0)      # Schnauzer
def zoepfe(k, c=KUP, ring=GLD, l=.2, r=.036, n=5):
    """Zwei dicke Zöpfe, die von den Schläfen über die Schultern nach vorn fallen"""
    for s in (1, -1): flechte(k, c, [(s * .086, .455, .01), (s * .108, .4, .098), (s * .09, .4 - l, .152)], r, ring, n=n)
# ---------- Helme und Hauben (Maße im Kopfmaß, Mitte 0) ----------
def helm(k, c=EIS, rand=GLD, nase=True, kamm=None, wange=True, spitz=False, runen_=False):
    """Schwerer Eisenhelm: Stirnband mit Runen, Nasenschutz, Wangenklappen, Kamm von vorn nach hinten"""
    with kopf_(k):
        h = .165 if spitz else .135; glocke(k, [(.105, .035), (.106, .078), (.075, h - .012), (0, h + (.03 if spitz else 0))], [c, c, tint(c, 1.12)], 8, cap=False); lat(k, [(.113, .03), (.113, .062)], rand, 8, (0, 0, -.004), PI / 8, cap=False, m=mt(rand)); nase and kiste(k, rand, (0, -.022, .1), (.022, .066, .018), ohne=(3,), m=mt(rand))
        if wange: [zw(k, [(s * .101, .036, .05), (s * .103, .036, -.03), (s * .096, -.06, -.02), (s * .085, -.062, .05)][::s], c) for s in (1, -1)]
        zw(k, [(.09, .036, -.052), (-.09, .036, -.052), (-.105, -.075, -.075), (.105, -.075, -.075)], tint(c, .85))
        if kamm is not None: P = [(.112, .04), (.1, .115), (.05, .175 if spitz else .165), (-.03, .185), (-.1, .15), (-.135, .06), (-.11, .04)]; plate(k, P, .03, kamm, mt(kamm))
        runen_ and runen(k, [(-.052, .046, .108, -.4), (.052, .046, .108, .4)], .036, EIS2, 'v')
def visierhelm(k, c=EIS, rand=GLD, kamm=T):
    """Geschlossener Kastenhelm: Sehschlitz glüht matt, Kamm in Spielerfarbe"""
    with kopf_(k):
        lat(k, [(.1, -.045), (.112, .02), (.108, .085), (.075, .13), (0, .142)], [tint(c, .9), c, c, tint(c, 1.12)], 8, (0, 0, 0), PI / 8, cap=False); lat(k, [(.119, .036), (.118, .066)], rand, 8, (0, 0, 0), PI / 8, cap=False)
        for s in (1, -1): fl(k, [(s * .012, .0, .113), (s * .05, .004, .1), (s * .05, .024, .1), (s * .012, .02, .113)][::s], 0x1a1614, jit=0); fl(k, [(s * .018, .005, .1145), (s * .042, .008, .1055), (s * .042, .018, .1055), (s * .018, .015, .1145)][::s], RUN, 'g', 0)
        kiste(k, rand, (0, -.05, .1), (.022, .09, .02), ohne=(3,)); kamm is not None and plate(k, [(.115, .06), (.1, .15), (.04, .195), (-.05, .195), (-.12, .15), (-.13, .06)], .036, kamm, mt(kamm))
def kapuze(k, c=T, rand=LED2_, spitz=True):
    """Weite Kapuze, die Spitze fällt nach hinten"""
    with kopf_(k):
        nackentuch(k, c, .055, .145, .1, .135, .03, 5, .78); lat(k, [(.105, .05), (.09, .105), (.05, .15)], c, 8, (0, 0, -.006), PI / 8, cap=True)
        spitz and schlauch(k, c, [(0, .125, -.005), (0, .16, -.07), (0, .115, -.15)], [.066, .044, 0], 5); rand is not None and lat(k, [(.111, .044), (.108, .068)], rand, 8, (0, 0, -.004), PI / 8, cap=False, m=mt(rand))
def grubenhelm(k, c=LED, rand=GLD, licht_=True, klappe=None):
    """Grubenhelm: runde Kappe mit breitem Rand und Laterne auf der Stirn"""
    with kopf_(k):
        lat(k, [(.142, .034), (.1, .052), (.098, .088), (.066, .128), (0, .142)], [tint(c, .8), c, c, tint(c, 1.1)], 9, (0, 0, .004), cap=False); k.add([(math.sin(i / 9 * TAU) * .142, .032, math.cos(i / 9 * TAU) * .142 + .004) for i in range(9)], [tuple(range(9))[::-1]], tint(c, .6)); plate(k, [(.09, .08), (.04, .15), (-.05, .15), (-.1, .08)], .024, rand, mt(rand))
        if klappe is not None: zw(k, [(.09, .036, -.052), (-.09, .036, -.052), (-.105, -.075, -.085), (.105, -.075, -.085)], klappe)
        if licht_: rohr(k, EIS2, (0, .085, .088), .036, .03, 6, 1.1, (PI / 2, 0, 0)); fl(k, [(math.sin(i / 6 * TAU) * .034, .085 + math.cos(i / 6 * TAU) * .034, .1185) for i in range(6)][::-1], 0xffd884, 'g', 0); kiste(k, EIS2, (0, .115, .095), (.05, .014, .06))
def kesselhut(k, c=EIS, band=T, brille=False):
    """Breiter Eisenhut mit Band"""
    with kopf_(k):
        n = 10; q = lambda r, y: [(math.sin(i / n * TAU) * r, y, math.cos(i / n * TAU) * r) for i in range(n)]; lat(k, [(.165, .022), (.104, .06), (.102, .092), (.07, .135), (0, .152)], [c, band, tint(c, 1.05), tint(c, 1.15)], n, cap=False); k.add(q(.165, .019), [tuple(range(n))[::-1]], tint(c, .6))
def lederkappe(k, c=LED, glas=RUN, ohr=True, band=None):
    """Lederkappe mit Schutzbrille auf der Stirn"""
    with kopf_(k):
        glocke(k, [(.1, .036), (.104, .078), (.07, .124), (0, .138)], c, 8, cap=False, m=mt(c)); lat(k, [(.107, .052), (.109, .076)], band or LED2_, 8, (0, 0, -.004), PI / 8, cap=False, m=mt(band))
        for s in (1, -1): rohr(k, GLD, (s * .042, .066, .09), .032, .022, 6, 1, (PI / 2, 0, 0)); fl(k, [(s * .042 + math.sin(i / 6 * TAU) * .024, .066 + math.cos(i / 6 * TAU) * .024, .1125) for i in range(6)][::-1], glas, jit=0); ohr and zw(k, [(s * .1, .04, .04), (s * .102, .04, -.05), (s * .09, -.075, .0)][::s], c)
def schopf(k, haar=ROS, band=T, knoten=True):
    """Offenes Haar: Stirnband in Spielerfarbe, wilder Schopf nach hinten gebunden"""
    with kopf_(k):
        k.ball(haar, (0, .03, -.022), (.094, .085, .09), 0, 0, (0, 0, 0)); band is not None and lat(k, [(.0975, .038), (.0975, .066)], band, 8, (0, 0, -.004), PI / 8, cap=False, m=mt(band))
        if knoten: schlauch(k, haar, [(0, .06, -.065), (0, .1, -.12), (0, .03, -.18), (0, -.09, -.175)], [.05, .04, .046, 0], 5); lat(k, [(.047, -.012), (.045, .014)], GLD, 6, (0, .078, -.095), rx=-.75, cap=False); [stange(k, tint(haar, 1.1), (x, .08, z), (x * 1.6, .135, z - .05), .034, 4, 0) for x, z in ((-.045, .03), (.045, .03), (0, .045))]
def haube(k, c=T, haar=KUP, saum=WEI):
    """Kopftuch der Frauen, hinten geknotet"""
    with kopf_(k): glocke(k, [(.1, .045), (.1, .08), (.07, .118), (0, .13)], c, 8, cap=False, m=mt(c)); saum is not None and lat(k, [(.104, .038), (.105, .058)], saum, 8, (0, 0, -.004), PI / 8, cap=False, m=mt(saum)); [zw(k, [(0, .05, -.1), (s * .06, .02, -.135), (s * .035, -.045, -.14)][::s], c) for s in (1, -1)]
def krone(k, haar=GRA_, c=GLD, hoch=.05):
    """Stirnreif mit eckigen Zinnen"""
    with kopf_(k): lat(k, [(.101, .046), (.107, .092)], c, 8, (0, 0, -.004), PI / 8, cap=False); [zw(k, [(math.sin(a - .3) * .107, .052, math.cos(a - .3) * .107 - .004), (math.sin(a + .3) * .107, .052, math.cos(a + .3) * .107 - .004), (math.sin(a + .2) * .109, .125 + .02 * (i == 1), math.cos(a + .2) * .109), (math.sin(a - .2) * .109, .125 + .02 * (i == 1), math.cos(a - .2) * .109)], c) for i, a in enumerate((-.9, 0, .9))]
# ====================================================================== Schilde und Waffen
SECHS = lambda w, h: [(-w * .62, h), (-w, h * .55), (-w, -h * .55), (-w * .62, -h), (w * .62, -h), (w, -h * .55), (w, h * .55), (w * .62, h)]
def eisenschild(k, p, ry, w=.13, h=.175, c=T, rand=EIS, zier=GLD, balken=True, runen_=0, eck=SECHS):
    """Eckiger Turmschild: Feld in Spielerfarbe, breiter Eisenrand mit Nieten, senkrechter Mittelbalken, Raute oder Runen"""
    O = eck(w, h); n = len(O); I = [(x * .8, y * .84) for x, y in O]; z1 = .022
    with k.at(p, ry):
        k.add([(x, y, 0) for x, y in O] + [(x, y, z1) for x, y in I], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], rand, mt(rand), jit=.03); k.add([(x, y, z1) for x, y in I], [tuple(range(n))], c, mt(c), jit=.01); k.add([(x, y, 0) for x, y in O] + [(x, y, -.022) for x, y in O], [(n + i, n + (i + 1) % n, (i + 1) % n, i) for i in range(n)] + [tuple(range(n, 2 * n))[::-1]], tint(rand, .75), jit=.02)
        if balken: kiste(k, rand, (0, -h * .84, z1), (w * .2, h * 1.68, .018), ohne=(0, 1, 3)); fl(k, [(-w * .3, 0, z1 + .028), (0, -w * .42, z1 + .028), (w * .3, 0, z1 + .028), (0, w * .42, z1 + .028)], zier); k.add([(-w * .3, 0, z1 + .028), (0, -w * .42, z1 + .028), (w * .3, 0, z1 + .028), (0, w * .42, z1 + .028), (-w * .42, 0, z1), (0, -w * .56, z1), (w * .42, 0, z1), (0, w * .56, z1)], [(4, 5, 1, 0), (5, 6, 2, 1), (6, 7, 3, 2), (7, 4, 0, 3)], tint(zier, .8))
        for i in range(runen_): 
            for s in (1, -1): y = h * (.52 - 1.04 * i / max(1, runen_ - 1)); k.st.append(k.st[-1] @ Matrix.Translation((s * w * .46, y, z1 + .003))); rune(k, i + (s < 0), h * .3); k.st.pop()
def zweihand(k, H, c=STA, L=.36, s=1., ang=.5, doppel=False, runen_=True, low=-.12, stiel=LED2_):
    """Breite Bartaxt mit eckigem Blatt, Gold am Rücken, Rune auf dem Blatt"""
    with k.at(H, 0, s, ang):
        stange(k, stiel, (0, low, 0), (0, L + .05, 0), .016, 5, ende=True); E = [(.0, L - .055), (.075, L - .085), (.115, L - .15), (.155, L - .06), (.155, L + .055), (.1, L + .055), (.05, L + .03), (0, L + .03)]; plate(k, E, .024, c); plate(k, [(-x, y) for x, y in E] if doppel else [(0, L - .04), (-.055, L - .03), (-.055, L + .02), (0, L + .025)], .024 if doppel else .04, c if doppel else GLD); rohr(k, T, (0, .05, 0), .023, .05, 5, m='t', oben=True, unten=True); perle(k, GLD, (0, low, 0), .024)
        if runen_:
            for q in (1, -1): k.st.append(k.st[-1] @ Matrix.Translation((q * .0135, L - .02, .085)) @ Matrix.Rotation(q * PI / 2, 4, 'Y')); rune(k, 1, .075); k.st.pop()
def hammer53(k, H, L=.34, s=1., ang=.5, c=EIS, low=-.12):
    """Kriegshammer: eckiger Kopf mit goldenen Bändern"""
    with k.at(H, 0, s, ang): stange(k, LED2_, (0, low, 0), (0, L, 0), .017, 5); kiste(k, c, (0, L - .055, .015), (.095, .11, .2), ohne=()); [kiste(k, GLD, (0, L - .06, .015 + z), (.103, .12, .03), ohne=()) for z in (-.075, .075)]; rohr(k, T, (0, .06, 0), .023, .05, 5, m='t', oben=True, unten=True); perle(k, GLD, (0, low, 0), .025)
def spiess(k, H, L=.82, low=-.24, art='sau', wimp=None):
    """Kurzer dicker Spieß: sau = Saufeder mit Querstange, axt = Hallenaxt mit Beil und Haken"""
    b, a = schaft(k, H, L, low, 0x5a3c26, .0165)
    if art == 'sau': klinge_(k, b, a, [(-.018, -.05), (.018, -.05), (.05, .03), (.03, .11), (0, .17), (-.03, .11), (-.05, .03)], STA, .02); k.rod(GLD, (b[0] - .07, b[1] - .035, b[2]), (b[0] + .07, b[1] - .035, b[2]), .012, 4)
    else: klinge_(k, b, a, [(-.02, -.16), (.03, -.13), (.09, -.18), (.14, -.13), (.14, .01), (.09, .03), (.03, -.02), (.02, .03), (0, .15), (-.02, .03), (-.03, -.03), (-.1, -.07), (-.03, -.09)], STA, .02); rohr(k, GLD, (b[0], b[1] - .2, b[2] - .02), .024, .04, 5, oben=True, unten=True)
    rohr(k, T, (b[0], b[1] - .29, b[2] - .028), .026, .07, 5, m='t', oben=True, unten=True); wimp is not None and zw(k, [(b[0], b[1] - .06, b[2] - .01), (b[0], b[1] - .3, b[2] - .03), (b[0] - .01, b[1] - .23, b[2] - .17), (b[0], b[1] - .17, b[2] - .3)], wimp)
def armbrust53(k, H):
    """Schwere Armbrust mit Stahlbogen und Winde"""
    with k.at((H[0] - .02, H[1] + .03, H[2])): kiste(k, 0x5a3c26, (0, -.025, .03), (.05, .055, .42), ohne=()); schlauch(k, STA, [(-.23, .02, .11), (-.12, .02, .22), (0, .02, .245), (.12, .02, .22), (.23, .02, .11)], [.008, .018, .023, .018, .008], 4); [k.rod(WEI, (q * .22, .02, .115), (0, .034, .0), .004, 3) for q in (1, -1)]; stange(k, STA, (0, .042, .02), (0, .038, .31), .009, 4, .2); kiste(k, T, (0, -.032, .12), (.058, .066, .06), m='t', ohne=()); rohr(k, GLD, (-.045, .0, -.12), .034, .09, 6, 1, (0, 0, -PI / 2), oben=True, unten=True)
def buechse(k, p, L=.5, r=.022, maul=1.45, stock=0x5a3a24, metal=EIS2, zier=GLD, tief=.1, lunte=False, bay=None):
    """Zwergenbüchse: dicker achteckiger Lauf, Mündung weitet sich, goldene Bänder"""
    with k.at(p):
        plate(k, [(-.2, .004), (-.06, .024), (L * .55, .018), (L * .55, -.016), (.05, -.024), (-.05, -.03), (-.195, -.075)], .042, stock); lat(k, [(r * 1.25, -.05), (r * 1.1, .06), (r, L - tief), (r * maul, L), (r * maul * .72, L - .002)], [metal, metal, metal if maul < 2 else GLD, tint(metal, .7)], 6, (0, .034, 0), PI / 6, cap=0x15110e, rx=PI / 2); [lat(k, [(r * 1.36, z), (r * 1.36, z + .026)], zier, 6, (0, .034, 0), PI / 6, rx=PI / 2, cap=False) for z in (.0, L * .5)]; kiste(k, zier, (.028, .012, .0), (.016, .045, .06), ohne=()); kiste(k, T, (0, -.026, L * .24), (.05, .048, .07), m='t', ohne=())
        lunte and (k.rod(ROPE, (.034, .05, .035), (.036, .09, .01), .008, 3), perle(k, EMBER, (.036, .096, .008), .015, 'g')); bay and plate(k, [(L * .62, -.02), (L * .7, -.1), (L * .92, -.125), (L * 1.04, -.03), (L * .95, .0)], .016, STA)
def kettenbuechse(k, p, L=.5):
    """Kettenschütze: drei Läufe übereinander, Kurbelkasten und Patronenkette"""
    with k.at(p):
        plate(k, [(-.2, .004), (-.06, .024), (.12, .02), (.12, -.03), (-.05, -.034), (-.195, -.075)], .042, 0x5a3a24); kiste(k, GLD, (0, -.036, .05), (.066, .09, .12), ohne=())
        for x, y in ((0, .048), (.02, .014), (-.02, .014)): stange(k, EIS2, (x, y, .16), (x, y, L), .0165, 5, ende=True)
        kiste(k, EIS, (0, -.008, L * .82), (.07, .08, .03), ohne=()); kiste(k, T, (0, -.004, .22), (.072, .076, .05), m='t', ohne=()); [kiste(k, GLD if i % 2 else BRONZE_, (-.04 - .012 * i, -.05 - .032 * i, .1), (.018, .03, .05), (0, 0, -.35), ohne=()) for i in range(4)]
BRONZE_ = 0x9a6a34
def zeichen53(k, s=1., c=GLD, m=None):
    """Zeichen des Volkes: Hammer vor dem Berg, Blick +z"""
    A = lambda P, c, z=.004, m=m: k.add([(x * s, y * s, z) for x, y in P], [tuple(range(len(P)))], c, m or mt(c), jit=0)
    A([(-.12, -.075), (.12, -.075), (.045, .055), (.02, .03), (-.012, .1), (-.06, .02)], c); A([(-.014, -.075), (.014, -.075), (.014, .0), (-.014, .0)], EIS2, .008); A([(-.045, -.002), (.045, -.002), (.045, .04), (-.045, .04)], EIS2, .008)
def banner53(k, H):
    """Feldzeichen: Eisenstange mit Amboss, daran ein eckiges Banner an Ketten"""
    x, y, z = mast_(k, H, 1.06, c=EIS2, r=.02, knauf=None); k.rod(EIS, (x - .2, y - .07, z + .012), (x + .2, y - .07, z + .012), .015, 5); kiste(k, GLD, (x, y - .02, z), (.13, .045, .055), ohne=()); kiste(k, GLD, (x, y - .055, z), (.06, .04, .04)); [perle(k, GLD, (x + q * .205, y - .07, z + .012), .024) for q in (1, -1)]
    tuch(k, x, y - .085, z, .36, .46, 'zungen', T, lambda k: zeichen53(k, 1.15), GLD)
def runenstab(k, H):
    """Heilstab: gespaltener Runenstein fasst das Licht"""
    x, y, z = stab_(k, H, .6, c=0x6a4a30, r=.018); [kiste(k, GRAN, (x + q * .045, y - .02, z), (.036, .13, .05), (0, 0, -q * .16), ohne=()) for q in (1, -1)]; kiste(k, GLD, (x, y - .045, z), (.1, .035, .06), ohne=()); licht(k, (x, y + .055, z), .042); zw(k, [(x, y - .05, z + .03), (x + .05, y - .1, z + .035), (x + .04, y - .19, z + .04), (x, y - .1, z + .032)], T)
def krug(k, H): lat(k, [(.034, -.05), (.045, .0), (.042, .03)], [0x8a5f3c, GLD], 7, (H[0], H[1] + .01, H[2] + .02), cap=0xe8d9a4)
def horn53(k, H): schlauch(k, [WEI, WEI, GLD], [(H[0] - .05, H[1] + .1, H[2] + .02), (H[0] + .0, H[1] + .03, H[2] + .06), (H[0] + .02, H[1] - .02, H[2] + .15), (H[0] + .02, H[1] + .0, H[2] + .21)], [.013, .028, .045, .058], 5, ende=True)
def ladung(k, H, r=1.):
    """Eisenkugel mit Runenband und Lunte"""
    x, y, z = H; p = (x, y - .025, z + .05); k.ball(EIS2, p, .062 * r, 1, 0, (0, 0, 0)); lat(k, [(.065 * r, -.013), (.065 * r, .013)], GLD, 8, p, cap=False); a = (p[0], p[1] + .058 * r, p[2]); b = (p[0] + .02, p[1] + .1 * r, p[2] + .02); k.rod(ROPE, a, b, .009, 3); perle(k, 0xffb04a, b, .02, 'g')
def koecher53(k, n=4): rohr(k, LED, (.06, .2, -.15), .042, .22, 6, 1.15, (-.06, 0, -.35), oben=True); rohr(k, T, (.115, .345, -.163), .053, .04, 6, 1.02, (-.06, 0, -.35), m='t'); [kiste(k, WEI if i % 2 else KAS, (.128 + i * .022, .43 + (i % 2) * .014, -.17 + (i % 2) * .022), (.015, .055, .015), (0, 0, -.35)) for i in range(n)]
# ====================================================================== Reittiere: Teile leg0–leg3, Sitzhöhe wie beim Pferd
def bein4(k, i, x, z, c, unten, r=.062, huf=0x2a221d, zott=None):
    with k.part(f'leg{i}', (x, .36, z)): stange(k, c, (0, .04, 0), (0, -.18, 0), r, 5, .66, anfang=True); stange(k, unten, (0, -.16, 0), (0, -.32, 0), r * .62, 4, .95); rohr(k, huf, (0, -.36, .008), r * .86, .055, 4, .8, ph=PI / 4, oben=True); zott and stange(k, zott, (0, -.13, 0), (0, -.21, 0), r * .9, 4, .5)
def horn_w(k, s, c=0xc2a878, R0=.108, r=.036):
    """Schneckenhorn des Widders"""
    P = []; n = 6
    for i in range(n + 1): t = i / n; a = 1.35 + t * 5.6; R_ = R0 * (1 - .5 * t); P.append((s * (.05 + .1 * t ** .8), .69 + math.sin(a) * R_, .345 + math.cos(a) * R_))
    schlauch(k, [c if i % 2 else tint(c, .78) for i in range(n)], P, [r * (1 - .9 * (i / n) ** 1.6) for i in range(n + 1)], 4, anfang=True)
def widder(k, c=WOL, kopf=0x57493f, horn=0xc2a878, zeug=LED2_, decke_=T, saum=GLD, blech=None, leicht=False):
    """Bergwidder: dichtes Fell, Ramsnase, große gedrehte Hörner"""
    for i, (x, z) in enumerate(((.082, .185), (-.082, .185), (.082, -.2), (-.082, -.2))): bein4(k, i, x, z, c, kopf, .062, 0x2a221d, c)
    k.st.append(k.st[-1]); j = k.jit; k.jit = .1; loft(k, c, [(0, .49, -.37, .06, .07), (0, .47, -.29, .135, .115), (0, .45, -.06, .15, .13), (0, .465, .16, .145, .135), (0, .51, .27, .095, .1)], 8); stange(k, c, (0, .5, .2), (0, .66, .36), .115, 6, .72, ende=True); k.ball(c, (0, .755, .335), (.062, .042, .06), 0, .1); k.jit = j; k.st.pop()
    loft(k, kopf, [(0, .7, .3, .06, .06), (0, .705, .4, .066, .07), (0, .665, .5, .05, .058), (0, .635, .56, .034, .036)], 6); perle(k, c, (0, .49, -.385), .05)
    for s in (1, -1): horn_w(k, s, horn); fl(k, [(s * .066, .705, .415), (s * .062, .705, .445), (s * .062, .728, .44), (s * .064, .728, .418)][::-s], 0xe8b84a, jit=0); fl(k, [(s * .0675, .708, .426), (s * .0645, .708, .436), (s * .0645, .725, .434), (s * .066, .725, .427)][::-s], 0x1c1512, jit=0)
    if decke_ is not None: decke(k, [(-.25, .152, .596), (-.03, .156, .596), (.13, .152, .606)], .31, decke_, saum, None)
    zuegel(k, (.052, .67, .49), zeug); leicht or brustgurt(k, zeug, .152, .3, .44); blech and stirnblech(k, blech, (0, .765, .4), (0, .69, .54), .04); return SY
def keiler(k, c=0x5a4336, borste=0x2a201b, zeug=LED2_, decke_=T, saum=GLD, panzer_=None, lang=False, ruessel=0xb0806e):
    """Reitkeiler: hoher Buckel, Borstenkamm, Keilkopf mit Hauern"""
    for i, (x, z) in enumerate(((.09, .19), (-.09, .19), (.09, -.21), (-.09, -.21))): bein4(k, i, x, z, c, tint(c, .7), .07, 0x211a17)
    loft(k, c, [(0, .43, -.37, .055, .07), (0, .43, -.3, .13, .13), (0, .43, -.08, .152, .148), (0, .45, .14, .16, .168), (0, .455, .28, .125, .145), (0, .43, .4, .1, .115)], 8)
    loft(k, tint(c, .9), [(0, .43, .36, .105, .118), (0, .41, .47, .078, .09), (0, .375, .57, .05, .056), (0, .36, .635, .05, .05)], 7); k.add([(math.cos(i / 7 * TAU) * .05, .36 + math.sin(i / 7 * TAU) * .05, .638) for i in range(7)], [tuple(range(7))], ruessel); [fl(k, [(s * .012, .35, .64), (s * .026, .35, .64), (s * .026, .372, .64), (s * .012, .372, .64)][::s], 0x3a2420, jit=0) for s in (1, -1)]
    for s in (1, -1):
        schlauch(k, 0xefe6d0, [(s * .04, .34, .56), (s * .085, .348, .595), (s * .098, .405, .61), (s * .086, .45, .59)], [.018, .019, .014, 0], 4); zw(k, [(s * .055, .515, .37), (s * .1, .47, .35), (s * .125, .585, .3)][::s], c); fl(k, [(s * .083, .43, .47), (s * .076, .432, .5), (s * .073, .455, .492), (s * .081, .457, .465)][::-s], 0xf0c050, jit=0); fl(k, [(s * .0815, .435, .478), (s * .078, .436, .492), (s * .0755, .451, .488), (s * .08, .452, .474)][::-s], 0x1c1512, jit=0)
    zw(k, [(0, .5, .46), (0, .575, .445), (0, .56, .41), (0, .66, .37), (0, .63, .33), (0, .71, .28), (0, .67, .24), (0, .7, .19), (0, .59, .15), (0, .55, .3)], borste); lang or zw(k, [(0, .55, -.27), (0, .63, -.3), (0, .57, -.33), (0, .59, -.38), (0, .48, -.37)], borste); schlauch(k, c, [(0, .45, -.36), (0, .46, -.43), (0, .38, -.45)], [.02, .016, 0], 4)
    if decke_ is not None:
        if lang: decke(k, [(-.388, .13, .585), (-.27, .15, .592), (-.06, .158, .598), (.15, .166, .622)], .22, decke_, saum, None); fl(k, [(.165, .22, -.3885), (-.165, .22, -.3885), (-.152, .47, -.3885), (-.0715, .585, -.3885), (.0715, .585, -.3885), (.152, .47, -.3885)], decke_)
        else: decke(k, [(-.25, .146, .592), (-.03, .155, .598), (.13, .163, .622)], .3, decke_, saum, None)
    zuegel(k, (.075, .4, .5), zeug); brustgurt(k, zeug, .168, .43, .4)
    if panzer_: stirnblech(k, panzer_, (0, .555, .385), (0, .435, .585), .052, True); brustplatte(k, panzer_)
    return SY
def zuegel(k, p, c):
    x, y, z = p
    for s in (1, -1): zw(k, [(s * x, y, z), (s * (x + .004), y - .024, z - .01), (s * .125, .555, .2), (s * .125, .58, .2)][::s], c)
def brustgurt(k, c, w, z, y=.42):
    P = [(-w - .008, y, .06), (-w * .8, y - .02, z - .06), (0, y - .035, z + .02), (w * .8, y - .02, z - .06), (w + .008, y, .06)]; [zw(k, [a, b, (b[0], b[1] + .035, b[2]), (a[0], a[1] + .035, a[2])], c) for a, b in zip(P, P[1:])]
def stirnblech(k, c, a, b, w, dorn=False):
    """Platte über Stirn und Nase mit goldener Mittelrippe und Rune"""
    (_, y0, z0), (_, y1, z1) = a, b; k.add([(-w, y0 - .02, z0), (0, y0 + .015, z0), (w, y0 - .02, z0), (-w * .7, y1 - .02, z1), (0, y1 + .014, z1), (w * .7, y1 - .02, z1)], [(0, 3, 4, 1), (1, 4, 5, 2)], c); dorn and c == GLD and stange(k, GLD, (0, (y0 + y1) / 2 + .01, (z0 + z1) / 2), (0, (y0 + y1) / 2 + .1, (z0 + z1) / 2 + .06), .022, 4, 0)
def brustplatte(k, c):
    P = [(-.172, .44), (-.1, .56), (.1, .56), (.172, .44), (.15, .3), (0, .24), (-.15, .3)]; Z = (.2, .3, .3, .2, .24, .33, .24); k.add([(x, y, z + .035) for (x, y), z in zip(P, Z)], [(0, 6, 5, 4, 3, 2, 1), (1, 2, 3, 4, 5, 6, 0)], c)
def panzerdecke(k, c=EIS):
    """Eisenplatten auf der Decke, zwei je Seite, mit Runen"""
    for s in (1, -1):
        for i, z in enumerate((-.2, .02)): P = [(s * .198, .3, z - .085), (s * .198, .3, z + .085), (s * .186, .455, z + .085), (s * .186, .455, z - .085)][::-s]; fl(k, P, c); k.st.append(k.st[-1] @ Matrix.Translation((s * .1965, .378, z)) @ Matrix.Rotation(s * PI / 2, 4, 'Y')); rune(k, i, .09); k.st.pop()
# ====================================================================== Figur
FELD = 'rumpf kopf ruecken'.split()
def F(rolle, rumpf, kopf, bein=None, ruecken=None, R=None, L=None, schild=None, tier=None, sitz=(STOF, LED2_), arm=T, faust=HT, zier=stulpe53(), w=1.24, bogen=None, fass=None):
    """rolle = Haltung (worker, scout, spear, sword, archer, xbow, healer, banner, gun, gren, keg, rider, drag). R(k, H) = Waffe, bei gun R(k, Griff)"""
    ritt = tier is not None
    def f(k):
        sy, sz = (tier(k), SZ_) if ritt else (0, 0); not ritt and (bein or beine)(k)
        with k.at((0, sy, sz)): rumpf(k); kopf(k); ruecken and ruecken(k); ritt and rbeine(k, *sitz)
        def ar(k, s, E=None, H=None): E = E or (s * .036, -.095, .012); H = H or (s * .014, -.13, .118); arm_s(k, s, arm, mt(arm), HT, True, faust, w, E, H); zier and zier(k, s, E, H); return H
        haengt = lambda k, s: ar(k, s, (s * .045, -.085, .006), (s * .03, -.17, .03)); sch = lambda k: (lambda H: schild and schild(k, (-.05, H[1] + .03, H[2]), -1.12) if ritt else schild and schild(k, (-.02, H[1], H[2] + .045), -.36))(ar(k, -1))
        G = (-.028, .035, .13)
        def gr(k): ar(k, 1, (.05, -.075, .02), (G[0], G[1] - .02, G[2] - .01)); R(k, G)
        def gl(k): ar(k, -1, (.015, -.06, .125), (.218, .012, .215 if ritt else .23))
        def br(k): H = ar(k, 1, (.055, -.075, -.01), (-.03, -.045, .1)); k.rod(0x9a7a50, (H[0] + .01, H[1], H[2] - .03), (H[0] - .215, H[1] + .012, H[2] + .25), .009, 3); k.cone(STA, (H[0] - .212, H[1] + .012, H[2] + .245), .02, .055, 4, (PI / 2, -.7, 0))
        def bl(k): H = ar(k, -1, (-.03, -.05, .08), (-.005, -.04, .2)); bow(k, H, **bogen)
        w1 = lambda k: R and R(k, ar(k, 1)); l1 = lambda k: (lambda H: L and L(k, H))(ar(k, -1))
        A, B = {'worker': (lambda k: haengt(k, 1), lambda k: haengt(k, -1)), 'gun': (gr, gl), 'archer': (br, bl), 'gren': (lambda k: R(k, haengt(k, 1)), lambda k: ar(k, -1, (-.045, -.095, .04), (.07, -.07, .15))), 'keg': (lambda k: ar(k, 1, (.045, -.1, .07), (.0, -.15, .2)), lambda k: ar(k, -1, (-.045, -.1, .07), (.0, -.15, .2)))}.get(rolle, (w1, sch if schild else l1))
        if fass:
            with k.at((0, .135, .245)): fass(k)
        with k.part('armR', (SX5, SHO + sy, sz)): A(k)
        with k.part('armL', (-SX5, SHO + sy, sz)): B(k)
    return U(f)
def faesschen(k, r=1., lunte=True):
    """Pulverfass mit Eisenreifen und Spielerfarbe"""
    lat(k, [(.092 * r, 0), (.122 * r, .06), (.124 * r, .14), (.094 * r, .21)], [0x7a5232, T, 0x7a5232], 9, cap=LED2_); [lat(k, [(q, y), (q, y + .022)], EIS2, 9, cap=False) for q, y in ((.112 * r, .026), (.118 * r, .158))]; lunte and funke(k, [(0, .2, -.02), (.05, .25, .01), (.07, .235, .045), (.12, .25, .07)])
bn = lambda c=STOF, b=LED2_, s=None, e=None: lambda k: beine(k, c, b, s, e)
KNIE = lambda k, c=LED: (fl(k, [(-.075, .06, .152), (.075, .06, .152), (.066, .23, .131), (-.066, .23, .131)], c), fl(k, [(-.066, .23, .1), (.066, .23, .1), (.075, .06, .1), (-.075, .06, .1)], tint(c, .7)))
BOG = dict(L=.25, c=0x5a3c26, rec=True, tip=GLD)
V = {
    'worker': F('worker', lambda k: (leib(k, T, STOF), KNIE(k)), lambda k: (gesicht(k, HT, KUP, False), grubenhelm(k, LED, GLD), bart53(k, KUP, 'breit')), bn(STOF, LED2_), lambda k: tasche_(k), arm=T, zier=stulpe53(LED)),
    'worker_1': F('worker', lambda k: (leib(k, T, T, ring=WEI), KNIE(k, WEI)), lambda k: (gesicht(k, HT3, BLO, False, frau=True), haube(k, T, BLO), zoepfe(k, BLO)), bn(STOF2, LED), lambda k: tasche_(k, 1), arm=WEI, faust=HT3, zier=stulpe53(LED)),
    'scout': F('scout', lambda k: leib(k, T, LED), lambda k: (gesicht(k, HT, ROS, False), kapuze(k, T, None), bart53(k, ROS, 'spitz')), None, None, horn53, zier=None, tier=lambda k: widder(k, 0xb9a88e, 0x4a3a30, saum=None, leicht=True), sitz=(STOF, LED2_)),
    'spear': F('spear', lambda k: kette(k, EIS, rock=T, ring=GLD), lambda k: (gesicht(k, HT, BRN, False), helm(k, EIS, GLD, kamm=None), bart53(k, BRN, 'zopf')), bn(STOF, LED2_), None, lambda k, H: spiess(k, H), schild=lambda k, p, r: eisenschild(k, p, r, .12, .16)),
    'spear_1': F('spear', lambda k: (leib(k, EIS2, T, ring=GLD), harnisch(k, EIS), schultern(k, EIS)), lambda k: (gesicht(k, HT, GRA_, False), helm(k, STA, GLD, kamm=T, spitz=True), bart53(k, GRA_, 'zwei')), bn(EIS2, EIS2, GLD, EIS), lambda k: umhang(k, T, .3), lambda k, H: spiess(k, H, 1.0, -.26, 'axt', T), schild=lambda k, p, r: eisenschild(k, p, r, .135, .195, runen_=2, balken=False), zier=stulpe53(EIS)),
    'sword': F('sword', lambda k: (leib(k, T, LED, ring=FEL), riemen_(k, LED2_), riemen_(k, LED2_, -1)), lambda k: (gesicht(k, HT, ROS, False), schopf(k, ROS, T), bart53(k, ROS, 'drei')), bn(STOF, LED2_, FEL), None, lambda k, H: zweihand(k, H, STA, .32, 1.05, runen_=False), schild=lambda k, p, r: eisenschild(k, p, r, .115, .135, rand=0x6a4a30), arm=HT, zier=stulpe53(LED2_, GLD)),
    'sword_1': F('sword', lambda k: (kette(k, EIS, rock=T, ring=GLD), schultern(k, STA)), lambda k: (gesicht(k, HT2, SCH, False), helm(k, STA, GLD, kamm=T, runen_=True), bart53(k, SCH, 'zopf')), bn(EIS2, EIS2, GLD, STA), lambda k: umhang(k, T, .28, .14), lambda k, H: zweihand(k, H, STA, .36, 1.12, doppel=True), schild=lambda k, p, r: eisenschild(k, p, r, .135, .17), zier=stulpe53(EIS, GLD)),
    'archer': F('archer', lambda k: (leib(k, T, STOF), riemen_(k, LED)), lambda k: (gesicht(k, HT, BLO, False), kapuze(k, STOF, T), bart53(k, BLO, 'zwei')), bn(STOF2, LED), koecher53, bogen=BOG, arm=STOF, zier=stulpe53(LED2_)),
    'archer_1': F('archer', lambda k: (kette(k, EIS, rock=T), riemen_(k, LED)), lambda k: (gesicht(k, HT3, KAS, False, frau=True), helm(k, EIS, GLD, nase=False, kamm=T, wange=False), zoepfe(k, KAS)), bn(STOF, LED2_, FEL), koecher53, bogen=dict(L=.29, c=0x4a3326, rec=True, tip=GLD), faust=HT3, zier=stulpe53(LED2_, GLD)),
    'xbow': F('xbow', lambda k: kette(k, EIS2, rock=T), lambda k: (gesicht(k, HT, SCH, False), kesselhut(k, EIS, T), bart53(k, SCH, 'gabel')), bn(STOF, LED2_), None, armbrust53),
    'rider': F('rider', lambda k: (leib(k, T, LED), fellkragen(k)), lambda k: (gesicht(k, HT, KUP, False), helm(k, EIS, GLD), bart53(k, KUP, 'zwei')), None, None, lambda k, H: spiess(k, H, .95, -.32), schild=lambda k, p, r: eisenschild(k, p, r, .105, .135), tier=widder),
    'rider_1': F('rider', lambda k: (kette(k, EIS, rock=T), schultern(k, EIS)), lambda k: (gesicht(k, HT, WEI, False), helm(k, STA, GLD, kamm=T), bart53(k, WEI, 'zopf')), None, lambda k: umhang(k, T, .26, .14), lambda k, H: spiess(k, H, 1.1, -.36, 'axt', T), schild=lambda k, p, r: eisenschild(k, p, r, .115, .15), tier=lambda k: widder(k, 0x6e6660, 0x2e2826, 0xd8c294, saum=EIS, blech=STA), sitz=(EIS2, LED2_), zier=stulpe53(EIS)),
    'knight': F('rider', lambda k: (leib(k, EIS2, T), harnisch(k, STA, runen_=False), schultern(k, T, GLD)), lambda k: (gesicht(k, HT, BRN, False), helm(k, STA, GLD, kamm=T, spitz=True), bart53(k, BRN, 'gabel')), None, None, lambda k, H: hammer53(k, H, .42, 1.1), schild=lambda k, p, r: eisenschild(k, p, r, .115, .15), tier=lambda k: keiler(k, panzer_=EIS, lang=True), sitz=(EIS2, EIS), zier=stulpe53(STA), faust=EIS2),
    'healer': F('healer', lambda k: (leib(k, T, WEI, gurt=GLD, schn=None, saum=.062, ring=T)), lambda k: (gesicht(k, HT3, GRA_, True, frau=True), krone(k), zoepfe(k, GRA_, l=.17, r=.04, n=4)), bn(STOF, LED), None, runenstab, krug, arm=WEI, faust=HT3, zier=None),
    'banner': F('banner', lambda k: (kette(k, STA, rock=T, ring=GLD), fellkragen(k)), lambda k: (gesicht(k, HT, BLO, False), helm(k, GLD, EIS2, nase=False), bart53(k, BLO, 'zopf')), bn(EIS2, LED2_), None, banner53, zier=stulpe53(GLD)),
    'gunner': F('gun', lambda k: (leib(k, T, LED2_), KNIE(k)), lambda k: (gesicht(k, HT2, ROS, False), lederkappe(k, LED), bart53(k, ROS, 'zwei')), bn(STOF, LED2_), lambda k: rucksack(k, LED, None), lambda k, p: buechse(k, p, .46, .032, 1.35, lunte=True, metal=EIS)),
    'musk': F('gun', lambda k: (leib(k, T, T, ring=GLD), harnisch(k, EIS, .985, None, False), riemen_(k, WEI, 1, 1.13)), lambda k: (gesicht(k, HT, BRN, False), kesselhut(k, EIS2, T), bart53(k, BRN, 'zopf')), bn(STOF2, LED2_, LED), lambda k: (pulverhorn(k), tasche_(k)), lambda k, p: buechse(k, p, .68, .0205, 1.3, lunte=True), zier=stulpe53(LED)),
    'skirm': F('gun', lambda k: (leib(k, T, STOF)), lambda k: (gesicht(k, HT, GRA_, False), grubenhelm(k, EIS2, T, True), bart53(k, GRA_, 'spitz')), bn(STOF, LED), lambda k: umhang(k, STOF, .24, .13, T), lambda k, p: buechse(k, p, .8, .015, 1.2), arm=STOF, zier=stulpe53(LED2_)),
    'gren': F('gren', lambda k: (leib(k, T, LED2_), KNIE(k, LED2_), riemen_(k, LED), [ladung(k, (x, .245, .055), .6) for x in (-.14,)]), lambda k: (gesicht(k, HT2, SCH, False), lederkappe(k, LED2_, 0xff9a3a, band=T), bart53(k, SCH, 'gabel')), bn(STOF, LED2_, LED), None, lambda k, H: ladung(k, H, 1.15), arm=HT2, faust=LED2_, zier=stulpe53(LED2_)),
    'drag': F('gun', lambda k: (leib(k, T, LED), riemen_(k, WEI)), lambda k: (gesicht(k, HT, KUP, False), lederkappe(k, EIS2, RUN, band=T), bart53(k, KUP, 'gabel')), None, lambda k: umhang(k, STOF2, .24, .13, None), lambda k, p: buechse(k, p, .42, .026, 1.7), tier=lambda k: keiler(k, 0x7a5a40, 0x33251d)),
    'keg': F('keg', lambda k: (leib(k, T, LED), KNIE(k, LED2_)), lambda k: (gesicht(k, HT2, KAS, False), schopf(k, KAS, T), bart53(k, KAS, 'kurz')), bn(STOF, LED2_), lambda k: rucksack(k, LED2_, None), fass=faesschen, arm=HT2, faust=LED2_, zier=stulpe53(LED2_, GLD)),
}
def eisenwaechter(k):
    """Eigene Einheit: von Kopf bis Fuß in Eisen, dahinter kaum zu sehen: Schild fast so breit und hoch wie er selbst"""
    F('sword', lambda k: (leib(k, EIS2, EIS2, saum=.09, ring=GLD), harnisch(k, EIS, 1.03), schultern(k, STA, GLD, 1.05), bahn(k, T, .06, .06, .2, .135)), lambda k: (visierhelm(k), bart53(k, ROS, 'zwei')), bn(EIS2, EIS2, GLD, STA), lambda k: umhang(k, T, .33, .16),
      lambda k, H: zweihand(k, H, STA, .24, 1.12, .55), schild=lambda k, p, r: eisenschild(k, (p[0] + .045, -.085, p[2] + .015), -.16, .205, .29, T, STA, GLD, True, 3), arm=EIS, faust=EIS2, zier=stulpe53(STA, GLD), w=1.3)(k)
garde53 = lambda k: (gesicht(k, HT, WEI, False), helm(k, GLD, STA, kamm=T, spitz=True), bart53(k, WEI, 'zwei', STA))
SPAET = {
    'guard': F('gun', lambda k: (leib(k, T, T, gurt=WEI, ring=GLD), harnisch(k, STA, .985), schultern(k, T, GLD)), garde53, bn(EIS2, LED2_, GLD), lambda k: umhang(k, T, .24, .13, GLD), lambda k, p: buechse(k, p, .62, .021, 1.3, bay=True), zier=stulpe53(GLD)),
    'rep': F('gun', lambda k: (leib(k, T, STOF2, ring=T), [kiste(k, GLD if i % 2 else BRONZE_, (.09 - .05 * i, .39 - .036 * i, .1 + .012 * min(i, 4 - i)), (.026, .044, .022), (0, 0, -.8), ohne=(0, 3)) for i in range(5)]), lambda k: (gesicht(k, HT, BRN, False), lederkappe(k, STOF2, 0x9fd0d8, band=T), bart53(k, BRN, 'kurz')), bn(STOF2, LED2_), lambda k: rucksack(k, EIS2, T), kettenbuechse, zier=stulpe53(LED)),
    'cuir': F('rider', lambda k: (leib(k, EIS2, T), harnisch(k, EIS), schultern(k, GLD, EIS2)), lambda k: (visierhelm(k, EIS, GLD, T), bart53(k, GRA_, 'zopf')), None, lambda k: umhang(k, T, .28, .15), lambda k, H: zweihand(k, H, STA, .42, 1.2, doppel=True), tier=lambda k: (keiler(k, 0x3a302c, 0x191412, panzer_=STA, lang=True, saum=GLD), panzerdecke(k))[0], sitz=(EIS2, STA, GLD), arm=EIS, faust=EIS2, zier=stulpe53(STA)),
}
ALL = {f"u_{r.replace('_1', '')}_f53{'_1' if r.endswith('_1') else ''}": f for r, f in V.items()} | {'u_f53': eisenwaechter} | {f'u_{r}_f53': f for r, f in SPAET.items()}
