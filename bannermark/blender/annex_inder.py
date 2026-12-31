# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 37 Inder (Gruppe l37), Mechanik in neuvolk.anbau: Marmorlaternen mit Lotoshaube, achteckige Ecktürme mit Chhatri,
# Sandsteinschlote mit Marmorringen, Werkstätten mit Gitterfenstern und Glasdach.
from annex import *
import annex as AN, annex_imm as AI
import inder as P
from neuvolk import anbau
from annex_schweiz import ohne_uhr, tank_auf
def licht37(k, p, s=1.):
    x, y, z = p; P.lat(k, [(.13 * s, 0), (.12 * s, .08 * s), (.075 * s, .08 * s), (.055 * s, .5 * s), (.11 * s, .56 * s), (.11 * s, .6 * s)], [P.RS3, P.RS3, P.RS, P.MA, P.MA], 8, p, cap=P.MA2); P.lat(k, [(.07 * s, .3 * s), (.068 * s, .36 * s)], T, 8, p, cap=False, m='t')
    P.lat(k, [(.075 * s, .6 * s), (.09 * s, .7 * s), (.075 * s, .82 * s)], GLOW, 6, p, cap=False, m='g'); P.lat(k, [(.125 * s, .8 * s), (.105 * s, .9 * s), (.03 * s, 1.0 * s), (0, 1.12 * s)], [T, P.MA, GOLD], 8, p, m=None)
def esse37(k, p, h, r=.16, rauch=True, n=9):
    with k.at(p):
        P.lat(k, [(r * 1.55, 0), (r * 1.5, h * .06), (r * 1.3, h * .06), (r * 1.25, h * .24), (r * 1.45, h * .26), (r * 1.45, h * .29)], [P.RS3, P.RS3, P.RS, P.MA, P.MA], 8, ph=PI / 8, cap=P.MA2); q = lambda y: r * (1.04 - .3 * (y - .26) / .66); P.lat(k, [(q(.28), h * .28), (q(.9), h * .9)], P.RS, 8, ph=PI / 8, cap=False)
        [P.lat(k, [(q(y) + .012, h * y), (q(y + d) + .012, h * (y + d))], c, 8, ph=PI / 8, cap=False, m='t' if c == T else None) for y, d, c in ((.4, .02, P.MA), (.55, .06, T), (.7, .02, P.MA))]; P.lat(k, [(r * .74, h * .88), (r * 1.12, h * .94), (r * 1.12, h), (r * .72, h), (r * .66, h * .95)], [P.MA, P.MA, P.MA2, 0x17120f], 8, ph=PI / 8, cap=0x17120f); rauch and k.mark('smoke', (0, h + .06, 0))
def werk37(k, w, d, h):
    P.bx(k, P.RS, (0, 0, 0), (w, h, d)); P.bx(k, P.RS3, (0, 0, 0), (w + .05, .09, d + .05)); P.bx(k, T, (0, h - .14, 0), (w + .02, .07, d + .02)); P.bx(k, P.MA, (0, h - .04, 0), (w + .08, .045, d + .08)); n = 2 if w > .7 else 1; F = lambda p, b, ry: P.fen(k, p, b, h * .46, ry)
    [F((-w / 2 + w * (i + .5) / n, .18, e * d / 2), min(.22, w * .34), 0 if e > 0 else PI) for i in range(n) for e in (1, -1)]; [F((s * w / 2, .18, 0), min(.22, d * .3), s * PI / 2) for s in (1, -1)]; glasdach(k, (0, h, 0), w + .1, d + .1, .28, max(3, round(w / .3)), 0, P.HO2)
def turm37(k, p): P.turm8(k, (p[0], 0, p[2]), .3, 1.7, kr=False); P.chhatri(k, (p[0], 1.75, p[2]), .46, .38, 8)
OHNE = tuple(f'n37_{n}' for n in ('temple_1', 'market_1', 'know_0', 'tower_1', 'tower_0', 'castle_0', 'barracks_1', 'arms_0', 'range_1', 'stable_1', 'siege_0'))
ALL = anbau(37, P, dict(w=P.RS, z=P.MA, d=(P.MA, P.RS2), s=P.RS2, m=P.HO2), turm37, dict(turm=(2.7, -1.65), licht=[(2.2, 2.75), (.5, 2.86)], wimpel=(1.9, 2.8), schlot=(1.3, -2.75), werk=(2.62, .9, .5, .8), tank=(-1.95, 1.98)), licht37, esse37, werk37, ohne_dach=OHNE)
for n in ('hall_2_37', 'n37_tower_1', 'n37_tower_0', 'n37_temple_1', 'n37_market_1', 'n37_know_0', 'n37_stable_1', 'n37_range_1', 'n37_castle_0', 'n37_barracks_1', 'n37_siege_0'): ALL['l5_' + n] = ohne_uhr(ALL['l5_' + n])
for n, p in (('n37_stable_1', (1.8, .05, -.15)), ('n37_barracks_1', (-.8, 1.17, -1.55)), ('n37_siege_0', (-1.32, 1.17, -1.47)), ('fhome_37_1', (1.02, .05, -.1)), ('fhome_37_1_b', (-1.2, .05, -.02)), ('fhome_37_2', (-1.3, .05, -.35)), ('fhome_37_2_b', (-1.3, .05, -.5))): ALL['l5_' + n] = tank_auf(ALL['l5_' + n], p)      # neben Kuppeln und Pavillons statt darin
