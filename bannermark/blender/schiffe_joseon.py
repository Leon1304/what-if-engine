# Schiffe von Volk 21 Joseon (Gruppe m21) aus dem Baukasten schiffe.py: Schildkrötenschiff (u_war_v21), Joun-Frachter (u_cog_v21, u_troop_v21).
# Das Panzerdach trägt in der Mitte einen Laufsteg auf Höhe .72: dort steht die Besatzung aus js/ships.js (HULL[21]).
from schiffe import *
from joseon import stern21, HOLZ, HOLZ2, HELL, ROT, GRUN, BLAU, GELB
EISD, EISH = 0x474f55, 0x5d666d
def drache(k, p, s=1.):
    """Drachenkopf am Bug (+z): Hals, Schnauze mit offenem Maul und Glut, Hörner, Mähne, Bart"""
    with k.at(p, 0, s):
        loft(k, GRUN, [(0, -.12, -.16, .11, .13), (0, .02, .02, .1, .12), (0, .15, .14, .1, .11), (0, .2, .28, .115, .1)], 7); k.box(GRUN, (0, .19, .42), (.17, .07, .28), (-.06, 0, 0), b=.012); k.box(0x276a54, (0, .08, .38), (.15, .045, .24), (.28, 0, 0), b=.01); k.box(0xc23a2a, (0, .125, .36), (.12, .03, .2), (.12, 0, 0), b=0); k.ball(0xff9a3a, (0, .15, .34), .042, 0, m='g')
        for q in (1, -1):
            k.ball(GELB, (q * .075, .285, .33), .036, 0); k.box(0x1d1715, (q * .092, .275, .345), (.02, .022, .022), b=0); k.cone(0xf2ead8, (q * .06, .15, .53), .014, .055, 3, (PI, 0, 0)); k.cone(0xf2ead8, (q * .055, .1, .46), .012, .05, 3); k.tube(0xe8d8a8, [(q * .06, .28, .24), (q * .1, .4, .14), (q * .09, .5, .02)], [.022, .016, .004], 4); k.tube(GELB, [(q * .05, .215, .5), (q * .115, .2, .55), (q * .16, .16, .53), (q * .19, .2, .46)], .011, 3); k.ball(0x276a54, (q * .045, .235, .545), .024, 0)
        for i in range(5): a = -.35 + i * .28; k.cone(ROT if i % 2 else 0xe07a34, (0, .27 - i * .085, .2 - i * .085), .04, .15, 4, (-1.1 - a * .4, 0, 0))
        [k.cone(0xe07a34, (q * .085, .2 - i * .08, .16 - i * .07), .032, .12, 4, (-1.2, 0, -q * .7)) for q in (1, -1) for i in range(3)]; k.cone(0xf0e6cc, (0, .06, .47), .03, .1, 4, (2.9, 0, 0))
def u_war_v21(k):                                                       # Schildkrötenschiff: gewölbtes Panzerdach mit Dornen, Laufsteg, Drachenkopf, Geschützpforten, zwei Mattensegel, Riemen
    h = Hull(3.8, lambda u: .6 * (1 - .4 * max(0, u) ** 3.2) * (1 - .3 * max(0, -u) ** 3.2), lambda u: .3 + .05 * u * u, lambda u: -.36 + .2 * abs(u) ** 4, .38, (.2, .14)); shell(k, h, plk(0x7a5238, 0x614029), 12, 4, .22, .05, .02, strips=3, rail=HOLZ2, rh=.022, ends=(0x614029, 0x614029)); k.box(DARK, (0, -.36, -1.93), (.06, .75, .22), b=0)
    W = lambda z: .64 * (1 - .36 * max(0, z / 1.9) ** 3.2) * (1 - .26 * max(0, -z / 1.9) ** 3.2); Z = [-1.78 + i * 3.56 / 10 for i in range(11)]
    for s in (1, -1):                                                   # Bordwand mit Pforten, jede zweite Tafel in Spielerfarbe
        for i in range(10):
            a, b = Z[i], Z[i + 1]; t = i % 2; two(k, [(s * W(a), .3, a), (s * W(b), .3, b), (s * W(b), .52, b), (s * W(a), .52, a)], [(0, 1, 2, 3)], T if t else HOLZ, 't' if t else 'v')
            m = (a + b) / 2; x = W(m); k.box(HOLZ2, (s * W(b), .3, b), (.045, .23, .035), b=0)
            if not t: k.box(0x15100e, (s * (x + .004), .36, m), (.016, .11, .13), b=0); k.rod(IRON, (s * (x - .02), .412, m), (s * (x + .13), .418, m), .032, 6, .85)
            two(k, [(s * (x + .012), .365, m - .07), (s * (x + .012), .365, m + .07), (s * (x + .012), .47, m + .07), (s * (x + .012), .47, m - .07)], [(0, 1, 2, 3)], CREAM) if t else None
        pipe(k, HOLZ2, [(s * W(z) * 1.015, .3, z) for z in Z], .026, 4)
    for q, z in ((1, 1.78), (-1, -1.78)): x = W(z); two(k, [(-x, .24, z), (x, .24, z), (x, .52, z), (-x, .52, z)], [(0, 1, 2, 3)], HOLZ); k.box(T, (0, .33, z + q * .008), (x * 1.1, .13, .02), b=0, m='t'); two(k, [(-x, .52, z), (x, .52, z), (.17, .7, z), (-.17, .7, z)], [(0, 1, 2, 3)], ROT)
    P = lambda z, j: [(W(z) + .05, .5), (W(z) * .72, .635), (.17, .705)][j]
    for s in (1, -1):                                                   # Panzerplatten in zwei Reihen, versetzte Dornen
        for i in range(10):
            a, b = Z[i], Z[i + 1]
            for j in range(2): (x0, y0), (x1, y1), (x2, y2), (x3, y3) = P(a, j), P(b, j), P(b, j + 1), P(a, j + 1); two(k, [(s * x0, y0, a), (s * x1, y1, b), (s * x2, y2, b), (s * x3, y3, a)], [(0, 1, 2, 3)], tint(EISD if (i + j) % 2 else EISH, 1 + (i * .37 % 1 - .5) * .12))
            for j, o in ((0, .5), (1, .25), (1, .75)): z = a + (b - a) * o; (x0, y0), (x1, y1) = P(z, j), P(z, j + 1); f = .55; k.cone(0xb9c1c7, (s * (x0 + (x1 - x0) * f), y0 + (y1 - y0) * f - .012, z), .02, .11, 3, (0, 0, -s * (.55 - .25 * j)))
        pipe(k, GELB, [(s * P(z, 0)[0], P(z, 0)[1], z) for z in Z], .016, 4)
    for i in range(13): k.box(mix(HELL, HOLZ, i * .37 % 1), (0, .69, -1.66 + i * .277), (.36, .03, .262), b=0)
    drache(k, (0, .5, 1.84), 1.3); k.tube(GRUN, [(0, .5, -1.8), (0, .66, -2.02), (0, .9, -2.08), (0, 1.02, -1.96)], [.09, .07, .05, .012], 5); [k.cone(ROT, (0, y, z), .03, .1, 4, (-1.2, 0, 0)) for y, z in ((.7, -2.05), (.88, -2.1))]
    for x in (1, -1): k.rod(HOLZ, (x * .42, .5, -1.68), (x * .42, 1.5, -1.68), .014, 4); two(k, [(x * .42, 1.47, -1.69), (x * .42, 1.47, -2.0), (x * .42, 1.28, -2.06), (x * .42, 1.12, -1.94), (x * .42, 1.08, -1.69)], [(0, 1, 2, 3, 4)], T, 't')
    riemen(k, .56, .2, 9, -1.3, .32, HELL, l=.55, lo=-.18); mast_(k, lambda k: (dschunke(k, 0, 1.75, 1.0, 5, .72, (0xe9dcb8, 'v'), (T, 't'), .35, r=.045), dschunke(k, -1.35, 1.35, .72, 4, .72, (T, 't'), (0xe9dcb8, 'v'), .35, r=.036)), .68, .75)
ALL = {'u_war_v21': lift(u_war_v21)} | {f'u_{t}_v21': lift(fracht('dschunke', t == 'troop', 0xa87648, 0x8a5c36, zwei(GRUN), 21)) for t in ('cog', 'troop')}
