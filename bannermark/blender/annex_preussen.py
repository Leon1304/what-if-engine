# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 31 Preußen (Gruppe l31), Mechanik in neuvolk.anbau: gusseiserne Kandelaber auf Sandsteinsockeln, runde Ecktürme mit Kupferhaube,
# Fahnen mit Adler, runde gelbe Backsteinschlote mit Bauchbinde in Spielerfarbe, Werkhallen aus Backstein mit Rundbogenfenstern und Glasdach.
from annex import *
import annex as AN, annex_imm as AI
import preussen as P
from neuvolk import anbau
from annex_schweiz import ohne_uhr, tank_auf
GELB = 0xd0a45e
def licht31(k, p, s=1.):
    """Kandelaber mit zwei Armen nach Schinkels Art"""
    x, y, z = p; P.bx(k, P.SOC2, (x, y, z), (.24 * s, .07 * s, .24 * s)); P.lat(k, [(.085 * s, .07 * s), (.06 * s, .2 * s), (.03 * s, .26 * s), (.022 * s, .84 * s)], [P.SOC, P.GUSS, P.GUSS], 6, (x, y, z), cap=P.GUSS); P.lat(k, [(.036 * s, .5 * s), (.036 * s, .57 * s)], T, 6, (x, y, z), cap=False)
    for q in (1, -1): k.tube(P.GUSS, [(x, y + .74 * s, z), (x + q * .1 * s, y + .74 * s, z), (x + q * .15 * s, y + .82 * s, z)], .013 * s, 4); P.lat(k, [(.03 * s, .82 * s), (.055 * s, .94 * s)], GLOW, 6, (x + q * .15 * s, y, z), cap=False, m='g'); P.lat(k, [(.07 * s, .94 * s), (0, 1.03 * s)], P.GUSS, 6, (x + q * .15 * s, y, z))
    k.ball(GOLD, (x, y + .88 * s, z), .035 * s, 0)
def esse31(k, p, h, r=.16, rauch=True, n=9):
    """Runder Schlot aus gelbem Backstein auf rotem Sockel, Bauchbinde und Kopf mit Zierkranz"""
    with k.at(p):
        P.bx(k, P.SOC2, (0, 0, 0), (r * 2.5, h * .05, r * 2.5)); P.bx(k, P.BACK, (0, h * .05, 0), (r * 2.1, h * .24, r * 2.1)); P.bx(k, P.WP2, (0, h * .29, 0), (r * 2.3, .05, r * 2.3)); [P.blende(k, (math.sin(a) * r * 1.05, h * .08, math.cos(a) * r * 1.05), r * .9, h * .18, a) for a in (0, PI / 2, -PI / 2)]
        P.lat(k, [(r * .95, h * .29 + .05), (r * .8, h * .62), (r * .84, h * .62), (r * .82, h * .69), (r * .77, h * .69), (r * .68, h * .9), (r * .98, h * .94), (r * .98, h * .98), (r * .62, h * .98), (r * .6, h * .93)], [GELB, GELB, T, T, GELB, P.BACK, P.WP2, P.BACK, 0x17120f], 9, cap=0x17120f); rauch and k.mark('smoke', (0, h + .06, 0))
def werk31(k, w, d, h):
    """Werkhalle: Backstein, weiße Lisenen, Rundbogenfenster, Glasdach"""
    P.bx(k, P.SOC2, (0, 0, 0), (w + .06, .08, d + .06)); P.bx(k, P.BACK, (0, .08, 0), (w, h - .08, d)); P.bx(k, P.WP, (0, h - .06, 0), (w + .06, .06, d + .06)); P.bx(k, T, (0, h * .3, 0), (w + .012, .035, d + .012)); [P.bx(k, P.BACK3, (x * (w / 2 - .03), .08, z * (d / 2 - .03)), (.1, h - .14, .1)) for x in (1, -1) for z in (1, -1)]
    for a, D, L in ((0, d, w), (PI / 2, w, d), (-PI / 2, w, d)):
        with k.at((0, h * .38, 0), a): q = min(.24, L * .34); P.pl(k, P.WP, (0, -.02, D / 2), (q + .06, h * .26, .02)); P.disc_half(k, P.WP, (0, h * .24, D / 2 + .02), q / 2 + .03, 7); P.qd(k, GLOW, (0, .0, D / 2 + .024), (q, h * .24), 'g'); P.disc_half(k, GLOW, (0, h * .24, D / 2 + .026), q / 2, 7); P.qd(k, P.GUSS, (0, 0, D / 2 + .029), (.018, h * .3)); P.qd(k, P.GUSS, (0, h * .12, D / 2 + .03), (q, .016))
    glasdach(k, (0, h, 0), w + .14, d + .12, .3, max(3, round(w / .3)), 0, P.GUSS)
def turm31(k, p):
    """Runder Eckturm: Ockerputz, weiße Gurte, Kupferhaube"""
    with k.at((p[0], 0, p[2])): P.lat(k, [(.36, 0), (.34, .16)], P.SOC, 10); P.lat(k, [(.29, .16), (.29, 2.2)], P.OCK, 10); [P.lat(k, [(.305, y), (.305, y + .06)], P.WP, 10, cap=False) for y in (.95, 1.62)]; [P.fenster(k, (math.sin(a) * .272, y, math.cos(a) * .272), .12, .26, a) for a in (0, PI / 2, PI, -PI / 2) for y in (.5, 1.18, 1.78)]; P.lat(k, [(.35, 2.2), (.35, 2.28), (.36, 2.36), (.34, 2.5), (.2, 2.72), (.08, 2.82), (.075, 2.92), (0, 3.12)], [P.WP, T, P.KUP, P.KUP, P.KUP2, P.WP, P.KUP], 10); k.ball(GOLD, (0, 3.14, 0), .04, 0)
def k4h31(k, B):
    w = B.w; [P.flagge31(k, (q[0], 0, q[1]), 1.25, .4, .34, .01 if q[0] < 0 else PI) for q in [(s * w * .5, w * .9) for s in (1, -1)] if AN.frei(B, *q, .08)]
OHNE = tuple(f'n31_{n}' for n in ('temple_1', 'market_1', 'know_0', 'tower_1', 'tower_0', 'castle_0', 'barracks_1', 'stable_1', 'range_1', 'arms_0', 'siege_0'))
ALL = anbau(31, P, dict(w=P.WP, z=P.WP2, d=(P.ZR[0], P.ZR[2]), s=GELB, m=P.GUSS), turm31, dict(turm=(2.52, -2.5), licht=[(2.45, 2.1), (.62, 2.8)], wimpel=(1.9, 2.76), schlot=(2.62, -1.6), werk=(2.56, -.62, .56, .8), tank=(1.2, -1.6)), licht31, esse31, werk31, k4h=k4h31, ohne_dach=OHNE)
for n in ('l5_hall_2_31', 'l5_n31_tower_1', 'l5_n31_tower_0', 'l5_n31_temple_1', 'l5_n31_market_1', 'l5_n31_know_0', 'l5_n31_stable_1', 'l5_n31_range_1', 'l5_n31_castle_0', 'l5_n31_barracks_1'): ALL[n] = ohne_uhr(ALL[n])
def ohne(f, *N):
    """Ohne die genannten Anbauteile: am Stadtturm verdeckte das Wandbanner die Turmuhr"""
    def g(k):
        alt = {(M, n): getattr(M, n) for M in (AN, AI) for n in N if hasattr(M, n)}
        for M, n in alt: setattr(M, n, lambda *a, **w: None)
        try: f(k)
        finally: [setattr(M, n, v) for (M, n), v in alt.items()]
    return g
ALL['l4_n31_tower_1'] = ohne(ALL['l4_n31_tower_1'], 'hang')
def tank_statt_schwung(f, p):
    """Gewehrmanufaktur: Das Schwungrad steckte halb hinter dem Haus, dafür steht ein Wassertank auf dem First"""
    def g(k):
        alt = AN.schwung; AN.schwung = lambda k, *a, **w: AN.tank(k, p, .5, .3)
        try: f(k)
        finally: AN.schwung = alt
    return g
ALL['l5_n31_arms_0'] = tank_statt_schwung(ALL['l5_n31_arms_0'], (-.65, 1.62, -.75))
