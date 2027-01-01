# Neuer Bildstil: Truppen der Römer (Volk 8), gebaut mit den Werkzeugen aus stil.py (Körper, Köpfe, Arme, Pferde).
#   Blender -b --factory-startup --python bannermark/blender/stilrom.py      danach: node bannermark/tools/pack.mjs st8 sh8
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stil import *
import stil as S
q = S.q
BRONZE, BRONZE2, ROT, WEISS, EISEN = 0xc9962f, 0x94692a, 0xa8322d, 0xf0e6cc, 0x8f99a4
# ---------- Rüstung ----------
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
    rohr(k, c, [(0, y, z, a * 1.07, b * 1.1) for y, a, b, z in S.RUMPF[:-1]] + [(0, .516, -.004, .075, .064)], 24, 3, 'v', (.72, 1.16)); rohr(k, GOLD, [(0, .265, 0, .099, .087), (0, .272, 0, .104, .092), (0, .284, 0, .103, .09)], 24, 1)
    for s in (1, -1): kugel(k, tint(c, 1.08), (s * .047, .437, .073), (.049, .04, .03), 14); q(1, 0) and [kugel(k, tint(c, 1.02), (s * .024, .382 - i * .034, .0845 - i * .004), (.023, .017, .013), 10) for i in range(2)]
    dreh(k, GOLD, [(.024, 0), (.024, .008), (.012, .014), (0, .015)], 14, p=(0, .468, .088), r=(PI / 2 - .3, 0, 0))
def streifen(k, c=LED, spitze=GOLD, n=15, y=.226, l=.05, w=1.):
    """Lederstreifen mit Beschlag über dem Rock"""
    n = q(n, 9)
    for i in range(n):
        a = i / n * TAU; sx, cz = math.sin(a), math.cos(a); p = (sx * .121 * w, y, cz * .105 * w + .002); b = .0215 * 15 / n; platte(k, c if i % 2 else tint(c, .86), [(-b, -l), (b, -l), (b * .86, l), (-b * .86, l)], .011, p, (-.24, a, 0)); q(1, 0) and platte(k, spitze, [(-b * .8, -.011), (b * .8, -.011), (b * .8, .011), (-b * .8, .011)], .009, (sx * .134 * w, y - l + .012, cz * .118 * w + .002), (-.24, a, 0))
def halstuch(k, c=ROT): rohr(k, c, [(0, .494, .002, .093, .078), (0, .508, .002, .098, .084), (0, .528, .002, .083, .074), (0, .545, 0, .062, .056)], 22, 2, mt(c), (.72, 1.1), fold=lambda t, h: 1 + .045 * math.cos(h * 7 + t * 3)); q(1, 0) and kugel(k, c, (.012, .497, .088), (.02, .017, .014), 10, mt(c))
def waffenrock(k, c=T, saum=WEISS, kragen=None): rumpf(k, c, kragen=kragen, offen=False, saum=saum, guertel=None)
def guertel(k, c=LED2): rohr(k, c, [(0, .258, 0, .104, .091), (0, .263, 0, .11, .097), (0, .289, 0, .11, .097), (0, .294, 0, .104, .091)], 22, 1, 'v', (.9, 1.1)); [platte(k, GOLD, [(-.014, -.012), (.014, -.012), (.014, .012), (-.014, .012)], .01, (math.sin(a) * .108, .276, math.cos(a) * .096), (0, a, 0)) for a in (q((-1.0, -.5, 0, .5, 1.0), (0,)))]
def sandalen(k, haut=HAUT, schiene=None, hose=None):
    """Nackte Beine in Riemensandalen, auf Wunsch kurze Hose oder Beinschiene"""
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * HX, HIP, 0)), k.at((0, 0, 0), 0, (.94, (HIP + UP) / HIP, 1)):
            x = s * .004; rohr(k, haut, [(0, .02, 0, .05, .054), (s * .003, -.05, .006, .05, .052), (x, -.1, .008, .041, .043), (x, -.125, .008, .039, .042), (x, -.165, -.004, .041, .044), (x, -.21, -.002, .031, .034), (x, -.245, .0, .031, .036)], 14, 2, 'v', (.82, 1.03)); hose and rohr(k, hose, [(0, .02, 0, .054, .058), (s * .003, -.06, .006, .055, .057), (x, -.11, .007, .05, .052), (x, -.115, .007, .042, .044)], 14, 2, 'v', (.75, 1.))
            rohr(k, tint(haut, .96), [(x, -.24, -.045, .018, .016), (x, -.236, -.03, .032, .027), (s * .006, -.236, .005, .036, .031), (s * .009, -.245, .05, .04, .022), (s * .011, -.25, .084, .034, .015), (s * .011, -.253, .098, .014, .008)], 12, 2, up=(0, 1, 0)); platte(k, LED2, [(-.04, -.052), (.042, -.052), (.052, .05), (.038, .1), (-.024, .1), (-.038, .05)], .016, (s * .006, -.262, 0), (PI / 2, 0, 0))
            for z, a, b in ((-.022, .036, .031), (.018, .039, .031), (.052, .042, .0235)): rohr(k, LED, [(s * .007, -.241 if z < .04 else -.246, z - .009, a, b), (s * .008, -.241 if z < .04 else -.246, z + .009, a + .001, b - .001)], 12, 1, up=(0, 1, 0))
            if schiene: rohr(k, schiene, [(x, -.235, .004, .036, .042), (x, -.23, .004, .04, .046), (x, -.165, .0, .0475, .051), (x, -.12, .008, .046, .05), (x, -.108, .008, .041, .045)], 14, 2, 'v', (.8, 1.15)); kugel(k, tint(schiene, 1.12), (x, -.105, .042), (.03, .03, .02), 12)
            else: [rohr(k, LED, [(x, y - .006, .0, r, r + .004), (x, y + .006, .0, r, r + .004)], 12, 1) for y, r in q(((-.222, .0345), (-.198, .0375), (-.174, .0435)), ((-.2, .0385),))]
# ---------- Helme (im Kopfmaß, leicht im Nacken) ----------
def im_kopf(k): return k.at((0, .525, 0), 0, 1.1, -.34)
def buerste(k, c=T, quer=False, y=.118, r=.137, hoch=.042, a0=1.02, a1=-1.55):
    """Helmbusch: dichte Bürste auf einer Messingschiene, längs oder quer"""
    if quer: a0, a1 = 1.45, -1.45
    with k.at((0, y, -.006), PI / 2 if quer else 0):
        W = lambda n, R, e: [(0, math.cos(a) * R, math.sin(a) * R * 1.02, *e(i / n)) for i, a in enumerate([a0 + (a1 - a0) * i / n for i in range(n + 1)])]
        rohr(k, GOLD, W(8, r - hoch * .96, lambda t: (.007, .014)), 8, 2, up=(1, 0, 0)); rohr(k, c, W(8, r, lambda t: (hoch * (.72 + .28 * math.sin(PI * min(1, t * 1.15 + .12))), .024)), 10, q(4, 1), mt(c), (1.02, .82), up=(1, 0, 0), fold=lambda t, h: 1 + .05 * math.cos(t * 95) * max(0, abs(math.cos(h))))
def galea(k, c=STAHL, z=GOLD, busch=None, quer=False, federn=False):
    """Legionshelm: Kalotte bis in den Nacken, Stirnbügel, Wangenklappen, breiter Nackenschirm"""
    with im_kopf(k):
        tief = lambda h, R, y: (R, y - .062 * max(0, -math.cos(h)) ** 1.6 * max(0, 1 - (y - .1) / .05)); dreh(k, [tint(c, .8), tint(c, 1.15), c, c, c, c, c], [(.083, .104), (.0885, .106), (.0895, .114), (.0885, .13), (.079, .158), (.056, .181), (.026, .192), (0, .194)], 28, g=(.8, 1.18), s=(1, 1, 1.03), defo=tief)
        rohr(k, z, [(-.088, .104, .012, .006, .009), (-.07, .118, .06, .007, .012), (-.036, .126, .09, .007, .0135), (0, .129, .098, .007, .0145), (.036, .126, .09, .007, .0135), (.07, .118, .06, .007, .012), (.088, .104, .012, .006, .009)], 8, 3, up=(0, 1, 0))
        n = q(14, 7); V = []                                                                                                # Nackenschirm
        for R, y in ((.085, .052), (.108, .036), (.128, .026), (.128, .02), (.084, .044)): V += [(math.sin(a) * R, y + .012 * math.cos(a * 2) * (R > .1), math.cos(a) * R) for a in [PI * .6 + PI * .8 * i / n for i in range(n + 1)]]
        F = [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(4) for i in range(n)]; C = [rgb(tint(c, (1.0, 1.15, 1.2, .55)[j])) for j in range(4) for i in range(n)]; faces(k, V, F, C); faces(k, V, [f[::-1] for f in F], C)
        for s in (1, -1): platte(k, tint(c, 1.06), [(-.027, .047), (.022, .047), (.026, .0), (.013, -.044), (-.01, -.05), (-.026, -.012)][::1], .012, (s * .0755, .05, .024), (.0, s * 1.18, s * .0), wolb=.005); kugel(k, z, (s * .091, .098, .006), (.006, .012, .012), 8)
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
def maske(k):
    """Gesichtsmaske des Kataphrakten: ruhiges Gesicht aus vergoldeter Bronze"""
    with im_kopf(k): rohr(k, GOLD, [(0, .004, .03, .036, .038), (0, .03, .026, .062, .062), (0, .07, .022, .073, .071), (0, .112, .014, .077, .077)], 18, 2, 'v', (.8, 1.1)); rohr(k, tint(GOLD, 1.15), [(0, .1, .089, .006, .006), (0, .075, .1, .01, .009), (0, .066, .092, .009, .006)], 8, 2); [platte(k, 0x1a100a, [(-.0135, 0), (0, -.006), (.0135, 0), (0, .006)], .008, (s * .029, .094, .0905), (0, s * .32, 0)) for s in (1, -1)]; platte(k, 0x1a100a, [(-.016, 0), (0, -.005), (.016, 0), (0, .004)], .008, (0, .046, .0925))
# ---------- Waffen und Schilde ----------
def scutum(k, p, w=.95, h=.235, ry=-.3, rx=0., R=.178, oval=False):
    """Großer gewölbter Schild: Spielerfarbe, Messingrand, Buckel, Adlerschwingen und Blitze"""
    nu, nv = q(12, 6), q(6, 2); kante = lambda u, v: (1 - .3 * abs(v) ** 2.6) if oval else 1 - .05 * abs(v) ** 6
    def P(u, v, o=0.): a = u * w * kante(u, v); return (math.sin(a) * (R + o), v * h * (1 - (.05 if not oval else .1) * abs(u) ** 4), math.cos(a) * (R + o) - R)
    with k.at(p, ry, 1, rx):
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
        with k.at((0, 0, 0), PI / 2): platte(k, STAHL, [(0, L + .07), (-.022, L + .015), (-.019, L * .6), (-.023, .055), (.023, .055), (.019, L * .6), (.022, L + .015)], .013, wolb=.004, c2=0xf2f5f8); platte(k, c, [(-.036, .038), (.036, .038), (.036, .058), (-.036, .058)], .03)
        rohr(k, HOLZ2, [(0, -.045, 0, .013, .013), (0, 0, 0, .0155, .0155), (0, .04, 0, .013, .013)], 9, 2); kugel(k, c, (0, -.058, 0), .021, 10)
def hasta(k, H, L=1.06, tief=.3):
    b = schaft(k, H, L, tief, HOLZ, .0135)
    with k.at(tuple(b), 0, 1, .1): dreh(k, GOLD, [(.014, -.05), (.02, -.045), (.017, .01), (.01, .03)], 10); platte(k, STAHL, [(0, .2), (-.02, .11), (-.03, .05), (-.016, .012), (.016, .012), (.03, .05), (.02, .11)], .015, wolb=.005, c2=0xf2f5f8); dreh(k, T, [(.016, -.12), (.0215, -.115), (.0215, -.07), (.016, -.065)], 10, 't')
def schulterband(k, s, c=STAHL, rand=GOLD):
    """Drei überlappende Schienen über der Schulter"""
    with k.at((s * .006, .012, 0), 0, 1, 0, -s * .46):
        for P, cc in ((((.072, -.044), (.079, -.04), (.079, -.018), (.07, -.01)), tint(c, .92)), (((.072, -.02), (.0785, -.015), (.075, .006), (.064, .014)), tint(c, 1.02)), (((.066, .006), (.072, .011), (.06, .034), (.034, .05), (0, .056)), tint(c, 1.1))): dreh(k, cc, P, 18, s=(1, 1, 1.07), g=(.85, 1.15))
        q(1, 0) and [kugel(k, rand, (math.sin(a) * .078, -.029, math.cos(a) * .083), .0055, 6) for a in [i / 8 * TAU for i in range(8)]]
def rom_arme(k, waffe, schild, sch=None, sitz=0., z=0., w=1., **kw):
    """Kurzer Ärmel in Spielerfarbe, nackter Unterarm, Lederband"""
    with k.part('armR', (SX * w, SHO + sitz, z)): waffe(k, arm(k, 1, ER, HR, **kw)); sch and sch(k, 1)
    with k.part('armL', (-SX * w, SHO + sitz, z)): schild(k, arm(k, -1, EL, HL if not sitz else (-.05, -.16, .11), **kw)); sch and sch(k, -1)
# ---------- Truppen ----------
def legionaer(k):
    waffenrock(k); schienen(k); streifen(k); guertel(k); halstuch(k); kopf(k, HAUT, None, None, haare=False); galea(k, STAHL, GOLD, T); sandalen(k)
    rom_arme(k, lambda k, H: gladius(k, H), lambda k, H: scutum(k, (-.045, H[1] - .01, H[2] + .06)), lambda k, s: schulterband(k, s), w=1.03)
def princeps(k, stufe=0):
    """Bronzepanzer, Querbusch, Mantel"""
    waffenrock(k, saum=GOLD); muskel(k, GOLD if stufe else BRONZE); streifen(k, WEISS, GOLD); guertel(k, ROT); halstuch(k, WEISS); kopf(k, HAUT2, None, None, haare=False); galea(k, GOLD if stufe else STAHL, BRONZE2 if stufe else GOLD, T, True); umhang(k, T, .36, kragen=False, w=.11, off=.02); sandalen(k, HAUT2, GOLD if stufe else BRONZE)
    rom_arme(k, lambda k, H: gladius(k, H, .31), lambda k, H: scutum(k, (-.045, H[1] - .005, H[2] + .055), .86, .205, -.34), lambda k, s: schulter(k, s, GOLD if stufe else BRONZE, WEISS), w=1.03, haut=HAUT2)
def triarier(k):
    """Veteran mit Kettenhemd, Ovalschild und langer Stoßlanze"""
    waffenrock(k, saum=WEISS); fold = lambda t, h: 1 + (1 - t) * .05 * math.cos(h * 12); rohr(k, KETTE, [(0, .205, .003, .124, .108), (0, .235, .002, .112, .097), (0, .27, 0, .101, .087)], 30, 2, 'v', (.6, .95), fold=fold); rohr(k, KETTE, [(0, y, z, a * 1.06, b * 1.08) for y, a, b, z in S.RUMPF[:-1]] + [(0, .518, -.004, .07, .06)], 24, 3, 'v', (.72, 1.12)); guertel(k); riemen(k, -1); halstuch(k, T); [dreh(k, GOLD, [(.021, 0), (.021, .007), (.01, .012), (0, .013)], 12, p=(x, y, rad(y)[1] * 1.08 + .002), r=(PI / 2 - .1, x * 4, 0)) for x, y in ((-.045, .43), (.045, .43), (.045, .375))]
    kopf(k, HAUT2, None, 'voll', haare=False); galea(k, BRONZE, GOLD, None, federn=True); sandalen(k, HAUT2, BRONZE); rom_arme(k, lambda k, H: hasta(k, H), lambda k, H: scutum(k, (-.045, H[1] - .005, H[2] + .055), .92, .235, -.32, oval=True), lambda k, s: schulter(k, s, KETTE, LED), haut=HAUT2)
def sagittarius(k, stufe=0):
    """Bogenschütze aus dem Osten: langer Rock, Schuppenhemd, Spitzhelm, Reflexbogen"""
    c, c2 = (EISEN, STAHL) if stufe else (BRONZE, tint(BRONZE, 1.18)); waffenrock(k, saum=GOLD); rohr(k, T, [(0, .135, .004, .143, .124), (0, .18, .004, .128, .112), (0, .22, .003, .112, .098)], 30, 2, 't', (.6, .85), fold=lambda t, h: 1 + (1 - t) * .07 * math.cos(h * 8)); rohr(k, GOLD, [(0, .132, .004, .1455, .1265), (0, .146, .004, .1405, .122)], 30, 1, fold=lambda t, h: 1 + .07 * math.cos(h * 8)); schuppen(k, c, c2, .262, .47, 5); guertel(k, ROT); riemen(k, 1); halstuch(k, WEISS); kopf(k, HAUT2, None, 'voll', haare=False); spitzhelm(k, STAHL, GOLD, bool(stufe)); beine(k, 0xd9c79c, LED2, LED3); koecher(k)
    with k.part('armR', (SX, SHO, 0)): H = arm(k, 1, (.07, -.095, -.02), (-.04, -.06, .11), c=WEISS, auf=T, haut=HAUT2); rohr(k, HOLZ, [(H[0] + .01, H[1], H[2] - .03, .005, .005), (H[0] - .2, H[1] + .014, H[2] + .28, .005, .005)], 6, 1); stufe and schulter(k, 1, EISEN)
    with k.part('armL', (-SX, SHO, 0)):
        H = arm(k, -1, (-.04, -.065, .1), (-.006, -.05, .225), c=WEISS, auf=T, haut=HAUT2); stufe and schulter(k, -1, EISEN)
        with k.at(H, 0, 1, 0, .2): rohr(k, ROT, [(0, -.31, .0, .006, .006), (0, -.285, -.055, .009, .008), (0, -.2, -.055, .0155, .012), (0, -.1, .012, .0165, .0135), (0, 0, -.006, .0145, .0145), (0, .1, .012, .0165, .0135), (0, .2, -.055, .0155, .012), (0, .285, -.055, .009, .008), (0, .31, .0, .006, .006)], 9, 3, up=(1, 0, 0)); rohr(k, WEISS, [(0, -.285, -.06, .0028, .0028), (0, .285, -.06, .0028, .0028)], 5, 1, up=(1, 0, 0)); [kugel(k, GOLD, (0, e * .31, .004), .011, 8) for e in (1, -1)]; rohr(k, GOLD, [(0, -.032, -.004, .018, .018), (0, .032, -.004, .018, .018)], 9, 1, up=(1, 0, 0))
def arcuballist(k):
    """Armbruster der späten Legion: Lederpanzer, Kapuzenmantel, schlichter Bronzehelm"""
    waffenrock(k); rohr(k, LED, [(0, y, z, a * 1.05, b * 1.07) for y, a, b, z in S.RUMPF[:-1]] + [(0, .516, -.004, .074, .062)], 22, 3, 'v', (.72, 1.1)); q(1, 0) and [reif(k, tint(LED, .7), y, y + .014, 1.065, 1.09, .001) for y in (.33, .385, .44)]; streifen(k, LED3, LED2, l=.042); guertel(k); riemen(k, 1); halstuch(k, WEISS); kopf(k, HAUT, None, None, haare=False); galea(k, BRONZE, BRONZE2); umhang(k, 0x7d5a3a, .34, w=.114); sandalen(k, hose=0x8a4a34); tasche(k, 1)
    kw = dict(c=T, auf=WEISS); rechts(k, armbrust, H=(.0, -.15, .12), **kw); links(k, None, E=(-.045, -.12, .03), H=(.045, -.14, .185), **kw)
def siedler(k, frau=0):
    if frau:
        rumpf(k, WEISS, kragen=None, offen=False, rock=False, guertel=None); rohr(k, T, [(0, .07, .004, .135, .12), (0, .13, .004, .124, .11), (0, .2, .003, .108, .096), (0, .27, 0, .095, .082)], 30, 3, 't', (.66, 1.), fold=lambda t, h: 1 + (1 - t) * .075 * math.cos(h * 9)); rohr(k, GOLD, [(0, .066, .004, .1385, .1235), (0, .082, .004, .1345, .1195)], 30, 1, fold=lambda t, h: 1 + .072 * math.cos(h * 9)); guertel_ = rohr(k, GOLD, [(0, .264, 0, .102, .088), (0, .27, 0, .106, .092), (0, .284, 0, .106, .092), (0, .29, 0, .102, .088)], 20, 1)
        for i in range(q(4, 2)): o = i * .024 * q(1, 2); rohr(k, T, [(-.088, .5 - o * .2, .0, .016, .02), (-.066, .478 - o * .5, .072, .014, .018), (0, .41 - o * .6, .098, .014, .018), (.066, .34 - o * .6, .078, .014, .018), (.104, .3 - o * .5, .02, .014, .018)], 8, 3, 't', (1.1, .8))
        kopf(k, HAUT, ROTB, None); rohr(k, HAAR[0], [(0, .6, -.075, .035, .03), (0, .625, -.115, .042, .038), (0, .63, -.15, .03, .028), (0, .63, -.168, .006, .006)], 14, 3, fold=lambda t, h: 1 + .08 * math.cos(h * 6 + t * 7))
        with im_kopf(k): rohr(k, HAAR[0], [(-.066, .1, .04, .014, .014), (-.04, .145, .052, .02, .018), (0, .157, .056, .018, .018), (.04, .145, .052, .02, .018), (.066, .1, .04, .014, .014)], 10, 3, up=(0, 0, 1), fold=lambda t, h: 1 + .1 * math.cos(t * 40)); rohr(k, GOLD, [(-.079, .112, .0, .005, .007), (-.05, .162, .016, .005, .007), (0, .18, .022, .005, .007), (.05, .162, .016, .005, .007), (.079, .112, .0, .005, .007)], 7, 2)
    else:
        waffenrock(k, saum=WEISS, kragen=WEISS); guertel(k); platte(k, LED3, [(-.066, -.11), (.066, -.11), (.055, .12), (-.055, .12)], .012, (0, .24, .113), (-.16, 0, 0)); kopf(k, HAUT2, None, None)
        with im_kopf(k): rohr(k, HAAR[0], [(0, .112, -.004, .076, .076), (0, .14, -.006, .072, .073), (0, .166, -.006, .05, .052), (0, .176, -.006, .01, .01)], 20, 2, 'v', (.9, 1.12), fold=lambda t, h: 1 + .05 * math.cos(h * 9 + t * 5)); dreh(k, WEISS, [(.075, .115), (.081, .118), (.081, .133), (.075, .137)], 20)
    sandalen(k, HAUT if frau else HAUT2)
    for s, n in ((1, 'armR'), (-1, 'armL')):
        with k.part(n, (s * SX, SHO, 0)): arm(k, s, (s * .035, -.105, .0), (s * .01, -.21, .045), c=WEISS if frau else T, auf=GOLD if frau else WEISS, haut=HAUT if frau else HAUT2, schiene=None)
def panzerdecke(k, c, c2):
    """Schuppendecke des Kataphrakten: gezackte Reihen um Rumpf und Hals des Pferdes"""
    def ring(t): h_ = .552 - .1 * min(1, t * 2.2) ** 2 - .27 * max(0, t - .18); r = min(1, .18 + 1.1 * math.sin(min(1, t * 2.6) * PI / 2)); return h_, (.15 + .026 * t) * r, .342 * r
    n, R = q(40, 20), q(8, 4)
    for j in range(R):
        V, F, C = [], [], []; cc = rgb(c if j % 2 else c2)
        for t, o in ((j / R, .0), (min(1.02, (j + 1.3) / R), .009)):
            y, a, b = ring(t)
            for i in range(n): h = i / n * TAU; sx, cz = math.sin(h), math.cos(h); e = (abs(sx) ** 2.6 + abs(cz) ** 2.6) ** (-1 / 2.6); z = o * (1 if (i + j) % 2 else -.1); V.append((sx * e * (a + o), y - z * 1.1, cz * e * (b + o) - .01))
        F = [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)]; C = [tuple(x * (1.05 - .3 * j / R) * (1.06 if i % 2 else .94) for x in cc) for i in range(n)]; faces(k, V, F, C); faces(k, V, [f[::-1] for f in F], [tuple(x * .5 for x in y) for y in C])
    for i in range(q(6, 3)): t = i / q(6, 3); u = (i + 1.25) / q(6, 3); P = lambda t, o: (0, .5 + .215 * t, .2 + .137 * t - .02 * math.sin(t * PI) * 0, .092 - .036 * t + o, .12 - .05 * t + o); rohr(k, c if i % 2 else c2, [P(t, .008), P((t + u) / 2, .004), P(u, 0)], 18, 1, 'v', (.72, 1.12), fold=lambda a, h: 1 + (1 - a) * .03 * math.cos(h * 9))
def kataphrakt(k):
    pferd(k, 0x4a3226, 0x241710, True); panzerdecke(k, BRONZE, tint(BRONZE, 1.28)); rossstirn(k, BRONZE); sattel(k, ROT)
    with k.at((0, 0, SZ)):
        with k.at((0, DY, 0)): schuppen(k, STAHL, tint(STAHL, 1.15), .262, .5, 6, 1.07); rohr(k, T, [(0, .2 + .03, 0, .138, .122), (0, .285, 0, .106, .092)], 30, 2, 't', (.7, 1), fold=lambda t, h: 1 + (1 - t) * .06 * math.cos(h * 9)); guertel(k, ROT); halstuch(k, T); kopf(k, HAUT, None, None, haare=False); maske(k); galea(k, STAHL, GOLD, T); umhang(k, T, .33, kragen=False, w=.11, off=.02)
    reitbeine(k, EISEN, STAHL, STAHL); sch = lambda k, s: schulterband(k, s, STAHL)
    with k.part('armR', (SX * 1.03, SHO + DY, SZ)):
        H = arm(k, 1, (.045, -.115, .0), (.045, -.15, .125), c=EISEN, auf=GOLD, haut=EISEN, hand=LED, schiene=STAHL); a, b = Vector((H[0], H[1] - .3, H[2] - .034)), Vector((H[0], H[1] + .8, H[2] + .088)); rohr(k, HOLZ, [(*a, .015, .015), (*b, .0135, .0135)], 9, 1)
        with k.at(tuple(b), 0, 1, .11): dreh(k, GOLD, [(.014, -.05), (.02, -.045), (.017, .01), (.01, .03)], 10); platte(k, STAHL, [(0, .2), (-.027, .06), (-.014, .012), (.014, .012), (.027, .06)], .015, wolb=.005, c2=0xf2f5f8); rohr(k, T, [(.0, -.06, -.014, .004, .008), (.0, -.075, -.07, .004, .032), (0, -.08, -.14, .004, .026), (0, -.1, -.21, .003, .006)], 8, 3, 't', (1.05, .75), up=(0, 1, 0))
        sch(k, 1)
    with k.part('armL', (-SX * 1.03, SHO + DY, SZ)): H = arm(k, -1, (-.05, -.115, .0), (-.055, -.16, .11), c=EISEN, auf=GOLD, haut=EISEN, hand=LED, schiene=STAHL); scutum(k, (-.11, -.13, .09), .9, .15, -1.1, -.08, .125, True); sch(k, -1)
def eques(k, stufe=0):
    c = GOLD if stufe else STAHL; pferd(k, 0xb9814a, 0x3c2416); rohr(k, T, [(0, .47, -.19, .124, .1), (0, .472, -.12, .131, .107), (0, .47, .03, .129, .107), (0, .47, .1, .123, .1)], 18, 1, 't', (.75, 1.), up=(0, 1, 0)); [rohr(k, GOLD, [(0, .47, z, .1275, .1045), (0, .47, z + .014, .1285, .1055)], 18, 1, up=(0, 1, 0)) for z in (-.195, .09)]; sattel(k); rohr(k, LED2, [(0, .44, .2, .113, .125), (0, .443, .222, .108, .12)], 18, 1, up=(0, 1, 0)); [dreh(k, GOLD, [(.019, 0), (.019, .007), (0, .012)], 10, p=(x, .43 - abs(x) * .0, .318 - abs(x) * 1.0), r=(PI / 2, x * 9, 0)) for x in (-.06, 0, .06)]
    with k.at((0, 0, SZ)), k.at((0, DY, 0)):
        rumpf(k, T, rock=False, kragen=None, offen=False, guertel=None); (muskel(k, BRONZE) if stufe else rohr(k, KETTE, [(0, y, z, a * 1.06, b * 1.08) for y, a, b, z in S.RUMPF[:-1]] + [(0, .518, -.004, .07, .06)], 24, 3, 'v', (.72, 1.12))); rohr(k, T if stufe else KETTE, [(0, .222, 0, .134, .118), (0, .285, 0, .104, .09)], 30, 2, 't' if stufe else 'v', (.68, 1), fold=lambda t, h: 1 + (1 - t) * .06 * math.cos(h * 9)); guertel(k); halstuch(k); kopf(k, HAUT, None, None, haare=False); galea(k, c, BRONZE2 if stufe else GOLD, T); umhang(k, T, .3, kragen=False, w=.108, off=.02)
    reitbeine(k, HAUT, LED2); rom_arme(k, lambda k, H: speer(k, H), lambda k, H: scutum(k, (-.1, -.135, .095), .95, .165, -1.0, -.08, .13, True), (lambda k, s: schulter(k, s, BRONZE)) if stufe else None, DY, SZ)
ROM = {'u_f8': fuss(legionaer), 'u_sword_f8': fuss(princeps), 'u_sword_f8_1': fuss(lambda k: princeps(k, 1)), 'u_spear_v8': fuss(triarier), 'u_archer_f8': fuss(sagittarius), 'u_archer_f8_1': fuss(lambda k: sagittarius(k, 1)), 'u_xbow_v8': fuss(arcuballist), 'u_worker_f8': fuss(siedler), 'u_worker_f8_1': fuss(lambda k: siedler(k, 1)), 'u_knight_f8': kataphrakt, 'u_rider_f8': eques, 'u_rider_f8_1': lambda k: eques(k, 1)}
if __name__ == '__main__': bauen(8, ROM)
