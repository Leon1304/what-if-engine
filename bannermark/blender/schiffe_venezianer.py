# Schiffe von Volk 40 Venezianer (Gruppe m40) aus dem Baukasten schiffe.py: Galeasse (u_war_v40), das größte Kriegsschiff des Spiels: runde Geschützbastion am Bug mit sieben Rohren, Stückpforten über den langen Riemen, Heckkastell mit Loggia,
# Zeltdach und drei Laternen, drei Lateinersegel mit dem Markuslöwen · Trabakel (u_cog_v40), Frachter der Adria mit bemalten Luggersegeln und Augen am Bug · Rundschiff der Muda (u_troop_v40), hochbordig mit zwei Kastellen.
# Besatzung der Galeasse (js/voelker_w1.js HULL_W1): Bastion .7 bei z 1.4, Hauptdeck .5, Heckkastell .8 bei z −1.5; Rumpf 1,25-mal so breit wie üblich.
from schiffe import *
from schiffe_polen import riemen22, laterne22
from schlank import kiste, schlauch
from venezianer import LEIB, FLUEG, loewe, loewenbild, luggersegel, rundP, kielP, pfahl
from mathutils import Matrix, Vector
IS, IS2, ROT, ROT2, SAF, GO, H1, H2, KAR = 0xf4f0e6, 0xdcd6c8, 0xa8513f, 0x86402f, 0xeaa83a, 0xe6b23e, 0xa87448, 0x7a4e30, 0xa8283a
def kb(k, c, p, d, ohne=(0,), r=(0, 0, 0)): kiste(k, c, p, d, r, mt(c), None, ohne)
def rohr40(k, r, L, p, ry=0., ring=GO):
    """Leichtes Geschützrohr: Lauf, Mündungswulst, dunkle Seele"""
    with k.at(p, ry): schlauch(k, [BRONZE, ring, BRONZE], [(0, 0, 0), (0, 0, L * .62), (0, 0, L * .7), (0, 0, L)], [r, r * .9, r * .84, r * 1.12], 6); k.add([(math.sin(i / 6 * TAU) * r * 1.1, math.cos(i / 6 * TAU) * r * 1.1, L) for i in range(6)], [tuple(range(6))[::-1]], BRONZE, jit=0); k.add([(math.sin(i / 6 * TAU) * r * .6, math.cos(i / 6 * TAU) * r * .6, L + .004) for i in range(6)], [tuple(range(6))[::-1]], 0x17120f, jit=0)
def auge40(k, h, u, y, r):
    """Augen am Bug: weiße Scheibe, blaue Iris"""
    for s in (1, -1):
        for q, c, o in ((1., IS, .016), (.62, 0x2c4f94, .022), (.3, 0x17120f, .028)): fq(k, [h.q(u + math.sin(i / 8 * TAU) * r * q * 1.25 / h.L, y + math.cos(i / 8 * TAU) * r * q, o, s) for i in range(8)], (s, 0, 0), c, jit=0)
def loewe_auf(k, f, i, j, s, o=.04, c=GO):
    """Markuslöwe beidseitig auf der Segelfläche f(i, j), nach der Flächennormalen ausgerichtet"""
    g = lambda a, b: Vector(f(a, b)); P = g(i, j); u = g(i + .2, j) - g(i - .2, j); v = g(i, j - .2) - g(i, j + .2); N = u.cross(v).normalized(); Y = (Vector((0, 1, 0)) - N * N.y).normalized()
    for e in (1, -1): n = N * e; x = Y.cross(n); M = Matrix((x, Y, n)).transposed().to_4x4(); M.translation = P + n * o - Y * s * .45; k.st.append(k.st[-1] @ M); loewenbild(k, (0, 0, 0), s, 0, c, sx=1 if x.z > 0 else -1); k.st.pop()
def flagge40(k, p, w=.7, l=.44):
    """Löwenflagge, weht nach hinten (−z)"""
    x, y, z = p; F = lambda u: x + .05 * math.sin(u * 7); C = [0, w * .33, w * .66]
    for a, b in zip(C, C[1:]): two(k, [(F(a), y, z - a), (F(b), y, z - b), (F(b), y + l, z - b), (F(a), y + l, z - a)], [(0, 1, 2, 3)], T, 't')
    for i in range(3): c = T if i != 1 else GO; two(k, [(F(C[2]), y + l * i / 3, z - C[2]), (F(w), y + l * (i + .5) / 3, z - w * (1.1 if i == 1 else 1.)), (F(C[2]), y + l * (i + 1) / 3, z - C[2])], [(0, 1, 2)], c, mt(c))
    for e in (1, -1):
        with k.at((F(w * .33) + e * .035, y + l * .1, z - w * .34), e * PI / 2): loewenbild(k, (0, 0, 0), w * .5, sx=-e)
def segel40(k, z, H, L, B, tilt, y0, zeichen, streif=False):
    f = lateiner(k, z, H, L, B, tilt, (T, IS), 't', y0, IS if streif else None, .05); [loewe_auf(k, f, i, j, s) for i, j, s in zeichen]; return f
def bastion40(k, z, r, y0, y1):
    """Runde Geschützbastion: Holzbohlen mit weißen und farbigen Ringen, sieben Bronzerohre im Fächer, Brustwehr mit Schießscharten"""
    n = 16; P = lambda i, q, y: (math.sin(i / n * TAU) * q, y, z + math.cos(i / n * TAU) * q); R = [(r * .8, y0), (r * .98, y0 + .14), (r, y0 + .16), (r, y1 - .06), (r * 1.05, y1 - .05), (r * 1.05, y1)]
    for (a, ya), (b, yb), c in zip(R, R[1:], (H2, GO, ROT, GO, GO)): k.add([P(i, a, ya) for i in range(n)] + [P(i, b, yb) for i in range(n)], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], c, jit=.04)
    k.add([P(i, r * 1.05, y1) for i in range(n)], [tuple(range(n))], CUT, jit=.03)
    for i in range(n):                                                  # Brustwehr vorn und seitlich, hinten offen zum Hauptdeck
        a = (i + .5) / n * TAU
        if math.cos(a) < -.45: continue
        c = T if i % 2 == 0 else IS; h = .17 if i % 2 == 0 else .1; q = [P(i, r * 1.04, y1), P(i + 1, r * 1.04, y1), P(i + 1, r * .95, y1), P(i, r * .95, y1)]; up = [(x, y + h, zz) for x, y, zz in q]; k.add(q + up, [(0, 1, 5, 4), (2, 3, 7, 6), (1, 2, 6, 5), (3, 0, 4, 7), (4, 5, 6, 7)], c, mt(c), jit=.02)
    for a in (-1.5, -1.0, -.5, 0, .5, 1.0, 1.5):
        with k.at((0, 0, z), a): kb(k, 0x1a1412, (0, (y0 + y1) / 2 - .035, r - .01), (.17, .16, .03)); rohr40(k, .062 if a else .09, .33 if a else .55, (0, (y0 + y1) / 2 + .045, r - .05))
def u_war_v40(k):                                                       # Galeasse
    L = 4.9; h = rumpf(k, L, .625, .7, .06, .16, -.4, (.1, .22), lambda j, i: ((T, 't') if i % 2 == 0 else (IS, 'v')) if j == 0 else (mix(ROT, ROT2, (j * .45 + i * .09) % 1), 'v'), deck=.5, n=14, e=3.2, strips=4, rail=GO, ends=(H2, H2), full=.42, pb=4); stem(k, h, 1, H2, .06, .02); kb(k, H2, (0, -.38, -2.36), (.06, .95, .22))
    bastion40(k, 1.52, .52, .32, .7); y, z = bug(h)[1:]
    k.rod(H2, (0, y - .3, z - .5), (0, y - .12, z + .5), .11, 6, .4); k.cone(GO, (0, y - .125, z + .48), .045, .2, 5, (PI / 2 - .15, 0, 0)); kb(k, T, (0, y - .13, z + .04), (.2, .035, .34), ()); loewe(k, (0, y - .1, z + .12), 0, .5, GO)
    for s in (1, -1):                                                   # Ausleger, Riemenreihe, Stückpforten
        kb(k, GO, (s * .72, .24, -.28), (.07, .06, 2.65), ()); [k.beam(H2, (s * .56, .16, zz), (s * .72, .24, zz), .045, .045, 0) for zz in (-1.5, -.95, -.4, .15, .7, .98)]
        with k.part('oarL' if s > 0 else 'oarR', (s * .72, .31, -.2)):
            for i in range(10): zz = -1.28 + i * .262; A, B_ = Vector((-s * .14, .035, zz)), Vector((s * .95, -.4, zz)); k.rod(IS, A, B_, .017, 3); d = (B_ - A).normalized(); two(k, [B_ + Vector((0, 0, -.03)), B_ + Vector((0, 0, .03)), B_ + d * .2 + Vector((0, 0, .055)), B_ + d * .2 - Vector((0, 0, .055))], [(0, 1, 2, 3)], T, 't')
        for zz in (-.92, -.5, -.08, .34, .76): x = h.x(zz / (L / 2), .54); kb(k, 0x1a1412, (s * (x + .012), .47, zz), (.03, .15, .16)); rohr40(k, .052, .3, (s * (x - .02), .545, zz), s * PI / 2); kb(k, KAR, (s * (x + .08), .66, zz), (.13, .018, .18), (), (0, 0, s * .3))
    W, za, zb = .98, -2.28, -1.12; zm, D = (za + zb) / 2, zb - za       # Heckkastell mit Loggia
    kb(k, H1, (0, .48, zm), (W, .3, D)); kb(k, CUT, (0, .775, zm), (W + .08, .025, D + .06), ()); [kb(k, c, (0, yy, zm), (W + .03, .035, D + .03), ()) for yy, c in ((.52, GO), (.72, GO))]
    for r, w, o in ((PI / 2, D, W / 2), (-PI / 2, D, W / 2), (PI, W, D / 2)):
        with k.at((0, 0, zm), r):
            n = 6 if w == D else 5
            for i in range(n): x = -w / 2 + w * (i + .5) / n; q = w / n * .62; P = kielP(q, .17); k.add([(x + a, .545 + b, o + .008) for a, b in reversed(P)], [tuple(range(len(P)))], 0xffd98a, 'g', jit=0)
    [kb(k, T, (s * (W / 2 + .01), .8, zm), (.035, .15, D)) for s in (1, -1)]; kb(k, T, (0, .8, za), (W, .2, .035)); [kb(k, GO, (s * (W / 2 + .01), .95, zm), (.055, .025, D + .03), ()) for s in (1, -1)]; kb(k, GO, (0, 1.0, za), (W + .06, .028, .055), ())
    with k.at((0, .82, za - .02), PI): loewenbild(k, (0, 0, 0), .3)
    with k.at((0, .8, za + .36)):                                       # Zeltdach, vorn bleibt Platz für den Steuermann
        n = 6; b = lambda i, r=.42, o=.0: (-math.cos(i / n * PI) * r, .5 + math.sin(i / n * PI) * .22 + o); [k.rod(GO, (x, 0, zz), (x, .52, zz), .02, 5) for x in (.4, -.4) for zz in (-.3, .22)]
        for j in range(3): z0, z1 = -.36 + j * .22, -.14 + j * .22; c = T if j % 2 == 0 else IS; two(k, [(*b(i), zz) for zz in (z0, z1) for i in range(n + 1)], [(i, i + 1, i + n + 2, i + n + 1) for i in range(n)], c, mt(c))
        [k.tube(GO, [(*b(i, .43, .005), zz) for i in range(n + 1)], .02, 4) for zz in (-.36, .3)]
    [laterne22(k, (x, yy, za - .1)) for x, yy in ((-.36, 1.22), (0, 1.36), (.36, 1.22))]; ruder(k, -2.0, .66)
    [kb(k, H2, (s * .3, .5, zz), (.14, .09, .2)) for s in (1, -1) for zz in (-.75, .55)]; [k.ball(IRON, (-.28 + i * .075, .54, .28 + .07 * (i % 2)), .036, 0) for i in range(4)]; cask(k, (-.34, .5, -.35), .55); cask(k, (-.36, .5, -.12), .5)
    def m(k):
        segel40(k, .28, 2.85, 2.75, .36, .7, 1.0, ((3.0, 1.35, .62),)); segel40(k, .98, 2.2, 1.65, .24, .72, 1.12, ((3.2, 1.4, .34),)); segel40(k, -.95, 2.15, 1.6, .24, .72, 1.18, ((3.2, 1.4, .34),))
        lat(k, [(.06, 0), (.13, .05)], H2, 9, (0, 2.42, .28), cap=False), lat(k, [(.13, .05), (.145, .17)], T, 9, (0, 2.42, .28), cap=CUT, m='t'); k.rod(GO, (0, 2.8, .28), (0, 3.3, .28), .018, 4); flagge40(k, (0, 2.88, .27), .8, .4); [pennon(k, (0, H, zz), .5, .15, 'swallow') for H, zz in ((2.16, .98), (2.1, -.95))]
    mast_(k, m, .5, .05)
def u_cog_v40(k):                                                       # Trabakel
    L, D = 3.96, .32; h = rumpf(k, L, .72, .54, .24, .16, -.28, (.22, .16), lambda j, i: (T, 't') if j == 0 else ((IS, 'v') if j == 1 else (mix(H1, H2, (j * .45 + i * .13) % 1), 'v')), deck=D, n=14, e=2.7, rail=SAF, ends=(H2, H1), full=.62, pb=3); stem(k, h, 1, H2, .075, .2); y, z = bug(h)[1:]; k.ball(KAR, (0, y + .24, z + .02), .1, 1); lat(k, [(.08, 0), (.05, .06), (0, .1)], GO, 6, (0, y + .3, z + .02)); auge40(k, h, .82, .56, .085); [kb(k, SAF, (s * (h.x(.55, .5) + .02), .47, .55 * L / 2), (.02, .05, .3)) for s in (1, -1)]
    kb(k, H1, (0, D, -1.42), (.82, .4, .62)); kb(k, IS, (0, D + .4, -1.42), (.9, .035, .7), ()); [kb(k, T, (s * .415, D + .1, -1.42), (.012, .2, .2)) for s in (1, -1)]; kb(k, DARK, (0, D, -1.105), (.2, .34, .015)); [kb(k, 0xffd98a, (s * .27, D + .14, -1.105), (.13, .13, .012)) for s in (1, -1)]
    [k.rod(H2, (x, D + .4, zz), (x, D + .82, zz), .018, 4) for x in (-.4, .4) for zz in (-1.12, -1.72)]
    for i in range(5): c = T if i % 2 == 0 else IS; a = -.45 + i * .18; two(k, [(a, D + .82, -1.05), (a + .18, D + .82, -1.05), (a + .18, D + .9, -1.42), (a, D + .9, -1.42)], [(0, 1, 2, 3)], c, mt(c)); two(k, [(a, D + .82, -1.79), (a + .18, D + .82, -1.79), (a + .18, D + .9, -1.42), (a, D + .9, -1.42)], [(0, 1, 2, 3)], c, mt(c))
    k.rod(PINE, (0, D + .52, -L / 2 + .1), (0, D + .3, -L / 2 - .12), .024, 5); kb(k, H2, (0, -.3, -L / 2 - .13), (.05, .95, .22))
    for x, zz, c in ((.48, -.5, IS), (.46, -.18, SAF), (-.5, -.52, SAF), (-.48, -.2, IS), (.5, .14, IS)): kb(k, c, (x, D, zz), (.22, .18, .24)); kb(k, T if c == IS else KAR, (x, D - .002, zz), (.06, .19, .25))
    cask(k, (-.52, D, .22), .7); cask(k, (-.5, D, .5), .6); crate(k, (.5, D, .46), .2, .18); [k.ball(GLOW if i == 9 else SAF, (.48 + .05 * (i % 2), D + .21, .42 + .04 * i), .035, 0) for i in range(3)]
    riemen22(k, h, L, D + .1, 3, -.2, .5, .62, -D * .8); kb(k, H2, (0, D, .1), (.2, .1, .2))
    def m(k): [(k.rod(WOOD, (0, 0, zz), (0, H, zz), .045, 7, .6), k.ball(GO, (0, H + .02, zz), .05, 0), luggersegel(k, (.05, y0, zz + dz), w, hh, PI / 2, True, T, SAF)) for zz, dz, H, y0, w, hh in ((.02, -.12, 2.35, .62, 1.65, 1.5), (.86, -.1, 1.75, .78, .85, 1.0))]; flagge40(k, (0, 2.42, .0), .5, .26); k.rod(GO, (0, 2.35, .02), (0, 2.72, .02), .012, 4); [ropeline(k, [(0, 2.25, .02), (q * .6, .2, -.35)], .009) for q in (1, -1)]
    mast_(k, m, D, .1)
def kastell40(k, z, w, d, y0, y1, vorn):
    """Kastell des Rundschiffs: Bogenfries, Brüstung in Spielerfarbe, weiße Blattzinnen"""
    kb(k, H1, (0, y0, z), (w, y1 - y0, d)); [kb(k, GO, (0, y, z), (w + .03, .03, d + .03), ()) for y in (y0 + .02, y1 - .03)]; kb(k, CUT, (0, y1 - .002, z), (w + .06, .02, d + .06), ())
    for r, q, o in ((PI / 2, d, w / 2), (-PI / 2, d, w / 2), (0 if vorn else PI, w, d / 2)):
        with k.at((0, 0, z), r):
            n = max(2, round(q / .2)); hh = (y1 - y0) * .62
            for i in range(n): x = -q / 2 + q * (i + .5) / n; P = rundP(q / n * .66, hh, 4); k.add([(x + a, y0 + .07 + b, o + .008) for a, b in reversed(P)], [tuple(range(len(P)))], 0x2a1c18 if (i + vorn) % 2 else 0xffd98a, 'v' if (i + vorn) % 2 else 'g', jit=0)
            kb(k, T, (0, y1 + .015, o - .01), (q, .14, .03)); m = max(3, round(q / .16)); [k.add([(x - .05, y1 + .15, o - .01), (x + .05, y1 + .15, o - .01), (x + .035, y1 + .21, o - .01), (x, y1 + .3, o - .01), (x - .035, y1 + .21, o - .01)], [(0, 1, 2, 3, 4), (4, 3, 2, 1, 0)], IS, jit=.02) for x in [-q / 2 + q * (i + .5) / m for i in range(m)]]
def u_troop_v40(k):                                                     # Rundschiff der Muda
    L, D = 5.5, .5; h = rumpf(k, L, .98, .74, .34, .34, -.32, (.3, .26), lambda j, i: ((T, 't') if i % 2 == 0 or i > 11 else (IS, 'v')) if j == 0 else ((KAR, 'v') if j == 1 else (mix(H1, H2, (j * .45 + i * .13) % 1), 'v')), deck=D, n=14, e=2.5, rail=GO, ends=(H2, H2), full=.6, pb=3); stem(k, h, 1, H2, .08, .16); stem(k, h, -1, H2, .08, .12)
    kastell40(k, 2.02, .82, .56, .86, 1.12, True); [k.rod(H2, (s * .34, D, 1.8), (s * .34, .88, 1.8), .035, 5) for s in (1, -1)]; kastell40(k, -1.95, 1.2, 1.0, .72, 1.18, False)
    with k.at((0, 1.18, -2.05)):
        [k.rod(GO, (x, 0, zz), (x, .56, zz), .022, 5) for x in (-.5, .5) for zz in (-.3, .3)]
        for i in range(5): c = T if i % 2 == 0 else IS; a = -.6 + i * .24; [two(k, [(a, .56, e * .42), (a + .24, .56, e * .42), (a + .24, .74, 0), (a, .74, 0)], [(0, 1, 2, 3)], c, mt(c)) for e in (1, -1)]
    [laterne22(k, (x, 1.62, -2.6)) for x in (-.42, .42)]; auge40(k, h, .84, .8, .105); kb(k, H2, (0, -.35, -L / 2 - .1), (.07, 1.2, .26)); schilde(k, h, [-1.0 + i * .44 for i in range(6)], .17, (T, IS), GO, 0, D + .1)
    [kb(k, CUT, (0, D + .1, zz), (1.35, .04, .17), ()) for zz in (-1.0, -.6, .45, .8)]; [kb(k, H2, (s * .55, D, zz), (.06, .11, .12)) for s in (1, -1) for zz in (-1.0, -.6, .45, .8)]; [cask(k, (x, D, zz), s) for x, zz, s in ((.68, -.15, .7), (-.7, -.2, .65), (-.68, .1, .6))]; [kb(k, c, (x, D, zz), (.24, .2, .26)) for x, zz, c in ((.66, .18, IS),)]; [k.rod(WOOD2, (-.72, D, -.62 + i * .1), (-.8, D + 1.0, -.66 + i * .1), .012, 4) for i in range(4)]; [k.cone(0xd0d6dc, (-.8, D + .98, -.66 + i * .1), .025, .1, 4) for i in range(4)]
    riemen22(k, h, L, D + .1, 5, -.9, .46, .7, -.42); kb(k, H2, (0, D, .1), (.26, .12, .26))
    def m(k):
        segel40(k, .1, 3.0, 2.9, .42, .68, .95, ((3.0, 1.35, .68),)); segel40(k, -1.0, 2.35, 1.6, .26, .72, 1.45, ((3.2, 1.4, .34),))
        lat(k, [(.07, 0), (.17, .07)], H2, 9, (0, 2.5, .1), cap=False); lat(k, [(.17, .07), (.185, .22)], T, 9, (0, 2.5, .1), cap=CUT, m='t'); k.rod(GO, (0, 2.95, .1), (0, 3.45, .1), .018, 4); flagge40(k, (0, 3.02, .09), .85, .42); pennon(k, (0, 2.32, -1.0), .5, .15, 'swallow')
    mast_(k, m, D, .1)
ALL = {'u_war_v40': lift(u_war_v40), 'u_cog_v40': lift(u_cog_v40), 'u_troop_v40': lift(u_troop_v40)}
