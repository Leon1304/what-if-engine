# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 26 Byzantiner (Gruppe l26), Mechanik in neuvolk.anbau: Marmorlaternen mit Goldkuppel, eckige Türme mit Zinnen und Bleikuppel,
# gestreifte Schlote aus Kalkstein und Ziegel, Werkstätten aus Streifenmauerwerk mit Rundbogenfenstern und Glasdach.
from annex import *
import byzanz as P
from neuvolk import anbau
def licht26(k, p, s=1.):
    """Laterne auf Porphyrsäule: vier Marmorstützen, Licht, Goldkuppel"""
    x, y, z = p; k.box(P.MA2, (x, y, z), (.22 * s, .08 * s, .22 * s), b=0); P.lat(k, [(.055 * s, .08 * s), (.045 * s, .5 * s), (.1 * s, .57 * s)], [P.PUM, P.MA], 6, (x, y, z), cap=P.MA2); k.box(GLOW, (x, y + .58 * s, z), (.1 * s, .14 * s, .1 * s), b=0, m='g'); [k.box(P.MA, (x + a * .06 * s, y + .57 * s, z + b * .06 * s), (.024 * s, .16 * s, .024 * s), b=0) for a in (1, -1) for b in (1, -1)]; P.lat(k, [(.11 * s, .73 * s), (.085 * s, .8 * s), (0, .85 * s)], P.GOM, 7, (x, y, z)); k.cone(P.GOM, (x, y + .84 * s, z), .02 * s, .09 * s, 4)
def esse26(k, p, h, r=.16, rauch=True, n=9):
    """Schlot aus abwechselnden Lagen, Farbring, Bogenkranz als Krone"""
    with k.at(p):
        k.box(P.KS3, (0, 0, 0), (r * 3, h * .05, r * 3), b=0); P.mw(k, (0, h * .05, 0), r * 2.5, h * .14, r * 2.5, 0, .13, fein=(), sockel=False); m = 7; q = lambda y: r * (1.12 - .3 * (y - .19) / .71); Y = [.19 + .71 * i / m for i in range(m + 1)]
        for a, b in zip(Y, Y[1:]): c = a + (b - a) * .62; P.lat(k, [(q(a), h * a), (q(c), h * c), (q(b), h * b)], [P.KS, P.ZI], n, cap=False)
        P.lat(k, [(q(.6) + .014, h * .585), (q(.62) + .014, h * .625)], T, n, cap=False); P.lat(k, [(q(.9), h * .9), (r * 1.15, h * .93), (r * 1.15, h * .97), (r * .98, h)], [P.KS, P.ZI, P.KS], n, cap=0x17120f); rauch and k.mark('smoke', (0, h + .06, 0))
def werk26(k, w, d, h): P.mw(k, (0, 0, 0), w, h, d, 0, .19, oben=False, fein=(0,)); k.box(T, (0, h - .09, 0), (w + .03, .05, d + .03), b=0, m='t'); k.box(P.KS, (0, h - .04, 0), (w + .07, .05, d + .07), b=0); [P.bog(k, x, h * .2, d / 2 + .01, min(.24, w * .26), h * .52, GLOW, 'g', seg=5, t=.045) for x in ((-w * .25, w * .25) if w > .7 else (0,))]; glasdach(k, (0, h, 0), w + .12, d + .1, .3, max(3, round(w / .3)), 0, 0xc99a3a)
def turm26(k, p): P.turm(k, (p[0], 0, p[2]), .56, 1.75, stw=1); P.kup(k, (p[0], 1.8, p[2]), .2, .16, .06, 0, 8, knauf=.6, rows=3)
ALL = anbau(26, P, dict(w=P.KS, z=P.ZI, d=(P.BLEI2, P.BLEI), s=P.KS2, m=P.HO), turm26, dict(turm=(2.56, -2.6), licht=[(1.35, 2.72), (2.3, 2.5)], wimpel=(1.95, 2.84), schlot=(1.95, -2.68), werk=(1.72, 1.35, .5, .6), tank=(1.2, -2.7)), licht26, esse26, werk26,
            ohne_dach=('n26_range_1', 'n26_temple_0', 'n26_temple_1', 'n26_market_1', 'n26_know_0', 'n26_tower_1', 'n26_stable_1', 'fhome_26_2', 'fhome_26_2_c'))
