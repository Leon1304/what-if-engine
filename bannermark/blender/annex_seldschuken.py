# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 64 Seldschuken (Gruppe l64): achteckige Steinlaternen wie kleine Kümbets, Schnüre mit Sternteppichen, Granatapfelbäumchen in Fayencekübeln ·
# kräftige achteckige Ziegelschlote mit Kachelband und verrußtem Rand, stehende Eisenkessel mit Messingbändern, Kegelhaube und Schwungrad, zweiarmige Hängelampen. Jedes Teil steht frei an einem festen Platz, nichts sitzt auf Dächern oder in Wänden.
from annex import *
import seldschuken as P
from seldschuken import HS, HS2, HS3, HS4, TK, TK2, TK3, KO, WE, GO, HO, HO2, HOH, DU, KR, GRU, bx, fl, two_, stern, raute, dreh
from nations import lat, mt
EI, EI2, ME, ME2 = 0x4a5058, 0x363b42, 0xe0ac3c, 0xb07c2c
ZI, ZI2, RUSS = 0xb8694a, 0x9a523a, 0x4c3a34                                # Ziegel der Schlote, verrußter Rand
def leuchte(k, p, s=1.):
    """Steinlaterne: achteckiger Pfeiler mit Kachelring, Leuchtkammer, Kegeldach"""
    with k.at(p, 0, s):
        lat(k, [(.15, 0), (.085, .1), (.07, .5), (.125, .57), (.125, .61)], [HS3, HS, HS4, HS4], 8, ph=PI / 8, cap=HS4); lat(k, [(.0815, .24), (.0785, .36)], TK2, 8, ph=PI / 8, cap=False)
        for i in range(0, 8, 2):
            with dreh(k, i * TAU / 8): raute(k, (0, .3, .077), .026, WE, .04)
        lat(k, [(.075, .61), (.075, .77)], 0xffe2a0, 8, ph=PI / 8, cap=False, m='g'); [k.rod(HS4, (math.sin(a) * .1, .6, math.cos(a) * .1), (math.sin(a) * .1, .79, math.cos(a) * .1), .017, 3) for a in [i * TAU / 4 + PI / 8 for i in range(4)]]; lat(k, [(.1, .775), (.157, .785), (.1, .88), (.012, 1.06)], [HS4, T, TK], 8, ph=PI / 8, cap=False); k.cone(GO, (0, 1.03, 0), .022, .07, 4)
def tuchschnur(k, a, b, h=1.1, n=5):
    """Zwei Steinpfosten, dazwischen eine Schnur mit kleinen Sternteppichen"""
    (x0, z0), (x1, z1) = a, b
    for x, z in (a, b): lat(k, [(.1, 0), (.095, .12), (.05, .17), (.045, h - .04), (.07, h)], [HS3, HS2, HS, T], 8, (x, 0, z), PI / 8, cap=False); lat(k, [(.075, h), (0, h + .15)], TK, 8, (x, 0, z), PI / 8, cap=False)
    q = lambda t: (x0 + (x1 - x0) * t, h - .05 - .4 * t * (1 - t), z0 + (z1 - z0) * t); m = 2 * n; [k.rod(WE, q(i / m), q((i + 1) / m), .009, 3) for i in range(m)]; L = math.dist(a, b); ry = -math.atan2(z1 - z0, x1 - x0); d = L / n * .33
    for i in range(n):
        with k.at(q((i + .5) / n), ry):
            c, c2 = ((T, WE), (KR, GO), (T, WE), (TK2, WE))[i % 4]; two_(k, c, [(-d, 0, 0), (-d, -.26, 0), (d, -.26, 0), (d, 0, 0)]); [two_(k, GO, [(u, -.26, 0), (u + d * .3, -.26, 0), (u + d * .15, -.31, 0)]) for u in (-d, -d * .35, d * .3)]
            for e in (0, PI):
                with dreh(k, e): stern(k, (0, -.13, .006), min(d, .13) * .8, c2)
def kuebel(k, p, s=1.):
    """Fayencekübel mit Sternband und Granatapfelbäumchen"""
    with k.at(p, 0, s):
        lat(k, [(.1, 0), (.14, .2), (.155, .2), (.155, .23), (.125, .23)], [TK, WE, WE, WE], 8, ph=PI / 8, cap=0x5a4030); lat(k, [(.121, .08), (.137, .16)], T, 8, ph=PI / 8, cap=False); k.rod(HO2, (0, .2, 0), (0, .42, 0), .02, 5); k.blob(GRU, (0, .52, 0), (.15, .15, .15), 0, .1); [k.cone((KR, 0xd8502e)[i % 2], (math.sin(i * 1.26) * .135, .5 + .05 * (i % 3), math.cos(i * 1.26) * .135), .036, .05, 4) for i in range(5)]
def schlot(k, p, h, r=.15):
    """Achteckiger Ziegelschlot: abgeschrägter Würfelsockel aus Haustein mit Feuertür, Kachelband, Ring in Spielerfarbe, verrußter Kranz"""
    with k.at(p):
        f = h * .2; q = r * 1.45; bx(k, HS3, (0, 0, 0), (2 * q + .06, .07, 2 * q + .06)); bx(k, HS2, (0, .07, 0), (2 * q, f - .07, 2 * q), ohne=(0, 1)); P.stumpf(k, HS4, (0, f, 0), 2 * q, 2 * q, r * 2, r * 2, r * .7); w = lambda y: r * (1.24 - .42 * (y - f) / (h - f))
        lat(k, [(w(f), f + .02), (w(h * .56), h * .56)], ZI, 8, ph=PI / 8, cap=False); lat(k, [(w(h * .56) + .012, h * .56), (w(h * .68) + .012, h * .68)], T, 8, ph=PI / 8, cap=False); lat(k, [(w(h * .68) + .012, h * .68), (w(h * .76) + .012, h * .76)], TK2, 8, ph=PI / 8, cap=False); lat(k, [(w(h * .76), h * .76), (w(h), h - .1), (r * 1.06, h - .03), (r * 1.06, h + .04), (r * .66, h + .04)], [ZI2, RUSS, RUSS, RUSS], 8, ph=PI / 8, cap=DU)
        for i in range(8):
            with dreh(k, i * TAU / 8): y = h * .72; stern(k, (0, y, (w(y) + .012) * math.cos(PI / 8) + .006), min(r * .27, h * .036), WE)
        bx(k, EI2, (0, .1, q), (q * .95, f * .55, .04), ohne=(0, 3)); bx(k, EMBER, (0, .13, q + .02), (q * .55, f * .26, .03), m='g', ohne=(0, 3)); k.mark('smoke', (0, h + .12, 0))
def rad(k, p, r, w=.05, c=KR):
    """Speichenrad, Achse entlang x"""
    x, y, z = p; lat(k, [(r * .8, -w / 2), (r, -w / 2), (r, w / 2), (r * .8, w / 2), (r * .8, -w / 2)], [EI2, EI, EI2, EI2], 9, p, rz=-PI / 2, cap=False); [k.beam(c, (x, y - math.cos(a) * r * .9, z - math.sin(a) * r * .9), (x, y + math.cos(a) * r * .9, z + math.sin(a) * r * .9), w * .7, w * .7, 0, m=mt(c)) for a in (0, PI / 3, -PI / 3)]
def kessel(k, p, ry=0, s=1.):
    """Stehender Dampfkessel mit Messingbändern und Kegelhaube, daneben Schwungrad auf Bock"""
    with k.at(p, ry, s):
        lat(k, [(.25, 0), (.25, .1), (.2, .13)], [HS3, HS4], 8, (-.06, 0, 0), PI / 8, cap=False); lat(k, [(.18, .12), (.19, .3), (.196, .3), (.196, .42), (.19, .42), (.18, .62), (.14, .72)], [EI, T, T, T, EI, EI2], 10, (-.06, 0, 0), cap=EI2); lat(k, [(.15, .71), (.03, .98), (.03, 1.14), (.05, 1.17), (.05, 1.2)], [TK, EI2, EI2, EI2], 8, (-.06, 0, 0), PI / 8, cap=DU); [lat(k, [(.197, y), (.197, y + .025)], ME, 10, (-.06, 0, 0), cap=False) for y in (.18, .55)]
        bx(k, EI2, (-.06, .15, .18), (.17, .14, .04), ohne=(0, 3)); bx(k, EMBER, (-.06, .18, .2), (.1, .07, .03), m='g', ohne=(0, 3)); [k.beam(HO2, (.26, 0, z), (.26, .36, 0), .05, .05, 0) for z in (.16, -.16)]; rad(k, (.21, .36, 0), .22, .045, T); k.rod(EI, (.1, .36, 0), (.3, .36, 0), .02, 5); k.rod(EI, (.06, .6, 0), (.21, .5, .02), .016, 4)
def lampe(k, p, ry=0, h=1.3):
    """Zweiarmige Hängelampe: Eisenmast mit Kachelring und Kegelspitze, zwei Messingampeln"""
    with k.at(p, ry):
        lat(k, [(.12, 0), (.1, .14), (.045, .19)], [HS3, HS4], 8, ph=PI / 8, cap=False); k.rod(EI2, (0, .17, 0), (0, h, 0), .03, 6, .8); lat(k, [(.042, h * .42), (.042, h * .56)], T, 6, cap=False); lat(k, [(.06, h - .01), (0, h + .15)], TK, 8, ph=PI / 8, cap=False)
        for e in (1, -1): k.tube(EI, [(0, h - .24, 0), (e * .13, h - .08, 0), (e * .24, h - .1, 0), (e * .24, h - .2, 0)], .013, 3); lat(k, [(.02, -.02), (.06, -.07), (.015, -.16)], [T, ME], 6, (e * .24, h - .18, 0), cap=False); k.ball(0xfff0c0, (e * .24, h - .275, 0), .046, 0, m='g')
# Plätze: licht = Steinlaternen (x, z[, Größe]) · kuebel = Fayencekübel (x, z[, Größe]) · schnur = (a, b, Höhe, Anzahl) · schlot = (x, z, Höhe, r) · kessel = (x, z, Drehung, Größe) · bogen = Hängelampen (x, z, Drehung)
L4 = {
    'hall_2_64': dict(licht=[(.62, -.05, 1.1), (-.62, -.05, 1.1), (1.06, 2.74, 1.1), (-1.06, 2.74, 1.1)], kuebel=[(1.05, 1.75), (-1.05, 2.05)]),
    'fhome_64_0': dict(licht=[(.45, 1.2, .8)], kuebel=[(-1.0, .15)]), 'fhome_64_0_b': dict(licht=[(.1, 1.2, .8)], kuebel=[(1.1, -.45, .9)]), 'fhome_64_0_c': dict(licht=[(.35, 1.15, .8)], kuebel=[(-.75, .5)]),
    'fhome_64_1': dict(licht=[(.35, .85, .8)], kuebel=[(-.6, .05, .8)]), 'fhome_64_1_b': dict(licht=[(.1, 1.2, .8)], kuebel=[(1.15, -.1, .8)]), 'fhome_64_1_c': dict(licht=[(0, 1.2, .8)], kuebel=[(.4, .15, .8)]),
    'fhome_64_2': dict(licht=[(.32, 1.2, .8), (-.75, 1.15, .8)], kuebel=[(1.05, .6)]), 'fhome_64_2_b': dict(licht=[(-.7, 1.2, .8)], kuebel=[(-.75, .45, .8)]), 'fhome_64_2_c': dict(licht=[(.5, 1.25, .8), (-.5, 1.25, .8)]),
    'n64_barracks_1': dict(licht=[(.95, 1.95), (-.35, 1.95)]), 'n64_market_1': dict(licht=[(.75, -.35), (-.75, -.35)], schnur=[((-.85, 2.05), (.85, 2.05), 1.15, 5)]), 'n64_range_1': dict(licht=[(.85, 2.0), (-.65, -1.0)]),
    'n64_stable_1': dict(licht=[(.6, 1.7), (-.7, 1.85)]), 'n64_temple_1': dict(licht=[(.45, 1.85), (-.45, 1.85)], kuebel=[(.62, -.05), (-.62, -.05)]), 'n64_know_0': dict(licht=[(.62, 1.25, .8)], kuebel=[(1.15, .35, .9)]),
    'n64_castle_0': dict(licht=[(1.02, 2.82), (-1.02, 2.82)]), 'n64_siege_0': dict(licht=[(.85, 2.0), (-1.6, 1.9)]), 'n64_arms_0': dict(licht=[(-.25, 1.25, .8)]), 'n64_tower_0': dict(licht=[(-.4, 1.15, .8)]), 'n64_tower_1': dict(licht=[(-.2, 1.25, .8)])}
L5 = {
    'hall_2_64': dict(schlot=[(-2.7, -1.5, 4.0, .15)], kessel=[(1.52, 1.75, 0, .8)], bogen=[(-1.65, 2.75, 0), (1.65, 2.75, 0)]),
    'fhome_64_0': dict(schlot=[(1.25, .05, 2.2, .09)], bogen=[(-1.2, .75, PI / 2)]), 'fhome_64_0_b': dict(schlot=[(.6, -1.2, 2.2, .09)], bogen=[(-1.25, .85, PI / 2)]), 'fhome_64_0_c': dict(schlot=[(.75, -1.1, 2.3, .09)], bogen=[(-1.1, 1.1, 0)]),
    'fhome_64_1': dict(schlot=[(-1.25, .0, 2.5, .09)], bogen=[(1.0, 1.15, 0)]), 'fhome_64_1_b': dict(schlot=[(.65, -1.25, 2.4, .09)], bogen=[(1.15, 1.15, 0)]), 'fhome_64_1_c': dict(schlot=[(.5, -1.2, 2.3, .09)], bogen=[(1.2, .3, PI / 2)]),
    'fhome_64_2': dict(schlot=[(1.32, .2, 2.8, .1)], bogen=[(-1.25, 1.0, PI / 2)]), 'fhome_64_2_b': dict(schlot=[(1.1, -1.05, 2.8, .1)], bogen=[(1.2, .95, PI / 2)]), 'fhome_64_2_c': dict(schlot=[(1.32, .6, 2.7, .08)], bogen=[(-1.2, 1.05, PI / 2)]),
    'n64_barracks_1': dict(schlot=[(1.98, -.6, 3.2, .13)], kessel=[(1.42, -.42, 0, .7)]), 'n64_market_1': dict(schlot=[(-2.02, -.7, 3.0, .12)], bogen=[(.0, 1.9, 0)]), 'n64_range_1': dict(schlot=[(-.65, -1.95, 3.1, .13)], kessel=[(1.8, -.45, 0, .7)]),
    'n64_stable_1': dict(schlot=[(-1.0, -.7, 3.2, .13)], bogen=[(1.5, 1.85, 0)]), 'n64_temple_1': dict(schlot=[(-1.75, -1.75, 3.0, .12)], kessel=[(1.75, -1.75, 0, .7)]), 'n64_know_0': dict(schlot=[(-1.1, .25, 2.6, .09)], bogen=[(-1.2, .85, PI / 2)]),
    'n64_castle_0': dict(schlot=[(-1.55, -2.78, 3.6, .11), (0, -2.78, 3.6, .11)], bogen=[(1.5, 2.82, 0), (-1.5, 2.82, 0)]), 'n64_siege_0': dict(schlot=[(1.05, -1.4, 3.2, .13)], kessel=[(2.0, .55, PI / 2, .7)]), 'n64_arms_0': dict(schlot=[(-1.2, .3, 2.5, .09)], bogen=[(1.2, .6, PI / 2)]),
    'n64_tower_0': dict(bogen=[(-1.2, -.6, 0), (1.2, -.2, 0)]), 'n64_tower_1': dict(bogen=[(-1.2, .3, PI / 2), (1.25, .3, PI / 2)])}
def bau(q):
    def g(k):
        k.ao = .9; k.aos = .6
        for a in q.get('licht', ()): leuchte(k, (a[0], 0, a[1]), *a[2:])
        for a in q.get('kuebel', ()): kuebel(k, (a[0], 0, a[1]), *a[2:])
        for a, b, h, n in q.get('schnur', ()): tuchschnur(k, a, b, h, n)
        for x, z, h, r in q.get('schlot', ()): schlot(k, (x, 0, z), h, r)
        for x, z, ry, s in q.get('kessel', ()): kessel(k, (x, 0, z), ry, s)
        for x, z, ry in q.get('bogen', ()): lampe(k, (x, 0, z), ry)
    return g
ALL = {**{'l4_' + n: bau(q) for n, q in L4.items()}, **{'l5_' + n: bau(q) for n, q in L5.items()}}
