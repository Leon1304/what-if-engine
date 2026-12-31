# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 35 Assyrer (Gruppe l35), Mechanik in neuvolk.anbau: Bronzelaternen auf blau glasierten Ziegelpfeilern, Mauertürme mit Stufenzinnen,
# gestufte Ziegelschlote mit Glasurringen, Werkstätten mit Wandpfeilern, Rundbogenfenstern und Glasdach.
from annex import *
import annex as AN, annex_imm as AI
import assyrer as P
from neuvolk import anbau
def licht35(k, p, s=1.):
    """Ziegelpfeiler mit Rosettenband, darauf Bronzekorb mit Licht unter kleiner Stufenkrone"""
    x, y, z = p; P.bx(k, P.SCHW, (x, y, z), (.22 * s, .08 * s, .22 * s)); P.bx(k, P.LEHM, (x, y + .08 * s, z), (.15 * s, .42 * s, .15 * s)); P.bx(k, P.BLAU, (x, y + .5 * s, z), (.17 * s, .1 * s, .17 * s)); P.bx(k, P.GELB, (x, y + .6 * s, z), (.2 * s, .025 * s, .2 * s)); k.box(GLOW, (x, y + .625 * s, z), (.1 * s, .15 * s, .1 * s), b=0, m='g'); [P.bx(k, BRONZE, (x + a * .058 * s, y + .62 * s, z + b * .058 * s), (.022 * s, .16 * s, .022 * s)) for a in (1, -1) for b in (1, -1)]; P.bx(k, T, (x, y + .78 * s, z), (.17 * s, .04 * s, .17 * s)); P.bx(k, BRONZE, (x, y + .82 * s, z), (.09 * s, .05 * s, .09 * s))
def esse35(k, p, h, r=.16, rauch=True, n=9):
    """Gestufter Ziegelschlot wie eine schlanke Zikkurat, glasierte Ringe, Zinnenkrone"""
    with k.at(p):
        P.bx(k, P.SCHW, (0, 0, 0), (r * 2.7, h * .05, r * 2.7)); y = h * .05
        for w, hh, c in ((2.4, .24, P.LEHM2), (2.0, .3, P.LEHM), (1.65, .33, P.LEHM2)):
            P.stumpf(k, c, (0, y, 0), r * w, r * w, r * w * .93, r * w * .93, h * hh); [P.pfeiler(k, r * w * .8, h * hh * .8, r * w * .47, 2, P.tint(c, 1.12), q, y, .02) for q in (0, PI / 2, PI, -PI / 2)]; y += h * hh; P.bx(k, P.BLAU if w > 1.9 else T, (0, y - h * .045, 0), (r * w * 1.0, h * .045, r * w * 1.0))
        P.bx(k, P.GELB, (0, y, 0), (r * 1.85, h * .015, r * 1.85)); P.bx(k, 0x17120f, (0, y + h * .015, 0), (r * 1.2, .008, r * 1.2)); [P.bx(k, P.LEHM, (a * r * .68, y + h * .015, b * r * .68), (r * .42, h * .05, r * .42)) for a in (1, -1) for b in (1, -1)]; rauch and k.mark('smoke', (0, h + .06, 0))
def werk35(k, w, d, h):
    P.bx(k, P.SCHW, (0, 0, 0), (w + .06, .1, d + .06)); P.bx(k, P.LEHM, (0, .1, 0), (w, h - .1, d)); P.ring(k, w, d, h - .17, .1); P.bx(k, P.ALAB2, (0, h - .04, 0), (w + .06, .05, d + .06)); b = min(.26, w * .27)
    for x in ((-w * .25, w * .25) if w > .7 else (0,)):
        with k.at((x, .14, d / 2)): P.rund(k, P.GELB, b + .07, h * .56 + .04, .012); P.rund(k, GLOW, b, h * .56, .02, 8, 'g'); P.qd(k, P.HOLZD, (0, 0, .026), (.018, h * .55)); P.qd(k, P.HOLZD, (0, h * .28, .027), (b, .018))
    [P.pfeiler(k, d, h - .3, w / 2, 3, P.tint(P.LEHM, 1.1), q, .1, .03) for q in (PI / 2, -PI / 2)]; glasdach(k, (0, h, 0), w + .1, d + .08, .28, max(3, round(w / .3)), 0, 0xcf9440)
def turm35(k, p): P.turm(k, (p[0], 0, p[2]), .6, 1.6)
ALL = anbau(35, P, dict(w=P.LEHM, z=P.BLAU, d=(P.BLAU, P.HELLB), s=P.LEHM2, m=P.HOLZ2), turm35, dict(turm=(2.52, -2.62), licht=[(1.35, 2.72), (.5, 2.86)], wimpel=(1.9, 2.8), schlot=(1.6, -2.75), werk=(2.42, 1.14, .6, .6), tank=(1.5, -2.6)), licht35, esse35, werk35,
            ohne_dach=tuple(f'n35_{n}' for n in ('barracks_1', 'range_1', 'stable_1', 'market_1', 'temple_1', 'know_0', 'castle_0', 'siege_0', 'arms_0', 'tower_0', 'tower_1')))      # Kuppellaternen passen nicht zum Stufenbau
def ohne_uhr(f):
    """Bauten ohne freie Wand in der Mitte (Hof, Löwentür, Heilerzeichen) bekommen keine Uhr"""
    def g(k):
        alt = AN.uhr, AI.uhr; AN.uhr = AI.uhr = lambda *a, **w: None
        try: f(k)
        finally: AN.uhr, AI.uhr = alt
    return g
for n in ('barracks_1', 'range_1', 'market_1', 'temple_1', 'siege_0', 'tower_1'): ALL['l5_n35_' + n] = ohne_uhr(ALL['l5_n35_' + n])
def tank_auf(f, p, q=1.):
    """Wassertank an festem Platz p auf dem Flachdach, q = Größe"""
    def g(k):
        alt = AN.tank, AI.tank; AN.tank = AI.tank = lambda k, _, h, r, *a, **w: alt[0](k, p, h * q, r * q, *a, **w)
        try: f(k)
        finally: AN.tank, AI.tank = alt
    return g
for n, p, q in (('hall_2_35', (1.9, 1.63, -1.9), .85), ('fhome_35_2', (-.45, 1.82, -.7), 1.), ('fhome_35_2_b', (.0, 1.82, -.85), .9), ('fhome_35_2_c', (.2, 1.22, -.75), 1.), ('n35_barracks_1', (-1.4, 1.22, -1.55), .7), ('n35_siege_0', (-.55, 1.17, -1.6), .8), ('n35_range_1', (-1.5, .87, .75), .62), ('n35_castle_0', (-1.02, 1.77, -1.1), .6)): ALL['l5_' + n] = tank_auf(ALL['l5_' + n], p, q)
