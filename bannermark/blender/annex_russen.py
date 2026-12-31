# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 32 Russen (Gruppe l32), Mechanik in neuvolk.anbau: Laternen auf weißen Balustern mit Goldkuppelchen, runde Backsteintürme mit Zeltdach,
# Ziegelschlote mit weißen Gurten und Kokoschnik-Kranz, Werkstätten aus rotem Ziegel mit Zierbögen und Glasdach.
from annex import *
import annex as AN, annex_imm as AI
import russen as P
from neuvolk import anbau
def licht32(k, p, s=1.):
    x, y, z = p; P.bx(k, P.WST2, (x, y, z), (.22 * s, .08 * s, .22 * s)); P.lat(k, [(.075 * s, .08 * s), (.045 * s, .18 * s), (.08 * s, .36 * s), (.045 * s, .56 * s), (.09 * s, .62 * s)], [P.WST, P.RZ, P.WST, P.WST], 7, (x, y, z), cap=P.WST2); k.box(GLOW, (x, y + .63 * s, z), (.11 * s, .15 * s, .11 * s), b=0, m='g'); [k.box(IRON, (x + a * .06 * s, y + .62 * s, z + b * .06 * s), (.018 * s, .17 * s, .018 * s), b=0) for a in (1, -1) for b in (1, -1)]; P.lat(k, [(.1 * s, .79 * s), (.105 * s, .84 * s), (.05 * s, .92 * s), (0, 1.02 * s)], [T, GOLD, GOLD], 7, (x, y, z), cap=False)
def esse32(k, p, h, r=.16, rauch=True, n=9):
    with k.at(p):
        q = lambda y: r * (1.2 - .36 * y); P.bx(k, P.WST2, (0, 0, 0), (r * 3, h * .05, r * 3)); P.bx(k, P.RZ, (0, h * .05, 0), (r * 2.6, h * .15, r * 2.6)); P.bx(k, P.WST, (0, h * .2, 0), (r * 2.8, .05, r * 2.8)); [P.koko(k, (math.sin(a) * r * 1.2, h * .2 + .05, math.cos(a) * r * 1.2), r * 2.2, r * 1.5, a, P.WST, T, .05, False) for a in (0, PI / 2, PI, -PI / 2)]
        Y = [.2, .42, .45, .68, .71, .9]; P.lat(k, [(q(y) + (.012 if i in (1, 2, 3, 4) else 0), h * y) for i, y in enumerate(Y)], [P.RZ, P.WST, P.RZ, P.WST, P.RZ], n, cap=False); P.lat(k, [(q(.56) + .014, h * .55), (q(.58) + .014, h * .59)], T, n, cap=False)
        P.lat(k, [(q(.9), h * .9), (r * 1.15, h * .93), (r * 1.15, h * .97), (r * .98, h)], [P.WST, P.RZ, P.WST], n, cap=0x17120f); rauch and k.mark('smoke', (0, h + .06, 0))
def werk32(k, w, d, h):
    P.ziegel(k, (0, 0, 0), w, h, d, 0, P.RZ, 1, n=4, sock=.1, fries=False); k.box(T, (0, h - .12, 0), (w + .03, .05, d + .03), b=0, m='t'); P.bx(k, P.WST, (0, h - .06, 0), (w + .08, .06, d + .08)); [P.bogfen(k, (x, h * .22, d / 2 + .003), min(.24, w * .3), h * .5, 0) for x in ((-w * .25, w * .25) if w > .7 else (0,))]; [P.bogfen(k, (s * (w / 2 + .003), h * .22, 0), min(.2, d * .3), h * .5, s * PI / 2) for s in (1, -1)]; glasdach(k, (0, h, 0), w + .14, d + .12, .3, max(3, round(w / .3)), 0, P.GRN32)
def turm32(k, p): P.rturm32(k, (p[0], 0, p[2]), .29, 1.75, 1.0, P.RZ, 9)
def k4h32(k, B):
    w = B.w; Q = [(s * w * .5, w * .9) for s in (1, -1)]; [P.flagge32(k, (q[0], 0, q[1]), 1.15, .34, .32, .01 if q[0] < 0 else PI) for q in Q if AN.frei(B, *q, .08)]
OHNE = tuple(f'n32_{n}' for n in ('temple_0', 'temple_1', 'market_1', 'know_0', 'tower_1', 'tower_0', 'castle_0', 'barracks_1', 'stable_1', 'range_1', 'arms_0')) + ('fhome_32_1_b', 'fhome_32_1_c', 'fhome_32_2_b', 'fhome_32_2_c')
ALL = anbau(32, P, dict(w=P.RZ, z=P.WST, d=(P.GRD[1], P.GRD[0]), s=P.RZ2, m=P.STA2), turm32, dict(turm=(2.52, -2.6), licht=[(2.35, 2.0), (.62, 2.78)], wimpel=(1.75, 2.72), schlot=(2.58, -1.7), werk=(2.54, -.72, .6, .75), tank=(1.2, -2.7)), licht32, esse32, werk32, k4h=k4h32, ohne_dach=OHNE)
def ohne_uhr(f):
    """Bauten mit Turmuhr, Sonnenzeichen oder ohne freie Wand in der Mitte bekommen keine weitere Uhr"""
    def g(k):
        alt = AN.uhr, AI.uhr; AN.uhr = AI.uhr = lambda *a, **w: None
        try: f(k)
        finally: AN.uhr, AI.uhr = alt
    return g
for n in ('hall_2_32', 'n32_tower_1', 'n32_tower_0', 'n32_temple_1', 'n32_market_1', 'n32_know_0', 'n32_stable_1', 'n32_range_1', 'n32_castle_0', 'n32_barracks_1'): ALL['l5_' + n] = ohne_uhr(ALL['l5_' + n])
def tank_auf(f, p):
    """Wassertank an festem Platz p: der übliche Platz träfe hier Zwiebelkuppel, Schmelzofen oder Turmhelm"""
    def g(k):
        alt = AN.tank; AN.tank = lambda k, _, *a, **w: alt(k, p, *a, **w)
        try: f(k)
        finally: AN.tank = alt
    return g
for n, p in (('n32_stable_1', (-.85, 1.72, -1.2)), ('n32_siege_0', (-.8, 1.55, -1.35)), ('fhome_32_2_c', (-.55, 2.42, -.75)), ('fhome_32_1_c', (.52, 1.95, -.6)), ('n32_range_1', (-.35, 2.15, -1.45)), ('n32_barracks_1', (-.6, 2.25, -1.3)), ('n32_castle_0', (.95, 2.15, -1.5))): ALL['l5_' + n] = tank_auf(ALL['l5_' + n], p)
