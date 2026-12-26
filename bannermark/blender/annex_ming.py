# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 24 Chinesen (Gruppe l24), Mechanik in neuvolk.anbau: Marmorlaternen, Ecktürme mit glasiertem Dach, Laternenschnüre,
# graue Ziegelschlote mit weißen Fugen und Dächlein, Werkstätten aus Backstein mit Gitterfenstern und Glasdach.
from annex import *
import ming as P
from neuvolk import anbau
def licht24(k, p, s=1.):
    x, y, z = p; k.box(P.MARM3, (x, y, z), (.24 * s, .09 * s, .24 * s), b=0); P.lat(k, [(.05 * s, .09 * s), (.04 * s, .5 * s), (.12 * s, .56 * s)], P.MARM, 6, (x, y, z), cap=P.MARM2); k.box(GLOW, (x, y + .57 * s, z), (.11 * s, .13 * s, .11 * s), b=0, m='g'); [k.box(P.LACK, (x + a * .06 * s, y + .57 * s, z + b * .06 * s), (.022 * s, .14 * s, .022 * s), b=0) for a in (1, -1) for b in (1, -1)]; P.lat(k, [(.17 * s, .7 * s), (.07 * s, .78 * s), (0, .86 * s)], [P.GRAU['c'], P.GRAU['c2']], 4, (x, y, z), PI / 4)
def esse24(k, p, h, r=.16, rauch=True, n=9):
    with k.at(p):
        k.box(P.ZG2, (0, 0, 0), (r * 3, h * .07, r * 3), b=0); P.lat(k, [(r * 1.25, h * .07), (r * .85, h * .9)], P.ZG, 8, ph=PI / 8, cap=False); q = lambda y: r * (1.25 - .4 * (y - .07) / .83) + .012
        [P.lat(k, [(q(y), h * y), (q(y + b), h * (y + b))], c, 8, ph=PI / 8, cap=False) for y, b, c in ((.2, .012, P.KALK24), (.34, .035, T), (.5, .012, P.KALK24), (.64, .035, P.ROT24), (.78, .012, P.KALK24))]
        P.lat(k, [(r * 1.45, h * .89), (r * .95, h * .94), (r * .9, h)], [P.GRAU['c2'], P.GRAU['c']], 8, ph=PI / 8, cap=0x17120f); rauch and k.mark('smoke', (0, h + .06, 0))
def werk24(k, w, d, h): k.box(P.ZG2, (0, 0, 0), (w + .06, .1, d + .06), b=0); P.bau(k, (0, .1, 0), w, d, h - .1, 'gtg' if w > .8 else 'gt', 'f', None, P.ZG, 0, False, P.LACK, sockel=False); glasdach(k, (0, h, 0), w + .14, d + .12, .3, max(3, round(w / .3)), 0, 0x8a3a2a)
def turm24(k, p):
    with k.at((p[0], 0, p[2])): P.zm(k, (0, 0, 0), .78, .95, .78, 0, 4, .06); k.box(P.WM3, (0, .95, 0), (.76, .05, .76), b=0); [k.rod(P.LACK, (x * .26, 1.0, z * .26), (x * .26, 1.45, z * .26), .035, 5) for x in (1, -1) for z in (1, -1)]; k.box(P.JADE, (0, 1.4, 0), (.62, .07, .62), b=0); k.box(T, (0, 1.42, 0), (.635, .03, .635), b=0, m='t'); P.zd(k, (0, 1.42, 0), .58, .58, .44, .2, 0, P.GELBD, None, .22, n=2, fs=.6); P.lampion(k, (0, 1.02, 0), 1.)
def leine(k, a, b, y, n, s=.8, sag=.4):
    """Laternenschnur zwischen zwei Masten"""
    q = lambda t: (a[0] + (b[0] - a[0]) * t, y - sag * 4 * t * (1 - t) * .5, a[1] + (b[1] - a[1]) * t); k.tube(ROPE, [q(i / 6) for i in range(7)], .009, 3); [P.lampion(k, (q(i / (n + 1))[0], q(i / (n + 1))[1] - .27 * s, q(i / (n + 1))[2]), s, (T, P.LACK)[i % 2]) for i in range(1, n + 1)]
def k4h24(k, B):
    w = B.w; Q = [(s * w * .5, w * .9) for s in (1, -1)]
    if all(__import__('annex').frei(B, *q, .08) for q in Q): [k.rod(P.LACK, (q[0], 0, q[1]), (q[0], 1.15, q[1]), .025, 5) for q in Q]; leine(k, Q[0], Q[1], 1.12, 4, .75, .3)
ALL = anbau(24, P, dict(w=P.KALK24, z=P.ROT24, d=(P.GRAU['c'], P.GRAU['c2']), s=P.MARM2, m=P.HO), turm24, dict(turm=(2.5, -2.45), licht=[(1.35, 2.78), (.62, 2.86)], wimpel=(1.95, 2.8), schlot=(1.6, -2.75), werk=(2.4, 1.0, .6, .6), tank=(1.5, -2.6)), licht24, esse24, werk24, k4h=k4h24,
            ohne_dach=('n24_temple_1', 'n24_market_1', 'n24_know_0', 'n24_tower_1'))
