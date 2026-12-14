# Große Werke (4×4 Zellen) je Stufe s 1–3 und Zweig p: 0 Handel, 1 Wissen, 2 Krieg, dazu das Wunder „Himmelsbanner“ (5×5)
from common import *
from halls import sunarch, pave, slabs
import age0 as A0
from war import stall_, pit
AQUA = 0x8fe6d8
def hull(k, p, L, W, H, c, n=14, m=6, flip=True, ry=0):
    """Schiffsrumpf aus Planken, Länge entlang x; flip = kieloben als Dach"""
    with k.at(p, ry):
        w = lambda u: W * max(.02, 1 - abs(u) ** 2.6); kl = lambda u: H * (1 - .16 * abs(u) ** 3) + (.75 * H * .42 * max(0, abs(u) - .62) / .38 if flip else 0)
        pt = lambda u, t: (u * L, (kl(u) * math.sin(t * PI / 2) if flip else H - kl(u) * math.sin(t * PI / 2) + abs(u) ** 3 * H * .55), w(u) * math.cos(t * PI / 2))
        for s in (1, -1):
            for j in range(m):
                for i in range(n):
                    u0, u1, t0, t1 = -1 + 2 * i / n, -1 + 2 * (i + 1) / n, j / m, (j + 1.16) / m; o = .05 * (1 if flip else 1); q = [pt(u0, t0), pt(u1, t0), pt(u1, min(1, t1)), pt(u0, min(1, t1))]; q = [(x, y + (o if a < 2 else 0), s * (z + (o if a < 2 else 0))) for a, (x, y, z) in enumerate(q)]; k.add(q, [(0, 1, 2, 3), (3, 2, 1, 0)], mix(c, [WOOD2, 0x9a6a3c][j % 2], k.R(0, .6)), jit=.08)
        if flip: k.tube(DARK, [(-L + 2 * L * i / 12, pt(-1 + 2 * i / 12, 1)[1] + .04, 0) for i in range(13)], .09, 6)
def work_1_0(k):                                                        # Kielhalle: Handelshalle unter einem umgedrehten Schiff
    yard(k, 5.8, 5.8, 0xa89468); [(k.rod(WOOD, (x, 0, s * 1.25), (x, 1.25, s * 1.25), .085, 7), k.beam(WOOD, (x, .8, s * 1.25), (x, 1.22, s * .8), .07, .07, 0)) for x in (-2.0, -1.0, 0, 1.0, 2.0) for s in (1, -1)]; k.beam(WOOD2, (-2.3, 1.22, 1.25), (2.3, 1.22, 1.25), .12, .12, 0); k.beam(WOOD2, (-2.3, 1.22, -1.25), (2.3, 1.22, -1.25), .12, .12, 0); hull(k, (0, 1.22, 0), 2.7, 1.75, 1.5, 0x8a5a34); k.box(WOOD2, (0, 0, 0), (4.3, .09, 2.2), b=0)
    for s in (1, -1): dragonprow(k, s)
    [sail(k, x, 1.52, s) for x in (-1.2, 1.2) for s in (1, -1)]; [mast(k, (x, 2.6, 0), 1.35, .95, .58, knob=BONE) for x in (-1.2, 0, 1.2)]; [crate(k, (x, .09, z), .34, k.R(-.3, .3), f) for x, z, f in ((-1.6, .5, 0xe6a52e), (-1.2, .55, 0xd0342c), (1.5, .6, 0x7fae4a), (1.1, .3, 0xd98a2e))]; [barrel(k, (x, .09, z)) for x, z in ((-.5, .6), (.55, .65), (-.75, .3))]; stall_(k, (-1.9, 0, 2.15), 1.3, .1, 'fruit', 0xe8d9b4); stall_(k, (1.9, 0, 2.15), 1.3, -.1, 'cloth', 0xe8d9b4); hang(k, (0, 1.2, 1.36), .6, .75)
    hull(k, (0, .04, 2.5), .75, .24, .26, 0x7a5232, 8, 3, False); A0.rack(k, (-2.35, 0, -2.1), .3, 'fish', 1.0); A0.rack(k, (2.2, 0, -2.2), -.3, 'fish', 1.0); sack(k, (.9, 0, 2.2)); sack(k, (1.0, 0, 2.5), s=.9); k.mark('spots', (0, 0, 1.9), PI)
def sail(k, x, y, s):
    V = [(x - .55, y + .7, s * 1.42), (x + .55, y + .7, s * 1.42), (x + .62, y - .1, s * 2.02), (x, y - .3, s * 2.08), (x - .62, y - .1, s * 2.02)]; k.add(V, [(0, 1, 2, 3, 4), (4, 3, 2, 1, 0)], T, 't', jit=0)
def dragonprow(k, s):
    with k.at((s * 2.62, 2.95, 0), PI / 2 * s): k.tube(NORD2, [(0, -.5, -.15), (0, .1, .05), (0, .5, .0), (0, .75, .12)], [.14, .11, .09, .08], 7); k.blob(NORD2, (0, .8, .26), (.11, .11, .2), 1, .03); k.ball(GOLD, (.08, .85, .34), .03, 0); k.ball(GOLD, (-.08, .85, .34), .03, 0); k.cone(BONE, (0, .88, .12), .04, .2, 5, (-.8, 0, 0))
def work_1_1(k):                                                        # Sternenkreis: Steinring mit leuchtendem Himmelsstein
    yard(k, 5.8, 5.8, 0x7f9058); [k.cyl(mix(STONE3, 0xa8a89a, i / 2), (0, i * .14, 0), 1.45 - i * .38, .15, 18) for i in range(3)]; n = 12
    for i in range(n):
        a = i / n * TAU; r = 2.4; x, z = math.sin(a) * r, math.cos(a) * r
        if i == 0: continue
        with k.at((x, 0, z), a): h = 1.45 + (.25 if i % 3 == 0 else 0); k.box(mix(0xa5a89f, STONE3, k.R(0, .5)), (0, -.02, 0), (.55, h, .34), (k.R(-.03, .03), 0, k.R(-.03, .03)), b=.07); k.box(AQUA, (0, h * .38, -.172), (.06, .3, .02), b=0, m='g'); k.box(AQUA, (0, h * .38 + .11, -.172), (.2, .05, .02), (0, 0, k.pick([0, .6, -.6])), b=0, m='g'); k.blob(0x7f9a52, (k.R(-.1, .1), h - .02, 0), (.2, .05, .14), 0, .1)
        if i % 3 == 1 and i < n:
            b = (i + .5) / n * TAU
            with k.at((math.sin(b) * r * .97, 1.46, math.cos(b) * r * .97), b): k.box(mix(0xb0b2a8, STONE3, k.R(0, .4)), (0, 0, 0), (1.75, .26, .38), b=.06)
    with k.at((0, .42, 0)): k.cone(0x56687a, (0, 0, 0), .5, .35, 6); k.cyl(AQUA, (0, .2, 0), .12, .75, 6, 2.6, m='g'); k.cone(0xc8fff4, (0, .95, 0), .31, 1.15, 6, m='g'); [(k.cyl(AQUA, (math.sin(a) * .5, .05, math.cos(a) * .5), .07, .3, 5, 1.5, (math.cos(a) * .35, 0, -math.sin(a) * .35), m='g'), k.cone(AQUA, (math.sin(a) * .6, .33, math.cos(a) * .6), .105, .42, 5, (math.cos(a) * .35, 0, -math.sin(a) * .35), m='g')) for a in (.6, 2.2, 3.7, 5.3)]
    [k.box(AQUA, (math.sin(a) * 1.75, .025, math.cos(a) * 1.75), (.07, .03, .75), (0, a, 0), b=0, m='g') for a in [i / 6 * TAU + PI / 6 for i in range(6)]]; [(k.rod(WOOD, (s * .62, 0, 2.45), (s * .62, 2.1, 2.45), .05, 6), hang(k, (s * .62, 2.0, 2.52), .62, 1.2, rod=BONE)) for s in (1, -1)]; [mast(k, (x, 0, z), 1.9, .75, .48, knob=BONE) for x, z in ((-2.65, -2.6), (2.65, -2.6))]; [torch(k, (s * 1.15, 0, 2.6), .75) for s in (1, -1)]; path(k, (0, 0, 2.1), .7, 1.4, 14); k.mark('spots', (0, 0, 1.9), PI)
def work_1_2(k):                                                        # Donnertrommel: Riesentrommel auf Pfahlturm
    yard(k, 5.8, 5.8, 0x85704c); n = 26
    for i in range(n):
        a = i / n * TAU
        if abs(math.sin(a / 2)) < .2: continue
        x, z = math.sin(a) * 2.55, math.cos(a) * 2.55; h = k.R(.85, 1.05); k.rod(mix(WOOD, BARK, k.R()), (x, 0, z), (x * 1.04, h, z * 1.04), .11, 6, .9); k.cone(CUT, (x * 1.04, h - .02, z * 1.04), .1, .24, 5)
    k.cyl(WOOD2, (0, 1.0, -.2), 1.55, .14, 14); [k.rod(BARK, (math.sin(a) * 1.35, 0, -.2 + math.cos(a) * 1.35), (math.sin(a) * 1.25, 1.05, -.2 + math.cos(a) * 1.25), .11, 6) for a in [i / 8 * TAU + .39 for i in range(8)]]; [k.beam(WOOD, (math.sin(a) * 1.35, .1, -.2 + math.cos(a) * 1.35), (math.sin(a + .785) * 1.3, 1.0, -.2 + math.cos(a + .785) * 1.3), .07, .07, 0) for a in [i / 8 * TAU + .39 for i in range(8)]]
    with k.at((0, 1.14, -.2)): None; drum(k)
    ladder(k, (0, 0, 2.0), (0, 1.15, 1.25), .55); [k.tube(BONE, [(s * 1.5, 0, .9), (s * 2.15, .9, 1.15), (s * 2.0, 2.0, 1.0), (s * 1.35, 2.75, .8)], [.19, .16, .11, .03], 8) for s in (1, -1)]; [k.tube(BONE, [(s * 1.4, 0, -1.6), (s * 2.0, .9, -1.8), (s * 1.8, 1.9, -1.7), (s * 1.2, 2.6, -1.5)], [.17, .14, .1, .03], 8) for s in (1, -1)]; [(k.rod(WOOD, (s * 1.15, 0, 2.35), (s * 1.15, 2.2, 2.35), .07, 6), A0.skull(k, (s * 1.15, 2.2, 2.35), 1.9), hang(k, (s * 1.15, 1.95, 2.44), .62, 1.15, rod=BONE)) for s in (1, -1)]
    [fire(k, (s * 1.9, 0, 1.75), 1.2) for s in (1, -1)]; [mast(k, (s * 1.2, 1.1, -1.2), 2.4, .9, .56, knob=BONE) for s in (1, -1)]; rackw(k, (-.0, 0, -2.15), 0, 'spear', 6, 1.3); k.mark('spots', (0, 0, 2.3), PI)
def drum(k):
    for i in range(16):
        a, b = i / 16 * TAU, (i + 1) / 16 * TAU; t = i % 2 == 0
        for (r0, y0), (r1, y1) in (((.98, 0), (1.22, .55)), ((1.22, .55), (1.05, 1.15))): k.add([(math.sin(a) * r0, y0, math.cos(a) * r0), (math.sin(b) * r0, y0, math.cos(b) * r0), (math.sin(b) * r1, y1, math.cos(b) * r1), (math.sin(a) * r1, y1, math.cos(a) * r1)], [(0, 1, 2, 3)], T if t else 0x8f3a26, 't' if t else 'v', jit=.02)
        k.rod(ROPE, (math.sin(a) * 1.04, 0.02, math.cos(a) * 1.04), (math.sin(a) * 1.1, 1.18, math.cos(a) * 1.1), .022, 4)
    k.cyl(BARK, (0, 1.12, 0), 1.14, .14, 16); k.cyl(0xe8d2a4, (0, 1.25, 0), 1.04, .04, 16); k.cyl(0xc99a5c, (0, 1.275, 0), .5, .02, 14); k.cyl(T, (0, 1.285, 0), .3, .02, 12, m='t'); [(k.rod(WOOD, (s * .25, 1.38, .1), (s * .95, 1.62, .75), .045, 6), k.ball(HIDE2, (s * .25, 1.4, .1), .14, 1, .05)) for s in (1, -1)]
def work_2_0(k):                                                        # Leuchtturm mit Hafenmarkt
    yard(k, 5.8, 5.8, 0xd6c193); k.box(SUNW, (-.9, 0, -.9), (3.2, .85, 3.2), b=.03); k.box(OCH, (-.9, .03, -.9), (3.25, .16, 3.25), b=0); [sunarch(k, (x, .05, .71), .4, .42, 0, 0x5a3a22) for x in (-2.0, -1.3, .2)]; crenel(k, 3.2, 3.2, .85, SUNW, (-.9, -.9), s=.22, h=.18)
    with k.at((-.9, .8, -.9)):
        R = [(1.12, 0), (1.0, .75), (.9, 1.5), (.8, 2.25), (.72, 3.0)]
        for i in range(4): rev(k, [R[i], R[i + 1]], T if i % 2 == 0 else 0xf7f1e2, 16, None, 't' if i % 2 == 0 else 'v', jit=.015)
        [k.box(0x3a3028, (math.sin(a) * r, y, math.cos(a) * r), (.16, .3, .06), (0, a, 0), b=0) for a, r, y in ((0, .97, 1.0), (.7, .88, 1.75), (-.5, .8, 2.4), (.2, .75, 2.65))]; k.cyl(STONE2, (0, 2.98, 0), 1.0, .16, 16); [k.rod(GOLD, (math.sin(a) * .92, 3.12, math.cos(a) * .92), (math.sin(a) * .92, 3.38, math.cos(a) * .92), .022, 4) for a in [i / 12 * TAU for i in range(12)]]; rev(k, [(.94, 3.36), (.94, 3.41)], GOLD, 16); k.cyl(0xf7f1e2, (0, 3.12, 0), .5, .25, 12); k.cyl(0xffd36a, (0, 3.35, 0), .42, .6, 10, m='g'); [k.box(GOLD, (math.sin(a) * .5, 3.3, math.cos(a) * .5), (.07, .75, .07), (0, a, 0), b=0) for a in [i / 6 * TAU for i in range(6)]]; dome(k, (0, 4.02, 0), .62, .5, 0xc8592f, 0xb34c28, 12, 3); k.mark('fire', (0, 3.7, 0)); mast(k, (0, 4.6, 0), 1.0, .85, .52)
    k.box(0x4f9fbf, (1.9, .0, .4), (1.75, .11, 4.6), b=0); [k.box(STONE2, (.95, 0, z), (.18, .16, .9), b=0) for z in (-1.4, -.45, .5, 1.45, 2.35)]; ship(k, (1.9, .08, -.35)); hull(k, (2.05, .1, 1.9), .55, .2, .22, 0x9a6a3c, 8, 3, False, PI / 2); stall_(k, (-1.95, 0, 1.75), 1.35, .12, 'fruit', 0xe9b85e); stall_(k, (-.35, 0, 1.85), 1.3, -.08, 'jar', 0xf4ead2)
    with k.at((.72, 0, .95)): k.rod(WOOD, (0, 0, 0), (0, 1.9, 0), .07, 6); k.beam(WOOD, (-.2, 1.75, 0), (1.0, 2.15, 0), .09, .09, 0); k.beam(WOOD, (0, 1.2, 0), (.55, 1.98, 0), .06, .06, 0); k.rod(ROPE, (.95, 2.12, 0), (.95, 1.2, 0), .016, 4); k.box(CUT, (.95, .95, 0), (.3, .26, .3), (0, .3, 0), b=0)
    [crate(k, (x, 0, z), .32, k.R(-.3, .3), f) for x, z, f in ((.55, 2.35, 0xe6a52e), (.25, 2.6, 0x7fae4a), (-1.1, 2.55, 0xd0342c))]; [jar(k, (-2.5 + i * .25, 0, 2.6), 1.2, [TERRA, TEAL][i % 2]) for i in range(3)]; hang(k, (-.55, .82, .76), .6, .62); mast(k, (-2.6, 0, .95), 1.9, .72, .46); k.mark('spots', (-.9, 0, 2.4), PI)
def ship(k, p):
    with k.at(p, PI / 2): hull(k, (0, 0, 0), 1.35, .46, .5, 0x8a5a32, 12, 4, False); k.box(CUT, (0, .34, 0), (1.9, .04, .7), b=0); k.rod(WOOD, (.1, .1, 0), (.1, 2.1, 0), .045, 6); k.rod(WOOD, (.1, 1.85, -.7), (.1, 1.85, .7), .03, 5)
    with k.at((p[0], p[1] + .75, p[2] - .12), 0):
        for i in range(6): x0, x1 = -.62 + i * 1.24 / 6, -.62 + (i + 1) * 1.24 / 6; t = i % 2 == 0; k.add([(x0, 1.08, 0), (x1, 1.08, 0), (x1, .5, .2), (x0, .5, .2), (x1 * .92, 0, .05), (x0 * .92, 0, .05)], [(0, 3, 2, 1), (1, 2, 3, 0), (3, 5, 4, 2), (2, 4, 5, 3)], T if t else 0xf4ead2, 't' if t else 'v', jit=.01)
def work_2_1(k):                                                        # Große Bibliothek: Kuppelrotunde mit Himmelsringen
    yard(k, 5.8, 5.8, 0xc9c09c); [k.cyl(tint(MARBLE, 1 - i * .02), (0, i * .13, -.35), 2.45 - i * .16, .14, 24) for i in range(3)]; k.cyl(0xf3ead6, (0, .38, -.35), 1.45, 1.75, 20); [column(k, (math.sin(a) * 1.92, .39, -.35 + math.cos(a) * 1.92), 1.55, .11) for a in [i / 16 * TAU for i in range(16)] if abs(math.sin(a / 2)) > .2]; rev(k, [(2.12, 1.93), (2.16, 2.1), (2.1, 2.22), (1.4, 2.3)], MARBLE, 24, p=(0, 0, -.35)); rev(k, [(2.135, 1.97), (2.165, 2.07)], T, 24, None, 't', p=(0, 0, -.35), jit=0); k.cyl(0xf3ead6, (0, 2.1, -.35), 1.5, .55, 20)
    [k.box(GLOW, (math.sin(a) * 1.49, 2.3, -.35 + math.cos(a) * 1.49), (.2, .24, .05), (0, a, 0), b=0, m='g') for a in [i / 12 * TAU for i in range(12)]]; dome(k, (0, 2.64, -.35), 1.5, 1.15, VERDI, 0x70ab96, 20, 5, tip=None)
    with k.at((0, 4.3, -.35)):                                          # Himmelsringe
        k.rod(GOLD, (0, -.55, 0), (0, 0, 0), .06, 6); k.ball(0xffe9a0, (0, .1, 0), .2, 1, m='g')
        for r, rx, rz in ((.62, .3, .2), (.5, 1.2, .5), (.74, .1, 1.2)):
            with k.at((0, .1, 0), 0, 1, rx, rz): k.tube(GOLD, [(math.cos(i / 14 * TAU) * r, 0, math.sin(i / 14 * TAU) * r) for i in range(15)], .03, 4); k.ball(T, (r, 0, 0), .09, 1, m='t')
    k.box(MARBLE, (0, 0, 1.75), (2.2, .4, .95), b=0); [column(k, (x, .4, 2.05), 1.35, .11) for x in (-.9, -.32, .32, .9)]; k.box(MARBLE, (0, 1.75, 1.8), (2.25, .18, .95), b=0); gab(k, (0, 1.93, 1.75), .95, 2.2, .6, MARBLE, PI / 2); broof(k, 'tile', (0, 1.93, 1.7), 1.0, 2.2, .6, 1.5, .1, PI / 2); k.cyl(T, (0, 2.15, 2.25), .17, .04, 12, 1, (PI / 2, 0, 0), m='t'); door(k, (0, .4, 1.15), 0, .5, .95, 'arch', 0x3f78a8); steps(k, (0, 0, 2.45), 1.8, 3, MARBLE, 0, .13, .12)
    [(hang(k, (s * 1.35, 1.8, 1.45), .55, 1.25, s * .55)) for s in (1, -1)]; [statue(k, (s * 1.6, 0, 2.45), 1.05, gold=True) for s in (1, -1)]; [tree(k, (s * 2.5, 0, z), .95, 'cypress') for s in (1, -1) for z in (-2.4,)]; [mast(k, (s * 2.45, 0, 1.5), 2.0, .74, .48) for s in (1, -1)]; k.mark('spots', (0, 0, 2.75), PI)
def work_2_2(k):                                                        # Arena
    yard(k, 5.85, 5.85, 0xcbb07c); n = 24; X, Z = 2.75, 2.6; P = lambda a, f, y: (math.sin(a) * X * f, y, math.cos(a) * Z * f)
    for i in range(n):
        a, b = i / n * TAU, (i + 1) / n * TAU; m_ = (a + b) / 2; gate = i in (0, n - 1); c = [0xe6d3a8, 0xdcc798][i % 2]; H = 1.95 if math.cos(m_) < .45 else 1.35; q = lambda F, c, m='v': k.add(F, [(0, 1, 2, 3)], c, m, jit=.03)
        if not gate:
            q([P(a, 1, 0), P(b, 1, 0), P(b, 1, H), P(a, 1, H)], c); q([P(b, .93, H), P(a, .93, H), P(a, 1, H), P(b, 1, H)], 0xf3e6c4)
            for y in ((.1, 1.05) if H > 1.5 else (.1,)): u, v = a + (b - a) * .22, b - (b - a) * .22; q([P(u, 1.012, y), P(v, 1.012, y), P(v, 1.012, y + .5), P(u, 1.012, y + .5)], 0x5a3a22); k.add([P(u, 1.012, y + .5), P(v, 1.012, y + .5), P(m_, 1.012, y + .68)], [(0, 1, 2)], 0x5a3a22)
            S = 5
            for j in range(S): f0, f1 = .93 - j * .075, .93 - (j + 1) * .075; y0 = H - .12 - j * (H - .6) / S; y1 = H - .12 - (j + 1) * (H - .6) / S; q([P(b, f1, y0), P(a, f1, y0), P(a, f0, y0), P(b, f0, y0)], T if (i % 6 in (2, 3) and j in (1, 2)) else [0xf0e2bf, 0xe2cfa2][j % 2], 't' if (i % 6 in (2, 3) and j in (1, 2)) else 'v'); q([P(b, f1, y1), P(a, f1, y1), P(a, f1, y0), P(b, f1, y0)], 0xc9b183)
            q([P(b, .93 - S * .075, 0), P(a, .93 - S * .075, 0), P(a, .93 - S * .075, .5), P(b, .93 - S * .075, .5)], 0xa8503a)
            if i % 2 == 0: w0 = P(a, .97, H); mast(k, w0, .75, .5, .32) if H > 1.5 or i % 4 == 0 else None
            if H > 1.5 and i % 2 == 1: k.add([P(a, .985, H + .35), P(b, .985, H + .35), P(b, .74, H + .12), P(a, .74, H + .12)], [(0, 1, 2, 3), (3, 2, 1, 0)], T, 't', jit=0); [k.rod(WOOD, P(x, .985, H - .02), P(x, .985, H + .36), .025, 4) for x in (a, b)]
    k.add([P(i / 24 * TAU, .56, .045) for i in range(24)], [tuple(range(24))], 0xe6c98c); [k.box(SUNW, (s * .62, 0, 2.5), (.4, 1.9, .55), b=0) for s in (1, -1)]; k.box(SUNW, (0, 1.3, 2.5), (.9, .6, .55), b=0); gab(k, (0, 1.9, 2.5), .55, 1.65, .4, SUNW, PI / 2); k.gablewall(OCH, (0, 1.9, 2.75), 1.7, .45, .08); k.cyl(T, (0, 2.06, 2.8), .13, .03, 10, 1, (PI / 2, 0, 0), m='t'); [hang(k, (s * .62, 1.75, 2.79), .34, 1.1) for s in (1, -1)]; buckler(k, (0, 1.6, 2.79), .2, T, GOLD)
    [dummy(k, (s * .5, .05, -.3), 1, s * .4) for s in (1, -1)]; rackw(k, (0, .05, -.95), 0, 'bronze', 6, 1.0); k.cyl(STONE2, (0, .04, .55), .22, .12, 8); k.cyl(BRONZE, (0, .14, .55), .16, .14, 8, 1.5); k.ball(EMBER, (0, .33, .55), .17, 1, .1, m='g'); k.mark('fire', (0, .35, .55)); k.mark('spots', (0, .05, 1.0), PI)
def stepgable(k, p, w, h, d, c, n=4, gh=1.1, t=0xf2ead8):
    """Haus mit Treppengiebel zur Straße"""
    with k.at(p):
        k.box(c, (0, 0, 0), (w, h, d), b=0); broof(k, 'brick', (0, h, -.05), d - .1, w - .12, gh * .82, 1.5, .0, PI / 2, ends=False)
        for i in range(n): ww = w * (1 - i / n * .86); k.box(c, (0, h + gh * i / n, d / 2 - .08), (ww, gh / n + .01, .18), b=0); [k.box(t, (s * (ww / 2 - .06), h + gh * (i + 1) / n, d / 2 - .08), (.16, .05, .22), b=0) for s in (1, -1)]
        k.box(t, (0, h - .03, d / 2 + .02), (w + .03, .07, .06), b=0); k.box(t, (0, .92, d / 2 + .02), (w + .03, .06, .06), b=0)
def work_3_0(k):                                                        # Gildenhaus mit Glockenspielturm
    yard(k, 5.85, 5.85, 0x9a8f78); pave(k, (0, 0, 2.1), 5.2, 1.4, 0xa8a090, 0x8f877a); C = [0xc8643c, 0xe0b04e, 0x5f8f86, 0xb5483a]
    for i, x in enumerate((-2.05, -.95, .95, 2.05)): h = [1.75, 2.1, 2.1, 1.75][i]; stepgable(k, (x, 0, -.9), 1.06, h, 2.9, C[i]); [window(k, (x + s * .25, y, .56), 0, .22, .34, True, None, False, 0xf2ead8) for s in (1, -1) for y in ((1.12, 1.6) if h > 2 else (1.15,))]; k.box(0xf2ead8, (x, h + .35, .55), (.2, .3, .05), b=0); k.box(GLOW, (x, h + .39, .565), (.13, .2, .04), b=0, m='g'); sunarch(k, (x, .03, .56), .46, .48, 0, 0x4a3020)
    masonry(k, (0, 0, -.35), 1.15, 3.9, 1.3, 0xc9bda6, 34); k.box(0xf2ead8, (0, 3.85, -.35), (1.35, .13, 1.5), b=0); [k.box(0xc9bda6, (sx * .5, 3.95, -.35 + sz * .56), (.17, .7, .17), b=0) for sx in (1, -1) for sz in (1, -1)]; k.cyl(BRONZE, (0, 4.05, -.35), .3, .4, 10, .5); k.box(0xf2ead8, (0, 4.63, -.35), (1.35, .12, 1.5), b=0); hip(k, (0, 4.72, -.35), 1.3, 1.4, 1.35, 0x4a7f74, VERDI, 5); mast(k, (0, 6.0, -.35), .95, .85, .52)
    k.cyl(GOLD, (0, 3.25, .31), .5, .05, 18, 1, (PI / 2, 0, 0)); k.cyl(0xfff0c8, (0, 3.25, .345), .42, .03, 18, 1, (PI / 2, 0, 0), m='g'); k.beam(DARK, (0, 3.25, .39), (0, 3.58, .39), .05, .02, 0); k.beam(DARK, (0, 3.25, .39), (.22, 3.14, .39), .05, .02, 0); door(k, (0, .04, .31), 0, .6, .95, 'arch', 0x6b3a2a); hang(k, (0, 2.55, .34), .7, 1.05, emblem=GOLD)
    [awn(k, (x, .98, .6), 1.0, .5, .16, 4, T, 0xf4ead2) for x in (-2.05, -.95, .95, 2.05)]; stall_(k, (-1.75, 0, 2.2), 1.35, .1, 'bread'); stall_(k, (1.75, 0, 2.2), 1.35, -.1, 'cloth', 0xf2c04a)
    with k.at((0, 0, 2.2)): k.cyl(STONE2, (0, 0, 0), .3, .2, 10); k.rod(GOLD, (0, .18, 0), (0, 1.1, 0), .045, 6); k.beam(GOLD, (-.5, 1.12, 0), (.5, 1.0, 0), .05, .05, 0); [(k.rod(GOLD, (s * .48, y, 0), (s * .48, y - .4, 0), .012, 3), k.cyl(GOLD, (s * .48, y - .45, 0), .12, .06, 9, 1.5), k.ball(0xf6dd8a if s > 0 else 0xc0503a, (s * .48, y - .35, 0), .09, 0)) for s, y in ((1, 1.0), (-1, 1.12))]
    crate(k, (-.75, 0, 2.6), .3, .2, 0xd0342c); barrel(k, (.8, 0, 2.55)); [mast(k, (s * 2.65, 0, .75), 2.2, .75, .48) for s in (1, -1)]; k.mark('spots', (0, 0, 1.5), PI)
def work_3_1(k):                                                        # Sternwarte mit Messingfernrohr
    yard(k, 5.85, 5.85, 0x8c9a68); c = 0xb9b2a4; R = 1.35
    with k.at((-.55, 0, -.6)):
        k.cyl(tint(c, .85), (0, 0, 0), R * 1.12, .4, 18, .96); k.cyl(c, (0, .36, 0), R, 2.75, 18, .93); [k.box(mix(c, k.pick([STONE2, STONE3]), k.R(0, .6)), (math.sin(a) * R * .975, y, math.cos(a) * R * .975), (.28, .14, .07), (0, a, 0), b=0) for a, y in [(k.R(0, TAU), k.R(.5, 2.8)) for _ in range(26)]]; k.cyl(0xe8dfca, (0, 3.08, 0), R * 1.12, .16, 18); rev(k, [(R * 1.02, 3.22), (R * 1.02, 3.42)], T, 18, None, 't', jit=0)
        [(k.box(0xe8dfca, (math.sin(a) * R * .965, 1.5, math.cos(a) * R * .965), (.36, .85, .06), (0, a, 0), b=0), k.box(0x9fd8ff, (math.sin(a) * R * .985, 1.56, math.cos(a) * R * .985), (.24, .7, .06), (0, a, 0), b=0, m='g')) for a in (-.95, -.1, .75, 1.6, -1.8)]; n, m, r = 16, 5, R * 1.02                 # Kuppel mit Spalt
        for i in range(n):
            if i in (1, 2): continue
            a, b = i / n * TAU, (i + 1) / n * TAU; V = []; [V.extend([(math.sin(q) * r * math.cos(j / m * PI / 2), 3.4 + 1.2 * math.sin(j / m * PI / 2), math.cos(q) * r * math.cos(j / m * PI / 2)) for q in (a, b)]) for j in range(m + 1)]; k.add(V, [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(m)], 0x3f6f8a if i % 2 else 0x4d84a0)
        a0, b0 = 1 / n * TAU, 3 / n * TAU; [k.tube(GOLD, [(math.sin(q) * r * 1.01 * math.cos(j / 6 * PI / 2), 3.4 + 1.22 * math.sin(j / 6 * PI / 2), math.cos(q) * r * 1.01 * math.cos(j / 6 * PI / 2)) for j in range(7)], .05, 5) for q in (a0, b0)]; mid = (a0 + b0) / 2; d = (math.sin(mid) * .72, .69, math.cos(mid) * .72); at = lambda t: (d[0] * t, 3.45 + d[1] * t, d[2] * t)
        k.rod(0x1d2a3a, at(.2), at(.9), .3, 10); k.rod(BRONZE, at(.5), at(1.75), .27, 12); k.rod(GOLD, at(1.7), at(1.85), .33, 12); k.rod(BRONZE, at(1.8), at(2.35), .31, 12, 1.06); k.rod(GOLD, at(2.3), at(2.45), .38, 12); k.rod(0xbfeaff, at(2.42), at(2.47), .31, 12, m='g'); k.ball(GOLD, (0, 4.62, 0), .1, 1); mast(k, (-.15, 4.55, -.1), 1.1, .85, .52)
        hang(k, (-.35 * R, 3.05, R * 1.05), .55, 1.4, -.35)
    frame(k, (1.65, 0, -1.45), 1.9, 1.35, 2.0, 0xf0e6cc, n=3); gab(k, (1.65, 1.35, -1.45), 2.0, 1.9, 1.1, 0xf0e6cc, PI / 2); broof(k, 'slate', (1.65, 1.35, -1.45), 2.0, 1.9, 1.1, 1.5, .18, PI / 2); window(k, (1.65, .5, -.43), 0, .6, .6, True, 0x3f6f8a, True); hang(k, (1.65, 1.75, -.38), .5, .6); door(k, (-.35, .05, .77), .15, .5, .85, 'arch', 0x3f6f8a)
    with k.at((1.6, 0, 1.45)):                                          # Himmelskugel im Garten
        k.cyl(STONE2, (0, 0, 0), .6, .14, 14); k.cyl(c, (0, .12, 0), .22, .45, 10, .8); k.ball(0x4d84a0, (0, 1.12, 0), .24, 1); 
        for r, rx, rz in ((.58, 0, .4), (.58, PI / 2, .2), (.5, .9, 1.1)):
            with k.at((0, 1.12, 0), 0, 1, rx, rz): k.tube(GOLD, [(math.cos(i / 14 * TAU) * r, 0, math.sin(i / 14 * TAU) * r) for i in range(15)], .032, 4)
    [bed(k, (x, 0, z), .9, .4) for x, z in ((-1.9, 1.75), (-.2, 2.3))]; tree(k, (-2.4, 0, -2.3), 1.0, 'apple'); [mast(k, (x, 0, z), 2.0, .76, .5) for x, z in ((-2.6, 1.0), (2.6, .3), (.65, 2.6))]; bench(k, (2.55, 0, 2.2), -.9, .7); path(k, (-.4, 0, 1.8), .7, 1.6, 12); k.mark('spots', (.6, 0, 1.9), PI)
def work_3_2(k):                                                        # Eherner Wächter: Riesenstandbild auf einer Bastion
    yard(k, 5.85, 5.85, 0x857c6c); c = 0xa39b8d; masonry(k, (0, 0, -.2), 4.4, 1.15, 4.0, c, 54); k.box(0xcfc5b2, (0, 1.12, -.2), (4.6, .12, 4.2), b=0); crenel(k, 4.6, 4.2, 1.24, c, (0, -.2), s=.26); [rtower(k, (sx * 2.2, 0, -.2 + sz * 2.0), .48, 1.75, tint(c, 1.05), 10, 8) for sx in (1, -1) for sz in (1, -1)]; [mast(k, (sx * 2.2, 1.8, -.2 + sz * 2.0), 1.0, .75, .48) for sx in (1, -1) for sz in (1, -1)]; steps(k, (0, 0, 2.2), 1.5, 5, 0xb5ad9f, 0, .19, .23); k.box(0xb5ad9f, (0, 0, 1.75), (1.5, 1.2, .5), b=0); [hang(k, (s * 1.35, 1.08, 1.84), .6, .85) for s in (1, -1)]; k.cyl(0x8d867a, (0, 1.2, -.3), 1.45, .35, 8, .94, ph=PI / 8); k.cyl(STONE2, (0, 1.5, -.3), 1.4, .07, 8, ph=PI / 8)
    b1, b2, g = 0xb9803c, 0xd39a50, 0x8a5c2c
    with k.at((0, 1.55, -.35), 0, 1.28):
        for s in (1, -1): k.box(g, (s * .34, 0, .08), (.38, .22, .62), b=.04); k.rod(b1, (s * .34, .18, 0), (s * .3, .95, 0), .17, 8, 1.15); k.ball(b2, (s * .32, .72, .12), (.17, .17, .14), 1); k.rod(b1, (s * .3, .9, 0), (s * .22, 1.5, 0), .21, 8, 1.1)
        k.cyl(b2, (0, 1.2, 0), .58, .45, 10, .72, sq=.75); [k.box(T, (x, .95, z), (.36, .55, .06), (-.08 if z > 0 else .08, 0, 0), b=0, m='t') for x, z in ((0, .4), (0, -.4))]; k.cyl(g, (0, 1.58, 0), .44, .12, 10, sq=.75); k.cyl(b1, (0, 1.66, 0), .4, .85, 10, 1.42, sq=.72); k.ball(b2, (0, 2.15, .28), (.42, .3, .16), 1); k.ball(b1, (0, 2.5, 0), (.56, .16, .36), 1)
        for s in (1, -1): k.ball(b2, (s * .66, 2.42, 0), (.3, .26, .3), 1); k.ball(g, (s * .66, 2.55, 0), (.22, .16, .22), 1)
        k.rod(b1, (.68, 2.35, 0), (.86, 1.75, .12), .15, 8, .95); k.rod(b2, (.86, 1.78, .12), (.5, 1.62, .62), .13, 8, .9); k.rod(b1, (-.68, 2.35, 0), (-.9, 1.8, .1), .15, 8, .95); k.rod(b2, (-.9, 1.82, .1), (-.82, 1.75, .52), .13, 8, .9); k.ball(b2, (.48, 1.62, .66), .14, 1)
        k.box(0xdfe4e8, (.48, .02, .66), (.2, 1.5, .07), b=0); k.box(GOLD, (.48, 1.5, .66), (.62, .11, .14), b=0); k.rod(g, (.48, 1.6, .66), (.48, 1.95, .66), .06, 6); k.ball(GOLD, (.48, 2.0, .66), .1, 1)
        with k.at((-.86, 1.45, .66), -.12): k.add([(-.5, .75, 0), (.5, .75, 0), (.5, 0, 0), (0, -.95, 0), (-.5, 0, 0), (0, .82, .13), (0, -.8, .13)], [(0, 4, 3, 6, 5), (5, 6, 3, 2, 1), (1, 2, 3, 4, 0)], T, 't', jit=0); [k.beam(GOLD, a, b, .07, .07, 0) for a, b in (((-.5, .75, .02), (.5, .75, .02)), ((-.5, .75, .02), (-.5, 0, .02)), ((.5, .75, .02), (.5, 0, .02)), ((-.5, 0, .02), (0, -.95, .02)), ((.5, 0, .02), (0, -.95, .02)))]; k.box(GOLD, (0, -.5, .13), (.09, 1.2, .04), b=0)
        k.rod(g, (0, 2.55, 0), (0, 2.72, 0), .15, 8); k.cyl(b1, (0, 2.68, 0), .27, .34, 10, 1.02); k.cone(b2, (0, 3.02, 0), .29, .3, 10); k.box(0x241a12, (0, 2.84, .24), (.4, .07, .06), b=0); [k.box(0xffc050, (s * .1, 2.85, .262), (.09, .05, .04), b=0, m='g') for s in (1, -1)]; k.box(GOLD, (0, 2.7, .27), (.06, .34, .04), b=0); [k.box(T, (0, 3.18 + math.cos(a) * .16, -.05 - math.sin(a) * .34), (.11, .24, .2), (-a, 0, 0), b=0, m='t') for a in (-.7, -.2, .3, .8, 1.3)]
        W = [(-.6, 2.5, -.3), (.6, 2.5, -.3), (.85, 1.4, -.62), (1.0, .25, -.85), (.4, .12, -1.0), (-.4, .12, -1.0), (-1.0, .25, -.85), (-.85, 1.4, -.62), (0, 1.45, -.75)]; F = [(0, 8, 7), (0, 1, 8), (1, 2, 8), (2, 3, 4, 8), (8, 4, 5), (8, 5, 6, 7)]; k.add(W, F + [tuple(reversed(f)) for f in F], T, 't', jit=.02)
    [(k.cyl(STONE2, (s * 1.25, 0, 2.6), .22, .5, 8, .8), k.cyl(BRONZE, (s * 1.25, .48, 2.6), .17, .16, 8, 1.6), k.ball(EMBER, (s * 1.25, .7, 2.6), .18, 1, .1, m='g'), k.mark('fire', (s * 1.25, .7, 2.6))) for s in (1, -1)]; rackw(k, (-2.3, 0, 2.55), PI - .3, 'steel', 5, .9); rackw(k, (2.3, 0, 2.55), PI + .3, 'steel', 5, .9); k.mark('spots', (0, 0, 2.7), PI)
def bigbanner(k, p, w, h, ry=0, lean=.0, n=8):
    """Riesiges Tuch in Spielerfarbe mit Goldborte und Stern"""
    with k.at(p, ry, 1, -lean):
        m = 6; wv = lambda i, j: .07 * math.sin(i * 1.7 + j * .9) * (j / m); pt = lambda i, j: (-w / 2 + w * i / n, -h * j / m - (h * .13 * (1 - abs(i / n * 2 - 1)) if j == m else 0), wv(i, j)); V = [pt(i, j) for j in range(m + 1) for i in range(n + 1)]; q = lambda i, j: j * (n + 1) + i
        k.add(V, [(q(i, j), q(i, j + 1), q(i + 1, j + 1), q(i + 1, j)) for j in range(m) for i in range(n)] + [(q(i + 1, j), q(i + 1, j + 1), q(i, j + 1), q(i, j)) for j in range(m) for i in range(n)], T, 't', jit=.015); k.rod(GOLD, (-w / 2 - .2, .02, 0), (w / 2 + .2, .02, 0), .07, 8); [k.ball(GOLD, (s * (w / 2 + .22), .02, 0), .13, 1) for s in (1, -1)]; [k.tube(GOLD, [(pt(i, j)[0], pt(i, j)[1], pt(i, j)[2] + .02) for j in range(m + 1)], .035, 4) for i in (0, n)]; k.tube(GOLD, [(pt(i, m)[0], pt(i, m)[1], pt(i, m)[2] + .02) for i in range(n + 1)], .035, 4)
        with k.at((0, -h * .42, .14)): V = [(math.sin(i / 16 * TAU) * (w * (.3 if i % 4 == 0 else .2 if i % 2 == 0 else .1)), math.cos(i / 16 * TAU) * (w * (.3 if i % 4 == 0 else .2 if i % 2 == 0 else .1)), 0) for i in range(16)] + [(0, 0, .07)]; k.add(V, [(i, 16, (i + 1) % 16) for i in range(16)] + [((i + 1) % 16, 16, i) for i in range(16)], GOLD)
def wonder(k):                                                          # Himmelsbanner, 5×5 Zellen
    yard(k, 7.35, 7.35, 0xb0a890); k.ao = 1.8; c, c2, l = 0xe4dccb, 0xc9bfa9, 0xf5efe2; [k.box(tint(c2, 1 - i * .02), (0, i * .16, 0), (6.9 - i * .5, .17, 6.9 - i * .5), b=0) for i in range(3)]; [steps(k, (math.sin(a) * 3.25, 0, math.cos(a) * 3.25), 2.0, 4, l, a, .17, .12) for a in (0, PI / 2, -PI / 2)]
    for sx in (1, -1):
        for sz in (1, -1):                                              # Ecktürme mit Strebebögen
            x, z = sx * 2.45, sz * 2.45; k.cyl(c2, (x, .4, z), .62, .4, 8, .95, ph=PI / 8); k.cyl(c, (x, .7, z), .5, 2.6, 8, .88, ph=PI / 8); k.cyl(GOLD, (x, 3.26, z), .56, .1, 8, ph=PI / 8); k.cone(0x3f6f8a, (x, 3.34, z), .52, 1.35, 8, ph=PI / 8); k.ball(GOLD, (x, 4.7, z), .09, 1); mast(k, (x, 4.65, z), .95, .75, .48); a = math.atan2(sx, sz); [k.box(0xffe29a, (x + math.sin(a) * .455, 1.6, z + math.cos(a) * .455), (.16, .75, .05), (0, a, 0), b=0, m='g')]; P = [(x * (1 - t) + sx * .95 * t, 2.35 + 1.9 * math.sin(t * PI / 2), z * (1 - t) + sz * .95 * t) for t in [i / 5 for i in range(6)]]; [k.beam(l, P[i], P[i + 1], .26, .24, 0) for i in range(5)]
    T_ = [(1.75, .45, 2.2), (1.45, 2.65, 1.9), (1.18, 4.55, 1.7), (.92, 6.25, 1.35)]
    for i, (r, y, h) in enumerate(T_):
        k.cyl(mix(c, l, i / 3), (0, y, 0), r, h, 8, .9, ph=PI / 8); k.cyl(GOLD, (0, y + h - .05, 0), r * 1.0, .12, 8, ph=PI / 8); k.cyl(l, (0, y + h + .04, 0), r * 1.06, .12, 8, ph=PI / 8); n = 8
        for j in range(n): a = j / n * TAU + PI / 8; k.box(l, (math.sin(a) * r * .95, y, math.cos(a) * r * .95), (.16, h * .96, .16), (0, a, 0), b=0); k.cone(GOLD, (math.sin(a) * r * .98, y + h + .15, math.cos(a) * r * .98), .09, .42, 4)
        for j in range(n): a = j / n * TAU; (j % 2 or i == 3) and k.box(0xffe29a, (math.sin(a) * r * .885, y + h * .25, math.cos(a) * r * .885), (.24 if i < 3 else .18, h * .48, .05), (0, a, 0), b=0, m='g')
    k.cyl(l, (0, 7.7, 0), .7, .25, 8, 1.25, ph=PI / 8); [k.cone(GOLD, (math.sin(a) * .8, 7.9, math.cos(a) * .8), .11, .6, 4, (math.cos(a) * .25, 0, -math.sin(a) * .25)) for a in [i / 8 * TAU for i in range(8)]]; k.cone(0x3f6f8a, (0, 7.95, 0), .62, 1.6, 8, ph=PI / 8); k.rod(GOLD, (0, 9.4, 0), (0, 9.9, 0), .06, 6); k.ball(0xfff0b8, (0, 10.0, 0), .24, 1, m='g'); [k.cone(0xffe08a, (math.sin(a) * .18, 10.0 + math.cos(a) * .18, 0), .08, .42, 4, (0, 0, -a), m='g') for a in [i / 8 * TAU for i in range(8)]]
    [bigbanner(k, (math.sin(a) * 1.28, 6.95, math.cos(a) * 1.28), w, h, a, .2) for a, w, h in ((0, 1.9, 5.1), (PI, 1.9, 5.1), (PI / 2, 1.6, 4.4), (-PI / 2, 1.6, 4.4))]; arch = lambda a: (k.box(GOLD, (math.sin(a) * 1.72, .45, math.cos(a) * 1.72), (1.05, 1.35, .2), (0, a, 0), b=0), k.box(0x3a2a1c, (math.sin(a) * 1.8, .45, math.cos(a) * 1.8), (.8, 1.15, .12), (0, a, 0), b=0)); [arch(a) for a in (0, PI / 2, -PI / 2)]
    for a in (0, PI / 2, PI, -PI / 2):                                  # Wimpelketten zwischen den Ecktürmen
        with k.at((0, 0, 0), a): P = [(-2.2 + 4.4 * i / 10, 3.1 - .55 * math.sin(i / 10 * PI), 2.62) for i in range(11)]; k.tube(ROPE, P, .018, 3); [k.add([(P[i][0] - .13, P[i][1], 2.63), (P[i][0] + .13, P[i][1], 2.63), (P[i][0], P[i][1] - .34, 2.65)], [(0, 1, 2), (2, 1, 0)], T if i % 2 else GOLD, 't' if i % 2 else 'v', jit=0) for i in range(1, 10)]
    [(k.cyl(c2, (s * 1.45, 0, 3.35), .2, .55, 8, .8), k.cyl(GOLD, (s * 1.45, .53, 3.35), .16, .16, 8, 1.6), k.ball(0xffc050, (s * 1.45, .76, 3.35), .18, 1, .1, m='g'), k.mark('fire', (s * 1.45, .76, 3.35))) for s in (1, -1)]; k.mark('spots', (0, 0, 3.5), PI)
ALL = {n: f for n, f in list(globals().items()) if callable(f) and (n.startswith('work_') or n == 'wonder')}
