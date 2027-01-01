# Volk 43 Berber (Imazighen, dazu die Imuhagh der Sahara), frei nach der Geschichte: Kasbahs aus rötlichem Stampflehm mit geböschten Ecktürmen, Stufenzinnen, blinden Ziegelmustern
# (Rauten, Zickzack, Schlitzbögen), weiß gekalkte Fensterrahmen, Hufeisenbögen, Dächer aus grün glasierten Ziegeln, Speicherburg (Agadir) mit vielen kleinen Türen übereinander.
# Frühe Zeit: breite schwarze Ziegenhaarzelte mit Querstreifen, Lederzelte der Imuhagh, Trockenmauern, Dattelpalmen, Arganbäume. Nur Muster, keine Schrift und keine religiösen Zeichen.
# Spielerfarbe in Teppichen mit Rauten, Zeltbahnen, Türrahmen, Farbbändern, Segeln und Fahnen.
# Haupthallen, Wohnhäuser (je Stufe drei Fassungen), Volksbau Agadir, alle Bauten, Mauern, Tor.
from contextlib import contextmanager
from imm import *
from schlank import kiste, schlauch
from araber import hufP, bogenwand
def bx(k, c, p, d, r=(0, 0, 0), m=None, ohne=(0,)): kiste(k, c, p, d, r, m or mt(c), None, ohne if not (r[0] or r[2]) else ())
R1, R2, R3, R4 = 0xbb6a45, 0xa65939, 0x773b29, 0xd6926a                  # Stampflehm rot, dunkler, Sockel, hell
KA, KA2, DA = 0xf4ead8, 0xdccbae, 0xd99a70                              # Kalk, Pflaster, Dachlehm
GZ, GZ2, GZ3 = 0x2f8a55, 0x1f6340, 0x55a873                             # Ziegel grün glasiert
MU, DUNK = 0x5a281b, 0x2a1814                                           # vertiefte Muster, Öffnung
HO, HO2, HOD = 0x94603a, 0x6b4327, 0x3f2618                             # Zeder und Palmholz
SZ, SZ2 = 0x2e2725, 0x463b37                                            # Ziegenhaar
LD, LD2 = 0x9c4a2c, 0x7a3420                                            # gegerbtes Leder
SCH, SCH2 = 0xd2b878, 0xb0934f                                          # Palmmatten
GND, ROT, GE, IND, WE, HAUT = 0xb98663, 0xa5302a, 0xe5a52e, 0x2a3f7a, 0xf7f2e7, 0xa8703f
ST_, ST2 = 0x9b8069, 0x7f6757                                           # Bruchstein
# ====================================================================== Grundformen
def pol(k, c, P, z=0., m=None):
    """Ebenes Vieleck in der x/y-Ebene, Blick immer nach +z"""
    n = len(P); A = sum(P[i][0] * P[(i + 1) % n][1] - P[(i + 1) % n][0] * P[i][1] for i in range(n)); k.add([(x, y, z) for x, y in (P if A > 0 else P[::-1])], [tuple(range(n))], c, m or mt(c), jit=.015)
def rau(k, c, x, y, a, b, z, m=None): pol(k, c, [(x - a, y), (x, y - b), (x + a, y), (x, y + b)], z, m)
@contextmanager
def seite(k, s, w0, d0, w1, d1, h):
    """Bildebene einer geböschten Wand: x quer, y an der Wand hoch, z = Abstand davor"""
    r, a, b = {'v': (0, d0, d1), 'h': (PI, d0, d1), 'r': (PI / 2, w0, w1), 'l': (-PI / 2, w0, w1)}[s]
    with k.at((0, 0, 0), r), k.at((0, 0, a / 2), 0, 1, -math.atan2((a - b) / 2, h)): yield
def reihe(k, art, w, y, h, z=.012, c=MU, c2=None):
    """Ein Band blindes Ziegelmuster"""
    if art == 'raute':
        n = max(1, round(w / (h * 1.02))); q = w / n
        for i in range(n): x = -w / 2 + q * (i + .5); rau(k, c, x, y + h / 2, q * .46, h * .5, z); rau(k, c2 or R4, x, y + h / 2, q * .24, h * .26, z + .006)
    elif art == 'zick':
        n = max(2, 2 * round(w / (h * 1.5))); q = w / n; t = h * .42
        for i in range(n): a, b = (0, h - t) if i % 2 else (h - t, 0); x = -w / 2 + q * i; pol(k, c, [(x, y + a), (x + q, y + b), (x + q, y + b + t), (x, y + a + t)], z)
    elif art == 'bogen':
        n = max(2, round(w / (h * .52))); q = w / n
        for i in range(n): x = -w / 2 + q * (i + .5); a = q * .3; pol(k, c, [(x - a, y), (x + a, y), (x + a, y + h * .68), (x, y + h), (x - a, y + h * .68)], z)
    elif art == 'treppe':
        n = max(1, round(w / (h * 1.5))); q = w / n
        for i in range(n):
            x = -w / 2 + q * (i + .5); [pol(k, c, [(x - q * f, y + h * a), (x + q * f, y + h * a), (x + q * f, y + h * b), (x - q * f, y + h * b)], z) for f, a, b in ((.44, 0, .32), (.28, .32, .64), (.12, .64, 1))]
    elif art == 'loch':
        n = max(2, round(w / .3)); [pol(k, DUNK, [(-w / 2 + w * (i + .5) / n + a, y + b) for a, b in ((-.017, 0), (.017, 0), (.017, .034), (-.017, .034))], z * .6) for i in range(n)]
def stufe(k, c, p, s, h, d=None, n=3):
    """Stufenzinne: n kleiner werdende Klötze"""
    d = d or s
    for i in range(n): f = 1 - .32 * i; bx(k, tint(c, 1 + .03 * i), (p[0], p[1] + h * i / n, p[2]), (s * f, h / n, d * (f if d == s else 1)))
def krone(k, w, d, y, c=R1, s=.16, seiten='vhlr', ecken=1.6, dicht=2.):
    """Stufenzinnen; ecken = hohe Eckspitzen (Faktor), das Kennzeichen der Kasbahs"""
    if ecken: [stufe(k, c, (a * (w / 2 - s * .62), y, b * (d / 2 - s * .62)), s * 1.24, s * 1.25 * ecken) for a in (1, -1) for b in (1, -1)]
    for q, L, o, r in (('v', w, d / 2, 0), ('h', w, d / 2, PI), ('r', d, w / 2, PI / 2), ('l', d, w / 2, -PI / 2)):
        if q in seiten:
            l = L - (s * 2.7 if ecken else 0); n = max(1, round(l / (s * dicht)))
            with k.at((0, y, 0), r): [stufe(k, c, (-l / 2 + l * (i + .5) / n, 0, o - s * .3), s, s * 1.15, s * .56, 2) for i in range(n)]
def lehm(k, p, w, h, d, ry=0, c=R1, b=.08, oben='flach', band=None, muster='vhlr', ohne_loch=False, s=.16, hint=None):
    """Stampflehmbau: geböscht, Schichtfugen, Rüstlöcher, Musterband unter der Kante; oben = flach | krone | None; hint = Zahl der Fenster in der Rückwand"""
    w1, d1 = w - b, d - b
    with k.at(p, ry):
        stumpf(k, c, (0, 0, 0), w, d, w1, d1, h); bx(k, R3, (0, 0, 0), (w + .06, .1, d + .06)); y = .3
        while y < h - .3: f = b * y / h; bx(k, tint(c, .85), (0, y, 0), (w - f + .008, .016, d - f + .008), ohne=(0, 1)); y += .3
        for q in 'vhlr':
            with seite(k, q, w, d, w1, d1, h):
                L = (w1 if q in 'vh' else d1) - .06
                if not ohne_loch: [reihe(k, 'loch', L, yy, .03) for yy in (([h * .5] if h < 1.2 else [h * .36, h * .66]))]
                if q in muster and h > .7: reihe(k, 'zick', L, h - .15, .1)
        if hint is None: hint = max(1, round(w / .72)) if 'h' in muster and h > .75 and d > .35 and w > .8 else 0
        [fen(k, (-w / 2 + w * (i + .5) / hint, h * .4, -d / 2 + b * .2 - .004), .13, .2, PI) for i in range(hint)]
        if band: bx(k, band, (0, h - .225, 0), (w1 + .03, .055, d1 + .03), ohne=())
        if oben: bx(k, DA, (0, h - .01, 0), (w1 - .1, .03, d1 - .1)); [bx(k, tint(c, 1.07), (0, h, e * (d1 / 2 - .045)), (w1 + .02, .1, .09)) for e in (1, -1)]; [bx(k, tint(c, 1.07), (e * (w1 / 2 - .045), h, 0), (.09, .1, d1 - .18)) for e in (1, -1)]
        if oben == 'krone': krone(k, w1 + .02, d1 + .02, h + .1, c, s)
def fen(k, p, w=.15, h=.2, ry=0, rahm=KA, art=0, licht=True):
    """Kleines Fenster mit gekalktem Rahmen und Gitter; art 1 = Hufeisen"""
    with k.at(p, ry):
        if art: pol(k, rahm, hufP(w + .1, h + .08), .01); pol(k, GLOW if licht else DUNK, hufP(w, h, 8), .017, 'g' if licht else None)
        else: pol(k, rahm, [(-w * .8, -.05), (w * .8, -.05), (w * .66, h + .07), (-w * .66, h + .07)], .01); pol(k, GLOW if licht else DUNK, [(-w / 2, 0), (w / 2, 0), (w / 2, h), (-w / 2, h)], .017, 'g' if licht else None)
        pol(k, HOD, [(-.008, 0), (.008, 0), (.008, h * .95), (-.008, h * .95)], .023); pol(k, HOD, [(-w / 2, h * .45), (w / 2, h * .45), (w / 2, h * .45 + .014), (-w / 2, h * .45 + .014)], .022)
def tuer(k, p, w=.32, h=.62, ry=0, c=HO, rahm=T, huf=True):
    """Tür mit geschnitzten Rauten, Hufeisenrahmen in Spielerfarbe auf Kalkgrund"""
    with k.at(p, ry):
        bx(k, KA, (0, 0, .012), (w + .22, h + .15, .04)); P = (lambda a, b: hufP(a, b)) if huf else (lambda a, b: [(-a / 2, 0), (-a / 2, b), (a / 2, b), (a / 2, 0)]); pol(k, rahm, P(w + .13, h + .075), .038); pol(k, c, P(w, h), .046); [rau(k, HOD if i % 2 == 0 else GE, 0, h * (.2 + .24 * i), w * .27, h * .1, .053) for i in range(3)]; bx(k, KA2, (0, 0, .11), (w + .18, .045, .18))
def turm(k, p, w=.95, h=2.3, ry=0, c=R1, t=.78, band=T, reihen=('bogen', 'raute', 'zick'), fe=True, s=None, kr=True, seiten='vhlr'):
    """Kasbah-Turm: stark geböscht, oben drei Bänder blindes Ziegelmuster, Farbband, Eckspitzen"""
    w1 = w * t; s = s or w1 * .2
    with k.at(p, ry):
        stumpf(k, c, (0, 0, 0), w, w, w1, w1, h); bx(k, R3, (0, 0, 0), (w + .06, .1, w + .06)); W = lambda y: w + (w1 - w) * y / h; y = .3
        while y < h * .55: bx(k, tint(c, .85), (0, y, 0), (W(y) + .008, .016, W(y) + .008), ohne=(0, 1)); y += .3
        z = min(h * .42, 1.25 * w1); y0 = h - z
        if band: bx(k, band, (0, y0 - .09, 0), (W(y0) + .035, .06, W(y0) + .035), ohne=())
        for q in seiten:
            with seite(k, q, w, w, w1, w1, h):
                yy = y0
                for a, f in zip(reihen, (.4, .33, .19)): reihe(k, a, w1 * .84, yy, z * f, c2=T if a == 'raute' and band else None); yy += z * (f + .03)
                if fe: fen(k, (0, h * .36, 0), .11, .17)
        bx(k, tint(c, 1.07), (0, h - .02, 0), (w1 + .05, .07, w1 + .05)); bx(k, DA, (0, h + .035, 0), (w1 - .14, .025, w1 - .14))
        if kr: krone(k, w1 + .05, w1 + .05, h + .05, c, s)
def gdach(k, p, w, d, h=.4, ry=0, over=.13, knauf=1, sims=True):
    """Walmdach aus grün glasierten Hohlziegeln über gekalktem Stufensims; First entlang x"""
    W, D = w + 2 * over, d + 2 * over; rl = max(0., W - D)
    with k.at(p, ry):
        if sims: bx(k, KA, (0, -.06, 0), (w + over * .7, .06, d + over * .7), ohne=()); bx(k, HO2, (0, 0, 0), (w + over * 1.4, .045, d + over * 1.4), ohne=())
        y0 = .045; bx(k, GZ2, (0, y0, 0), (W, .035, D), ohne=()); y0 += .035
        for r, L, Q, l in ((0, W, D, rl), (PI, W, D, rl), (PI / 2, D, W, 0), (-PI / 2, D, W, 0)):
            tief = Q / 2 if L == W else (W - rl) / 2; n = max(3, round(L / .115)) | 1; X = sorted({round(-L / 2 + L * i / n, 4) for i in range(n + 1)} | {round(-l / 2, 4), round(l / 2, 4)}); H_ = lambda x: h * min(1., max(0., (L / 2 - abs(x)) / (L / 2 - l / 2)))
            with k.at((0, y0, 0), r):
                for i, (a, b) in enumerate(zip(X, X[1:])):
                    if b - a < .004: continue
                    V = [(a, 0, Q / 2), (b, 0, Q / 2), (b, H_(b), Q / 2 - tief * H_(b) / h), (a, H_(a), Q / 2 - tief * H_(a) / h)]; V = [v for j, v in enumerate(V) if j < 2 or v[1] > 1e-4]; k.add(V, [tuple(range(len(V)))], (GZ, GZ3)[int((a + b) / 2 / (L / n) + 99.5) % 2], jit=.04)
        [k.rod(GZ2, (e * W / 2, y0, f * D / 2), (e * rl / 2, y0 + h + .01, 0), .028, 5) for e in (1, -1) for f in (1, -1)]; rl > .05 and k.rod(GZ2, (-rl / 2, y0 + h + .015, 0), (rl / 2, y0 + h + .015, 0), .036, 6)
        if knauf: k.rod(GOLD, (0, y0 + h, 0), (0, y0 + h + .3 * knauf, 0), .014, 5); [k.ball(GOLD, (0, y0 + h + q * knauf, 0), f * knauf, 0) for q, f in ((.09, .055), (.2, .038))]
def teppich(k, p, w=.85, d=.5, ry=0, c=T, c2=ROT):
    """Teppich mit Rautenfeld, Zackenrand und Fransen"""
    c2 = c2 if c == T else T
    with k.at(p, ry), k.at((0, .062, 0), 0, 1, -PI / 2):
        pol(k, c2, [(-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2)], 0); pol(k, c, [(-w * .44, -d * .4), (w * .44, -d * .4), (w * .44, d * .4), (-w * .44, d * .4)], .006); muster(k, w * .86, d * .72, c)
        [pol(k, KA, [(e * w / 2, -d * .47), (e * (w / 2 + .045), -d * .47), (e * (w / 2 + .045), d * .47), (e * w / 2, d * .47)], .0) for e in (1, -1)]
def muster(k, w, h, c, z=.012):
    n = max(1, round(w / h)); q = w / n
    for i in range(n): x = -w / 2 + q * (i + .5); rau(k, KA, x, 0, q * .46, h * .48, z); rau(k, IND if c == T else ROT, x, 0, q * .34, h * .35, z + .005); rau(k, GE, x, 0, q * .16, h * .17, z + .01)
def behang(k, p, w=.5, h=.75, ry=0, c=T, c2=ROT):
    """Teppich an Wand oder Brüstung: Rauten übereinander, Fransen; p = Mitte oben"""
    with k.at(p, ry), k.at((0, 0, .016)):
        k.rod(HO2, (-w / 2 - .04, .005, 0), (w / 2 + .04, .005, 0), .016, 4); pol(k, c2, [(-w / 2, -h), (w / 2, -h), (w / 2, 0), (-w / 2, 0)], .002); pol(k, c, [(-w * .42, -h * .95), (w * .42, -h * .95), (w * .42, -h * .05), (-w * .42, -h * .05)], .008)
        with k.at((0, -h / 2, 0), 0, 1, 0, PI / 2): muster(k, h * .84, w * .74, c, .014)
        m = 5; [pol(k, KA, [(-w / 2 + w * i / m, -h), (-w / 2 + w * (i + .5) / m, -h - .06), (-w / 2 + w * (i + 1) / m, -h)], .004) for i in range(m)]
def zelt(k, p, w=2., d=1.3, h=.95, ry=0, inhalt=True, streif=(1, 4)):
    """Schwarzes Ziegenhaarzelt: breit und niedrig, ein Höcker über dem geschnitzten Firstholz, Bahnen quer zum Eingang, davon zwei in Spielerfarbe"""
    X = [-1, -.72, -.4, -.14, .14, .4, .72, 1]; HX = [.42, .55, .74, 1, 1, .74, .55, .42]; Z = [(-1, .1), (-.62, .5), (-.2, .92), (.08, 1), (.42, .8), (.78, .6), (1, .5)]
    P = lambda i, j: (X[i] * w / 2 * (1 + .06 * (j in (0, 6))), max(.03, h * HX[i] * Z[j][1] - (.035 * h if i % 2 and j in (1, 5) else 0)), Z[j][0] * d / 2)
    with k.at(p, ry):
        for j in range(6):
            c = T if j in streif else (SZ, SZ2)[j % 2]
            for i in range(7): k.add([P(i, j), P(i, j + 1), P(i + 1, j + 1), P(i + 1, j)], [(0, 1, 2, 3), (3, 2, 1, 0)], c, mt(c), jit=.05)
        for i in range(7): a, b = P(i, 6), P(i + 1, 6); k.add([a, b, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - .1, a[2] + .012)], [(0, 2, 1), (0, 1, 2)], (KA, ROT)[i % 2], jit=.02)
        for i in (0, 7): L = [P(i, j) for j in range(7)]; k.add([(L[0][0], 0, L[0][2])] + L + [(L[6][0], 0, L[6][2])], [tuple(range(9)), tuple(range(8, -1, -1))], SZ2, jit=.03)
        bx(k, KA2, (0, h * 1.0, d * .04), (w * .17, .055, .07)); [k.cone(HO, (e * w * .1, h * .99, d * .04), .035, .13, 4) for e in (1, -1)]; [k.rod(HO, (e * w * .06, 0, d * .04), (e * w * .06, h, d * .04), .028, 5) for e in (1, -1)]
        for i in (0, 2, 5, 7): a = P(i, 6); k.rod(HO2, (a[0] * .985, 0, a[2] - .03), (a[0] * .985, a[1] + .04, a[2] - .03), .02, 4); k.rod(ROPE, (a[0], a[1], a[2]), (a[0] * 1.04, .05, a[2] + .3), .008, 3)
        for i in (1, 3, 4, 6): a = P(i, 0); k.rod(ROPE, a, (a[0] * 1.03, .04, a[2] - .24), .008, 3)
        if inhalt: teppich(k, (0, 0, d * .22), w * .62, d * .4, 0, T); [k.ball(c, (x * w, .12, -d * .05), (.12, .065, .09), 0, 0, (0, 0, 0), m=mt(c)) for x, c in ((-.27, ROT), (-.14, GE), (.2, T), (.32, IND))]
def lederzelt(k, p, r=.72, h=.78, ry=0):
    """Lederzelt der Imuhagh: rotbraune Häute auf niedrigen Pfosten, Mattenwand im Halbkreis"""
    n = 12
    with k.at(p, ry):
        U = [(math.sin(i / n * TAU), math.cos(i / n * TAU)) for i in range(n)]; f = lambda i: h * (.52 + .07 * (i % 2))
        for i in range(n):
            j = (i + 1) % n; (x, z), (u, v) = U[i], U[j]; c = T if i % 3 == 0 else (LD, LD2)[i % 2]; A, B, C, D, E = (x * r, f(i), z * r), (u * r, f(j), v * r), (u * r * .5, h * .9, v * r * .5), (x * r * .5, h * .9, z * r * .5), (0, h, 0)
            k.add([A, B, C, D, E], [(0, 1, 2, 3), (3, 2, 1, 0), (3, 2, 4), (4, 2, 3)], c, mt(c), jit=.05); i % 2 and k.rod(HO, (x * r * .97, 0, z * r * .97), (x * r * .97, f(i) + .05, z * r * .97), .018, 4)
            if v + z < .9: k.add([(x * r * .93, 0, z * r * .93), (u * r * .93, 0, v * r * .93), (u * r * .93, h * .5, v * r * .93), (x * r * .93, h * .5, z * r * .93)], [(0, 1, 2, 3), (3, 2, 1, 0)], (SCH, SCH2)[i % 2], jit=.04); k.add([(x * r * .94, h * .2, z * r * .94), (u * r * .94, h * .2, v * r * .94), (u * r * .94, h * .28, v * r * .94), (x * r * .94, h * .28, z * r * .94)], [(0, 1, 2, 3)], ROT, jit=.02)
        k.rod(HO, (0, 0, 0), (0, h + .04, 0), .024, 5); teppich(k, (0, 0, .1), r * 1.1, r * .7)
def trocken(k, a, b, h=.32, d=.2):
    """Trockenmauer aus Bruchstein"""
    L = math.dist(a, b); r = -math.atan2(b[1] - a[1], b[0] - a[0]); n = max(2, round(L / .27))
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), r):
        for j in range(2):
            for i in range(n - j): bx(k, mix(ST_, k.pick((ST2, R4, KA2)), k.R(0, .55)), (-L / 2 + L * (i + .5 + j * .5) / n, h * .5 * j, k.R(-.015, .015)), (L / n * .97, h * k.R(.46, .56), d * (1 - .12 * j)), (0, k.R(-.06, .06), 0))
def mauer(k, a, b, h=.7, d=.22, c=R1, kr=True, band=None, s=.15):
    L = math.dist(a, b); r = -math.atan2(b[1] - a[1], b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), r):
        bx(k, R3, (0, 0, 0), (L + .02, .09, d + .06)); bx(k, c, (0, 0, 0), (L, h, d)); [bx(k, tint(c, .85), (0, y, 0), (L + .006, .016, d + .008), ohne=(0, 1)) for y in [.27 + .27 * i for i in range(int((h - .3) / .27) + 1)]]
        for q in 'vh':
            with seite(k, q, L, d, L, d, h): reihe(k, 'zick', L * .96, h - .14, .09)
        bx(k, band or tint(c, 1.07), (0, h, 0), (L + .01, .035, d + .04)); kr and krone(k, L, d + .02, h + .035, c, s, 'v', 0)
def fhuf(w, h): return hufP(w, h, 10)
def portal(k, p, w=1.3, h=1.6, d=.45, ow=.62, oh=.98, ry=0, c=R1, kr=True, tief=True, dach=False):
    """Torbau mit Hufeisenbogen, zwei Bogenrahmen, Rautenfries darüber"""
    with k.at(p, ry):
        bogenwand(k, (0, 0, 0), w, h, d, fhuf(ow, oh), c, rand=KA); [bx(k, R3, (e * (w / 2 + ow * .41) / 2, 0, 0), (w / 2 - ow * .41 + .04, .1, d + .05)) for e in (1, -1)]; r = ow / 2; y = oh - r
        for q, cc in ((1.32, T), (1.62, MU)):
            A = [math.radians(200 - 220 * i / 11) for i in range(12)]; [pol(k, cc, [(math.cos(a) * r * q, y + math.sin(a) * r * q), (math.cos(b) * r * q, y + math.sin(b) * r * q), (math.cos(b) * r * (q + .17), y + math.sin(b) * r * (q + .17)), (math.cos(a) * r * (q + .17), y + math.sin(a) * r * (q + .17))], d / 2 + .012) for a, b in zip(A, A[1:])]
        with k.at((0, 0, d / 2)): reihe(k, 'raute', w * .9, h - .27, .2, c2=T)
        with k.at((0, 0, -d / 2), PI): reihe(k, 'raute', w * .9, h - .27, .2, c2=T)
        bx(k, tint(c, 1.07), (0, h, 0), (w + .05, .06, d + .05), ohne=())
        if kr: krone(k, w + .02, d + .03, h + .06, c, .16, 'vh', 1.4)
        if dach: gdach(k, (0, h + .1, 0), w, d, .32, over=.1)
        if tief: pol(k, DUNK, fhuf(ow, oh), -d / 2 + .02); tuer(k, (0, 0, -d / 2 + .02), ow * .5, oh * .62)
def sebka(k, w, h, y, n=3, m=4, c=MU):
    """Rautennetz der hohen Türme"""
    q, u = w / n, h / m
    for j in range(m):
        for i in range(n - j % 2): x = -w / 2 + q * (i + .5 + .5 * (j % 2)); yy = y + u * (j + .5); rau(k, c, x, yy, q * .44, u * .62, .012); rau(k, R4, x, yy, q * .24, u * .34, .018)
def hochturm(k, p, w=.95, h=3.3, laterne=True, n=3, m=4, dach=True):
    """Hoher Vierkantturm: Fenster im Hufeisenbogen, Rautennetz, Kachelband, Laternenaufsatz mit grünem Zeltdach"""
    with k.at(p):
        bx(k, R1, (0, 0, 0), (w, h, w)); bx(k, R3, (0, 0, 0), (w + .08, .14, w + .08)); [bx(k, tint(R1, .85), (0, .32 + .3 * i, 0), (w + .008, .016, w + .008), ohne=(0, 1)) for i in range(int(h * .4 / .3))]; bx(k, GZ, (0, h - .17, 0), (w + .03, .12, w + .03), ohne=()); bx(k, T, (0, h * .47, 0), (w + .03, .07, w + .03), ohne=())
        for q in 'vhlr':
            with seite(k, q, w, w, w, w, h): sebka(k, w * .84, h * .33, h * .54, n, m); fen(k, (0, h * .28, .0), w * .2, h * .1, art=1); [rau(k, KA, -w / 2 + w * (i + .5) / 5, h - .11, w * .07, .045, .02) for i in range(5)]
        bx(k, KA, (0, h, 0), (w + .06, .04, w + .06), ohne=()); bx(k, DA, (0, h + .035, 0), (w - .1, .012, w - .1)); krone(k, w + .04, w + .04, h + .04, R1, w * .17)
        if laterne:
            u = w * .5; b = h * .19; bx(k, R1, (0, h + .03, 0), (u, b, u)); bx(k, T, (0, h + b - .05, 0), (u + .03, .05, u + .03), ohne=())
            for q in 'vhlr':
                with seite(k, q, u, u, u, u, h): fen(k, (0, h + b * .3, 0), u * .34, b * .45, art=1)
            gdach(k, (0, h + b + .06, 0), u, u, u * .7, over=.07, knauf=1.1)
def arkade(k, p, w, h, d, n, ry=0, c=R1, dach=True, tiefe=.62, o=.72, tuecher=False):
    """Bogengang aus Hufeisenbögen mit grünem Pultdach nach hinten"""
    q = w / n
    with k.at(p, ry):
        [bogenwand(k, (-w / 2 + q * (i + .5), 0, 0), q, h, d, fhuf(q * o, h * .8), c, 0, ((-1,) if i == 0 else ()) + ((1,) if i == n - 1 else ()), True, KA) for i in range(n)]; [bx(k, KA, (-w / 2 + q * i, 0, 0), (q * (1 - o) * .9, .1, d + .04)) for i in range(1, n)]
        with k.at((0, 0, d / 2)): reihe(k, 'raute', w * .97, h - .14, .12, c2=T)
        if dach:
            m = round(w / .13) | 1; W = w + .14; y1, z0, z1 = h + .3, d / 2 + .12, -tiefe
            for i in range(m): a, b = -W / 2 + W * i / m, -W / 2 + W * (i + 1) / m; k.add([(a, h + .04, z0), (b, h + .04, z0), (b, y1, z1), (a, y1, z1)], [(0, 1, 2, 3), (3, 2, 1, 0)], (GZ, GZ3)[i % 2], jit=.04)
            bx(k, GZ2, (0, h, z0 - .015), (W, .05, .05), ohne=()); bx(k, GZ2, (0, y1 - .03, z1 + .01), (W, .06, .06), ohne=())
            for e in (1, -1): k.add([(e * w / 2, h, d / 2), (e * w / 2, h, z1 + .02), (e * w / 2, y1 - .02, z1 + .02), (e * w / 2, h + .06, d / 2)], [(0, 1, 2, 3), (3, 2, 1, 0)], c)
        if tuecher: [behang(k, (-w / 2 + q * i, h * .74, d / 2), .2, .4, 0, (T, ROT)[i % 2], (ROT, T)[i % 2]) for i in range(1, n)]
def segel(k, p, w=1., d=.7, h=.85, ry=0, c=T, c2=KA):
    """Schattendach: gestreifte Webbahn auf krummen Palmstangen"""
    with k.at(p, ry): [k.rod(HO, (x * w / 2, 0, z * d / 2), (x * w / 2 * .96, h - (.16 if z > 0 else 0), z * d / 2), .024, 4) for x in (1, -1) for z in (1, -1)]; awn(k, (0, h + .01, -d / 2), w * 1.1, d * 1.12, .19, 5, c, c2, 0, mt(c), mt(c2))
def matte(k, p, w, d, h, ry=0, vorn=.14, tw=True):
    """Dach aus Palmwedeln und Matten"""
    with k.at(p, ry):
        k.add([(-w / 2, h, -d / 2), (w / 2, h, -d / 2), (w / 2, h - vorn, d / 2), (-w / 2, h - vorn, d / 2)], [(3, 2, 1, 0), (0, 1, 2, 3)], SCH2); n = round(w / .24); [k.rod((SCH, 0x8f9a4c, SCH2)[i % 3], (-w / 2 + w * (i + .5) / n, h + .03, -d / 2 - .06), (-w / 2 + w * (i + .5) / n + k.R(-.05, .05), h - vorn + .03, d / 2 + .12), .05, 4, .4) for i in range(n)]
        [k.rod(HO, (x * w / 2 * .92, 0, z * d / 2 * .9), (x * w / 2 * .92, h - (vorn if z > 0 else 0), z * d / 2 * .9), .035, 5) for x in ((1, -1) if w < 2.2 else (1, .33, -.33, -1)) for z in (1, -1)]; tw and tuch(k, (0, h - vorn, d / 2), w * .94, .15, 0, T, KA, max(5, round(w / .28) | 1))
# ---------- Beiwerk ----------
def be(k, p, ry=0, c=T, s=1., tb=KA):
    """Zierfigur mit Gesichtsschleier und losem Tuchende"""
    x, y, z = p; leute(k, p, ry, c, HAUT, s); lat(k, [(.075, .32), (.06, .4)], tb, 7, p, s=s, cap=False); lat(k, [(.062, .425), (.082, .45), (.07, .49), (.02, .51)], tb, 7, p, s=s)
def kam(k, p, ry=0, s=1., c=0xd8b484): nag(k, p, ry, c, s, True, 0x8a6238, 'camel')
def ziege(k, p, ry=0, c=0x3a2f2a, s=.5): nag(k, p, ry, c, s, False, tint(c, .7), 'pony')
def krug(k, p, s=1.): topf(k, p, s, 0xc4703e, 0xe09a5e, 1)
def salz(k, p, n=4, ry=0):
    with k.at(p, ry): [bx(k, (WE, 0xe4ddd4)[i % 2], (k.R(-.02, .02), i * .055, 0), (.42, .05, .24), (0, k.R(-.08, .08), 0)) for i in range(n)]
def argan(k, p, s=1., ziegen=0):
    """Arganbaum mit breiter Krone, in dem Ziegen klettern"""
    with k.at(p, 0, s):
        k.tube(0x7c6048, [(0, -.04, 0), (.05, .3, .02), (-.02, .62, 0)], [.12, .09, .07], 6); [k.rod(0x7c6048, (0, .5, 0), (math.cos(a) * .36, .86, math.sin(a) * .36), .04, 4, .6) for a in (.4, 2.5, 4.6)]
        [k.blob(mix(0x6f8a3e, 0x93a552, k.R()), (math.cos(a) * r, y, math.sin(a) * r), (.34, .2, .34), 0, .12) for a, r, y in ((.4, .38, .92), (1.7, .4, .98), (2.9, .4, .9), (4.2, .42, .97), (5.4, .36, .94), (0, 0, 1.12))]
        for i in range(ziegen): a = .9 + i * 2.6; ziege(k, (math.cos(a) * .3, 1.04, math.sin(a) * .3), a, (0x3a2f2a, 0xe6dccb)[i % 2], .42)
def lampe(k, p, h=.85):
    """Laterne aus durchbrochenem Messing an krummer Stange"""
    x, y, z = p; k.rod(HOD, p, (x, y + h, z), .022, 5); lat(k, [(.02, 0), (.07, .05), (.07, .12), (.02, .19)], [GOLD, GLOW, GOLD], 6, (x, y + h, z), cap=False); k.ball(GLOW, (x, y + h + .085, z), .056, 0, m='g'); k.ball(GOLD, (x, y + h + .2, z), .022, 0)
def fahne(k, p, h=1.6): mast(k, p, h, .6, .42)
def lschild(k, p, ry=0, rx=-.12, h=.52, c=KA):
    """Hoher weißer Lederschild, unten breiter, in der Mitte tailliert"""
    O = [(-.32, 0), (.32, 0), (.36, .08), (.28, .5), (.31, .92), (.24, 1), (-.24, 1), (-.31, .92), (-.28, .5), (-.36, .08)]
    with k.at(p, ry, 1, rx): pol(k, LD, [(x * h * 1.08, y * h * 1.05 - .012) for x, y in O], 0); pol(k, c, [(x * h, y * h) for x, y in O], .01); rau(k, T, 0, h * .56, h * .13, h * .24, .018); [pol(k, ROT, [(-h * .2, h * y), (h * .2, h * y), (h * .2, h * (y + .04)), (-h * .2, h * (y + .04))], .016) for y in (.16, .86)]
    with k.at(p, ry + PI, 1, -rx): pol(k, LD2, [(x * h * 1.08, y * h * 1.05 - .012) for x, y in O], .002)
def wasserb(k, p, w=1., d=1., strahl=True):
    """Rechteckiges Becken in grünen Kacheln"""
    x, _, z = p; bx(k, GZ, (x, 0, z), (w + .2, .1, d + .2)); [bx(k, KA, (x, .1, z + e * (d / 2 + .05)), (w + .22, .03, .11)) for e in (1, -1)]; [bx(k, KA, (x + e * (w / 2 + .05), .1, z), (.11, .03, d)) for e in (1, -1)]; bx(k, 0x3f9fb0, (x, .08, z), (w, .03, d)); bx(k, 0x86d4d8, (x, .1, z), (w * .55, .014, d * .5)); strahl and (lat(k, [(.05, .1), (.035, .24), (.11, .3), (.09, .31)], KA, 8, (x, 0, z), cap=0x86d4d8), k.cone(0xc9f0f0, (x, .31, z), .032, .16, 5))
def rinne(k, a, b, w=.15):
    L = math.dist(a, b); r = -math.atan2(b[1] - a[1], b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), r): bx(k, 0x3f9fb0, (0, .04, 0), (L, .045, w)); [bx(k, R4, (0, 0, e * (w / 2 + .035)), (L, .1, .07)) for e in (1, -1)]
def garten(k, p, w=1., d=.5, ry=0): beet(k, p, w, d, max(3, round(w / .22)), ry, (0x7fae4a, 0xd9604a, 0x6a9a44, 0xe07ab0, 0x9cb85a), R2)
def bude(k, p, art=0, ry=0):
    """Stand im Suk: Gewürzkegel, Teppiche, Datteln und Oliven, Silber und Leder"""
    with k.at(p, ry):
        segel(k, (0, 0, 0), .95, .66, .92, 0, (T, T, ROT, T)[art], KA); bx(k, HO, (0, .24, .12), (.88, .05, .38)); [bx(k, HO2, (x, 0, .12), (.05, .24, .32)) for x in (-.38, .38)]
        if art == 0: [(lat(k, [(.1, .29), (.115, .33)], SCH2, 7, (x, 0, z), cap=c), k.cone(c, (x, .33, z), .095, .15, 7)) for x, z, c in ((-.31, .12, 0xd9702a), (-.1, .12, GE), (.11, .12, ROT), (.32, .12, 0x6f8a3e))]
        elif art == 1: behang(k, (-.24, .72, -.3), .36, .5, 0, T, ROT); behang(k, (.22, .72, -.3), .36, .5, 0, ROT, T); [k.rod(c, (x, .33, -.02), (x, .33, .27), .05, 7, m=mt(c)) for x, c in ((-.3, ROT), (-.17, T), (-.04, IND), (.09, GE), (.22, T))]
        elif art == 2: [korb(k, (x, .29, .12), .95, c) for x, c in ((-.29, 0x6a3a1c), (0, 0x5a6a2c), (.29, 0xc4602a))]
        else: [lat(k, [(.03, 0), (.07, .04), (.05, .1), (.02, .15)], c, 6, (x, .29, .12)) for x, c in ((-.3, 0xc9ced6), (-.12, GOLD), (.3, 0xc9ced6))]; pol(k, LD, [(.02, .3), (.2, .3), (.17, .5), (.05, .5)], .1); k.ball(GLOW, (0, .7, .2), .04, 0, m='g')
        be(k, (.05, 0, -.14), 0, (IND, 0x7a4a2a, IND, 0x5a3a2a)[art], .95, (KA, T, KA, T)[art])
def farbbottich(k, p, c, r=.2): lat(k, [(r * 1.25, 0), (r * 1.2, .2), (r * .95, .2), (r * .95, .16)], [R2, KA2, R3], 9, p, cap=c)
def webstuhl(k, p, ry=0, w=.8):
    """Stehender Webstuhl mit angefangenem Teppich"""
    with k.at(p, ry): [k.rod(HO2, (e * w / 2, 0, 0), (e * w / 2, .95, 0), .028, 5) for e in (1, -1)]; [k.rod(HO, (-w / 2 - .06, y, 0), (w / 2 + .06, y, 0), .025, 5) for y in (.14, .92)]; pol(k, KA, [(-w * .42, .5), (w * .42, .5), (w * .42, .9), (-w * .42, .9)], 0); behang(k, (0, .55, 0), w * .84, .4)
    with k.at(p, ry + PI): pol(k, KA2, [(-w * .42, .16), (w * .42, .16), (w * .42, .9), (-w * .42, .9)], .004)
def klappen(k, w, y0, n, m, dh=.42, z=0., tief=.09):
    """Speicherkammern: m Reihen kleiner Holztüren übereinander, gekalkte Laibung, vorstehende Steinplatten als Tritte"""
    q = w / n
    for j in range(m):
        y = y0 + j * dh; bx(k, HOD, (0, y + dh - .055, z + .012), (w, .025, .03), ohne=(3,))
        for i in range(n):
            x = -w / 2 + q * (i + .5); a = min(.105, q * .3); H = dh * .62; c = k.pick((HO, HO2, T, HO, 0xb07a44, T, HO2)); pol(k, KA, [(x - a * 1.5, y + .02), (x + a * 1.5, y + .02), (x + a * 1.3, y + H + .055), (x - a * 1.3, y + H + .055)], z + .012); pol(k, c, [(x - a, y + .035), (x + a, y + .035), (x + a, y + .035 + H * .9), (x - a, y + .035 + H * .9)], z + .02); rau(k, HOD if c != HO2 else GE, x, y + .035 + H * .48, a * .45, H * .2, z + .026)
            bx(k, mix(ST_, KA2, k.R(0, .6)), (x, y - .012, z + tief / 2), (a * 2.7, .03, tief), ohne=(3,)); j and bx(k, ST2, (x + q * .5 * (1 if i < n - 1 else -1), y - dh * .45, z + tief * .4), (.09, .03, tief * .8), ohne=(3,))
# ====================================================================== Haupthallen (4 × 4)
def hall_0_43(k):                                                       # Lager der Stammesältesten: großes schwarzes Zelt, Lederzelt, erster Lehmturm, Trockenmauer, Kamele
    bod(k, 5.85, 5.85, GND); zelt(k, (.15, 0, -.45), 3.3, 2.0, 1.35); turm(k, (-1.95, 0, -1.95), 1.05, 1.95); lederzelt(k, (1.95, 0, -1.85), .72, .85); [trocken(k, a, b) for a, b in (((-2.6, -1.1), (-2.65, .6)), ((-2.65, .7), (-2.1, 1.9)), ((-2.0, 2.0), (-.95, 2.45)), ((.95, 2.45), (2.0, 2.0)), ((2.1, 1.9), (2.65, .7)), ((2.65, .6), (2.6, -.9)), ((-1.2, -2.6), (1.2, -2.6)))]
    [palm(k, (x, 0, z), s) for x, z, s in ((2.15, -.7, 1.2), (-2.2, .1, 1.2), (.3, -2.25, 1.2), (.95, -2.35, .95))]; kam(k, (-1.75, 0, 1.0), .7, 1.05, 0xe6d2ae); kam(k, (-1.15, 0, 1.6), 1.1, .95); wasserb(k, (1.85, 0, .85), .55, .45, False); rinne(k, (2.25, .85), (2.6, .85), .1)
    feuerstelle(k, (-.1, 0, 1.2), 1.2); teppich(k, (.6, 0, 1.3), .85, .5, .15); [ziege(k, (x, 0, z), r, c) for x, z, r, c in ((1.35, 1.6, -.6, 0x3a2f2a), (1.7, 1.45, .4, 0xe6dccb))]; [krug(k, (x, 0, z), 1.) for x, z in ((1.35, .7), (1.38, .95))]; salz(k, (-.65, 0, 1.95), 4, .3); be(k, (.55, .02, 1.28), -.4); be(k, (-.55, 0, 1.05), .6, IND); [fahne(k, (e * .95, 0, 2.2), 1.9) for e in (1, -1)]; k.mark('spots', (0, 0, 2.4), PI)
def hall_1_43(k):                                                       # Kasbah: Wohnburg mit vier geböschten Ecktürmen, Hof mit Stufenzinnen, Teppiche an der Front
    bod(k, 5.85, 5.85, GND); lehm(k, (0, 0, -1.55), 3.0, 1.5, 1.7, 0, R1, .1, 'krone', T, hint=0); [turm(k, (e * 1.6, 0, z), 1.08, h) for e in (1, -1) for z, h in ((-.85, 2.3), (-2.2, 2.65))]; portal(k, (0, 0, -.62), 1.15, 1.42, .3, .58, .92)
    [behang(k, (e * .85, 1.08, -.72), .36, .62) for e in (1, -1)]; lehm(k, (0, 1.5, -1.75), 1.3, .62, .9, 0, R1, .05, 'krone', s=.13); [fen(k, (x, 1.72, -1.31), .13, .2) for x in (-.3, .3)]; [fen(k, (x, .75, -2.36), .13, .2, PI) for x in (-.6, 0, .6)]
    [mauer(k, a, b, .55, .2) for a, b in (((-2.6, -.2), (-2.6, 2.2)), ((2.6, 2.2), (2.6, -.2)), ((-2.6, 2.2), (-.85, 2.2)), ((.85, 2.2), (2.6, 2.2)))]; [turm(k, (e * .85, 0, 2.2), .5, 1.0, fe=False, reihen=('raute',), s=.1) for e in (1, -1)]
    segel(k, (-1.75, 0, .55), 1.1, .8, .95); teppich(k, (-1.75, 0, .55), .85, .5); argan(k, (1.8, 0, 1.25), 1.0, 1); palm(k, (-2.05, 0, 1.6), 1.2); [garten(k, (1.75, 0, .2), .9, .42)]; rinne(k, (1.15, .3), (1.15, 1.6)); kam(k, (-.9, 0, 1.4), .8, 1., 0xe6d2ae); be(k, (.45, 0, .5), .3); be(k, (-1.75, .04, .5), .2, IND); [krug(k, (x, 0, z), 1.1) for x, z in ((.95, -.2), (1.15, -.1))]; [fahne(k, (e * 1.25, 0, 2.6), 1.7) for e in (1, -1)]; k.mark('spots', (0, 0, 2.6), PI)
def hall_2_43(k):                                                       # Palast der roten Stadt: hoher Turm mit Rautennetz, Thronpavillon unter grünen Ziegeln, Prunktor mit Hufeisenbogen, Wasserhof
    bod(k, 5.9, 5.9, GND, 22); pfl(k, (0, 0, .75), 3.6, 2.7, KA2, 0xc79a76, .45); lehm(k, (.35, 0, -1.7), 3.3, 1.3, 1.6, 0, R1, .06, 'krone', T, hint=0); lehm(k, (.35, 1.3, -1.75), 1.75, .62, 1.15, 0, R1, .03, None, GZ); gdach(k, (.35, 1.98, -1.75), 1.75, 1.15, .62); [fen(k, (.35 + x, 1.45, -1.17), .16, .28, art=1) for x in (-.55, 0, .55)]; [fen(k, (.35 + x, 1.45, -2.335), .16, .28, PI, art=1) for x in (-.55, 0, .55)]
    portal(k, (.35, 0, -.8), 1.3, 1.62, .3, .68, 1.08); [behang(k, (.35 + e * 1.05, 1.0, -.88), .42, .7) for e in (1, -1)]; [fen(k, (.35 + x, .6, -2.49), .15, .24, PI) for x in (-1.1, 0, 1.1)]; hochturm(k, (-2.05, 0, -1.8), 1.02, 3.3); turm(k, (2.25, 0, -1.9), 1.0, 2.35)
    for e in (1, -1): arkade(k, (e * 2.05, 0, .55), 1.9, .78, .14, 3, -e * PI / 2, tiefe=.52); bx(k, R1, (e * 2.62, 0, .55), (.14, 1.03, 1.94)); bx(k, R3, (e * 2.62, 0, .55), (.2, .09, 1.98))
    [mauer(k, a, b, .85, .22) for a, b in (((-2.62, 2.35), (-.95, 2.35)), ((.95, 2.35), (2.62, 2.35)), ((-2.62, 1.5), (-2.62, 2.35)), ((2.62, 2.35), (2.62, 1.5)))]; portal(k, (0, 0, 2.35), 1.3, 1.45, .36, .8, 1.02, tief=False, dach=True, kr=False); [turm(k, (e * .92, 0, 2.35), .62, 1.55, reihen=('raute', 'zick'), fe=False) for e in (1, -1)]
    wasserb(k, (0, 0, .8), .85, 1.25); [garten(k, (e * 1.05, 0, .8), .5, 1.2) for e in (1, -1)]; [palm(k, (e * 1.6, 0, 1.85), 1.05) for e in (1, -1)]; [lampe(k, (e * .6, 0, 1.75)) for e in (1, -1)]; be(k, (.8, 0, -.25), 0); be(k, (-.4, 0, -.3), .4, IND); [fahne(k, (e * 1.55, 0, 2.62), 1.9) for e in (1, -1)]; k.mark('spots', (0, 0, 2.8), PI)
# ====================================================================== Wohnhäuser (2 × 2)
def dachgut(k, p):
    x, y, z = p; bx(k, SCH, (x, y, z), (.46, .02, .32)); [k.ball(c, (x + u, y + .03, z + v), .038, 0) for u, v, c in ((-.13, -.06, 0x7a3a1c), (0, .06, 0xc4602a), (.13, -.04, 0x7a3a1c), (.05, -.08, GE), (-.08, .08, 0x7a3a1c))]
def fhome_43_0(k):                                                      # a: Haus aus Bruchstein und Lehm am Hang, zwei Stufen, Datteln auf dem Dach
    bod(k, 2.85, 2.85, GND); lehm(k, (-.25, 0, -.5), 1.55, .78, 1.05, 0, R1, .08); lehm(k, (.35, 0, -.95), 1.05, 1.15, .7, 0, R2, .06, muster='vlr'); bx(k, HO, (-.3, .5, .04), (.44, .06, .07)); pol(k, DUNK, [(-.44, .06), (-.16, .06), (-.16, .5), (-.44, .5)], .037); tuch(k, (-.3, .5, .05), .26, .36, 0, T, KA, 3); fen(k, (.22, .3, .0), .13, .17); ladder(k, (-.85, 0, .25), (-.75, .85, -.15)); fen(k, (.35, .5, -1.285), .13, .2, PI); dachgut(k, (-.55, .8, -.55)); behang(k, (.35, 1.0, -.585), .36, .22)
    trocken(k, (-1.25, .95), (-.4, 1.2), .24, .16); trocken(k, (.75, 1.1), (1.2, .5), .24, .16); palm(k, (1.05, 0, -.1), 1.0); [krug(k, (x, 0, z), 1.) for x, z in ((.45, .3), (.62, .42))]; ziege(k, (.2, 0, .8), -.8); fahne(k, (-1.15, 0, .55), 1.2)
def fhome_43_0_b(k):                                                    # b: schwarzes Zelt mit Ziegen und Webstuhl
    bod(k, 2.85, 2.85, GND); zelt(k, (0, 0, -.45), 2.1, 1.35, 1.0); webstuhl(k, (.85, 0, .7), -.5, .55); ziege(k, (-.75, 0, .85), .8, 0x3a2f2a, .52); ziege(k, (-.4, 0, 1.1), .4, 0xe6dccb, .48); feuerstelle(k, (.15, 0, .85)); krug(k, (-.95, 0, .35), .9); palm(k, (-1.1, 0, -1.0), 1.0); fahne(k, (1.2, 0, .1), 1.2)
def fhome_43_0_c(k):                                                    # c: Lederzelt der Imuhagh, Kamel, Salzplatten
    bod(k, 2.85, 2.85, GND); lederzelt(k, (-.25, 0, -.4), .88, .95); kam(k, (.85, 0, .45), -.7, 1., 0xe6d2ae); salz(k, (.35, 0, 1.05), 4, .2); [lschild(k, (-1.12, .06, .3), .5, -.25, .44)]; feuerstelle(k, (-.35, 0, .95)); be(k, (-.8, 0, .85), .8, IND); [k.rod(HO, (1.0 + x, 0, -.8 + z), (1.0, .62, -.8), .02, 4) for x, z in ((.18, 0), (-.12, .16), (-.12, -.16))]; k.ball(LD, (1.0, .4, -.8), (.1, .15, .1), 0); fahne(k, (1.2, 0, 1.0), 1.2)
def fhome_43_1(k):                                                      # a: Lehmhaus mit Musterturm und Dachterrasse
    bod(k, 2.9, 2.9, GND); lehm(k, (-.25, 0, -.55), 1.65, .95, 1.15, 0, R1, .07, 'krone', T, s=.12); turm(k, (.8, 0, -.7), .82, 1.75); tuer(k, (-.45, 0, .02), .3, .56); fen(k, (.1, .4, .0), .13, .2); behang(k, (-.95, .82, .0), .24, .46); segel(k, (-.63, .96, -.6), .66, .6, .5); dachgut(k, (.05, .98, -.85)); garten(k, (.55, 0, .75), .75, .4); argan(k, (-1.0, 0, .85), .75); krug(k, (.05, 0, .3), 1.); trocken(k, (.2, 1.25), (1.15, 1.2), .2, .14); fahne(k, (1.25, 0, .3), 1.4)
def fhome_43_1_b(k):                                                    # b: Haus der Weberinnen: Teppiche an Wand und Leine, Webstuhl, Färbertöpfe
    bod(k, 2.9, 2.9, GND); lehm(k, (0, 0, -.7), 1.95, 1.0, .95, 0, R1, .07, 'flach', T, hint=2); [turm(k, (e * .92, 0, -1.0), .52, 1.35, reihen=('raute', 'zick'), fe=False) for e in (1, -1)]; tuer(k, (0, 0, -.225), .28, .56); behang(k, (-.58, .9, -.24), .46, .72); behang(k, (.58, .9, -.24), .46, .72, 0, ROT, T); webstuhl(k, (-.8, 0, .6), .35, .7)
    [k.rod(HO, (x, 0, .95), (x, .72, .95), .022, 4) for x in (.15, 1.15)]; k.rod(ROPE, (.15, .7, .95), (1.15, .7, .95), .01, 3); [behang(k, (.4 + i * .48, .68, .95), .36, .45, 0, (T, IND)[i], (ROT, T)[i]) for i in range(2)]; [behang(k, (.4 + i * .48, .68, .95), .36, .45, PI, T, ROT) for i in range(2)]; [farbbottich(k, (x, 0, z), c, .13) for x, z, c in ((.45, .35, IND), (.8, .4, ROT), (.15, .4, GE))]; be(k, (-.55, 0, .9), 2.8, T); fahne(k, (-1.25, 0, .1), 1.4)
def fhome_43_1_c(k):                                                    # c: Hofhaus: Mauer mit Stufenzinnen, Hufeisentor, Feigenbaum, Kornmühle
    bod(k, 2.9, 2.9, GND); lehm(k, (.2, 0, -.85), 1.9, .95, .75, 0, R1, .06, 'flach'); lehm(k, (-.65, 0, -.86), .85, 1.5, .85, 0, R2, .07, 'krone', T, s=.12); fen(k, (-.65, .85, -.455), .14, .22); [mauer(k, a, b, .42, .14, s=.11) for a, b in (((-1.1, -.35), (-1.1, 1.05)), ((1.15, 1.05), (1.15, -.45)), ((-1.1, 1.05), (-.35, 1.05)), ((.35, 1.05), (1.15, 1.05)))]
    portal(k, (0, 0, 1.05), .74, .9, .2, .42, .62, tief=False); tuer(k, (.3, 0, -.475), .28, .54); behang(k, (.8, .84, -.49), .3, .5); argan(k, (.7, 0, .4), .72); teppich(k, (-.55, 0, .3), .6, .4); lat(k, [(.17, 0), (.16, .1), (.12, .1), (.12, .19)], [ST_, ST2, ST_], 9, (-.05, 0, .1), cap=KA2); k.rod(HO, (.05, .19, .1), (.05, .33, .1), .014, 4); fahne(k, (-1.3, 0, -.15), 1.4)
def fhome_43_2(k):                                                      # a: kleine Kasbah mit vier Türmen
    bod(k, 2.95, 2.95, GND); lehm(k, (0, 0, -.45), 1.65, 1.3, 1.35, 0, R1, .06, 'krone', T, s=.12, hint=1); [turm(k, (e * .85, 0, z), .66, h) for e in (1, -1) for z, h in ((.1, 1.7), (-1.0, 1.95))]; portal(k, (0, 0, .28), .78, 1.12, .2, .42, .7, kr=False)
    lehm(k, (0, 1.3, -.6), .72, .42, .6, 0, R1, .03, 'flach', muster='v'); fen(k, (0, 1.42, -.305), .12, .18); garten(k, (.85, 0, .85), .65, .36); palm(k, (-1.1, 0, .85), 1.1); [krug(k, (x, 0, .75), 1.) for x in (-.55, -.4)]; lampe(k, (.42, 0, 1.15), .7); be(k, (0, 0, .85), 0); fahne(k, (1.25, 0, 1.15), 1.4)
def fhome_43_2_b(k):                                                    # b: Stadthaus unter grünem Ziegeldach, Arkade, Wasserhof
    bod(k, 2.95, 2.95, GND); lehm(k, (0, 0, -.85), 2.15, 1.45, .95, 0, R1, .03, None, T, hint=0); gdach(k, (0, 1.51, -.85), 2.13, .93, .46); [fen(k, (x, .98, -.375), .16, .27, art=1) for x in (-.65, 0, .65)]; [fen(k, (x, .7, -1.325), .15, .24, PI, art=1) for x in (-.6, .6)]; arkade(k, (0, 0, .12), 2.15, .62, .12, 4, tiefe=.44); wasserb(k, (0, 0, .82), .7, .42); pfl(k, (0, 0, .82), 2.1, .95, KA2, 0xc79a76); [garten(k, (e * .85, 0, .85), .45, .42) for e in (1, -1)]; palm(k, (1.2, 0, .45), .95); lampe(k, (-.5, 0, 1.2), .7); fahne(k, (-1.3, 0, .55), 1.5)
def fhome_43_2_c(k):                                                    # c: Haus des Karawanenführers: hoher Musterturm, Lagerhalle, Kamel, Salz und Ballen
    bod(k, 2.95, 2.95, GND); turm(k, (-.7, 0, -.7), 1.02, 2.25); lehm(k, (.55, 0, -.75), 1.4, 1.1, 1.0, 0, R2, .06, 'krone', T, s=.12); tuer(k, (.35, 0, -.25), .32, .6); behang(k, (.95, .84, -.25), .34, .58); segel(k, (.45, 1.1, -.85), .8, .55, .5); kam(k, (.6, 0, .75), -.9, 1., 0xe6d2ae); [ballen(k, (x, 0, z), 1.) for x, z in ((-.35, .55), (-.6, .7))]; salz(k, (-.45, 0, 1.1), 5, .2); [krug(k, (x, 0, z), 1.) for x, z in ((-1.1, .25), (-1.15, .45))]; be(k, (.0, 0, .9), .7, IND); palm(k, (1.2, 0, .1), 1.05); fahne(k, (-1.25, 0, .95), 1.5)
# ====================================================================== Volksbau: Speicherburg (Agadir)
def uniq_43(k):                                                         # Agadir: Hof zwischen drei Speicherflügeln, vier Reihen kleiner Türen übereinander, vier Ecktürme, Tritte und Leitern
    bod(k, 4.45, 4.45, GND, 22); H, Z = 1.86, -1.35; lehm(k, (0, 0, Z), 3.2, H, .95, 0, R1, .03, 'krone', None, 'hlr', s=.15, hint=0)
    with k.at((0, 0, Z)), seite(k, 'v', 3.2, .95, 3.17, .92, H): klappen(k, 2.5, .1, 7, 4, .41)
    with k.at((0, 0, Z)), seite(k, 'h', 3.2, .95, 3.17, .92, H): klappen(k, 2.6, .5, 6, 2, .41)
    for e in (1, -1):
        with k.at((e * 1.55, 0, .02)):
            lehm(k, (0, 0, 0), .72, 1.42, 1.95, 0, R2, .03, 'flach', None, 'v')
            with seite(k, 'l' if e > 0 else 'r', .72, 1.95, .69, 1.92, 1.42): klappen(k, 1.7, .1, 5, 3, .41)
            with seite(k, 'r' if e > 0 else 'l', .72, 1.95, .69, 1.92, 1.42): [fen(k, (x, .75, 0), .1, .14) for x in (-.5, .5)]
    [turm(k, (e * 1.65, 0, -1.55), .92, 2.65) for e in (1, -1)]; [turm(k, (e * 1.62, 0, 1.12), .86, 2.0) for e in (1, -1)]; [mauer(k, a, b, .62, .2) for a, b in (((-1.25, 1.3), (-.5, 1.3)), ((.5, 1.3), (1.25, 1.3)))]; portal(k, (0, 0, 1.3), 1.05, 1.12, .3, .6, .82, tief=False)
    ladder(k, (-.45, 0, -.5), (-.42, 1.2, -.84)); ladder(k, (.98, .0, .3), (1.16, .95, .3)); [krug(k, (x, 0, z), 1.2) for x, z in ((.35, -.6), (.6, -.65))]; [sck(k, (x, 0, z), 1.05) for x, z in ((-.95, -.55), (-.8, -.4), (-1.0, -.35))]; [korb(k, (x, 0, z), 1.2, c) for x, z, c in ((.75, .75, 0x6a3a1c), (.9, .5, 0xc4602a))]
    teppich(k, (-.45, 0, .3), .8, .5, .1); be(k, (-.5, .02, .3), .5, IND, .95); be(k, (.35, 0, .1), PI, T); [behang(k, (e * 1.62, .95, 1.53), .34, .6) for e in (1, -1)]; kam(k, (-1.1, 0, 1.85), 1.3, .85); [fahne(k, (e * .75, 0, 1.85), 1.7) for e in (1, -1)]; k.mark('spots', (0, 0, 1.95), PI)
# ====================================================================== Höfe (3 × 3)
def puppe(k, p, ry=0):
    with k.at(p, ry): k.rod(HO2, (0, 0, 0), (0, .42, 0), .035, 5); lat(k, [(.08, .3), (.13, .42), (.1, .56), (.05, .6)], [SCH, SCH2, SCH], 7); k.ball(SCH, (0, .68, 0), .07, 0); lschild(k, (0, .2, .15), 0, -.1, .36)
def n43_barracks_0(k):                                                  # Aufgebot: schwarzes Zelt, Lehmturm, Lederschilde, Übungsplatz
    bod(k, 4.45, 4.45, GND); zelt(k, (-.85, 0, -1.25), 2.1, 1.35, 1.05); turm(k, (1.35, 0, -1.4), .95, 1.75); sand(k, (0, 0, .75), 2.7, 1.5, 0xcfa27a); [lschild(k, (x, .05, -.55), 0, -.2) for x in (.75, 1.15, 1.55)]; stand_(k, (1.85, 0, .6), -PI / 2, .9, 'spear', 5, HO2); [puppe(k, (x, 0, .75), r) for x, r in ((-.7, .3), (.7, -.3))]; [be(k, (x, 0, 1.35), PI) for x in (-.7, .65)]; trocken(k, (-2.0, -.2), (-2.0, 1.6)); palm(k, (-1.8, 0, .1), 1.05); [fahne(k, (e * 1.6, 0, 1.9), 1.6) for e in (1, -1)]; k.mark('spots', (0, 0, 1.5), PI)
def n43_barracks_1(k):                                                  # Ksar der Krieger: Wehrbau mit zwei hohen Mustertürmen und Hufeisentor
    bod(k, 4.45, 4.45, GND); lehm(k, (0, 0, -1.45), 3.0, 1.25, 1.1, 0, R1, .06, 'krone', T, hint=0); [turm(k, (e * 1.62, 0, -1.4), 1.0, 2.2) for e in (1, -1)]; portal(k, (0, 0, -.85), 1.15, 1.5, .3, .6, .95); [fen(k, (x, .7, -2.015), .13, .2, PI) for x in (-.7, 0, .7)]; [lschild(k, (e * x, .05, -.72), 0, -.18) for e in (1, -1) for x in (.8, 1.12)]; sand(k, (0, 0, .75), 2.6, 1.5, 0xcfa27a); [mauer(k, a, b, .42, .16, s=.12) for a, b in (((-2.05, -.6), (-2.05, 1.5)), ((2.05, 1.5), (2.05, -.6)))]
    stand_(k, (-1.75, 0, .55), PI / 2, .9, 'spear', 5, HO2); stand_(k, (1.75, 0, .55), -PI / 2, .9, 'bow', 4, HO2); [be(k, (x, 0, z), r) for x, z, r in ((-.5, .7, .5), (0, .95, 0), (.5, .7, -.5))]; [fahne(k, (e * 1.9, 0, 1.75), 1.8) for e in (1, -1)]; k.mark('spots', (0, 0, 1.75), PI)
def n43_range_0(k):                                                     # Wurfplatz: Scheiben vor der Trockenmauer, Mattendach, Speerbündel
    bod(k, 4.45, 4.45, GND); [trocken(k, (x, -1.85), (x + 1.3, -1.85), .7, .26) for x in (-2.0, -.65)]; [target(k, (x, 0, -1.4), 0, 1.) for x in (-1.5, -.7, .1)]; lehm(k, (1.35, 0, -1.35), 1.15, .85, 1.05, 0, R2); fen(k, (1.35, .38, -.84), .13, .18); matte(k, (-1.1, 0, 1.0), 1.4, .9, .85); stand_(k, (1.6, 0, .15), -PI / 2, .9, 'spear', 5, HO2); teppich(k, (-1.1, 0, 1.0), .9, .5); [be(k, (x, 0, .2), PI, c) for x, c in ((-.7, T), (.1, IND))]; [krug(k, (x, 0, z), 1.) for x, z in ((1.2, .65), (1.4, .8))]; argan(k, (1.6, 0, 1.35), .9, 1); fahne(k, (.55, 0, 1.75), 1.5); k.mark('spots', (0, 0, 1.7), PI)
def n43_range_1(k):                                                     # Schützenhof: Scheiben unter Stufenzinnen, Musterturm, Arkade unter grünen Ziegeln
    bod(k, 4.45, 4.45, GND); mauer(k, (-2.05, -1.9), (.8, -1.9), .95, .26); [target(k, (x, 0, -1.5), 0, 1.05) for x in (-1.6, -.85, -.1)]; turm(k, (1.4, 0, -1.3), 1.12, 2.35); tuer(k, (1.4, 0, -.79), .28, .52); arkade(k, (-.55, 0, 1.05), 2.7, .85, .16, 4, tiefe=.6); [k.rod(HO, (x, 0, .5), (x, 1.1, .5), .04, 5) for x in (-1.8, -.55, .7)]; [be(k, (x, 0, -.1), PI, c) for x, c in ((-1.5, T), (-.75, IND), (0, T))]; stand_(k, (1.7, 0, .35), -PI / 2, .8, 'bow', 4, HO2); palm(k, (1.75, 0, 1.2), 1.1); [fahne(k, (e * 1.95, 0, 1.85), 1.6) for e in (1, -1)]; k.mark('spots', (0, 0, 1.8), PI)
def n43_stable_0(k):                                                    # Dornhecke und Trockenmauer um den Kamelpferch, Mattendach, Tränke
    bod(k, 4.45, 4.45, GND); lehm(k, (0, 0, -1.95), 3.6, .85, .3, 0, R1, .04, None); matte(k, (0, 0, -1.3), 3.8, 1.25, 1.02); [kam(k, (x, 0, -1.2), r, 1., c) for x, r, c in ((-1.2, .1, 0xe6d2ae), (.0, -.15, 0xcf9f6a), (1.2, .1, 0xf0e4cc))]; [trocken(k, a, b, .34, .2) for a, b in (((-2.0, -.6), (-2.0, 1.85)), ((2.0, 1.85), (2.0, -.6)), ((-2.0, 1.95), (-.6, 1.95)), ((.6, 1.95), (2.0, 1.95)))]
    kam(k, (-1.0, 0, .75), .7, 1.05, 0xf0e4cc); nag(k, (1.05, 0, .75), -.6, 0xd9d0c2, 1., True); trough(k, (0, 0, .1), 0, 1.0, R2); [hayb(k, (x, 0, 1.4), .2) for x in (-1.55, -1.2)]; be(k, (.1, 0, 1.05), 1.); [k.rod(HO, (1.5 + x, 0, 1.45), (1.5 + x, .4, 1.45), .025, 4) for x in (-.2, .2)]; k.rod(HO, (1.2, .4, 1.45), (1.8, .4, 1.45), .03, 5); k.box(LD, (1.5, .42, 1.45), (.24, .07, .2), b=0); [k.rod(ROT, (1.5, .46, 1.45 + z), (1.5, .72, 1.45 + z * 1.3), .02, 4) for z in (.08, -.08)]; palm(k, (1.6, 0, .1), 1.); [fahne(k, (e * 1.85, 0, 1.65), 1.6) for e in (1, -1)]; k.mark('spots', (0, 0, 2.0), PI)
def n43_stable_1(k):                                                    # Funduk: Hof der Karawanen, Hufeisenarkaden unter grünen Ziegeln, Torbau
    bod(k, 4.45, 4.45, GND); lehm(k, (0, 0, -1.9), 3.9, 1.35, .42, 0, R1, .03, 'flach', T)
    for e in (1, -1): arkade(k, (e * 1.27, 0, -.95), 1.4, .9, .15, 2, tiefe=.74, o=.78); kam(k, (e * 1.6, 0, -1.3), 0, .88, 0xf0e4cc); nag(k, (e * .95, 0, -1.3), 0, (0xd9d0c2, 0x5a3826)[e > 0], .92, True); bx(k, R1, (e * 1.93, 0, -1.3), (.1, .9, .7))
    portal(k, (0, 0, -1.25), 1.1, 1.6, .7, .62, 1.0, dach=True, kr=False); wasserb(k, (0, 0, .4), .8, .5, False); kam(k, (-1.2, 0, .7), .6, 1., 0xcf9f6a); kam(k, (1.25, 0, .9), -.9, 1., 0xf0e4cc); [ballen(k, (x, 0, z), 1.) for x, z in ((-.4, 1.35), (-.15, 1.5), (-.3, 1.4))]; salz(k, (.3, 0, 1.4), 5, .1); be(k, (.55, 0, 1.05), -.5); be(k, (-1.7, 0, 1.2), .5, IND); palm(k, (1.8, 0, .1), 1.); [fahne(k, (e * 2.0, 0, 1.75), 1.8) for e in (1, -1)]; k.mark('spots', (0, 0, 1.95), PI)
def n43_market_0(k):                                                    # Wochenmarkt: Stände unter Webbahnen, Teppiche am Boden, Kamele mit Salz
    bod(k, 4.45, 4.45, GND); zelt(k, (0, 0, -1.5), 1.7, 1.05, .95); [bude(k, (e * 1.5, 0, -1.1), a, -e * .15) for e, a in ((-1, 0), (1, 1))]; bude(k, (-1.55, 0, .5), 2, PI / 2); kam(k, (1.35, 0, .45), -.6, 1., 0xe6d2ae); kam(k, (1.75, 0, 1.15), -.8, .95); salz(k, (.55, 0, .35), 5, .2); salz(k, (.75, 0, .75), 3, -.2); [ballen(k, (x, 0, z), 1.) for x, z in ((.35, .8),)]; teppich(k, (-.45, 0, .3), .9, .52); teppich(k, (-.4, 0, 1.15), .9, .52, .1, ROT, T); [krug(k, (-.75 + i * .18, 0, .74), .9) for i in range(3)]
    [be(k, (x, 0, z), r, c) for x, z, r, c in ((-.95, 0, 2., T), (.35, -.55, PI, IND), (1.0, 1.35, .5, T))]; palm(k, (-1.9, 0, 1.6), 1.1); [fahne(k, (e * .85, 0, 1.85), 1.6) for e in (1, -1)]; k.mark('spots', (0, 0, 1.75), PI)
def n43_market_1(k):                                                    # Suk mit Färberhof: Arkaden unter grünen Ziegeln, Reihen bunter Bottiche, Häute und Teppiche
    bod(k, 4.45, 4.45, GND); lehm(k, (0, 0, -1.85), 3.9, 1.4, .6, 0, R1, .03, 'krone', T); arkade(k, (0, 0, -.98), 3.9, .9, .16, 5, tiefe=.6, tuecher=True); [k.ball(GLOW, (x, .5, -1.2), .045, 0, m='g') for x in (-1.56, -.78, 0, .78, 1.56)]
    C = (ROT, GE, IND, 0x3f7a4a, KA, 0xd9702a, 0x7a3a5a, GE, ROT); [farbbottich(k, (-1.0 + i * .5, 0, .1 + j * .48), C[(i + j * 2) % 9], .19) for i in range(5) for j in range(2)]; [bude(k, (x, 0, z), a, r) for x, z, a, r in ((-1.6, 1.45, 0, .5), (1.6, 1.4, 3, -.5))]; [be(k, (x, 0, z), r, c) for x, z, r, c in ((.25, 1.05, PI, LD), (-.6, 1.3, .6, T), (.75, 1.5, -.4, IND))]
    [k.rod(HO, (x, 0, .3), (x, .75, .3), .022, 4) for x in (1.5, 2.05)]; k.rod(HO, (1.45, .74, .3), (2.1, .74, .3), .02, 4); [(pol(k, c, [(x - .11, .3), (x + .11, .3), (x + .13, .72), (x - .13, .72)], .32), tuch(k, (x, .72, .29), .24, .4, PI, c)) for x, c in ((1.63, LD), (1.92, ROT))]; [fahne(k, (e * 2.05, 0, -.62), 1.8) for e in (1, -1)]; k.mark('spots', (0, 0, 1.75), PI)
def n43_temple_0(k):                                                    # Kräuterhof der Heilerin: Lehmhaus, Beete, Arganöl-Mühle, Lederzelt
    bod(k, 4.45, 4.45, GND); lehm(k, (.65, 0, -1.4), 2.1, .92, 1.1, 0, R1, .07, 'flach', T); tuer(k, (.65, 0, -.86), .3, .54); [fen(k, (.65 + x, .36, -.87), .13, .18) for x in (-.6, .6)]; heil(k, (.65, 1.12, -.83), .14); lederzelt(k, (-1.35, 0, -1.25), .68, .8, .3); [garten(k, (e * 1.2, 0, z), 1.1, .5) for e in (1, -1) for z in (.35, 1.2)]; rinne(k, (0, -.4), (0, 1.5), .2); lat(k, [(.24, 0), (.22, .14), (.13, .14), (.12, .26)], [ST_, ST2, ST_], 9, (-.5, 0, -.35), cap=GE); argan(k, (1.9, 0, -.35), .85); palm(k, (-2.0, 0, -.3), 1.); be(k, (.45, 0, .8), -PI / 2, KA, 1., T); [krug(k, (x, 0, -.4), .9) for x in (1.3, 1.46)]; [fahne(k, (e * 1.95, 0, 1.85), 1.5) for e in (1, -1)]; k.mark('spots', (0, 0, 1.85), PI)
def n43_temple_1(k):                                                    # Hospital am Wasserhof: grüner Pavillon auf hohem Bau, zwei Arkaden, Heilbeete
    bod(k, 4.45, 4.45, GND); lehm(k, (0, 0, -1.5), 2.5, 1.2, 1.15, 0, R1, .04, 'krone', T); lehm(k, (0, 1.2, -1.55), 1.25, .5, .85, 0, R1, .02, None); gdach(k, (0, 1.76, -1.55), 1.25, .85, .55); [fen(k, (x, 1.32, -1.12), .14, .24, art=1) for x in (-.35, .35)]; portal(k, (0, 0, -.85), 1.1, 1.42, .28, .6, .92, kr=False); heil(k, (0, 1.68, -.84), .15)
    for e in (1, -1): arkade(k, (e * 1.52, 0, .05), 2.1, .8, .14, 3, -e * PI / 2, tiefe=.52); bx(k, R1, (e * 2.09, 0, .05), (.12, 1.05, 2.14)); bx(k, R3, (e * 2.09, 0, .05), (.18, .09, 2.18)); [bx(k, WE, (e * 1.82, 0, z), (.26, .18, .5)) for z in (-.65, .75)]
    wasserb(k, (0, 0, .5), .6, .8); [garten(k, (e * .85, 0, z), .55, .45) for e in (1, -1) for z in (.1, .95)]; be(k, (.5, 0, 1.45), -.6, KA, 1., T); [palm(k, (e * 1.85, 0, 1.6), 1.) for e in (1, -1)]; [lampe(k, (e * .62, 0, 1.6), .75) for e in (1, -1)]; [fahne(k, (e * 1.35, 0, 1.95), 1.7) for e in (1, -1)]; k.mark('spots', (0, 0, 1.9), PI)
def n43_siege_0(k):                                                     # Werkhof: Zugblide mit Seilbündeln, Halle aus Stampflehm und Matten
    bod(k, 4.45, 4.45, GND); lehm(k, (0, 0, -2.0), 3.8, 1.15, .3, 0, R1, .03, None, T); [turm(k, (e * 1.85, 0, -1.55), .62, 1.55, reihen=('raute', 'zick'), fe=False) for e in (1, -1)]; matte(k, (0, 0, -1.3), 3.0, 1.2, 1.1); brt(k, (-1.0, 0, -1.4), 5, .5, 1.0, 0, CUT, HO); [rad(k, (x, .26, -1.35), .26, PI / 2 + .1, .2, HOD) for x in (.55, 1.05)]
    with k.at((-.65, 0, .65), .3):
        [bx(k, HO, (e * .4, 0, 0), (.1, .1, 1.3)) for e in (1, -1)]; [bx(k, HO2, (0, .02, z), (.9, .08, .1)) for z in (-.5, .5)]; [k.beam(HO, (e * .4, .06, z), (e * .28, 1.25, 0), .08, .08, 0) for e in (1, -1) for z in (.5, -.5)]; k.rod(BRONZE, (-.4, 1.22, 0), (.4, 1.22, 0), .04, 6); k.beam(HO2, (0, .95, .55), (0, 2.0, -1.35), .085, .085, 0); bx(k, T, (0, 1.08, .06), (.2, .3, .2), ohne=())
        [k.rod(ROPE, (0, .97, .5), (x, .12, .5 + z), .012, 3) for x, z in ((-.3, .35), (-.1, .45), (.12, .45), (.3, .35))]; k.tube(ROPE, [(0, 2.0, -1.35), (.02, 1.4, -1.42), (.02, 1.1, -1.3)], .013, 3); k.ball(ST2, (.02, 1.05, -1.3), .1, 0)
    [k.rock(ST_, (x, 0, z), .15, 9) for x, z in ((.45, .3), (.7, .45), (.5, .6))]; [topf(k, (x, 0, z), 1.2, LD2, GE, 0) for x, z in ((1.4, .5), (1.62, .7), (1.35, .85))]; be(k, (.35, 0, 1.2), .4); be(k, (-.7, 0, 1.6), PI, IND); be(k, (1.1, 0, .1), .4, IND); [fahne(k, (e * 1.95, 0, 1.7), 1.6) for e in (1, -1)]; k.mark('spots', (.3, 0, 1.5), PI)
# ====================================================================== kleine Bauten
def n43_tower_0(k):                                                     # Wachturm aus Stampflehm mit Mattenschirm
    bod(k, 2.85, 2.85, GND); turm(k, (0, 0, -.15), 1.3, 2.2, kr=True); tuer(k, (0, 0, .47), .28, .52); [k.rod(HO, (x, 2.2, z - .15), (x, 2.95, z - .15), .024, 4) for x in (-.3, .3) for z in (-.3, .3)]; lat(k, [(.6, 2.84), (.32, 3.02), (0, 3.14)], [SCH2, SCH], 8, (0, 0, -.15), cap=False); lat(k, [(.001, 2.85), (.58, 2.85)], HO2, 8, (0, 0, -.15), cap=False); be(k, (.1, 2.24, -.1), .2); trocken(k, (-1.2, 1.0), (-.45, 1.2), .24, .16); [krug(k, (x, 0, z), 1.) for x, z in ((-.9, .45), (-.75, .65))]; palm(k, (1.0, 0, -.85), 1.); [lschild(k, (.85, .05, .7), -.3, -.25, .44)]; fahne(k, (-1.05, 0, .75), 1.4); k.mark('spots', (0, 0, 1.15), PI)
def n43_tower_1(k):                                                     # Hoher Vierkantturm mit Rautennetz und grünem Zeltdach
    bod(k, 2.85, 2.85, GND); bx(k, R2, (0, 0, -.1), (1.75, .26, 1.75)); bx(k, KA2, (0, .26, -.1), (1.8, .035, 1.8), ohne=()); hochturm(k, (0, .28, -.1), 1.22, 2.95, n=3, m=4); tuer(k, (0, .28, .53), .32, .58); stu(k, (0, 0, .78), .6, 3, .12, .095, KA2); [lampe(k, (e * .5, 0, 1.15), .7) for e in (1, -1)]; be(k, (-.8, 0, 1.15), .2); [fahne(k, (e * 1.12, 0, 1.0), 1.5) for e in (1, -1)]; k.mark('spots', (0, 0, 1.25), PI)
def klinge(k, p, L=.34, ry=0):
    """Gerades Breitschwert, flach liegend"""
    with k.at(p, ry): k.add([(-.022, 0, .1), (.022, 0, .1), (.02, 0, -L), (0, 0, -L - .03), (-.02, 0, -L)], [(0, 1, 2, 3, 4)], 0xdfe6ea); bx(k, LD, (0, 0, .11), (.09, .02, .03)); bx(k, T, (0, 0, .16), (.022, .018, .08))
def n43_arms_0(k):                                                      # Schmiede: Breitschwerter, Dolche, Lederschilde, Esse aus Lehm
    bod(k, 2.85, 2.85, GND); lehm(k, (-.4, 0, -.8), 1.5, .95, .95, 0, R1, .05, 'krone', T, s=.12)
    with k.at((-.4, 0, 0)): pol(k, KA, hufP(.56, .74), -.3); pol(k, DUNK, hufP(.45, .65), -.293)
    with k.at((.8, 0, -.65)): stumpf(k, R2, (0, 0, 0), .9, .85, .5, .5, .85); stumpf(k, R1, (0, .85, 0), .44, .44, .32, .32, .85); bx(k, T, (0, 1.4, 0), (.42, .07, .42), ohne=()); bx(k, R3, (0, 1.68, 0), (.4, .07, .4), ohne=()); bx(k, DUNK, (0, 1.75, 0), (.24, .01, .24)); pol(k, KA, hufP(.4, .46), .43); pol(k, DUNK, hufP(.31, .38), .437); k.ball(EMBER, (0, .15, .42), .09, 0, .1, m='g'); k.mark('smoke', (0, 1.85, 0)); k.mark('fire', (0, .28, .45))
    bx(k, BARK, (.15, 0, .45), (.24, .24, .24)); bx(k, IRON, (.15, .24, .45), (.36, .08, .14)); k.cone(IRON, (.33, .28, .45), .045, .14, 5, (0, 0, -PI / 2)); bx(k, EMBER, (.1, .325, .45), (.3, .015, .04), m='g'); bx(k, HO, (-.8, .32, .65), (.8, .05, .3)); [bx(k, HO2, (-.8 + x, 0, .65), (.05, .32, .26)) for x in (-.34, .34)]; [klinge(k, (-1.1 + i * .15, .375, .72), .22) for i in range(5)]; lschild(k, (-1.15, .05, .98), .2, -.25, .42); lschild(k, (-.75, .05, 1.02), .1, -.25, .42)
    lat(k, [(.15, 0), (.17, .22)], HO2, 8, (.6, 0, .8), cap=0x3f7f9a); be(k, (.15, 0, .12), 0, LD, 1., T); fahne(k, (1.2, 0, .55), 1.4); k.mark('spots', (0, 0, 1.15), PI)
def n43_know_0(k):                                                      # Haus der Wegkundigen: Sternpfeiler, Sandkarte der Karawanenwege, Schriftrollen, grüner Pavillon
    bod(k, 2.85, 2.85, GND); lehm(k, (-.15, 0, -.7), 1.95, .95, 1.0, 0, R1, .04, 'krone', T, s=.12); lehm(k, (-.15, .95, -.7), .85, .4, .65, 0, R1, .01, None); gdach(k, (-.15, 1.41, -.7), .85, .65, .42); fen(k, (-.15, 1.05, -.37), .14, .2, art=1); tuer(k, (-.15, 0, -.2), .3, .58); [fen(k, (-.15 + e * .62, .38, -.2), .14, .22, art=1) for e in (1, -1)]
    bx(k, HO, (-.55, .26, .7), (.95, .05, .6), ohne=()); [bx(k, HO2, (-.55 + x, 0, .7 + z), (.05, .26, .05)) for x in (-.42, .42) for z in (-.24, .24)]; bx(k, 0xdcb884, (-.55, .31, .7), (.87, .012, .52)); [k.ball(c, (-.55 + x, .335, .7 + z), .025, 0, m=mt(c)) for x, z, c in ((-.33, .12, T), (-.12, -.06, GZ), (.12, .08, T), (.33, -.12, ROT))]; [k.rod(ROT, (-.55 + a, .328, .7 + b), (-.55 + c, .328, .7 + d), .006, 3) for a, b, c, d in ((-.33, .12, -.12, -.06), (-.12, -.06, .12, .08), (.12, .08, .33, -.12))]
    with k.at((.8, 0, .65)): bx(k, R2, (0, 0, 0), (.34, .5, .34)); bx(k, KA, (0, .5, 0), (.38, .04, .38), ohne=()); rng(k, GOLD, (0, .8, -.02), .2, .035, 14); disc(k, IND, (0, .8, .02), .165, 12); [rau(k, GOLD, math.sin(a) * .1, .8 + math.cos(a) * .1, .022, .022, .026) for a in (.3, 1.6, 2.9, 4.4, 5.4)]; k.rod(GOLD, (0, .54, 0), (0, .62, 0), .03, 5)
    [k.rod(KA, (.2 + i * .07, .1, .35), (.2 + i * .07, .36, .3), .025, 5) for i in range(3)]; lat(k, [(.12, 0), (.14, .16)], SCH2, 7, (.27, 0, .33), cap=DUNK); be(k, (-.55, 0, 1.15), PI, IND); palm(k, (1.1, 0, -.4), .95); fahne(k, (1.2, 0, 1.1), 1.4); k.mark('spots', (0, 0, 1.2), PI)
def n43_castle_0(k):                                                    # Große Kasbah: Mauergeviert mit vier hohen Ecktürmen, Torbau, Wohnburg mit grünem Pavillon
    bod(k, 6.0, 6.0, GND, 24); W = 2.4
    for a, b in (((W, -W), (-W, -W)), ((-W, -W), (-W, W)), ((W, W), (W, -W)), ((-W, W), (-.8, W)), ((.8, W), (W, W))): mauer(k, a, b, 1.15, .32, band=None, s=.17)
    [turm(k, (x * W, 0, z * W), 1.1, 2.3 if z > 0 else 2.6) for x in (1, -1) for z in (1, -1)]; portal(k, (0, 0, W), 1.35, 1.6, .5, .86, 1.12, tief=False); [turm(k, (e * .98, 0, W), .72, 1.95, reihen=('raute', 'zick'), fe=False) for e in (1, -1)]
    lehm(k, (0, 0, -1.05), 2.3, 1.55, 1.5, 0, R1, .06, 'krone', T, hint=1); [turm(k, (e * 1.15, 0, z), .8, 2.45, seiten='vh' + ('r' if e > 0 else 'l')) for e in (1, -1) for z in (-.4, -1.7)]; portal(k, (0, 0, -.25), .95, 1.35, .24, .54, .86, kr=False); lehm(k, (0, 1.55, -1.1), 1.1, .5, .8, 0, R1, .02, None); gdach(k, (0, 2.1, -1.1), 1.1, .8, .5); [fen(k, (x, 1.68, -.69), .13, .22, art=1) for x in (-.28, .28)]
    [behang(k, (e * 1.65, .92, W + .16), .42, .62) for e in (1, -1)]; sand(k, (0, 0, 1.15), 1.7, 1.5, 0xcfa27a); zelt(k, (-1.6, 0, 1.2), 1.15, .85, .75, .3); [palm(k, (x, 0, z), 1.05) for x, z in ((1.75, .5), (-1.9, .15))]; kam(k, (1.5, 0, 1.4), -.7, 1., 0xf0e4cc); [lschild(k, (1.95, .05, z), -PI / 2, -.2) for z in (-.3, .02)]; [be(k, (e * .5, 0, 1.75), 0) for e in (1, -1)]; [fahne(k, (e * .8, 0, .45), 1.8) for e in (1, -1)]; k.mark('spots', (0, 0, 2.75), PI)
def n43_store_0(k):                                                     # Vorratshof: Speicherwand mit Klappen, Lehmtonnen, Zisterne, Dattelkörbe
    bod(k, 4.4, 2.9, GND); lehm(k, (-.85, 0, -.8), 2.3, 1.36, .8, 0, R1, .03, 'krone', None, 'hlr', s=.13)
    with k.at((-.85, 0, -.8)), seite(k, 'v', 2.3, .8, 2.27, .77, 1.36): klappen(k, 2.0, .1, 6, 3, .4)
    for x, z, s in ((.85, -.8, 1.), (1.65, -.75, .95)):
        with k.at((x, 0, z), 0, s): lat(k, [(.36, 0), (.42, .3), (.4, .62), (.26, .9), (.2, .95)], [R2, R1, R4, R1], 11, cap=DUNK); lat(k, [(.426, .32), (.42, .44)], T, 11, cap=False, m='t'); lat(k, [(.23, .97), (.14, 1.08), (0, 1.12)], SCH, 8); pol(k, HO2, [(-.1, .08), (.1, .08), (.1, .3), (-.1, .3)], .42)
    wasserb(k, (1.35, 0, .35), .55, .3, False); [korb(k, (x, 0, z), 1.3, c) for x, z, c in ((-1.85, .3, 0x6a3a1c), (-1.55, .45, 0xc4602a), (-1.85, .65, GE))]; [topf(k, (x, 0, z), 1.7, 0xc4703e, 0xe09a5e, 0) for x, z in ((-.35, .3), (-.05, .4), (-.3, .65))]; [sck(k, (x, 0, z), 1.05) for x, z in ((.4, .35), (.57, .5))]; salz(k, (-.85, 0, .85), 5, .1); be(k, (-1.05, 0, .3), .3); karre(k, (.8, 0, .95), .2, (0x6a3a1c, 0xc4602a), HO2); fahne(k, (2.0, 0, 1.05), 1.6); k.mark('spots', (0, 0, 1.15), PI)
def n43_wood_0(k):                                                      # Holzplatz: Zedern aus dem Atlas, Palmstämme, Arganbaum, Mattendach
    bod(k, 4.4, 2.9, GND); matte(k, (-1.1, 0, -.75), 1.9, 1.05, 1.0); brt(k, (-1.3, 0, -.75), 5, .5, 1.0, 0, 0xd0905a, HO); stp(k, (1.0, 0, -.8), 3, 4, 1.5, .11, 0, 0x8a5236, 0xd0905a); argan(k, (1.8, 0, .7), 1.0, 2); palm(k, (-1.95, 0, .95), 1.1)
    with k.at((-.35, 0, .65)): [k.beam(HO2, (x + s * .14, 0, 0), (x - s * .12, .48, 0), .05, .05, 0) for x in (-.3, .3) for s in (1, -1)]; lg(k, (0, .32, 0), 1.0, .085, 0, HO)
    axe(k, (.55, .1, .75), .4, .3, .55); be(k, (-.35, 0, .3), 0); be(k, (.6, 0, .35), .6, IND); fahne(k, (-1.0, 0, 1.2), 1.5); k.mark('spots', (.2, 0, 1.0), PI)
def n43_stone_0(k):                                                     # Salz- und Lehmgrube: rote Felswand, Salzplatten, Stampfschalung für Lehmwände
    bod(k, 4.4, 2.9, GND); [k.rock(mix(R2, ST_, k.R(.2, .6)), (x, 0, z), (w, h, d), 13) for x, z, w, h, d in ((-1.8, -1.0, .45, .8, .4), (-1.1, -1.15, .65, 1.2, .45), (-.3, -1.15, .5, .85, .4))]; flach(k, 0xeee6dc, [(-.35, .95), (.65, .95), (.75, .2), (-.2, .15)], .06); [salz(k, (x, 0, z), n, r) for x, z, n, r in ((-1.0, .35, 6, .2), (-.45, .35, 4, -.2), (-1.55, .55, 5, .5))]; [bx(k, WE, (x, .05, z), (.38, .05, .22), (0, r, 0)) for x, z, r in ((.0, .6, .1), (.45, .7, -.2))]
    with k.at((1.15, 0, -.7)): bx(k, R3, (0, 0, 0), (1.5, .08, .36)); bx(k, R1, (0, 0, 0), (1.45, .5, .28)); bx(k, tint(R1, .85), (0, .27, 0), (1.46, .016, .29), ohne=(0, 1)); bx(k, R4, (.2, .5, 0), (.75, .2, .24)); [bx(k, HO, (.2, .46, e * .17), (.95, .32, .05)) for e in (1, -1)]; [bx(k, T, (.2, .56, e * .198), (.9, .06, .01), ohne=()) for e in (1, -1)]; [k.rod(HO2, (x, .1, e * .22), (x, .95, e * .22), .024, 4) for x in (-.2, .6) for e in (1, -1)]; [k.rod(ROPE, (x, .9, .22), (x, .9, -.22), .012, 3) for x in (-.2, .6)]
    be(k, (1.35, .5, -.7), 0, LD, .8, T); k.rock(R1, (1.55, 0, .35), (.32, .2, .28), 9); korb(k, (1.0, 0, .3), 1.2, R1); be(k, (-.75, 0, -.2), PI, LD, 1., T); be(k, (.95, 0, .85), .5); kam(k, (-1.75, 0, 1.0), 1.2, .8); fahne(k, (2.0, 0, 1.05), 1.6); k.mark('spots', (-.3, 0, 1.1), PI)
def feluke(k, p, ry=0, s=1.):
    """Kleine Schebecke am Kai: spitzer Bug, zwei Lateinersegel"""
    with k.at(p, ry, s):
        U_ = [(-.55, .5, .36), (-.3, .95, .22), (0, 1., .2), (.3, .75, .24), (.6, .05, .42)]; V = []
        for z, b, y in U_: V += [(-.2 * b, y, z * 1.4), (.2 * b, y, z * 1.4), (-.1 * b, -.05, z * 1.2), (.1 * b, -.05, z * 1.2)]
        k.add(V, [f for i in range(4) for a in (i * 4,) for f in ((a, a + 2, a + 6, a + 4), (a + 1, a + 5, a + 7, a + 3), (a + 4, a + 5, a + 1, a))] + [(1, 3, 2, 0)], HO, jit=.05); [k.tube(T, [(e * .2 * b, y + .008, z * 1.4) for z, b, y in U_], .018, 4, 't') for e in (1, -1)]; k.rod(HO2, (0, .24, .75), (0, .38, 1.15), .016, 4)
        for z, h in ((.2, 1.05), (-.4, .85)): k.rod(HO, (0, .05, z), (0, h, z), .02, 5); k.rod(HO2, (0, h * .45, z + .5), (0, h * 1.15, z - .32), .014, 4); k.add([(0, h * .47, z + .47), (0, h * 1.12, z - .3), (.16, h * .36, z - .36)], [(0, 1, 2), (2, 1, 0)], T, 't', jit=0)
def n43_harbor_0(k):                                                    # Seefestung am Atlantik: rote Bastion mit Stufenzinnen, Zollhaus unter grünen Ziegeln, blaue Boote, Schebecke
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, GND)
    see(k); bx(k, R3, (0, -.45, -.25), (4.35, .65, 1.05)); pfl(k, (0, 0, -.25), 4.25, 1.0, KA2, 0xc79a76, .36, .205); [steg(k, x, .7, .25, 2.7, (HO, HO2), HOD) for x in (-1.45, .45)]; stu(k, (1.45, -.45, .27), .5, 5, .1, .13, KA2)
    lehm(k, (-1.0, 0, -1.9), 2.0, .95, .9, 0, R1, .03, None, T); gdach(k, (-1.0, 1.01, -1.9), 1.98, .88, .42); tuer(k, (-1.0, 0, -1.44), .32, .58); [fen(k, (-1.0 + x, .4, -1.445), .15, .24, art=1) for x in (-.65, .65)]
    with k.at((1.25, 0, -1.85)): turm(k, (0, 0, 0), 1.25, 1.85); [k.rod(BRONZE, (math.cos(a) * .17, 1.88, math.sin(a) * .17), (math.cos(a) * .17, 2.3, math.sin(a) * .17), .016, 4) for a in (.8, 2.4, 3.9, 5.5)]; k.ball(GLOW, (0, 2.12, 0), .11, 1, m='g'); gdach(k, (0, 2.3, 0), .3, .3, .22, over=.08, sims=False); k.mark('fire', (0, 2.1, 0))
    feluke(k, (-.5, -.12, 1.5), .05, 1.15); feluke(k, (1.35, -.12, 1.95), -.05, 1.); [ballen(k, (x, .2, z), 1.) for x, z in ((-.55, -.35), (-.3, -.45), (-.45, -.15))]; [topf(k, (x, .2, z), 1.2, 0xc4703e, 0xe09a5e, 1) for x, z in ((1.6, -.35), (1.8, -.25), (1.7, -.1))]; net(k, (-1.75, .2, -.5), .75, .55, 0, 0xc9b07a, T); [mast(k, (x, .2, .1), 1.6, .62, .42) for x in (-2.0, 2.0)]; be(k, (.45, .22, .3), 0); be(k, (-.95, .22, -.5), .5, IND); k.mark('spots', (-.4, .2, .1), PI)
# ====================================================================== Mauern und Tor
def n43_walls_c(k):                                                     # Pfosten: geböschter Vierkantturm mit Musterband und Eckspitzen
    k.ao = .6; k.aos = .5; turm(k, (0, 0, 0), .72, 1.18, t=.84, reihen=('raute', 'zick'), fe=False, s=.13)
def n43_walls_a(k):                                                     # Mauerstück: Stampflehm mit Fugen, Rautenband, Stufenzinnen
    k.ao = .6; k.aos = .35; bx(k, R3, (.375, 0, 0), (.75, .13, .46), ohne=(0, 4, 5)); bx(k, R1, (.375, .13, 0), (.75, .75, .36), ohne=(0, 1, 4, 5)); bx(k, R4, (.375, .86, 0), (.75, .05, .42), ohne=(4, 5)); [bx(k, tint(R1, .85), (.375, y, 0), (.75, .016, .368), ohne=(0, 1, 4, 5)) for y in (.32, .56)]
    for e in (0, PI):
        with k.at((.375, 0, 0), e), k.at((0, 0, .18)): reihe(k, 'raute', .75, .64, .17); reihe(k, 'loch', .7, .43, .03)
    with k.at((.375, .91, 0)): [stufe(k, R1, (-.375 + .75 * (i + .5) / 3, 0, .1), .17, .2, .11, 2) for i in range(3)]
def n43_gates(k):                                                       # Stadttor: zwei Mustertürme, Hufeisenbogen mit drei Rahmen, grünes Ziegeldach
    bod(k, 4.4, 1.5, GND, 18); k.ao = .9; k.aos = .5
    for s in (1, -1):
        bx(k, R3, (s * 1.95, 0, 0), (.6, .13, .46)); bx(k, R1, (s * 1.95, .13, 0), (.6, .75, .36)); bx(k, R4, (s * 1.95, .86, 0), (.6, .05, .42)); turm(k, (s * 1.24, 0, 0), .92, 2.1)
        for e in (0, PI):
            with k.at((s * 1.95, 0, 0), e), k.at((0, 0, .18)): reihe(k, 'raute', .56, .64, .17)
    P = hufP(1.42, 1.32, 12); bogenwand(k, (0, 0, 0), 1.8, 1.62, .62, P, R1, 0, (), rand=KA); r, y = .71, .61
    for e in (0, PI):
        with k.at((0, 0, 0), e):
            A = [math.radians(190 - 200 * i / 12) for i in range(13)]; [pol(k, T, [(math.cos(a) * r * q, y + math.sin(a) * r * q) for a, q in ((a, 1.12), (b, 1.12), (b, 1.24), (a, 1.24))], .322) for a, b in zip(A, A[1:])]
            with k.at((0, 0, .31)): [rau(k, MU, q * .62, 1.42, .11, .13, .014) for q in (1, -1)]; [rau(k, GZ3, q * .62, 1.42, .06, .07, .02) for q in (1, -1)]
    gdach(k, (0, 1.68, 0), 1.5, .62, .4)
    with k.part('door', (0, 0, 0)): [bx(k, mix(HO, HO2, k.R()), (-.595 + i * .17, .04, 0), (.155, .98 + .2 * math.sin((i + .5) / 8 * PI), .08), ohne=()) for i in range(8)]; [bx(k, BRONZE, (0, y, 0), (1.36, .06, .11), ohne=()) for y in (.25, .6, .92)]; [k.ball(GOLD, (x, y, e * .06), .024, 0) for x in (-.42, -.14, .14, .42) for y in (.28, .63, .95) for e in (1, -1)]
# ====================================================================== Verzeichnis
_G = dict(globals())
ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_43|fhome_43_\d(_[bc])?|uniq_43|n43_\w+)$', n)}
