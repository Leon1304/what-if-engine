# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 45 Pestärzte (Gruppe l45), Mechanik in neuvolk.anbau: krumme Laternen, deren Arm sich wie ein Schnabel biegt, mit grün schimmerndem Glas,
# kleine Fachwerktürmchen unter geknicktem Hut, leicht schiefe Schlote aus Bruchstein mit Farbband und Kupferkranz, Destillierhallen mit Brillenfenstern und Glasdach.
from annex import *
import annex as AN, annex_imm as AI
import pestaerzte as P
from neuvolk import anbau
from annex_schweiz import ohne_uhr, tank_auf
def licht45(k, p, s=1.):
    with k.at(p, 0, s):
        P.lat(k, [(.12, 0), (.1, .07), (.04, .1)], [P.ST2, P.ST3], 6, cap=P.ST3); P.schlauch(k, P.EI, [(0, .08, 0), (0, .55, 0), (.03, .78, 0), (.13, .86, 0), (.2, .79, 0)], [.03, .024, .022, .018, .012], 5); P.lat(k, [(.045, .32), (.045, .42)], T, 6, cap=False, m='t')
        P.lat(k, [(.035, .56), (.062, .68)], P.SUD2, 6, (.2, 0, 0), m='g', cap=False); P.lat(k, [(.02, .54), (.04, .56)], P.EI, 6, (.2, 0, 0), cap=False); P.lat(k, [(.075, .675), (.03, .73), (.008, .8)], P.EI, 6, (.2, 0, 0), cap=False)
ORT = []                                                                # fester Platz des Schlots (setze)
def esse45(k, p, h, r=.16, rauch=True, n=9):
    """Schlot aus Bruchstein, in zwei Knicken leicht schief, oben Kupferkranz und Farbband"""
    p = ORT[-1] if ORT else p
    with k.at(p):
        P.bx(k, P.ST2, (0, 0, 0), (r * 3, h * .05, r * 3)); P.bx(k, P.ST, (0, h * .05, 0), (r * 2.6, h * .2, r * 2.6)); P.bx(k, P.BA, (0, h * .25, 0), (r * 2.8, .05, r * 2.8), ohne=())
        a = r * .22; P.schlauch(k, [P.ST, P.ST, T, P.ST, P.ST2, P.KU], [(0, h * .26, 0), (a, h * .45, 0), (a * 1.1, h * .5, 0), (a * 1.2, h * .57, 0), (-a * .6, h * .8, 0), (-a * .9, h * .9, 0), (-a, h * .95, 0)], [r * 1.05, r * .96, r * .98, r * .92, r * .8, r * .76, r * 1.15], 8); P.lat(k, [(r * 1.15, h * .945), (r * 1.2, h)], P.KU, 8, (-a, 0, 0), cap=0x17120f); rauch and k.mark('smoke', (-a, h + .06, 0))
def werk45(k, w, d, h):
    """Destillierhalle: Steinsockel, Fachwerk, runde Brillenfenster, Glasdach"""
    P.bx(k, P.PU, (0, 0, 0), (w, h, d)); P.bx(k, P.ST2, (0, 0, 0), (w + .05, .18, d + .05)); [P.bx(k, P.BA, (x * w / 2, .15, z * d / 2), (.06, h - .15, .06)) for x in (1, -1) for z in (1, -1)]; P.bx(k, T, (0, h - .13, 0), (w + .025, .07, d + .025), ohne=(0, 1)); P.bx(k, P.BA, (0, h - .05, 0), (w + .07, .06, d + .07), ohne=())
    for ry, L, o in ((0, w, d / 2), (PI, w, d / 2), (PI / 2, d, w / 2), (-PI / 2, d, w / 2)):
        with k.at((0, 0, 0), ry): n = 2 if L > .7 else 1; [P.auge(k, (-L / 2 + L * (i + .5) / n, h * .52, o), min(.13, L / n * .3)) for i in range(n)]
    glasdach(k, (0, h, 0), w + .1, d + .1, .28, max(3, round(w / .3)), 0, P.BA)
def turm45(k, p): P.turm(k, (p[0], 0, p[2]), .36, 1.4, .72, 0, (.06 if p[0] > 0 else -.06, .02), st=1, stein=.85, over=.09)
OHNE = tuple(f'n45_{n}' for n in ('temple_1', 'market_1', 'know_0', 'tower_1', 'tower_0', 'castle_0', 'barracks_1', 'arms_0', 'range_1', 'stable_1', 'siege_0'))
ALL = anbau(45, P, dict(w=P.PU, z=P.ST3, d=(P.SF, P.SF2), s=P.ST2, m=P.BA), turm45, dict(turm=(2.72, 2.7), licht=[(1.75, 2.82), (.5, 2.82)], wimpel=(2.35, 2.84), schlot=(1.3, -2.72), werk=(2.72, -1.35, .42, .5), tank=(-1.72, -1.35)), licht45, esse45, werk45, ohne_dach=OHNE)
def setze(n, schlot=None, tank=None, uhr=False, **ohne):
    """Dampfzeit: Schlot und Wassertank auf freie Plätze. Der Tank steht mit allen vier Beinen auf dem Dach (steile Dächer: Beine länger), Rohre ins Leere entfallen; uhr = Zeitglocke behalten"""
    f = ALL[n]
    def g(k):
        B = AN.bau(n[3:]); alt = AN.tank, AN.rohr, AN.schwung
        def tank_(k, p, h, r):
            x, y, z = tank or p; u = min(B.y(x + a * r * .85, z + b * r * .85) for a in (1, -1) for b in (1, -1)) - .04; o = max(B.y(x + a * r * .6, z + b * r * .6) for a in (1, 0, -1) for b in (1, 0, -1)); alt[0](k, (x, max(.04, u), z), max(h * .8, o - u + .16), r)
        AN.tank = tank_; AN.rohr = lambda *a, **w: None; AN.schwung = (lambda k, p, *a: tank_(k, p, .4, .28)); schlot and ORT.append(schlot)
        try: f(k)
        finally: AN.tank, AN.rohr, AN.schwung = alt; schlot and ORT.pop()
    ALL[n] = g if uhr else ohne_uhr(g)
def ohne_(n, *weg, dazu=None):
    """Kaiserzeit: Bauten mit geknicktem Hut tragen ihren eigenen Knauf, Türme mit Schnabel keinen Behang davor"""
    f = ALL[n]
    def g(k):
        alt = {q: getattr(AN, q) for q in weg}; [setattr(AN, q, lambda *a, **w: None) for q in weg]
        try: f(k)
        finally: [setattr(AN, q, v) for q, v in alt.items()]
        dazu and dazu(k)
    ALL[n] = g
for n in ('hall_2_45', 'fhome_45_0_b'): ohne_('l4_' + n, 'spitze')
for n in ('n45_tower_0', 'n45_tower_1'): ohne_('l4_' + n, 'spitze', 'hang', dazu=lambda k: (licht45(k, (-1.22, 0, 1.2), .95), wimpel(k, (-1.2, .82, 1.2), (1.24, .82, 1.2), 9, .14)))
F = 'l5_fhome_45_'
for n in ('0', '0_b', '1', '1_c', '2_b', '2_c'): setze(F + n)
setze(F + '0_c', (.13, 0, -1.2), (.8, 1, -.6)); setze(F + '1_b', (.5, 0, -1.25)); setze(F + '2', (.95, 0, -.93))
for n, p, t, u in (('barracks_1', (2.0, 0, -1.3), None, 0), ('stable_1', (2.0, 0, -1.3), None, 1), ('range_1', (1.95, 0, -1.9), (-1.15, 1, -.7), 1), ('market_1', None, None, 0), ('temple_1', None, None, 0), ('siege_0', (1.98, 0, -1.92), None, 0), ('know_0', (1.14, 0, -1.16), None, 0),
                   ('castle_0', (1.6, 0, -.95), (1.62, .05, -.05), 1), ('arms_0', (-1.17, 0, .6), (-.5, 1, -.7), 0), ('tower_0', None, None, 0), ('tower_1', None, None, 0)): setze('l5_n45_' + n, p, t, bool(u))
setze('l5_hall_2_45')
