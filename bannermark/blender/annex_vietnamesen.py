# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 44 Vietnamesen (Gruppe l44), Mechanik in neuvolk.anbau: Steinlaternen mit Seidenlampe und Ziegelhütchen, Trommeltürme aus Laterit mit Schwertspitzendach,
# Lampionschnüre an Bambusmasten, Schlote wie die Brennöfen von Bát Tràng mit Kalkringen, Werkstätten aus Backstein mit Sprossenfenstern und Glasdach.
from annex import *
import annex as AN, annex_imm as AI
import vietnamesen as P
from neuvolk import anbau
from annex_schweiz import ohne_uhr, tank_auf
def licht44_(k, p, s=1.):
    """Laternenpfeiler: Lateritsockel, gekalkter Schaft mit Farbfeld, leuchtendes Gehäuse, Dach mit vier Spitzen"""
    with k.at(p, 0, s): k.box(P.LAT, (0, 0, 0), (.24, .1, .24), b=0); k.box(P.KALK44, (0, .1, 0), (.13, .42, .13), b=0); [k.box(T, (0, .16, e * .067), (.07, .28, .008), b=0, m='t') for e in (1, -1)]; k.box(P.ZG45, (0, .52, 0), (.22, .04, .22), b=0); k.box(GLOW, (0, .56, 0), (.13, .16, .13), b=0, m='g'); [k.box(P.EIS44, (a * .07, .56, b * .07), (.024, .17, .024), b=0) for a in (1, -1) for b in (1, -1)]; P.lat(k, [(.2, .72), (.09, .8), (0, .89)], [P.MUI['c2'], P.MUI['c']], 4, ph=PI / 4); [k.cone(P.MUI['g'], (a * .135, .72, b * .135), .022, .08, 3, (b * .4, 0, -a * .4)) for a in (1, -1) for b in (1, -1)]
LICHT = licht44_
def licht44(k, p, s=1.): LICHT(k, p, s)
def esse44_(k, p, h, r=.16, rauch=True, n=9):
    """Schlot: Lateritsockel, unten bauchig wie ein Brennofen, Kalkringe, Band in Spielerfarbe, Kranz"""
    with k.at(p):
        k.box(P.LAT, (0, 0, 0), (r * 2.9, h * .07, r * 2.9), b=0); P.lat(k, [(r * 1.25, h * .07), (r * 1.45, h * .15), (r * 1.2, h * .26), (r * .98, h * .32), (r * .78, h * .9)], [P.ZG45, P.ZG45, P.ZG44, P.ZG44], 9, cap=False); q = lambda y: r * (.98 - .2 * (y - .32) / .58) + .012
        [P.lat(k, [(q(y), h * y), (q(y + b), h * (y + b))], c, 9, cap=False) for y, b, c in ((.34, .014, P.KALK44), (.5, .05, T), (.64, .014, P.KALK44), (.78, .014, P.KALK44))]; P.lat(k, [(r * .8, h * .88), (r * 1.15, h * .93), (r * 1.15, h * .97), (r * .85, h)], [P.LAT2, P.KALK44, P.ZG45], 9, cap=0x17120f); rauch and k.mark('smoke', (0, h + .06, 0))
ESSE = esse44_
def esse44(k, p, h, r=.16, rauch=True, n=9): ESSE(k, p, h, r, rauch, n)
def werk44(k, w, d, h): k.box(P.LAT, (0, 0, 0), (w + .06, .1, d + .06), b=0); P.bau44(k, (0, .1, 0), w, d, h - .1, 'CtC' if w > .8 else 'Ct', 'C', 'C', P.ZG44, brett=False); k.box(T, (0, h - .07, 0), (w + .03, .06, d + .03), b=0, m='t'); glasdach(k, (0, h, 0), w + .14, d + .12, .3, max(3, round(w / .3)), 0, P.EIS45)
def turm44(k, p):
    """Trommelturm"""
    with k.at((p[0], 0, p[2])): P.latm(k, (0, 0, 0), .5, 1.15, .5, 0, 4, .03); k.box(P.ZG45, (0, 1.15, 0), (.54, .05, .54), b=0); [P.rolle44(k, (0, .35, e * .24), .62, .2, 0 if e > 0 else PI) for e in (1, -1)]; [k.rod(P.ROT44, (x * .19, 1.2, z * .19), (x * .19, 1.66, z * .19), .03, 5) for x in (1, -1) for z in (1, -1)]; P.trommel44(k, (0, 1.2, 0), .11); k.box(T, (0, 1.62, 0), (.47, .06, .47), b=0, m='t'); P.dv(k, (0, 1.66, 0), .44, .44, .4, .2, lift=.16, dao=.2, fs=.5, gi=None, n=3)
def lampions(k, B):
    w = B.w; Q = [(s * w * .5, w * .9) for s in (1, -1)]
    if not all(AN.frei(B, *q, .08) for q in Q): return
    [k.rod(P.BAM2, (q[0], 0, q[1]), (q[0], 1.2, q[1]), .024, 5) for q in Q]; f = lambda t: (Q[0][0] + (Q[1][0] - Q[0][0]) * t, 1.17 - .6 * t * (1 - t), Q[0][1]); k.tube(ROPE, [f(i / 6) for i in range(7)], .009, 3); [P.ball44(k, (f(t)[0], f(t)[1] - .19, f(t)[2]), .68, c) for t, c in ((.2, T), (.4, P.ROT44), (.6, T), (.8, P.ROT44))]
OHNE = tuple(f'n44_{n}' for n in ('temple_1', 'market_1', 'know_0', 'tower_1', 'tower_0', 'castle_0', 'barracks_1', 'range_1', 'stable_1', 'siege_0', 'arms_0')) + ('fhome_44_2_b', 'fhome_44_0_c')
ALL = anbau(44, P, dict(w=P.ZG44, z=P.KALK44, d=(P.MUI['c'], P.MUI['c2']), s=P.LAT, m=P.EIS45), turm44, dict(turm=(2.72, -1.2), licht=[(1.12, 2.72), (.36, 2.8)], wimpel=(1.9, 2.76), schlot=(2.72, -1.95), werk=(2.25, -2.3, .5, .7), tank=(1.0, -2.1)), licht44, esse44, werk44, k4h=lampions, ohne_dach=OHNE)
for n in ('n44_market_1', 'n44_know_0', 'n44_tower_1', 'n44_tower_0', 'n44_temple_1', 'n44_range_1'): ALL['l5_' + n] = ohne_uhr(ALL['l5_' + n])      # die Uhr verdeckte Sternfenster und Wachstube oder schwebte vor dem Brückendach
def laterne_an(f, *Q):
    """Laternen an feste Plätze: der übliche Platz an der Ecke läge hier im Mauerturm"""
    def g(k):
        n = [0]
        def L(k, p, s=1.): n[0] += 1; n[0] <= len(Q) and licht44_(k, Q[n[0] - 1], s)
        global LICHT; LICHT = L
        try: f(k)
        finally: LICHT = licht44_
    return g
ALL['l4_n44_castle_0'] = laterne_an(ALL['l4_n44_castle_0'], (-1.2, 0, 2.96), (1.2, 0, 2.96))
