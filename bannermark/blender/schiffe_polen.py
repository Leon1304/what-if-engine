# Schiffe des Volkes 22 Polen-Litauen (js/ships.js), Maße und Teile wie in schiffe.py: Kriegsschiff u_war_v22 = Galeone der kleinen Kronflotte aus Danzig, Lastkahn u_cog_v22 und Truppenschiff u_troop_v22 = Szkuta,
# der flache Weichselkahn mit Bretterhütte am Heck, großem Rahsegel und langem Steuerruder. Besatzung der Galeone (js/ships.js HULL): Bugdeck .55 bei z 1,46, Heckkastell .82 bei z −1,5.
from schiffe import *
EICH, EICH2, KIEF, KIEF2, SCHIND = 0x8a5a34, 0x6a4326, 0xb58a54, 0x96703f, 0x7a5e42
def stueckpforten(k, h, Z, y=.3):
    """Offene Stückpforten: rote Klappe, dunkle Öffnung, Bronzerohr"""
    for s in (1, -1):
        for z in Z:
            x = s * h.x(z / h.L * 2, y); k.box(0x1a1412, (x + s * .012, y - .06, z), (.03, .13, .15), b=0); k.box(T, (x + s * .075, y + .085, z), (.14, .018, .17), (0, 0, s * .35), b=0, m='t'); k.rod(BRONZE, (x - s * .05, y, z), (x + s * .15, y + .01, z), .036, 6, .85); k.rod(tint(BRONZE, 1.15), (x + s * .13, y + .009, z), (x + s * .165, y + .011, z), .04, 6)
def riemen22(k, h, L, y, n, z0, d, l, lo):
    """wie sea.oars: alle Riemen einer Seite als ein Teil mit einem Drehpunkt, aber jeder beginnt an der Bordwand, die zum Bug hin schmaler wird"""
    Z = [z0 + i * d for i in range(n)]; X = [h.x(z / L * 2, y) for z in Z]; x0, zm = sum(X) / n, sum(Z) / n
    for s in (1, -1):
        with k.part('oarL' if s > 0 else 'oarR', (s * x0, y, zm)):
            for z, x in zip(Z, X):
                A, B = Vector((s * (x - x0 - .22), .06, z - zm)), Vector((s * (x - x0 + l), lo, z - zm)); r = (B - A).normalized(); e = Vector((-r.y, r.x, 0)) * .2 + Vector((0, 0, .98)); q0, q1 = B - r * .02, B + r * .17
                k.rod(PINE, A, B, .016, 4); two(k, [q0 - e * .0275, q0 + e * .0275, q1 + e * .055, q1 - e * .055], [(0, 1, 2, 3)], tint(PINE, 1.18))
def laterne22(k, p): x, y, z = p; k.rod(IRON, (x, y - .16, z + .08), (x, y, z), .014, 4); k.cyl(GOLD, (x, y, z), .05, .02, 6); k.cyl(0xffd27a, (x, y + .02, z), .045, .09, 6, 1.2, m='g'); k.cone(GOLD, (x, y + .11, z), .062, .07, 6)
def u_war_v22(k):                                                       # Galeone: hochbordig, Kastelle an Bug und Heck, Spiegel mit Fenstern und Adler, Stückpforten, drei Segel
    h = rumpf(k, 4.0, .56, .5, .14, .24, -.36, (.3, .1), streif_(EICH, EICH2, lambda i: (T, 't') if i % 2 else (CREAM, 'v')), rail=GOLD, ends=(0x5a3a22, EICH2), e=3.2, full=.46); decks(k, h); stem(k, h, 1, 0x5a3a22, .05, .06); k.box(0x4a3222, (0, -.32, -1.92), (.05, .8, .2), b=0)
    k.box(EICH2, (0, .4, 1.4), (.62, .15, .5), b=0); k.box(CUT, (0, .53, 1.4), (.66, .025, .54), b=0); [k.box(T, (q * .33, .55, 1.4), (.03, .13, .54), b=0, m='t') for q in (1, -1)]; [k.box(GOLD, (q * .33, .68, 1.4), (.045, .02, .56), b=0) for q in (1, -1)]
    k.box(EICH, (0, .36, -1.47), (.9, .44, .78), b=.02); k.box(CUT, (0, .795, -1.47), (.96, .025, .84), b=0); [k.box(c, (0, y, -1.47), (.93, .03, .81), b=0, m=mt(c)) for y, c in ((.46, GOLD), (.74, GOLD))]
    [k.box(T, (q * .47, .82, -1.47), (.03, .15, .84), b=0, m='t') for q in (1, -1)]; k.box(T, (0, .82, -1.875), (.94, .22, .03), b=0, m='t'); [k.box(GOLD, (q * .47, .97, -1.47), (.05, .022, .86), b=0) for q in (1, -1)]; k.box(GOLD, (0, 1.04, -1.875), (.98, .024, .05), b=0); [k.cyl(GOLD, (q * .47, .82, z), .026, .2, 5) for q in (1, -1) for z in (-1.06, -1.87)]
    for s in (1, -1): [(k.box(GOLD, (s * .455, .52, z), (.02, .17, .15), b=0), k.box(0xffd98a, (s * .462, .54, z), (.02, .13, .11), b=0, m='g')) for z in (-1.25, -1.5, -1.75)]
    [(k.box(GOLD, (x, .52, -1.865), (.17, .19, .02), b=0), k.box(0xffd98a, (x, .54, -1.875), (.13, .15, .02), b=0, m='g'), k.box(GOLD, (x, .54, -1.886), (.014, .15, .01), b=0)) for x in (-.29, 0, .29)]
    [k.add([(q * x, .93 + y, -1.895) for x, y in P], [tuple(range(len(P))), tuple(reversed(range(len(P))))], CREAM) for q in (1, -1) for P in ([(0, -.09), (.03, -.02), (.05, .0), (.12, -.03), (.15, .07), (.05, .05), (.0, .08)],)]; laterne22(k, (0, 1.2, -1.93))
    stueckpforten(k, h, (-.72, -.28, .16, .6)); k.rod(EICH2, (0, .52, 1.6), (0, .98, 2.46), .034, 6, .6); k.ball(GOLD, bug(h, 1, .03, .05), .06, 0); two(k, [(-.24, .84, 2.2), (.24, .84, 2.2), (.21, .56, 2.3), (-.21, .56, 2.3)], [(0, 1, 2, 3)], CREAM); k.rod(WOOD2, (-.27, .85, 2.2), (.27, .85, 2.2), .016, 4)
    [k.rod(CUT, (q * .42, .26, z), (q * .42, .42, z), .012, 4) for q in (1, -1) for z in (-.9, -.6)]; cask(k, (.28, .25, .82), .6); [k.ball(IRON, (-.26 + i * .07, .29, .86), .034, 0) for i in range(3)]; k.cyl(ROPE, (-.2, .25, -.75), .09, .05, 8); riemen22(k, h, 4.0, .2, 5, -.72, .36, .55, -.3)
    def m(k):
        f = rah(k, 0, 2.45, 1.4, 1.28, 1.52, .55, .32, None, False, .042, True, GOLD); sheet_(k, .86, 1.1, 2.18, 1.66, .05, .2, 4, 3, CREAM, 'v', arch=.06); yard_(k, .86, 2.2, .05); lat(k, [(.07, 0), (.12, .03), (.13, .13)], EICH2, 8, (0, 1.54, 0), cap=EICH)
        rah(k, .98, 1.95, .98, .92, 1.42, .72, .24, None, False, .042, True, GOLD); lateiner(k, -1.12, 1.75, 1.35, .2, .8, (CREAM, CREAM), 'v', .8, T, .034, seg=4)
        A = [(0, -.16), (.05, -.05), (.17, -.04), (.2, .12), (.06, .08), (.03, .15), (-.03, .15), (-.06, .08), (-.2, .12), (-.17, -.04), (-.05, -.05)]; P = lambda x, y: (lambda q: (q[0], q[1], q[2] + .03))(f(2.5 + x * 1.25 / 1.34 * 5, 2 - y * 1.25 / .97 * 4))
        k.add([P(0, .02)] + [P(*q) for q in A], [(0, i + 1, (i + 1) % 11 + 1) for i in range(11)], CREAM)
    mast_(k, m, .31, .05)
def szkuta22(truppe):
    """Flacher Weichselkahn; truppe = breiter, mit Bänken und Schilden, sonst Kornsäcke unter Planen"""
    def g(k):
        L, W, D = (5.5, 1.0, .5) if truppe else (3.96, .74, .32)
        h = rumpf(k, L, W, D + .2, .26, .2, -.26, (.62, .4), lambda j, i: ((T, 't') if i % 2 == 0 else (CREAM, 'v')) if j == 0 else (mix(KIEF, KIEF2, (j * .45 + i * .13) % 1), 'v'), deck=D, n=14, e=2.7, rail=EICH2, ends=(KIEF2, KIEF2), full=.78, pb=3)
        [k.rod(EICH2, (s * (h.x(u, -.05) + .015), -.12, u * L / 2), (s * (h.x(u, D + .16) + .02), D + .16, u * L / 2), .02, 4) for s in (1, -1) for u in (-.6, -.35, -.1, .15, .4, .62)]
        w, d, H, zb = (.98, .6, .5, -2.1) if truppe else (.8, .6, .46, -1.44)                                 # Bretterhütte am Heck mit Schindeldach
        with k.at((0, D, zb)):
            k.box(KIEF, (0, 0, 0), (w, H, d), b=0); [k.box(EICH2, (q * (w / 2), 0, z), (.05, H, .05), b=0) for q in (1, -1) for z in (-d / 2, d / 2)]; [k.box(tint(KIEF, .85), (0, y, 0), (w + .012, .014, d + .012), b=0) for y in (.13, .27, .4)]
            for q in (1, -1):
                for i in range(3): a, b = i / 3, (i + 1) / 3 + .06; P = lambda t, z: (q * (w / 2 + .12) * (1 - t), H - .05 + .36 * t + .03 * (1 - i % 2 * .3), z); c = (SCHIND, tint(SCHIND, 1.14), tint(SCHIND, .9))[i]; two(k, [P(a, d / 2 + .1), P(a, -d / 2 - .1), P(min(b, 1), -d / 2 - .1), P(min(b, 1), d / 2 + .1)], [(0, 1, 2, 3)], c)
            [two(k, [(-w / 2, H, z), (w / 2, H, z), (0, H + .33, z)], [(0, 1, 2)], KIEF2) for z in (d / 2, -d / 2)]; k.rod(EICH2, (0, H + .34, -d / 2 - .13), (0, H + .34, d / 2 + .13), .026, 4)
            k.box(DARK, (0, 0, d / 2 + .006), (.2, .38, .015), b=0); [(k.box(T, (q * w * .33, .15, d / 2 + .012), (.09, .2, .018), b=0, m='t')) for q in (1, -1)]; [(k.box(0xffd98a, (q * (w / 2 + .008), .17, 0), (.015, .16, .16), b=0, m='g'), k.box(T, (q * (w / 2 + .014), .15, .14), (.015, .2, .08), b=0, m='t'), k.box(T, (q * (w / 2 + .014), .15, -.14), (.015, .2, .08), b=0, m='t')) for q in (1, -1)]
            k.box(0x9c4a34, (-w * .28, H + .1, -d * .2), (.12, .3, .12), b=0)
        k.rod(PINE, (0, D + .62, -L / 2 + .3), (0, -.12, -L / 2 - .62), .026, 5); k.box(PINE, (0, -.26, -L / 2 - .58), (.035, .34, .3), (-.5, 0, 0), b=0); k.rod(EICH2, (0, D, -L / 2 + .16), (0, D + .5, -L / 2 + .16), .03, 5)      # Steuerruder
        if truppe:
            [k.box(CUT, (0, D + .1, z), (W * 1.3, .04, .16), b=0) for z in (-.65, -.15, .35, .85)]; schilde(k, h, [-.45 + i * .45 for i in range(5)], .16, (T, CREAM), GOLD, 1, D + .14); [k.rod(WOOD2, (.8, D, -.3 + i * .09), (.87, D + .95, -.34 + i * .09), .012, 4) for i in range(3)]; cask(k, (.13, D, 1.95), .7); cask(k, (-.15, D, 2.03), .6)
        else:
            for i, (x, y, z) in enumerate(((.58, .1, -.62), (.6, .1, -.28), (-.58, .1, -.6), (-.6, .1, -.24), (-.2, .1, 1.34), (.02, .1, 1.42), (.2, .1, 1.3), (0, .26, 1.32))): k.blob((0xd2b98a, 0xc4a878, 0xdcc698)[i % 3], (x, D + y, z), (.13, .11, .15), 0, .07)      # Kornsäcke an Bordwand und Bug, die Mitte bleibt für Mannschaft frei (js/pose.js)
            two(k, [(-.36, D + .08, 1.2), (.36, D + .08, 1.2), (.2, D + .4, 1.36), (-.2, D + .4, 1.36)], [(0, 1, 2, 3)], T, 't'); cask(k, (.58, D, .3), .7); cask(k, (-.6, D, .24), .65); crate(k, (.58, D, .62), .2, .18)
        riemen22(k, h, L, D + .1, 4 if truppe else 3, .15 if truppe else -.1, .52, .62, -D * .75)
        q = 1.24 if truppe else 1.; k.box(EICH2, (0, D, .1), (.22, .1, .22), b=0); mast_(k, lambda k: rah(k, 0, 2.05 * q, 1.4 * q, 1.32 * q, 1.75 * q, .78 * q, .32, CREAM, True, .045, True, None, WOOD, GOLD), D, .1)
        with k.at(bug(h, 1, -.02, -.05)): k.rod(EICH2, (0, -.1, 0), (0, .3, .03), .034, 5); k.ball(T, (0, .33, .03), .055, 0, m='t')
    return g
ALL = {'u_war_v22': lift(u_war_v22), 'u_cog_v22': lift(szkuta22(False)), 'u_troop_v22': lift(szkuta22(True))}
