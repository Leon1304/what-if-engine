# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 36 Araber (Gruppe l36), Mechanik in neuvolk.anbau: Glaslaternen auf Ziegelpfosten mit Sternband, runde Ecktürme mit Rippenkuppel,
# Ziegelschlote mit Kachelringen, Werkstätten mit Kielbogenfenstern und Glasdach.
from annex import *
import annex as AN, annex_imm as AI
import araber as P
from neuvolk import anbau
from annex_schweiz import ohne_uhr, tank_auf
def licht36(k, p, s=1.):
    x, y, z = p; P.bx(k, P.ZI3, (x, y, z), (.22 * s, .07 * s, .22 * s)); P.bx(k, P.ZI, (x, y + .07 * s, z), (.15 * s, .4 * s, .15 * s)); P.bx(k, P.TK, (x, y + .36 * s, z), (.16 * s, .07 * s, .16 * s)); P.bx(k, P.PU, (x, y + .47 * s, z), (.2 * s, .035 * s, .2 * s)); k.rod(BRONZE, (x, y + .5 * s, z), (x, y + .72 * s, z), .018 * s, 5)
    P.lat(k, [(.03 * s, .72 * s), (.085 * s, .8 * s), (.075 * s, .92 * s)], GLOW, 6, (x, y, z), cap=False, m='g'); P.lat(k, [(.1 * s, .91 * s), (.07 * s, .97 * s), (0, 1.08 * s)], BRONZE, 6, (x, y, z)); P.lat(k, [(.045 * s, .7 * s), (.05 * s, .75 * s)], T, 6, (x, y, z), cap=False, m='t')
def esse36(k, p, h, r=.16, rauch=True, n=9):
    with k.at(p):
        P.bx(k, P.ZI3, (0, 0, 0), (r * 2.7, h * .06, r * 2.7)); P.bx(k, P.ZI, (0, h * .06, 0), (r * 2.3, h * .2, r * 2.3)); P.bx(k, P.PU, (0, h * .26, 0), (r * 2.45, .04, r * 2.45)); q = lambda y: r * (1.02 - .3 * (y - .26) / .66); P.lat(k, [(q(.26), h * .26 + .04), (q(.92), h * .92)], P.ZI, 10, cap=False)
        [P.lat(k, [(q(y) + .012, h * y), (q(y + d) + .012, h * (y + d))], c, 10, cap=False, m='t' if c == T else None) for y, d, c in ((.36, .03, P.TK), (.55, .06, T), (.63, .025, P.TK), (.82, .03, P.TK))]; P.lat(k, [(r * .72, h * .92), (r * 1.0, h * .95), (r * 1.0, h), (r * .7, h), (r * .66, h * .95)], [P.PU, P.ZI2, P.ZI2, 0x17120f], 10, cap=0x17120f); rauch and k.mark('smoke', (0, h + .06, 0))
def werk36(k, w, d, h):
    P.bx(k, P.ZI, (0, 0, 0), (w, h, d)); P.bx(k, P.ZI3, (0, 0, 0), (w + .05, .09, d + .05)); P.bx(k, P.TK, (0, h - .15, 0), (w + .02, .08, d + .02)); P.bx(k, P.PU, (0, h - .04, 0), (w + .06, .04, d + .06)); n = 2 if w > .7 else 1; [P.fen(k, (-w / 2 + w * (i + .5) / n, .16, d / 2), min(.24, w * .36), h * .5) for i in range(n)]; [P.fen(k, (s * w / 2, .16, 0), min(.24, d * .32), h * .5, s * PI / 2) for s in (1, -1)]
    glasdach(k, (0, h, 0), w + .1, d + .1, .28, max(3, round(w / .3)), 0, P.HO2)
def turm36(k, p): P.rundturm(k, (p[0], 0, p[2]), .3, 1.75, n=12, kr=False); P.rippe(k, (p[0], 1.8, p[2]), .27, .34, tromm=.08, n=9, fein=2)
OHNE = tuple(f'n36_{n}' for n in ('temple_1', 'market_1', 'know_0', 'tower_1', 'tower_0', 'castle_0', 'barracks_1', 'arms_0', 'range_1', 'stable_1'))
ALL = anbau(36, P, dict(w=P.ZI, z=P.TK, d=(P.TK, P.TK2), s=P.ZI2, m=P.HO2), turm36, dict(turm=(2.68, -2.55), licht=[(2.3, 2.2), (.55, 2.86)], wimpel=(1.9, 2.72), schlot=(1.3, -2.75), werk=(2.45, -.62, .65, .75), tank=(1.35, -1.7)), licht36, esse36, werk36, ohne_dach=OHNE)
for n in ('hall_2_36', 'n36_tower_1', 'n36_tower_0', 'n36_temple_1', 'n36_market_1', 'n36_know_0', 'n36_stable_1', 'n36_range_1', 'n36_castle_0', 'n36_barracks_1', 'n36_siege_0'): ALL['l5_' + n] = ohne_uhr(ALL['l5_' + n])
for n, p in (('fhome_36_0_b', (1.05, .05, -.95)), ('n36_castle_0', (1.86, .05, -1.35)), ('n36_stable_1', (1.3, 1.22, -1.62))): ALL['l5_' + n] = tank_auf(ALL['l5_' + n], p)      # nicht aufs Zelt, neben den Palast oder auf die Dachkante
def tank_statt_schwung(f, p):
    """Schmiede: Das Schwungrad steckte hinter der Esse, dafür steht ein Wassertank auf dem Dach"""
    def g(k):
        alt = AN.schwung; AN.schwung = lambda k, *a, **w: AN.tank(k, p, .5, .3)
        try: f(k)
        finally: AN.schwung = alt
    return g
ALL['l5_n36_arms_0'] = tank_statt_schwung(ALL['l5_n36_arms_0'], (-.4, .97, -.8))
