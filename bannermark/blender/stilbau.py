# Neuer Bildstil: Gebäude von Aldermark (Wohnhaus Stufe 1 in drei Fassungen, Haupthalle Stufe 3, Kaserne Stufe 2). Dicke krumme Balken, runde Steine, geschwungene Dächer aus einzelnen Schindeln in Spielerfarbe.
#   Blender -b --factory-startup --python bannermark/blender/stilbau.py      danach: node bannermark/tools/pack.mjs sb0
# Namen st_<Modell> in sb0.glb, js/assets.js legt sie über die alten Modelle (nur mit STIL.on). Vorderseite +z, Zelle 1,5, Mensch .8 hoch.
import sys, os, bpy, math; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import stil; from stil import rohr, kugel, dreh, platte, faces, LED2, STAHL, STAHL2, LEIN
from common import *; from common import T; from kit import Kit, export, rgb, tint, mix, Vector, PI, TAU
def stern(r, n=8): return [(math.sin(i * PI / n) * r * (1 if i % 2 == 0 else .45), math.cos(i * PI / n) * r * (1 if i % 2 == 0 else .45)) for i in range(2 * n)]
EICHE, EICHE2, EICHE3 = 0x6b4426, 0x85592f, 0x50321c; PUTZ, PUTZ2 = 0xf6e6c0, 0xe0cba0; FELS, FELS2, FELS3 = 0xa39c92, 0xbab2a5, 0x857e77; LADEN, LADEN2 = 0x4f7a3a, 0x3c5f2e; GLUT = 0xffcf7a; EISEN = 0x4a4d54; ZIEGEL = 0xe4e0ec
def koerper(k, V, F, C, m='v'):
    """Geschlossener Körper, Flächen nach außen gedreht; C = Farbe oder Liste je Fläche"""
    o = Vector([sum(v[i] for v in V) / len(V) for i in range(3)]); G = []
    for f in F: a, b, c = (Vector(V[f[i]]) for i in (0, 1, 2)); n = (b - a).cross(c - a); G.append(f if n.dot(a - o) > 0 else tuple(reversed(f)))
    faces(k, V, G, [rgb(c) for c in (C if isinstance(C, list) else [C] * len(F))], m)
def balken(k, a, b, w=.13, c=EICHE, d=None, krumm=.0):
    """Dicker Balken, in der Mitte leicht gebogen, Kanten stark gefast"""
    d = d or w; c = tint(c, k.R(.88, 1.12)); a, b = Vector(a), Vector(b); m = (a + b) / 2 + Vector((k.R(-1, 1), k.R(-1, 1), 0)) * krumm
    if krumm: k.beam(c, a, m, w, d, .028); k.beam(c, m, b, w * .97, d * .97, .028)
    else: k.beam(c, a, b, w, d, .028)
def stein(k, p, d, c=None, r=0): k.box(c or mix(FELS, k.pick([FELS2, FELS3, 0x9a8a78]), k.R(0, .9)), p, d, (k.R(-.05, .05), r + k.R(-.06, .06), k.R(-.05, .05)), b=min(d) * .28)
def sockel(k, w, d, h=.28, y=0, p=(0, 0), s=.36):
    """Reihe großer runder Steine rings um einen Grundriss"""
    k.box(FELS3, (p[0], y, p[1]), (w - .06, h * .92, d - .06), b=0)
    for L, ax, o in ((w, 0, d), (d, 1, w)):
        for e in (1, -1):
            n = max(2, round(L / s)); X = [-L / 2 + L * i / n + (k.R(-.07, .07) if 0 < i < n else 0) for i in range(n + 1)]
            for a, b in zip(X, X[1:]): q = (p[0] + (a + b) / 2, p[1] + e * o / 2) if not ax else (p[0] + e * o / 2, p[1] + (a + b) / 2); stein(k, (q[0], y - .03, q[1]), (b - a + .01, h * k.R(.92, 1.12), .2) if not ax else (.2, h * k.R(.92, 1.12), b - a + .01))
def kern(k, c, w, h, d, s=.42):
    """Wandkörper mit unterteilten Seiten, damit der Schatten in den Ecken bleibt und nicht die ganze Fläche dunkel macht"""
    m = max(1, round(h / s))
    for L, t, ry in ((w, d, 0), (d, w, PI / 2), (w, d, PI), (d, w, -PI / 2)):
        n = max(3, round(L / s)); V = [((i / n - .5) * L, h * j / m, t / 2) for j in range(m + 1) for i in range(n + 1)]
        with k.at((0, 0, 0), ry): F = [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)]; faces(k, V, F, [tint(c, k.R(.95, 1.05)) for _ in F])
    faces(k, [(x * w / 2, h, z * d / 2) for x, z in ((-1, 1), (1, 1), (1, -1), (-1, -1))], [(0, 1, 2, 3)], [rgb(c)])
def mauer(k, p, w, h, d, n=20, c=FELS, ecken=True):
    """Steinmauer: ruhige Fläche, einzelne runde Steine treten vor, große Ecksteine im Wechsel"""
    with k.at(p):
        kern(k, c, w, h, d)
        for _ in range(n):
            q, r = k.R(.22, .42), k.R(.14, .22); y = k.R(.04, h - r - .04); col = mix(c, k.pick([FELS2, FELS2, FELS3]), k.R(.3, .9))
            if k.r.random() < w / (w + d): k.box(col, (k.R(-.5, .5) * (w - q - .3), y, k.pick([1, 1, 1, -1]) * (d / 2)), (q, r, .1), b=.035)
            else: k.box(col, (k.pick([1, -1]) * w / 2, y, k.R(-.5, .5) * (d - q - .3)), (.1, r, q), b=.035)
        if ecken:
            m = max(2, round(h / .3))
            for i in range(m):
                for x in (1, -1):
                    for z in (1, -1): e = (i + (x > 0) + (z > 0)) % 2; k.box(mix(FELS2, c, k.R(0, .6)), (x * (w / 2 - (.12 if e else .06)), h * i / m, z * (d / 2 - (.06 if e else .12))), (.34 if e else .22, h / m * .95, .22 if e else .34), b=.035)
def dach(k, p, w, d, h, ry=0, over=.3, seite=.2, reihen=7, br=.3, sag=.16, c=ZIEGEL, m='t', giebel=PUTZ, fach=True):
    """Satteldach, First entlang x; p = Mitte auf Traufhöhe. First hängt durch, Traufe schwingt aus, jede Schindel ist ein eigener Körper. Gibt die Firsthöhe zurück"""
    Z = d / 2 + over; L = w + 2 * seite; H = lambda f: h * (1 - f) ** 1.28; f0 = (d / 2) / Z; base = H(f0)
    def S(x, f, o=0.):
        e = .002; y = H(f) - base; dy = (H(min(1, f + e)) - H(max(0, f - e))) / ((min(1, f + e) - max(0, f - e)) * Z); l = math.hypot(1, dy); return (x, y + sag * (2 * x / L) ** 2 * (1 - f * .7) + o / l, f * Z - o * dy / l)
    with k.at(p, ry):
        for s in (1, -1):
            sp = lambda q: (q[0], q[1], s * q[2]); n, m2 = 5, max(2, round(L / .7)); W = L / 2 - .03; g = lambda i, j, o: sp(S(-W + 2 * W * j / m2, i / n, o))
            for i in range(n):      # Unterdach, folgt dem Durchhang
                for j in range(m2): koerper(k, [g(i, j, -.01), g(i, j + 1, -.01), g(i + 1, j + 1, -.01), g(i + 1, j, -.01), g(i, j, -.07), g(i, j + 1, -.07), g(i + 1, j + 1, -.07), g(i + 1, j, -.07)], [(0, 1, 2, 3), (4, 5, 6, 7)] + ([(2, 3, 7, 6)] if i == n - 1 else []) + ([(0, 3, 7, 4)] if j == 0 else []) + ([(1, 2, 6, 5)] if j == m2 - 1 else []), EICHE3)
            for r in range(reihen):
                u0, u1 = r / reihen, (r + 1) / reihen; cnt = max(3, round(L / br)); sh = (.5 if r % 2 else 0); X = [-L / 2] + [-L / 2 + L * (i + sh + k.R(-.1, .1)) / cnt for i in range(0 if sh else 1, cnt)] + [L / 2]
                for a, b in zip(X, X[1:]):
                    if b - a < .05: continue
                    a += .006; b -= .006; q = k.R(-.03, .05) / reihen; fa, fb = max(0, u0 - .04), min(1.03, u1 + .03 + q); t = k.R(.035, .055); cu = min(.07, (b - a) * .28); fm = fb - (fb - fa) * .24; lo, hi = .018, .062 + k.R(0, .022)
                    O = [(a, fa, lo), (b, fa, lo), (b, fm, hi * .85), (b - cu, fb, hi), (a + cu, fb, hi), (a, fm, hi * .85)]; V = [sp(S(x, min(f, 1), o)) if f <= 1 else sp(tuple(u + v for u, v in zip(S(x, 1, o), (0, -(f - 1) * .25 * Z, (f - 1) * Z)))) for x, f, o in O]; V += [sp(S(x, min(f, 1), o - t)) if f <= 1 else sp(tuple(u + v for u, v in zip(S(x, 1, o - t), (0, -(f - 1) * .25 * Z, (f - 1) * Z)))) for x, f, o in O]
                    g = k.R(.5, .74) * (.8 + .25 * u0) * (k.pick([1, 1, 1, 1.18, .78])); cc = tint(c, g); hell = tint(c, min(1.05, g * 1.4)); koerper(k, V, [(0, 1, 2, 5), (5, 2, 3, 4), (1, 2, 8, 7), (2, 3, 9, 8), (3, 4, 10, 9), (4, 5, 11, 10), (5, 0, 6, 11)], [cc, tint(c, g * 1.07), hell, hell, hell, hell, hell], m)
        # Giebelwand mit Fachwerk, Ortgang aus dicken gebogenen Brettern
        for e in (1, -1):
            x = e * w / 2; F = [i / 8 * f0 for i in range(9)]; P = [S(x, f, -.05) for f in F]; R = [(z, y) for _, y, z in P] + [(-z, y) for _, y, z in reversed(P[1:])]; n = len(R)
            if giebel is not None: koerper(k, [(x - e * .09, y, z) for z, y in R] + [(x, y, z) for z, y in R], [tuple(range(n)), tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], giebel)
            top = P[0][1]
            if fach: balken(k, (x + e * .02, .0, -d / 2 + .05), (x + e * .02, .0, d / 2 - .05), .15); balken(k, (x + e * .02, 0, 0), (x + e * .02, top - .1, 0), .12); [balken(k, (x + e * .02, .08, s * d * .3), (x + e * .02, top * .52, s * .05), .1) for s in (1, -1)]
            for s in (1, -1):
                xe = e * (L / 2 + .01); Q = [S(xe, i / 5, .02) for i in range(6)]; Q[-1] = (Q[-1][0], Q[-1][1], Q[-1][2] + .05); Q[0] = (Q[0][0], Q[0][1], -.03)
                for a, b in zip(Q, Q[1:]): b = tuple(v + (v - u) * .12 for u, v in zip(a, b)); k.beam(tint(EICHE2, k.R(.95, 1.08)), (a[0], a[1], s * a[2]), (b[0], b[1], s * b[2]), .1, .17, .025)
        # First: dicker Balken mit Knauf an beiden Enden
        X = [-L / 2 - .1, -L / 4, 0, L / 4, L / 2 + .1]; rohr(k, EICHE2, [(x, S(max(-L / 2, min(L / 2, x)), 0)[1] + .05, 0, .085, .085) for x in X], 8, 2, up=(0, 1, 0), g=(1, 1))
        return S(0, 0)[1]
def spitzdach(k, p, r, h, reihen=6, br=.27, n=4, c=ZIEGEL, ph=0., spitze=True):
    """Spitzes Turmdach mit n Seiten, Traufe ausgeschwungen"""
    R = lambda f: r * (f ** 1.0 * .8 + .2 * f ** 3); Y = lambda f: h * (1 - f) ** 1.15
    with k.at(p):
        for s in range(n):
            with k.at((0, 0, 0), ph + s * TAU / n):
                tw = math.tan(PI / n); koerper(k, [(0, h, 0)] + [(x * tw * R(1) * .98, -.02, R(1) * .98) for x in (-1, 1)] + [(x * tw * R(.5) * .96, Y(.5) - .03, R(.5) * .96) for x in (-1, 1)] + [(0, -.02, 0)], [(0, 3, 4), (3, 1, 2, 4), (1, 2, 5)], EICHE3)
                for i in range(reihen):
                    u0, u1 = max(.02, i / reihen - .03), (i + 1) / reihen + .025; W = tw * R(min(1, u1)); cnt = max(1, round(2 * W / br)); sh = .5 if i % 2 and cnt > 1 else 0; X = [-1] + [-1 + 2 * (j + sh) / cnt for j in range(0 if sh else 1, cnt)] + [1]
                    for a, b in zip(X, X[1:]):
                        g = k.R(.5, .74) * (.82 + .2 * u0); f1 = min(1.02, u1 + k.R(-.012, .015)); w0, w1 = tw * R(u0), tw * R(f1); o0, o1 = .01, .055 + k.R(0, .02); cu = .05 if (b - a) * w1 > .16 else .02; fm = f1 - (f1 - u0) * .22; wm = tw * R(fm)
                        O = [(a * w0, Y(u0), R(u0) + o0), (b * w0, Y(u0), R(u0) + o0), (b * wm, Y(fm) + .02, R(fm) + o1), (b * w1 - cu, Y(min(1, f1)) + .02, R(f1) + o1), (a * w1 + cu, Y(min(1, f1)) + .02, R(f1) + o1), (a * wm, Y(fm) + .02, R(fm) + o1)]; V = O + [(x, y - .035, z - .035) for x, y, z in O]; cc, he = tint(c, g), tint(c, min(1.05, g * 1.4))
                        koerper(k, V, [(0, 1, 2, 5), (5, 2, 3, 4), (1, 2, 8, 7), (2, 3, 9, 8), (3, 4, 10, 9), (4, 5, 11, 10), (5, 0, 6, 11)], [cc, tint(c, g * 1.07)] + [he] * 5, 't')
        if spitze: dreh(k, GOLD, [(.07, h - .1), (.09, h), (.05, h + .06), (.07, h + .12), (.0, h + .3)], 10)
def tuer(k, p, w=.6, h=1., ry=0, c=EICHE2, bogen=True, stufe=True):
    """Rundbogentür: Bohlen, Eisenbänder, Ring, Rahmen aus runden Steinen"""
    with k.at(p, ry):
        r = w / 2; y0 = h - r; A = [(math.cos(a) * r, y0 + math.sin(a) * r) for a in [i / 8 * PI for i in range(9)]]; platte(k, EICHE3, [(r, 0)] + A + [(-r, 0)], .08, (0, 0, .0), fase=.1); n = 4
        for i in range(n):
            x0, x1 = -r + w * i / n, -r + w * (i + 1) / n; xm = (x0 + x1) / 2; t = y0 + math.sqrt(max(0, r * r - xm * xm)) - .03; k.box(tint(c, k.R(.85, 1.15)), (xm, .01, .05), (w / n - .012, t, .05), b=.014)
        [k.box(EISEN, (0, y, .08), (w * .86, .06, .025), b=.008) for y in (h * .24, h * .6)]; [k.ball(STAHL, (x * w, y, .1), .018, 0) for y in (h * .24 + .03, h * .6 + .03) for x in (-.3, -.1, .1, .3)]; kugel(k, GOLD, (r * .6, h * .42, .1), .032, 8)
        for s in (1, -1):
            for i in range(3): stein(k, (s * (r + .07), y0 * i / 3, .03), (.19, y0 / 3 * .97, .2))
        for i in range(6): a = (i + .5) / 6 * PI; k.box(mix(FELS2, FELS, k.R(0, .7)), (math.cos(a) * (r + .08) - math.cos(a) * .0, y0 + math.sin(a) * (r + .08) - .08, .03), (.19, .16, .2), (0, 0, a - PI / 2), b=.035)
        if stufe: stein(k, (0, -.02, .24), (w + .3, .1, .3)); stein(k, (0, -.04, .46), (w + .5, .08, .26))
def fenster(k, p, w=.36, h=.42, ry=0, laden=True, blumen=True):
    with k.at(p, ry):
        k.box(GLUT, (0, 0, .0), (w, h, .05), b=0, m='g'); [k.box(EICHE, (s * (w / 2 + .03), -.05, .02), (.08, h + .1, .1), b=.018) for s in (1, -1)]; k.box(EICHE2, (0, h - .01, .03), (w + .2, .09, .13), b=.02); k.box(EICHE2, (0, -.08, .04), (w + .2, .08, .15), b=.02); k.box(EICHE, (0, 0, .03), (.035, h, .03), b=0); k.box(EICHE, (0, h * .5, .03), (w, .035, .03), b=0)
        if laden:
            for s in (1, -1):
                with k.at((s * (w / 2 + .07), 0, .06), -s * .35): k.box(LADEN, (s * .1, -.03, 0), (.19, h + .04, .035), b=.012); [k.box(LADEN2, (s * .1, h * q, .02), (.17, .04, .02), b=0) for q in (.15, .75)]
        if blumen: k.box(EICHE2, (0, -.2, .15), (w + .08, .12, .14), b=.02); [k.ball(k.pick([0x5f8f3a, 0x7aa84a]), ((i / 4 - .5) * w, -.06, .15 + k.R(-.02, .03)), .06, 0) for i in range(5)]; [k.ball(k.pick([0xe2483a, 0xf3ead2, 0xf0b83a]), ((i / 5 - .5) * w, -.01 + k.R(0, .03), .19), .032, 0) for i in range(6)]
def kamin(k, p, h=1.2, w=.36):
    with k.at(p): mauer(k, (0, 0, 0), w, h, w, 7, ecken=False); k.box(FELS2, (0, h - .02, 0), (w + .14, .13, w + .14), b=.035); k.box(0x2a2320, (0, h + .1, 0), (w * .6, .02, w * .6), b=0); k.cyl(0xb5653a, (0, h + .1, 0), .09, .18, 8, .85); k.mark('smoke', (0, h + .35, 0))
def fass(k, p, s=1.):
    with k.at(p, 0, s): dreh(k, [EICHE2, EICHE2, EICHE2, EICHE2, EICHE], [(.14, 0), (.175, .12), (.18, .2), (.17, .3), (.14, .4), (0, .39)], 12); [dreh(k, EISEN, [(r + .004, y), (r + .01, y + .02), (r + .004, y + .045)], 12) for r, y in ((.162, .06), (.168, .3))]
def kiste(k, p, s=.32, ry=0):
    with k.at(p, ry): k.box(0xa9743f, (0, 0, 0), (s, s * .8, s), b=.02); [k.box(EICHE, (x * s * .46, -.005, z * s * .46), (.06, s * .83, .06), b=.01) for x in (1, -1) for z in (1, -1)]; k.box(EICHE, (0, s * .33, s * .5), (s, .05, .02), b=0)
def laterne(k, p, ry=0):
    with k.at(p, ry): k.rod(EISEN, (0, .1, 0), (0, .13, .2), .016, 5); k.box(EISEN, (0, .07, .2), (.14, .035, .14), b=.01); k.box(GLUT, (0, -.06, .2), (.09, .13, .09), b=0, m='g'); k.box(EISEN, (0, -.09, .2), (.12, .03, .12), b=.01)
def wappen(k, p, r=.3, ry=0, c2=GOLD):
    """Runder Schild in Spielerfarbe mit goldenem Stern"""
    with k.at(p, ry): dreh(k, [GOLD, GOLD, GOLD], [(r, -.02), (r * 1.06, .02), (r * .96, .05), (r * .9, .03)], 20, r=(PI / 2, 0, 0)); dreh(k, T, [(r * .92, .03), (r * .6, .06), (0, .075)], 20, 't', r=(PI / 2, 0, 0)); platte(k, c2, stern(r * .62)[::-1], .03, (0, 0, .085), wolb=.03)
def banner(k, p, w=.4, h=1., ry=0):
    with k.at(p, ry):
        k.rod(EICHE2, (-w / 2 - .09, 0, .06), (w / 2 + .09, 0, .06), .028, 6); [kugel(k, GOLD, (s * (w / 2 + .1), 0, .06), .04, 8) for s in (1, -1)]; n = 6; z = lambda i, j: .07 + .025 * math.sin(i * 1.9) * (j / 4)
        V = [((i / n - .5) * w, -h * j / 4 - (.0 if j < 4 else (.16 * (1 - abs(i / n - .5) * 2))), z(i, j)) for j in range(5) for i in range(n + 1)]; F = [(j * (n + 1) + i, (j + 1) * (n + 1) + i, (j + 1) * (n + 1) + i + 1, j * (n + 1) + i + 1) for j in range(4) for i in range(n)]; C = [tint(T, (.95 - .08 * j) * (1.05 if i % 2 else .86)) for j in range(4) for i in range(n)]; faces(k, V, F, C, 't'); faces(k, V, [tuple(reversed(f)) for f in F], [tint(T, .55)] * len(F), 't'); k.box(GOLD, (0, -h * .9, .1), (w * .96, .03, .012), b=0); platte(k, GOLD, stern(w * .3)[::-1], .014, (0, -h * .42, .105), wolb=.01)
def fahne(k, p, h=1.2, w=.6, l=.36):
    k.rod(EICHE2, p, (p[0], p[1] + h, p[2]), .03, 6, .7); kugel(k, GOLD, (p[0], p[1] + h + .04, p[2]), .05, 8); flag(k, (p[0], p[1] + h - l / 2 - .04, p[2]), w, l, 'swallow', 0)
def zaun(k, a, b, h=.42):
    L = math.dist(a, b); n = max(1, round(L / .42)); q = lambda t, y: (a[0] + (b[0] - a[0]) * t, y, a[1] + (b[1] - a[1]) * t)
    [balken(k, q(i / n, -.02), (q(i / n, 0)[0] + k.R(-.03, .03), h * k.R(.9, 1.12), q(i / n, 0)[2] + k.R(-.02, .02)), .085, EICHE2) for i in range(n + 1)]; [balken(k, q(0, h * y), q(1, h * (y + k.R(-.04, .04))), .055, 0x9a6a3c) for y in (.42, .78)]
def platten(k, P, s=.3): [k.poly(mix(FELS2, k.pick([FELS, 0xc2b08f]), k.R(0, .8)), [(x + math.cos(i / 7 * TAU) * s * k.R(.75, 1.1), z + math.sin(i / 7 * TAU) * s * .8 * k.R(.75, 1.1)) for i in range(7)], .035, (0, -.005, 0)) for x, z in P]
def busch(k, p, s=.25): [k.blob(mix(0x4f8032, 0x86b04a, k.R()), (p[0] + k.R(-.6, .6) * s, p[1] + s * k.R(.5, .9), p[2] + k.R(-.5, .5) * s), (s * k.R(.6, .8),) * 3, 1, .1) for _ in range(4)]
def holzstoss(k, p, n=4, l=.45, ry=0):
    with k.at(p, ry): [k.cyl(k.pick([0x9a6a3c, 0x85592f]), ((i - (n - 1 - r) / 2) * .13, .065 + r * .115, -l / 2), .064, l, 7, 1, (PI / 2, 0, 0)) for r in range(3) for i in range(n - r)]; [k.cyl(0xd9b483, ((i - (n - 1 - r) / 2) * .13, .065 + r * .115, l / 2 - .0), .05, .008, 7, 1, (PI / 2, 0, 0)) for r in range(3) for i in range(n - r)]
def fachwand(k, p, w, h, d, n=3, c=PUTZ, streben=True, seiten=2):
    """Putzwand mit dickem Fachwerk rundum"""
    with k.at(p):
        kern(k, c, w, h, d)
        for s in (1, -1):
            z = s * d / 2; balken(k, (-w / 2, .05, z), (w / 2, .05, z), .14); balken(k, (-w / 2 - .06, h - .05, z), (w / 2 + .06, h - .05, z), .15)
            for i in range(n + 1): x = -w / 2 + w * i / n; balken(k, (x, 0, z), (x, h, z), .15 if i in (0, n) else .11, krumm=.0 if i in (0, n) else .012)
            if streben: [balken(k, (e * (w / 2 - .05), .1, z), (e * (w / 2 - w / n * .8), h - .12, z), .09) for e in (1, -1)]
            x = s * w / 2; balken(k, (x, .05, -d / 2), (x, .05, d / 2), .14); balken(k, (x, h - .05, -d / 2), (x, h - .05, d / 2), .14); [balken(k, (x, 0, -d / 2 + d * i / seiten), (x, h, -d / 2 + d * i / seiten), .11) for i in range(1, seiten)]
# ---------- Wohnhaus (Platz 3 × 3) ----------
def haus(k, v=0):
    sx = -1 if v == 1 else 1
    with k.at((0, 0, 0), 0, (sx, 1, 1)):
        platten(k, [(-.45, 1.0), (-.5, 1.3), (-.2, 1.15), (.1, 1.28)], .2)
        if v == 2:      # Giebel zur Straße
            sockel(k, 1.9, 2.0, .3, p=(0, -.25)); fachwand(k, (0, .25, -.25), 1.8, 1.1, 1.9, 3, seiten=3, streben=False); dach(k, (0, 1.35, -.25), 1.9, 1.8, 1.6, PI / 2, .28, .2, 7, .28); tuer(k, (-.32, .2, .72), .5, .88); fenster(k, (.5, .55, .74), .32, .36); fenster(k, (0, 1.62, .74), .3, .32, blumen=False); kamin(k, (.62, 1.3, -.75), 1.15, .3)
        else:
            sockel(k, 2.3, 1.7, .3, p=(0, -.3)); fachwand(k, (0, .25, -.3), 2.2, 1.18, 1.6, 4, streben=False); dach(k, (0, 1.43, -.3), 2.2, 1.6, 1.55, 0, .16, .2, 6, .28, .14); tuer(k, (-.52, .16, .52), .56, .94); fenster(k, (.5, .66, .54), .44, .42); kamin(k, (.82, 1.5, -.75), 1.25, .32)
            with k.at((.45, 1.66, .1)): k.box(PUTZ, (0, .0, 0), (.52, .46, .7), b=0); fenster(k, (0, .08, .36), .26, .26, laden=False, blumen=False); dach(k, (0, .44, -.1), .8, .5, .48, PI / 2, .13, .1, 3, .2, .03, fach=False)
        laterne(k, (-.06 if v != 2 else .1, 1.12, .54)); fass(k, (1.2, 0, .75)); busch(k, (-1.22, 0, .72), .2)
        if v == 0: holzstoss(k, (.45, 0, .85), 4, .4); zaun(k, (.35, 1.36), (1.38, 1.36))
        elif v == 1: kiste(k, (.75, 0, .82), .3, .3); zaun(k, (.1, 1.36), (1.0, 1.36)); busch(k, (.3, 0, 1.05), .17)
        else: kiste(k, (.85, 0, 1.0), .32, -.2); holzstoss(k, (1.2, 0, -.1), 3, .8, 0); zaun(k, (-1.35, 1.3), (-.85, 1.3))
# ---------- Kaserne (4,5 × 4,5) ----------
def strohmann(k, p, ry=0):
    with k.at(p, ry): balken(k, (0, 0, 0), (0, .95, 0), .07); balken(k, (-.32, .62, 0), (.32, .62, 0), .06); kugel(k, 0xd9b45a, (0, .5, 0), (.14, .2, .12), 10); kugel(k, 0xe3c47a, (0, .84, 0), .1, 10); dreh(k, T, [(.15, .34), (.15, .44), (.14, .48)], 12, 't'); [dreh(k, STRAW, [(.05, -.06), (.06, .0), (.03, .07)], 8, p=(s * .33, .62, 0), r=(0, 0, PI / 2)) for s in (1, -1)]; dreh(k, STAHL, [(.13, .87), (.12, .9), (.08, .97), (0, 1.0)], 12)
def waffenstaender(k, p, ry=0):
    with k.at(p, ry):
        [balken(k, (s * .45, 0, 0), (s * .45, .62, 0), .08) for s in (1, -1)]; balken(k, (-.52, .55, 0), (.52, .55, 0), .07, EICHE2); balken(k, (-.5, .15, .02), (.5, .15, .02), .07, EICHE2)
        for i, x in enumerate((-.3, -.1, .1, .3)): k.rod(0x9a6a3c, (x, .05, .12), (x, .95, -.04), .018, 5); platte(k, STAHL, [(-.045, 0), (.045, 0), (.03, .1), (0, .2), (-.03, .1)], .02, (x, .93, -.035), (-.17, 0, 0))
def kaserne(k):
    platten(k, [(-1.0, .95), (-.8, 1.35), (-1.25, 1.6), (-.6, 1.8), (-1.0, 2.0)], .26)
    sockel(k, 3.5, 2.0, .34, p=(-.2, -1.1)); mauer(k, (-.2, .1, -1.1), 3.35, .85, 1.85, 22); fachwand(k, (-.2, .92, -1.1), 3.5, .8, 2.0, 6); dach(k, (-.2, 1.72, -1.1), 3.5, 2.0, 1.85, 0, .22, .22, 8, .31, .18)
    # Torbau mit Giebel
    mauer(k, (-1.0, 0, .05), 1.35, 1.2, .9, 9); fachwand(k, (-1.0, 1.15, .1), 1.42, .55, 1.0, 2, seiten=1); dach(k, (-1.0, 1.7, -.15), 1.5, 1.42, 1.35, PI / 2, .24, .2, 6, .27, .08); tuer(k, (-1.0, 0, .52), .72, 1.02); wappen(k, (-1.0, 1.98, .68), .24); laterne(k, (-1.55, .95, .55)); laterne(k, (-.45, .95, .55))
    for x in (.05, 1.0): fenster(k, (x, 1.18, -.1), .36, .36, blumen=False)
    for i, x in enumerate((.1, .55, 1.0)): wappen(k, (x, .62, -.12), .17)
    # Rundturm an der Ecke
    with k.at((1.46, 0, -.5)):
        dreh(k, [FELS3, FELS, FELS, FELS, FELS2, FELS2], [(.66, 0), (.6, .25), (.55, 1.3), (.54, 2.35), (.66, 2.5), (.68, 2.62), (.0, 2.62)], 32)
        for _ in range(20): a = k.R(-1.7, 1.7); k.box(mix(FELS, k.pick([FELS2, FELS3]), k.R(.3, .9)), (math.sin(a) * .56, k.R(.15, 2.1), math.cos(a) * .56), (k.R(.2, .32), k.R(.13, .2), .1), (0, a, 0), b=.035)
        for i in range(8): a = i / 8 * TAU; balken(k, (math.sin(a) * .56, 2.6, math.cos(a) * .56), (math.sin(a) * .56, 3.1, math.cos(a) * .56), .11)
        dreh(k, EICHE2, [(.64, 2.6), (.66, 2.84), (.6, 2.84), (.58, 2.6)], 16); spitzdach(k, (0, 3.08, 0), .8, 1.15, 5, .27, 8); k.box(GLUT, (0, 1.55, .555), (.12, .34, .03), b=0, m='g'); k.box(FELS2, (0, 1.9, .57), (.3, .1, .1), b=.03); k.box(FELS2, (0, 1.46, .57), (.3, .1, .1), b=.03)
    banner(k, (1.46, 1.35, .13), .3, .75)
    # Übungsplatz
    zaun(k, (-.1, 2.1), (2.1, 2.1)); zaun(k, (2.14, .5), (2.14, 2.05)); strohmann(k, (.55, 0, 1.35), .2); strohmann(k, (1.45, 0, 1.5), -.25); waffenstaender(k, (.35, 0, .35)); target(k, (1.75, 0, .65), -.3, 1.05); fass(k, (-1.85, 0, .5)); fass(k, (-1.95, 0, .85), .85); kiste(k, (-1.9, 0, 1.25), .32, .2); fahne(k, (-1.95, 0, 1.9), 1.9); fahne(k, (-.2, 0, 1.95), 1.5, .5, .3); k.mark('smoke', (.9, 4.1, -1.5)); kamin(k, (.6, 2.4, -1.65), 1.45, .36)
# ---------- Haupthalle (6 × 6) ----------
def halle(k):
    platten(k, [(x + k.R(-.1, .1), z + k.R(-.08, .08)) for z in (1.95, 2.4, 2.8) for x in (-.35, .2, .75, 1.3)], .29)
    # Langhaus
    sockel(k, 5.0, 2.7, .42, p=(.3, -1.25), s=.42); mauer(k, (.3, .1, -1.25), 4.8, 1.15, 2.5, 34); fachwand(k, (.3, 1.22, -1.25), 5.0, 1.0, 2.7, 9); dach(k, (.3, 2.22, -1.25), 5.0, 2.7, 2.5, 0, .28, .2, 9, .34, .24)
    # Großer Torgiebel
    mauer(k, (.5, 0, .55), 2.1, 1.55, 1.6, 16); fachwand(k, (.5, 1.5, .6), 2.2, .75, 1.75, 4, streben=False); dach(k, (.5, 2.25, .2), 2.5, 2.2, 2.2, PI / 2, .34, .24, 8, .32, .12, fach=False); [balken(k, (.5 + s * .85, 2.28, 1.5), (.5 + s * .1, 3.55, 1.5), .12) for s in (1, -1)]; balken(k, (-.55, 2.27, 1.5), (1.55, 2.27, 1.5), .17)
    tuer(k, (.5, .18, 1.36), 1.0, 1.32); [stein(k, (.5, -.02, 1.62 + i * .24), (1.5 + i * .3, .2 - i * .07, .32)) for i in range(3)]; wappen(k, (.5, 2.78, 1.52), .42); [laterne(k, (.5 + s * .78, 1.25, 1.38)) for s in (1, -1)]; [banner(k, (.5 + s * .78, 2.12, 1.5), .34, .8) for s in (1, -1)]
    fenster(k, (2.2, 1.5, .12), .42, .46); fenster(k, (-.95, 1.5, .12), .36, .46); fenster(k, (2.2, .5, .02), .36, .4, blumen=False)
    for x in (2.1,):      # Gaube
        with k.at((x, 2.75, -.35)): k.box(PUTZ, (0, 0, 0), (.62, .55, .9), b=0); fenster(k, (0, .1, .46), .32, .34, laden=False, blumen=False); dach(k, (0, .52, -.1), .95, .6, .68, PI / 2, .15, .12, 3, .22, .03, fach=False)
    # Bergfried
    with k.at((-1.95, 0, -.3)):
        sockel(k, 1.75, 1.75, .5, s=.42); mauer(k, (0, .2, 0), 1.5, 3.3, 1.5, 34); [stein(k, (x * .62, 3.34, z * .62), (.3, .25, .3)) for x in (1, 0, -1) for z in (1, 0, -1) if x or z]; k.box(EICHE, (0, 3.52, 0), (1.95, .14, 1.95), b=.03); fachwand(k, (0, 3.64, 0), 1.72, .85, 1.72, 3, seiten=3); k.box(EICHE, (0, 4.46, 0), (1.9, .12, 1.9), b=.03)
        spitzdach(k, (0, 4.55, 0), 1.14, 1.85, 7, .3, 4); [fenster(k, (x, 3.82, .88), .3, .36, blumen=False, laden=False) for x in (-.29, .29)]; fenster(k, (0, 2.45, .76), .24, .42, laden=False, blumen=False); banner(k, (0, 2.2, .8), .62, 1.35); fahne(k, (0, 6.4, 0), .95, .8, .46)
    kamin(k, (1.75, 3.1, -1.95), 1.75, .46); kamin(k, (-.55, 3.1, -1.95), 1.6, .4)
    # Hof
    [fahne(k, (x, 0, 2.75), 1.9, .62, .4) for x in (-.75, 1.85)]; busch(k, (2.55, 0, 1.0), .3); busch(k, (-1.0, 0, 1.0), .2); fass(k, (2.1, 0, .5), 1.15); fass(k, (2.5, 0, .45), 1.); kiste(k, (2.45, 0, 1.55), .4, .3); kiste(k, (2.2, 0, 1.9), .3, -.3); zaun(k, (-2.85, 2.6), (-1.35, 2.6)); zaun(k, (-2.85, 1.0), (-2.85, 2.55))
    with k.at((-2.05, 0, 1.75)):      # Brunnen
        for r in range(3): [stein(k, (math.sin(a) * .42, r * .15, math.cos(a) * .42), (.3, .16, .2), r=a) for a in [(i + r * .5) / 9 * TAU for i in range(9)]]
        k.cyl(0x3f7fa0, (0, .3, 0), .36, .04, 12); [balken(k, (s * .46, 0, 0), (s * .46, 1.15, 0), .1) for s in (1, -1)]; k.rod(EICHE2, (-.5, .9, 0), (.5, .9, 0), .05, 7); k.rod(ROPE, (0, .9, .0), (0, .5, 0), .014, 4); fass(k, (0, .38, 0), .4); dach(k, (0, 1.12, 0), 1.0, .6, .6, 0, .16, .1, 3, .24, .03, giebel=None, fach=False)
# ---------- Anbauten: l4_ ab der Kaiserzeit (Messing, Uhr, Laternen), l5_ dazu ab der Dampfzeit (Kessel, Kupferrohre, Schlote) ----------
def uhr(k, p, r=.3, ry=0):
    with k.at(p, ry): dreh(k, [GOLD, GOLD, 0xf6ecd0], [(r, -.03), (r * 1.1, .03), (r * .9, .06), (0, .06)], 20, r=(PI / 2, 0, 0)); [k.box(EICHE3, (math.sin(a) * r * .74, math.cos(a) * r * .74 - .02, .07), (.03, .05, .012), b=0) for a in [i / 12 * TAU for i in range(12)]]; k.beam(EISEN, (0, 0, .08), (0, r * .62, .08), .035, .015, 0); k.beam(EISEN, (0, 0, .085), (r * .42, r * .1, .085), .04, .015, 0)
def mastlaterne(k, p, h=1.3):
    with k.at(p): dreh(k, EISEN, [(.11, 0), (.1, .08), (.04, .14), (.03, h)], 10); k.box(GLUT, (0, h, 0), (.15, .2, .15), b=0, m='g'); dreh(k, GOLD, [(.15, h + .19), (.1, h + .28), (0, h + .38)], 8)
def rohre(k, P, r=.07): k.tube(COPPER2, P, r, 8); [kugel(k, COPPER, q, r * 1.35, 8) for q in P[1:-1]]
def schlot(k, p, h=1.5, r=.17):
    with k.at(p): dreh(k, [COPPER, COPPER2, GOLD, GOLD, COPPER2, EISEN, EISEN], [(r * 1.3, 0), (r, .1), (r, h * .55), (r * 1.15, h * .57), (r, h * .62), (r * .9, h * .9), (r * 1.3, h), (r * .8, h)], 14); k.mark('smoke', (0, h + .15, 0))
def kessel(k, p, s=1., ry=0):
    with k.at(p, ry, s): dreh(k, [COPPER, COPPER2, GOLD, COPPER2, COPPER2, COPPER], [(.32, 0), (.34, .15), (.34, .45), (.36, .5), (.34, .55), (.28, .78), (0, .9)], 18); k.box(EISEN, (0, .12, .33), (.3, .24, .06), b=.02); k.box(GLUT, (0, .17, .36), (.2, .13, .02), b=0, m='g'); dreh(k, [GOLD, 0xf6ecd0], [(.1, 0), (.1, .03), (0, .03)], 12, p=(0, .62, .33), r=(PI / 2, 0, 0))
def halle4(k): uhr(k, (-1.95, 2.95, .5), .3); [mastlaterne(k, (x, 0, 2.15)) for x in (-.62, 1.66)]; [dreh(k, GOLD, [(.09, 0), (.12, .08), (.04, .16), (.06, .22), (0, .42)], 10, p=(x, 4.25, -1.25)) for x in (-.4, 1.3, 2.3)]; rohr(k, GOLD, [(-.58, 2.26, 1.62, .03, .03), (1.58, 2.26, 1.62, .03, .03)], 8, 1, up=(0, 1, 0))
def halle5(k): kessel(k, (2.45, 0, .55), 1.25); rohre(k, [(2.45, 1.1, .55), (2.45, 1.55, .55), (2.93, 1.55, .3), (2.93, 2.2, -.5), (2.93, 2.2, -1.2)]); schlot(k, (2.3, 3.0, -1.95), 2.1, .2); schlot(k, (.9, 3.1, -2.05), 1.8, .17); rohre(k, [(-2.78, .1, .2), (-2.78, 2.6, .2), (-2.78, 2.6, -.5)])
def kaserne4(k): [mastlaterne(k, (x, 0, .98), 1.1) for x in (-1.62, -.38)]; uhr(k, (-1.0, 2.0, .74), .2); [dreh(k, GOLD, [(.07, 0), (.1, .07), (.03, .14), (0, .32)], 10, p=(x, 3.5, -1.1)) for x in (-1.4, .2)]
def kaserne5(k): kessel(k, (1.95, 0, .3), .85); rohre(k, [(1.95, .7, .3), (2.1, 1.3, .2), (2.1, 1.3, -.9)], .055); schlot(k, (-.6, 2.6, -1.75), 1.5, .16)
def haus4(k): mastlaterne(k, (.0, 0, 1.2), .95)
def haus5(k): schlot(k, (0, 2.1, -.95), 1.15, .1)
ALL = {'l4_hall_2_0': halle4, 'l5_hall_2_0': halle5, 'l4_n0_barracks_1': kaserne4, 'l5_n0_barracks_1': kaserne5, **{f'l4_fhome_0_0{v}': haus4 for v in ('', '_b', '_c')}, **{f'l5_fhome_0_0{v}': haus5 for v in ('', '_b', '_c')}, 'fhome_0_0': lambda k: haus(k, 0), 'fhome_0_0_b': lambda k: haus(k, 1), 'fhome_0_0_c': lambda k: haus(k, 2), 'n0_barracks_1': kaserne, 'hall_2_0': halle}
def bauen(volk, ALLE):
    """Alle Gebäude eines Volkes bauen und als sb<volk> nach assets/raw legen"""
    RAW = os.path.join(HERE, '..', 'assets', 'raw'); os.makedirs(RAW, exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); coll = bpy.data.collections.new('sb'); bpy.context.scene.collection.children.link(coll); stil.FEIN[0] = True
    for n, b in ALLE.items():
        k = Kit(len(n)); k.jit = .05; k.ao = .9; k.aos = .78; b(k); P = [p for v, *_ in k.L.values() for p in v]; print(n, k.tris(), 'Dreiecke', [round(f(p[i] for p in P), 2) for i in (0, 1, 2) for f in (min, max)], flush=True); k.build('st_' + n, coll)
    export(os.path.join(RAW, f'sb{volk}.glb'), coll); stil.liste(f'{volk}b', ALLE)
if __name__ == '__main__': bauen(0, ALL)
