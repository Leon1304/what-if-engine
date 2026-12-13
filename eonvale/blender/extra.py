# Dorfplatz, Brücken, Verbindungen zwischen Gebäuden, Ruinen, Gerüst, Boote und die großen Bauwerke.
from parts import *
from age0 import tusks, skull, hut
from age1 import statue, portico, pergola, basin, WHITE, CREAM, SAND, BLUE, RED
from age2 import hip, gothic, stall, fach
# ---------- Dorfplatz (Feuerstelle in der Mitte) ----------
def plaza_0(k):
    yard(k, 4.7, 4.7, 0xa88a5a); fire(k, (0, 0, 0), 1.75); [log(k, (math.sin(a) * 1.15, 0, math.cos(a) * 1.15), .9, .1, a) for a in (.5, 1.6, 2.7, 3.8, 5.0)]
    with k.at((-1.55, 0, -1.35)): k.rod(WOOD, (0, 0, 0), (0, 1.7, 0), .13, 8, .9); [k.box(c, (0, y, .1), (.26, .22, .1), b=.02) for y, c in ((.35, 0xb5382e), (.85, 0x3f78a8), (1.3, 0xe0a030))]; [k.ball(0xf4f0e8, (s * .06, y + .13, .16), .03, 0) for y in (.35, .85, 1.3) for s in (1, -1)]; k.beam(WOOD2, (-.5, 1.42, 0), (.5, 1.42, 0), .1, .06, 0); tusks(k, (0, 1.6, 0), .5, .4)
    [k.rock(STONE, (math.sin(a) * 2.05, 0, math.cos(a) * 2.05), k.R(.1, .18), 11) for a in [i / 13 * TAU for i in range(13)]]; basket(k, (1.5, 0, -1.0), 1.4); sack(k, (1.75, 0, -.7), HIDE, 1.1); rack_(k, (1.55, 0, 1.4))
def rack_(k, p):
    import age0; age0.rack(k, p, -.6, 'fish', .9)
def pave(k, r, c, c2, n=5, w=.34, y=.035):
    for j in range(n):
        q = r * (j + .7) / n; m = max(5, int(TAU * q / w)); d = r / n * .92
        for i in range(m): a = (i + j * .5) / m * TAU; k.box(mix(c, c2, k.R()), (math.sin(a) * q, 0, math.cos(a) * q), (TAU * q / m * .93, y * k.R(.8, 1.2), d), (0, a, 0), b=0)
def plaza_1(k):
    k.cyl(0xb9a681, (0, 0, 0), 2.3, .025, 28); pave(k, 2.25, 0xe2d4b4, 0xcdb98e, 6, .42); k.cyl(MARBLE, (0, 0, 0), .62, .12, 16, 1, b=.02); k.cyl(MARBLE, (0, .12, 0), .46, .12, 16, 1, b=.02); k.cyl(0xc98a3a, (0, .24, 0), .16, .1, 10, 1.9); k.cyl(0x2a211c, (0, .33, 0), .28, .015, 10); k.mark('fire', (0, .36, 0)); [k.ball(EMBER, (k.R(-.14, .14), .36, k.R(-.14, .14)), .07, 0, .2, m='g') for _ in range(4)]
    [(column(k, (math.sin(a) * 1.95, .03, math.cos(a) * 1.95), .85, .08), k.ball(0xd9b04a, (math.sin(a) * 1.95, .95, math.cos(a) * 1.95), .09, 1)) for a in (PI * .75, -PI * .75, PI * .25, -PI * .25)]; statue(k, (-1.5, .03, -.9), 1.15, ry=.6); basin(k, (1.45, .03, -1.0), .42); bench(k, (1.35, .03, .75), -1.1); bench(k, (-1.35, .03, .75), 1.1); [bed(k, (math.sin(a) * 1.75, .02, math.cos(a) * 1.75), .9, .22, a, 9) for a in (0, PI)]
def plaza_2(k):
    k.cyl(0x8f877a, (0, 0, 0), 2.3, .02, 28); pave(k, 2.25, 0xa8a093, 0x8a8378, 9, .23); k.cyl(STONE2, (0, 0, 0), .6, .16, 8, 1, b=.02); k.cyl(STONE, (0, .16, 0), .34, .12, 8, 1, b=.02); k.cyl(IRON, (0, .28, 0), .17, .2, 8, 1.6); k.mark('fire', (0, .5, 0)); [k.ball(EMBER, (k.R(-.13, .13), .5, k.R(-.13, .13)), .08, 0, .2, m='g') for _ in range(4)]
    well(k, (-1.45, 0, -.95), 'slate'); stall(k, (1.35, 0, -1.05), .95, -.4, 0xb5382e, 'fruit'); stall(k, (1.55, 0, .65), .85, -1.3, 0x3f6f9a, 'bread'); barrel(k, (.75, 0, -1.6)); crate(k, (1.0, 0, 1.4), .26, .3, 0xe6a52e); bench(k, (-1.25, 0, .85), 1.0); cart(k, (-.5, 0, 1.6), .1, 'hay')
    for a in (PI * .95, -PI * .42, PI * .42): x, z = math.sin(a) * 2.0, math.cos(a) * 2.0; k.rod(IRON, (x, 0, z), (x, .95, z), .028, 6); lantern(k, (x, .93, z), 1.5)
# ---------- Brücken: entlang x, Mitte = Fluss ----------
def bridge_0(k):
    [log(k, (0, .0, z), 5.0, .13, k.R(-.02, .02)) for z in (-.36, 0, .36)]; [k.rod(mix(WOOD2, WOOD, k.R()), (x, .27, -.56), (x + k.R(-.04, .04), .27, .56), .055, 6) for x in [-2.3 + i * .13 for i in range(36)]]
    for s in (1, -1): [k.rod(WOOD, (x, .2, s * .52), (x + k.R(-.04, .04), .72, s * .56), .035, 5) for x in (-2.2, -1.1, 0, 1.1, 2.2)]; k.tube(0xc9a86a, [(-2.2 + i * .55, .68 - (.08 if i % 2 else 0), s * .56) for i in range(9)], .018, 4)
    [k.rod(BARK, (x, -1.0, z), (x, .1, z), .08, 6) for x in (-.8, .8) for z in (-.34, .34)]
def arch(k, c, c2, w=1.1, L=2.5, rise=.42, n=13, r_=1.35):
    for i in range(n):                                                  # Bogensteine
        a = PI * (i + .5) / n; x, y = math.cos(a) * r_, math.sin(a) * .95 - .55; k.box(mix(c, c2, k.R()), (x, y - .14, 0), (TAU * r_ / 2 / n * .98, .3, w), (0, 0, a - PI / 2), b=.02)
    P = lambda x: .06 + rise * max(0, 1 - (x / L) ** 2); m = 18
    for i in range(m):
        x0, x1 = -L + 2 * L * i / m, -L + 2 * L * (i + 1) / m; y0, y1 = P(x0), P(x1); a = math.atan2(y1 - y0, x1 - x0)
        k.box(mix(c, c2, k.R()), ((x0 + x1) / 2, (y0 + y1) / 2 - .1, 0), ((x1 - x0) * 1.03, .12, w), (0, 0, a), b=.01)
        for s in (1, -1): k.box(mix(c, c2, k.R()), ((x0 + x1) / 2, (y0 + y1) / 2, s * (w / 2 - .06)), ((x1 - x0) * .98, .24, .13), (0, 0, a), b=.02); abs((x0 + x1) / 2) > r_ * .75 and k.box(mix(c, c2, k.R()), ((x0 + x1) / 2, -.75, s * (w / 2 - .07)), ((x1 - x0), (y0 + y1) / 2 + .68, .12), b=0)
    return P
def bridge_1(k):
    P = arch(k, SAND, 0xe8d8b4); [statue(k, (x, P(x) - .02, z * .62), .62, ry=0) for x in (-2.15, 2.15) for z in (-1, 1)]; [k.cyl(MARBLE, (0, P(0) + .2, s * .5), .09, .16, 8, 1.5) or bush(k, (0, P(0) + .33, s * .5), .1, 0xe84393) for s in (1, -1)]
def bridge_2(k):
    P = arch(k, 0xa39c90, 0x8c857a, 1.2)
    for x in (-1.9, 0, 1.9):
        for s in (1, -1): k.box(STONE2, (x, P(x) - .1, s * .56), (.22, .48, .22)); k.rod(IRON, (x, P(x) + .36, s * .56), (x, P(x) + .72, s * .56), .02, 5); lantern(k, (x, P(x) + .7, s * .56), 1.3)
    [banner(k, (x, P(x) + .2, -.56), 1.0, c, .24) for x, c in ((-1.0, 0xb5382e), (1.0, 0x3f6f9a))]; [vine(k, (x, -.3, .62), .5, .7, 9) for x in (-1.7, 1.75)]
def foot(k, a):                                                         # Steg über den Bach: entlang z
    L = 1.5
    if a == 0: [log(k, (x, -.04, 0), 2.9, .1, PI / 2) for x in (-.2, .0, .2)]; [k.rod(WOOD, (-.32, 0, z), (-.36, .5, z), .025, 5) for z in (-1.2, 0, 1.2)]; k.tube(0xc9a86a, [(-.36, .48, -1.2), (-.36, .4, -.6), (-.36, .48, 0), (-.36, .4, .6), (-.36, .48, 1.2)], .014, 4)
    elif a == 1: [k.box(mix(0xe2d4b4, SAND, k.R()), (0, .02 + .2 * (1 - (z / L) ** 2), z), (.8, .12, .27), (-.26 * z / L, 0, 0), b=.02) for z in [-1.35 + i * .27 for i in range(11)]]; [k.box(WHITE, (s * .38, .1, z), (.1, .3, .1)) for s in (1, -1) for z in (-1.25, 1.25)]
    else: [k.box(mix(WOOD2, WOOD, k.R()), (0, .04 + .22 * (1 - (z / L) ** 2), z), (.8, .05, .16), (-.28 * z / L, 0, 0), b=0) for z in [-1.4 + i * .175 for i in range(17)]]; [k.box(DARK, (s * .38, .0, z), (.06, .62 + .2 * (1 - abs(z)), .06), b=0) for s in (1, -1) for z in (-1.2, 0, 1.2)]; [k.beam(WOOD, (s * .38, .62, -1.2), (s * .38, .82, 0), .05, .05, 0) or k.beam(WOOD, (s * .38, .82, 0), (s * .38, .62, 1.2), .05, .05, 0) for s in (1, -1)]
# ---------- Verbindungen: eine Zelle lang (1.5) entlang x ----------
def link(k, a, n):
    if n == 0:                                                          # Hecke bzw. Flechtzaun
        if a == 0: fence(k, (-.72, 0), (.72, 0)); [bush(k, (x, 0, .1), .13, 0xf2b705) for x in (-.5, .1, .55)]
        elif a == 1: [k.box(mix(0x5f8f44, 0x7aa852, k.R()), (x, 0, 0), (.3, .3, .24), b=.05) for x in (-.6, -.3, 0, .3, .6)]; [k.blob(mix(LEAF, LEAF2, k.R()), (k.R(-.7, .7), k.R(.1, .32), k.R(-.12, .12)), (.07, .05, .07), 0, .2) for _ in range(12)]; [k.ball(0xf4f0e8, (k.R(-.7, .7), k.R(.15, .33), .12), .025, 0) for _ in range(7)]
        else: [k.blob(mix(0x4f7f3a, 0x6f9f4a, k.R()), (x, .17, 0), (.19, .19, .15), 1, .1) for x in (-.6, -.3, 0, .3, .6)]; [k.ball(k.pick([0xe84393, 0xf4f0e8, 0xb5382e]), (k.R(-.7, .7), k.R(.15, .34), k.R(.04, .15)), .034, 0) for _ in range(14)]; k.box(STONE, (0, 0, .17), (1.45, .05, .07), b=0)
    elif n == 1:                                                        # Leine / Pergola / Wäsche
        if a == 0: [k.rod(WOOD, (x, 0, 0), (x * 1.04, .95, 0), .035, 5) for x in (-.68, .68)]; k.tube(0xc9a86a, [(-.7, .92, 0), (-.25, .82, 0), (.25, .82, 0), (.7, .92, 0)], .01, 4); [k.add([(x, .84, 0), (x + .24, .84, 0), (x + .2, .5, .03), (x + .04, .46, .03)], [(0, 3, 2, 1), (1, 2, 3, 0)], k.pick([HIDE, HIDE2, 0xc9a878])) for x in (-.5, -.12, .25)]
        elif a == 1: pergola(k, (0, 0, 0), 1.3, .62, .85)
        else: [k.box(WOOD, (x, 0, 0), (.07, 1.0, .07), b=0) or k.box(WOOD, (x, .92, 0), (.06, .06, .4), b=0) for x in (-.68, .68)]; [k.tube(0xe8e0d0, [(-.68, .94, z), (0, .86, z), (.68, .94, z)], .007, 3) for z in (-.15, .15)]; [k.box(k.pick([0xf4f0e8, 0xb9cfdc, 0xe3b7a0, 0xb5382e, 0xe6c26a]), (x, .88 - h, z), (.2, h, .012), (k.R(-.12, .12), 0, 0), b=0) for x, z, h in ((-.5, .15, .32), (-.24, .15, .24), (.05, .15, .36), (.32, .15, .26), (-.35, -.15, .3), (0, -.15, .3), (.4, -.15, .34))]
    elif n == 2:                                                        # Bogen mit Ranken / gedeckter Gang
        if a == 0: tusks(k, (0, 0, 0), 1.1, 1.15); [k.blob(mix(LEAF, LEAF2, k.R()), (math.cos(t) * .62, .2 + math.sin(t) * .95, k.R(-.04, .04)), (.08, .07, .07), 0, .2) for t in [i / 11 * PI for i in range(12)]]; [k.ball(0xf2b705, (math.cos(t) * .64, .22 + math.sin(t) * .95, .08), .03, 0) for t in (.4, .9, 1.5, 2.1, 2.7)]
        elif a == 1: [column(k, (x, 0, 0), .95, .08) for x in (-.58, .58)]; k.box(MARBLE, (0, .95, 0), (1.45, .13, .26)); k.box(BLUE, (0, .98, .135), (1.35, .06, .012), b=0); [k.blob(mix(LEAF, LEAF2, k.R()), (k.R(-.65, .65), k.R(.95, 1.14), k.R(-.12, .14)), (.08, .05, .07), 0, .2) for _ in range(12)]; [k.ball(0xe84393, (k.R(-.65, .65), k.R(1.0, 1.15), .14), .03, 0) for _ in range(8)]
        else: [k.box(WOOD, (x, 0, z), (.09, .72, .09), b=0) for x in (-.62, .62) for z in (-.26, .26)]; k.box(WOOD2, (0, .7, 0), (1.55, .07, .62), b=0); [k.box(DARK, (x, .77, s * .28), (.05, .34, .05), b=0) for x in (-.7, -.35, 0, .35, .7) for s in (1, -1)]; [k.box(WOOD, (0, y, s * .28), (1.5, .045, .045), b=0) for y in (.9, 1.08) for s in (1, -1)]; [k.box(DARK, (x, .77, s * .28), (.06, .62, .06), b=0) for x in (-.7, .7) for s in (1, -1)]; roof(k, 'shingle', (0, 1.38, 0), 1.45, .62, .3, .08); [k.box(WOOD, (0, .62, s * .28), (.4, .1, .09), b=0) or bush(k, (x, .68, s * .33), .07, 0xe84393) for s in (1,) for x in (-.15, .15)]; [k.beam(WOOD, (s * .62, .45, .26), (s * .3, .72, .26), .05, .05, 0) for s in (1, -1)]
    elif n == 3:
        if a == 0: [k.rock(STONE2, (x, 0, s * .2), .075, 9) for x in (-.6, -.3, 0, .3, .6) for s in (1, -1)]; k.box(MUD, (0, 0, 0), (1.3, .04, .36), b=0); [plant(k, (x, .03, 0), .15, LEAF, 5) or flower(k, (x + .1, .03, .06), None, .17) for x in (-.5, -.2, .1, .4)]
        else: bed(k, (0, 0, 0), 1.4, .34, 0, 18, STONE2 if a == 2 else MARBLE); a == 1 and tree(k, (0, 0, 0), .42, 'cypress'); a == 2 and [bush(k, (x, 0, 0), .1, 0xb5382e) for x in (-.45, .45)]
    else:                                                               # Licht
        if a == 0: torch(k, (0, 0, 0), .75); [k.rock(STONE, (math.cos(t) * .09, 0, math.sin(t) * .09), .05, 8) for t in (0, 2, 4)]
        elif a == 1: column(k, (0, 0, 0), .62, .06); k.cyl(0xc98a3a, (0, .62, 0), .05, .07, 8, 2); k.ball(EMBER, (0, .72, 0), .06, 0, .2, m='g'); k.mark('fire', (0, .72, 0))
        else: k.cyl(STONE2, (0, 0, 0), .08, .08, 8); k.rod(IRON, (0, .06, 0), (0, .95, 0), .022, 6); k.rod(IRON, (0, .9, 0), (.16, .98, 0), .013, 4); lantern(k, (.16, .82, 0), 1.1); bush(k, (0, 0, 0), .09, 0xf2b705)
# ---------- Ruine ----------
def ruin(k, a, w, d):
    yard(k, w * .96, d * .96, 0x5f5348); n = int(w * d * 2.2); C = [(0x4a3a2e, WOOD, HIDE2), (CREAM, TERRA, STONE2), (0x8a8378, 0x7a3a2a, STONE2)][a]
    [k.rock(mix(k.pick(C), 0x2a211c, k.R(0, .5)), (k.R(-.42, .42) * w, .02, k.R(-.42, .42) * d), k.R(.08, .22), 11) for _ in range(n)]; [k.beam(mix(DARK, 0x1c1512, k.R(0, .7)), (x := k.R(-.4, .4) * w, .04, z := k.R(-.4, .4) * d), (x + k.R(-.6, .6), k.R(.1, .75), z + k.R(-.6, .6)), .08, .08) for _ in range(int(n * .4))]
    for x, z, r in ((-w * .38, -d * .36, 0), (w * .36, -d * .37, 0), (-w * .4, d * .1, PI / 2)):
        for i in range(4): h = k.R(.15, .62) * (1.2 if a else .8); k.box(mix(C[0], 0x2a211c, k.R(.1, .5)), (x + (i - 1.5) * .22 * math.cos(r), .02, z + (i - 1.5) * .22 * math.sin(r)), (.21, h, .13), (0, -r, 0), b=.02)
    [k.ball(EMBER, (k.R(-.35, .35) * w, .06, k.R(-.35, .35) * d), .05, 0, .2, m='g') for _ in range(6)]; k.mark('smoke', (0, .3, 0)); k.mark('smoke', (w * .25, .3, -d * .2))
def scaffold(k):
    [k.rod(WOOD, (x, 0, z), (x, 1.3, z), .035, 5) for x in (-.72, .72) for z in (-.2, .2)]; [k.box(mix(WOOD2, WOOD, k.R()), (0, y, z), (1.6, .04, .13), b=0) for y in (.62, 1.24) for z in (-.14, 0, .14)]; k.rod(WOOD, (-.72, .05, .22), (.72, 1.2, .22), .022, 5); k.rod(WOOD, (.72, .05, -.22), (-.72, 1.2, -.22), .022, 5); ladder(k, (.4, 0, .34), (.4, 1.3, .2), .2)
def boat(k, a):
    if a == 0: [log(k, (0, .0, (i - 1.5) * .16), 1.1, .075, 0) for i in range(4)]; [k.box(DARK, (x, .14, 0), (.07, .04, .7), b=0) for x in (-.35, .35)]; k.rod(WOOD, (.1, .1, 0), (.1, .9, 0), .022, 5); k.add([(.1, .85, 0), (.1, .35, 0), (-.4, .4, .05)], [(0, 1, 2), (2, 1, 0)], HIDE)
    else:
        c = [0, 0x8a5a32, 0x6b4a2e][a]; L = 1.0 if a == 1 else 1.15; P = [(-L, .25), (-L * .6, .03), (0, 0), (L * .6, .03), (L, .3)]; W = [.04, .26, .32, .26, .02]
        for i in range(4):
            for s in (1, -1): k.add([(P[i][0], P[i][1] - .08, s * W[i] * .5), (P[i + 1][0], P[i + 1][1] - .08, s * W[i + 1] * .5), (P[i + 1][0], P[i + 1][1] + .2, s * W[i + 1]), (P[i][0], P[i][1] + .2, s * W[i])], [(0, 1, 2, 3), (3, 2, 1, 0)], c); k.rod(0xd9b04a if a == 1 else DARK, (P[i][0], P[i][1] + .2, s * W[i]), (P[i + 1][0], P[i + 1][1] + .2, s * W[i + 1]), .022, 5)
        k.box(WOOD2, (0, .08, 0), (1.25, .03, .46), b=0); k.rod(WOOD, (0, .05, 0), (0, 1.25, 0), .028, 6); k.rod(WOOD, (-.0, 1.15, -.42), (0, 1.15, .42), .018, 5); m = 6; [k.add([(.02 + .1 * 0, 1.14, -.4 + i * .8 / m), (.02, 1.14, -.4 + (i + 1) * .8 / m), (.14, .42, -.36 + (i + 1) * .72 / m), (.14, .42, -.36 + i * .72 / m)], [(0, 1, 2, 3), (3, 2, 1, 0)], [0xb5432f, 0xf4ead2][i % 2] if a == 1 else [0xf4ead2, 0x3f6f9a][i % 2]) for i in range(m)]; barrel(k, (-.45, .1, .08), .7); crate(k, (.4, .1, 0), .2)
def foe_ship(k): boat(k, 2); k.rod(0x1c1512, (0, 1.2, 0), (0, 1.5, 0), .015, 4); k.add([(0, 1.5, 0), (0, 1.28, 0), (-.35, 1.36, .03)], [(0, 1, 2), (2, 1, 0)], 0x1c1512); [k.cyl(0xb5382e, (x, .22, .33), .09, .02, 8, 1, (PI / 2, 0, 0)) for x in (-.4, -.1, .2)]
# ---------- Große Bauwerke, je Abschnitt ein Modell ----------
def deck(k, p, w, d):
    """Balkenlage auf einem noch offenen Bauabschnitt (verschwindet später unter dem Dach)"""
    n = max(2, int(w / .3)); k.box(0x4a3a2c, p, (w, .02, d), b=0); [k.box(mix(WOOD2, WOOD, k.R()), (p[0] - w / 2 + w * (i + .5) / n, p[1] + .02, p[2]), (w / n * k.R(.55, .9), .035, d * k.R(.9, 1)), b=0) for i in range(n)]
def block(k, p, d, ry=0, c=STONE): k.box(mix(c, k.pick([STONE2, STONE3]), k.R(0, .5)), p, d, (k.R(-.03, .03), ry, k.R(-.03, .03)), b=.06)
def mon0_0(k):
    k.ao = 1.6; k.cyl(0x9a8f7a, (0, 0, 0), 2.9, .05, 26); n = 10; R = 2.35
    for i in range(n):
        a = (i + .5) / n * TAU
        with k.at((math.sin(a) * R, .02, math.cos(a) * R), a): block(k, (0, 0, 0), (.62, 1.75 + k.R(-.06, .06), .42)); k.blob(0x7f9a4a, (k.R(-.2, .2), k.R(.1, 1.2), .22), (.14, .16, .03), 0, .2); i % 2 == 0 and [k.box(0xb04a34, (0, .7 + q * .22, -.22), (.22 - q * .05, .05, .02), (0, 0, k.R(-.4, .4)), b=0) for q in (0, 1)]
        b = a + TAU / n / 2
        with k.at((math.sin(b) * R, 1.76, math.cos(b) * R), b): block(k, (0, 0, 0), (1.5, .32, .46))
    for a in (PI * .78, PI, -PI * .78):
        with k.at((math.sin(a) * 1.25, .02, math.cos(a) * 1.15), a): [block(k, (s * .34, 0, 0), (.36, 2.2, .36)) for s in (1, -1)]; block(k, (0, 2.2, 0), (1.15, .34, .44))
    block(k, (0, .04, .1), (1.1, .34, .6)); k.cyl(0xe0a030, (0, .38, .1), .17, .02, 12); [k.beam(0xe0a030, (math.cos(a) * .2, .385, .1 + math.sin(a) * .2), (math.cos(a) * .28, .385, .1 + math.sin(a) * .28), .04, .02, 0) for a in [i / 8 * TAU for i in range(8)]]; [torch(k, (s * .85, 0, .9), .75) for s in (1, -1)]; fire(k, (0, 0, 1.25), 1.0)
def mon1_0(k):                                                          # Tempel: Stufen, Cella, Säulen
    k.ao = 1.6; W, D = 4.6, 5.4; [k.box(tint(MARBLE, .93 + i * .02), (0, i * .16, 0), (W + .6 - i * .3, .17, D + .6 - i * .3), b=.02) for i in range(3)]
    k.box(CREAM, (0, .48, -.2), (W - 1.7, 1.75, D - 1.9), b=.02); k.box(0xb5745a, (0, .48, -.2), (W - 1.68, .3, D - 1.88), b=0); door(k, (0, .48, (D - 1.9) / 2 - .2 + .02), 0, .8, 1.25, 'plank', 0xc98a3a); H = 1.75
    for i in range(5): [column(k, (-W / 2 + .28 + i * (W - .56) / 4, .48, s * (D / 2 - .28)), H, .15) for s in (1, -1)]
    for i in range(1, 5): [column(k, (s * (W / 2 - .28), .48, -D / 2 + .28 + i * (D - .56) / 5), H, .15) for s in (1, -1)]
    deck(k, (0, 2.22, -.2), W - 1.9, D - 2.1)
    [(k.box(MARBLE, (s * 1.1, 0, D / 2 + .55), (.5, .5, .6)), statue(k, (s * 1.1, .5, D / 2 + .55), .95, gold=True)) for s in (1, -1)]; [torch(k, (s * 1.9, 0, D / 2 + .65), .9) for s in (1, -1)]
def mon1_1(k):                                                          # Gebälk, Giebel, Dach
    k.ao = 1.2; W, D, y = 4.6, 5.4, 2.23; k.box(MARBLE, (0, y, 0), (W, .22, D)); [k.box(BLUE, (0, y + .22, s * (D / 2 - .05)), (W, .2, .06), b=0) or k.box(BLUE, (s * (W / 2 - .05), y + .22, 0), (.06, .2, D), b=0) for s in (1, -1)]; k.box(MARBLE, (0, y + .2, 0), (W - .1, .24, D - .1)); [k.box(0xd9b04a, (x, y + .24, s * (D / 2 + .0)), (.12, .16, .05), b=0) for x in [-W / 2 + .2 + i * .42 for i in range(11)] for s in (1, -1)]; k.box(MARBLE, (0, y + .43, 0), (W + .2, .1, D + .2)); L = y + .53
    for s in (1, -1):
        with k.at((0, L, s * (D / 2 - .06))): k.gablewall(0xe4d8c0, (0, 0, 0), W, .95, .1); k.cyl(0xd9b04a, (0, .18, s * .06 - (.02 if s < 0 else 0)), .24, .05, 14, 1, (PI / 2, 0, 0)); [k.blob(0xf4efe4, (x, .18, s * .07), (.1, .15, .05), 1, .05) for x in (-.8, -.5, .5, .8)]; statue(k, (0, .95, 0), .62, gold=True); [k.cone(0xd9b04a, (q * (W / 2 - .05), 0, 0), .12, .34, 6) for q in (1, -1)]
    with k.at((0, L, 0), PI / 2): roof(k, 'tile', (0, 0, 0), D - .1, W, .98, .16)
def masonry2(k, p, w, h, d, c=0xb7ab98, n=20): masonry(k, p, w, h, d, c, n)
def mont(k, n):                                                         # Markthalle
    k.ao = 1.6; W, D = 4.6, 4.0
    if n == 0:
        k.box(STONE, (0, 0, 0), (W + .6, .14, D + .6)); pave2(k, W + .4, D + .4); 
        for x in [-W / 2 + .2 + i * (W - .4) / 4 for i in range(5)]:
            for z in (-D / 2 + .2, D / 2 - .2): masonry(k, (x, .14, z), .36, 1.15, .36, 0xb7ab98, 5)
        for z in (-.6, .6): [masonry(k, (s * (W / 2 - .2), .14, z), .36, 1.15, .36, 0xb7ab98, 5) for s in (1, -1)]
        for i in range(4):
            x = -W / 2 + .2 + (i + .5) * (W - .4) / 4
            for s in (1, -1): [k.box(STONE2, (x + math.cos(a) * .36, 1.12 + math.sin(a) * .26, s * (D / 2 - .2)), (.2, .14, .34), (0, 0, a - PI / 2), b=.01) for a in [PI * (q + .5) / 5 for q in range(5)]]
        stall(k, (-1.1, .14, .4), .9, 0, 0xb5382e, 'fruit'); stall(k, (1.1, .14, .4), .9, 0, 0x3f6f9a); stall(k, (0, .14, -.7), .9, 0, 0xe0a030, 'fruit')
    elif n == 1:
        with k.at((0, 1.5, 0)): k.box(STONE2, (0, -.12, 0), (W + .1, .14, D + .1)); frame(k, (0, 0, 0), W, 1.1, D, 0xf2e7cc, n=8, skirt=.02); [window(k, (x, .4, s * (D / 2 + .02)), 0 if s > 0 else PI, .3, .42, True, 0x8f3f2c, s > 0) for x in [-W / 2 + W * (i + .5) / 8 for i in range(8)] for s in (1, -1)]; [window(k, (s * (W / 2 + .02), .4, z), s * PI / 2, .3, .42) for z in (-1.2, 0, 1.2) for s in (1, -1)]; deck(k, (0, 1.09, 0), W - .2, D - .2)
    elif n == 2:
        with k.at((0, 2.6, 0)):
            for s in (1, -1):
                with k.at((s * (W / 2 - .03), 0, 0), PI / 2): k.gablewall(0xf2e7cc, (0, 0, 0), D, 1.9, .08); k.box(DARK, (0, 0, 0), (.09, 1.75, .12), b=0); [k.beam(DARK, (q * 1.2, 0, 0), (0, 1.2, 0), .08, .12, 0) for q in (1, -1)]
            roof(k, 'brick', (0, 0, 0), W, D, 1.9, .28, sag=.03)
            for x in (-1.5, 1.5): 
                with k.at((x, .62, 1.25)): k.box(0xf2e7cc, (0, 0, 0), (.5, .45, .8), b=0); window(k, (0, .08, .41), 0, .24, .26)
                with k.at((x, 1.07, 1.25), PI / 2): roof(k, 'brick', (0, 0, 0), .8, .5, .3, .08)
    else:
        with k.at((0, 4.1, 0)): k.box(0xf2e7cc, (0, -.35, 0), (.95, 1.5, .95), b=0); [k.box(DARK, (sx * .46, -.3, sz * .46), (.12, 1.45, .12), b=0) for sx in (1, -1) for sz in (1, -1)]; [k.cyl(0xf7f2e2, (math.sin(a) * .5, .62, math.cos(a) * .5), .3, .04, 16, 1, (PI / 2, a, 0)) for a in (0,)]; k.cyl(DARK, (0, .62, .475), .35, .04, 16, 1, (PI / 2, 0, 0)); k.box(DARK, (0, .62, .55), (.03, .24, .02), b=0); k.box(DARK, (.07, .62, .55), (.16, .03, .02), b=0); k.box(DARK, (0, 1.12, 0), (1.15, .1, 1.15)); [k.box(WOOD, (sx * .4, 1.2, sz * .4), (.09, .5, .09), b=0) for sx in (1, -1) for sz in (1, -1)]; k.cyl(0xd9b04a, (0, 1.28, 0), .24, .3, 10, .5); hip(k, (0, 1.7, 0), 1.2, 1.2, 1.1, 0x5f8f86, 0x7fae9f, 6); k.rod(0xd9b04a, (0, 2.75, 0), (0, 3.2, 0), .02, 5); k.ball(0xd9b04a, (0, 2.95, 0), .08, 1)
        [banner(k, (x, 1.35, 2.15), .01, c, .01) if False else k.box(c, (x, .55, 2.06), (.34, .75, .03), b=0) for x, c in ((-1.7, 0xb5382e), (1.7, 0x3f6f9a))]; [torch(k, (s * 2.35, 0, 2.5), .9) for s in (1, -1)]; cart(k, (-2.2, 0, 2.75), .2, 'hay'); [barrel(k, (1.5 + i * .3, 0, 2.6), 1.1) for i in range(3)]
def pave2(k, w, d):
    n, m = int(w / .42), int(d / .42); [k.box(mix(0xa8a093, 0x8a8378, k.R()), (-w / 2 + w * (i + .5) / n, .13, -d / 2 + d * (j + .5) / m), (w / n * .95, .03, d / m * .95), b=0) for i in range(n) for j in range(m)]
def monl(k, n):                                                         # Kathedrale, Front +z
    k.ao = 1.6; W, D = 2.1, 5.0; c = 0xc4b8a2
    if n == 0:
        k.box(STONE, (0, 0, 0), (4.8, .14, 6.0)); k.box(STONE2, (0, .14, 0), (4.5, .1, 5.7)); masonry(k, (0, .24, -.1), W, 2.1, D, c, 50); [masonry(k, (s * 1.45, .24, -.1), .8, 1.1, D - .6, c, 22) for s in (1, -1)]; masonry(k, (0, .24, -1.0), 4.2, 2.0, 1.4, c, 26)
        for s in (1, -1):
            for z in (-2.0, .15, .95, 1.75): gothic(k, (s * 1.86, .5, z), .24, .62, s * PI / 2); gothic(k, (s * 1.06, 1.5, z), .24, .6, s * PI / 2); k.beam(c, (s * 2.05, .24, z - .4), (s * 1.1, 1.95, z - .4), .14, .16)
            gothic(k, (s * 2.11, .75, -1.0), .42, 1.1, s * PI / 2); deck(k, (s * 1.45, 1.33, -.1), .66, D - .75)
        deck(k, (0, 2.33, -.1), W - .2, D - .2); deck(k, (0, 2.23, -1.0), 4.0, 1.2)
    elif n == 1:
        for s in (1, -1):
            x = s * 1.35; masonry(k, (x, .24, 2.35), 1.0, 3.4, 1.0, c, 34); gothic(k, (x, 1.0, 2.86), .3, .8); gothic(k, (x, 2.3, 2.86), .3, .9); gothic(k, (x + s * .51, 2.3, 2.35), .3, .9, s * PI / 2); k.box(tint(c, 1.08), (x, 1.95, 2.35), (1.1, .12, 1.1)); k.box(tint(c, 1.08), (x, 3.6, 2.35), (1.15, .14, 1.15)); [k.box(c, (x + sx * .5, .24, 2.35 + sz * .5), (.2, 3.2, .2)) for sx in (1, -1) for sz in (1, -1)]
        masonry(k, (0, .24, 2.45), 1.75, 2.5, .5, c, 14); door(k, (0, .24, 2.72), 0, .7, 1.1, 'arch', 0x7a4a2c); k.box(tint(c, 1.08), (0, 1.5, 2.62), (1.7, .12, .3))
    elif n == 2:
        with k.at((0, 2.34, -.1), PI / 2): roof(k, 'slate', (0, 0, 0), D - .1, W, 1.35, .16)
        with k.at((0, 2.24, -1.0)): roof(k, 'slate', (0, 0, 0), 4.2, 1.4, 1.1, .14); [k.gablewall(c, (0, 0, 0), .01, .01, .01) if False else None for _ in (0,)]
        for s in (1, -1):
            with k.at((s * 2.06, 2.24, -1.0), PI / 2): k.gablewall(c, (0, 0, 0), 1.4, 1.1, .1)
            with k.at((0, 2.34, -.1 + s * (D / 2 - .05))): k.gablewall(c, (0, 0, 0), W, 1.35, .1)
            with k.at((s * 1.45, 1.34, -.1), s * PI / 2): shed(k, 'slate', (0, 0, 0), D - .7, .75, .5, .1)
        masonry(k, (0, 3.2, -1.0), .7, .7, .7, c, 8); hip(k, (0, 3.9, -1.0), .85, .85, 1.5, 0x5f8f86, 0x7fae9f, 6); k.rod(0xd9b04a, (0, 5.3, -1.0), (0, 5.75, -1.0), .02, 5); k.box(0xd9b04a, (0, 5.58, -1.0), (.2, .03, .03), b=0)
    else:
        for s in (1, -1):
            x = s * 1.35; [k.box(c, (x + sx * .42, 3.74, 2.35 + sz * .42), (.18, .8, .18)) for sx in (1, -1) for sz in (1, -1)]; k.cyl(0xc98a3a, (x, 3.8, 2.35), .22, .3, 10, .5); k.box(tint(c, 1.08), (x, 4.5, 2.35), (1.15, .12, 1.15)); [k.cone(c, (x + sx * .48, 4.6, 2.35 + sz * .48), .1, .5, 5) for sx in (1, -1) for sz in (1, -1)]; hip(k, (x, 4.6, 2.35), .95, .95, 1.9, SLATE, tint(SLATE, 1.25), 8); k.rod(0xd9b04a, (x, 6.4, 2.35), (x, 6.95, 2.35), .022, 5); k.box(0xd9b04a, (x, 6.75, 2.35), (.24, .035, .035), b=0)
        with k.at((0, 2.18, 2.74)): k.cyl(STONE2, (0, 0, -.04), .46, .08, 18, 1, (PI / 2, 0, 0)); k.cyl(GLOW, (0, 0, .02), .38, .04, 18, 1, (PI / 2, 0, 0), m='g'); [k.ball([0xff8a5a, 0x7ab0ff, 0xb58aff][i % 3], (math.cos(a) * .25, math.sin(a) * .25, .05), .07, 0, 0, (0, 0, 0), m='g') for i, a in enumerate([j / 9 * TAU for j in range(9)])]; [k.beam(STONE2, (0, 0, .07), (math.cos(a) * .4, math.sin(a) * .4, .07), .03, .03, 0) for a in [j / 9 * TAU + .35 for j in range(9)]]
        [bed(k, (s * 1.4, 0, 3.2), 1.0, .3, 0, 12) for s in (1, -1)]; [tree(k, (s * 2.6, 0, 1.2), .95, 'cypress') for s in (1, -1)]; [torch(k, (s * .65, 0, 3.15), .8) for s in (1, -1)]
def wallx(k, a, b, h=1.25, c=0xa8a093, w=.4):
    L = math.dist(a, b); ry = math.atan2(-(b[1] - a[1]), b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), ry): masonry(k, (0, 0, 0), L, h, w, c, int(L * 12), False); n = max(2, round(L / .34)); [k.box(mix(c, STONE2, k.R()), (-L / 2 + L * (i + .5) / n, h, w / 2 - .06), (.2, .2, .12)) for i in range(n)]; k.box(tint(c, 1.06), (0, h - .02, -.04), (L, .05, w - .08), b=0)
def monw(k, n):                                                         # Burg
    k.ao = 1.6; R = 2.45; c = 0xa8a093
    if n == 0:
        k.box(0x9c917c, (0, 0, 0), (5.9, .05, 5.9), b=0); wallx(k, (-R, -R), (R, -R)); wallx(k, (-R, R), (-R, -R)); wallx(k, (R, -R), (R, R)); wallx(k, (-R, R), (-.75, R)); wallx(k, (.75, R), (R, R)); [masonry(k, (s * .72, 0, R), .5, 1.75, .7, c, 10) for s in (1, -1)]; masonry(k, (0, 1.15, R), 1.0, .6, .6, c, 8, False); k.box(0x1c1512, (0, 0, R - .05), (.95, 1.15, .4), b=0); [k.box(WOOD, (x, .05, R + .24), (.05, 1.08, .05), b=0) for x in (-.36, -.18, 0, .18, .36)]; [k.box(WOOD, (0, y, R + .24), (.9, .05, .05), b=0) for y in (.3, .65, .95)]; k.box(WOOD2, (0, .02, R + .75), (.95, .06, .9)); [k.box(mix(c, STONE2, k.R()), (x, 1.75, R + .2), (.18, .18, .12)) for x in (-.85, -.55, -.25, .05, .35, .65)]
    elif n == 1:
        for sx in (1, -1):
            for sz in (1, -1):
                with k.at((sx * R, 0, sz * R)): k.cyl(STONE3, (0, 0, 0), .78, .3, 12, .94); k.cyl(c, (0, .28, 0), .68, 1.85, 12, .95); [k.box(mix(c, k.pick([STONE2, STONE3]), k.R(0, .6)), (math.sin(a) * .67, k.R(.35, 1.9), math.cos(a) * .67), (k.R(.14, .26), .11, .06), (0, a, 0), b=.015) for a in [k.R(0, TAU) for _ in range(22)]]; k.cyl(tint(c, 1.08), (0, 2.1, 0), .8, .14, 12); [k.box(mix(c, STONE2, k.R()), (math.sin(a) * .72, 2.24, math.cos(a) * .72), (.22, .24, .12), (0, a, 0)) for a in [i / 8 * TAU for i in range(8)]]; [k.box(0x1c1512, (math.sin(a) * .67, 1.1, math.cos(a) * .67), (.07, .3, .04), (0, a, 0), b=0) for a in (0, PI / 2, -PI / 2, PI)]
    elif n == 2:
        masonry(k, (0, .04, -.75), 2.5, 2.9, 1.9, 0xb7ab98, 60); k.box(tint(c, 1.1), (0, 2.94, -.75), (2.7, .14, 2.1)); [k.box(mix(c, STONE2, k.R()), (x, 3.08, z), (.24, .26, .14)) for x in (-1.1, -.55, 0, .55, 1.1) for z in (.22, -1.72)]; [k.box(mix(c, STONE2, k.R()), (s * 1.27, 3.08, z), (.14, .26, .24)) for z in (-1.3, -.75, -.2) for s in (1, -1)]; door(k, (0, .04, .22), 0, .6, .95, 'arch'); [window(k, (x, y, .21), 0, .26, .42, True, None) for x in (-.75, .75) for y in (.9, 1.8)]; window(k, (0, 1.75, .21), 0, .34, .52); fach(k, (-1.75, 0, .55), .85, 1.1, .75, .5, 'slate', 0xf2e7cc, PI / 2, 0, 1, True, False); barrel(k, (1.4, 0, 1.2)); cart(k, (1.4, 0, .6), .2, 'stone'); well(k, (.9, 0, 1.55))
    else:
        for sx in (1, -1):
            for sz in (1, -1): conic(k, 0x3f5f8a, 0x5577a5, (sx * R, 2.3, sz * R), .86, 1.3, 14, 5, .05, fine=1.3); banner(k, (sx * R, 3.5, sz * R), .75, 0xb5382e, .34, l=.24)
        masonry(k, (.55, 3.0, -1.1), .95, 1.5, .95, 0xb7ab98, 14); hip(k, (.55, 4.5, -1.1), 1.2, 1.2, 1.5, 0x3f5f8a, 0x5577a5, 7); banner(k, (.55, 5.9, -1.1), .9, 0xd9b04a, .42, l=.3, c2=0xb5382e); window(k, (.55, 3.7, -.61), 0, .26, .4); [k.box(0xb5382e, (x, 1.5, .24), (.3, .95, .03), b=0) or k.box(0xd9b04a, (x, 2.0, .26), (.16, .16, .015), (0, 0, PI / 4), b=0) for x in (-.38, .38)]; [torch(k, (s * .72, 1.75, R + .1), .5) for s in (1, -1)]; [torch(k, (s * .7, 0, R + 1.1), .8) for s in (1, -1)]
ALL = {f'plaza_{a}': globals()[f'plaza_{a}'] for a in range(3)} | {f'bridge_{a}': globals()[f'bridge_{a}'] for a in range(3)} | {f'foot_{a}': (lambda k, a=a: foot(k, a)) for a in range(3)} | {f'boat_{a}': (lambda k, a=a: boat(k, a)) for a in range(3)}
ALL |= {f'link_{a}_{n}': (lambda k, a=a, n=n: link(k, a, n)) for a in range(3) for n in range(5)} | {f'ruin_{a}_{s}': (lambda k, a=a, q=q: ruin(k, a, *q)) for a in range(3) for s, q in (('22', (2.8, 2.8)), ('32', (4.3, 2.8)), ('33', (4.3, 4.3)))}
ALL |= {'scaffold': scaffold, 'foe_ship': foe_ship, 'mon0_0': mon0_0, 'mon1_0': mon1_0, 'mon1_1': mon1_1} | {f'mon2{w}_{n}': (lambda k, f=f, n=n: f(k, n)) for w, f in (('trade', mont), ('lore', monl), ('war', monw)) for n in range(4)}
