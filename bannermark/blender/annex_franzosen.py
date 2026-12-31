# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 28 Franzosen (Gruppe l28), Mechanik in neuvolk.anbau: Pariser Kandelaber mit Goldlilie, runde Ecktürme mit Schieferhelm,
# Fahnen mit Lilien, Kamine aus Backstein und Kalkstein, Werkstätten mit Mansarddach aus Glas.
from annex import *
import annex as AN, annex_imm as AI
import franzosen as P
from neuvolk import anbau
def licht28(k, p, s=1.):
    x, y, z = p; P.lat(k, [(.12 * s, 0), (.1 * s, .1 * s), (.05 * s, .16 * s), (.035 * s, .7 * s), (.07 * s, .76 * s)], [P.KALK2, 0x2f4038, 0x2f4038, GOLD], 6, p); P.lat(k, [(.046 * s, .42 * s), (.046 * s, .49 * s)], T, 6, p, cap=False); P.lat(k, [(.05 * s, .77 * s), (.085 * s, .94 * s)], GLOW, 6, p, m='g', cap=False); P.lat(k, [(.105 * s, .94 * s), (.03 * s, 1.05 * s)], 0x2f4038, 6, p); P.lilie(k, (x, y + 1.02 * s, z), .15 * s, 0, GOLD, False, True)
def esse28(k, p, h, r=.16, rauch=True, n=9):
    with k.at(p):
        c = P.ROTS; P.bx(k, P.KALK3, (0, 0, 0), (r * 2.4, h * .12, r * 2.4)); P.bx(k, c, (0, h * .12, 0), (r * 1.95, h * .32, r * 1.95)); P.bx(k, P.KALK2, (0, h * .44, 0), (r * 2.15, .06, r * 2.15)); P.lat(k, [(r * .95, h * .44 + .06), (r * .74, h * .93)], c, 8, ph=PI / 8); P.lat(k, [(r * .87, h * .68), (r * .85, h * .75)], T, 8, ph=PI / 8, cap=False); P.lat(k, [(r * .88, h * .62), (r * .87, h * .645)], P.KALK2, 8, ph=PI / 8, cap=False); P.quader(k, r * 1.95, h * .3, r * 1.95, 3, h * .12)
        P.lat(k, [(r * .8, h * .92), (r * 1.02, h * .96), (r * 1.02, h)], P.KALK2, 8, ph=PI / 8, cap=0x17120f); rauch and k.mark('smoke', (0, h + .06, 0))
def werk28(k, w, d, h):
    P.bx(k, P.KALK3, (0, 0, 0), (w + .06, .1, d + .06)); P.bx(k, P.ROTS, (0, .1, 0), (w, h - .1, d)); P.quader(k, w, h - .12, d, 4, .1); P.bx(k, P.KALK2, (0, h - .06, 0), (w + .1, .07, d + .1)); P.rundtor(k, (0, .04, d / 2), min(.3, w * .4), h * .62); [P.fen28(k, (s * w / 2, h * .32, 0), min(.18, d * .3), h * .38, s * PI / 2) for s in (1, -1)]; glasdach(k, (0, h, 0), w + .1, d + .1, .32, max(3, round(w / .3)), 0, 0x2f4038)
def turm28(k, p):
    with k.at((p[0], 0, p[2])): P.rundturm(k, (0, 0, 0), .3, 2.45, 1.15, 10, P.SCHI, True, ((0, .45), (0, .7), (PI / 2 * (1 if p[0] > 0 else -1), .7)), lambda i, j: j == 1, 'fahne', P.KALK, .2, 4)
def k4h28(k, B):
    w = B.w; [P.fahne28(k, (q[0], 0, q[1]), 1.2, .34, .27, .01 if q[0] < 0 else PI) for q in [(s * w * .5, w * .9) for s in (1, -1)] if AN.frei(B, *q, .08)]
OHNE = tuple(f'n28_{n}' for n in ('temple_1', 'market_1', 'know_0', 'tower_1', 'tower_0', 'castle_0', 'barracks_1', 'stable_1', 'range_1', 'arms_0', 'siege_0'))
ALL = anbau(28, P, dict(w=P.KALK, z=P.KALK2, d=(P.SCHI[0], P.SCHI[2]), s=P.ROTS, m=0x2f4038), turm28, dict(turm=(2.5, -2.45), licht=[(2.7, 1.45), (.95, 1.2)], wimpel=(1.85, 2.52), schlot=(2.6, -1.62), werk=(2.56, .2, .6, .62), tank=(1.72, -1.5)), licht28, esse28, werk28, k4h=k4h28, ohne_dach=OHNE)
def ohne_uhr(f, was='uhr'):
    """Bauten ohne freie Wand in der Mitte bekommen keine Uhr"""
    def g(k):
        alt = getattr(AN, was), getattr(AI, was); nix = lambda *a, **w: None; setattr(AN, was, nix); setattr(AI, was, nix)
        try: f(k)
        finally: setattr(AN, was, alt[0]); setattr(AI, was, alt[1])
    return g
for n in ('hall_2_28', 'n28_tower_1', 'n28_tower_0', 'n28_temple_1', 'n28_market_1', 'n28_know_0', 'n28_stable_1', 'n28_range_1', 'n28_castle_0', 'n28_barracks_1', 'n28_siege_0'): ALL['l5_' + n] = ohne_uhr(ALL['l5_' + n])
for n in ('l4_n28_tower_0', 'l4_n28_tower_1'): ALL[n] = ohne_uhr(ALL[n], 'hang')      # Türme tragen schon einen Behang oder ein Wappen
def tank_auf(f, p):
    """Wassertank an festem Platz p, wo der übliche Platz auf Kamin, Ofen oder Scheibenstand fällt"""
    def g(k):
        alt = AN.tank; AN.tank = lambda k, _, *a, **w: alt(k, p, *a, **w)
        try: f(k)
        finally: AN.tank = alt
    return g
for n, p in dict(n28_siege_0=(-.15, 1.95, -1.3), n28_range_1=(-.25, 2.5, -1.1), fhome_28_2=(.12, 2.75, -.52), fhome_28_0=(-.5, 1.85, -.5), fhome_28_1_b=(.1, 2.12, -.55), fhome_28_2_c=(.25, 2.8, -.5)).items(): ALL['l5_' + n] = tank_auf(ALL['l5_' + n], p)
