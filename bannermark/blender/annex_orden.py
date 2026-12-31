# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 33 Deutscher Orden (Gruppe l33), Mechanik in neuvolk.anbau: eiserne Laternen auf Ziegelsockeln mit weißer Blende, achteckige Ecktürme mit
# Spitzhelm, Fahnen in Spielerfarbe, Backsteinschlote mit schwarzem Rautenband, Werkstätten mit Pfeilern und Glasdach. Alles im Ordensstil, keine Zeichen der Neuzeit.
from annex import *
import annex as AN, annex_imm as AI
import orden as P
from neuvolk import anbau
def licht33(k, p, s=1.):
    x, y, z = p; P.bx(k, P.FST2, (x, y, z), (.22 * s, .08 * s, .22 * s)); P.bx(k, P.ZR, (x, y + .08 * s, z), (.15 * s, .32 * s, .15 * s)); P.blende33(k, (x, y + .12 * s, z + .078 * s), .07 * s, .24 * s); P.bx(k, P.ZR3, (x, y + .4 * s, z), (.2 * s, .04 * s, .2 * s)); k.rod(IRON, (x, y + .44 * s, z), (x, y + .84 * s, z), .018 * s, 5); P.lat(k, [(.028 * s, .54 * s), (.028 * s, .6 * s)], T, 6, (x, y, z), cap=False); k.box(GLOW, (x, y + .84 * s, z), (.11 * s, .15 * s, .11 * s), b=0, m='g'); [k.box(IRON, (x + a * .058 * s, y + .83 * s, z + b * .058 * s), (.018 * s, .17 * s, .018 * s), b=0) for a in (1, -1) for b in (1, -1)]; k.cone(IRON, (x, y + .99 * s, z), .12 * s, .12 * s, 4, ph=PI / 4)
def esse33(k, p, h, r=.16, rauch=True, n=9):
    """Schlot: Ziegelsockel mit Blenden, achteckiger Schaft mit glasiertem Rautenband, Kranz"""
    with k.at(p):
        P.bx(k, P.FST, (0, 0, 0), (r * 2.5, h * .1, r * 2.5)); P.bx(k, P.ZR, (0, h * .1, 0), (r * 2.05, h * .32, r * 2.05)); [P.blende33(k, (math.sin(a) * r * 1.03, h * .14, math.cos(a) * r * 1.03), r * .8, h * .23, a) for a in (0, PI / 2, PI, -PI / 2)]; P.bx(k, P.ZR3, (0, h * .42, 0), (r * 2.25, .05, r * 2.25)); P.lat(k, [(r * .98, h * .42 + .05), (r * .8, h * .9)], P.ZR, 8, ph=PI / 8, cap=False)
        for i in range(8):
            a = i * PI / 4
            with k.at((math.sin(a) * r * .835, h * .64, math.cos(a) * r * .835), a): P.raute33(k, 0, 0, r * .3, .002)
        P.lat(k, [(r * .9, h * .54), (r * .89, h * .57)], T, 8, ph=PI / 8, cap=False); P.lat(k, [(r * .8, h * .88), (r * 1.08, h * .93), (r * 1.08, h * .97), (r * .92, h)], [P.KALK, P.ZR3, P.SG], 8, ph=PI / 8, cap=0x17120f); rauch and k.mark('smoke', (0, h + .06, 0))
def werk33(k, w, d, h):
    P.ziegel33(k, (0, 0, 0), w, h, d, 0, h * .2, P.ZR, 5); P.bx(k, P.ZR3, (0, h - .05, 0), (w + .07, .05, d + .07)); n = max(1, round(w / .4)); [P.fen33(k, (-w / 2 + w * (i + .5) / n, h * .32, d / 2 + .003), min(.22, w / n * .55), h * .5, 0, False) for i in range(n)]; [P.fen33(k, (s * (w / 2 + .003), h * .32, 0), min(.22, d * .4), h * .5, s * PI / 2, False) for s in (1, -1)]; [P.bx(k, P.ZR3, (x * w / 2, 0, z * d / 2), (.09, h + .06, .09)) for x in (1, -1) for z in (1, -1)]; glasdach(k, (0, h, 0), w + .1, d + .1, .3, max(3, round(w / .3)), 0, IRON)
def turm33_(k, p): P.rturm33(k, (p[0], 0, p[2]), .3, 2.3, 1.1, 8, fahne=True)
def k4h33(k, B):
    w = B.w; Q = [(s * w * .5, w * .9) for s in (1, -1)]; [P.fahne33(k, (q[0], 0, q[1]), 1.15, .36, .3, .01 if q[0] < 0 else PI) for q in Q if AN.frei(B, *q, .08)]
OHNE = tuple(f'n33_{n}' for n in ('temple_0', 'temple_1', 'market_1', 'know_0', 'tower_1', 'tower_0', 'castle_0', 'barracks_1', 'stable_1', 'range_1', 'arms_0', 'siege_0')) + ('hall_2_33',)
ALL = anbau(33, P, dict(w=P.ZR, z=P.FST3, d=(P.ZDG[0], P.ZDG[2]), s=P.ZR, m=P.HB2), turm33_, dict(turm=(2.5, -2.4), licht=[(2.66, 1.3), (.62, 2.78)], wimpel=(1.22, 2.6), schlot=(1.75, -2.1), werk=(2.45, 1.75, .6, .6), tank=(1.2, -1.75)), licht33, esse33, werk33, k4h=k4h33, ohne_dach=OHNE)
def ohne_uhr(f):
    """Die Schaugiebel haben ihre Blenden in der Mitte: keine aufgesetzte Uhr"""
    def g(k):
        alt = AN.uhr, AI.uhr; AN.uhr = AI.uhr = lambda *a, **w: None
        try: f(k)
        finally: AN.uhr, AI.uhr = alt
    return g
for n in list(ALL):
    if n.startswith('l5_') and 'fhome' not in n: ALL[n] = ohne_uhr(ALL[n])
