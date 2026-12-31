# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 51 Himmelsflotte (Gruppe l51): Ballonlaternen auf Messingstielen, Luftschraubendenkmäler, Wimpelschnüre · Schlote aus blaugrauem Kupfer mit Messingringen und Abspannseilen,
# liegende Gaskessel mit Manometer und Ventilrad, Bogenlampen am Kranarm. Jedes Teil steht frei an einem festen Platz, nichts sitzt auf Dächern oder in Wänden.
from annex import *
import annex as AN
import himmelsflotte as P
from himmelsflotte import KU, KU2, KU3, MES, EI, ST, ST2, ST3, SEI, HO, HO2, DU, bx, tau_
from schlank import stange, perle, schlauch
def laterne(k, p, s=1.):
    """Ballonlaterne: Messingstiel, daran eine leuchtende Kugel wie ein kleiner Ballon mit Kupferkappe und Körbchen"""
    with k.at(p, 0, s):
        P.lat(k, [(.12, 0), (.12, .06), (.05, .1), (.028, .16), (.026, .52)], [ST2, ST3, MES, MES], 7, cap=False); P.lat(k, [(.03, .5), (.07, .53), (.075, .58)], [MES, HO], 7, cap=HO2); [stange(k, MES, (math.sin(a) * .065, .57, math.cos(a) * .065), (math.sin(a) * .06, .68, math.cos(a) * .06), .008, 3) for a in (.5, 2.6, 4.7)]
        P.lat(k, [(.05, .66), (.13, .75), (.14, .84), (.1, .93)], GLOW, 8, m='g', cap=False); P.lat(k, [(.112, .915), (.08, .97), (.0, 1.0)], [T, MES], 8, m=None, cap=False); P.lat(k, [(.147, .785), (.147, .815)], MES, 8, cap=False)
def schlot(k, p, h, r=.16):
    """Schlot aus Kupferblech: Sockel aus hellem Stein, Messingringe, breites Band in Spielerfarbe, Regenkappe auf Stützen"""
    with k.at(p):
        P.lat(k, [(r * 1.6, 0), (r * 1.5, h * .1), (r * 1.1, h * .11), (r * .82, h * .92)], [ST2, ST3, KU2], 9, cap=False); q = lambda y: r * (1.1 - .28 * (y - .11) / .81) + .012
        for y, b, c in ((.2, .016, MES), (.36, .014, MES), (.52, .09, T), (.505, .015, MES), (.61, .015, MES), (.78, .016, MES)): P.lat(k, [(q(y), h * y), (q(y + b), h * (y + b))], c, 9, cap=False)
        P.lat(k, [(r * .84, h * .9), (r * 1.14, h * .925), (r * 1.14, h * .95), (r * .85, h * .955)], [MES, KU3, MES], 9, cap=0x17120f); [stange(k, EI, (math.sin(a) * r * .9, h * .95, math.cos(a) * r * .9), (math.sin(a) * r * .9, h * .95 + r * .8, math.cos(a) * r * .9), .012, 3) for a in (.5, 2.6, 4.7)]
        P.lat(k, [(r * 1.35, h * .95 + r * .75), (r * .5, h * .95 + r * 1.3), (0, h * .95 + r * 1.45)], KU3, 9, cap=False); k.add([(math.sin(i / 9 * TAU) * r * 1.35, h * .95 + r * .75, math.cos(i / 9 * TAU) * r * 1.35) for i in range(9)], [tuple(range(9))[::-1]], EI); k.mark('smoke', (0, h * .95 + r * 1.5, 0))
def kessel(k, p, ry=0, s=1.):
    """Liegender Gaskessel auf Holzböcken: runde Enden, Nietbänder, Ring in Spielerfarbe, Manometer, Ventilrad und Rohr"""
    with k.at(p, ry, s):
        [bx(k, HO2, (0, 0, z), (.36, .15, .09)) for z in (-.2, .2)]; P.lat(k, [(.06, -.4), (.14, -.36), (.18, -.27), (.18, .27), (.14, .36), (.06, .4)], [KU3, KU2, KU, KU2, KU3], 10, (0, .29, 0), rx=PI / 2, cap=MES); k.add([(math.sin(i / 10 * TAU) * .06, .29 + math.cos(i / 10 * TAU) * .06, -.4) for i in range(10)], [tuple(range(10))], MES)
        P.lat(k, [(.19, -.09), (.19, .09)], T, 10, (0, .29, 0), rx=PI / 2, cap=False, m='t'); [P.lat(k, [(.193, z), (.193, z + .03)], MES, 10, (0, .29, 0), rx=PI / 2, cap=False) for z in (-.25, -.12, .09, .22)]
        P.lat(k, [(.06, .44), (.06, .54), (.03, .58)], [MES, KU3], 7, (0, 0, -.18), cap=MES); schlauch(k, MES, [(0, .47, .17), (0, .62, .17), (0, .62, .3), (0, .5, .42), (0, .02, .43)], [.024] * 5, 5); P.lat(k, [(.075, .56), (.075, .585)], T, 7, (0, .08, .17), cap=T); stange(k, MES, (.12, .43, 0), (.16, .56, 0), .012, 4)
        with k.at((.16, .6, 0), PI / 2 - .5): P.lat(k, [(.06, 0), (.06, .025)], MES, 9, rx=PI / 2, cap=SEI); stange(k, 0xb8402c, (0, 0, .032), (.03, .03, .032), .005, 3)
def bogenlampe(k, p, h=1.35, ry=0):
    """Bogenlampe am Kranarm, mit Zugseil und Ballastgewicht"""
    with k.at(p, ry): P.lat(k, [(.1, 0), (.1, .08), (.045, .12), (.03, h)], [ST3, MES, KU2], 7, cap=MES); stange(k, KU2, (-.12, h - .1, 0), (.34, h + .02, 0), .02, 4, .8, anfang=True, ende=True); tau_(k, (0, h + .0, 0), (.3, h + .015, 0), .008); bx(k, T, (-.12, h - .26, 0), (.08, .14, .08), ohne=()); tau_(k, (.3, h, 0), (.3, h - .1, 0), .008); P.lat(k, [(.02, h - .08), (.09, h - .13), (.09, h - .155)], [KU, MES], 8, (.3, 0, 0), cap=False); P.lat(k, [(.04, h - .26), (.07, h - .2), (.07, h - .14)], GLOW, 8, (.3, 0, 0), m='g', cap=GLOW)
def standbild(k, p, s=1.):
    """Denkmal: Messingballon über einer Luftschraube auf Steinsockel"""
    with k.at(p, 0, s):
        P.lat(k, [(.26, 0), (.26, .08), (.2, .1), (.16, .42), (.2, .46), (.2, .5)], [ST2, ST3, ST, ST3, ST3], 8, ph=PI / 8, cap=ST3); P.schraube_(k, (0, .28, .175), .15, 0, 0, 3, MES); stange(k, MES, (0, .5, 0), (0, .62, 0), .03, 6); P.lat(k, [(.05, .58), (.06, .66)], MES, 6, cap=HO2); [stange(k, MES, (math.sin(a) * .05, .65, math.cos(a) * .05), (math.sin(a) * .09, .8, math.cos(a) * .09), .009, 3) for a in (.4, 1.97, 3.54, 5.1)]
        for j, ((r, y), (r1, y1)) in enumerate(zip([(.07, .77), (.18, .88), (.23, 1.04), (.2, 1.18), (.1, 1.28)], [(.18, .88), (.23, 1.04), (.2, 1.18), (.1, 1.28), (0, 1.3)])):
            for i in range(8): g = lambda R, Y, a: (math.sin(a / 8 * TAU) * R, Y, math.cos(a / 8 * TAU) * R); V = [g(r, y, i), g(r, y, i + 1), g(r1, y1, i + 1), g(r1, y1, i)][:4 if j < 4 else 3]; c = T if i % 2 else MES; k.add(V, [tuple(range(len(V)))], c, 't' if i % 2 else 'v', jit=.03)
def schnur(k, a, b, h=1.2, n=7, masten=True, l=.14):
    """Wimpelschnur zwischen zwei Masten a, b = (x, z)"""
    if masten: [(stange(k, HO2, (x, 0, z), (x, h, z), .026, 5), perle(k, MES, (x, h + .02, z), .045)) for x, z in (a, b)]
    AN.wimpel(k, (a[0], h - .05, a[1]), (b[0], h - .05, b[1]), n, l)
# Plätze: licht = Ballonlaternen (x, z[, Größe]) · bild = Denkmäler · schnur = (a, b, Höhe, Anzahl, Masten) · schlot = (x, z, Höhe, r) · kessel = (x, z, Drehung, Größe) · bogen = (x, z, Drehung)
L4 = {
    'hall_2_51': dict(licht=[(1.0, 2.35), (-1.0, 2.35), (.95, .55), (-.95, .55)], schnur=[((-1.3, 2.65), (1.3, 2.65), 1.62, 14, False)]),
    'fhome_51_0': dict(licht=[(-.7, .55, .8), (.42, .55, .8)]), 'fhome_51_0_b': dict(licht=[(.15, .75, .8), (-1.15, .95, .8)]), 'fhome_51_0_c': dict(licht=[(-1.1, .2, .8), (.95, .75, .8)]),
    'fhome_51_1': dict(licht=[(-.75, .55, .8), (.35, .55, .8)]), 'fhome_51_1_b': dict(licht=[(-.15, 1.0, .8), (.85, .85, .8)]), 'fhome_51_1_c': dict(licht=[(-.65, .85, .8), (.55, .95, .8)]),
    'fhome_51_2': dict(licht=[(-.8, .6, .8), (.55, .85, .8)]), 'fhome_51_2_b': dict(licht=[(.1, 1.15, .8), (.7, 1.15, .8)]), 'fhome_51_2_c': dict(licht=[(-.25, .45, .8), (.6, 1.0, .8)]),
    'n51_barracks_1': dict(licht=[(.55, 1.95), (-.55, 1.95)], bild=[(1.75, 1.35, .9)]), 'n51_market_1': dict(licht=[(.3, 1.35), (-.95, 1.9)], bild=[(-1.75, -1.0, .9)]), 'n51_range_1': dict(licht=[(-.7, .45), (.35, 1.75)], bild=[(-1.75, 1.2, .85)]),
    'n51_stable_1': dict(licht=[(-.4, .15), (.4, .15)], schnur=[((-.62, 2.05), (.62, 2.05), 1.5, 7, False)]), 'n51_temple_1': dict(licht=[(-.6, .5), (.6, .5)], bild=[(0, 1.75, .9)]), 'n51_know_0': dict(licht=[(-.75, .95), (.6, 1.2)]), 'n51_castle_0': dict(licht=[(.95, 2.75), (-.95, 2.75)]),
    'n51_siege_0': dict(licht=[(-1.0, 1.7), (1.0, 1.85)], bild=[(1.75, 1.35, .85)]), 'n51_arms_0': dict(licht=[(-.8, 1.1), (.5, 1.25)]), 'n51_tower_0': dict(licht=[(-.45, 1.15), (.45, 1.15)]), 'n51_tower_1': dict(licht=[(.3, 1.2), (-.75, .95)])}
L5 = {
    'hall_2_51': dict(schlot=[(1.85, -2.62, 4.1, .16), (-1.85, -2.62, 4.1, .16)], kessel=[(-1.42, .95, .2, .85)], bogen=[(-2.15, 2.68, 0), (2.15, 2.68, PI)]),
    'fhome_51_0': dict(schlot=[(.86, -1.18, 2.1, .11)], kessel=[(1.0, -.3, 0, .6)]), 'fhome_51_0_b': dict(schlot=[(-.86, -1.22, 2.0, .11)], kessel=[(.4, .05, .2, .6)]), 'fhome_51_0_c': dict(schlot=[(1.22, .22, 2.0, .11)], kessel=[(.06, .98, 1.2, .6)]),
    'fhome_51_1': dict(schlot=[(1.02, -1.06, 2.5, .11)], kessel=[(.7, .85, .2, .6)]), 'fhome_51_1_b': dict(schlot=[(.77, -1.26, 2.4, .1)], bogen=[(-1.28, .85, 0)]), 'fhome_51_1_c': dict(schlot=[(.92, -1.18, 2.4, .11)], bogen=[(-1.34, .15, 0)]),
    'fhome_51_2': dict(schlot=[(.82, -1.18, 3.1, .11)], kessel=[(.62, .4, .2, .55)]), 'fhome_51_2_b': dict(schlot=[(-1.2, -.5, 2.9, .11)], kessel=[(.4, .75, .3, .6)]), 'fhome_51_2_c': dict(schlot=[(-1.0, .72, 2.9, .1)], bogen=[(1.26, .6, PI)]),
    'n51_barracks_1': dict(schlot=[(-1.95, .1, 3.0, .14)], kessel=[(1.08, .08, 0, .7)], bogen=[(-1.95, 1.35, 0)]), 'n51_market_1': dict(schlot=[(-1.74, -1.75, 3.3, .14)], kessel=[(1.8, -1.35, 0, .85)], bogen=[(1.95, 1.4, PI)]), 'n51_range_1': dict(schlot=[(1.98, -1.08, 3.2, .13)], kessel=[(.65, -.9, 0, .7)], bogen=[(1.95, 1.1, PI)]),
    'n51_stable_1': dict(schlot=[(-1.95, -.25, 2.9, .13)], kessel=[(.35, .5, PI / 2, .75)], bogen=[(1.85, 1.6, PI)]), 'n51_temple_1': dict(schlot=[(-1.62, -1.9, 3.2, .13)], kessel=[(1.6, .5, .3, .7)], bogen=[(-2.05, .6, 0)]), 'n51_know_0': dict(schlot=[(1.27, .44, 2.6, .1)], kessel=[(.52, .47, .1, .5)]),
    'n51_castle_0': dict(schlot=[(-1.38, -2.74, 3.7, .14), (1.38, -2.74, 3.7, .14)], bogen=[(1.45, 2.74, PI), (-1.45, 2.74, 0)]), 'n51_siege_0': dict(schlot=[(1.54, -.12, 3.0, .12)], kessel=[(.3, .5, .1, .75)], bogen=[(-1.95, 1.6, 0)]), 'n51_arms_0': dict(schlot=[(-1.18, .5, 2.6, .1)], kessel=[(1.08, .84, 0, .5)]),
    'n51_tower_0': dict(schlot=[(.95, -1.1, 2.6, .11)], bogen=[(1.25, .35, PI)]), 'n51_tower_1': dict(schlot=[(-.85, -1.15, 2.6, .11)], kessel=[(-1.0, .25, .2, .6)])}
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
