# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 60 Portugiesen (Gruppe l60): weiße Pfeiler mit Kachelbild und Eisenlaterne, Festgirlanden mit Papierlaternen (Arraial), Orangenbäume im blau-weißen Kübel ·
# runde Ziegelschlote auf gekacheltem Sockel, stehende Dampfkessel mit Seilwinde, Kandelaber aus Gusseisen mit zwei Leuchten. Jedes Teil steht frei an einem festen Platz, nichts sitzt auf Dächern oder in Wänden.
from annex import *
import portugiesen as P
from portugiesen import KALK, KALK2, BLAU, BLAU2, BLAU3, LIOZ, LIOZ2, LIOZ3, HO, HO2, HOD, HOH, MES, LEI, DU, ORA, bx, fl, two_, raute, orange, armillar
from nations import lat, mt
from schlank import stange, schlauch
ZG, ZG2, EI, EI2, KUP = 0xb8603f, 0x9a4c34, 0x4a5058, 0x34393f, 0xc27a48
def leuchte(k, p, s=1.):
    """Weißer Pfeiler mit blauem Kachelfeld vorn und hinten, darauf eine Eisenlaterne mit Haube in Spielerfarbe"""
    with k.at(p, 0, s):
        bx(k, LIOZ2, (0, 0, 0), (.25, .07, .25)); bx(k, KALK, (0, .07, 0), (.18, .48, .18)); bx(k, LIOZ3, (0, .55, 0), (.24, .045, .24), ohne=())
        for ry in (0, PI):
            with k.at((0, 0, 0), ry): fl(k, BLAU, [(-.07, .13, .093), (.07, .13, .093), (.07, .49, .093), (-.07, .49, .093)]); [raute(k, (0, y, .097), .05, c, 0, .07) for y, c in ((.22, LEI), (.4, LEI))]; [raute(k, (0, y, .101), .024, BLAU2, 0, .034) for y in (.22, .4)]
        lat(k, [(.05, .59), (.07, .63)], EI2, 4, ph=PI / 4, cap=False); lat(k, [(.075, .63), (.095, .79)], 0xffe2a0, 4, ph=PI / 4, cap=False, m='g'); [k.rod(EI2, (a * .055, .63, b * .055), (a * .07, .8, b * .07), .012, 3) for a in (1, -1) for b in (1, -1)]; lat(k, [(.13, .79), (.135, .81), (.05, .9), (.03, .92)], [EI2, T, T], 4, ph=PI / 4, cap=EI2, m=None); k.ball(MES, (0, .94, 0), .028, 0)
def girlande(k, a, b, h=1.3, n=6):
    """Festgirlande: zwei Masten in Spielerfarbe und Weiß, Schnur mit Wimpeln und runden Papierlaternen"""
    (x0, z0), (x1, z1) = a, b
    for x, z in (a, b): lat(k, [(.09, 0), (.09, .09), (.04, .11)], LIOZ2, 6, (x, 0, z), cap=False); lat(k, [(.03, .1 + (h - .1) * i / 5) for i in range(6)], [T, LEI, T, LEI, T], 5, (x, 0, z), cap=False, m=None); k.ball(MES, (x, h + .03, z), .045, 0)
    q = lambda t: (x0 + (x1 - x0) * t, h - .04 - .5 * t * (1 - t), z0 + (z1 - z0) * t); m = 2 * n; [k.rod(LEI, q(i / m), q((i + 1) / m), .008, 3) for i in range(m)]; L = math.dist(a, b); ry = -math.atan2(z1 - z0, x1 - x0); d = L / n * .24
    for i in range(1, n, 2): x, y, z = q((i + .5) / n); lat(k, [(.02, 0), (.062, -.045), (.062, -.09), (.02, -.135)], [LEI, ORA if i % 4 == 3 else T, LEI], 6, (x, y, z), cap=False, m=None)
    for i in range(1, n):
        with k.at(q(i / n), ry): two_(k, (T, LEI, BLAU2)[i % 3], [(-d, 0, 0), (0, -.19, 0), (d, 0, 0)])
def kuebel(k, p, s=1.): orange(k, p, s)
def schlot(k, p, h, r=.15):
    """Runder Ziegelschlot auf gekacheltem weißem Sockel, Tauwulst, Band in Spielerfarbe, heller Kranz"""
    with k.at(p):
        f = h * .24; b = r * 2.9; bx(k, LIOZ2, (0, 0, 0), (b + .06, .06, b + .06)); bx(k, KALK, (0, .06, 0), (b, f - .06, b)); bx(k, BLAU, (0, f * .55, 0), (b + .014, f * .26, b + .014), ohne=(0, 1)); bx(k, LIOZ3, (0, f, 0), (b + .05, .045, b + .05), ohne=())
        for i in range(4):
            with k.at((0, 0, 0), i * PI / 2): [raute(k, (x * b, f * .68, b / 2 + .011), f * .1, LEI) for x in (-.27, 0, .27)]
        w = lambda y: r * (1.15 - .38 * (y - f) / (h - f)); lat(k, [(w(f), f + .04), (w(h * .56), h * .56), (w(h * .56) + .012, h * .56), (w(h * .7) + .012, h * .7), (w(h * .7), h * .7), (w(h), h - .12), (r * 1.1, h - .05), (r * 1.1, h + .03), (r * .66, h + .03), (r * .66, h - .03)], [ZG, T, T, T, ZG2, LIOZ3, LIOZ3, KALK, DU], 8, ph=PI / 8, cap=DU, m=None); lat(k, [(w(f) + .01, f + .045), (w(f) + .035, f + .075), (w(f) + .005, f + .105)], LIOZ3, 8, ph=PI / 8, cap=False)
        bx(k, EI2, (0, .09, b / 2 + .012), (r * 1.05, f * .36, .04), ohne=(0,)); bx(k, EMBER, (0, .13, b / 2 + .034), (r * .6, f * .16, .03), m='g', ohne=(0,)); k.mark('smoke', (0, h + .12, 0))
def zahnrad(k, p, r, w=.05, c=T, n=9):
    """Schwungrad, Achse entlang x, drei Speichenpaare"""
    x, y, z = p; lat(k, [(r * .8, -w / 2), (r, -w / 2), (r, w / 2), (r * .8, w / 2), (r * .8, -w / 2)], [EI2, EI, EI2, EI2], n, p, rz=-PI / 2, cap=False); [k.beam(c, (x, y - math.cos(a) * r * .9, z - math.sin(a) * r * .9), (x, y + math.cos(a) * r * .9, z + math.sin(a) * r * .9), w * .6, w * .6, 0, m=mt(c)) for a in (0, PI / 3, -PI / 3)]
def dampfwinde(k, p, ry=0, s=1.):
    """Stehender Kessel mit Kupferhaube und Rauchrohr, davor liegender Zylinder, Schwungrad und Seiltrommel, wie an den Kais"""
    with k.at(p, ry, s):
        bx(k, LIOZ2, (0, 0, 0), (.66, .07, .98)); bx(k, EI2, (0, .07, .16), (.4, .07, .56))
        lat(k, [(.19, .07), (.2, .12), (.18, .13), (.18, .34), (.188, .34), (.188, .46), (.18, .46), (.18, .62), (.19, .64), (.07, .75)], [EI2, EI2, EI, T, T, T, EI, MES, KUP], 9, (0, 0, -.25), cap=False, m=None); lat(k, [(.05, .73), (.045, 1.12), (.075, 1.15), (.075, 1.21)], [EI2, MES, EI2], 7, (0, 0, -.25), cap=DU)
        bx(k, EI2, (0, .15, -.075), (.16, .13, .05), ohne=()); bx(k, EMBER, (0, .175, -.045), (.1, .06, .012), m='g', ohne=()); lat(k, [(.045, 0), (.045, .02)], LEI, 7, (0, .55, -.072), rx=PI / 2)
        k.rod(KUP, (.1, .3, .02), (.1, .3, .26), .055, 7); k.tube(KUP, [(.12, .6, -.16), (.13, .62, .02), (.1, .33, .06)], .017, 4); [bx(k, EI, (q * .16, .14, .33), (.05, .26, .1)) for q in (1, -1)]
        k.rod(EI2, (-.2, .37, .33), (.3, .37, .33), .02, 5); lat(k, [(.1, -.11), (.1, -.09), (.066, -.085), (.066, .085), (.1, .09), (.1, .11)], [HO2, HO2, ROPE, HO2, HO2], 8, (0, .37, .33), rz=PI / 2, cap=HO2); zahnrad(k, (.27, .37, .33), .2, .045)
def lampe(k, p, ry=0, gross=0, h=1.3):
    """Kandelaber: Sockel aus hellem Stein, gedrehter Gusseisenmast mit kleiner Armillarsphäre, zwei Glocken in Spielerfarbe"""
    with k.at(p, ry):
        lat(k, [(.14, 0), (.125, .07), (.08, .1), (.075, .22)], [LIOZ2, LIOZ3, LIOZ], 7, cap=LIOZ3); lat(k, [(.036, .22), (.03, h * .46), (.045, h * .46), (.045, h * .56), (.024, h * .56), (.02, h)], [EI2, T, T, T, EI2], 5, cap=False, m=None)
        for e in (1, -1): k.tube(EI2, [(0, h * .78, 0), (e * .13, h * .86, 0), (e * .25, h * .87, 0)], [.018, .016, .013], 3); lat(k, [(0, 0), (.08, .006), (.025, .085)], [0xfff0c0, T], 6, (e * .25, h * .79, 0), cap=False, m=None); k.ball(0xfff0c0, (e * .25, h * .79 - .012, 0), .045, 0, m='g')
        armillar(k, (0, h + .1, 0), .1) if gross else k.ball(MES, (0, h + .03, 0), .045, 0)
# Plätze: licht = Laternenpfeiler (x, z[, Größe]) · kuebel = Orangenbäume (x, z[, Größe]) · schnur = (a, b, Höhe, Anzahl) · schlot = (x, z, Höhe, r) · lok = Dampfwinde (x, z, Drehung, Größe) · bogen = Kandelaber (x, z, Drehung)
L4 = {
    'hall_2_60': dict(licht=[(.6, 2.2, 1.1), (-.6, 2.2, 1.1), (1.55, 2.27, 1.1), (-1.55, 2.27, 1.1)], schnur=[((-.75, 2.8), (.75, 2.8), 1.5, 6)], kuebel=[(1.1, 2.25), (-1.1, 2.25)]),
    'fhome_60_0': dict(licht=[(.5, 1.26, .8)], kuebel=[(-.5, 1.2, .8)]), 'fhome_60_0_b': dict(licht=[(.26, 1.3, .8)], kuebel=[(-.7, .85, .8)]), 'fhome_60_0_c': dict(licht=[(.22, 1.26, .8)], kuebel=[(-.6, 1.1, .8)]),
    'fhome_60_1': dict(licht=[(.42, 1.3, .8)], kuebel=[(-.6, 1.25, .8)]), 'fhome_60_1_b': dict(licht=[(.5, 1.3, .8)], kuebel=[(-.6, 1.2, .8)]), 'fhome_60_1_c': dict(licht=[(.5, 1.3, .8)], kuebel=[(-.6, 1.2, .8)]),
    'fhome_60_2': dict(licht=[(.5, 1.34, .8), (-.5, 1.34, .8)]), 'fhome_60_2_b': dict(licht=[(.5, 1.3, .8)], kuebel=[(-1.1, 1.0, .8)]), 'fhome_60_2_c': dict(licht=[(.06, 1.34, .8)], kuebel=[(-.58, 1.15, .8)]),
    'n60_barracks_1': dict(licht=[(.78, 1.9), (-.78, 1.9)]), 'n60_market_1': dict(licht=[(.78, 1.7), (-.78, 1.7)], schnur=[((-.85, 2.1), (.85, 2.1), 1.35, 6)]), 'n60_range_1': dict(licht=[(.98, 2.06), (-.98, 2.06)]),
    'n60_stable_1': dict(licht=[(.9, 1.88), (-.9, 1.88)]), 'n60_temple_1': dict(licht=[(.74, 1.88), (-.74, 1.88)], kuebel=[(1.2, 1.9), (-1.2, 1.9)]), 'n60_know_0': dict(licht=[(.5, 1.26, .85)], kuebel=[(-.5, 1.2, .8)]),
    'n60_castle_0': dict(licht=[(1.06, 2.82), (-1.06, 2.82)]), 'n60_siege_0': dict(licht=[(.78, 2.06), (-.78, 2.06)]), 'n60_arms_0': dict(licht=[(.38, 1.26, .85)]), 'n60_tower_0': dict(licht=[(.5, 1.26, .85), (-.5, 1.26, .85)]), 'n60_tower_1': dict(licht=[(.54, 1.26, .85), (-.54, 1.26, .85)])}
L5 = {
    'hall_2_60': dict(schlot=[(-1.9, -2.7, 4.2, .15)], lok=[(1.82, -2.5, 1.57, 1.)], bogen=[(-2.84, 1.72, PI / 2, 1), (2.84, 1.72, PI / 2, 1)]),
    'fhome_60_0': dict(schlot=[(-.62, -1.22, 2.3, .09)], bogen=[(1.26, .9, PI / 2)]), 'fhome_60_0_b': dict(schlot=[(1.06, -.82, 2.2, .09)], bogen=[(-1.3, .9, PI / 2)]), 'fhome_60_0_c': dict(schlot=[(1.3, .35, 2.2, .09)], bogen=[(-1.35, .9, PI / 2)]),
    'fhome_60_1': dict(schlot=[(.62, -1.25, 2.9, .09)], lok=[(.86, 1.06, 1.3, .5)]), 'fhome_60_1_b': dict(schlot=[(1.22, -.18, 2.5, .09)], bogen=[(-1.3, .94, PI / 2)]), 'fhome_60_1_c': dict(schlot=[(1.06, -.86, 2.5, .09)], lok=[(-.54, .66, 1.3, .5)]),
    'fhome_60_2': dict(schlot=[(-1.28, -.6, 2.9, .09)], bogen=[(1.2, .84, PI / 2)]), 'fhome_60_2_b': dict(schlot=[(-1.14, -1.02, 2.9, .09)], bogen=[(1.19, .84, PI / 2)]), 'fhome_60_2_c': dict(schlot=[(-1.32, .8, 2.8, .09)], bogen=[(.7, 1.2, 0)]),
    'n60_barracks_1': dict(schlot=[(-1.74, -.58, 3.2, .13)], bogen=[(2.06, 1.46, PI / 2)]), 'n60_market_1': dict(schlot=[(-.98, -.46, 3.0, .12)], bogen=[(-1.34, 1.97, 0)]), 'n60_range_1': dict(schlot=[(1.94, -.82, 3.0, .13)], lok=[(-.7, -1.55, 1.57, .75)]),
    'n60_stable_1': dict(schlot=[(-.82, -.42, 3.1, .13)], bogen=[(1.7, 1.82, 0)]), 'n60_temple_1': dict(schlot=[(-1.38, -1.98, 3.0, .11)], bogen=[(1.58, 1.94, 0)]), 'n60_know_0': dict(schlot=[(1.18, .02, 2.6, .09)], bogen=[(-1.26, .86, PI / 2)]),
    'n60_castle_0': dict(schlot=[(1.58, -2.78, 3.8, .11), (-1.58, -2.78, 3.8, .11)], bogen=[(2.86, 1.68, PI / 2), (-2.86, 1.68, PI / 2)]), 'n60_siege_0': dict(schlot=[(1.55, -1.8, 3.0, .12)], lok=[(1.85, -.55, 0, .8)]), 'n60_arms_0': dict(schlot=[(-1.18, .3, 2.6, .09)], lok=[(-.82, 1.02, 1.3, .5)]),
    'n60_tower_0': dict(bogen=[(1.3, .86, PI / 2), (-1.25, .81, PI / 2)]), 'n60_tower_1': dict(bogen=[(-1.3, .66, PI / 2), (1.3, .66, PI / 2)])}
def bau(q):
    def g(k):
        k.ao = .9; k.aos = .6
        for a in q.get('licht', ()): leuchte(k, (a[0], 0, a[1]), *a[2:])
        for a in q.get('kuebel', ()): kuebel(k, (a[0], 0, a[1]), *a[2:])
        for a, b, h, n in q.get('schnur', ()): girlande(k, a, b, h, n)
        for x, z, h, r in q.get('schlot', ()): schlot(k, (x, 0, z), h, r)
        for x, z, ry, s in q.get('lok', ()): dampfwinde(k, (x, 0, z), ry, s)
        for x, z, *a in q.get('bogen', ()): lampe(k, (x, 0, z), *a)
    return g
ALL = {**{'l4_' + n: bau(q) for n, q in L4.items()}, **{'l5_' + n: bau(q) for n, q in L5.items()}}
