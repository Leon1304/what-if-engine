# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 66 Tibeter (Gruppe l66): Butterlampen in kleinen weißen Steinpfeilern mit braunrotem Band, Leinen mit einfarbigen Tüchern, kupferne Teekessel auf Steinöfen ·
# Schlote aus weißem Bruchstein (viereckig, geböscht, braunrotes Band, schwarzer Kranz, Gurt in Spielerfarbe), Dampfpumpe mit Kupferkessel und Schwungrad auf Steinfüßen, Gaslaternen. Jedes Teil steht frei an einem festen Platz.
from annex import *
import tibeter as P
from tibeter import WE, WE2, WE3, ATT, SCHW, SCHW2, ST, ST2, ST4, HO, HO2, BUNT, DUNK, bx, lat, stange, rahmen, rau
EIS, EIS2, KUP, KUP2, MES = 0x565d66, 0x3a4048, 0xc77a4a, 0x9a5a36, 0xd8a43e
def laterne(k, p, s=1.):
    """Butterlampe: geböschter weißer Pfeiler, braunrotes Band, Licht in Messingschale unter flachem Steindach"""
    with k.at(p, 0, s):
        rahmen(k, [(.3, .3, 0), (.28, .28, .06), (.23, .23, .06), (.17, .17, .46), (.21, .21, .46), (.21, .21, .54), (.25, .25, .54), (.25, .25, .57)], [ST2, ST4, WE, WE3, ATT, SCHW2, SCHW], ST); [rau(k, WE3, 0, .5, .022, .022, .108) for _ in (0,)]; lat(k, [(.035, .57), (.07, .63)], MES, 6, cap=MES); k.ball(GLOW, (0, .69, 0), (.045, .075, .045), 0, m='g')
        [stange(k, HO2, (a * .09, .57, b * .09), (a * .09, .81, b * .09), .014, 3) for a in (1, -1) for b in (1, -1)]; rahmen(k, [(.24, .24, .8), (.32, .32, .82), (.32, .32, .85), (.12, .12, .93)], [SCHW2, SCHW, T], T); P.perle(k, GOLD, (0, .95, 0), .028)
def wimpelkette(k, a, b, h=1.15, n=6):
    """Zwei Masten mit einer Leine einfarbiger Tücher"""
    for x, z in (a, b): bx(k, ST2, (x, 0, z), (.17, .1, .17)); stange(k, HO, (x, .08, z), (x, h + .08, z), .028, 5); k.ball(T, (x, h + .1, z), .04, 0, m='t')
    P.leine(k, (a[0], h, a[1]), (b[0], h, b[1]), n, .12, (T,) + BUNT[1:], .15)
def raeucher(k, p, s=1.):
    """Teeofen: kleiner Steinofen mit Kupferkanne"""
    with k.at(p, 0, s): rahmen(k, [(.34, .3, 0), (.28, .25, .26), (.31, .28, .26), (.31, .28, .3)], [ST4, ST2, ST], SCHW); P.pol(k, EMBER, [(-.06, .03), (.06, .03), (.05, .15), (-.05, .15)], .155, 'g'); lat(k, [(.06, .3), (.1, .38), (.05, .5), (.035, .56), (.05, .6)], [KUP2, KUP, MES, KUP], 8, cap=DUNK); k.mark('smoke', (0, .66, 0))
def schlot(k, p, h, r=.16):
    """Viereckiger Schlot aus weißem Bruchstein, nach oben enger, Gurt in Spielerfarbe, braunrotes Band, schwarzer Kranz"""
    w = lambda y: r * 2 * (1.12 - .36 * y / h)
    with k.at(p):
        rahmen(k, [(r * 3, r * 3, 0), (r * 2.9, r * 2.9, .14), (w(.14), w(.14), .14), (w(h * .8), w(h * .8), h * .8), (w(h * .8) + .05, w(h * .8) + .05, h * .8), (w(h * .8) + .05, w(h * .8) + .05, h * .8 + .03), (w(h * .8) + .02, w(h * .8) + .02, h * .8 + .03), (w(h * .8) + .02, w(h * .8) + .02, h * .92), (w(h * .8) + .1, w(h * .8) + .1, h * .92), (w(h * .8) + .1, w(h * .8) + .1, h), (w(h) - .04, w(h) - .04, h), (w(h) - .04, w(h) - .04, h - .06)], [ST2, ST4, WE, WE2, WE3, WE3, ATT, SCHW2, SCHW, SCHW, 0x17130f], 0x17130f)
        a, b = h * .44, h * .56; [rahmen(k, [(w(y0) + o, w(y0) + o, y0), (w(y1) + o, w(y1) + o, y1)], [c], c) for y0, y1, o, c in ((a, b, .03, T), (a - .035, a, .045, WE3), (b, b + .035, .045, WE3))]; [k.ball(ST4, (e * w(h * q) * .3, h * q, w(h * q) / 2), (.05, .03, .012), 0, .1) for e, q in ((1, .2), (-1, .34), (1, .68))]; k.mark('smoke', (0, h + .1, 0))
def pumpe(k, p, ry=0, s=1.):
    """Dampfpumpe: stehender Kupferkessel auf Steinofen, Messingringe, Kuppel, Schwungrad an der Seite"""
    with k.at(p, ry, s):
        rahmen(k, [(.56, .5, 0), (.5, .44, .24), (.54, .48, .24), (.54, .48, .28)], [ST4, ST2, ST], ST2); P.pol(k, EMBER, [(-.1, .05), (.1, .05), (.08, .19), (-.08, .19)], .255, 'g'); lat(k, [(.19, .28), (.2, .34), (.2, .74), (.15, .85), (.06, .9), (.045, 1.04), (.07, 1.1)], [KUP2, KUP, KUP, KUP2, MES, EIS2], 10, cap=0x17130f, m=None); [lat(k, [(.212, y), (.212, y + .035)], MES, 10, cap=False) for y in (.36, .68)]; lat(k, [(.206, .47), (.206, .61)], T, 10, cap=False, m='t')
        with k.at((.33, .5, .0), PI / 2):
            for rr in ((.2, -.02, .2, .02), (.155, .02, .2, .02), (.2, -.02, .155, -.02), (.155, .02, .155, -.02)): lat(k, [rr[:2], rr[2:]], EIS if rr[0] == .2 else EIS2, 10, rx=PI / 2, cap=False)
            [k.beam(EIS2, (math.cos(a) * -.17, math.sin(a) * -.17, 0), (math.cos(a) * .17, math.sin(a) * .17, 0), .03, .02, 0) for a in (.3, .3 + PI / 2)]
        k.rod(EIS2, (.18, .5, 0), (.37, .5, 0), .025, 5); k.beam(ST2, (.33, 0, -.0), (.33, .48, 0), .05, .08, 0)
def gaslampe(k, p, h=1.3, ry=0):
    """Gaslaterne am gebogenen Eisenarm auf weißem Steinfuß"""
    with k.at(p, ry): P.stumpf(k, WE, (0, 0, 0), .26, .26, .17, .17, .16); bx(k, ATT, (0, .16, 0), (.19, .045, .19), ohne=()); P.schlauch(k, EIS2, [(0, .19, 0), (0, h - .22, 0), (.05, h - .05, 0), (.17, h + .02, 0), (.26, h - .06, 0)], [.034, .028, .024, .02, .016], 5); k.cyl(T, (0, h * .45, 0), .045, .2, 6, m='t'); [k.cyl(MES, (0, h * .45 + y, 0), .05, .03, 6) for y in (-.03, .2)]; P.stumpf(k, KUP, (.26, h - .17, 0), .18, .18, .04, .04, .1); bx(k, GLOW, (.26, h - .32, 0), (.11, .15, .11), m='g', ohne=()); bx(k, EIS2, (.26, h - .35, 0), (.14, .03, .14), ohne=())
# Plätze: licht = Butterlampen (x, z[, Größe]) · rauch = Teeöfen (x, z) · schnur = (a, b, Höhe, Anzahl) · schlot = (x, z, Höhe, r) · kessel = Dampfpumpe (x, z, Drehung, Größe) · bogen = Gaslaternen (x, z, Drehung)
L4 = {
    'hall_2_66': dict(licht=[(1.1, 1.35), (-1.2, 1.35), (1.2, 2.8), (-1.2, 2.8)], schnur=[((1.7, 2.7), (2.6, 2.6), 1.0, 5), ((-2.6, 2.6), (-1.7, 2.7), 1.0, 5)]),
    'fhome_66_0': dict(licht=[(.1, .45, .8), (-.1, 1.2, .75)]), 'fhome_66_0_b': dict(licht=[(-.05, .3, .8), (.1, 1.15, .75)]), 'fhome_66_0_c': dict(licht=[(-1.1, 0.4, .75), (.2, .35, .75)]),
    'fhome_66_1': dict(licht=[(.15, .3, .8), (-0.4, 1.05, .75)]), 'fhome_66_1_b': dict(licht=[(-.75, .1, .8), (.75, 1.15, .75)]), 'fhome_66_1_c': dict(licht=[(-.6, .35, .8), (.05, 1.1, .75)]),
    'fhome_66_2': dict(licht=[(-.05, .4, .8), (.1, 1.25, .75)]), 'fhome_66_2_b': dict(licht=[(-.3, .4, .8), (.35, 1.25, .75)]), 'fhome_66_2_c': dict(licht=[(-.4, .4, .8), (-.2, 1.25, .75)]),
    'n66_barracks_1': dict(licht=[(.4, 1.95), (-.4, 1.95)], rauch=[(-.75, -.2), (.75, -.2)]), 'n66_market_1': dict(licht=[(.55, -.2), (-.55, -.2)], schnur=[((-.85, 1.95), (.85, 1.95), 1.2, 7)]), 'n66_range_1': dict(licht=[(.75, .15), (.7, 1.9)]),
    'n66_stable_1': dict(licht=[(-.4, 1.4), (.25, 1.95)]), 'n66_temple_1': dict(licht=[(.55, 1.75), (-.55, 1.75)]), 'n66_know_0': dict(licht=[(.1, 1.2, .9), (-0.05, 0.2, .8)]), 'n66_castle_0': dict(licht=[(1.7, 2.8), (-1.7, 2.8)]),
    'n66_siege_0': dict(licht=[(-.2, 1.85), (1.0, 1.7)]), 'n66_arms_0': dict(licht=[(-.05, 1.2, .85)]), 'n66_tower_0': dict(licht=[(.3, .95, .85), (.1, 1.25, .8)]), 'n66_tower_1': dict(licht=[(.3, 1.15, .85), (-.3, 1.2, .85)])
}
L5 = {
    'hall_2_66': dict(schlot=[(1.0, -2.72, 4.2, .11), (-1.0, -2.72, 3.8, .11)], kessel=[(1.45, 0.75, 0, .9)], bogen=[(-1.7, 0.8, 0)]),
    'fhome_66_0': dict(schlot=[(.65, -1.2, 1.9, .1)], kessel=[(-1.0, 0.2, .4, .6)]), 'fhome_66_0_b': dict(schlot=[(-0.55, -1.25, 1.9, .1)], bogen=[(-1.25, .1, 0)]), 'fhome_66_0_c': dict(schlot=[(0.6, -0.95, 1.9, .1)], kessel=[(1.2, -0.05, .3, .55)]),
    'fhome_66_1': dict(schlot=[(1.0, -.4, 2.1, .1)], bogen=[(1.0, 1.0, PI)]), 'fhome_66_1_b': dict(schlot=[(-1.2, -.2, 2.2, .1)], kessel=[(.9, .15, .1, .55)]), 'fhome_66_1_c': dict(schlot=[(0.65, -1.25, 2.0, .1)], kessel=[(1.25, .1, .2, .5)]),
    'fhome_66_2': dict(schlot=[(1.05, -1.15, 2.4, .1)], bogen=[(-1.3, .35, 0)]), 'fhome_66_2_b': dict(schlot=[(1.3, .1, 2.4, .1)], kessel=[(-1.2, .0, 0, .5)]), 'fhome_66_2_c': dict(schlot=[(1.35, .1, 2.4, .1)], bogen=[(-1.05, .3, 0)]),
    'n66_barracks_1': dict(schlot=[(1.95, -0.34, 2.8, .12)], kessel=[(-1.25, -0.3, .2, .75)], bogen=[(-1.4, 1.5, 0)]), 'n66_market_1': dict(schlot=[(2.05, -.8, 2.7, .13)], kessel=[(-.95, .75, .2, .75)]), 'n66_range_1': dict(schlot=[(.4, -1.3, 2.7, .12)], kessel=[(0.6, -0.25, 0, .7)], bogen=[(-2.0, .1, 0)]),
    'n66_stable_1': dict(schlot=[(-1.7, -0.55, 2.6, .12)], kessel=[(-1.0, .0, .3, .7)], bogen=[(-1.9, 1.65, 0)]), 'n66_temple_1': dict(schlot=[(1.95, -0.05, 2.9, .12)], kessel=[(-1.55, -0.05, 0, .6)], bogen=[(-2.05, 0.9, 0)]), 'n66_know_0': dict(schlot=[(0.75, -0.1, 2.3, .1)], bogen=[(1.15, 0.3, PI)]),
    'n66_castle_0': dict(schlot=[(1.75, -1.6, 3.4, .14)], kessel=[(-1.95, -0.9, 0, .85)], bogen=[(1.5, 1.6, PI)]), 'n66_siege_0': dict(schlot=[(.25, -1.6, 2.7, .13)], kessel=[(0.8, -0.5, .3, .7)], bogen=[(-1.95, .3, 0)]), 'n66_arms_0': dict(schlot=[(-0.5, -1.3, 2.3, .1)], kessel=[(-1.1, .9, .1, .55)]),
    'n66_tower_0': dict(schlot=[(-1.05, -.35, 2.2, .1)], bogen=[(-1.25, .6, 0)]), 'n66_tower_1': dict(schlot=[(1.1, .1, 2.4, .1)], bogen=[(-1.25, .65, 0)])
}
def bau(q):
    def g(k):
        k.ao = .9; k.aos = .6
        for a in q.get('licht', ()): laterne(k, (a[0], 0, a[1]), *a[2:])
        for x, z in q.get('rauch', ()): raeucher(k, (x, 0, z))
        for a, b, h, n in q.get('schnur', ()): wimpelkette(k, a, b, h, n)
        for x, z, h, r in q.get('schlot', ()): schlot(k, (x, 0, z), h, r)
        for x, z, ry, s in q.get('kessel', ()): pumpe(k, (x, 0, z), ry, s)
        for x, z, ry in q.get('bogen', ()): gaslampe(k, (x, 0, z), 1.3, ry)
    return g
ALL = {**{'l4_' + n: bau(q) for n, q in L4.items()}, **{'l5_' + n: bau(q) for n, q in L5.items()}}
