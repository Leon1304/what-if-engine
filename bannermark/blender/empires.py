# Zwei Reiche der Antike, frei nach der Geschichte: 8 Römer, 9 Spartaner. Haupthallen, Wohnhäuser, Volksbau, alle übrigen Bauten, Mauern und Figuren.
# Namen wie in nations.py/halls.py/units.py. Aufbau: Werkzeuge · Römer (Baukasten, Bauten) · Spartaner (Baukasten, Bauten) · Figuren · ALL
from common import *
from mathutils import Vector
from units import SK, SK2, HIP, SHO, SX, LEA, LEA2, IRN, STL, two, legs, torso, head, cape, arm, spearw, swordw, soldier, archer, quiver, U
from nations import gnd, mt, pl, qd, dg, bx, qz, slope, cf, lat, bar, sck, jug, crt, lg, stp, brt, disc, rng, arrows, rings, spr, axe, swd, stand_, nag, trough, book, lamp, lampost, sand, rad, boxen, heil, kessel, beet, karre, onager, net, poll, steg, see, amb, palis
V3 = Vector
BRZ, BRZ2, MARM, MARM2, PUTZ, ZIEG, ZIEG2, SOCK = 0xc98a3a, 0xe0aa58, 0xfff5e2, 0xe6d9c0, 0xffe7bc, 0xc46c46, 0xa65536, 0xa8402e
DUNK, LEDER, G8, G9 = 0x2b1c14, 0xe6d5ae, 0xb8a274, 0xc4b184
KALK, KALK2, KALK3, BALK, LEHMD = 0xe9e0cb, 0xd6cab0, 0xbcae90, 0x7a5532, 0xcdb68c
S8, S9 = (0xd8734a, 0xc35d3a, 0xe69a68, .12), (0xc4704a, 0xab5b3c, 0xd9986c, .14)                     # Dachziegel: Farbe, zweite, seltene, deren Anteil
# ====================================================================== Werkzeuge
def bod(k, w, d, c, n=20, tu=4, st=3):
    """Boden unter dem Bau: fast rechteckig mit unregelmäßigem Rand, flach genug für Figuren"""
    k.ao = 1.05; k.aos = .54; P = []
    for i in range(n): a = (i + .5) / n * TAU; x, z = math.cos(a), math.sin(a); m = 1 / max(abs(x) / (w / 2), abs(z) / (d / 2)); e = min(m, (m * .9 + .055 * min(w, d))) * k.R(.965, 1.); P.append((x * e, z * e))
    R = [(1., -.02), (.965, .03), (.7, .038), (.32, .044)]
    for j in range(3): (f, y), (g, u) = R[j], R[j + 1]; k.add([(x * f, y, z * f) for x, z in P] + [(x * g, u, z * g) for x, z in P], [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], tint(c, 1 + j * .04), jit=.05)
    k.add([(x * .32, .044, z * .32) for x, z in P], [tuple(reversed(range(n)))], tint(c, 1.14))
    for _ in range(st): x, z = k.pick(P); k.rock(mix(STONE, c, .4), (x * .93, 0, z * .93), k.R(.04, .075), 6)
    for _ in range(tu): x, z = k.pick(P); tuft(k, (x * .965, 0, z * .965), k.R(.8, 1.1))
def zfl(k, A, B, C, D, S, rows=3, tw=.28, band=None, ante=None):
    """Ziegelfläche: flache Platten in Reihen, darüber durchlaufende Deckziegel. A, B unten links und rechts, C, D oben rechts und links (von außen gesehen). band(u, reihe) → Spielerfarbe"""
    a, b, e, d = V3(A), V3(B), V3(C), V3(D); X = b - a; W = X.length; X /= W; Y = (d + e) / 2 - (a + b) / 2; Y -= X * Y.dot(X); H = Y.length; Y /= H; N = X.cross(Y); xl, xr = (d - a).dot(X), (e - a).dot(X); c, c2, c3, q3 = S
    P = lambda x, y, o=0.: a + X * x + Y * y + N * o; cl = lambda x, y: min(max(x, xl * y / H), W + (xr - W) * y / H); n = max(1, round(W / tw)); w = W / n; own = lambda u, i: bool(band and band(u, i)); F = (0, 1, 2) if xr - xl < 1e-3 else (0, 1, 2, 3); k.add([a, b, e, d], [F, tuple(reversed(F))], mix(c, 0x1c120c, .6), jit=0)
    for i in range(rows):
        y0, y1 = H * i / rows, H * (i + 1) / rows
        for j in range(n):
            p0, p1, q0, q1 = cl(j * w, y0), cl(j * w + w, y0), cl(j * w, y1), cl(j * w + w, y1); lo, up = p1 - p0 > .01, q1 - q0 > .01
            if not lo and not up: continue
            t = own((j + .5) / n, i); k.add([P(p0, y0), P(p1, y0), P(p1, y0, .04), P(p0, y0, .04), P(q1, y1, .008), P(q0, y1, .008)], ([(0, 1, 2, 3)] if lo else []) + [(3, 2, 4, 5) if lo and up else (3, 2, 4) if lo else (2, 4, 5)], T if t else mix(c, c2, k.R()) if k.r.random() > q3 else c3, 't' if t else 'v', jit=.02 if t else .06)
    for j in range(n + 1):
        x = j * w; h = H * min(1, x / xl if xl > .02 and x < xl else 1, (W - x) / (W - xr) if W - xr > .02 and x > xr else 1)
        if h < .12: continue
        t = own((j - .5) / n if j else .5 / n, rows // 2) and own((j + .5) / n if j < n else (n - .5) / n, rows // 2); k.add([P(x - .04, -.02, .01), P(x + .04, -.02, .01), P(x, -.02, .085), P(x - .04, h, .01), P(x + .04, h, .01), P(x, h, .075)], [(0, 1, 2), (1, 4, 5, 2), (3, 0, 2, 5)], T if t else tint(c, 1.06), 't' if t else 'v', jit=.02 if t else .06)
        if ante and 0 < j < n and j % 2 == 0: q = P(x, -.035, .01); k.add([q + X * u + V3((0, v, 0)) for u, v in ((-.045, -.02), (.045, -.02), (.06, .06), (0, .14), (-.06, .06))], [(0, 1, 2, 3, 4)], ante)
def zd(k, p, w, d, h, over=.14, ry=0, rows=3, tw=.28, band=None, S=S8, eo=None, ante=None, geis=MARM, sides=(1, -1)):
    """Satteldach aus Ziegeln, First entlang x; p = Mitte auf Traufhöhe"""
    eo = over if eo is None else eo; W, D = w + 2 * eo, d / 2 + over; y0 = -h * over / (d / 2)
    with k.at(p, ry), k.at((0, .045, 0)):
        for s in sides: hid = s < 0 and not ry; zfl(k, (-s * W / 2, y0, s * D), (s * W / 2, y0, s * D), (s * W / 2, h, 0), (-s * W / 2, h, 0), S, max(2, rows - 1) if hid else rows, tw * 1.5 if hid else tw, band and (band if s > 0 else lambda u, i: band(1 - u, i)), ante if not hid else None)
        geis and [k.beam(geis, (x, y0 - .085, s * D), (x, h - .06, 0), .06, .08, 0) for x in (.03 - W / 2, W / 2 - .03) for s in sides]; k.rod(tint(S[0], .86), (-W / 2 - .02, h + .035, 0), (W / 2 + .02, h + .035, 0), .06, 5)
def zw(k, p, w, d, h, over=.14, ry=0, rows=3, tw=.28, band=None, S=S8, e=None, ante=None):
    """Walm- oder Zeltdach aus Ziegeln; p = Mitte auf Traufhöhe"""
    if w < d - .01: return zw(k, p, d, w, h, over, ry + PI / 2, rows, tw, band, S, e, ante)
    W, D = w / 2 + over, d / 2 + over; e = max(0, W - D) if e is None else e; L, R_ = (-e, h, 0), (e, h, 0); P = [(-W, 0, D), (W, 0, D), (W, 0, -D), (-W, 0, -D)]
    with k.at(p, ry):
        [zfl(k, a, b, c, d_, S, rows, tw, band and (lambda u, j, i=i: band(u, j, i)), ante) for i, (a, b, c, d_) in enumerate(((P[0], P[1], R_, L), (P[1], P[2], R_, R_), (P[2], P[3], L, R_), (P[3], P[0], L, L)))]; bx(k, mix(S[0], 0x1c120c, .4), (0, -.07, 0), (2 * W - .06, .07, 2 * D - .06))
        [k.rod(tint(S[0], .86), (q[0], .02, q[2]), (x[0], h + .02, 0), .05, 4) for q in P for x in (L if q[0] < 0 else R_,)]; e > .05 and k.rod(tint(S[0], .86), L, R_, .06, 5); lat(k, [(.07, 0), (.05, .07), (.09, .13), (0, .24)], S[0], 5, (0, h, 0), cap=False) if e <= .05 else None
def zp(k, p, w, d, h, over=.1, ry=0, rows=2, tw=.28, band=None, S=S8, geis=BALK, ante=None):
    """Pultdach: hinten um h höher; p = Mitte der vorderen Traufhöhe über der Grundflächenmitte"""
    W, z0, z1 = w / 2 + over, d / 2 + over, -d / 2; y0 = -h * over / d
    with k.at(p, ry): zfl(k, (-W, y0, z0), (W, y0, z0), (W, h, z1), (-W, h, z1), S, rows, tw, band, ante); geis and [k.beam(geis, (x, y0 - .04, z0 - .01), (x, h - .01, z1), .05, .07, 0) for x in (.03 - W, W - .03)]
mb = lambda a=.14: lambda u, i: abs(u - .5) < a                                                         # Bahn in der Mitte
zb = lambda c=.28, a=.08: lambda u, i: abs(abs(u - .5) - c) < a                                         # zwei Bahnen
def gie(k, p, w, h, ry=0, c=MARM, t=.1):
    """Giebelfeld, Blick nach +z; p = Mitte unten vorn"""
    with k.at(p, ry): k.gablewall(c, (0, 0, -t / 2), w, h, t)
def bo(k, p, w=.36, h=.62, ry=0, c=DUNK, f=MARM, m=None, t=.06, e=.07, leaf=None, n=6, key=False, rev_=True):
    """Rundbogen mit Rahmen: h = Scheitelhöhe, leaf = Farbe der Türflügel, m = 'g' für erleuchtete Fenster"""
    h0 = h - w / 2; O = lambda r: [(r, 0)] + [(math.cos(i / n * PI) * r, h0 + math.sin(i / n * PI) * r) for i in range(n + 1)] + [(-r, 0)]; I, A = O(w / 2), O(w / 2 + e); q = n + 3
    with k.at(p, ry):
        k.add([(x, y, t) for x, y in I] + [(x, y, t) for x, y in A] + [(x, y, 0) for x, y in A] + [(x, y, .012) for x, y in I], [f_ for i in range(q - 1) for f_ in ((i, q + i, q + i + 1, i + 1), (q + i, 2 * q + i, 2 * q + i + 1, q + i + 1)) + (((3 * q + i, i, i + 1, 3 * q + i + 1),) if rev_ else ())], f, mt(f), jit=.04); k.add([(x, y, .014) for x, y in I], [tuple(range(q))], c, m or mt(c), jit=.02); key and pl(k, tint(f, .9), (0, h - .02, .02), (.1, e + .07, t + .0))
        if leaf: [qd(k, tint(leaf, .9 + .1 * (s > 0)), (s * w * .245, .0, .03), (w * .46, h0)) for s in (1, -1)]; [qd(k, BRZ, (s * w * .245, h0 * y, .036), (w * .46, .035)) for s in (1, -1) for y in (.22, .74)]; [qd(k, BRZ2, (s * .03, h0 * .5, .038), (.03, .05)) for s in (1, -1)]
def ark(k, p, L, h, n, w, ho, t=.2, ry=0, c=PUTZ, f=None, seg=6, rear=True, bog=None, skip=()):
    """Bogenreihe mit echten Öffnungen entlang x, p = Mitte unten; f verbiegt sie (x, y, z) → Punkt, bog = Farbe der Bogensteine"""
    f = f or (lambda x, y, z: (x, y, z)); q = L / n; h0 = ho - w / 2
    with k.at(p, ry):
        for b in range(n):
            if b in skip: continue
            m = -L / 2 + q * (b + .5); x0, x1 = m - q / 2, m + q / 2; A = [(m - math.cos(i / seg * PI) * w / 2, h0 + math.sin(i / seg * PI) * w / 2) for i in range(seg + 1)]; Q = [(x0, h)] + [(A[i][0], h) for i in range(1, seg)] + [(x1, h)]
            G = [[(x0, 0), (A[0][0], 0), A[0], (x0, h0)], [(x0, h0), A[0], (x0, h)], [(A[-1][0], 0), (x1, 0), (x1, h0), A[-1]], [A[-1], (x1, h0), (x1, h)]] + [[A[i], A[i + 1], Q[i + 1], Q[i]] for i in range(seg)]
            for z, s in ((t / 2, 1), (-t / 2, -1)) if rear else ((t / 2, 1),): V, F = [], []; [(F.append(tuple(range(len(V), len(V) + len(g)))[::s]), V.extend(f(x, y, z) for x, y in g)) for g in G]; k.add(V, F, c, mt(c), jit=.04)
            R = [(A[0][0], 0)] + A + [(A[-1][0], 0)]; r = len(R); k.add([f(x, y, z) for z in (t / 2, -t / 2) for x, y in R], [(i, i + 1, r + i + 1, r + i)[::-1] for i in range(r - 1)], tint(c, .9), jit=.04)
            if bog: B = [(m - math.cos(i / seg * PI) * (w / 2 + .07), h0 + math.sin(i / seg * PI) * (w / 2 + .07)) for i in range(seg + 1)]; k.add([f(x, y, t / 2 + .014) for x, y in A + B], [(i, i + 1, seg + 2 + i, seg + 1 + i) for i in range(seg)], bog, mt(bog), jit=.06)
def pfl(k, p, w, d, c=0xcabd9f, c2=0xb3a583, s=.36, y=.056):
    """Pflaster aus flachen Platten"""
    nx, nz = max(1, round(w / s)), max(1, round(d / s))
    for j in range(nz):
        o = (j % 2) * .5; E = [0.] + [i + 1 - o for i in range(nx) if 0 < i + 1 - o < nx] + [float(nx)]
        for a, b in zip(E, E[1:]): x0, x1 = (a / nx - .5) * w, (b / nx - .5) * w; qz(k, mix(c, c2, k.R()), (p[0] + (x0 + x1) / 2, y + k.R(0, .008), p[2] + ((j + .5) / nz - .5) * d), (x1 - x0 - .025, d / nz - .025))
def stu(k, p, w, n=3, d=.2, h=.09, c=MARM2, ry=0):
    """Treppe: p = Mitte der untersten Stufenkante hinten; steigt nach −z an"""
    with k.at(p, ry): [bx(k, tint(c, 1 + .03 * i), (0, 0, (n - i) * d / 2), (w, h * (i + 1), (n - i) * d)) for i in range(n)]
def adler(k, p, s=1., ry=0, c=GOLD):
    """Adler mit ausgebreiteten Schwingen"""
    with k.at(p, ry, s):
        k.blob(c, (0, .1, 0), (.055, .1, .05), 0, 0); k.blob(c, (0, .22, .025), (.035, .04, .04), 0, 0); k.cone(tint(c, .8), (0, .21, .055), .014, .05, 3, (PI / 2, 0, 0)); bx(k, c, (0, -.03, -.03), (.07, .07, .03))
        for e in (1, -1): V = [(e * .03, .04, .0), (e * .04, .18, .0), (e * .14, .3, -.02), (e * .25, .36, -.04), (e * .24, .2, -.04), (e * .15, .06, -.02)]; F = (0, 5, 4, 3, 2, 1) if e > 0 else (0, 1, 2, 3, 4, 5); k.add(V, [F, tuple(reversed(F))], c, jit=.05)
def krz(k, p, s=.2, ry=0, c=T, g=GOLD):
    """Zeichen der Römer: goldener Lorbeerkranz auf Scheibe in Spielerfarbe"""
    with k.at(p, ry):
        rng(k, g, (0, 0, 0), s * 1.2, .035, 12); disc(k, c, (0, 0, .04), s, 12)
        for i in range(10): a = PI + (i + .9) / 11.8 * TAU; x, y = math.sin(a) * s * .66, math.cos(a) * s * .66; t = a + (PI / 2 + .5 if i < 5 else -PI / 2 - .5); u, v = math.sin(t) * s * .26, math.cos(t) * s * .26; k.add([(x - u, y - v, .048), (x + v * .45, y - u * .45, .056), (x + u, y + v, .048), (x - v * .45, y + u * .45, .056)], [(0, 1, 2, 3)], g, jit=.04)
def lam(k, p, s=.16, ry=0, c=BRZ2):
    """Schlichter Winkel, Blick nach +z; p = Mitte"""
    with k.at(p, ry, s): k.add([(-.9, -.8, 0), (-.42, -.8, 0), (0, .2, 0), (.42, -.8, 0), (.9, -.8, 0), (.24, .9, 0), (-.24, .9, 0)], [(0, 1, 2, 6), (2, 3, 4, 5), (2, 5, 6)], c, mt(c), jit=.02)
def asp(k, p, r=.2, ry=0, rx=-.06, c=T, rim=BRZ, sign=MARM, n=12):
    """Großer Rundschild mit Winkelzeichen, Rand aus Bronze"""
    with k.at(p, ry, 1, rx): lat(k, [(r * 1.08, 0), (r * 1.06, .03), (r * .9, .035), (r * .6, .06)], [rim, rim, c], n, rx=PI / 2, cap=c); sign and lam(k, (0, 0, .066), r * .56, 0, sign)
def scu(k, p, w=.26, h=.38, ry=0, rx=-.1, c=T, g=GOLD):
    """Gewölbter Rechteckschild mit Buckel und Blitzen, angelehnt oder aufgehängt; p = Mitte unten"""
    with k.at(p, ry, 1, rx):
        X = [(-w / 2, 0), (-w * .28, .035), (0, .05), (w * .28, .035), (w / 2, 0)]; k.add([(x, y, z) for y in (0, h) for x, z in X], [(i, i + 1, i + 6, i + 5) for i in range(4)], c, mt(c), jit=.02); k.add([(x * 1.08, y, z - .012) for y in (-.02, h + .02) for x, z in X], [(i, i + 1, i + 6, i + 5) for i in range(4)] + [(i + 1, i, i + 5, i + 6) for i in range(4)], g, jit=.02)
        k.blob(g, (0, h / 2, .055), (.045, .045, .03), 0, 0); [k.add([(x - .018, y0, .062 - abs(x) * .18), (x + .018, y0, .062 - abs(x) * .18), (x + .018, y1, .062 - abs(x) * .18), (x - .018, y1, .062 - abs(x) * .18)], [(0, 1, 2, 3)], g) for x in (0,) for y0, y1 in ((.04, h * .36), (h * .64, h - .04))]; [k.add([(e * .05, h / 2 - .016, .05), (e * w * .4, h / 2 - .016, .02), (e * w * .4, h / 2 + .016, .02), (e * .05, h / 2 + .016, .05)], [(0, 1, 2, 3) if e > 0 else (3, 2, 1, 0)], g) for e in (1, -1)]
def kopf(k, p, s=1., c=BRZ, busch=T, quer=False, skin=None):
    """Kopf mit Bronzehelm und Busch, Blick nach +z; p = Halsansatz"""
    with k.at(p, 0, s):
        k.blob(skin or tint(c, .85), (0, .08, 0), (.062, .075, .062), 0, 0); lat(k, [(.078, .06), (.08, .12), (.045, .17), (0, .185)], c, 7, (0, 0, -.006), PI / 7, cap=False)
        with k.at((0, 0, 0), PI / 2 if quer else 0): P = [(.1, .16), (.08, .23), (0, .27), (-.08, .24), (-.12, .13)]; V = [(x, y, z) for x in (-.016, .016) for z, y in P + [(-.06, .13), (.05, .16)]]; k.add(V, [(0, 1, 2, 3, 4, 5, 6), (13, 12, 11, 10, 9, 8, 7)] + [(i, 7 + i, 8 + i, i + 1) for i in range(4)], busch, mt(busch), jit=.02)
def bild(k, p, s=1., ry=0, c=BRZ, kind='hop', busch=None, schild=T):
    """Standbild eines Kriegers, gut 1 hoch. hop: Rundschild und Speer · leg: erhobene Hand und Schwert"""
    with k.at(p, ry, s):
        [(lat(k, [(.038, 0), (.052, .2), (.062, .42)], c, 5, (e * .075, 0, e * .035 * (1 if kind == 'hop' else -1)), cap=False), bx(k, tint(c, .85), (e * .075, 0, .03 + e * .035 * (1 if kind == 'hop' else -1)), (.075, .05, .15))) for e in (1, -1)]
        lat(k, [(.155, .34), (.105, .5), (.13, .7), (.06, .78)], [tint(c, .85), c, c], 8); bx(k, tint(c, 1.15), (0, .49, 0), (.22, .035, .18)); kopf(k, (0, .77, 0), 1.05, c, busch or tint(c, 1.15)); sh = (.13, .71, 0)
        if kind == 'hop': k.tube(c, [sh, (.22, .56, .03), (.2, .62, .18)], .035, 5); k.rod(tint(c, .7), (.2, .02, .2), (.2, 1.28, .12), .014, 4); k.cone(tint(c, 1.2), (.2, 1.27, .121), .035, .15, 4); k.tube(c, [(-.13, .71, 0), (-.22, .56, .05), (-.16, .52, .16)], .035, 5); asp(k, (-.16, .5, .18), .2, -.25, 0, schild, tint(c, .85), tint(c, 1.2), 10)
        else: k.tube(c, [sh, (.24, .8, .05), (.27, 1.0, .12)], .035, 5); k.ball(c, (.275, 1.03, .13), .045, 0); k.tube(c, [(-.13, .71, 0), (-.2, .55, .02), (-.17, .46, .14)], .035, 5); swd(k, (-.17, .06, .16), .3, 0, .4, tint(c, 1.15), tint(c, .8)); two(k, [(-.12, .74, -.05), (.12, .74, -.05), (.17, .2, -.12), (-.17, .2, -.12)], [(0, 1, 2, 3)], T, 't')
def sock_(k, p, s=.5, h=.4, c=MARM, gold=None):
    """Sockel mit Gesimsen"""
    with k.at(p): bx(k, tint(c, .9), (0, 0, 0), (s * 1.25, .09, s * 1.25)); bx(k, c, (0, .08, 0), (s, h - .14, s)); bx(k, tint(c, 1.04), (0, h - .07, 0), (s * 1.18, .07, s * 1.18)); gold and qd(k, gold, (0, h * .32, s / 2 + .008), (s * .62, h * .3))
def feuer(k, p, r=.16, h=.5, c=BRZ, c2=None):
    """Feuerschale auf Säulenfuß; Flamme kommt aus dem Spiel (fire)"""
    with k.at(p): lat(k, [(r * .75, 0), (r * .3, .08), (r * .26, h - .16), (r * .6, h - .1), (r * 1.1, h)], [c2 or c, c2 or c, c, c], 8, cap=0x2a1d16); [k.cone(q, (x, h - .02, z), r * .34, r * 1.2, 4, (z * 2, 0, -x * 2), m='g') for q, x, z in ((EMBER, r * .3, .0), (0xffb04a, -r * .25, r * .2), (EMBER, -.0, -r * .35))]; k.mark('fire', (0, h + .06, 0))
# ---------- Bäume und Garten
def zyp(k, p, s=1.):
    with k.at(p, k.R(0, 6), s): k.rod(BARK, (0, 0, 0), (0, .2, 0), .05, 5); [lat(k, [(r * .5, y), (r, y + .12), (0, y + h)], mix(0x3d6a3a, 0x568a48, k.R()), 7, (k.R(-.01, .01), 0, 0), i * .5, cap=False) for i, (r, y, h) in enumerate(((.19, .1, .6), (.165, .42, .55), (.125, .76, .5)))]
def oliv(k, p, s=1., c=0x8fa06a):
    with k.at(p, k.R(0, 6), s): k.tube(0x8a7355, [(0, 0, 0), (.06, .22, .02), (0, .44, 0)], [.095, .065, .055], 5); k.rod(0x8a7355, (.05, .26, .02), (.2, .5, .06), .04, 4); [k.ball(mix(c, 0x6d8450, k.R()), (math.cos(a) * r, y, math.sin(a) * r), (.25, .18, .24), 0, .14) for a, r, y in ((0, .0, .82), (.3, .24, .6), (2.3, .22, .62), (4.3, .23, .6))]
def pin(k, p, s=1.):
    """Schirmkiefer: hoher Stamm, flache Krone"""
    with k.at(p, k.R(0, 6), s): k.tube(0x8a5f3f, [(0, 0, 0), (.05, .6, .02), (.02, 1.12, 0)], [.085, .06, .05], 6); [k.rod(0x8a5f3f, (.02, .95, 0), (math.cos(a) * .28, 1.22, math.sin(a) * .28), .03, 4, .7) for a in (.4, 2.5, 4.6)]; [k.ball(mix(0x4f8a3f, 0x74a850, k.R()), (math.cos(a) * r, y, math.sin(a) * r), (.34, .15, .34), 0, .1, (0, a, 0)) for a, r, y in ((0, 0, 1.4), (.4, .28, 1.24), (2.5, .28, 1.25), (4.6, .28, 1.23))]
def heck(k, a, b, h=.22, w=.18, c=0x5f8f42):
    """Gestutzte Hecke"""
    n = max(1, round(math.dist(a, b) / .36)); ry = math.atan2(-(b[1] - a[1]), b[0] - a[0]); [k.box(mix(c, 0x86b455, k.R(0, .7)), (a[0] + (b[0] - a[0]) * (i + .5) / n, 0, a[1] + (b[1] - a[1]) * (i + .5) / n), (math.dist(a, b) / n * .98, h * k.R(.9, 1.1), w), (0, ry, 0), b=0) for i in range(n)]
def rebe(k, p, w, d, h=.85, ry=0, n=4):
    """Weinlaube aus Pfosten und Latten"""
    with k.at(p, ry): [bx(k, BALK, (x, 0, z), (.07, h, .07)) for x in (-w / 2, w / 2) for z in (-d / 2, d / 2)]; [bx(k, WOOD2, (-w / 2 + w * i / n, h, 0), (.05, .05, d + .2)) for i in range(n + 1)]; [k.ball(mix(LEAF, LEAF2, k.R()), (k.R(-.5, .5) * w, h + .07, k.R(-.5, .5) * d), (.16, .06, .16), 0, .2) for _ in range(int(w * d * 13))]; [lat(k, [(.0, -.16), (.05, -.06), (.03, 0)], 0x6f4a8a, 5, (k.R(-.4, .4) * w, h, d * k.R(.1, .5)), cap=False) for _ in range(4)]
def amph(k, p, s=1., c=TERRA, ry=None, rx=0):
    """Spitzamphore"""
    with k.at(p, k.R(0, 6) if ry is None else ry, s, rx): lat(k, [(.02, 0), (.1, .2), (.105, .28), (.035, .37), (.035, .44), (.05, .46)], [c, tint(c, 1.1), c, c, tint(c, .9)], 6, cap=0x3a2418); [k.tube(c, [(e * .035, .43, 0), (e * .085, .4, 0), (e * .09, .31, 0)], .013, 3) for e in (1, -1)]
def brun(k, p, r=.42, c=MARM, w=None, d=None, jet=True):
    """Marmorbrunnen, rund oder eckig"""
    with k.at(p):
        if w: bx(k, c, (0, 0, 0), (w, .15, d)); qz(k, 0x3f8fae, (0, .158, 0), (w - .13, d - .13)); qz(k, 0x63bdd4, (0, .166, 0), (w - .26, d - .26))
        else: lat(k, [(r * 1.06, 0), (r * 1.06, .05), (r * .98, .16), (r * .82, .16), (r * .8, .1)], [tint(c, .9), c, tint(c, 1.05), c], 10, cap=0x55b0cc)
        if jet: lat(k, [(.07, .08), (.045, .3), (.15, .36), (.14, .33)], c, 7, cap=0x7fd0e0)
# ====================================================================== 8 Römer: Putz und Ziegel, flache rote Dächer, Säulen, Rundbögen, Marmor und Bronze
def sl(k, p, h, r=.085, c=MARM, n=7, korb=True):
    """Säule mit Basis, leicht geschwelltem Schaft und Kapitell"""
    with k.at(p): lat(k, [(r * 1.45, 0), (r * 1.4, .05), (r, .085), (r * .84, h - .15), (r * 1.35, h - .05)], [tint(c, .93), tint(c, .97), c, BRZ2 if korb == 'gold' else tint(c, 1.02)], n, jit=.02, cap=False); bx(k, tint(c, .98), (0, h - .055, 0), (r * 3, .055, r * 3))
def vw(k, p, w, h, d, ry=0, c=PUTZ, sock=SOCK, zi=2, ges=True, pil=0):
    """Verputztes Haus: roter Wandsockel, Gesims aus Marmor, hier und da freiliegende Ziegel. pil = Zahl der Wandfelder vorn (Pilaster dazwischen)"""
    with k.at(p, ry):
        bx(k, c, (0, 0, 0), (w, h, d)); sock and (bx(k, sock, (0, 0, 0), (w + .03, .2, d + .03)), bx(k, MARM2, (0, .19, 0), (w + .06, .035, d + .06))); ges and (bx(k, MARM, (0, h - .07, 0), (w + .1, .08, d + .1)), bx(k, MARM2, (0, h - .12, 0), (w + .05, .05, d + .05)))
        for i in range(zi):
            s = k.pick([0, 0, PI / 2, -PI / 2]); L, q = (w, d / 2) if s == 0 else (d, w / 2); x, y = k.pick([-1, 1]) * L * k.R(.34, .42), k.R(.3, max(.31, h - .42))
            with k.at((0, 0, 0), s): [pl(k, mix(ZIEG, ZIEG2, k.R()), (max(-L / 2 + .09, min(L / 2 - .09, x + a)), y + b, q), (.14, .05, .018)) for a, b in ((0, 0), (.155, .0), (.08, .06))[:3 if i % 2 else 2]]
        [pl(k, tint(c, 1.06), (-w / 2 + w * i / pil, .2, d / 2), (.09, h - .3, .03)) for i in range(pil + 1)] if pil else None
def zm(k, p, w, h, d, ry=0, c=ZIEG, n=None, band=3):
    """Ziegelmauerwerk mit hellen Steinbändern und Eckquadern"""
    with k.at(p, ry):
        bx(k, c, (0, 0, 0), (w, h, d)); [bx(k, MARM2, (0, h * (i + (0 if i == 0 else .0)) / band, 0), (w + .03, .1 if i == 0 else .055, d + .03)) for i in range(band)]; n = int((w + d) * h * 5) if n is None else n
        for i in range(n):
            s = (0, PI / 2, 0, -PI / 2)[i % 4]; L, q = (w, d / 2) if s == 0 else (d, w / 2); r = k.r.randrange(max(1, int(h / .085))); y = .015 + r * .085
            if min(abs(y - h * j / band) for j in range(band + 1)) < .07: continue
            with k.at((0, 0, 0), s): pl(k, mix(c, k.pick([ZIEG2, 0xcf7f56, 0xa8563a]), k.R(.2, 1)), (k.R(-.5, .5) * (L - .42), y, q), (k.R(.16, .26), .068, .016))
        m = max(2, round(h / .3)); [pl(k, mix(MARM2, MARM, k.R()), (e * (w / 2 - q), i * h / m, d / 2), (q * 2, h / m * .9, .022)) for i in range(m) for e in (1, -1) for q in (.11 if (i + (e > 0)) % 2 else .07,)]
def tym(k, p, w, h, ry=0, sign=.0, c=PUTZ, t=.1):
    """Giebelfeld mit umlaufendem Gesims und Kranz"""
    with k.at(p, ry): k.gablewall(c, (0, 0, -t / 2), w, h, t); s = sign or min(.2, h * .3); krz(k, (0, h * .37, .0), s)
def por(k, p, w, h, n=4, d=.7, ped=.42, st=2, ry=0, r=.08, S=S8, band=None, gold=False, rows=2):
    """Säulenvorhalle mit Giebel vor einer Wand; p = Mitte am Wandfuß. Oberkante Gebälk = h + .09·st + .17"""
    with k.at(p, ry):
        y = .09 * st; [bx(k, tint(MARM2, .94 + .04 * i), (0, .09 * i, d / 2 + (st - 1 - i) * .07), (w + .36 - .1 * i, .09, d + .06 + (st - 1 - i) * .14)) for i in range(st)]; [sl(k, (-w / 2 + w * i / (n - 1), y, d - .1), h, r, korb='gold' if gold else True) for i in range(n)]
        bx(k, MARM, (0, y + h, d / 2 - .02), (w + .22, .15, d + .08)); pl(k, T, (0, y + h + .035, d + .02), (w + .1, .085, .012)); [pl(k, GOLD, (0, y + h + e, d + .02), (w + .16, .022, .02)) for e in (.015, .12)]; bx(k, MARM, (0, y + h + .14, d / 2), (w + .32, .05, d + .18)); Y = y + h + .19
        tym(k, (0, Y, d - .0), w + .16, ped); zd(k, (0, Y, d / 2 - .05), d + .12, w + .1, ped, .12, PI / 2, rows, .3, band, S, .06)
def vex(k, p, h=1.9, ry=0, w=.42, l=.46, aq=True):
    """Adlerstandarte: Stange mit Scheiben, Querholz mit Fahnentuch, Adler"""
    with k.at(p, ry):
        k.rod(WOOD2, (0, 0, 0), (0, h, 0), .032, 5); y = h - .16; k.rod(GOLD, (-w / 2 - .05, y, .03), (w / 2 + .05, y, .03), .022, 4); [k.ball(GOLD, (e * (w / 2 + .07), y, .03), .035, 0) for e in (1, -1)]; V = [(x, yy, zz) for yy, zz in ((y, .04), (y - l * .5, .065), (y - l, .05)) for x in (-w / 2, 0, w / 2)]; F = [(3, 4, 1, 0), (4, 5, 2, 1), (6, 7, 4, 3), (7, 8, 5, 4)]; k.add(V, F + [tuple(reversed(f)) for f in F], T, 't', jit=.02)
        k.add([(-w / 2, y - l - .0, .056), (w / 2, y - l, .056), (w / 2, y - l - .06, .056), (-w / 2, y - l - .06, .056)], [(3, 2, 1, 0), (0, 1, 2, 3)], GOLD); lam_ = [(0, .1), (.028, .03), (.1, .03), (.045, -.02), (.065, -.1), (0, -.05), (-.065, -.1), (-.045, -.02), (-.1, .03), (-.028, .03)]; k.add([(a * w * 1.6, y - l * .48 + b * w * 1.6, .078) for a, b in lam_] + [(0, y - l * .48, .084)], [(10, (i + 1) % 10, i) for i in range(10)], GOLD, jit=.02)
        [k.cyl(GOLD, (0, y - l - .16 - i * .13, .0), .055, .05, 6) for i in range(2)] if h > 1.4 else None; aq and (bx(k, GOLD, (0, h - .01, 0), (.1, .04, .07)), adler(k, (0, h + .05, 0), .85))
def zelt8(k, p, w=1., l=1.3, h=1.0, ry=0, n=5, own=(0, 2, 4), c=LEDER, vor=False, zip_=True):
    """Lagerzelt aus Leder, First entlang z, Eingang nach +z; Bahnen own in Spielerfarbe"""
    with k.at(p, ry):
        q = h * .3; u = w / 2
        for i in range(n):
            z0, z1 = -l / 2 + l * i / n, -l / 2 + l * (i + 1) / n; t = i in own
            for e in (1, -1): V = [(e * (u + .02), 0, z0), (e * u, q, z0), (e * u * .48, q + (h - q) * .5 - .02, z0), (0, h, z0), (e * (u + .02), 0, z1), (e * u, q, z1), (e * u * .48, q + (h - q) * .5 - .02, z1), (0, h, z1)]; F = [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6)]; k.add(V, F if e > 0 else [f[::-1] for f in F], T if t else mix(c, 0xcdb98c, k.R(0, .6)), 't' if t else 'v', jit=.03)
        for e in (1, -1):
            z = e * l / 2; G = [(-u - .02, 0, z), (u + .02, 0, z), (u, q, z), (u * .48, q + (h - q) * .5 - .02, z), (0, h, z), (-u * .48, q + (h - q) * .5 - .02, z), (-u, q, z)]; k.add(G, [tuple(range(7)) if e > 0 else tuple(reversed(range(7)))], tint(c, .95))
        k.add([(-w * .17, .0, l / 2 + .012), (w * .17, 0, l / 2 + .012), (0, h * .72, l / 2 + .012)], [(0, 1, 2)], DUNK); [k.add([(e * w * .17, 0, l / 2 + .02), (0, h * .74, l / 2 + .02), (e * w * .33, .0, l / 2 + .1)], [(0, 1, 2), (2, 1, 0)], tint(c, 1.06)) for e in (1, -1)]; k.rod(WOOD2, (0, h + .01, -l / 2 - .07), (0, h + .01, l / 2 + .07), .028, 4)
        zip_ and [(k.rod(ROPE, (e * u, q, z), (e * (u + .17), .0, z * 1.04), .009, 3), k.rod(WOOD, (e * (u + .17), -.02, z * 1.04), (e * (u + .19), .09, z * 1.04), .018, 3)) for e in (1, -1) for z in (-l / 2 + .06, l / 2 - .06)]
def wall8(k, a, b, h=.55):
    """Lagerwall: niedriger Erdwall mit angespitzten Pfählen und Querholz"""
    L = math.dist(a, b); ry = math.atan2(-(b[1] - a[1]), b[0] - a[0]); n = max(2, round(L / .2))
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), ry):
        k.add([(-L / 2, 0, -.2), (L / 2, 0, -.2), (L / 2, .13, -.08), (-L / 2, .13, -.08), (L / 2, .13, .08), (-L / 2, .13, .08), (L / 2, 0, .2), (-L / 2, 0, .2)], [(0, 3, 2, 1), (3, 5, 4, 2), (5, 7, 6, 4), (0, 7, 5, 3), (1, 2, 4, 6)], 0x8f7d4c); [lat(k, [(.088, .08), (.082, h + .06), (0, h + .2)], [mix(WOOD, BARK, k.R()), CUT], 5, (-L / 2 + L * (i + .5) / n, k.R(-.03, .04), 0), k.R()) for i in range(n)]; [k.rod(WOOD2, (-L / 2, h * .72, e * .08), (L / 2, h * .72, e * .08), .022, 4) for e in (1, -1)]
def hturm(k, p, w=.95, h=1.45, dach=True, ry=0, tuch=True, leit=True, dh=.5):
    """Hölzerner Lagerturm mit Plattform, Brustwehr und flachem Ziegeldach"""
    with k.at(p, ry):
        u = w / 2; P = [(a, b) for a in (1, -1) for b in (1, -1)]; [k.beam(BALK, (a * u, 0, b * u), (a * u * .9, h + .02, b * u * .9), .1, .1, 0) for a, b in P]
        for s in range(4):
            with k.at((0, 0, 0), s * PI / 2): k.beam(WOOD, (-u * .95, h * .12, u * .97), (u * .9, h * .85, u * .92), .06, .04, 0); k.beam(WOOD, (u * .95, h * .12, u * .95), (-u * .9, h * .85, u * .9), .06, .04, 0); [bx(k, mix(WOOD, WOOD2, k.R()), (-u + w * (i + .5) / 4, h + .06, u + .03), (w / 4 * .92, .3 * k.R(.92, 1.08), .04)) for i in range(4)]; bx(k, BALK, (0, h + .3, u + .035), (w + .14, .05, .07)); tuch and s != 2 and hang(k, (0, h + .33, u + .09), w * .55, .42, tail=2)
        bx(k, BALK, (0, h, 0), (w + .12, .07, w + .12)); leit and ladder(k, (u * .5, 0, u + .34), (u * .5, h + .1, u + .05), .18)
        if dach: [bx(k, BALK, (a * u * .9, h + .06, b * u * .9), (.075, .72, .075)) for a, b in P]; zw(k, (0, h + .8, 0), w, w, dh, .16, 0, 2, .3, lambda u_, j, i: j == 0)
def lorb(k, p, s=.2): k.ball(0x4f8a3f, (p[0], p[1] + s * 1.5, p[2]), s, 1, .08); k.rod(BARK, p, (p[0], p[1] + s, p[2]), s * .16, 4); lat(k, [(s * .5, 0), (s * .7, s * .55)], TERRA, 6, p, cap=MUD)
def keil(k, p, w, d, h, ry=0, c=PUTZ):
    """Wandkeil unter einem Pultdach (Maße wie zp)"""
    with k.at(p, ry): a, u, v = w / 2, d / 2, .04; k.add([(-a, 0, u), (-a, 0, -u), (-a, h, -u), (a, 0, u), (a, 0, -u), (a, h, -u), (-a, v, u), (a, v, u)], [(1, 0, 6, 2), (3, 4, 5, 7), (0, 3, 7, 6)], c)
def pila(k, p, n=5, h=.9):
    """Zusammengestellte Wurfspeere"""
    for i in range(n): a = i / n * TAU + .3; spr(k, (p[0] + math.cos(a) * .22, p[1], p[2] + math.sin(a) * .22), (p[0] - math.cos(a) * .05, p[1] + h, p[2] - math.sin(a) * .05), r=.014)
def schilde(k, p, n=4, ry=0, gap=.3, f=8):
    """Reihe angelehnter Schilde an einem Holm"""
    with k.at(p, ry): L = n * gap; k.rod(WOOD2, (-L / 2, .34, -.05), (L / 2, .34, -.05), .025, 4); [bx(k, BALK, (e * L / 2, 0, -.05), (.05, .38, .05)) for e in (1, -1)]; [scu(k, (-L / 2 + gap * (i + .5), .02, .06), .24, .4, 0, -.2) if f == 8 else asp(k, (-L / 2 + gap * (i + .5), .2, .05), .165, 0, -.25, T if i % 2 == 0 else BRZ, BRZ, MARM if i % 2 == 0 else T, 10) for i in range(n)]
def pfahl(k, p, ry=0, f=8):
    """Übungspfahl mit Kittel, Helm und Schild in Spielerfarbe"""
    with k.at(p, ry): k.rod(WOOD, (0, 0, 0), (0, .56, 0), .04, 5); lat(k, [(.15, .22), (.115, .5), (.05, .56)], [T, T], 7, cap=False); k.rod(STRAW, (-.24, .47, 0), (.24, .47, 0), .038, 5); k.ball(STRAW2, (0, .66, 0), .085, 0, .05); lat(k, [(.1, .66), (.09, .72), (0, .79)], BRZ, 7, cap=False); scu(k, (-.2, .26, .05), .2, .3, -.2, 0) if f == 8 else asp(k, (-.2, .42, .05), .14, -.2, 0, n=9)
def ueb(k, x, z, w, d, c=0xd8be86, r=MARM2):
    """Sandplatz mit Steineinfassung"""
    sand(k, (x, 0, z), w, d, c); [bx(k, mix(r, STONE2, k.R(0, .4)), (x, 0, z + e * d / 2), (w + .14, .1, .12)) for e in (1, -1)]; [bx(k, mix(r, STONE2, k.R(0, .4)), (x + e * w / 2, 0, z), (.12, .1, d - .1)) for e in (1, -1)]
# ---------- Haupthallen
def g8_0(k):                                                            # Feldherrnlager: großes Lederzelt hinter Erdwall und Pfählen, zwei Holztürme
    bod(k, 5.85, 5.85, 0xa3955c); [wall8(k, a, b) for a, b in (((-2.55, -2.6), (2.55, -2.6)), ((-2.6, 1.7), (-2.6, -2.5)), ((2.6, -2.5), (2.6, 1.7)), ((-1.75, 2.55), (-.72, 2.55)), ((.72, 2.55), (1.75, 2.55)))]; [hturm(k, (e * 2.28, 0, 2.22), .86, 1.25, leit=False) for e in (1, -1)]
    [bx(k, BALK, (e * .62, 0, 2.55), (.15, 1.3, .15)) for e in (1, -1)]; bx(k, BALK, (0, 1.22, 2.55), (1.62, .12, .14)); krz(k, (0, 1.28, 2.63), .2); [bx(k, mix(WOOD, WOOD2, k.R()), (e * (.5 - i * .035), .03, 2.42 - i * .17), (.06, .85, .16), (0, 0, 0)) for e in (1, -1) for i in range(3)]
    z = -.95; bx(k, WOOD2, (0, 0, z + .1), (2.85, .07, 2.75)); zelt8(k, (0, .06, z), 2.45, 2.2, 1.95, 0, 7, (1, 3, 5), zip_=False); krz(k, (0, 1.22, z + 1.14), .24); k.add([(-.95, 1.0, z + 1.12), (.95, 1.0, z + 1.12), (.95, .88, z + 1.72), (-.95, .88, z + 1.72), (.95, .74, z + 1.74), (-.95, .74, z + 1.74)], [(3, 2, 1, 0), (0, 1, 2, 3), (5, 4, 2, 3), (3, 2, 4, 5)], T, 't', jit=.02); [(k.rod(WOOD2, (e * .92, 0, z + 1.7), (e * .92, .98, z + 1.7), .04, 5), k.ball(GOLD, (e * .92, 1.02, z + 1.7), .06, 0)) for e in (1, -1)]; k.rod(GOLD, (-1.0, .885, z + 1.72), (1.0, .885, z + 1.72), .02, 4)
    [k.rod(WOOD2, (0, 1.9, z + e * 1.0), (0, 2.25, z + e * 1.0), .03, 5) for e in (1, -1)]; adler(k, (0, 2.27, z + 1.0), 1.0); [zelt8(k, (e * 1.95, 0, zz), .92, 1.15, .86, r, 4, own) for e, zz, r, own in ((1, -1.65, 0, (1, 3)), (-1, -1.65, 0, (0, 2)), (1, -.1, -PI / 2, (1,)), (-1, -.1, PI / 2, (1,)))]
    [vex(k, (x, 0, zz), h) for x, zz, h in ((-1.32, .95, 1.9), (1.32, .95, 1.9))]; hearthz(k, (.0, 0, 1.55)); pila(k, (-.75, 0, 1.75)); schilde(k, (1.15, 0, 1.75), 3, -.15); amph(k, (-1.5, 0, 1.9), 1.0); amph(k, (-1.7, 0, 1.72), .9); sck(k, (-1.45, 0, 1.62), 1.1); k.mark('spots', (0, 0, 1.95), PI)
def hearthz(k, p, s=1.):
    """Lagerfeuer mit Dreibein und Kessel"""
    with k.at(p, 0, s): [bx(k, mix(STONE, STONE3, k.R()), (math.cos(i / 7 * TAU) * .2, 0, math.sin(i / 7 * TAU) * .2), (.11, .075, .1), (0, k.R(0, 3), 0)) for i in range(7)]; [k.rod(BARK, (math.cos(a) * .14, .02, math.sin(a) * .14), (-math.cos(a) * .04, .15, -math.sin(a) * .04), .026, 4) for a in (0, 1.3, 2.6, 3.9, 5.1)]; k.ball(EMBER, (0, .04, 0), .08, 0, .2, m='g'); [k.rod(WOOD2, (math.cos(a) * .3, 0, math.sin(a) * .3), (0, .62, 0), .016, 4) for a in (.5, 2.6, 4.7)]; lat(k, [(.06, .26), (.11, .33), (.095, .42)], IRON, 7, cap=0x8a5a34); k.mark('fire', (0, .1, 0))
def g8_1(k):                                                            # Basilika: hohes Mittelschiff, Seitenschiffe, Säulenvorhalle, Standbilder am Forum
    bod(k, 5.85, 5.85, 0xb3a27a); pfl(k, (0, 0, 2.1), 3.3, 1.35, s=.45); z = -.75; bx(k, MARM2, (0, 0, z), (4.75, .12, 3.6))
    vw(k, (0, .1, z), 2.15, 2.2, 3.4, zi=2); tym(k, (0, 2.3, z + 1.72), 2.1, .6, 0, .18); gie(k, (0, 2.3, z - 1.72), 2.1, .6, PI, PUTZ); zd(k, (0, 2.3, z), 3.4, 2.15, .62, .13, PI / 2, 4, .3, mb(.13), ante=MARM2)
    for e in (1, -1):
        vw(k, (e * 1.65, .1, z), 1.2, 1.1, 3.3, zi=3); keil(k, (e * 1.65, 1.2, z), 3.3, 1.2, .46, e * PI / 2); zp(k, (e * 1.65, 1.22, z), 3.3, 1.2, .46, .1, e * PI / 2, 2, .3, lambda u, i: abs(u - .5) < .1, geis=MARM2, ante=MARM2); bo(k, (e * 1.68, .42, z + 1.66), .42, .66, 0, GLOW, MARM, 'g'); [bo(k, (e * 2.26, .42, z + q), .34, .6, e * PI / 2, 0x3b2a20, MARM, n=4) for q in (-1.0, 0, 1.0)]; [bo(k, (e * 1.085, 1.78, z + q), .26, .36, e * PI / 2, GLOW, MARM, 'g', .04, .05, n=4, rev_=False) for q in (-1.1, -.37, .37, 1.1)]
    por(k, (0, 0, z + 1.75), 1.95, 1.42, 4, .78, .46, 2, band=mb(.2)); bo(k, (0, .18, z + 1.72), .62, 1.12, 0, f=MARM2, leaf=0x7a3626, key=True); [scu(k, (e * .62, .65, z + 1.73), .24, .38, 0, 0) for e in (1, -1)]; mast(k, (0, 2.92, z - .9), 1.0, .85, .52)
    for e in (1, -1): sock_(k, (e * 1.6, 0, 1.75), .46, .5, gold=BRZ); bild(k, (e * 1.6, .5, 1.75), .88, -e * .25, kind='leg'); zyp(k, (e * 2.45, 0, 1.45), 1.15); vex(k, (e * 2.3, 0, 2.2), 2.0); heck(k, (e * 1.55, 2.6), (e * 2.5, 2.6), .2)
    amph(k, (-2.6, 0, .4), .95); lorb(k, (1.3, 0, 1.25), .17); lorb(k, (-1.3, 0, 1.25), .17); k.mark('spots', (0, 0, 2.35), PI)
def g8_2(k):                                                            # Kuppelpalast: Rundbau mit Bronzekuppel, große Giebelhalle, Bogenflügel, Siegessäulen
    bod(k, 5.9, 5.9, 0xbcab84); pfl(k, (0, 0, 2.2), 3.2, 1.3, 0xe0d6c0, 0xcabda0, .45); z = -1.0; n = 16; bx(k, MARM2, (0, 0, -.5), (3.75, .3, 4.0)); lat(k, [(1.72, 0), (1.66, .34), (1.58, .34), (1.56, 1.35), (1.64, 1.38), (1.64, 1.48), (1.54, 1.5), (1.5, 2.35), (1.64, 2.42), (1.64, 2.56)], [MARM2, MARM, PUTZ, MARM, MARM, MARM, PUTZ, MARM, MARM], n, (0, 0, z), PI / n, cap=False)
    with k.at((0, 1.9, z)): [k.add([(math.sin(a) * 1.545, y, math.cos(a) * 1.545) for a, y in ((i / n * TAU - PI / n, .38), (i / n * TAU + PI / n, .38), (i / n * TAU + PI / n, .5), (i / n * TAU - PI / n, .5))], [(0, 1, 2, 3)], T, 't', jit=.01) for i in range(n)]
    k.ao = 1.1; lat(k, [(1.6, 2.54), (1.5, 2.54), (1.48, 2.72), (1.38, 2.74), (1.35, 2.92), (1.24, 2.95), (1.02, 3.4), (.68, 3.75), (.3, 3.93)], [MARM2, BRZ, BRZ2, BRZ, BRZ2, BRZ, BRZ2, BRZ], n, (0, 0, z), PI / n, cap=BRZ); lat(k, [(.34, 3.9), (.34, 3.98), (.24, 4.02), (.2, 4.16), (.28, 4.2), (.0, 4.36)], [GOLD, GOLD, MARM, GOLD, GOLD], 8, (0, 0, z), cap=False); [k.tube(GOLD, [(math.sin(a) * r, y, z + math.cos(a) * r) for r, y in ((1.22, 2.95), (1.0, 3.39), (.67, 3.74), (.32, 3.91))], .035, 4) for a in [(i + .5) / 8 * TAU for i in range(8)]]
    [bo(k, (math.sin(a) * 1.53, 1.62, z + math.cos(a) * 1.53), .3, .46, a, GLOW, MARM, 'g', n=4, rev_=False) for a in [i / n * TAU for i in (-5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5)]]; adler(k, (0, 4.36, z), 1.75)
    por(k, (0, .18, .42), 2.65, 1.36, 6, .95, .5, 2, band=zb(.3, .1), gold=True, rows=3); zd(k, (0, 1.91, .1), .9, 2.75, .5, .12, PI / 2, 2, .3, None, eo=.0, geis=None); bx(k, PUTZ, (0, .3, .15), (2.6, 1.62, .62)); bo(k, (0, .36, .46), .72, 1.2, 0, f=BRZ, leaf=0x7a3626, key=True); [bo(k, (e * .85, .6, .46), .34, .75, 0, 0x8a3527, MARM2) for e in (1, -1)]; stu(k, (0, 0, 1.5), 2.2, 3, .17, .09)
    for e in (1, -1):
        vw(k, (e * 2.32, 0, -.85), 1.0, 1.4, 3.3, zi=2); tym(k, (e * 2.32, 1.4, .82), .96, .34, 0, .12); gie(k, (e * 2.32, 1.4, -2.52), .96, .34, PI, PUTZ); zd(k, (e * 2.32, 1.4, -.85), 3.3, 1.0, .36, .1, PI / 2, 2, .3, lambda u, i: abs(u - .5) < .12, ante=MARM2); bo(k, (e * 2.32, .05, .81), .46, .98, 0, 0x4a2c20, MARM, key=True); [bo(k, (e * 2.82, .4, -.85 + q), .36, .7, e * PI / 2, 0x3b2a20, MARM, n=4) for q in (-1.1, -.35, .4, 1.15)]
        with k.at((e * 2.2, 0, 2.05)): sock_(k, (0, 0, 0), .5, .42, gold=T); lat(k, [(.17, .42), (.15, .5), (.135, 1.95), (.2, 2.05)], [MARM2, MARM, MARM2], 9); [lat(k, [(.158, y), (.156, y + .06)], GOLD, 9, cap=False) for y in (.85, 1.2, 1.55)]; bx(k, MARM, (0, 2.04, 0), (.4, .08, .4)); adler(k, (0, 2.16, 0), 1.35)
        feuer(k, (e * 1.42, 0, 2.0), .17, .55); heck(k, (e * 1.55, 2.68), (e * 2.6, 2.68), .18); mast(k, (e * 2.62, 0, 1.3), 1.9, .72, .46); zyp(k, (e * 1.6, 0, 1.22), .62)
    k.mark('spots', (0, 0, 2.4), PI)
# ---------- Wohnhäuser
def h8_0(k):                                                            # Landhaus: Putzbau mit Ziegeldach, Weinlaube, Amphoren
    bod(k, 2.85, 2.85, 0xa89660); vw(k, (-.2, 0, -.5), 1.75, .95, 1.25, zi=3); gie(k, (.655, .95, -.5), 1.22, .42, PI / 2, PUTZ); gie(k, (-1.055, .95, -.5), 1.22, .42, -PI / 2, PUTZ); zd(k, (-.2, .95, -.5), 1.72, 1.25, .44, .16, 0, 3, .27, zb(.27, .1), eo=.1); bo(k, (-.45, .02, .125), .42, .7, 0, leaf=0x8a4a2c); bo(k, (.25, .36, .125), .26, .36, 0, GLOW, MARM, 'g', n=4); bo(k, (-.92, .36, .125), .2, .34, 0, GLOW, MARM, 'g', n=4)
    rebe(k, (.3, 0, .64), .95, .66, .6, n=3); table(k, (.3, 0, .62), .45, .3, .28); amph(k, (-1.0, 0, .45), 1.0); amph(k, (-1.18, 0, .62), .85, 0xd08a58); beetz(k, (-.65, 0, 1.05), .85, .42); oliv(k, (1.1, 0, -.45), .8); brot(k, (.98, 0, .98)); mast(k, (-1.22, 0, .1), 1.45, .55, .36)
def brot(k, p, s=1.):
    """Kuppelofen mit Glut"""
    with k.at(p, -.3, s): lat(k, [(.27, 0), (.27, .12), (.24, .24), (.13, .38), (0, .42)], [MARM2, 0xd9b58a, 0xcfa87a, 0xc99f70], 8, cap=False); bo(k, (0, .1, .22), .2, .18, 0, EMBER, ZIEG, 'g', .06, .04, n=4); k.mark('smoke', (0, .5, 0)); k.mark('fire', (0, .15, .26))
def beetz(k, p, w, d, ry=0):
    """Küchenbeet mit Ziegelrand"""
    with k.at(p, ry): bx(k, MUD, (0, 0, 0), (w, .06, d)); [bx(k, ZIEG, (0, 0, e * d / 2), (w + .06, .09, .05)) for e in (1, -1)]; [bx(k, ZIEG2, (e * w / 2, 0, 0), (.05, .09, d)) for e in (1, -1)]; n = max(2, round(w / .2)); [lat(k, [(.06, 0), (.085, .06), (0, .15)], [LEAF, c], 5, (-w / 2 + w * (i + .5) / n, .05, (j - .5) * d * .5), k.R(), cap=False) for i in range(n) for j, c in enumerate((0x9cc06a, 0x6fa04a))]
def h8_1(k):                                                            # Atriumhaus: vier Flügel um den Innenhof mit Regenbecken
    bod(k, 2.95, 2.95, 0xb3a27a); z, H, W, w2 = -.22, .74, 1.33, .72; vw(k, (0, 0, z - .95), 2.4, H, .5, zi=1); [vw(k, (e * .96, 0, z), .48, H, 1.42, zi=1) for e in (1, -1)]; [vw(k, (e * .75, 0, z + .95), .9, H, .5, zi=1) for e in (1, -1)]
    bx(k, MARM2, (0, 0, z), (1.46, .06, 1.42)); brun(k, (0, .05, z - .3), w=.72, d=.5); [sl(k, (e * .58, .05, z - .64), H - .1, .045, n=6) for e in (1, -1)]; f = H + .05; lorb(k, (-.52, .06, z + .15), .11); amph(k, (.55, .06, z + .05), .7)
    for q in range(4):                                                  # Dachkranz
        with k.at((0, 0, z), q * PI / 2): zfl(k, (-W, f - .04, W), (W, f - .04, W), (w2, f + .24, w2), (-w2, f + .24, w2), S8, 2, .33, (lambda u, i: abs(abs(u - .5) - .24) < .08) if q != 2 else None, MARM2 if q == 0 else None); k.add([(w2, f + .25, w2), (-w2, f + .25, w2), (-w2, f - .05, w2), (w2, f - .05, w2)], [(0, 3, 2, 1)], MARM2); k.rod(tint(S8[0], .86), (-w2 - .03, f + .27, w2 + .02), (w2 + .03, f + .27, w2 + .02), .045, 5); k.rod(tint(S8[0], .86), (W, f - .01, W), (w2, f + .27, w2), .045, 4)
    bx(k, PUTZ, (0, 0, z + 1.0), (.74, .84, .56)); bo(k, (0, .02, z + 1.28), .46, .72, 0, f=MARM, leaf=0x7a3626); [sl(k, (e * .42, 0, z + 1.42), .82, .05, n=6) for e in (1, -1)]; bx(k, MARM, (0, .81, z + 1.32), (1.0, .09, .36)); gie(k, (0, .9, z + 1.48), .96, .25, 0, PUTZ); krz(k, (0, .99, z + 1.49), .085); zd(k, (0, .9, z + 1.15), .64, .92, .26, .06, PI / 2, 2, .33, mb(.2), eo=.02)
    [bo(k, (e * .86, .3, z + 1.2), .24, .34, 0, GLOW, MARM, 'g', n=4, rev_=False) for e in (1, -1)]; [zyp(k, (e * 1.2, 0, 1.24), .68) for e in (1, -1)]; [heck(k, (e * .95, 1.34), (e * .45, 1.34), .17, .14) for e in (1, -1)]; mast(k, (1.28, 0, .98), 1.5, .55, .36)
def h8_2(k):                                                            # Stadtvilla: zwei Geschosse, Säulengalerie, Turmzimmer, Garten mit Brunnen
    bod(k, 2.95, 2.95, 0xb3a27a); z = -.65; vw(k, (0, 0, z), 2.45, .95, 1.35, zi=2); vw(k, (-.5, .95, z - .12), 1.4, .78, 1.1, sock=None, zi=1); zd(k, (-.5, 1.73, z - .12), 1.36, 1.1, .4, .14, 0, 2, .3, zb(.28, .1), eo=.1, ante=MARM2); [gie(k, (-.5 + e * .69, 1.73, z - .12), 1.08, .39, e * PI / 2, PUTZ) for e in (1, -1)]
    vw(k, (.75, .95, z - .05), .8, 1.25, .95, sock=None, zi=1); zw(k, (.75, 2.2, z - .05), .8, .95, .42, .13, 0, 2, .36, lambda u, j, i: j == 0); [bo(k, (.75 + x, 1.62, z + .43), .2, .4, 0, GLOW, MARM, 'g', .04, .05, n=4, rev_=False) for x in (-.18, .18)]; mast(k, (.75, 2.62, z - .05), .6, .52, .34)
    [sl(k, (x, 0, z + 1.0), .86, .055, n=6) for x in (-1.12, -.56, 0, .56, 1.12)]; bx(k, MARM, (0, .85, z + .86), (2.5, .1, .42)); zp(k, (0, .97, z + .87), 2.42, .42, .16, .08, 0, 1, .27, lambda u, i: abs(u - .5) < .14, geis=MARM2); bo(k, (0, .02, z + .68), .44, .74, 0, f=MARM2, leaf=0x7a3626); [bo(k, (x, .34, z + .68), .24, .36, 0, GLOW, MARM, 'g', n=4, rev_=False) for x in (-.85, .85)]; [bo(k, (x, 1.22, z + .43), .22, .36, 0, GLOW, MARM, 'g', .04, .05, n=4, rev_=False) for x in (-.95, -.5, -.05)]
    brun(k, (.0, 0, .98), .3); [heck(k, (e * .55, 1.3), (e * 1.2, 1.3), .17, .14) for e in (1, -1)]; pin(k, (-.95, 0, .88), .78); sock_(k, (.9, 0, .9), .22, .28); lorb(k, (.9, .28, .9), .14); amph(k, (1.25, 0, .3), .8)
# ---------- Volksbau
def b8_uniq(k):                                                         # Arena: Bogenkranz, Ränge, Sand, hinten ein Geschoss höher mit Sonnensegel
    bod(k, 4.5, 4.45, 0xb3a27a, 24); n = 16; s = TAU / n; RX, RZ = 2.12, 2.02; z0 = -.08; hi = lambda i: 4 <= i % n <= 12                                                 # Feld 0 liegt vorn (+z)
    E = lambda a, r: (math.sin(a) * (RX - 2.12 + r) if 0 else math.sin(a) * r, math.cos(a) * r * RZ / RX); Q = lambda a, r, y: (E(a, r)[0], y, z0 + E(a, r)[1])
    wall_ = lambda i, y, h, w, ho, c, bog: ark(k, (0, y, 0), s * 2.12, h, 1, w, ho, .12, 0, c, lambda x, yy, z, i=i: (lambda p: (p[0], yy, p[2]))(Q(i * s + x / 2.12, 2.12 + z, 0)), 5, False, bog)
    strip = lambda a, b, P, c, m='v', j=.04: k.add([Q(t, r, y) for r, y in P for t in (a, b)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(P) - 1)], c, m, jit=j)
    for i in range(n):
        a, b = (i - .5) * s, (i + .5) * s
        if i: wall_(i, 0, .86, .46, .66, PUTZ, MARM); strip(a, b, ((2.02, .0), (2.02, .8)), 0x5a3c2c)
        strip(a, b, ((2.2, .84), (2.2, .93), (2.14, .95)), MARM2)
        if hi(i): wall_(i, .93, .78, .4, .6, PUTZ, MARM); strip(a, b, ((2.02, .93), (2.02, 1.6)), 0x5a3c2c); strip(a, b, ((2.2, 1.68), (2.22, 1.79), (2.0, 1.82)), MARM2); strip(a, b, ((2.19, 1.6), (2.19, 1.68)), T, 't', .01)
        else: strip(a, b, ((2.16, .93), (2.16, 1.1), (2.0, 1.1)), MARM2)
        T0 = [(2.0, 1.8), (2.0, 1.5), (1.86, 1.5), (1.86, 1.3), (1.7, 1.3), (1.7, 1.1)] if hi(i) else [(2.0, 1.1), (2.0, .95)]; R = T0 + [(1.72 if not hi(i) else 1.56, T0[-1][1])]
        for r, y in ((1.56, .9), (1.4, .72), (1.24, .54), (1.1, .4)) if hi(i) else ((1.72, .8), (1.54, .64), (1.36, .48), (1.18, .36)): R += [(r + (.0), y)] if R[-1][0] == r else [(r, R[-1][1]), (r, y)]
        R += [(1.04, R[-1][1]), (1.04, .05)]
        if i == 0: continue
        for (p, q) in zip(R, R[1:]): strip(a, b, (p, q), (T, 't')[0] if (q[0] == 1.04 and p[0] == 1.04) else mix(MARM2, 0xd8c096, .4) if abs(p[1] - q[1]) < .01 else 0xcdb48a, 't' if (q[0] == 1.04 and p[0] == 1.04) else 'v', .03)
        if i in (2, 6, 10, 14): [k.add([Q(i * s + e * .05, r, y + .06) if j < 2 else Q(i * s + e * .05, r - .14, y - .1) for j, e in ((0, -1), (1, 1), (2, 1), (3, -1))], [(0, 3, 2, 1)], MARM, jit=.03) for r, y in (((1.52, .72), (1.36, .54), (1.2, .4)) if hi(i) else ((1.68, .64), (1.5, .48)))]
    for e in (1, -1):                                                   # Abschlusswände am Sprung und am Tor
        a = e * 3.5 * s; V = [Q(a, r, y) for r, y in ((2.14, .93), (2.14, 1.8), (2.0, 1.8), (2.0, 1.5), (1.86, 1.5), (1.86, 1.3), (1.7, 1.3), (1.7, 1.1), (1.56, 1.1), (1.56, .9), (1.4, .72), (1.24, .54), (1.1, .4), (1.04, .38))]; F = [(0, 1, 2, 3), (0, 3, 4, 5), (0, 5, 6, 7), (0, 7, 8, 9), (0, 9, 10), (0, 10, 11), (0, 11, 12), (0, 12, 13)]; k.add(V, F + [f[::-1] for f in F], PUTZ, jit=.03)
        a = e * .5 * s; V = [Q(a, r, y) for r, y in ((2.14, 0), (2.14, 1.1), (2.0, 1.1), (2.0, .95), (1.72, .95), (1.72, .8), (1.54, .8), (1.54, .64), (1.36, .64), (1.36, .48), (1.18, .48), (1.18, .36), (1.04, .36), (1.04, 0))]; F = [(0, 1, 2, 3), (0, 3, 4, 5), (0, 5, 6, 7), (0, 7, 8, 9), (0, 9, 10, 11), (0, 11, 12, 13)]; k.add(V, F + [f[::-1] for f in F], PUTZ, jit=.03)
    k.add([Q(i * s, 1.06, .058) for i in range(n)], [tuple(range(n))], 0xe8cf98, jit=.02); k.add([Q(i * s, .5, .064) for i in range(n)], [tuple(range(n))], 0xf0dcae, jit=.02)
    with k.at((0, 0, 1.78)): bx(k, PUTZ, (.48, 0, .05), (.22, 1.15, .52)); bx(k, PUTZ, (-.48, 0, .05), (.22, 1.15, .52)); ark(k, (0, 0, .06), .76, 1.15, 1, .6, .95, .5, 0, PUTZ); bx(k, MARM, (0, 1.13, .05), (1.34, .1, .68)); gie(k, (0, 1.23, .3), 1.2, .3, 0, PUTZ); gie(k, (0, 1.23, -.2), 1.2, .3, PI, PUTZ); krz(k, (0, 1.34, .31), .1); zd(k, (0, 1.22, .05), .52, 1.2, .31, .07, PI / 2, 2, .3, mb(.22), eo=.04); [sl(k, (e * .48, 0, .4), 1.13, .06, n=6) for e in (1, -1)]
    for i in range(4, 13, 2): a = i * s; p = Q(a, 2.06, 1.8); k.rod(WOOD2, p, (p[0], 2.5, p[2]), .03, 5); k.ball(GOLD, (p[0], 2.53, p[2]), .05, 0)
    for j, i in enumerate(range(4, 12)):                                # Sonnensegel: Bahnen im Wechsel
        a, b = i * s, (i + 1) * s; V = [Q(a, 2.06, 2.46 - (.12 if i % 2 else 0)), Q(b, 2.06, 2.46 - (0 if i % 2 else .12)), Q(b, 1.42, 2.02), Q(a, 1.42, 2.02)]; own = j % 2 == 0; k.add(V, [(0, 3, 2, 1), (0, 1, 2, 3)], T if own else 0xf2e2bd, 't' if own else 'v', jit=.02)
    [k.rod(ROPE, Q(i * s, 1.42, 2.02), Q((i + 1) * s, 1.42, 2.02), .012, 3) for i in range(4, 12)]; [mast(k, Q(e * 4 * s, 2.06, 2.46), .62, .6, .38, ry=PI if e > 0 else .001) for e in (1, -1)]
    pfahl(k, (-.45, .06, -.35), .3); pfahl(k, (.5, .06, -.2), -.4); stand_(k, (0, .06, -.72), 0, .55, 'sword', 3); [feuer(k, (e * .9, 0, 2.02), .12, .42) for e in (1, -1)]; k.mark('spots', (0, .06, .35), PI)
# ---------- Werkzeuge der Höfe
def ziel(k, p, ry=0, s=1., T_=True):
    """Strohscheibe auf Dreibein mit Pfeilen"""
    with k.at(p, ry, s): [k.beam(WOOD, (e * .2, 0, .06), (e * .04, .78, -.1), .045, .045, 0) for e in (1, -1)]; k.beam(WOOD, (0, 0, -.36), (0, .72, -.1), .045, .045, 0); tg = k.at((0, .43, .0), 0, 1, -.2); tg.__enter__(); rng(k, STRAW, (0, 0, -.04), .3, .08, 10); rings(k, .3, .048); arrows(k, ((.05, .03), (-.08, .09))); tg.__exit__(None, None, None)
def bude(k, p, w=1.2, ry=0, g=(0xd0342c, 0xe6a52e), art=0):
    """Marktstand: gestreiftes Tuch auf vier Pfosten, Theke mit Ware (0 Obst, 1 Krüge, 2 Stoffballen, 3 Brot und Fisch)"""
    with k.at(p, ry):
        [bx(k, BALK, (x * w / 2, 0, z), (.06, h, .06)) for x in (1, -1) for z, h in ((-.36, 1.16), (.36, .92))]; awn(k, (0, 1.2, -.42), w + .16, .92, .27, 5 + 2 * (w > 1.1), T, 0xf2e2bd); bx(k, WOOD2, (0, 0, .12), (w - .08, .33, .42)); bx(k, CUT, (0, .33, .12), (w, .04, .5)); n = 5; X = [-w / 2 + .14 + i * (w - .28) / (n - 1) for i in range(n)]
        if art == 0: [k.ball(g[i > 2], (x, .42, z), .075, 0, .1) for i, x in enumerate(X) for z in (.02, .22)]
        elif art == 1: [jug(k, (x, .37, .12 + (i % 2) * .08), .8, g[i % 2]) for i, x in enumerate(X)]
        elif art == 2: [k.rod(c, (x, .42, -.06), (x, .42, .3), .055, 6) for x, c in zip(X, (0x8e5aa8, g[0], GOLD, g[1], 0x4f8f86))]
        else: [k.ball(0xd09a55, (x, .4, .04), (.085, .05, .06), 0) for x in X]; [k.add([(x - .07, .378, .24), (x, .378, .19), (x + .08, .378, .24), (x, .378, .29), (x + .13, .378, .2), (x + .13, .378, .28)], [(0, 3, 2, 1), (2, 5, 4)], 0x9fb8c4) for x in X]
def esse(k, p, ry=0, c=ZIEG, H=2.0, d=MARM2):
    """Gemauerte Esse mit Rauchfang"""
    with k.at(p, ry):
        bx(k, c, (0, 0, 0), (.8, .42, .62)); bx(k, d, (0, .4, 0), (.88, .06, .7)); bx(k, EMBER, (0, .45, .08), (.5, .03, .34), m='g'); [k.ball(q, (x, .49, zz), .055, 0, .2, m='g' if q != 0x2a211c else 'v') for x, zz, q in ((-.15, .05, 0xffb04a), (.1, .16, EMBER), (.18, .02, 0x2a211c), (-.05, .2, 0x2a211c))]; bo(k, (0, .03, .31), .34, .3, 0, f=d, n=4, e=.05)
        [bx(k, c, (e * .34, .44, -.2), (.12, .56, .2)) for e in (1, -1)]; k.add([(-.42, .98, .14), (.42, .98, .14), (.42, .98, -.32), (-.42, .98, -.32), (-.17, 1.32, -.06), (.17, 1.32, -.06), (.17, 1.32, -.3), (-.17, 1.32, -.3)], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (3, 2, 1, 0)], tint(c, .92)); bx(k, c, (0, 1.3, -.18), (.32, H - 1.3, .26)); bx(k, d, (0, H - .03, -.18), (.42, .08, .36)); k.mark('smoke', (0, H + .15, -.18)); k.mark('fire', (0, .52, .1))
def wagen(k, p, ry=0, s=1., c=T):
    """Zweirädriger Streitwagen, Deichsel nach +z"""
    with k.at(p, ry, s): bx(k, WOOD2, (0, .22, -.02), (.46, .05, .42)); P = [(.23, -.2), (.24, .05), (.13, .22), (-.13, .22), (-.24, .05), (-.23, -.2)]; V = [(x, y, z) for y, q in ((.26, 1), (.6, 1.06)) for x, z in ((a * q, b * q) for a, b in P)]; F = [(i + 1, i, 6 + i, 7 + i) for i in range(5)]; k.add(V, F, c, mt(c), jit=.02); k.add(V, [f[::-1] for f in F], WOOD, jit=.04); k.tube(GOLD, [V[i] for i in range(6, 12)], .022, 4); k.beam(BALK, (0, .22, .2), (0, .42, 1.0), .05, .05, 0); bx(k, BALK, (0, .41, .97), (.62, .045, .05)); [rad(k, (e * .3, .2, -.06), .2, 0, t=.05) for e in (1, -1)]
# ---------- kleine Bauten
def b8_tower_0(k):                                                      # Limesturm: Holzturm hinter Pfahlwerk, Signalfackel, Heuvorrat
    bod(k, 2.85, 2.85, 0xa3955c); [wall8(k, a, b, .42) for a, b in (((-1.22, -1.25), (1.22, -1.25)), ((-1.25, .8), (-1.25, -1.2)), ((1.25, -1.2), (1.25, .8)))]; hturm(k, (0, 0, -.2), 1.3, 1.95, dh=.62); k.beam(BALK, (.5, 2.15, .55), (.78, 2.75, .95), .05, .05, 0); lat(k, [(.05, 0), (.1, .14)], IRON, 6, (.79, 2.74, .97)); k.cone(0xffb04a, (.79, 2.85, .97), .08, .22, 5, m='g'); k.mark('fire', (.79, 2.98, .97)); mast(k, (0, 3.55, -.2), .6, .6, .38, knob=GOLD)
    haystack(k, (-.85, 0, .95), .8); stp(k, (.95, 0, .95), 2, 3, .62, .075, .1); scu(k, (-.42, .02, .62), .26, .4, 0, -.22); scu(k, (-.1, .02, .62), .26, .4, 0, -.22)
def b8_tower_1(k):                                                      # Wachturm: Ziegel und Naturstein, Bogengeschoss, Umgang, Adler
    bod(k, 2.9, 2.9, 0xb3a27a); z = -.2; zm(k, (0, 0, z), 1.6, 1.5, 1.6, band=3, n=34); bx(k, MARM, (0, 1.48, z), (1.74, .1, 1.74)); vw(k, (0, 1.56, z), 1.36, 1.05, 1.36, sock=None, zi=2); bx(k, MARM2, (0, 2.6, z), (1.82, .1, 1.82)); [k.beam(MARM2, (a * .62, 2.32, z + b * .62), (a * .84, 2.62, z + b * .84), .12, .12, 0) for a in (1, -1) for b in (1, -1)]
    for q in range(4):
        with k.at((0, 0, z), q * PI / 2): q != 2 and (hang(k, (0, 2.5, .97), .62, .85, emblem=GOLD if q == 0 else None)); [bo(k, (e * .42, 1.75, .68), .24, .5, 0, GLOW, MARM, 'g', .04, .05, n=4, rev_=False) for e in (1, -1)]; bx(k, MARM, (0, 2.94, .86), (1.8, .06, .1)); [bx(k, MARM, (x, 2.7, .86), (.07, .25, .07)) for x in (-.84, -.42, 0, .42)]; bx(k, PUTZ, (.46, 2.68, .46), (.18, .72, .18))
    bx(k, 0x4a2c20, (0, 2.68, z), (.86, .62, .86)); zw(k, (0, 3.42, z), 1.3, 1.3, .62, .24, 0, 3, .3, lambda u, j, i: j == 1); adler(k, (0, 4.2, z), 1.2); bo(k, (0, .04, z + .81), .48, .8, 0, f=MARM, leaf=0x7a3626, key=True); krz(k, (0, 1.16, z + .83), .15); [feuer(k, (e * .62, 0, .95), .13, .5) for e in (1, -1)]; zyp(k, (-1.12, 0, .55), .8); lorb(k, (1.12, 0, .5), .14); stu(k, (0, 0, .61), .8, 1, .2, .06)
def b8_arms_0(k):                                                       # Waffenwerkstatt: offene Esse unter Ziegeldach, Schild- und Schwertlager
    bod(k, 2.9, 2.9, 0xa8976c); vw(k, (-.45, 0, -.75), 1.75, .98, 1.05, zi=3); [gie(k, (-.45 + e * .875, .98, -.75), 1.03, .36, e * PI / 2, PUTZ) for e in (1, -1)]; zd(k, (-.45, .98, -.75), 1.72, 1.05, .38, .14, 0, 3, .28, mb(.17), eo=.08); bo(k, (-.45, .02, -.22), .5, .76, 0, leaf=0x6a4028); [scu(k, (x, .3, -.2), .25, .4, 0, 0) for x in (-1.05, .14)]
    esse(k, (.92, 0, -.72), 0, ZIEG, 2.15); [bx(k, BALK, (x, 0, .12), (.08, 1.0, .08)) for x in (.5, 1.34)]; amb(k, (.55, 0, .38), .35); bar(k, (1.22, 0, .25), .95, WOOD, 0x4f7f9f); stand_(k, (-.95, 0, .55), .25, .7, 'sword', 4); table(k, (.35, 0, 1.05), .85, .36, .34); [swd(k, (.12 + i * .22, .37, .95), 0, 0, .34, rx=PI / 2 - .05) for i in range(2)]; kopf(k, (.62, .33, 1.05), .95, BRZ, T, skin=WOOD); schilde(k, (-.82, 0, 1.15), 3, .12, .28); [k.rock(0x2a2624, (1.12 + k.R(-.15, .15), 0, .75 + k.R(-.12, .12)), k.R(.07, .11), 7) for _ in range(3)]; mast(k, (-1.3, 0, .0), 1.65, .6, .4)
def rolle(k, p, l=.16, r=.035, ry=0, c=0xf2e4c0): 
    with k.at(p, ry): k.rod(c, (-l / 2, 0, 0), (l / 2, 0, 0), r, 6)
def b8_know_0(k):                                                       # Bibliothek: Säulenvorhalle, Rollenregale, Sonnenuhr, Bank im Halbrund
    bod(k, 2.9, 2.9, 0xb3a27a); vw(k, (0, .0, -.72), 2.15, 1.25, 1.15, zi=1); gie(k, (0, 1.25, -1.28), 2.1, .5, PI, PUTZ); por(k, (0, 0, -.16), 1.75, .98, 4, .52, .42, 2, r=.065, band=mb(.2)); zd(k, (0, 1.33, -.7), 1.15, 2.1, .5, .1, PI / 2, 3, .3, mb(.14), eo=.04); bx(k, PUTZ, (0, 1.2, -.72), (2.1, .16, 1.1)); bo(k, (0, .18, -.15), .42, .8, 0, f=MARM2, leaf=0x3f6a66)
    for e in (1, -1): bx(k, 0x6a4028, (e * .58, .3, -.14), (.36, .5, .03)); [rolle(k, (e * .58 + (i - 1) * .105, .36 + j * .14, -.1), .1, .042, PI / 2, (0xf2e4c0, 0xd9b98a, 0xf2e4c0)[(i + j) % 3]) for i in range(3) for j in range(3)]
    with k.at((-.82, 0, .92)): [bx(k, MARM, (math.sin(a) * .42, 0, -math.cos(a) * .42), (.36, .2, .16), (0, -a, 0)) for a in (-1.2, -.4, .4, 1.2)]; bx(k, BALK, (0, 0, .1), (.1, .36, .1)); bx(k, WOOD2, (0, .34, .12), (.34, .035, .26), (.35, 0, 0)); k.add([(-.14, .395, .18), (.14, .395, .18), (.14, .475, -.02 + .04), (-.14, .475, .02)], [(0, 1, 2, 3)], 0xf7eccd)
    sock_(k, (.85, 0, .88), .22, .36); lat(k, [(.2, 0), (.21, .05)], MARM, 10, (.85, .36, .88)); k.add([(.85, .42, .74), (.85, .42, .98), (.85, .6, .76)], [(0, 1, 2), (2, 1, 0)], BRZ); [bx(k, SOCK, (.85 + math.sin(a) * .15, .405, .88 + math.cos(a) * .15), (.02, .012, .045), (0, a, 0)) for a in (-1.2, -.6, 0, .6, 1.2)]; zyp(k, (1.22, 0, .25), .85); lorb(k, (-1.25, 0, .25), .14); mast(k, (1.25, 0, 1.2), 1.35, .5, .34)
# ====================================================================== ALL
ALL = {}
for _n, _f in list(globals().items()):
    _q = _n.split('_')
    if not callable(_f) or _q[0][1:] not in ('8', '9') or len(_q) < 2: continue
    if _q[0][0] == 'g': ALL[f'hall_{_q[1]}_{_q[0][1]}'] = _f
    elif _q[0][0] == 'h': ALL[f'fhome_{_q[0][1]}_{_q[1]}'] = _f
    elif _q[0][0] == 'b': ALL[f'uniq_{_q[0][1]}' if _q[1] == 'uniq' else 'n' + _n[1:]] = _f
