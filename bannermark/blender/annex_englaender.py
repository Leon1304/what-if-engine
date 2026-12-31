# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 29 Engländer (Gruppe l29), Mechanik in neuvolk.anbau: Gaslaternen auf Backsteinpfosten, achteckige Backsteintürme mit Bleihaube,
# lange Standarten, Fabrikschlote mit Rautennetz und Farbband, Werkstätten aus Fachwerk mit Glasdach.
from annex import *
import annex as AN, annex_imm as AI
import englaender as P
from neuvolk import anbau
from annex_schweiz import ohne_uhr, tank_auf
def licht29(k, p, s=1.):
    x, y, z = p; P.bx(k, P.HAU3, (x, y, z), (.24 * s, .06 * s, .24 * s)); P.bx(k, P.BK, (x, y + .06 * s, z), (.17 * s, .26 * s, .17 * s)); P.bx(k, P.HAU, (x, y + .32 * s, z), (.21 * s, .04 * s, .21 * s)); k.rod(IRON, (x, y + .36 * s, z), (x, y + .8 * s, z), .018 * s, 5); P.lat(k, [(.03 * s, .5 * s), (.03 * s, .57 * s)], T, 6, (x, y, z), cap=False); k.rod(IRON, (x - .08 * s, y + .74 * s, z), (x + .08 * s, y + .74 * s, z), .01 * s, 3)
    P.lat(k, [(.045 * s, .8 * s), (.075 * s, .95 * s)], GLOW, 6, (x, y, z), cap=False, m='g'); P.lat(k, [(.095 * s, .95 * s), (.04 * s, 1.03 * s), (0, 1.1 * s)], IRON, 6, (x, y, z))
def esse29(k, p, h, r=.16, rauch=True, n=9):
    with k.at(p):
        P.bx(k, P.HAU3, (0, 0, 0), (r * 2.5, h * .05, r * 2.5)); P.bx(k, P.BK, (0, h * .05, 0), (r * 2.1, h * .3, r * 2.1)); P.bx(k, P.HAU, (0, h * .35, 0), (r * 2.35, .05, r * 2.35)); P.lat(k, [(r * .95, h * .35 + .05), (r * .78, h * .66), (r * .82, h * .66), (r * .8, h * .73), (r * .76, h * .73), (r * .7, h * .9), (r * 1.0, h * .94), (r * 1.0, h * .98), (r * .66, h * .98), (r * .62, h * .93)], [P.BK3, P.BK, T, T, P.BK, P.BK3, P.HAU, P.HAU, 0x17120f], 8, ph=PI / 8, cap=0x17120f)
        for a in range(4):
            with k.at((0, 0, 0), a * PI / 2), k.at((0, 0, r * 1.05)): P.netz(k, r * 1.7, h * .26, r * .9, P.BKD, h * .07)
        rauch and k.mark('smoke', (0, h + .06, 0))
def werk29(k, w, d, h):
    P.bx(k, P.BK, (0, 0, 0), (w + .03, h * .34, d + .03)); P.bx(k, P.HAU, (0, h * .33, 0), (w + .06, .035, d + .06)); P.bx(k, P.KALK, (0, h * .36, 0), (w, h * .64, d))
    with k.at((0, h * .36, d / 2)): P.fach(k, w, h * .64, 'kreuz', 3); P.fen(k, (0, h * .12, 0), min(.24, w * .3), h * .3, 0)
    for s in (1, -1):
        with k.at((s * w / 2, h * .36, 0), s * PI / 2): P.fach(k, d, h * .64, 'strebe', 2)
    glasdach(k, (0, h, 0), w + .14, d + .12, .3, max(3, round(w / .3)), 0, P.EI)
def turm29(k, p): P.achteck(k, (p[0], 0, p[2]), .29, 2.35, 'haube', P.BK, 3, True, True, .75)
def k4h29(k, B):
    w = B.w; [P.standarte(k, (q[0], 0, q[1]), 1.2, .5, .26, .001 if q[0] < 0 else PI) for q in [(s * w * .5, w * .9) for s in (1, -1)] if AN.frei(B, *q, .08)]
OHNE = tuple(f'n29_{n}' for n in ('temple_1', 'market_1', 'know_0', 'tower_1', 'tower_0', 'castle_0', 'barracks_1', 'stable_1', 'range_1', 'arms_0', 'siege_0'))
ALL = anbau(29, P, dict(w=P.KALK, z=P.HAU2, d=(P.ZT[0], P.ZT[2]), s=P.BK, m=P.EI2), turm29, dict(turm=(2.5, -2.45), licht=[(2.35, 1.6), (.62, 2.8)], wimpel=(1.9, 2.76), schlot=(2.6, -1.5), werk=(2.56, -.5, .6, .8), tank=(1.2, -1.75)), licht29, esse29, werk29, k4h=k4h29, ohne_dach=OHNE)
for n in ('l5_hall_2_29', 'l5_n29_tower_1', 'l5_n29_tower_0', 'l5_n29_temple_1', 'l5_n29_market_1', 'l5_n29_know_0', 'l5_n29_stable_1', 'l5_n29_range_1', 'l5_n29_castle_0', 'l5_n29_barracks_1'): ALL[n] = ohne_uhr(ALL[n])
ALL['l5_n29_stable_1'] = tank_auf(ALL['l5_n29_stable_1'], (-1.8, 1.75, -1.25))      # neben dem Dachreiter statt darüber
for n, p in (('l5_fhome_29_0_c', (.1, 1.72, -.65)), ('l5_fhome_29_1_b', (.05, 2.0, -.62))): ALL[n] = tank_auf(ALL[n], p)      # auf den First statt in den Dachwinkel oder an den Schornstein
def tank_statt_schwung(f, p):
    """Plattnerei: Das Schwungrad steckte halb hinter dem Haus, dafür steht ein Wassertank auf dem First"""
    def g(k):
        alt = AN.schwung; AN.schwung = lambda k, *a, **w: AN.tank(k, p, .5, .3)
        try: f(k)
        finally: AN.schwung = alt
    return g
ALL['l5_n29_arms_0'] = tank_statt_schwung(ALL['l5_n29_arms_0'], (-.4, 1.58, -.8))
