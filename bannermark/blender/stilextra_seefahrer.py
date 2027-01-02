# Zusatzteile für die Gruppe Seefahrer (Spanier 30, Portugiesen 60, Venezianer 40, Sturmküste 7, Inka 16, Mexica 17): Schiffe, Schmuckgiebel, Kacheln, Taue, Höfe, Hafen
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilbaukit import *
# ---------- Flächen und Zeichen ----------
def dreiecke(P):
    """Vieleck mit Einbuchtungen (gegen den Uhrzeigersinn) in Dreiecke zerlegt"""
    I = list(range(len(P))); F = []; kr = lambda a, b, c: (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    while len(I) > 3:
        for j in range(len(I)):
            u, v, w = I[j - 1], I[j], I[(j + 1) % len(I)]
            if kr(P[u], P[v], P[w]) > 1e-9 and not any(kr(P[u], P[v], P[q]) >= 0 and kr(P[v], P[w], P[q]) >= 0 and kr(P[w], P[u], P[q]) >= 0 for q in I if q not in (u, v, w)): F.append((u, v, w)); I.pop(j); break
        else:
            j = next((j for j in range(len(I)) if abs(kr(P[I[j - 1]], P[I[j]], P[I[(j + 1) % len(I)]])) <= 1e-9), None)
            if j is None: break
            I.pop(j)
    F.append(tuple(I)); return F
def teile(k, P, r=1., c=GOLD, z=.045, m='v'):
    """Flaches Zeichen aus einem Umriss, Maß r, um z vor der Fläche"""
    P = [(x * r, y * r) for x, y in P]; a = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1])); P = P if a > 0 else P[::-1]; F = dreiecke(P); faces(k, [(x, y, z) for x, y in P], F, [rgb(c)] * len(F), m)
def balkenf(a, b, w): dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy); u, v = -dy / L * w / 2, dx / L * w / 2; return [(a[0] + u, a[1] + v), (a[0] - u, a[1] - v), (b[0] - u, b[1] - v), (b[0] + u, b[1] + v)]
def kreis(r=1., n=12, x=0., y=0.): return [(x + math.sin(i / n * TAU) * r, y + math.cos(i / n * TAU) * r) for i in range(n)]
def spiegel(H): return list(H) + [(-x, y) for x, y in reversed(H) if abs(x) > 1e-6]
def schauwand(k, p, U, c=PUTZ, t=.16, ry=0, deckel=None, rand=None, rw=.08, hinten=True, m='v'):
    """Freistehende Wand mit Umriss U (rechte Hälfte, unten beginnend), Vorderseite bei z = p.z. deckel = Farbe der Oberkanten, rand = Leiste längs des Umrisses"""
    P = spiegel(U); n = len(P); F = dreiecke(P); d = deckel if deckel is not None else tint(c, 1.1)
    with k.at(p, ry):
        V = [(x, y, 0) for x, y in P] + [(x, y, -t) for x, y in P]; G = list(F); C = [rgb(c)] * len(F)
        if hinten: G += [tuple(n + i for i in reversed(f)) for f in F]; C += [tint(c, .94)] * len(F)
        for i in range(n - 1): G.append((i, n + i, n + i + 1, i + 1)); C.append(tint(d, 1. if abs(P[i][1] - P[i + 1][1]) < .02 else .92))
        faces(k, V, G, C, m); rand is not None and [leiste(k, rand, (a[0], a[1] - rw * .35, 0), (b[0], b[1] - rw * .35, 0), rw, .045) for a, b in zip(P, P[1:]) if math.dist(a, b) > .03 and max(a[1], b[1]) > .04]
def u_barock(w, h, unten=0.): return [(w / 2, -unten), (w / 2, h * .22), (w * .42, h * .27), (w * .36, h * .44), (w * .27, h * .56), (w * .21, h * .6), (w * .21, h * .76), (w * .13, h * .93), (0, h)]
def u_rund(w, h, unten=0., n=5): return [(w / 2, -unten), (w / 2, h * .2)] + [(w * .44 * math.cos(i / n * PI / 2), h * .24 + h * .76 * math.sin(i / n * PI / 2)) for i in range(n)] + [(0, h)]
def u_kleeblatt(w, h, unten=0.): return [(w / 2, -unten), (w / 2, h * .22), (w * .46, h * .38), (w * .36, h * .5), (w * .27, h * .52), (w * .25, h * .7), (w * .17, h * .9), (0, h)]
def ring(k, c, p, r, t=.03, rot=(0, 0, 0), n=12, m='v'): dreh(k, c, [(r - t, -t), (r + t, -t), (r + t, t), (r - t, t), (r - t, -t)], n, m, p=p, r=rot)
def armillar(k, p, r=.3, c=GOLD, n=12):
    """Armillarsphäre: Reifen, schräges Band, Achse, Kugel"""
    with k.at(p): ring(k, c, (0, 0, 0), r, r * .07, (0, 0, 0), n); ring(k, tint(c, 1.1), (0, 0, 0), r * .99, r * .06, (PI / 2, 0, 0), n); ring(k, tint(c, .9), (0, 0, 0), r * .98, r * .06, (0, 0, PI / 2), n); dreh(k, tint(c, 1.15), [(r * 1.0, -r * .16), (r * 1.06, -r * .16), (r * 1.06, r * .16), (r * 1.0, r * .16), (r * 1.0, -r * .16)], n, r=(.42, 0, 0)); k.rod(c, (0, -r * 1.25, 0), (0, r * 1.3, 0), r * .05, 5); knauf(k, c, (0, 0, 0), r * .22); knauf(k, c, (0, r * 1.32, 0), r * .13)
def raute_(k, c, x, y, r, z=.02): faces(k, [(x, y - r, z), (x + r, y, z), (x, y + r, z), (x - r, y, z)], [(0, 1, 2, 3)], [rgb(c)])
def kacheln(k, p, w, h, ry=0, c=0x7fa0bd, grund=0xfaf7ee, rand=0xe6bd4e, s=.17, z=.02):
    """Kachelfeld: weißer Grund, feine Rauten, gelbe Kante (bewusst hell und graublau, nie in Spielerfarbe)"""
    nx, ny = max(1, round(w / s)), max(1, round(h / s)); a, b = w / nx, h / ny
    with k.at(p, ry):
        rand is not None and flach(k, rand, (0, -.025, z - .01), w + .05, h + .05); flach(k, grund, (0, 0, z), w, h)
        [raute_(k, c if (i + j) % 2 == 0 else tint(c, 1.18), -w / 2 + a * (i + .5), b * (j + .5), min(a, b) * (.44 if (i + j) % 2 == 0 else .26), z + .008) for i in range(nx) for j in range(ny)]
def tau(k, a, b, w=.07, c=MARMOR2, c2=None, s=.15):
    """Gedrehtes Tau als Steinleiste: kurze schräge Glieder"""
    L = math.dist(a, b); n = max(2, round(L / s)); q = lambda t: tuple(x + (y - x) * t for x, y in zip(a, b)); [k.beam(tint(c if i % 2 == 0 else c2 or tint(c, .84), 1.), q(i / n), q((i + 1) / n), w * (1. if i % 2 == 0 else .82), w * (1. if i % 2 == 0 else .82), 0) for i in range(n)]
def bogen_(k, p, w, h, d=.2, n=1, bw=None, bh=None, art='rund', c=PUTZ, cb=MARMOR2, ry=0, b=.06, hinten=False, dunkel=None):
    """Kleine offene Bögen mit schmaler Kante (bogenwand hat für Glockenstuben zu dicke Steine)"""
    s = w / n; bw = bw or s * .62; bh = bh or h * .8; bogenwand(k, p, w, h, d, n, bw, bh, art, c, cb, ry, steine=False, hinten=hinten, kaempfer=False, dunkel=dunkel, deckel=False); O = bogenlinie(bw, bh, art, 6); O = [(O[0][0], 0)] + O + [(O[-1][0], 0)]
    A_ = [(x * (1 + b / (bw / 2)), y if y <= 0 else y + b * max(0, min(1, (y - O[1][1]) / max(.01, bh - O[1][1]) + .15))) for x, y in O]
    with k.at(p, ry):
        for e in ((1, -1) if hinten else (1,)):
            for i in range(n): x0, z, m = -w / 2 + s * (i + .5), e * (d / 2 + .018), len(O); V = [(x0 + x, max(0, y), z) for x, y in O] + [(x0 + x, max(0, y), z) for x, y in A_]; F = [(j, j + 1, m + j + 1, m + j) for j in range(m - 1)]; F = [tuple(reversed(f)) for f in F] if e < 0 else F; faces(k, V, F, [tint(cb, 1. if j % 2 else .92) for j in range(m - 1)])
def zeltdach_(k, p, w, d, h, deck, over=.14, ry=0, lang=.02, grat=None, kurve=1., first=0xdf9f35):
    """Kleines Zeltdach mit feinen Ziegeln; Grate in der Farbe des Dachs"""
    return walmdach(k, p, w, d, h, ry, over, deck.neu(br=.22, la=.26), lang=lang, kurve=kurve, grat=ZIEGEL if deck.m == 't' else grat or deck.c[0], gratm=deck.m, first=first if deck.m == 't' else None)
def glocke(k, p, r=.12, c=0xc08a3a): dreh(k, [c, tint(c, 1.1), tint(c, .9)], [(r * 1.1, 0), (r * .82, r * .5), (r * .62, r * 1.3), (0, r * 1.55)], 8, p=p); knauf(k, EISEN, (p[0], p[1] - r * .12, p[2]), r * .26); k.rod(EICHE2, (p[0], p[1] + r * 1.4, p[2]), (p[0], p[1] + r * 2.2, p[2]), .02, 4)
def glockengiebel(k, p, w=1., h=.75, n=2, c=0xfbf6ea, rand=0xdf9f35, t=.24, ry=0, oben=None, kreuz=GOLD, bw=.3, bh=.5):
    """Glockenwand (Espadaña): n offene Bögen mit Glocken, darüber geschweifter Giebel. Gibt die Spitze zurück"""
    with k.at(p, ry):
        bogen_(k, (0, 0, -t / 2), w, h * .72, t, n, bw, min(bh, h * .6), 'rund', c, rand, hinten=True); k.box(rand, (0, h * .7, -t / 2), (w + .12, .07, t + .1), b=0); H = oben or w * .55; schauwand(k, (0, h * .7 + .06, 0), u_barock(w * .96, H), c, t, deckel=rand, rand=rand, rw=.06); s = w / n; [glocke(k, (-w / 2 + s * (i + .5), min(bh, h * .6) - .32, -t / 2), .085) for i in range(n)]
        y = h * .7 + .06 + H
        if kreuz is not None: k.beam(kreuz, (0, y - .03, -t / 2), (0, y + .3, -t / 2), .035, .035, 0); k.beam(kreuz, (-.09, y + .19, -t / 2), (.09, y + .19, -t / 2), .035, .035, 0)
    return p[1] + y
def balkon(k, p, w=.7, d=.26, ry=0, c=0x3a3d44, boden=MARMOR2, h=.3, blumen=True, tuch=False, n=None):
    """Balkon mit Eisengitter und Blumen; tuch = Überwurf in Spielerfarbe"""
    with k.at(p, ry):
        k.box(boden, (0, -.07, d / 2), (w, .07, d), b=0); [k.beam(c, (-w / 2 + .02, y, d - .02), (w / 2 - .02, y, d - .02), .03, .03, 0) for y in (h,)]; n = n or max(3, round(w / .13)); [k.beam(c, (-w / 2 + .02 + (w - .04) * i / n, 0, d - .02), (-w / 2 + .02 + (w - .04) * i / n, h, d - .02), .02, .02, 0) for i in range(n + 1)]; [k.beam(c, (e * (w / 2 - .02), h, 0), (e * (w / 2 - .02), h, d - .02), .03, .03, 0) for e in (1, -1)]; [k.beam(boden, (e * w * .32, -.08, d * .7), (e * w * .32, -.26, 0), .06, .06, 0) for e in (1, -1)]
        if blumen: bluehen(k, (0, h * .8, d + .01), w * .9, max(3, round(w / .16)))
        if tuch: flach(k, T, (0, .0, d + .005), w * .5, h * 1.0, m='t')
def kuppelturm(k, p, r=.3, h=.6, kh=None, c=MARMOR2, form='rund', dach_=T, m=None, n=10, kragen=.5, rippen=None, spitze=GOLD, schlitz=True, ring_=MARMOR):
    """Erkerturm an einer Ecke (Garita): Kragkegel, runder Schaft, Haube"""
    with k.at(p): kragen and dreh(k, [tint(c, .9), ring_], [(.02, -kragen), (r * .6, -kragen * .5), (r * 1.08, -.06), (r * 1.1, .02)], n); dreh(k, [c, c, ring_], [(r * .98, 0), (r * .95, h), (r * 1.1, h + .01), (r * 1.12, h + .07)], n); schlitz and [fenster_schlitz(k, (math.sin(a) * r * .94, h * .35, math.cos(a) * r * .94), .08, h * .4, a, ring_) for a in schlitz_w(schlitz)]; kuppel(k, (0, h + .07, 0), r * 1.02, kh or r * 1.1, form, dach_, None, n, rippen, spitze, None, m)
    return p[1] + h + (kh or r * 1.1)
def schlitz_w(s): return (0,) if s is True else s
# ---------- Schiffe (Bug bei +z, geschlossenes Deck) ----------
def schiffsrumpf(k, l=1.6, b=.3, h=.26, bug=.22, heck=.3, c=(0x7a4f2c, 0x9a6a3c, 0x5f3b22), deck_=0xc69a62, band=None, spiegel_=.7, kiel=.24, N=8):
    """Rumpf mit Deck; band = Farbe des Streifens unter der Reling. Gibt (B, Y) zurück: halbe Breite und Reling bei q = −1 (Heck) … 1 (Bug)"""
    B = lambda q: max(.015, b * (1 - max(0, q) ** 2.4) ** .7) * (1 - (1 - spiegel_) * max(0, -q) ** 3); Y = lambda q: h + bug * max(0, q) ** 2.2 + heck * max(0, -q) ** 2.2; Q = [-1 + 2 * i / (N - 1) for i in range(N)]; V = []
    for q in Q: z = q * l / 2; e = 1 + .1 * max(0, q); V += [(0, -kiel, z * .86), (B(q) * .82, Y(q) * .2 - .03, z * .95), (B(q), Y(q) * .68, z * e), (B(q) * 1.03, Y(q), z * e), (-B(q) * 1.03, Y(q), z * e), (-B(q), Y(q) * .68, z * e), (-B(q) * .82, Y(q) * .2 - .03, z * .95)]
    F, C = [], []
    for i in range(N - 1):
        for j, cc in enumerate((c[2], c[0], c[1], deck_, c[1], c[0], c[2])): a, d = i * 7 + j, i * 7 + (j + 1) % 7; F.append((a, d, d + 7, a + 7)); C.append(tint(cc, k.R(.95, 1.05)))
    F += [tuple(range(7)), tuple(range(7 * N - 7, 7 * N))]; C += [rgb(c[1]), rgb(c[1])]; koerper(k, V, F, C)
    for e in (1, -1): [k.beam(band if band is not None else tint(c[1], 1.2), (e * B(a) * 1.03, Y(a) + .01, a * l / 2 * (1 + .1 * max(0, a))), (e * B(d) * 1.03, Y(d) + .01, d * l / 2 * (1 + .1 * max(0, d))), .04, .07, 0, m='t' if band == T else 'v') for a, d in zip(Q, Q[1:])]
    return B, Y
def zwei(k, V, F, C, m='v', rueck=.8, ab=.008):
    """Dünne Fläche mit Vorder- und Rückseite: die Rückseite liegt ein wenig versetzt, sonst fällt sie beim Packen weg"""
    C = C if isinstance(C, list) else [C] * len(F); f = F[0]; n = (Vector(V[f[1]]) - Vector(V[f[0]])).cross(Vector(V[f[2]]) - Vector(V[f[1]])); n = n.normalized() * ab if n.length > 1e-9 else Vector((0, 0, 0)); faces(k, V, F, [rgb(c) for c in C], m); faces(k, [(Vector(p) - n)[:] for p in V], [tuple(reversed(q)) for q in F], [tint(c, rueck) for c in C], m)
def tuchflaeche(k, G, c, m='v', rueck=.8):
    """Zweiseitiges Tuch aus einem Punktgitter G[reihe][spalte]; c = Farbe oder f(reihe, spalte) → (Farbe, Netz)"""
    f = c if callable(c) else lambda i, j: (c, m); n = len(G[0]); V = [p for r in G for p in r]; D = {}
    for i in range(len(G) - 1):
        for j in range(n - 1): cc, mm = f(i, j); D.setdefault(mm, []).append(((i * n + j, i * n + n + j, i * n + n + j + 1, i * n + j + 1), cc))
    for mm, L in D.items(): zwei(k, V, [q for q, _ in L], [c_ for _, c_ in L], mm, rueck)
def rahsegel(k, p, w=.9, h=.7, ry=0, c=0xf1e6cc, zeichen=None, bauch=.16, streifen=0, rah=EICHE2):
    """Rahsegel, p = Mitte der Rah; Bauch nach +z. streifen = Zahl der Bahnen in Spielerfarbe im Wechsel"""
    with k.at(p, ry):
        n = streifen or 4; G = [[((j / n - .5) * w * (1 - .08 * math.sin(i / 3 * PI)), -h * i / 3, .04 + bauch * math.sin(max(.0, i / 3) * PI * .8) * (1 - .5 * (2 * j / n - 1) ** 2)) for j in range(n + 1)] for i in range(4)]; tuchflaeche(k, G, (lambda i, j: (T, 't') if j % 2 == 0 else (c, 'v')) if streifen else c); k.rod(rah, (-w * .56, .02, 0), (w * .56, .02, 0), .025, 5)
        if zeichen:
            with k.at((0, -h * .5, .055 + bauch * .92)): zeichen(k, min(w, h) * .33)
def lateinsegel(k, p, l=1.1, h=.9, c=0xf1e6cc, zeichen=None, seite=.1, rah=EICHE2, band=True):
    """Dreieckiges Segel entlang der Schiffsachse, p = Mastspitze; Rah steigt nach hinten. Von beiden Seiten zu sehen"""
    with k.at(p):
        a, b, s = (0, -h * .62, l * .5), (0, h * .3, -l * .55), (0, -h * .95, -l * .5); M = lambda u, v, t: tuple(x + (y - x) * t for x, y in zip(u, v)); R1 = [a, M(a, b, .33), M(a, b, .66), b]; R2 = [a, M(a, s, .33), M(a, s, .66), s]; mid = [tuple(x + o for x, o in zip(M(u, v, .5), (seite * (i / 3) ** .5 * 1.2, 0, 0))) for i, (u, v) in enumerate(zip(R1, R2))]; tuchflaeche(k, [R1, mid, R2], lambda i, j: (T, 't') if band and j == 1 else (c, 'v')); k.rod(rah, M(a, b, -.08), M(a, b, 1.06), .022, 5)
def karavelle(k, p, ry=0, s=1., zeichen=None, c=(0x6a4426, 0x8a5a34, 0x50321c), band=T):
    """Karavelle mit zwei Lateinsegeln, Achterkastell und Wimpel"""
    with k.at(p, ry, s):
        B, Y = schiffsrumpf(k, 1.9, .34, .3, .22, .3, c, band=band); k.box(c[1], (0, Y(-.8) - .06, -.76), (.5, .2, .34), b=0); [flach(k, GLUT, (e * .13, Y(-1) * .62, -.962), .11, .13, PI, 'g') for e in (1, -1)]
        for z, h, l in ((.28, 1.75, 1.0), (-.42, 1.45, .8)): k.rod(EICHE, (0, .2, z), (0, h, z), .032, 6, .7); k.st.append(k.st[-1] @ Matrix.Translation((0, 0, z)) @ Matrix.Rotation(.55, 4, 'Y')); lateinsegel(k, (0, h - .14, 0), l, h * .6, zeichen=zeichen); k.st.pop()
        k.rod(EICHE2, (0, .46, .85), (0, .72, 1.25), .025, 5); wimpel(k, (0, 1.72, .28), .34, .16); [k.beam(ROPE, (0, 1.6, .28), (e * .3, .32, .1), .014, .014, 0) for e in (1, -1)]
def galeone(k, p, ry=0, s=1., zeichen=None, c=(0x7a3f24, 0xa8622f, 0x50321c), band=GOLD, deckel=0xdf9f35):
    """Galeone: hohes Heck, Rahsegel mit Zeichen, Geschützpforten"""
    with k.at(p, ry, s):
        B, Y = schiffsrumpf(k, 1.9, .38, .36, .2, .42, c, band=band, spiegel_=.8); k.box(c[1], (0, Y(-.85) - .1, -.78), (.6, .3, .36), b=0); k.box(deckel, (0, Y(-.85) + .2, -.78), (.66, .04, .42), b=0); k.box(c[1], (0, Y(.7) - .08, .66), (.36, .16, .26), b=0); [flach(k, GLUT, (x, Y(-1) * .68, -.965), .12, .14, PI, 'g') for x in (-.16, .0, .16)]
        [[k.box(0x2c2018, (e * (B(q) * .99), .2, q * .95), (.06, .09, .1), b=0) for q in (-.4, -.05, .3)] for e in (1, -1)]
        for z, h, w in ((.34, 1.7, .85), (-.16, 1.95, 1.0)): k.rod(EICHE, (0, .2, z), (0, h, z), .034, 6, .7); rahsegel(k, (0, h - .14, z + .04), w, h * .42, zeichen=zeichen); k.cyl(EICHE2, (0, h - .1, z), .07, .07, 6)
        k.rod(EICHE, (0, .4, -.66), (0, 1.5, -.66), .028, 5); lateinsegel(k, (0, 1.42, -.66), .6, .7); k.rod(EICHE2, (0, .5, .85), (0, .78, 1.3), .025, 5); wimpel(k, (0, 1.95, -.16), .36, .18); [k.beam(ROPE, (0, 1.75, -.16), (e * .34, .36, z), .014, .014, 0) for e in (1, -1) for z in (-.36, .06)]
def gondel(k, p, ry=0, s=1., c=0x26242a, polster=0xa82f34):
    """Gondel: schwarz, schlank, Bugeisen, Polster, Ruder"""
    with k.at(p, ry, s):
        B, Y = schiffsrumpf(k, 1.9, .17, .12, .3, .24, (c, tint(c, 1.35), c), 0x5a3a28, band=GOLD, spiegel_=.15, kiel=.1); k.box(polster, (0, .13, -.12), (.24, .1, .3), b=0); k.box(tint(polster, .8), (0, .2, -.3), (.24, .18, .06), b=0); P = [(.0, 0), (.1, .02), (.1, .1), (.05, .12), (.1, .16), (.05, .2), (.1, .24), (.05, .28), (.14, .36), (.02, .44), (-.03, .3)]
        with k.at((0, .36, 1.0), PI / 2): [teile(k, [(x * -1, y) for x, y in P], 1., 0xcfd4da, z) for z in (.008,)]; k.beam(0xcfd4da, (0, -.05, 0), (-.0, .42, 0), .03, .03, 0)
        k.beam(EICHE2, (.16, .2, -.3), (.6, -.1, -1.0), .03, .03, 0)
def galeere(k, p, ry=0, s=1., c=(0x8f2f2a, 0xa8432f, 0x50321c), ruder=7, segel=True, zeichen=None):
    """Galeere: flach und lang, Rammsporn, Ruderreihe, Zeltdach am Heck, Lateinsegel"""
    with k.at(p, ry, s):
        B, Y = schiffsrumpf(k, 2.3, .28, .2, .12, .34, c, band=GOLD, spiegel_=.5, kiel=.16); k.beam(c[1], (0, .22, 1.1), (0, .26, 1.6), .07, .07, 0); k.cone(GOLD, (0, .26, 1.58), .05, .16, 5, (PI / 2, 0, 0)); [k.beam(0xe0bd8c, (e * .24, .2, -.55 + i * .2), (e * .72, -.05, -.68 + i * .2), .022, .022, 0) for e in (1, -1) for i in range(ruder)]; tonnendach(k, (0, .62, -.92), .5, .4, .2, PI / 2, .04, .04, D_TUCH, stirn=None); [k.beam(EICHE2, (e * .2, .3, z), (e * .2, .64, z), .03, .03, 0) for e in (1, -1) for z in (-1.12, -.72)]
        if segel: k.rod(EICHE, (0, .1, .2), (0, 1.5, .2), .03, 6, .7); lateinsegel(k, (0, 1.38, .2), 1.1, .9, zeichen=zeichen); wimpel(k, (0, 1.46, .2), .3, .15)
# ---------- Höfe ----------
def boxen_(k, x0, w, h, n=3, farben=(0x8a5a34, 0xe6dccb, 0x5a3a24), z=-1.95, tief=1.2, wand=0x5a3c26, tier=pferd, rueck=True, y=0.):
    """Stallboxen unter einem Dach: Rückwand, Gatter, Heu, Tiere"""
    rueck and k.box(wand, (x0, y, z), (w, h, .12), b=0)
    for i in range(n): x = x0 - w / 2 + w * (i + .5) / n; [rel(k, k.pick([0x9a6a3c, 0x85592f]), (x, y + .08 + .17 * j, z + tief), w / n - .12, .15, .05) for j in range(3)]; flach_oben_r(k, HALM, y + .03, w / n - .1, 1.0, (x, z + .6)); i % 2 == 0 and tier(k, (x, y, z + .7), 0, farben[i % 3]); i % 2 and heuballen(k, (x, y, z + .65), .2)
def koppel_(k, zaunf=zaun, c=0xcdb27c, tier=pferd, farben=(0x5a3a24, 0xe6dccb), trog=MARMOR2):
    """Koppel vor dem Stall (z −.3 … 2.1) mit zwei Tieren und Tränke"""
    platz(k, (0, 0, 0), 4.4, 4.3, c, n=16); [zaunf(k, a, b) for a, b in (((-2.1, 2.1), (-.5, 2.1)), ((.7, 2.1), (2.1, 2.1)), ((2.12, -.3), (2.12, 2.0)), ((-2.12, -.3), (-2.12, 2.0)))]; tier(k, (-.5, 0, .75), .9, farben[0]); tier(k, (.95, 0, 1.25), -2.3, farben[1]); k.box(trog, (1.75, 0, .25), (.36, .28, .95), b=.02); flach_oben_r(k, WASSER, .285, .24, .82, (1.75, .25)); heuhaufen(k, (-1.6, 0, 1.45), .36); heuballen(k, (-1.55, 0, .6), .3); [anker(k, 'laterne', (x, 0, 1.9), 1.05) for x in (-.6, .8)]
def bahnen(k, c=SAND, gras=0xb9b070, marke=0xf0e8d4, schranke=None, zaunf=None, art='bogen', xs=(.1, .95, 1.75)):
    """Schießbahnen rechts (x −.4 … 2.1), Platz für das Schützenhaus links hinten"""
    platz(k, (0, 0, 0), 4.4, 4.3, gras, n=16); platz(k, (.75, 0, .1), 2.5, 2.9, c); [scheibe(k, (x, 0, -1.3 + .1 * abs(i - 1)), (1 - i) * .12, 1.15) for i, x in enumerate(xs)]; [k.box(marke, (x, .02, .25), (.05, .025, 1.7), b=0) for x in (.52, 1.35)]; (schranke or (lambda k: (k.beam(EICHE2, (-.2, .42, 1.3), (2.0, .42, 1.3), .08, .08, 0), [k.beam(EICHE2, (x, 0, 1.3), (x, .46, 1.3), .08, .08, 0) for x in (-.15, .9, 1.95)])))(k); waffenstaender(k, (.9, 0, 1.75), 0, art); korb(k, (.0, 0, 1.6), .14, ware=None); korb(k, (1.85, 0, 1.65), .14, ware=None); zaunf and zaunf(k, (-.3, 2.12), (2.1, 2.12)); [anker(k, 'laterne', (x, 0, 1.0), 1.05) for x in (-.6, 2.08)]
def hafen_(k, kaic, belag=None, pc=EICHE, boden=SAND, kran_=(1.62, -.75, .15, 2.1, 1.35), boot_=None, lampe=True, tonnen=True, steg=2.95):
    """Kai, zwei Stege, Waren; der Speicher steht an Land bei z −2.8 … −1"""
    platz(k, (0, 0, -1.9), 4.3, 2.2, boden, n=14); kai(k, *kaic, belag=belag); stege(k, pc=pc, z1=steg); kran_ and kran(k, (kran_[0], .18, kran_[1]), *kran_[2:]); tonnen and (kiste(k, (-1.85, .2, -.35), .36, .2), kiste(k, (-1.45, .2, -.45), .3, -.2), fass(k, (-1.0, .2, -.35), .95), fass(k, (-.72, .2, -.5), .85)); korb(k, (.1, .2, -.3), .17, ware=(0xa9bcc2, 0x8fa4ac)); korb(k, (.45, .2, -.42), .15, ware=(0xa9bcc2, 0xd0342c)); netz(k, (.1, .14, .35), .9, .5); lampe and [mastlaterne(k, (x, .2, steg - .23), .7) for x in (1.98, -1.98)]; sack(k, (1.6, .22, .7)); kiste(k, (-1.85, .22, 1.1), .3, .1); boot_ and boot_(k); anker(k, 'laterne', (1.1, .2, 0)); anker(k, 'laterne', (-.2, .2, -.1))
def tor_(k, arm, turm_, mitte, c=EICHE2, band=EISEN, blatt=None):
    """Stadttor ±2,25 × ±0,82: Mauerstümpfe aus arm(k), turm_(k, e) je Seite (Ursprung x = ±1,25), mitte(k) über dem Durchgang, bewegliches Teil door"""
    for e in (0, PI):
        with k.at((0, 0, 0), e):
            with k.at((1.5, 0, 0)): arm(k)
    k.ao, k.aos = .9, .74
    for e in (1, -1):
        with k.at((e * 1.25, 0, 0)): turm_(k, e)
    mitte(k)
    with k.part('door', (0, 0, 0)):
        if blatt: blatt(k)
        else: k.box(EICHE3, (0, 0, 0), (1.5, 1.17, .05), b=0); [[rel(k, c, (-.75 + 1.5 * (i + .5) / 8, 0, q * .025), .18, 1.18, .03, 0 if q > 0 else PI) for i in range(8)] for q in (1, -1)]; [[rel(k, band, (0, y, q * .05), 1.48, .08, .02, 0 if q > 0 else PI) for y in (.22, .85)] for q in (1, -1)]; [knauf(k, GOLD, (e * .14, .55, .06), .04) for e in (1, -1)]
def beidseitig(k, f):
    """f(k) für Vorder- und Rückseite (z > 0 gedacht)"""
    for e in (0, PI):
        with k.at((0, 0, 0), e): f(k)
def rueckseite(k, A, p, w, h, tuer=(.5, .84), xs=None):
    """Tür und Fenster für die Rückwand (z = p.z), damit ein Haus auch von hinten bewohnt aussieht"""
    with k.at(p, PI): tuer and A.tuer(k, (0, .06, 0), *tuer); [A.fenster(k, (x, h * .42, 0), .28, .38) for x in (xs or (-w * .32, w * .32))]
def kugeln(k, p, r=.055, c=0x3c4048): [knauf(k, c, (p[0] + x * r * 2, p[1] + y * r * 1.6 + r, p[2] + z * r * 2), r) for x, y, z in ((-.5, 0, -.5), (.5, 0, -.5), (-.5, 0, .5), (.5, 0, .5), (0, 1, 0))]
def geschuetz(k, p, ry=0, s=1., c=0xb0803a, holz=EICHE2, rad=0x9a6a3c):
    """Geschütz auf Räderlafette als Zier"""
    with k.at(p, ry, s): [rad_(k, (e * .2, .2, 0), .2, 0, rad, 8, .045) for e in (1, -1)]; k.beam(holz, (0, .24, .08), (0, .05, -.55), .13, .1, 0); k.rod(holz, (-.22, .2, 0), (.22, .2, 0), .03, 5); dreh(k, [c, tint(c, 1.15), c, tint(c, 1.2), c, 0x1c1814], [(.0, -.3), (.09, -.26), (.085, -.1), (.07, .15), (.06, .45), (.075, .48), (.03, .48)], 8, p=(0, .32, 0), r=(PI / 2 - .1, 0, 0))
def rohr_(k, p, ry=0, s=1., c=0x4a4d54, steil=.08):
    """Geschützrohr allein, Mündung nach +z (für Schießscharten und Wälle)"""
    with k.at(p, ry, s): dreh(k, [c, tint(c, 1.2), c, tint(c, 1.25), 0x1c1814], [(0, -.3), (.1, -.26), (.08, .1), (.065, .42), (.085, .46), (.04, .46)], 8, r=(PI / 2 - steil, 0, 0))
# ---------- Figuren (Aufruf aus stilf_*.py) ----------
def wappenschild_(k, H, zeichen=None, form='rund', g=(.16, .16), c=T, rand=None, reiter=False, wolb=.025, zr=.66, z=None, **kw):
    """Schild mit flachem Zeichen zeichen(k, r, z); zu Pferd reiter=True. c = Farbe oder muster(…)"""
    import stilkit as K; p = (-.1, H[1], H[2]) if reiter else (-.045, H[1], H[2] + .05)
    def z_(k): zeichen and zeichen(k, min(g) * zr, (wolb if z is None else z) + .004)
    K.schild(k, p, form, g, -1.05 if reiter else -.4, farben=c, rand=K.M_BRONZE if rand is None else rand, wolb=wolb, buckel=None, zeichen=z_, **kw)
def musketengabel(k, H, c=None):
    """Stützgabel unter der schweren Muskete: gehört in den linken Arm"""
    import stilkit as K; K.rohr(k, c or K.HOLZ, [(H[0] + .012, H[1] - .005, H[2] + .03, .009, .009), (H[0] + .03, H[1] - .46, H[2] + .09, .008, .008)], 6, 1); [K.rohr(k, K.EISEN, [(H[0] + .012, H[1] - .012, H[2] + .03, .006, .006), (H[0] + .012 + e * .022, H[1] + .012, H[2] + .03, .006, .006)], 5, 1) for e in (1, -1)]
def halskrause(k, c=0xf4eedf, r=.1, y=.515):
    """Gefältelte Halskrause"""
    import stilkit as K; n = K.q(22, 10); K.rohr(k, c, [(0, y, .0, r * .7, r * .62), (0, y + .008, .002, r, r * .88), (0, y + .022, .002, r, r * .88), (0, y + .03, 0, r * .7, r * .62)], n, 1, 'v', (.8, 1.12), fold=lambda t, h: 1 + .06 * math.cos(h * 11))
def schlitzhose(k, c=T, c2=0xf0b83a, strumpf=0xa8322d, schuh=0x3a2519, weite=1.):
    """Geschlitzte Pumphose bis zum Knie, Strümpfe, flache Schuhe"""
    import stilkit as K; S = K.S
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * S.HX, S.HIP, 0)), k.at((0, 0, 0), 0, (.94, (S.HIP + S.UP) / S.HIP, 1)):
            x = s * .006; fern = not S.FEIN[0]; K.rohr(k, strumpf, [(x, -.09, .004, .042, .045), (x, -.16, 0, .04, .043), (x, -.22, 0, .034, .038)][::2 if fern else 1], 12, 1, K.mt(strumpf), (.85, 1.)); K.rohr(k, c, [(0, .025, 0, .052, .056), (x, -.03, .006, .07 * weite, .074 * weite), (x, -.09, .008, .072 * weite, .076 * weite), (x, -.125, .004, .046, .05)], 16, 2, K.mt(c), (.72, 1.05), fold=lambda t, h: 1 + .05 * math.cos(h * 7))
            c2 is not None and [K.platte(k, c2, [(-.008, -.042), (.008, -.042), (.008, .042), (-.008, .042)], .008, (x + math.sin(a) * .068 * weite, -.05, .006 + math.cos(a) * .073 * weite), (0, a, 0), m=K.mt(c2)) for a in ((-.55, .55) if fern else (-1.3, -.45, .45, 1.3))]
            K.rohr(k, schuh, [(x, -.243, -.046, .02, .016), (x, -.24, -.03, .036, .029), (x, -.242, .01, .038, .032), (x, -.25, .055, .04, .022), (x, -.254, .1, .014, .01)][::2 if fern else 1], 11, 1, K.mt(schuh), up=(0, 1, 0))
def haube_(k, c, P, *a, **kw):
    """haube() am Kopf; die Farbliste darf kürzer sein als die Zahl der Ringe (die letzte Farbe gilt weiter)"""
    import stilkit as K
    with K.im_kopf(k): K.haube(k, (c + [c[-1]] * len(P))[:len(P) - 1] if isinstance(c, list) else c, P, *a, **kw)
def reif_(k, *a, **kw):
    import stilkit as K
    with K.im_kopf(k): K.reifband(k, *a, **kw)
def feder_(k, *a, **kw):
    import stilkit as K
    with K.im_kopf(k): K.busch_(k, *a, **kw)
# ---------- Pflaster, Türme, Mühlen (Gebäude) ----------
def wellen(k, p, w, d, c=0xf2eddf, c2=0x4b4c55, n=None, a=.07, y=.055, ry=0, s=None):
    """Wellenpflaster (Calçada): dunkle Wellenbänder auf hellem Stein"""
    n = n or max(2, round(d / .32)); m = max(6, round(w / .22)); b = d / n
    with k.at(p, ry):
        flach_oben_r(k, c, y - .008, w, d); V, F = [], []
        for j in range(n):
            for i in range(m + 1): x = -w / 2 + w * i / m; z = -d / 2 + b * (j + .5) + a * math.sin(i * 1.25); V += [(x, y, z + b * .2), (x, y, z - b * .2)]
            o = j * (m + 1) * 2; F += [(o + 2 * i, o + 2 * i + 2, o + 2 * i + 3, o + 2 * i + 1) for i in range(m)]
        faces(k, V, F, [rgb(c2)] * len(F))
def leuchtturm(k, p, r=.4, h=2., c=0xfaf6ea, c2=0xb93a2e, baender=3, hut=0xb93a2e, n=12, tuer=None, feuer=True):
    """Runder Leuchtturm mit Farbbändern, Umgang und leuchtender Laterne. Gibt die Spitze zurück"""
    with k.at(p):
        m = baender * 2 + 1; R_ = lambda t: r * (1 - .3 * t); dreh(k, [c if i % 2 == 0 else c2 for i in range(m)], [(R_(i / m), h * i / m) for i in range(m + 1)], n); dreh(k, [MARMOR2, MARMOR], [(r * .7, h - .08), (r * 1.02, h), (r * 1.02, h + .07), (0, h + .07)], n); [k.beam(0x3a3d44, (math.sin(a) * r * .95, h + .07, math.cos(a) * r * .95), (math.sin(a) * r * .95, h + .24, math.cos(a) * r * .95), .022, .022, 0) for a in [i / 8 * TAU for i in range(8)]]; ring(k, 0x3a3d44, (0, h + .24, 0), r * .95, .016, n=10)
        dreh(k, GLUT, [(r * .46, h + .07), (r * .46, h + .4)], 8, 'g'); [k.beam(0x3a3d44, (math.sin(a) * r * .5, h + .07, math.cos(a) * r * .5), (math.sin(a) * r * .5, h + .42, math.cos(a) * r * .5), .03, .03, 0) for a in [(i + .5) / 4 * TAU for i in range(4)]]; kuppel(k, (0, h + .42, 0), r * .58, r * .55, 'rund', hut, None, 10, None, GOLD, MARMOR2); tuer and tuer(k); [fenster_schlitz(k, (0, h * t, R_(t) * .97), .09, .2, 0, MARMOR2) for t in (.45, .72)]
    return p[1] + h + .42 + r * .85
def segelmuehle(k, p, r=.55, h=1.3, l=.9, c=0xfaf6ea, band=0x7fa0bd, hut=0x5a4636, tuch=(0xf6efdc, T), tuer=None, n=14):
    """Weißer Mühlenturm mit vier dreieckigen Tuchsegeln"""
    with k.at(p):
        dreh(k, [band, c, c, band], [(r * 1.04, 0), (r * 1.02, .2), (r * .96, h * .5), (r * .9, h - .05), (r * .97, h + .03)], n); spitzdach(k, (0, h + .02, 0), r * 1.12, .55, n=10, deck=Deck('schindel', [hut, tint(hut, 1.2)], br=.3, la=.3), spitze=False); tuer and tuer(k); q0 = (0, h + .08, r * 1.15); k.rod(EICHE, (0, h + .14, 0), (0, h + .08, r * 1.3), .05, 6)
        with k.at(q0):
            for i in range(4):
                a = .35 + i * PI / 2; u, v = (math.sin(a), math.cos(a)), (math.cos(a), -math.sin(a)); q = lambda s, t, z=.06: (u[0] * s + v[0] * t, u[1] * s + v[1] * t, z); k.beam(EICHE2, q(0, 0), q(l, 0), .04, .04, 0); cc = tuch[i % 2]; zwei(k, [q(.12, .02, .07), q(l * .97, .02, .07), q(l * .8, l * .52, .13)], [(2, 1, 0)], cc, 't' if cc == T else 'v'); k.beam(ROPE, q(l * .97, 0), (math.sin(a + PI / 2) * l * .97, math.cos(a + PI / 2) * l * .97, .06), .014, .014, 0)
def cabacete(k, c, rand=None, feder=None):
    """Mandelförmiger Helm mit schmaler Krempe und kleiner Spitze nach hinten"""
    haube_(k, [tint(c, .75), c, c, tint(c, 1.1), c], [(.138, .1), (.1, .116), (.098, .145), (.075, .185), (.03, .225), (0, .24)], .03, .13); rand is not None and reif_(k, rand, .118, .099, .012); feder is not None and feder_(k, feder, .2, .75)
def seemuetze(k, c, rand=None, bommel=None, h=.17):
    """Gestrickte Seemannsmütze mit umgeschlagenem Rand"""
    haube_(k, c, [(.09, .13), (.088, .15), (.06, h + .01), (0, h + .022)], .03, .14); haube_(k, rand or tint(c, .7), [(.098, .1), (.103, .108), (.1, .138), (.086, .142)], .03, .14)
    if bommel is not None:
        import stilkit as K
        with K.im_kopf(k): K.kugel(k, bommel, (0, h + .03, -.01), (.024, .022, .024), 8)
def streifenhemd(k, c=0xf4ecd8, c2=T, ys=(.3, .345, .39, .435), b=.02, ab=None):
    """Ringelhemd der Matrosen"""
    import stilkit as K; K.rumpf(k, c, kragen=None, offen=False, rock=False, guertel=None); [K.reif(k, c2, y, y + b, m=K.mt(c2)) for y in ys]
def ruestkragen(k, c, rand):
    """Ringkragen aus Stahl über dem Wams"""
    import stilkit as K; K.schulterkragen(k, c, .135, .425, saum=rand)
def beinkleid(k, c=(T, 0xf4ecd8), schuh=0x3a2519, streif=None, stiefel=None):
    """Enge Strumpfhose, jedes Bein in eigener Farbe (mi-parti); stiefel = hoher Schaft in dieser Farbe"""
    import stilkit as K; S = K.S
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * S.HX, S.HIP, 0)), k.at((0, 0, 0), 0, (.94, (S.HIP + S.UP) / S.HIP, 1)):
            x = s * .006; fern = not S.FEIN[0]; f = c[i]; K.rohr(k, f, [(0, .025, 0, .052, .056), (x, -.04, .004, .055, .06), (x, -.11, .003, .046, .05), (x, -.16, -.002, .044, .048), (x, -.225, 0, .034, .038)][::2 if fern else 1], 14, 1 if fern else 2, K.mt(f), (.82, 1.04)); streif is not None and [K.platte(k, streif, [(-.007, -.1), (.007, -.1), (.007, .07), (-.007, .07)], .006, (x + s * .05, -.08, .004), (0, s * PI / 2, 0))]
            stiefel is not None and K.rohr(k, stiefel, [(x, -.235, 0, .04, .044), (x, -.13, 0, .049, .053), (x, -.1, 0, .056, .06), (x, -.098, 0, .05, .054)], 12, 1, K.mt(stiefel))
            sc = stiefel if stiefel is not None else schuh; K.rohr(k, sc, [(x, -.243, -.046, .02, .016), (x, -.24, -.03, .036, .029), (x, -.242, .01, .038, .032), (x, -.25, .055, .04, .022), (x, -.254, .1, .014, .01)][::2 if fern else 1], 11, 1, K.mt(sc), up=(0, 1, 0))
LOEWE = [(-.78, -.62), (-.58, -.62), (-.5, -.2), (.1, -.24), (.22, -.62), (.42, -.62), (.4, -.1), (.62, .02), (.84, .12), (.84, .42), (.66, .62), (.36, .6), (.22, .3), (-.5, .24), (-.72, .1), (-.92, .34), (-.98, .28), (-.8, -.04)]
FLUEGEL = [(-.3, .1), (.16, .16), (-.06, .5), (-.5, .92), (-.34, .5), (-.72, .7), (-.46, .36), (-.78, .36)]
