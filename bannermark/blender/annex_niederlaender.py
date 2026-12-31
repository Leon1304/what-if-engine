# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 42 Niederländer (Gruppe l42), Mechanik in neuvolk.anbau: Grachtenlaternen auf Blausteinfuß, runde Backsteintürme mit weißen Bändern und
# blauer Haube, Fahnen mit Pfeilbündel, Schlote aus gelbem Ziegel mit weißem Band, Werkhallen aus Backstein mit Treppengiebeln und Glasdach.
from annex import *
import annex as AN, annex_imm as AI
import niederlaender as P
from neuvolk import anbau
from annex_schweiz import ohne_uhr
def licht42(k, p, s=1.):
    """Grachtenlaterne: grüner Pfosten mit Ring in Spielerfarbe, sechseckige Laterne mit Haube"""
    x, y, z = p; P.lat(k, [(.12 * s, 0), (.1 * s, .1 * s), (.055 * s, .16 * s)], P.BLST, 6, p, cap=P.BLST2); P.lat(k, [(.04 * s, .16 * s), (.026 * s, .72 * s)], P.GRZ, 6, p); P.lat(k, [(.042 * s, .5 * s), (.042 * s, .56 * s)], T, 6, p, cap=False); P.lat(k, [(.03 * s, .7 * s), (.075 * s, .76 * s)], P.GRZ, 6, p); P.lat(k, [(.065 * s, .76 * s), (.09 * s, .94 * s)], GLOW, 6, p, cap=False, m='g'); P.lat(k, [(.115 * s, .94 * s), (.05 * s, 1.03 * s), (0, 1.08 * s)], P.GRZ2, 6, p); k.ball(GOLD, (x, y + 1.1 * s, z), .028 * s, 0)
def esse42(k, p, h, r=.16, rauch=True, n=9):
    """Achteckiger Schlot aus gelbem Ziegel auf Backsteinsockel, weiße Bänder, Kopf in Spielerfarbe"""
    with k.at(p):
        P.bx(k, P.BLST, (0, 0, 0), (r * 2.5, h * .05, r * 2.5)); P.bx(k, P.ROS, (0, h * .05, 0), (r * 2.1, h * .24, r * 2.1)); [P.bx(k, P.WB, (0, h * t, 0), (r * 2.2, .04, r * 2.2)) for t in (.12, .2, .29)]
        P.lat(k, [(r * .95, h * .29 + .04), (r * .72, h * .86), (r * .95, h * .9), (r * .95, h * .97), (r * .62, h * .98), (r * .6, h * .93)], [P.GELB, P.WB, T, P.ROS2, 0x17120f], 8, ph=PI / 8, cap=0x17120f); [P.lat(k, [(r * (.96 - .33 * (t - .29)), h * t), (r * (.955 - .33 * (t - .29)), h * t + .05)], P.WB, 8, ph=PI / 8, cap=False) for t in (.45, .62, .78)]; rauch and k.mark('smoke', (0, h + .06, 0))
def werk42(k, w, d, h):
    """Werkhalle: Backstein mit weißen Bändern, Rundbogenfenster, Glasdach"""
    P.bx(k, P.BLST, (0, 0, 0), (w + .06, .08, d + .06)); P.bx(k, P.ROS, (0, .08, 0), (w, h - .08, d)); [P.bx(k, P.WB, (0, h * t, 0), (w + .02, .04, d + .02)) for t in (.34, .7)]; P.bx(k, P.WB, (0, h - .05, 0), (w + .07, .05, d + .07)); P.bx(k, T, (0, h * .5, 0), (w + .012, .03, d + .012))
    for a, D, L in ((0, d, w), (PI / 2, w, d), (-PI / 2, w, d)):
        with k.at((0, h * .3, 0), a): q = min(.24, L * .34); P.pl(k, P.WB, (0, -.02, D / 2), (q + .06, h * .34, .025)); P.disc_half(k, P.WB, (0, h * .32, D / 2 + .025), q / 2 + .03, 7); P.qd(k, GLOW, (0, 0, D / 2 + .029), (q, h * .32), 'g'); P.disc_half(k, GLOW, (0, h * .32, D / 2 + .031), q / 2, 7); P.qd(k, P.WB, (0, 0, D / 2 + .034), (.018, h * .4)); P.qd(k, P.WB, (0, h * .18, D / 2 + .035), (q, .016))
    glasdach(k, (0, h, 0), w + .14, d + .12, .3, max(3, round(w / .3)), 0, P.GRZ2)
def turm42_(k, p):
    """Runder Eckturm: Backstein, weiße Bänder, geschweifte blaue Haube"""
    with k.at((p[0], 0, p[2])): P.lat(k, [(.36, 0), (.34, .16)], P.BLST, 10); P.lat(k, [(.29, .16), (.29, 2.2)], P.ROS, 10); [P.lat(k, [(.305, y), (.305, y + .05)], P.WB, 10, cap=False) for y in (.42, .8, 1.18, 1.56, 1.94)]; [P.kf(k, (math.sin(a) * .272, y, math.cos(a) * .272), .12, .22, a, False, False) for a in (0, PI / 2, PI, -PI / 2) for y in (.52, 1.28)]; P.lat(k, [(.35, 2.2), (.37, 2.28), (.36, 2.36), (.3, 2.52), (.14, 2.7), (.1, 2.86), (0, 3.15)], [P.WB, T, P.DB[0], P.DB[2], P.DB[1], P.DB[0]], 10); k.ball(GOLD, (0, 3.17, 0), .04, 0)
LICHT, ESSE = licht42, esse42                                                         # laterne_an tauscht sie für einzelne Modelle
def k4h42(k, B):
    w = B.w; [P.flagge42(k, (q[0], 0, q[1]), 1.25, .42, .32, .01 if q[0] < 0 else PI) for q in [(s * w * .5, w * .9) for s in (1, -1)] if AN.frei(B, *q, .08)]
OHNE = tuple(f'n42_{n}' for n in ('temple_1', 'market_1', 'know_0', 'tower_1', 'tower_0', 'castle_0', 'barracks_1', 'stable_1', 'range_1', 'arms_0', 'siege_0'))
ALL = anbau(42, P, dict(w=P.WB, z=P.WB2, d=(P.DB[0], P.DB[2]), s=P.GELB, m=P.GRZ2), turm42_, dict(turm=(2.52, -2.5), licht=[(2.74, .3), (.85, 2.86)], wimpel=(2.76, 2.42), schlot=(2.62, -1.6), werk=(2.56, -.62, .56, .8), tank=(1.6, -1.75)), lambda k, p, s=1.: LICHT(k, p, s), lambda *a, **w: ESSE(*a, **w), werk42, k4h=k4h42, ohne_dach=OHNE)
for n in ('l5_hall_2_42', 'l5_n42_tower_1', 'l5_n42_tower_0', 'l5_n42_temple_1', 'l5_n42_market_1', 'l5_n42_know_0', 'l5_n42_stable_1', 'l5_n42_range_1', 'l5_n42_castle_0', 'l5_n42_barracks_1'): ALL[n] = ohne_uhr(ALL[n])
def ohne(f, *N):
    """Ohne die genannten Anbauteile"""
    def g(k):
        alt = {(M, n): getattr(M, n) for M in (AN, AI) for n in N if hasattr(M, n)}
        for M, n in alt: setattr(M, n, lambda *a, **w: None)
        try: f(k)
        finally: [setattr(M, n, v) for (M, n), v in alt.items()]
    return g
ALL['l4_n42_tower_1'] = ohne(ALL['l4_n42_tower_1'], 'hang')
from annex_schweiz import tank_auf
ALL['l5_n42_siege_0'] = tank_auf(ohne_uhr(ALL['l5_n42_siege_0']), (-.95, 2.02, -1.35))      # der Tank stand sonst auf dem Ofenschlot
def laterne_an(f, *Q):
    """Laternen an feste Plätze: der übliche Platz an der Ecke läge hier im Kanal oder im Graben"""
    def g(k):
        n = [0]
        def L(k, p, s=1.): n[0] += 1; n[0] <= len(Q) and licht42(k, Q[n[0] - 1], s)
        global LICHT; LICHT = L
        try: f(k)
        finally: LICHT = licht42
    return g
for n, Q in dict(l4_n42_castle_0=((-.62, .14, 2.86), (.62, .14, 2.86)), l4_fhome_42_0=((.48, 0, .82),), l4_fhome_42_0_c=((-.68, 0, .42),), l4_fhome_42_1_b=((1.26, 0, .4),), l4_fhome_42_2=((-.0, 0, .3),)).items(): ALL[n] = laterne_an(ALL[n], *Q)
def schlot_an(f, q):
    """Schlot an festen Platz: in der Schanze steht er im Hof hinter dem Zeughaus statt im Graben; Tank und Rohr entfallen, sie stünden auf Wall und Geschütz"""
    def g(k):
        global ESSE; ESSE = lambda k, p, h, *a, **w: esse42(k, q, h, *a, **w)
        try: f(k)
        finally: ESSE = esse42
    return g
ALL['l5_n42_castle_0'] = schlot_an(ohne(ALL['l5_n42_castle_0'], 'rohr', 'tank'), (0, .6, -1.42))
