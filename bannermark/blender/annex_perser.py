# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 23 Perser (Gruppe l23), Mechanik in neuvolk.anbau: Feuerschalen auf Sandsteinpfeilern, Ecktürme mit blauem Band,
# Ziegelschlote mit glasierten Ringen, Werkstätten mit Bogenfenstern und Glasdach.
from annex import *
import perser as P
from neuvolk import anbau
def licht23(k, p, s=1.):
    x, y, z = p; k.box(P.SAND2, (x, y, z), (.22 * s, .1 * s, .22 * s), b=0); P.stumpf(k, P.SAND, (x, y + .1 * s, z), .16 * s, .16 * s, .12 * s, .12 * s, .62 * s); k.box(P.BLAU, (x, y + .56 * s, z), (.14 * s, .07 * s, .14 * s), b=0); P.lat(k, [(.06 * s, 0), (.13 * s, .07 * s), (.14 * s, .1 * s)], BRONZE, 8, (x, y + .72 * s, z), cap=0x3a2418); k.ball(GLOW, (x, y + .88 * s, z), (.07 * s, .1 * s, .07 * s), 0, m='g')
def esse23(k, p, h, r=.16, rauch=True, n=9):
    with k.at(p):
        k.box(P.SAND3, (0, 0, 0), (r * 3, h * .06, r * 3), b=0); k.box(P.LEHM3, (0, h * .06, 0), (r * 2.5, h * .12, r * 2.5), b=0); P.lat(k, [(r * 1.1, h * .18), (r * .82, h * .92)], P.LEHM2, n, cap=False); q = lambda y: r * (1.1 - .28 * (y - .18) / .74) + .012
        [P.lat(k, [(q(y), h * y), (q(y + .035), h * (y + .035))], c, n, cap=False) for y, c in ((.3, P.BLAU), (.52, T), (.74, P.BLAU))]; P.lat(k, [(r * .84, h * .92), (r * 1.12, h * .95), (r * 1.12, h)], [P.GELB, P.LEHM3], n, cap=0x17120f); rauch and k.mark('smoke', (0, h + .06, 0))
def werk23(k, w, d, h): k.box(P.SAND3, (0, 0, 0), (w + .06, .1, d + .06), b=0); k.box(P.SAND, (0, .1, 0), (w, h - .1, d), b=0); P.fries(k, w, d, h - .16, .09, P.BLAU, 'v'); k.box(P.SAND2, (0, h - .05, 0), (w + .05, .05, d + .05), b=0); [P.fenster(k, (x, .16, d / 2), min(.24, w * .24), h * .46) for x in ((-w * .25, w * .25) if w > .7 else (0,))]; glasdach(k, (0, h, 0), w + .12, d + .1, .3, max(3, round(w / .3)), 0, 0xcfa24a)
def turm23(k, p): P.turm(k, p, .62, 1.55, P.SAND, True); P.kuppel(k, (p[0], 1.6, p[2]), .24, .28, P.SAND, True)
ALL = anbau(23, P, dict(w=P.SAND, z=P.BLAU, d=(P.TUERK, P.BLAU), s=P.SAND2, m=P.HOLZ2), turm23, dict(turm=(2.52, -2.5), licht=[(1.35, 2.72), (.5, 2.86)], wimpel=(1.9, 2.8), schlot=(1.75, -2.72), werk=(2.45, 1.75, .6, .6), tank=(1.5, -1.6)), licht23, esse23, werk23,
            h4=lambda k, B: [hang(k, (q * 2.1, 2.35, B.z(q * 2.1, 2.0) + .06), .4, .8, emblem=GOLD) for q in (1, -1)],
            ohne_dach=('n23_temple_1', 'n23_market_1', 'n23_know_0', 'n23_castle_0'))
