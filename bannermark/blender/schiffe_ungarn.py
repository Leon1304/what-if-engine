# Schiffe von Volk 56 Ungarn (Gruppe m56) aus dem Baukasten schiffe.py: die Donau-Naszád, ein sehr schmales Ruderboot der Flussmannschaft mit Kanone im Bug, neun Riemen je Seite, Ruderern an Bord, kleinem Dreieckssegel und geschnitztem
# Pferdekopf am Heck (u_war_v56); dazu der Bőgőshajó, der Getreidekahn der Donau und Theiß mit eingerolltem Bug wie eine Geigenschnecke, Schilfdach über der Achterlast und Tulpe im Segel (u_cog_v56, u_troop_v56).
from schiffe import *
import ungarn as P
from ungarn import KALK, LEI, PAP, MAI, GRU, BLA, SCH, SCH2, SCH3, HO, HO2, HOD, HOH, bx, fl, mt
EI, EI2, NUS = 0xb98a58, 0x9a6d42, 0x5e4028
def planken(top): return lambda j, i: top(i) if j == 0 else (mix(EI, EI2, (j * .45 + i * .17) % 1), 'v') if j < 3 else (mix(NUS, HOD, (i * .37) % 1), 'v')
def bordmuster(k, h, U, y, r=.06, o=.02):
    """Gemalte Rauten und Tulpen im Wechsel auf dem oberen Plankengang, beide Seiten"""
    for s in (1, -1):
        for i, u in enumerate(U):
            yy = h.top(u) - y; O = lambda a, b: h.q(u + a * r / h.L, yy + b * r, o, s)
            if i % 2: fq(k, [O(-.7, 0), O(0, 1), O(.7, 0), O(0, -1)], (s, 0, 0), MAI, jit=0)
            else: [fq(k, Q, (s, 0, 0), c, jit=0) for Q, c in (([O(-.2, -.9), O(.2, -.9), O(.75, -.1), O(-.75, -.1)], LEI), ([O(-.75, -.1), O(-.25, -.1), O(-.8, 1)], LEI), ([O(-.3, -.1), O(.3, -.1), O(0, 1)], LEI), ([O(.25, -.1), O(.75, -.1), O(.8, 1)], LEI))]
def steuer(k, h, s=1.):
    """Langes Steuerruder über dem Heck, Blatt in Spielerfarbe"""
    x, y, z = bug(h, -1, .1, .1); a, b = Vector((.12, y + .2 * s, z + .55 * s)), Vector((.16, -.16, z - .5 * s)); k.rod(PINE, a, b, .021 * s, 5); r = (b - a).normalized(); e = Vector((0, .04, 0)) * s; two(k, [b - e, b + e, b + r * .3 * s + e * 1.5, b + r * .3 * s - e * 1.5], [(0, 1, 2, 3)], T, 't')
def ruderer(k, p, c=T, haut=0xe0ac82, s=1., hut=0):
    """Sitzender Ruderer, nur Oberkörper: Hemd oder Wams, Schärpe, Filzkappe"""
    with k.at(p, 0, s): lat(k, [(.088, 0), (.092, .04), (.095, .1), (.072, .23), (.03, .26)], [PAP if c != PAP else LEI, c, c, c], 6, cap=False, m='t' if c is T else 'v'); k.ball(haut, (0, .315, .005), .058, 0); k.ball(0x3a2a20, (0, .325, -.022), .056, 0); lat(k, [(.066, .345), (.06, .4), (0, .425)] if hut == 0 else [(.062, .345), (.07, .43), (0, .435)], T if c != T else (0x3a2f2a, PAP)[hut], 6, cap=False, m='t' if c != T else 'v')
def pferdekopf(k, p, s=1., ry=0, c=HOH):
    """Vollplastischer geschnitzter Pferdekopf als Stevenzier, Blick nach +z"""
    with k.at(p, ry, s):
        k.tube(c, [(0, -.16, -.06), (0, .02, -.03), (0, .16, .02), (0, .24, .07)], [.075, .07, .058, .05], 6); k.tube(c, [(0, .245, .05), (0, .2, .16), (0, .13, .25)], [.052, .046, .034], 6); [k.cone(c, (e * .03, .28, .035), .02, .08, 4) for e in (1, -1)]; k.tube(PAP, [(0, .3, .02), (0, .2, -.045), (0, .02, -.1), (0, -.14, -.13)], [.016, .034, .034, .02], 4); [k.ball(0x1a1412, (e * .043, .225, .1), .012, 0) for e in (1, -1)]; lat(k, [(.054, 0), (.054, .022)], MAI, 6, (0, .172, .19), rx=.95 + PI / 2, cap=False)
def buggeschuetz(k, p, s=1.):
    """Bronzene Schlange auf Bohlenlafette, Rohr ragt über den Bug"""
    with k.at(p, 0, s): [k.box(HO2, (q * .085, .0, .0), (.05, .12, .46), b=0) for q in (1, -1)]; k.box(HOD, (0, .0, -.12), (.13, .07, .1), b=0); lat(k, [(0, -.36), (.04, -.35), (.045, -.31), (.085, -.27), (.075, .1), (.06, .5), (.078, .52), (.078, .57), (.045, .575)], [BRONZE, BRONZE, tint(BRONZE, 1.15), BRONZE, BRONZE, tint(BRONZE, 1.15), tint(BRONZE, 1.15), 0x1a1412], 8, (0, .15, .02), cap=0x1a1412, rx=PI / 2 - .05); k.rod(EISEN, (-.13, .13, .02), (.13, .13, .02), .02, 5)
EISEN = 0x5c6068
def u_war_v56(k):
    h = rumpf(k, 4.3, .43, .43, .16, .26, -.27, (.34, .26), planken(lambda i: (T, 't')), deck=.25, n=14, e=2.7, rail=NUS, ends=(NUS, NUS), full=.62, pb=3, strips=3)
    decks(k, h, (0xd2a86c, 0xb0854e), HO2); [stem(k, h, q, NUS, .045, .1) for q in (1, -1)]; bordmuster(k, h, [-.78 + .13 * i for i in range(13)], .085)
    buggeschuetz(k, (0, .47, 1.79), .92); [k.ball(0x3f434a, (-.17 + i * .055, .435, 1.52 - .02 * i), .03, 0) for i in range(3)]; x, y, z = bug(h, -1); pferdekopf(k, (0, y + .14, z + .02), .95, PI)
    [k.box(HOH, (0, .33, -.88 + i * .3), (.72, .035, .1), b=0) for i in range(5)]
    for i in range(5):
        for s in (1, -1): ruderer(k, (s * .2, .345, -.89 + i * .3), (T, LEI, T, PAP, T)[(i + (s < 0)) % 5], (0xe0ac82, 0xc98f66, 0xb47a52)[(i + (s > 0)) % 3], .84, (i + (s > 0)) % 2)
    riemen(k, .43, .26, 9, -1.16, .275, PINE, None, .62, -.2); steuer(k, h); cask(k, (.19, .25, .76), .42)
    def m(k): lateiner(k, 0, 1.72, 1.75, .26, .66, (T, T), 't', .5, LEI, .036, HO2, 5); pennon(k, (0, 1.72, 0), .55, .17); k.ball(MAI, (0, 1.74, 0), .035, 0)
    mast_(k, m, .25, .16)
def schnecke(k, p, s=1., c=NUS):
    """Eingerollter Bug des Bőgőshajó: Holzspirale mit gelber Rosette, wie der Kopf einer Geige"""
    with k.at(p, 0, s):
        O = (0, .34, -.06); P_ = [(0, -.18, -.14), (0, .02, -.25)] + [(0, O[1] + math.cos(a) * r, O[2] + math.sin(a) * r) for a, r in [(PI * 1.5 + i * PI / 4, .27 - .019 * i) for i in range(10)]]
        k.tube(c, P_, [.085, .08] + [.075 - .004 * i for i in range(10)], 6); [lat(k, [(.075, 0), (.05, .035), (0, .04)], MAI, 7, (e * .05, O[1], O[2]), rz=-e * PI / 2, cap=False) for e in (1, -1)]; lat(k, [(.1, 0), (.1, .07)], T, 7, (0, .0, -.25), cap=False, m='t')
def segelbild(k, f, nx, ny, w, h, Q, c, ci=None, cj=None, o=.02):
    """Zeichnung auf beiden Seiten des Rahsegels: Q = Vielecke in Metern um die Segelmitte"""
    ci, cj = ci or nx / 2, cj or ny / 2
    def g(x, y): u, v = ci + x / w * nx, cj - y / h * ny; i, j = max(0, min(nx - 1, math.floor(u))), max(0, min(ny - 1, math.floor(v))); a, b = u - i, v - j; q = [f(i, j), f(i + 1, j), f(i, j + 1), f(i + 1, j + 1)]; return [q[0][n] * (1 - a) * (1 - b) + q[1][n] * a * (1 - b) + q[2][n] * (1 - a) * b + q[3][n] * a * b for n in range(3)]
    def halb(p, a, w_, s):                                                # Vieleck an der Geraden Achse a = w_ abschneiden, damit es genau auf den flachen Feldern des Tuchs liegt
        R = []
        for (P1, P2) in zip(p, p[1:] + p[:1]):
            u, v = (P1[a] - w_) * s, (P2[a] - w_) * s
            if u >= 0: R.append(P1)
            if u * v < 0: t = u / (u - v); R.append((P1[0] + (P2[0] - P1[0]) * t, P1[1] + (P2[1] - P1[1]) * t))
        return R
    for P0 in Q:
        for i in range(nx):
            for j in range(ny):
                p = list(P0)
                for a, w_, s in ((0, (i - ci) * w / nx + 1e-5, 1), (0, (i + 1 - ci) * w / nx - 1e-5, -1), (1, (cj - j) * h / ny - 1e-5, -1), (1, (cj - j - 1) * h / ny + 1e-5, 1)): p = halb(p, a, w_, s) if len(p) > 2 else []
                if len(p) < 3 or abs(sum(A[0] * B[1] - B[0] * A[1] for A, B in zip(p, p[1:] + p[:1]))) < 2e-4: continue
                P_ = [g(x, y) for x, y in p]; [fq(k, [(x, y, z + e * o) for x, y, z in P_], (0, 0, e), c, jit=0) for e in (1, -1)]
def tulpensegel(k, f, w, h, r):
    """Große Tulpe mit zwei Blättern"""
    q = lambda L: [[(x * r, y * r) for x, y in p] for p in L]; segelbild(k, f, 5, 4, w, h, q([[(-.22, -.1), (.22, -.1), (.55, .2), (-.55, .2)], [(-.55, .2), (-.2, .2), (-.3, .55), (-.62, .85)], [(-.2, .2), (.2, .2), (.16, .5), (0, .9), (-.16, .5)], [(.2, .2), (.55, .2), (.62, .85), (.3, .55)]]), LEI); segelbild(k, f, 5, 4, w, h, q([[(-.05, -.8), (.05, -.8), (.05, -.1), (-.05, -.1)], [(0, -.75), (.5, -.35), (.55, -.05), (.12, -.4)], [(0, -.75), (-.12, -.4), (-.55, -.05), (-.5, -.35)]]), MAI)
def kahn_(big):
    """Bőgőshajó: flacher, völliger Donaukahn; groß = Truppenschiff (Deck .5), sonst Lastkahn (Deck .32)"""
    L, W, D = (5.4, .98, .5) if big else (3.9, .75, .32); H = 2.75 if big else 2.25; s = 1.32 if big else 1.; zb = -L / 2 * .5
    def g(k):
        h = Hull(L, lambda u: W * (1 - .9 * abs(u) ** 3.8), lambda u: D + .24 + (.4 if u > 0 else .24) * abs(u) ** 4, lambda u: -.34 + .26 * abs(u) ** 4, .74, (.32, .26)); shell(k, h, planken(lambda i: (T, 't')), 14 if big else 12, 4, D, .055, .022, strips=5, rail=NUS, ends=(NUS, NUS)); stem(k, h, -1, NUS, .055, .16); bordmuster(k, h, [-.8 + 1.6 * i / 12 for i in range(13)] if big else [-.78 + 1.56 * i / 10 for i in range(11)], .1 if big else .085, .075 if big else .062)
        x, y, z = bug(h, 1); schnecke(k, (0, y - .02, z + .12), 1.15 if big else .92)
        # Schilfdach wie auf den Langhäusern, darunter die Ladung
        l = (.98 if not big else 1.3); B = W * 1.36; y = D + .5 * s ** .5
        with k.at((0, 0, zb)): [k.rod(HO2, (q * B * .46, D, e * l * .46), (q * B * .46, y + .03, e * l * .46), .03, 5) for q in (1, -1) for e in (1, -1)]; P.dach(k, B, l - .1, y, .42 * s, n=3, band=(1,), ov=.08, oz=.07, knauf=None, dick=.07)
        [sack(k, (x * s, D, zb + z * s), c) for x, z, c in ((-.3, .2, LEI), (-.12, .34, 0xd9c49a), (-.3, -.12, 0xd9c49a), (-.05, .02, LEI))]; [cask(k, (.3 * s, D, zb + z * s), .72) for z in (-.18, .16)]; steuer(k, h, 1.15 if big else 1.)
        def m(k): f = rah(k, 0, H * .9, 1.6 * s, 1.5 * s, H * .8, .92 if big else .82, .36, None, False, .052, True, LEI, HO2); tulpensegel(k, f, 1.55 * s, H * .8 - .87, .5 * s ** .8); k.ball(MAI, (0, H * .9 + .03, 0), .05, 0)
        with k.part('mast', (0, D, .3)): m(k)
        Z = (-.7, -.1, .5, 1.1) if big else (-.5, .05, .6); [oars(k, q, (W, D + .28, 0), Z, (-.24, .1), (.66, -D - .22), .022, bl=.22, bw=.08) for q in (1, -1)]
        if big: buggeschuetz(k, (0, D + .06, L / 2 * .76), .95)
        else: k.cyl(ROPE, (0, D, L / 2 * .7), .1, .06, 8)
    return g
def sack(k, p, c, s=1.): x, y, z = p; lat(k, [(.09, 0), (.12, .07), (.09, .17), (.03, .21), (.05, .25)], c, 6, (x, y, z), s=s)
ALL = {'u_war_v56': lift(u_war_v56), 'u_cog_v56': lift(kahn_(False)), 'u_troop_v56': lift(kahn_(True))}
