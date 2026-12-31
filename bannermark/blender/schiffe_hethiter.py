# Schiffe von Volk 57 Hethiter (Gruppe m57) aus dem Baukasten schiffe.py: der Küstenruderer von Ura (u_war_v57), ein kurzer runder Rumpf mit Entenkopf am Bug, achtförmigen Schilden an der Reling, breitem Rahsegel mit Unterbaum und Hirsch;
# dazu das Getreideboot (u_cog_v57) und das Große Getreideschiff (u_troop_v57) mit Flechtzaun an der Reling, Vorratsgefäßen, Kornhaufen und Löwensegel. Besatzung (HULL): Bug .41 bei z 1.25, Mitte .25, Heck .5 bei z −1.35.
from schiffe import *
import hethiter as P
from hethiter import ST, HO, HO2, HOH, LEI, OCK, ROT, TON, TON2, BRZ, PU, DA, bx, fl
ZE, ZE2, NU = 0xb07c48, 0x946238, 0x5a4029
def planken(top): return lambda j, i: top(i) if j == 0 else (mix(ZE, ZE2, (j * .45 + i * .17) % 1), 'v') if j < 3 else (mix(NU, HO2, (i * .37) % 1), 'v')
def acht(k, h, z, y, s, c=T, w=.105, l=.165):
    """Achtförmiger Schild außen an der Reling"""
    R = [(.5, -1), (.88, -.86), (1, -.55), (.5, 0), (1, .55), (.88, .86), (.5, 1)]; O = R + [(-x, y_) for x, y_ in R[::-1]]; n = len(O); x = h.x(z / h.L, y - .03) + .05; ry = s * PI / 2 - .1 * z * s
    with k.at((s * x, y, z), ry): k.add([(a * w * 1.13, b * l * 1.09, .0) for a, b in O] + [(0, 0, .015)], [(i, (i + 1) % n, n) for i in range(n)], BRZ); k.add([(a * w, b * l, .012) for a, b in O] + [(0, 0, .05)], [(i, (i + 1) % n, n) for i in range(n)], c, 't' if c is T else 'v'); k.add([(a * w * 1.13, b * l * 1.09, 0) for a, b in O], [tuple(range(n))[::-1]], NU); [k.cone(BRZ, (0, e * l * .52, .026), .026, .026, 5, (PI / 2, 0, 0)) for e in (1, -1)]
def entenkopf(k, p, s=1., ry=0, c=ZE):
    """Geschnitzter Entenkopf auf geschwungenem Hals, Blick nach +z"""
    with k.at(p, ry, s): k.tube(c, [(0, -.2, -.08), (0, .02, .03), (0, .2, .02), (0, .33, -.06), (0, .44, -.05)], [.075, .07, .058, .05, .05], 6); lat(k, [(.068, .06), (.066, .11)], LEI, 6, (0, 0, .025), cap=False); k.ball(T, (0, .48, .0), (.085, .08, .105), 1, .02, m='t'); k.add([(-.045, .49, .08), (.045, .49, .08), (.05, .455, .25), (-.05, .455, .25), (-.045, .44, .08), (.045, .44, .08), (.05, .435, .25), (-.05, .435, .25)], [(3, 2, 1, 0), (4, 5, 6, 7), (0, 4, 7, 3), (2, 6, 5, 1), (3, 7, 6, 2)], OCK); [k.ball(0x1a1412, (e * .072, .505, .035), .016, 0) for e in (1, -1)]
def ruderer(k, p, c=T, haut=0xcf9668, s=.84, hut=0):
    """Sitzender Ruderer, nur Oberkörper: Hemd, Gürtel, runde Kappe oder spitzer Filzhut"""
    with k.at(p, 0, s): lat(k, [(.088, 0), (.092, .04), (.095, .1), (.072, .23), (.03, .26)], [ROT, c, c, c], 6, cap=False, m='t' if c is T else 'v'); k.ball(haut, (0, .315, .005), .058, 0); k.ball(0x2a1d16, (0, .325, -.022), .056, 0); d = LEI if c is T else T; lat(k, [(.066, .345), (.058, .39), (0, .415)] if hut == 0 else [(.068, .345), (.055, .39), (0, .5)], d, 6, cap=False, m='t' if d is T else 'v')
def steuer(k, h, s=1.):
    """Zwei Seitenruder am Heck an einem Querbalken, Blatt in Spielerfarbe"""
    u = -.8; y = h.top(u) + .03; z = h.z(u, y); x = h.x(u, y - .05) + .1 * s; k.rod(HO2, (-x - .05, y, z), (x + .05, y, z), .024 * s, 5)
    for q in (1, -1): a, b = Vector((q * x, y + .3 * s, z + .16 * s)), Vector((q * (x + .06), -.26, z - .3 * s)); k.rod(PINE, a, b, .021 * s, 5); r = (b - a).normalized(); e = Vector((0, .3, 1)).normalized() * .06 * s; two(k, [b - e - r * .26 * s, b + e - r * .26 * s, b + e * 1.4, b - e * 1.4], [(0, 1, 2, 3)], T, 't')
def segelbild(k, f, nx, ny, w, h, Q, c, ci=None, cj=None, o=.02):
    """Zeichnung auf beiden Seiten des Rahsegels: Q = Vielecke in Metern um die Segelmitte"""
    ci, cj = ci or nx / 2, cj or ny / 2
    def g(x, y): u, v = ci + x / w * nx, cj - y / h * ny; i, j = max(0, min(nx - 1, math.floor(u))), max(0, min(ny - 1, math.floor(v))); a, b = u - i, v - j; q = [f(i, j), f(i + 1, j), f(i, j + 1), f(i + 1, j + 1)]; return [q[0][n] * (1 - a) * (1 - b) + q[1][n] * a * (1 - b) + q[2][n] * (1 - a) * b + q[3][n] * a * b for n in range(3)]
    def halb(p, a, w_, s):                                                # Vieleck an der Geraden Achse a = w_ abschneiden, damit es genau auf den flachen Feldern des Tuchs liegt
        R = []
        for (P1, P2) in zip(p, p[1:] + p[:1]):
            u, v = (P1[a] - w_) * s, (P2[a] - w_) * s
            if u >= 0: R.append(P1)
            if u * v < 0: t = u / (u - v); R.append((P1[0] + (P2[0] - P1[0]) * t, P1[1] + (P2[1] - P1[1]) * t))
        return R
    for P0 in Q:
        for i in range(nx):
            for j in range(ny):
                p = list(P0)
                for a, w_, s in ((0, (i - ci) * w / nx + 1e-5, 1), (0, (i + 1 - ci) * w / nx - 1e-5, -1), (1, (cj - j) * h / ny - 1e-5, -1), (1, (cj - j - 1) * h / ny + 1e-5, 1)): p = halb(p, a, w_, s) if len(p) > 2 else []
                if len(p) < 3 or abs(sum(A[0] * B[1] - B[0] * A[1] for A, B in zip(p, p[1:] + p[:1]))) < 2e-4: continue
                P_ = [g(x, y) for x, y in p]; [fq(k, [(x, y, z + e * o) for x, y, z in P_], (0, 0, e), c, jit=0) for e in (1, -1)]
HIRSCH = [[(-.09, -.95), (.09, -.95), (.2, -.2), (-.2, -.2)], [(-.2, -.2), (.2, -.2), (.13, .12), (-.13, .12)]] + [[(e * x, y) for x, y in q] for e in (1, -1) for q in (((.19, -.12), (.52, .0), (.16, .08)), ((.03, .1), (.14, .1), (.45, .28), (.3, .5)), ((.45, .28), (.78, .3), (.6, .42), (.48, .62), (.3, .5)), ((.6, .42), (.95, .72), (.68, .66), (.48, .62)), ((.48, .62), (.68, .66), (.68, 1.05)), ((.3, .5), (.48, .62), (.3, .95)))]
LOEWE = [[(-.7, .46), (-.7, -.05), (-.28, -.12), (.42, -.02), (.92, 0), (.9, .36), (.7, .46)], [(-.5, .1), (-.88, -.5), (-.98, -.66), (-.62, -.66), (-.28, -.12)], [(-.3, -.1), (-.18, -.66), (.12, -.66), (0, -.55), (.02, -.07)], [(.42, -.02), (.42, -.3), (.24, -.55), (.24, -.66), (.6, -.66), (.72, -.2), (.8, 0)], [(.58, -.04), (.86, -.35), (.84, -.66), (1.18, -.66), (1.0, -.25), (.92, .1)], [(.8, .4), (1.12, .4), (1.04, .52), (.8, .46)], [(1.12, .4), (1.28, .72), (1.14, .7), (1.04, .52)], [(1.28, .72), (1.1, .98), (1.14, .7)]]
MAEHNE, KOPF = [[(-.34, .08), (-.2, .4), (-.3, .74), (-.58, .92), (-.9, .84), (-1.02, .56), (-.94, .14), (-.62, -.12)]], [[(-.62, .3), (-.64, .62), (-.86, .7), (-1.08, .58), (-1.3, .46), (-1.3, .28), (-1.14, .2), (-.84, .16)]]
def segel57(k, H, w, y1, y2, B, art, r, pen=True, rm=.05, seile=()):
    """Breites Rahsegel in Spielerfarbe mit heller Borte, oben Rah, unten Baum (Bronzezeit)"""
    k.rod(HO2, (0, 0, 0), (0, H, 0), rm, 7, .6); f = sheet_(k, w, w, y1, y2, .05, B, 5, 4, arch=.12, edge=LEI); yard_(k, w, y1 + .02, .05, r=.026, c=HO); pen and pennon(k, (0, H - .06, 0), .55, .17); [ropeline(k, [(0, H * .9, 0), t], .009) for t in seile]; h = y1 - y2; q = lambda L: [[(x * r, y * r + .04) for x, y in p] for p in L]
    if art == 'hirsch': segelbild(k, f, 5, 4, w, h, q(HIRSCH), LEI)
    else: segelbild(k, f, 5, 4, w, h, q(LOEWE), LEI); segelbild(k, f, 5, 4, w, h, q(MAEHNE), OCK, o=.026); segelbild(k, f, 5, 4, w, h, q(KOPF), LEI, o=.032)
    lat(k, [(rm * 2.1, H * .93), (rm * 2.3, H * .97), (rm * 1.2, H)], [HO2, BRZ], 7, cap=BRZ)
def u_war_v57(k):
    h = rumpf(k, 3.75, .53, .47, .26, .34, -.34, (.3, .3), planken(lambda i: (T, 't')), deck=.25, n=12, e=3., rail=NU, ends=(NU, NU), full=.6, pb=3, strips=3)
    dais(k, h, (.56, .72, .94), .41, .25, (0xd2a86c, 0xb0854e), HO); dais(k, h, (-.97, -.8, -.58), .5, .25, (0xd2a86c, 0xb0854e), HO); [stem(k, h, q, NU, .05, .06) for q in (1, -1)]
    x, y, z = bug(h, 1); entenkopf(k, (0, y + .1, z + .06), 1.0); x, y, z = bug(h, -1); k.tube(ZE, [(0, y - .06, z), (0, y + .16, z - .1), (0, y + .36, z - .06), (0, y + .46, z + .08)], [.07, .062, .05, .03], 6); lat(k, [(.074, 0), (.068, .08)], T, 6, (0, y + .1, z - .075), cap=False, m='t', rx=-.3)
    [acht(k, h, q, .5 + .012 * abs(q) ** 3, s, T if i % 2 else (LEI, ROT)[i // 2 % 2]) for s in (1, -1) for i, q in enumerate((-1.0, -.64, -.28, .08, .44, .8))]
    Z = (-.78, -.46, -.14); [bx(k, HOH, (0, .33, z_), (.86, .035, .12), ohne=()) for z_ in Z]
    for i, z_ in enumerate(Z):
        for s in (1, -1): ruderer(k, (s * .29, .35, z_), (T, LEI, T)[(i + (s < 0)) % 3], (0xcf9668, 0xb27a50, 0xe2b48c)[(i + (s > 0)) % 3], .84, (i + (s > 0)) % 2)
    riemen(k, .53, .27, 6, -.98, .36, PINE, None, .62, -.2); steuer(k, h)
    [P.pithos(k, (x, .25, z), .5) for x, z in ((.3, .5), (.3, .82), (.1, .88))]; k.cyl(ROPE, (.0, .41, 1.5), .08, .05, 7)
    def m(k): segel57(k, 2.1, 1.62, 1.78, .86, .3, 'hirsch', .36, seile=[(q * .5, .2, z) for q in (1, -1) for z in (-.5, .5)]); k.rod(HO2, (-.86, .86, .1), (.86, .86, .1), .022, 5)
    mast_(k, m, .25, .1)
def flechtzaun(k, h, u0, u1, n, d=.2):
    """Geflochtener Weidenzaun auf der Bordkante, wie bei den Frachtern der Bronzezeit"""
    for s in (1, -1):
        Q = [h.q(u0 + (u1 - u0) * i / n, h.top(u0 + (u1 - u0) * i / n), -.03, s) for i in range(n + 1)]
        for i, (a, b) in enumerate(zip(Q, Q[1:])): two(k, [a, b, (b[0], b[1] + d, b[2]), (a[0], a[1] + d, a[2])], [(0, 1, 2, 3)], (0xc9a868, 0xb39154)[i % 2], 'v'); k.rod(HO2, (a[0], a[1] - .02, a[2]), (a[0], a[1] + d + .04, a[2]), .014, 4)
        a = Q[-1]; k.rod(HO2, (a[0], a[1] - .02, a[2]), (a[0], a[1] + d + .04, a[2]), .014, 4); k.tube(T, [(q[0], q[1] + d, q[2]) for q in Q], .022, 4, 't')
def kahn_(big):
    """Rundes Frachtschiff: groß = Truppenschiff (Deck .5), sonst Lastkahn (Deck .32)"""
    L, W, D = (5.2, 1.0, .5) if big else (3.7, .78, .32); H = 2.75 if big else 2.25; s = 1.32 if big else 1.
    def g(k):
        h = Hull(L, lambda u: W * (1 - .92 * abs(u) ** 3.2), lambda u: D + .22 + (.38 if u > 0 else .42) * abs(u) ** 3.4, lambda u: -.36 + .28 * abs(u) ** 4, .68, (.3, .3)); shell(k, h, planken(lambda i: (T, 't')), 12, 4, D, .055, .022, strips=5 if big else 4, rail=NU, ends=(NU, NU)); [stem(k, h, q, NU, .06, .1) for q in (1, -1)]; flechtzaun(k, h, -.52, .52, 6 if big else 5, .2 if big else .17)
        x, y, z = bug(h, 1); entenkopf(k, (0, y + .12, z + .06), 1.25 if big else 1.05); x, y, z = bug(h, -1); entenkopf(k, (0, y + .1, z - .04), .85 if big else .72, PI)
        # Ladung: Vorratsgefäße in zwei Reihen, Kornhaufen zwischen Brettern, Kajüte aus Matten am Heck
        l, B, y = .78 * s, W * 1.15, D + .46 * s ** .5; zb = -L / 2 * .56; [k.rod(HO2, (q * B * .44, D, zb + e * l * .44), (q * B * .44, y, zb + e * l * .44), .03, 5) for q in (1, -1) for e in (1, -1)]; bx(k, HO2, (0, y - .03, zb), (B, .05, l), ohne=()); bx(k, T, (0, y + .02, zb), (B + .08, .05, l + .08), ohne=()); P.teppich(k, (0, y + .07, zb), B * .55, l * .6, 0, LEI); [P.sck(k, (q * .2 * s, D, zb + .02), 1.05, (LEI, OCK)[q > 0]) for q in (1, -1)]
        kz = .44 * s; bx(k, HOH, (0, D, kz), (.7 * s, .17, .52 * s), ohne=(0, 1)); bx(k, 0xd8b862, (0, D + .1, kz), (.69 * s, .05, .51 * s), ohne=(0, 2, 3, 4, 5)); k.blob(0xe0c270, (0, D + .13, kz), (.28 * s, .15 * s, .2 * s), 1, .04); [P.pithos(k, (q * .27 * s, D, z_ * s), .78 * s ** .5, (0xe0be6a, 0x7a2f4a)[(i + (q > 0)) % 2]) for q in (1, -1) for i, z_ in enumerate((-.4,) if not big else (-.48, -.15))]; big and [P.deckel(k, (-.27 * s, D, -.15 * s), .78 * s ** .5)]; steuer(k, h, 1.3 if big else 1.05)
        def m(k): y1, y2 = H * .8, .8 if not big else .95; segel57(k, H * .93, 1.66 * s, y1, y2, .32, 'loewe', .42 * s, True, .052, [(q * W * .93, .2, z * s) for q in (1, -1) for z in (-.4, .4)]); k.rod(HO2, (-.86 * s, y2, .1), (.86 * s, y2, .1), .024, 5)
        with k.part('mast', (0, D, 0)): m(k)
        Z = (-.55, .35, 1.1) if big else (-.38, .5); [oars(k, q, (W, D + .24, 0), Z, (-.24, .1), (.66, -D - .22), .022, bl=.22, bw=.08) for q in (1, -1)]
    return g
ALL = {'u_war_v57': lift(u_war_v57), 'u_cog_v57': lift(kahn_(False)), 'u_troop_v57': lift(kahn_(True))}
