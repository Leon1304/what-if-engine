# Bauwerke, Felsen und Tiere der Karten Oasen (ob_), Kirschblütental (bb_), Alte Kaiserstraße (eb_) und Vulkanebene (lb_). Grundrisse stehen in js/maps_b.js (FOOT), eine Zelle = 1,5.
# Vorderseite +z, Fundamente reichen unter y 0, weil der Boden uneben ist. Alles neutral, ohne Spielerfarbe. fire = Laterne, Glut oder Austritt des Geysirs.
from common import *
from sea import fq, lift, body_, paws, bridge_s0, bridge_p0
SAND, SAND2, SAND3, SHADE = 0xd8a873, 0xe6c090, 0xc08c5a, 0x8a5f3c
ROT, ROT2, ZIEG, ZIEG2, PUTZ = 0xc23a2a, 0x9c2a22, 0x4a5560, 0x5c6874, 0xefe6d4
MARM, MARM2, MARM3, PFANNE, PFANNE2, MOOS = 0xd6ccb6, 0xe6dfcd, 0xb4a88e, 0xb8623c, 0xcf7a4e, 0x7f9a52
BASA, BASA2, BASA3, GLUT, ASCHE = 0x4a4446, 0x5e5654, 0x383336, 0xff6a1c, 0x7a706c
def quader(k, p, w, h, d, c=SAND, c2=SAND2, ry=0, bh=.3, weg=0., seed_=0):
    """Mauer aus einzelnen Quadern im Verband; weg = wie weit die Krone abgebröckelt ist (0 bis 1)"""
    with k.at(p, ry):
        n = max(1, round(h / bh)); bh = h / n; k.box(tint(c, .72), (0, -.4, 0), (w * .96, h * (1 - weg * .8) + .36, d * .84), b=0)
        for j in range(n):
            x = -w / 2; q = j % 2
            while x < w / 2 - .02:
                l = min(k.R(.34, .62) * (.55 if q else 1), w / 2 - x); q = 0
                if l < .1: break
                top = (j + 1) / n; edge = abs(x + l / 2) / (w / 2)
                if weg and top > 1 - weg * (.35 + .65 * edge) + k.R(-.06, .1): x += l; continue
                k.box(mix(c, c2, k.R()), (x + l / 2, j * bh, k.R(-.012, .012)), (l - .022, bh - .02, d + k.R(-.02, .02)), b=.018); x += l
def saeule(k, p, r, h, c=MARM, c2=MARM2, bruch=False, cap=True, tr=5):
    """Säule aus Trommeln mit Basis und Kapitell, auf Wunsch abgebrochen"""
    with k.at(p):
        k.box(c, (0, -.5, 0), (r * 2.9, .62, r * 2.9), b=.02); k.cyl(c2, (0, .12, 0), r * 1.3, .09, 12, .9)
        for i in range(tr): y = .2 + i * (h - .4) / tr; k.cyl(mix(c, c2, k.R()), (k.R(-.012, .012), y, k.R(-.012, .012)), r * (1 - i * .025), (h - .4) / tr - .014, 12, .985, (0, k.R(0, 1), 0))
        if bruch: k.rock(c, (0, h - .28, 0), (r * .9, .2, r * .85), 9)
        elif cap: k.cyl(c2, (0, h - .2, 0), r * .95, .1, 12, 1.3); k.box(c2, (0, h - .1, 0), (r * 2.7, .1, r * 2.7), b=.02)
def schutt(k, n, rx, rz, c, c2, s=(.07, .2), p=(0, 0)): [k.rock(mix(c, c2, k.R()), (p[0] + k.R(-rx, rx), -.04, p[1] + k.R(-rz, rz)), k.R(*s), 9) for _ in range(n)]
def wehe(k, L, c=0xdfbb82):
    """Angewehter Sand, flach auslaufend"""
    for x, z, rx, h, rz in L: k.blob(c, (x, -.06, z), (rx, h, rz), 2, .05); k.blob(tint(c, 1.05), (x + rx * .2, -.05, z + rz * .15), (rx * .6, h * 1.12, rz * .55), 1, .06)
# ---------- Oasen
def schicht(k, p, rx, rz, h, n=8, c=(SAND3, SAND, SAND2, 0xb87a4c), lean=(0, 0), top=.7):
    """Geschichteter Sandstein: Bänke mit wechselnder Farbe und ausgewaschenen Fugen"""
    y = -.5; H = h + .5
    for i in range(n):
        f = i / (n - 1); w = 1 - (1 - top) * f + .1 * math.sin(i * 2.3) - (.12 if i % 3 == 1 else 0); d = H / n * k.R(.9, 1.1); k.cyl(mix(c[i % 4], c[(i + 1) % 4], k.R(0, .5)), (p[0] + lean[0] * f + k.R(-.05, .05), y, p[1] + lean[1] * f + k.R(-.05, .05)), rx * w, d + .03, 11, k.R(.93, 1.02), (0, k.R(0, 6), 0), b=0, jit=.05, sq=rz / rx); y += H / n
def ob_arch(k):                                                         # Felsbogen 7,5 × 3, in der Mitte 4,5 frei
    k.ao = .8; schicht(k, (-3.0, 0), .82, 1.25, 3.1, 9, lean=(.3, 0)); schicht(k, (3.02, .05), .8, 1.2, 2.9, 9, lean=(-.35, 0))
    A = [(-2.75, 3.0, .92), (-2.15, 3.75, .9), (-1.3, 4.3, .8), (-.4, 4.55, .72), (.5, 4.5, .68), (1.4, 4.2, .74), (2.2, 3.6, .84), (2.8, 2.85, .88)]
    for i in range(len(A) - 1):
        (x0, y0, r0), (x1, y1, r1) = A[i], A[i + 1]
        for j, (o, q, c) in enumerate(((-.36, .92, SAND3), (.0, 1.0, SAND), (.34, .86, SAND2))): a = math.atan2(y1 - y0, x1 - x0); k.box(mix(c, SAND, k.R(0, .4)), ((x0 + x1) / 2 - math.sin(a) * o, (y0 + y1) / 2 + math.cos(a) * o - .19, k.R(-.05, .05)), (math.hypot(x1 - x0, y1 - y0) * 1.22, .4, (r0 + r1) * q), (0, k.R(-.05, .05), a), b=.09)
    [k.rock(mix(SAND, SAND2, k.R()), (x, y, z), (a, b, a), 12) for x, y, z, a, b in ((-2.6, 3.5, .1, .7, .5), (2.7, 3.3, -.1, .62, .5), (.1, 4.8, 0, .7, .26), (-1.2, 4.55, .1, .5, .24))]
    schutt(k, 9, .7, 1.3, SAND3, SAND2, (.12, .3), (-3.1, .1)); schutt(k, 9, .6, 1.3, SAND3, SAND2, (.12, .3), (3.1, 0)); wehe(k, [(-3.1, 1.15, .8, .3, .5), (3.2, -1.1, .7, .26, .5)]); [tuft(k, (x, 0, z), 1.1) for x, z in ((-2.4, 1.1), (3.5, 1.1), (-3.4, -1.2))]
def ob_ruin(k):                                                         # Halb verwehter Tempel 6 × 4,5
    k.ao = .8; k.box(tint(SAND, .92), (0, -.5, 0), (5.7, .62, 4.2), b=.03); k.box(SAND2, (0, .1, -.1), (5.2, .1, 3.7), b=.02)
    for i in range(9): [k.box(mix(SAND, SAND2, k.R()), (-2.3 + i * .575, .19, -1.4 + j * .62), (.555, .03 + k.R(0, .02), .6), b=0) for j in range(5) if (i * 3 + j) % 7]
    quader(k, (0, .18, -1.75), 4.9, 2.5, .42, weg=.55); quader(k, (-2.3, .18, -.35), 2.7, 2.1, .4, ry=PI / 2, weg=.75); quader(k, (2.32, .18, -.9), 1.6, 1.5, .4, ry=PI / 2, weg=.8)
    for x, h, b in ((-1.85, 2.3, 0), (-.65, 2.3, 0), (.65, 1.35, 1), (1.85, 2.05, 1)): saeule(k, (x, .18, 1.25), .2, h, SAND, SAND2, b)
    k.box(SAND2, (-1.25, 2.48, 1.25), (1.75, .26, .52), b=.03); k.box(SAND, (-1.25, 2.74, 1.25), (1.85, .1, .6), b=.02); [k.box(0x3f8a92, (-1.95 + i * .23, 2.55, 1.515), (.13, .13, .012), b=0) for i in range(7)]
    with k.at((1.1, .28, .35), .5, 1, 0, PI / 2 - .05): [k.cyl(mix(SAND, SAND2, k.R()), (0, i * .42, 0), .19, .4, 12, .98) for i in range(3)]
    k.box(SHADE, (0, .18, -1.52), (.95, 1.5, .06), b=0); k.box(SAND2, (0, 1.68, -1.5), (1.3, .2, .16), b=.02); sundisc(k, (0, 2.0, -1.5), .24, 0, 10, 0xd9a24a)
    with k.at((-1.2, .2, -.9), .3): k.cyl(TERRA, (0, 0, 0), .16, .34, 9, 1.25); k.cyl(0x2a1a12, (0, .33, 0), .15, .015, 9)
    schutt(k, 16, 2.4, 1.6, SAND3, SAND2, (.08, .22)); wehe(k, [(2.2, .9, 1.0, .75, 1.1), (-2.5, -1.4, .8, .6, .8), (1.2, -1.2, 1.2, .5, .6), (-2.1, 1.75, .9, .3, .45)])
def ob_colossus(k):                                                     # Kopf und Schulter eines versunkenen Standbilds 3 × 3
    k.ao = .8; c, d = SAND, tint(SAND, .85)
    with k.at((0, -.25, -.1), .0, 1, -.16, .1):
        k.blob(c, (0, .1, -.25), (1.25, .62, .75), 2, .05); k.cyl(c, (0, .35, -.15), .42, .5, 10, .95)
        k.blob(c, (0, 1.5, .02), (.62, .86, .6), 2, .02); k.box(c, (0, .86, .32), (.62, .34, .3), b=.12)                            # Gesicht mit Kinn
        k.beam(SAND2, (0, 1.72, .56), (0, 1.38, .72), .15, .12, .03); k.box(d, (0, 1.12, .56), (.32, .035, .07), b=0); k.box(SAND2, (0, 1.06, .57), (.27, .06, .08), b=.02); k.box(SAND2, (0, 1.16, .57), (.3, .05, .07), b=.02)
        for s in (1, -1): k.box(SAND2, (s * .24, 1.7, .5), (.3, .06, .1), (0, s * .3, 0), b=.02); k.blob(d, (s * .24, 1.58, .5), (.12, .06, .08), 1, 0); k.blob(SAND2, (s * .24, 1.58, .53), (.08, .035, .06), 0, 0); k.box(c, (s * .62, 1.3, .02), (.1, .4, .2), b=.03)
        for i in range(7):                                              # Kopftuch in Falten, seitlich herabfallend
            for s in (1, -1): a = .25 + i * .13; k.box(mix(0xc78a4a, SAND2, i % 2), (s * (.5 + i * .055), .62 + i * .03, .12 - i * .11), (.13, 1.5 - i * .08, .16), (0, s * a, -s * .13), b=.02)
        k.blob(0xc78a4a, (0, 2.08, -.1), (.72, .42, .68), 2, .02); k.box(0xd9a24a, (0, 1.92, .28), (1.1, .15, .5), b=.05); k.ball(0x3f8a92, (0, 2.08, .52), (.08, .13, .06), 1); k.beam(0xd9a24a, (0, 2.08, .5), (0, 2.42, .56), .07, .06, .01)
        [k.box(d, (x, y, z), (.02, l, .02), (0, 0, a), b=0) for x, y, z, l, a in ((-.3, 1.1, .56, .3, .5), (.15, 1.8, .58, .22, -.6), (.42, 1.15, .45, .35, .2))]
    with k.at((1.0, -.05, .85), .7): k.box(SAND2, (0, 0, 0), (.5, .26, .7), b=.07); [k.box(SAND, (-.18 + i * .12, .02, .48), (.105, .17, .36 - abs(i - 1.4) * .05), b=.04) for i in range(4)]      # abgebrochene Hand
    schutt(k, 9, 1.2, 1.2, SAND3, SAND2, (.08, .2)); wehe(k, [(-.8, .5, .8, .42, .7), (.7, -.7, .8, .5, .7), (0, 1.0, .9, .2, .4)])
def ob_pillars(k):                                                      # Zwei Säulen 4,5 × 1,5, dazwischen frei
    k.ao = .8; saeule(k, (-1.5, 0, 0), .27, 3.0, SAND, SAND2, False, True, 7); saeule(k, (1.5, 0, 0), .27, 1.9, SAND, SAND2, True, False, 5)
    for i in range(6): a = i / 6 * TAU; k.box(0x3f8a92 if i % 2 else 0xb8503a, (-1.5 + math.sin(a) * .245, 2.42, math.cos(a) * .245), (.12, .2, .03), (0, a, 0), b=0)
    k.box(SAND2, (-1.5, 3.0, 0), (.95, .24, .62), (0, .06, .02), b=.04); schutt(k, 5, .4, .5, SAND3, SAND2, (.08, .18), (-1.5, 0)); schutt(k, 7, .45, .5, SAND3, SAND2, (.1, .22), (1.55, 0)); wehe(k, [(-1.6, .4, .6, .22, .32), (1.7, -.35, .6, .26, .34)])
# ---------- Kirschblütental
def schwung(k, w, d, y, h, up=.28, c=ZIEG, c2=ZIEG2, over=.5, n=9, p=(0, 0)):
    """Geschwungenes Walmdach: Rippenziegel, aufgebogene Ecken, First mit Reiter"""
    with k.at((p[0], y, p[1])):
        W, D = w / 2 + over, d / 2 + over; rx = max(.12, (w - d) / 2 + .16); P = lambda s, u, f: None
        def pt(side, u, f):                                             # side 0 vorn, 1 rechts, 2 hinten, 3 links; u −1…1 entlang der Traufe, f 0 Traufe … 1 First
            e = (1 - f); q = e ** 1.55; lift_ = up * abs(u) ** 3 * e ** 2
            if side in (0, 2): s = 1 if side == 0 else -1; return (u * (rx + (W - rx) * e), h * (1 - q) * 1.0 + lift_ if f else lift_, s * D * e)
            s = 1 if side == 1 else -1; return (s * (rx + (W - rx) * e), h * (1 - q) + lift_ if f else lift_, u * D * e)
        F = [0, .22, .46, .72, 1.]
        for side in range(4):
            m = n if side in (0, 2) else max(4, round(n * D / W)); out = [(0, .8, 1), (1, .8, 0), (0, .8, -1), (-1, .8, 0)][side]
            for i in range(m):
                a, b = -1 + 2 * i / m, -1 + 2 * (i + 1) / m
                for j in range(4): fq(k, [pt(side, a, F[j]), pt(side, b, F[j]), pt(side, b, F[j + 1]), pt(side, a, F[j + 1])], out, mix(c, c2, k.R()))
                q0, q1 = pt(side, a, 0), pt(side, b, 0); fq(k, [q0, q1, (q1[0] * .97, q1[1] - .09, q1[2] * .97), (q0[0] * .97, q0[1] - .09, q0[2] * .97)], (out[0], .1, out[2]), 0x8a2a22)
                if j and i: k.tube(tint(c, .82), [tuple(v + (0, .012, 0)[z] for z, v in enumerate(pt(side, a, f))) for f in F], .028, 4)
        for sx in (1, -1):
            for sz in (1, -1): k.tube(c2, [(sx * (rx + (W - rx) * (1 - f)), h * (1 - (1 - f) ** 1.55) + up * (1 - f) ** 2 + .03, sz * D * (1 - f)) for f in F], .05, 5); k.ball(GOLD, (sx * (W + .02), up + .04, sz * (D + .02)), .05, 0)
        [fq(k, [(-W * .97, -.09, s * D * .97), (W * .97, -.09, s * D * .97), (W * .6, -.05, 0), (-W * .6, -.05, 0)], (0, -1, 0), 0x7a3a2a) for s in (1, -1)]
        k.rod(c2, (-rx - .1, h + .05, 0), (rx + .1, h + .05, 0), .075, 6); [k.ball(GOLD, (s * (rx + .12), h + .13, 0), .075, 0) for s in (1, -1)]
def laterne(k, p, s=1., rot=False):
    """Steinlaterne mit leuchtendem Fenster"""
    with k.at(p, 0, s):
        A, B = 0x9a968c, 0xb4b0a4; k.cyl(A, (0, -.3, 0), .3, .4, 6, .9); k.cyl(B, (0, .1, 0), .22, .08, 6, .8); k.cyl(A, (0, .18, 0), .1, .55, 8, .88); k.cyl(B, (0, .73, 0), .14, .1, 6, 1.75)
        k.box(GLOW, (0, .84, 0), (.2, .2, .2), m='g'); [k.box(A, (x * .125, .83, z * .125), (.05, .23, .05), b=0) for x in (1, -1) for z in (1, -1)]; k.cyl(A, (0, 1.05, 0), .34, .17, 6, .32); [k.cone(B, (math.sin(a) * .3, 1.05, math.cos(a) * .3), .035, .12, 4) for a in [(i + .5) / 6 * TAU for i in range(6)]]; k.ball(B, (0, 1.28, 0), (.07, .1, .07), 1)
        k.blob(MOOS, (.06, 1.16, .05), (.17, .045, .15), 0, .15); k.blob(MOOS, (-.13, .1, .1), (.12, .05, .1), 0, .15); k.mark('fire', (0, .95, 0))
def bb_lantern(k): k.ao = .7; laterne(k, (0, 0, 0), 1.12); [k.rock(0x9a968c, (x, -.03, z), r, 8) for x, z, r in ((.42, .2, .1), (-.36, .34, .13), (-.44, -.2, .09))]; tuft(k, (.35, 0, -.28), 1.0); tuft(k, (-.12, 0, .45), .8)
def bb_shrine(k):                                                       # Schrein 4,5 × 4,5 auf Pfählen, geschwungenes Dach
    k.ao = .75; k.box(0x9d978a, (0, -.5, 0), (4.1, .68, 4.1), b=.04); [k.box(mix(0x9d978a, 0xc0baac, k.R()), (-1.75 + i * .5, .12, s * 1.9), (.47, .1, .4), b=.02) for i in range(8) for s in (1, -1)]; [k.box(mix(0x9d978a, 0xc0baac, k.R()), (s * 1.9, .12, -1.3 + i * .52), (.4, .1, .49), b=.02) for i in range(6) for s in (1, -1)]
    for i in range(3): k.box(mix(0xa8a294, 0xc4beb0, i * .4), (0, -.1 + i * .16, 1.98 - i * .22), (1.5, .28, .3), b=.02)
    k.box(0x7a4a30, (0, .42, -.1), (3.1, .12, 2.7), b=.02); [k.box(mix(0xa87848, 0xb98a58, k.R()), (-1.44 + i * .36, .54, -.1), (.345, .03, 2.7), b=0) for i in range(9)]
    for x in (-1.35, -.48, .48, 1.35):
        for z in (-1.25, 1.05): k.rod(ROT, (x, .16, z), (x, 2.0, z), .085, 8); k.cyl(0x3a3432, (x, .18, z), .11, .1, 8); k.cyl(GOLD, (x, 1.66, z), .092, .04, 8)
    [k.beam(ROT2, (-1.55, y, z), (1.55, y, z), .1, .09, 0) for y, z in ((1.93, 1.05), (1.93, -1.25), (1.72, 1.05))]; [k.beam(ROT2, (x, 1.93, -1.35), (x, 1.93, 1.15), .1, .09, 0) for x in (-1.35, 1.35)]
    k.box(PUTZ, (0, .56, -.35), (2.5, 1.4, 1.7), b=0); [k.box(0x6a3a2a, (x, .56, .51), (.07, 1.4, .05), b=0) for x in (-1.2, -.5, .5, 1.2)]; k.box(0x2a1a16, (0, .6, .5), (.9, 1.2, .03), b=0)
    [[k.box(0x6a3a2a, (s * .85, .7 + j * .28, .515), (.6, .025, .03), b=0) for j in range(5)] + [k.box(0x6a3a2a, (s * (.65 + i * .2), .66, .515), (.025, 1.2, .03), b=0) for i in range(3)] for s in (1, -1)]
    for s in (1, -1): k.beam(ROT2, (s * 1.5, .92, 1.08), (s * .55, .92, 1.08), .05, .05, 0); [k.box(ROT, (s * (.6 + i * .22), .56, 1.08), (.045, .36, .045), b=0) for i in range(5)]; k.beam(ROT2, (s * 1.48, .92, 1.08), (s * 1.48, .92, -1.3), .05, .05, 0); [k.box(ROT, (s * 1.48, .56, 1.0 - i * .3), (.045, .36, .045), b=0) for i in range(8)]
    schwung(k, 3.0, 2.5, 2.05, 1.15, .3); k.rope = None; X = [-1.0 + i * .25 for i in range(9)]; k.tube(ROPE, [(x, 1.62 - .12 * (1 - x * x), 1.17) for x in X], .05, 6)      # Strohseil mit Papierstreifen
    for x in (-.7, -.25, .25, .7): [k.box(0xfaf6ea, (x + (.03 if j % 2 else -.03), 1.38 - j * .09 - .12 * (1 - x * x) + .1, 1.2), (.08, .09, .012), b=0) for j in range(3)]
    for s in (1, -1): k.rod(0x3a3432, (s * .98, 1.9, 1.14), (s * .98, 1.62, 1.14), .01, 3); k.ball(0xe8452c, (s * .98, 1.48, 1.14), (.12, .16, .12), 1, m='g'); k.cyl(0x3a3432, (s * .98, 1.6, 1.14), .06, .03, 7); k.cyl(0x3a3432, (s * .98, 1.31, 1.14), .06, .03, 7)
    k.mark('fire', (0, 1.5, 1.2)); laterne(k, (1.72, .2, 1.72), .72); laterne(k, (-1.72, .2, 1.72), .72)
    k.box(0x7a5532, (0, .2, 1.42), (.7, .3, .28), b=.02); [k.box(0x4a3322, (-.27 + i * .135, .49, 1.42), (.04, .04, .28), b=0) for i in range(5)]
    [k.blob(MOOS, (x, .2, z), (.22, .05, .18), 0, .2) for x, z in ((-1.8, -1.5), (1.85, -.6), (-1.9, .4))]; [k.ball(0xffc4d6, (k.R(-2, 2), .23, k.R(1.5, 2.0)), .025, 0) for _ in range(16)]
def bb_torii(k):                                                        # Rotes Tor 6 × 1,5; die Pfosten stehen in der äußeren Zelle, dazwischen frei
    k.ao = .7
    for s in (1, -1): k.cyl(0x3a3432, (s * 2.0, -.4, 0), .27, .75, 10, .94); k.rod(ROT, (s * 2.05, .3, 0), (s * 1.84, 3.3, 0), .18, 10, .86); k.cyl(0x9d978a, (s * 2.0, -.3, 0), .42, .42, 8, .9); [k.rock(0x9a968c, (s * 2.3 + k.R(-.3, .3), -.03, k.R(-.4, .4)), k.R(.07, .13), 8) for _ in range(3)]; tuft(k, (s * 2.42, 0, .3), .9)
    k.box(ROT, (0, 2.62, 0), (4.9, .2, .17), b=.02); [k.box(ROT2, (s * 1.88, 2.56, 0), (.44, .32, .24), b=.02) for s in (1, -1)]; k.box(ROT2, (0, 2.8, 0), (.3, .5, .14), b=0); k.box(0x2c3a54, (0, 2.84, .09), (.34, .44, .05), b=.01); k.box(GOLD, (0, 2.9, .12), (.2, .3, .012), b=0); [k.box(0x2c3a54, (0, 2.94 + j * .09, .128), (.12, .03, .008), b=0) for j in range(3)]
    N = 10; Y = lambda u: 3.32 + .26 * abs(u) ** 2.4; [k.beam(ROT, (3.0 * a * .97, Y(a), 0), (3.0 * b * .97, Y(b), 0), .24, .2, 0) for a, b in [(-1 + 2 * i / N, -1 + 2 * (i + 1) / N) for i in range(N)]]; [k.beam(0x2e2a2c, (3.0 * a, Y(a) + .17, 0), (3.0 * b, Y(b) + .17, 0), .36, .12, 0) for a, b in [(-1 + 2 * i / N, -1 + 2 * (i + 1) / N) for i in range(N)]]
def bb_ruin(k):                                                         # Verfallener Stufenturm 3 × 3, von Moos überzogen
    k.ao = .8; A, B = 0x8f8c82, 0xb2aea2
    for i, (w, h) in enumerate(((2.5, .5), (1.95, .62), (1.55, .6))): y = [-.3, .3, 1.0][i]; quader(k, (0, y, 0), w * .8, h + .1, w * .8, A, B, 0, .22); k.box(B, (.02 * i, y + h + .05, 0), (w, .1, w), (0, .03 * i, 0), b=.03); [k.cone(A, (sx * w * .47, y + h + .13, sz * w * .47), .07, .14, 4) for sx in (1, -1) for sz in (1, -1) if (sx, sz, i) not in ((1, 1, 1), (-1, 1, 2))]
    k.box(0x241f1c, (0, .42, .8), (.4, .5, .04), b=0); k.cyl(B, (.05, 1.7, 0), .34, .3, 8, .8); k.rock(A, (.1, 1.95, .05), (.26, .24, .24), 9)
    with k.at((.95, 0, .95), .6, 1, .9): [k.cyl(mix(A, B, .5), (0, i * .15, 0), .2 - i * .03, .13, 8, .92) for i in range(5)]
    [k.blob(MOOS, p, r, 1, .12) for p, r in (((-.5, .92, .6), (.42, .08, .3)), ((.4, 1.68, -.3), (.36, .07, .34)), ((.7, .24, -.8), (.4, .1, .3)), ((-1.0, .02, -.7), (.35, .16, .4)))]; schutt(k, 9, 1.25, 1.25, A, B, (.07, .17)); [tuft(k, (x, 0, z), 1.1) for x, z in ((-1.2, .9), (1.25, -.2), (.2, 1.3))]
def rot_seg(k):                                                         # Rotes Brückensegment: wie das Holzsegment, dazu lackiertes Geländer mit schwarzen Kappen
    for i in range(6): a, b = k.R(-.03, 0), k.R(-.03, 0); k.box(mix(0xa06a42, 0xb8825a, k.R()), (-.625 + i * .25, -.06, (a - b) / 2), (.238, .06, 3 + a + b), b=.012)
    [k.box(ROT2, (0, -.2, z), (1.5, .145, .12), b=0) for z in (-1.28, -.45, .45, 1.28)]
    for s in (1, -1):
        for x in (-.375, .375): k.box(ROT, (x, -.2, s * 1.42), (.1, .76, .1), b=.015); k.cyl(0x2e2a2c, (x, .56, s * 1.42), .075, .05, 6); k.ball(GOLD, (x, .655, s * 1.42), (.05, .065, .05), 0)
        k.box(ROT, (0, .43, s * 1.42), (1.5, .065, .085), b=0); k.box(ROT, (0, .2, s * 1.42), (1.5, .05, .05), b=0); k.box(ROT2, (0, -.02, s * 1.45), (1.5, .1, .06), b=0); [k.box(ROT2, (x, .02, s * 1.42), (.035, .42, .035), b=0) for x in (-.6, -.15, 0, .15, .6)]
def rot_pier(k):                                                        # Joch dazu
    k.box(ROT2, (0, -.3, 0), (.24, .18, 2.8), b=.02); [k.box(0x2e2a2c, (0, -.305, z), (.26, .19, .05), b=0) for z in (-1.22, 1.22)]
    for z in (-1.22, 0, 1.22): k.rod(ROT, (0, -1.6, z * 1.06), (0, -.28, z), .115, 8, .9); k.cyl(0x8c877c, (0, -2.5, z * 1.07), .22, 1.0, 8, .8)
    [k.box(ROT, (s * .1, -1.0, 0), (.05, .11, 2.75), b=0) for s in (1, -1)]
# ---------- Alte Kaiserstraße
def eb_aque(k):                                                         # Pfeiler des Aquädukts, y 0 = höchster Boden der Reihe, Fundament tief; Bogenansatz bei 2,7, Rinne bei 4,1
    k.ao = .8; quader(k, (0, -1.6, 0), 1.2, 4.3, 1.24, MARM3, MARM, 0, .3); k.box(MARM, (0, .1, 0), (1.42, .18, 1.46), b=.03); k.box(MARM2, (0, 2.62, 0), (1.46, .16, 1.48), b=.03); k.box(MARM3, (0, -1.7, 0), (1.44, 1.8, 1.48), b=.02)
    quader(k, (0, 2.78, 0), 1.0, 1.05, 1.1, MARM3, MARM, 0, .26); [k.blob(MOOS, p, r, 0, .15) for p, r in (((.4, .28, .62), (.24, .08, .12)), ((-.5, 2.76, .55), (.3, .07, .2)), ((.62, 1.2, -.2), (.06, .3, .22)))]; [tuft(k, (x, .02, z), .9) for x, z in ((.62, .62), (-.7, -.3))]
def eb_arch(k):                                                         # Joch von Pfeilermitte zu Pfeilermitte (4,5 entlang +x): Bogen aus Keilsteinen, Zwickel, Rinne mit Wasserresten
    k.ao = .75; c, R0, n = 2.25, 1.6, 11
    for i in range(n):
        a, b = PI - i / n * PI, PI - (i + 1) / n * PI; m = (a + b) / 2; r1 = R0 + (.42 if i == n // 2 else .34); y0 = 2.72; P = [(c + math.cos(q) * r * 1.0, y0 + math.sin(q) * r * .68) for q, r in ((a, R0), (b, R0), (b, r1), (a, r1))]; cc = mix(MARM, MARM2, k.R())
        for z, o in ((.53, 1), (-.53, -1)): fq(k, [(x, y, z) for x, y in P], (0, 0, o), cc)
        fq(k, [(P[0][0], P[0][1], .53), (P[1][0], P[1][1], .53), (P[1][0], P[1][1], -.53), (P[0][0], P[0][1], -.53)], (-math.cos(m), -math.sin(m), 0), tint(MARM3, .85))
        T1 = 4.12
        for z, o in ((.49, 1), (-.49, -1)): fq(k, [(P[3][0], P[3][1], z), (P[2][0], P[2][1], z), (P[2][0], T1, z), (P[3][0], T1, z)], (0, 0, o), mix(MARM3, MARM, k.R()))
    k.box(MARM2, (c, 4.05, 0), (4.5, .12, 1.3), b=0); k.box(MARM3, (c, 4.17, 0), (4.5, .06, .7), b=0); [[k.box(mix(MARM, MARM2, k.R()), (.28 + i * .5625 - .0, 4.17, s * .47), (.55, .34 + (k.R(-.12, 0) if i % 3 == 1 else 0), .22), b=.015) for i in range(8)] for s in (1, -1)]; k.box(0x5f9aa0, (c, 4.22, 0), (4.5, .05, .68), b=0); [k.blob(MOOS, (x, 4.5, s * .47), (.3, .06, .13), 0, .15) for x, s in ((.8, 1), (3.1, -1), (2.2, 1))]
    [k.beam(0x6d8a48, (x, 4.1, s * .67), (x + .05, 4.1 - l, s * .68), .07, .03, 0) for x, s, l in ((1.1, 1, .5), (1.25, 1, .8), (3.3, 1, .6), (2.6, -1, .7), (2.75, -1, .4))]
def eb_stub(k):                                                         # Abgebrochener Bogenansatz entlang +x
    k.ao = .8; c, R0, n = 2.25, 1.6, 11
    for i in range(3 + 1): a = PI - (i + .5) / n * PI; k.box(mix(MARM, MARM2, k.R()), (c + math.cos(a) * (R0 + .17), 2.72 + math.sin(a) * (R0 + .17) * .68 - .17, k.R(-.03, .03)), (.34, .4, 1.06 - i * .05), (0, 0, a - PI / 2 + .0), b=.03)
    quader(k, (.62, 3.3, 0), .5, .8, .96, MARM3, MARM, 0, .26, .5); k.box(MARM2, (.45, 4.05, 0), (.9, .12, 1.26), (0, .03, 0), b=.02); [k.box(MARM, (.3, 4.17, s * .47), (.55, .3, .22), b=.02) for s in (1, -1)]; [k.rock(mix(MARM3, MARM2, k.R()), (k.R(1.0, 2.2), -.05, k.R(-.6, .6)), k.R(.09, .2), 9) for _ in range(5)]
def eb_mile(k):                                                         # Meilenstein 1 × 1 mit Kranz und Schrift
    k.ao = .7; k.box(MARM3, (0, -.4, 0), (.78, .58, .7), b=.03); k.cyl(MARM, (0, .18, 0), .24, 1.35, 12, .94, (0, 0, .03)); k.cyl(MARM2, (-.04, 1.5, 0), .27, .1, 12, .95); k.cone(MARM, (-.045, 1.6, 0), .2, .12, 10); [k.box(0x6a5f4c, (-.012 - j * .004 + k.R(-.02, .02), 1.22 - j * .11, .232), (.2 - (j % 2) * .06, .028, .02), b=0) for j in range(5)]
    for i in range(9): a = -.95 + i * .24; k.ball(0xa8843a, (math.sin(a) * .13 - .02, 1.38 - (1 - math.cos(a)) * .13 + .01, .236), (.03, .045, .02), 0)
    k.blob(MOOS, (.14, .2, .16), (.16, .05, .12), 0, .15); k.rock(0xa89f8c, (.45, -.03, .3), .12, 8); tuft(k, (-.42, 0, .3), 1.0); tuft(k, (.35, 0, -.35), .8)
def dachrest(k, w, d, y, h, weg, c=PFANNE, c2=PFANNE2):
    """Satteldach mit First entlang x: Sparren überall, Pfannen nur dort, wo das Dach noch hält (weg(x −1…1, seite) → offen?)"""
    n = max(4, round(w / .3)); k.rod(WOOD2, (-w / 2, y + h, 0), (w / 2, y + h, 0), .05, 5); L = math.hypot(d / 2, h); a = math.atan2(h, d / 2)
    for s in (1, -1):
        [k.beam(mix(WOOD, DARK, k.R()), (-w / 2 + w * i / (n // 2 + 1), y - .02, s * d / 2), (-w / 2 + w * i / (n // 2 + 1), y + h, 0), .06, .07, 0) for i in range(n // 2 + 2)]
        for i in range(n):
            x = -w / 2 + (i + .5) * w / n
            for j in range(5):
                f = (j + .5) / 5
                if weg(x / (w / 2), s) and k.R() < (1.1 - .5 * f if weg(x / (w / 2), s) else 0): continue
                k.box(mix(c, c2, k.R()), (x, y + h * (1 - f) + .02 + .03 * (4 - j) / 4, s * d / 2 * f * 1.12), (w / n - .02, .05, L / 5 * 1.25), (s * a, 0, k.R(-.03, .03)), b=0)
def eb_house(k):                                                        # Verlassenes Haus 3 × 3: Putz abgeplatzt, Dach halb eingestürzt, Efeu
    k.ao = .8; k.box(MARM3, (0, -.4, 0), (2.7, .52, 2.5), b=.03)
    for s in (1, -1): quader(k, (0, .1, s * 1.08), 2.5, 1.45, .2, 0xb9a98c, 0xd0c3a6, 0, .24, .18 if s > 0 else .3); quader(k, (s * 1.18, .1, 0), 2.0, 1.45, .2, 0xb9a98c, 0xd0c3a6, PI / 2, .24, .12)
    [k.box(0xe2d6bc, (x, y, 1.19), (w, h, .02), (0, 0, k.R(-.04, .04)), b=0) for x, y, w, h in ((-.85, .3, .62, .8), (.9, .75, .5, .55), (.2, 1.2, .5, .22))]; k.box(0x1f1712, (-.2, .1, 1.17), (.52, 1.05, .05), b=0); [k.box(DARK, (x, .1, 1.2), (.08, 1.1, .07), b=0) for x in (-.5, .1)]; k.box(DARK, (-.2, 1.15, 1.2), (.75, .1, .08), b=0); k.box(WOOD2, (.02, .1, 1.36), (.46, .98, .045), (0, .95, .06), b=0)
    k.box(0x1f1712, (.72, .72, 1.19), (.36, .4, .04), b=0); [k.box(DARK, (.72 + q, .7, 1.21), (.05, .46, .04), b=0) for q in (-.2, 0, .2)]
    [k.add([(s * 1.2, 1.5, .95), (s * 1.2, 1.5, -.95), (s * 1.2, 2.15, 0)], [(0, 1, 2)] if s > 0 else [(0, 2, 1)], 0xc6b896) for s in (1, -1)]; dachrest(k, 2.7, 2.6, 1.48, .85, lambda x, s: x > -.1 if s > 0 else x > .45)
    for i in range(26): t = k.R(); k.blob(mix(0x5f8a3e, 0x86a852, k.R()), (-1.3 + k.R(-.05, .05), t * 1.9, -.5 + k.R(-.55, .75) * (1 - t * .5)), (.06, k.R(.09, .16), k.R(.1, .17)), 0, .2)
    schutt(k, 10, 1.1, .5, 0xb9a98c, PFANNE, (.05, .13), (.5, .5)); [k.box(mix(PFANNE, PFANNE2, k.R()), (k.R(.2, 1.3), .0, k.R(1.2, 1.45)), (.2, .04, .26), (k.R(-.2, .2), k.R(0, 3), 0), b=0) for _ in range(6)]; [tuft(k, (x, 0, z), 1.2) for x, z in ((-1.3, 1.3), (1.4, 1.1), (-.8, 1.42), (1.38, -1.2))]
def eb_barn(k):                                                         # Scheune 4,5 × 3: Bretterwände mit Lücken, offenes Tor, Karrenrad
    k.ao = .8; k.box(MARM3, (0, -.4, 0), (4.1, .5, 2.6), b=.03); [k.box(WOOD, (x, 0, z), (.16, 1.75, .16), b=.02) for x in (-1.95, -.65, .65, 1.95) for z in (-1.15, 1.15)]
    for s in (1, -1):
        for i in range(21):
            x = -1.9 + i * .19
            if s > 0 and abs(x) < .6 or k.R() < .12: continue
            k.box(mix(0x7d6a55, 0xa08a6c, k.R()), (x, .1, s * 1.17), (.17, k.R(1.35, 1.62), .05), (0, 0, k.R(-.025, .025)), b=0)
        for i in range(12):
            if k.R() > .1: k.box(mix(0x7d6a55, 0xa08a6c, k.R()), (s * 1.97, .1, -1.05 + i * .19), (.05, k.R(1.4, 1.62), .17), b=0)
        k.add([(s * 1.95, 1.7, 1.15), (s * 1.95, 1.7, -1.15), (s * 1.95, 2.5, 0)], [(0, 1, 2)] if s > 0 else [(0, 2, 1)], 0x8a7558)
    [k.beam(WOOD, (-2, y, s * 1.2), (2, y, s * 1.2), .07, .05, 0) for y in (.45, 1.65) for s in (1, -1) if y > 1 or s < 0]; k.box(0x1c1510, (0, .1, 1.02), (1.2, 1.5, .04), b=0); k.box(0x8a7558, (.95, .1, 1.42), (.62, 1.4, .06), (0, .5, .05), b=0)
    dachrest(k, 4.3, 2.8, 1.72, .95, lambda x, s: abs(x - .45) < .4 if s > 0 else x < -.4, 0xb09458, 0xc9ae70)
    with k.at((-1.45, .3, 1.32), 0, 1, -.2): [k.beam(WOOD2, (math.cos(a) * .36, math.sin(a) * .36, 0), (math.cos(a + TAU / 10) * .36, math.sin(a + TAU / 10) * .36, 0), .07, .06, 0) for a in [i / 10 * TAU for i in range(10)]]; [k.beam(WOOD, (math.cos(a) * .34, math.sin(a) * .34, 0), (-math.cos(a) * .34, -math.sin(a) * .34, 0), .035, .035, 0) for a in (0, 1.05, 2.1)]; k.cyl(DARK, (0, 0, -.05), .08, .1, 7, 1, (PI / 2, 0, 0))
    hayb(k, (1.5, .1, -.4), .3, .9); [tuft(k, (x, 0, z), 1.25) for x, z in ((-2.05, 1.35), (.7, 1.4), (2.1, -1.3), (2.15, .9), (-.7, 1.42))]
def eb_well(k):                                                         # Brunnen 1 × 1
    k.ao = .75
    for j in range(3): [k.box(mix(MARM3, MARM2, k.R()), (math.sin(a) * .42, -.12 + j * .2, math.cos(a) * .42), (.31, .19, .17), (0, a, 0), b=.02) for a in [(i + j * .5) / 9 * TAU for i in range(9)] if not (j == 2 and a > 5)]
    k.cyl(0x1d2a30, (0, .2, 0), .36, .03, 10); [k.box(WOOD, (s * .5, 0, 0), (.09, 1.35, .09), (0, 0, -s * .03), b=.01) for s in (1, -1)]; k.rod(WOOD2, (-.52, 1.1, 0), (.52, 1.1, 0), .045, 6); k.cyl(ROPE, (-.12, 1.1, 0), .07, .24, 7, 1, (0, 0, -PI / 2)); k.rod(ROPE, (0, 1.05, .06), (0, .62, .06), .012, 4); k.cyl(WOOD, (0, .4, .06), .1, .2, 8, 1.2)
    for s in (1, -1): [k.box(mix(PFANNE, PFANNE2, k.R()), (-.5 + i * .2, 1.4, s * .2), (.19, .045, .46), (s * .55, 0, 0), b=0) for i in range(6) if (i, s) not in ((4, 1), (5, 1), (3, 1))]
    k.blob(MOOS, (.35, .4, .25), (.16, .06, .13), 0, .15); tuft(k, (-.55, 0, .45), 1.); tuft(k, (.55, 0, .4), .8)
def eb_statue(k):                                                       # Standbild eines Kaisers auf Sockel 3 × 3, ein Arm abgebrochen
    k.ao = .75; [k.box(mix(MARM3, MARM2, i * .4), (0, -.4 + i * .3 if i else -.4, 0), (2.5 - i * .5, .55 if i == 0 else .28, 2.5 - i * .5), b=.03) for i in range(3)]; quader(k, (0, .44, 0), 1.15, .85, 1.15, MARM, MARM2, 0, .28); k.box(MARM2, (0, 1.28, 0), (1.35, .13, 1.35), b=.03); k.box(0xb08a4a, (0, .62, .585), (.72, .4, .03), b=.01); [k.box(0x6a5030, (0, .9 - j * .1, .603), (.5 - j * .08, .03, .008), b=0) for j in range(3)]
    c, d = MARM2, 0xc8bfa8
    with k.at((0, 1.4, 0), 0, 1.25):
        for s in (1, -1): k.rod(c, (s * .1, 0, s * .06), (s * .09, .5, 0), .07, 7, 1.2); k.box(d, (s * .1, 0, s * .06 + .05), (.1, .07, .22), b=.02)
        k.cyl(c, (0, .45, 0), .23, .22, 10, .8); [k.box(d, (math.sin(a) * .2, .4, math.cos(a) * .2), (.07, .2, .03), (0, a, 0), b=0) for a in [i / 10 * TAU for i in range(10)]]; k.cyl(c, (0, .64, 0), .17, .42, 10, 1.25); k.box(d, (0, .8, .16), (.26, .2, .06), b=.03); k.blob(c, (0, 1.05, 0), (.25, .08, .14), 1, 0)
        k.cyl(c, (0, 1.06, 0), .06, .1, 7); k.blob(c, (0, 1.27, .01), (.105, .135, .12), 1, 0); [k.ball(0xb08a4a, (math.sin(a) * .11, 1.32, math.cos(a) * .115), (.035, .03, .025), 0) for a in [i / 9 * TAU for i in range(9)] if abs(math.sin(a)) > .1]; k.box(c, (0, 1.23, .12), (.03, .06, .04), b=0)
        k.rod(c, (.23, 1.03, 0), (.42, 1.2, .16), .055, 6); k.rod(c, (.42, 1.2, .16), (.5, 1.5, .24), .045, 6); k.rock(c, (-.27, .95, 0), (.07, .1, .08), 8)
        [k.beam(mix(c, d, i % 2), (-.2 + i * .07, 1.05, -.13), (-.26 + i * .09, .06, -.24 - .03 * (i % 2)), .08, .05, 0) for i in range(6)]
    with k.at((.95, .02, .85), .8, 1, 0, PI / 2): k.cyl(c, (0, 0, 0), .07, .42, 7, .85)
    [k.blob(MOOS, p, r, 0, .15) for p, r in (((-.5, .5, .55), (.22, .06, .15)), ((.4, 1.42, -.4), (.25, .06, .2)), ((-.9, .16, .9), (.3, .06, .2)))]; schutt(k, 6, 1.2, 1.2, MARM3, MARM2, (.06, .14)); [tuft(k, (x, 0, z), 1.1) for x, z in ((1.3, .3), (-1.3, -.5), (-.4, 1.35))]
# ---------- Vulkanebene
def saulen(k, L, c=BASA, c2=BASA2, r=.2):
    """Sechseckige Basaltsäulen, jede mit eigener Höhe und Kopffläche"""
    for x, z, h in L: k.cyl(mix(c, c2, k.R()), (x, -.5, z), r, h + .5, 6, .97, (k.R(-.03, .03), .52, k.R(-.03, .03)), jit=.05); k.cyl(tint(c2, 1.18), (x, h - .01, z), r * .9, .03, 6, .9, (0, .52, 0))
def lb_cone(k):                                                         # Schlackekegel 7,5 × 7,5 mit glühendem Krater, vorn läuft Lava aus
    k.ao = .85; n = 34; R_ = [(3.55, -.4), (3.28, .02), (2.98, .48), (2.7, .9), (2.44, 1.36), (2.2, 1.84), (1.95, 2.3), (1.72, 2.76), (1.48, 3.18), (1.24, 3.58), (1.0, 3.52), (.8, 2.9)]; H = [[k.R(-.05, .05) + .09 * math.sin(i * 1.27 + .25 * j) + .05 * math.sin(i * 2.9) for i in range(n)] for j in range(12)]
    P = lambda j, i: (lambda a, r: (math.sin(a) * r, R_[j][1] + (H[j][i % n] * .8 if j in (8, 9, 10) else 0) - (.5 * max(0, math.cos(a)) ** 6 if j in (8, 9, 10) else 0), math.cos(a) * r))(i / n * TAU, R_[j][0] * (1 + H[j][i % n] * .55))
    for j in range(11):
        for i in range(n): a = (i + .5) / n * TAU; inn = j >= 10; g = .5 + .5 * math.sin(i * 1.27 + .25 * j); c = mix(BASA3, 0x8a4430, k.R(.3, .8)) if j >= 9 else mix(mix(BASA, 0x7a5042, g * (.25 + j * .08)), mix(BASA2, 0x8a7a70, k.R()), k.R(0, .55)); fq(k, [P(j, i), P(j, i + 1), P(j + 1, i + 1), P(j + 1, i)], (math.sin(a) * (-1 if inn else 1), .7, math.cos(a) * (-1 if inn else 1)), c, jit=.07)
    k.cyl(GLUT, (0, 2.85, 0), .86, .08, 14, .95, m='g'); [k.blob(BASA3, (math.sin(a) * r, 2.93, math.cos(a) * r), (k.R(.12, .24), .04, k.R(.1, .2)), 0, .2) for a, r in ((.4, .4), (1.9, .5), (3.2, .3), (4.4, .55), (5.5, .45), (2.6, .6))]
    Z = [(.95, 3.0), (1.3, 3.08), (1.62, 2.75), (2.05, 1.95), (2.55, 1.1), (3.1, .32), (3.6, -.12)]
    for i in range(6): (z0, y0), (z1, y1) = Z[i], Z[i + 1]; w0, w1 = .2 + i * .045, .2 + (i + 1) * .045; o0, o1 = .1 * math.sin(i * 1.3), .1 * math.sin((i + 1) * 1.3); fq(k, [(o0 - w0, y0 + .3, z0), (o0 + w0, y0 + .3, z0), (o1 + w1, y1 + .3, z1), (o1 - w1, y1 + .3, z1)], (0, 1, .6), [0xffa53a, GLUT, 0xff8428][i % 3], 'g'); [k.rock(mix(BASA3, BASA2, k.R()), (o0 * (1 - f) + o1 * f + s * (w0 + .12 + .05 * f), y0 * (1 - f) + y1 * f - .06, z0 * (1 - f) + z1 * f), (.16, .4, .2), 10) for s in (1, -1) for f in (.1, .6)]
    for q in range(90): a = k.R(0, TAU); r = k.R(1.7, 3.6); y = 1.35 + (2.45 - r) * 1.7; s = k.R(.05, .13) if q % 4 else k.R(.18, .34); k.rock(mix(BASA3, [0x8a5442, BASA2, 0x8a7a70][q % 3], k.R()), (math.sin(a) * r, max(-.05, y - s * .3), math.cos(a) * r), s, 9) if abs(math.sin(a) * r) > .55 or math.cos(a) < 0 else None
    k.mark('fire', (0, 3.3, 0))
def lb_geyser(k):                                                       # Sinterbecken 3 × 3 mit türkisem Wasser; aus der Mitte schießt der Geysir
    k.ao = .75; W0, W1 = 0xe6dccb, 0xcdb79a
    for i, (r, y, h) in enumerate(((1.42, -.35, .5), (1.2, .1, .2), (.98, .26, .2))): [k.blob(mix(W0, [0xd99a4a, W1, 0xe9c98a][i], k.R(.1, .7)), (math.sin(a) * r * .84, y + h - .06, math.cos(a) * r * .84), (.3, .1, .24), 0, .12) for a in [(j + i * .4) / 13 * TAU for j in range(13)]]; k.cyl(mix(W0, W1, i * .4), (0, y, 0), r, h, 15, .88, jit=.04)
    k.cyl(0x3fb6b0, (0, .44, 0), .74, .03, 14, .98, m='v'); k.cyl(0x7fd8cc, (0, .455, 0), .5, .025, 12, .96); k.cyl(0x1a5c66, (0, .47, 0), .2, .02, 10); [k.blob(W0, (math.sin(a) * .8, .46, math.cos(a) * .8), (.17, .08, .13), 0, .1) for a in [j / 12 * TAU for j in range(12)]]
    [k.cyl(0x4fbdb4, (math.sin(a) * 1.12, .28, math.cos(a) * 1.12), .15, .025, 8) for a in (.5, 1.9, 3.3, 5.0)]; [k.rock(mix(BASA, BASA2, k.R()), (math.sin(a) * 1.38, -.05, math.cos(a) * 1.38), k.R(.1, .2), 9) for a in (.2, 1.2, 2.5, 3.9, 5.4)]; k.mark('fire', (0, .5, 0))
def lb_spire(k):                                                        # Basaltsäulen 3 × 3
    k.ao = .85; L = []
    for i in range(-3, 4):
        for j in range(-3, 4):
            x, z = i * .345 + (j % 2) * .172, j * .3; d = math.hypot(x, z)
            if d < 1.12: L.append((x, z, max(.12, (3.2 if x < .1 else 2.2) * (1 - (d / 1.3) ** 1.5) + k.R(-.35, .3))))
    saulen(k, L, r=.198); [k.blob(MOOS, (x, h + .02, z), (.15, .05, .13), 0, .1) for x, z, h in L if h < 1.3 and k.R() < .5]
    with k.at((.9, .1, .95), .4, 1, 0, PI / 2 - .1): k.cyl(BASA2, (0, 0, 0), .18, .8, 6, .97)
    schutt(k, 7, 1.25, 1.25, BASA3, BASA2, (.08, .2)); tuft(k, (-1.15, 0, .95), 1.)
def lb_ruin(k):                                                         # Von Lava umflossener Tempel 4,5 × 4,5
    k.ao = .85; A, B = 0x8c7a70, 0xa8968a; k.box(A, (0, -.5, 0), (4.0, .7, 4.0), b=.04); [k.box(mix(A, B, k.R()), (0, .2 + i * .16, 0), (3.5 - i * .4, .16, 3.5 - i * .4), b=.03) for i in range(2)]
    for x, z, h, b in ((-1.2, 1.2, 1.9, 0), (1.2, 1.2, 1.1, 1), (-1.2, -1.2, 1.9, 0), (1.2, -1.2, 1.9, 0), (0, -1.2, 1.9, 0), (-1.2, 0, .8, 1)): saeule(k, (x, .5, z), .2, h, A, B, b)
    k.box(B, (0, 2.38, -1.2), (3.0, .26, .5), b=.03); k.box(B, (-1.2, 2.38, -.1), (.5, .26, 1.6), (.04, 0, 0), b=.03); [k.box(0xb8442c, (-1.25 + i * .28, 2.46, -.945), (.15, .11, .012), b=0) for i in range(10)]
    with k.at((0, .5, -.35)): k.box(BASA2, (0, 0, 0), (.8, .5, .55), b=.03); k.box(B, (0, .5, 0), (.95, .1, .7), b=.02); k.cyl(BASA3, (0, .6, 0), .24, .14, 9, 1.3); k.cone(GLUT, (0, .72, 0), .16, .3, 6, m='g'); k.cone(0xffc458, (.05, .72, .04), .09, .2, 5, m='g'); k.mark('fire', (0, 1.0, -.35))
    for x, z, rx, rz in ((1.35, .75, .85, .8), (1.75, 1.45, .6, .6), (.7, 1.6, .6, .45), (1.9, -.2, .4, .7)): k.blob(BASA3, (x, .12, z), (rx, .3, rz), 2, .16)      # erstarrte Lava über der Ecke
    [k.beam(GLUT, (x, .42, z), (x + a, .4, z + b), .035, .02, 0, m='g') for x, z, a, b in ((1.1, .8, .5, .1), (1.6, .9, .1, .5), (.8, 1.55, .5, .1))]; schutt(k, 12, 1.8, 1.8, A, B, (.08, .2))
def lb_bones(k):                                                        # Gerippe eines Riesentiers 4,5 × 3
    k.ao = .7; c, d = 0xe9dfc8, 0xcbbd9f; S = [(-1.7, .28), (-1.2, .55), (-.6, .78), (0, .82), (.6, .7), (1.05, .62)]; k.tube(d, [(x, y, 0) for x, y in S], .07, 6)
    for i in range(12): f = i / 11; x = -1.65 + f * 2.65; y = .3 + .53 * math.sin(min(1, f * 1.25) * PI * .62); k.box(c, (x, y - .04, 0), (.13, .17, .13), b=.02); k.cone(c, (x, y + .1, 0), .04, .16, 4)
    for i in range(7): x = -.95 + i * .3; r = .62 * math.sin((i + 1.6) / 9.4 * PI) + .12; y = .72 + .08 * math.sin(i * .6); [k.tube(c, [(x, y, 0), (x + .02, y + .02, s * r * .7), (x + .05, y - .35, s * r * 1.05), (x + .08, -.02, s * r * .82)], [.045, .042, .036, .02], 5) for s in (1, -1) if (i, s) != (4, 1)]
    with k.at((1.5, .32, .05), PI / 2 - .25, 1, .22):
        k.blob(c, (0, .12, -.05), (.3, .27, .34), 1, .03); k.box(c, (0, -.02, .42), (.3, .2, .62), b=.08); k.box(d, (0, -.17, .36), (.26, .08, .66), b=.03)
        for s in (1, -1): k.ball(0x2a211b, (s * .22, .14, .18), (.08, .09, .08), 1); k.ball(0x2a211b, (s * .07, .1, .72), (.03, .03, .03), 0); k.tube(d, [(s * .22, .28, -.15), (s * .5, .5, -.2), (s * .62, .85, .02)], [.08, .06, .012], 6); [k.cone(0xf4ecd8, (s * .12, -.04, .25 + j * .11), .025, .09, 4, (PI, 0, 0)) for j in range(5)]
    [k.tube(c, [(x, .04, z), (x + a, .06, z + b)], .05, 5) for x, z, a, b in ((-1.5, .75, .5, .15), (.4, -.95, .55, -.1))]; [k.ball(c, p, .075, 0) for p in ((-1.5, .05, .75), (-1.0, .06, .9), (.4, .05, -.95), (.95, .06, -1.05))]; schutt(k, 9, 1.9, 1.2, BASA3, BASA2, (.07, .17)); k.blob(0x4e4848, (-1.5, -.06, -.2), (.7, .2, .6), 1, .08)
# ---------- Tiere: gleicher Bau wie Hirsch und Bison (leg0–3, head), Blick +z
def a_oryx(k):                                                          # Spießbock: hell, schwarze Zeichnung, lange gerade Hörner
    k.ao = .2; C, D, L = 0xd9c4a0, 0x3a2c26, 0xf4ecdc; paws(k, ((.075, .22), (-.075, .22), (.07, -.24), (-.07, -.24)), .4, C, L, D, .042, .024, .05, .05, .48); S = [(.5, -.36, .05, .06), (.5, -.31, .11, .12), (.48, -.12, .125, .13), (.5, .08, .13, .145), (.53, .24, .105, .13), (.57, .33, .065, .085)]; body_(k, S, lambda j, i: L if i in (5, 6, 7) else D if j in (1, 2) and i in (0, 4) else C)
    k.rod(C, (0, .56, .28), (0, .76, .42), .075, 7, .72); k.tube(D, [(0, .54, -.36), (0, .42, -.42), (0, .28, -.42)], [.016, .014, .03], 5)
    with k.part('head', (0, .76, .41)):
        body_(k, [(.01, -.04, .05, .058), (.015, .03, .055, .06), (-.02, .11, .042, .044), (-.05, .19, .03, .03)], lambda j, i: L if i in (5, 6, 7) or j == 2 else D if j == 1 and i in (0, 2, 4) else C)
        for s in (1, -1): k.tube(D, [(s * .028, .06, -.01), (s * .05, .3, -.1), (s * .062, .52, -.22)], [.017, .012, .004], 5); k.box(C, (s * .075, .035, -.02), (.07, .028, .05), (0, s * .5, s * .35), b=.01); k.ball(0x15100e, (s * .052, .025, .055), .0125, 0)
        k.ball(D, (0, -.05, .197), (.024, .02, .01), 0)
def a_sika(k):                                                          # Fleckenhirsch
    k.ao = .2; C, D, L = 0xb4682f, 0x7c4322, 0xf2e4cc; paws(k, ((.06, .18), (-.06, .18), (.06, -.2), (-.06, -.2)), .36, C, D, 0x2c211c, .034, .02, .04, .042, .48); S = [(.44, -.3, .04, .05), (.44, -.26, .085, .095), (.42, -.1, .092, .1), (.43, .06, .095, .11), (.46, .19, .08, .1), (.49, .26, .05, .068)]; f = body_(k, S, lambda j, i: D if i == 2 else L if i in (5, 6, 7) else C)
    for i in range(24): a = PI / 2 + (-1.1 + 2.2 * ((i * .382) % 1)); a += .16 if a > PI / 2 else -.16; u = .7 + 3.6 * i / 23; P = [f(a + x, u + y, .003) for x, y in ((-.1, 0), (0, .13), (.1, 0), (0, -.13))]; fq(k, P, (math.cos(a), math.sin(a), 0), L, jit=0)
    k.rod(C, (0, .48, .22), (0, .68, .34), .055, 7, .74); k.blob(L, (0, .45, -.31), (.045, .06, .03), 1, 0)
    with k.part('head', (0, .68, .33)):
        body_(k, [(.01, -.03, .042, .048), (.015, .03, .048, .052), (-.012, .1, .034, .036), (-.03, .16, .022, .022)], lambda j, i: L if i in (5, 6, 7) else C); k.ball(0x1c1512, (0, -.026, .163), .013, 0)
        for s in (1, -1): k.tube(0xc2a57c, [(s * .022, .05, -.005), (s * .08, .18, -.05), (s * .12, .32, -.03)], [.013, .011, .004], 4); k.tube(0xc2a57c, [(s * .055, .12, -.03), (s * .06, .2, .05)], [.009, .003], 4); k.tube(0xc2a57c, [(s * .1, .24, -.045), (s * .15, .3, -.1)], [.008, .003], 4); k.box(C, (s * .068, .04, -.02), (.065, .026, .05), (0, s * .5, s * .4), b=.01); k.ball(0x15100e, (s * .044, .025, .05), .0115, 0)
def a_boar(k):                                                          # Wildschwein: Keil, Borstenkamm, Hauer
    k.ao = .22; C, D, L = 0x6a4f3c, 0x3c2c24, 0x8a6a50; paws(k, ((.075, .17), (-.075, .17), (.07, -.2), (-.07, -.2)), .2, D, D, 0x1c1512, .042, .026, .04, .05, .5); S = [(.3, -.31, .04, .05), (.31, -.26, .1, .11), (.31, -.08, .13, .14), (.33, .08, .135, .16), (.33, .2, .115, .14), (.31, .28, .08, .1)]; f = body_(k, S, lambda j, i: D if i in (1, 2, 3) else L if i in (5, 6, 7) else C)
    for i in range(9): u = .8 + i * .45; p = f(PI / 2, min(4.9, u), -.015); k.cone(tint(D, 1.15), p, .035, .1, 4, (-.9, 0, 0))
    k.tube(D, [(0, .33, -.31), (.02, .27, -.37), (0, .2, -.36)], [.013, .01, .016], 4)
    with k.part('head', (0, .32, .27)):
        body_(k, [(.01, -.04, .085, .1), (.0, .04, .08, .09), (-.035, .13, .052, .055), (-.055, .2, .038, .038), (-.058, .23, .04, .04)], lambda j, i: D if i in (1, 2, 3) else C); k.ball(0xb87a6c, (0, -.058, .232), (.034, .034, .012), 0); [k.ball(0x2a1a16, (s * .014, -.056, .245), .007, 0) for s in (1, -1)]
        for s in (1, -1): k.tube(0xf2e8d0, [(s * .035, -.085, .17), (s * .06, -.07, .19), (s * .064, -.03, .185)], [.011, .009, .002], 4); k.cone(D, (s * .055, .075, -.01), .032, .09, 4, (-.2, 0, -s * .3)); k.ball(0x100c0a, (s * .066, .022, .075), .0115, 0)
def a_varan(k):                                                         # Waran: flach, langer Schwanz, gespreizte Beine
    k.ao = .16; C, D, L = 0x9a8a5e, 0x5a4c36, 0xd8cc9c; S = [(.11, -.3, .045, .04), (.12, -.22, .075, .06), (.125, -.05, .095, .075), (.13, .12, .085, .07), (.14, .22, .05, .05)]; f = body_(k, S, lambda j, i: L if i in (5, 6, 7) else [C, D][j % 2] if i in (1, 2, 3) else C)
    for i in range(14): a = PI / 2 + (-.9 + 1.8 * ((i * .618) % 1)); u = .7 + 2.8 * i / 13; fq(k, [f(a + x, u + y, .003) for x, y in ((-.13, 0), (0, .12), (.13, 0), (0, -.12))], (math.cos(a), math.sin(a), 0), 0xe0cf8a, jit=0)
    for i, (x, z) in enumerate(((.08, .13), (-.08, .13), (.075, -.17), (-.075, -.17))):
        s = 1 if x > 0 else -1
        with k.part(f'leg{i}', (x, .11, z)): k.rod(C, (0, 0, 0), (s * .1, -.02, .02), .028, 5, .8); k.rod(D, (s * .1, -.02, .02), (s * .12, -.1, .045), .021, 5, .8); [k.cone(D, (s * .12, -.1, .04), .009, .06, 3, (PI / 2 - .1, a, 0)) for a in (-.4, 0, .4)]
    k.tube(C, [(0, .11, -.28), (.02, .085, -.45), (-.02, .05, -.64), (.05, .025, -.84)], [.045, .034, .02, .004], 6); [k.cyl(D, (x, y, z), r, .035, 6, .95, (-1.45, 0, 0)) for x, y, z, r in ((.012, .1, -.37, .042), (.012, .078, -.49, .034), (-.01, .057, -.6, .026))]
    with k.part('head', (0, .15, .21)):
        body_(k, [(.0, -.03, .038, .038), (.012, .03, .05, .04), (.008, .1, .036, .03), (.0, .15, .02, .018)], lambda j, i: L if i in (5, 6, 7) else C if j else D); [k.ball(0xf0b040, (s * .04, .03, .055), .011, 0) for s in (1, -1)]; k.tube(0xb8405a, [(0, -.004, .15), (0, -.012, .2)], [.005, .003], 3)
ALL = {f.__name__: f for f in (ob_arch, ob_ruin, ob_colossus, ob_pillars, bb_shrine, bb_torii, bb_lantern, bb_ruin, eb_mile, eb_house, eb_barn, eb_well, eb_statue, lb_cone, lb_geyser, lb_spire, lb_ruin, lb_bones, a_oryx, a_sika, a_boar, a_varan)} | {f.__name__: lift(f, .5, .6) for f in (eb_aque, eb_arch, eb_stub)} | {'bb_bridge_s': lift(rot_seg, .5, .6), 'bb_bridge_p': lift(rot_pier, .5, .6)}
