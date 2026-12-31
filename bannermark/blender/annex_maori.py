# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 59 Māori (Gruppe l59): rote Lichtpfosten mit Öllaterne und Federkranz, Flachsbüsche im Flechtkorb, Schnüre mit Webtüchern und Federn ·
# runde Schlote aus Flusssteinen mit Kerbband, Dampfkessel, die ihren Dampf aus einer heißen Quelle holen, Lampen, deren Arm sich wie ein junges Farnblatt einrollt. Jedes Teil steht frei an einem festen Platz.
from annex import *
import maori as P
from maori import RO, RO2, SW, WE, SI, SI2, SI3, HO, HO2, HO3, STE, STE2, STE3, DU, FA, FA2, bx, fl, two_, kerben
from nations import lat, mt
from schlank import stange, schlauch
EI, EI2, KU, KU2 = 0x4d545c, 0x33383e, 0xb8743c, 0x8a5228
def leuchte(k, p, s=1.):
    """Lichtpfosten: Steinfuß, roter Pfosten mit Kerbband in Spielerfarbe, Öllaterne, Federkranz"""
    with k.at(p, 0, s): lat(k, [(.13, 0), (.11, .1)], STE, 7, cap=STE3); bx(k, RO, (0, .1, 0), (.09, .42, .09)); bx(k, T, (0, .24, 0), (.105, .12, .105), ohne=()); [bx(k, c, (0, y, 0), (.1, .03, .1), ohne=()) for y, c in ((.21, WE), (.36, SW))]; bx(k, HO2, (0, .52, 0), (.2, .035, .2), ohne=()); bx(k, 0xffc65a, (0, .555, 0), (.12, .15, .12), m='g'); [bx(k, SW, (a * .068, .555, b * .068), (.022, .15, .022)) for a in (1, -1) for b in (1, -1)]; lat(k, [(.14, .7), (.03, .8)], RO, 4, ph=PI / 4, cap=False); lat(k, [(.03, .79), (.06, .85), (.0, .97)], [WE, T], 6)
def kuebel(k, p, s=1.):
    """Flachsbusch im Flechtkorb"""
    with k.at(p, 0, s):
        lat(k, [(.11, 0), (.15, .13), (.14, .2)], [SI2, SI], 8, cap=0x5a4030); lat(k, [(.142, .07), (.153, .12)], T, 8, cap=False)
        for i in range(9): a = i / 9 * TAU; r = (.12, .24, .18)[i % 3]; h = (.42, .28, .36)[i % 3]; x, z = math.sin(a), math.cos(a); two_(k, (0x5f8f58, 0x7ba86a, 0x4f7d50)[i % 3], [(x * .04 - z * .025, .19, z * .04 + x * .025), (x * r * .6 - z * .024, .19 + h * .75, z * r * .6 + x * .024), (x * r * 1.2, .19 + h, z * r * 1.2), (x * .04 + z * .025, .19, z * .04 - x * .025)])
        stange(k, 0x4a2a20, (0, .2, 0), (.03, .8, 0), .013, 4); [k.cone(0xa03a28, (.03 + q * .035, .66 + i * .05, 0), .02, .07, 4) for i, q in enumerate((1, -1, 1))]
def tuchschnur(k, a, b, h=1.1, n=5):
    """Zwei rote Pfosten, dazwischen eine Schnur mit Webtüchern und Federn"""
    (x0, z0), (x1, z1) = a, b
    for x, z in (a, b): P.pfosten(k, (x, 0, z), h, .75); 
    h *= .75; q = lambda t: (x0 + (x1 - x0) * t, h - .02 - .3 * t * (1 - t), z0 + (z1 - z0) * t); m = 2 * n; [k.rod(SI2, q(i / m), q((i + 1) / m), .009, 3) for i in range(m)]; L = math.dist(a, b); ry = -math.atan2(z1 - z0, x1 - x0); d = L / n * .34
    for i in range(n):
        with k.at(q((i + .5) / n), ry): c = (T, SI3)[i % 2]; two_(k, c, [(-d, -.2, 0), (d, -.2, 0), (d, 0, 0), (-d, 0, 0)]); two_(k, SW, [(-d, -.25, 0), (d, -.25, 0), (d, -.2, 0), (-d, -.2, 0)]); [fl(k, WE if c == T else RO, [(x - e * d * .28, -.17, e * .004), (x + e * d * .28, -.17, e * .004), (x, -.06, e * .004)]) for x in (-d * .5, d * .5) for e in (1, -1)]
def schlot(k, p, h, r=.13):
    """Runder Schlot: Fuß aus Flusssteinen mit Feuerloch, geweißter Schaft, Band in Spielerfarbe mit Kerben, rote Krone"""
    with k.at(p):
        f = h * .2; n = 9; q = lambda y: r * (1.12 - .34 * (y - f) / (h - f)); lat(k, [(r * 1.6, 0), (r * 1.55, f * .5), (r * 1.3, f)], [STE2, STE], n, cap=STE3); lat(k, [(q(f), f), (q(h * .52), h * .52)], 0xd8cdb8, n, cap=False); lat(k, [(q(h * .52) + .012, h * .52), (q(h * .68) + .012, h * .68)], T, n, cap=False); lat(k, [(q(h * .68), h * .68), (q(h * .9), h * .9)], 0xd8cdb8, n, cap=False)
        [lat(k, [(q(y) + .014, y), (q(y) + .014, y + .035)], c, n, cap=False) for y, c in ((h * .52 - .035, SW), (h * .68, SW), (h * .3, RO))]; R = q(h) + .035; lat(k, [(q(h * .9), h * .9), (R, h * .93), (R, h), (R * .62, h), (R * .62, h - .03)], [RO, RO2, RO, DU], n, cap=DU)
        for i in range(n): a = (i + .5) / n * TAU; w = q(h * .6) * .26; x, z = math.sin(a), math.cos(a); o = q(h * .55) * math.cos(PI / n) + .017; fl(k, (WE, SW, WE)[i % 3], [(x * o - z * w, h * .54, z * o + x * w), (x * o + z * w, h * .54, z * o - x * w), (x * (o - .004), h * .64, z * (o - .004))])
        z = r * 1.58; bx(k, EI2, (0, 0, z - .06), (r * 1.5, f * .72, .1)); fl(k, EMBER, [(-r * .5, .04, z - .008), (r * .5, .04, z - .008), (r * .5, f * .55, z - .008), (-r * .5, f * .55, z - .008)], 'g'); k.mark('smoke', (0, h + .06, 0))
def rad(k, p, r, w=.05, c=T): x, y, z = p; lat(k, [(r * .8, -w / 2), (r, -w / 2), (r, w / 2), (r * .8, w / 2), (r * .8, -w / 2)], [EI2, EI, EI2, EI2], 9, p, rz=-PI / 2, cap=False); [k.beam(c, (x, y - math.cos(a) * r * .9, z - math.sin(a) * r * .9), (x, y + math.cos(a) * r * .9, z + math.sin(a) * r * .9), w * .7, w * .7, 0, m=mt(c)) for a in (0, PI / 3, -PI / 3)]
def kessel59(k, p, ry=0, s=1.):
    """Dampfkessel über einer heißen Quelle: Kupferrohr taucht ins Sinterbecken, Bänder in Spielerfarbe, Schwungrad, eingerolltes Dampfrohr"""
    with k.at(p, ry, s):
        [bx(k, HO, (0, 0, z), (.4, .18, .1)) for z in (.2, -.16)]; lat(k, [(.1, -.36), (.18, -.3), (.18, -.12), (.188, -.12), (.188, .02), (.18, .02), (.18, .26), (.1, .33)], [KU2, KU, T, T, T, KU, KU2], 9, (0, .34, 0), rx=PI / 2, cap=KU2); [lat(k, [(.186, z), (.186, z + .03)], EI2, 9, (0, .34, 0), rx=PI / 2, cap=False) for z in (-.24, .16)]
        schlauch(k, KU, [(0, .5, .14), (0, .68, .14), (.0, .78, .08), (0, .76, -.02), (0, .69, -.02), (0, .68, .04)], [.036, .034, .03, .026, .022, .018], 6, 'v'); schlauch(k, KU2, [(-.12, .34, .28), (-.12, .34, .42), (-.05, .24, .5), (0, .08, .5)], [.03] * 4, 5, 'v'); n = 8; lat(k, [(.2, 0), (.19, .1), (.14, .11), (.12, .06)], [STE3, 0xe8dcc4, 0xe0a860], n, (0, 0, .5), cap=0x62c4bc); [k.ball(0xf2f6f4, (x, y, z), .04, 0) for x, y, z in ((.07, .17, .55), (-.06, .23, .52))]
        rad(k, (.26, .38, -.08), .19, .04); k.rod(EI2, (.15, .38, -.08), (.28, .38, -.08), .022, 5); k.mark('smoke', (0, .82, .06))
def lampe(k, p, ry=0, h=1.3):
    """Eisenlampe, deren Arm sich wie ein junges Farnblatt einrollt, Glocke in Spielerfarbe"""
    with k.at(p, ry):
        lat(k, [(.1, 0), (.075, .1), (.035, .14)], [EI2, EI], 7, cap=False); m = 9; A = [(.13 - math.cos(i / m * TAU * 1.05) * .13 * (1 - .55 * i / m), h + math.sin(i / m * TAU * 1.05) * .15 * (1 - .55 * i / m), 0) for i in range(m + 1)]; k.tube(EI2, [(0, .1, 0), (0, h * .6, 0)] + A, [.03, .028] + [.026 - .0014 * i for i in range(m + 1)], 5); lat(k, [(.036, 0), (.034, .16)], T, 6, (0, h * .42, 0), cap=False); [lat(k, [(.037, 0), (.037, .02)], WE, 6, (0, h * .42 + y, 0), cap=False) for y in (-.03, .17)]
        k.rod(EI2, (.24, h + .02, 0), (.24, h - .08, 0), .01, 4); lat(k, [(0, .02), (.09, 0), (.1, 0), (.03, .09)], [EI2, EI2, T], 7, (.24, h - .16, 0), cap=False); k.ball(0xfff0c0, (.24, h - .17, 0), .052, 0, m='g')
# Plätze: licht = Lichtpfosten (x, z[, Größe]) · kuebel = Flachsbüsche (x, z[, Größe]) · schnur = (a, b, Höhe, Anzahl) · schlot = (x, z, Höhe, r) · kessel = (x, z, Drehung, Größe) · lampe = (x, z, Drehung)
L4 = {
    'hall_2_59': dict(licht=[(.72, 2.0, 1.1), (-.72, 2.0, 1.1)], kuebel=[(1.3, 1.95, 1.1)]),
    'fhome_59_0': dict(licht=[(-.3, 1.2, .85)], kuebel=[(1.1, .6, .9)]), 'fhome_59_0_b': dict(licht=[(0, 1.2, .85)], kuebel=[(.25, 1.3, .9)]), 'fhome_59_0_c': dict(licht=[(.1, 1.2, .85)], kuebel=[(-.2, 1.2, .9)]),
    'fhome_59_1': dict(licht=[(.3, .75, .85)], kuebel=[(-.8, 1.1, .9)]), 'fhome_59_1_b': dict(licht=[(-.1, 1.15, .85)], kuebel=[(1.2, .7, .9)]), 'fhome_59_1_c': dict(licht=[(0, 1.2, .85)], kuebel=[(-.6, 1.2, .9)]),
    'fhome_59_2': dict(licht=[(.45, .9, .8), (-.4, .95, .8)]), 'fhome_59_2_b': dict(licht=[(0, 1.2, .85)], kuebel=[(.8, 1.15, .9)]), 'fhome_59_2_c': dict(licht=[(.3, 1.2, .85)], kuebel=[(-.15, 1.15, .9)]),
    'n59_barracks_1': dict(licht=[(.9, 1.7), (-.6, 1.7)]), 'n59_market_1': dict(licht=[(.9, 1.9), (-.9, 1.9)], schnur=[((-.8, -.3), (1.0, -.3), 1.25, 5)]), 'n59_range_1': dict(licht=[(.2, 1.9), (1.4, 1.9)]),
    'n59_stable_1': dict(licht=[(.4, 1.9), (-.4, 1.9)]), 'n59_temple_1': dict(licht=[(-.45, .7), (-1.15, .7)], kuebel=[(1.2, 1.7)]), 'n59_know_0': dict(licht=[(.1, 1.2, .85)], kuebel=[(1.1, 1.1, .9)]),
    'n59_castle_0': dict(licht=[(.45, 2.8, 1.1), (-.45, 2.8, 1.1)]), 'n59_siege_0': dict(licht=[(.7, 1.9), (-.7, 1.9)]), 'n59_arms_0': dict(licht=[(0, 1.2, .85)]), 'n59_tower_0': dict(licht=[(.4, 1.2, .85), (-.4, 1.2, .85)]), 'n59_tower_1': dict(licht=[(.3, 1.3, .8), (-.4, 1.25, .8)])}
L5 = {
    'hall_2_59': dict(schlot=[(2.72, -1.0, 3.8, .12)], kessel=[(-.8, 1.3, 0, .72)], lampe=[(-1.2, 2.2, 0), (1.2, 2.2, PI)]),
    'fhome_59_0': dict(schlot=[(1.0, -.25, 2.1, .09)], lampe=[(1.25, .9, PI)]), 'fhome_59_0_b': dict(schlot=[(.95, -.5, 2.1, .09)], kessel=[(.0, .7, 1.57, .5)]), 'fhome_59_0_c': dict(schlot=[(.6, .15, 2.2, .08)], lampe=[(-1.0, 1.05, 0)]),
    'fhome_59_1': dict(schlot=[(.9, .45, 2.4, .09)], lampe=[(-.4, 1.3, 0)]), 'fhome_59_1_b': dict(schlot=[(.75, .3, 2.3, .09)], lampe=[(.8, 1.25, PI)]), 'fhome_59_1_c': dict(schlot=[(1.35, -.2, 2.3, .09)], lampe=[(1.3, .8, PI)]),
    'fhome_59_2': dict(schlot=[(-1.2, -1.05, 2.6, .09)], lampe=[(.85, 1.05, PI)]), 'fhome_59_2_b': dict(schlot=[(1.35, -.35, 2.5, .09)], kessel=[(-.25, .55, 0, .5)]), 'fhome_59_2_c': dict(schlot=[(1.3, .85, 2.5, .08)], lampe=[(.35, 1.0, 0)]),
    'n59_barracks_1': dict(schlot=[(.95, -.05, 3.1, .11)], lampe=[(.85, .3, PI)]), 'n59_market_1': dict(schlot=[(1.02, .06, 3.0, .1)], lampe=[(0, 2.0, 0)]), 'n59_range_1': dict(schlot=[(1.85, -1.0, 3.0, .13)], kessel=[(.7, -.5, 1.57, .7)]),
    'n59_stable_1': dict(schlot=[(.85, .05, 3.0, .11)], lampe=[(.2, 1.7, 0)]), 'n59_temple_1': dict(schlot=[(.45, -1.0, 3.0, .11)], lampe=[(.1, 1.2, 0)]), 'n59_know_0': dict(schlot=[(.8, -1.1, 2.5, .08)], lampe=[(1.25, .7, PI)]),
    'n59_castle_0': dict(schlot=[(1.86, -1.0, 3.5, .1), (-1.86, -1.0, 3.5, .1)], lampe=[(.5, 1.95, PI), (-.5, 1.95, 0)]), 'n59_siege_0': dict(schlot=[(1.02, -.22, 3.0, .11)], lampe=[(-.6, 1.6, 0)]), 'n59_arms_0': dict(schlot=[(.35, -1.2, 2.3, .09)], lampe=[(-1.2, .8, 0)]),
    'n59_tower_0': dict(schlot=[(-1.1, -1.1, 2.4, .1)]), 'n59_tower_1': dict(lampe=[(-1.2, .8, 0)])}
def bau(q):
    def g(k):
        k.ao = .9; k.aos = .6
        for a in q.get('licht', ()): leuchte(k, (a[0], 0, a[1]), *a[2:])
        for a in q.get('kuebel', ()): kuebel(k, (a[0], 0, a[1]), *a[2:])
        for a, b, h, n in q.get('schnur', ()): tuchschnur(k, a, b, h, n)
        for x, z, h, r in q.get('schlot', ()): schlot(k, (x, 0, z), h, r)
        for x, z, ry, s in q.get('kessel', ()): kessel59(k, (x, 0, z), ry, s)
        for x, z, ry in q.get('lampe', ()): lampe(k, (x, 0, z), ry)
    return g
ALL = {**{'l4_' + n: bau(q) for n, q in L4.items()}, **{'l5_' + n: bau(q) for n, q in L5.items()}}
