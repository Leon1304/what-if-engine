# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 53 Zwerge (Gruppe l53): Runenleuchten aus Granit, kleine Ahnenstatuen, Bannerketten · eckige Schlote (Granitfuß, genieteter Eisenschacht, Eisenbänder),
# liegende Eisenkessel auf Granit mit Feuertür und Schwungrad, Grubenlampen am Eisengalgen. Jedes Teil steht frei an einem festen Platz, nichts sitzt auf Dächern oder in Wänden.
from annex import *
import zwerge as P
from zwerge import GR, GR2, GR3, GR4, EIS, EIS2, STA, GLD, RUN, FEN, DU, bx, perle, rune, zeichen53
from schlank import stange
from mathutils import Matrix
def leuchte(k, p, s=1.):
    """Runenleuchte: Granitpfeiler mit Rune, Eisenkäfig mit Licht, Dach in Spielerfarbe"""
    with k.at(p, 0, s):
        bx(k, GR4, (0, 0, 0), (.27, .07, .27)); stumpf(k, GR, (0, .07, 0), .2, .2, .15, .15, .45); bx(k, GR3, (0, .52, 0), (.22, .06, .22), ohne=())
        for i in range(4): k.st.append(k.st[-1] @ Matrix.Rotation(i * PI / 2, 4, 'Y') @ Matrix.Translation((0, .3, .093)) @ Matrix.Rotation(-.055, 4, 'X')); rune(k, i, .2); k.st.pop()
        bx(k, FEN, (0, .58, 0), (.11, .15, .11), m='g'); [bx(k, EIS2, (a * .075, .58, b * .075), (.025, .16, .025)) for a in (1, -1) for b in (1, -1)]; stumpf(k, T, (0, .74, 0), .25, .25, .1, .1, .1); bx(k, PLA, (0, .72, 0), (.26, .025, .26), ohne=()); stumpf(k, GLD, (0, .84, 0), .08, .08, .02, .02, .07)
PLA = P.PLD; stumpf = P.stumpf
def schlot(k, p, h, r=.16):
    """Eckiger Schlot: Granitfuß, Eisenschacht mit Nieten und Bändern, Band in Spielerfarbe, Kragen"""
    with k.at(p):
        q = r * 2.3; bx(k, GR4, (0, 0, 0), (q * 1.16, .09, q * 1.16)); f = h * .34; stumpf(k, GR, (0, .09, 0), q * 1.06, q * 1.06, q * .92, q * .92, f - .09); bx(k, GR3, (0, f, 0), (q * 1.06, .08, q * 1.06), ohne=()); stumpf(k, EIS2, (0, f + .08, 0), q * .74, q * .74, q * .56, q * .56, h - f - .08); w = lambda y: q * (.74 - .18 * (y - f - .08) / (h - f - .08))
        for y, b, c in ((f + .3, .05, EIS), (h * .62, .16, T), (h * .82, .05, EIS)): bx(k, c, (0, y, 0), (w(y) + .035, b, w(y) + .035), ohne=()); c is T or [perle(k, STA, (e * w(y) * .3, y + b / 2, s * (w(y) / 2 + .022)), .014) for e in (1, -1) for s in (1, -1)]
        for i in range(4): k.st.append(k.st[-1] @ Matrix.Rotation(i * PI / 2, 4, 'Y') @ Matrix.Translation((0, f * .58, q * .5 + .004)) @ Matrix.Rotation(-.04, 4, 'X')); rune(k, i + 1, min(.26, r * 1.7)); k.st.pop()
        bx(k, EIS, (0, h, 0), (q * .8, .07, q * .8), ohne=()); bx(k, EIS2, (0, h + .07, 0), (q * .6, .09, q * .6)); P.qz(k, 0x17130f, (0, h + .162, 0), (q * .46, q * .46)); k.mark('smoke', (0, h + .22, 0))
def kessel(k, p, ry=0, s=1.):
    """Liegender Eisenkessel auf Granitblöcken: Nietbänder, Feuertür mit Glut, Dom, Rohr, Schwungrad an der Seite"""
    with k.at(p, ry, s):
        [stumpf(k, GR, (0, 0, z), .4, .15, .32, .12, .17) for z in (-.2, .2)]; P.lat(k, [(.12, -.35), (.19, -.31), (.19, .31), (.14, .35)], [EIS2, EIS, EIS2], 8, (0, .3, 0), PI / 8, rx=PI / 2, cap=EIS2); [P.lat(k, [(.198, z), (.198, z + .04)], c, 8, (0, .3, 0), PI / 8, rx=PI / 2, cap=False) for z, c in ((-.25, GLD), (-.06, T), (-.02, T), (.02, T), (.21, GLD))]
        bx(k, GR3, (0, .17, .345), (.2, .2, .03), ohne=(3,)); P.fl(k, [(-.07, .2, .365), (.07, .2, .365), (.055, .33, .365), (-.055, .33, .365)], EMBER, 'g', 0); [bx(k, EIS2, (x, .2, .368), (.014, .13, .012), ohne=()) for x in (-.03, .03)]; bx(k, EIS2, (0, .47, -.02), (.16, .1, .16)); stumpf(k, GLD, (0, .57, -.02), .16, .16, .06, .06, .07); stange(k, EIS2, (0, .46, -.22), (0, .78, -.22), .035, 6, 1.); bx(k, GLD, (0, .76, -.22), (.1, .04, .1), ohne=())
def lampe(k, p, h=1.3, ry=0):
    """Grubenlampe am genieteten Eisengalgen auf Granitfuß"""
    with k.at(p, ry): stumpf(k, GR, (0, 0, 0), .24, .24, .17, .17, .14); k.beam(EIS2, (0, .12, 0), (0, h, 0), .06, .06, 0); k.beam(EIS2, (-.05, h - .02, 0), (.32, h - .02, 0), .05, .05, 0); k.beam(EIS, (.02, h - .3, 0), (.2, h - .05, 0), .035, .035, 0); bx(k, T, (0, h * .5, 0), (.085, .2, .085), ohne=()); bx(k, GLD, (0, h, 0), (.09, .05, .09), ohne=()); stumpf(k, EIS2, (.26, h - .15, 0), .16, .16, .05, .05, .09); bx(k, 0xfff0c0, (.26, h - .28, 0), (.09, .13, .09), m='g', ohne=()); bx(k, EIS2, (.26, h - .305, 0), (.12, .03, .12), ohne=())
def bannerkette(k, a, b, h=1.15, n=5):
    """Zwei Granitpfosten mit Eisenkette, daran eckige Banner in Spielerfarbe"""
    (x0, z0), (x1, z1) = a, b
    for x, z in (a, b): stumpf(k, GR2, (x, 0, z), .2, .2, .12, .12, h); bx(k, GLD, (x, h, z), (.15, .05, .15), ohne=())
    q = lambda t: (x0 + (x1 - x0) * t, h - .08 - .5 * t * (1 - t), z0 + (z1 - z0) * t); m = 2 * n; [k.rod(EIS2, q(i / m), q((i + 1) / m), .014, 4) for i in range(m)]; L = math.dist(a, b); u, w = (x1 - x0) / L, (z1 - z0) / L
    for i in range(n):
        x, y, z = q((i + .5) / n); d = L / n * .3; c = T if i % 2 == 0 else 0xe2dccb; P.two(k, [(x - u * d, y, z - w * d), (x + u * d, y, z + w * d), (x + u * d, y - .26, z + w * d), (x + u * d * .33, y - .26, z + w * d * .33), (x + u * d * .33, y - .2, z + w * d * .33), (x - u * d * .33, y - .2, z - w * d * .33), (x - u * d * .33, y - .26, z - w * d * .33), (x - u * d, y - .26, z - w * d)], [(0, 1, 2, 3, 4, 5, 6, 7)], c, P.mt(c))
# Plätze: licht = Runenleuchten (x, z[, Größe]) · bild = Statuen, stein = Runensteine (x, z, Höhe) · schnur = (a, b, Höhe, Anzahl) · schlot = (x, z, Höhe, r) · kessel = (x, z, Drehung, Größe) · bogen = (x, z, Drehung)
L4 = {
    'hall_2_53': dict(licht=[(.72, 2.2), (-.75, 2.25)], schnur=[((-.6, 2.82), (.6, 2.82), 1.2, 5)]),
    'fhome_53_0': dict(licht=[(-.55, .95, .75), (.86, .98, .75)]), 'fhome_53_0_b': dict(licht=[(-.75, .72, .75), (.5, 1.26, .75)]), 'fhome_53_0_c': dict(licht=[(-.75, .85, .75), (.2, 1.2, .75)]),
    'fhome_53_1': dict(licht=[(-.55, .75, .75), (.46, 1.25, .75)]), 'fhome_53_1_b': dict(licht=[(-.1, .6, .75), (.4, 1.15, .75)]), 'fhome_53_1_c': dict(licht=[(-.85, .55, .75), (.3, 1.2, .75)]),
    'fhome_53_2': dict(licht=[(-.72, .85, .75), (.35, 1.13, .75)]), 'fhome_53_2_b': dict(licht=[(0, .85, .75)]), 'fhome_53_2_c': dict(licht=[(-.85, .75, .75), (.1, 1.2, .75)]),
    'n53_barracks_1': dict(licht=[(.72, 1.6), (-.85, 1.6)], stein=[(1.35, .55, .9)]), 'n53_market_1': dict(licht=[(.6, -.1), (-.6, -.1)], schnur=[((-.7, 2.12), (.7, 2.12), 1.1, 5)]), 'n53_range_1': dict(licht=[(-.3, 1.75), (.95, 1.75)]),
    'n53_stable_1': dict(licht=[(-.65, .1), (-.55, 1.8)]), 'n53_temple_1': dict(licht=[(.62, 1.8), (-.62, 1.8)], stein=[(1.95, .9, .95)]), 'n53_know_0': dict(licht=[(.05, 1.2), (-1.0, .75, .85)]), 'n53_castle_0': dict(licht=[(1.5, 2.72), (-1.5, 2.72)]),
    'n53_siege_0': dict(licht=[(.3, 1.85), (-1.1, .2)]), 'n53_arms_0': dict(licht=[(-.1, 1.2, .85)]), 'n53_tower_0': dict(licht=[(-.55, .95, .85), (.0, 1.25, .85)]), 'n53_tower_1': dict(licht=[(-.5, 1.1, .85), (.2, 1.2, .85)])}
L5 = {
    'hall_2_53': dict(schlot=[(2.7, -1.3, 4.0, .16)], kessel=[(-2.52, -1.1, .0, 1.)], bogen=[(-2.72, .82, 0), (1.35, 2.35, PI)]),
    'fhome_53_0': dict(schlot=[(.9, -1.15, 1.9, .11)], kessel=[(-1.05, .4, .2, .6)]), 'fhome_53_0_b': dict(schlot=[(.95, -.15, 1.9, .11)], kessel=[(1.1, 1.0, -.3, .6)]), 'fhome_53_0_c': dict(schlot=[(.8, -1.15, 1.9, .11)], kessel=[(1.05, -.6, .2, .6)]),
    'fhome_53_1': dict(schlot=[(-.94, .75, 2.1, .1)], bogen=[(1.26, .82, PI)]), 'fhome_53_1_b': dict(schlot=[(.05, -1.3, 2.2, .1)], bogen=[(-1.3, .75, 0)]), 'fhome_53_1_c': dict(schlot=[(1.15, -.35, 2.2, .11)], kessel=[(1.17, .95, -.4, .6)]),
    'fhome_53_2': dict(schlot=[(1.22, .28, 2.6, .1)], bogen=[(-.3, 1.2, 0)]), 'fhome_53_2_b': dict(schlot=[(0, -1.3, 2.5, .08)], bogen=[(.75, .85, PI)]), 'fhome_53_2_c': dict(schlot=[(.86, -1.2, 2.4, .1)], bogen=[(1.3, .9, PI)]),
    'n53_barracks_1': dict(schlot=[(-1.3, -1.96, 2.8, .14)], kessel=[(1.75, .02, 0, .8)], bogen=[(2.05, 1.42, PI)]), 'n53_market_1': dict(schlot=[(-1.7, -.06, 2.8, .12)], bogen=[(2.0, 1.1, PI)]), 'n53_range_1': dict(schlot=[(-1.98, -.14, 3.0, .13)], kessel=[(-1.3, -.05, 0, .8)]),
    'n53_stable_1': dict(schlot=[(1.72, -.05, 2.6, .13)], kessel=[(1.55, .5, .3, .8)]), 'n53_temple_1': dict(schlot=[(-1.94, -1.4, 3.0, .13)], kessel=[(-1.86, .86, 0, .85)]), 'n53_know_0': dict(schlot=[(-1.2, .35, 2.4, .1)], bogen=[(1.2, .25, PI)]),
    'n53_castle_0': dict(schlot=[(-.58, -2.82, 3.2, .11), (.46, -2.84, 3.2, .1)], bogen=[(2.84, 1.2, PI / 2), (-2.84, 1.2, PI / 2)]), 'n53_siege_0': dict(schlot=[(2.02, .06, 2.7, .13)], kessel=[(-.1, .45, .2, .7)], bogen=[(-1.9, 1.35, 0)]), 'n53_arms_0': dict(schlot=[(1.02, -1.0, 2.4, .11)], kessel=[(-1.25, .1, .1, .6)]),
    'n53_tower_0': dict(schlot=[(-1.1, -.42, 2.0, .11)], bogen=[(1.3, .3, PI)]), 'n53_tower_1': dict(schlot=[(-1.18, -.86, 2.4, .11)], bogen=[(1.3, .3, PI)])}
def bau(q):
    def g(k):
        k.ao = .9; k.aos = .6
        for a in q.get('licht', ()): leuchte(k, (a[0], 0, a[1]), *a[2:])
        for x, z, h in q.get('bild', ()): P.statue(k, (x, 0, z), h, 0, 'axt')
        for x, z, h in q.get('stein', ()): P.runenstein(k, (x, 0, z), h, 0, 1)
        for a, b, h, n in q.get('schnur', ()): bannerkette(k, a, b, h, n)
        for x, z, h, r in q.get('schlot', ()): schlot(k, (x, 0, z), h, r)
        for x, z, ry, s in q.get('kessel', ()): kessel(k, (x, 0, z), ry, s)
        for x, z, ry in q.get('bogen', ()): lampe(k, (x, 0, z), 1.3, ry)
    return g
ALL = {**{'l4_' + n: bau(q) for n, q in L4.items()}, **{'l5_' + n: bau(q) for n, q in L5.items()}}
