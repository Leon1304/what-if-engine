# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 54 Khmer (Gruppe l54): Steinlaternen als Lotuspfeiler, Schnüre mit Seidenlaternen, Ehrenschirme · Schlote auf Lateritfuß mit Lotusblattkranz und Lotuskrone,
# liegende Kupferkessel auf Sandsteinblöcken, Bogenlampen am Nagabogen. Jedes Teil steht frei an einem festen Platz, nichts sitzt auf Dächern oder in Wänden.
from annex import *
import khmer as P
from khmer import LTR, LTR2, LTR3, LTRD, SST, SST2, SST3, SSTD, TEK, TEK2, TEKD, GOL, GOL2, KRE, bx, lat, mt
KUP, KUP2, EIS_, BRICK, BRICK2, NACHT = 0xb8703f, 0x96562f, 0x3f464b, 0xb4643f, 0xa05636, 0x17120f
def blaetter(k, r, y, h, n, c, neig=.35, ph=0.):
    """Kranz aus Lotusblättern"""
    for i in range(n):
        a = i / n * TAU + ph; q = lambda d, rr, yy: (math.sin(a + d) * rr, yy, math.cos(a + d) * rr); w = PI / n * .92; two(k, [q(-w, r, y), q(w, r, y), q(w * .75, r + h * neig * .6, y + h * .6), q(0, r + h * neig, y + h), q(-w * .75, r + h * neig * .6, y + h * .6)], [(0, 1, 2, 3, 4)], c, mt(c))
def leuchte(k, p, s=1.):
    """Lotuspfeiler: Lateritsockel, Sandsteinschaft mit Seidentuch, leuchtende Knospe zwischen Steinblättern"""
    with k.at(p, 0, s):
        bx(k, LTR, (0, 0, 0), (.27, .08, .27)); bx(k, LTR3, (0, .08, 0), (.2, .06, .2)); lat(k, [(.075, .14), (.058, .22), (.062, .58)], [SST2, SST], 6, cap=False); lat(k, [(.074, .3), (.074, .44)], T, 6, cap=False)
        lat(k, [(.07, .575), (.125, .62)], SST3, 6, cap=SST3); lat(k, [(.06, .62), (.085, .69), (.055, .78)], GLOW, 6, cap=False, m='g'); blaetter(k, .1, .61, .1, 6, SST, .1, PI / 6); lat(k, [(.125, .765), (.125, .787), (.05, .86), (0, .95)], [T, SST3, SST2], 6, cap=False)
def schnur(k, a, b, h=1.15, n=5):
    """Zwei Teakmasten mit Lotusknospe, dazwischen Seidenlaternen am Seil"""
    (x0, z0), (x1, z1) = a, b
    for x, z in (a, b): bx(k, SST2, (x, 0, z), (.18, .09, .18)); k.rod(TEKD, (x, .06, z), (x, h, z), .028, 6); lat(k, [(.03, h), (.05, h + .05), (.02, h + .12), (0, h + .15)], GOL, 6, (x, 0, z)); k.cyl(T, (x, h * .55, z), .036, .12, 6, 1, m='t')
    q = lambda t: (x0 + (x1 - x0) * t, h - .04 - .55 * t * (1 - t), z0 + (z1 - z0) * t); m = n + 1; k.tube(0x8a7350, [q(i / m) for i in range(m + 1)], .009, 3)
    for i in range(n):
        x, y, z = q((i + 1) / m); c = T if i % 2 == 0 else KRE; lat(k, [(.03, y - .05), (.072, y - .1), (.06, y - .18), (.025, y - .22)], c, 6, (x, 0, z), cap=GOL); lat(k, [(.045, y - .055), (0, y - .015)], GOL, 6, (x, 0, z), cap=False); k.box(GLOW, (x, y - .245, z), (.026, .03, .026), b=0, m='g')
def schlot(k, p, h, r=.16):
    """Schlot: Lateritfuß, Ziegelschacht mit Sandsteinringen, Band in Spielerfarbe, oben ein Lotuskelch"""
    with k.at(p):
        f = h * .24; bx(k, LTRD, (0, 0, 0), (r * 2.9, .07, r * 2.9)); [bx(k, c, (0, y0, 0), (r * w, f * .5, r * w)) for y0, w, c in ((.07, 2.6, LTR), (.07 + f * .5, 2.3, LTR3))]; bx(k, SST3, (0, .07 + f, 0), (r * 2.55, .05, r * 2.55)); y0 = .12 + f; R = lambda y: r * (1.0 - .32 * (y - y0) / (h - y0))
        n = 4; [lat(k, [(R(y0 + (h - y0) * i / n), y0 + (h - y0) * i / n), (R(y0 + (h - y0) * (i + 1) / n), y0 + (h - y0) * (i + 1) / n)], (BRICK, BRICK2)[i % 2], 8, cap=False) for i in range(n)]
        for y, b, c, o in ((y0 + (h - y0) * .5, .15, T, .014), (y0 + (h - y0) * .5 - .035, .035, GOL, .02), (y0 + (h - y0) * .5 + .15, .035, GOL, .02)): lat(k, [(R(y) + o, y), (R(y + b) + o, y + b), (R(y + b) - .01, y + b + .012)], c, 8, cap=False)
        w = R(h); lat(k, [(w, h - .05), (w * 1.5, h + .02), (w * 1.5, h + .06), (w * 1.05, h + .1)], [SST2, SST3, SST], 8, cap=NACHT); blaetter(k, w * 1.42, h - .015, r * .9, 8, SST3, .3); k.mark('smoke', (0, h + .2, 0))
def kessel(k, p, ry=0, s=1.):
    """Liegender Kupferkessel auf Sandsteinblöcken: Messingbänder, Feuertür, Dom als Lotusknospe, Rohr, Schwungrad"""
    with k.at(p, ry, s):
        [bx(k, SST2, (0, 0, z), (.4, .18, .13)) for z in (-.2, .2)]; lat(k, [(.12, -.35), (.19, -.31), (.19, .31), (.14, .35)], [KUP2, KUP, KUP2], 9, (0, .32, 0), rx=PI / 2, cap=KUP2); [lat(k, [(.199, z), (.199, z + b)], c, 9, (0, .32, 0), rx=PI / 2, cap=False) for z, b, c in ((-.27, .04, GOL), (-.07, .14, T), (.23, .04, GOL))]
        bx(k, EIS_, (0, .19, .35), (.2, .2, .03)); k.box(EMBER, (0, .23, .367), (.13, .1, .01), b=0, m='g'); [bx(k, EIS_, (x, .23, .374), (.014, .1, .01)) for x in (-.035, 0, .035)]
        lat(k, [(.08, .48), (.1, .55), (.05, .64), (0, .7)], [GOL2, GOL, GOL], 7, (0, 0, .04)); k.rod(EIS_, (0, .46, -.2), (0, .84, -.2), .034, 6); lat(k, [(.034, .82), (.06, .88)], GOL, 6, (0, 0, -.2), cap=NACHT); k.rod(EIS_, (.17, .34, -.02), (.29, .34, -.02), .02, 5)
        O = [(.26, .34 + math.cos(i / 8 * TAU) * .2, -.02 + math.sin(i / 8 * TAU) * .2) for i in range(8)]; [k.beam(EIS_, O[i], O[(i + 1) % 8], .035, .035, 0) for i in range(8)]; [k.beam(GOL2, O[i], O[i + 4], .018, .018, 0) for i in (0, 2)]
def lampe(k, p, ry=0, h=1.3):
    """Bogenlampe: Eisenmast auf Lateritfuß, der Arm läuft in einen vergoldeten Nagakopf aus, daran die Glaskugel"""
    with k.at(p, ry):
        bx(k, LTR, (0, 0, 0), (.22, .1, .22)); bx(k, SST3, (0, .1, 0), (.16, .04, .16)); k.tube(EIS_, [(0, .13, 0), (0, h * .8, 0), (.05, h * .97, 0), (.17, h + .02, 0), (.28, h - .05, 0)], [.03, .026, .024, .022, .02], 4); lat(k, [(.04, h * .4), (.04, h * .4 + .17)], T, 6, cap=False); [lat(k, [(.044, y), (.044, y + .025)], GOL, 6, cap=False) for y in (h * .4 - .025, h * .4 + .17)]
        two(k, [(.24, h - .03, 0), (.35, h - .06, 0), (.4, h + .03, 0), (.35, h + .15, 0), (.27, h + .08, 0)], [(0, 1, 2, 3, 4)], GOL); k.rod(EIS_, (.29, h - .05, 0), (.29, h - .14, 0), .008, 3); lat(k, [(.07, h - .17), (.02, h - .12)], GOL, 7, (.29, 0, 0), cap=False); k.ball(0xfff0c0, (.29, h - .215, 0), (.06, .06, .06), 1, m='g')
# Plätze: licht = Lotuspfeiler (x, z[, Größe]) · schirm = Ehrenschirm (x, z, Höhe) · schnur = (a, b, Höhe, Anzahl) · schlot = (x, z, Höhe, r[, y]) · kessel = (x, z, Drehung, Größe) · bogen = (x, z, Drehung)
def paar(x, z, s=1.): return [(x, z, s), (-x, z, s)]
L4 = {
    'hall_2_54': dict(licht=paar(.42, 2.2), schnur=[((-.76, 2.84), (.76, 2.84), 1.35, 5)]),
    'fhome_54_0': dict(licht=paar(.5, 1.26, .8)), 'fhome_54_0_b': dict(licht=[(.42, 1.28, .8), (.95, 1.2, .8)]), 'fhome_54_0_c': dict(licht=[(-.7, 1.32, .8)]),
    'fhome_54_1': dict(licht=paar(.3, 1.28, .8)), 'fhome_54_1_b': dict(licht=paar(.5, 1.28, .8)), 'fhome_54_1_c': dict(licht=paar(.46, 1.0, .8)),
    'fhome_54_2': dict(licht=paar(.5, 1.28, .8)), 'fhome_54_2_b': dict(licht=paar(.5, 1.28, .8)), 'fhome_54_2_c': dict(licht=paar(.7, 1.28, .8)),
    'n54_barracks_1': dict(licht=paar(.78, 2.05)), 'n54_market_1': dict(licht=paar(1.18, 2.02), schnur=[((-.62, 2.12), (.62, 2.12), 1.55, 3)]), 'n54_range_1': dict(licht=paar(.78, 2.0)), 'n54_stable_1': dict(licht=paar(.78, 2.0)),
    'n54_temple_1': dict(licht=paar(.78, 2.04)), 'n54_know_0': dict(licht=paar(.5, 1.26, .85)), 'n54_castle_0': dict(licht=paar(.72, 1.7, .85)), 'n54_siege_0': dict(licht=paar(.78, 2.0)), 'n54_arms_0': dict(licht=[(.3, 1.24, .85)]),
    'n54_tower_0': dict(licht=paar(.5, 1.24, .85)), 'n54_tower_1': dict(licht=paar(.5, 1.24, .85))}
L5 = {
    'hall_2_54': dict(schlot=[(2.55, 1.12, 4.0, .125)], kessel=[(-2.1, 1.08, PI / 2, .55)], bogen=[(-2.8, 1.07, 0), (1.5, 1.07, PI)]),
    'fhome_54_0': dict(schlot=[(1.2, -.34, 2.0, .1)], kessel=[(1.05, .3, .1, .6)]), 'fhome_54_0_b': dict(schlot=[(1.1, -.98, 2.0, .11)], kessel=[(1.1, .56, .1, .6)]), 'fhome_54_0_c': dict(schlot=[(-.86, -.7, 2.0, .11)], bogen=[(-1.3, .4, 0)]),
    'fhome_54_1': dict(schlot=[(1.2, -.82, 2.2, .1)], kessel=[(1.1, -.2, .1, .6)]), 'fhome_54_1_b': dict(schlot=[(1.06, -1.02, 2.2, .11)], bogen=[(-1.28, .9, 0)]), 'fhome_54_1_c': dict(schlot=[(1.22, .2, 2.2, .1)], bogen=[(1.28, .94, PI)]),
    'fhome_54_2': dict(schlot=[(-1.24, .26, 2.6, .1)], bogen=[(-1.3, .94, 0)]), 'fhome_54_2_b': dict(schlot=[(-1.18, .7, 2.6, .1)], kessel=[(1.14, .54, .1, .6)]), 'fhome_54_2_c': dict(schlot=[(1.24, -.62, 2.6, .1)], bogen=[(-1.28, .94, 0)]),
    'n54_barracks_1': dict(schlot=[(-1.95, -.3, 3.0, .14)], kessel=[(-1.36, -.16, 0, .75)], bogen=[(2.05, 1.42, PI)]), 'n54_market_1': dict(schlot=[(1.96, -.62, 3.0, .14)], kessel=[(1.54, -1.62, 0, .8)]), 'n54_range_1': dict(schlot=[(2.0, -.85, 3.0, .14)], kessel=[(1.9, -.2, 0, .75)], bogen=[(-1.9, 1.53, 0)]),
    'n54_stable_1': dict(schlot=[(1.1, -1.95, 3.0, .14)], kessel=[(.3, -1.1, PI / 2, .7)], bogen=[(-2.05, 1.42, 0)]), 'n54_temple_1': dict(schlot=[(1.8, -.52, 3.2, .11, .28)], bogen=[(-1.74, 1.74, 0), (1.74, 1.74, PI)]), 'n54_know_0': dict(schlot=[(1.34, -.62, 2.4, .08)], bogen=[(1.26, .95, PI)]),
    'n54_castle_0': dict(schlot=[(-1.54, -1.78, 3.6, .13)], kessel=[(1.62, -1.54, 0, .8)], bogen=[(-1.92, 1.65, 0), (1.92, 1.65, PI)]), 'n54_siege_0': dict(schlot=[(1.65, -1.78, 3.0, .13)], kessel=[(1.84, -1.2, 0, .72)], bogen=[(2.08, 1.42, PI)]), 'n54_arms_0': dict(schlot=[(1.31, 0, 2.4, .08)], bogen=[(1.26, .6, PI)]),
    'n54_tower_0': dict(schlot=[(-.95, -1.15, 2.4, .11)], bogen=[(1.28, .8, PI)]), 'n54_tower_1': dict(schlot=[(1.0, -1.15, 2.6, .11)], bogen=[(1.28, .8, PI)])}
def bau(q):
    def g(k):
        k.ao = .9; k.aos = .6
        for a in q.get('licht', ()): leuchte(k, (a[0], 0, a[1]), *a[2:])
        for x, z, h in q.get('schirm', ()): P.schirm(k, (x, 0, z), h, .26, 3)
        for a, b, h, n in q.get('schnur', ()): schnur(k, a, b, h, n)
        for x, z, h, r, *y in q.get('schlot', ()): schlot(k, (x, y[0] if y else 0, z), h, r)
        for x, z, ry, s in q.get('kessel', ()): kessel(k, (x, 0, z), ry, s)
        for x, z, ry in q.get('bogen', ()): lampe(k, (x, 0, z), ry)
    return g
ALL = {**{'l4_' + n: bau(q) for n, q in L4.items()}, **{'l5_' + n: bau(q) for n, q in L5.items()}}
