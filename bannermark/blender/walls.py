# Mauern und Tore. Mittelstück am Ursprung, Arm von der Zellmitte bis zur Kante (+x, .75 lang); Tore 3 Zellen breit, 1 tief
from common import *
import settle, extra
def stake(k, x, z, h, r=.088): k.cyl(mix(WOOD, BARK, k.R(.1, .8)), (x, 0, z), r, h, 6, .95); k.cone(CUT, (x, h - .01, z), r * .95, .17, 6)
def wallw_c(k): 
    k.ao = .5; k.cyl(BARK, (0, 0, 0), .15, .84, 8, .94); k.cone(CUT, (0, .83, 0), .142, .2, 8); k.cyl(T, (0, .56, 0), .165, .13, 8, m='t'); k.cyl(ROPE, (0, .52, 0), .17, .045, 8); k.cyl(ROPE, (0, .68, 0), .165, .04, 8)
def wallw_a(k):
    k.ao = .5; [stake(k, (i + 1) * .75 / 4.5, 0, [.66, .7, .64, .68][i]) for i in range(4)]; [k.rod(WOOD2, (0, y, s * .095), (.75, y, s * .095), .032, 5) for y in (.22, .5) for s in (1, -1)]
SW, SW2 = 0xa8a195, 0xbdb5a6
def walls_c(k):
    k.ao = .6; k.box(tint(SW, .86), (0, 0, 0), (.64, .14, .64), b=.02); k.box(SW, (0, .1, 0), (.56, .86, .56), b=.02); k.box(SW2, (0, .92, 0), (.64, .07, .64), b=0); [k.box(SW2, (sx * .22, .97, sz * .22), (.18, .19, .18), b=0) for sx in (1, -1) for sz in (1, -1)]
    [k.box(mix(SW, STONE2, k.R(0, .8)), (math.sin(a) * .275 + math.cos(a) * u, y, math.cos(a) * .275 - math.sin(a) * u), (.19, .12, .04), (0, a, 0), b=0) for a in (0, PI / 2, PI, -PI / 2) for u, y in ((-.13, .22), (.13, .1))]; k.add([(-.12, .98, -.12), (.12, .98, -.12), (.12, .98, .12), (-.12, .98, .12), (0, 1.28, 0)], [(0, 4, 1), (1, 4, 2), (2, 4, 3), (3, 4, 0)], T, 't', jit=0); k.ball(GOLD, (0, 1.29, 0), .035, 0)
def walls_a(k):
    k.ao = .6; k.box(tint(SW, .86), (.375, 0, 0), (.75, .13, .5), b=0); k.box(SW, (.375, .1, 0), (.75, .68, .42), b=0); k.box(SW2, (.375, .76, 0), (.75, .06, .5), b=0); [k.box(SW2, (x, .8, s * .2), (.15, .2, .1), b=0) for x in (.375, .625) for s in (1, -1)]; [k.box(SW, (.375, .8, s * .2), (.75, .08, .09), b=0) for s in (1, -1)]
    [k.box(mix(SW, k.pick([STONE2, STONE3]), k.R(.1, .8)), (x, y, s * .212), (.2, .12, .03), b=0) for s in (1, -1) for x, y in ((.36, .18), (.6, .34), (.36, .52), (.15, .4))]
def gatew(k):
    yard(k, 4.4, 1.4, 0x94805a); k.ao = .6; [stake(k, s * (2.167 - i * .1667), 0, [.68, .64, .7, .66, .7, .66][i]) for s in (1, -1) for i in range(6)]; [k.rod(WOOD2, (s * 1.2, y, z), (s * 2.25, y, z), .032, 5) for s in (1, -1) for y in (.22, .5) for z in (.095, -.095)]
    for s in (1, -1):
        [k.box(BARK, (s * .98, 0, z), (.2, 2.15, .17), b=.02) for z in (.24, -.24)]; k.box(WOOD2, (s * .98, 1.28, 0), (.34, .1, .75), b=0); k.beam(WOOD, (s * 1.0, .0, .62), (s * .98, 1.05, .3), .09, .09, 0); k.beam(WOOD, (s * 1.0, .0, -.62), (s * .98, 1.05, -.3), .09, .09, 0); hang(k, (s * 1.0, 1.2, .46), .36, .72, rod=BONE); [k.cone(CUT, (s * .98, 2.13, z), .12, .2, 4) for z in (.24, -.24)]
    k.box(WOOD, (0, 1.9, .24), (2.45, .17, .15), b=0); k.box(WOOD, (0, 1.9, -.24), (2.45, .17, .15), b=0); k.cyl(WOOD2, (-.85, 2.1, 0), .09, 1.7, 8, 1, (0, 0, -PI / 2)); [k.rod(ROPE, (x, 1.15, 0), (x, 2.15, 0), .014, 4) for x in (-.5, .5)]; mast(k, (-.98, 2.2, .24), .8, .62, .4, knob=BONE); mast(k, (.98, 2.2, .24), .8, .62, .4, knob=BONE)
    with k.part('door', (0, 0, 0)): [(k.box(mix(WOOD, BARK, k.R(0, .6)), (x, .03, 0), (.2, 1.08, .12), b=0), k.add([(x - .1, .04, .06), (x + .1, .04, .06), (x, -.0, 0)], [(0, 2, 1)], DARK)) for x in [-.735 + i * .21 for i in range(8)]]; [k.box(WOOD2, (0, y, s * .085), (1.66, .12, .06), b=0) for y in (.25, .8) for s in (1, -1)]; k.beam(WOOD2, (-.75, .3, .09), (.75, .85, .09), .1, .05, 0); buckler(k, (0, .62, .15), .17, T, IRON)
def gates(k):
    yard(k, 4.4, 1.4, 0x8f887a); k.ao = .9
    for s in (1, -1): k.box(tint(SW, .86), (s * 1.95, 0, 0), (.6, .13, .5), b=0); k.box(SW, (s * 1.95, .1, 0), (.6, .68, .42), b=0); k.box(SW2, (s * 1.95, .76, 0), (.6, .06, .5), b=0); [k.box(SW2, (s * 2.125, .8, z * .2), (.15, .2, .1), b=0) for z in (1, -1)]; masonry(k, (s * 1.22, 0, 0), .88, 2.15, 1.3, SW, 20); k.box(SW2, (s * 1.22, 2.12, 0), (1.02, .12, 1.42), b=0); crenel(k, 1.02, 1.42, 2.24, SW2, (s * 1.22, 0), s=.2); hang(k, (s * 1.22, 1.85, .69), .48, 1.15); hang(k, (s * 1.22, 1.85, -.69), .48, 1.15, PI); slit(k, (s * 1.22, .35, .655)); hip(k, (s * 1.22, 2.24, 0), .78, 1.05, .72, 0x4a5f7a, 0x6480a0, 3); mast(k, (s * 1.22, 2.9, 0), .75, .62, .4)
    for z in (1, -1): k.box(SW, (0, 1.2, z * .42), (1.6, 1.0, .34), b=0); k.box(SW2, (0, 2.17, z * .42), (1.62, .1, .42), b=0); [k.box(SW2, (x, 2.25, z * .5), (.2, .2, .13), b=0) for x in (-.54, -.18, .18, .54)]; [k.box(SW2, (x, 1.12 + (.06 if x == 0 else 0), z * .6), (.2, .22, .07), (0, 0, -x * .25), b=0) for x in (-.6, -.3, 0, .3, .6)]; buckler(k, (0, 1.72, z * .61), .2, T, GOLD, 0 if z > 0 else PI, 0, 'kite')
    with k.part('door', (0, 0, 0)): [(k.box(IRON, (x, .06, 0), (.055, 1.14, .055), b=0), k.cone(IRON, (x, .07, 0), .04, -.07, 4)) for x in [-.72 + i * .24 for i in range(7)]]; [k.box(IRON, (0, y, 0), (1.54, .055, .06), b=0) for y in (.22, .52, .82, 1.12)]
def rubble(c):
    def f(k):
        w = c * 1.5; n = int(w * w * 1.25); yard(k, w * .94, w * .94, 0x6f6456); C = [0x8a8378, STONE2, STONE3, 0x7a3a2a, 0xa5532f]; q = lambda: max(-.42, min(.42, k.r.gauss(0, .2))) * w
        for _ in range(n): x, z = q(), q(); h = max(0, 1 - math.hypot(x, z) / (w * .42)); k.rock(mix(k.pick(C), 0x3a322c, k.R(0, .4)), (x, h * .32 * c * .35, z), k.R(.12, .26) + h * .1, 10)
        [k.beam(mix(DARK, WOOD, k.R(0, .6)), (x := q(), .05, z := q()), (x * .6 + k.R(-.5, .5), k.R(.2, .45 + c * .14), z * .6 + k.R(-.5, .5)), .1, .1, 0) for _ in range(int(n * .3))]
        for x, z, r in ((-w * .36, -w * .34, 0), (w * .34, -w * .3, PI / 2), (-w * .3, w * .34, 0))[:c]:
            for i in range(4): h = k.R(.2, .7); k.box(mix(0x9a9284, 0x3a322c, k.R(0, .3)), (x + (i - 1.5) * .25 * math.cos(r), .02, z + (i - 1.5) * .25 * math.sin(r)), (.25, h, .18), (0, -r, 0), b=.02)
        [k.box(mix(0xa5532f, 0x7a3a2a, k.R()), (q(), .03, q()), (.2, .04, .16), (k.R(-.2, .2), k.R(0, 3), k.R(-.2, .2)), b=0) for _ in range(n // 2)]; [k.ball(EMBER, (q(), .07, q()), .05, 0, .2, m='g') for _ in range(2 * c)]; k.mark('smoke', (0, .4, 0)); c > 2 and k.mark('smoke', (w * .22, .3, -w * .18))
    return f
Z = {'22': (3., 3.), '32': (4.5, 3.), '33': (4.5, 4.5), '44': (6., 6.), '55': (7.5, 7.5)}
def found(w, d):
    def f(k): settle.found(k, w, d)
    return f
def scaf(w, d):
    def f(k): settle.scaf(k, w, d)
    return f
ALL = {n: globals()[n] for n in ('wallw_c', 'wallw_a', 'walls_c', 'walls_a', 'gatew', 'gates')} | {f'rubble_{c}': rubble(c) for c in (2, 3, 4)} | {f'found_{z}': found(*q) for z, q in Z.items()} | {f'scaf_{z}': scaf(*q) for z, q in Z.items()}
