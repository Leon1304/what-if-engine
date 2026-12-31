# Schiffe von Volk 34 Gallier, Gruppe m34, aus dem Baukasten schiffe.py: hochseetüchtige Eichenschiffe der Veneter, flacher Kiel, fußdicke Planken mit Eisennägeln, sehr hoher Bug und Heck, Segel aus gegerbtem Leder.
# u_war_v34 mit bronzenem Eberkopf, Langschilden an der Reling und Heckstand · u_cog_v34 Handelsschiff mit Amphoren und Zinnbarren · u_troop_v34 Truppenschiff mit Schilden, Speeren und Carnyx.
# Besatzung des Kriegsschiffs (js/ships.js HULL): Bugstand .41 bei z 1,35, Heckstand .42 bei z −1,4.
from schiffe import *
from schiffe_polen import riemen22
import gallier as P
import volk_gallier as VG
EI, EI2, EI3, LED, LED2 = 0x8a5c34, 0x6a4326, 0x4a2f1c, 0xb98550, 0x9a6a3c
def ebersteven(k, h, s=1.):
    """Geschnitzter Eberkopf mit Bronzebeschlag auf dem Vordersteven, blickt nach vorn"""
    y, z = bug(h)[1], bug(h)[2]
    with k.at((0, y + .06 * s, z - .02), 0, s):
        k.rod(EI2, (0, -.22, -.06), (0, .04, 0), .08, 6, .95); k.blob(P.BRZ, (0, .08, .02), (.1, .115, .15), 0, 0); k.rod(P.BRZ, (0, .07, .1), (0, .03, .3), .075, 6, .72); k.cyl(tint(P.BRZ, .7), (0, .03, .3), .056, .02, 6, 1, (1.72, 0, 0))
        [k.cone(0xf4ecd8, (q * .062, .0, .22), .02, .13, 4, (.25, 0, -q * .5)) for q in (1, -1)]; [k.box(0x2a1d16, (q * .08, .12, .1), (.02, .03, .03), b=0) for q in (1, -1)]; [two(k, [(q * .05, .15, -.01), (q * .13, .26, -.05), (q * .08, .14, -.09)], [(0, 1, 2)], P.BRZ2) for q in (1, -1)]
        two(k, [(0, .15, .1), (0, .27, .05), (0, .2, .01), (0, .3, -.06), (0, .19, -.1), (0, .24, -.17), (0, .04, -.16)], [(0, 1, 2), (0, 2, 4, 6), (2, 3, 4), (4, 5, 6)], T, 't')
def heckspirale(k, h, s=1.):
    """Eingerollter Achtersteven"""
    y, z = bug(h, -1)[1], bug(h, -1)[2]; k.tube(EI2, [(0, y - .12, z + .03)] + [(0, y + .16 * s + math.cos(a) * r * s, z + .1 * s - math.sin(a) * r * s) for a, r in ((2.2, .19), (1.4, .18), (.6, .165), (-.3, .14), (-1.3, .11), (-2.4, .075))], .042 * s, 5); k.ball(P.BRZ, (0, y + .16 * s, z + .1 * s), .05 * s, 0)
def naegel(k, h, L, U, Y=(.12,)): [k.box(0x3c4046, tuple(h.q(u, y, .012, s)), (.03, .035, .035), b=0) for s in (1, -1) for u in U for y in Y]
def rippen(k, h, L, D, U): [k.rod(EI3, (s * (h.x(u, -.05) + .012), -.12, u * L / 2), (s * (h.x(u, D) + .016), D + .03, u * L / 2), .02, 4) for s in (1, -1) for u in U]
def langschilde(k, h, Z, y=.44, s=.92, C=(T, P.OCK)):
    for q in (1, -1):
        for i, z in enumerate(Z): VG.lschild(k, (q * (h.x(z / h.L, y - .02) + .045), y, z), q * PI / 2 - .05 * z * q, C[i % len(C)], s, P.BRZ, 0xf4ecd8 if C[i % len(C)] is T else EI3)
def radsegel(k, f, r=.3, c=0xf4ecd8, mx=3., my=2., sx=.27, sy=.31):
    """Speichenrad auf der Segelfläche, beidseitig; Punkte folgen der Wölbung"""
    def q(a, R, e): i, j = mx + math.sin(a) * R / sx, my - math.cos(a) * R / sy; i0, j0 = min(5, int(i)), min(3, int(j)); u, v = i - i0, j - j0; A = [f(i0, j0), f(i0 + 1, j0), f(i0, j0 + 1), f(i0 + 1, j0 + 1)]; w = ((1 - u) * (1 - v), u * (1 - v), (1 - u) * v, u * v); return tuple(sum(w[n] * A[n][m] for n in range(4)) + (e if m == 2 else 0) for m in range(3))
    for e in (.022, -.022):
        o = (lambda F: F) if e > 0 else (lambda F: tuple(reversed(F))); n = 12; V = [q(i / n * TAU, r, e) for i in range(n)] + [q(i / n * TAU, r * .76, e) for i in range(n)]; k.add(V, [o((i, n + i, n + (i + 1) % n, (i + 1) % n)) for i in range(n)], c, jit=0)
        for i in range(6): a = i / 6 * TAU; b = .16; k.add([q(a - 1.2, r * .07, e), q(a + 1.2, r * .07, e), q(a + b, r * .42, e), q(a - b, r * .42, e), q(a + b / 2, r * .8, e), q(a - b / 2, r * .8, e)], [o((0, 1, 2, 3)), o((3, 2, 4, 5))], c, jit=0)
def ledersegel(H, w1, w2, y1, y2, B, rad=.3, korb=False):
    def m(k):
        f = rah(k, 0, H, w1, w2, y1, y2, B, LED, False, .055, True, None, EI2); s = (y1 - y2) / 1.3
        [ropeline(k, [f(0, j), f(3, j), f(6, j)], .009) for j in (1, 3)]; radsegel(k, f, rad, sx=w1 / 6, sy=(y1 - y2) / 4)
        if korb: lat(k, [(.08, 0), (.14, .03), (.15, .15)], EI, 8, (0, H - .3, 0), cap=EI2)
        k.ball(P.BRZ, (0, H + .03, 0), .05, 0)
    return m
def zinn(k, p, n=4): [k.box(0xb8c0c8, (p[0] + (i % 2) * .1 - .05, p[1] + (i // 2) * .055 + .03, p[2]), (.085, .05, .2), b=0) for i in range(n)]
def u_war_v34(k):
    L = 4.15; h = rumpf(k, L, .66, .44, .62, .5, -.27, (.4, .3), streif_(EI, EI2, zwei(P.OCK)), rail=EI3, ends=(EI3, EI3), e=2.7, full=.74, pb=3); decks(k, h, (0xb98d5a, 0x98704a)); stem(k, h, 1, EI3, .06, .08); stem(k, h, -1, EI3, .06, .06); U = (-.66, -.4, -.14, .12, .38, .62)
    rippen(k, h, L, .44, U); naegel(k, h, L, (-.53, -.27, -.01, .25, .5)); ebersteven(k, h); heckspirale(k, h); auge(k, h, .8, .36, .08)
    langschilde(k, h, (-.95, -.6, -.25, .1, .45, .8), .5, .8); ruder(k, -1.62, .52, EI2)
    [k.rod(EI2, (s * .3, .42, z), (s * .3, .78, z), .022, 4) for s in (1, -1) for z in (-1.05, -1.65)]; P.karo(k, (.0, .8, -1.72), .5, .26, PI); k.rod(EI2, (-.32, .8, -1.7), (.32, .8, -1.7), .02, 4)
    P.amphore(k, (.34, .25, -.45), .55) ; cask(k, (-.34, .25, -.42), .55); riemen22(k, h, L, .3, 6, -.9, .34, .62, -.34); mast_(k, ledersegel(2.55, 1.66, 1.5, 2.2, .86, .34, .33, True), .25, .1)
def frachter(truppe):
    def g(k):
        L, W, D = (5.5, .96, .5) if truppe else (3.96, .74, .32); h = rumpf(k, L, W, D + .2, .72, .55, -.26, (.5, .36), lambda j, i: ((T, 't') if i % 2 else (P.OCK, 'v')) if j == 0 else (mix(EI, EI2, (j * .45 + i * .13) % 1), 'v'), deck=D, n=14, e=2.8, rail=EI3, ends=(EI3, EI3), full=.8, pb=3); stem(k, h, 1, EI3, .06, .08); stem(k, h, -1, EI3, .06, .06)
        rippen(k, h, L, D + .16, (-.66, -.4, -.14, .12, .38, .6)); naegel(k, h, L, (-.53, -.27, -.01, .25, .5)); heckspirale(k, h, 1.2 if truppe else 1.); y, z = bug(h)[1], bug(h)[2]
        if truppe: ebersteven(k, h, 1.2)
        else: k.rod(EI2, (0, y - .1, z), (0, y + .2, z + .03), .05, 6); P.radz(k, (0, y + .34, z + .03), .15, 0, P.BRZ)
        zb = -L * .33; d = .46 if truppe else .34; b_ = h.x((zb - d) / L * 2, D + .1) * .94; H = D + .62; [k.rod(EI2, (s * b_, D, zb + e * d), (s * b_, H, zb + e * d), .03, 5) for s in (1, -1) for e in (1, -1)]                    # Strohdach am Heck
        P.reet(k, (0, H, zb), b_ * 2, d * 2, .42, over=.1, eo=.1, ry=0, rows=3, n=4, band=P.ZWEI, horn=False)
        if truppe:
            [k.box(0xb98d5a, (0, D + .1, z), (W * 1.3, .04, .16), b=0) for z in (-.55, -.05, .45, .95)]; langschilde(k, h, (-.75, -.35, .05, .45, .85, 1.25), D + .2, .95); [(k.rod(EI2, (.72, D, -.2 + i * .1), (.82, D + 1.3, -.24 + i * .1), .013, 4), k.cone(0xdfe6ec, (.82, D + 1.3, -.24 + i * .1), .025, .13, 4)) for i in range(4)]; cask(k, (.15, D, 1.85), .7); P.amphore(k, (-.16, D, 1.9), .62)
        else:
            [P.amphore(k, (x, D, z), .6) for x, z in ((-.2, 1.28), (.0, 1.36), (.2, 1.26), (-.1, 1.12), (.12, 1.1))]; zinn(k, (.56, D, .0)); zinn(k, (-.56, D, -.3), 6); cask(k, (-.56, D, .2), .66); cask(k, (.56, D, -.4), .62); [k.blob(c, (x, D + .1, z), (.13, .11, .15), 0, .07) for x, z, c in ((.55, .42, 0xd2b98a), (-.55, .5, 0xc4a878))]
        ruder(k, -L / 2 + .42, .56 if truppe else .46, EI2); riemen22(k, h, L, D + .08, 4 if truppe else 3, .0 if truppe else -.1, .52, .62, -D * .75); q = 1.28 if truppe else 1.; k.box(EI3, (0, D, .1), (.22, .1, .22), b=0); mast_(k, ledersegel(2.3 * q, 1.5 * q, 1.4 * q, 2. * q, .92 * q, .3, .28 * q), D, .1)
    return g
ALL = {'u_war_v34': lift(u_war_v34), 'u_cog_v34': lift(frachter(False)), 'u_troop_v34': lift(frachter(True))}
