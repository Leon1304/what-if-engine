# Schiffe von Volk 38 Makedonen (Gruppe m38) aus dem Baukasten schiffe.py: Triere mit drei versetzten Riemenreihen, Riemenkasten, dreizackigem Rammsporn, aufgemalten Augen, gefächertem Heckschweif
# und goldenem Stern im Segel (u_war_v38); dazu der runde Frachter Holkas mit Schwanenhals am Heck und Ziegeldach über der Achterhütte (u_cog_v38, u_troop_v38).
from schiffe import *
BL, BL2, GE, WE, PU, KR, KIE, KIE2 = 0x2c5cab, 0x1f3f80, 0xf0bb3a, 0xf6efe0, 0x6b2f78, 0xb5523f, 0xa8713f, 0x83552f
def sternbild(k, p, r, ry=0, c=GE, n=16):
    """Sechzehnstrahliger Stern, Blick +z"""
    with k.at(p, ry):
        V = [(0, 0, .02)]
        for i in range(2 * n): a = i * PI / n; q = (r if i % 4 == 0 else r * .74) if i % 2 == 0 else r * .3; V.append((math.sin(a) * q, math.cos(a) * q, 0))
        k.add(V, [(0, 1 + (i + 1) % (2 * n), 1 + i) for i in range(2 * n)], c, jit=.02)
def segelstern(k, f, w, y1, y2, r, nx, n=16):
    """Stern auf beiden Seiten des Rahsegels, folgt der Wölbung (f = Segelfläche aus rah)"""
    ym = (y1 + y2) / 2
    for e in (1, -1):
        g = lambda x, y: f(nx / 2 + x / w * nx, (y1 - ym - y) / (y1 - y2) * 4); P = [g(0, 0)] + [g(math.sin(a) * q, math.cos(a) * q) for i in range(2 * n) for a, q in ((i * PI / n, (r if i % 4 == 0 else r * .74) if i % 2 == 0 else r * .3),)]
        k.add([(p[0], p[1], p[2] + e * .045) for p in P], [t if e > 0 else t[::-1] for i in range(n) for t in ((0, 2 + 2 * i, 2 + (2 * i - 2) % (2 * n)), (1 + 2 * i, 2 + (2 * i - 2) % (2 * n), 2 + 2 * i))], GE, jit=.02)
def auge38(k, h, u, y, r=.1):
    """Aufgemaltes Auge mit Braue, etwas vor den Planken"""
    for s in (1, -1):
        O = lambda a, b, o: h.q(u + a, y + b, o, s); fq(k, [O(-r * .62, 0, .034), O(0, r * .62, .034), O(r * .72, 0, .034), O(0, -r * .62, .034)], (s, 0, 0), WE, jit=0); fq(k, [O(-r * .22, 0, .042), O(0, r * .36, .042), O(r * .24, 0, .042), O(0, -r * .36, .042)], (s, 0, 0), OBSI, jit=0)
def u_war_v38(k):
    h = rumpf(k, 4.2, .52, .46, .2, .34, -.33, (.1, .3), streif_(KIE, KIE2, lambda i: (T, 't')), rail=GE); decks(k, h, (0xe0c08a, 0xb98a56)); stem(k, h, 1, KIE2, .05, .3, curl=.18); k.ball(GE, bug(h, 1, .33, .18), .075, 0); auge38(k, h, .84, .27, .1)
    sporn(k, 2.02, BRONZE, .56, drei=True)
    # Heckschweif: fünf gefächerte Hölzer, goldener Schild davor
    for a, m, c in ((-.5, .84, GE), (-.24, .95, T), (0, 1.03, GE), (.24, .95, T), (.5, .84, GE)): pipe(k, c, [(0, .7, -2.12), (a * .14, 1.02, -2.32), (a * .42, 1.34 * m, -2.2), (a * .56, 1.46 * m, -1.9)], [.05, .042, .032, .01], 5, 't' if c is T else None)
    rund_(k, (0, .82, -2.02), .15, 0, BL, GE, 0); ruder(k, -1.75, .5)
    # Riemenkasten längs der Bordwand, darin die Dollen der obersten Reihe
    Z = [-1.35 + i * .3 for i in range(10)]
    for s in (1, -1):
        P = [Vector((s * (h.x(z / 2.1, .4) + .05), .37, z)) for z in Z]
        for a, b in zip(P, P[1:]): k.beam(BL, a, b, .07, .1, 0); k.beam(GE, a + Vector((0, .062, 0)), b + Vector((0, .062, 0)), .085, .02, 0)
        with k.part('oarL' if s > 0 else 'oarR', (s * .52, .22, 0)):
            for r, (y, l, lo) in enumerate(((.13, .74, -.3), (.0, .56, -.3), (-.12, .38, -.25))):
                for i in range(9):
                    z = -1.18 + i * .29 + r * .095; A, B_ = Vector((-s * .05, y, z)), Vector((s * l, lo, z)); k.rod(PINE, A, B_, .012, 3); d = (B_ - A).normalized(); two(k, [B_ + Vector((0, 0, -.028)), B_ + Vector((0, 0, .028)), B_ + d * .15 + Vector((0, 0, .042)), B_ + d * .15 - Vector((0, 0, .042))], [(0, 1, 2, 3)], T if r == 0 else tint(PINE, 1.15), 't' if r == 0 else 'v')
        [rund_(k, (s * (h.x(z / 2.1, .46) + .06), .56, z), .125, s * PI / 2, (T, WE, T, BL)[i % 4], GE, 0) for i, z in enumerate((-1.0, -.7, -.4, -.1, .2, .5))]
    # Geschütz auf der Back fehlt bewusst: dort stehen die Schützen
    def m(k): f = rah(k, 0, 2.35, 1.66, 1.5, 2.02, .8, .36, None, False, .046, True, WE); segelstern(k, f, 1.6, 2.02, .8, .44, 5); k.cyl(GE, (0, 2.24, 0), .07, .08, 7, 1.3)
    mast_(k, m, .31, .22)
def schwan(k, p, s=1.):
    """Heckzier: Schwanenhals, zurück zum Schiff gebogen"""
    with k.at(p, 0, s): pipe(k, WE, [(0, -.34, .02), (0, .12, -.08), (0, .46, -.12), (0, .66, .02), (0, .6, .16)], [.1, .075, .055, .05, .045], 6); k.ball(WE, (0, .6, .17), (.055, .06, .075), 0, 0, (0, 0, 0)); k.cone(GE, (0, .58, .22), .035, .13, 5, (PI / 2 + .3, 0, 0)); [k.ball(OBSI, (q * .045, .62, .2), .013, 0) for q in (1, -1)]; k.cyl(T, (0, .1, -.08), .09, .07, 7, .95, m='t')
def amphore(k, x, y, z, s=1.): lat(k, [(.02, 0), (.09, .16), (.095, .24), (.035, .32), (.045, .38)], [0xb8643a, 0xc87a4c, 0xb8643a, 0xc87a4c], 6, (x, y, z), cap=0x3a2418, s=s)
def holkas(big):
    """Rundes Frachtschiff: groß = Truppenschiff (Deck .5), sonst Lastkahn (Deck .32); gleiche Maße wie schiffe.fracht"""
    L, W, D = (5.5, 1.0, .5) if big else (3.96, .76, .32); H = 2.9 if big else 2.4; s = 1.35 if big else 1.; zb = -L / 2 * .72
    def g(k):
        h = Hull(L, lambda u: W * (1 - .66 * max(0, u) ** 3.2) * (1 - .5 * max(0, -u) ** 3.4), lambda u: (.6 if not big else .82) + .34 * max(0, u) ** 4 + .4 * max(0, -u) ** 4, lambda u: -.38 + .3 * abs(u) ** 4, .42, (.3, .3)); shell(k, h, streif_(0x9a6238, 0x7a4a2a, lambda i: (T, 't') if i % 4 else (WE, 'v')), 12, 4, D, .055, .02, strips=5, rail=BL, ends=(0x7a4a2a, 0x7a4a2a)); auge38(k, h, .84, .36 if not big else .54, .11)
        stem(k, h, 1, 0x7a4a2a, .06, .24, curl=.1); x, y, z = bug(h, 1, .24, .1); k.ball(GE, (x, y + .02, z + .04), .085, 0); schwan(k, bug(h, -1, .1, -.04), 1.05 * s ** .6)
        # Achterhütte mit bemaltem Fries und Ziegeldach in Spielerfarbe
        z = zb + .1; w = W * .9; k.box(WE, (0, D, z), (w, .42, .6), b=0); k.box(KR, (0, D, z), (w + .02, .12, .62), b=0); k.box(BL, (0, D + .34, z), (w + .03, .09, .63), b=0); k.box(0x3a2418, (0, D, z + .312), (.2, .32, .012), b=0); [k.box(WE, (q * w * (.28 + .16 * i), D + .355, z + .317), (.04, .06, .008), b=0) for q in (1, -1) for i in range(2)]
        y = D + .43; a, b = w / 2 + .09, .39; k.add([(-a, y, z + b), (a, y, z + b), (a, y, z - b), (-a, y, z - b), (-a, y + .2, z), (a, y + .2, z)], [(0, 1, 5, 4), (2, 3, 4, 5), (3, 2, 1, 0)], T, 't'); k.add([(-a, y, z + b), (a, y, z + b), (a, y, z - b), (-a, y, z - b), (-a, y + .2, z), (a, y + .2, z)], [(1, 2, 5), (3, 0, 4)], BL); k.rod(WE, (-a - .02, y + .21, z), (a + .02, y + .21, z), .03, 5); [k.beam(WE, (-a + 2 * a * i / 5, y + .004, z + b), (-a + 2 * a * i / 5, y + .204, z), .03, .025, 0) for i in range(6)]
        for q in (1, -1): a = h.x((z - .3) / h.L, D + .3); k.rod(PINE, (q * (a - .12), D + .62, z - .1), (q * (a + .1), -.3, z - .52), .026, 4); k.box(PINE, (q * (a + .11), -.42, z - .56), (.035, .34, .15), b=0); k.box(KIE2, (q * (a + .02), D + .27, z - .27), (.12, .08, .12), b=0)
        def m(k): f = rah(k, 0, H * .86, 1.8 * s, 1.7 * s, H * .75, .85, .42, WE, zeichen=False, r=.06, edge=None); segelstern(k, f, 1.75 * s, H * .75, .85, .38 * s, 6); k.cyl(GE, (0, H * .8, 0), .085, .09, 7, 1.3)
        with k.part('mast', (0, D, .3)): m(k)
        Z = (-.6, 0, .6, 1.2) if big else (-.45, .1, .65); [oars(k, q, (W, D + .3, 0), Z, (-.24, .1), (.66, -D - .24), .022, bl=.22, bw=.08) for q in (1, -1)]
        zl = -.72 if not big else -1.0; [amphore(k, x * s, D, zl + dz * s, 1.05) for x, dz in ((-.36, 0), (-.16, .03), (.04, -.02), (-.26, .18), (.24, .02), (.4, .06))]; k.box(0xe9dcc0, (.32 * s, D, zl + .28 * s), (.3, .17, .2), b=0); k.box(T, (.32 * s, D + .001, zl + .28 * s), (.07, .175, .206), b=0, m='t')
    return g
ALL = {'u_war_v38': lift(u_war_v38), 'u_cog_v38': lift(holkas(False)), 'u_troop_v38': lift(holkas(True))}
