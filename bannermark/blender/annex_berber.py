# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 43 Berber (Gruppe l43), Mechanik in neuvolk.anbau: Messinglaternen auf Lehmpfosten mit Stufenkopf, schlanke Mustertürme mit grünem Zeltdach,
# vierkantige Lehmschlote mit Rautenbändern, Werkstätten aus Stampflehm mit Hufeisenfenstern und Glasdach.
from annex import *
import annex as AN, annex_imm as AI
import berber as P
from neuvolk import anbau
from annex_schweiz import ohne_uhr, tank_auf
def licht43(k, p, s=1.):
    x, y, z = p; P.bx(k, P.R3, (x, y, z), (.24 * s, .07 * s, .24 * s)); P.bx(k, P.R1, (x, y + .07 * s, z), (.16 * s, .38 * s, .16 * s)); P.bx(k, T, (x, y + .33 * s, z), (.175 * s, .06 * s, .175 * s), ohne=()); P.bx(k, P.R4, (x, y + .45 * s, z), (.21 * s, .05 * s, .21 * s), ohne=()); P.bx(k, P.R1, (x, y + .5 * s, z), (.11 * s, .07 * s, .11 * s))
    k.rod(BRONZE, (x, y + .56 * s, z), (x, y + .72 * s, z), .018 * s, 5); P.lat(k, [(.03 * s, .72 * s), (.085 * s, .79 * s), (.075 * s, .92 * s)], GLOW, 6, (x, y, z), cap=False, m='g'); P.lat(k, [(.1 * s, .91 * s), (.05 * s, .98 * s), (0, 1.1 * s)], BRONZE, 6, (x, y, z))
def esse43(k, p, h, r=.16, rauch=True, n=9):
    """Geböschter Vierkantschlot aus Stampflehm mit Rautenband und Stufenkopf"""
    with k.at(p):
        a, b = r * 2.7, r * 1.75; P.stumpf(k, P.R1, (0, 0, 0), a, a, b, b, h * .94); P.bx(k, P.R3, (0, 0, 0), (a + .06, h * .05, a + .06)); w = lambda y: a + (b - a) * y / (h * .94); [P.bx(k, c, (0, h * y, 0), (w(h * y) + .02, h * d, w(h * y) + .02), ohne=()) for y, d, c in ((.3, .02, P.KA), (.56, .035, T), (.82, .02, P.KA))]
        for q in 'vhlr':
            with P.seite(k, q, a, a, b, b, h * .94): P.reihe(k, 'raute', b * .8, h * .64, h * .13, c2=T); P.reihe(k, 'zick', b * .9, h * .4, h * .07)
        P.bx(k, tint(P.R1, 1.07), (0, h * .94, 0), (b + .06, h * .06, b + .06)); P.bx(k, 0x17120f, (0, h, 0), (b * .62, .012, b * .62)); [P.stufe(k, P.R1, (x * b * .42, h, z * b * .42), b * .28, b * .4, n=2) for x in (1, -1) for z in (1, -1)]; rauch and k.mark('smoke', (0, h + .06, 0))
def werk43(k, w, d, h):
    P.lehm(k, (0, 0, 0), w, h, d, 0, P.R1, .03, None, T); n = 2 if w > .7 else 1; [P.fen(k, (-w / 2 + w * (i + .5) / n, .16, d / 2 + .004), min(.2, w * .3), h * .42, art=1) for i in range(n)]; [P.fen(k, (s * (w / 2 + .004), .16, 0), min(.2, d * .3), h * .42, s * PI / 2, art=1) for s in (1, -1)]; glasdach(k, (0, h, 0), w + .08, d + .08, .26, max(3, round(w / .3)), 0, P.HO2)
def turm43(k, p): P.turm(k, (p[0], 0, p[2]), .58, 1.75, reihen=('raute', 'zick'), fe=False, kr=False); P.gdach(k, (p[0], 1.86, p[2]), .42, .42, .36, over=.08)
OHNE = tuple(f'n43_{n}' for n in ('temple_1', 'market_1', 'know_0', 'tower_1', 'tower_0', 'castle_0', 'barracks_1', 'arms_0', 'range_1', 'stable_1', 'siege_0')) + ('hall_2_43', 'fhome_43_2_b', 'fhome_43_0_b', 'fhome_43_0_c')
ALL = anbau(43, P, dict(w=P.R1, z=T, d=(P.GZ, P.GZ3), s=P.R3, m=P.HO2), turm43, dict(turm=(2.62, -2.6), licht=[(2.62, 2.86), (.55, 2.95)], wimpel=(1.55, 2.9), schlot=(1.3, -2.72), werk=(2.45, -.75, .6, .6), tank=(-.98, -1.75)), licht43, esse43, werk43, ohne_dach=OHNE)
for n in [n for n in ALL if n.startswith('l5_') and 'fhome' not in n]: ALL[n] = ohne_uhr(ALL[n])
for n, p in (('fhome_43_0_c', (-1.15, .05, -1.1)), ('fhome_43_1', (.08, .97, -.6)), ('fhome_43_1_b', (-.3, 1.0, -.72)), ('fhome_43_1_c', (-.65, 1.54, -.86)), ('fhome_43_2', (0, 1.72, -.6)), ('fhome_43_2_c', (-.7, 2.28, -.7)), ('n43_barracks_1', (-.6, 1.25, -1.5)), ('n43_stable_1', (-1.85, .05, -.2)), ('n43_siege_0', (-1.82, .05, -.15))): ALL['l5_' + n] = tank_auf(ALL['l5_' + n], p)      # nicht auf Zelt, Sonnensegel oder Ziegeldach
def ohne_tank(f):
    """Riad: Auf dem Ziegeldach ist kein Platz für den Wassertank"""
    def g(k):
        alt = AN.tank; AN.tank = lambda *a, **w: None
        try: f(k)
        finally: AN.tank = alt
    return g
ALL['l5_fhome_43_2_b'] = ohne_tank(ALL['l5_fhome_43_2_b'])
