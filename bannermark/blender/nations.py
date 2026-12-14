# Alle Bauten der vier Völker 0 Aldermark, 1 Sonnharen, 2 Frostgard, 3 Glutmoor in eigener Bauweise (Haupthallen: halls.py).
# Namen: fhome_<volk>_<stufe>, n<volk>_<art>_<stufe>. Aufbau: Werkzeuge · je Volk Stil-Baukasten und Bauten · ALL
from common import *
import age0 as A0
from mathutils import Vector
from halls import slabs, glowdoor
V3 = Vector
# ====================================================================== Werkzeuge (für alle)
def gnd(k, w, d, c, n=16, tu=4, st=3, stc=STONE):
    """Boden: unregelmäßiger flacher Fleck, sparsamer als yard()"""
    P = []; k.ao = 1.1; k.aos = .6
    for i in range(n): a = (i + .5) / n * TAU; x, z = math.cos(a), math.sin(a); m = 1 / max(abs(x) / (w / 2), abs(z) / (d / 2)); e = (m * .8 + .1 * min(w, d)) * k.R(.94, 1.03); P.append((x * e, z * e))
    R = [(1., -.02), (.95, .03), (.66, .038), (.3, .046)]; j2 = lambda i: (i + 1) % n
    for j in range(len(R) - 1): (f, y), (g, u) = R[j], R[j + 1]; k.add([(x * f, y, z * f) for x, z in P] + [(x * g, u, z * g) for x, z in P], [(i, n + i, n + j2(i), j2(i)) for i in range(n)], tint(c, 1 + j * .04), jit=.05)
    k.add([(x * .3, .046, z * .3) for x, z in P], [tuple(reversed(range(n)))], tint(c, 1.16))
    for _ in range(st): x, z = k.pick(P); k.rock(mix(stc, c, .35), (x * .9, 0, z * .9), k.R(.04, .08), 6)
    for _ in range(tu): x, z = k.pick(P); tuft(k, (x * .96, 0, z * .96), k.R(.8, 1.2))
def mt(c): return 't' if c is T or c == T else 'v'
def pl(k, c, p, d, ry=0, m=None, rz=0):
    """Platte auf einer Wand, ohne Rück- und Unterseite (8 Dreiecke). p = Mitte unten auf der Wandfläche, d = Breite, Höhe, Dicke"""
    w, h, t = d[0] / 2, d[1], d[2]
    with k.at(p, ry, 1, 0, rz): k.add([(-w, 0, 0), (w, 0, 0), (w, h, 0), (-w, h, 0), (-w, 0, t), (w, 0, t), (w, h, t), (-w, h, t)], [(4, 5, 6, 7), (7, 6, 2, 3), (5, 1, 2, 6), (0, 4, 7, 3)], c, m or mt(c))
def qd(k, c, p, d, m=None):
    """Einzelnes Rechteck, Blick nach +z; p = Mitte unten"""
    w, h = d[0] / 2, d[1]; x, y, z = p; k.add([(x - w, y, z), (x + w, y, z), (x + w, y + h, z), (x - w, y + h, z)], [(0, 1, 2, 3)], c, m or mt(c), jit=.03)
def dg(k, c, a, b, w=.07, t=.05):
    """Strebe auf der Wand (z = 0) von a nach b, je (x, y)"""
    dx, dy = b[0] - a[0], b[1] - a[1]; pl(k, c, (a[0], a[1], 0), (w, math.hypot(dx, dy), t), 0, None, math.atan2(-dx, dy))
def bx(k, c, p, d, r=(0, 0, 0), m=None): k.box(c, p, d, r, 0, m or mt(c))
def slope(k, A, B, C, D, S, rows=4, cols=6, band=None, deck=True, wide=0.):
    """Gedeckte Dachfläche: A, B unten links und rechts, C, D oben rechts und links (von außen gesehen). S = (Farbe, zweite, seltene Farbe, deren Anteil, Dicke, Ausfransung). band(u, reihe) → Spielerfarbe"""
    c, c2, c3, q3, t, rag = S; a, b, e, d = V3(A), V3(B), V3(C), V3(D); up = (d + e) / 2 - (a + b) / 2; N = (b - a).cross(up).normalized(); W = (b - a).length; tri = (e - d).length < 1e-3
    if deck: F = (0, 1, 2) if tri else (0, 1, 2, 3); k.add([a, b, e, d], [F, tuple(reversed(F))], mix(c, 0x1c120c, .62), jit=0)
    r0_ = rows; rows = rows + 1 if rows > 2 else rows; cols = max(1, round(cols * 1.3)); on_ = band and (lambda u, i: bool(band(u, min(r0_ - 1, int((i + .5) * r0_ / rows)))))
    def schindel(u0, u1, L, c_, m, q, rag_, jit):            # eine Schindel: dunkle Stirnkante, helle Fläche
        l0, r0, l1, r1 = L; g = k.R(-rag_, rag_ * .3) if rag_ else 0; P = [l0.lerp(r0, u0), l0.lerp(r0, u1), l1.lerp(r1, u1), l1.lerp(r1, u0)]; P[0] = P[0].lerp(P[3], g); P[1] = P[1].lerp(P[2], g); o2 = N * (.012 if m == 'v' else .02)
        k.add([P[0], P[1], P[1] + q, P[0] + q], [(0, 1, 2, 3)], tint(c_, .68), m, jit=.03); k.add([P[0] + q, P[1] + q, P[2] + o2, P[3] + o2], [(0, 1, 2) if (P[2] - P[3]).length < 1e-3 else (0, 1, 2, 3)], c_, m, jit=jit)
    for i in range(rows):
        f0, f1 = i / rows, min(1, (i + 1.06) / rows); L = (a.lerp(d, f0), b.lerp(e, f0), a.lerp(d, f1), b.lerp(e, f1)); n = max(1, round(cols * ((L[0] - L[1]).length + (L[2] - L[3]).length) / 2 / W)); o = .5 if i % 2 and n > 1 else 0
        E = [-wide] + [(j + 1 - o) / n for j in range(n - (0 if o else 1))] + [1. + wide]
        for u0, u1 in zip(E, E[1:]): schindel(u0, u1, L, mix(c, c2, k.R()) if k.r.random() > q3 * .55 else c3, 'v', N * t * k.R(.8, 1.35), rag, .08)
        if band:                                             # Spielerfarbe als klare Bahn mit geraden Rändern, darin eigene Schindeln
            on = [on_((j + .5) / 48, i) for j in range(48)]; j = 0
            while j < 48:
                if not on[j]: j += 1; continue
                e_ = j
                while e_ < 48 and on[e_]: e_ += 1
                u0, u1 = (j / 48 if j else -wide), (e_ / 48 if e_ < 48 else 1 + wide); m_ = max(1, round((u1 - u0) * n * 1.15)); of = .5 if i % 2 and m_ > 1 else 0; X = [u0] + [u0 + (u1 - u0) * (q_ + 1 - of) / m_ for q_ in range(m_ - (0 if of else 1))] + [u1]
                for x0, x1 in zip(X, X[1:]): schindel(x0, x1, L, tint(T, k.R(.84, 1.)), 't', N * t * k.R(1.7, 2.1), 0, .04)
                j = e_
def rf(k, S, p, w, d, h, over=.2, ry=0, rows=4, tw=.3, band=None, barge=DARK, eo=None, ridge=None, sides=(1, -1)):
    """Satteldach, First entlang x; p = Mitte auf Traufhöhe"""
    eo = over if eo is None else eo; W, D = w + 2 * eo, d / 2 + over; y0 = -h * over / (d / 2); n = max(2, round(W / tw))
    with k.at(p, ry), k.at((0, .045, 0)):
        for s in sides: slope(k, (-s * W / 2, y0, s * D), (s * W / 2, y0, s * D), (s * W / 2, h, 0), (-s * W / 2, h, 0), S, rows if s > 0 else max(2, rows // 2), n if s > 0 else max(2, n // 2), band and (band if s > 0 else lambda u, i: band(1 - u, i)))
        if barge: [k.beam(barge, (x, y0 - .03, s * D), (x, h + .03, 0), .05, .11, 0) for x in (-W / 2, W / 2) for s in sides]
        k.box(ridge or tint(S[1], .85), (0, h - .015, 0), (W + .06, .085, .15), b=0)
def wf(k, S, p, w, d, h, over=.15, ry=0, rows=4, tw=.3, band=None, hipc=None, e=None, under=True):
    """Walmdach; p = Mitte auf Traufhöhe"""
    if w < d - .01: return wf(k, S, p, d, w, h, over, ry + PI / 2, rows, tw, band, hipc, e, under)
    W, D = w / 2 + over, d / 2 + over; e = max(0, (W - D) * .95) if e is None else e; hc = hipc or tint(S[1], .85)
    with k.at(p, ry):
        L, R_ = (-e, h, 0), (e, h, 0); P = [(-W, 0, D), (W, 0, D), (W, 0, -D), (-W, 0, -D)]
        for i, (a, b, c, d_) in enumerate(((P[0], P[1], R_, L), (P[1], P[2], R_, R_), (P[2], P[3], L, R_), (P[3], P[0], L, L))): slope(k, a, b, c, d_, S, rows, max(2, round((2 * W if i % 2 == 0 else 2 * D) / tw)), band and (lambda u, j, i=i: band(u, j, i)))
        if under: k.box(mix(S[0], 0x1c120c, .45), (0, -.06, 0), (2 * W - .05, .06, 2 * D - .05), b=0)
        [k.rod(hc, q, L if q[0] < 0 else R_, .04, 4) for q in P]; e > .05 and k.rod(hc, L, R_, .05, 5)
def cf(k, S, p, r, h, n=8, rows=3, band=None, ph=0., tip=GOLD, cols=1):
    """Kegeldach aus n Feldern"""
    with k.at(p):
        for i in range(n): a, b = ph + i / n * TAU, ph + (i + 1) / n * TAU; slope(k, (math.sin(a) * r, 0, math.cos(a) * r), (math.sin(b) * r, 0, math.cos(b) * r), (0, h, 0), (0, h, 0), S, rows, cols, band and (lambda u, j, i=i: band(i, j)), deck=False, wide=.05)
        k.cone(mix(S[0], 0x1c120c, .6), (0, -.03, 0), r * .98, h * .96, n, ph=PI / 2 - ph)
        if tip: k.ball(tip, (0, h + .04, 0), .07, 0)
def pf(k, S, p, w, d, h, over=.12, ry=0, rows=3, tw=.3, band=None, barge=DARK):
    """Pultdach: hinten um h höher; p = Mitte der vorderen Traufhöhe über der Grundflächenmitte"""
    W, z0, z1 = w / 2 + over, d / 2 + over, -d / 2; y0 = -h * over / d
    with k.at(p, ry):
        slope(k, (-W, y0, z0), (W, y0, z0), (W, h, z1), (-W, h, z1), S, rows, max(2, round(2 * W / tw)), band)
        if barge: [k.beam(barge, (x, y0 - .03, z0), (x, h + .02, z1), .05, .1, 0) for x in (-W, W)]
def lat(k, P, C, n=8, p=(0, 0, 0), ph=0., cap=True, m=None, jit=.05, ry=0, rx=0, rz=0, s=1.):
    """Drehkörper aus Profil [(r, y), …], je Ring eine Farbe"""
    C = C if isinstance(C, list) else [C] * (len(P) - 1); X = [(math.sin(ph + i / n * TAU), math.cos(ph + i / n * TAU)) for i in range(n)]
    with k.at(p, ry, s, rx, rz):
        for j, c in enumerate(C):
            (r, y), (q, u) = P[j], P[j + 1]; V = [(x * r, y, z * r) for x, z in X] + [(x * q, u, z * q) for x, z in X]; g = lambda i: (i + 1) % n
            k.add(V, [(i, g(i), n + i) if q < 1e-3 else (g(i), n + g(i), n + i) if r < 1e-3 else (i, g(i), n + g(i), n + i) for i in range(n)], c, m or mt(c), jit=jit)
        if cap and P[-1][0] > 1e-3: k.add([(x * P[-1][0], P[-1][1], z * P[-1][0]) for x, z in X], [tuple(range(n))], C[-1] if cap is True else cap, (m or mt(C[-1])) if cap is True else mt(cap))
def bar(k, p, s=1., c=WOOD, top=DARK): lat(k, [(.1, 0), (.13, .08), (.138, .13), (.13, .24), (.1, .34)], [c, IRON, c, c], 7, p, k.R(), top, s=s)
def sck(k, p, s=1., c=0xd2b98a): lat(k, [(.09, 0), (.13, .07), (.1, .2), (.035, .25), (.06, .31)], [c, c, c, tint(c, .8)], 6, p, k.R(), s=s)
def jug(k, p, s=1., c=TERRA, c2=BONE): lat(k, [(.05, 0), (.105, .09), (.1, .15), (.04, .23), (.055, .28)], [c, c2, c, c], 7, p, k.R(), 0x3a2418, s=s)
def crt(k, p, s=.3, ry=0, fill=None, c=WOOD2):
    with k.at(p, ry): bx(k, c, (0, 0, 0), (s, s * .8, s)); [bx(k, DARK, (0, y, 0), (s * 1.07, .04, s * 1.07)) for y in (.02, s * .62)]; fill is not None and [k.ball(fill, (x * s * .26, s * .82, z * s * .26), s * .2, 0, .15) for x in (1, -1) for z in (1, -1)]
def lg(k, p, l=.9, r=.085, ry=0, c=BARK, n=6):
    """Baumstamm entlang x mit hellen Schnittflächen"""
    with k.at(p, ry): V = [(x, r + math.cos(i / n * TAU) * r, math.sin(i / n * TAU) * r) for x in (-l / 2, l / 2) for i in range(n)]; k.add(V, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], c, jit=.12); k.add(V, [tuple(reversed(range(n))), tuple(range(n, 2 * n))], CUT)
def stp(k, p, rows=3, n=4, l=.9, r=.085, ry=0, c=BARK, c2=WOOD):
    with k.at(p, ry): [lg(k, (k.R(-.04, .04), j * r * 1.72, (i - (n - j - 1) / 2) * r * 2.04), l * k.R(.92, 1.05), r * k.R(.9, 1.06), 0, mix(c, c2, k.R(0, .6))) for j in range(rows) for i in range(n - j)]
def brt(k, p, rows=4, w=.5, l=1.1, ry=0, c=CUT, c2=WOOD2):
    """Bretterstapel mit Lagerhölzern"""
    with k.at(p, ry): [(bx(k, DARK, (x, 0, 0), (.06, .06, w + .04))) for x in (-l * .35, l * .35)]; [bx(k, mix(c, c2, k.R(0, .7)), (k.R(-.04, .04), .06 + j * .06, (i - 1) * w / 3), (l * k.R(.94, 1.04), .05, w / 3 * .9)) for j in range(rows) for i in range(3)]
def disc(k, c, p, r, n=10, m=None, rz=0.):
    """Scheibe, Blick nach +z"""
    x, y, z = p; k.add([(x + math.sin(i / n * TAU + rz) * r, y + math.cos(i / n * TAU + rz) * r, z) for i in range(n)], [tuple(reversed(range(n)))], c, m or mt(c), jit=.02)
def rng(k, c, p, r, t=.05, n=10):
    """Runde Platte (Scheibe mit Rand), Blick nach +z"""
    with k.at(p, 0, 1, PI / 2): lat(k, [(r, 0), (r, t)], c, n, cap=True)
def arrows(k, P):
    for x, y in P: k.rod(WOOD, (x, y, .0), (x * 1.25, y + .07, .24), .012, 3); k.add([(x * 1.22 - .035, y + .06, .23), (x * 1.22 + .035, y + .06, .23), (x * 1.22, y + .12, .23)], [(0, 1, 2)], 0xf6f1e4)
def rings(k, r, z, cs=(T, 0xf7efd8, 0xc8402e)): [disc(k, c, (0, 0, z + i * .014), r * q, 10) for i, (c, q) in enumerate(zip(cs, (.84, .56, .28)))]
def spr(k, a, b, c=WOOD, tip=STEEL, r=.016): k.rod(c, a, b, r, 4); a, b = V3(a), V3(b); e = b + (b - a).normalized() * .15; k.rod(tip, b, e, .034, 4, .05)
def axe(k, p, ry=0, rz=0, h=.62, c=STEEL, s=1.):
    with k.at(p, ry, s, 0, rz): k.rod(WOOD2, (0, 0, 0), (0, h, 0), .018, 4); k.add([(.0, h - .02, .012), (.0, h - .14, .012), (.14, h - .2, 0), (.17, h - .06, 0), (.13, h + .05, 0), (0, h - .02, -.012), (0, h - .14, -.012)], [(0, 1, 2, 3, 4), (5, 4, 3, 2, 6)], c)
def swd(k, p, ry=0, rz=0, L=.5, c=STEEL, g=GOLD, rx=0):
    """Schwert, Spitze nach unten, p = Spitze"""
    with k.at(p, ry, 1, rx, rz): k.add([(-.03, L, 0), (0, L, .012), (.03, L, 0), (0, L, -.012), (0, 0, 0)], [(0, 4, 1), (1, 4, 2), (2, 4, 3), (3, 4, 0)], c); bx(k, g, (0, L, 0), (.16, .03, .035)); bx(k, DARK, (0, L + .03, 0), (.03, .1, .03))
def stand_(k, p, ry=0, w=.9, kind='spear', n=4, c=WOOD):
    """Waffenständer aus Bock und Querholz"""
    with k.at(p, ry):
        [k.beam(c, (q * w / 2, 0, e * .13), (q * w / 2, .55, 0), .05, .05, 0) for q in (1, -1) for e in (1, -1)]; bx(k, tint(c, 1.2), (0, .5, 0), (w + .12, .06, .06))
        for i in range(n):
            x = -w / 2 + w * (i + .6) / (n + .2)
            if kind == 'spear': spr(k, (x, .02, .16), (x, .88, -.04))
            elif kind == 'axe': axe(k, (x, .05, .13), 0, 0, .68)
            elif kind == 'sword': swd(k, (x, .06, .1), 0, 0, .46)
            elif kind == 'bow': k.tube(WOOD2, [(x, .1, .08), (x, .28, .2), (x, .5, .22), (x, .72, .1), (x, .86, -.04)], .015, 3); k.rod(0xf2ede0, (x, .1, .08), (x, .86, -.04), .006, 3)
            else: (swd if i % 2 else axe)(k, (x, .06, .12))
def nag(k, p, ry=0, c=0x8a5a34, s=1., cloth=True, mane=0x2a1d16, kind='horse', low=False):
    """Stehendes Pferd mit Satteldecke in Spielerfarbe; kind: horse, pony (zottig), war (Rossharnisch), camel"""
    hh = {'pony': .28, 'camel': .42}.get(kind, .36); th = {'pony': .05, 'camel': .032}.get(kind, .036)
    with k.at(p, ry, s):
        [k.rod(tint(c, .82), (x, 0, z), (x, hh + .02, z), th, 4, 1.25) for x in (.075, -.075) for z in (.17, -.18)]; B = (.14, .14, .27) if kind == 'pony' else (.12, .13, .28); k.blob(c, (0, hh + .09, 0), B, 1, .02); hy = hh + .16
        if kind == 'camel': k.blob(tint(c, 1.05), (0, hh + .22, -.04), (.08, .1, .12), 0, 0); k.tube(c, [(0, hh + .06, .2), (0, hh + .1, .34), (0, hh + .34, .4)], [.07, .05, .045], 5); k.blob(c, (0, hh + .38, .47), (.045, .05, .1), 0, 0)
        else: k.rod(c, (0, hy - .03, .17), (0, hy + .16, .32), .085, 5, .7); k.blob(c, (0, hy + .18, .41), (.052, .06, .12), 0, 0); k.add([(-.02, hy + .24, .36), (.02, hy + .24, .36), (.03, hy + .04, .1), (-.03, hy + .04, .1), (0, hy + .27, .3), (0, hy + .12, .1)], [(0, 1, 4), (1, 2, 5, 4), (3, 0, 4, 5)], mane); [k.cone(c, (q * .03, hy + .22, .36), .018, .06, 3) for q in (1, -1)]
        k.rod(mane, (0, hh + .14, -.25), (0, hh - .16, -.34), .035, 4, .4)
        if kind == 'war': bx(k, 0x3d4046, (0, hy + .19, .43), (.115, .07, .18), (.35, 0, 0)); bx(k, COPPER, (0, hh + .05, .27), (.2, .16, .04), (-.3, 0, 0))
        if cloth: f = hh + .245 + (.07 if kind == 'camel' else 0); q = B[0] + .035; V = [(x, y, z) for z in (-.13, .12) for x, y in ((-q, hh + .0), (-q * .8, f - .06), (0, f), (q * .8, f - .06), (q, hh + .0))]; k.add(V, [(i, i + 5, i + 6, i + 1) for i in range(4)], T, 't', jit=.03)
def trough(k, p, ry=0, l=.9, c=WOOD, w=.3):
    with k.at(p, ry): bx(k, c, (0, 0, 0), (l, .24, w)); k.add([(-l / 2 + .05, .245, w / 2 - .05), (l / 2 - .05, .245, w / 2 - .05), (l / 2 - .05, .245, .05 - w / 2), (.05 - l / 2, .245, .05 - w / 2)], [(0, 1, 2, 3)], 0x4f9fbf)
def book(k, p, s=1., ry=0, rx=.5, c=0x8f3f2c):
    """Aufgeschlagenes Buch"""
    with k.at(p, ry, s, rx): bx(k, c, (0, 0, 0), (.5, .03, .36)); [k.add([(0, .035, .16), (e * .12, .085, .16), (e * .23, .04, .16), (0, .035, -.16), (e * .12, .085, -.16), (e * .23, .04, -.16)], [f if e > 0 else tuple(reversed(f)) for f in ((0, 1, 4, 3), (1, 2, 5, 4), (0, 2, 1), (3, 4, 5))], 0xf7f0dc) for e in (1, -1)]; [qz(k, 0x6b5a48, (e * .115, .088, -.08 + i * .07), (.13, .018)) for e in (1, -1) for i in range(3)]
def qz(k, c, p, d, m=None):
    """Waagrechtes Rechteck, Blick nach oben"""
    x, y, z = p; w, l = d[0] / 2, d[1] / 2; k.add([(x - w, y, z + l), (x + w, y, z + l), (x + w, y, z - l), (x - w, y, z - l)], [(0, 1, 2, 3)], c, m or mt(c), jit=.03)
def lamp(k, p, s=1., c=IRON, g=GLOW):
    with k.at(p, 0, s): bx(k, g, (0, .02, 0), (.08, .11, .08), m='g'); k.cone(c, (0, .13, 0), .085, .07, 4, ph=PI / 4); bx(k, c, (0, 0, 0), (.1, .02, .1))
def lampost(k, p, h=.9, c=IRON, s=1.2): k.rod(c, p, (p[0], p[1] + h, p[2]), .03, 5); lamp(k, (p[0], p[1] + h, p[2]), s, c)
def runner(k, p, w, d, h, f0=0., f1=.75, ry=0, trim=GOLD, up=.1, sides=(1, -1), tail=.12):
    """Tuch in Spielerfarbe mit Borte quer über den First; d = halbe Dachtiefe, h = Firsthöhe über p"""
    with k.at(p, ry):
        for s in sides:
            for c, q, o in ((trim, 0, 0), (T, .045, .022)): P = [(x, h * (1 - f) + up + o, s * d * f) for x, f in ((-w / 2 + q, f0 + q * .6), (w / 2 - q, f0 + q * .6), (w / 2 - q, f1 - q * .6), (0, f1 + tail - q * .9), (-w / 2 + q, f1 - q * .6))]; F = (4, 3, 2, 1, 0); F = F if s > 0 else tuple(reversed(F)); k.add(P, [F] + ([tuple(reversed(F))] if c != T else []), c, jit=.02) if c != T else k.add(P, [F], T, 't', jit=.02)
def tent(k, P, n=6, sag=.12, c2=0xf0e2c0, drop=.07):
    """Gespanntes Segel zwischen vier Punkten (hinten links, hinten rechts, vorn rechts, vorn links), Streifen in Spielerfarbe"""
    a, b, c, d = map(V3, P); f = lambda u, v: a.lerp(b, u).lerp(d.lerp(c, u), v) - V3((0, sag * math.sin(v * PI) * (.4 + .6 * math.sin(u * PI)), 0))
    for i in range(n):
        u, w = i / n, (i + 1) / n; own = i % 2 == 0; V = [f(x, v) for v in (0, .35, .7, 1) for x in (u, w)]; F = [(2 * j + 2, 2 * j + 3, 2 * j + 1, 2 * j) for j in range(3)]; k.add(V, F + [tuple(reversed(q)) for q in F], T if own else c2, 't' if own else 'v', jit=.02); e = [V[6], V[7], V[7] - V3((0, drop, 0)), V[6] - V3((0, drop, 0))]; k.add(e, [(0, 3, 2, 1), (1, 2, 3, 0)], T if own else c2, 't' if own else 'v', jit=.02)
def sand(k, p, w, d, c=0xc9ad74, y=.06):
    """Übungsplatz: ebene Fläche, innen unterteilt, damit der Schatten am Rand bleibt"""
    with k.at(p): X, Z = [[-q / 2, -q / 2 + .25, q / 2 - .25, q / 2] for q in (w, d)]; k.add([(x, y, z) for z in Z for x in X], [(j * 4 + i + 4, j * 4 + i + 5, j * 4 + i + 1, j * 4 + i) for j in range(3) for i in range(3)], c, jit=.05)
def rad(k, p, r=.24, ry=0, rz=0, c=DARK, t=.07, c2=WOOD2):
    """Scheibenrad, Achse entlang x"""
    with k.at(p, ry, 1, 0, rz):
        for s in (1, -1): lat(k, [(r, 0), (r, t / 2)], c, 10, ry=0, rz=-s * PI / 2); lat(k, [(r * .8, 0), (r * .78, .01)], c2, 8, (s * t / 2, 0, 0), rz=-s * PI / 2); lat(k, [(r * .25, 0), (r * .2, .03)], IRON, 6, (s * t / 2, 0, 0), rz=-s * PI / 2)
def roskopf(k, p, c, s=1., ry=0):
    with k.at(p, ry, s): k.rod(c, (0, -.12, -.14), (0, .12, .04), .085, 5, .7); k.blob(c, (0, .13, .13), (.052, .06, .12), 0, 0); [k.cone(c, (q * .03, .17, .07), .018, .07, 3) for q in (1, -1)]; k.add([(-.02, .18, .06), (.02, .18, .06), (.02, -.05, -.18), (-.02, -.05, -.18), (0, .23, .0), (0, .05, -.18)], [(0, 1, 4), (1, 2, 5, 4), (3, 0, 4, 5)], 0x2a1d16)
def boxen(k, p, n, w, h, cs, c=WOOD2, f=OAKW, dark=0x2b1f16, sp=.1):
    """Pferdeboxen in der Front: dunkle Öffnung, halbe Tür, Pferdekopf (cs: Farbe oder None)"""
    q = w / n
    with k.at(p):
        for i in range(n):
            x = -w / 2 + q * (i + .5); qd(k, dark, (x, .04, .012), (q - sp, h)); pl(k, c, (x, .04, .02), (q - sp, h * .46, .05))
            with k.at((x, .04, .07)): dg(k, f, (-q / 2 + sp, .05), (q / 2 - sp, h * .42), .06, .02)
            cs[i % len(cs)] and roskopf(k, (x, h * .68, .14), cs[i % len(cs)])
def heil(k, p, s=.2, ry=0, c=GOLD):
    """Zeichen des Heilerhauses: leuchtendes mintgrünes Kreuz auf runder Tafel"""
    with k.at(p, ry): rng(k, c, (0, 0, 0), s * 1.2, .04, 10); disc(k, 0x2f5a50, (0, 0, .046), s, 10); [qd(k, 0x9af0cc, (0, -h / 2, .054 + i * .004), (w, h), 'g') for i, (w, h) in enumerate(((s * .42, s * 1.4), (s * 1.4, s * .42)))]
def kessel(k, p, s=1., c=IRON, f=0x7fc4a8, g=True):
    """Kessel mit Sud über Feuer"""
    with k.at(p, 0, s): [bx(k, BARK, (math.sin(a) * .1, 0, math.cos(a) * .1), (.07, .06, .26), (0, a, 0)) for a in (0, 2.1, 4.2)]; g and bx(k, EMBER, (0, .03, 0), (.16, .05, .16), m='g'); lat(k, [(.1, .12), (.19, .24), (.17, .36)], c, 8, cap=f); k.mark('fire', (0, .06, 0))
def beet(k, p, w, d, n=5, ry=0, cs=(0x8e6bd8, 0x7fae4a, 0xf2b705, 0x5f9440), edge=STONE2):
    """Kräuterbeet mit Einfassung"""
    with k.at(p, ry): bx(k, MUD, (0, 0, 0), (w, .06, d)); [bx(k, edge, (0, 0, e * d / 2), (w + .08, .09, .06)) for e in (1, -1)]; [bx(k, edge, (e * w / 2, 0, 0), (.06, .09, d)) for e in (1, -1)]; [lat(k, [(.06, 0), (.085, .07), (0, .16)], [LEAF, cs[(i + j) % len(cs)]], 5, (-w / 2 + w * (i + .5) / n, .05, (j - .5) * d * .46), k.R()) for i in range(n) for j in range(2)]
def brunnen(k, p, S=None, c=STONE2, r=.27):
    with k.at(p): lat(k, [(r * 1.08, 0), (r, .32), (r * .74, .32), (r * .74, .2)], [c, tint(c, 1.1), 0x5a564e], 8, cap=0x3f8fae); S and ([bx(k, OAKW, (e * r, .3, 0), (.06, .5, .06)) for e in (1, -1)], k.rod(WOOD2, (-r, .66, 0), (r, .66, 0), .03, 5), rf(k, S, (0, .82, 0), r * 2, r * 1.6, .26, .06, rows=2, tw=.22, barge=None))
def karre(k, p, ry=0, load=None, c=WOOD, s=1.):
    with k.at(p, ry, s):
        bx(k, c, (0, .2, 0), (.72, .05, .42)); [bx(k, tint(c, 1.2), (0, .24, e * .21), (.72, .14, .04)) for e in (1, -1)]; [bx(k, tint(c, 1.2), (e * .36, .24, 0), (.04, .14, .42)) for e in (1, -1)]; [k.rod(c, (.34, .22, e * .15), (.82, .05, e * .15), .025, 4) for e in (1, -1)]; [rad(k, (-.08, .18, e * .26), .18, PI / 2, t=.05) for e in (1, -1)]
        if load == 'hay': k.ball(STRAW, (0, .38, 0), (.34, .2, .24), 0, .1)
        elif load == 'tuch': k.ball(STRAW2, (0, .34, 0), (.3, .12, .18), 0, .05); k.add([(-.38, .4, .22), (.3, .4, .22), (.3, .52, 0), (-.38, .52, 0), (.3, .4, -.22), (-.38, .4, -.22)], [(0, 1, 2, 3), (3, 2, 4, 5)], T, 't', jit=.03)
        elif load: [k.rock(q, (x, .25, z), (.12, .12, .1), 7) for x, z, q in ((-.2, .06, load[0]), (.08, -.06, load[1]), (.2, .08, load[0]), (-.05, .02, load[1]))]
def chain(k, a, b, sag=.15, n=8, c=0x4a4d54, s=.05):
    """Kette aus flachen Gliedern"""
    a, b = V3(a), V3(b); P = [a.lerp(b, i / n) - V3((0, sag * math.sin(i / n * PI), 0)) for i in range(n + 1)]
    for i in range(n): k.beam(tint(c, 1.15 if i % 2 else .9), P[i], P[i + 1], s if i % 2 else s * .35, s * .35 if i % 2 else s, 0)
# ====================================================================== 0 Aldermark: Fachwerk auf Feldstein, Eiche, steile Schindeldächer
G0, OAKB, CREAM, FIELD = 0x8f8450, 0x5f4028, 0xf2e6c8, 0xa29a8c
MOS, SHI = (0x66793f, 0x86954c, 0x7d5f3a, .2, .055, .28), (0x8d6641, 0x6f4e33, 0x7c8848, .16, .055, .28)
mid_ = lambda a=.12: lambda u, i: abs(u - .5) < a
two_ = lambda c=.26, a=.07: lambda u, i: abs(abs(u - .5) - c) < a
def fs(k, p, w, h, d, c=FIELD, n=None, ry=0):
    """Feldsteinmauer: Block mit vorstehenden, unregelmäßigen Steinen"""
    with k.at(p, ry):
        bx(k, tint(c, .94), (0, 0, 0), (w, h, d)); n = n or int((w + d) * h * 7)
        for i in range(n):
            q, r = k.R(.17, .34), k.R(.11, .19); r = min(r, h * .95); y = k.R(0, max(.01, h - r)); s = [0, PI / 2, 0, -PI / 2][i % 4]; L = w if s == 0 else d; pl(k, mix(c, k.pick([STONE2, STONE3, 0xb8a78c]), k.R(0, .8)), (k.R(-.5, .5) * (L - q), y, d / 2) if s == 0 else (math.copysign(w / 2, s), y, k.R(-.5, .5) * (L - q)), (q, r, .045), s)
        m = max(1, round(h / .24)); [pl(k, mix(c, STONE2, k.R(.4, 1)), (sx * (w / 2 - (.11 if (i + (sx > 0)) % 2 else .07)), i * h / m, d / 2), ((.22 if (i + (sx > 0)) % 2 else .14), h / m * .92, .05)) for i in range(m) for sx in (1, -1)]
def fw(k, p, w, h, d, n=3, ry=0, sk=.2, diag=True, back=True, inf=CREAM, mid=None):
    """Fachwerkwand: Feldsteinsockel (sk), Putz, Eichenbalken"""
    with k.at(p, ry):
        if sk: fs(k, (0, 0, 0), w + .1, sk, d + .1, n=int((w + d) * 3.4))
        bx(k, inf, (0, sk, 0), (w, h - sk, d)); H = h - sk; nd = max(1, round(n * d / w))
        for s, L, o, m in ((0, w, d / 2, n), (PI / 2, d, w / 2, nd), (-PI / 2, d, w / 2, nd)) + (((PI, w, d / 2, 1),) if back else ()):
            with k.at((0, sk, 0), s):
                with k.at((0, 0, o)):
                    [pl(k, OAKB, (0, y, 0), (L + .06, .09, .045)) for y in (0, H - .09) + ((H * .48,) if mid else ())]; [pl(k, OAKB, (-L / 2 + L * i / m, 0, 0), (.1, H, .05)) for i in range(m + 1)]
                    if diag and s != PI: q = L / m; [dg(k, OAKB, (e * (L / 2 - .03), .06), (e * (L / 2 - q + .05), H - .1), .065, .035) for e in (1, -1)]
def gb0(k, p, w, h, ry=0, crest=True, t=.08):
    """Fachwerkgiebel, Blick nach +z"""
    with k.at(p, ry):
        k.gablewall(CREAM, (0, 0, -t / 2), w, h, t); pl(k, OAKB, (0, 0, 0), (w, .08, .04)); pl(k, OAKB, (0, 0, 0), (.08, h * .86, .035)); [dg(k, OAKB, (e * w * .3, .05), (e * .03, h * .55), .06, .03) for e in (1, -1)]
        crest and oak0(k, (0, h * .4, .05), min(.2, h * .24))
def oak0(k, p, s=.2, ry=0):
    """Zeichen der Aldermark: Eichenblatt auf Scheibe in Spielerfarbe"""
    with k.at(p, ry): rng(k, GOLD, (0, 0, 0), s * 1.2, .03, 10); disc(k, T, (0, 0, .036), s, 10); oakleaf(k, (0, 0, .045), s * .66)
def wn0(k, p, ry=0, w=.24, h=.28, sh=0x5f7f45, box=False, lit=True):
    with k.at(p, ry):
        pl(k, OAKB, (0, -.04, 0), (w + .1, h + .09, .05)); qd(k, GLOW if lit else 0x4a5a5f, (0, 0, .055), (w, h), 'g' if lit else 'v'); qd(k, OAKB, (0, 0, .062), (.03, h)); qd(k, OAKB, (0, h * .48, .062), (w, .03)); sh and [pl(k, sh, (e * (w / 2 + .12), -.03, .01), (.13, h + .06, .035)) for e in (1, -1)]
        if box: pl(k, WOOD, (0, -.14, .03), (w + .12, .09, .11)); [k.ball(c, (x, -.02, .1), .05, 0, .2) for x, c in ((-.09, 0xe4572e), (.0, 0xf2b705), (.09, 0xd86bb0))]
def dr0(k, p, ry=0, w=.42, h=.68, c=0x5f7f45, arch=False):
    with k.at(p, ry):
        pl(k, OAKB if not arch else STONE2, (0, 0, 0), (w + .16, h + .08, .07)); [qd(k, tint(c, q), ((i - 1) * w / 3, 0, .078), (w / 3 * .94, h)) for i, q in enumerate((1, .88, 1.05))]; [qd(k, IRON, (0, h * y, .084), (w * .92, .04)) for y in (.2, .66)]; bx(k, STONE2, (0, 0, .14), (w + .2, .06, .22))
        if arch: [pl(k, STONE2, (x, h - .02 + y, .06), (.16, .13, .04), 0, None, r) for x, y, r in ((-w * .42, .0, .6), (0, .1, 0), (w * .42, .0, -.6))]
def ch0(k, p, h=.8, w=.26, c=FIELD): 
    with k.at(p): bx(k, c, (0, 0, 0), (w, h, w)); [pl(k, mix(c, k.pick([STONE2, STONE3]), k.R(.2, .9)), (k.R(-.05, .05), h * (i + .3) / 4, w / 2), (.15, .11, .03)) for i in range(3)]; bx(k, STONE2, (0, h - .02, 0), (w + .08, .07, w + .08)); lat(k, [(.07, 0), (.055, .12)], TERRA2, 6, (0, h + .05, 0)); k.mark('smoke', (0, h + .22, 0))
def dorm0(k, p, w=.55, h=.42, d=.7, S=MOS, ry=0, win=True):
    with k.at(p, ry): bx(k, CREAM, (0, 0, -d / 2), (w, h, d)); k.gablewall(CREAM, (0, h, -.04), w, w * .62, .08); [pl(k, OAKB, (e * w / 2 * .88, 0, 0), (.07, h, .03)) for e in (1, -1)]; win and wn0(k, (0, .1, 0), 0, w * .4, h * .62, None); rf(k, S, (0, h, -d / 2 + .04), d, w, w * .62, .09, PI / 2, 2, .3, None, OAKB, .06)
def ivy(k, p, w, h, n=7, ry=0):
    with k.at(p, ry): [k.ball(mix(LEAF, LEAF2, k.R()), (k.R(-.5, .5) * w * (1 - i / n * .5), h * (i + .5) / n, .02), (.12, .1, .05), 0, .25, (0, 0, k.R(0, 3))) for i in range(n)]
def appl(k, p, s=1., c=LEAF, fr=0xd0342c):
    with k.at(p, k.R(0, 6), s): k.tube(BARK, [(0, 0, 0), (.03, .3, 0), (0, .55, .02)], [.075, .055, .05], 5); [k.ball(mix(c, LEAF2, k.R()), (math.cos(a) * r, y, math.sin(a) * r), (.29, .25, .29), 0, .12) for a, r, y in ((0, .03, .95), (.4, .24, .74), (2.5, .25, .72), (4.5, .24, .76))]; fr and [lat(k, [(.05, 0), (0, .07)], fr, 4, (math.cos(a) * .4, .72 + k.R(-.05, .2), math.sin(a) * .4), cap=False) for a in (.2, 1.3, 2.4, 3.5, 4.6)]
def garden0(k, p, w, d, rows=3, n=3, ry=0):
    with k.at(p, ry): bx(k, MUD, (0, 0, 0), (w, .05, d)); [lat(k, [(.07, 0), (.085, .05), (0, .13)], [0x8fbf5a, 0xd86f35, 0x5f9440][j % 3], 5, (-w / 2 + w * (i + .5) / n, .05, -d / 2 + d * (j + .5) / rows), k.R()) for j in range(rows) for i in range(n)]
def pup0(k, p, ry=0):
    """Strohpuppe mit Kittel in Spielerfarbe"""
    with k.at(p, ry): k.rod(WOOD, (0, 0, 0), (0, .5, 0), .035, 5); lat(k, [(.14, .26), (.11, .56), (.05, .6)], [T, T], 7, m='t'); k.rod(STRAW, (-.27, .5, 0), (.27, .5, 0), .04, 5); k.ball(STRAW2, (0, .7, 0), .1, 0, .05); rng(k, WOOD2, (-.25, .45, .05), .12, .03, 8)
def ziel0(k, p, ry=0, s=1.):
    """Strohscheibe auf Holzbock"""
    with k.at(p, ry, s):
        [k.beam(WOOD, (e * .22, 0, .05), (e * .1, .72, -.1), .05, .05, 0) for e in (1, -1)]; k.beam(WOOD, (0, 0, -.36), (0, .6, -.1), .05, .05, 0)
        with k.at((0, .44, 0), 0, 1, -.22): rng(k, STRAW, (0, 0, -.04), .32, .08, 10); rings(k, .32, .048); arrows(k, ((.06, .02), (-.09, .1)))
def stall0(k, p, w=1.15, ry=0, goods=0xd0342c, g2=0xe6a52e):
    """Marktstand mit kleinem Satteldach aus gestreiftem Tuch"""
    with k.at(p, ry):
        [bx(k, WOOD, (x * w / 2, 0, z), (.07, .95, .07)) for x in (1, -1) for z in (-.32, .32)]; bx(k, WOOD2, (0, 0, .12), (w, .34, .4)); bx(k, CUT, (0, .34, .12), (w + .06, .04, .46)); n = 6; W = w + .2
        for i in range(n):
            x0, x1 = -W / 2 + W * i / n, -W / 2 + W * (i + 1) / n; c, m = (T, 't') if i % 2 == 0 else (0xf2e6c8, 'v'); V = [(x, y, z) for y, z in ((.84, .5), (.94, .45), (1.28, 0), (.94, -.45)) for x in (x0, x1)]; F = [(0, 1, 3, 2), (2, 3, 5, 4), (4, 5, 7, 6)]; k.add(V, F + [tuple(reversed(f)) for f in F], c, m, jit=.02)
        [k.ball(goods if x < 0 else g2, (x, .42, z), .07, 0, .1) for x in [-w / 2 + .12 + i * (w - .24) / 5 for i in range(6)] for z in (.02, .2)]
def mau(k, a, b, h=.3, w=.2, c=FIELD):
    """Trockenmauer"""
    L = math.dist(a, b); n = max(2, round(L / .28)); ry = math.atan2(-(b[1] - a[1]), b[0] - a[0]); m = max(1, round(h / .15))
    for r in range(m):
        for i in range(n): f = (i + .5 + (.12 if r % 2 else -.12)) / n; bx(k, mix(c, k.pick([STONE2, STONE3, c]), k.R(0, .8)), (a[0] + (b[0] - a[0]) * f, r * h / m, a[1] + (b[1] - a[1]) * f), (L / n * .95, h / m * k.R(.92, 1.08), w * k.R(.85, 1.1)), (0, ry + k.R(-.05, .05), 0))
def palis(k, a, b, h=.5):
    """Zaun aus angespitzten Eichenpfählen"""
    n = max(2, round(math.dist(a, b) / .17))
    for i in range(n): f = (i + .5) / n; x, z = a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f; q = h * k.R(.88, 1.1); lat(k, [(.075, 0), (.07, q), (0, q + .13)], [mix(WOOD, BARK, k.R()), CUT], 5, (x, 0, z), k.R())
# ---------- Wohnhäuser
def h0_0(k):                                                            # Kate: Fachwerk, Moosdach, Holzschuppen, Wäscheleine
    gnd(k, 2.85, 2.85, G0); fw(k, (-.2, 0, -.45), 1.75, .85, 1.25, 3); gab(k, (-.2, .85, -.45), 1.72, 1.22, 1.0, CREAM); rf(k, MOS, (-.2, .85, -.45), 1.75, 1.25, 1.0, .22, rows=4, tw=.3, band=two_(.2, .085)); dr0(k, (-.2, .02, .19)); [wn0(k, (x, .38, .18)) for x in (-.78, .38)]; ch0(k, (.4, 1.15, -.75), .85)
    pf(k, SHI, (1.0, .62, -.5), .5, 1.0, .25, .1, 0, 2); [bx(k, WOOD, (x, 0, -.05), (.07, .62, .07)) for x in (.82, 1.2)]; stp(k, (1.02, 0, -.5), 3, 3, .7, .08, PI / 2); [k.rod(WOOD, (x, 0, .95), (x, .85, .95), .03, 5) for x in (.2, 1.25)]; k.rod(ROPE, (.2, .8, .95), (1.25, .8, .95), .012, 3)
    [k.add([(x - w / 2, .8, .955), (x + w / 2, .8, .955), (x + w / 2 + .02, .8 - h, 1.0), (x - w / 2, .8 - h * .95, .98)], [(0, 3, 2, 1), (1, 2, 3, 0)], c, m, jit=.02) for x, w, h, c, m in ((.45, .3, .44, T, 't'), (.78, .22, .34, 0xf4ecd8, 'v'), (1.06, .26, .42, T, 't'))]; garden0(k, (-.85, 0, .95), .85, .6); bar(k, (.62, 0, .32)); lg(k, (-.2, 0, 1.2), .3, .1, .4)
def h0_1(k):                                                            # Bauernhaus: Feldsteinstock, vorkragendes Fachwerk, Gaube
    gnd(k, 2.9, 2.9, G0); fs(k, (-.1, 0, -.4), 1.8, .75, 1.35, n=11); fw(k, (-.1, .75, -.4), 1.98, .72, 1.55, 4, sk=0, back=False); gab(k, (-.1, 1.47, -.4), 1.95, 1.5, 1.2, CREAM); rf(k, MOS, (-.1, 1.47, -.4), 1.98, 1.55, 1.2, .2, rows=5, tw=.3, band=two_(.3, .07)); dorm0(k, (-.1, 1.58, .37), .56, .36, .7, SHI)
    dr0(k, (-.1, .02, .28), 0, .44, .62, arch=True); [wn0(k, (x, .26, .28), 0, .24, .26, None) for x in (-.72, .5)]; [wn0(k, (x, 1.0, .38), 0, .22, .28, box=x < 0) for x in (-.72, .52)]; oak0(k, (-.1, 1.2, .42), .13); ch0(k, (.6, 1.9, -.75), 1.0);
    garden0(k, (.8, 0, 1.0), .8, .45, 2); rail(k, (-1.3, 1.25), (-.45, 1.3), WOOD2, .32); appl(k, (-1.1, 0, .72), .72); bar(k, (1.12, 0, .35)); mast(k, (.98, 0, .5), 1.25, .55, .36)
def h0_2(k):                                                            # Bürgerhaus: Querbau mit Schaugiebel, Eckturm, Obstgarten
    gnd(k, 2.95, 2.95, G0); fs(k, (0, 0, -.6), 2.35, .8, 1.2, n=7); fw(k, (0, .8, -.6), 2.45, .75, 1.32, 3, sk=0, back=False); gab(k, (0, 1.55, -.6), 2.4, 1.25, 1.1, CREAM); rf(k, MOS, (0, 1.55, -.6), 2.45, 1.32, 1.1, .14, rows=3, tw=.45, band=lambda u, i: abs(u - .8) < .06)
    fs(k, (-.55, 0, .25), 1.15, .8, 1.0, n=6); fw(k, (-.55, .8, .28), 1.25, .75, 1.1, 2, sk=0, back=False, diag=False); gb0(k, (-.55, 1.55, .86), 1.25, 1.05); rf(k, MOS, (-.55, 1.55, .2), 1.3, 1.25, 1.05, .15, PI / 2, 4, .3, band=lambda u, i: abs(u - .5) < .17)
    lat(k, [(.42, 0), (.38, 1.9), (.46, 1.98), (.46, 2.05)], [FIELD, OAKB, OAKB], 8, (.72, 0, .1)); cf(k, MOS, (.72, 2.03, .1), .56, 1.0, 8, 3, band=lambda i, j: j == 0); wn0(k, (.72, 1.35, .46), 0, .2, .3, None); mast(k, (.72, 2.95, .1), .6, .5, .3)
    dr0(k, (-.55, .02, .75), 0, .42, .62, arch=True); [wn0(k, (x, 1.0, .84), 0, .2, .28) for x in (-.83, -.27)]; wn0(k, (.18, .3, .0), 0, .2, .26, None); ch0(k, (.85, 1.95, -.95), 1.0); appl(k, (.85, 0, .95), .72)
# ---------- kleine Bauten
def esse0(k, p, ry=0, c=FIELD, H=2.1):
    """Esse aus Feldstein mit Rauchfang, Glut vorn offen"""
    with k.at(p, ry):
        fs(k, (0, 0, 0), .85, .42, .7, c, 10); bx(k, 0x2a211c, (0, .41, .06), (.7, .03, .5)); bx(k, EMBER, (0, .43, .1), (.5, .03, .34), m='g'); [k.ball(q, (x, .47, z), .06, 0, .2, m='g' if q != 0x2a211c else 'v') for x, z, q in ((-.15, .05, 0xffb04a), (.1, .16, EMBER), (.18, .02, 0x2a211c), (-.05, .2, 0x2a211c))]
        k.add([(-.42, .95, .12), (.42, .95, .12), (.42, .95, -.35), (-.42, .95, -.35), (-.16, 1.3, -.06), (.16, 1.3, -.06), (.16, 1.3, -.34), (-.16, 1.3, -.34)], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (3, 2, 1, 0)], tint(c, .9)); [bx(k, c, (e * .36, .4, -.26), (.13, .58, .16)) for e in (1, -1)]; bx(k, c, (0, 1.28, -.2), (.32, H - 1.28, .28)); bx(k, STONE2, (0, H - .02, -.2), (.4, .08, .36)); k.mark('smoke', (0, H + .15, -.2)); k.mark('fire', (0, .5, .1))
def amb(k, p, ry=0, s=1.):
    """Amboss auf Klotz mit glühendem Eisen"""
    with k.at(p, ry, s): lat(k, [(.15, 0), (.13, .26)], BARK, 7, cap=CUT); bx(k, 0x565c66, (0, .26, 0), (.16, .07, .13)); bx(k, 0x6d737c, (0, .33, 0), (.36, .09, .16)); k.cone(0x6d737c, (.18, .375, 0), .065, .17, 5, (0, 0, -PI / 2)); bx(k, EMBER, (-.03, .42, 0), (.2, .025, .04), m='g'); k.rod(WOOD2, (-.02, .46, .16), (.12, .44, .02), .016, 4); bx(k, IRON, (-.03, .42, .13), (.07, .07, .12))
def schild(k, p, r=.18, ry=0, c=T, c2=GOLD, rx=-.12):
    with k.at(p, ry, 1, rx): rng(k, c2, (0, 0, 0), r * 1.14, .03, 9); disc(k, c, (0, 0, .036), r * .95, 9); lat(k, [(r * .3, .0), (0, r * .28)], c2, 5, (0, 0, .036), rx=PI / 2)
def b0_tower_0(k):                                                      # Ausguck: Eichengerüst auf Feldsteinsockel
    gnd(k, 2.8, 2.8, G0); z = -.15; fs(k, (0, 0, z), 1.5, .42, 1.5); P = [(a, b) for a in (1, -1) for b in (1, -1)]; [k.beam(OAKB, (a * .6, .4, z + b * .6), (a * .52, 1.6, z + b * .52), .13, .13, 0) for a, b in P]
    for e in (1, -1): k.beam(WOOD, (-e * .58, .5, z + .61), (e * .52, 1.5, z + .54), .08, .05, 0); [k.beam(WOOD, (s * .61, .5, z - e * .58), (s * .54, 1.5, z + e * .52), .05, .08, 0) for s in (1, -1)]
    bx(k, OAKB, (0, 1.52, z), (1.5, .08, 1.5)); bx(k, WOOD2, (0, 1.6, z), (1.62, .05, 1.62)); [bx(k, mix(WOOD2, WOOD, k.R()), (-.64 + i * .32, 1.64, z), (.3, .02, 1.6)) for i in range(5)]
    for s in range(4):
        with k.at((0, 1.64, z), s * PI / 2): [bx(k, mix(OAKB, WOOD, k.R(0, .6)), (-.65 + i * .26, 0, .76), (.24, .36 * k.R(.9, 1.1), .05)) for i in range(6)]; bx(k, OAKB, (0, .3, .75), (1.66, .07, .09)); s != 2 and hang(k, (0, .34, .83), .62, .62)
    [bx(k, OAKB, (a * .7, 1.64, z + b * .7), (.1, .78, .1)) for a, b in P]; wf(k, MOS, (0, 2.4, z), 1.5, 1.5, .85, .2, rows=3, tw=.34, band=lambda u, i, q: i == 0); mast(k, (0, 3.2, z), .62, .6, .38); ladder(k, (-.45, 0, 1.05), (-.45, 1.75, .66)); palis(k, (.35, 1.2), (1.25, 1.1), .42); bar(k, (1.05, 0, .55)); stp(k, (-1.1, 0, -.2), 2, 3, .7, .08, PI / 2); lg(k, (.2, 0, 1.15), .4, .1, .5)
def b0_tower_1(k):                                                      # Wehrturm: Feldstein, umlaufende Fachwerkgalerie
    gnd(k, 2.85, 2.85, 0x938a62); z = -.2; fs(k, (0, 0, z), 1.62, .5, 1.62, n=9); fs(k, (0, .45, z), 1.42, 2.0, 1.42, tint(FIELD, 1.05), 19); [k.beam(OAKB, (a * .62 * c, 2.0, z + b * .62 * c), (a * .9, 2.42, z + b * .9), .1, .1, 0) for a, b, c in ((1, 1, 1), (-1, 1, 1), (1, -1, 1), (-1, -1, 1))]; [k.beam(OAKB, (0 + x, 2.0, z + .7), (x, 2.42, z + .92), .1, .1, 0) for x in (-.3, .3)]
    bx(k, OAKB, (0, 2.4, z), (1.9, .1, 1.9)); bx(k, WOOD2, (0, 2.49, z), (1.84, .03, 1.84)); P = [(a, b) for a in (1, -1) for b in (1, -1)]
    for s in range(4):
        with k.at((0, 2.5, z), s * PI / 2): bx(k, CREAM, (0, 0, .88), (1.84, .4, .07)); bx(k, OAKB, (0, .36, .88), (1.92, .08, .12)); [pl(k, OAKB, (x, 0, .915), (.09, .38, .035)) for x in (-.3, .3)]; s != 2 and hang(k, (0, .34, .96), .52, 1.05, emblem=GOLD if s == 0 else None)
    [bx(k, OAKB, (a * .84, 2.5, z + b * .84), (.12, .85, .12)) for a, b in P]; wf(k, MOS, (0, 3.32, z), 1.75, 1.75, 1.05, .2, rows=4, tw=.36, band=lambda u, i, q: i == 1); mast(k, (0, 4.32, z), .65, .62, .4); dr0(k, (0, .02, .62), 0, .42, .68, arch=True);  [bx(k, 0x241e1c, (x, 1.35, .51), (.09, .34, .04)) for x in (-.5, .5)]
    mau(k, (-1.3, 1.2), (-.5, 1.3), .3); mau(k, (.5, 1.3), (1.3, 1.2), .3); torch(k, (.42, 0, .85), .7); bar(k, (1.1, 0, .6)); ivy(k, (-.45, .1, .62), .5, 1.3, 5)
def b0_arms_0(k):                                                       # Waffenschmiede: Werkstatt mit offener Esse unter dem Vordach
    gnd(k, 2.9, 2.9, 0x83754f); fw(k, (-.5, 0, -.6), 1.5, .9, 1.25, 3); gab(k, (-.5, .9, -.6), 1.48, 1.22, 1.0, CREAM); rf(k, SHI, (-.5, .9, -.6), 1.5, 1.25, 1.0, .18, rows=4, tw=.3, band=mid_(.16)); dr0(k, (-.5, .02, .04), 0, .46, .66, 0x5a4030); [wn0(k, (x, .36, .03), 0, .2, .26, None) for x in (-1.0, -.02)]
    esse0(k, (.82, 0, -.45), 0, 0x8f857a, 2.25); amb(k, (.5, 0, .5), .35); bar(k, (1.2, 0, .25), .95, WOOD, 0x4f7f9f); stand_(k, (-.95, 0, .75), .25, .75, 'mix', 4); [schild(k, (x, .2, .42), .17, 0) for x in (-.98, -.2)]
    table(k, (.55, 0, 1.15), .8, .34, .34); [swd(k, (.36 + i * .3, .37, 1.05), 0, 0, .34, rx=PI / 2 - .05) for i in range(2)]; schild(k, (1.12, .12, 1.2), .2, -.2, rx=-.45); [k.rock(0x2a2624, (1.15 + k.R(-.15, .15), 0, -.95 + k.R(-.15, .15)), k.R(.09, .14), 7) for _ in range(4)]; mast(k, (-1.28, 0, .35), 1.75, .62, .42)
def b0_know_0(k):                                                       # Schulhaus: Glockenturm, Eiche mit Rundbank, Lesepult
    gnd(k, 2.9, 2.9, 0x8f9058); fw(k, (.1, 0, -.65), 1.9, .95, 1.15, 4); gab(k, (.1, .95, -.65), 1.88, 1.12, 1.0, CREAM); rf(k, MOS, (.1, .95, -.65), 1.9, 1.15, 1.0, .18, rows=4, tw=.36, band=lambda u, i: abs(u - .75) < .1)
    fs(k, (-.72, 0, -.1), .8, 1.35, .8, n=9); fw(k, (-.72, 1.35, -.1), .9, .6, .9, 1, sk=0, diag=False); bx(k, 0x2b1f16, (-.72, 1.5, .36), (.5, .38, .03)); lat(k, [(.13, 0), (.08, .13), (.05, .2)], BRONZE, 7, (-.72, 1.52, .4)); wf(k, MOS, (-.72, 1.95, -.1), .9, .9, .95, .15, rows=3, tw=.34, band=lambda u, i, q: i == 0); mast(k, (-.72, 2.85, -.1), .5, .5, .32); dr0(k, (-.72, .02, .31), 0, .4, .66, arch=True)
    [wn0(k, (x, .34, -.07), 0, .3, .4) for x in (.22, .78)]; oak0(k, (-.72, 1.08, .33), .14); appl(k, (.85, 0, .75), 1.0, 0x5f9038, None); [bx(k, WOOD2, (.85 + math.sin(a) * .42, .18, .75 + math.cos(a) * .42), (.42, .05, .16), (0, a, 0)) for a in [i / 6 * TAU for i in range(6)]]
    bx(k, OAKB, (-.4, 0, 1.0), (.12, .42, .12)); bx(k, OAKB, (-.4, .0, 1.0), (.34, .06, .34)); book(k, (-.4, .48, 1.0), 1.25); [bx(k, c, (-1.1, .03 + i * .07, 1.0), (.3, .07, .22), (0, i * .3, 0)) for i, c in enumerate((0x8f3f2c, 0x3f6a8f))]
# ---------- Kaserne
def b0_barracks_0(k):                                                   # Burschenhaus der Landwehr mit Übungsplatz hinter Palisaden
    gnd(k, 4.35, 4.35, G0); fw(k, (-.4, 0, -1.3), 3.0, .95, 1.35, 5); gab(k, (-.4, .95, -1.3), 2.96, 1.32, 1.1, CREAM); rf(k, MOS, (-.4, .95, -1.3), 3.0, 1.35, 1.1, .2, rows=4, tw=.32, band=two_(.27, .085)); dr0(k, (-.4, .02, -.6), 0, .56, .7); [wn0(k, (x, .36, -.61)) for x in (-1.45, .65)]; ch0(k, (.6, 1.4, -1.7), .9); dorm0(k, (-.4, 1.1, -.72), .6, .38, .6, SHI, win=False); oak0(k, (-.4, 1.36, -.7), .17)
    pf(k, SHI, (1.65, .95, -1.35), .75, 1.2, .3, .08, 0, 2); [bx(k, OAKB, (x, 0, -.8), (.09, .92, .09)) for x in (1.32, 1.98)]; stand_(k, (1.65, 0, -1.25), 0, .6, 'spear', 4); [schild(k, (x, .38, -.58), .17, 0, rx=-.05) for x in (-.95, .15)]
    sand(k, (.1, 0, .85), 2.7, 1.7); [lg(k, (.1, 0, z), 2.8, .07, 0, WOOD) for z in (.0, 1.7)]; [lg(k, (x, 0, .85), 1.75, .07, PI / 2, WOOD) for x in (-1.27, 1.47)]; [pup0(k, (x, .05, z), r) for x, z, r in ((-.7, .6, .3), (.15, 1.1, -.2), (.95, .55, -.4))]; stand_(k, (-1.75, 0, .5), PI / 2 - .2, .85, 'spear', 5)
    palis(k, (-2.0, 1.5), (-1.3, 2.05), .55); palis(k, (1.35, 2.05), (2.0, 1.5), .55); [mast(k, (s * 1.8, 0, .0 if s > 0 else -.35), 1.95, .78, .5) for s in (1, -1)]; bar(k, (1.85, 0, .7)); sck(k, (-1.65, 0, -.3)); k.mark('spots', (.1, .05, 1.4), PI)
def b0_barracks_1(k):                                                   # Wehrhof: Steinhaus mit Fachwerkstock, Torturm, Rüstflügel
    gnd(k, 4.45, 4.45, 0x948a60); fs(k, (.1, 0, -1.35), 3.7, .9, 1.35, n=26); fw(k, (.1, .9, -1.35), 3.85, .7, 1.5, 7, sk=0); gab(k, (.1, 1.6, -1.35), 3.8, 1.45, 1.1, CREAM); rf(k, MOS, (.1, 1.6, -1.35), 3.85, 1.5, 1.1, .15, rows=4, tw=.34, band=lambda u, i: abs(u - .68) < .1)
    fs(k, (-1.5, 0, .05), 1.05, .85, 1.6, n=12); fw(k, (-1.5, .85, .08), 1.15, .55, 1.65, 2, sk=0, diag=False); gb0(k, (-1.5, 1.4, .93), 1.15, .9); rf(k, MOS, (-1.5, 1.4, .05), 1.7, 1.15, .9, .13, PI / 2, 3, .32, band=mid_(.15)); dr0(k, (-1.5, .02, .87), 0, .5, .64, arch=True); wn0(k, (-1.5, 1.0, .91), 0, .26, .26)
    fs(k, (1.45, 0, -.35), 1.2, 2.1, 1.2, tint(FIELD, 1.05), 24); bx(k, OAKB, (1.45, 2.08, -.35), (1.4, .1, 1.4)); fw(k, (1.45, 2.18, -.35), 1.34, .55, 1.34, 2, sk=0, diag=False); wf(k, MOS, (1.45, 2.73, -.35), 1.34, 1.34, 1.05, .16, rows=4, tw=.34, band=lambda u, i, q: i in (0, 3)); mast(k, (1.45, 3.72, -.35), .7, .68, .42); hang(k, (1.45, 1.95, .34), .62, 1.15); dr0(k, (1.45, .02, .25), 0, .4, .6, 0x5a4030); wn0(k, (1.45, 2.32, .33), 0, .3, .26, None)
    dr0(k, (.0, .02, -.67), 0, .56, .74, arch=True); [wn0(k, (x, 1.08, -.6), 0, .22, .28) for x in (-.5, .05, .6)]; [schild(k, (x, .38, -.63), .18, 0, rx=-.03) for x in (-.6, .6)]; ch0(k, (-.6, 2.1, -1.75), 1.0)
    sand(k, (.2, 0, 1.0), 2.1, 1.6); [lg(k, (.2, 0, z), 2.2, .065, 0, WOOD) for z in (.2, 1.8)]; [lg(k, (x, 0, 1.0), 1.6, .065, PI / 2, WOOD) for x in (-.87, 1.27)]; [pup0(k, (x, .05, z), r) for x, z, r in ((-.35, .9, .3), (.7, 1.15, -.4))]; stand_(k, (1.8, 0, 1.25), -PI / 2, .95, 'mix', 5); mau(k, (-2.0, 1.95), (-1.0, 2.05), .36); mast(k, (-.95, 0, 1.75), 1.5, .64, .42); k.mark('spots', (.2, .05, 1.4), PI)
# ---------- Schießplatz
def b0_range_0(k):                                                      # Schützenwiese: Strohscheiben vor dem Heuwall, Schützenhütte
    gnd(k, 4.35, 4.35, 0x93a258); fw(k, (-1.35, 0, -.95), 1.2, .85, 1.7, 2); gb0(k, (-1.35, .85, -.06), 1.22, 1.0); rf(k, MOS, (-1.35, .85, -.95), 1.7, 1.2, 1.0, .2, PI / 2, 4, .3, band=lambda u, i: abs(u - .5) < .15); dr0(k, (-1.35, .02, -.08), 0, .46, .66)
    [(bx(k, mix(STRAW, STRAW2, k.R()), (-.2 + i * .5, 0, -1.8), (.48, .3, .34)), i % 2 == 0 and bx(k, mix(STRAW, STRAW2, k.R()), (.05 + i * .5, .3, -1.82), (.46, .28, .32))) for i in range(5)]; [ziel0(k, (x, 0, -1.2 + y), .0, 1.35) for x, y in ((-.05, .0), (.85, .15), (1.75, .0))]
    [bx(k, 0xeadfc4, (.4 + i * .9, .03, -.1), (.07, .03, 1.5)) for i in range(2)]; rail(k, (-.5, 1.05), (2.0, 1.05), WOOD2, .42); stand_(k, (-1.4, 0, .75), .2, .95, 'bow', 4); [(bar(k, (x, 0, 1.45), .85), [k.rod(WOOD, (x + a, .25, 1.45 + b), (x + a * 2, .62, 1.45 + b * 2), .014, 3) for a, b in ((.03, .03), (-.04, .01), (.01, -.04))], k.ball(0xf6f1e4, (x, .62, 1.45), .09, 0)) for x in (.1, 1.4)]; bench(k, (.75, 0, 1.6), 0, .75); [mast(k, (x, 0, z), 1.85, .78, .5) for x, z in ((-1.95, 1.2), (2.0, .6))]; appl(k, (-1.7, 0, 1.85), .5, 0x5f9038, None); k.mark('spots', (.8, 0, .6), PI)
def b0_range_1(k):                                                      # Schützenhaus: Stockwerk mit Schießlaube, vier Scheiben vor der Palisade
    gnd(k, 4.45, 4.45, 0x93a258); fs(k, (-1.25, 0, -1.0), 1.65, .8, 1.9, n=18); fw(k, (-1.25, .8, -1.2), 1.75, .75, 1.6, 3, sk=0); gb0(k, (-1.25, 1.55, -.36), 1.75, 1.15); rf(k, MOS, (-1.25, 1.55, -1.15), 1.75, 1.75, 1.15, .16, PI / 2, 4, .3, band=mid_(.16)); dr0(k, (-1.25, .02, -.03), 0, .5, .62, arch=True)
    bx(k, WOOD2, (-1.25, .8, -.02), (1.8, .07, .75)); [bx(k, OAKB, (x, 0, .3), (.1, .8, .1)) for x in (-2.05, -.45)]; bx(k, OAKB, (-1.25, 1.15, .33), (1.8, .07, .07)); [bx(k, WOOD, (-2.0 + i * .25, .86, .33), (.18, .3, .04)) for i in range(7)]; hang(k, (-1.25, 1.16, .39), .9, .55); [wn0(k, (x, 1.0, -.38), 0, .22, .3) for x in (-1.75, -.75)]
    palis(k, (-.25, -1.95), (2.05, -1.95), 1.0); pf(k, SHI, (.95, 1.35, -1.6), 2.3, .7, .25, .06, 0, 2, .32, band=lambda u, i: int(u * 8) % 2 == 0); [bx(k, OAKB, (x, 0, -1.25), (.1, 1.28, .1)) for x in (-.15, 2.02)]; [ziel0(k, (x, 0, z), 0, 1.3) for x, z in ((.25, -.95), (.95, -.8), (1.65, -.95))]; ziel0(k, (1.75, 0, .55), -.25, 1.15)
    rail(k, (-.4, 1.35), (1.2, 1.35), WOOD2, .42); stand_(k, (-1.5, 0, 1.15), .15, 1.1, 'bow', 5); [(bar(k, (x, 0, z), .85), k.ball(0xf6f1e4, (x, .5, z), .1, 0)) for x, z in ((.0, 1.75), (.9, 1.75))]; table(k, (1.65, 0, 1.6), .8, .4, .34); [k.rod(WOOD, (1.4, .37 + i * .02, 1.55 + i * .07), (1.9, .37, 1.5 + i * .07), .014, 3) for i in range(3)]; [mast(k, (x, 0, z), 1.95, .78, .5) for x, z in ((-2.05, 1.6), (2.05, 1.05))]; ivy(k, (-2.08, 0, -1.0), .8, 1.2, 6, -PI / 2); k.mark('spots', (.5, 0, 1.0), PI)
# ---------- Reiterhof
def b0_stable_0(k):                                                     # Pferdestall mit Koppel
    gnd(k, 4.4, 4.4, 0x94824e); fw(k, (-.2, 0, -1.35), 3.3, 1.25, 1.25, 4, diag=False); gab(k, (-.2, 1.25, -1.35), 3.26, 1.22, 1.05, CREAM); rf(k, MOS, (-.2, 1.25, -1.35), 3.3, 1.25, 1.05, .14, rows=4, tw=.33, band=two_(.28, .08)); boxen(k, (-.2, .1, -.66), 4, 3.1, .92, (0x8a5a34, 0xd8c4a0, None, 0x4a3426)); dorm0(k, (-.2, 1.4, -.78), .7, .42, .6, SHI, win=False); qd(k, 0x2b1f16, (-.2, 1.44, -.765), (.46, .36)); k.ball(STRAW, (-.2, 1.52, -.74), (.2, .12, .12), 0, .15)
    P = [(-2.0, -.5), (-2.0, 2.0), (.3, 2.05), None, (1.2, 2.05), (2.0, 2.0), (2.0, -.6)]; [rail(k, a, b, WOOD, .42) for a, b in zip(P, P[1:]) if a and b]; nag(k, (-.75, 0, .75), 1.0, 0xa8703c); nag(k, (.75, 0, 1.05), -2.1, 0x5f4030); trough(k, (1.6, 0, .2), PI / 2); [bx(k, mix(STRAW, STRAW2, k.R()), p, (.42, .26, .28), (0, r, 0)) for p, r in (((-1.6, 0, 1.55), .2), ((-1.2, 0, 1.65), -.2), ((-1.42, .26, 1.6), .6))]
    [mast(k, (s * 1.95, 0, -.72), 2.0, .78, .5) for s in (1, -1)]; bar(k, (1.75, 0, -.95)); k.mark('spots', (0, 0, 1.5), PI)
def b0_stable_1(k):                                                     # Gestüt: Scheune mit Heuluke und Kran, Stallflügel, große Koppel
    gnd(k, 4.45, 4.45, 0x94824e); fs(k, (.75, 0, -1.4), 2.75, .5, 1.3, n=14); fw(k, (.75, .5, -1.4), 2.8, .8, 1.35, 4, sk=0, diag=False); gab(k, (.75, 1.3, -1.4), 2.76, 1.3, 1.1, CREAM); rf(k, MOS, (.75, 1.3, -1.4), 2.8, 1.35, 1.1, .18, rows=4, tw=.33, band=lambda u, i: abs(u - .62) < .12); boxen(k, (.85, .06, -.72), 3, 2.5, .95, (0x8a5a34, None, 0xd8c4a0))
    fs(k, (-1.4, 0, -.75), 1.45, .6, 2.6, n=16); fw(k, (-1.4, .6, -.75), 1.5, .9, 2.65, 2, sk=0); gb0(k, (-1.4, 1.5, .6), 1.5, 1.25, crest=False); rf(k, MOS, (-1.4, 1.5, -.75), 2.65, 1.5, 1.25, .18, PI / 2, 4, .33, band=mid_(.14)); pl(k, OAKB, (-1.4, 0, .57), (.95, 1.05, .07)); [qd(k, WOOD2, (-1.4 + e * .22, .02, .65), (.42, .96)) for e in (1, -1)]
    for e in (1, -1):
        with k.at((-1.4 + e * .22, 0, .655)): dg(k, OAKB, (-.18, .08), (.18, .9), .06, .02); dg(k, OAKB, (.18, .08), (-.18, .9), .06, .02)
    pl(k, 0x2b1f16, (-1.4, 1.62, .64), (.5, .46, .02)); k.ball(STRAW, (-1.4, 1.72, .66), (.22, .13, .1), 0, .15); k.beam(OAKB, (-1.4, 2.35, .4), (-1.4, 2.4, 1.05), .09, .09, 0); k.rod(ROPE, (-1.4, 2.36, .98), (-1.4, 1.6, .98), .014, 3); bx(k, STRAW, (-1.4, 1.36, .98), (.34, .24, .24))
    P = [(-2.0, 1.0), (-2.0, 2.05), (-.2, 2.08), None, (.6, 2.08), (2.08, 2.05), (2.08, -.6)]; [rail(k, a, b, WOOD2, .42) for a, b in zip(P, P[1:]) if a and b]; nag(k, (-.2, 0, .95), .9, 0xa8703c); nag(k, (1.05, 0, 1.4), -1.9, 0x5f4030); nag(k, (1.2, 0, .3), 2.6, 0xd8c4a0, .95); trough(k, (1.75, 0, .5), PI / 2); [bx(k, mix(STRAW, STRAW2, k.R()), p, (.42, .26, .28), (0, r, 0)) for p, r in (((-1.6, 0, 1.6), .2), ((-1.15, 0, 1.72), -.2))]
    [hang(k, (x, 1.22, -.6), .34, .5) for x in (.43, 1.27)]; mast(k, (2.05, 0, -.45), 2.2, .8, .5); mast(k, (-2.05, 0, 1.0), 1.9, .72, .46); k.mark('spots', (.3, 0, 1.6), PI)
# ---------- Markt
def b0_market_0(k):                                                     # Dorfanger mit Marktsäule und drei Ständen
    gnd(k, 4.35, 4.35, 0x9a8c5a); [lat(k, [(r, y), (r * .97, y + .1)], STONE2, 8, (0, 0, -.45), PI / 8) for r, y in ((.62, 0), (.45, .1))]; bx(k, OAKB, (0, .2, -.45), (.16, 1.75, .16)); bx(k, OAKB, (0, 1.62, -.45), (1.15, .1, .1)); [k.beam(OAKB, (e * .07, 1.25, -.45), (e * .4, 1.62, -.45), .06, .06, 0) for e in (1, -1)]; [hang(k, (e * .36, 1.58, -.38), .36, .72) for e in (1, -1)]; oak0(k, (0, 1.98, -.4), .2); k.ball(GOLD, (0, 2.24, -.44), .06, 0)
    stall0(k, (-1.35, 0, -.95), 1.25, .35, 0xd0342c, 0xe6a52e); stall0(k, (1.35, 0, -.95), 1.25, -.35, 0xc98a45, 0xe8c070); stall0(k, (-1.15, 0, 1.05), 1.3, .12, 0x7fae4a, 0xf2ead2); karre(k, (1.0, 0, 1.0), -.4, 'tuch', s=1.2); [crt(k, (x, 0, z), .32, r, f) for x, z, r, f in ((1.75, .55, .3, 0xd0342c), (-.2, 1.75, .2, 0x7fae4a), (.2, 1.6, -.2, 0xe6a52e))]; [sck(k, (x, 0, z), 1.15) for x, z in ((1.85, 1.3), (1.55, 1.6), (1.9, 1.65))]; bar(k, (-1.95, 0, .35)); bar(k, (0, 0, -1.6)); haystack(k, (.6, 0, -1.75), .7); [mast(k, (e * 2.0, 0, .05), 1.8, .72, .46) for e in (1, -1)]; k.mark('spots', (.1, 0, .6), PI)
def b0_market_1(k):                                                     # Markthalle: offene Lauben unten, Fachwerksaal oben, Dachreiter
    gnd(k, 4.45, 4.45, 0xa0957a); [bx(k, mix(0xb0a690, 0x958c7a, k.R()), (-1.6 + i * .64 + (j % 2) * .2, 0, -.1 + j * .42), (.6, .055, .39)) for i in range(5) for j in range(4)]; z = -1.25; bx(k, 0x6b6154, (0, 0, z - .6), (3.5, 1.0, .12)); [bx(k, FIELD, (x, 0, z + e), (.26, .95, .26)) for x in (-1.75, -.6, .6, 1.75) for e in (.6, -.55)]; fw(k, (0, .95, z), 3.8, .85, 1.5, 7, sk=0); gab(k, (0, 1.8, z), 3.75, 1.45, 1.15, CREAM); rf(k, MOS, (0, 1.8, z), 3.8, 1.5, 1.15, .17, rows=4, tw=.34, band=two_(.3, .075))
    [wn0(k, (x, 1.22, z + .76), 0, .22, .3, box=abs(x) > 1) for x in (-1.36, -.82, .82, 1.36)]; oak0(k, (0, 1.4, z + .82), .24); bx(k, OAKB, (0, 2.75, z), (.5, .5, .5)); [pl(k, 0xf2e6c8, (0, 2.85, z + .25), (.34, .34, .02)), disc(k, 0x3a3028, (0, 3.02, z + .285), .13, 8), disc(k, 0xf7f0dc, (0, 3.02, z + .295), .11, 8)]; wf(k, MOS, (0, 3.25, z), .55, .55, .75, .12, rows=2, tw=.3, band=lambda u, i, q: i == 0); mast(k, (0, 3.95, z), .55, .55, .36); [hang(k, (x, .92, z + .78), .55, .42) for x in (-1.18, 0, 1.18)]
    [sck(k, (x, 0, z + .1), 1.2) for x in (-1.3, -1.0, -1.15)]; [bar(k, (x, 0, z + .1)) for x in (1.0, 1.35)]; stall0(k, (-1.35, 0, .55), 1.25, .22, 0xd0342c, 0x7fae4a); stall0(k, (1.35, 0, .55), 1.25, -.22, 0xc98a45, 0xe8c070); stall0(k, (0, 0, 1.6), 1.3, 0, 0x3f78a8, 0xb5432f); karre(k, (-1.5, 0, 1.75), .2, 'hay'); bar(k, (1.75, 0, 1.6)); lampost(k, (-.85, 0, 1.2)); k.mark('spots', (.8, 0, 1.15), PI)
# ---------- Heilerhaus
def b0_temple_0(k):                                                     # Kräuterhaus: runde Kate mit Kegeldach, Beete, Kessel
    gnd(k, 4.3, 4.3, 0x84954f); lat(k, [(1.18, 0), (1.14, .3)], FIELD, 12, (-.5, 0, -.75)); lat(k, [(1.1, .28), (1.1, 1.0)], CREAM, 12, (-.5, 0, -.75)); [bx(k, OAKB, (-.5 + math.sin(a) * 1.09, .28, -.75 + math.cos(a) * 1.09), (.1, .74, .08), (0, a, 0)) for a in [(i + .5) / 12 * TAU for i in range(12)]]; cf(k, MOS, (-.5, .95, -.75), 1.45, 1.45, 12, 4, band=lambda i, j: j == 0 or i % 4 == 0 and j < 3, ph=PI / 12)
    fw(k, (-.5, 0, .45), .9, .85, .55, 1, diag=False, back=False); gb0(k, (-.5, .85, .72), .92, .7, crest=False); rf(k, MOS, (-.5, .85, .35), .7, .9, .7, .13, PI / 2, 3, .26); dr0(k, (-.5, .02, .74), 0, .46, .66, arch=True); heil(k, (-.5, 1.12, .76), .16); [wn0(k, (-.5 + math.sin(a) * 1.12, .42, -.75 + math.cos(a) * 1.12), a, .22, .28, None, box=True) for a in (.95, -.95)]
    ch0(k, (-.95, 1.5, -1.3), .95, .24); [beet(k, p, .95, .42, 4, r) for p, r in (((1.35, 0, -.9), .1), ((1.45, 0, -.2), -.05), ((1.4, 0, .5), .08))]; kessel(k, (.5, 0, 1.25), 1.2); brunnen(k, (-1.6, 0, 1.15), SHI); [k.rod(OAKB, (x, 0, 1.45), (x, .8, 1.45), .035, 4) for x in (1.0, 1.9)]; k.rod(OAKB, (.95, .78, 1.45), (1.95, .78, 1.45), .025, 4); [lat(k, [(.0, 0), (.08, .06), (.03, .26)], c, 5, (1.12 + i * .19, .5, 1.45), cap=False) for i, c in enumerate((0x8e6bd8, 0x6f9a4a, 0xd9b04a, 0x7fae4a))]; [mast(k, (x, 0, z), 1.75, .72, .46) for x, z in ((1.95, -1.55), (-1.95, .3))]; bench(k, (.35, 0, .75), .2, .6); k.mark('spots', (.1, 0, 1.6), PI)
def b0_temple_1(k):                                                     # Hospital: Steinkapelle mit Glockenturm, Krankenflügel, Kräuterhof
    gnd(k, 4.45, 4.45, 0x84954f); z = -.75; fs(k, (-.35, 0, z), 1.75, 1.55, 2.5, n=34); gab(k, (-.35, 1.55, z), 2.5, 1.75, 1.35, FIELD, PI / 2); rf(k, MOS, (-.35, 1.55, z), 2.5, 1.75, 1.35, .16, PI / 2, 5, .33, band=lambda u, i: abs(u - .42) < .13); fs(k, (-.35, 0, .75), 1.0, 2.5, .85, tint(FIELD, 1.06), 24); bx(k, OAKB, (-.35, 2.48, .75), (1.16, .09, 1.0)); fw(k, (-.35, 2.57, .75), 1.05, .5, .9, 2, sk=0, diag=False); wf(k, MOS, (-.35, 3.07, .75), 1.05, .95, 1.3, .14, rows=4, tw=.32, band=lambda u, i, q: i == 0); mast(k, (-.35, 4.3, .75), .55, .56, .36)
    bx(k, 0x2b1f16, (-.35, 2.66, 1.2), (.42, .34, .02)); lat(k, [(.11, 0), (.07, .12), (.04, .18)], BRONZE, 7, (-.35, 2.68, 1.24)); dr0(k, (-.35, .02, 1.18), 0, .5, .74, arch=True); heil(k, (-.35, 1.35, 1.2), .24); hang(k, (-.35, 2.3, 1.26), .5, .55); [(bx(k, FIELD, (-.35 + s * 1.0, 0, zz), (.26, 1.1, .24)), k.add([(-.35 + s * .87, 1.1, zz + .12), (-.35 + s * 1.13, 1.1, zz + .12), (-.35 + s * .87, 1.35, zz + .12), (-.35 + s * .87, 1.1, zz - .12), (-.35 + s * 1.13, 1.1, zz - .12), (-.35 + s * .87, 1.35, zz - .12)], [f if s > 0 else tuple(reversed(f)) for f in ((0, 1, 2), (4, 3, 5), (1, 4, 5, 2))], tint(FIELD, 1.1))) for s in (1, -1) for zz in (-1.75, -.85, .05)]; [(pl(k, OAKB, (-.35 + s * .875, .55, zz), (.34, .78, .04), s * PI / 2), pl(k, 0x9ae0c8, (-.35 + s * .915, .6, zz), (.24, .66, .01), s * PI / 2, 'g')) for s in (1, -1) for zz in (-1.3, -.4)]
    fw(k, (1.5, 0, -1.2), 1.15, .9, 1.6, 2); gb0(k, (1.5, .9, -.39), 1.15, .9, crest=False); rf(k, SHI, (1.5, .9, -1.2), 1.6, 1.15, .9, .13, PI / 2, 4, .32, band=mid_(.17)); dr0(k, (1.5, .02, -.38), 0, .42, .64); ch0(k, (1.75, 1.3, -1.6), .8, .24); [beet(k, p, w, .42, n) for p, w, n in (((1.45, 0, .45), 1.1, 5), ((1.45, 0, 1.1), 1.1, 5), ((-1.6, 0, 1.35), .8, 3))]; brunnen(k, (-1.65, 0, .45), SHI); appl(k, (1.7, 0, 1.75), .75, 0x5f9038, None); bench(k, (.75, 0, 1.75), 0, .7); [mast(k, (x, 0, 1.75), 1.65, .68, .44) for x in (-1.15, .3)]; k.mark('spots', (-.35, 0, 1.8), PI)
# ---------- Belagerungswerk
def onager(k, p, ry=0, s=1., wheels=3):
    """Halbfertiges Katapult: Rahmen, Wurfarm mit Löffel, ein Rad fehlt noch"""
    with k.at(p, ry, s):
        [bx(k, CUT, (e * .36, .2, 0), (.12, .16, 1.7)) for e in (1, -1)]; [bx(k, WOOD2, (0, .22, z), (.84, .12, .12)) for z in (-.72, .1, .72)]; [k.beam(CUT, (e * .36, .34, .35), (e * .32, 1.1, .12), .11, .11, 0) for e in (1, -1)]; [k.beam(WOOD2, (e * .36, .34, -.5), (e * .32, 1.02, .08), .08, .08, 0) for e in (1, -1)]; bx(k, WOOD, (0, 1.02, .1), (.84, .13, .14)); k.rod(ROPE, (-.4, .42, .1), (.4, .42, .1), .09, 7); k.beam(CUT, (0, .42, .1), (0, 1.0, -.95), .1, .1, 0); lat(k, [(.08, 0), (.17, .1)], WOOD, 8, (0, 1.0, -1.0), cap=DARK)
        [rad(k, (e * .5, .24, z), .25) for e, z in ((1, -.5), (1, .5), (-1, -.5), (-1, .5))[:wheels]]; wheels < 4 and bx(k, STONE2, (-.5, 0, .5), (.26, .2, .24))
def b0_siege_0(k):                                                      # Zimmerhof: offene Halle, Katapult in Arbeit, Kran
    gnd(k, 4.45, 4.45, 0x8f7f52); [bx(k, STONE2, (x, 0, z), (.26, .14, .26)) for x in (-1.9, 0, 1.9) for z in (-1.9, -.6)]; [bx(k, OAKB, (x, .1, z), (.16, 1.5, .16)) for x in (-1.9, 0, 1.9) for z in (-1.9, -.6)]; [bx(k, OAKB, (0, 1.55, z), (4.0, .14, .16)) for z in (-1.9, -.6)]; [k.beam(OAKB, (x + e * .05, 1.15, -.6), (x + e * .42, 1.58, -.6), .08, .08, 0) for x, e in ((-1.9, 1), (0, 1), (0, -1), (1.9, -1))]; bx(k, WOOD, (0, 0, -1.97), (3.8, 1.5, .06)); gab(k, (0, 1.68, -1.25), 3.95, 1.35, 1.0, WOOD2); rf(k, MOS, (0, 1.68, -1.25), 4.0, 1.4, 1.0, .18, rows=4, tw=.36, band=two_(.24, .09)); [hang(k, (x, 1.55, -.48), .55, .72) for x in (-.95, .95)]
    table(k, (-1.0, 0, -1.35), 1.1, .42, .42); [k.rod(WOOD, (-1.4, .44, -1.4 + i * .1), (-.7, .46, -1.45 + i * .1), .018, 4) for i in range(2)]; brt(k, (.95, 0, -1.35), 5, .6, 1.3); onager(k, (-.55, 0, .85), .4, 1.12); rad(k, (.65, .27, 1.75), .27, .5, .22); stp(k, (1.65, 0, .75), 3, 4, 1.15, .1, PI / 2); lg(k, (-.2, 0, 1.95), .9, .07, .1, CUT)
    bx(k, OAKB, (.85, 0, .05), (.16, 2.0, .16)); k.beam(OAKB, (1.05, 1.95, .05), (-.35, 2.2, .45), .1, .1, 0); k.beam(OAKB, (.85, 1.35, .05), (.2, 2.07, .28), .07, .07, 0); k.rod(ROPE, (-.28, 2.16, .43), (-.28, 1.5, .43), .016, 3); bx(k, IRON, (-.28, 1.4, .43), (.1, .12, .06)); [k.rock(STONE2, p, .17, 9) for p in ((-1.8, 0, 1.65), (-1.5, 0, 1.75), (-1.65, .2, 1.68))]; [mast(k, (e * 2.02, 0, -.25), 2.0, .78, .5) for e in (1, -1)]; k.mark('spots', (.45, 0, 1.2), PI)
# ---------- Speicher, Holzplatz, Grube (3 × 2)
def b0_store_0(k):                                                      # Kornspeicher auf Steinpilzen, Planwagen, Garben
    gnd(k, 4.35, 2.85, 0x9c8a4c); [(lat(k, [(.11, 0), (.07, .24)], STONE2, 6, (x, 0, z)), lat(k, [(.17, .24), (.19, .28), (.08, .35)], STONE2, 6, (x, 0, z))) for x in (-1.75, -.75, .25) for z in (-1.0, -.1)]; bx(k, OAKB, (-.75, .33, -.55), (2.4, .12, 1.25)); fw(k, (-.75, .44, -.55), 2.3, .72, 1.2, 3, sk=0, diag=False, back=False); gab(k, (-.75, 1.16, -.55), 2.26, 1.16, 1.0, CREAM); rf(k, MOS, (-.75, 1.16, -.55), 2.3, 1.2, 1.0, .15, rows=4, tw=.32, band=two_(.27, .085))
    pl(k, OAKB, (-.75, .46, .05), (.62, .64, .05)); [qd(k, WOOD2, (-.75 + e * .14, .48, .105), (.25, .56)) for e in (1, -1)]; [bx(k, WOOD2, (-.75, 0, .42 - i * .13), (.6, .12 * (i + 1), .13)) for i in range(3)]; [wn0(k, (x, .72, .05), 0, .18, .2, None, lit=False) for x in (-1.5, 0)];
    pf(k, SHI, (1.4, .95, -.75), 1.15, .95, .28, .1, 0, 2, .32, band=lambda u, i: abs(u - .5) < .2); [bx(k, OAKB, (x, 0, z), (.09, h, .09)) for x in (.9, 1.9) for z, h in ((-.3, .95), (-1.2, 1.15))]; [sck(k, p, 1.25) for p in ((1.15, 0, -.65), (1.5, 0, -.6), (1.32, .3, -.7))]; karre(k, (1.0, 0, .85), .25, 'tuch', s=1.15)
    for x, z in ((-1.85, .75), (-1.55, .95), (-1.3, .7)): lat(k, [(.11, 0), (.06, .22), (.15, .44)], [STRAW2, STRAW], 6, (x, 0, z), k.R(), STRAW)
    bar(k, (-.2, 0, .35)); mast(k, (-2.0, 0, .25), 1.75, .7, .45); k.mark('spots', (-.2, 0, 1.0), PI)
def b0_wood_0(k):                                                       # Holzplatz: Sägegrube, Stapel, Schuppen
    gnd(k, 4.35, 2.85, 0x8f7c4c); [bx(k, OAKB, (x, 0, z), (.12, h, .12)) for x in (-1.95, -.35) for z, h in ((-.25, 1.1), (-1.25, 1.35))]; bx(k, WOOD, (-1.15, 0, -1.28), (1.6, 1.3, .06)); pf(k, MOS, (-1.15, 1.15, -.75), 1.7, 1.0, .35, .16, 0, 3, .32, band=two_(.22, .1)); stp(k, (-1.15, 0, -.85), 3, 3, 1.3, .12)
    stp(k, (1.35, 0, -.85), 4, 5, 1.35, .1); [bx(k, OAKB, (x, 0, -.3), (.08, .75, .08)) for x in (.75, 1.95)]
    [k.beam(WOOD, (x, 0, z + e * .22), (x, .58, z - e * .1), .09, .09, 0) for x in (-.95, .25) for z in (.45,) for e in (1, -1)]; lg(k, (-.35, .5, .45), 1.75, .14, 0, WOOD); bx(k, CUT, (-.35, .76, .45), (1.7, .02, .12)); bx(k, STEEL, (-.1, .25, .45), (.17, .85, .02)); bx(k, WOOD2, (-.1, 1.08, .45), (.06, .06, .42)); bx(k, WOOD2, (-.1, .24, .45), (.06, .06, .42)); [bx(k, mix(CUT, STRAW, k.R()), (-.1 + k.R(-.4, .4), .045, .75 + k.R(-.2, .2)), (.12, .02, .07), (0, k.R(0, 3), 0)) for _ in range(6)]
    brt(k, (1.4, 0, .75), 5, .55, 1.2, .12); lat(k, [(.2, 0), (.17, .26)], BARK, 8, (.5, 0, 1.1), cap=CUT); axe(k, (.73, .71, .94), .6, 2.6, .55); lg(k, (-1.6, 0, .85), .5, .1, .5, BARK); lg(k, (-1.45, 0, 1.1), .5, .1, .2, BARK); [mast(k, (x, 0, z), 1.75, .7, .45) for x, z in ((-2.0, .35), (.35, -.9))]; k.mark('spots', (.3, 0, .9), PI)
def b0_stone_0(k):                                                      # Grubenhaus: Stollen im Fels, Haspelturm, Lore mit Golderz
    gnd(k, 4.35, 2.85, 0x8d8468); [k.rock(mix(FIELD, STONE3, k.R()), p, d, 12) for p, d in (((-1.5, 0, -.85), (.62, 1.1, .55)), ((-.75, 0, -.9), (.7, 1.35, .48)), ((-1.8, 0, -.3), (.4, .6, .4)), ((-.15, 0, -.9), (.5, .85, .42)))]; bx(k, 0x14100e, (-.95, 0, -.5), (.72, .8, .3)); [bx(k, OAKB, (-.95 + e * .4, 0, -.3), (.13, .85, .16)) for e in (1, -1)]; bx(k, OAKB, (-.95, .82, -.3), (1.1, .15, .2)); [k.ball(GOLD, p, .07, 0, .2) for p in ((-1.5, .72, -.4), (-.35, .6, -.62), (-1.7, .35, .02))]
    [bx(k, IRON, (-.95 + e * .16, .03, .35), (.04, .04, 1.4)) for e in (1, -1)]; [bx(k, WOOD, (-.95, .02, -.1 + i * .28), (.5, .03, .09)) for i in range(5)]; V = (-.95, .12, .62); bx(k, WOOD, V, (.5, .3, .62)); [bx(k, IRON, (-.95, .12 + y, .62), (.53, .05, .65)) for y in (.02, .24)]; [rad(k, (-.95 + e * .27, .12, .62 + q * .2), .1, 0, c=IRON, t=.04) for e in (1,) for q in (1, -1)]; [k.rock(c, (x, .38, z), (.13, .14, .13), 7) for x, z, c in ((-1.05, .5, STONE2), (-.83, .7, GOLD), (-1.07, .8, STONE2), (-.85, .45, GOLD))]
    x, z = 1.1, -.55; fs(k, (x, 0, z), 1.3, .28, 1.2, n=10); bx(k, 0x14100e, (x, .24, z), (.8, .06, .7)); [k.beam(OAKB, (x + a * .55, .25, z + b * .5), (x + a * .5, 1.3, z + b * .42), .11, .11, 0) for a in (1, -1) for b in (1, -1)]; k.rod(WOOD2, (x - .6, .85, z), (x + .6, .85, z), .08, 7); k.rod(ROPE, (x, .85, z + .07), (x, .4, z + .07), .02, 4); lat(k, [(.1, 0), (.14, .2)], WOOD, 7, (x, .3, z + .07), cap=0xb0703c); k.beam(IRON, (x + .62, .85, z), (x + .62, .62, z + .12), .04, .04, 0)
    gab(k, (x, 1.3, z), 1.1, .95, .8, WOOD2, PI / 2); rf(k, MOS, (x, 1.3, z), 1.1, 1.05, .85, .17, PI / 2, 4, .32, band=mid_(.2)); [bx(k, mix(FIELD, STONE2, k.R()), p, (.4, .26, .28), (0, r, 0)) for p, r in (((.35, 0, .85), .1), ((.8, 0, .9), -.1), ((.57, .26, .87), .3))]; [k.rock(GOLD if i % 2 else 0x8a6a42, (1.6 + k.R(-.2, .2), 0, .75 + k.R(-.15, .2)), k.R(.1, .16), 7) for i in range(4)]; k.beam(WOOD2, (.1, 0, .35), (.2, .62, .15), .05, .05, 0); k.beam(STEEL, (-.02, .6, .2), (.4, .6, .12), .05, .05, 0); [mast(k, (x_, 0, z_), 1.75, .7, .45) for x_, z_ in ((-2.0, .75), (2.0, .25))]; k.mark('spots', (0, 0, .9), PI)
# ---------- Burg
def zin(k, p, w, n, c, ry=0, s=.2, h=.2, t=.14):
    """Zinnenreihe entlang x"""
    with k.at(p, ry): [bx(k, mix(c, STONE2, k.R(0, .7)), (-w / 2 + w * (i + .5) / n, 0, 0), (s, h, t)) for i in range(n)]
def b0_castle_0(k):                                                     # Eichenburg: Feldsteinring mit überdachtem Wehrgang, vier Rundtürme, Fachwerkpalas auf dem Bergfried
    gnd(k, 5.85, 5.85, 0x9a9068); k.ao = 1.2; k.aos = .52; R = 2.2; c = FIELD
    for a, b, h in (((-R, -R), (R, -R), 0), ((-R, R), (-R, -R), 1), ((R, -R), (R, R), 1), ((-R, R), (-.8, R), 1), ((.8, R), (R, R), 1)):
        L = math.dist(a, b)
        with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), math.atan2(-(b[1] - a[1]), b[0] - a[0])):
            fs(k, (0, 0, 0), L, 1.15, .46, c, n=int(L * 3)); bx(k, OAKB, (0, 1.13, 0), (L, .09, .66)); n = max(2, round(L / .5)); [bx(k, CREAM if i % 2 else OAKW, (-L / 2 + L * (i + .5) / n, 1.2, .27), (L / n * .98, .34, .07)) for i in range(n)]; pf(k, SHI, (0, 1.78, .02), L, .62, .22, 0, 0, 2, .42, band=(lambda u, i: abs(u - .5) < .16) if h else None, barge=None); [bx(k, OAKB, (-L / 2 + L * (i + .5) / 2, 1.2, -.22), (.08, .7, .08)) for i in range(2)]
    for sx in (1, -1):
        for sz in (1, -1):
            with k.at((sx * R, 0, sz * R)):
                lat(k, [(.66, 0), (.6, .3), (.56, 2.05), (.68, 2.2), (.68, 2.65)], [tint(c, .9), c, OAKB, CREAM], 10); [pl(k, mix(c, k.pick([STONE2, STONE3]), k.R(.2, 1)), (math.sin(a) * .575, y, math.cos(a) * .575), (.24, .14, .04), a) for a, y in [(k.R(-1.6, 1.6) + (PI if sz < 0 and i % 3 == 0 else 0), k.R(.35, 1.85)) for i in range(7)]]; [pl(k, OAKB, (math.sin(a) * .65, 2.2, math.cos(a) * .65), (.09, .45, .05), a) for a in [(i + .5) / 10 * TAU + (PI if sz < 0 else 0) for i in (-3, -2, -1, 0, 1, 2)]]; cf(k, MOS, (0, 2.62, 0), .86, 1.15, 10, 4, band=lambda i, j: j == 0); mast(k, (0, 3.72, 0), .62, .64, .4); sz > 0 and hang(k, (0, 1.95, .66), .5, 1.0)
    [fs(k, (s * .74, 0, R), .62, 1.95, .95, tint(c, 1.05), 14) for s in (1, -1)]; bx(k, c, (0, 1.2, R), (.9, .75, .7)); fw(k, (0, 1.95, R), 2.1, .5, 1.0, 5, sk=0, diag=False); gb0(k, (0, 2.45, R + .46), 2.1, .9); rf(k, MOS, (0, 2.45, R), 1.0, 2.1, .9, .12, PI / 2, 4, .32, band=lambda u, i: i in (1, 2)); bx(k, 0x1c1512, (0, 0, R + .05), (.86, 1.2, .7)); [bx(k, OAKB, (x, .05, R + .44), (.07, 1.12, .05)) for x in (-.32, -.11, .11, .32)]; [bx(k, IRON, (0, y, R + .47), (.84, .06, .03)) for y in (.3, .7, 1.0)]; bx(k, WOOD, (0, .02, R + .62), (.95, .07, .4)); [hang(k, (s * .74, 1.75, R + .56), .42, 1.05) for s in (1, -1)]
    z = -.55; fs(k, (0, 0, z), 2.25, .7, 2.05, tint(c, .96), 14); fs(k, (0, .6, z), 2.05, 2.5, 1.85, tint(c, 1.08), 32); [k.beam(OAKB, (x, 2.75, z + .92), (x, 3.1, z + 1.12), .1, .1, 0) for x in (-.8, -.27, .27, .8)]; bx(k, OAKB, (0, 3.08, z), (2.4, .1, 2.2)); fw(k, (0, 3.18, z), 2.35, .8, 2.15, 5, sk=0); [wn0(k, (x, 3.4, z + 1.1), 0, .24, .34) for x in (-.7, 0, .7)]; [wn0(k, (s * 1.2, 3.4, z + e), s * PI / 2, .24, .34) for s in (1, -1) for e in (-.5, .4)]
    wf(k, MOS, (0, 3.98, z), 2.35, 2.15, 1.75, .2, rows=6, tw=.34, band=lambda u, i, q: i == 1 or (i == 2 and int(u * 7) % 2 == 0)); dorm0(k, (0, 4.15, z + 1.12), .62, .44, .8, SHI); ch0(k, (.75, 4.7, z - .3), .85); mast(k, (0, 5.65, z), .85, 1.0, .6); [hang(k, (s * .68, 2.75, z + 1.0), .5, 1.4) for s in (1, -1)]; oak0(k, (0, 2.3, z + .98), .34); dr0(k, (0, .04, z + 1.04), 0, .6, .9, arch=True); [wn0(k, (0, 1.4, z + .95), 0, .2, .4, None)]
    appl(k, (1.35, 0, 1.2), .85, 0x5f9038, None); brunnen(k, (-1.3, 0, 1.15)); bar(k, (-1.5, 0, .3)); stand_(k, (1.45, 0, .2), -PI / 2, .7, 'spear', 4); k.mark('spots', (0, 3.2, .8), 0)
# ---------- Hafen
def see(k): k.cull = False; k.ao = .45; k.aos = .42
def net(k, p, w, h, ry=0, c=0xcdbb8a, f=0xd0342c):
    """Fischernetz auf Trockengestell"""
    with k.at(p, ry):
        [k.rod(WOOD, (e * w / 2, 0, 0), (e * w / 2, h + .08, 0), .035, 4) for e in (1, -1)]; k.rod(WOOD2, (-w / 2 - .08, h, 0), (w / 2 + .08, h, 0), .025, 4); s = lambda u: h * (.28 + .22 * abs(u))
        for i in range(7): u = -1 + i / 3; k.rod(c, (u * w / 2 * .94, h, .0), (u * w / 2 * .9, s(u), .06), .009, 3)
        for j in (.25, .5, .75, 1): [k.rod(c, (u0 * w / 2 * .93, h - (h - s(u0)) * j, .06 * j), (u1 * w / 2 * .93, h - (h - s(u1)) * j, .06 * j), .009, 3) for u0, u1 in ((-1, -.33), (-.33, .33), (.33, 1))]
        [k.ball(f, (u * w / 2, s(u) - .02, .07), .045, 0) for u in (-.9, -.3, .3, .9)]
def poll(k, x, z, c=WOOD, top=CUT, h=.42, r=.085): lat(k, [(r, -1.4), (r * .95, h), (r * .6, h + .08)], [c, top], 7, (x, 0, z), k.R(), top); lat(k, [(r * 1.12, h - .16), (r * 1.12, h - .07)], ROPE, 7, (x, 0, z), cap=False)
def steg(k, x, w, z0, z1, c=(WOOD2, WOOD), p=WOOD, y=.22, st=.2, poller=True):
    """Holzsteg: Bohlen quer auf Balken und Pfählen bis y = −1,4"""
    [bx(k, p, (x + e * (w / 2 - .12), y - .16, (z0 + z1) / 2), (.1, .12, z1 - z0)) for e in (1, -1)]; n = round((z1 - z0) / st); [bx(k, mix(c[0], c[1], k.R()), (x + k.R(-.02, .02), y - .05 + k.R(0, .012), z0 + (z1 - z0) * (i + .5) / n), (w * k.R(.97, 1.03), .06, (z1 - z0) / n * .92)) for i in range(n)]
    m = max(2, round((z1 - z0) / 1.1) + 1)
    for i in range(m):
        z = z0 + .12 + (z1 - z0 - .24) * i / (m - 1); [lat(k, [(.075, -1.4), (.07, y - .06)], p, 6, (x + e * (w / 2 - .06), 0, z), k.R()) for e in (1, -1)] if not poller or i < m - 1 else [poll(k, x + e * (w / 2 - .04), z - .02, p) for e in (1, -1)]
def b0_harbor_0(k):                                                     # Eichenhafen: Fachwerkspeicher, Tretkran, zwei Bohlenstege
    with k.at((0, 0, -1.55)): gnd(k, 4.3, 2.8, 0x938a5c)
    see(k); fs(k, (0, -.5, -.25), 4.3, .66, .5, n=22); bx(k, WOOD2, (0, .14, -.35), (4.36, .05, .85)); [bx(k, mix(WOOD2, WOOD, k.R()), (0, .165, z), (4.4, .055, .2)) for z in (-.66, -.44, -.22, .0)]; steg(k, 0, 4.36, .08, .72, st=.21, poller=False); [steg(k, e * 1.72, .78, .72, 2.95) for e in (1, -1)]
    z = -1.75; fs(k, (-.55, 0, z), 2.6, .7, 1.75, n=22); fw(k, (-.55, .7, z), 2.75, .8, 1.9, 5, sk=0); gab(k, (-.55, 1.5, z), 2.7, 1.85, 1.35, CREAM); rf(k, MOS, (-.55, 1.5, z), 2.75, 1.9, 1.35, .17, rows=5, tw=.33, band=two_(.29, .085)); pl(k, OAKB, (-.55, .02, z + .88), (1.1, .74, .08)); [qd(k, WOOD2, (-.55 + e * .25, .03, z + .965), (.47, .66)) for e in (1, -1)]; [wn0(k, (x, .95, z + .96), 0, .26, .32, box=x < -1) for x in (-1.45, -.95, -.15, .4)]; dorm0(k, (-.55, 1.72, z + .95), .7, .46, .8, SHI); ch0(k, (.4, 2.1, z - .4), .9)
    x, z = 1.55, -.95; fs(k, (x, 0, z), .95, .35, .95, n=8); bx(k, OAKB, (x, .3, z), (.2, 2.1, .2)); [k.beam(OAKB, (x + a * .38, .35, z + b * .38), (x + a * .06, 1.3, z + b * .06), .09, .09, 0) for a in (1, -1) for b in (1, -1)]; k.beam(OAKB, (x + .25, 1.95, z - .4), (x - .45, 2.65, z + 1.45), .13, .13, 0); k.beam(OAKB, (x, 1.25, z), (x - .25, 2.25, z + .85), .09, .09, 0); rad(k, (x + .28, 1.25, z), .48, 0, c=WOOD, t=.2, c2=CUT); k.rod(ROPE, (x - .43, 2.6, z + 1.4), (x - .43, 1.1, z + 1.4), .018, 4); crt(k, (x - .43, .82, z + 1.4), .34, .3); wf(k, MOS, (x, 2.36, z), .5, .5, .4, .18, rows=2, tw=.34, band=lambda u, i, q: i == 0)
    [bar(k, (a, .22, b)) for a, b in ((-1.95, .35), (-1.65, .42), (-1.8, .12))]; crt(k, (.25, .2, -.1), .36, .2, 0x9fb8c0); crt(k, (.65, .2, .05), .3, -.2); net(k, (-1.0, .2, .3), 1.0, .62, .1); lampost(k, (-1.95, .2, 1.9), .85); lampost(k, (1.98, .2, 1.9), .85); [mast(k, (e * 1.72, .2, .95), 1.55, .7, .45) for e in (1, -1)]; lat(k, [(.14, 0), (.12, .06), (.05, .06), (.05, .02)], mix(ROPE, WOOD, .4), 8, (1.5, .2, 2.2), cap=WOOD); k.mark('spots', (0, .22, .4), PI)
# ---------- Mauern
def b0_walls_c(k):
    k.ao = .6; k.aos = .6; bx(k, tint(FIELD, .88), (0, 0, 0), (.64, .14, .64)); fs(k, (0, .1, 0), .54, .72, .54, n=8); bx(k, OAKB, (0, .8, 0), (.66, .08, .66)); [bx(k, OAKB, (a * .24, .88, b * .24), (.09, .12, .09)) for a in (1, -1) for b in (1, -1)]; wf(k, MOS, (0, .98, 0), .5, .5, .32, .08, rows=2, tw=.4, band=lambda u, i, q: True, hipc=OAKB, under=False); k.ball(GOLD, (0, 1.31, 0), .04, 0)
def b0_walls_a(k):
    k.ao = .6; k.aos = .35; bx(k, tint(FIELD, .88), (.375, 0, 0), (.75, .13, .5)); bx(k, FIELD, (.375, .1, 0), (.75, .6, .42)); bx(k, OAKB, (.375, .68, 0), (.75, .07, .52)); [pl(k, mix(FIELD, k.pick([STONE2, STONE3, 0xb8a78c]), k.R(.1, .9)), (x, y, s * .21), (.21, .14, .035), 0 if s > 0 else PI) for s in (1, -1) for x, y in ((.3, .14), (.58, .18), (.42, .36), (.64, .5), (.2, .5))]
    [bx(k, mix(OAKW, WOOD, k.R()), (.0625 + i * .125, .75, s * .22), (.118, .2 if i % 3 else .1, .05)) for s in (1, -1) for i in range(6)]
def b0_gates(k):                                                        # Steintor: zwei Feldsteintürme mit Fachwerkstock, Gang darüber, Fallgitter aus Eiche
    gnd(k, 4.35, 1.4, 0x938a62); k.ao = .9
    for s in (1, -1):
        bx(k, tint(FIELD, .88), (s * 1.95, 0, 0), (.6, .13, .5)); bx(k, FIELD, (s * 1.95, .1, 0), (.6, .6, .42)); bx(k, OAKB, (s * 1.95, .68, 0), (.6, .07, .52)); [bx(k, mix(OAKW, WOOD, k.R()), (s * (1.7 + i * .125), .75, z * .22), (.118, .2 if i % 3 else .1, .05)) for z in (1, -1) for i in range(5)]; [pl(k, mix(FIELD, STONE2, k.R()), (s * 1.95 + u, y, .21), (.2, .14, .035)) for u, y in ((-.1, .15), (.15, .4))]
        x = s * 1.22; fs(k, (x, 0, 0), .9, .3, 1.32, n=8); fs(k, (x, .25, 0), .84, 1.55, 1.22, tint(FIELD, 1.04), 22); [k.beam(OAKB, (x + e * .3, 1.5, z * .6), (x + e * .3, 1.8, z * .7), .09, .09, 0) for e in (1, -1) for z in (1, -1)]; fw(k, (x, 1.78, 0), .96, .55, 1.4, 2, sk=0, diag=False); wf(k, MOS, (x, 2.33, 0), .96, 1.34, .85, .08, rows=4, tw=.32, band=lambda u, i, q: i in (0, 1)); mast(k, (x, 3.1, 0), .7, .62, .4); [hang(k, (x, 1.62, z * .68), .5, 1.0, 0 if z > 0 else PI) for z in (1, -1)]; [wn0(k, (x, 1.95, z * .7), 0 if z > 0 else PI, .22, .24, None) for z in (1, -1)]
    for z in (1, -1):
        bx(k, FIELD, (0, 1.2, z * .42), (1.62, .5, .34)); bx(k, OAKB, (0, 1.68, z * .42), (1.62, .09, .42)); [bx(k, mix(CREAM, OAKW, i % 2), (-.65 + i * .26, 1.77, z * .56), (.25, .3, .06)) for i in range(6)]; oak0(k, (0, 1.44, z * .6), .2, 0 if z > 0 else PI); [bx(k, STONE2, (x, 1.13 + .03 * (2 - abs(i - 2)), z * .6), (.24, .2, .06), (0, 0, (i - 2) * -.06)) for i, x in enumerate((-.62, -.31, 0, .31, .62))]
    bx(k, WOOD, (0, 1.72, 0), (1.5, .05, .5)); rf(k, SHI, (0, 2.12, 0), 1.45, 1.1, .35, .12, 0, 2, .3, band=mid_(.25), eo=0, barge=None); [bx(k, OAKB, (x, 1.7, z), (.08, .44, .08)) for x in (-.68, .68) for z in (.5, -.5)]
    with k.part('door', (0, 0, 0)): [(bx(k, mix(OAKW, OAKB, k.R()), (x, .07, 0), (.085, 1.12, .07)), k.cone(IRON, (x, .08, 0), .045, -.08, 4)) for x in [-.7 + i * .2 for i in range(8)]]; [bx(k, OAKB, (0, y, 0), (1.54, .08, .1)) for y in (.25, .62, 1.0)]; [bx(k, IRON, (x, y + .015, 0), (.05, .05, .13)) for x in (-.5, .1, .5) for y in (.25, .62, 1.0)]
# ====================================================================== 1 Sonnharen: Sandstein und Lehm, Flachdächer, Kuppeln, Bögen, Sonnensegel
G1, LEHM, LEHM2, KACH, PALMW = 0xd8bd84, 0xe6cd9c, 0xd9b982, 0x2f7fa6, 0x9a7448
MATTE = (0xc4a45c, 0xa88846, 0x9aa050, .15, .05, .3)
from halls import pavilion
def fru(k, c, p, w, h, d, t=.95, ry=0, m=None):
    """Quader mit schräg einlaufenden Wänden, ohne Boden"""
    a, b = w / 2, d / 2; V = [(-a, 0, -b), (a, 0, -b), (a, 0, b), (-a, 0, b)] + [(x * t, h, z * t) for x, z in ((-a, -b), (a, -b), (a, b), (-a, b))]
    with k.at(p, ry): k.add(V, [(4, 7, 6, 5), (3, 2, 6, 7), (1, 0, 4, 5), (2, 1, 5, 6), (0, 3, 7, 4)], c, m or mt(c))
def kf(k, p, L, ry=0, h=.12, c=KACH, c2=TEAL):
    """Kachelfries: blaue Platten im Wechsel, goldener Rand"""
    n = max(2, round(L / .26))
    with k.at(p, ry): pl(k, GOLD, (0, -.02, 0), (L, h + .04, .018)); [qd(k, c if i % 2 else c2, (-L / 2 + L * (i + .5) / n, 0, .026), (L / n * .9, h)) for i in range(n)]
def lw(k, p, w, h, d, c=LEHM, ry=0, zack=False, kach=False, balk=0, par=.15, deck=0xe2c690, sock=True, t=.975, fl=3):
    """Lehm- oder Sandsteinbau mit Flachdach hinter einer Brüstung; zack = Zackenkranz, kach = blauer Kachelfries, balk = vorstehende Deckenbalken"""
    with k.at(p, ry):
        fru(k, c, (0, 0, 0), w, h, d, t); sock and bx(k, OCH, (0, 0, 0), (w + .05, .13, d + .05)); W, D = w * t, d * t; sand(k, (0, h, 0), W - .12, D - .12, deck, .014); S4 = ((W, D, 0), (D, W, PI / 2), (D, W, -PI / 2))
        [bx(k, tint(c, 1.05), (0, h - .01, e * (D / 2 - .04)), (W + .05, par, .13)) for e in (1, -1)]; [bx(k, tint(c, 1.02), (e * (W / 2 - .04), h - .01, 0), (.13, par - .004, D + .03)) for e in (1, -1)]
        for L, q, s in S4 if zack else ():
            with k.at((0, h + par - .02, 0), s): m = max(2, round(L / .36)); [k.cone(tint(c, 1.06), (-L / 2 + L * (i + .5) / m, 0, q / 2 - .04), .12, .19, 4, ph=PI / 4) for i in range(m)]
        kach and [kf(k, (math.sin(s) * (q / 2 + .012), h - .24, math.cos(s) * (q / 2 + .012)), L, s) for L, q, s in S4]; [pl(k, PALMW, (-w / 2 + w * (i + .5) / balk, h - .2, d / 2 * t), (.07, .07, .13)) for i in range(balk)]
        for _ in range(fl): x, y = k.R(-.44, .44) * w, k.R(.2, .62) * h; [pl(k, mix(0xc48a5a, 0xa86a42, k.R()), (max(-w * .46, min(w * .46, x + a)), y + b, d / 2 * (1 - (1 - t) * y / h) - .005), (.13, .055, .022)) for a, b in ((0, 0), (.15, .01), (.07, .07))]
def bg(k, p, ry=0, w=.4, h=.68, c=0x2c5568, f=SUNW, m=None, t=.06, leaf=None):
    """Spitzbogen mit Rahmen; leaf = Farbe der Türflügel"""
    h0 = h * .58; O = lambda e: [(w / 2 + e, 0)] + [(math.cos(a) * (w / 2 + e), h0 + (h - h0 + e) * (1 - abs(math.cos(a)) ** 1.5)) for a in [i / 6 * PI for i in range(7)]] + [(-w / 2 - e, 0)]
    with k.at(p, ry):
        Q = O(.07); n = len(Q); k.add([(x, y, 0) for x, y in Q] + [(x, y, t) for x, y in Q], [tuple(range(n, 2 * n))] + [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], f, mt(f), jit=.03); k.add([(x, y, t + .01) for x, y in O(0)], [tuple(range(n))], c, m or 'v', jit=.02)
        if leaf: [qd(k, leaf, (e * w * .23, .0, t + .02), (w * .43, h0)) for e in (1, -1)]; [qd(k, GOLD, (e * w * .23, h0 * y, t + .028), (w * .43, .035)) for e in (1, -1) for y in (.25, .75)]
def kup(k, p, r, h=None, C=(GOLD, 0xe9c66a), n=10, rows=3, onion=False, tip=True, ph=0.):
    """Kuppel mit Farbfeldern (T = Spielerfarbe) und Goldspitze"""
    h = h or r; P = [(r * math.cos(i / rows * PI / 2) * (1 + (.16 * math.sin(i / rows * PI) if onion else 0)), h * math.sin(i / rows * PI / 2) ** (1.15 if onion else 1)) for i in range(rows)] + [(0, h * (1.14 if onion else 1.03))]
    with k.at(p):
        for i in range(n):
            a, b = ph + i / n * TAU, ph + (i + 1) / n * TAU; V = [(math.sin(g) * q, y, math.cos(g) * q) for q, y in P for g in (a, b)]; c = C[i % len(C)]; k.add(V, [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(rows - 1)] + [(2 * rows - 2, 2 * rows - 1, 2 * rows)], c, mt(c), jit=.03)
        tip and lat(k, [(r * .05, -.03), (r * .15, r * .12), (r * .04, r * .24), (0, r * .52)], GOLD, 5, (0, P[-1][1], 0), cap=False)
def trom(k, p, r, h, c=SUNW, n=10, fen=0, band=TEAL):
    """Runder Unterbau einer Kuppel, fen = Zahl leuchtender Fenster"""
    with k.at(p):
        lat(k, [(r, 0), (r, h * .68), (r * 1.05, h * .72), (r * 1.05, h * .9), (r * .98, h)], [c, band, band, c], n)
        for i in range(fen):
            with k.at((0, 0, 0), (i + .5) / n * TAU): qd(k, GLOW, (0, h * .14, r * math.cos(PI / n) + .012), (r * .22, h * .44), 'g')
def plm(k, p, s=1., lean=.14):
    """Dattelpalme"""
    with k.at(p, k.R(0, 6), s):
        k.tube(PALMW, [(0, 0, 0), (lean * .3, .6, .02), (lean, 1.2, .04)], [.095, .07, .055], 5); k.ball(0x7a5430, (lean, 1.2, .04), .09, 0)
        for i in range(8):
            a = i / 8 * TAU + k.R(-.1, .1); q = lambda t, y, o=0: (lean + math.cos(a) * t - math.sin(a) * o, 1.2 + y, .04 + math.sin(a) * t + math.cos(a) * o); V = [q(.03, .05), q(.34, .17, .095), q(.36, .22), q(.34, .17, -.095), q(.62, -.1 - .12 * (i % 2))]; F = [(0, 2, 1), (1, 2, 4), (0, 3, 2), (3, 4, 2)]; k.add(V, F + [tuple(reversed(f)) for f in F], mix(0x5f9440, 0x8bb84f, k.R()))
def tep(k, p, w, l, ry=0, c=T, r=GOLD):
    """Teppich"""
    with k.at(p, ry): qz(k, r, (0, .052, 0), (w, l)); qz(k, c, (0, .06, 0), (w - .1, l - .1)); qz(k, r, (0, .068, 0), (w * .34, l * .34)); qz(k, 0xb5432f, (0, .076, 0), (w * .2, l * .22))
def segel(k, x0, x1, z0, z1, y0, y1, n=6, c2=0xf0d9a0, sag=.14, base=0.):
    """Sonnensegel auf vier Stangen (hinten Höhe y0, vorn y1)"""
    P = [(x0, y0, z0), (x1, y0, z0), (x1, y1, z1), (x0, y1, z1)]; [k.rod(PALMW, (x, base, z), (x, y + .08, z), .035, 5) for x, y, z in P]; [k.ball(GOLD, (x, y + .1, z), .05, 0) for x, y, z in P[2:]]; tent(k, P, n, sag, c2)
def stall1(k, p, w=1.25, ry=0, art=0):
    """Basarstand: schräges Segel, niedriger Tisch mit Gewürzkegeln, Krügen oder Stoffballen"""
    with k.at(p, ry):
        segel(k, -w / 2, w / 2, -.42, .34, 1.18, .9, 6, sag=.08); bx(k, 0x8a5c34, (0, 0, .2), (w - .12, .3, .5)); qz(k, 0xb5432f, (0, .312, .2), (w - .1, .52)); n = 4
        for i in range(n):
            x = -w / 2 + .18 + i * (w - .36) / (n - 1)
            if art == 0: lat(k, [(.1, 0), (.12, .05)], WOOD2, 6, (x, .31, .32)); lat(k, [(.1, 0), (0, .15)], (0xd9822b, 0xb5302a, 0xe6b93a, 0x7a9a3a)[i], 6, (x, .35, .32), cap=False); lat(k, [(.08, 0), (0, .12)], (0xe6b93a, 0x8a4a2a, 0xd9822b, 0xb5302a)[i], 5, (x, .31, .08), cap=False)
            elif art == 1: jug(k, (x, .31, .2 + (i % 2) * .1), .95, (TERRA, TEAL, 0xd9a55a, KACH)[i])
            else: k.rod((0xb5432f, 0x3f78a8, GOLD, 0x8e5aa8)[i], (x, .37, .0), (x, .37, .46), .07, 6)
def sab(k, p, ry=0, rz=0, s=1.):
    """Krummsäbel, p = Griff unten"""
    with k.at(p, ry, s, 0, rz): V = [(0, .1), (.05, .1), (.07, .3), (.0, .52), (.01, .3)]; k.add([(x, y, z) for z in (.012, -.012) for x, y in V], [(0, 1, 2, 4), (4, 2, 3), (6, 5, 9, 7), (7, 9, 8)], STEEL); bx(k, GOLD, (.025, .08, 0), (.15, .03, .05)); bx(k, DARK, (.025, 0, 0), (.035, .09, .035))
def ofen(k, p, ry=0, r=.45, H=.6, schlot=True):
    """Lehmofen in Kuppelform mit glühender Öffnung"""
    with k.at(p, ry): lat(k, [(r * 1.08, 0), (r, H * .35), (r * .72, H * .78), (r * .3, H)], LEHM2, 9); bg(k, (0, .04, r * .84), 0, r * .75, H * .55, EMBER, 0xb98a56, 'g', .1); schlot and (lat(k, [(r * .3, 0), (r * .24, .34)], LEHM2, 7, (0, H - .06, -r * .2), cap=0x2a211c), k.mark('smoke', (0, H + .4, -r * .2))); k.mark('fire', (0, .12, r * .9))
def becken(k, p, r=.45, ry=0, w=None, c=SUNW):
    """Wasserbecken mit Kachelrand, rund oder rechteckig (w = Breite, r = halbe Tiefe)"""
    with k.at(p, ry):
        if w: bx(k, c, (0, 0, 0), (w, .16, r * 2)); qz(k, KACH, (0, .168, 0), (w - .1, r * 2 - .1)); qz(k, 0x58b8d0, (0, .178, 0), (w - .22, r * 2 - .22))
        else: lat(k, [(r, 0), (r, .17), (r * .84, .17), (r * .8, .1)], [c, KACH, c], 10, cap=0x58b8d0); lat(k, [(.05, .1), (.04, .3), (.15, .36)], c, 7, cap=0x7fd0e0)
def krug(k, *P): [jug(k, (x, 0, z), 1.28, (TERRA, KACH, 0xd9a55a, TEAL)[i % 4]) for i, (x, z) in enumerate(P)]
# ---------- Wohnhäuser
def h1_0(k):                                                            # Lehmhaus mit Dachterrasse unter dem Segel
    gnd(k, 2.85, 2.85, G1, stc=0xc9b48a); lw(k, (-.15, 0, -.4), 1.75, .95, 1.45, balk=6); bg(k, (-.35, .02, .31), 0, .42, .68, 0x3a281c, leaf=TEAL); bg(k, (.35, .36, .31), 0, .22, .34); segel(k, -.9, .5, -1.0, .0, 1.65, 1.5, 6, base=.95); tep(k, (-.2, .93, .05), .7, .42, 0, 0xb5432f); jug(k, (.5, .96, .05), 1.0, KACH)
    [bx(k, LEHM2, (.98, 0, .18 - i * .22), (.42, .16 * (i + 1), .22)) for i in range(5)]; ofen(k, (.85, 0, .95), -.3, .3, .42); krug(k, (-1.15, .5), (-1.2, .78)); plm(k, (-.85, 0, 1.0), .82); tep(k, (.0, 0, .85), .8, .5, .15); [bx(k, LEHM2, (.05, .0, 1.32), (.9, .16, .14))]; basket(k, (.35, 0, .62), 1.0, 0xc0303a)
def h1_1(k):                                                            # Händlerhaus: zwei Würfel, Holzerker, Kuppel
    gnd(k, 2.9, 2.9, G1, stc=0xc9b48a); lw(k, (.0, 0, -.45), 2.35, .95, 1.5); lw(k, (-.5, .95, -.55), 1.25, .85, 1.2, SUNW, kach=True, sock=False); trom(k, (-.5, 1.82, -.55), .42, .2, n=8); kup(k, (-.5, 2.0, -.55), .42, .46, (TEAL, 0x57b0aa), 8, 3, onion=True); segel(k, .18, 1.08, -1.05, .15, 1.75, 1.5, 4, base=.95)
    bg(k, (0, .02, .28), 0, .46, .72, 0x3a281c, leaf=0x2f6f86); bg(k, (.72, .34, .28), 0, .24, .36, GLOW, m='g'); bx(k, PALMW, (-.5, 1.15, .13), (.55, .5, .26)); [qd(k, GLOW, (-.5 + i * .14, 1.22, .266), (.07, .34), 'g') for i in (-1, 0, 1)]; bx(k, 0x7a5430, (-.5, 1.63, .13), (.62, .06, .34)); awn(k, (-.78, .82, .28), .62, .45, .18, 4, T, 0xf0d9a0)
    plm(k, (.98, 0, .88), .88); krug(k, (-1.1, .85), (-.85, 1.0), (-1.15, 1.15)); crt(k, (.45, 0, .75), .3, .3, 0xe6a52e); tep(k, (0, 0, 1.0), .5, .85); tep(k, (.62, .93, .02), .42, .3, 0, 0xb5432f); jug(k, (.3, .96, -.9), 1.1, TEAL); [k.rod(c, (-1.0 + i * .13, .99, .12), (-1.0 + i * .13, .99, -.0), .05, 5) for i, c in enumerate((0xb5432f, GOLD))]
def h1_2(k):                                                            # Stadtpalais: Goldkuppel, Ecktürmchen, Wasserbecken
    gnd(k, 2.95, 2.95, G1, stc=0xc9b48a); lw(k, (0, 0, -.45), 2.45, 1.1, 1.6, SUNW, zack=True, kach=True); trom(k, (0, 1.11, -.55), .62, .42, n=10, fen=3); kup(k, (0, 1.52, -.55), .62, .66, (T, GOLD), 10, 3); [(lat(k, [(.24, 0), (.21, 1.45), (.28, 1.5), (.28, 1.62)], [SUNW, TEAL, GOLD], 8, (e * 1.12, 0, .28)), kup(k, (e * 1.12, 1.62, .28), .25, .34, (TEAL, 0x57b0aa), 8, 3, onion=True)) for e in (1, -1)]
    bg(k, (0, .02, .33), 0, .52, .82, 0x3a281c, GOLD, leaf=0x2f6f86); [bg(k, (e * .62, .34, .33), 0, .24, .42, GLOW, m='g') for e in (1, -1)]; awn(k, (0, 1.0, .36), 1.3, .5, .2, 6, T, 0xf0d9a0); [k.rod(GOLD, (e * .62, 0, .84), (e * .62, .8, .84), .03, 4) for e in (1, -1)]; becken(k, (0, 0, 1.18), .2, 0, .95); plm(k, (-1.0, 0, 1.0), .85); plm(k, (1.02, 0, 1.02), .8); krug(k, (-.62, 1.2), (.64, 1.2)); tep(k, (-.95, 1.09, -.5), .4, .6, 0, 0xb5432f)
# ---------- kleine Bauten
def zelt1(k, p, r, h, n=8, c2=0xf0d9a0):
    """Spitzes Zeltdach aus Tuchbahnen mit Volant"""
    with k.at(p):
        for i in range(n): a, b = (i - .5) / n * TAU, (i + .5) / n * TAU; A, B = (math.sin(a) * r, 0, math.cos(a) * r), (math.sin(b) * r, 0, math.cos(b) * r); own = i % 2 == 0; k.add([A, B, (0, h, 0), (A[0], -.12, A[2]), (B[0], -.12, B[2])], [(0, 1, 2), (3, 4, 1, 0), (1, 0, 2), (4, 3, 0, 1)], T if own else c2, 't' if own else 'v', jit=.02)
        lat(k, [(.05, 0), (.08, .1), (0, .3)], GOLD, 5, (0, h - .04, 0))
def b1_tower_0(k):                                                      # Lehmturm mit Balkenkranz und Zeltdach
    gnd(k, 2.8, 2.8, G1, stc=0xc9b48a); z = -.2; fru(k, LEHM, (0, 0, z), 1.35, 1.75, 1.35, .78); bx(k, OCH, (0, 0, z), (1.42, .14, 1.42)); [pl(k, PALMW, (x, y, z + .675 - y * .085), (.07, .07, .14)) for y in (.75, 1.2) for x in (-.36, 0, .36)]; [pl(k, PALMW, (e * (.675 - y * .085), y, z + x), (.07, .07, .14), e * PI / 2) for e in (1, -1) for y in (.75, 1.2) for x in (-.3, .3)]
    bx(k, PALMW, (0, 1.72, z), (1.5, .1, 1.5)); qz(k, 0xc9a66a, (0, 1.83, z), (1.45, 1.45)); [bx(k, LEHM, (0, 1.8, z + e * .68), (1.46, .34, .12)) for e in (1, -1)]; [bx(k, LEHM, (e * .68, 1.8, z), (.12, .34, 1.26)) for e in (1, -1)]; [hang(k, (x, 2.06, zz), .7, .72, r) for x, zz, r in ((0, z + .77, 0), (.77, z, PI / 2), (-.77, z, -PI / 2))]
    [k.rod(PALMW, (a * .62, 1.8, z + b * .62), (a * .62, 2.55, z + b * .62), .04, 5) for a in (1, -1) for b in (1, -1)]; zelt1(k, (0, 2.5, z), .98, .62); bg(k, (0, .02, z + .665), 0, .4, .66, 0x3a281c, leaf=TEAL); krug(k, (.95, .75), (1.1, .48)); plm(k, (-.95, 0, .85), .78); mau(k, (-.6, 1.3), (.2, 1.35), .28, .18, LEHM2); stand_(k, (.75, 0, 1.15), -.2, .6, 'spear', 3, PALMW)
def b1_tower_1(k):                                                      # Wachminarett mit Umgang und Kuppel
    gnd(k, 2.85, 2.85, G1, stc=0xc9b48a); z = -.2; lw(k, (0, 0, z), 1.6, .95, 1.6, SUNW, kach=True); lat(k, [(.6, 0), (.52, 1.35), (.56, 1.4), (.56, 1.5), (.5, 1.52), (.5, 1.7), (.82, 1.95), (.86, 1.95), (.86, 2.22), (.76, 2.22), (.76, 2.0)], [LEHM, GOLD, KACH, GOLD, SUNW, LEHM2, SUNW, T, SUNW, LEHM2], 10, (0, .95, z), cap=0xc9a66a); [bg(k, (math.sin(a) * .54, 1.95, z + math.cos(a) * .54), a, .18, .34) for a in (0, 1.26, -1.26)]
    lat(k, [(.44, 0), (.44, .55), (.52, .58), (.52, .66)], [SUNW, TEAL, GOLD], 10, (0, 2.95, z)); [bg(k, (math.sin(a) * .42, 2.97, z + math.cos(a) * .42), a, .2, .42, GLOW, GOLD, 'g', .03) for a in [i / 5 * TAU for i in range(5)]]; kup(k, (0, 3.6, z), .5, .6, (T, TEAL), 10, 3, onion=True); hang(k, (0, 2.82, z + .9), .5, .95); bg(k, (0, .02, z + .78), 0, .46, .7, 0x3a281c, GOLD, leaf=0x2f6f86); [hang(k, (e * .55, .82, z + .84), .3, .55) for e in (1, -1)]
    plm(k, (.98, 0, .95), .85); krug(k, (-1.0, .9), (-1.15, .65)); tep(k, (0, 0, 1.0), .5, .7); [mau(k, (e * .5, 1.32), (e * 1.25, 1.2), .26, .18, LEHM2) for e in (1, -1)]
def b1_arms_0(k):                                                       # Klingenschmiede: Kuppelofen, Segel, Säbelwand
    gnd(k, 2.9, 2.9, 0xcfae78, stc=0xc9b48a); lw(k, (-.35, 0, -.95), 2.0, 1.15, .75, kach=True); ofen(k, (.85, 0, -.35), -.25, .52, .85); segel(k, -1.25, .3, -.62, .4, 1.28, 1.05, 6); amb(k, (-.1, 0, .45), .3); bar(k, (.35, 0, .45), .9, PALMW, 0x4f9fbf); [sab(k, (x, .5, -.54), 0, .5 * (-1) ** i) for i, x in enumerate((-.95, -.7, -.45))]; schild(k, (.1, .72, -.53), .19, 0)
    stand_(k, (-.95, 0, .95), .2, .8, 'sword', 4, PALMW); table(k, (.35, 0, 1.12), .8, .36, .34); [lat(k, [(.05, 0), (.1, .07)], c, 7, (x, .35, 1.12), cap=0x3a2418) for x, c in ((.1, BRONZE), (.35, GOLD), (.6, COPPER))]; schild(k, (.98, .12, 1.1), .2, -.3, KACH, GOLD, -.45); [k.rock(0x2a2624, (1.2 + k.R(-.1, .1), 0, .45 + k.R(-.1, .2)), k.R(.08, .13), 7) for _ in range(3)]; mast(k, (1.2, 0, .9), 1.6, .62, .42)
def ringe(k, r, R, w=.02):
    """Schmale Reifen um den Ursprung: R = [(rx, rz, farbe), …]"""
    for rx, rz, c in R:
        with k.at((0, 0, 0), 0, 1, rx, rz): [k.add([(math.sin(g) * r, math.cos(g) * r, z) for g, z in ((a, -w), (b, -w), (b, w), (a, w))], [(0, 1, 2, 3), (3, 2, 1, 0)], c, jit=.02) for a, b in [(i / 10 * TAU, (i + 1) / 10 * TAU) for i in range(10)]]
def b1_know_0(k):                                                       # Sternwarte: offene Kuppel mit Fernrohr, Himmelsglobus
    gnd(k, 2.9, 2.9, G1, stc=0xc9b48a); lw(k, (-.1, 0, -.45), 2.0, .95, 1.6, SUNW, zack=True, kach=True); trom(k, (-.1, .96, -.5), .72, .34, n=12); kup(k, (-.1, 1.29, -.5), .74, .74, (0x1f3f52, KACH, TEAL, T, KACH, TEAL, KACH, T, TEAL, KACH, T, KACH), 12, 3, ph=-.02); k.rod(GOLD, (-.02, 1.42, -.3), (.34, 2.2, .22), .11, 8, .85); k.rod(BRONZE, (.31, 2.12, .17), (.38, 2.28, .27), .13, 8)
    bg(k, (-.1, .02, .33), 0, .46, .74, 0x3a281c, GOLD, leaf=0x2f6f86); [bg(k, (-.1 + e * .62, .32, .33), 0, .22, .4, GLOW, m='g') for e in (1, -1)]; lat(k, [(.2, 0), (.16, .1), (.05, .14), (.05, .4)], [SUNW, SUNW, GOLD], 7, (.88, 0, .85)); k.ball(KACH, (.88, .7, .85), .11, 0)
    with k.at((.88, .7, .85)): ringe(k, .3, ((0, 0, GOLD), (PI / 2, .4, GOLD), (.9, -.5, BRONZE)))
    tep(k, (-.55, 0, 1.0), .95, .6, .1); book(k, (-.65, .09, 1.0), .75, .2, 0); [bx(k, c, (-.3 + (i % 2) * .05, .07 + i * .05, .9), (.2, .05, .15), (0, i, 0)) for i, c in enumerate((0x8f3f2c, KACH, GOLD))]; plm(k, (-1.0, 0, .62), .8); mast(k, (1.2, 0, .25), 1.6, .72, .46); krug(k, (.35, .62))
# ---------- Kaserne
def pup1(k, p, ry=0):
    """Übungspuppe mit Rundschild und Helm"""
    with k.at(p, ry): k.rod(PALMW, (0, 0, 0), (0, .5, 0), .035, 5); lat(k, [(.13, .24), (.12, .56), (.05, .62)], [T, T], 7, m='t'); lat(k, [(.1, .62), (.09, .74), (0, .86)], [0xd9c49a, BRONZE], 6); k.rod(PALMW, (-.26, .5, 0), (.26, .5, 0), .03, 4); rng(k, KACH, (-.24, .44, .05), .13, .03, 8)
def b1_barracks_0(k):                                                   # Reiterlager: Lehmhof mit Eckturm und zwei Prunkzelten
    gnd(k, 4.35, 4.35, G1, stc=0xc9b48a); lw(k, (.35, 0, -1.55), 2.6, .95, 1.1, balk=7); lw(k, (-1.5, 0, -1.4), 1.15, 1.6, 1.35, zack=True, t=.93); bg(k, (-1.5, .85, -.75), 0, .24, .4); hang(k, (-1.5, 1.4, -.66), .5, .55); [bg(k, (x, .02, -1.0), 0, .4, .66, 0x3a281c, leaf=TEAL) for x in (.0, .95)]; segel(k, -.35, 1.35, -1.95, -1.15, 1.7, 1.5, 6, base=.95)
    pavilion(k, (-1.35, 0, .3), .68, .62, .75, 8, ry=.35); pavilion(k, (1.5, 0, -.1), .62, .58, .7, 8, ry=-.5); sand(k, (.15, 0, 1.2), 2.3, 1.35, 0xe6c98e); [bx(k, LEHM2, (.15, 0, z), (2.5, .12, .12)) for z in (.5, 1.9)]; [bx(k, LEHM2, (x, 0, 1.2), (.12, .12, 1.4)) for x in (-1.05, 1.35)]; [pup1(k, (x, .05, z), r) for x, z, r in ((-.55, 1.1, .3), (.2, 1.45, 0), (.9, 1.0, -.4))]
    stand_(k, (-1.75, 0, 1.45), PI / 2 - .2, .85, 'spear', 4, PALMW); stand_(k, (.35, 0, -.35), 0, .9, 'sword', 4, PALMW); [mast(k, (x, 0, z), 1.95, .78, .5) for x, z in ((-.65, -.35), (1.95, .9))]; plm(k, (1.72, 0, 1.55), .9); krug(k, (-.95, -.6), (1.85, -.8)); tep(k, (-1.35, 0, 1.1), .5, .4, .35); k.mark('spots', (.2, .05, 1.2), PI)
def b1_barracks_1(k):                                                   # Festungskaserne: Torbau mit Goldkuppel, runde Ecktürme, Übungshof
    gnd(k, 4.45, 4.45, G1, stc=0xc9b48a); lw(k, (0, 0, -1.35), 3.4, 1.25, 1.5, SUNW, zack=True, kach=True); [(lat(k, [(.58, 0), (.5, 1.75), (.56, 1.8), (.56, 1.92), (.6, 1.95), (.6, 2.15), (.5, 2.15), (.5, 2.0)], [LEHM, KACH, GOLD, SUNW, SUNW, SUNW, LEHM2], 10, (e * 1.65, 0, -.85), cap=LEHM2), kup(k, (e * 1.65, 1.98, -.85), .46, .5, (T, TEAL), 10, 3, onion=True), hang(k, (e * 1.65, 1.7, -.26), .46, .95), bg(k, (e * 1.65, .28, -.27), 0, .18, .3)) for e in (1, -1)]
    lw(k, (0, 0, -.65), 1.35, 1.7, .9, LEHM, kach=True, zack=True, fl=0); bg(k, (0, .02, -.19), 0, .62, 1.05, 0x3a281c, GOLD, leaf=0x2f6f86); kup(k, (0, 1.72, -.75), .4, .44, (GOLD, 0xe9c66a), 8, 3); [hang(k, (e * .5, 1.35, -.16), .22, .8) for e in (1, -1)]; [bg(k, (x, .5, -.58), 0, .22, .42, GLOW, m='g') for x in (-.95, .95)]; tep(k, (-.95, 1.24, -1.5), .5, .7, 0, 0xb5432f); krug_(k, (.9, 1.26, -1.75), (1.1, 1.26, -1.55))
    sand(k, (0, 0, 1.15), 2.5, 1.4, 0xe6c98e); [bx(k, tint(LEHM, .98), (0, 0, z), (2.7, .13, .13)) for z in (.42, 1.88)]; [bx(k, SUNW, (x, 0, 1.15), (.13, .13, 1.5)) for x in (-1.3, 1.3)]; [pup1(k, (x, .05, z), r) for x, z, r in ((-.75, 1.0, .3), (.1, 1.35, 0), (.8, .95, -.4))]; stand_(k, (1.8, 0, 1.1), -PI / 2, .95, 'sword', 5, PALMW); stand_(k, (-1.8, 0, .95), PI / 2, .95, 'spear', 5, PALMW); [mast(k, (e * 1.75, 0, .15), 1.7, .74, .48) for e in (1, -1)]; plm(k, (-1.75, 0, 1.75), .85); krug(k, (1.75, 1.9), (2.0, 1.8)); k.mark('spots', (0, .05, 1.2), PI)
def krug_(k, *P): [jug(k, p, 1.1, (KACH, TERRA, 0xd9a55a)[i % 3]) for i, p in enumerate(P)]
# ---------- Schießplatz
def ziel1(k, p, ry=0, s=1.):
    """Bemaltes Tuch im Holzrahmen als Zielscheibe"""
    with k.at(p, ry, s):
        [k.beam(PALMW, (e * .38, 0, 0), (e * .36, .95, -.12), .07, .07, 0) for e in (1, -1)]; k.beam(PALMW, (0, 0, -.42), (0, .8, -.1), .05, .05, 0)
        with k.at((0, .08, .0), 0, 1, -.126): bx(k, PALMW, (0, .78, 0), (.86, .07, .07)); bx(k, PALMW, (0, .04, 0), (.8, .06, .06)); bx(k, 0xf4e4ba, (0, .1, 0), (.68, .68, .03)); [k.rod(ROPE, (e * .33, y, 0), (e * .38, y, 0), .012, 3) for e in (1, -1) for y in (.2, .7)]; k.st.append(k.st[-1] @ Matrix_((0, .44, 0))); rings(k, .34, .022); disc(k, GOLD, (0, 0, .07), .04, 5); arrows(k, ((.06, .05), (-.1, .02))); k.st.pop()
from mathutils import Matrix
Matrix_ = Matrix.Translation
def koecher(k, p, s=1.): 
    with k.at(p, 0, s): lat(k, [(.11, 0), (.13, .34)], 0xb5432f, 6, cap=0x3a2418); [(k.rod(PALMW, (a, .2, b), (a * 1.8, .56, b * 1.8), .013, 3), k.cone(0xf6f1e4, (a * 1.6, .5, b * 1.6), .045, .12, 3)) for a, b in ((.05, .02), (-.05, .03), (0, -.05))]
def b1_range_0(k):                                                      # Bogenplatz der Wüste: Lehmwand, Tuchscheiben, Schattensegel
    gnd(k, 4.35, 4.35, 0xdcc48e, stc=0xc9b48a); lw(k, (-1.4, 0, -1.2), 1.3, 1.05, 1.6, balk=4); bg(k, (-1.4, .02, -.42), 0, .44, .7, 0x3a281c, leaf=TEAL); [bx(k, mix(LEHM, LEHM2, k.R()), (-.35 + i * .62, 0, -1.9), (.62, .75 + (i % 2) * .16, .2)) for i in range(4)]; [ziel1(k, (x, 0, z), 0, 1.08) for x, z in ((-.15, -1.35), (.8, -1.2), (1.72, -1.35))]
    segel(k, -.3, 2.0, .55, 1.55, 1.3, 1.15, 8); tep(k, (.3, 0, 1.8), .7, .45, 0, 0xb5432f); tep(k, (1.3, 0, 1.8), .7, .45, 0, 0xb5432f); [koecher(k, (x, 0, 1.78)) for x in (-.2, .8, 1.8)]; stand_(k, (-1.4, 0, .6), .15, 1.0, 'bow', 4, PALMW); [bx(k, 0xf4e4ba, (.35 + i * .95, .03, -.1), (.07, .025, 1.2)) for i in range(2)]; [mast(k, (x, 0, z), 1.85, .78, .5) for x, z in ((-2.0, .2), (2.05, -.3))]; plm(k, (-1.65, 0, 1.6), 1.0); krug(k, (-.9, 1.75), (-1.1, 2.0)); tep(k, (-1.4, 1.03, -1.2), .7, .9); k.mark('spots', (.8, 0, .4), PI)
def b1_range_1(k):                                                      # Schützenhof: Arkadenhaus mit Dachterrasse, Kachelwand, vier Scheiben
    gnd(k, 4.45, 4.45, 0xdcc48e, stc=0xc9b48a); lw(k, (-1.2, 0, -1.15), 1.8, 1.15, 1.9, SUNW, zack=True, kach=True); [bg(k, (-1.2 + i * .56, .02, -.21), 0, .4, .74, 0x3a281c, GOLD) for i in (-1, 0, 1)]; segel(k, -1.95, -.45, -1.95, -1.0, 1.95, 1.75, 6, base=1.15); tep(k, (-1.2, 1.13, -.65), .9, .5, 0, 0xb5432f); trom(k, (.0, 0, -1.8), .38, 1.5, LEHM, 8); kup(k, (0, 1.5, -1.8), .38, .44, (TEAL, 0x57b0aa), 8, 3, onion=True)
    bx(k, LEHM, (1.2, 0, -1.95), (1.9, 1.15, .22)); kf(k, (1.2, .9, -1.83), 1.88, h=.16); [k.cone(LEHM, (.4 + i * .4, 1.14, -1.95), .13, .2, 4, ph=PI / 4) for i in range(5)]; [ziel1(k, (x, 0, z), 0, 1.08) for x, z in ((.55, -1.2), (1.6, -1.2))]; ziel1(k, (1.08, 0, -.75), 0, 1.08); ziel1(k, (1.72, 0, .35), -.2, 1.0)
    [bx(k, 0xf4e4ba, (-.1 + i * .9, .03, .35), (.07, .025, 1.1)) for i in range(2)]; bx(k, SUNW, (.2, 0, 1.3), (2.1, .3, .14)); bx(k, GOLD, (.2, .29, 1.3), (2.14, .04, .18)); [koecher(k, (x, 0, 1.65)) for x in (-.5, .5, 1.2)]; stand_(k, (-1.55, 0, .75), .15, 1.0, 'bow', 5, PALMW); [mast(k, (x, 0, z), 1.95, .78, .5) for x, z in ((-2.05, .25), (2.05, -.35))]; plm(k, (-1.6, 0, 1.6), .95); plm(k, (1.7, 0, 1.7), .75); krug(k, (-.95, 1.9), (-1.0, 1.6)); k.mark('spots', (.3, 0, .9), PI)
# ---------- Reiterhof
def b1_stable_0(k):                                                     # Karawanenhof: Mattendach, Pferde, Kamel, Tränke
    gnd(k, 4.4, 4.4, G1, stc=0xc9b48a); bx(k, LEHM, (0, 0, -1.95), (3.9, 1.05, .2)); [bx(k, LEHM, (x, 0, -1.4), (.16, .95, 1.0)) for x in (-1.9, -.63, .63, 1.9)]; [k.rod(PALMW, (x, 0, -.72), (x, 1.12, -.72), .06, 6) for x in (-1.9, -.63, .63, 1.9)]; k.rod(PALMW, (-2.05, 1.12, -.72), (2.05, 1.12, -.72), .05, 5); pf(k, MATTE, (0, 1.16, -1.35), 3.85, 1.15, .3, .12, 0, 3, .3, band=lambda u, i: abs(abs(u - .5) - .33) < .07 or abs(u - .5) < .07, barge=PALMW)
    [bx(k, STRAW, (x, 0, -1.3), (1.0, .07, .8)) for x in (-1.26, 0, 1.26)]; [roskopf(k, (x, .62, -.72), c, 1.1) for x, c in ((-1.4, 0xc98a4a), (1.15, 0x4a3426))]; [bx(k, PALMW, (x, .3, -.68), (1.1, .08, .06)) for x in (-1.26, 0, 1.26)]
    nag(k, (-.6, 0, .55), .9, 0xc98a4a); nag(k, (.3, 0, 1.3), -2.0, 0xe4d4b4); nag(k, (1.2, 0, .35), 2.5, 0xc49a62, 1.12, kind='camel', mane=0x8a6a42); mau(k, (-2.0, 1.0), (-2.0, 2.0), .34, .18, LEHM2); mau(k, (-2.0, 2.0), (-.4, 2.05), .34, .18, LEHM2); mau(k, (.9, 2.05), (2.05, 2.0), .34, .18, LEHM2); becken(k, (-1.55, 0, .3), .24, PI / 2, 1.0); [sck(k, p, 1.2, 0xe0b060) for p in ((1.75, 0, 1.5), (1.5, 0, 1.65))]; plm(k, (-1.5, 0, 1.6), .95); [mast(k, (e * 2.05, 0, -.3), 1.95, .78, .5) for e in (1, -1)]; k.mark('spots', (.2, 0, .9), PI)
def b1_stable_1(k):                                                     # Marstall: Hufeisenarkaden, Kuppel der Sattelkammer, Kachelbrunnen
    gnd(k, 4.45, 4.45, G1, stc=0xc9b48a); lw(k, (.35, 0, -1.5), 3.3, 1.2, 1.15, SUNW, zack=True, kach=True); X = [-.95, -.15, .65, 1.45]; [(bg(k, (x, .02, -.93), 0, .56, .86, 0x2b1f16, GOLD), c and roskopf(k, (x, .58, -.82), c, 1.15), pl(k, 0x8a5c34, (x, .02, -.86), (.56, .36, .05))) for x, c in zip(X, (0xc98a4a, 0x4a3426, None, 0xe4d4b4))]; awn(k, (.25, 1.0, -.88), 2.9, .5, .16, 10, T, 0xf0d9a0)
    lw(k, (-1.5, 0, -.85), 1.2, 1.35, 1.9, LEHM, zack=True); trom(k, (-1.5, 1.36, -.95), .46, .25, n=10); kup(k, (-1.5, 1.6, -.95), .47, .5, (T, GOLD), 10, 3); bg(k, (-1.5, .02, .09), 0, .5, .82, 0x3a281c, GOLD, leaf=0x2f6f86); [(k.rod(0x7a4a2a, (-1.5 + e * .42, .95, .16), (-1.5 + e * .42, .95, .28), .03, 4), k.ball(0x8f3f2c, (-1.5 + e * .42, .95, .27), (.12, .07, .1), 0)) for e in (1, -1)]
    nag(k, (-.3, 0, .5), .9, 0xc98a4a); nag(k, (.45, 0, 1.45), -1.9, 0x3f2c22); nag(k, (1.35, 0, .6), 2.6, 0xe4d4b4); becken(k, (1.6, 0, 1.55), .36); P = [(-2.0, .9), (-2.0, 2.05), (-.7, 2.1)]; [(bx(k, SUNW, (a[0], 0, a[1]), (.18, .48, .18)), rail(k, a, b, PALMW, .38)) for a, b in zip(P, P[1:])]; bx(k, SUNW, (-.7, 0, 2.1), (.18, .48, .18)); [sck(k, p, 1.2, 0xe0b060) for p in ((-1.7, 0, 1.6), (-1.4, 0, 1.75))]; [mast(k, (x, 0, z), 1.95, .78, .5) for x, z in ((2.05, -.3), (-2.05, .55))]; tep(k, (-1.5, 0, .5), .5, .55); k.mark('spots', (.3, 0, .95), PI)
# ---------- Markt
def b1_market_0(k):                                                     # Basar unter bunten Segeln, Lastkamel
    gnd(k, 4.35, 4.35, 0xdcc48e, stc=0xc9b48a); lw(k, (0, 0, -1.65), 2.2, .9, .9, balk=6); bg(k, (0, .02, -1.2), 0, .46, .7, 0x3a281c, leaf=TEAL); kup(k, (-.6, .95, -1.65), .32, .34, (TEAL, 0x57b0aa), 8, 3); tep(k, (.5, .88, -1.65), .7, .5, 0, 0xb5432f)
    stall1(k, (-1.4, 0, -.5), 1.3, .3, 0); stall1(k, (1.4, 0, -.5), 1.3, -.3, 1); stall1(k, (-1.1, 0, 1.3), 1.35, .1, 2); tep(k, (.65, 0, 1.55), 1.0, .6, -.1); [lat(k, [(.1, 0), (.13, .07)], c, 7, (.4 + i * .26, .05, 1.5 + (i % 2) * .1), cap=0x3a2418) for i, c in enumerate((GOLD, BRONZE, COPPER))]; nag(k, (.75, 0, .45), .9, 0xc49a62, 1.15, kind='camel', mane=0x8a6a42);
    krug(k, (1.75, .75), (1.95, 1.0), (1.6, 1.05)); [(lat(k, [(.12, 0), (.16, .16)], STRAW2, 7, (x, 0, z)), lat(k, [(.14, .14), (0, .28)], c, 7, (x, 0, z), cap=False)) for x, z, c in ((1.6, 1.75, 0xd9822b), (1.95, 1.6, 0xb5302a))]; plm(k, (-1.75, 0, .35), .8, .1); [mast(k, (e * 1.5, 0, -1.2), 1.8, .74, .48) for e in (1, -1)]; k.mark('spots', (0, 0, .5), PI)
def b1_market_1(k):                                                     # Kuppelbasar: drei Kuppeln über Arkaden, Brunnen
    gnd(k, 4.45, 4.45, 0xe0cb98, stc=0xc9b48a); z = -1.4; lw(k, (0, 0, z), 3.9, 1.15, 1.45, SUNW, zack=True, kach=True, fl=2); [(trom(k, (x, 1.16, z - .02), r, .26, n=n, fen=2), kup(k, (x, 1.41, z - .02), r, h, C, n, 3, onion=o)) for x, r, h, C, n, o in ((0, .62, .72, (T, GOLD), 12, True), (-1.3, .42, .44, (TEAL, 0x57b0aa), 10, False), (1.3, .42, .44, (TEAL, 0x57b0aa), 10, False))]; [bg(k, (-1.5 + i * .75, .02, z + .73), 0, .5, .8, (0x4a3020, 0x5a3a24)[i % 2], GOLD) for i in range(5)]; [bx(k, c, (-1.5 + i * .75, .02, z + .82), (.34, .26, .1)) for i, c in ((0, 0xb5432f), (1, KACH), (3, 0xd9a55a), (4, 0x8e5aa8))]; [awn(k, (e * 1.12, 1.0, z + .76), 1.2, .5, .18, 6, T, 0xf0d9a0) for e in (1, -1)]
    stall1(k, (-1.45, 0, .55), 1.3, .25, 0); stall1(k, (1.45, 0, .55), 1.3, -.25, 1); stall1(k, (-.95, 0, 1.75), 1.2, .0, 2); becken(k, (.1, 0, .45), .42); tep(k, (.75, 0, 1.75), .8, .5, .1); [jug(k, (.5 + i * .24, .05, 1.72 + (i % 2) * .1), 1.1, c) for i, c in enumerate((GOLD, COPPER, TEAL))]; plm(k, (1.65, 0, 1.6), .85); [mast(k, (e * 2.0, 0, -.5), 1.95, .74, .48) for e in (1, -1)]; crt(k, (-1.95, 0, 1.6), .3, .2, 0xe6a52e); k.mark('spots', (.6, 0, 1.1), PI)
# ---------- Heilerhaus
def b1_temple_0(k):                                                     # Quellpavillon: Kuppel auf Säulen über heilendem Wasser
    gnd(k, 4.3, 4.3, 0xd6c48a, stc=0xc9b48a); c = (.45, 0, -.35); lat(k, [(1.4, 0), (1.38, .1), (1.2, .1), (1.18, .2)], SUNW, 12, c); lat(k, [(.8, .2), (.8, .34), (.68, .34), (.66, .26)], [SUNW, KACH, SUNW], 12, c, cap=0x7fe0cc); [lat(k, [(.12, .2), (.08, .28), (.07, 1.25), (.13, 1.36)], SUNW, 7, (c[0] + math.sin(a) * 1.02, 0, c[2] + math.cos(a) * 1.02)) for a in [(i + .5) / 6 * TAU for i in range(6)]]; lat(k, [(1.22, 1.34), (1.22, 1.5), (1.1, 1.54)], [KACH, GOLD], 12, c, cap=SUNW); kup(k, (c[0], 1.53, c[2]), 1.0, .95, (T, TEAL, TEAL), 12, 4, onion=True); lat(k, [(.05, .26), (.04, .5), (.14, .56)], GOLD, 7, c, cap=0x9af0cc)
    lw(k, (-1.5, 0, -1.2), 1.15, .9, 1.5, balk=3); bg(k, (-1.5, .02, -.47), 0, .42, .68, 0x3a281c, leaf=TEAL); heil(k, (-1.5, 1.0, -.43), .17); segel(k, -2.0, -1.0, -.4, .45, 1.05, .9, 4); [beet(k, p, .95, .42, 4, r) for p, r in (((-1.4, 0, 1.0), .1), ((-1.3, 0, 1.6), -.05))]; kessel(k, (-.35, 0, 1.35), 1.1, BRONZE); krug(k, (-.7, .75), (1.8, .75), (1.65, 1.0)); [bx(k, SUNW, (.45, 0, 1.15 + i * .18), (.8, .12 - i * .06, .2)) for i in range(2)]; plm(k, (1.6, 0, 1.5), .95); plm(k, (1.62, 0, -1.6), .85); [mast(k, (x, 0, z), 1.75, .72, .46) for x, z in ((-.4, 1.9), (1.2, 1.9))]; k.mark('spots', (.4, 0, 1.5), PI)
def b1_temple_1(k):                                                     # Spital mit Torbogen, großer Kuppel, Minaretten und Wasserachse
    gnd(k, 4.45, 4.45, 0xdccb92, stc=0xc9b48a); z = -1.0; lw(k, (0, 0, z), 3.3, 1.15, 2.0, SUNW, zack=True, kach=True); trom(k, (0, 1.16, z - .15), .85, .5, n=12, fen=4); kup(k, (0, 1.65, z - .15), .86, .95, (T, KACH, TEAL), 12, 4, onion=True); bx(k, SUNW, (0, 0, .05), (1.3, 1.85, .36)); bx(k, GOLD, (0, 1.82, .05), (1.4, .08, .46)); kf(k, (0, 1.55, .235), 1.26, h=.2); bg(k, (0, .02, .235), 0, .8, 1.3, 0x26485a, KACH); bg(k, (0, .02, .31), 0, .42, .72, 0x3a281c, GOLD, leaf=0x2f6f86, t=.03); heil(k, (0, 1.12, .34), .15)
    [(lat(k, [(.27, 0), (.22, 1.9), (.32, 2.0), (.32, 2.14), (.2, 2.14), (.18, 2.5)], [SUNW, GOLD, T, SUNW, SUNW], 8, (e * 1.65, 0, .05)), kup(k, (e * 1.65, 2.5, .05), .2, .3, (TEAL, 0x57b0aa), 8, 3, onion=True)) for e in (1, -1)]; [bg(k, (e * 1.0, .3, .0), 0, .28, .5, 0x9ae0c8, GOLD, 'g') for e in (1, -1)]; [hang(k, (e * .56, 1.42, .29), .24, .95) for e in (1, -1)]; becken(k, (0, 0, 1.25), .52, 0, .8); [beet(k, (e * 1.35, 0, zz), 1.0, .4, 4) for e in (1, -1) for zz in (.85, 1.45)]; [plm(k, (e * 1.7, 0, 1.75), .8) for e in (1, -1)]; [mast(k, (e * .65, 0, 2.0), 1.6, .66, .42) for e in (1, -1)]; tep(k, (0, 0, .58), .5, .3); krug(k, (.6, 1.0), (-.6, 1.0)); k.mark('spots', (0, 0, 1.95), PI)
# ---------- Belagerungswerk, Speicher, Holzplatz, Grube
def speerw(k, p, ry=0, s=1., arms=1):
    """Speerschleuder in Arbeit: Bock, Schiebelade, Spannrahmen mit Seilbündeln, ein Bogenarm fehlt noch"""
    with k.at(p, ry, s):
        [k.beam(PALMW, (e * .42, 0, -.45), (e * .08, .62, -.1), .1, .1, 0) for e in (1, -1)]; k.beam(PALMW, (0, 0, .55), (0, .6, .1), .1, .1, 0); bx(k, WOOD2, (0, .05, -.4), (.9, .08, .1))
        with k.at((0, .66, 0), 0, 1, -.12):
            bx(k, CUT, (0, 0, -.1), (.2, .12, 1.9)); bx(k, GOLD, (0, .12, -.1), (.07, .02, 1.88)); [bx(k, PALMW, (0, y, .55), (1.0, .09, .16)) for y in (-.18, .36)]; [bx(k, PALMW, (e * .46, -.18, .55), (.08, .6, .16)) for e in (1, -1)]; [lat(k, [(.08, 0), (.08, .46)], ROPE, 7, (e * .3, -.1, .55)) for e in (1, -1)]; k.rod(WOOD, (-.45, .02, -.85), (.45, .02, -.85), .04, 5)
            [k.beam(CUT, (e * .3, .12, .6), (e * 1.02, .14, .28), .09, .09, 0) for e in (1, -1)[:arms]]; spr(k, (0, .18, -.6), (0, .18, .75), WOOD, STEEL, .03); [k.add([(0, .18, -.6), (0, .18, -.35), (x, y, -.6)], [(0, 1, 2), (2, 1, 0)], T, 't', jit=0) for x, y in ((.12, .24), (-.12, .24), (0, .33))]
def b1_siege_0(k):                                                      # Werkhof unter dem großen Segel: Speerschleuder in Arbeit
    gnd(k, 4.45, 4.45, 0xcfb27a, stc=0xc9b48a); lw(k, (-.2, 0, -1.65), 3.4, 1.0, .95, balk=8); [bg(k, (x, .02, -1.17), 0, .5, .74, 0x3a281c, leaf=PALMW) for x in (-1.3, .8)]; segel(k, -2.0, 1.0, -1.1, .05, 1.75, 1.45, 10, sag=.2); k.rod(PALMW, (-.5, .95, -1.1), (-.5, 1.75, -1.1), .035, 5); speerw(k, (-.35, 0, .85), .45, 1.1); k.beam(CUT, (.75, .05, 1.65), (1.4, .05, 1.35), .09, .09, 0)
    table(k, (-1.45, 0, -.55), .9, .42, .4); [k.rod(WOOD, (-1.8, .42, -.65 + i * .12), (-1.1, .44, -.6 + i * .1), .018, 4) for i in range(2)]; [spr(k, (1.5 + (i % 3) * .1, .08 + (i // 3) * .09, -.5), (1.5 + (i % 3) * .1, .08 + (i // 3) * .09, .6), WOOD, STEEL, .03) for i in range(6)]; [bx(k, PALMW, (1.6, 0, z), (.42, .07, .07)) for z in (-.3, .35)]; brt(k, (1.5, 0, -1.6), 4, .5, 1.0)
    stp(k, (1.65, 0, 1.35), 2, 3, .9, .1, PI / 2, PALMW, 0xb08a5a); lat(k, [(.17, 0), (.15, .12), (.06, .12), (.06, .03)], ROPE, 8, (-1.5, 0, .55)); lat(k, [(.15, 0), (.13, .1), (.05, .1), (.05, .03)], ROPE, 8, (-1.2, 0, .75)); krug(k, (-1.8, 1.2)); rad(k, (-1.55, .25, 1.6), .25, .4, .25, PALMW); [mast(k, (x, 0, z), 1.95, .78, .5) for x, z in ((1.95, -.85), (-2.0, .45))]; crt(k, (-1.0, 0, 1.8), .3, .2); k.mark('spots', (.6, 0, 1.5), PI)
def silo1(k, p, s=1., ry=0, hat=True):
    """Kegelspeicher aus Lehm mit Steigpflöcken"""
    with k.at(p, ry, s): lat(k, [(.5, 0), (.55, .08), (.56, .4), (.46, .85), (.26, 1.2), (.2, 1.3), (0, 1.42)], [OCH, LEHM, LEHM, LEHM, T, T], 10); [k.rod(PALMW, (math.sin(a) * r, y, math.cos(a) * r), (math.sin(a) * (r + .14), y + .02, math.cos(a) * (r + .14)), .025, 3) for y, r in ((.5, .5), (.9, .4)) for a in (-.9, .9, 1.6)]; pl(k, PALMW, (0, .62, .46), (.26, .28, .08)); qd(k, 0x3a281c, (0, .65, .55), (.18, .2))
def b1_store_0(k):                                                      # Kornspeicher: drei Lehmkegel, Leiter, Amphoren unter dem Segel
    gnd(k, 4.35, 2.85, G1, stc=0xc9b48a); bx(k, LEHM2, (-.75, 0, -.5), (2.5, .16, 1.4)); silo1(k, (-1.5, .14, -.55), 1.05, .2); silo1(k, (-.4, .14, -.65), 1.2); silo1(k, (.35, .0, .2), .72, -.2); ladder(k, (-.4, .1, .55), (-.4, 1.05, -.05)); segel(k, .85, 2.05, -1.0, -.05, 1.15, .95, 6); [(lat(k, [(.05, 0), (.13, .14), (.13, .26), (.05, .4), (.07, .46)], c, 7, (x, 0, z), cap=0x3a2418)) for x, z, c in ((1.1, -.6, TERRA), (1.4, -.55, 0xd9a55a), (1.7, -.6, TERRA), (1.25, -.85, KACH))]; [sck(k, p, 1.2, 0xe0b060) for p in ((-1.7, 0, .6), (-1.35, 0, .75), (-1.5, .0, 1.0))]
    tep(k, (1.35, 0, .75), .95, .62, .1); [sck(k, p, 1.25, 0xe0b060) for p in ((1.2, .06, .7), (1.5, .06, .75))]; jug(k, (.75, 0, 1.1), 1.3, TERRA); [lat(k, [(.14, 0), (.19, .14), (.17, .15), (0, .27)], [STRAW2, STRAW2, c], 7, (x, 0, z)) for x, z, c in ((-.75, .85, 0xe6b93a), (-.3, 1.0, 0xc0303a))]; mast(k, (-2.0, 0, .3), 1.75, .7, .45); tep(k, (.3, 0, 1.05), .55, .4, .1, 0xb5432f); k.mark('spots', (.1, 0, .9), PI)
def b1_wood_0(k):                                                       # Zedernplatz: Stämme, Sägebock unter dem Segel, Lastkamel
    gnd(k, 4.35, 2.85, G1, stc=0xc9b48a); lw(k, (-1.4, 0, -.85), 1.25, .9, .9, balk=4); bg(k, (-1.4, .02, -.4), 0, .4, .64, 0x3a281c, leaf=TEAL); C2 = 0xb06a40; stp(k, (1.15, 0, -.8), 4, 5, 1.7, .11, 0, 0x8a4a2c, C2); [bx(k, PALMW, (x, 0, -.18), (.08, .85, .08)) for x in (.45, 1.85)]; segel(k, -.75, .55, -.95, .2, 1.35, 1.1, 6); [k.beam(PALMW, (x, 0, -.2 + e * .18), (x, .5, -.2 - e * .08), .07, .07, 0) for x in (-.45, .2) for e in (1, -1)]; lg(k, (-.12, .44, -.2), 1.1, .12, 0, C2); sab(k, (.0, .62, -.1), .4, .9, .9)
    nag(k, (-1.25, 0, .55), 1.35, 0xc49a62, 1.1, kind='camel', mane=0x8a6a42); brt(k, (1.4, 0, .75), 4, .5, 1.1, .1, 0xd99a68, C2); [lg(k, (x, 0, z), .55, .1, r, C2) for x, z, r in ((.15, .85, .3), (.3, 1.08, .1), (.22, .97, .2))]; [lg(k, (.22, .16, .95), .5, .09, .25, C2)]; lat(k, [(.2, 0), (.17, .24)], C2, 8, (-.5, 0, 1.0), cap=CUT); axe(k, (-.27, .63, .88), .5, 2.6, .5); krug(k, (-1.9, -.15)); mast(k, (-2.0, 0, .35), 1.75, .7, .45); tep(k, (-1.4, .88, -.85), .5, .4, 0, T); k.mark('spots', (.2, 0, .5), PI)
def b1_stone_0(k):                                                      # Steinbruch: Sandsteinstufen, Dreibein mit Block, Goldwäsche
    gnd(k, 4.35, 2.85, 0xd9c08c, stc=0xc9b48a); B = [(-1.75, 0, -.95, .75, .85, .75), (-1.0, 0, -1.05, .75, 1.15, .6), (-.3, 0, -1.0, .65, .7, .6), (-1.75, .85, -1.05, .6, .35, .5), (-1.15, 0, -.5, .6, .45, .5), (-.5, 0, -.5, .6, .28, .45), (-1.85, 0, -.35, .5, .3, .45)]; [(bx(k, mix(0xe0bd84, 0xc99a62, k.R()), (x, y, z), (w, h, d), (0, k.R(-.04, .04), 0)), pl(k, 0xb8874f, (x, y + h * .45, z + d / 2), (w * .96, .04, .012))) for x, y, z, w, h, d in B]; [k.ball(GOLD, p, .06, 0, .2) for p in ((-1.2, .85, -.74), (-.8, .5, -.74), (-1.5, .35, -.55), (-.35, .5, -.7))]
    T3 = (.15, 1.75, .15); [k.beam(PALMW, p, T3, .09, .09, 0) for p in ((-.35, 0, .55), (.7, 0, .5), (.15, 0, -.55))]; k.rod(ROPE, (.15, 1.65, .15), (.15, .85, .15), .02, 4); bx(k, 0xe8cfa0, (.15, .5, .15), (.42, .32, .34), (0, .2, 0)); [bx(k, ROPE, (.15, .49, .15), d, (0, .2, 0)) for d in ((.05, .35, .36), (.44, .35, .05))]
    lw(k, (1.45, 0, -.85), 1.15, .85, .95, balk=3); bg(k, (1.45, .02, -.38), 0, .4, .62, 0x3a281c, leaf=TEAL); segel(k, .95, 1.95, -.36, .25, .95, .8, 4); becken(k, (1.45, 0, .75), .3, 0, 1.1, LEHM2); [k.ball(GOLD, (1.2 + i * .13, .18, .72 + (i % 2) * .12), .05, 0, .2) for i in range(5)]; lat(k, [(.1, 0), (.18, .07)], PALMW, 8, (.75, 0, .95), cap=GOLD); [bx(k, 0xe8cfa0, p, (.36, .26, .28), (0, r, 0)) for p, r in (((-1.3, 0, .55), .1), ((-.9, 0, .7), -.15), ((-1.1, .26, .62), .3), ((-1.65, 0, .85), .2))]; k.beam(WOOD2, (-.45, 0, 1.05), (-.5, .5, .85), .045, .045, 0); k.beam(STEEL, (-.66, .48, .85), (-.34, .5, .85), .05, .05, 0); [mast(k, (x, 0, z), 1.75, .7, .45) for x, z in ((-2.0, .3), (2.05, .4))]; tep(k, (1.45, .83, -.85), .5, .4); k.mark('spots', (-.2, 0, 1.1), PI)
# ---------- Burg
def stuz(k, p, L, n, c=SUNW, ry=0, s=1.):
    """Stufenzinnen entlang x"""
    with k.at(p, ry): [(bx(k, c, (-L / 2 + L * (i + .5) / n, 0, 0), (.26 * s, .12 * s, .14)), bx(k, tint(c, 1.04), (-L / 2 + L * (i + .5) / n, .12 * s, 0), (.12 * s, .1 * s, .14))) for i in range(n)]
def b1_castle_0(k):                                                     # Sonnenfeste: Sandsteinring mit vier Kuppeltürmen, Palast mit großer Kuppel
    gnd(k, 5.85, 5.85, 0xdcc48e, stc=0xc9b48a); k.ao = 1.2; k.aos = .5; R = 2.2
    for a, b in (((-R, -R), (R, -R)), ((-R, R), (-R, -R)), ((R, -R), (R, R)), ((-R, R), (-.8, R)), ((.8, R), (R, R))):
        L = math.dist(a, b)
        with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), math.atan2(-(b[1] - a[1]), b[0] - a[0])): bx(k, LEHM, (0, 0, 0), (L, 1.35, .5)); bx(k, OCH, (0, 0, 0), (L, .16, .58)); kf(k, (0, 1.05, .255), L - .9 if L > 2 else L, h=.13); bx(k, tint(LEHM, 1.05), (0, 1.33, .2), (L, .14, .14)); stuz(k, (0, 1.46, .2), L - 1.0 if L > 2 else L, max(2, round((L - (1.0 if L > 2 else 0)) / .42)), tint(LEHM, 1.07)); L > 2 and [pl(k, mix(0xc48a5a, 0xa86a42, k.R()), (k.R(-.35, .35) * L, k.R(.25, .9), .25), (.16, .06, .02)) for _ in range(5)]
    for sx in (1, -1):
        for sz in (1, -1):
            with k.at((sx * R, 0, sz * R)): lat(k, [(.68, 0), (.64, .2), (.54, 1.95), (.6, 2.02), (.6, 2.14), (.72, 2.28), (.72, 2.52), (.6, 2.52), (.6, 2.34)], [OCH, LEHM, GOLD, KACH, SUNW, SUNW, SUNW, LEHM2], 12, cap=0xe2c690); lat(k, [(.42, 2.32), (.42, 2.72), (.48, 2.76), (.48, 2.84)], [SUNW, KACH, GOLD], 10); kup(k, (0, 2.82, 0), .46, .6, (T, TEAL), 10, 4, onion=True); [bg(k, (math.sin(a) * .41, 2.36, math.cos(a) * .41), a, .16, .3, GLOW, GOLD, 'g', .03) for a in (0, 1.26, -1.26)]; sz > 0 and (hang(k, (0, 1.85, .66), .5, 1.05), bg(k, (0, .35, .63), 0, .16, .3))
    fru(k, SUNW, (0, 0, R), 1.75, 2.15, 1.05, .96); bx(k, GOLD, (0, 2.12, R), (1.82, .1, 1.12)); stuz(k, (0, 2.2, R + .44), 1.75, 5, SUNW); stuz(k, (0, 2.2, R - .44), 1.75, 5, SUNW); kf(k, (0, 1.82, R + .512), 1.6, h=.2); bg(k, (0, .02, R + .515), 0, 1.05, 1.55, KACH, GOLD, t=.05); bg(k, (0, .02, R + .575), 0, .78, 1.2, 0x1c1512, SUNW, t=.03); [qd(k, GOLD, (x, .02, R + .625), (.05, .95 - abs(x) * .9)) for x in (-.24, -.08, .08, .24)]; [qd(k, GOLD, (0, y, R + .632), (.7, .05)) for y in (.3, .62)]; kup(k, (0, 2.2, R), .4, .42, (GOLD, 0xe9c66a), 8, 3); [hang(k, (e * .72, 1.7, R + .56), .2, 1.2) for e in (1, -1)]
    z = -.5; lw(k, (0, 0, z), 2.6, 2.2, 2.3, SUNW, zack=True, kach=True, fl=4); lw(k, (0, 2.25, z), 1.9, .85, 1.7, SUNW, kach=False, sock=False, zack=False, fl=0); trom(k, (0, 3.1, z), .82, .5, n=14, fen=14); kup(k, (0, 3.6, z), .86, 1.15, (T, GOLD), 14, 5, onion=True); mast(k, (0, 5.0, z), .85, .95, .58); [(lat(k, [(.2, 0), (.17, .75), (.24, .8), (.24, .9)], [SUNW, TEAL, GOLD], 8, (sx * 1.12, 2.2, z + sz * .98)), kup(k, (sx * 1.12, 3.08, z + sz * .98), .22, .3, (TEAL, 0x57b0aa), 8, 3, onion=True)) for sx in (1, -1) for sz in (1, -1)]
    bg(k, (0, .04, z + 1.15), 0, .66, 1.1, 0x3a281c, GOLD, leaf=0x2f6f86); sundisc(k, (0, 1.6, z + 1.16), .3); [hang(k, (e * .62, 1.8, z + 1.2), .42, 1.25) for e in (1, -1)]; [bg(k, (e * .55, 2.45, z + .82), 0, .24, .42, GLOW, GOLD, 'g') for e in (1, 0, -1)]; becken(k, (0, 0, 1.15), .26, 0, .8); [plm(k, (e * 1.35, 0, 1.15), .95) for e in (1, -1)]; stand_(k, (1.55, 0, .2), -PI / 2, .7, 'spear', 4, PALMW); krug(k, (-1.55, .3), (-1.5, .0)); k.mark('spots', (0, 2.25, .5), 0)
# ---------- Hafen
def b1_harbor_0(k):                                                     # Sonnenhafen: Steinkai mit Bögen, Kuppelspeicher, Auslegerkran
    with k.at((0, 0, -1.55)): gnd(k, 4.3, 2.8, G1, stc=0xc9b48a)
    see(k); bx(k, LEHM, (0, -.1, -.2), (4.4, .3, 1.2)); bx(k, SUNW, (0, .17, -.2), (4.46, .06, 1.26)); [bx(k, mix(0xe8d3a6, 0xd2b886, k.R()), (-1.95 + i * .56 + (j % 2) * .14, .2, -.6 + j * .4), (.52, .048, .37)) for i in range(8) for j in range(3) if -1.95 + i * .56 + (j % 2) * .14 < 2.0]; [bx(k, LEHM2, (-1.95 + i * .975, -1.4, .2), (.42, 1.35, .45)) for i in range(5)]; [bg(k, (-1.46 + i * .975, -.62, .43), 0, .5, .55, 0x1f3440, SUNW, t=.02) for i in range(4)]; bx(k, LEHM, (0, -.1, .36), (4.4, .3, .12)); [steg(k, e * 1.72, .78, .42, 2.95, (0xc79a64, 0xa87a4a), PALMW) for e in (1, -1)]
    z = -1.8; lw(k, (-.5, 0, z), 2.9, 1.15, 1.75, SUNW, zack=True, kach=True, fl=2); [bg(k, (-1.5 + i * .68, .18, z + .88), 0, .48, .78, 0x3a281c, GOLD, leaf=0x2f6f86 if i in (1, 2) else None) for i in range(4)]; [(trom(k, (x, 1.16, z), r, .25, n=10, fen=3), kup(k, (x, 1.4, z), r, h, C, 10, 3, onion=True)) for x, r, h, C in ((-1.15, .52, .6, (T, GOLD)), (.15, .52, .6, (TEAL, 0x57b0aa)))]; awn(k, (-.5, 1.02, z + .92), 2.6, .55, .2, 10, T, 0xf0d9a0); lat(k, [(.32, 0), (.26, 2.15), (.36, 2.22), (.36, 2.36)], [LEHM, KACH, GOLD], 9, (1.72, .0, z - .2)); lat(k, [(.22, 2.36), (.22, 2.7)], GLOW, 7, (1.72, 0, z - .2), m='g'); kup(k, (1.72, 2.7, z - .2), .3, .36, (T, GOLD), 8, 3, onion=True)
    x, zz = 1.45, -.45; bx(k, LEHM2, (x, .2, zz), (.6, .22, .6)); k.rod(PALMW, (x, .4, zz), (x, 2.25, zz), .09, 7, .8); k.beam(PALMW, (x + .55, 1.5, zz - .75), (x - .5, 2.75, zz + 1.15), .1, .1, 0); bx(k, LEHM2, (x + .5, 1.15, zz - .7), (.3, .34, .28)); k.rod(ROPE, (x - .47, 2.7, zz + 1.1), (x - .47, 1.05, zz + 1.1), .018, 4); k.rod(ROPE, (x, 2.25, zz), (x - .3, 2.5, zz + .75), .014, 3); [sck(k, (x - .47 + a, .72, zz + 1.1), 1.1, 0xe0b060) for a in (-.07, .07)]
    net(k, (-1.15, .2, .22), 1.0, .62, .08, f=GOLD); krug_(k, (-1.95, .2, -.1), (-1.75, .2, .12), (-2.0, .2, .22)); [bar(k, (a, .2, b), 1, PALMW) for a, b in ((.1, .1), (.4, -.02))]; crt(k, (.75, .2, .15), .34, .2, 0xe6a52e); [lampost(k, (e * 1.98, .2, 1.9), .85, 0xb98a3a) for e in (1, -1)]; [mast(k, (e * 1.72, .2, .95), 1.55, .7, .45) for e in (1, -1)]; k.mark('spots', (0, .22, .2), PI)
# ---------- Mauern
def b1_walls_c(k):
    k.ao = .6; k.aos = .55; lat(k, [(.36, 0), (.33, .13), (.3, .8), (.36, .86), (.36, .96)], [OCH, LEHM, KACH, SUNW], 8, (0, 0, 0), PI / 8); [pl(k, GOLD, (math.sin(a) * .293, .62, math.cos(a) * .293), (.21, .04, .02), a) for a in [i / 4 * TAU for i in range(4)]]; kup(k, (0, .95, 0), .3, .3, (T, T), 8, 3, ph=PI / 8)
def b1_walls_a(k):
    k.ao = .6; k.aos = .35; bx(k, OCH, (.375, 0, 0), (.75, .13, .5)); bx(k, LEHM, (.375, .1, 0), (.75, .62, .42)); bx(k, SUNW, (.375, .72, 0), (.75, .06, .5)); [(pl(k, GOLD, (.375, .52, s * .21), (.75, .14, .012), 0 if s > 0 else PI), [pl(k, (KACH, TEAL)[i % 2], (.125 + i * .25, .54, s * .22), (.22, .1, .01), 0 if s > 0 else PI) for i in range(3)]) for s in (1, -1)]; [pl(k, mix(0xc48a5a, 0xa86a42, k.R()), (x, y, s * .21), (.15, .05, .015), 0 if s > 0 else PI) for s in (1, -1) for x, y in ((.45, .25), (.6, .3))]
    [(bx(k, SUNW, (x, .78, s * .19), (.25, .1, .1)), bx(k, SUNW, (x, .88, s * .19), (.12, .1, .1))) for x in (.19, .56) for s in (1, -1)]
def b1_gates(k):                                                        # Sonnentor: zwei Türme mit Kuppeln, Hufeisenbogen, goldenes Gitter
    gnd(k, 4.35, 1.4, G1, stc=0xc9b48a); k.ao = .9; k.aos = .5
    for s in (1, -1):
        bx(k, OCH, (s * 1.95, 0, 0), (.6, .13, .5)); bx(k, LEHM, (s * 1.95, .1, 0), (.6, .62, .42)); bx(k, SUNW, (s * 1.95, .72, 0), (.6, .06, .5)); [(bx(k, SUNW, (s * 2.1, .78, z * .19), (.25, .1, .1)), bx(k, SUNW, (s * 2.1, .88, z * .19), (.12, .1, .1))) for z in (1, -1)]; [pl(k, KACH, (s * 1.95, .53, z * .21), (.6, .12, .012), 0 if z > 0 else PI) for z in (1, -1)]
        x = s * 1.22; bx(k, OCH, (x, 0, 0), (.94, .2, 1.36)); fru(k, LEHM, (x, 0, 0), .9, 2.0, 1.32, .94); [kf(k, (x, 1.66, z * .632), .82, 0 if z > 0 else PI, .16) for z in (1, -1)]; bx(k, SUNW, (x, 1.98, 0), (1.0, .14, 1.4)); [stuz(k, (x, 2.12, z * .63), .98, 3, SUNW, s=.95) for z in (1, -1)]; [stuz(k, (x + e * .43, 2.12, 0), .9, 2, SUNW, PI / 2, .95) for e in (1, -1)]; lat(k, [(.34, 2.1), (.34, 2.42), (.4, 2.46), (.4, 2.54)], [SUNW, KACH, GOLD], 10, (x, 0, 0)); kup(k, (x, 2.52, 0), .38, .5, (T, TEAL), 10, 3, onion=True); mast(k, (x, 3.15, 0), .6, .62, .4); [hang(k, (x, 1.58, z * .69), .5, 1.05, 0 if z > 0 else PI) for z in (1, -1)]; [bg(k, (math.sin(a) * .33 + x, 2.13, math.cos(a) * .33), a, .16, .26, GLOW, GOLD, 'g', .025) for a in (0, PI)]
    for z in (1, -1):
        r = 0 if z > 0 else PI; bx(k, SUNW, (0, 1.2, z * .42), (1.66, .72, .34)); bx(k, GOLD, (0, 1.9, z * .42), (1.68, .08, .42)); stuz(k, (0, 1.98, z * .5), 1.6, 5, SUNW); kf(k, (0, 1.62, z * .592), 1.6, r, .18)
        with k.at((0, 0, 0), r):
            n = 10; P = [(-.77 + 1.54 * i / n) for i in range(n + 1)]; Y = lambda x: .82 + .4 * (1 - (abs(x) / .77) ** 2.4); [k.add([(a, Y(a), .58), (b, Y(b), .58), (b, 1.32, .58), (a, 1.32, .58)], [(0, 1, 2, 3)], LEHM, jit=.02) for a, b in zip(P, P[1:])]; [k.add([(a, Y(a), .59), (b, Y(b), .59), (b, Y(b) + .08, .6), (a, Y(a) + .08, .6)], [(0, 1, 2, 3)], GOLD if i % 2 else KACH, jit=.02) for i, (a, b) in enumerate(zip(P, P[1:]))]
            sundisc(k, (0, 1.5, .62), .24, 0, 10)
    with k.part('door', (0, 0, 0)): [bx(k, 0xc99a3c, (x, .03, 0), (.05, 1.15, .05)) for x in [-.72 + i * .18 for i in range(9)]]; [bx(k, 0xb5852c, (0, y, 0), (1.54, .05, .07)) for y in (.2, .48, .76, 1.04)]; disc(k, T, (0, .62, .05), .2, 10); rng(k, GOLD, (0, .62, .02), .23, .025, 10); [k.cone(0xc99a3c, (x, .04, 0), .04, -.06, 4) for x in [-.72 + i * .18 for i in range(9)]]
# ====================================================================== 2 Frostgard: Blockhäuser, steile Bretterdächer mit Schnee, Drachengiebel, Runensteine
G2, BLK, BLK2, SCHN, RUNE = 0x9c9c8e, 0x81603f, 0x654731, 0xf1f6fb, 0x8fe6f2
BRE = (0x86715a, 0x665443)
def drk(k, p, s=1., ry=0, c=0xa87546, eye=GOLD):
    """Geschnitzter flacher Drachenkopf, schaut nach +x (ry = PI: nach -x)"""
    P = [(.06, -.04), (.11, .14), (.13, .25), (.32, .2), (.24, .3), (.4, .33), (.34, .42), (.19, .45), (.04, .58), (.05, .38), (-.02, .18), (-.06, -.02)]; F = [(0, 1, 10, 11), (1, 2, 9, 10), (2, 4, 7, 9), (2, 3, 4), (4, 5, 6, 7), (7, 8, 9)]; n = 12
    with k.at(p, ry, s): k.add([(x, y, z) for z in (.045, -.045) for x, y in P], F + [tuple(n + i for i in reversed(f)) for f in F] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], c, jit=.05); [k.add([(.2, .36, z), (.25, .38, z), (.2, .41, z)], [(0, 1, 2) if z > 0 else (2, 1, 0)], eye, jit=0) for z in (.052, -.052)]
def fd(k, p, w, l, h, ry=0, n=8, band=None, sn=(.2, .48), cl=(), c=BRE, boat=0., gab=BLK, dr=1., ins=.16, back=True, barge=0x4a3626):
    """Steiles Bretterdach, First entlang z, leicht geschwungen; p = Mitte auf Traufhöhe. band = Bretter in Spielerfarbe, cl = Tücher [(z, Breite, Länge 0…1)], sn = Schnee von/bis, boat = Bootsform, dr = Größe der Drachenköpfe"""
    def P(s, z, f, o=0.):
        q = (2 * z / l) ** 2; y = 1 - 1.16 * f if f < .5 else .84 * (1 - f); return (s * (f * w / 2 * (1 - boat * q) + o * .75 * min(1, f * 8)), y * h * (1 + boat * .55 * q) + o * (.66 if f > .05 else 1.1), z)
    def A(s, V, F, c, m='v', jit=.06): k.add(V, F if s > 0 else [tuple(reversed(f)) for f in F], c, m, jit=jit)
    with k.at(p, ry):
        Z = [-l / 2 + l * i / n for i in range(n + 1)]; B = Z if boat else (Z[0], Z[-1])
        for s in (1, -1):
            for j, (a, b) in enumerate(zip(Z, Z[1:])): o = .035 + .03 * (j % 2) + k.R(-.008, .008); e = 1 + k.R(-.02, .05); own = band and band(j); q = j % 2 or j == n - 1; A(s, [P(s, b, e, o), P(s, a, e, o), P(s, a, .5, o), P(s, b, .5, o), P(s, a, 0, o), P(s, b, 0, o), P(s, b, e), P(s, a, e)] + ([P(s, b, .5), P(s, b, 0), P(s, a, .5), P(s, a, 0)] if q else []), [(0, 1, 2, 3), (3, 2, 4, 5), (6, 7, 1, 0)] + ([(6, 0, 3, 8), (8, 3, 5, 9), (7, 10, 2, 1), (10, 11, 4, 2)] if q else []), T if own else mix(c[0], c[1], k.R()), 't' if own else 'v')
            for a, b in zip(B, B[1:]): A(s, [P(s, b, 1), P(s, a, 1), P(s, a, .5), P(s, b, .5), P(s, a, 0), P(s, b, 0)], [(3, 2, 1, 0), (5, 4, 2, 3)], 0x3d3026)
            if sn:
                m = max(3, round(n * .8)); X = [-l / 2 + l * i / m for i in range(m + 1)]; f = [k.R(*sn) if i % 2 else k.R(sn[0], (sn[0] + sn[1]) / 2) for i in range(m + 1)]
                for a, b, g, q in zip(X, X[1:], f, f[1:]): A(s, [P(s, b, q, .1), P(s, a, g, .1), P(s, a, 0, .13), P(s, b, 0, .13), P(s, b, q + .03, .03), P(s, a, g + .03, .03)], [(0, 1, 2, 3), (4, 5, 1, 0)], SCHN, jit=.02)
                A(s, [P(s, l / 2, f[-1] + .03, .03), P(s, l / 2, f[-1], .1), P(s, l / 2, 0, .13), P(s, l / 2, 0, 0)], [(0, 1, 2, 3)], SCHN, jit=.02)
            for z, q, e in cl:
                for c_, d, o, u in ((GOLD, 0, .14, 0), (T, .05, .155, .045)): V = [P(s, z + q / 2 - d, 0, o), P(s, z + q / 2 - d, .5, o), P(s, z + q / 2 - d, e - u, o), P(s, z, e + .12 - u * 1.4, o), P(s, z - q / 2 + d, e - u, o), P(s, z - q / 2 + d, .5, o), P(s, z - q / 2 + d, 0, o)]; A(s, V, [(1, 5, 6, 0), (2, 4, 5, 1), (2, 3, 4)], c_, mt(c_), .02)
        for e in (1, -1) if back else (1,):
            z = e * (l / 2 + .02); [(k.beam(barge, P(s, z, 1.04, .03), P(s, z, .5, .03), .07, .13, 0), k.beam(barge, P(s, z, .5, .03), P(s, z, -.04, .03), .07, .13, 0)) for s in (1, -1)]
            if gab: zi = e * (l / 2 - ins); X = [i / 4 - 1 for i in range(9)]; [k.add([(x * w / 2 * (1 - boat), 0, zi) for x in (a, b)] + [P(math.copysign(1, a + b), zi, abs(x))[:2] + (zi,) for x in (b, a)], [(0, 1, 2, 3) if e > 0 else (3, 2, 1, 0)], mix(gab, BLK2, (i % 2) * .5 + k.R(0, .3)), jit=.05) for i, (a, b) in enumerate(zip(X, X[1:])) if e > 0 or i in (0, 1, 2, 3, 4, 5, 6, 7)]
            if dr and (e > 0 or back == 2): [drk(k, (s * .04, h * (1 + boat * .55) * .97, z + .02), dr, 0 if s > 0 else PI) for s in (1, -1)]
        if not sn: k.beam(barge, P(1, -l / 2, 0, .05), P(1, l / 2, 0, .05), .1, .1, 0)
def bh(k, p, w, h, d, ry=0, m=None, c=BLK, c2=BLK2, ends=True):
    """Blockwand aus liegenden Stämmen mit überkämmten Ecken"""
    m = m or max(2, round(h / .16)); q = h / m
    with k.at(p, ry):
        for s, L, o in ((0, w, d / 2), (PI / 2, d, w / 2), (-PI / 2, d, w / 2)):
            with k.at((0, 0, 0), s): [k.add([(x, y, z) for y, z in ((j * q, o - .04), ((j + .5) * q, o + .025), ((j + 1) * q, o - .04)) for x in (-L / 2, L / 2)], [(0, 1, 3, 2), (2, 3, 5, 4)], mix(c, c2, k.R()), jit=.06) for j in range(m)]
        k.add([(w / 2, 0, -d / 2 + .04), (-w / 2, 0, -d / 2 + .04), (-w / 2, h, -d / 2 + .04), (w / 2, h, -d / 2 + .04)], [(0, 1, 2, 3)], c2)
        if ends: [bx(k, mix(c, c2, k.R(0, .6)), (e * (w / 2 + .05), (j + .1) * q, d / 2 - .05), (.15, q * .8, .12)) if j % 2 else pl(k, CUT, (e * (w / 2 - .05), (j + .1) * q, d / 2 - .0), (.12, q * .8, .08)) for e in (1, -1) for j in range(m)]
def dr2(k, p, w=.42, h=.64, ry=0, c=0x9c4b31):
    """Bohlentür mit geschnitztem Rahmen"""
    with k.at(p, ry): pl(k, 0x4a3626, (0, 0, 0), (w + .18, h + .1, .06)); pl(k, 0xa87546, (0, h + .02, .02), (w + .3, .11, .08)); [qd(k, tint(c, (1, .86, 1.06)[i]), ((i - 1) * w / 3, 0, .068), (w / 3 * .94, h)) for i in range(3)]; [qd(k, IRON, (0, h * y, .074), (w * .94, .045)) for y in (.22, .7)]; [qd(k, GOLD, (x, h + .05, .104), (.06, .05)) for x in (-w * .4, 0, w * .4)]
def wn2(k, p, ry=0, w=.22, h=.26, c=GLOW):
    with k.at(p, ry): pl(k, 0x4a3626, (0, -.04, 0), (w + .1, h + .08, .05)); qd(k, c, (0, 0, .055), (w, h), 'g'); qd(k, 0x4a3626, (0, 0, .062), (.03, h)); pl(k, SCHN, (0, h + .03, 0), (w + .14, .045, .08))
def sno(k, *P):
    """Flache Schneeflecken am Boden: (x, z, Breite, Tiefe)"""
    for x, z, w, d in P: n = 8; k.add([(x + math.sin(i / n * TAU) * w * k.R(.8, 1.15), .045, z + math.cos(i / n * TAU) * d * k.R(.8, 1.15)) for i in range(n)] + [(x, .1, z)], [(i, (i + 1) % n, n) for i in range(n)], SCHN, jit=.02)
def tan2(k, p, s=1.):
    """Verschneite Tanne"""
    with k.at(p, k.R(0, 6), s): k.rod(BARK, (0, 0, 0), (0, .3, 0), .06, 5); [lat(k, [(r, y), (r * .52, y + h * .42), (0, y + h)], [mix(0x3f6b4a, 0x54805a, k.R()), SCHN], 7, ph=i * .5, cap=False) for i, (r, y, h) in enumerate(((.4, .22, .62), (.31, .55, .55), (.2, .86, .5)))]
def rs(k, p, r=.17, ry=0, rx=0, c=T, c2=0xe9dfc4, n=8):
    """Rundschild aus Feldern, Spielerfarbe im Wechsel mit Hell"""
    with k.at(p, ry, 1, PI / 2 + rx):
        for i in range(n): a, b = i / n * TAU, (i + 1) / n * TAU; q = c if i % 4 < 2 else c2; k.add([(math.sin(a) * r, 0, math.cos(a) * r), (math.sin(b) * r, 0, math.cos(b) * r), (math.sin(b) * r * .28, .045, math.cos(b) * r * .28), (math.sin(a) * r * .28, .045, math.cos(a) * r * .28)], [(0, 1, 2, 3)], q, mt(q), jit=.03)
        lat(k, [(r * .3, .035), (0, .1)], STEEL, 6)
def fell(k, p, w=.5, l=.7, ry=0, c=FUR, rx=0):
    """Ausgebreitetes Fell, liegt flach (rx = PI/2: hängt an der Wand)"""
    O = [(0, -.5), (.16, -.42), (.5, -.5), (.4, -.2), (.42, .2), (.52, .48), (.2, .38), (0, .62), (-.2, .38), (-.52, .48), (-.42, .2), (-.4, -.2), (-.5, -.5), (-.16, -.42)]; n = 14
    with k.at(p, ry, 1, rx): k.add([(x * w, .05, z * l) for x, z in O] + [(0, .075, 0)], [((i + 1) % n, i, n) for i in range(n)], c, jit=.1)
def runo(k, p, h=.8, ry=0, w=.42, g=RUNE, cap=True):
    """Runenstein mit leuchtenden Zeichen und Schneehaube"""
    with k.at(p, ry):
        a = .11; V = [(-w / 2, 0, a), (w / 2, 0, a), (w * .46, h * .7, a * .8), (w * .12, h, a * .6), (-w * .4, h * .84, a * .7)]; V += [(x, y, -z) for x, y, z in V]; c = mix(0x8d949c, 0x777e88, k.R()); k.add(V, [(0, 1, 2, 3, 4), (9, 8, 7, 6, 5), (1, 6, 7, 2), (2, 7, 8, 3), (3, 8, 9, 4), (4, 9, 5, 0)], c, jit=.06)
        for x, y, r, q in ((-.12, .16, .3, .2), (.06, .2, -.25, .22), (-.06, .42, -.5, .18), (.1, .48, .2, .2), (-.02, .66, .6, .14)):
            with k.at((x * w * 2, y * h, a * (1 - y * .35) + .012), 0, 1, 0, r): qd(k, g, (0, 0, 0), (.035, q * min(1, h)), 'g')
        cap and k.add([(w * .5, h * .7, .12), (w * .12, h + .0, .1), (-w * .44, h * .83, .1), (w * .5, h * .7, -.12), (w * .12, h + .0, -.1), (-w * .44, h * .83, -.1), (.1 * w, h + .08, 0), (-w * .25, h * .95, 0)], [(0, 3, 6), (0, 6, 1), (3, 4, 6), (1, 6, 7, 2), (4, 5, 7, 6), (2, 7, 5)], SCHN, jit=.02)
def glu2(k, p, s=1.):
    """Feuerschale auf drei Beinen"""
    with k.at(p, 0, s): [k.rod(IRON, (math.sin(a) * .16, 0, math.cos(a) * .16), (math.sin(a) * .1, .3, math.cos(a) * .1), .02, 3) for a in (0, 2.1, 4.2)]; lat(k, [(.08, .26), (.19, .38)], IRON, 8, cap=False); k.cone(0xff9a3a, (0, .33, 0), .13, .26, 6, m='g'); k.cone(0xffd46a, (.03, .34, .02), .07, .34, 5, m='g'); k.mark('fire', (0, .4, 0))
def rack2(k, p, ry=0, w=.9, h=.75, n=4, c=0x9fb4c0):
    """Trockengestell mit Stockfisch"""
    with k.at(p, ry): [k.beam(WOOD, (e * w / 2, 0, q * .16), (e * w / 2, h, -q * .03), .045, .045, 0) for e in (1, -1) for q in (1, -1)]; k.rod(WOOD2, (-w / 2 - .07, h - .02, 0), (w / 2 + .07, h - .02, 0), .022, 4); [k.add([(x, h - .04, 0), (x + .055, h - .2, .02), (x, h - .34, 0), (x - .055, h - .2, .02), (x + .05, h - .42, 0), (x - .05, h - .42, 0), (x, h - .2, -.02)], [(0, 3, 2, 1), (2, 5, 4), (4, 5, 2), (0, 1, 2, 6), (0, 6, 2, 3)], mix(c, 0xc8a27a, k.R(0, .6)), jit=.06) for x in [-w / 2 + w * (i + .5) / n for i in range(n)]]
def holz2(k, p, ry=0, l=.9, rows=3, n=4, r=.075, s=True):
    """Brennholzstapel mit Schneehaube"""
    with k.at(p, ry): stp(k, (0, 0, 0), rows, n, l, r); t = (rows - 1) * r * 1.72 + r * 2; m = max(1, n - rows + 1); s and bx(k, SCHN, (0, t - .025, 0), (l * .92, .055, m * r * 2.1))
# ---------- Wohnhäuser
def h2_0(k):                                                            # Nurdachhaus: Bretterdach bis zum Boden
    gnd(k, 2.85, 2.85, G2, stc=0x9aa0a6); z = -.3; fd(k, (0, .06, z), 2.0, 1.95, 1.9, n=8, cl=((-.25, .62, .74),), dr=.8, ins=.2); dr2(k, (0, .04, z + .78), .42, .66); rs(k, (0, 1.22, z + .79), .18); holz2(k, (1.18, 0, -.3), PI / 2, .9, 3, 3); rack2(k, (-1.05, 0, .85), .25, .7, .7, 3); bar(k, (.72, 0, 1.0), 1.1, WOOD2); tan2(k, (1.1, 0, 1.0), .72); fell(k, (0, 0, .95), .5, .6, .2); sno(k, (-1.1, -.85, .25, .4), (.5, 1.25, .3, .13), (-.6, 1.2, .25, .14)); k.mark('smoke', (0, 1.95, z - .6))
def h2_1(k):                                                            # Langhaus mit Drachengiebel und Vorbau
    gnd(k, 2.9, 2.9, G2, stc=0x9aa0a6); z = -.5; fs(k, (0, 0, z), 2.45, .16, 1.45, 0x969ca3, n=12); bh(k, (0, .14, z), 2.3, .5, 1.3); fd(k, (0, .6, z), 1.75, 2.6, 1.15, PI / 2, n=9, band=lambda j: j in (1, 7), dr=0, back=True); bh(k, (0, .1, .35), .95, .5, .7, m=3); fd(k, (0, .56, .3), 1.35, 1.15, 1.3, n=5, cl=((.05, .55, .72),), dr=.85, ins=.13); dr2(k, (0, .06, .72), .42, .62); rs(k, (0, .98, .76), .16); [wn2(k, (e * .83, .28, z + .67)) for e in (1, -1)]
    bx(k, 0x8d949c, (.75, 1.1, -.95), (.26, .95, .26)); bx(k, SCHN, (.75, 2.03, -.95), (.3, .06, .3)); k.mark('smoke', (.75, 2.15, -.95)); holz2(k, (-.95, 0, .55), 0, .7, 3, 4, .065); rack2(k, (.98, 0, .75), -.15, .65, .68, 3); bar(k, (-.75, 0, 1.15), 1.1, WOOD2); runo(k, (1.15, 0, 1.2), .5, -.2, .3); sno(k, (-1.15, 1.1, .22, .2), (.45, 1.28, .25, .12))
def ring2(k, p, w, d, w2, d2, h, S, o=.2, rows=2, tw=.34, band=None):
    """Umlaufendes Pultdach zwischen zwei Geschossen"""
    with k.at(p):
        W, D, A, B = w / 2 + o, d / 2 + o, w2 / 2, d2 / 2; U, V = [(-W, 0, D), (W, 0, D), (W, 0, -D), (-W, 0, -D)], [(-A, h, B), (A, h, B), (A, h, -B), (-A, h, -B)]
        for i in range(4): j = (i + 1) % 4; slope(k, U[i], U[j], V[j], V[i], S, rows if i != 2 else 1, max(2, round((2 * W if i % 2 == 0 else 2 * D) / tw)) if i != 2 else 2, band and (lambda u, r, i=i: band(u, r, i))); k.rod(SCHN, U[i], V[i], .045, 4)
SCH2 = (0x6f6154, 0x584a3e, SCHN, .16, .05, .22)
def h2_2(k):                                                            # Stabhaus: zwei Stockwerke, umlaufendes Dach, Drachen
    gnd(k, 2.95, 2.95, G2, stc=0x9aa0a6); z = -.4; fs(k, (0, 0, z), 2.3, .22, 1.85, 0x969ca3, n=16); bh(k, (0, .2, z), 2.1, .56, 1.65); ring2(k, (0, .74, z), 2.1, 1.65, 1.35, 1.05, .42, SCH2, .2, band=lambda u, r, i: i != 2 and abs(u - .5) < .17); bh(k, (0, 1.1, z), 1.3, .5, 1.0, m=3, c=0x8c6a46); fd(k, (0, 1.55, z), 1.75, 1.5, 1.3, n=7, cl=((0, .55, .7),), dr=1.0, ins=.18); wn2(k, (0, 1.25, z + .52), 0, .34, .24); rs(k, (0, 1.95, z + .59), .19)
    dr2(k, (0, .16, z + .84), .46, .6); [bx(k, 0x9aa0a6, (0, 0, z + 1.0 + i * .16), (.7, .16 - i * .07, .18)) for i in range(2)]; [k.rod(BLK, (e * .42, .1, z + 1.12), (e * .42, .78, z + 1.0), .05, 5) for e in (1, -1)]; [wn2(k, (e * .7, .36, z + .84)) for e in (1, -1)]; [rs(k, (e * 1.08, .5, z + q), .14, e * PI / 2) for e in (1, -1) for q in (-.3, .3)]; runo(k, (-1.1, 0, 1.05), .72, .2); glu2(k, (.72, 0, 1.1)); tan2(k, (1.15, 0, .85), .6); holz2(k, (-.55, 0, 1.1), .1, .5, 2, 3, .065); sno(k, (1.0, 1.3, .25, .12), (-1.3, .5, .1, .25)); k.mark('smoke', (0, 2.9, z - .5))
# ---------- kleine Bauten
def b2_tower_0(k):                                                      # Hochsitz aus Stämmen mit steilem Dach
    gnd(k, 2.8, 2.8, G2, stc=0x9aa0a6); z = -.15
    for a in (1, -1):
        for b in (1, -1): k.rod(mix(BLK, BLK2, k.R()), (a * .82, 0, z + b * .82), (a * .52, 1.8, z + b * .52), .095, 6, .85); bx(k, 0x969ca3, (a * .82, 0, z + b * .82), (.3, .14, .3))
    for r in range(4):
        with k.at((0, 0, z), r * PI / 2): k.rod(BLK2, (-.74, .5, .74), (.6, 1.35, .6), .05, 4); r != 2 and k.rod(BLK2, (.74, .5, .74), (-.6, 1.35, .6), .05, 4)
    bx(k, BLK2, (0, 1.76, z), (1.55, .1, 1.55)); bx(k, 0xa58560, (0, 1.85, z), (1.5, .04, 1.5)); bh(k, (0, 1.88, z), 1.42, .32, 1.42, m=2, ends=True); bh(k, (0, 1.88, z), 1.28, .31, 1.28, PI, m=1, ends=False); [rs(k, (x, 2.04, z + .76), .16) for x in (-.4, 0, .4)]; [rs(k, (e * .76, 2.04, z + x), .15, e * PI / 2) for e in (1, -1) for x in (-.3, .3)]; [k.rod(BLK, (a * .6, 1.88, z + b * .6), (a * .6, 2.7, z + b * .6), .055, 5) for a in (1, -1) for b in (1, -1)]
    fd(k, (0, 2.55, z), 1.85, 1.65, 1.0, n=6, band=lambda j: j in (2, 3), dr=.75, gab=None); ladder(k, (.25, 0, 1.15), (.25, 1.95, .55)); tan2(k, (-1.05, 0, .95), .7); stp(k, (1.1, 0, .85), 2, 3, .6, .07, .2); sno(k, (1.1, -.6, .2, .4), (-.3, 1.25, .35, .14)); hang(k, (0, 1.78, z + .79), .5, .7)
def b2_tower_1(k):                                                      # Stabturm: Steinfuß, geböschter Schaft, Wehrgang, doppeltes Dach
    gnd(k, 2.85, 2.85, G2, stc=0x9aa0a6); z = -.2; fs(k, (0, 0, z), 1.7, .5, 1.7, 0x969ca3, n=20); fru(k, BLK, (0, .48, z), 1.5, 1.9, 1.5, .74);
    for r in (0, PI / 2, -PI / 2):
        with k.at((0, .48, z), r, 1): [k.add([(x - .09, 0, .77), (x + .09, 0, .77), (x * .76 + .07, 1.88, .58), (x * .76 - .07, 1.88, .58)], [(0, 1, 2, 3)], mix(BLK, BLK2, .3 + k.R(0, .7)), jit=.05) for x in (-.62, -.31, 0, .31, .62)]; [k.beam(0x4a3626, (-.72, y, .75 - y * .098), (.72 - y * .03, y, .75 - y * .098), .07, .09, 0) for y in (.02, .95)]
    ring2(k, (0, 1.35, z), 1.28, 1.28, 1.2, 1.2, .24, SCH2, .22, 1, .4, band=lambda u, r, i: abs(u - .5) < .2); bx(k, BLK2, (0, 2.34, z), (1.62, .1, 1.62)); bx(k, 0xa58560, (0, 2.43, z), (1.56, .04, 1.56)); bh(k, (0, 2.46, z), 1.5, .34, 1.5, m=2); bh(k, (0, 2.46, z), 1.36, .33, 1.36, PI, m=1, ends=False); [rs(k, (x, 2.64, z + .8), .17) for x in (-.45, 0, .45)]; [rs(k, (e * .8, 2.64, z + x), .16, e * PI / 2) for e in (1, -1) for x in (-.3, .3)]
    [k.rod(BLK, (a * .62, 2.46, z + b * .62), (a * .62, 3.35, z + b * .62), .06, 5) for a in (1, -1) for b in (1, -1)]; fd(k, (0, 3.2, z), 2.0, 1.75, 1.3, n=7, cl=((0, .6, .72),), dr=1.0, gab=None); hang(k, (0, 2.2, z + .72), .5, .8); dr2(k, (0, .06, z + .86), .42, .62); glu2(k, (.85, 0, 1.0)); runo(k, (-.95, 0, 1.0), .6, .25, .34); sno(k, (1.15, .4, .15, .3), (.2, 1.28, .3, .12)); bx(k, EMBER, (0, 2.47, z), (.2, .12, .2), m='g'); k.mark('fire', (0, 2.6, z))
def b2_arms_0(k):                                                       # Axtschmiede: offenes Nurdach über Feldsteinesse
    gnd(k, 2.9, 2.9, 0x8f8d80, stc=0x9aa0a6); z = -.45; [k.rod(BLK, (a * .78, 0, z + b * .75), (a * .78, .78, z + b * .75), .075, 6) for a in (1, -1) for b in (1, -1)]; fd(k, (0, .66, z), 2.25, 1.95, 1.5, n=8, cl=((-.35, .6, .7),), dr=.85, gab=None); k.add([(-.95, .72, z - .7), (.95, .72, z - .7), (0, 2.1, z - .7)], [(0, 1, 2)], BLK2); bx(k, BLK2, (0, 0, z - .74), (1.7, .8, .08))
    fs(k, (-.1, 0, z - .2), .95, .5, .6, 0x8d949c, n=12); bx(k, EMBER, (-.1, .48, z - .2), (.66, .07, .36), m='g'); [k.cone(0xff9a3a, (-.1 + x, .52, z - .2), .09, .22, 5, m='g') for x in (-.15, .1)]; bx(k, 0x8d949c, (-.1, .5, z - .56), (.5, 1.75, .26)); bx(k, SCHN, (-.1, 2.24, z - .56), (.55, .07, .3)); k.mark('smoke', (-.1, 2.4, z - .56)); k.mark('fire', (-.1, .55, z - .2)); amb(k, (.25, 0, .55), .3); bar(k, (-.35, 0, .55), 1, WOOD2, 0x4f9fbf)
    stand_(k, (-.9, 0, 1.0), .15, .8, 'axe', 4); rs(k, (1.12, .2, .6), .2, -.5, -.3); rs(k, (1.2, .18, .95), .18, -.3, -.4, 0xb5432f); table(k, (.45, 0, 1.15), .75, .34, .34); [lat(k, [(.08, 0), (.075, .06), (0, .14)], [STEEL, STEEL], 6, (x, .35, 1.15)) for x in (.25, .5)]; axe(k, (.62, .37, 1.15), 0, -1.4, .4); holz2(k, (1.15, 0, -.5), PI / 2, .8, 2, 3); sno(k, (-1.2, -.3, .16, .4), (1.2, 1.3, .15, .1)); hang(k, (0, 1.62, z + 1.02), .42, .5)
def b2_know_0(k):                                                       # Runenhaus: Steinkreis vor der Skaldenhütte
    gnd(k, 2.9, 2.9, 0x98a08c, stc=0x9aa0a6); z = -.65; fs(k, (0, 0, z), 1.9, .18, 1.25, 0x969ca3, n=9); bh(k, (0, .16, z), 1.7, .42, 1.1, m=3); fd(k, (0, .52, z), 2.15, 1.4, 1.45, n=7, cl=((-.1, .55, .72),), dr=.95, ins=.15, c=(0x6d8a4e, 0x86925a)); dr2(k, (0, .1, z + .56), .4, .58); wn2(k, (0, 1.0, z + .56), 0, .2, .24, RUNE)
    lat(k, [(.6, .02), (.58, .07)], 0x8d949c, 10, (.05, 0, .75), cap=0xa3a9b0); [qd_2(k, (.05 + math.sin(a) * .42, .078, .75 + math.cos(a) * .42), a) for a in [i / 6 * TAU for i in range(6)]]; runo(k, (.05, .06, .72), .85, 0, .42); [runo(k, (x, 0, z_), h, r, .32) for x, z_, h, r in ((-.95, .35, .62, .5), (-.78, 1.12, .5, .7), (.98, .4, .68, -.5), (.88, 1.15, .48, -.7))];
    k.rod(BLK, (1.2, 0, -.5), (1.2, 1.35, -.5), .08, 6); drk(k, (1.2, 1.3, -.5), .8); lat(k, [(.1, 0), (.1, .05)], T, 6, (1.2, .9, -.5), m='t'); [bx(k, c, (-1.15 + i * .02, .0 + i * .06, .75), (.24, .06, .18), (0, i * .4, 0)) for i, c in enumerate((0x8f3f2c, 0x3f6f8a, GOLD))]; sno(k, (-1.2, -.4, .16, .35), (.1, 1.32, .4, .08)); k.mark('smoke', (0, 2.0, z - .4))
def qd_2(k, p, a):
    with k.at(p, a): qz(k, RUNE, (0, 0, 0), (.04, .16), 'g')
# ---------- Kaserne
def hrh(k, p, w, h, l, rh, ry=0, n=8, ov=.35, sock=.14, m=None, door=True, **kw):
    """Langhaus: Steinsockel, Blockwand, Bretterdach, Tür im Giebel (+z); w = Breite, l = Länge entlang z"""
    with k.at(p, ry): sock and fs(k, (0, 0, 0), w + .14, sock, l + .12, 0x969ca3, n=int((w + l) * 2.2)); bh(k, (0, sock, 0), w, h, l, m=m); fd(k, (0, sock + h - .06, 0), w + 2 * ov, l + .5, rh, n=n, ins=.2, **kw); door and dr2(k, (0, sock - .04, l / 2 + .02), min(.46, w * .34), min(.64, h + .12))
def pup2(k, p, ry=0):
    """Übungspfahl mit Fellwams, Rundschild und Helm"""
    with k.at(p, ry): k.rod(BLK, (0, 0, 0), (0, .62, 0), .05, 5); lat(k, [(.15, .2), (.13, .52)], T, 7, m='t', cap=False); lat(k, [(.15, .5), (.06, .62)], FUR, 7); lat(k, [(.1, .6), (.1, .7), (0, .84)], [0xd9c49a, STEEL], 6); k.rod(BLK, (-.26, .48, 0), (.24, .48, 0), .03, 4); rs(k, (-.24, .46, .06), .15); axe(k, (.24, .3, .04), 0, 0, .45)
def b2_barracks_0(k):                                                   # Langhaus mit Holmgang-Kreis
    gnd(k, 4.35, 4.35, G2, stc=0x9aa0a6); hrh(k, (0, 0, -1.35), 1.25, .5, 3.2, 1.35, PI / 2, n=12, cl=((-.75, .6, .74), (.75, .6, .74)), door=False, dr=.9, back=2); dr2(k, (0, .1, -.7), .5, .62); fd(k, (0, .72, -.62), 1.0, .55, .7, n=3, dr=.7, ins=.12, back=False); [wn2(k, (x, .3, -.7)) for x in (-1.2, 1.2)]; [rs(k, (x, .42, -.68), .16) for x in (-.8, .8)]
    c = (.1, 0, .95); lat(k, [(1.12, .0), (1.1, .07)], 0xb7aa8a, 14, c, cap=0xc4b491); [(k.rod(BLK, (c[0] + math.sin(a) * 1.12, 0, c[2] + math.cos(a) * 1.12), (c[0] + math.sin(a) * 1.12, .42, c[2] + math.cos(a) * 1.12), .05, 5), i != 0 and k.rod(ROPE, (c[0] + math.sin(a) * 1.12, .36, c[2] + math.cos(a) * 1.12), (c[0] + math.sin(b) * 1.12, .36, c[2] + math.cos(b) * 1.12), .016, 3)) for i, (a, b) in enumerate([((i + .5) / 9 * TAU, (i + 1.5) / 9 * TAU) for i in range(9)])]; pup2(k, (-.35, .06, .85), .3); pup2(k, (.6, .06, 1.1), -.4); pup2(k, (.15, .06, .4), 0)
    stand_(k, (-1.7, 0, .35), PI / 2 - .3, .9, 'axe', 5, BLK); stand_(k, (1.75, 0, .6), -PI / 2 + .25, .9, 'spear', 5, BLK); glu2(k, (-1.5, 0, 1.4)); tan2(k, (1.75, 0, 1.6), .8); holz2(k, (1.85, 0, -.35), PI / 2, .6, 2, 3); [mast(k, (x, 0, z), 1.95, .78, .5, knob=BONE) for x, z in ((-2.0, 1.0), (1.35, 1.75))]; sno(k, (-1.1, 1.95, .4, .12), (-2.0, -.4, .12, .4), (.9, -.45, .35, .12)); k.mark('spots', (.1, .07, 1.0), PI); k.mark('smoke', (-.4, 2.0, -1.35))
def b2_barracks_1(k):                                                   # Kriegerhalle: zwei gekreuzte Langhäuser, Schildwand, Wachturm
    gnd(k, 4.45, 4.45, G2, stc=0x9aa0a6); hrh(k, (0, 0, -1.4), 1.3, .6, 3.4, 1.35, PI / 2, n=12, band=lambda j: j in (2, 9), door=False, dr=.9, back=2); hrh(k, (0, 0, -.95), 1.45, .75, 1.7, 1.75, 0, n=7, cl=((.0, .85, .76),), dr=1.25); rs(k, (0, 1.42, .16), .25); [wn2(k, (x, .34, -.7)) for x in (-1.25, 1.25)]; [rs(k, (x * e, .44, -.68), .15) for x in (.95, 1.55) for e in (1, -1)]; [drk(k, (e * .52, .9, .12), .6, 0 if e > 0 else PI) for e in (1, -1)]
    x, z = 1.6, -.2; fs(k, (x, 0, z), .95, .3, .95, 0x969ca3, n=8); bh(k, (x, .28, z), .85, 1.25, .85, m=6); bx(k, BLK2, (x, 1.5, z), (1.05, .08, 1.05)); bh(k, (x, 1.56, z), 1.0, .26, 1.0, m=2, ends=False); [k.rod(BLK, (x + a * .4, 1.56, z + b * .4), (x + a * .4, 2.15, z + b * .4), .045, 4) for a in (1, -1) for b in (1, -1)]; fd(k, (x, 2.05, z), 1.3, 1.2, .95, n=5, cl=((0, .5, .7),), dr=.7, gab=None, back=False); [rs(k, (x + q, 1.7, z + .52), .13) for q in (-.28, .28)]; hang(k, (x, 1.45, z + .46), .42, .75)
    c = (-.35, 0, 1.35); lat(k, [(.86, .0), (.84, .07)], 0xb7aa8a, 12, c, cap=0xc4b491); [runo(k, (c[0] + math.sin(a) * .95, 0, c[2] + math.cos(a) * .72), .34, a, .22) for a in (1.6, -1.6)]; pup2(k, (-.75, .06, 1.25), .3); pup2(k, (.1, .06, 1.4), -.4); stand_(k, (-1.8, 0, .55), PI / 2 - .3, .9, 'axe', 5, BLK); stand_(k, (1.75, 0, .95), -PI / 2 + .3, .85, 'spear', 5, BLK); glu2(k, (.95, 0, .75)); glu2(k, (-.95, 0, .35)); [mast(k, (x, 0, z), 1.95, .78, .5, knob=BONE) for x, z in ((-2.0, 1.35), (1.3, 1.8))]; tan2(k, (1.85, 0, 1.75), .7); sno(k, (-1.3, 2.0, .4, .12)); k.mark('spots', (-.3, .07, 1.35), PI); k.mark('smoke', (-.9, 2.1, -1.4))
# ---------- Schießplatz
def ziel2(k, p, ry=0, s=1.):
    """Baumscheibe mit Ringen auf Dreibein"""
    with k.at(p, ry, s):
        [k.beam(BLK, (e * .3, 0, .02), (e * .12, .82, -.12), .055, .055, 0) for e in (1, -1)]; k.beam(BLK, (0, 0, -.4), (0, .7, -.12), .055, .055, 0)
        with k.at((0, .47, 0), 0, 1, -.2): rng(k, BARK, (0, 0, -.04), .37, .1, 11); disc(k, CUT, (0, 0, .066), .35, 11); rings(k, .33, .074); arrows(k, ((.06, .03), (-.1, .08)))
def eber(k, p, ry=0, s=1.):
    """Eberattrappe aus Stroh und Fell"""
    with k.at(p, ry, s): k.blob(0x6f5038, (0, .34, 0), (.17, .19, .34), 1, .04); k.blob(0x7d5c42, (0, .34, .34), (.12, .13, .17), 0, 0); k.cone(0xb98a70, (0, .3, .47), .06, .08, 6, (PI / 2, 0, 0)); [k.cone(BONE, (e * .07, .28, .44), .025, .12, 4, (.3, 0, -e * .4)) for e in (1, -1)]; [k.cone(0x5a3f2c, (e * .08, .44, .3), .04, .1, 3) for e in (1, -1)]; [k.rod(0x5a3f2c, (x, 0, z), (x, .25, z), .035, 4) for x in (.09, -.09) for z in (.18, -.2)]; k.add([(-.02, .5, .2), (.02, .5, .2), (.02, .5, -.28), (-.02, .5, -.28), (0, .6, .05)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], 0x33241b)
def b2_range_0(k):                                                      # Jägerlichtung: Baumscheiben, Eber auf Kufen, Unterstand
    gnd(k, 4.35, 4.35, 0x98a084, stc=0x9aa0a6); fd(k, (-1.3, .06, -1.15), 1.7, 1.6, 1.6, n=7, cl=((0, .6, .74),), dr=.75); dr2(k, (-1.3, .04, -.5), .4, .62); [ziel2(k, (x, 0, z), r, 1.1) for x, z, r in ((.05, -1.55, .1), (.95, -1.4, 0), (1.75, -1.55, -.15))]; stp(k, (.95, 0, -2.0), 3, 4, 2.2, .1); bx(k, SCHN, (.95, .52, -2.0), (2.1, .06, .42)); eber(k, (1.0, .07, -.35), PI / 2 + .25, 1.1); [k.beam(BLK2, (.55, .04, -.35 + e * .14), (1.5, .04, -.45 + e * .14), .05, .06, 0) for e in (1, -1)]
    k.rod(BLK, (-.45, .3, 1.25), (1.65, .3, 1.25), .07, 6); [k.beam(BLK, (x, 0, 1.25 + e * .16), (x, .42, 1.25 - e * .05), .06, .06, 0) for x in (-.3, 1.5) for e in (1, -1)]; [koech2(k, (x, 0, 1.62)) for x in (-.1, .6, 1.3)]; stand_(k, (-1.3, 0, .55), .1, 1.0, 'bow', 4, BLK); fell(k, (-.95, 0, 1.2), .55, .7, .4); [rs(k, (x, .36, 1.34), .15) for x in (.25, .95)]; [mast(k, (x, 0, z), 1.95, .78, .5, knob=BONE) for x, z in ((-2.0, .4), (2.05, .2))]; tan2(k, (-1.8, 0, 1.4), .95); tan2(k, (2.0, 0, -.8), .75); tan2(k, (-1.35, 0, 1.85), .6); sno(k, (1.6, 1.95, .35, .12), (-.3, -.6, .3, .2), (-2.0, -1.4, .12, .4)); k.mark('spots', (.6, 0, .6), PI); k.mark('smoke', (-1.3, 1.7, -1.5))
def koech2(k, p, s=1.):
    with k.at(p, 0, s): lat(k, [(.11, 0), (.13, .34)], FUR, 6, cap=0x3a2418); [(k.rod(WOOD, (a, .2, b), (a * 1.8, .56, b * 1.8), .013, 3), k.cone(c, (a * 1.6, .5, b * 1.6), .045, .12, 3)) for a, b, c in ((.05, .02, 0xf6f1e4), (-.05, .03, 0xc8402e), (0, -.05, 0xf6f1e4))]
def geweih(k, p, s=1., ry=0):
    """Hirschgeweih als Giebelschmuck"""
    with k.at(p, ry, s): [(k.rod(BONE, (e * .03, 0, 0), (e * .22, .2, .04), .028, 4), k.rod(BONE, (e * .22, .2, .04), (e * .26, .48, 0), .022, 4, .3), k.rod(BONE, (e * .13, .12, .02), (e * .1, .34, .06), .018, 3, .3), k.rod(BONE, (e * .23, .26, .03), (e * .4, .38, .06), .016, 3, .3)) for e in (1, -1)]
def b2_range_1(k):                                                      # Jagdhalle: Geweihgiebel, Schießbühne, vier Scheiben
    gnd(k, 4.45, 4.45, 0x98a084, stc=0x9aa0a6); hrh(k, (-1.15, 0, -1.0), 1.4, .65, 1.9, 1.75, 0, n=8, cl=((-.1, .8, .76),), dr=0); geweih(k, (-1.15, 2.45, .28), 1.35); geweih(k, (-1.15, 1.35, .05), .8); [fell(k, (-1.15 + e * .74, .42, -.95), .3, .42, e * PI / 2, HIDE, PI / 2) for e in (1, -1)]; [ziel2(k, (x, 0, z), r, 1.1) for x, z, r in ((.25, -1.6, .1), (1.1, -1.45, 0), (1.85, -1.6, -.15))]; stp(k, (1.05, 0, -2.05), 3, 4, 2.1, .1); bx(k, SCHN, (1.05, .52, -2.05), (2.0, .06, .42)); eber(k, (1.55, 0, -.45), PI / 2 + .35, 1.15); ziel2(k, (.55, 0, -.55), .2, .9)
    bx(k, 0xa58560, (.55, .38, 1.35), (2.3, .07, .9)); [bx(k, BLK2, (x, 0, z), (.12, .4, .12)) for x in (-.5, .55, 1.6) for z in (1.0, 1.72)]; k.rod(BLK, (-.6, .72, .93), (1.7, .72, .93), .055, 5); [k.rod(BLK, (x, .42, .93), (x, .74, .93), .05, 5) for x in (-.55, .2, .95, 1.65)]; [rs(k, (x, .58, 1.0), .14) for x in (-.18, .57, 1.3)]; [bx(k, BLK2, (-.78 - i * .18, .0, 1.35), (.18, .3 - i * .12, .6)) for i in range(2)]; [koech2(k, (x, .45, 1.55)) for x in (-.2, 1.2)]; [k.add([(-.6 + i * .46, .37, 1.81), (-.2 + i * .46, .37, 1.81), (-.4 + i * .46, .14, 1.84)], [(1, 0, 2)], T, 't') for i in range(5)]
    stand_(k, (-1.55, 0, .75), .1, .9, 'bow', 5, BLK); rack2(k, (-1.6, 0, 1.55), .2, .7, .7, 3, FUR); [mast(k, (x, 0, z), 1.95, .78, .5, knob=BONE) for x, z in ((-2.05, .6), (2.05, .6))]; tan2(k, (1.95, 0, 1.75), .75); tan2(k, (-2.0, 0, 1.95), .5); sno(k, (-.6, 2.05, .35, .1), (-.2, .4, .3, .15)); glu2(k, (-.95, 0, 1.35)); k.mark('spots', (.5, .45, 1.35), PI); k.mark('smoke', (-1.15, 2.5, -1.4))
# ---------- Reiterhof
GRAS = (0x7f9a4e, 0x93a65c)
def b2_stable_0(k):                                                     # Grasdachstall mit zottigen Ponys
    gnd(k, 4.4, 4.4, G2, stc=0x9aa0a6); z = -1.35; bx(k, BLK2, (0, 0, z - .52), (3.7, .95, .12)); [bx(k, BLK, (x, 0, z), (.12, .95, 1.0)) for x in (-1.85, 1.85)]; [bx(k, BLK2, (x, 0, z), (.08, .7, 1.0)) for x in (-.62, .62)]; [k.rod(BLK, (x, 0, z + .58), (x, 1.0, z + .58), .075, 6) for x in (-1.85, -.62, .62, 1.85)]; fd(k, (0, .95, z), 1.9, 4.1, .85, PI / 2, n=13, band=lambda j: j in (2, 3, 9, 10), c=GRAS, dr=.8, back=2, sn=(.12, .3)); [bx(k, STRAW, (x, 0, z + .05), (1.1, .07, .9)) for x in (-1.22, 0, 1.22)]
    [roskopf(k, (x, .52, z + .62), c, 1.1) for x, c in ((-1.4, 0xb98a5a), (1.1, 0x6a5040))]; [bx(k, BLK, (x, .3, z + .6), (1.1, .09, .07)) for x in (-1.22, 0, 1.22)]; nag(k, (-.7, 0, .45), .9, 0xb98a5a, 1.1, kind='pony', mane=0xeadcb8); nag(k, (.35, 0, 1.3), -2.0, 0x6a5040, 1.1, kind='pony'); nag(k, (1.25, 0, .35), 2.5, 0xd8d0c0, 1.05, kind='pony', mane=0xf0e8d8)
    P = [(-2.0, -.6), (-2.0, 2.0), (-.45, 2.05)]; [rail(k, a, b, BLK, .42) for a, b in zip(P, P[1:])]; rail(k, (.85, 2.05), (2.0, 2.0), BLK, .42); rail(k, (2.0, 2.0), (2.0, -.6), BLK, .42); [drk(k, (x, .4, 2.05), .55, 0 if x > 0 else PI) for x in (-.45, .85)]; trough(k, (-1.6, 0, .9), PI / 2, .9, BLK); haystack(k, (1.55, 0, 1.45), .55); [mast(k, (e * 2.0, 0, -.5), 1.95, .78, .5, knob=BONE) for e in (1, -1)]; sno(k, (-1.4, 1.8, .3, .14), (1.2, 1.0, .18, .12), (0, -.45, .4, .12)); k.mark('spots', (.2, 0, .8), PI)
def b2_stable_1(k):                                                     # Bootshalle für Rosse mit geschwungenem First, Schlitten
    gnd(k, 4.45, 4.45, G2, stc=0x9aa0a6); z = -1.3; fs(k, (0, 0, z), 3.6, .2, 1.4, 0x969ca3, n=14); bx(k, BLK2, (0, .18, z - .05), (3.4, .75, 1.15)); X = [-1.25, -.42, .42, 1.25]; boxen(k, (0, .16, z + .54), 4, 3.35, .68, (0xb98a5a, None, 0x3f2c22, 0xd8d0c0), 0x8c6a46, BLK, sp=.14); [k.rod(BLK, (-1.67 + i * .835, .1, z + .68), (-1.67 + i * .835, .98, z + .68), .07, 6) for i in range(5)]; fd(k, (0, .9, z), 2.0, 4.0, 1.3, PI / 2, n=14, band=lambda j: j in (3, 10), boat=.2, dr=1.15, back=2, cl=((0, .8, .74),))
    [rs(k, (-1.67 + i * .835, .72, z + .78), .13) for i in range(5)]; nag(k, (-.75, 0, .4), .9, 0xb98a5a, 1.1, kind='pony', mane=0xeadcb8); nag(k, (.35, 0, 1.2), -2.0, 0x3f2c22, 1.1, kind='pony'); nag(k, (1.35, 0, .3), 2.5, 0xd8d0c0, 1.08, kind='pony', mane=0xf0e8d8); schlit(k, (-1.25, 0, 1.45), .5); P = [(2.05, -.4), (2.05, 2.05), (.6, 2.1)]; [rail(k, a, b, BLK, .42) for a, b in zip(P, P[1:])]; drk(k, (.6, .4, 2.1), .6, PI); trough(k, (1.75, 0, 1.1), PI / 2, .85, BLK); holz2(k, (-1.9, 0, .1), PI / 2, .7, 2, 3); haystack(k, (1.35, 0, 1.7), .5)
    [mast(k, (x, 0, z_), 1.95, .78, .5, knob=BONE) for x, z_ in ((-2.05, .75), (2.05, -.35))]; glu2(k, (-.25, 0, 2.0)); runo(k, (-2.0, 0, 1.95), .55, .4, .32); sno(k, (-.6, 1.95, .2, .12), (-1.6, -.2, .15, .1), (.9, -.3, .4, .12)); k.mark('spots', (.3, 0, .85), PI); k.mark('smoke', (1.0, 2.2, -1.3))
def schlit(k, p, ry=0, s=1.):
    """Hornschlitten mit Säcken unter Tuch"""
    with k.at(p, ry, s): [(k.beam(BLK, (e * .24, .06, -.5), (e * .24, .06, .42), .05, .07, 0), k.beam(BLK, (e * .24, .06, .42), (e * .24, .36, .66), .05, .07, 0)) for e in (1, -1)]; bx(k, 0xa58560, (0, .16, -.06), (.6, .05, .9)); [bx(k, BLK2, (0, .08, z), (.54, .1, .06)) for z in (-.35, .25)]; k.ball(FUR, (0, .28, -.1), (.26, .15, .34), 0, .08); k.add([(-.3, .24, .15), (.3, .24, .15), (.14, .45, .1), (-.14, .45, .1), (-.14, .45, -.28), (.14, .45, -.28), (.3, .24, -.36), (-.3, .24, -.36)], [(0, 1, 2, 3), (3, 2, 5, 4), (4, 5, 6, 7), (1, 6, 5, 2), (7, 0, 3, 4)], T, 't', jit=.03)
# ---------- Markt
def stall2(k, p, w=1.2, ry=0, art=0):
    """Händlerstand: Stammtresen mit Fellen (0), Fisch (1) oder Bernstein und Krügen (2), Bretterdach mit Tuch"""
    with k.at(p, ry):
        [k.rod(BLK, (e * w * .46, 0, z), (e * w * .46, 1.0, z), .05, 5) for e in (1, -1) for z in (-.46, .16)]; fd(k, (0, .86, -.14), 1.0, w + .16, .5, PI / 2, n=5, dr=0, back=True, cl=((0, w * .62, .86),), gab=None, sn=(.1, .22)); bh(k, (0, 0, .3), w * .9, .34, .34, m=2); bx(k, 0xa58560, (0, .34, .36), (w * .98, .05, .48))
        if art == 0: [fell(k, (x, .36, .4), .3, .38, r, c) for x, r, c in ((-w * .3, .2, 0x8a5a38), (0, -.1, 0xd8d0c4), (w * .3, .3, 0x5f4a3c))]
        elif art == 1: [k.add([(x, .42, .58), (x + .07, .42, .42), (x, .42, .26), (x - .07, .42, .42), (x + .05, .42, .18), (x - .05, .42, .18), (x, .47, .42)], [(0, 1, 6), (1, 2, 6), (2, 3, 6), (3, 0, 6), (2, 4, 5)], mix(0x9fb4c0, 0xd88a6a, k.R()), jit=.05) for x in [-w * .38 + i * w * .152 for i in range(6)]]
        else: [jug(k, (x, .39, .38), .9, c) for x, c in ((-w * .32, 0x7d838c), (-w * .14, 0x9c4b31))]; [k.ball(0xf0a030, (w * .1 + i * .11, .42, .4 + (i % 2) * .08), .06, 0, .2) for i in range(4)]
def b2_market_0(k):                                                     # Tauschplatz: Felle, Stockfisch, Bernstein rund um den Runenpfahl
    gnd(k, 4.35, 4.35, G2, stc=0x9aa0a6); fd(k, (0, .06, -1.35), 1.9, 1.35, 1.7, n=6, cl=((0, .6, .74),), dr=.9); dr2(k, (0, .04, -.82), .46, .66); stall2(k, (-1.4, 0, -.35), 1.25, .35, 0); stall2(k, (1.4, 0, -.35), 1.25, -.35, 1); stall2(k, (-1.15, 0, 1.35), 1.25, .1, 2); rack2(k, (1.55, 0, 1.0), -.4, .95, .8, 4); rack2(k, (1.3, 0, 1.65), -.2, .8, .7, 3)
    lat(k, [(.36, 0), (.33, .14)], 0x969ca3, 8, (.25, 0, .75), cap=0xa3a9b0); k.rod(BLK, (.25, .1, .75), (.25, 1.35, .75), .1, 6); [drk(k, (.25, 1.28, .75), .8, r) for r in (0, PI)]; lat(k, [(.12, .75), (.12, .95)], T, 6, (.25, 0, .75), m='t'); schlit(k, (.25, 0, 1.7), -1.2, .9); [bar(k, p, 1.1, WOOD2) for p in ((-.25, 0, -.2), (-2.0, 0, .55))]; [sck(k, p, 1.2) for p in ((.65, 0, -.45), (.85, 0, -.2))]; [mast(k, (e * 1.15, 0, -1.2), 1.9, .78, .5, knob=BONE) for e in (1, -1)]; tan2(k, (-1.8, 0, -1.6), .8); tan2(k, (1.85, 0, -1.6), .7); sno(k, (-.2, 2.0, .3, .12), (1.95, .4, .12, .25)); k.mark('spots', (.2, 0, .3), PI); k.mark('smoke', (0, 1.8, -1.7))
def b2_market_1(k):                                                     # Drachenhalle: offene Säulenhalle mit Mittelschiff, Stände davor
    gnd(k, 4.45, 4.45, G2, stc=0x9aa0a6); z = -1.15; fs(k, (0, 0, z), 3.9, .16, 1.9, 0x969ca3, n=16); bx(k, 0xa58560, (0, .15, z), (3.8, .03, 1.8)); [lat(k, [(.11, .16), (.08, .22), (.08, .78), (.12, .9)], [0xa87546, BLK, 0xa87546], 6, (x, 0, z + .78)) for x in (-1.75, -1.05, 1.05, 1.75)]; bx(k, BLK2, (0, .16, z - .8), (3.7, .75, .1)); fd(k, (0, .85, z), 2.2, 4.1, .95, PI / 2, n=13, band=lambda j: j in (1, 2, 10, 11), dr=1.0, back=2); fd(k, (0, .9, z + .2), 2.0, 2.0, 1.8, n=8, cl=((.05, .9, .74),), dr=1.4, ins=.2, gab=0x8c6a46); [k.rod(BLK, (e * .62, .1, z + 1.12), (e * .62, 1.05, z + 1.12), .085, 6) for e in (1, -1)]; dr2(k, (0, .14, z + 1.0), .62, .72); rs(k, (0, 1.4, z + 1.06), .24)
    [(bh(k, (x, .16, z + .55), .62, .32, .25, m=2, ends=False), fell(k, (x, .46, z + .55), .4, .3, .1, c)) for x, c in ((-1.4, 0xd8d0c4), (1.4, 0x8a5a38))]; [k.add([(x, .9, z + .82), (x + .09, .7, z + .82), (x, .45, z + .82), (x - .09, .7, z + .82)], [(0, 3, 2, 1)], c, jit=.05) for x, c in ((-1.4, 0x9fb4c0), (1.4, 0xc8a27a))]
    stall2(k, (-1.45, 0, .85), 1.2, .3, 0); stall2(k, (1.45, 0, .85), 1.2, -.3, 1); rack2(k, (-1.6, 0, 1.8), .1, .8, .72, 4); bar(k, (1.7, 0, 1.75), 1.15, WOOD2); bar(k, (2.0, 0, 1.6), 1.0, WOOD2); schlit(k, (.55, 0, 1.6), -1.0, .85); runo(k, (-.35, 0, 1.3), .8, .1, .42); glu2(k, (-.75, 0, .2)); glu2(k, (.75, 0, .2)); [mast(k, (e * 2.05, 0, -.05), 1.95, .78, .5, knob=BONE) for e in (1, -1)]; sno(k, (-.6, 2.05, .35, .1), (1.3, 2.05, .2, .1), (.2, .6, .3, .14)); k.mark('spots', (.1, 0, .9), PI); k.mark('smoke', (1.2, 2.0, -1.2))
# ---------- Heilerhaus
def quell(k, p, r=.7, n=11):
    """Heiße Quelle mit Steinkranz, leuchtet mintgrün und dampft"""
    with k.at(p): lat(k, [(r, .03), (r * .6, .07)], [0x4fb59a], 12, cap=False, m='v'); disc_(k, 0x35b890, (0, .075, 0), r * .62); [k.rock(mix(0x8d949c, 0xa8aeb4, k.R()), (math.sin(a) * r, -.02, math.cos(a) * r), (k.R(.12, .2), k.R(.12, .26), k.R(.12, .18)), 7) for a in [i / n * TAU for i in range(n)]]; k.mark('smoke', (0, .2, 0))
def disc_(k, c, p, r, n=12, m='g'): x, y, z = p; k.add([(x + math.sin(i / n * TAU) * r, y, z + math.cos(i / n * TAU) * r) for i in range(n)], [tuple(range(n))], c, m, jit=.02)
def b2_temple_0(k):                                                     # Heilquelle mit Schwitzhütte und Kräutertrocknung
    gnd(k, 4.3, 4.3, 0x98a08c, stc=0x9aa0a6); hrh(k, (-.95, 0, -1.15), 1.4, .5, 1.5, 1.45, 0, n=7, cl=((0, .75, .76),), dr=.9, c=GRAS); heil(k, (-.95, 1.2, -.36), .19); quell(k, (.75, 0, .5), .85); [bx(k, 0xa58560, (.75 + x, .1, 1.45), (.28, .06, .5)) for x in (-.3, 0, .3)]; runo(k, (1.55, 0, -.55), .95, -.2, .46, 0x9af0cc); runo(k, (.75, 0, -.75), .7, .0, .38, 0x9af0cc); runo(k, (-.35, 0, .25), .55, .4, .32, 0x9af0cc)
    with k.at((-1.45, 0, .85), .3): [k.beam(BLK, (e * .5, 0, q * .16), (e * .5, .8, -q * .03), .05, .05, 0) for e in (1, -1) for q in (1, -1)]; k.rod(BLK, (-.58, .78, 0), (.58, .78, 0), .03, 4); [lat(k, [(.02, .74), (.09, .5), (.02, .42)], c, 5, (-.4 + i * .2, 0, 0)) for i, c in enumerate((0x7fae4a, 0x8e6bd8, 0x5f9440, 0xd9c24a, 0x7fae4a))]
    kessel(k, (-.55, 0, 1.45), 1.2, IRON); beet(k, (-1.5, 0, 1.7), .85, .36, 4, .1); fell(k, (1.6, 0, 1.55), .55, .7, -.3, 0xd8d0c4); [mast(k, (x, 0, z), 1.8, .74, .48, knob=BONE) for x, z in ((-1.95, .1), (1.95, .6))]; tan2(k, (1.75, 0, -1.4), .95); tan2(k, (.55, 0, -1.75), .8); tan2(k, (-1.95, 0, -1.75), .6); sno(k, (-.1, 1.95, .35, .12), (1.2, -1.85, .3, .15), (-1.95, 1.2, .1, .25)); k.mark('spots', (.1, 0, 1.2), PI)
def b2_temple_1(k):                                                     # Heilerhalle: dreifach gestaffeltes Stabhaus, Quelle, Runenkreis
    gnd(k, 4.45, 4.45, 0x98a08c, stc=0x9aa0a6); z = -.85; fs(k, (0, 0, z), 3.0, .26, 2.3, 0x969ca3, n=22); bh(k, (0, .24, z), 2.7, .55, 2.0, m=3); ring2(k, (0, .78, z), 2.7, 2.0, 1.75, 1.35, .5, SCH2, .26, 2, .32, band=lambda u, r, i: i != 2 and abs(abs(u - .5) - .27) < .08); bh(k, (0, 1.22, z), 1.7, .5, 1.3, m=3, c=0x8c6a46); ring2(k, (0, 1.7, z), 1.7, 1.3, 1.0, .85, .4, SCH2, .2, 1, .32); bh(k, (0, 2.05, z), .95, .42, .8, m=2, c=0x8c6a46); fd(k, (0, 2.42, z), 1.4, 1.25, 1.2, n=6, cl=((0, .55, .72),), dr=1.05, ins=.16)
    bh(k, (0, .2, z + 1.25), 1.0, .6, .6, m=3); fd(k, (0, .74, z + 1.25), 1.45, .95, 1.1, n=4, dr=.95, ins=.14, back=False, cl=((.05, .6, .72),)); dr2(k, (0, .18, z + 1.57), .44, .62, 0, 0x2f7a68); heil(k, (0, 1.12, z + 1.6), .17); [wn2(k, (e * .95, .42, z + 1.0), 0, .24, .28, 0x9ae8cc) for e in (1, -1)]; [wn2(k, (x, 1.34, z + .66), 0, .2, .24, 0x9ae8cc) for x in (-.55, 0, .55)]; wn2(k, (0, 2.12, z + .42), 0, .3, .24, 0x9ae8cc); [bx(k, 0xa3a9b0, (0, 0, z + 1.72 + i * .17), (.8, .2 - i * .09, .2)) for i in range(2)]
    quell(k, (-1.35, 0, 1.3), .55, 9); [runo(k, (x, 0, z_), h, r, .36, 0x9af0cc) for x, z_, h, r in ((1.0, 1.75, .7, -.2), (1.7, 1.35, .85, -.4), (-.6, 1.85, .5, .2))]; beet(k, (1.45, 0, .75), .95, .4, 4, -.1); glu2(k, (.6, 0, 1.25)); tan2(k, (-1.95, 0, .35), .75); tan2(k, (1.95, 0, .2), .65); [mast(k, (e * 2.0, 0, 1.9 if e < 0 else 1.95), 1.6, .7, .45, knob=BONE) for e in (1, -1)]; sno(k, (-1.0, 2.1, .3, .08), (1.4, 2.1, .25, .08)); k.mark('spots', (0, 0, 1.7), PI); k.mark('smoke', (0, 3.5, z - .3))
# ---------- Belagerungswerk, Speicher, Holzplatz, Grube
def b2_siege_0(k):                                                      # Rammenbau: Drachenramme auf Rädern, Dach zur Hälfte gedeckt
    gnd(k, 4.45, 4.45, 0x948f82, stc=0x9aa0a6); fd(k, (-1.25, .06, -1.4), 1.6, 1.5, 1.6, n=6, cl=((0, .6, .74),), dr=.8); dr2(k, (-1.25, .04, -.78), .42, .64); holz2(k, (.35, 0, -1.95), 0, 1.5, 3, 5, .1)
    with k.at((.45, 0, .25), .12):
        [k.beam(BLK, (e * .55, .34, -1.0), (e * .55, .34, 1.0), .12, .12, 0) for e in (1, -1)]; [k.beam(BLK2, (-.6, .34, z), (.6, .34, z), .1, .1, 0) for z in (-.8, 0, .8)]; [rad(k, (e * .72, .27, z), .27, 0, 0, BLK2, .09, CUT) for e in (1, -1) for z in (-.62, .62)]; [k.beam(BLK, (e * .55, .38, z), (e * .02, 1.5, z), .09, .09, 0) for e in (1, -1) for z in (-.9, 0, .9)]; k.rod(BLK, (0, 1.5, -1.05), (0, 1.5, 1.05), .07, 6)
        k.rod(0x8a5f3c, (0, .78, -1.15), (0, .78, 1.1), .15, 8); [lat(k, [(.165, 0), (.165, .08)], IRON, 8, (0, .78, z), rx=PI / 2) for z in (-.8, .0, .9)]; [k.rod(ROPE, (0, 1.48, z), (0, .9, z), .022, 4) for z in (-.6, .6)]
        with k.at((0, .78, 1.1)): k.box(STEEL, (0, -.13, .14), (.26, .26, .34), b=.04); k.box(STEEL, (0, -.02, .4), (.2, .12, .26), (.15, 0, 0), b=0); k.box(STEEL, (0, -.15, .36), (.16, .07, .22), (-.2, 0, 0), b=0); [k.cone(GOLD, (e * .1, .12, .1), .045, .26, 4, (-.9, 0, -e * .3)) for e in (1, -1)]; [k.ball(EMBER, (e * .11, .07, .28), .035, 0, 0, m='g') for e in (1, -1)]
        for s in (1, -1):
            for j in range(8):
                if s > 0 and j > 2 or s < 0 and j == 5: continue
                z0 = -1.05 + j * .26; q = lambda f, o: (s * (f * .62 + o * .9), 1.52 - f * 1.22 + o * .45); (a, b), (c, d) = q(.02, .07 + .02 * (j % 2)), q(.9 + k.R(-.03, .04), .07 + .02 * (j % 2)); V = [(c, d, z0 + .24), (c, d, z0), (a, b, z0), (a, b, z0 + .24)]; own = j in (1, 2, 6); k.add(V, [(0, 1, 2, 3), (3, 2, 1, 0)] if s > 0 else [(3, 2, 1, 0), (0, 1, 2, 3)], T if own else mix(BRE[0], BRE[1], k.R()), 't' if own else 'v', jit=.05)
    brt(k, (-1.5, 0, .55), 4, .5, 1.1, .15, 0x9a7a58, BLK2); table(k, (-1.4, 0, 1.45), .9, .4, .38); axe(k, (-1.6, .4, 1.45), .4, -1.45, .5); [k.rod(BLK2, (-1.35 + i * .12, .41, 1.32), (-1.3 + i * .12, .41, 1.6), .02, 4) for i in range(3)]; rad(k, (1.75, .27, -.9), .27, .5, .22, BLK2, .09, CUT); glu2(k, (1.7, 0, 1.5)); bar(k, (1.9, 0, .6), 1.1, WOOD2); lat(k, [(.17, 0), (.15, .12), (.06, .12), (.06, .03)], ROPE, 8, (-.75, 0, 1.75)); [mast(k, (x, 0, z), 1.95, .78, .5, knob=BONE) for x, z in ((-2.05, .1), (2.0, -1.4))]; tan2(k, (1.85, 0, -1.9), .65); sno(k, (.5, 2.0, .4, .12), (-2.0, 1.0, .12, .3), (1.6, -.3, .15, .12)); k.mark('spots', (-.5, 0, 1.2), PI); k.mark('smoke', (-1.25, 1.7, -1.7))
def b2_store_0(k):                                                      # Stabbur: Vorratshaus auf Pfosten, Stockfisch, Fässer
    gnd(k, 4.35, 2.85, G2, stc=0x9aa0a6); x0, z = -.55, -.4; [(bx(k, 0x969ca3, (x0 + a * .78, 0, z + b * .42), (.28, .12, .28)), k.rod(BLK, (x0 + a * .78, .1, z + b * .42), (x0 + a * .78, .36, z + b * .42), .09, 6), lat(k, [(.2, .34), (.2, .4)], 0x969ca3, 7, (x0 + a * .78, 0, z + b * .42))) for a in (1, 0, -1) for b in (1, -1)]; bx(k, BLK2, (x0, .4, z), (2.1, .09, 1.3)); bh(k, (x0, .48, z), 1.75, .32, 1.0, m=2); bx(k, BLK2, (x0, .8, z), (2.1, .08, 1.35)); bh(k, (x0, .87, z), 1.95, .4, 1.2, m=2, c=0x8c6a46, ends=False)
    fd(k, (x0, 1.22, z), 1.75, 2.55, 1.0, PI / 2, n=9, band=lambda j: j in (3, 5), dr=.85, cl=()); dr2(k, (x0, .5, z + .53), .38, .4); ladder(k, (x0, .0, .75), (x0, .52, .2)); [rs(k, (x0 + x, 1.06, z + .65), .14) for x in (-.65, .65)]; hang(k, (x0, 1.2, z + .68), .4, .42); rack2(k, (1.35, 0, .0), -.15, .95, .85, 5); rack2(k, (1.5, 0, .6), -.1, .85, .75, 4); bar(k, (.95, 0, 1.0), 1.2, WOOD2)
    [sck(k, p, 1.2) for p in ((-1.75, 0, .75), (-1.45, 0, .95))]; tan2(k, (1.75, 0, -1.0), .7); mast(k, (-2.0, 0, .35), 1.75, .7, .45, knob=BONE); sno(k, (.4, 1.2, .3, .1)); k.mark('spots', (.3, 0, .9), PI)
def b2_wood_0(k):                                                       # Holzplatz: Stammstapel, Hackklotz, Schlitten, offenes Schutzdach
    gnd(k, 4.35, 2.85, 0x98a084, stc=0x9aa0a6); stp(k, (.95, 0, -.75), 4, 5, 2.0, .12); bx(k, SCHN, (.95, .84, -.75), (1.9, .07, .48)); [bx(k, BLK2, (x, 0, -.05), (.1, .7, .1)) for x in (.2, 1.7)]; x, z = -1.3, -.6; [k.rod(BLK, (x + a * .62, 0, z + b * .5), (x + a * .62, .8, z + b * .5), .065, 5) for a in (1, -1) for b in (1, -1)]; fd(k, (x, .7, z), 1.75, 1.45, 1.1, n=6, cl=((0, .6, .74),), dr=.75, gab=None); stp(k, (x, 0, z - .1), 4, 5, .8, .07, PI / 2)
    lat(k, [(.24, 0), (.2, .28)], BARK, 8, (-.3, 0, .45), cap=CUT); axe(k, (-.34, .24, .45), .6, .5, .62); [lg(k, (x_, 0, z_), .4, .06, r, BARK) for x_, z_, r in ((-.65, .55, .5), (-.1, .85, -.3), (-.45, .95, 1.2))]; schlit(k, (.95, 0, .75), 1.35, 1.05); tan2(k, (1.85, 0, .75), .8); tan2(k, (-1.75, 0, .8), .85); tan2(k, (-1.3, 0, 1.1), .55); lat(k, [(.16, 0), (.12, .16)], BARK, 7, (-1.0, 0, .6), cap=CUT); mast(k, (-2.0, 0, .25), 1.75, .7, .45, knob=BONE); sno(k, (.2, 1.25, .35, .1), (2.0, -.2, .1, .3)); k.mark('spots', (-.1, 0, .7), PI)
def b2_stone_0(k):                                                      # Stollen im verschneiten Fels, Lore, Runenzeichen
    gnd(k, 4.35, 2.85, 0x98968c, stc=0x9aa0a6); R = [(-1.3, -.85, .72, 1.05), (-.55, -.95, .72, 1.5), (.25, -.95, .62, 1.2), (-1.8, -.6, .4, .6), (.75, -.8, .42, .7)]; [k.rock(mix(0x7d858e, 0x99a0a8, k.R()), (x, 0, z), (r, h, r * .72), 13) for x, z, r, h in R]
    [lat(k, [(r * .62, 0), (r * .36, .16), (0, .24)], SCHN, 7, (x, h * .8, z), .3 * i) for i, (x, z, r, h) in enumerate(R[:3])]; bx(k, 0x15110e, (-.5, 0, -.42), (.72, .82, .3)); [k.beam(BLK, (-.5 + e * .42, 0, -.2), (-.5 + e * .36, .88, -.2), .13, .13, 0) for e in (1, -1)]; k.beam(BLK, (-1.05, .92, -.18), (.05, .92, -.18), .14, .15, 0); [drk(k, (-.5 + e * .5, .9, -.16), .6, 0 if e > 0 else PI) for e in (1, -1)]; fd(k, (-.5, .95, -.28), 1.35, .6, .6, n=3, dr=0, gab=None, back=False, cl=((0, .44, .8),)); lamp(k, (-.5, .68, -.1), 1.0)
    [k.beam(IRON, (-.5 + e * .16, .03, -.3), (-.2 + e * .16, .03, 1.2), .03, .03, 0) for e in (1, -1)]; [bx(k, BLK2, (-.46 + i * .075, .01, -.1 + i * .34), (.46, .03, .08), (0, .2, 0)) for i in range(4)]
    with k.at((-.3, .06, .62), .2): k.add([(-.17, .1, -.24), (.17, .1, -.24), (.17, .1, .24), (-.17, .1, .24), (-.23, .4, -.31), (.23, .4, -.31), (.23, .4, .31), (-.23, .4, .31)], [(3, 2, 6, 7), (2, 1, 5, 6), (1, 0, 4, 5), (0, 3, 7, 4), (4, 7, 6, 5)], BLK); bx(k, IRON, (0, .34, 0), (.48, .05, .64)); [k.rock(c, (x, .36, z_), .11, 7) for x, z_, c in ((-.08, -.15, GOLD), (.08, .0, 0x8d949c), (-.05, .16, GOLD))]; [lat(k, [(.08, 0), (.08, .04)], IRON, 7, (e * .2, .08, z_), rz=-e * PI / 2) for e in (1, -1) for z_ in (-.15, .15)]
    hrh(k, (1.5, 0, -.45), .85, .42, .95, .95, 0, n=5, ov=.24, sock=0, cl=((0, .5, .74),), dr=.6); runo(k, (.65, 0, .25), .7, -.2, .36); [k.rock(c, (x, 0, z_), r, 8) for x, z_, r, c in ((1.1, .85, .16, 0x8d949c), (1.35, 1.0, .12, GOLD), (1.6, .8, .18, 0x7d858e), (1.45, .68, .11, GOLD))]; k.beam(BLK2, (.75, 0, 1.0), (.8, .5, .85), .045, .045, 0); k.beam(STEEL, (.62, .48, .85), (.96, .5, .85), .05, .05, 0); crt(k, (-1.3, 0, .6), .32, .2); [k.ball(GOLD, (-1.3 + a, .28, .6 + b), .08, 0, .2) for a, b in ((-.06, .05), (.07, -.03))]; mast(k, (-2.0, 0, .3), 1.75, .7, .45, knob=BONE); sno(k, (-1.5, 1.1, .3, .12)); k.mark('spots', (.3, 0, .9), PI)
# ---------- Burg
def pali2(k, p, L, h=1.0, ry=0, n=None, z=0.):
    """Wand aus angespitzten Stämmen, Schnee auf den Spitzen"""
    n = n or max(3, round(L / .2))
    with k.at(p, ry):
        for i in range(n): x = -L / 2 + L * (i + .5) / n; r = L / n * .53; y = h * k.R(.93, 1.06); c = mix(BLK, BLK2, k.R()); k.add([(x - r, 0, 0), (x, 0, r), (x + r, 0, 0), (x - r, y, 0), (x, y, r), (x + r, y, 0), (x, y + .2, 0)], [(0, 1, 4, 3), (1, 2, 5, 4)], c, jit=.06); k.add([(x - r, y, 0), (x, y, r), (x + r, y, 0), (x, y, -r), (x, y + .22, 0)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], CUT if i % 3 else SCHN); k.add([(x + r, 0, 0), (x - r, 0, 0), (x - r, y, 0), (x + r, y, 0)], [(0, 1, 2, 3)], c)
        [bx(k, BLK2, (0, h * f, L / n * .5), (L, .07, .06)) for f in (.3, .78)]
def b2_castle_0(k):                                                     # Wolfsfeste: Pfahlmauer auf Findlingen, vier Stabtürme, gestaffelte Königshalle
    gnd(k, 5.85, 5.85, G2, stc=0x9aa0a6); k.ao = 1.2; k.aos = .52; R = 2.25
    for x, z, L, r in ((0, -R, 3.3, 0), (-R, 0, 3.3, -PI / 2), (R, 0, 3.3, PI / 2), (-1.35, R, 1.0, 0), (1.35, R, 1.0, 0)):
        with k.at((x, 0, z), r): fs(k, (0, 0, 0), L, .5, .55, 0x8d949c, n=int(L * 6)); pali2(k, (0, .46, .08), L, .95, n=max(5, round(L / .27))); bx(k, 0xa58560, (0, .95, -.2), (L, .06, .34)); L > 2 and [rs(k, (q, 1.0, .25), .17) for q in (-1.0, -.33, .33, 1.0)]
    for sx in (1, -1):
        for sz in (1, -1):
            with k.at((sx * R, 0, sz * R)):
                fs(k, (0, 0, 0), 1.16, .75, 1.16, 0x969ca3, n=14); fru(k, BLK, (0, .74, 0), 1.0, 1.25, 1.0, .86); [pl(k, BLK2, (x, .78, .5), (.07, 1.18, .02)) for x in (-.3, 0, .3)]; bx(k, BLK2, (0, 1.96, 0), (1.22, .1, 1.22)); bh(k, (0, 2.05, 0), 1.12, .32, 1.12, m=2, ends=False); bx(k, 0xa58560, (0, 2.04, 0), (1.0, .05, 1.0)); bh(k, (0, 2.05, 0), 1.0, .3, 1.0, PI, m=1, ends=False); [k.rod(BLK, (a * .46, 2.05, b * .46), (a * .46, 2.75, b * .46), .05, 4) for a in (1, -1) for b in (1, -1)]
                [rs(k, (x, 2.22, .6), .15) for x in (-.28, .28)]; fd(k, (0, 2.62, 0), 1.45, 1.35, 1.25, n=5, cl=((0, .6, .72),), dr=.85 if sz > 0 else 0, gab=None, back=False); sz > 0 and hang(k, (0, 1.85, .56), .48, 1.0)
    [k.beam(BLK, (e * .78, 0, R + .1), (e * .7, 2.05, R + .1), .26, .3, 0) for e in (1, -1)]; k.beam(BLK, (-1.05, 2.0, R + .1), (1.05, 2.0, R + .1), .22, .3, 0); fd(k, (0, 2.05, R - .05), 2.1, .95, .95, n=4, dr=1.2, cl=((0, .5, .75),), ins=.14, gab=0x8c6a46); rs(k, (0, 2.42, R + .34), .22); [(k.box(0x9c4b31, (e * .34, .05, R + .02), (.64, 1.75, .1), b=0), [bx(k, IRON, (e * .34, y, R + .05), (.64, .07, .1)) for y in (.4, 1.3)]) for e in (1, -1)]; [qd(k, 0x6f3322, (x, .06, R + .075), (.025, 1.72)) for x in (-.45, -.23, 0, .23, .45)]
    z = -.55; fs(k, (0, 0, z), 2.9, .55, 2.4, 0x969ca3, n=24); [bx(k, 0xa3a9b0, (0, 0, z + 1.3 + i * .2), (1.1, .5 - i * .14, .22)) for i in range(3)]; bh(k, (0, .54, z), 2.6, .72, 2.1, m=4); ring2(k, (0, 1.24, z), 2.6, 2.1, 1.75, 1.45, .6, SCH2, .28, 3, .32, band=lambda u, r, i: i != 2 and abs(abs(u - .5) - .26) < .08); bh(k, (0, 1.78, z), 1.7, .6, 1.4, m=3, c=0x8c6a46); ring2(k, (0, 2.35, z), 1.7, 1.4, 1.1, .95, .5, SCH2, .24, 2, .32); bh(k, (0, 2.8, z), 1.05, .5, .9, m=2, c=0x8c6a46); fd(k, (0, 3.25, z), 1.6, 1.4, 1.5, n=7, cl=((0, .65, .72),), dr=1.4, ins=.16)
    bh(k, (0, .5, z + 1.2), 1.25, .75, .6, m=4); fd(k, (0, 1.2, z + 1.2), 1.8, 1.1, 1.45, n=5, dr=1.25, ins=.14, back=False, cl=((.05, .7, .74),)); dr2(k, (0, .52, z + 1.52), .6, .72); rs(k, (0, 1.75, z + 1.58), .22); [wn2(k, (x, 1.95, z + .72), 0, .22, .28) for x in (-.55, 0, .55)]; [wn2(k, (e * .98, .78, z + 1.07), 0, .26, .3) for e in (1, -1)]; wn2(k, (0, 2.9, z + .47), 0, .32, .28); mast(k, (0, 4.75, z - .5), .85, .9, .55, knob=BONE)
    glu2(k, (.85, 0, 1.35)); glu2(k, (-.85, 0, 1.35)); runo(k, (-1.5, 0, 1.35), .7, .3, .34); stand_(k, (1.6, 0, 1.2), -PI / 2, .7, 'axe', 3, BLK); sno(k, (0, 2.75, .5, .12), (1.75, .1, .12, .35), (-1.75, -.2, .12, .4)); k.mark('spots', (0, 2.2, 0), 0); k.mark('smoke', (0, 4.6, z))
# ---------- Hafen
def b2_harbor_0(k):                                                     # Bootshaus mit Langschiff, Drachenpfosten, Kran
    with k.at((0, 0, -1.55)): gnd(k, 4.3, 2.8, G2, stc=0x9aa0a6)
    see(k); [bx(k, mix(0x9a7a58, 0x7a5f45, k.R()), (-2.0 + i * .333, .12, -.12), (.31, .1, 1.35)) for i in range(13)]; [k.beam(BLK2, (-2.15, .08, z), (2.15, .08, z), .1, .12, 0) for z in (-.6, .4)]; [k.rod(BLK, (x, -1.4, z), (x, .14, z), .09, 6) for x in (-2.0, -.75, .75, 2.0) for z in (-.1, .42)]; [steg(k, e * 1.72, .78, .5, 2.95, (0x9a7a58, 0x7a5f45), BLK) for e in (1, -1)]
    z = -1.75; fs(k, (-.45, 0, z), 2.1, .2, 2.0, 0x969ca3, n=12); [bx(k, BLK, (-.45 + e * .95, .18, z), (.12, .6, 1.85)) for e in (1, -1)]; bx(k, BLK2, (-.45, .18, z - .9), (1.9, .6, .1)); bx(k, 0x1d1712, (-.45, .2, z - .6), (1.75, .75, .5)); fd(k, (-.45, .72, z), 2.6, 2.3, 2.0, n=9, cl=((-.2, .85, .74),), dr=1.3, gab=None, boat=.0); [k.beam(BLK, (-.45 + e * .95, .1, z + 1.0), (-.45 + e * .95, .85, z + 1.0), .14, .14, 0) for e in (1, -1)]; k.add([(-1.3, .9, z + .9), (.4, .9, z + .9), (-.45, 2.55, z + .9)], [(0, 1, 2)], BLK); k.add([(-1.5, .75, z - 1.0), (.6, .75, z - 1.0), (-.45, 2.55, z - 1.0)], [(1, 0, 2)], BLK); rs(k, (-.45, 1.45, z + .93), .26)
    with k.at((-.45, .3, z + .75), 0, 1, -.06):                         # Langschiff auf der Helling
        S = [(-.75, .33, .0, .34), (-.2, .36, .0, .34), (.4, .3, .03, .38), (.85, .14, .12, .52), (1.05, .02, .3, .66)]
        for (a, w, y, h), (b, v, u, g) in zip(S, S[1:]):
            for s in (1, -1): V = [(0, y, a), (s * w * .75, y + .1, a), (s * w, h, a), (0, u, b), (s * v * .75, u + .1, b), (s * v, g, b)]; F = [(0, 3, 4, 1), (1, 4, 5, 2)]; k.add(V, F if s < 0 else [tuple(reversed(f)) for f in F], mix(0x9a6b40, 0x7d5230, k.R())); k.add(V, [tuple(reversed(f)) for f in F] if s < 0 else F, 0x5f4330); k.beam(0xb98a5a, (s * w, h, a), (s * v, g, b), .04, .05, 0)
        [bx(k, 0xa58560, (0, .22, q), (.58, .04, .1)) for q in (-.45, -.05, .35)]; [rs(k, (s * .35, .32, q), .12, s * PI / 2) for s in (1, -1) for q in (-.4, -.1, .2)]
        with k.at((0, .55, 1.03), -PI / 2): drk(k, (0, 0, 0), 1.0)
    hrh(k, (1.45, 0, -1.95), 1.0, .48, 1.05, 1.0, 0, n=5, ov=.22, cl=((0, .55, .74),), dr=.7); x, zz = 1.35, -.25; k.rod(BLK, (x, .1, zz), (x, 1.9, zz), .09, 6); k.beam(BLK, (x + .35, 1.35, zz - .5), (x - .35, 2.35, zz + .95), .1, .1, 0); bx(k, 0x8d949c, (x + .32, 1.05, zz - .46), (.28, .3, .26)); k.rod(ROPE, (x - .33, 2.3, zz + .92), (x - .33, .95, zz + .92), .018, 4); bar(k, (x - .33, .62, zz + .92), 1.0, WOOD2); bx(k, BLK2, (x, .2, zz), (.36, .16, .36))
    net(k, (-1.35, .22, .3), 1.0, .6, .1, f=0xe9dfc4); bar(k, (.55, .22, .2), 1.05, WOOD2); bar(k, (.82, .22, .32), 1.0, WOOD2); bar(k, (.7, .22, -.1), 1.0, WOOD2); crt(k, (-1.95, .22, -.45), .34, .2, 0x9fb4c0); [lampost(k, (e * 1.98, .22, 1.9), .85) for e in (1, -1)]; [mast(k, (e * 1.72, .22, .95), 1.55, .7, .45, knob=BONE) for e in (1, -1)]; [(lat(k, [(.1, .2), (.08, .75)], BLK, 6, (e * 1.4, 0, 2.6)), drk(k, (e * 1.4, .72, 2.6), .6, PI if e > 0 else 0)) for e in (1, -1)]; tan2(k, (-1.95, 0, -2.3), .75); sno(k, (1.95, -1.1, .12, .25), (-1.9, -1.4, .18, .3)); k.mark('spots', (0, .22, .1), PI); k.mark('smoke', (1.45, 1.65, -2.2))
# ---------- Mauern
def b2_walls_c(k):
    k.ao = .6; k.aos = .5; lat(k, [(.34, 0), (.31, .24)], 0x969ca3, 7); lat(k, [(.25, .2), (.22, .98)], [BLK], 8, cap=False); lat(k, [(.265, .72), (.265, .86)], T, 8, m='t', cap=False); lat(k, [(.255, .3), (.255, .36)], IRON, 8, cap=False); lat(k, [(.34, .94), (.17, 1.2)], T, 8, m='t', cap=False); lat(k, [(.2, 1.14), (0, 1.48)], SCHN, 8); k.add([(math.sin(i / 8 * TAU) * .33, .96, math.cos(i / 8 * TAU) * .33) for i in range(8)], [tuple(reversed(range(8)))], BLK2)
def b2_walls_a(k):
    k.ao = .6; k.aos = .32; bx(k, 0x8d949c, (.375, 0, 0), (.75, .24, .44)); [pl(k, mix(0x969ca3, STONE3, k.R()), (.13 + i * .25, .03, s * .22), (.2, .16, .025), 0 if s > 0 else PI) for s in (1, -1) for i in range(3)]; m = 4
    for i in range(m): x = .75 * (i + .5) / m; r = .75 / m * .53; y = .72 + (i % 2) * .05; c = mix(BLK, BLK2, k.R()); lat(k, [(r, .2), (r, y), (0, y + .2)], [c, SCHN if i % 2 else CUT], 6, (x, 0, 0), PI / 6, jit=.05)
    [bx(k, BLK2, (.375, y, 0), (.75, .06, r * 2 + .07)) for y in (.34, .6)]
def b2_gates(k):                                                        # Drachentor: zwei Stabtürme, Torbalken mit Wehrgang
    gnd(k, 4.35, 1.4, G2, stc=0x9aa0a6); k.ao = .9; k.aos = .5
    for s in (1, -1):
        bx(k, 0x8d949c, (s * 1.95, 0, 0), (.6, .24, .44)); [lat(k, [(.11, .2), (.11, .74), (0, .94)], [mix(BLK, BLK2, k.R()), SCHN if i % 2 else CUT], 6, (s * (1.74 + i * .2), 0, 0), PI / 6) for i in range(3)]; [bx(k, BLK2, (s * 1.95, y, 0), (.6, .06, .26)) for y in (.34, .6)]
        x = s * 1.22
        with k.at((x, 0, 0)):
            fs(k, (0, 0, 0), .9, .5, 1.34, 0x969ca3, n=12); fru(k, BLK, (0, .48, 0), .82, 1.55, 1.22, .92); [[pl(k, mix(BLK, BLK2, .3 + k.R(0, .7)), (q, .5, z * .585), (.15, 1.5, .025), 0 if z > 0 else PI) for q in (-.27, 0, .27)] for z in (1, -1)]; bx(k, BLK2, (0, 2.0, 0), (.98, .09, 1.38)); bh(k, (0, 2.08, 0), .92, .3, 1.3, m=2, ends=False); bh(k, (0, 2.08, 0), .92, .3, 1.3, PI, m=2, ends=False); bx(k, 0xa58560, (0, 2.1, 0), (.84, .05, 1.2)); [k.rod(BLK, (a * .36, 2.1, b * .54), (a * .36, 2.75, b * .54), .05, 4) for a in (1, -1) for b in (1, -1)]
            fd(k, (0, 2.62, 0), 1.3, 1.5, 1.1, n=6, cl=((0, .65, .74),), dr=.9, gab=None, back=2); [rs(k, (q, 2.24, z * .69), .13, 0 if z > 0 else PI) for q in (-.22, .22) for z in (1, -1)]; [hang(k, (0, 1.9, z * .65), .46, 1.05, 0 if z > 0 else PI) for z in (1, -1)]
    for z in (1, -1):
        r = 0 if z > 0 else PI
        with k.at((0, 0, 0), r):
            k.beam(BLK, (-.8, 1.3, .42), (.8, 1.3, .42), .22, .3, 0); k.beam(0xa87546, (-.8, 1.48, .5), (.8, 1.48, .5), .07, .18, 0); pali2(k, (0, 1.46, .46), 1.6, .4, n=8); [k.beam(BLK, (e * .76, .82, .42), (e * .42, 1.22, .42), .1, .12, 0) for e in (1, -1)]; rs(k, (0, 1.68, .6), .2); [rs(k, (e * .5, 1.66, .58), .13) for e in (1, -1)]; [drk(k, (e * .7, 1.5, .6), .55, 0 if e < 0 else PI) for e in (1, -1)]
    with k.part('door', (0, 0, 0)): [bx(k, mix(0x9c4b31, 0x7f3a26, k.R()), (x, .04, 0), (.185, 1.13, .09)) for x in [-.67 + i * .191 for i in range(8)]]; [bx(k, IRON, (0, y, 0), (1.53, .06, .13)) for y in (.28, .86)]; [rs(k, (0, .6, z * .06), .2, 0 if z > 0 else PI) for z in (1, -1)]
# ====================================================================== 3 Glutmoor: Basaltquader, Kupferwalmdächer mit Grünspan, Schlote, Glut, Ketten
G3, BAS, BAS2, BAS3, GRUE, EIS = 0x7d746e, 0x5b575c, 0x434045, 0x77727a, 0x6da38b, 0x68707c
KUP, GLUT = (0xbd7248, 0x9c5a35, GRUE, .17, .04, .0), 0xff8a34
def ba(k, p, w, h, d, ry=0, t=.93, n=None, c=BAS, band=COPPER, sock=True, front=True):
    """Bau aus Basaltquadern mit schrägen Wänden, Kupferband unter der Traufe"""
    with k.at(p, ry):
        fru(k, c, (0, 0, 0), w, h, d, t); sock and bx(k, BAS2, (0, 0, 0), (w + .1, .13, d + .1)); n = int((w + d) * h * 5.5) if n is None else n; g = lambda y: 1 - (1 - t) * y / h
        for i in range(n):
            q, r = k.R(.2, .36), k.R(.12, .17); y = .13 + (int(k.R(0, max(1, (h - .3) / .18))) * .18); y = min(y, max(.13, h - r - .1)); s = [0, PI / 2, 0, -PI / 2][i % 4]; L, o = (w, d / 2) if s == 0 else (d, w / 2); u = k.R(-.5, .5) * (L * g(y + r) - q); pl(k, mix(BAS3, BAS2, k.R()), (u, y, o * g(y) - .012) if s == 0 else (math.copysign(o * g(y) - .012, s), y, u), (q, r, .04), s)
        m = max(1, round((h - .13) / .26)); [pl(k, mix(BAS3, 0x8a848c, k.R()), (e * (w / 2 * g(.13 + i * .26) - .1), .13 + i * .26, d / 2 * g(.13 + i * .26) - .01), (.22 if i % 2 else .15, .2, .045)) for i in range(m) for e in (1, -1)]; band and bx(k, band, (0, h - .08, 0), (w * t + .06, .09, d * t + .06))
def kd(k, p, w, d, h, band=None, over=.15, rows=2, tw=.27, ry=0, S=KUP, **kw): wf(k, S, p, w, d, h, over, ry, rows, tw, band, 0x8f5230, **kw)
def sl3(k, p, r=.2, h=1.2, c=BAS, glut=True, n=7, smoke=True):
    """Schlot mit Kupferringen und glühender Mündung"""
    lat(k, [(r * 1.2, 0), (r * .92, h * .55), (r * .98, h * .55), (r * .98, h * .62), (r * .78, h - .1), (r * 1.02, h - .1), (r * 1.02, h), (r * .7, h)], [c, COPPER, COPPER, c, COPPER, BAS2, BAS2], n, p, cap=False); disc_(k, GLUT if glut else 0x1c1715, (p[0], p[1] + h - .03, p[2]), r * .74, n, 'g' if glut else 'v'); smoke and k.mark('smoke', (p[0], p[1] + h + .1, p[2]))
def lu3(k, p, ry=0, w=.4, h=.6, t=.07, c=GLUT, f=COPPER, git=True, m='g', leaf=None):
    """Sechseckige Öffnung: glühendes Fenster mit Eisengitter (leaf = eiserne Torflügel mit Glutspalt)"""
    O = lambda e: [(-w / 2 - e, 0), (w / 2 + e, 0), (w / 2 + e, h * .72), (w * .26 + e * .6, h + e), (-w * .26 - e * .6, h + e), (-w / 2 - e, h * .72)]
    with k.at(p, ry):
        A, n = O(.07), 6; k.add([(x, y, 0) for x, y in A] + [(x, y, t) for x, y in A], [tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(1, n)], f, mt(f), jit=.04); k.add([(x, y, t + .008) for x, y in O(0)], [tuple(range(n))], c, m, jit=.02)
        if leaf: [k.add([(e * .015, 0, t + .02), (e * w / 2, 0, t + .02), (e * w / 2, h * .7, t + .02), (e * w * .25, h * .97, t + .02), (e * .015, h * .97, t + .02)], [(0, 1, 2, 3, 4) if e > 0 else (4, 3, 2, 1, 0)], leaf, jit=.05) for e in (1, -1)]; [qd(k, COPPER, (e * w * .25, h * y, t + .028), (w * .44, .045)) for e in (1, -1) for y in (.16, .56)]
        elif git: [qd(k, BAS2, (x * w, 0, t + .016), (.035, h * (.98 if abs(x) < .2 else .78))) for x in (-.24, 0, .24)]; qd(k, BAS2, (0, h * .45, t + .02), (w, .04))
def zr3(k, p, r=.2, ry=0, rx=0, c=COPPER, c2=T):
    """Zeichen der Glutmoor: Zahnrad mit Feld in Spielerfarbe und Hammer"""
    with k.at(p, ry, 1, rx): n = 16; A = [(math.sin((i + .5) / n * TAU) * r * (1.18 if i % 4 < 2 else .98), math.cos((i + .5) / n * TAU) * r * (1.18 if i % 4 < 2 else .98)) for i in range(n)]; k.add([(x, y, 0) for x, y in A] + [(x, y, .05) for x, y in A], [tuple(reversed(range(n, 2 * n)))] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], c, jit=.04); disc(k, c2, (0, 0, .058), r * .78, 10); qd(k, GOLD, (0, -r * .5, .066), (r * .16, r * .8)); qd(k, GOLD, (0, r * .12, .072), (r * .72, r * .3))
def bs3(k, p, n=6, r=.14, h=.6, ry=0, c=BAS):
    """Gruppe sechseckiger Basaltsäulen"""
    with k.at(p, ry): [lat(k, [(r, 0), (r, y)], mix(c, BAS3, k.R()), 6, (r * 1.72 * (a + b * .5), 0, r * 1.5 * b), PI / 6, cap=mix(BAS3, 0x948e96, k.R())) for (a, b), y in zip(((0, 0), (1, 0), (-1, 0), (0, -1), (1, -1), (0, 1), (-1, 1), (2, -1), (-1, -1)), [h * k.R(.5, 1.05) for _ in range(9)][:n])]
def gl3(k, P, w=.14):
    """Glutrinne am Boden entlang von Punkten (x, z), mit dunklem Rand"""
    for (x, z), (a, b) in zip(P, P[1:]):
        L = math.hypot(a - x, b - z)
        with k.at(((x + a) / 2, 0, (z + b) / 2), math.atan2(a - x, b - z)): qz(k, 0x3a3434, (0, .055, 0), (w * 1.9, L + w)); qz(k, GLUT, (0, .064, 0), (w, L + w * .5), 'g'); qz(k, 0xffc45a, (0, .072, 0), (w * .4, L), 'g')
def koh(k, p, s=1., g=True):
    """Kohlehaufen, unten glühend"""
    with k.at(p, 0, s): lat(k, [(.26, 0), (.16, .14), (0, .22)], [0x2a272a, 0x3a363a], 7, jit=.25); [k.rock(0x332f33, (math.sin(a) * .27, 0, math.cos(a) * .27), k.R(.06, .11), 6) for a in (.9, 2.3)]; g and [k.ball(EMBER, (a, y, b), r, 0, 0, m='g') for a, y, b, r in ((.02, .17, .07, .045), (.12, .1, .13, .03), (-.15, .09, .1, .026), (.0, .07, .2, .03))]
def ing3(k, p, n=6, ry=0, cs=(COPPER, 0xd98a56)):
    """Gestapelte Metallbarren"""
    with k.at(p, ry): [bx(k, cs[(i + j) % len(cs)], ((i - (2 - j) / 2) * .13, j * .075, 0), (.115, .07, .3)) for j in range(3 if n > 5 else 2) for i in range(3 - j)]
def zau3(k, a, b, h=.5, n=None):
    """Eisenzaun mit Spitzen zwischen Basaltpfosten"""
    L = math.dist(a, b); n = n or max(2, round(L / .2))
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), math.atan2(-(b[1] - a[1]), b[0] - a[0])): [bx(k, EIS, (0, y, 0), (L, .035, .035)) for y in (h * .25, h * .75)]; [k.rod(EIS, (-L / 2 + L * (i + .5) / n, .04, 0), (-L / 2 + L * (i + .5) / n, h + .1, 0), .02, 3, .4) for i in range(n)]; [(bx(k, BAS, (e * L / 2, 0, 0), (.16, h + .06, .16)), k.cone(COPPER, (e * L / 2, h + .06, 0), .12, .1, 4, ph=PI / 4)) for e in (1, -1)]
def rohr(k, P, r=.045, c=COPPER): k.tube(c, P, r, 5)
def dach3(k, p, w, d, y0, y1, n=6, c2=0x4d4246):
    """Schutzdach auf Eisenstützen, Bahnen in Spielerfarbe"""
    with k.at(p): P = [(-w / 2, y0, -d / 2), (w / 2, y0, -d / 2), (w / 2, y1, d / 2), (-w / 2, y1, d / 2)]; [k.rod(EIS, (x, 0, z), (x, y, z), .03, 4) for x, y, z in P]; tent(k, P, n, .03, c2)
def man3(k, p, ry=0):
    """Eiserne Übungsfigur auf Feder"""
    with k.at(p, ry): lat(k, [(.12, 0), (.1, .06), (.03, .08), (.03, .25)], [BAS2, BAS2, EIS], 6, cap=False); lat(k, [(.08, .25), (.15, .5), (.07, .6)], T, 7, m='t'); lat(k, [(.1, .6), (.1, .74), (.02, .85)], [EIS, COPPER], 6); k.rod(EIS, (-.28, .5, 0), (.28, .5, 0), .03, 4); rng(k, COPPER, (-.27, .46, .04), .13, .03, 8); swd(k, (.27, .36, .06), 0, PI, .4)
# ---------- Wohnhäuser
def h3_0(k):                                                            # Schmiedehütte mit Kupferdach und Schlot
    gnd(k, 2.85, 2.85, G3, stc=BAS3); ba(k, (-.1, 0, -.4), 1.75, .95, 1.4); kd(k, (-.1, .95, -.4), 1.6, 1.28, .72, lambda u, r, i: i != 2 and abs(u - .5) < .2); lu3(k, (-.25, .02, .29), 0, .42, .62, leaf=EIS); lu3(k, (.42, .34, .28), 0, .22, .3); sl3(k, (1.0, 0, -.55), .24, 1.75); bx(k, BAS2, (1.0, 0, -.28), (.36, .5, .2)); qd(k, GLUT, (1.0, .1, -.17), (.2, .26), 'g'); koh(k, (1.0, 0, .35), .9)
    bar(k, (-1.1, 0, .6), 1.15, BAS2, COPPER); ing3(k, (-.85, 0, 1.0), 6, .4); zau3(k, (.35, 1.2), (1.2, 1.1), .34, 4); mast(k, (-1.2, 0, -.1), 1.5, .6, .4, knob=COPPER); bs3(k, (-1.15, 0, -1.05), 3, .12, .55); tep(k, (-.25, 0, .72), .5, .42, 0, T, COPPER)
def h3_1(k):                                                            # Meisterhaus: Haupthaus, Esse im Anbau, Kupferrohre
    gnd(k, 2.9, 2.9, G3, stc=BAS3); ba(k, (-.35, 0, -.4), 1.75, 1.25, 1.55); kd(k, (-.35, 1.25, -.4), 1.6, 1.42, .8, lambda u, r, i: i != 2 and abs(abs(u - .5) - .24) < .12); ba(k, (.85, 0, -.45), .95, .75, 1.1, n=4); kd(k, (.85, .75, -.45), .85, 1.0, .4, over=.12); sl3(k, (.95, .7, -.75), .25, 1.75, smoke=True); lu3(k, (-.35, .02, .36), 0, .46, .68, leaf=EIS); [lu3(k, (x, .7, .33), 0, .22, .32) for x in (-.85, .15)]; lu3(k, (.85, .1, .07), 0, .42, .42); zr3(k, (-.35, .98, .36), .13)
    rohr(k, [(1.22, .3, .12), (1.22, .3, .4), (1.22, .06, .62)]); bar(k, (1.2, 0, .8), 1.2, BAS2, COPPER); koh(k, (.7, 0, .55), .8); ing3(k, (-1.1, 0, .85), 6, .2); amb(k, (.45, 0, 1.1), .25); bs3(k, (-1.25, 0, 1.1), 3, .1, .35); mast(k, (-1.25, 0, .5), 1.7, .62, .42, knob=COPPER); tep(k, (-.35, 0, .85), .5, .6, 0, T, COPPER)
def h3_2(k):                                                            # Glutpalais: zwei Geschosse, Glutlaterne, zwei Schlote, Feuerrinne
    gnd(k, 2.95, 2.95, G3, stc=BAS3); z = -.45; ba(k, (0, 0, z), 2.15, .95, 1.65); kd(k, (0, .93, z), 1.98, 1.5, .42, lambda u, r, i: i != 2 and abs(abs(u - .5) - .28) < .09, rows=1, under=True, e=.5); ba(k, (0, 1.05, z), 1.35, .85, 1.0, n=8, sock=False, c=BAS3); kd(k, (0, 1.9, z), 1.25, .92, .62, lambda u, r, i: i != 2 and abs(u - .5) < .24); [sl3(k, (e * 1.0, .85, z - .55), .2, 1.55) for e in (1, -1)]; lat(k, [(.16, 0), (.14, .22)], GLUT, 6, (0, 2.42, z), m='g'); lat(k, [(.26, 0), (0, .24)], GRUE, 6, (0, 2.62, z), cap=False)
    lu3(k, (0, .02, z + .8), 0, .5, .7, leaf=EIS); [lu3(k, (e * .68, .28, z + .78), 0, .28, .42) for e in (1, -1)]; [lu3(k, (x, 1.25, z + .47), 0, .22, .34) for x in (-.36, .36)]; zr3(k, (0, 1.42, z + .5), .17); gl3(k, ((-1.25, .75), (-.55, .95), (-.5, 1.3)), .12); gl3(k, ((1.25, .75), (.55, .95), (.5, 1.3)), .12); [(bx(k, BAS, (e * .42, 0, z + 1.15), (.18, .62, .18)), lat(k, [(.1, .62), (.13, .72)], COPPER, 6, (e * .42, 0, z + 1.15), cap=False), k.cone(GLUT, (e * .42, .66, z + 1.15), .08, .22, 5, m='g')) for e in (1, -1)]; tep(k, (0, 0, .98), .5, .8, 0, T, COPPER); ing3(k, (1.15, 0, 1.15), 6, -.3, (GOLD, 0xe9c66a)); bs3(k, (-1.15, 0, 1.15), 3, .1, .3)
# ---------- kleine Bauten
def b3_tower_0(k):                                                      # Glutturm: Basaltschaft, Eisenplattform mit Feuerschale
    gnd(k, 2.8, 2.8, G3, stc=BAS3); z = -.2; ba(k, (0, 0, z), 1.4, 1.75, 1.4, t=.8, n=22); bx(k, EIS, (0, 1.74, z), (1.6, .09, 1.6)); bx(k, BAS2, (0, 1.82, z), (1.5, .04, 1.5)); [k.beam(EIS, (a * .5, 1.3, z + b * .5), (a * .74, 1.74, z + b * .74), .08, .08, 0) for a in (1, -1) for b in (1, -1)]
    [(k.rod(EIS, (a * .74, 1.82, z + b * .74), (a * .74, 2.6, z + b * .74), .045, 5)) for a in (1, -1) for b in (1, -1)]; [(hang(k, (x, 2.18, zz), 1.0, .62, r, rod=COPPER), k.rod(COPPER, *q, .03, 4)) for x, zz, r, q in ((0, z + .77, 0, ((-.74, 2.2, z + .74), (.74, 2.2, z + .74))), (.77, z, PI / 2, ((.74, 2.2, z - .74), (.74, 2.2, z + .74))), (-.77, z, -PI / 2, ((-.74, 2.2, z - .74), (-.74, 2.2, z + .74))))]
    kd(k, (0, 2.58, z), 1.5, 1.5, .78, lambda u, r, i: (r == 0) and i != 2, over=.12, rows=3); lat(k, [(.1, 1.86), (.26, 2.1)], COPPER, 8, (0, 0, z), cap=False); k.cone(GLUT, (0, 2.0, z), .2, .42, 6, m='g'); k.mark('fire', (0, 2.15, z)); lu3(k, (0, .02, z + .69), 0, .4, .6, leaf=EIS); lu3(k, (0, 1.0, z + .6), 0, .16, .32); koh(k, (1.0, 0, .85), .8); bs3(k, (-1.05, 0, .9), 4, .12, .4); stand_(k, (.3, 0, 1.15), 0, .6, 'spear', 3, BAS2); lat(k, [(.05, 0), (.07, .08), (0, .28)], COPPER, 5, (0, 3.32, z))
def b3_tower_1(k):                                                      # Feuerwarte: Sechseckturm mit Glutschlitzen, Ketten und Kupferhelm
    gnd(k, 2.85, 2.85, G3, stc=BAS3); z = -.2; lat(k, [(.95, 0), (.92, .3), (.8, .32), (.62, 2.35), (.68, 2.36), (.68, 2.46), (.9, 2.66), (.94, 2.66), (.94, 2.98), (.82, 2.98), (.82, 2.72)], [BAS2, BAS2, BAS, COPPER, COPPER, BAS2, BAS3, BAS3, COPPER, BAS2], 6, (0, 0, z), cap=BAS3)
    for i in range(6):
        a = (i + .5) / 6 * TAU; r = lambda y: (.8 - (y - .32) / 2.03 * .18) * math.cos(PI / 6)
        if abs(math.sin(a / 2)) < .9:
            with k.at((0, 0, z), a): [pl(k, mix(BAS3, BAS2, k.R()), (k.R(-.2, .2), y, r(y) - .015), (k.R(.2, .34), .14, .04)) for y in (.5, .85, 1.2, 1.9, 2.1)]; lu3(k, (0, 1.42, r(1.42) - .03), 0, .13, .42, git=False); hang(k, (0, 2.95, .83), .5, .62, rod=COPPER)
    [k.rod(EIS, (math.sin(a) * .8, 2.98, z + math.cos(a) * .8), (math.sin(a) * .8, 3.55, z + math.cos(a) * .8), .05, 5) for a in [i / 6 * TAU for i in range(6)]]; cf(k, KUP, (0, 3.5, z), 1.02, 1.05, 6, 3, lambda i, j: i % 2 == 1, 0., COPPER, 2); lat(k, [(.12, 2.72), (.28, 3.0)], COPPER, 8, (0, 0, z), cap=False); k.cone(GLUT, (0, 2.9, z), .22, .5, 6, m='g'); k.mark('fire', (0, 3.1, z)); lu3(k, (0, .02, z + .8), 0, .42, .64, leaf=EIS)
    [(bx(k, BAS, (e * 1.15, 0, .95), (.22, .3, .22)), chain(k, (e * 1.15, .3, .95), (e * .5, 2.3, z + .42), .18, 9, EIS, .06)) for e in (1, -1)]; koh(k, (1.1, 0, .35), .8); ing3(k, (-1.1, 0, .4), 6, .3); bs3(k, (-.75, 0, 1.15), 3, .1, .3); lat(k, [(.05, 0), (.07, .08), (0, .3)], COPPER, 5, (0, 4.55, z))
def balg(k, p, ry=0, s=1.):
    """Blasebalg"""
    with k.at(p, ry, s): [bx(k, BAS2, (e * .2, 0, 0), (.06, .3, .08)) for e in (1, -1)]; k.add([(-.2, .3, -.3), (.2, .3, -.3), (.05, .3, .3), (-.05, .3, .3), (-.2, .56, -.3), (.2, .56, -.3), (.05, .38, .3), (-.05, .38, .3)], [(4, 7, 6, 5), (3, 2, 6, 7), (2, 1, 5, 6), (0, 3, 7, 4), (1, 0, 4, 5)], 0x8a5a38); bx(k, COPPER, (0, .57, -.12), (.36, .03, .36), (-.28, 0, 0)); k.rod(COPPER, (0, .34, .28), (0, .34, .5), .035, 5, .6)
def tieg(k, p, s=1.):
    """Schmelztiegel am Dreibein mit glühendem Metall"""
    with k.at(p, 0, s): [k.rod(EIS, (math.sin(a) * .34, 0, math.cos(a) * .34), (0, .95, 0), .025, 4) for a in (.5, 2.6, 4.7)]; chain(k, (0, .92, 0), (0, .5, 0), 0, 3, EIS, .05); lat(k, [(.08, .14), (.18, .22), (.2, .44)], BAS2, 8, cap=GLUT); disc_(k, GLUT, (0, .445, 0), .17, 8); k.mark('fire', (0, .5, 0))
def b3_arms_0(k):                                                       # Waffenschmiede: großer Ofen, Amboss, Klingenständer
    gnd(k, 2.9, 2.9, 0x6f6661, stc=BAS3); ba(k, (-.3, 0, -.85), 1.5, 1.25, .95, n=14); kd(k, (-.3, 1.25, -.85), 1.4, .88, .5, lambda u, r, i: i != 2 and abs(u - .5) < .2, over=.12); lu3(k, (-.3, .08, -.4), 0, .62, .66); k.mark('fire', (-.3, .3, -.2)); sl3(k, (.75, 0, -.95), .3, 2.45); bx(k, BAS2, (.75, 0, -.62), (.42, .55, .2)); qd(k, GLUT, (.75, .12, -.51), (.24, .3), 'g'); gl3(k, ((-.3, -.22), (-.3, .25), (-1.05, .4)), .12)
    dach3(k, (.72, 0, .0), 1.1, .85, 1.2, 1.0, 5); amb(k, (.3, 0, .5), .3); balg(k, (.95, 0, .05), PI * .95, .9); stand_(k, (-.75, 0, 1.05), .1, .95, 'sword', 5, BAS2); [(rng(k, EIS, (x, .24, 1.1), .17, .04, 10), disc(k, T, (x, .24, 1.145), .13, 10)) for x in (.35, .75)]; lat(k, [(.08, 0), (.085, .08), (0, .17)], [EIS, COPPER], 6, (1.15, 0, .8)); lat(k, [(.08, 0), (.085, .08), (0, .17)], [EIS, COPPER], 6, (1.2, 0, 1.08)); tieg(k, (-1.1, 0, .35), .8); ing3(k, (1.2, 0, .45), 3, .2); mast(k, (-1.22, 0, -.5), 1.65, .6, .42, knob=COPPER)
def phi3(k, p, c, s=1., kind=0):
    """Leuchtender Glaskolben"""
    with k.at(p, 0, s): lat(k, [(.07, 0), (.11, .07), (.04, .17), (.05, .22)] if kind == 0 else [(.1, 0), (.03, .18), (.04, .24)], c, 7, m='g', cap=False); lat(k, [(.05, .2), (.05, .25)], COPPER, 6)
def b3_know_0(k):                                                       # Alchemistenhaus: Kupferkuppel mit Linse, Destille, Glaskolben
    gnd(k, 2.9, 2.9, G3, stc=BAS3); z = -.5; ba(k, (-.15, 0, z), 1.75, .95, 1.5, n=16); lat(k, [(.74, 0), (.7, .22), (.76, .24), (.76, .34)], [BAS3, COPPER], 12, (-.15, .94, z)); kup(k, (-.15, 1.26, z), .72, .7, (0xbd7248, GRUE, 0x9c5a35, T), 12, 3, tip=False); lat(k, [(.1, 0), (.1, .2), (0, .34)], [GLUT, COPPER], 6, (-.15, 1.94, z), m=None)
    with k.at((.05, 1.55, z + .55), .35, 1, -.5): lat(k, [(.14, -.1), (.14, .28), (.2, .3), (.2, .4)], [COPPER, COPPER2, GOLD], 9, rx=PI / 2, cap=0x8fd8ee)
    lu3(k, (-.15, .02, z + .73), 0, .44, .64, leaf=EIS); [lu3(k, (-.15 + e * .58, .3, z + .72), 0, .22, .36, c=0x9af0a8 if e > 0 else 0xc89aff) for e in (1, -1)]; lat(k, [(.22, 0), (.27, .2), (.2, .42), (.06, .52), (.06, .62)], COPPER, 9, (1.0, 0, -.25)); rohr(k, [(1.0, .6, -.25), (1.02, .8, -.1), (1.1, .62, .25), (1.1, .34, .42)]); lat(k, [(.12, 0), (.14, .1), (.05, .3)], 0x9af0a8, 8, (1.1, 0, .45), m='g', cap=COPPER); qd(k, GLUT, (1.0, .04, .02), (.2, .12), 'g')
    table(k, (.4, 0, 1.05), .95, .36, .38); [phi3(k, (.05 + i * .22, .39, 1.05), c, 1, i % 2) for i, c in enumerate((0x9af0a8, 0xff9a5a, 0xc89aff, 0x8fd8ee))]; tep(k, (-.75, 0, .95), .75, .6, .1, T, COPPER); book(k, (-.75, .08, .95), .75, .25, 0); sl3(k, (-1.15, 0, -.95), .16, 1.9, n=6); mast(k, (1.2, 0, -.95), 1.6, .6, .42, knob=COPPER); koh(k, (1.2, 0, .85), .6, False); bs3(k, (-1.2, 0, .35), 3, .1, .35)
# ---------- Kaserne
def hal3(k, p, w, h, d, rh, band=None, ry=0, n=None, over=.15, rows=2, door=0., fen=(), c=BAS, e=None, tw=.27):
    """Halle: Basaltbau mit Kupferdach, Eisentor bei x = door (None = keins), Glutfenster bei fen"""
    with k.at(p, ry): ba(k, (0, 0, 0), w, h, d, n=n, c=c); kd(k, (0, h, 0), w * .93, d * .93, rh, band, over, rows, tw, e=e); door is not None and lu3(k, (door, .02, d / 2 - .01), 0, .5, min(.72, h - .18), leaf=EIS); [lu3(k, (x, h * .36, d / 2 * .965), 0, .26, .36) for x in fen]
B3a, B3b = (lambda a=.16: lambda u, r, i: i != 2 and abs(u - .5) < a), (lambda c=.27, a=.08: lambda u, r, i: i != 2 and abs(abs(u - .5) - c) < a)
def ring3(k, c, w, d, n=3, h=.42):
    """Übungsplatz aus Asche zwischen Basaltpfosten, dazwischen Ketten"""
    with k.at(c):
        sand(k, (0, 0, 0), w, d, 0x9a8a7c); P = [(-w / 2, -d / 2), (-w / 2, d / 2), (w / 2, d / 2), (w / 2, -d / 2)]; Q = [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for a, b in zip(P, P[1:]) for i in range(n)] + [P[-1]]
        [(bx(k, BAS, (x, 0, z), (.15, h, .15)), k.cone(COPPER, (x, h, z), .11, .09, 4, ph=PI / 4)) for x, z in Q]; [chain(k, (a[0], h * .8, a[1]), (b[0], h * .8, b[1]), .1, 4, EIS, .045) for a, b in zip(Q, Q[1:])]
def b3_barracks_0(k):                                                   # Wehrhof der Schmiede: Basalthalle, Übungsfeld mit Eisenfiguren
    gnd(k, 4.35, 4.35, G3, stc=BAS3); hal3(k, (-.3, 0, -1.4), 3.2, 1.0, 1.35, .85, B3b(), door=-.1, fen=(-1.1, .95)); sl3(k, (1.6, 0, -1.45), .27, 2.2); bx(k, BAS2, (1.6, 0, -1.12), (.4, .55, .2)); qd(k, GLUT, (1.6, .12, -1.01), (.22, .3), 'g'); zr3(k, (-.4, .86, -.72), .15); ring3(k, (.05, 0, .95), 2.3, 1.5, 2); [man3(k, (x, .06, z), r) for x, z, r in ((-.6, .85, .3), (.15, 1.15, 0), (.8, .75, -.4))]
    stand_(k, (-1.75, 0, .55), PI / 2 - .2, .95, 'sword', 4, BAS2); stand_(k, (1.85, 0, .55), -PI / 2 + .2, .9, 'spear', 4, BAS2); [mast(k, (x, 0, z), 1.95, .78, .5, knob=COPPER) for x, z in ((-2.0, -.35), (2.0, -.35))]; tieg(k, (-1.75, 0, 1.5), .95); koh(k, (1.8, 0, 1.45), 1.0); ing3(k, (1.5, 0, 1.9), 6, .3); bs3(k, (-1.3, 0, 1.95), 3, .11, .35); k.mark('spots', (.1, .06, 1.0), PI)
def tur3(k, p, r=.55, h=1.9, dh=.85, flag=False, fen=(0,), ph=PI / 6):
    """Sechseckturm mit Kupferhelm"""
    with k.at(p): lat(k, [(r * 1.15, 0), (r * 1.12, .2), (r, .22), (r * .88, h - .14), (r * .98, h - .12), (r * .98, h)], [BAS2, BAS2, BAS, COPPER, BAS2], 6, ph=ph); cf(k, KUP, (0, h, 0), r * 1.22, dh, 6, 2, lambda i, j: i % 2 == 0, ph, COPPER, 2); q = r * .93 * math.cos(PI / 6) - .02; [lu3(k, (math.sin(a) * q, h * .58, math.cos(a) * q), a, .16, .34, git=False) for a in fen]; [pl(k, mix(BAS3, BAS2, k.R()), (k.R(-.1, .1), y, r * .985 * math.cos(PI / 6) - .01 - y / h * .1 * r), (.26, .13, .035)) for y in (.3, .62)]; flag and mast(k, (0, h + dh, 0), .55, .55, .36, knob=COPPER)
def b3_barracks_1(k):                                                   # Eiserne Kaserne: Torhalle zwischen Sechsecktürmen, Kettenring
    gnd(k, 4.45, 4.45, G3, stc=BAS3); hal3(k, (0, 0, -1.4), 3.0, 1.25, 1.4, .8, B3b(.3, .07), door=None, n=16); ba(k, (0, 0, -.75), 1.25, 1.55, .9, n=8); kd(k, (0, 1.55, -.75), 1.16, .84, .6, B3a(.22)); lu3(k, (0, .02, -.31), 0, .68, .95, leaf=EIS); zr3(k, (0, 1.2, -.27), .17); [tur3(k, (e * 1.65, 0, -.95), .56, 2.0, .95, True) for e in (1, -1)]; [lu3(k, (e * .9, .42, -.73), 0, .24, .4) for e in (1, -1)]; [sl3(k, (e * .85, 1.3, -1.9), .2, 1.3) for e in (1, -1)]; [hang(k, (e * 1.65, 1.0, -.42), .42, .75, rod=COPPER) for e in (1, -1)]
    ring3(k, (0, 0, 1.15), 2.3, 1.3, 2); [man3(k, (x, .06, z), r) for x, z, r in ((-.65, 1.05, .3), (.1, 1.4, 0), (.75, 1.0, -.4))]; stand_(k, (-1.75, 0, .75), PI / 2 - .2, .95, 'sword', 5, BAS2); stand_(k, (1.8, 0, .75), -PI / 2 + .2, .9, 'axe', 4, BAS2); gl3(k, ((-1.1, -.25), (-1.0, .2), (-.45, .25)), .12); gl3(k, ((1.1, -.25), (1.0, .2), (.45, .25)), .12); koh(k, (1.8, 0, 1.6), .95); tieg(k, (-1.75, 0, 1.65), .9); ing3(k, (1.45, 0, 2.0), 6, .2); k.mark('spots', (0, .06, 1.2), PI)
# ---------- Schießplatz
def ziel3(k, p, ry=0, s=1., b=1):
    """Eiserne Scheibe an Ketten im Rahmen"""
    with k.at(p, ry, s): [k.beam(BAS2, (e * .44, 0, 0), (e * .44, 1.12, 0), .09, .09, 0) for e in (1, -1)]; k.beam(BAS2, (-.5, 1.1, 0), (.5, 1.1, 0), .1, .1, 0); [bx(k, BAS3, (e * .44, 0, 0), (.2, .1, .34)) for e in (1, -1)]; [chain(k, (e * .2, 1.08, 0), (e * .2, .8, .03), 0, 3, EIS, .045) for e in (1, -1)]; k.st.append(k.st[-1] @ Matrix_((0, .5, 0))); rng(k, EIS, (0, 0, -.02), .37, .06, 10); rings(k, .37, .05); arrows(k, ((.06, .03), (-.1, .06))) if b else None; k.st.pop()
def armb(k, p, ry=0, s=1.):
    """Armbrust auf Ständer"""
    with k.at(p, ry, s): [k.beam(BAS2, (e * .2, 0, -.1), (0, .5, 0), .05, .05, 0) for e in (1, -1)]; k.beam(BAS2, (0, 0, .28), (0, .5, 0), .05, .05, 0); bx(k, WOOD, (0, .5, -.02), (.08, .08, .62)); k.tube(EIS, [(-.36, .56, -.02), (-.2, .57, -.2), (0, .57, -.26), (.2, .57, -.2), (.36, .56, -.02)], .025, 4); k.rod(0xf2ede0, (-.36, .56, -.02), (.36, .56, -.02), .008, 3); k.rod(STEEL, (0, .6, -.36), (0, .6, .1), .014, 3)
def b3_range_0(k):                                                      # Armbrustbahn: Eisenscheiben an Ketten, Kugelfang aus Basaltsäulen
    gnd(k, 4.35, 4.35, 0x857a72, stc=BAS3); hal3(k, (-1.4, 0, -1.2), 1.25, .95, 1.4, .65, B3a(.2)); sl3(k, (-1.85, .6, -1.65), .16, 1.35, n=6); [lat(k, [(.17, 0), (.17, h)], mix(BAS, BAS3, k.R()), 6, (-.35 + i * .33, 0, -1.95), PI / 6, cap=BAS3) for i, h in enumerate((.6, .85, 1.0, .75, 1.05, .9, 1.1, .7))]; [ziel3(k, (x, 0, z), 0, .98) for x, z in ((-.15, -1.35), (.85, -1.2), (1.8, -1.35))]; [bx(k, 0xd8cfc4, (.35 + i * .95, .03, -.15), (.07, .025, 1.2)) for i in range(2)]
    dach3(k, (.75, 0, 1.0), 2.4, .8, 1.35, 1.2, 8); bx(k, BAS, (.75, 0, 1.6), (2.4, .3, .16)); bx(k, COPPER, (.75, .29, 1.6), (2.44, .04, .2)); [armb(k, (x, 0, 1.95), 0, .75) for x in (.0, .75, 1.5)]; stand_(k, (-1.45, 0, .45), .1, 1.0, 'bow', 4, BAS2); crt(k, (-1.75, 0, 1.2), .34, .2, None, BAS2); [spr(k, (-1.2 + i * .07, .05, 1.2), (-1.14 + i * .07, .5, 1.05), WOOD, STEEL, .014) for i in range(4)]; [mast(k, (x, 0, z), 1.95, .78, .5, knob=COPPER) for x, z in ((-2.05, .3), (2.05, -.5))]; koh(k, (-1.6, 0, 1.8), .9); ing3(k, (-.9, 0, 1.75), 6, .5); k.mark('spots', (.75, 0, .5), PI)
def b3_range_1(k):                                                      # Schützenwerk: Basalthalle, Laufkette mit Scheiben, Schießbühne
    gnd(k, 4.45, 4.45, 0x857a72, stc=BAS3); hal3(k, (-1.25, 0, -1.15), 1.6, 1.3, 1.75, .8, B3b(.25, .1), fen=(-.5, .5)); zr3(k, (-1.25, 1.02, -.28), .16); sl3(k, (-1.85, .8, -1.8), .2, 1.6); bx(k, BAS, (1.0, 0, -2.0), (2.5, 1.1, .2)); bx(k, COPPER, (1.0, 1.08, -2.0), (2.54, .06, .26)); [pl(k, mix(BAS3, BAS2, k.R()), (1.0 + k.R(-1.1, 1.1), .1 + (i % 4) * .22, -1.9), (.3, .17, .04)) for i in range(12)]
    [k.beam(BAS2, (x, 0, -1.4), (x, 1.5, -1.4), .12, .12, 0) for x in (-.12, 2.05)]; k.beam(BAS2, (-.2, 1.5, -1.4), (2.12, 1.5, -1.4), .12, .12, 0); [(lat(k, [(.16, -.04), (.16, .04)], COPPER, 10, (x, 1.36, -1.27), rx=PI / 2, cap=COPPER2)) for x in (.02, 1.92)]
    for x in (.3, .95, 1.6):
        [chain(k, (x + e * .16, 1.44, -1.33), (x + e * .16, 1.0, -1.3), 0, 4, EIS, .045) for e in (1, -1)]
        with k.at((x, .72, -1.33)): rng(k, EIS, (0, 0, -.02), .31, .06, 10); rings(k, .31, .05); arrows(k, ((.06, .03),))
    ziel3(k, (1.5, 0, -.35), -.15, .9); bx(k, EIS, (.65, .38, 1.35), (2.3, .07, .9)); [bx(k, BAS, (x, 0, z), (.16, .4, .16)) for x in (-.4, .65, 1.7) for z in (1.0, 1.7)]; bx(k, BAS, (.65, .42, .95), (2.3, .28, .1)); bx(k, COPPER, (.65, .69, .95), (2.34, .04, .16)); [hang(k, (x, .4, 1.81), .5, .34, rod=COPPER) for x in (-.1, .65, 1.4)]; [armb(k, (x, .45, 1.3), 0, .75) for x in (0, .65, 1.3)]; [bx(k, BAS2, (-.68 - i * .18, 0, 1.35), (.18, .3 - i * .12, .6)) for i in range(2)]
    stand_(k, (-1.6, 0, .55), .1, .9, 'bow', 5, BAS2); [mast(k, (x, 0, z), 1.95, .78, .5, knob=COPPER) for x, z in ((-2.05, .35), (2.1, .5))]; tieg(k, (-1.6, 0, 1.6), .9); ing3(k, (-1.05, 0, 2.0), 6, .2); koh(k, (1.9, 0, 1.95), .7); k.mark('spots', (.65, .45, 1.2), PI)
# ---------- Reiterhof
def b3_stable_0(k):                                                     # Rosshof: Basaltstall mit Kupferpultdach, Eisenzaun, gepanzerte Pferde
    gnd(k, 4.4, 4.4, G3, stc=BAS3); z = -1.4; bx(k, BAS, (0, 0, z - .55), (3.9, 1.35, .16)); [bx(k, mix(BAS, BAS3, .4), (x, 0, z), (.2, 1.05, 1.15)) for x in (-1.88, -.62, .62, 1.88)]; pf(k, KUP, (0, 1.08, z - .02), 3.85, 1.1, .38, .14, 0, 3, .3, band=lambda u, i: abs(abs(u - .5) - .33) < .075, barge=COPPER2); [qd(k, 0x1f1a1a, (x, .04, z - .45), (1.05, .95)) for x in (-1.25, 0, 1.25)]; [bx(k, STRAW2, (x, 0, z), (1.0, .07, .9)) for x in (-1.25, 0, 1.25)]; [bx(k, EIS, (x, y, z + .56), (1.08, .05, .05)) for x in (-1.25, 0, 1.25) for y in (.2, .42)]; [roskopf(k, (x, .6, z + .5), c, 1.15) for x, c in ((-1.4, 0x3a3236), (1.1, 0x5a3a2c))]
    nag(k, (-.7, 0, .45), .9, 0x3a3236, 1.12, kind='war'); nag(k, (.35, 0, 1.3), -2.0, 0x5a3a2c, 1.12, kind='war'); nag(k, (1.25, 0, .3), 2.5, 0x6d676c, 1.1, kind='war'); zau3(k, (-2.0, -.5), (-2.0, 2.0)); zau3(k, (-2.0, 2.0), (-.5, 2.05)); zau3(k, (2.0, 2.0), (.8, 2.05)); zau3(k, (2.0, -.5), (2.0, 2.0)); trough(k, (-1.6, 0, .85), PI / 2, .9, EIS); amb(k, (1.5, 0, 1.4), .24); sl3(k, (1.95, .0, -1.75), .17, 1.9, n=6); [mast(k, (e * 2.02, 0, -.6), 1.95, .78, .5, knob=COPPER) for e in (1, -1)]; haystack(k, (-1.45, 0, 1.65), .45); k.mark('spots', (.2, 0, .8), PI)
def b3_stable_1(k):                                                     # Schlachtrossstall: Torbogenhalle, Hufschmiede, Eisenzaun
    gnd(k, 4.45, 4.45, G3, stc=BAS3); z = -1.4; ba(k, (.35, 0, z), 3.35, 1.1, 1.3, n=8); kd(k, (.35, 1.1, z), 3.1, 1.2, .8, B3b(.28, .08)); X = [-.95, -.1, .75, 1.6]; [(lu3(k, (x, .02, z + .63), 0, .58, .86, c=0x1f1a1a, git=False, m='v'), c and roskopf(k, (x, .58, z + .78), c, 1.15), pl(k, EIS, (x, .04, z + .72), (.56, .36, .04)), [qd(k, COPPER, (x + q, .04, z + .77), (.04, .36)) for q in (-.2, .2)]) for x, c in zip(X, (0x3a3236, 0x5a3a2c, None, 0x6d676c))]
    ba(k, (-1.6, 0, -.8), 1.05, 1.45, 1.3, n=10); kd(k, (-1.6, 1.45, -.8), .98, 1.2, .6, lambda u, r, i: i != 2 and abs(u - .5) < .22); lu3(k, (-1.6, .06, -.17), 0, .52, .6); zr3(k, (-1.6, 1.05, -.16), .17); sl3(k, (-1.9, .9, -1.7), .22, 1.75); amb(k, (-1.5, 0, .45), .28); balg(k, (-2.0, 0, .35), PI, .75); bar(k, (-1.05, 0, .25), 1.0, BAS2, 0x4f9fbf)
    nag(k, (-.45, 0, .55), .9, 0x3a3236, 1.12, kind='war'); nag(k, (.4, 0, 1.35), -2.0, 0x5a3a2c, 1.12, kind='war'); nag(k, (1.35, 0, .45), 2.5, 0x6d676c, 1.1, kind='war'); zau3(k, (2.08, -.4), (2.08, 2.05)); zau3(k, (2.08, 2.05), (.75, 2.1)); zau3(k, (-2.0, 1.1), (-2.0, 2.05)); zau3(k, (-2.0, 2.05), (-.6, 2.1)); trough(k, (1.75, 0, 1.3), PI / 2, .9, EIS); ing3(k, (-1.55, 0, 1.2), 6, .2, (EIS, STEEL)); [mast(k, (x, 0, z_), 1.95, .78, .5, knob=COPPER) for x, z_ in ((2.08, -.55), (-.75, -.55))]; koh(k, (-1.5, 0, 1.7), .7); k.mark('spots', (.4, 0, .9), PI)
# ---------- Markt
def stall3(k, p, w=1.25, ry=0, art=0):
    """Eisenstand mit Tuchdach: Barren (0), Kupfergeschirr (1) oder Klingen (2)"""
    with k.at(p, ry):
        dach3(k, (0, 0, -.1), w, .78, 1.2, .92, 6); bx(k, BAS, (0, 0, .24), (w - .12, .32, .46)); bx(k, COPPER, (0, .31, .24), (w - .06, .04, .52))
        if art == 0: ing3(k, (-w * .3, .35, .24), 6, 0, (GOLD, 0xe9c66a)); ing3(k, (w * .05, .35, .24), 6, 0); ing3(k, (w * .34, .35, .24), 3, 0, (EIS, STEEL))
        elif art == 1: [lat(k, [(.06, 0), (.12, .08), (.07, .18), (.09, .22)], (COPPER, GRUE, 0xd98a56, GOLD)[i], 7, (-w * .34 + i * w * .225, .35, .26), cap=0x2c2422) for i in range(4)]
        else: [swd(k, (-w * .34 + i * w * .17, .37, .44), 0, 0, .4, rx=-PI / 2 + .08) for i in range(5)]
def b3_market_0(k):                                                     # Erzmarkt: Barren, Kupferwaren, Klingen, Kohlekarren
    gnd(k, 4.35, 4.35, 0x857a72, stc=BAS3); hal3(k, (0, 0, -1.5), 1.9, 1.0, 1.1, .7, B3a(.18), fen=(-.62, .62)); sl3(k, (1.2, 0, -1.65), .2, 1.95); stall3(k, (-1.4, 0, -.35), 1.3, .3, 0); stall3(k, (1.4, 0, -.35), 1.3, -.3, 1); stall3(k, (-1.15, 0, 1.35), 1.35, .1, 2); karre(k, (.95, 0, 1.5), -.25, (0x2a272a, 0x3a363a), BAS2, 1.15); tieg(k, (.25, 0, .65), 1.05); [bar(k, p, 1.1, BAS2, COPPER) for p in ((1.85, 0, .75), (2.0, 0, 1.05))]; koh(k, (1.75, 0, 1.75), .9)
    ing3(k, (-.2, 0, 1.75), 6, .3); [mast(k, (e * 1.5, 0, -1.0), 1.95, .78, .5, knob=COPPER) for e in (1, -1)]; bs3(k, (-1.85, 0, -1.7), 5, .14, .75); bs3(k, (1.9, 0, -1.75), 2, .13, .5); gl3(k, ((-.35, -.75), (-.3, -.2), (.2, .2)), .1); k.mark('spots', (.1, 0, .2), PI)
def b3_market_1(k):                                                     # Kupferbörse: Säulenhalle mit großer Kuppel, Kran, Stände
    gnd(k, 4.45, 4.45, 0x857a72, stc=BAS3); z = -1.25; ba(k, (0, 0, z), 3.9, 1.15, 1.6, n=14); kd(k, (0, 1.15, z), 3.65, 1.5, .5, B3b(.36, .07), e=1.1); lat(k, [(.82, 0), (.76, .42), (.84, .46), (.84, .58)], [BAS3, COPPER], 12, (0, 1.2, z)); [lu3(k, (math.sin(a) * .77, 1.28, z + math.cos(a) * .77), a, .2, .28, .02, git=False) for a in (-.9, -.3, .3, .9)]; kup(k, (0, 1.76, z), .82, .85, (0xbd7248, T, 0x9c5a35, T), 12, 4, tip=False); lat(k, [(.16, 0), (.14, .24)], GLUT, 6, (0, 2.58, z), m='g'); lat(k, [(.24, 0), (0, .26)], COPPER, 6, (0, 2.8, z), cap=False)
    [lat(k, [(.13, 0), (.1, .1), (.09, .95), (.14, 1.06)], [COPPER, BAS3, COPPER], 6, (x, 0, z + 1.02)) for x in (-1.7, -.85, .85, 1.7)]; lu3(k, (0, .02, z + .79), 0, .72, .95, leaf=EIS); zr3(k, (0, 1.0, z + .92), .16); [lu3(k, (x, .2, z + .77), 0, .42, .56) for x in (-1.28, 1.28)]; [hang(k, (x, 1.05, z + .86), .3, .72, rod=COPPER) for x in (-.62, .62)]
    stall3(k, (-1.5, 0, .75), 1.25, .25, 0); stall3(k, (1.5, 0, .75), 1.25, -.25, 1); stall3(k, (-.75, 0, 1.7), 1.2, .0, 2); tieg(k, (.1, 0, .65), 1.0); karre(k, (1.05, 0, 1.75), -.2, (GOLD, COPPER), BAS2, 1.05); koh(k, (2.0, 0, 1.75), .7); ing3(k, (-1.95, 0, 1.75), 6, .2, (GOLD, 0xe9c66a)); [mast(k, (e * 2.05, 0, -.15), 1.95, .78, .5, knob=COPPER) for e in (1, -1)]; k.mark('spots', (.3, 0, 1.1), PI); k.mark('smoke', (0, 3.1, z))
# ---------- Heilerhaus
def b3_temple_0(k):                                                     # Aschequelle: heißes Heilbecken zwischen Basaltsäulen, Kräuterhaus
    gnd(k, 4.3, 4.3, 0x7f7a70, stc=BAS3); hal3(k, (-1.05, 0, -1.2), 1.75, .95, 1.3, .75, B3a(.2), fen=(.6,), door=-.2); heil(k, (-1.25, 1.28, -.4), .2); sl3(k, (-1.75, .7, -1.65), .18, 1.4); lat(k, [(.95, 0), (.93, .18), (.78, .18), (.76, .1)], [BAS2, COPPER, BAS2], 6, (.8, 0, .45), PI / 6, cap=0x35b890); disc_(k, 0x2fa580, (.8, .112, .45), .74, 12); k.mark('smoke', (.8, .2, .45))
    [lat(k, [(.15, 0), (.15, h)], mix(BAS, BAS3, k.R()), 6, (x, 0, z), PI / 6, cap=BAS3) for x, z, h in ((.35, -.75, 1.1), (.62, -.6, .75), (.64, -.92, 1.35), (.92, -.75, 1.05), (1.21, -.6, .6), (1.2, -.92, .95), (1.5, -.75, .7), (1.75, -.4, .5), (1.78, -.7, .85))]; rohr(k, [(.92, .85, -.7), (.92, .85, -.35), (.92, .55, -.2)], .06); qd(k, 0x8ff0cc, (.92, .16, -.19), (.1, .42), 'g')
    kessel(k, (-.45, 0, 1.2), 1.25, COPPER); [beet(k, p, .95, .42, 4, r, edge=BAS3) for p, r in (((-1.5, 0, .75), .1), ((-1.4, 0, 1.4), -.05))]; [bx(k, BAS3, (.8, 0, 1.45 + i * .18), (.8, .13 - i * .06, .18)) for i in range(2)]; [phi3(k, (-.2 + i * .2, 0, 1.75), c, 1.1, i % 2) for i, c in enumerate((0x8ff0cc, 0xd8f0a0))]; [mast(k, (x, 0, z), 1.8, .74, .48, knob=COPPER) for x, z in ((-2.0, -.2), (1.95, .9))]; tep(k, (1.55, 0, 1.6), .5, .75, .2, T, COPPER); bs3(k, (-1.7, 0, 1.95), 3, .1, .3); k.mark('spots', (.1, 0, 1.3), PI)
def b3_temple_1(k):                                                     # Badehaus der Heiler: drei Kupferkuppeln über leuchtendem Quellwasser
    gnd(k, 4.45, 4.45, 0x7f7a70, stc=BAS3); z = -1.0; ba(k, (0, 0, z), 3.2, 1.15, 1.9, n=18); M = 0x7fe6c0
    for x, r, h, C, f in ((0, .82, .95, (0xbd7248, T, GRUE, T), 4), (-1.12, .45, .5, (GRUE, 0x9c5a35), 2), (1.12, .45, .5, (GRUE, 0x9c5a35), 2)): lat(k, [(r * 1.02, 0), (r * .96, r * .5), (r * 1.06, r * .55), (r * 1.06, r * .7)], [BAS3, COPPER], 12 if r > .5 else 8, (x, 1.13, z)); kup(k, (x, 1.13 + r * .68, z), r, h, C, 12 if r > .5 else 8, 4 if r > .5 else 3, tip=False); lat(k, [(.1, 0), (.09, .16)], M, 6, (x, 1.13 + r * .7 + h, z), m='g'); lat(k, [(.17, 0), (0, .2)], COPPER, 6, (x, 1.28 + r * .7 + h, z), cap=False); r > .5 and [lu3(k, (math.sin(a) * .79, 1.18, z + math.cos(a) * .79), a, .22, .3, .02, M, git=False) for a in (-.9, -.3, .3, .9)]
    ba(k, (0, 0, .05), 1.15, 1.35, .6, n=4); kd(k, (0, 1.35, .05), 1.08, .56, .45, B3a(.22), over=.12); lu3(k, (0, .02, .34), 0, .48, .72, leaf=0x3f6a60); heil(k, (0, 1.06, .33), .15); [lu3(k, (e * 1.05, .3, -.1), 0, .34, .5, c=M) for e in (1, -1)]; [hang(k, (e * 1.45, 1.02, -.05), .28, .75, rod=COPPER) for e in (1, -1)]; becken(k, (0, 0, 1.35), .5, 0, .85, BAS3); qz(k, 0x35b890, (0, .185, 1.35), (.63, .78), 'g'); k.mark('smoke', (0, .25, 1.35)); [beet(k, (e * 1.4, 0, zz), 1.0, .4, 4, edge=BAS3) for e in (1, -1) for zz in (.75, 1.35)]
    [(bx(k, BAS, (e * .62, 0, 1.95), (.2, .5, .2)), lat(k, [(.09, 0), (.13, .1)], COPPER, 6, (e * .62, .5, 1.95), cap=False), k.cone(M, (e * .62, .55, 1.95), .08, .22, 5, m='g')) for e in (1, -1)]; [mast(k, (e * 2.0, 0, 1.75), 1.6, .7, .45, knob=COPPER) for e in (1, -1)]; sl3(k, (-1.7, .6, -1.75), .17, 1.6, n=6); bs3(k, (1.55, 0, 1.95), 3, .1, .35); bs3(k, (-1.55, 0, 1.95), 3, .1, .35); k.mark('spots', (0, 0, 2.0), PI)
# ---------- Belagerungswerk, Speicher, Köhlerei, Schacht
def b3_siege_0(k):                                                      # Geschützwerk: Blide mit Eisengewicht in Arbeit, Portalkran, Esse
    gnd(k, 4.45, 4.45, 0x766d68, stc=BAS3); hal3(k, (-1.35, 0, -1.5), 1.5, 1.05, 1.1, .7, B3a(.2)); sl3(k, (-2.0, 0, -.75), .19, 1.9); stp(k, (.45, 0, -1.95), 3, 4, 1.5, .1, 0, WOOD2, CUT)
    with k.at((.5, 0, .15), .2):
        [k.beam(BLK2, (e * .5, .12, -1.1), (e * .5, .12, 1.15), .13, .14, 0) for e in (1, -1)]; [k.beam(BLK2, (-.62, .12, z), (.62, .12, z), .11, .11, 0) for z in (-1.0, 0, 1.05)]; [k.beam(0x7a5638, (e * .5, .15, z), (e * .26, 1.5, 0), .1, .1, 0) for e in (1, -1) for z in (-.75, .75)]; [bx(k, EIS, (e * .27, 1.4, 0), (.12, .24, .26)) for e in (1, -1)]; k.rod(EIS, (-.42, 1.52, 0), (.42, 1.52, 0), .05, 6)
        k.beam(CUT, (0, 1.25, .75), (0, 2.25, -1.45), .11, .12, 0); [k.beam(EIS, (0, 1.52 + f * .5 - .02, -f * 1.1), (0, 1.52 + f * .5 + .04, -f * 1.1 - .12), .15, .16, 0) for f in (.35, .85)]; bx(k, EIS, (0, .52, .82), (.5, .55, .42)); bx(k, COPPER, (0, .62, .82), (.54, .07, .46)); bx(k, COPPER, (0, .92, .82), (.54, .07, .46)); k.beam(EIS, (0, 1.05, .8), (0, 1.3, .72), .08, .08, 0); zr3(k, (0, .8, 1.04), .13); k.rod(ROPE, (0, 2.24, -1.43), (0, 1.15, -1.35), .02, 4)
        k.add([(-.16, 1.2, -1.35), (.16, 1.2, -1.35), (0, 1.1, -1.5), (0, 1.1, -1.2)], [(0, 3, 1), (1, 2, 0), (1, 3, 0), (0, 2, 1)], HIDE); k.rod(BLK2, (-.55, .5, -.8), (.55, .5, -.8), .07, 6); [k.beam(EIS, (.62, .5 - math.cos(a) * .22, -.8 - math.sin(a) * .22), (.62, .5 + math.cos(a) * .22, -.8 + math.sin(a) * .22), .04, .04, 0) for a in (0, PI / 2)]
    [k.ball(mix(BAS2, BAS3, k.R()), (1.65 + x, y, 1.45 + z), .16, 0, .1) for x, y, z in ((0, .15, 0), (.32, .15, .05), (.15, .15, .3), (.16, .4, .12))]; table(k, (-1.4, 0, .1), .9, .4, .38); [bx(k, EIS, (-1.65 + i * .17, .41, .1), (.06, .05, .26), (0, i * .3, 0)) for i in range(4)]; tieg(k, (-1.35, 0, 1.0), 1.1); ing3(k, (-.75, 0, 1.75), 6, .3, (EIS, STEEL)); rad(k, (-1.75, .3, 1.7), .3, .5, .2, BLK2, .09, EIS); koh(k, (1.9, 0, -.7), 1.0); [mast(k, (x, 0, z), 1.95, .78, .5, knob=COPPER) for x, z in ((-2.05, .3), (2.0, -1.4))]; dach3(k, (-1.4, 0, .1), 1.2, .8, 1.3, 1.1, 5); k.mark('spots', (-.4, 0, 1.3), PI)
def b3_store_0(k):                                                      # Kupfersilos auf Basaltsockel, Förderrohr, Sackwaage
    gnd(k, 4.35, 2.85, G3, stc=BAS3); bx(k, BAS, (-.75, 0, -.5), (2.6, .22, 1.35)); [pl(k, mix(BAS3, BAS2, k.R()), (-1.85 + i * .44, .03, .175), (.38, .16, .035)) for i in range(6)]
    for x, r, h, t in ((-1.4, .56, 1.1, T), (-.15, .6, 1.35, T)): lat(k, [(r, .2), (r, .2 + h * .45), (r * 1.04, .22 + h * .45), (r * 1.04, .3 + h * .45), (r, .32 + h * .45), (r, .2 + h), (r * 1.1, .2 + h), (r * .25, .2 + h + r * .75), (0, .2 + h + r * .8)], [0xbd7248, 0x9c5a35, 0x9c5a35, 0x9c5a35, 0xbd7248, COPPER2, t, COPPER], 10, (x, 0, -.55)); [pl(k, GRUE, (x + math.sin(a) * r * .95, .24, -.55 + math.cos(a) * r * .95), (.1, h * .4, .012), a) for a in (-.63, .31)]; lu3(k, (x, .24, -.55 + r * .93), 0, .26, .34, leaf=EIS)
    rohr(k, [(-1.4, 1.65, -.55), (-.95, 1.95, -.55), (-.15, 2.0, -.55)], .06); ladder(k, (-.78, .2, .22), (-.78, 1.35, -.2)); dach3(k, (1.4, 0, -.55), 1.25, 1.1, 1.25, 1.05, 5); [sck(k, p, 1.25) for p in ((1.1, 0, -.75), (1.45, 0, -.8), (1.75, 0, -.7), (1.25, 0, -.4))]; bar(k, (.9, 0, .55), 1.2, BAS2, COPPER); bar(k, (1.2, 0, .75), 1.1, BAS2, COPPER)
    k.beam(EIS, (1.75, 0, .7), (1.75, .75, .7), .06, .06, 0); k.beam(EIS, (1.45, .74, .7), (2.05, .74, .7), .05, .05, 0); [(k.rod(EIS, (1.75 + e * .27, .72, .7), (1.75 + e * .27, .4, .7), .012, 3), lat(k, [(.05, .34), (.12, .4)], COPPER, 7, (1.75 + e * .27, 0, .7), cap=COPPER2)) for e in (1, -1)]; crt(k, (-1.75, 0, .75), .34, .2, None, BAS2); [sck(k, p, 1.2) for p in ((-1.3, 0, .75),)]; mast(k, (-2.0, 0, .35), 1.75, .7, .45, knob=COPPER); bs3(k, (.35, 0, 1.0), 3, .1, .3); k.mark('spots', (.2, 0, .7), PI)
def meil(k, p, r=.6, h=.75):
    """Kohlenmeiler: Erdkuppel mit Glutlöchern"""
    with k.at(p): lat(k, [(r, 0), (r * .92, h * .42), (r * .6, h * .82), (r * .2, h)], [0x5d4f45, 0x6b5b4e, 0x4d433d], 9, cap=GLUT); disc_(k, GLUT, (0, h + .005, 0), r * .2, 8); [lu3(k, (math.sin(a) * r * .93, .04, math.cos(a) * r * .93), a, .16, .2, .02, f=BAS2, git=False) for a in (-.75, .1, .95)]; k.mark('smoke', (0, h + .1, 0)); [pl(k, 0x7d6a5a, (math.sin(a) * r * .9, h * .3, math.cos(a) * r * .9), (.2, .12, .05), a) for a in (-.3, .55)]
def b3_wood_0(k):                                                       # Köhlerei: Meiler, Stämme, Kohlenschuppen mit Kupferdach
    gnd(k, 4.35, 2.85, 0x7d746a, stc=BAS3); stp(k, (1.0, 0, -.85), 4, 5, 1.8, .115, 0, BARK, 0x7a5638); [bx(k, BAS2, (x, 0, -.18), (.1, .75, .1)) for x in (.35, 1.65)]; meil(k, (-.5, 0, -.5), .68, .85); meil(k, (.35, 0, .55), .5, .62); x, z = -1.6, -.75; bx(k, BAS, (x, 0, z - .4), (1.0, .95, .12)); [bx(k, BAS, (x + e * .46, 0, z), (.12, .85, .85)) for e in (1, -1)]; pf(k, KUP, (x, .88, z), 1.0, .95, .25, .1, 0, 2, .25, band=lambda u, i: abs(u - .5) < .28, barge=COPPER2); koh(k, (x, 0, z + .05), 1.5, False)
    karre(k, (-1.35, 0, .65), .25, (0x2a272a, 0x3a363a), BAS2, 1.05); lat(k, [(.2, 0), (.17, .26)], BARK, 8, (1.25, 0, .6), cap=CUT); axe(k, (1.22, .22, .6), .5, .5, .6); [lg(k, (x_, 0, z_), .42, .06, r, BARK) for x_, z_, r in ((1.6, .75, .5), (1.75, .45, -.3))]; [mast(k, (q, 0, w), 1.75, .7, .45, knob=COPPER) for q, w in ((-2.0, .15), (2.05, .1))]; dach3(k, (1.45, 0, .65), 1.0, .7, 1.1, .95, 4); k.mark('spots', (-.35, 0, .8), PI)
def b3_stone_0(k):                                                      # Förderturm mit Eisenrad über glühendem Schacht, Lore, Erz
    gnd(k, 4.35, 2.85, 0x766d68, stc=BAS3); x, z = -.55, -.45; lat(k, [(.72, 0), (.7, .2), (.5, .2), (.48, .05)], [BAS, BAS3, BAS2], 8, (x, 0, z), PI / 8); disc_(k, GLUT, (x, .08, z), .5, 8); k.mark('fire', (x, .2, z)); [k.beam(BAS2, (x + a * .72, 0, z + b * .55), (x + a * .22, 1.85, z + b * .16), .1, .1, 0) for a in (1, -1) for b in (1, -1)]; [k.beam(EIS, (x - .56, .6, z + b * .42), (x + .56, .6, z + b * .42), .06, .06, 0) for b in (1, -1)]; k.beam(EIS, (x - .4, 1.2, z + .3), (x + .4, 1.2, z + .3), .06, .06, 0)
    with k.at((x, 2.0, z)): rad(k, (0, 0, 0), .5, PI / 2, 0, EIS, .1, COPPER); [k.beam(EIS, (math.cos(a) * -.46, math.sin(a) * -.46, .062), (math.cos(a) * .46, math.sin(a) * .46, .062), .05, .03, 0) for a in (.4, 1.45, 2.5)]; [k.beam(BAS2, (a * .25, -.14, b * .16), (0, .0, b * .12), .06, .06, 0) for a in (1, -1) for b in (1, -1)]; k.rod(EIS, (0, 0, -.2), (0, 0, .2), .04, 5)
    k.rod(EIS, (x - .49, 2.0, z), (x - .2, .5, z), .016, 3); k.rod(EIS, (x + .3, 2.4, z), (x + 1.6, 1.15, z - .1), .016, 3); bx(k, COPPER, (x - .2, .32, z), (.24, .22, .24)); hang(k, (x, 1.22, z + .37), .56, .62, rod=COPPER); [mast(k, (x + e * .3, 1.75, z), 1.05, .55, .36, knob=COPPER) for e in (1,)]
    hal3(k, (1.35, 0, -.65), 1.25, .85, 1.0, .5, B3a(.22), n=6, over=.12); sl3(k, (1.8, .6, -1.0), .15, 1.3, n=6); [k.rock(c, (a, 0, b), r, 9) for a, b, r, c in ((-1.75, -.95, .42, BAS), (-1.35, -1.15, .34, BAS3), (-1.9, -.45, .3, BAS2))]; [k.ball(GOLD, q, .07, 0, .2) for q in ((-1.6, .36, -.7), (-1.85, .3, -.28), (-1.4, .34, -.95))]
    [k.beam(EIS, (-.3 + e * .15, .03, .25), (.75 + e * .05, .03, 1.15 + e * -.14), .03, .03, 0) for e in (1, -1)]
    with k.at((.25, .05, .72), .85): k.add([(-.17, .08, -.24), (.17, .08, -.24), (.17, .08, .24), (-.17, .08, .24), (-.23, .38, -.31), (.23, .38, -.31), (.23, .38, .31), (-.23, .38, .31)], [(3, 2, 6, 7), (2, 1, 5, 6), (1, 0, 4, 5), (0, 3, 7, 4), (4, 7, 6, 5)], EIS); bx(k, COPPER, (0, .34, 0), (.48, .05, .64)); [k.rock(c, (a, .36, b), .11, 7) for a, b, c in ((-.08, -.15, GOLD), (.08, 0, BAS3), (-.05, .16, GOLD))]
    ing3(k, (1.55, 0, .75), 6, -.2, (GOLD, 0xe9c66a)); [k.rock(c, (a, 0, b), r, 7) for a, b, r, c in ((-1.35, .6, .17, BAS3), (-1.05, .8, .13, GOLD), (-1.45, .95, .14, BAS))]; k.beam(BLK2, (-.75, 0, .95), (-.7, .5, .8), .045, .045, 0); k.beam(STEEL, (-.87, .48, .8), (-.53, .5, .8), .05, .05, 0); mast(k, (-2.0, 0, .3), 1.75, .7, .45, knob=COPPER); k.mark('spots', (.8, 0, .6), PI)
# ---------- Burg
def b3_castle_0(k):                                                     # Glutfeste: Basaltring mit Sechsecktürmen, Hochofen als Bergfried, Kettenbrücke
    gnd(k, 5.85, 5.85, 0x766d68, stc=BAS3); k.ao = 1.2; k.aos = .5; R = 2.15
    for x, z, L, r in ((0, -R, 4.3, 0), (-R, 0, 4.3, -PI / 2), (R, 0, 4.3, PI / 2), (-1.5, R, 1.5, 0), (1.5, R, 1.5, 0)):
        with k.at((x, 0, z), r): bx(k, BAS, (0, 0, 0), (L, 1.4, .5)); bx(k, BAS2, (0, 0, 0), (L, .2, .62)); bx(k, COPPER, (0, 1.36, .02), (L, .07, .58)); n = int(L / .36); [pl(k, mix(BAS3, BAS2, k.R()), (k.R(-.45, .45) * L, .22 + (i % 5) * .21, .25), (k.R(.28, .42), .17, .04)) for i in range(int(L * 5))]; [(bx(k, BAS3, (-L / 2 + L * (i + .5) / n, 1.42, .2), (.2, .17, .13)), k.cone(EIS, (-L / 2 + L * (i + .5) / n, 1.58, .2), .035, .16, 3)) for i in range(n)]
    for sx in (1, -1):
        for sz in (1, -1):
            with k.at((sx * R, 0, sz * R)):
                lat(k, [(.8, 0), (.78, .25), (.68, .27), (.56, 2.15), (.64, 2.17), (.64, 2.27), (.76, 2.42), (.78, 2.42), (.78, 2.72), (.66, 2.72), (.66, 2.5)], [BAS2, BAS2, BAS, COPPER, COPPER, BAS2, BAS3, BAS3, COPPER, BAS2], 6, ph=0., cap=BAS3); [k.rod(EIS, (math.sin(a) * .64, 2.7, math.cos(a) * .64), (math.sin(a) * .64, 3.15, math.cos(a) * .64), .05, 4) for a in [i / 6 * TAU for i in range(6)]]; cf(k, KUP, (0, 3.12, 0), .84, 1.0, 6, 3, lambda i, j: i % 2 == 1, 0., COPPER, 2)
                for a in (PI / 6, -PI / 6, PI / 2 * sx):
                    with k.at((0, 0, 0), a): lu3(k, (0, 1.45, .52), 0, .13, .4, git=False); sz > 0 and abs(a) < 1 and (hang(k, (0, 2.68, .69), .44, .68, rod=COPPER), [pl(k, mix(BAS3, BAS2, k.R()), (k.R(-.12, .12), y, .59 - y * .055), (.26, .15, .035)) for y in (.45, .85, 1.15)])
                lat(k, [(.1, 2.5), (.22, 2.72)], COPPER, 7, cap=False); k.cone(GLUT, (0, 2.66, 0), .17, .36, 5, m='g')
    ba(k, (0, 0, R), 1.75, 2.15, 1.0, n=16, t=.95); kd(k, (0, 2.15, R), 1.65, .95, .6, B3b(.25, .12), over=.12); lu3(k, (0, .02, R + .5), 0, 1.02, 1.4, c=0x1b1514, git=False, m='v'); [qd(k, EIS, (x, .04, R + .6), (.055, 1.3 if abs(x) < .3 else 1.0)) for x in (-.4, -.2, 0, .2, .4)]; [qd(k, EIS, (0, y, R + .606), (1.0, .05)) for y in (.35, .75, 1.1)]; qd(k, GLUT, (0, .04, R + .585), (.96, .22), 'g'); zr3(k, (0, 1.78, R + .49), .2); [hang(k, (e * .72, 1.75, R + .53), .24, 1.15, rod=COPPER) for e in (1, -1)]; bx(k, BLK2, (0, 0, R + .66), (1.1, .07, .34)); [chain(k, (e * .58, 1.35, R + .5), (e * .5, .1, R + .78), .04, 5, EIS, .055) for e in (1, -1)]
    z = -.55; ba(k, (0, 0, z), 2.7, 1.75, 2.2, n=34); kd(k, (0, 1.75, z), 2.5, 2.0, .55, B3b(.33, .09), rows=2, e=.7); lat(k, [(.98, 0), (.92, .2), (.78, 1.3), (.86, 1.34), (.86, 1.46), (.96, 1.6), (.96, 1.82), (.82, 1.82)], [BAS3, BAS, COPPER, COPPER, BAS2, BAS3, COPPER], 8, (0, 1.95, z), PI / 8, cap=BAS2)
    for i in (0, 1, 2, 6, 7):
        with k.at((0, 1.95, z), i / 8 * TAU): lu3(k, (0, .35, .79 - .02 * (i % 2)), 0, .34, .66); hang(k, (0, 1.78, .9), .5, .55, rod=COPPER) if i % 2 else None
    cf(k, KUP, (0, 3.75, z), .98, 1.0, 8, 3, lambda i, j: i % 2 == 1, PI / 8, None, 2); lat(k, [(.3, 0), (.26, .55), (.34, .6), (.34, .75), (.24, .75)], [BAS, COPPER, BAS2, BAS2], 8, (0, 4.45, z), cap=False); disc_(k, GLUT, (0, 5.14, z), .26, 8); k.mark('smoke', (0, 5.3, z)); [sl3(k, (e * 1.15, 1.55, z - .75), .3, 2.6) for e in (1, -1)]; lu3(k, (0, .04, z + 1.06), 0, .66, .95, leaf=EIS); zr3(k, (0, 1.3, z + 1.06), .2); [lu3(k, (e * .85, .5, z + 1.04), 0, .32, .5) for e in (1, -1)]; [hang(k, (e * .48, 1.55, z + 1.1), .24, .85, rod=COPPER) for e in (1, -1)]; mast(k, (0, 5.1, z - .3), .75, .85, .5, knob=COPPER)
    gl3(k, ((-.85, .65), (-1.1, 1.1), (-.7, 1.45)), .13); gl3(k, ((.85, .65), (1.1, 1.1), (.7, 1.45)), .13); tieg(k, (1.45, 0, 1.2), .85); ing3(k, (-1.45, 0, 1.15), 6, .2); k.mark('spots', (0, 2.2, .4), 0)
# ---------- Hafen
def b3_harbor_0(k):                                                     # Erzhafen: schwarze Pfeiler, Lagerhaus, eiserner Drehkran mit Kupferrad
    with k.at((0, 0, -1.55)): gnd(k, 4.3, 2.8, G3, stc=BAS3)
    see(k); bx(k, BAS, (0, -.08, -.15), (4.4, .26, 1.25)); bx(k, COPPER2, (0, .06, .48), (4.46, .1, .06)); [bx(k, mix(BAS3, BAS, k.R()), (-1.94 + i * .555, .18, -.56 + j * .41), (.52, .035, .38)) for i in range(8) for j in range(3)]; [(bx(k, BAS2, (x, -1.4, .2), (.36, 1.35, .4)), bx(k, COPPER, (x, -.38, .2), (.42, .07, .46))) for x in (-1.95, -.65, .65, 1.95)]; [steg(k, e * 1.72, .78, .46, 2.95, (0x7c7077, 0x6a5f66), EIS) for e in (1, -1)]
    z = -1.75; hal3(k, (-.55, 0, z), 2.7, 1.2, 1.7, .85, B3b(.25, .12), n=20); [lu3(k, (-.55 + x, .18, z + .81), 0, .5, .74, leaf=EIS) for x in (-.85, .85)]; zr3(k, (-.55, 1.0, z + .83), .15); sl3(k, (-1.5, .9, z - .6), .22, 1.75); lat(k, [(.36, 0), (.3, 1.75), (.38, 1.8), (.38, 1.92)], [BAS, COPPER, BAS2], 6, (1.65, 0, z - .1)); lat(k, [(.22, 1.9), (.22, 2.3)], GLUT, 6, (1.65, 0, z - .1), m='g'); cf(k, KUP, (1.65, 2.28, z - .1), .42, .5, 6, 2, lambda i, j: i % 2 == 0, 0., COPPER, 1); lu3(k, (1.65, .02, z + .2), 0, .3, .5, leaf=EIS)
    x, zz = 1.3, -.3; lat(k, [(.36, .2), (.32, .42)], BAS2, 8, (x, 0, zz), cap=COPPER); k.rod(EIS, (x, .4, zz), (x, 2.1, zz), .09, 6); k.beam(EIS, (x + .4, 1.35, zz - .55), (x - .5, 2.45, zz + 1.05), .1, .12, 0); k.beam(EIS, (x, .9, zz), (x - .28, 2.15, zz + .62), .06, .06, 0); bx(k, BAS2, (x + .42, 1.1, zz - .58), (.34, .36, .32)); rad(k, (x + .02, 1.1, zz + .14), .22, PI / 2, 0, COPPER2, .07, COPPER); chain(k, (x - .48, 2.4, zz + 1.02), (x - .48, 1.05, zz + 1.02), 0, 7, EIS, .05); bx(k, EIS, (x - .48, .62, zz + 1.02), (.4, .05, .4)); ing3(k, (x - .48, .67, zz + 1.02), 6, 0); [k.rod(EIS, (x - .48 + a * .18, .66, zz + 1.02 + b * .18), (x - .48, 1.05, zz + 1.02), .012, 3) for a in (1, -1) for b in (1, -1)]
    net(k, (-1.15, .21, .25), 1.0, .6, .08, f=COPPER); ing3(k, (-1.95, .21, -.2), 6, .2, (GOLD, 0xe9c66a)); ing3(k, (-1.5, .21, -.35), 6, -.1); [bar(k, p, 1.1, BAS2, COPPER) for p in ((.15, .21, .2), (.42, .21, .05))]; koh(k, (1.95, .2, .1), .85); [lampost(k, (e * 1.98, .21, 1.9), .85) for e in (1, -1)]; [mast(k, (e * 1.72, .21, .95), 1.55, .7, .45, knob=COPPER) for e in (1, -1)]; k.mark('spots', (0, .22, .2), PI)
# ---------- Mauern
def b3_walls_c(k):
    k.ao = .6; k.aos = .5; lat(k, [(.36, 0), (.34, .16), (.28, .2), (.26, .8), (.35, .86), (.35, .98)], [BAS2, BAS2, BAS, COPPER, BAS3], 6, cap=BAS2); [pl(k, GLUT, (math.sin(a) * .222, .42, math.cos(a) * .222), (.06, .22, .012), a, 'g') for a in [(i + .5) / 6 * TAU for i in range(6)]]; lat(k, [(.33, .97), (0, 1.36)], T, 6, m='t', cap=False); lat(k, [(.05, 1.28), (0, 1.46)], COPPER, 4, cap=False)
def b3_walls_a(k):
    k.ao = .6; k.aos = .32; bx(k, BAS2, (.375, 0, 0), (.75, .16, .5)); bx(k, BAS, (.375, .1, 0), (.75, .62, .4)); [pl(k, mix(BAS3, 0x8a848c if i % 2 else BAS2, k.R()), (x, y, s * .2), (.22, .15, .03), 0 if s > 0 else PI) for s in (1, -1) for i, (x, y) in enumerate(((.13, .2), (.4, .2), (.62, .4), (.28, .4)))]; bx(k, COPPER, (.375, .7, 0), (.75, .07, .48)); [(bx(k, BAS3, (x, .76, s * .17), (.2, .13, .12)), k.cone(EIS, (x, .88, s * .17), .035, .14, 3)) for x in (.19, .56) for s in (1, -1)]
def b3_gates(k):                                                        # Gluttor: Basalttürme mit Glutschlitzen und Kupferhelmen, Ketten, Fallgatter
    gnd(k, 4.35, 1.4, 0x766d68, stc=BAS3); k.ao = .9; k.aos = .5
    for s in (1, -1):
        bx(k, BAS2, (s * 1.95, 0, 0), (.6, .16, .5)); bx(k, BAS, (s * 1.95, .1, 0), (.6, .62, .4)); bx(k, COPPER, (s * 1.95, .7, 0), (.6, .07, .48)); [(bx(k, BAS3, (s * 2.05, .76, z * .17), (.2, .13, .12)), k.cone(EIS, (s * 2.05, .88, z * .17), .035, .14, 3)) for z in (1, -1)]; x = s * 1.22
        with k.at((x, 0, 0)):
            bx(k, BAS2, (0, 0, 0), (.96, .22, 1.38)); fru(k, BAS, (0, 0, 0), .9, 2.05, 1.32, .92)
            for z in (1, -1):
                r = 0 if z > 0 else PI; [pl(k, mix(BAS3, BAS2, k.R()), (q, y, z * (.655 - y * .026)), (k.R(.2, .3), .16, .035), r) for q, y in ((-.28, .3), (.2, .3), (.3, .55), (-.2, .55), (-.3, .85), (.28, 1.1), (-.28, 1.35), (.3, 1.6), (-.3, 1.75))]; lu3(k, (0, 1.42, z * .615), r, .16, .42, git=False); hang(k, (0, 1.32, z * .7), .46, .95, r, rod=COPPER)
            bx(k, COPPER, (0, 2.02, 0), (.94, .08, 1.36)); kd(k, (0, 2.12, 0), .88, 1.28, .8, lambda u, j, i: abs(u - .5) < .2 if i % 2 == 0 else abs(u - .5) < .3, over=.1, rows=3); lat(k, [(.11, 2.85), (.1, 3.05)], GLUT, 6, m='g'); lat(k, [(.2, 3.03), (0, 3.28)], COPPER, 6, cap=False); mast(k, (0, 3.2, 0), .5, .55, .36, knob=COPPER)
    for z in (1, -1):
        r = 0 if z > 0 else PI; bx(k, BAS, (0, 1.2, z * .42), (1.66, .7, .34)); bx(k, COPPER, (0, 1.88, z * .42), (1.68, .07, .42)); bx(k, COPPER2, (0, 1.2, z * .42), (1.6, .07, .38)); [(bx(k, BAS3, (q, 1.95, z * .5), (.2, .15, .13)), k.cone(EIS, (q, 2.09, z * .5), .035, .14, 3)) for q in (-.6, -.2, .2, .6)]; [pl(k, mix(BAS3, BAS2, k.R()), (q, y, z * .585), (.26, .17, .035), r) for q, y in ((-.62, 1.32), (.62, 1.32), (-.5, 1.6), (.5, 1.6))]
        with k.at((0, 0, 0), r): zr3(k, (0, 1.56, .6), .22); [chain(k, (e * .74, 1.78, .58), (e * .25, 1.6, .64), .14, 5, EIS, .055) for e in (1, -1)]
    with k.part('door', (0, 0, 0)): [(bx(k, EIS, (x, .1, 0), (.06, 1.1, .06)), k.cone(COPPER, (x, .11, 0), .05, -.11, 4)) for x in [-.7 + i * .2 for i in range(8)]]; [bx(k, BAS2, (0, y, 0), (1.54, .06, .085)) for y in (.25, .55, .85, 1.12)]; [zr3(k, (0, .6, z * .05), .19, 0 if z > 0 else PI) for z in (1, -1)]
# ======================================================================
FIT = {'n0_castle_0': .965, 'n0_barracks_1': .98, 'n0_stable_1': .97, 'n0_market_1': .98, 'n0_barracks_0': .98, 'n2_barracks_0': .97, 'n2_barracks_1': .94, 'n2_range_0': .97, 'n2_range_1': .965, 'n2_stable_0': .98, 'n2_stable_1': .98, 'n2_market_0': .965, 'n2_market_1': .96, 'n2_siege_0': .965, 'n2_castle_0': .99, 'n3_barracks_1': .975, 'fhome_1_2': .98, 'n1_know_0': .99}      # Modelle, die knapp über ihren Bauplatz ragten
def fit(f, s):
    def g(k):
        with k.at((0, 0, 0), 0, (s, 1, s)): f(k)
    return g
ALL = {}
for _n, _f in list(globals().items()):
    if callable(_f) and len(_n.split('_')) >= 2 and _n[0] in 'hb' and _n[1:2].isdigit(): _m = ('fhome_' + _n[1:]) if _n[0] == 'h' else 'n' + _n[1:]; ALL[_m] = fit(_f, FIT[_m]) if _m in FIT else _f
