# Anbauten für Kaiserzeit (l4_…) und Dampfzeit (l5_…) an die Bauten der Völker 14 Nordleute, 15 Steppenreiter, 18 Ägypter, gebaut wie in annex.py:
# das Grundmodell wird abgetastet, die Anbauten kommen in der Art des Volkes dazu. Gilt auch für die Wohnhaus-Varianten fhome_<f>_<stufe>_b / _c.
# annex.py kennt nur die Völker 0–13; für die Dauer eines Modells bekommt es hier die Art, Laternen und Schornsteine dieser drei Völker.
from late import *
from common import *
from nations import mt
import annex as AX, drei as D, nord as N14, steppe as N15, nil as N18
for m in (N14, N15, N18): AX.MODS.update(m.ALL)
IRO = AX.IRO
ART = {14: dict(w=0x8c6644, z=0xb4432e, d=(0x7d9a48, 0x96b158), s=0x7a7c75, m=IRO), 15: dict(w=0xf6f1e6, z=0x2f9fae, d=(0xd9ccb0, 0xc4b494), s=0xc9a06a, m=0x9a6f2e), 18: dict(w=0xf3e7c8, z=0x2a64b0, d=(0xd8bc78, 0xc4a462), s=0xc99c68, m=BRONZE)}
ORG = (14, 15)                                                          # Torf- und Filzdächer: keine Gauben und Balkone, dafür geschnitzte Pfosten
def licht(k, f, p, s=1.):
    """Laterne in der Art des Volkes: Feuerkorb, Feuerschale, Bronzeständer – auf einem Sockel, damit sie so hoch steht wie die Laternen der anderen"""
    x, y, z = p; c = ART[f]['s']
    if f == 14: k.box(c, p, (.24, .3, .24), b=.02); N14.licht(k, (x, y + .3, z), 1.1)
    elif f == 15: k.cyl(ART[f]['m'], p, .1, .3, 7); N15.licht(k, (x, y + .3, z), 1.1)
    else: k.box(N18.KALK2, p, (.24, .3, .24), b=0); N18.licht(k, (x, y + .3, z), 1.1)
def esse(k, p, h, f, r=.16, rauch=True, n=9):
    """Schornstein: Feldstein bei den Nordleuten, sonst gerundeter Lehmschlot mit Bändern"""
    A = ART[f]
    if f == 14: schlot(k, p, h, r, A['s'], n, rauch, 0xb4b5ae); return
    with k.at(p):
        c = A['s']; rev(k, [(r * 1.5, 0), (r * 1.35, h * .16), (r, h * .2), (r * .8, h * .9), (r * 1.1, h * .94), (r * 1.1, h), (r * .6, h), (r * .6, h * .95)], c, n, jit=.05); k.cyl(0x17120f, (0, h * .95, 0), r * .62, .01, n)
        a, b = {15: (0x2f9fae, 0xc0392b), 18: (0x2a64b0, 0xd99a3a)}[f]; k.cyl(T, (0, h * .62, 0), r * .9, h * .07, n, .98, m='t'); k.cyl(a, (0, h * .56, 0), r * .92, h * .045, n); k.cyl(b if f == 18 else a, (0, h * .7, 0), r * .88, h * .045, n)
        if f == 15: [k.add([(math.sin(q - .3) * r, h * .3, math.cos(q - .3) * r), (math.sin(q + .3) * r, h * .3, math.cos(q + .3) * r), (math.sin(q) * r * .96, h * .42, math.cos(q) * r * .96)], [(0, 1, 2)], (a, 0xf6f1e6)[i % 2], jit=0) for i, q in enumerate([(i + .5) / n * TAU for i in range(n)])]
        rauch and k.mark('smoke', (0, h + .06, 0))
def werk(k, p, f, w=1.1, d=.9, h=.85, ry=0):
    """Werkstatt der Dampfzeit: Bohlen mit Steinsockel, Filzwände mit Muster oder weißer Putz mit Gesims, Glasdach"""
    A = ART[f]
    with k.at(p, ry):
        if f == 14: k.box(A['s'], (0, 0, 0), (w + .06, .22, d + .06), b=0); [k.box(mix(0x8c6644, 0x6e4c34, (i * .37) % 1), (-w / 2 + w * (i + .5) / 8, .2, d / 2 - .02), (w / 8 - .01, h - .2, .05), b=0) for i in range(8)]; k.box(0x6e4c34, (0, .2, 0), (w, h - .2, d - .04), b=0); k.box(A['z'], (0, h - .1, d / 2), (w + .04, .06, .04), b=0)
        elif f == 15:
            k.box(A['w'], (0, 0, 0), (w, h, d), b=.04); k.box(0xc4b494, (0, 0, 0), (w + .04, .12, d + .04), b=0); n = max(3, round(w / .26))
            for i in range(n): x = -w / 2 + w * (i + .5) / n; q = w / n * .42; k.add([(x - q, h * .55, d / 2 + .012), (x + q, h * .55, d / 2 + .012), (x, h * .85, d / 2 + .012)], [(0, 1, 2)], T if i % 2 else A['z'], 't' if i % 2 else 'v', jit=0)
        else: k.box(A['w'], (0, 0, 0), (w, h, d), b=0); k.box(A['z'], (0, h - .13, 0), (w + .03, .07, d + .03), b=0); k.box(N18.KALK3, (0, 0, 0), (w + .05, .14, d + .05), b=0)
        f != 15 and fenster(k, (0, h * .3, d / 2), 0, min(.4, w * .36), h * .42, 0xe9e2d0)
        glasdach(k, (0, h, 0), w + .16, d + .14, .34, max(3, round(w / .3)), 0, 0xe4e8ea if f == 18 else 0x9a7a4a)
def frei_(B, P, n=99): return [p for p in P if AX.frei(B, p[0], p[1])][:n]
# ---------- Haupthallen ----------
def h4_14(k, B):                                                        # Nordleute: geschnitzte Drachenpfosten am Tor, Runensteine, Feuerkörbe, Wimpel zwischen den Pfosten
    for s in (1, -1):
        if AX.frei(B, s * .95, 2.6): k.rod(0x4a3324, (s * .95, 0, 2.6), (s * .95, 1.5, 2.6), .08, 7, .9); dragon(k, (s * .95, 1.45, 2.6), .55, 0, 0x4a3324, GOLD); [k.cyl(c, (s * .95, y, 2.6), .095, .06, 7, m=mt(c)) for y, c in ((.5, T), (.8, 0xb4432e), (1.1, T))]
    x, y, z = B.peak(); AX.kuppel(k, (x, y - .05, z), 14, .32, 1.1); AX.wimpel(k, (-.95, 1.35, 2.6), (.95, 1.35, 2.6), 9, .2); [licht(k, 14, (x, 0, z)) for x, z in frei_(B, [(-2.5, 2.5), (2.5, 2.5), (-2.55, .2), (2.55, .2), (-2.5, -2.4), (2.5, -2.4)], 4)]
    [N14.runenstein(k, (x, 0, z), 1.1) for x, z in frei_(B, [(-1.8, 2.55), (1.8, 2.55), (-2.6, 1.3), (2.6, 1.3)], 2)]
def h5_14(k, B):
    P = frei_(B, [(2.3, -1.0), (-2.3, -1.0), (2.3, .6), (-2.3, .6)], 2)
    for i, (x, z) in enumerate(P): werk(k, (x, 0, z), 14, 1.1, .95, 1.0, PI / 2 if x > 0 else -PI / 2)
    esse(k, (2.6, 0, -2.0), 3.6, 14, .22); esse(k, (-2.6, 0, -2.0), 3.1, 14, .18, False); tank(k, (0, 0, -2.75), 1.5, .38, 0x6e4c34, 0x4c545e); AX.schwung(k, (2.35, 0, 2.0), .42, -PI / 2); AX.mastdraht(k, (-2.6, 0, 2.6), (2.6, 0, 2.6), 1.7)
def h4_15(k, B):                                                        # Steppenreiter: Kreis aus Rossschweif-Standarten, Gästejurten, Feuerschalen
    for i in range(9):
        a = PI * (.22 + .56 * i / 8); x, z = math.cos(a) * 2.75, math.sin(a) * 2.75
        AX.frei(B, x, z) and N15.tug(k, (x, 0, z), 1.8)
    x, y, z = B.peak(); AX.spitze(k, (x, y - .04, z), 1.3)
    [N15.jurte(k, (x, 0, z), .55, .5, .4, 0, False, True, 10, False) for x, z in frei_(B, [(-2.35, -2.3), (2.35, -2.3), (-2.4, -1.2), (2.4, -1.2)], 2)]
    [licht(k, 15, (x, 0, z)) for x, z in frei_(B, [(-1.3, 2.7), (1.3, 2.7), (-2.6, .5), (2.6, .5)], 4)]
def h5_15(k, B):
    for x, z in frei_(B, [(2.25, -.6), (-2.25, -.6), (2.3, .9), (-2.3, .9)], 2): werk(k, (x, 0, z), 15, 1.1, 1.0, .95, PI / 2 if x > 0 else -PI / 2)
    esse(k, (2.55, 0, -1.8), 3.7, 15, .22); esse(k, (-2.55, 0, -1.8), 3.1, 15, .18, False); tank(k, (0, 0, -2.8), 1.4, .4, 0xa8865a, 0x4c545e); AX.windrad(k, (-2.5, 0, 2.4), 2.2, .5, 0x9a6a3e); AX.mastdraht(k, (-2.6, 0, 2.75), (2.6, 0, 2.75), 1.7)
def h4_18(k, B):                                                        # Ägypter: Sitzbilder am Tor, Widdersphingen am Weg, Feuerschalen, Wimpelmasten
    x, y, z = B.peak(); AX.kuppel(k, (x, y - .05, z), 18, .34, 1.1)
    for s in (1, -1):
        x = s * 2.2
        if True:
            with k.at((x, 0, 2.0)): k.box(N18.KALK3, (0, 0, 0), (.6, .3, .6), b=0); k.box(N18.KALK2, (0, .3, -.1), (.42, .45, .36), b=0); k.box(N18.KALK2, (0, .3, .1), (.42, .22, .3), b=0); k.box(N18.KALK, (0, .75, -.12), (.32, .42, .26), b=0); k.blob(N18.KALK, (0, 1.28, -.1), (.12, .14, .12), 0, 0); [k.box(T, (q * .13, .98, -.02), (.06, .32, .1), b=0, m='t') for q in (1, -1)]; k.box(T, (0, 1.32, -.12), (.26, .1, .24), b=0, m='t'); k.cone(GOLD, (0, 1.42, -.04), .03, .1, 4)
    [N18.sphinx(k, (x, 0, z), .6, 0) for x, z in frei_(B, [(-.7, 2.75), (.7, 2.75), (-2.6, 1.0), (2.6, 1.0)], 4)]; [licht(k, 18, (x, 0, z)) for x, z in frei_(B, [(-2.6, -.4), (2.6, -.4), (-2.6, -1.6), (2.6, -1.6)], 2)]
    [N18.fahne(k, (x, 0, z), 2.4, .5, 1.0) for x, z in frei_(B, [(-1.7, 2.75), (1.7, 2.75)], 2)]
def h5_18(k, B):
    for x, z in frei_(B, [(2.3, -.9), (-2.3, -.9), (2.4, .5), (-2.4, .5)], 2): werk(k, (x, 0, z), 18, 1.0, 1.0, 1.0, PI / 2 if x > 0 else -PI / 2)
    esse(k, (2.6, 0, -2.6), 3.8, 18, .22); esse(k, (-2.6, 0, -2.6), 3.2, 18, .18, False); tank(k, (0, 0, -2.85), 1.5, .4, 0xc99c68, 0x4c545e); AX.schwung(k, (2.5, 0, 1.7), .42, -PI / 2); AX.mastdraht(k, (-2.7, 0, 2.85), (2.7, 0, 2.85), 1.8)
H = {14: (h4_14, h5_14), 15: (h4_15, h5_15), 18: (h4_18, h5_18)}
# ---------- Zusammenbau: annex.py für die Dauer eines Modells auf diese Völker umstellen ----------
def mach(fn, n, f, *a):
    def g(k):
        alt = AX.ART, AX.ORG, AX.licht, AX.esse; A0 = dict(alt[0]) if isinstance(alt[0], dict) else dict(enumerate(alt[0]))
        AX.ART, AX.ORG, AX.licht, AX.esse = {**A0, **ART}, tuple(alt[1]) + ORG, licht, esse
        try: k.ao = .9; k.aos = .6; fn(k, AX.bau(n), *((f,) + a if fn in (AX.k4, AX.k5) else a))
        finally: AX.ART, AX.ORG, AX.licht, AX.esse = alt
    return g
ALL = {}
for f in (14, 15, 18):
    ALL[f'l4_hall_2_{f}'] = mach(H[f][0], f'hall_2_{f}', f); ALL[f'l5_hall_2_{f}'] = mach(H[f][1], f'hall_2_{f}', f)
    for n, art in [(f'fhome_{f}_{l}{v}', 'haus') for l in (0, 1, 2) for v in ('', '_b', '_c')] + [(f'n{f}_{q}', art) for q, art in AX.SMALL]:
        if n in AX.MODS: ALL[f'l4_{n}'] = mach(AX.k4, n, f, art); ALL[f'l5_{n}'] = mach(AX.k5, n, f, art)
