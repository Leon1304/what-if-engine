# Mittelalter: Fachwerk, Schiefer, Naturstein, Mühlen, Schmieden. Vorderseite +z.
from parts import *
from age1 import hip
CREAMP, ROSE, SAGE, SKY, MUST = 0xf2e7cc, 0xe3b7a0, 0xc9d3ad, 0xb9cfdc, 0xe6c26a
def fach(k, p, w, d, h, rh=.75, rk='brick', inf=CREAMP, ry=0, up=0, wins=2, dr=True, ch=True, sh=0x6f8f4f, fl=True, gable=True):
    """Fachwerkhaus, optional mit auskragendem Obergeschoss (up = Höhe)"""
    with k.at(p, ry):
        frame(k, (0, 0, 0), w, h, d, inf, n=wins + 1); xs = [-w / 2 + w * (i + .5) / (wins + 1) for i in range(wins + 1)]
        for i, x in enumerate(xs):
            if dr and i == wins // 2 + (wins % 2): door(k, (x, .03, d / 2 + .02), 0, .34, .6)
            else: window(k, (x, h * .46, d / 2 + .02), 0, .21, .26, True, sh, fl and k.r.random() < .7)
        for s in (1, -1): window(k, (s * (w / 2 + .02), h * .46, 0), s * PI / 2, .2, .24, True, sh)
        W, D, H = w, d, h
        if up:
            W, D, H = w + .2, d + .2, h + up; [k.box(DARK, (x, h - .03, 0), (.08, .09, D + .06), b=0) for x in [-w / 2 + .06 + i * (w - .12) / 5 for i in range(6)]]
            with k.at((0, h + .05, 0)): frame(k, (0, 0, 0), W, up - .05, D, inf, n=wins + 2, skirt=.02); [window(k, (-W / 2 + W * (i + .5) / (wins + 2), up * .34, D / 2 + .02), 0, .2, .25, True, sh if i % 2 else None, fl and i % 2 == 0) for i in range(wins + 2)]; [window(k, (s * (W / 2 + .02), up * .34, z), s * PI / 2, .18, .22) for s in (1, -1) for z in ((0,) if D < 1.2 else (-D * .22, D * .22))]
        for s in (1, -1):
            with k.at((s * (W / 2 - .03), H, 0), PI / 2):
                k.gablewall(inf, (0, 0, 0), D, rh, .07); k.box(DARK, (0, 0, 0), (.07, rh * .92, .1), b=0); [k.beam(DARK, (q * D * .28, 0, 0), (0, rh * .6, 0), .06, .1, 0) for q in (1, -1)]
        roof(k, rk, (0, H, 0), W, D, rh, .17, sag=.03)
        if ch: chimney(k, (w * .28, H + rh * .35, -D * .18), rh * .75 + .12, k.pick([STONE, BRICK]))
        return H + rh
def dormer(k, p, rk='brick', inf=CREAMP):
    with k.at(p): k.box(inf, (0, 0, 0), (.34, .3, .5), b=0); window(k, (0, .05, .26), 0, .17, .18); [k.box(DARK, (s * .17, 0, .24), (.05, .3, .05), b=0) for s in (1, -1)]; 
    with k.at((p[0], p[1] + .3, p[2]), PI / 2): roof(k, rk, (0, 0, 0), .5, .36, .2, .07)
def sign(k, p, c=0xd9b04a, kind='disc', ry=0):
    with k.at(p, ry): k.rod(IRON, (0, 0, 0), (0, 0, .32), .014, 4); k.box(WOOD2, (0, -.24, .2), (.03, .2, .22), b=0); k.cyl(c, (.02, -.14, .2), .07, .012, 8, 1, (0, 0, -PI / 2)) if kind == 'disc' else k.box(c, (.02, -.18, .2), (.012, .08, .12), b=0)
def stall(k, p, w=.8, ry=0, c=0xb5382e, goods='bread'):
    with k.at(p, ry):
        [k.box(WOOD, (x * w / 2, 0, z * .24), (.05, .62 if z > 0 else .78, .05), b=0) for x in (1, -1) for z in (1, -1)]; k.box(WOOD2, (0, .28, .02), (w + .04, .05, .46), b=0); k.box(WOOD, (0, .04, .22), (w, .22, .03), b=0); n = max(4, round(w / .13)); [tile(k, c if i % 2 else 0xf4ead2, (-w / 2 + w * (i + .5) / n, .72, 0), w / n, .72, .025, (.27, 0, 0)) for i in range(n)]
        for i in range(8): x, z = k.R(-.42, .42) * w, k.R(-.12, .18); k.blob(0xc98a45, (x, .36, z), (.06, .04, .045), 0, .08) if goods == 'bread' else k.ball(k.pick([0xd0342c, 0xe6a52e, 0x7fae4a]), (x, .36, z), .04, 0)

def home(k, l, v):
    yard(k, 2.8, 2.8, 0x9c8a66); path(k, (0, 0, 1.12), .7, .3, 7)
    if v == 0:                                                          # Fachwerkhaus, wächst in die Höhe und bekommt Erker
        fach(k, (0, 0, -.22), 1.55 + l * .08, 1.35, .88, .72 + l * .05, 'brick', CREAMP, 0, 0 if l == 1 else .72, 2)
        if l == 1: fence(k, (-1.25, 1.2), (-.4, 1.22), 'picket', .26); bush(k, (.95, 0, .85), .18, 0xe84393); barrel(k, (-1.05, 0, .45))
        if l > 1: bed(k, (-.7, 0, 1.02), .8, .22); barrel(k, (1.1, 0, .6)); crate(k, (1.05, 0, .95), .24, .3, 0xd0342c); lantern(k, (.28, .62, .62), 1)
        if l > 2: dormer(k, (-.35, 1.82, .42)); dormer(k, (.4, 1.82, .42)); vine(k, (-.72, 0, .52), .5, 1.3, 20, 0xe84393); k.box(0xb5382e, (.62, .85, .66), (.2, .42, .02), b=0); fence(k, (.3, 1.25), (1.2, 1.2), 'picket', .24)
    elif v == 1:                                                        # Steinhaus mit Quergiebel
        w = 1.5 + l * .1; masonry(k, (0, 0, -.25), w, .9 if l < 3 else 1.45, 1.35, 0xa8a093, 22 + l * 5); H = .9 if l < 3 else 1.45
        with k.at((0, 0, -.25)):
            for s in (1, -1):
                with k.at((s * (w / 2 - .04), H, 0), PI / 2): k.gablewall(0xa8a093, (0, 0, 0), 1.35, .78, .08)
            roof(k, 'slate', (0, H, 0), w, 1.35, .78, .16); chimney(k, (-w * .32, H + .3, -.2), .72, STONE2)
        door(k, (-.28, .03, .44), 0, .36, .62, 'arch'); window(k, (.38, .4, .44), 0, .24, .28, True, 0x3f6f9a, True); [window(k, (s * (w / 2 + .01), .4, -.25), s * PI / 2, .2, .26, True, 0x3f6f9a) for s in (1, -1)]; bush(k, (1.05, 0, .7), .2, 0xf2b705)
        if l == 3: [window(k, (x, 1.0, .44), 0, .22, .26, True, 0x3f6f9a, True) for x in (-.5, 0, .5)]
        if l > 1:
            with k.at((.42, H if l < 3 else 1.45, .2)): pass
            fach(k, (.95, 0, .38), .75, 1.05, .78, .42, 'slate', CREAMP, 0, 0, 1, False, False, 0x3f6f9a, True); bed(k, (-.75, 0, 1.1), .8, .25); vine(k, (-.66, 0, .43), .3, 1.0, 14)
        if l > 2: [k.rod(IRON, (-.28, .95, .44), (-.28, .95, .75), .012, 4)]; lantern(k, (-.28, .8, .72), 1.1); wall(k, (-1.3, 1.25), (-.5, 1.28), .22, .14); wall(k, (-1.3, -.4), (-1.3, 1.25), .22, .14); tree(k, (-1.05, 0, .45), .6, 'apple')
    else:                                                               # Bunte Giebelhäuser (Giebel zur Straße)
        n = 1 if l == 1 else 2; col = [SKY, ROSE, MUST, SAGE]
        for i in range(n):
            x = 0 if n == 1 else (-.66, .62)[i]; w = 1.35 if n == 1 else 1.2; h = (.9 if n == 1 else .85); up = 0 if l == 1 else .7 if (i == 0 or l > 2) else .0
            with k.at((x, 0, -.2), 0):
                d = 1.5; frame(k, (0, 0, 0), w, h, d, col[(l + i * 2 + 1) % 4], n=2); door(k, (-.25, .03, d / 2 + .02), 0, .32, .6); window(k, (.3, .4, d / 2 + .02), 0, .22, .28, True, 0x8f3f2c, True); H = h
                if up: 
                    with k.at((0, h, 0)): frame(k, (0, 0, .05), w + .1, up, d + .14, col[(l + i * 2 + 1) % 4], n=3, skirt=.02); [window(k, (q, up * .32, d / 2 + .14), 0, .2, .25, True, 0x8f3f2c, q > 0) for q in (-.3, .3)]
                    H = h + up
                W = w + (.1 if up else 0)
                with k.at((0, H, .03), PI / 2): [k.gablewall(col[(l + i * 2 + 1) % 4], (s * (d / 2), 0, 0), .001, .001, .001) if False else None for s in (1,)]; roof(k, 'brick' if i == 0 else 'slate', (0, 0, 0), d + .1, W, .82, .14, sag=.02)
                for s in (1, -1):
                    with k.at((0, H, .03 + s * (d / 2 + (.04 if up else -.03)))): k.gablewall(col[(l + i * 2 + 1) % 4], (0, 0, 0), W, .82, .07); k.box(DARK, (0, 0, 0), (.07, .74, .1), b=0); [k.beam(DARK, (q * W * .3, 0, 0), (0, .52, 0), .06, .1, 0) for q in (1, -1)]; window(k, (0, .16, s * .05), 0 if s > 0 else PI, .18, .22)
                chimney(k, (w * .24, H + .32, -.35), .62, BRICK)
        if l == 1: barrel(k, (.9, 0, .5)); fence(k, (.3, 1.2), (1.2, 1.15), 'picket', .26); bed(k, (-.8, 0, .95), .6, .25)
        if l > 1: sign(k, (.72, 1.0, .62), 0xd9b04a); bed(k, (0, 0, 1.0), .5, .2); crate(k, (1.2, 0, .85), .22, .2)
        if l > 2: stall(k, (-.75, 0, 1.05), .75, 0, 0x3f6f9a, 'fruit'); lantern(k, (.05, 1.25, .75), 1.1); k.rod(0xd9c79a, (-.9, 1.5, .72), (.9, 1.5, .72), .008, 3); [k.tri(k.pick([0xb5382e, 0xf2b705, 0x3f6f9a]), [(-.8 + i * .2, 1.5, .73), (-.68 + i * .2, 1.5, .73), (-.74 + i * .2, 1.36, .74)]) for i in range(9)]
    k.mark('spots', (0, 0, 1.35), PI)

def barn(k, p, w, d, h, rh, rk='thatch', c=0x9a4a34, ry=0):
    with k.at(p, ry):
        k.box(STONE, (0, 0, 0), (w + .06, .14, d + .06)); stones(k, w + .07, .14, d + .07, 8); k.box(tint(c, .7), (0, .14, 0), (w - .04, h - .14, d - .04), b=0); n = int(w / .13)
        for s in (1, -1): [k.box(mix(c, 0x6b3626, k.R(0, .6)), (-w / 2 + w * (i + .5) / n, .12, s * d / 2), (w / n * .93, h - .12, .04), b=0) for i in range(n)]
        m = int(d / .13)
        for s in (1, -1): [k.box(mix(c, 0x6b3626, k.R(0, .6)), (s * w / 2, .12, -d / 2 + d * (i + .5) / m), (.04, h - .12 + rh * (1 - abs(2 * (i + .5) / m - 1)) * .97, d / m * .93), b=0) for i in range(m)]
        k.box(0x2b1c12, (0, .1, d / 2 + .02), (.62, h - .22, .03), b=0); [k.box(WOOD2, (s * .5, .08, d / 2 + .06), (.36, h - .2, .04), (0, -s * .45, 0), b=0) for s in (1, -1)]; [k.beam(0xe8dcc0, (s * .36, .14, d / 2 + .1), (s * .62, h - .2, d / 2 + .0), .04, .02, 0) for s in (1, -1)]; k.blob(STRAW, (0, .16, d / 2 + .05), (.22, .14, .12), 0, .2)
        roof(k, rk, (0, h, 0), w, d, rh, .18)
def food(k, l, v):                                                      # Bauernhof: Dreifelder oder Obst und Vieh
    yard(k, 4.35, 4.35, 0x8f7a4e)
    if v == 0:
        wheat(k, (-1.05, 0, 1.25), 1.95, 1.4, 0xe0b84e, .32); veg(k, (-1.05, 0, -.35), 1.9, 1.2, 'cabbage'); l > 1 and veg(k, (1.2, 0, 1.45), 1.5, 1.0, 'root')
        if l == 1: barn(k, (1.05, 0, -1.1), 1.4, 1.2, .8, .6, 'thatch', 0xa87a48); haystack(k, (-.3, 0, -1.6)); haystack(k, (-.95, 0, -1.65), .8); cart(k, (1.0, 0, .6), .4, 'hay'); fence(k, (.1, 1.95), (2.0, 1.95))
        else: barn(k, (1.05, 0, -1.05), 1.7, 1.4, 1.0, .75, 'thatch' if l == 2 else 'brick'); haystack(k, (-.45, 0, -1.6)); haystack(k, (-1.1, 0, -1.65), .85); cart(k, (1.4, 0, .45), .4, 'hay')
        if l > 2: k.cyl(0xa8a093, (-.3, 0, -1.1), .36, 1.3, 12, 1); [k.cyl(IRON, (-.3, y, -1.1), .37, .04, 12) for y in (.3, .8)]; conic(k, SLATE, tint(SLATE, 1.25), (-.3, 1.3, -1.1), .46, .45, 12, 3, .05, fine=1.2); fence(k, (-2.0, 2.02), (2.0, 2.02), 'picket', .26); [k.rod(WOOD, (-1.05, 0, .5), (-1.05, .9, .5), .03, 5), k.rod(WOOD, (-1.35, .68, .5), (-.75, .68, .5), .022, 5), k.ball(STRAW, (-1.05, .95, .5), .1, 1), k.box(0x3f6f9a, (-1.05, .4, .5), (.22, .34, .12)), k.cone(DARK, (-1.05, 1.0, .5), .16, .16, 7)]
    else:
        fence(k, (.1, .1), (2.0, .1)); fence(k, (2.0, .1), (2.0, 1.95)); fence(k, (.1, .1), (.1, 1.95)); fence(k, (.1, 1.95), (1.3, 1.95)); k.box(0x7fa64a, (1.05, .0, 1.02), (1.85, .045, 1.8), b=0); k.box(WOOD, (1.6, .04, .4), (.55, .14, .2)); k.box(0x4f9fbf, (1.6, .15, .4), (.47, .04, .13), b=0); [sheep(k, (x, .04, z), r) for x, z, r in ((.6, .6, .4), (1.2, 1.3, 2.1), (.55, 1.5, -1), (1.65, .95, 3.5))[: 2 + l]]
        [tree(k, (-1.6 + (i % 2) * 1.05, 0, 1.55 - (i // 2) * .95), .92, 'apple') for i in range(min(6, 2 + l * 2))]; basket(k, (-1.1, 0, .95), 1.2, 0xd0342c)
        barn(k, (1.0, 0, -1.05), 1.4 + l * .12, 1.2, .78 + l * .08, .6, 'thatch' if l < 3 else 'slate', [0xa87a48, 0x9a4a34, 0x4f6f86][l - 1])
        if l > 1: well(k, (-.15, 0, -.35)); haystack(k, (-.35, 0, -1.65), .9); cart(k, (-1.2, 0, -1.55), .2, 'hay')
        if l > 2: fach(k, (-1.15, 0, -1.15), 1.2, 1.0, .75, .5, 'slate', CREAMP, 0, 0, 1); [crate(k, (-.25 + i * .28, 0, 1.85), .22, .1 * i, 0xd0342c) for i in (-1, -2)]
    for x, z, r in ((-.05, 1.1, -1.5), (-1.0, .42, PI), (.05, .0, 0)): k.mark('spots', (x, 0, z), r)
def sheep(k, p, ry=0, s=1., c=0xf2ede0):
    with k.at(p, ry, s): k.blob(c, (0, .2, 0), (.11, .1, .16), 1, .12); k.blob(0x3a3230, (0, .24, .18), (.045, .05, .065), 1, .03); [k.box(0x3a3230, (x * .06, 0, z * .09), (.028, .13, .028), b=0) for x in (1, -1) for z in (1, -1)]; [k.blob(0x3a3230, (q * .055, .27, .16), (.03, .012, .018), 0) for q in (1, -1)]

def wood(k, l, v):                                                      # Sägewerk
    yard(k, 4.3, 2.8, 0x9a7a4c); s = 1 if v == 0 else -1; pile(k, (-s * 1.4, 0, -.6), 3 + (l > 1), 4 + (l > 1), 1.15, .09); planks(k, (-s * 1.35, 0, .8), 4 + l * 2, .55, 1.15); [k.box(CUT, (s * k.R(-.8, .4), .045, k.R(.2, 1.2)), (k.R(.04, .1), .012, .035), (0, k.R(0, 3), 0), b=0) for _ in range(14)]
    with k.at((s * -.2, 0, .55)): [k.box(DARK, (x, 0, z), (.07, .34, .07), b=0) for x in (-.5, .5) for z in (-.17, .17)]; k.box(WOOD2, (0, .33, 0), (1.25, .05, .44), b=0); log(k, (-.2, .37, 0), .9, .08)
    with k.part('saw', (s * -.05, .4, .55), [0, 0, -9]): k.cyl(0xc9ccd0, (0, 0, -.012), .27, .024, 18, 1, (PI / 2, 0, 0), jit=.02); k.cyl(IRON, (0, 0, -.03), .07, .06, 8, 1, (PI / 2, 0, 0)); [k.box(0xe2e5e8, (math.cos(a) * .27, math.sin(a) * .27 - .02, 0), (.05, .04, .02), (0, 0, a), b=0) for a in [i / 14 * TAU for i in range(14)]]
    if l == 1: [k.box(WOOD, (s * x, 0, z), (.1, 1.05, .1)) for x in (.55, 1.95) for z in (-1.05, .2)]; roof(k, 'shingle', (s * 1.25, 1.05, -.42), 1.4, 1.25, .5, .18); planks(k, (s * 1.25, 0, -.45), 4, .5, 1.0); k.cyl(BARK, (s * 1.35, 0, .9), .18, .24, 9, .92)
    else:
        barn(k, (s * 1.15, 0, -.5), 1.6, 1.3, 1.0 if l == 2 else 1.2, .65, 'shingle' if l == 2 else 'brick', WOOD2); cart(k, (s * 1.35, 0, .95), .15, 'wood')
        with k.part('wheel', (s * (1.15 + .95), .5, -.5), [1.2, 0, 0]):     # Wasserrad
            for q in (-.1, .1): [k.beam(DARK, (q, 0, 0), (q, math.sin(a) * .52, math.cos(a) * .52), .04, .04, 0) for a in [i / 8 * TAU for i in range(8)]]; [k.beam(WOOD, (q, math.sin(a) * .5, math.cos(a) * .5), (q, math.sin(a + TAU / 12) * .5, math.cos(a + TAU / 12) * .5), .035, .06, 0) for a in [i / 12 * TAU for i in range(12)]]
            [k.box(WOOD2, (0, math.sin(a) * .52 - .06, math.cos(a) * .52), (.24, .12, .025), (-a, 0, 0), b=0) for a in [i / 12 * TAU for i in range(12)]]; k.cyl(IRON, (-.16, 0, 0), .05, .32, 8, 1, (0, 0, -PI / 2))
    if l > 2: chimney(k, (s * .75, 1.45, -.75), .6, BRICK); [k.box(WOOD, (s * x, 0, .95), (.07, .95, .07), b=0) for x in (-.75, .35)]; [k.box(WOOD, (s * x, 0, .15), (.07, 1.15, .07), b=0) for x in (-.75, .35)]; shed(k, 'shingle', (s * -.2, .95, .52), 1.25, .85, .2, .1); sign(k, (s * 1.15, .95, .18), 0xc9ccd0)
    for x, z, r in ((-s * .6, 1.08, PI), (s * .3, 1.05, PI), (-s * 1.35, .3, 0)): k.mark('spots', (x, 0, z), r)

def stone(k, l, v):                                                     # Bauhütte der Steinmetze
    yard(k, 4.3, 2.8, 0xaaa08c); s = 1 if v == 0 else -1
    for i in range(4 + l * 2): k.box(mix(STONE2, STONE, k.R()), (-s * (1.75 - (i % 4) * .38), (i // 4) * .22, -.85 + k.R(-.03, .03)), (.35, .22, .36), (0, k.R(-.06, .06), 0), b=.02)
    [k.rock(k.pick([STONE, STONE2]), (-s * k.R(.9, 2.0), 0, k.R(.4, 1.15)), k.R(.08, .18), 11) for _ in range(8)]; table(k, (s * .1, 0, .6), .7, .42, .34); k.box(STONE2, (s * .1, .34, .6), (.36, .2, .26)); k.rod(WOOD, (s * .3, .36, .72), (s * .42, .56, .78), .018, 5); k.box(IRON, (s * .42, .54, .78), (.12, .06, .06), b=0)
    with k.at((-s * .85, 0, -.1)): k.beam(WOOD, (0, 0, 0), (0, 1.5, 0), .13, .13); k.beam(WOOD, (0, 1.42, 0), (s * .85, 1.62, .25), .09, .09); k.beam(WOOD, (0, 1.0, 0), (s * .42, 1.5, .12), .06, .06); [k.beam(DARK, (x, .02, z), (0, .5, 0), .07, .07) for x, z in ((.35, .3), (-.35, .3), (.3, -.3), (-.3, -.3))]; k.rod(0xd9c79a, (s * .82, 1.6, .24), (s * .82, .95, .24), .012, 4); k.box(STONE2, (s * .82, .7, .24), (.3, .25, .25))
    if l == 1: [k.box(WOOD, (s * x, 0, z), (.1, 1.0, .1)) for x in (.75, 1.95) for z in (-1.05, .15)]; roof(k, 'shingle', (s * 1.35, 1.0, -.45), 1.2, 1.2, .48, .18); [k.box(STONE2, (s * 1.35 + x, 0, -.5), (.3, .4, .3)) for x in (-.25, .2)]
    if l > 1: fach(k, (s * 1.2, 0, -.5), 1.5, 1.2, .85, .6, 'slate', 0xd8d0c0, 0, 0, 2) if v == 0 or l == 2 else (masonry(k, (s * 1.2, 0, -.5), 1.5, 1.0, 1.2, STONE2, 24), roof(k, 'slate', (s * 1.2, 1.0, -.5), 1.5, 1.2, .65), door(k, (s * 1.2, 0, .12), 0, .36, .62, 'arch'))
    if l > 2:
        with k.at((s * 1.85, 0, .75)): k.box(STONE2, (0, 0, 0), (.36, .3, .36)); k.blob(STONE, (0, .46, 0), (.14, .18, .12), 1, .06); k.ball(STONE, (0, .68, .06), .1, 1); [k.add([(q * .1, .5, -.05), (q * .42, .78, -.12), (q * .3, .42, -.1)], [(0, 1, 2), (2, 1, 0)], STONE) for q in (1, -1)]; [k.cone(STONE, (q * .05, .74, .04), .03, .1, 5) for q in (1, -1)]
        cart(k, (s * 1.0, 0, 1.0), .15, 'stone'); [k.cyl(STONE2, (-s * (1.5 - i * .35), 0, .95), .12, .5 - i * .1, 10, 1) for i in range(2)]; chimney(k, (s * 1.55, 1.2, -.75), .55, STONE)
    for x, z, r in ((s * .1, 1.1, PI), (-s * .4, .4, -PI / 2 * s), (s * .95, .5, PI)): k.mark('spots', (x, 0, z), r)

def know(k, l, v):                                                      # Schreibstube → Schule → Universität
    yard(k, 2.8, 2.8, 0xa59a80); path(k, (0, 0, 1.15), .6, .25, 6)
    if v == 0:
        w = 1.5 + l * .12; H = .95 + (l > 1) * .25; masonry(k, (-.12, 0, -.3), w, H, 1.3, 0xb7a992, 24)
        with k.at((-.12, 0, -.3)):
            for s in (1, -1):
                with k.at((s * (w / 2 - .04), H, 0), PI / 2): k.gablewall(0xb7a992, (0, 0, 0), 1.3, .85, .08)
            roof(k, 'slate', (0, H, 0), w, 1.3, .85, .15)
        door(k, (-.12, .03, .37), 0, .36, .64, 'arch', 0x3f6f9a)
        for x in (-.62, .4): gothic(k, (x - .02, .3, .36), .2, .42 + (l > 1) * .12)
        if l > 1: with_tower(k, (w / 2 - .02, 0, .1), .62, H + .75, l)
        if l == 1: k.box(WOOD, (0, H + .75, -.3), (.22, .3, .22)); hip(k, (0, H + 1.05, -.3), .34, .34, .4, SLATE, tint(SLATE, 1.25), 3); table(k, (.9, 0, .8), .45, .3, .28); k.box(0xf2e8cf, (.9, .29, .8), (.16, .03, .12), (0, .3, 0), b=0)
        if l > 2: [k.beam(STONE2, (-.12 + x, 0, .52), (-.12 + x, .85, .38), .11, .13) for x in (-w / 2 + .08, -.28, .28)]; bed(k, (-.75, 0, 1.05), .8, .25); statue2(k, (.35, 0, 1.15), .6)
    else:
        fach(k, (0, 0, -.35), 1.65 + l * .1, 1.2, .85, .65, 'slate', SKY, 0, .7 if l > 1 else 0, 2, sh=0xb5382e)
        if l == 1: bench(k, (.85, 0, .8), -.3, .5); [k.box(k.pick([0xb5382e, 0x3f6f9a, 0x6f9a4f]), (-.95, .03 + i * .05, .8), (.2, .05, .15), (0, k.R(-.3, .3), 0), b=0) for i in range(4)]
        if l > 1: k.box(CREAMP, (0, 1.5, .25), (.5, .62, .3), b=0); k.cyl(0xf7f2e2, (0, 1.82, .4), .17, .03, 14, 1, (PI / 2, 0, 0)); k.cyl(DARK, (0, 1.82, .395), .2, .03, 14, 1, (PI / 2, 0, 0)); k.box(DARK, (0, 1.82, .44), (.018, .13, .012), b=0); k.box(DARK, (.04, 1.82, .44), (.09, .018, .012), b=0); hip(k, (0, 2.12, .25), .62, .44, .4, 0xb1543a, 0x8f3f2c, 3)
        if l > 2: k.cyl(0xb7a992, (1.05, 0, -.75), .34, 2.3, 12, 1); [window(k, (1.05 + math.sin(a) * .33, y, -.75 + math.cos(a) * .33), a, .14, .24) for a, y in ((0.2, .6), (.9, 1.2), (.2, 1.75))]; k.ball(0x5f8f86, (1.05, 2.3, -.75), .38, 2); k.rod(0xd9b04a, (1.05, 2.45, -.6), (1.3, 2.85, -.25), .05, 7, 1.3); bed(k, (-.8, 0, .95), .7, .25); [torch(k, (s * .4, 0, 1.15), .5) for s in (1, -1)]
    for x, z, r in ((-.45, 1.2, PI), (.5, 1.15, PI)): k.mark('spots', (x, 0, z), r)
def gothic(k, p, w=.2, h=.45, ry=0):
    with k.at(p, ry): k.box(STONE2, (0, -.04, 0), (w + .09, h, .05), b=0); k.box(STONE2, (0, h - .09, 0), (w * .85, w * .85, .05), (0, 0, PI / 4), b=0); k.box(GLOW, (0, 0, .015), (w, h - .06, .03), b=0, m='g'); k.box(0xff9a5a, (0, h * .3, .02), (w * .95, h * .16, .03), b=0, m='g'); k.box(0x7ab0ff, (0, h * .58, .02), (w * .95, h * .14, .03), b=0, m='g'); k.box(STONE3, (0, 0, .03), (.025, h - .04, .03), b=0)
def with_tower(k, p, w, h, l):
    with k.at(p):
        masonry(k, (0, 0, 0), w, h, w, 0xb7a992, 12); gothic(k, (0, h - .62, w / 2), .16, .36); gothic(k, (w / 2, h - .62, 0), .16, .36, PI / 2); k.box(STONE2, (0, h, 0), (w + .12, .09, w + .12)); hip(k, (0, h + .09, 0), w + .12, w + .12, .8 + l * .1, SLATE, tint(SLATE, 1.25), 5); k.rod(0xd9b04a, (0, h + .9 + l * .1, 0), (0, h + 1.2 + l * .1, 0), .012, 4); k.ball(0xd9b04a, (0, h + 1.02 + l * .1, 0), .045, 0)
def statue2(k, p, s=1.):
    with k.at(p, 0, s): k.box(STONE2, (0, 0, 0), (.4, .12, .4)); k.box(STONE, (0, .12, 0), (.28, .3, .28)); k.cyl(0x5f8f86, (0, .42, 0), .12, .42, 8, .6); k.ball(0x5f8f86, (0, .92, 0), .075, 1); k.box(0x5f8f86, (0, .68, .1), (.14, .1, .03), (-.4, 0, 0), b=0)

def tower(k, l, v):                                                     # Wehrturm
    yard(k, 2.6, 2.6, 0x9c937f); H = 1.35 + l * .45; c = 0xa8a093 if v == 0 else 0xb9a88a
    if v == 0:
        w = 1.15; masonry(k, (0, 0, -.1), w + .2, .35, w + .2, STONE3, 12); masonry(k, (0, .3, -.1), w, H - .3, w, c, 26 + l * 6); [k.box(tint(c, 1.06), (math.sin(a) * (w / 2 + .03) + math.cos(a) * x, H - .12, math.cos(a) * (w / 2 + .03) - math.sin(a) * x - .1), (.1, .14, .16), (0, a, 0), b=0) for a in (0, PI / 2, PI, -PI / 2) for x in (-.42, -.14, .14, .42)]; k.box(tint(c, 1.08), (0, H, -.1), (w + .3, .13, w + .3))
        [k.box(mix(c, STONE2, k.R()), (math.sin(a) * (w / 2 + .09) + math.cos(a) * x, H + .13, math.cos(a) * (w / 2 + .09) - math.sin(a) * x - .1), (.22, .22, .12), (0, a, 0)) for a in (0, PI / 2, PI, -PI / 2) for x in (-w / 2, -.0, w / 2)]; zf = w / 2 - .1
        if l > 1: [k.box(WOOD, (sx * .42, H + .13, -.1 + sz * .42), (.07, .62, .07), b=0) for sx in (1, -1) for sz in (1, -1)]; hip(k, (0, H + .72, -.1), w + .34, w + .34, .55, 0xb1543a, 0x8f3f2c)
        else: banner(k, (.3, H + .13, -.4), .9, 0x3f6f9a, .34)
    else:
        r = .62; k.cyl(STONE3, (0, 0, -.1), r + .14, .34, 14, .95); k.cyl(c, (0, .3, -.1), r, H - .3, 14, .96); [k.box(mix(c, k.pick([STONE2, STONE3]), k.R(0, .6)), (math.sin(a) * r * .97, k.R(.4, H - .25), math.cos(a) * r * .97 - .1), (k.R(.14, .26), k.R(.08, .13), .06), (0, a, 0), b=.015) for a in [k.R(0, TAU) for _ in range(34)]]; k.cyl(tint(c, 1.08), (0, H, -.1), r + .16, .13, 14, 1); zf = r - .1
        [k.box(mix(c, STONE2, k.R()), (math.sin(a) * (r + .1), H + .13, math.cos(a) * (r + .1) - .1), (.2, .22, .11), (0, a, 0)) for a in [i / 8 * TAU for i in range(8)]]
        if l > 1: [k.box(WOOD, (math.sin(a) * .5, H + .13, math.cos(a) * .5 - .1), (.07, .6, .07), (0, a, 0), b=0) for a in [i / 5 * TAU + .6 for i in range(5)]]; conic(k, SLATE, tint(SLATE, 1.25), (0, H + .7, -.1), r + .24, .85, 14, 5, .05, fine=1.3); banner(k, (0, H + 1.5, -.1), .5, 0xb5382e, .28, l=.2)
        else: k.cyl(IRON, (0, H + .13, -.1), .1, .2, 8, 1.9); k.ball(EMBER, (0, H + .35, -.1), .13, 0, .2, m='g'); k.mark('fire', (0, H + .36, -.1))
    door(k, (0, .04, zf + .02), 0, .36, .62, 'arch'); [k.box(0x241d18, (math.sin(a) * (zf + .115 if v == 0 else .61), y, math.cos(a) * (zf + .115 if v == 0 else .61) - .1), (.07, .26, .03), (0, a, 0), b=0) for y in ([.95, 1.4, 1.85][: l]) for a in (0, PI / 2, -PI / 2)]
    if l > 1: k.box([0xb5382e, 0x3f6f9a][v], (.34, H * .42, zf + .02), (.22, .6, .02), b=0); k.box(0xd9b04a, (.34, H * .42 + .26, zf + .035), (.11, .11, .012), (0, 0, PI / 4), b=0); wall(k, (-1.25, 1.15), (-.45, 1.2), .3, .18); wall(k, (.45, 1.2), (1.25, 1.15), .3, .18); barrel(k, (-.95, 0, .75))
    if l > 2: [torch(k, (s * .42, 0, 1.0), .7) for s in (1, -1)]; [k.rod(WOOD, (.95 + i * .07, 0, .75), (.85 + i * .07, 1.0, .68), .014, 4) or k.cone(0xc9ccd0, (.85 + i * .07, 1.0, .68), .025, .1, 4) for i in range(4)]; [k.rock(STONE3, (-1.05 + (i % 2) * .16, (i // 2) * .12, .35), .09, 10) for i in range(4)]
    k.mark('spots', (0, H + .14, .15), 0)

def mill(k, l, v):                                                      # Windmühle: Bock-, Turm-, Holländermühle
    yard(k, 2.8, 2.8, 0xa89468); H = 1.35 + l * .22; R = .95 + l * .1
    if v == 0: k.cyl(STONE, (0, 0, -.1), .72, .3, 12, .95); k.cyl(CREAMP, (0, .28, -.1), .66, H - .28, 12, .7); [k.box(mix(STONE, STONE2, k.R()), (math.sin(a) * .7, k.R(.02, .2), math.cos(a) * .7 - .1), (.2, .1, .06), (0, a, 0), b=.015) for a in [i / 10 * TAU for i in range(10)]]; conic(k, 0x8a5a3c, 0x6f4630, (0, H, -.1), .58, .55, 12, 4, .05, fine=1.3); zf = .36
    else: k.box(STONE, (0, 0, -.1), (1.1, .25, 1.1)); stones(k, 1.1, .25, 1.1, 10); k.cyl(WOOD, (0, .25, -.1), .74, H - .25, 8, .68, ph=PI / 8); [k.box(mix(WOOD2, WOOD, k.R()), (math.sin(a) * (.7 - f * .2), .25 + f * (H - .3), math.cos(a) * (.7 - f * .2) - .1), ((.56 - f * .17), .07, .03), (-.2, a, 0), b=0) for a in [i / 8 * TAU for i in range(8)] for f in [j / 8 for j in range(8)]]; hip(k, (0, H, -.1), 1.0, 1.15, .5, SLATE, tint(SLATE, 1.25)); zf = .4
    door(k, (0, .03, .6 if v == 0 else .52), 0, .34, .6); [window(k, (math.sin(a) * .52, H * .55, math.cos(a) * .52 - .1), a, .18, .22) for a in (.9, -.9)]
    if l > 1: k.cyl(WOOD2, (0, H * .52, -.1), 1.0, .05, 14); [k.rod(WOOD, (math.sin(a) * .96, H * .52, math.cos(a) * .96 - .1), (math.sin(a) * .96, H * .52 + .24, math.cos(a) * .96 - .1), .018, 4) for a in [i / 14 * TAU for i in range(14)]]; [k.beam(WOOD, (math.sin(a) * .92, H * .52, math.cos(a) * .92 - .1), (math.sin(a) * .6, H * .28, math.cos(a) * .6 - .1), .05, .05, 0) for a in [i / 7 * TAU for i in range(7)]]
    z = 1.08 if l > 1 else zf + .42; k.cyl(DARK, (0, H + .08, zf - .1), .05, z - zf + .12, 7, 1, (PI / 2, 0, 0))
    with k.part('sails', (0, H + .08, z), [0, 0, .9]):
        k.cyl(DARK, (0, 0, -.05), .09, .12, 8, 1, (PI / 2, 0, 0))
        for q in range(4):
            with k.at((0, 0, 0), 0, 1, 0, q * PI / 2 + .3): k.box(DARK, (0, 0, 0), (.05, R, .04), b=0); [k.box(WOOD2, (.12, .22 + i * .13, .0), (.24, .02, .02), b=0) for i in range(int((R - .22) / .13) + 1)]; k.box(WOOD2, (.24, .22, 0), (.02, R - .24, .02), b=0); k.add([(.02, .24, .012), (.23, .24, .03), (.23, R - .03, .03), (.02, R - .03, .012)], [(0, 1, 2, 3), (3, 2, 1, 0)], [0xf4ecd8, 0xe9d5b0, 0xd8604a][(v + l) % 3] if q % 2 else 0xf4ecd8)
    sack(k, (.75, 0, .75)); sack(k, (.95, 0, .6), 0xe4d4b0); l > 1 and [sack(k, (.85 + i * .12, 0, .95 - i * .1), 0xd2b98a, .9) for i in range(2)]; l > 2 and (cart(k, (-.75, 0, 1.05), .1, 'hay'), k.cyl(STONE2, (1.05, 0, .1), .24, .1, 12)); wheat(k, (-1.05, 0, .3), .4, .8, 0xe0b84e, .26) if l == 1 else None
    k.mark('spots', (.45, 0, 1.1), PI); k.mark('spots', (-.5, 0, 1.15), PI)

def bakery(k, l, v):
    yard(k, 2.8, 2.8, 0xb09a72)
    if v == 0: fach(k, (-.1, 0, -.35), 1.6 + l * .08, 1.2, .88, .65, 'brick', MUST if l < 3 else ROSE, 0, 0 if l < 3 else .68, 2, sh=0x8f3f2c)
    else: masonry(k, (-.1, 0, -.35), 1.6 + l * .08, .95, 1.2, 0xc9b493, 20); roof(k, 'thatch' if l == 1 else 'brick', (-.1, .95, -.35), 1.6 + l * .08, 1.2, .68); [k.gablewall(0xc9b493, (0, 0, 0), .001, .001, .001) if False else None]; door(k, (-.35, .03, .27), 0, .36, .62, 'arch', 0x8f3f2c); window(k, (.35, .38, .27), 0, .3, .3, True, 0x8f3f2c, True); _gab(k, (-.1, .95, -.35), 1.6 + l * .08, 1.2, .68, 0xc9b493)
    with k.at((.95, 0, .35)):                                           # Backofen
        k.cyl(STONE, (0, 0, 0), .36, .24, 12, 1); k.ball(0xc07a52, (0, .24, 0), (.34, .32, .34), 2, .02, (0, 0, 0)); k.box(0x2b1c12, (0, .24, .27), (.22, .17, .12), b=0); k.box(EMBER, (0, .26, .3), (.16, .07, .1), b=0, m='g'); [k.box(BRICK, (math.cos(a) * .14, .3 + math.sin(a) * .13, .32), (.08, .06, .07), (0, 0, a - PI / 2), b=0) for a in [PI * (i + .5) / 5 for i in range(5)]]; k.cyl(BRICK, (0, .5, -.12), .08, .34, 7, .9); k.mark('smoke', (0, .9, -.12))
    stall(k, (-.6, 0, .9), .8, 0, [0xb5382e, 0xd98a2e][v]); sack(k, (.5, 0, .62), 0xe9ddc0); sign(k, (.45, .95, .35), 0xd9a04a)
    if l > 1: stall(k, (.35, 0, 1.15), .62, 0, 0x3f6f9a); barrel(k, (1.2, 0, -.2)); sack(k, (1.2, 0, .9), 0xe9ddc0)
    if l > 2: chimney(k, (-.7, 1.2 if v else 1.95, -.55), .7, BRICK); bed(k, (-1.1, 0, .25), .25, .6, 0, 6); lantern(k, (.1, .75, .55), 1.1)
    k.mark('spots', (.95, 0, .95), PI); k.mark('spots', (-.6, 0, .5), 0)
def _gab(k, p, w, d, rh, c):
    for s in (1, -1):
        with k.at((p[0] + s * (w / 2 - .04), p[1], p[2]), PI / 2): k.gablewall(c, (0, 0, 0), d, rh, .08)

def mine(k, l, v):                                                      # Stollen mit Lore
    yard(k, 4.3, 2.8, 0x8a7a68); s = 1 if v == 0 else -1
    for i in range(15): a = i / 15; k.rock(k.pick([0x8a8178, STONE3, 0x9a8a7a]), (-s * (1.9 - a * 2.2), 0, -.75 + k.R(-.25, .25)), (k.R(.3, .46), k.R(.5, .95) * (1 + l * .12) * (1.15 - abs(a - .45)), k.R(.3, .42)), 14)
    x0 = -s * .95; k.box(0x1c1512, (x0, 0, -.42), (.78, .85, .4), b=0); [k.box(WOOD, (x0 + q * .42, 0, -.18), (.13, .88, .15)) for q in (1, -1)]; k.box(WOOD2, (x0, .85, -.18), (1.12, .15, .18)); [k.beam(WOOD, (x0 + q * .42, .6, -.1), (x0 + q * .2, .86, -.1), .06, .06, 0) for q in (1, -1)]; lantern(k, (x0 + .3, .62, -.04), 1.1)
    [k.box(DARK, (x0, .03, -.1 + i * .2), (.5, .03, .07), b=0) for i in range(7)]; [k.box(IRON, (x0 + q * .15, .055, .45), (.03, .03, 1.35), b=0) for q in (1, -1)]
    with k.at((x0, .03, .62)): k.box(IRON, (0, .12, 0), (.36, .24, .48)); k.box(0x2b2420, (0, .34, 0), (.3, .02, .42), b=0); [k.rock(k.pick([0xb0703c, 0x6d5a52]), (k.R(-.1, .1), .33, k.R(-.15, .15)), .08, 9) for _ in range(6)]; [k.cyl(DARK, (q * .17 - .02, .07, z), .07, .04, 8, 1, (0, 0, -PI / 2)) for q in (1, -1) for z in (-.15, .15)]
    [k.rock(k.pick([0xb0703c, 0x8a5a3c, 0x6d5a52]), (s * k.R(.0, .6), 0, k.R(.3, 1.0)), k.R(.08, .15), 10) for _ in range(6 + l * 3)]
    if l == 1: [k.rod(WOOD, (s * .9 + i * .16, 0, .1), (s * .9 + i * .2, .6, -.05), .02, 5) or k.box(IRON, (s * .9 + i * .2, .58, -.05), (.24, .045, .045), (0, 0, .1), b=0) for i in range(3)]; barrel(k, (s * 1.6, 0, .2)); crate(k, (s * 1.55, 0, .75), .28, .2); [k.box(WOOD, (s * x, 0, z), (.08, .85, .08), b=0) for x in (.8, 1.9) for z in (-1.0, -.2)]; shed(k, 'shingle', (s * 1.35, .85, -.6), 1.2, .9, .25)
    if l > 1:                                                           # Förderturm
        with k.at((s * 1.2, 0, -.45)): [k.beam(WOOD, (x * .5, 0, z * .5), (x * .2, 1.75, z * .2), .09, .09) for x in (1, -1) for z in (1, -1)]; [k.beam(WOOD, (x * .42, .5, .42), (-x * .3, 1.15, .32), .05, .05, 0) for x in (1, -1)]; k.box(WOOD, (0, 1.72, 0), (.62, .09, .62)); k.cyl(0x1c1512, (0, .02, 0), .26, .02, 10); [k.box(mix(STONE, STONE2, k.R()), (math.sin(a) * .34, 0, math.cos(a) * .34), (.2, .2, .12), (0, a, 0)) for a in [i / 9 * TAU for i in range(9)]]; k.rod(0xd9c79a, (0, 1.95, 0), (0, .2, 0), .012, 4); l > 2 and roof(k, 'slate', (0, 2.2, 0), .75, .75, .4, .1); [k.box(WOOD, (x * .3, 1.8, 0), (.07, .42, .07), b=0) for x in (1, -1)]
        with k.part('wind', (s * 1.2, 2.05, -.45), [1.6, 0, 0]): k.cyl(DARK, (-.035, 0, 0), .24, .07, 12, 1, (0, 0, -PI / 2)); [k.box(IRON, (0, -.2, 0), (.09, .4, .04), (a, 0, 0), b=0) if False else k.beam(IRON, (.04, 0, 0), (.04, math.sin(a) * .22, math.cos(a) * .22), .03, .03, 0) for a in [i / 4 * TAU for i in range(4)]]
        crate(k, (s * 1.8, 0, .75), .28, .2); barrel(k, (s * 1.85, 0, .3))
    if l > 2: cart(k, (s * .75, 0, 1.05), .15, 'ore'); torch(k, (x0 - .65, 0, .1), .65); torch(k, (x0 + .65, 0, .1), .65)
    k.mark('spots', (x0 + .5, 0, .35), -.6); k.mark('spots', (s * .35, 0, 1.15), PI)

def smith(k, l, v):
    yard(k, 2.8, 2.8, 0x83786a); s = 1 if v == 0 else -1; masonry(k, (-s * .35, 0, -.5), 1.35, .95 + (l > 2) * .25, 1.15, 0x9a9088, 20); H = .95 + (l > 2) * .25; roof(k, 'slate' if v == 0 else 'shingle', (-s * .35, H, -.5), 1.35, 1.15, .62, .15); _gab(k, (-s * .35, H, -.5), 1.35, 1.15, .62, 0x9a9088); door(k, (-s * .55, .03, .1), 0, .34, .6, 'arch'); window(k, (-s * .05, .38, .08), 0, .2, .24)
    [k.box(WOOD, (s * x, 0, z), (.1, .95, .1)) for x in (.4, 1.2) for z in (.22,)]; k.box(WOOD, (s * 1.2, 0, -.8), (.1, 1.1, .1)); shed(k, 'slate' if v == 0 else 'shingle', (s * .82, .95, -.38), .95, 1.15, .28, .1)
    with k.at((s * .85, 0, -.3)): k.box(BRICK, (0, 0, 0), (.62, .42, .55)); stones(k, .62, .4, .55, 8, BRICK, s=.7); k.box(EMBER, (0, .4, .03), (.42, .06, .36), b=0, m='g'); [k.ball(EMBER if i % 2 else 0x3a2a24, (k.R(-.16, .16), .46, k.R(-.1, .16)), .055, 0, .2, m='g' if i % 2 else 'v') for i in range(7)]; k.mark('fire', (0, .46, 0))
    chimney(k, (s * .85, .42, -.5), 1.35 + l * .15, BRICK, .34, False)
    with k.at((s * .75, 0, .55)): k.cyl(BARK, (0, 0, 0), .13, .26, 8, .92); k.box(IRON, (0, .26, 0), (.14, .07, .12)); k.box(0x6d737c, (0, .33, 0), (.34, .09, .15)); k.cone(0x6d737c, (.17, .375, 0), .065, .16, 6, (0, 0, -PI / 2))
    k.cyl(WOOD, (s * 1.15, 0, .55), .15, .26, 9, 1.1); k.cyl(0x4f8fae, (s * 1.15, .22, .55), .14, .02, 9); k.rod(WOOD, (s * .62, .42, .6), (s * .8, .6, .72), .016, 4)
    with k.at((-s * .9, 0, .75)): k.box(WOOD, (0, 0, 0), (.6, .08, .16), b=0); k.box(WOOD, (0, .42, 0), (.6, .05, .05), b=0); [k.box(WOOD, (q * .28, 0, 0), (.05, .46, .08), b=0) for q in (1, -1)]; [k.box(0xc9ccd0, (-.2 + i * .14, .06, .04), (.045, .52, .015), (-.1, 0, 0), b=0) or k.box(0xd9b04a, (-.2 + i * .14, .5, .03), (.11, .025, .03), b=0) for i in range(2 + l)]
    if l > 1: k.cyl(0x6d737c, (-s * .95, .62, .11), .16, .03, 12, .8, (PI / 2, 0, 0)); sign(k, (-s * .1, .88, .1), 0x6d737c); crate(k, (-s * 1.2, 0, .25), .24, .2); barrel(k, (s * .25, 0, 1.0), .85)
    if l > 2: [torch(k, (s * x, 0, 1.15), .55) for x in (.2, 1.25)]; cart(k, (-s * .65, 0, 1.15), 0, 'ore')
    k.mark('spots', (s * .42, 0, .6), PI / 2 * s); k.mark('spots', (s * .85, 0, .2), PI)
