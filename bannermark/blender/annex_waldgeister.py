# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 46 Waldgeister (Gruppe l46), Mechanik in neuvolk.anbau: Laternen aus Birkenstämmchen mit Blütenkelch, Wachstämme mit Knospendach,
# Lampionranken zwischen lebenden Pfosten, Schlote aus hohlen Bäumen mit Harzringen, Saftmühlen unter Glasdach, Harzkessel mit Wurzelgurten.
from annex import *
import annex as AN, annex_imm as AI
import waldgeister as P
from neuvolk import anbau
from annex_schweiz import ohne_uhr, tank_auf
def licht46(k, p, s=1.):
    """Laterne: Birkenstamm mit Wurzelfuß, Band und offener Kelch mit Licht"""
    with k.at(p, 0, s):
        P.lat(k, [(.13, 0), (.06, .1), (.05, .5)], [P.RI2, P.BIR], 6, cap=False); P.lat(k, [(.062, .24), (.06, .36)], T, 6, cap=False); k.ball(P.GLIM, (0, .64, 0), .085, 1, 0, (0, 0, 0), m='g')
        for i in range(5): a = i / 5 * P.TAU; P.blatt(k, T if i % 2 == 0 else P.LB2, P.P2(a, .045, .48), P.P2(a, .75, 1), .27, .08, P.P2(a, -1, .3))
        P.zacken(k, T, .02, .86, .15, .74, .03, 6, 1.); [P.stange(k, P.RI2, P.P2(a, .045, .5), P.P2(a, .08, .8), .011, 3) for a in (.6, 2.7, 4.8)]
def esse46(k, p, h, r=.16, rauch=True, n=9):
    """Schlot: hohler Baum mit Wurzeln, Harzringe und Band in Spielerfarbe, gezackter Rand"""
    with k.at(p):
        P.rinde(k, [(0, r * 1.7, 0, 0), (h * .14, r * 1.15, 0, 0), (h * .55, r * .95, 0, 0), (h * .93, r * .85, 0, 0), (h, r * 1.05, 0, 0)], 9, P.STA2, P.RI2, tief=.07, oben=0x17120f); q = lambda y: r * (1.12 - .27 * y) * 1.06
        [P.lat(k, [(q(y), h * y), (q(y + b), h * (y + b))], c, 9, cap=False, m='g' if c == P.HARZ else None) for y, b, c in ((.36, .025, P.HARZ), (.46, .09, T), (.66, .025, P.HARZ))]; [P.schlauch(k, P.RI2, [P.P2(a, r * 1.1, h * .16), P.P2(a, r * 2.1, -.02)], [r * .4, r * .15], 4) for a in (.8, 2.4, 3.9, 5.5)]; P.pilze(k, P.P2(.3, r * 1.02, h * .3), .55, P.STEINP, 1); rauch and k.mark('smoke', (0, h + .06, 0))
def werk46(k, w, d, h):
    """Saftmühle: Kasten aus Flechtwerk zwischen vier Stämmchen, Glasdach darüber"""
    n = max(3, round(w / .16)); z = 4
    for (ax, bx_, L, D) in ((1, 0, w, d), (0, 1, d, w)):
        for e in (1, -1):
            m = max(3, round(L / .16)); V = lambda i, y: ((-L / 2 + L * i / m) if ax else e * D / 2, y, e * D / 2 if ax else (-L / 2 + L * i / m))
            for j in range(z): o = lambda i: tuple(a + b for a, b in zip((0, 0, 0), (0, 0, 0))); y0, y1 = h * j / z, h * (j + 1) / z; [P.two(k, [V(i, y0), V(i + 1, y0), V(i + 1, y1), V(i, y1)], [(0, 1, 2, 3)], (0xc09a5a, 0x8d6a38)[(i + j) % 2]) for i in range(m)]
    [P.stange(k, P.RI2, (a * w / 2, 0, b * d / 2), (a * w / 2, h, b * d / 2), .045, 5) for a in (1, -1) for b in (1, -1)]; k.box(T, (0, h - .07, 0), (w + .06, .07, d + .06), b=0, m='t')
    for e in (1, -1):
        with k.at((0, h * .5, e * (d / 2 + .0)), 0 if e > 0 else PI): P.rng(k, P.RI2, (0, 0, -.05), min(.17, h * .28), .1, 8); P.disc(k, P.GLIM, (0, 0, .056), min(.12, h * .2), 8, 'g')
    glasdach(k, (0, h, 0), w + .14, d + .12, .3, max(3, round(w / .3)), 0, P.RI3)
def turm46(k, p):
    """Wachstamm mit Knospendach"""
    with k.at((p[0], 0, p[2])): P.stamm(k, .27, 1.5, w=4, lang=1.5); [P.fenster(k, a, 1.0, .26, .075) for a in (0, 1.6, -1.6, PI)]; P.lat(k, [(.25, 1.42), (.42, 1.56), (.42, 1.61)], [P.RI2, P.KERN], 9, cap=P.KERN); [P.stange(k, P.RI2, P.P2(a, .3, 1.6), P.P2(a, .3, 1.95), .025, 4) for a in (.8, 2.35, 3.95, 5.5)]; k.ball(P.GLIM, (0, 1.76, 0), .1, 1, m='g'); P.knospe(k, .42, 1.92, .6, T, 5)
def lampions(k, B):
    w = B.w; Q = [(s * w * .5, w * .9) for s in (1, -1)]
    if not all(AN.frei(B, *q, .08) for q in Q): return
    [(P.schlauch(k, P.STA2, [(q[0], -.02, q[1]), (q[0] * 1.03, .6, q[1]), (q[0], 1.2, q[1])], [.05, .032, .024], 5), P.blatt(k, P.LB2, (q[0], 1.15, q[1]), (q[0], .8, .2), .18, .06)) for q in Q]; f = lambda t: (Q[0][0] + (Q[1][0] - Q[0][0]) * t, 1.17 - .6 * t * (1 - t), Q[0][1]); P.schlauch(k, P.LB, [f(i / 6) for i in range(7)], [.012] * 7, 3); [P.haengelampe(k, f(t), .8, c) for t, c in ((.2, T), (.4, P.GOLDL), (.6, T), (.8, P.GOLDL))]
OHNE = tuple(f'n46_{n}' for n in ('temple_1', 'market_1', 'know_0', 'tower_1', 'tower_0', 'castle_0', 'barracks_1', 'range_1', 'stable_1', 'siege_0', 'arms_0')) + tuple(f'fhome_46_{l}{v}' for l in (0, 1, 2) for v in ('', '_b', '_c')) + ('hall_2_46',)
ALL = anbau(46, P, dict(w=P.STA, z=P.KERN, d=(P.LB, P.LB2), s=P.RI2, m=P.RI2), turm46, dict(turm=(2.72, -1.35), licht=[(1.12, 2.72), (.5, 2.8)], wimpel=(1.9, 2.76), schlot=(2.72, -2.0), werk=(2.25, -2.3, .5, .7), tank=(1.0, -2.3)), licht46, esse46, werk46, k4h=lampions, ohne_dach=OHNE)
for n in ('hall_2_46', 'n46_market_1', 'n46_range_1', 'n46_stable_1', 'n46_know_0', 'n46_siege_0', 'n46_tower_0', 'n46_tower_1', 'n46_barracks_1', 'n46_temple_1'): ALL['l5_' + n] = ohne_uhr(ALL['l5_' + n])      # runde Stämme haben keine glatte Wand, die Uhr schwebte davor oder verdeckte die Eulenaugen
ALL['l5_n46_siege_0'] = tank_auf(ALL['l5_n46_siege_0'], (-.2, 0, -1.8)); ALL['l5_n46_range_1'] = tank_auf(ALL['l5_n46_range_1'], (1.85, 0, .55))      # sonst im Wurfbaum und vor den Zielscheiben
for v in ('', '_b', '_c'):                                              # Kessel auf runden Dächern stünde mit einem Bein in der Luft: hinten neben das Haus
    for l in (0, 1, 2): ALL[f'l5_fhome_46_{l}{v}'] = tank_auf(ALL[f'l5_fhome_46_{l}{v}'], (1.12, 0, -1.12))
ALL['l5_n46_barracks_1'] = tank_auf(ALL['l5_n46_barracks_1'], (0, 0, -1.98))
def streben(f, t):
    """Eisenstreben um den Anteil t verlängert, bis sie unter der Plattform anliegen"""
    def g(k):
        alt = k.beam; k.beam = lambda c, a, b, *r, **w: alt(c, a, tuple(q + (q - p) * t for p, q in zip(a, b)), *r, **w)
        try: f(k)
        finally: del k.beam
    return g
ALL['l5_n46_tower_0'] = streben(ALL['l5_n46_tower_0'], .1)
