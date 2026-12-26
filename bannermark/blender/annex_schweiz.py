# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 27 Schweizer (Gruppe l27), Mechanik in neuvolk.anbau: schmiedeeiserne Laternen auf Sandsteinpfosten, runde Ecktürme mit Spitzhelm,
# geflammte Fahnen, gemauerte Kamine mit Farbband und Ziegelhut, Werkstätten mit Bretterschirm und Glasdach.
from annex import *
import annex as AN, annex_imm as AI
import schweiz as P
from neuvolk import anbau
def licht27(k, p, s=1.):
    x, y, z = p; P.bx(k, P.BRU2, (x, y, z), (.22 * s, .08 * s, .22 * s)); P.lat(k, [(.075 * s, .08 * s), (.055 * s, .34 * s), (.09 * s, .38 * s)], P.SAND, 6, (x, y, z), cap=P.SAND2); k.rod(IRON, (x, y + .38 * s, z), (x, y + .84 * s, z), .018 * s, 5); P.lat(k, [(.028 * s, .5 * s), (.028 * s, .56 * s)], T, 6, (x, y, z), cap=False); k.box(GLOW, (x, y + .84 * s, z), (.11 * s, .15 * s, .11 * s), b=0, m='g'); [k.box(IRON, (x + a * .058 * s, y + .83 * s, z + b * .058 * s), (.018 * s, .17 * s, .018 * s), b=0) for a in (1, -1) for b in (1, -1)]; k.cone(IRON, (x, y + .99 * s, z), .12 * s, .1 * s, 4, ph=PI / 4)
def esse27(k, p, h, r=.16, rauch=True, n=9):
    with k.at(p):
        c = 0x9c6a54; P.bruch(k, (0, 0, 0), r * 2.5, h * .14, r * 2.5, 0, P.BRU2, 6); P.bx(k, c, (0, h * .14, 0), (r * 1.95, h * .3, r * 1.95)); P.bx(k, P.SAND2, (0, h * .44, 0), (r * 2.1, .05, r * 2.1)); P.bx(k, c, (0, h * .44 + .05, 0), (r * 1.6, h * .5 - .05, r * 1.6)); P.bx(k, T, (0, h * .7, 0), (r * 1.68, h * .05, r * 1.68)); P.bx(k, P.PUTZ, (0, h * .765, 0), (r * 1.66, h * .02, r * 1.66))
        for i in range(8): a = (i % 4) * PI / 2; q = i // 4; w = (r * .975, r * .8)[q]; P.pl(k, tint(c, k.R(.78, 1.15)), (math.sin(a) * w, h * k.R(.18, .38) if q == 0 else h * k.R(.5, .66), math.cos(a) * w), (r * .7, .05, .012), a)
        P.bx(k, P.SAND2, (0, h * .94, 0), (r * 2.05, .06, r * 2.05)); P.bx(k, 0x17120f, (0, h * .94 + .06, 0), (r * 1.2, .008, r * 1.2)); [P.bx(k, c, (x * r * .7, h * .94 + .06, z * r * .7), (r * .35, h * .04, r * .35)) for x in (1, -1) for z in (1, -1)]; rauch and k.mark('smoke', (0, h + .06, 0))
def werk27(k, w, d, h):
    P.bruch(k, (0, 0, 0), w + .04, h * .34, d + .04, 0, P.BRU, 8, .3); P.bx(k, P.PUTZ, (0, h * .34, 0), (w, h * .66, d)); [P.pl(k, P.HZ if i % 2 else P.HZ3, (-w / 2 + w * (i + .5) / 6, h * .72, d / 2), (w / 6 * .9, h * .26, .02)) for i in range(6)]; P.fen(k, (0, h * .38, d / 2), min(.22, w * .3), h * .26, 0, P.SAND); [P.fen(k, (s * w / 2, h * .42, 0), min(.18, d * .3), h * .34, s * PI / 2, P.SAND) for s in (1, -1)]; glasdach(k, (0, h, 0), w + .14, d + .12, .3, max(3, round(w / .3)), 0, P.HZ2)
def turm27(k, p):
    with k.at((p[0], 0, p[2])): P.lat(k, [(.34, 0), (.29, .16), (.27, 1.75), (.33, 1.85), (.33, 2.25)], [P.BRU2, P.PUTZ, P.SAND, P.PUTZ], 10); P.lat(k, [(.283, 1.2), (.281, 1.3)], T, 10, cap=False); [P.fen(k, (math.sin(a) * .315, 1.95, math.cos(a) * .315), .12, .2, a, P.SAND, False) for a in (0, PI / 2, -PI / 2, PI)]; P.spitzhelm(k, (0, 2.25, 0), .62, 1.05, P.ZGB, .08, 3, lambda i, j: j == 1, True, 10)
def k4h27(k, B):
    w = B.w; Q = [(s * w * .5, w * .9) for s in (1, -1)]; [P.flagge27(k, (q[0], 0, q[1]), 1.15, .34, .32, .01 if q[0] < 0 else PI) for q in Q if AN.frei(B, *q, .08)]
OHNE = tuple(f'n27_{n}' for n in ('temple_1', 'market_1', 'know_0', 'tower_1', 'tower_0', 'castle_0', 'barracks_1', 'stable_1', 'range_1', 'arms_0'))
ALL = anbau(27, P, dict(w=P.PUTZ, z=P.SAND2, d=(P.ZGB[0], P.ZGB[2]), s=0x9c6a54, m=P.HZ2), turm27, dict(turm=(2.5, -2.45), licht=[(2.35, 1.95), (.62, 2.78)], wimpel=(1.9, 2.72), schlot=(2.58, -1.62), werk=(2.56, -.62, .6, .8), tank=(1.2, -1.75)), licht27, esse27, werk27, k4h=k4h27, ohne_dach=OHNE)
def ohne_uhr(f):
    """Bauten mit eigener Zeitglocke oder ohne freie Wand in der Mitte bekommen keine weitere Uhr"""
    def g(k):
        alt = AN.uhr, AI.uhr; AN.uhr = AI.uhr = lambda *a, **w: None
        try: f(k)
        finally: AN.uhr, AI.uhr = alt
    return g
for n in ('l5_hall_2_27', 'l5_n27_tower_1', 'l5_n27_tower_0', 'l5_n27_temple_1', 'l5_n27_market_1', 'l5_n27_know_0', 'l5_n27_stable_1', 'l5_n27_range_1', 'l5_n27_castle_0', 'l5_n27_barracks_1'): ALL[n] = ohne_uhr(ALL[n])
def tank_auf(f, p):
    """Wassertank an festem Platz p: beim Bürgerhaus trifft der übliche Platz die Fuge zwischen Haus und Anbau"""
    def g(k):
        alt = AN.tank; AN.tank = lambda k, _, *a, **w: alt(k, p, *a, **w)
        try: f(k)
        finally: AN.tank = alt
    return g
ALL['l5_fhome_27_2'] = tank_auf(ALL['l5_fhome_27_2'], (-.2, 2.5, -.35))
