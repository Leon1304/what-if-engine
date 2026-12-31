# Schiffe des Volkes 29 Engländer (js/ships.js), Maße und Teile wie in schiffe.py: Kriegsschiff u_war_v29 = Rennbau-Galeone: lang, niedrig, Schnabel statt hohem Vorderkastell, Rautenmuster am Rumpf, durchgehende
# Stückreihe, zwei Rahmasten und Besan; Lastkahn u_cog_v29 = bauchiger geklinkerter Kauffahrer; Truppenschiff u_troop_v29 = Königsbarke mit Setzschilden und Zeltdach.
# Besatzung der Galeone (js/ships.js HULL): Back .41 bei z 1,3, Hüttendeck .68 bei z −1,55.
from schiffe import *
from schiffe_polen import riemen22, laterne22
EIC, EIC2, EIC3, GRU29, WE = 0x7c5230, 0x5a3a24, 0x9c7044, 0x3f7a4c, 0xf5f0e4
def rosette(k, P, r, c=WE, m='v', kern=GOLD):
    """Rose auf Segel oder Bord; P(x, y) liefert den Punkt auf der Fläche"""
    n = 15; A = [(math.sin(i / n * TAU) * r * (1 if i % 3 else .7), math.cos(i / n * TAU) * r * (1 if i % 3 else .7)) for i in range(n)]; k.add([P(0, 0)] + [P(*q) for q in A], [(0, (i + 1) % n + 1, i + 1) for i in range(n)], c, m, jit=0); k.add([P(0, 0, .01)] + [P(math.sin(i / 5 * TAU) * r * .28, math.cos(i / 5 * TAU) * r * .28, .01) for i in range(5)], [(0, (i + 1) % 5 + 1, i + 1) for i in range(5)], kern, jit=0)
def rautenband(k, h, y0, y1, u0, u1, n, C=(WE, GRU29)):
    """Geometrische Bemalung: Rautenreihe auf dem Schanzkleid beider Seiten"""
    for s in (1, -1):
        q = lambda u, y: (s * (h.x(u, h.top(u) + y) + .026), h.top(u) + y, h.z(u, h.top(u) + y))
        for i in range(n):
            a, b = u0 + (u1 - u0) * i / n, u0 + (u1 - u0) * (i + 1) / n; m = (a + b) / 2; F = [(3, 2, 1, 0)] if s < 0 else [(0, 1, 2, 3)]; k.add([q(a, y0), q(b, y0), q(b, y1), q(a, y1)], [F[0][::-1]], C[1], jit=.02); k.add([(x + s * .006, y, z) for x, y, z in (q(a, (y0 + y1) / 2), q(m, y0), q(b, (y0 + y1) / 2), q(m, y1))], [F[0][::-1]], C[0], jit=0)
def pforten29(k, h, U, y=.2):
    """Durchgehende Stückreihe: Klappe, dunkle Öffnung, Bronzerohr, der Rundung des Rumpfs folgend (U = Lage −1 … 1)"""
    for s in (1, -1):
        for u in U: x, z = s * (h.x(u, y) + .02), h.z(u, y); k.box(0x1a1412, (x, y - .055, z), (.03, .11, .14), b=0); k.box(T, (x + s * .075, y + .07, z), (.12, .018, .15), (0, 0, s * .35), b=0, m='t'); k.rod(BRONZE, (x - s * .03, y, z), (x + s * .13, y + .01, z), .032, 6, .85); k.rod(tint(BRONZE, 1.15), (x + s * .115, y + .009, z), (x + s * .145, y + .011, z), .036, 6)
def wimpel29(k, p, l=.62, c=T):
    x, y, z = p; two(k, [(x, y, z), (x + .02, y + .1, z), (x + .05, y + .05, z - l * .5), (x + .04, y + .01, z - l * .5)], [(0, 1, 2, 3)], c, mt(c)); two(k, [(x + .05, y + .05, z - l * .5), (x + .04, y + .01, z - l * .5), (x - .02, y + .03, z - l)], [(0, 1, 2)], WE)
def u_war_v29(k):                                                       # Rennbau-Galeone
    h = rumpf(k, 4.3, .53, .44, .12, .3, -.36, (.42, .16), streif_(EIC, EIC2, lambda i: (T, 't')), rail=GOLD, ends=(EIC2, EIC2), e=2.8, full=.42); decks(k, h); k.box(EIC2, (0, -.32, -2.02), (.05, .8, .2), b=0); rautenband(k, h, -.17, -.035, -.8, .74, 15); pforten29(k, h, (-.62, -.4, -.18, .04, .26, .48), .2)
    stem(k, h, 1, EIC2, .05, .02); x, y, z = bug(h)                                                       # Schnabel (Galion) mit Gräting und vergoldetem Greifenkopf
    [k.beam(EIC, (s * .2, y - .1, z - .3), (s * .03, y + .04, z + .5), .04, .07, 0) for s in (1, -1)]; two(k, [(-.2, y - .05, z - .3), (.2, y - .05, z - .3), (.03, y + .06, z + .48), (-.03, y + .06, z + .48)], [(0, 1, 2, 3)], CUT); [k.beam(T, (s * .205, y - .02, z - .3), (s * .035, y + .1, z + .48), .02, .035, 0, m='t') for s in (1, -1)]; k.blob(GOLD, (0, y + .12, z + .53), (.045, .07, .07), 0, .05); k.cone(GOLD, (0, y + .11, z + .57), .03, .1, 4, (PI / 2, 0, 0))
    k.box(EIC, (0, .38, -1.62), (.76, .28, .82), b=0); k.box(CUT, (0, .655, -1.62), (.8, .025, .86), b=0); [(k.box(T, (q * .4, .68, -1.62), (.03, .13, .86), b=0, m='t'), k.box(GOLD, (q * .4, .81, -1.62), (.045, .02, .88), b=0)) for q in (1, -1)]; k.box(EIC, (0, .45, -2.055), (.8, .46, .04), b=0); k.box(GOLD, (0, .9, -2.055), (.86, .03, .07), b=0)
    with k.at((0, .74, -2.08), PI): rosette(k, lambda x, y, z=0: (x, y, z), .12, T, 't')
    [(k.box(GOLD, (x, .48, -2.075), (.16, .17, .02), b=0), k.box(0xffd98a, (x, .495, -2.085), (.125, .135, .02), b=0, m='g')) for x in (-.25, 0, .25)]; [(k.box(GOLD, (s * .385, .46, z), (.015, .15, .15), b=0), k.box(0xffd98a, (s * .392, .475, z), (.015, .115, .11), b=0, m='g')) for s in (1, -1) for z in (-1.4, -1.64, -1.88)]; laterne22(k, (0, 1.05, -2.13))
    [k.box(EIC2, (s * .3, .41, 1.36), (.03, .1, .5), b=0) for s in (1, -1)]; k.rod(EIC2, (0, .46, 1.6), (0, .86, 2.75), .034, 6, .6); two(k, [(-.24, .72, 2.42), (.24, .72, 2.42), (.21, .43, 2.5), (-.21, .43, 2.5)], [(0, 1, 2, 3)], WE); k.rod(WOOD2, (-.27, .73, 2.42), (.27, .73, 2.42), .016, 4); cask(k, (.26, .25, .82), .55); k.cyl(ROPE, (-.2, .25, -.62), .09, .05, 8); [k.ball(IRON, (-.26 + i * .07, .29, .8), .032, 0) for i in range(3)]; riemen22(k, h, 4.3, .2, 5, -.94, .43, .55, -.3)
    def m(k):
        f = rah(k, -.1, 2.6, 1.42, 1.3, 1.55, .58, .32, None, False, .042, True, GOLD); sheet_(k, .88, 1.12, 2.3, 1.7, -.05, .2, 4, 3, WE, 'v', arch=.06); yard_(k, .88, 2.32, -.05); lat(k, [(.07, 0), (.12, .03), (.13, .13)], EIC2, 8, (0, 1.58, -.1), cap=EIC); rosette(k, lambda x, y, z=0: (lambda q: (q[0], q[1], q[2] + .03 + z))(f(2.5 + x * 3.7, 2 - y * 4.1)), .33)
        rah(k, 1.1, 2.1, 1.02, .94, 1.36, .66, .24, None, False, .04, True, GOLD); sheet_(k, .62, .8, 1.92, 1.48, 1.14, .14, 3, 2, WE, 'v', arch=.05); yard_(k, .62, 1.94, 1.14); lateiner(k, -1.2, 1.7, 1.3, .2, .8, (WE, WE), 'v', .72, T, .034, seg=4); wimpel29(k, (0, 2.66, -.1), .8); wimpel29(k, (0, 2.16, 1.1), .6)
    mast_(k, m, .31, .05)
def u_cog_v29(k):                                                       # Kauffahrer: bauchig, geklinkert, niedrige Hütte aus Fachwerk, ein Rahsegel
    L, W, D = 3.96, .78, .32; h = rumpf(k, L, W, D + .2, .24, .3, -.3, (.34, .14), lambda j, i: ((T, 't') if i % 3 else (WE, 'v')) if j == 0 else (mix(EIC3, EIC, (j * .5 + i * .17) % 1), 'v'), deck=D, n=14, e=2.5, rail=EIC2, ends=(EIC2, EIC2), full=.74, pb=4); stem(k, h, 1, EIC2, .05, .08)
    with k.at((0, D, -1.4)):
        k.box(WE, (0, 0, 0), (.86, .42, .62), b=0); [k.box(EIC2, (q * .43, 0, z), (.05, .42, .05), b=0) for q in (1, -1) for z in (-.3, .3)]; [k.box(EIC2, (0, y, 0), (.89, .04, .65), b=0) for y in (.0, .4)]; [k.beam(EIC2, (q * .4, .03, .318), (q * .14, .4, .318), .035, .015, 0) for q in (1, -1)]; [k.beam(EIC2, (q * .437, .03, -.27), (q * .437, .4, .27), .015, .035, 0) for q in (1, -1)]; k.box(T, (0, 0, .315), (.2, .34, .02), b=0, m='t'); k.box(CUT, (0, .44, 0), (.92, .03, .7), b=0); [k.box(T, (q * .44, .47, 0), (.03, .12, .7), b=0, m='t') for q in (1, -1)]; k.box(T, (0, .47, -.33), (.9, .12, .03), b=0, m='t'); [k.box(0xffd98a, (x, .17, -.316), (.14, .15, .02), b=0, m='g') for x in (-.2, .2)]
    k.box(EIC2, (0, -.3, -L / 2 + .02), (.05, .9, .2), b=0); laterne22(k, (0, 1.0, -1.82)); k.rod(EIC2, (0, D + .1, 1.55), (0, D + .55, 2.45), .034, 5, .6)
    for i, (x, y, z) in enumerate(((.58, 0, -.7), (.6, 0, -.38), (-.58, 0, -.68), (-.6, 0, -.34), (-.16, 0, 1.38), (.14, 0, 1.4), (0, .2, 1.36))): k.box((WE, 0xe6dabd, WE)[i % 3], (x, D + y, z), (.24, .19, .26), (0, i * .3, 0), b=.02); k.box(T, (x, D + y + .185, z), (.05, .012, .262), (0, i * .3, 0), b=0, m='t')      # Wollballen am Rand, die Mitte bleibt für Mannschaft frei (js/pose.js)
    cask(k, (.6, D, .3), .7); cask(k, (-.62, D, .24), .65); crate(k, (.6, D, .62), .2, .18); riemen22(k, h, L, D + .1, 3, -.1, .52, .62, -D * .75)
    def m(k): f = rah(k, 0, 2.15, 1.42, 1.34, 1.78, .8, .32, None, False, .045, True, WE); lat(k, [(.07, 0), (.13, .03), (.14, .15)], EIC2, 8, (0, 1.84, 0), cap=EIC); rosette(k, lambda x, y, z=0: (lambda q: (q[0], q[1], q[2] + .03 + z))(f(2.5 + x * 3.7, 2 - y * 4.1)), .34); wimpel29(k, (0, 2.22, 0), .7, WE)
    k.box(EIC2, (0, D, .1), (.22, .1, .22), b=0); mast_(k, m, D, .1)
def u_troop_v29(k):                                                     # Königsbarke: langer Rumpf, Setzschilde in Weiß und Spielerfarbe, Zeltdach am Heck, Rahsegel
    L, W, D = 5.5, 1.0, .5; h = rumpf(k, L, W, D + .2, .22, .34, -.26, (.4, .16), lambda j, i: (T, 't') if j == 0 else (mix(EIC3, EIC, (j * .45 + i * .13) % 1), 'v'), deck=D, n=14, e=2.7, rail=GOLD, ends=(EIC2, EIC2), full=.74, pb=3); stem(k, h, 1, EIC2, .055, .14); k.ball(GOLD, bug(h, 1, .16, .02), .075, 0)
    with k.at((0, D, -1.95)):
        w, d, H = .96, .95, .62; k.box(EIC, (0, 0, 0), (w, .14, d), b=0); k.box(CUT, (0, .14, 0), (w + .03, .02, d + .03), b=0); [k.rod(GOLD, (q * w / 2, .14, z), (q * w / 2, H, z), .02, 5) for q in (1, -1) for z in (-d / 2, 0, d / 2)]; n = 5
        for i in range(n):
            z0, z1 = -d / 2 - .06 + (d + .12) * i / n, -d / 2 - .06 + (d + .12) * (i + 1) / n; c = T if i % 2 == 0 else WE; [two(k, [(q * (w / 2 + .07), H - .02, z0), (q * (w / 2 + .07), H - .02, z1), (0, H + .3, z1), (0, H + .3, z0)], [(0, 1, 2, 3)], c, mt(c)) for q in (1, -1)]; [two(k, [(q * (w / 2 + .07), H - .02, z0), (q * (w / 2 + .07), H - .02, z1), (q * (w / 2 + .07), H - .12, (z0 + z1) / 2)], [(0, 1, 2)], WE if i % 2 == 0 else T, 'v' if i % 2 == 0 else 't') for q in (1, -1)]
        [two(k, [(-w / 2 - .07, H - .02, z), (w / 2 + .07, H - .02, z), (0, H + .3, z)], [(0, 1, 2)], WE) for z in (d / 2 + .055, -d / 2 - .055)]
        for e, z in ((0, d / 2 + .07), (PI, -d / 2 - .07)):
            with k.at((0, H + .1, z), e): rosette(k, lambda x, y, z=0: (x, y, z), .1, T, 't')
    schilde(k, h, [-.95 + i * .42 for i in range(8)], .16, (T, WE), GOLD, 1, D + .14); [k.box(CUT, (0, D + .1, z), (W * 1.3, .04, .16), b=0) for z in (-.65, -.15, .35, .85)]; [k.rod(WOOD2, (.8, D, -.3 + i * .09), (.87, D + .95, -.34 + i * .09), .012, 4) for i in range(3)]; cask(k, (.13, D, 1.95), .7); cask(k, (-.15, D, 2.03), .6); k.box(EIC2, (0, -.28, -L / 2 + .02), (.05, .95, .22), b=0); laterne22(k, (0, D + .72, -2.72)); k.rod(EIC2, (0, D + .15, 2.2), (0, D + .55, 3.1), .036, 5, .6); riemen22(k, h, L, D + .1, 4, .15, .52, .62, -D * .75)
    def m(k): f = rah(k, 0, 2.55, 1.74, 1.64, 2.18, .97, .34, None, False, .05, True, WE); rosette(k, lambda x, y, z=0: (lambda q: (q[0], q[1], q[2] + .03 + z))(f(2.5 + x * 3.0, 2 - y * 3.3)), .42); wimpel29(k, (0, 2.62, 0), .85, WE)
    k.box(EIC2, (0, D, .1), (.24, .1, .24), b=0); mast_(k, m, D, .1)
ALL = {'u_war_v29': lift(u_war_v29), 'u_cog_v29': lift(u_cog_v29), 'u_troop_v29': lift(u_troop_v29)}
