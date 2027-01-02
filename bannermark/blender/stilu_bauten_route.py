"""Handelsroute (js/route.js, js/routeview.js): Posten, Gespann, Kutsche, Lok, Tender, Wagen, Gleis, Segler, Raddampfer. Fahrtrichtung +z. Nur der Posten trägt Spielerfarbe, die Wagen gehören freien Händlern. Gebaut wird über stilu_bauten.py."""
from stilu_bauten import *
ROT, ROT2, CREME, GRUEN, GRUEN2, STAHL, MES, KOHLE = 0xc23e2c, 0x8e2c22, 0xf3e4c0, 0x2f7d5a, 0x225c44, 0x3d444d, 0xe2a63a, 0x2a2a2e
HAUT = 0xe0a878
def radpaar(k, name, x, y, z, r, c=ROT, n=10, sp=5, w=.055, reif=STAHL):
    with k.part(name, (0, y, z)):
        for s in (1, -1):
            k.cyl(reif, (s * x - w / 2, 0, 0), r, w, n, 1, (0, 0, -PI / 2)); a = s * (w / 2 + .004); faces(k, [(s * x + a, math.cos(i / n * TAU) * r * .8, math.sin(i / n * TAU) * r * .8) for i in range(n)], [tuple(range(n))[::-s]], [tint(c, .5)]); k.cyl(MES, (s * (x + w / 2) - .02, 0, 0), r * .24, .04, 6, 1, (0, 0, -PI / 2))
            for i in range(sp): q = i / sp * TAU; k.beam(c, (s * (x + w / 2 + .008), 0, 0), (s * (x + w / 2 + .008), math.cos(q) * r * .86, math.sin(q) * r * .86), .016, r * .2, 0)
        k.rod(reif, (-x, 0, 0), (x, 0, 0), .022, 4)
def mann(k, p, rock=0x3a6ea0, hut=0x3a2a22, sitz=True, s=1.):
    """Fuhrmann: großer Kopf, runder Rock, Hut"""
    with k.at(p, 0, s):
        dreh(k, rock, [(.085, 0), (.1, .06), (.075, .2), (.0, .23)], 7); kugel(k, HAUT, (0, .28, .01), .075, 7); dreh(k, hut, [(.13, .315), (.13, .335), (.07, .34), (.055, .41), (0, .42)], 8)
        for e in (1, -1): k.beam(rock, (e * .08, .17, 0), (e * .07, .1, .14), .05, .05, 0); knauf(k, HAUT, (e * .07, .1, .16), .03); sitz and k.beam(0x4a3426, (e * .045, .03, .04), (e * .05, -.0, .16), .055, .055, 0)
def rt_post(k):
    """Handelsposten, 2×2 Zellen: Kontor mit Ziegeldach, Vordach über der Rampe, Waageschild, Waren, hoher Fahnenmast"""
    platz(k, (0, 0, 0), 2.85, 2.8, 0xccac72, n=14); k.ao = 1.; z = -.6; k.box(FELS2, (-.12, 0, -.4), (2.15, .17, 1.55), b=.04); wand_block(k, (-.12, .16, z), 1.7, .84, 1.0)
    dach(k, (-.12, 1.0, z), 1.7, 1.0, .66, 0, .16, .14, deck=DT.neu(br=.34, la=.34), giebel=0x9a6a3c); tuer(k, (-.12, .17, z + .5), .46, .68, stufe=False); [fenster(k, (-.12 + e * .58, .42, z + .5), .28, .32, blumen=False) for e in (1, -1)]; k.box(EICHE, (-.12, .13, .16), (2.1, .07, .56), b=.015)
    [k.box(EICHE2, (x, .18, .36), (.08, .47, .08), b=0) for x in (-1.06, -.12, .82)]; pultdach(k, (-.12, .84, -.1), 2.0, .58, .18, deck=D_TUCH.neu(br=.25), rand=None)
    k.box(EICHE2, (1.3, 0, .7), (.1, 1.5, .1), b=0); k.beam(EICHE2, (1.34, 1.42, .7), (.68, 1.42, .7), .08, .08, 0); k.box(EICHE, (.98, .84, .7), (.56, .46, .07), b=.02); k.box(CREME, (.98, .88, .7), (.48, .38, .085), b=0)
    for r in (0, PI):
        with k.at((.98, .9, .7), r): flach(k, 0xb97a1c, (0, .02, .05), .04, .28); flach(k, 0xb97a1c, (0, .28, .05), .36, .04); [flach(k, 0xb97a1c, (e * .15, .1, .05), .15, .06) for e in (1, -1)]; [flach(k, 0xb97a1c, (e * .15, .1, .049), .02, .18) for e in (1, -1)]
    kiste(k, (-1.0, .2, .1), .32, .2); kiste(k, (-1.0, 0, .76), .4, -.15); kiste(k, (-.97, .4, .76), .28, .5, 0xd09a50); fass(k, (-.56, 0, .8), 1.); [sack(k, p, 1.05) for p in ((.48, .2, .1), (.14, 0, .76), (.36, 0, .9))]
    for i, c in enumerate((ROT, 0x2f86a8, 0xf0b83a)): k.cyl(c, (.4, (.08, .08, .21)[i], (1.06, 1.24, 1.15)[i]), .085, .46, 7, 1, (0, 0, -PI / 2))
    k.box(FELS2, (1.06, 0, -.95), (.34, .2, .34), b=.04); k.cyl(EICHE, (1.06, .15, -.95), .06, 2.6, 7, .7); knauf(k, GOLD, (1.06, 2.8, -.95), .11); V = [(1.06, 2.66, -.95), (.55, 2.6, -.9), (.05, 2.66, -.97), (.22, 2.36, -.95), (.05, 2.08, -.94), (.55, 2.04, -.9), (1.06, 2.1, -.95)]; zwei(k, V, T); [sternchen(k, (.68, 2.36, -.95 + e * .05 + .02), .17, d=.02, ry=0 if e > 0 else PI) for e in (1, -1)]; busch(k, (-1.22, 0, -1.15), .2); k.mark('spots', (0, 0, 1.2), PI)
def rt_team(k):
    """Zwei Zugpferde; je Beinstellung ein Teil (leg0–leg3)"""
    k.ao = .3; C = ((.17, 0xa8683a, 0x2e1f18), (-.17, 0xd8c3a0, 0x6b4a30))
    for i, (dx, z) in enumerate(((.07, .19), (-.07, .19), (.07, -.19), (-.07, -.19))):
        with k.part(f'leg{i}', (0, .36, z)):
            for x, c, m in C: dreh(k, [m, CREME if x > 0 else c, c], [(.045, -.36), (.045, -.3), (.032, -.2), (.055, .04)], 6, p=(x + dx, 0, 0))
    for x, c, m in C:
        with k.at((x, 0, 0)):
            kugel(k, c, (0, .46, -.02), (.125, .135, .3), 8); rohr(k, c, [(0, .5, .2, .09, .1), (0, .64, .32, .065, .08), (0, .72, .37, .055, .065)], 6, 2); rohr(k, c, [(0, .74, .34, .05, .055), (0, .7, .47, .045, .05), (0, .66, .55, .04, .042)], 6, 2); [k.cone(c, (e * .035, .76, .35), .022, .07, 4) for e in (1, -1)]; [knauf(k, KOHLE, (e * .047, .725, .42), .016) for e in (1, -1)]
            [k.box(m, (0, .55 + i * .065, .17 + i * .05), (.04, .1, .08), (.5, 0, 0), b=0) for i in range(4)]; rohr(k, m, [(0, .54, -.3, .03, .03), (0, .46, -.4, .05, .05), (0, .24, -.42, .015, .015)], 5, 2)
            with k.at((0, .47, .22), 0, 1, PI / 2 - .35): dreh(k, [0x5a3420, ROT, 0x5a3420], [(.13, -.03), (.15, 0), (.15, .03), (.13, .05)], 9)
            k.box(ROT, (0, .31, -.06), (.262, .295, .06), b=0); k.box(MES, (0, .6, -.06), (.06, .03, .07), b=0); [k.box(0x5a3420, (e * .125, .43, -.04), (.016, .04, .46), b=0) for e in (1, -1)]
    k.beam(EICHE2, (0, .36, .28), (0, .3, -.62), .045, .045, 0); k.beam(EICHE2, (-.28, .33, -.44), (.28, .33, -.44), .045, .045, 0)
def rt_coach(k):
    """Handelskutsche: bauchiger roter Kasten, Goldleisten, Bock mit Kutscher, Gepäck auf dem Dach"""
    k.ao = .35; radpaar(k, 'wheel0', .27, .17, .4, .17, 0xe0a83c, 12, 6); radpaar(k, 'wheel1', .28, .21, -.4, .21, 0xe0a83c, 12, 6); k.box(EICHE2, (0, .23, 0), (.14, .07, 1.12), b=0); S_ = [(-.34, .32), (-.46, .48), (-.44, .82), (.22, .82), (.28, .48), (.16, .31)]; n = 6; koerper(k, [(s * (.24 if y > .4 else .19), y, z) for s in (1, -1) for z, y in S_], [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], ROT)
    for s in (1, -1):
        k.box(MES, (s * .242, .5, -.09), (.02, .028, .68), b=0); k.box(ROT2, (s * .243, .34, -.09), (.016, .46, .2), b=0); [(k.box(MES, (s * .24, .585, z), (.016, .19, .17), b=0), k.box(0xffdf9a, (s * .247, .6, z), (.012, .16, .13), b=0, m='g')) for z in (-.29, .11)]; k.box(CREME, (s * .25, .6, -.09), (.012, .16, .13), b=0); knauf(k, MES, (s * .258, .5, -.02), .022); k.box(STAHL, (s * .26, .28, -.09), (.1, .025, .16), b=0); k.box(0xffc860, (s * .275, .62, .28), (.05, .08, .05), b=0, m='g'); k.cone(MES, (s * .275, .7, .28), .05, .05, 4)
    k.box(ROT2, (0, .81, -.11), (.56, .06, .78), b=.015); k.box(MES, (0, .8, -.11), (.575, .025, .795), b=0); kiste(k, (-.11, .87, -.3), .24, .1); kiste(k, (.13, .87, -.3), .2, -.2, 0xd09a50); sack(k, (.1, .87, .0), .8); k.cyl(0x2f86a8, (-.24, .93, .06), .065, .3, 7, 1, (0, 0, -PI / 2)); k.box(0x6b4426, (0, .38, -.52), (.42, .26, .16), b=.02); [k.box(MES, (x, .38, -.52), (.035, .265, .17), b=0) for x in (-.12, .12)]
    k.box(EICHE2, (0, .49, .39), (.46, .06, .22), b=0); k.box(EICHE, (0, .34, .5), (.4, .05, .18), (-.5, 0, 0), b=0); mann(k, (.07, .55, .38), GRUEN)
def rt_rail(k):
    k.ao = .2; V = [(-.52, 0, -.38), (.52, 0, -.38), (.52, 0, .38), (-.52, 0, .38), (-.42, .05, -.38), (.42, .05, -.38), (.42, .05, .38), (-.42, .05, .38)]; faces(k, V, [(4, 7, 6, 5), (0, 3, 7, 4), (1, 5, 6, 2)], [rgb(0xa39c8e)] * 3); [k.box(k.pick((EICHE, EICHE2)), (0, .035, -.25 + i * .25), (.8, .055, .13), b=0) for i in range(3)]; [k.box(0xaab2ba, (s * .21, .08, 0), (.055, .05, .77), b=0) for s in (1, -1)]
def rt_loco(k):
    """Dampflok: dicker grüner Kessel, Messingringe, Trichterschlot, rotes Dach, Kuhfänger"""
    k.ao = .35; radpaar(k, 'wheel0', .2, .19, -.42, .185, ROT, 11, 6); radpaar(k, 'wheel1', .2, .19, -.02, .185, ROT, 11, 6); radpaar(k, 'wheel2', .2, .12, .5, .115, ROT, 11, 6); k.box(STAHL, (0, .2, 0), (.34, .1, 1.5), b=0); k.box(ROT, (0, .27, .04), (.58, .055, 1.44), b=.01)
    with k.at((0, .52, 0), 0, 1, PI / 2): dreh(k, [GRUEN, MES, GRUEN, MES, GRUEN, MES, STAHL, STAHL, MES], [(.22, -.32), (.22, -.1), (.232, -.09), (.232, -.05), (.22, -.04), (.22, .22), (.232, .23), (.232, .27), (.22, .28), (.22, .54), (.232, .55), (.232, .72), (.16, .76), (.05, .77), (0, .79)][:10], 12); dreh(k, [STAHL, STAHL, 0x59626d, MES], [(.235, .54), (.235, .72), (.17, .755), (.05, .765), (0, .8)], 12)
    dreh(k, [STAHL, STAHL, ROT, MES, MES], [(.075, .68), (.07, .86), (.15, 1.0), (.155, 1.06), (.1, 1.1)], 10, p=(0, 0, .56)); flach_oben(k, KOHLE, (0, 1.095, .56), .1, 8); dreh(k, MES, [(.1, .7), (.095, .8), (.06, .87), (0, .89)], 9, p=(0, 0, .22)); dreh(k, [STAHL, MES], [(.07, .7), (.065, .79), (.0, .81)], 8, p=(0, 0, -.06))
    k.box(GRUEN, (0, .3, -.54), (.56, .34, .44), b=.015); [k.box(GRUEN2, (s * .25, .62, z), (.06, .36, .06), b=0) for s in (1, -1) for z in (-.34, -.73)]; k.box(GRUEN, (0, .63, -.33), (.52, .33, .04), b=0); [k.box(0xffdf9a, (s * .14, .73, -.308), (.15, .15, .02), b=0, m='g') for s in (1, -1)]; [k.box(MES, (s * .276, .44, -.54), (.014, .035, .4), b=0) for s in (1, -1)]
    V = [(e * .35, .96, z) for z in (-.86, -.24) for e in (-1, 1)] + [(e * .22, 1.06, z) for z in (-.84, -.26) for e in (-1, 1)]; koerper(k, V, [(0, 1, 3, 2), (4, 5, 7, 6), (0, 1, 5, 4), (2, 3, 7, 6), (0, 2, 6, 4), (1, 3, 7, 5)], ROT); [k.box(STAHL, (s * .25, .14, .42), (.12, .15, .26), b=.01) for s in (1, -1)]; [k.beam(0xc8ced6, (s * .275, .18, .32), (s * .275, .18, -.42), .03, .04, 0) for s in (1, -1)]
    [k.beam(ROT, (i * .045, .25, .76), (i * .1, .045, .92 - abs(i) * .04), .035, .03, 0) for i in range(-2, 3)]; k.box(ROT, (0, .2, .76), (.56, .09, .07), b=0); k.beam(ROT2, (-.24, .06, .84), (.24, .06, .84), .035, .035, 0); k.box(MES, (0, .74, .68), (.14, .15, .12), b=.01)
    with k.at((0, .815, .742), 0, 1, PI / 2): dreh(k, 0xffe6a0, [(.055, 0), (.0, .01)], 8, 'g')
    mann(k, (.06, .4, -.54), 0x3a6ea0, 0x2a3a58, False, .95)
def gestell(k, L): radpaar(k, 'wheel0', .2, .12, L, .115, ROT, 9, 4); radpaar(k, 'wheel1', .2, .12, -L, .115, ROT, 9, 4); k.box(STAHL, (0, .2, 0), (.32, .08, 1.18), b=0); k.beam(STAHL, (0, .23, .56), (0, .23, .72), .05, .05, 0)
def rt_tender(k): k.ao = .35; gestell(k, .33); k.box(GRUEN, (0, .26, 0), (.54, .3, 1.06), b=.02); k.box(MES, (0, .32, 0), (.55, .03, 1.07), b=0); k.box(GRUEN2, (0, .53, 0), (.57, .05, 1.1), b=.01); [k.rock(k.pick((0x2b2d33, 0x3a3d46, 0x232429)), (x, .53, z), (.17, .14 + .04 * (abs(z) < .3), .17), 6) for x in (-.13, .13) for z in (-.38, -.13, .12, .37)]; k.rock(0x34373f, (0, .6, 0), (.18, .14, .2), 6)
def rt_box(k):
    k.ao = .35; gestell(k, .36); k.box(EICHE2, (0, .25, 0), (.58, .06, 1.22), b=0); [k.box((0xc06a38, 0xac5a2e)[i % 2], (0, .3, -.497 + i * .199), (.54, .5, .19), b=.01) for i in range(6)]; [k.box(EICHE2, (e * .265, .3, z), (.04, .5, .05), b=0) for e in (1, -1) for z in (-.58, .58)]
    P = [(-.31, .79), (.31, .79), (.24, .88), (0, .92), (-.24, .88)]; koerper(k, [(x, y, z) for z in (-.62, .62) for x, y in P], [(0, 1, 2, 3, 4), (5, 6, 7, 8, 9)] + [(i, (i + 1) % 5, 5 + (i + 1) % 5, 5 + i) for i in range(5)], 0x5f7f8c)
    for s in (1, -1): k.box(CREME, (s * .272, .32, 0), (.02, .45, .38), b=0); k.beam(EICHE, (s * .287, .35, -.16), (s * .287, .74, .16), .014, .05, 0); [k.box(EICHE, (s * .285, y, 0), (.016, .045, .38), b=0) for y in (.32, .725)]; k.box(STAHL, (s * .275, .775, 0), (.02, .03, .8), b=0)
def rt_flat(k):
    k.ao = .35; gestell(k, .36); k.box(EICHE2, (0, .25, 0), (.56, .06, 1.2), b=0); [k.box(EICHE, (s * .265, .3, 0), (.03, .11, 1.2), b=0) for s in (1, -1)]; [k.box(STAHL, (s * .268, .27, z), (.035, .26, .05), b=0) for s in (1, -1) for z in (-.5, -.15, .2, .55)]
    for x, y in ((-.17, .385), (0, .385), (.17, .385), (-.085, .53), (.085, .53)):
        with k.at((x, y, -.54), 0, 1, PI / 2): dreh(k, [0xd9b27c, 0x7a5230, 0xd9b27c], [(0, 0), (.082, .0), (.082, .62), (0, .62)], 7)
    kiste(k, (-.12, .3, .3), .25, .08); kiste(k, (.14, .3, .24), .22, -.1, 0xd09a50); sack(k, (.12, .3, .47), .8); k.ball(0xf0b83a, (-.13, .6, .3), .07, 0)
def rumpf(k, L, B, H, tief, farben, deck=.28, rand=0x6b4426, n=10, hinten=.7, hoch=.2):
    """Schiffsrumpf entlang z: außen Lagen in farben (oben zuerst), Deck aus Planken, dicke Reling"""
    br = lambda u: B * (1 - .97 * max(0, u) ** 2.8) * (1 - (1 - hinten) * max(0, -u) ** 3); oben_ = lambda u: H + hoch * abs(u) ** 2.4; m = len(farben); unten = lambda u: -tief + tief * .75 * max(0, u) ** 3
    P = lambda s, i, j: (lambda u, f: (s * br(u) * (1 - .55 * f ** 1.8), oben_(u) + (unten(u) - oben_(u)) * f, u * L / 2 + (.12 * (1 - f) if u > .99 else 0)))(-1 + 2 * i / n, j / m)
    for s in (1, -1):
        V = [P(s, i, j) for i in range(n + 1) for j in range(m + 1)]; q = lambda i, j: i * (m + 1) + j; faces(k, V, [(q(i, j), q(i, j + 1), q(i + 1, j + 1), q(i + 1, j))[::-s] for i in range(n) for j in range(m)], [tint(farben[j], .97 + .06 * (i % 2)) for i in range(n) for j in range(m)]); W = [(x * .88, y, z) for x, y, z in (P(s, i, 0) for i in range(n + 1))] + [(P(s, i, 0)[0] * .88, deck, P(s, i, 0)[2]) for i in range(n + 1)]; faces(k, W, [(i, i + 1, n + 2 + i, n + 1 + i)[::-s] for i in range(n)], [tint(0x8a5f38, .8)] * n); [k.beam(rand, (a[0] * .95, a[1], a[2]), (b[0] * .95, b[1], b[2]), .09, .08, 0) for a, b in ((P(s, i, 0), P(s, i + 1, 0)) for i in range(n))]
    R = [P(1, i, 0) for i in range(n + 1)]; faces(k, [(s * x * .9, deck, z) for x, y, z in R for s in (1, -1)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n)], [tint(0xb98a54, .95 + .1 * (i % 2)) for i in range(n)]); H_ = [P(1, 0, j) for j in range(m + 1)]; faces(k, [(s * x, y, z) for x, y, z in H_ for s in (1, -1)], [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2)[::-1] for j in range(m)], [tint(farben[j], .9) for j in range(m)]); k.beam(rand, (-R[0][0], R[0][1], R[0][2]), (R[0][0], R[0][1], R[0][2]), .09, .08, 0)
    K = [P(1, n, j) for j in range(m + 1)]; [k.beam(rand, (0, a[1], a[2] + .02), (0, b[1], b[2] + .02), .1, .1, 0) for a, b in zip(K, K[1:])]; return br, oben_
def rt_ship(k):
    """Handelssegler: runder Holzrumpf mit grünem Streifen, großes helles Segel mit Goldstern"""
    k.cull = False; rumpf(k, 3.4, .64, .5, .3, (GRUEN, 0xa8703e, 0x8a5a32, 0x6b4426)); k.beam(EICHE2, (0, .66, 1.72), (0, .95, 1.74), .1, .1, 0); knauf(k, MES, (0, 1.0, 1.74), .1); k.box(0xa8703e, (0, .28, -1.28), (.92, .24, .6), b=.02); k.beam(EICHE2, (0, .5, -1.68), (.03, .86, -1.4), .05, .05, 0); k.box(EICHE3, (0, -.28, -1.76), (.07, .8, .16), b=0); mann(k, (-.05, .52, -1.26), ROT, 0xe0a83c, False, 1.15)
    with k.part('mast', (0, .28, .1)):
        k.cyl(EICHE, (0, 0, 0), .07, 2.25, 7, .7); n = 5; V = [(-.72 + 1.44 * i / n, y - .08 * (j == 4) * (1 - abs(2 * i / n - 1)), .08 + .34 * math.sin(j / 4 * PI * .85) * (1 - .35 * abs(2 * i / n - 1) ** 2)) for j, y in enumerate((1.98, 1.64, 1.3, .96, .6)) for i in range(n + 1)]; F = [(j * 6 + i, (j + 1) * 6 + i, (j + 1) * 6 + i + 1, j * 6 + i + 1) for j in range(4) for i in range(n)]; C = [rgb(ROT) if j == 3 else tint(CREME, 1. if i % 2 else .95) for j in range(4) for i in range(n)]; faces(k, V, F, C); faces(k, [(x, y, z - .012) for x, y, z in V], [f[::-1] for f in F], [[v * .9 for v in c[:3]] if not isinstance(c, int) else c for c in C]); k.cyl(EICHE2, (-.8, 1.99, .07), .045, 1.6, 6, 1, (0, 0, -PI / 2)); sternchen(k, (0, 1.38, .47), .3, d=.03); zwei(k, [(0, 2.3, 0), (0, 2.08, 0), (-.03, 2.19, -.55)], ROT); [k.beam(ROPE, (0, 2.0, 0), (e * .56, .26, z), .02, .02, 0) for e in (1, -1) for z in (-.4,)]; knauf(k, MES, (0, 2.28, 0), .08)
    kiste(k, (-.24, .28, .66), .32, .1); kiste(k, (.18, .28, .72), .27, -.2, 0xd09a50); fass(k, (.24, .28, -.42), .95); fass(k, (-.06, .28, -.58), .85); sack(k, (-.28, .28, -.36), .95); sack(k, (-.04, .28, 1.05), .9)
def rt_steam(k):
    """Raddampfer: cremeweiß und rot, Radkästen mit Strahlen, hoher Schornstein (Teil mast)"""
    k.cull = False; rumpf(k, 3.75, .62, .46, .32, (CREME, 0x3c5a70, 0x3c5a70, ROT2), .32, 0x3c5a70, hoch=.16); X = .6
    for s in (1, -1):
        with k.part(f'wheel{0 if s > 0 else 1}', (s * .75, .18, -.1)):
            for a in [i / 8 * TAU for i in range(8)]: k.box(ROT, (0, math.cos(a) * .38 - .05, math.sin(a) * .38), (.24, .12, .045), (a, 0, 0), b=0); k.beam(STAHL, (0, 0, 0), (0, math.cos(a) * .42, math.sin(a) * .42), .04, .04, 0)
            k.cyl(MES, (-.14, 0, 0), .07, .28, 7, 1, (0, 0, -PI / 2))
        m = 8; A = lambda q, r, x: (s * x, .22 + math.sin(q) * r, -.1 + math.cos(q) * r); faces(k, [A(PI * i / m, .5, x) for i in range(m + 1) for x in (X - .02, X + .31)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2)[::s] for i in range(m)], [rgb(GRUEN)] * m); faces(k, [A(PI * i / m, r, X + .31) for i in range(m + 1) for r in (.5, .2)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2)[::s] for i in range(m)], [rgb(CREME if i % 2 else ROT) for i in range(m)]); [k.beam(MES, A(PI * i / m, .5, X + .31), A(PI * (i + 1) / m, .5, X + .31), .05, .05, 0) for i in range(m)]; k.cyl(MES, (s * (X + .3) - .015, .22, -.1), .13, .03, 8, 1, (0, 0, -PI / 2))
    k.box(CREME, (0, .32, -.52), (.76, .36, 1.12), b=.02); k.box(ROT, (0, .67, -.52), (.88, .07, 1.24), b=.02); [(k.box(EICHE2, (s * .383, .41, z), (.02, .2, .21), b=0), k.box(0xffdf9a, (s * .392, .435, z), (.015, .15, .16), b=0, m='g')) for s in (1, -1) for z in (-.92, -.64, -.36)]; k.box(CREME, (0, .74, -.14), (.48, .28, .36), b=.015); [k.box(0x2f4a5c, (x, .83, .045), (.12, .13, .02), b=0) for x in (-.15, 0, .15)]; k.box(ROT, (0, 1.01, -.14), (.6, .06, .5), b=.015)
    with k.part('mast', (0, .7, -.62)): dreh(k, [STAHL, MES, ROT, MES, STAHL, STAHL], [(.15, 0), (.135, .42), (.15, .43), (.15, .48), (.135, .49), (.13, .66), (.15, .67), (.15, .72), (.13, .73), (.12, .84), (.17, .87), (.17, .92)], 10) if False else dreh(k, [STAHL, MES, ROT, MES, STAHL, STAHL], [(.15, 0), (.135, .44), (.15, .48), (.13, .68), (.15, .72), (.12, .84), (.17, .92)], 10); flach_oben(k, KOHLE, (0, .912, 0), .15, 8)
    kiste(k, (-.2, .32, .66), .32, .1); kiste(k, (.17, .32, .6), .28, -.2, 0xd09a50); kiste(k, (-.16, .32, 1.04), .25, .4); fass(k, (.2, .32, 1.0), .9); sack(k, (.02, .32, 1.32), .9); mann(k, (.0, .32, .28), 0x2f4a78, 0x24344e, False, 1.1)
for _f, _a in ((rt_team, 'glatt'),): _f.stoff = _a
for _f in (rt_coach, rt_rail, rt_loco, rt_tender, rt_box, rt_flat, rt_ship, rt_steam): _f.stoff = None
ALLE = {n: f for n, f in globals().items() if n.startswith('rt_')}
