# Schiffe von Volk 61 Österreicher (Gruppe m61) aus dem Baukasten schiffe.py: die Donau-Kanonenschaluppe (u_war_v61), flach und breit, mit schwerem Geschütz auf der Drehscheibe im Bug, einem Lateinersegel in Spielerfarbe, Riemen und
# kaisergelber Heckhütte; die Ulmer Schachtel (u_cog_v61), ein kantiger Donaukasten mit schräg gestreiften Wänden und Bretterhaus; die Große Donauzille (u_troop_v61) mit hochgezogenen Schnäbeln, Bänken und gestreifter Plane.
# Besatzung der Schaluppe (js/ships.js HULL): neben dem Geschütz [.36, .41, 1.0], vor dem Mast [−.3, .25, .55], Dach der Heckhütte .66 bei z −1,4.
from schiffe import *
from schiffe_polen import riemen22, laterne22
import oesterreicher as O61
from oesterreicher import KG, WEI, SOK, HOA, HOB, HOC, GRL, LS, MES, bx, edelweiss, krone, fenster61, fen61
LAE, LAE2, LAE3, TEER, WS = 0xb98a58, 0x9a6d42, 0x6b4a30, 0x3a302a, 0xf7f3ea
def planken61(top): return lambda j, i: top(i) if j == 0 else (mix(LAE, LAE2, (j * .45 + i * .17) % 1), 'v') if j < 3 else (TEER, 'v')
def zeichen61(k, P, r, art='edel'):
    """Edelweiß oder Krone auf dem Segel, beide Seiten; P(x, y, z) liefert den Punkt auf dem Tuch, z = Abstand davor"""
    for e in (1, -1):
        o = (lambda f: f if e > 0 else f[::-1])
        if art == 'edel':
            for i in range(8): a = i / 8 * TAU; q = r * (1 if i % 2 == 0 else .78); f = lambda b, s: P(math.sin(b) * s, math.cos(b) * s, .012 * e); k.add([P(0, 0, .014 * e), f(a + .27, q * .6), f(a, q), f(a - .27, q * .6)], [o((0, 1, 2)), o((0, 2, 3))], WS if i % 2 == 0 else 0xe6e2d6, jit=0)
            k.add([P(0, 0, .024 * e)] + [P(math.sin(i / 6 * TAU) * r * .24, math.cos(i / 6 * TAU) * r * .24, .02 * e) for i in range(6)], [o((0, (i + 1) % 6 + 1, i + 1)) for i in range(6)], MES, jit=0)
        else:
            V = [(-.7, -.5), (0, -.5), (.7, -.5), (1, .5), (.42, .05), (0, .8), (-.42, .05), (-1, .5), (0, .05)]; k.add([P(x * r, y * r, .013 * e) for x, y in V], [o(f) for f in ((0, 1, 8, 6), (1, 2, 4, 8), (2, 3, 4), (4, 5, 8), (8, 5, 6), (6, 7, 0))], MES, jit=0); k.add([P(x * r, y * r, .013 * e) for x, y in ((-.75, -.82), (0, -.82), (.75, -.82), (.72, -.6), (0, -.6), (-.72, -.6))], [o((0, 1, 4, 5)), o((1, 2, 3, 4))], MES, jit=0)
def aufrah(f, cy=2., wx=1.4, wy=1.1): return lambda x, y, z=0: (lambda q: (q[0], q[1], q[2] + z * 2.4))(f(2.5 + x / wx * 5, cy - y / wy * 4))
def wimpel61(k, p, l=.6):
    """Langer Wimpel in Spielerfarbe mit gelber Spitze"""
    x, y, z = p; Q = [(0, 0, .12), (.03, .4, .09), (0, .75, .055), (.03, 1., .0)]; [two(k, [(x + a, y, z - t * l), (x + a, y + b, z - t * l), (x + a2, y + b2, z - t2 * l), (x + a2, y, z - t2 * l)], [(0, 1, 2, 3)], c, mt(c)) for (a, t, b), (a2, t2, b2), c in zip(Q, Q[1:], (T, T, MES))]
def heckfahne(k, p, w=.55, l=.38):
    """Flagge am Heckstock: Spielerfarbe, gelber Saum, Krone"""
    x, y, z = p; k.rod(WS, (x, y - .32, z + .05), (x, y + l + .1, z - .08), .02, 5); k.ball(MES, (x, y + l + .12, z - .08), .032, 0); g = lambda u: .05 * math.sin(u * 7); U = [i / 4 * w for i in range(5)]; two(k, [(x + g(u), y + q * l, z - .1 - u) for u in U for q in (0, 1)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(4)], T, 't'); two(k, [(x + g(w), y, z - .1 - w), (x + g(w), y + l, z - .1 - w), (x + g(w) + .01, y + l, z - .15 - w), (x + g(w) + .01, y, z - .15 - w)], [(0, 1, 2, 3)], MES)
    for e in (1, -1): krone(k, (x + g(w / 2) + e * .03, y + l / 2, z - .1 - w / 2), .11, e * PI / 2)
def steuer61(k, a, b):
    """Langes Steuerruder, Blatt in Spielerfarbe"""
    a, b = Vector(a), Vector(b); k.rod(HOA, a, b, .024, 5); r = (b - a).normalized(); e = Vector((0, .05, 0)); two(k, [b - e, b + e, b + r * .36 + e * 1.7, b + r * .36 - e * 1.7], [(0, 1, 2, 3)], T, 't')
def drehscheibe(k, p, s=1.):
    """Schweres Geschütz auf Schlitten und Drehscheibe: Schiene im Halbkreis, Messingrohr mit Ringen"""
    with k.at(p, 0, s):
        lat(k, [(.5, 0), (.5, .045), (.42, .046), (.42, .06), (0, .06)], [HOB, 0x6a7078, HOB, HOA], 14, cap=False); [bx(k, LAE3, (e * .13, .06, .04), (.075, .12, .84)) for e in (1, -1)]; [bx(k, HOB, (0, .08, z), (.24, .07, .1)) for z in (-.3, .36)]
        for e in (1, -1): k.add([(e * .1, y, z) for y, z in ((.18, -.3), (.18, .2), (.36, .14), (.36, -.02), (.27, -.3))] + [(e * .165, y, z) for y, z in ((.18, -.3), (.18, .2), (.36, .14), (.36, -.02), (.27, -.3))], [(0, 1, 2, 3, 4)[::-e], (5, 6, 7, 8, 9)[::e]] + [((i + 1) % 5, i, 5 + i, 5 + (i + 1) % 5)[::e] for i in range(5)], T, 't', jit=.03)
        lat(k, [(0, -.5), (.04, -.48), (.045, -.43), (.115, -.38), (.12, -.1), (.105, -.08), (.095, .25), (.078, .62), (.1, .64), (.1, .7), (.055, .705)], [BRONZE, BRONZE, tint(BRONZE, 1.15), BRONZE, tint(BRONZE, 1.15), BRONZE, BRONZE, tint(BRONZE, 1.15), tint(BRONZE, 1.15), 0x1a1412], 9, (0, .375, .02), cap=0x1a1412, rx=PI / 2 - .06); k.rod(0x4a5058, (-.2, .345, .06), (.2, .345, .06), .026, 6); k.rod(LAE, (.0, .3, -.44), (.0, .12, -.72), .022, 4)
def u_war_v61(k):
    L = 4.2; h = rumpf(k, L, .62, .46, .1, .2, -.24, (.16, .06), planken61(lambda i: (T, 't')), deck=.25, n=14, e=9, strips=3, rail=MES, ends=(LAE3, LAE3), full=.34, pb=4); dais(k, h, (.42, .6, .78, .93), .41, .25, (LAE, LAE2), HOB, 4)
    for s in (1, -1): k.add([(s * (h.x(u, y) + .034), y, h.z(u, y)) for u in [-1 + i / 7 for i in range(1, 14)] for y in (.12, .19)], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1)[::-s] for i in range(12)], WS, jit=.02)
    drehscheibe(k, (.04, .41, 1.36), .92); [k.ball(0x3f434a, (-.42, .455, .96 + i * .085), .04, 0) for i in range(3)]; bx(k, HOB, (-.42, .41, 1.04), (.11, .02, .32))
    with k.at((0, 0, -1.4)):                                           # Heckhütte: kaisergelb mit grünen Läden, Deck darüber mit Reling in Spielerfarbe
        bx(k, KG, (0, .25, 0), (.78, .36, .8)); [bx(k, WS, (e * .385, .25, z), (.04, .37, .05)) for e in (1, -1) for z in (.39, -.39)]; bx(k, HOA, (0, .61, 0), (.92, .05, .88)); bx(k, GRL, (0, .26, .405), (.24, .31, .02)); [fen61(k, (e * .265, .36, .405), .13, .16, 0, False, True) for e in (1, -1)]; [fen61(k, (e * .394, .38, z), .13, .14, e * PI / 2, True, True) for e in (1, -1) for z in (.18, -.2)]
        [bx(k, T, (e * .44, .66, 0), (.035, .15, .86)) for e in (1, -1)]; [bx(k, MES, (e * .44, .81, 0), (.05, .022, .88)) for e in (1, -1)]; bx(k, T, (0, .66, -.42), (.86, .15, .035)); bx(k, MES, (0, .81, -.42), (.92, .022, .05))
    with k.at((0, 0, -2.16), PI): Q = ((-.36, .3), (.36, .3), (.42, .66), (.26, .84), (0, .92), (-.26, .84), (-.42, .66)); k.add([(x, y, .02) for x, y in Q], [tuple(range(7))], KG, jit=0); k.add([(x, y, z) for z in (.02, -.2) for x, y in Q], [((i + 1) % 7, i, 7 + i, 7 + (i + 1) % 7) for i in range(7)] + [tuple(range(13, 6, -1))], LAE2, jit=.02); k.tube(MES, [(x, y, .02) for x, y in ((-.36, .3), (-.42, .66), (-.26, .84), (0, .92), (.26, .84), (.42, .66), (.36, .3))], .022, 4); krone(k, (0, .66, .035), .15); [fen61(k, (e * .2, .36, .03), .13, .17, 0, False, False) for e in (1, -1)]
    heckfahne(k, (0, 1.16, -2.06)); laterne22(k, (.36, 1.02, -1.98)); steuer61(k, (.42, .98, -1.55), (.62, -.12, -2.2)); cask(k, (.3, .25, -.72), .5); cask(k, (-.32, .25, -.74), .5); [bx(k, HOA, (0, .3, z), (1.08, .035, .1)) for z in (-.42, -.1, .22)]; riemen22(k, h, L, .3, 6, -.9, .29, .6, -.42)
    def m(k):
        f = lateiner(k, 0, 2.15, 2.3, .28, .7, (T, T), 't', .42, None, .046, HOB, 5); k.ball(MES, (0, 2.18, 0), .04, 0); wimpel61(k, (0, 2.0, -.02), .6); O, X, Y = Vector(f(2.35, 1.75)), Vector(f(3.35, 1.75)) - Vector(f(1.35, 1.75)), None; c = O; y_ = Vector((0, 1, 0)); z_ = Vector((0, 0, -1))
        def P(x, y, z=0):
            q = c + z_ * x + y_ * y; b = min(((Vector(f(i / 4, j / 4)) - q) for i in range(4, 15) for j in range(2, 13)), key=lambda d: d.y ** 2 + d.z ** 2); return (q.x + b.x + z * 2.2, q.y, q.z)
        zeichen61(k, P, .3)
    bx(k, HOB, (0, .25, .32), (.2, .1, .2)); mast_(k, m, .27, .32)
def kasten(k, S, D, n=13):
    """Kantiger Flachbodenkahn: S = Querschnitte (z, halbe Breite, Boden, Bord) vom Heck zum Bug, Wände oben schräg gestreift, innen Bretter"""
    m = len(S)
    for s in (1, -1):
        for (z0, w0, b0, t0), (z1, w1, b1, t1) in zip(S, S[1:]):
            y0, y1 = max(b0, .02), max(b1, .02); N = max(1, round((z1 - z0) / .3)); L = lambda t, a, b: a + (b - a) * t; k.add([(s * w0, b0, z0), (s * w1, b1, z1), (s * w1, y1, z1), (s * w0, y0, z0)], [(0, 1, 2, 3)[::-s]], TEER, jit=.03)
            sl = .5 / N if N > 1 else 0; E = [i / N for i in range(N + 1)]; B = [min(1, max(0, e + sl)) for e in E]; A = [min(1, max(0, e - sl)) for e in E]; A[0], A[-1], B[0], B[-1] = 0, 1, 0, 1
            for i in range(N): c = T if i % 2 == 0 else WS; k.add([(s * (L(A[i], w0, w1) + .004), L(A[i], y0, y1), L(A[i], z0, z1)), (s * (L(A[i + 1], w0, w1) + .004), L(A[i + 1], y0, y1), L(A[i + 1], z0, z1)), (s * (L(B[i + 1], w0, w1) + .004), L(B[i + 1], t0, t1), L(B[i + 1], z0, z1)), (s * (L(B[i], w0, w1) + .004), L(B[i], t0, t1), L(B[i], z0, z1))], [(0, 1, 2, 3)[::-s]], c, mt(c), jit=.02)
            k.add([(s * (w0 - .06), min(D, t0), z0), (s * (w1 - .06), min(D, t1), z1), (s * (w1 - .06), t1, z1), (s * (w0 - .06), t0, z0)], [(0, 1, 2, 3)[::s]], LAE2, jit=.04); k.beam(LAE3, (s * (w0 - .025), t0 + .015, z0), (s * (w1 - .025), t1 + .015, z1), .1, .045, 0)
    [k.add([(-w0, b0, z0), (w0, b0, z0), (w1, b1, z1), (-w1, b1, z1)], [(0, 1, 2, 3)], TEER, jit=.02) for (z0, w0, b0, t0), (z1, w1, b1, t1) in zip(S, S[1:])]
    for (z, w, b, t), e in ((S[0], -1), (S[-1], 1)): k.add([(-w, b, z), (w, b, z), (w, t, z), (-w, t, z)], [(0, 1, 2, 3)[::e]], T, 't', jit=.02); k.add([(-w, b, z - e * .02), (w, b, z - e * .02), (w, t, z - e * .02), (-w, t, z - e * .02)], [(0, 1, 2, 3)[::-e]], LAE2, jit=.02); k.beam(LAE3, (-w - .02, t + .015, z), (w + .02, t + .015, z), .09, .05, 0)
    z0, z1 = S[0][0] + .02, S[-1][0] - .02; hb = lambda z: next((a[1] + (b[1] - a[1]) * (z - a[0]) / (b[0] - a[0]) for a, b in zip(S, S[1:]) if a[0] <= z <= b[0]), S[-1][1]) - .05
    for i in range(n): a, b = z0 + (z1 - z0) * i / n, z0 + (z1 - z0) * (i + 1) / n; k.add([(-hb(a), D, a), (hb(a), D, a), (hb(b), D, b), (-hb(b), D, b)], [(3, 2, 1, 0)], mix(LAE, 0xd0a673, (i * .39) % 1), jit=.02)
def u_cog_v61(k):                                                       # Ulmer Schachtel
    D = .32; kasten(k, [(-2.02, .5, .3, .66), (-1.55, .72, -.24, .54), (1.4, .72, -.24, .54), (2.05, .46, .28, .7)], D)
    with k.at((0, D, -.72)):                                            # Bretterhaus mit Schindeldach
        w, hh, d = 1.02, .52, 1.3; bx(k, LAE, (0, 0, 0), (w, hh, d)); [bx(k, LAE3, (e * w / 2, 0, z), (.05, hh, .05)) for e in (1, -1) for z in (d / 2, 0, -d / 2)]; [bx(k, LAE2, (e * (w / 2 + .004), y, 0), (.012, .02, d)) for e in (1, -1) for y in (.13, .4)]; bx(k, GRL, (-.22, 0, d / 2 + .005), (.26, .42, .03)); [fen61(k, (.24, .28, e * d / 2), .18, .18, 0 if e > 0 else PI, True, True) for e in (1, -1)]; [fen61(k, (e * w / 2, .28, z), .18, .17, e * PI / 2, True, True) for e in (1, -1) for z in (.32, -.32)]
        for e in (1, -1): V = [(e * .64, hh - .06, z) for z in (-.76, .76)] + [(0, hh + .34, z) for z in (.76, -.76)]; k.add([V[0], V[1], V[2], V[3]], [(0, 1, 2, 3)[::-e]], LS, jit=.03); k.add([(x, y - .04, z) for x, y, z in V], [(0, 1, 2, 3)[::e]], LAE3, jit=.02); [k.beam(HOB, (e * .64 * (1 - t), hh - .06 + .4 * t + .012, -.77), (e * .64 * (1 - t), hh - .06 + .4 * t + .012, .77), .03, .02, 0) for t in (.33, .66)]; k.beam(T, (e * .625, hh - .045, -.77), (e * .625, hh - .045, .77), .07, .05, 0, 't')
        for e in (1, -1): k.add([(-w / 2, hh, e * d / 2), (w / 2, hh, e * d / 2), (0, hh + .32, e * d / 2)], [(0, 1, 2)[::e]], LAE2, jit=.02); [k.beam(T, (q * .66, hh - .08, e * .765), (0, hh + .345, e * .765), .05, .07, 0, 't') for q in (1, -1)]
        k.beam(HOB, (0, hh + .35, -.78), (0, hh + .35, .78), .07, .05, 0); edelweiss(k, (0, hh + .13, d / 2 + .012), .1); bx(k, 0xb5623c, (.24, hh + .1, -.3), (.13, .36, .13)); bx(k, WS, (.24, hh + .46, -.3), (.17, .03, .17))
    [cask(k, p, .62) for p in ((.5, D, .18), (.52, D, .48), (-.5, D, .3))]; crate(k, (-.48, D, .62), .22, .18); [k.blob(0xe2d2ac, (x, D + .1, z), (.11, .1, .13), 0, .06) for x, z in ((-.18, 1.52), (.12, 1.55))]; laterne22(k, (.0, 1.02, -1.9)); bx(k, HOB, (0, D, -1.82), (.05, .55, .05)); steuer61(k, (.12, 1.0, -1.3), (.2, -.1, -2.4)); steuer61(k, (-.14, .98, 1.55), (-.3, -.06, 2.35))
    class H_: x = staticmethod(lambda u, y: .72)
    riemen22(k, H_, 4, D + .16, 3, .1, .5, .62, -D * 1.35)
    def m(k): f = rah(k, 0, 1.95, 1.2, 1.12, 1.72, .92, .24, None, False, .042, False, WS); zeichen61(k, aufrah(f, 2., 1.16, .8), .24, 'krone'); wimpel61(k, (0, 1.95, 0), .6); k.ball(MES, (0, 1.98, 0), .04, 0)
    bx(k, HOB, (0, D, .72), (.2, .1, .2)); mast_(k, m, D, .72)
def u_troop_v61(k):                                                     # Große Donauzille mit Bänken und Plane
    L, W, D = 5.5, 1.0, .5; h = rumpf(k, L, W, D + .2, .55, .5, -.24, (.42, .36), planken61(lambda i: (T, 't') if i % 3 else (WS, 'v')), deck=D, n=14, e=2.5, strips=3, rail=LAE3, ends=(LAE3, LAE3), full=.36, pb=3)
    for q in (1, -1): x, y, z = bug(h, q); k.beam(LAE3, (0, y - .3, z - q * .1), (0, y + .2, z + q * .12), .1, .1, 0); k.ball(MES, (0, y + .24, z + q * .13), .07, 0); edelweiss(k, (.055, y + .05, z + q * .03), .08, PI / 2); edelweiss(k, (-.055, y + .05, z + q * .03), .08, -PI / 2)
    b, z0, d = .8, -1.5, .56; A = [(math.cos(a) * b, math.sin(a) * .62) for a in [i / 8 * PI for i in range(9)]]                          # Plane auf Reifen
    for j in range(4):
        za, zb = z0 - d + j * d / 2, z0 - d + (j + 1) * d / 2; c = T if j % 2 == 0 else WS; [k.add([(A[i][0], D + .24 + A[i][1], za), (A[i + 1][0], D + .24 + A[i + 1][1], za), (A[i + 1][0], D + .24 + A[i + 1][1], zb), (A[i][0], D + .24 + A[i][1], zb)], [(0, 1, 2, 3), (3, 2, 1, 0)], c, mt(c), jit=.02) for i in range(8)]
    [k.tube(LAE3, [(b, D, z0 + e * d)] + [(x * 1.01, D + .24 + y * 1.01, z0 + e * d) for x, y in A] + [(-b, D, z0 + e * d)], .022, 4) for e in (1, 0, -1)]; [k.beam(LAE3, (e * b, D + .24, z0 - d), (e * b, D + .24, z0 + d), .04, .04, 0) for e in (1, -1)]; bx(k, HOA, (0, D + .16, z0 - .1), (1.3, .04, .2)); [cask(k, (e * .5, D, z0 + .3), .6) for e in (1, -1)]
    [(bx(k, HOA, (0, D + .13, z), (2 * h.x(z / L * 2, D + .1) - .08, .04, .17)), [bx(k, LAE3, (e * .55, D, z), (.06, .13, .12)) for e in (1, -1)]) for z in (-.62, -.15, .38, .84)]; [(k.rod(LAE2, (.8, D, -.45 + i * .11), (.86, D + .62, -.5 + i * .11), .014, 4), k.cone(STEEL, (.86, D + .62, -.5 + i * .11), .014, .18, 3)) for i in range(5)]
    lat(k, [(.14, 0), (.14, .04), (.135, .2), (.14, .24)], [MES, T, MES], 9, (.12, D, 1.92), cap=0xf4ead2); cask(k, (-.2, D, 1.95), .6); laterne22(k, (0, D + .92, -2.35)); bx(k, HOB, (0, D, -2.27), (.05, .85, .05)); steuer61(k, (.2, 1.3, -1.98), (.42, -.12, -3.1)); riemen22(k, h, L, D + .12, 5, -.2, .44, .66, -D * .95)
    def m(k): f = rah(k, 0, 2.6, 1.78, 1.66, 2.3, 1.1, .32, None, False, .05, False, WS); zeichen61(k, aufrah(f, 2., 1.7, 1.2), .42); wimpel61(k, (0, 2.6, 0), .9); k.ball(MES, (0, 2.63, 0), .05, 0)
    bx(k, HOB, (0, D, .1), (.24, .1, .24)); mast_(k, m, D, .1)
ALL = {'u_war_v61': lift(u_war_v61), 'u_cog_v61': lift(u_cog_v61), 'u_troop_v61': lift(u_troop_v61)}
