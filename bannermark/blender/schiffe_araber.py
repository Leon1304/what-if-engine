# Schiffe von Volk 36 Araber (Gruppe m36) aus dem Baukasten schiffe.py: Baghlah (u_war_v36) mit weit ausfallendem Bug, hohem Spiegelheck mit Bogenfenstern und Sternkacheln, zwei Schrägsegeln,
# Brandtöpfen und Rohrschilden; dazu die genähte Dau als Lastschiff (u_cog_v36) und als Truppenschiff (u_troop_v36). Besatzung (js/ships.js HULL): Bug .41 bei z 1.25, Achterdeck .62 bei z −1.5.
from schiffe import *
from schiffe_polen import riemen22
import araber as P
TE, TE2, TED, WS = 0x9a6038, 0x7c4a2a, 0x4e2e1c, 0xf4ead2
def rumpf36(k, L, W, D, top, heck, bow=.44):
    """Rumpf mit langem, schrägem Vorsteven, breitem Spiegelheck, Farbband in Spielerfarbe und türkisem Scheuergang"""
    h = Hull(L, lambda u: W * (1 - .95 * max(0, u) ** 2.4) * (1 - .22 * max(0, -u) ** 3), lambda u: top + bow * max(0, u) ** 3 + heck * max(0, -u) ** 2.6, lambda u: -.36 + .28 * max(0, u) ** 3 + .1 * max(0, -u) ** 3, .45, (.62, .1))
    shell(k, h, lambda j, i: ((T, 't') if i % 4 != 3 else (WS, 'v')) if j == 0 else (P.TK, 'v') if j == 1 and L < 5 else (mix(TE, TE2, (j * .45 + i * .11) % 1), 'v'), 12, 5, D, .05, .022, strips=5, rail=WS, rh=.024, ends=(TED, TE2)); stem(k, h, 1, TED, .05, .16, curl=.05); y, z = bug(h)[1:]; k.ball(GOLD, (0, y + .12, z + .06), .05, 0); k.box(TED, (0, -.36, -L / 2 - .06), (.05, .95, .2), b=0); auge(k, h, .84, top * .8, .08, WS); return h
def spiegel(k, h, y0, y1, n=3):
    """Heckspiegel: Kachelfeld, Bogenfenster mit Licht, Sterne, Laterne"""
    z = min(h.z(-1, y0), h.z(-1, y1)) - .02; w = h.x(-.97, y1) * 2
    with k.at((0, 0, z), PI):
        P.qd(k, P.TK, (0, y0, .0), (w * .94, y1 - y0)); P.qd(k, WS, (0, y1 - .045, .008), (w * .98, .035)); P.qd(k, T, (0, y0 + .0, .008), (w * .9, .05), 't'); q = w * .86 / n
        for i in range(n): x = -w * .43 + q * (i + .5); P.bild(k, WS, [(x + a, y0 + .08 + b) for a, b in P.kielP(q * .74, (y1 - y0) * .66)], .008); P.bild(k, GLOW, [(x + a, y0 + .09 + b) for a, b in P.kielP(q * .5, (y1 - y0) * .54)], .014, 'g')
        [P.stern(k, (x, y1 - .1, .012), .04, WS, GOLD) for x in [-w * .43 + q * i for i in range(1, n)]]
    k.rod(BRONZE, (0, y1, z + .06), (0, y1 + .26, z - .02), .014, 4); k.ball(0xffd27a, (0, y1 + .28, z - .02), .05, 0, m='g'); k.cone(BRONZE, (0, y1 + .31, z - .02), .05, .07, 6)
def seitenruder(k, x, y, z): [(k.rod(TED, (q * x * .8, y + .3, z + .3), (q * x, -.28, z - .1), .02, 4), k.box(TED, (q * x, -.42, z - .12), (.03, .32, .15), b=0)) for q in (1, -1)]
def u_war_v36(k):
    L = 4.2; h = rumpf36(k, L, .56, .25, .46, .56); dais(k, h, (.5, .68, .9), .41, .25, (CUT, TE)); dais(k, h, (-1, -.8, -.56), .62, .25, (CUT, TE), TE2, n=4); spiegel(k, h, .5, .98)
    for s in (1, -1):                                                   # Geländer des Achterdecks mit Kielbögen, Rohrschilde an der Reling
        for u in (-.94, -.78, -.6): x = s * (h.x(u, .7) - .03); k.rod(P.HO2, (x, .6, u * L / 2), (x, .92, u * L / 2), .016, 4)
        k.tube(GOLD, [(s * (h.x(u, .7) - .03), .92, u * L / 2) for u in (-.94, -.78, -.6)], .018, 4)
    schilde(k, h, [-.85, -.42, .0, .42, .84], .15, (T, WS), GOLD, 0, .5)
    [k.rod(P.HO2, (q * .42, .62, z), (q * .42, 1.32, z), .018, 4) for q in (1, -1) for z in (-1.3, -1.9)]; [two(k, [(-.48 + .24 * i, 1.32 + .07 * (i in (1, 2, 3)), -1.22), (-.48 + .24 * (i + 1), 1.32 + .07 * (i + 1 in (1, 2, 3)), -1.22), (-.48 + .24 * (i + 1), 1.28 + .07 * (i + 1 in (1, 2, 3)), -1.98), (-.48 + .24 * i, 1.28 + .07 * (i in (1, 2, 3)), -1.98)], [(0, 1, 2, 3)], T if i % 2 else WS, 't' if i % 2 else 'v') for i in range(4)]      # Sonnendach
    k.box(P.HO, (0, .25, .62), (.5, .12, .16), b=0); [(lat(k, [(.03, 0), (.075, .06), (.03, .13), (.04, .16)], [0x9a4f30, T, GOLD], 6, (x, .37, .62)), k.ball(EMBER, (x, .55, .62), .025, 0, m='g')) for x in (-.17, 0, .17)]; lat(k, [(.05, 0), (.12, .08), (.13, .12)], BRONZE, 8, (-.2, .41, 1.15), cap=DARK); k.ball(EMBER, (-.2, .55, 1.15), .07, 0, .1, m='g'); k.cone(GLOW, (-.2, .55, 1.15), .045, .15, 5, m='g')
    seitenruder(k, .5, .45, -1.75); riemen22(k, h, L, .3, 5, -.75, .38, .62, -.36)
    mast_(k, lambda k: (lateiner(k, .3, 2.45, 3.0, .42, .66, c=(T, T), stripe=WS, y0=.5, wood=P.HO), lateiner(k, -1.05, 1.95, 1.75, .28, .68, c=(WS, WS), m='v', stripe=None, y0=.85, r=.036, wood=P.HO), pennon(k, (0, 2.42, .3), .55, .18), pennon(k, (0, 1.92, -1.05), .4, .14)), .25, .1)
def dau36(truppe):
    """Genähte Dau: Nahtmuster an der Bordwand, ein Segel (Truppe zwei), Schilfdach am Heck; Last = Ballen, Krüge, Dattelkörbe, Truppe = Schilde und Speere"""
    def g(k):
        L, W, D = (5.5, 1.0, .5) if truppe else (3.96, .76, .32); h = rumpf36(k, L, W, D, .62 if not truppe else .84, .4, .5); dais(k, h, (-1, -.86, -.68), D + .24, D, (CUT, TE), n=4); y = D + .24; zb = -L * .415; b = h.x(-.8, y) * .9
        for s in (1, -1):                                               # Kokosfaser-Nähte
            for i in range(9): u = -.8 + i * .17; O = lambda a, yy: h.q(u + a, yy, .02, s); fq(k, [O(-.012, D - .34), O(.012, D - .34), O(.03, D - .06), O(.006, D - .06)], (s, 0, 0), 0xe0cda0, jit=0)
        n = 7; A = [(math.cos(a) * b, math.sin(a) * .42) for a in [i / n * PI for i in range(n + 1)]]; d = .36 if truppe else .3; [k.rod(P.HO2, (q * b, y, zb + e * d), (q * b, y + .3, zb + e * d), .018, 4) for q in (1, -1) for e in (1, -1)]
        for i in range(n): c = T if i in (1, 3, 5) else P.SCH; two(k, [(A[i][0], y + .3 + A[i][1], zb - d), (A[i + 1][0], y + .3 + A[i + 1][1], zb - d), (A[i + 1][0], y + .3 + A[i + 1][1], zb + d), (A[i][0], y + .3 + A[i][1], zb + d)], [(0, 1, 2, 3)], c, mt(c))
        yk = h.top(-1) - .07; spiegel(k, h, yk - .4, yk, 3 if not truppe else 5)
        if truppe:
            schilde(k, h, [-1.2, -.7, -.2, .3, .8, 1.3], .19, (T, WS), GOLD, 0, .86); [(k.rod(P.SCH2, (.76, D, -.3 + i * .09), (.84, D + 1.2, -.34 + i * .09), .012, 4), k.cone(STEEL, (.84, D + 1.2, -.34 + i * .09), .02, .1, 4)) for i in range(4)]; [P.ballen(k, (x, D, 1.85), .9) for x in (-.15, .17)]
        else:
            [P.ballen(k, (x, D, z), .95) for x, z in ((-.2, 1.3), (.12, 1.38), (.56, .35))]; [P.krug(k, (x, D, z), .95) for x, z in ((.58, -.3), (.56, -.55), (-.58, -.45))]; [P.korb(k, (x, D, z), 1., c) for x, z, c in ((-.58, .1, 0x6a3a1c), (-.56, .4, 0xc4602a))]
        seitenruder(k, W * .86, D + .2, -L / 2 + .3); riemen22(k, h, L, D + .08, 4 if truppe else 3, .1 if truppe else -.1, .52, .62, -D * .75); k.box(TED, (0, D, .2), (.22, .1, .22), b=0)
        mast_(k, lambda k: (lateiner(k, 0, 2.95, 4.0, .5, .64, stripe=WS, y0=.8, r=.06, wood=P.HO), lateiner(k, -L * .27, 2.15, 2.4, .34, .66, c=(WS, WS), m='v', y0=.98, wood=P.HO), pennon(k, (0, 2.9, 0), .6, .2)) if truppe else (lateiner(k, 0, 2.4, 3.2, .45, .64, stripe=WS, y0=.72, r=.055, wood=P.HO), pennon(k, (0, 2.36, 0), .5, .17)), D, .2)
    return g
ALL = {'u_war_v36': lift(u_war_v36), 'u_cog_v36': lift(dau36(False)), 'u_troop_v36': lift(dau36(True))}
