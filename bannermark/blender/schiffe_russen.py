# Schiffe von Volk 32 Russen, Gruppe m32, aus dem Baukasten schiffe.py: Tschaika der Saporoger Kosaken (u_war_v32), schlankes Ruderboot mit Schilfbündeln an den Bordwänden, zwei Steuerrudern, gestreiftem Rahsegel und
# kleinen Drehbassen; dazu der Strug als Lastkahn (u_cog_v32, Holzhütte unter Schindeln, Pelzballen) und als Truppenschiff (u_troop_v32). Besatzung der Tschaika (js/ships.js HULL): Bugstand .41 bei z 1,35, Heckstand .42 bei z −1,6.
from schiffe import *
from schiffe_polen import riemen22
import russen as P
KIE, KIE2, KIE3, WEI = 0xa8703c, 0x86552c, 0xc98f50, 0xf7f3ea
def sonne(k, p, r=.2):
    """Goldene Sonne auf dem Segel, beidseitig"""
    x, y, z = p
    for e in (.03, -.03): V = [(x + math.sin(i * PI / 8) * r * (1 if i % 2 == 0 else .58), y + math.cos(i * PI / 8) * r * (1 if i % 2 == 0 else .58), z + e) for i in range(16)]; k.add(V, [tuple(range(16)) if e < 0 else tuple(reversed(range(16)))], GOLD, jit=0)
def segel32(k, H, w1, w2, y1, y2, B, r=.048):
    """Rahsegel in Spielerfarbe und Weiß mit Sonne, Wimpel am Topp"""
    f = rah(k, 0, H, w1, w2, y1, y2, B, None, False, r, True, None); a, b = f(2, 2), f(3, 2); q = [(a[i] + b[i]) / 2 for i in range(3)]; sonne(k, (0, q[1], q[2] + .015), .26 * w1 / 1.5)
    m_ = lambda i, j: (lambda a, b, t: tuple(a[n] + (b[n] - a[n]) * t for n in range(3)))(f(0, j), f(1, j), i) if i < 1 else (lambda a, b, t: tuple(a[n] + (b[n] - a[n]) * t for n in range(3)))(f(4, j), f(5, j), i - 4)      # liegt auf den ebenen Segelfeldern
    for i0, i1 in ((0, .55), (4.45, 5)):
        for j in range(4):
            for e in (.035, -.035): V = [(lambda s: (s[0], s[1], s[2] + e))(m_(i, jj)) for i, jj in ((i0, j), (i0, j + 1), (i1, j + 1), (i1, j))]; k.add(V, [(0, 1, 2, 3) if e > 0 else (3, 2, 1, 0)], WEI, jit=0)
    lat(k, [(.05, 0), (.055, .04), (.02, .1), (0, .13)], GOLD, 7, (0, H - .02, 0))
def schilf(k, h, L, z0=-1.45, z1=1.45, n=9, y=.33, r=.095):
    """Dicke Schilfbündel längs der Bordwand, mit Bast und Bändern in Spielerfarbe gebunden"""
    for s in (1, -1):
        for d, yy in ((.075, y), (.055, y - .17)):
            Z = [z0 + (z1 - z0) * i / n for i in range(n + 1)]; Q = [(s * (h.x(z / L * 2, yy) + d), yy + .05 * abs(z / z1) ** 2, z) for z in Z]; k.tube(SCHILF if d > .06 else SCHILF2, Q, [r * (.35 if i in (0, n) else 1) for i in range(n + 1)], 6)
            for i in range(1, n, 2): a, b = V3(Q[i]), V3(Q[i + 1]); m = (a + b) / 2; t = (b - a).normalized() * .035; k.rod(T if i % 4 == 1 else 0x8a6a3a, tuple(m - t), tuple(m + t), r * 1.1, 6, m='t' if i % 4 == 1 else 'v')
V3 = Vector
def bassen(k, P_):
    for x, y, z in P_: s = 1 if x > 0 else -1; k.rod(IRON, (x, y - .12, z), (x, y, z), .02, 5); k.rod(BRONZE, (x - s * .1, y + .03, z - .02), (x + s * .16, y + .05, z + .03), .034, 7, .8); k.ball(GOLD, (x - s * .11, y + .03, z - .02), .022, 0)
def rossbug(k, h, q=1, s=1.):
    """Geschnitzter Pferdekopf auf dem Steven"""
    y, z = bug(h, q)[1:]; k.rod(KIE2, (0, y - .1, z - q * .04), (0, y + .22 * s, z + q * .06), .055 * s, 6, .8); k.rod(KIE3, (0, y + .24 * s, z + q * .0), (0, y + .16 * s, z + q * .24 * s), .05 * s, 6, .65); [k.cone(KIE3, (e * .028 * s, y + .27 * s, z), .018 * s, .07 * s, 4) for e in (1, -1)]; k.rod(T, (0, y + .02, z - q * .005), (0, y + .07, z + q * .015), .058 * s, 6, m='t'); two(k, [(0, y + .28 * s, z), (0, y + .2 * s, z - q * .11 * s), (0, y - .02, z - q * .12 * s), (0, y + .02, z)], [(0, 1, 2, 3)], T, 't')
def u_war_v32(k):
    L = 4.1; h = rumpf(k, L, .5, .4, .32, .32, -.29, (.3, .3), streif_(KIE, KIE2, lambda i: (T, 't') if i % 2 else (WEI, 'v')), rail=P.STA2, ends=(P.STA2, P.STA2), e=2.7, full=.6, pb=3); decks(k, h, (KIE3, KIE)); rossbug(k, h, 1); stem(k, h, -1, P.STA2, .05, .12); schilf(k, h, L)
    bassen(k, ((.36, .58, 1.2), (-.36, .58, 1.2), (.4, .56, -1.25), (-.4, .56, -1.25))); ruder(k, -1.7, .48); [k.box(KIE3, (0, .3, z), (.8, .035, .11), b=0) for z in (-.75, -.35, .35, .75)]; cask(k, (.2, .25, .55), .55); [k.blob(c, (x, .31, z), (.1, .07, .12), 0, .08) for x, z, c in ((-.2, .55, 0x6b4630), (.2, -.55, 0xd2b98a))]
    for x, z in ((-.3, -.95), (-.24, -1.0), (-.18, -.95)): k.rod(P.STA3, (x, .25, z), (x - .02, 1.3, z - .05), .012, 4); k.cone(STEEL, (x - .02, 1.3, z - .05), .022, .1, 4)
    riemen22(k, h, L, .43, 7, -1.05, .35, .66, -.42); mast_(k, lambda k: segel32(k, 2.35, 1.6, 1.45, 1.98, .78, .34), .25, .05)
def strug(truppe):
    """Strug: breiter Flusskahn mit Blockhütte unter Schindeldach am Heck, Rahsegel; Last = Pelzballen, Honig und Fässer, Truppe = Bänke, Tropfenschilde und Speere"""
    def g(k):
        L, W, D = (5.5, .92, .5) if truppe else (3.96, .7, .32); h = rumpf(k, L, W, D + .18, .42, .3, -.27, (.5, .3), lambda j, i: ((T, 't') if i % 3 == 0 else (WEI, 'v') if i % 3 == 1 else (KIE, 'v')) if j == 0 else (mix(KIE3, KIE, (j * .45 + i * .13) % 1), 'v'), deck=D, n=14, e=2.8, rail=P.STA2, ends=(KIE2, KIE2), full=.75, pb=3); rossbug(k, h, 1, 1.15 if truppe else 1.); ruder(k, -L / 2 + .3, W * .92, beide=False)
        [k.rod(KIE2, (s * (h.x(u, -.05) + .015), -.12, u * L / 2), (s * (h.x(u, D + .14) + .02), D + .15, u * L / 2), .02, 4) for s in (1, -1) for u in (-.68, -.42, -.16, .1, .36, .6)]
        zb = -L * .3; d = .8 if truppe else .62; b_ = h.x((zb - d / 2 - .1) / L * 2, D + .1) * 1.62
        with k.at((0, D, zb)): P.srub(k, (0, 0, 0), b_, .36, d, 0, P.STA, .035, False); P.tor32(k, (0, .0, d / 2 + .035), .22, .3, 0, P.WST, P.STA2, False); P.gab(k, (0, .36, 0), d, b_, .3, P.STA2, PI / 2); P.dach32(k, d, b_, .36, .32, PI / 2, P.LEM, .1, .08, 2, .24, P.RAND, True, False)
        if truppe:
            [k.box(KIE3, (0, D + .1, z), (W * 1.5, .04, .16), b=0) for z in (-.45, .05, .55, 1.05)]; schilde(k, h, [-.7, -.2, .3, .8, 1.3], .17, (T, WEI), GOLD, 0, D + .2); [(k.rod(P.STA3, (.66, D, 1.45 + i * .08), (.72, D + 1.2, 1.4 + i * .08), .012, 4), k.cone(STEEL, (.72, D + 1.2, 1.4 + i * .08), .02, .1, 4)) for i in range(4)]; cask(k, (-.2, D, 1.75), .7); cask(k, (.1, D, 1.8), .6)
        else:
            [k.blob(c, (x, D + .1, z), (.13, .11, .16), 0, .07) for x, z, c in ((.17, 1.34, 0x6b4630), (.1, .6, 0xb8733c), (-.15, 1.36, 0xd9d4c8), (.0, 1.6, 0x6b4630), (-.14, .46, 0xd2b98a))]; [k.box(T, (x, D + .1, z), (.27, .235, .035), b=0, m='t') for x, z in ((.17, 1.34), (-.15, 1.36))]; [P.honig(k, (-.44, D, z), .95) for z in (.5, .74)]; cask(k, (.46, D, .45), .66); cask(k, (.44, D, .15), .6)
        riemen22(k, h, L, D + .16, 5 if truppe else 3, -.35 if truppe else -.1, .5, .66, -D * .8); q = 1.24 if truppe else 1.; k.box(KIE2, (0, D, .1), (.2, .1, .2), b=0); mast_(k, lambda k: segel32(k, 2.05 * q, 1.45 * q, 1.34 * q, 1.76 * q, .78 * q, .32, .046), D, .1)
    return g
ALL = {'u_war_v32': lift(u_war_v32), 'u_cog_v32': lift(strug(False)), 'u_troop_v32': lift(strug(True))}
