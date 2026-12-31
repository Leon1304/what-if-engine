# Schiffe von Volk 33 Deutscher Orden, Gruppe m33, aus dem Baukasten schiffe.py: Ordenskogge (u_war_v33), hochbordiger geklinkerter Rumpf mit geraden schrägen Steven, hohem Vorder- und Achterkastell, Mastkorb,
# Kreuzschilden an den Kastellen und Steinbüchse am Bug, dazu die Kogge der Hansestädte als Lastkahn (u_cog_v33) und der Truppenholk (u_troop_v33).
# Besatzung der Kogge (js/ships.js HULL): Vorderkastell .76 bei z 1,42, Mitteldeck .25, Achterkastell .88 bei z −1,45.
from schiffe import *
from schiffe_polen import riemen22
from orden import schild33
H1, H2, H3, D1, D2, WEI, SCHW, EIS = 0x7c5a3c, 0x5f4430, 0x4a3526, 0xb08a5c, 0x8f6e48, 0xf5f1e6, 0x231f20, 0x747d86
def balken33(k, f, nx=5, j=1):
    """Weißer Querbalken auf Reihe j des Segels, beidseitig; Eckenfolge wie in sea.sheet_, damit die Felder gleich geteilt sind"""
    for e in (.022, -.022):
        q = lambda i, j: (lambda p: (p[0], p[1], p[2] + e))(f(i, j)); [k.add([q(i, j), q(i, j + 1), q(i + 1, j + 1), q(i + 1, j)], [(0, 1, 2, 3) if e > 0 else (3, 2, 1, 0)], WEI, jit=0) for i in range(nx)]
def kastell(k, hu, x0, x1, z0, z1, y, yu, h=.24, schild=True, bogen=True):
    """Kampfkastell auf Ständern: Bohlenboden, Brüstung mit Zinnen, Spitzbogenfries, Kreuzschilde"""
    n = 5; [k.box(D1 if i % 2 else D2, (x0 + (x1 - x0) * (i + .5) / n, y - .05, (z0 + z1) / 2), ((x1 - x0) / n * .97, .05, z1 - z0), b=0) for i in range(n)]; [k.rod(H3, (math.copysign(min(abs(x), max(.05, hu.x(z / hu.L * 2, yu + .1) - .05)), x), yu, z), (x, y - .04, z), .03, 5) for x in (x0 + .04, x1 - .04) for z in (z0 + .05, z1 - .05)]
    for a, b, r in (((x0, z1), (x1, z1), 0), ((x1, z0), (x0, z0), PI), ((x1, z1), (x1, z0), PI / 2), ((x0, z0), (x0, z1), -PI / 2)):
        L = math.dist(a, b); m = max(2, round(L / .2))
        with k.at(((a[0] + b[0]) / 2, y, (a[1] + b[1]) / 2), r):
            k.box(H1, (0, -.03, 0), (L, h * .62, .035), b=0); k.box(T, (0, h * .3, .012), (L + .01, h * .2, .03), b=0, m='t'); [k.box(H2, (-L / 2 + L * (i + .5) / m, h * .59, 0), (L / m * .56, h * .42, .04), b=0) for i in range(m)]
            if schild and r != PI: [schild33(k, (x, h * .28, .026), .2) for x in ((-L * .25, L * .25) if L > .55 else (0,))]
def steven(k, h, c=H3):
    """Gerader hoher Vordersteven und Steuerruder am Achtersteven"""
    x, y, z = bug(h); k.beam(c, (0, -.32, z - .52), (0, y + .2, z + .1), .075, .1, 0); z2 = bug(h, -1)[2]; k.box(c, (0, -.38, z2 + .02), (.055, .95, .4), b=0); [k.box(IRON, (0, q, z2 + .02), (.075, .04, .41), b=0) for q in (-.15, .2)]
def u_war_v33(k):
    L = 4.0; h = rumpf(k, L, .6, .5, .24, .3, -.36, (.42, .16), streif_(H1, H2, lambda i: (T, 't') if i % 3 else (WEI, 'v')), rail=H3, ends=(H2, H3), e=3., full=.5, pb=4, strips=4); steven(k, h)
    [k.rod(H3, (s * (h.x(u, -.1) + .014), -.14, u * L / 2), (s * (h.x(u, .44) + .018), .46, u * L / 2), .02, 4) for s in (1, -1) for u in (-.7, -.46, -.22, .02, .26, .5)]; [k.box(H3, (s * (h.x(u, .3) + .03), .27, u * L / 2), (.07, .07, .07), b=0) for s in (1, -1) for u in (-.34, .14)]
    kastell(k, h, -.32, .32, 1.12, 1.72, .76, .3); kastell(k, h, -.44, .44, -1.88, -1.08, .88, .3, .26)
    [k.box(H2, (0, .3 + i * .14, -1.1), (.78, .13, .035), b=0) for i in range(4)]; k.box(SCHW, (0, .27, -1.075), (.2, .36, .012), b=0); [k.rod(H3, (q * .06, .25, -.78), (q * .06, .88, -1.05), .014, 4) for q in (1, -1)]; [k.rod(H3, (-.06, .34 + i * .13, -.82 - i * .056), (.06, .34 + i * .13, -.82 - i * .056), .012, 4) for i in range(5)]
    with k.at((.13, .76, 1.5)): k.box(H3, (0, 0, 0), (.13, .08, .3), b=0); k.rod(IRON, (0, .12, -.14), (0, .17, .34), .05, 8, 1.1); [k.rod(GOLD, (0, .12 + (q + .14) * .1, q), (0, .125 + (q + .14) * .1, q + .03), .064, 8) for q in (-.1, .08, .3)]
    cask(k, (.32, .25, .62), .68); crate(k, (-.34, .25, .7), .18, .18); [k.ball(0x9da0a0, (.36 - i * .1, .3, .36), .045, 0) for i in range(2)]; x, y, z = 0, .88, -1.86; k.rod(IRON, (x, y + .2, z), (x, y + .5, z - .06), .018, 5); k.box(0xffd27a, (x, y + .5, z - .06), (.09, .12, .09), b=0, m='g'); k.cone(IRON, (x, y + .62, z - .06), .08, .09, 4, ph=PI / 4)
    riemen22(k, h, L, .3, 5, -.78, .36, .6, -.38)
    def m(k):
        f = rah(k, 0, 2.6, 1.66, 1.56, 2.02, .82, .38, None, False, .058, True, None); balken33(k, f); lat(k, [(.1, 0), (.17, .16), (.175, .22)], [H2, T], 8, (0, 2.12, 0)); k.cyl(DARK, (0, 2.13, 0), .11, .02, 8); [k.box(H2, (math.sin(a) * .165, 2.33, math.cos(a) * .165), (.07, .06, .03), (0, a, 0), b=0) for a in [i * PI / 3 for i in range(6)]]
    mast_(k, m, .25, .05)
def kogge(truppe):
    """Kogge der Hansestädte: bauchig, geklinkert, mit kleinem Achterkastell; Last = Heringsfässer, Kornsäcke und Bernsteintruhe, Truppe = Bänke, Setztartschen und Spieße"""
    def g(k):
        L, W, D = (5.5, 1.0, .5) if truppe else (3.96, .74, .32); h = rumpf(k, L, W, D + .22, .3, .26, -.3, (.5, .2), lambda j, i: ((T, 't') if i % 3 else (WEI, 'v')) if j == 0 else (mix(H1, 0x9a7650, (j * .45 + i * .13) % 1), 'v'), deck=D, n=14, e=3., rail=H3, ends=(H2, H2), full=.7, pb=3); steven(k, h)
        [k.rod(H3, (s * (h.x(u, -.05) + .015), -.12, u * L / 2), (s * (h.x(u, D + .18) + .02), D + .19, u * L / 2), .022, 4) for s in (1, -1) for u in (-.66, -.4, -.14, .12, .38, .6)]; za = -L / 2 + (.38 if truppe else .3); b = W * .5; kastell(k, h, -b, b, za - .1, za + (.62 if truppe else .48), D + (.62 if truppe else .5), D, .2, True)
        if truppe:
            [k.box(D1, (0, D + .1, z), (W * 1.3, .04, .16), b=0) for z in (-.65, -.15, .35, .85)]
            for s in (1, -1):
                for i in range(7):                                      # Setztartschen an der Reling
                    z = -1.05 + i * .4; x = h.x(z / L * 2, D + .2) + .04
                    with k.at((s * x, D + .26, z), s * PI / 2): k.box(T if i % 2 == 0 else H1, (0, -.17, 0), (.25, .36, .03), b=0, m='t' if i % 2 == 0 else 'v'); k.box(H3, (0, -.17, .016), (.04, .38, .02), b=0); i % 2 == 0 and k.box(WEI, (0, .0, .014), (.24, .055, .008), b=0)
            [(k.rod(D2, (.8, D, -.3 + i * .09), (.88, D + 1.25, -.34 + i * .09), .012, 4), k.cone(STEEL, (.88, D + 1.25, -.34 + i * .09), .02, .1, 4)) for i in range(4)]; cask(k, (.15, D, 1.95), .7); cask(k, (-.15, D, 2.03), .6)
        else:
            for x, z in ((-.16, 1.3), (.14, 1.36), (.56, -.3), (-.56, -.2), (-.56, .05)): cask(k, (x, D, z), .62); k.cyl(0xc9d2d4, (x, D + .235, z), .07, .012, 7)
            [k.blob(c, (x, D + .1, z), (.13, .11, .15), 0, .07) for x, z, c in ((.6, .1, 0xd2b98a), (-.6, .36, 0xc4a878), (.0, 1.1, 0xdcc698))]; k.box(H3, (.56, D, .5), (.22, .14, .28), b=0); [k.rock(0xf0a02c, (.56 + (i % 2 - .5) * .1, D + .15, .42 + (i // 2) * .08), .045, 6) for i in range(6)]
        riemen22(k, h, L, D + .08, 4 if truppe else 3, .15 if truppe else -.1, .52, .62, -D * .75); q = 1.28 if truppe else 1.; k.box(H3, (0, D, .1), (.22, .1, .22), b=0)
        def m(k):
            f = rah(k, 0, 2.15 * q, 1.5 * q, 1.42 * q, 1.82 * q, .82 * q, .34, None if truppe else WEI, False, .05, True, None)
            if truppe: balken33(k, f); lat(k, [(.09, 0), (.15, .14), (.155, .19)], [H2, T], 8, (0, 1.95 * q, 0)); k.cyl(DARK, (0, 1.96 * q, 0), .1, .02, 8)
        mast_(k, m, D, .1)
    return g
ALL = {'u_war_v33': lift(u_war_v33), 'u_cog_v33': lift(kogge(False)), 'u_troop_v33': lift(kogge(True))}
