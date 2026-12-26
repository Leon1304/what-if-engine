# Schiffe von Volk 25 Schotten, Gruppe m25, aus dem Baukasten schiffe.py: Kriegsschiff Birlinn (u_war_v25): klinkergebautes Rudersegelschiff mit hohen Steven, Heckruder, Rahsegel im Tartan und Kampfkastell am Bug,
# dazu ein schlichter Klinkerkahn (u_cog_v25, u_troop_v25). Besatzung (js/ships.js HULL): Bugkastell .72 bei z 1.36, Heckdeck .42 bei z −1.42.
from schiffe import *
import schotten as P
GRU, BLA, KREM = P.GRU, P.BLA25, P.KREM
def tartansegel(k, H=2.2, w1=1.5, w2=1.46, y1=1.9, y2=.66, B=.38, z=0., r=.05, knoten=True):
    """Rahsegel im Tartan: Spielerfarbe überwiegt, dazu grüne und blaue Bahnen und helle Fäden, von beiden Seiten"""
    k.rod(WOOD, (0, 0, z), (0, H, z), r, 7, .6); U_ = [(0, T), (.07, GRU), (.13, T), (.2, KREM), (.215, T), (.33, BLA), (.4, T), (.6, BLA), (.67, T), (.785, KREM), (.8, T), (.87, GRU), (.93, T), (1, None)]; V_ = [(0, T), (.14, BLA), (.23, T), (.42, KREM), (.435, T), (.6, GRU), (.69, T), (.86, BLA), (.93, T), (1, None)]
    f = lambda u, v: ((w1 + (w2 - w1) * v) * (u - .5), y1 + (y2 - y1) * v + .1 * (1 - (2 * u - 1) ** 2) * v, z + .05 + B * math.sin(PI * .82 * v) * (1 - .72 * (2 * u - 1) ** 2))
    for (u0, a), (u1, _) in zip(U_, U_[1:]):
        for (v0, b), (v1, _) in zip(V_, V_[1:]): c = b if a is T else a if b is T else mix(a, b, .5); two(k, [f(u0, v0), f(u0, v1), f(u1, v1), f(u1, v0)], [(0, 1, 2, 3)], c, 't' if c is T else 'v')
    yard_(k, w1, y1 + .02, z + .05, r=.026); [ropeline(k, [(0, H * .9, z), (q * .46, .1, z - .32)], .009) for q in (1, -1)]; [ropeline(k, [(0, H * .92, z), (0, .12, z + e)], .009) for e in (1.3, -1.4)]; [ropeline(k, [(q * w2 * .49, y2 + .03, z + .08), (q * .42, .1, z - .75)], .008) for q in (1, -1)]
    two(k, [(0, H + .02, z), (0, H - .16, z), (.03, H - .12, z - .34), (.0, H - .06, z - .58), (.03, H - .03, z - .34)], [(0, 1, 2, 4), (4, 2, 3)], T, 't'); k.ball(GOLD, (0, H + .03, z), .042, 0)
    if knoten: [P.knoten(k, (0, (y1 + y2) / 2 + .07, z + .06 + B * .985 + e * .012), .23, 0 if e > 0 else PI, GOLD, 18, .24) for e in (1, -1)]
def heckruder(k, h, H=.5, c=DARK):
    """Am Heck angeschlagenes Ruder mit Pinne"""
    z = h.z(-1, .1) - .1; k.box(c, (0, -.36, z - .06), (.045, H + .42, .19), b=0); [k.box(IRON, (0, y, z + .02), (.06, .035, .12), b=0) for y in (-.12, .24)]; k.rod(WOOD2, (0, H + .04, z - .08), (0, H + .2, z + .42), .02, 4)
def u_war_v25(k):
    h = rumpf(k, 4.0, .54, .44, .42, .4, -.33, (.26, .2), streif_(0x7a5234, 0x5c3c28, lambda i: (T, 't') if i % 3 else (GRU, 'v')), rail=0x4a3224, e=2.7, full=.45, pb=3.2); decks(k, h, (0xb98a5c, 0x94683e)); stem(k, h, 1, 0x4a3224, .05, .26, curl=.05); stem(k, h, -1, 0x4a3224, .046, .2)
    for u in (1, -1): x, y, z = bug(h, u, .3 if u > 0 else .23, .04); lat(k, [(.1, -.025), (.1, .025)], GOLD, 8, (0, y, z), 0, GOLD, rx=PI / 2); lat(k, [(.062, -.03), (.062, .03)], T, 8, (0, y, z), 0, T, rx=PI / 2)
    [k.rod(0x3a261a, (x, .3, z), (x, .7, z), .028, 5) for x in (.24, -.24) for z in (1.16, 1.62)]; zinnen(k, -.3, .3, 1.1, 1.66, .72, .19, 0x8a6240, 0x4a3224)
    schilde(k, h, [-.95, -.55, -.15, .25, .65], .135, (T, 0x7a5236), GOLD); heckruder(k, h, .52); cask(k, (.27, .25, .72), .62); P.targe(k, (-.0, .42, 1.695), .12); [k.rod(0x6a4a32, (-.34 + i * .035, .27, -.5), (-.34 + i * .035, .3, .55), .011, 3) for i in range(3)]
    riemen(k, .54, .26, 7, -1.05, .32, 0xb98a5c, l=.62, lo=-.24)
    mast_(k, lambda k: tartansegel(k, 2.25, 1.62, 1.56, 1.92, .68, .4, r=.055), .31, .0)
def kahn(big):
    L, W, D = (5.5, 1.0, .5) if big else (3.96, .76, .32); s = 1.3 if big else 1.
    def g(k):
        h = Hull(L, lambda u: W * (1 - .62 * max(0, u) ** 3.4) * (1 - .4 * max(0, -u) ** 3.4), lambda u: (.78 if big else .56) + .3 * max(0, u) ** 3 + .24 * max(0, -u) ** 3, lambda u: -.34 + .26 * abs(u) ** 4, .42, (.36, .14)); shell(k, h, streif_(0x8a6242, 0x6e4a32, lambda i: (T, 't') if i % 4 else (KREM, 'v')), 12, 4, D, .055, .026, strips=5, rail=0x4a3224, ends=(0x5c3c28, 0x5c3c28))
        stem(k, h, 1, 0x4a3224, .055, .12); heckruder(k, h, .74 if big else .56); z = -L * .33; [k.rod(0x6a4a32, (q * W * .62, D, z + d), (q * W * .62, D + .44, z + d), .022, 4) for q in (1, -1) for d in (-.3, .3)]
        for q in (1, -1): two(k, [(q * W * .74, D + .38, z - .4), (q * W * .74, D + .38, z + .4), (0, D + .72, z + .38), (0, D + .72, z - .38)], [(0, 1, 2, 3)], T, 't'); [two(k, [(q * W * .75, D + .385, z + a), (q * W * .75, D + .385, z + b), (0, D + .73, z + b * .95), (0, D + .73, z + a * .95)], [(0, 1, 2, 3)], c) for a, b, c in ((-.26, -.14, GRU), (.14, .26, BLA))]
        with k.part('mast', (0, D, .3)): tartansegel(k, 2.05 * s, 1.5 * s, 1.44 * s, 1.76 * s, .8, .34 * s, r=.055, knoten=False)
        for q in (1, -1): oars(k, q, (W, D + .28, 0), (-.6, 0, .6, 1.2) if big else (-.45, .1, .65), (-.24, .1), (.66, -D - .24), .022, bl=.22, bw=.08)
        last(k, W / .76, D, L * .3, 0)
    return g
ALL = {'u_war_v25': lift(u_war_v25), 'u_cog_v25': lift(kahn(False)), 'u_troop_v25': lift(kahn(True))}
