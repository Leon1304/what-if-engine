# Schiffe von Volk 44 Vietnamesen (Đại Việt), Gruppe m44, aus dem Baukasten schiffe.py: Turmdschunke (u_war_v44, Lâu thuyền) mit zwei Stockwerken, Trommelsternschilden, Pfahlbündeln vom Bạch Đằng über der Reling
# und braunroten Fächersegeln · Ghe Bầu (u_cog_v44) mit rundem, geflochtenem Rumpf und Mattendach · Große Ghe Bầu (u_troop_v44) · p_pfahl: Pfahlgruppe im Wasser (y = 0 ist die Wasserlinie).
# Besatzung der Turmdschunke (js/voelker_w1.js HULL_W1): Bug .45 bei z 1.2, Wehrgang .9 bei z −.3, Heck .7 bei z −1.5; Rumpf 1,14-mal so breit wie üblich.
from schiffe import *
from schiffe_polen import riemen22
import vietnamesen as P
from mathutils import Vector
HZ, HZ2, EH, ROT, GO, BR, BA, BA2, HAR = 0x6a4430, 0x523224, 0x3e2820, 0x9a2b20, 0xe2ae3c, 0x8a3b26, 0xb7a466, 0x93824e, 0x4a3426
def kb(k, c, p, d, r=(0, 0, 0)): k.box(c, p, d, r, b=0, m=mt(c))
def faecher(k, z, H, w, y0, n=6, C=(BR, T), ry=.5, r=.046, B=.16, auf=.95):
    """Fächersegel der Ghe Bầu: Bambuslatten laufen am Mast eng, außen weit auseinander, runde Außenkante"""
    k.rod(WOOD, (0, 0, z), (0, H, z), r, 7, .6); h = H * .95 - y0
    with k.at((0, 0, z + .05), ry):
        def S(i, u):
            t = i / n; a = -.06 + auf * t; l = w * (1.02 - .34 * t * t); x0 = -w * (.3 - .12 * t); y = y0 + h * .74 * t; return (x0 + l * u * math.cos(a), y + l * u * math.sin(a) * .62, .05 + B * math.sin(PI * u) * (1 - .3 * t))
        for i in range(n): c = C[1] if i in (1, 2, n - 2) else C[0]; [two(k, [S(i, j / 4), S(i, (j + 1) / 4), S(i + 1, (j + 1) / 4), S(i + 1, j / 4)], [(0, 1, 2, 3)], tint(c, (1, .95)[j % 2]), mt(c)) for j in range(4)]
        for i in range(n + 1): pipe(k, BAMB, [S(i, j / 4) for j in range(5)], .017, 4, caps=(False, False))
    [ropeline(k, [(0, H * .95, z), (q * .42, .1, z - .35)], .009) for q in (1, -1)]
def fahne(k, p, s=.5, r=1):
    """Quadratische Fahne mit Zackenrand, weht nach hinten (−z)"""
    x, y, z = p; F = lambda u, v, o=0.: (x + .07 * (u if u < .5 else 1 - u) + o, y + s * v, z - s * u); two(k, [F(0, 0), F(.5, 0), F(.5, 1), F(0, 1)], [(0, 1, 2, 3)], T, 't'); two(k, [F(.5, 0), F(1, 0), F(1, 1), F(.5, 1)], [(0, 1, 2, 3)], T, 't')
    for a, c, o in ((.22, GO, .01), (.36, ROT, .018)): [k.add([F(u0, a, e * o), F(u1, a, e * o), F(u1, 1 - a, e * o), F(u0, 1 - a, e * o)], [(0, 1, 2, 3)[::-e]], c, jit=0) for e in (1, -1) for u0, u1 in ((a, .5), (.5, 1 - a))]
    [(two(k, [F(1, i / 3), F(1.18, (i + .5) / 3), F(1, (i + 1) / 3)], [(0, 1, 2)], GO if i % 2 else ROT), two(k, [F(i / 3, 1), F((i + 1) / 3, 1), F((i + .5) / 3, 1.16)], [(0, 1, 2)], ROT if i % 2 else GO)) for i in range(3)]
def auge44(k, h, u, y, r):
    """Schmales Schiffsauge der Küstenfischer: weiße Linse, schwarze Pupille, roter Rand"""
    for s in (1, -1):
        for q, a, c, o in ((1.18, 1.3, ROT, .022), (1., 1.25, 0xf4f0e6, .034), (.48, .6, 0x17120f, .046)): fq(k, [h.q(u + math.sin(i / 8 * TAU) * r * q * a * 1.5 / h.L, y + math.cos(i / 8 * TAU) * r * q * .72, o, s) for i in range(8)], (s, 0, 0), c, jit=0)
def flecht(c0, top=None): return lambda j, i: ((top or T), mt(top or T)) if j == 0 else (((BA, BA2)[(i + j) % 2] if j < c0 else mix(HAR, HZ2, (i * .37) % 1)), 'v')      # Flechtwerk, unten geteert
def mattendach(k, z0, z1, w, y, h, streif=2, n=6):
    """Rundes Mattendach (mui) aus Bambusgeflecht mit Reifen"""
    m = 4; g = lambda i, z, o=0.: (-math.cos(i / n * PI) * (w + o), y + math.sin(i / n * PI) * (h + o), z)
    for j in range(m): a, b = z0 + (z1 - z0) * j / m, z0 + (z1 - z0) * (j + 1) / m; c = T if j == streif else (BA, 0xc4b276)[j % 2]; two(k, [g(i, z) for z in (a, b) for i in range(n + 1)], [(i, i + 1, i + n + 2, i + n + 1) for i in range(n)], c, mt(c))
    [k.tube(BA2, [g(i, z, .01) for i in range(n + 1)], .02, 4) for z in (z0, (z0 + z1) / 2, z1)]
def buendel(k, p, ry, rz, n=5, L=.95, s=1.):
    """Pfahlbündel mit Eisenspitzen, zeigt entlang +z, mit Tauen gebunden"""
    with k.at(p, ry, s, rz):
        for i in range(n): x, y = ((i - 1) * .1, 0) if i < 3 else ((i - 3.5) * .1, .088); k.rod((HZ, 0x7d543a)[i % 2], (x, y, -L / 2), (x, y, L / 2), .046, 6); k.cone(0xb4bcc2, (x, y, L / 2 - .01), .052, .2, 6, (PI / 2, 0, 0)); k.cyl(0x6d757c, (x, y, L / 2 - .05), .051, .05, 6, 1, (PI / 2, 0, 0))
        [kb(k, ROPE, (0, -.05, z), (.305, .19, .035)) for z in (-L * .3, L * .18)]
def stern44(k, h, Z, r, y): [_stern(k, s, h, z, r, y, i) for s in (1, -1) for i, z in enumerate(Z)]
def _stern(k, s, h, z, r, y, i):
    with k.at((s * (h.x(z / h.L, y - .02) + .035), y, z), s * PI / 2, 1, -.12):
        c = (T, ROT)[i % 2]; n = 9; O = [(math.sin(a / n * TAU), math.cos(a / n * TAU)) for a in range(n)]; k.add([(a * r, b * r, 0) for a, b in O] + [(0, 0, .035)], [((a + 1) % n, a, n) for a in range(n)], c, mt(c), jit=.02); k.add([(a * r, b * r, .001) for a, b in O] + [(a * r * 1.14, b * r * 1.14, -.02) for a, b in O], [(a, (a + 1) % n, n + (a + 1) % n, n + a) for a in range(n)], BA, jit=.03); k.add([(a * r * 1.14, b * r * 1.14, -.02) for a, b in O], [tuple(range(n))], BA2)
        k.add([(math.sin(a / 12 * TAU) * r * (.62, .22)[a % 2], math.cos(a / 12 * TAU) * r * (.62, .22)[a % 2], .04) for a in range(12)], [tuple(range(12))[::-1]], GO, jit=0)
def u_war_v44(k):                                                       # Turmdschunke
    L = 4.3; h = rumpf(k, L, .57, .5, .2, .42, -.36, (.3, .24), lambda j, i: ((T, 't') if i % 3 else (GO, 'v')) if j == 0 else ((ROT, 'v') if j == 1 else (mix(HZ, HZ2, (j * .45 + i * .09) % 1), 'v')), deck=.25, n=14, e=2.7, strips=4, rail=GO, ends=(ROT, HZ2), full=.46, pb=2.8); dais(k, h, (.42, .62, .84), .45, .25, (BA, CUT), HZ); dais(k, h, (-.97, -.8, -.52), .7, .25, (BA, CUT), HZ); auge44(k, h, .8, .42, .13); y, z = bug(h)[1:]
    kb(k, DARK, (0, -.34, -2.2), (.05, .95, .24)); k.tube(GO, [(0, y - .12, z - .12), (0, y + .06, z + .06), (0, y + .26, z + .02), (0, y + .36, z + .14)], [.07, .075, .065, .06], 6); k.blob(GO, (0, y + .38, z + .26), (.075, .065, .13), 0, 0); kb(k, ROT, (0, y + .33, z + .3), (.09, .025, .17)); [k.rod(ROT, (q * .04, y + .42, z + .18), (q * .1, y + .58, z + .04), .016, 3) for q in (1, -1)]; two(k, [(0, y + .42, z + .14), (0, y + .54, z - .04), (0, y + .3, z - .08), (0, y + .06, z - .02)], [(0, 1, 2, 3)], ROT)      # Drachenbug
    X, za, zb = .43, -1.0, .32                                          # erstes Stockwerk mit Schießluken, oben Wehrgang
    kb(k, HZ, (0, .24, (za + zb) / 2), (X * 2 - .06, .62, zb - za - .06)); [k.rod(ROT, (s * X, .24, z), (s * X, .88, z), .03, 5) for s in (1, -1) for z in (za, -.56, -.12, zb)]
    for s in (1, -1): [(kb(k, DARK, (s * (X - .025), .44, z), (.03, .2, .13)), kb(k, T, (s * (X - .012), .66, z), (.03, .07, .3))) for z in (-.78, -.34, .1)]
    [kb(k, DARK, (x, .44, zb - .025), (.13, .2, .03)) for x in (-.27, .27)]; kb(k, GO, (0, .26, zb - .025), (.2, .46, .02)); kb(k, EH, (0, .27, zb - .018), (.15, .42, .02)); kb(k, T, (0, .74, zb - .02), (.8, .08, .04))
    zinnen(k, -X - .05, X + .05, za - .05, zb + .06, .9, .17, HZ, GO)
    with k.at((0, .9, -.74)):                                           # zweites Stockwerk: Pavillon mit Drachendach
        [k.rod(ROT, (x, 0, z), (x, .5, z), .025, 5) for x in (-.34, .34) for z in (-.2, .2)]; kb(k, HZ, (0, 0, 0), (.56, .48, .34)); [kb(k, GLOW, (x, .16, .172), (.13, .2, .008)) or k.box(GLOW, (x, .16, .176), (.12, .19, .008), b=0, m='g') for x in (-.17, .17)]; [kb(k, EH, (x, .16, .183), (.016, .2, .01)) for x in (-.21, -.17, -.13, .13, .17, .21)]; [kb(k, EH, (0, .16, -.175), (.4, .18, .01))]; kb(k, T, (0, .45, 0), (.72, .06, .46)); P.dv(k, (0, .46, 0), .7, .42, .44, .2, lift=.2, dao=.2, fs=.55, n=3, zier=1)
    stern44(k, h, [-.72, -.32, .08, .48], .125, .47)
    for s in (1, -1): buendel(k, (s * .5, .56, .74), s * PI / 2, -.1, 5, .8, .95); [k.rod(EH, (s * .4, .25, zz), (s * .4, .52, zz), .025, 4) for zz in (.6, .88)]      # Pfahlbündel über der Reling, Spitzen nach außen
    [k.rod((HZ, 0x7d543a)[i % 2], (-.2 + i * .1, .7, -1.68), (-.2 + i * .1, 1.3, -1.98), .038, 5) or k.cone(0xb4bcc2, (-.2 + i * .1, 1.29, -1.975), .044, .16, 5, (-.46, 0, 0)) for i in range(5)]
    for s in (1, -1): k.rod(BA2, (s * .36, .68, -1.78), (s * .4, 1.62, -1.82), .018, 4); fahne(k, (s * .4, 1.16, -1.83), .42); P.ball44(k, (s * .47, .78, -1.12), .8)
    P.trommel44(k, (-.24, .45, 1.02), .12); riemen22(k, h, L, .34, 7, -1.05, .27, .62, -.4)
    def m(k): faecher(k, .3, 2.75, 1.42, 1.02, 7, (BR, T), .5); faecher(k, 1.24, 1.95, .8, .78, 5, (BR, T), .55, .036, .1); faecher(k, -1.24, 2.0, .72, 1.12, 5, (T, BR), .45, .034, .09); k.ball(GO, (0, 2.78, .3), .05, 0); pennon(k, (0, 2.72, .3), .5, .15, 'swallow')
    mast_(k, m, .31, .05)
def u_cog_v44(k):                                                       # Ghe Bầu, rund und bauchig, Rumpf aus geteertem Geflecht
    L, D = 3.96, .32; h = rumpf(k, L, .8, .5, .26, .26, -.3, (.24, .2), flecht(4), deck=D, n=18, e=2.35, strips=5, rail=BA2, ends=(HZ, HZ), full=.72, pb=2.6); stem(k, h, 1, HZ, .07, .2); stem(k, h, -1, HZ, .07, .12); auge44(k, h, .74, .43, .12)
    mattendach(k, -1.62, -.62, .5, D + .16, .46); [kb(k, HZ, (s * .49, D, -1.12), (.03, .18, 1.0)) for s in (1, -1)]; kb(k, BA2, (0, D, -.7), (.62, .025, .1))
    [P.krug44(k, (x, D, z), s) for x, z, s in ((-.46, -.36, .85), (-.24, -.42, .7), (-.5, -.08, .7))]; P.reissack(k, (.42, D, -.28), 2, 2, 0); [korb44(k, (x, D, z), c) for x, z, c in ((.5, .3, 0xd9802e), (-.48, .3, 0x7faa48))]; kb(k, HZ2, (0, D, .1), (.2, .1, .2))
    riemen22(k, h, L, D + .1, 3, -.2, .5, .62, -D * .8); kb(k, HZ2, (0, -.3, -L / 2 - .08), (.05, .9, .22)); k.rod(BA2, (0, D + .02, -1.72), (0, 1.4, -1.8), .018, 4); fahne(k, (0, 1.0, -1.81), .36)
    def m(k): faecher(k, .1, 2.45, 1.5, .72, 7, (BR, T), PI / 2 - .5); faecher(k, 1.12, 1.7, .72, .74, 5, (T, BR), PI / 2 - .5, .034, .1); pennon(k, (0, 2.42, .1), .5, .15, 'swallow')
    mast_(k, m, D, .1)
def korb44(k, p, c, s=1.): P.korb(k, p, .95 * s, c)
def u_troop_v44(k):                                                     # Große Ghe Bầu: langes, bauchiges Truppenschiff mit Dachhaus am Heck
    L, D = 5.5, .5; h = rumpf(k, L, 1.02, .72, .32, .36, -.34, (.3, .26), flecht(4), deck=D, n=24, e=2.4, strips=5, rail=GO, ends=(HZ, HZ), full=.66, pb=2.8); stem(k, h, 1, HZ, .08, .22); stem(k, h, -1, HZ, .08, .1); auge44(k, h, .78, .66, .16)
    kb(k, HZ, (0, D, -2.02), (1.02, .56, .66)); [(kb(k, EH, (s * .515, D + .16, z), (.012, .24, .16))) for s in (1, -1) for z in (-2.18, -1.86)]; kb(k, EH, (0, D, -1.685), (.24, .44, .012)); [k.box(GLOW, (x, D + .16, -1.684), (.18, .22, .012), b=0, m='g') for x in (-.32, .32)]; [kb(k, HZ2, (x + a, D + .16, -1.676), (.016, .22, .01)) for x in (-.32, .32) for a in (-.05, 0, .05)]; kb(k, T, (0, D + .53, -2.02), (1.1, .07, .74)); P.dv(k, (0, D + .56, -2.02), 1.04, .66, .56, .22, lift=.24, dao=.24, fs=.62, n=3, zier=1)
    stern44(k, h, [-1.05, -.6, -.15, .3, .75, 1.2], .15, D + .1); [kb(k, CUT, (0, D + .1, zz), (1.35, .04, .17)) for zz in (-1.0, -.6, .45, .8)]; [kb(k, HZ2, (s * .55, D, zz), (.06, .11, .12)) for s in (1, -1) for zz in (-1.0, -.6, .45, .8)]
    buendel(k, (.72, D + .05, -.05), 0, 0, 5, .8, .8); [P.krug44(k, (-.7, D, z), .8) for z in (-.2, .1)]; riemen22(k, h, L, D + .1, 6, -1.1, .4, .7, -.42); kb(k, HZ2, (0, D, .1), (.26, .12, .26)); kb(k, HZ2, (0, -.35, -L / 2 - .12), (.07, 1.2, .26)); [(k.rod(BA2, (s * .62, D, -2.4), (s * .66, 1.75, -2.5), .02, 4), fahne(k, (s * .66, 1.24, -2.51), .44)) for s in (1, -1)]
    def m(k): faecher(k, .1, 3.15, 2.0, 1.12, 8, (BR, T), .62); faecher(k, 1.72, 2.25, 1.0, 1.12, 5, (T, BR), .62, .04, .12); faecher(k, -1.3, 2.4, 1.0, 1.2, 5, (T, BR), .55, .04, .12); k.ball(GO, (0, 3.18, .1), .06, 0); pennon(k, (0, 3.1, .1), .62, .18, 'swallow')
    mast_(k, m, D, .1)
def p_pfahl(k):
    """Fünf schräge, eisenbeschlagene Pfähle im Flussbett, Spitzen über Wasser"""
    k.ao = .3; k.aos = .3
    for x, z, dx, dz, t, c in ((0, .08, .08, .2, .32, HZ), (.32, -.02, .2, .1, .22, 0x7d543a), (-.3, .06, -.1, .2, .25, 0x7d543a), (.16, -.28, .14, .14, .14, HZ), (-.17, -.26, -.12, .12, .17, HZ2)):
        a, b = Vector((x - dx * .8, -.4, z - dz * .8)), Vector((x + dx * .6, t - .06, z + dz * .6)); d = (b - a).normalized(); k.rod(c, tuple(a), tuple(b), .058, 6, .9); k.rod(0x6d757c, tuple(b - d * .05), tuple(b + d * .01), .057, 6); k.rod(0xb4bcc2, tuple(b), tuple(b + d * .2), .055, 6, .04); q = a.lerp(b, (0 + .4) / (b.y + .4)); k.rod(0x5f7a45, tuple(q - d * .035), tuple(q + d * .03), .062, 6); w = q; k.add([(w.x + math.sin(i / 8 * TAU) * .11, .004, w.z + math.cos(i / 8 * TAU) * .11) for i in range(8)] + [(w.x + math.sin(i / 8 * TAU) * .075, .012, w.z + math.cos(i / 8 * TAU) * .075) for i in range(8)], [(i, (i + 1) % 8, 8 + (i + 1) % 8, 8 + i) for i in range(8)], 0xe4f2f0, jit=0)
    k.tube(ROPE, [(-.3, .1, .13), (.03, .02, .16), (.38, .08, .04)], .012, 4)
ALL = {'u_war_v44': lift(u_war_v44), 'u_cog_v44': lift(u_cog_v44), 'u_troop_v44': lift(u_troop_v44), 'p_pfahl': p_pfahl}
