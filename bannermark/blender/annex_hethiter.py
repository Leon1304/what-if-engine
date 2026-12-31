# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 57 Hethiter (Gruppe l57): Feuerpfeiler aus gefügten Blöcken mit Bronzeschale, Zwergkiefern in Vorratsgefäßen, Schnüre mit gewebten Tüchern, kleine Steinlöwen ·
# vierkantige Schlote mit Riesenstein-Fuß, Parabel-Feuerloch und runden Zinnen, liegende Dampfkessel mit bronzenem Entenkopf als Dampfhahn, Bronzelampen. Jedes Teil steht frei an einem festen Platz, nichts sitzt auf Dächern oder in Wänden.
from annex import *
import hethiter as P
from hethiter import ST, STH, FUGE, PU, PU2, PU3, HO, HO2, HOH, LEI, OCK, ROT, TON, TON2, BRZ, KIE, KIE2, DU, bx, fl, two_
from nations import lat, mt
from schlank import stange, schlauch
EI, EI2, BRZ2 = 0x55595c, 0x3b3f42, 0x8f622a
def leuchte(k, p, s=1.):
    """Feuerpfeiler: Blockfuß, Holzschaft in Spielerfarbe, Bronzeschale mit Glut"""
    with k.at(p, 0, s): P.fels(k, (0, 0, 0), .24, .24, .2, 0, 1, .3, .025); bx(k, T, (0, .2, 0), (.13, .3, .13)); bx(k, OCK, (0, .32, 0), (.14, .05, .14), ohne=()); bx(k, HO2, (0, .5, 0), (.19, .05, .19), ohne=()); lat(k, [(.05, .55), (.14, .64), (.15, .67), (.11, .66)], [BRZ2, BRZ, BRZ], 8, cap=EMBER); k.ball(0xffb04a, (0, .71, 0), (.055, .09, .055), 0, .1, m='g')
def tuchschnur(k, a, b, h=1.1, n=5):
    """Zwei Holzpfosten auf Steinfüßen, dazwischen eine Schnur mit gewebten Tüchern"""
    (x0, z0), (x1, z1) = a, b
    for x, z in (a, b): P.saeule(k, (x, 0, z), h * .55, .05); stange(k, HO, (x, h * .55, z), (x, h, z), .028, 5); k.cone(BRZ, (x, h, z), .04, .1, 5)
    q = lambda t: (x0 + (x1 - x0) * t, h - .05 - .42 * t * (1 - t), z0 + (z1 - z0) * t); m = 2 * n; [k.rod(LEI, q(i / m), q((i + 1) / m), .009, 3) for i in range(m)]; L = math.dist(a, b); ry = -math.atan2(z1 - z0, x1 - x0); d = L / n * .36
    for i in range(n):
        with k.at(q((i + .5) / n), ry): c = T if i % 2 == 0 else LEI; c2 = LEI if c == T else ROT; two_(k, c, [(-d, -.25, 0), (d, -.25, 0), (d, 0, 0), (-d, 0, 0)]); [fl(k, c2, [(-d, y, e * .004), (d, y, e * .004), (d, y + .035, e * .004), (-d, y + .035, e * .004)][::e]) for y in (-.21, -.08) for e in (1, -1)]; [two_(k, OCK, [(x - d / 3, -.25, 0), (x + d / 3, -.25, 0), (x, -.31, 0)]) for x in (-d * .66, 0, d * .66)]
def kuebel(k, p, s=1.):
    """Zwergkiefer im Vorratsgefäß"""
    with k.at(p, 0, s): lat(k, [(.08, 0), (.15, .11), (.14, .18), (.11, .22), (.13, .25)], [TON2, TON, TON, TON2], 8, cap=0x5a4030); lat(k, [(.152, .105), (.147, .15)], T, 8, cap=False); stange(k, HO2, (0, .24, 0), (.02, .45, 0), .02, 4); k.blob(KIE, (-.03, .42, .01), (.14, .06, .13), 0, .12); k.blob(KIE2, (.04, .53, -.01), (.1, .06, .1), 0, .12)
def loewchen(k, p, ry=0, s=.55): P.fels(k, p, .42, .44, .16, ry, 1, .4, .025); P.steinloewe(k, (p[0], p[1] + .16, p[2] - .02), ry, s)
def schlot(k, p, h, r=.15):
    """Vierkantschlot: Fuß aus Riesensteinen mit Parabel-Feuerloch, Schaft aus Lehmziegeln, Band in Spielerfarbe, Zinnenkranz"""
    with k.at(p):
        f = h * .22; w = lambda y: 2 * r * (1.12 - .34 * (y - f) / (h - f)); P.fels(k, (0, 0, 0), 2.7 * r, 2.7 * r, f, 0, 2 if r > .11 else 1, 2 * r, .03); st = P.stumpf; Y = [f, h * .56, h * .7, h - .1]; [st(k, c, (0, a, 0), w(a) + e, w(a) + e, w(b) + e, w(b) + e, b - a) for a, b, c, e in ((Y[0], Y[1], PU2, 0), (Y[1], Y[2], T, .015), (Y[2], Y[3], PU, 0))]
        for y in (h * .33, h * .45, h * .82): bx(k, HO2, (0, y, 0), (w(y) + .02, .03, w(y) + .02), ohne=())
        a = w(h) + .09; bx(k, HO2, (0, h - .1, 0), (a, .05, a), ohne=()); bx(k, T, (0, h - .05, 0), (a + .04, .07, a + .04), ohne=()); bx(k, DU, (0, h + .021, 0), (a * .6, .004, a * .6)); z = a / 2 - .015; zw = a * .36; [P.zinne(k, (math.sin(q) * z, h + .02, math.cos(q) * z), zw, zw * .95, .045, q) for q in (0, PI / 2, PI, -PI / 2)]
        Q = P.parab(1.3 * r, f * .62, 6, 1.4); z = 1.35 * r + .034; fl(k, EI2, [(x * 1.35, y * 1.2, z) for x, y in Q]); fl(k, EMBER, [(x, y + .02, z + .004) for x, y in Q], 'g'); k.mark('smoke', (0, h + .12, 0))
def rad(k, p, r, w=.05, c=T):
    """Speichenrad, Achse entlang x"""
    x, y, z = p; lat(k, [(r * .8, -w / 2), (r, -w / 2), (r, w / 2), (r * .8, w / 2), (r * .8, -w / 2)], [EI2, EI, EI2, EI2], 9, p, rz=-PI / 2, cap=False); [k.beam(c, (x, y - math.cos(a) * r * .9, z - math.sin(a) * r * .9), (x, y + math.cos(a) * r * .9, z + math.sin(a) * r * .9), w * .7, w * .7, 0, m=mt(c)) for a in (0, PI / 3, -PI / 3)]
def kessel57(k, p, ry=0, s=1.):
    """Dampfkessel auf zwei Steinwiegen: Bänder in Spielerfarbe, Feuerbüchse, Schwungrad, Entenkopf als Dampfhahn, kurzer Schornstein"""
    with k.at(p, ry, s):
        [P.fels(k, (0, 0, z), .4, .14, .22, 0, 1, .22, .02) for z in (.2, -.12)]; lat(k, [(.13, -.32), (.18, -.28), (.18, -.1), (.187, -.1), (.187, .04), (.18, .04), (.18, .26), (.12, .32)], [BRZ2, BRZ, T, T, T, BRZ, BRZ2], 9, (0, .38, 0), rx=PI / 2, cap=BRZ2); bx(k, EI2, (0, 0, -.36), (.36, .5, .2)); bx(k, EMBER, (0, .12, -.465), (.16, .12, .012), m='g'); lat(k, [(.055, 0), (.048, .42), (.08, .46), (.08, .52)], [EI2, T, EI2], 7, (0, .5, -.36), cap=DU)
        schlauch(k, BRZ, [(0, .54, .14), (0, .7, .14), (0, .76, .17)], [.035, .026, .028], 5, 'v'); k.ball(BRZ, (0, .77, .2), (.04, .038, .05), 0); k.cone(OCK, (0, .76, .23), .024, .08, 4, (PI / 2, 0, 0)); rad(k, (.25, .42, -.1), .19, .04); k.rod(EI2, (.15, .42, -.1), (.27, .42, -.1), .022, 5)
def lampe(k, p, ry=0, h=1.35):
    """Bronzelampe: Mast auf Blockfuß, Arm mit Hirschgeweih-Enden, Glocke in Spielerfarbe"""
    with k.at(p, ry): P.fels(k, (0, 0, 0), .2, .2, .15, 0, 1, .25, .02); k.tube(BRZ2, [(0, .15, 0), (0, h, 0)], [.032, .022], 5); k.tube(BRZ2, [(-.1, h + .05, 0), (0, h - .02, 0), (.14, h + .05, 0), (.27, h - .03, 0)], [.008, .02, .018, .016], 5); [k.cone(BRZ, (x, h + .03, 0), .016, .1, 4) for x in (-.05, .08)]; lat(k, [(.038, 0), (.036, .16)], T, 6, (0, h * .45, 0), cap=False); lat(k, [(0, .02), (.09, 0), (.1, 0), (.03, .1)], [EI2, EI2, T], 7, (.27, h - .14, 0), cap=False); k.ball(0xfff0c0, (.27, h - .15, 0), .055, 0, m='g')
# Plätze: licht = Feuerpfeiler (x, z[, Größe]) · kuebel = Zwergkiefern (x, z[, Größe]) · loewe = Steinlöwen (x, z, Drehung, Größe) · schnur = (a, b, Höhe, Anzahl) · schlot = (x, z, Höhe, r) · kessel = (x, z, Drehung, Größe) · lampe = (x, z, Drehung)
L4 = {
    'hall_2_57': dict(licht=[(.42, 2.6, 1.1), (-.42, 2.6, 1.1)], kuebel=[(1.3, .85, 1.1)], loewe=[(1.15, 2.0, 0, .5), (-1.15, 2.0, 0, .5)]),
    'fhome_57_0': dict(licht=[(.3, 1.15, .85)], kuebel=[(-.6, 1.15)]), 'fhome_57_0_b': dict(licht=[(.05, 1.2, .85)], kuebel=[(-.8, 1.2)]), 'fhome_57_0_c': dict(licht=[(-.15, 1.2, .85)], kuebel=[(1.15, .95)]),
    'fhome_57_1': dict(licht=[(.1, 1.2, .85)], kuebel=[(.75, 1.15)]), 'fhome_57_1_b': dict(licht=[(-.55, 1.2, .85)], kuebel=[(.3, 1.2)]), 'fhome_57_1_c': dict(licht=[(-.1, 1.2, .85)], kuebel=[(-.9, 1.1)]),
    'fhome_57_2': dict(licht=[(.75, 1.2, .85), (-.7, 1.25, .85)]), 'fhome_57_2_b': dict(licht=[(-.5, 1.25, .85)], kuebel=[(1.25, .9)]), 'fhome_57_2_c': dict(licht=[(.35, 1.02, .85)], kuebel=[(-.5, 1.25)]),
    'n57_barracks_1': dict(licht=[(.55, 2.0), (-.56, 2.0)]), 'n57_market_1': dict(licht=[(.55, -.25), (-.55, -.25)], schnur=[((-1.1, 2.1), (1.1, 2.1), 1.15, 6)]), 'n57_range_1': dict(licht=[(.2, 1.9), (1.4, 1.9)]),
    'n57_stable_1': dict(licht=[(.5, 1.95), (-.5, 1.95)]), 'n57_temple_1': dict(licht=[(.55, 2.05), (-.55, 2.05)], kuebel=[(.75, .15), (-.75, .15)]), 'n57_know_0': dict(licht=[(.5, 1.2, .85)], kuebel=[(-.55, 1.15)]),
    'n57_castle_0': dict(licht=[(1.15, 2.8, 1.1), (-1.15, 2.8, 1.1)]), 'n57_siege_0': dict(licht=[(.8, 2.0), (-.95, 2.0)]), 'n57_arms_0': dict(licht=[(.5, 1.2, .85)]), 'n57_tower_0': dict(licht=[(.52, 1.2, .85), (-.35, 1.2, .85)]), 'n57_tower_1': dict(licht=[(.3, 1.3, .85), (-.45, 1.15, .85)])}
L5 = {
    'hall_2_57': dict(schlot=[(1.28, .3, 3.8, .12)], kessel=[(-1.25, .58, 0, .72)], lampe=[(-1.4, 2.8, 0), (1.4, 2.8, PI)]),
    'fhome_57_0': dict(schlot=[(1.2, -.75, 2.1, .1)], lampe=[(1.3, .9, PI)]), 'fhome_57_0_b': dict(schlot=[(.2, -1.18, 2.1, .1)], kessel=[(.45, .02, 1.57, .5)]), 'fhome_57_0_c': dict(schlot=[(-.08, .6, 2.2, .08)], lampe=[(-1.0, 1.1, 0)]),
    'fhome_57_1': dict(schlot=[(.48, .42, 2.4, .1)], lampe=[(-.25, 1.3, 0)]), 'fhome_57_1_b': dict(schlot=[(1.2, -.9, 2.3, .1)], lampe=[(1.32, .8, PI)]), 'fhome_57_1_c': dict(schlot=[(1.0, -1.2, 2.3, .09)], lampe=[(1.3, .55, PI)]),
    'fhome_57_2': dict(schlot=[(.9, .85, 2.6, .1)], lampe=[(-1.34, .9, 0)]), 'fhome_57_2_b': dict(schlot=[(1.2, 0, 2.5, .09)], kessel=[(-1.15, .25, 0, .5)]), 'fhome_57_2_c': dict(schlot=[(1.2, .06, 2.5, .09)], lampe=[(-.05, 1.3, 0)]),
    'n57_barracks_1': dict(schlot=[(1.98, -.5, 3.1, .13)], lampe=[(-1.6, 1.8, 0)]), 'n57_market_1': dict(schlot=[(-1.98, -1.45, 3.0, .12)], lampe=[(1.92, -.6, PI)]), 'n57_range_1': dict(schlot=[(1.98, -.85, 3.0, .13)], kessel=[(1.35, -.7, 1.57, .7)]),
    'n57_stable_1': dict(schlot=[(-.8, -.5, 3.0, .1)], lampe=[(-1.65, 1.8, 0)]), 'n57_temple_1': dict(schlot=[(-1.6, -1.8, 3.0, .12)], lampe=[(1.65, -1.6, PI)]), 'n57_know_0': dict(schlot=[(-1.08, .2, 2.5, .08)], lampe=[(1.3, .92, PI)]),
    'n57_castle_0': dict(schlot=[(1.38, -2.78, 3.5, .1), (-1.38, -2.78, 3.5, .1)], lampe=[(2.88, 1.4, PI / 2), (-2.88, 1.4, PI / 2)]), 'n57_siege_0': dict(schlot=[(2.05, -.45, 3.0, .12)], lampe=[(2.05, 1.35, PI)]), 'n57_arms_0': dict(schlot=[(.62, -1.22, 2.3, .09)], lampe=[(-1.3, .55, 0)]),
    'n57_tower_0': dict(schlot=[(1.0, -1.05, 2.4, .1)], lampe=[(-1.28, .2, 0)]), 'n57_tower_1': dict(lampe=[(-1.28, -.4, 0), (1.3, .45, PI)])}
def bau(q):
    def g(k):
        k.ao = .9; k.aos = .6
        for a in q.get('licht', ()): leuchte(k, (a[0], 0, a[1]), *a[2:])
        for a in q.get('kuebel', ()): kuebel(k, (a[0], 0, a[1]), *a[2:])
        for x, z, ry, s in q.get('loewe', ()): loewchen(k, (x, 0, z), ry, s)
        for a, b, h, n in q.get('schnur', ()): tuchschnur(k, a, b, h, n)
        for x, z, h, r in q.get('schlot', ()): schlot(k, (x, 0, z), h, r)
        for x, z, ry, s in q.get('kessel', ()): kessel57(k, (x, 0, z), ry, s)
        for x, z, ry in q.get('lampe', ()): lampe(k, (x, 0, z), ry)
    return g
ALL = {**{'l4_' + n: bau(q) for n, q in L4.items()}, **{'l5_' + n: bau(q) for n, q in L5.items()}}
