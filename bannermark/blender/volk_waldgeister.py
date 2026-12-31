# Trachten für Volk 46 Waldgeister: keine verkleideten Menschen, sondern Wesen aus Rinde, Moos und Laub. Gelenke, Maße und Haltung wie tracht.py, Körper, Kopf, Beine und Waffen sind eigene Formen:
# Der Rumpf ist ein Stamm ohne Hals und Taille mit gefurchter Rinde (Birke, Grau, Moosgrün, Rotbuche, Eiche) und Wurzelfüßen, der Kopf ist selbst Holz, Frucht oder Pilz: Astknorren, Eichel, Pilz, Zapfen, Stumpf,
# Moosballen, Kastanienschale, Walnuss, Bovist, Knospe, Glockenblume. Nie ein Gesicht, nur Leuchtaugen in Astlöchern. Spielerfarbe in Laubmänteln, Farnschultern, Blüten und Bändern. Reittiere: Hirsch, Elch und Reh.
# Eigene Einheit: Baumhirte, gehend (u_f46) und verwurzelt (u_f46_1).
from volk_imm import *
from schlank import rohr, stange, schlauch, kiste, perle
from neuvolk import sparsam
from eigen import Neu, NIX
RI, RI2, RI3, KERN, BIR, BIR2 = 0x6e4a26, 0x4b3018, 0x9c7038, 0xe0b05c, 0xe6dfcc, 0x4a4038            # Rinde, dunkle Rinde, helle Rinde, Kernholz, Birke
MO, MO2, LB, LB2, LB3, FARN = 0x6d9636, 0x93b84a, 0x3f8a48, 0x68b04c, 0xb9d85e, 0x2f7a52             # Moos, Laub, Farn
HERBST, PILZ, PILZW, DORN, HARZ, KAST = 0xe0862e, 0xc8442e, 0xf6efdc, 0xe9e2c8, 0xf2a428, 0x7e3a1c     # Herbstlaub, Pilzhut, Tupfen, Dorn, Harz, Kastanie
GLIM, GRUEN, MUND = 0xffe08a, 0xc4ff9a, 0x241710
GRAU, MOOSR, BUCHE, EICHE = 0x989b90, 0x829a4a, 0x9a5240, 0x94744a                                       # Rindentöne der Truppen
DUNKEL = {BIR: BIR2, GRAU: 0x62665e, MOOSR: 0x54682e, BUCHE: 0x55302c, EICHE: 0x5e462c, RI: RI2, RI2: 0x36220f, RI3: RI}
NAH = lambda: __import__('kit').Kit.rod.__module__ == 'fein'      # baut fein.py gerade ein Nahmodell? Dann auch Innenseiten der Blattröcke
# ====================================================================== Bausteine
def blatt(k, c, p, d, l=.12, w=.04, n=(0, 1, 0), kn=.25, m=None):
    """Blatt ab p in Richtung d, an der Mittelrippe geknickt; n zeigt zur Oberseite"""
    p, d = V3(p), V3(d).normalized(); s = d.cross(V3(n)); s = s.normalized() if s.length > .01 else V3((1, 0, 0)); u = s.cross(d); q = p + d * l * .42 - u * w * kn; two(k, [tuple(p), tuple(q + s * w), tuple(p + d * l), tuple(q - s * w)], [(0, 1, 2), (0, 2, 3)], c, m or mt(c))
def zacken(k, c, r0, y0, r1, y1, tief=.05, n=7, sq=.84, ph=0., c2=None, innen=False):
    """Blattkranz als Rock oder Mantel: n Blätter nebeneinander, unten gezackt"""
    P = lambda a, r, y: (math.sin(a) * r, y, math.cos(a) * r * sq); w = TAU / n; innen = innen or NAH()
    for q in ((0, 1) if c2 else (0,)):
        V, F, e = [], [], c2 if q else c
        for i in range(n):
            if c2 and i % 2 != q: continue
            a = ph + i * w; j = len(V); V += [P(a - w * .5, r0, y0), P(a + w * .5, r0, y0), P(a + w * .52, r1 * .97, y1 + tief), P(a, r1 * 1.05, y1), P(a - w * .52, r1 * .97, y1 + tief)]; F += [(j + 4, j + 3, j + 2), (j + 4, j + 2, j + 1, j)]
        k.add(V, F + ([f[::-1] for f in F] if innen else []), e, mt(e), jit=.05)
def bluete(k, p, r=.05, c=T, mitte=GLIM, n=5, auf=.4, ax=(0, 1, 0)):
    """Offene Blüte, ax = Blickrichtung"""
    q = V3((0, 1, 0)).rotation_difference(V3(ax).normalized()); f = lambda a, R, y: tuple(V3(p) + q @ V3((math.sin(a) * R, y, math.cos(a) * R))); w = TAU / n
    two(k, [v for i in range(n) for v in (f(0, 0, 0), f(i * w - w * .42, r * .7, r * auf * .8), f(i * w, r, r * auf), f(i * w + w * .42, r * .7, r * auf * .8))], [(i * 4, i * 4 + 1, i * 4 + 2, i * 4 + 3) for i in range(n)], c, mt(c)); mitte and perle(k, mitte, f(0, 0, r * .22), r * .24, 'g' if mitte in (GLIM, GRUEN) else 'v')
def ast(k, P, R, c=RI, n=4): schlauch(k, c, P, R, n)
def zweig(k, a, b, r=.012, c=RI, n=4): stange(k, c, a, b, r, n, .05)
def geweih(k, y=.6, z=-.01, x=.04, s=1., c=RI3, laub=LB2, enden=3, blueten=None):
    """Astgeweih mit Blättern an den Enden"""
    for q in (1, -1):
        f = lambda a, b, d: (q * (x + a * s), y + b * s, z + d * s); ast(k, [f(0, -.02, 0), f(.075, .085, -.03), f(.115, .19, -.02), f(.1, .3, .02)], [.02 * s ** .5, .016 * s ** .5, .012 * s ** .5, 0], c)
        T_ = [((.03, .035, -.01), (.05, .11, .07)), ((.08, .1, -.03), (.17, .14, -.01)), ((.11, .18, -.02), (.19, .26, -.05))][:enden]; [zweig(k, f(*a), f(*b), .013 * s ** .5, c) for a, b in T_]
        if laub: [blatt(k, laub, f(*b), (q * .6, .7, .3), .07 * s, .026 * s) for a, b in T_[1:]]
        if blueten: bluete(k, f(.1, .3, .02), .04 * s, blueten, None, 4, .5)
# ---------- Kopf ----------
def stamm(k, c, S, n=8, moos=MO, tief=.055, zack=0., innen=None, marken=5):
    """Gefurchter Stamm: S = [(y, Halbmesser, dx, dz), …], jede zweite Kante springt vor, einzelne Felder sind bemoost. zack = Höhe der Bruchkante oben, innen = Farbe der Bruchfläche; Birke bekommt Querstriche statt Furchen"""
    f = 2 if NAH() else 1; m = n * f; bi = c == BIR; du = DUNKEL.get(c, tint(c, .65)); tief = tief * (.4 if bi else 1.); L = len(S) - 1
    P = lambda i, j: (lambda y, r, dx=0., dz=0.: (lambda a, q: (dx + math.sin(a) * q, y + (zack * (.9, .15, .55, 0., 1., .3, .7, .1)[(i // f) % 8] if j == L else 0), dz + math.cos(a) * q))((i + .5 * f) / m * TAU, r * (1 + tief * (1 if (i + (j // 2) * f) % 2 else -1))))(*S[j])
    R = [[P(i, j) for i in range(m)] for j in range(L + 1)]; fl = ((1, 0), (5, 1), (3, 2), (0, 2), (5, 2)) if S[0][0] > .4 else ((0, 0), (6, 1), (4, 0), (3, 1), (2, 2))      # Moosfelder
    for j in range(L):
        for i in range(m): g = (i + 1) % m; e = tint(c, (.97, 1.06)[(i + j) % 2]) if bi else mix(c, du, (.0, .7)[(i + j) % 2]); e = mix(e, moos, .85) if moos and (i // f, j) in fl and (f == 1 or (i + j) % 3) else e; k.add([R[j][i], R[j][g], R[j + 1][g], R[j + 1][i]], [(0, 1, 2, 3)], e, jit=.07)
    for q in range(marken * f):                                          # Striche in der Rinde: Birke und Buche quer, sonst längs; das vorderste Feld bleibt bei Köpfen (y > .4) frei
        kopf = S[0][0] > .4; i = ((0, -2, 1, -3, 3, 2, 4, -1) if kopf else (-1, 0, -2, -1, 1, -3, 3, 4))[q % 8] * f % m; j = (q // 2 + q) % L; A, B, C, D = [V3(x) for x in (R[j][i], R[j][(i + 1) % m], R[j + 1][(i + 1) % m], R[j + 1][i])]; o = (B - A).cross(D - A).normalized() * .003; h = (q * .37) % .4; quer = bi or c == BUCHE; u0, u1, v0, v1 = (.05, .7, .25 + h, .42 + h) if quer else (.15 + h, .33 + h, .04, .92)
        X = lambda u, v: tuple((A * (1 - u) + B * u) * (1 - v) + (D * (1 - u) + C * u) * v + o); k.add([X(u0, v0), X(u1, v0 + .05), X(u1, v1), X(u0, v1 - .04)], [(0, 1, 2, 3)], 0xd2a488 if c == BUCHE else du, jit=0)
    if innen: y, r, dx, dz = (tuple(S[-1]) + (0., 0.))[:4]; k.add(R[-1] + [(dx, y - .012, dz)], [(i, (i + 1) % m, m) for i in range(m)], innen, jit=.06)
def augen(k, y, R, a=.42, r=.027, c=GLIM, g=(1., 1.), p=(0, 0), hohl=MUND):
    """Zwei Leuchtaugen in dunklen Astlöchern auf einem Kopf vom Halbmesser R; g = Größe rechts und links"""
    n = 12 if NAH() else 6
    for s, q in zip((1, -1), g):
        d, t_ = V3((s * math.sin(a), 0, math.cos(a))), V3((math.cos(a), 0, -s * math.sin(a))); ring = lambda e, h: [tuple(V3((p[0], y, p[1])) + d * (R + h) + (t_ * math.cos(i / n * TAU) + V3((0, 1.1, 0)) * math.sin(i / n * TAU)) * r * q * e) for i in range(n)]
        k.add(ring(1.2, -.022) + ring(1., .006), [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(range(n, 2 * n))], hohl, jit=0); k.add(ring(.64, .0085), [tuple(range(n))], c, 'g', jit=0)
def knorren(k, c=GRAU, auge=GLIM, w=1., h=.6, dx=.0, zack=.04, moos=MO, g=(1.15, .85), innen=MO2, r=.027, marken=3):
    """Kopf als Astknorren: der Stamm läuft ohne Hals weiter, wird dicker und ist oben abgebrochen"""
    stamm(k, c, [(.415, .096 * w), (.475, .116 * w, dx * .3), (.55, .113 * w, dx), (h, .098 * w, dx * 1.4)], 8, moos, .06, zack, innen, marken); augen(k, .512, .112 * w, .42, r, auge, g, (dx * .6, 0)); stange(k, DUNKEL.get(c, RI2), (-.09 * w, .5, .01), (-.15 * w, .545, .02), .026, 5, .7, ende=True)
def blattschopf(k, C=(LB, LB2), n=7, l=.13, y=.585, auf=.8, r=.03, w=.036):
    """Schopf aus Blättern, nach allen Seiten"""
    for i in range(n): a = i / n * TAU + .3; blatt(k, C[i % len(C)], (math.sin(a) * r, y, math.cos(a) * r - .01), (math.sin(a), auf * (1.3 - .5 * math.cos(a)), math.cos(a) - .15), l * (1 + .2 * (i % 2)), w)
    blatt(k, C[0], (0, y, 0), (.1, 1, -.2), l * 1.1, w, (0, 0, 1))
def eichel(k, c=0x8a6028, stiel=RI2, r=.138, band=T):
    """Kopf als Eichel: grüne Frucht, geschuppter Becher als Kappe, breiter Rand in Spielerfarbe"""
    lat(k, [(.05, .405), (.1, .43), (.124, .485), (.126, .56)], [0x8f9c3a, 0xb4bc4c, 0xc2c458], 8, ph=PI / 8, jit=.04, cap=NAH()); augen(k, .497, .121, .4, .028); y = .55
    lat(k, [(r * .9, y - .014), (r * 1.03, y + .006), (r, y + .036), (r * .86, y + .075), (r * .5, y + .108), (0, y + .12)], [band, band, c, tint(c, 1.2), c], 8, ph=PI / 8, jit=.1); stange(k, stiel, (0, y + .105, 0), (.035, y + .19, -.02), .017, 4, .8, ende=True); blatt(k, LB2, (.014, y + .14, -.01), (.7, .6, .2), .12, .038)
STEIN, OCKER, ROST = 0x9a6a3c, 0xc99a3c, 0xa8502c
def pilzhut(k, c=STEIN, r=.18, y=.56, h=.1, band=T, n=10, unten=0xefe2c4, kranz=3):
    """Pilzhut in Naturfarbe mit breitem Rand in Spielerfarbe, Lamellen darunter, Blüten auf dem Rand"""
    P = lambda i, q, Y: (math.sin(i / n * TAU) * q, Y, math.cos(i / n * TAU) * q); lat(k, [(r * .94, y - .016), (r, y + .008), (r * .87, y + h * .5)], band, n, m=mt(band)); lat(k, [(r * .87, y + h * .5), (r * .62, y + h * .85), (r * .3, y + h * 1.04), (0, y + h * 1.08)], [c, tint(c, 1.12), tint(c, 1.2)], n, jit=.05)
    m = n * 2; Q = lambda i, q, Y: (math.sin(i / m * TAU) * q, Y, math.cos(i / m * TAU) * q); [k.add([Q(i, r * .93, y - .015), Q(i + 1, r * .93, y - .015), Q(i + .5, .05, y + .012)], [(1, 0, 2)], (unten, tint(unten, .68))[i % 2], jit=0) for i in range(m)]
    [bluete(k, (math.sin(a) * r * .74, y + h * .64, math.cos(a) * r * .74), .042, PILZW, GLIM, 5, .3, (math.sin(a) * .6, 1, math.cos(a) * .6)) for a in (.5, 2.6, 4.4)[:kranz]]
def pilzkopf(k, c=STEIN, auge=GLIM, **kw):
    """Kopf als Pilz: heller Stiel mit Leuchtaugen, darüber der Hut"""
    lat(k, [(.1, .412), (.092, .47), (.08, .575)], [0xe6d8b8, 0xf2e8d0], 8, ph=PI / 8, jit=.05); augen(k, .488, .089, .5, .027, auge); pilzhut(k, c, **kw)
def zapfen(k, C=(0x9a6a3a, 0x74482a), spitze=T, n=7, auge=HARZ, w=1.):
    """Kopf als Zapfen: vier Schuppenreihen, zwischen denen zwei Augen glimmen"""
    lat(k, [(.08, .41), (.1 * w, .47), (.09 * w, .6), (.03, .72)], DUNKEL[EICHE], 6, cap=False)
    for j, (r0, y0, r1, y1) in enumerate(((.095, .5, .135, .425), (.1, .575, .142, .505), (.075, .645, .122, .58), (.035, .71, .09, .65))): zacken(k, C[j % 2], r0 * w, y0, r1 * w, y1, .032, n, 1., j * PI / n + PI / n)
    augen(k, .51, .13 * w, .42, .027, auge); k.cone(spitze, (0, .69, 0), .045, .12, 5, m=mt(spitze))
def farnkamm(k, C=(FARN, LB2), y=.6, n=5, l=.16, tw=T):
    """Farnwedel längs über den Kopf, davor eine Blüte"""
    for i in range(n): t = i / (n - 1); a = 1.0 - 2.1 * t; p = (0, y - .035 + .035 * math.sin(PI * t), .06 - .13 * t); [blatt(k, C[(i + (s > 0)) % 2], p, (s * .42, math.cos(a) + .25, math.sin(a) * .9), l * (.8 + .4 * math.sin(PI * t)), .03, (s, .3, 0)) for s in (1, -1)]
    tw and bluete(k, (0, y - .045, .118), .055, tw, GLIM, 5, .35, (0, .3, 1))
def husk(k, c=0x9cba48, n=7, kern=KAST):
    """Kopf als Kastanienschale: grüne Stachelkugel, oben aufgeplatzt, darin die blanke Kastanie; Blattkragen in Spielerfarbe"""
    lat(k, [(.06, .4), (.118, .445), (.138, .52), (.118, .6), (.075, .64)], [c, tint(c, 1.1), c, tint(c, 1.15)], 8, ph=PI / 8, jit=.05); k.ball(kern, (0, .625, 0), (.08, .055, .08), 0, 0, (0, 0, 0))
    for i in range(n):
        a = 1.0 + (TAU - 2.0) * ((i * .382) % 1.); b = (-.35, .1, .55)[i % 3]; q = V3((math.sin(a) * math.cos(b), math.sin(b) * .9, math.cos(a) * math.cos(b))); stange(k, LB3, tuple(V3((0, .52, 0)) + q * .12), tuple(V3((0, .52, 0)) + q * .19), .017, 3, .05)
    augen(k, .515, .131, .42, .028)
def hohlstamm(k, y=.555, r=.098, h=.16, c=RI, band=T, moos=MO2):
    """Hut aus hohlem Stammstück: gezackter Rand, dunkles Loch, Moosflecken"""
    n = 8; P = lambda i, R, Y: (math.sin(i / n * TAU) * R, Y, math.cos(i / n * TAU) * R - .004); Z = [h * (1 if i % 2 else .78) for i in range(n)]; V = [P(i, r * 1.12, y - .01) for i in range(n)] + [P(i, r * .97, y + .035) for i in range(n)] + [P(i, r, y + Z[i]) for i in range(n)] + [P(i, r * .74, y + Z[i] - .004) for i in range(n)] + [(0, y + h * .45, 0)]
    g = lambda i: (i + 1) % n; k.add(V, [(i, g(i), n + g(i), n + i) for i in range(n)] + [(n + i, n + g(i), 2 * n + g(i), 2 * n + i) for i in range(n)], c, jit=.12); k.add(V, [(2 * n + i, 2 * n + g(i), 3 * n + g(i), 3 * n + i) for i in range(n)], KERN); k.add(V, [(3 * n + i, 3 * n + g(i), 4 * n) for i in range(n)], MUND, jit=0)
    band and rohr(k, band, (0, y + .035, -.004), r * 1.06, .04, 8, .99, m=mt(band)); moos and k.ball(moos, (.07, y + h * .72, .05), (.045, .03, .045), 0, .1)
def weide(k, C=(LB2, LB3), y=.6, n=9, l=.2, band=T):
    """Hängende Weidenruten als Haar, vorn geteilt"""
    k.ball(C[0], (0, y - .02, -.014), (.09, .05, .086), 0, 0, (0, 0, 0))
    for i in range(n): a = .75 + (TAU - 1.5) * i / (n - 1); s, c = math.sin(a), math.cos(a); q = l * (.8 + .3 * (1 - c) / 2); two(k, [(s * .06 - c * .018, y, c * .06 + s * .018 - .01), (s * .06 + c * .018, y, c * .06 - s * .018 - .01), (s * .108 + c * .024, y - q * .4, c * .104 - s * .024 - .01), (s * .125, y - q, c * .122 - .012), (s * .108 - c * .024, y - q * .4, c * .104 + s * .024 - .01)], [(0, 1, 2, 3, 4)], C[i % len(C)])
    band and rohr(k, band, (0, y - .055, -.006), .103, .03, 8, .97, m=mt(band))
def kelch(k, c=T, y=.56, r=.1, h=.17, n=6, auf=1.5, c2=None, stiel=LB2, glut=None):
    """Blütenkelch als Kopfschmuck: aufrechte Blütenblätter"""
    w = TAU / n
    for j in ((0, 1) if c2 else (0,)):
        R, H, e = (r * (1 - .28 * j), h * (1 + .22 * j), c2 if j else c); f = lambda a, q, Y: (math.sin(a) * q, y + Y, math.cos(a) * q - .006)
        two(k, [v for i in range(n) for a in [(i + .5 * j) * w] for v in (f(a - w * .5, R, 0), f(a + w * .5, R, 0), f(a + w * .42, R * 1.22, H * .5), f(a, R * auf, H), f(a - w * .42, R * 1.22, H * .5))], [tuple(range(i * 5, i * 5 + 5)) for i in range(n)], e, mt(e))
    k.ball(stiel, (0, y + .012, -.006), (r * .98, .05, r * .98), 0, 0, (0, 0, 0)); glut and perle(k, glut, (0, y + h * .5, -.006), .034, 'g')
def glockenhut(k, c=T, y=.555, r=.15, h=.2):
    """Umgedrehte Glockenblume als Hut, Stiel nickt nach hinten"""
    zacken(k, c, .088, y + h * .42, r, y - .03, .04, 7, 1.); lat(k, [(.09, y + h * .4), (.062, y + h * .78), (0, y + h)], c, 7, m=mt(c)); ast(k, [(0, y + h * .95, 0), (.0, y + h * 1.3, -.05), (0, y + h * 1.12, -.12)], [.013, .011, .008], LB); blatt(k, LB2, (0, y + h * 1.2, -.06), (.8, .2, -.3), .1, .03)
def dornkrone(k, y=.575, r=.092, n=8, c=RI2, l=.1, blueten=T):
    """Reif aus Ranken mit Dornen, vorn Blüten"""
    lat(k, [(r, y - .012), (r * 1.08, y + .008), (r * .98, y + .026)], [c, tint(c, 1.3)], 8, (0, 0, -.006), cap=RI); [k.cone(DORN, (math.sin(a) * r, y + .012, math.cos(a) * r - .006), .014, l * (1.2 if i % 2 else .8), 3, (math.cos(a) * .45, 0, -math.sin(a) * .45)) for i, a in enumerate([(i + .5) / n * TAU for i in range(n)])]
    blueten and [bluete(k, (x, y + .012, z), .048, blueten, GLIM, 5, .3, (x * 4, .4, 1)) for x, z in ((-r * .55, r * .92), (r * .55, r * .92))]
# ---------- Rumpf ----------
def leib(k, c=GRAU, w=1., moos=MO, ritt=False, marken=5):
    """Rumpf als Stamm ohne Taille; zu Fuß läuft er unten in einen breiten Wurzelanlauf aus"""
    stamm(k, c, ([(.17, .1 * w)] if ritt else [(.085, .134 * w), (.165, .108 * w)]) + [(.31, .1 * w), (.44, .094 * w)], 8, moos, marken=marken)
def liane(k, c=LB, y=.225, w=1.): rohr(k, c, (0, y, 0), .104 * w, .026, 7, .98, m=mt(c), sq=.84)
def wesen(k, c=GRAU, w=1., mantel=T, schoss=None, farn=None, gurt=None, moos=MO, ritt=False, rueck=True, blume=None, marken=5):
    """Grundkörper: Stamm, Laubmantel mit offenen Schößen, Farnschultern, wahlweise Ranke und Blüte"""
    leib(k, c, w, moos, ritt, marken); mantel and laubmantel(k, mantel, schoss, w, ritt, rueck); farn and farnschulter(k, farn, w); gurt and liane(k, gurt, .235, 1.06 * w); blume and bluete(k, (0, .4, .108 * w), .05, blume, GLIM, 5, .25, (0, .3, 1))
def laubmantel(k, c=T, c2=None, w=1., ritt=False, rueck=True):
    """Kragen aus Blättern über die Schultern, darunter lange Blätter an Seiten und Rücken; vorn bleibt die Rinde frei"""
    mantel_(k, c, w); y1 = .16 if ritt else .075
    for i in range(6):
        if not rueck and i in (2, 3): continue
        a = .85 + (TAU - 1.7) * i / 5; e = c2 if c2 and i % 2 else c; f = lambda b, r, y: (math.sin(a + b) * r * w, y, math.cos(a + b) * r * w * .9)
        two(k, [f(-.2, .1, .34), f(.2, .1, .34), f(.36, .146, .2), f(0, .172, y1 + (i % 2) * .03), f(-.36, .146, .2)], [(0, 4, 3), (0, 3, 2, 1)][::1], e, mt(e))
def farnschulter(k, c=FARN, w=1.):
    """Drei Farnwedel je Schulter, bogig nach außen"""
    for s in (1, -1): [blatt(k, (c, LB2)[i == 1 and c != T], (s * .075 * w, .43 + .01 * i, z), (s, .32, z * 9), .17, .045, (-s * .3, 1, 0)) for i, z in enumerate((-.04, .0, .04))]
def mantel_(k, c=T, w=1., c2=None, tief=.06, y1=.3): zacken(k, c, .08, .45, .162 * w, y1, tief, 8, .88, c2=c2)
def schuppen(k, C=(0x8a5626, 0x6e411c), w=1.06, n=7, reihen=3):
    """Panzer aus Zapfenschuppen"""
    for j in range(reihen): zacken(k, C[j % 2], (.1 - .004 * j) * w, .3 + .052 * j, (.12 - .002 * j) * w, .235 + .052 * j, .03, n, .82, j * PI / n)
def borke(k, c=RI3, w=1.06, zier=HARZ):
    """Brustpanzer aus dicken Rindenplatten, Harztropfen in der Mitte"""
    lat(k, [(.112 * w, .245), (.122 * w, .315), (.114 * w, .385), (.07, .425)], [tint(c, .8), c, tint(c, 1.12)], 6, ph=PI / 6, s=(1, 1, .84), cap=False, jit=.12); zier and perle(k, zier, (0, .335, .099 * w), .026, 'g')
def rindenschulter(k, c=RI3, w=1., dorn=DORN, moos=None):
    for s in (1, -1): k.ball(c, (s * .118 * w, .412, 0), (.066, .042, .074), 0, .05, (0, 0, 0)); dorn and [k.cone(dorn, (s * (.13 + a) * w, .43, z), .014, .07, 3, (z * 5, 0, -s * .8)) for a, z in ((.0, .03), (.015, -.03))]; moos and k.ball(moos, (s * .112 * w, .442, -.012), (.045, .02, .05), 0, .1)
def blattumhang(k, c=T, l=.32, w=.12, y=.42, rippe=None):
    """Umhang aus einem großen gelappten Blatt"""
    z = -.055; S = [(0, .75, -.01), (.3, 1.25, .02), (.42, .95, .035), (.7, 1.3, .06), (.8, .95, .07), (1., .0, .1)]; V = []
    for q, f, b in S: V += [(-w * f, y - l * q, z - b), (0, y - l * q, z - b - .03 * (q < 1)), (w * f, y - l * q, z - b)]
    two(k, V, [q for j in range(len(S) - 1) for q in ((j * 3, j * 3 + 3, j * 3 + 4, j * 3 + 1), (j * 3 + 1, j * 3 + 4, j * 3 + 5, j * 3 + 2))], c, mt(c)); rippe and stange(k, rippe, (0, y, z - .02), (0, y - l * .96, z - .125), .01, 3, .4)
def moosbuckel(k, C=(MO, MO2)):
    """Moospolster am Rücken, darauf zwei verschieden große Baumpilze übereinander"""
    k.ball(C[0], (0, .36, -.1), (.1, .08, .05), 0, .08, (0, 0, 0)); [k.cone(PILZW, (x, y - .035, z), .014, .04, 4) or lat(k, [(r, y), (r * .7, y + r * .5), (0, y + r * .7)], [c, tint(c, 1.15)], 6, (x, 0, z)) for x, y, z, r, c in ((-.03, .42, -.13, .045, 0xb57a42), (.045, .37, -.145, .03, 0xc99a3c))]
def pilzkorb(k):
    """Flechtkorb voller Pilze auf dem Rücken"""
    lat(k, [(.06, .17), (.085, .24), (.09, .33)], [0xb88a42, 0xd0a254], 7, (0, 0, -.145), cap=MO); [(k.ball(c, (x, .355, -.145 + z), (.036, .024, .036), 0, 0, (0, 0, 0))) for x, z, c in ((-.035, .02, PILZ), (.035, .01, HERBST), (0, -.03, PILZW))]
def koecher46(k, c=RI, n=3, feder=T):
    """Hohler Ast voll Pfeile, mit Blättern befiedert"""
    a, b = V3((-.02, .17, -.11)), V3((.085, .4, -.115)); stange(k, c, tuple(a), tuple(b), .036, 6, 1.1, ende=True); [blatt(k, feder, tuple(b + V3((x, -.01, z))), (.42, 1, 0), .1, .018, (0, 0, 1)) for x, z in ((-.018, .012), (.012, -.012), (.022, .014))[:n]]
# ---------- Arme und Beine ----------
def astarm(c=None, laub=T, band=None, dorn=None):
    """Schmuck am Astarm: Blatt an der Schulter, Zweigdorn am Ellbogen, Band um den Unterarm"""
    def z(k, s, E, H):
        e, h = V3(E), V3(H); laub and [blatt(k, laub, (s * .012, .03, dz), (s * .9, -.35, dz * 9), .095, .042) for dz in (.018, -.022)]; q = e + (e - h).normalized() * .055 + V3((s * .01, 0, 0)); stange(k, dorn or RI2, tuple(e), tuple(q), .017, 3, .05)
        band and stange(k, band, tuple(e + (h - e) * .35), tuple(e + (h - e) * .62), .037, 5, 1.05, m=mt(band))
    return z
def arm46(c=GRAU, w=.95, **kw): kw.setdefault('dorn', DUNKEL.get(c, RI2)); return a_(c, None, w, astarm(**kw), DUNKEL.get(c, RI2))
def wurzelbein(k, c=RI, moos=MO, w=1.):
    """Knorrige Beine, die in Wurzelzehen auslaufen"""
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * .052, HIP, 0)):
            schlauch(k, [c, tint(c, .85)], [(0, .015, 0), (s * .006, -.075, .014), (0, -.165, 0)], [.043 * w, .034 * w, .036 * w], 5); [stange(k, RI2 if c != BIR else BIR2, (0, -.15, .004), (x * w, -.187, z * w), .029 * w, 4, 0) for x, z in ((s * .012, .085), (s * .055, .035), (-s * .035, .05), (0, -.055))]; moos and rohr(k, moos, (0, -.09, .008), .043 * w, .03, 5, .8, m=mt(moos))
def wurzelfuss(k, c=GRAU, band=None, w=1., knick=True):
    """Kurze Stammbeine, die in kräftige gespreizte Wurzeln auslaufen"""
    d = DUNKEL.get(c, RI2)
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * .055, HIP, 0)):
            schlauch(k, [c, d], [(0, .01, 0), (s * .006, -.08, .012), (s * .004, -.16, 0)], [.046 * w, .042 * w, .046 * w], 5); [schlauch(k, [c, d], [(x * .15, -.12, z * .15), (x * .62, -.15, z * .62), (x, -.183, z)], [.03 * w, .026 * w, .006], 4) if knick else stange(k, d, (x * .1, -.135, z * .1), (x, -.18, z), .032 * w, 4, .12) for x, z in ((s * .02, .125), (s * .095, .05), (-s * .045, .085), (s * .02, -.09))]; band and rohr(k, band, (0, -.1, .008), .053 * w, .034, 5, .9, m=mt(band))
# ---------- Waffen ----------
def dornspitze(k, b, a, l=.2, w=.03, c=DORN): klinge_(k, b, a, [(-.012, -.03), (.012, -.03), (w, .03), (w * .5, l * .55), (0, l), (-w * .5, l * .55), (-w, .03)], c, .014)
def dornlanze(k, H, L=.98, c=RI3, w=.034, bl=T, l=.22):
    """Lanze aus einem Ast: Dorn als Spitze, darunter Blüte und Blätter"""
    b, a = schaft(k, H, L, -.24, c, .0145, .1); dornspitze(k, b, a, l, w); x, y, z = b; [blatt(k, e, (x, y - .05, z - .005), (s * .9, .35, .15), .11, .03) for s, e in ((1, bl), (-1, bl))]; bluete(k, (x, y - .06, z + .012), .042, bl, GLIM, 5, .3, (0, .1, 1)); zweig(k, (x, y - .26, z - .026), (x + .06, y - .2, z - .02), .009, c)
def gabellanze(k, H, L=.95):
    """Ast mit drei Dornen"""
    b, a = schaft(k, H, L, -.24, RI, .016); x, y, z = b; dornspitze(k, b, a, .24, .028); [ast(k, [(x, y - .06, z - .006), (x + s * .055, y + .0, z), (x + s * .05, y + .12, z + .012)], [.013, .015, 0], DORN) for s in (1, -1)]; [blatt(k, T, (x, y - .09, z - .01), (s, -.5, d), .12, .034) for s, d in ((1, .4), (-1, .4), (.1, -1))]
def dornklinge(k, H, L=.4, c=DORN, griff=RI2, harz=None, s=1.):
    """Gebogener Dorn als Klinge, Parierstange aus zwei Blättern"""
    with k.at(H, 0, 1, .55): stange(k, griff, (0, -.09, 0), (0, .05, 0), .017, 5); plate(k, [(-.02 * s, .04), (.024 * s, .04), (.034 * s, L * .45), (.06, L * .82), (.075, L), (.015, L * .8), (-.018 * s, L * .45)], .015, c); [blatt(k, T, (0, .045, 0), (0, .25, e), .1, .03, (1, 0, 0)) for e in (1, -1)]; harz and [perle(k, harz, (0, y * L, .012), .016, 'g') for y in (.3, .55)]
def harzklinge(k, H, L=.5):
    """Breite Klinge aus Hartholz, Schneide aus Bernstein"""
    with k.at(H, 0, 1, .5): stange(k, RI2, (0, -.1, 0), (0, .06, 0), .018, 5); plate(k, [(-.03, .05), (.03, .05), (.045, L * .5), (.03, L * .9), (-.01, L), (-.035, L * .85), (-.022, L * .45)], .02, RI3); [k.add([(e * .008, y0, .03 + d0), (e * .008, y1, .03 + d1), (0, (y0 + y1) / 2, .085)], [(0, 1, 2)[::-e]], HARZ, jit=.03) for y0, y1, d0, d1 in ((.09, L * .36, .0, .01), (L * .36, L * .63, .01, .01), (L * .63, L * .88, .01, .0)) for e in (1, -1)]; rohr(k, T, (0, .03, 0), .03, .04, 6, 1.1, m='t')
def astlanze(k, H, L=1.12):
    """Lange gewundene Lanze mit Fähnchen aus Blättern"""
    b, a = schaft(k, H, L, -.3, RI3, .017); dornspitze(k, b, a, .26, .04); x, y, z = b; stange(k, LB2, (x, y - .1, z - .01), (x, y - .02, z - .002), .026, 5); [blatt(k, T, (x, y - .1 - i * .075, z - .02 - i * .0075), (.12 * (-1) ** i, -.25, -1), .2 - .02 * i, .05, (1, 0, 0)) for i in range(3)]
def blattschild(k, p, ry, w=.13, h=.19, c=T, rand=LB2, rippe=LB3, kern=None):
    """Schild aus einem dicken Blatt mit Adern"""
    O = [(-math.sin(a) * w * (1 - .28 * math.cos(a)) * (1.08 if i % 2 else .94), math.cos(a) * h * (1.12 if i == 0 else 1.)) for i, a in enumerate([i / 10 * TAU for i in range(10)])]; form(k, p, ry, O, c, rand, 1.1, .035, rand)
    with k.at(p, ry): stange(k, rippe, (0, -h * 1.02, .006), (0, h * .98, .012), .009, 3); [stange(k, rippe, (0, y * h, .035), (s * w * .68, (y + .34) * h, .012), .006, 3) for y in (-.45, .0) for s in (1, -1)]; kern and perle(k, kern, (0, 0, .045), .03, 'g')
def scheibenschild(k, p, ry, r=.145, C=(T, KERN, T), n=9):
    """Baumscheibe: Rinde außen, Jahresringe, zwei davon in Spielerfarbe"""
    f = lambda i, q, z: (math.sin(i / n * TAU) * q, math.cos(i / n * TAU) * q, z)
    with k.at(p, ry):
        R = [r * 1.12, r, r * .72, r * .42]; Z = [-.02, .012, .02, .026]
        for j, c in enumerate((RI, C[0], C[1])): k.add([f(i, R[j], Z[j]) for i in range(n)] + [f(i, R[j + 1], Z[j + 1]) for i in range(n)], [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], c, mt(c), jit=.06)
        k.add([f(i, R[3], Z[3]) for i in range(n)], [tuple(range(n))[::-1]], C[2], mt(C[2])); k.add([f(i, R[0], Z[0]) for i in range(n)], [tuple(range(n))], KERN)
def borkenschild(k, p, ry, w=.115, h=.2, c=RI3):
    """Rindenplatte mit Moos und Pilzstufen, Band in Spielerfarbe"""
    form(k, p, ry, [(-w * .7, h), (-w, h * .3), (-w * .9, -h * .7), (-w * .2, -h), (w * .7, -h * .85), (w, -h * .1), (w * .85, h * .75), (w * .2, h * .9)], c, RI2, 1.1, .035, RI2)
    with k.at(p, ry): kiste(k, T, (0, -.035, .018), (w * 1.86, .1, .028), m='t', ohne=(3,)); [k.ball(e, (x, y, .028), (.036, .018, .03), 0, 0, (0, 0, 0)) for x, y, e in ((-.05, .12, PILZW), (.035, .09, HERBST), (.05, -.13, MO2))]
def schleuder46(k, H, last=KAST):
    """Armbrust der Kastanienschützen: gewachsener Schaft, Bogen aus zwei lebenden Zweigen, vorn liegt eine Kastanie in ihrer Schale"""
    with k.at((H[0] - .02, H[1] + .03, H[2])):
        ast(k, [(0, -.03, -.2), (0, .0, -.06), (0, -.004, .1), (0, .012, .25)], [.034, .026, .024, .03], RI); [ast(k, [(0, .012, .21), (s * .12, .03, .235), (s * .22, .03, .16), (s * .27, .04, .08)], [.02, .016, .012, .004], RI3) for s in (1, -1)]; [stange(k, LB3, (s * .262, .04, .09), (0, .034, -.05), .0045, 3) for s in (1, -1)]; [blatt(k, T, (s * .2, .03, .175), (s * .8, .3, .6), .12, .038) for s in (1, -1)]; k.ball(last, (0, .055, .02), .042, 0); [k.cone(LB3, (x * .04, .055 + y * .04, .02 + z * .04), .013, .035, 3, (z * 1.4, 0, -x * 1.4)) for x, y, z in ((.7, .7, 0), (-.7, .7, 0), (0, .7, .7))]; rohr(k, T, (0, -.02, .1), .032, .045, 5, 1, (0, 0, 0), m='t')
def flinte46(k, p, L=.6, r=.024, art='hohl', c=RI, bay=False):
    """Schusswaffen aus dem Wald: hohl = ausgehöhlter Stamm · spore = Bovistbüchse · rohr = Schilfrohr · kelch = Trompetenblume · specht = Bündel aus Rohren mit Samentrommel. Mündung bei p.z + L"""
    with k.at(p):
        y = .028; ast(k, [(0, -.045, -.2), (0, -.012, -.1), (0, y - .004, .02)], [.034, .02, .022], RI2, 5); M = lambda q, e=MUND, m='v', z=L + .002: k.add([(math.sin(i / 6 * TAU) * q, y + math.cos(i / 6 * TAU) * q, z) for i in range(6)], [tuple(range(6))[::-1]], e, m, jit=0)
        if art == 'hohl':
            schlauch(k, [c, tint(c, 1.15), c], [(0, y, -.04), (0, y, L * .4), (0, y, L * .75), (0, y, L)], [r * 1.05, r * .95, r * .9, r * 1.25], 6, anfang=True); M(r * 1.0); k.add([(math.sin(i / 6 * TAU) * q, y + math.cos(i / 6 * TAU) * q, L) for q in (r * 1.25, r * .98) for i in range(6)], [(i, (i + 1) % 6, 6 + (i + 1) % 6, 6 + i)[::-1] for i in range(6)], KERN); stange(k, T, (0, y, L * .5), (0, y, L * .62), r * 1.15, 6, m='t'); zweig(k, (0, y + r * .7, L * .3), (.02, y + .07, L * .36), .009, c); blatt(k, LB2, (.02, y + .065, L * .36), (.4, .8, .3), .06, .022); k.ball(MO2, (0, y + r * .9, L * .16), (.022, .012, .045), 0, .1)
        elif art == 'spore':
            schlauch(k, c, [(0, y, -.02), (0, y, L * .5), (0, y, L * .72)], [r * .8, r, r * 1.3], 6); k.ball(0xe9dcae, (0, y + .01, L * .16), (.05, .05, .07), 0, .04); [perle(k, HARZ, (x, y + .055, L * .16 + z), .011, 'g') for x, z in ((.015, .03), (-.02, 0), (.01, -.035))]; schlauch(k, [T, T], [(0, y, L * .66), (0, y, L * .88), (0, y, L)], [r * 1.3, r * 1.9, r * 2.3], 7, 't'); M(r * 2.05, 0xd8e87a, 'g', L - .012); k.add([(math.sin(i / 7 * TAU) * q, y + math.cos(i / 7 * TAU) * q, L) for q in (r * 2.3, r * 1.5) for i in range(7)], [(i, (i + 1) % 7, 7 + (i + 1) % 7, 7 + i)[::-1] for i in range(7)], PILZW)
        elif art == 'rohr':
            stange(k, 0xb4b85a, (0, y, -.03), (0, y, L), r, 6, .85, anfang=True); M(r * .7); [stange(k, 0x7d8a3a, (0, y, L * t), (0, y, L * t + .016), r * 1.2, 6) for t in (.3, .55, .8)]; blatt(k, T, (0, y, L * .56), (.5, -.3, -.9), .16, .032); blatt(k, T, (0, y, L * .56), (-.5, -.3, -.9), .13, .03); blatt(k, LB2, (0, y + .01, L * .82), (.3, .9, .5), .09, .022)
        elif art == 'kelch':
            schlauch(k, [LB, LB2], [(0, y, -.03), (0, y, L * .4), (0, y, L * .62)], [r, r * .85, r], 6, anfang=True); V = lambda q, z, o=0: [(math.sin((i + o) / 6 * TAU) * q, y + math.cos((i + o) / 6 * TAU) * q, z) for i in range(6)]; two(k, V(r, L * .6) + V(r * 1.9, L * .85) + V(r * 3.1, L, .5), [(i, 6 + i, 6 + (i + 1) % 6, (i + 1) % 6) for i in range(6)] + [(6 + i, 12 + i, 6 + (i + 1) % 6) for i in range(6)] + [(12 + i, 12 + (i + 1) % 6, 6 + (i + 1) % 6) for i in range(6)], T, 't'); M(r * 1.2, GLIM, 'g', L * .8)
        else:
            [stange(k, e, (x, y + dy, .02), (x, y + dy, L), r * .62, 5, .95) for x, dy, e in ((.016, .012, c), (-.016, .012, RI3), (0, -.014, c))]; k.cyl(KERN, (0, y - .035, .02), .05, .06, 8, 1, (PI / 2, 0, 0)); k.cyl(T, (0, y - .035, .035), .053, .03, 8, 1, (PI / 2, 0, 0), m='t'); stange(k, LB2, (0, y, L * .7), (0, y, L * .78), r * 1.5, 6); k.add([(x + math.sin(i / 5 * TAU) * r * .4, y + dy + math.cos(i / 5 * TAU) * r * .4, L + .002) for x, dy in ((.016, .012), (-.016, .012), (0, -.014)) for i in range(5)], [tuple(range(j * 5, j * 5 + 5))[::-1] for j in range(3)], MUND, jit=0)
        bay and stange(k, DORN, (0, y - r * 1.1, L - .06), (0, y - r * .6, L + .21), .016, 4, .05)
def zapfenbombe(k, H, r=.056):
    """Kiefernzapfen, zwischen den Schuppen glüht Harz"""
    with k.at((H[0], H[1] + .045, H[2] + .02)): perle(k, HARZ, (0, 0, 0), r * .86, 'g'); [zacken(k, (0x8a5626, 0x6e411c, 0x8a5626)[j], r * (.3 + .35 * (j < 2) - .2 * (j == 0)), r * (1.15 - .62 * j), r * (.86, 1.06, .8)[j], r * (.35 - .62 * j), .02, 6, 1., j * PI / 6) for j in range(3)]; k.ball(0xffb04a, (0, r * 1.45, 0), r * .3, 0, m='g'); stange(k, LB, (0, r * .9, 0), (0, r * 1.4, 0), .009, 3)
def stab46(k, H):
    """Heilstab: Schössling, dessen Zweige das Heilerlicht umschließen"""
    x, y, z = stab_(k, H, .58, c=BIR, r=.016); licht(k, (x, y + .06, z)); [ast(k, [(x, y - .02, z), (x + math.sin(a) * .085, y + .04, z + math.cos(a) * .085), (x + math.sin(a) * .06, y + .13, z + math.cos(a) * .06)], [.013, .01, 0], BIR) for a in (.5, 2.6, 4.7)]; [blatt(k, T, (x + math.sin(a) * .07, y + .02, z + math.cos(a) * .07), (math.sin(a), .5, math.cos(a)), .09, .03) for a in (.5, 4.7)]; rohr(k, T, (x, y - .12, z), .024, .05, 5, m='t')
def heilblatt(k, H): x, y, z = H; [blatt(k, e, (x, y + .0, z + .02), (math.sin(a), .35, math.cos(a)), .095, .036) for a, e in ((-.9, LB2), (.1, LB3), (1.1, LB2), (2.4, LB))]; bluete(k, (x, y + .035, z + .03), .05, T, GLIM, 5, .6)
def fahne46(k, H):
    """Lebendes Banner: dünner Stamm mit Krone, daran ein riesiges gelapptes Blatt in Spielerfarbe, Blütenranke"""
    x, y, z = H; b, t = y - .25, y + 1.05; ast(k, [(x, b, z), (x + .015, b + .5, z), (x - .01, b + .95, z), (x, t + .1, z)], [.021, .018, .017, .01], BIR, 5); ast(k, [(x, t - .02, z), (x + .2, t + .06, z), (x + .43, t + .0, z)], [.015, .013, .006], BIR); [blatt(k, e, (x, t + .08, z), (math.sin(a), .8, math.cos(a)), .13, .042) for a, e in ((0, LB2), (2.1, LB3), (4.2, LB2))]
    O = [(.02, 0), (.2, .045), (.43, 0), (.4, -.12), (.47, -.2), (.37, -.27), (.4, -.38), (.29, -.37), (.22, -.54), (.15, -.37), (.04, -.38), (.07, -.27), (-.01, -.2), (.045, -.12)]; f = lambda a, d, o: (x + a, t + d - .01, z + .02 + .05 * math.sin(a * 7) + o); m = len(O); two(k, [f(a, d, 0) for a, d in O] + [f(.22, -.2, .0)], [(i, (i + 1) % m, m) for i in range(m)], T, 't')
    for e in (1, -1): [k.add([f(a0 - w, d0, e * .012), f(a0 + w, d0, e * .012), f(a1, d1, e * .012)], [(0, 1, 2)[::-e]], LB3, jit=0) for a0, d0, a1, d1, w in ((.22, .02, .22, -.5, .011), (.22, -.06, .4, -.19, .009), (.22, -.06, .05, -.19, .009), (.22, -.2, .36, -.35, .008), (.22, -.2, .08, -.35, .008))]
    [bluete(k, (x + a, t + .05, z + .02), .05, PILZW, GLIM, 5, .3, (0, .4, 1)) for a in (.1, .32)]
def hornbluete(k, H):
    """Signalhorn aus einer Trichterblume"""
    with k.at((H[0], H[1] + .02, H[2] + .01), 0, 1, -.5): schlauch(k, [LB, LB2], [(0, -.01, -.03), (0, .02, .07), (0, .06, .13)], [.012, .017, .026], 5); w = lambda q, d, o=0: [(math.sin((i + o) / 5 * TAU) * q, .06 + d * .5 + math.cos((i + o) / 5 * TAU) * q, .13 + d) for i in range(5)]; two(k, w(.026, 0) + w(.08, .07, .5), [(i, (i + 1) % 5, 5 + i) for i in range(5)] + [((i + 1) % 5, 5 + (i + 1) % 5, 5 + i) for i in range(5)], T, 't')
def harzfass(k):
    """Hohles Stammstück voll glühendem Harz, mit Ranken verschnürt; die Lunte ist ein glimmender Trieb"""
    lat(k, [(.13, -.0), (.112, .05), (.108, .17), (.12, .225), (.092, .225), (.09, .2)], [RI, RI, RI, KERN, KERN], 9, cap=False, jit=.12); k.add([(math.sin(i / 9 * TAU) * .092, .205, math.cos(i / 9 * TAU) * .092) for i in range(9)], [tuple(range(9))], HARZ, 'g', jit=.02); lat(k, [(.117, .07), (.115, .12)], T, 9, cap=False); [blatt(k, LB2, (s * .1, .19, .04), (s, .5, .4), .09, .03) for s in (1, -1)]; funke(k, LUNTE)
# ---------- Reittiere ----------
HI, HI2, EL_, EL2_, RE, RE2 = 0x8a4a22, 0xf0dfc0, 0x5a3a20, 0xb49468, 0xb8662c, 0xf4e6cc
def hirsch(k, art='hirsch', c=HI, hell=HI2, tuch_=None, sattel='kurz', blumen=True):
    """Hirsch, Elch, Reh oder Großgeweih: schlanke Läufe, heller Spiegel, bemooster Rücken, Astgeweih mit Laub; Decke aus Blättern in Spielerfarbe"""
    E = art == 'elch'; R_ = art == 'reh'; d = 1.1 if E else .86 if R_ else .96; ln = 1.12 if E else .85
    for i, (x, z) in enumerate(((.07, .19), (-.07, .19), (.07, -.19), (-.07, -.19))):
        with k.part(f'leg{i}', (x, .36, z)): stange(k, c, (0, .03, 0), (0, -.15, 0), .052 * ln, 5, .58, anfang=True); stange(k, hell if E else tint(c, .8), (0, -.14, 0), (0, -.32, 0), .028 * ln, 4, .85); rohr(k, RI2, (0, -.36, .006), .038 * ln, .05, 4, .75, ph=PI / 4)
    loft(k, c, [(0, .48, -.31, .045, .06), (0, .47, -.24, .11 * d, .115), (0, .455, -.05, .108 * d, .11 * d), (0, .475, .17, .112 * d, .13), (0, .52, .28, .055, .08)], 7, jit=.04); k.ball(MO, (0, .555, -.17), (.08 * d, .045, .11), 0, .12, (0, 0, 0)); sattel == 'lang' or [k.cone(MO2, (x, .59, z), .014, .04, 3) for x, z in ((.03, -.24), (-.035, -.2))]
    nk = .105 if E else .078 if R_ else .092; hy = .0 if E else .05; stange(k, tint(c, .82) if E or not R_ else c, (0, .49, .2), (0, .72 + hy, .35), nk, 6, .62, ende=True); not R_ and [blatt(k, tint(c, .7), (0, .6 - i * .06, .3 - i * .03), (0, -1, .35), .11, .05, (0, 0, 1)) for i in range(2)]
    a, b = V3((0, .755 + hy, .31)), V3((0, .67 + hy, .52 if not E else .56)); stange(k, c, tuple(a), tuple(b), .056, 6, .62 if not E else .82, anfang=True); k.ball(MUND, tuple(b + V3((0, .012, .0))), (.03, .024, .02) if not E else (.045, .035, .024), 0, 0, (0, 0, 0)); [blatt(k, hell, (s * .04, .775 + hy, .32), (s, .35, -.25), .11, .032, (0, 0, 1)) for s in (1, -1)]; [perle(k, GLIM, (s * .047, .745 + hy, .4), .012, 'g') for s in (1, -1)]
    blatt(k, hell, (0, .53, -.315), (0, -.8, -.5), .12, .05, (0, 1, -1)); y0 = .78 + hy
    if R_: [(ast(k, [(s * .025, y0, .33), (s * .045, y0 + .08, .31), (s * .035, y0 + .15, .32)], [.013, .011, 0], RI3), zweig(k, (s * .045, y0 + .075, .31), (s * .05, y0 + .1, .37), .009, RI3)) for s in (1, -1)]; [k.ball(hell, (s * .097 * d, y, z), (.008, .015, .018), 0, 0, (0, 0, 0)) for s in (1, -1) for y, z in ((.52, -.27), (.45, -.23))]
    elif E:
        for s in (1, -1): q = lambda x, y, z: (s * x, y0 + y, .32 + z); stange(k, RI3, q(.03, -.01, 0), q(.13, .06, -.02), .022, 4, .85); two(k, [q(.11, .03, -.03), q(.2, .02, .06), q(.3, .06, .1), q(.27, .1, .03), q(.38, .15, .04), q(.29, .17, -.01), q(.35, .27, -.03), q(.25, .22, -.04), q(.24, .33, -.06), q(.15, .18, -.05)], [(0, 1, 2, 3), (0, 3, 4, 5), (0, 5, 6, 7), (0, 7, 8, 9)], RI3); blumen and bluete(k, q(.22, .16, -.02), .05, T, GLIM, 5, .3, (0, .3, 1))
    else:
        g = 1.35 if art == 'gross' else 1.
        with k.at((0, 0, 0)): geweih(k, y0, .32, .025, g, RI3, LB2, 3, T if blumen else None)
    if sattel == 'lang': zack = [(-.3, .115, .604), (-.2, .14, .606), (0, .13, .6), (.17, .135, .604)]; decke(k, zack, .3, T, LB2, T)
    else: decke(k, [(-.16, .102), (.12, .12)], .33, T, LB2, T)
    gurt(k, LB, T if blumen else None, 3); return SY
S_ = lambda c: (c, DUNKEL[c])
SITZ = {'scout': S_(MOOSR), 'rider': S_(GRAU), 'rider_1': S_(BUCHE), 'knight': S_(EICHE), 'drag': S_(MOOSR), '*': S_(GRAU)}
# ====================================================================== die Tracht
def bogen46(k): return dict(L=.31, wood=LB, tip=T, rec=True)
def helm_eule(k):
    """Kopf des Hainwächters: hoher Birkenstamm mit großen Eulenaugen, Blätterkrone in Spielerfarbe"""
    stamm(k, BIR, [(.415, .098), (.5, .112), (.66, .108), (.76, .118)], 8, MO2, marken=8); k.add([(math.sin((i + .5) / 8 * TAU) * .108, .75, math.cos((i + .5) / 8 * TAU) * .108) for i in range(8)], [tuple(range(8))], KERN); augen(k, .6, .108, .43, .043, HARZ, hohl=BIR2)
    [blatt(k, (T, LB3)[i % 2], (math.sin(a) * .085, .745, math.cos(a) * .085), (math.sin(a) * .7, 1, math.cos(a) * .7), .18, .055) for i, a in enumerate([i / 8 * TAU for i in range(8)])]; lat(k, [(.121, .69), (.123, .735)], T, 8, ph=PI / 8, cap=False)
def spechthaube(k):
    """Vom Specht durchlöcherter Stamm: zwei Löcher glimmen, die anderen sind leer; Schopf in Spielerfarbe"""
    stamm(k, GRAU, [(.415, .096), (.48, .114), (.6, .108), (.68, .09)], 8, MO, .06, .03, KERN); augen(k, .53, .11, .42, .029, HARZ, (1.1, .9)); augen(k, .56, .106, 1.35, .022, MUND); [blatt(k, T, (0, .69 - i * .03, .04 - i * .045), (0, 1. - i * .28, -1 + .2 * (i == 0)), .24 - i * .015, .055, (1, 0, 0), .5) for i in range(4)]; [blatt(k, BIR, (s * .06, .655, -.02), (s * .5, .4, -1), .16, .035, (s, 0, 0)) for s in (1, -1)]
def federball(k, c=0xf0e6cc):
    """Kopf als Bovist: helle Kugel mit Staubloch, Blattkragen in Spielerfarbe"""
    lat(k, [(.07, .405), (.13, .455), (.15, .535), (.125, .625), (.06, .672), (.035, .69), (.02, .665), (0, .665)], [tint(c, .84), c, c, tint(c, 1.05), tint(c, .8), MUND, MUND], 9, ph=PI / 9, jit=.04); augen(k, .52, .142, .4, .028); [k.cone(tint(c, .72), (math.sin(a) * .115, .615 + .02 * (i % 2), math.cos(a) * .115), .016, .03, 3, (math.cos(a) * .9, 0, -math.sin(a) * .9)) for i, a in enumerate([i / 7 * TAU for i in range(7)])]
def nusskopf(k):
    """Kopf als Walnuss, die Naht läuft längs, ein breiter Reif in Spielerfarbe"""
    c = 0xa5964e; lat(k, [(.07, .405), (.128, .455), (.143, .53), (.122, .62), (.06, .668), (0, .675)], [tint(c, .8), c, tint(c, 1.12), c, tint(c, .9)], 9, jit=.16); schlauch(k, 0x8a6434, [(0, .57, .134), (0, .625, .12), (0, .672, .055), (0, .68, -.02), (0, .635, -.112), (0, .53, -.142), (0, .44, -.115)], [.013] * 7, 4); augen(k, .5, .134, .46, .028, HARZ); lat(k, [(.142, .572), (.134, .612)], T, 9, cap=False); [blatt(k, LB2, (0, .67, 0), (s, .9, -.2), .13, .04) for s in (1, -1)]
def mooskopf(k):
    """Kopf als Moosballen mit hängenden Polstern, darauf Blüten in Spielerfarbe"""
    k.ball(MO, (0, .525, 0), (.142, .125, .136), 1, .05, (0, 0, 0)); augen(k, .515, .132, .4, .028, GRUEN); [blatt(k, (MO2, FARN, LB3)[i % 3], (math.sin(a) * .1, .6, math.cos(a) * .1), (math.sin(a), -.9, math.cos(a)), .17, .05, (math.sin(a), .4, math.cos(a))) for i, a in enumerate([.95 + (TAU - 1.9) * i / 7 for i in range(8)])]; [bluete(k, p, .06, T, GLIM, 5, .3, d) for p, d in (((-.05, .648, .03), (-.3, 1, .4)), ((.06, .64, -.02), (.4, 1, 0)), ((-.01, .635, -.075), (0, 1, -.6)))]
def weidenkopf(k):
    """Kopf als Kopfweide: Astknorren unter einem hängenden Rutenschopf"""
    knorren(k, MOOSR, GRUEN, .95, .57, zack=0, innen=None)
    with k.at((0, 0, 0), 0, 1.32): weide(k, y=.49, l=.19)
def glockenkopf(k, c=T, **kw):
    """Kopf als Glockenblume: aus dem dunklen Kelch glimmen nur die Augen"""
    lat(k, [(.075, .41), (.098, .455), (.09, .58)], [LB, MUND], 8, ph=PI / 8, jit=0); augen(k, .492, .094, .44, .026, GRUEN); glockenhut(k, c, **kw)
V46 = Volk(46, GRAU, flinte=flinte46,
    bein={'*': lambda k: wurzelfuss(k), 'worker_1': lambda k: wurzelfuss(k, BIR), 'spear': lambda k: wurzelfuss(k, GRAU, MO), 'spear_1': lambda k: wurzelfuss(k, BUCHE), 'sword': lambda k: wurzelfuss(k, EICHE, None, 1.05), 'sword_1': lambda k: wurzelfuss(k, BUCHE, T, 1.06), 'archer': lambda k: wurzelfuss(k, MOOSR), 'xbow': lambda k: wurzelfuss(k, EICHE, knick=False), 'healer': lambda k: wurzelfuss(k, BIR, knick=False), 'banner': lambda k: wurzelfuss(k, BIR, knick=False), 'gunner': lambda k: wurzelfuss(k, BIR), 'skirm': lambda k: wurzelfuss(k, MOOSR), 'keg': lambda k: wurzelfuss(k, GRAU, MO, 1.12), 'gren': lambda k: wurzelfuss(k, BUCHE, None, 1.05), 'musk': lambda k: wurzelfuss(k, EICHE, T)},
    arm={'*': arm46(laub=None), 'worker': arm46(laub=None, band=T), 'worker_1': arm46(BIR, laub=None, band=T), 'scout': arm46(MOOSR, laub=T), 'spear': arm46(laub=None, band=T), 'spear_1': arm46(BUCHE, .98, laub=None, band=LB2), 'sword': arm46(EICHE, 1., laub=None, band=T), 'sword_1': arm46(BUCHE, 1.06, laub=None, band=T), 'archer': arm46(MOOSR, .88, laub=LB3, band=T), 'archer_1': arm46(GRAU, .92, laub=None, band=T), 'xbow': arm46(EICHE, laub=None, band=LB3), 'healer': arm46(BIR, .9, laub=None), 'banner': arm46(BIR, .96, laub=None),
         'rider': arm46(laub=T), 'rider_1': arm46(BUCHE, laub=None, band=T), 'knight': arm46(EICHE, 1.04, laub=None, band=T), 'gunner': arm46(BIR, laub=None, band=T), 'musk': arm46(EICHE, laub=None, band=T), 'skirm': arm46(MOOSR, .88, laub=None, band=T), 'gren': arm46(BUCHE, laub=HERBST, band=T), 'drag': arm46(MOOSR, .92, laub=T), 'keg': arm46(GRAU, 1.1, laub=None, band=T)},
    rumpf={'*': lambda k: wesen(k), 'worker': lambda k: wesen(k, GRAU, 1., T, None, FARN, rueck=False), 'worker_1': lambda k: (wesen(k, BIR, 1.02, T, LB2, rueck=False), farnschulter(k, MO2)), 'scout': lambda k: wesen(k, MOOSR, .95, T, LB3, ritt=True), 'spear': lambda k: wesen(k, GRAU, 1., T, LB, FARN), 'spear_1': lambda k: (wesen(k, BUCHE, 1.03, T, FARN), borke(k, EICHE, 1.04), farnschulter(k, FARN, 1.05)),
           'sword': lambda k: (wesen(k, EICHE, 1.06, T, MO), schuppen(k, (0xb08a50, 0x86643a), 1.1), farnschulter(k, MO2, 1.05)), 'sword_1': lambda k: (wesen(k, BUCHE, 1.08, T, None, rueck=False), borke(k, 0xb4745a, 1.12), rindenschulter(k, GRAU, 1.1, DORN, MO2)), 'archer': lambda k: (wesen(k, MOOSR, .93, T, LB3, rueck=False), strap(k, 1, LB3, .03, f=1.14)), 'archer_1': lambda k: wesen(k, GRAU, .95, T, FARN, FARN, rueck=False), 'xbow': lambda k: wesen(k, EICHE, 1., T, 0x9cba48, rueck=False, marken=3),
           'healer': lambda k: wesen(k, BIR, .97, T, PILZW, moos=MO2, marken=3), 'banner': lambda k: wesen(k, BIR, 1.02, T, PILZW, moos=MO2), 'rider': lambda k: wesen(k, GRAU, .98, T, LB2, FARN, ritt=True, rueck=False), 'rider_1': lambda k: (wesen(k, BUCHE, 1., T, None, ritt=True), schuppen(k, (HERBST, 0xb4602c), 1.05, reihen=2)), 'knight': lambda k: (wesen(k, EICHE, 1.05, T, None, ritt=True, marken=0), schuppen(k, (0xb08a50, 0x86643a), 1.1, 5, 2), rindenschulter(k, GRAU, 1.08)),
           'gunner': lambda k: (wesen(k, BIR, 1.02, T, 0xe0d2a4, rueck=False, moos=MO2), farnschulter(k, LB2)), 'musk': lambda k: (wesen(k, EICHE, 1.02, T, HERBST, rueck=False), farnschulter(k, HERBST)), 'skirm': lambda k: wesen(k, MOOSR, .94, T, MO2, FARN, rueck=False), 'gren': lambda k: (wesen(k, BUCHE, 1.05, T, HERBST, rueck=False), strap(k, 1, HERBST, .034, f=1.2), [zapfchen(k, (x, .17, .135)) for x in (-.05, .05)]), 'drag': lambda k: wesen(k, MOOSR, .95, LB2, T, ritt=True, rueck=False), 'keg': lambda k: (wesen(k, GRAU, 1.12, T, MO), rindenschulter(k, MO, 1.08, None))},
    kopf={'*': lambda k: (knorren(k), blattschopf(k)), 'worker': eichel, 'worker_1': lambda k: pilzkopf(k, STEIN, y=.572), 'scout': lambda k: (knorren(k, MOOSR, GRUEN, .95), blattschopf(k, (T, LB3), 6, .15, .6), [blatt(k, T, (s * .1, .55, 0), (s, .5, -.3), .2, .06, (0, 0, 1)) for s in (1, -1)]), 'spear': lambda k: (knorren(k, GRAU, w=1.02, dx=.012), dornkrone(k, .592, .112, l=.12)), 'spear_1': lambda k: (knorren(k, BUCHE, HARZ, dx=-.012), farnkamm(k, (FARN, T), .64, 5, .22)),
          'sword': lambda k: stumpf46(k), 'sword_1': lambda k: (knorren(k, BUCHE, HARZ, 1.05, moos=MO2), geweih(k, .6, -.01, .05, 1., EICHE, LB2, 3, None), lat(k, [(.129, .552), (.12, .595)], T, 8, ph=PI / 8, cap=False)), 'archer': weidenkopf, 'archer_1': lambda k: knospe(k), 'xbow': husk,
          'healer': lambda k: (glockenkopf(k, PILZW, y=.565, r=.165, h=.16), bluete(k, (.1, .6, .09), .07, T, None, 5, .3, (.6, .5, 1))), 'banner': lambda k: (knorren(k, BIR, GLIM, zack=.02, moos=MO2), kelch(k, T, .585, .112, .19, 6, 1.6, 0xfff0c0, LB2, GLIM)), 'rider': lambda k: (knorren(k, GRAU, dx=.01), kelch(k, LB2, .585, .108, .12, 6, 1.5), bluete(k, (0, .67, 0), .13, T, GLIM, 6, 1.1)), 'rider_1': lambda k: zapfen(k),
          'knight': lambda k: (knorren(k, EICHE, HARZ, 1.05, dx=-.01, marken=0), [ast(k, [(s * .09, .58, 0), (s * .19, .63, .03), (s * .2, .78, .1)], [.03, .022, 0], DORN) for s in (1, -1)], farnkamm(k, (T, T), .65, 3, .21, None)), 'gunner': federball, 'musk': lambda k: (knorren(k, EICHE, GLIM, h=.57, zack=0, innen=None), hohlstamm(k, .565, .108, .17, EICHE)), 'skirm': mooskopf, 'gren': lambda k: zapfen(k, (0xb4602c, 0x8a4224), HERBST), 'drag': lambda k: glockenkopf(k, T, y=.565, r=.165, h=.2), 'keg': nusskopf},
    ruecken={'*': NIX, 'worker': pilzkorb, 'worker_1': lambda k: ruecklast46(k), 'spear': moosbuckel, 'sword': moosbuckel, 'sword_1': lambda k: blattumhang(k, T, .3, .115), 'archer': koecher46, 'archer_1': lambda k: koecher46(k, RI3), 'xbow': lambda k: (k.ball(0x8fae3c, (0, .3, -.12), (.085, .1, .06), 0, .05), [rohr(k, LB3, (x, y, -.165), .013, .045, 3, 0, (-PI / 2, 0, 0)) for x, y in ((-.035, .33), (.04, .3), (0, .25), (.0, .36))], perle(k, KAST, (.0, .39, -.12), .038)), 'rider': lambda k: blattumhang(k, T, .24, .1, rippe=LB2), 'banner': NIX, 'gunner': lambda k: (lat(k, [(.02, .2), (.07, .25), (.075, .32), (.03, .39)], [0xe9dcae, 0xd8c890, 0xe9dcae], 6, (0, 0, -.13)), perle(k, HARZ, (0, .4, -.13), .022, 'g')),
             'musk': lambda k: (stange(k, RI3, (-.1, .4, -.115), (.1, .4, -.115), .036, 6, anfang=True, ende=True), stange(k, T, (-.03, .4, -.115), (.03, .4, -.115), .04, 6, m='t')), 'skirm': lambda k: blattumhang(k, MO, .3, .12, rippe=MO2), 'drag': koecher46, 'gren': lambda k: zapfchen(k, (0, .25, -.13), 1.7)},
    schild={'*': lambda k, p, ry: blattschild(k, p, ry, .1, .14), 'spear': lambda k, p, ry: blattschild(k, p, -.35), 'spear_1': lambda k, p, ry: scheibenschild(k, p, -.35), 'sword': lambda k, p, ry: borkenschild(k, p, -.35), 'sword_1': lambda k, p, ry: scheibenschild(k, p, -.35, .15, (KERN, T, HARZ)), 'knight': lambda k, p, ry: scheibenschild(k, p, ry, .125), 'rider_1': lambda k, p, ry: blattschild(k, p, ry, .105, .15, LB2, T, T)},
    speer={'*': dornlanze, 'spear_1': gabellanze, 'rider': lambda k, H: dornlanze(k, H, 1.02), 'rider_1': lambda k, H: gabellanze(k, H, 1.04)}, klinge={'*': dornklinge, 'sword_1': harzklinge}, lanze=astlanze, bogen=bogen46, armbrust=schleuder46, signal=hornbluete, stab=stab46, linke={'healer': heilblatt, '*': NIX}, fahne=fahne46, bombe=zapfenbombe,
    gewehr={'gunner': dict(L=.44, r=.024, art='spore'), 'musk': dict(L=.72, r=.026, art='hohl'), 'skirm': dict(L=.8, r=.015, art='rohr'), 'drag': dict(L=.42, r=.022, art='kelch')}, fass=harzfass,
    ross={'*': lambda k: hirsch(k), 'scout': lambda k: hirsch(k, 'reh', RE, RE2, blumen=False), 'rider': lambda k: hirsch(k, 'hirsch', HI, HI2), 'rider_1': lambda k: hirsch(k, 'hirsch', 0x6e3a1c, 0xe0c8a0, blumen=True), 'knight': lambda k: hirsch(k, 'elch', EL_, EL2_, sattel='lang'), 'drag': lambda k: hirsch(k, 'reh', 0xa4541e, RE2)}, sitz=SITZ)
def zapfchen(k, p, s=1.):
    with k.at(p, 0, s): zacken(k, 0x8a5626, .008, .035, .034, .005, .012, 5, 1.); zacken(k, 0x6e411c, .02, .008, .03, -.03, .012, 5, 1., .6)
def stumpf46(k):
    """Kopf als Baumstumpf: Jahresringe oben, zwei junge Triebe, Band in Spielerfarbe"""
    stamm(k, EICHE, [(.415, .1), (.48, .118), (.57, .116), (.625, .126)], 8, MO, .05); S = lambda r, y: [(math.sin((i + .5) / 8 * TAU) * r, y, math.cos((i + .5) / 8 * TAU) * r) for i in range(8)]; [k.add(S(r, y), [tuple(range(8))], c, jit=0) for r, y, c in ((.121, .622, KERN), (.08, .626, 0xb08a50), (.045, .629, KERN))]; augen(k, .505, .115, .42, .028, GLIM, (.9, 1.15)); lat(k, [(.13, .553), (.134, .592)], T, 8, ph=PI / 8, cap=False)
    [(zweig(k, (x, .61, z), (x * 1.4, .72, z), .014, LB), [blatt(k, LB2, (x * 1.35, .7, z), (d, .7, .2), .11, .038) for d in (1, -1)]) for x, z in ((.06, -.03), (-.05, .02))]
def knospe(k):
    """Kopf als geschlossene Knospe in Spielerfarbe, grüne Kelchblätter umfassen sie von unten"""
    lat(k, [(.07, .405), (.12, .455), (.136, .53), (.105, .63), (.05, .715)], T, 8, ph=PI / 8); k.cone(T, (0, .7, -.0), .058, .13, 6, (-.45, 0, 0), m='t'); augen(k, .505, .127, .4, .03, GRUEN)
    for i in range(6): a = .95 + (TAU - 1.9) * i / 5; blatt(k, (FARN, LB2)[i % 2], (math.sin(a) * .09, .41, math.cos(a) * .09), (math.sin(a) * .42, 1, math.cos(a) * .42), .24, .062, (math.sin(a), 0, math.cos(a)))
def ruecklast46(k): [stange(k, c, (x, .17, -.125), (x * .8, .43 + dy, -.13), .026, 5, 1, anfang=True, ende=True) for x, c, dy in ((-.05, RI, 0), (.0, BIR, .04), (.05, RI3, -.02))]; stange(k, T, (-.085, .29, -.128), (.085, .29, -.128), .036, 5, m='t')
G46 = globals()
def neu46(rolle, von=None, **feld): return U(sparsam(figur(Neu(V46, von, **feld), rolle), G46))
# ====================================================================== eigene Einheit: Baumhirte
def rinde(k, S, n=9, c=RI, c2=RI2, p=(0, 0, 0), tief=.07, oben=None):
    """Stamm mit Längsfurchen: S = [(y, Halbmesser, dx, dz), …], jede zweite Kante springt vor"""
    R = [[(p[0] + dx + math.sin(i / n * TAU) * r * (1 + tief * (1 if (i + j // 2) % 2 else -1)), p[1] + y, p[2] + dz + math.cos(i / n * TAU) * r * (1 + tief * (1 if (i + j // 2) % 2 else -1))) for i in range(n)] for j, (y, r, dx, dz) in enumerate(S)]
    for j in range(len(S) - 1): [k.add([R[j][i], R[j][(i + 1) % n], R[j + 1][(i + 1) % n], R[j + 1][i]], [(0, 1, 2, 3)], mix(c, c2, (.15, .75)[(i + j) % 2] * k.R(.6, 1.1)), jit=.05) for i in range(n)]
    oben and k.add(R[-1], [tuple(range(n))], oben)
def hirtenbein(k, i, s, fest):
    with k.part(f'leg{i}', (s * .17, .66, 0)):
        schlauch(k, [RI, RI, RI2], [(-s * .07, .17, 0), (-s * .01, -.02, 0), (s * .035, -.26, .04), (s * .03, -.52, 0)] if not fest else [(-s * .07, .17, 0), (0, -.02, 0), (s * .09, -.26, .03), (s * .16, -.52, .02)], [.08, .15, .115, .15] if not fest else [.08, .17, .165, .2], 6, anfang=True)
        Z = [(s * .02, .3), (s * .2, .16), (-s * .1, .2), (s * .1, -.2)] if not fest else [(s * .3, .5), (s * .47, .1), (s * .06, .46), (s * .3, -.45)]; o = (s * .03, 0) if not fest else (s * .16, .02)
        for x, z in Z: schlauch(k, RI2, [(o[0], -.44, o[1]), (o[0] + (x - o[0]) * .55, -.56 if not fest else -.5, z * .55), (x, -.655, z)], [.09, .066, .02] if not fest else [.13, .085, .02], 4)
        k.ball(MO, (s * .06, -.3 if not fest else -.22, .07), (.1, .06, .08), 0, .1, (0, 0, 0))
def hirtenarm(k, s):
    """Armast: knorriger Oberarm, schwerer Unterarm, Zweigfinger, Laub an der Schulter, Band in Spielerfarbe"""
    E, H = V3((s * .2, -.27, .04)), V3((s * .16, -.6, .24)); schlauch(k, [RI, RI2, RI], [(-s * .04, .02, 0), tuple(E), tuple(E + (H - E) * .55), tuple(H)], [.12, .08, .095, .11], 6, ende=True); d = (H - E).normalized()
    [schlauch(k, RI2, [tuple(H - d * .02), tuple(H + d * .1 + V3((x, 0, z))), tuple(H + d * .24 + V3((x * .7, -.0, z * 1.5 + .03)))], [.045, .034, 0], 4) for x, z in ((-.07, .03), (0, .07), (.07, .02), (0, -.07))]; a, b = E + (H - E) * .1, E + (H - E) * .36; stange(k, T, tuple(a), tuple(b), .098, 6, 1.05, m='t'); zweig(k, tuple(E), tuple(E + V3((s * .12, .1, -.08))), .035, RI2)
    k.blob(LB, (s * .03, .09, -.01), (.17, .12, .16), 0, .1); [blatt(k, LB2, (s * .1, .06, z), (s, -.3, z * 4), .2, .07) for z in (.08, -.08)]
def baumhirte(k, fest=False):
    """Alter gehender Baum: Gesicht in der Rinde, Moosbart, Krone mit Blüten, Schärpe in Spielerfarbe. fest = verwurzelt"""
    rinde(k, [(.5, .27, 0, 0), (.72, .29, 0, 0), (.98, .25, 0, .0), (1.25, .27, 0, .02), (1.47, .25, 0, 0), (1.6, .2, 0, -.02)], 9)
    if fest:                                                            # breites Wurzelwerk rund um den Fuß, Erde aufgeworfen
        for a in [i / 5 * TAU + .63 for i in range(5)]: q = V3((math.sin(a), 0, math.cos(a))); w = V3((q.z, 0, -q.x)); schlauch(k, [RI, RI2], [tuple(q * .16 + V3((0, .62, 0))), tuple(q * .34 + V3((0, .24, 0))), tuple(q * .62 + w * .07 + V3((0, .015, 0)))], [.13, .1, .03], 5)
        lat(k, [(.56, -.01), (.44, .05), (.2, .09)], [0x7a5a34, MO], 9, jit=.12)
    for s in (1, -1): k.add([(s * .03, 1.2, .285), (s * .15, 1.17, .262), (s * .155, 1.27, .255), (s * .04, 1.265, .282)], [(0, 1, 2, 3)[::s]], MUND, jit=0); k.ball(GLIM, (s * .09, 1.22, .272), (.038, .032, .02), 0, 0, (0, 0, 0), m='g'); kiste(k, RI2, (s * .095, 1.265, .262), (.16, .05, .1), (.1, 0, s * .1), ohne=(3,))
    stange(k, RI2, (0, 1.24, .25), (.02, 1.13, .39), .05, 5, .6, ende=True); k.add([(-.1, 1.05, .272), (.09, 1.04, .272), (.11, 1.08, .275), (-.11, 1.085, .275)], [(0, 1, 2, 3)], MUND, jit=0); [blatt(k, (MO, MO2)[i % 2], (x, 1.05 - abs(x) * .3, .29 - abs(x) * .3), (x * .8, -1, .16), l * .85, .06, (0, 0, 1)) for i, (x, l) in enumerate(((-.13, .22), (-.065, .3), (0, .36), (.065, .3), (.13, .22)))]
    n = 8      # Schärpe schräg um den Stamm
    g = lambda i, r, o: (lambda a: (math.sin(a) * r, .86 - .24 * math.sin(a) + o, math.cos(a) * r))(i / n * TAU); k.add([g(i, .305, -.075) for i in range(n)] + [g(i, .302, .075) for i in range(n)], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], T, 't', jit=.03); [two(k, [(.24, .7, .16), (.32, .68, .08), (.37 + d, .34, .12), (.3 + d, .28, .2)], [(0, 1, 2, 3)], T, 't') for d in (0, -.09)]; bluete(k, (.235, .71, .235), .1, T, GLIM, 5, .3, (.7, .2, .7))
    [ast(k, [(0, 1.5, 0), (x * .5, 1.68, z * .5), (x, 1.84, z)], [.12, .08, .04], RI, 5) for x, z in ((.3, .04), (-.28, -.02), (.02, -.24))]; lat(k, [(.235, 1.5), (.29, 1.56), (.25, 1.62)], T, 9, cap=False)
    for x, y, z, r, c, sb in ((0, 1.9, -.02, .33, LB, 1), (.3, 1.78, .04, .22, LB2, 0), (-.29, 1.8, 0, .23, LB, 0), (.02, 1.75, -.26, .22, LB, 0), (.1, 2.02, .12, .18, LB2, 0), (-.14, 1.74, .2, .15, LB2, 0)): k.blob(c, (x, y, z), (r, r * .62, r * .94), sb, .1)
    [bluete(k, p, .115, T, GLIM, 5, .35, d) for p, d in (((.27, 1.865, .16), (.4, .6, .8)), ((-.2, 1.95, .15), (-.3, .7, .8)), ((.02, 1.83, .27), (0, .3, 1)), ((-.35, 1.86, -.06), (-.8, .8, -.2)), ((.17, 1.93, -.2), (.4, .7, -.8)), ((-.06, 2.045, -.04), (-.1, 1, -.1)), ((-.12, 1.78, -.36), (-.3, .4, -1)))]
    [hirtenbein(k, i, s, fest) for i, s in enumerate((1, -1))]
    for n_, s in (('armR', 1), ('armL', -1)):
        with k.part(n_, (s * .29, 1.38, 0)): hirtenarm(k, s)
# ====================================================================== späte Zeit: Hainwächter, Spechtschütze, Geweihreiter
u_guard = neu46('musk', {'*': 'sword_1', 'rumpf': 'sword_1', 'bein': 'sword_1'}, kopf=helm_eule, rumpf=lambda k: (wesen(k, BIR, 1.05, T, PILZW, moos=MO2), borke(k, 0xf2ecdc, 1.07, HARZ), farnschulter(k, T, 1.06), [strap(k, e, LB2, .026, f=1.26, o=.006) for e in (1, -1)]), bein=lambda k: wurzelfuss(k, BIR, T, 1.05), arm=arm46(BIR, 1.02, laub=None, band=T), gewehr=dict(L=.76, r=.024, art='hohl', c=BIR, bay=True), ruecken=NIX)
u_rep = neu46('skirm', {'*': 'gunner'}, kopf=spechthaube, rumpf=lambda k: (wesen(k, GRAU, .98, T, BIR, rueck=False), farnschulter(k, BIR), strap(k, -1, RI3, .036, f=1.16), [perle(k, KAST, (x, y, .11), .016) for x, y in ((.05, .36), (.02, .32), (-.01, .28), (-.04, .245))]), arm=arm46(GRAU, .94, laub=None, band=T), bein=lambda k: wurzelfuss(k, GRAU, T), gewehr=dict(L=.66, r=.026, art='specht'), ruecken=lambda k: (stange(k, KERN, (-.075, .28, -.12), (.075, .28, -.12), .06, 7, anfang=True, ende=True), stange(k, T, (-.03, .28, -.12), (.03, .28, -.12), .064, 7, m='t')))
u_cuir = neu46('knight', {'*': 'knight'}, kopf=lambda k: (knorren(k, GRAU, HARZ, 1.05), geweih(k, .6, -.01, .055, 1.1, EICHE, None, 3, T), lat(k, [(.13, .552), (.121, .595)], T, 8, ph=PI / 8, cap=False)), rumpf=lambda k: (wesen(k, GRAU, 1.06, T, None, ritt=True), borke(k, KERN, 1.1), rindenschulter(k, KERN, 1.08, DORN)), sitz=S_(GRAU), arm=arm46(GRAU, 1.06, laub=None, band=T), schild=NIX, lanze=lambda k, H: harzklinge(k, H, .6), ruecken=NIX, ross=lambda k: hirsch(k, 'gross', 0x4e3220, 0xd8b888, sattel='lang', blumen=False))
ALL = {n: U(sparsam(figur(V46, r), G46)) for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f46{'_1' if r.endswith('_1') else ''}"]} | {'u_f46': U(lambda k: baumhirte(k)), 'u_f46_1': U(lambda k: baumhirte(k, True)), 'u_guard_f46': u_guard, 'u_rep_f46': u_rep, 'u_cuir_f46': u_cuir}
