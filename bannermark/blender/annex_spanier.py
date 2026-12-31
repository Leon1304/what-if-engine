# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 30 Spanier (Gruppe l30), Mechanik in neuvolk.anbau: schmiedeeiserne Laternen auf Kachelsockeln, schlanke Mudéjar-Türmchen,
# Fahnen mit Astkreuz, runde Ziegelschlote mit Kachelband (wie die Schlote der Kartause von Sevilla), gekalkte Werkstätten mit Rundbogenfenstern und Glasdach.
from annex import *
import annex as AN, annex_imm as AI
import spanier as P
from neuvolk import anbau
def licht30(k, p, s=1.):
    x, y, z = p; P.bx(k, P.SA2, (x, y, z), (.22 * s, .08 * s, .22 * s)); P.bx(k, P.KALK, (x, y + .08 * s, z), (.15 * s, .22 * s, .15 * s)); P.bx(k, T, (x, y + .15 * s, z), (.157 * s, .08 * s, .157 * s)); P.bx(k, P.OCK, (x, y + .3 * s, z), (.18 * s, .03 * s, .18 * s)); k.rod(P.EI, (x, y + .33 * s, z), (x, y + .84 * s, z), .017 * s, 5); k.box(P.EI, (x, y + .7 * s, z), (.16 * s, .016 * s, .016 * s), b=0); k.box(GLOW, (x, y + .84 * s, z), (.11 * s, .15 * s, .11 * s), b=0, m='g'); [k.box(P.EI, (x + a * .058 * s, y + .83 * s, z + b * .058 * s), (.018 * s, .17 * s, .018 * s), b=0) for a in (1, -1) for b in (1, -1)]; k.cone(P.EI, (x, y + .99 * s, z), .12 * s, .1 * s, 4, ph=PI / 4)
def esse30(k, p, h, r=.16, rauch=True, n=10):
    """Bauchiger Flaschenschlot aus Ziegeln mit Kachelring"""
    with k.at(p): P.bx(k, P.SA2, (0, 0, 0), (r * 2.4, h * .1, r * 2.4)); P.lat(k, [(r * 1.12, h * .1), (r * 1.2, h * .28), (r * .92, h * .5), (r * .74, h * .66)], [P.MZ, P.MZ3, P.MZ], n, cap=False); P.lat(k, [(r * .76, h * .66), (r * .74, h * .73)], T, n, cap=False); P.lat(k, [(r * .72, h * .73), (r * .7, h * .92), (r * .95, h * .95), (r * .95, h)], [P.MZ, P.SA, P.SA2], n, cap=0x17120f); P.lat(k, [(r * 1.21, h * .27), (r * 1.2, h * .3)], P.OCK, n, cap=False); rauch and k.mark('smoke', (0, h + .03, 0))
def werk30(k, w, d, h):
    P.wa(k, (0, 0, 0), w, h, d, 0, P.KALK, P.OCK, h * .16); P.ka(k, (0, h * .78, d / 2), w * .9, h * .11, 0, max(4, round(w / .13)), 1); P.fe(k, (0, h * .24, d / 2), min(.24, w * .36), h * .46, 0, 'rund'); [P.fe(k, (s * w / 2, h * .28, 0), min(.18, d * .3), h * .42, s * PI / 2, 'rund') for s in (1, -1)]; glasdach(k, (0, h, 0), w + .12, d + .1, .28, max(3, round(w / .3)), 0, P.EI)
def turm30(k, p):
    with k.at((p[0], 0, p[2])): P.mt30(k, (0, 0, 0), .56, 1.75, 0, .4, .32)
def k4h30(k, B):
    w = B.w; Q = [(s * w * .5, w * .9) for s in (1, -1)]; [P.fa(k, (q[0], 0, q[1]), 1.15, .36, .3, .01 if q[0] < 0 else PI) for q in Q if AN.frei(B, *q, .08)]
OHNE = tuple(f'n30_{n}' for n in ('temple_1', 'market_1', 'know_0', 'tower_1', 'tower_0', 'castle_0', 'barracks_1', 'stable_1', 'range_1', 'arms_0'))
ALL = anbau(30, P, dict(w=P.KALK, z=P.SA2, d=(P.ZS[0], P.ZS[1]), s=P.MZ, m=P.HO), turm30, dict(turm=(2.5, -2.45), licht=[(2.35, 2.35), (.62, 2.78)], wimpel=(1.9, 2.72), schlot=(2.58, -1.62), werk=(2.56, -.62, .6, .8), tank=(1.2, -1.75)), licht30, esse30, werk30, k4h=k4h30, ohne_dach=OHNE)
def ohne_uhr(f):
    """Bauten mit eigenem Giebelschmuck bekommen keine weitere Uhr"""
    def g(k):
        alt = AN.uhr, AI.uhr; AN.uhr = AI.uhr = lambda *a, **w: None
        try: f(k)
        finally: AN.uhr, AI.uhr = alt
    return g
for n in ('l5_hall_2_30', *(f'l5_{x}' for x in OHNE)):
    if n in ALL: ALL[n] = ohne_uhr(ALL[n])
