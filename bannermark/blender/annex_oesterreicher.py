# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 61 Österreicher (Gruppe l61): zweiarmige Kandelaber mit Kugellampen und Krone, Zitronenbäumchen in weißen Kübeln, Tannengirlanden zwischen Obelisken ·
# achteckige Schlote aus gelbem Klinker, stehende Dampfmaschine mit Schwungrad, Würfeluhr auf grünem Mast, Stadtbahnlampe mit goldener Sonnenblume. Jedes Teil steht frei an einem festen Platz, nichts sitzt auf Dächern oder in Wänden.
from annex import *
import oesterreicher as P
from oesterreicher import WEI, WEI2, SOK, SOK2, KG, KG2, KU, KU2, KU3, MES, ROS, bx, stumpf, two_, edelweiss, krone, disc, qd
from nations import lat, mt
EG, EG2, EI, EI2, KLI, KLI2, KLI3 = 0x3c6e55, 0x2d5642, 0x4a5058, 0x34393f, 0xe0b468, 0xc99a50, 0xedc985     # Eisengrün, Gusseisen, gelber Klinker
def leuchte(k, p, s=1.):
    """Kandelaber: grüner Gussmast auf Sandstein, zwei geschwungene Arme mit Kugellampen, Mitte Krone, Band in Spielerfarbe"""
    with k.at(p, 0, s):
        bx(k, SOK, (0, 0, 0), (.22, .07, .22)); lat(k, [(.085, .07), (.07, .2), (.034, .26), (.03, .62)], [EG2, EG, EG], 7, cap=False); lat(k, [(.045, .38), (.045, .5)], T, 7, cap=False); lat(k, [(.05, .6), (.05, .65), (.02, .72), (.018, .92)], [MES, EG, EG], 7, cap=False); krone(k, (0, .96, .012), .06); krone(k, (0, .96, -.012), .06, PI)
        for e in (1, -1): k.tube(EG, [(0, .62, 0), (e * .1, .6, 0), (e * .19, .66, 0), (e * .19, .73, 0)], [.018, .017, .015, .015], 4); lat(k, [(.03, .72), (.045, .75)], MES, 6, (e * .19, 0, 0), cap=False); k.ball(0xffeec0, (e * .19, .81, 0), .07, 1, m='g')
def kuebel(k, p, s=1.):
    """Zitronenbäumchen im weißen Holzkübel, Füllungen in Spielerfarbe"""
    with k.at(p, 0, s):
        bx(k, WEI, (0, .02, 0), (.24, .2, .24)); [bx(k, WEI2, (a * .12, 0, b * .12), (.035, .25, .035)) for a in (1, -1) for b in (1, -1)]
        for a in range(4):
            with k.at((0, 0, 0), a * PI / 2): qd(k, T, (0, .055, .122), (.15, .13))
        k.rod(0x7a5536, (0, .2, 0), (0, .45, 0), .018, 5); k.blob(0x3f7f45, (0, .56, 0), (.15, .15, .15), 1, .06); [k.ball(0xf5cf3a, (math.sin(i * 2.4) * .14, .5 + .035 * i, math.cos(i * 2.4) * .14), .028, 0) for i in range(5)]
def girlande(k, a, b, h=1.1, n=5):
    """Tannengirlande mit Schleifen und Tuchbahnen zwischen zwei weißen Obelisken"""
    (x0, z0), (x1, z1) = a, b
    for x, z in (a, b): bx(k, SOK, (x, 0, z), (.18, .08, .18)); stumpf(k, WEI, (x, .08, z), .13, .13, .07, .07, h - .08); lat(k, [(.075, h * .42), (.07, h * .5)], T, 8, (x, 0, z), cap=False); stumpf(k, WEI2, (x, h, z), .07, .07, .01, .01, .08); k.ball(MES, (x, h + .1, z), .042, 0)
    q = lambda t: (x0 + (x1 - x0) * t, h - .06 - .5 * t * (1 - t), z0 + (z1 - z0) * t); m = 2 * n; k.tube(0x3f7f45, [q(i / m) for i in range(m + 1)], .032, 5); L = math.dist(a, b); ry = -math.atan2(z1 - z0, x1 - x0); d = L / n * .3
    for i in range(n):
        with k.at(q((i + .5) / n), ry): c = T if i % 2 == 0 else WEI; two_(k, [(-d, -.02, 0), (-d * .86, -.24, 0), (0, -.17, 0), (d * .86, -.24, 0), (d, -.02, 0)], c); [edelweiss(k, (0, -.085, e * .006), .055, 0 if e > 0 else PI, 6) for e in (1, -1) if c == T]
def schlot(k, p, h, r=.15):
    """Achteckiger Schlot aus gelbem Klinker: weißer Sockel mit Feuertür, Bänder, Kranz mit Kupferrand"""
    with k.at(p):
        f = h * .22; bx(k, SOK2, (0, 0, 0), (r * 3.1, .07, r * 3.1)); bx(k, KG, (0, .07, 0), (r * 2.7, f - .07, r * 2.7)); bx(k, WEI, (0, f, 0), (r * 3., .05, r * 3.), ohne=()); w = lambda y: r * (1.16 - .4 * (y - f) / (h - f)); Y = [f + .05, h * .42, h * .42, h * .5, h * .5, h * .78, h * .78, h * .81, h * .81, h]; O = [0, 0, .014, .014, 0, 0, .012, .012, 0, 0]
        lat(k, [(w(y) + o, y) for y, o in zip(Y, O)], [KLI, T, T, T, KLI2, WEI, WEI, WEI, KLI], 8, ph=PI / 8, cap=False); lat(k, [(w(h), h - .1), (r * 1.08, h - .03), (r * 1.08, h + .05), (r * .72, h + .05), (r * .72, h - .02)], [KLI2, KU, KU2, 0x2a211c], 8, ph=PI / 8, cap=0x2a211c); bx(k, EI2, (0, .1, r * 1.35), (r * 1.05, f * .55, .04), ohne=(0,)); bx(k, EMBER, (0, .13, r * 1.35 + .02), (r * .6, f * .24, .04), m='g', ohne=(0,)); k.mark('smoke', (0, h + .12, 0))
def dampf(k, p, ry=0, s=1.):
    """Stehende Dampfmaschine: Kessel mit Messinghaube, Zylinder, Schwungrad in Spielerfarbe auf Steinplatte"""
    with k.at(p, ry, s):
        bx(k, SOK2, (0, 0, 0), (.86, .08, .5)); lat(k, [(.17, .08), (.17, .16), (.155, .18), (.155, .6), (.165, .6), (.165, .66), (.14, .72), (.05, .8)], [EI2, EI2, EG, EG, MES, MES, MES], 10, (-.22, 0, 0), cap=False); lat(k, [(.05, .78), (.045, 1.05), (.07, 1.08), (.07, 1.13)], [EI2, EI2, MES], 7, (-.22, 0, 0), cap=0x2a211c); bx(k, EMBER, (-.22, .22, .152), (.12, .1, .02), m='g'); disc(k, WEI, (-.22, .5, .162), .035, 8)
        bx(k, EG, (.2, .08, -.02), (.12, .34, .14)); lat(k, [(.06, .42), (.06, .6), (.02, .62)], [MES, EI], 8, (.2, 0, -.02)); k.rod(STL, (.2, .6, -.02), (.2, .74, -.02), .016, 4); k.tube(MES, [(-.1, .62, 0), (.02, .7, 0), (.12, .66, 0), (.2, .55, .0)], .016, 4); r = .23
        with k.at((.2, .34, .16)): k.tube(T, [(math.cos(i / 12 * TAU) * r, math.sin(i / 12 * TAU) * r, 0) for i in range(13)], .026, 5, m='t'); [k.beam(EI, (-math.cos(a) * r, -math.sin(a) * r, 0), (math.cos(a) * r, math.sin(a) * r, 0), .022, .018, 0) for a in (0, PI / 3, -PI / 3)]; k.rod(MES, (0, 0, -.12), (0, 0, .04), .028, 6)
def wuerfel(k, p, h=1.3):
    """Würfeluhr: grüner Mast, vier leuchtende Zifferblätter, Kupferhäubchen"""
    with k.at(p):
        lat(k, [(.1, 0), (.09, .12), (.04, .18), (.032, h)], [SOK2, EG2, EG], 7, cap=False); lat(k, [(.046, h * .5), (.046, h * .6)], T, 7, cap=False); bx(k, EG, (0, h, 0), (.28, .28, .28), ohne=()); stumpf(k, KU, (0, h + .28, 0), .33, .33, .05, .05, .1); k.ball(GOLD, (0, h + .4, 0), .03, 0)
        for a in range(4):
            with k.at((0, h + .14, 0), a * PI / 2): qd(k, WEI, (0, -.115, .143), (.23, .23)); disc(k, 0xfff4d0, (0, 0, .146), .1, 12, 'g'); k.beam(EI2, (0, 0, .15), (0, .075, .15), .014, .004, 0); k.beam(EI2, (0, 0, .15), (.05, -.02, .15), .016, .004, 0); [qd(k, EI2, (math.sin(b) * .085, math.cos(b) * .085 - .008, .149), (.012, .016)) for b in (0, PI / 2, PI, -PI / 2)]
def lampe(k, p, ry=0, h=1.35):
    """Stadtbahnlampe: schlanker grüner Mast, goldene Sonnenblume, hängende Glocke in Spielerfarbe"""
    with k.at(p, ry):
        bx(k, SOK, (0, 0, 0), (.2, .16, .2)); k.tube(EG, [(0, .14, 0), (0, h - .1, 0), (.04, h + .02, 0), (.15, h + .06, 0), (.27, h, 0)], [.032, .026, .022, .02, .018], 5); [bx(k, WEI, (0, y, 0), (.075, .025, .075), ohne=()) for y in (.3, .36, .42)]
        for e in (1, -1):
            with k.at((0, h * .72, e * .034), 0 if e > 0 else PI): [k.add([(math.sin(a - .3) * .05, math.cos(a - .3) * .05, 0), (math.sin(a) * .1, math.cos(a) * .1, 0), (math.sin(a + .3) * .05, math.cos(a + .3) * .05, 0), (0, 0, .004)], [(0, 3, 2, 1)], GOLD, jit=0) for a in [i / 8 * TAU for i in range(8)]]; disc(k, 0x8a5a24, (0, 0, .008), .036, 7)
        lat(k, [(.0, .03), (.09, 0), (.105, -.01), (.05, .09), (.02, .12)], [EG2, EG2, T, EG], 8, (.27, h - .13, 0), cap=False); k.ball(0xfff0c0, (.27, h - .14, 0), .055, 0, m='g')
# Plätze: licht = Kandelaber (x, z[, Größe]) · kuebel = Zitronenbäumchen (x, z[, Größe]) · schnur = (a, b, Höhe, Anzahl) · schlot = (x, z, Höhe, r) · dampf = (x, z, Drehung, Größe) · uhr = (x, z, Höhe) · bogen = (x, z, Drehung)
L4 = {
    'hall_2_61': dict(licht=[(.47, 2.0, 1.1), (-.67, 1.0, 1.1), (1.3, 2.74, 1.1), (-1.3, 2.74, 1.1)], kuebel=[(-1.34, -.3), (1.34, -.3)], schnur=[((-.7, 2.74), (.7, 2.74), 1.25, 5)]),
    'fhome_61_0': dict(licht=[(.66, 1.26, .8)], kuebel=[(-.34, .9)]), 'fhome_61_0_b': dict(licht=[(.5, 1.3, .8)], kuebel=[(-1.31, .84)]), 'fhome_61_0_c': dict(licht=[(-.1, 1.26, .8)], kuebel=[(-.6, .85)]),
    'fhome_61_1': dict(licht=[(.1, 1.2, .8)], kuebel=[(-.8, .9)]), 'fhome_61_1_b': dict(licht=[(.1, 1.3, .8)], kuebel=[(-.6, 1.05)]), 'fhome_61_1_c': dict(licht=[(.25, 1.2, .8)], kuebel=[(-.35, 0.0)]),
    'fhome_61_2': dict(licht=[(.1, 1.3, .8)], kuebel=[(.55, .7)]), 'fhome_61_2_b': dict(licht=[(-.7, 1.25, .8)], kuebel=[(.4, .8)]), 'fhome_61_2_c': dict(licht=[(.6, 1.3, .8)], kuebel=[(-.25, 1.3)]),
    'n61_barracks_1': dict(licht=[(.85, 2.02), (-.6, 2.02)], schnur=[((-.38, .5), (.38, .5), 1.05, 4)]), 'n61_market_1': dict(licht=[(.3, 1.95), (-.3, 1.95)], kuebel=[(-.55, .3)]), 'n61_range_1': dict(licht=[(.5, 2.0), (-.45, 2.0)], kuebel=[(-1.5, .95), (-.1, .55)]),
    'n61_stable_1': dict(licht=[(.78, 2.06), (-.78, 2.06)], kuebel=[(-1.3, .1)]), 'n61_temple_1': dict(licht=[(.9, 2.1), (-.9, 2.1)], schnur=[((-.62, 2.12), (.62, 2.12), 1.1, 4)]), 'n61_know_0': dict(licht=[(.5, 1.26, .85)], kuebel=[(-.55, .55), (.5, .5)]),
    'n61_castle_0': dict(licht=[(1.06, 2.82), (-1.06, 2.82)]), 'n61_siege_0': dict(licht=[(.6, 2.0), (-.6, 2.0)]), 'n61_arms_0': dict(licht=[(.38, 1.26, .85)], kuebel=[(-1.0, .85)]), 'n61_tower_0': dict(licht=[(.5, 1.26, .85), (-.5, 1.26, .85)]), 'n61_tower_1': dict(licht=[(.35, 1.28, .85), (-.35, 1.28, .85)], kuebel=[(1.1, .3)])}
L5 = {
    'hall_2_61': dict(schlot=[(-2.7, -1.95, 4.2, .15), (2.7, -1.95, 4.2, .15)], uhr=[(-1.25, 1.0, 1.4)], bogen=[(-2.78, 1.9, 0), (2.78, 1.9, PI)]),
    'fhome_61_0': dict(schlot=[(1.18, -.5, 2.0, .1)], bogen=[(1.3, .66, PI)]), 'fhome_61_0_b': dict(schlot=[(1.2, -.66, 2.1, .1)], dampf=[(-1.05, .35, .2, .5)]), 'fhome_61_0_c': dict(schlot=[(.62, .35, 2.0, .09)], bogen=[(1.26, .95, PI)]),
    'fhome_61_1': dict(schlot=[(1.22, .26, 2.6, .1)], uhr=[(-1.05, .75, 1.1)]), 'fhome_61_1_b': dict(schlot=[(1.24, -1.08, 2.6, .1)], bogen=[(1.15, .81, PI)]), 'fhome_61_1_c': dict(schlot=[(.4, .05, 2.3, .09)], bogen=[(-.35, 1.2, 0)]),
    'fhome_61_2': dict(schlot=[(1.29, -.95, 3.1, .1)], uhr=[(1.25, .55, 1.1)]), 'fhome_61_2_b': dict(schlot=[(1.22, -.86, 3.0, .1)], bogen=[(1.0, 1.25, PI)]), 'fhome_61_2_c': dict(schlot=[(1.24, .62, 2.8, .08)], uhr=[(.8, .9, 1.1)]),
    'n61_barracks_1': dict(schlot=[(-1.98, .3, 3.2, .13)], dampf=[(1.8, .5, -.4, .8)], uhr=[(-1.8, 1.75, 1.3)]), 'n61_market_1': dict(schlot=[(.4, -1.95, 3.0, .12)], uhr=[(-.8, .3, 1.35)], bogen=[(-2.02, 1.35, 0)]), 'n61_range_1': dict(schlot=[(.85, -1.05, 3.0, .13)], uhr=[(-2.0, 1.6, 1.3)]),
    'n61_stable_1': dict(schlot=[(2.03, .3, 3.0, .13)], uhr=[(-1.4, 1.7, 1.3)], bogen=[(.0, 2.05, 0)]), 'n61_temple_1': dict(schlot=[(-1.38, -1.94, 3.2, .12)], uhr=[(1.1, 1.15, 1.3)], bogen=[(1.95, .4, PI)]), 'n61_know_0': dict(schlot=[(1.2, .62, 2.6, .1)], uhr=[(-1.2, 1.0, 1.1)]),
    'n61_castle_0': dict(schlot=[(1.86, -2.74, 3.8, .12), (-1.86, -2.74, 3.8, .12)], bogen=[(2.86, 1.9, PI / 2), (-2.81, 1.85, PI / 2)]), 'n61_siege_0': dict(schlot=[(.13, -1.95, 3.2, .13)], dampf=[(1.7, -.2, -.6, .8)], uhr=[(-1.95, 1.5, 1.3)]), 'n61_arms_0': dict(schlot=[(1.18, -.82, 2.6, .1)], dampf=[(.95, .1, -.9, .5)]),
    'n61_tower_0': dict(dampf=[(-.95, -.4, 1.2, .5)], uhr=[(1.1, -.3, 1.1)]), 'n61_tower_1': dict(schlot=[(-1.15, .35, 2.6, .1)], bogen=[(1.3, .75, PI)])}
def bau(q):
    def g(k):
        k.ao = .9; k.aos = .6
        for a in q.get('licht', ()): leuchte(k, (a[0], 0, a[1]), *a[2:])
        for a in q.get('kuebel', ()): kuebel(k, (a[0], 0, a[1]), *a[2:])
        for a, b, h, n in q.get('schnur', ()): girlande(k, a, b, h, n)
        for x, z, h, r in q.get('schlot', ()): schlot(k, (x, 0, z), h, r)
        for x, z, ry, s in q.get('dampf', ()): dampf(k, (x, 0, z), ry, s)
        for x, z, h in q.get('uhr', ()): wuerfel(k, (x, 0, z), h)
        for x, z, ry in q.get('bogen', ()): lampe(k, (x, 0, z), ry)
    return g
ALL = {**{'l4_' + n: bau(q) for n, q in L4.items()}, **{'l5_' + n: bau(q) for n, q in L5.items()}}
