# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 63 Babylonier (Gruppe l63): glasierte Feuerpfeiler mit Rosetten, Dattelpalmen in blauen Kübeln, Löwentafeln, Schnüre mit Sternwimpeln ·
# Stufenschlote aus Lehmziegeln mit blauen Glasurbändern und Stufenzinnen, liegende Dampfkessel auf Ziegelwiegen mit Löwenkopf als Dampfhahn, Sternlaternen. Jedes Teil steht frei an einem festen Platz, nichts sitzt auf Dächern oder in Wänden.
from annex import *
import babylonier as P
from babylonier import LZ, LZ2, LZ3, GL, GL2, GL3, GB, WS, BRZ, HO, HO2, HOH, DU, bx, fl, two_, qz_, stern, loewe, rosette, zinne
from nations import lat, mt
from schlank import stange
EI, EI2, BRZ2 = 0x55595c, 0x3b3f42, 0x8f622a
def leuchte(k, p, s=1.):
    """Feuerpfeiler: Lehmsockel, glasierter Schaft mit Rosetten und Feld in Spielerfarbe, Bronzeschale mit Glut"""
    with k.at(p, 0, s):
        bx(k, LZ2, (0, 0, 0), (.28, .09, .28)); bx(k, GL, (0, .09, 0), (.18, .46, .18)); bx(k, GB, (0, .09, 0), (.2, .03, .2), ohne=(0,)); bx(k, T, (0, .3, 0), (.196, .16, .196), ohne=()); bx(k, GB, (0, .53, 0), (.24, .04, .24), ohne=())
        for q in range(4):
            with k.at((0, 0, 0), q * PI / 2): rosette(k, 0, .2, .096, .05); q == 0 and stern(k, (0, .38, .102), .07, GB, 0, None)
        lat(k, [(.05, .57), (.14, .65), (.15, .68), (.11, .67)], [BRZ2, BRZ, BRZ], 8, cap=EMBER); k.ball(0xffb04a, (0, .72, 0), (.055, .09, .055), 0, .1, m='g')
def kuebel(k, p, s=1.): P.kuebel_(k, p, .62 * s)
def loewentafel(k, p, ry=0, s=1.):
    """Niedrige Tafel aus Glasurziegeln mit schreitendem Löwen auf beiden Seiten"""
    with k.at(p, ry, s):
        bx(k, LZ2, (0, 0, 0), (.66, .08, .22)); bx(k, GL, (0, .08, 0), (.58, .42, .12)); bx(k, T, (0, .5, 0), (.62, .06, .16), ohne=()); [zinne(k, (x, .56, 0), .15, .13, .08) for x in (-.21, 0, .21)]
        for q in (0, PI):
            with k.at((0, 0, 0), q): loewe(k, (-.03, .3, .066), .145); P.qd(k, GB, (0, .1, .063), (.58, .025)); P.qd(k, GB, (0, .46, .063), (.58, .025))
def wimpelschnur(k, a, b, h=1.15, n=6):
    """Zwei glasierte Pfosten, dazwischen eine Schnur mit Wimpeln und Sternen"""
    (x0, z0), (x1, z1) = a, b
    for x, z in (a, b): bx(k, GL, (x, 0, z), (.17, .3, .17)); bx(k, GB, (x, .3, z), (.2, .035, .2), ohne=()); stange(k, HO, (x, .33, z), (x, h, z), .028, 5); k.ball(GB, (x, h + .03, z), .045, 0)
    q = lambda t: (x0 + (x1 - x0) * t, h - .05 - .42 * t * (1 - t), z0 + (z1 - z0) * t); m = 2 * n; [k.rod(WS, q(i / m), q((i + 1) / m), .009, 3) for i in range(m)]; L = math.dist(a, b); ry = -math.atan2(z1 - z0, x1 - x0); d = L / n * .36
    for i in range(n):
        with k.at(q((i + .5) / n), ry): c = (T, GL, T, WS)[i % 4]; two_(k, c, [(-d, 0, 0), (-d, -.2, 0), (0, -.31, 0), (d, -.2, 0), (d, 0, 0)]); [stern(k, (0, -.14, e * .005), min(d * .7, .085), WS if c == T else GB if c == GL else GL, 0 if e > 0 else PI, None) for e in (1, -1)]
def schlot(k, p, h, r=.13):
    """Stufenschlot wie ein kleiner Tempelturm: drei zurückgesetzte Ziegelstufen, Glasurbänder, Feld in Spielerfarbe, Zinnenkranz, Feuerloch"""
    with k.at(p):
        a = 2 * r; H = [(0, h * .2, a * 1.3), (h * .2, h * .56, a * 1.1), (h * .56, h - .08, a * .9)]
        for (y0, y1, w), c in zip(H, (LZ2, LZ, LZ3)): bx(k, c, (0, y0, 0), (w, y1 - y0, w)); bx(k, GL, (0, y1 - .1, 0), (w + .02, .07, w + .02), ohne=()); bx(k, GB, (0, y1 - .026, 0), (w + .035, .032, w + .035), ohne=())
        w = a * 1.1; bx(k, T, (0, h * .36, 0), (w + .016, h * .1, w + .016), ohne=())
        w = a * .9; bx(k, T, (0, h * .72, 0), (w + .016, h * .09, w + .016), ohne=()); m = w + .12; bx(k, GL2, (0, h - .08, 0), (m, .08, m), ohne=()); qz_(k, DU, (0, h + .004, 0), (w * .62, w * .62)); zw = m * .34
        for q in range(4):
            with k.at((0, h, 0), q * PI / 2): [zinne(k, (x, 0, m / 2 - .02), zw, zw * .95, .04) for x in ((-m / 2 + zw / 2, m / 2 - zw / 2) if q % 2 == 0 else ())]
        z = a * .65 + .004; f = min(h * .2 - .14, .3); fl(k, EI2, [(x * 1.25, y * 1.15, z) for x, y in P.bogen_(a * .62, f)]); fl(k, EMBER, [(x, y + .02, z + .005) for x, y in P.bogen_(a * .5, f * .8)], 'g'); k.mark('smoke', (0, h + .1, 0))
def rad(k, p, r, w=.05, c=T):
    """Speichenrad, Achse entlang x"""
    x, y, z = p; lat(k, [(r * .8, -w / 2), (r, -w / 2), (r, w / 2), (r * .8, w / 2), (r * .8, -w / 2)], [EI2, EI, EI2, EI2], 9, p, rz=-PI / 2, cap=False); [k.beam(c, (x, y - math.cos(a) * r * .9, z - math.sin(a) * r * .9), (x, y + math.cos(a) * r * .9, z + math.sin(a) * r * .9), w * .7, w * .7, 0, m=mt(c)) for a in (0, PI / 3, -PI / 3)]
def kessel63(k, p, ry=0, s=1.):
    """Dampfkessel auf Wiegen aus Glasurziegeln: Bronze und Blau, Löwenkopf als Dampfhahn, Feuerbüchse, Schwungrad, kurzer Schornstein"""
    with k.at(p, ry, s):
        [(bx(k, LZ2, (0, 0, z), (.42, .1, .13)), bx(k, GL, (0, .1, z), (.36, .14, .11))) for z in (.2, -.12)]; lat(k, [(.13, -.32), (.18, -.28), (.18, -.1), (.187, -.1), (.187, .04), (.18, .04), (.18, .2), (.12, .26)], [BRZ2, GL3, T, T, T, GL3, BRZ], 9, (0, .4, 0), rx=PI / 2, cap=BRZ2); bx(k, LZ2, (0, 0, -.36), (.38, .5, .2)); bx(k, GB, (0, .5, -.36), (.41, .035, .23), ohne=()); bx(k, EMBER, (0, .12, -.465), (.16, .12, .012), m='g'); lat(k, [(.055, 0), (.048, .42), (.08, .46), (.08, .52)], [EI2, T, GB], 7, (0, .53, -.36), cap=DU)
        k.ball(WS, (0, .4, .29), (.1, .1, .045), 0); k.ball(GB, (0, .405, .325), (.065, .065, .06), 0); k.rod(BRZ, (0, .385, .36), (0, .37, .43), .022, 5); [k.ball(DU, (q * .028, .43, .375), .011, 0) for q in (1, -1)]; rad(k, (.25, .42, -.1), .19, .04); k.rod(EI2, (.15, .42, -.1), (.27, .42, -.1), .022, 5)
def lampe(k, p, ry=0, h=1.35):
    """Sternlaterne: Glasursockel, Bronzemast mit Arm, Glocke in Spielerfarbe, Stern an der Spitze"""
    with k.at(p, ry): bx(k, GL, (0, 0, 0), (.18, .16, .18)); bx(k, GB, (0, .16, 0), (.21, .03, .21), ohne=()); k.tube(BRZ2, [(0, .18, 0), (0, h, 0)], [.032, .022], 5); [stern(k, (0, h + .08, e * .006), .1, GB, 0 if e > 0 else PI, None) for e in (1, -1)]; k.tube(BRZ2, [(0, h - .16, 0), (.12, h + .0, 0), (.27, h - .03, 0)], [.018, .018, .016], 5); lat(k, [(.038, 0), (.036, .16)], T, 6, (0, h * .45, 0), cap=False); lat(k, [(0, .02), (.09, 0), (.1, 0), (.03, .1)], [EI2, EI2, T], 7, (.27, h - .14, 0), cap=False); k.ball(0xfff0c0, (.27, h - .15, 0), .055, 0, m='g')
# Plätze: licht = Feuerpfeiler (x, z[, Größe]) · kuebel = Palmen (x, z[, Größe]) · loewe = Löwentafeln (x, z, Drehung, Größe) · schnur = (a, b, Höhe, Anzahl) · schlot = (x, z, Höhe, r) · kessel = (x, z, Drehung, Größe) · lampe = (x, z, Drehung)
L4 = {
    'hall_2_63': dict(licht=[(1.8, 2.72, 1.1), (-1.8, 2.72, 1.1)], loewe=[(1.15, .85, 0, 1.0), (-1.15, .85, 0, 1.0)]),
    'fhome_63_0': dict(licht=[(.26, 1.26, .85)], kuebel=[(-.62, 1.1)]), 'fhome_63_0_b': dict(licht=[(.5, 1.26, .85)], kuebel=[(-.6, 1.15)]), 'fhome_63_0_c': dict(licht=[(.5, 1.26, .85)], kuebel=[(-.6, 1.25)]),
    'fhome_63_1': dict(licht=[(.5, 1.28, .85)], kuebel=[(-.95, 1.2)]), 'fhome_63_1_b': dict(licht=[(.67, 1.31, .85)], kuebel=[(-.3, 1.2)]), 'fhome_63_1_c': dict(licht=[(.9, 1.02, .85)], kuebel=[(-.1, .65)]),
    'fhome_63_2': dict(licht=[(.5, 1.28, .85), (-.5, 1.28, .85)]), 'fhome_63_2_b': dict(licht=[(.5, 1.28, .85)], kuebel=[(1.22, 1.0)]), 'fhome_63_2_c': dict(licht=[(.42, 1.28, .85)], kuebel=[(-.4, 1.3)]),
    'n63_barracks_1': dict(licht=[(.78, 1.86), (-.78, 1.86)], loewe=[(1.6, 1.9, 0, .9)]), 'n63_market_1': dict(licht=[(.78, 1.9), (-.78, 1.9)], schnur=[((-1.2, 2.12), (1.2, 2.12), 1.2, 6)]), 'n63_range_1': dict(licht=[(.82, 1.86), (-.6, 1.81)]),
    'n63_stable_1': dict(licht=[(.78, 1.85), (-.78, 1.85)]), 'n63_temple_1': dict(licht=[(.78, 1.85), (-.78, 1.85)], kuebel=[(.75, 1.2)]), 'n63_know_0': dict(licht=[(.5, 1.26, .85)], kuebel=[(-1.0, .85)]),
    'n63_castle_0': dict(licht=[(1.43, 2.77, 1.1), (-1.43, 2.77, 1.1)]), 'n63_siege_0': dict(licht=[(.78, 2.02), (-.78, 2.02)]), 'n63_arms_0': dict(licht=[(.3, 1.26, .85)]), 'n63_tower_0': dict(licht=[(.54, 1.26, .85), (-.54, 1.26, .85)]), 'n63_tower_1': dict(licht=[(.3, 1.28, .85), (-.5, 1.28, .85)])}
L5 = {
    'hall_2_63': dict(schlot=[(-2.42, -2.14, 3.8, .14)], kessel=[(2.54, -1.7, 0, .72)], lampe=[(-1.3, 1.45, 0), (1.3, 1.45, PI)]),
    'fhome_63_0': dict(schlot=[(.94, -1.1, 2.2, .1)], lampe=[(1.1, .45, PI)]), 'fhome_63_0_b': dict(schlot=[(.45, -1.18, 2.2, 0.09)], lampe=[(1.1, .65, PI)]), 'fhome_63_0_c': dict(schlot=[(1.15, -1.01, 2.2, 0.09)], lampe=[(.8, 1.0, PI)]),
    'fhome_63_1': dict(schlot=[(1.22, .26, 2.5, .1)], kessel=[(-.9, .55, 0, .5)]), 'fhome_63_1_b': dict(schlot=[(1.25, -.6, 2.5, 0.1)], kessel=[(1.18, .78, 1.57, .5)]), 'fhome_63_1_c': dict(schlot=[(1.2, -.14, 2.5, .1)], lampe=[(1.3, .62, PI)]),
    'fhome_63_2': dict(schlot=[(-1.37, -.5, 2.8, 0.09)], lampe=[(-.85, 1.25, 0)]), 'fhome_63_2_b': dict(schlot=[(1.32, 0, 2.8, 0.09)], lampe=[(-.7, .95, 0)]), 'fhome_63_2_c': dict(schlot=[(1.3, -.6, 2.8, 0.09)], lampe=[(1.32, .62, PI)]),
    'n63_barracks_1': dict(schlot=[(2.0, -.58, 3.1, .13)], lampe=[(2.05, 1.45, PI)]), 'n63_market_1': dict(schlot=[(-1.98, -1.1, 3.0, .13)], lampe=[(2.03, .8, PI)]), 'n63_range_1': dict(schlot=[(1.98, -.9, 3.0, .13)], kessel=[(1.4, -.78, 1.57, .6)], lampe=[(2.05, 1.3, PI)]),
    'n63_stable_1': dict(schlot=[(-2.1, -.8, 3.0, .1)], lampe=[(1.66, 1.82, PI)]), 'n63_temple_1': dict(schlot=[(-1.86, -1.5, 3.2, .13)], lampe=[(1.1, .8, PI)]), 'n63_know_0': dict(schlot=[(1.18, .06, 2.5, .09)], lampe=[(1.25, .95, PI)]),
    'n63_castle_0': dict(schlot=[(1.38, -2.74, 3.5, .12), (-1.38, -2.74, 3.5, .12)], lampe=[(2.86, 1.5, PI / 2), (-2.86, 1.5, PI / 2)]), 'n63_siege_0': dict(schlot=[(1.85, -.54, 3.0, .13)], kessel=[(1.82, -1.38, 0, .65)], lampe=[(-2.0, 1.42, 0)]), 'n63_arms_0': dict(schlot=[(.59, -1.23, 2.4, 0.09)], lampe=[(-1.26, .82, 0)]),
    'n63_tower_0': dict(schlot=[(.86, -1.18, 2.4, .1)], lampe=[(1.26, .86, PI)]), 'n63_tower_1': dict(schlot=[(1.06, -.98, 2.6, .1)], lampe=[(1.26, .34, PI)])}
def bau(q):
    def g(k):
        k.ao = .9; k.aos = .6
        for a in q.get('licht', ()): leuchte(k, (a[0], 0, a[1]), *a[2:])
        for a in q.get('kuebel', ()): kuebel(k, (a[0], 0, a[1]), *a[2:])
        for x, z, ry, s in q.get('loewe', ()): loewentafel(k, (x, 0, z), ry, s)
        for a, b, h, n in q.get('schnur', ()): wimpelschnur(k, a, b, h, n)
        for x, z, h, r in q.get('schlot', ()): schlot(k, (x, 0, z), h, r)
        for x, z, ry, s in q.get('kessel', ()): kessel63(k, (x, 0, z), ry, s)
        for x, z, ry in q.get('lampe', ()): lampe(k, (x, 0, z), ry)
    return g
ALL = {**{'l4_' + n: bau(q) for n, q in L4.items()}, **{'l5_' + n: bau(q) for n, q in L5.items()}}
