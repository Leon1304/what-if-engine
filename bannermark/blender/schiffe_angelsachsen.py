# Schiffe von Volk 58 Angelsachsen (Gruppe m58) aus dem Baukasten schiffe.py: Alfreds Langschiff, sehr lang und mit höherer Bordwand als die Boote der Nordmänner, glatte hohe Steven ohne Tierkopf, vierzehn Riemen je Seite, Ruderer an Bord,
# Segel in Bahnen aus Spielerfarbe und Weiß (u_war_v58); dazu der Themsekahn, ein rundes Klinkerschiff mit Wollballen und Metfässern, gestreiftem Zeltdach über der Achterlast und weißem Drachen im Segel (u_cog_v58, u_troop_v58).
from schiffe import *
import angelsachsen as P
from angelsachsen import EI, EI2, EI3, EID, CR, GRA, GRA2, GO, GO2, DRA, HAUT, HAUT2, HAUT3, HAUT4, bx, fl, mt
from mathutils.geometry import tessellate_polygon
def planken(top): return lambda j, i: top(i) if j == 0 else (mix(EI, EI3, (j * .45 + i * .17) % 1), 'v') if j < 3 else (mix(EI2, EID, (i * .37) % 1), 'v')
def borte(k, h, U, y, r=.05, o=.02):
    """Goldene Rauten und granatrote Punkte im Wechsel auf dem oberen Plankengang, beide Seiten"""
    for s in (1, -1):
        for i, u in enumerate(U):
            yy = h.top(u) - y; O = lambda a, b: h.q(u + a * r / h.L, yy + b * r, o, s)
            fq(k, [O(-.95, 0), O(0, 1), O(.95, 0), O(0, -1)], (s, 0, 0), CR if i % 2 else GO2, jit=0)
def steven(k, h, q, hoch=.3, r=.06, c=EID):
    """Glatter, geschwungener Steven, endet stumpf mit Goldbeschlag, kein Tierkopf"""
    x, y, z = bug(h, q); k.tube(c, [(0, y - .2, z - q * .06), (0, y + hoch * .35, z + q * .05), (0, y + hoch * .75, z + q * .05), (0, y + hoch, z - q * .01)], [r * 1.15, r, r * .85, r * .8], 6); d = .055; k.tube(GO, [(0, y + hoch * .82, z + q * .042), (0, y + hoch + d, z - q * .035)], [r * 1.05, r * .95], 6); k.tube(T, [(0, y + hoch * .3, z + q * .046), (0, y + hoch * .52, z + q * .052)], [r * 1.16, r * 1.12], 6, 't')
def steuer(k, h, s=1.):
    """Seitenruder an Steuerbord, Blatt in Spielerfarbe"""
    x, y, z = bug(h, -1, .1, .1); a, b = Vector((-.3 * s, y + .02, z + .62 * s)), Vector((-.36 * s, -.18, z + .4 * s)); k.rod(PINE, a, b, .024 * s, 5); r = (b - a).normalized(); e = Vector((0, .02, .07)) * s; two(k, [b - e, b + e, b + r * .24 * s + e * 1.3, b + r * .24 * s - e * 1.3], [(0, 1, 2, 3)], T, 't'); k.rod(PINE, a, a + Vector((.26, .05, .02)) * s, .016 * s, 4)
def ruderer(k, p, c=T, haut=HAUT, s=1., hut=0):
    """Sitzender Ruderer, nur Oberkörper: Kittel, Filzkappe, Helm oder Strohhut"""
    with k.at(p, 0, s):
        lat(k, [(.09, 0), (.094, .05), (.097, .11), (.072, .23), (.03, .26)], [GRA2, c, c, c], 6, cap=False, m='t' if c is T else 'v'); k.ball(haut, (0, .315, .005), .058, 0); k.ball((0xd9aa52, 0x6a4426, 0xb0602a)[hut], (0, .325, -.022), .056, 0)
        if hut == 2: lat(k, [(.13, .338), (.066, .355), (.055, .41)], P.STR, 7, cap=P.STR2)
        else: lat(k, [(.066, .345), (.056, .395), (0, .43)], (T if c is not T else P.MOO if hasattr(P, 'MOO') else 0x5f7a42) if hut == 0 else 0x9aa3ab, 6, cap=False, m='t' if hut == 0 and c is not T else 'v')
def u_war_v58(k):
    h = rumpf(k, 5.0, .47, .56, .34, .4, -.3, (.34, .3), planken(lambda i: (T, 't')), deck=.25, n=14, e=2.8, rail=EID, ends=(EID, EID), full=.6, pb=4, strips=3)
    dais(k, h, (.48, .68, .9), .45, .25, (EI, EI3), EI2); dais(k, h, (-.92, -.74, -.53), .5, .25, (EI, EI3), EI2); [stem(k, h, q, EID, .05, .1) for q in (1, -1)]; steven(k, h, 1, .42); steven(k, h, -1, .46); borte(k, h, [-.84 + .105 * i for i in range(17)], .08)
    [k.box(EI3, (0, .37, -1.02 + i * .4), (.8, .035, .1), b=0) for i in range(6) if i != 4]
    for i in range(6):
        for s in (1, -1):
            if i not in (3, 4): ruderer(k, (s * .22, .385, -1.03 + i * .4), (T, CR, T, GRA, T, CR)[(i + (s < 0)) % 6], (HAUT, HAUT2, HAUT4, HAUT3)[(i + 2 * (s > 0)) % 4], .84, (i + (s > 0)) % 3)
    riemen(k, .46, .4, 14, -1.36, .2, PINE, None, .68, -.36); steuer(k, h); P.metfass(k, (.22, .25, .5), .75); P.sck(k, (.2, .25, .74), .8, 0xf4ecdc)
    def m(k): rah(k, 0, 2.15, 1.75, 1.6, 1.86, .78, .34, CR, False, .046, True, None, EI2); k.ball(GO2, (0, 2.18, 0), .045, 0)
    mast_(k, m, .25, .17)
def segelbild(k, f, nx, ny, w, h, Q, c, o=.02):
    """Zeichnung auf beiden Seiten des Rahsegels: Q = Dreiecke in Metern um die Segelmitte, an den Tuchfeldern geteilt"""
    ci, cj = nx / 2, ny / 2
    def g(x, y): u, v = ci + x / w * nx, cj - y / h * ny; i, j = max(0, min(nx - 1, math.floor(u))), max(0, min(ny - 1, math.floor(v))); a, b = u - i, v - j; q = [f(i, j), f(i + 1, j), f(i, j + 1), f(i + 1, j + 1)]; return [q[0][n] * (1 - a) * (1 - b) + q[1][n] * a * (1 - b) + q[2][n] * (1 - a) * b + q[3][n] * a * b for n in range(3)]
    def halb(p, a, w_, s):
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
                if len(p) < 3 or abs(sum(A[0] * B[1] - B[0] * A[1] for A, B in zip(p, p[1:] + p[:1]))) < 4e-4: continue
                P_ = [g(x, y) for x, y in p]; [fq(k, [(x, y, z + e * o) for x, y, z in P_], (0, 0, e), c, jit=0) for e in (1, -1)]
def drachensegel(k, f, w, h, r):
    D = [(x * r, y * r) for x, y in DRA]; segelbild(k, f, 5, 4, w, h, [[D[i] for i in t] for t in tessellate_polygon([[Vector((x, y, 0)) for x, y in D]])], CR)
def zelt(k, p, b, l, y, h, n=4):
    """Zeltdach in Bahnen über der Achterlast, gekreuzte Firststangen"""
    with k.at(p):
        for i in range(n):
            z0, z1 = -l / 2 + l * i / n, -l / 2 + l * (i + 1) / n; c = T if i % 2 == 0 else CR
            for s in (1, -1): two(k, [(0, y + h, z0), (0, y + h, z1), (s * b * .3, y + h * .42, z1), (s * b * .3, y + h * .42, z0), (s * b / 2, y, z1), (s * b / 2, y, z0)], [(0, 1, 2, 3), (3, 2, 4, 5)], c, mt(c))
        for e in (1, -1): [k.beam(EI2, (s * b * .47, y - .04 - .22, e * l * .5), (-s * .07, y + h + .14, e * l * .5), .035, .035, 0) for s in (1, -1)]
        k.rod(EI3, (0, y + h - .01, -l / 2 - .06), (0, y + h - .01, l / 2 + .06), .022, 5)
def kahn_(big):
    """Themsekahn: bauchiges Klinkerschiff; groß = Truppenschiff (Deck .5), sonst Lastkahn (Deck .32)"""
    L, W, D = (5.2, 1.06, .5) if big else (3.75, .84, .32); H = 2.7 if big else 2.2; s = 1.32 if big else 1.; zb = -L / 2 * .5
    def g(k):
        h = Hull(L, lambda u: W * (1 - .9 * abs(u) ** 3.0), lambda u: D + .26 + (.36 if u > 0 else .32) * abs(u) ** 3.4, lambda u: -.36 + .3 * abs(u) ** 3, .62, (.3, .28)); shell(k, h, planken(lambda i: (T, 't')), 14 if big else 12, 5, D, .055, .026, strips=5, rail=EID, ends=(EID, EID)); [stem(k, h, q, EID, .055, .14) for q in (1, -1)]; steven(k, h, 1, .3 * s, .062 * s ** .5); steven(k, h, -1, .26 * s, .062 * s ** .5); n = 14 if big else 11; borte(k, h, [-.8 + 1.6 * i / n for i in range(n + 1)], .09 if big else .08, .062 if big else .052)
        l, B = (1.35, W * 1.34) if big else (1.0, W * 1.3); zelt(k, (0, 0, zb), B, l, D + .3 * s ** .5, .42 * s)
        [P.ballen(k, (x * s, D, zb + z * s), 1.05 * s ** .5, c) for x, z, c in ((-.26, .16, 0xf4ecdc), (.24, -.2, 0xe8dcc0))]; [P.metfass(k, (x * s, D, zb + z * s), .95) for x, z in ((.3, .22), (-.28, -.22))]; steuer(k, h, 1.15 if big else 1.)
        [P.metfass(k, (x * s, D, .4 * s), .85) for x in (.36, -.4)]; P.ballen(k, (0, D, L / 2 * .74), .95, 0xf4ecdc)
        def m(k): f = rah(k, 0, H * .9, 1.62 * s, 1.5 * s, H * .8, .92 if big else .8, .36, None, False, .055, True, GO, EI2); drachensegel(k, f, 1.55 * s, H * .8 - .86, .46 * s ** .8); k.ball(GO2, (0, H * .9 + .03, 0), .05, 0)
        with k.part('mast', (0, D, .22)): m(k)
        Z = (-.75, -.15, .45, 1.05) if big else (-.5, .05, .6); [oars(k, q, (W, D + .28, 0), Z, (-.24, .1), (.62, -D - .22), .022, PINE, .22, .08) for q in (1, -1)]
    return g
ALL = {'u_war_v58': lift(u_war_v58), 'u_cog_v58': lift(kahn_(False)), 'u_troop_v58': lift(kahn_(True))}
