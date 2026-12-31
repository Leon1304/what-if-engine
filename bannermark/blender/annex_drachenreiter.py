# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 50 Drachenreiter (Gruppe l50): Glutlaternen unter Schwingendächern, Drachenstandbilder, Wimpelschnüre · Schlote aus Basalt mit Bronzeringen und Hornkranz,
# liegende Bronzekessel mit Drachenmaul, Bogenlampen an gebogenen Hörnern. Jedes Teil steht frei an einem festen Platz (PLATZ), nichts sitzt auf Dächern oder in Wänden.
from annex import *
import annex as AN
import drachenreiter as P
from drachenreiter import KOHLE, BEIN, BRO, BA, BA2, BA3, BA4, EID, EI2, DS, DS2, DU, bx, dkopf, schuppe50
from volk_drachenreiter import bh
from schlank import schlauch, stange
disc = P.disc
def laterne(k, p, s=1.):
    """Glutlaterne: Basaltsäule, Bronzekorb mit Glut, darüber vier Schuppen als Dach"""
    with k.at(p, 0, s):
        P.lat(k, [(.13, 0), (.13, .07), (.075, .1), (.062, .5), (.1, .54), (.1, .57)], [BA2, BA3, BA, BA3, BA3], 6, cap=BA3); P.lat(k, [(.06, .57), (.075, .66), (.05, .74)], [EMBER, 0xffb04a], 6, m='g')
        for i in range(4): a = i * PI / 2 + PI / 4; k.rod(BRO, (math.sin(a) * .085, .56, math.cos(a) * .085), (math.sin(a) * .085, .76, math.cos(a) * .085), .012, 4)
        P.kegel(k, (0, .76, 0), .1, .2, 4, 2, (0,), .06, True) if s > .9 else P.lat(k, [(.17, .75), (.06, .85), (0, .95)], [T, DS2], 4, m='t')
def schlot(k, p, h, r=.16):
    """Schlot aus Basalt, achteckig, mit Bronzeringen, Band in Spielerfarbe und Hornkranz"""
    with k.at(p):
        P.lat(k, [(r * 1.55, 0), (r * 1.5, h * .08), (r * 1.15, h * .1), (r * .82, h * .93)], [BA4, BA3, BA2], 8, cap=False, jit=.07); q = lambda y: r * (1.15 - .33 * (y - .1) / .83) + .012
        for y, b, c in ((.22, .018, BRO), (.52, .07, T), (.505, .016, BRO), (.59, .016, BRO), (.78, .018, BRO)): P.lat(k, [(q(y), h * y), (q(y + b), h * (y + b))], c, 8, cap=False)
        P.lat(k, [(r * .84, h * .91), (r * 1.2, h * .95), (r * 1.2, h * .98), (r * .8, h)], [BA3, BA4, BA2], 8, cap=0x17120f); [schlauch(k, [KOHLE, BEIN], [(math.sin(a) * r * 1.1, h * .95, math.cos(a) * r * 1.1), (math.sin(a) * r * 1.6, h * .95 + r * .7, math.cos(a) * r * 1.6), (math.sin(a) * r * 1.25, h * .95 + r * 1.9, math.cos(a) * r * 1.25)], [r * .26, r * .19, 0], 4) for a in [i * PI / 2 + PI / 4 for i in range(4)]]; k.mark('smoke', (0, h + .06, 0))
def kessel(k, p, ry=0, s=1.):
    """Liegender Bronzekessel auf Basaltsockeln, Feuerloch als Drachenmaul nach vorn, Dom, Manometer, eigenes Rohr"""
    with k.at(p, ry, s):
        [bx(k, BA2, (0, 0, z), (.36, .14, .1)) for z in (-.2, .2)]; P.lat(k, [(.1, -.34), (.17, -.3), (.18, .28), (.15, .33)], [BRO, BRO, tint(BRO, .85)], 10, (0, .27, 0), rx=PI / 2, cap=0x2a2422); [P.lat(k, [(.187, z), (.187, z + .035)], KOHLE, 10, (0, .27, 0), rx=PI / 2, cap=False) for z in (-.22, .0, .2)]
        k.add([(-.08, .2, .335), (.08, .2, .335), (.06, .3, .335), (-.06, .3, .335)], [(0, 1, 2, 3)], EMBER, 'g', jit=0); [stange(k, BEIN, (x, .305, .34), (x, .255, .345), .012, 3, 0) for x in (-.04, 0, .04)]; P.lat(k, [(.07, .42), (.07, .52), (.03, .57)], [BRO, tint(BRO, 1.15)], 7, (0, 0, -.06)); k.tube(BRO, [(0, .42, -.22), (0, .62, -.22), (0, .72, -.22)], [.032, .032, .045], 6); bx(k, T, (0, .1, 0), (.375, .1, .16), ohne=()); disc(k, 0xf2ead8, (0, .39, .342), .04, 8)
def bogenlampe(k, p, h=1.35, ry=0):
    """Bogenlampe am gebogenen Horn"""
    with k.at(p, ry): P.lat(k, [(.1, 0), (.1, .08), (.05, .12)], [BA4, BRO], 7); schlauch(k, [KOHLE, KOHLE, KOHLE, BEIN], [(0, .1, 0), (-.03, h * .5, 0), (.02, h * .86, 0), (.16, h, 0), (.3, h * .95, 0)], [.045, .04, .033, .024, .008], 5); k.rod(BRO, (.2, h * .985, 0), (.2, h - .1, 0), .008, 3); P.lat(k, [(.02, h - .08), (.075, h - .12), (.075, h - .15)], [BRO, BRO], 7, (.2, 0, 0), cap=False); P.lat(k, [(.035, h - .24), (.06, h - .2), (.06, h - .14)], GLOW, 7, (.2, 0, 0), m='g', cap=GLOW)
def standbild(k, p, s=1.):
    """Drachenstandbild: sitzender Drache aus Basalt mit Schwingen in Spielerfarbe auf Sockel"""
    with k.at(p, 0, s):
        bx(k, BA4, (0, 0, 0), (.44, .1, .44)); bx(k, BA3, (0, .1, 0), (.34, .3, .34)); schuppe50(k, (0, .26, .172), .1, 0); P.wurm(k, [(.42, -.12, .11, .1), (.52, -.05, .12, .12), (.68, .02, .09, .09), (.8, .02, .05, .055)], lambda j, i: BA3, 6, (True, False)); [bx(k, BA3, (e * .08, .4, .1), (.07, .1, .13)) for e in (1, -1)]; P.dkopf(k, (0, .78, .02), .72, 0, BA3)
        for e in (1, -1): w = (e * .08, .7, -.06); F = [(e * .3, 1.12, -.16), (e * .4, .86, -.2), (e * .3, .62, -.2), (e * .12, .5, -.16)]; [bh(k, [w, a, b], T, 't', s=e) for a, b in zip(F, F[1:])]; [stange(k, KOHLE, w, f, .016, 3, .4) for f in F[:3]]
def schnur(k, a, b, h=1.2, n=7, masten=True, l=.14):
    """Wimpelschnur zwischen zwei Masten a, b = (x, z)"""
    if masten: [(k.rod(EID, (x, 0, z), (x, h, z), .026, 5), k.cone(BEIN, (x, h, z), .026, .1, 4)) for x, z in (a, b)]
    AN.wimpel(k, (a[0], h - .05, a[1]), (b[0], h - .05, b[1]), n, l)
# Plätze: licht = Glutlaternen (x, z[, Größe]) · bild = Standbilder · schnur = (a, b, Höhe, Anzahl, Masten) · schlot = (x, z, Höhe, r) · kessel = (x, z, Drehung, Größe) · bogen = (x, z, Drehung)
L4 = {
    'hall_2_50': dict(licht=[(.68, 2.45), (-.68, 2.45), (1.9, 1.7), (-1.95, 1.65)], bild=[(1.22, 2.05, 1.), (-1.22, 2.05, 1.)], schnur=[((-1.0, 2.7), (1.0, 2.7), 1.5, 12, False)]),
    'fhome_50_0': dict(licht=[(-.72, .5, .8), (.62, .5, .8)]), 'fhome_50_0_b': dict(licht=[(.05, 1.0, .8), (.8, 1.15, .8)]), 'fhome_50_0_c': dict(licht=[(-.75, .72, .8), (.0, .72, .8)]),
    'fhome_50_1': dict(licht=[(-.62, .75, .8), (.1, 1.25, .8)]), 'fhome_50_1_b': dict(licht=[(-.2, .42, .8), (.75, .45, .8)]), 'fhome_50_1_c': dict(licht=[(-.88, .45, .8), (.05, .6, .8)]),
    'fhome_50_2': dict(licht=[(-.75, .8, .8), (.35, 1.25, .8)]), 'fhome_50_2_b': dict(licht=[(-.25, 1.15, .8), (.25, 1.15, .8)]), 'fhome_50_2_c': dict(licht=[(-.85, .7, .8), (.15, .68, .8)]),
    'n50_barracks_1': dict(licht=[(.55, 1.9), (-.55, 1.9)], schnur=[((-.8, 2.02), (.8, 2.02), 1.15, 9, True)]), 'n50_market_1': dict(licht=[(.62, 1.95), (-.62, 1.95)], bild=[(0, 1.95, .8)]), 'n50_range_1': dict(licht=[(-.2, 1.85), (.95, 1.85)]),
    'n50_stable_1': dict(licht=[(-.72, .0), (.45, -.02)]), 'n50_temple_1': dict(licht=[(.72, 1.75), (-.72, 1.75)], bild=[(1.42, 1.3, .8)]), 'n50_know_0': dict(licht=[(-.85, .55), (.05, 1.25)]), 'n50_castle_0': dict(licht=[(1.0, 2.9), (-1.0, 2.9)]),
    'n50_siege_0': dict(licht=[(-.1, .15), (.85, 1.85)]), 'n50_arms_0': dict(licht=[(-.3, 1.2)]), 'n50_tower_0': dict(licht=[(-.55, .85), (.2, 1.25)]), 'n50_tower_1': dict(licht=[(.8, .95), (-.28, 1.2)])}
L5 = {
    'hall_2_50': dict(schlot=[(-2.68, -.55, 4.3, .17)], kessel=[(2.42, -.42, .5, 1.)], bogen=[(-2.52, 1.75, 0), (1.95, 2.45, PI)]),
    'fhome_50_0': dict(schlot=[(-1.2, -.7, 2.3, .11)], kessel=[(1.02, -.06, -.3, .6)]), 'fhome_50_0_b': dict(schlot=[(1.2, .48, 2.0, .11)], kessel=[(-.75, .55, .4, .6)]), 'fhome_50_0_c': dict(schlot=[(.85, -1.2, 2.2, .11)], kessel=[(1.15, .35, .2, .6)]),
    'fhome_50_1': dict(schlot=[(1.02, .72, 2.4, .11)], kessel=[(-1.12, .4, .4, .6)]), 'fhome_50_1_b': dict(schlot=[(-1.25, .42, 2.3, .11)], bogen=[(.72, 1.15, PI)]), 'fhome_50_1_c': dict(schlot=[(1.22, .28, 2.4, .11)], kessel=[(-.62, .95, .2, .6)]),
    'fhome_50_2': dict(schlot=[(.86, -1.2, 2.9, .11)], kessel=[(1.05, .4, .2, .7)]), 'fhome_50_2_b': dict(schlot=[(0, -1.27, 2.9, .09)], bogen=[(.8, 1.2, PI)]), 'fhome_50_2_c': dict(schlot=[(1.24, .42, 2.6, .11)], kessel=[(-.95, 1.05, .3, .6)]),
    'n50_barracks_1': dict(schlot=[(1.8, -1.48, 3.2, .16)], kessel=[(1.88, .42, 0, 1.)], bogen=[(-1.95, 1.45, 0)]), 'n50_market_1': dict(schlot=[(-2.0, -.05, 2.9, .13)], bogen=[(1.98, .0, PI)]), 'n50_range_1': dict(schlot=[(-1.68, -1.72, 3.3, .13)], kessel=[(-1.85, .08, .1, .8)]),
    'n50_stable_1': dict(schlot=[(1.9, -.15, 2.9, .13)], kessel=[(-.84, .35, .4, .8)], bogen=[(1.55, 1.72, PI)]), 'n50_temple_1': dict(schlot=[(1.98, -.85, 3.1, .13)], kessel=[(-1.8, .5, .3, .8)]), 'n50_know_0': dict(schlot=[(1.24, .32, 2.7, .11)], kessel=[(-1.15, .5, .3, .6)]),
    'n50_castle_0': dict(schlot=[(-.58, -2.75, 3.6, .13), (.58, -2.75, 3.6, .13)], bogen=[(1.5, 2.72, PI), (-1.5, 2.72, 0)]), 'n50_siege_0': dict(schlot=[(1.2, -2.0, 3.0, .15)], kessel=[(-1.85, .08, .4, .8)], bogen=[(-1.75, 1.6, 0)]), 'n50_arms_0': dict(schlot=[(1.2, -.4, 2.7, .12)], kessel=[(-1.17, .1, .2, .65)]),
    'n50_tower_0': dict(schlot=[(.9, -.95, 2.4, .11)], bogen=[(1.2, .3, PI)]), 'n50_tower_1': dict(schlot=[(-1.0, -1.0, 2.6, .11)], kessel=[(1.08, .3, .2, .6)])}
def bau(q):
    def g(k):
        k.ao = .9; k.aos = .6
        for a in q.get('licht', ()): laterne(k, (a[0], 0, a[1]), *a[2:])
        for x, z, s in q.get('bild', ()): standbild(k, (x, 0, z), s)
        for a, b, h, n, m in q.get('schnur', ()): schnur(k, a, b, h, n, m)
        for x, z, h, r in q.get('schlot', ()): schlot(k, (x, 0, z), h, r)
        for x, z, ry, s in q.get('kessel', ()): kessel(k, (x, 0, z), ry, s)
        for x, z, ry in q.get('bogen', ()): bogenlampe(k, (x, 0, z), 1.35, ry)
    return g
ALL = {**{'l4_' + n: bau(q) for n, q in L4.items()}, **{'l5_' + n: bau(q) for n, q in L5.items()}}
