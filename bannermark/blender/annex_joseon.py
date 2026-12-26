# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 21 Joseon (Gruppe l21), nach dem Muster von annex_imm.py: Steinlaternen, Ecktürme mit Ziegeldach,
# Seidenlaternen, Backsteinschlote mit Kalkfugen und Ziegelhütchen, Werkstätten im Fachwerk. Die Tabellen von annex_imm werden um 21 ergänzt, die übrigen Völker bleiben unberührt.
import annex as AN, annex_imm as AI, joseon as J
from annex import *
from annex_imm import h5, EIG, PLAN, TURM
EIG[21] = dict(w=0xf2ecdc, z=0xa63a2b, d=(0x676d70, 0x868b8c), s=0xb9b4a8, m=0x59402f)
def turm21(k, p):
    with k.at((p[0], 0, p[2])): J.quader21(k, (0, 0, 0), .8, .85, .8, 0, 3, .05); [J.saeule(k, (x * .27, .85, z * .27), .5, .035) for x in (1, -1) for z in (1, -1)]; k.box(J.GRUN, (0, 1.32, 0), (.68, .08, .68), b=0); k.box(T, (0, 1.34, 0), (.695, .035, .695), b=0, m='t'); J.giwa(k, (0, 1.38, 0), .62, .62, .42, .2, fest=True, gi=None, n=2, fs=.6); J.seidenlicht(k, (0, 1.02, 0), 1.)
TURM[21] = turm21; PLAN[21] = dict(turm=(2.42, -2.3), licht=[(1.05, 2.78), (.3, .3)], wimpel=(1.75, 2.78), schlot=(2.62, -1.5), werk=(1.7, 1.3, .75, .55), tank=(.2, -1.45))
_licht, _esse, _werk = AI.licht2, AI.esse2, AI.werk2
def licht21(k, f, p, s=1.):
    if f != 21: return _licht(k, f, p, s)
    J.laterne21(k, p, .92 * s)
def esse21(k, p, h, f, r=.16, rauch=True, n=9):
    if f != 21: return _esse(k, p, h, f, r, rauch, n)
    with k.at(p):
        w = r * 2.1; k.box(J.GRA2, (0, 0, 0), (w * 1.35, .16, w * 1.35), b=0); J.stumpf(k, J.ZIE, (0, .16, 0), w * 1.08, w * 1.08, w * .8, w * .8, h - .16); m = max(3, round(h / .42))
        for i in range(1, m): q = w * (1.08 - .28 * i / m) + .014; k.box(J.KALK if i % 3 else T, (0, h * i / m, 0), (q, .03 if i % 3 else .1, q), b=0, m='v' if i % 3 else 't')
        k.box(J.KALK, (0, h - .03, 0), (w * 1.0, .06, w * 1.0), b=0); [k.box(J.ZIE, (x * w * .36, h + .03, z * w * .36), (w * .16, .12, w * .16), b=0) for x in (1, -1) for z in (1, -1)]; lat_dach(k, h + .15, w); rauch and k.mark('smoke', (0, h + .34, 0))
def lat_dach(k, y, w): J.lat(k, [(w * .82, y), (w * .7, y + .02), (w * .12, y + .15), (0, y + .17)], [J.GIWA['c'], J.GIWA['c2'], J.KALK], 4, ph=PI / 4)
def werk21(k, p, f, w=1.1, d=.9, h=.85, ry=0):
    if f != 21: return _werk(k, p, f, w, d, h, ry)
    with k.at(p, ry): k.box(J.GRA2, (0, 0, 0), (w + .06, .1, d + .06), b=0); J.wand(k, (0, .1, 0), w, d, h - .1, 'fbf' if w > 1 else 'bf', 'f'); glasdach(k, (0, h, 0), w + .16, d + .14, .32, max(3, round(w / .3)), 0, 0x59402f)
def h4_21(k, B, f):
    P = PLAN[f]; x, z = P['turm']; [turm21(k, (q * x, 0, z)) for q in (1, -1)]; [J.laterne21(k, (q * x, 0, z), 1.05) for x, z in P['licht'][:1] for q in (1, -1)]
    x, z = P['wimpel']; [(k.rod(ROT_, (q * x, 0, z), (q * x, 1.85, z), .035, 6), k.ball(GOLD, (q * x, 1.9, z), .06, 0)) for q in (1, -1)]
    for i in range(1, 8): t = i / 8; J.seidenlicht(k, (-x + 2 * x * t, 1.44 - .5 * t * (1 - t), z), .85)
    k.tube(ROPE, [(-x + 2 * x * i / 8, 1.8 - .55 * (i / 8) * (1 - i / 8), z) for i in range(9)], .01, 3)
    for q in (1, -1): J.standarte(k, (q * 1.0, 0, .75), 1.9, .4, .6, GOLD, zier=True, r=q)
    x, y, z = B.peak(); AN.spitze(k, (0, B.y(0, z) - .05, z), 1.)
ROT_ = J.ROT
def k4h21(k, B, f):
    """Wohnhaus der Kaiserzeit: Steinlaternen, Seidenlaternen an der Leine, Knauf auf dem First"""
    w = B.w; [J.laterne21(k, (x, 0, z), .75) for x, z in AN.ecken(B, 1)]; x, y, z = B.peak(); AN.spitze(k, (x, y - .04, z), .7); P = [(s * w * .5, w * .9) for s in (1, -1)]
    if all(AN.frei(B, *q, .08) for q in P): [k.rod(ROT_, (q[0], 0, q[1]), (q[0], 1.15, q[1]), .025, 5) for q in P]; k.tube(ROPE, [(P[0][0] + (P[1][0] - P[0][0]) * i / 6, 1.12 - .4 * (i / 6) * (1 - i / 6), P[0][1]) for i in range(7)], .009, 3); [J.seidenlicht(k, (P[0][0] + (P[1][0] - P[0][0]) * i / 6, .8 - .4 * (i / 6) * (1 - i / 6), P[0][1]), .8) for i in (1, 2, 3, 4, 5)]
STROHDACH = {'fhome_21_0', 'fhome_21_0_b', 'fhome_21_0_c'}
def tank_boden(B):
    """Auf Stroh trägt kein Wassertank: Er steht auf eigenen Stützen im Hof, an der freien Stelle, die am weitesten hinten links liegt (rechts steht der Schlot)"""
    def t(k, p, h=1.3, r=.42, *a, **o):
        r = min(r, .3); w = B.w - r - .1; P = [(-w * i / 6, -w + 2 * w * j / 12) for i in range(-4, 7) for j in range(13)]
        P = [q for q in P if AN.frei(B, *q, r * 1.05) and AN.frei(B, *q, r * .6)]
        if P: x, z = min(P, key=lambda q: (q[1] + q[0] * .6)); tank(k, (x, 0, z), max(h, .75), r, *a, **o)
    return t
def mach21(fn, n, *a):
    """wie annex_imm.mach2, mit den Laternen, Schloten und Werkstätten von Volk 21 für die Dauer eines Baus"""
    innen = AI.mach2(fn, n, *a)
    def g(k):
        alt = AI.licht2, AI.esse2, AI.werk2, AN.tank; AI.licht2, AI.esse2, AI.werk2 = licht21, esse21, werk21
        if n in STROHDACH: AN.tank = tank_boden(AN.bau(n))
        try: innen(k)
        finally: AI.licht2, AI.esse2, AI.werk2, AN.tank = alt
    return g
AN.MODS.update(J.ALL); f = 21
ALL = {f'l4_hall_2_{f}': mach21(h4_21, f'hall_2_{f}', f), f'l5_hall_2_{f}': mach21(h5, f'hall_2_{f}', f)}
for n in [f'fhome_{f}_{l}{v}' for l in (0, 1, 2) for v in ('', '_b', '_c')]: ALL[f'l4_{n}'] = mach21(k4h21, n, f); ALL[f'l5_{n}'] = mach21(AN.k5, n, f, 'haus')
for q, art in AN.SMALL:
    n = f'n{f}_{q}'
    if n in AN.MODS: ALL[f'l4_{n}'] = mach21(AN.k4, n, f, art); ALL[f'l5_{n}'] = mach21(AN.k5, n, f, art)
