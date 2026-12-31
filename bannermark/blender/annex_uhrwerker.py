# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 52 Uhrwerker (Gruppe l52), Mechanik in neuvolk.anbau: Gaslaternen, deren Glaskugel in einem Zahnrad sitzt, kleine Uhrtürmchen mit vier Zifferblättern,
# Doppelschlote aus Backstein mit Messingringen, Farbband und Blechkappen, Getriebehallen mit Zahnrädern an der Wand und Glasdach.
from annex import *
import annex as AN, annex_imm as AI
import uhrwerker as P
from neuvolk import anbau
from annex_schweiz import ohne_uhr, tank_auf
def licht52(k, p, s=1.):
    with k.at(p, 0, s):
        P.lat(k, [(.12, 0), (.1, .07), (.04, .1)], [P.ZI2, P.MS], 6, cap=P.MS); P.stange(k, P.EI2, (0, .08, 0), (0, .66, 0), .026, 5); P.lat(k, [(.05, .3), (.05, .4)], T, 6, cap=False, m='t'); P.rad_(k, P.MS, (0, .68, 0), .11, 8, .035, rx=-PI / 2, nabe=None, hinten=True)
        k.ball(P.GLOW, (0, .8, 0), .085, 1, m='g'); P.lat(k, [(.1, .86), (.05, .92), (0, .97)], P.KU, 6, cap=False)
ORT = []                                                                # fester Platz des Schlots (setze)
def esse52(k, p, h, r=.16, rauch=True, n=9):
    """Schlot aus Backstein mit Messingringen, daneben ein dünnes Kupferrohr, oben Kappe auf Stützen"""
    p = ORT[-1] if ORT else p; r = min(r, .155)
    with k.at(p):
        P.ziegel(k, (0, 0, 0), r * 2.7, h * .24, r * 2.7, 0, P.ZI, 6); P.bx(k, P.ST3, (0, h * .24, 0), (r * 3., .05, r * 3.), ohne=()); P.lat(k, [(r * 1.05, h * .25), (r * .96, h * .5), (r * .95, h * .58), (r * .8, h * .92)], [P.ZI, T, P.ZI3], 8, m=None, cap=False); [P.lat(k, [(r * q, h * y), (r * q, h * y + .05)], P.MS, 8, cap=False) for q, y in ((1.05, .49), (1.03, .58), (.94, .76))]
        P.lat(k, [(r * .95, h * .9), (r * 1.15, h * .94), (r * 1.1, h * .97)], P.MS, 8, cap=P.KOH); [P.stange(k, P.EI2, (e * r * .7, h * .96, 0), (e * r * .8, h + .1, 0), .014, 3) for e in (1, -1)]; P.lat(k, [(r * 1.45, h + .09), (0, h + .24)], T, 8, m='t', cap=P.EI2); P.uhr(k, (0, h * .125, r * 1.35), r * .7, 0, 1.2, -.4, 4, 8, hell=False)
        rauch and k.mark('smoke', (0, h + .32, 0))
def werk52(k, w, d, h):
    """Getriebehalle: Backsteinsockel, Fachwerk mit Messingband, Zahnräder und runde Fenster, Glasdach"""
    P.wand(k, (0, 0, 0), w, h, d, 3 if w > .8 else 2, 0, .2, streben=False, niet=False); P.bx(k, T, (0, h - .16, 0), (w + .09, .07, d + .09), ohne=(0, 1))
    for ry, L, o in ((0, w, d / 2), (PI, w, d / 2), (PI / 2, d, w / 2), (-PI / 2, d, w / 2)):
        with k.at((0, 0, 0), ry): L > .7 and P.zrad(k, (-L * .26, h * .52, o + .02), min(.17, L * .2), 0, P.MS, 9); P.rfen(k, (L * .24 if L > .7 else 0, h * .5, o), min(.13, L * .24))
    glasdach(k, (0, h, 0), w + .1, d + .1, .28, max(3, round(w / .3)), 0, P.MS)
def turm52(k, p): P.uhrturm(k, (p[0], 0, p[2]), .4, 1.75, None, 0, .5, .5, kopf=.62, fen_=False, zr=False, vor=.05, marken=4)
OHNE = tuple(f'n52_{n}' for n in ('temple_1', 'market_1', 'know_0', 'tower_1', 'tower_0', 'castle_0', 'barracks_1', 'arms_0', 'range_1', 'stable_1', 'siege_0')) + ('hall_2_52',)
ALL = anbau(52, P, dict(w=P.PU, z=P.ST3, d=(P.DA, P.DA2), s=P.ST2, m=P.BA), turm52, dict(turm=(2.72, 2.7), licht=[(1.75, 2.82), (.5, 2.82)], wimpel=(2.35, 2.84), schlot=(1.08, -2.7), werk=(2.74, -.22, .4, .5), tank=(-1.72, -1.35)), licht52, esse52, werk52, ohne_dach=OHNE)
def setze(n, schlot=None, tank=None, uhr=False, **ohne):
    """Dampfzeit: Schlot und Wassertank auf freie Plätze. Der Tank steht mit allen vier Beinen auf dem Dach (steile Dächer: Beine länger), Rohre ins Leere entfallen; uhr = zusätzliche Zeitglocke behalten"""
    f = ALL[n]
    def g(k):
        B = AN.bau(n[3:]); alt = AN.tank, AN.rohr, AN.schwung; mast = AN.uhr_mast; AN.uhr_mast = lambda *a, **w: None
        def tank_(k, p, h, r):
            x, y, z = tank or p; u = min(B.y(x + a * r * .85, z + b * r * .85) for a in (1, -1) for b in (1, -1)) - .04; o = max(B.y(x + a * r * .6, z + b * r * .6) for a in (1, 0, -1) for b in (1, 0, -1)); alt[0](k, (x, max(.04, u), z), max(h * .8, o - u + .16), r)
        AN.tank = tank_; AN.rohr = lambda *a, **w: None; AN.schwung = (lambda k, p, *a: tank_(k, p, .4, .28)); schlot and ORT.append(schlot)
        try: f(k)
        finally: AN.tank, AN.rohr, AN.schwung = alt; AN.uhr_mast = mast; schlot and ORT.pop()
    ALL[n] = g if uhr else ohne_uhr(g)
def ohne_(n, *weg, dazu=None):
    """Kaiserzeit: Türme mit Zifferblättern tragen keinen Behang davor und behalten ihren eigenen Knauf"""
    f = ALL[n]
    def g(k):
        alt = {q: getattr(AN, q) for q in weg}; [setattr(AN, q, lambda *a, **w: None) for q in weg]
        try: f(k)
        finally: [setattr(AN, q, v) for q, v in alt.items()]
        dazu and dazu(k)
    ALL[n] = g
for n in ('n52_tower_0', 'n52_tower_1'): ohne_('l4_' + n, 'spitze', 'hang', 'wandlampe', dazu=lambda k: (licht52(k, (-1.22, 0, 1.2), .95), wimpel(k, (-1.2, .82, 1.2), (1.24, .82, 1.2), 9, .14)))
F = 'l5_fhome_52_'
for v, p in (('0', (-1.22, 0, -.62)), ('0_b', (-1.22, 0, -.62)), ('0_c', None), ('1', (1.12, 0, -1.1)), ('1_b', None), ('1_c', (-.62, 0, -1.2)), ('2', (-1.24, 0, -.62)), ('2_b', (-1.21, 0, -.8)), ('2_c', (-1.18, 0, .74))): setze(F + v, p)
for n, p, t in (('barracks_1', (-1.92, 0, .62), None), ('stable_1', (-1.95, 0, -.15), None), ('range_1', (1.98, 0, 1.05), (-1.35, 1, -.75)), ('market_1', (-2.03, 0, -1.2), None), ('temple_1', (-1.1, 0, -2.02), None), ('siege_0', (1.95, 0, -1.8), (.3, 1, -1.15)), ('know_0', (1.14, 0, -1.2), None),
                ('castle_0', (-1.52, 0, -.1), (1.5, .05, -.62)), ('arms_0', (1.1, 0, .1), (-.48, 1, -.5)), ('tower_0', None, None), ('tower_1', None, None)): setze('l5_n52_' + n, p, t)
setze('l5_hall_2_52')
