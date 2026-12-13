# Steinzeit: Zelte, Reisighütten, Mammutbein, Findlinge. Jede Funktion (k, l, v): Stufe 1–3, Variante. Vorderseite +z, Boden y = 0.
from parts import *

def tent(k, p, r=.62, h=1.15, n=8, hide=HIDE, ry=0, mark_=True):
    with k.at(p, ry):
        T = [(math.sin(i / n * TAU) * r * (1 if i % 2 else .94), 0, math.cos(i / n * TAU) * r * (1 if i % 2 else .94)) for i in range(n)]; top = (0, h, 0)
        for i in range(n):
            a, b = T[i], T[(i + 1) % n]; rows = 3
            for j in range(rows):
                f, g = j / rows, (j + 1) / rows; sag = .035 * (1 - f); q = lambda P, t, s_=0: tuple(P[m] + (top[m] - P[m]) * t * .93 * (1 if m != 1 else 1) for m in range(3)); m1 = [(q(a, f)[m] + q(b, f)[m]) / 2 * (1 - sag if m != 1 else 1) for m in range(3)]
                c = mix(hide, k.pick([HIDE2, 0xc9a878, hide]), k.R(0, .7)); A, B, C, D = q(a, f), q(b, f), q(b, g), q(a, g)
                if i == 0 and j == 0: continue                                  # Eingang
                k.add([A, tuple(m1), B, C, D], [(0, 1, 4), (1, 3, 4), (1, 2, 3), (4, 1, 0), (4, 3, 1), (3, 2, 1)], c)
            k.rod(WOOD, (a[0] * 1.02, 0, a[2] * 1.02), (-a[0] * .16, h * 1.14, -a[2] * .16), .02, 5, .8)
        m = ((T[0][0] + T[1][0]) / 2, 0, (T[0][2] + T[1][2]) / 2)
        with k.at(m, math.atan2(m[0], m[2])): k.box(0x2b1c12, (0, 0, -.1), (r * .62, h * .34, .03), (-.5, 0, 0), b=0); k.box(tint(hide, .8), (r * .3, .02, .02), (r * .28, h * .36, .03), (-.45, .5, .1), b=0)
        for i in range(0, n, 2): k.rock(STONE, (T[i][0] * 1.08, 0, T[i][2] * 1.08), k.R(.06, .09), 9)
        [k.box(BONE, (math.sin(a) * r * .62, h * .3, math.cos(a) * r * .62), (.1, .05, .012), (-.5, a, 0), b=0) for a in (1.2, 2.6, 4.4)]
        if mark_: k.mark('smoke', (0, h * 1.1, 0))
def hut(k, p, r=.8, h=.6, rh=.8, ry=0, wallk='wattle', c=STRAW, bones=False):
    """Rundhütte: Wand aus Flechtwerk, Steinen oder Knochen, Kegeldach"""
    with k.at(p, ry):
        n = 16
        for i in range(n):
            a = (i + .5) / n * TAU; x, z = math.sin(a) * r, math.cos(a) * r
            if abs((a + PI) % TAU - PI) < .42: continue
            with k.at((x, 0, z), a):
                if wallk == 'stone': [k.box(mix(STONE, k.pick([STONE2, STONE3]), k.R(0, .8)), (k.R(-.02, .02), j * .15, 0), (TAU * r / n * k.R(.92, 1.08), .155, .17), (0, k.R(-.08, .08), 0), b=.025) for j in range(int(h / .15))]
                else:
                    k.box(mix(0xb48a5a, MUD, k.R(0, .4)), (0, 0, 0), (TAU * r / n * 1.04, h, .08), b=0); k.rod(WOOD, (-.09, 0, .04), (-.09, h + .06, .04), .026, 5); [k.box(mix(WOOD2, BARK, k.R()), (0, y, .05 if (i + j) % 2 else .035), (TAU * r / n, .035, .03), b=0) for j, y in enumerate([.1, .22, .34, .46])]
        for s in (1, -1): k.rod(BONE if bones else DARK, (s * r * .42, 0, r * .95), (s * r * .3 if bones else s * r * .42, h + .16, r * 1.02), .045, 6, .7)
        k.rod(BONE if bones else DARK, (-r * .46, h + .1, r * 1.0), (r * .46, h + .1, r * 1.0), .04, 6); k.box(0x2b1c12, (0, 0, r * .8), (r * .8, h, .03), b=0); k.box(HIDE2, (r * .22, .05, r * .95), (r * .34, h * .95, .03), (0, .35, .05), b=0)
        conic(k, c, STRAW2, (0, h, 0), r * 1.28, rh, 15, 5); k.mark('smoke', (0, h + rh + .05, 0))
def rack(k, p, ry=0, kind='fish', w=.8):
    with k.at(p, ry):
        for s in (1, -1): k.rod(WOOD, (s * w / 2, 0, .12), (s * w / 2, .6, 0), .022, 5); k.rod(WOOD, (s * w / 2, 0, -.12), (s * w / 2, .6, 0), .022, 5)
        k.rod(WOOD2, (-w / 2 - .06, .57, 0), (w / 2 + .06, .57, 0), .02, 5)
        for i in range(int(w / .13)):
            x = -w / 2 + .08 + i * .13
            if kind == 'fish': k.blob(0x8fb0b8, (x, .44, 0), (.028, .1, .018), 0); k.box(0x7a9aa2, (x, .5, 0), (.05, .05, .008), b=0)
            elif kind == 'meat': k.blob(0xa8443a, (x, .46, 0), (.03, .08, .03), 0, .2)
            elif kind == 'herb': k.cone(LEAF, (x, .36, 0), .045, .18, 5)
        if kind == 'hide': k.add([(-w * .4, .55, .02), (w * .4, .55, .02), (w * .32, .12, .06), (0, .04, .07), (-w * .34, .14, .06)], [(0, 4, 3, 2, 1), (1, 2, 3, 4, 0)], k.pick([HIDE, HIDE2, 0xc9a878]))
def tusks(k, p, w=.7, h=.8, ry=0):
    with k.at(p, ry): [k.tube(BONE, [(s * w / 2, 0, 0), (s * w * .62, h * .35, 0), (s * w * .52, h * .7, 0), (s * w * .2, h, 0)], [.05, .045, .035, .012], 6) for s in (1, -1)]
def skull(k, p, s=1.): 
    with k.at(p, 0, s): k.blob(BONE, (0, .08, 0), (.09, .08, .11), 1, .04); k.box(BONE, (0, .02, .1), (.08, .06, .12)); [k.ball(0x2b1c12, (q * .04, .09, .08), .022, 0) for q in (1, -1)]; [k.tube(BONE, [(q * .07, .12, 0), (q * .17, .15, .02), (q * .2, .25, .03)], [.02, .016, .006], 5) for q in (1, -1)]

def home(k, l, v):
    yard(k, 2.5 + l * .12, 2.5 + l * .12, 0x9a7a4c)
    if v == 0:                                                          # Fellzelte
        tent(k, (-.15 if l > 1 else 0, 0, -.2), .72 + l * .08, 1.2 + l * .12, 8, HIDE, .4)
        if l > 1: tent(k, (.75, 0, .35), .48, .85, 7, 0xc09a6a, .1, False); rack(k, (-.85, 0, .8), .5, 'hide')
        if l > 2: tusks(k, (-.1, 0, .85), .6, .75); tent(k, (-.85, 0, -.75), .42, .75, 7, HIDE2, 1.2, False); k.add([(-.5, 1.0, .1), (.6, .9, .35), (.4, .75, .8), (-.6, .8, .6)], [(0, 1, 2, 3), (3, 2, 1, 0)], 0xc9a878); skull(k, (.3, 0, 1.12))
        bench(k, (.5, 0, 1.0), .3, .45); basket(k, (-.35, 0, 1.05), 1, 0xb03040)
    elif v == 1:                                                        # Rundhütte
        hut(k, (0, 0, -.12), .72 + l * .07, .45 + l * .06, .7 + l * .12, .12, 'wattle' if l < 3 else 'stone')
        if l > 1: fence(k, (-1.2, 1.15), (-.45, 1.2)); fence(k, (.45, 1.2), (1.2, 1.15)); jar(k, (.95, 0, .55), 1.1, 0xa9713f); jar(k, (1.1, 0, .3), .8, 0x8d5a33); bush(k, (-1.05, 0, .7), .16, 0xf2b705)
        if l > 2: fence(k, (1.2, 1.15), (1.25, -.6)); fence(k, (-1.2, 1.15), (-1.25, -.6)); rack(k, (-.95, 0, -.95), 2.4, 'herb', .6); [flower(k, (x, 0, 1.28)) for x in (-1, -.8, -.6, .6, .8, 1)]; skull(k, (0, 1.02, .9), .8)
        log(k, (.75, 0, .95), .5, .07, .5)
    else:                                                               # Mammutknochen und Felle
        r = .74 + l * .07; n = 9
        with k.at((0, 0, -.12)):
            for i in range(n):
                a = (i + .5) / n * TAU
                if abs((a + PI) % TAU - PI) < .3: continue
                x, z = math.sin(a), math.cos(a); k.tube(BONE, [(x * r, 0, z * r), (x * r * 1.06, .4, z * r * 1.06), (x * r * .72, .82 + l * .05, z * r * .72), (x * .12, 1.05 + l * .07, z * .12)], [.05, .045, .035, .02], 5); k.rock(STONE2, (x * r * 1.15, 0, z * r * 1.15), k.R(.08, .13), 10)
            for q in range(3):
                for i in range(n * 2):
                    a = (i + q * .5) / n / 2 * TAU
                    if q == 0 and abs((a + PI) % TAU - PI) < .42: continue
                    f = (q + .5) / 3; rr = r * (1.0 - f ** 2 * .72); y = (.95 + l * .06) * math.sin(f * PI / 2) * .92
                    with k.at((math.sin(a) * rr, y, math.cos(a) * rr), a): tile(k, mix(k.pick([HIDE, HIDE2, 0xc9a878]), 0x5a3c24, k.R(0, .4)), (0, 0, 0), rr * TAU / n / 2 * 1.15, .52, .05, (1.25 - f * 1.05, 0, k.R(-.06, .06)))
            k.box(0x2b1c12, (0, 0, r * .78), (.42, .52, .04), b=0); tusks(k, (0, 0, r * 1.05), .56, .72 + l * .08); k.mark('smoke', (0, 1.2 + l * .07, 0))
        if l > 1: skull(k, (0, .86 + l * .08, r * .95), 1.1); rack(k, (.95, 0, .85), -.4, 'meat', .6); [k.rock(STONE, (x, 0, 1.15), .1, 9) for x in (-.9, -.7, -.5)]
        if l > 2: banner(k, (-1.0, 0, .8), 1.15, 0x9c3b26, .2); wall(k, (-1.25, -.9), (-1.25, .7), .2, .16); wall(k, (1.25, -.9), (1.25, .5), .2, .16); k.ball(0x9c3b26, (.9, .05, -.6), .08, 1); jar(k, (-.8, 0, 1.1), 1.1, 0x8d5a33)
        fire(k, (.62, 0, 1.0), .7)
    k.mark('spots', (0, 0, 1.2), PI)

def food(k, l, v):                                                      # Sammelgarten: Beeren, Wurzeln, Trockengestelle
    yard(k, 3.6 + l * .2, 3.6 + l * .2, 0x93743f); kinds = ['berry', 'root', 'herb'] if v == 0 else ['root', 'berry', 'cabbage']
    beds = [(-1.15, -.95), (-1.15, .75), (.35, -.95)][: max(2, l)] if v == 0 else [(-1.1, .85), (.45, .85), (-1.1, -.7)][: max(2, l)]
    for i, (x, z) in enumerate(beds): veg(k, (x, 0, z), 1.3, 1.25, kinds[i])
    if l == 1: bush(k, (.1, 0, 1.3), .2, 0xc0303a); bush(k, (.35, 0, -.6), .24, 0xc0303a if v else 0x8e44ad); log(k, (.2, 0, -1.4), .8, .09, .4); [k.rock(STONE, (k.R(-.2, .6), 0, k.R(-1.2, .0)), k.R(.05, .1), 9) for _ in range(6)]; plant(k, (-.2, 0, .1), .2)
    if v == 0:
        rack(k, (1.35, 0, 1.2), .1, 'fish', .9); rack(k, (1.5, 0, .3), 1.4, 'meat' if l > 1 else 'herb', .8); basket(k, (.5, 0, 1.45), 1.2); basket(k, (.8, 0, 1.6), 1, 0x8e44ad)
        for i in range(3 + l * 2): a = i * 2.4; bush(k, (1.5 + math.cos(a) * .3, 0, -1.4 + math.sin(a) * .35), .17, 0xc0303a)
        if l > 1: fence(k, (-1.95, 1.75), (.0, 1.8)); fence(k, (-1.95, 1.75), (-1.98, -1.75)); fence(k, (-1.98, -1.75), (1.2, -1.85))
        if l > 2: hut(k, (1.15, 0, -.95), .5, .42, .55, -.4); k.rod(WOOD, (-.35, 0, 1.2), (-.35, 1.0, 1.2), .03, 5); k.rod(WOOD, (-.65, .75, 1.2), (-.05, .75, 1.2), .022, 5); k.ball(STRAW, (-.35, 1.0, 1.2), .1, 1); k.box(HIDE2, (-.35, .45, 1.2), (.2, .35, .1)); k.cone(STRAW2, (-.35, 1.06, 1.2), .16, .14, 7)
    else:
        for i in range(4 + l): a = i / (4 + l) * TAU; tree(k, (1.25 + math.cos(a) * .5, 0, -1.2 + math.sin(a) * .5), .62, 'apple') if i % 2 == 0 else bush(k, (1.25 + math.cos(a) * .62, 0, -1.2 + math.sin(a) * .5), .17, 0x8e44ad)
        rack(k, (1.4, 0, 1.45), -.3, 'herb', .8); basket(k, (1.0, 0, 1.55), 1.2, 0xd0342c); log(k, (1.6, 0, .3), .6, .07, 1.3)
        if l > 1: wall(k, (-1.9, 1.75), (.9, 1.85), .14, .16); wall(k, (-1.95, -1.6), (-1.95, 1.75), .14, .16); jar(k, (1.7, 0, .75), 1.3, 0xa9713f); jar(k, (1.5, 0, .95), 1, 0x8d5a33)
        if l > 2:
            with k.at((.35, 0, -.75), .1): [k.rod(WOOD, (x, 0, z), (x, .42, z), .035, 5) for x in (-.36, .36) for z in (-.3, .3)]; k.box(WOOD2, (0, .4, 0), (.95, .05, .8), b=0); k.box(0xb48a5a, (0, .45, 0), (.78, .4, .6)); door(k, (0, .45, .3), 0, .26, .34, 'hide'); roof(k, 'thatch', (0, .85, 0), .8, .65, .42, .14); ladder(k, (0, 0, .75), (0, .44, .38), .2)
    for x, z, r in ((-.4, .1, 0), (-1.9, 0, 1.5), (.4, 1.7, 3)): k.mark('spots', (x, 0, z), r)

def wood(k, l, v):                                                      # Holzhaufen → Stapel → Windschutz → Holzlager
    yard(k, 3.5 + l * .24, 2.4 + l * .1, 0x86683f); s = 1 if v == 0 else -1
    k.cyl(BARK, (s * .95, 0, .75), .2, .24, 9, .92); k.cyl(CUT, (s * .95, .24, .75), .18, .012, 9); k.beam(WOOD, (s * .95 + .05, .24, .78), (s * .95 + .3, .62, .9), .035, .035); k.rock(STONE3, (s * .95 + .05, .2, .78), (.08, .07, .05), 8)
    for _ in range(14): k.box(CUT, (s * .95 + k.R(-.6, .6), .03, .75 + k.R(-.4, .4)), (k.R(.04, .09), .012, .03), (0, k.R(0, 3), 0), b=0)
    if l == 1: [log(k, (-s * .7 + k.R(-.5, .5), k.R(0, .16), -.1 + k.R(-.5, .45)), k.R(.7, 1.2), k.R(.06, .09), k.R(0, 3)) for _ in range(8)]; [k.rod(BARK, (-s * .2 + k.R(-.6, .4), .03, .7 + k.R(-.2, .3)), (-s * .2 + k.R(-.6, .4), .08, .6 + k.R(-.3, .3)), .015, 4) for _ in range(6)]
    if l >= 2: pile(k, (-s * .95, 0, -.35), 3, 4, 1.2, .09); [k.rod(WOOD, (-s * .95 + x, 0, -.35 + z), (-s * .95 + x, .6, -.35 + z), .03, 5) for x in (-.45, .45) for z in (-.48, .48)]; pile(k, (-s * .9, 0, .85), 2, 3, .8, .07, .1)
    if l == 2: log(k, (s * .75, 0, -.5), 1.5, .13, .15); log(k, (s * .8, 0, -.9), 1.3, .11, .05)
    if l == 3:
        if v == 0:
            for x in (-1.75, -.1): k.rod(DARK, (x, 0, .25), (x, .95, .25), .045, 6); k.rod(DARK, (x, 0, -.95), (x, 1.3, -.95), .045, 6)
            shed(k, 'thatch', (-.92, .95, -.35), 1.8, 1.2, .38)
        else:
            for x in (1.75, .1): [k.rod(DARK, (x, 0, z), (x, .95, z), .045, 6) for z in (.3, -1.0)]
            roof(k, 'thatch', (.92, .95, -.35), 1.75, 1.3, .55, .16)
        planks(k, (s * .85, 0, -.6), 5, .5, 1.2, .08); log(k, (s * .3, 0, 1.05), .9, .1, .1); banner(k, (s * 1.75, 0, -.2), 1.0, 0x5d8f3a, .18)
    for x, z, r in ((s * .95, 1.15, PI), (s * .5, .6, PI / 2 * s), (-s * .2, .4, -PI / 2 * s)): k.mark('spots', (x, 0, z), r)

def stone(k, l, v):                                                     # Schlagplatz für Feuerstein → Steinbruch mit Winde
    yard(k, 3.5 + l * .24, 2.4 + l * .1, 0x9b8a70); s = 1 if v == 0 else -1
    for i in range(5 + l * 3): k.rock(k.pick([STONE, STONE2, STONE3]), (-s * 1.15 + k.R(-.5, .5), 0, -.45 + k.R(-.55, .5)), k.R(.14, .24) * (1 + l * .12), 12)
    k.cyl(STONE2, (s * .55, 0, .45), .24, .26, 8, .9, jit=.05); k.rock(STONE3, (s * .55, .25, .45), (.11, .1, .09), 9); [k.rock(k.pick([0x4a4e58, STONE3]), (s * .55 + k.R(-.5, .5), 0, .5 + k.R(-.35, .45)), (.04, .03, .05), 7) for _ in range(12)]
    if l == 1: [k.rock(k.pick([STONE, STONE2]), (s * x, 0, z), k.R(.12, .2), 11) for x, z in ((1.3, -.5), (1.5, -.1), (1.05, -.75), (.2, -.7))]; k.box(HIDE2, (s * 1.25, .03, .45), (.5, .02, .4), (0, .4, 0), b=0); [k.beam(mix(WOOD, BARK, k.R()), (s * 1.1 + i * .12, .06, .35), (s * 1.12 + i * .12, .07, .6), .025, .025, 0) or k.rock(0x4a4e58, (s * 1.1 + i * .12, .05, .33), (.05, .03, .05), 7) for i in range(3)]
    if l > 1:
        wall(k, (s * .2, -1.0), (s * 1.7, -1.0), .42, .26); hd = [(s * 1.35, .1), (s * 1.6, .35)]; [k.rock(STONE2, (x, 0, z), .19, 12) for x, z in hd]; rack(k, (s * 1.5, 0, .95), 0, 'hide', .6)
        with k.at((-s * .15, 0, .9), .3): k.rod(WOOD, (-.5, .06, -.16), (.5, .06, -.16), .04, 6); k.rod(WOOD, (-.5, .06, .16), (.5, .06, .16), .04, 6); [k.rod(WOOD2, (x, .11, -.2), (x, .11, .2), .03, 5) for x in (-.3, 0, .3)]; k.rock(STONE, (0, .13, 0), (.24, .22, .18), 12)
    if l > 2:
        for a, b in (((-s * 1.7, 0, -.1), (-s * 1.1, 1.5, -.35)), ((-s * .6, 0, -.1), (-s * 1.1, 1.5, -.35)), ((-s * 1.1, 0, -1.1), (-s * 1.1, 1.5, -.35))): k.rod(WOOD, a, b, .045, 6, .8)
        k.rod(0xd9c79a, (-s * 1.1, 1.45, -.35), (-s * 1.1, .85, -.35), .014, 4); k.rock(STONE2, (-s * 1.1, .6, -.35), .2, 12)
        [k.rod(WOOD, (s * x, 0, z), (s * x, h, z), .04, 6) for x, z, h in ((.15, .0, .8), (1.75, .0, .8), (.15, -.85, 1.1), (1.75, -.85, 1.1))]; shed(k, 'moss', (s * .95, .8, -.42), 1.75, .85, .3)
    for x, z, r in ((s * .55, .95, PI), (-s * .55, .2, -PI / 2 * s), (-s * 1.2, .5, PI)): k.mark('spots', (x, 0, z), r)

def know(k, l, v):                                                      # Erzählkreis → bemalte Steine → Schamanenort
    yard(k, 2.7, 2.7, 0xa08a62)
    if v == 0:
        fire(k, (0, 0, .25), .9 + l * .1)
        for i in range(3 + l * 2):
            a = i / (3 + l * 2) * TAU + .3; x, z = math.sin(a), math.cos(a)
            if z > .75: continue
            h = k.R(.4, .62) + l * .13
            with k.at((x * 1.05, 0, z * 1.0), a): k.box(mix(STONE, STONE2, k.R()), (0, 0, 0), (.26, h, .18), (k.R(-.05, .05), 0, k.R(-.06, .06)), b=.05); [k.box(0xa83a26, (k.R(-.06, .06), h * q, -.1), (.1, .035, .02), (0, 0, k.R(-.5, .5)), b=0) for q in (.4, .6, .75)][: 1]; k.cyl(0xa83a26, (0, h * .55, -.088), .05, .012, 7, 1, (PI / 2, 0, 0))
        [log(k, (x, 0, z), .5, .07, r) for x, z, r in ((-.62, .55, 1.2), (.62, .55, 1.9))]
        if l > 1: skull(k, (0, .62 + l * .13, -1.0), 1.2); [torch(k, (s * .95, 0, 1.0), .55) for s in (1, -1)]
        if l > 2: k.box(STONE2, (0, .95, -1.0), (1.5, .17, .26), (0, 0, .02), b=.05); [k.box(STONE, (s * .55, 0, -1.0), (.26, .97, .24), b=.05) for s in (1, -1)]; [k.rod(HIDE2, (x, .95, -.88), (x, .78, -.88), .008, 3) or k.ball(k.pick(FLOWERS), (x, .75, -.88), .04, 0) for x in (-.3, -.1, .1, .3)]
    else:
        hut(k, (0, 0, -.3), .5 + l * .09, .42, .62 + l * .12, 0, 'wattle' if l < 3 else 'stone', 0x9a8a4a, l > 1); fire(k, (.65, 0, .85), .75)
        with k.at((-.8, 0, .75), .4): k.box(0xb9a78a, (0, 0, 0), (.5, .6 + l * .08, .1), (-.15, 0, 0), b=.04); [k.beam(0xa83a26, a, b, .03, .02, 0) for a, b in (((-.14, .4, .02), (0, .46, .01)), ((0, .46, .01), (.13, .4, .02)), ((-.1, .4, .02), (-.1, .28, .04)), ((.09, .4, .02), (.09, .28, .04)), ((.13, .42, .02), (.19, .5, .0)))]; k.cyl(0xe0a030, (.12, .2, .05), .045, .01, 7, 1, (PI / 2 - .15, 0, 0))
        if l > 1: banner(k, (1.0, 0, .2), 1.15, 0x8e44ad, .18); skull(k, (0, .62, .55), .9); jar(k, (-.35, 0, 1.05), .9, 0x8d5a33); jar(k, (-.15, 0, 1.15), .7, 0xa9713f)
        if l > 2: [k.rod(WOOD, (math.sin(a) * 1.15, 0, math.cos(a) * 1.15 - .1), (math.sin(a) * 1.15, .8, math.cos(a) * 1.15 - .1), .03, 5) or skull(k, (math.sin(a) * 1.15, .78, math.cos(a) * 1.15 - .1), .75) for a in (1.9, 2.6, 3.7, 4.4)]
    for x, z, r in ((-.35, .95, 2.6), (.35, 1.0, -2.6)): k.mark('spots', (x, 0, z), r)

def tower(k, l, v):                                                     # Ausguck aus Stämmen
    yard(k, 2.4, 2.4, 0x8d7046); H = .9 + l * .35; q = .55
    for sx in (1, -1):
        for sz in (1, -1): k.rod(mix(WOOD, BARK, k.R()), (sx * (q + .16), 0, sz * (q + .16)), (sx * q * .9, H + .5, sz * q * .9), .05, 6, .8)
    for y in [.35, H * .62]:
        for s in (1, -1): k.rod(WOOD2, (-q - .1, y, s * (q + .08)), (q + .1, y + .08, s * (q + .08)), .028, 5); k.rod(WOOD2, (s * (q + .08), y, -q - .1), (s * (q + .08), y + .08, q + .1), .028, 5)
    for s in (1, -1): k.rod(WOOD2, (-q - .1, .1, s * (q + .12)), (q, H - .05, s * q), .026, 5)
    [k.rod(mix(WOOD2, WOOD, k.R()), (-q - .12, H + .02, z), (q + .12, H + .02, z), .05, 6) for z in [-.55 + i * .1 for i in range(12)]]
    for s in (1, -1): [k.rod(WOOD, (x, H, s * q), (x, H + .34, s * q), .03, 5, .6) for x in [-.5 + i * .125 for i in range(9)]]; [k.rod(WOOD, (s * q, H, x), (s * q, H + .34, x), .03, 5, .6) for x in [-.5 + i * .125 for i in range(9)]]
    ladder(k, (.25, 0, q + .5), (.25, H, q + .06))
    if v == 0: conic(k, STRAW, STRAW2, (0, H + .55, 0), .8, .5, 12, 4)
    else: k.add([(-.75, H + .62, .7), (.75, H + .62, .7), (.6, H + .95, -.62), (-.6, H + .95, -.62)], [(0, 1, 2, 3), (3, 2, 1, 0)], HIDE); [k.rod(WOOD, (s * .6, H + .4, -.5), (s * .6, H + .98, -.62), .03, 5) for s in (1, -1)]; tusks(k, (0, H + .55, .62), .9, .5)
    if l > 1:
        for i in range(14):
            a = i / 14 * TAU
            if abs(a - .0) > .5 and abs(a - TAU) > .5: k.rod(WOOD, (math.sin(a) * 1.0, 0, math.cos(a) * 1.0), (math.sin(a) * 1.22, .55, math.cos(a) * 1.22), .035, 5, .3)
        banner(k, (-.5, H + .3, .5), .8, 0xb5382e, .2)
    if l > 2: [torch(k, (s * .95, 0, 1.0), .7) for s in (1, -1)]; [k.rock(STONE, (math.sin(a) * .85, 0, math.cos(a) * .85), k.R(.1, .16), 10) for a in [i * .6 for i in range(10)]]; k.tube(BONE, [(.5, H + .3, .45), (.62, H + .45, .6), (.8, H + .5, .72)], [.02, .035, .06], 6)
    k.mark('spots', (0, H + .05, 0), 0)
