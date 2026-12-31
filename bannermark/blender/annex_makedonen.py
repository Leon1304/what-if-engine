# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 38 Makedonen (Gruppe l38), Mechanik in neuvolk.anbau: Säulenleuchten mit Bronzeschale, Quadertürme mit Zeltdach,
# Schornsteine als hohe Säulen auf Sockel mit goldenem Blätterkranz, Werkstätten mit Halbsäulen, blauem Fries und gläsernem Tonnendach.
from annex import *
import annex as AN, annex_imm as AI
import makedonen as P
from neuvolk import anbau
def licht38(k, p, s=1.):
    """Schlanke Säule, darauf Bronzeschale mit Licht unter kleiner Palmette"""
    x, y, z = p
    with k.at(p, 0, s): P.bx(k, P.MA3, (0, 0, 0), (.22, .07, .22)); P.lat(k, [(.075, .07), (.05, .12), (.042, .56), (.07, .6)], [P.MA2, P.MA, P.MA], 7, cap=False); P.bx(k, P.BL, (0, .6, 0), (.15, .035, .15)); P.lat(k, [(.04, .635), (.1, .69), (.105, .72)], P.BRO2, 8, cap=False); k.ball(GLOW, (0, .74, 0), (.08, .075, .08), 0, 0, m='g'); P.bx(k, T, (0, .5, 0), (.1, .05, .1)); [k.rod(P.BRO, (a * .085, .7, b * .085), (a * .05, .86, b * .05), .01, 3) for a in (1, -1) for b in (1, -1)]; k.cone(P.BRO2, (0, .85, 0), .08, .09, 7)
PLATZ = {}                                                             # fester Platz für den Schornstein, wenn die Ecke belegt ist (Festung)
def esse38(k, p, h, r=.16, rauch=True, n=9):
    """Schornstein als Säule: Quadersockel, kannelierter Schaft, blauer Hals, goldener Blätterkranz"""
    p = PLATZ.get('esse') or p
    with k.at(p):
        P.bx(k, P.QU3, (0, 0, 0), (r * 2.7, h * .05, r * 2.7)); P.bx(k, P.QU, (0, h * .05, 0), (r * 2.3, h * .2, r * 2.3)); P.bx(k, T, (0, h * .2, 0), (r * 2.36, h * .035, r * 2.36)); P.bx(k, P.MA, (0, h * .25, 0), (r * 2.6, h * .025, r * 2.6)); P.lat(k, [(r * 1.15, h * .275), (r * .95, h * .31), (r * .78, h * .86)], [P.MA2, P.MA], 10, cap=False)
        for y in (.45, .62): q = 1.0 - (y - .31) * .31; P.lat(k, [(r * q, h * y), (r * q * .99, h * (y + .025))], T if y < .5 else P.BL, 10, cap=False)
        P.lat(k, [(r * .82, h * .86), (r * .82, h * .9)], P.BL, 10, cap=False); P.lat(k, [(r * .8, h * .9), (r * 1.15, h * .97), (r * 1.15, h)], [P.BRO2, P.MA], 10, cap=0x17120f); [k.add([(math.sin(a - .22) * r * .84, h * .89, math.cos(a - .22) * r * .84), (math.sin(a + .22) * r * .84, h * .89, math.cos(a + .22) * r * .84), (math.sin(a) * r * 1.3, h * .985, math.cos(a) * r * 1.3)], [(0, 1, 2)], P.GOLD, jit=.04) for a in [i / 8 * TAU for i in range(8)]]; rauch and k.mark('smoke', (0, h + .06, 0))
def werk38(k, w, d, h):
    P.bx(k, P.MA3, (0, 0, 0), (w + .08, .09, d + .08)); P.bx(k, P.PZ, (0, .09, 0), (w, h - .09, d)); P.bx(k, P.KRA, (0, .09, 0), (w + .02, .13, d + .02)); P.fries(k, w, d, h - .18, .12, abst=.18); m = 2 if w > .7 else 1
    for x in ([-w * .24, w * .24] if m > 1 else [0]):
        with k.at((x, .24, d / 2)): b, hh = min(.24, w * .3), h - .24 - .28; P.qd(k, P.MA, (0, -.03, .012), (b + .07, hh + .07)); P.qd(k, GLOW, (0, 0, .018), (b, hh), 'g'); [P.qd(k, P.HOD, (q, 0, .023), (.016, hh)) for q in (-b / 6, b / 6)]; P.qd(k, P.HOD, (0, hh * .5, .024), (b, .016))
    [P.bx(k, P.MA, (x * (w / 2 - .035), .09, d / 2 - .02), (.09, h - .27, .1)) for x in (1, -1)]; tonnenglas(k, (0, h + .03, 0), w, d)
def tonnenglas(k, p, w, d, n=6):
    """Gläsernes Tonnendach mit Bronzerippen"""
    r = w / 2; hh = min(.32, r * .8); A = [(-math.cos(i / n * PI) * r, math.sin(i / n * PI) * hh) for i in range(n + 1)]
    with k.at(p):
        for i in range(n): (a, b), (c, e) = A[i], A[i + 1]; k.add([(a, b, d / 2), (c, e, d / 2), (c, e, -d / 2), (a, b, -d / 2)], [(0, 1, 2, 3)], 0xa8d4e0 if i % 2 else 0x8cc0d2, jit=.03)
        for z in (d / 2, 0, -d / 2): [k.beam(P.BRO if z else T, (a, b, z), (c, e, z), .035, .04, 0, m='v' if z else 't') for (a, b), (c, e) in zip(A, A[1:])]
        for q in (1, -1): k.add([(x, y, q * d / 2) for x, y in A], [tuple(range(n + 1))[::-1] if q > 0 else tuple(range(n + 1))], P.PZ); P.stern(k, (0, hh * .4, q * (d / 2 + .004)), hh * .36, 0 if q > 0 else PI, P.GOLD, 8)
def turm38(k, p): P.turm(k, (p[0], 0, p[2]), .56, 1.6, None, 0, 'zelt', True, .36, 1)
ALL = anbau(38, P, dict(w=P.PZ, z=P.BL, d=(P.BL, 0x4f7fc4), s=P.QU, m=P.HO2), turm38, dict(turm=(2.6, -2.72), licht=[(1.42, 2.72), (2.1, 2.72)], wimpel=(2.42, 2.78), schlot=(1.34, -2.75), werk=(2.5, 1.42, .55, .55), tank=(-1.34, -2.72)), licht38, esse38, werk38,
            ohne_dach=tuple(f'n38_{n}' for n in ('barracks_1', 'range_1', 'stable_1', 'market_1', 'temple_1', 'know_0', 'castle_0', 'siege_0', 'arms_0', 'tower_0', 'tower_1')))
def ohne(f, *was):
    """Bauten, an denen Uhr oder Tank keinen sinnvollen Platz haben (Giebelstern, Belagerungsturm, Zeltdach)"""
    def g(k):
        alt = [(M, w, getattr(M, w)) for M in (AN, AI) for w in was]; [setattr(M, w, lambda *a, **v: None) for M, w, _ in alt]
        try: f(k)
        finally: [setattr(*a) for a in alt]
    return g
def tank_auf(f, p, q=1.):
    """Wassertank an festem Platz p, q = Größe"""
    def g(k):
        alt = AN.tank, AI.tank; AN.tank = AI.tank = lambda k, _, h, r, *a, **w: alt[0](k, p, h * q, r * q, *a, **w)
        try: f(k)
        finally: AN.tank, AI.tank = alt
    return g
ALL['l5_n38_siege_0'] = tank_auf(ohne(ALL['l5_n38_siege_0'], 'uhr'), (.36, 0, -1.95), .85); ALL['l5_n38_know_0'] = ohne(ALL['l5_n38_know_0'], 'uhr', 'rohr'); ALL['l5_n38_temple_1'] = ohne(ALL['l5_n38_temple_1'], 'uhr')
def esse_auf(f, p):
    def g(k):
        PLATZ['esse'] = p
        try: f(k)
        finally: PLATZ.clear()
    return g
ALL['l5_n38_barracks_1'] = ohne(ALL['l5_n38_barracks_1'], 'tank'); ALL['l5_n38_castle_0'] = esse_auf(ohne(ALL['l5_n38_castle_0'], 'tank', 'rohr'), (.45, 0, -2.2))
