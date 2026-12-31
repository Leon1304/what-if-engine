# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 40 Venezianer (Gruppe l40), Mechanik in neuvolk.anbau: dreiarmige Laternen mit rosa Muranoglas auf Istrienstein, schlanke Glockentürmchen,
# hohe Backsteinschlote mit Trichterkopf in Spielerfarbe, Werkhallen des Arsenals mit Rundbogenfenstern und Glasdach.
from annex import *
import annex as AN, annex_imm as AI
import venezianer as P
from neuvolk import anbau
from annex_schweiz import ohne_uhr, tank_auf
def licht40(k, p, s=1.):
    x, y, z = p; P.lat(k, [(.13 * s, 0), (.12 * s, .08 * s), (.07 * s, .1 * s)], [P.IS2, P.IS], 8, p, cap=P.IS); P.lat(k, [(.035 * s, .1 * s), (.022 * s, .8 * s)], IRON, 6, p, cap=False); P.lat(k, [(.05 * s, .3 * s), (.05 * s, .38 * s)], T, 6, p, cap=False, m='t'); k.rod(IRON, (x - .15 * s, y + .66 * s, z), (x + .15 * s, y + .66 * s, z), .015 * s, 4)
    for dx, dy in ((-.15, .66), (0, .8), (.15, .66)): q = (x + dx * s, y + dy * s, z); P.lat(k, [(.035 * s, 0), (.065 * s, .13 * s)], 0xffc9b4, 6, q, cap=False, m='g'); P.lat(k, [(.075 * s, .125 * s), (.02 * s, .19 * s), (0, .25 * s)], [T, GOLD], 6, q, m=None)
def esse40(k, p, h, r=.16, rauch=True, n=9):
    """Schlot wie ein riesiger venezianischer Trichterkamin"""
    with k.at(p):
        P.bx(k, P.IS3, (0, 0, 0), (r * 3, h * .05, r * 3)); P.bx(k, P.ZB, (0, h * .05, 0), (r * 2.6, h * .2, r * 2.6)); P.bx(k, P.IS, (0, h * .25, 0), (r * 2.8, .05, r * 2.8), ohne=()); q = lambda y: r * (1.05 - .32 * (y - .26) / .6); P.lat(k, [(q(.26), h * .26), (q(.86), h * .86)], P.ZB, 8, ph=PI / 8, cap=False)
        [P.lat(k, [(q(y) + .012, h * y), (q(y + d) + .012, h * (y + d))], c, 8, ph=PI / 8, cap=False, m='t' if c == T else None) for y, d, c in ((.38, .015, P.IS), (.52, .06, T), (.68, .015, P.IS))]; P.lat(k, [(r * .73, h * .855), (r * .95, h * .865), (r * .8, h * .88), (r * 1.55, h * .965), (r * 1.55, h), (r * .9, h * 1.0), (r * .85, h * .97)], [P.IS, P.IS, P.ZB3, T, T, 0x17120f], 8, ph=PI / 8, cap=0x17120f); rauch and k.mark('smoke', (0, h + .06, 0))
def werk40(k, w, d, h):
    P.bx(k, P.ZB, (0, 0, 0), (w, h, d)); P.bx(k, P.IS3, (0, 0, 0), (w + .05, .09, d + .05)); P.ecken(k, w, h, d, P.IS, .05); P.bx(k, T, (0, h - .14, 0), (w + .02, .07, d + .02), ohne=(0, 1)); P.bx(k, P.IS, (0, h - .04, 0), (w + .08, .045, d + .08), ohne=()); n = 2 if w > .7 else 1
    def F(p, b, ry):
        with k.at(p, ry): P.bild(k, P.IS, P.rundP(b + .07, h * .52 + .04), .01); P.bild(k, GLOW, P.rundP(b, h * .52), .018, 'g'); [P.qd(k, IRON, (0, y, .022), (b, .014)) for y in (h * .16, h * .33)]
    [F((-w / 2 + w * (i + .5) / n, .16, e * d / 2), min(.24, w * .4), 0 if e > 0 else PI) for i in range(n) for e in (1, -1)]; [F((s * w / 2, .16, 0), min(.24, d * .4), s * PI / 2) for s in (1, -1)]; glasdach(k, (0, h, 0), w + .1, d + .1, .28, max(3, round(w / .3)), 0, P.HO2)
def turm40(k, p): P.campanile(k, (p[0], 0, p[2]), .36, 1.35, .3, .5, engel=False)
OHNE = tuple(f'n40_{n}' for n in ('temple_1', 'market_1', 'know_0', 'tower_1', 'tower_0', 'castle_0', 'barracks_1', 'arms_0', 'range_1', 'stable_1', 'siege_0'))
ALL = anbau(40, P, dict(w=P.ZB, z=P.IS, d=(P.BL, P.BL2), s=P.ZB2, m=P.HO2), turm40, dict(turm=(2.68, .2), licht=[(2.25, 2.72), (1.3, 2.74)], wimpel=(1.75, 2.8), schlot=(1.25, -2.62), werk=(2.68, .76, .42, .5), tank=(-.55, -1.35)), licht40, esse40, werk40, ohne_dach=OHNE)
for n in ('hall_2_40', 'n40_tower_1', 'n40_tower_0', 'n40_temple_1', 'n40_market_1', 'n40_know_0', 'n40_stable_1', 'n40_range_1', 'n40_castle_0', 'n40_barracks_1', 'n40_siege_0'): ALL['l5_' + n] = ohne_uhr(ALL['l5_' + n])
for n, p in (('fhome_40_0', (1.15, .05, -.75)), ('fhome_40_0_b', (1.2, .05, -.85)), ('fhome_40_1', (-.05, 1.66, -.5)), ('fhome_40_2', (-.4, 1.97, -.6)), ('fhome_40_2_b', (1.28, .05, -.6)), ('fhome_40_2_c', (.1, 1.9, -.65)), ('n40_castle_0', (.85, 1.18, -.85))): ALL['l5_' + n] = tank_auf(ALL['l5_' + n], p)      # neben Trichterkaminen und Altanen statt darin
