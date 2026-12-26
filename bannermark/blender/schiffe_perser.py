# Schiffe von Volk 23 Perser (Gruppe m23) aus dem Baukasten schiffe.py: phönizische Triere im Dienst des Großkönigs (u_war_v23) mit Pferdekopf am Bug, Bogenstand mittschiffs und zwei Riemenreihen,
# dazu die Dau (u_cog_v23, u_troop_v23). Besatzung (js/ships.js HULL): Bogenstand .78 bei z −.74.
from schiffe import *
BL, TK, GE, SD = 0x2f6f9f, 0x3f9f9c, 0xe6b440, 0xe9d8b2
def pferdekopf(k, p, s=1.):
    """Bugzier: Pferdekopf mit goldener Mähne"""
    with k.at(p, 0, s): k.rod(SD, (0, -.2, -.1), (0, .16, .04), .09, 7, .75); k.rod(SD, (0, .2, .0), (0, .1, .24), .066, 6, .65); [k.cone(SD, (q * .035, .24, -.01), .022, .07, 4) for q in (1, -1)]; two(k, [(0, -.12, -.17), (0, .12, -.12), (0, .29, -.02), (0, .22, .04), (0, .0, -.04)], [(0, 1, 2, 3, 4)], GE); k.box(T, (0, .13, .12), (.12, .02, .1), (.4, 0, 0), b=0, m='t'); [k.ball(DARK, (q * .055, .18, .09), .014, 0) for q in (1, -1)]
def u_war_v23(k):
    h = rumpf(k, 4.0, .54, .46, .2, .3, -.33, (.12, .28), streif_(0x9a6a40, 0x7a5030, lambda i: (T, 't') if i % 2 else (BL, 'v')), rail=GE); decks(k, h, (0xe0c08a, 0xb98a56)); stem(k, h, 1, 0x6a4628, .045, .08); sporn(k, 2.0, BRONZE, .44, drei=True); auge(k, h, .86, .36, .09); pferdekopf(k, bug(h, 1, .16, .02), 1.15)
    for a, c in ((-.3, GE), (0, T), (.3, GE)): pipe(k, c, [(0, .68, -2.06), (a * .12, .98, -2.24), (a * .3, 1.24, -2.1), (a * .4, 1.3, -1.8)], [.05, .042, .03, .012], 5, mt(c))
    ruder(k)
    for s in (1, -1):
        with k.part('oarL' if s > 0 else 'oarR', (s * .52, .22, 0)):
            for y, l, lo, r in ((.08, .62, -.3, 0), (-.04, .44, -.28, 1)):
                for i in range(7): z = -1.12 + i * .34 + r * .14; A, B_ = Vector((-s * .06, y + .02, z)), Vector((s * l, lo, z)); k.rod(PINE, A, B_, .013, 3); d = (B_ - A).normalized(); two(k, [B_ + Vector((0, 0, -.03)), B_ + Vector((0, 0, .03)), B_ + d * .14 + Vector((0, 0, .045)), B_ + d * .14 - Vector((0, 0, .045))], [(0, 1, 2, 3)], tint(PINE, 1.15))
        for i in range(7):                                              # Weidenschilde an der Reling
            z = -1.08 + i * .36; x = h.x(z / 2, .42) + .03
            with k.at((s * x, .5, z), s * PI / 2, 1, -.1): k.box(0x5a3a26, (0, -.13, -.006), (.22, .28, .012), b=0); [k.box(T if (a + b) % 2 else SD, ((a - .5) * .1, -.12 + b * .087, .002), (.092, .08, .014), b=0, m='t' if (a + b) % 2 else 'v') for a in range(2) for b in range(3)]
    zinnen(k, -.26, .26, -1.0, -.48, .78, .2, 0x9a6a40, GE); k.box(SD, (0, .25, -.74), (.46, .5, .46), b=0); [k.box(c, (0, y, -.74), (.475, .05, .475), b=0) for y, c in ((.34, BL), (.64, BL))]; [k.box(0x3a2a22, (q * .232, .44, -.74), (.012, .16, .1), b=0) for q in (1, -1)]
    lat(k, [(.05, 0), (.13, .08), (.14, .12)], BRONZE, 8, (0, .43, 1.42), cap=DARK); k.ball(EMBER, (0, .57, 1.42), .08, 0, .1, m='g'); k.cone(GLOW, (0, .57, 1.42), .05, .16, 5, m='g')
    def m(k):
        rah(k, 0, 2.25, 1.5, 1.4, 1.98, .8, .38, None, False, .046, True, GE); [k.box(c, (0, y, .13), (1.3, .05, .012), b=0) for y, c in ()]; z = .42
        k.cyl(GE, (0, 1.42, z), .2, .012, 12, 1, (PI / 2, 0, 0)); k.cyl(BL, (0, 1.42, z + .012), .13, .012, 10, 1, (PI / 2, 0, 0)); [two(k, [(q * .18, 1.47, z), (q * .5, 1.55 - i * .06, z - .05), (q * .48, 1.5 - i * .06, z - .05), (q * .18, 1.4, z)], [(0, 1, 2, 3)], GE if i % 2 == 0 else SD) for q in (1, -1) for i in range(3)]
    mast_(k, m, .31, .22)
ALL = {'u_war_v23': lift(u_war_v23)} | {f'u_{t}_v23': lift(fracht('dhau', t == 'troop', 0xa8784a, 0x86583a, lambda i: (T, 't') if i % 3 else (BL, 'v'), 23)) for t in ('cog', 'troop')}
