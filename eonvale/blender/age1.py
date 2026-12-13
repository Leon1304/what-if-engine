# Antike: weißer Putz, Terrakotta, Säulen, Ölbäume, Amphoren. Vorderseite +z.
from parts import *
WHITE, CREAM, SAND, BLUE, RED = 0xf4efe4, 0xeadcc0, 0xd9c095, 0x3f78a8, 0xb5432f
def villa(k, p, w, d, h, rh=.5, c=WHITE, rk='tile', ry=0, sockel=0xc9a27a, dr=True, wins=2, lit=True):
    """Putzhaus mit Satteldach, farbigem Sockel, Ecksteinen und Fenstern"""
    with k.at(p, ry):
        k.box(STONE2, (0, 0, 0), (w + .08, .07, d + .08)); k.box(c, (0, .05, 0), (w, h - .05, d), b=.02); k.box(sockel, (0, .07, 0), (w + .015, .17, d + .015), b=0); k.box(tint(c, .9), (0, h - .07, 0), (w + .05, .06, d + .05), b=0); k.gablewall(c, (w / 2 - .04, h, 0), d, rh, .06) if False else None
        for s in (1, -1):
            with k.at((s * (w / 2 - .03), h, 0), PI / 2): k.gablewall(c, (0, 0, 0), d, rh, .06)
        roof(k, rk, (0, h, 0), w, d, rh, .16)
        for _ in range(int(w * d * 3)): k.box(mix(c, SAND, k.R(.3, .8)), (k.R(-.45, .45) * w, k.R(.28, h - .15), d / 2), (k.R(.1, .24), k.R(.03, .06), .016), b=0)
        xs = [-w / 2 + w * (i + .5) / (wins + 1) for i in range(wins + 1)]
        for i, x in enumerate(xs):
            if dr and i == (wins + 1) // 2: door(k, (x, .05, d / 2), 0, .34, .58, 'plank', BLUE)
            else: window(k, (x, h * .52, d / 2), 0, .2, .24, lit, k.pick([BLUE, 0x6f9a6a]), k.r.random() < .5, 0x7a5a3c)
        [window(k, (s * w / 2, h * .52, 0), s * PI / 2, .2, .24, lit, None, False, 0x7a5a3c) for s in (1, -1)]
def pergola(k, p, w, d, h=.75, ry=0, cols=2, grapes=True):
    with k.at(p, ry):
        for i in range(cols): x = -w / 2 + w * i / (cols - 1); [k.box(WHITE if grapes else WOOD, (x, 0, z * d / 2), (.1, h, .1)) for z in (1, -1)]; k.box(WOOD, (x, h, 0), (.07, .07, d + .25), b=0)
        for i in range(int(d / .18) + 1): k.box(WOOD2, (0, h + .07, -d / 2 + i * .18), (w + .25, .035, .045), b=0)
        for _ in range(int(w * d * 14)): k.blob(mix(LEAF, LEAF2, k.R()), (k.R(-.55, .55) * w, h + k.R(.06, .16), k.R(-.55, .55) * d), (k.R(.08, .14), .05, k.R(.08, .14)), 0, .2)
        if grapes: [k.cone(0x6a3a86, (x, h - .13, z), .045, -.001 + .001, 5) if False else k.blob(0x6a3a86, (k.R(-.4, .4) * w, h - .06, k.R(-.4, .4) * d), (.035, .065, .035), 0, .1) for x, z in [(0, 0)] * int(w * 7)]
def portico(k, p, w, h, n=4, d=.4, c=MARBLE, ped=.34, ry=0, steps=2, rk='tile', deep=None):
    """Säulenvorhalle mit Stufen und Giebel (Front +z)"""
    with k.at(p, ry):
        for i in range(steps): k.box(tint(c, .94 - i * .03), (0, i * .07, d / 2 - (steps - i) * .0), (w + (steps - i) * .16, .075, d + (steps - i) * .18))
        y = steps * .07; [column(k, (-w / 2 + .1 + (w - .2) * i / (n - 1), y, d * .82), h) for i in range(n)]; k.box(c, (0, y + h, d * .42), (w + .08, .13, d + .12)); k.box(BLUE, (0, y + h + .035, d * .42 + d / 2 + .06), (w + .04, .05, .012), b=0); [k.box(0xd9b04a, (x, y + h + .04, d * .42 + d / 2 + .065), (.04, .04, .012), b=0) for x in [-w / 2 + .1 + i * .2 for i in range(int(w / .2))]]
        D = deep or d + .12; L = y + h + .13
        with k.at((0, L, d * .42 + d / 2 + .06 - D / 2)):
            for s in (1, -1): k.gablewall(c, (0, 0, s * (D / 2 - .05)), w + .08, ped, .07)
            k.cyl(0xd9b04a, (0, ped * .22, D / 2 - .01), .075, .02, 10, 1, (PI / 2, 0, 0))
            with k.at((0, 0, 0), PI / 2): roof(k, rk, (0, 0, 0), D, w + .08, ped, .1)
def statue(k, p, s=1., c=0xe6dfd0, ry=0, gold=False):
    c = 0xd9b04a if gold else c
    with k.at(p, ry, s): k.box(STONE2, (0, 0, 0), (.34, .1, .34)); k.box(MARBLE, (0, .1, 0), (.26, .26, .26)); k.cyl(c, (0, .36, 0), .1, .3, 8, .7); k.blob(c, (0, .72, 0), (.085, .12, .06), 1, .03); k.ball(c, (0, .9, 0), .062, 1); k.rod(c, (.07, .78, 0), (.17, .95, .05), .022, 5); k.rod(c, (-.07, .78, 0), (-.14, .6, .06), .022, 5); k.rod(0x8a7a4a, (.18, .4, .06), (.18, 1.15, .04), .012, 4)
def basin(k, p, r=.4):
    with k.at(p): k.cyl(MARBLE, (0, 0, 0), r, .16, 14, 1, b=.03); k.cyl(0x4f9fbf, (0, .15, 0), r * .82, .02, 14); k.cyl(MARBLE, (0, .1, 0), .06, .28, 8, .8); k.cyl(MARBLE, (0, .36, 0), .07, .06, 10, 2.4); k.cyl(0x7fc4dc, (0, .415, 0), .14, .015, 10)

def home(k, l, v):
    yard(k, 2.75, 2.75, 0xcdb083)
    if v == 0:                                                          # Putzhaus, dann Anbau, dann zweistöckige Villa
        if l == 1: villa(k, (-.1, 0, -.3), 1.75, 1.3, .85, .42); jar(k, (.95, 0, .6), 1.1); jar(k, (1.1, 0, .35), .85); bench(k, (-.85, 0, .6), 0, .4); tree(k, (.95, 0, -.95), .75, 'olive')
        if l == 2: villa(k, (-.3, 0, -.4), 1.6, 1.25, .95, .42); villa(k, (.85, 0, .1), .75, 1.5, .7, .28, CREAM, 'tile', 0, 0xb5745a, False, 1); pergola(k, (-.45, 0, .75), 1.2, .65, .66); bed(k, (-.45, 0, 1.22), 1.1, .2)
        if l == 3: villa(k, (-.25, 0, -.45), 1.75, 1.2, 1.5, .45); [window(k, (x, 1.12, .15), 0, .2, .24, True, BLUE, True) for x in (-.8, -.25, .3)]; k.box(MARBLE, (-.25, .82, .34), (1.5, .05, .36)); [k.rod(MARBLE, (x, .86, .5), (x, 1.0, .5), .016, 4) for x in [-.95 + i * .14 for i in range(11)]]; k.box(MARBLE, (-.25, 1.0, .5), (1.5, .035, .05), b=0); [column(k, (x, 0, .48), .83, .055) for x in (-.95, -.5, 0, .45)]; villa(k, (.95, 0, .25), .65, 1.6, .75, .25, CREAM, 'tile', 0, 0xb5745a, False, 1); bed(k, (-.5, 0, 1.15), 1.2, .25); tree(k, (-1.15, 0, .8), .7, 'cypress'); jar(k, (.35, 0, 1.15), 1.1)
    elif v == 1:                                                        # Flachdachhaus mit Dachterrasse
        w = 1.5 + l * .12; h = .8 + l * .06; k.box(STONE2, (0, 0, -.2), (w + .08, .07, 1.6)); k.box(CREAM, (0, .05, -.2), (w, h, 1.5), b=.03); k.box(0xc4704a, (0, .07, -.2), (w + .015, .15, 1.515), b=0)
        for s in (1, -1): k.box(CREAM, (0, h + .05, -.2 + s * .71), (w, .15, .09)); k.box(CREAM, (s * (w / 2 - .045), h + .05, -.2), (.09, .15, 1.4))
        k.box(0xc98a62, (0, h + .04, -.2), (w - .15, .03, 1.35), b=0); [k.cyl(DARK, (-w / 2 + .15 + i * .24, h - .12, .5), .03, .16, 5, 1, (PI / 2, 0, 0)) for i in range(int(w / .24))]
        door(k, (-.35, .05, .55), 0, .34, .56, 'plank', 0x7a4a2c); window(k, (.35, .42, .55), 0, .22, .24, True, RED, True); [window(k, (s * w / 2, .45, -.2), s * PI / 2, .2, .22) for s in (1, -1)]; jar(k, (.75, 0, .8), 1.1); jar(k, (.95, 0, .62), .8)
        with k.at((0, h + .07, -.2)): jar(k, (-.5, 0, -.45), .9); k.box(RED, (.2, .01, .2), (.5, .03, .7), (0, .1, 0), b=0); k.blob(0xf2e2c0, (.2, .07, -.05), (.16, .05, .08), 0)
        if l > 1: pergola(k, (.25, h + .05, -.45), .9, .75, .5); ladder(k, (w / 2 + .3, 0, -.1), (w / 2 + .02, h + .15, -.1), .22); bed(k, (-.3, 0, 1.05), 1.0, .22); tree(k, (1.05, 0, .95), .62, 'olive')
        if l > 2: k.box(CREAM, (-.35, h + .05, -.55), (.85, .62, .75), b=.03); k.box(0xc4704a, (-.35, h + .6, -.55), (.9, .06, .8)); window(k, (-.35, h + .3, -.17), 0, .2, .22, True, BLUE); [k.box(k.pick([RED, 0xf2e2c0, BLUE, 0xd9b04a]), (-.9 + i * .16, .78, .78), (.16, .02, .42), (.35, 0, 0), b=0) for i in range(7)]; [k.rod(WOOD, (x, 0, .97), (x, .74, .97), .022, 5) for x in (-.95, .15)]; basin(k, (-.95, 0, 1.05), .22)
    else:                                                               # Hofhaus mit Vorhalle
        if l < 3: villa(k, (0, 0, -.45), 1.9, 1.05, .85 + l * .05, .4, 0xf0d9b5, 'tile', 0, RED, True, 2)
        else: villa(k, (0, 0, -.6), 2.1, .95, 1.05, .4, 0xf0d9b5, 'tile', 0, RED); [villa(k, (s * .95, 0, .35), .6, 1.3, .72, .24, WHITE, 'tile', 0, RED, False, 1) for s in (1, -1)]; basin(k, (0, 0, .62), .3)
        if l < 3: wall(k, (-1.2, 1.15), (-.35, 1.2), .3, .14, CREAM); wall(k, (.35, 1.2), (1.2, 1.15), .3, .14, CREAM)
        if l > 1: [column(k, (x, 0, .42 if l == 2 else .05), .72, .05) for x in (-.6, -.2, .2, .6)]; shed(k, 'tile', (0, .72 if l == 2 else .8, .22 if l == 2 else -.02), 1.45, .35, .12, .08); [tree(k, (s * 1.0, 0, .75), .6, 'cypress') for s in ((1, -1) if l == 2 else ())]; [bed(k, (s * .55, 0, 1.25), .6, .2, 0, 7) for s in (1, -1)]
        if l == 1: tree(k, (.9, 0, .6), .7, 'olive'); jar(k, (-.85, 0, .5), 1.2); jar(k, (-.65, 0, .7), .9)
    k.mark('spots', (0, 0, 1.32), PI)

def food(k, l, v):                                                      # Getreidefeld, Weinreben oder Öl
    yard(k, 4.3, 4.3, 0xa98350)
    if v == 0:
        for i in range(min(3, l + 1)): wheat(k, (-1.0 if i != 2 else .95, 0, -1.15 + i * 1.5 if i < 2 else 1.1), 1.85, 1.3, 0xe0b84e, .3)
        if l == 1: haystack(k, (.8, 0, -1.0), 1.0); haystack(k, (1.4, 0, -.6), .8); cart(k, (1.1, 0, .7), .6, 'hay')
        else: villa(k, (1.1, 0, -1.1), 1.35, 1.15, .8, .42, CREAM, 'tile' if l > 2 else 'thatch', 0, 0xa8643f, True, 0); haystack(k, (1.65, 0, .0), .75); jar(k, (.35, 0, -.4), 1.1); jar(k, (.55, 0, -.25), .85)
        if l > 2: k.cyl(CREAM, (.15, 0, -1.55), .32, 1.0, 12, 1); conic(k, TERRA, TERRA2, (.15, 1.0, -1.55), .42, .35, 12, 3, .05, fine=1.2); wall(k, (-2.0, 2.0), (2.0, 2.0), .16, .14, SAND); cart(k, (1.3, 0, .28), 2.9, 'hay')
    else:
        for i in range(2 + l):
            z = 1.6 - i * .62
            with k.at((-.95 if i > 2 else -.35, 0, z)):
                w = 1.9 if i > 2 else 3.0; [k.rod(WOOD, (x, 0, 0), (x, .5, 0), .025, 5) for x in [-w / 2 + j * w / 4 for j in range(5)]]; k.rod(DARK, (-w / 2, .42, 0), (w / 2, .42, 0), .01, 4); k.box(MUD, (0, 0, 0), (w, .05, .24), b=.02)
                for j in range(int(w / .14)): x = -w / 2 + .07 + j * .14; k.blob(mix(LEAF, 0x8fae3e, k.R()), (x, k.R(.24, .44), k.R(-.05, .05)), (.09, .09, .08), 0, .2); j % 2 or k.blob(0x6a3a86, (x, .2, .08), (.035, .06, .035), 0, .1)
        for x, z in ((1.6, 1.0), (1.65, .2), (1.2, -.15))[: l + 1]: tree(k, (x, 0, z), .85, 'olive')
        if l == 1: basket(k, (1.2, 0, 1.75), 1.2, 0x6a3a86); basket(k, (-1.6, 0, -.4), 1.3, 0x6a3a86); [tree(k, (x, 0, -1.3), .9, 'olive') for x in (-1.3, -.2, .9)]; cart(k, (.4, 0, -.5), .3)
        if l > 1: villa(k, (.9, 0, -1.2), 1.6, 1.0, .75, .36, WHITE, 'tile', 0, 0x6a3a86, True, 1); k.cyl(STONE2, (-.6, 0, -1.4), .38, .18, 12); k.cyl(0x5a2a6a, (-.6, .17, -1.4), .3, .02, 12); k.cyl(STONE, (-.6, .18, -1.4), .16, .1, 10, 1, (PI / 2, 0, .2)); k.rod(WOOD, (-1.1, .3, -1.4), (-.1, .3, -1.4), .03, 5)
        if l > 2: pergola(k, (.9, 0, -.4), 1.5, .5, .62); [jar(k, (-1.5 + i * .22, 0, -1.75 + (i % 2) * .16), 1.1) for i in range(5)]
    for x, z, r in ((0, -.35, 0), (-1.9, .35, 1.5), (.2, 1.9, PI)): k.mark('spots', (x, 0, z), r)

def wood(k, l, v):                                                      # Zimmermannsplatz
    yard(k, 4.25, 2.75, 0xb2905e); s = 1 if v == 0 else -1
    pile(k, (-s * 1.35, 0, -.55), 2 + l, 3 + l if l < 3 else 5, 1.15, .085); planks(k, (-s * 1.3, 0, .75), 3 + l * 2, .5, 1.1)
    with k.at((s * .05, 0, .55), .1): [k.beam(WOOD, (x + q * .16, 0, z), (x - q * .06, .42, z), .05, .05, 0) for x in (-.35, .35) for z in (0,) for q in (1, -1)]; log(k, (0, .36, 0), 1.2, .09); k.box(0xc9ccd0, (.1, .42, .0), (.03, .22, .5), b=0); k.box(WOOD, (.1, .6, .27), (.04, .05, .1), b=0)
    for _ in range(16): k.box(CUT, (k.R(-.7, .8) * s, .035, k.R(.2, 1.1)), (k.R(.04, .1), .012, .035), (0, k.R(0, 3), 0), b=0)
    if l == 1: k.cyl(BARK, (s * 1.2, 0, .5), .2, .24, 9, .92); k.cyl(CUT, (s * 1.2, .24, .5), .18, .012, 9); log(k, (s * 1.1, 0, -.6), 1.4, .13, .1); log(k, (s * 1.15, 0, -.95), 1.2, .11, -.04)
    if l == 2: [k.box(WOOD, (s * x, 0, z), (.09, 1.0, .09)) for x in (.45, 1.85) for z in (-.95, .15)]; roof(k, 'tile', (s * 1.15, 1.0, -.4), 1.4, 1.1, .4, .18); table(k, (s * 1.15, 0, -.4), .9, .4, .36); k.rock(0x8a5a3c, (s * 1.0, .36, -.4), .08, 9)
    if l == 3: villa(k, (s * 1.1, 0, -.5), 1.6, 1.15, .95, .45, CREAM, 'tile', 0, 0x8a6a42, True, 2); [k.box(WOOD, (s * (.45 + i * .65), 0, .42), (.07, .7, .07)) for i in range(3)]; shed(k, 'tile', (s * 1.1, .68, .28), 1.5, .4, .14, .08); cart(k, (s * 1.3, 0, 1.0), .2, 'wood'); banner(k, (s * .1, 0, -.7), 1.15, 0x5d8f3a)
    for x, z, r in ((s * .05, 1.05, PI), (s * .05, .1, 0), (-s * 1.3, .2, 0)): k.mark('spots', (x, 0, z), r)

def stone(k, l, v):                                                     # Steinmetz: Blöcke, Säulentrommeln, Kran
    yard(k, 4.25, 2.75, 0xcbbb9c); s = 1 if v == 0 else -1
    for i in range(3 + l * 2): k.box(mix(MARBLE, STONE2, k.R(0, .6)), (-s * (1.5 - (i % 3) * .42), (i // 3) * .25, -.75 + k.R(-.04, .04)), (.38, .25, .42), (0, k.R(-.06, .06), 0), b=.02)
    [k.rock(k.pick([STONE2, MARBLE]), (-s * k.R(.8, 1.9), 0, k.R(.5, 1.1)), k.R(.07, .16), 10) for _ in range(7)]; k.cyl(MARBLE, (s * .1, 0, .5), .17, .42, 12, 1); k.box(WOOD, (s * .1, .42, .5), (.05, .05, .05)); [k.cyl(MARBLE, (s * (.55 + i * .3), .12, .85), .12, .26, 10, 1, (PI / 2, 0, 0)) for i in range(2)]
    if l == 1: table(k, (s * 1.3, 0, -.3), .9, .42, .34); k.box(MARBLE, (s * 1.3, .34, -.3), (.3, .18, .24)); [k.rod(WOOD, (s * x, 0, z), (s * x, .9, z), .035, 5) for x in (.75, 1.85) for z in (-.75, .15)]; k.add([(s * .65, .92, .25), (s * 1.95, .92, .25), (s * 1.95, 1.05, -.85), (s * .65, 1.05, -.85)], [(0, 1, 2, 3), (3, 2, 1, 0)], 0xe9d8b0)
    if l > 1:
        x0 = -s * .55; [k.beam(WOOD, (x0 + q * .4, 0, .1), (x0, 1.5, -.3), .07, .07) for q in (1, -1)]; k.beam(WOOD, (x0, 0, -1.1), (x0, 1.5, -.3), .06, .06); k.cyl(DARK, (x0 - .02, 1.38, -.3), .08, .05, 9, 1, (0, 0, PI / 2)); k.rod(0xd9c79a, (x0, 1.38, -.22), (x0, .75, -.05), .012, 4); k.box(MARBLE, (x0, .5, -.05), (.3, .25, .28)); k.cyl(WOOD, (x0 - .25, .35, -.02), .06, .5, 7, 1, (0, 0, -PI / 2))
    if l == 2: [k.box(WOOD, (s * x, 0, z), (.09, .95, .09)) for x in (.6, 1.9) for z in (-.95, .1)]; roof(k, 'tile', (s * 1.25, .95, -.42), 1.3, 1.05, .36, .16); statue(k, (s * 1.25, 0, -.4), .72)
    if l == 3: villa(k, (s * 1.2, 0, -.6), 1.5, 1.0, .9, .4, WHITE, 'tile', 0, 0x8f8a80, True, 2); statue(k, (s * 1.75, 0, .45), .85); statue(k, (s * .65, 0, .3), .6); cart(k, (s * 1.2, 0, 1.0), .15, 'stone')
    for x, z, r in ((s * .1, 1.0, PI), (-s * 1.0, .0, PI), (s * 1.25, .35, PI)): k.mark('spots', (x, 0, z), r)

def know(k, l, v):                                                      # Schreiberstube → Bibliothek → Akademie
    yard(k, 2.75, 2.75, 0xd6c6a0)
    if v == 0:
        w = 1.35 + l * .25; villa(k, (0, 0, -.5), w, 1.2, .78 + l * .1, .3, WHITE, 'tile', 0, BLUE, True, 2 if l > 1 else 1); portico(k, (0, 0, .12), w, .66 + l * .1, 2 + l + (l > 2), .42, MARBLE, .28 + l * .05, 0, 1 + (l > 1))
        if l == 1: table(k, (.9, 0, .95), .4, .3, .26); [k.box(0xf2e8cf, (.9 + x, .27, .95), (.1, .02, .14), (0, k.R(0, 2), 0), b=0) for x in (-.08, .1)]
        if l > 1: [torch(k, (s * 1.15, 0, .9), .5) for s in (1, -1)]
        if l > 2: statue(k, (-1.1, 0, 1.12), .7, gold=True); tree(k, (1.2, 0, -1.0), .7, 'cypress'); tree(k, (-1.2, 0, -1.0), .7, 'cypress')
    else:                                                               # Rundtempel der Schrift
        r = .62 + l * .1; st = 1 + (l > 1); [k.cyl(tint(MARBLE, .96 - i * .04), (0, i * .07, -.15), r + .3 - i * .1, .075, 18, 1, b=.015) for i in range(st)]; y = st * .07; n = 6 + l * 2; k.cyl(CREAM, (0, y, -.15), r * .66, .72 + l * .05, 14); [column(k, (math.sin(a) * r, y, math.cos(a) * r - .15), .75 + l * .05, .05) for a in [(i + .5) / n * TAU for i in range(n)]]; door(k, (0, y, r * .66 - .17), 0, .3, .5, 'plank', BLUE)
        k.cyl(MARBLE, (0, y + .75 + l * .05, -.15), r + .12, .1, 18, 1); conic(k, TERRA if l < 3 else 0x4a86a8, TERRA2 if l < 3 else 0x3a6d90, (0, y + .85 + l * .05, -.15), r + .14, .4 + l * .06, 15, 4, .05, fine=1.2); k.ball(0xd9b04a, (0, y + 1.28 + l * .11, -.15), .07, 1)
        [k.box(0xf2e8cf, (k.R(-.9, -.6), .03, k.R(.8, 1.1)), (.1, .03, .05), (0, k.R(0, 3), 0), b=0) for _ in range(4)]; bench(k, (.75, 0, 1.0), -.4, .5)
        if l > 1: bed(k, (-.75, 0, 1.0), .75, .3, .4); tree(k, (1.1, 0, -1.05), .65, 'cypress')
        if l > 2: basin(k, (.9, 0, .95), .24); tree(k, (-1.1, 0, -1.05), .65, 'cypress'); [torch(k, (s * .45, 0, 1.2), .5) for s in (1, -1)]
    for x, z, r in ((-.4, 1.15, PI), (.35, 1.2, PI)): k.mark('spots', (x, 0, z), r)

def tower(k, l, v):                                                     # Wachturm aus Quadern mit Feuerkorb
    yard(k, 2.5, 2.5, 0xb9a681); H = 1.25 + l * .4; w = 1.1 + l * .06; c = SAND if v else STONE2
    masonry(k, (0, 0, -.1), w + .14, .32, w + .14, c, 12); masonry(k, (0, .3, -.1), w, H - .3, w, c, 22 + l * 6); door(k, (0, .04, w / 2 - .02), 0, .34, .58, 'arch', 0x7a4a2c)
    for f in range(1, l + 1): [k.box(0x2b2420, (math.sin(a) * (w / 2 + .005), .35 + f * .38, math.cos(a) * (w / 2 + .005) - .1), (.07, .22, .02), (0, a, 0), b=0) for a in (0, PI / 2, PI, -PI / 2)]
    k.box(tint(c, 1.08), (0, H, -.1), (w + .26, .12, w + .26)); [k.box(mix(c, STONE2, k.R()), (math.sin(a) * (w / 2 + .07) + math.cos(a) * x, H + .12, math.cos(a) * (w / 2 + .07) - math.sin(a) * x - .1), (.17, .18, .11), (0, a, 0)) for a in (0, PI / 2, PI, -PI / 2) for x in (-w / 2 + .06, -.0, w / 2 - .06)]
    if v == 0: k.cyl(IRON, (0, H + .12, -.1), .1, .2, 8, 1.9); [k.ball(EMBER, (k.R(-.08, .08), H + .34, -.1 + k.R(-.08, .08)), .07, 0, .2, m='g') for _ in range(3)]; k.mark('fire', (0, H + .34, -.1))
    else: [k.box(WOOD, (sx * w * .42, H + .12, -.1 + sz * w * .42), (.07, .62, .07)) for sx in (1, -1) for sz in (1, -1)]; hip(k, (0, H + .72, -.1), w + .22, w + .22, .42, TERRA, TERRA2)
    if l > 1: banner(k, (.0, H * .55, w / 2 - .08), .01, RED) if False else k.box(RED, (w * .28, H * .42, w / 2 - .08), (.2, .5, .02), b=0); k.box(0xd9b04a, (w * .28, H * .42 + .2, w / 2 - .065), (.1, .1, .012), (0, 0, PI / 4), b=0); wall(k, (-1.15, 1.1), (-.45, 1.15), .28, .16, c); wall(k, (.45, 1.15), (1.15, 1.1), .28, .16, c); banner(k, (-w / 2, H + .12, w / 2 - .15), .7, RED)
    if l > 2: [k.cyl(0xb5432f, (s * .88, .05, 1.0 - .12 * q), .13, .03, 10, 1, (PI / 2 - .25, 0, 0)) for s in (1, -1) for q in (0, 1)]; [torch(k, (s * .62, 0, 1.0), .6) for s in (1, -1)]; [k.rod(WOOD, (s * 1.0, 0, .55), (s * .85, 1.1, .5), .015, 4) for s in (1, -1)]
    k.mark('spots', (0, H + .14, -.1 + w * .25), 0)
def hip(k, p, w, d, h, c, c2, rows=4):
    """Zeltdach mit vier Seiten"""
    with k.at(p):
        k.add([(-w / 2, 0, -d / 2), (w / 2, 0, -d / 2), (w / 2, 0, d / 2), (-w / 2, 0, d / 2), (0, h, 0)], [(3, 2, 4), (2, 1, 4), (1, 0, 4), (0, 3, 4), (0, 1, 2, 3)], mix(c, 0x2a1c12, .5))
        for q in range(4):
            W, D = (w, d) if q % 2 == 0 else (d, w); a = math.atan2(h, D / 2); L = math.hypot(h, D / 2)
            with k.at((0, 0, 0), q * PI / 2):
                for i in range(rows):
                    f = (i + .5) / rows; n = max(1, round(W * (1 - f) / .17))
                    for j in range(n): tile(k, mix(c, c2, k.R()), (W * (1 - f) * ((j + .5) / n - .5), h * f + .012, D / 2 * (1 - f)), W * (1 - f) / n * .97, L / rows * 1.25, .045, (a - .05, 0, 0))
        for sx in (1, -1):
            for sz in (1, -1): k.rod(c2, (sx * w / 2, .03, sz * d / 2), (0, h + .03, 0), .04, 5)
        k.ball(c2, (0, h + .05, 0), .07, 0)
