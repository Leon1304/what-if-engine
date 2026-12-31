# Schiffe von Volk 35 Assyrer (Gruppe m35) aus dem Baukasten schiffe.py: Bireme nach den Reliefs von Ninive (u_war_v35) mit Löwenkopf am Bug, spitzem Sporn, zwei Riemenreihen,
# rundem Schildkranz am Oberdeck und eingerolltem Heck, dazu das bauchige Rundschiff mit Pferdekopf-Steven und Fischschwanz-Heck (u_cog_v35, u_troop_v35).
# Besatzung (js/ships.js HULL): Oberdeck .72 bei z −.76.
from schiffe import *
BL, GE, WE, RO, ALA, ROHR = 0x23539f, 0xf0b52e, 0xf4ecda, 0xa8402c, 0xeee4d2, 0xd8b566
def loewenkopf(k, p, s=1.):
    """Bugzier: brüllender Löwe mit Mähne"""
    with k.at(p, 0, s): k.rod(GE, (0, -.2, -.12), (0, .1, .02), .1, 7, 1.1); lat(k, [(.1, -.06), (.17, .02), (.13, .1), (.06, .13)], [0xb8641e, 0xd07a26, 0xb8641e], 9, (0, .12, .0), cap=0xb8641e, rx=PI / 2); k.box(GE, (0, .06, .1), (.17, .14, .12), b=0); k.box(GE, (0, .1, .2), (.11, .06, .12), b=0); k.box(RO, (0, .07, .18), (.09, .03, .1), b=0); k.box(GE, (0, .03, .19), (.09, .035, .1), b=0); [k.ball(OBSI, (q * .05, .17, .165), .016, 0) for q in (1, -1)]; [k.cone(GE, (q * .08, .19, .06), .03, .06, 4) for q in (1, -1)]; k.box(OBSI, (0, .145, .262), (.05, .025, .01), b=0)
def rosse(k, p, s=1.):
    """Steven als Pferdekopf"""
    with k.at(p, 0, s): c = 0x8a5a34; k.rod(c, (0, -.24, -.14), (0, .16, .04), .1, 7, .72); k.rod(c, (0, .2, .0), (0, .08, .25), .068, 6, .65); [k.cone(c, (q * .035, .24, -.01), .022, .07, 4) for q in (1, -1)]; two(k, [(0, -.16, -.24), (0, .12, -.13), (0, .3, -.02), (0, .22, .04), (0, .0, -.04)], [(0, 1, 2, 3, 4)], 0x2a1d16); k.box(GE, (0, .12, .13), (.12, .02, .1), (.4, 0, 0), b=0); k.cyl(T, (0, -.06, -.05), .1, .06, 7, .95, (.5, 0, 0), m='t'); [k.ball(DARK, (q * .055, .18, .09), .014, 0) for q in (1, -1)]
def schildrund(k, x, y, z, s, i, r=.13): rund_(k, (x, y, z), r, s * PI / 2, (T, WE)[i % 2], GE, 0)
def u_war_v35(k):
    h = rumpf(k, 4.0, .54, .46, .12, .34, -.33, (.05, .3), streif_(0x7c4a2c, 0x643a22, lambda i: (BL, 'v') if i % 2 else (T, 't')), rail=GE); decks(k, h, (0xd8ae74, 0xb0814e)); stem(k, h, 1, 0x4c3322, .05, .06); sporn(k, 1.92, BRONZE, .62, drei=False); auge(k, h, .84, .33, .1); loewenkopf(k, bug(h, 1, .2, -.02), 1.2)
    pipe(k, T, [(0, .66, -2.1), (0, 1.0, -2.3), (0, 1.3, -2.18), (0, 1.34, -1.92), (0, 1.16, -1.86)], [.075, .065, .055, .045, .03], 6, 't'); [pipe(k, GE, [(q * .06, .7, -2.12), (q * .12, 1.0, -2.24), (q * .2, 1.2, -2.12)], [.03, .025, .01], 4) for q in (1, -1)]; ruder(k)
    for s in (1, -1):
        with k.part('oarL' if s > 0 else 'oarR', (s * .52, .22, 0)):
            for y, l, lo, r in ((.08, .64, -.3, 0), (-.05, .44, -.28, 1)):
                for i in range(8): z = -1.16 + i * .3 + r * .14; A, B_ = Vector((-s * .06, y + .02, z)), Vector((s * l, lo, z)); k.rod(PINE, A, B_, .013, 3); d = (B_ - A).normalized(); two(k, [B_ + Vector((0, 0, -.03)), B_ + Vector((0, 0, .03)), B_ + d * .14 + Vector((0, 0, .042)), B_ + d * .14 - Vector((0, 0, .042))], [(0, 1, 2, 3)], tint(PINE, 1.15))
        for i in range(5): z = .12 + i * .28; schildrund(k, s * (h.x(z / 2, .42) + .035), .5, z, s, i, .125)
    # Oberdeck auf Pfosten mit Schildkranz: darunter sitzen die Ruderer
    X, z0, z1, y = .4, -1.18, -.34, .72; [k.rod(0x4c3322, (q * X * .92, .25, z), (q * X * .92, y, z), .028, 5) for q in (1, -1) for z in (z0 + .06, (z0 + z1) / 2, z1 - .06)]; [k.box(mix(0xd8ae74, 0xb0814e, i * .37 % 1), (-X + (i + .5) * X / 3, y - .045, (z0 + z1) / 2), (X / 3 - .008, .045, z1 - z0), b=0) for i in range(6)]
    for q in (1, -1): k.box(BL, (q * X, y - .06, (z0 + z1) / 2), (.05, .1, z1 - z0 + .04), b=0); k.box(GE, (q * X, y + .24, (z0 + z1) / 2), (.045, .03, z1 - z0 + .04), b=0); [schildrund(k, q * (X + .02), y + .13, z0 + .13 + i * .195, q, i, .11) for i in range(4)]; [k.rod(0x4c3322, (q * X, y, z), (q * X, y + .26, z), .016, 4) for z in (z0, z1)]
    for e, z in ((1, z1), (0, z0)):
        k.box(BL, (0, y - .06, z), (X * 2 + .05, .1, .05), b=0)
        if e: k.box(GE, (0, y + .24, z), (X * 2 + .05, .03, .045), b=0); [rund_(k, (x, y + .13, z + .02), .11, 0, c, GE, 0) for x, c in ((-.24, T), (0, WE), (.24, T))]
    def m(k):
        rah(k, 0, 2.3, 1.62, 1.46, 2.0, .82, .36, None, False, .046, True, GE); z = .42; O = [(-.46, 0), (-.35, 0), (-.29, .2), (-.2, 0), (-.1, 0), (-.15, .25), (.12, .25), (.12, 0), (.23, 0), (.25, .2), (.35, 0), (.46, 0), (.35, .27), (.4, .3), (.58, .3), (.6, .42), (.47, .58), (.44, .66), (.38, .6), (.28, .58), (.16, .5), (-.3, .46), (-.42, .36)]
        for e in (1, -1): k.add([(x * .62, 1.24 + v * .62, z if e > 0 else z - .012) for x, v in O], [tuple(range(len(O))) if e > 0 else tuple(reversed(range(len(O))))], GE, jit=0); k.add([(x * .62, 1.24 + v * .62, z + .006 if e > 0 else z - .018) for x, v in ((.16, .24), (.27, .28), (.3, .4), (.27, .55), (.17, .54), (.08, .44), (.08, .3))], [tuple(range(7)) if e > 0 else tuple(reversed(range(7)))], 0xb8641e, jit=0)
        k.cyl(GE, (0, 2.2, 0), .07, .08, 7, 1.3)
    mast_(k, m, .31, .22)
def rundschiff(big):
    """Bauchiger Lastensegler: gross = Truppenschiff (Deck .5), sonst Lastkahn (Deck .32); gleiche Maße wie schiffe.fracht"""
    L, W, D = (5.5, 1.0, .5) if big else (3.96, .76, .32); H = 2.9 if big else 2.4; s = 1.35 if big else 1.; zb = -L / 2 * .72
    def g(k):
        h = Hull(L, lambda u: W * (1 - .62 * max(0, u) ** 3.4) * (1 - .5 * max(0, -u) ** 3.4), lambda u: (.6 if not big else .82) + .4 * max(0, u) ** 4 + .46 * max(0, -u) ** 4, lambda u: -.38 + .3 * abs(u) ** 4, .42, (.3, .3)); shell(k, h, streif_(0x8a5632, 0x6e4226, lambda i: (T, 't') if i % 3 else (BL, 'v')), 12, 4, D, .055, .02, strips=5, rail=GE, ends=(0x6e4226, 0x6e4226)); auge(k, h, .86, .5 if not big else .7, .1)
        rosse(k, bug(h, 1, .22, .06), 1.35 * s ** .5); x, y, z = bug(h, -1); pipe(k, 0x8a5632, [(0, y - .12, z + .06), (0, y + .3, z - .12), (0, y + .56, z - .1)], [.1, .075, .05], 6); [two(k, [(0, y + .5, z - .1), (q * .1, y + .8, z - .02), (q * .3, y + .92, z - .12), (q * .14, y + .62, z - .16)], [(0, 1, 2, 3)], c, mt(c)) for q, c in ((1, T), (-1, T))]; k.ball(GE, (0, y + .54, z - .1), .06, 0)
        # Achterhütte: Rohrgeflecht unter Fransensegel
        z = zb + .1; w = W * .92; k.box(ROHR, (0, D, z), (w, .46, .6), b=0); [k.box(0xa88442, (-w / 2 + w * (i + .5) / 5, D, z), (.035, .46, .62), b=0) for i in range(5)]; k.box(0x3a2418, (0, D, z + .312), (.2, .36, .012), b=0); a, b, y = w / 2 + .1, .4, D + .5; k.add([(-a, y, z + b), (a, y, z + b), (a, y, z - b), (-a, y, z - b), (0, y + .16, z)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (3, 2, 1, 0)], T, 't'); k.box(GE, (0, y - .04, z), (w + .1, .045, .7), b=0)
        for q in (1, -1): two(k, [p for i in range(6) for p in ((-a + 2 * a * i / 6, y, z + q * b), (-a + 2 * a * (i + 1) / 6, y, z + q * b), (-a + 2 * a * (i + .5) / 6, y - .1, z + q * b))], [(3 * i, 3 * i + 1, 3 * i + 2) for i in range(6)], WE); k.rod(PINE, (q * W * .85, D + .5, z - .5), (q * (W + .08), -.35, z - .9), .026, 4); k.box(PINE, (q * (W + .09), -.48, z - .94), (.035, .34, .15), b=0)
        with k.part('mast', (0, D, .3)): rah(k, 0, H * .86, 1.8 * s, 1.7 * s, H * .75, .85, .42, WE, zeichen=False, r=.06, edge=None); k.cyl(GE, (0, H * .8, 0), .085, .09, 7, 1.3)
        Z = (-.6, 0, .6, 1.2) if big else (-.45, .1, .65); [oars(k, q, (W, D + .3, 0), Z, (-.24, .1), (.66, -D - .24), .022, bl=.22, bw=.08) for q in (1, -1)]; last(k, W / .76, D, L * .3, 1)
    return g
ALL = {'u_war_v35': lift(u_war_v35), 'u_cog_v35': lift(rundschiff(False)), 'u_troop_v35': lift(rundschiff(True))}
