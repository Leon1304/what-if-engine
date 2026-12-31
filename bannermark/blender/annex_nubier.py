# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 65 Nubier (Gruppe l65): Öllaternen auf kleinen Pylonpfeilern, Räucherständer, Wimpelketten mit Straußenfedern, kleine Löwen ·
# Schlote der Eisenhütten (runder Lehmschacht mit Wülsten, Farbband und rußigem Kranz), Dampfgebläse (liegender Kupferkessel mit Schwungrad auf Sandsteinfüßen), Gaslaternen am gebogenen Eisenarm. Jedes Teil steht frei an einem festen Platz.
from annex import *
import nubier as P
from units import two
from nubier import LE, LE2, LE3, LE4, SA, SA2, SA3, SA4, KA, ROT, OCK, SCHW, HO, HO2, bx, lat, stange
EIS, EIS2, KUP, KUP2, MES = 0x565d66, 0x3a4048, 0xc77a4a, 0x9a5a36, 0xd8a43e
def laterne(k, p, s=1.):
    """Öllaterne: geböschter Sandsteinpfeiler mit Dreiecksband und Hohlkehle, Licht unter einer kleinen steilen Pyramide"""
    with k.at(p, 0, s):
        bx(k, SA3, (0, 0, 0), (.28, .06, .28)); P.stumpf(k, SA, (0, .06, 0), .21, .21, .15, .15, .5); P.stumpf(k, SA4, (0, .56, 0), .15, .15, .23, .23, .05); [P.pol(k, T, [(-.07, .34), (.07, .34), (0, .48)], .1) for _ in (0,)]
        k.ball(GLOW, (0, .69, 0), (.055, .075, .055), 0, m='g'); [stange(k, HO2, (a * .085, .61, b * .085), (a * .085, .8, b * .085), .013, 3) for a in (1, -1) for b in (1, -1)]; bx(k, SA2, (0, .79, 0), (.25, .03, .25), ohne=()); P.stumpf(k, T, (0, .82, 0), .2, .2, .02, .02, .26, m='t'); k.ball(GOLD, (0, 1.09, 0), .025, 0)
def wimpelkette(k, a, b, h=1.15, n=6):
    """Zwei Masten mit Straußenfeder, dazwischen dreieckige Tücher in Ocker, Weiß und Spielerfarbe"""
    (x0, z0), (x1, z1) = a, b
    for x, z in (a, b): bx(k, SA3, (x, 0, z), (.17, .1, .17)); stange(k, HO, (x, .08, z), (x, h + .06, z), .028, 5); lat(k, [(.01, 0), (.045, .09), (.035, .17), (0, .22)], KA, 5, (x, h + .04, z))
    q = lambda t: (x0 + (x1 - x0) * t, h - .02 - .5 * t * (1 - t), z0 + (z1 - z0) * t); [k.rod(ROPE, q(i / n), q((i + 1) / n), .009, 3) for i in range(n)]; L = math.dist(a, b); u, w = (x1 - x0) / L, (z1 - z0) / L
    for i in range(n): x, y, z = q((i + .5) / n); d = L / n * .4; c = (T, KA, T, OCK)[i % 4]; two(k, [(x - u * d, y + .01, z - w * d), (x + u * d, y + .01, z + w * d), (x, y - .25, z)], [(0, 1, 2)], c, P.mt(c))
def raeucher(k, p, s=1.):
    """Räucherständer: schlanker Kelch mit Glut"""
    with k.at(p, 0, s): lat(k, [(.12, 0), (.05, .1), (.035, .4), (.13, .55), (.14, .6)], [SA3, SA4, T, OCK], 8, cap=SCHW); k.ball(EMBER, (0, .61, 0), (.07, .04, .07), 0, .1, m='g'); k.mark('smoke', (0, .7, 0))
def schlot(k, p, h, r=.16):
    """Schlot der Eisenhütte: Lehmschacht, nach oben enger, helle Wülste, breites Farbband mit weißen Rändern, rußiger Kranz"""
    with k.at(p):
        n = 10; f = lambda y: r * (1.12 - .4 * y / h); lat(k, [(r * 1.5, 0), (r * 1.42, .14), (f(.15) * 1.05, .18), (f(h * .45), h * .45), (f(h * .86), h * .86), (f(h), h)], [LE3, LE4, LE, LE, SCHW], n, (0, 0, 0), -PI / n, False)
        for y, b, c in ((h * .22, .055, LE4), (h * .4, .055, LE4), (h * .56, .03, KA), (h * .56 + .03, .22, T), (h * .56 + .25, .03, KA), (h * .8, .05, LE4)): lat(k, [(f(y) + .018, y), (f(y + b) + .018, y + b)], c, n, (0, 0, 0), -PI / n, c)
        lat(k, [(f(h), h - .02), (f(h) * 1.3, h + .04), (f(h) * 1.2, h + .12)], [SCHW, SCHW], n, (0, 0, 0), -PI / n, 0x17130f); k.mark('smoke', (0, h + .18, 0))
def geblaese(k, p, ry=0, s=1.):
    """Dampfgebläse: Kupferkessel über dem Feuerloch auf Sandsteinfüßen, Messingringe, kurzes Rohr, Schwungrad"""
    with k.at(p, ry, s):
        [P.stumpf(k, SA, (0, 0, z), .4, .14, .32, .11, .2) for z in (-.22, .22)]; bx(k, SA3, (0, 0, 0), (.3, .09, .34)); k.ball(EMBER, (0, .09, 0), (.1, .05, .12), 0, .1, m='g'); lat(k, [(.08, -.38), (.17, -.32), (.19, -.26), (.19, .26), (.17, .32), (.08, .38)], [KUP2, KUP, KUP, KUP, KUP2], 9, (0, .36, 0), rx=PI / 2, cap=KUP2, m=None); [lat(k, [(.2, z), (.2, z + b)], c, 9, (0, .36, 0), rx=PI / 2, cap=False) for z, b, c in ((-.24, .04, MES), (-.08, .16, T), (.2, .04, MES))]
        lat(k, [(.06, .5), (.06, .62), (.075, .63), (.03, .72), (0, .74)], MES, 7, (0, 0, .1)); stange(k, EIS2, (0, .5, -.2), (0, .88, -.2), .035, 6); lat(k, [(.036, .86), (.06, .94)], EIS, 6, (0, 0, -.2), cap=0x17130f)
        with k.at((.25, .34, .08), PI / 2): lat(k, [(.17, -.015), (.17, .015)], EIS, 10, rx=PI / 2, cap=False); lat(k, [(.13, .015), (.17, .015)], EIS, 10, rx=PI / 2, cap=False); lat(k, [(.17, -.015), (.13, -.015)], EIS2, 10, rx=PI / 2, cap=False); lat(k, [(.13, .015), (.13, -.015)], EIS2, 10, rx=PI / 2, cap=False); [k.beam(EIS2, (math.cos(a) * -.14, math.sin(a) * -.14, 0), (math.cos(a) * .14, math.sin(a) * .14, 0), .022, .016 + a * .004, 0) for a in (.4, .4 + PI / 3, .4 + 2 * PI / 3)]
        k.rod(EIS2, (.17, .34, .08), (.28, .34, .08), .025, 5)
def gaslampe(k, p, h=1.3, ry=0):
    """Gaslaterne am gebogenen Eisenarm auf Sandsteinfuß"""
    with k.at(p, ry): P.stumpf(k, SA, (0, 0, 0), .24, .24, .16, .16, .16); P.schlauch(k, EIS2, [(0, .14, 0), (0, h - .22, 0), (.05, h - .05, 0), (.17, h + .02, 0), (.26, h - .06, 0)], [.036, .028, .024, .02, .016], 5); k.cyl(T, (0, h * .45, 0), .045, .2, 6, m='t'); [k.cyl(MES, (0, h * .45 + y, 0), .05, .03, 6) for y in (-.03, .2)]; P.stumpf(k, KUP, (.26, h - .17, 0), .18, .18, .04, .04, .1); bx(k, 0xfff0c0, (.26, h - .29, 0), (.09, .12, .09), m='g', ohne=()); bx(k, KUP2, (.26, h - .315, 0), (.12, .03, .12), ohne=())
# Plätze: licht = Öllaternen (x, z[, Größe]) · rauch = Räucherständer (x, z) · schnur = (a, b, Höhe, Anzahl) · schlot = (x, z, Höhe, r) · kessel = Dampfgebläse (x, z, Drehung, Größe) · bogen = Gaslaternen (x, z, Drehung)
L4 = {
    'hall_2_65': dict(licht=[(.72, 1.55), (-.72, 1.55), (1.1, 2.8), (-1.1, 2.8)], schnur=[((1.45, 2.55), (2.3, 2.55), 1.15, 4), ((-2.3, 2.55), (-1.45, 2.55), 1.15, 4)]),
    'fhome_65_0': dict(licht=[(0.0, 0.55, .8), (-.3, 1.2, .75)]), 'fhome_65_0_b': dict(licht=[(.05, .45, .8), (-.15, 1.2, .75)]), 'fhome_65_0_c': dict(licht=[(-0.75, 0.25, .75), (-.6, 1.2, .75)]),
    'fhome_65_1': dict(licht=[(.15, .4, .8), (-.1, 1.2, .75)]), 'fhome_65_1_b': dict(licht=[(-.45, .3, .8), (-.2, 1.2, .75)]), 'fhome_65_1_c': dict(licht=[(.1, .35, .8), (-.9, 1.1, .75)]),
    'fhome_65_2': dict(licht=[(-.05, .4, .8), (.1, 1.25, .75)]), 'fhome_65_2_b': dict(licht=[(-.6, .45, .8), (.35, 1.25, .75)]), 'fhome_65_2_c': dict(licht=[(-.75, .4, .8), (-.75, 1.2, .75)]),
    'n65_barracks_1': dict(licht=[(.4, 1.95), (-.4, 1.95)], rauch=[(-.55, .05), (.55, .05)]), 'n65_market_1': dict(licht=[(.55, -.2), (-.55, -.2)], schnur=[((-.85, 1.95), (.85, 1.95), 1.2, 6)]), 'n65_range_1': dict(licht=[(.75, .15), (.7, 1.9)]),
    'n65_stable_1': dict(licht=[(-.4, 1.4), (.25, 1.95)]), 'n65_temple_1': dict(licht=[(.55, 1.6), (-.55, 1.6)], rauch=[(-0.4, 0.6), (0.4, 0.6)]), 'n65_know_0': dict(licht=[(.1, 1.2, .9), (-.05, .1, .8)]), 'n65_castle_0': dict(licht=[(.95, 2.75), (-.95, 2.75)]),
    'n65_siege_0': dict(licht=[(-.2, 1.85), (1.0, 1.7)]), 'n65_arms_0': dict(licht=[(-.05, 1.2, .85)]), 'n65_tower_0': dict(licht=[(.3, .95, .85), (.1, 1.25, .8)]), 'n65_tower_1': dict(licht=[(.3, 1.15, .85), (-.3, 1.2, .85)])
}
L5 = {
    'hall_2_65': dict(schlot=[(.8, -2.72, 4.2, .14), (-.8, -2.72, 3.8, .14)], kessel=[(1.75, 1.35, 0, .9)], bogen=[(-1.7, 1.4, 0)]),
    'fhome_65_0': dict(schlot=[(.55, -1.2, 1.9, .1)], kessel=[(-1.1, -1.1, .4, .6)]), 'fhome_65_0_b': dict(schlot=[(-.4, -1.25, 1.9, .1)], bogen=[(-1.25, .1, 0)]), 'fhome_65_0_c': dict(schlot=[(.5, -1.2, 1.9, .1)], kessel=[(-1.2, .0, .3, .55)]),
    'fhome_65_1': dict(schlot=[(0.75, -0.9, 2.1, .1)], bogen=[(1.25, 1.0, PI)]), 'fhome_65_1_b': dict(schlot=[(-1.2, -.2, 2.2, .1)], kessel=[(.9, .15, .1, .55)]), 'fhome_65_1_c': dict(schlot=[(0.6, -1.2, 2.0, .1)], kessel=[(1.25, .15, .2, .5)]),
    'fhome_65_2': dict(schlot=[(1.1, -1.15, 2.4, .1)], bogen=[(-1.3, .35, 0)]), 'fhome_65_2_b': dict(schlot=[(1.3, -.1, 2.4, .1)], kessel=[(-1.2, .0, 0, .5)]), 'fhome_65_2_c': dict(schlot=[(0.6, -1.3, 2.4, .1)], bogen=[(1.2, 1.1, PI)]),
    'n65_barracks_1': dict(schlot=[(2.05, -.45, 2.8, .13)], kessel=[(-1.3, -.3, .2, .75)], bogen=[(-1.4, 1.5, 0)]), 'n65_market_1': dict(schlot=[(2.05, -.8, 2.7, .13)], kessel=[(-.95, .75, .2, .75)], bogen=[(.9, 1.0, PI)]), 'n65_range_1': dict(schlot=[(.4, -1.3, 2.7, .12)], kessel=[(0.75, -0.25, 0, .7)], bogen=[(-2.0, .1, 0)]),
    'n65_stable_1': dict(schlot=[(-1.7, -0.6, 2.6, .12)], kessel=[(-1.0, .0, .3, .7)], bogen=[(-1.9, 1.65, 0)]), 'n65_temple_1': dict(schlot=[(1.3, -0.95, 2.9, .12)], kessel=[(1.3, .75, 0, .7)], bogen=[(-2.0, .9, 0)]), 'n65_know_0': dict(schlot=[(0.6, -1.25, 2.3, .1)], bogen=[(1.2, .3, PI)]),
    'n65_castle_0': dict(schlot=[(1.65, -1.65, 3.4, .14), (1.65, -1.1, 3.0, .13)], kessel=[(-1.7, -.7, 0, .85)], bogen=[(1.5, 1.6, PI)]), 'n65_siege_0': dict(schlot=[(0.3, -1.6, 2.7, .13)], kessel=[(0.65, -0.4, .3, .8)], bogen=[(-1.95, .3, 0)]), 'n65_arms_0': dict(schlot=[(-0.1, -1.25, 2.3, .1)], kessel=[(-1.1, 0.8, .1, .55)]),
    'n65_tower_0': dict(schlot=[(-1.05, -.95, 2.2, .1)], bogen=[(-1.25, .6, 0)]), 'n65_tower_1': dict(schlot=[(-1.1, -1.05, 2.4, .1)], bogen=[(-1.25, .5, 0)])
}
def bau(q):
    def g(k):
        k.ao = .9; k.aos = .6
        for a in q.get('licht', ()): laterne(k, (a[0], 0, a[1]), *a[2:])
        for x, z in q.get('rauch', ()): raeucher(k, (x, 0, z))
        for a, b, h, n in q.get('schnur', ()): wimpelkette(k, a, b, h, n)
        for x, z, h, r in q.get('schlot', ()): schlot(k, (x, 0, z), h, r)
        for x, z, ry, s in q.get('kessel', ()): geblaese(k, (x, 0, z), ry, s)
        for x, z, ry in q.get('bogen', ()): gaslampe(k, (x, 0, z), 1.3, ry)
    return g
ALL = {**{'l4_' + n: bau(q) for n, q in L4.items()}, **{'l5_' + n: bau(q) for n, q in L5.items()}}
