# Neuer Bildstil: Truppen von Aldermark von Grund auf neu modelliert (rund, weich schattiert, gemalte Verläufe). Gebaut wird in Spielachsen wie in units.py.
#   Blender -b --factory-startup --python bannermark/blender/stil.py      danach: node bannermark/tools/pack.mjs st0 sh0
# Zwei Fassungen je Figur: st0.glb (weit weg, sparsam) und sh0.glb (nah). Namen st_u_… / sh_u_…, js/assets.js legt sie über u_… / hi_u_… (nur mit STIL.on) und glättet die Flächen (glatt in js/stil.js).
# Gelenke: leg0/leg1 Hüfte (±HX, HIP), armR/armL Schulter (±SX, SHO); Reiter leg0..3 = Pferdebeine. Waffen zeigen in Ruhe nach oben, pose.js dreht den Arm um x.
import sys, os, bpy, math, contextlib; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', '..', 'eonvale', 'blender')); sys.path.insert(0, HERE)
from kit import Kit, export, rgb, tint, mix, lin, PI, TAU, Vector
from common import T
HIP, SHO, HX, SX, UP = .27, .495, .056, .121, .05      # UP: so viel länger sind die Beine des Fußvolks, der Oberkörper rückt mit
HAUT, HAUT2 = 0xe2a077, 0xc98558; LED, LED2, LED3 = 0x8a5a34, 0x5f3b22, 0xa8713f; STAHL, STAHL2 = 0xa3adb8, 0x747d88; GOLD = 0xe8b23c; HOLZ, HOLZ2 = 0x8a5a32, 0x6a4225; LEIN = 0xeadfc4; BRAUN, SCHWARZ, ROTB = 0x6e4223, 0x3a2519, 0xa2562a; GRUEN, GRUEN2 = 0x4f7a3a, 0x3c5f2e
HAAR = [(.5, .01, .5 * b) for b in (1., .7, .45, .27)]      # Kennfarben: Haar für alle, Bart A, B, C
# Farbmarken: Farben, die es sonst nicht gibt (Rot oder Blau genau 0). marken in js/stil.js macht daraus die echte Farbe und den richtigen Stoff; tint() darf man anwenden, mix() nicht
M_GOLD, M_BRONZE, M_KUPFER, FELL_BRAUN, FELL_GRAU, FELL_HELL = [(0., .5, .5 * a * a) for a in (1., .85, .7, .55, .4, .25)]      # Metall glänzt immer, Fell zottelt
HAUT_OLIV, HAUT_BRAUN, HAUT_ROTBRAUN, HAUT_DUNKEL, HAUT_TIEF = [(.5, .5 * a * a, 0.) for a in (1., .85, .7, .55, .4)]      # bleiben auch im Schatten Haut (dunkle Farbzahlen hielte das Spiel für Leder)
FEIN = [True]
q = lambda a, b: a if FEIN[0] else b
SPAR = [False]      # Figuren: Seitenzahl nach Dicke (Obergrenzen in STIL.md). bauen schaltet es ein, für Gebäude bleibt es aus
def seiten(n, r, gleich=0):
    """So viele Seiten braucht ein Rohr der Dicke r höchstens: dünne Riemen 4, Arme 10, Rumpf 17 (nah)"""
    if SPAR[0] and gleich: return min(n, q(9, 5))
    return n if not SPAR[0] else min(n, max(4, round(5.4 + r * 92)) if FEIN[0] else max(3, round(3.6 + r * 36)))
def halb(P): return P if FEIN[0] or not SPAR[0] else [*P[:-1:2], P[-1]]      # fern: nur jeder zweite Ring
def stufen(s, n): return s if not SPAR[0] else min(s, 2 if FEIN[0] else 1)
def faces(k, V, F, C, m='v'):
    """Flächen mit eigener Farbe je Fläche (linear)"""
    v, f, col, mat = k.L[k.cur]; n = len(v); M = k.st[-1]; D = [[p[i] for p in V] for i in range(3)]; e = sorted((max(a) - min(a)) * s for a, s in zip(D, M.to_scale())); vars(k).setdefault('stuecke', []).append((k.cur, len(f), len(F), abs(e[1] * e[2]), sum(len(g) - 2 for g in F), getattr(k, 'schutz', 0))); fl = M.determinant() < 0; v.extend((M @ Vector(p))[:] for p in V)
    for g, c in zip(F, C): f.append([n + a for a in (reversed(g) if fl else g)]); col.append(tuple(min(1, x) for x in c)); mat.append(m)
def cr(a, b, c, d, t): return tuple(.5 * (2 * y + (z - x) * t + (2 * x - 5 * y + 4 * z - w) * t * t + (3 * y - x - 3 * z + w) * t ** 3) for x, y, z, w in zip(a, b, c, d))
def duenn(S, tol):
    """Punkte weglassen, die auf der Linie zwischen ihren Nachbarn liegen (Lage und Dicke); gibt die Nummern der übrigen"""
    def weg(a, b):
        if b - a < 2: return []
        A, B = S[a], S[b]; m, e = a, 0
        for i in range(a + 1, b):
            d = sum((y - x) ** 2 for x, y in zip(A[:3], B[:3])); t = sum((S[i][j] - A[j]) * (B[j] - A[j]) for j in range(3)) / d if d > 1e-9 else (i - a) / (b - a); f = max(math.dist(S[i][:3], [x + (y - x) * t for x, y in zip(A[:3], B[:3])]), 0, *(abs(S[i][j] - A[j] - (B[j] - A[j]) * t) for j in range(3, len(A))))
            if f > e: m, e = i, f
        return weg(a, m) + [m] + weg(m, b) if e > tol else []
    return [0] + weg(0, len(S) - 1) + [len(S) - 1]
def rohr(k, c, P, n=12, sub=3, m='v', g=(1., 1.), ends=(True, True), fold=None, up=(0, 0, 1)):
    """Weicher Schlauch durch P = [(x, y, z, rx, rz)]: rx quer, rz entlang up. g = Helligkeit von Anfang bis Ende, fold(t, Winkel) = Faktor auf den Radius"""
    rm = max(max(p[3], p[4]) for p in P); n, sub = q(n, max(5, round(n * .36))), stufen(q(sub, 1), n); n = seiten(n, rm, getattr(k, 'gleich', 0)) if not fold else min(n, q(26, 9)) if SPAR[0] else n; S = []; L = len(P)
    for i in range(L - 1):
        for j in range(sub): S.append(cr(P[max(0, i - 1)], P[i], P[i + 1], P[min(L - 1, i + 2)], j / sub))
    S.append(tuple(P[-1])); V, F, C = [], [], []; u = Vector(up); c = rgb(c); N = len(S); I = duenn(S, min(q(.0012, .0045), rm * .25)) if SPAR[0] and not getattr(k, 'gleich', 0) else range(N); W = [i / (N - 1) for i in I]; S = [S[i] for i in I]; N = len(S)
    for i, s in enumerate(S):
        a, b = Vector(S[max(0, i - 1)][:3]), Vector(S[min(N - 1, i + 1)][:3]); d = (b - a).normalized(); x = u.cross(d); x = x.normalized() if x.length > .05 else Vector((1, 0, 0)); z = d.cross(x); o = Vector(s[:3]); t = W[i]
        for w in range(n): h = w / n * TAU; f = fold(t, h) if fold else 1; V.append((o + x * (math.cos(h) * max(.001, s[3]) * f) + z * (math.sin(h) * max(.001, s[4]) * f))[:])
    for i in range(N - 1):
        t = (W[i] + W[i + 1]) / 2; e = g[0] + (g[1] - g[0]) * t
        for w in range(n): F.append((i * n + w, (i + 1) * n + w, (i + 1) * n + (w + 1) % n, i * n + (w + 1) % n)); C.append(tuple(y * e for y in c))
    for e, r, s in ((0, 0, ends[0]), (1, (N - 1) * n, ends[1])):
        if s: F.append(tuple(range(r, r + n)) if not e else tuple(reversed(range(r, r + n)))); C.append(tuple(y * g[e] for y in c))
    F = [tuple(reversed(f)) for f in F]; A, B = Vector(V[F[0][0]]), Vector(V[F[0][1]]); nn = (B - A).cross(Vector(V[F[0][2]]) - A); mitte = Vector(S[0][:3]) * .5 + Vector(S[1][:3]) * .5
    if nn.dot(A - mitte) < 0: F = [tuple(reversed(f)) for f in F]
    faces(k, V, F, C, m)
def kugel(k, c, p, d, n=12, m='v', g=(.82, 1.08), r=(0, 0, 0)):
    """Ellipsoid, unten dunkler"""
    d = d if isinstance(d, tuple) else (d, d, d); n = seiten(q(n, max(6, n // 2)), max(d)); h = max(q(4, 3) if SPAR[0] else 4, n // 2); dreh(k, c, [(math.sin(PI * i / h), -math.cos(PI * i / h)) for i in range(h + 1)], n, m, p, r, d, g)
def dreh(k, c, P, n=16, m='v', p=(0, 0, 0), r=(0, 0, 0), s=(1, 1, 1), g=(1., 1.), defo=None):
    """Drehkörper aus (Radius, Höhe); c = Farbe oder Liste je Ring, defo(Winkel, r, y) → (r, y)"""
    n = seiten(q(n, max(6, round(n * .4))), max(a for a, _ in P) * max(s)); V, F, C = [], [], []; cs = c if isinstance(c, list) else [c] * (len(P) - 1); W = [i / max(1, len(P) - 1) for i in range(len(P))]
    if SPAR[0]:      # gerade Stücke gleicher Farbe zusammenfassen
        I = [0]; j = 0; z = max(s); tol = min(q(.0012, .0045), max(a for a, _ in P) * z * .2) / z
        while j < len(P) - 1:
            e = j + 1
            while e < len(P) - 1 and cs[e] == cs[j]: e += 1
            I += [j + i for i in duenn([(a, b, 0) for a, b in P[j:e + 1]], tol)[1:]]; j = e
        cs = [cs[i] for i in I[:-1]]; W = [W[i] for i in I]; P = [P[i] for i in I]
    for R, y in P:
        for w in range(n): h = w / n * TAU; a, b = defo(h, R, y) if defo else (R, y); V.append((math.sin(h) * a, b, math.cos(h) * a))
    for i in range(len(P) - 1):
        e = g[0] + (g[1] - g[0]) * (W[i] + W[i + 1]) / 2; cc = tuple(x * e for x in rgb(cs[i]))
        for w in range(n):
            f = [i * n + w, i * n + (w + 1) % n, (i + 1) * n + (w + 1) % n, (i + 1) * n + w]
            if P[i][0] < 1e-4: f = [f[0], f[2], f[3]]
            elif P[i + 1][0] < 1e-4: f = f[:3]
            F.append(tuple(f)); C.append(cc)
    with k.at(p, r[1], s, r[0], r[2]): faces(k, V, F, C, m)
def platte(k, c, O, d, p=(0, 0, 0), r=(0, 0, 0), wolb=0., m='v', fase=.25, c2=None):
    """Gefaste Platte aus einem Umriss O in x/y, Dicke d nach z, wolb = Wölbung nach vorn (Schilde, Klingen)"""
    n = len(O); cx, cy = sum(a for a, _ in O) / n, sum(b for _, b in O) / n; V = []
    if SPAR[0] and not FEIN[0]:      # fern: ohne Fase
        V = [(x, y, z) for z in (-d / 2, d / 2) for x, y in O] + [(cx, cy, d / 2 + wolb), (cx, cy, -d / 2 + wolb * .6)]; a, b = rgb(c), rgb(c2 or tint(c, 1.18)); F, C = [], []
        for i in range(n): j = (i + 1) % n; F += [(i, j, n + j, n + i), (n + i, n + j, 2 * n), (j, i, 2 * n + 1)]; C += [tuple(x * .85 for x in a), mix(a, b, .35), tuple(x * .7 for x in a)]
        if sum(O[i][0] * O[(i + 1) % n][1] - O[(i + 1) % n][0] * O[i][1] for i in range(n)) < 0: F = [tuple(reversed(f)) for f in F]
        with k.at(p, r[1], 1, r[0], r[2]): faces(k, V, F, C, m)
        return
    for sc, z in ((1, -d / 2), (1, d / 2 - d * fase), (1 - fase * .28, d / 2)): V += [(cx + (x - cx) * sc, cy + (y - cy) * sc, z) for x, y in O]
    V += [(cx, cy, d / 2 + wolb), (cx, cy, -d / 2 + wolb * .6)]; A = sum(O[i][0] * O[(i + 1) % n][1] - O[(i + 1) % n][0] * O[i][1] for i in range(n)); F, C = [], []; a, b = rgb(c), rgb(c2 or tint(c, 1.18))
    for i in range(n):
        j = (i + 1) % n; F += [(i, j, n + j, n + i), (n + i, n + j, 2 * n + j, 2 * n + i), (2 * n + i, 2 * n + j, 3 * n), (j, i, 3 * n + 1)]; C += [tuple(x * .8 for x in a), b, a, tuple(x * .7 for x in a)]
    if A < 0: F = [tuple(reversed(f)) for f in F]
    with k.at(p, r[1], 1, r[0], r[2]): faces(k, V, F, C, m)
mt = lambda c: 't' if c == T else 'v'
@contextlib.contextmanager
def wichtig(k):
    """with wichtig(k): … – was hier gebaut wird, kürzt kuerzen() nie weg (Sehschlitz, Granate, Zeichen)"""
    a = getattr(k, 'schutz', 0); k.schutz = 1; yield; k.schutz = a
fern = lambda k: SPAR[0] and not FEIN[0] and not getattr(k, '_grob', 0)      # Fernfassung einer Figur; _grob: Mannschaft, die nur mitfährt (2 = in der Nahfassung)
@contextlib.contextmanager
def fern_fest(k, immer=False):
    """Wie wichtig(k), aber nur in der Fernfassung: Unterarm, Griff, Schaft, Spitze und Schneide bleiben stehen, sonst schwebt die Klinge vor der Hand. Stufe 2: auch mager() und grob() (stilextra_…) ziehen das Stück nicht zusammen. immer = auch bei der Mannschaft"""
    a = getattr(k, 'schutz', 0); k.schutz = 2 if fern(k) or immer and SPAR[0] and not FEIN[0] and getattr(k, '_grob', 0) != 2 else a; yield; k.schutz = a
def kuerzen(k, grenze):
    """Über der Obergrenze fallen die kleinsten Kleinteile weg (Schnallen, Nieten), nie Kopf und Hände. Gibt (vorher, nachher)"""
    n = t = sum(len(x) - 2 for _, F, _, _ in k.L.values() for x in F); weg = {}
    for cur, a, m, gr, d, fest in sorted(k.stuecke, key=lambda q: q[3]):
        if t <= grenze or gr > q(.006, .016): break
        if not fest and not cur.startswith(('leg', 'wheel')):      # Beine müssen untereinander gleich bleiben (pack.mjs)
            weg.setdefault(cur, set()).update(range(a, a + m)); t -= d
    for cur, w in weg.items(): v, *R = k.L[cur]; k.L[cur] = (v, *[[x for i, x in enumerate(l) if i not in w] for l in R])
    return n, t
# ---------- Körper ----------
RUMPF = [(.262, .084, .071, 0), (.305, .087, .074, .002), (.36, .102, .085, .006), (.42, .117, .091, .006), (.465, .119, .083, 0), (.498, .093, .067, -.004), (.52, .053, .049, -.004)]
def rad(y, dy=0):
    y -= dy; P = RUMPF
    for a, b in zip(P, P[1:]):
        if a[0] <= y <= b[0]: t = (y - a[0]) / (b[0] - a[0]); return tuple(a[i] + (b[i] - a[i]) * t for i in (1, 2, 3))
    return P[0][1:] if y < P[0][0] else P[-1][1:]
def rumpf(k, c=T, dy=0., w=1., saum=LEIN, rock=True, fold=None, guertel=LED2, kragen=LEIN, offen=True, rc=None):
    m = mt(c); rohr(k, c, [(0, y + dy, z, a * w, b * w) for y, a, b, z in RUMPF], 36 if fold else 20, 3, m, (.74, 1.06), fold=fold)
    wb = w * .9
    if rock:
        rc = rc or c; fold = lambda t, h: 1 + (1 - t) * .075 * math.cos(h * 9 + .6)
        rohr(k, rc, [(0, .178 + dy, .004, .14 * wb, .12 * wb), (0, .215 + dy, .003, .122 * wb, .104 * wb), (0, .25 + dy, 0, .104 * wb, .088 * wb), (0, .285 + dy, 0, .099 * wb, .084 * wb)], 36, 3, mt(rc), (.66, .98), fold=fold)
        if saum: rohr(k, saum, [(0, .176 + dy, .004, .1435 * wb, .1232 * wb), (0, .192 + dy, .004, .1355 * wb, .1165 * wb)], 36, 1, 'v', fold=lambda t, h: 1 + (1 - t * .1) * .075 * math.cos(h * 9 + .6))
    if guertel:
        rohr(k, guertel, [(0, .262 + dy, 0, .106 * wb, .091 * wb), (0, .268 + dy, 0, .111 * wb, .096 * wb), (0, .296 + dy, 0, .111 * wb, .096 * wb), (0, .302 + dy, 0, .106 * wb, .091 * wb)], 20, 1, 'v', (.9, 1.1))
        platte(k, GOLD, [(-.024, -.02), (.024, -.02), (.024, .02), (-.024, .02)], .014, (0, .282 + dy, .1 * wb)); q(1, 0) and platte(k, guertel, [(-.013, -.01), (.013, -.01), (.013, .01), (-.013, .01)], .012, (0, .282 + dy, .106 * wb))
        if q(1, 0): rohr(k, guertel, [(.03, .275 + dy, .102 * wb, .01, .004), (.042, .235 + dy, .112 * wb, .01, .004), (.046, .195 + dy, .124 * wb, .009, .004)], 6, 2)
    if kragen: rohr(k, kragen, [(0, .497 + dy, 0, .086 * w, .066 * w), (0, .512 + dy, 0, .08, .064), (0, .532 + dy, .002, .062, .054)], 16, 2, mt(kragen), (.85, 1.05))
    if offen and q(1, 0): platte(k, LEIN, [(-.02, .05), (0, -.045), (.02, .05)], .008, (0, .462 + dy, .088 * w), (-.16, 0, 0)); [rohr(k, LED2, [(-.016, .485 - i * .022 + dy, .092 * w, .003, .003), (.016, .478 - i * .022 + dy, .092 * w, .003, .003)], 5, 1) for i in range(2)]
def riemen(k, s=1, c=LED, w=.03, dy=0., n=12, o=.011, hinten=True):
    """Schultergurt über Brust (und Rücken), liegt auf dem Rumpf auf"""
    rohr(k, c, [(-s * .07, .484 + dy, .078, .003, .0135), (-s * .078, .512 + dy, .054, .0045, .015), (-s * .08, .525 + dy, .0, .0045, .016), (-s * .08, .512 + dy, -.05, .0045, .016), (-s * .078, .478 + dy, -.078, .0045, .016)][::1 if FEIN[0] or not SPAR[0] else 2], 8, 3, up=(1, 0, 0))
    for vorn in ((1, -1) if hinten else (1,)):
        V, F = [], []; n_ = q(n, 4 if SPAR[0] else 6)
        for i in range(n_ + 1):
            t = i / n_; y = .492 - .2 * t; x = s * (-.08 + .15 * t); nx, ny = .78 * s, .62
            for e in (-.5, .5):
                X, Y = x + nx * e * w, y + ny * e * w; a, b, z = rad(Y); z += vorn * b * math.sqrt(max(.03, 1 - min(1, X / a) ** 2)); V += [(X, Y + dy, z + vorn * o), (X, Y + dy, z - vorn * .004)]
        for i in range(n_): a, b = i * 4, i * 4 + 4; F += [(a, a + 2, b + 2, b), (a + 1, a, b, b + 1), (a + 2, a + 3, b + 3, b + 2)]
        A, B, C_ = (Vector(V[F[0][i]]) for i in (0, 1, 2)); flip = (B - A).cross(C_ - A).z * vorn < 0; F = [tuple(reversed(f)) for f in F] if flip else F; faces(k, V, F, [rgb(c)] * len(F))
def kopf(k, haut=HAUT, haar=None, bart='voll', dy=0., haare=True):
    """Kopf leicht im Nacken, damit man das Gesicht von oben sieht"""
    haar = HAAR[0]; fest = getattr(k, 'schutz', 0); k.schutz = 1
    with k.at((0, .525 + dy, 0), 0, 1.1, -.34):
        q(1, 0) and rohr(k, haut, [(0, -.03, 0, .04, .038), (0, .03, .002, .038, .037)], 10, 1, 'v', (.7, .8)); rohr(k, haut, [(0, .012, .014, .03, .032), (0, .03, .014, .053, .056), (0, .062, .01, .066, .068), (0, .1, .004, .071, .074), (0, .135, -.002, .062, .066), (0, .158, -.004, .034, .036)], 18, 3, 'v', (.9, 1.06))
        rohr(k, tint(haut, 1.04), [(0, .102, .07, .009, .008), (0, .088, .082, .0115, .0115), (0, .073, .088, .0155, .0135), (0, .064, .078, .012, .01)], 10, 2)
        for s in (1, -1):
            kugel(k, 0xf6f0e2, (s * .027, .0965, .0655), (.0138, .0085, .0095), 10, g=(1, 1)); kugel(k, 0x1c120c, (s * .0255, .0965, .0735), (.0068, .0078, .005), 8, g=(1, 1)); q(1, 0) and rohr(k, tint(haut, .86), [(s * .013, .1035, .073, .004, .005), (s * .028, .1065, .0725, .006, .0075), (s * .043, .1025, .064, .004, .005)], 7, 2); rohr(k, haar, [(s * .009, .1135, .078, .005, .006), (s * .029, .1205, .0755, .0074, .0072), (s * .051, .112, .058, .004, .0045)] if bart else [(s * .012, .117, .0765, .0025, .003), (s * .03, .123, .0735, .004, .004), (s * .05, .114, .058, .002, .0025)], 7, 2)
            q(1, 0) and (kugel(k, tint(haut, 1.0), (s * .07, .09, .0), (.011, .02, .014), 10), kugel(k, mix(haut, 0xe06a4a, .28) if min(rgb(haut)) > 0 else tint(haut, 1.12), (s * .037, .0735, .0515), (.02, .0145, .0125), 12, g=(1, 1.02)))
        q(1, 0) and rohr(k, tint(haut, .5), [(-.018, .047, .071, .003, .003), (0, .046, .0745, .0038, .0035), (.018, .047, .071, .003, .003)], 5, 1)
        if bart:
            for s in (1, -1): rohr(k, haar, [(0, .0615, .083, .011, .009), (s * .022, .057, .08, .012, .0098), (s * .043, .045, .064, .008, .008), (s * .053, .036, .053, .002, .002)], 9, 3, 'v', (1.15, .9), fold=lambda t, h: 1 + .09 * math.cos(h * 5))
        if bart and bart != 'schnurr':
            A, B, C_ = HAAR[1:]; z = lambda t, h: 1 + (.05 + .13 * t) * math.cos(h * 11 + .5 * math.sin(h * 3) + t * 2)
            rohr(k, A, [(0, .066, .028, .066, .044), (0, .04, .036, .065, .047), (0, .012, .043, .053, .039), (0, -.02, .05, .034, .027), (0, -.047, .054, .008, .007)][0 if FEIN[0] or not SPAR[0] else 1:], 34, 4, 'v', (1.15, .85), fold=z)
            if q(1, 0): [rohr(k, A, [(x, .044, .076 - abs(x) * .5, .003, .003), (x * .97, .022, .083 - abs(x) * .5, .0075, .006), (x * .85, .0, .088 - abs(x) * .5, .0085, .0065), (x * .5, -.036 + abs(x) * .5, .078 - abs(x) * .3, .002, .002)], 6, 3, 'v', (1.3, 1.)) for x in (-.038, -.02, .0, .02, .038)]
            rohr(k, B, [(0, .041, .066, .019, .013), (0, .022, .07, .024, .02), (0, -.004, .07, .016, .015), (0, -.032, .07, .003, .003)][0 if FEIN[0] or not SPAR[0] else 1:], 16, 3, 'v', (1.1, .9), fold=z)
            for s in (1, -1): rohr(k, C_, halb([(s * .061, .104, .028, .008, .012), (s * .059, .07, .031, .0105, .018), (s * .05, .044, .04, .0115, .019), (s * .042, .03, .047, .004, .007)]), 9, 3, 'v', (1.05, .9)); q(1, 0) and rohr(k, C_, [(s * .036, .046, .068, .009, .009), (s * .05, .05, .056, .009, .009), (s * .062, .066, .042, .003, .003)], 7, 2)
        if haare: rohr(k, haar, [(0, .03, -.03, .052, .04), (0, .07, -.026, .071, .054), (0, .1, -.02, .075, .062), (0, .118, -.016, .06, .05)], 20, 3, 'v', (.8, 1.15), fold=lambda t, h: 1 + .045 * math.cos(h * 10))
    k.schutz = fest
def hut(k, c, band=T, r=.138, feder=None, dy=0., hoch=.082):
    """Filzhut: geschwungene Krempe, hinten hoch, Krone mit Kniff"""
    with k.at((0, .65 + dy, -.05), 0, 1.06, -.42):
        w = lambda h, R, y: (R * (1 + .03 * math.cos(2 * h)) * (1 - max(0, R - .08) * 3.4 * max(0, math.cos(h)) ** 1.5), y + max(0, R - .075) * (.34 * math.cos(h) ** 2 * (1 if math.cos(h) < 0 else .16) + .42 * math.sin(h) ** 2)); d = tint(c, .62)
        dreh(k, [d, d, tint(c, 1.25), c, c], [(.06, -.008), (r * .8, -.008), (r, -.003), (r, .004), (r * .75, .003), (.07, .006)], 30, defo=w)
        kn = lambda h, R, y: (R * (1 - .1 * math.cos(h) * (y > hoch * .6)), y - (.02 * math.exp(-(math.sin(h) * R / .024) ** 2) if y > hoch * .85 else 0))
        dreh(k, c, [(.079, .0), (.0785, .024), (.0745, .05), (.068, hoch * .84), (.054, hoch), (.03, hoch + .004), (0, hoch - .004)], 24, g=(.88, 1.14), defo=kn); dreh(k, band, [(.079, .003), (.0825, .006), (.0815, .024), (.0775, .027)], 24, mt(band))
        if feder:
            for a, l, cc in feder: rohr(k, cc, [(.076, .012, .0, .004, .004), (.094, .055 * l, -.02, .012, .007), (.112, .105 * l, -.05, .0165, .007), (.122, .14 * l, -.095 - a, .004, .003)], 8, 3, 'v', (.8, 1.15))
def eisenhut(k, dy=0., c=STAHL):
    """Eisenhut mit Grat, Krempe und Nieten"""
    with k.at((0, .668 + dy, -.056), 0, 1.06, -.5):
        d = tint(c, .5); dreh(k, [d, d, tint(c, 1.2), c, c, tint(c, .8)], [(.06, -.018), (.1, -.02), (.136, -.033), (.139, -.027), (.11, -.008), (.085, .004), (.08, .008)], 28, defo=lambda h, R, y: (R * (1 - max(0, R - .08) * 4.6 * max(0, math.cos(h)) ** 1.5), y)); dreh(k, c, [(.081, .004), (.0815, .03), (.075, .055), (.06, .076), (.036, .09), (.012, .097), (.009, .108), (0, .112)], 24, g=(.82, 1.18)); rohr(k, tint(c, 1.2), [(0, .01, .083, .006, .005), (0, .05, .077, .006, .005), (0, .084, .05, .005, .005), (0, .097, .0, .005, .005), (0, .084, -.05, .005, .005), (0, .05, -.077, .006, .005), (0, .01, -.083, .006, .005)], 6, 2, up=(1, 0, 0)); dreh(k, LED, [(.0825, .006), (.0845, .008), (.0845, .018), (.082, .02)], 24)
        if q(1, 0): [kugel(k, 0xf0f2f4, (math.sin(a) * .122, -.0125, math.cos(a) * .122), .0055, 6) for a in [i / 10 * TAU for i in range(10)]]
def topfhelm(k, dy=0., c=STAHL):
    with k.at((0, .53 + dy, 0), 0, 1.06, -.14), wichtig(k):
        dreh(k, c, [(.05, -.02), (.073, -.005), (.08, .04), (.083, .09), (.079, .13), (.062, .162), (.034, .182), (0, .19)], 26, g=(.74, 1.16), s=(1, 1, 1.1)); rohr(k, tint(c, .85), [(0, .006, .078, .05, .016), (0, .045, .09, .058, .022), (0, .085, .09, .055, .016)], 14, 2, 'v', (.85, 1.1)); platte(k, 0x120d0a, [(-.056, -.0085), (.056, -.0085), (.056, .0085), (-.056, .0085)], .012, (0, .103, .0935)); platte(k, GOLD, [(-.008, -.05), (.008, -.05), (.011, .05), (-.011, .05)], .012, (0, .125, .096), (-.08, 0, 0)); dreh(k, GOLD, [(.0835, .088), (.0875, .091), (.087, .1), (.0825, .102)], 26, s=(1, 1, 1.1))
        if q(1, 0): [kugel(k, 0x1c1512, (x, y, .111 - abs(x) * .32), .0045, 6, g=(1, 1)) for x in (-.032, -.016, .016, .032) for y in (.03, .046)]
def busch(k, dy=0., c=T):
    """Federbusch, nach hinten fallend"""
    with k.at((0, .735 + dy, -.01)):
        dreh(k, GOLD, [(.018, -.012), (.015, .005), (.02, .012), (0, .014)], 10)
        for s, l in ((0, 1.1), (1, .92), (-1, .92)): rohr(k, c, [(0, .0, 0, .01, .012), (s * .016, .06 * l, .004, .02, .026), (s * .034, .096 * l, -.045, .024, .03), (s * .042, .075 * l, -.11, .022, .024), (s * .044, .01, -.15, .005, .006)], 12, 3, mt(c), (.72, 1.08), fold=lambda t, h: 1 + .1 * math.cos(h * 5 + t * 9))
def beine(k, hose=0x6b533c, stiefel=LED2, stulpe=LED, metall=None):
    fern = SPAR[0] and not FEIN[0]
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * HX, HIP, 0)), k.at((0, 0, 0), 0, (.94, (HIP + UP) / HIP, 1)):
            c, b = metall or hose, metall or stiefel; rohr(k, c, [(0, .02, 0, .05, .054), (s * .003, -.05, .006, .052, .054), (s * .004, -.115, .007, .043, .045), (s * .004, -.16, 0, .04, .042)][::2 if fern else 1], 14, 2, 'v', (.7, 1.0), (not fern,) * 2)
            rohr(k, b, [(s * .004, -.125, .002, .046, .048), (s * .004, -.17, -.002, .042, .046), (s * .004, -.215, -.002, .037, .042), (s * .004, -.25, .002, .038, .044)][::3 if fern else 1], 14, 2, 'v', (1.12, .9), (not fern,) * 2); rohr(k, b, [(s * .004, -.243, -.05, .02, .016), (s * .005, -.236, -.034, .036, .03), (s * .006, -.232, .005, .041, .036), (s * .009, -.242, .05, .044, .027), (s * .011, -.25, .084, .036, .018), (s * .011, -.254, .099, .016, .009)] if not fern else [(s * .004, -.243, -.05, .028, .024), (s * .006, -.232, .005, .042, .037), (s * .009, -.243, .055, .044, .026), (s * .011, -.253, .099, .018, .011)], 14, 3, 'v', (.9, 1.12), up=(0, 1, 0))
            q(1, 0) and platte(k, tint(b, .5), [(-.038, -.05), (.04, -.05), (.05, .05), (.036, .098), (-.022, .098), (-.036, .05)], .014, (s * .006, -.263, 0), (PI / 2, 0, 0)); rohr(k, tint(metall, 1.15) if metall else stulpe, [(s * .004, -.15, .001, .047, .05), (s * .004, -.145, .001, .053, .056), (s * .004, -.118, .002, .055, .058), (s * .004, -.112, .002, .048, .05)][1 if fern else 0:], 14, 1, 'v', (.85, 1.1), (not fern, True))
            if metall: kugel(k, tint(metall, 1.15), (s * .004, -.1, .042), (.032, .034, .02), 12)
            elif q(1, 0): rohr(k, LED3, [(s * .004, -.198, .0, .043, .047), (s * .004, -.19, .0, .044, .048), (s * .004, -.182, .0, .0425, .0465)], 14, 1)
def faust(k, H, s, c=HAUT, d=(0, 0, 1)):
    x, y, z = H; fest = getattr(k, 'schutz', 0); k.schutz = 1; kugel(k, c, H, (.031, .031, .034), 12)
    if q(1, 0):
        for i in range(4): yy = y + .02 - i * .0135; rohr(k, tint(c, 1.05), [(x + s * .022, yy, z + .012, .0085, .0085), (x + s * .008, yy, z + .032, .0092, .0092), (x - s * .014, yy, z + .03, .0088, .0088), (x - s * .023, yy, z + .012, .0075, .0075)], 5 if SPAR[0] else 7, 1 if SPAR[0] else 2, up=(0, 1, 0))
        rohr(k, tint(c, 1.05), [(x - s * .022, y + .014, z - .006, .01, .01), (x - s * .024, y + .026, z + .012, .0098, .0098), (x - s * .01, y + .03, z + .03, .008, .008)], 6 if SPAR[0] else 7, 2)
    k.schutz = fest
def arm(k, s, E, H, c=T, haut=HAUT, hand=None, kurz=True, schiene=LED, w=.94, auf=None):
    """Kräftiger Arm: Schulter, Ärmel bis über den Ellbogen, Unterarm mit Armschiene, Faust"""
    e, h = Vector(E), Vector(H); d = h - e; A = e + d * .12; B = e + d * .84; m = mt(c); pu = lambda a, r1, r2: (*a, r1 * w, r2 * w)
    kugel(k, c, (-s * .004, .0, 0), (.056 * w, .05 * w, .058 * w), 16, m, (.95, 1.06)); rohr(k, c, halb([pu(tuple(e * .05), .05, .053), pu(tuple(e * .25), .0535, .0555), pu(tuple(e * .5), .052, .053), pu(tuple(e * .85), .045, .046), pu(tuple(A), .042, .042)]), 14, 3, m, (1.06, .8))
    rohr(k, auf or LEIN, [pu(tuple(e + d * .06), .043, .043), pu(tuple(e + d * .1), .047, .047), pu(tuple(e + d * .2), .046, .046), pu(tuple(e + d * .24), .036, .036)][0 if FEIN[0] or not SPAR[0] else 1:], 14, 1, mt(auf or LEIN))
    with fern_fest(k): rohr(k, haut, [pu(tuple(e + d * .12), .034, .034), pu(tuple(e + d * .4), .037, .037), pu(tuple(e + d * .75), .029, .029), pu(H, .025, .025)][::1 if FEIN[0] or not SPAR[0] else 3], 12, 2, 'v', (.95, 1.03), ends=(not fern(k),) * 2)
    if schiene: rohr(k, schiene, [pu(tuple(e + d * .4), .036, .036), pu(tuple(e + d * .43), .0415, .0415), pu(tuple(e + d * .8), .035, .035), pu(tuple(e + d * .84), .029, .029)], 12, 1, 'v', (.95, 1.1)); q(1, 0) and [rohr(k, tint(schiene, .6), [pu(tuple(e + d * t), .0405, .0405), pu(tuple(e + d * (t + .05)), .0398, .0398)], 12, 1) for t in (.5, .68)]
    faust(k, H, s, hand or haut); return H
def schulter(k, s, c=STAHL, rand=None):
    """Gewölbte Schulterplatte mit Rand, sitzt auf dem Arm und dreht mit"""
    rand = rand or GOLD
    with k.at((s * .006, .012, 0), 0, 1, 0, -s * .42): dreh(k, [rand, c, c, c, c], [(.073, -.022), (.077, -.014), (.073, .008), (.058, .034), (.032, .05), (0, .056)], 18, s=(1, 1, 1.06), g=(.85, 1.15)); q(1, 0) and dreh(k, tint(c, .85), [(.058, -.045), (.069, -.04), (.07, -.018), (.06, -.014)], 18, s=(1, 1, 1.06))
def umhang(k, c=T, l=.34, dy=0., kragen=True, w=.118, off=0.):
    n, rows = q(16, 6), q(7, 3); V, F, C = [], [], []; cc = rgb(c)
    for side in (0, 1):
        for j in range(rows + 1):
            t = j / rows
            for i in range(n + 1): u = i / n * 2 - 1; f = 1 + .55 * t ** .9; a = math.cos(u * 10.5 + .5); V.append((u * w * f, .512 + dy - l * t - .016 * t * math.cos(u * 7) - .016 * abs(u) ** 3 * (1 - t), -.068 - off - .085 * t ** .85 + .045 * abs(u) ** 2.4 * (1 - .4 * t) + (.004 + .02 * t) * a + side * .008))
    Z = (rows + 1) * (n + 1)
    for side in (0, 1):
        for j in range(rows):
            for i in range(n): a = side * Z + j * (n + 1) + i; f = (a, a + n + 1, a + n + 2, a + 1); F.append(f if not side else tuple(reversed(f))); C.append(tuple(x * (.62 if side else 1.05 - .3 * j / rows) for x in cc))
    for i in range(n): a = rows * (n + 1) + i; F.append((a, Z + a, Z + a + 1, a + 1)); C.append(tuple(x * .9 for x in cc))
    A, B, D = (Vector(V[F[0][i]]) for i in (0, 1, 2)); F = [tuple(reversed(f)) for f in F] if (B - A).cross(D - A).z > 0 else F; faces(k, V, F, C, mt(c))
    if kragen: rohr(k, c, [(.03, .492 + dy, .088, .02, .018), (.088, .508 + dy, .05, .026, .024), (.094, .524 + dy, -.02, .026, .026), (.04, .534 + dy, -.066, .027, .027), (-.04, .534 + dy, -.066, .027, .027), (-.094, .524 + dy, -.02, .026, .026), (-.088, .508 + dy, .05, .026, .024), (-.03, .492 + dy, .088, .02, .018)], 12, 3, mt(c), up=(0, 1, 0)); kugel(k, GOLD, (0, .49 + dy, .1), (.016, .016, .009), 10)
# ---------- Waffen ----------
def schaft_(k, c, a, b, r):
    with fern_fest(k, True): rohr(k, c, [(*a, r, r), (*((a + b) / 2), r * 1.05, r * 1.05), (*b, r * .9, r * .9)], 8, 1, 'v', (.8, 1.1))
def schaft(k, H, L, tief, c=HOLZ, r=.0125, lehn=.1): a = Vector((H[0], H[1] - tief, H[2] - tief * lehn)); b = Vector((H[0], H[1] - tief + L, H[2] + (L - tief) * lehn)); schaft_(k, c, a, b, r); return b
def speer(k, H, L=.92, tief=.27):
    b = schaft(k, H, L, tief)
    with k.at(tuple(b), 0, 1, .1), wichtig(k): dreh(k, STAHL2, [(.015, -.05), (.019, -.045), (.016, .01), (.01, .03)], 10); platte(k, STAHL, [(0, .155), (-.026, .05), (-.019, .018), (0, .005), (.019, .018), (.026, .05)], .014, wolb=.005, c2=0xf2f5f8); dreh(k, T, [(.0165, -.1), (.021, -.095), (.021, -.065), (.0165, -.06)], 10, 't')
def hellebarde(k, H):
    b = schaft(k, H, 1.0, .28, HOLZ2, .0135)
    with k.at(tuple(b), PI / 2, 1, 0, 0), k.at((0, 0, 0), 0, 1, 0, .1), wichtig(k):
        platte(k, STAHL, [(0, .2), (-.016, .07), (-.02, .0), (-.085, .03), (-.1, .012), (-.02, -.05), (-.018, -.1), (.018, -.1), (.022, -.06), (.085, -.105), (.118, -.05), (.122, .0), (.105, .045), (.022, .0), (.016, .07)][::-1], .016, c2=0xf2f5f8); dreh(k, STAHL2, [(.016, -.13), (.02, -.125), (.02, -.02), (.014, .02)], 10); dreh(k, T, [(.016, -.2), (.022, -.195), (.022, -.15), (.016, -.145)], 10, 't')
def rundschild(k, p, r, ry, rx=0., C=T):
    with k.at(p, ry, 1, rx): dreh(k, [STAHL2, STAHL, tint(STAHL, 1.15), STAHL, C, C, C, C], [(r * .9, -.014), (r * 1.06, -.012), (r * 1.08, 0), (r * 1.03, .008), (r * .95, .006), (r * .75, .017), (r * .5, .026), (r * .3, .03), (0, .032)][:5] + [], 26, r=(PI / 2, 0, 0)); dreh(k, C, [(r * .97, .004), (r * .75, .016), (r * .5, .025), (r * .28, .03), (0, .031)], 26, 't', r=(PI / 2, 0, 0), g=(.86, 1.05)); dreh(k, HOLZ2, [(0, -.012), (r * .98, -.012)], 20, r=(PI / 2, 0, 0)); dreh(k, STAHL, [(r * .33, .026), (r * .34, .034), (r * .25, .05), (r * .12, .062), (0, .065)], 16, r=(PI / 2, 0, 0), g=(.8, 1.2)); q(1, 0) and [kugel(k, 0xf0f2f4, (math.sin(a) * r, math.cos(a) * r, .007), .0065, 6) for a in [i / 12 * TAU for i in range(12)]]
def stern(r, n=8, i=.42, ph=0.): return [(math.sin(ph + j * PI / n) * (r if j % 2 == 0 else r * i), math.cos(ph + j * PI / n) * (r if j % 2 == 0 else r * i)) for j in range(2 * n)]
def wappenschild(k, p, w, h, ry, rx=0.):
    O = [(-w, h), (-w * .5, h * 1.03), (0, h * 1.07), (w * .5, h * 1.03), (w, h), (w * 1.0, -h * .1), (w * .86, -h * .5), (w * .5, -h * .83), (0, -h * 1.05), (-w * .5, -h * .83), (-w * .86, -h * .5), (-w * 1.0, -h * .1)][::-1]
    with k.at(p, ry, 1, rx): platte(k, HOLZ2, [(x * 1.02, y * 1.01) for x, y in O], .012, (0, 0, -.015), wolb=.004); rohr(k, LED, [(-w * .7, 0, -.02, .012, .005), (0, 0, -.036, .012, .005), (w * .7, 0, -.02, .012, .005)], 6, 2, up=(0, 0, 1)); platte(k, GOLD, [(x * 1.09, y * 1.07) for x, y in O], .018, (0, 0, -.004), wolb=.012); platte(k, T, O, .016, (0, 0, .006), wolb=.022, m='t'); platte(k, GOLD, stern(w * .62)[::-1], .012, (0, h * .08, .027), wolb=.008)
def bogen(k, H, L=.37):
    with k.at(H, 0, 1, 0, .2):
        with fern_fest(k): rohr(k, LED3, [(0, -L, -.1, .007, .006), (0, -L * .86, -.088, .01, .009), (0, -L * .5, -.018, .0165, .0125), (0, -.05, .02, .0145, .0145), (0, .05, .02, .0145, .0145), (0, L * .5, -.018, .0165, .0125), (0, L * .86, -.088, .01, .009), (0, L, -.1, .007, .006)], 9, 3, up=(1, 0, 0))
        rohr(k, LED2, [(0, -.045, .021, .018, .018), (0, .045, .021, .018, .018)], 9, 1, up=(1, 0, 0)); rohr(k, 0xf2ead6, [(0, -L * .97, -.1, .0028, .0028), (0, L * .97, -.1, .0028, .0028)], 5, 1, up=(1, 0, 0)); [kugel(k, 0xf0e6cc, (0, e * L, -.1), .0115, 8) for e in (1, -1)]
def armbrust(k, H):
    with k.at((H[0] - .03, H[1] + .035, H[2] - .02), .1):
        rohr(k, HOLZ2, [(0, -.03, -.13, .014, .032), (0, -.012, -.06, .016, .024), (0, 0, .05, .018, .02), (0, .002, .25, .016, .017)], 10, 2, up=(0, 1, 0)); rohr(k, STAHL, [(-.2, .008, .11, .007, .006), (-.13, .008, .185, .013, .009), (0, .008, .225, .016, .012), (.13, .008, .185, .013, .009), (.2, .008, .11, .007, .006)], 9, 3, 'v', up=(0, 1, 0)); [rohr(k, 0xf2ead6, [(s * .2, .01, .11, .003, .003), (0, .024, .02, .003, .003)], 5, 1) for s in (1, -1)]; rohr(k, HOLZ, [(0, .026, .02, .005, .005), (0, .026, .25, .005, .005)], 6, 1); platte(k, STAHL, [(0, .035), (-.011, 0), (.011, 0)][::1], .008, (0, .026, .25), (PI / 2, 0, 0)); rohr(k, LED, [(0, .002, .2, .021, .021), (0, .002, .228, .021, .021)], 9, 1)
def koecher(k, dy=0., n=6):
    with k.at((.062, .335 + dy, -.122), 0, 1, -.1, -.36):
        dreh(k, [LED, GOLD, LED, LED, LED3, LED3, 0x2a1b12], [(0, -.12), (.034, -.118), (.036, -.1), (.039, .0), (.044, .09), (.049, .092), (.049, .112), (0, .1)], 14, g=(.8, 1.1))
        for i in range(q(n, 3)): a = i * 2.4; x, z = math.sin(a) * .024, math.cos(a) * .024; rohr(k, HOLZ, [(x, .09, z, .004, .004), (x * 1.3, .165, z * 1.3, .004, .004)], 5, 1); platte(k, 0xf6efdf if i % 3 else T, [(-.013, 0), (.013, 0), (.013, .04), (0, .05), (-.013, .04)], .006, (x * 1.3, .145, z * 1.3), (0, a, 0), m='v' if i % 3 else 't')
def tasche(k, s=-1, dy=0.): rohr(k, LED, [(s * .112, .2 + dy, .03, .02, .026), (s * .116, .225 + dy, .032, .028, .036), (s * .112, .255 + dy, .03, .024, .032)], 10, 2, 'v', (.8, 1.1)); platte(k, LED2, [(-.03, -.016), (.03, -.016), (.03, .018), (-.03, .018)], .014, (s * .136, .247 + dy, .034), (0, s * 1.45, 0)); kugel(k, GOLD, (s * .144, .237 + dy, .034), .006, 6)
def rolle(k, dy=0., c=LEIN): rohr(k, c, [(-.115, .43 + dy, -.118, .03, .03), (-.105, .432 + dy, -.118, .042, .042), (.105, .432 + dy, -.118, .042, .042), (.115, .43 + dy, -.118, .03, .03)], 14, 1, mt(c), up=(0, 1, 0)); [rohr(k, LED2, [(s * .06 - .009, .432 + dy, -.118, .046, .046), (s * .06 + .009, .432 + dy, -.118, .046, .046)], 14, 1, up=(0, 1, 0)) for s in (1, -1)]
# ---------- Truppen ----------
ER, HR = (.04, -.12, .0), (.035, -.155, .13); EL, HL = (-.045, -.12, .005), (-.02, -.15, .135)
def rechts(k, waffe, **kw):
    sp = kw.pop('platte', None)
    with k.part('armR', (SX, SHO, 0)): waffe(k, arm(k, 1, kw.pop('E', ER), kw.pop('H', HR), **kw)); sp and schulter(k, 1, sp)
def links(k, waffe=None, **kw):
    sp = kw.pop('platte', None)
    with k.part('armL', (-SX, SHO, 0)): H = arm(k, -1, kw.pop('E', EL), kw.pop('H', HL), **kw); waffe and waffe(k, H); sp and schulter(k, -1, sp)
KETTE, STEPP = 0x767f89, 0xcdb98c
def kettenhaube(k):
    """Kettenhaube mit Kragen auf den Schultern, Gesicht frei, darüber spitze Beckenhaube"""
    ri = lambda t, h: 1 + .018 * math.cos(h * 18) * math.cos(t * 40)
    rohr(k, KETTE, [(0, .452, -.002, .132, .1), (0, .482, -.003, .128, .098), (0, .515, -.004, .1, .082), (0, .54, -.004, .078, .07)], 30, 4, 'v', (.72, 1.1), fold=lambda t, h: 1 + (1 - t) ** 3 * .05 * math.cos(h * 12) + .012 * math.cos(h * 20))
    with k.at((0, .525, 0), 0, 1.1, -.34):
        n, m = q(26, 12), q(9, 4); V, F, C = [], [], []
        for j in range(m + 1):
            t = j / m; y = -.02 + .15 * t; R = .062 + .028 * math.sin(min(1, t * 1.25) * PI / 2); a0 = .62 + .34 * math.sin(t * PI)
            for i in range(n + 1): a = a0 + (TAU - 2 * a0) * i / n; e = .006 if i in (0, n) else 0; V.append((math.sin(a) * (R + e), y, math.cos(a) * (R + e) * 1.02 - .004))
        for j in range(m):
            for i in range(n): a = j * (n + 1) + i; F.append((a, a + 1, a + n + 2, a + n + 1)); C.append(tuple(x * (.85 + .3 * ((i + j) % 2) * .4 + .15 * j / m) for x in rgb(KETTE)))
        faces(k, V, F, C); faces(k, V, [tuple(reversed(f)) for f in F], [tuple(x * .4 for x in c) for c in C]); rohr(k, KETTE, [(-.05, .02, .062, .012, .012), (0, -.008, .072, .014, .014), (.05, .02, .062, .012, .012)], 9, 3)
        with k.at((0, .108, -.012), 0, 1, -.1): dreh(k, [tint(STAHL, .8), tint(STAHL, 1.2), STAHL, STAHL, STAHL, STAHL, STAHL], [(.086, -.004), (.092, .0), (.0925, .012), (.0885, .016), (.082, .05), (.06, .09), (.03, .122), (0, .146)], 26, g=(.8, 1.15)); rohr(k, tint(STAHL, 1.15), [(0, .014, .0905, .006, .005), (0, .05, .083, .005, .005), (0, .09, .061, .005, .005), (0, .14, .008, .004, .004)], 6, 2, up=(1, 0, 0)); q(1, 0) and [kugel(k, GOLD, (math.sin(a) * .0925, .006, math.cos(a) * .0925), .005, 6) for a in [i / 9 * TAU for i in range(9)]]
def sword(k):
    rohr(k, KETTE, [(0, .142, .003, .125, .11), (0, .18, .003, .117, .101), (0, .22, .002, .105, .09)], 30, 2, 'v', (.6, .95), fold=lambda t, h: 1 + (1 - t) * .05 * math.cos(h * 12)); rumpf(k, kragen=None, offen=False, saum=GOLD); riemen(k, 1); platte(k, GOLD, stern(.03)[::-1], .009, (0, .4, .099), (-.06, 0, 0), wolb=.004); kopf(k, HAUT, None, 'voll', haare=False); kettenhaube(k); beine(k, 0x5d5148); tasche(k); umhang(k, T, .24, kragen=False, w=.1, off=.022)
    rechts(k, hellebarde, c=KETTE, auf=T, platte=STAHL); links(k, None, E=(-.05, -.12, -.005), H=(-.035, -.215, .055), c=KETTE, auf=T, platte=STAHL)
def spear(k, stufe=0):
    rumpf(k); riemen(k, 1); kopf(k, HAUT2, None, 'voll'); beine(k); tasche(k); rolle(k, c=LEIN)
    (eisenhut(k), umhang(k, T, .3)) if stufe else hut(k, 0x8f5630, T, feder=[(0, 1, 0xf2e6c8), (.02, .8, 0x9cc24a)]); kw = dict(platte=STAHL) if stufe else {}
    rechts(k, speer, haut=HAUT2, **kw); links(k, lambda k, H: rundschild(k, (-.045, H[1] + .0, H[2] + .045), .158, -.42, -.12), haut=HAUT2, **kw)
def archer(k, stufe=0):
    rumpf(k, kragen=None); riemen(k, 1); kopf(k, HAUT, None, 'voll'); hut(k, 0x5d8742, T, .134, [(0, 1.1, 0xd8482e if stufe else 0xf2e6c8)], hoch=.076); beine(k, 0x6a5638); umhang(k, GRUEN, .33); koecher(k); tasche(k)
    with k.part('armR', (SX, SHO, 0)):
        H = arm(k, 1, (.07, -.095, -.02), (-.04, -.06, .11), c=GRUEN, auf=GRUEN2); rohr(k, HOLZ, [(H[0] + .01, H[1], H[2] - .03, .005, .005), (H[0] - .2, H[1] + .014, H[2] + .28, .005, .005)], 6, 1); stufe and schulter(k, 1, LED, LED3)
    with k.part('armL', (-SX, SHO, 0)): bogen(k, arm(k, -1, (-.04, -.065, .1), (-.006, -.05, .225), c=GRUEN, auf=GRUEN2)); stufe and schulter(k, -1, LED, LED3)
def xbow(k):
    """Gesteppter Waffenrock, Wappenstreifen in Spielerfarbe, großer Setzschild auf dem Rücken, keine Schulterplatten"""
    st = lambda t, h: 1 + .022 * abs(math.cos(h * 9)) ** .5; rumpf(k, STEPP, kragen=STEPP, offen=False, fold=st, rc=STEPP, saum=LED3)
    for vz in (1, -1):
        for y0, y1, z0, z1 in ((.3, .5, .087, .084), (.17, .265, .121, .096)):
            z = vz * .5 * (z0 + z1); rohr(k, T, [(0, y0, vz * z0, .052, .006), (0, (y0 + y1) / 2, vz * ((z0 + z1) / 2 + (.012 if y0 > .25 else 0)), .05, .006), (0, y1, vz * z1, .046, .006)], 8, 2, 't', (.8, 1.05))
    platte(k, GOLD, stern(.032)[::-1], .009, (0, .405, .106), (-.06, 0, 0), wolb=.004); kopf(k, HAUT, None, 'voll'); eisenhut(k); dreh(k, T, [(.098, .5), (.104, .512), (.092, .536), (.07, .548), (.06, .55)], 20, 't', g=(.75, 1.05), defo=lambda h, R, y: (R * (1 + .05 * math.cos(h * 7)), y)); beine(k); tasche(k, 1); wappenschild(k, (0, .33, -.14), .145, .215, PI, .06)
    kw = dict(c=STEPP, auf=T); rechts(k, armbrust, H=(.0, -.15, .12), **kw); links(k, None, E=(-.045, -.12, .03), H=(.045, -.14, .185), **kw)
def worker(k, frau=0):
    c = T; rumpf(k, c, guertel=LED2, rock=True, saum=LEIN); beine(k, 0x77603f); platte(k, LED3 if not frau else LEIN, [(-.07, -.11), (.07, -.11), (.055, .1), (-.055, .1)], .012, (0, .228, .113), (-.14, 0, 0))
    if frau: kopf(k, HAUT, ROTB, None); rohr(k, HAAR[0], [(.0, .6, -.07, .028, .028), (.02, .54, -.1, .027, .025), (.01, .46, -.115, .021, .02), (.015, .4, -.118, .008, .008)], 12, 3); dreh(k, T, [(.07, -.03), (.086, .0), (.09, .035), (.082, .07), (.055, .098), (0, .108)], 22, 't', (0, .635, -.058), (-.62, 0, 0), g=(.8, 1.05)); rohr(k, HAAR[0], [(0, .69, .002, .011, .014) if s_ == 0 else (s_ * .066, .668, -.012, .008, .014) for s_ in (-1, 0, 1)], 10, 3)
    else: kopf(k, HAUT2, None, 'voll'); hut(k, 0xdcb45a, T, .15, hoch=.07)
    for s, n in ((1, 'armR'), (-1, 'armL')):
        with k.part(n, (s * SX, SHO, 0)): arm(k, s, (s * .035, -.105, .0), (s * .01, -.21, .045), c=LEIN if frau else T, auf=LEIN, haut=HAUT if frau else HAUT2, schiene=None)
# ---------- Reiter: Sitz .235 höher als zu Fuß ----------
DY, SZ = .245, -.02
def pferd(k, c=0x9a5d31, maehne=0x3c2416, decke=False):
    """Pferd mit Brust, Kruppe, geschwungenem Hals, Kopf, Mähne, Schweif"""
    rohr(k, c, [(0, .44, -.3, .045, .05), (0, .445, -.27, .092, .092), (0, .435, -.18, .118, .118), (0, .42, -.05, .112, .114), (0, .42, .08, .114, .118), (0, .432, .19, .108, .12), (0, .445, .26, .07, .085), (0, .45, .285, .03, .04)], 20, 3, 'v', (.95, 1.05), up=(0, 1, 0))
    rohr(k, c, [(0, .45, .17, .078, .105), (0, .53, .245, .064, .088), (0, .62, .3, .052, .072), (0, .7, .335, .045, .06), (0, .74, .35, .03, .042)], 16, 3, 'v', (.95, 1.08)); rohr(k, c, [(0, .745, .31, .03, .034), (0, .735, .345, .049, .054), (0, .695, .4, .044, .049), (0, .645, .45, .033, .037), (0, .607, .487, .034, .034), (0, .592, .502, .02, .02)], 16, 3, 'v', (1.06, .95), up=(0, 1, 0)); rohr(k, 0x3a2820 if c != 0xe9e4da else 0xb89a90, [(0, .618, .475, .0345, .034), (0, .6, .495, .0335, .031), (0, .588, .506, .016, .015)], 14, 2, up=(0, 1, 0))
    if not decke: platte(k, 0xf4ecdc, [(0, .06), (-.014, .02), (-.009, -.06), (.009, -.06), (.014, .02)][::-1][::-1], .01, (0, .7, .435), (-.72, 0, 0))
    for s in (1, -1): rohr(k, c, [(s * .026, .765, .325, .013, .01), (s * .031, .8, .325, .0135, .008), (s * .03, .832, .332, .003, .003)], 8, 2); kugel(k, 0x160e0a, (s * .041, .71, .395), (.008, .011, .011), 8, g=(1, 1.2)); q(1, 0) and kugel(k, 0x160e0a, (s * .02, .607, .5), (.006, .006, .006), 6)
    rohr(k, maehne, [(0, .8, .33, .016, .02), (0, .765, .29, .02, .034), (.008, .68, .25, .022, .04), (.012, .59, .19, .022, .04), (.006, .53, .12, .012, .02)], 12, 3, 'v', (1.2, .9), fold=lambda t, h: 1 + .12 * math.cos(h * 3 + t * 22)); rohr(k, maehne, [(0, .8, .335, .02, .014), (.004, .765, .385, .02, .012), (0, .72, .415, .005, .005)], 9, 2)
    rohr(k, maehne, [(0, .5, -.28, .022, .022), (0, .49, -.345, .034, .034), (.01, .39, -.39, .044, .04), (0, .25, -.385, .036, .03), (0, .17, -.37, .006, .006)], 14, 3, 'v', (1.15, .85), fold=lambda t, h: 1 + .1 * math.cos(h * 6 + t * 5))
    z = LED2; rohr(k, z, [(0, .64, .46, .039, .043), (0, .632, .468, .038, .042)], 12, 1, up=(0, 1, 0)); rohr(k, z, [(0, .722, .372, .051, .056), (0, .713, .381, .05, .055)], 12, 1, up=(0, 1, 0)); [rohr(k, z, [(s * .038, .636, .455, .004, .006), (s * .07, .6, .32, .004, .006), (s * .06, .6, .18, .004, .006), (s * .02, .6, .09, .004, .006)], 5, 2) for s in (1, -1)]
    for i, (s, v) in enumerate(((1, 1), (-1, 1), (1, -1), (-1, -1))):
        with k.part(f'leg{i}', (s * .075, .36, v * .19)):
            k.gleich = 1      # Vorder- und Hinterbeine brauchen gleich viele Punkte (pack.mjs)
            hu = 0xf1e9da if c == 0x9a5d31 or c == 0xe9e4da else 0x2a1b14; P = [(0, .05, 0, .05, .066), (0, -.03, .0, .046, .058), (0, -.11, .004, .031, .036), (0, -.15, .004, .0285, .032), (0, -.22, 0, .02, .022), (0, -.285, 0, .025, .027)] if v > 0 else [(0, .06, .01, .056, .088), (0, -.03, .005, .05, .07), (0, -.1, -.018, .031, .038), (0, -.15, -.032, .027, .032), (0, -.22, -.02, .02, .023), (0, -.285, -.01, .025, .027)]
            rohr(k, c, halb(P), 12, 2, 'v', (1.02, .8)); b = P[-1]; rohr(k, hu, halb([(b[0], -.235, b[2], .0235, .0255), (b[0], -.29, b[2], .032, .034), (b[0], -.322, b[2] + .002, .034, .037)]), 12, 2, 'v', (1.05, .9), fold=lambda t, h: 1 + .06 * math.cos(h * 7)); rohr(k, 0x2c1e16, [(b[0], -.316, b[2] + .003, .031, .034), (b[0], -.359, b[2] + .012, .039, .043)], 12, 1, 'v', (1.3, .9)); k.gleich = 0
def schabracke(k, c=T, saum=GOLD):
    """Lange Pferdedecke des Ritters, Falten am Saum"""
    n, rows = q(44, 18), q(6, 3)
    for cc, a0, a1, o in ((c, 0., 1., 0.), (saum, .93, 1.02, .005)):
        V, F, C = [], [], []; R = rows if cc == c else 1
        for j in range(R + 1):
            t = a0 + (a1 - a0) * j / R
            for i in range(n + 1):
                h = (i / n) * TAU; sx, cz = math.sin(h), math.cos(h); lz = .335 * (1 if cz > 0 else 1.0); e = (abs(sx) ** 2.6 + abs(cz) ** 2.6) ** (-1 / 2.6); r = min(1, .18 + 1.1 * math.sin(min(1, t * 2.6) * PI / 2)); f = 1 + .05 * max(0, t - .3) * math.cos(h * 15); V.append((sx * e * (.142 + .026 * t) * r * f + sx * o, .556 - .1 * min(1, t * 2.2) ** 2 - .29 * max(0, t - .18), cz * e * (lz + .01 * t) * min(1, r * 1.0) * f - .01 + cz * o))
        for j in range(R):
            for i in range(n): a = j * (n + 1) + i; F.append((a, a + n + 1, a + n + 2, a + 1)); C.append(tuple(x * (1.04 - .34 * j / R) for x in rgb(cc)))
        N0 = len(V); V += V[:]; F += [tuple(N0 + a for a in reversed(f)) for f in F]; C += [tuple(x * .5 for x in c_) for c_ in C]; faces(k, V, F, C, mt(cc))
    for s in (1, -1): platte(k, GOLD, stern(.058), .01, (s * .176, .33, -.17), (0, s * PI / 2, 0), wolb=.005)
    rohr(k, c, [(0, .5, .2, .09, .118), (0, .565, .262, .076, .1), (0, .64, .306, .063, .082), (0, .715, .337, .055, .068)], 18, 3, mt(c), (.8, 1.05), fold=lambda t, h: 1 + .03 * math.cos(h * 8)); rohr(k, saum, [(0, .712, .335, .057, .07), (0, .724, .34, .057, .07)], 16, 1)
def reitbeine(k, c, b, metall=None):
    for s in (1, -1):
        rohr(k, c, [(s * .05, .525, SZ - .01, .05, .05), (s * .125, .5, SZ + .055, .05, .05), (s * .163, .435, SZ + .085, .043, .043), (s * .166, .36, SZ + .06, .038, .04)], 14, 3, 'v', (1, .85)); rohr(k, b, halb([(s * .166, .385, SZ + .07, .045, .047), (s * .167, .31, SZ + .045, .038, .042), (s * .168, .262, SZ + .045, .036, .04)]), 14, 2, 'v', (1.1, .9)); rohr(k, b, [(s * .168, .255, SZ + .0, .03, .026), (s * .169, .252, SZ + .05, .038, .03), (s * .171, .248, SZ + .1, .036, .021), (s * .171, .245, SZ + .135, .014, .009)], 12, 2, up=(0, 1, 0)); rohr(k, LED2, [(s * .168, .47, SZ + .04, .006, .003), (s * .17, .24, SZ + .065, .006, .003)], 5, 1); rohr(k, STAHL2, [(s * .13, .225, SZ + .065, .006, .01), (s * .208, .225, SZ + .065, .006, .01)], 6, 1, up=(0, 1, 0)); metall and kugel(k, tint(metall, 1.12), (s * .165, .44, SZ + .118), (.036, .036, .024), 12)
def rossstirn(k, c=STAHL): rohr(k, c, [(0, .772, .352, .04, .022), (0, .735, .385, .05, .028), (0, .69, .43, .042, .022), (0, .64, .476, .032, .016)], 14, 3, 'v', (1.1, .9), up=(0, 1, .9)); dreh(k, GOLD, [(.014, 0), (.011, .02), (0, .05)], 8, p=(0, .752, .392), r=(.7, 0, 0)); busch_klein(k)
def busch_klein(k): rohr(k, T, [(0, .79, .33, .012, .012), (0, .86, .322, .024, .028), (0, .885, .28, .026, .028), (0, .855, .235, .006, .008)], 11, 3, 't', (.75, 1.06), fold=lambda t, h: 1 + .1 * math.cos(h * 5 + t * 8))
def sattel(k, c=LED): rohr(k, c, [(0, .53, -.16, .085, .03), (0, .555, -.135, .09, .035), (0, .535, -.06, .085, .03), (0, .535, .02, .08, .03), (0, .565, .07, .045, .035), (0, .57, .085, .02, .02)], 14, 2, 'v', (.9, 1.1), up=(0, 1, 0))
def knight(k):
    pferd(k, 0xe9e4da, 0xcfc4b2, True); schabracke(k); rossstirn(k); sattel(k)
    with k.at((0, 0, SZ)):
        rohr(k, STAHL, [(0, y + DY, z, a * 1.07, b * 1.09) for y, a, b, z in RUMPF], 22, 3, 'v', (.72, 1.15)); rohr(k, T, [(0, .2 + DY + .035, 0, .135, .12), (0, .285 + DY, 0, .105, .09)], 30, 2, 't', (.7, 1), fold=lambda t, h: 1 + (1 - t) * .06 * math.cos(h * 9)); rohr(k, LED2, [(0, .272 + DY, 0, .115, .099), (0, .298 + DY, 0, .115, .099)], 20, 1); platte(k, GOLD, [(-.024, -.02), (.024, -.02), (.024, .02), (-.024, .02)], .014, (0, .285 + DY, .101)); platte(k, T, [(-.055, -.07), (.055, -.07), (.075, .06), (-.075, .06)], .012, (0, .395 + DY, .104), (-.05, 0, 0), wolb=.006, m='t'); platte(k, GOLD, stern(.042)[::-1], .01, (0, .4 + DY, .116), (-.05, 0, 0), wolb=.005); dreh(k, tint(STAHL, .9), [(.088, .5), (.078, .515), (.07, .545), (.06, .55)], 20, p=(0, DY, 0)); topfhelm(k, DY); busch(k, DY); umhang(k, T, .33, DY)
    reitbeine(k, STAHL2, STAHL, STAHL)
    with k.part('armR', (SX * 1.03, SHO + DY, SZ)):
        H = arm(k, 1, (.045, -.115, .0), (.045, -.15, .125), c=STAHL2, auf=STAHL, haut=STAHL2, hand=STAHL, schiene=STAHL); a = Vector((H[0], H[1] - .26, H[2] - .03)); b = Vector((H[0], H[1] + .84, H[2] + .09)); rohr(k, T, [(*a, .016, .016), (H[0], H[1] - .06, H[2] - .006, .02, .02), (H[0], H[1] + .07, H[2] + .007, .0235, .0235), (*b, .011, .011)], 10, 2, 't')
        with k.at((H[0], H[1] + .035, H[2] + .003), 0, 1, .11): dreh(k, [STAHL2, GOLD, STAHL, STAHL], [(.02, .0), (.052, -.006), (.054, .002), (.036, .03), (.021, .065)], 16)
        with k.at(tuple(b), 0, 1, .11), wichtig(k): dreh(k, STAHL, [(.013, -.01), (.019, .01), (.0, .085)], 8); platte(k, T, [(.01, -.02), (.01, -.13), (-.11, -.1), (-.19, -.075)][::-1], .006, (0, 0, -.01), (0, PI / 2 + PI, 0), m='t')
        schulter(k, 1, STAHL)
    with k.part('armL', (-SX * 1.03, SHO + DY, SZ)): H = arm(k, -1, (-.05, -.115, .0), (-.055, -.16, .11), c=STAHL2, auf=STAHL, haut=STAHL2, hand=STAHL, schiene=STAHL); wappenschild(k, (-.1, -.12, .085), .1, .135, -1.15, -.1); schulter(k, -1, STAHL)
def rider(k, stufe=0):
    pferd(k); rohr(k, T, [(0, .47, -.17, .124, .1), (0, .472, -.12, .13, .106), (0, .47, .03, .128, .106), (0, .47, .09, .123, .1)], 18, 1, 't', (.75, 1.), up=(0, 1, 0)); [rohr(k, GOLD, [(0, .47, z, .1275, .1045), (0, .47, z + .014, .1285, .1055)], 18, 1, up=(0, 1, 0)) for z in (-.175, .08)]; sattel(k); rohr(k, LED2, [(0, .44, .2, .113, .125), (0, .443, .222, .108, .12)], 18, 1, up=(0, 1, 0))
    with k.at((0, 0, SZ)): rumpf(k, T, DY + .0, rock=False); riemen(k, 1, dy=DY); kopf(k, HAUT2, None, 'voll', DY); eisenhut(k, DY) if stufe else hut(k, 0x8f5630, T, feder=[(0, 1, 0xf2e6c8), (.02, .8, 0x9cc24a)], dy=DY); rolle(k, DY)
    reitbeine(k, 0x6b533c, LED2); kw = dict(haut=HAUT2)
    with k.part('armR', (SX, SHO + DY, SZ)): speer(k, arm(k, 1, ER, HR, **kw)); stufe and schulter(k, 1)
    with k.part('armL', (-SX, SHO + DY, SZ)): H = arm(k, -1, EL, (-.05, -.16, .11), **kw); rundschild(k, (-.095, -.14, .1), .115, -1.0, -.1); stufe and schulter(k, -1)
def fuss(f):
    def g(k):
        with k.at((0, UP, 0)): f(k)
    return g
ALL = {'u_sword_v0': fuss(sword), 'u_spear_f0': fuss(spear), 'u_spear_f0_1': fuss(lambda k: spear(k, 1)), 'u_archer_v0': fuss(archer), 'u_archer_f0_1': fuss(lambda k: archer(k, 1)), 'u_xbow_f0': fuss(xbow), 'u_worker_f0': fuss(worker), 'u_worker_f0_1': fuss(lambda k: worker(k, 1)), 'u_knight_f0': knight, 'u_rider_f0': rider, 'u_rider_f0_1': lambda k: rider(k, 1)}
def malen(obs):
    """Wie mit dem Pinsel: vorstehende Kanten heller und wärmer, Falten und Ecken dunkler, Oberseiten heller. Rechnet aus der Krümmung je Punkt"""
    for o in obs:
        me = o.data; n = len(me.vertices); S = [0.] * n; Z = [0] * n; co = [v.co for v in me.vertices]; no = [v.normal for v in me.vertices]
        for e in me.edges:
            a, b = e.vertices; d = co[a] - co[b]; l = d.length
            if l > 1e-6: S[a] += no[a].dot(d) / l; S[b] -= no[b].dot(d) / l; Z[a] += 1; Z[b] += 1
        cv = [s / max(1, z) for s, z in zip(S, Z)]; ca = me.color_attributes.active_color; team = [m.name[0] == 't' for m in me.materials]
        for p in me.polygons:
            tm = team[p.material_index]
            for li in p.loop_indices:
                v = me.loops[li].vertex_index; k = max(-.55, min(.5, (cv[v] - .13) * 1.5)); f = (1 + k) * (1 + .1 * no[v].z) * (.84 if tm else 1.); c = ca.data[li].color; w = 1 + max(0, k) * .12; mark = c[1] < c[0] * .06 and c[2] > c[0] * .2 or c[0] <= 1e-6 or c[2] <= 1e-6
                ca.data[li].color = (min(1, c[0] * f * (1 if mark else w)), min(1, c[1] * f), min(1, c[2] * f * (1 if mark else 1 / w)), 1)
GRENZE = {False: (1800, 2600), True: (9000, 13000)}      # (Fußvolk, Reiter), siehe STIL.md
def bauen(volk, ALLE):
    """Alle Figuren eines Volkes in beiden Fassungen bauen und als st<volk>/sh<volk> nach assets/raw legen"""
    RAW = os.path.join(HERE, '..', 'assets', 'raw'); os.makedirs(RAW, exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); SPAR[0] = True
    for f, fein in (('st', False), ('sh', True)):
        FEIN[0] = fein; coll = bpy.data.collections.new(f); bpy.context.scene.collection.children.link(coll)
        for n, b in ALLE.items():
            k = Kit(1); k.ao = .16; k.aos = .78; k.jit = 0; k.cull = False; b(k); g = GRENZE[fein]['leg2' in k.L]; a, t = kuerzen(k, g); print(f, n, t, 'Dreiecke', '' if a == t else f'(gekürzt von {a})', 'ÜBER DER GRENZE' if t > g else '', flush=True); alt = set(coll.objects); o = k.build(f'{f}_{n}', coll); malen([p for p in coll.objects if p not in alt]); [setattr(p, 'parent', o) for p in coll.objects if p.get('part') and p.parent is None and p.get('m') == o['m']]
        export(os.path.join(RAW, f'{f}{volk}.glb'), coll); [bpy.data.objects.remove(o) for o in list(coll.objects)]
    liste(f'{volk}f', ALLE)
def liste(name, ALLE):
    """Welche Modelle es gibt: daraus lesen tools/pack.mjs und das Spiel, welche Völker neu sind"""
    import json; D = os.path.join(HERE, 'neustil'); os.makedirs(D, exist_ok=True); open(os.path.join(D, name + '.json'), 'w').write(json.dumps(sorted(ALLE)) + '\n')
if __name__ == '__main__': import stil, stilf_0; stil.bauen(0, {**stil.ALL, **stilf_0.FIG})      # stilf_0.py: die übrigen Truppen
