# Anbauten der Kaiserzeit (l4_…) und Dampfzeit (l5_…) für die Völker 16 Inka, 17 Mexica, 19 Mali, wie annex.py: die Grundmodelle werden abgetastet,
# dazu kommen Laternen, Türme, Banner, Schlote, Werkstätten und Uhren in der Bauweise des Volkes. Gruppen l16, l17, l19.
# annex.py kennt nur die Völker 0–13 (Liste ART, Laternen, Schlote); für die Dauer eines Baus werden dort eigene Einträge eingehängt und danach zurückgesetzt.
import annex as AN
from annex import *
import inka as I, mexica as X, mali as M
EIG = {16: dict(w=0xb9b1a2, z=0xe6b83a, d=(0xc9a45c, 0xb8944e), s=0x948e84, m=0x8a6a3a),            # Andesit, Gold, Stroh, Bronze
       17: dict(w=0xf2ead6, z=0xb8442f, d=(0xc9a45c, 0xb8944e), s=0xd8c8a8, m=0x4a3a30),            # Kalkputz, Rot, Stroh, dunkles Holz
       19: dict(w=0xc98a56, z=0xf2ead6, d=(0xa86a3e, 0x8f5a34), s=0xb07a4a, m=0x6b4a2e)}            # Lehm, Weiß, Lehmkuppel
VOELKER = (16, 17, 19)
class _Art:
    def __init__(s, b): s.b = b
    def __getitem__(s, i): return EIG[i] if i in EIG else s.b[i]
# ---------- Laterne, Schlot, Werkstatt in der Art des Volkes ----------
def licht2(k, f, p, s=1.):
    x, y, z = p
    if f == 16:                                                         # Steinpfeiler mit Bronzeschale und Feuer
        k.box(0x9a948a, (x, y, z), (.2 * s, .12 * s, .2 * s), b=0); k.box(0xb0a898, (x, y + .1 * s, z), (.15 * s, .68 * s, .15 * s), b=0); k.box(0x9a948a, (x, y + .76 * s, z), (.2 * s, .06 * s, .2 * s), b=0)
        rev(k, [(.04, 0), (.14, .06), (.16, .12)], 0x8a6a3a, 8, p=(x, y + .82 * s, z)); k.ball(EMBER, (x, y + .93 * s, z), .1 * s, 0, .1, m='g'); k.mark('fire', (x, y + .96 * s, z))
    elif f == 17:                                                       # gestufter Sockel mit tönernem Feuerbecken
        k.box(0xd8c8a8, (x, y, z), (.32 * s, .1 * s, .32 * s), b=0); k.box(0xb8442f, (x, y + .1 * s, z), (.24 * s, .1 * s, .24 * s), b=0); X.becken(k, (x, y + .2 * s, z), 1.15 * s)
    elif f == 19:                                                       # Lehmpfeiler mit Toron-Stäben und Öllampe
        k.box(0xc98a56, (x, y, z), (.22 * s, .78 * s, .22 * s), b=.03); [k.rod(0x6b4a2e, (x - .16 * s, y + h * s, z), (x + .16 * s, y + h * s, z), .016 * s, 4) for h in (.35, .6)]
        k.box(0xd29a66, (x, y + .78 * s, z), (.26 * s, .06 * s, .26 * s), b=0); k.cyl(0x8a4a2a, (x, y + .84 * s, z), .07 * s, .06 * s, 7, 1.3); k.ball(GLOW, (x, y + .93 * s, z), .055 * s, 0, m='g')
    else: AN_licht(k, f, p, s)
def esse2(k, p, h, f, r=.16, rauch=True, n=9):
    if f == 16: schlot(k, p, h, r * 1.05, 0x8f8a80, n, rauch, 0xe6b83a)
    elif f == 17: schlot(k, p, h, r, 0xe0d4ba, n, rauch, 0xb8442f)
    elif f == 19:
        with k.at(p):
            rev(k, [(r * 1.5, 0), (r * 1.35, h * .16), (r, h * .2), (r * .82, h * .9), (r * 1.1, h * .94), (r * 1.1, h), (r * .6, h), (r * .6, h * .95)], 0xb07a4a, n, jit=.05); k.cyl(0x17120f, (0, h * .95, 0), r * .62, .01, n)
            k.cyl(T, (0, h * .62, 0), r * .9, h * .07, n, .98, m='t'); [k.rod(0x6b4a2e, (-r * 1.3, h * y, 0), (r * 1.3, h * y, 0), .016, 4) for y in (.35, .5, .78)]; rauch and k.mark('smoke', (0, h + .06, 0))
    else: AN_esse(k, p, h, f, r, rauch, n)
def werk2(k, p, f, w=1.1, d=.9, h=.85, ry=0):
    """Werkstatt mit Glasdach: Inka aus Quadern, Mexica verputzt mit rotem Band, Mali aus Lehm mit Toron"""
    A = EIG[f]
    with k.at(p, ry):
        k.box(tint(A['w'], .85), (0, 0, 0), (w + .05, .14, d + .05), b=0); k.box(A['w'], (0, .12, 0), (w, h - .12, d), b=.03 if f == 19 else 0)
        if f == 16: [k.box(tint(A['w'], .9), (0, y, d / 2 + .004), (w * .98, .012, .01), b=0) for y in (h * .4, h * .7)]; k.box(A['z'], (0, h - .1, 0), (w + .03, .06, d + .03), b=0)
        if f == 17: k.box(A['z'], (0, h - .14, 0), (w + .03, .08, d + .03), b=0); k.box(0xc98a4a, (0, .12, 0), (w + .02, .1, d + .02), b=0)
        if f == 19: [k.rod(A['m'], (x, h * .55, d / 2 - .04), (x, h * .55, d / 2 + .1), .018, 4) for x in (-w * .35, 0, w * .35)]
        fenster(k, (0, h * .3, d / 2), 0, min(.4, w * .36), h * .42, 0xe9e2d0); glasdach(k, (0, h, 0), w + .16, d + .14, .34, max(3, round(w / .3)), 0, 0xe4e8ea if f == 17 else 0x9a7a4a)
# ---------- Haupthaus (hall_2): Plätze von Hand nach den abgetasteten Grundrissen (Felder, Becken und Bäume bleiben frei) ----------
def turm16(k, p): I.rund(k, p, .34, 1.15, 'fein', 10, 10); I.kegel(k, (p[0], 1.12, p[2]), .48, .68, 9, 3); k.cyl(T, (p[0], 1.13, p[2]), .4, .07, 10, .95, m='t')
def turm17(k, p): k.box(X.OCK, (p[0], 0, p[2]), (.84, .3, .84), b=0); X.kasten(k, (p[0], .3, p[2]), .72, 1.0, .72, X.PUTZ, 0, X.ROT, .1, True, None, True); X.federfahne(k, (p[0] + .2, 1.3, p[2] - .2), .8)
def turm19(k, p): M.lehm(k, (p[0], 0, p[2]), .74, 1.45, .74, M.LEHM, 0, .06, True, True, True, 'vlrh', 'vlrh', False); k.box(T, (p[0], 1.0, p[2] + .35), (.36, .14, .03), b=0, m='t')
TURM = {16: turm16, 17: turm17, 19: turm19}
# je Volk: Türme, Laternen, Wimpelpfosten (x, z) · Schlote, Werkstätten (x, z, Breite, Tiefe), Tank (x, z)
PLAN = {16: dict(turm=(2.45, 2.45), licht=[(.6, 2.65), (2.3, 1.45)], wimpel=(1.55, 2.75), schlot=(2.62, -2.62), werk=(2.3, 1.42, .9, .45), tank=(2.2, -.5)),
        17: dict(turm=(2.35, 2.4), licht=[(1.3, 2.7), (2.6, 1.0)], wimpel=(1.65, 2.75), schlot=(2.5, -2.45), werk=(2.0, .5, 1.1, .55), tank=(2.0, -1.0)),
        19: dict(turm=(1.7, .8), licht=[(1.2, 2.6), (.55, 2.75)], wimpel=(2.05, 2.8), schlot=(2.7, -2.45), werk=(1.1, -.3, .9, .6), tank=(1.5, -1.3))}
def h4(k, B, f):
    """Kaiserzeit: zwei Ecktürme, Laternen vorn, Wimpelleine, Zeichen über dem Eingang, Knauf auf dem Dach"""
    P = PLAN[f]; x, z = P['turm']; [TURM[f](k, (q * x, 0, z)) for q in (1, -1)]
    [licht2(k, f, (q * x, 0, z), 1.0) for x, z in P['licht'] for q in (1, -1) if f != 16 or x < 2]
    x, z = P['wimpel']; [(k.rod(EIG[f]['m'], (q * x, 0, z), (q * x, 1.75, z), .035, 5), k.ball(GOLD, (q * x, 1.8, z), .06, 0)) for q in (1, -1)]; wimpel(k, (-x, 1.7, z), (x, 1.7, z), 13, .3)
    y = min(B.top * .55, 2.2); zz = B.z(0, y, -9); zz > -2.6 and (sundisc(k, (0, y, zz + .03), .32, 0, 12, GOLD) if f == 16 else X.schild17(k, (0, y, zz + .03), .3, 0, T, X.PUTZ) if f == 17 else hang(k, (0, y + .35, zz + .05), .5, .7, emblem=GOLD))
    x, y, z = B.peak(); AN.spitze(k, (x, y - .05, z), 1.)
def h5(k, B, f):
    """Dampfzeit: zwei Schlote hinten, Werkstätten, Wassertank auf dem Dach, Uhr über dem Eingang, Leitung vorn"""
    P = PLAN[f]; x, z = P['schlot']; [esse2(k, (q * x, 0, z), 4.6 if q > 0 else 3.8, f, .2 if q > 0 else .17, q > 0) for q in (1, -1)]
    x, z, w, d = P['werk']; [werk2(k, (q * x, 0, z), f, w, d, .8) for q in (1, -1)]
    x, z = P['tank']; tank(k, (x, B.y(x, z) - .05, z), .9, .32, EIG[f]['m'], 0x5a6068)
    a = next((h for h in (min(B.top * .5, 2.0), 1.6, 1.3, 1.05) if B.wand(0, h - .2, h + .2) and B.z(0, h) < .4), None); a and uhr(k, (0, a + .1, B.z(0, a) + .05), .28)
    x, z = P['schlot']; rohr(k, [(x - .05, 1.6, z + .3), (x - .05, 2.0, z + .5), (x - .6, 2.2, z + .5)], .06); mastdraht(k, (-2.8, 0, 2.88), (2.8, 0, 2.88), 1.6)
# ---------- Wohnhäuser: Laterne, Banner oder Wimpel, Knauf ----------
def k4h(k, B, f):
    w = B.w; [licht2(k, f, (x, 0, z), .8) for x, z in AN.ecken(B, 1)]; x, y, z = B.peak(); AN.spitze(k, (x, y - .04, z), .75)
    g = next((h for h in (.95, .8, 1.15) if B.wand(0, h, h + .35)), None)
    if g: hang(k, (0, g + .42, B.z(0, g + .2) + .05), .34, .5, emblem=GOLD)
    else: P = [(s * w * .5, w * .86) for s in (1, -1)]; ok = all(AN.frei(B, *q, .08) for q in P); ok and ([k.rod(EIG[f]['m'], (q[0], 0, q[1]), (q[0], 1.15, q[1]), .025, 5) for q in P], wimpel(k, (P[0][0], 1.1, P[0][1]), (P[1][0], 1.1, P[1][1]), 6, .12))
def mach2(fn, n, *a):
    """wie annex.mach, aber mit den eigenen Völkern in ART, Laternen, Schloten und den Bauten ohne Gauben"""
    def g(k):
        k.ao = .9; k.aos = .6; alt = AN.ART, AN.licht, AN.esse, AN.ORG
        AN.ART, AN.licht, AN.esse, AN.ORG = _Art(alt[0]), licht2, esse2, tuple(alt[3]) + (16, 19)
        try: fn(k, AN.bau(n), *a)
        finally: AN.ART, AN.licht, AN.esse, AN.ORG = alt
    return g
AN_licht, AN_esse = AN.licht, AN.esse
for m in (I, X, M): AN.MODS.update(m.ALL)                              # Grundmodelle zum Abtasten
ALL = {}
for f in VOELKER:
    ALL[f'l4_hall_2_{f}'] = mach2(h4, f'hall_2_{f}', f); ALL[f'l5_hall_2_{f}'] = mach2(h5, f'hall_2_{f}', f)
    for n in [f'fhome_{f}_{l}{v}' for l in (0, 1, 2) for v in ('', '_b', '_c')]:
        if n in AN.MODS: ALL[f'l4_{n}'] = mach2(k4h, n, f); ALL[f'l5_{n}'] = mach2(AN.k5, n, f, 'haus')
    for q, art in AN.SMALL:
        n = f'n{f}_{q}'
        if n in AN.MODS: ALL[f'l4_{n}'] = mach2(AN.k4, n, f, art); ALL[f'l5_{n}'] = mach2(AN.k5, n, f, art)
