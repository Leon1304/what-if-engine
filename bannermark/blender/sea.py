# Extra-Modelle: Schiffe, Brückenteile, Kanonen, Schützen, die Völker Weitgras (4), Grünstrom (5) und Jadehöh (6), Sturmküste (7), Tiere, Kleinkram.
# Schiffe: Bug +z, Wasserlinie y 0, alle Decks liegen über dem Wasser. Teile mast (Drehpunkt Mastfuß auf Deckhöhe), oarL (+x), oarR (−x).
# Völker, Trachten, Muster und Zeichen sind frei erfunden.
from units import *
CREAM, TAR, RED, TEAK, PINE, JADE, OBSI = 0xf0e6cc, 0x2c2622, 0xb5432f, 0x7c5230, 0xb98a56, 0x3fae86, 0x2f3540
# ---------- Werkzeuge ----------
def fq(k, P, out, c, m='v', jit=None):
    """Fläche, deren Vorderseite nach out zeigt (Newell-Normale, verträgt entartete Ecken)"""
    n = Vector((0, 0, 0)); [setattr(n, 'x', n.x) or n.__iadd__(Vector(P[i]).cross(Vector(P[(i + 1) % len(P)]))) for i in range(len(P))]
    i = tuple(range(len(P))); k.add(P, [i if n.dot(Vector(out)) > 0 else i[::-1]], c, m, jit=jit)
def lift(f, ao=.45, aos=.55, jit=.05, up=6.):
    """Für alles auf oder über dem Wasser: der Umgebungsschatten rechnet ohne Bodenplatte, sonst wird der Rumpf unter y 0 schwarz"""
    def g(k):
        k.cull = False; k.ao, k.aos, k.jit = ao, aos, jit; f(k); real = k.build
        def move(d):
            for nm, L in k.L.items():
                if nm in k.parts: k.parts[nm]['p'][1] += d
                else: L[0][:] = [(x, y + d, z) for x, y, z in L[0]]
        def build(name, coll):
            old = set(coll.objects); move(up); root = real(name, coll); move(-up)
            for o in set(coll.objects) - old:
                if o.get('part'): o.location.z -= up; o['p'] = [round(x, 4) for x in k.parts[o['part']]['p']]
                else:
                    for v in o.data.vertices: v.co.z -= up
            return root
        k.build = build
    return g
def lathe(k, P, c, n=10, p=(0, 0, 0), rx=0., ry=0., c2=None, m='v', jit=.03):
    """Drehkörper entlang +z aus Profil [(r, z), …] (Rohre, Fässer liegend)"""
    with k.at(p, ry), k.at((0, 0, 0), 0, 1, PI / 2 + rx): rev(k, P, c, n, c2, m, jit=jit)
def cannon(k, r, L, c, band, n=9, bore=.5, p=(0, 0, 0), rx=0., ry=0., back=.3, bands=(.02, .3, .62), ring_=1.14):
    """Rohr entlang +z: hinten −back·L mit Knauf, Mündung bei (1 − back)·L"""
    z = lambda f: (f - back) * L; R = lambda f: r * (1 - .3 * f); lathe(k, [(r * .3, z(-.05)), (r * .92, z(-.01)), (r, z(.03)), (R(.9), z(.9)), (R(.9) * 1.22, z(.93)), (R(.9) * 1.26, z(.985)), (R(.9) * 1.08, z(1)), (r * bore, z(1))], c, n, p, rx, ry)
    lathe(k, [(r * bore, z(1)), (r * bore, z(.9)), (0, z(.9))], 0x17120f, n, p, rx, ry, jit=0)
    with k.at(p, ry), k.at((0, 0, 0), 0, 1, rx):
        k.ball(c, (0, 0, z(-.08)), r * .34, 0)
        for f in bands: k.cyl(band, (0, 0, z(f)), R(f) * ring_, L * .045, n, 1, (PI / 2, 0, 0))
def ropeline(k, P, r=.009, c=ROPE): k.tube(c, P, r, 3)
def fishy(k, p, ry=0, s=1., c=0x9fb4bf, rz=0):
    """Kleiner Fisch, Kopf nach +z"""
    with k.at(p, ry, s, 0, rz): V = [(0, 0, .09), (.028, 0, .02), (0, .035, .02), (-.028, 0, .02), (0, -.03, .02), (0, 0, -.06), (0, .035, -.11), (0, -.035, -.11)]; k.add(V, [(0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 1), (5, 2, 1), (5, 3, 2), (5, 4, 3), (5, 1, 4), (5, 6, 7), (7, 6, 5)], c, jit=.06)
def limb(k, S, H, c, m='t', skin=SK2, w=1., droop=(.02, .03)):
    """Arm einer Besatzungsfigur von Schulter S zu Hand H"""
    s = 1 if S[0] > 0 else -1; E = ((S[0] + H[0]) / 2 + s * droop[0], (S[1] + H[1]) / 2 - droop[1], (S[2] + H[2]) / 2 - .01); k.rod(c, S, E, .04 * w, 4, .9, m=m); G = Vector(E) + (Vector(H) - Vector(E)) * 1.16; k.rod(skin, E, G, .03 * w, 4, 1.12)
def mate(k, p, ry=0, R=(.1, .24, .12), L=(-.1, .24, .12), sit=False, skin=SK2, hair=0x3a2418, hat='scarf', hc=T, hm='t', coat=T, cm='t', sl=None, leg_=0x5f4c3a, s=1.08, beard=None, hold=None, skirt=None, shoe=LEA2):
    """Sparsame Besatzungsfigur ohne bewegliche Teile; R/L = Handpunkte (R bei +x), hold(k) wird in Figurenmaßen dazugesetzt"""
    sl = sl or (coat, cm)
    with k.at(p, ry, s), k.at((0, -.13 if sit else 0, 0)):
        for q in (1, -1):
            if sit: k.rod(leg_, (q * .05, .175, 0), (q * .075, .165, .15), .044, 4, .9); k.rod(shoe, (q * .075, .18, .15), (q * .075, .06, .16), .036, 4)
            else: k.box(shoe, (q * .055, 0, .012), (.07, .135, .1), b=0)
        rev(k, [(.132, .12), (.102, .23)], *((coat, 7, None, cm) if skirt is None else (skirt, 7, None, 't'))); rev(k, [(.106, .222), (.106, .25)], LEA2, 7); rev(k, [(.1, .24), (.092, .4), (.05, .435)], coat, 7, m=cm)
        rev(k, [(.045, .425), (.08, .475), (.084, .55), (.05, .605)] + ([] if hat else [(0, .615)]), skin, 7, ph=.22); [k.add([(q * .031 - .011, .515, .085), (q * .031 + .011, .515, .085), (q * .031 + .011, .54, .085), (q * .031 - .011, .54, .085)], [(0, 1, 2, 3)], 0x22160f, jit=0) for q in (1, -1)]
        if hat in (None, 'band', 'tri', 'cap'): k.ball(hair, (0, .55, -.018), (.092, .072, .086), 0, 0, (0, 0, 0))
        if beard: k.ball(beard, (0, .467, .05), (.06, .055, .042), 0, 0, (0, 0, 0))
        if hat == 'scarf': rev(k, [(.092, .545), (.094, .575), (.062, .615), (0, .63)], hc, 7, m=hm, ph=.22); k.cone(hc, (0, .56, -.08), .035, .1, 4, (-2.4, 0, 0), m=hm)
        elif hat == 'band': k.cyl(hc, (0, .54, -.004), .094, .028, 8, m=hm)
        elif hat == 'cap': rev(k, [(.094, .55), (.122, .575), (.105, .61), (0, .622)], hc, 8, m=hm)
        elif hat == 'straw': rev(k, [(.165, .55), (.15, .566), (.085, .572), (.065, .63), (0, .636)], STRAW, 8); k.cyl(hc, (0, .567, 0), .09, .02, 7, m=hm)
        elif hat == 'kettle': rev(k, [(.155, .545), (.1, .575), (.085, .62), (0, .645)], IRN, 8); rev(k, [(.1, .546), (.155, .544)], IRN, 8)
        elif hat == 'tri': tricorn(k)
        [limb(k, (q * SX, SHO, 0), H, *sl, skin) for q, H in ((1, R), (-1, L)) if H]
        if hold: hold(k)
def cask(k, p, s=1., c=WOOD, lid=DARK, band=IRON, n=8):
    """Sparsames Fass"""
    with k.at(p, 0, s): rev(k, [(.115, 0), (.142, .12), (.142, .22), (.118, .34), (.1, .34), (.1, .325), (0, .325)], c, n); [rev(k, [(a, y), (b, y + .035)], band, n) for y, a, b in ((.05, .136, .142), (.262, .142, .134))]
def tricorn(k, y=.553, c=OBSI, trim=GOLD, r=.155):
    """Dreispitz: Krempe mit drei hochgeschlagenen Seiten, Spitze vorn"""
    A = [(0, y, r * 1.15), (r, y, -r * .55), (-r, y, -r * .55)]; k.cyl(c, (0, y - .004, 0), .1, .07, 8, .8)
    for i in range(3):
        a, b = A[i], A[(i + 1) % 3]; M = Vector(((a[0] + b[0]) / 2 * .62, 0, (a[2] + b[2]) / 2 * .62)); q = [a, (M.x, y + .01, M.z), b, (b[0] * .93, y + .035, b[2] * .93), (M.x * 1.35, y + .098, M.z * 1.35), (a[0] * .93, y + .035, a[2] * .93)]; two(k, q, [(0, 1, 4, 5), (1, 2, 3, 4)], c); ropeline(k, [q[5], q[4], q[3]], .009, trim)
    k.add([(0, y + .003, r * 1.13), (r, y + .003, -r * .55), (-r, y + .003, -r * .55)], [(0, 1, 2), (2, 1, 0)], c)
# ---------- Rumpf ----------
class Hull:
    """Rumpfform entlang z: w halbe Breite, top Bordkante, keel Kiel als Funktionen von u = −1 (Heck) … 1 (Bug)"""
    def __init__(s, L, w, top, keel, full=.6, rake=(.3, .1)): s.L, s.w, s.top, s.keel, s.full, s.rake = L / 2, w, top, keel, full, rake
    def rk(s, u): return s.rake[0] * max(0, u) ** 4 - s.rake[1] * max(0, -u) ** 4
    def z(s, u, y): return u * s.L + s.rk(u) * y
    def p(s, u, t, o=0, q=1):
        a, b = s.top(u), s.keel(u); y = a + (b - a) * t; return (q * (s.w(u) * max(0., math.cos(t * PI / 2)) ** s.full + o), y, s.z(u, y))
    def x(s, u, y): a, b = s.top(u), s.keel(u); t = min(1, max(0, (a - y) / (a - b))); return s.w(u) * max(0., math.cos(t * PI / 2)) ** s.full
    def q(s, u, y, o=0, q=1): return (q * max(0, s.x(u, y) + o), y, s.z(u, y))
def shell(k, h, col, n=12, m=4, deck=None, th=.045, lap=.016, inner=WOOD2, rail=DARK, rh=.03, strips=4, dc=(CUT, WOOD2), ends=(None, None), us=None, bare=lambda u: False):
    """Hohler Rumpf: Klinkerplanken außen (col(j, i) → Farbe, Material), Innenwand, Bordleiste und Deckplanken. ends = Farbe von Heck-/Bugspiegel"""
    U_ = us or [-1 + 2 * i / n for i in range(n + 1)]; n = len(U_) - 1; D = deck if callable(deck) else (lambda u: deck)
    for i in range(n):
        u, v = U_[i], U_[i + 1]
        for s in (1, -1):
            for j in range(m): c, mt = col(j, i); fq(k, [h.p(u, j / m, 0, s), h.p(v, j / m, 0, s), h.p(v, (j + 1) / m, lap if j < m - 1 else 0, s), h.p(u, (j + 1) / m, lap if j < m - 1 else 0, s)], (s, -.25, 0), c, mt)
            a, b = h.top(u), h.top(v); I = lambda w, y: (s * max(0, h.x(w, y) - th), y, h.z(w, y)); fq(k, [I(u, a), I(v, b), I(v, D(v) - .01), I(u, D(u) - .01)], (-s, .1, 0), mix(inner, DARK, .25 * (i % 2)))
            if bare((u + v) / 2): continue                              # hier sitzt ein Aufbau auf der Bordkante
            O = lambda w, y, d, e: (s * max(0, h.w(w) + e), y + d, h.z(w, y)); g = [(O(u, a, rh, -th - .012), O(v, b, rh, -th - .012)), (O(u, a, rh, .022), O(v, b, rh, .022)), (O(u, a, -rh, .022), O(v, b, -rh, .022))]
            fq(k, [*g[0], *g[1][::-1]], (0, 1, 0), rail); fq(k, [*g[1], *g[2][::-1]], (s, 0, 0), tint(rail, 1.15)); e = (O(u, a, -rh, -th - .012), O(v, b, -rh, -th - .012)); fq(k, [*g[0], *e[::-1]], (-s, 0, 0), rail)
        X, Y = max(.002, h.x(u, D(u)) - th * .6), max(.002, h.x(v, D(v)) - th * .6)
        for j in range(strips): f, e = -1 + 2 * j / strips, -1 + 2 * (j + 1) / strips; fq(k, [(X * f, D(u), h.z(u, D(u))), (X * e, D(u), h.z(u, D(u))), (Y * e, D(v), h.z(v, D(v))), (Y * f, D(v), h.z(v, D(v)))], (0, 1, 0), mix(*dc, (j * .37 + ((i + j * 2) // 5) * .29) % 1), jit=.02)
    for u, c in zip((-1, 1), ends):
        if c is None: continue
        R = [h.p(u, j / m, lap if 0 < j < m else 0) for j in range(m + 1)]; P = R + [(-x, y, z) for x, y, z in R[::-1][1:]]; I = [h.q(u, y, -th * .5) for y in (h.top(u), (h.top(u) + D(u)) / 2, D(u) - .02)]
        fq(k, P, (0, 0, u), c); fq(k, [(x, y, z - u * .015) for x, y, z in I + [(-a, b, c_) for a, b, c_ in I[::-1]]], (0, 0, -u), inner); a = h.top(u); fq(k, [(h.w(u), a + rh, h.z(u, a) + u * .02), (-h.w(u), a + rh, h.z(u, a) + u * .02), (-h.w(u), a + rh, h.z(u, a) - u * .05), (h.w(u), a + rh, h.z(u, a) - u * .05)], (0, 1, 0), rail)
def dais(k, h, us, y, y0, c=(CUT, WOOD2), wall=WOOD, n=3, th=.05):
    """Erhöhtes Deckstück, das der Rumpfform folgt, mit Stufe zur Schiffsmitte hin"""
    W = [max(.01, h.x(u, y) - th) for u in us]
    for i in range(len(us) - 1):
        for j in range(n): a, b = -1 + 2 * j / n, -1 + 2 * (j + 1) / n; fq(k, [(W[i] * a, y, h.z(us[i], y)), (W[i] * b, y, h.z(us[i], y)), (W[i + 1] * b, y, h.z(us[i + 1], y)), (W[i + 1] * a, y, h.z(us[i + 1], y))], (0, 1, 0), mix(*c, (j * .39 + .1) % 1), jit=.02)
    i = 0 if abs(us[0]) < abs(us[-1]) else -1; z = h.z(us[i], y); d = -1 if us[i] > 0 else 1; fq(k, [(-W[i], y0, z), (W[i], y0, z), (W[i], y, z), (-W[i], y, z)], (0, 0, d), wall); k.box(tint(wall, 1.2), (0, y - .035, z + d * .005), (2 * W[i], .04, .03), b=0)
def stem(k, h, u, c=DARK, r=.035, up=.12, n=5, curl=0.):
    """Steven: Balken am Bug (u 1) oder Heck (u −1), up = Überstand"""
    a, b = h.top(u), h.keel(u); P = [(0, y, h.z(u, y) + u * .012) for y in (b, (a + b) / 2, a, a + up)]; P[3] = (0, P[3][1], P[3][2] + u * curl); k.tube(c, P, [r, r, r, r * .8], n)
def sheet_(k, w1, w2, y1, y2, z, B, nx=4, ny=4, c=T, m='t', arch=.1, edge=None, ph=.0):
    """Geblähtes Rahsegel (Bauch nach +z), von beiden Seiten sichtbar; edge = Farbe des Saums unten"""
    f = lambda i, j: ((w1 + (w2 - w1) * j / ny) * (i / nx - .5), y1 + (y2 - y1) * j / ny + (arch * (1 - (2 * i / nx - 1) ** 2) * j / ny), z + B * math.sin(PI * .82 * j / ny) * (1 - .72 * abs(2 * i / nx - 1) ** 2))
    for i in range(nx):
        for j in range(ny): e = edge is not None and j == ny - 1; two(k, [f(i, j), f(i, j + 1), f(i + 1, j + 1), f(i + 1, j)], [(0, 1, 2, 3)], edge if e else tint(c, [1, .93][(i + j) % 2]), 'v' if e else m)
    return f
def crest(k, f, i, j, a, b, c=GOLD):
    """Aufgenähte Raute auf beiden Seiten eines Segels (f aus sheet_, Mitte bei Feld i/j, halbe Größe a/b Felder)"""
    def g(x, y):                                                        # auf den flachen Feldern des Tuchs, nicht auf der runden Form
        i0, j0 = math.floor(x), math.floor(y); u, v = x - i0, y - j0; P = [f(i0, j0), f(i0 + 1, j0), f(i0, j0 + 1), f(i0 + 1, j0 + 1)]; return [P[0][n] * (1 - u) * (1 - v) + P[1][n] * u * (1 - v) + P[2][n] * (1 - u) * v + P[3][n] * u * v for n in range(3)]
    for d in (1, -1): k.add([tuple(g(x, y)[n] + (0, 0, d * .024)[n] for n in range(3)) for x, y in ((i, j - b), (i - a, j), (i, j + b), (i + a, j), (i, j))], [(4, q, (q + 1) % 4)[::d] for q in range(4)], c, jit=.02)
def yard_(k, w, y, z=.045, c=WOOD2, r=.024): k.rod(c, (-w / 2 - .07, y, z), (w / 2 + .07, y, z), r, 5); None
def pennon(k, p, w=.5, h=.2, kind='pennant', ry=-PI / 2 + .35): flag(k, (p[0], p[1], p[2]), w, h, kind, ry)
def oars(k, s, p, Z, a=(-.18, .08), b=(.6, -.36), r=.016, c=PINE, bl=.17, bw=.05, tip=T):
    """Alle Riemen einer Seite als ein Teil; s = Seite, a/b = Griff- und Blattende (x nach außen, y) vom Drehpunkt aus"""
    with k.part('oarL' if s > 0 else 'oarR', (s * p[0], p[1], p[2])):
        for z in Z:
            A, Bb = Vector((s * a[0], a[1], z)), Vector((s * b[0], b[1], z)); d = (Bb - A).normalized(); k.rod(c, A, Bb, r, 3 if len(Z) > 4 else 4); e = Vector((-d.y, d.x, 0)) * .2 + Vector((0, 0, .98)); q0, q1 = Bb - d * .02, Bb + d * bl; two(k, [q0 - e * bw * .5, q0 + e * bw * .5, q1 + e * bw, q1 - e * bw], [(0, 1, 2, 3)], tint(c, 1.18)); tip and two(k, [q1 - e * bw, q1 + e * bw, q1 + d * .045 + e * bw, q1 + d * .045 - e * bw], [(0, 1, 2, 3)], tip, 't')
# ---------- Schiffe ----------
# Steuerleute, Matrosen und Schützen stehen nicht im Modell: js/pose.js (CREW) zeichnet dort die Figuren des Volkes
def ship_boat(k):                                                       # Fischerboot mit Netz und Fang
    h = Hull(1.96, lambda u: .39 * (1 - .95 * max(0, u) ** 2.6) * (1 - .36 * max(0, -u) ** 2), lambda u: .27 + .2 * max(0, u) ** 2.4 + .08 * max(0, -u) ** 2, lambda u: -.31 + .24 * max(0, u) ** 3 + .1 * max(0, -u) ** 2, .55, (.42, .25))
    shell(k, h, lambda j, i: (T, 't') if j == 0 else (mix(0x9a6a3c, 0x7c5230, (j * .4 + i * .13) % 1), 'v'), 11, 4, .085, ends=(0x8a5a34, None)); stem(k, h, 1, up=.1)
    [k.box(CUT, (0, .165, z), (2 * h.x(z / .98, .18) - .05, .03, .13), b=0) for z in (-.62, .02, .5)]; k.rod(DARK, (0, -.2, -1.04), (0, .42, -1.1), .022, 4); k.box(DARK, (0, -.28, -1.1), (.03, .4, .13), b=0); k.rod(PINE, (0, .42, -1.1), (.05, .46, -.78), .014, 4)
    with k.part('mast', (0, .1, .5)):
        k.rod(WOOD, (0, 0, 0), (0, 1.34, 0), .032, 6, .6); sheet_(k, .5, .92, 1.16, .42, .03, .17, 4, 3, edge=CREAM, arch=.06); k.rod(WOOD2, (-.32, 1.17, .035), (.32, 1.17, .035), .017, 5); pennon(k, (0, 1.28, 0), .34, .12); [ropeline(k, [(0, 1.16, 0), (q * .28, .2, -.22)], .007) for q in (1, -1)]
    oars(k, 1, (.41, .31, .12), (0,), (-.3, .1), (.5, -.25), .017, bw=.065); oars(k, -1, (.41, .31, .12), (0,), (-.3, .1), (.5, -.25), .017, bw=.065)
    mate(k, (0, .165, .03), 0, (.09, .34, .12), (-.09, .34, .12), True, hat='straw')
    N = [[h.q(u, .29 - j * .12, .03 + .02 * j)[:3] for u in (-.82, -.67, -.52, -.37)] for j in range(4)]; N[0] = [(x - .02, .31, z) for x, y, z in N[0]]; [k.rod(ROPE, N[j][i], N[j][i + 1], .008, 3) for j in range(1, 4) for i in range(3)]; [k.rod(ROPE, N[j][i], N[j + 1][i + (1 if j % 2 == 0 and i < 3 else 0) - (1 if j % 2 and i > 0 else 0)], .008, 3) for j in range(3) for i in range(4)]; [k.ball(RED, p, .03, 0) for p in N[1][::2]]
    k.blob(ROPE, (.14, .12, -.45), (.13, .06, .16), 1, .16); k.blob(tint(ROPE, .85), (.12, .16, -.5), (.08, .05, .09), 0, .16); [k.ball(RED, (.14 + x, .17, -.42 + z), .026, 0) for x, z in ((-.07, .05), (.05, -.08))]
    k.cyl(STRAW2, (0, .085, .74), .075, .16, 8, 1.35); k.cyl(DARK, (0, .24, .74), .105, .02, 8); [fishy(k, (x, .255, .74 + z), a, .95, c) for x, z, a, c in ((-.03, .0, .5, 0xa9c0cb), (.04, .03, 1.6, 0x8fa9b5), (0, -.04, 2.6, 0xc3d2d8))]
def ship_canoe(k):                                                      # Einbaum des Flussvolks
    h = Hull(2.3, lambda u: .245 * (1 - .93 * abs(u) ** 3.2), lambda u: .2 + .26 * abs(u) ** 4 + .06 * max(0, u) ** 3, lambda u: -.2 + .3 * abs(u) ** 4, .5, (.3, .25)); B_ = 0x6e4526
    def col(j, i): return ((T, 't') if i % 2 == 0 else (CREAM, 'v')) if j == 0 and (i > 10 or i < 3) else (mix(B_, 0x85583a, (j * .5 + i * .37) % 1), 'v')
    shell(k, h, col, 14, 3, .06, .035, 0, 0x8a5c38, 0x5a3820, .018, 2, (0x8f6240, 0x7a5030)); stem(k, h, 1, 0x5a3820, .03, .07, 5, .03); stem(k, h, -1, 0x5a3820, .028, .05)
    for s in (1, -1):                                                   # gemalter Bug: Rauten, Stufen und Wellenband (eigenes Muster)
        g = lambda u, y: h.q(u, y, .012, s)
        for i, u in enumerate((.5, .64, .78)): y0 = .07 + .05 * i; fq(k, [g(u, y0 + .06), g(u + .055, y0), g(u, y0 - .06), g(u - .055, y0)], (s, 0, 0), [RED, TEAL, GOLD][i], jit=0); fq(k, [(x + s * .006, y, z) for x, y, z in (g(u, y0 + .025), g(u + .022, y0), g(u, y0 - .025), g(u - .022, y0))], (s, 0, 0), CREAM, jit=0)
        for i in range(5): u = -.3 + i * .13; fq(k, [g(u - .05, .05), g(u, .12), g(u + .05, .05)], (s, 0, 0), CREAM if i % 2 else RED, jit=0)
    [k.box(0x9a6a44, (0, .13, z), (2 * h.x(z / 1.15, .15) - .04, .022, .08), b=0) for z in (.52, 0, -.5)]
    c = dict(sit=True, skin=0xa56a42, hair=0x1c1512, coat=0xa56a42, cm='v', skirt=T, leg_=0xa56a42, shoe=0xa56a42, hat='band', s=1.0)
    for z, s in ((.52, 1), (0, -1), (-.5, 1)): mate(k, (0, .14, z), 0, *(((.13, .47, .15), (.0, .6, .16)) if s > 0 else ((0, .6, .16), (-.13, .47, .15))), **c, hold=lambda q: (two(q, [(.04, .42, .06), (.1, .42, .02), (-.04, .24, .108), (-.1, .24, .07)], [(0, 1, 2, 3)], T, 't'), two(q, [(.04, .42, -.06), (.1, .42, -.02), (-.04, .24, -.108), (-.1, .24, -.07)], [(0, 1, 2, 3)], T, 't'), [q.box(f, (x, .55, .02 - abs(x)), (.018, .1, .012), (0, 0, -x * 3), b=0) for x, f in ((-.07, RED), (-.035, GOLD), (0, 0x5f9440), (.035, GOLD), (.07, RED))]))
    for s, Z in ((1, (.67, -.35)), (-1, (.15,))):
        with k.part('oarL' if s > 0 else 'oarR', (s * .25, .24, 0)):
            for z in Z: A, Bb = Vector((-s * .24, .4, z)), Vector((s * .15, -.32, z)); k.rod(PINE, A, Bb, .014, 4); d = (Bb - A).normalized(); e = Vector((-d.y, d.x, 0)) * .62 + Vector((0, 0, .78)); two(k, [Bb - d * .06, Bb + d * .03 + e * .055, Bb + d * .15 + e * .045, Bb + d * .2, Bb + d * .15 - e * .045, Bb + d * .03 - e * .055], [(0, 1, 2, 3, 4, 5)], mix(PINE, RED, .35)); k.beam(PINE, A - Vector((0, 0, .04)), A + Vector((0, 0, .04)), .022, .022, 0)
    lathe(k, [(.03, 0), (.085, .06), (.095, .2), (.06, .3), (.04, .3), (.03, .24)], STRAW, 9, (0, .15, -.97), 0, 0, STRAW2); [k.cyl(DARK, (0, .15, -.97 + z), .1, .016, 9, 1, (PI / 2, 0, 0)) for z in (.08, .19)]; fishy(k, (.03, .1, -.28), 1.9, 1.1); fishy(k, (-.05, .1, -.24), 1.3, 1., 0xc3a37a)
    k.rod(WOOD2, (0, .2, -1.1), (0, .95, -1.16), .014, 4); pennon(k, (0, .86, -1.155), .42, .18, 'swallow')
def ship_cog(k):                                                        # Lastkahn mit Bugklappe
    h = Hull(3.96, lambda u: .78 * (1 - .4 * max(0, u) ** 3) * (1 - .3 * max(0, -u) ** 3), lambda u: .62 + .1 * max(0, u) ** 3 + .2 * max(0, -u) ** 2.5, lambda u: -.36 + .22 * abs(u) ** 4, .42, (.3, .18))
    shell(k, h, lambda j, i: ((T, 't') if i % 2 == 0 else (CREAM, 'v')) if j == 0 else (mix(0x94633a, 0x75492a, (j * .45 + i * .07) % 1), 'v'), 12, 4, .32, .06, .024, strips=6, ends=(0x7c5230, 0x7c5230)); stem(k, h, -1, up=.16, r=.045)
    W1 = h.w(1); z1 = h.z(1, .32) + .03; A = lambda x, f, o=0: (x, .26 + .62 * f + o * .34, z1 + .3 * f + o)   # Klappe: geschlossen, leicht nach vorn geneigt
    for i in range(5): x0, x1 = -W1 + 2 * W1 * i / 5 + .006, -W1 + 2 * W1 * (i + 1) / 5 - .006; q = [A(x0, 0), A(x1, 0), A(x1, 1), A(x0, 1)]; r = [(x, y - .015, z + .045) for x, y, z in q]; c = mix(CUT, WOOD2, (i * .61) % 1); fq(k, q, (0, 0, -1), c); fq(k, r, (0, 0, 1), c); fq(k, [q[3], q[2], r[2], r[3]], (0, 1, 0), tint(c, 1.15))
    [fq(k, [A(q * W1, 0), A(q * W1, 1), tuple(a + b for a, b in zip(A(q * W1, 1), (0, -.015, .045))), tuple(a + b for a, b in zip(A(q * W1, 0), (0, -.015, .045)))], (q, 0, 0), WOOD) for q in (1, -1)]; [k.beam(IRON, A(-W1 + .03, f, .05), A(W1 - .03, f, .05), .05, .03, 0) for f in (.2, .74)]; [k.cyl(IRON, A(q * .25, 0, .03), .035, .1, 6, 1, (0, 0, PI / 2)) for q in (1, -1)]; [ropeline(k, [(q * (W1 - .04), A(0, .9)[1], A(0, .9)[2]), (q * .6, h.top(.62) + .05, h.z(.62, .6))], .014, IRON) for q in (1, -1)]
    dais(k, h, (-1, -.86, -.7), .57, .32, n=5); k.box(WOOD, (0, .32, -1.32), (.4, .11, .16), b=0); [k.rod(WOOD, (q * .5, .57, -1.42), (q * .5, .92, -1.42), .025, 5) for q in (1, -1)]; k.rod(WOOD2, (-.52, .92, -1.42), (-.2, .92, -1.42), .022, 5); k.rod(WOOD2, (.52, .92, -1.42), (.2, .92, -1.42), .022, 5); [k.rod(WOOD2, (q * .5, .92, -1.42), (q * .5, .96, -2.02), .022, 5) for q in (1, -1)]
    k.box(DARK, (0, -.34, -2.12), (.05, .85, .2), b=0); k.tube(PINE, [(0, .62, -2.16), (0, .9, -2.02), (.04, .87, -1.74)], .024, 5)
    with k.part('mast', (0, .32, .12)):
        k.rod(WOOD, (0, 0, 0), (0, 2.55, 0), .062, 7, .6); k.cyl(DARK, (0, 0, 0), .1, .05, 7); sheet_(k, 1.62, 1.82, 2.16, .74, .06, .42, 6, 5, edge=CREAM, arch=.12); yard_(k, 1.66, 2.18, .06, r=.034); k.cyl(WOOD2, (0, 2.26, 0), .075, .13, 7, 1.5); pennon(k, (0, 2.5, 0), .62, .2)
        [ropeline(k, [(0, 2.2, 0), (q * .72, .34, z)], .012) for q in (1, -1) for z in (-.2, -.5)]; [ropeline(k, [(q * .9, .76, .1), (q * .7, .36, -.62)], .01) for q in (1, -1)]; ropeline(k, [(0, 2.3, 0), (0, .45, -1.5)], .012)
    for s in (1, -1): oars(k, s, (.8, .66, -.25), (-.55, 0, .55, 1.1), (-.22, .1), (.66, -.6), .022, bl=.22, bw=.085)
    cask(k, (.5, .32, -1.05), .85); cask(k, (.27, .32, -1.12), .75); crate(k, (-.36, .32, -1.1), .26, .2); [k.ball(0xe6a52e, (-.36 + x, .535, -1.1 + z), .06, 0) for x, z in ((-.05, .03), (.05, -.04))]; k.blob(0xd2b98a, (-.58, .41, -.98), (.09, .11, .1), 0)
def ship_troop(k):                                                      # Truppenschiff: breit, hochbordig, zwei Masten, weites Deck für 40 Mann, Bugklappe
    h = Hull(5.54, lambda u: 1.02 * (1 - .36 * max(0, u) ** 3) * (1 - .26 * max(0, -u) ** 3), lambda u: .94 + .12 * max(0, u) ** 3 + .26 * max(0, -u) ** 2.5, lambda u: -.42 + .24 * abs(u) ** 4, .4, (.3, .16)); DK = .64
    def col(j, i): return ((T, 't') if i % 2 == 0 else (CREAM, 'v')) if j == 0 else (0x4f301c, 'v') if j == 2 else (mix(0x94633a, 0x75492a, (j * .45 + i * .07) % 1), 'v')
    shell(k, h, col, 12, 5, DK, .06, .024, strips=7, ends=(0x7c5230, 0x7c5230)); stem(k, h, -1, up=.18, r=.055)
    for s in (1, -1): k.tube(0x4f301c, [h.q(u, .5, .03, s) for u in (-.92, -.5, 0, .5, .92)], .035, 4)          # Scheuerleiste längs der Bordwand
    W1 = h.w(1); z1 = h.z(1, DK) + .03; A = lambda x, f, o=0: (x, .56 + .66 * f + o * .34, z1 + .3 * f + o)   # Bugklappe wie beim Lastkahn, nur breiter
    for i in range(6): x0, x1 = -W1 + 2 * W1 * i / 6 + .006, -W1 + 2 * W1 * (i + 1) / 6 - .006; q = [A(x0, 0), A(x1, 0), A(x1, 1), A(x0, 1)]; r = [(x, y - .015, z + .05) for x, y, z in q]; c = mix(CUT, WOOD2, (i * .61) % 1); fq(k, q, (0, 0, -1), c); fq(k, r, (0, 0, 1), c); fq(k, [q[3], q[2], r[2], r[3]], (0, 1, 0), tint(c, 1.15))
    [fq(k, [A(q * W1, 0), A(q * W1, 1), tuple(a + b for a, b in zip(A(q * W1, 1), (0, -.015, .05))), tuple(a + b for a, b in zip(A(q * W1, 0), (0, -.015, .05)))], (q, 0, 0), WOOD) for q in (1, -1)]; [k.beam(IRON, A(-W1 + .03, f, .055), A(W1 - .03, f, .055), .05, .03, 0) for f in (.2, .74)]; [ropeline(k, [(q * (W1 - .04), A(0, .9)[1], A(0, .9)[2]), (q * .8, h.top(.6) + .05, h.z(.6, .9))], .016, IRON) for q in (1, -1)]
    dais(k, h, (-1, -.88, -.74), .94, DK, n=5); zs = h.z(-.74, .94); [k.rod(WOOD, (q * .66, .94, zs - .1), (q * .66, 1.3, zs - .1), .028, 5) for q in (1, -1)]; [k.rod(WOOD2, (q * .68, 1.3, zs - .1), (q * .25, 1.3, zs - .1), .024, 5) for q in (1, -1)]; [k.rod(WOOD2, (q * .66, 1.3, zs - .1), (q * .6, 1.34, -2.62), .024, 5) for q in (1, -1)]
    k.box(DARK, (0, -.36, h.z(-1, .3) - .06), (.06, 1.0, .26), b=0); k.tube(PINE, [(0, 1.0, -2.98), (0, 1.22, -2.8), (.05, 1.18, -2.45)], .028, 5); [k.box(GLOW, (q * .34, .8, zs + .006), (.14, .13, .02), b=0, m='g') for q in (1, -1)]
    for z in (-1.15, 1.35): k.box(WOOD2, (0, DK + .05, z), (2 * h.x(z / h.L, DK) - .14, .07, .1), b=0)   # zwei Querbalken, zwischen ihnen stehen die Truppen
    with k.part('mast', (0, DK, 1.62)):                                 # Drehpunkt am Fockmast: umgelegt verschwindet der Großmast im Rumpf
        for z, H, w1, w2, B in ((0, 2.45, 1.5, 1.72, .34), (-1.94, 3.05, 2.0, 2.3, .46)):
            a = H * .86; k.rod(WOOD, (0, 0, z), (0, H, z), .055 if z else .07, 7, .55); k.cyl(DARK, (0, 0, z), .11, .05, 7); f = sheet_(k, w1, w2, a, .72 if z else .82, z + .06, B, 5, 4, edge=CREAM, arch=.13); yard_(k, w1 + .04, a + .02, z + .06, r=.03 if z else .036); pennon(k, (0, H - .05, z), .56 if z else .7, .2)
            [ropeline(k, [(0, a + .05, z), (q * .9, .3, z - .35)], .012) for q in (1, -1)]
            if z: crest(k, f, 2.5, 2., .8, .76); k.cyl(WOOD2, (0, a + .12, z), .09, .13, 7, 1.5)
        ropeline(k, [(0, 2.9, -1.94), (0, 2.3, 0)], .012); ropeline(k, [(0, 2.35, 0), (0, .45, 1.05)], .012)
    for s in (1, -1): oars(k, s, (1.0, .9, -.3), (-1.35, -.7, -.05, .6), (-.24, .1), (.8, -.86), .024, bl=.24, bw=.09)
    cask(k, (.72, DK, -1.72), .85); cask(k, (.5, DK, -1.8), .75); crate(k, (-.62, DK, -1.74), .28, .15); cask(k, (-.74, DK, 1.62), .8); crate(k, (.7, DK, 1.6), .26, -.2)
def ship_war(k):                                                        # Jagdgaleere mit Rammsporn und Schildreihe
    h = Hull(4.0, lambda u: .5 * (1 - .95 * abs(u) ** 3.4), lambda u: .44 + .2 * max(0, u) ** 4 + .3 * max(0, -u) ** 4, lambda u: -.33 + .22 * abs(u) ** 4, .5, (.12, .3))
    shell(k, h, lambda j, i: (0x5f3822, 'v') if j == 0 else (mix(0x8a5530, 0x6e4224, (j * .45 + i * .07) % 1), 'v'), 12, 4, .25, .045, .02, strips=3, rail=GOLD, rh=.022); stem(k, h, 1, up=.22, curl=-.12, r=.045); stem(k, h, -1, up=.02, r=.04)
    with k.at((0, .03, 2.0)): V = [(-.1, .1, 0), (.1, .1, 0), (.1, -.1, 0), (-.1, -.1, 0), (-.035, .055, .42), (.035, .055, .42), (.035, -.02, .42), (-.035, -.02, .42)]; k.add(V, [(4, 7, 6, 5), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], BRONZE); [k.box(tint(BRONZE, 1.15), (0, y, .27), (.15, .022, .22), b=0) for y in (.045, -.02)]; k.box(0x7c5230, (0, -.09, -.22), (.16, .18, .3), b=0)
    for q in (1, -1): k.ball(0xf4ead2, (q * .075, .42, 1.86), (.02, .05, .06), 0, 0, (0, 0, 0)); k.ball(OBSI, (q * .09, .42, 1.875), (.012, .026, .03), 0, 0, (0, 0, 0))
    for a, c in ((-.5, T), (-.15, T), (.2, T), (.55, T)): k.tube(GOLD, [(0, .7, -2.1), (0, 1.0, -2.28 - .1 * math.sin(a)), (math.sin(a) * .12, 1.22 + .1 * math.cos(a), -2.12 + a * .28)], [.045, .032, .014], 4)
    two(k, [(0, .92, -2.2), (0, 1.22, -2.24), (0, 1.34, -2.06), (0, 1.22, -1.9), (0, 1.02, -2.02)], [(0, 1, 2, 3, 4)], T, 't')
    Z = [-1.15 + i * .46 for i in range(6)]
    for s in (1, -1):
        for z in Z:
            x = h.x(z / 2, .42) + .035
            with k.at((s * x, .44, z), s * PI / 2 - .06 * z * s * 1.2, 1, -.12): O = [(math.sin(a), math.cos(a)) for a in [(i + .5) / 8 * TAU for i in range(8)]]; k.add([(a * .165, b * .165, -.012) for a, b in O] + [(a * .16, b * .16, .01) for a, b in O], [(i, (i + 1) % 8, 8 + (i + 1) % 8, 8 + i)[::-1] for i in range(8)] + [tuple(range(15, 7, -1))], GOLD); k.add([(a * .165, b * .165, -.012) for a, b in O], [tuple(range(8))], WOOD2); k.add([(a * .134, b * .134, .013) for a, b in O] + [(0, 0, .035)], [(8, (i + 1) % 8, i) for i in range(8)], T, 't'); k.add([(.04, 0, .026), (0, .04, .026), (-.04, 0, .026), (0, -.04, .026), (0, 0, .06)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], GOLD)
        oars(k, s, (.5, .22, 0), [-1.03 + i * .36 for i in range(7)], (-.1, .03), (.6, -.17), .016, bl=.17, bw=.055, tip=None)
    dais(k, h, (.58, .74, .95), .41, .25); dais(k, h, (-.98, -.82, -.6), .42, .25); k.box(WOOD, (0, .25, 0), (.2, .06, 2.2), b=0); [k.box(PINE, (q * .24, .3, z), (.26, .03, .1), b=0) for q in (1, -1) for z in (-.6, .6)]
    with k.part('mast', (0, .31, .05)):
        k.rod(WOOD, (0, 0, 0), (0, 2.2, 0), .048, 7, .6); f = sheet_(k, 1.36, 1.26, 1.9, .66, .05, .36, 5, 4, arch=.14); yard_(k, 1.4, 1.92, .05, r=.026); pennon(k, (0, 2.14, 0), .6, .17); [ropeline(k, [(0, 1.95, 0), (q * .46, .1, -.3)], .009) for q in (1, -1)]; ropeline(k, [(0, 2.0, 0), (0, .12, -1.4)], .009); [ropeline(k, [(q * .62, .68, .08), (q * .42, .1, -.75)], .008) for q in (1, -1)]
        crest(k, f, 2.5, 2., .78, .76)
    k.tube(PINE, [(.22, .74, -1.4), (.42, .5, -1.7), (.5, -.25, -1.95)], [.018, .02, .02], 4); k.box(PINE, (.5, -.36, -1.98), (.03, .32, .13), b=0)
def ship_gun(k):                                                        # Kanonenschiff
    h = Hull(4.3, lambda u: .78 * (1 - .95 * max(0, u) ** 3) * (1 - .34 * max(0, -u) ** 2.5), lambda u: .74 + .12 * u * u, lambda u: -.36 + .24 * max(0, u) ** 3 + .12 * max(0, -u) ** 3, .42, (.35, .12)); DK = .5
    shell(k, h, lambda j, i: (T, 't') if j == 0 else (mix(0x7c4c2a, 0x5f3920, (j * .45 + i * .06) % 1), 'v'), us=[-1, -.87, -.74, -.61, -.48, -.31, -.13, .05, .22, .39, .56, .7, .84, 1], m=4, deck=DK, th=.06, lap=.022, strips=5, rail=GOLD, rh=.03, ends=(0x7c4c2a, None), bare=lambda u: u > .56 or u < -.48); stem(k, h, 1, up=.0, r=.05)
    def castle(U_, dy, dk, win=0):                                      # Aufbau: erhöhte Bordwand, Deck, Schott, Geländer
        for i in range(len(U_) - 1):
            u, v = U_[i], U_[i + 1]
            for s in (1, -1):
                P = lambda w, d, e=0: (s * max(0, h.w(w) + e + .02), h.top(w) + d, h.z(w, h.top(w) + d)); t = i % 2 == 0; fq(k, [P(u, -.0), P(v, -.0), P(v, dy), P(u, dy)], (s, 0, 0), T if t else tint(T, .9), 't'); fq(k, [P(u, .02, -.06), P(v, .02, -.06), P(v, dy, -.06), P(u, dy, -.06)], (-s, 0, 0), WOOD2); fq(k, [P(u, dy, .025), P(v, dy, .025), P(v, dy, -.085), P(u, dy, -.085)], (0, 1, 0), GOLD); fq(k, [P(u, dy, .025), P(v, dy, .025), P(v, dy - .05, .025), P(u, dy - .05, .025)], (s, 0, 0), GOLD)
            for j in range(4): a, b = -1 + j / 2, -.5 + j / 2; w = lambda x: max(0, h.w(x) - .03); fq(k, [(a * w(u), dk, h.z(u, dk)), (b * w(u), dk, h.z(u, dk)), (b * w(v), dk, h.z(v, dk)), (a * w(v), dk, h.z(v, dk))], (0, 1, 0), mix(CUT, WOOD2, (j * .37 + .2) % 1), jit=.02)
    castle((.56, .78, .985), .3, .88); castle((-1, -.74, -.48), .5, 1.04)
    za, zb = h.z(.56, .7), h.z(-.48, .8); wa, wb = h.w(.56) - .02, h.w(-.48) - .02; k.box(0x8a5530, (0, DK, za + .02), (2 * wa, .38, .05), b=0); k.box(0x8a5530, (0, DK, zb - .02), (2 * wb, .54, .05), b=0); k.box(0x2b1c12, (0, DK, zb + .008), (.2, .34, .02), b=0); [k.box(GLOW, (q * .34, DK + .2, zb + .008), (.12, .13, .02), b=0, m='g') for q in (1, -1)]; [k.box(GOLD, (0, y, z), (2 * w, .04, .08), b=0) for y, z, w in ((.88, za + .02, wa), (1.04, zb - .02, wb))]
    [k.box(CUT, (.4, DK + .0, zb + .26 - .09 * i), (.24, .14 * (i + 1), .09), b=0) for i in range(3)]; zs = h.z(-1, .9); ws = h.w(-1)   # Heckspiegel mit Fenstern und Laterne
    k.box(T, (0, .42, zs + .01), (2 * ws + .055, .94, .06), b=0, m='t'); [k.box(GOLD, (0, y, zs - .005), (2 * ws + .1, .045, .09), b=0) for y in (.42, .78, 1.34)]; [k.box(GLOW, (x, .53, zs - .03), (.15, .17, .02), b=0, m='g') for x in (-.3, 0, .3)]; [k.box(DARK, (x, .53, zs - .035), (.022, .17, .03), b=0) for x in (-.3, 0, .3)]; k.add([(-.14, .9, zs - .03), (0, .82, zs - .03), (.14, .9, zs - .03), (.14, 1.1, zs - .03), (0, 1.26, zs - .03), (-.14, 1.1, zs - .03)], [(0, 1, 2, 3, 4, 5), (5, 4, 3, 2, 1, 0)], GOLD)
    for x, f in ((-.4, .8), (0, 1.35), (.4, .8)): k.box(IRON, (x, 1.36, zs), (.025, .1 * f, .025), b=0); k.box(GLOW, (x, 1.36 + .1 * f, zs), (.085 * f, .11 * f, .085 * f), b=0, m='g'); k.cone(GOLD, (x, 1.36 + .21 * f, zs), .078 * f, .08 * f, 4, ph=PI / 4)
    k.box(DARK, (0, -.34, zs - .03), (.05, .9, .2), b=0)
    for s in (1, -1):
        for z in (-.84, -.42, .0, .42, .84):                              # fünf Rohre je Seite: Breitseite
            x = h.x(z / h.L, .4); k.box(0x17120f, (s * (x - .012), .3, z), (.07, .2, .22), b=0)
            with k.at((s * (h.x(z / h.L, .53) + .03), .52, z), s * PI / 2, 1, -.75): k.box(T, (0, 0, .085), (.23, .02, .17), b=0, m='t')
            lathe(k, [(.075, -.05), (.06, .26), (.086, .3), (.08, .34), (.0, .34)], 0x4c5158, 6, (s * x, .4, z), 0, s * PI / 2); fq(k, [(s * (x + .345), .4 + math.cos(a) * .052, z + math.sin(a) * .052) for a in [i / 6 * TAU for i in range(6)]], (s, 0, 0), 0x120e0c, jit=0)
    zb_ = h.z(1, .9); k.rod(WOOD, (0, .78, zb_ - .5), (0, 1.14, zb_ + .44), .045, 6, .55); k.tube(GOLD, [(0, .5, zb_ - .08), (0, .68, zb_ + .12), (0, .86, zb_ + .14)], [.05, .05, .03], 5); k.ball(GOLD, (0, .92, zb_ + .15), .055, 0); hatch = k.box(DARK, (0, DK, .1), (.42, .035, .34), b=0); [k.box(WOOD2, (x, DK + .03, .1), (.03, .02, .34), b=0) for x in (-.14, 0, .14)]
    ball_pile(k, (-.46, DK, .34), .05); None
    with k.part('mast', (0, DK, .88)):                                  # Drehpunkt am Fockmast: umgelegt verschwindet der Großmast im Rumpf
        for z, H, w1, w2, r in ((0, 2.15, 1.16, 1.3, .05), (-1.42, 2.75, 1.4, 1.62, .062)):
            a = H * .6; k.rod(WOOD, (0, 0, z), (0, H, z), r, 7, .5); lo = .62 if z == 0 else .86; f = sheet_(k, w1, w2, a, lo, z + .05, .3, 4, 3, edge=None, arch=.1); crest(k, f, 2, 1.5, .6, .5); sheet_(k, w1 * .62, w1 * .9, H * .92, a + .07, z + .05, .22, 4, 2, arch=.08); yard_(k, w1, a + .02, z + .05, r=.028); yard_(k, w1 * .62, H * .92, z + .05, r=.02); k.cyl(WOOD2, (0, a + .08, z), .07, .1, 7, 1.7); flag(k, (0, H - .06, z), .5, .16, 'pennant', -PI / 2 + .35)
            [ropeline(k, [(0, a + .1, z), (q * (.66 if z else .5), .3, z - .2 + d)], .01) for q in (1, -1) for d in (0,)]
        ropeline(k, [(0, 2.5, -1.42), (0, 1.5, 0)], .011)
def ball_pile(k, p, r, c=0x4a4f57): [k.ball(c, (p[0] + x * r, p[1] + y * r, p[2] + z * r), r, 0) for x, y, z in ((-1, .8, -.7), (1, .8, -.7), (0, .8, 1), (0, 2.3, -.1))]
def hoop(k, r0, r, z, w, c, n=10): rev(k, [(r0, z), (r, z), (r, z + w), (r0, z + w)], c, n)
def ship_fire(k):                                                       # Brander: alt, geflickt, voller Reisig und Teer
    h = Hull(2.56, lambda u: .46 * (1 - .95 * max(0, u) ** 2.8) * (1 - .3 * max(0, -u) ** 2), lambda u: .36 + .2 * max(0, u) ** 2.4 + .14 * max(0, -u) ** 2, lambda u: -.33 + .24 * max(0, u) ** 3 + .1 * max(0, -u) ** 2, .5, (.36, .2)); G = [0x6f5a48, 0x5c4a3c, 0x7d6a58]
    shell(k, h, lambda j, i: (TAR if j == 3 else mix(G[j % 3], G[(j + 1) % 3], (i * .31) % 1), 'v'), 11, 4, .12, .05, .024, 0x5a4a3e, 0x40342a, .026, 4, (0x7a6856, 0x5f5042), (0x5c4a3c, None)); stem(k, h, 1, 0x40342a, up=.1)
    for s, u, y, w, hh, a in ((1, .25, .2, .3, .17, .12), (-1, .42, .22, .28, .18, -.1), (1, -.45, .24, .26, .2, -.14), (-1, -.2, .16, .34, .16, .08), (-1, -.7, .3, .24, .16, .1)):   # Flicken mit Nägeln
        g = lambda du, dy: h.q(u + du, y + dy + a * du, .035, s); q = [g(-w / 2.56, -hh / 2), g(w / 2.56, -hh / 2), g(w / 2.56, hh / 2), g(-w / 2.56, hh / 2)]; fq(k, q, (s, 0, 0), CUT if a > .1 else 0xa98a62); M = [sum(r[i] for r in q) / 4 for i in range(3)]; [fq(k, [(p[0] * .84 + M[0] * .16 + s * .004, p[1] * .84 + M[1] * .16 + y_, p[2] * .84 + M[2] * .16 + z_) for y_, z_ in ((.013, 0), (0, .013), (-.013, 0), (0, -.013))], (s, 0, 0), TAR) for p in q]
    for x, z, a, y, n in ((-.2, -.5, .1, .12, 7), (.2, -.42, -.15, .12, 7), (0, -.46, .02, .31, 6), (-.16, .42, .2, .12, 6), (.17, .46, -.1, .12, 6), (.02, .36, .6, .3, 6)):   # Reisigbündel
        with k.at((x, y + .08, z), a):
            for i in range(n): b = i / n * TAU; r = .055 if i else 0; k.rod(mix(0x8a6a44, 0x5e4630, k.R()), (math.sin(b) * r, math.cos(b) * r, -.27 * k.R(.85, 1.1)), (math.sin(b) * r * 1.35 + k.R(-.02, .02), math.cos(b) * r * 1.35, .27 * k.R(.85, 1.15)), .026, 4, .6)
            k.cyl(0x9a8258, (0, 0, -.015), .082, .035, 6, 1, (PI / 2, 0, 0))
    for x, z, s in ((-.2, -.03, .85), (.21, .0, .8), (0, .74, .75)): cask(k, (x, .12, z), s, 0x3a2e28, TAR, IRON); two(k, [(x + .12 * s, .12 + .33 * s, z + .04), (x + .13 * s, .12 + .33 * s, z - .05), (x + .16 * s, .13, z - .02)], [(0, 1, 2)], 0x120e0c)
    L_ = [(.02, .52, -.46), (.1, .46, -.2), (0, .43, -.02), (-.06, .5, .2), (.02, .52, .36), (.04, .42, .6), (0, .4, .74)]; ropeline(k, L_, .011, 0x8a7450); [k.ball(c, p, r, 0, .15, m='g') for p, r, c in ((L_[0], .045, 0xffb04a), (L_[3], .03, EMBER), (L_[6], .04, EMBER))]; [k.ball(0xff8a3a, (k.R(-.25, .25), k.R(.42, .5), z + k.R(-.1, .1)), .018, 0, m='g') for z in (-.45, -.4, .4, .45)]
    with k.part('mast', (0, .13, .16)):
        k.rod(0x6a5644, (0, 0, 0), (.03, 1.62, 0), .042, 6, .6); k.cyl(ROPE, (.012, .7, 0), .046, .09, 6); yard_(k, 1.02, 1.42, .05, 0x6a5644, .022)
        f = lambda i, j: ((.98 + .05 * j) * (i / 5 - .5), 1.4 - .24 * j + .04 * (1 - (2 * i / 5 - 1) ** 2) * j, .06 + .2 * math.sin(PI * .8 * j / 4) * (1 - .7 * (2 * i / 5 - 1) ** 2))
        for i in range(5):
            for j in range(4):
                if (i, j) in ((1, 2), (4, 3)): continue                 # Loch und abgerissene Ecke
                q = [f(i, j), f(i, j + 1), f(i + 1, j + 1), f(i + 1, j)]; patch = (i, j) in ((3, 1), (0, 2)); c, m = (0xb9a27c, 'v') if patch else (tint(T, [1, .88][(i + j) % 2]), 't'); two(k, q, [(0, 1, 2, 3)], c, m)
            if i != 4: a, b = f(i, 4), f(i + 1, 4); two(k, [a, ((a[0] * .6 + b[0] * .4), a[1] - [.2, .1, .24, .13][i], a[2]), b], [(0, 1, 2)], T, 't')
        a, b = f(1, 2), f(2, 3); two(k, [a, (a[0] + .1, a[1] - .16, a[2] + .03), (a[0] + .12, a[1], a[2])], [(0, 1, 2)], T, 't'); [ropeline(k, [(.02, 1.4, 0), (q * .4, .22, -.3)], .009, 0xa8946c) for q in (1, -1)]
    k.box(DARK, (0, -.3, h.z(-1, .2) - .05), (.04, .66, .15), b=0); k.tube(0x8a7a66, [(0, .46, h.z(-1, .3) - .05), (.03, .5, -.98)], .018, 4); mate(k, (.02, .12, -.86), 0, (.02, .34, -.08), (-.13, .42, .17), hat='scarf', hc=0x4a4038, hm='v', coat=0x6a5a48, cm='v', hair=0x2a1d16, beard=0x2a1d16, hold=lambda q: (q.rod(WOOD, (-.13, .36, .16), (-.15, .62, .24), .013, 4), q.ball(0xffb04a, (-.152, .65, .25), .045, 0, .2, m='g'), q.box(T, (0, .16, .1), (.07, .1, .012), b=0, m='t')))
    mate(k, (0, .13, .985), PI, (.07, .27, .16), (-.07, .3, .16), hat='scarf', skin=SK, hair=0x2a1d16, s=.98)   # zweiter Mann am vorderen Teerfass
SHIPS = {f.__name__: lift(f) for f in (ship_boat, ship_canoe, ship_cog, ship_troop, ship_war, ship_gun, ship_fire)}
# ---------- Brückenteile: Laufrichtung x, Lauffläche y 0; alles Wiederkehrende hat die Periode 0,75, damit die Stücke nahtlos passen ----------
BW, BZ = 1.5, 1.42
def bridge_s0(k):                                                       # Holzsegment
    for i in range(6): c = mix(WOOD, WOOD2, k.R()); a, b = k.R(-.03, .0), k.R(-.03, .0); k.box(c, (-.625 + i * .25, -.06, (a - b) / 2), (.238, .06, 2 * BW + a + b), b=.012); [k.box(DARK, (-.625 + i * .25 + q * .05, -.004, s * 1.3), (.022, .008, .022), b=0) for s in (1, -1) for q in (1, -1)] if i % 2 else None
    for z in (-1.28, -.45, .45, 1.28): k.box(DARK, (0, -.2, z), (1.5, .145, .12), b=0)
    for s in (1, -1):
        for x in (-.375, .375):
            k.box(WOOD, (x, -.2, s * BZ), (.085, .62, .085), b=.012); k.box(DARK, (x, .42, s * BZ), (.105, .025, .105), b=0); k.beam(WOOD, (x, -.14, s * (BZ - .28)), (x, .16, s * (BZ - .03)), .045, .045, 0); k.cyl(ROPE, (x, .27, s * BZ), .063, .035, 6)
        k.box(WOOD2, (0, .345, s * BZ), (1.5, .045, .06), b=0); k.box(tint(WOOD2, .9), (0, -.0, s * (BZ - .0)), (1.5, .05, .05), b=0)
        f = lambda x: .285 - .1 * math.cos(x / .75 * TAU) ** 2 * (1 if True else 0) if False else .285 - .11 * math.cos(PI * (x / .75)) ** 2
        X = [-.75, -.5625, -.375, -.1875, 0, .1875, .375, .5625, .75]; k.tube(ROPE, [(x, f(x), s * (BZ - .05)) for x in X], .014, 4)
def bridge_p0(k):                                                       # Holzjoch
    Z = (-1.22, -.42, .42, 1.22); k.box(WOOD, (0, -.3, 0), (.24, .18, 2.8), b=.02); [k.box(IRON, (0, -.305, z), (.26, .19, .05), b=0) for z in (-1.22, 1.22)]
    for i, z in enumerate(Z):
        k.rod(mix(BARK, WOOD, .3 * (i % 2)), (0, -2.4, z * 1.08), (0, -.28, z), .105, 7, .88); k.cyl(0x55602f, (0, -2.28, z * 1.077), .112, .3, 7, .97); [k.cyl(ROPE, (0, y, z), .104, .05, 7) for y in (-.5,)]
    for s in (1, -1): k.beam(WOOD2, (s * .1, -1.75, -1.26), (s * .1, -.42, 1.2 * .95), .1, .05, 0) if s > 0 else k.beam(WOOD2, (s * .1, -1.75, 1.26), (s * .1, -.42, -1.2 * .95), .1, .05, 0); k.box(WOOD, (s * .115, -1.3, 0), (.05, .11, 2.75), b=0)
    for s in (1, -1): k.rod(BARK, (0, -2.4, s * 1.34), (0, -.95, s * 1.27), .075, 6, .8); k.cyl(ROPE, (0, -1.05, s * 1.28), .13, .06, 7)
def bridge_s1(k):                                                       # Steinsegment
    k.box(STONE, (0, -.34, 0), (1.5, .3, 2 * BW - .06), b=0); C = [STONE2, 0xa9a49a, STONE3, 0xbdb7aa]
    for i in range(6):                                                  # Pflaster im Verband, an den Stückenden bündig
        z0, z1 = -1.29 + i * .43, -1.29 + (i + 1) * .43; J = [-.75, -.3, .2, .75] if i % 2 else [-.75, -.05, .42, .75]
        for j in range(3): k.box(mix(C[(i * 2 + j) % 4], STONE2, k.R(0, .6)), ((J[j] + J[j + 1]) / 2, -.05, (z0 + z1) / 2), (J[j + 1] - J[j] - (.014 if j < 2 else .004), .05 - k.R(0, .008), .415), b=0)
    for s in (1, -1):
        k.box(STONE3, (0, -.36, s * (BW - .03)), (1.5, .12, .14), b=0); k.box(STONE, (0, -.05, s * BZ), (1.5, .32, .17), b=0)
        for i in range(3): k.box(mix(STONE2, C[(i + (s > 0)) % 4], .5), (-.5 + i * .5, .27, s * BZ), (.492, .15, .235), b=.02)
        for x, y, w in ((-.5, .02, .3), (.12, .05, .36), (.52, .15, .26), (-.2, .155, .24)): [k.box(mix(STONE, C[k.r.randrange(4)], .7), (x, y, s * (BZ + q * .08)), (w, .095, .03), b=0) for q in (1, -1)]
        for x in (-.48, -.02, .46): k.box(mix(STONE, STONE2, k.R()), (x, -.22, s * (BW - .03)), (.36, .12, .035), b=0)
        k.blob(0x7f9a52, (-.34 * s, -.0, s * 1.31), (.12, .035, .05), 0, .15)
def bridge_p1(k):                                                       # Steinpfeiler mit Wellenbrechern
    O = [(.36, 1.36), (0, 1.82), (-.36, 1.36), (-.36, -1.36), (0, -1.82), (.36, -1.36)]
    def ring_(y0, y1, f0, f1, c): n = len(O); [fq(k, [(O[i][0] * f0, y0, O[i][1] * f0), (O[(i + 1) % n][0] * f0, y0, O[(i + 1) % n][1] * f0), (O[(i + 1) % n][0] * f1, y1, O[(i + 1) % n][1] * f1), (O[i][0] * f1, y1, O[i][1] * f1)], (O[i][0] + O[(i + 1) % n][0], .01, O[i][1] + O[(i + 1) % n][1]), c if i % 3 else tint(c, .94)) for i in range(n)]
    Y = [-2.4, -2.02, -1.64, -1.26, -.88]; [ring_(Y[i], Y[i + 1], 1.12 - .0125 * i, 1.12 - .0125 * (i + 1), mix(0x6f7364 if i == 0 else STONE, STONE2, .15 * i)) for i in range(4)]; ring_(-.88, -.8, 1.07, 1.07, STONE2); fq(k, [(x * 1.07, -.8, z * 1.07) for x, z in O], (0, 1, 0), STONE2)
    for s in (1, -1): [fq(k, [(q * .36, -.79, s * 1.35), (0, -.79, s * 1.86), (0, -.32, s * 1.35)], (q, .5, s * .5), mix(STONE2, STONE3, .3 + .2 * (q > 0)), jit=0) for q in (1, -1)]
    k.box(STONE, (0, -.82, 0), (.72, .56, 2.74), b=0); k.box(STONE2, (0, -.34, 0), (.86, .22, 2.9), b=.02)
    for i, y in enumerate((-2.3, -1.9, -1.55, -1.15)):
        for s in (1, -1): [k.box(mix(STONE, k.pick([STONE2, STONE3, 0xa9a49a]), .8), (s * (.375 - .008 * i), y + k.R(0, .06), z + (.25 if i % 2 else 0)), (.07, .2, k.R(.4, .56)), b=0) for z in (-.95, -.2, .6)]
    [k.box(mix(STONE, STONE2, k.R()), (s * .36, -.72, z), (.05, .22, .5), b=0) for s in (1, -1) for z in (-.95, 0, .95)]; [k.blob(0x6d8a48, (x, -.8, z), (.12, .05, .1), 0, .15) for x, z in ((.15, 1.45), (-.1, -1.5))]
# ---------- Kanonen ----------
def spoked(k, i, p, r=.2, w=.05, n=10, c=WOOD2, sp=5):
    """Speichenrad mit Eisenreif (Teil wheel i); Geometrie ohne Zufall, alle Räder gleich"""
    with k.part(f'wheel{i}', p):
        ri = r * .8; V = []; m = n
        for a in range(m): q = a / m * TAU; V += [(x, math.cos(q) * R, math.sin(q) * R) for x, R in ((-w / 2, r), (w / 2, r), (w / 2, ri), (-w / 2, ri))]
        for j, c_ in ((0, IRON), (1, c), (2, tint(c, .8)), (3, c)): k.add(V, [tuple(x for x in (a * 4 + j, a * 4 + (j + 1) % 4, ((a + 1) % m) * 4 + (j + 1) % 4, ((a + 1) % m) * 4 + j)) for a in range(m)], c_, jit=0)
        for a in range(sp): q = (a + .5) / sp * TAU; k.beam(CUT, (0, math.cos(q) * r * .1, math.sin(q) * r * .1), (0, math.cos(q) * r * .86, math.sin(q) * r * .86), w * .6, r * .13, 0)
        k.cyl(IRON, (-w * .8, 0, 0), r * .2, w * 1.6, 6, 1, (0, 0, -PI / 2), jit=0)
def s_can(k):                                                           # Feldkanone
    k.ao = .3
    for s in (1, -1): V = [(.19, .44), (.36, .36), (.3, .25), (-.1, .2), (-.6, .02), (-.64, .1), (-.12, .4)]; k.add([(s * .085 + d * .024, y, z) for d in (1, -1) for z, y in V], [(0, 1, 2, 3, 4, 5, 6)[::-1], (7, 8, 9, 10, 11, 12, 13)] + [(i, 7 + i, 7 + (i + 1) % 7, (i + 1) % 7)[::-1] for i in range(7)], WOOD)
    k.box(WOOD2, (0, .03, -.6), (.2, .06, .1), b=0); k.cyl(IRON, (0, .05, -.68), .045, .03, 6); k.box(WOOD2, (0, .21, -.12), (.15, .05, .12), b=0); k.box(CUT, (0, .3, -.16), (.13, .05, .16), (.12, 0, 0), b=0); k.rod(IRON, (-.27, .21, .12), (.27, .21, .12), .024, 6); [k.box(IRON, (s * .087, .43, .13), (.06, .03, .12), b=0) for s in (1, -1)]
    with k.part('ram', (0, .46, .13)): cannon(k, .1, 1.0, BRONZE, GOLD, 8, .52, rx=-.06, back=.38, bands=(.0, .33, .58)); k.cyl(BRONZE, (-.12, .0, 0), .032, .24, 6, 1, (0, 0, -PI / 2)); [k.tube(GOLD, [(q * .035, .09, -.06), (q * .035, .13, 0), (q * .035, .09, .07)], .012, 3) for q in (1, -1)]
    for s in (1, -1): two(k, [(s * .118, .44, .2), (s * .118, .42, -.1), (s * .135, .22, -.14), (s * .14, .14, .02), (s * .135, .22, .22)], [(0, 1, 2, 3, 4)], T, 't')
    mast(k, (-.02, .08, -.56), .62, .34, .24); [spoked(k, i, (s * .215, .21, .12), .21) for i, s in enumerate((1, -1))]
def s_bomb(k):                                                          # Bombarde
    k.ao = .35; [k.box(mix(WOOD, WOOD2, i % 2), (-.21 + i * .14, .2, -.02), (.135, .09, 1.2), b=0) for i in range(4)]; [k.box(DARK, (0, .13, z), (.66, .08, .12), b=0) for z in (.4, -.4)]; [k.box(WOOD, (0, .28, z), (.5, d, .13), b=0) for z, d in ((.24, .1), (-.26, .13))]; [k.beam(WOOD, (s * .27, .26, -.5), (s * .25, .42, .1), .07, .07, 0) for s in (1, -1)]; k.box(WOOD2, (0, .28, -.56), (.5, .26, .1), b=0); k.box(IRON, (0, .5, -.56), (.52, .03, .12), b=0); [k.box(IRON, (s * .27, .22, z), (.03, .1, .1), b=0) for s in (1, -1) for z in (.48, -.1)]
    with k.part('ram', (0, .56, .0)):                                   # sehr weites, kurzes Rohr aus Eisenstäben mit Reifen und enger Pulverkammer
        rx = -.1; lathe(k, [(0, -.48), (.12, -.47), (.13, -.2), (.2, -.16), (.215, -.1), (.215, .5)], 0x4a4e56, 10, (0, 0, 0), rx, 0, 0x5a5f68); lathe(k, [(.148, .512), (.148, .3), (0, .28)], 0x17120f, 10, (0, 0, 0), rx, jit=0)
        with k.at((0, 0, 0), 0, 1, rx): [k.cyl(c, (0, 0, z), R, w, 10, 1, (PI / 2, 0, 0), m=m, ph=PI / 2) for z, R, w, c, m in ((-.36, .145, .05, IRON, 'v'), (-.09, .235, .05, IRON, 'v'), (.28, .235, .045, IRON, 'v'), (.06, .225, .15, T, 't'))]; w_ = k.at((0, 0, 0), 0, 1, PI / 2); w_.__enter__(); rev(k, [(.21, .43), (.245, .43), (.245, .49)], GOLD, 10); rev(k, [(.245, .49), (.24, .512), (.148, .512)], GOLD, 10); w_.__exit__(None, None, None); k.box(0x120e0c, (0, .12, -.36), (.03, .015, .03), b=0); [k.tube(IRON, [(s * .2, .06, .02), (s * .27, .1, .06), (s * .2, .06, .1)], .015, 4) for s in (1, -1)]
    for s in (1, -1): two(k, [(s * .292, .31, -.36), (s * .292, .31, .4), (s * .3, .1, .3), (s * .3, .04, .02), (s * .3, .1, -.26)], [(0, 1, 2, 3, 4)], T, 't')
    mast(k, (-.2, .28, -.54), .75, .42, .28); [wheel(k, i, (s * .36, .16, z), .16, .07) for i, (s, z) in enumerate(((1, .4), (-1, .4), (1, -.4), (-1, -.4)))]
# Was neben dem Geschütz liegt, solange es steht (js/pose.js zeichnet es mit der Mannschaft des Volkes)
def c_shot(k): ball_pile(k, (0, 0, 0), .055); k.cyl(WOOD2, (.02, 0, -.3), .1, .2, 8); k.cyl(IRON, (.02, .05, -.3), .106, .025, 8); k.cyl(IRON, (.02, .13, -.3), .106, .025, 8); k.cyl(0x17120f, (.02, .2, -.3), .085, .008, 8)      # Kugeln und Pulverfass
def c_stones(k): [k.ball(c, p, r, 1, .05) for p, r, c in (((0, .1, .14), .12, STONE2), ((.06, .1, -.1), .12, STONE3), ((.04, .28, .02), .12, STONE2), ((-.16, .08, -.02), .09, STONE))]      # Steinkugeln
def c_bolts(k):                                                         # Köcherkasten mit Bolzen
    k.box(WOOD2, (0, 0, 0), (.22, .22, .3), b=.015); k.box(WOOD, (0, .2, 0), (.24, .03, .32), b=0); k.box(0x17120f, (0, .225, 0), (.18, .008, .26), b=0)
    for x, z, t in ((-.05, -.07, .1), (.04, -.04, -.08), (-.02, .05, .05), (.05, .08, -.05)): k.rod(WOOD, (x, .12, z), (x + t * .6, .48, z + t), .013, 4); k.box(0xc8402e, (x + t * .6, .44, z + t), (.05, .08, .008), b=0); k.box(0xc8402e, (x + t * .6, .44, z + t), (.008, .08, .05), b=0)
def t_wisch(k): k.ao = 0; k.rod(WOOD2, (0, -.16, 0), (0, .5, 0), .012, 5); k.cyl(CREAM, (0, .47, 0), .042, .12, 7, 1, jit=.05); k.cyl(IRON, (0, .455, 0), .03, .02, 6)      # Wischer und Ladestock
# ---------- Figuren: Werkzeuge ----------
def plate(k, P, w, c, m='v', x=0., jit=None):
    """Umriss aus (z, y), quer auf Dicke w gezogen"""
    n = len(P); A = sum(P[i][0] * P[(i + 1) % n][1] - P[(i + 1) % n][0] * P[i][1] for i in range(n)); P = P if A > 0 else P[::-1]
    k.add([(x - w / 2, y, z) for z, y in P] + [(x + w / 2, y, z) for z, y in P], [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [((i + 1) % n, i, n + i, n + (i + 1) % n) for i in range(n)], c, m, jit=jit)
def strap(k, s, c, w=.03, y0=.4, y1=.235, o=.0, m='v', f=1., back=True):
    """Schulterriemen dicht auf dem Rumpf (Breite f): von Schulter s schräg zur anderen Hüfte, vorn und hinten"""
    for q in (1, -1) if back else (1,):
        P = []
        for i in range(4): a = s * (.98 - 1.96 * i / 3); P.append((math.sin(a) * (.098 * f + .008 + o), y0 + (y1 - y0) * i / 3, q * math.cos(a) * (.0745 * f + .008 + o)))
        for i in range(3): A, B = P[i], P[i + 1]; fq(k, [(A[0], A[1] - w * .6, A[2]), (B[0], B[1] - w * .6, B[2]), (B[0], B[1] + w * .6, B[2]), (A[0], A[1] + w * .6, A[2])], ((A[0] + B[0]) / 2, 0, q * .07), c, m, jit=.02)
def buttons(k, x, y0, n, z, c=GOLD, d=.05, w=.008, h=.008): [fq(k, [(q * x + a * w, y0 + i * d + b * h, z) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], (0, 0, 1), c, jit=.01) for q in ((1, -1) if x else (1,)) for i in range(n)]
def feather(k, p, l=.13, c=CREAM, tip=0x2a2420, w=.02, r=(0, 0, 0), m='v'):
    """Einzelne Feder ab p nach oben, r = Neigung"""
    with k.at(p, r[1], 1, r[0], r[2]): two(k, [(0, 0, 0), (w, l * .5, 0), (w * .9, l * .74, 0), (-w * .9, l * .74, 0), (-w, l * .45, 0)], [(0, 1, 2, 3, 4)], c, m); two(k, [(w * .9, l * .74, 0), (0, l, 0), (-w * .9, l * .74, 0)], [(0, 1, 2)], tip)
def fan(k, p, r0, r1, n, spread, cols, rx=-.5, w=.034, eye=None):
    """Federfächer: n Federn von r0 bis r1 (Mitte am längsten), um rx nach hinten gekippt; cols = [(Farbe, Material), …]"""
    with k.at(p, 0, 1, rx):
        for i in range(n):
            a = -spread + 2 * spread * i / (n - 1); R_ = r1 * (1 - .22 * abs(a / spread) ** 2); c, m = cols[i % len(cols)]; g = lambda R, o, z=0: (math.sin(a) * R + math.cos(a) * o, math.cos(a) * R - math.sin(a) * o, z + .004 * (i % 2)); two(k, [g(r0, 0), g(R_ * .78, w), g(R_, 0), g(R_ * .78, -w)], [(0, 1, 2, 3)], c, m)
            if eye: [k.add([g(R_ * .72, 0, d * .008), g(R_ * .8, w * .5, d * .008), g(R_ * .89, 0, d * .008), g(R_ * .8, -w * .5, d * .008)], [(0, 1, 2, 3)[::-d]], eye) for d in (1, -1)]
def crown(k, y, cols, n=9, h=.1, r=.088, band=STRAW2, bm='v', lean=.22):
    """Federkranz um den Kopf"""
    k.cyl(band, (0, y, -.004), r * 1.05, .028, 8, m=bm)
    for i in range(n): a = (i + .5) / n * TAU; H = h * (.95 - .3 * math.cos(a)); c = cols[i % len(cols)]; d = (math.sin(a), math.cos(a)); t = (d[1], -d[0]); g = lambda R, yy, o: (d[0] * R + t[0] * o, y + yy, d[1] * R + t[1] * o); two(k, [g(r, .015, 0), g(r + H * lean * .6, H * .65, .026), g(r + H * lean, H, 0), g(r + H * lean * .6, H * .65, -.026)], [(0, 1, 2, 3)], *(c if isinstance(c, tuple) else (c,)))
def fringe(k, y, r, n=10, l=.035, c=HIDE, sq=.82, ph=0.):
    """Fransensaum rundum"""
    V, F = [], []
    for i in range(n): a, b = ph + i / n * TAU, ph + (i + .8) / n * TAU; m = len(V); V += [(math.sin(a) * r, y, math.cos(a) * r * sq), (math.sin(b) * r, y, math.cos(b) * r * sq), (math.sin((a + b) / 2) * r * 1.04, y - l, math.cos((a + b) / 2) * r * 1.04 * sq)]; F.append((m, m + 1, m + 2))
    two(k, V, F, c)
def steps_(k, p, w, h, c, n=3, up=1, ry=0, m='v'):
    """Flaches Stufenmuster in der x/y-Ebene, Vorderseite +z"""
    with k.at(p, ry): [fq(k, [(q * w / 2 * (1 - i / n), up * h * (i + d) / n, 0) for q, d in ((-1, 0), (1, 0), (1, 1), (-1, 1))], (0, 0, 1), c, m, jit=.01) for i in range(n)]
def rhomb(k, p, w, h, c, ry=0, m='v', out=1):
    with k.at(p, ry): fq(k, [(0, h, 0), (w, 0, 0), (0, -h, 0), (-w, 0, 0)], (0, 0, out), c, m, jit=.01)
def musket(k, p, L=.6, r=.017, stock=WOOD2, metal=IRN, brass=GOLD, bay=False, lunte=False, butt=1.):
    """Muskete waagerecht nach +z, p = Griffpunkt hinter dem Schloss; die Mündung liegt bei p.z + L"""
    with k.at(p):
        f = L * .62; plate(k, [(-.17 * butt, .008), (-.05, .02), (f, .018), (f, -.008), (.05, -.014), (-.045, -.02), (-.165 * butt, -.062)], .034, stock); k.rod(metal, (0, .028, -.03), (0, .028, L), r, 6, .85); k.box(brass, (0, -.012, f * .9), (.042, .062, .02), b=0); k.box(brass, (0, -.064 * 1, -.17 * butt), (.038, .076, .014), b=0); k.box(metal, (.024, .01, .03), (.016, .034, .07), b=0); k.rod(brass, (0, -.03, -.005), (0, -.032, .05), .006, 3); k.add([(-.012, .0281, L + .001), (.012, .0281, L + .001), (.012, .04, L + .001), (-.012, .04, L + .001)], [(0, 1, 2, 3)], 0x15110e, jit=0)
        if lunte: k.rod(ROPE, (.028, .04, .035), (.03, .075, .012), .007, 3); k.ball(EMBER, (.03, .08, .01), .014, 0, m='g')
        if bay: k.box(STL, (.0, .018, L - .02), (.03, .026, .03), b=0); k.add([(.0, .05, L), (.013, .034, L), (0, .026, L), (-.013, .034, L), (0, .038, L + .22)], [(0, 3, 4), (3, 2, 4), (2, 1, 4), (1, 0, 4)], 0xe2e6ea)
GRIP = (-.03, .035, .115)                                               # Griffpunkt der Schusswaffe im Teil armR; in der Figur also (0,075 | 0,42 | 0,115)
def gunR(k, gun, c=T, m='t', skin=SK, fist=None, w=1.): arm(k, 1, c, m, skin, fist=fist, w=w, E=(.05, -.07, .025), H=(GRIP[0], GRIP[1] - .02, GRIP[2] - .01)); gun(k, GRIP)
def gunL(k, c=T, m='t', skin=SK, fist=None, w=1., z=.25): arm(k, -1, c, m, skin, fist=fist, w=w, E=(.01, -.05, .115), H=(.165, .015, z))
def bowR(k, c, m, skin, fist=None): H = arm(k, 1, c, m, skin, fist=fist, E=(.055, -.075, -.015), H=(-.035, -.05, .085)); k.rod(WOOD, (H[0] + .01, H[1], H[2] - .03), (H[0] - .175, H[1] + .012, H[2] + .26), .008, 3); k.cone(STONE3, (H[0] - .172, H[1] + .012, H[2] + .255), .018, .05, 4, (PI / 2, -.59, 0)); two(k, [(H[0] + .01, H[1] + .02, H[2] - .05), (H[0] - .02, H[1] + .022, H[2]), (H[0] - .02, H[1] - .018, H[2]), (H[0] + .01, H[1] - .02, H[2] - .05)], [(0, 1, 2, 3)], CREAM)
def bowL(k, c, m, skin, L=.27, wood=WOOD2, rec=False, tip=None, fist=None): bow(k, arm(k, -1, c, m, skin, fist=fist, E=(-.03, -.05, .08), H=(-.005, -.04, .19)), L, wood, rec=rec, tip=tip)
def arms(k, R, L, y=0., z=0., w=1.):
    with k.part('armR', (SX * w, SHO + y, z)): R(k)
    with k.part('armL', (-SX * w, SHO + y, z)): L(k)
def idle(k, c, m, skin, w=1.): arms(k, lambda k: arm(k, 1, c, m, skin, bend=False, w=w), lambda k: arm(k, -1, c, m, skin, bend=False, w=w), w=w)
def bootlegs(k, c, boot, cuff=None):
    """Beine mit Stulpenstiefeln"""
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * .052, HIP, 0)): k.rod(c, (0, .01, 0), (0, -.08, 0), .042, 5, .95); k.rod(boot, (0, -.16, 0), (0, -.07, 0), .036, 5, 1.1); k.cyl(cuff or boot, (0, -.095, 0), .044, .035, 6, 1.28, jit=0); k.box(boot, (0, -.19, .018), (.07, .05, .12), b=0)
def saber(k, p=(-.125, .2, -.02), s=1., c=0x2f2a28):
    """Säbel in der Scheide an der Seite"""
    with k.at(p, 0, s): k.tube(c, [(0, .02, .05), (-.012, -.06, -.07), (-.018, -.1, -.2)], [.018, .017, .01], 4); k.rod(LEA2, (0, .02, .05), (.0, .05, .115), .012, 4); k.tube(GOLD, [(0, .022, .055), (0, -.0, .1), (0, .05, .118)], .008, 3); k.box(GOLD, (0, .005, .047), (.028, .04, .014), b=0)
# ---------- Schützen und Sprenger ----------
def u_gunner(k):                                                        # Büchsenschütze
    torso(k, belt=LEA2, trim=CREAM); head(k, SK, 0x6b4226, 0x6b4226); rev(k, [(.092, .55), (.135, .575), (.125, .605), (.05, .628), (0, .63)], T, 9, m='t', p=(.012, 0, -.006)); k.cyl(LEA2, (0, .54, -.004), .096, .022, 8); [feather(k, (-.07, .59, -.02), .19, CREAM, RED, .026, (-.9, .3, .35))]
    strap(k, 1, LEA, .034); [k.cyl(BONE, (x, y, z), .015, .05, 5, .7) for x, y, z in ((.045, .345, .075), (.0, .295, .086), (-.045, .25, .078))]; k.tube(BONE, [(.1, .235, .02), (.135, .2, .05), (.13, .17, .1)], [.03, .024, .01], 5); k.cyl(GOLD, (.098, .225, .014), .033, .016, 5); k.box(LEA, (-.1, .16, -.02), (.05, .075, .1), b=0); [k.ball(T, (q * SX * 1.02, .395, 0), (.066, .05, .066), 0, 0, (0, 0, 0), m='t') for q in (1, -1)]
    legs(k, CREAM, LEA2); arms(k, lambda k: gunR(k, lambda k, p: musket(k, p, .5, .023, lunte=True, butt=.9)), lambda k: gunL(k))
def u_keg(k):                                                           # Sprengmeister
    torso(k, w=1.08, belt=LEA2); k.box(LEA, (0, .075, .104), (.18, .33, .016), (-.06, 0, 0), b=0); k.box(LEA, (0, .39, .07), (.1, .05, .016), (-.5, 0, 0), b=0); head(k, SK2, 0x2a1d16, 0x2a1d16, hairs=False); rev(k, [(.094, .515), (.1, .56), (.07, .615), (0, .635)], LEA, 8); k.cyl(T, (0, .515, -.002), .102, .03, 8, m='t'); [k.cyl(0x3a424c, (q * .036, .548, .082), .024, .02, 6, 1, (PI / 2, 0, 0)) for q in (1, -1)]; k.box(LEA2, (0, .55, .076), (.17, .02, .02), b=0)
    with k.at((0, .15, .195), 0, .74, -.12): cask(k, (0, 0, 0), 1, WOOD2, DARK); k.cyl(0x2a2420, (0, .12, 0), .1455, .05, 8); k.cyl(T, (0, .178, 0), .1465, .028, 8, m='t')
    P = [(0, .39, .17), (.03, .44, .18), (-.01, .475, .2), (.02, .51, .22)]; k.tube(ROPE, P, .011, 4); k.ball(0xffb04a, P[3], .032, 0, .1, m='g'); [k.ball(EMBER, (x, y, z), .011, 0, m='g') for x, y, z in ((.05, .55, .23), (-.02, .56, .2), (.03, .58, .25))]; [k.tube(LEA2, [(q * .07, .41, .04), (q * .085, .37, .13)], .012, 4) for q in (1, -1)]; k.box(LEA, (0, .2, -.1), (.16, .12, .06), b=0); [k.cyl(0xb5432f, (x, .24, -.12), .018, .12, 5) for x in (-.05, 0, .05)]
    legs(k, 0x5a4a3a, LEA2); arms(k, lambda k: arm(k, 1, skin=SK2, fist=LEA2, w=1.08, E=(.04, -.1, .06), H=(-.005, -.145, .18)), lambda k: arm(k, -1, skin=SK2, fist=LEA2, w=1.08, E=(-.04, -.1, .06), H=(.005, -.145, .18)), w=1.06)
def widehat(k, y, c, r=.175, band=None, bm='v'):
    """Breitkrempiger Hut, Krempe seitlich leicht hochgebogen"""
    n = 10; V = [(math.sin(i / n * TAU) * r, y + .028 * abs(math.sin(i / n * TAU)) ** 2 - .004, math.cos(i / n * TAU) * r) for i in range(n)] + [(math.sin(i / n * TAU) * .088, y, math.cos(i / n * TAU) * .088) for i in range(n)]; two(k, V, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], c); rev(k, [(.09, y), (.082, y + .075), (.05, y + .095), (0, y + .09)], tint(c, 1.12), 8); band and k.cyl(band, (0, y + .004, 0), .093, .026, 8, m=bm)
def u_musk(k):                                                          # Musketier
    torso(k, robe=True, belt=LEA2, trim=None); k.box(CREAM, (0, .24, .071), (.05, .17, .012), b=0); k.cyl(CREAM, (0, .412, 0), .075, .03, 8, .8); [k.box(GOLD, (q * .04, .06, .128), (.014, .155, .012), (-.22, 0, 0), b=0) for q in (1, -1)]
    for s in (1, -1): strap(k, s, LEA if s > 0 else 0x9a6a3c, .036, o=.002 + .002 * s); [k.cyl(WOOD2, (s * x, y, z), .014, .046, 5, .8) for x, y, z in ((.05, .32, .08), (-.03, .262, .093))]
    head(k, SK, 0x5a3a22, None); k.box(0x5a3a22, (0, .492, .08), (.07, .018, .016), b=0); k.cone(0x5a3a22, (0, .478, .072), .02, .035, 4, (PI, 0, 0)); k.ball(0x5a3a22, (0, .48, -.05), (.085, .07, .05), 0, 0, (0, 0, 0)); widehat(k, .575, 0x4a3a30, .18, GOLD); k.tube(T, [(-.08, .6, .03), (-.12, .66, -.03), (-.12, .67, -.12), (-.1, .62, -.2)], [.02, .034, .032, .012], 4, 't')
    k.box(LEA2, (.1, .15, -.03), (.045, .08, .1), b=0); saber(k, (-.13, .19, -.04), .9); bootlegs(k, CREAM, 0x4a3222, LEA)
    arms(k, lambda k: gunR(k, lambda k, p: musket(k, p, .58, .017, bay=True), fist=LEA), lambda k: gunL(k, fist=LEA))
def u_skirm(k):                                                         # Plänkler
    J = 0x6f7a4c; k.cyl(J, (0, .15, 0), .112, .09, 8, .8, sq=.8); k.cyl(LEA2, (0, .222, 0), .094, .03, 8, sq=.8); rev(k, [(.088, .245), (.096, .385), (.05, .435)], J, 8); k.box(CREAM, (0, .25, .08), (.032, .14, .012), b=0); buttons(k, .03, .275, 3, .09)
    rev(k, [(.125, .365), (.118, .4), (.062, .45)], T, 8, m='t'); cape(k, T, 't', .24, .105, .43, 1.35, -.05); two(k, [(.02, .4, .105), (.07, .39, .09), (.075, .24, .11), (.035, .23, .115)], [(0, 1, 2, 3)], T, 't'); head(k, SK, 0xa8703a, 0xa8703a); rev(k, [(.155, .566), (.15, .58), (.092, .582), (.085, .615), (0, .622)], 0x5a4632, 10); rev(k, [(.095, .566), (.155, .5655)], 0x4a3a2a, 10); k.cyl(T, (0, .583, 0), .094, .02, 8, m='t'); feather(k, (.085, .6, -.01), .13, 0x6f8f4f, 0x2f3a24, .018, (-.7, 0, -.35))
    k.box(LEA, (.108, .14, -.01), (.05, .1, .11), b=0); k.box(tint(LEA, 1.25), (.135, .19, -.01), (.012, .055, .115), b=0); k.tube(BONE, [(-.1, .24, .03), (-.13, .19, .05), (-.12, .15, .1)], [.026, .022, .009], 5); strap(k, 1, LEA2, .022, back=False)
    legs(k, 0x8c7048, 0x6b4a2e); arms(k, lambda k: gunR(k, lambda k, p: musket(k, p, .72, .013, stock=0x7a4a28, butt=1.05), J, 'v', w=.92), lambda k: gunL(k, J, 'v', w=.92, z=.27), w=.96)
def grenade(k, p, r=.062, up=(0, 1, 0)):
    k.ball(0x3a3f47, p, r, 1); k.cyl(BRONZE, (p[0], p[1] + r * .85, p[2]), r * .34, r * .4, 6); a = (p[0], p[1] + r * 1.2, p[2]); b = (p[0] + r * .35, p[1] + r * 1.75, p[2] + r * .3); k.rod(ROPE, a, b, r * .13, 4); k.ball(0xffb04a, b, r * .36, 0, .1, m='g')
def u_gren(k):                                                          # Grenadier
    w = 1.16; torso(k, robe=True, belt=CREAM, w=w); buttons(k, .036, .262, 3, .094, w=.02); [k.ball(GOLD, (q * SX * 1.16, .405, 0), (.06, .03, .062), 0, 0, (0, 0, 0)) for q in (1, -1)]; strap(k, -1, CREAM, .034, f=1.16); head(k, SK, hairs=False); k.ball(0x2a1d16, (0, .5, -.03), (.076, .05, .06), 0, 0, (0, 0, 0)); k.box(0x2a1d16, (0, .487, .08), (.095, .022, .018), b=0)
    V = [(-.088, .545, .06), (.088, .545, .06), (.082, .66, .062), (0, .8, .03), (-.082, .66, .062)]; B = [(-.085, .545, -.075), (.085, .545, -.075), (.07, .65, -.06)]; k.add(V + [(-.085, .545, -.08), (.085, .545, -.08), (.07, .67, -.06), (-.07, .67, -.06)], [(0, 1, 2, 3, 4), (6, 5, 8, 7), (1, 6, 7, 2), (5, 0, 4, 8), (2, 7, 3), (7, 8, 3), (8, 4, 3)], T, 't', jit=.03); fq(k, [(-.066, .565, .068), (.066, .565, .068), (.06, .65, .07), (0, .755, .05), (-.06, .65, .07)], (0, 0, 1), GOLD); rhomb(k, (0, .645, .0725), .03, .05, RED); k.cyl(GOLD, (0, .535, -.006), .103, .03, 8); k.ball(CREAM, (0, .805, .025), .028, 0)
    k.box(LEA2, (.13, .12, .0), (.06, .11, .15), b=0); k.box(LEA, (.15, .17, .0), (.04, .075, .16), b=0); k.ball(GOLD, (.172, .2, 0), .016, 0); [k.ball(0x3a3f47, (.135, .24, z), .032, 0) for z in (-.035, .035)]; saber(k, (-.15, .18, -.03), .85); bootlegs(k, CREAM, 0x2f2a28)
    def R(k): H = arm(k, 1, bend=False, w=1.15, fist=CREAM); grenade(k, (H[0] + .01, H[1] - .045, H[2] + .035), .064); k.cyl(GOLD, (.0, -.1, .008), .042, .02, 6)
    def L(k): arm(k, -1, w=1.15, fist=CREAM, E=(-.045, -.095, .03), H=(.075, -.06, .115))
    arms(k, R, L, w=1.14)
# ---------- Völker: Weitgras (4), Grünstrom (5), Jadehöh (6) ----------
SKN4, SKN5, SKN6, HAIR_, HID4, HID5 = 0xb57d52, 0xa56a42, 0xb07446, 0x1f1713, 0xc79c68, 0xa67a4a
def face(k, skin): head(k, skin, hairs=False); k.ball(HAIR_, (0, .571, -.006), (.093, .068, .09), 0, 0, (0, 0, 0)); k.ball(HAIR_, (0, .505, -.042), (.083, .075, .05), 0, 0, (0, 0, 0))
def blanket(k, w=1., hem=CREAM, zig=RED):
    """Gewebte Schulterdecke in Spielerfarbe mit Zackensaum"""
    with k.at((0, 0, 0), 0, (1, 1, .86)):
        n = 10; rev(k, [(.172 * w, .292), (.17 * w, .33), (.158 * w, .408), (.056, .462)], T, n, m='t', ph=PI / n); rev(k, [(.175 * w, .276), (.173 * w, .3)], hem, n, ph=PI / n); rev(k, [(.1735 * w, .306), (.173 * w, .318)], hem, n, ph=PI / n)
        for q in (1, -1): g = lambda x, y, o=0: (x, y, q * (.167 * w + o)); two(k, [g(-.075, .3), g(0, .185), g(.075, .3)], [(0, 1, 2)], T, 't'); [fq(k, [g(a - .018 * 0, b, .004) for a, b in P], (0, 0, q), c) for P, c in ((((-.052, .283), (0, .205), (0, .228), (-.037, .286)), hem), (((.052, .283), (0, .205), (0, .228), (.037, .286)), hem), (((-.02, .28), (0, .25), (.02, .28), (0, .31)), zig))]
def braids(k, c=HAIR_, wrap=T, m='t'): [(k.tube(c, [(q * .076, .52, .02), (q * .09, .43, .09), (q * .08, .31, .15)], [.024, .024, .016], 4), rev(k, [(.027, .3), (.027, .345)], wrap, 5, m=m, p=(q * .0815, 0, .143))) for q in (1, -1)]
def body4(k, blank=True, w=1., worker=False, ride=False):
    """Weitgras: Lederhemd mit Fransen, Schulterdecke, Zöpfe, Stirnband"""
    torso(k, HID4, 'v', HID4, 'v', belt=0x5a3a26, w=w); ride or (fringe(k, .122, .126 * w, 11, .04, 0xb3854f), k.box(RED, (.06, .13, .092), (.045, .07, .012), (-.1, .4, 0), b=0)); fq(k, [(-.016, .224, .083 * w), (.016, .224, .083 * w), (.016, .252, .083 * w), (-.016, .252, .083 * w)], (0, 0, 1), GOLD)
    if blank: blanket(k, w)
    else: rev(k, [(.135, .345), (.105, .4), (.056, .438)], T, 9, m='t'); fringe(k, .348, .134, 11, .035, HID4, 1.)
    face(k, SKN4); braids(k); k.cyl(T if not worker else RED, (0, .548, -.002), .0885, .024, 8, m='v' if worker else 't'); fq(k, [(-.016, .552, .089), (.016, .552, .089), (.016, .568, .089), (-.016, .568, .089)], (0, 0, 1), CREAM)
def arm4(k, s, **kw): H = arm(k, s, HID4, 'v', SKN4, **kw); E = kw.get('E') or ((s * .03, -.095, .0) if kw.get('bend', True) else (s * .022, -.085, .006)); two(k, [(s * .035, -.02, -.02), (E[0] + s * .02, E[1], E[2] - .02), (E[0] + s * .012, E[1] - .045, E[2] - .05), (s * .04, -.06, -.06)], [(0, 1, 2, 3)], 0xb3854f); return H
def shield4(k, H, r=.14):
    """Lederschild mit Rautenfeld und drei Federn"""
    with k.at((-.035, H[1] + .015, H[2] + .035), -.45):
        k.cyl(HIDE2, (0, 0, -.014), r * 1.1, .02, 10, 1, (PI / 2, 0, 0)); k.cyl(T, (0, 0, .004), r * .97, .01, 10, 1, (PI / 2, 0, 0), m='t'); rhomb(k, (0, 0, .0155), r * .62, r * .62, CREAM); rhomb(k, (0, 0, .0175), r * .4, r * .4, T, m='t'); rhomb(k, (0, 0, .0195), r * .18, r * .18, RED)
        [feather(k, (x, -r * .88, .006), .1, CREAM, 0x3a2a22, .017, (PI + .12, 0, x * 3.)) for x in (-.07, 0, .07)]
def hatchet(k, H):
    with k.at(H, 0, 1, .55): k.rod(WOOD2, (0, -.09, 0), (0, .3, 0), .013, 5); plate(k, [(-.045, .24), (-.04, .285), (.07, .315), (.12, .275), (.1, .205), (.03, .225)], .026, STONE3); k.box(HIDE2, (0, .235, .0), (.034, .05, .036), b=0); k.cyl(T, (0, .06, 0), .0175, .05, 5, m='t'); feather(k, (0, .22, -.02), .09, CREAM, 0x3a2a22, .016, (PI - .3, PI / 2, 0))
def u_worker_f4(k): body4(k, worker=True); feather(k, (-.03, .545, -.094), .16, CREAM, 0x3a2a22, .02, (-.5, 0, .25)); k.box(HIDE2, (.11, .15, .0), (.045, .075, .09), b=0); legs(k, 0x9a7044, HIDE2); arms(k, lambda k: arm4(k, 1, bend=False), lambda k: arm4(k, -1, bend=False))
def u_spear_f4(k):
    body4(k); [feather(k, (q * .028, .545, -.094), .17, CREAM, 0x3a2a22, .021, (-.45, 0, -q * .22)) for q in (1, -1)]; legs(k, 0x9a7044, HIDE2)
    def R(k): H = arm4(k, 1); spearw(k, H, .92, -.22, STONE3, big=1.2); t = H[1] + .62; k.cyl(T, (H[0], t - .02, H[2] + .084), .021, .06, 5, m='t'); [feather(k, (H[0], t, H[2] + .08), .11, CREAM, 0x3a2a22, .018, (PI - .25, a, 0)) for a in (.6, -1.2)]
    arms(k, R, lambda k: shield4(k, arm4(k, -1)))
def u_archer_f4(k): body4(k, False); feather(k, (.0, .545, -.096), .18, CREAM, RED, .022, (-.4, 0, 0)); quiver(k, 4); strap(k, 1, HIDE2, .022, o=.004); legs(k, 0x9a7044, HIDE2); arms(k, lambda k: bowR(k, HID4, 'v', SKN4), lambda k: bowL(k, HID4, 'v', SKN4, .25, 0x8a5a32, True, T))
def u_sword_f4(k): body4(k, w=1.05); [feather(k, (x, .545, -.094 + abs(x) * .2), l + .02, CREAM, 0x3a2a22, .021, (-.5, 0, -x * 9)) for x, l in ((-.045, .13), (0, .17), (.045, .13))]; legs(k, 0x9a7044, HIDE2); arms(k, lambda k: hatchet(k, arm4(k, 1)), lambda k: shield4(k, arm4(k, -1), .155), w=1.03)
def paint(k, w=1., c=0x3a3550, c2=RED):
    """Körperbemalung: schlichte Winkel auf Brust und Rücken, Strich über den Wangen"""
    for q in (1, -1):
        for y in (.3, .335):
            for s in (1, -1): fq(k, [(s * .006, y - .03, q * .079 * w), (s * .07, y + .01, q * .0585 * w), (s * .07, y + .024, q * .0585 * w), (s * .006, y - .016, q * .079 * w)], (s * .2, 0, q), c, jit=0)
    [fq(k, [(s * .02, .497, .0805), (s * .058, .503, .062), (s * .058, .512, .062), (s * .02, .506, .0805)], (s * .3, 0, 1), c2, jit=0) for s in (1, -1)]
F5 = [RED, GOLD, 0x5f9440, TEAL]
def body5(k, sash=1, w=1., crown_=True):
    """Grünstrom: Baumwolltuch um Hüfte und Schulter in Spielerfarbe, Bemalung, Federkranz"""
    k.cyl(T, (0, .1, 0), .134 * w, .14, 9, .76, m='t', sq=.84); k.cyl(CREAM, (0, .105, 0), .1345 * w, .02, 9, .985, sq=.84); k.cyl(STRAW2, (0, .222, 0), .104 * w, .03, 8, sq=.8); k.cyl(SKN5, (0, .245, 0), .098 * w, .17, 8, .95, sq=.76); k.cyl(SKN5, (0, .414, 0), .1 * w, .028, 8, .5, sq=.76); two(k, [(-.045, .215, .088), (.045, .215, .088), (.036, .085, .118), (0, .06, .121), (-.036, .085, .118)], [(0, 1, 2, 3, 4)], T, 't'); rhomb(k, (0, .125, .118), .02, .03, CREAM)
    sash and strap(k, sash, T, .05, m='t', f=w, o=.002); paint(k, w); k.cyl(BONE, (0, .4, .0), .078, .016, 8, .9); [k.cone(c, (x, .378, .078 - abs(x) * .3), .01, .025, 4, (PI, 0, 0)) for x, c in ((-.03, BONE), (0, JADE), (.03, BONE))]; face(k, SKN5)
    if crown_: crown(k, .548, F5, 10, .15, .086, T, 't')
def arm5(k, s, **kw): H = arm(k, s, SKN5, 'v', SKN5, **kw); E = kw.get('E') or ((s * .03, -.095, .0) if kw.get('bend', True) else (s * .022, -.085, .006)); a = Vector((0, .012, 0)); e = Vector(E); k.rod(T, a + (e - a) * .42, a + (e - a) * .68, .0425, 5, m='t'); return H
def shield5(k, H, w=.2, h=.27):
    """Flechtschild: Korbgeflecht mit Feldern in Spielerfarbe"""
    with k.at((-.035, H[1] + .015, H[2] + .035), -.45):
        f = lambda i, j, o=0: ((i / 4 - .5) * w * (1 - .16 * (2 * j / 5 - 1) ** 2), (j / 5 - .5) * h * (1 - .12 * (i / 2 - 1) ** 2), .02 - 1.6 * ((i / 4 - .5) * w) ** 2 + o)
        for i in range(4):
            for j in range(5): t = (i in (1, 2)) == (j % 2 == 0); q = [f(i, j), f(i + 1, j), f(i + 1, j + 1), f(i, j + 1)]; fq(k, q, (0, 0, 1), T if t else mix(STRAW, STRAW2, (i + j) % 2), 't' if t else 'v', jit=.02)
        O = [f(0, 0, -.004), f(2, 0, -.004), f(4, 0, -.004), f(4, 2.5, -.004), f(4, 5, -.004), f(2, 5, -.004), f(0, 5, -.004), f(0, 2.5, -.004)]; fq(k, O, (0, 0, -1), STRAW2); [k.rod(WOOD2, O[i], O[(i + 1) % 8], .0115, 3) for i in range(8)]
def wspear(k, H, L=.86):
    """Hartholzspeer mit geschnitzten Widerhaken"""
    a, t = .1, H[1] - .2 + L; z = H[2] + (t) * a; k.rod(WOOD2, (H[0], H[1] - .2, H[2] - .02), (H[0], t, z), .012, 4); k.cone(0x4a2c1c, (H[0], t - .01, z), .024, .17, 4, (a, 0, 0)); [two(k, [(H[0], t + y, z + y * a), (H[0] + q * .035, t + y - .035, z + y * a), (H[0], t + y + .02, z + y * a)], [(0, 1, 2)], 0x4a2c1c) for y in (.02, .07) for q in (1, -1)]; k.cyl(T, (H[0], t - .07, z - .007), .019, .05, 5, m='t'); k.cyl(RED, (H[0], t - .022, z - .002), .02, .018, 5)
def club5(k, H):
    with k.at(H, 0, 1, .55): plate(k, [(-.014, -.09), (.014, -.09), (.019, .1), (.052, .24), (.044, .34), (0, .37), (-.044, .34), (-.052, .24), (-.019, .1)], .026, 0x5a3420); [fq(k, [(q * .0135, y - .012, 0), (q * .0135, y, .04), (q * .0135, y + .012, 0), (q * .0135, y, -.04)], (q, 0, 0), CREAM, jit=0) for q in (1, -1) for y in (.23, .28)]; k.cyl(T, (0, .05, 0), .021, .045, 5, m='t')
LEG5 = (SKN5, 0x8f5a38)
def u_worker_f5(k): body5(k, 1, crown_=False); k.cyl(T, (0, .55, -.004), .092, .03, 8, m='t'); [feather(k, (.06 * q, .545, -.078), .12, c, 0x2a2420, .017, (-.4, 0, -q * .4)) for q, c in ((1, RED), (-1, 0x5f9440))]; k.cyl(STRAW2, (0, .22, -.125), .06, .15, 7, 1.3); k.cyl(WOOD2, (0, .36, -.125), .084, .018, 7); [k.ball(c, (x, .38, -.125 + z), .032, 0) for x, z, c in ((-.03, .0, 0x7fae4a), (.03, .02, 0xd98a2e), (.0, -.035, 0x7fae4a))]; legs(k, *LEG5); arms(k, lambda k: arm5(k, 1, bend=False), lambda k: arm5(k, -1, bend=False))
def u_spear_f5(k): body5(k); legs(k, *LEG5); arms(k, lambda k: wspear(k, arm5(k, 1)), lambda k: shield5(k, arm5(k, -1)))
def u_archer_f5(k): body5(k, 0); strap(k, 1, STRAW2, .022); quiver(k, 5); legs(k, *LEG5); arms(k, lambda k: (bowR(k, SKN5, 'v', SKN5), k.rod(T, (.028, -.03, -.008), (.042, -.055, -.011), .043, 5, m='t')), lambda k: bowL(k, SKN5, 'v', SKN5, .33, 0x6a4024, False, RED))
def u_sword_f5(k): body5(k, w=1.07); legs(k, *LEG5); arms(k, lambda k: club5(k, arm5(k, 1, w=1.08)), lambda k: shield5(k, arm5(k, -1, w=1.08), .22, .25), w=1.05)
QU, QU2 = 0xf0e4c4, 0xd9c79a
def ears(k, c=GOLD): [k.cyl(c, (s * .078, .5, .012), .02, .014, 6, 1, (0, 0, -s * PI / 2)) for s in (1, -1)]
def body6(k, w=1., armor=True, collar=True):
    """Jadehöh: gesteppter Baumwollpanzer, Rock und Schurz in Spielerfarbe, Kragen aus Jade und Gold"""
    k.cyl(T, (0, .105, 0), .132 * w, .135, 8, .76, m='t', sq=.82); k.cyl(GOLD, (0, .105, 0), .1335 * w, .018, 8, .985, sq=.82)
    with k.at((0, 0, 0), 0, (w, 1, .8 * w)):
        if armor: rev(k, [(.098, .205), (.109, .24), (.1, .272), (.11, .308), (.102, .345), (.05, .437)], QU, 10, QU2)
        else: rev(k, [(.106, .215), (.1, .25), (.096, .4), (.05, .437)], QU, 8)
        k.cyl(RED if armor else T, (0, .21, 0), .109, .03, 10, m='v' if armor else 't'); collar and (rev(k, [(.124, .335), (.123, .353)], GOLD, 10), rev(k, [(.122, .353), (.115, .39), (.052, .444)], JADE, 10, tint(JADE, .82)))
    two(k, [(-.045, .215, .094 * w), (.045, .215, .094 * w), (.045, .08, .124 * w), (-.045, .08, .124 * w)], [(0, 1, 2, 3)], T, 't'); steps_(k, (0, .085, .1265 * w), .08, .06, CREAM); k.box(JADE, (0, .212, .092 * w), (.034, .03, .014), b=0)
    face(k, SKN6); ears(k)
def helm6(k, n=7, r1=.26, rx=-.55, cols=None, base=OCH):
    """Federhelm: lederbezogene Kappe mit Goldreif, Stufenzier und Federfächer"""
    rev(k, [(.096, .55), (.098, .585), (.07, .628), (0, .648)], base, 8, tint(base, .78)); rev(k, [(.1, .546), (.101, .572)], GOLD, 8, p=(0, 0, -.002)); steps_(k, (0, .572, .097), .08, .05, GOLD); fan(k, (0, .575, -.05), .04, r1, n, 1.25, cols or [(T, 't'), (0x3f9a6a, 'v')], rx, .032)
def arm6(k, s, armor=True, **kw): H = arm(k, s, QU if armor else SKN6, 'v', SKN6, **kw); G = Vector(H); E = Vector(kw.get('E') or ((s * .03, -.095, .0) if kw.get('bend', True) else (s * .022, -.085, .006))); k.rod(GOLD, E + (G - E) * .55, E + (G - E) * .8, .035 * kw.get('w', 1), 5); return H
def shield6(k, H, r=.145):
    """Rundschild mit Stufenmuster und Federsaum"""
    with k.at((-.035, H[1] + .015, H[2] + .035), -.45):
        k.cyl(GOLD, (0, 0, -.014), r * 1.09, .02, 10, 1, (PI / 2, 0, 0)); k.cyl(T, (0, 0, .004), r * .97, .01, 10, 1, (PI / 2, 0, 0), m='t'); [steps_(k, (0, u * .012, .0155), r * 1.25, r * .62, CREAM, 3, u) for u in (1, -1)]; k.cone(JADE, (0, 0, .015), .032, .02, 6, (PI / 2, 0, 0))
        for i in range(5): a = PI + (i - 2) * .32; d = (math.sin(a), math.cos(a)); t = (d[1], -d[0]); g = lambda R, o: (d[0] * R + t[0] * o, d[1] * R + t[1] * o, -.004); two(k, [g(r * 1.05, -.016), g(r * 1.5, -.018), g(r * 1.68, 0), g(r * 1.5, .018), g(r * 1.05, .016)], [(0, 1, 2, 3, 4)], *((0x3f9a6a,) if i % 2 else (T, 't')))
def blade6(k, H, L=.36, s=1.):
    """Klingenkeule: flaches Holzblatt mit eingesetzten Steinschneiden"""
    with k.at(H, 0, s, .55):
        k.rod(0x8a5c38, (0, -.08, 0), (0, .07, 0), .014, 5); plate(k, [(-.02, .05), (.02, .05), (.04, .1), (.042, L), (.02, L + .03), (-.02, L + .03), (-.042, L), (-.04, .1)], .022, 0x9a6a3c); n = 5
        for q in (1, -1): y = lambda i: .1 + (L - .1) * i / n; [two(k, [(0, y(i) + .004, q * .038), (0, y(i) + .012, q * .068), (0, y(i + 1) - .012, q * .068), (0, y(i + 1) - .004, q * .038)], [(0, 1, 2, 3)], mix(OBSI, 0x6a7a8c, (i % 2) * .5)) for i in range(n)]
        [steps_(k, (q * .0125, .17, 0), .05, .1, CREAM, 3, 1, q * PI / 2) for q in (1, -1)]; k.cyl(T, (0, -.02, 0), .02, .04, 5, m='t'); k.ball(GOLD, (0, -.085, 0), .02, 0)
LEG6 = (SKN6, 0xc9a24f)
def u_worker_f6(k): body6(k, armor=False, collar=False); rev(k, [(.096, .555), (.102, .585), (.07, .63), (0, .642)], T, 8, m='t'); rev(k, [(.101, .546), (.1015, .568)], CREAM, 8); k.box(JADE, (0, .56, .096), (.026, .026, .012), b=0); k.ball(T, (0, .61, -.075), (.045, .04, .04), 0, 0, (0, 0, 0), m='t'); rev(k, [(.125, .37), (.1, .405), (.055, .436)], T, 8, m='t'); k.cyl(JADE, (0, .405, 0), .076, .018, 8, .9); strap(k, 1, RED, .026, o=.003); k.box(HIDE2, (-.11, .15, 0), (.045, .07, .09), b=0); legs(k, *LEG6); arms(k, lambda k: arm6(k, 1, False, bend=False), lambda k: arm6(k, -1, False, bend=False))
def u_spear_f6(k):
    body6(k); helm6(k, 5, .22, -.5); legs(k, *LEG6)
    def R(k):
        H = arm6(k, 1); a = .1; y0, t = H[1] - .22, H[1] + .58; z = H[2] + t * a; k.rod(0x8a5c38, (H[0], y0, H[2] - .02), (H[0], t, z), .0125, 5)
        with k.at((H[0], t, z), 0, 1, a): plate(k, [(-.014, -.03), (.014, -.03), (.035, .03), (.03, .12), (0, .19), (-.03, .12), (-.035, .03)], .018, OBSI); k.box(JADE, (0, -.05, 0), (.034, .026, .034), b=0); k.cyl(T, (0, -.11, 0), .026, .06, 6, .7, m='t'); [two(k, [(0, -.06, q * .012), (0, -.13, q * .06), (0, -.15, q * .03)], [(0, 1, 2)], 0x3f9a6a) for q in (1, -1)]
    arms(k, R, lambda k: shield6(k, arm6(k, -1)))
def u_archer_f6(k): body6(k); k.cyl(T, (0, .548, -.002), .096, .032, 8, m='t'); steps_(k, (0, .575, .096), .07, .05, GOLD); fan(k, (0, .55, -.07), .03, .2, 3, .5, [(0x3f9a6a, 'v'), (T, 't')], -.6, .03); quiver(k, 4); legs(k, *LEG6); arms(k, lambda k: bowR(k, QU, 'v', SKN6), lambda k: bowL(k, QU, 'v', SKN6, .29, 0x8a5c38, True, GOLD))
def u_sword_f6(k): body6(k, 1.06); helm6(k, 7, .26); legs(k, *LEG6); arms(k, lambda k: blade6(k, arm6(k, 1, w=1.05)), lambda k: shield6(k, arm6(k, -1, w=1.05)), w=1.04)
# ---------- Besondere Einheiten der Völker ----------
def u_f5(k):                                                            # Blasrohrjäger
    body5(k, 0, crown_=False); crown(k, .545, [0x5f9440, T and (T, 't'), GOLD], 10, .16, .086, STRAW2); cape(k, T, 't', .22, .1, .42, 1.3, -.05); strap(k, -1, T, .04, m='t', back=False)
    k.cyl(HID5, (-.115, .14, .03), .03, .13, 6, 1.1, (.1, 0, .15)); k.cyl(T, (-.126, .22, .04), .035, .025, 6, 1, (.1, 0, .15), m='t'); [k.rod(WOOD, (-.135 + x, .26, .05 + z), (-.145 + x * 1.4, .33, .058 + z * 1.4), .005, 3) for x, z in ((.012, 0), (-.008, .012), (-.006, -.012))]; [k.ball(CREAM, (-.145 + x * 1.4, .33, .058 + z * 1.4), .011, 0) for x, z in ((.012, 0), (-.008, .012), (-.006, -.012))]; legs(k, *LEG5)
    def R(k): arm(k, 1, SKN5, 'v', SKN5, E=(.035, -.03, .075), H=(-.075, .072, .155)); x, y = -.105, .088; k.rod(0xb98a4a, (x, y, .085), (x, y, .86), .0155, 6, .9); k.cyl(DARK, (x, y, .08), .022, .04, 6, 1, (PI / 2, 0, 0)); [k.cyl(c, (x, y, z), .0195, w, 6, 1, (PI / 2, 0, 0), m=m) for z, w, c, m in ((.3, .03, T, 't'), (.42, .016, RED, 'v'), (.6, .03, T, 't'), (.81, .025, DARK, 'v'))]; fq(k, [(x + math.cos(a) * .009, y + math.sin(a) * .009, .861) for a in [i / 5 * TAU for i in range(5)]], (0, 0, 1), 0x15100c, jit=0); feather(k, (x, y - .01, .61), .08, GOLD, RED, .014, (PI, PI / 2, 0))
    arms(k, R, lambda k: arm(k, -1, SKN5, 'v', SKN5, E=(-.02, -.02, .11), H=(.1, .068, .235)))
def banner6(k):                                                         # Rückenbanner der Jadeläufer: nur vereinzelt (k_rf_6)
    with k.at((0, .2, -.105), 0, 1, -.24):                              # Rückenbanner, leicht nach hinten geneigt
        k.rod(0x8a5c38, (0, 0, 0), (0, .86, 0), .013, 5); k.rod(GOLD, (-.15, .8, .012), (.15, .8, .012), .012, 4); two(k, [(-.135, .8, .014), (.135, .8, .014), (.135, .52, .014), (.065, .52, .014), (.065, .46, .014), (-.065, .46, .014), (-.065, .52, .014), (-.135, .52, .014)], [(0, 7, 2, 1), (6, 5, 4, 3)], T, 't'); steps_(k, (0, .58, .019), .15, .12, GOLD); steps_(k, (0, .58, .009), .15, .12, GOLD, ry=PI); [k.cone(c, (x, y, .012), .017, .08, 4) for x, y, c in ((-.15, .8, JADE), (0, .85, GOLD), (.15, .8, JADE))]
def u_f6(k):                                                            # Jadeläufer
    body6(k, 1.08); rev(k, [(.096, .55), (.1, .59), (.075, .635), (0, .655)], JADE, 8, tint(JADE, .8)); rev(k, [(.1, .546), (.102, .574)], GOLD, 8, p=(0, 0, -.002)); steps_(k, (0, .574, .1), .09, .07, GOLD); k.box(GOLD, (0, .44, .082), (.07, .022, .02), b=0)
    fan(k, (0, .57, -.045), .05, .36, 9, 1.35, [(T, 't'), (0x2f8f5f, 'v')], -.3, .038); fan(k, (0, .575, -.03), .04, .2, 6, 1.1, [(RED, 'v'), (GOLD, 'v')], -.24, .026)
    [k.ball(JADE, (q * SX * 1.14, .41, 0), (.056, .036, .062), 0, 0, (0, 0, 0)) for q in (1, -1)]; legs(k, GOLD, 0xc9a24f); arms(k, lambda k: blade6(k, arm6(k, 1, w=1.08), .4, 1.08), lambda k: shield6(k, arm6(k, -1, w=1.08), .155), w=1.06)
def pinto(k, A=0x8a5232, B=0xeee6d6, mane=0x2a1d16):
    """Geschecktes Pferd, gleiche Maße und Teile wie steed"""
    for i, (x, z) in enumerate(((.075, .19), (-.075, .19), (.075, -.19), (-.075, -.19))):
        with k.part(f'leg{i}', (x, .36, z)): k.rod(A, (0, .03, 0), (0, -.17, 0), .05, 5, .66, jit=.02); k.rod(B, (0, -.16, 0), (0, -.32, 0), .032, 5, .9, jit=.02); k.cyl(mane, (0, -.36, .004), .042, .05, 5, .8, jit=.02)
    S, n = [(.47, -.3, .05, .07), (.46, -.24, .115, .12), (.445, -.11, .116, .12), (.445, .03, .113, .119), (.46, .18, .112, .128), (.5, .29, .05, .07)], 8; g = lambda j, i: (math.cos(i / n * TAU) * S[j][2], S[j][0] + math.sin(i / n * TAU) * S[j][3], S[j][1]); W = {(0, 1), (0, 2), (0, 5), (1, 1), (1, 2), (1, 4), (2, 0), (2, 7), (2, 6), (2, 5), (3, 0), (3, 3), (3, 4), (3, 5), (4, 3), (4, 2), (1, 6), (4, 7)}
    for j in range(5):
        for i in range(n): k.add([g(j, i), g(j, i + 1), g(j + 1, i + 1), g(j + 1, i)], [(0, 1, 2, 3)], B if (j, i) in W else A, jit=.03)
    for j, q in ((0, -1), (5, 1)): fq(k, [g(j, i) for i in range(n)], (0, 0, q), A)
    k.rod(B, (0, .5, .2), (0, .6, .28), .085, 6, .85); k.rod(A, (0, .6, .28), (0, .7, .36), .072, 6, .83); k.rod(A, (0, .735, .33), (0, .655, .52), .062, 6, .66); k.beam(B, (0, .772, .37), (0, .703, .51), .034, .018, 0); [k.cone(A, (q * .035, .765, .33), .022, .06, 4) for q in (1, -1)]
    two(k, [(0, .5, .12), (0, .62, .17), (0, .8, .31), (0, .79, .38), (0, .7, .32), (0, .56, .2)], [(0, 1, 2, 3, 4, 5)], mane); k.tube(mane, [(0, .53, -.28), (0, .46, -.37), (0, .2, -.36)], [.035, .042, .014], 4); [fq(k, [(q * .0615, .722 + b * .011, .385 + a * .013) for a, b in ((-1, 0), (0, 1), (1, 0), (0, -1))], (q, 0, 0), 0x1c1512, jit=0) for q in (1, -1)]
def u_f4(k):                                                            # Grasreiter
    pinto(k); wrap_(k, [(-.19, .112), (.0, .122), (.14, .12)], .31); [k.add([(s * .151, .345, -.19), (s * .161, .345, .0), (s * .159, .345, .14), (s * .158, .365, .14), (s * .16, .365, .0), (s * .15, .365, -.19)], [(1, 0, 5, 4), (2, 1, 4, 3)] if s > 0 else [(0, 1, 4, 5), (1, 2, 3, 4)], CREAM) for s in (1, -1)]
    [two(k, [(s * (.155 + .002 * 0), .312, z), (s * .155, .312, z + .04), (s * .16, .265, z + .02)], [(0, 1, 2)], CREAM) for s in (1, -1) for z in (-.16, -.05, .06)]; feather(k, (0, .8, .33), .11, CREAM, 0x3a2a22, .018, (-.9, 0, 0))
    with k.at((0, SY, SZ_)): body4(k, False, ride=True); [feather(k, (q * .028, .545, -.094), .18, CREAM, RED if q > 0 else 0x3a2a22, .021, (-.5, 0, -q * .22)) for q in (1, -1)]; quiver(k, 3); rlegs(k, 0x9a7044, HIDE2)
    arms(k, lambda k: bowR(k, HID4, 'v', SKN4), lambda k: bowL(k, HID4, 'v', SKN4, .24, 0x8a5a32, True), SY, SZ_)
def rlegs(k, leg_, boot):
    """Sitzende Reiterbeine (fest am Pferd)"""
    [(k.rod(leg_, (s * .06, .21, .02), (s * .155, .14, .09), .045, 5, .9), k.rod(boot, (s * .155, .15, .09), (s * .16, -.01, .05), .036, 5, .9), k.box(boot, (s * .16, -.045, .07), (.05, .045, .11), b=0)) for s in (1, -1)]
def u_drag(k):                                                          # Dragoner
    steed(k, 0x4a3022, 0x1c1512, 'saddle'); [k.add([(s * .151, .335, -.17), (s * .161, .335, .12), (s * .16, .36, .12), (s * .15, .36, -.17)], [(1, 0, 3, 2) if s > 0 else (0, 1, 2, 3)], GOLD) for s in (1, -1)]; k.cyl(LEA2, (0, .68, .375), .078, .02, 6, 1, (.6, 0, 0)); k.rod(T, (0, .555, -.17), (0, .555, -.25), .05, 6, m='t')
    with k.at((0, SY, SZ_)):
        torso(k, robe=False, belt=CREAM, trim=GOLD); k.box(CREAM, (0, .24, .071), (.07, .17, .012), b=0); buttons(k, .026, .265, 3, .0785); strap(k, 1, CREAM, .03); head(k, SK, 0x3a2418, hairs=False); rev(k, [(.1, .53), (.1, .575), (.07, .63), (0, .645)], BRONZE, 8); k.cyl(OBSI, (0, .525, -.003), .105, .026, 8); k.box(BRONZE, (0, .535, .1), (.1, .014, .05), (.3, 0, 0), b=0); plate(k, [(.07, .62), (.05, .69), (-.06, .7), (-.1, .62), (0, .6)], .022, BRONZE); k.tube(0x2a1d16, [(0, .69, -.03), (0, .7, -.12), (0, .58, -.19), (0, .42, -.17)], [.03, .045, .04, .012], 5); saber(k, (-.135, .17, -.06), 1.); rlegs(k, CREAM, 0x2f2a28)
    arms(k, lambda k: gunR(k, lambda k, p: musket(k, p, .4, .017, butt=.9), fist=CREAM), lambda k: gunL(k, fist=CREAM, z=.22), SY, SZ_)
def u_f7(k):                                                            # Enterschütze der Sturmküste
    torso(k, robe=True, belt=LEA2, w=1.06); k.cyl(T, (0, .035, 0), .172, .06, 8, .93, m='t', sq=.82); k.box(CREAM, (0, .235, .076), (.07, .185, .012), b=0); k.box(CREAM, (0, .045, .135), (.05, .17, .012), (-.2, 0, 0), b=0); [k.box(GOLD, (q * .05, .06, .131), (.014, .33, .014), (-.14, 0, 0), b=0) for q in (1, -1)]; k.box(RED, (0, .215, .083), (.13, .035, .02), b=0); k.box(GOLD, (0, .215, .094), (.036, .032, .01), b=0); rev(k, [(.118, .39), (.098, .435)], GOLD, 8)
    head(k, SK2, 0x6b4226, 0x6b4226); k.rod(0x6b4226, (0, .5, -.085), (0, .36, -.12), .028, 5, .5); k.cyl(T, (0, .415, -.112), .034, .022, 5, m='t'); tricorn(k, .56, OBSI, GOLD, .165); feather(k, (-.09, .6, -.03), .15, T, CREAM, .028, (-.6, 0, .4), 't'); saber(k, (-.145, .17, -.02), 1.05); k.box(LEA, (.12, .14, -.01), (.045, .08, .1), b=0); bootlegs(k, 0x6a5a48, 0x3a2a20, LEA)
    def cuff(k, E, H): a = Vector(E) + (Vector(H) - Vector(E)) * .35; b = Vector(E) + (Vector(H) - Vector(E)) * .6; k.rod(GOLD, a, b, .042, 5, 1.1)
    arms(k, lambda k: (gunR(k, lambda k, p: musket(k, p, .54, .019)), cuff(k, (.05, -.07, .025), (-.03, .015, .105))), lambda k: (gunL(k), cuff(k, (.01, -.05, .115), (.165, .015, .25))), w=1.04)
# ---------- Tiere ----------
def body_(k, S, col, n=8, caps=True):
    """Tierleib aus Querschnitten [(y, z, rx, ry), …]; col(j, i) → Farbe, i = 0 liegt bei +x, n/4 oben. Gibt die Oberfläche als Funktion f(Winkel, j, Abstand) zurück"""
    g = lambda j, a, o=0: (math.cos(a) * (S[j][2] + o), S[j][0] + math.sin(a) * (S[j][3] + o), S[j][1])
    for j in range(len(S) - 1):
        for i in range(n): a, b = (i - .5) / n * TAU, (i + .5) / n * TAU; k.add([g(j, a), g(j, b), g(j + 1, b), g(j + 1, a)], [(0, 1, 2, 3)], col(j, i), jit=.04)
    if caps: [fq(k, [g(j, (i - .5) / n * TAU) for i in range(n)], (0, 0, q), col(min(j, len(S) - 2), 0)) for j, q in ((0, -1), (len(S) - 1, 1))]
    def f(a, u, o=0): j = min(int(u), len(S) - 2); t = u - j; p, q = g(j, a, o), g(j + 1, a, o); return tuple(p[m] + (q[m] - p[m]) * t for m in range(3))
    return f
def paws(k, P, y, up, lo, foot, r=.036, r2=.024, fl=.045, w=.052, knee=.5):
    for i, (x, z) in enumerate(P):
        with k.part(f'leg{i}', (x, y, z)): k.rod(up, (0, .03, 0), (0, -y * knee, -.012), r, 5, .72, jit=.02); k.rod(lo, (0, -y * knee + .01, -.012), (0, -y + fl * .55, -.004), r2, 5, .85, jit=.02); k.add([(q * w * f, -y + h, z) for h, f, a, b in ((0, .5, -.5, .85), (fl * .85, .46, -.5, .42)) for q, z in ((-1, a * w), (1, a * w), (1, b * w + .008), (-1, b * w + .008))], [(0, 1, 2, 3), (4, 7, 6, 5), (3, 2, 6, 7), (1, 0, 4, 5), (2, 1, 5, 6), (0, 3, 7, 4)], foot, jit=.02)
def u_wolf(k):
    k.ao = .16; C, D, L = 0x7d828a, 0x565b64, 0xb9b7b0; paws(k, ((.055, .16), (-.055, .16), (.055, -.17), (-.055, -.17)), .21, C, L, L)
    S = [(.275, -.25, .035, .045), (.275, -.21, .07, .08), (.265, -.08, .066, .078), (.28, .04, .078, .098), (.3, .14, .085, .108), (.33, .21, .055, .07)]; f = body_(k, S, lambda j, i: D if i in (1, 2, 3) else L if i in (5, 6, 7) else C)
    for a, u, l in ((PI / 2, 4.3, .12), (PI / 2, 3.4, .11), (PI / 2 + .75, 4.1, .1), (PI / 2 - .75, 4.1, .1)): p = f(a, u, -.022); k.cone(tint(D, 1.12), p, .05, l, 4, (-1.28, 0, (a - PI / 2) * .5), ph=PI / 4)   # Nackenfell
    k.tube(D, [(0, .29, -.23), (0, .25, -.33), (0, .17, -.42)], [.026, .044, .014], 5); k.cone(L, (0, .19, -.4), .022, .09, 5, (-2.5, 0, 0)); k.rod(C, (0, .31, .17), (0, .37, .25), .066, 6, .85)
    with k.part('head', (0, .37, .24)):
        body_(k, [(.01, -.03, .05, .055), (.025, .02, .066, .06), (.015, .07, .05, .046), (-.005, .1, .03, .028), (-.012, .165, .02, .018)], lambda j, i: (D if i in (1, 2, 3) else L if i in (5, 6, 7) else C), 8); k.ball(0x1c1512, (0, .0, .17), .0135, 0)
        for q in (1, -1): k.cone(D, (q * .038, .065, .005), .026, .075, 4, (-.12, 0, -q * .16)); k.cone(L, (q * .06, -.005, .015), .028, .06, 4, (PI - .7, 0, q * .5)); fq(k, [(q * .0395, .031, .071), (q * .052, .042, .058), (q * .041, .046, .069)], (q * .7, .2, 1), 0xf2c83a, 'g')
def u_puma(k):
    k.ao = .16; C, D, L, R_ = 0xd29a4c, 0xb57c38, 0xf0dfba, 0x3c2a1c; paws(k, ((.055, .16), (-.055, .16), (.055, -.17), (-.055, -.17)), .21, C, C, L, .038, .026)
    S = [(.275, -.25, .04, .05), (.285, -.2, .074, .084), (.265, -.07, .066, .074), (.272, .05, .07, .08), (.292, .14, .078, .092), (.31, .21, .05, .06)]; f = body_(k, S, lambda j, i: D if i == 2 else L if i == 6 else C)
    for i in range(26):                                                 # Rosetten: dunkle Flecken mit hellerem Kern
        a = PI / 2 + (-1.35 + 2.7 * ((i * .382) % 1)); u = .55 + 4.1 * i / 25; h = .07 + .015 * (i % 3); w = .17 if i % 2 else .22; P = [f(a - w, u, .0035), f(a, u + h * 2.6, .0035), f(a + w, u, .0035), f(a, u - h * 2.6, .0035)]; o = (math.cos(a), math.sin(a), 0); fq(k, P, o, R_, jit=0)
        if i % 2 == 0: M = [sum(p[m] for p in P) / 4 for m in range(3)]; fq(k, [tuple(M[m] + (p[m] - M[m]) * .45 + o[m] * .003 for m in range(3)) for p in P], o, 0xa9702f, jit=0)
    k.tube(C, [(0, .3, -.23), (0, .23, -.33), (0, .17, -.42), (0, .2, -.51)], [.022, .02, .019, .02], 5); [k.cyl(R_, (0, y, z), .0225, .02, 5, 1, (a, 0, 0)) for y, z, a in ((.2, -.37, -2.1), (.175, -.425, -1.4), (.195, -.49, -1.2))]; k.rod(C, (0, .31, .17), (0, .36, .25), .058, 6, .9)
    with k.part('head', (0, .37, .24)):
        body_(k, [(.005, -.03, .048, .05), (.018, .02, .066, .06), (.012, .065, .052, .046), (-.006, .1, .032, .028), (-.01, .122, .02, .016)], lambda j, i: (D if i == 2 else L if i in (5, 6, 7) and j > 0 else C), 8); k.add([(-.012, .006, .124), (.012, .006, .124), (0, -.008, .128)], [(0, 2, 1)], 0x7a3a34)
        for q in (1, -1): k.blob(C, (q * .05, .07, .0), (.024, .028, .014), 0, 0); k.ball(R_, (q * .053, .075, -.008), .017, 0); fq(k, [(q * .036, .03, .0735), (q * .05, .036, .063), (q * .04, .045, .069)], (q * .7, .2, 1), 0x9fd04a, 'g'); fq(k, [(q * .02, .02, .082), (q * .03, .0, .094), (q * .022, -.002, .1)], (q, .3, .8), R_, jit=0); fq(k, [(q * .02, .062, .058), (q * .032, .055, .06), (q * .026, .068, .044)], (q * .2, 1, .4), R_, jit=0)
def a_bison(k):
    k.ao = .28; C, D, M = 0x7a5232, 0x3f2c20, 0x5a3c28; paws(k, ((.12, .24), (-.12, .24), (.1, -.3), (-.1, -.3)), .27, M, D, 0x241a16, .07, .04, .075, .075, .5)
    C = 0x8c6240; S = [(.37, -.46, .06, .08), (.365, -.41, .13, .135), (.37, -.2, .155, .155), (.4, .02, .178, .2), (.425, .17, .19, .245), (.4, .32, .165, .2), (.37, .41, .1, .13)]; f = body_(k, S, lambda j, i: D if j >= 4 or (j == 3 and i in (5, 6, 7)) else M if j == 3 or i in (1, 2, 3) else C)
    for j, (z, y, w, h) in enumerate(((.13, .585, .125, .09), (.25, .54, .14, .095), (.02, .555, .1, .06))): k.blob(tint(D, 1.25 + .1 * j), (0, y, z), (w, h, .12), 1, .1)   # Buckelfell
    for q in (1, -1): [k.cone(D, (q * x, y, z), .06, l, 4, (PI - .1, 0, q * .15)) for x, y, z, l in ((.12, .29, .2, .15), (.1, .26, .31, .14))]
    k.tube(M, [(0, .42, -.44), (0, .34, -.52), (0, .23, -.51)], [.022, .014, .01], 4); k.ball(D, (0, .22, -.51), (.022, .045, .022), 0, 0, (0, 0, 0))
    with k.part('head', (0, .42, .38)):
        body_(k, [(.02, -.04, .1, .12), (.0, .04, .11, .125), (-.05, .13, .08, .085), (-.1, .2, .058, .05)], lambda j, i: D if j < 2 else tint(D, .85), 8); k.blob(tint(D, 1.35), (0, .1, .06), (.1, .06, .085), 1, .1); k.cone(D, (0, -.12, .11), .06, .15, 5, (PI - .15, 0, 0)); fq(k, [(-.03, -.09, .2035), (.03, -.09, .2035), (.02, -.065, .2035), (-.02, -.065, .2035)], (0, 0, 1), 0x15100e)
        for q in (1, -1): k.tube(BONE, [(q * .09, .06, .05), (q * .18, .06, .06), (q * .205, .16, .075)], [.032, .026, .006], 5); fq(k, [(q * .078, -.005, .12), (q * .092, .005, .1), (q * .082, .012, .112)], (q, .1, .7), 0x0e0a08, jit=0); k.blob(M, (q * .12, .015, .01), (.045, .018, .025), 0, 0)
def a_croc(k):                                                          # Kaiman, halb im Wasser
    C, D, L = 0x5f7a3e, 0x435a30, 0xc9c690; S = [(.0, -.3, .05, .045), (.005, -.22, .085, .065), (.015, -.02, .12, .085), (.01, .16, .095, .07), (.01, .25, .06, .052)]; body_(k, S, lambda j, i: D if i in (1, 2, 3) else L if i in (5, 6, 7) else C)
    for z, w, y in ((-.2, .05, .065), (-.11, .06, .085), (-.02, .06, .095), (.07, .055, .085), (.15, .045, .072)): [k.add([(x - .016, y - .022, z - .035), (x + .016, y - .022, z - .035), (x, y - .02, z + .035), (x, y + .028, z - .02)], [(0, 3, 1), (1, 3, 2), (2, 3, 0)], tint(D, .85)) for x in (w, 0, -w)]
    for q in (1, -1): [(k.rod(C, (q * .08, .0, z), (q * .17, -.045, z + d), .03, 5, .8), k.poly(D, [(q * .16, z + d - .02), (q * .235, z + d - .035), (q * .245, z + d + .01), (q * .225, z + d + .045), (q * .16, z + d + .025)][::q], .014, (0, -.055, 0))) for z, d in ((.12, .03), (-.17, -.03))]
    with k.part('head', (0, .015, .24)):
        V = lambda y, h, P: [(q * w, yy, z) for z, w in P for q in (1, -1) for yy in (y, y + h)]
        def jaw(y0, P, c, c2, e=0):                                     # Kieferplatte: P = [(z, halbe Breite, Höhe)]
            for i in range(len(P) - 1):
                (z0, w0, h0), (z1, w1, h1) = P[i], P[i + 1]; fq(k, [(-w0, y0 + h0, z0), (w0, y0 + h0, z0), (w1, y0 + h1, z1), (-w1, y0 + h1, z1)], (0, 1, 0), c); fq(k, [(-w0, y0, z0), (w0, y0, z0), (w1, y0, z1), (-w1, y0, z1)], (0, -1, 0), c2); [fq(k, [(q * w0, y0, z0), (q * w1, y0, z1), (q * w1, y0 + h1, z1), (q * w0, y0 + h0, z0)], (q, 0, .1), c) for q in (1, -1)]
            z, w, h = P[-1]; fq(k, [(-w, y0, z), (w, y0, z), (w, y0 + h, z), (-w, y0 + h, z)], (0, 0, 1), c)
        jaw(.0, [(-.03, .06, .05), (.05, .072, .062), (.1, .052, .045), (.25, .036, .03), (.3, .042, .042), (.335, .026, .03)], C, 0xb06a5a); jaw(-.04, [(-.02, .05, .03), (.06, .062, .03), (.12, .045, .024), (.3, .032, .022)], L, L)
        for q in (1, -1): k.ball(D, (q * .044, .068, .055), (.02, .02, .024), 0, 0, (0, 0, 0)); k.ball(0xf2d04a, (q * .05, .072, .068), .0105, 0, m='g'); k.ball(D, (q * .018, .044, .312), .012, 0); [k.cone(BONE, (q * (.045 - z * .07 + .008), .004, z), .007, .022, 3, (PI, 0, 0)) for z in (.12, .17, .22, .28)]
    with k.part('tail', (0, .0, -.28)):
        P = [(0, .05, .048), (-.14, .042, .042), (-.3, .028, .032), (-.46, .006, .016)]; W = [0, .012, .05, .085]
        for j in range(3): (z0, w0, h0), (z1, w1, h1) = P[j], P[j + 1]; x0, x1 = W[j], W[j + 1]; A = [(x0 + math.cos(a) * w0, math.sin(a) * h0, z0) for a in [i / 6 * TAU + .52 for i in range(6)]]; B = [(x1 + math.cos(a) * w1, math.sin(a) * h1, z1) for a in [i / 6 * TAU + .52 for i in range(6)]]; [fq(k, [A[i], A[(i + 1) % 6], B[(i + 1) % 6], B[i]], (math.cos(i / 6 * TAU + 1.04), math.sin(i / 6 * TAU + 1.04), 0), D if i in (0, 1) else L if i in (3, 4) else C) for i in range(6)]
        [k.add([(W[0] + x - .009, y - .02, z - .03), (W[0] + x + .009, y - .02, z - .03), (W[0] + x, y - .02, z + .03), (x, y + .045, z - .025)], [(0, 3, 1), (1, 3, 2), (2, 3, 0)], tint(D, .85)) for z, y, x in ((-.04, .05, .003), (-.12, .045, .011), (-.2, .04, .024), (-.28, .035, .044), (-.36, .025, .062))]
# ---------- Kleinkram ----------
def p_ball(k): k.ao = 0; k.ball(0x4c525c, (0, 0, 0), .09, 2, 0, jit=.05); k.cyl(0x6a727e, (0, -.006, 0), .0915, .012, 10)
def p_bomb(k): k.ao = 0; k.ball(0x3a3f47, (0, 0, 0), .07, 2, 0, jit=.05); k.cyl(BRONZE, (0, .058, 0), .026, .026, 7); k.tube(ROPE, [(0, .08, 0), (.012, .105, -.008), (.004, .125, -.026)], .008, 4); k.ball(0xffb04a, (.003, .132, -.032), .026, 0, .12, m='g'); k.ball(0xfff0b0, (.003, .134, -.034), .014, 0, m='g'); [k.ball(EMBER, p, .007, 0, m='g') for p in ((.03, .15, -.05), (-.025, .155, -.03), (.0, .165, -.065))]
def p_dart(k): k.ao = 0; k.rod(WOOD2, (0, 0, -.08), (0, 0, .11), .0055, 4, .35); k.cone(CREAM, (0, 0, -.06), .016, -.05, 6, (PI / 2, 0, 0)); lathe(k, [(0, -.11), (.016, -.1), (.013, -.072), (.005, -.05)], CREAM, 6); k.cyl(RED, (0, 0, -.052), .0085, .014, 5, 1, (PI / 2, 0, 0))
def ringw(k, p, r, w, n=12, c=0xe6f5f7, gap=0):
    """Heller Ring auf dem Wasser"""
    for i in range(n):
        if gap and i % gap == 0: continue
        a, b = i / n * TAU, (i + 1) / n * TAU; fq(k, [(p[0] + math.sin(a) * r, p[1], p[2] + math.cos(a) * r), (p[0] + math.sin(b) * r, p[1], p[2] + math.cos(b) * r), (p[0] + math.sin(b) * (r - w), p[1], p[2] + math.cos(b) * (r - w)), (p[0] + math.sin(a) * (r - w), p[1], p[2] + math.cos(a) * (r - w))], (0, 1, 0), c, jit=0)
def fish(k):                                                            # Fischschwarm
    C = [0x5f8496, 0x7296a3, 0x557a8c, 0x86a3ab, 0x62887c, 0x7d98a4]
    for i in range(6):
        a = i / 6 * TAU + .2; r = .36 + .08 * (i % 2); y = [.028, .02, .12, .024, .03, .018][i]; x, z = math.sin(a) * r, math.cos(a) * r
        with k.at((x, y, z), a + PI / 2, 1.5, -.75 if i == 2 else 0, [.2, -.15, 0, .25, -.2, .1][i]):
            V = [(0, 0, .105), (.03, 0, .03), (0, .036, .03), (-.03, 0, .03), (0, -.034, .03), (0, .004, -.065), (0, .042, -.12), (0, -.034, -.12), (0, .01, -.09)]; k.add(V, [(0, 1, 2), (0, 2, 3), (5, 2, 1), (5, 3, 2)], C[i], jit=.06); k.add(V, [(0, 3, 4), (0, 4, 1), (5, 4, 3), (5, 1, 4)], 0xeaf2f2, jit=.04); two(k, V, [(5, 6, 8, 7)], tint(C[i], .8)); two(k, [(0, .034, .04), (0, .062, -.005), (0, .022, -.02)], [(0, 1, 2)], tint(C[i], .75)); [fq(k, [(q * .0225, .01, .062), (q * .026, .004, .052), (q * .0225, .016, .052)], (q, .2, .4), 0x1c1a1a, jit=0) for q in (1, -1)]
        if i == 2: ringw(k, (x + .05, .012, z - .06), .13, .02, 10); [k.ball(0xeaf7fa, (x + dx, dy, z + dz), .014, 0) for dx, dy, dz in ((.1, .09, 0), (-.08, .07, .05), (.02, .12, -.12))]
    ringw(k, (0, .01, 0), .5, .024, 18, 0xdff1f4, 5); ringw(k, (.04, .01, -.03), .24, .02, 14, 0xdff1f4, 4); ringw(k, (-.02, .01, .02), .1, .016, 9, 0xeef9fa)
def coin(k, p, r=.05, rx=0., rz=0., c=0xf6cf52):
    with k.at(p, 0, 1, rx, rz): k.cyl(c, (0, 0, 0), r, .016, 6)
def goblet(k, p, s=1., rz=0., c=GOLD, gem=0xff5a6a):
    with k.at(p, 0, s, 0, rz): rev(k, [(.055, 0), (.045, .014), (.014, .025), (.014, .08), (.05, .11), (.06, .18), (.048, .18), (.03, .12), (0, .115)], c, 8); k.ball(gem, (0, .14, .055), .016, 0, m='g')
def gemm(k, p, r, c, m='v', rx=.3, rz=.2):
    with k.at(p, .5, 1, rx, rz): rev(k, [(0, 0), (r, r * .9), (r * .62, r * 1.35), (0, r * 1.35)], c, 6, m=m)
def lid(k, W, D, H, n=6, bands=(-.42, -.2, .2, .42), bw=.035):
    """Aufgeklappter Truhendeckel, Wölbung nach hinten, innen rot gefüttert"""
    with k.at((0, H, -D / 2 + .02), 0, 1, -1.15):
        P = [(math.cos(i / n * PI), math.sin(i / n * PI)) for i in range(n + 1)]; R_ = D / 2; V = lambda r, x: [(x, b * r * .78, R_ + a * r) for a, b in P]
        for i in range(n):
            o0, o1 = V(R_, -W / 2), V(R_, W / 2); a, b = P[i], P[i + 1]; out = (0, a[1] + b[1], a[0] + b[0]); fq(k, [o0[i], o0[i + 1], o1[i + 1], o1[i]], out, mix(0x8a5a32, 0x74482a, (i * .6) % 1)); i0, i1 = V(R_ - .04, -W / 2 + .04), V(R_ - .04, W / 2 - .04); fq(k, [i0[i], i0[i + 1], i1[i + 1], i1[i]], tuple(-x for x in out), 0xa8382e)
            for x in bands: g0, g1 = V(R_ + .014, x - bw), V(R_ + .014, x + bw); fq(k, [g0[i], g0[i + 1], g1[i + 1], g1[i]], out, GOLD)
        for q in (1, -1): x = q * W / 2; o, j = V(R_, x), V(R_ - .04, x - q * .04); fq(k, o, (q, 0, 0), 0x74482a); fq(k, j, (-q, 0, 0), 0x8f2f28)
        for z0 in (0, 2 * R_): e = .04 if z0 == 0 else -.04; fq(k, [(-W / 2, 0, z0), (W / 2, 0, z0), (W / 2, 0, z0 + e), (-W / 2, 0, z0 + e)], (0, -1, 0), GOLD)
        [fq(k, [(q * W / 2, 0, 0), (q * W / 2, 0, 2 * R_), (q * (W / 2 - .04), 0, 2 * R_), (q * (W / 2 - .04), 0, 0)], (0, -1, 0), GOLD) for q in (1, -1)]
def treasure(k):                                                        # Große offene Schatztruhe
    k.ao = .4; W, D, H = 1.06, .56, .4; CW, CW2 = 0x8a5a32, 0x74482a
    for i in range(3): y = .04 + i * .12; c = mix(CW, CW2, (i * .6) % 1); [k.box(c, (0, y, q * (D / 2 - .03)), (W, .116, .06), b=.012) for q in (1, -1)]; [k.box(c, (q * (W / 2 - .03), y, 0), (.06, .116, D - .1), b=0) for q in (1, -1)]
    k.box(CW2, (0, .02, 0), (W - .06, .04, D - .06), b=0); [k.box(GOLD, (q * (W / 2 - .04), 0, z * (D / 2 - .045)), (.11, H + .015, .12), b=.012) for q in (1, -1) for z in (1, -1)]; [k.box(GOLD, (x, .0, D / 2 + .002), (.07, H + .01, .02), b=0) for x in (-.24, .24)]; k.box(GOLD, (0, .22, D / 2 + .01), (.17, .19, .035), b=.012); k.box(0x2a1d16, (0, .27, D / 2 + .029), (.026, .06, .004), b=0); [k.tube(GOLD, [(q * (W / 2 + .005), .24, -.08), (q * (W / 2 + .05), .18, -.05), (q * (W / 2 + .05), .18, .05), (q * (W / 2 + .005), .24, .08)], .014, 4) for q in (1, -1)]
    k.box(GOLD, (0, H - .01, D / 2 - .03), (W - .16, .022, .07), b=0); k.box(GOLD, (0, H - .01, -D / 2 + .03), (W - .16, .022, .07), b=0)
    lid(k, W, D, H)
    V = []; nx, nz = 6, 4                                               # Münzberg als Hügel, darauf einzelne Münzen
    hh = lambda x, z: H - .05 + .2 * math.cos(x * 2.9) * math.cos(z * 4.4)
    G = [[((i / nx - .5) * (W - .1), H - .07 if i in (0, nx) or j in (0, nz) else hh((i / nx - .5) * (W - .12), (j / nz - .5) * (D - .12)) + k.R(-.018, .018), (j / nz - .5) * (D - .1)) for j in range(nz + 1)] for i in range(nx + 1)]
    for i in range(nx):
        for j in range(nz): q = [G[i][j], G[i + 1][j], G[i + 1][j + 1], G[i][j + 1]]; fq(k, q[:3], (0, 1, 0), mix(0xe8b93a, 0xf6d468, k.R()), jit=.08); fq(k, [q[0], q[2], q[3]], (0, 1, 0), mix(0xd9a52e, 0xf6cf52, k.R()), jit=.08)
    for _ in range(18): x, z = k.R(-.4, .4), k.R(-.14, .16); coin(k, (x, hh(x, z) + .004, z), .042, k.R(-.5, .6), k.R(-.5, .5), k.pick([0xf6cf52, 0xffdf7a, 0xe8b93a]))
    for x, y, z, a, b in ((.2, 0, .42, 0, 0), (.3, 0, .37, 0, 0), (.25, .016, .4, .1, 0), (-.14, 0, .44, 0, 0), (-.36, 0, .36, 0, 0), (-.3, .012, .42, .2, .1), (.62, 0, .14, 0, 0), (.6, 0, .24, 0, 0), (-.62, 0, .1, 0, 0), (.02, 0, .37, 0, 0)): coin(k, (x, y, z), .05, a, b)
    goblet(k, (.26, .5, .06), 1.1, -.35); goblet(k, (-.33, .47, .08), 1., .5, gem=0x6ad8ff); goblet(k, (.48, 0, .4), .95, 0, gem=0x8ff06a); rev(k, [(.085, 0), (.09, .035), (.08, .035)], GOLD, 10, p=(-.04, .59, -.02)); [k.cone(GOLD, (-.04 + math.sin(a) * .085, .62, -.02 + math.cos(a) * .085), .022, .06, 4) for a in [i / 6 * TAU for i in range(6)]]   # Krone
    [gemm(k, p, r, c, m) for p, r, c, m in (((.06, .55, .14), .05, 0xff4a5c, 'g'), ((-.18, .53, .1), .045, 0x4ac8ff, 'g'), ((.38, .42, .16), .042, 0x5fe07a, 'g'), ((-.02, .0, .5), .04, 0xff4a5c, 'v'), ((-.44, .41, -.02), .04, 0xd87aff, 'g'), ((-.5, .0, .42), .038, 0x4ac8ff, 'v'))]
    [k.ball(0xfff6c8, p, .014, 0, m='g') for p in ((.14, .62, .02), (-.1, .6, .12), (.33, .7, .05), (-.26, .56, -.1))]; k.tube(0xf2efe6, [(-.3, .53, .12), (-.4, .46, .24), (-.41, .4, .3), (-.39, .31, .31), (-.35, .27, .312), (-.31, .31, .31), (-.3, .4, .3), (-.24, .5, .2)], .014, 4)
def atent(k, p, w, l, h, ry, c, c2):
    """Firstzelt: First entlang z, Eingang vorn (+z) halb offen"""
    with k.at(p, ry):
        n = 4
        for s in (1, -1):
            for i in range(n):
                z0, z1 = -l / 2 + l * i / n, -l / 2 + l * (i + 1) / n; f = lambda z: h * (1 - .05 * math.sin((z / l + .5) * PI)); m0, m1 = (s * w * .27, h * .42, z0), (s * w * .27, h * .42, z1); col = mix(c, c2, [0, .55, .1, .7][i]); [(fq(k, q, (s, .6, 0), col), fq(k, q, (-s, -.6, 0), tint(col, .6))) for q in ([(0, f(z0), z0), (0, f(z1), z1), m1, m0], [m0, m1, (s * w / 2, 0, z1), (s * w / 2, 0, z0)])]
            k.rod(WOOD, (s * w * .5, .0, l / 2 + .02), (-s * .03, h + .1, l / 2 + .02), .022, 5); k.rod(WOOD, (s * w * .5, .0, -l / 2 - .02), (-s * .03, h + .1, -l / 2 - .02), .022, 5); two(k, [(s * w * .47, 0, l / 2), (s * .0, h * .95, l / 2), (s * .13 * w, 0, l / 2 + .2)], [(0, 1, 2)], tint(c, .9)); [(k.rod(ROPE, (s * w * .3, h * .4, z), (s * (w / 2 + .16), .02, z), .008, 3), k.rod(WOOD2, (s * (w / 2 + .18), -.02, z), (s * (w / 2 + .15), .07, z), .014, 4)) for z in (-l * .25, l * .25)]
        two(k, [(-w / 2, 0, -l / 2), (w / 2, 0, -l / 2), (0, h, -l / 2)], [(0, 1, 2)], tint(c, .85)); k.box(0x2a2019, (0, .004, 0), (w * .94, .012, l * .96), b=0); k.box(0x7a5a3c, (w * .2, .015, -.05), (.2, .06, l * .7), b=.01); k.rod(0xcfc3a8, (w * .1, .1, -l * .32), (w * .3, .1, -l * .32), .045, 5)
def camp(k):                                                            # Söldnerlager
    k.ao = .7; yard(k, 2.9, 2.9, 0x86764e, 14); CV, CV2, GR = 0xb9ae95, 0x958a72, 0x8d9096
    atent(k, (-.72, .02, -.72), 1.0, 1.25, .86, .55, CV, CV2); atent(k, (.82, .02, -.78), .92, 1.1, .78, -.5, 0x9a8f78, 0x7d735e)
    fire(k, (.02, .02, .42), 1.15); [k.rod(BARK, (q * .3, 0, .42), (q * .22, .5, .42), .022, 5) for q in (1, -1)]; k.rod(BARK, (-.32, .48, .42), (.32, .48, .42), .018, 5); k.rod(IRON, (0, .48, .42), (0, .38, .42), .008, 3); k.cyl(0x3a3a3e, (0, .24, .42), .075, .1, 8, 1.25); k.cyl(0x3a3a3e, (0, .34, .42), .1, .02, 8)
    [log(k, p, l, .07, a, mix(BARK, WOOD, .3)) for p, l, a in (((-.62, .09, .56), .62, 1.35), ((.12, .09, 1.06), .7, .1))]
    with k.at((.98, .02, .5), -1.15):                                   # Waffenständer
        [(k.beam(WOOD, (q * .34, 0, .12), (q * .34, .5, 0), .05, .05, 0), k.beam(WOOD, (q * .34, 0, -.12), (q * .34, .5, 0), .05, .05, 0)) for q in (1, -1)]; k.rod(WOOD2, (-.4, .46, 0), (.4, .46, 0), .024, 5); k.rod(WOOD2, (-.36, .12, .08), (.36, .12, .08), .02, 5)
        [(k.rod(WOOD, (x, 0, .12), (x + .02, .92, -.06), .013, 4), k.cone(STL, (x + .02, .9, -.056), .028, .13, 4, (-.2, 0, 0))) for x in (-.26, -.12)]; [(k.box(STL, (x, .06, .09), (.035, .42, .01), (-.2, 0, 0), b=0), k.box(IRON, (x, .44, .015), (.11, .022, .03), (-.2, 0, 0), b=0), k.rod(LEA2, (x, .45, .012), (x, .54, -.008), .013, 4)) for x in (.04, .16)]; k.rod(WOOD, (.28, 0, .12), (.28, .62, -.02), .014, 4); plate(k, [(-.01, .5), (-.015, .62), (.13, .66), (.15, .54), (.06, .5)], .018, STL, x=.28)
    buckler(k, (-.36, .21, 1.16), .19, GR, IRON, .3, -.35); barrel(k, (1.22, .02, -.02), .95); crate(k, (-1.22, .02, .2), .3, .2); sack(k, (-1.16, .02, .56), 0xc2ad86, .95); k.ball(IRN, (-1.22, .29, .2), (.085, .085, .085), 1, 0, (0, 0, 0)); k.cyl(IRN, (-1.22, .26, .2), .11, .02, 8)
    k.rod(WOOD, (-.02, 0, -1.2), (-.02, 1.75, -1.2), .035, 6, .7); k.ball(IRON, (-.02, 1.78, -1.2), .05, 0); n = 5
    for i in range(n): a, b = i / n, (i + 1) / n; z = lambda t: .05 * math.sin(t * 5) * t; two(k, [(-.02 + a * .72, 1.7 - .02 * a, -1.2 + z(a)), (-.02 + b * .72, 1.7 - .02 * b, -1.2 + z(b)), (-.02 + b * .72, 1.28 + (.07 if i % 2 else 0) * b, -1.2 + z(b)), (-.02 + a * .72, 1.28 + (0 if i % 2 else .07) * a, -1.2 + z(a))], [(0, 1, 2, 3)], tint(GR, [1, .9, 1.05, .9, 1][i]))
    [rhomb(k, (.29, 1.49, -1.175 + d * .03), .1, .13, 0x3a3d44, out=d) for d in (1, -1)]; [k.rock(STONE, (x, 0, z), r, 9) for x, z, r in ((1.3, 1.2, .12), (-1.3, -1.25, .1))]; [tuft(k, p) for p in ((1.2, 0, 1.0), (-.95, 0, 1.2))]
def wreck(k):                                                           # Angeschwemmtes Wrack
    k.ao = .6; k.cyl(0xd9c79c, (0, -.03, .0), 1.12, .06, 12, .9, sq=.78); k.blob(0xcdb98c, (-.3, .0, .42), (.6, .12, .3), 1, .1); k.blob(0xd4c193, (.5, .0, -.35), (.5, .1, .3), 1, .1); G = [0x7a6652, 0x66543f, 0x8c7860]
    with k.at((-.05, .2, 0), -1.25, 1, .06, .38):                        # halber Rumpf, auf die Seite gelegt, hinten aufgerissen
        h = Hull(2.3, lambda u: .42 * (1 - .95 * max(0, u) ** 2.8) * (1 - .15 * max(0, -u)), lambda u: .34 + .2 * max(0, u) ** 2.2, lambda u: -.24 + .2 * max(0, u) ** 3, .5, (.36, 0)); N = [-.95 + i * .19 for i in range(11)] + [1.0]
        for i in range(len(N) - 1):
            for s in (1, -1):
                for j in range(4):
                    u, v = N[i], N[i + 1]
                    if (u < -.55 and (j < 2 or (i + j) % 2)) or (s > 0 and i in (4, 5) and j in (0, 1)) or (s < 0 and i == 3 and j == 0) or (i == 3 and j == 1 and s > 0): continue
                    q = [h.p(u, j / 4, 0, s), h.p(v, j / 4, 0, s), h.p(v, (j + 1) / 4, .016, s), h.p(u, (j + 1) / 4, .016, s)]; c = G[(i * 2 + j) % 3]; fq(k, q, (s, -.25, 0), c); fq(k, q, (-s, .25, 0), tint(c, .7))
            for s in (1, -1): k.tube(DARK, [h.p(N[i], t, -.03, s) for t in (-.12 if i % 3 else .0, .35, .7, 1)], [.028, .026, .026, .026], 4) if i % 2 == 0 and i < 9 else None
        stem(k, h, 1, 0x4a3a2c, up=.16, r=.04); k.rod(0x4a3a2c, (0, -.26, -1.15), (0, -.26, .7), .04, 5); [k.box(G[j % 3], (0, .1, z), (.6, .03, .11), (0, .05 * j, 0), b=0) for j, z in enumerate((-.3, -.05, .24, .42))]
        k.rod(0x7d6a54, (0, -.15, .12), (.05, .78, .04), .05, 6, .85); k.cone(0x9a8468, (.05, .77, .04), .042, .12, 5)
    k.rod(0x7d6a54, (.5, .06, .62), (-.62, .1, .92), .042, 6, .7); k.rod(0x7d6a54, (.28, .1, .42), (.06, .12, 1.12), .024, 5); f = [(.52, .11, .6), (.1, .16, .74), (-.35, .13, .86), (-.3, .05, 1.2), (-.02, .07, 1.02), (.22, .05, 1.16), (.5, .06, .92)]; two(k, f, [(0, 1, 5, 6), (1, 4, 5), (1, 2, 3, 4)], 0xb5ab98); ropeline(k, [(-.6, .1, .92), (-.8, .05, .7), (-.72, .05, .5)], .012)
    barrel(k, (.92, .0, .25), 1.1); barrel(k, (-.9, .0, -.3), 1.)
    with k.at((.7, .12, .62), .7, 1, PI / 2): barrel(k, (0, -.17, 0), 1.)
    crate(k, (-.95, .0, .18), .3, .5); [k.box(G[i % 3], (x, .03, z), (l, .03, .1), (0, a, .06), b=0) for i, (x, z, l, a) in enumerate(((.95, -.2, .5, .4), (-.4, -.75, .55, -.3), (.35, -.8, .42, .2), (-1.05, .5, .35, 1.2)))]; [k.rock(STONE3, (x, 0, z), r, 9) for x, z, r in ((1.1, -.5, .13), (-1.0, -.7, .16), (-.85, -.78, .1))]; [k.tube(0x5f7a3e, [(x, .02, z), (x + .05, .06, z + .08), (x - .02, .03, z + .18)], [.02, .022, .006], 4) for x, z in ((.0, .95), (.6, -.6))]
def bones(k):                                                           # Gerippe mit Helm und zerbrochenem Schild
    k.ao = .2; B, B2 = 0xe2d9c2, 0xcabfa4
    k.cyl(0x8f8560, (0, -.02, 0), .3, .026, 9, .9, sq=.62); k.ball(B, (.0, .042, .235), (.042, .042, .05), 1, 0, (0, 0, 0)); k.box(B2, (.0, .006, .285), (.05, .03, .035), b=0); [k.ball(0x2a2420, (q * .018, .05, .278), .011, 0) for q in (1, -1)]
    k.tube(B2, [(0, .022, .19), (.006, .026, .08), (0, .02, -.04)], .011, 4)
    for i in range(4): z = .155 - i * .035; w = .062 - .006 * abs(i - 1); [k.tube(B, [(0, .03, z), (q * w * .8, .05, z + .004), (q * w, .012, z + .012)], [.0085, .008, .006], 3) for q in (1, -1)]
    k.ball(B2, (0, .022, -.055), (.05, .022, .03), 0, 0, (0, 0, 0)); L = [((.035, .02, -.065), (.07, .022, -.17)), ((.07, .018, -.18), (.05, .016, -.285)), ((-.035, .02, -.065), (-.095, .02, -.155)), ((-.098, .018, -.165), (-.07, .016, -.27)), ((.06, .02, .15), (.135, .018, .09)), ((.138, .018, .08), (.165, .016, -.01)), ((-.06, .02, .15), (-.12, .018, .2)), ((-.125, .018, .205), (-.2, .016, .16))]
    [k.rod(B, a, b, .0105, 4) for a, b in L]; [k.ball(B2, p, .0145, 0) for a, b in L[:6] for p in (b,)]
    with k.at((.12, .05, .255), .6, 1, .0, -1.0): rev(k, [(.07, -.02), (.072, .03), (.05, .07), (0, .085)], IRN, 8); rev(k, [(.066, -.02), (.06, .03), (0, .05)][::-1], 0x3a3d44, 8); k.box(tint(IRN, .8), (0, -.03, .07), (.018, .06, .01), b=0)
    with k.at((-.17, .03, -.04), .5, 1, -.12, .1):                      # Schild, in zwei Teile gebrochen
        for q, o, a in ((1, .012, .0), (-1, -.02, .35)):
            with k.at((o, 0, 0), a): O = [(q * .012, .12), (q * .07, .098), (q * .115, .035), (q * .112, -.04), (q * .065, -.1), (q * .02, -.115), (-q * .012, -.04), (q * .022, .02)]; k.poly(0x7d735e, O, .016); k.poly(0x8c8f94, [(x * .8 + q * .012, z * .8) for x, z in O], .006, (0, .014, 0))
        k.ball(IRON, (.03, .02, 0), (.03, .02, .03), 0, 0, (0, 0, 0))
    k.rod(WOOD, (.2, .012, -.1), (.235, .014, .13), .0085, 4); k.cone(0x8d7a66, (.235, .014, .13), .018, .06, 4, (PI / 2, .15, 0)); [k.blob(0x7f9a52, p, (.035, .03, .03), 0, .2) for p in ((-.2, .01, .2), (.16, .0, -.2))]
# ---------- Räuber ----------
SKB, GRIME, HOSE_, RUST = 0xc08a5c, 0x8f8265, 0x564a3c, 0xb9b2a6
def rags(k, l=.3, w=.12, y=.415, z=-.055, flare=1.45, hem=(.02, -.1, .07, -.06, .1, -.04), patch=(), n=5):
    """Zerlumpter Umhang in Spielerfarbe; hem = Überlänge je Ecke am Saum, patch = Flicken [(Spalte, Reihe, Farbe)]"""
    def f(i, j): u = 2 * i / n - 1; q = j / 2; q += hem[i] / l * (j == 2) * .6; return (u * w * (.85 + (flare - .85) * q), y - l * q, z + .012 - .097 * q - .025 * (1 - u * u))
    for i in range(n):
        for j in range(2): two(k, [f(i, j), f(i + 1, j), f(i + 1, j + 1), f(i, j + 1)], [(0, 1, 2, 3)], tint(T, [1, .9][(i + j) % 2]), 't')
    for i, j, c in patch:
        C = [Vector(f(*q)) for q in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))]; M = sum(C, Vector()) / 4; fq(k, [M + (q - M) * .68 + Vector((0, .002, -.007)) for q in C], (0, .2, -1), c)
def bandana(k, y=.548, c=T, m='t', hair=0x33261c): k.ball(hair, (0, .508, -.036), (.08, .062, .052), 0, 0, (0, 0, 0)); rev(k, [(.093, y), (.094, y + .03), (.064, y + .064), (0, y + .078)], c, 7, m=m, ph=.22); k.cone(c, (0, y + .02, -.085), .03, .05, 4, (-1.9, 0, 0), m=m); two(k, [(.0, y + .03, -.1), (.045, y - .07, -.15), (.005, y - .085, -.145)], [(0, 1, 2)], c, m); two(k, [(.0, y + .03, -.1), (-.02, y - .05, -.155), (-.06, y - .055, -.14)], [(0, 1, 2)], tint(c, .9), m)
def mantle(k, y0=.445, y1=.33, r0=.085, r1=.15, n=10, c=T, m='t', jag=.028, sq=.86):
    """Schulterkragen mit ausgefranstem Saum"""
    P = lambda i: (math.sin(i / n * TAU), math.cos(i / n * TAU) * sq)
    for i in range(n): (a, b), (c_, d) = P(i), P(i + 1); e, g = [y1 + (jag if q % 2 else -jag) for q in (i, i + 1)]; fq(k, [(a * r0, y0, b * r0), (c_ * r0, y0, d * r0), (c_ * r1, g, d * r1), (a * r1, e, b * r1)], (a + c_, .6, b + d), tint(c, [1, .92][i % 2]), m)
def targe(k, H, r=.125):
    """Kleiner Rundschild aus alten Brettern, halb in Spielerfarbe, mit Kerben und Flickblech"""
    with k.at((-.03, H[1] + .015, H[2] + .035), -.45, 1, 0, .25):
        k.cyl(IRN, (0, 0, -.014), r * 1.09, .02, 9, 1, (PI / 2, 0, 0)); k.cyl(WOOD2, (0, 0, .0), r * .97, .012, 9, 1, (PI / 2, 0, 0)); O = [(math.sin(a), math.cos(a)) for a in [i / 6 * PI for i in range(7)]]
        fq(k, [(x * r * .9, y * r * .9, .0135) for x, y in O], (0, 0, 1), T, 't'); [fq(k, [(x - .004, -h, .0145), (x + .004, -h, .0145), (x + .004, h, .0145), (x - .004, h, .0145)], (0, 0, 1), DARK) for x, h in ((-.04, r * .84), (.045, r * .8))]; fq(k, [(-.09, .02, .0155), (-.05, .03, .0155), (-.045, .07, .0155), (-.082, .062, .0155)], (0, 0, 1), RUST); k.cone(IRN, (0, 0, .012), .036, .032, 6, (PI / 2, 0, 0))
def vest(k, w=1., c=LEA, skirt=GRIME, belt=LEA2):
    """Lederwams mit Nähten über zerschlissenem Hemd"""
    torso(k, c, 'v', skirt, 'v', belt, w); fringe(k, .124, .126 * w, 9, .04, tint(skirt, .85)); fq(k, [(-.005, .25, .0775 * w), (.005, .25, .0775 * w), (.005, .41, .077 * w), (-.005, .41, .077 * w)], (0, 0, 1), DARK); [fq(k, [(-.022, y, .0785 * w), (.022, y + .008, .0785 * w), (.022, y + .018, .0785 * w), (-.022, y + .01, .0785 * w)], (0, 0, 1), CREAM) for y in (.275, .32, .365)]
def u_bandit(k):                                                        # Räuber mit Säbel und kleinem Rundschild
    vest(k, 1.03); head(k, SKB, beard=0x33261c, hairs=False); bandana(k); rags(k, .3, .13, patch=((1, 0, GRIME), (3, 1, 0x7a5232))); k.cyl(T, (0, .196, 0), .112, .03, 8, .94, m='t', sq=.8); two(k, [(.06, .21, .092), (.1, .2, .08), (.115, .09, .1), (.075, .11, .112)], [(0, 1, 2, 3)], T, 't'); strap(k, 1, LEA2, .024, o=.004, f=1.03, back=False); legs(k, HOSE_, 0x3d2c20)
    def R(k): H = arm(k, 1, GRIME, 'v', SKB, w=1.05); swordw(k, H, .35, .045, RUST, 0x8c8577, curve=True)
    arms(k, R, lambda k: targe(k, arm(k, -1, GRIME, 'v', SKB, w=1.05)), w=1.02)
def u_bandbow(k):                                                       # Räuber mit Kurzbogen
    vest(k, .98, 0x6a4a30, 0x77704f); head(k, SKB, hairs=False); rev(k, [(.06, .452), (.088, .472), (.0895, .508)], 0x7c3a2c, 7, ph=.22); helmp(k, 'hood'); mantle(k); P = lambda a, q: (math.sin(a) * (.087 + .065 * q), .443 - .105 * q, math.cos(a) * .86 * (.087 + .065 * q) - .0); [fq(k, [P(a - .16, u), P(a + .16, u), P(a + .16, v), P(a - .16, v)], (math.sin(a), .6, math.cos(a)), c) for a, u, v, c in ((PI - .31, .25, .72, GRIME), (.94, .3, .75, 0x7a5232), (-1.57, .2, .6, GRIME))]
    quiver(k, 4); two(k, [(-.09, .2, -.085), (.07, .2, -.09), (.05, .07, -.12), (.01, .12, -.118), (-.04, .05, -.12), (-.07, .1, -.11)], [(0, 1, 2, 3, 4, 5)], T, 't'); k.box(LEA2, (-.11, .15, .02), (.045, .07, .08), b=0); legs(k, HOSE_, 0x3d2c20); arms(k, lambda k: bowR(k, 0x77704f, 'v', SKB), lambda k: bowL(k, 0x77704f, 'v', SKB, .22, 0x6a4426, True, BONE), w=.98)
def fur(k, y=.42, r=.142, n=12, sq=.84, c=0x6b5340):
    """Zottiger Fellkragen"""
    P = lambda i, q: (math.sin(i / n * TAU) * q, math.cos(i / n * TAU) * q * sq); z = lambda i, a, b: a if i % 2 else b
    for i in range(n):
        R = [[(*P(g, .07), y + .03), (*P(g, z(g, r, r * .86)), y + z(g, .012, .03)), (*P(g, z(g, r * 1.06, r * .84)), y - z(g, .05, .022))] for g in (i, i + 1)]; R = [[(a, h, b) for a, b, h in q] for q in R]; o = (math.sin((i + .5) / n * TAU), .4, math.cos((i + .5) / n * TAU)); [fq(k, [R[0][g], R[1][g], R[1][g + 1], R[0][g + 1]], (o[0] * g, 1 - g * .9, o[2] * g), tint(c, [1, 1.22, .85][(i + g) % 3])) for g in (0, 1)]
def u_chief(k):                                                         # Räuberhauptmann, 1,15-fach
    S, w = 1.15, 1.1; SKC = 0xb87f54
    with k.at((0, 0, 0), 0, S):
        torso(k, 0x5d3b27, 'v', T, 't', 0x3a2a20, w); fringe(k, .124, .126 * w, 9, .035, 0x6b5340); k.box(GOLD, (0, .216, .088), (.05, .042, .014), b=0); head(k, SKC, hairs=False); bandana(k, .555, hair=0x2a1d16); fur(k); rags(k, .34, .145, .42, -.062, 1.4, patch=((1, 1, 0x7a5232), (3, 0, GRIME)))
        k.ball(0x2a1d16, (0, .46, .046), (.07, .064, .056), 0, 0, (0, 0, 0))
        rev(k, [(.0895, .536), (.0905, .548)], 0x1d1714, 8, ph=.2); fq(k, [(-.054, .508, .088), (-.008, .508, .091), (-.006, .548, .0915), (-.054, .548, .0885)], (0, 0, 1), 0x1d1714); fq(k, [(.04, .475, .0835), (.047, .475, .0825), (.056, .512, .0785), (.049, .512, .0795)], (0, 0, 1), 0xd9a58a) ; k.cyl(GOLD, (.083, .478, .008), .018, .01, 5, 1, (0, 0, -PI / 2))   # Augenklappe, Narbe, Ohrring
        C = [(-.082, .385, .07), (-.06, .335, .098), (0, .3, .105), (.06, .335, .098), (.082, .385, .07)]; k.tube(GOLD, C, .0115, 3); k.cyl(GOLD, (0, .278, .1), .03, .014, 6, 1, (PI / 2, 0, 0)); fq(k, [(0, .293, .1155), (.013, .278, .1155), (0, .263, .1155), (-.013, .278, .1155)], (0, 0, 1), RED)
        k.rod(LEA2, (-.105, .25, .04), (-.135, .12, .02), .016, 4); k.rod(BONE, (-.1, .25, .04), (-.085, .3, .05), .011, 4)      # Dolch
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * .054 * S, HIP * S, 0)), k.at((0, 0, 0), 0, S): k.rod(HOSE_, (0, .01, 0), (0, -.13, 0), .045, 5, .9); k.box(0x3d2c20, (0, -.19, .016), (.075, .085, .12), b=0); k.cyl(0x6b5340, (0, -.118, .004), .05, .03, 6, 1.15)
    with k.part('armR', (SX * w * S, SHO * S, 0)), k.at((0, 0, 0), 0, S):
        H = arm(k, 1, SKC, 'v', SKC, w=1.25); k.cyl(GOLD, (.012, -.078, .0), .043, .022, 6)
        with k.at(H, 0, 1, .5, -.06):                                   # großer Zweihandsäbel: lange Hilt, breite Klinge, Schneide vorn
            k.rod(LEA2, (0, -.15, 0), (0, .05, 0), .016, 5); k.cone(GOLD, (0, -.145, 0), .026, -.04, 5); k.box(GOLD, (0, .045, .006), (.034, .024, .12), b=0); B = [(-.026, .065), (.032, .065), (.04, .22), (.058, .36), (.05, .46), (-.02, .58), (-.012, .47), (-.022, .3)]; plate(k, B, .016, 0xc9ced4); [fq(k, [(q * .0092, y, z) for z, y in ((.02, .08), (.032, .08), (.04, .22), (.058, .36), (.05, .46), (.036, .45), (.042, .36), (.026, .22))], (q, 0, 0), 0xf0f3f6, jit=0) for q in (1, -1)]; k.cyl(T, (0, -.03, 0), .021, .045, 5, m='t')
    with k.part('armL', (-SX * w * S, SHO * S, 0)), k.at((0, 0, 0), 0, S): H = arm(k, -1, SKC, 'v', SKC, w=1.25, E=(-.05, -.09, .0), H=(.0, -.15, .085)); k.cyl(T, (-.02, -.065, 0), .05, .04, 6, m='t'); k.cyl(GOLD, (-.042, -.1, .025), .04, .02, 6, 1, (1.0, 0, 0))
def clothp(k, p, w=.62, h=.36, n=5, tip=.1, notch=.16, amp=.035, c=T):
    """Wimpel als Teil cloth: Drehpunkt auf der Stangenachse in Tuchmitte, Tuch weht nach +x. Gibt die Tuchfläche f(x, y) zurück"""
    zz = lambda t: amp * math.sin(t * 5.2) * t; hh = lambda t: h / 2 * (1 - t) + tip * t
    def f(x, y, d=0.): t = min(1, max(0, x / w)) * n; i = min(n - 1, int(t)); return (x, y - .03 * x / w, zz(i / n) + (zz((i + 1) / n) - zz(i / n)) * (t - i) + d)
    part = k.part('cloth', p); part.__enter__()
    for i in range(n):
        a, b = i / n, (i + 1) / n; q = [f(a * w, hh(a)), f(b * w, hh(b)), f(b * w, -hh(b)), f(a * w, -hh(a))]; col = tint(c, [1, .92, .86, .95, 1][i % 5])
        if i < n - 1: two(k, q, [(0, 1, 2, 3)], col, 't')
        else: m = f(b * w - notch, 0); two(k, [q[0], q[1], m, q[2], q[3]], [(0, 1, 2), (0, 2, 4), (2, 3, 4)], col, 't')
    return f, part
def d_flag(k):                                                          # Schlanke Fahnenstange, 2,1 hoch
    k.ao = .12; rev(k, [(.062, 0), (.05, .05), (.03, .07)], IRON, 6); k.rod(WOOD, (0, 0, 0), (0, 2.0, 0), .026, 6, .68); rev(k, [(.0, 1.985), (.034, 2.02), (.012, 2.045), (0, 2.1)], GOLD, 6); [k.cyl(GOLD, (0, y, 0), .03, .022, 6) for y in (1.5, 1.9)]
    f, part = clothp(k, (0, 1.71, 0), .66, .36, 5, .1, .17); [fq(k, [f(x, y, d * .012) for x, y in ((.05, -.15), (.085, -.145), (.085, .145), (.05, .15))], (0, 0, d), CREAM) for d in (1, -1)]; part.__exit__(None, None, None)
def pike(k, x, z, h, lx, lz, r=.05, c=WOOD):
    """Angespitzter Pfahl: 15 Dreiecke"""
    n = 5; R = [[(x + lx * t + math.cos(i / n * TAU) * q, y, z + lz * t + math.sin(i / n * TAU) * q) for i in range(n)] for t, y, q in ((0, -.02, r), (.82, h * .82, r * .9))]; e = (x + lx, h, z + lz)
    for i in range(n): j = (i + 1) % n; o = (math.cos((i + .5) / n * TAU), .1, math.sin((i + .5) / n * TAU)); fq(k, [R[0][i], R[0][j], R[1][j], R[1][i]], o, c, jit=.05); fq(k, [R[1][i], R[1][j], e], o, CUT, jit=.05)
def rtent(k, p, w, l, h, ry, c, c2, rx, rz, P):
    """Schiefes Firstzelt mit Flicken P = [(Seite, Feld 0…3, Anfang/Ende im Feld, Höhe 0…1 obere / 1…2 untere Bahn, Farbe)]"""
    with k.at(p, ry, 1, rx, rz):
        atent(k, (0, 0, 0), w, l, h, 0, c, c2); f = lambda z: h * (1 - .05 * math.sin((z / l + .5) * PI))
        for s, i, u0, u1, v0, v1, col in P:
            a, b = -l / 2 + l * (i + u0) / 4, -l / 2 + l * (i + u1) / 4; za, zb = -l / 2 + l * i / 4, -l / 2 + l * (i + 1) / 4; g = lambda z, v: (s * (w * .27 * v + .011), (f(za) + (f(zb) - f(za)) * (z - za) / (zb - za)) * (1 - v) + h * .42 * v + .008, z) if v <= 1 else (s * (w * (.27 + .23 * (v - 1)) + .011), h * .42 * (2 - v) + .006, z); fq(k, [g(a, v0), g(b, v0 + .04), g(b, v1), g(a, v1 - .05)], (s, .6, 0), col)
def bag(k, p, s=1., c=0xc2ad86, gold=False, rz=0., ry=0.):
    """Beutesack, zugebunden oder offen mit Gold"""
    with k.at(p, ry, s, 0, rz): rev(k, [(.1, 0), (.142, .07), (.125, .17), (.045, .245)] + ([(.075, .3), (0, .27)] if not gold else [(.1, .2)]), c, 6, tint(c, .9)) if not gold else (rev(k, [(.1, 0), (.142, .07), (.13, .16), (.105, .2), (.12, .215)], c, 6, tint(c, .9)), rev(k, [(.112, .19), (.06, .235), (0, .25)], 0xf0c548, 6))
def den(k):                                                             # Räuberlager, Mitte frei für die Truhe
    k.ao = .7; yard(k, 3.95, 3.95, 0x7f6d4c, 12); A1, A2, PX = 0xa89a7c, 0x8c7d62, [0x7a4a38, 0x6f7355, 0xcdbd95, 0x5c5348]
    rtent(k, (-1.02, .01, -1.05), .97, 1.08, .86, .76, A1, A2, .06, .13, [(-1, 1, .1, .85, .2, .8, PX[0]), (-1, 2, .2, .9, 1.15, 1.75, PX[2]), (-1, 3, .15, .7, .5, .95, PX[1]), (-1, 0, .3, .9, 1.1, 1.6, PX[3]), (1, 1, .15, .8, .25, .75, PX[0]), (1, 3, .2, .85, 1.1, 1.6, PX[1]), (1, 2, .2, .8, .3, .8, PX[2])])
    rtent(k, (1.08, .01, -1.03), .9, 1.0, .74, -.84, 0x94876c, 0x786a52, -.05, -.15, [(1, 2, .1, .9, .25, .8, PX[0]), (1, 1, .15, .8, 1.2, 1.75, PX[2]), (1, 0, .2, .8, .3, .9, PX[1]), (1, 3, .2, .75, 1.1, 1.6, PX[3]), (-1, 2, .15, .85, .3, .8, PX[3]), (-1, 0, .2, .9, 1.15, 1.6, PX[0]), (-1, 3, .15, .7, .1, .5, PX[1])])
    fx, fz = -1.02, .98; fire(k, (fx, .03, fz), 1.05, ring=False); [rev(k, [(.062, 0), (.045, .05), (0, .065)], tint(STONE, k.R(.85, 1.1)), 5, ph=k.R(0, 1), p=(fx + math.cos(a) * .23, .03, fz + math.sin(a) * .23)) for a in [i / 7 * TAU for i in range(7)]]
    [k.rod(BARK, (fx + q * .34, .02, fz + q * .08), (fx + q * .3, .44, fz + q * .07), .02, 4) for q in (1, -1)]; k.rod(WOOD2, (fx - .37, .42, fz - .086), (fx + .37, .42, fz + .086), .013, 4); k.ball(0x8a4a2a, (fx, .42, fz), (.13, .065, .07), 0, 0, (0, -.22, 0)); log(k, (-.5, .03, 1.45), .62, .075, -.5, mix(BARK, WOOD, .3))
    W_ = lambda a: (lambda c, d: (c * max(abs(c), abs(d)) ** -.75, d * max(abs(c), abs(d)) ** -.75))(math.cos(a), math.sin(a))       # gerundetes Quadrat; Winkel: PI/2 = vorn (+z)
    for a0, a1, n in ((2.12, 3.02, 7), (3.42, 4.5, 9), (4.86, 5.98, 9), (6.28, 7.25, 7)):                                              # Pfahlreihen, Lücken: Eingang vorn, dazu drei Breschen
        for i in range(n): a = a0 + (a1 - a0) * i / (n - 1) + k.R(-.02, .02); x, z = W_(a); g = k.R(.08, .17); pike(k, x * 1.84, z * 1.84, k.R(.5, .74), math.cos(a) * g + k.R(-.04, .04), math.sin(a) * g + k.R(-.04, .04), k.R(.042, .054), mix(WOOD, BARK, k.R()))
        Q = [(x * 1.94, .3 + .03 * (i % 2), z * 1.94) for i, (x, z) in enumerate(W_(a0 + (a1 - a0) * t) for t in (-.02, .34, .67, 1.02))]; k.tube(WOOD2, Q, .02, 3)
    bag(k, (1.42, .03, .34), 1.15, 0xc2ad86, ry=.4); bag(k, (1.2, .03, .1), .95, 0xa8926a, rz=-.12, ry=1.); bag(k, (1.16, .03, .52), 1., 0xb39c74, True, .16); cask(k, (1.46, .03, -.12), 1.1, n=7); crate(k, (1.4, .03, .84), .3, .35)
    with k.at((1.02, .16, 1.22), .5, 1, PI / 2): cask(k, (0, -.17, 0), 1., n=7); fq(k, [(math.sin(i / 7 * TAU) * .115, -.17, math.cos(i / 7 * TAU) * .115) for i in range(7)], (0, -1, 0), WOOD2)
    [fq(k, [(x + math.cos(a) * .032, y, z + math.sin(a) * .032) for a in [i / 5 * TAU for i in range(5)]], (0, 1, 0), 0xf6cf52) for x, y, z in ((1.0, .05, .56), (.95, .05, .44), (1.03, .05, .7), (.9, .05, .6))]; k.rod(BARK, (.0, 0, -1.42), (.03, 2.12, -1.46), .036, 5, .65); k.cone(CUT, (.03, 2.11, -1.46), .025, .09, 5); k.rod(ROPE, (.0, .55, -1.425), (.0, .65, -1.425), .042, 5)
    f, part = clothp(k, (.028, 1.82, -1.455), .74, .46, 5, .13, .2, .03); S_ = lambda P, d, o, c: fq(k, [f(x, y, d * o) for x, y in P], (0, 0, d), c, jit=0)
    for d in (1, -1):                                                   # Totenkopf mit gekreuzten Knochen, beidseitig
        [S_([(.13, -s * .115), (.15, -s * .14), (.41, s * .1), (.39, s * .125)], d, .012, CREAM) for s in (1, -1)]; S_([(.2, .02), (.21, .09), (.27, .125), (.33, .09), (.34, .02), (.31, -.02), (.23, -.02)], d, .017, CREAM); S_([(.235, -.015), (.305, -.015), (.3, -.06), (.24, -.06)], d, .018, tint(CREAM, .92)); [S_([(x - .015, .015), (x + .015, .015), (x + .017, .055), (x - .017, .055)], d, .021, 0x1d1714) for x in (.239, .301)]
    part.__exit__(None, None, None); [tuft(k, q) for q in ((1.75, .0, 1.3), (-1.75, 0, .3))]
def coinf(k, p, r=.045, rx=0., rz=0., c=0xf6cf52, h=.014):
    with k.at(p, 0, 1, rx, rz): rev(k, [(r, 0), (r, h), (0, h)], c, 6)
def pearl(k, p, r=.023, c=0xf6f1e6): rev(k, [(0, -r), (r * .9, -r * .45), (r * .9, r * .45), (0, r)], c, 4, p=p, jit=0)
def hoard(k):                                                           # Schatztruhe für die Karte: sparsam, gleicher Stil wie treasure
    k.ao = .35; W, D, H = .8, .44, .32; CW, CW2 = 0x8a5a32, 0x74482a; z0 = -.05
    with k.at((0, 0, z0)):
        [fq(k, [(q * W / 2, y, z) for y, z in ((0, -D / 2), (0, D / 2), (H, D / 2), (H, -D / 2))], (q, 0, 0), CW2) for q in (1, -1)]; fq(k, [(-W / 2, 0, -D / 2), (W / 2, 0, -D / 2), (W / 2, H, -D / 2), (-W / 2, H, -D / 2)], (0, 0, -1), CW2); [fq(k, [(-W / 2, i * H / 3, D / 2), (W / 2, i * H / 3, D / 2), (W / 2, (i + 1) * H / 3, D / 2), (-W / 2, (i + 1) * H / 3, D / 2)], (0, 0, 1), mix(CW, CW2, (i * .6) % 1)) for i in range(3)]
        [k.box(GOLD, (q * (W / 2 - .03), 0, z * (D / 2 - .03)), (.085, H + .012, .085), b=0) for q in (1, -1) for z in (1, -1)]; [k.box(GOLD, (x, 0, D / 2 + .002), (.05, H, .018), b=0) for x in (-.17, .17)]; k.box(GOLD, (0, .16, D / 2 + .008), (.13, .14, .03), b=0); fq(k, [(-.011, .19, D / 2 + .0245), (.011, .19, D / 2 + .0245), (.011, .25, D / 2 + .0245), (-.011, .25, D / 2 + .0245)], (0, 0, 1), 0x2a1d16)
        [k.box(GOLD, (0, H - .012, q * (D / 2 - .02)), (W - .13, .02, .05), b=0) for q in (1, -1)]; [k.box(CW, (q * (W / 2 - .02), H - .03, 0), (.042, .03, D - .13), b=0) for q in (1, -1)]; lid(k, W, D, H, 5, (-.3, .3), .03)
        nx, nz = 5, 3; hh = lambda x, z: H - .04 + .17 * math.cos(x * 3.7) * math.cos(z * 5.4); G = [[((i / nx - .5) * (W - .01), H - .035 if i in (0, nx) or j in (0, nz) else hh((i / nx - .5) * W, (j / nz - .5) * D) + k.R(-.012, .012), (j / nz - .5) * (D - .01)) for j in range(nz + 1)] for i in range(nx + 1)]
        for i in range(nx):
            for j in range(nz): q = [G[i][j], G[i + 1][j], G[i + 1][j + 1], G[i][j + 1]]; [fq(k, t, (0, 1, 0), mix(0xe0ae34, 0xf6d468, k.R()), jit=.08) for t in (q[:3], [q[0], q[2], q[3]])]
        for x, z, a, b in ((-.25, .08, .4, .4), (.02, .12, .55, .1), (.16, .11, .5, -.35), (-.15, -.04, 0., .3), (.08, -.05, .2, -.2), (.29, .04, .2, -.5)): coinf(k, (x, hh(x, z) - .004, z), .042, a, b, k.pick([0xf6cf52, 0xffdf7a, 0xe8b93a]))
        cup(k, (.2, H + .1, -.02), 1.1, -.3); cup(k, (-.25, H + .07, .0), 1., .45, 0x6ad8ff); [rev(k, [(0, 0), (r, r * .9), (r * .6, r * 1.4), (0, r * 1.4)], c, 5, m='g', p=p) for p, r, c in (((-.06, H + .085, .075), .04, 0xff4a5c), ((.07, H + .1, .03), .034, 0x4ac8ff), ((.3, H - .005, .1), .032, 0x5fe07a))]
        [pearl(k, p) for p in ((-.105, H + .07, .12), (-.14, H + .045, .16), (-.17, H + .03, .2), (-.19, H - .01, .243), (-.2, H - .058, .244), (-.185, H - .104, .244), (-.145, H - .128, .244), (-.107, H - .1, .244), (-.094, H - .053, .244), (-.09, H - .005, .243))]
    for x, z, r, h in ((.43, .25, .12, .1), (-.4, .27, .1, .075)): rev(k, [(r, 0), (r * .62, h * .62), (0, h)], 0xeec04a, 7, 0xd9a530, p=(x, 0, z)); coinf(k, (x + .02, h * .6, z + .045), .04, .55, -.15)
    [coinf(k, (x, 0, z), .042) for x, z in ((.2, .33), (-.2, .34), (-.04, .3), (.5, .06), (-.49, .1))]; [pearlg(k, p) for p in ((.12, .5, .02), (-.2, .47, .08), (.43, .13, .28))]
def pearlg(k, p, r=.016): rev(k, [(0, -r), (r, 0), (0, r)], 0xfff6c8, 4, m='g', p=p, jit=0)   # Glanzpunkt
def cup(k, p, s=1., rz=0., gem=0xff5a6a):
    """Kelch mit 6 Seiten"""
    with k.at(p, 0, s, 0, rz): rev(k, [(.045, 0), (.013, .03), (.014, .07), (.05, .1), (.056, .165), (.03, .12), (0, .115)], GOLD, 6); fq(k, [(0, .118, .0525), (.013, .134, .0535), (0, .15, .0545), (-.013, .134, .0535)], (0, 0, 1), gem, 'g')
WATER = {f.__name__: lift(f, .5, .6) for f in (bridge_s0, bridge_p0, bridge_s1, bridge_p1)} | {'a_croc': lift(a_croc, .16, .5), 'fish': lift(fish, 0, 0)}
BEASTS = {f.__name__: U(f) for f in (u_wolf, u_puma, a_bison)}
BITS = {f.__name__: nocull(f) for f in (p_ball, p_dart, p_bomb)} | {'treasure': treasure, 'camp': camp, 'wreck': wreck, 'bones': bones}
GEAR = {f.__name__: U(f) for f in (s_can, s_bomb, c_shot, c_stones, c_bolts, t_wisch)}
MEN = {f.__name__: U(f) for f in (u_worker_f4, u_spear_f4, u_archer_f4, u_sword_f4, u_worker_f5, u_spear_f5, u_archer_f5, u_sword_f5, u_worker_f6, u_spear_f6, u_archer_f6, u_sword_f6, u_f4, u_f5, u_f6, u_gunner, u_keg, u_musk, u_skirm, u_gren, u_drag, u_f7)}
GANG = {f.__name__: U(f) for f in (u_bandit, u_bandbow, u_chief)} | {'den': den, 'hoard': hoard, 'd_flag': d_flag}
def solo(f):
    """Doppelseitige Flächen (Segel, Fahnen, Federn) bekommen je Seite eigene Ecken: Vorder- und Rückseite auf denselben Ecken hält der GLB-Export für doppelt und wirft die Rückseite weg"""
    def g(k):
        f(k)
        for V, F, *_ in k.L.values():
            S = set()
            for i, q in enumerate(F):
                if frozenset(q) in S: n = len(V); V.extend([V[a] for a in q]); F[i] = list(range(n, n + len(q)))
                else: S.add(frozenset(q))
    return g
ALL = {n: solo(f) for n, f in (SHIPS | WATER | GEAR | MEN | BEASTS | BITS | GANG).items()}
