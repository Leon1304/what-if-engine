# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 39 Hunnen (Gruppe l39), Mechanik in neuvolk.anbau: Laternen als Bronzekessel auf gedrechselten Pfosten, Holztürme mit spitzem Filzdach,
# Schlote aus Bruchstein mit Bronzeringen, Werkstätten aus Bohlen mit Glasdach.
from annex import *
import annex as AN, annex_imm as AI
import hunnen as P
from neuvolk import anbau
from annex_schweiz import ohne_uhr, tank_auf
ST, ST2 = 0xb9b0a0, 0xa39a88
def licht39(k, p, s=1.):
    """Pfosten mit Schnitzring, darauf Glaslicht in einer Bronzeschale, Filzhütchen"""
    x, y, z = p; P.lat(k, [(.085 * s, 0), (.075 * s, .09 * s), (.045 * s, .13 * s), (.05 * s, .36 * s), (.075 * s, .4 * s), (.045 * s, .45 * s), (.045 * s, .62 * s)], [P.HO2, P.HO, P.HO, P.GO, P.HO, P.HO], 7, p); P.lat(k, [(.045 * s, .6 * s), (.11 * s, .7 * s), (.12 * s, .75 * s)], P.BR, 7, p, cap=P.DUNK); P.lat(k, [(.075 * s, .75 * s), (.085 * s, .9 * s)], GLOW, 6, p, cap=False, m='g'); P.lat(k, [(.13 * s, .89 * s), (.06 * s, .99 * s), (0, 1.12 * s)], T, 7, p, m='t')
PLATZ = [None]                                                             # fester Schlotplatz, siehe esse_auf
def esse39(k, p, h, r=.16, rauch=True, n=9):
    with k.at(PLATZ[0] or p):
        P.lat(k, [(r * 1.5, 0), (r * 1.4, h * .12), (r * 1.15, h * .16), (r * .95, h * .55), (r * .78, h * .93)], [ST2, ST2, ST, ST], 9, cap=False)
        def q(y): return r * (1.15 - .2 * (y - .16) / .39) if y < .55 else r * (.95 - .17 * (y - .55) / .38)
        [P.lat(k, [(q(y) + .012, h * y), (q(y + d) + .012, h * (y + d))], c, 9, cap=False, m='t' if c == T else None) for y, d, c in ((.3, .03, P.BR), (.5, .08, T), (.72, .03, P.BR))]; P.lat(k, [(r * .78, h * .92), (r * 1.02, h * .95), (r * 1.02, h), (r * .72, h), (r * .68, h * .95)], [P.BR, P.BR2, P.BR2, 0x17120f], 9, cap=0x17120f); rauch and k.mark('smoke', (0, h + .06, 0))
def werk39(k, w, d, h):
    """Bohlenwerkstatt mit Eckpfosten, Fenstern und Glasdach"""
    P.bohlen(k, w, h - .02, d, P.HO, False); P.bx(k, ST2, (0, 0, 0), (w + .06, .09, d + .06)); P.bx(k, T, (0, h - .11, 0), (w + .05, .08, d + .05)); P.bx(k, P.HO3, (0, h - .03, 0), (w + .08, .04, d + .08)); n = 2 if w > .7 else 1; [P.fenh(k, (-w / 2 + w * (i + .5) / n, .2, d / 2 + .012), 0, min(.22, w * .34), h * .4) for i in range(n)]; [P.fenh(k, (s * (w / 2 + .012), .2, 0), s * PI / 2, min(.22, d * .3), h * .4) for s in (1, -1)]; P.fenh(k, (0, .2, -d / 2 - .012), PI, min(.22, w * .34), h * .4)
    glasdach(k, (0, h, 0), w + .1, d + .1, .28, max(3, round(w / .3)), 0, P.HO2)
def turm39(k, p): P.wturm(k, (p[0], 0, p[2]), .5, 1.5, 0, .85, False, leiter=False)
OHNE = tuple(f'n39_{n}' for n in ('temple_1', 'market_1', 'know_0', 'tower_1', 'tower_0', 'castle_0', 'barracks_1', 'arms_0', 'range_1', 'stable_1', 'siege_0')) + ('fhome_39_0', 'fhome_39_0_b', 'fhome_39_0_c', 'fhome_39_1_b', 'fhome_39_2_b')
ALL = anbau(39, P, dict(w=P.HO, z=P.FI, d=(P.FI, P.FI2), s=ST, m=P.HO2), turm39, dict(turm=(2.58, 2.5), licht=[(2.5, 1.7), (.55, 2.86)], wimpel=(1.9, 2.72), schlot=(2.5, -1.42), werk=(2.45, -.62, .65, .75), tank=(1.35, -1.7)), licht39, esse39, werk39, ohne_dach=OHNE)
def ohne_mast(f):
    """Ohne Uhr auch kein leerer Uhrenmast"""
    def g(k):
        alt = AN.uhr_mast; AN.uhr_mast = lambda *a, **w: None
        try: f(k)
        finally: AN.uhr_mast = alt
    return g
for n in ('hall_2_39', 'n39_tower_1', 'n39_tower_0', 'n39_temple_1', 'n39_market_1', 'n39_know_0', 'n39_stable_1', 'n39_range_1', 'n39_castle_0', 'n39_barracks_1', 'n39_siege_0'): ALL['l5_' + n] = ohne_mast(ohne_uhr(ALL['l5_' + n]))
for n, p in (('fhome_39_0', (-1.0, .05, -.98)), ('fhome_39_0_c', (-1.0, .05, -1.0)), ('fhome_39_1_b', (-1.04, .05, -.96)), ('fhome_39_2_b', (-.98, .05, -1.06))): ALL['l5_' + n] = tank_auf(ALL['l5_' + n], p)      # neben Zelt und Wagen statt auf den Filz
def esse_auf(f, p=None, rohr=False):
    """Schlot an festem Platz p, damit er nicht im Holzturm steckt; ohne das Rohr, das zum alten Platz gehört"""
    def g(k):
        alt = AN.rohr; PLATZ[0] = p
        if not rohr: AN.rohr = lambda *a, **w: None
        try: f(k)
        finally: AN.rohr = alt; PLATZ[0] = None
    return g
for n, p in (('n39_castle_0', (1.78, 0, -1.72)), ('fhome_39_2_c', (1.12, 0, -1.17)), ('n39_barracks_1', None)): ALL['l5_' + n] = esse_auf(ALL['l5_' + n], p)
def streben_an(f, z0=-.15, u=.6, o=.42):
    """Eisenstreben des Ausgucks bis an die schrägen Holzpfosten geführt"""
    def g(k):
        alt = k.beam; v = lambda q: 1 if q > 0 else -1; k.beam = lambda c, a, b, *r, **w: alt(c, (v(a[0]) * u, a[1], z0 + v(a[2]) * u), (v(b[0]) * o, b[1], z0 + v(b[2]) * o), *r, **w)
        try: f(k)
        finally: del k.beam
    return g
ALL['l5_n39_tower_0'] = streben_an(ALL['l5_n39_tower_0'])
def ohne_rohr(f):
    """Haupthaus: Schlote stehen seitlich zwischen Holzturm und Werkstatt, das Rohr endete sonst frei über dem Flügeldach"""
    def g(k):
        alt = AI.rohr; AI.rohr = lambda *a, **w: None
        try: f(k)
        finally: AI.rohr = alt
    return g
ALL['l5_hall_2_39'] = ohne_rohr(ALL['l5_hall_2_39'])
