# Schiffe von Volk 41 Saporoger Kosaken (Gruppe m41) aus dem Baukasten schiffe.py: Tschaika-Verband aus einem großen Boot und zwei kleinen dicht daneben, alle ohne Kiel, mit Schilfbündeln an den Bordwänden,
# Steuerruder an beiden Enden, Feldschlange am Bug und Segel mit Kreuz und Halbmond (u_war_v41); dazu der Dub, ein Flusskahn vom Dnipro aus einem ausgehöhlten Lindenstamm mit aufgesetzten Planken,
# Plane aus Schilf über der Achterlast und großem Spriet-Rahsegel (u_cog_v41, u_troop_v41).
from schiffe import *
LIN, LIN2, BORK, BORK2, GE, WE, RO = 0xc49a62, 0xa67c48, 0x6e4c30, 0x5a3c26, 0xf0ba38, 0xf6eedc, 0xb8342c
SCH, SCH2 = 0xcdb45e, 0xa8924a
def segelzeichen(k, f, nx, ny, w, h, r, ci=None, cj=None, c=GE):
    """Kreuz über Halbmond auf beiden Seiten des Rahsegels (f = Segelfläche, nx × ny Felder auf w × h Maß), r = halbe Höhe"""
    ci, cj = ci or nx / 2, cj or ny / 2
    def fl(x, y): u, v = ci + x / w * nx, cj - y / h * ny; i, j = max(0, min(nx - 1, math.floor(u))), max(0, min(ny - 1, math.floor(v))); a, b = u - i, v - j; q = [f(i, j), f(i + 1, j), f(i, j + 1), f(i + 1, j + 1)]; return [q[0][n] * (1 - a) * (1 - b) + q[1][n] * a * (1 - b) + q[2][n] * (1 - a) * b + q[3][n] * a * b for n in range(3)]
    Q = []; b = r * .13
    for y0, y1 in ((-.25, .1), (.1, .4), (.4, .7), (.7, 1.)): Q.append([(-b, y0 * r), (b, y0 * r), (b, y1 * r), (-b, y1 * r)])
    for x0, x1 in ((-.5, -.13), (.13, .5)): Q.append([(x0 * r, .5 * r - b), (x1 * r, .5 * r - b), (x1 * r, .5 * r + b), (x0 * r, .5 * r + b)])
    A = [(math.sin(t), math.cos(t)) for t in [PI + (i / 8 - .5) * 2.7 for i in range(9)]]; dick = [.08 + .22 * math.sin(PI * i / 8) for i in range(9)]
    for i in range(8): (a, e), (g, l) = A[i], A[i + 1]; p, q = .78 - dick[i], .78 - dick[i + 1]; Q.append([(a * .78 * r, e * .78 * r - .02), (g * .78 * r, l * .78 * r - .02), (g * q * r, l * q * r - .02), (a * p * r, e * p * r - .02)])
    for P_ in Q:
        P_ = [fl(x, y) for x, y in P_]
        for e in (1, -1): fq(k, [(x, y, z + e * .04) for x, y, z in P_], (0, 0, e), c, jit=.02)
def schilfbund(k, h, y=.22, r=.07, n=8, u0=.9, c=SCH, o=.05, m=5):
    """Dickes Schilfbündel längs der Bordwand, mit Bast gebunden; hält das Boot auch voll Wasser über den Wellen"""
    for s in (1, -1):
        U = [-u0 + 2 * u0 * i / n for i in range(n + 1)]; P_ = [(s * (h.x(u, y) + o), y + (h.top(u) - h.top(0)) * .8, u * h.L) for u in U]; k.tube(c, P_, [r * .35] + [r] * (n - 1) + [r * .35], m)
        for i in range(1, n, 1 if m > 4 else 2): x, yy, z = P_[i]; k.cyl(RO if i % 2 else SCH2, (x, yy, z - .02), r * 1.14, .04, m, 1., (PI / 2, 0, 0))
def tschaika(k, L, W, top, deck, n=10, bund=.07, bug_=.2, eins=(T, 't'), klein=False):
    h = rumpf(k, L, W, top, bug_, bug_ * 1.05, -.2, (.22, .22), lambda j, i: eins if j == 0 else (mix(LIN, LIN2, (j * .45 + i * .11) % 1), 'v'), deck=deck, n=n, e=2.6, rail=BORK, ends=(BORK, BORK), full=.8, pb=3, strips=2 if klein else 3); [stem(k, h, q, BORK, .04 * L / 4 + .012, .1, curl=.05) for q in (1, -1)]; schilfbund(k, h, top * .52, bund, 6 if klein else 8, o=bund * .75, m=4 if klein else 5); return h
def steuer(k, h, q, d, s=1.):
    """Langes Steuerruder über dem Steven; q = 1 Bug, −1 Heck"""
    x, y, z = bug(h, q, .1, -.18); a, b = Vector((.1 * q, y + .16 * s, z - q * .5 * s)), Vector((-.06 * q, -.12, z + q * .42 * s)); k.rod(PINE, a, b, .02 * s, 4); r = (b - a).normalized(); e = Vector((0, .035, 0)) * s; two(k, [b - e, b + e, b + r * .26 * s + e * 1.4, b + r * .26 * s - e * 1.4], [(0, 1, 2, 3)], T, 't')
def schlange41(k, p, s=1.):
    with k.at(p, 0, s): k.box(BORK, (0, 0, 0), (.13, .08, .26), b=0); lat(k, [(.0, -.17), (.045, -.15), (.035, .22), (.046, .23), (.046, .27), (.026, .27)], [BRONZE, BRONZE, tint(BRONZE, 1.15), BRONZE, 0x1a1412], 7, (0, .125, .05), cap=False, rx=PI / 2 - .06)
def kosak(k, p, ry=0, c=T, s=1.):
    """Sitzender Ruderer der Beiboote, nur Oberkörper"""
    with k.at(p, ry, s): lat(k, [(.085, 0), (.095, .1), (.075, .23), (.03, .26)], c, 6, cap=False, m='t' if c is T else 'v'); k.ball(0xe0ac82, (0, .315, 0), .058, 0); k.cyl(0x2f2a27, (0, .34, 0), .064, .06, 6, 1.02); k.cone(RO, (0, .395, 0), .055, .05, 6); k.box(0x2f2a27, (0, .295, .05), (.07, .015, .02), b=0)
def u_war_v41(k):
    h = tschaika(k, 4.1, .46, .42, .25, 10, .085); decks(k, h, (0xd2a86c, 0xb0854e), LIN2); [steuer(k, h, q, 0) for q in (1, -1)]; schlange41(k, (0, .41, 1.62), .95)
    [k.box(T, (0, .3, z), (.76, .035, .11), b=0, m='t') for z in (-.72, -.36, .36, .72)]; cask(k, (.2, .25, -.95), .5); [k.ball(IRON, (-.16 + i * .06, .29, .95), .032, 0) for i in range(4)]; k.blob(WE, (-.2, .3, -.95), (.1, .08, .09), 0)
    # zwei kleine Tschaiki dicht an den Seiten, etwas zurückgesetzt
    for s in (1, -1):
        with k.at((s * .98, 0, -.5)):
            b = tschaika(k, 2.45, .27, .3, .1, 6, .055, .15, klein=True); [k.box(LIN, (0, .16, z), (.44, .03, .09), b=0) for z in (-.55, -.1, .35)]; [kosak(k, (0, .18, z), 0, c, .86) for z, c in ((-.55, WE), (-.1, T), (.35, RO if s > 0 else T))]; k.rod(LIN2, (.1, .1, .72), (.1, .82, .76), .012, 4); two(k, [(.1, .8, .76), (.1, .6, .75), (.1, .7, .47)], [(0, 1, 2)], T, 't')
        with k.part('oarL' if s > 0 else 'oarR', (s * .5, .34, .3)):
            for z in (.18, .5, .82): A, B = Vector((-s * .2, .05, z)), Vector((s * .56, -.4, z)); k.rod(PINE, A, B, .015, 4); d = (B - A).normalized(); two(k, [B + Vector((0, 0, -.025)), B + Vector((0, 0, .025)), B + d * .17 + Vector((0, 0, .05)), B + d * .17 - Vector((0, 0, .05))], [(0, 1, 2, 3)], T, 't')
            for z in (-.98, -.53, -.08): A, B = Vector((s * .58, .0, z)), Vector((s * 1.12, -.4, z - .04)); k.rod(PINE, A, B, .013, 4); d = (B - A).normalized(); two(k, [B + Vector((0, 0, -.022)), B + Vector((0, 0, .022)), B + d * .14 + Vector((0, 0, .042)), B + d * .14 - Vector((0, 0, .042))], [(0, 1, 2, 3)], tint(PINE, 1.18))
    def m(k): f = rah(k, 0, 2.3, 1.62, 1.46, 1.98, .78, .34, None, False, .044, True, WE); segelzeichen(k, f, 5, 4, 1.54, 1.2, .42); k.cyl(GE, (0, 2.2, 0), .065, .07, 7, 1.25); k.tube(WE, [(0, 2.2, -.02), (.05, 2.12, -.1), (.04, 1.8, -.11)], [.02, .035, .006], 4)
    mast_(k, m, .25, .1)
def dub(big):
    """Dub: Rumpf aus einem Lindenstamm (unten Rinde), darauf helle Planken; groß = Truppenschiff (Deck .5), sonst Lastkahn (Deck .32); Maße wie schiffe.fracht"""
    L, W, D = (5.5, .98, .5) if big else (3.96, .74, .32); H = 2.85 if big else 2.35; s = 1.32 if big else 1.; zb = -L / 2 * .52
    def g(k):
        h = Hull(L, lambda u: W * (1 - .92 * abs(u) ** 3.4), lambda u: D + .26 + (.36 if u > 0 else .3) * abs(u) ** 4, lambda u: -.36 + .26 * abs(u) ** 4, .7, (.34, .3)); shell(k, h, lambda j, i: ((T, 't') if i % 3 else (WE, 'v')) if j == 0 else (mix(LIN, LIN2, (j * .45 + i * .11) % 1), 'v') if j < 3 else (mix(BORK, BORK2, (i * .37) % 1), 'v'), 14 if big else 12, 4, D, .055, .024, strips=5, rail=BORK, ends=(BORK, BORK)); [stem(k, h, q, BORK, .06, .2, curl=.1 * (q > 0)) for q in (1, -1)]; k.ball(GE, bug(h, 1, .24, .08), .07, 0)
        # Außenhaut: Spanten als Leisten, Fuge zwischen Stamm und Planken als Tau
        for q in (1, -1): [k.rod(BORK2, (q * (h.x(u, .02) + .02), .02, u * h.L), (q * (h.x(u, h.top(u) - .04) + .03), h.top(u) - .04, u * h.L), .02, 4) for u in (-.62, -.31, 0, .31, .62)]
        # Tonnendach aus Schilf über der Achterlast, Bügel und Kante in Spielerfarbe
        n = 7; r = W * .87; l = .46 * s; y = D + .12; A = [(-math.cos(i / n * PI) * r, math.sin(i / n * PI) * .5 * s ** .5) for i in range(n + 1)]
        with k.at((0, y, zb + .12)):
            for i in range(n):
                (a, b), (c, e) = A[i], A[i + 1]; cc = (SCH, SCH2)[i % 2]; k.add([(a, b, l), (c, e, l), (c, e, -l), (a, b, -l)], [(0, 1, 2, 3)[::-1], (0, 1, 2, 3)], cc, jit=.05)
                for z, c_ in ((l, T), (0, BORK), (-l, T)): k.beam(c_, (a, b, z), (c, e, z), .05, .06, 0, m='t' if c_ is T else 'v')
            [k.rod(BORK, (q * r, -.12, z), (q * r, .03, z), .025, 4) for q in (1, -1) for z in (l, -l)]; [k.blob(c, (x, .02, z), (.13, .12, .12), 0) for x, z, c in ((-.2, .2, WE), (.12, .25, 0xd9c49a), (0, -.15, WE))]
        k.rod(PINE, (.02, D + .62, zb - .12), (.1, -.2, -L / 2 - .5), .03, 4); two(k, [(.1, .02, -L / 2 - .38), (.1, -.3, -L / 2 - .42), (.11, -.42, -L / 2 - .72), (.11, -.08, -L / 2 - .74)], [(0, 1, 2, 3)], T, 't')
        def m(k): f = rah(k, 0, H * .87, 1.75 * s, 1.6 * s, H * .76, .84, .4, None, False, .058, True, WE); segelzeichen(k, f, 5, 4, 1.67 * s, H * .76 - .84, .4 * s ** 1.0); k.cyl(GE, (0, H * .82, 0), .08, .08, 7, 1.25)
        with k.part('mast', (0, D, .3)): m(k)
        Z = (-.6, 0, .6, 1.2) if big else (-.45, .1, .65); [oars(k, q, (W, D + .3, 0), Z, (-.24, .1), (.66, -D - .24), .022, bl=.22, bw=.08) for q in (1, -1)]
        zl = -.32 if not big else -.6; [cask(k, (x * s, D, zl + z), .72) for x, z in ((-.42, 0), (.42, -.04))]; [k.blob(c, (x * s, D + .07, zl + z), (.11, .1, .1), 0) for x, z, c in ((-.42, .3, WE), (.42, .28, 0xd9c49a))]; schlange41(k, (0, D, L / 2 * .7), 1.05) if big else k.cyl(ROPE, (0, D, L / 2 * .68), .1, .06, 8)
        if big: schilfbund(k, h, D - .02, .08, 10, .88, o=.085)
    return g
ALL = {'u_war_v41': lift(u_war_v41), 'u_cog_v41': lift(dub(False)), 'u_troop_v41': lift(dub(True))}
