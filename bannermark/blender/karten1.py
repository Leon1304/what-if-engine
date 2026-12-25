# Bauwerke, Schmuck und Tiere der Karten Versunkene Stadt, Große Mauer, Wasserfälle und Eissee (js/maps_a.js, js/mapview_a.js) → karten1.glb.
# Zelle 1,5. Mauerstücke liegen entlang x. Nichts Hohes ragt über die gesperrten Zellen hinaus, Pflaster und Geröll bleiben flach (darüber wird gelaufen).
from common import *
from sea import body_, paws, fq, BZ, BW
LIME, LIME2, LIME3, WETS, MOSS, MOSS2, VINE = 0xb0a88e, 0xc9c1a4, 0x948d78, 0x6f7566, 0x7a9448, 0x5f7d3a, 0x4f7a34
OCHR, OCHR2, OCHR3, EARTH, BRICK = 0xb79a6e, 0xccb184, 0x9a7f58, 0xa98a5e, 0xa8664a
ICE1, ICE2, ICE3 = 0xcfe6ee, 0xa8d0e0, 0xeaf5f8
def stein(k, c, x, y, z, w, h, t=.12, s=1, b=.035, lean=0.):
    """Quader in einer Wand: nur Vorderseite und vier Fasen (10 Dreiecke statt 44). z = Wandfläche, t = steht so weit vor, s = ±1 nach +z oder −z, lean = Böschung"""
    a, e = w / 2, min(b, w * .2, h * .2); f = lambda X, Y, Z: (x + X, y + Y, z + s * (Z - lean * Y)); V = [f(-a, 0, 0), f(a, 0, 0), f(a, h, 0), f(-a, h, 0), f(-a + e, e, t), f(a - e, e, t), f(a - e, h - e, t), f(-a + e, h - e, t)]; F = [(4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]; k.add(V, F if s > 0 else [tuple(reversed(q)) for q in F], c, light=(3,))
def voll(k, c, x, y, z, w, h, t=.12, s=1, b=.03, lean=0.): k.box(c, (x, y, z - s * .06), (w, h, t * 2 + .1), (s * .05, 0, 0), b=b)
def fahne(k, p, h, s, c=0xa83a2c, c2=0xd9a83c):
    """Zerschlissene Fahne in fester Farbe (gehört niemandem)"""
    x, y, z = p; k.rod(WOOD, p, (x, y + h, z), .04, 6, .7); k.ball(c2, (x, y + h + .04, z), .07, 0); P = [(x + s * i * .22, .06 * math.sin(i * 1.4)) for i in range(5)]
    for i in range(4):
        (a, u), (b, v) = P[i], P[i + 1]; lo = y + h - .75 + (.12 if i % 2 else .02) + i * .05; V = [(a, y + h - .08 - i * .03, z + u), (b, y + h - .11 - i * .03, z + v), (b, lo + (.1 if i == 3 else 0), z + v), (a, lo, z + u)]; k.add(V, [(0, 1, 2, 3), (3, 2, 1, 0)], c if i % 3 else mix(c, c2, .5), jit=.05)
def pal(k, L): a, b = k.pick(L), k.pick(L); return mix(a, b, k.R())
def moss(k, L, c=MOSS): [k.blob(mix(c, MOSS2, k.R()), p, (r, r * .22, r * .85), 1, .16) for p, r in L]
def vine(k, p, l, ry=0, n=5):
    """Ranke, hängt an einer Wand herunter: Stängel und versetzte Blätter"""
    with k.at(p, ry):
        x = 0; P = [(0, 0, 0)]
        for i in range(n): x += k.R(-.06, .06); P.append((x, -l * (i + 1) / n, k.R(.0, .025)))
        k.tube(0x5a5a34, P, .012, 3)
        for i, (a, y, z) in enumerate(P):
            for s in (1, -1): k.add([(a, y, z + .012), (a + s * .06, y - .015, z + .05), (a + s * .1, y - .075, z + .03), (a + s * .025, y - .075, z + .03)], [(0, 1, 2, 3), (3, 2, 1, 0)], mix(VINE, 0x86ab4c, k.R()))
def courses(k, x0, x1, h, d, z=0, L=(LIME, LIME2, LIME3), top=None, row=.26, wmin=.32, wmax=.58, b=.03):
    """Mauer aus einzelnen Quadern in Lagen, top(x) = Höhe dort (abgebrochene Krone)"""
    n = max(1, round(h / row)); row = h / n
    for j in range(n):
        x = x0 - (k.R(0, .2) if j % 2 else 0)
        while x < x1 - .06:
            w = k.R(wmin, wmax); a, e = max(x0, x), min(x1, x + w); m = (a + e) / 2; x += w
            if e - a < .1 or (top and (j + .6) * row > top(m)): continue
            for s in (1, -1): stein(k, pal(k, L), m, j * row, z + s * (d / 2 - .1), e - a - .012, row - .01, .1 + k.R(-.02, .04), s, b)
            if top and (j + 1.6) * row > top(m): [k.box(pal(k, L), (m + k.R(-.03, .03), j * row, z + q * d * .27), (e - a - .03, row + k.R(-.03, .05), d * .44), (0, k.R(-.08, .08), 0), b=.03) for q in (1, -1)]
# ---------- Versunkene Stadt ----------
def kr_wall(v):
    def f(k):                                                           # Hofmauer, 1,62 lang, verwittert; v = wie hoch sie noch steht
        k.ao = .7; H = (1.62, 1.12, .62)[v]; t = lambda x: H + (.0, .22, .3)[v] * math.sin(x * 4 + v * 2) - (.34 if v == 1 and x > .3 else 0)
        k.box(tint(WETS, .9), (0, -.3, 0), (1.62, .42, 1.42), b=0); courses(k, -.81, .81, 1.62, 1.06, 0, top=t); k.box(tint(LIME3, .8), (0, .1, 0), (1.6, H * .6, .9), b=0); [k.rock(pal(k, (LIME, LIME3)), (k.R(-.7, .7), H * .6, k.R(-.25, .25)), k.R(.14, .24), 8) for _ in range(4 if v else 0)]
        for x in (-.4, .4):                                             # Relief: Gesichtsplatte mit Augen
            if H > 1: [(k.box(LIME2, (x, .62, s * .55), (.42, .42, .07), b=.02), k.box(tint(LIME3, .7), (x, .7, s * .59), (.22, .045, .03), b=0), [k.box(tint(LIME3, .6), (x + e * .1, .88, s * .59), (.075, .06, .03), b=0) for e in (1, -1)]) for s in (1, -1)]
        if v == 0: k.box(LIME2, (0, 1.6, 0), (1.62, .13, 1.2), b=.03); [k.box(pal(k, (LIME, LIME2)), (x, 1.72, 0), (.3, .26, .5), b=.03) for x in (-.55, .02, .57)]
        moss(k, [((k.R(-.7, .7), t(0) + (.12 if v == 0 else -.02), k.R(-.3, .3)), k.R(.14, .28)) for _ in range(4)]); moss(k, [((k.R(-.7, .7), .12, s * .56), .16) for s in (1, -1)])
        for s in (1, -1): [vine(k, (x, t(x) - .02, s * .56), k.R(.4, .8) * min(1, H), 0 if s > 0 else PI) for x in (k.R(-.7, -.1), k.R(.1, .7))]
        [k.rock(pal(k, (LIME, LIME3)), (k.R(-.7, .7), -.06, s * k.R(.62, .74)), k.R(.07, .14), 8) for s in (1, -1) for _ in range(3)]
    return f
def kr_gate(k):                                                         # Torpfosten eines Hofes: Pfeiler mit Maske
    k.ao = .8; k.box(WETS, (0, -.3, 0), (1.5, .44, 1.5), b=.03); courses(k, -.58, .58, 1.7, 1.12, 0, row=.28); k.box(tint(LIME3, .7), (0, 0, 0), (1.08, 1.66, 1.0), b=0); k.box(LIME2, (0, 1.7, 0), (1.42, .16, 1.36), b=.04); k.box(LIME, (0, 1.86, 0), (1.14, .14, 1.1), b=.03)
    k.cyl(LIME3, (0, 2.0, 0), .36, .16, 9, .9); k.cyl(LIME2, (0, 2.14, 0), .42, .2, 9, .8, b=.03)
    for ry in (0, PI / 2, PI, -PI / 2):
        with k.at((0, .55, 0), ry): k.box(LIME2, (0, 0, .6), (.8, .8, .1), b=.03); [k.box(tint(LIME3, .55), (e * .18, .5, .66), (.15, .11, .04), b=0) for e in (1, -1)]; k.box(LIME, (0, .3, .68), (.13, .26, .1), b=.02); k.box(tint(LIME3, .55), (0, .14, .66), (.4, .08, .04), b=0); [k.box(LIME2, (e * .13, .15, .68), (.05, .09, .03), b=0) for e in (1, -1)]
    moss(k, [((.3, 2.02, .4), .2), ((-.45, 1.86, -.3), .22), ((.5, .14, .6), .2)]); vine(k, (-.5, 1.7, .6), .8); vine(k, (.45, 1.7, -.6), .9, PI)
def kr_temple(k):                                                       # Stufentempel, 10 × 10, eine Ecke eingestürzt, Schrein mit Dachkamm
    k.ao = 1.4; S = [(5.0, 0, .95), (4.1, .95, .9), (3.2, 1.85, .85), (2.35, 2.7, .8)]; k.box(WETS, (0, -.4, 0), (10.2, .5, 10.2), b=.05)
    for j, (r, y, h) in enumerate(S):
        k.box(mix(LIME3, LIME, .5), (0, y, 0), (r * 2 - .3, h, r * 2 - .3), b=0); [k.box(pal(k, (LIME, LIME2, LIME3, WETS)), (sx * (r - .72) if ax else u * r, y + h - .03, u * r if ax else sx * (r - .72)), (.42, .06, .62) if ax else (.62, .06, .42), (0, k.R(-.05, .05), 0), b=0) for ax in (0, 1) for sx in (1, -1) for u in [(-.78 + .195 * i) for i in range(9)] if k.R() < .72]
        for a in range(4):
            with k.at((0, y, 0), a * PI / 2):
                for q in range(2 if j < 3 else 2):
                    n = max(3, round(r * 2 / .95)); w = r * 2 / n
                    for i in range(n):
                        x = -r + w * (i + .5)
                        if a == 1 and x > r * .45 and (j > 1 or q) and k.R() < .8: continue          # eingestürzte Ecke
                        stein(k, pal(k, (LIME, LIME2, LIME3)), x, q * h / 2, r - .15, w - .02, h / 2 - .015, .15 + k.R(-.03, .05))
                m = round(r * 2 / .62); [k.box(pal(k, (LIME2, LIME, 0xd4ccb0)), (-r + (i + .5) * r * 2 / m, h - .04 + k.R(-.015, .01), r - .2 + k.R(-.03, .03)), (r * 2 / m - .025, .13, .5), (0, k.R(-.03, .03), 0), b=.025) for i in range(m) if k.R() > .06 and not (a == 1 and -r + (i + .5) * r * 2 / m > r * .4)]
                if j < 3: [k.box(tint(LIME3, .62), (x, h * .3, r + .02), (.36, h * .4, .04), b=0) for x in ([-r * .7, r * .7] if j else [-r * .75, -r * .5, r * .5, r * .75])]
    for ry in (0, PI):                                                  # Treppe vorn und hinten mit Wangen
        with k.at((0, 0, 0), ry):
            for i in range(14): k.box(mix(LIME2, 0xd8d0b4, k.R()), (0, 0 if i < 1 else 0, 5.35 - i * .215), (1.9, .25 * (i + 1), .24), b=0)
            for s in (1, -1):
                for i in range(5): k.box(LIME, (s * 1.12, 0, 5.25 - i * .62), (.34, .62 + i * .7, .66), b=.03)
                k.box(LIME2, (s * 1.12, 0, 5.62), (.46, .62, .42), b=.05); k.box(LIME, (s * 1.12, .6, 5.62), (.38, .3, .5), b=.05); [k.ball(0x2a241c, (s * 1.12 + e * .12, .76, 5.87), .04, 0) for e in (1, -1)]
    with k.at((0, 3.5, 0)):                                             # Schrein
        k.box(LIME3, (0, 0, 0), (3.1, .16, 2.7), b=.03); k.box(0x2a241c, (0, .1, 0), (2.0, 1.1, 1.7), b=0)
        for s in (1, -1): k.box(LIME, (s * 1.08, .14, 0), (.44, 1.14, 2.0), b=.03); [k.box(LIME2, (s * .5, .14, z * .92), (.4, 1.14, .2), b=.03) for z in (1, -1)]
        k.box(LIME2, (0, 1.26, 0), (2.9, .2, 2.3), b=.04); k.box(BRICK, (0, 1.44, 0), (2.6, .24, 2.0), b=.03); k.box(LIME, (0, 1.66, 0), (2.7, .12, 2.1), b=.03)
        for i in range(7): x = -1.05 + i * .35; h = .62 + .4 * math.sin(i / 6 * PI); k.box(pal(k, (LIME, LIME2)), (x, 1.76, 0), (.3, h, .3), b=.03); k.box(tint(LIME3, .55), (x, 1.76 + h * .35, 0), (.12, h * .35, .33), b=0)
        sundisc(k, (0, 1.56, 1.02), .24, 0, 10, 0xd9a83c)
    moss(k, [((k.R(-1, 1) * r * .9, y + h + .03, s * (r - .3)), k.R(.2, .42)) for r, y, h in S for s in (1, -1) for _ in range(5)] + [((s * (r - .3), y + h + .03, k.R(-1, 1) * r * .8), k.R(.2, .4)) for r, y, h in S for s in (1, -1) for _ in range(4)])
    for a in range(4):
        with k.at((0, 0, 0), a * PI / 2): [vine(k, (x, y + h, r + .05), h * k.R(.6, 1.1)) for r, y, h in S for x in (k.R(-.9, -.4) * r, k.R(.4, .9) * r)]
    [k.rock(pal(k, (LIME, LIME3)), (k.R(3.2, 4.9), .0, -k.R(3.2, 4.9)) if i % 2 else (k.R(2.4, 4.2), k.R(.9, 1.8), -k.R(2.4, 3.6)), k.R(.2, .48), 9) for i in range(16)]
def kr_col(v):
    def f(k):                                                           # Säule: ganz mit Kapitell, oder Stumpf mit gestürzter Trommel
        k.ao = .5; k.box(WETS, (0, -.3, 0), (1.16, .42, 1.16), b=.03); k.box(LIME2, (0, .1, 0), (.98, .14, .98), b=.03); n = (6, 3)[v]
        for i in range(n): k.cyl(pal(k, (LIME, LIME2, LIME3)), (k.R(-.02, .02), .24 + i * .4, k.R(-.02, .02)), .36 - i * .008, .39, 11, .97, b=.02, ph=k.R(0, 1)); k.cyl(tint(LIME3, .7), (0, .6 + i * .4, 0), .355 - i * .008, .035, 11)
        if v == 0: k.cyl(LIME2, (0, 2.64, 0), .36, .2, 11, 1.35); k.box(LIME2, (0, 2.84, 0), (1.04, .2, 1.04), b=.04); k.box(LIME, (.12, 3.04, 0), (.7, .24, .5), (0, .3, 0), b=.04); moss(k, [((-.3, 3.05, .2), .2), ((.3, .24, .4), .16)]); vine(k, (.2, 2.64, .42), 1.3); vine(k, (-.3, 2.64, -.36), 1.0, PI)
        else: k.rock(LIME3, (0, 1.42, 0), (.3, .16, .3), 9); moss(k, [((.05, 1.5, .05), .2), ((-.36, .24, .3), .2)]); k.cyl(LIME, (.18, .28, .52), .24, .36, 9, 1, (0, 0, PI / 2)); vine(k, (-.1, 1.36, .37), .8)
    return f
def kr_pave(k):                                                         # Altes Pflaster, 3 × 3, flach; Fugen mit Gras
    k.ao = .12
    for i in range(4):
        for j in range(4):
            if k.R() < .13: continue
            k.box(pal(k, (0xa29b82, 0xb7af93, 0x8e8872)), (-1.1 + i * .74 + k.R(-.05, .05) + (j % 2) * .12, -.1, -1.1 + j * .74 + k.R(-.05, .05)), (.66 + k.R(-.08, .04), .125 + k.R(0, .025), .66 + k.R(-.08, .04)), (k.R(-.02, .02), k.R(-.09, .09), k.R(-.02, .02)), b=.025)
def kr_head(k):                                                         # Umgestürzter Steinkopf (steht auf Felszellen)
    k.ao = .9
    with k.at((0, .2, 0), .4, 1, -.5, .28):
        k.blob(LIME3, (0, .85, 0), (.95, 1.05, .9), 2, .03); k.box(LIME, (0, 1.36, .5), (1.6, .3, .7), b=.08); k.box(LIME2, (0, .7, .84), (.36, .66, .34), b=.08); [k.blob(LIME2, (s * .42, 1.12, .78), (.24, .12, .12), 1, .02) for s in (1, -1)]; [k.blob(tint(LIME3, .6), (s * .42, 1.12, .87), (.15, .06, .06), 1, 0) for s in (1, -1)]
        k.box(LIME2, (0, .4, .82), (.8, .13, .24), b=.05); k.box(tint(LIME3, .6), (0, .36, .9), (.68, .04, .17), b=0); k.box(LIME2, (0, .23, .8), (.7, .13, .24), b=.05); [k.cyl(LIME2, (s * 1.0, .55, 0), .22, .6, 8, .8) for s in (1, -1)]; k.cyl(LIME, (0, 1.6, -.1), .92, .4, 11, .8, b=.06); [k.box(LIME2, (math.sin(a) * .86, 1.66, -.1 + math.cos(a) * .86), (.24, .24, .1), (0, a, 0), b=.02) for a in [i / 10 * TAU for i in range(10)]]
    moss(k, [((-.3, 1.85, -.4), .5), ((.5, 1.5, -.5), .4), ((-.9, .5, .3), .3)]); [k.rock(pal(k, (LIME, LIME3)), (math.sin(a) * 1.25, -.05, math.cos(a) * 1.2), k.R(.16, .34), 9) for a in (.6, 1.7, 2.8, 4, 5.2)]
# ---------- Große Mauer ----------
def crown_(k, x0, x1, y, brk=0):
    """Wehrgang mit Zinnen auf beiden Seiten; brk = Anteil fehlender Zinnen"""
    k.box(mix(OCHR, 0xd6c49c, .4), (0, y - .1, 0), (x1 - x0, .12, 2.7), b=0); n = max(2, round((x1 - x0) / .56))
    for i in range(n * 4):
        for j in range(3): 
            if i < n * 1.5 and k.R() < .7: k.box(pal(k, (OCHR2, OCHR, 0xbfae8a)), (x0 + (i + .5) * (x1 - x0) / (n * 1.5), y + .01, -.8 + j * .8), ((x1 - x0) / (n * 1.5) - .03, .035, .74), b=0, jit=.1)
    for s in (1, -1):
        k.box(OCHR, (0, y, s * 1.44), (x1 - x0, .24, .3), b=0)
        for i in range(n):
            if k.R() < brk: continue
            x = x0 + (i + .5) * (x1 - x0) / n; k.box(pal(k, (OCHR, OCHR2)), (x, y + .24, s * 1.44), (.35, .34, .3), b=.03); k.box(OCHR3, (x, y + .57, s * 1.44), (.41, .07, .37), b=.02)
def body(k, x0, x1, h, brk=0, top=None):
    """Mauerkörper: geböschter Kern, vorgesetzte Quader in Lagen auf beiden Seiten"""
    k.add([(x, y, s * z) for x in (x0, x1) for y, z in ((-.5, 1.72), (h, 1.38)) for s in (1, -1)], [(0, 4, 6, 2), (1, 3, 7, 5), (2, 6, 7, 3), (0, 2, 3, 1), (4, 5, 7, 6)], tint(OCHR3, .85)) if not top else None; n = max(2, round(h / .34)); row = h / n
    for s in (1, -1):
        for j in range(n):
            x = x0 - (.26 if j % 2 else 0); z = 1.74 - .36 * j / n
            while x < x1 - .05:
                w = k.R(.44, .74); a, e = max(x0, x), min(x1, x + w); x += w; m = (a + e) / 2
                if e - a < .1 or (top and (j + .5) * row > top(m)) or k.R() < brk * .18: continue
                big = j < 2; (stein if not top else voll)(k, pal(k, ((0x9c968a, 0xb3ac9c, 0x8a8478) if big else (OCHR, OCHR2, OCHR3))), m, j * row, s * (z - .05), e - a - .014, row - .012, .17 + k.R(-.03, .05), s, lean=.05)
def kw_seg(v):
    def f(k):                                                           # Mauerstück, 2,3 lang (etwas Überlappung), gut 3,5 hoch
        k.ao = 1.; H = 3.1; body(k, -1.15, 1.15, H, (0, 1, .5)[v]); crown_(k, -1.15, 1.15, H, (0, .45, .2)[v])
        if v == 1: [k.rock(pal(k, (OCHR, OCHR3)), (k.R(-.9, .9), H, k.R(-.9, .9)), k.R(.12, .24), 8) for _ in range(5)]; [k.blob(0x8f9a52, (k.R(-.9, .9), H + .04, k.R(-.9, .9)), (.3, .08, .24), 1, .2) for _ in range(3)]; [tuft(k, (k.R(-.9, .9), H, k.R(-.8, .8)), 1.1) for _ in range(4)]
        if v == 2: [k.box(OCHR3, (x, 1.9, s * 1.56), (.18, .3, .34), b=.02) for x in (-.7, .7) for s in (1, -1)]; [k.box(0x2a2018, (0, 1.75, s * 1.565), (.2, .46, .2), b=0) for s in (1, -1)]; [k.box(OCHR2, (0, 2.22, s * 1.6), (.44, .1, .24), b=.02) for s in (1, -1)]
        for s in (1, -1): [k.rock(pal(k, (0x9c968a, OCHR3)), (k.R(-1, 1), -.05, s * k.R(1.86, 2.02)), k.R(.09, .2), 8) for _ in range(3)]; [tuft(k, (k.R(-1, 1), 0, s * k.R(1.95, 2.05)), 1.1) for _ in range(2)]
    return f
def kw_end(k):                                                          # Abgebrochenes Ende: die Krone fällt nach −x… +x hin zur Bresche ab
    k.ao = 1.; t = lambda x: 3.1 - max(0, x + .9) * 1.45 + math.sin(x * 9) * .16; body(k, -1.15, 1.0, 3.1, .2, t)
    for i in range(30): x = k.R(-1.1, 1.05); y = max(0, t(x) - .45) * k.R(.35, 1); k.rock(pal(k, (EARTH, OCHR3, OCHR)), (x, y - .1, k.R(-1.15, 1.15)), (k.R(.3, .52), k.R(.24, .4), k.R(.3, .5)), 9)
    k.add([(-1.1, -.3, 1.4), (-1.1, -.3, -1.4), (-1.1, 2.7, -1.2), (-1.1, 2.7, 1.2), (1.0, -.3, 1.3), (1.0, -.3, -1.3), (.9, .35, -1.1), (.9, .35, 1.1)], [(3, 7, 6, 2), (0, 4, 7, 3), (1, 2, 6, 5), (4, 5, 6, 7)], tint(EARTH, .8))
    for i in range(62): x = k.R(-1.0, 1.08); z = k.R(-1.3, 1.3); y = .35 + (1 - (x + 1.1) / 2.05) * 2.35; r = k.R(.13, .3); (k.rock(pal(k, (EARTH, OCHR3, OCHR, 0x9c968a)), (x, max(-.05, y - r * .75), z), (r, r * .8, r), 8) if i % 3 else k.box(pal(k, (OCHR, OCHR2, OCHR3)), (x, max(0, y - .1), z), (k.R(.34, .5), .24, .3), (k.R(-.4, .4), k.R(0, 3), k.R(-.9, -.4)), b=.03))
    [k.beam(mix(WOOD, DARK, k.R()), (x, .9 + i * .5, -.9 + i * .6), (x + .8, .7 + i * .3, -.7 + i * .55), .1, .1, 0) for i, x in enumerate((-.5, -.3, -.6))]; [k.blob(0x8f9a52, (x, t(x) - .1, z), (.26, .08, .22), 1, .2) for x, z in ((-.7, .5), (-.2, -.6))]
def kw_breach(k):                                                       # Geröll in der Bresche, 8,4 lang, höchstens .13 hoch: man läuft darüber
    k.ao = .1
    for i in range(190): a, r = k.R(0, TAU), k.R() ** .7; x, z = math.cos(a) * r * 3.9, math.sin(a) * r * 2.5; q = k.R(.04, .2) * (1.15 - r * .5); k.rock(pal(k, (OCHR, OCHR3, 0x9c968a, OCHR2)), (x, -.02, z), (q, min(.12, q * .62), q), 7)
    [k.box(pal(k, (OCHR, OCHR2)), (k.R(-3, 3), -.05, k.R(-1.7, 1.7)), (k.R(.3, .5), .14, k.R(.26, .34)), (k.R(-.06, .06), k.R(0, 3), k.R(-.06, .06)), b=.02) for _ in range(16)]
def tower_(k, r, h, roof_=True):
    n = round(h / .36); row = h / n; k.add([(sx * q, y, sz * q) for y, q in ((-.5, r + .28), (h, r - .02)) for sx, sz in ((-1, 1), (1, 1), (1, -1), (-1, -1))], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)], tint(OCHR3, .8))
    for a in range(4):
        with k.at((0, 0, 0), a * PI / 2):
            for j in range(n):
                q = r + .3 - .3 * j / n; x = -q - (.3 if j % 2 else 0)
                while x < q - .05:
                    w = k.R(.55, .95); x0, x1 = max(-q, x), min(q, x + w); x += w
                    if x1 - x0 > .12: stein(k, pal(k, ((0x9c968a, 0xb3ac9c, 0x8a8478) if j < 2 else (OCHR, OCHR2, OCHR3))), (x0 + x1) / 2, j * row, q - .1, x1 - x0 - .014, row - .012, .16)
            for x in (-r * .42, r * .42): k.box(0x241c16, (x, h * .66, r + .12), (.24, .5, .1), b=0); k.box(OCHR2, (x, h * .66 + .5, r + .14), (.42, .1, .16), b=.02)
    k.box(OCHR3, (0, h, 0), (r * 2 + .5, .16, r * 2 + .5), b=.04)
def kw_tower(k):                                                        # Wachturm auf der Mauer, 5,4 × 5,4, Dach halb abgedeckt
    k.ao = 1.2; r, h = 2.32, 4.5; tower_(k, r, h); y = h + .16
    for a in range(4):
        with k.at((0, y, 0), a * PI / 2): [k.box(pal(k, (OCHR, OCHR2)), (x, 0, r + .06), (.42, .5, .3), b=.03) for x in (-2.0, -1.2, -.4, .4, 1.2, 2.0) if k.R() > (.5 if a == 1 else .06)]
    for sx in (1, -1):
        for sz in (1, -1): k.rod(mix(WOOD, BRICK, .5), (sx * 1.35, y, sz * 1.35), (sx * 1.35, y + 1.35, sz * 1.35), .1, 7)
    [k.beam(mix(WOOD, BRICK, .4), (-1.5, y + 1.32, z), (1.5, y + 1.32, z), .12, .14, 0) for z in (1.35, -1.35)]; [k.beam(mix(WOOD, BRICK, .4), (x, y + 1.36, -1.6), (x, y + 1.36, 1.6), .12, .14, 0) for x in (1.35, -1.35)]
    hiproof(k, (0, y + 1.42, 0), 2.15, 2.15, 1.05, .12)
    [k.rock(pal(k, (OCHR3, 0x9c968a)), (math.sin(a) * 2.9, -.05, math.cos(a) * 2.9), k.R(.14, .3), 9) for a in (.3, 1.2, 2.6, 3.9, 5.3)]
def hiproof(k, p, w, d, h, brk=0, c=0x5f7f78, c2=0x7fa096):
    """Walmdach mit Ziegelreihen und geschwungener Traufe; brk = Anteil fehlender Ziegel"""
    with k.at(p):
        for a in range(4):
            with k.at((0, 0, 0), a * PI / 2):
                A, B = (w, d) if a % 2 == 0 else (d, w); R = 6; top = max(0, A - B) if a % 2 == 0 else 0; q = lambda f: (A * (1 - f) + top * f + .02, h * (f ** 1.35) + .02, B * (1 - f))
                
                for j in range(R): (x0, y0, z0), (x1, y1, z1) = q(j / R), q((j + 1) / R); k.add([(-x0, y0 - .035, z0), (x0, y0 - .035, z0), (x1, y1 - .035, z1), (-x1, y1 - .035, z1)], [(0, 1, 2, 3)], tint(mix(c, WOOD2, .4), .55))
                for j in range(R):
                    (xa, ya, za), (xb, yb, zb) = q(j / R), q((j + 1.12) / R if j < R - 1 else 1); n = max(1, round(xa * 2 / .36))
                    for i in range(n):
                        if k.R() < brk: continue
                        u0, u1 = -1 + 2 * i / n, -1 + 2 * (i + 1) / n; cc = mix(c, c2, k.R()); U = (u0 + u1) / 2; k.add([(xa * u0, ya, za), (xa * u1 - .015, ya, za), (xb * u1 - .015, yb, zb), (xb * u0, yb, zb), (xa * U, ya + .085, za + .02), (xb * U, yb + .06, zb)], [(0, 4, 5, 3), (4, 1, 2, 5), (0, 1, 4)], cc)
        for sx in (1, -1):
            for sz in (1, -1): k.tube(tint(c, .75), [(sx * w, .04, sz * d), (sx * w * .55, h * .42, sz * d * .55), (sx * max(.02, w - d), h + .04, sz * .02)], .06, 5); k.cone(tint(c, .8), (sx * w * .98, .02, sz * d * .98), .07, .26, 5, (sz * .7, 0, -sx * .7))
        k.box(tint(c, .7), (0, h - .02, 0), (max(.3, (w - d) * 2 + .3), .16, .18), b=.03); k.ball(0xd9a83c, (0, h + .2, 0), .1, 1)
def kw_gate(k):                                                         # Torhaus: zwei Pfeiler, freier Durchgang 6,4 breit und 3,1 hoch, darüber Wehrgang und Halle
    k.ao = 1.1; H = 4.05; w = 3.25
    for s in (1, -1):
        with k.at((s * 4.35, 0, 0)):
            n = 11; row = H / n
            k.box(tint(OCHR3, .8), (0, -.4, 0), (2.05, H + .4, 4.1), b=0)
            for a, (X, Z) in enumerate(((1.08, 2.12), (2.12, 1.08), (1.08, 2.12), (2.12, 1.08))):
                with k.at((0, 0, 0), a * PI / 2):
                    for j in range(n):
                        x = -X - (.28 if j % 2 else 0)
                        while x < X - .05:
                            q = k.R(.5, .85); x0, x1 = max(-X, x), min(X, x + q); x += q
                            if x1 - x0 > .1: stein(k, pal(k, ((0x9c968a, 0xb3ac9c, 0x8a8478) if j < 2 else (OCHR, OCHR2, OCHR3))), (x0 + x1) / 2, j * row, Z - .1, x1 - x0 - .014, row - .012, .18)
            for z in (1, -1): k.box(0x241c16, (0, 1.5, z * 2.2), (.26, .7, .08), b=0); k.box(OCHR2, (0, 2.2, z * 2.22), (.46, .12, .16), b=.02); k.box(OCHR2, (0, H - .3, z * 2.12), (2.3, .16, .3), b=.03)
    N = 13                                                              # Bogen aus Keilsteinen, dahinter das Gewölbe
    for i in range(N):
        a0, a1 = PI * i / N, PI * (i + 1) / N; P = lambda a, r: (math.cos(a) * r * 1.0, 1.55 + math.sin(a) * r * .5)
        for z in (1.98, -1.98):
            (xa, ya), (xb, yb), (xc, yc), (xd, yd) = P(a0 + .012, w), P(a1 - .012, w), P(a1 - .012, w + .55), P(a0 + .012, w + .55); q = .2; k.add([(x, y, z + e) for e in (-q, q) for x, y in ((xa, ya), (xb, yb), (xc, yc), (xd, yd))], [(4, 7, 6, 5), (0, 1, 2, 3), (3, 2, 6, 7), (0, 4, 5, 1), (0, 3, 7, 4), (1, 5, 6, 2)], pal(k, (OCHR2, 0xd6c49c, OCHR)))
        (xa, ya), (xb, yb) = P(a0, w + .02), P(a1, w + .02); k.add([(xa, ya, 1.9), (xb, yb, 1.9), (xb, yb, -1.9), (xa, ya, -1.9)], [(0, 1, 2, 3)], mix(OCHR3, OCHR, k.R()))
    for z in (1, -1):                                                   # Stirnwand über dem Bogen
        for j in range(6):
            y = 1.62 + j * .41; x = -3.3 - (.3 if j % 2 else 0)
            while x < 3.3:
                q = k.R(.5, .8); x0, x1 = max(-3.3, x), min(3.3, x + q); x += q; m = (x0 + x1) / 2; ay = 1.55 + math.sqrt(max(0, 1 - (m / (w + .5)) ** 2)) * (w + .5) * .5
                if x1 - x0 > .1 and y + .2 > ay: stein(k, pal(k, (OCHR, OCHR2, OCHR3)), m, y, z * 1.9, x1 - x0 - .014, .4, .13, z)
        k.box(0x7a3a2a, (0, 3.42, z * 2.14), (1.9, .44, .1), b=.03); k.box(0xd9a83c, (0, 3.5, z * 2.2), (1.6, .28, .03), b=0); [k.box(0x7a3a2a, (-.52 + i * .35, 3.54, z * 2.22), (.16, .2, .03), (0, 0, .1 * (i % 2)), b=0) for i in range(4)]
    k.box(OCHR3, (0, 3.98, 0), (10.9, .16, 4.5), b=.04); y = 4.14
    for z in (1, -1): [k.box(pal(k, (OCHR, OCHR2)), (-5.2 + i * .68, y, z * 2.1), (.42, .5, .3), b=.03) for i in range(16) if k.R() > .1]
    RED = mix(0x8f4030, WOOD, .25)                                      # Torhalle aus Holz mit geschwungenem Dach
    k.box(0x2a1e18, (0, y, 0), (5.2, 1.3, 1.9), b=0); [k.rod(RED, (x, y, z), (x, y + 1.45, z), .11, 8) for x in (-2.9, -1.75, -.6, .6, 1.75, 2.9) for z in (1.25, -1.25)]
    for z in (1, -1): [k.box(mix(WOOD2, RED, k.R()), (-2.32 + i * .29, y + .02, z * .98), (.05, 1.2, .05), b=0) for i in range(17)]; [k.box(RED, (0, y + q, z * 1.0), (5.3, .09, .08), b=0) for q in (.05, .6, 1.18)]
    [k.beam(RED, (-3.2, y + 1.42, z), (3.2, y + 1.42, z), .14, .16, 0) for z in (1.25, -1.25)]; hiproof(k, (0, y + 1.52, 0), 3.75, 1.95, 1.25, .05)
    with k.at((0, 0, 0)): [fahne(k, (s * 4.4, y, 1.2), 2.1, s) for s in (1, -1)]
    for s in (1, -1): [k.rock(pal(k, (OCHR3, 0x9c968a)), (s * k.R(4, 5.2), -.05, z * k.R(2.4, 2.7)), k.R(.12, .26), 9) for z in (1, -1) for _ in range(2)]
# ---------- Wasserfälle ----------
def bridge_h(k):                                                        # Hängebrücke, ein Feld (1,5): Tragseile, Hängeseile, Bohlen mit Lücken
    for i in range(8):
        a, b = k.R(-.05, .05), k.R(-.05, .05); k.box(mix(WOOD, 0xa98a5e, k.R()), (-.656 + i * .1875, -.055, (a - b) / 2), (.155 + k.R(-.015, .012), .05, 2 * BW - .12 + a + b), (0, k.R(-.03, .03), 0), b=.01)
    for z in (-1.05, 0, 1.05): k.rod(ROPE, (-.75, -.085, z), (.75, -.085, z), .035, 6)
    for s in (1, -1):
        for y, r in ((.56, .034), (.28, .02)): k.rod(mix(ROPE, 0x9a8050, .4), (-.75, y, s * 1.42), (.75, y, s * 1.42), r, 6)
        for x in (-.56, -.19, .19, .56): k.rod(ROPE, (x, -.06, s * 1.28), (x, .56, s * 1.42), .014, 4); k.cyl(0x9a8050, (x, .52, s * 1.42), .05, .08, 6)
        k.rod(ROPE, (-.75, .28, s * 1.42), (-.19, .56, s * 1.42), .012, 4)
def bridge_e(k):                                                        # Portal am Brückenkopf: zwei Pfosten mit Querbalken, Seile zum Boden (nach −x), Tücher
    k.ao = .5
    for s in (1, -1):
        k.rod(mix(BARK, WOOD, .5), (0, -.7, s * 1.5), (0, 1.75, s * 1.46), .12, 8, .85); [k.cyl(ROPE, (0, y, s * 1.485), .135, .1, 8) for y in (.5, 1.28)]; k.rod(ROPE, (0, 1.32, s * 1.47), (-1.15, -.05, s * 1.62), .032, 5); k.rod(BARK, (-1.05, .14, s * 1.62), (-1.24, -.3, s * 1.62), .06, 6); k.rod(ROPE, (0, 1.3, s * 1.47), (.75, .55, s * 1.42), .032, 5); [k.rock(pal(k, (0x8f9184, 0x74786c)), (k.R(-.25, .25), -.08, s * 1.5 + k.R(-.2, .2)), k.R(.13, .22), 9) for _ in range(5)]
        k.cone(BARK, (0, 1.75, s * 1.46), .13, .16, 8)
    k.rod(WOOD, (0, 1.56, -1.72), (0, 1.56, 1.72), .085, 7)
    for i in range(7): z = -1.2 + i * .4; c = (0xc8452e, 0xe0a83a, 0x3f7f9a, 0xf0e6d0, 0x5f8f4a)[i % 5]; k.add([(.0, 1.5, z - .13), (.0, 1.5, z + .13), (.03, 1.16, z + .1), (-.02, 1.1, z), (.02, 1.18, z - .1)], [(0, 1, 2, 3, 4), (4, 3, 2, 1, 0)], c)
def kf_rock(v):
    def f(k):                                                           # Glatt geschliffene Felsen am Fall, moosig und nass
        k.ao = .8; C = (0x7c8278, 0x646b64, 0x949a8c)
        for x, z, r, h in (((0, 0, .8, 1.15), (.75, .35, .5, .6), (-.7, .3, .45, .5), (.2, .8, .35, .3)), ((0, 0, 1.0, .7), (-.6, -.5, .55, 1.0), (.7, .5, .4, .42)))[v]: k.rock(pal(k, C), (x, -.15, z), (r, h, r * .85), 16); k.blob(mix(MOSS2, 0x7c9448, k.R()), (x, h * .84 - .15, z), (r * .55, .1, r * .48), 1, .14)
        [k.rock(pal(k, C), (math.sin(a) * 1.15, -.08, math.cos(a) * 1.1), k.R(.1, .22), 8) for a in (.4, 1.5, 2.9, 4.1, 5.3)]
        for a in (1, 2.4, 4.6): 
            for i in range(4): q = a + (i - 1.5) * .3; k.add([(math.sin(a) * .9, .1, math.cos(a) * .9), (math.sin(a) * .9 + math.sin(q) * .2 + .03, .36, math.cos(a) * .9 + math.cos(q) * .2), (math.sin(a) * .9 + math.sin(q) * .42, .22, math.cos(a) * .9 + math.cos(q) * .42), (math.sin(a) * .9 + math.sin(q) * .2 - .03, .34, math.cos(a) * .9 + math.cos(q) * .2 + .04)], [(0, 1, 2, 3), (3, 2, 1, 0)], mix(0x5f9040, 0x8fbf56, k.R()))
    return f
# ---------- Eissee ----------
def shard(k, p, r, h, lean=(0, 0), c=ICE2):
    with k.at(p, k.R(0, 6), 1, lean[0], lean[1]): n = 6; V = [(math.cos(i / n * TAU) * r * k.R(.8, 1.1), 0, math.sin(i / n * TAU) * r * k.R(.8, 1.1)) for i in range(n)]; V += [(x * .72, h * k.R(.62, .8), z * .72) for x, _, z in V] + [(r * .12, h, 0)]; k.add(V, [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)] + [(n + i, 2 * n, n + (i + 1) % n) for i in range(n)], mix(c, ICE3, k.R()), jit=.1)
def ki_rock(k):                                                         # Fels im Eis: verschneite Schieferzacken, Pressung aus Schollen ringsum (5 breit)
    k.ao = 1.1; C = (0x6f7680, 0x858d98, 0x5c636e)
    for x, z, r, h in ((0, 0, 1.25, 2.6), (1.0, .6, .9, 1.5), (-1.0, .5, .95, 1.8), (.3, -1.1, .9, 1.35), (-.6, -.9, .7, 1.0)): k.rock(pal(k, C), (x, -.3, z), (r, h, r * .85), 15); k.blob(0xf2f7fa, (x, h * .78 - .3, z), (r * .62, h * .16, r * .55), 1, .1)
    for i in range(15): a = i / 15 * TAU + k.R(-.1, .1); r = k.R(1.85, 2.3); shard(k, (math.sin(a) * r, -.12, math.cos(a) * r), k.R(.2, .38), k.R(.4, .95), (k.R(-.5, .5), k.R(-.5, .5)))
    [k.blob(0xf2f7fa, (math.sin(a) * 1.7, -.04, math.cos(a) * 1.7), (.6, .2, .5), 1, .1) for a in (0, 1.3, 2.4, 3.7, 5)]
def ki_wreck(k):                                                        # Eingefrorenes Schiff: Bug ragt schräg aus dem Eis, Mast mit Segelfetzen
    k.ao = 1.; W1, W2 = 0x5b4634, 0x6f573f
    with k.at((-.2, -.35, 0), .5, 1, 0, .24):
        S = [(-2.2, .72, .1), (-1.2, .92, 0), (0, .95, 0), (1.1, .74, .12), (1.9, .34, .34), (2.35, .06, .62)]          # Spanten: x, halbe Breite, Kiel
        for i in range(len(S) - 1):
            (x0, w0, y0), (x1, w1, y1) = S[i], S[i + 1]
            for s in (1, -1):
                for j in range(5):
                    if i == 1 and s > 0 and j in (2, 3): continue                                   # Loch in der Bordwand
                    f = lambda w, y, q: (s * w * math.sin(q / 5 * PI / 2) ** .7, y + (1.35 - y) * (q / 5) ** 1.5 + .0); za, ya = f(w0, y0, j); zb, yb = f(w0, y0, j + 1); zc, yc = f(w1, y1, j + 1); zd, yd = f(w1, y1, j); V = [(x0, ya, za), (x0, yb, zb), (x1, yc, zc), (x1, yd, zd)]; k.add(V, [(0, 1, 2, 3), (3, 2, 1, 0)], mix(W1, W2, k.R()), jit=.12)
                k.beam(tint(W2, 1.15), (x0, 1.36, s * w0), (x1, 1.36, s * w1), .09, .1, 0)
            k.beam(W1, (x0, .05 + y0, 0), (x0, 1.4, w0 * .98), .07, .07, 0); k.beam(W1, (x0, .05 + y0, 0), (x0, 1.4, -w0 * .98), .07, .07, 0)
        [k.box(mix(W1, W2, k.R()), (-1.9 + i * .3, 1.0, 0), (.27, .05, 1.5 - max(0, i - 7) * .22), (0, k.R(-.05, .05), 0), b=0) for i in range(11) if i not in (3, 6)]; k.tube(W1, [(2.3, .6, 0), (2.62, 1.2, 0), (2.6, 1.72, 0), (2.4, 1.86, 0)], [.1, .085, .07, .05], 6); k.rod(WOOD2, (.15, .5, 0), (.25, 3.3, .06), .085, 7, .7); k.rod(WOOD2, (-.05, 2.7, -.95), (.5, 2.55, 1.05), .045, 6)
        for i in range(5): z = -.85 + i * .42; k.add([(.08 + i * .1, 2.68 - i * .02, z), (.12 + i * .1, 2.66 - i * .02, z + .36), (.2 + i * .1, 2.66 - .55 - .3 * (i % 3), z + .28), (.16 + i * .1, 2.66 - .4 - .35 * (i % 2), z + .05)], [(0, 1, 2, 3), (3, 2, 1, 0)], mix(0xcfc3a4, 0xa39a80, k.R()))
        k.blob(0xf2f7fa, (-.9, 1.08, 0), (.9, .14, .6), 1, .1); k.blob(0xf2f7fa, (1.2, 1.3, 0), (.5, .1, .4), 1, .1)
    for i in range(16): a = i / 16 * TAU + k.R(-.1, .1); r = k.R(1.75, 2.25); shard(k, (math.sin(a) * r * 1.08, -.12, math.cos(a) * r * .9), k.R(.2, .36), k.R(.3, .75), (k.R(-.5, .5), k.R(-.5, .5)))
    [k.blob(0xf2f7fa, (math.sin(a) * 1.5, -.05, math.cos(a) * 1.35), (.65, .22, .5), 1, .1) for a in (.4, 1.6, 2.9, 4.2, 5.4)]
def ki_cairn(k):                                                        # Steinmännchen mit Bändern (auf Felszellen der Insel und am Ufer)
    k.ao = .5; y = -.05
    for r, h in ((.5, .3), (.42, .26), (.36, .24), (.28, .2), (.22, .2), (.14, .16)): k.rock(pal(k, (0x858d98, 0x6f7680, 0x9aa2ac)), (k.R(-.04, .04), y, k.R(-.04, .04)), (r, h, r * .86), 13); y += h * .84
    k.blob(0xf2f7fa, (0, y - .02, 0), (.13, .05, .12), 1, .1); k.rod(WOOD, (.12, .3, 0), (.2, 2.0, .05), .025, 5); [k.add([(.18, 1.9 - i * .16, .04), (.2, 1.82 - i * .16, .04), (.62, 1.7 - i * .2, .12 + i * .04), (.6, 1.84 - i * .2, .1)], [(0, 1, 2, 3), (3, 2, 1, 0)], (0xc8452e, 0x3f7f9a, 0xe0a83a)[i]) for i in range(3)]
# ---------- Tiere: Gelenke wie a_deer (leg0–3, head, tail) ----------
def eye(k, x, y, z, r=.013): [k.ball(0x15100c, (q * x, y, z), r, 0) for q in (1, -1)]
def a_tapir(k):                                                         # dunkler Vorderleib, heller Sattel, kurzer Rüssel
    k.ao = .22; C, S_, D = 0x3a3634, 0xd8d2c4, 0x2a2624; paws(k, ((.085, .19), (-.085, .19), (.085, -.2), (-.085, -.2)), .2, C, D, D, .046, .034, .05, .06, .5)
    S = [(.27, -.33, .05, .06), (.275, -.28, .105, .11), (.285, -.12, .13, .135), (.285, .04, .13, .14), (.29, .17, .115, .125), (.31, .27, .08, .09)]; body_(k, S, lambda j, i: S_ if j in (1, 2) else C); k.rod(C, (0, .3, .22), (0, .33, .34), .075, 7, .85)
    with k.part('head', (0, .33, .32)):
        body_(k, [(.0, -.03, .062, .07), (.01, .05, .062, .066), (-.02, .13, .04, .045), (-.05, .19, .026, .028)], lambda j, i: C, 8); k.tube(tint(C, 1.2), [(0, -.045, .18), (0, -.07, .225), (0, -.1, .235)], [.026, .022, .016], 6); eye(k, .056, .02, .085); [(k.blob(C, (q * .05, .075, .0), (.018, .034, .012), 0, 0), k.ball(S_, (q * .052, .108, .0), .011, 0)) for q in (1, -1)]
    with k.part('tail', (0, .29, -.33)): k.cone(C, (0, 0, 0), .022, .06, 5, (-2.2, 0, 0))
def a_ibex(k):                                                          # Steinbock mit großen geriffelten Hörnern
    k.ao = .2; C, D, L = 0xa58560, 0x5f4833, 0xd9c8a6; paws(k, ((.07, .17), (-.07, .17), (.07, -.17), (-.07, -.17)), .27, C, D, 0x2a2018, .034, .02, .035, .034, .5)
    S = [(.35, -.27, .045, .05), (.355, -.22, .085, .095), (.35, -.06, .092, .1), (.355, .1, .09, .105), (.38, .2, .07, .085), (.42, .26, .05, .06)]; body_(k, S, lambda j, i: D if i == 2 else L if i in (5, 6, 7) else C); k.rod(C, (0, .4, .2), (0, .52, .3), .055, 7, .8); k.cone(D, (0, .4, .26), .035, .12, 5, (PI - .3, 0, 0))
    with k.part('head', (0, .53, .3)):
        body_(k, [(.01, -.03, .038, .045), (.015, .03, .044, .046), (-.01, .09, .03, .032), (-.025, .14, .02, .022)], lambda j, i: D if i == 2 else C, 8); eye(k, .04, .024, .05); k.cone(D, (0, -.03, .1), .022, .12, 5, (PI - .2, 0, 0))
        for q in (1, -1):
            P = [(q * .022, .05, .0), (q * .04, .14, -.02), (q * .06, .22, -.08), (q * .075, .27, -.17), (q * .08, .26, -.26), (q * .078, .2, -.32)]; k.tube(0x7a6a52, P, [.024, .023, .02, .016, .011, .005], 6); [k.ball(0x5f5240, tuple(P[i][m] * (1 - f) + P[i + 1][m] * f for m in range(3)), .025 - i * .003, 0) for i in range(4) for f in (.25, .75)]; k.blob(C, (q * .06, .04, -.01), (.032, .013, .016), 0, 0)
    with k.part('tail', (0, .38, -.27)): k.cone(D, (0, 0, 0), .02, .08, 5, (-1.7, 0, 0))
def a_buffalo(k):                                                       # Wasserbüffel mit weiten, flachen Hörnern
    k.ao = .26; C, D, L = 0x5a5450, 0x403a37, 0x7d756d; paws(k, ((.11, .23), (-.11, .23), (.11, -.25), (-.11, -.25)), .24, C, L, 0x241e1a, .06, .042, .06, .064, .5)
    S = [(.36, -.42, .07, .08), (.365, -.37, .13, .13), (.36, -.18, .165, .165), (.365, .02, .165, .17), (.38, .2, .145, .155), (.38, .33, .1, .115)]; body_(k, S, lambda j, i: D if i in (1, 2, 3) else L if i in (5, 6, 7) else C); [k.blob(0x7a5f44, (q * .1, .27, z), (.06, .05, .12), 1, .1) for q in (1, -1) for z in (-.15, .12)]
    k.rod(C, (0, .4, .28), (0, .4, .42), .1, 7, .85)
    with k.part('head', (0, .41, .42)):
        body_(k, [(.02, -.04, .075, .085), (.02, .03, .078, .08), (-.03, .12, .055, .058), (-.06, .19, .046, .045)], lambda j, i: D if i in (1, 2, 3) else C, 8); eye(k, .07, .035, .05, .014); k.box(0x241e1a, (0, -.08, .2), (.075, .05, .03), b=.012); [k.blob(C, (q * .1, .02, -.01), (.05, .018, .024), 0, 0) for q in (1, -1)]
        for q in (1, -1): k.tube(0x8a7f6c, [(q * .05, .07, .0), (q * .16, .1, -.02), (q * .27, .11, -.09), (q * .33, .12, -.2), (q * .31, .14, -.29)], [.034, .032, .026, .017, .005], 6)
    with k.part('tail', (0, .4, -.42)): k.tube(C, [(0, 0, 0), (0, -.1, -.04), (0, -.22, -.04)], [.016, .011, .009], 4); k.ball(D, (0, -.25, -.04), (.02, .045, .02), 0, 0, (0, 0, 0))
def a_muskox(k):                                                        # Moschusochse: langes Zottelfell bis fast zum Boden, Hornplatte
    k.ao = .3; C, D, L = 0x4a3628, 0x33251c, 0x9a8468; paws(k, ((.1, .2), (-.1, .2), (.1, -.23), (-.1, -.23)), .2, D, 0xcfc4ac, 0x241e1a, .055, .04, .05, .06, .5)
    S = [(.34, -.4, .07, .09), (.35, -.35, .14, .15), (.36, -.16, .165, .175), (.38, .04, .17, .195), (.41, .19, .16, .185), (.4, .31, .11, .13)]; body_(k, S, lambda j, i: L if j == 1 and i in (1, 2, 3) else D if i == 2 else C); k.blob(L, (0, .53, -.02), (.09, .045, .12), 1, .1)
    for q in (1, -1):                                                   # Fellsträhnen
        for i in range(15): z = -.36 + i * .048; w = .13 + .04 * math.sin(i / 14 * PI); k.add([(q * w * .95, .38, z - .03), (q * w * .95, .38, z + .035), (q * (w + .035), .2, z + .03), (q * (w + .01), .06 + k.R(0, .05), z), (q * (w + .035), .2, z - .03)], [(0, 1, 2, 3, 4), (4, 3, 2, 1, 0)], mix(C, D, k.R()), jit=.14)
    for x in (-.08, 0, .08): k.cone(D, (x, .3, .36), .05, .2, 5, (PI - .1, 0, 0))
    with k.part('head', (0, .38, .37)):
        body_(k, [(.02, -.05, .08, .1), (.02, .03, .085, .09), (-.05, .1, .062, .066), (-.1, .15, .045, .045)], lambda j, i: D if j < 2 else L if j == 3 else C, 8); eye(k, .076, .01, .06); k.box(0xcfc4ac, (0, .085, .0), (.13, .035, .09), b=.012); k.cone(D, (0, -.09, .06), .06, .15, 5, (PI, 0, 0))
        for q in (1, -1): k.tube(0xcfc4ac, [(q * .05, .1, .02), (q * .12, .05, .03), (q * .145, -.04, .05), (q * .165, -.06, .11), (q * .17, -.01, .15)], [.036, .032, .025, .016, .004], 6)
    with k.part('tail', (0, .34, -.4)): k.cone(C, (0, 0, 0), .04, .12, 5, (-2.7, 0, 0))
ALL = {'kr_wall0': kr_wall(0), 'kr_wall1': kr_wall(1), 'kr_wall2': kr_wall(2), 'kr_gate': kr_gate, 'kr_temple': kr_temple, 'kr_col0': kr_col(0), 'kr_col1': kr_col(1), 'kr_pave': kr_pave, 'kr_head': kr_head, 'kw_seg0': kw_seg(0), 'kw_seg1': kw_seg(1), 'kw_seg2': kw_seg(2), 'kw_end': kw_end, 'kw_breach': kw_breach, 'kw_tower': kw_tower, 'kw_gate': kw_gate, 'bridge_h': bridge_h, 'bridge_e': bridge_e, 'kf_rock0': kf_rock(0), 'kf_rock1': kf_rock(1), 'ki_rock': ki_rock, 'ki_wreck': ki_wreck, 'ki_cairn': ki_cairn, 'a_tapir': a_tapir, 'a_ibex': a_ibex, 'a_buffalo': a_buffalo, 'a_muskox': a_muskox}
