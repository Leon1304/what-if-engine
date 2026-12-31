# Schiffe von Volk 54 Khmer (Gruppe m54) aus dem Baukasten schiffe.py, nach den Schlachtreliefs am Bayon: die Drachenkopfbarke, sehr schlank, mit vergoldetem Drachenkopf am hohen Bug, aufgebogenem Heck, zwei Reihen
# Paddeln und Baldachin (u_war_v54, mast = Standarte); die Reisbarke, ein breiter Flusskahn mit Mattendach, Mattensegel, Reis, Fischkörben und Tempelsteinen (u_cog_v54); die Große Reisbarke (u_troop_v54). y = 0 ist die Wasserlinie.
from schiffe import *
import khmer as P
from khmer import TEK, TEK2, TEKD, GOL, GOL2, SST, SST2, SST3, bx, lat, mt
from volk_khmer import SWE, SWE2, KREM, RATT, RATT2
from mathutils import Vector
MAT, MAT2 = 0xc4a968, 0xa98c4e
def paddel(k, h, L, reihen):
    """Doppelte Paddelreihe je Seite in einem Teil: reihen = (Höhe am Bord, Anzahl, z der ersten, Abstand, Länge nach außen, Tiefe, Farbe)"""
    Z = [r[2] + i * r[3] for r in reihen for i in range(r[1])]; zm = sum(Z) / len(Z); y0 = reihen[0][0]; x0 = h.x(zm / L * 2, y0)
    for s in (1, -1):
        with k.part('oarL' if s > 0 else 'oarR', (s * x0, y0, zm)):
            for y, n, z0, d, l, lo, c in reihen:
                for i in range(n):
                    z = z0 + i * d; x = h.x(z / L * 2, min(y, h.top(z / L * 2) - .01)); A, B = Vector((s * (x - x0 - .13), y - y0 + .1, z - zm)), Vector((s * (x - x0 + l), lo, z - zm)); r = (B - A).normalized(); e = Vector((-r.y, r.x, 0)) * .2 + Vector((0, 0, .98)); a, m, b = B - r * .03, B + r * .1, B + r * .24
                    k.rod(TEK2, A, B, .014, 4); two(k, [a - e * .02, a + e * .02, m + e * .052, b, m - e * .052], [(0, 1, 2, 3, 4)], c, mt(c))
def drache(k, p, s=1.):
    """Vergoldeter Drachenkopf am Bug: geschwungener Hals mit Schuppenkamm, offener Rachen, Hörner, Bart, Auge"""
    with k.at(p, 0, s):
        N = [(0, -.3, -.16), (0, -.06, .02), (0, .2, .1), (0, .46, .05), (0, .66, .04), (0, .77, .15)]; k.tube(GOL, N, [.085, .1, .092, .08, .078, .07], 7)
        for i, (a, b) in enumerate(zip(N[1:-1], N[2:])):
            a, b = Vector(a), Vector(b); m = (a + b) / 2; back = Vector((0, .35, -1)).normalized() * .19; two(k, [a + back * .42, b + back * .42, m + back + Vector((0, .07, 0))], [(0, 1, 2)], T if i % 2 == 0 else SWE, mt(T) if i % 2 == 0 else 'v')
        for y, z in ((.1, .075), (.34, .078)): k.cyl(T, (0, y, z), .104, .05, 7, 1, (.05, 0, 0), m='t')
        k.add([(-.085, .72, .1), (.085, .72, .1), (.07, .9, .12), (-.07, .9, .12), (-.05, .78, .44), (.05, .78, .44), (.035, .86, .44), (-.035, .86, .44)], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7), (3, 2, 1, 0)], GOL)      # Oberkiefer
        k.add([(-.07, .66, .12), (.07, .66, .12), (.06, .72, .12), (-.06, .72, .12), (-.035, .62, .37), (.035, .62, .37), (.03, .66, .38), (-.03, .66, .38)], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7), (3, 2, 1, 0)], GOL2); bx(k, SWE, (0, .69, .24), (.05, .02, .24), (-.15, 0, 0))
        [k.cone(0xf4eedc, (e * .036, .79, z), .014, -.06, 4) for e in (1, -1) for z in (.4, .3)]; k.cone(GOL, (0, .84, .42), .03, .12, 5, (.5, 0, 0))
        for e in (1, -1): k.ball(0xf4eedc, (e * .072, .85, .2), .027, 0); k.ball(0x17120f, (e * .088, .853, .212), .015, 0); k.tube(GOL2, [(e * .05, .9, .13), (e * .1, 1.0, .02), (e * .09, 1.12, -.03)], [.022, .017, .006], 4); two(k, [(e * .075, .84, .08), (e * .19, .95, -.06), (e * .16, .8, -.08), (e * .075, .72, .05)], [(0, 1, 2, 3)], T, 't')
        k.cone(GOL, (0, .89, .15), .05, .2, 5, (-.25, 0, 0)); two(k, [(0, .64, .3), (0, .5, .33), (0, .62, .16)], [(0, 1, 2)], SWE)
def heck54(k, p, s=1.):
    """Aufgebogenes Heck: schlanker, geschuppter Schwanz mit Flammenblatt"""
    with k.at(p, 0, s):
        N = [(0, -.28, .14), (0, -.02, -.04), (0, .28, -.16), (0, .58, -.17), (0, .84, -.07)]; k.tube(GOL, N, [.08, .085, .07, .055, .03], 6); two(k, [(0, .76, -.12), (0, .96, -.17), (0, 1.22, .06), (0, .98, .05), (0, .84, -.02)], [(0, 1, 2, 3, 4)], T, 't')
        [k.cyl(T, (0, y, z), r, .05, 6, 1, (-a, 0, 0), m='t') for y, z, r, a in ((.1, -.1, .09, .38), (.4, -.18, .076, .1))]; [two(k, [(0, y, z), (0, y + .2, z + .03), (0, y + .2, z - .12)], [(0, 1, 2)], GOL2) for y, z in ((.12, -.17), (.36, -.22))]
def bemalt(k, h, U, y, r=.05, c=GOL):
    """Goldene Lotusrauten auf dem Farbband der Bordwand"""
    for s in (1, -1):
        for u in U: O = lambda a, b: h.q(u + a, h.top(u) - y + b, .03, s); fq(k, [O(-r * .55, 0), O(0, r), O(r * .55, 0), O(0, -r)], (s, 0, 0), c, jit=0)
def standarte(k, z, H, l=.95, w=.3):
    """Standarte: Stange mit Lotusknospe und langem Tuch am Querarm, das nach hinten weht, darüber ein kleiner Ehrenschirm"""
    k.rod(TEKD, (0, 0, z), (0, H, z), .028, 6, .75); lat(k, [(.03, 0), (.055, .05), (.03, .12), (0, .2)], GOL, 6, (0, H - .01, z)); y = H - .34; lat(k, [(.19, y + .13), (.19, y + .165), (.05, y + .25)], [GOL, T], 8, (0, 0, z), cap=False); k.add([(math.sin(i / 8 * TAU) * .188, y + .131, z + math.cos(i / 8 * TAU) * .188) for i in range(8)], [tuple(range(8))[::-1]], SWE)
    k.rod(GOL, (0, y, z + .05), (0, y, z - w - .12), .014, 4); f = lambda u, v, o=0.: (.05 * math.sin(v * 5) + o, y - .01 - l * v, z - .07 - w * u - .1 * v); V = (0, .33, .7)
    [two(k, [f(0, a), f(1, a), f(1, b), f(0, b)], [(0, 1, 2, 3)], T, 't') for a, b in zip(V, V[1:])]; [two(k, [f(a, .7), f(b, .7), f((a + b) / 2, .7 + q)], [(0, 1, 2)], T, 't') for a, b, q in ((0, .34, .24), (.33, .67, .32), (.66, 1, .24))]
    for e in (1, -1): [k.add([f(0, v, e * .012), f(1, v, e * .012), f(1, v + .05, e * .012), f(0, v + .05, e * .012)], [(0, 1, 2, 3)[::e]], GOL, jit=0) for v in (.04, .6)]; k.add([f(.5, .2, e * .03), f(.15, .33, e * .03), f(.5, .46, e * .03), f(.85, .33, e * .03)], [(0, 1, 2, 3)[::e]], GOL, jit=0)
def mattendach54(k, z0, z1, w, y, h, m=4, n=6, streif=(1,)):
    """Rundes Mattendach auf Pfosten mit Reifen, vorn und hinten offen"""
    g = lambda i, z, o=0.: (-math.cos(i / n * PI) * (w + o), y + math.sin(i / n * PI) * (h + o), z)
    for j in range(m): a, b = z0 + (z1 - z0) * j / m, z0 + (z1 - z0) * (j + 1) / m; c = T if j in streif else (MAT, 0xb89b5a)[j % 2]; two(k, [g(i, z) for z in (a, b) for i in range(n + 1)], [(i, i + 1, i + n + 2, i + n + 1) for i in range(n)], c, mt(c))
    [k.tube(MAT2, [g(i, z, .01) for i in range(n + 1)], .022, 4) for z in (z0, (z0 + z1) / 2, z1)]
def mattensegel(k, z, H, w, y0, h, ry=.5, n=5):
    """Hohes Mattensegel der Flusskähne: Palmblattmatten zwischen Bambuslatten, zwei Bahnen in Spielerfarbe"""
    k.rod(TEK2, (0, 0, z), (0, H, z), .042, 7, .65)
    with k.at((0, 0, z + .05), ry):
        S = lambda i, u: (w * (u - .42) * (1 - .06 * i / n), y0 + h * i / n + .1 * u * i / n, .06 + .16 * math.sin(PI * u))
        for i in range(n): c = T if i in (1, n - 1) else MAT; [two(k, [S(i, j / 4), S(i, (j + 1) / 4), S(i + 1, (j + 1) / 4), S(i + 1, j / 4)], [(0, 1, 2, 3)], tint(c, (1, .94)[j % 2]), mt(c)) for j in range(4)]
        [k.tube(BAMB, [S(i, j / 4) for j in range(5)], .016, 4) for i in range(n + 1)]
    k.ball(GOL, (0, H + .02, z), .05, 0); [ropeline(k, [(0, H * .95, z), (q * .45, .08, z - .3)], .009) for q in (1, -1)]
def fischkorb(k, p, s=1.):
    with k.at(p, 0, s): lat(k, [(.12, 0), (.17, .12), (.15, .2)], [RATT2, RATT], 8, cap=0x6d7c86); [fishy_(k, (x, .21, z), a) for x, z, a in ((-.05, .02, .4), (.05, -.02, 2.2), (0, .06, 1.2))]
def fishy_(k, p, a): two(k, [(p[0] + math.sin(a) * .1, p[1], p[2] + math.cos(a) * .1), (p[0] + math.cos(a) * .035, p[1] + .025, p[2] - math.sin(a) * .035), (p[0] - math.sin(a) * .1, p[1] + .01, p[2] - math.cos(a) * .1), (p[0] - math.cos(a) * .035, p[1] + .02, p[2] + math.sin(a) * .035)], [(0, 1, 2, 3)], 0xaebfc8)
def quader(k, p, ry=0, s=1.):
    """Tempelsteine: behauene Sandsteinblöcke mit Hebelöchern"""
    with k.at(p, ry, s): bx(k, SST, (0, 0, -.13), (.34, .17, .22)); bx(k, SST2, (0, 0, .12), (.34, .17, .22)); bx(k, SST3, (.01, .17, -.01), (.32, .16, .22), (0, .06, 0)); [k.box(0x5e4c3c, (x, .328, -.01), (.03, .006, .03), b=0) for x in (-.08, .1)]
def saecke(k, p, s=1.):
    with k.at(p, 0, s): [k.ball(c, (x, y, z), (.13, .1, .09), 0) for x, y, z, c in ((0, .08, 0, 0xd9c48e), (.02, .08, .19, 0xcbb37a), (.01, .22, .1, 0xe2cf9e))]; [k.cyl(T, (x, y - .02, z), .075, .035, 6, 1, m='t') for x, y, z in ((.01, .325, .1),)]
def teak(j, i): return ((T, 't') if j == 0 else ((GOL, 'v') if j == 1 and i % 2 else (mix(TEK, TEK2, (j * .45 + i * .19) % 1), 'v')))
def u_war_v54(k):                                                       # Drachenkopfbarke
    L = 4.4; h = rumpf(k, L, .46, .42, .42, .46, -.3, (.3, .3), lambda j, i: (T, 't') if j == 0 else ((SWE, 'v') if j == 1 else (mix(TEK, TEKD, (j * .45 + i * .19) % 1), 'v')), deck=.25, n=16, e=2.3, strips=3, rail=GOL, ends=(TEK2, TEK2), full=.5, pb=2.6)
    dais(k, h, (.5, .64, .8), .41, .25, (CUT, WOOD2), SWE); dais(k, h, (-.92, -.76, -.55), .5, .25, (CUT, WOOD2), SWE); bemalt(k, h, [-.6 + i * .2 for i in range(7)], .1, .05)
    y, z = bug(h)[1:]; drache(k, (0, y - .02, z - .02), 1.0); y, z = bug(h, -1)[1:]; heck54(k, (0, y - .02, z + .02), 1.0)
    [k.rod(GOL, (e * .24, .25, z), (e * .24, .86, z), .02, 5) for e in (1, -1) for z in (-.86, -.4, .06)]; [k.beam(TEKD, (e * .24, .86, -.9), (e * .24, .86, .1), .035, .04, 0) for e in (1, -1)]      # Baldachin mit Ziegeldach
    q = .48
    with k.at((0, .9, -.4), PI / 2, q): P.kdach(k, (0, 0, 0), .86 / q, .5 / q, .42 / q, .09 / q, 0, P.TON, 4, 1, gt=.1 / q, seg=.6, dst=.13)
    [two(k, [(e * .262, .9, z), (e * .262, .9, z + .235), (e * .262, .77, z + .118)], [(0, 1, 2)], T if i % 2 == 0 else KREM, mt(T) if i % 2 == 0 else 'v') for e in (1, -1) for i, z in enumerate((-.87, -.635, -.4, -.165))]
    bx(k, TEK2, (0, .25, -.4), (.3, .1, .5)); bx(k, SWE, (0, .35, -.4), (.26, .035, .44)); [bx(k, TEK2, (0, .33, zz), (h.x(zz / L * 2, .33) * 2 - .1, .03, .1)) for zz in (.86,)]
    with k.at((.17, .25, .74)): [k.rod(TEKD, (a * .07, 0, b * .07), (a * .05, .1, b * .05), .012, 4) for a in (1, -1) for b in (1, -1)]; lat(k, [(.08, .08), (.105, .15), (.08, .23)], [T, SWE], 8, cap=KREM)      # Taktgeber: Trommel
    paddel(k, h, L, ((.36, 10, -1.16, .25, .66, -.2, GOL), (.43, 10, -1.035, .25, .44, -.12, T))); P.schirm(k, (-.19, .5, -1.26), .95, .2, 2, -.08)
    mast_(k, lambda k: standarte(k, .46, 2.2), .25, .46)
def u_cog_v54(k):                                                       # Reisbarke
    L, D = 3.96, .32; h = rumpf(k, L, .8, .5, .24, .32, -.3, (.26, .22), teak, deck=D, n=16, e=2.5, strips=4, rail=RATT2, ends=(TEK2, TEK2), full=.7, pb=2.6); stem(k, h, 1, TEKD, .06, .3, curl=.1); stem(k, h, -1, TEKD, .06, .3, curl=.08); y, z = bug(h)[1:]; P.knospe(k, (0, y + .26, z + .1), .07, .22, GOL)
    W = .52; [bx(k, TEK, (s * W, D, -1.0), (.04, .26, 1.16)) for s in (1, -1)]; [k.rod(TEKD, (s * W, D, zz), (s * W, D + .32, zz), .024, 5) for s in (1, -1) for zz in (-1.47, -1.0, -.42)]; mattendach54(k, -1.52, -.36, W + .03, D + .3, .42, 4, 6, (1, 2)); saecke(k, (-.22, D, -.72), .95); saecke(k, (.2, D, -.86), .95); bx(k, TEK2, (0, D, -1.2), (.7, .12, .3))
    quader(k, (.38, D, .12), .1, .95); saecke(k, (-.44, D, -.08), 1.0); saecke(k, (-.42, D, .36), .9); fischkorb(k, (.44, D, .52), .9); P.krug44(k, (.5, D, -.2), .7)
    paddel(k, h, L, ((D + .1, 3, -.15, .48, .62, -.38, T),)); k.rod(TEK2, (.12, .62, -1.72), (.22, -.36, -2.36), .024, 5); two(k, [(.2, -.16, -2.18), (.24, -.12, -2.36), (.26, -.5, -2.56), (.21, -.52, -2.34)], [(0, 1, 2, 3)], TEK)
    def m(k): mattensegel(k, .1, 2.4, 1.5, .82, 1.4, .5); pennon(k, (0, 2.34, .1), .5, .16, 'swallow')
    mast_(k, m, D, .1)
def u_troop_v54(k):                                                     # Große Reisbarke
    L, D = 5.5, .5; h = rumpf(k, L, 1.02, .72, .34, .42, -.34, (.3, .28), teak, deck=D, n=20, e=2.5, strips=5, rail=GOL, ends=(TEK2, TEK2), full=.64, pb=2.7); stem(k, h, 1, TEKD, .075, .36, curl=.12); stem(k, h, -1, TEKD, .075, .4, curl=.1); y, z = bug(h)[1:]; P.knospe(k, (0, y + .32, z + .12), .09, .28, GOL); bemalt(k, h, [-.6 + i * .15 for i in range(9)], .1, .055)
    bx(k, TEK, (0, D, -1.75), (1.12, .56, .84)); [bx(k, TEKD, (e * .56, D, zz), (.05, .6, .05)) for e in (1, -1) for zz in (-2.17, -1.33)]; bx(k, 0x3a271c, (0, D, -1.322), (.26, .44, .012)); [(k.box(GLOW, (x, D + .18, -1.322), (.18, .2, .012), b=0, m='g'), [bx(k, TEKD, (x + a, D + .18, -1.312), (.016, .2, .012)) for a in (-.05, 0, .05)]) for x in (-.36, .36)]
    [(k.box(GLOW, (e * .562, D + .18, -1.75), (.012, .2, .3), b=0, m='g'), [bx(k, TEKD, (e * .572, D + .18, -1.75 + a), (.012, .2, .018)) for a in (-.08, 0, .08)]) for e in (1, -1)]; bx(k, 0x3a271c, (0, D + .16, -2.175), (.34, .22, .012)); bx(k, T, (0, D + .5, -1.75), (1.17, .07, .89)); P.kdach(k, (0, D + .58, -1.75), 1.06, .84, .62, .15, 0, P.TON, 5, 1, gt=.13)
    W = .56; [k.rod(TEKD, (s * W, D, zz), (s * W, D + .4, zz), .026, 5) for s in (1, -1) for zz in (-.92, -.45, .02)]; mattendach54(k, -.98, .08, W + .03, D + .38, .42, 4, 6, (1, 2)); saecke(k, (-.26, D, -.72), 1.0); saecke(k, (.22, D, -.6), 1.0); quader(k, (.0, D, -.2), .1, 1.)
    quader(k, (.6, D, .72), .05, 1.0); fischkorb(k, (-.62, D, .5), 1.0); saecke(k, (-.62, D, .82), 1.0); P.krug44(k, (-.3, D, .95), .8); [bx(k, TEK2, (0, D + .1, zz), (1.2, .04, .17)) for zz in (1.72,)]; [bx(k, TEKD, (s * .45, D, 1.72), (.06, .11, .12)) for s in (1, -1)]
    paddel(k, h, L, ((D + .12, 6, -1.0, .42, .72, -.5, T),)); k.rod(TEK2, (.16, .95, -2.34), (.3, -.4, -3.14), .03, 5); two(k, [(.27, -.16, -2.94), (.31, -.1, -3.16), (.35, -.62, -3.42), (.29, -.64, -3.12)], [(0, 1, 2, 3)], TEK); P.schirm(k, (-.45, D, -2.32), 1.35, .24, 2, -.05)
    def m(k): mattensegel(k, .28, 3.1, 1.95, 1.22, 1.72, .5); pennon(k, (0, 3.04, .28), .6, .18, 'swallow'); mattensegel(k, 1.5, 2.2, 1.0, 1.2, .9, .5, 4)
    mast_(k, m, D, .28)
ALL = {'u_war_v54': lift(u_war_v54), 'u_cog_v54': lift(u_cog_v54), 'u_troop_v54': lift(u_troop_v54)}
