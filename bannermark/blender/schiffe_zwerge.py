# Schiffe von Volk 53 Zwerge (Gruppe m53) aus dem Baukasten schiffe.py: das Eisenklad, ein gedrungenes Schiff ganz aus genieteten Eisenplatten mit schrägem Geschützkasten (je Seite zwei Stückpforten), kurzem Schlot,
# Rammsporn und bärtigem Eisengesicht am Bug, klappbarer Stummelmast mit Fahne (u_war_v53); dazu der Erzkahn und der Große Erzkahn: Kastenkähne mit eisernen Bändern und kurzen Riemen (u_cog_v53, u_troop_v53).
from schiffe import *
from zwerge import GR, GR2, GR3, EIS, EIS2, STA, GLD, RUN, FEN, DU, PLD, HO, HO2, HOH, bx, fl, perle, schild, stumpf, dach, lore, barren, runenband, zeichen53, qz
from volk_zwerge import rune
from schlank import stange
from mathutils import Matrix
EI1, EI3, ROST = 0x5a626c, 0x7b858f, 0x8a5a3c
def fahne53(k, y, z, w, h, c=T):
    """Eckiges Banner quer am Mast, unten in Zinnen geschnitten, Zeichen auf beiden Seiten"""
    two(k, [(-w / 2, y, z), (w / 2, y, z), (w / 2, y - h, z + .05), (w / 6, y - h, z + .05), (w / 6, y - h * .88, z + .045), (-w / 6, y - h * .88, z + .045), (-w / 6, y - h, z + .05), (-w / 2, y - h, z + .05)], [(0, 1, 2, 3, 4, 5, 6, 7)], c, 't' if c is T else 'v')
    for e in (1, -1):
        with k.at((0, y - h * .47, z + .024 + e * .016), 0 if e > 0 else PI): zeichen53(k, h * 2.1)
def baender(k, h, U, w=.022, o=.022, c=EIS2, m=4, niete=GLD):
    """Eiserne Spanten außen um den Rumpf"""
    for s in (1, -1):
        for u in U:
            for j in range(m): fq(k, [h.p(u - w, j / m, o, s), h.p(u + w, j / m, o, s), h.p(u + w, (j + 1) / m, o, s), h.p(u - w, (j + 1) / m, o, s)], (s, -.2, 0), c)
            if niete is not None: x, y, z = h.p(u, .16, o + .006, s); perle(k, niete, (x, y, z), .018)
def gesicht_(k, p, s=1.):
    """Bugzier: eisernes Zwergengesicht mit Helm und goldenem Bart"""
    with k.at(p, 0, s):
        stumpf(k, EI3, (0, 0, 0), .24, .2, .22, .2, .2); lat(k, [(.155, .18), (.15, .25), (.09, .34), (0, .39)], [GLD, EIS2, EIS2], 8, ph=PI / 8, cap=False); [bx(k, FEN, (e * .055, .115, .1), (.045, .03, .012), m='g') for e in (1, -1)]; stumpf(k, EIS, (0, .05, .11), .06, .07, .035, .04, .09)
        k.add([(-.12, .1, .07), (-.05, .075, .125), (.05, .075, .125), (.12, .1, .07), (.09, -.12, .1), (-.09, -.12, .1), (0, -.3, .06), (0, -.04, .17)], [(0, 5, 7, 1), (1, 7, 2), (2, 7, 4, 3), (5, 6, 7), (6, 4, 7)], GLD)
def u_war_v53(k):
    platte = lambda j, i: (T, 't') if j == 0 else (mix(EI1, EIS2, (j * .45 + i * .37) % 1), 'v'); W = .6
    h = Hull(3.9, lambda u: W * (1 - .95 * abs(u) ** 4.2), lambda u: .47 + .14 * max(0, u) ** 4 + .12 * max(0, -u) ** 4, lambda u: -.36 + .22 * abs(u) ** 4, .4, (.16, .08)); shell(k, h, platte, 12, 4, .25, .05, .02, inner=EIS2, rail=EIS2, rh=.022, strips=4, dc=(EI1, EIS2), ends=(EIS2, EIS2)); baender(k, h, [-.86 + .215 * i for i in range(9)], .012, .024, EI3)
    dais(k, h, (.5, .66, .82, .95), .45, .25, (EIS, EI1), EIS2); dais(k, h, (-.98, -.8, -.6), .5, .25, (EIS, EI1), EIS2)
    # Rammsporn und Gesicht am Bug, Rückenplatte am Heck
    k.box(EIS2, (0, .06, 1.9), (.26, .34, .3), b=0); sporn(k, 1.98, EI3, .5, .04, True); gesicht_(k, (0, .5, 1.86), .95); k.box(EIS2, (0, -.02, -1.93), (.06, .66, .16), b=0)
    # Geschützkasten: schräge Wände z −1.02 … .38
    a, b, y0, y1 = .55, .33, .3, .93; z0, z1, t = -1.04, .4, .17; B = [(-a, y0, z1), (a, y0, z1), (a, y0, z0), (-a, y0, z0)]; C = [(-b, y1, z1 - t), (b, y1, z1 - t), (b, y1, z0 + t), (-b, y1, z0 + t)]; k.add(B + C, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)], EI1)
    X = lambda y: a + (b - a) * (y - y0) / (y1 - y0); nk = math.atan2(a - b, y1 - y0)
    for e in (1, -1):
        for y, w, c in ((.31, .1, T), (.84, .07, EI3)): k.add([(e * (X(y) + .014), y, z0 + t * (y - y0) / .63), (e * (X(y) + .014), y, z1 - t * (y - y0) / .63), (e * (X(y + w) + .014), y + w, z1 - t * (y + w - y0) / .63), (e * (X(y + w) + .014), y + w, z0 + t * (y + w - y0) / .63)], [(0, 1, 2, 3)[::-e]], c, mt(c))
        for z in (-.64, .0):
            k.st.append(k.st[-1] @ Matrix.Translation((e * X(.6), .6, z)) @ Matrix.Rotation(e * PI / 2, 4, 'Y') @ Matrix.Rotation(-nk, 4, 'X')); bx(k, EIS2, (0, -.13, 0), (.3, .26, .035), ohne=()); bx(k, DU, (0, -.09, .012), (.21, .18, .03), ohne=()); bx(k, T, (0, .125, .03), (.29, .09, .025), (-.7, 0, 0)); [perle(k, GLD, (x, y, .02), .014) for x in (-.13, .13) for y in (-.11, .1)]; k.st.pop()
            stange(k, BRONZE, (e * .3, .6, z), (e * .68, .6, z), .062, 8, .82, ende=True); lat(k, [(.062, 0), (.062, .035)], GLD, 8, (e * .665, .6, z), rz=-e * PI / 2, cap=DU)
        [perle(k, EI3, (e * (X(y) + .016), y, z), .013) for y in (.46, .78) for z in (-.86, -.32, .22)]
        k.st.append(k.st[-1] @ Matrix.Translation((e * X(.62), .62, -.32)) @ Matrix.Rotation(e * PI / 2, 4, 'Y') @ Matrix.Rotation(-nk, 4, 'X') @ Matrix.Translation((0, 0, .012))); rune(k, 1, .26); k.st.pop()
    for f, z, q in ((1, z1, 0), (-1, z0, PI)): k.st.append(k.st[-1] @ Matrix.Translation((0, .6, z - f * t * .476)) @ Matrix.Rotation(q, 4, 'Y') @ Matrix.Rotation(-math.atan2(t, .63), 4, 'X')); schild(k, (0, .04, .02), .16); [bx(k, FEN, (x, -.02, .0), (.1, .06, .02), m='g') for x in (-.3, .3)]; k.st.pop()
    # Dach: Luke, Schlot
    bx(k, EIS2, (0, y1, -.33), (.72, .03, 1.1), ohne=()); bx(k, EI3, (0, y1 + .03, -.02), (.3, .05, .24), ohne=()); [bx(k, FEN, (x, y1 + .075, -.02), (.05, .012, .17), m='g') for x in (-.08, 0, .08)]
    with k.part('schlot', (0, y1 + .02, -.72)): lat(k, [(.17, 0), (.165, .06), (.13, .08), (.12, .5), (.165, .53), (.165, .6), (.1, .6)], [EI3, EI3, EIS2, EI3, EIS2, EIS2], 8, ph=PI / 8, cap=0x15110e); lat(k, [(.1285, .24), (.1255, .38)], T, 8, ph=PI / 8, cap=False)
    # Heck: Steuerrad, Bug: Kugelstapel und Fass
    ruder(k, z=-1.7, x=.6, c=EIS2, beide=False); [k.ball(EIS2, p, .055, 1) for p in ((.33, .3, .62), (.44, .3, .66), (.38, .3, .75), (.385, .385, .675))]; cask(k, (.2, .25, .88), .55, HO, HO2)
    riemen(k, .6, .36, 5, -.98, .42, EI3, tip=None, l=.5, lo=-.36)
    def m(k):
        k.rod(EIS2, (0, 0, 0), (0, 1.02, 0), .045, 6, .75); bx(k, GLD, (0, 0, 0), (.16, .07, .16), ohne=()); k.rod(EIS, (-.4, .92, .03), (.4, .92, .03), .022, 5); fahne53(k, .91, .05, .7, .62); bx(k, GLD, (0, 1.0, 0), (.08, .04, .06), ohne=()); bx(k, GLD, (0, 1.04, 0), (.2, .06, .09), ohne=()); [ropeline(k, [(e * .38, .9, .03), (e * .3, .02, -.22)], .008) for e in (1, -1)]
    mast_(k, m, y1 + .03, .22)
def kahn(big):
    """Erzkahn: Kasten mit stumpfen Enden aus Bohlen, eiserne Bänder; groß = Truppenschiff (Deck .5), sonst Lastkahn (Deck .32)"""
    L, W, D = (5.3, .98, .5) if big else (3.9, .75, .32); H = 2.35 if big else 1.95; s = 1.3 if big else 1.
    def g(k):
        h = Hull(L, lambda u: W * (1 - .3 * abs(u) ** 5), lambda u: D + .27 + .16 * abs(u) ** 5, lambda u: -.36 + .3 * abs(u) ** 5, .22, (.34, .22)); shell(k, h, lambda j, i: (T, 't') if j == 0 else (mix(HO, HO2, (j * .45 + i * .11) % 1), 'v'), 12, 4, D, .06, .02, strips=5, rail=EIS2, rh=.035, ends=(HO2, HO2)); U = [-.88 + 1.76 * i / (7 if big else 5) for i in range(8 if big else 6)]; baender(k, h, U, .016, .026)
        for q in (1, -1):                                              # Eisenbeschlag und Schild an den stumpfen Enden
            y, z = h.top(q), h.z(q, h.top(q)); w = h.x(q, y); k.box(EIS2, (0, y - .02, z + q * .03), (2 * w + .08, .09, .08), b=0); [k.beam(EIS2, (x * w, y, z + q * .025), (x * w * .9, h.keel(q) + .02, h.z(q, h.keel(q)) + q * .025), .06, .05, 0) for x in (-.72, 0, .72)]; schild(k, (0, y - .17 * s, h.z(q, y - .17 * s) + q * .06), .13 * s, 0 if q > 0 else PI)
        with k.at((0, h.top(1) + .02, h.z(1, h.top(1)) - .02)): gesicht_(k, (0, .02, 0), .62 * s)
        zb = -L / 2 * .62; w, d = W * 1.3, .85 * s; Y = .46 * s ** .5     # Hütte am Heck unter Steinplatten und Grassoden
        [bx(k, HO2, (a * w * .44, D, zb + b * d * .42), (.07, Y, .07)) for a in (1, -1) for b in (1, -1)]; bx(k, HO, (0, D, zb - d * .42), (w * .84, Y, .05)); dach(k, (0, D + Y, zb), d, w, .34 * s, PI / 2, .08, 4, (1,), (2,), 3, giebel=HO, first=True); [bar_(k, (x, D, zb + zz), .85) for x, zz in ((-.24 * s, -.1), (.02, -.14), (.27 * s, -.08))]
        ruder(k, z=-L / 2 + .1, x=W * .86, beide=False)
        zl = -.35 if not big else -.35; lore(k, (0 if not big else .4, D, zl), PI / 2 if not big else 0, 'gold', 1.05); barren(k, (-.4 * s, D, zl + .05), .1, 3)
        if big: barren(k, (-.52, D, -.85), 0, 3, STA); lore(k, (.45, D, .75), .1, 'erz', 1.); [cask(k, (x, D, z), .75, HO, HO2) for x, z in ((-.62, .62), (-.6, .92), (-.3, .7))]
        else: crate(k, (.42, D, .1), .26, .22); cask(k, (-.45, D, .25), .62, HO, HO2)
        def m(k):
            k.rod(HO2, (0, 0, 0), (0, H, 0), .06 * s ** .5, 7, .65); bx(k, EIS2, (0, 0, 0), (.22, .09, .22)); f = sheet_(k, 1.25 * s, 1.35 * s, H * .9, H * .36, .05, .3, 5, 3, arch=.06, edge=0xd8cdb4); yard_(k, 1.25 * s, H * .9 + .02, .05, r=.034); bx(k, GLD, (0, H, 0), (.24, .07, .1), ohne=()); bx(k, GLD, (0, H - .05, 0), (.1, .05, .08), ohne=())
            c = f(2, 1), f(3, 1), f(2, 2), f(3, 2); p = [sum(q[n] for q in c) / 4 for n in range(3)]
            for e in (1, -1):
                with k.at((p[0], p[1] + .12 * s, p[2] - .012 + e * .06), 0 if e > 0 else PI): zeichen53(k, 1.7 * s)
            [ropeline(k, [(0, H * .92, 0), (q * W * .85, .22, -.34)], .01) for q in (1, -1)]; ropeline(k, [(0, H * .94, 0), (0, .3, L * .42)], .01)
        with k.part('mast', (0, D, .42 if not big else .3)): m(k)
        Z = (-.75, -.1, .55, 1.2) if big else (-.5, .05, .6); [oars(k, q, (W, D + .28, 0), Z, (-.2, .08), (.5, -D - .3), .026, EI3, bl=.24, bw=.09) for q in (1, -1)]
    return g
def bar_(k, p, s): cask(k, p, s, HO, HO2)
ALL = {'u_war_v53': lift(u_war_v53), 'u_cog_v53': lift(kahn(False)), 'u_troop_v53': lift(kahn(True))}
