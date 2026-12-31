# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 67 Polynesier (Gruppe l67): Bambuslaternen unter kleinen Blattdächern, Blumenkübel aus Lavastein, Schnüre mit Tapabahnen und Blüten ·
# runde Schlote aus Lavastein mit Korallenringen, Kupferkessel einer Kokosölpresse mit Schwungrad, Lampen mit zwei gebogenen Armen wie die Spieren eines Krebsscherensegels. Jedes Teil steht frei an einem festen Platz.
from annex import *
import polynesier as P
from polynesier import PB, PB3, PBD, LA, LA2, LA3, LA4, KO, KO2, KO3, HO, HO2, HO3, SI, SI2, SI3, TA, TA2, TA3, FA, FA2, BL, BL2, BL3, DU, bx, fl, two_
from nations import lat, mt
from schlank import stange, schlauch, perle
EI, EI2, KU, KU2 = 0x4d545c, 0x33383e, 0xb8743c, 0x8a5228
def leuchte(k, p, s=1.):
    """Bambuslaterne: Lavafuß, zwei Halme mit Band in Spielerfarbe, Licht in einer Muschelschale, Blattdach"""
    with k.at(p, 0, s):
        lat(k, [(.13, 0), (.1, .1)], LA2, 7, cap=LA3); stange(k, 0xc9b062, (0, .08, 0), (0, .5, 0), .034, 6); lat(k, [(.044, .24), (.044, .36)], T, 6, cap=False); [lat(k, [(.047, y), (.047, y + .03)], TA, 6, cap=False) for y in (.21, .36)]; lat(k, [(.03, .48), (.095, .54), (.1, .57)], KO3, 7, cap=HO2); k.ball(0xffc65a, (0, .63, 0), (.062, .075, .062), 0, m='g'); [stange(k, HO2, (math.sin(a) * .085, .56, math.cos(a) * .085), (math.sin(a) * .085, .74, math.cos(a) * .085), .012, 3) for a in (.6, 2.7, 4.8)]
        lat(k, [(.19, .7), (.1, .83), (0, .97)], [PB, T], 7, cap=False); fl(k, PBD, [(math.sin(-i / 7 * TAU) * .185, .705, math.cos(-i / 7 * TAU) * .185) for i in range(7)])
def kuebel(k, p, s=1.):
    """Blumenkübel aus Lavastein: Hibiskus und hohe Blätter"""
    with k.at(p, 0, s):
        lat(k, [(.15, 0), (.17, .13), (.15, .2)], [LA2, LA3], 8, cap=0x5a4030); lat(k, [(.163, .05), (.1715, .11)], T, 8, cap=False); k.blob(FA, (0, .27, 0), (.13, .11, .13), 0, .1); [perle(k, c, (math.sin(a) * .12, y, math.cos(a) * .12), .032) for a, y, c in ((.2, .3, BL), (1.6, .27, BL2), (2.9, .32, BL), (4.2, .27, BL3), (5.3, .34, BL))]
        for i in range(5): a = i / 5 * TAU + .3; x, z = math.sin(a), math.cos(a); two_(k, (FA2, P.BAN)[i % 2], [(x * .03, .3, z * .03), (x * .12 - z * .05, .52, z * .12 + x * .05), (x * .24, .6, z * .24), (x * .12 + z * .05, .5, z * .12 - x * .05)])
def schnur(k, a, b, h=1.1, n=5):
    """Zwei Bambuspfosten, dazwischen eine Blütenschnur mit Tapabahnen"""
    (x0, z0), (x1, z1) = a, b; q = lambda t: (x0 + (x1 - x0) * t, h - .02 - .3 * t * (1 - t), z0 + (z1 - z0) * t); m = 2 * n; L = math.dist(a, b); ry = -math.atan2(z1 - z0, x1 - x0)
    for x, z in (a, b): lat(k, [(.1, 0), (.08, .09)], LA2, 6, (x, 0, z), cap=LA3); stange(k, 0xc9b062, (x, .05, z), (x, h + .08, z), .028, 5, ende=True); perle(k, KO3, (x, h + .1, z), .045)
    for i in range(m): k.rod(FA, q(i / m), q((i + 1) / m), .014, 3); i and perle(k, (BL, BL2, BL3)[i % 3], q(i / m), .032)
    for i in range(n):
        w = L / n * .56; x, y, z = q((i + .5) / n)
        with k.at((x, y - .01, z), ry): two_(k, (T, SI3)[i % 2], [(-w / 2, -.2, 0), (w / 2, -.2, 0), (w / 2, 0, 0), (-w / 2, 0, 0)]); two_(k, TA if i % 2 == 0 else T, [(-w / 2, -.2, 0), (0, -.29, 0), (w / 2, -.2, 0)])
def schlot(k, p, h, r=.13):
    """Runder Schlot aus Lavastein: Fuß mit Feuerloch, Korallenringe, Band in Spielerfarbe mit Dreiecken, helle Krone"""
    with k.at(p):
        f = h * .18; n = 9; q = lambda y: r * (1.12 - .34 * (y - f) / (h - f)); lat(k, [(r * 1.65, 0), (r * 1.6, f * .55), (r * 1.25, f)], [LA, LA2], n, cap=LA3); Y = [f, h * .28, h * .5, h * .68, h * .9]
        for i, c in enumerate((LA2, LA, T, LA2)): lat(k, [(q(Y[i]) + (.012 if c is T else 0), Y[i]), (q(Y[i + 1]) + (.012 if c is T else 0), Y[i + 1])], c, n, cap=False)
        [lat(k, [(q(y) + .016, y - .02), (q(y) + .016, y + .02)], c, n, cap=False) for y, c in ((h * .28, KO2), (h * .5, KO), (h * .68, KO))]; R = q(h) + .04; lat(k, [(q(h * .9), h * .9), (R, h * .94), (R, h), (R * .62, h), (R * .62, h - .03)], [KO2, KO, KO3, DU], n, cap=DU)
        for i in range(n): a = (i + .5) / n * TAU; w = q(h * .6) * .26; x, z = math.sin(a), math.cos(a); o = q(h * .55) * math.cos(PI / n) + .018; fl(k, TA, [(x * o - z * w, h * .54, z * o + x * w), (x * o + z * w, h * .54, z * o - x * w), (x * (o - .004), h * .63, z * (o - .004))])
        z = r * 1.62; bx(k, EI2, (0, 0, z - .06), (r * 1.5, f * .72, .1)); fl(k, EMBER, [(-r * .5, .04, z - .008), (r * .5, .04, z - .008), (r * .5, f * .55, z - .008), (-r * .5, f * .55, z - .008)], 'g'); k.mark('smoke', (0, h + .06, 0))
def rad(k, p, r, w=.05, c=T): x, y, z = p; lat(k, [(r * .8, -w / 2), (r, -w / 2), (r, w / 2), (r * .8, w / 2), (r * .8, -w / 2)], [EI2, EI, EI2, EI2], 9, p, rz=-PI / 2, cap=False); [k.beam(c, (x, y - math.cos(a) * r * .9, z - math.sin(a) * r * .9), (x, y + math.cos(a) * r * .9, z + math.sin(a) * r * .9), w * .7, w * .7, 0, m=mt(c)) for a in (0, PI / 3, -PI / 3)]
def kessel67(k, p, ry=0, s=1.):
    """Kokosölpresse: stehender Kupferkessel auf Lavasockel, Bänder in Spielerfarbe, Schwungrad, Ablauf in eine Schale"""
    with k.at(p, ry, s):
        lat(k, [(.27, 0), (.25, .13)], LA2, 9, cap=LA3); bx(k, EMBER, (0, .03, .19), (.13, .08, .05), m='g'); lat(k, [(.18, .13), (.21, .2), (.21, .3), (.217, .3), (.217, .42), (.21, .42), (.2, .52), (.1, .62), (.05, .64)], [KU2, KU, T, T, T, KU, KU, KU2], 10, cap=KU2); [lat(k, [(.219, y), (.219, y + .025)], EI2, 10, cap=False) for y in (.27, .425)]
        schlauch(k, KU2, [(0, .62, 0), (0, .76, 0), (.06, .82, 0), (.15, .8, 0), (.2, .72, 0)], [.03, .03, .028, .026, .024], 6, ende=True); rad(k, (.3, .34, -.02), .18, .04); stange(k, EI2, (.18, .34, -.02), (.32, .34, -.02), .022, 5, ende=True); schlauch(k, KU, [(-.1, .22, .16), (-.12, .2, .28), (-.12, .14, .32)], [.022] * 3, 5, ende=True); lat(k, [(.05, 0), (.09, .07)], HO, 7, (-.12, 0, .33), cap=0xf2e6b0); k.mark('smoke', (.2, .76, 0))
def lampe(k, p, ry=0, h=1.25):
    """Eisenlampe mit zwei gebogenen Armen wie ein Krebsscherensegel, dazwischen eine Glocke in Spielerfarbe"""
    with k.at(p, ry): lat(k, [(.1, 0), (.075, .09), (.035, .14)], [LA2, EI], 7, cap=False); stange(k, EI2, (0, .1, 0), (0, h * .62, 0), .028, 5); lat(k, [(.036, 0), (.034, .16)], T, 6, (0, h * .36, 0), cap=False); [lat(k, [(.038, y), (.038, y + .02)], TA, 6, (0, h * .36, 0), cap=False) for y in (-.02, .16)]; schlauch(k, EI2, [(0, h * .6, 0), (-.05, h * .76, 0), (-.05, h * .95, 0), (0, h * 1.1, 0)], [.024, .022, .018, .01], 5, ende=True); schlauch(k, EI2, [(0, h * .6, 0), (.13, h * .74, 0), (.23, h * .9, 0), (.27, h * 1.05, 0)], [.024, .022, .018, .01], 5, ende=True); stange(k, EI2, (-.05, h * .95, 0), (.245, h * .95, 0), .011, 4); lat(k, [(.105, -.02), (.095, .02), (.03, .1)], T, 7, (.09, h * .95 - .11, 0), cap=False); k.ball(0xfff0c0, (.09, h * .95 - .14, 0), .07, 0, m='g')
# Plätze: licht = Laternen (x, z[, Größe]) · kuebel = Blumenkübel (x, z[, Größe]) · schnur = (a, b, Höhe, Anzahl) · schlot = (x, z, Höhe, r) · kessel = (x, z, Drehung, Größe) · lampe = (x, z, Drehung)
L4 = {
    'hall_2_67': dict(licht=[(1.1, 2.18, 1.15), (-1.1, 2.18, 1.15)], kuebel=[(.75, 1.2, 1.1), (-.75, 1.2, 1.1)]),
    'fhome_67_0': dict(licht=[(-.35, 1.25, .85)], kuebel=[(-1.2, .95, .9)]), 'fhome_67_0_b': dict(licht=[(.5, 1.25, .85)], kuebel=[(-1.2, .95, .9)]), 'fhome_67_0_c': dict(licht=[(.1, 1.26, .85)], kuebel=[(-.75, 1.2, .9)]),
    'fhome_67_1': dict(licht=[(-.45, 1.25, .85)], kuebel=[(1.2, .98, .9)]), 'fhome_67_1_b': dict(licht=[(.4, 1.28, .85)], kuebel=[(-.95, 1.15, .9)]), 'fhome_67_1_c': dict(licht=[(-.7, 1.2, .85)], kuebel=[(1.2, 1.1, .9)]),
    'fhome_67_2': dict(licht=[(-.25, 1.15, .8)], kuebel=[(.7, .95, .8)]), 'fhome_67_2_b': dict(licht=[(-.45, 1.25, .85)], kuebel=[(1.2, 1.2, .9)]), 'fhome_67_2_c': dict(licht=[(-.4, 1.2, .85)], kuebel=[(.25, .85, .7)]),
    'n67_barracks_1': dict(licht=[(.74, 1.7), (-.74, 1.7)]), 'n67_market_1': dict(licht=[(.78, 2.06), (-.78, 2.06)], schnur=[((-.75, -.4), (.9, -.4), 1.25, 5)]), 'n67_range_1': dict(licht=[(1.2, 1.9), (0, 1.9)]),
    'n67_stable_1': dict(licht=[(.45, 1.9), (-.6, 1.9)]), 'n67_temple_1': dict(licht=[(-.9, 2.0)], kuebel=[(1.0, 1.95)]), 'n67_know_0': dict(licht=[(.06, 1.26, .85)], kuebel=[(1.2, 1.1, .9)]),
    'n67_castle_0': dict(licht=[(1.1, 2.87, 1.0), (-1.1, 2.87, 1.0)]), 'n67_siege_0': dict(licht=[(.78, 1.95), (-.6, 1.95)]), 'n67_arms_0': dict(licht=[(.5, 1.26, .85)]), 'n67_tower_0': dict(licht=[(.4, 1.26, .85), (-.4, 1.26, .85)]), 'n67_tower_1': dict(licht=[(.9, 1.2, .8), (-.6, 1.2, .8)])}
L5 = {
    'hall_2_67': dict(schlot=[(-2.7, .3, 3.9, .13)], kessel=[(2.0, 1.5, -.6, .95)], lampe=[(1.4, 1.75, PI), (-1.4, 1.75, 0)]),
    'fhome_67_0': dict(schlot=[(-1.22, -.86, 2.1, .09)], lampe=[(1.2, .3, PI)]), 'fhome_67_0_b': dict(schlot=[(-1.22, -.74, 2.1, .09)], lampe=[(1.1, 1.2, PI)]), 'fhome_67_0_c': dict(schlot=[(.2, .15, 2.1, .08)], lampe=[(-.35, 1.2, 0)]),
    'fhome_67_1': dict(schlot=[(1.22, -.58, 2.4, .09)], lampe=[(.7, 1.3, PI)]), 'fhome_67_1_b': dict(schlot=[(1.1, -.9, 2.3, .09)], lampe=[(1.25, .95, PI)]), 'fhome_67_1_c': dict(schlot=[(-.98, -.78, 2.4, .09)], lampe=[(.6, 1.25, PI)]),
    'fhome_67_2': dict(schlot=[(-.82, .82, 2.6, .08)], lampe=[(.95, 1.02, PI)]), 'fhome_67_2_b': dict(schlot=[(-1.26, -.5, 2.6, .09)], lampe=[(.6, 1.3, PI)]), 'fhome_67_2_c': dict(schlot=[(-1.26, .66, 2.4, .08)], lampe=[(.0, 1.25, 0)]),
    'n67_barracks_1': dict(schlot=[(.89, .05, 3.1, .11)], lampe=[(.3, 1.75, PI)]), 'n67_market_1': dict(schlot=[(-1.98, -.62, 3.0, .11)], lampe=[(0, 2.0, 0)]), 'n67_range_1': dict(schlot=[(1.95, -.95, 3.0, .11)], kessel=[(.6, -.75, 0, .75)]),
    'n67_stable_1': dict(schlot=[(.42, -.1, 3.0, .11)], lampe=[(.0, 1.9, 0)]), 'n67_temple_1': dict(schlot=[(-1.98, .1, 3.0, .11)], lampe=[(-1.2, 1.3, 0)]), 'n67_know_0': dict(schlot=[(1.15, -.15, 2.5, .08)], lampe=[(-.35, 1.2, 0)]),
    'n67_castle_0': dict(schlot=[(-1.98, -1.7, 3.6, .12), (1.98, -1.7, 3.6, .12)], lampe=[(.6, 2.1, PI), (-.6, 2.1, 0)]), 'n67_siege_0': dict(schlot=[(.2, -.45, 3.0, .11)], lampe=[(0, 1.9, 0)]), 'n67_arms_0': dict(schlot=[(.45, -1.22, 2.3, .09)], kessel=[(.95, .75, 0, .6)]),
    'n67_tower_0': dict(schlot=[(-.95, -1.2, 2.6, .09)]), 'n67_tower_1': dict(lampe=[(-1.2, .6, 0)])}
def bau(q):
    def g(k):
        k.ao = .9; k.aos = .6
        for a in q.get('licht', ()): leuchte(k, (a[0], 0, a[1]), *a[2:])
        for a in q.get('kuebel', ()): kuebel(k, (a[0], 0, a[1]), *a[2:])
        for a, b, h, n in q.get('schnur', ()): schnur(k, a, b, h, n)
        for x, z, h, r in q.get('schlot', ()): schlot(k, (x, 0, z), h, r)
        for x, z, ry, s in q.get('kessel', ()): kessel67(k, (x, 0, z), ry, s)
        for x, z, ry in q.get('lampe', ()): lampe(k, (x, 0, z), ry)
    return g
ALL = {**{'l4_' + n: bau(q) for n, q in L4.items()}, **{'l5_' + n: bau(q) for n, q in L5.items()}}
