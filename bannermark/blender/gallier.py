# Volk 34 Gallier (späte Eisenzeit, 3.–1. Jahrhundert v. Chr.), frei nach der Geschichte: Rundhäuser unter hohen Strohkegeln und Langhallen mit tief gezogenem Strohdach,
# Flechtwerk mit bemaltem Lehm (dunkler Sockel, umlaufendes Band mit Spiralen), Pfosten mit gewundenem Farbband, Eber und Rad aus Bronze, Speicher auf vier Pfosten;
# Mauern aus Holzrahmen und Bruchstein mit sichtbaren Balkenköpfen (murus gallicus). Spätere Stufen sind ein reiches Oppidum: Steinterrassen, Galerien, Bronzebeschläge am Dach.
# Heilige Eichen mit Misteln, Steinkreis, Kessel. Spielerfarbe in karierten Dachbahnen, Wandbändern, Pfosten, Tüchern und Langschilden.
# Haupthallen, Wohnhäuser (je Stufe drei Varianten), Volksbau Druidenhain, alle Bauten, Mauern, Tor.
from polen import *
from sea import fq
from nations import arrows, eber
STROH, STROH2, STROH3, STROHD = 0xccab66, 0xb8934f, 0xdcc083, 0x7d6136       # Langstroh
LEHM, LEHM2, OCK, RUSS = 0xf0dfba, 0xdcc391, 0xc9803c, 0x5b3a2a               # heller Lehmputz, Ocker, dunkler Sockel
EICH, EICH2, EICH3, EICHD = 0x7a5233, 0x5e3d25, 0x9c7148, 0x3a2618           # Eichenholz
BRZ, BRZ2 = 0xd9963a, 0xf0bd5e                                               # blanke Bronze
BRU, BRU2, BRU3 = 0xb0a48e, 0x91866f, 0xc8bda6                               # Bruchstein
WIESE, HOF, MIST, KREI = 0x86a04c, 0xa58c5e, 0xb9cf5a, 0xf7f0de
# ====================================================================== Zeichen
def spirale(k, p, r=.12, ry=0, c=T, w=None, d=1, m=11, wind=1.6):
    """Flache Spirale auf einer Wand, Blick +z"""
    w = w or r * .24; P = []
    with k.at(p, ry):
        for i in range(m + 1): a = d * (i / m * wind * TAU + 1.2); q = r * (.12 + .88 * i / m); P += [(math.cos(a) * (q - w / 2), math.sin(a) * (q - w / 2), 0), (math.cos(a) * (q + w / 2), math.sin(a) * (q + w / 2), 0)]
        k.add(P, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2)[::d] for i in range(m)], c, mt(c), jit=0)
def triskel(k, p, r=.2, ry=0, c=BRZ2, grund=T, rand=BRZ):
    """Dreiwirbel auf runder Scheibe"""
    with k.at(p, ry):
        if grund is not None: rng(k, rand, (0, 0, 0), r * 1.16, .03, 12); disc(k, grund, (0, 0, .034), r, 12)
        for j in range(3):
            P = []; b = j / 3 * TAU + .4
            for i in range(6): a = b + i * .5; q = r * (.06 + .15 * i); w = r * .2 * (1 - i * .11); P += [(math.cos(a) * max(0, q - w / 2), math.sin(a) * max(0, q - w / 2), .042), (math.cos(a) * (q + w / 2), math.sin(a) * (q + w / 2), .042)]
            k.add(P, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(5)], c, mt(c), jit=0)
def radz(k, p, r=.2, ry=0, c=BRZ, n=6, t=.045, m=12):
    """Radzeichen: Bronzereif mit Speichen, von beiden Seiten sichtbar"""
    with k.at(p, ry):
        A = [(math.cos(i / m * TAU), math.sin(i / m * TAU)) for i in range(m)]; w = r * .2; g = lambda i: (i + 1) % m
        V = [(x * q, y * q, z) for z in (t / 2, -t / 2) for q in (r, r - w) for x, y in A]; k.add(V, [f for i in range(m) for f in ((i, g(i), m + g(i), m + i), (2 * m + i, 3 * m + i, 3 * m + g(i), 2 * m + g(i)), (i, 2 * m + i, 2 * m + g(i), g(i)), (m + i, m + g(i), 3 * m + g(i), 3 * m + i))], c, jit=.05)
        [k.beam(tint(c, .92), (0, 0, 0), (math.cos(a) * (r - w * .5), math.sin(a) * (r - w * .5), 0), r * .13, t * .7, 0) for a in [i / n * TAU + PI / 2 for i in range(n)]]; k.cyl(BRZ2, (0, 0, -t * .75), r * .2, t * 1.5, 6, 1, (PI / 2, 0, 0))
EBER = [(-.54, .36), (-.45, .52), (-.22, .56), (-.1, .7), (.06, .6), (.2, .74), (.34, .56), (.46, .5), (.7, .36), (.69, .26), (.46, .24), (.38, .16), (.36, -.02), (.25, -.02), (.22, .2), (-.18, .21), (-.24, -.02), (-.36, -.02), (-.38, .2), (-.5, .26)]
def eberz(k, p, s=.4, ry=0, c=BRZ, t=.05):
    """Eber als dicke Bronzeplatte mit Rückenkamm, Blick nach +x"""
    with k.at(p, ry, s):
        E = EBER; n = len(E); t = t / s; M = [(0, 1, 2, 19), (2, 3, 4, 5, 6, 14, 15, 18), (19, 2, 18), (6, 7, 8, 9, 10, 11, 14), (11, 12, 13, 14), (15, 16, 17, 18)]
        for z in (1, -1): k.add([(x, y, z * t / 2) for x, y in E], [f[::-z] for f in M], c, jit=.03)
        k.add([(x, y, t / 2) for x, y in E] + [(x, y, -t / 2) for x, y in E], [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], tint(c, .8), jit=.03)
        [k.cone(KREI, (.56, .3, z * t * .55), .035, .17, 3, (0, 0, -.35)) for z in (1, -1)]
def standarte(k, p, h=1.8, ry=0, s=1., tuch_=True):
    """Feldzeichen: Eber auf Stange, darunter kariertes Tuch"""
    with k.at(p, ry):
        k.rod(EICH2, (0, 0, 0), (0, h, 0), .028, 5); lat(k, [(.03, 0), (.06, .04), (.03, .09)], BRZ, 6, (0, h - .02, 0)); eberz(k, (0, h + .07, 0), .34 * s)
        if tuch_: k.rod(BRZ, (-.24 * s, h - .1, .03), (.24 * s, h - .1, .03), .018, 4); karo(k, (0, h - .11, .035), .42 * s, .62 * s)
def karo(k, p, w, h, ry=0, c=T, c2=KREI, n=3, m=4, frei=True):
    """Kariertes Tuch: Grund Spielerfarbe, helle Fäden, dunklere Felder; p = Mitte oben"""
    with k.at(p, ry):
        for i in range(n):
            for j in range(m):
                x0, x1 = -w / 2 + w * i / n, -w / 2 + w * (i + 1) / n; y0, y1 = -h * j / m, -h * (j + 1) / m; f = lambda y: .02 * math.sin(-y / h * 5); q = (i + j) % 2
                V = [(x0, y1, f(y1)), (x1, y1, f(y1)), (x1, y0, f(y0)), (x0, y0, f(y0))]; k.add(V, [(0, 1, 2, 3)] + ([(3, 2, 1, 0)] if frei else []), tint(c, .74 if q else 1.), mt(c), jit=0)
        for i in range(1, n): x = -w / 2 + w * i / n; k.add([(x - .008, -h, .024), (x + .008, -h, .024), (x + .008, 0, .024), (x - .008, 0, .024)], [(0, 1, 2, 3)], c2, jit=0)
        k.add([(-w / 2, -h - .035, f(-h) + .003), (w / 2, -h - .035, f(-h) + .003), (w / 2, -h + .015, f(-h) + .003), (-w / 2, -h + .015, f(-h) + .003)], [(0, 1, 2, 3), (3, 2, 1, 0)], c2, jit=0)
def flagge(k, p, h=1.8, w=.5, l=.42, ry=0):
    """Fahnenmast mit gewundenem Farbband und Radzeichen"""
    mast(k, p, h, w, l, 'swallow', ry, knob=BRZ); radz(k, (p[0], p[1] + h + .12, p[2]), .1, 0, BRZ, 4, .03, 8)
def schildg(k, p, ry=0, s=1., rx=-.1, c=T):
    """Ovaler Langschild mit Spindelbuckel"""
    with k.at(p, ry, s, rx):
        P = [(math.sin(a) * .135, math.cos(a) * .27) for a in [i / 10 * TAU for i in range(10)]]; V = [(x, y, 0) for x, y in P] + [(x * .82, y * .88, .03) for x, y in P] + [(0, 0, .045)]
        k.add(V, [(i, 10 + i, 10 + (i + 1) % 10, (i + 1) % 10)[::-1] for i in range(10)], BRZ, jit=.03); k.add(V, [(20, 10 + (i + 1) % 10, 10 + i) for i in range(10)], c, mt(c), jit=.03); k.add(V[:10], [tuple(range(10))], EICH3); k.beam(BRZ2, (0, -.2, .045), (0, .2, .045), .03, .025, 0); k.blob(BRZ2, (0, 0, .05), (.045, .075, .035), 0, 0)
def gal(k, p, ry=0, c=T, haar=0xd9a04a, s=1.):
    """Zierfigur mit hellem Haar und Umhang"""
    with k.at(p, ry, s): lat(k, [(.075, 0), (.085, .2), (.055, .34)], [c, tint(c, .85)], 6, m=mt(c)); lat(k, [(.088, .1), (.09, .14)], KREI, 6, cap=False); k.ball(HAUT, (0, .4, .006), .052, 0); k.blob(haar, (0, .425, -.022), (.058, .045, .05), 0, 0)
# ====================================================================== Dächer, Wände, Pfosten
def reet_c(k): return mix(k.pick((STROH, STROH2, STROH3, STROH)), STROH, k.R(0, .6))
BAHN = lambda j, i: j == 1                                                   # umlaufende Bahn
KARO = lambda j, i: 'z' if j == 1 else None                                  # gefärbtes Zackenband
ZWEI = lambda j, i: 'z' if j in (1, 3) else None                             # zwei Zackenbänder
def lage(k, a, b, c, d, o, q):
    """Ein Feld einer Strohlage (a, b unten, c, d oben); q = None, True/Farbe oder 'z' (Zacke in Spielerfarbe)"""
    if q == 'z': m = tuple((c[i] + d[i]) / 2 for i in range(3)); fq(k, [a, b, m], o, T, 't', .04); fq(k, [a, m, d], o, reet_c(k), jit=.05); fq(k, [b, c, m], o, reet_c(k), jit=.05)
    else: q = (T if q is True else q) if q else reet_c(k); fq(k, [a, b, c, d], o, q, mt(q), .05)
def kegel(k, p, r, h, n=14, rows=4, band=KARO, tip='rad', ph=0., c2=None, bronze=False, unter=True):
    """Hohes, unten ausgestelltes Kegeldach aus zottigen Strohlagen; p = Mitte auf Traufhöhe"""
    with k.at(p):
        A = [(math.sin(ph + i / n * TAU), math.cos(ph + i / n * TAU)) for i in range(n)]; t0 = .075 * min(1, r); g = lambda i: (i + 1) % n; R = lambda t: r * (1 - t) ** 1.16; Y = lambda t: h * t
        for j in range(rows):
            a, b = j / rows, (j + 1) / rows; ra, rb, ya, yb = R(a), R(b), Y(a), Y(b); rb = .05 if j == rows - 1 else rb; w = .035 * min(1, r); J = [(k.R(-w, w), k.R(-w, w * .4)) for _ in range(n)]
            U = [(x * (ra + t0 + J[i][0]), ya + J[i][1], z * (ra + t0 + J[i][0])) for i, (x, z) in enumerate(A)]; V = [(x * rb, yb + .02, z * rb) for x, z in A]; G = [(x * (ra * .97 if j == 0 else ra - .02), ya - (.07 if j == 0 else -.01), z * (ra * .97 if j == 0 else ra - .02)) for x, z in A]
            for i in range(n):
                o = (A[i][0] + A[g(i)][0], 1., A[i][1] + A[g(i)][1]); lage(k, U[i], U[g(i)], V[g(i)], V[i], o, band and band(j, i)); fq(k, [U[i], U[g(i)], G[g(i)], G[i]], (o[0], -1.2, o[2]), STROH2 if j == 0 else STROHD, jit=.05)
        unter and k.add([(A[i][0] * r * .97, -.07, A[i][1] * r * .97) for i in range(n)], [tuple(range(n))[::-1]], EICHD)
        if bronze: lat(k, [(R(.7) + .055, Y(.68)), (R(.76) + .05, Y(.75))], BRZ, n, cap=False)
        q = r * .1 + .02; lat(k, [(q * 1.5, h - .16 * h), (q * .95, h + .01), (q * 1.25, h + .06), (q * .4, h + .12)], [STROH2, c2 or BRZ, STROH2], 7)
        if tip: k.rod(EICH2, (0, h, 0), (0, h + .34 * min(1, r), 0), .025, 4)
        if tip == 'rad': radz(k, (0, h + .42 * min(1, r) + .04, 0), .13 * max(.75, min(1.2, r)))
        elif tip == 'eber': eberz(k, (0, h + .3 * min(1, r), 0), .4 * max(.8, min(1.3, r)))
        elif tip == 'ball': k.ball(BRZ, (0, h + .36 * min(1, r), 0), .05, 0)
def reet(k, p, w, L, h, over=.26, eo=.2, ry=0, rows=4, n=None, band=KARO, first=BRZ, horn=True, sides=(1, -1), wolb=.03, ort=T, fc=STROH2):
    """Strohdach mit Giebeln, First entlang z; p = Mitte auf Traufhöhe, over = tiefer Überstand der Traufen"""
    X = w / 2 + over; y0 = -h * over / (w / 2) * .8; Z = L / 2 + eo; n = n or max(3, round(2 * Z / .3)); t0 = .065; H = h - y0
    with k.at(p, ry):
        f = lambda t: (X * (1 - t) + wolb * math.sin(PI * t) * w * .5, y0 + H * t + wolb * math.sin(PI * t) * h * .4); dl = math.hypot(X, H); nx, ny = H / dl * t0, X / dl * t0
        for s in sides:
            for j in range(rows):
                (xa, ya), (xb, yb) = f(j / rows), f((j + 1) / rows); J = [k.R(-.03, .018) for _ in range(n + 1)]
                for i in range(n):
                    z0, z1 = -Z + 2 * Z * i / n, -Z + 2 * Z * (i + 1) / n; q = band and band(j, i); u, v = J[i], J[i + 1]
                    lage(k, (s * (xa + nx - u), ya + ny + u, z0), (s * (xa + nx - v), ya + ny + v, z1), (s * (xb + nx * .25), yb + ny * .25, z1), (s * (xb + nx * .25), yb + ny * .25, z0), (s * H, X, 0), q)
                c = STROHD if j else STROH2; fq(k, [(s * (xa + nx), ya + ny, -Z), (s * (xa + nx), ya + ny, Z), (s * (xa - nx * .3), ya - ny * (.3 if j else .9), Z), (s * (xa - nx * .3), ya - ny * (.3 if j else .9), -Z)], (s, -.7, 0), c, jit=.04)
                for e in (1, -1): fq(k, [(s * (xa + nx), ya + ny, e * Z), (s * (xb + nx * .25), yb + ny * .25, e * Z), (s * (xb - nx), yb - ny, e * Z), (s * (xa - nx), ya - ny, e * Z)], (0, 0, e), ort, mt(ort), .04)
            a, b = f(0), f(1); fq(k, [(s * (a[0] - nx * .9), a[1] - ny * .9, -Z), (s * (a[0] - nx * .9), a[1] - ny * .9, Z), (s * max(0, b[0] - nx), b[1] - ny, Z), (s * max(0, b[0] - nx), b[1] - ny, -Z)], (-s * H, -X, 0), EICHD)
        F = [(-.13, -.07), (.13, -.07), (.09, .055), (-.09, .055)]; V = [(x, h + y + .01, z) for z in (Z + .03, -Z - .03) for x, y in F]; k.add(V, [(0, 1, 2, 3), (7, 6, 5, 4), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], fc)
        m = max(2, round(2 * Z / .62)); [k.beam(EICH2, (s * .2, h - .13, z), (-s * .08, h + .15, z), .035, .035, 0) for z in [-Z + .14 + (2 * Z - .28) * i / m for i in range(m + 1)] for s in (1, -1)]
        if first: [bx(k, first, (0, h - .09, z), (.29, .17, .05)) for z in (Z - .02, -Z + .02)]
        if horn:                                                         # gekreuzte Giebelhölzer mit eingerollten Enden
            for e in (1, -1): [k.tube(EICH2, [(s * (X * .3), h - H * .3 + .1, e * (Z + .02)), (0, h + .07, e * (Z + .02)), (-s * .16, h + .3, e * (Z + .02)), (-s * .29, h + .35, e * (Z + .02)), (-s * .31, h + .25, e * (Z + .02))], [.035, .035, .03, .026, .02], 4) for s in (1, -1)]
def pfosten(k, p, h, r=.055, c=EICH3, c2=T, kopf_=BRZ):
    """Pfosten mit gewundenem Farbband und Bronzekappe"""
    n = 6; rows = max(4, round(h / .13)); X = [(math.sin(i / n * TAU), math.cos(i / n * TAU)) for i in range(n)]
    with k.at(p):
        for j in range(rows):
            for i in range(n): q = (i + j) % 4 == 0; a, b = X[i], X[(i + 1) % n]; y0, y1 = h * j / rows, h * (j + 1) / rows; col = c2 if q else c; k.add([(a[0] * r, y0, a[1] * r), (b[0] * r, y0, b[1] * r), (b[0] * r, y1, b[1] * r), (a[0] * r, y1, a[1] * r)], [(0, 1, 2, 3)], col, mt(col), jit=.05)
        kopf_ and lat(k, [(r * 1.35, h - .07), (r * 1.45, h - .01), (r * 1.1, h + .03)], kopf_, 6)
def tuerg(k, p, w=.34, h=.56, ry=0, rahm=T, c=EICH, bogen=False, beschlag=True):
    """Bohlentür mit bemaltem Rahmen, Sturzbalken und Bronzering"""
    with k.at(p, ry):
        [pl(k, rahm, (s * (w / 2 + .035), 0, 0), (.075, h, .05)) for s in (1, -1)]; qd(k, EICHD, (0, 0, .012), (w, h)); [pl(k, mix(c, EICH3, k.R(0, .7)), (-w / 2 + w * (i + .5) / 3, 0, .012), (w / 3 * .9, h * .97, .015)) for i in range(3)]; beschlag and [qd(k, BRZ, (0, h * y, .03), (w * .92, .035)) for y in (.22, .74)]; rng(k, BRZ2, (w * .24, h * .5, .028), .035, .018, 6)
        pl(k, EICH2, (0, h, -.01), (w + .26, .085, .085)); [spirale(k, (s * (w / 2 + .06), h + .042, .078), .034, 0, BRZ2, .014, s, 6, 1.1) for s in (1, -1)]; bx(k, BRU3, (0, 0, .1), (w + .16, .05, .18))
def fensterg(k, p, w=.17, h=.2, ry=0, laden_=T, licht=True):
    """Kleines Fenster mit Holzrahmen und bemalter Klappe darüber"""
    with k.at(p, ry):
        pl(k, EICH2, (0, -.035, 0), (w + .08, h + .07, .03)); qd(k, GLOW if licht else EICHD, (0, 0, .033), (w, h), 'g' if licht else 'v'); qd(k, EICH2, (0, 0, .037), (.022, h))
        if laden_ is not None: V = [(-w / 2 - .04, h + .05, .03), (w / 2 + .04, h + .05, .03), (w / 2 + .04, h - .02, .17), (-w / 2 - .04, h - .02, .17)]; k.add(V, [(3, 2, 1, 0), (0, 1, 2, 3)], laden_, mt(laden_), jit=.03)
def band_(k, p, w, h=.13, ry=0, c=T, c2=KREI, n=None):
    """Bemaltes Wandband mit Spiralen"""
    with k.at(p, ry): qd(k, c, (0, 0, .004), (w, h)); [qd(k, c2, (0, y, .006), (w, .016)) for y in (.004, h - .02)]; n = n or max(2, round(w / .24)); [spirale(k, (-w / 2 + w * (i + .5) / n, h / 2, .008), h * .36, 0, c2, h * .1, 1 if i % 2 else -1, 7, 1.25) for i in range(n)]
def wand(k, p, w, h, d, ry=0, c=LEHM, pf_=4, sockel=.16, band=True, seiten='vhlr', bc=T):
    """Lehmwand zwischen Eichenpfosten: dunkler Sockel, bemaltes Spiralband unter der Traufe; Fläche vorn d/2 + .03"""
    with k.at(p, ry):
        bx(k, BRU2, (0, 0, 0), (w + .1, .07, d + .1)); bx(k, RUSS, (0, .07, 0), (w + .012, sockel, d + .012)); bx(k, c, (0, sockel, 0), (w, h - sockel, d))
        for e, (L, D, r) in (('v', (w, d, 0)), ('r', (d, w, PI / 2)), ('h', (w, d, PI)), ('l', (d, w, -PI / 2))):
            if e not in seiten: continue
            n = pf_ if e in 'vh' else max(2, round(pf_ * L / w))
            with k.at((0, 0, 0), r), k.at((0, 0, D / 2)): [pl(k, mix(EICH, EICH2, k.R()), (-L / 2 + L * i / n, .05, 0), (.075, h - .05, .035)) for i in range(n + 1)]; band and h > .42 and band_(k, (0, h - .19, 0), L - .05, .12, 0, bc, KREI, max(2, round(L / .3)) if e in 'vlr' else 2)
def rund(k, p, r, h, dach=1.2, n=14, over=.28, c=LEHM, tuer=0., band=KARO, tip='rad', rows=4, bandw=True, vorbau=False, fen=(), sockel=.15, stein=False, bronze=False):
    """Rundhaus: Lehmwand mit Pfosten und Farbband unter hohem Strohkegel. tuer = Winkel der Tür oder None"""
    with k.at(p):
        lat(k, [(r + .05, 0), (r + .04, .07)], BRU2, n); lat(k, [(r + .008, .06), (r + .008, sockel)], RUSS if not stein else BRU, n, cap=False); lat(k, [(r, sockel), (r, h)], c, n, cap=False)
        if bandw: lat(k, [(r + .012, h - .17), (r + .012, h - .07)], T, n, cap=False); [lat(k, [(r + .016, y), (r + .016, y + .017)], KREI, n, cap=False, jit=0) for y in (h - .185, h - .075)]
        m = n // 2; ra = r * math.cos(PI / n)
        for i in range(m): a = (i + .5) / m * TAU; bx(k, mix(EICH, EICH2, k.R()), (math.sin(a) * (r + .0), .04, math.cos(a) * (r + .0)), (.075, h - .02, .06), (0, a, 0), ohne=())
        kegel(k, (0, h + .06 - over * .35, 0), r + over, dach * 1.12, n, rows, band, tip, 0., bronze=bronze)
        if tuer is not None:
            with k.at((0, 0, 0), tuer):
                th = min(.6, h - .02)
                if vorbau:                                               # kleiner Giebelvorbau
                    z = r + .3; wh = max(.5, h - .02); [pfosten(k, (s * .3, 0, z + .08), wh, .045) for s in (1, -1)]; bx(k, EICHD, (0, 0, r + .05), (.56, wh, .3)); tuerg(k, (0, .02, r + .205), .34, wh - .08); k.box(EICH2, (0, wh, z + .06), (.8, .06, .07), b=0); gab(k, (0, wh, z - .25), .5, .6, .34, LEHM, PI / 2); reet(k, (0, wh, z - .2), .6, .72, .4, .14, .06, 0, 2, 3, None, None, False); triskel(k, (0, wh + .13, z + .004), .075)
                else: tuerg(k, (0, .02, ra + .015), .3, th - .04)
        for a in fen:
            with k.at((0, 0, 0), a): fensterg(k, (0, h * .42, ra + .012), .15, min(.2, h * .3), 0)
def halle(k, p, w, L, h, rh, ry=0, over=.3, eo=.34, rows=4, band=KARO, c=LEHM, tuer=True, fen=2, pf_=4, zier='triskel', vor=False, tw=.4, th=.6, seit=2, n=None):
    """Langhalle, Giebel zur Front (+z): Lehmwände, bemalter Giebel, tiefes Strohdach. h = Traufhöhe"""
    with k.at(p, ry):
        wand(k, (0, 0, 0), w, h, L, 0, c, pf_, .16, True); gab(k, (0, h, 0), L + .02, w, rh * .97, c, PI / 2); reet(k, (0, h, 0), w, L, rh, over, eo, 0, rows, n, band); z = L / 2 + .012
        for e in (1, -1):
            with k.at((0, h, 0), 0 if e > 0 else PI):
                pl(k, EICH2, (0, -.05, L / 2), (w, .08, .06)); [k.beam(EICH2, (s * w * .47, .02, L / 2 + .03), (0, rh * .92, L / 2 + .03), .06, .05, 0) for s in (1, -1)]
                if e > 0 and zier == 'triskel': triskel(k, (0, rh * .36, L / 2 + .012), min(.24, rh * .19)); [spirale(k, (s * w * .24, rh * .15, L / 2 + .014), min(.1, rh * .1), 0, OCK, None, s, 9) for s in (1, -1) if w > 1.2]
                elif e > 0 and zier == 'eber': eberz(k, (-.02, rh * .26, L / 2 + .05), min(.55, w * .3)); spirale(k, (0, rh * .66, L / 2 + .014), min(.12, rh * .09), 0, T)
                elif e > 0 and zier == 'rad': rng(k, T, (0, rh * .37, L / 2), rh * .2, .03, 12); radz(k, (0, rh * .37, L / 2 + .06), rh * .2)
                elif e < 0: triskel(k, (0, rh * .36, L / 2 + .012), min(.2, rh * .16)); fensterg(k, (0, -h * .52, L / 2 + .012), .17, .18, 0)
        if tuer: tuerg(k, (0, .02, z + .01), tw, min(th, h - .22 if not vor else th))
        [fensterg(k, (s * (w / 2 - .06 - (w / 2 - tw / 2 - .12) / 2), h * .42, z), .17, .2) for s in (1, -1) if fen and w > 1.15]
        [fensterg(k, (s * (w / 2 + .012), h * .4, -L / 2 + L * (i + .5) / seit), .17, .18, s * PI / 2) for s in (1, -1) for i in range(seit)]
def murus(k, p, w, h, d, ry=0, seiten='vhlr', c=BRU, krone=True, dicht=1.):
    """Murus gallicus: Bruchstein mit Balkenrost, die Köpfe der Querbalken liegen in Reihen frei; p = Mitte unten"""
    with k.at(p, ry):
        bx(k, c, (0, 0, 0), (w, h, d)); rows = max(1, round(h / .36))
        for e, (L, D, r) in (('v', (w, d, 0)), ('r', (d, w, PI / 2)), ('h', (w, d, PI)), ('l', (d, w, -PI / 2))):
            if e not in seiten: continue
            with k.at((0, 0, 0), r), k.at((0, 0, D / 2)):
                for j in range(rows):
                    y = h * (j + .5) / rows; n = max(1, round(L / .42)); [pl(k, EICH2, (-L / 2 + L * (i + .5 + (.22 if j % 2 else -.22)) / n, y - .05, -.01), (.1, .1, .055)) for i in range(n)]; [qd(k, EICH3, (-L / 2 + L * (i + .5 + (.22 if j % 2 else -.22)) / n, y - .035, .047), (.07, .07)) for i in range(n)]
                for _ in range(int(L * h * 7 * dicht)): a, b = k.R(.12, .22), k.R(.07, .12); pl(k, mix(k.pick((BRU2, BRU3, BRU2)), c, k.R(0, .5)), (k.R(-.5, .5) * (L - a), k.R(.01, max(.02, h - b)), 0), (a, b, k.R(.012, .024)))
        if krone: bx(k, 0xbfae8c, (0, h, 0), (w - .08, .05, d - .08)); [bx(k, EICH3, (0, h, q * (d / 2 - .02)), (w + .05, .07, .09)) for q in (1, -1)]; [bx(k, EICH3, (q * (w / 2 - .02), h, 0), (.09, .07, d)) for q in (1, -1)]
def flecht(k, *P, h=.36): [zaun22(k, a, b, h) for a, b in zip(P, P[1:])]
def eiche(k, p, s=1., mistel=3, alt=False, ry=None):
    """Eiche mit Mistelkugeln; alt = knorriger Riese mit Wurzelanlauf und dicken Ästen"""
    with k.at(p, k.R(0, 6) if ry is None else ry, s):
        if alt:
            k.tube(BARK, [(0, -.05, 0), (.05, .35, .03), (-.05, .85, 0), (.02, 1.25, .02)], [.3, .19, .17, .15], 8); [k.rod(tint(BARK, .9), (math.cos(a) * .12, .3, math.sin(a) * .12), (math.cos(a) * .52, -.03, math.sin(a) * .52), .1, 5, .4) for a in (.3, 1.6, 2.8, 4.1, 5.3)]
            A = [(.4, .8, 1.55), (1.7, .72, 1.75), (2.9, .85, 1.5), (4.1, .75, 1.7), (5.3, .8, 1.6)]; [k.tube(BARK, [(0, 1.0 + .05 * i, 0), (math.cos(a) * r * .5, y - .42, math.sin(a) * r * .5), (math.cos(a) * r, y - .05, math.sin(a) * r)], [.1, .075, .045], 5) for i, (a, r, y) in enumerate(A)]
            [k.blob(mix(0x55852f, 0x86ad45, k.R()), (math.cos(a) * r, y + .1, math.sin(a) * r), (.5, .36, .5), 1, .14) for a, r, y in A]; [k.blob(mix(0x6c9a3a, 0x98bb52, k.R()), (math.cos(a) * r, y, math.sin(a) * r), (.46, .34, .46), 1, .14) for a, r, y in ((1, .4, 2.05), (3.1, .42, 2.1), (5, .35, 2.0), (0, 0, 2.35))]
            M = [(a + .35, r + .3, y - .2) for a, r, y in A][:mistel] + [(a + .1, r * .9, y + .42) for a, r, y in A][:mistel]
        else:
            k.tube(BARK, [(0, -.05, 0), (.04, .4, 0), (0, .85, .03)], [.17, .12, .1], 7); [k.rod(BARK, (0, .7, 0), (math.cos(a) * .4, 1.15, math.sin(a) * .4), .06, 5, .6) for a in (.5, 2.6, 4.4)]; [k.blob(mix(0x5f9038, 0x8fb850, k.R()), (math.cos(a) * r, y, math.sin(a) * r), (.42, .33, .42), 1, .13) for a, r, y in ((0, .45, 1.2), (1.3, .5, 1.28), (2.6, .46, 1.18), (3.8, .5, 1.3), (5, .45, 1.2), (0, 0, 1.6))]; M = [(.7, .66, 1.12), (3.2, .68, 1.12), (5.4, .64, 1.14)][:mistel]
        for a, r, y in M: x, z = math.cos(a) * r, math.sin(a) * r; k.rod(BARK, (x * .8, y + .25, z * .8), (x, y, z), .02, 3); k.blob(MIST, (x, y - .02, z), (.13, .12, .13), 1, .16); [k.ball(KREI, (x + math.cos(b) * .12, y - .03 + .04 * math.sin(3 * b), z + math.sin(b) * .12), .02, 0) for b in (0, 2.1, 4.2)]
def speicher(k, p, w=.95, h=.6, d=.85, st=.42, rh=.7, ry=0, band=BAHN):
    """Kornspeicher auf vier Pfosten mit Steinplatten gegen Mäuse"""
    with k.at(p, ry):
        for x in (1, -1):
            for z in (1, -1): q = (x * (w / 2 - .1), 0, z * (d / 2 - .1)); k.rod(EICH2, q, (q[0], st, q[2]), .055, 5); lat(k, [(.13, st - .07), (.13, st - .02)], BRU3, 7, q)
        bx(k, EICH2, (0, st - .02, 0), (w + .16, .07, d + .16), ohne=()); bx(k, LEHM2, (0, st + .05, 0), (w, h, d)); [[pl(k, mix(EICH3, 0xb48a58, k.R()), (0, st + .07 + h * j / 4, e * d / 2), (w + .02, h / 4 * .5, .02), 0 if e > 0 else PI) for j in range(4)] for e in (1, -1)]; [bx(k, EICH2, (x * w / 2, st + .05, z * d / 2), (.07, h, .07)) for x in (1, -1) for z in (1, -1)]; qd(k, EICHD, (0, st + .1, d / 2 + .026), (.26, h * .72)); pl(k, T, (.2, st + .1, d / 2 + .02), (.12, h * .72, .03))
        gab(k, (0, st + .05 + h, 0), d, w, rh * .95, LEHM2, PI / 2); reet(k, (0, st + .05 + h, 0), w, d, rh, .22, .18, 0, 3, None, band, None, False); ladder(k, (0, 0, d / 2 + .42), (0, st + .1, d / 2 + .06))
def amphore(k, p, s=1., c=0xc77a48): lat(k, [(.025, 0), (.085, .16), (.09, .27), (.035, .36), (.03, .46), (.045, .48)], [c, tint(c, 1.1), c, c, c], 7, p, k.R(), EICHD, s=s)
def schwein(k, p, ry=0, s=1., c=0xc98f78):
    with k.at(p, ry, s): k.blob(c, (0, .15, 0), (.085, .09, .17), 1, 0); k.blob(tint(c, 1.06), (0, .16, .17), (.06, .06, .08), 0, 0); k.cyl(tint(c, .85), (0, .145, .235), .03, .04, 6, 1, (PI / 2, 0, 0)); [k.cone(tint(c, .85), (q * .04, .2, .15), .022, .05, 3) for q in (1, -1)]; [k.rod(tint(c, .85), (x, 0, z), (x, .1, z), .02, 3) for x in (.045, -.045) for z in (.1, -.1)]; k.tube(tint(c, .85), [(0, .18, -.16), (.02, .22, -.2), (-.01, .2, -.22)], .01, 3)
def kesselg(k, p, s=1., bein=True):
    """Bronzekessel an Kette unter Dreibein, Feuer darunter"""
    with k.at(p, 0, s):
        if bein: [k.rod(EICH2, (math.sin(a) * .4, 0, math.cos(a) * .4), (-math.sin(a) * .05, .98, -math.cos(a) * .05), .025, 4) for a in (.5, 2.6, 4.7)]; k.rod(IRON, (0, .92, 0), (0, .5, 0), .012, 3); [k.rod(IRON, (0, .62, 0), (q * .19, .42, 0), .01, 3) for q in (1, -1)]
        [bx(k, BARK, (math.sin(a) * .1, .03, math.cos(a) * .1), (.07, .06, .26), (0, a, 0)) for a in (0, 2.1, 4.2)]; k.ball(EMBER, (0, .08, 0), .08, 0, .2, m='g'); lat(k, [(.08, .17), (.2, .25), (.23, .36), (.2, .42), (.23, .44)], [tint(BRZ, .8), BRZ, BRZ2, BRZ], 10, cap=0x7fae6a); [rng(k, BRZ2, (0, .36, 0), .01, .01, 3) for _ in ()]; k.mark('fire', (0, .08, 0)); k.mark('smoke', (0, .5, 0))
def menhir(k, p, h=.8, s=1., ry=None, zeich=True):
    with k.at(p, k.R(-.3, .3) if ry is None else ry, s): lat(k, [(.2, -.02), (.19, h * .4), (.14, h * .85), (.05, h)], [BRU2, BRU, BRU3], 6, ph=PI / 6, cap=True, jit=.1); zeich and spirale(k, (0, h * .5, .155), .085, 0, KREI, .022, 1, 9)
def ebermal(k, p, s=1., ry=0, sock=.4):
    """Bronzeeber auf gemauertem Sockel"""
    with k.at(p, ry, s): bx(k, BRU2, (0, 0, 0), (.8, .08, .5)); murus(k, (0, .08, 0), .66, sock, .38, 0, dicht=.6); eberz(k, (-.03, sock + .15, 0), .72, 0, BRZ, .2)
# ====================================================================== Haupthallen
def hall_0_34(k):                                                        # Häuptlingshof: großes Rundhaus mit Vorbau, Speicher, Flechtzaun, Kessel, Eber
    bod(k, 5.85, 5.85, WIESE); lat(k, [(1.0, .05), (.98, .06)], HOF, 12, (0, 0, 1.15)); rund(k, (-.25, 0, -1.0), 1.32, .78, 2.35, 16, .36, vorbau=True, tip='eber', rows=6, band=ZWEI, fen=(-1., 1.)); speicher(k, (1.95, 0, -1.45), .95, .55, .85, .42, .68)
    rund(k, (-2.05, 0, .75), .56, .5, .85, 10, .2, tuer=1.2, tip='ball', rows=3, band=BAHN); murus(k, (-1.75, 0, 2.55), 1.9, .5, .34, .0); murus(k, (1.75, 0, 2.55), 1.9, .5, .34, .0); [pfosten(k, (e * .72, 0, 2.55), 1.15, .075) for e in (1, -1)]; [eberz(k, (e * .72, 1.16, 2.55), .34, PI if e > 0 else 0) for e in (1, -1)]
    flecht(k, (2.55, 2.3), (2.65, .2)); flecht(k, (-2.65, 1.6), (-2.65, 2.35)); kesselg(k, (.85, 0, 1.0), .95); [schildg(k, (1.35 + i * .3, .34, -.12), .1, 1., -.2) for i in range(3)]; k.rod(EICH2, (1.2, .42, -.18), (2.1, .42, -.24), .025, 4); [k.rod(EICH2, (x, 0, -.2), (x, .5, -.2), .03, 4) for x in (1.2, 2.1)]
    gal(k, (.35, 0, 1.2), 1.3); gal(k, (-.9, 0, 1.35), .4, OCK, 0xa85a2c); schwein(k, (1.85, 0, 1.5), 2.2); schwein(k, (2.1, 0, 1.15), .9, .75); standarte(k, (-1.25, 0, 1.75), 1.75, .1); eiche(k, (2.3, 0, -2.35), .85, 2); stp(k, (-2.2, 0, -.7), 3, 3, .8, .08, .2); k.mark('spots', (0, 0, 2.15), PI)
def hall_1_34(k):                                                        # Königshalle: breite Langhalle zwischen zwei Rundhäusern auf Steinsockel, Pfostenhalle davor
    bod(k, 5.85, 5.85, mix(WIESE, HOF, .5)); pfl(k, (0, 0, 1.0), 2.4, 2.2, BRU3, BRU, .42); murus(k, (0, 0, -1.2), 4.95, .3, 2.7, 0, 'vlrh')
    halle(k, (0, .34, -1.1), 2.1, 2.5, .92, 1.6, 0, .34, .5, 5, KARO, tw=.5, th=.66, zier='rad'); [pfosten(k, (x, .34, .62), .98, .07) for x in (-.95, -.42, .42, .95)]; k.box(EICH2, (0, 1.3, .62), (2.1, .08, .1), b=0); stu(k, (0, 0, .14), 1.2, 4, .16, .085, BRU3)
    [rund(k, (e * 1.9, .34, -1.15), .62, .72, 1.25, 12, .2, tuer=e * .0, band=BAHN, tip='ball', rows=4) for e in (1, -1)]
    [murus(k, (e * 1.72, 0, 2.5), 1.85, .78, .4) for e in (1, -1)]; [murus(k, (e * 2.6, 0, 1.45), 1.8, .62, .34, PI / 2) for e in (1, -1)]; [(murus(k, (e * .72, 0, 2.5), .42, 1.25, .5, dicht=.8), eberz(k, (e * .72, 1.38, 2.5), .46, PI if e > 0 else 0, BRZ, .09), karo(k, (e * .72, 1.15, 2.82), .3, .7)) for e in (1, -1)]
    kesselg(k, (1.45, 0, 1.15), 1.); [schildg(k, (-1.0 - i * .3, .36, .36), 0, 1.) for i in range(4)]; gal(k, (.75, 0, 1.0), .5); gal(k, (-.6, 0, 1.3), .3, OCK, 0xa85a2c); [amphore(k, (1.2 + i * .2, 0, .38), 1.) for i in range(3)]; [flagge(k, (e * 2.45, 0, .55), 2.1, .5, .46, .01 if e < 0 else PI) for e in (1, -1)]; [eiche(k, (e * 2.4, 0, -2.45), .75, 2) for e in (1, -1)]; k.mark('spots', (0, 0, 2.15), PI)
def hall_2_34(k):                                                        # Oppidum: Königspalast auf der Balkenmauer, Galerie, Rundtürme mit Bronzereifen, Eber über dem Tor
    bod(k, 5.85, 5.85, HOF); pfl(k, (0, 0, 1.35), 3.4, 1.9, BRU3, BRU, .44); murus(k, (0, 0, -1.25), 4.6, .8, 2.5, 0, 'vlrh', dicht=.8)
    with k.at((0, .86, -1.35)):
        wand(k, (0, 0, 0), 2.9, .95, 1.7, 0, LEHM, 6); bx(k, EICH2, (0, .95, 0), (3.14, .09, 1.96)); wand(k, (0, 1.04, 0), 2.7, .62, 1.5, 0, 0xe3b46c, 6, .05, True); [fensterg(k, (x, 1.22, .765), .17, .2) for x in (-1.05, -.65, .65, 1.05)]; [fensterg(k, (x, .34, .865), .19, .26) for x in (-1.15, -.7, .7, 1.15)]; [fensterg(k, (x, 1.22, -.765), .17, .2, PI) for x in (-.9, 0, .9)]; [fensterg(k, (x, .34, -.865), .19, .26, PI) for x in (-1.2, -.72, -.24, .24, .72, 1.2)]
        with k.at((0, 1.66, 0), PI / 2): gab(k, (0, 0, 0), 2.72, 1.5, 1.4, LEHM, PI / 2); reet(k, (0, 0, 0), 1.5, 2.7, 1.55, .34, .3, 0, 5, 12, ZWEI, fc=BRZ)
        with k.at((0, 0, .95)):                                          # Prunkvorbau mit Giebel
            bx(k, EICH2, (0, .95, -.1), (1.5, .09, .9)); [pfosten(k, (x, 0, .3), .96, .065) for x in (-.62, .62)]; tuerg(k, (0, 0, -.085), .52, .74); wand(k, (0, 1.04, -.15), 1.25, .62, .7, 0, LEHM, 4, .05, False); [fensterg(k, (x, 1.24, .215), .17, .24) for x in (-.32, .32)]; tuch(k, (0, 1.0, .36), .5, .001); gab(k, (0, 1.66, -.3), 1.02, 1.25, 1.1, LEHM, PI / 2); reet(k, (0, 1.66, -.3), 1.25, 1.0, 1.15, .26, .24, 0, 4, 5, BAHN); rng(k, T, (0, 2.1, .215), .27, .03, 12); radz(k, (0, 2.1, .28), .27)
        for e in (1, -1):                                                # Ecktürme
            with k.at((e * 1.92, 0, -.1)): lat(k, [(.5, -.86), (.5, 1.75)], LEHM, 12); lat(k, [(.53, -.86), (.53, .12)], BRU, 12, cap=False); [bx(k, EICH2, (math.sin(a) * .5, .1, math.cos(a) * .5), (.075, 1.65, .06), (0, a, 0)) for a in [(i + .5) / 6 * TAU for i in range(6)]]; lat(k, [(.515, 1.0), (.515, 1.12)], T, 12, cap=False); lat(k, [(.525, .16), (.525, .22)], BRZ, 12, cap=False); [fensterg(k, (math.sin(a) * .49, y, math.cos(a) * .49), .14, .22, a) for a in (0, e * PI / 2) for y in (.45, 1.28)]; kegel(k, (0, 1.72, 0), .74, 1.75, 12, 5, KARO, 'rad', bronze=True); [bx(k, EICH3, (math.sin(a) * .535, y, math.cos(a) * .535), (.09, .09, .05), (0, a, 0)) for y in (-.55, -.2) for a in [i / 7 * TAU + y for i in range(7)]]
        [k.beam(EICH3, (x, .3, 1.24), (x, .3, 1.24), .01, .01, 0) for x in ()]; [(pl(k, T if i % 2 else EICH3, (s * (.72 + i * .15), 0, 1.13), (.11, .26, .035)), 0) for s in (1, -1) for i in range(9)]; [bx(k, EICH2, (s * 1.32, .26, 1.14), (1.4, .05, .07)) for s in (1, -1)]
    stu(k, (0, 0, .0), 1.15, 8, .13, .107, BRU3); [(murus(k, (e * .8, 0, .52), .34, .6, 1.0, 0, dicht=.6), 0) for e in (1, -1)]; [ (lat(k, [(.05, 0), (.06, .06), (.03, .1), (.17, .2), (.19, .26)], BRZ, 8, (e * .8, .66, .85), cap=EMBER), k.mark('fire', (e * .8, .95, .85))) for e in (1, -1)]
    [murus(k, (e * 1.75, 0, 2.55), 1.8, .8, .42) for e in (1, -1)]; [murus(k, (e * 2.62, 0, 1.4), 1.9, .66, .36, PI / 2) for e in (1, -1)]
    for e in (1, -1): murus(k, (e * .78, 0, 2.52), .5, 1.4, .6, dicht=.8); [pfosten(k, (e * .78 + a * .2, 1.46, 2.52 + b * .24), .48, .035) for a in (1, -1) for b in (1, -1)]; kegel(k, (e * .78, 1.98, 2.52), .52, .75, 8, 3, BAHN, 'ball', PI / 8); karo(k, (e * .78, 1.3, 2.89), .34, .8)
    ebermal(k, (1.75, 0, 1.45), .95, -.35, .34); gal(k, (.75, 0, 1.55), .4); gal(k, (-.75, 0, 1.4), -.3, OCK, 0xa85a2c); [schildg(k, (-1.35 - i * .3, .36, .1), 0, 1.1) for i in range(3)]; [schildg(k, (1.35 + i * .3, .36, .1), 0, 1.1) for i in range(3)]; [amphore(k, (-2.2 + i * .2, 0, .5 + .1 * (i % 2)), 1.1) for i in range(4)]; [flagge(k, (e * 2.45, 0, .55), 2.3, .5, .46, .01 if e < 0 else PI) for e in (1, -1)]; k.mark('spots', (0, 0, 2.15), PI)
# ====================================================================== Wohnhäuser
def fhome_34_0(k):                                                       # Rundhaus mit Flechtzaun und Schwein
    bod(k, 2.9, 2.9, WIESE, 14, 3, 2); rund(k, (-.1, 0, -.3), .72, .52, 1.15, 12, .26, rows=4, tip='ball'); flecht(k, (.75, .95), (1.25, .5)); schwein(k, (.95, 0, .45), .8, .9); stp(k, (-1.05, 0, .5), 2, 3, .5, .06, .4); k.mark('spots', (0, 0, 1.2), PI)
def fhome_34_0_b(k):                                                     # kleine Langhütte, Kessel davor
    bod(k, 2.9, 2.9, WIESE, 14, 3, 2); halle(k, (0, 0, -.4), 1.15, 1.35, .5, 1.0, 0, .26, .2, 4, KARO, fen=0, tw=.28, th=.5, seit=1, pf_=3); kesselg(k, (.85, 0, .75), .6); flecht(k, (-1.25, .95), (-.6, 1.1)); jug(k, (-.75, 0, .6), 1.1, 0xb5673a); k.mark('spots', (0, 0, 1.2), PI)
def fhome_34_0_c(k):                                                     # zwei verbundene Rundhütten
    bod(k, 2.9, 2.9, WIESE, 14, 3, 2); rund(k, (.3, 0, -.4), .62, .5, 1.1, 12, .24, rows=4, tip='ball'); rund(k, (-.68, 0, .15), .38, .42, .7, 10, .18, tuer=.3, rows=3, tip='ball', band=BAHN); brt(k, (.95, 0, .75), 2, .3, .5, .3); gans(k, (.3, 0, .85), 1.2, .9); gans(k, (.05, 0, 1.0), .4, .8); k.mark('spots', (0, 0, 1.2), PI)
def fhome_34_1(k):                                                       # Bauernhof: Rundhaus mit Vorbau, Speicher
    bod(k, 2.9, 2.9, WIESE, 14, 3, 2); rund(k, (-.3, 0, -.35), .78, .62, 1.3, 14, .26, vorbau=True, rows=4, tip='rad', fen=(1.05,)); speicher(k, (.95, 0, -.75), .55, .4, .5, .34, .48); flecht(k, (.8, 1.05), (1.25, .55)); jug(k, (.35, 0, .72), 1.1, 0xb5673a); amphore(k, (.52, 0, .6), .9); k.mark('spots', (0, 0, 1.2), PI)
def fhome_34_1_b(k):                                                     # Langhaus mit Webstuhl
    bod(k, 2.9, 2.9, WIESE, 14, 3, 2); halle(k, (-.15, 0, -.4), 1.45, 1.5, .62, 1.15, 0, .26, .24, 4, KARO, tw=.32, th=.5, pf_=4, seit=2, zier='triskel')
    with k.at((.98, 0, .72), -.3): [k.rod(EICH2, (e * .24, 0, .05), (e * .22, .72, -.05), .025, 4) for e in (1, -1)]; k.rod(EICH3, (-.29, .7, -.05), (.29, .7, -.05), .025, 4); karo(k, (0, .69, -.02), .36, .4)
    jug(k, (-1.0, 0, .6), 1.1, 0xb5673a); k.mark('spots', (0, 0, 1.2), PI)
def fhome_34_1_c(k):                                                     # Töpferhof: Rundhaus und Brennofen
    bod(k, 2.9, 2.9, mix(WIESE, HOF, .5), 14, 3, 2); rund(k, (.3, 0, -.4), .76, .62, 1.3, 14, .26, rows=4, tip='rad', fen=(-.95,)); lat(k, [(.32, 0), (.33, .18), (.22, .42), (.1, .52)], [0xa9683f, 0xb9774a, 0xa9683f], 9, (-.85, 0, .35), cap=EICHD); qd(k, 0xff9a3c, (-.85, .06, .675), (.18, .16), 'g'); k.mark('smoke', (-.85, .6, .35)); [topf(k, (-.3 + i * .22, 0, .85 + .08 * (i % 2)), .95, c, None, i % 3) for i, c in enumerate((0xb5673a, 0x8a4a30, 0xc77a48))]; pl(k, EICH3, (.95, .3, .55), (.5, .04, .22)); [bx(k, EICH2, (.95 + e * .2, 0, .65), (.05, .3, .18)) for e in (1, -1)]; [topf(k, (.8 + i * .16, .34, .66), .6, 0xc77a48, KREI, i % 2) for i in range(3)]; k.mark('spots', (-.1, 0, 1.25), PI)
def steinhaus(k, p, w, L, h1, h2, rh, ry=0, band=KARO, zier='triskel', nf=2, gal_=True):
    """Stadthaus im Oppidum: Erdgeschoss in Balkenmauer, bemalter Lehmstock mit Galerie, Strohdach mit Bronze"""
    with k.at(p, ry):
        murus(k, (0, 0, 0), w, h1, L, 0, dicht=.8); tuerg(k, (-w * .2, .02, L / 2 + .03), .32, min(.52, h1 - .1)); fensterg(k, (w * .25, h1 * .38, L / 2 + .03), .18, .2)
        with k.at((0, h1 + .06, 0)):
            wand(k, (0, 0, 0), w + .1, h2, L + .1, 0, LEHM, 4, .05); [fensterg(k, ((i - (nf - 1) / 2) * w / nf, h2 * .28, L / 2 + .062), .18, .22) for i in range(nf)]; [fensterg(k, (s * (w / 2 + .062), h2 * .28, 0), .18, .22, s * PI / 2) for s in (1, -1)]; gab(k, (0, h2, 0), L + .12, w + .1, rh * .97, LEHM, PI / 2); reet(k, (0, h2, 0), w + .1, L + .1, rh, .25, .26, 0, 4, None, band); zier == 'rad' and (rng(k, T, (0, h2 + rh * .37, L / 2 + .06), rh * .2, .03, 12), radz(k, (0, h2 + rh * .37, L / 2 + .12), rh * .2)); zier == 'triskel' and triskel(k, (0, h2 + rh * .37, L / 2 + .06), rh * .19); triskel(k, (0, h2 + rh * .37, -L / 2 - .06), rh * .17, PI); fensterg(k, (0, h2 * .28, -L / 2 - .062), .18, .22, PI)
            if gal_: bx(k, EICH2, (0, -.04, L / 2 + .2), (w + .14, .06, .3), ohne=()); [pl(k, T if i % 2 else EICH3, (-w / 2 + w * (i + .5) / 8, .02, L / 2 + .31), (w / 8 * .72, .19, .03)) for i in range(8)]; k.box(EICH2, (0, .2, L / 2 + .325), (w + .14, .045, .06), b=0); [k.beam(EICH2, (s * w * .44, -.26, L / 2), (s * w * .44, -.02, L / 2 + .3), .05, .05, 0) for s in (1, -1)]
def fhome_34_2(k):                                                       # Stadthaus mit Galerie und Rundturm
    bod(k, 2.95, 2.95, HOF, 14, 3, 2); pfl(k, (0, 0, .85), 2.0, .7, BRU3, BRU, .36); steinhaus(k, (.28, 0, -.4), 1.25, 1.25, .66, .56, .95, zier='rad')
    with k.at((-.72, 0, -.3)): lat(k, [(.42, 0), (.41, .66)], BRU, 11, cap=False); [bx(k, EICH3, (math.sin(a) * .4, y, math.cos(a) * .4), (.09, .09, .06), (0, a, 0)) for y in (.15, .42) for a in [i / 6 * TAU + y * 2 for i in range(6)]]; lat(k, [(.44, .66), (.44, 1.35)], LEHM, 11, cap=False); lat(k, [(.455, 1.05), (.455, 1.17)], T, 11, cap=False); lat(k, [(.46, .66), (.46, .73)], EICH2, 11, cap=False); [fensterg(k, (math.sin(a) * .425, .8, math.cos(a) * .425), .14, .17, a) for a in (0, -PI / 2)]; kegel(k, (0, 1.35, 0), .62, 1.0, 11, 4, BAHN, 'rad', bronze=True)
    amphore(k, (.95, 0, .6), .95); amphore(k, (1.1, 0, .5), .85); gal(k, (.55, 0, .8), .3); k.mark('spots', (0, 0, 1.2), PI)
def fhome_34_2_b(k):                                                     # Händlerhaus: breite Halle mit Laube und Eberzeichen
    bod(k, 2.95, 2.95, HOF, 14, 3, 2); pfl(k, (0, 0, .85), 2.0, .7, BRU3, BRU, .36); murus(k, (0, 0, -.35), 2.1, .3, 1.55, 0); halle(k, (0, .34, -.45), 1.5, 1.2, .72, 1.15, 0, .28, .42, 4, KARO, tw=.36, th=.52, zier='eber', seit=1); [pfosten(k, (e * .72, .34, .33), .76, .05) for e in (1, -1)]; stu(k, (0, 0, .42), .6, 4, .1, .085, BRU3); [ballen(k, p, .8, c) for p, c in (((-.95, 0, .75), 0xe9dcc0), ((-.75, 0, .95), OCK))]; [amphore(k, (.8 + i * .16, 0, .65), .9) for i in range(3)]; k.mark('spots', (0, 0, 1.2), PI)
def fhome_34_2_c(k):                                                     # Hof mit großem Rundhaus auf Steinsockel, Garten
    bod(k, 2.95, 2.95, HOF, 14, 3, 2); lat(k, [(1.12, 0), (1.08, .26)], BRU, 14, (-.05, 0, -.3), cap=BRU3); [bx(k, EICH3, (-.05 + math.sin(a) * 1.07, .08, -.3 + math.cos(a) * 1.07), (.1, .1, .07), (0, a, 0)) for a in [i / 12 * TAU + .26 for i in range(12)]]; rund(k, (-.05, .26, -.3), .86, .74, 1.45, 14, .27, vorbau=False, rows=5, tip='eber', fen=(-.85, .85, 2.2, -2.2), bronze=True); stu(k, (-.05, 0, .62), .55, 3, .13, .09, BRU3); beet(k, (.95, 0, .9), .6, .35, 3); [pfosten(k, (-.05 + e * .42, .0, 1.05), .7, .04) for e in (1, -1)]; k.mark('spots', (-.05, 0, 1.25), PI)
# ====================================================================== Volksbau
def uniq_34(k):                                                          # Druidenhain: alte Eichen mit Misteln, Steinkreis, großer Kessel, geschnitzte Pfähle, Quelle
    bod(k, 4.45, 4.45, mix(WIESE, 0x5f8a3c, .45)); lat(k, [(1.22, .045), (1.2, .06)], mix(WIESE, HOF, .45), 14, (0, 0, .25)); eiche(k, (0, 0, -1.4), 1.12, 5, True, .6); eiche(k, (-1.72, 0, -.75), .82, 3); eiche(k, (1.72, 0, -.8), .85, 3)
    for i, a in enumerate((.62, 1.18, 1.75, 2.35, -.62, -1.18, -1.75, -2.35)): menhir(k, (math.sin(a) * 1.4, .02, .25 + math.cos(a) * 1.25), (.62, .74, .86, .95)[i % 4], 1., a, True)
    kesselg(k, (0, .04, .25), 1.35); bx(k, BRU3, (0, .04, -.62), (.95, .3, .42)); bx(k, BRU2, (0, .34, -.62), (1.08, .08, .52)); qd(k, T, (0, .1, -.408), (.6, .2)); spirale(k, (0, .2, -.402), .08, 0, KREI); lat(k, [(.03, 0), (.1, .05), (.12, .09)], BRZ, 8, (-.3, .42, -.62), cap=MIST); [k.ball(MIST, (.18 + i * .12, .45, -.62), .06, 0, .2) for i in range(3)]
    for x, z, kind in ((-1.0, 1.75, 'rad'), (1.0, 1.75, 'eber'), (-1.95, .55, 'eber'), (1.95, .55, 'rad')):
        pfosten(k, (x, 0, z), 1.35, .095, EICH3, T, BRZ); [spirale(k, (x, y, z + .098), .06, 0, KREI, .018, 1, 7) for y in (.45, .85)]
        eberz(k, (x, 1.4, z), .42, PI if x > 0 else 0, BRZ, .1) if kind == 'eber' else radz(k, (x, 1.6, z), .19)
    [karo(k, (e * 1.48, 1.12, 1.15), .42, .62, -e * .9) for e in (1, -1)]; [k.rod(EICH2, (e * 1.0, 1.13, 1.75), (e * 1.95, 1.13, .55), .02, 4) for e in (1, -1)]; lat(k, [(.3, 0), (.32, .12), (.25, .13)], BRU2, 9, (1.55, 0, 1.45), cap=0x5fb0c4)
    [karo(k, (e * .62, 1.0, -1.02), .3, .6) for e in (1, -1)]; [k.rod(EICH2, (e * .62 - .22, 1.01, -1.03), (e * .62 + .22, 1.01, -1.03), .02, 4) for e in (1, -1)]; [k.rod(EICH2, (e * .62 + q * .2, 0, -1.05), (e * .62 + q * .2, 1.06, -1.05), .025, 4) for e in (1, -1) for q in (1, -1)]
    gal(k, (-.62, .04, .55), 2.0, 0xf2ecdc, 0xe9e4da, 1.05); gal(k, (.5, .04, .75), -2.4, T); k.mark('spots', (0, 0, 1.95), PI)
# ====================================================================== Truppenbauten
def puppe(k, p, ry=0):
    """Übungspfahl mit Strohmann und Langschild"""
    with k.at(p, ry): k.rod(EICH2, (0, 0, 0), (0, .8, 0), .035, 5); k.rod(EICH2, (-.24, .52, 0), (.24, .52, 0), .025, 4); lat(k, [(.07, .28), (.11, .42), (.07, .6)], STROH2, 7); k.ball(STROH3, (0, .7, 0), .075, 0); schildg(k, (-.16, .42, .1), 0, .75)
def scheibeg(k, p, ry=0, s=1.):
    """Strohscheibe am Pfahl mit bemalten Ringen und Pfeilen"""
    with k.at(p, ry, s): [k.rod(EICH2, (q * .22, 0, -.02), (q * .16, .82, -.1), .03, 4) for q in (1, -1)]; k.rod(EICH2, (0, 0, -.4), (0, .7, -.12), .028, 4); rng(k, STROH2, (0, .52, -.06), .3, .09, 12); [disc(k, c, (0, .52, .034 + i * .004), r, 12) for i, (c, r) in enumerate(((T, .24), (KREI, .16), (T, .085)))]; k.at((0, .52, .05)).__enter__(); arrows(k, ((.07, .05), (-.1, -.04))); k.st.pop()
def schildwand(k, p, n=4, ry=0, sp=.3, s=1.):
    """Gestell mit Langschilden"""
    with k.at(p, ry): w = n * sp; [k.rod(EICH2, (q * w / 2, 0, -.05), (q * w / 2, .5, -.05), .028, 4) for q in (1, -1)]; k.rod(EICH3, (-w / 2 - .05, .44, -.05), (w / 2 + .05, .44, -.05), .024, 4); [schildg(k, (-w / 2 + sp * (i + .5), .32, .03), 0, s, -.12) for i in range(n)]
def offen(k, p, w, L, h, rh, ry=0, band=BAHN, over=.2, n=None):
    """Offenes Strohdach auf bemalten Pfosten, First entlang x"""
    with k.at(p, ry):
        [pfosten(k, (x * (w / 2 - .06), 0, z * (L / 2 - .06)), h, .05) for x in ((-1, 0, 1) if w > 1.8 else (-1, 1)) for z in (1, -1)]; [k.box(EICH2, (0, h - .02, z * (L / 2 - .06)), (w, .07, .08), b=0) for z in (1, -1)]; reet(k, (0, h + .04, 0), L, w, rh, over, .16, PI / 2, 4, None, band)
        [k.add([(e * (w / 2 - .03), h + .04, L / 2 - .02), (e * (w / 2 - .03), h + .04, -L / 2 + .02), (e * (w / 2 - .03), h + rh * .92, 0)], [(0, 1, 2), (2, 1, 0)], EICH) for e in (1, -1)]
def n34_barracks_0(k):                                                   # Kriegerhaus mit Übungsplatz
    bod(k, 4.45, 4.45, WIESE); halle(k, (-.75, 0, -1.05), 1.7, 1.9, .72, 1.35, 0, .3, .3, 5, KARO, tw=.42, th=.54, zier='eber'); lat(k, [(.95, .045), (.93, .06)], HOF, 12, (.75, 0, .85)); [puppe(k, (x, 0, z), r) for x, z, r in ((1.45, .2, -.3), (.75, .1, .1), (1.7, 1.0, -.8))]; schildwand(k, (-1.35, 0, .85), 4, .1); stand_(k, (1.35, 0, -.95), -.1, 1.1, 'spear', 5, EICH2); flecht(k, (.5, -1.75), (2.0, -1.75), (2.05, -.6)); gal(k, (.55, 0, .75), .9); gal(k, (.95, 0, 1.05), -2.2, OCK, 0xa85a2c); standarte(k, (-1.95, 0, 1.35), 1.7); flagge(k, (2.0, 0, -.25), 1.9, .48, .44, PI); k.mark('spots', (0, 0, 1.85), PI)
def n34_barracks_1(k):                                                   # Kriegerhof des Oppidums: Halle auf Balkenmauer, Rundturm, Hof
    bod(k, 4.45, 4.45, HOF); pfl(k, (.1, 0, .75), 3.2, 1.7, BRU3, BRU, .42); murus(k, (.3, 0, -1.2), 3.2, .42, 1.75, 0); halle(k, (.75, .48, -1.15), 1.75, 1.5, .82, 1.4, 0, .28, .26, 5, KARO, tw=.44, th=.58, zier='eber'); stu(k, (.75, 0, -.33), .8, 4, .13, .11, BRU3)
    with k.at((-1.2, 0, -1.1)): turm_(k, .62, 1.0, 1.0, 1.55)
    [murus(k, (e * 1.45, 0, 1.95), 1.35, .55, .34) for e in (1, -1)]; [(pfosten(k, (e * .68, 0, 1.95), 1.2, .08), eberz(k, (e * .68, 1.21, 1.95), .34, PI if e > 0 else 0)) for e in (1, -1)]; [puppe(k, (x, 0, z), r) for x, z, r in ((-1.55, .55, .4), (-1.0, .3, .1))]; schildwand(k, (1.5, 0, .35), 4, -.1); stand_(k, (1.75, 0, 1.2), -PI / 2, .9, 'sword', 4, EICH2); gal(k, (-.7, 0, .85), -2.5); gal(k, (.4, 0, .6), .3, OCK, 0xa85a2c); [flagge(k, (e * 2.05, 0, -.15), 2.0, .48, .44, .01 if e < 0 else PI) for e in (1, -1)]; k.mark('spots', (0, 0, 1.6), PI)
def turm_(k, r, h1, h2, dach, n=12, band=KARO, tuer=0., fen=(0, PI / 2, -PI / 2, PI), tip='rad', rows=5):
    """Rundturm: Balkenmauer unten, bemalter Lehmstock mit Galeriekranz oben"""
    lat(k, [(r * 1.06, 0), (r, .12), (r * .96, h1)], [BRU2, BRU], n, cap=False); [bx(k, EICH3, (math.sin(a) * r * .97, y, math.cos(a) * r * .97), (.1, .1, .06), (0, a, 0)) for j in range(max(1, round(h1 / .36))) for y in (.12 + j * .36,) for a in [(i + .5 * (j % 2)) / 9 * TAU for i in range(9)]]
    for _ in range(int(h1 * 16)): a = k.R(0, TAU); pl(k, mix(BRU2, BRU3, k.R()), (math.sin(a) * r * .97, k.R(.05, h1 - .12), math.cos(a) * r * .97), (.17, .09, .02), a)
    lat(k, [(r * 1.12, h1), (r * 1.12, h1 + .07)], EICH2, n, cap=True); k.add([(math.sin(i / n * TAU) * r * 1.12, h1, math.cos(i / n * TAU) * r * 1.12) for i in range(n)], [tuple(range(n))[::-1]], EICHD); lat(k, [(r * 1.03, h1 + .07), (r * 1.03, h1 + h2)], LEHM, n, cap=False); [bx(k, EICH2, (math.sin(a) * r * 1.02, h1 + .05, math.cos(a) * r * 1.02), (.075, h2, .06), (0, a, 0)) for a in [(i + .5) / 6 * TAU for i in range(6)]]
    lat(k, [(r * 1.045, h1 + h2 - .24), (r * 1.045, h1 + h2 - .1)], T, n, cap=False); [lat(k, [(r * 1.05, y), (r * 1.05, y + .018)], KREI, n, cap=False, jit=0) for y in (h1 + h2 - .255, h1 + h2 - .105)]; ra = r * 1.03 * math.cos(PI / n)
    for a in fen:
        with k.at((0, 0, 0), a): fensterg(k, (0, h1 + .07 + h2 * .25, ra + .012), .15, min(.24, h2 * .32))
    if tuer is not None:
        with k.at((0, 0, 0), tuer): tuerg(k, (0, .02, r * .97), .32, min(.58, h1 - .12))
    kegel(k, (0, h1 + h2 - .03, 0), r * 1.45, dach, n, rows, band, tip, bronze=True)
def n34_range_0(k):                                                      # Jagdhütte und Schießbahn am Waldrand
    bod(k, 4.45, 4.45, WIESE); rund(k, (-1.15, 0, -1.05), .78, .6, 1.25, 12, .26, vorbau=True, rows=5); [scheibeg(k, (x, 0, -1.15), 0, 1.15) for x in (.55, 1.4)]; eber(k, (1.6, 0, -.2), -.5, .95); stand_(k, (-1.5, 0, .75), .15, 1.1, 'bow', 4, EICH2); flecht(k, (.05, .75), (1.95, .75)); eiche(k, (1.95, 0, -1.85), .8, 2); eiche(k, (.1, 0, -1.95), .65, 1); gal(k, (.55, 0, 1.15), PI); gal(k, (1.35, 0, 1.2), PI, OCK, 0xa85a2c); flagge(k, (-2.0, 0, .3), 1.8, .48, .44, .01); hayb(k, (-.6, 0, .6), .3); k.mark('spots', (0, 0, 1.9), PI)
def n34_range_1(k):                                                      # Schützenhof: lange offene Halle auf Balkenmauer, Scheibenreihe
    bod(k, 4.45, 4.45, HOF); murus(k, (-.95, 0, -1.2), 2.2, .5, 1.5); wand(k, (-.95, .56, -1.2), 2.1, .66, 1.4, 0, LEHM, 5, .05); [fensterg(k, (-.95 + x, .8, -.485), .18, .22) for x in (-.7, 0, .7)]; [fensterg(k, (-.95 + x, .8, -1.915), .18, .22, PI) for x in (-.7, 0, .7)]; tuerg(k, (-.95, .02, -.44), .36, .44); gab(k, (-.95, 1.22, -1.2), 2.12, 1.4, 1.1, LEHM); reet(k, (-.95, 1.22, -1.2), 1.4, 2.1, 1.15, .3, .24, PI / 2, 5, None, KARO); [triskel(k, (-.95 + e * 1.07, 1.62, -1.2), .2, e * PI / 2) for e in (1, -1)]
    murus(k, (1.25, 0, -1.95), 1.6, 1.0, .3, 0); [scheibeg(k, (x, 0, -1.35), 0, 1.1) for x in (.8, 1.65)]; eber(k, (1.7, 0, -.35), -.4, .95); offen(k, (1.2, 0, .85), 1.5, .85, .72, .5); stand_(k, (1.2, 0, .8), 0, 1.0, 'bow', 4, EICH2); schildwand(k, (-1.3, 0, .55), 4, .05); gal(k, (-.3, 0, .55), 2.4); gal(k, (.35, 0, .15), PI, OCK, 0xa85a2c); [flagge(k, (x, 0, z), 2.0, .48, .44, r) for x, z, r in ((-2.05, .1, .01), (2.05, .2, PI))]; k.mark('spots', (-.3, 0, 1.6), PI)
def wagen34(k, p, ry=0, s=1.):
    """Abgestellter Streitwagen: leichter Kasten mit gebogenen Seiten, Deichsel, Speichenräder"""
    with k.at(p, ry, s): bx(k, EICH3, (0, .24, 0), (.5, .05, .46), ohne=()); [k.tube(T, [(q * .25, .28, -.22), (q * .27, .52, -.1), (q * .27, .52, .1), (q * .25, .28, .24)], .025, 5, 't') for q in (1, -1)]; [schildg(k, (q * .275, .4, 0), q * PI / 2, .62, 0) for q in (1, -1)]; k.rod(EICH2, (0, .26, .2), (0, .12, 1.25), .028, 5); k.rod(EICH2, (-.32, .13, 1.18), (.32, .13, 1.18), .025, 4); k.rod(EICH2, (-.38, .24, 0), (.38, .24, 0), .025, 4); [radz(k, (q * .36, .24, 0), .24, PI / 2, EICH2, 8, .05, 12) for q in (1, -1)]
def n34_stable_0(k):                                                     # Pferdestall mit Koppel und Streitwagen
    bod(k, 4.45, 4.45, WIESE)
    with k.at((-.5, 0, -1.2)): bx(k, BRU2, (0, 0, 0), (2.6, .08, 1.3)); bx(k, LEHM, (0, .08, 0), (2.5, .98, 1.2)); [fensterg(k, (x, .42, -.612), .18, .2, PI) for x in (-.8, 0, .8)]; [pl(k, EICH2, (x, .06, -.6), (.08, .98, .03), PI) for x in (-1.2, -.4, .4, 1.2)]; boxen(k, (0, .04, .605), 4, 2.4, .8, (0x8a5a34, 0xd8cbb4, None, 0x5a3c26), EICH3, EICH2, EICHD); band_(k, (0, .9, .605), 2.4, .11); gab(k, (0, 1.06, 0), 2.52, 1.2, 1.0, LEHM); reet(k, (0, 1.08, 0), 1.2, 2.5, 1.05, .16, .22, PI / 2, 5, None, KARO); [triskel(k, (e * 1.27, 1.42, 0), .17, e * PI / 2) for e in (1, -1)]
    wagen34(k, (1.5, 0, -1.0), .3, 1.05); flecht(k, (-2.0, .35), (-2.0, 1.65), (-.55, 1.75)); nag(k, (-1.3, 0, .95), .8, 0x8a5a34, 1.02); nag(k, (1.2, 0, 1.05), -.9, 0xd8cbb4, 1.02); trough(k, (-.35, 0, .55), .2, .8, EICH3); hayb(k, (1.95, 0, .25), .2); hayb(k, (1.85, 0, .6), -.1); gal(k, (.65, 0, .85), 1.2); flagge(k, (2.05, 0, -.1), 1.8, .48, .44, PI); k.mark('spots', (0, 0, 2.0), PI)
def n34_stable_1(k):                                                     # Marstall: Steinbau mit Boxen, Kopfbau, Wagenremise
    bod(k, 4.45, 4.45, HOF); pfl(k, (0, 0, .25), 3.6, 1.0, BRU3, BRU, .42)
    with k.at((-.85, 0, -1.2)): murus(k, (0, 0, 0), 2.4, .95, 1.4, 0, 'hlr'); boxen(k, (0, .04, .71), 4, 2.3, .74, (0x5a3c26, 0xd8cbb4, 0x8a5a34, 0x3a2a20), EICH3, EICH2, EICHD); band_(k, (0, .84, .705), 2.3, .12); gab(k, (0, 1.0, 0), 2.42, 1.4, 1.1, LEHM); reet(k, (0, 1.0, 0), 1.4, 2.4, 1.15, .18, .2, PI / 2, 5, None, KARO, fc=BRZ); triskel(k, (-1.22, 1.4, 0), .19, -PI / 2)
    steinhaus(k, (1.25, 0, -1.2), 1.35, 1.5, .72, .6, 1.15, zier='rad'); wagen34(k, (1.45, 0, .55), -.5, 1.05); nag(k, (-1.4, 0, .75), .7, 0xd8cbb4, 1.05); nag(k, (-.35, 0, 1.0), -.8, 0x5a3c26, 1.05); trough(k, (-1.85, 0, 1.55), .1, .8, EICH3); gal(k, (.35, 0, .75), 1.2); [flagge(k, (x, 0, z), 2.0, .48, .44, r) for x, z, r in ((-2.05, .1, .01), (2.05, -.1, PI))]; k.mark('spots', (.3, 0, 1.8), PI)
def standg(k, p, ry=0, art='amph', w=1.1):
    """Marktstand mit kariertem Dach"""
    with k.at(p, ry):
        [k.rod(EICH2, (x * w / 2, 0, z), (x * w / 2, .98 if z < 0 else .74, z), .03, 5) for x in (1, -1) for z in (-.3, .3)]; awn(k, (0, 1.0, -.34), w + .16, .72, .26, 6, T, 0xe6cd98); bx(k, EICH3, (0, .3, .05), (w - .06, .05, .46)); bx(k, EICH2, (0, 0, .05), (w - .16, .3, .36))
        for i in range(4):
            x = -w / 2 + w * (i + .5) / 4
            if art == 'amph': amphore(k, (x, .33, .05), .62)
            elif art == 'salz': bx(k, 0xf4f1ea, (x, .35, .05), (.15, .08 + .05 * (i % 2), .2))
            elif art == 'tuch': bx(k, (T, OCK, 0x5f8a4a, T)[i], (x, .35, .05), (.17, .1 + .06 * (i % 2), .3))
            elif art == 'bronze': (lat(k, [(.03, 0), (.085, .05), (.09, .1)], BRZ, 7, (x, .35, .05), cap=EICHD) if i % 2 else rng(k, BRZ2, (x, .44, .05), .08, .025, 8))
            else: k.blob(0xb5674a, (x, .4, .05), (.07, .05, .1), 0, .1)
def n34_market_0(k):                                                     # Tauschplatz: Wein, Salz, Tuch und Schinken um den Eberpfahl
    bod(k, 4.45, 4.45, WIESE); lat(k, [(1.25, .045), (1.22, .06)], HOF, 14, (0, 0, .2)); standg(k, (-1.25, 0, -1.2), .2, 'amph'); standg(k, (.25, 0, -1.5), 0, 'schinken'); standg(k, (-1.6, 0, .45), PI / 2 - .2, 'salz'); standg(k, (1.6, 0, .55), -PI / 2 + .2, 'tuch'); speicher(k, (1.6, 0, -1.35), .9, .5, .8, .4, .62); pfosten(k, (0, 0, .15), 1.5, .09); eberz(k, (0, 1.55, .15), .5, 0, BRZ, .1); karre(k, (-.95, 0, 1.55), .3, 'hay'); schwein(k, (.65, 0, 1.3), 2.); schwein(k, (.95, 0, 1.55), 1., .7); gal(k, (-.75, 0, -.4), PI); gal(k, (.55, 0, .35), 1.5, OCK, 0xa85a2c); flagge(k, (-2.05, 0, -.4), 1.8, .48, .44, .01); k.mark('spots', (0, 0, 1.8), PI)
def n34_market_1(k):                                                     # Markthalle: offene Pfostenhalle, Münzprägung, Amphorenlager
    bod(k, 4.45, 4.45, HOF); pfl(k, (0, 0, .5), 3.7, 2.4, BRU3, BRU, .44); murus(k, (0, 0, -1.25), 3.3, .16, 1.75)
    with k.at((0, .22, -1.25)):
        [pfosten(k, (x, 0, z), 1.0, .07) for x in (-1.45, -.5, .5, 1.45) for z in (.72, -.72)]; [k.box(EICH2, (0, .98, z), (3.05, .08, .1), b=0) for z in (.72, -.72)]; wand(k, (0, 1.06, 0), 3.0, .42, 1.5, 0, LEHM, 7, .05, True); gab(k, (0, 1.48, 0), 3.0, 1.5, 1.2, LEHM); reet(k, (0, 1.48, 0), 1.5, 3.0, 1.25, .3, .24, PI / 2, 5, None, ZWEI, fc=BRZ); [triskel(k, (e * 1.52, 1.9, 0), .21, e * PI / 2) for e in (1, -1)]
        k.box(EICHD, (0, 1.02, 0), (2.95, .04, 1.45), b=0); [amphore(k, (-1.2 + i * .19, 0, .3 - .2 * (i % 2)), 1.05) for i in range(5)]; [ballen(k, (x, 0, .2), .95, c) for x, c in ((.0, 0xe9dcc0), (.35, OCK))]; [bar(k, (x, 0, .1), 1.05) for x in (.85, 1.15)]
        with k.at((0, 1.48, .78)): gab(k, (0, 0, -.35), .8, .95, .8, LEHM, PI / 2); reet(k, (0, 0, -.35), .95, .8, .85, .2, .2, 0, 3, 3, BAHN); rng(k, T, (0, .3, .052), .18, .03, 12); radz(k, (0, .3, .11), .18)
    standg(k, (-1.45, 0, .75), .35, 'bronze'); standg(k, (1.45, 0, .75), -.35, 'tuch'); gal(k, (.5, 0, .45), .5); gal(k, (-.55, 0, .5), 2.2, OCK, 0xa85a2c); ebermal(k, (1.5, 0, 1.75), .72, -.2, .3); [flagge(k, (e * 2.05, 0, -.15), 2.0, .48, .44, .01 if e < 0 else PI) for e in (1, -1)]; k.mark('spots', (-.1, 0, 1.6), PI)
def n34_temple_0(k):                                                     # Heilerhaus: Rundhaus der Kräuterkundigen, Quellbecken, Beete
    bod(k, 4.45, 4.45, WIESE); rund(k, (-.6, 0, -1.0), .98, .66, 1.6, 14, .3, vorbau=True, rows=5, fen=(.95, -.95)); lat(k, [(.48, 0), (.5, .16), (.4, .17)], BRU2, 11, (1.3, 0, .2), cap=0x5fb0c4); menhir(k, (1.35, 0, -.45), .85, 1.); beet(k, (-1.45, 0, 1.05), .8, .45, 4); beet(k, (-1.45, 0, 1.65), .8, .4, 4); eiche(k, (1.7, 0, -1.65), .85, 3); heil(k, (.5, .95, -.2), .16); k.rod(EICH2, (.5, 0, -.24), (.5, .98, -.24), .035, 5)
    [k.rod(EICH2, (x, 0, .85), (x, .72, .85), .025, 4) for x in (.35, 1.05)]; k.rod(EICH3, (.3, .7, .85), (1.1, .7, .85), .02, 4); [k.cone(c, (.42 + i * .14, .68, .85), .05, -.24, 5) for i, c in enumerate((0x7fae4a, 0x8e6bd8, 0x9fae5a, 0xd9b04a, 0x5f9440))]; gal(k, (.55, 0, .35), 1.4, 0xf2ecdc, 0xe9e4da); flagge(k, (-2.05, 0, .1), 1.8, .48, .44, .01); k.mark('spots', (0, 0, 1.75), PI)
def n34_temple_1(k):                                                     # Umgangstempel: hoher Kernbau mit umlaufender Pfostenhalle
    bod(k, 4.45, 4.45, mix(WIESE, HOF, .5)); pfl(k, (0, 0, 1.3), 1.5, 1.3, BRU3, BRU, .4); murus(k, (0, 0, -.75), 3.0, .34, 2.7); stu(k, (0, 0, .6), 1.0, 4, .12, .1, BRU3)
    with k.at((0, .4, -.75)):
        for i in range(4):                                               # Umgang mit Pultdach
            with k.at((0, 0, 0), i * PI / 2):
                L = 1.3 if i % 2 == 0 else 1.42; W = 2.84 if i % 2 == 0 else 2.6; [pfosten(k, (x * (W / 2 - .06), 0, L - .15), .82, .055) for x in ((-1, -.36, .36) if i == 0 else (-1, -.33, .33))]; k.box(EICH2, (0, .8, L - .15), (W, .08, .1), b=0)
                a, b = (-W / 2 - .14, .8, L + .06), (W / 2 + .14, .8, L + .06); c, d = (.8, 1.42, .72), (-.8, 1.42, .72); n = 8
                for j in range(3):
                    f = lambda u, t: tuple((a[q] + (b[q] - a[q]) * u) * (1 - t) + (d[q] + (c[q] - d[q]) * u) * t + (0, .05, .02)[q] * (1 if t == j / 3 else 0) for q in range(3))
                    for m in range(n): lage(k, f(m / n, j / 3), f((m + 1) / n, j / 3), f((m + 1) / n, (j + 1) / 3), f(m / n, (j + 1) / 3), (0, 1, .6), 'z' if j == 1 else None)
                k.add([a, b, (b[0], .73, b[2] - .02), (a[0], .73, a[2] - .02)], [(3, 2, 1, 0)], STROHD); k.add([a, b, c, d], [(3, 2, 1, 0)], EICHD)
        bx(k, LEHM, (0, 0, 0), (1.5, 2.0, 1.4)); [bx(k, EICH2, (x * .75, 0, z * .7), (.1, 2.0, .1)) for x in (1, -1) for z in (1, -1)]; [band_(k, (math.sin(r) * d, 1.78, math.cos(r) * d), w, .15, r) for r, d, w in ((0, .702, 1.4), (PI, .702, 1.4), (PI / 2, .752, 1.3), (-PI / 2, .752, 1.3))]; [fensterg(k, (math.sin(r) * d + math.cos(r) * u, 1.5, math.cos(r) * d - math.sin(r) * u), .15, .2, r) for r, d in ((0, .705), (PI, .705), (PI / 2, .755), (-PI / 2, .755)) for u in (-.35, .35)]; tuerg(k, (0, 0, .71), .48, .68)
        kegel(k, (0, 2.0, 0), 1.18, 1.35, 4, 5, None, 'rad', PI / 4, bronze=True); heil(k, (0, 1.0, 1.35), .15)
    lat(k, [(.42, 0), (.44, .18), (.35, .19)], BRU2, 10, (-1.5, 0, 1.3), cap=0x5fb0c4); beet(k, (1.5, 0, 1.45), .8, .45, 4); [eiche(k, (e * 1.95, 0, -1.95), .62, 2) for e in (1, -1)]; gal(k, (.5, 0, 1.1), .4, 0xf2ecdc, 0xe9e4da); [flagge(k, (e * 1.95, 0, .75), 2.0, .46, .44, .01 if e < 0 else PI) for e in (1, -1)]; k.mark('spots', (0, 0, 1.85), PI)
def n34_siege_0(k):                                                      # Zimmerplatz: offene Halle, Widder mit Eberkopf, Katapult
    bod(k, 4.45, 4.45, HOF); offen(k, (-.75, 0, -1.2), 2.5, 1.35, .95, .95, band=KARO); bx(k, EICH3, (-.75, .42, -1.2), (1.7, .06, .4)); [bx(k, EICH2, (-.75 + x, 0, -1.2), (.08, .42, .36)) for x in (-.7, .7)]; [k.rod(CUT, (-1.4, .55, -1.3 + i * .16), (-.1, .55, -1.3 + i * .16), .05, 6) for i in range(2)]
    with k.at((-1.05, 0, .75), .25): [bx(k, EICH3, (e * .34, .26, 0), (.1, .12, 1.5)) for e in (1, -1)]; [k.beam(EICH2, (e * .34, .38, z), (0, 1.0, z), .08, .08, 0) for e in (1, -1) for z in (-.55, .5)]; k.rod(EICH2, (0, 1.0, -.7), (0, 1.0, .65), .045, 5); [k.rod(ROPE, (0, 1.0, z), (0, .58, z), .015, 3) for z in (-.4, .35)]; k.rod(EICH, (0, .55, -.75), (0, .55, .85), .085, 8); k.blob(BRZ, (0, .56, .98), (.12, .13, .19), 1, 0); k.cyl(tint(BRZ, .8), (0, .52, 1.13), .06, .07, 7, 1, (PI / 2, 0, 0)); [k.cone(KREI, (e * .08, .5, 1.08), .022, .13, 4, (.3, 0, -e * .4)) for e in (1, -1)]; [radz(k, (e * .44, .24, z), .24, PI / 2, EICH2, 6, .06, 10) for e in (1, -1) for z in (-.5, .5)]
    onager(k, (.75, 0, .7), -.3, .95); stp(k, (1.45, 0, -1.5), 3, 4, 1.2, .1, 0); brt(k, (1.6, 0, -.55), 4, .45, .9, .2); schildwand(k, (1.75, 0, .75), 3, -PI / 2); axe(k, (.25, 0, -.35), 0, .3, .5); gal(k, (.1, 0, 0), .8); [flagge(k, (e * 2.05, 0, -.15), 1.9, .48, .44, .01 if e < 0 else PI) for e in (1, -1)]; k.mark('spots', (-.05, 0, 1.75), PI)
# ====================================================================== kleine Bauten
def n34_tower_0(k):                                                      # Warte: Eichengerüst mit Flechtbrüstung und Strohkegel
    bod(k, 2.85, 2.85, WIESE); murus(k, (0, 0, -.1), 1.25, .3, 1.25, dicht=.8); [k.beam(EICH, (x * .5, .3, z * .5 - .1), (x * .42, 2.55, z * .42 - .1), .1, .1, 0) for x in (1, -1) for z in (1, -1)]; [k.beam(EICH3, (x * .5, .4, .4), (-x * .46, 1.5, .37), .05, .05, 0) for x in (1, -1)]; [k.beam(EICH3, (e * .5, .4, .4), (e * .46, 1.5, -.55), .05, .05, 0) for e in (1, -1)]
    bx(k, EICH2, (0, 1.5, -.1), (1.35, .08, 1.35), ohne=()); [[pl(k, T if i % 3 == 1 else mix(EICH3, EICH, k.R()), (math.sin(a) * .64 + math.cos(a) * u, 1.58, -.1 + math.cos(a) * .64 - math.sin(a) * u), (.15, .32, .03), a) for i, u in enumerate((-.54, -.36, -.18, 0, .18, .36, .54))] for a in (0, PI / 2, PI, -PI / 2)]; schildg(k, (0, 1.74, .6), 0, .95, 0); kegel(k, (0, 2.5, -.1), .98, 1.15, 10, 4, KARO, 'eber'); ladder(k, (.45, 0, .95), (.3, 1.55, .62)); standarte(k, (-1.05, 0, .65), 1.5, 0, .85); gal(k, (.0, 1.58, -.1), 0); k.rod(IRON, (1.0, 0, .75), (1.0, .7, .75), .03, 5); lat(k, [(.06, .68), (.15, .86)], BRZ, 7, (1.0, 0, .75), cap=EMBER); k.mark('fire', (1.0, .9, .75)); k.mark('spots', (0, 0, 1.25), PI)
def n34_tower_1(k):                                                      # Wehrturm: Balkenmauer, bemalter Lehmstock, Bronzereif
    bod(k, 2.85, 2.85, HOF)
    with k.at((0, 0, -.15)): turm_(k, .76, 1.45, 1.1, 1.75)
    [karo(k, (e * .36, 1.25, .56), .24, .6) for e in (1, -1)]; [k.rod(BRZ, (e * .36 - .15, 1.26, .56), (e * .36 + .15, 1.26, .56), .014, 4) for e in (1, -1)]; [flagge(k, (e * 1.18, 0, .75), 1.5, .4, .38, .01 if e < 0 else PI) for e in (1, -1)]; [schildg(k, (e * .92, .32, .62), e * .3, 1., -.2) for e in (1, -1)]; k.mark('spots', (0, 0, 1.25), PI)
def n34_arms_0(k):                                                       # Bronze- und Eisenschmiede
    bod(k, 2.85, 2.85, HOF); rund(k, (-.45, 0, -.6), .66, .58, 1.15, 12, .24, tuer=.35, rows=4, tip='ball')
    with k.at((.75, 0, -.55)): lat(k, [(.36, 0), (.34, .3), (.18, .75), (.12, 1.05)], [0xa9683f, 0xb9774a, 0x8f5636], 9, cap=EICHD); qd(k, 0xff9a3c, (0, .08, .345), (.2, .2), 'g'); k.mark('smoke', (0, 1.15, 0)); k.mark('fire', (0, .15, .36))
    anvil(k, (.55, 0, .3)); stand_(k, (-.75, 0, .75), .1, .8, 'sword', 4, EICH2); schildg(k, (1.1, .3, .45), -.4, 1., -.15); karo(k, (1.12, .95, .0), .3, .5); k.rod(EICH2, (1.12, 0, -.02), (1.12, 1.0, -.02), .03, 4); lat(k, [(.1, 0), (.11, .1), (.075, .17), (.02, .2)], BRZ, 8, (.95, .0, .85)); [feder34(k, (.95 + e * .1, .1, .85), e) for e in (1, -1)]; gal(k, (.2, 0, .35), 1.4); flagge(k, (-1.2, 0, -.05), 1.5, .4, .38, .01); k.mark('spots', (-.1, 0, 1.22), PI)
def feder34(k, p, s=1, h=.2, c=KREI):
    """Flügel für den Helm (flach, zweiseitig)"""
    x, y, z = p; k.add([(x, y, z + .03), (x + s * .03, y + h * .6, z + .02), (x + s * .05, y + h, z - .06), (x + s * .025, y + h * .45, z - .06), (x, y + .02, z - .03)], [(0, 1, 2, 3, 4), (4, 3, 2, 1, 0)], c, mt(c), jit=.03)
def n34_know_0(k):                                                       # Druidenschule: Rundhaus, bronzene Kalendertafel, Himmelspfahl
    bod(k, 2.85, 2.85, WIESE); rund(k, (-.35, 0, -.5), .8, .64, 1.4, 14, .26, rows=5, tip='rad', fen=(.95,))
    with k.at((.8, 0, .1), -.35): [k.rod(EICH2, (e * .28, 0, 0), (e * .28, .95, 0), .035, 5) for e in (1, -1)]; bx(k, BRZ, (0, .3, 0), (.58, .55, .035), ohne=()); [qd(k, EICH2, (-.18 + j * .18, .35 + i * .075, .021), (.13, .022)) for j in range(3) for i in range(6)]; bx(k, EICH2, (0, .88, 0), (.72, .06, .08), ohne=())
    lg(k, (-.25, 0, .75), .75, .08, .1, EICH3); lg(k, (.5, 0, .95), .6, .08, -.2, EICH3); gal(k, (.4, 0, .5), -.6, 0xf2ecdc, 0xe9e4da); gal(k, (-.15, 0, .95), 2.6, T, 0xd9a04a, .8); eiche(k, (1.1, 0, -1.05), .6, 3); flagge(k, (-1.22, 0, .2), 1.5, .4, .38, .01); k.mark('spots', (.1, 0, 1.25), PI)
def n34_castle_0(k):                                                     # Oppidum-Burg: Ringmauer als murus gallicus, vier Rundtürme, Königshalle auf hoher Terrasse
    bod(k, 6.0, 6.0, mix(WIESE, HOF, .6)); pfl(k, (0, 0, .9), 2.4, 2.4, BRU3, BRU, .48)
    [murus(k, (e * 1.42, 0, 2.25), 1.5, 1.1, .5, dicht=.5) for e in (1, -1)]; [murus(k, (e * 2.4, 0, 0), 3.6, 1.1, .5, PI / 2, 'vhlr', dicht=.4) for e in (1, -1)]; murus(k, (0, 0, -2.3), 3.8, 1.1, .5, dicht=.5)
    for e in (1, -1): zin34(k, (e * 1.42, 1.15, 2.47), 1.45); zin34(k, (e * 2.62, 1.15, 0), 3.4, e * PI / 2)
    zin34(k, (0, 1.15, -2.52), 3.6, PI)
    for x, z in ((-2.3, 2.2), (2.3, 2.2), (-2.25, -2.2), (2.25, -2.2)):
        with k.at((x, 0, z)): turm_(k, .5, 1.25, .6, 1.3, 10, KARO if z > 0 else BAHN, None, (0, PI / 2, -PI / 2) if z > 0 else (PI, 2.3 * (1 if x > 0 else -1)), 'rad' if z > 0 else 'ball', 4)
    with k.at((0, 0, 2.25)):                                             # Torhaus
        [murus(k, (e * .6, 0, 0), .36, 1.2, .8, dicht=.6) for e in (1, -1)]; bx(k, EICH2, (0, 1.2, 0), (1.62, .1, .9), ohne=()); wand(k, (0, 1.3, 0), 1.5, .5, .74, 0, LEHM, 5, .04); [fensterg(k, (x, 1.42, .385), .14, .18) for x in (-.45, .45)]; gab(k, (0, 1.8, 0), 1.52, .74, .72, LEHM); reet(k, (0, 1.8, 0), .74, 1.5, .78, .22, .18, PI / 2, 3, None, BAHN); eberz(k, (0, 1.42, .42), .42, 0, BRZ, .06); [k.rod(EICH2, (x, .02, .15), (x, 1.2, .15), .03, 4) for x in (-.3, -.1, .1, .3)]; [k.rod(EICH2, (-.42, y, .15), (.42, y, .15), .025, 4) for y in (.35, .75)]
    murus(k, (0, 0, -1.0), 2.7, 1.25, 1.75, dicht=.4)
    with k.at((0, 1.31, -1.05)): halle(k, (0, 0, 0), 1.8, 1.5, .9, 1.6, 0, .3, .3, 5, ZWEI, tw=.44, th=.62, zier='rad'); [with_turm(k, e) for e in (1, -1)]
    stu(k, (0, 0, -.13), .9, 9, .1, .14, BRU3); kesselg(k, (1.2, 0, .8), .9); schildwand(k, (-1.35, 0, .55), 4, .2); puppe(k, (-1.35, 0, 1.35), .4); gal(k, (.45, 0, 1.2), .3); gal(k, (-.5, 0, 1.0), -.3, OCK, 0xa85a2c); [flagge(k, (e * 1.0, 0, 2.78), 1.9, .46, .44, .01 if e < 0 else PI) for e in (1, -1)]; k.mark('spots', (0, 0, 2.85), PI)
def with_turm(k, e):
    with k.at((e * 1.2, 0, -.35)): lat(k, [(.34, -1.3), (.34, 1.2)], LEHM, 10, cap=False); lat(k, [(.355, .85), (.355, .97)], T, 10, cap=False); [bx(k, EICH2, (math.sin(a) * .335, 0, math.cos(a) * .335), (.06, 1.2, .05), (0, a, 0)) for a in [i / 5 * TAU for i in range(5)]]; fensterg(k, (0, .4, .335), .12, .2); kegel(k, (0, 1.2, 0), .54, 1.2, 10, 4, BAHN, 'ball', bronze=True)
def zin34(k, p, L, ry=0, h=.24):
    """Brüstung aus Flechtwerk mit bemalten Brettern"""
    with k.at(p, ry): n = max(3, round(L / .19)); [pl(k, T if i % 4 == 1 else mix(EICH3, EICH, k.R()), (-L / 2 + L * (i + .5) / n, 0, -.03), (L / n * .86, h + (.05 if i % 2 else 0), .04)) for i in range(n)]; [pl(k, mix(EICH3, EICH, k.R()), (L / 2 - L * (i + .5) / n, 0, -.03), (L / n * .86, h, .012), PI) for i in range(0, n, 2)]
def n34_store_0(k):                                                      # Vorratshof: Speicher auf Pfosten, Getreidegrube, Karren
    bod(k, 4.4, 2.9, WIESE); speicher(k, (-1.25, 0, -.5), 1.25, .75, 1.05, .46, .9, 0, KARO); speicher(k, (.25, 0, -.6), 1.0, .6, .9, .44, .72); lat(k, [(.44, 0), (.4, .14), (.2, .4), (.05, .5)], [STROH2, STROH, STROH3], 10, (1.55, 0, -.6)); karre(k, (1.35, 0, .72), .15, 'hay', s=1.1); [sck(k, p, 1.15) for p in ((-.35, 0, .6), (-.1, 0, .72), (-1.95, 0, .55))]; [amphore(k, (.35 + i * .19, 0, .55), 1.) for i in range(3)]; gal(k, (-.75, 0, .85), .5); flagge(k, (-2.0, 0, .1), 1.6, .44, .42, .01); k.mark('spots', (.1, 0, 1.12), PI)
def n34_wood_0(k):                                                       # Holzplatz: offener Schuppen, Eichenstämme, Spalter
    bod(k, 4.4, 2.9, WIESE); offen(k, (-1.0, 0, -.55), 1.8, 1.1, .75, .75, band=KARO); brt(k, (-1.0, 0, -.55), 6, .6, 1.3, 0); stp(k, (1.05, 0, -.7), 3, 4, 1.4, .13, 0, BARK, EICH3); lg(k, (.35, .2, .45), 1.0, .12, .15, EICH3); [bx(k, EICH2, (.35 + x, 0, .45), (.1, .2, .3)) for x in (-.33, .33)]; lat(k, [(.16, 0), (.15, .22)], BARK, 8, (1.3, 0, .55), cap=CUT); axe(k, (1.3, .2, .55), 0, .4, .5); eiche(k, (.1, 0, -1.15), .6, 2); eiche(k, (2.0, 0, -1.15), .55, 1); gal(k, (-.4, 0, .55), 1.2); flagge(k, (2.0, 0, .3), 1.6, .44, .42, PI); k.mark('spots', (.2, 0, 1.05), PI)
def n34_stone_0(k):                                                      # Goldgrube: Stollen im Fels mit Balkenrahmen, Waschrinne, Dreibein
    bod(k, 4.4, 2.9, mix(WIESE, HOF, .6)); [k.rock(mix(BRU, BRU2, k.R()), (x, .05, z), d, 13) for x, z, d in ((-1.5, -.85, (.65, 1.0, .5)), (-.65, -1.05, (.75, 1.15, .42)), (.25, -1.05, (.55, .7, .36)), (-1.9, -.1, (.3, .45, .4)))]; qd(k, EICHD, (-.75, .02, -.53), (.5, .66)); [bx(k, EICH3, (-.75 + e * .3, 0, -.56), (.11, .72, .16)) for e in (1, -1)]; bx(k, EICH3, (-.75, .7, -.56), (.85, .12, .2)); spirale(k, (-.75, .76, -.455), .05, 0, T); radz(k, (-.75, .97, -.5), .14)
    [k.rock(0xe8b93a, p, .07, 6) for p in ((-1.2, .5, -.42), (-.25, .4, -.68), (-1.65, .75, -.4), (.15, .5, -.72))]; k.beam(EICH3, (.55, .42, -.35), (1.6, .16, .2), .24, .05, 0); k.beam(0x5fb0c4, (.55, .475, -.35), (1.6, .215, .2), .15, .05, 0); [k.rod(EICH2, (x, 0, z), (x, y, z), .03, 4) for x, y, z in ((.7, .38, -.27), (1.45, .2, .12))]; [k.rod(EICH2, (1.45 + math.sin(a) * .4, 0, -.75 + math.cos(a) * .4), (1.45, 1.25, -.75), .035, 4) for a in (.4, 2.5, 4.6)]; k.rod(ROPE, (1.45, 1.2, -.75), (1.45, .6, -.75), .013, 3); lat(k, [(.1, 0), (.14, .18)], BRZ, 8, (1.45, .42, -.75), cap=0xe8b93a); karre(k, (-.2, 0, .3), .4, (BRU2, 0xe8b93a)); gal(k, (.75, 0, .35), -.8); flagge(k, (2.0, 0, .1), 1.6, .44, .42, PI); k.mark('spots', (.4, 0, 1.0), PI)
def kahn34(k, p, ry=0, s=1., segel=True):
    """Kleines Eichenboot mit Ledersegel"""
    with k.at(p, ry, s):
        U = [(-.74, .1, .34), (-.45, .22, .16), (0, .25, .12), (.42, .2, .18), (.78, .05, .42)]; V = []
        for z, w, y in U: V += [(-w, y, z), (w, y, z), (-w * .7, -.12 + max(0, abs(z) - .4) * .75, z * .92), (w * .7, -.12 + max(0, abs(z) - .4) * .75, z * .92)]
        k.add(V, [f for i in range(4) for a in (i * 4,) for f in ((a, a + 2, a + 6, a + 4), (a + 1, a + 5, a + 7, a + 3), (a, a + 4, a + 5, a + 1))] + [(0, 1, 3, 2), (16, 18, 19, 17)], EICH3, jit=.05); [k.tube(T, [(e * w, y + .01, z) for z, w, y in U], .024, 4, m='t') for e in (1, -1)]; bx(k, 0xd2b98a, (0, .12, -.3), (.18, .13, .2))
        if segel: k.rod(EICH2, (0, .1, .08), (0, 1.05, .08), .022, 5); k.rod(EICH2, (-.32, .98, .1), (.32, .98, .1), .015, 4); k.add([(-.3, .97, .11), (.3, .97, .11), (.28, .42, .17), (-.28, .42, .17)], [(3, 2, 1, 0), (0, 1, 2, 3)], T, 't', jit=0); radz(k, (0, .7, .165), .12, 0, 0xf2ead6, 4, .012, 8)
def n34_harbor_0(k):                                                     # Hafen der Küstenstämme: Lagerhalle, Bootsschuppen, Balkenkai, zwei Stege
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, mix(WIESE, HOF, .5))
    see(k); murus(k, (0, -.45, -.25), 4.35, .6, 1.05, 0, 'v', dicht=1.); pfl(k, (0, 0, -.25), 4.2, .95, BRU3, BRU, .4, .215); [steg(k, x, .7, .25, 2.7, (EICH3, 0xb08a5c), EICH2) for x in (-1.45, .45)]
    halle(k, (-1.05, 0, -1.75), 1.55, 1.5, .78, 1.3, 0, .28, .28, 5, KARO, tw=.44, th=.56, zier='triskel')
    with k.at((1.1, 0, -1.7)): offen(k, (0, 0, 0), 1.45, 1.2, .8, .75, PI / 2, BAHN); [k.tube(EICH3, [(e * .05, .3, -.62), (e * .24, .28, -.3), (e * .28, .27, .1), (e * .16, .32, .5), (0, .45, .72)], .03, 4) for e in (1, -1)]; [k.tube(EICH2, [(-.25 + .02 * i, .3, z), (0, .1, z), (.25 - .02 * i, .3, z)], .022, 4) for i, z in enumerate((-.35, -.05, .25))]; bx(k, EICH2, (0, .06, .05), (.07, .07, 1.2))
    k.beam(EICH, (1.75, .2, -.3), (1.75, 1.35, -.3), .12, .12, 0); k.beam(EICH3, (1.75, 1.3, -.45), (1.75, 1.6, .75), .08, .08, 0); k.rod(ROPE, (1.75, 1.57, .7), (1.75, .8, .7), .014, 3); amphore(k, (1.75, .42, .7), .8); kahn34(k, (-.5, -.3, 1.45), .05, 1.15); kahn34(k, (1.5, -.3, 1.95), -.06, .95); net(k, (-1.8, .2, -.45), .6, .5, .2, 0xc9b07a, T); [amphore(k, (x, .2, z), 1.) for x, z in ((-.75, -.5), (-.55, -.4), (-.35, -.52))]; ballen(k, (.95, .2, -.4), .9); gal(k, (.3, .2, -.1), 0); [flagge(k, (x, .2, .1), 1.6, .46, .42, r) for x, r in ((-2.02, .01), (2.02, PI))]; k.mark('spots', (-.4, .2, .1), PI)
# ====================================================================== Mauern und Tor
def n34_walls_c(k):                                                      # Pfosten: Balkenmauer mit Strohhaube und Rad
    k.ao = .6; k.aos = .5; murus(k, (0, 0, 0), .7, 1.0, .7, krone=False, dicht=1.2); bx(k, EICH3, (0, 1.0, 0), (.78, .07, .78)); kegel(k, (0, 1.12, 0), .5, .55, 8, 3, BAHN, None, PI / 8); k.rod(EICH2, (0, 1.6, 0), (0, 1.76, 0), .02, 4); radz(k, (0, 1.84, 0), .1, 0, BRZ, 4, .03, 8)
def n34_walls_a(k):                                                      # Mauerstück: Bruchstein im Balkenrost, Flechtbrüstung vorn und hinten
    k.ao = .6; k.aos = .35; bx(k, BRU, (.375, 0, 0), (.75, .74, .44))
    for e in (1, -1):
        with k.at((.375, 0, 0), 0 if e > 0 else PI): [(pl(k, EICH2, (x, y, .2), (.1, .1, .055)), qd(k, EICH3, (x, y + .015, .257), (.07, .07))) for x, y in ((-.18, .12), (.18, .12), (0, .46))]; [pl(k, c, (x, y, .22), (.16, .1, .018)) for x, y, c in ((0, .14, BRU3), (-.27, .32, BRU2), (.22, .33, BRU3), (.26, .55, BRU2), (-.24, .56, BRU3))]
    bx(k, EICH3, (.375, .74, 0), (.75, .06, .5)); [[bx(k, T if (i == 1 and e > 0) or (i == 2 and e < 0) else mix(EICH3, EICH, k.R()), (.094 + i * .1875, .8, e * .2), (.165, .2 + .04 * (i % 2), .04)) for i in range(4)] for e in (1, -1)]
def n34_gates(k):                                                        # Zangentor: zwei Balkenmauertürme, Torhalle mit Strohdach und Bronzeeber
    bod(k, 4.4, 1.5, HOF, 18); k.ao = .9; k.aos = .5
    for e in (1, -1):
        murus(k, (e * 1.72, 0, 0), 1.06, .74, .46); murus(k, (e * 1.05, 0, 0), .56, 1.35, .86); [pfosten(k, (e * 1.05 + a * .2, 1.41, b * .34), .55, .035) for a in (1, -1) for b in (1, -1)]; bx(k, LEHM, (e * 1.05, 1.41, 0), (.44, .3, .62)); [bx(k, T, (e * 1.05, 1.5, 0), (.455, .12, .635))]; kegel(k, (e * 1.05, 1.98, 0), .58, .85, 10, 4, KARO, 'rad'); [karo(k, (e * 1.05, 1.28, z), .32, .75, r) for z, r in ((.495, 0), (-.495, PI))]; schildg(k, (e * 1.75, .42, .3), 0, .95, 0)
    bx(k, EICH2, (0, 1.3, 0), (1.56, .12, .62), ohne=()); wand(k, (0, 1.42, 0), 1.5, .3, .5, 0, LEHM, 5, .04, False); [band_(k, (0, 1.5, z), 1.4, .13, r) for z, r in ((.268, 0), (-.268, PI))]; gab(k, (0, 1.72, 0), 1.5, .5, .5, LEHM); reet(k, (0, 1.72, 0), .5, 1.35, .55, .16, .06, PI / 2, 3, 6, BAHN, horn=False); eberz(k, (0, 2.32, 0), .5, 0, BRZ, .09); [flagge(k, (e * 2.05, 0, .42), 1.7, .4, .38, .01 if e < 0 else PI) for e in (1, -1)]
    with k.part('door', (0, 0, 0)):
        for i in range(8): bx(k, mix(EICH, EICH3, k.R()), (-.66 + 1.32 * (i + .5) / 8, 0, 0), (1.32 / 8 * .94, 1.18, .08))
        for z in (.052, -.052): [bx(k, BRZ, (0, y, z), (1.3, .07, .025)) for y in (.22, .85)]; [radz(k, (q * .34, .57, z * 1.3), .15, 0, BRZ, 6, .03, 10) for q in (1, -1)]
_G = dict(globals())
ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_34|fhome_34_\d(_[bc])?|uniq_34|n34_\w+)$', n)}
