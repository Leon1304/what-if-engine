# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 55 Äthiopier (Gruppe l55): Öllaternen auf Tuffpfeilern mit kleinem Strohkegel, kleine Stelen, Zeremonienschirme, Wimpelketten ·
# runde Schlote aus Bruchstein mit Tuffringen und Farbband, dampfgetriebene Kaffeeröster (Kupfertrommel auf Steinfüßen, Feuerloch, Schwungrad), Gaslaternen am Holzgalgen. Jedes Teil steht frei an einem festen Platz.
from annex import *
import aethiopier as P
from units import two
from aethiopier import TU, TU2, TU3, TU4, GS, GS2, GS3, GS4, KA, KA2, HO, HO2, ST, ST2, GE, TON, bx, lat, stange, bruch
EIS, EIS2, KUP, KUP2, MES = 0x565d66, 0x3a4048, 0xc77a4a, 0x9a5a36, 0xd8a43e
def laterne(k, p, s=1.):
    """Öllaterne: Tuffpfeiler, vier Holzstützen, Licht, kleiner Strohkegel mit Farbring"""
    with k.at(p, 0, s):
        bx(k, GS4, (0, 0, 0), (.28, .06, .28)); P.stumpf(k, TU, (0, .06, 0), .2, .2, .15, .15, .46); bx(k, TU4, (0, .52, 0), (.22, .05, .22), ohne=());  k.ball(GLOW, (0, .66, 0), (.055, .075, .055), 0, m='g')
        [stange(k, HO2, (a * .085, .55, b * .085), (a * .085, .78, b * .085), .013, 3) for a in (1, -1) for b in (1, -1)]; lat(k, [(.2, .75), (.125, .85), (.06, .93), (0, .98)], [ST, T, ST2], 7); k.add([(math.sin(i / 7 * TAU) * .2, .748, math.cos(i / 7 * TAU) * .2) for i in range(7)], [tuple(range(7))[::-1]], ST2); P.perle(k, P.EI, (0, 1.0, 0), .032)
def wimpelkette(k, a, b, h=1.15, n=6):
    """Zwei Holzmasten mit Straußenei, dazwischen Tücher in Weiß und Spielerfarbe"""
    (x0, z0), (x1, z1) = a, b
    for x, z in (a, b): bx(k, GS2, (x, 0, z), (.17, .1, .17)); stange(k, HO, (x, .08, z), (x, h + .06, z), .028, 5); k.ball(P.EI, (x, h + .1, z), (.036, .05, .036), 0)
    q = lambda t: (x0 + (x1 - x0) * t, h - .02 - .5 * t * (1 - t), z0 + (z1 - z0) * t); [k.rod(ROPE, q(i / n), q((i + 1) / n), .009, 3) for i in range(n)]; L = math.dist(a, b); u, w = (x1 - x0) / L, (z1 - z0) / L
    for i in range(n): x, y, z = q((i + .5) / n); d = L / n * .34; c = T if i % 2 == 0 else P.WE; two(k, [(x - u * d, y + .01, z - w * d), (x + u * d, y + .01, z + w * d), (x + u * d, y - .2, z + w * d), (x, y - .29, z), (x - u * d, y - .2, z - w * d)], [(0, 1, 2, 3, 4)], c, P.mt(c))
def schlot(k, p, h, r=.16):
    """Runder Schlot aus Bruchstein, verjüngt: Sockel, Tuffringe, breites Farbband, Kranz"""
    with k.at(p):
        n = 10; f = lambda y: r * (1.05 - .33 * y / h); lat(k, [(r * 1.45, 0), (r * 1.4, .12), (r * 1.12, .16), (f(h * .4), h * .4), (f(h), h)], [GS3, GS4, GS, GS], n, (0, 0, 0), -PI / n, False)
        for i in range(n):
            with k.at((0, 0, 0), i * TAU / n), k.at((0, 0, (f(0) + .08 * r) * math.cos(PI / n) + .004), 0, 1, -math.atan2(r * .4, h)): bruch(k, 2 * f(h) * math.sin(PI / n), h * .55, GS, .2, .006, .4, .2, .17)
        for y, b, c in ((h * .42, .06, TU2), (h * .62, .24, T), (h * .84, .05, TU2)): lat(k, [(f(y) + .018, y), (f(y + b) + .018, y + b)], c, n, (0, 0, 0), -PI / n, c)
        lat(k, [(f(h), h - .02), (f(h) * 1.28, h + .04), (f(h) * 1.2, h + .12)], [TU2, TU4], n, (0, 0, 0), -PI / n, 0x17130f); k.mark('smoke', (0, h + .18, 0))
def roester(k, p, ry=0, s=1.):
    """Dampfröster: Kupfertrommel über dem Feuerloch auf Bruchsteinfüßen, Fülltrichter, Schwungrad, kurzes Rohr"""
    with k.at(p, ry, s):
        [bx(k, GS, (0, 0, z), (.36, .2, .13)) for z in (-.22, .22)]; bx(k, GS2, (0, 0, 0), (.3, .09, .34)); k.ball(EMBER, (0, .09, 0), (.1, .05, .12), 0, .1, m='g'); lat(k, [(.12, -.34), (.19, -.3), (.19, .3), (.14, .34)], [KUP2, KUP, KUP2], 9, (0, .33, 0), rx=PI / 2, cap=KUP2, m=None); [lat(k, [(.2, z), (.2, z + b)], c, 9, (0, .33, 0), rx=PI / 2, cap=False) for z, b, c in ((-.24, .04, MES), (-.08, .16, T), (.2, .04, MES))]
        lat(k, [(.05, .5), (.12, .64), (.13, .66)], KUP2, 7, (0, 0, .0), cap=0x4a2a1c); stange(k, EIS2, (0, .5, -.22), (0, .84, -.22), .035, 6); lat(k, [(.05, .84), (.055, .9), (.0, .93)], EIS, 6, (0, 0, -.22))
        with k.at((.24, .33, .1), PI / 2): lat(k, [(.17, -.015), (.17, .015)], EIS, 10, rx=PI / 2, cap=False); lat(k, [(.13, .015), (.17, .015)], EIS, 10, rx=PI / 2, cap=False); lat(k, [(.17, -.015), (.13, -.015)], EIS2, 10, rx=PI / 2, cap=False); lat(k, [(.13, .015), (.13, -.015)], EIS2, 10, rx=PI / 2, cap=False); [k.beam(EIS2, (math.cos(a) * -.14, math.sin(a) * -.14, 0), (math.cos(a) * .14, math.sin(a) * .14, 0), .022, .016 + a * .004, 0) for a in (.4, .4 + PI / 3, .4 + 2 * PI / 3)]
        k.rod(EIS2, (.17, .33, .1), (.27, .33, .1), .025, 5)
def galgenlampe(k, p, h=1.3, ry=0):
    """Gaslaterne am Holzgalgen auf Steinfuß"""
    with k.at(p, ry): P.stumpf(k, GS, (0, 0, 0), .24, .24, .17, .17, .14); stange(k, HO2, (0, .12, 0), (0, h, 0), .034, 6); stange(k, HO2, (-.05, h - .05, 0), (.32, h - .02, 0), .024, 5, ende=True, anfang=True); stange(k, HO, (.0, h - .32, 0), (.2, h - .04, 0), .017, 4); k.cyl(T, (0, h * .5, 0), .045, .2, 6, m='t'); k.ball(P.EI, (0, h + .04, 0), (.034, .05, .034), 0); k.rod(EIS2, (.26, h - .03, 0), (.26, h - .1, 0), .008, 3); P.stumpf(k, KUP, (.26, h - .17, 0), .17, .17, .05, .05, .08); bx(k, 0xfff0c0, (.26, h - .29, 0), (.09, .12, .09), m='g', ohne=()); bx(k, KUP2, (.26, h - .315, 0), (.12, .03, .12), ohne=())
# Plätze: licht = Öllaternen (x, z[, Größe]) · stein = kleine Stelen (x, z, Höhe) · schirm = Zeremonienschirme (x, z) · schnur = (a, b, Höhe, Anzahl) · schlot = (x, z, Höhe, r) · kessel = Dampfröster (x, z, Drehung, Größe) · bogen = Gaslaternen (x, z, Drehung)
L4 = {
    'hall_2_55': dict(licht=[(.72, 1.75), (-.75, 1.75), (1.0, 2.85), (-1.1, 2.8)], schnur=[((-2.3, 2.8), (-1.55, 2.8), 1.15, 4), ((1.55, 2.8), (2.3, 2.8), 1.15, 4)], schirm=[(-.65, .55)]),
    'fhome_55_0': dict(licht=[(.25, .75, .8), (-.4, 1.22, .75)]), 'fhome_55_0_b': dict(licht=[(0.35, 0.65, .8), (.2, 1.2, .75)]), 'fhome_55_0_c': dict(licht=[(-0.75, 0.65, .75), (0.55, 1.3, .75)]),
    'fhome_55_1': dict(licht=[(-.45, .65, .8), (0.25, 1.15, .75)]), 'fhome_55_1_b': dict(licht=[(-.3, .75, .8), (-.2, 1.25, .75)]), 'fhome_55_1_c': dict(licht=[(.1, 1.2, .8), (-.45, .35, .75)]),
    'fhome_55_2': dict(licht=[(-.05, 1.15, .8), (.75, 1.2, .75)]), 'fhome_55_2_b': dict(licht=[(-.05, .4, .8), (.5, 1.25, .75)]), 'fhome_55_2_c': dict(licht=[(-.95, .75, .8), (.3, .6, .75)]),
    'n55_barracks_1': dict(licht=[(.5, 2.0), (-.5, 2.0)]), 'n55_market_1': dict(licht=[(1.15, -0.05), (-1.2, 0.0)], schnur=[((-.85, 1.95), (.85, 1.95), 1.2, 6)]), 'n55_range_1': dict(licht=[(.95, .3), (1.0, 1.9)]),
    'n55_stable_1': dict(licht=[(-.5, .55)], schirm=[(.0, 1.95)]), 'n55_temple_1': dict(licht=[(0.75, 0.8), (-0.65, 0.85)]), 'n55_know_0': dict(licht=[(.15, 1.2, .9), (.35, .2, .8)]), 'n55_castle_0': dict(licht=[(0.55, 2.9), (-0.55, 2.9)]),
    'n55_siege_0': dict(licht=[(.3, 1.8), (-1.6, .2)]), 'n55_arms_0': dict(licht=[(-.25, 1.2, .85)]), 'n55_tower_0': dict(licht=[(.35, .9, .85), (0.25, 1.25, .8)]), 'n55_tower_1': dict(licht=[(0.3, 1.15, .85), (-.3, 1.2, .85)])
}
L5 = {
    'hall_2_55': dict(schlot=[(.78, -2.68, 3.6, .15), (0., -2.68, 3.2, .13)], kessel=[(2.35, -.75, 0, 1.)], bogen=[(-1.55, 2.0, 0), (1.45, 2.0, PI)]),
    'fhome_55_0': dict(schlot=[(0.85, -0.25, 1.9, .1)], kessel=[(-1.0, -1.1, .4, .6)]), 'fhome_55_0_b': dict(schlot=[(-0.4, -1.3, 1.9, .1)], bogen=[(-1.25, .1, 0)]), 'fhome_55_0_c': dict(schlot=[(0.65, -0.75, 1.9, .1)], kessel=[(-1.25, -0.05, .3, .6)]),
    'fhome_55_1': dict(schlot=[(1.22, .1, 2.1, .08)], bogen=[(0.05, 0.75, PI)]), 'fhome_55_1_b': dict(schlot=[(-1.0, -1.25, 2.2, .1)], kessel=[(-1.15, -0.05, .1, .55)]), 'fhome_55_1_c': dict(schlot=[(1.05, -1.05, 2.0, .11)], kessel=[(0.6, 0.2, .2, .6)]),
    'fhome_55_2': dict(schlot=[(0.95, -1.15, 2.6, .11)], bogen=[(-1.2, .65, 0)]), 'fhome_55_2_b': dict(schlot=[(-0.75, -1.25, 2.4, .11)], kessel=[(-1.2, .35, 0, .55)]), 'fhome_55_2_c': dict(schlot=[(1.18, .78, 2.4, .09)], bogen=[(1.15, 1.15, PI)]),
    'n55_barracks_1': dict(schlot=[(2.0, -0.3, 2.7, .14)], kessel=[(1.35, .2, .2, .8)], bogen=[(-2.0, 1.5, 0)]), 'n55_market_1': dict(schlot=[(2.05, -.6, 2.7, .13)], kessel=[(0.0, -0.15, PI / 2, .85)], bogen=[(-.75, 1.4, 0)]), 'n55_range_1': dict(schlot=[(-1.98, -1.22, 2.7, .12)], kessel=[(1.75, -.3, 0, .8)], bogen=[(-2.0, .1, 0)]),
    'n55_stable_1': dict(schlot=[(.62, -.67, 2.6, .12)], kessel=[(1.55, 0.5, .3, .8)], bogen=[(-1.7, 1.55, 0)]), 'n55_temple_1': dict(schlot=[(-1.5, -1.95, 3.0, .13)], kessel=[(1.95, -.6, 0, .75)], bogen=[(-2.0, 1.2, 0)]), 'n55_know_0': dict(schlot=[(0.7, -1.25, 2.3, .11)], bogen=[(1.2, .85, PI)]),
    'n55_castle_0': dict(schlot=[(1.65, -1.7, 3.3, .14), (1.65, -1.15, 2.9, .13)], kessel=[(1.75, -0.45, 0, .85)], bogen=[(-1.75, 1.75, 0)]), 'n55_siege_0': dict(schlot=[(-1.95, -.75, 2.7, .14)], kessel=[(.65, -.25, .3, .85)], bogen=[(-1.95, 1.3, 0)]), 'n55_arms_0': dict(schlot=[(0.6, -1.3, 2.3, .11)], kessel=[(-1.25, 0.4, .1, .6)]),
    'n55_tower_0': dict(schlot=[(-.95, -1.0, 2.0, .11)], bogen=[(-1.2, 0.65, 0)]), 'n55_tower_1': dict(schlot=[(.9, -1.2, 2.3, .11)], bogen=[(-1.25, .7, 0)])
}
def bau(q):
    def g(k):
        k.ao = .9; k.aos = .6
        for a in q.get('licht', ()): laterne(k, (a[0], 0, a[1]), *a[2:])
        for x, z, h in q.get('stein', ()): P.stele(k, (x, 0, z), h, .2, stock=3)
        for x, z in q.get('schirm', ()): P.schirm(k, (x, 0, z), 1.3, .36)
        for a, b, h, n in q.get('schnur', ()): wimpelkette(k, a, b, h, n)
        for x, z, h, r in q.get('schlot', ()): schlot(k, (x, 0, z), h, r)
        for x, z, ry, s in q.get('kessel', ()): roester(k, (x, 0, z), ry, s)
        for x, z, ry in q.get('bogen', ()): galgenlampe(k, (x, 0, z), 1.3, ry)
    return g
ALL = {**{'l4_' + n: bau(q) for n, q in L4.items()}, **{'l5_' + n: bau(q) for n, q in L5.items()}}
