# Volk 24 Chinesen der Ming-Zeit (14.–17. Jahrhundert), frei nach der Geschichte: rote Wände und rote Säulen auf weißen Marmorterrassen, gelb glasierte Dächer mit Drachenfirst am Palast, grün glasierte am Tempel,
# graue Backsteinhöfe mit Mondtoren und runden Gitterfenstern, weiße Häuser mit gestuften „Pferdekopfgiebeln“, Schilfdächer und Bambus auf dem Land, Porzellanöfen, Seidengestelle, Papierlaternen, steinerne Wächterlöwen.
# Mauern, Tor und Turm nach der Großen Mauer: hohe Ziegelmauern mit Zinnen auf Feldsteinfuß, Turm mit Bogenfenstern und Signalfeuer. Volksbau: achteckige Porzellanpagode mit sieben Geschossen.
# Haupthallen, Wohnhäuser (je Stufe drei Varianten), Volksbau, alle Bauten, Mauern, Tor. Grundformen teilt es sich mit joseon.py und east.py.
from joseon import *
from joseon import PAP
ROT24, ROT25, LACK, GOL, JADE, JADE2, INDI = 0xa8382a, 0x8f2f26, 0xc4452f, 0xe0ac3c, 0x3f8f6e, 0x6fb592, 0x34609c
MARM, MARM2, MARM3 = 0xeeeae0, 0xdcd6c8, 0xc9c2b2
ZG, ZG2, ZG3 = 0x98968f, 0x86847e, 0xaaa79f                                                  # grauer Backstein
WM, WM2, WM3 = 0xa89a84, 0x968873, 0xbcae96                                                  # Ziegel der Großen Mauer
KALK24, LEH, LEH2, BAMB, BAMB2, HO, HO2, HOH = 0xf3efe5, 0xc9a877, 0xb39061, 0xc9b26a, 0x8f9f4a, 0x5a3a2a, 0x80563a, 0xb98a5c
PORZ, PORB = 0xf4f4ee, 0x3a6aa8
ERD = 0xb9a783
GRAU = dict(c=0x5c6268, c2=0x7a8086, s=0xc2beb1, g=0x4a4f55, u=0x5a4030, b=0x6a4a36)            # graue Hausziegel
GELBD = dict(c=0xd09528, c2=0xe9bb4e, s=0xf4d788, g=0xbf8420, u=JADE, b=ROT24)                  # gelb glasiert: nur Palast
GRUND = dict(c=0x37805a, c2=0x58a37a, s=0xe0b450, g=0xd09528, u=INDI, b=ROT24)                  # grün glasiert mit gelbem First: Tempel, Ämter
SCHILF = dict(c=0xb79a5c, c2=0xd0b574, s=0x8f763f, g=0x7d6536, u=0x5e4a30, b=0x8a6a40)
# ====================================================================== Dächer
def first24(k, L, h, S, fest=False, s=1.):
    """First: flacher Grat, an den Enden aufgerollte Drachenfische (fest) oder hochgebogene Ziegelspitzen"""
    c = S['g']; n = 4 if not fest else 2; f = lambda t: h - .03 + (.1 if not fest else .03) * s * abs(t) ** 3
    for i in range(n):
        t0, t1 = -1 + 2 * i / n, -1 + 2 * (i + 1) / n; k.beam(c, (t0 * L, f(t0) + .05 * s, 0), (t1 * L, f(t1) + .05 * s, 0), .15 * s, .1 * s, 0)
    for g in (1, -1):
        x, y = g * L, f(1) + .06 * s
        if fest: E.zwei(k, [(x + g * .07 * s, y - .1 * s, 0), (x + g * .1 * s, y + .12 * s, 0), (x + g * .02 * s, y + .3 * s, 0), (x - g * .1 * s, y + .3 * s, 0), (x - g * .04 * s, y + .2 * s, 0), (x - g * .12 * s, y + .06 * s, 0), (x - g * .14 * s, y - .06 * s, 0)], S['c2']); k.box(c, (x, y - .04 * s, 0), (.16 * s, .2 * s, .12 * s), b=0); k.ball(S['s'], (x - g * .06 * s, y + .1 * s, .0), (.045 * s, .045 * s, .075 * s), 0)
        else: E.zwei(k, [(x - g * .12 * s, y - .04 * s, 0), (x + g * .05 * s, y - .02 * s, 0), (x + g * .16 * s, y + .16 * s, 0), (x + g * .02 * s, y + .06 * s, 0)], S['c2'])
def zd(k, p, w, d, h, over=.3, ry=0, S=GRAU, gi=.5, lift=None, tb=(), s=.4, n=None, fs=1.):
    """Geschwungenes Ziegeldach, S = GRAU, GELBD, GRUND oder SCHILF. gi .5 Fußwalm, None Walm, 0 Giebel"""
    fest = S in (GELBD, GRUND); lift = (.34 if fest else .24 if S is GRAU else .04) if lift is None else lift; B = d / 2 + over; A = w / 2 + over; n = n or max(2, round(B / s)); jg = n if gi is None else 0 if gi == 0 else min(n - 1, max(1, round(gi * n)))
    p = (p[0], p[1] + (.12 if fest else .14 if S is SCHILF else .05), p[2]); E.dach(k, p, w, d, h, over, ry, s, gi, lift, .52 if S is not SCHILF else .1, S, tb, S is not SCHILF, n, .1, ROT24 if fest else KALK24 if S is GRAU else LEH, False, .07, False, .25 if S is SCHILF else 0.); L = A - B * jg / n + (.1 if gi is not None else 0)
    with k.at(p, ry):
        if S is SCHILF: k.rod(S['g'], (-L, h + .03, 0), (L, h + .03, 0), .07, 6); m = max(2, round(L * 2 / .4)); [k.beam(BAMB, (-L + 2 * L * (i + .5) / m, h + .09, 0), (-L + 2 * L * (i + .5) / m, h - .14, e * .24), .03, .03, 0) for i in range(m) for e in (1, -1)]
        elif L > .1: first24(k, L, h, S, fest, fs)
        else: lat(k, [(.1, h - .04), (.06, h + .06), (.1, h + .14), (.05, h + .24), (0, h + .36)], [S['g'], GOL, GOL, GOL], 7)
        if fest:                                                        # Reiterfiguren auf den Graten
            Y = E._Y(h, .52, over / B)
            for x in (1, -1):
                for z in (1, -1): [k.cone(S['s'], (x * (A - B * t), Y(t) + lift * (1 - t) ** 2 + .05, z * B * (1 - t)), .032, .11, 4) for t in (.05, .13, .21)]
def zk(k, p, w, d, w2, d2, h, over=.3, S=GELBD, lift=.26, n=2): E.kranz(k, (p[0], p[1] + .08, p[2]), w, d, w2, d2, h, over, n, .36, lift, .42, S, (), True)
def achtdach(k, p, r0, r1, h, S=GRUND, lift=.12, glocken=True, tb=False, spitze=False):
    """Achteckiger Dachkranz mit hochgezogenen Ecken, Ziegelgraten und Glöckchen; r0 Traufe, r1 oben"""
    with k.at(p):
        P = []
        for i in range(8): a, b = PI / 8 + i * PI / 4, PI / 4 + i * PI / 4; P += [(math.sin(a) * r0 * 1.06, lift, math.cos(a) * r0 * 1.06), (math.sin(b) * r0 * .94, 0, math.cos(b) * r0 * .94)]
        M = [(x * (.45 + .55 * (r1 / r0)), y * .15 + h * .42, z * (.45 + .55 * (r1 / r0))) for x, y, z in P]; O = [(math.sin(PI / 8 + i * PI / 8) * r1 * (1 if i % 2 == 0 else .925), h, math.cos(PI / 8 + i * PI / 8) * r1 * (1 if i % 2 == 0 else .925)) for i in range(16)]
        for i in range(16):
            j = (i + 1) % 16; c = T if tb and ((i + 1) // 2) % 2 else None; E.ori(k, [P[i], P[j], M[j], M[i]], c or mix(S['c'], S['c2'], k.R()), (math.sin(PI / 8 + (i + .5) * PI / 8), .6, math.cos(PI / 8 + (i + .5) * PI / 8))); E.ori(k, [M[i], M[j], O[j], O[i]], mix(S['c'], S['c2'], k.R()), (math.sin(PI / 8 + (i + .5) * PI / 8), .6, math.cos(PI / 8 + (i + .5) * PI / 8)))
            u0, u1 = [(q[0] * r1 / r0 * .9, -.02, q[2] * r1 / r0 * .9) for q in (P[i], P[j])]; E.ori(k, [P[i], P[j], u1, u0], S['u'], (0, -1, 0)); E.ori(k, [(P[i][0], P[i][1] - .035, P[i][2]), (P[j][0], P[j][1] - .035, P[j][2]), P[j], P[i]], S['s'], (P[i][0], 0, P[i][2]))
        for i in range(0, 16, 2): k.rod(S['g'], P[i], M[i], .028, 4); k.rod(S['g'], M[i], O[i], .028, 4); glocken and k.cone(GOL, (P[i][0] * .98, P[i][1] - .13, P[i][2] * .98), .03, .08, 4)
# ====================================================================== Wände, Podeste
def terr(k, p, w, d, h=.24, stufen=(0,), sw=.7, c=MARM, st=3, gel=True, lueck=None):
    """Marmorterrasse mit Sims, Geländerpfosten und Treppe mit Drachenrampe"""
    with k.at(p):
        bx(k, tint(c, .86), (0, 0, 0), (w - .06, h - .05, d - .06)); bx(k, c, (0, h - .055, 0), (w + .04, .055, d + .04)); bx(k, MARM3, (0, 0, 0), (w + .03, .05, d + .03)); n = max(3, round(w / .5)); [qd(k, mix(MARM2, c, k.R()), (-w / 2 + w * (i + .5) / n, .06, d / 2 - .024), (w / n - .05, h - .13)) for i in range(n)]
        for x in stufen: stu(k, (x, 0, d / 2), sw, st, .11, h / st, MARM2); [bx(k, c, (x + e * (sw / 2 + .04), 0, d / 2 + .16), (.07, h * .75, .33)) for e in (1, -1)]; k.add([(x - sw * .15, .02, d / 2 + .345), (x + sw * .15, .02, d / 2 + .345), (x + sw * .15, h + .01, d / 2 + .01), (x - sw * .15, h + .01, d / 2 + .01)], [(0, 1, 2, 3)], MARM3)
        if gel:
            l = lueck if lueck is not None else (sw / 2 + .06 if stufen else 0)
            for a, b, fest in [((e * l, d / 2 - .05), (e * (w / 2 - .05), d / 2 - .05), 1) for e in (1, -1)] + [((e * (w / 2 - .05), d / 2 - .05), (e * (w / 2 - .05), -d / 2 + .05), 0) for e in (1, -1)]:
                q = max(1, round(math.dist(a, b) / .42)); [(bx(k, c, (a[0] + (b[0] - a[0]) * i / q, h, a[1] + (b[1] - a[1]) * i / q), (.055, .17, .055)), k.cone(c, (a[0] + (b[0] - a[0]) * i / q, h + .17, a[1] + (b[1] - a[1]) * i / q), .032, .055, 4)) for i in range(0 if fest else 1, q + 1)]; k.beam(MARM2, (a[0], h + .085, a[1]), (b[0], h + .085, b[1]), .03, .1, 0)
def ring24(k, c, p, r, t=.03, n=12): rng(k, c, p, r, t, n)
def feld24(k, a, x, y, w, h, fest=False):
    """Wandfeld: t Lacktür mit Goldnägeln, g Gittertüren mit Papier (G erleuchtet), f Gitterfenster (F erleuchtet), m rundes Mondfenster (M erleuchtet), l offener Laden, v Tür mit Vorhang in Spielerfarbe, z Backsteinlagen, w leer"""
    r = ROT25 if fest else HO2
    if a == 't':
        qd(k, LACK if fest else HO2, (x, y, .014), (w, h)); qd(k, DUNK, (x, y, .02), (.018, h)); [k.ball(GOL, (x + u * w, y + h * v, .022), .02, 0) for u in (-.36, -.16, .16, .36) for v in (.25, .5, .75)]; bx(k, GOL if fest else HO, (x, y + h - .02, .02), (w * 1.04, .05, .04))
    elif a in 'gG':
        qd(k, E.GL if a == 'G' else PAP, (x, y, .012), (w, h), 'g' if a == 'G' else 'v'); [qd(k, r, (x + q * w * .25, y, .018), (w * .5 - .012, h * .3)) for q in (1, -1)]; [qd(k, GOL if fest else HOH, (x + q * w * .25, y + h * .07, .022), (w * .3, h * .15)) for q in (1, -1)]; [qd(k, r, (x + w * u, y + h * .3, .02), (.016, h * .7)) for u in (-.48, -.33, -.17, 0, .17, .33, .48)]; [qd(k, r, (x, y + h * v, .022), (w, .016)) for v in (.45, .6, .75, .9)]
    elif a in 'fF':
        qd(k, r, (x, y + h * .36, .012), (w * .76, h * .5)); qd(k, E.GL if a == 'F' else PAP, (x, y + h * .4, .018), (w * .64, h * .42), 'g' if a == 'F' else 'v'); [qd(k, r, (x + w * u, y + h * .4, .024), (.014, h * .42)) for u in (-.2, 0, .2)]; [qd(k, r, (x, y + h * v, .026), (w * .64, .014)) for v in (.5, .61, .72)]
    elif a in 'mM':
        q = min(w * .42, h * .34); disc(k, HO if not fest else ROT25, (x, y + h * .55, .012), q, 12); disc(k, E.GL if a == 'M' else PAP, (x, y + h * .55, .018), q * .82, 12, 'g' if a == 'M' else 'v'); [qd(k, r, (x + u * q, y + h * .55 - q * .8, .022), (.014, q * 1.6)) for u in (-.3, .3)]; [qd(k, r, (x, y + h * .55 + u * q - .007, .024), (q * 1.6, .014)) for u in (-.3, .3)]
    elif a in 'lv':
        qd(k, DUNK, (x, y, .012), (w, h)); a == 'l' and (bx(k, HO2, (x, y, .04), (w, h * .34, .1)), bx(k, HOH, (x, y + h * .34, .04), (w + .02, .03, .14)))
        E.zwei(k, [(x - w * .5, y + h * (.72 if a == 'l' else .5), .05), (x + w * .5, y + h * (.72 if a == 'l' else .5), .05), (x + w * .5, y + h * 1.0, .03), (x - w * .5, y + h * 1.0, .03)], T)
    elif a == 'z': n = max(2, round(h / .13)); [qd(k, ZG2 if (i + j) % 2 else ZG3, (x - w / 2 + w * (i + .5) / 2, y + h * j / n + .008, .008), (w / 2 - .02, h / n - .02)) for i in range(2) for j in range(n)]
def bau(k, p, w, d, h, vorn='ftf', seite='zz', hinten=None, c=ZG, ry=0, fest=False, holz=None, band=True, sockel=True):
    """Halle: Backstein- oder Lackwand mit Sockel, Holzstützen und Feldern; fest = rote Säulen und bemalter Balken"""
    holz = holz or (LACK if fest else HO)
    with k.at(p, ry):
        bx(k, c, (0, 0, 0), (w, h, d)); sockel and bx(k, MARM3 if fest else ZG2, (0, 0, 0), (w + .03, h * .2, d + .03))
        for q, code in ((0, vorn), (1, seite), (2, hinten), (3, seite)):
            if not code: continue
            W, D = (w, d) if q % 2 == 0 else (d, w); m = len(code); u = W / m
            with k.at((0, 0, 0), q * PI / 2), k.at((0, 0, D / 2 + .005)): pl(k, holz, (0, h - .1, 0), (W + .06, .1, .05)); [k.rod(holz, (-W / 2 + u * i, 0, .012), (-W / 2 + u * i, h - .05, .012), .042, 6) for i in range(m + 1)] if q == 0 or fest else None; [feld24(k, a, -W / 2 + u * (i + .5), .04, u - .09, h - .15, fest) for i, a in enumerate(code)]
        if fest: malerei(k, (0, h - .02, 0), w + .02, d + .02, band=band)
def huette(k, p, w, d, h, vorn='fv', c=LEH, ry=0, rh=.62, over=.24, bambus=False):
    """Bauernhaus: Lehm- oder Bambuswand, Schilfdach"""
    bau(k, p, w, d, h, vorn, None, None, c, ry, False, HO2, sockel=False)
    if bambus:
        with k.at(p, ry): [k.rod(mix(BAMB, BAMB2, k.R()), (e * (w / 2 + .01), .02, -d / 2 + d * (i + .5) / 6), (e * (w / 2 + .01), h - .02, -d / 2 + d * (i + .5) / 6), .035, 5) for e in (1, -1) for i in range(6)]
    zd(k, (p[0], p[1] + h, p[2]), w, d, rh, over, ry, SCHILF, 0)
def matou(k, p, d, h, rh, ry=0):
    """Pferdekopfgiebel: weiße, in Stufen ansteigende Brandmauer mit grauer Ziegelkappe; p = Mitte unten"""
    with k.at(p, ry):
        for z0, z1, y in ((-d / 2, d / 2, h), (-d * .33, d * .33, h + rh * .5), (-d * .16, d * .16, h + rh * .95)):
            bx(k, KALK24, (0, 0, (z0 + z1) / 2), (.1, y, z1 - z0)); bx(k, GRAU['c'], (0, y, (z0 + z1) / 2), (.2, .045, z1 - z0 + .1)); bx(k, GRAU['c2'], (0, y + .045, (z0 + z1) / 2), (.1, .035, z1 - z0 + .06)); [k.beam(GRAU['c'], (0, y + .05, z + e * .02), (0, y + .13, z + e * .13), .08, .05, 0) for z, e in ((z0, -1), (z1, 1))]
def hof(k, a, b, h=.55, t=.13, c=KALK24, S=GRAU):
    """Hofmauer mit Ziegelkappe"""
    L = math.dist(a, b)
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), math.atan2(-(b[1] - a[1]), b[0] - a[0])):
        bx(k, ZG2, (0, 0, 0), (L, .1, t + .04)); bx(k, c, (0, .1, 0), (L, h - .1, t)); m = max(2, round(L / .22)); w = t / 2 + .09
        for g in (1, -1): [k.add([(-L / 2 + L * i / m, h, g * w), (-L / 2 + L * (i + 1) / m, h, g * w), (-L / 2 + L * (i + 1) / m, h + .11, 0), (-L / 2 + L * i / m, h + .11, 0)], [(0, 1, 2, 3) if g > 0 else (3, 2, 1, 0)], mix(S['c'], S['c2'], (i % 2) * .8)) for i in range(m)]; E.ori(k, [(-L / 2, h, g * w), (L / 2, h, g * w), (L / 2, h, 0), (-L / 2, h, 0)], S['u'], (0, -1, 0))
        bx(k, S['g'], (0, h + .09, 0), (L + .02, .05, .07))
def mondtor(k, p, w=1.1, h=1.1, r=.4, ry=0, c=KALK24, S=GRAU):
    """Mauerstück mit kreisrundem Durchgang"""
    with k.at(p, ry):
        n = 16; y0 = r * .9; H = [(math.cos(a) * r, max(.0, y0 + math.sin(a) * r)) for a in [i / n * TAU for i in range(n)]]
        def aus(a): x, y = math.cos(a), math.sin(a); s = min(w / 2 / max(1e-6, abs(x)), ((h - y0) if y > 0 else y0) / max(1e-6, abs(y))); return (x * s, y0 + y * s)
        O = [aus(i / n * TAU + 1e-4) for i in range(n)]
        for i in range(n):
            j = (i + 1) % n; P = [H[i], O[i], O[j], H[j]]; eck = [(sx * w / 2, y) for sx in (1, -1) for y in (0, h) if (math.atan2(y - y0, sx * w / 2) % TAU) > i / n * TAU and (math.atan2(y - y0, sx * w / 2) % TAU) < (i + 1) / n * TAU]; P = [H[i], O[i], *eck[:1], O[j], H[j]]
            for z in (.075, -.075): E.ori(k, [(x, y, z) for x, y in P], c, (0, 0, z))
            E.ori(k, [(*H[i], .075), (*H[j], .075), (*H[j], -.075), (*H[i], -.075)], ZG3, (-math.cos((i + .5) / n * TAU), -math.sin((i + .5) / n * TAU), 0)); y0 + math.sin(i / n * TAU) * r > 0 and [k.beam(ZG, (*H[i], z), (*H[j], z), .045, .03, 0) for z in (.08, -.08)]
        [bx(k, c, (e * (w / 2 - .01), 0, 0), (.02, h, .15)) for e in (1, -1)]
        with k.at((0, h - .02, 0)): zd(k, (0, 0, 0), w, .16, .2, .12, 0, S, 0, .08, n=1, fs=.6)
# ====================================================================== Hof und Garten
def lampion(k, p, s=1., c=T):
    with k.at(p, 0, s): lat(k, [(.035, .01), (.1, .06), (.115, .13), (.1, .2), (.035, .25)], c, 8, cap=False, m=mt(c)); [k.cyl(GOL, (0, y, 0), .042, .03, 6) for y in (-.01, .245)]; k.cone(LACK if c is T else GOL, (0, -.01, 0), .022, -.14, 4)
def lampenpfahl(k, p, h=1.0, r=1, c=T): x, y, z = p; k.rod(HO, p, (x, y + h, z), .028, 5); k.tube(HO, [(x, y + h - .03, z), (x + r * .12, y + h + .06, z), (x + r * .24, y + h, z)], .018, 4); lampion(k, (x + r * .23, y + h - .32, z), 1.1, c)
def loewe(k, p, s=1., ry=0, c=MARM2):
    """Sitzender Wächterlöwe auf Sockel, Pfote auf der Kugel"""
    with k.at(p, ry, s):
        bx(k, MARM3, (0, 0, 0), (.3, .16, .36)); k.blob(c, (0, .3, -.06), (.11, .15, .13), 1, .04); k.blob(c, (0, .42, .04), (.1, .1, .09), 1, .05); k.ball(c, (0, .53, .08), .1, 1, .12); k.box(c, (0, .49, .17), (.1, .07, .07), b=0); [k.rod(c, (q * .07, .4, .1), (q * .075, .17, .15), .038, 5) for q in (1, -1)]; [k.ball(MARM, (math.sin(a) * .1, .56 + .05 * math.cos(a * 2), .02 + math.cos(a) * .06), .038, 0) for a in (0.9, 1.8, 2.7, 3.6, 4.5, 5.4)]; k.ball(GOL, (.075, .2, .2), .05, 0); [k.ball(DUNK, (q * .045, .555, .165), .014, 0) for q in (1, -1)]
def dreifuss(k, p, s=1., rauch=True):
    """Bronzener Räucherkessel (Ding)"""
    with k.at(p, 0, s): [k.rod(0x7a6a3a, (math.sin(a) * .13, 0, math.cos(a) * .13), (math.sin(a) * .1, .16, math.cos(a) * .1), .026, 5) for a in (0, 2.1, 4.2)]; lat(k, [(.1, .14), (.17, .2), (.18, .32), (.2, .34)], [0x8f7a3e, 0xa88c46, GOL], 9, cap=0x3a3028); [k.tube(0xa88c46, [(q * .17, .33, 0), (q * .2, .46, 0), (q * .13, .46, 0), (q * .12, .34, 0)], .018, 4) for q in (1, -1)]; [k.rod(LACK, (x, .33, z), (x * 1.2, .5, z), .007, 3) for x, z in ((-.05, .02), (.0, -.03), (.05, .03))]; rauch and k.mark('smoke', (0, .5, 0))
def vase24(k, p, s=1., art=0):
    """Blau-weißes Porzellan: 0 Schultervase, 1 Schale, 2 Flasche"""
    P, C = (([(.05, 0), (.075, .06), (.12, .17), (.11, .23), (.05, .27), (.06, .32)], [PORZ, PORB, PORZ, PORB, PORZ]), ([(.04, 0), (.05, .03), (.12, .1)], [PORB, PORZ]), ([(.06, 0), (.1, .08), (.07, .16), (.03, .22), (.03, .32), (.045, .34)], [PORB, PORZ, PORZ, PORB, PORZ]))[art]; lat(k, P, C, 8, p, k.R(), PORZ if art == 1 else DUNK, s=s)
def weide(k, p, s=1.):
    """Trauerweide: krummer Stamm, hängende Zweige"""
    with k.at(p, k.R(0, 6), s):
        k.tube(0x6a5a44, [(0, -.03, 0), (.07, .4, .02), (.02, .85, .0), (-.06, 1.15, .03)], [.1, .075, .06, .04], 5); [k.blob(mix(0x7a9a46, 0x9ab85a, k.R()), (math.sin(a) * .22, 1.2 + .06 * math.cos(a * 2), math.cos(a) * .22), (.24, .16, .24), 0, .12) for a in (0, 2.1, 4.2)]; k.blob(0x93b254, (0, 1.36, 0), (.26, .15, .26), 0, .1)
        for i in range(13): a = i * TAU / 13; r = .4 + .07 * (i % 2); l = k.R(.5, .85); x, z = math.sin(a), math.cos(a); E.zwei(k, [(x * r - z * .07, 1.24, z * r + x * .07), (x * r + z * .07, 1.24, z * r - x * .07), (x * (r + .1) + z * .02, 1.24 - l, z * (r + .1) - x * .02), (x * (r + .1) - z * .02, 1.24 - l, z * (r + .1) + x * .02)], mix(0x86a64c, 0xa9c565, k.R()))
def pfirsich(k, p, s=1.):
    """Blühender Pfirsichbaum"""
    with k.at(p, k.R(0, 6), s): k.tube(0x5a4036, [(0, -.03, 0), (.06, .3, .02), (-.03, .62, .03)], [.075, .055, .04], 5); [k.rod(0x5a4036, (0, .45, .02), (x * .8, y, z * .8), .028, 4, .5) for x, y, z in ((.3, .85, .1), (-.28, .82, .1), (0, .85, -.28))]; [k.blob(mix(0xf0a0b4, 0xfad0da, k.R()), (x, y, z), (r, r * .72, r), 0, .16) for x, y, z, r in ((0, 1.0, 0, .28), (.28, .86, .1, .2), (-.26, .86, .1, .21), (.02, .84, -.26, .2), (.05, .78, .25, .17))]
def fels24(k, p, s=1.): x, y, z = p; [k.rock(mix(0xa8a69c, 0x8a8a84, k.R()), (x + a * s, y, z + b * s), (w * s, h * s, w * s), 9) for a, b, w, h in ((0, 0, .26, .62), (.2, .06, .2, .38), (-.16, .08, .17, .3))]
def banner24(k, p, h=1.8, w=.75, l=.55, ry=0, r=1, scheibe=True):
    """Dreieckige Heeresfahne mit Flammensaum und goldener Scheibe"""
    if p[0] > 1.2: r = -1
    with k.at(p, ry):
        k.rod(HO, (0, 0, 0), (0, h, 0), .028, 5, .8); k.cone(GOL, (0, h, 0), .035, .14, 4); k.cyl(LACK, (0, h - .04, 0), .045, .05, 6, .5); y1 = h - .08; n = 4; O = lambda t: (r * (.03 + w * t), y1 - l * .5 * t * .9, .05 * math.sin(t * 5)); U_ = lambda t: (r * (.03 + w * t), y1 - l + l * .5 * t * .9, .05 * math.sin(t * 5))
        for i in range(n):
            a, b = i / n, (i + 1) / n; E.zwei(k, [U_(a), U_(b), O(b), O(a)], T); m = (a + b) / 2; ua, ub, um = U_(a), U_(b), U_(m); oa, ob, om = O(a), O(b), O(m); E.zwei(k, [ua, ub, (um[0] + r * .03, um[1] - .075, um[2])], GOL); E.zwei(k, [oa, ob, (om[0] + r * .03, om[1] + .075, om[2])], GOL)
        x, y, z = [(a + b) / 2 for a, b in zip(O(.28), U_(.28))]; scheibe and [(k.cyl(GOL, (x, y, z + e * .012), min(w, l) * .17, .012 * e, 9, 1, (PI / 2, 0, 0)), k.cyl(LACK, (x, y, z + e * .026), min(w, l) * .08, .006 * e, 7, 1, (PI / 2, 0, 0))) for e in (1, -1)]
def rolle(k, p, h=.9, w=.24, ry=0):
    """Senkrechtes Stoffband in Spielerfarbe mit goldenen Rauten"""
    with k.at(p, ry): bx(k, HO, (0, h, 0), (w + .08, .03, .03)); E.zwei(k, [(-w / 2, 0, .02), (w / 2, 0, .02), (w / 2, h, .01), (-w / 2, h, .01)], T); [E.zwei(k, [(0, y - .06, .026), (.05, y, .026), (0, y + .06, .026), (-.05, y, .026)], GOL) for y in (h * .28, h * .52, h * .76)]
def trommel24(k, p, s=1., ry=0):
    with k.at(p, ry, s): [k.cyl(c, (0, .44, z), r, l, 10, t, (PI / 2, 0, 0)) for c, z, r, l, t in ((LACK, -.17, .2, .17, 1.13), (LACK, 0, .226, .17, .885))]; [disc(k, 0xf2e6cc, (0, .44, .172), .19, 10), disc(k, T, (0, .44, .176), .08, 8)]; [k.beam(HO, (g * .26, 0, z), (g * .16, .36, -z * .4), .05, .05, 0) for g in (1, -1) for z in (.16, -.16)]; [k.rod(GOL, (g * .225, .38, 0), (g * .225, .5, 0), .02, 5) for g in (1, -1)]
def staender24(k, p, ry=0, w=.8, n=5):
    """Waffenständer: Hellebarde (Ji), Mondklinge, Speer mit roter Quaste"""
    with k.at(p, ry):
        [k.beam(LACK, (e * w / 2, 0, q * .14), (e * w / 2, .56, 0), .045, .045, 0) for e in (1, -1) for q in (1, -1)]; [bx(k, LACK, (0, y, 0), (w + .1, .05, .06)) for y in (.2, .52)]
        for i in range(n):
            x = -w / 2 + w * (i + .5) / n; k.rod(HO2, (x, .02, .05), (x, .98, 0), .014, 4); k.cyl(LACK, (x, .94, 0), .035, .05, 5, .5)
            if i % 3 == 0: k.cone(0xd4d9de, (x, .98, 0), .025, .2, 4)
            elif i % 3 == 1: k.cone(0xd4d9de, (x, .98, 0), .022, .18, 4); E.zwei(k, [(x + .02, 1.0, 0), (x + .1, 1.0, 0), (x + .075, 1.07, 0), (x + .1, 1.14, 0), (x + .02, 1.12, 0)], 0xd4d9de)
            else: E.zwei(k, [(x, .97, 0), (x + .07, 1.03, 0), (x + .09, 1.16, 0), (x + .03, 1.28, 0), (x, 1.1, 0)], 0xd4d9de)
def rattan24(k, p, n=3, ry=0):
    """Rattanschilde mit Tigergesicht an der Stange"""
    with k.at(p, ry):
        k.rod(HO, (-n * .19, .46, 0), (n * .19, .46, 0), .02, 4); [k.rod(HO, (e * n * .19, 0, 0), (e * n * .19, .5, 0), .025, 4) for e in (1, -1)]
        for i in range(n):
            with k.at(((i - (n - 1) / 2) * .36, .3, .05), 0, 1, -.12): lat(k, [(.165, 0), (.11, .03), (.05, .05), (0, .055)], [STROH2, T, GOL], 10, rx=PI / 2); [k.ball(DUNK, (e * .05, .045, .05), .018, 0) for e in (1, -1)]; bx(k, LACK, (0, -.07, .04), (.08, .025, .02))
def puppe24(k, p, ry=0):
    with k.at(p, ry): k.rod(BAMB, (0, 0, 0), (0, .72, 0), .03, 5); lat(k, [(.12, .18), (.14, .4), (.07, .55)], T, 7, cap=STROH2); k.rod(BAMB, (-.28, .46, 0), (.28, .46, 0), .025, 5); k.ball(STROH3, (0, .64, 0), .085, 0); lat(k, [(.17, .68), (0, .8)], STROH2, 8)
def seide(k, p, w=1.0, ry=0, n=4):
    """Trockengestell mit Seidenbahnen"""
    with k.at(p, ry): [k.rod(BAMB, (e * w / 2, 0, 0), (e * w / 2, .95, 0), .024, 5) for e in (1, -1)]; k.rod(BAMB, (-w / 2 - .06, .93, 0), (w / 2 + .06, .93, 0), .022, 5); [E.zwei(k, [(-w / 2 + w * (i + .08) / n, .16 + .1 * (i % 2), .05), (-w / 2 + w * (i + .92) / n, .16 + .1 * (i % 2), .05), (-w / 2 + w * (i + .92) / n, .94, 0), (-w / 2 + w * (i + .08) / n, .94, 0)], (T, 0xf0d9a0, T, 0x7fb6a0, LACK)[i % 5]) for i in range(n)]
def teetisch(k, p, ry=0):
    with k.at(p, ry): bx(k, HO2, (0, .2, 0), (.42, .04, .3)); [k.rod(HO, (x, 0, z), (x, .2, z), .02, 4) for x in (-.17, .17) for z in (-.11, .11)]; vase24(k, (0, .24, 0), .42, 2); [vase24(k, (x, .24, z), .3, 1) for x, z in ((.13, .06), (-.13, .05))]; [k.cyl(PORB, (x, 0, 0), .08, .14, 8) for x in (.34, -.34)]
def brennofen(k, p, ry=0, s=1.):
    """Porzellanofen: gemauertes Gewölbe mit Glut und Schlot"""
    with k.at(p, ry, s): k.blob(ZG2, (0, .05, 0), (.42, .5, .5), 1, .04); [k.blob(mix(ZIE, ZG, .5), (0, .1, -.36), (.3, .36, .3), 1, .04)]; k.cyl(ZIE, (0, .3, -.5), .1, .75, 7, .8); bx(k, ZG3, (0, 0, .42), (.42, .42, .12)); bx(k, DUNK, (0, .03, .475), (.24, .28, .03)); k.ball(EMBER, (0, .13, .485), .08, 0, m='g'); k.mark('fire', (0, .15, .5)); k.mark('smoke', (0, 1.12, -.5))
def ross24(k, p, ry=0, c=0x8a5a34, s=.96, mane=0x2a1d16): nag(k, p, ry, c, s, True, mane, 'horse')
def kanone24(k, p, ry=0, s=1.):
    """Bronzerohr mit Reifen („Großer General“) auf Holzlafette"""
    with k.at(p, ry, s): bx(k, HO, (0, .12, -.05), (.24, .12, .62)); [rad(k, (e * .2, .15, z), .15, PI / 2 * 0, 0, HO, .05, HO2) for e in (1, -1) for z in (.14, -.24)]; k.cyl(0xa8803c, (0, .33, -.34), .105, .8, 9, .72, (PI / 2, 0, 0)); [k.cyl(GOL, (0, .33, z), r, .035, 9, 1, (PI / 2, 0, 0)) for z, r in ((-.3, .118), (-.08, .108), (.14, .1), (.38, .092))]; disc(k, DUNK, (0, .33, .464), .05, 8); k.ball(0xa8803c, (0, .33, -.38), .06, 0)
def drachenrakete(k, p, ry=0, s=1.):
    """„Feuerdrache, der aus dem Wasser steigt“: Bambusrohr mit Drachenkopf und Raketen"""
    with k.at(p, ry, s): k.cyl(JADE, (0, .5, -.5), .075, 1.0, 7, 1, (PI / 2, 0, 0)); [k.cyl(GOL, (0, .5, z), .082, .035, 7, 1, (PI / 2, 0, 0)) for z in (-.4, 0, .4)]; k.box(JADE2, (0, .5, .58), (.17, .15, .22), b=.02); k.box(LACK, (0, .45, .68), (.11, .04, .12), b=0); [(k.cone(GOL, (q * .06, .58, .5), .02, .15, 4, (-.7, 0, 0)), k.ball(KALK, (q * .08, .55, .62), .025, 0), k.cyl(LACK, (q * .1, .43, -.4), .03, .4, 5, 1, (PI / 2, 0, 0))) for q in (1, -1)]; E.zwei(k, [(0, .5, -.5), (0, .68, -.74), (0, .5, -.66), (0, .34, -.74)], T); [k.beam(HO2, (e * .16, 0, z), (0, .43, z), .04, .04, 0) for e in (1, -1) for z in (-.28, .28)]
def zm(k, p, w, h, d, ry=0, reihen=None, tap=.04, c=WM, seiten=(0, 1, 2, 3)):
    """Mauerkörper der Großen Mauer: Feldsteinfuß, darüber Ziegellagen"""
    f = min(.26, h * .28); quader21(k, p, w, f, d, ry, 1, tap * .3, 0x8f877a, seiten); quader21(k, (p[0], p[1] + f, p[2]), w - .02, h - f, d - .02, ry, reihen or max(2, round((h - f) / .15)), tap, c, seiten)
def zz(k, w, d, y, seiten='vh', h=.26, sp=.36, c=WM2):
    """Zinnen mit Schießschlitz und Ziegelkappe"""
    for e in seiten:
        W, D, a = {'v': (w, d, 0), 'h': (w, d, PI), 'l': (d, w, -PI / 2), 'r': (d, w, PI / 2)}[e]; n = max(1, round(W / sp))
        with k.at((0, y, 0), a), k.at((0, 0, D / 2 - .07)):
            bx(k, c, (0, 0, 0), (W, h * .42, .12))
            for i in range(n): x = -W / 2 + W * (i + .5) / n; b = W / n * .62; bx(k, mix(c, WM3, k.R(0, .7)), (x, h * .42, 0), (b, h * .58, .12)); bx(k, WM3, (x, h, 0), (b + .03, .03, .15)); qd(k, DUNK, (x, h * .5, .062), (.04, h * .3))
def bogenfenster(k, x, y, z, w=.2, h=.32, c=DUNK, m=None):
    k.add([(x - w / 2, y, z), (x + w / 2, y, z)] + [(x + math.cos(a) * w / 2, y + h - w / 2 + math.sin(a) * w / 2, z) for a in [i / 5 * PI for i in range(6)]], [tuple(range(8))], c, m or 'v'); [k.beam(WM3, (x + math.cos(a) * w * .56, y + h - w / 2 + math.sin(a) * w * .56, z), (x + math.cos(b) * w * .56, y + h - w / 2 + math.sin(b) * w * .56, z), .035, .035, 0) for a, b in [(i / 4 * PI, (i + 1) / 4 * PI) for i in range(4)]]
def pailou(k, p, w=1.5, h=1.5, ry=0, S=GRAU):
    """Ehrentor: rote Pfosten, bemalte Balken, drei Dächlein"""
    with k.at(p, ry):
        for x, H in ((-w * .5, h * .74), (-w * .27, h), (w * .27, h), (w * .5, h * .74)): bx(k, MARM2, (x, 0, 0), (.16, .22, .22)); k.rod(LACK, (x, .2, 0), (x, H, 0), .045, 6)
        bx(k, JADE, (0, h * .8, 0), (w * .56, .12, .09)); bx(k, T, (0, h * .7, 0), (w * .54, .08, .07)); bx(k, 0x1f3a5a, (0, h * .86, .03), (w * .26, .13, .08)); [qd(k, GOL, (x, h * .885, .075), (.06, .08)) for x in (-w * .07, w * .07)]; [bx(k, JADE, (e * w * .385, h * .56, 0), (w * .24, .1, .08)) for e in (1, -1)]
        zd(k, (0, h, 0), w * .54, .2, .2, .15, 0, S, 0, .1, n=1, fs=.7); [zd(k, (e * w * .4, h * .72, 0), w * .22, .18, .17, .12, 0, S, 0, .08, n=1, fs=.55) for e in (1, -1)]
# ====================================================================== Haupthallen
def hall_0_24(k):                                                       # Lager: Gutshof mit Schilfdächern, Bambuszaun, Reisfeld, Büffelkarren, Pfirsichbaum
    bod(k, 5.85, 5.85, ERD); bx(k, 0xa3977f, (0, 0, -1.4), (3.7, .16, 1.75)); huette(k, (0, .16, -1.5), 3.2, 1.2, .86, 'fmvmf', LEH, 0, .9, .34); [k.rod(HO2, (x, .16, -.66), (x, 1.0, -.72), .045, 6) for x in (-1.5, -.55, .55, 1.5)]; stu(k, (0, 0, -.52), .7, 2, .12, .08, MARM3)
    huette(k, (-1.95, 0, .6), 1.6, .95, .7, 'fvf', LEH2, PI / 2, .56, .2, True); feld_reis(k, (1.7, 0, 1.15), 1.55, 1.2, 0); [E.bzaun(k, a, b, .45) for a, b in (((-2.6, 2.4), (-.75, 2.4)), ((.75, 2.4), (2.6, 2.4)))]; pailou(k, (0, 0, 2.4), 1.3, 1.25, 0, SCHILF)
    E.bambus(k, (2.3, 0, -.5), 6, 1.6); pfirsich(k, (-2.2, 0, 1.95), .95); feuerstelle(k, (.1, 0, .55)); reissack(k, (1.35, 0, -.1), 2, 3, .1); [vase24(k, (x, 0, z), 1.1, 0) for x, z in ((-1.05, -.3), (-.8, -.22))]; teetisch(k, (-.75, 0, 1.25), .3)
    [banner24(k, (e * 1.75, 0, -.35), 1.85, .7, .5) for e in (1, -1)]; [lampion(k, (e * .56, .62, -.5), .9) for e in (1, -1)]; leute(k, (-.25, 0, 1.0), .5, T, 0xe6bd92); leute(k, (.7, 0, 1.55), -2.2, KALK, 0xe6bd92); k.mark('spots', (0, 0, 2.15), PI)
def hall_1_24(k):                                                       # Dorf: Amtssitz (Yamen): Halle mit grauem Dach auf Terrasse, Seitenflügel, Hofmauer, Ehrentor, Löwen
    bod(k, 5.85, 5.85, ERD); [bx(k, mix(ZG, ZG3, (i + j) % 2), (-.55 + i * .55, .02, .35 + j * .5), (.53, .045, .48)) for i in range(3) for j in range(4)]; terr(k, (0, 0, -1.45), 4.1, 1.95, .28, (0,), .85, MARM2); bau(k, (0, .28, -1.6), 3.4, 1.3, 1.02, 'mggtggm', 'mm', None, ROT24, 0, True); zd(k, (0, 1.42, -1.6), 3.4, 1.3, .98, .38, 0, GRAU, fs=1.1); bx(k, 0x1f3a5a, (0, 1.16, -.86), (.62, .2, .04)); [qd(k, GOL, (x, 1.2, -.836), (.09, .11)) for x in (-.18, 0, .18)]
    for e in (1, -1): bau(k, (e * 2.05, .06, .6), 1.7, .85, .78, 'ftf', None, None, ZG, -e * PI / 2); bx(k, ZG2, (e * 2.05, 0, .6), (.98, .07, 1.85)); zd(k, (e * 2.05, .84, .6), 1.7, .85, .52, .2, PI / 2, GRAU, 0, n=2, fs=.8); hof(k, (e * 2.65, 2.35), (e * .85, 2.35), .66); loewe(k, (e * .95, 0, 2.62), .85, 0)
    pailou(k, (0, 0, 2.35), 1.5, 1.45); dreifuss(k, (0, .04, .75), 1.15); trommel24(k, (1.05, 0, -.05), 1.0, -.4); weide(k, (-1.15, 0, 1.75), .85); fels24(k, (1.2, 0, 1.75), .9); [lampion(k, (x, .82, -.6), 1.0) for x in (-1.2, -.6, .6, 1.2)]
    [banner24(k, (e * 2.3, 0, -.6), 2.1, .75, .55) for e in (1, -1)]; leute(k, (-.5, .05, 1.4), .3, T, 0xe6bd92); k.mark('spots', (0, 0, 2.75), PI)
def hall_2_24(k):                                                       # Stadt: Halle der Höchsten Harmonie: dreifache Marmorterrasse, doppeltes gelbes Dach, Wandelgänge, Mittagstor, Bronzekessel
    bod(k, 5.9, 5.9, ERD); [bx(k, mix(MARM2, MARM3, (i + j) % 2), (-1.1 + i * .55, .02, .55 + j * .52), (.53, .045, .5)) for i in range(5) for j in range(4)]
    terr(k, (0, 0, -1.3), 4.9, 2.9, .22, (0,), 1.25); terr(k, (0, .22, -1.36), 4.3, 2.45, .22, (0,), 1.1); terr(k, (0, .44, -1.44), 3.75, 2.0, .2, (0,), .95)
    bau(k, (0, .64, -1.5), 3.1, 1.35, 1.0, 'GgGtGgG', 'gg', 'wgw', ROT24, 0, True); [saeule(k, (x, .64, -.74), 1.0, .055, LACK) for x in (-1.6, -1.0, -.38, .38, 1.0, 1.6)]; malerei(k, (0, 1.6, -1.44), 3.3, 1.55)
    zk(k, (0, 1.8, -1.44), 3.3, 1.55, 2.4, .95, .46, .42); bau(k, (0, 2.16, -1.5), 2.35, .92, .42, 'FfFfF', 'F', None, ROT24, 0, True, sockel=False); zd(k, (0, 2.76, -1.5), 2.4, .98, .95, .42, 0, GELBD, None, .38, fs=1.25); bx(k, 0x1f3a5a, (0, 2.3, -1.0), (.46, .24, .04), (.15, 0, 0)); [k.box(GOL, (0, y, z), (.12, .08, .012), (.15, 0, 0), b=0) for y, z in ((2.36, -.965), (2.47, -.95))]
    for e in (1, -1):                                                   # Wandelgang, Bronzekessel, Löwen
        bx(k, MARM3, (e * 2.5, 0, .95), (.62, .1, 2.1)); bx(k, ROT24, (e * 2.66, .1, .95), (.1, .72, 2.0)); [saeule(k, (e * 2.28, .1, .05 + i * .6), .72, .042, LACK) for i in range(4)]; bx(k, JADE, (e * 2.48, .8, .95), (.5, .07, 2.05)); bx(k, T, (e * 2.23, .81, .95), (.02, .05, 2.0)); zd(k, (e * 2.5, .87, .95), 2.05, .5, .36, .16, PI / 2, GELBD, 0, .12, n=2, fs=.7)
        dreifuss(k, (e * 1.35, .22, .02), .95, e > 0); loewe(k, (e * 1.0, 0, .75), 1.0, 0, 0xb8963e); hof(k, (e * .92, 2.5), (e * 2.75, 2.5), .75, .16, ROT24, GELBD); banner24(k, (e * 2.0, .22, -.02), 2.3, .85, .6); E.kiefer(k, (e * 2.55, 0, -2.55), .85)
    zm(k, (0, 0, 2.5), .01, .02, .01); [bx(k, ROT24, (e * .72, 0, 2.5), (.5, .95, .5)) for e in (1, -1)]; bx(k, ROT24, (0, .75, 2.5), (1.0, .2, .5)); bx(k, MARM2, (0, .95, 2.5), (1.95, .06, .58)); pavillon24(k, (0, 1.0, 2.5), 1.35, .36, .42, .42, 5, GELBD); [leute(k, (e * .45, .06, 1.75), PI, T, 0xe6bd92) for e in (1, -1)]; k.mark('spots', (0, 0, 2.9), PI)
def pavillon24(k, p, w, d, h, rh, nx=4, S=GRUND, gi=.5, over=.24, fuell=True, gel=False):
    """Offener Pavillon: rote Säulen, bemalter Balken, glasiertes Dach"""
    with k.at(p):
        [saeule(k, (-w / 2 + w * i / (nx - 1), 0, z), h, .042, LACK) for i in range(nx) for z in (-d / 2, d / 2)]; fuell and bau(k, (0, 0, 0), w * .7, d * .6, h, 'gtg', None, 'ggg', ROT24, 0, False, LACK, sockel=False)
        if gel: [k.rod(LACK, (-w / 2, y, z), (w / 2, y, z), .018, 4) for y in (.1, .22) for z in (-d / 2,)]; [k.rod(LACK, (x, y, -d / 2), (x, y, d / 2), .018, 4) for y in (.1, .22) for x in (-w / 2, w / 2)]
        malerei(k, (0, h - .06, 0), w + .02, d + .02, .16); zd(k, (0, h + .08, 0), w, d, rh, over, 0, S, gi, n=2, fs=.8)
# ====================================================================== Wohnhäuser
def fhome_24_0(k):                                                      # a: Lehmhaus mit Schilfdach, Reisfeld, Bambus
    bod(k, 2.85, 2.85, ERD); bx(k, 0xa3977f, (-.1, 0, -.65), (2.0, .1, 1.15)); huette(k, (-.1, .1, -.7), 1.75, .85, .68, 'fvm', LEH, 0, .66); feld_reis(k, (.3, 0, .8), 1.7, .8, 0); E.bambus(k, (1.15, 0, -.35), 4, 1.2); vase24(k, (-.95, 0, -.02), .9); vase24(k, (-.78, 0, .1), .7); banner24(k, (-1.2, 0, .5), 1.35, .5, .36)
def fhome_24_0_b(k):                                                    # b: Bambushütte auf Pfählen am Fischteich, Ente, Reuse
    bod(k, 2.85, 2.85, ERD); [k.rod(BAMB2, (x, 0, z), (x, .34, z), .045, 5) for x in (-1.0, -.35, .35) for z in (-1.1, -.3)]; bx(k, HOH, (-.32, .3, -.65), (1.7, .06, 1.25)); huette(k, (-.32, .36, -.75), 1.4, .8, .62, 'vf', BAMB, 0, .58, .22, True); ladder(k, (-.75, 0, .2), (-.75, .34, -.05), .28)
    lat(k, [(.62, 0), (.6, .09)], 0x9a8a6e, 12, (.35, 0, .72), cap=0x4f93a4); [disc_(k, (x, .1, z), .07) for x, z in ((.55, .9), (.1, .55), (.62, .5))]; k.ball(0xf6f2e6, (.3, .13, .75), (.045, .04, .075), 0); k.cone(ORA, (.3, .16, .83), .018, .05, 4, (1.4, 0, 0)); k.ball(0xf3a8bc, (.12, .13, .57), .03, 0); weide(k, (1.05, 0, -.6), .72); banner24(k, (-1.2, 0, .75), 1.3, .5, .36)
def fhome_24_0_c(k):                                                    # c: Seidenbauer: Hakenhaus, Maulbeerbüsche, Trockengestell
    bod(k, 2.85, 2.85, ERD); huette(k, (-.25, .06, -.85), 1.6, .72, .62, 'mvf', LEH2, 0, .55, .2); huette(k, (.88, 0, .0), 1.05, .7, .55, 'vf', BAMB, -PI / 2, .48, .16, True); seide(k, (-.45, 0, .45), 1.1, .1); [k.blob(mix(0x5f8a3e, 0x7ca24c, k.R()), (-1.05 + i * .33, .13, 1.1), (.14, .17, .14), 0, .12) for i in range(5)]; korb(k, (.3, 0, .55), 1.0, 0xf4f0e2); korb(k, (.5, 0, .75), .85, 0xf4f0e2); banner24(k, (1.2, 0, 1.1), 1.3, .5, .36)
def fhome_24_1(k):                                                      # a: Backsteinhaus mit Mondtor und Hofmauer
    bod(k, 2.9, 2.9, ERD); bx(k, ZG2, (0, 0, -.8), (2.45, .12, 1.1)); bau(k, (0, .12, -.85), 2.1, .85, .76, 'mgtgm', 'zz', None, ZG); zd(k, (0, .88, -.85), 2.1, .85, .6, .24, 0, GRAU, .5); [hof(k, (e * .55, 1.2), (e * 1.32, 1.2), .58) for e in (1, -1)]; hof(k, (1.32, 1.2), (1.32, -.2), .58); mondtor(k, (0, 0, 1.2), 1.1, .95, .36)
    pfirsich(k, (-.95, 0, .35), .68); teetisch(k, (.7, 0, .35), .2); [lampion(k, (e * .3, .56, -.33), .75) for e in (1, -1)]; banner24(k, (-1.25, 0, .85), 1.45, .52, .38)
def fhome_24_1_b(k):                                                    # b: Töpferhaus: weißes Haus mit Pferdekopfgiebeln, Brennofen, Porzellan
    bod(k, 2.9, 2.9, ERD); bau(k, (-.25, .08, -.85), 1.7, .85, .85, 'ftm', None, None, KALK24); bx(k, ZG2, (-.25, 0, -.8), (1.95, .09, 1.05)); zd(k, (-.25, .93, -.85), 1.55, .85, .5, .12, 0, GRAU, 0, .06, n=2, fs=.5); [matou(k, (-.25 + e * .9, 0, -.85), 1.08, 1.05, .42) for e in (1, -1)]
    brennofen(k, (.88, 0, .3), -.4, .85); bx(k, HO2, (-.6, .0, .35), (1.1, .2, .26)); [vase24(k, (-1.05 + i * .22, .2, .35), .72, i % 3) for i in range(5)]; [vase24(k, (-1.1 + i * .3, 0, .85), 1.0, 0) for i in range(4)]; banner24(k, (.2, 0, 1.2), 1.35, .5, .36)
def fhome_24_1_c(k):                                                    # c: Teehaus am Teich mit Zickzackbrücke
    bod(k, 2.9, 2.9, ERD); lat(k, [(.95, 0), (.93, .09)], 0xa8a294, 14, (.15, 0, .55), cap=0x4f93a4); [k.rod(HO, (x, 0, z), (x, .3, z), .045, 5) for x in (-.55, .55) for z in (-.95, -.15)]; bx(k, HOH, (0, .26, -.55), (1.75, .06, 1.25)); bau(k, (0, .32, -.7), 1.35, .75, .72, 'gGg', 'm', None, ROT24, 0, False, LACK, sockel=False); zd(k, (0, 1.04, -.62), 1.45, .95, .62, .24, 0, GRUND, None, .3)
    for a, b in (((-1.2, 1.15), (-.55, .85)), ((-.55, .85), (-.45, .25)), ((-.45, .25), (.05, .02))): k.beam(HOH, (a[0], .19, a[1]), (b[0], .19, b[1]), .26, .05, 0); k.rod(LACK, (a[0], .1, a[1]), (a[0], .42, a[1]), .022, 4)
    [disc_(k, (x, .1, z), .08) for x, z in ((.55, .7), (.8, .45), (.35, 1.0), (.1, .7))]; [lat(k, [(.02, 0), (.06, .05), (.045, .1)], [0xf3a8bc, 0xf9ccd6], 6, (x, .1, z), 0, GELB) for x, z in ((.6, .72), (.36, 1.0))]; fels24(k, (1.15, 0, -.35), .75); weide(k, (-1.1, 0, .1), .68); [lampion(k, (e * .72, .62, -.18), .8) for e in (1, -1)]; banner24(k, (1.2, 0, 1.15), 1.3, .5, .36)
def fhome_24_2(k):                                                      # a: Siheyuan: Vierseithof mit Haupthaus, zwei Flügeln, Torhaus
    bod(k, 2.95, 2.95, ERD); bx(k, ZG2, (0, 0, -.95), (2.5, .16, .95)); bau(k, (0, .16, -.98), 2.25, .72, .82, 'mgtgm', 'z', None, ZG, 0, False, LACK); zd(k, (0, .98, -.98), 2.25, .72, .58, .22, 0, GRAU, .5)
    for e in (1, -1): bau(k, (e * 1.0, .05, .1), 1.05, .58, .66, 'gvg', None, None, ZG, -e * PI / 2, False, LACK); zd(k, (e * 1.0, .71, .1), 1.05, .58, .4, .15, PI / 2, GRAU, 0, n=2, fs=.7)
    [hof(k, (e * .4, 1.2), (e * 1.33, 1.2), .6) for e in (1, -1)]; bau(k, (0, 0, 1.15), .72, .3, .82, 't', None, None, ROT24, 0, False, LACK); zd(k, (0, .82, 1.15), .78, .34, .3, .15, 0, GRAU, 0, n=2, fs=.7); [loewe(k, (e * .5, 0, 1.36), .5) for e in (1, -1)]; vase24(k, (0, 0, .15), 1.1, 0); k.ball(0xe88a9a, (0, .42, .15), .12, 0, .2); banner24(k, (1.25, 0, .92), 1.6, .52, .38)
def fhome_24_2_b(k):                                                    # b: Kaufmannshaus: zwei Geschosse, Pferdekopfgiebel, Laden mit Seide
    bod(k, 2.95, 2.95, ERD); bx(k, ZG2, (0, 0, -.65), (2.5, .12, 1.4)); bau(k, (0, .12, -.72), 2.1, 1.1, .78, 'lvtvl', None, None, KALK24, 0, False, HO); zk(k, (0, .88, -.72), 2.0, 1.1, 1.5, .6, .2, .28, GRAU, .08, 1); bau(k, (0, .9, -.78), 2.05, .95, .62, 'mFgFm', None, None, KALK24, 0, False, HO, sockel=False); zd(k, (0, 1.52, -.78), 1.95, .95, .56, .14, 0, GRAU, 0, .06, n=2, fs=.5); [matou(k, (e * 1.1, 0, -.72), 1.25, 1.62, .5) for e in (1, -1)]
    bx(k, HO2, (-.55, 0, .42), (.95, .26, .3)); [k.rod(c, (-.9 + i * .17, .3, .3), (-.9 + i * .17, .3, .54), .045, 7, m='t' if c is T else 'v') for i, c in enumerate((T, 0xf0d9a0, LACK, 0x7fb6a0, T))]; [ballen(k, (x, 0, .55), .9, KALK) for x in (.45, .8)]; [lampion(k, (x, .56, .06), .95) for x in (-.62, 0, .62)]; rolle(k, (1.0, .1, .1), .85, .22); lampenpfahl(k, (1.2, 0, 1.0), 1.0, -1); banner24(k, (-1.2, 0, 1.0), 1.65, .55, .4)
def fhome_24_2_c(k):                                                    # c: Gelehrtenhaus mit Bibliotheksturm, Garten und Mondtor
    bod(k, 2.95, 2.95, ERD); bx(k, ZG2, (-.35, 0, -.8), (1.95, .16, 1.1)); bau(k, (-.4, .16, -.85), 1.65, .8, .82, 'mgtg', 'm', None, KALK24, 0, False, HO); zd(k, (-.4, .98, -.85), 1.65, .8, .6, .24, 0, GRAU, .5)
    bau(k, (.92, .0, -.72), .8, .8, .85, 'm', 'z', None, ZG); zk(k, (.92, .85, -.72), .8, .8, .62, .62, .18, .18, GRAU, .14, 1); bau(k, (.92, 1.02, -.72), .66, .66, .55, 'G', 'G', None, ROT24, 0, False, LACK, sockel=False); zd(k, (.92, 1.57, -.72), .68, .68, .5, .22, 0, GRAU, None, .24, n=2)
    hof(k, (-1.33, 1.2), (-.85, 1.2), .56); mondtor(k, (-.3, 0, 1.2), 1.1, .95, .36); hof(k, (.25, 1.2), (1.33, 1.2), .56); fels24(k, (.9, 0, .55), .85); E.bambus(k, (1.2, 0, .2), 4, 1.1); pfirsich(k, (-1.0, 0, .4), .62); teetisch(k, (.2, 0, .35), -.3); banner24(k, (-1.25, 0, .95), 1.5, .5, .36)
# ====================================================================== Volksbau: Große Pagode
def uniq_24(k):                                                         # Porzellanpagode: achteckig, sieben Geschosse mit grünen Dächern und Glöckchen, Marmorterrasse, Mondtore
    bod(k, 4.45, 4.45, ERD, 22); terr(k, (0, 0, -.25), 3.7, 3.4, .22, (0,), .9); k.cyl(MARM2, (0, .22, -.35), 1.28, .16, 8, .96, ph=PI / 8); k.cyl(MARM, (0, .38, -.35), 1.18, .05, 8, ph=PI / 8)
    [bx(k, MARM, (math.sin(a) * 1.12, .43, math.cos(a) * 1.12 - .35), (.07, .2, .07)) for a in [i * PI / 8 for i in range(16)] if i_ok(a)]; y, r = .43, .84
    for i in range(7):
        h = .66 - i * .035; r1 = r * .955; a = math.cos(PI / 8); lat(k, [(r, y), (r1, y + h)], PORZ if i % 2 == 0 else 0xe9ece2, 8, (0, 0, -.35), PI / 8, cap=False); lat(k, [(r * 1.012, y), (r * 1.01, y + .05)], JADE, 8, (0, 0, -.35), PI / 8, cap=False)
        for j in range(8):
            with k.at((0, y, -.35), j * PI / 4), k.at((0, 0, r1 * a + (r - r1) * a * .55)):
                b = r * .3
                if j % 2 == 0: k.box(JADE, (0, .07, .0), (b * 1.36, h * .74, .03), b=0); bogenfenster(k, 0, .08, .02, b, h * .64, E.GL if j == 0 or i % 2 else DUNK, 'g' if j == 0 or i % 2 else 'v')
                else: qd(k, GOL, (0, h * .28, .018), (b * .8, h * .4)); qd(k, T, (0, h * .32, .024), (b * .56, h * .32))
            k.rod(LACK if i % 2 == 0 else JADE, (math.sin(PI / 8 + j * PI / 4) * r, y, math.cos(PI / 8 + j * PI / 4) * r - .35), (math.sin(PI / 8 + j * PI / 4) * r1, y + h, math.cos(PI / 8 + j * PI / 4) * r1 - .35), .028, 5)
        nr = r * .895; achtdach(k, (0, y + h - .06, -.35), r * 1.27, nr * .98, .17, GRUND, .1, i % 2 == 0, i == 0); y += h + .1; r = nr
    achtdach(k, (0, y - .08, -.35), r * 1.3, .05, .34, GRUND, .1); lat(k, [(.1, 0), (.05, .08), (.13, .16), (.05, .22), (.1, .3), (.04, .36), (.075, .43), (.02, .5), (0, .78)], GOL, 8, (0, y + .22, -.35))
    [loewe(k, (e * .72, 0, 1.72), .8) for e in (1, -1)]; dreifuss(k, (0, .22, 1.02), 1.0); [E.kiefer(k, (e * 1.85, 0, -1.8), .8) for e in (1, -1)]; pfirsich(k, (-1.85, 0, 1.55), .75); weide(k, (1.85, 0, 1.45), .7); [banner24(k, (e * 1.3, .22, 1.1), 1.9, .7, .5) for e in (1, -1)]; leute(k, (.4, .22, 1.2), -2.6, 0xd9a03a, 0xe6bd92); k.mark('spots', (0, 0, 2.1), PI)
def i_ok(a): return abs(math.sin(a)) > .2 or math.cos(a) < 0
# ====================================================================== Höfe (3 × 3)
def n24_barracks_0(k):                                                  # Milizhof: Lehmkaserne mit Schilfdach, Puppen, Rattanschilde, Trommel
    bod(k, 4.45, 4.45, ERD); bx(k, 0xa3977f, (0, 0, -1.4), (3.8, .12, 1.25)); huette(k, (0, .12, -1.5), 3.4, .95, .76, 'fvfvfvf', LEH, 0, .74, .26); sand(k, (0, 0, .55), 2.7, 1.5); [puppe24(k, (x, 0, z), r) for x, z, r in ((-.85, .4, .2), (0, .2, 0), (.85, .4, -.2))]; rattan24(k, (1.55, 0, -.45), 3, -.3); staender24(k, (-1.6, 0, -.4), .3, .8, 5); trommel24(k, (-1.75, 0, .8), 1.05, .5)
    [E.bzaun(k, a, b, .42) for a, b in (((-2.1, 1.85), (-.6, 1.85)), ((.6, 1.85), (2.1, 1.85)))]; [banner24(k, (e * 2.0, 0, 1.45), 1.75, .68, .5) for e in (1, -1)]; [leute(k, (x, 0, 1.05), r, T, 0xe6bd92) for x, r in ((-.45, PI + .3), (.5, PI - .3))]; k.mark('spots', (0, 0, 1.4), PI)
def n24_barracks_1(k):                                                  # Garnison der Grenztruppen: Backsteinkaserne, Flügel, Kommandobühne, Tor
    bod(k, 4.45, 4.45, ERD); terr(k, (0, 0, -1.45), 3.95, 1.3, .2, (0,), .7, MARM2, 2, False); bau(k, (0, .2, -1.52), 3.5, .98, .95, 'mftgtfm', 'zz', None, ZG, 0, False, LACK); zd(k, (0, 1.15, -1.52), 3.5, .98, .84, .3, 0, GRAU)
    for e in (1, -1): bau(k, (e * 1.78, .05, .1), 1.35, .62, .7, 'fvf', None, None, ZG, -e * PI / 2); zd(k, (e * 1.78, .75, .1), 1.35, .62, .44, .16, PI / 2, GRAU, 0, n=2, fs=.75); hof(k, (e * 2.08, 1.85), (e * .55, 1.85), .56)
    sand(k, (0, 0, .5), 2.3, 1.5); rattan24(k, (-.75, 0, -.45), 3); staender24(k, (.75, 0, -.42), 0, .8, 5); [puppe24(k, (x, 0, .6), 0) for x in (-.75, .75)]; trommel24(k, (0, 0, -.42), .85); bau(k, (0, 0, 1.85), .95, .3, .86, 't', None, None, ROT24, 0, False, LACK); zd(k, (0, .86, 1.85), 1.0, .34, .32, .16, 0, GRAU, 0, n=2, fs=.75)
    [banner24(k, (e * 2.05, 0, 1.5), 1.9, .72, .52) for e in (1, -1)]; [rolle(k, (e * 1.25, .3, -1.0), .75, .2) for e in (1, -1)]; [leute(k, (x, 0, .25), 0, T, 0xe6bd92) for x in (-.35, .35)]; [loewe(k, (e * .72, 0, 2.05), .55) for e in (1, -1)]; k.mark('spots', (0, 0, 1.4), PI)
def n24_range_0(k):                                                     # Schießplatz: Scheiben am Lehmwall, Bambusstand
    bod(k, 4.45, 4.45, ERD); stumpf(k, 0x9a8560, (0, 0, -1.8), 4.0, .75, 3.6, .3, .55); [target(k, (x, .05, -1.3), 0, 1.05) for x in (-1.2, 0, 1.2)]; [seide_(k, x) for x in (-1.7, -.6, .6, 1.7)]
    with k.at((0, 0, .95)): bx(k, 0xa3977f, (0, 0, 0), (2.6, .1, 1.05)); [k.rod(BAMB2, (x, .1, z), (x, .98, z), .045, 6) for x in (-1.1, 0, 1.1) for z in (-.38, .38)]; zd(k, (0, .96, 0), 2.2, .8, .56, .24, 0, SCHILF, 0)
    [pfeilbock(k, (x, .1, .55), 0) for x in (-.55, .55)]; bogen24(k, (-1.65, 0, .3), .4); E.bambus(k, (1.8, 0, 1.65), 5, 1.3); [leute(k, (x, 0, .1), PI, T, 0xe6bd92) for x in (-.55, .55)]; [banner24(k, (e * 2.0, 0, -.6), 1.65, .62, .45) for e in (1, -1)]; k.mark('spots', (0, 0, 1.75), PI)
def seide_(k, x): k.rod(BAMB, (x, .4, -1.74), (x, 1.25, -1.74), .02, 4); E.zwei(k, [(x, .85, -1.72), (x + .36, 1.0, -1.7), (x, 1.2, -1.72)], T)
def bogen24(k, p, ry=0, w=.8, n=3):
    """Ständer mit Repetierarmbrüsten"""
    with k.at(p, ry):
        [k.beam(HO, (e * w / 2, 0, q * .13), (e * w / 2, .62, 0), .045, .045, 0) for e in (1, -1) for q in (1, -1)]; bx(k, HO2, (0, .3, .03), (w + .06, .04, .07)); bx(k, HO2, (0, .58, 0), (w + .06, .05, .06))
        for i in range(n): x = -w / 2 + w * (i + .5) / n; k.beam(HOH, (x, .34, .08), (x, .8, .03), .04, .045, 0); k.box(HO, (x, .64, .09), (.05, .17, .07), b=0); k.tube(BAMB, [(x - .15, .7, .05), (x - .08, .79, .06), (x, .81, .06), (x + .08, .79, .06), (x + .15, .7, .05)], .012, 4)
def n24_range_1(k):                                                     # Schützenhof: grüner Pavillon, Scheiben, Chu-ko-nu, Handrohre
    bod(k, 4.45, 4.45, ERD); hof(k, (-2.0, -2.0), (2.0, -2.0), .85, .18, ROT24); [target(k, (x, 0, -1.55), 0, 1.05) for x in (-1.3, -.45, .4)]; terr(k, (-.35, 0, .75), 2.95, 1.45, .24, (0,), .65, MARM2); pavillon24(k, (-.35, .24, .7), 2.4, .95, .9, .74, 4, GRUND, .5, .32, False, False); [pfeilbock(k, (x, .24, .6), 0) for x in (-1.1, .4)]; bogen24(k, (-.35, .24, .5), 0, .95, 4)
    drachenrakete(k, (1.55, 0, -.55), PI + .2, .95); [vase24(k, (x, 0, z), .8) for x, z in ((1.75, .25), (1.95, .42), (1.65, .5))]; leute(k, (-1.35, .24, .2), PI, T, 0xe6bd92); [banner24(k, (x, 0, z), 2.0, .72, .52) for x, z in ((-2.05, -.6), (2.05, 1.5))]; k.mark('spots', (0, 0, 1.95), PI)
def n24_stable_0(k):                                                    # Pferch mit Schilfstall und Steppenpferden
    bod(k, 4.45, 4.45, ERD); bx(k, LEH, (0, 0, -1.85), (3.5, .85, .12)); [bx(k, LEH, (e * 1.7, 0, -1.45), (.12, .85, .85)) for e in (1, -1)]; [k.rod(HO2, (x, 0, -1.02), (x, .88, -1.02), .045, 5) for x in (-1.7, -.57, .57, 1.7)]; zd(k, (0, .85, -1.45), 3.4, .85, .66, .26, 0, SCHILF, 0)
    [ross24(k, p, r, c) for p, r, c in (((-1.1, 0, -1.3), .1, 0x8a5a34), ((0, 0, -1.3), -.1, 0x5a4034), ((-.7, 0, .45), .8, 0xe0d2bc), ((.75, 0, .35), -.7, 0x6a4430))]; trough(k, (1.1, 0, -.75), 0, .8, HO); hayb(k, (1.35, 0, -1.4), .1); hayb(k, (1.3, .22, -1.45), .3, .9); [E.bzaun(k, a, b, .45) for a, b in (((-2.0, -.8), (-2.0, 1.75)), ((2.0, 1.75), (2.0, -.8)), ((-2.0, 1.75), (-.55, 1.75)), ((.55, 1.75), (2.0, 1.75)))]
    brunnen21(k, (-1.45, 0, 1.2), .85); [banner24(k, (e * .62, 0, 1.75), 1.6, .6, .45) for e in (-1, 1)]; k.mark('spots', (0, 0, 2.0), PI)
def n24_stable_1(k):                                                    # Marstall: Backsteinställe, Sattelplatz, Aufsitzstein
    bod(k, 4.45, 4.45, ERD); bx(k, ZG2, (0, 0, -1.45), (4.0, .14, 1.15)); bau(k, (0, .14, -1.5), 3.6, .9, .94, None, 'zz', None, ZG); boxen(k, (0, .14, -1.05), 4, 3.3, .8, (0x8a5a34, 0xe8e0d0, 0x3a2a22, 0xb98a5a), HO, LACK, DUNK); zd(k, (0, 1.08, -1.5), 3.6, .9, .78, .3, 0, GRAU)
    ross24(k, (-.55, 0, .55), .6, 0xe8e0d0, 1.0, 0x9a8a78); [k.rod(LACK, (x, 0, .85), (x, .55, .85), .03, 5) for x in (.6, 1.4)]; k.rod(LACK, (.55, .52, .85), (1.45, .52, .85), .026, 5); [(k.box(T, (x, .54, .85), (.24, .05, .22), b=0, m='t'), k.box(HO2, (x, .6, .85), (.17, .06, .2), b=.01)) for x in (.8, 1.2)]; bx(k, MARM3, (-1.35, 0, .2), (.35, .18, .3)); trough(k, (1.6, 0, .0), PI / 2, .8, HO); hayb(k, (-1.75, 0, -.55), .1)
    [hof(k, (e * 2.05, -.7), (e * 2.05, 1.85), .52) for e in (1, -1)]; pailou(k, (0, 0, 1.85), 1.4, 1.3); weide(k, (-1.6, 0, 1.45), .8); [banner24(k, (x, 0, 1.75), 1.8, .68, .5) for x in (-1.0, 1.8)]; k.mark('spots', (0, 0, 2.05), PI)
def n24_market_0(k):                                                    # Markttag: Stände unter Tuch, Porzellan, Seide, Tee, Laternen
    bod(k, 4.45, 4.45, ERD)
    for x, c in ((-1.15, T), (1.15, 0xf0d9a0)):
        with k.at((x, 0, -1.2)): [k.rod(BAMB2, (q * .72, 0, z), (q * .72, 1.1 - .13 * (z > 0), z), .032, 5) for q in (1, -1) for z in (-.45, .32)]; n = 6; [E.zwei(k, [(-.86 + i * 1.72 / n, .92, .64), (-.86 + (i + 1) * 1.72 / n, .92, .64), (-.86 + (i + 1) * 1.72 / n, 1.16, -.55), (-.86 + i * 1.72 / n, 1.16, -.55)], (c, KALK if c == T else T)[i % 2]) for i in range(n)]; bx(k, HO2, (0, 0, .1), (1.3, .26, .5)); [lampion(k, (q * .8, .74, .5), .7, LACK if x < 0 else T) for q in (1, -1)]
    [k.rod(c, (-1.65 + i * .17, .31, -1.28), (-1.65 + i * .17, .31, -.95), .045, 7, m='t' if c is T else 'v') for i, c in enumerate((LACK, T, 0xf0d9a0, KALK, 0x7fb6a0, 0xd67a9a, T))]; [vase24(k, (.65 + i * .25, .26, -1.1), .75, i % 3) for i in range(5)]
    [vase24(k, (x, 0, z), s) for x, z, s in ((-1.75, .35, 1.25), (-1.42, .3, 1.05), (-1.6, .68, .9))]; seide(k, (1.4, 0, .65), 1.1, -.3); [korb(k, (-.15 + i * .3, 0, .3), 1.0, c) for i, c in enumerate((0x5f7a3a, 0xe8702a, 0xf0e6c8))]; teetisch(k, (-.45, 0, 1.3), .3); [leute(k, (x, 0, z), r, c, 0xe6bd92) for x, z, r, c in ((-.35, -.3, 2.4, T), (.75, .75, -2.2, 0x7fb6a0), (.15, .85, PI, 0xd67a9a))]
    [lampenpfahl(k, (e * 1.95, 0, 1.35), 1.1, -e) for e in (1, -1)]; [banner24(k, (e * 2.05, 0, -.35), 1.75, .66, .48) for e in (1, -1)]; k.mark('spots', (0, 0, 1.75), PI)
def n24_market_1(k):                                                    # Seidenstraßenhof: zweigeschossiges Handelshaus, Balkone, Laternenschnüre, Kamel mit Ballen
    bod(k, 4.45, 4.45, ERD); bx(k, ZG2, (0, 0, -1.35), (4.1, .15, 1.4)); bau(k, (0, .15, -1.45), 3.7, 1.05, .84, 'lvlvlvl', 'zz', None, ROT24, 0, False, LACK); zk(k, (0, 1.0, -1.45), 3.7, 1.05, 2.7, .75, .28, .28, GRAU, .2); bau(k, (0, 1.24, -1.45), 2.6, .72, .55, 'FgFgF', 'F', None, ROT24, 0, True, sockel=False); zd(k, (0, 1.96, -1.45), 2.6, .74, .66, .3, 0, GRUND)
    [lampion(k, (x, .6, -.62), 1.0) for x in (-1.45, -.5, .5, 1.45)]; [k.tube(ROPE, [(x0, 1.05, -.6), ((x0 + x1) / 2, .85, .35), (x1, 1.15, 1.3)], .01, 3) for x0, x1 in ((-1.5, -1.95), (1.5, 1.95))]; [lampion(k, (x, y - .27, z), .75) for x, y, z in ((-1.62, .93, -.12), (-1.8, .95, .75), (1.62, .93, -.12), (1.8, .95, .75))]; [k.rod(HO, (e * 1.95, 0, 1.3), (e * 1.95, 1.2, 1.3), .03, 5) for e in (1, -1)]
    nag(k, (.55, 0, .75), .9, 0xc49a64, .95, True, 0x8a6238, 'camel'); [ballen(k, (x, 0, -.2), 1.0, KALK) for x in (.75, 1.1)]; bx(k, HO2, (-1.05, 0, -.25), (1.4, .28, .32)); [vase24(k, (-1.6 + i * .27, .28, -.25), .85, i % 3) for i in range(5)]; karre(k, (-1.1, 0, .85), -.3, None, HO2, 1.05); reissack(k, (-1.1, .28, .85), 1, 2, -.3)
    [leute(k, (x, 0, z), r, c, 0xe6bd92) for x, z, r, c in ((-.55, .2, PI, T), (.0, 1.35, .4, 0x7fb6a0))]; [banner24(k, (x, 0, z), 1.95, .7, .5) for x, z in ((-2.05, -.3), (2.05, -.3))]; k.mark('spots', (0, 0, 1.75), PI)
def n24_temple_0(k):                                                    # Haus der Heilkunst: Apotheke mit Schilfdach, Kräutergarten, Steinpagode
    bod(k, 4.45, 4.45, ERD); bx(k, 0xa3977f, (-.35, 0, -1.3), (2.75, .18, 1.45)); bau(k, (-.35, .18, -1.38), 2.2, 1.0, .82, 'mgtgm', 'mw', None, KALK24, 0, False, LACK); zd(k, (-.35, 1.0, -1.38), 2.2, 1.0, .74, .3, 0, SCHILF, 0); heil(k, (-.35, 1.08, -.72), .11); pagode(k, (1.4, 0, -.45), 3, 1.0); beet(k, (-1.35, 0, .6), 1.1, .6, 5, 0, (0x8e6bd8, 0x7fae4a, 0xf2b705, 0x5f9440), ZG3); beet(k, (-1.35, 0, 1.4), 1.1, .5, 5, 0, (0xf3a8bc, 0x7fae4a, 0xe0a23a), ZG3)
    kessel(k, (-.05, 0, .6), .9, 0x4a3a30); dreifuss(k, (.65, 0, .85), .9); [vase24(k, (x, 0, z), .8) for x, z in ((.35, .3), (.55, .42))]; pfirsich(k, (1.75, 0, 1.35), .85); E.bambus(k, (1.9, 0, -1.65), 5, 1.4); leute(k, (.2, 0, 1.15), PI, 0xd9a03a, 0xe6bd92); banner24(k, (-1.95, 0, 1.7), 1.6, .6, .45); k.mark('spots', (.2, 0, 1.85), PI)
def n24_temple_1(k):                                                    # Himmelstempel: runde Halle mit dreifachem blauem Dach auf Marmorrund
    bod(k, 4.45, 4.45, ERD, 22); BL = dict(c=0x2f5fa0, c2=0x4a80c0, s=GOL, g=GOL, u=JADE, b=ROT24)
    for i, (r, h) in enumerate(((1.85, .2), (1.55, .19), (1.25, .18))): y = (0, .2, .39)[i]; lat(k, [(r, y), (r, y + h - .04), (r + .04, y + h - .04), (r + .04, y + h)], [MARM2, MARM, MARM], 20, (0, 0, -.45), cap=MARM); [(bx(k, MARM, (math.sin(a) * (r - .03), y + h, math.cos(a) * (r - .03) - .45), (.05, .15, .05))) for a in [q * TAU / 20 for q in range(20)] if math.cos(a) < .93]
    stu(k, (0, 0, 1.36), .7, 6, .12, .095, MARM2); [bx(k, MARM, (e * .39, 0, 1.6), (.07, .34, .5)) for e in (1, -1)]
    def rund24(y0, r0, r1, h, tb): m = 24; k_ = lambda a, r, y: (math.sin(a) * r, y, math.cos(a) * r - .45); [(E.ori(k, [k_(a, r0, y0), k_(b, r0, y0), k_(b, (r0 + r1) / 2, y0 + h * .4), k_(a, (r0 + r1) / 2, y0 + h * .4)], T if tb and i % 3 == 0 else mix(BL['c'], BL['c2'], i % 2), (math.sin(a), .5, math.cos(a))), E.ori(k, [k_(a, (r0 + r1) / 2, y0 + h * .4), k_(b, (r0 + r1) / 2, y0 + h * .4), k_(b, r1, y0 + h), k_(a, r1, y0 + h)], mix(BL['c'], BL['c2'], i % 2), (math.sin(a), .5, math.cos(a))), E.ori(k, [k_(a, r0, y0), k_(b, r0, y0), k_(b, r1 * .8, y0 - .03), k_(a, r1 * .8, y0 - .03)], BL['u'], (0, -1, 0)), E.ori(k, [k_(a, r0, y0 - .04), k_(b, r0, y0 - .04), k_(b, r0, y0), k_(a, r0, y0)], GOL, (math.sin(a), 0, math.cos(a)))) for i, (a, b) in enumerate([(i / m * TAU, (i + 1) / m * TAU) for i in range(m)])]
    Y = .57; lat(k, [(.92, Y), (.92, Y + .8)], ROT24, 16, (0, 0, -.45), cap=False); [k.rod(LACK, (math.sin(a) * .98, Y, math.cos(a) * .98 - .45), (math.sin(a) * .98, Y + .8, math.cos(a) * .98 - .45), .042, 5) for a in [PI / 12 + i * PI / 6 for i in range(12)]]
    for j in range(12):
        with k.at((0, Y, -.45), j * PI / 6), k.at((0, 0, .925)): feld24(k, 'G' if j == 0 else 'gt'[j % 2] if j in (1, 11) else 'g', 0, .02, .42, .7, True)
    for y0, r, h_, c in ((Y + .78, 1.0, .14, JADE), (Y + 1.22, .74, .12, JADE), (Y + 1.6, .5, .12, JADE)): lat(k, [(r, y0), (r, y0 + h_ * .45), (r, y0 + h_)], [T, c], 16, (0, 0, -.45), cap=False)
    rund24(Y + .9, 1.42, .72, .34, True); lat(k, [(.7, Y + 1.2), (.7, Y + 1.32)], ROT24, 16, (0, 0, -.45), cap=False); rund24(Y + 1.33, 1.12, .48, .3, False); lat(k, [(.47, Y + 1.58), (.47, Y + 1.71)], ROT24, 14, (0, 0, -.45), cap=False); rund24(Y + 1.71, .84, .05, .62, False); lat(k, [(.1, 0), (.12, .06), (.05, .12), (.1, .2), (.03, .3), (0, .36)], GOL, 8, (0, Y + 2.31, -.45)); heil(k, (0, 1.42, .72), .12)
    [dreifuss(k, (e * 1.25, 0, 1.55), .95, e > 0) for e in (1, -1)]; [E.kiefer(k, (e * 1.95, 0, -1.95), .75) for e in (1, -1)]; [beet(k, (e * 1.75, 0, 1.0), .6, .5, 4, 0, (0x8e6bd8, 0x7fae4a, 0xf2b705), ZG3) for e in (1, -1)]; [banner24(k, (e * 2.0, 0, 1.75), 1.75, .62, .46) for e in (1, -1)]; k.mark('spots', (0, 0, 2.1), PI)
def n24_siege_0(k):                                                     # Pulverwerkstatt: Bronzekanone, Drachenrakete, Pulverkrüge, offene Halle
    bod(k, 4.45, 4.45, ERD)
    with k.at((0, 0, -1.4)): bx(k, ZG2, (0, 0, 0), (3.8, .1, 1.15)); [k.rod(LACK, (x, .1, z), (x, 1.1, z), .05, 6) for x in (-1.7, -.57, .57, 1.7) for z in (-.42, .45)]; bx(k, ZG, (0, .1, -.45), (3.5, .62, .1)); zd(k, (0, 1.1, 0), 3.4, .9, .72, .3, 0, GRAU, 0); bx(k, HO2, (-1.0, .1, 0), (1.0, .32, .42)); [k.rod(BAMB, (-1.4, .45 + (i // 5) * .05, -.14 + (i % 5) * .07), (-.62, .45 + (i // 5) * .05, -.14 + (i % 5) * .07), .024, 5) for i in range(9)]; [vase24(k, (x, .1, z), .9, 0) for x, z in ((.35, -.1), (.7, .05), (1.05, -.1), (1.4, .05))]
    kanone24(k, (-.75, 0, .55), .5, 1.35); drachenrakete(k, (.85, 0, .55), -.3, 1.15); [k.ball(0x4a4e54, (-1.75 + (i % 3) * .14, .07 + (i // 3) * .11, 1.25 + (i % 2) * .12), .07, 0) for i in range(5)]; rad(k, (1.75, .06, -.35), .3, 0, PI / 2 - .12, HO, .07, HO2); stp(k, (1.55, 0, 1.6), 2, 3, .9, .06, .1, BAMB2, BAMB); leute(k, (.1, 0, .5), 1.2, T, 0xe6bd92); [banner24(k, (e * 2.0, 0, -.55), 1.85, .7, .5) for e in (1, -1)]; k.mark('spots', (.1, 0, 1.5), PI)
# ====================================================================== kleine Bauten
def n24_tower_0(k):                                                     # Ausguck aus Bambus auf Feldsteinsockel, Schilfdach, Signalkorb
    bod(k, 2.85, 2.85, ERD); quader21(k, (0, 0, -.15), 1.35, .65, 1.35, 0, 3, .08, 0x9f9686); [k.rod(BAMB2, (x * .5, .6, z * .5 - .15), (x * .42, 2.75, z * .42 - .15), .055, 6) for x in (1, -1) for z in (1, -1)]; [k.beam(BAMB, (x * .48, .75, .33), (-x * .44, 1.75, .28), .045, .045, 0) for x in (1, -1)]; [k.beam(BAMB, (x * .48, .75, .3), (x * .44, 1.75, -.58), .045, .045, 0) for x in (1, -1)]
    bx(k, HOH, (0, 1.85, -.15), (1.25, .07, 1.25)); [bx(k, BAMB, (0, 1.95 + .13 * j, -.15 + e * .58), (1.2, .04, .04)) for e in (1, -1) for j in (0, 1, 2)]; [bx(k, BAMB, (e * .58, 1.95 + .13 * j, -.15), (.04, .04, 1.2)) for e in (1, -1) for j in (0, 1, 2)]; tuch(k, (0, 2.24, .47), 1.0, .32, 0, T, None, 1); zd(k, (0, 2.72, -.15), .95, .9, .6, .28, 0, SCHILF, 0, n=2); trommel24(k, (-.2, 1.92, -.35), .6, .3)
    ladder(k, (.62, 0, .85), (.42, 1.9, .5)); banner24(k, (-.95, 0, .75), 1.6, .6, .42); k.rod(HO, (1.05, 0, -.75), (1.05, 1.5, -.75), .03, 5); lampion(k, (1.05, 1.42, -.75), 1.1); k.mark('spots', (0, 0, 1.15), PI)
def n24_tower_1(k):                                                     # Wachturm der Großen Mauer: Bogenfenster, Zinnen, Wachhaus, Signalfeuer
    bod(k, 2.85, 2.85, ERD); zm(k, (0, 0, -.1), 1.85, 2.0, 1.85, 0, 9, .13); [bx(k, WM3, (0, y, -.1), (w, .06, w)) for y, w in ((1.25, 1.75), (1.98, 1.66))]
    for a in range(4):
        with k.at((0, 0, -.1), a * PI / 2): [bogenfenster(k, x, 1.42, .845, .24, .4, DUNK if (a + i) % 2 else E.GL, None if (a + i) % 2 else 'g') for i, x in enumerate((-.45, 0, .45))]
    with k.at((0, 0, -.1)): zz(k, 1.72, 1.72, 2.04, 'vhlr', .28, .34)
    bau(k, (-.12, 2.04, -.2), .85, .75, .62, 'ftf', None, None, WM, 0, False, LACK, sockel=False); zd(k, (-.12, 2.66, -.2), .85, .75, .46, .18, 0, GRAU, 0, n=2, fs=.7); bogenfenster(k, 0, .02, .925, .42, .78, HO); [bx(k, IRON, (0, y, .9), (.4, .035, .06)) for y in (.25, .5)]
    k.cyl(IRON, (.58, 2.04, .42), .07, .3, 6, 1.5); k.ball(EMBER, (.58, 2.38, .42), .1, 0, .1, m='g'); k.mark('fire', (.58, 2.42, .42)); k.mark('smoke', (.58, 2.55, .42)); [rolle(k, (e * .52, .5, .92), .72, .24) for e in (1, -1)]; [banner24(k, (e * 1.15, 0, .9), 1.75, .55, .42) for e in (1, -1)]; k.mark('spots', (0, 0, 1.25), PI)
def n24_arms_0(k):                                                      # Schmiede: Kastengebläse, Hochofen, Dadao und Speere
    bod(k, 2.85, 2.85, ERD); bx(k, ZG, (-.15, 0, -1.05), (2.1, .85, .12)); [k.rod(LACK, (x, 0, z), (x, .9, z), .045, 5) for x in (-1.1, .8) for z in (-.95, -.05)]; zd(k, (-.15, .88, -.5), 1.95, .95, .56, .22, 0, GRAU, 0, n=2)
    with k.at((.95, 0, -.15)): lat(k, [(.34, 0), (.3, .4), (.2, .8), (.15, 1.1), (.18, 1.14)], [ZG2, ZIE, ZG2, ZG3], 8, cap=DUNK); bx(k, DUNK, (0, .1, .28), (.24, .24, .06)); k.ball(EMBER, (0, .2, .31), .085, 0, .1, m='g'); k.mark('fire', (0, .22, .34)); k.mark('smoke', (0, 1.22, 0)); bx(k, HO2, (-.52, .06, .05), (.5, .26, .24)); k.rod(HO, (-.76, .2, .05), (-.95, .2, .05), .018, 4)
    anvil(k, (-.1, 0, .35), .3); staender24(k, (-.75, 0, .15), .1, .6, 4); bx(k, HO2, (.2, 0, .92), (.62, .2, .26)); [swd(k, (0 + i * .2, .22, .92), 0, 0, .3, 0xd4d9de, GOL, PI / 2) for i in range(3)]; vase24(k, (1.15, 0, .55), .9); leute(k, (.05, 0, 0), .3, T, 0xe6bd92); banner24(k, (-1.15, 0, .95), 1.5, .52, .4); k.mark('spots', (-.2, 0, 1.2), PI)
def n24_know_0(k):                                                      # Sternwarte und Akademie: Backsteinplattform mit Armillarsphäre, Halle, Schildkrötenstele, Schriftrollen
    bod(k, 2.85, 2.85, ERD); bx(k, ZG2, (-.3, 0, -.75), (1.95, .16, 1.05)); bau(k, (-.32, .16, -.8), 1.65, .75, .8, 'gtg', 'm', None, ROT24, 0, True); zd(k, (-.32, 1.1, -.8), 1.65, .75, .58, .24, 0, GRUND, n=2, fs=.9)
    with k.at((.92, 0, -.55)): zm(k, (0, 0, 0), .85, .95, .85, 0, 4, .05); [rng_(k, (0, 1.32, 0), .26, a, b, GOL) for a, b in ((0, 0), (PI / 2, .3), (0, PI / 2 - .4))]; k.ball(INDI, (0, 1.32, 0), .08, 0); [k.rod(0x8a6a3a, (math.sin(a) * .22, .95, math.cos(a) * .22), (math.sin(a) * .13, 1.14, math.cos(a) * .13), .022, 4) for a in (.8, 2.4, 3.9, 5.5)]; stu(k, (0, 0, .43), .34, 5, .1, .18, WM3)
    with k.at((-1.0, 0, .45)): k.blob(MARM3, (0, .1, 0), (.17, .1, .23), 0, .05); k.ball(MARM3, (0, .15, .25), .07, 0); bx(k, ZG3, (0, .17, -.02), (.24, .55, .08)); k.ball(ZG3, (0, .74, -.02), (.13, .07, .05), 0); [qd(k, DUNK, (0, .26 + i * .09, .023), (.16, .025)) for i in range(5)]
    bx(k, HO2, (-.25, 0, .5), (.6, .16, .26)); [k.rod(PAP, (-.43 + i * .13, .19, .42), (-.43 + i * .13, .19, .6), .026, 6) for i in range(4)]; leute(k, (-.25, 0, .2), 0, 0x7f9fb8, 0xe6bd92); [leute(k, (x, 0, 1.0), PI, c, 0xe6bd92, .8) for x, c in ((-.5, T), (0, KALK))]; E.bambus(k, (1.15, 0, .85), 3, 1.0); banner24(k, (.55, 0, 1.15), 1.4, .5, .38); k.mark('spots', (-.25, 0, 1.25), PI)
def n24_castle_0(k):                                                    # Passfestung (Shanhaiguan): Ziegelmauern, Ecktürme, zweigeschossiges Torhaus, Innenhalle, Signalfeuer
    bod(k, 6.0, 6.0, ERD, 24); W = 2.55
    for a, b, l in (((0, -W), 0, 5.1), ((-W, 0), PI / 2, 5.1), ((W, 0), -PI / 2, 5.1)):
        with k.at((a[0], 0, a[1]), PI if a[1] < 0 else -b): zm(k, (0, 0, 0), l, 1.15, .6, 0, 4, .05, seiten=(0, 2)); zz(k, l - .6, .52, 1.15, 'v', .24, .4)
    for e in (1, -1):
        with k.at((e * 1.6, 0, W)): zm(k, (0, 0, 0), 1.7, 1.15, .6, 0, 4, .05, seiten=(0, 2)); zz(k, 1.0, .52, 1.15, 'v', .24, .4)
        for z in (W, -W):
            zm(k, (e * W, 0, z), .98, 1.55, .98, 0, 6, .07); bx(k, WM3, (e * W, 1.55, z), (.92, .05, .92)); [bogenfenster(k, e * W + x, 1.12, z + .455, .15, .26) for x in (-.2, .2)] if z > 0 else None
            with k.at((e * W, 0, z)): zz(k, .92, .92, 1.6, 'vhlr', .2, .3); bau(k, (0, 1.6, 0), .5, .5, .5, 'f', 'f', 'f', ROT24, 0, False, LACK, sockel=False); zd(k, (0, 2.1, 0), .52, .52, .4, .2, 0, GRAU, None, .2, n=2, fs=.6)
        zm(k, (e * .74, 0, W), .56, 1.45, .92, 0, 5, .03); rolle(k, (e * .74, .45, W + .48), .8, .26)
    bx(k, WM2, (0, 1.12, W), (1.0, .33, .86)); bx(k, WM3, (0, 1.45, W), (2.1, .07, .98)); [bx(k, HO2, (e * .42, .04, W + .28), (.04, 1.05, .42)) for e in (1, -1)]; pavillon24(k, (0, 1.52, W), 1.65, .55, .5, .1, 5, GRAU, 0); zk(k, (0, 2.12, W), 1.65, .55, 1.2, .4, .22, .22, GRAU, .16, 1); bau(k, (0, 2.36, W), 1.15, .38, .36, 'FfF', None, 'fFf', ROT24, 0, False, LACK, sockel=False); zd(k, (0, 2.72, W), 1.2, .42, .42, .22, 0, GRAU, n=2, fs=.8); bx(k, 0x1f3a5a, (0, 2.0, W + .42), (.5, .17, .03)); [qd(k, GOL, (x, 2.03, W + .438), (.08, .1)) for x in (-.13, .13)]
    terr(k, (0, 0, -.85), 2.9, 2.0, .28, (0,), .7, MARM2); bau(k, (0, .28, -.9), 2.3, 1.35, 1.0, 'mgGtGgm', 'gg', None, ROT24, 0, True); zk(k, (0, 1.45, -.9), 2.3, 1.35, 1.6, .85, .42, .34, GRUND); bau(k, (0, 1.8, -.9), 1.55, .8, .5, 'FgF', 'F', None, ROT24, 0, True, sockel=False); zd(k, (0, 2.46, -.9), 1.55, .82, .76, .34, 0, GRUND, fs=1.1)
    k.cyl(IRON, (1.8, 0, -1.75), .1, .5, 6, 1.6); k.ball(EMBER, (1.8, .55, -1.75), .13, 0, .1, m='g'); k.mark('fire', (1.8, .6, -1.75)); k.mark('smoke', (1.8, .8, -1.75)); kanone24(k, (-1.6, 0, .9), .3, 1.1); staender24(k, (1.55, 0, .7), -.5, .8, 5); trommel24(k, (1.5, 0, 1.55), 1.0, -.4); [leute(k, (e * .4, 0, 1.4), PI, T, 0xe6bd92) for e in (1, -1)]; [banner24(k, (e * 1.65, 1.15, W - .1), 1.5, .62, .46, 0, e) for e in (1, -1)]; k.mark('spots', (0, 0, 2.85), PI)
def n24_store_0(k):                                                     # Kaiserlicher Speicher: runde Kornspeicher mit Kegeldach, Lagerhaus, Reisballen
    bod(k, 4.4, 2.9, ERD)
    for x, z, s in ((-1.5, -.6, 1.0), (-.55, -.75, .88)):
        with k.at((x, 0, z), 0, s): lat(k, [(.42, 0), (.42, .1)], ZG2, 12); lat(k, [(.4, .1), (.43, .55), (.4, .85)], [LEH, KALK24], 12, cap=False); lat(k, [(.435, .5), (.435, .58)], T, 12, cap=False); lat(k, [(.58, .82), (.3, 1.12), (.05, 1.32)], [SCHILF['c'], SCHILF['c2']], 12); k.ball(GOL, (0, 1.36, 0), .06, 0); bx(k, HO, (0, .14, .4), (.22, .32, .06))
    bau(k, (1.05, .12, -.72), 1.7, .85, .82, 'fvtf', 'z', None, ZG); bx(k, ZG2, (1.05, 0, -.72), (1.9, .13, 1.02)); zd(k, (1.05, .94, -.72), 1.7, .85, .56, .2, 0, GRAU, 0, n=2); reissack(k, (.35, 0, .6), 3, 4); [sck(k, (x, 0, z), 1.0, 0xe6d8b0) for x, z in ((-.75, .5), (-.5, .66))]; [vase24(k, (1.4 + i * .3, 0, .55 + .1 * (i % 2)), 1.15) for i in range(3)]; karre(k, (-1.4, 0, .75), .4, None, HO2, .95); leute(k, (-.15, 0, .95), .4, T, 0xe6bd92); banner24(k, (-2.0, 0, .3), 1.6, .6, .45); k.mark('spots', (.1, 0, 1.15), PI)
def n24_wood_0(k):                                                      # Holz- und Bambusplatz: Stangenbündel, Sägebock, Schuppen
    bod(k, 4.4, 2.9, ERD)
    with k.at((-1.15, 0, -.65)): [k.rod(BAMB2, (x, 0, z), (x, .88, z), .045, 5) for x in (-.75, .75) for z in (-.38, .42)]; zd(k, (0, .86, 0), 1.55, .8, .52, .2, 0, SCHILF, 0, n=2); brt(k, (0, 0, 0), 5, .5, 1.1, 0, HOH, HO2)
    stp(k, (.75, 0, -.8), 3, 3, 1.4, .1, 0, 0x8a5a40, HOH); [k.rod(mix(BAMB, BAMB2, k.R()), (1.45 + .11 * (i % 4), .06 + .1 * (i // 4), -1.2), (1.45 + .11 * (i % 4), .06 + .1 * (i // 4), .2), .045, 6) for i in range(11)]; [k.beam(HO, (x + e * .14, 0, .65), (x - e * .14, .45, .65), .05, .05, 0) for x in (.25, .95) for e in (1, -1)]; lg(k, (.6, .32, .65), 1.15, .09, 0, 0x8a5a40)
    axe(k, (-.9, .05, .7), .4, .3, .55); k.cyl(0x8a5a40, (-.85, 0, .72), .13, .16, 8); E.bambus(k, (1.85, 0, .85), 6, 1.6); E.bambus(k, (-1.95, 0, .7), 5, 1.4); leute(k, (.6, 0, 1.0), PI, T, 0xe6bd92); banner24(k, (-.3, 0, 1.2), 1.5, .55, .4); k.mark('spots', (0, 0, .95), PI)
def n24_stone_0(k):                                                     # Marmorbruch: weiße Blöcke auf Rollen, Karstfels, halbfertiger Löwe, Dreibein
    bod(k, 4.4, 2.9, ERD); [k.rock(mix(0xb8b4a8, 0x98968e, k.R()), (x, 0, z), (w, h, d), 13) for x, z, w, h, d in ((-1.6, -.95, .6, 1.3, .5), (-.75, -1.1, .6, 1.75, .42), (.15, -1.05, .55, 1.05, .45))]; [k.blob(0x6f9a48, (x, y, z), (.16, .09, .14), 0, .15) for x, y, z in ((-1.55, 1.25, -.9), (-.75, 1.7, -1.05))]
    [bx(k, mix(MARM, MARM2, k.R()), p, d) for p, d in (((.95, 0, -.9), (.6, .3, .42)), ((1.6, 0, -.9), (.55, .3, .42)), ((1.25, .3, -.9), (.6, .28, .4)))]; [k.rod(HO2, (-1.75 + i * .24, .05, .05), (-1.75 + i * .24, .05, .65), .045, 6) for i in range(4)]; bx(k, MARM, (-1.4, .1, .35), (.8, .34, .42)); [bx(k, ROPE, (x, .095, .35), (.04, .35, .44)) for x in (-1.6, -1.2)]
    [k.rod(BAMB2, (.15 + math.sin(a) * .5, 0, .25 + math.cos(a) * .42), (.15, 1.35, .25), .04, 5) for a in (.5, 2.6, 4.7)]; k.rod(ROPE, (.15, 1.3, .25), (.15, .5, .25), .012, 3); bx(k, MARM, (.15, .22, .25), (.36, .28, .3)); loewe(k, (1.45, 0, .55), 1.35, -.4, MARM); leute(k, (-.75, 0, .75), -1.3, T, 0xe6bd92); axe(k, (-.35, 0, 1.0), .2, .35, .5, IRON); banner24(k, (2.0, 0, -.35), 1.55, .58, .42); k.mark('spots', (.4, 0, .95), PI)
def n24_harbor_0(k):                                                    # Hafen der Schatzflotte: Ziegelkai, Lagerhaus, Leuchtpagode, Dschunke am Steg
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, ERD)
    see(k); quader21(k, (0, -.45, -.25), 4.4, .67, 1.1, 0, 4, .04, WM, seiten=(0, 1, 3)); bx(k, WM3, (0, .2, -.25), (4.32, .035, 1.02)); [steg(k, x, .7, .25, 2.7, (HOH, 0xa07a50), HO) for x in (-1.45, .45)]; stu(k, (1.5, -.45, .55), .5, 5, .1, .13, WM3); bx(k, ZG2, (-.65, 0, -1.85), (2.5, .11, 1.02)); bau(k, (-.65, .1, -1.85), 2.3, .85, .88, 'flvlf', 'zz', None, ROT24, 0, False, LACK); zd(k, (-.65, .98, -1.85), 2.3, .85, .7, .28)
    with k.at((1.55, 0, -1.5)):                                          # Leuchtpagode
        y, r = .12, .38; k.cyl(MARM2, (0, 0, 0), .5, .12, 8, ph=PI / 8)
        for i in range(3): lat(k, [(r, y), (r * .95, y + .48)], (KALK24, ROT24, KALK24)[i], 8, (0, 0, 0), PI / 8, cap=False); bogenfenster(k, 0, y + .06, r * .93, r * .5, .34, E.GL if i == 2 else DUNK, 'g' if i == 2 else 'v'); achtdach(k, (0, y + .44, 0), r * 1.5, r * .8, .16, GRAU, .09, False, i == 0); y += .58; r *= .84
        lat(k, [(r * 1.15, y - .02), (.06, y + .22), (.03, y + .3), (.07, y + .36), (0, y + .5)], [GRAU['c'], GOL, GOL], 8, ph=PI / 8); k.mark('fire', (0, y - .35, .3))
    with k.at((-.5, -.42, 1.55)): dschunke24(k)
    [ballen(k, (x, .22, -.45), .95, KALK) for x in (-1.2, -.9)]; [vase24(k, (x, .22, -.4), 1.05) for x in (-.5, -.25)]; reissack(k, (.35, .22, -.5), 2, 3); [banner24(k, (x, .2, .08), 1.65, .6, .45) for x in (-2.02, 2.02)]; [lampenpfahl(k, (x, .2, .12), .95, 1) for x in (-1.05, .85)]; leute(k, (.45, .22, 0), 0, T, 0xe6bd92); k.mark('spots', (-.4, .2, .1), PI)
def dschunke24(k, L=1.75):
    """Kleine Dschunke am Steg: hohes Heck, Lattensegel; Wasserlinie y .42"""
    W = lambda t: .27 * (1 - .3 * abs(t) ** 3); Y = lambda t: .64 + .16 * max(0, -t) ** 2 + .08 * max(0, t) ** 2
    for i in range(6):
        t0, t1 = -1 + i / 3, -1 + (i + 1) / 3; z0, z1 = t0 * L / 2, t1 * L / 2
        for e in (1, -1): E.zwei(k, [(e * W(t0) * .7, .28, z0), (e * W(t1) * .7, .28, z1), (e * W(t1), Y(t1), z1), (e * W(t0), Y(t0), z0)], mix(HO2, 0x8a5a3a, k.R())); k.beam(LACK, (e * W(t0), Y(t0), z0), (e * W(t1), Y(t1), z1), .04, .05, 0)
        E.ori(k, [(-W(t0) * .9, .5, z0), (W(t0) * .9, .5, z0), (W(t1) * .9, .5, z1), (-W(t1) * .9, .5, z1)], HOH)
    [bx(k, HO2, (0, .28, e * L / 2), (.38, .5, .04)) for e in (1, -1)]; bx(k, ROT24, (0, .5, -.66), (.38, .3, .32)); zd(k, (0, .8, -.66), .3, .3, .14, .08, 0, GRAU, 0, .04, n=1, fs=.4); [k.ball(KALK, (e * .16, .62, L / 2 + .03), .035, 0) for e in (1, -1)]
    k.rod(HO, (0, .5, .12), (0, 1.75, .12), .028, 5); [E.zwei(k, [(-.3 - .03 * i, .85 + i * .2, .16), (.34, .8 + i * .2, .16), (.36, .985 + i * .2, .16), (-.33 - .03 * i, 1.035 + i * .2, .16)], T if i % 2 == 0 else 0xd98a4a) for i in range(4)]; [k.rod(HO, (-.33, .84 + i * .2, .18), (.38, .79 + i * .2, .18), .012, 3) for i in range(5)]
# ====================================================================== Mauern und Tor
def n24_walls_c(k):
    k.ao = .6; k.aos = .5; zm(k, (0, 0, 0), .76, 1.06, .76, 0, 5, .05); bx(k, WM3, (0, 1.06, 0), (.7, .05, .7)); zz(k, .68, .68, 1.11, 'vhlr', .2, .34); k.cyl(IRON, (0, 1.11, 0), .07, .12, 6, 1.5); k.ball(0x3a2a20, (0, 1.24, 0), .07, 0); k.rod(HO, (.26, 1.1, .26), (.26, 1.75, .26), .018, 4); k.add([(.26, 1.73, .26), (.5, 1.64, .26), (.26, 1.53, .26)], [(0, 1, 2), (2, 1, 0)], T, 't', jit=0)
def n24_walls_a(k):
    k.ao = .6; k.aos = .35
    with k.at((.375, 0, 0)): zm(k, (0, 0, 0), .76, .67, .54, 0, 3, .03, seiten=(0, 2)); bx(k, WM3, (0, .66, 0), (.76, .04, .5)); zz(k, .75, .46, .7, 'v', .22, .375); bx(k, WM2, (0, .7, -.19), (.75, .07, .07))
def n24_gates(k):                                                       # Passtor: Ziegelbastion mit Bogen, zweigeschossiges Torhaus, beschlagene Lackflügel
    bod(k, 4.4, 1.5, ERD, 18); k.ao = .9; k.aos = .5
    for s in (1, -1):
        with k.at((s * 1.95, 0, 0)): zm(k, (0, 0, 0), .6, .67, .54, 0, 3, .03, seiten=(0, 2)); bx(k, WM3, (0, .66, 0), (.6, .04, .5)); zz(k, .6, .46, .7, 'v', .22, .3)
        zm(k, (s * 1.24, 0, 0), .9, 1.62, 1.2, 0, 8, .03); [rolle(k, (s * 1.24, .55, e * .61), .85, .28, 0 if e > 0 else PI) for e in (1, -1)]
        for e in (1, -1): P = [(s * .8, 1.02)] + [(s * .8 * math.cos(a), 1.02 + .3 * math.sin(a)) for a in (.35, .75, 1.15, PI / 2)] + [(0, 1.62), (s * .8, 1.62)]; E.ori(k, [(x, y, e * .55) for x, y in P], WM, (0, 0, e))
        A = [(s * .8 * math.cos(a), 1.02 + .3 * math.sin(a)) for a in (0, .35, .75, 1.15, PI / 2)]; [E.ori(k, [(x0, y0, .55), (x1, y1, .55), (x1, y1, -.55), (x0, y0, -.55)], WM2, (0, -1, 0)) for (x0, y0), (x1, y1) in zip(A, A[1:])]; [k.beam(WM3, (x0, y0 + .02, e * .57), (x1, y1 + .02, e * .57), .06, .1, 0) for (x0, y0), (x1, y1) in zip(A, A[1:]) for e in (1, -1)]
    bx(k, WM3, (0, 1.62, 0), (3.3, .07, 1.16))
    with k.at((0, 1.69, 0)): zz(k, 3.2, 1.12, 0, 'vh', .22, .38)
    pavillon24(k, (0, 1.69, 0), 1.9, .52, .55, .1, 5, GRAU, 0); zk(k, (0, 2.32, 0), 1.9, .52, 1.4, .36, .22, .26, GRAU, .16, 1); bau(k, (0, 2.56, 0), 1.35, .34, .34, 'fFf', None, 'fFf', ROT24, 0, False, LACK, sockel=False); zd(k, (0, 2.9, 0), 1.4, .38, .42, .24, 0, GRAU, n=2, fs=.85); bx(k, 0x1f3a5a, (0, 2.12, .4), (.55, .18, .03)); [qd(k, GOL, (x, 2.16, .418), (.08, .1)) for x in (-.15, 0, .15)]
    with k.part('door', (0, 0, 0)): [bx(k, mix(LACK, ROT24, k.R()), (-.66 + i * .19, .04, 0), (.18, 1.18, .07)) for i in range(8)]; [bx(k, IRON, (0, y, 0), (1.52, .05, .09)) for y in (.2, 1.02)]; [k.ball(GOL, (x, y, e * .045), .028, 0) for x in (-.6, -.36, -.12, .12, .36, .6) for y in (.35, .52, .69, .86) for e in (1, -1)]; [disc(k, T, (e * .2, .62, .05), .1, 8) for e in (1, -1)]
# ====================================================================== Verzeichnis
_G = dict(globals())
ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_24|fhome_24_\d(_[bc])?|uniq_24|n24_\w+)$', n)}
