# Anbauten für Kaiserzeit (l4_…) und Dampfzeit (l5_…) an die vorhandenen Bauten der 14 Völker. Das Spiel legt sie beim Zeichnen auf das Grundmodell
# (js/late.js): Grundmodell + l4, ab der Dampfzeit zusätzlich l5. Höhen und Wände werden hier am Grundmodell abgetastet, nichts wird neu gebaut.
# Gruppen l0 … l13, eine kleine Datei je Volk. Feinere Dach- und Wandfarben setzt js/late.js.
import importlib, zlib
from late import *
from kit import Kit
from mathutils import Vector
from mathutils.bvhtree import BVHTree
import tribes2, east, empires
MODS = {}
for m in ('halls', 'war', 'works', 'walls', 'neutral', 'tribes', 'tribes2', 'nations', 'empires', 'east', 'south', 'reuse'):
    try: MODS |= importlib.import_module(m).ALL
    except ModuleNotFoundError: pass
import os, re
for m in sorted(f[:-3] for f in os.listdir(os.path.dirname(os.path.abspath(__file__))) if re.match(r'wohn_\w+\.py$', f)): MODS |= importlib.import_module(m).ALL   # Wohnhaus-Varianten _b/_c
class Bau:
    """Grundmodell zum Abtasten: y = Dachhöhe über (x, z), z = vorderste Wand auf Höhe y, x = Seitenwand"""
    def __init__(s, n):
        k = Kit(zlib.crc32(n.encode()) % 9973); MODS[n](k); V, F = [], []
        for nm, (v, f, _, _) in k.L.items(): o = k.parts.get(nm, {'p': (0, 0, 0)})['p']; i = len(V); V += [(x + o[0], y + o[1], z + o[2]) for x, y, z in v]; F += [[i + a for a in q] for q in f]
        s.T = BVHTree.FromPolygons([Vector(p) for p in V], F, epsilon=0); s.w = max(abs(p[0]) for p in V); s.top = max(p[1] for p in V)
    def y0(s, x, z): h = s.T.ray_cast(Vector((x, 12, z)), Vector((0, -1, 0))); return h[0].y if h[0] else 0.
    def y(s, x, z, r=.1): return min(s.y0(x + a, z + b) for a, b in ((0, 0), (r, 0), (-r, 0), (0, r), (0, -r)))       # dünne Masten und Fahnen zählen nicht
    def z(s, x, y, d=.0): h = s.T.ray_cast(Vector((x, y, 6)), Vector((0, 0, -1))); return (h[0].z if h[0] else d)
    def x(s, q, y, z, d=.0): h = s.T.ray_cast(Vector((q * 6, y, z)), Vector((-q, 0, 0))); return (h[0].x if h[0] else q * d)
    def peak(s, w=None, q=.16):
        w = w or s.w * .62; n = 13; G = [(s.y(x, z, q), -abs(x) * .02 - abs(z) * .01, x, z) for x in [(-1 + 2 * i / (n - 1)) * w for i in range(n)] for z in [(-1 + 2 * i / (n - 1)) * w for i in range(n)]]; m = max(G); return m[2], m[0], m[3]
    def wand(s, x, y0, y1): a, b = s.z(x, y0), s.z(x, y1); return abs(a - b) < .09 and a > -.6                      # steht dort vorn eine senkrechte Wand?
# ---------- Was jedes Volk ausmacht: Wand, Zier, Dach, Schornstein, Metall ----------
IRO = 0x2f343b
ART = [dict(w=0xeadfc2, z=0xd8c9a4, d=(0x5f7f4a, 0x7a9a5c), s=0xa5523c, m=IRO), dict(w=0xf6ecd2, z=0xe0b04e, d=(TEAL, 0x5fb4ae), s=0xe9d3a2, m=0x9a6f2e), dict(w=0x8a6a48, z=0xd8b070, d=(0x5f4632, 0x76583c), s=0x8d8f94, m=IRO), dict(w=0x5a5258, z=COPPER2, d=(COPPER, 0xd08850), s=0x4a4448, m=0xb8683a),
       dict(w=0xd9b47c, z=0xc4512e, d=(0xb89a4e, 0x9c8040), s=0xc98a5a, m=0x7a5532), dict(w=0xb98a56, z=0x3fae86, d=(0x9a8a3e, 0x85763a), s=0xb06a44, m=0x7c5230), dict(w=0xd9d2bc, z=0x3fae86, d=(0xc9ab5e, 0xb0944c), s=0xcfc8b2, m=GOLD), dict(w=0xa5583f, z=0xe9e6dc, d=(0x5b6674, 0x748294), s=0x9a4f3c, m=IRO),
       dict(w=0xf4eedd, z=0xb5432f, d=(0xc0633a, 0xd07a4c), s=0xb5634a, m=BRONZE), dict(w=0xe2d4b0, z=0xb5432f, d=(0xb8583a, 0xc96c48), s=0xc2a67e, m=BRONZE), dict(w=0xf4f0e6, z=0x3a2c28, d=(0x4c5666, 0x5f6c7e), s=0x8f5a48, m=0x3a3230), dict(w=0xf0dcae, z=0x7a2f5a, d=(0xc97a4a, 0xd88e5c), s=0xe0b88a, m=0x9a6f2e),
       dict(w=0xf4f2ea, z=0x2f7f9a, d=(0x7f9cb4, 0x94b0c6), s=0xe9dcc4, m=0x9a6f2e), dict(w=0xc98a5a, z=0x2f2a28, d=(0xc9a24f, 0xb0893e), s=0xb5683c, m=0x6b4a2e)]
# ---------- Bauteile in der Art des Volkes ----------
def perlen(k, p, h, r=.05, n=5):
    """Geschnitzter Pfosten mit bunten Bändern"""
    k.rod(BARK, p, (p[0], p[1] + h, p[2]), r, 7, .9); [k.cyl(c, (p[0], p[1] + h * (.3 + .13 * i), p[2]), r * 1.25, h * .07, 8, m=m) for i, (c, m) in enumerate(((T, 't'), (0xf4ead2, 'v'), (0x2f2a28, 'v'), (T, 't'), (0xe0b04e, 'v'))[:n])]
def licht(k, f, p, s=1.):
    """Laterne in der Bauweise des Volkes"""
    if f in (0, 3, 7): lampe(k, p, 1.1, ART[f]['m'], s)
    elif f == 2: x, y, z = p; k.rod(NORD2, p, (x, y + 1.15 * s, z), .05 * s, 6, .85); k.beam(NORD2, (x, y + 1.05 * s, z), (x, y + 1.12 * s, z + .24 * s), .05 * s, .05 * s, 0); k.cyl(GLOW, (x, y + .84 * s, z + .22 * s), .055 * s, .15 * s, 6, 1.2, m='g'); k.cone(NORD, (x, y + .98 * s, z + .22 * s), .1 * s, .1 * s, 6); k.cone(GOLD, (x, y + 1.15 * s, z), .05 * s, .12 * s, 5)
    elif f in (1, 11, 12): x, y, z = p; m = ART[f]['m']; k.cyl(ART[f]['w'], p, .12 * s, .2 * s, 8, .8); k.rod(m, p, (x, y + 1.02 * s, z), .032 * s, 6); [k.tube(m, [(x, y + .9 * s, z), (x + q * .16 * s, y + 1.02 * s, z), (x + q * .24 * s, y + .93 * s, z)], .016 * s, 4) for q in (1, -1)]; [(rev(k, [(0, 0), (.06, .06), (.06, .13), (0, .2)], GLOW, 7, m='g', p=(x + q * .24 * s, y + .72 * s, z)), k.cone(m, (x + q * .24 * s, y + .88 * s, z), .06 * s, .07 * s, 6)) for q in (1, -1)]; k.ball(GOLD, (x, y + 1.06 * s, z), .04 * s, 0)
    elif f in (4, 5, 6): tribes2.lamp(k, f, p, s * 1.1)
    elif f in (8, 9): x, y, z = p; k.cyl(ART[f]['w'], p, .13 * s, .1 * s, 8); k.cyl(ART[f]['w'], (x, y + .08 * s, z), .085 * s, .72 * s, 9, .85); k.cyl(ART[f]['w'], (x, y + .78 * s, z), .08 * s, .07 * s, 8, 1.6); k.cyl(BRONZE, (x, y + .85 * s, z), .07 * s, .1 * s, 9, 2.1); k.ball(EMBER, (x, y + .99 * s, z), .09 * s, 0, .1, m='g'); k.cone(GLOW, (x, y + .98 * s, z), .06 * s, .2 * s, 5, m='g')
    elif f == 10: east.toro(k, p, s * 1.15)
    else: perlen(k, p, .95 * s, .045 * s); x, y, z = p; rev(k, [(0, 0), (.08, .05), (.085, .13), (.04, .2)], GLOW, 7, m='g', p=(x, y + .95 * s, z)); k.cone(STRAW, (x, y + 1.13 * s, z), .14 * s, .1 * s, 8)
def spitze(k, p, s=1., f=0):
    """Vergoldeter Dachknauf mit Wimpel"""
    x, y, z = p; k.rod(GOLD, p, (x, y + .5 * s, z), .022 * s, 5, .6); k.ball(GOLD, (x, y + .14 * s, z), .07 * s, 0); k.ball(GOLD, (x, y + .3 * s, z), .045 * s, 0); k.add([(x, y + .5 * s, z), (x + .3 * s, y + .43 * s, z), (x, y + .34 * s, z)], [(0, 1, 2), (2, 1, 0)], T, 't', jit=0)
def gaube(k, p, f, ry=0, w=.42, s=1.):
    """Dachgaube mit leuchtendem Fenster"""
    A = ART[f]
    with k.at(p, ry, s):
        k.box(A['w'], (0, -.35, -.2), (w, .72, .55), b=0); fenster(k, (0, .07, .08), 0, w * .48, .2, tint(A['z'], 1.05), n=2); k.gablewall(A['w'], (0, .36, .05), w + .06, .2, .08); L = math.hypot(w / 2 + .07, .24); a = math.atan2(.24, w / 2 + .07)
        for q in (1, -1): k.add([(q * (w / 2 + .09), .32, .16), (0, .6, .16), (0, .6, -.5), (q * (w / 2 + .09), .32, -.5)], [(0, 1, 2, 3)[::1 if q > 0 else -1], (3, 2, 1, 0)[::1 if q > 0 else -1]], A['d'][0] if q > 0 else A['d'][1]); k.beam(A['z'], (q * (w / 2 + .1), .31, .17), (0, .61, .17), .05, .04, 0)
def tuerm(k, p, h, f, r=.3, d=.75, art=None):
    """Schlankes Ecktürmchen: rund mit Kegel, Kuppel oder eckig mit Zeltdach"""
    A = ART[f]; art = art or ('dome' if f in (1, 11, 12) else 'hip' if f in (8, 9, 10) else 'cone')
    with k.at(p):
        if art == 'hip': k.box(A['w'], (0, 0, 0), (r * 1.8, h, r * 1.8), b=0); gesims(k, (0, h - .08, 0), r * 1.8, r * 1.8, tint(A['z'], 1.) if f == 10 else 0xe9dcc0, .08); [fenster(k, (math.sin(a) * r * .9, h - .5, math.cos(a) * r * .9), a, r * .55, .26, n=2) for a in (0, PI / 2, -PI / 2)]; hip(k, (0, h, 0), r * 2.3, r * 2.3, d, *A['d'], 3)
        else:
            k.cyl(tint(A['w'], .9), (0, 0, 0), r * 1.12, .2, 10); k.cyl(A['w'], (0, .18, 0), r, h - .18, 10, .95); k.cyl(A['z'], (0, h - .62, 0), r * 1.02, .05, 10); k.cyl(A['z'], (0, h - .06, 0), r * 1.1, .1, 10); [k.box(GLOW, (math.sin(a) * r * .95, h - .48, math.cos(a) * r * .95), (r * .42, .28, .04), (0, a, 0), b=0, m='g') for a in (0, 1.2, -1.2, 2.4, -2.4)]
            if art == 'dome': dome(k, (0, h + .02, 0), r * 1.06, d * .62, *A['d'], 10, 3, GOLD)
            else: k.cone(A['d'][0], (0, h + .02, 0), r * 1.32, d, 10); k.cyl(T, (0, h + .03, 0), r * 1.3, .09, 10, .92, m='t'); spitze(k, (0, h + d - .08, 0), .7)
def kuppel(k, p, f, r=.34, s=1.):
    """Dachreiter: offene Laterne auf dem First"""
    A = ART[f]
    with k.at(p, 0, s):
        k.cyl(A['w'], (0, -.25, 0), r * 1.2, .4, 8); k.cyl(A['z'], (0, .14, 0), r * 1.3, .06, 8); k.cyl(GLOW, (0, .19, 0), r * .62, .3, 8, m='g'); [k.box(A['w'], (math.sin(a) * r * .92, .19, math.cos(a) * r * .92), (.07, .34, .07), (0, a, 0), b=0) for a in [i / 8 * TAU for i in range(8)]]; k.cyl(A['z'], (0, .52, 0), r * 1.25, .06, 8)
        if f in (1, 11, 12, 8): dome(k, (0, .57, 0), r * 1.05, r * .9, *A['d'], 10, 3, GOLD)
        else: k.cone(A['d'][0], (0, .57, 0), r * 1.35, r * 1.7, 8); spitze(k, (0, .57 + r * 1.55, 0), .62)
def bruest(k, a, b, c=0xe9dfc8, h=.3, y=0.):
    """Balustrade zwischen zwei Punkten (x, z)"""
    L = math.dist(a, b); n = max(2, round(L / .16)); g = lambda t: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t); ry = math.atan2(-(b[1] - a[1]), b[0] - a[0]); m = g(.5); k.box(c, (m[0], y, m[1]), (L, .07, .13), (0, ry, 0), b=0); k.box(c, (m[0], y + h - .06, m[1]), (L, .06, .13), (0, ry, 0), b=0)
    for i in range(n + 1): x, z = g(i / n); (k.box(tint(c, 1.04), (x, y, z), (.17, h + .08, .17), (0, ry, 0), b=0) if i in (0, n) else k.cyl(c, (x, y + .06, z), .035, h - .1, 5))
def wimpel(k, a, b, n=7, sag=.2):
    """Leine mit Wimpeln in Volksfarbe"""
    P = [tuple(a[j] + (b[j] - a[j]) * i / n - (sag * 4 * (i / n) * (1 - i / n) if j == 1 else 0) for j in range(3)) for i in range(n + 1)]; k.tube(ROPE, P, .011, 3); d = Vector(b) - Vector(a); d = Vector((d.x, 0, d.z)).normalized() * .085
    for i in range(n): m = [(P[i][j] + P[i + 1][j]) / 2 for j in range(3)]; k.add([(m[0] - d.x, m[1], m[2] - d.z), (m[0] + d.x, m[1], m[2] + d.z), (m[0], m[1] - .2, m[2])], [(0, 1, 2), (2, 1, 0)], T if i % 2 == 0 else (0xf4ead2), 't' if i % 2 == 0 else 'v', jit=0)
def esse(k, p, h, f, r=.16, rauch=True, n=9):
    """Schornstein in der Art des Volkes"""
    A = ART[f]; c = A['s']
    if f in (0, 2, 7, 8, 9, 10): schlot(k, p, h, r, c, n, rauch, 0xe9dfc8 if f in (8, 9) else 0xe6d8bc)
    elif f == 3:
        with k.at(p): stack(k, (0, 0, 0), r * 1.05, h, BLACK, 3, COPPER, rauch, n, True)
    else:                                                               # runder Lehm-, Kalk- oder Steinschlot mit Bändern und Muster
        with k.at(p):
            rev(k, [(r * 1.5, 0), (r * 1.35, h * .16), (r, h * .2), (r * .8, h * .9), (r * 1.1, h * .94), (r * 1.1, h), (r * .6, h), (r * .6, h * .95)], c, n, jit=.05); k.cyl(0x17120f, (0, h * .95, 0), r * .62, .01, n); B = {1: (TEAL, GOLD), 11: (0x7a2f5a, 0xe0b04e), 12: (0x2f7f9a, 0xd8483c), 4: (0xc4512e, 0xf4ead2), 5: (0x3fae86, 0xf4ead2), 6: (0x3fae86, 0xc04830), 13: (0x2f2a28, 0xf4ead2)}[f]
            k.cyl(T, (0, h * .62, 0), r * .9, h * .07, n, .98, m='t'); k.cyl(B[0], (0, h * .56, 0), r * .92, h * .045, n); k.cyl(B[0], (0, h * .7, 0), r * .88, h * .045, n)
            if f in (4, 13, 6, 5): m = n; [k.add([(math.sin(a - .3) * r * 1.0, h * .3, math.cos(a - .3) * r * 1.0), (math.sin(a + .3) * r * 1.0, h * .3, math.cos(a + .3) * r * 1.0), (math.sin(a) * r * .96, h * .42, math.cos(a) * r * .96)], [(0, 1, 2)], B[i % 2], jit=0) for i, a in enumerate([(i + .5) / m * TAU for i in range(m)])]
            rauch and k.mark('smoke', (0, h + .06, 0))
def rohr(k, P, r=.045, c=BRASS): k.tube(c, P, r, 6); [k.ball(c, p, r * 1.5, 0) for p in P[1:-1]]
def werkhaus(k, p, f, w=1.1, d=.9, h=.85, ry=0, glas=True):
    """Kleine Werkstatt in der Bauweise des Volkes, Dach aus Glas und Eisen"""
    A = ART[f]
    with k.at(p, ry):
        if f in (0, 7, 8, 9, 2): ziegelbau(k, (0, 0, 0), w, h, d, A['s'] if f != 2 else 0x7a5a3e, 10)
        elif f == 3: k.box(BLACK2, (0, 0, 0), (w, h, d), b=0); [k.box(COPPER, (0, y, 0), (w + .05, .06, d + .05), b=0) for y in (.06, h - .08)]; [k.box(COPPER, (sx * w / 2, 0, sz * d / 2), (.1, h, .1), b=0) for sx in (1, -1) for sz in (1, -1)]
        elif f in (1, 11, 12): k.box(A['w'], (0, 0, 0), (w, h, d), b=0); k.box(A['z'], (0, h - .13, 0), (w + .03, .07, d + .03), b=0); k.box(tint(A['w'], .85), (0, 0, 0), (w + .05, .14, d + .05), b=0)
        elif f == 10: k.box(0x8a8c92, (0, 0, 0), (w + .06, .24, d + .06), b=0); k.box(A['w'], (0, .22, 0), (w, h - .22, d), b=0); [k.box(A['z'], (x, .22, d / 2 + .005), (.05, h - .22, .03), b=0) for x in (-w / 2, -w / 6, w / 6, w / 2)]; k.box(A['z'], (0, h - .08, 0), (w + .06, .07, d + .06), b=0)
        elif f == 6: tribes_tier(k, w, d, h)
        elif f == 5: k.box(0x8f8a78, (0, 0, 0), (w + .08, .2, d + .08), b=0); [k.rod(mix(0xb98a56, 0xa5743e, k.R()), (-w / 2 + w * (i + .5) / 9, .18, q * d / 2), (-w / 2 + w * (i + .5) / 9, h, q * d / 2), w / 17, 5) for i in range(9) for q in (1, -1)]; [k.rod(mix(0xb98a56, 0xa5743e, k.R()), (q * w / 2, .18, -d / 2 + d * (i + .5) / 7), (q * w / 2, h, -d / 2 + d * (i + .5) / 7), d / 13, 5) for i in range(7) for q in (1, -1)]; k.box(A['z'], (0, h * .62, 0), (w + .16, .07, d + .16), b=0)
        else:                                                           # 4, 13: Lehmwände mit gemaltem Muster
            k.box(A['w'], (0, 0, 0), (w, h, d), b=.04); k.box(tint(A['w'], .75), (0, 0, 0), (w + .04, .12, d + .04), b=0); n = max(3, round(w / .26))
            for i in range(n): x = -w / 2 + w * (i + .5) / n; q = w / n * .42; k.add([(x - q, h * .55, d / 2 + .012), (x + q, h * .55, d / 2 + .012), (x, h * .85, d / 2 + .012)], [(0, 1, 2)], T if i % 2 else 0xf4ead2, 't' if i % 2 else 'v', jit=0); k.add([(x - q, h * .5, d / 2 + .012), (x, h * .22, d / 2 + .012), (x + q, h * .5, d / 2 + .012)], [(0, 1, 2)], 0x2f2a28 if i % 2 else A['z'], jit=0)
        if f not in (4, 13): fenster(k, (0, h * .3, d / 2 + (.0 if f != 5 else .06)), 0, min(.4, w * .36), h * .42, 0xe9e2d0 if f != 10 else 0x3a2c28)
        glas and glasdach(k, (0, h, 0), w + .16, d + .14, .34, max(3, round(w / .3)), 0, 0xe4e8ea if f not in (4, 5, 6, 13) else 0x9a7a4a)
def tribes_tier(k, w, d, h): import tribes; tribes.tier(k, (0, 0, 0), w, d, h, .96, 0xd9d2bc, 0xc0b89e, 3, .34); k.box(0x3fae86, (0, h - .16, 0), (w * .98 + .03, .07, d * .98 + .03), b=0)
def windrad(k, p, h=2.2, r=.5, c=0x8a5f38):
    """Windpumpe: Gitterturm mit vielblättrigem Rad"""
    with k.at(p):
        for sx in (1, -1):
            for sz in (1, -1): k.beam(c, (sx * .3, 0, sz * .3), (sx * .06, h, sz * .06), .05, .05, 0)
        [k.beam(c, (s * .3 * (1 - y), h * y, q * .3 * (1 - y)), (-s * .3 * (.72 - y), h * (y + .26), q * .3 * (.72 - y)), .03, .03, 0) for y in (.05, .34) for s in (1, -1) for q in (1, -1)]; k.box(c, (0, h - .05, 0), (.16, .16, .3), b=0); k.add([(0, h + .16, -.2), (0, h - .1, -.2), (0, h - .16, -.72), (0, h + .22, -.72)], [(0, 1, 2, 3), (3, 2, 1, 0)], T, 't', jit=0)
        with k.at((0, h + .03, .2)): [(k.add([(math.sin(a) * .1, math.cos(a) * .1, 0), (math.sin(a - .16) * r, math.cos(a - .16) * r, .03), (math.sin(a + .16) * r, math.cos(a + .16) * r, -.03)], [(0, 1, 2), (2, 1, 0)], T if i % 3 == 0 else 0xe9dfc8, 't' if i % 3 == 0 else 'v', jit=.02)) for i, a in enumerate([i / 12 * TAU for i in range(12)])]; k.tube(c, [(math.sin(a) * r * .72, math.cos(a) * r * .72, 0) for a in [i / 12 * TAU for i in range(13)]], .014, 4); k.ball(BRASS, (0, 0, .03), .07, 0)
def schwung(k, p, r=.4, ry=0):
    """Dampfmaschine: Kessel, Zylinder und Schwungrad"""
    with k.at(p, ry):
        k.box(STONE2, (0, 0, 0), (1.0, .12, .55), b=0); k.cyl(0x3f6a5a, (-.1, .34, .05), .2, .62, 10, 1, (0, 0, PI / 2)); [k.cyl(BRASS, (-.1 - x, .34, .05), .212, .04, 10, 1, (0, 0, PI / 2)) for x in (.06, .3, .54)]; k.cyl(IRO, (-.55, .5, .05), .05, .5, 7); k.cyl(BRASS, (-.3, .52, .05), .06, .1, 7, .6)
        k.tube(0xa5352a, [(.32, .12 + r + math.cos(a) * r, math.sin(a) * r) for a in [i / 14 * TAU for i in range(15)]], .04, 5); [k.rod(0xa5352a, (.32, .12 + r, 0), (.32, .12 + r + math.cos(a) * r, math.sin(a) * r), .02, 4) for a in [i / 6 * TAU for i in range(6)]]; k.rod(STL, (-.0, .34, -.18), (.32, .12 + r + .12, -.1), .024, 5); k.ball(BRASS, (.32, .12 + r, 0), .06, 0)
def mastdraht(k, a, b, h=1.7):
    """Telegrafenmasten mit Draht"""
    for x, y, z in (a, b): k.rod(WOOD, (x, y, z), (x, y + h, z), .035, 5, .8); k.box(WOOD, (x, y + h - .16, z), (.4, .04, .05), b=0); [k.cyl(0xd9f0ea, (x + q * .16, y + h - .12, z), .025, .06, 5) for q in (1, -1)]
    for q in (1, -1): P = [tuple((a[j] + (b[j] - a[j]) * i / 5) + (q * .16 if j == 0 else h - .07 - .5 * (i / 5) * (1 - i / 5) if j == 1 else 0) for j in range(3)) for i in range(6)]; k.tube(IRO, P, .009, 3)
# ---------- Haupthäuser ----------
def vorn(k, B, x, y, fn, dz=.0): z = B.z(x, y); fn((x, y, z + dz))
def auf(B, x, z, d=-.06): return (x, B.y(x, z) + d, z)
def lichter4(k, B, f, P, s=1.): [licht(k, f, (x, 0, z), s) for x, z in P]
def h4_0(k, B):                                                         # Aldermark: Gauben, Ecktürmchen, Erker mit Balkonen, Balustrade
    [gaube(k, (x, B.y(x, -.95) + .05, -.95), 0, 0, .5, 1.15) for x in (-2.45, -1.45, 1.45, 2.45)]; [tuerm(k, (s * 2.72, 0, -2.62), 4.15, 0, .34, 1.15) for s in (1, -1)]; balkon(k, (0, 1.95, B.z(0, 2.2)), 0, 1.1, .3); [balkon(k, (s * 2.05, 1.02, B.z(s * 2.05, 1.3)), 0, .95, .28) for s in (1, -1)]; [wandlampe(k, (s * .55, 1.5, B.z(s * .55, 1.5)), 0, 1.3) for s in (1, -1)]
    bruest(k, (-1.25, 2.78), (-.6, 2.78)); bruest(k, (.6, 2.78), (1.25, 2.78)); lichter4(k, B, 0, ((-.55, 2.7), (.55, 2.7), (-2.85, 2.8), (2.85, 2.8))); wimpel(k, (-1.2, 2.3, 1.0), (1.2, 2.3, 1.0), 10, .18); kuppel(k, auf(B, -1.6, -1.5), 0, .26); kuppel(k, auf(B, 1.6, -1.5), 0, .26)
def h5_0(k, B):
    uhr(k, (0, 3.35, B.z(0, 3.3) + .03), .36); esse(k, (2.75, 0, -1.25), 5.2, 0, .24); esse(k, (2.75, 0, -.55), 4.4, 0, .2, False); tank(k, (-2.35, B.y(-2.35, -1.5) - .25, -1.5), .75, .42); glasdach(k, (.95, B.y(.95, -2.1) + .1, -2.2), 1.5, .9, .4, 5); rohr(k, [(2.55, .8, -.2), (2.55, 1.5, -.2), (2.3, 1.7, -.2), (2.3, 2.3, -.4)], .06); werkhaus(k, (-2.55, 0, -.15), 0, .9, .85, 1.35, -PI / 2); mastdraht(k, (-1.0, 0, 2.85), (1.0, 0, 2.85), 1.5)
def h4_1(k, B):                                                         # Sonnharen: Kachelbänder, Kuppeltürmchen, Laternenreihe
    [tuerm(k, (s * 1.45, B.y(s * 1.45, -2.2) - .1, -2.2), 1.5, 1, .3, 1.) for s in (1, -1)]; [balkon(k, (s * 1.15, 1.35, B.z(s * 1.15, 1.5)), 0, .8, .26, 0xf6ecd2, True, GOLD) for s in (1, -1)]; lichter4(k, B, 1, ((-.75, 2.75), (.75, 2.75), (-1.6, 2.85), (1.6, 2.85))); [kuppel(k, auf(B, s * 1.55, .35), 1, .26) for s in (1, -1)]; wimpel(k, (-2.2, 2.6, 2.3), (0, 3.1, .9), 9); wimpel(k, (2.2, 2.6, 2.3), (0, 3.1, .9), 9); bruest(k, (-2.0, 2.92), (-.95, 2.92), 0xf6ecd2); bruest(k, (.95, 2.92), (2.0, 2.92), 0xf6ecd2)
def h5_1(k, B):
    esse(k, (2.78, 0, -.9), 5.0, 1, .23); esse(k, (-2.78, 0, -.9), 4.3, 1, .2, False); uhr(k, (0, 2.35, B.z(0, 2.35) + .03), .34); glasdach(k, (-1.9, B.y(-1.9, -.6) + .02, -.6), 1.7, .95, .42, 5, PI / 2); glasdach(k, (1.9, B.y(1.9, -.6) + .02, -.6), 1.7, .95, .42, 5, PI / 2); tank(k, (0, B.y(0, -2.6) - .05, -2.6), .55, .4, 0xd8a860, TEAL); rohr(k, [(2.55, .5, .1), (2.55, 1.4, .1), (2.3, 1.4, .1)], .06); mastdraht(k, (-2.7, 0, 2.75), (2.7, 0, 2.75), 1.6)
def h4_2(k, B):                                                         # Frostgard: geschnitzte Galerie, Dachreiter, Laternen aus Walholz
    kuppel(k, auf(B, 0, -1.6), 2, .42, 1.2); [gaube(k, (s * 1.35, B.y(s * 1.35, .55) + .12, .55), 2, 0, .55, 1.2) for s in (1, -1)]; [tuerm(k, (s * 2.6, 0, -2.55), 3.3, 2, .36, 1.3) for s in (1, -1)]; lichter4(k, B, 2, ((-.95, 2.75), (.95, 2.75), (-2.75, 2.7), (2.75, 2.7)), 1.15); bruest(k, (-2.5, 2.35), (-1.1, 2.35), 0x9a7448, .36); bruest(k, (1.1, 2.35), (2.5, 2.35), 0x9a7448, .36); wimpel(k, (-2.5, 1.9, 2.2), (0, 2.6, 1.6), 9); wimpel(k, (2.5, 1.9, 2.2), (0, 2.6, 1.6), 9)
def h5_2(k, B):
    esse(k, (2.72, 0, -.9), 5.0, 2, .25); esse(k, (-2.72, 0, -.9), 4.2, 2, .21, False); uhr(k, (0, 2.95, B.z(0, 2.95) + .05), .34); werkhaus(k, (2.5, 0, .75), 2, 1.1, .85, 1.1, PI / 2); werkhaus(k, (-2.5, 0, .75), 2, 1.1, .85, 1.1, -PI / 2); tank(k, (-1.6, B.y(-1.6, -2.2) - .2, -2.2), .8, .42); rohr(k, [(2.4, 1.1, -.35), (2.4, 1.9, -.35), (2.1, 2.3, -.5)], .06)
def h4_3(k, B):                                                         # Glutmoor: Kupferhauben, Glutlaternen, Geländer
    [tuerm(k, (s * 2.55, 0, -2.55), 2.6, 3, .38, 1.2) for s in (1, -1)]; [kuppel(k, auf(B, s * 2.35, 1.2, -.2), 3, .3, 1.2) for s in (1, -1)]; lichter4(k, B, 3, ((-.85, 2.8), (.85, 2.8), (-2.85, 2.6), (2.85, 2.6)), 1.1); balkon(k, (0, 1.75, B.z(0, 1.6)), 0, 1.1, .3, COPPER2, True, BLACK); bruest(k, (-2.2, 2.85), (-1.0, 2.85), COPPER2); bruest(k, (1.0, 2.85), (2.2, 2.85), COPPER2); wimpel(k, (-2.3, 2.2, 1.6), (2.3, 2.2, 1.6), 13, .3)
def h5_3(k, B):
    zahnrad(k, (0, 2.35, B.z(0, 2.35) + .05), .5, c=COPPER2); esse(k, (0, 0, -2.75), 5.4, 3, .3); [glasdach(k, (s * 1.7, B.y(s * 1.7, -.4) + .03, -.4), 1.5, .9, .42, 5, PI / 2, COPPER2, 0xffd9a0) for s in (1, -1)]; schwung(k, (2.45, 0, .35), .5, -PI / 2); tank(k, (-2.5, 0, .3), 1.35, .4, COPPER, BLACK2); rohr(k, [(1.3, 1.0, 1.2), (1.3, 2.0, 1.2), (1.0, 2.5, .6)], .08, COPPER2); rohr(k, [(-1.3, 1.0, 1.2), (-1.3, 2.0, 1.2), (-1.0, 2.5, .6)], .08, COPPER2); uhr(k, (0, 1.45, B.z(0, 1.4) + .04), .28, 0, COPPER2)
def h4_4(k, B):                                                         # Weitgras: großer Ratsplatz mit geschnitzten Pfosten, Versammlungslauben, gewebte Bahnen
    tribes_ring(k, 2.45, (.75, 1.35, -.75, -1.35), 1.7); lichter4(k, B, 4, ((-.75, 2.8), (.75, 2.8)), 1.1); [laube4(k, (s * 2.2, 0, 1.55), s) for s in (1, -1)]; [tribes2.fanp(k, (s * 1.35, 0, 2.6), 2.1, .42) for s in (1, -1)]
def tribes_ring(k, R, A, h):
    P = []
    for a in sorted(A): x, z = math.sin(a) * R, math.cos(a) * R; perlen(k, (x, 0, z), h, .08); k.ball(0xf4ead2, (x, h + .06, z), .09, 0); [k.add([(x, h + .05, z), (x + math.cos(q) * .05 - .02, h + .42, z + math.sin(q) * .05), (x + math.cos(q) * .16, h + .34, z + math.sin(q) * .16)], [(0, 1, 2), (2, 1, 0)], T if i % 2 else 0xf4ead2, 't' if i % 2 else 'v', jit=0) for i, q in enumerate((.2, 1.6, 3.0, 4.4))]; P.append((x, h - .12, z))
    [wimpel(k, a, b, 8, .18) for a, b in zip(P, P[1:]) if math.dist(a, b) < 2.4]
def laube4(k, p, s=1):
    """Offene Laube mit Grasdach, Webrahmen und Vorräten"""
    with k.at(p, -s * .5): [k.rod(BARK, (x, 0, z), (x, .95, z), .05, 5) for x in (-.5, .5) for z in (-.4, .4)]; broof(k, 'thatch', (0, .92, 0), 1.1, .95, .5, 1.5, .12); k.add([(-.42, .9, .5), (.42, .9, .5), (.42, .45, .52), (0, .3, .53), (-.42, .45, .52)], [(0, 4, 3, 2, 1), (1, 2, 3, 4, 0)], T, 't', jit=0); k.box(0xf4ead2, (0, .62, .535), (.5, .07, .01), b=0); [k.box(0xc4512e, (x, .6, .54), (.07, .11, .01), (0, 0, PI / 4), b=0) for x in (-.18, 0, .18)]; tribes_pots(k, (.1, 0, 0))
def tribes_pots(k, p): import tribes; tribes.pots(k, p, 3, 1.1, .2)
def h5_4(k, B):
    windrad(k, (2.45, 0, -1.7), 3.6, .85); werkhaus(k, (-2.3, 0, -1.85), 4, 1.35, 1.05, 1.1, .5); esse(k, (-1.55, 0, -2.6), 3.6, 4, .2); tank(k, (1.75, 0, -2.6), 1.5, .4, 0xa87a48, 0xb89a4e); schwung(k, (-2.55, 0, .1), .38, PI / 2); mastdraht(k, (-2.6, 0, 2.6), (2.6, 0, 2.6), 1.7)
def h4_5(k, B):                                                         # Grünstrom: erhöhte Stege, Blütenlaternen, Pfahltürme mit Blattdach
    for s in (1, -1):
        with k.at((s * 2.45, 0, -2.2)): [k.rod(0x7c5230, (x, 0, z), (x * .85, 2.6, z * .85), .06, 5) for x in (-.38, .38) for z in (-.38, .38)]; k.box(0xb98a56, (0, 1.75, 0), (.95, .08, .95), b=0); [k.rod(0x7c5230, a, b, .03, 4) for a, b in (((-.42, 2.1, .42), (.42, 2.1, .42)), ((-.42, 2.1, -.42), (-.42, 2.1, .42)), ((.42, 2.1, -.42), (.42, 2.1, .42)))]; conic(k, 0x9a8a3e, 0x85763a, (0, 2.55, 0), .82, .85, 9, 3, .09, fine=1.1); k.add([(-.3, 2.08, .47), (.3, 2.08, .47), (.3, 1.6, .5), (0, 1.42, .51), (-.3, 1.6, .5)], [(0, 4, 3, 2, 1), (1, 2, 3, 4, 0)], T, 't', jit=0); k.box(JADE_, (0, 1.75, .515), (.14, .14, .01), (0, 0, PI / 4), b=0)
    lichter4(k, B, 5, ((-.85, 2.75), (.85, 2.75), (-2.8, .4), (2.8, .4)), 1.35); import tribes; tribes.garland(k, (-.85, 1.1, 2.75), (.85, 1.1, 2.75), .22, 11); tribes.garland(k, (-2.4, 1.9, -1.75), (-.8, 2.6, 1.2), .3, 13); tribes.garland(k, (2.4, 1.9, -1.75), (.8, 2.6, 1.2), .3, 13); steg5(k, (-2.0, 0, 1.5)); steg5(k, (2.0, 0, 1.5))
JADE_ = 0x3fae86
def steg5(k, p):
    with k.at(p): [k.box(mix(0xb98a56, 0xa5743e, k.R()), (-.45 + i * .15, .28, 0), (.135, .05, .8), b=0) for i in range(7)]; [k.rod(0x7c5230, (x, 0, z), (x, .5, z), .04, 5) for x in (-.48, .48) for z in (-.38, .38)]; k.rod(0x7c5230, (-.48, .48, .38), (.48, .48, .38), .025, 4)
def h5_5(k, B):
    import tribes; werkhaus(k, (2.2, 0, -.6), 5, 1.15, .95, 1.15, PI / 2); esse(k, (2.6, 0, -1.4), 4.0, 5, .2); schwung(k, (-2.45, 0, -.5), .42, PI / 2); tank(k, (-1.55, 0, -2.7), 1.6, .4, 0xb98a56, 0x9a8a3e); tribes.boat(k, (2.1, .12, 2.3), .72, .3, .24, .25); k.cyl(IRO, (2.08, .2, 2.3), .07, .55, 7); k.cyl(T, (2.08, .52, 2.3), .075, .1, 7, m='t'); mastdraht(k, (-2.7, 0, 2.5), (.2, 0, 2.85), 1.5)
def h4_6(k, B):                                                         # Jadehöh: bemalte Friese, Ecktempelchen, Jadescheiben und Feuerschalen
    import tribes
    for s in (1, -1):
        with k.at((s * 2.45, 0, -2.45)): tribes.tier(k, (0, 0, 0), 1.05, 2.6, 1.05, .93, 0xe2dcc6, 0xc9c1a8, 5, .4); tribes.frieze(k, [(-.5, 2.05, .51), (.5, 2.05, .51), (.49, 2.38, .505), (-.49, 2.38, .505)], 4); tribes.grasshouse(k, (0, 2.6, 0), .72, .66, .5, .55, 0, .14, 3, True, 1, .2)
    [tribes.jdisc(k, (s * 1.35, 1.0, B.z(s * 1.35, 1.0) + .04), .3) for s in (1, -1)]; lichter4(k, B, 6, ((-.8, 2.8), (.8, 2.8), (-1.75, 2.8), (1.75, 2.8)), 1.1); [tribes.fanpole(k, (s * 2.75, 0, 2.2), 2.2, .46) for s in (1, -1)]; [tribes.terrbed(k, (s * 2.35, 0, 1.35), .8, .5) for s in (1, -1)]
def h5_6(k, B):
    import tribes; werkhaus(k, (2.35, 0, -1.0), 6, 1.2, 1.0, 1.4, PI / 2); werkhaus(k, (-2.35, 0, -1.0), 6, 1.2, 1.0, 1.4, -PI / 2); esse(k, (2.78, 0, -1.65), 4.6, 6, .22); esse(k, (-2.78, 0, -1.65), 4.0, 6, .19, False); uhr(k, (0, 4.55, B.z(0, 4.5) + .05), .3, 0, 0x3fae86); tank(k, (0, B.y(0, -2.7) - .02, -2.7), .6, .4, 0xc9ab66, 0x3fae86); schwung(k, (-2.35, 0, .3), .42, PI / 2); rohr(k, [(2.35, 1.4, -.2), (2.35, 1.9, -.2), (1.9, 2.1, -.5)], .06)
def h4_7(k, B):                                                         # Sturmküste: Gauben, Balkon, Signalmast, Laternen am Kai
    [gaube(k, (x, B.y(x, -.75) + .05, -.75), 7, 0, .46, 1.1) for x in (-.55, 1.9)]; kuppel(k, auf(B, .65, -1.55), 7, .32, 1.1); tuerm(k, (2.62, 0, -2.55), 4.0, 7, .36, 1.1); balkon(k, (.65, 1.95, B.z(.65, 2.1)), 0, 1.0, .28, 0xe9e6dc); lichter4(k, B, 7, ((-.75, 2.8), (.75, 2.8), (-2.85, 1.7), (2.85, 1.7)), 1.1); wimpel(k, (-2.0, 3.2, -1.2), (2.6, 3.6, -2.5), 14, .35); wimpel(k, (-2.3, 1.9, 2.3), (2.3, 1.9, 2.3), 13, .3)
def h5_7(k, B):
    esse(k, (2.72, 0, -1.3), 5.2, 7, .25); esse(k, (2.72, 0, -.55), 4.3, 7, .21, False); uhr(k, (.65, 3.25, B.z(.65, 3.2) + .05), .3); glasdach(k, (1.25, B.y(1.25, -2.0) + .08, -2.05), 1.6, .85, .4, 5); tank(k, (-.35, B.y(-.35, -2.4) - .1, -2.4), .7, .4); werkhaus(k, (-2.45, 0, .7), 7, 1.0, .85, 1.25, -PI / 2); rohr(k, [(2.5, 1.0, .1), (2.5, 1.8, .1), (2.2, 2.2, -.1)], .06); mastdraht(k, (-1.5, 0, 2.85), (1.5, 0, 2.85), 1.5)
def h4_8(k, B):                                                         # Römer: Nebentempel, Standbilder, Feuerschalen, vergoldete Firstfiguren
    [tuerm(k, (s * 2.4, 0, -2.5), 3.1, 8, .36, .5) for s in (1, -1)]; [statue(k, (s * 2.45, B.y(s * 2.45, .3) - .05, .3), 1.0, gold=True) for s in (1, -1)]; lichter4(k, B, 8, ((-1.0, 2.85), (1.0, 2.85), (-2.8, 2.85), (2.8, 2.85)), 1.1); [balkon(k, (s * 2.25, .95, B.z(s * 2.25, 1.0)), 0, .8, .22, 0xf4eedd, True, BRONZE) for s in (1, -1)]; bruest(k, (-2.6, 2.9), (-1.2, 2.9), 0xf4eedd); bruest(k, (1.2, 2.9), (2.6, 2.9), 0xf4eedd); [spitze(k, auf(B, x, z), .9) for x, z in ((-2.4, 1.2), (2.4, 1.2))]; wimpel(k, (-2.1, 2.1, 1.6), (2.1, 2.1, 1.6), 13, .25)
def h5_8(k, B):
    esse(k, (2.8, 0, -1.4), 4.9, 8, .24); esse(k, (-2.8, 0, -1.4), 4.2, 8, .2, False); uhr(k, (0, 1.95, B.z(0, 1.95) + .05), .27, 0, BRONZE); [glasdach(k, (s * 2.3, B.y(s * 2.3, -.7) + .05, -.7), 1.5, .85, .4, 5, PI / 2) for s in (1, -1)]; aqu8(k, -2.75, .2, 2.5, 1.5); tank(k, (0, B.y(0, -2.6) - .05, -2.6), .7, .4, 0xc9a24f, 0xc0633a); rohr(k, [(2.72, .6, -.8), (2.72, 1.8, -.8), (2.5, 2.2, -.8)], .06, BRONZE)
def aqu8(k, x, z0, z1, h, c=0xe2d4b0):
    """Wasserleitung auf Bögen mit offenem Gerinne"""
    n = max(2, round((z1 - z0) / .75)); d = (z1 - z0) / n
    for i in range(n + 1): k.box(c, (x, 0, z0 + i * d), (.26, h, .18), b=0)
    for i in range(n): [k.box(tint(c, .95), (x, h - .24 + math.sin(a) * .12, z0 + (i + .5) * d - math.cos(a) * (d / 2 - .12)), (.24, .14, .14), (-a + PI / 2, 0, 0), b=0) for a in (.5, 1.2, PI - 1.2, PI - .5)]
    k.box(c, (x, h, (z0 + z1) / 2), (.34, .14, z1 - z0 + .2), b=0); k.box(0x4f9fbf, (x, h + .13, (z0 + z1) / 2), (.17, .02, z1 - z0 + .2), b=0)
def h4_9(k, B):                                                         # Spartaner: Säulengang, bronzene Schilde und Standbilder
    [tuerm(k, (s * 1.45, B.y(s * 1.45, -2.45) - .2, -2.45), 1.7, 9, .34, .45) for s in (1, -1)]; [statue(k, (s * 1.35, 0, 2.75), 1.05, gold=True) for s in (1, -1)]; lichter4(k, B, 9, ((-2.8, 2.8), (2.8, 2.8)), 1.1)
    for s in (1, -1): [column(k, (s * 2.75, 0, z), 1.3, .075, 0xefe4c8) for z in (-.15, .45, 1.05)]; k.box(0xe2d4b0, (s * 2.75, 1.3, .45), (.28, .12, 1.5), b=0); k.box(T, (s * 2.9, 1.33, .45), (.01, .06, 1.45), b=0, m='t'); hip(k, (s * 2.75, 1.42, .45), .42, 1.62, .2, 0xb8583a, 0xc96c48, 2); buckler(k, (s * 2.35, 1.35, B.z(s * 2.35, 1.35) + .04), .3, T, BRONZE)
    kuppel(k, auf(B, 0, -1.2), 8, .24); wimpel(k, (-2.2, 2.6, .6), (2.2, 2.6, .6), 13, .25)
def h5_9(k, B):
    esse(k, (2.75, 0, -1.2), 4.9, 9, .24); esse(k, (-2.75, 0, -1.2), 4.2, 9, .2, False); uhr(k, (0, 2.95, B.z(0, 2.9) + .05), .27, 0, BRONZE); werkhaus(k, (2.4, 0, 1.75), 9, 1.0, .85, .95, PI / 2); schwung(k, (-2.35, 0, 1.75), .42, PI / 2); glasdach(k, (0, B.y(0, -2.2) + .05, -2.2), 1.7, .85, .4, 6); tank(k, (-1.9, B.y(-1.9, -1.9) - .05, -1.9), .8, .38, 0xb5844a, 0xb8583a)
def h4_10(k, B):                                                        # Samurai: weiße Eckspeicher mit Schwingdächern, Steinlaternen, Bogenbrücke
    for s in (1, -1):
        with k.at((s * 2.35, 0, -2.3)): k.box(0x8a8c92, (0, 0, 0), (1.15, 1.2, 1.15), b=.02); k.box(0xf4f0e6, (0, 1.15, 0), (.95, 1.25, .95), b=0); [k.box(0x3a2c28, (x, 1.15, .48), (.05, 1.25, .02), b=0) for x in (-.46, 0, .46)]; [k.box(GLOW, (x, 1.65, .485), (.26, .3, .02), b=0, m='g') for x in (-.23, .23)]; [k.box(0x3a2c28, (x + q, 1.65, .5), (.018, .3, .02), b=0) for x in (-.23, .23) for q in (-.06, .06)]; dach10(k, (0, 2.0, 0), 1.0, 1.0, .0, .26); dach10(k, (0, 2.4, 0), 1.0, 1.0, .75, .3)
    lichter4(k, B, 10, ((-.75, 2.75), (.75, 2.75), (-1.75, 2.45), (1.75, 2.45)), 1.15); [east.licht(k, (s * .62, 2.0, B.z(s * .62, 2.0) + .12), 1.4) for s in (1, -1)]
def dach10(k, p, w, d, h, over):
    """Geschwungenes Dach: h 0 = umlaufendes Vordach"""
    with k.at(p):
        W, D = w / 2 + over, d / 2 + over; a, b = (w * .5, d * .5) if h == 0 else (w * .1, .02); H = h or .26; n = 4; R = [(W, D, 0.), (W * .62 + a * .38, D * .62 + b * .38, H * .25), (a, b, H)]
        for (x0, z0, y0), (x1, z1, y1) in zip(R, R[1:]):
            up = .1 if y0 == 0 else 0
            for q in range(4):
                A, B_, C, D_ = [((-x0, y0 + up, z0), (0, y0, z0), (0, y1, z1), (-x1, y1, z1)), ((x0, y0 + up, z0), (x0, y0, 0), (x1, y1, 0), (x1, y1, z1)), ((x0, y0 + up, -z0), (0, y0, -z0), (0, y1, -z1), (x1, y1, -z1)), ((-x0, y0 + up, -z0), (-x0, y0, 0), (-x1, y1, 0), (-x1, y1, -z1))][q]
                E_, F_ = [((x0, y0 + up, z0), (x1, y1, z1)), ((x0, y0 + up, -z0), (x1, y1, -z1)), ((-x0, y0 + up, -z0), (-x1, y1, -z1)), ((-x0, y0 + up, z0), (-x1, y1, z1))][q]; nrm = [(0, 1, .5), (.5, 1, 0), (0, 1, -.5), (-.5, 1, 0)][q]; fq(k, [A, B_, C, D_], nrm, 0x4c5666); fq(k, [B_, E_, F_, C], nrm, 0x5f6c7e)
        [k.rod(0x3a424e, (sx * W, .1, sz * D), (sx * a, H + .02, sz * b), .03, 4) for sx in (1, -1) for sz in (1, -1)]; h and (k.rod(0x3a424e, (-a - .08, H + .03, 0), (a + .08, H + .03, 0), .05, 5), [k.ball(GOLD, (s * (a + .08), H + .07, 0), .05, 0) for s in (1, -1)])
def h5_10(k, B):
    esse(k, (2.72, 0, -.95), 5.0, 10, .23); esse(k, (-2.72, 0, -.95), 4.2, 10, .19, False); werkhaus(k, (2.35, 0, .35), 10, 1.15, .9, 1.15, PI / 2); werkhaus(k, (-2.35, 0, .35), 10, 1.15, .9, 1.15, -PI / 2); uhr(k, (0, 2.75, B.z(0, 2.7) + .08), .3, 0, 0x3a2c28); tank(k, (0, B.y(0, -2.6) - .05, -2.6), .7, .4, 0x8a5f38, 0x4c5666); mastdraht(k, (-2.7, 0, 2.5), (2.7, 0, 2.5), 1.6)
def h4_11(k, B):                                                        # Karthager: Kuppelpavillons, Purpurtücher, Handelslaternen
    [tuerm(k, (s * 1.35, B.y(s * 1.35, -2.4) - .15, -2.4), 1.5, 11, .34, 1.) for s in (1, -1)]; [kuppel(k, auf(B, s * 2.4, -.9), 11, .3) for s in (1, -1)]; [balkon(k, (s * 2.3, 1.7, B.z(s * 2.3, 1.75)), 0, .85, .26, 0xf0dcae, True, BRONZE) for s in (1, -1)]; lichter4(k, B, 11, ((-.75, 2.8), (.75, 2.8), (-1.55, 1.2), (1.55, 1.2)), 1.05); wimpel(k, (-2.3, 3.0, 1.2), (0, 3.6, -.6), 9); wimpel(k, (2.3, 3.0, 1.2), (0, 3.6, -.6), 9)
def h5_11(k, B):
    esse(k, (2.72, 0, -1.7), 5.0, 11, .23); esse(k, (-2.72, 0, -1.7), 4.2, 11, .2, False); uhr(k, (0, 3.45, B.z(0, 3.4) + .05), .28, 0, BRONZE); glasdach(k, (0, B.y(0, -2.45) + .02, -2.45), 1.6, .8, .4, 5); [glasdach(k, (s * 1.95, B.y(s * 1.95, .0) + .03, .0), 1.1, .7, .34, 4, PI / 2) for s in (1, -1)]; tank(k, (-1.9, B.y(-1.9, -1.6) - .05, -1.6), .6, .36, 0xb5844a, 0x7a2f5a); rohr(k, [(2.6, .8, -1.0), (2.6, 2.2, -1.0), (2.2, 2.4, -1.0)], .06, BRONZE); mastdraht(k, (-1.1, 0, 2.9), (1.1, 0, 2.9), 1.5)
def h4_12(k, B):                                                        # Osmanen: Nebenkuppeln, Kachelband, Laternen im Hof
    [tuerm(k, (s * 2.55, 0, 1.15), 2.7, 12, .32, 1.) for s in (1, -1)]; [kuppel(k, auf(B, s * 1.15, -2.55), 12, .3) for s in (1, -1)]; lichter4(k, B, 12, ((-.95, 1.75), (.95, 1.75), (-1.9, 1.9), (1.9, 1.9)), 1.1); wimpel(k, (-2.5, 2.4, 1.2), (2.5, 2.4, 1.2), 14, .35); k.cyl(0xf4f2ea, (0, 0, 1.95), .4, .18, 8); k.cyl(0x4f9fbf, (0, .17, 1.95), .33, .02, 8); [k.cyl(0xf4f2ea, (math.sin(a) * .34, .1, 1.95 + math.cos(a) * .34), .03, .5, 5) for a in [i / 6 * TAU for i in range(6)]]; dome(k, (0, .6, 1.95), .42, .3, 0x7f9cb4, 0x94b0c6, 8, 3)
def h5_12(k, B):
    esse(k, (2.75, 0, -1.9), 5.2, 12, .24); esse(k, (-2.75, 0, -1.1), 4.2, 12, .2, False); uhr(k, (0, 1.95, B.z(0, 1.95) + .05), .3); werkhaus(k, (2.45, 0, .2), 12, 1.1, .85, 1.3, PI / 2); werkhaus(k, (-2.45, 0, .2), 12, 1.1, .85, 1.3, -PI / 2); tank(k, (0, B.y(0, -2.75) - .05, -2.75), .6, .38, 0xd9c9a4, 0x7f9cb4); rohr(k, [(2.55, 1.3, -.6), (2.55, 1.9, -.6), (2.1, 2.2, -.6)], .06); mastdraht(k, (-2.8, 0, 2.2), (2.8, 0, 2.2), 1.6)
def h4_13(k, B):                                                        # Zulu: größerer Hof, gemusterte Torpfeiler, Perlenpfosten, Versammlungslauben
    for s in (1, -1):
        with k.at((s * .85, 0, 2.6)): k.box(0xd9a06a, (0, 0, 0), (.42, 1.25, .42), b=.03); k.box(0xf4ead2, (0, 1.22, 0), (.48, .1, .48), b=0); [k.add([(-.16, .18 + i * .34, .215), (.16, .18 + i * .34, .215), (0, .48 + i * .34, .215)], [(0, 1, 2)], (T, 0x2f2a28, 0xf4ead2)[i], 't' if i == 0 else 'v', jit=0) for i in range(3)]; rev(k, [(.1, 1.32), (.2, 1.4), (.17, 1.47)], 0x8a5a34, 8); k.ball(EMBER, (0, 1.5, 0), .13, 0, .1, m='g'); k.cone(GLOW, (0, 1.5, 0), .09, .3, 5, m='g')
    tribes_ring(k, 2.5, (.75, 1.3, -.75, -1.3), 1.6)
    for s in (1, -1):
        with k.at((s * 2.35, 0, -2.2)): k.cyl(0xc98a5a, (0, 0, 0), .62, .62, 12); [k.add([(math.sin(a - .18) * .63, .14, math.cos(a - .18) * .63), (math.sin(a + .18) * .63, .14, math.cos(a + .18) * .63), (math.sin(a) * .63, .5, math.cos(a) * .63)], [(0, 1, 2)], T if i % 2 else 0xf4ead2, 't' if i % 2 else 'v', jit=0) for i, a in enumerate([i / 12 * TAU for i in range(12)])]; conic(k, STRAW, STRAW2, (0, .6, 0), .9, .85, 10, 4, .09, fine=1.1); perlen(k, (0, 1.35, 0), .5, .035, 3)
def h5_13(k, B):
    werkhaus(k, (2.25, 0, -.85), 13, 1.2, 1.0, 1.05, PI / 2 + .2); werkhaus(k, (-2.25, 0, -.85), 13, 1.2, 1.0, 1.05, -PI / 2 - .2); esse(k, (2.55, 0, -1.65), 3.9, 13, .22); esse(k, (-2.55, 0, -1.65), 3.3, 13, .18, False); tank(k, (0, 0, -2.75), 1.6, .4, 0xa87a48, 0xc9a24f); schwung(k, (2.3, 0, 1.1), .42, -PI / 2); mastdraht(k, (-2.6, 0, 2.3), (2.6, 0, 2.3), 1.7)
# ---------- Kleinere Bauten: aus den abgetasteten Maßen, je Volk in eigener Art ----------
def frei(B, x, z, r=.14): return all(B.y0(x + a, z + b) < .14 for a, b in ((0, 0), (r, 0), (-r, 0), (0, r), (0, -r)))
def ecken(B, n, z1=None):
    """Freie Stellen für Laternen, vorn zuerst"""
    w = B.w - .22; P = [(s * x, z) for z in (w, w * .82, w * .5, 0, -w * .5) for x in (w, w * .8, w * .55) for s in (1, -1)]; O = []
    for p in P:
        if frei(B, *p) and all(math.dist(p, q) > w * .9 for q in O): O.append(p)
        if len(O) == n: break
    return O
ORG = (4, 5, 13)                                                        # runde Bauten aus Gras, Holz und Lehm: keine Balkone und Gauben
def k4(k, B, f, art):
    """Kaiserzeit: Laternen, Dachreiter, Balkon oder Pfosten, Wimpel"""
    w = B.w; [licht(k, f, (x, 0, z), .85 if art == 'haus' else 1.) for x, z in ecken(B, 1 if art in ('haus', 'turm', 'arms') else 2)]; x, y, z = B.peak()
    if art == 'haus':
        spitze(k, (x, y - .04, z), .8); g = next((h for h in (.95, .8, 1.15) if B.wand(0, h, h + .35)), None)
        if f in ORG: [perlen(k, (s * w * .42, 0, w * .8), .95, .045) for s in (1, -1) if frei(B, s * w * .42, w * .8)]; wimpel(k, (-w * .42, .92, w * .8), (w * .42, .92, w * .8), 6, .12)
        elif g: balkon(k, (0, g, B.z(0, g + .1)), 0, .7, .22, tint(ART[f]['w'], 1.02), True, ART[f]['m'] if f != 3 else COPPER2)
        else: wimpel(k, (-w * .55, 1.05, B.z(-w * .55, 1.0) + .08), (w * .55, 1.05, B.z(w * .55, 1.0) + .08), 6, .12)
    elif art == 'turm': spitze(k, (x, y - .05, z), 1.1); [vorn(k, B, 0, h, lambda p: hang(k, (p[0], p[1], p[2] + .06), .46, .62, emblem=GOLD)) for h in (B.top * .62,)]; [wandlampe(k, (s * .34, B.top * .42, B.z(s * .34, B.top * .42)), 0, 1.2) for s in (1, -1)]
    else:
        kuppel(k, (x, y - .05, z), f, .3 if art != 'arms' else .22, 1.05)
        if art == 'barracks': a = [(s * w * .86, 1.75, w * .1) for s in (1, -1)]; [(k.rod(ART[f]['m'], (q[0], 0, q[2]), (q[0], 1.85, q[2]), .035, 5), k.ball(GOLD, (q[0], 1.9, q[2]), .06, 0)) for q in a]; wimpel(k, a[0], a[1], 13, .25)
        if art == 'market': a = [(s * w * .86, 1.9, zz) for zz in (w * .84, -w * .1) for s in (1, -1)]; [(k.rod(ART[f]['m'], (q[0], 0, q[2]), (q[0], 2.0, q[2]), .035, 5), k.ball(GOLD, (q[0], 2.04, q[2]), .06, 0)) for q in a]; wimpel(k, a[0], a[3], 15, .4); wimpel(k, a[1], a[2], 15, .4)
        if f not in ORG: [gaube(k, (xx, B.y(xx, zz) + .02, zz), f, 0, .4) for xx, zz in ((-w * .5, -w * .35), (w * .5, -w * .35)) if B.y(xx, zz) > 1.1 and abs(B.y(xx, zz) - B.y(xx, zz + .2)) > .06]
def k5(k, B, f, art):
    """Dampfzeit: Schornstein, Wassertank, Uhr, Glas, Rohre"""
    w = B.w; s = 1 if f % 2 else -1; h = B.top * .92 + (.55 if art != 'turm' else .0); q = w - .3; x, y, z = B.peak()
    if art == 'haus': esse(k, (s * (q + .02), 0, -q * .55), min(h, 3.3), f, .12, False, 8); lampe(k, (-s * q, 0, w * .84), .95, IRO, .9) if frei(B, -s * q, w * .84) else None; rohr(k, [(s * (q - .05), .35, -q * .2), (s * (q - .05), .95, -q * .2), (s * (q - .3), 1.15, -q * .2)], .035); r = B.y(-s * w * .42, -w * .42); r > .6 and tank(k, (-s * w * .42, r - .08, -w * .42), .32, .22)
    elif art == 'turm':
        e = B.y(0, 0); m = IRO; k.cyl(m, (0, e - .05, 0), .34, .1, 10); k.cyl(GLOW, (0, e + .05, 0), .24, .34, 10, m='g'); [k.box(m, (math.sin(a) * .25, e + .05, math.cos(a) * .25), (.04, .36, .04), (0, a, 0), b=0) for a in [i / 6 * TAU for i in range(6)]]; k.cone(ART[f]['d'][0], (0, e + .4, 0), .38, .3, 10); spitze(k, (0, e + .66, 0), .55); [k.beam(m, (sx * w * .62, .05, w * .62 * sz), (sx * w * .4, B.top * .55, w * .4 * sz), .07, .07, 0) for sx in (1, -1) for sz in (1, -1)]; uhr(k, (0, B.top * .74, B.z(0, B.top * .74) + .05), .2)
    elif art == 'arms': esse(k, (s * q, 0, -q), max(2.9, h + .5), f, .2); glasdach(k, (x, y + .0, z), .9, .6, .28, 4); schwung(k, (-s * (q - .25), 0, -q + .05), .3, 0) if B.y(-s * (q - .25), -q) < 1.2 else tank(k, (-s * q * .8, B.y(-s * q * .8, -q * .7) - .08, -q * .7), .5, .3); rohr(k, [(s * q, .4, -q + .45), (s * q, 1.2, -q + .45), (s * (q - .4), 1.35, -q + .45)], .05)
    else:
        esse(k, (s * q, 0, -q), max(3.0, h), f, .18, art == 'barracks' and f == 3, 9)
        if art in ('market', 'know', 'temple'): e = B.y(-s * w * .45, -w * .55); glasdach(k, (-s * w * .42, e + .02, -w * .55), w * .75, .8, .38, 5)
        else: e = B.y(-s * w * .5, -w * .55); tank(k, (-s * w * .5, e - .08, -w * .55), .7 if e > .3 else 1.4, .36)
        a = next((t for t in (1.5, 1.25, 1.75, 1.05) if B.wand(0, t - .2, t + .2)), None); uhr(k, (0, a, B.z(0, a) + .05), .24) if a else uhr_mast(k, f, *((ecken(B, 4) or [(q, q)])[-1])); lampe(k, (-s * q, 0, w * .9), 1.1) if frei(B, -s * q, w * .9) else None; rohr(k, [(s * (q - .05), .4, -q + .5), (s * (q - .05), 1.3, -q + .5), (s * (q - .45), 1.5, -q + .5)], .05)
def uhr_mast(k, f, x, z): k.rod(IRO, (x, 0, z), (x, 1.35, z), .05, 7); k.cyl(IRO, (x, 0, z), .11, .12, 8); uhr(k, (x, 1.55, z + .05), .2); uhr(k, (x, 1.55, z - .05), .2, PI); k.cone(IRO, (x, 1.76, z), .12, .14, 7)
SMALL = [('barracks_1', 'barracks'), ('market_1', 'market'), ('range_1', 'range'), ('stable_1', 'stable'), ('temple_1', 'temple'), ('know_0', 'know'), ('castle_0', 'castle'), ('siege_0', 'siege'), ('arms_0', 'arms'), ('tower_0', 'turm'), ('tower_1', 'turm')]
CACHE = {}
def bau(n):
    if n not in CACHE: CACHE[n] = Bau(n)
    return CACHE[n]
def mach(fn, n, *a):
    def g(k): k.ao = .9; k.aos = .6; fn(k, bau(n), *a)
    return g
ALL = {}
for f in range(14):
    for st, fn in ((4, globals().get(f'h4_{f}')), (5, globals().get(f'h5_{f}'))): ALL[f'l{st}_hall_2_{f}'] = mach(fn, f'hall_2_{f}')
    for n, art in [(f'fhome_{f}_{l}{v}', 'haus') for l in (0, 1, 2) for v in ('', '_b', '_c')] + [(f'n{f}_{q}', art) for q, art in SMALL]:
        if n in MODS: ALL[f'l4_{n}'] = mach(k4, n, f, art); ALL[f'l5_{n}'] = mach(k5, n, f, art)
