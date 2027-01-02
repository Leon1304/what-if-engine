"""Zusatzteile für die erfundenen Völker 1 bis 6 (Sonnharen, Frostgard, Glutmoor, Weitgras, Grünstrom, Jadehöh). Setzt auf stilbaukit.py auf, ändert dort nichts.
Zeichen (k, r) für wappen/banner: z_sonne z_geweih z_flamme z_horn z_blatt z_stufe
Flächen: haut (Punktgitter, beidseitig) · segel (hängendes Tuch zwischen vier Punkten) · blatt (großes Blatt) · blattdach, blattkranz (Dächer aus Blättern) · schnee (Decke auf einem Dach aus stilbau.dach) · eiszapfen · schneehuegel
Bauteile: leiter · flammen · feuerschale · sonnenscheibe · pfahlrost · geweih_ · hoerner · kamel_ · bison_ · hirsch_ · hund_ · tuempel · schilfrohr · scheibe_jade"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilbaukit import *
WEISS, SCHNEE, GLUT_ = 0xf6efdd, 0xf2f6fb, 0xff8a2a
# ---------- Zeichen ----------
def _f(k, P, c, z=.045, m='v'):
    a = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1])); I = tuple(range(len(P))); faces(k, [(x, y, z) for x, y in P], [I if a > 0 else tuple(reversed(I))], [rgb(c)], m)
def _teile(k, P, r, c, z=.045):
    """Vieleck mit Einbuchtungen: in Dreiecke zerlegt"""
    P = [(x * r, y * r) for x, y in P]; a = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1])); P = P if a > 0 else P[::-1]; I = list(range(len(P))); F = []; kr = lambda a, b, c: (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    while len(I) > 3:
        for j in range(len(I)):
            u, v, w = I[j - 1], I[j], I[(j + 1) % len(I)]
            if kr(P[u], P[v], P[w]) > 0 and not any(kr(P[u], P[v], P[q]) > 0 and kr(P[v], P[w], P[q]) > 0 and kr(P[w], P[u], P[q]) > 0 for q in I if q not in (u, v, w)): F.append((u, v, w)); I.pop(j); break
        else: break
    F.append(tuple(I)); faces(k, [(x, y, z) for x, y in P], F, [rgb(c)] * len(F))
def z_sonne(k, r, c=GOLD, n=8):
    for i in range(n): a = i / n * TAU; q = r * .95; w = .2; _f(k, [(math.sin(a - w) * r * .56, math.cos(a - w) * r * .56), (math.sin(a) * q, math.cos(a) * q), (math.sin(a + w) * r * .56, math.cos(a + w) * r * .56)], c)
    _f(k, [(math.sin(i / 10 * TAU) * r * .44, math.cos(i / 10 * TAU) * r * .44) for i in range(10)], c, .05)
GEWEIH = [(-.1, -.8), (.1, -.8), (.14, -.25), (.5, -.05), (.9, .3), (.86, .8), (.7, .4), (.58, .28), (.56, .75), (.42, .7), (.4, .16), (.12, .0), (0, .1), (-.12, .0), (-.4, .16), (-.42, .7), (-.56, .75), (-.58, .28), (-.7, .4), (-.86, .8), (-.9, .3), (-.5, -.05), (-.14, -.25)]
def z_geweih(k, r, c=WEISS): _teile(k, GEWEIH, r * .95, c)
def z_flamme(k, r, c=0xffb03a): _teile(k, [(0, -.85), (.42, -.7), (.62, -.3), (.5, .1), (.3, .0), (.34, .42), (.05, .95), (-.02, .45), (-.28, .2), (-.34, .4), (-.58, -.05), (-.58, -.45), (-.36, -.74)], r * .95, c); _f(k, [(0, -r * .7), (r * .26, -r * .42), (r * .05, r * .12), (-r * .24, -r * .4)], 0xfff0b0, .05)
def z_horn(k, r, c=WEISS):
    for e in (1, -1): _teile(k, [(e * .1, -.3), (e * .5, -.28), (e * .8, .05), (e * .82, .5), (e * .66, .86), (e * .62, .42), (e * .42, .1), (e * .1, .08)], r * .95, c)
    _f(k, [(-.2 * r, .16 * r), (.2 * r, .16 * r), (.15 * r, -.45 * r), (0, -.75 * r), (-.15 * r, -.45 * r)], c, .05)
def z_blatt(k, r, c=0xd9f0a0):
    _teile(k, [(0, -.95), (.5, -.45), (.66, .05), (.45, .55), (0, 1.), (-.45, .55), (-.66, .05), (-.5, -.45)], r * .92, c); _f(k, [(-.05 * r, -.9 * r), (.05 * r, -.9 * r), (.02 * r, .8 * r), (-.02 * r, .8 * r)], 0x4f8032, .052)
    for y in (-.35, .05, .4): [_f(k, [(0, y * r), (e * .42 * r, (y + .26) * r), (e * .4 * r, (y + .34) * r), (0, (y + .1) * r)], 0x4f8032, .052) for e in (1, -1)]
def z_stufe(k, r, c=0xe9f5e6):
    """Jadescheibe in gestuftem Viereck"""
    _teile(k, [(-.8, -.35), (-.55, -.35), (-.55, -.6), (-.3, -.6), (-.3, -.85), (.3, -.85), (.3, -.6), (.55, -.6), (.55, -.35), (.8, -.35), (.8, .35), (.55, .35), (.55, .6), (.3, .6), (.3, .85), (-.3, .85), (-.3, .6), (-.55, .6), (-.55, .35), (-.8, .35)], r * .95, c); _f(k, [(math.sin(i / 10 * TAU) * r * .5, math.cos(i / 10 * TAU) * r * .5) for i in range(10)], 0x2f9c84, .05); _f(k, [(math.sin(i / 8 * TAU) * r * .18, math.cos(i / 8 * TAU) * r * .18) for i in range(8)], c, .055)
# ---------- Flächen ----------
def haut(k, G, c, m='v', beid=True, cu=None):
    """Fläche aus Punktreihen G[i][j], Oberseite dort, wo i × j nach oben zeigt; c = Farbe oder Funktion (i, j)"""
    a, b = len(G), len(G[0]); V = [tuple(p) for z in G for p in z]; F = [(i * b + j, (i + 1) * b + j, (i + 1) * b + j + 1, i * b + j + 1) for i in range(a - 1) for j in range(b - 1)]; C = [rgb(c(i, j) if callable(c) else tint(c, k.R(.95, 1.04))) for i in range(a - 1) for j in range(b - 1)]; faces(k, V, F, C, m)
    if beid: faces(k, [(x, y - .012, z) for x, y, z in V], [tuple(reversed(f)) for f in F], [tint(cu or (c if not callable(c) else c(0, 0)), .6)] * len(F), m)
def segel(k, A, B, C, D, sag=.16, n=4, c=T, c2=None):
    """Tuch zwischen vier Punkten (A B hinten, D C vorn), hängt in der Mitte durch; c2 = zweite Streifenfarbe"""
    m = 't' if c == T else 'v'; L = lambda p, q, t: [p[i] + (q[i] - p[i]) * t for i in range(3)]
    def P(u, v): x = L(L(A, B, u), L(D, C, u), v); x[1] -= sag * 16 * u * (1 - u) * v * (1 - v) * .5 + sag * .5 * (4 * u * (1 - u) + 4 * v * (1 - v)) * .5; return tuple(x)
    if c2 is None: haut(k, [[P(j / n, i / n) for j in range(n + 1)] for i in range(n + 1)], lambda i, j: tint(c, .92 + .1 * ((i + j) % 2)), m)
    else: [haut(k, [[P((s + j) / (n + 2), i / n) for j in (0, 1)] for i in range(n + 1)], c2 if s % 2 else c, 'v' if s % 2 else m) for s in range(n + 2)]
def stangen(k, P, c=EICHE2, r=.032, knopf=GOLD): [(k.rod(c, (x + (x - x) , 0, z), (x, y + .1, z), r, 5), knopf and knauf(k, knopf, (x, y + .13, z), .05)) for x, y, z in P]
def vordach(k, p, w=.8, d=.5, h=.75, c=0x6a4a30, rand=WEISS):
    """Sonnentuch in Spielerfarbe vor einer Tür: helle Randstreifen, zwei Stangen; p = Boden an der Wand, h = Höhe an der Wand"""
    with k.at(p):
        H = h * .8; X = (-w / 2, -w / 2 + .09, w / 2 - .09, w / 2)
        for i in range(3): m, f = ('t', ZIEGEL) if i == 1 else ('v', rand); haut(k, [[(X[i], h, 0), (X[i], (h + H) / 2 - .03, d / 2), (X[i], H, d), (X[i], H - .11, d + .03)], [(X[i + 1], h, 0), (X[i + 1], (h + H) / 2 - .03, d / 2), (X[i + 1], H, d), (X[i + 1], H - .11, d + .03)]][::-1], f, m)
        [k.rod(c, (e * (w / 2 - .03), 0, d), (e * (w / 2 - .03), H + .04, d), .028, 5) for e in (1, -1)]; [knauf(k, GOLD, (e * (w / 2 - .03), H + .07, d), .04) for e in (1, -1)]
def blatt(k, a, b, w=.4, c=0x6fa040, m='v', bogen=.16, falz=.22, beid=True, rippe=None, hoch=(0, 1, 0)):
    """Großes Blatt vom Stiel a zur Spitze b; falz = so weit hängen die Ränder"""
    a, b = Vector(a), Vector(b); d = b - a; L = d.length; U = Vector(hoch); s = d.cross(U).normalized(); W = (.16, .78, 1., .72, .03); M = [a + d * t + U * bogen * L * 4 * t * (1 - t) for t in (0, .25, .55, .82, 1)]
    G = [[tuple(p + s * e * w / 2 * q - U * abs(e) * falz * w * q) for e in (-1, 0, 1)] for p, q in zip(M, W)]; F = lambda i, j: tint(c, (.9 if j else 1.08) * (1 if i % 2 else .96))
    if m == 't' and w > .3: q = [tuple(Vector(x) * .28 + Vector(y) * .72) for x, y in zip(G[2], G[3])]; haut(k, G[:3] + [q], F, m, beid); haut(k, [q] + G[3:], WEISS, 'v', beid); rippe = rippe or WEISS      # Spielerfarbe: helle Spitze und Rippe, hebt sich auch in Grün vom Laub ab
    else: haut(k, G, F, m, beid)
    rippe and [k.beam(rippe, tuple(p + U * .01), tuple(q + U * .01), .028, .028, 0) for p, q in zip(M, M[1:-1])]
def blattkranz(k, p, r0, r1, y0, y1, n=12, w=None, c=(0x6fa040,), m='v', ph=0., bogen=.16, spitze=0., rippe=None):
    """Ring aus Blättern von Radius r0/Höhe y0 nach außen r1/y1"""
    w = w or r1 * TAU / n * 1.25
    for i in range(n): a = ph + i / n * TAU; q = k.R(.94, 1.05); blatt(k, (p[0] + math.sin(a) * r0, p[1] + y0, p[2] + math.cos(a) * r0), (p[0] + math.sin(a) * r1 * q, p[1] + y1 + spitze, p[2] + math.cos(a) * r1 * q), w, tint(c[i % len(c)], k.R(.92, 1.08)), m, bogen, rippe=rippe)
def blattdach(k, p, r, h, n=12, lagen=3, deckel=True, t=(0,), g=(0x6a9a3c, 0x7fae48, 0x5c8a34)):
    """Rundes Dach aus Blattkränzen; t = welche Lagen (0 = unterste) in Spielerfarbe"""
    spitzdach(k, (p[0], p[1] - .05, p[2]), r * .86, h * .9, n=n, deck=Deck('tuch', [0x5a4a26], 'v', 9, 2.).neu(hell=(1, 1)), spitze=False) if 0 else dreh(k, 0x5a4a26, [(r * .8, .0), (r * .45, h * .5), (.05, h * .92)], n, p=p)
    for l in range(lagen): f0, f1 = l / lagen, (l + 1.35) / lagen; R = lambda f: r * (1 - min(f, .97)) ** .92; Y = lambda f: h * min(f, 1) ** 1.15; tt = l in t; blattkranz(k, p, max(.03, R(f1)), R(f0), Y(f1) + .05, Y(f0) - .02, max(6, n - 2 * l), None if l < lagen - 1 else R(f0) * .95, (ZIEGEL,) if tt else g, 't' if tt else 'v', ph=l * .27, bogen=.12)
    deckel and dreh(k, [0x8a6a34, 0xa98a4a], [(.1, h * .9), (.13, h + .02), (.05, h + .16), (0, h + .3)], 7, p=p)
def blattgiebel(k, p, w, d, h, ry=0, over=.3, seite=.25, lagen=2, n=None, t=(0,), g=(0x6a9a3c, 0x7fae48, 0x5c8a34), giebel=0xc9a566, schwung=.28):
    """Satteldach aus großen Blättern, First entlang x, an den Enden hochgezogen; giebel = Farbe der Giebelwand oder None"""
    Z = d / 2 + over; L = w + 2 * seite; n = n or max(3, round(L / .42)); H = lambda x, f: h * (1 - f) + schwung * abs(2 * x / L) ** 2.2 * (1 - f * .6) - h * (over / Z)
    with k.at(p, ry):
        for s in (0, PI):
            with k.at((0, 0, 0), s):
                haut(k, [[(x, H(x, f) - .05, f * Z * .93) for x in (-L / 2, -L / 4, 0, L / 4, L / 2)] for f in (0, .5, 1)], 0x6a5a2c)
                for l in range(lagen):
                    f1, f0 = (1 - l / lagen), max(0, 1 - (l + 1.3) / lagen); tt = l in t
                    for i in range(n + l % 2): x = -L / 2 + L * (i + .5 - .5 * (l % 2)) / n; x = max(-L / 2, min(L / 2, x)); blatt(k, (x * .97, H(x * .97, f0) + .03, f0 * Z), (x + k.R(-.04, .04), H(x, f1) + .0, f1 * Z + k.R(-.02, .06)), L / n * 1.3, tint(ZIEGEL if tt else k.pick(g), k.R(.9, 1.08)), 't' if tt else 'v', .1)
        if giebel is not None: [faces(k, [(e * w / 2, -.02, -d / 2), (e * w / 2, -.02, d / 2), (e * w / 2, H(w / 2, 0) - .06, 0)], [(0, 1, 2) if e < 0 else (2, 1, 0)], [rgb(giebel)]) for e in (1, -1)]
        Q = [(x, H(x, 0) + .06, 0) for x in (-L / 2 - .12, -L / 4, 0, L / 4, L / 2 + .12)]; [k.beam(0x8a6a34, a, b, .13, .13, 0) for a, b in zip(Q, Q[1:])]; [k.cone(0xa98a4a, (Q[i][0], Q[i][1], 0), .08, .3, 5) for i in (0, -1)]; return H(0, 0)
def schnee(k, p, w, d, h, ry=0, over=.3, seite=.2, kurve=1.28, sag=.16, bis=.34, dick=.1, seiten=(0, 1), c=SCHNEE):
    """Schneedecke auf einem Dach aus dach(k, p, w, d, h, …) mit denselben Werten: vom First bis etwa bis·Schräge, Rand zackig"""
    Z = d / 2 + over; L = w + 2 * seite + .04; H = lambda f: h * (1 - min(f, 1)) ** kurve; base = H((d / 2) / Z); Y = lambda x, f: H(f) - base + sag * (2 * x / L) ** 2 * (1 - f * .7); n = max(4, round(L / .34)); X = [-L / 2 + L * i / n for i in range(n + 1)]
    with k.at(p, ry):
        for s in seiten:
            with k.at((0, 0, 0), s * PI): E = [bis * k.R(.55, 1.35) for _ in X]; haut(k, [[(x, Y(x, f * e) + q + .05, f * e * Z + (.02 if f == 1 else 0)) for x, e in zip(X, E)] for f, q in ((0, dick), (.5, dick), (.92, dick * .9), (1, .035))], lambda i, j: tint(c, 1.02 if i < 2 else .93), beid=False)
        for e in (1, -1): x = e * L / 2; faces(k, [(x, Y(x, 0) - .02, 0), (x, Y(x, 0) + dick + .05, 0), (x, Y(x, bis * .5) + dick, bis * .5 * Z), (x, Y(x, bis * .5) - .02, bis * .5 * Z), (x, Y(x, bis * .5) + dick, -bis * .5 * Z), (x, Y(x, bis * .5) - .02, -bis * .5 * Z)], [(0, 1, 2, 3) if e < 0 else (3, 2, 1, 0), (5, 4, 1, 0) if e < 0 else (0, 1, 4, 5)], [tint(c, .95)] * 2)
def schneehuegel(k, p, r=.4, h=.14, c=SCHNEE): dreh(k, [tint(c, .96), c], [(r, 0), (r * .8, h * .55), (r * .4, h * .95), (0, h)], 9, p=p)
def eiszapfen(k, a, b, n=5, l=.2, c=0xcfe6f5): [dreh(k, c, [(.03, 0), (.018, -l * .5 * q), (0, -l * q)], 4, p=(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t)) for t, q in [((i + k.R(.2, .8)) / n, k.R(.5, 1.25)) for i in range(n)]]
# ---------- Bauteile ----------
def leiter(k, a, b, w=.24, n=None, c=EICHE2):
    """Leiter von a nach b (Mitte unten, Mitte oben), Sprossen entlang x"""
    L = math.dist(a, b); n = n or round(L / .24); [k.beam(c, (a[0] + e * w / 2, a[1], a[2]), (b[0] + e * w / 2, b[1], b[2]), .05, .05, 0) for e in (1, -1)]; [k.beam(c, *[(a[0] + e * w / 2 + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t) for e in (1, -1)], .035, .035, 0) for t in [(i + .5) / n for i in range(n)]]
def flammen(k, p, s=.1, marke=True, rauch=False):
    [knauf(k, q, (p[0] + math.sin(a) * s * .8, p[1] + s * h, p[2] + math.cos(a) * s * .8), s, 'g') for a, h, q in ((0, .9, 0xffb03a), (2.1, .7, 0xff8a2a), (4.2, .8, 0xffa03a))]; marke and k.mark('fire', p); rauch and k.mark('smoke', (p[0], p[1] + .15, p[2]))
def feuerschale(k, p, r=.28, h=.34, c=GOLD, rauch=False, marke=True): dreh(k, [c, c, tint(c, 1.15), GLUT_], [(r * .42, 0), (r * .25, h * .3), (r, h), (r * .88, h), (0, h * .92)], 10, p=p); flammen(k, (p[0], p[1] + h * .95, p[2]), r * .36, marke, rauch)
def sonnenscheibe(k, p, r=.4, ry=0, c=GOLD, n=12, t=.07, kern_=None):
    """Aufrechte Sonnenscheibe mit Strahlen, von beiden Seiten zu sehen"""
    R = [(math.sin(i / (2 * n) * TAU) * r * (1 if i % 2 == 0 else .66), math.cos(i / (2 * n) * TAU) * r * (1 if i % 2 == 0 else .66)) for i in range(2 * n)]; m = 2 * n; V = [(x, y, 0) for x, y in R] + [(0, 0, t), (0, 0, -t)]
    with k.at(p, ry): koerper(k, V, [(i, (i + 1) % m, m) for i in range(m)] + [((i + 1) % m, i, m + 1) for i in range(m)], [tint(c, 1.12 if i % 2 else .9) for i in range(m)] * 2); [dreh(k, [kern_ or tint(c, 1.15)], [(r * .44, t * .7), (r * .4, t * 1.35), (0, t * 1.6)], 12, r=(s * PI / 2, 0, 0)) for s in (1, -1)]
def pfahlrost(k, p, w, d, h=.5, c=(0x7a5a3a, 0x6a4c30, 0x8a6a48), pc=0x4f3a28, n=None, tief=0.):
    """Bohlenboden auf Pfählen, Oberkante h"""
    with k.at(p):
        nx, nz = max(2, round(w / .8)), max(2, round(d / .9)); [dreh(k, pc, [(.085, -tief), (.07, h - .08)], 6, p=(-w / 2 + .1 + (w - .2) * i / (nx - 1), 0, -d / 2 + .1 + (d - .2) * j / (nz - 1))) for i in range(nx) for j in range(nz) if i in (0, nx - 1) or j in (0, nz - 1)]; [k.box(pc, (0, h - .2, e * (d / 2 - .1)), (w + .1, .12, .12), b=0) for e in (1, -1)]
        n = n or max(3, round(w / .3)); [k.box(tint(k.pick(c), k.R(.9, 1.08)), (-w / 2 + w * (i + .5) / n, h - .09, k.R(-.02, .02)), (w / n * .94, .09, d), b=0) for i in range(n)]
    return p[1] + h
def geweih_(k, p, s=1., ry=0, c=0xe6dcc4):
    """Schaufelgeweih, liegt in der Ebene x-y"""
    with k.at(p, ry, s):
        for e in (1, -1): Q = [(0, 0, 0), (e * .16, .08, 0), (e * .34, .1, .02), (e * .46, .26, .03)]; [k.beam(c, a, b, .055 - .008 * i, .055 - .008 * i, 0) for i, (a, b) in enumerate(zip(Q, Q[1:]))]; [k.beam(c, a, b, .035, .035, 0) for a, b in (((e * .16, .08, 0), (e * .14, .26, .04)), ((e * .34, .1, .02), (e * .3, .32, .05)), ((e * .42, .2, .03), (e * .56, .3, .05)))]
def hoerner(k, p, s=1., ry=0, c=0xe9dfc6, spitz=0x5a4a3a):
    """Ein Paar geschwungene Rinderhörner, in der Ebene x-y"""
    with k.at(p, ry, s):
        for e in (1, -1): Q = [(e * .04, 0, 0), (e * .22, .0, 0), (e * .38, .12, 0), (e * .42, .3, 0), (e * .34, .46, 0)]; [k.rod(c if i < 2 else mix(c, spitz, .4 * (i - 1)), a, b, .06 - .014 * i, 5) for i, (a, b) in enumerate(zip(Q, Q[1:]))]
def _tier(k, p, ry, s, c, koerper_, beine_, hals, kopf_, dunkel=.72):
    with k.at(p, ry, s):
        k.blob(c, koerper_[0], koerper_[1], 1, .05); [k.beam(tint(c, dunkel), (x, y, z), (x, 0, z + .02), .085, .085, 0) for x, y, z in beine_]; k.beam(c, hals[0], hals[1], hals[2], hals[2] * 1.15, .02); k.blob(c, kopf_[0], kopf_[1], 0, .04)
def kamel_(k, p, ry=0, c=0xc9985a, last=True, s=1.):
    """Kamel mit Traglast, als Hofzier"""
    _tier(k, p, ry, s, c, ((0, .78, 0), (.21, .2, .42)), [(x, .72, z) for x in (-.13, .13) for z in (-.28, .28)], ((0, .78, .36), (0, 1.16, .62), .13), ((0, 1.22, .72), (.085, .09, .17)))
    with k.at(p, ry, s): k.blob(c, (0, .98, -.04), (.15, .18, .2), 1, .05); k.beam(tint(c, .7), (0, .8, -.42), (0, .5, -.5), .035, .035, 0); last and (haut(k, [[(x, y, z) for x, y in ((-.27, .62), (-.2, .99), (0, 1.13), (.2, .99), (.27, .62))] for z in (.24, 0, -.3)], lambda i, j: rgb(T), 't'), [k.box(0xb98a4e, (e * .3, .62, -.03), (.18, .28, .36), b=.03) for e in (1, -1)])
def bison_(k, p, ry=0, c=0x6a4630, s=1.):
    _tier(k, p, ry, s, c, ((0, .5, -.1), (.22, .24, .42)), [(x, .42, z) for x in (-.12, .12) for z in (-.36, .24)], ((0, .62, .22), (0, .52, .46), .3), ((0, .46, .52), (.13, .16, .15)))
    with k.at(p, ry, s): k.blob(tint(c, .72), (0, .7, .14), (.22, .22, .24), 1, .08); hoerner(k, (0, .55, .52), .42); k.blob(tint(c, .6), (0, .28, .5), (.07, .12, .07), 0, .1)
def hirsch_(k, p, ry=0, c=0x8a6a4a, s=1.):
    _tier(k, p, ry, s, c, ((0, .66, 0), (.18, .19, .4)), [(x, .6, z) for x in (-.1, .1) for z in (-.28, .28)], ((0, .72, .3), (0, .98, .46), .14), ((0, 1.02, .56), (.08, .09, .16)))
    with k.at(p, ry, s): geweih_(k, (0, 1.1, .48), .9); k.blob(0xd9ccb4, (0, .72, .32), (.13, .15, .12), 0, .1)
def hund_(k, p, ry=0, c=0x8d8a86, s=1.): _tier(k, p, ry, s, c, ((0, .3, 0), (.09, .1, .22)), [(x, .26, z) for x in (-.05, .05) for z in (-.14, .14)], ((0, .34, .16), (0, .46, .25), .08), ((0, .48, .31), (.06, .06, .1)))
def tuempel(k, p, r=.5, c=0x3f6a5a, rand=0x5a5a3a, n=12, glut=False):
    """Flaches Wasserloch mit Schlammrand; glut = glimmende Risse"""
    dreh(k, rand, [(r * 1.18, 0), (r * 1.08, .05), (r, .03)], n, p=p); flach_oben(k, c, (p[0], p[1] + .035, p[2]), r * 1.02, n)
    if glut: [flach_oben_r(k, GLUT_, .045, .07, r * k.R(.5, 1.1), (p[0] + k.R(-.4, .4) * r, p[2] + k.R(-.3, .3) * r), 'g') for _ in range(3)]
def schilfrohr(k, p, n=6, h=.7, r=.16, c=0x7c8f45):
    for i in range(n): a = k.R(0, TAU); q = k.R(0, r); hh = h * k.R(.7, 1.15); x, z = p[0] + math.sin(a) * q, p[2] + math.cos(a) * q; k.beam(tint(c, k.R(.9, 1.1)), (x, p[1], z), (x + k.R(-.08, .08), p[1] + hh, z + k.R(-.08, .08)), .025, .025, 0); i % 2 and k.rod(0x5a3a22, (x, p[1] + hh * .78, z), (x, p[1] + hh, z), .032, 5)
def scheibe_jade(k, p, r=.3, ry=0, c=0x3fae92, c2=0x2a8a74, t=.07):
    """Jadering, aufrecht, beidseitig"""
    n = 14; O = [(q, z) for q, z in ((.4, t * .5), (.55, t), (.9, t), (1, t * .3), (1, -t * .3), (.9, -t), (.55, -t), (.4, -t * .5))]; V = [(math.sin(i / n * TAU) * r * q, math.cos(i / n * TAU) * r * q, z) for i in range(n) for q, z in O]; m = len(O); F = [(i * m + j, i * m + (j + 1) % m, (i + 1) % n * m + (j + 1) % m, (i + 1) % n * m + j) for i in range(n) for j in range(m)]
    with k.at(p, ry): faces(k, V, [tuple(reversed(f)) for f in F], [tint(c2 if j in (0, 6, 7) else c, 1.08 if i % 3 else .92) for i in range(n) for j in range(m)])
def kruege(k, p, n=3, s=1., c=(TON, 0xb9583a, 0xd07f4c)): [amphore(k, (p[0] + (i % 2) * .17 - .05 * (i // 2), p[1], p[2] + (i // 2) * .16 + .05 * (i % 2)), s * k.R(.82, 1.02), c[i % len(c)]) for i in range(n)]
