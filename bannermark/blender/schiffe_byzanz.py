# Schiffe von Volk 26 Byzantiner (Gruppe m26) aus dem Baukasten schiffe.py: Dromone (u_war_v26) mit zwei Riemenreihen, zwei Lateinersegeln, Holzturm mittschiffs, Vorderkastell und Bronzesiphon mit Drachenkopf am Bug,
# dazu das Handelsschiff mit Lateinersegel (u_cog_v26, u_troop_v26). Besatzung (js/ships.js HULL): Vorderkastell .76 bei z 1.16, Heckdeck .42 bei z -1.55.
from schiffe import *
GE, PU, RO, KR, H1, H2, BR, BR2 = 0xe3b23e, 0x6f2a54, 0xa8382a, 0xeadfc4, 0x9a6238, 0x7a4a2c, 0xc98a3a, 0xa86c2c
def drache26(k, p, s=1.):
    """Feuersiphon: Bronzerohr mit Drachenkopf, offenes Maul mit Glut und Flamme"""
    with k.at(p, 0, s):
        k.rod(BR2, (0, -.06, -.75), (0, 0, .02), .075, 8, .95); [k.rod(GE, (0, -.055 + q * .08, -.7 + q), (0, -.05 + q * .08, -.65 + q), .092, 8) for q in (0, .3, .58)]; loft(k, BR, [(0, .0, -.02, .085, .085), (0, .03, .1, .12, .12), (0, .05, .22, .105, .09)], 7); k.box(BR, (0, .05, .34), (.17, .06, .26), (-.12, 0, 0), b=.01); k.box(BR2, (0, -.075, .3), (.14, .045, .24), (.32, 0, 0), b=.01)
        k.ball(0xff8a2a, (0, .0, .3), (.06, .045, .1), 0, m='g'); k.cone(0xffc05a, (0, -.005, .36), .045, .2, 5, (PI / 2, 0, 0), m='g')
        for q in (1, -1): k.ball(RO, (q * .085, .125, .24), .032, 0, m='g'); k.cone(GE, (q * .075, .13, .06), .028, .17, 4, (-.9, 0, -q * .25)); [k.cone(0xf6efdc, (q * .06, .055, .3 + i * .09), .014, -.05, 3) for i in range(2)]; two(k, [(q * .1, .1, .05), (q * .22, .16, -.06), (q * .19, .04, -.1), (q * .2, -.06, -.08), (q * .1, -.05, .04)], [(0, 1, 2, 3, 4)], T, 't')
        [k.cone(T, (0, .13 - i * .02, .06 - i * .13), .03, .11, 4, (-.6, 0, 0), m='t') for i in range(3)]
def turm26(k, z, w=.42, y=.95):
    """Holzturm (Xylokastron) mit Schilden, Bogenluken und Zinnen"""
    [k.box((H1, H2)[i % 2], (0, .25 + i * .14, z), (w - .02 * (i % 2), .142, w), b=0) for i in range(5)]; k.box(T, (0, .68, z), (w + .015, .06, w + .015), b=0, m='t'); [k.box(DARK, (q * w / 2, .74, z + u), (.02, .12, .07), b=0) for q in (1, -1) for u in (-.09, .09)]; [k.box(DARK, (u, .74, z + q * w / 2), (.07, .12, .02), b=0) for q in (1, -1) for u in (-.09, .09)]; zinnen(k, -w / 2 - .06, w / 2 + .06, z - w / 2 - .06, z + w / 2 + .06, y, .19, H1, GE)
def u_war_v26(k):
    h = rumpf(k, 4.2, .52, .46, .22, .42, -.33, (.12, .3), streif_(H1, H2, lambda i: (T, 't') if i % 4 < 2 else (KR, 'v')), rail=GE, ends=(RO, RO)); decks(k, h, (0xdcb882, 0xb08a58)); sporn(k, 2.1, BRONZE, .36); auge(k, h, .86, .36, .09); ruder(k)
    for a, c in ((-.26, GE), (0, T), (.26, GE)): pipe(k, c, [(0, .74, -2.16), (a * .12, 1.04, -2.36), (a * .3, 1.3, -2.24), (a * .4, 1.36, -1.96)], [.055, .045, .032, .012], 5, mt(c))
    for s in (1, -1):                                                   # zwei Riemenreihen
        with k.part('oarL' if s > 0 else 'oarR', (s * .52, .22, 0)):
            for y, l, lo, r in ((.09, .66, -.3, 0), (-.05, .46, -.28, 1)):
                for i in range(8): z = -1.26 + i * .31 + r * .14; A, B_ = Vector((-s * .06, y + .02, z)), Vector((s * l, lo, z)); k.rod(PINE, A, B_, .013, 3); d = (B_ - A).normalized(); two(k, [B_ + Vector((0, 0, -.03)), B_ + Vector((0, 0, .03)), B_ + d * .14 + Vector((0, 0, .045)), B_ + d * .14 - Vector((0, 0, .045))], [(0, 1, 2, 3)], T if r == 0 else tint(PINE, 1.15), 't' if r == 0 else 'v')
        for i, z in enumerate((-1.15, -.8, -.45, -.1, .25, .6)):        # Tropfenschilde an der Reling
            x = h.x(z / 2.1, .42) + .035
            with k.at((s * x, .46, z), s * PI / 2, 1, -.1): O = [(0, -.2), (.09, -.03), (.115, .1), (.07, .17), (0, .19), (-.07, .17), (-.115, .1), (-.09, -.03)]; k.add([(a * 1.13, b * 1.1, 0) for a, b in O], [tuple(range(8)), tuple(range(8))[::-1]], GE); k.add([(a, b, .008) for a, b in O] + [(0, .07, .04)], [(j, (j + 1) % 8, 8) for j in range(8)], (T, KR, PU)[i % 3], 't' if i % 3 == 0 else 'v'); k.add([(-.04, .07, .046), (0, .0, .046), (.04, .07, .046), (0, .14, .046)], [(0, 1, 2, 3)], GE if i % 3 != 1 else RO)
    turm26(k, -.2); zinnen(k, -.3, .3, .92, 1.4, .76, .17, H1, GE); [k.box(H2, (q * .24, .25, z), (.06, .53, .06), b=0) for q in (1, -1) for z in (.96, 1.36)]; k.box(H2, (0, .42, .95), (.48, .34, .04), b=0); lat(k, [(.12, 0), (.15, .1), (.13, .2), (.05, .26)], [0xa85a30, 0xc97a48, 0xa85a30], 8, (0, .3, 1.14), cap=DARK); drache26(k, (0, .63, 2.02), 1.05)
    with k.at((0, .42, -1.62)): [k.rod(GE, (x, 0, z), (x, .5, z), .016, 4) for x in (.24, -.24) for z in (-.2, .2)]; k.add([(math.cos(i / 6 * PI) * .27, .48 + math.sin(i / 6 * PI) * .16, z) for z in (.25, -.25) for i in range(7)], [(i, i + 1, i + 8, i + 7) for i in range(6)] + [(i + 7, i + 8, i + 1, i) for i in range(6)], T, 't'); [k.tube(GE, [(math.cos(i / 6 * PI) * .275, .48 + math.sin(i / 6 * PI) * .165, z) for i in range(7)], .014, 3) for z in (.25, -.25)]
    mast_(k, lambda k: (lateiner(k, .5, 2.35, 2.1, .3, .66, (T, KR), 't', .72, stripe=None), lateiner(k, -.78, 1.95, 1.6, .24, .66, (KR, T), 'v', .78), pennon(k, (0, 2.32, .5), .55, .17, 'swallow')), .31, .05)
ALL = {'u_war_v26': lift(u_war_v26)} | {f'u_{t}_v26': lift(fracht('dhau', t == 'troop', 0xa06a40, 0x7e5030, lambda i: (T, 't') if i % 4 < 2 else (KR, 'v'), 26)) for t in ('cog', 'troop')}
