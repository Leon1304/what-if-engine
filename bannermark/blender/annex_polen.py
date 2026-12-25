# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für Volk 22 Polen-Litauen, wie annex_imm.py: die Grundmodelle werden abgetastet, dazu kommen Laternen, Ziegeltürme mit Kupferhelm,
# Wimpel, Ziegelschlote und Werkstätten. Die eigenen Einträge hängen nur während eines Baus in annex.py. Gruppe l22.
import annex as AN
from mathutils import Vector
from tracht import two
from late import GLAS, GLAS2
from annex import *
import polen as PL
E22 = dict(w=PL.WEISS, z=PL.ZIEG, d=(0x8a6a4a, 0x765a3e), s=PL.STEIN, m=PL.HOLZD)
class _Art22:
    def __init__(s, b): s.b = b
    def __getitem__(s, i): return E22 if i == 22 else s.b[i]
def licht22(k, f, p, s=1.):
    """Eiserne Laterne auf Steinfuß, Band in Spielerfarbe"""
    if JETZT[1] == 'fhome_22_1_c': p = (-abs(p[0]), p[1], p[2])          # rechts läuft der Mühlbach
    if f != 22: return AN_licht(k, f, p, s)
    x, y, z = p; k.box(PL.STEIN, (x, y, z), (.2 * s, .14 * s, .2 * s), b=0); k.rod(IRON, (x, y + .12 * s, z), (x, y + .84 * s, z), .03 * s, 6); k.cyl(T, (x, y + .5 * s, z), .042 * s, .1 * s, 6, m='t'); k.box(IRON, (x, y + .82 * s, z), (.17 * s, .03 * s, .17 * s), b=0)
    k.box(GLOW, (x, y + .85 * s, z), (.12 * s, .15 * s, .12 * s), b=0, m='g'); [k.box(IRON, (x + a * .062 * s, y + .85 * s, z + b * .062 * s), (.018 * s, .16 * s, .018 * s), b=0) for a in (1, -1) for b in (1, -1)]; k.cone(IRON, (x, y + 1.0 * s, z), .13 * s, .11 * s, 4, ph=PI / 4); k.ball(GOLD, (x, y + 1.13 * s, z), .025 * s, 0)
def esse22(k, p, h, f, r=.16, rauch=True, n=9):
    if f != 22: return AN_esse(k, p, h, f, r, rauch, n)
    k.box(PL.STEIN, (p[0], p[1], p[2]), (r * 2.9, h * .06, r * 2.9), b=0); k.box(PL.ZIEG2, (p[0], p[1] + h * .06, p[2]), (r * 2.5, h * .14, r * 2.5), b=0); schlot(k, (p[0], p[1] + h * .18, p[2]), h * .82, r, PL.ZIEG, n, rauch, PL.WEISS)
def werk22(k, p, w, d, h):
    """Werkstatt aus Ziegeln mit Glasdach und weißem Gesims"""
    with k.at(p): k.box(PL.STEIN, (0, 0, 0), (w + .05, .14, d + .05), b=0); k.box(PL.ZIEG, (0, .12, 0), (w, h - .12, d), b=0); k.box(PL.WEISS, (0, h - .12, 0), (w + .04, .06, d + .04), b=0); [k.box(PL.WEISS, (q * (w / 2 - .03), .12, d / 2), (.08, h - .24, .03), b=0) for q in (1, -1)]; fenster(k, (0, h * .3, d / 2), 0, min(.4, w * .36), h * .42, 0xe9e2d0); glasdach(k, (0, h, 0), w + .14, d + .12, .32, max(3, round(w / .3)), 0, 0xe4e8ea)
def turm22(k, p): PL.rturm(k, p, .3, 1.35, PL.ZIEG, 10, False, .2, 8); k.cyl(T, (p[0], 1.02, p[2]), .32, .08, 10, m='t'); k.cyl(PL.WEISS, (p[0], 1.33, p[2]), .36, .06, 10); PL.helm22(k, (p[0], 1.39, p[2]), .56, .95)
def h4(k, B):
    """Kaiserzeit: zwei Ziegeltürme vorn, Laternen, Wimpelleine, Banner am Rathausturm"""
    [turm22(k, (q * 2.5, 0, 2.52 if q < 0 else -2.55)) for q in (1, -1)]; [licht22(k, 22, (q * x, 0, z)) for q in (1, -1) for x, z in ((.45, 2.72), (1.35, 2.72))]
    [(k.rod(PL.HOLZD, (q * 1.75, 0, 2.78), (q * 1.75, 1.7, 2.78), .035, 5), k.ball(GOLD, (q * 1.75, 1.75, 2.78), .06, 0)) for q in (1, -1)]; wimpel(k, (-1.75, 1.65, 2.78), (1.75, 1.65, 2.78), 13, .3); [hang(k, (q * .68, 1.6, B.z(q * .68, 1.35) + .05), .3, .6, emblem=GOLD) for q in (1, -1)]
def h5(k, B):
    """Dampfzeit: zwei Schlote hinten, Werkstätten an den Giebelseiten, Wassertank, Leitungen (die Uhr sitzt schon am Rathausturm)"""
    [esse22(k, (q * 2.62, 0, -2.62), 4.6 if q > 0 else 3.8, 22, .19 if q > 0 else .16, q > 0) for q in (1, -1)]; [werk22(k, (q * 2.6, 0, -.55), .5, .95, .8) for q in (1, -1)]; tank(k, (1.35, B.y(1.35, -1.35) - .1, -1.35), .75, .3, PL.HOLZ2, 0x5a6068)
    rohr(k, [(2.57, 1.6, -2.35), (2.57, 1.95, -2.2), (1.9, 2.1, -2.0)], .06); mastdraht(k, (-2.8, 0, 2.88), (2.8, 0, 2.88), 1.6)
def k4h(k, B):
    w = B.w; [licht22(k, 22, (x, 0, z), .8) for x, z in AN.ecken(B, 1)]; x, y, z = B.peak(); AN.spitze(k, (x, y - .04, z), .75); g = next((h for h in (.95, .8, 1.15) if B.wand(0, h, h + .35)), None)
    if g and JETZT[1] not in ('fhome_22_1_b', 'fhome_22_1_c', 'fhome_22_2_c'): hang(k, (0, g + .42, B.z(0, g + .2) + .05), .34, .5, emblem=GOLD)
    elif JETZT[1] != 'fhome_22_1_b': P = [(s * w * .5, w * .86) for s in (1, -1)]; all(AN.frei(B, *q, .08) for q in P) and ([k.rod(PL.HOLZD, (q[0], 0, q[1]), (q[0], 1.15, q[1]), .025, 5) for q in P], wimpel(k, (P[0][0], 1.1, P[0][1]), (P[1][0], 1.1, P[1][1]), 6, .12))
def dachglas22(k, p, w, d, h, n=6, ry=0, c=0x4a5058, g=GLAS):
    """Statt des aufgesetzten Glasdachs: Glasfläche in der Dachneigung (steile Schindel- und Ziegeldächer), Neigung am Grundmodell abgetastet"""
    if d < .7: return AN_glas(k, p, w, d, h, n, ry, c, g)
    B = JETZT[0]; e = .16; N = lambda x, z: ((B.y(x + e, z) - B.y(x - e, z)) / 2 / e, (B.y(x, z + e) - B.y(x, z - e)) / 2 / e); glatt = lambda x, z: (lambda g: .2 < max(abs(g[0]), abs(g[1])) < 2.2 and all(abs(B.y(x + a, z + b) - B.y(x, z) - g[0] * a - g[1] * b) < .09 for a in (-.24, .24) for b in (-.24, .24)))(N(x, z))
    x, z = next(((p[0] * a, p[2] * b) for b in (.72, 1, .85, .6, .45, 1.15) for a in (.72, .5, 1) if glatt(p[0] * a, p[2] * b)), (p[0] * .72, p[2])); gx, gz = N(x, z); y = B.y(x, z)
    if abs(gx) > abs(gz): t, b = Vector((0, 0, 1)), Vector((1, gx, 0)).normalized()
    else: t, b = Vector((1, 0, 0)), Vector((0, gz, 1)).normalized()
    m = t.cross(b); m = m if m.y > 0 else -m; C = Vector((x, y, z)) + m * .09; L, W = min(1.1, w * .62), .56; P = lambda u, v, o=0: tuple(C + t * L * u + b * W * v + m * o)
    for i in range(4): u0, u1 = -.5 + i / 4, -.5 + (i + 1) / 4; two(k, [P(u0, -.5), P(u1, -.5), P(u1, .5), P(u0, .5)], [(0, 1, 2, 3)], mix(g, GLAS2, i % 2 * .5))
    [k.beam(c, P(-.5 + i / 4, -.55, .01), P(-.5 + i / 4, .55, .01), .035, .05, 0) for i in range(5)]; [k.beam(PL.WEISS, P(-.54, v, 0), P(.54, v, 0), .07, .09, 0) for v in (-.55, .55)]; [k.beam(PL.WEISS, P(u, -.55, -.05), P(u, .55, -.05), .06, .12, 0) for u in (-.52, .52)]
JETZT = [None, '']                                                     # Grundmodell und sein Name
HAUBE = ('n22_temple_1', 'n22_castle_0', 'n22_stable_1')               # tragen schon eine Kupferhaube: kein zweiter Dachreiter darauf
def mach22(fn, n, *a):
    """wie annex.mach, mit den eigenen Einträgen für Volk 22"""
    def g(k):
        k.ao = .9; k.aos = .6; alt = AN.ART, AN.licht, AN.esse, AN.glasdach, AN.kuppel, AN.lampe; JETZT[:] = AN.bau(n), n; AN.ART, AN.licht, AN.esse, AN.glasdach, AN.kuppel = _Art22(alt[0]), licht22, esse22, dachglas22, (lambda k, *a, **w: None) if n in HAUBE else alt[4]; AN.lampe = (lambda k, p, *a, **w: alt[5](k, (-abs(p[0]) if n == 'fhome_22_1_c' else p[0], *p[1:]), *a, **w))
        try: fn(k, JETZT[0], *a)
        finally: AN.ART, AN.licht, AN.esse, AN.glasdach, AN.kuppel, AN.lampe = alt
    return g
AN_licht, AN_esse, AN_glas = AN.licht, AN.esse, AN.glasdach; AN.MODS.update(PL.ALL)
ALL = {'l4_hall_2_22': mach22(h4, 'hall_2_22'), 'l5_hall_2_22': mach22(h5, 'hall_2_22')}
for n in [f'fhome_22_{l}{v}' for l in (0, 1, 2) for v in ('', '_b', '_c')]: ALL[f'l4_{n}'] = mach22(k4h, n); ALL[f'l5_{n}'] = mach22(AN.k5, n, 22, 'haus')
for q, art in AN.SMALL:
    n = f'n22_{q}'
    if n in AN.MODS: ALL[f'l4_{n}'] = mach22(AN.k4, n, 22, art); ALL[f'l5_{n}'] = mach22(AN.k5, n, 22, art)
