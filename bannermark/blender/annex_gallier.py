# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 34 Gallier (Gruppe l34), Mechanik in neuvolk.anbau: Bronzelaternen auf gewundenen Pfosten, runde Lehmtürme mit Strohkegel und Bronzereif,
# karierte Fahnen, Schlote aus Bruchstein im Balkenrost mit Bronzebändern, Werkstätten mit bemaltem Lehm unter Glasdach. Der Stil des Oppidums bleibt auch in der Dampfzeit.
from annex import *
import annex as AN, annex_imm as AI
import gallier as P
from neuvolk import anbau
def licht34(k, p, s=1.):
    x, y, z = p; P.bx(k, P.BRU2, (x, y, z), (.2 * s, .08 * s, .2 * s)); P.pfosten(k, (x, y + .08 * s, z), .62 * s, .042 * s, P.EICH3, T, None); P.lat(k, [(.05 * s, .68 * s), (.1 * s, .74 * s), (.1 * s, .77 * s)], P.BRZ, 6, (x, y, z), cap=P.BRZ); k.box(GLOW, (x, y + .77 * s, z), (.11 * s, .15 * s, .11 * s), b=0, m='g'); [k.box(P.BRZ, (x + a * .06 * s, y + .77 * s, z + b * .06 * s), (.02 * s, .16 * s, .02 * s), b=0) for a in (1, -1) for b in (1, -1)]; k.cone(P.BRZ, (x, y + .92 * s, z), .125 * s, .12 * s, 6)
def esse34(k, p, h, r=.16, rauch=True, n=9):
    with k.at(p):
        P.murus(k, (0, 0, 0), r * 2.3, h * .4, r * 2.3, 0, dicht=.8); P.lat(k, [(r * 1.02, h * .4), (r * .78, h * .92), (r * .98, h * .95), (r * .98, h)], [P.BRU, P.BRZ, P.BRZ], n, cap=0x17120f); [P.lat(k, [(r * (1.06 - .24 * q), h * (.4 + .52 * q)), (r * (1.05 - .24 * q), h * (.4 + .52 * q) + .05)], c, n, cap=False) for q, c in ((.2, P.BRZ), (.7, P.BRZ))]; P.lat(k, [(r * .98, h * .62), (r * .94, h * .7)], T, n, cap=False)
        for i in range(6): a = i * 2.4; q = (i + .5) / 6; P.pl(k, mix(P.BRU2, P.BRU3, k.R()), (math.sin(a) * r * (1. - .2 * q), h * (.42 + .44 * q), math.cos(a) * r * (1. - .2 * q)), (r * .6, .05, .015), a)
        rauch and k.mark('smoke', (0, h + .06, 0))
def werk34(k, w, d, h):
    P.murus(k, (0, 0, 0), w + .04, h * .3, d + .04, 0, dicht=.7); P.bx(k, P.LEHM, (0, h * .3, 0), (w, h * .7, d)); [P.bx(k, P.EICH2, (x * w / 2, h * .3, z * d / 2), (.07, h * .7, .07)) for x in (1, -1) for z in (1, -1)]; P.band_(k, (0, h * .84, d / 2), w - .05, h * .13); P.fensterg(k, (0, h * .42, d / 2), min(.22, w * .3), h * .28); [P.fensterg(k, (s * w / 2, h * .42, 0), min(.18, d * .3), h * .32, s * PI / 2) for s in (1, -1)]; glasdach(k, (0, h, 0), w + .14, d + .12, .3, max(3, round(w / .3)), 0, P.BRZ)
def turm34(k, p):
    with k.at((p[0], 0, p[2])): P.turm_(k, .3, .95, .95, 1.05, 10, P.BAHN, None, (0, PI / 2, -PI / 2), 'ball', 4)
def k4h34(k, B):
    w = B.w; Q = [(s * w * .5, w * .9) for s in (1, -1)]; [P.flagge(k, (q[0], 0, q[1]), 1.1, .34, .32, .01 if q[0] < 0 else PI) for q in Q if AN.frei(B, *q, .08)]
OHNE = tuple(f'n34_{n}' for n in ('temple_1', 'market_1', 'know_0', 'tower_1', 'tower_0', 'castle_0', 'barracks_1', 'stable_1', 'range_1', 'arms_0', 'siege_0')) + ('hall_2_34',) + tuple(f'fhome_34_{n}' for n in ('0', '0_c', '1', '1_c', '2_c'))
ALL = anbau(34, P, dict(w=P.LEHM, z=P.BRU2, d=(P.STROH, P.STROH2), s=P.BRU, m=P.EICH2), turm34, dict(turm=(2.5, -2.45), licht=[(2.35, 1.95), (1.3, 2.85)], wimpel=(1.9, 2.85), schlot=(2.58, -1.62), werk=(2.56, -.62, .6, .8), tank=(1.2, -1.75)), licht34, esse34, werk34, k4h=k4h34, ohne_dach=OHNE)
def ohne_uhr(f):
    """Strohdächer, Firstbalken und Türen lassen keinen Platz für eine Uhr an der Wand; nur die Uhr am eigenen Mast (Höhe 1,55) bleibt"""
    def g(k):
        alt = AN.uhr, AI.uhr; u = lambda k, p, *a, **w: alt[0](k, p, *a, **w) if abs(p[1] - 1.55) < 1e-6 else None; AN.uhr = AI.uhr = u
        try: f(k)
        finally: AN.uhr, AI.uhr = alt
    return g
for n in [n for n in ALL if n.startswith('l5_') and 'fhome' not in n]: ALL[n] = ohne_uhr(ALL[n])
def ohne_hang(f):
    """Der Turm trägt schon Tücher und Schilde; ein Banner an dieser Stelle hinge auf dem Strohdach"""
    def g(k):
        alt = AN.hang; AN.hang = lambda *a, **w: None
        try: f(k)
        finally: AN.hang = alt
    return g
for n in ('l4_n34_tower_0', 'l4_n34_tower_1'): ALL[n] = ohne_hang(ALL[n])
