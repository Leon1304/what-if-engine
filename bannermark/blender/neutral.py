# Natur (aus Eonvale), Rohstoffe, Markstein, Fundkiste, Tiere, Brücken
from common import *
import nature, life, extra
AQUA = 0x8fe6d8
def mark(k):                                                            # Markstein, 2×2 Zellen
    yard(k, 2.8, 2.8, 0x8b9364); [k.cyl(mix(STONE3, 0xa8a89a, i * .5), (0, i * .13, 0), 1.12 - i * .28, .14, 12) for i in range(2)]; k.ao = 1.0
    V = [(-.44, 0, -.27), (.44, 0, -.27), (.48, 0, .27), (-.48, 0, .27), (-.34, 2.25, -.2), (.3, 2.5, -.2), (.3, 2.46, .2), (-.34, 2.2, .2)]; k.add([(x, y + .24, z) for x, y, z in V], [(4, 7, 6, 5), (3, 2, 6, 7), (1, 0, 4, 5), (2, 1, 5, 6), (0, 3, 7, 4)], 0x6f7480); k.add([(x * .86, y * .9 + .34, z + (.03 if z > 0 else -.03)) for x, y, z in V], [(3, 2, 6, 7), (1, 0, 4, 5)], 0x828896)
    for s in (1, -1):                                                  # leuchtende Zeichen: Raute, Sonne, Wellen, Auge (frei erfunden)
        g = lambda x, y, w, h, r: k.box(AQUA, (x - math.sin(-r) * 0, y, s * .345), (w, h, .02), (0, 0, r), b=0, m='g')
        seg = lambda a, b: k.beam(AQUA, (a[0], a[1], s * .34), (b[0], b[1], s * .34), .04, .03, 0, m='g'); loop = lambda P: [seg(P[i], P[(i + 1) % len(P)]) for i in range(len(P))]
        loop([(-.02, 2.16), (.1, 2.02), (-.02, 1.88), (-.14, 2.02)]); seg((-.02, 1.84), (-.02, 1.76)); loop([(-.01 + math.sin(i / 6 * TAU) * .11, 1.56 + math.cos(i / 6 * TAU) * .11) for i in range(6)]); g(-.01, 1.535, .05, .05, PI / 4)
        [(seg((-.15, y), (-.05, y + .07)), seg((-.05, y + .07), (.05, y)), seg((.05, y), (.15, y + .07))) for x, y in ((0, 1.26), (0, 1.14))]; loop([(-.16, .86), (0, .96), (.16, .86), (0, .76)]); g(0, .835, .06, .06, PI / 4)
    [k.rock(mix(STONE, STONE3, k.R()), (math.sin(a) * 1.15, 0, math.cos(a) * 1.15), k.R(.13, .22), 10) for a in (.5, 1.3, 2.4, 3.5, 4.4, 5.6)]; [k.blob(0x7f9a52, (x, y, z), (.2, .06, .14), 0, .1) for x, y, z in ((-.2, 2.48, 0), (.6, .27, .4), (-.65, .26, -.3))]
    for s in (1, -1): k.rod(WOOD, (s * .95, 0, .35), (s * .95, 2.55, .35), .045, 6); k.ball(GOLD, (s * .95, 2.6, .35), .07, 0)
    hang(k, (-.95, 2.42, .42), .52, 1.2); hang(k, (.95, 2.42, .42), .52, 1.2); mast(k, (0, 2.6, 0), 1.0, .85, .55); k.mark('spots', (0, .26, .8), PI)
def chest(k):
    k.ao = .35; k.box(0x8a5a32, (0, .03, 0), (.52, .24, .34), b=.02); [k.box(GOLD, (x, .025, 0), (.05, .255, .36), b=0) for x in (-.18, .18)]; k.box(GOLD, (0, .16, .175), (.09, .11, .03), b=0); k.box(0x3a2616, (0, .25, 0), (.46, .03, .28), b=0); [k.ball(0xf6cf52, (k.R(-.18, .18), .28, k.R(-.1, .1)), .05, 0) for _ in range(9)]; k.ball(0xff5a6a, (.1, .32, .03), .045, 0, m='g'); k.ball(0x6ad8ff, (-.12, .32, -.02), .045, 0, m='g'); k.ball(0xfff0a0, (0, .34, .05), .04, 0, m='g')
    with k.at((0, .27, -.17), 0, 1, -1.05): k.cyl(0x8a5a32, (-.26, 0, .17), .17, .52, 8, 1, (0, 0, -PI / 2)); [k.cyl(GOLD, (x - .025, 0, .17), .18, .05, 8, 1, (0, 0, -PI / 2)) for x in (-.18, .18)]
    [k.cyl(0xf6cf52, (x, .0, z), .05, .015, 7) for x, z in ((.34, .16), (.3, .26), (-.32, .22), (.1, .3), (-.12, .32))]
def crystal(k, p, r, h, rx=0, rz=0, c=0xf2c23c, m='v', n=5):
    with k.at(p, k.R(0, 3), 1, rx, rz): k.cyl(c, (0, -.05, 0), r * .8, h * .68 + .05, n, 1.25, m=m, jit=.1); k.cone(tint(c, 1.12), (0, h * .68, 0), r, h * .34, n, m=m, jit=.1)
def gold(v):
    def f(k):
        k.ao = .6; k.cyl(0x8a7a56, (0, -.02, 0), .72, .05, 9, .9); B = [[(0, -.1, .46, .42), (-.4, .22, .3, .24), (.4, .2, .28, .26), (.1, .45, .22, .16)], [(-.25, -.15, .42, .5), (.32, .05, .4, .34), (-.1, .4, .3, .2), (.45, -.35, .2, .2)], [(.1, .05, .5, .3), (-.42, -.2, .3, .42), (.42, -.28, .26, .36), (-.3, .4, .26, .2)]][v]
        for x, z, r, h in B: k.rock(mix(0x8d8272, 0x6f665a, k.R()), (x, 0, z), (r, h, r), 13); [k.ball(0xf6c83e, (x + math.sin(a) * r * .78, h * k.R(.35, .8), z + math.cos(a) * r * .78), k.R(.06, .1), 0, .15) for a in [k.R(0, TAU) for _ in range(4)]]
        for i, (x, z, r, h, rx, rz) in enumerate([[(0, 0, .13, .95, .1, .05), (-.22, .12, .1, .62, .3, .4), (.25, .1, .1, .7, .2, -.45), (.05, .34, .08, .45, .6, 0), (-.08, -.35, .1, .6, -.5, .1), (.5, .25, .07, .42, .2, -.3)], [(-.2, -.1, .14, 1.05, .05, .15), (.08, .05, .11, .78, .2, -.3), (.38, .02, .1, .62, .1, -.45), (-.42, .15, .09, .6, .35, .5), (-.1, .42, .07, .42, .5, 0)], [(.12, .05, .13, .8, .15, -.15), (-.38, -.15, .13, .95, 0, .25), (.4, -.25, .11, .75, -.2, -.3), (-.1, .3, .08, .5, .5, .2), (.4, .25, .08, .45, .3, -.4)]][v]): crystal(k, (x, .12, z), r, h, rx, rz, 0xffd95a if i % 2 == 0 else 0xf0b52e, 'g' if i in (0, 3) else 'v')
        [k.ball(0xf6c83e, (math.sin(a) * .62, .04, math.cos(a) * .62), k.R(.035, .06), 0, .15) for a in [k.R(0, TAU) for _ in range(7)]]
    return f
def rock(v):
    def f(k):
        k.ao = .6; k.cyl(0x8a8668, (0, -.02, 0), .7, .05, 9, .9); B = [[(0, -.12, .5, .78), (-.42, .2, .3, .4), (.4, .22, .3, .45), (.02, .48, .2, .2)], [(-.24, -.1, .44, .62), (.28, -.12, .42, .85), (.1, .38, .32, .32), (-.48, .36, .18, .18)], [(.08, 0, .55, .5), (-.35, -.3, .32, .7), (.42, .32, .24, .3), (-.34, .34, .28, .34)]][v]; C = [0xa3a5a8, 0x8f9296, 0xb4b5b3]
        [k.rock(mix(C[i % 3], 0xc6c7c4, k.R(0, .4)), (x, 0, z), (r, h, r), 15) for i, (x, z, r, h) in enumerate(B)]; [k.box(mix(0xc6c7c4, 0xa3a5a8, k.R()), (math.sin(a) * .56, 0, math.cos(a) * .56), (.13, .1, .11), (0, k.R(0, 3), 0), b=.015) for a in [k.R(0, TAU) for _ in range(4)]]; k.blob(0x7f9a52, (B[0][0], B[0][3] * .95, B[0][1]), (.2, .05, .15), 0, .1)
    return f
def berry(k):
    k.ao = .5; [k.blob(mix(0x3f7a36, 0x6aa344, k.R()), (math.cos(a) * r, y, math.sin(a) * r), (s, s * .85, s), 1, .12) for a, r, y, s in ((.4, .36, .24, .28), (1.9, .38, .22, .26), (3.4, .36, .25, .28), (5.0, .38, .23, .27), (0, 0, .42, .34))]; n = 24
    for i in range(n): a = i * 2.4; b = k.R(.15, 1.2); r = .6 * math.cos(b); k.ball(k.pick([0xd8283c, 0xc01f4a, 0xf04a4a]), (math.cos(a) * r, .16 + math.sin(b) * .56, math.sin(a) * r), .058, 0)
def c_gold(k): k.ao = .12; k.cyl(WOOD, (0, -.05, .11), .08, .08, 7, 1.25); [k.ball(0xf6c83e, (k.R(-.06, .06), .045, .11 + k.R(-.05, .05)), .038, 0, .1) for _ in range(6)]; k.ball(0xffe070, (0, .08, .11), .03, 0, m='g')
KEEP = ['n0', 'n1', 'n2', 'n3', 'n4', 'n5', 'n6', 'n10', 'n11', 'n12', 'n13', 'n14', 'n15', 'n16', 'n17', 'n18', 'n19', 'n20', 'n30']
ALL = {'mark': mark, 'chest': chest, 'berry': berry} | {f'gold_{i}': gold(i) for i in range(3)} | {f'rock_{i}': rock(i) for i in range(3)} | {n: nature.ALL[n] for n in KEEP} | {n: getattr(life, n) for n in ('a_deer', 'a_sheep', 'a_hen', 'a_bird')} | {n: extra.ALL[n] for n in ('bridge_0', 'bridge_2')}
