# Schiffe von Volk 62 Waräger der Rus (Gruppe m62) aus dem Baukasten schiffe.py: Drachenboot der Flüsse, kürzer, leichter und offener als das Langschiff der Nordmänner, damit man es über Land tragen kann: kleiner Drachenkopf, Rundschilde,
# graues Segel mit Rautennetz und Streifen in Spielerfarbe, Tragstangen und Seilrolle an Bord (u_war_v62); dazu der Einbaum der Slawen: aus einem Stamm gehöhlt, mit Seil aufgenähte Setzborde, Rindendach, voller Pelze, Honig und Bernstein (u_cog_v62, u_troop_v62).
from schiffe import *
import waraeger as P
from waraeger import ST, ST2, ST3, STD, HI, HI2, BO, BO2, WS, BE, BE2, RT, SEIL, STE, DU, HAUT, HAUT2, HAUT3, HAUT4, bx, fl, mt
GR, GR2 = 0xb4b2ac, 0x8f8d88
def planken(k): return lambda j, i: (T, 't') if j == 0 else (mix(BO, HI2, (j * .5 + i * .13) % 1), 'v') if j < 3 else (mix(BO2, BO, (i * .37) % 1), 'v')
def stevenkopf(k, h, q, kopf=True, s=1.):
    """Schlanker, geschwungener Steven: am Bug ein kleiner Drachenkopf, am Heck ein eingerollter Schwanz"""
    x, y, z = bug(h, q); k.tube(BO2, [(0, y - .22, z - q * .05), (0, y + .12 * s, z + q * .07 * s), (0, y + .34 * s, z + q * .1 * s), (0, y + .52 * s, z + q * .06 * s)], [.056 * s, .05 * s, .044 * s, .04 * s], 6); k.tube(T, [(0, y + .16 * s, z + q * .078 * s), (0, y + .27 * s, z + q * .096 * s)], [.056 * s, .053 * s], 6, 't')
    if kopf: P.drachenk(k, (0, y + .54 * s, z + q * .1 * s), 1.05 * s)
    else: k.tube(BO2, [(0, y + .5 * s, z + q * .065 * s), (0, y + .62 * s, z - q * .03 * s), (0, y + .56 * s, z - q * .13 * s), (0, y + .47 * s, z - q * .08 * s)], [.04 * s, .034 * s, .026 * s, .012 * s], 5)
def steuer(k, h, s=1.):
    """Seitenruder an Steuerbord, Blatt in Spielerfarbe"""
    x, y, z = bug(h, -1, .1, .1); a, b = Vector((-.3 * s, y + .02, z + .62 * s)), Vector((-.36 * s, -.18, z + .4 * s)); k.rod(PINE, a, b, .024 * s, 5); r = (b - a).normalized(); e = Vector((0, .02, .07)) * s; two(k, [b - e, b + e, b + r * .24 * s + e * 1.3, b + r * .24 * s - e * 1.3], [(0, 1, 2, 3)], T, 't'); k.rod(PINE, a, a + Vector((.26, .05, .02)) * s, .016 * s, 4)
def ruderer(k, p, c=T, haut=HAUT, s=1., art=0):
    """Sitzender Ruderer, nur Oberkörper: Pelzmütze, Kegelhelm oder Stirnband"""
    with k.at(p, 0, s):
        lat(k, [(.09, 0), (.094, .05), (.097, .11), (.072, .23), (.03, .26)], [P.PE, c, c, c], 6, cap=False, m='t' if c is T else 'v'); k.ball(haut, (0, .315, .005), .058, 0); k.ball((0x5e4028, 0xa85a2c, 0xd6ab5c)[art], (0, .325, -.02), .058, 0)
        if art == 0: lat(k, [(.07, .335), (.078, .375)], P.PE, 7, cap=False); lat(k, [(.062, .37), (0, .43)], T if c is not T else RT, 6, cap=False, m='t' if c is not T else 'v')
        elif art == 1: lat(k, [(.066, .34), (.05, .4), (0, .49)], 0xb4bfc8, 6, cap=False); lat(k, [(.088, .25), (.064, .35)], 0x7a858e, 6, (0, 0, -.014), cap=False)
        else: lat(k, [(.063, .345), (.063, .37)], T if c is not T else BE, 6, cap=False, m='t' if c is not T else 'v')
def netz(k, f, nx=6, ny=4, c=WS, b=.012, o=.026):
    """Rautennetz aus Tauwerk über beiden Seiten des Segels"""
    for i in range(nx):
        for j in range(ny):
            for A, B in ((f(i, j), f(i + 1, j + 1)), (f(i + 1, j), f(i, j + 1))):
                A, B = Vector(A), Vector(B); d = (B - A); q = Vector((-d.y, d.x, 0)).normalized() * b; Q = [(f(i, j)[n] + f(i + 1, j + 1)[n] + f(i + 1, j)[n] + f(i, j + 1)[n]) / 4 for n in range(3)]; mz = max(Q[2], (A.z + B.z) / 2)
                for e in (1, -1): M = (A + B) / 2; M.z = (mz if e > 0 else min(Q[2], M.z)) + e * o; O = Vector((0, 0, e * o)); [k.add([U_ - q, U_ + q, V_ + q, V_ - q], [(0, 3, 2, 1)[::e], ], c, 'v', jit=0) for U_, V_ in ((A + O, M), (M, B + O))]
def segel(k, z, H, w1, w2, y1, y2, B, seil=True):
    f0 = rah(k, z, H, w1, w2, y1, y2, B, GR, False, .046, True, None, ST2); seil and netz(k, f0); k.rod(ST2, (0, H, z), (0, H + .04, z), .03, 5); k.ball(BE, (0, H + .06, z), .045, 0)
def u_war_v62(k):
    h = rumpf(k, 4.0, .46, .46, .26, .3, -.27, (.26, .24), planken(k), deck=.25, n=13, e=2.7, rail=BO2, ends=(BO2, BO2), full=.6, pb=4, strips=3)
    dais(k, h, (.5, .7, .92), .41, .25, (BO, HI2), BO2); dais(k, h, (-.95, -.78, -.58), .42, .25, (BO, HI2), BO2); [stem(k, h, q, BO2, .05, .1) for q in (1, -1)]; stevenkopf(k, h, 1); stevenkopf(k, h, -1, False)
    Z = [-1.0, -.68, -.36, -.04, .28, .6, .92]
    for s in (1, -1): [P.rundschild(k, (s * (h.x(z / h.L, .44) + .055), .46, z), .135, s * PI / 2 - .05 * z * s, (T, RT)[i % 2], (WS, BE)[i % 2], 9) for i, z in enumerate(Z)]
    [k.box(HI2, (0, .36, z), (.78, .035, .1), b=0) for z in (-.8, -.4, .0, .84)]
    for i, z in enumerate((-.8, -.4, .0)):
        for s in (1, -1): ruderer(k, (s * .21, .375, z), (T, 0x6b7f5a, T)[(i + (s < 0)) % 3], (HAUT, HAUT2, HAUT4, HAUT3)[(i + 2 * (s > 0)) % 4], .84, (i + (s > 0)) % 3)
    riemen(k, .45, .38, 8, -1.12, .29, PINE, None, .66, -.36); steuer(k, h, .95)
    [k.rod(ST3, (x, .275, .56), (x + .02, .275, .99), .024, 5) for x in (.1, .17, .24)]; lat(k, [(.13, 0), (.14, .04), (.13, .08), (.06, .09)], [SEIL, tint(SEIL, .86), SEIL], 8, (.2, .25, .36), cap=DU); P.fellstapel(k, (-.19, .25, .33), .6)
    mast_(k, lambda k: segel(k, 0, 2.0, 1.55, 1.42, 1.74, .78, .32), .25, .14)
def rindendach(k, p, B, l, y, h, n=5):
    """Tonnendach aus Birkenrinde über Weidenbögen, Bahnen in Spielerfarbe"""
    with k.at(p):
        A = [PI * i / 6 for i in range(7)]; R = lambda z, o=0.: [(math.cos(a) * (B / 2 + o), y + math.sin(a) * (h + o), z) for a in A]
        for i in range(n): z0, z1 = -l / 2 + l * i / n, -l / 2 + l * (i + 1) / n; c = T if i % 2 == 0 else 0xe6dcc6; two(k, R(z0) + R(z1), [(j, j + 1, j + 8, j + 7) for j in range(6)], c, mt(c)); c != T and [fl(k, 0x5a4a3c, [tuple(Vector(q) + Vector((0, .008, 0))) for q in ((math.cos(a) * (B / 2 + .006), y + math.sin(a) * (h + .006), z0 + d), (math.cos(a) * (B / 2 + .006), y + math.sin(a) * (h + .006), z0 + d + .05), (math.cos(a + .2) * (B / 2 + .006), y + math.sin(a + .2) * (h + .006), z0 + d + .05), (math.cos(a + .2) * (B / 2 + .006), y + math.sin(a + .2) * (h + .006), z0 + d))]) for a, d in ((.7, .04), (1.9, .08), (2.6, .03))]
        for z in (-l / 2, l / 2): k.tube(BO2, R(z, .012), [.022] * 7, 4)
        [k.rod(BO2, (q * B / 2, y - .24, z), (q * B / 2, y + .02, z), .022, 4) for q in (1, -1) for z in (-l / 2, l / 2)]
def einbaum(big):
    """Einbaum mit Setzborden; groß = Truppenschiff (Deck .5), sonst Lastboot (Deck .32)"""
    L, W, D = (5.0, 1.0, .5) if big else (3.7, .8, .32); H = 2.6 if big else 2.1; s = 1.3 if big else 1.; zb = -L / 2 * .5
    def g(k):
        h = Hull(L, lambda u: W * (1 - .86 * abs(u) ** 3.2), lambda u: D + .25 + .16 * abs(u) ** 3, lambda u: -.36 + .34 * abs(u) ** 3, .5, (.24, .24)); stammf = lambda j, i: (T, 't') if j == 0 else ((HI2, BO)[i % 2], 'v') if j == 1 else (mix(ST2, 0x8d6c49, .35 + .1 * (j % 2)), 'v')
        shell(k, h, stammf, 14 if big else 12, 5, D, .06, .03, strips=5, rail=BO2, ends=(HI, HI)); [stem(k, h, q, ST2, .075, .1) for q in (1, -1)]
        for q in (1, -1): x, y, z = bug(h, q); k.rod(ST2, (0, y - .12, z - q * .22), (0, y + .07 * s, z + q * .16 * s), .1 * s ** .5, 7, .8); n_ = Vector((0, .19, q * .38)).normalized(); c_ = Vector((0, y + .07 * s, z + q * .16 * s)); k.rod(T, c_ - n_ * .12, c_ - n_ * .06, .098 * s ** .5, 7, m='t')
        yy = .27 if big else .25; n = 15 if big else 12                    # Nähte: Seilstiche zwischen Setzbord und Stamm
        for e in (1, -1): [fq(k, [h.q(u + a, h.top(u) - yy + b, .034, e) for a, b in ((-.012, -.06), (.004, -.06), (.012, .05), (-.004, .05))], (e, 0, 0), SEIL, jit=0) for i in range(n) for u in (-.8 + 1.6 * i / (n - 1),)]
        l, B = (1.35, W * 1.3) if big else (1.0, W * 1.26); rindendach(k, (0, 0, zb), B, l, D + .26 * s ** .5, .36 * s)
        [P.fellstapel(k, (x * s, D, zb + z * s), 1.05 * s ** .5) for x, z in ((-.24, .16), (.22, -.2))]; P.bar(k, (.27 * s, D, zb + .22 * s), .95, BO); steuer(k, h, 1.15 if big else 1.)
        P.fellstapel(k, (.38 * s, D, .42 * s), 1.1); P.beute(k, (-.4 * s, D, .42 * s), .62); [P.honig(k, (x * s, D, z * s), .85) for x, z in ((-.24, .55), (-.4, .62))]; P.bernst(k, (0, D, L / 2 * .74), 1.)
        with k.part('mast', (0, D, .22)): segel(k, 0, H * .9, 1.5 * s, 1.38 * s, H * .79, .84 if big else .74, .32, False)
        Z = (-.75, -.15, .45, 1.05) if big else (-.5, .05, .6); [oars(k, q, (W, D + .27, 0), Z, (-.24, .1), (.62, -D - .22), .022, PINE, .22, .08) for q in (1, -1)]
    return g
ALL = {'u_war_v62': lift(u_war_v62), 'u_cog_v62': lift(einbaum(False)), 'u_troop_v62': lift(einbaum(True))}
