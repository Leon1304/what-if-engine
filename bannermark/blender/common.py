# Gemeinsame Bauteile für Bannermark. Nutzt den Baukasten von Eonvale (kit.py, parts.py, settle.py): y hoch, Vorderseite +z, Zelle 1,5, Mensch .62 hoch.
# Material t = Spielerfarbe (hier fast weiß), g = leuchtet, v = feste Farbe.
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'eonvale', 'blender'))
from parts import *
from settle import flag, drape, rackw, dummy, anvil, forge, hoist, spear, sword, buckler, helmet
from age1 import hip, basin, statue, pergola
T, GOLD, STEEL, BRONZE, ROPE = 0xf4f0e8, 0xd9b04a, 0xc9ccd0, 0xc98a3a, 0xd9c79a
GREEN, OAKW, SUNW, OCH, SANDS, TEAL = 0x6f8f4f, 0x7a5532, 0xf3ead2, 0xd9a55a, 0xd9c095, 0x3f9a96
NORD, NORD2, SNOW, FUR = 0x4f3826, 0x6a4c32, 0xeef3f7, 0x8a7058
BLACK, BLACK2, COPPER, COPPER2, VERDI = 0x3a363a, 0x524c50, 0xb8683a, 0xd08850, 0x5f9a86

_buckler = buckler
def buckler(k, p, r, c=T, c2=GOLD, ry=0, rx=0, kind='round'):
    """Schild; mit c = T in Spielerfarbe (Material t) statt fester Farbe"""
    if c != T: return _buckler(k, p, r, c, c2, ry, rx, kind)
    with k.at(p, ry, 1, rx):
        if kind == 'kite':
            O = [(-.85, 1), (.85, 1), (.85, 0), (0, -1.3), (-.85, 0)]; f = lambda q, z: [(x * r * q, y * r * q, z) for x, y in O]; k.add(f(1.16, 0) + f(1.16, .03), [(5, 9, 8, 7, 6), (0, 1, 2, 3, 4)] + [(i, 5 + i, 5 + (i + 1) % 5, (i + 1) % 5) for i in range(5)], c2); k.add(f(.96, .036) + [(0, r * .96, .07), (0, -r * 1.2, .07)], [(0, 4, 3, 6, 5), (5, 6, 3, 2, 1)], T, 't', jit=0); k.box(c2, (0, -r * .75, .068), (r * .2, r * 1.5, .015), b=0); k.box(c2, (0, r * .25, .062), (r * 1.4, r * .2, .015), b=0)
        else: k.cyl(c2, (0, 0, -.01), r * 1.12, .035, 12, 1, (PI / 2, 0, 0)); k.cyl(T, (0, 0, .012), r * .95, .03, 12, .96, (PI / 2, 0, 0), m='t'); k.ball(c2, (0, 0, .045), r * .26, 0); [k.ball(c2, (math.sin(a) * r * .75, math.cos(a) * r * .75, .04), r * .09, 0) for a in [i / 6 * TAU for i in range(6)]]
def ridgecloth(k, p, w, y, d, h, t=.75, ry=0, c=T, up=.1):
    """Breites Tuch in Spielerfarbe quer über den First (First entlang x, p = Mitte auf Traufhöhe, d = halbe Tiefe, h = Firsthöhe); t = Länge als Anteil der Schräge"""
    with k.at(p, ry):
        for s in (1, -1):
            q = lambda f, o=0: (y + h * (1 - f) + .11 + o + up, s * d * f); A, B, C = q(0, .06), q(t * .5), q(t); V = [(x, *A) for x in (-w / 2, 0, w / 2)] + [(x, *B) for x in (-w / 2, 0, w / 2)] + [(-w / 2, *C), (0, *q(t + .13)), (w / 2, *C)]; F = [(0, 3, 4, 1), (1, 4, 5, 2), (3, 6, 7, 4), (4, 7, 8, 5)]; F = F if s > 0 else [tuple(reversed(f)) for f in F]; k.add(V, F, c, 't', jit=.02); k.add([(x, a - .03, b) for x, a, b in V], [tuple(reversed(f)) for f in F], 0xcfc3a8)
            [k.rod(GOLD, V[i], V[i + 3], .022, 4) for i in (0, 2, 3, 5)]; [k.rod(GOLD, V[i], V[i + 1], .022, 4) for i in (6, 7)]
def standard(k, p, h=1.9, w=.55, l=1.0, c=WOOD, rod=GOLD, ry=0):
    """Standarte: Pfosten mit hängendem Banner vorn"""
    with k.at(p, ry): k.rod(c, (0, 0, 0), (0, h, 0), .055, 6); hang(k, (0, h - .12, .08), w, l, rod=rod); k.ball(rod, (0, h + .04, 0), .07, 0)
def broof(k, kind, p, w, d, h, s=1.6, over=.24, ry=0, **kw):
    """Satteldach mit gröberen Schindeln (aus der Höhe besser lesbar, weniger Dreiecke)"""
    if kind in ('moss', 'thatch'): s *= 1.35
    with k.at(p, ry, s): roof(k, kind, (0, 0, 0), w / s, d / s, h / s, over / s, **kw)
def gab(k, p, w, d, rh, c, ry=0, t=.1):
    with k.at(p, ry):
        for s in (1, -1):
            with k.at((s * (w / 2 - t / 2), 0, 0), PI / 2): k.gablewall(c, (0, 0, 0), d, rh, t)
def mast(k, p, h=1.1, w=.62, l=.4, kind='swallow', ry=0, r=.028, knob=GOLD):
    """Fahnenmast mit wehender Fahne in Spielerfarbe; am rechten Rand weht sie nach innen, damit nichts über den Bauplatz ragt"""
    if not ry and p[0] > .95: ry = PI
    k.rod(WOOD, p, (p[0], p[1] + h, p[2]), r, 6, .7); k.ball(knob, (p[0], p[1] + h + .03, p[2]), r * 1.7, 0); flag(k, (p[0], p[1] + h - l / 2 - .03, p[2]), w, l, kind, ry)
def hang(k, p, w=.5, h=.9, ry=0, rod=GOLD, tail=3, emblem=None):
    """Hängendes Wandbanner in Spielerfarbe an einer Stange, p = Mitte der Stange"""
    with k.at(p, ry):
        k.rod(rod, (-w / 2 - .06, .01, 0), (w / 2 + .06, .01, 0), .022, 5); drape(k, (0, 0, .0), w, h, 0, tail)
        if emblem: k.box(emblem, (0, -h * .56, .03), (w * .34, w * .34, .02), (0, 0, PI / 4), b=0)
def awn(k, p, w, d, drop=.22, n=6, c=T, c2=0xe9dcc0, ry=0, m1='t', m2='v'):
    """Gestreiftes Sonnensegel: hinten p.y, fällt nach vorn (+z) um drop"""
    with k.at(p, ry):
        for i in range(n):
            x0, x1 = -w / 2 + w * i / n, -w / 2 + w * (i + 1) / n; V = [(x0, 0, 0), (x1, 0, 0), (x1, -drop, d), (x0, -drop, d), (x1, -drop - .09, d + .01), (x0, -drop - .09, d + .01)]; k.add(V, [(0, 3, 2, 1), (1, 2, 3, 0), (3, 5, 4, 2), (2, 4, 5, 3)], c if i % 2 == 0 else c2, m1 if i % 2 == 0 else m2, jit=.02)
def crenel(k, w, d, y, c, p=(0, 0), n=None, s=.2, h=.2):
    """Zinnenkranz auf einem Rechteck"""
    for (L, ax, q) in ((w, 0, d), (d, 1, w)):
        m = n or max(2, round(L / .42))
        for i in range(m):
            for e in (1, -1):
                a = -L / 2 + L * (i + .5) / m if ax else -L / 2 + s / 2 + (L - s) * i / (m - 1); x, z = (a, e * (q / 2 - .06)) if not ax else (e * (q / 2 - .06), a)
                k.box(mix(c, STONE2, k.R(0, .6)), (p[0] + x, y, p[1] + z), (s, h, .13) if not ax else (.13, h, s), b=0)
def ring(k, p, r, n, c, d, h=.2, c2=None):
    for i in range(n): a = i / n * TAU; k.box(mix(c, c2 or STONE2, k.R(0, .6)), (p[0] + math.sin(a) * r, p[1], p[2] + math.cos(a) * r), (d, h, .13), (0, a, 0), b=0)
def rtower(k, p, r, h, c, n=12, stone=12, top=True):
    """Rundturm mit Sockel, Einzelsteinen und Zinnenkranz"""
    with k.at(p):
        k.cyl(tint(c, .85), (0, 0, 0), r * 1.14, .26, n, .95); k.cyl(c, (0, .22, 0), r, h - .22, n, .94)
        for _ in range(stone): a = k.R(0, TAU); k.box(mix(c, k.pick([STONE2, STONE3, c]), k.R(0, .7)), (math.sin(a) * r * .965, k.R(.3, h - .25), math.cos(a) * r * .965), (k.R(.16, .28), .12, .07), (0, a, 0), b=0)
        if top: k.cyl(tint(c, 1.08), (0, h - .02, 0), r * 1.16, .13, n); ring(k, (0, h + .1, 0), r * 1.07, max(6, round(r * 12)), c, .19)
def slit(k, p, ry=0, h=.26): k.box(0x241e1c, p, (.07, h, .03), (0, ry, 0), b=0)
def rev(k, P, c, n=14, c2=None, m='v', ph=0., p=(0, 0, 0), jit=.03):
    """Drehkörper aus Profil [(r, y), …]; c/c2 im Wechsel je Segment"""
    with k.at(p):
        for i in range(n):
            a, b = ph + i / n * TAU, ph + (i + 1) / n * TAU; V, F = [], []
            for r, y in P: V += [(math.sin(a) * r, y, math.cos(a) * r), (math.sin(b) * r, y, math.cos(b) * r)]
            for j in range(len(P) - 1): F.append((2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) if P[j + 1][0] > 1e-3 and P[j][0] > 1e-3 else ((2 * j, 2 * j + 1, 2 * j + 2) if P[j + 1][0] <= 1e-3 else (2 * j, 2 * j + 3, 2 * j + 2)))
            k.add(V, F, (c2 if c2 and i % 2 else c), m, jit=jit)
def dome(k, p, r, h=None, c=OCH, c2=None, n=14, rows=4, tip=GOLD, onion=False, m='v'):
    h = h or r; P = [(r * math.cos(i / rows * PI / 2) * (1 + (.14 * math.sin(i / rows * PI) if onion else 0)), h * math.sin(i / rows * PI / 2) ** (1.15 if onion else 1)) for i in range(rows)] + [(0, h * (1.12 if onion else 1))]; rev(k, P, c, n, c2, m, p=p)
    if tip: k.rod(tip, (p[0], p[1] + h * .98, p[2]), (p[0], p[1] + h + r * .38, p[2]), r * .045, 5); k.ball(tip, (p[0], p[1] + h + r * .16, p[2]), r * .1, 0); k.ball(tip, (p[0], p[1] + h + r * .4, p[2]), r * .07, 0)
def sundisc(k, p, r=.4, ry=0, rays=12, c=GOLD, rx=0):
    """Sonnenscheibe mit Strahlen, Fläche nach +z"""
    with k.at(p, ry, 1, rx):
        k.cyl(c, (0, 0, -.03), r * .62, .06, 16, 1, (PI / 2, 0, 0)); k.cyl(0xf6dd8a, (0, 0, .02), r * .4, .03, 14, .9, (PI / 2, 0, 0)); k.ball(0xfff0b8, (0, 0, .045), r * .16, 1, m='g')
        for i in range(rays): a = i / rays * TAU; k.cone(c, (math.sin(a) * r * .6, math.cos(a) * r * .6, 0), r * .12, r * (.46 if i % 2 == 0 else .3), 4, (0, 0, -a))
def palm(k, p, s=1.):
    with k.at(p, k.R(0, 6), s):
        P = [(0, 0, 0), (.04, .4, .02), (.1, .8, .03), (.2, 1.2, .04)]; k.tube(0x9a7448, P, [.085, .07, .06, .05], 6)
        for i in range(8):
            a = i / 8 * TAU; q = lambda t, y: (.2 + math.cos(a) * t, 1.2 + y, .04 + math.sin(a) * t); c = mix(0x5f9440, 0x8bb84f, k.R()); w = .085
            A, B, C = q(.04, .04), q(.36, .16), q(.68, -.12); n = (-math.sin(a) * w, 0, math.cos(a) * w); V = [A, tuple(B[j] + n[j] for j in range(3)), C, tuple(B[j] - n[j] for j in range(3)), (B[0], B[1] + .04, B[2])]; k.add(V, [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (0, 3, 2, 1)], c)
        [k.ball(0x8a5a32, (.2 + math.cos(a) * .07, 1.13, .04 + math.sin(a) * .07), .04, 0) for a in (0, 2, 4)]
def dragon(k, p, s=1., ry=0, c=NORD, eye=GOLD):
    """Giebelzier: geschnitzter Drachenkopf, schaut nach +z und ragt auf"""
    with k.at(p, ry, s):
        k.tube(c, [(0, 0, 0), (0, .16, .12), (0, .34, .14), (0, .46, .2)], [.07, .065, .055, .055], 6); k.box(c, (0, .42, .28), (.12, .11, .24), (.12, 0, 0), b=.02); k.box(tint(c, 1.25), (0, .39, .3), (.1, .04, .2), (.3, 0, 0), b=0); k.cone(tint(c, 1.3), (0, .5, .16), .05, .2, 4, (-1.1, 0, 0))
        [k.cone(BONE, (q * .05, .53, .16), .022, .12, 4, (-.7, 0, -q * .5)) for q in (1, -1)]; [k.ball(eye, (q * .06, .49, .3), .022, 0) for q in (1, -1)]; [k.box(tint(c, 1.35), (0, .12 + i * .1, .02 + i * .03), (.03, .07, .05), (.5, 0, 0), b=0) for i in range(3)]
def wolfhead(k, p, s=1., ry=0, c=0x7d838c):
    with k.at(p, ry, s): k.blob(c, (0, 0, 0), (.16, .15, .14), 1, .05); k.box(tint(c, 1.15), (0, -.09, .16), (.12, .1, .2), b=.02); k.ball(0x1c1512, (0, 0, .26), .028, 0); [k.cone(c, (q * .1, .1, -.02), .055, .15, 4) for q in (1, -1)]; [k.ball(GLOW, (q * .065, .04, .125), .022, 0, m='g') for q in (1, -1)]
def snow(k, P, a=0.):
    """Schneefelder: Liste von (x, y, z, breite, tiefe); a = Dachneigung (First entlang z), das Feld liegt dann flach auf der Schräge"""
    for (x, y, z, w, d) in P:
        n = 9; O = [(math.cos(i / n * TAU) * w * k.R(.78, 1.1), math.sin(i / n * TAU) * d * k.R(.78, 1.1)) for i in range(n)]
        with k.at((x, y - .02, z), 0, 1, 0, -math.copysign(a, x) if a else 0): k.add([(u, 0, v) for u, v in O] + [(u * .72, .075, v * .78) for u, v in O], [tuple(reversed(range(n, 2 * n)))] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], SNOW, jit=.02)
def masonry(k, p, w, h, d, c=STONE, n=26, quoin=True, b=.03):
    """Mauerblock mit vorstehenden Steinen und Eckquadern (sparsamer als in Eonvale)"""
    with k.at(p):
        k.box(c, (0, 0, 0), (w, h, d), b=0)
        for _ in range(int(n * .8)):
            q, r, u = k.R(.18, .36), k.R(.11, .18), k.R(-.45, .45); col = mix(c, k.pick([STONE2, STONE3, c]), k.R(0, .6)); y = k.R(.02, max(.03, h - r - .02)); k.box(col, (u * (w - q), y, k.pick([-1, 1, 1]) * d / 2), (q, r, .06), b=0) if k.r.random() < w / (w + d) else k.box(col, (k.pick([-1, 1]) * w / 2, y, u * (d - q)), (.06, r, q), b=0)
        if quoin:
            m = max(2, int(h / .3))
            for i in range(m):
                for sx in (-1, 1):
                    for sz in (-1, 1): e = (i + (sx > 0)) % 2; k.box(mix(c, STONE2, k.R(.3, .9)), (sx * (w / 2 - (.09 if e else .045)), i * h / m, sz * (d / 2 - (.045 if e else .09))), ((.27 if e else .15), h / m * .94, (.15 if e else .27)), b=0)
def stack(k, p, r=.22, h=1.6, c=BLACK, bands=3, band=COPPER, smoke=True, n=10, glow=True):
    """Schlot mit Kupferringen und glühender Mündung"""
    with k.at(p):
        k.cyl(c, (0, 0, 0), r * 1.15, h, n, .74); [k.cyl(band, (0, h * (i + .6) / (bands + .3), 0), r * (1.2 - .35 * (i + .6) / (bands + .3)), .07, n) for i in range(bands)]; k.cyl(tint(c, 1.2), (0, h, 0), r * .98, .12, n)
        if glow: k.cyl(EMBER, (0, h + .1, 0), r * .7, .035, n, m='g')
        smoke and k.mark('smoke', (0, h + .2, 0))
def lava(k, p, w, d, ry=0): 
    with k.at(p, ry): k.box(BLACK, (0, 0, 0), (w + .16, .09, d + .12), b=0); k.box(EMBER, (0, .07, 0), (w, .035, d), b=0, m='g'); [k.box(0xffb04a, (k.R(-.3, .3) * w, .1, k.R(-.42, .42) * d), (w * .4, .012, .12), b=0, m='g') for _ in range(max(1, int(d / .3)))]
def oakleaf(k, p, s=.2, ry=0, c=0x7fae4a):
    with k.at(p, ry, s): k.add([(0, -1.2, 0), (.35, -.6, .05), (.7, -.35, .05), (.5, 0, .08), (.85, .35, .05), (.4, .6, .06), (0, 1.1, 0), (-.4, .6, .06), (-.85, .35, .05), (-.5, 0, .08), (-.7, -.35, .05), (-.35, -.6, .05), (0, 0, .16)], [(12, i, (i + 1) % 12) for i in range(12)], c)
def bigoak(k, p, s=1.):
    with k.at(p, k.R(0, 6), s): k.tube(BARK, [(0, -.05, 0), (.04, .4, 0), (0, .85, .03)], [.17, .12, .1], 7); [k.rod(BARK, (0, .7, 0), (math.cos(a) * .4, 1.15, math.sin(a) * .4), .06, 5, .6) for a in (.5, 2.6, 4.4)]; [k.blob(mix(0x5f9038, 0x8fb850, k.R()), (math.cos(a) * r, y, math.sin(a) * r), (.42, .33, .42), 1, .13) for a, r, y in ((0, .45, 1.2), (1.3, .5, 1.28), (2.6, .46, 1.18), (3.8, .5, 1.3), (5, .45, 1.2), (0, 0, 1.6), (2, .15, 1.45))]
def steps(k, p, w, n=3, c=STONE2, ry=0, d=.2, h=.09):
    with k.at(p, ry): [k.box(tint(c, 1 - i * .02), (0, 0, (n - i) * d / 2 - d / 2), (w + (n - 1 - i) * .12, h * (i + 1), (n - i) * d), b=0) for i in range(n)]
def rail(k, a, b, c=WOOD, h=.36, n=None):
    L = math.dist(a, b); n = n or max(1, round(L / .7)); [k.box(c, (a[0] + (b[0] - a[0]) * i / n, 0, a[1] + (b[1] - a[1]) * i / n), (.07, h, .07), b=0) for i in range(n + 1)]; [k.rod(tint(c, 1.15), (a[0], y, a[1]), (b[0], y, b[1]), .025, 5) for y in (h * .5, h * .88)]
def hayb(k, p, ry=0, s=1.): 
    with k.at(p, ry, s): k.box(STRAW, (0, 0, 0), (.36, .24, .24), b=.02); [k.box(STRAW2, (x, -.005, 0), (.02, .25, .25), b=0) for x in (-.1, .1)]
def target(k, p, ry=0, s=1.):
    """Zielscheibe mit Ständer und Pfeilen"""
    with k.at(p, ry, s):
        k.beam(WOOD, (-.2, 0, .02), (-.05, .62, -.06), .04, .04, 0); k.beam(WOOD, (.2, 0, .02), (.05, .62, -.06), .04, .04, 0); k.beam(WOOD, (0, 0, -.34), (0, .55, -.08), .04, .04, 0)
        with k.at((0, .4, 0), 0, 1, -.16): [k.cyl(c, (0, 0, i * .012), r, .05, 12, 1, (PI / 2, 0, 0), m=m) for i, (r, c, m) in enumerate(((.27, STRAW, 'v'), (.22, T, 't'), (.14, 0xf7efd8, 'v'), (.07, 0xc8402e, 'v')))]; [(k.rod(WOOD, (x, y, .08), (x * 1.3, y + .05, .3), .01, 4), k.box(0xf2ede0, (x * 1.28, y + .03, .27), (.05, .04, .05), b=0)) for x, y in ((.05, .03), (-.08, .09))]
