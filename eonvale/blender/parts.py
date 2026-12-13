# Bauteile, aus denen die Gebäude aller Zeitalter zusammengesetzt werden. k = Kit (siehe kit.py). Maße in Spieleinheiten, Mensch ≈ 0.62 hoch, Zelle 1.5.
import math
from kit import PI, TAU, mix, tint
WOOD, WOOD2, DARK, BARK, CUT = 0x8d6239, 0xa87a48, 0x5a3c24, 0x6b4a2e, 0xd9b27a
STRAW, STRAW2, HIDE, HIDE2, BONE = 0xc9a24f, 0xb0893e, 0xb08658, 0x8c6540, 0xe9dfc6
STONE, STONE2, STONE3 = 0x9a9690, 0xb4aea3, 0x7a7670
PLASTER, OCHRE, TERRA, TERRA2, MARBLE = 0xf1e6d0, 0xdcae6c, 0xc0633a, 0xa94f2e, 0xf0ebe0
SLATE, SHINGLE, BRICK, IRON = 0x5b6674, 0x8a5a3c, 0xa5583f, 0x565b63
EARTH, MUD, LEAF, LEAF2, GRASS = 0x86643f, 0x6f5236, 0x5d8f3a, 0x7fae4a, 0x84a94e
GLOW, EMBER = 0xffd27a, 0xff7a2a
FLOWERS = [0xe4572e, 0xf2b705, 0xd86bb0, 0xf7f0e0, 0x8e6bd8, 0xe84393]

def tile(k, c, p, w, l, t, r, jit=.12):
    """Dachziegel/Bündel ohne Unterseite: p = Mitte unten, l entlang z"""
    from mathutils import Matrix
    from kit import rot
    a, b = w / 2, l / 2; V = [(-a, 0, b), (a, 0, b), (a, t, b), (-a, t, b), (-a, t * .6, -b), (a, t * .6, -b), (-a, 0, -b), (a, 0, -b)]
    k.add(V, [(0, 1, 2, 3), (3, 2, 5, 4), (1, 7, 5, 2), (6, 0, 3, 4)], c, 'v', Matrix.Translation(p) @ rot(r), jit=jit)
def roof(k, kind, p, w, d, h, over=.22, ends=True, sag=0.):
    """Satteldach, First entlang x. p = Mitte auf Traufhöhe, w/d = Grundfläche ohne Überstand"""
    W, D = w + over * 2, d / 2 + over; y0 = -h * over / (d / 2); H = h - y0; a = math.atan2(H, D); L = math.hypot(H, D)
    n, m, t, c, c2 = {'thatch': (5, .125, .1, STRAW, STRAW2), 'tile': (6, .17, .05, TERRA, TERRA2), 'slate': (6, .2, .04, SLATE, tint(SLATE, 1.25)), 'shingle': (6, .18, .045, SHINGLE, 0x6f4630), 'brick': (6, .18, .045, 0xb1543a, 0x8f3f2c), 'plank': (2, .22, .05, WOOD, WOOD2), 'hide': (1, .5, .05, HIDE, HIDE2), 'moss': (5, .125, .11, 0x9a9446, STRAW2)}[kind]
    n = max(1, round(n * L / 1.5)); cols = max(3, round(W / m)); cw = W / cols
    with k.at(p):
        for s in (1, -1):
            k.add([(-W / 2 + .03, y0, s * D), (W / 2 - .03, y0, s * D), (W / 2 - .03, y0 + H, 0), (-W / 2 + .03, y0 + H, 0)], [(0, 1, 2, 3) if s > 0 else (1, 0, 3, 2), (3, 2, 1, 0) if s > 0 else (2, 3, 0, 1)], mix(c, 0x2a1c12, .55))
            for i in range(n):
                f = (i + .5) / n; dip = -sag * math.sin(f * PI)
                for j in range(cols + (i % 2)):
                    x = -W / 2 + cw * (j + .5 - (i % 2) * .5); ww = cw * .96
                    if i % 2 and j in (0, cols): ww = cw * .48; x += cw * (.25 if j == 0 else -.25)
                    ln = L / n * 1.3 * (k.R(.82, 1.22) if kind in ('thatch', 'moss') else 1); z = s * D * (1 - f); y = y0 + H * f + dip
                    (tile if s > 0 else _back)(k, mix(c, c2, k.R()), (x, y + .015, z), ww, ln, t * k.R(.85, 1.2), (a - .06, 0, 0))
        top = y0 + H
        if kind in ('thatch', 'moss'):
            k.rod(c2, (-W / 2 - .04, top + .05, 0), (W / 2 + .04, top + .05, 0), .1, 6)
            for j in range(max(3, int(W / .45))):
                x = -W / 2 + .2 + j * (W - .4) / max(2, int(W / .45) - 1); [k.beam(DARK, (x, top - .12, s * .24), (x + .03, top + .2, -s * .05), .035, .035) for s in (1, -1)]
        elif kind == 'plank': k.box(DARK, (0, top - .01, 0), (W, .07, .16))
        elif kind != 'hide':
            q = max(4, int(W / .24)); [k.rod(mix(c, c2, k.R()), (-W / 2 + W * j / q, top + .035, 0), (-W / 2 + W * (j + 1.08) / q, top + .05, 0), .075, 6) for j in range(q)]
        if ends:
            for x in (-W / 2 + .02, W / 2 - .02):
                for s in (1, -1): k.beam(DARK, (x, y0 - .03, s * D), (x, top + .02, 0), .05, .09, 0)
def _back(k, c, p, w, l, t, r):
    with k.at(p, ry=PI): tile(k, c, (0, 0, 0), w, l, t, r)
def shed(k, kind, p, w, d, h, over=.15):
    """Pultdach: hinten hoch (+h), fällt nach vorn (+z) ab"""
    L = math.hypot(d + over, h); a = math.atan2(h, d + over); W = w + over; n = max(2, round(L / (.28 if kind != 'plank' else .9))); m = {'thatch': .125, 'tile': .17, 'slate': .2, 'shingle': .18, 'plank': .22, 'brick': .18, 'hide': .4, 'moss': .125}[kind]; cols = max(3, round(W / m)); c, c2 = {'thatch': (STRAW, STRAW2), 'moss': (0x9a9446, STRAW2), 'tile': (TERRA, TERRA2), 'slate': (SLATE, tint(SLATE, 1.25)), 'shingle': (SHINGLE, 0x6f4630), 'plank': (WOOD, WOOD2), 'brick': (0xb1543a, 0x8f3f2c), 'hide': (HIDE, HIDE2)}[kind]
    with k.at(p):
        k.add([(-W / 2, 0, d / 2 + over), (W / 2, 0, d / 2 + over), (W / 2, h, -d / 2), (-W / 2, h, -d / 2)], [(0, 1, 2, 3), (3, 2, 1, 0)], mix(c, 0x2a1c12, .5))
        for i in range(n):
            f = (i + .5) / n
            for j in range(cols): tile(k, mix(c, c2, k.R()), (-W / 2 + W * (j + .5) / cols, h * f + .01, d / 2 + over - (d + over) * f), W / cols * .95, L / n * 1.25 * (k.R(.85, 1.2) if kind in ('thatch', 'moss') else 1), {'thatch': .1, 'moss': .1}.get(kind, .045), (a, 0, 0))
def conic(k, c, c2, p, r, h, n=14, rows=5, t=.1, top=.0, hole=False, fine=1.8):
    """Kegeldach aus Stroh oder Schindeln"""
    with k.at(p):
        k.cone(mix(c, 0x2a1c12, .5), (0, -.02, 0), r * .97, h, n)
        for i in range(rows):
            f = i / rows; rr = r * (1 - f); q = max(5, round((n * (1 - f) + 2) * fine)); L = math.hypot(r, h) / rows * 1.35; a = math.atan2(h, r)
            for j in range(q):
                g = (j + (i % 2) * .5) / q * TAU
                with k.at((math.sin(g) * (rr - r / rows * .5), h * (f + .5 / rows), math.cos(g) * (rr - r / rows * .5)), ry=g): tile(k, mix(c, c2, k.R()), (0, 0, 0), TAU * rr / q * 1.02, L * k.R(.82, 1.2), t * k.R(.8, 1.2), (a - .05, 0, 0))
        if not hole: k.cone(c2, (0, h - .12, 0), .13, .26, 6)
# ---------- Wände ----------
def frame(k, p, w, h, d, inf=PLASTER, wood=DARK, n=3, diag=True, skirt=.16, back=True):
    """Fachwerk: Putz mit Balken, Steinsockel"""
    with k.at(p):
        k.box(STONE, (0, 0, 0), (w + .06, skirt, d + .06)); stones(k, w + .07, skirt, d + .07, 9); k.box(inf, (0, skirt, 0), (w, h - skirt, d), b=0)
        for sx in (-1, 1):
            for sz in (-1, 1): k.box(wood, (sx * (w / 2 - .02), skirt, sz * (d / 2 - .02)), (.11, h - skirt, .11))
        for y in (skirt, h - .1) + ((h * .55,) if h > 1.2 else ()):
            for s in (1, -1): k.box(wood, (0, y, s * d / 2), (w, .085, .07), b=0); k.box(wood, (s * w / 2, y, 0), (.07, .085, d), b=0)
        for i in range(1, n):
            x = -w / 2 + w * i / n; [k.box(wood, (x, skirt, s * d / 2), (.075, h - skirt, .06), b=0) for s in (1, -1)]
        for i in range(1, max(2, round(n * d / w))):
            z = -d / 2 + d * i / max(2, round(n * d / w)); [k.box(wood, (s * w / 2, skirt, z), (.06, h - skirt, .075), b=0) for s in (1, -1)]
        if diag:
            q = w / n
            for s in (1, -1): k.beam(wood, (-w / 2 + .04, skirt + .05, s * d / 2), (-w / 2 + q - .04, h * .55, s * d / 2), .065, .055, 0); k.beam(wood, (w / 2 - .04, skirt + .05, s * d / 2), (w / 2 - q + .04, h * .55, s * d / 2), .065, .055, 0)
def stones(k, w, h, d, n=12, c=None, y=0, s=1.):
    """Vorstehende Einzelsteine auf den vier Wandflächen eines Quaders"""
    for _ in range(n):
        a, b, u = k.R(.14, .3) * s, k.R(.09, .16) * s, k.R(-.46, .46); col = mix(c or STONE, k.pick([STONE2, STONE3]), k.R(0, .7)); yy = y + k.R(0, max(.01, h - b))
        if k.r.random() < w / (w + d): k.box(col, (u * (w - a), yy, k.pick([-1, 1, 1]) * d / 2), (a, b, .06), b=.015)
        else: k.box(col, (k.pick([-1, 1]) * w / 2, yy, u * (d - a)), (.06, b, a), b=.015)
def masonry(k, p, w, h, d, c=STONE, n=26, quoin=True, b=.03):
    with k.at(p):
        k.box(c, (0, 0, 0), (w, h, d), b=b); stones(k, w, h - .05, d, n, c)
        if quoin:
            m = max(2, int(h / .2))
            for i in range(m):
                for sx in (-1, 1):
                    for sz in (-1, 1): e = (i + (sx > 0)) % 2; k.box(mix(c, STONE2, k.R(.3, .9)), (sx * (w / 2 - (.08 if e else .04)), i * h / m, sz * (d / 2 - (.04 if e else .08))), ((.22 if e else .13), h / m * .92, (.13 if e else .22)), b=.015)
def logs(k, p, w, h, d, r=.085, c=WOOD):
    """Blockhaus: überkreuzte Rundstämme"""
    with k.at(p):
        k.box(mix(c, 0x2a1c12, .5), (0, 0, 0), (w - .1, h, d - .1), b=0); n = max(2, int(h / (r * 1.8)))
        for i in range(n):
            y = r + i * r * 1.8; cc = mix(c, k.pick([BARK, WOOD2]), k.R(0, .7))
            for s in (1, -1): k.rod(cc, (-w / 2 - .12, y, s * d / 2), (w / 2 + .12, y, s * d / 2), r * k.R(.9, 1.08), 6); k.rod(mix(c, BARK, k.R(0, .6)), (s * w / 2, y + r * .9, -d / 2 - .12), (s * w / 2, y + r * .9, d / 2 + .12), r * k.R(.9, 1.05), 6)
def door(k, p, ry=0, w=.4, h=.66, kind='plank', c=WOOD2):
    with k.at(p, ry):
        if kind == 'arch':
            k.box(0x2b1c12, (0, 0, 0), (w, h, .06), b=0); [k.box(STONE2, (s * (w / 2 + .04), 0, .01), (.1, h * .8, .1)) for s in (1, -1)]
            for i in range(5): a = PI * (i + .5) / 5; k.box(STONE2, (math.cos(a) * (w / 2 + .03), h * .8 + math.sin(a) * w * .42 - .05, .01), (.14, .11, .1), (0, 0, a - PI / 2))
            k.box(c, (0, 0, .015), (w * .94, h * .8, .05), b=0)
        elif kind == 'hide': k.box(0x2b1c12, (0, 0, 0), (w, h, .05), b=0); k.box(HIDE2, (w * .22, .04, .04), (w * .55, h * .92, .035), (0, .25, .06)); return
        elif kind == 'open': k.box(0x2b1c12, (0, 0, 0), (w, h, .05), b=0)
        else: k.box(DARK, (0, 0, 0), (w + .12, h + .07, .07)); n = 4; [k.box(mix(c, DARK, k.R(0, .35)), (-w / 2 + w * (i + .5) / n, 0, .03), (w / n * .92, h, .05), b=0) for i in range(n)]
        if kind != 'open': [k.box(IRON, (0, h * y, .06), (w * .9, .035, .02), b=0) for y in (.2, .62)]; k.ball(0xd9b04a, (w * .32, h * .46, .085), .025, 0)
        k.box(STONE2, (0, -.02, .12), (w + .16, .06, .2))
def window(k, p, ry=0, w=.28, h=.32, lit=True, sh=None, box=None, c=DARK, arch=False):
    with k.at(p, ry):
        k.box(c, (0, -.03, 0), (w + .09, h + .08, .05), b=0); k.box(GLOW if lit else 0x3a4a55, (0, .01, .022), (w, h, .02), b=0, m='g' if lit else 'v'); k.box(c, (0, .01, .034), (.026, h, .022), b=0); k.box(c, (0, h * .48, .034), (w, .026, .022), b=0); k.box(tint(c, 1.5), (0, -.05, .04), (w + .14, .035, .1), b=0)
        if arch: k.cyl(c, (0, h + .03, -.01), w / 2 + .05, .05, 7, 1, (PI / 2, 0, 0))
        if sh is not None: [k.box(sh, (s * (w / 2 + .1), -.01, .02), (.13, h + .04, .035), (0, -s * .25, 0), b=0) for s in (1, -1)]
        if box:
            k.box(WOOD, (0, -.13, .1), (w + .1, .09, .11), b=0)
            for i in range(4): x = -w / 2 + w * (i + .5) / 4; k.blob(LEAF, (x, -.02, .1), (.055, .05, .055), 0); k.ball(k.pick(FLOWERS), (x + k.R(-.02, .02), .035, .12), .032, 0)
def chimney(k, p, h=.5, c=STONE, w=.24, pot=True):
    with k.at(p):
        k.box(c, (0, 0, 0), (w, h, w)); stones(k, w, h, w, 7, c, s=.6); k.box(tint(c, .8), (0, h - .03, 0), (w + .07, .07, w + .07)); 
        if pot: k.cyl(TERRA2, (0, h + .03, 0), w * .26, .13, 6, .85)
        k.mark('smoke', (0, h + .2, 0))
def column(k, p, h, r=.085, c=MARBLE):
    with k.at(p): k.box(c, (0, 0, 0), (r * 2.9, .06, r * 2.9)); k.cyl(c, (0, .06, 0), r * 1.25, .05, 8); k.cyl(c, (0, .1, 0), r, h - .24, 9, .84, jit=.02); k.cyl(c, (0, h - .15, 0), r * .9, .06, 8, 1.45); k.box(c, (0, h - .09, 0), (r * 2.9, .09, r * 2.9))
def fence(k, a, b, kind='stick', h=.34):
    n = max(1, round(math.dist(a, b) / (.2 if kind in ('stick', 'picket') else .6))); P = [(a[0] + (b[0] - a[0]) * i / n, 0, a[1] + (b[1] - a[1]) * i / n) for i in range(n + 1)]
    for x, _, z in P: k.rod(mix(WOOD, BARK, k.R()), (x, 0, z), (x + k.R(-.02, .02), h * k.R(.88, 1.12), z + k.R(-.02, .02)), .028, 5, .7) if kind != 'picket' else k.box(0xe8dcc0, (x, 0, z), (.07, h, .035), b=0)
    for y in (.35, .75): k.rod(WOOD2 if kind != 'picket' else 0xd8caa8, (a[0], h * y, a[1]), (b[0], h * (y + k.R(-.04, .04)), b[1]), .022, 5)
def wall(k, a, b, h=.28, w=.2, c=STONE):
    n = max(2, round(math.dist(a, b) / .26)); ry = math.atan2(b[0] - a[0], b[1] - a[1])
    for r in range(max(1, round(h / .14))):
        for i in range(n + r % 2):
            f = (i + .5 - .5 * (r % 2)) / n
            if 0 <= f <= 1: k.box(mix(c, k.pick([STONE2, STONE3]), k.R(0, .8)), (a[0] + (b[0] - a[0]) * f, r * .135, a[1] + (b[1] - a[1]) * f), (w * k.R(.85, 1.1), .14, math.dist(a, b) / n * .97), (0, ry + k.R(-.08, .08), 0), b=.025)
# ---------- Kleinteile ----------
def log(k, p, l=.9, r=.085, ry=0, c=BARK):
    with k.at(p, ry): k.cyl(c, (-l / 2, r, 0), r, l, 7, .94, (0, 0, -PI / 2)); [k.cyl(CUT, (s * (l / 2 + .002) - .006, r, 0), r * .8, .012, 7, 1, (0, 0, -PI / 2)) for s in (1, -1)]
def pile(k, p, rows=3, n=4, l=.9, r=.085, ry=0):
    with k.at(p, ry):
        for j in range(rows):
            for i in range(n - j): log(k, (k.R(-.04, .04), j * r * 1.72, (i - (n - j - 1) / 2) * r * 2.04), l * k.R(.93, 1.05), r * k.R(.9, 1.06), 0, mix(BARK, WOOD, k.R(0, .6)))
def planks(k, p, rows=5, w=.5, l=1.1, ry=0):
    with k.at(p, ry):
        for j in range(rows):
            if j % 2 == 0: [k.box(DARK, (x, j * .075, 0), (.05, .03, w), b=0) for x in (-l * .35, l * .35)]
            for i in range(3): k.box(mix(CUT, WOOD2, k.R(0, .6)), (k.R(-.03, .03), j * .075 + .03, (i - 1) * w / 3), (l * k.R(.95, 1.04), .045, w / 3 * .92), b=0)
def barrel(k, p, s=1.):
    with k.at(p, k.R(0, 3), s): k.cyl(WOOD, (0, 0, 0), .12, .17, 9, 1.18); k.cyl(WOOD, (0, .17, 0), .142, .17, 9, .85); [k.cyl(IRON, (0, y, 0), q, .025, 9) for y, q in ((.05, .132), (.27, .134))]; k.cyl(DARK, (0, .33, 0), .1, .012, 9)
def crate(k, p, s=.26, ry=0, fill=None):
    with k.at(p, ry):
        k.box(WOOD2, (0, 0, 0), (s, s * .8, s), b=0); [k.box(DARK, (0, y, 0), (s * 1.06, .035, s * 1.06), b=0) for y in (.01, s * .68)]; [k.box(WOOD, (x * s * .47, 0, z * s * .47), (.045, s * .82, .045), b=0) for x in (1, -1) for z in (1, -1)]
        if fill is not None: [k.ball(fill, (k.R(-.36, .36) * s, s * .82, k.R(-.36, .36) * s), s * .17, 0, .1) for _ in range(7)]
def sack(k, p, c=0xd2b98a, s=1.):
    with k.at(p, k.R(0, 6), s): k.blob(c, (0, .12, 0), (.13, .15, .11), 1, .05); k.cyl(c, (0, .24, 0), .035, .08, 6, 1.7); k.cyl(DARK, (0, .245, 0), .042, .02, 6)
def jar(k, p, s=1., c=TERRA):
    with k.at(p, k.R(0, 6), s): k.cyl(c, (0, 0, 0), .05, .12, 8, 2.1); k.cyl(c, (0, .12, 0), .105, .12, 8, .45); k.cyl(tint(c, 1.15), (0, .24, 0), .048, .05, 8, 1.35); k.cyl(BONE, (0, .105, 0), .107, .025, 8)
def basket(k, p, s=1., fill=0xc0392b):
    with k.at(p, k.R(0, 6), s): k.cyl(STRAW2, (0, 0, 0), .09, .13, 8, 1.35); k.cyl(DARK, (0, .12, 0), .125, .025, 8); [k.ball(fill, (k.R(-.07, .07), .145, k.R(-.07, .07)), .04, 0) for _ in range(6)]
def ladder(k, a, b, w=.2):
    n = max(3, round(math.dist(a, b) / .14)); [k.rod(WOOD2, (a[0] + s * w / 2, a[1], a[2]), (b[0] + s * w / 2, b[1], b[2]), .02, 5) for s in (1, -1)]
    for i in range(1, n): f = i / n; y, z = a[1] + (b[1] - a[1]) * f, a[2] + (b[2] - a[2]) * f; x = a[0] + (b[0] - a[0]) * f; k.rod(WOOD, (x - w / 2, y, z), (x + w / 2, y, z), .015, 4)
def fire(k, p, s=1., ring=True):
    """Feuerstelle; Flammen kommen aus der Szene (mark fire)"""
    with k.at(p, 0, s):
        if ring: [k.rock(STONE, (math.cos(i / 8 * TAU) * .2, 0, math.sin(i / 8 * TAU) * .2), (.06, .07, .06), 8) for i in range(8)]
        k.cyl(0x2a211c, (0, 0, 0), .16, .02, 8); [k.rod(BARK, (math.cos(a) * .15, .02, math.sin(a) * .15), (-math.cos(a) * .05, .15, -math.sin(a) * .05), .025, 5) for a in (0, 1.3, 2.6, 3.9, 5.1)]; k.ball(EMBER, (0, .04, 0), .07, 0, .2, m='g'); k.mark('fire', (0, .05, 0))
def torch(k, p, h=.6): k.rod(WOOD, p, (p[0], p[1] + h, p[2]), .022, 5); k.cyl(IRON, (p[0], p[1] + h, p[2]), .03, .07, 6, 1.8); k.ball(EMBER, (p[0], p[1] + h + .09, p[2]), .045, 0, .2, m='g'); k.mark('fire', (p[0], p[1] + h + .06, p[2]))
def lantern(k, p, s=1.):
    with k.at(p, 0, s): k.cyl(IRON, (0, 0, 0), .05, .02, 6); k.box(GLOW, (0, .02, 0), (.065, .09, .065), b=0, m='g'); k.cone(IRON, (0, .11, 0), .065, .05, 6)
def table(k, p, w=.6, d=.34, h=.3, ry=0, c=WOOD2):
    with k.at(p, ry): [k.box(mix(c, WOOD, k.R()), (0, h - .04, (i - 1) * d / 3), (w, .045, d / 3 * .94), b=0) for i in range(3)]; [k.box(DARK, (x * w * .42, 0, z * d * .36), (.05, h - .03, .05), b=0) for x in (1, -1) for z in (1, -1)]
def bench(k, p, ry=0, w=.6):
    with k.at(p, ry): k.box(WOOD2, (0, .14, 0), (w, .045, .16), b=0); [k.box(DARK, (s * w * .38, 0, 0), (.05, .15, .13), b=0) for s in (1, -1)]
def cart(k, p, ry=0, fill=None):
    with k.at(p, ry):
        k.box(WOOD, (0, .17, 0), (.66, .05, .4), b=0); [k.box(WOOD2, (0, .22, s * .2), (.66, .13, .035), b=0) for s in (1, -1)]; k.box(WOOD2, (-.32, .22, 0), (.035, .13, .4), b=0); [k.rod(WOOD, (.3, .2, s * .12), (.78, .1, s * .12), .022, 5) for s in (1, -1)]
        for s in (1, -1): k.cyl(DARK, (-.08, .17, s * .27 - (.02 if s > 0 else -.02)), .17, .04, 10, 1, (PI / 2, 0, 0)); k.cyl(IRON, (-.08, .17, s * .27 + s * .02), .04, .02, 6, 1, (PI / 2, 0, 0))
        if fill == 'hay': k.blob(STRAW, (0, .34, 0), (.32, .17, .22), 1, .12)
        elif fill == 'stone': [k.rock(STONE2, (k.R(-.22, .22), .24, k.R(-.1, .1)), k.R(.07, .11), 9) for _ in range(6)]
        elif fill == 'ore': [k.rock(k.pick([0x6d5a52, 0xb0703c]), (k.R(-.22, .22), .24, k.R(-.1, .1)), k.R(.06, .1), 9) for _ in range(8)]
        elif fill == 'wood': pile(k, (0, .22, 0), 2, 3, .6, .06)
def bush(k, p, s=.2, fl=None, c=None):
    for _ in range(4): k.blob(mix(c or LEAF, LEAF2, k.R()), (p[0] + k.R(-.5, .5) * s, p[1] + s * .55 + k.R(0, .3) * s, p[2] + k.R(-.5, .5) * s), (s * k.R(.5, .75), s * k.R(.45, .65), s * k.R(.5, .75)), 1, .14)
    if fl is not None: [k.ball(fl, (p[0] + math.cos(a) * s * .8, p[1] + s * k.R(.5, 1.1), p[2] + math.sin(a) * s * .8), .035, 0) for a in [k.R(0, TAU) for _ in range(6)]]
def plant(k, p, s=.16, c=LEAF, n=5):
    for i in range(n): a = i / n * TAU + k.R(0, .5); q = (p[0] + math.cos(a) * s * .6, p[1] + s * k.R(.7, 1.1), p[2] + math.sin(a) * s * .6); k.beam(mix(c, LEAF2, k.R()), p, q, s * .3, .012, 0)
def flower(k, p, c=None, h=.14): k.rod(LEAF, p, (p[0], p[1] + h, p[2]), .01, 3); k.ball(c or k.pick(FLOWERS), (p[0], p[1] + h, p[2]), .035, 0); k.blob(LEAF2, (p[0] + .025, p[1] + h * .35, p[2]), (.035, .012, .02), 0)
def bed(k, p, w, d, ry=0, n=10, edge=STONE2):
    """Blumenbeet mit Einfassung"""
    with k.at(p, ry):
        k.box(MUD, (0, 0, 0), (w, .05, d), b=0); [k.box(mix(edge, STONE3, k.R(0, .5)), (x, 0, s * d / 2), (.15, .08, .07), (0, k.R(-.1, .1), 0), b=.015) for s in (1, -1) for x in [-w / 2 + .09 + i * .165 for i in range(int(w / .165))]]
        for _ in range(n): flower(k, (k.R(-.45, .45) * w, .04, k.R(-.38, .38) * d), None, k.R(.08, .17))
def vine(k, p, w, h, n=16, fl=None):
    """Ranke an einer Wand (Fläche nach +z)"""
    for _ in range(n): x, y = k.R(-.5, .5) * w, k.R(0, 1) ** 1.3 * h; k.blob(mix(LEAF, LEAF2, k.R()), (p[0] + x * (1 - y / h * .5), p[1] + y, p[2] + .02), (.075, .065, .035), 0, .2)
    if fl is not None: [k.ball(fl, (p[0] + k.R(-.4, .4) * w, p[1] + k.R(.1, .8) * h, p[2] + .06), .028, 0) for _ in range(n // 3)]
def wheat(k, p, w, d, c=0xd9b34a, h=.3, rows=None, ry=0, gap=.12):
    """Getreide in Reihen: je Halm ein schmales Büschel mit Ähre"""
    with k.at(p, ry):
        k.box(EARTH, (0, 0, 0), (w, .04, d), b=0); R = rows or max(2, round(d / .2))
        for j in range(R):
            z = -d / 2 + d * (j + .5) / R; k.box(MUD, (0, .02, z), (w * .98, .035, d / R * .5), b=0)
            for i in range(int(w / gap)):
                x = -w / 2 + gap * (i + .5) + k.R(-.02, .02); q = h * k.R(.8, 1.15); t = (x + k.R(-.05, .05), q, z + k.R(-.05, .05)); k.beam(mix(c, 0x9aa83e, k.R(0, .45)), (x, .04, z), t, .05, .03, 0); k.beam(c, t, (t[0] + .015, q + .09, t[2]), .05, .045, 0)
def veg(k, p, w, d, kind='cabbage', ry=0):
    with k.at(p, ry):
        R = max(1, round(d / .24)); [k.box(MUD, (0, 0, -d / 2 + d * (j + .5) / R), (w, .07, d / R * .7)) for j in range(R)]
        for j in range(R):
            for i in range(max(1, int(w / .2))):
                q = (-w / 2 + .1 + i * .2 + k.R(-.02, .02), .06, -d / 2 + d * (j + .5) / R)
                if kind == 'cabbage': k.blob(0x9cc06a, (q[0], .1, q[2]), (.065, .055, .065), 0, .1); plant(k, q, .1, 0x6fa04a, 4)
                elif kind == 'root': plant(k, q, .13, 0x5f9440, 4); k.ball(0xd86f35, (q[0], .065, q[2]), .03, 0)
                elif kind == 'berry': bush(k, (q[0], .04, q[2]), .1, 0xc0303a)
                else: plant(k, q, .12, 0x8bb04a, 5)
def banner(k, p, h=1.1, c=0xb5382e, w=.22, ry=0, l=.42, c2=0xf2d27a):
    with k.at(p, ry): k.rod(WOOD, (0, 0, 0), (0, h, 0), .022, 5); k.rod(WOOD, (-.02, h - .04, 0), (w + .04, h - .04, 0), .014, 4); k.add([(.02, h - .05, .012), (w + .02, h - .05, .012), (w + .02, h - .05 - l, .03), (w / 2 + .02, h - l * .8, .03), (.02, h - .05 - l, .03)], [(0, 4, 3, 2, 1), (1, 2, 3, 4, 0)], c); k.box(c2, (w / 2 + .02, h - l * .55, .02), (w * .4, w * .4, .03), (0, 0, PI / 4), b=0); k.ball(0xd9b04a, (0, h + .02, 0), .032, 0)
def well(k, p, roofk='shingle'):
    with k.at(p):
        for j in range(3): [k.box(mix(STONE, STONE2, k.R()), (math.sin(a) * .25, j * .1, math.cos(a) * .25), (.18, .105, .1), (0, a, 0), b=.02) for a in [(i + j * .5) / 9 * TAU for i in range(9)]]
        k.cyl(0x2f5d78, (0, .16, 0), .2, .01, 9); [k.box(WOOD, (s * .27, .2, 0), (.06, .62, .06)) for s in (1, -1)]; k.rod(WOOD2, (-.3, .62, 0), (.3, .62, 0), .03, 6); k.rod(0xd9c79a, (0, .62, 0), (0, .36, 0), .01, 3); k.cyl(WOOD, (0, .28, 0), .05, .09, 7, 1.2); roof(k, roofk, (0, .8, 0), .5, .46, .24, .07)
def haystack(k, p, s=1.):
    with k.at(p, k.R(0, 6), s): k.cyl(STRAW, (0, 0, 0), .3, .26, 9, 1.06); k.cone(STRAW, (0, .25, 0), .34, .34, 9); [k.rod(STRAW2, (math.cos(a) * .3, 0, math.sin(a) * .3), (math.cos(a + .2) * .32, .3, math.sin(a + .2) * .32), .025, 4) for a in [i / 9 * TAU for i in range(9)]]; k.rod(WOOD, (0, .5, 0), (0, .74, 0), .018, 4)
def path(k, p, w, d, n=8, c=STONE2):
    for _ in range(n): k.cyl(mix(c, STONE3, k.R(0, .5)), (p[0] + k.R(-.45, .45) * w, 0, p[2] + k.R(-.45, .45) * d), k.R(.07, .13), .035, 6, .9, (0, k.R(0, 3), 0), sq=k.R(.7, 1))
def yard(k, w, d, c=EARTH, n=26):
    """Getretener Boden unter dem Gebäude: unregelmäßiger flacher Fleck"""
    P = []; 
    for i in range(n): a = i / n * TAU; q = k.R(.9, 1.04); x, z = math.cos(a), math.sin(a); m = max(abs(x) / (w / 2), abs(z) / (d / 2)) ** -1; e = (m * .75 + .25 * min(w, d) / 2) * q; P.append((x * e, z * e))
    R = [1.03, .97, .8, .62, .44, .24]; V = [(x * f * (1 + (k.R(-.05, .05) if 0 < j else 0)), [-.02, .03, .036, .04, .042, .044][j], z * f * (1 + (k.R(-.05, .05) if 0 < j else 0))) for j, f in enumerate(R) for x, z in P] + [(0, .045, 0)]      # Ringe, damit die Schatten fein bleiben
    for j in range(len(R)):
        q = [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) if j < len(R) - 1 else (j * n + i, len(V) - 1, j * n + (i + 1) % n) for i in range(n)]; A, B, C_ = (V[q[0][m]] for m in (0, 1, 2)); up = (B[2] - A[2]) * (C_[0] - A[0]) - (B[0] - A[0]) * (C_[2] - A[2]); idx = sorted({i for f in q for i in f}); mp = {a: b for b, a in enumerate(idx)}
        k.add([V[i] for i in idx], [tuple(mp[i] for i in (f if up > 0 else reversed(f))) for f in q], mix(c, tint(c, 1.13), min(1, j / 2)), jit=.045)
    for x, z in P:
        u = k.r.random()
        if u < .3: k.rock(mix(STONE, c, .4), (x * .95, 0, z * .95), k.R(.03, .07), 7)
        elif u < .8: tuft(k, (x * .99, 0, z * .99), k.R(.7, 1.2))
def tuft(k, p, s=1.):
    for i in range(5): a = i * 1.26 + k.R(0, .6); b = (p[0] + math.cos(a) * .03 * s, p[1], p[2] + math.sin(a) * .03 * s); e = (p[0] + math.cos(a) * .09 * s, p[1] + .15 * s * k.R(.7, 1.2), p[2] + math.sin(a) * .09 * s); w = .02 * s; k.add([(b[0] - math.sin(a) * w, b[1], b[2] + math.cos(a) * w), (b[0] + math.sin(a) * w, b[1], b[2] - math.cos(a) * w), e], [(0, 1, 2), (2, 1, 0)], mix(GRASS, LEAF2, k.R()))
def tree(k, p, s=1., kind='oak', c=None):
    with k.at(p, k.R(0, 6), s):
        if kind == 'olive': k.tube(BARK, [(0, 0, 0), (.05, .25, .02), (-.03, .45, 0)], [.08, .06, .05]); [k.blob(mix(0x8fa06a, 0x6f8550, k.R()), (k.R(-.2, .2), .62 + k.R(0, .2), k.R(-.2, .2)), (k.R(.16, .24), k.R(.12, .18), k.R(.16, .24)), 1, .15) for _ in range(6)]
        elif kind == 'cypress': k.rod(BARK, (0, 0, 0), (0, .2, 0), .05, 6); [k.cone(mix(0x3f6b3a, 0x4f8044, k.R()), (0, .12 + i * .24, 0), .2 * (1 - i * .16), .46, 8, ph=i) for i in range(5)]
        elif kind == 'apple': k.tube(BARK, [(0, 0, 0), (.03, .3, 0), (0, .5, .03)], [.07, .05, .04]); [k.blob(mix(c or LEAF, LEAF2, k.R()), (k.R(-.2, .2), .66 + k.R(0, .22), k.R(-.2, .2)), (k.R(.18, .26), k.R(.15, .2), k.R(.18, .26)), 1, .13) for _ in range(6)]; [k.ball(0xd0342c, (math.cos(a) * .3, .62 + k.R(0, .25), math.sin(a) * .3), .04, 0) for a in [k.R(0, TAU) for _ in range(8)]]
        else: k.rod(BARK, (0, 0, 0), (0, .5, 0), .07, 6, .7); [k.blob(mix(c or LEAF, LEAF2, k.R()), (k.R(-.2, .2), .7 + k.R(0, .3), k.R(-.2, .2)), (k.R(.2, .3), k.R(.18, .26), k.R(.2, .3)), 1, .13) for _ in range(6)]
