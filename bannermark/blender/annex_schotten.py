# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 25 Schotten (Gruppe l25), Mechanik in neuvolk.anbau: Laternen auf Sandsteinpfeilern, Ecktürmchen mit Kegelhelm, Tartanwimpel,
# verputzte Schlote mit Steinkranz und Farbring, Werkstätten aus Feldstein mit Sprossenfenstern und Glasdach (Brennereien und Webereien).
from annex import *
import schotten as P
from neuvolk import anbau
def licht25(k, p, s=1.):
    with k.at(p, 0, s): k.box(P.FS2, (0, 0, 0), (.22, .1, .22), b=0); P.stumpf(k, P.SST, (0, .1, 0), .14, .14, .1, .1, .4); k.box(P.SST2, (0, .5, 0), (.17, .04, .17), b=0); k.box(GLOW, (0, .54, 0), (.1, .15, .1), b=0, m='g'); [k.box(P.IRON, (a * .056, .54, b * .056), (.02, .16, .02), b=0) for a in (1, -1) for b in (1, -1)]; P.stumpf(k, T, (0, .7, 0), .18, .18, .02, .02, .13); k.ball(GOLD, (0, .85, 0), .025, 0)
def esse25(k, p, h, r=.16, rauch=True, n=9):
    with k.at(p):
        k.box(P.FS2, (0, 0, 0), (r * 3, h * .07, r * 3), b=0); q = lambda y: r * (1.25 - .4 * (y - .07) / .83); P.lat(k, [(q(y), h * y) for y in (.07, .3, .6, .9)], [P.FS, P.HARL, P.HARL], 9, cap=False)
        [P.lat(k, [(q(y) + .012, h * y), (q(y + b) + .012, h * (y + b))], c, 9, cap=False) for y, b, c in ((.29, .02, P.SST), (.52, .06, T), (.6, .012, P.GRU), (.74, .012, P.SST))]
        P.lat(k, [(r * 1.05, h * .87), (r * 1.3, h * .91), (r * 1.3, h * .95), (r * .95, h)], [P.SST2, P.SST, P.SST], 9, cap=0x17120f); rauch and k.mark('smoke', (0, h + .06, 0))
def werk25(k, w, d, h): P.feld(k, (0, 0, 0), w, h, d, 0, .05, .0, (0, 1, 3), s=1.3); P.tuer(k, (-w * .24 if w > .8 else 0, 0, d / 2), 0, .26, min(.5, h * .72), T); w > .8 and P.fen(k, (w * .22, h * .35, d / 2), 0, .24, .26); P.fen(k, (w / 2, h * .35, 0), PI / 2, .24, .26); P.fen(k, (-w / 2, h * .35, 0), -PI / 2, .24, .26); k.box(P.SST, (0, h - .03, 0), (w + .08, .05, d + .08), b=0); glasdach(k, (0, h, 0), w + .14, d + .12, .3, max(3, round(w / .3)), 0, 0x3a4a42)
def turm25(k, p):
    with k.at((p[0], 0, p[2])): P.rund25(k, (0, 0, 0), .38, .33, 1.05, 10, 1.1); P.kranz(k, (0, 1.05, 0), .33, .12, n=10); P.rund25(k, (0, 1.17, 0), .3, .3, .36, 10, 1.2, P.HARL2, False); [P.fen(k, (math.sin(a) * .29, 1.24, math.cos(a) * .29), a, .1, .18, True, 's') for a in (0, PI / 2, -PI / 2)]; P.helm25(k, (0, 1.53, 0), .4, .66, 10); P.fen(k, (0, .55, .35), 0, .08, .2, True, 's')
def k4h25(k, B):
    """Tartanbahnen an einer Leine zwischen zwei Masten vor dem Haus"""
    w = B.w; Q = [(s * w * .5, w * .9) for s in (1, -1)]
    if not all(frei(B, *q, .08) for q in Q): return
    [k.rod(P.HO2, (q[0], 0, q[1]), (q[0], 1.15, q[1]), .025, 5) for q in Q]; (x1, z), (x0, _) = Q; f = lambda t: (x0 + (x1 - x0) * t, 1.12 - .3 * 2 * t * (1 - t), z); k.tube(ROPE, [f(i / 6) for i in range(7)], .009, 3)
    for i in range(5): a, b = f((i + .16) / 5), f((i + .84) / 5); P.karo(k, ((a[0], a[1] - .24, z), (b[0], b[1] - .24, z), b, a), 1, 1, .005) if i % 2 == 0 else two(k, [a, b, ((a[0] + b[0]) / 2, a[1] - .24, z)], [(0, 1, 2)], T, 't')
ALL = anbau(25, P, dict(w=P.HARL, z=P.SST, d=(P.SCHI['c'], P.SCHI['c2']), s=P.SST2, m=P.HO), turm25, dict(turm=(2.6, -2.47), licht=[(1.35, 2.78), (.62, 2.92)], wimpel=(1.95, 2.8), schlot=(1.6, -2.75), werk=(2.13, 1.0, .58, .6), tank=(1.3, -2.0)), licht25, esse25, werk25, k4h=k4h25,
            ohne_dach=('n25_temple_1', 'n25_market_1', 'n25_know_0', 'n25_tower_1', 'n25_tower_0'))
