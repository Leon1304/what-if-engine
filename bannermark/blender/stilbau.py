# Neuer Bildstil, Gebäude: sparsame Grundteile (hier), Baukasten für alle Kulturkreise (stilbaukit.py) und die Bauten von Aldermark (Volk 0, unten).
#   Blender -b --factory-startup --python bannermark/blender/stilbau.py [-- nur=hall_2_0,fhome*]      danach: node bannermark/tools/pack.mjs sb0
#   nur=…  baut nur diese Modelle neu, die übrigen kommen aus dem Zwischenspeicher des letzten Laufs (schnelles Nachbessern)
# Namen st_<Modell> in sb<volk>.glb, js/assets.js legt sie über die alten Modelle (nur mit STIL.on). Vorderseite +z, Zelle 1,5, Mensch .8 hoch.
# Sparsam heißt: rel/leiste haben keine Rückseite (10 Dreiecke), Ziegel nur Oberseite und Stirn (6). Nichts bauen, was im Körper steckt.
import sys, os, bpy, math, json, struct, pickle, fnmatch, tempfile, traceback, zlib; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import stil; from stil import rohr, kugel, dreh, platte, faces, LED2, STAHL, STAHL2, LEIN
from common import *; from common import T; from kit import Kit, export, rgb, tint, mix, Vector, Matrix, PI, TAU
def stern(r, n=8): return [(math.sin(i * PI / n) * r * (1 if i % 2 == 0 else .45), math.cos(i * PI / n) * r * (1 if i % 2 == 0 else .45)) for i in range(2 * n)]
EICHE, EICHE2, EICHE3 = 0x6b4426, 0x85592f, 0x50321c; PUTZ, PUTZ2 = 0xf6e6c0, 0xe0cba0; FELS, FELS2, FELS3 = 0xa39c92, 0xbab2a5, 0x857e77; LADEN, LADEN2 = 0x4f7a3a, 0x3c5f2e; GLUT = 0xffcf7a; EISEN = 0x4a4d54; ZIEGEL = 0xe4e0ec
TON, TON2, HALM, HALM2, SCHIEFER = 0xc4623a, 0xa94e2c, 0xd9b876, 0xcfab6a, 0x6d7480; BLATT, BLATT2 = 0x4f8032, 0x86b04a
# ---------- Grundteile ----------
def dreh(k, c, P, *a, **kw):
    """Drehkörper um y aus Punkten (Radius, Höhe); c = Farbe oder Liste je Abschnitt (die letzte gilt weiter). Danach: Seitenzahl, Netz ('v', 't', 'g'), p=Ort, r=Drehung"""
    stil.dreh(k, [*c, *[c[-1]] * (len(P) - len(c))] if isinstance(c, list) else c, P, *a, **kw)
def koerper(k, V, F, C, m='v'):
    """Geschlossener Körper, Flächen nach außen gedreht; C = Farbe oder Liste je Fläche"""
    o = Vector([sum(v[i] for v in V) / len(V) for i in range(3)]); G = []
    for f in F: a, b, c = (Vector(V[f[i]]) for i in (0, 1, 2)); n = (b - a).cross(c - a); G.append(f if n.dot(a - o) > 0 else tuple(reversed(f)))
    faces(k, V, G, [rgb(c) for c in (C if isinstance(C, list) else [C] * len(F))], m)
def rel(k, c, p, w, h, d=.05, ry=0, rz=0, b=None, m='v', ton=.1):
    """Aufgesetzter Stein, Balken, Brett: ohne Rückseite, Kanten schräg. p = Mitte unten auf der Wandfläche, Wand zeigt nach ry"""
    b = min(w, h) * .16 if b is None else b; b = min(b, d * 1.2, min(w, h) * .3); u, v = w / 2, w / 2 - b; c = tint(c, k.R(1 - ton, 1 + ton)) if ton else rgb(c); M = k.st[-1]; he = tint(c, 1.14); du = tint(c, .84)
    with k.at(p, ry, 1, 0, rz): faces(k, [(-u, 0, -.015), (u, 0, -.015), (u, h, -.015), (-u, h, -.015), (-v, b, d), (v, b, d), (v, h - b, d), (-v, h - b, d)], [(4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], [c, du, c, he, c], m)
def leiste(k, c, a, b, w=.13, d=.06, n=(0, 0, 1), m='v'):
    """Balken auf einer Wandfläche von a nach b, n = Richtung der Wand nach außen"""
    a, b, n = Vector(a), Vector(b), Vector(n); y = b - a; L = y.length; y /= L; z = (n - y * n.dot(y)).normalized(); x = y.cross(z); k.st.append(k.st[-1] @ Matrix.Translation(a) @ Matrix((x, y, z)).transposed().to_4x4()); rel(k, c, (0, 0, 0), w, L, d, b=min(.025, w * .2), m=m); k.st.pop()
def flach(k, c, p, w, h, ry=0, m='v', rz=0):
    """Nur eine Fläche (2 Dreiecke): Fensterlicht, Bänder, Schatten, Öffnungen"""
    with k.at(p, ry, 1, 0, rz): faces(k, [(-w / 2, 0, 0), (w / 2, 0, 0), (w / 2, h, 0), (-w / 2, h, 0)], [(0, 1, 2, 3)], [rgb(c)], m)
def knauf(k, c, p, r, m='v'):
    """Achtflächner statt Kugel: Nägel, Knäufe, Blüten, Früchte"""
    x, y, z = p; c = rgb(c); faces(k, [(x, y + r, z), (x, y - r, z), (x + r, y, z), (x, y, z + r), (x - r, y, z), (x, y, z - r)], [(0, 3, 2), (0, 4, 3), (0, 5, 4), (0, 2, 5), (1, 2, 3), (1, 3, 4), (1, 4, 5), (1, 5, 2)], [tint(c, 1.15)] * 4 + [tint(c, .8)] * 4, m)
def balken(k, a, b, w=.13, c=EICHE, d=None, krumm=.0):
    """Freier Balken: dicke mit gefasten Längskanten, dünne (unter 9 cm) als schlichter Stab"""
    d = d or w; c = tint(c, k.R(.88, 1.12)); a, b = Vector(a), Vector(b)
    if krumm: m = (a + b) / 2 + Vector((k.R(-1, 1), k.R(-1, 1), 0)) * krumm; balken(k, a, m, w, c, d); return balken(k, m, b, w * .97, c, d * .97)
    if w < .09: return k.beam(c, a, b, w, d, 0)
    y = b - a; L = y.length; y /= L; x = y.cross(Vector((0, 0, 1))); x = Vector((1, 0, 0)) if x.length < .05 else x.normalized(); z = x.cross(y); f = min(w, d) * .2; u, v = w / 2, d / 2
    O = [(u, v - f), (u - f, v), (f - u, v), (-u, v - f), (-u, f - v), (f - u, -v), (u - f, -v), (u, f - v)]; P = lambda q, h: (a + x * q[0] + y * h + z * q[1])[:]
    koerper(k, [P(q, 0) for q in O] + [P(q, L) for q in O], [(i, (i + 1) % 8, 8 + (i + 1) % 8, 8 + i) for i in range(8)] + [tuple(range(8)), tuple(range(8, 16))], [c if i % 2 else tint(c, 1.15) for i in range(8)] + [tint(c, .9), tint(c, 1.2)])
def stein(k, p, d, c=None, r=0): k.box(c or mix(FELS, k.pick([FELS2, FELS3, 0x9a8a78]), k.R(0, .9)), p, d, (k.R(-.05, .05), r + k.R(-.06, .06), k.R(-.05, .05)), b=min(d) * .25 if min(d) > .14 else 0)
def sockel(k, w, d, h=.28, y=0, p=(0, 0), s=.41, c=(FELS, FELS2, FELS3, 0x9a8a78)):
    """Reihe großer Steine rings um einen Grundriss"""
    k.box(c[2], (p[0], y, p[1]), (w - .06, h * .92, d - .06), b=0)
    for L, t, ry in ((w, d, 0), (d, w, PI / 2), (w, d, PI), (d, w, -PI / 2)):
        n = max(2, round(L / s)); X = [-L / 2 + L * i / n + (k.R(-.07, .07) if 0 < i < n else 0) for i in range(n + 1)]
        with k.at((p[0], y, p[1]), ry): [rel(k, mix(c[0], k.pick(c[1:]), k.R(0, .9)), ((a + b) / 2, -.03, t / 2 - .04), b - a, h * k.R(.92, 1.12), .11) for a, b in zip(X, X[1:])]
def kern(k, c, w, h, d, s=.5, zu=0., oben=True):
    """Wandkörper mit unterteilten Seiten, damit der Schatten in den Ecken bleibt. zu = Böschung: um so viel wird jede Seite nach oben schmaler"""
    m = max(1, round(h / s)); e = lambda y: 1 - zu * y
    for L, t, ry in ((w, d, 0), (d, w, PI / 2), (w, d, PI), (d, w, -PI / 2)):
        n = max(1, round(L / s)); V = [((i / n - .5) * (L - 2 * zu * h * j / m), h * j / m, t / 2 - zu * h * j / m) for j in range(m + 1) for i in range(n + 1)]
        with k.at((0, 0, 0), ry): F = [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)]; faces(k, V, F, [tint(c, k.R(.95, 1.05)) for _ in F])
    if oben: q = zu * h; faces(k, [(x * (w / 2 - q), h, z * (d / 2 - q)) for x, z in ((-1, 1), (1, 1), (1, -1), (-1, -1))], [(0, 1, 2, 3)], [rgb(c)])
def eckstein(k, c, x, y, z, h, a, b):
    """Stein über eine Hausecke: a entlang x, b entlang z, nur die Außenseiten"""
    X, Z = (1 if x > 0 else -1), (1 if z > 0 else -1); o = .035; f = .03; P = [(x - X * a, z + Z * o), (x + X * (o - f), z + Z * o), (x + X * o, z + Z * (o - f)), (x + X * o, z - Z * b)]; c = tint(c, k.R(.92, 1.08)); V = [(u, y, v) for u, v in P] + [(u, y + h, v) for u, v in P] + [(x - X * a, y + h, z - Z * b)]
    F = [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (4, 5, 6, 7, 8)]; s = X * Z > 0; faces(k, V, [f if s else tuple(reversed(f)) for f in F], [c, tint(c, 1.15), c, tint(c, 1.12)])
def ecken_(k, w, h, d, c=FELS2, c2=FELS, s=.34, zu=0.):
    m = max(2, round(h / s))
    for i in range(m):
        q = zu * h * i / m
        for x in (1, -1):
            for z in (1, -1): e = (i + (x > 0) + (z > 0)) % 2; eckstein(k, mix(c, c2, k.R(0, .6)), x * (w / 2 - q), h * i / m, z * (d / 2 - q), h / m * .93, .34 if e else .2, .2 if e else .34)
def mauer(k, p, w, h, d, n=20, c=FELS, ecken=True, zu=0., c2=(FELS2, FELS2, FELS3), ce=FELS2, oben=True):
    """Steinmauer: ruhige Fläche, einzelne große Steine treten vor, große Ecksteine im Wechsel"""
    with k.at(p):
        kern(k, c, w, h, d, zu=zu, oben=oben)
        for _ in range(n):
            q, r = k.R(.24, .44), k.R(.15, .23); y = k.R(.04, max(.05, h - r - .04)); col = mix(c, k.pick(c2), k.R(.3, .9)); f = k.pick([0, 0, 0, PI]) if k.r.random() < w / (w + d) else k.pick([PI / 2, -PI / 2]); L, t = (w, d) if f in (0, PI) else (d, w)
            if L < q + .5: q = L * .45
            with k.at((0, 0, 0), f): rel(k, col, (k.R(-.5, .5) * max(0, L - q - .55), y, t / 2 - zu * (y + r)), q, r, .045)
        if ecken: ecken_(k, w, h, d, ce, c, zu=zu)
# ---------- Dachhaut: Form (Fläche S mit halber Breite W) mal Deckung (Deck) ----------
class Deck:
    """Dachdeckung. art: schindel (große Ziegel mit gekappten Ecken), platte (rechteckig), moench (Mönch und Nonne), stroh, bohle, tuch (gestreift), blech (glatt mit Falzen). m = 't' Spielerfarbe. br = Breite, la = Reihenlänge in Metern; c darf eine Liste sein"""
    def __init__(s, art='schindel', c=ZIEGEL, m='v', br=.34, la=.34, hell=(.8, 1.1), c2=None, unter=EICHE3, dick=.06): s.art, s.c, s.m, s.br, s.la, s.hell, s.c2, s.unter, s.dick = art, c if isinstance(c, (list, tuple)) else [c], m, br, la, (.56, .9) if m == 't' and art in ('schindel', 'platte', 'moench', 'blech') else hell, c2, unter, dick
    def neu(s, **kw): q = Deck.__new__(Deck); q.__dict__.update(s.__dict__); q.__dict__.update(kw); return q
def decken(k, S, W, D, f0=0., f1=1., ende=False, unten=False):
    """Deckt eine Dachfläche. S(x, f) → Punkt, f = 0 First … 1 Traufe, x quer in Metern (rechts von außen gesehen), W(f) = halbe Breite. ende = Stirnseiten links/rechts schließen, unten = auch die Unterseite zeigen"""
    e = .004; R = k.R
    def P(q, f, o=0.):
        g = min(f1, max(f0, f)); w = W(g); x = q * w; p = Vector(S(x, g)); a, b = max(f0, g - e), min(f1, g + e); df = (Vector(S(x, b)) - Vector(S(x, a))) / (b - a); dx = Vector(S(x + e, g)) - Vector(S(x - e, g)); n = df.cross(dx).normalized(); return (p + df * (f - g) + n * o)[:]
    la = sum((Vector(P(0, f0 + (f1 - f0) * (i + 1) / 8)) - Vector(P(0, f0 + (f1 - f0) * i / 8))).length for i in range(8)); rw = max(1, round(la / D.la)); br = 2 * W(f1); U = lambda r: f0 + (f1 - f0) * r / rw; F, V, C = [], [], []
    def q(Q, f, c): n = len(V); V.extend(Q); F.extend(tuple(n + i for i in g) for g in f); C.extend(rgb(x) for x in c)
    def unter(c, n=None, o=-.012, mm='v'):
        n = n or max(2, min(5, round(la / .5))); m = max(1, round(br / 1.1)); m = m if abs(P(0, (f0 + f1) / 2)[1] - (P(-1, (f0 + f1) / 2)[1] + P(1, (f0 + f1) / 2)[1]) / 2) < .015 else max(4, m + m % 2); G = [P(-1 + 2 * j / m, f0 + (f1 - f0) * i / n, o) for i in range(n + 1) for j in range(m + 1)]; g = [(i * (m + 1) + j, (i + 1) * (m + 1) + j, (i + 1) * (m + 1) + j + 1, i * (m + 1) + j + 1) for i in range(n) for j in range(m)]; faces(k, G, g, [rgb(c)] * len(g), mm)
        G = [P(-1 + 2 * j / m, f0 + (f1 - f0) * i / n, o - .04) for i in range(n + 1) for j in range(m + 1)]; g2 = [tuple(reversed(x)) for x in (g if unten else g[-m:])]; faces(k, G, g2, [tint(EICHE2 if unten else c, .8)] * len(g2), 'v' if unten else mm); G = [P(-1 + 2 * j / m, 1 if f1 == 1 else f1, o - z) for z in (0, .05) for j in range(m + 1)]; faces(k, G, [(j, m + 1 + j, m + 2 + j, j + 1) for j in range(m)], [tint(c, 1.1)] * m, mm)
    ton = lambda r: tint(k.pick(D.c), R(*D.hell) * (.82 + .26 * (r + .5) / rw) * k.pick([1, 1, 1, 1.16, .8]))
    halm = D.art in ('stroh', 'gras'); reihe = [k.pick([1, 1.1, .88, 1.25, .76]) if D.m == 't' else 1 for _ in range(rw)]
    if halm: ton = lambda r: tint(k.pick(D.c), R(*D.hell) * (.9 + .14 * (r + .5) / rw) * k.pick([1, 1, 1.05, .94]))
    bunt = D.m == 't' and D.art in ('schindel', 'moench') and la * br > .9; moos = [(R(-.95, .95), R(.35, 1)) for _ in range(round(la * br / 5))] if bunt else []      # Verwitterung: ausgebesserte Ziegel und Moosflecken, nur auf Dächern in Spielerfarbe
    FL = lambda x, f: any(abs(x - a) * br / 2 < .42 and abs(f - (f0 + (f1 - f0) * b)) * la < .36 for a, b in moos)
    extra = []
    def fremd(Q, f, c): extra.append((Q, f, c))
    if D.art in ('schindel', 'platte'):
        unter(D.unter)
        for r in range(rw):
            u0, u1 = U(r), U(r + 1); w = W(u1); cnt = max(1, round(2 * w / D.br)); sh = .5 if r % 2 and cnt > 1 else 0; X = [-1] + [-1 + 2 * (i + sh + R(-.1, .1)) / cnt for i in range(0 if sh else 1, cnt)] + [1]; s = (f1 - f0) / rw
            for a, b in zip(X, X[1:]):
                if (b - a) * w < .045: continue
                g = .006 / max(w, .05); a += g; b -= g; fa, fb = max(f0, u0 - .12 * s), u1 + s * R(.02, .2); lo, hi = .012, D.dick + R(0, .02); c = tint(ton(r), reihe[r])
                if D.art == 'platte': q([P(a, fa, lo), P(b, fa, lo), P(b, fb, hi), P(a, fb, hi), P(a, fb, hi - .05), P(b, fb, hi - .05)], [(3, 2, 1, 0), (4, 5, 2, 3)], [c, tint(c, 1.35)]); continue
                cu = min(.08, (b - a) * w * .28) / w; fm = fb - s * .26; flick = bunt and 0 < r and R() < .045; legen = q
                if flick: c = tint(k.pick([0x4d5566, 0x5a6373, 0x8f6238, 0xa86a48]), R(.9, 1.1)); legen = fremd
                elif bunt and FL((a + b) / 2, u1) and R() < .55: z = R(.5, .8); fz = fa + (fm - fa) * z; fremd([P(a, fz, hi * z * .9 + .014), P((a + b) / 2, fz - s * R(.02, .25), hi * z * .9 + .014), P(b, fz + s * R(-.1, .1), hi * z * .9 + .014), P(b, fm, hi * .9 + .012), P(b - cu, fb, hi + .01), P(a + cu, fb, hi + .01), P(a, fm, hi * .9 + .012)], [(6, 5, 4, 3, 2, 1, 0)], [tint(k.pick([0x4a5f38, 0x556a3a, 0x42553a]), R(.9, 1.1))])
                legen([P(a, fa, lo), P(b, fa, lo), P(b, fm, hi * .9), P(b - cu, fb, hi), P(a + cu, fb, hi), P(a, fm, hi * .9), P(a + cu, fb, hi - .05), P(b - cu, fb, hi - .05)], [(5, 2, 1, 0), (4, 3, 2, 5), (6, 7, 3, 4)], [c, tint(c, 1.08), tint(c, 1.38)])
    elif D.art == 'moench':
        unter(D.c2 or (tint(D.c[0], .3) if D.m == 't' else mix(D.c[0], 0x3a2018, .45)), mm=D.m); w1 = W(f1); cnt = max(2, round(2 * w1 / D.br)); b = 2 * w1 / cnt
        for i in range(cnt):
            x = -w1 + b * (i + .5); ab = f0
            for z in range(24):
                if W(ab) >= abs(x) + b * .12: break
                ab += (f1 - f0) / 24
            kol = R(.92, 1.08)
            for r in range(rw):
                u0, u1 = max(ab, U(r)), U(r + 1) + (.02 if r < rw - 1 else .035)
                if u1 - u0 < (f1 - f0) / rw * .3: continue
                c = tint(ton(r), kol * reihe[r]); flick = bunt and r and R() < .035; c = tint(k.pick([TON, 0xcf7044]), R(.9, 1.1)) if flick else c; legen = fremd if flick else q; A = [(-.44, 0), (-.24, .3), (.24, .3), (.44, 0)]; G = [P((x + s * b * z) / max(W(u), .02), u, max(.0, t * b * z * 1.15) + y) for u, z, y in ((u0, .86, .0), (u1, 1.02, .018)) for s, t in A]; legen(G, [(0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (4, 7, 6, 5)], [tint(c, .84), tint(c, 1.1), c, tint(c, .6)])
    elif D.art in ('stroh', 'gras'):
        unter(mix(D.c[0], 0x3a2a14, .22)); n = max(2, round(br / D.br))
        for r in range(rw):
            J = [R(-.25, .28) * (f1 - f0) / rw for _ in range(n + 1)]; O = [D.dick * 1.6 * R(.85, 1.2) for _ in range(n + 1)]; lo = .015
            for i in range(n):
                a, b = -1 + 2 * i / n, -1 + 2 * (i + 1) / n; c = ton(r); u0, u1 = max(f0, U(r) - .2 / rw), U(r + 1); Q = [P(a, u0, lo), P(b, u0, lo), P(b, u1 + J[i + 1], O[i + 1]), P(a, u1 + J[i], O[i]), P(a, u1 + J[i] * .7 - .01, O[i] - .1), P(b, u1 + J[i + 1] * .7 - .01, O[i + 1] - .1)]; f = [(3, 2, 1, 0), (4, 5, 2, 3)]; C2 = [c, tint(c, .68)]
                if i == 0: f.append((0, 4, 3)); C2.append(tint(c, .75))
                if i == n - 1: f.append((1, 2, 5)); C2.append(tint(c, .75))
                q(Q, f, C2)
    elif D.art == 'bohle':
        unter(D.unter); n = max(2, round(br / D.br)); G = [0, .5, 1]
        for i in range(n):
            a, b = -1 + 2 * i / n + .008 / max(W(f1), .1), -1 + 2 * (i + 1) / n - .008 / max(W(f1), .1); o = D.dick * R(.5, 1.1); c = ton(0); j = R(-.02, .06); Q = [P(x, f0 + (f1 - f0) * (g + (j if g == 1 else 0)), o) for g in G for x in (a, b)] + [P(x, f1 + (f1 - f0) * j, o - .05) for x in (a, b)]; q(Q, [(0, 2, 3, 1), (2, 4, 5, 3), (4, 6, 7, 5)], [c, tint(c, .93), tint(c, 1.3)])
    else:      # tuch, blech: durchgehende Haut in Streifen
        n = max(1, round(br / D.br)); m = max(1, round(la / .45)); tuch = D.art == 'tuch'
        for i in range(n):
            a, b = -1 + 2 * i / n, -1 + 2 * (i + 1) / n; neb = D.c2 is not None and i % 2; c = D.c2 if neb else D.c[i % len(D.c)]; mm = 'v' if neb else D.m; c = tint(c, R(*D.hell) if D.art == 'blech' else R(.94, 1.02)); G = [P(x, f0 + (f1 - f0) * j / m, 0) for j in range(m + 1) for x in (a, b)]; f = [(2 * j, 2 * j + 2, 2 * j + 3, 2 * j + 1) for j in range(m)]; h = [tint(c, .9 + .14 * (j + 1) / m) for j in range(m)]
            if tuch: x0, x1 = Vector(G[-2]), Vector(G[-1]); G += [(x0 + Vector((0, -.07, 0)))[:], ((x0 + x1) / 2 + Vector((0, -.13, 0)))[:], (x1 + Vector((0, -.07, 0)))[:]]; f.append((2 * m, 2 * m + 2, 2 * m + 3, 2 * m + 4, 2 * m + 1)); h.append(tint(c, .86))
            faces(k, G, f, h, mm); tuch and faces(k, [(Vector(v) - Vector((0, .012, 0)))[:] for v in G], [tuple(reversed(x)) for x in f], [tint(c, .5)] * len(f), mm)
            if not tuch and i: [leiste(k, tint(c, 1.2), P(a, f0 + (f1 - f0) * j / m, -.01), P(a, f0 + (f1 - f0) * (j + 1) / m, -.01), .05, .035, n=(Vector(P(a, f0 + (f1 - f0) * (j + .5) / m, .1)) - Vector(P(a, f0 + (f1 - f0) * (j + .5) / m)))[:], m=mm) for j in range(m)]
    if V: faces(k, V, F, C, D.m)
    [faces(k, Q, f, [rgb(x) for x in c], 'v') for Q, f, c in extra]
DT = Deck('schindel', ZIEGEL, 't', .37, .375)      # Ziegel in Spielerfarbe
def firstkappe(k, c, P, r=.085, n=6, m='v'):
    """Dicker Firstbalken durch die Punkte P, an den Enden überstehend"""
    rohr(k, c, [(x, y, z, r, r) for x, y, z in P], n, 1, m, up=(0, 1, 0), g=(1, 1))
def firstziegel(k, c, a, b, r=.085, m='v', s=.24):
    """Reihe halbrunder Firstziegel von a nach b (auch für Grate)"""
    a, b = Vector(a), Vector(b); d = b - a; L = d.length; n = max(1, round(L / s)); d /= L; x = d.cross(Vector((0, 1, 0))).normalized(); y = x.cross(d); A = [(-1, -.35), (-.62, .62), (.62, .62), (1, -.35)]; V, F, C = [], [], []
    for i in range(n):
        q = tint(c, k.R(.86, 1.1)); o = len(V); V += [(a + d * (L * (i + t)) / n + x * (u * r * z) + y * (v * r * z + .01))[:] for t, z in ((0, .88), (1.05, 1.06)) for u, v in A]; F += [(o, o + 1, o + 5, o + 4), (o + 1, o + 2, o + 6, o + 5), (o + 2, o + 3, o + 7, o + 6), (o + 4, o + 5, o + 6, o + 7)]; C += [tint(q, .85), tint(q, 1.1), q, tint(q, .7)]
        if i == 0: F.append((o + 3, o + 2, o + 1, o)); C.append(tint(q, .7))
    faces(k, V, F, C, m)
def dach(k, p, w, d, h, ry=0, over=.3, seite=.2, reihen=None, br=None, sag=.16, c=ZIEGEL, m='t', giebel=PUTZ, fach=True, deck=None, kurve=1.28, rand=EICHE2, first=EICHE2, rc=EICHE):
    """Satteldach, First entlang x; p = Mitte auf Traufhöhe. kurve 1 = gerade, größer = ausschwingend; sag = Firstdurchhang. deck = Deckung, giebel = Farbe der Giebelwand (None = offen), fach = Fachwerk im Giebel, rand = Ortgangbrett, first = Farbe eines Firstbalkens, 'ziegel', 'stroh' oder None. Gibt die Firsthöhe zurück"""
    D = deck or (Deck('schindel', c, m, br or .34) if c != ZIEGEL or m != 't' or br else DT); Z = d / 2 + over; L = w + 2 * seite; H = lambda f: h * (1 - min(f, 1)) ** kurve; f0 = (d / 2) / Z; base = H(f0)
    if reihen: D = D.neu(la=math.hypot(Z, h) / reihen)
    Y = lambda x, f: H(f) - base + sag * (2 * x / L) ** 2 * (1 - f * .7); S = lambda x, f: (x, Y(x, f), f * Z); dick = .11 if D.art in ('stroh', 'gras') else .05
    with k.at(p, ry):
        for s in (0, PI):
            with k.at((0, 0, 0), s): decken(k, S, lambda f: L / 2, D, unten=giebel is None)
        for e in (1, -1):
            x = e * w / 2; n = 5; P = [(f * Z, Y(x, f) - .02) for f in [i / n * f0 for i in range(n + 1)]]; top = P[0][1]
            if giebel is not None:
                R = P + [(-z, y) for z, y in reversed(P[1:])]; faces(k, [(x, y, z) for z, y in R], [tuple(range(len(R))) if e > 0 else tuple(reversed(range(len(R))))], [rgb(giebel)])
                if fach: N = (e, 0, 0); leiste(k, rc, (x, .02, -d / 2), (x, .02, d / 2), .15, .07, N); leiste(k, rc, (x, .05, 0), (x, top - .1, 0), .12, .05, N); [leiste(k, rc, (x, .08, s * d * .3), (x, top * .55, s * .05), .1, .045, N) for s in (1, -1)]
            if rand is not None:
                n = 3 if kurve > 1.1 or sag else 1; xe = e * (L / 2 + .01); Q = [(xe, Y(xe, i / n) + .0, i / n * Z) for i in range(n + 1)]; Q[-1] = (xe, Q[-1][1] - .03, Q[-1][2] + .06)
                for s in (1, -1):
                    for a, b in zip(Q, Q[1:]): k.beam(tint(rand, k.R(.95, 1.08)), (a[0], a[1], s * a[2]), (b[0], b[1], s * b[2]), .09, .17, 0)
        ya = Y(L / 2, 0)
        if first == 'ziegel': firstziegel(k, D.c[0] if D.m == 'v' else TON, (-L / 2, Y(L / 2, 0) + .03, 0), (L / 2, Y(L / 2, 0) + .03, 0), .1)
        elif first == 'stroh': firstkappe(k, tint(D.c[0], .9), [(x, Y(x, 0) + .03, 0) for x in (-L / 2, 0, L / 2)], .13); [k.rod(EICHE2, (x, Y(x, 0) + .02, -.2), (x + .05, Y(x, 0) + .12, .2), .022, 4) for x in [L * (i / 4 - .5) * .85 for i in range(5)]]
        elif first is not None: firstkappe(k, first, [(-L / 2 - .1, ya + .06, 0), (0, Y(0, 0) + .05, 0), (L / 2 + .1, ya + .06, 0)])
        return Y(0, 0)
def spitzdach(k, p, r, h, reihen=None, br=None, n=4, c=ZIEGEL, ph=0., spitze=True, deck=None, R=None, Y=None, m='t', grat=None):
    """Turmdach mit n Seiten (4 … 12), Traufe ausgeschwungen. R(f), Y(f) = eigene Umrisslinie (Glocke, Zwiebel, Kuppel), grat = Farbe der Grate"""
    R = R or (lambda f: r * (f * .8 + .2 * f ** 3)); Y = Y or (lambda f: h * max(0., 1 - f) ** 1.15); D = deck or Deck('schindel', c, m, br or .3, h / (reihen or max(3, round(h / .3))) * 1.05); tw = math.tan(PI / n)
    if reihen: D = D.neu(la=math.hypot(r, h) / reihen)
    with k.at(p):
        for s in range(n):
            with k.at((0, 0, 0), ph + s * TAU / n):
                decken(k, lambda x, f: (x, Y(f), R(f)), lambda f: max(.004, tw * R(f)), D, .02)
                if grat is not None: G = [(-tw * R(f), Y(f) + .03, R(f)) for f in (.02, .35, .7, 1.)]; [k.beam(tint(grat, k.R(.9, 1.1)), a, b, .07, .08, 0) for a, b in zip(G, G[1:])]
        if spitze: dreh(k, GOLD, [(.07, h - .1), (.1, h), (.04, h + .1), (.0, h + .3)], 6)
# ---------- Türen, Fenster, Zier ----------
def tuer(k, p, w=.6, h=1., ry=0, c=EICHE2, bogen=True, stufe=True, stein_=(FELS2, FELS), band=EISEN):
    """Rundbogentür: Bohlen, Eisenbänder, Ring, Rahmen aus großen Steinen"""
    with k.at(p, ry):
        r = w / 2; y0 = h - r if bogen else h; A = [(math.cos(a) * r, y0 + math.sin(a) * r) for a in [i / 6 * PI for i in range(7)]] if bogen else [(r, h), (-r, h)]; faces(k, [(x, y, .012) for x, y in [(r, 0)] + A + [(-r, 0)]], [tuple(range(len(A) + 2))], [rgb(EICHE3)]); n = max(3, round(w / .17))
        for i in range(n): x0, x1 = -r + w * i / n, -r + w * (i + 1) / n; xm = (x0 + x1) / 2; t = (y0 + math.sqrt(max(0, r * r - (abs(xm) + w / n * .3) ** 2)) if bogen else h) - .02; rel(k, c, (xm, .01, .015), w / n - .01, t, .035, b=.012)
        [flach(k, band, (0, y, .055), w * .86, .06) for y in (h * .22, h * .58)]; knauf(k, GOLD, (r * .6, h * .42, .07), .032)
        if stein_:
            m = max(2, round(y0 / .3)); [rel(k, mix(*stein_, k.R(0, .8)), (s * (r + .08), y0 * i / m, 0), .2, y0 / m * .96, .1) for s in (1, -1) for i in range(m)]
            if bogen: n = 5 if w < .8 else 7; [rel(k, mix(*stein_, k.R(0, .7)), (math.cos(a) * (r - .01), y0 + math.sin(a) * (r - .01), 0), .5 * PI * (r + .1) / n * 1.9, .19, .1, 0, a - PI / 2) for a in [(i + .5) / n * PI for i in range(n)]]
            else: rel(k, stein_[0], (0, h, 0), w + .4, .17, .12)
        if stufe: k.box(FELS2, (0, -.02, .22), (w + .3, .1, .3), b=.02); k.box(FELS, (0, -.04, .42), (w + .5, .08, .26), (0, .04, 0), b=0)
def bluehen(k, p, w, n=4, c=(0xe2483a, 0xf3ead2, 0xf0b83a), g=(0x5f8f3a, 0x7aa84a), t=.05):
    """Reihe Blätter und Blüten der Breite w (Blumenkasten, Beet)"""
    [knauf(k, k.pick(g), (p[0] + ((i + .5) / n - .5) * w, p[1] + k.R(0, .03), p[2] + k.R(-.02, .02)), t * 1.3) for i in range(n)]; [knauf(k, k.pick(c), (p[0] + ((i + .5) / n - .5) * w + k.R(-.04, .04), p[1] + t * 1.3 + k.R(0, .03), p[2] + k.R(0, .05)), t * .75) for i in range(n)]
def fenster(k, p, w=.36, h=.42, ry=0, laden=True, blumen=True, rc=EICHE2, lc=(LADEN, LADEN2), licht=GLUT):
    """Fenster mit Kreuz, dickem Rahmen, Klappläden und Blumenkasten; leuchtet abends"""
    with k.at(p, ry):
        flach(k, licht, (0, 0, .02), w, h, m='g'); [rel(k, rc, (s * (w / 2 + .03), -.03, 0), .08, h + .06, .06, b=.012) for s in (1, -1)]; rel(k, rc, (0, h - .01, 0), w + .2, .09, .08, b=.015); rel(k, rc, (0, -.09, 0), w + .2, .09, .1, b=.015); flach(k, rc, (0, 0, .03), .035, h); flach(k, rc, (0, h * .48, .031), w, .035)
        if laden:
            for s in (1, -1):
                with k.at((s * (w / 2 + .07), 0, .03), -s * .3): rel(k, lc[0], (s * .1, -.03, 0), .19, h + .04, .035, b=.01); [flach(k, lc[1], (s * .1, h * q, .04), .15, .04) for q in (.15, .75)]
        if blumen: rel(k, rc, (0, -.21, .0), w + .08, .12, .18, b=.015); flach(k, 0x5f8f3a, (0, -.09, .16), w, .07); bluehen(k, (0, -.07, .12), w, 2); knauf(k, 0xe2483a, (0, .0, .15), .04)
def kamin(k, p, h=1.2, w=.36, c=FELS, c2=(FELS2, FELS3), topf=TON):
    """Schornstein mit Rauchmarke genau an der Mündung"""
    with k.at(p): kern(k, c, w, h, w, .6, oben=False); [rel(k, mix(c, k.pick(c2), k.R(.3, .9)), (k.R(-.06, .06), h * (i + .2) / 4, w / 2), w * k.R(.5, .75), .15, .04, 0) for i in range(4)]; [rel(k, mix(c, k.pick(c2), k.R(.3, .9)), (e * w / 2, h * (i + .3) / 3, 0), w * .6, .15, .04, e * PI / 2) for i in (0, 2) for e in (1, -1)]; k.box(c2[0], (0, h - .02, 0), (w + .14, .13, w + .14), b=.03); k.cyl(topf, (0, h + .1, 0), w * .28, .18, 7, .85); flach_oben(k, 0x1c1512, (0, h + .285, 0), w * .18); k.mark('smoke', (0, h + .3, 0))
def flach_oben(k, c, p, r, n=6, m='v', rz=None): faces(k, [(p[0] + math.sin(i / n * TAU) * r, p[1], p[2] + math.cos(i / n * TAU) * (rz or r)) for i in range(n)], [tuple(range(n))], [rgb(c)], m)
def fass(k, p, s=1., c=EICHE2, band=EISEN):
    with k.at(p, 0, s): dreh(k, [c, band, tint(c, 1.1), band, c, EICHE], [(.14, 0), (.165, .08), (.175, .13), (.175, .27), (.165, .32), (.14, .4), (0, .39)], 8)
def kiste(k, p, s=.32, ry=0, c=0xa9743f):
    with k.at(p, ry): k.box(c, (0, 0, 0), (s, s * .8, s), b=0); [rel(k, EICHE, (x * s * .42, 0, s / 2), .06, s * .8, .02, b=.005) for x in (1, -1)]; rel(k, EICHE, (0, s * .33, s / 2), s * .8, .06, .015, b=.005); [rel(k, EICHE, (x * s / 2, 0, s * .42), .06, s * .8, .02, x * PI / 2, b=.005) for x in (1, -1)]
def laterne(k, p, ry=0, c=EISEN):
    with k.at(p, ry): k.beam(c, (0, .1, 0), (0, .13, .2), .025, .025, 0); k.cone(c, (0, .07, .2), .1, .09, 4, ph=PI / 4); k.box(GLUT, (0, -.06, .2), (.09, .13, .09), b=0, m='g'); k.box(c, (0, -.09, .2), (.12, .03, .12), b=0)
def sternchen(k, p, r, c=GOLD, n=8, d=.02, ry=0):
    with k.at(p, ry): O = stern(r, n)[::-1]; faces(k, [(x, y, 0) for x, y in O] + [(0, 0, d)], [(i, (i + 1) % len(O), len(O)) for i in range(len(O))], [tint(c, 1.15 if i % 2 else .9) for i in range(len(O))])
def wappen(k, p, r=.3, ry=0, c2=GOLD, zeichen=None):
    """Runder Schild in Spielerfarbe, Rand und Stern golden; zeichen(k, r) malt ein anderes Zeichen"""
    with k.at(p, ry): dreh(k, [c2, c2], [(r * 1.04, -.02), (r * 1.05, .035), (r * .88, .045)], 12, r=(PI / 2, 0, 0)); dreh(k, T, [(r * .89, .04), (0, .07)], 12, 't', r=(PI / 2, 0, 0)); k.st.append(k.st[-1] @ Matrix.Translation((0, 0, .04))); (zeichen or (lambda k, r: sternchen(k, (0, 0, .022), r, c2)))(k, r * .62); k.st.pop()
def banner(k, p, w=.4, h=1., ry=0, hinten=False, c2=GOLD, zeichen=None, spitz=True):
    """Hängendes Banner in Spielerfarbe an einer Stange; hinten = auch von hinten zu sehen"""
    with k.at(p, ry):
        k.rod(EICHE2, (-w / 2 - .09, 0, .06), (w / 2 + .09, 0, .06), .028, 5); [knauf(k, c2, (s * (w / 2 + .1), 0, .06), .045) for s in (1, -1)]; n, m = 4, 3; V = [((i / n - .5) * w, -h * j / m - (0 if j < m or not spitz else .16 * (1 - abs(i / n - .5) * 2)), .07 + (.02 if i % 2 else -.01) * (j / m)) for j in range(m + 1) for i in range(n + 1)]; F = [(j * (n + 1) + i, (j + 1) * (n + 1) + i, (j + 1) * (n + 1) + i + 1, j * (n + 1) + i + 1) for j in range(m) for i in range(n)]
        faces(k, V, F, [tint(T, (.97 - .07 * j) * (1.04 if i % 2 else .88)) for j in range(m) for i in range(n)], 't'); hinten and faces(k, [(x, y, z - .008) for x, y, z in V], [tuple(reversed(f)) for f in F], [tint(T, .6)] * len(F), 't'); flach(k, c2, (0, -h * .9, .1), w * .94, .035)
        with k.at((0, -h * .42, .1)): (zeichen or (lambda k, r: sternchen(k, (0, 0, 0), r, c2, d=.012)))(k, w * .3)
def wimpel(k, p, w=.5, h=.34, ry=0, n=4):
    """Wehendes Tuch am Mast (Spielerfarbe, beidseitig)"""
    with k.at(p, ry): z = lambda t: .05 * math.sin(t * 5.2) * (t + .2); V = [(w * i / n, y * h / 2 - .03 * math.sin(i / n * PI), z(i / n)) for i in range(n + 1) for y in (1, -1)]; V[-2], V[-1] = (w, h / 2, z(1)), (w, -h / 2, z(1)); V.append((w * .78, 0, z(.78))); q = 2 * n - 2; F = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)] + [(q, len(V) - 1, q + 2), (q, q + 1, len(V) - 1), (q + 1, q + 3, len(V) - 1)]; C = [tint(T, [1, .88, 1.02, .9][min(i, n - 1) % 4]) for i in range(len(F))]; faces(k, V, F, C, 't'); faces(k, [(a, b, c - .006) for a, b, c in V], [tuple(reversed(f)) for f in F], [tint(c, .85) for c in C], 't')
def fahne(k, p, h=1.2, w=.6, l=.36, c=EICHE2):
    k.rod(c, p, (p[0], p[1] + h, p[2]), .032, 5, .7); knauf(k, GOLD, (p[0], p[1] + h + .04, p[2]), .055); wimpel(k, (p[0], p[1] + h - l / 2 - .04, p[2]), w if p[0] < 1 else -w, l)
# ---------- Hof ----------
def zaun(k, a, b, h=.42, c=EICHE2, c2=0x9a6a3c):
    L = math.dist(a, b); n = max(1, round(L / .55)); q = lambda t, y: (a[0] + (b[0] - a[0]) * t, y, a[1] + (b[1] - a[1]) * t)
    [k.beam(tint(c, k.R(.9, 1.1)), q(i / n, -.02), (q(i / n, 0)[0] + k.R(-.03, .03), h * k.R(.9, 1.12), q(i / n, 0)[2] + k.R(-.02, .02)), .085, .085, 0) for i in range(n + 1)]; [k.beam(tint(c2, k.R(.9, 1.1)), q(0, h * y), q(1, h * (y + k.R(-.04, .04))), .05, .055, 0) for y in (.42, .78)]
def platten(k, P, s=.3, c=(FELS2, FELS, 0xc2b08f)): [k.poly(mix(c[0], k.pick(c[1:]), k.R(0, .8)), [(x + math.cos(i / 6 * TAU) * s * k.R(.78, 1.1), z + math.sin(i / 6 * TAU) * s * .8 * k.R(.78, 1.1)) for i in range(6)], .035, (0, -.005, 0)) for x, z in P]
def busch(k, p, s=.25, c=(BLATT, BLATT2)): k.blob(mix(*c, k.R(0, .7)), (p[0], p[1] + s * .55, p[2]), (s * .8, s * .72, s * .75), 1, .12); [k.blob(mix(*c, k.R(.3, 1)), (p[0] + e * s * .6, p[1] + s * k.R(.35, .6), p[2] + k.R(-.1, .5) * s), (s * .5,) * 3, 0, .1) for e in (1, -1)]
def holzstoss(k, p, n=4, l=.45, ry=0, r=.064, lagen=3):
    """Feuerholz oder Stämme, Stirnseiten nach +z"""
    with k.at(p, ry):
        for q in range(min(lagen, n)):
            for i in range(n - q): x, y = (i - (n - 1 - q) / 2) * r * 2.03, r + q * r * 1.78; k.cyl(k.pick([0x9a6a3c, 0x85592f, 0x7a4f2c]), (x, y, -l / 2), r, l, 6, 1, (PI / 2, 0, 0)); faces(k, [(x + math.sin(a) * r * .8, y + math.cos(a) * r * .8, l / 2 + .004) for a in [-j / 6 * TAU for j in range(6)]], [tuple(range(6))], [rgb(0xe0bd8c)])
def fachwand(k, p, w, h, d, n=3, c=PUTZ, streben=True, seiten=2, rc=EICHE):
    """Putzwand mit dickem Fachwerk rundum"""
    with k.at(p):
        kern(k, c, w, h, d)
        for L, t, ry, m in ((w, d, 0, n), (w, d, PI, n), (d, w, PI / 2, seiten), (d, w, -PI / 2, seiten)):
            with k.at((0, 0, 0), ry):
                z = t / 2; leiste(k, rc, (-L / 2 - .05, .05, z), (L / 2 + .05, .05, z), .14, .07); leiste(k, rc, (-L / 2 - .07, h - .05, z), (L / 2 + .07, h - .05, z), .15, .08); X = [-L / 2 + L * i / m for i in range(m + 1)]; [leiste(k, rc, (x + k.R(-.01, .01), .08, z), (x + k.R(-.015, .015), h - .08, z), .15 if i in (0, m) else .11, .06) for i, x in enumerate(X)]
                if streben and h > .6 and ry == 0: [leiste(k, rc, (e * (L / 2 - .08), .12, z), (e * (L / 2 - L / m * .8), h - .12, z), .09, .04) for e in (1, -1)]
# ---------- Anbauten der späten Zeitalter ----------
# Die Gebäude melden mit anker(k, …), wo etwas hinpasst; bauen() setzt daraus die Modelle l4_… (Kaiserzeit: Uhr, Laternen, Messingzier) und l5_… (Dampfzeit: Kessel, Rohre, Schlote) zusammen.
def anker(k, art, p, *rest, ry=0):
    """art: 'uhr' (p auf der Wand, Radius) · 'laterne' (p am Boden, Höhe) · 'zier' (p auf dem First) · 'leiste' (p, zweiter Punkt) · 'schlot' (p im Dach, Höhe über p, Radius) · 'kessel' (p am Boden, Größe) · 'rohr' ([weitere Punkte])"""
    M = k.st[-1]; w = lambda q: (M @ Vector(q))[:]; d = M.to_3x3() @ Vector((math.sin(ry), 0, math.cos(ry))); k.__dict__.setdefault('anker', []).append((art, w(p), math.atan2(d.x, d.z), [w(r) if art == 'leiste' else [w(q) for q in r] if art == 'rohr' else r for r in rest]))
def uhr(k, p, r=.3, ry=0):
    with k.at(p, ry): dreh(k, [GOLD, GOLD, 0xf6ecd0], [(r, -.03), (r * 1.1, .04), (r * .88, .055), (0, .06)], 14, r=(PI / 2, 0, 0)); [flach(k, EICHE3, (math.sin(a) * r * .72, math.cos(a) * r * .72 - .02, .068), .035, .05) for a in [i / 4 * TAU for i in range(4)]]; k.beam(EISEN, (0, 0, .075), (0, r * .62, .075), .04, .012, 0); k.beam(EISEN, (0, 0, .08), (r * .42, r * .1, .08), .045, .012, 0)
def mastlaterne(k, p, h=1.3, c=EISEN):
    with k.at(p): dreh(k, c, [(.11, 0), (.1, .08), (.035, .14), (.028, h)], 6); k.box(GLUT, (0, h, 0), (.15, .2, .15), b=0, m='g'); dreh(k, GOLD, [(.15, h + .19), (.08, h + .28), (0, h + .38)], 6)
def rohre(k, P, r=.07): k.tube(COPPER2, P, r, 6); [kugel(k, COPPER, q, r * 1.35, 6) for q in P[1:-1]]
def schlot(k, p, h=1.5, r=.17):
    with k.at(p): dreh(k, [COPPER, COPPER2, GOLD, GOLD, COPPER2, EISEN, EISEN], [(r * 1.3, 0), (r, .1), (r, h * .55), (r * 1.15, h * .57), (r, h * .62), (r * .9, h * .9), (r * 1.3, h), (r * .8, h)], 9); flach_oben(k, 0x1c1512, (0, h - .03, 0), r * .8); k.mark('smoke', (0, h + .05, 0))
def kessel(k, p, s=1., ry=0):
    with k.at(p, ry, s): dreh(k, [COPPER, COPPER2, GOLD, COPPER2, COPPER2, COPPER], [(.32, 0), (.34, .15), (.34, .45), (.36, .5), (.34, .55), (.28, .78), (0, .9)], 11); rel(k, EISEN, (0, .12, .3), .3, .24, .06); flach(k, GLUT, (0, .17, .37), .2, .13, m='g'); dreh(k, [GOLD, 0xf6ecd0], [(.1, 0), (.1, .05), (0, .05)], 8, p=(0, .62, .3), r=(PI / 2, 0, 0))
def firstzier(k, p, s=1.): dreh(k, GOLD, [(.08 * s, -.05), (.12 * s, .06 * s), (.04 * s, .14 * s), (.06 * s, .2 * s), (0, .4 * s)], 7, p=p)
SPAET = {'uhr': (4, lambda k, p, ry, r=.3: uhr(k, p, r, ry)), 'laterne': (4, lambda k, p, ry, h=1.15: mastlaterne(k, p, h)), 'zier': (4, lambda k, p, ry, s=1.: firstzier(k, p, s)), 'leiste': (4, lambda k, p, ry, b: k.beam(GOLD, p, b, .06, .06, 0)),
    'schlot': (5, lambda k, p, ry, h=1.3, r=.15: schlot(k, p, h, r)), 'kessel': (5, lambda k, p, ry, s=.9: kessel(k, p, s, ry)), 'rohr': (5, lambda k, p, ry, P: rohre(k, [p] + P, .055))}
# ---------- Alte Modelle als Maß, Bauen, Prüfen ----------
def altmass(volk):
    """Maße und Marken der alten Modelle aus assets/n<volk>.glb und l<volk>.glb: {Name: (min, max, {'smoke': …, 'fire': …, 'spots': …}, {Teil: (min, max)})}"""
    O = {}
    for f in (f'n{volk}', f'l{volk}'):
        P = os.path.join(HERE, '..', 'assets', f + '.glb')
        if not os.path.exists(P): continue
        b = open(P, 'rb').read(); j = json.loads(b[20:20 + struct.unpack('<I', b[12:16])[0]]); N = j['nodes']; par = {c: i for i, n in enumerate(N) for c in n.get('children', ())}
        for i, n in enumerate(N):
            S, D = [1, 1, 1], [0, 0, 0]; q = i; kette = []
            while q is not None: kette.append(N[q]); q = par.get(q)
            x = next((m['extras'] for m in kette if m.get('extras', {}).get('m')), {}); name = x.get('m')
            if not name or re_figur(name): continue
            for m in kette: s, t = m.get('scale', (1, 1, 1)), m.get('translation', (0, 0, 0)); S = [a * b for a, b in zip(S, s)]; D = [a * b + c for a, b, c in zip(D, s, t)]
            e = O.setdefault(name, ([9] * 3, [-9] * 3, {}, {})); [e[2].__setitem__(a, json.loads(x[a])) for a in ('smoke', 'fire', 'spots') if x.get(a)]
            if 'mesh' not in n: continue
            for p in j['meshes'][n['mesh']]['primitives']:
                a = j['accessors'][p['attributes']['POSITION']]; z = {5120: 127, 5121: 255, 5122: 32767, 5123: 65535}.get(a['componentType'], 1) if a.get('normalized') else 1; Q = [[v / z * s + t for v, s, t in zip(a[g], S, D)] for g in ('min', 'max')]; Z = [e] + ([e[3].setdefault(x['part'], ([9] * 3, [-9] * 3))] if x.get('part') else [])
                for w in Z:
                    for g in range(3): w[0][g] = min(w[0][g], *(u[g] for u in Q)); w[1][g] = max(w[1][g], *(u[g] for u in Q))
    return O
def re_figur(n): return n.startswith(('u_', 'hi_', 'v_', 'p_', 'c_', 'k_', 's_', 't_', 'a_'))
GROSS, MITTEL = ('hall_', 'uniq_', '_castle_'), ('barracks', 'market', 'temple', 'range', 'stable', 'siege', 'harbor', 'gates')
def grenze(n): return 900 if 'walls' in n else 2500 if n[:3] in ('l4_', 'l5_') else 14000 if any(q in n for q in GROSS) else 8000 if any(q in n for q in MITTEL) else 4000
def bauen(volk, ALLE, samen=0):
    """Alle Gebäude eines Volkes bauen und als sb<volk> nach assets/raw legen. Fehlende Anbauten l4_/l5_ entstehen aus den Ankern, fehlende Marken 'spots' kommen vom alten Modell. Meldet Maße, Dreiecke, fehlende Rauchstellen und Namen"""
    nur = next((a[4:].split(',') for a in sys.argv if a.startswith('nur=')), None); RAW = os.path.join(HERE, '..', 'assets', 'raw'); os.makedirs(RAW, exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); coll = bpy.data.collections.new('sb'); bpy.context.scene.collection.children.link(coll); stil.FEIN[0] = True; ALT = altmass(volk); LAGER = os.path.join(tempfile.gettempdir(), 'bannermark_sb', str(volk)); os.makedirs(LAGER, exist_ok=True); summe = 0; warn = []
    def eins(n, b):
        nonlocal summe; f = os.path.join(LAGER, n + '.pkl')
        if nur and not any(fnmatch.fnmatch(n, q) or fnmatch.fnmatch(n[3:] if n[:3] in ('l4_', 'l5_') else n, q) for q in nur) and os.path.exists(f): t, ank, O = pickle.load(open(f, 'rb')); summe += t; aus_lager(O, coll); return ank
        k = Kit(zlib.crc32(n.encode()) % 9973 + samen); k.jit = .05; k.ao = .9; k.aos = .74; k.anker = []
        try: b(k)
        except Exception: traceback.print_exc(); print('FEHLER in', n, flush=True); warn.append(n + ' (FEHLER)'); return []
        a = ALT.get(n); t = k.tris(); summe += t; spaet = n[:3] in ('l4_', 'l5_')
        if not t: k.box(EICHE, (0, .01, 0), (.05, .02, .05), b=0)
        if a and not k.spots and 'spots' in a[2]: k.spots = a[2]['spots']
        P = [p for v, *_ in k.L.values() for p in v]; lo, hi = [min(p[i] for p in P) for i in range(3)], [max(p[i] for p in P) for i in range(3)]; w = []
        if t > grenze(n): w.append(f'{t} Dreiecke, Grenze {grenze(n)}')
        if a and not spaet:
            w += [f'{"xyz"[i]} ragt {d:.2f} über das alte Maß' for i in (0, 2) for d in (a[0][i] - lo[i], hi[i] - a[1][i]) if d > .22]; a[1][1] > .5 and not .7 < hi[1] / a[1][1] < 1.4 and w.append(f'Höhe {hi[1]:.2f}, alt {a[1][1]:.2f}')
            w += [f'Teil {q} fehlt' for q in a[3] if q not in k.L]; a[2].get('fire') and not k.fire and w.append(f'Feuermarke fehlt, alt {a[2]["fire"]}')
            w += [f'Rauch ohne Öffnung oder Feuer darunter: {[round(x, 2) for x in q]}' for q in k.smoke if q[1] < 1.2 and not any(math.hypot(q[0] - f[0], q[2] - f[2]) < .5 for f in k.fire)]
        if not spaet and not k.smoke and any(q in n for q in ('fhome', 'hall_', 'arms', 'barracks')): w.append('keine Rauchstelle')
        print(f'{n} {t} Dreiecke', [round(v, 2) for q in zip(lo, hi) for v in q], ('  ACHTUNG ' + '; '.join(w)) if w else '', flush=True); w and warn.append(n); alt = set(coll.objects); k.build('st_' + n, coll); O = [o for o in coll.objects if o not in alt]; haengen(O); pickle.dump((t, k.anker, [ins_lager(o) for o in O]), open(f, 'wb')); return k.anker
    for n, b in ALLE.items():
        if n[:3] in ('l4_', 'l5_'): eins(n, b); continue
        ank = eins(n, b)
        for z in (4, 5):
            m = f'l{z}_{n}'
            if m in ALT and m not in ALLE: eins(m, lambda k: [SPAET[a][1](k, p, ry, *r) for a, p, ry, r in ank if SPAET[a][0] == z])
    export(os.path.join(RAW, f'sb{volk}.glb'), coll); alle = [o['m'][3:] for o in coll.objects if not o.get('part')]; stil.liste(f'{volk}b', alle); fehlt = sorted(set(ALT) - set(alle)); print(f'Volk {volk}: {len(alle)} Modelle, {summe} Dreiecke', f'· ACHTUNG bei {len(warn)}: {" ".join(warn)}' if warn else '· Maße in Ordnung', f'· FEHLT: {" ".join(fehlt)}' if fehlt else '', flush=True)
def haengen(O):
    """Bewegliche Teile (door …) hängen am Hauptnetz, so erwartet es js/assets.js"""
    w = next((o for o in O if not o.get('part')), None)
    for o in O:
        if o.get('part') and w: o.parent = w
def ins_lager(o):
    m = o.data; n = len(m.loops); C = [0.] * (n * 4); m.color_attributes['Color'].data.foreach_get('color', C); return o.name, [v.co[:] for v in m.vertices], [tuple(p.vertices) for p in m.polygons], [p.material_index for p in m.polygons], [q.name for q in m.materials], C, {a: (list(v) if hasattr(v, 'to_list') else v) for a, v in o.items()}, o.location[:]
def aus_lager(O, coll):
    from kit import material; neu = []
    for name, V, F, mi, ma, C, x, loc in O:
        m = bpy.data.meshes.new(name); m.from_pydata(V, [], F); [m.materials.append(material(q)) for q in ma]; m.polygons.foreach_set('material_index', mi); a = m.color_attributes.new('Color', 'FLOAT_COLOR', 'CORNER'); m.color_attributes.active_color = a; a.data.foreach_set('color', C); o = bpy.data.objects.new(name, m); coll.objects.link(o); o.location = loc
        neu.append(o)
        for q, v in x.items(): o[q] = v
    haengen(neu)
# ====================================================================== Volk 0, Aldermark: Fachwerk, Feldstein, große blaue Ziegel. Gerüste aus stilbaukit.py, hier nur das Eigene
def uniq0(k):
    """Versorgungsgut: Scheune, rundes Kornsilo, Obstbäume, Schafweide"""
    platz(k, (0, 0, 0), 4.5, 4.5, 0xc9ab72, n=16); platz(k, (1.2, 0, 1.2), 1.9, 1.7, 0x7fae4a); A = Art(); t, f = bau(k, A, (.35, 0, -1.15), 2.9, 1.75, 1.05, .55, 0, 0, 1.75, .32); z = -.27; k.box(EICHE3, (.2, .15, z), (1.1, 1.2, .03), b=0); [rel(k, 0x9c4a30, (.2 + e * .28, .15, z), .54, 1.2, .05) for e in (1, -1)]; [[leiste(k, LEIN, (.2 + e * .5, a, z + .05), (.2 + e * .06, b, z + .05), .08, .03) for a, b in ((.2, 1.28), (1.28, .2))] for e in (1, -1)]; wappen(k, (.2, 1.5, z + .1), .17); [fenster(k, (x, 1.4, z + .05), .3, .28, blumen=False) for x in (-.6, 1.05)]; [fenster(k, (x, .55, z), .32, .36) for x in (-.72, 1.15)]; kamin(k, (1.3, t + .3, -1.7), 1.5)
    with k.at((-1.6, 0, -1.05)): dreh(k, [FELS3, FELS, PUTZ, PUTZ, EICHE2, EICHE2], [(.66, 0), (.6, .35), (.58, .4), (.58, 1.9), (.64, 1.92), (.64, 2.02)], 14); [dreh(k, EICHE2, [(.585, y), (.61, y + .04), (.585, y + .08)], 14) for y in (.8, 1.35)]; spitzdach(k, (0, 2.0, 0), .82, 1.15, n=10); tuer(k, (0, .1, .58), .42, .72); [k.beam(EICHE2, (.28 + e * .1, .1, .6), (.28 + e * .1, 1.9, .56), .04, .04, 0) for e in (1, -1)]; [k.beam(EICHE2, (.18, .25 * i, .59), (.38, .25 * i, .59), .035, .035, 0) for i in range(1, 8)]
    [baum(k, (x, 0, z), .85, 'obst') for x, z in ((-1.8, .55), (-1.15, .95), (-1.85, 1.35))]; zaun(k, (.3, 2.1), (2.15, 2.1)); zaun(k, (.3, .45), (.3, 2.1)); zaun(k, (2.15, .45), (2.15, 2.1)); zaun(k, (1.2, .45), (2.15, .45)); [schaf(k, p, r) for p, r in (((.8, 0, 1.0), .7), ((1.5, 0, 1.45), -1.1), ((1.75, 0, .85), 2.2), ((.85, 0, 1.7), 1.6))]; karren(k, (-.75, 0, 1.8), 1.3, .9, 'heu'); k.box(EICHE2, (1.25, 0, 1.9), (.7, .18, .22), b=0); heuballen(k, (-.35, 0, .3), .3); heuballen(k, (-.75, 0, .2), -.2); korb(k, (-1.35, 0, 1.6), .16); fahne(k, (-.1, 0, 2.0), 1.7, .58, .36)
def walls0(k): mauer_a(k, h=.72, t=.44)
ALL_0 = lambda: volk(0, Art(), uniq0, walls_a=walls0)
if __name__ == '__main__': import stilbau, stilbaukit; vars(stilbau).update({n: w for n, w in vars(stilbaukit).items() if n not in vars(stilbau)}); stilbau.bauen(0, stilbau.ALL_0())      # der Baukasten setzt auf dieser Datei auf, deshalb erst hier laden
