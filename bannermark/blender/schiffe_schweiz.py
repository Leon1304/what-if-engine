# Schiffe von Volk 27 Schweizer, Gruppe m27, aus dem Baukasten schiffe.py: Kriegsnauen vom Vierwaldstättersee (u_war_v27), breiter flacher Kahn mit hohem Bug, geflammtem Rahsegel, Holzbrustwehr und kleiner Bugkanone,
# dazu der schlichte Nauen als Lastkahn (u_cog_v27) und Truppenkahn (u_troop_v27). Besatzung des Kriegsnauens (js/ships.js HULL): Bugstand .41 bei z 1,5, Heckstand .42 bei z −1,45.
from schiffe import *
from schiffe_polen import riemen22
import schweiz as P
LAE, LAE2, TAN, TAN2, WEI = 0x8f5c36, 0x6f4427, 0xb98d5a, 0x98704a, 0xf5f0e4
def flammen(k, f, nx=5, ny=4):
    """Weiße Flammen aus den Ecken und Rändern zur Segelmitte, beidseitig; f(i, j) = Punkt auf dem Segel"""
    M = (.5, .5)
    for a, b in (((0, 0), (.16, 0)), ((1, 0), (1, .24)), ((1, 1), (.84, 1)), ((0, 1), (0, .76)), ((.5, 0), (.64, 0)), ((.5, 1), (.36, 1))):
        for e in (.014, -.014):
            q = lambda u, v: (lambda p: (p[0], p[1], p[2] + e))(f(u * nx, v * ny)); m = lambda s, t, o: (s[0] + (M[0] - s[0]) * t + o * (M[1] - s[1]), s[1] + (M[1] - s[1]) * t - o * (M[0] - s[0])); V = [q(*a), q(*b), q(*m(b, .33, .14)), q(*m(b, .66, -.06)), q(*M), q(*m(a, .66, -.06)), q(*m(a, .33, .14))]; k.add(V, [g if e > 0 else tuple(reversed(g)) for g in ((0, 1, 2, 6), (6, 2, 3, 5), (5, 3, 4))] + [tuple(reversed(g)) if e > 0 else g for g in ((0, 1, 2, 6), (6, 2, 3, 5), (5, 3, 4))], WEI, jit=0)
def steuer(k, x, y, z, t=1.):
    """Langes Steuerruder am Heck"""
    k.rod(PINE, (x * (1 - .6 * t), -.2 + (y + .7) * t, z - .45 + t), (x, -.2, z - .45), .024, 5); k.box(PINE, (x, -.42, z - .5), (.035, .34, .2), (-.4, 0, 0), b=0); k.rod(LAE2, (x * .72, y - .1, z + .12), (x * .72, y + .24, z + .12), .025, 5)
def brustwehr(k, h, L, z0, z1, n, y=.42, hh=.24):
    """Bretterschirm auf der Bordwand, Tafeln in Spielerfarbe mit weißen Flammen und Lücken für Armbrüste"""
    for s in (1, -1):
        for i in range(n):
            a, b = z0 + (z1 - z0) * i / n, z0 + (z1 - z0) * (i + .84) / n; xa, xb = (s * (h.x(z / L * 2, y) + .02) for z in (a, b)); V = [(xa, y, a), (xb, y, b), (xb * 1.04, y + hh, b), (xa * 1.04, y + hh, a)]; c = T if i % 2 == 0 else LAE; k.add(V + [(x - s * .035, y_, z) for x, y_, z in V], [g if s < 0 else tuple(reversed(g)) for g in ((0, 1, 2, 3), (7, 6, 5, 4), (3, 2, 6, 7), (1, 5, 6, 2), (0, 3, 7, 4))], c, mt(c), jit=.03)
            if i % 2 == 0: g = lambda t, u: (xa + (xb - xa) * t + s * (.006 + .04 * u * abs(xa)), y + hh * u, a + (b - a) * t); two(k, [g(0, .05), g(.35, .4), g(0, .55)], [(0, 1, 2)], WEI); two(k, [g(1, .95), g(.55, .55), g(1, .45)], [(0, 1, 2)], WEI)
def u_war_v27(k):
    L = 4.1; h = rumpf(k, L, .7, .42, .5, .22, -.27, (.42, .22), streif_(LAE, LAE2, lambda i: (T, 't') if i % 2 else (WEI, 'v')), rail=P.HZ2, ends=(P.HZ2, LAE2), e=2.7, full=.78, pb=3); decks(k, h, (TAN, TAN2)); stem(k, h, 1, P.HZ2, .05, .08)
    y, z = bug(h)[1], bug(h)[2]; k.ball(GOLD, (0, y + .1, z), .055, 0); [k.rod(LAE2, (s * (h.x(u, -.05) + .012), -.1, u * L / 2), (s * (h.x(u, .4) + .015), .42, u * L / 2), .018, 4) for s in (1, -1) for u in (-.62, -.36, -.1, .16, .42)]
    brustwehr(k, h, L, -.85, .95, 6); brustwehr(k, h, L, -1.75, -1.15, 2, .46, .2)
    k.box(P.HZ2, (.2, .41, 1.62), (.17, .09, .34), b=0); k.rod(BRONZE, (.2, .54, 1.42), (.2, .6, 1.98), .05, 8, .78); [k.cyl(GOLD, (.2, .555 + .1 * (q - 1.5), q), .054, .025, 8, 1, (PI / 2 - .1, 0, 0)) for q in (1.52, 1.78)]; [k.ball(IRON, (.36, .45, 1.36 + i * .075), .033, 0) for i in range(3)]
    steuer(k, .34, .45, -L / 2 + .12); licht = (0, .44, -1.86); k.rod(IRON, licht, (0, 1.0, -1.9), .018, 5); k.box(0xffd27a, (0, 1.0, -1.9), (.09, .12, .09), b=0, m='g'); k.cone(IRON, (0, 1.12, -1.9), .08, .08, 4, ph=PI / 4)
    cask(k, (.36, .25, -.5), .6); crate(k, (-.36, .25, -.42), .18, .16); k.rod(P.HZ3, (-.4, .25, .85), (-.4, 1.35, .75), .012, 4); k.cone(STEEL, (-.4, 1.35, .75), .022, .1, 4); k.rod(P.HZ3, (-.46, .25, .75), (-.44, 1.3, .66), .012, 4); k.cone(STEEL, (-.44, 1.3, .66), .022, .1, 4)
    riemen22(k, h, L, .3, 5, -.72, .36, .62, -.36)
    def m(k):
        f = rah(k, 0, 2.5, 1.62, 1.5, 2.15, .82, .32, None, False, .05, True, None); flammen(k, f); lat(k, [(.08, 0), (.13, .03), (.14, .14)], LAE2, 8, (0, 2.2, -.0), cap=TAN); k.ball(GOLD, (0, 2.53, 0), .045, 0)
    mast_(k, m, .25, .1)
def nauen(truppe):
    """Schlichter Nauen: flacher Kahn aus Tannenbrettern, hoher breiter Bug, Rahsegel; Last = Käse, Fässer und Ballen am Rand, Truppe = Bänke, Tartschen und Piken"""
    def g(k):
        L, W, D = (5.5, 1.0, .5) if truppe else (3.96, .74, .32); h = rumpf(k, L, W, D + .18, .5, .16, -.25, (.7, .3), lambda j, i: ((T, 't') if i % 3 == 0 else (WEI, 'v') if i % 3 == 1 else (LAE, 'v')) if j == 0 else (mix(TAN, TAN2, (j * .45 + i * .13) % 1), 'v'), deck=D, n=14, e=2.8, rail=LAE2, ends=(TAN2, TAN2), full=.82, pb=3)
        [k.rod(LAE2, (s * (h.x(u, -.05) + .015), -.12, u * L / 2), (s * (h.x(u, D + .14) + .02), D + .15, u * L / 2), .02, 4) for s in (1, -1) for u in (-.68, -.42, -.16, .1, .36, .6)]; k.rod(LAE2, (0, bug(h)[1] - .1, bug(h)[2] - .02), (0, bug(h)[1] + .16, bug(h)[2] + .02), .035, 5); k.ball(T, (0, bug(h)[1] + .2, bug(h)[2] + .02), .055, 0, m='t')
        steuer(k, .3, D + .1, -L / 2 + .15, .55); zb = -L * .34; d = .42 if truppe else .3; b_ = h.x((zb - d) / L * 2, D + .1) * .98      # Plane auf Reifen am Heck
        A = [(math.cos(a) * b_, math.sin(a) * .42) for a in [i / 7 * PI for i in range(8)]]; [k.add([(A[i][0], D + .06 + A[i][1], zb - d), (A[i + 1][0], D + .06 + A[i + 1][1], zb - d), (A[i + 1][0], D + .06 + A[i + 1][1], zb + d), (A[i][0], D + .06 + A[i][1], zb + d)], [(0, 1, 2, 3), (3, 2, 1, 0)], T if i % 2 else WEI, 't' if i % 2 else 'v', jit=.02) for i in range(7)]; [k.tube(LAE2, [(x, D + .05 + y, zb + e * d) for x, y in A], .02, 4) for e in (1, -1)]
        if truppe:
            [k.box(TAN, (0, D + .1, z), (W * 1.3, .04, .16), b=0) for z in (-.65, -.15, .35, .85)]; brustwehr(k, h, L, -.9, 1.35, 7, D + .13, .2); [(k.rod(P.HZ3, (.8, D, -.3 + i * .09), (.88, D + 1.25, -.34 + i * .09), .012, 4), k.cone(STEEL, (.88, D + 1.25, -.34 + i * .09), .02, .1, 4)) for i in range(4)]; cask(k, (.13, D, 1.95), .7); cask(k, (-.15, D, 2.03), .6)
        else:
            for x, z, n in ((-.2, 1.3, 3), (.06, 1.38, 2), (.58, -.3, 3), (-.58, -.2, 2)): P.kaese(k, (x, D, z), .12, n)
            [k.blob(c, (x, D + .1, z), (.13, .11, .15), 0, .07) for x, z, c in ((.6, .1, 0xd2b98a), (-.6, .12, 0xc4a878), (.28, 1.24, 0xdcc698))]; cask(k, (-.6, D, -.55), .68); cask(k, (.58, D, -.62), .62); crate(k, (.58, D, .55), .2, .18)
        riemen22(k, h, L, D + .08, 4 if truppe else 3, .15 if truppe else -.1, .52, .62, -D * .75); q = 1.24 if truppe else 1.; k.box(LAE2, (0, D, .1), (.22, .1, .22), b=0)
        def m(k):
            f = rah(k, 0, 2.1 * q, 1.45 * q, 1.36 * q, 1.8 * q, .8 * q, .3, WEI if not truppe else None, False, .046, True, None)
            if truppe: flammen(k, f)
        mast_(k, m, D, .1)
    return g
ALL = {'u_war_v27': lift(u_war_v27), 'u_cog_v27': lift(nauen(False)), 'u_troop_v27': lift(nauen(True))}
