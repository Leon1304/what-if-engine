# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 49 Terrakotta-Heer (Gruppe l49), Mechanik in neuvolk.anbau: Palastlampen aus Bronze (Schale auf Vogelfuß, Lichtkäfig unter Ziegelhütchen),
# Tortürme (Que) aus gestampftem Lehm, viereckige geschichtete Ofenschlote mit Farbband und Bronzekranz, Brennhallen mit roten Säulen und Glasdach.
from annex import *
import annex as AN, annex_imm as AI
import terrakotta as P
from neuvolk import anbau
from annex_schweiz import ohne_uhr
def licht49(k, p, s=1.):
    with k.at(p, 0, s):
        P.bx(k, P.STN, (0, 0, 0), (.2, .06, .2)); P.lat(k, [(.085, .06), (.035, .13), (.026, .5)], [P.BRZ2, P.BALK], 6, cap=False); P.lat(k, [(.045, .3), (.045, .41)], T, 6, cap=False, m='t'); P.lat(k, [(.03, .5), (.09, .55), (.1, .58)], P.BRZ, 6, cap=P.BRZ2)
        P.lat(k, [(.062, .58), (.07, .72)], 0xffd98a, 6, m='g', cap=False); [k.rod(P.ROTS2, (math.sin(a) * .073, .575, math.cos(a) * .073), (math.sin(a) * .08, .73, math.cos(a) * .08), .009, 3) for a in (PI / 4 + i * PI / 2 for i in range(4))]; P.lat(k, [(.135, .72), (.05, .8), (.022, .86)], [P.QIN['c'], P.BRZ], 6)
ORT = []                                                                # fester Platz des Schlots (setze)
def esse49(k, p, h, r=.16, rauch=True, n=9):
    """Viereckiger Ofenschlot aus gestampftem Lehm: Schichten, Farbband, Ziegelkranz und Bronzerand"""
    p = ORT[-1] if ORT else p; a = r * 2.2
    with k.at(p):
        P.bx(k, P.STN, (0, 0, 0), (a + .06, .07, a + .06)); P.lehm(k, (0, .07, 0), a, h * .74, a, 0, a * .13, max(4, round(h / .24)), False); b = a * .74
        P.bx(k, T, (0, h * .74 + .07, 0), (b + .05, h * .06, b + .05)); P.bx(k, P.LEHM2, (0, h * .8 + .07, 0), (b * .94, h * .12, b * .94)); P.bx(k, P.QIN['c'], (0, h * .92 + .05, 0), (b + .1, .05, b + .1)); P.bx(k, P.BRZ, (0, h * .92 + .1, 0), (b * .8, h * .08 - .05, b * .8))
        k.add([(x * b * .3, h + .056, z * b * .3) for x, z in ((-1, 1), (1, 1), (1, -1), (-1, -1))], [(0, 1, 2, 3)], 0x17120f, jit=0); rauch and k.mark('smoke', (0, h + .08, 0))
def werk49(k, w, d, h):
    """Brennhalle: Lehmwände zwischen roten Ständern, Gitterfenster, Glasdach in Holzrahmen"""
    P.bx(k, P.STN, (0, 0, 0), (w + .06, .1, d + .06)); P.bau49(k, (0, .06, 0), w, d, h - .1, 'CC' if w > .7 else 'C', 'C', 'CC' if w > .7 else 'C'); P.bx(k, P.BALK, (0, h - .05, 0), (w + .13, .06, d + .13)); glasdach(k, (0, h, 0), w + .14, d + .12, .28, max(3, round(w / .3)), 0, P.ROTS2)
def turm49(k, p): P.que(k, p, 1.25, .95)
OHNE = tuple(f'n49_{n}' for n in ('temple_1', 'market_1', 'know_0', 'tower_1', 'tower_0', 'castle_0', 'barracks_1', 'range_1', 'stable_1', 'siege_0', 'arms_0')) + tuple(f'fhome_49_{l}{v}' for l in (0, 1, 2) for v in ('', '_b', '_c'))
ALL = anbau(49, P, dict(w=P.LEHM3, z=P.QIN['c'], d=(P.QIN['c'], P.QIN['c2']), s=P.STN, m=P.BALK), turm49, dict(turm=(2.72, 2.45), licht=[(1.85, 2.82), (.6, 2.86)], wimpel=(2.3, 2.86), schlot=(1.3, -2.74), werk=(2.72, -1.35, .42, .5), tank=(-1.72, -1.35)), licht49, esse49, werk49, ohne_dach=OHNE)
def setze(n, schlot=None, uhr=False, mast=True, tank=None):
    """Dampfzeit: Schlot auf freiem Platz, Wassertank mit allen vier Beinen auf dem Dach, Rohre ins Leere entfallen; uhr = Zeitglocke behalten, mast = Uhr am Mast behalten; keine Laterne neben der Palastlampe"""
    f = ALL[n]
    def g(k):
        B = AN.bau(n[3:]); alt = AN.tank, AN.rohr, AN.schwung, AN.lampe, AN.uhr_mast; L = AN.ecken(B, 2); AI.rohr = lambda *a, **w: None
        def tank_(k, p, h, r):
            x, y, z = tank or p; u = min(B.y(x + a * r * .85, z + b * r * .85) for a in (1, -1) for b in (1, -1)) - .04; o = max(B.y(x + a * r * .6, z + b * r * .6) for a in (1, 0, -1) for b in (1, 0, -1)); alt[0](k, (x, max(.04, u), z), max(h * .8, o - u + .16), r)
        AN.tank = tank_; AN.rohr = lambda *a, **w: None; AN.schwung = lambda k, p, *a: tank_(k, p, .4, .28); AN.lampe = lambda k, p, *a: None if any(math.dist((p[0], p[2]), q) < .6 for q in L) else alt[3](k, p, *a)
        if not mast: AN.uhr_mast = lambda *a: None
        schlot and ORT.append((schlot[0], 0, schlot[1]))
        try: f(k)
        finally: AN.tank, AN.rohr, AN.schwung, AN.lampe, AN.uhr_mast = alt; AI.rohr = alt[1]; schlot and ORT.pop()
    ALL[n] = g if uhr else ohne_uhr(g)
def vogel(k, B):
    """Bronzevogel mit Wimpel im Schnabel auf der Mitte des Firsts, wie auf den Palästen der Qin"""
    x, y, z = B.peak(); X = [i * .05 for i in range(-30, 31) if B.y(i * .05, z) > y - .3]; x = (min(X) + max(X)) / 2; Z = [i * .02 for i in range(-80, 60) if B.y(x, i * .02) > y - .3]; m = max(B.y(x, q) for q in Z); Z = [q for q in Z if B.y(x, q) > m - .02]; z = (min(Z) + max(Z)) / 2; y = m - .02
    with k.at((x, y, z), 0, 1.25):
        k.rod(P.BRZ2, (0, 0, 0), (0, .2, 0), .022, 5); k.ball(P.BRZ, (0, .26, 0), (.13, .07, .06), 0); k.rod(P.BRZ, (.08, .28, 0), (.13, .42, 0), .03, 5, .7); k.ball(P.BRZ, (.14, .44, 0), .04, 0); k.cone(P.BRZ2, (.17, .44, 0), .02, .08, 4, (0, 0, -PI / 2)); [P.E.zwei(k, [(-.08, .27, 0), (-.27, .3 + a, .03 * e), (-.3, .4 + a, .06 * e), (-.16, .33, .02 * e)], P.BRZ2) for e, a in ((1, .06), (0, .0), (-1, .12))]
        P.E.zwei(k, [(.22, .45, 0), (.24, .3, .03), (.3, .14, 0), (.36, .3, -.03), (.34, .45, 0)], T)
def ohne_(n, *weg, dazu=None):
    """Kaiserzeit: Bauteile von annex weglassen, dazu(k, B) ergänzt eigenen Schmuck"""
    f = ALL[n]
    def g(k):
        alt = {q: getattr(AN, q) for q in weg}; [setattr(AN, q, lambda *a, **w: None) for q in weg]
        try: f(k)
        finally: [setattr(AN, q, v) for q, v in alt.items()]
        dazu and dazu(k, AN.bau(n[3:]))
    ALL[n] = g
for n in ['hall_2_49'] + [f'fhome_49_{l}{v}' for l in (0, 1, 2) for v in ('', '_b', '_c')]: ohne_('l4_' + n, 'spitze', dazu=None if n in ('fhome_49_0_c', 'fhome_49_2_c') else vogel)
ohne_('l4_n49_tower_1', 'hang')
TANK = dict(fhome_49_0_b=(-.1, 0, -1.02), fhome_49_0_c=(-1.2, 0, -1.2), n49_castle_0=(-1.9, 0, -.85), n49_arms_0=(-.5, 0, -.85), n49_range_1=(-.7, 0, -1.3))
for n, p in (('0', (1.3, -1.28)), ('0_b', (1.36, .3)), ('0_c', (1.2, -1.28)), ('1', (1.3, -1.28)), ('1_b', (1.36, .52)), ('1_c', (1.15, -1.22)), ('2', (1.18, -1.32)), ('2_b', (1.17, -1.22)), ('2_c', (-1.28, -1.3))): setze('l5_fhome_49_' + n, p, tank=TANK.get('fhome_49_' + n))
for n, p, u, m in (('barracks_1', (2.02, -1.3), 1, 1), ('range_1', (2.0, .1), 1, 1), ('stable_1', (2.02, -1.4), 0, 1), ('market_1', (.5, -2.05), 1, 1), ('temple_1', (2.05, -1.35), 1, 1), ('siege_0', (2.02, .2), 0, 1), ('know_0', (1.24, -1.28), 0, 0), ('castle_0', (1.92, -1.35), 1, 1), ('arms_0', (1.12, -1.32), 0, 0), ('tower_0', None, 1, 1), ('tower_1', None, 0, 1)): setze('l5_n49_' + n, p, bool(u), bool(m), TANK.get('n49_' + n))
setze('l5_hall_2_49', None, True)
