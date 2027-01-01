# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 58 Angelsachsen (Gruppe l58): Hornlaternen auf Eichenpfosten nach König Alfreds Kerzenlaterne, Schnüre mit kleinen Rundschilden und Wimpeln, Flechtkörbe mit Heide ·
# Schlote auf Bruchsteinfuß mit hellen Eckquadern und Flechtband, kupferne Met-Braukessel im Eichengestell mit Schwungrad, Bogenlampen am geschmiedeten Haken. Jedes Teil steht frei an einem festen Platz, nichts sitzt auf Dächern oder in Wänden.
from annex import *
import angelsachsen as P
from angelsachsen import EI, EI2, EI3, EID, STE, STE2, STE3, LIS, GRA, GRA2, GO, GO2, CR, GRU, DU, EIS, bx, fl, two_, drache, flechtband
from nations import lat, mt
from schlank import stange, schlauch
KUP, KUP2, ZI, ZI2, SMI, SMI2 = 0xc07a46, 0x99592f, 0xa85a42, 0x8e4836, 0x4a4f55, 0x363a40
def leuchte(k, p, s=1.):
    """Hornlaterne: Eichenpfosten auf Feldstein mit Tuchband und Goldreif, oben Kasten aus Horn unter Strohkappe"""
    with k.at(p, 0, s):
        lat(k, [(.15, 0), (.12, .07)], STE, 7, cap=STE3); lat(k, [(.06, .06), (.05, .6)], EI2, 6, cap=False); lat(k, [(.068, .3), (.066, .44)], T, 6, cap=False); [lat(k, [(.072, y), (.071, y + .025)], GO, 6, cap=False) for y in (.275, .44)]
        [k.beam(EI, (a * .045, .46, b * .045), (a * .085, .61, b * .085), .022, .022, 0) for a, b in ((1, 1), (-1, 1), (1, -1), (-1, -1))]; bx(k, EID, (0, .6, 0), (.21, .035, .21), ohne=()); bx(k, 0xffdf98, (0, .635, 0), (.13, .16, .13), m='g'); [bx(k, EI2, (a * .075, .635, b * .075), (.026, .16, .026), ohne=(0, 1)) for a in (1, -1) for b in (1, -1)]
        lat(k, [(.16, .785), (.09, .87), (0, .96)], [T, P.STR2], 4, ph=PI / 4, cap=False); lat(k, [(.16, .786), (.02, .787)], EID, 4, ph=PI / 4, cap=False); k.ball(GO2, (0, .96, 0), .026, 0)
def schildschnur(k, a, b, h=1.1, n=5):
    """Zwei Eichenpfosten mit Goldknauf, dazwischen ein Seil mit kleinen Rundschilden und Wimpeln"""
    (x0, z0), (x1, z1) = a, b; ry = -math.atan2(z1 - z0, x1 - x0); d = math.dist(a, b) / n * .3
    for x, z in (a, b): lat(k, [(.1, 0), (.08, .07)], STE, 6, (x, 0, z), cap=STE3); stange(k, EI2, (x, .05, z), (x, h, z), .032, 6); lat(k, [(.043, h * .5), (.041, h * .5 + .14)], T, 6, (x, 0, z), cap=False); k.cone(GO2, (x, h, z), .045, .1, 5)
    q = lambda t: (x0 + (x1 - x0) * t, h - .05 - .4 * t * (1 - t), z0 + (z1 - z0) * t); m = n + 1; k.tube(0xb79a68, [q(i / m) for i in range(m + 1)], .01, 3)
    for i in range(n):
        x, y, z = q((i + 1) / m)
        with k.at((x, y - .02, z), ry):
            if i % 2: [k.add([(0, -.1, e * .018)] + [(math.cos(j * TAU / 8) * .088, -.1 + math.sin(j * TAU / 8) * .088, e * .008) for j in range(8)], [(0, 1 + j, 1 + (j + 1) % 8)[::e] for j in range(jj, jj + 2)], c, mt(c), jit=.02) for e in (1, -1) for jj, c in ((0, T), (2, CR), (4, T), (6, CR))]; [k.cone(GO2, (0, -.1, e * .012), .028, .03, 5, (e * PI / 2, 0, 0)) for e in (1, -1)]
            else: two_(k, T, [(-d, 0, 0), (-d, -.17, 0), (0, -.11, 0), (d, -.17, 0), (d, 0, 0)]); [fl(k, GO, [(-d, -.03, e * .004), (d, -.03, e * .004), (d, -.0, e * .004), (-d, 0, e * .004)][::e]) for e in (1, -1)]
def kuebel(k, p, s=1.):
    """Flechtkorb mit Heide und Ginster"""
    with k.at(p, 0, s): lat(k, [(.11, 0), (.15, .1), (.145, .2)], [0xb98d55, 0xa87a45], 8, cap=0x5a4030); lat(k, [(.153, .185), (.157, .22)], T, 8, cap=False); k.blob(GRU, (0, .29, 0), (.13, .11, .13), 0, .1); [k.cone((0xb06ac0, GO2)[i % 2], (math.sin(i * 1.26) * .085, .32, math.cos(i * 1.26) * .085), .036, .13, 5) for i in range(5)]
def schlot(k, p, h, r=.15):
    """Schlot: Bruchsteinfuß mit hellen Eckquadern und Feuertür, achteckiger Ziegelschaft, Tuchfarbe zwischen Goldreifen, Zackenkranz"""
    with k.at(p):
        f = h * .24; W = r * 2.7; bx(k, STE2, (0, 0, 0), (W * 1.12, .07, W * 1.12)); bx(k, STE, (0, .07, 0), (W, f, W)); [bx(k, LIS, (a * W * .43, .07 + f * (i / 3), b * W * .43), (W * (.2 if i % 2 else .3), f / 3, W * (.3 if i % 2 else .2)), ohne=(0, 1)) for i in range(3) for a in (1, -1) for b in (1, -1)]; bx(k, LIS, (0, .07 + f, 0), (W * 1.1, .05, W * 1.1)); y0 = .12 + f; R = lambda y: r * (1.08 - .36 * (y - y0) / (h - y0))
        ya, yb = y0 + (h - y0) * .5, y0 + (h - y0) * .68; lat(k, [(R(y0) * 1.12, y0), (R(ya), ya), (R(ya) + .014, ya), (R(yb) + .014, yb), (R(yb), yb), (R(h), h)], [ZI, T, T, T, ZI2], 8, ph=PI / 8, cap=False); [lat(k, [(R(y) + .024, y - .02), (R(y) + .022, y + .02)], GO, 8, ph=PI / 8, cap=False) for y in (ya, yb)]
        w = R(h); lat(k, [(w, h - .08), (w * 1.4, h), (w * 1.4, h + .05), (w * .9, h + .05), (w * .9, h - .03)], [ZI2, LIS, LIS, DU], 8, ph=PI / 8, cap=DU); [bx(k, STE3, (math.sin(i * TAU / 4 + PI / 4) * w * 1.15, h + .05, math.cos(i * TAU / 4 + PI / 4) * w * 1.15), (w * .42, .06, w * .42)) for i in range(4)]
        bx(k, SMI2, (0, .09, W / 2), (W * .46, f * .62, .05), ohne=(0,)); bx(k, EMBER, (0, .09 + f * .12, W / 2 + .02), (W * .28, f * .26, .05), m='g', ohne=(0,)); k.mark('smoke', (0, h + .14, 0))
def kessel(k, p, ry=0, s=1.):
    """Met-Braukessel: bauchiger Kupferkessel im Eichengestell über der Glut, Helm mit Schwanenhals in ein Fass, Schwungrad"""
    with k.at(p, ry, s):
        lat(k, [(.25, 0), (.25, .12), (.21, .14)], [STE2, STE3], 8, (0, 0, -.12), PI / 8, cap=STE2); bx(k, EMBER, (0, .03, .1), (.16, .07, .03), m='g'); lat(k, [(.12, .14), (.21, .24), (.215, .4), (.15, .5)], [KUP2, KUP, KUP], 9, (0, 0, -.12), cap=KUP2); lat(k, [(.222, .29), (.222, .37)], T, 9, (0, 0, -.12), cap=False); [lat(k, [(.226, y), (.226, y + .022)], GO, 9, (0, 0, -.12), cap=False) for y in (.27, .37)]
        lat(k, [(.13, .5), (.1, .6), (.04, .66)], [GO, KUP], 8, (0, 0, -.12), cap=KUP2); k.tube(KUP, [(0, .64, -.12), (0, .76, -.08), (0, .74, .1), (0, .5, .26), (0, .3, .28)], [.04, .036, .032, .026, .024], 5); lat(k, [(.09, 0), (.115, .11), (.115, .16), (.09, .27)], [EI, T, EI], 8, (0, 0, .28), cap=EI3)
        [k.beam(EI2, (e * .27, 0, z), (e * .27, .52, z), .04, .04, 0) for e in (1, -1) for z in (-.32, .06)]; [k.beam(EI, (e * .27, .5, -.38), (e * .27, .5, .12), .045, .045, 0) for e in (1, -1)]
        O = [(.33, .5 + math.cos(i / 8 * TAU) * .17, -.12 + math.sin(i / 8 * TAU) * .17) for i in range(8)]; [k.beam(SMI, O[i], O[(i + 1) % 8], .035, .035, 0) for i in range(8)]; [k.beam(GO, O[i], O[i + 4], .02, .02, 0) for i in (0, 2)]; k.rod(SMI2, (.2, .5, -.12), (.35, .5, -.12), .018, 5)
def lampe(k, p, ry=0, h=1.3):
    """Bogenlampe: Eichenmast in Steinfuß, geschmiedeter Haken, Glaskugel unter Kupferhut in Spielerfarbe"""
    with k.at(p, ry):
        lat(k, [(.13, 0), (.1, .12)], STE, 7, cap=STE3); lat(k, [(.045, .1), (.036, h * .78)], EI2, 6, cap=EI3); lat(k, [(.052, h * .36), (.05, h * .36 + .17)], T, 6, cap=False); [lat(k, [(.056, y), (.056, y + .025)], GO, 6, cap=False) for y in (h * .36 - .025, h * .36 + .17)]; lat(k, [(.05, h * .7), (.048, h * .75)], SMI2, 6, cap=False)
        k.tube(SMI2, [(0, h * .76, 0), (.02, h * .95, 0), (.12, h + .04, 0), (.24, h + .02, 0), (.28, h - .09, 0)], [.024, .022, .02, .018, .014], 5); k.tube(SMI, [(.03, h * .74, 0), (.13, h * .84, 0), (.13, h * .97, 0)], .012, 4); lat(k, [(.1, h - .16), (.035, h - .08)], T, 7, (.28, 0, 0), cap=SMI2); lat(k, [(.1, h - .161), (.02, h - .162)], SMI2, 7, (.28, 0, 0), cap=False); k.ball(0xfff0c0, (.28, h - .2, 0), .055, 1, m='g')
# Plätze: licht = Hornlaternen (x, z[, Größe]) · kuebel = Heidekörbe (x, z[, Größe]) · schnur = (a, b, Höhe, Anzahl) · schlot = (x, z, Höhe, r) · kessel = (x, z, Drehung, Größe) · bogen = (x, z, Drehung)
def paar(x, z, s=1.): return [(x, z, s), (-x, z, s)]
L4 = {
    'hall_2_58': dict(licht=paar(.62, 1.6) + paar(.55, 2.35), schnur=[((-.66, 2.8), (.66, 2.8), 1.25, 5)], kuebel=paar(.35, 2.6)),
    'fhome_58_0': dict(licht=[(.5, 1.15, .8)], kuebel=[(-.6, 1.1)]), 'fhome_58_0_b': dict(licht=[(.45, 1.15, .8)], kuebel=[(-.95, .95)]), 'fhome_58_0_c': dict(licht=[(.5, 1.15, .8)], kuebel=[(-.6, 1.1)]),
    'fhome_58_1': dict(licht=[(.5, 1.35, .8)], kuebel=[(-.6, 1.2)]), 'fhome_58_1_b': dict(licht=[(.5, 1.2, .8)], kuebel=[(-.6, 1.2)]), 'fhome_58_1_c': dict(licht=[(.45, 1.2, .8)], kuebel=[(-.8, 1.2)]),
    'fhome_58_2': dict(licht=[(.5, 1.3, .8)], kuebel=[(-.5, 1.2)]), 'fhome_58_2_b': dict(licht=[(.5, 1.25, .8)], kuebel=[(-.4, 1.3)]), 'fhome_58_2_c': dict(licht=[(.5, 1.3, .8)], kuebel=[(-.6, 1.2)]),
    'n58_barracks_1': dict(licht=[(.6, 1.9), (-.65, 1.85)]), 'n58_market_1': dict(licht=paar(.65, 1.7), schnur=[((-.6, 2.1), (.6, 2.1), 1.2, 3)]), 'n58_range_1': dict(licht=[(.7, 1.9), (-.35, 1.8)]), 'n58_stable_1': dict(licht=paar(.7, 1.75)), 'n58_temple_1': dict(licht=paar(.7, 1.85), kuebel=[(.4, 2.0), (-.4, 1.95)]),
    'n58_know_0': dict(licht=paar(.5, 1.25, .85)), 'n58_castle_0': dict(licht=paar(.95, 2.85)), 'n58_siege_0': dict(licht=paar(.7, 1.9)), 'n58_arms_0': dict(licht=[(.4, 1.25, .85)]), 'n58_tower_0': dict(licht=paar(.5, 1.2, .85)), 'n58_tower_1': dict(licht=paar(.5, 1.2, .85))}
L5 = {
    'hall_2_58': dict(schlot=[(2.7, -1.6, 4.0, .15)], kessel=[(-2.65, -1.3, 0, 1.)], bogen=[(-1.7, 2.6, 0), (1.7, 2.6, PI)]),
    'fhome_58_0': dict(schlot=[(1.3, -.45, 2.1, .09)], kessel=[(-1.0, 1.0, .3, .6)]), 'fhome_58_0_b': dict(schlot=[(1.32, -.4, 2.1, .09)], bogen=[(1.15, .95, PI)]), 'fhome_58_0_c': dict(schlot=[(1.32, -.25, 2.1, .09)], bogen=[(-.35, 1.0, 0)]),
    'fhome_58_1': dict(schlot=[(-.55, .6, 2.4, .09)], bogen=[(.85, 1.35, PI)]), 'fhome_58_1_b': dict(schlot=[(.6, -1.3, 2.4, .09)], kessel=[(-1.0, 1.05, .3, .6)]), 'fhome_58_1_c': dict(schlot=[(.42, .81, 2.4, .09)], bogen=[(-1.2, .9, 0)]),
    'fhome_58_2': dict(schlot=[(1.3, .5, 2.7, .09)], kessel=[(1.15, .9, -.3, .6)]), 'fhome_58_2_b': dict(kessel=[(-.95, .85, .3, .5)], bogen=[(1.3, .9, PI)]), 'fhome_58_2_c': dict(schlot=[(1.32, .42, 2.7, .09)], bogen=[(-1.2, 1.1, 0)]),
    'n58_barracks_1': dict(schlot=[(-.66, .14, 3.1, .12)], bogen=[(-1.85, 1.3, 0)]), 'n58_market_1': dict(schlot=[(-2.1, 1.2, 3.0, .1)], bogen=[(1.95, 1.3, PI)]), 'n58_range_1': dict(schlot=[(1.95, -.8, 3.0, .13)], kessel=[(1.7, -.2, 0, .75)], bogen=[(-1.75, 1.4, 0)]),
    'n58_stable_1': dict(schlot=[(-.66, .2, 3.0, .12)], kessel=[(.8, .35, 0, .75)], bogen=[(1.8, 1.4, PI)]), 'n58_temple_1': dict(schlot=[(-1.7, -1.7, 3.2, .12)], bogen=[(-2.05, 1.5, 0), (1.45, 1.9, PI)]), 'n58_know_0': dict(schlot=[(-1.3, .6, 2.5, .09)], bogen=[(1.3, .9, PI)]),
    'n58_castle_0': dict(schlot=[(1.54, .3, 3.4, .12)], bogen=[(-1.7, 2.85, 0), (1.65, 2.85, PI)]), 'n58_siege_0': dict(schlot=[(1.95, -.3, 3.0, .13)], kessel=[(-1.15, .0, 0, .75)], bogen=[(1.9, 1.3, PI)]), 'n58_arms_0': dict(schlot=[(1.3, .7, 2.4, .09)], bogen=[(-1.3, .9, 0)]),
    'n58_tower_0': dict(bogen=[(-1.25, .7, 0), (1.25, -.5, PI)]), 'n58_tower_1': dict(bogen=[(-1.25, .7, 0), (1.25, -.5, PI)])}
def bau(q):
    def g(k):
        k.ao = .9; k.aos = .6
        for a in q.get('licht', ()): leuchte(k, (a[0], 0, a[1]), *a[2:])
        for a in q.get('kuebel', ()): kuebel(k, (a[0], 0, a[1]), *a[2:])
        for a, b, h, n in q.get('schnur', ()): schildschnur(k, a, b, h, n)
        for x, z, h, r in q.get('schlot', ()): schlot(k, (x, 0, z), h, r)
        for x, z, ry, s in q.get('kessel', ()): kessel(k, (x, 0, z), ry, s)
        for x, z, ry in q.get('bogen', ()): lampe(k, (x, 0, z), ry)
    return g
ALL = {**{'l4_' + n: bau(q) for n, q in L4.items()}, **{'l5_' + n: bau(q) for n, q in L5.items()}}
