# Schiffe von Volk 60 Portugiesen (Gruppe m60) aus dem Baukasten schiffe.py: die Karavelle mit zwei gestreiften Lateinersegeln, einem Rahsegel mit Armillarsphäre und hohem rundem Heckaufbau (u_war_v60),
# die Barca vom Douro, ein flacher Flusskahn mit hochgezogenen Steven, Weinfässern, Steuerbühne und langem Ruder (u_cog_v60), und die große Nau mit Kastellen, Mastkorb und drei Masten (u_troop_v60). Keine Kreuze.
from schiffe import *
from schiffe_polen import laterne22
import portugiesen as P
from portugiesen import KALK, LEI, BLAU, BLAU2, LIOZ3, LIOZ2, MES, HO, HO2, HOD, HOH, KURK, ROTP, bx, fl, mt
EI, EI2, DUN = 0xb07a48, 0x93623a, 0x4a3222
def planken(top, zwei=None): return lambda j, i: top(i) if j == 0 else (LEI, 'v') if j == 1 and zwei else (mix(EI, EI2, (j * .45 + i * .17) % 1), 'v') if j < 4 else (mix(DUN, HO2, (i * .37) % 1), 'v')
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
def sphaerensegel(k, f, nx, ny, w, h, r, y=0.):
    """Armillarsphäre im Rahsegel: heller Reif und Meridian, goldener Gleicher"""
    n = 10; q = lambda L, g=1.: [(a * r, b * r + y) for a, b in L]; R = lambda i, u, v=1.: (math.sin(i / n * TAU) * u * v, math.cos(i / n * TAU) * u); segelbild(k, f, nx, ny, w, h, [q([R(i, 1), R(i, .82), R(i + 1, .82), R(i + 1, 1)]) for i in range(n)] + [q([R(i, .9, .5), R(i, .82, .3), R(i + 1, .82, .3), R(i + 1, .9, .5)]) for i in range(n)] + [q([(-.09, .98), (.09, .98), (0, 1.35)]), q([(-.08, -1.35), (.08, -1.35), (.05, -.98), (-.05, -.98)]), q([(-.32, -1.46), (.32, -1.46), (.32, -1.32), (-.32, -1.32)])], LEI)
    B = [(x, .2 * x - .3 * (1 - x * x)) for x in (-.93, -.35, .3, .93)]; segelbild(k, f, nx, ny, w, h, [q([(a[0], a[1] - .1), (c[0], c[1] - .1), (c[0], c[1] + .1), (a[0], a[1] + .1)]) for a, c in zip(B, B[1:])], MES, o=.026)
def kastell(k, h, z0, z1, y0, y1, aus=.05, form=(1, 1, .9, .62), gel=.17, C=(EI, T, EI2), fenster=True, mind=.0, hinten=False):
    """Aufbau, der der Rumpfform folgt, am Ende rund: farbige Gänge, Fenster, Deck in Höhe y1, Geländer. z0 = Seite zur Schiffsmitte, z1 = Ende"""
    m = len(form); Z = [z0 + (z1 - z0) * t for t in (0, .5, .82, 1.)]; X = [max(mind, h.x(min(1, max(-1, z / h.L * 2)), min(y0, h.top(z / h.L * 2)))) * q + aus * q for z, q in zip(Z, form)]; s = 1 if z1 > z0 else -1; P_ = [(x, z) for x, z in zip(X, Z)] + [(-x, z) for x, z in zip(X[::-1], Z[::-1])]; N = len(P_); H = [y0 + (y1 - y0) * i / len(C) for i in range(len(C) + 1)]
    zm = (z0 + z1) / 2
    def band(P0, ya, yb, c, o=0., zu=True):
        P0 = [(x, zm + (z - zm) * (1 + o)) for x, z in P0]
        for i in range(N if zu else N - 1):
            a, b = P0[i], P0[(i + 1) % N]; V = [(a[0] * (1 + o), ya, a[1]), (b[0] * (1 + o), ya, b[1]), (b[0] * (1 + o), yb, b[1]), (a[0] * (1 + o), yb, a[1])]; k.add(V, [(0, 1, 2, 3) if s < 0 else (3, 2, 1, 0)], c, mt(c), jit=.03)
    [band(P_, H[i], H[i + 1], c) for i, c in enumerate(C)]; band(P_, y1 - .02, y1 + .015, MES, .03); k.add([(x, y1 + .005, z) for x, z in P_], [tuple(range(N)) if s > 0 else tuple(range(N))[::-1]], 0xd2a86c, jit=.02)
    for i in range(N - 1):
        (a, b), (c, d) = P_[i], P_[i + 1]; k.beam(LEI, (a, y1 + gel, b), (c, y1 + gel, d), .035, .03, 0); k.beam(T, (a, y1 + gel * .5, b), (c, y1 + gel * .5, d), .02, .06, 0, m='t')
        for t in (0, .5): x, z = a + (c - a) * t, b + (d - b) * t; k.rod(HO2, (x, y1, z), (x, y1 + gel, z), .017, 4)
    if fenster:
        yf = (H[0] + H[1]) / 2 + .0
        for e in (1, -1):
            for t in (.28, .72): x, z = X[0] + (X[1] - X[0]) * t, Z[0] + (Z[1] - Z[0]) * t; k.box(MES, (e * (x + .003), H[0] + .03, z), (.02, (H[1] - H[0]) * .85, .13), b=0); k.box(0xffd98a, (e * (x + .009), H[0] + .045, z), (.02, (H[1] - H[0]) * .62, .09), b=0, m='g')
        hinten and [(k.box(MES, (q * X[3] * .5, H[0] + .03, Z[3] + s * .003), (.14, (H[1] - H[0]) * .85, .02), b=0), k.box(0xffd98a, (q * X[3] * .5, H[0] + .045, Z[3] + s * .009), (.1, (H[1] - H[0]) * .62, .02), b=0, m='g')) for q in (1, -1)]
    return X, Z
def treppe(k, p, h, t, w=.26):
    """Niedergang mit Wangen, steigt nach −z an"""
    with k.at(p): [k.beam(HO2, (q * w / 2, 0, 0), (q * w / 2, h, -t), .025, .06, 0) for q in (1, -1)]; n = max(3, round(h / .13)); [k.box(HOH, (0, h * (i + .5) / n, -t * (i + .5) / n), (w, .02, .07), b=0) for i in range(n)]
def tauwerk(k, h, y, s_=.022, n=12, u0=-.86, u1=.86):
    """Tauleiste an beiden Bordwänden"""
    for s in (1, -1): P.schlauch(k, [LIOZ3, LIOZ2] * n, [h.q(u0 + (u1 - u0) * i / (2 * n), h.top(u0 + (u1 - u0) * i / (2 * n)) - y, .032, s) for i in range(2 * n + 1)], [s_ * (1.1 if i % 2 else .8) for i in range(2 * n + 1)], 3)
def wanten(k, x, y0, y1, z, d=.2):
    """Wanten mit Webeleinen als schmales Dreieck je Seite"""
    for q in (1, -1): [ropeline(k, [(q * x, y0, z + e * d), (q * .03, y1, z)], .008) for e in (1, 0, -1)]; [ropeline(k, [(q * (x + (.03 - x) * t), y0 + (y1 - y0) * t, z - d * (1 - t)), (q * (x + (.03 - x) * t), y0 + (y1 - y0) * t, z + d * (1 - t))], .006) for t in (.22, .44, .64)]
def u_war_v60(k):                                                       # Karavelle
    h = rumpf(k, 4.0, .54, .46, .26, .2, -.36, (.42, .1), planken(lambda i: (T, 't'), True), deck=.25, n=14, e=3., rail=HO2, ends=(DUN, EI2), full=.52, pb=2.4, strips=4)
    stem(k, h, 1, DUN, .05, .16); k.box(DUN, (0, -.34, -1.95), (.05, .86, .2), b=0); tauwerk(k, h, .15)
    kastell(k, h, -.98, -2.02, .34, .8, .05, (1, 1.04, .98, .66), .16, (EI, T, LEI)); kastell(k, h, .98, 1.72, .36, .6, .02, (1, 1, .95, .5), .12, (EI, T), False)
    treppe(k, (0, .25, -.62), .55, .36); laterne22(k, (0, .98, -2.05)); P.armillar(k, (0, 1.24, -2.0), .09)
    for s in (1, -1):
        for z in (-.55, .1, .62): x = s * h.x(z / 2, .3); k.box(0x1a1412, (x + s * .012, .3, z), (.03, .1, .12), b=0); k.box(T, (x + s * .05, .42, z), (.1, .016, .14), (0, 0, s * .35), b=0, m='t'); k.rod(BRONZE, (x - s * .05, .345, z), (x + s * .14, .35, z), .03, 6, .85)
    k.rod(HO, (0, .66, 1.75), (0, .98, 2.62), .032, 5, .6); cask(k, (-.24, .25, .3), .5); cask(k, (-.27, .25, .55), .5); k.cyl(ROPE, (.22, .25, .55), .09, .06, 8)
    def m(k):
        lateiner(k, -.02, 2.3, 2.3, .3, .72, (T, T), 't', .55, LEI, .046, HO2, 6); pennon(k, (0, 2.3, -.02), .6, .18); k.ball(MES, (0, 2.32, -.02), .04, 0)
        with k.at((0, .55, 0)): lateiner(k, -1.3, 1.6, 1.3, .2, .72, (T, T), 't', .72, LEI, .034, HO2, 5); k.ball(MES, (0, 1.62, -1.3), .035, 0)
        f = rah(k, .9, 2.1, 1.25, 1.15, 1.95, 1.1, .3, None, False, .04, False, None, HO2, MES); sphaerensegel(k, f, 5, 4, 1.2, .85, .27, .0); wanten(k, .5, .22, 1.9, -.02)
    mast_(k, m, .25, .0); oars(k, 1, (.52, .42, 0), (-.7, -.25, .3, .75), (-.2, .06), (.62, -.5), .017, HOH); oars(k, -1, (.52, .42, 0), (-.7, -.25, .3, .75), (-.2, .06), (.62, -.5), .017, HOH)
def u_cog_v60(k):                                                       # Barca vom Douro
    W, D = .66, .32; h = Hull(4.1, lambda u: W * (1 - .93 * abs(u) ** 2.9), lambda u: D + .16 + (.62 if u > 0 else .5) * abs(u) ** 3.2, lambda u: -.2 + .42 * abs(u) ** 3, .8, (.3, .3)); shell(k, h, planken(lambda i: (T, 't'), True), 14, 4, D, .05, .02, strips=5, rail=HO2, ends=(DUN, DUN)); [stem(k, h, q, DUN, .045, .14) for q in (1, -1)]
    for i, (x, z, y) in enumerate([(x, z, 0) for z in (-.02, -.32, -.62) for x in (-.27, 0, .27)] + [(x, z, .24) for z in (-.17, -.47) for x in (-.14, .14)]):
        with k.at((x, D + .14 + y, z)): lat(k, [(.1, -.16), (.135, -.06), (.135, .06), (.1, .16)], [(HO, HO2)[i % 2], T if i % 4 == 1 else HO, (HO, HO2)[i % 2]], 8, cap=DUN, rx=PI / 2, m=None); lat(k, [(.1, .16), (.0, .158)], DUN, 8, cap=False, rx=PI / 2 + PI)
    y = D + .62; [k.rod(HO2, (q * .3, D, z), (q * .26, y, z), .028, 5) for q in (1, -1) for z in (-.92, -1.42)]; k.box(HOH, (0, y, -1.17), (.66, .04, .64), b=0); [k.beam(T, (q * .32, y + .16, -1.47), (q * .32, y + .16, -.87), .03, .05, 0, m='t') for q in (1, -1)]; [k.rod(HO2, (q * .32, y, z), (q * .32, y + .16, z), .016, 4) for q in (1, -1) for z in (-.88, -1.46)]; [k.box(HO, (.0, D + .12 + i * .13, -.84 + .0 * i), (.26, .025, .04), b=0) for i in range(4)]; [k.rod(HO2, (q * .13, D, -.84), (q * .13, y, -.84), .016, 4) for q in (1, -1)]
    a, b = (0, y + .34, -1.02), (0, -.12, -2.72); k.rod(HOH, a, b, .03, 6); r = (Vector(b) - Vector(a)).normalized(); e = Vector((0, -r.z, r.y)) * .11; B = Vector(b); two(k, [tuple(q) for q in (B - r * .62 + e * .25, B + r * .1 + e, B + r * .1 - e, B - r * .62 - e * .25)], [(0, 1, 2, 3)], T, 't'); k.rod(HO2, (0, y, -1.4), (0, y + .27, -1.4), .025, 4)
    cask(k, (0, D, 1.35), .6); k.cyl(ROPE, (.22, D, .52), .09, .06, 8)
    def m(k):
        f = rah(k, 0, 2.5, 1.7, 1.5, 2.1, .8, .36, None, False, .05, True, None, HO2, MES)
        for y_ in (.3, 0, -.3): n = 7; X = [(-.6 + 1.2 * i / n) for i in range(n + 1)]; w = lambda i: y_ + (.05 if i % 2 else -.05); segelbild(k, f, 5, 4, 1.6, 1.25, [[(X[i], w(i) - .045), (X[i + 1], w(i + 1) - .045), (X[i + 1], w(i + 1) + .045), (X[i], w(i) + .045)] for i in range(n)], LEI)
        k.ball(MES, (0, 2.53, 0), .05, 0)
    mast_(k, m, D, .32); [oars(k, q, (.6, D + .2, 0), (.35, .75, 1.1), (-.22, .1), (.68, -.5), .02, HOH, bl=.2, bw=.07) for q in (1, -1)]
def u_troop_v60(k):                                                     # Große Nau
    W, D = .98, .5; h = Hull(5.4, lambda u: W * (1 - .92 * abs(u) ** 3.2), lambda u: D + .24 + (.4 if u > 0 else .34) * abs(u) ** 2.6, lambda u: -.42 + .24 * abs(u) ** 4, .55, (.42, .12)); shell(k, h, planken(lambda i: (T, 't'), True), 16, 5, D, .06, .024, strips=5, rail=HO2, ends=(DUN, EI2)); stem(k, h, 1, DUN, .065, .16); k.box(DUN, (0, -.4, -2.62), (.07, 1.15, .24), b=0); tauwerk(k, h, .2, .03, 9)
    kastell(k, h, -1.35, -2.72, .7, 1.22, .05, (1, 1.03, .96, .7), .17, (EI, T, LEI, EI)); kastell(k, h, -1.98, -2.74, 1.22, 1.56, .0, (.92, .92, .86, .62), .17, (EI2, T), True, .3, True); kastell(k, h, 1.72, 2.62, .72, 1.12, .06, (1, 1.05, 1.1, .75), .16, (EI, T, LEI), False, mind=.18)
    [treppe(k, (q * .42, D, -.92), .72, .43) for q in (1, -1)]; laterne22(k, (0, 1.78, -2.78)); P.armillar(k, (0, 2.1, -2.7), .13); k.rod(HO, (0, 1.15, 2.5), (0, 1.62, 3.45), .045, 6, .6)
    for s in (1, -1):
        for z in (-1.0, -.45, .1, .65, 1.2): x = s * h.x(z / 2.7, .3); k.box(0x1a1412, (x + s * .012, .24, z), (.03, .13, .15), b=0); k.box(T, (x + s * .06, .39, z), (.12, .018, .17), (0, 0, s * .35), b=0, m='t'); k.rod(BRONZE, (x - s * .05, .3, z), (x + s * .16, .305, z), .036, 6, .85)
    def m(k):
        f = rah(k, 0, 3.1, 1.95, 1.85, 2.45, 1.15, .42, None, False, .065, True, None, HO2, MES); sphaerensegel(k, f, 5, 4, 1.9, 1.3, .42, .02); lat(k, [(.12, 2.55), (.2, 2.72), (.2, 2.76)], [HO, T], 8, cap=HOH)
        g = rah(k, 1.55, 2.3, 1.35, 1.25, 2.1, 1.2, .3, LEI, False, .05, False, None, HO2, MES)
        with k.at((0, .72, 0)): lateiner(k, -1.75, 1.75, 1.75, .24, .72, (T, T), 't', .5, LEI, .042, HO2, 5); k.ball(MES, (0, 1.77, -1.75), .04, 0)
        k.ball(MES, (0, 3.13, 0), .055, 0); wanten(k, .88, .24, 2.5, -.05, .3)
    mast_(k, m, D, .0); [oars(k, q, (W, D + .2, 0), (-.75, -.2, .35, .9), (-.24, .08), (.6, -.72), .024, HOH, bl=.22, bw=.08) for q in (1, -1)]
ALL = {'u_war_v60': lift(u_war_v60), 'u_cog_v60': lift(u_cog_v60), 'u_troop_v60': lift(u_troop_v60)}
