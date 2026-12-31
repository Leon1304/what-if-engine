# Eigene Truppen und Spezialeinheiten von Volk 45 Pestärzte (Gruppe v45): xbow Phiolenschütze · musk Musketier der Seuchenwache · guard Leibarzt des Rates · skirm Kräuterjäger · gren Räuchertopfwerfer · cuir Schwarzer Reiter ·
# u_sp45a Rattenfänger (Flöte, bunter Flickenumhang, zwei Ratten am Saum) · u_sp45b Totengräber mit Schubkarren (Laterne, Decke, Setzlinge; keine Körper), Schaufel in der rechten Hand
from eigen import *
import volk_pestaerzte as P
from volk_pestaerzte import V45 as v, G45, SCHW, SCHW2, GRAU, LED, LED2, LED3, WE, KN, GELB, VIO, MOOS, MES, EIS, EIS2, HO, HO2, SUD, SUD2, LILA, RAT, AR, bn
from neuvolk import sparsam
from schlank import stange, kiste, schlauch, perle, rohr
ALL = {}
def n45(einheit, rolle, von=None, **feld): ALL[f'u_{einheit}_v45'] = U(sparsam(figur(Neu(v, von, **feld), rolle), [G45, globals()]))
n45('xbow', 'xbow', None, rumpf=lambda k: (P.mantel45(k, SCHW, T, 1.03, knopf=None), P.pel45(k, T, .16, .325)), arm=AR(SCHW, LED, T), kopf=lambda k: P.hut45(k, SCHW, SUD, .18, .11, KN, .19), ruecken=lambda k: (P.koecher45(k, 3), P.umhang45(k, T, .2, .1)))
n45('musk', 'musk', None, rumpf=lambda k: (P.mantel45(k, T, WE, 1.05, LED2), P.pel45(k, GELB, .15, .34), strap(k, 1, LED2, .03, f=1.05), strap(k, -1, LED2, .03, f=1.05, o=.003)), arm=AR(T, LED, SCHW, 1.03), kopf=lambda k: P.hut45(k, SCHW, T, .195, .07, SCHW2, .21, .012, GELB), gewehr=dict(L=.88, r=.0145, stock=HO2, metal=0x5f656c, bay=True), ruecken=lambda k: deckenrolle(k, GRAU))
n45('guard', 'musk', None, rumpf=lambda k: (P.mantel45(k, SCHW, T, 1.07, LED2), P.pel45(k, T, .168, .32, 8, MES), P.phiolengurt(k, (SUD, GELB), 4, 1.08)), arm=AR(SCHW, WE, T, 1.06), kopf=lambda k: P.zylinder45(k, SCHW, T, KN), gewehr=dict(L=.76, r=.017, stock=HO2, metal=MES, bay=True), ruecken=lambda k: P.umhang45(k, T, .33, .13))
n45('skirm', 'skirm', None, rumpf=lambda k: (P.rock45(k, T, 1.), P.pel45(k, MOOS, .155, .33), P.kraut(k, (.105, .23, .06), n=2), P.flaeschchen(k, (-.104, .205, .07))), kopf=lambda k: (P.hut45(k, MOOS, T, .16, .07, LED3, .16), P.kraut(k, (-.1, .66, .03), n=2, l=.07)), gewehr=dict(L=.78, r=.013, stock=HO), ruecken=lambda k: (P.umhang45(k, T, .22, .11), lat(k, [(.04, .22), (.055, .32)], LED3, 6, (0, 0, -.17), cap=MOOS)))
n45('gren', 'gren', None, bombe=lambda k, H: P.raeuchertopf(k, H, 1.1), rumpf=lambda k: (P.mantel45(k, SCHW, T, 1.06, LED2), P.pel45(k, T, .165, .32), schuerze(k, LED2, .12, .15, .075, .125)), arm=AR(SCHW, LED3, T, 1.05), kopf=lambda k: P.kapuze45(k, T, EIS, .18, .06, SCHW), ruecken=lambda k: ruecklast(k, LED, (.15, .12, .06), .24))
n45('cuir', 'knight', {'*': 'knight'}, rumpf=lambda k: (P.rock45(k, T, 1.04), P.harnisch45(k, SCHW2, 1.09), schulter(k, SCHW2, (.072, .052, .08))), kopf=lambda k: P.helm45(k, SCHW2, GELB, .71), schild=NIX, arm=a_(SCHW2, EIS2, 1.05, oberarm(MES)), lanze=lambda k, H: P.schwert45(k, H, .54, .35), ruecken=lambda k: P.umhang45(k, T, .28, .13), ross=lambda k: P.ross45(k, 0x26232a, 0x121014, True, LED), sitz=(SCHW2, EIS2))
# ---------- Spezialeinheiten ----------
def floete(k, H):
    """Lange Flöte aus hellem Holz mit Schalltrichter und Bändern in Spielerfarbe, in der Faust schräg nach vorn oben"""
    with k.at(H, 0, 1, .62):
        k.rod(0xe2c084, (0, -.13, 0), (0, .36, 0), .0165, 6); lat(k, [(.017, .345), (.04, .43)], 0xe2c084, 7, cap=0x3a2a1c); [k.cyl(c, (0, y, 0), .021, .024, 6, m=mt(c)) for y, c in ((.06, MES), (.3, MES))]; [kiste(k, 0x2a1f18, (0, .1 + i * .042, .0155), (.011, .013, .004)) for i in range(5)]
        two(k, [(0, .33, -.018), (0, .29, -.018), (.02, .18, -.16), (.0, .25, -.17)], [(0, 1, 2, 3)], T, 't'); two(k, [(0, .32, -.018), (0, .29, -.018), (-.03, .1, -.12), (-.03, .16, -.15)], [(0, 1, 2, 3)], GELB)
def flickenumhang(k):
    """Bunter Umhang aus Flicken, gezackter Saum"""
    C = (T, GELB, VIO, T, 0x4f9a8a, T); n = 6; X = lambda i, q: ((i / n * 2 - 1) * .13 * q); R = ((.42, .85, -.015), (.31, 1.1, .035), (.19, 1.3, .07), (.09, 1.5, .1))
    for j in range(3):
        for i in range(n):
            c = C[(i * 2 + j * 3) % 6]; b = lambda q, a: (X(a, R[q][1]), R[q][0], -.055 - R[q][2] - .03 * (1 - (a / n * 2 - 1) ** 2)); two(k, [b(j, i), b(j, i + 1), b(j + 1, i + 1), b(j + 1, i)], [(0, 1, 2, 3)], c, mt(c))
    for i in range(n): c = C[(i * 2 + 9) % 6]; y = -.055 - .1; two(k, [(X(i, 1.5), .09, y - .03 * (1 - (i / n * 2 - 1) ** 2)), (X(i + 1, 1.5), .09, y - .03 * (1 - ((i + 1) / n * 2 - 1) ** 2)), (X(i + .5, 1.55), .035, y - .035)], [(0, 1, 2)], c, mt(c))
def rattenrumpf(k):
    P.rock45(k, T, 1.02, LED2); [lappenbunt(k, i) for i in range(8)]; P.pel45(k, GELB, .15, .34); strap(k, -1, LED2, .024, f=1.03)
    P.ratte(k, (.075, .075, .138), 0, .62, 0x8a7868, -1.35); P.ratte(k, (-.1, .07, -.135), PI, .66, 0x64584f, -1.2)
def lappenbunt(k, i):
    a = (i + .5) / 8 * TAU; c = (T, VIO, T, GELB)[i % 4]; x, y_ = math.sin(a), math.cos(a) * .82; b = .045; q = lambda r, e, y: (x * r + y_ * e * b, y, y_ * r - x * e * b); k.add([q(.114, -1, .232), q(.114, 1, .232), q(.143, 1, .13), q(.148, 0, .055), q(.143, -1, .13)], [(0, 4, 3, 2, 1)], c, mt(c), jit=.05)
def spitzhut(k):
    """Hoher spitzer Hut mit geknickter Spitze, vorn aufgeschlagen, zwei lange Federn"""
    P.kopf45(k, VIO); P.maske45(k, LED3, .16, tief=.05, naht=LED2); lat(k, [(.155, .578), (.096, .572)], GELB, 10, (0, 0, -.004), cap=False); k.add([(math.sin(i / 10 * TAU) * .155, .576, math.cos(i / 10 * TAU) * .155 - .004) for i in range(10)], [tuple(range(10))[::-1]], tint(GELB, .75)); lat(k, [(.097, .572), (.095, .605)], VIO, 8, (0, 0, -.004), cap=False); schlauch(k, T, [(0, .6, -.004), (0, .72, -.02), (.035, .79, -.09), (.06, .77, -.17)], [.093, .058, .032, .008], 7, 't')
    [two(k, [(-.085, .595, .02), (-.13, .7, -.02 - q), (-.125, .82, -.09 - q), (-.09, .87, -.18 - q), (-.075, .7, -.07 - q)], [(0, 1, 2, 3, 4)], c) for q, c in ((0, WE), (.045, 0x4f9a8a))]
n45('sp45a', 'sword', None, rumpf=rattenrumpf, kopf=spitzhut, klinge=floete, schild=NIX, arm=lambda k: dict(c=T, faust=LED3, w=1., zier=lambda k, s, E, H: stulpe(GELB if s > 0 else VIO, 1.14, .25, .8)(k, s, E, H), haut=None), ruecken=flickenumhang, bein=lambda k: [(k.st.append(k.st[-1]), hosenbein(k, i), k.st.pop()) for i in (0, 1)])
def hosenbein(k, i):
    s = 1 - 2 * i; c = VIO if i else MOOS
    with k.part(f'leg{i}', (s * .052, HIP, 0)): stange(k, c, (0, -.17, 0), (0, .015, 0), .038, 5, 1.2); kiste(k, LED2, (0, -.19, .018), (.062, .045, .12)); k.cone(LED2, (0, -.17, .075), .026, .06, 4, (1.1, 0, 0))
# Totengräber: Holme liegen in den Fäusten (Figur: Schulter ±.105 | .385, Faust also ±.125 | .245 | .125)
FAUST = (.02, -.14, .125); KY, KZ = .245, .125
def schaufel(k, H):
    """Schaufel in der rechten Faust, liegt nach vorn auf dem Karrenrand"""
    a = V3(H) + V3((.012, .02, -.06)); b = V3(H) + V3((.012, .118, .6)); k.rod(HO, tuple(a), tuple(b), .0115, 4); k.rod(HO2, (H[0] - .02, a.y, a.z), (H[0] + .045, a.y, a.z), .012, 4)
    y, z = b.y, b.z; two(k, [(b.x - .06, y + .0, z), (b.x + .06, y + .0, z), (b.x + .064, y + .012, z + .1), (b.x, y + .02, z + .17), (b.x - .064, y + .012, z + .1), (b.x, y - .018, z + .06)], [(0, 5, 1), (1, 5, 2), (2, 5, 3), (3, 5, 4), (4, 5, 0)], EIS)
def karren(k):
    """Schubkarren vor der Figur: Kasten mit Brettern, zusammengelegte Decke in Spielerfarbe, Laterne am Bügel, Setzlinge und Kräuter"""
    z0, z1 = .33, .78; yb, yt = .185, .34; X0, X1 = .125, .165
    [k.beam(HO2, (s * .125, KY - .005, KZ - .06), (s * .115, yb - .01, z1 - .02), .024, .024, 0) for s in (1, -1)]                      # Holme, laufen unter dem Kasten durch
    V = [(s * x, y, z) for y, x, a, b in ((yb, X0, z0 + .03, z1 - .03), (yt, X1, z0, z1 + .02)) for z in (a, b) for s in (-1, 1)]; k.add(V, [(2, 3, 7, 6), (1, 0, 4, 5), (3, 1, 5, 7), (0, 2, 6, 4), (0, 1, 3, 2)], HO, jit=.08); k.add(V, [(0, 1, 3, 2)[::-1]], HO2)
    W = [(x * .9, y + .012, z + (.02 if z < .5 else -.02)) for x, y, z in V]; k.add(W, [(6, 7, 3, 2), (5, 4, 0, 1), (7, 5, 1, 3), (4, 6, 2, 0)], HO2, jit=.05)
    [kiste(k, T, (0, yt - .03, z), (X1 * 2 + .025, .045, .018), m='t', ohne=()) for z in (z0 - .004, z1 + .022)]; [k.beam(T, (s * (X1 + .008), yt - .008, z0), (s * (X1 + .008), yt - .008, z1 + .02), .018, .045, 0, 't') for s in (1, -1)]
    n = 4; O = [(-.14, .315), (-.09, .365), (.0, .385), (.09, .365), (.14, .315)]                                                       # Decke, ordentlich gefaltet
    for a, b, c in ((z0 + .025, z0 + .13, T), (z0 + .13, z0 + .15, GELB), (z0 + .15, z0 + .215, T)): k.add([(x, y, z) for z in (a, b) for x, y in O], [(i, n + 1 + i, n + 2 + i, i + 1) for i in range(n)], c, mt(c), jit=.02)
    [k.add([(x, y, z) for x, y in O], [tuple(range(5))[::q]], T, 't') for z, q in ((z0 + .025, 1), (z0 + .215, -1))]
    kiste(k, 0x5a4634, (0, .24, .665), (.27, .075, .2)); [(k.cone(MOOS, (x, .31, z), .035, .1, 5), perle(k, c, (x, .425, z), .024)) for x, z, c in ((-.08, .62, VIO), (.055, .63, WE), (-.02, .7, GELB))]
    k.tube(EIS2, [(-.125, .3, .765), (-.125, .56, .78), (-.12, .6, .84), (-.115, .565, .87)], .0095, 4); kiste(k, SUD2, (-.115, .455, .87), (.055, .08, .055), m='g', ohne=()); k.cone(EIS2, (-.115, .53, .87), .05, .05, 4, ph=PI / 4); kiste(k, EIS2, (-.115, .44, .87), (.066, .016, .066), ohne=()); [kiste(k, EIS2, (-.115 + a * .028, .455, .87 + b * .028), (.008, .08, .008)) for a in (1, -1) for b in (1, -1)]
    [k.beam(HO2, (s * .118, .2, .36), (s * .125, .035, .33), .022, .022, 0) for s in (1, -1)]; k.rod(EIS2, (-.2, .13, .6), (.2, .13, .6), .012, 5); [k.beam(HO2, (s * .1, .19, .6), (s * .1, .12, .6), .03, .05, 0) for s in (1, -1)]
    for i, s in enumerate((1, -1)):
        with k.part(f'wheel{i}', (s * .185, .13, .6)):
            q = 10; R = .13; g = lambda r, x: [(x, math.cos(a / q * TAU) * r, math.sin(a / q * TAU) * r) for a in range(q)]; w = .016
            k.add(g(R, w) + g(R, -w) + g(R * .74, w) + g(R * .74, -w), [f for a in range(q) for b in [(a + 1) % q] for f in ((a, q + a, q + b, b), (2 * q + b, 3 * q + b, 3 * q + a, 2 * q + a), (a, b, 2 * q + b, 2 * q + a), (q + b, q + a, 3 * q + a, 3 * q + b))], HO2, jit=.04)
            [k.beam(HO, (0, -math.cos(a) * R * .8, -math.sin(a) * R * .8), (0, math.cos(a) * R * .8, math.sin(a) * R * .8), .016, .02, 0) for a in (0, 1.047, 2.094)]; k.rod(MES, (-.024, 0, 0), (.024, 0, 0), .025, 5)
def graeberrumpf(k): P.mantel45(k, T, SCHW, 1.08, LED2); P.pel45(k, SCHW, .172, .315); karren(k)
def _bau(k):
    """Wie u_sword, doch die Fäuste liegen vorn auf den Holmen und die Rechte hält die Schaufel"""
    import tracht as TR
    alt = TR.arm; E = lambda s: (s * .035, -.1, .03); H = lambda s: (s * FAUST[0], FAUST[1], FAUST[2])
    TR.arm = lambda k, s, *a, **kw: alt(k, s, *a, **{**kw, 'E': E(s), 'H': H(s)})
    try: ALTE(k)
    finally: TR.arm = alt
def ALTE(k): figur(Neu(v, None, rumpf=graeberrumpf, kopf=lambda k: P.hut45(k, SCHW, T, .2, .14, KN, .2, -.03), klinge=schaufel, schild=NIX, arm=lambda k: dict(c=SCHW, faust=LED, w=1.08, zier=lambda k, s, _E, _H: stulpe(T, 1.14, .3, .8)(k, s, (s * .035, -.1, .03), (s * FAUST[0], FAUST[1], FAUST[2])), haut=None), bein=bn(SCHW2, LED2, 1.05), ruecken=lambda k: P.umhang45(k, T, .3, .13)), 'sword')(k)
ALL['u_sp45b_v45'] = U(sparsam(_bau, [G45, globals()]))
