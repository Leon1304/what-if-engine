# Volk 67 Polynesier, frei nach den Inseln zwischen Tonga, Tahiti und Hawaiʻi: offene Häuser auf Pfosten unter hohen, bauchigen Palmblattdächern mit runden Enden und geschwungenem First (wie ein umgedrehtes Boot),
# Plattformen aus schwarzem Lavastein mit hellem Korallenkies, Matten statt Wänden, Rindenbaststoff (Tapa) mit schlichten Zickzackmustern, Auslegerkanus, Wellenbretter, Netze, Erdofen, Sternenkreis. Kokospalmen, Bananen, Taro, Hibiskus.
# Mit Respekt: keine Götter- oder Ahnenbilder, keine Tiki, keine Tatauierungen; die Muster sind nur Dreiecke und Streifen. Bewusst anders als Volk 59 (rote Giebel, Graudach, Palisaden), 5 (Regenwald) und 48 (Marmor).
# Spielerfarbe in der obersten Dachlage, in Rollmatten, Kanurändern und Fahnen in Form eines Krebsscherensegels.
from imm import *
from mathutils import Matrix
from nations import qz
from schlank import kiste, stange, schlauch, perle
from tribes import netrack
def bx(k, c, p, d, r=(0, 0, 0), m=None, ohne=(0,)): kiste(k, c, p, d, r, m or mt(c), None, ohne if not (r[0] or r[2]) else ())
def fl(k, c, P, m=None, jit=.03): k.add(P, [tuple(range(len(P)))], c, m or mt(c), jit=jit)      # eine Seite, gegen den Uhrzeigersinn
def two_(k, c, P, jit=.03): n = tuple(range(len(P))); k.add(P, [n, n[::-1]], c, mt(c), jit=jit)
PB, PB2, PB3, PBD, PBG = 0xbf9350, 0xa87d41, 0xd1aa66, 0x5e4429, 0x9f9a4c          # Palmblattdach, Unterseite, frisches Blatt
LA, LA2, LA3, LA4 = 0x4b4a52, 0x5d5b62, 0x726f74, 0x3a3940                         # Lavastein
KO, KO2, KO3 = 0xf0e6d6, 0xdfd0ba, 0xf8f1e6                                        # Korallenkalk
HO, HO2, HO3 = 0x8c6340, 0x65442c, 0xb0875a                                        # Kokos- und Brotfruchtholz
SI, SI2, SI3 = 0xe0c88e, 0xcbb074, 0xeddbad                                        # geflochtene Matten (Pandanus)
TA, TA2, TA3 = 0xf3e7cb, 0x59331f, 0xb06a3c                                        # Rindenbaststoff mit brauner Farbe
SAND, SAND2, WIE, WIE2, ERD, ERD2 = 0xdcca96, 0xe9dbb0, 0x86b054, 0x9bc062, 0x7a5a40, 0x5f4431
FA, FA2, FA3, BAN = 0x4a9148, 0x73b056, 0x36743c, 0x8cc65a                         # Blätter
BL, BL2, BL3 = 0xe5466c, 0xfff3d6, 0xf4bb3a                                        # Hibiskus, Tiareblüte, Gelb
WAS, WAS2, DU, EIS, KOK = 0x3fb0ba, 0x8fdcd8, 0x2a201a, 0x5c6269, 0x6b4a30
HAUT, HAUT2, HAUT3, HAUT4 = 0xa9724a, 0x8e5d3b, 0xc18c60, 0x764b30
# ====================================================================== Muster
def zack(k, p, w, h, ry=0, n=6, grund=TA, c=TA2, rx=0):
    """Tapastreifen: heller Grund, eine Reihe brauner Dreiecke; p = Mitte unten, Blick +z"""
    with k.at(p, ry, 1, rx):
        grund is not None and qd(k, grund, (0, 0, 0), (w, h)); u = w / n; c = c if isinstance(c, tuple) else (c,)
        for i in range(n): x = -w / 2 + i * u; fl(k, c[i % len(c)], [(x + u * .06, h * .1, .004), (x + u * .94, h * .1, .004), (x + u / 2, h * .88, .004)])
def tapa(k, p, w, h, ry=0, c=T):
    """Hängende Tapabahn: Mittelfeld in Spielerfarbe, oben und unten Zickzack; von beiden Seiten; p = Mitte oben"""
    with k.at(p, ry):
        for e in (1, -1):
            with k.at((0, 0, e * .006), 0 if e > 0 else PI): qd(k, TA, (0, -h, 0), (w, h * .24)); qd(k, c, (0, -h * .76, 0), (w, h * .54)); qd(k, TA, (0, -h * .22, 0), (w, h * .22)); n = max(3, round(w / .1)); u = w / n; [fl(k, TA2, [(-w / 2 + (i + .1) * u, y, .004), (-w / 2 + (i + .9) * u, y, .004), (-w / 2 + (i + .5) * u, y + h * .17, .004)]) for i in range(n) for y in (-h * .97, -h * .2)]
# ====================================================================== Dach und Haus
def umriss(L, B, rb, ns=4, ne=4):
    """Grundriss mit halbrunden Enden, First entlang x; von oben gegen den Uhrzeigersinn, Beginn vorn links"""
    a, b = max(.02, L / 2 - rb), B / 2; w = [i / ne * PI for i in range(1, ne)]
    return [(-a + 2 * a * i / ns, b) for i in range(ns + 1)] + [(a + math.sin(q) * rb, math.cos(q) * b) for q in w] + [(a - 2 * a * i / ns, -b) for i in range(ns + 1)] + [(-a - math.sin(q) * rb, -math.cos(q) * b) for q in w]
def blattdach(k, L, B, h, dh, ov=.14, rb=None, ns=4, ne=4, m=4, sattel=.12, c=None, band=None, dick=.075, ende=True, bauch=1.1, saum=TA, muscheln=True, horn=.16, first=True):
    """Palmblattdach über L × B, Wandoberkante h, Firsthöhe dh darüber, First entlang x und zu den Enden hin aufgebogen. Lagen mit gezackten Blattspitzen; band = Lagen in Spielerfarbe.
    ende=False: Giebel offen (Bootshaus), der First ragt über"""
    rb = min(L / 2 - .02, B * .46) if rb is None else rb; H = h + dh; band = (m - 1,) if band is None else band; E = umriss(L + 2 * ov, B + 2 * ov, rb + ov, ns, ne); N = len(E); a = max(.02, L / 2 - rb); c = c or (a + rb * .42 if ende else L / 2 + ov + .22)
    sw = ov / (B / 2 + ov); tw = sw ** (1 / bauch); y0 = (h + .05 - H * tw) / (1 - tw); R = [max(-c, min(c, x * c / a if abs(x) <= a + 1e-6 else math.copysign(c, x))) for x, _ in E]; Hr = [H + sattel * (r / c) ** 2 for r in R]
    if not ende: ex = L / 2 + ov; E = [(-ex + 2 * ex * i / ns, B / 2 + ov) for i in range(ns + 1)] + [(ex - 2 * ex * i / ns, -B / 2 - ov) for i in range(ns + 1)]; N = len(E); R = [x * c / ex for x, _ in E]; Hr = [H + sattel * (r / c) ** 2 for r in R]
    def P(i, t, o=0., u=0.):
        i %= N; (x, z), r = E[i], R[i]; s = max(0, t) ** bauch; l = math.hypot(x - r, z) or 1; return (x + (r - x) * s + (x - r) / l * o * .85 * (1 - t), y0 + (Hr[i] - y0) * t + o * (.45 + .55 * t) - u, z * (1 - s) + z / l * o * .85 * (1 - t))
    seg = [i for i in range(N) if ende or i % (ns + 1) != ns]
    for j in range(m):
        t0, t1 = j / m - (.03 if j else 0), (j + 1) / m; J = [k.R(-.012, .012) for _ in range(N)]; f = T if j in band else None; oa, ob = dick * (1.15 if j == 0 else 1), dick * .45
        for i in seg:
            i1 = (i + 1) % N; g = f or (PB, PB2, PB3)[(i * 2 + j + (k.R() < .35)) % 3]; A, B_, C_, D = P(i, t0 + J[i], oa), P(i1, t0 + J[i1], oa), P(i1, t1, ob), P(i, t1, ob); fl(k, g, [A, B_, C_] + ([D] if math.dist(C_, D) > 1e-3 else []))
            U, V_ = P(i, t0 + J[i]), P(i1, t0 + J[i1]); fl(k, tint(g, .7) if f is None else tint(TA, .8), [U, V_, B_, A], 'v'); M = tuple((p + q) / 2 for p, q in zip(A, B_)); q = saum if f is not None and saum else (PBG if j == 0 and i % 3 == 1 else g)
            [fl(k, q, [tuple(x0 + (x1 - x0) * w0 for x0, x1 in zip(A, B_)), tuple(x0 + (x1 - x0) * (w0 + w1) / 2 + d for x0, x1, d in zip(A, B_, ((M[0] - (R[i] + R[i1]) / 2) * .035, -.075, M[2] * .035))), tuple(x0 + (x1 - x0) * w1 for x0, x1 in zip(A, B_))]) for w0, w1 in ((0, .5), (.5, 1))]
        if not ende:
            for i, d in ((0, 0), (ns, 1), (ns + 1, 0), (2 * ns + 1, 1)): V = [P(i, t0), P(i, t0 + J[i], oa), P(i, t1, ob), P(i, t1)]; fl(k, PB2 if not f else T, V[::-1] if d == 0 else V)
            for i in seg: fl(k, PBD, [P(i + 1, t0), P(i, t0), P(i, t1), P(i + 1, t1)])
    if ende: [fl(k, PBD, [P(i + 1, 0), P(i, 0), P(i, 1)] + ([P(i + 1, 1)] if math.dist(P(i, 1), P(i + 1, 1)) > 1e-3 else [])) for i in seg]
    if first:
        Q = [(-c + 2 * c * i / 6, H + sattel * (i / 3 - 1) ** 2 + dick * .75, 0) for i in range(7)]; e = horn; schlauch(k, HO2, [(-c - e, Q[0][1] + e * .85, 0)] + Q + [(c + e, Q[0][1] + e * .85, 0)], [.018] + [.05] * 7 + [.018], 5, ende=True, anfang=True)
        if muscheln: n = max(3, round(2 * c / .2)); [perle(k, KO3, (x, H + sattel * (x / c) ** 2 + dick * .75 + .055, 0), .034) for x in [-c + 2 * c * (i + .5) / n for i in range(n)]]
    return H
def paepae(k, p, w, d, h=.14, ry=0, n=24, e=5., deck=KO2, stufe=None, rand=.09, C=(LA, LA2, LA3, LA, LA4)):
    """Plattform aus Lavasteinblöcken, oben Korallenkies; stufe = (x, Breite) einer Treppe vorn"""
    with k.at(p, ry):
        r = max(1, round(h / .13)); X = [ring(w / 2 - .02 * j, d / 2 - .02 * j, n, e) for j in range(r + 1)]
        for j in range(r):
            y0, y1 = h * j / r, h * (j + 1) / r; [fl(k, C[(i * 3 + j * 2 + (k.R() < .4)) % len(C)], [(X[j][i][0], y0, X[j][i][1]), (X[j][(i + 1) % n][0], y0, X[j][(i + 1) % n][1]), (X[j][(i + 1) % n][0], y1, X[j][(i + 1) % n][1]), (X[j][i][0], y1, X[j][i][1])]) for i in range(n)]
        A, B = X[-1], ring(w / 2 - rand - .02 * r, d / 2 - rand - .02 * r, n, e); [fl(k, C[(i + 1) % 3], [(A[i][0], h, A[i][1]), (A[(i + 1) % n][0], h, A[(i + 1) % n][1]), (B[(i + 1) % n][0], h, B[(i + 1) % n][1]), (B[i][0], h, B[i][1])]) for i in range(n)]; fl(k, deck, [(x, h, z) for x, z in B])
        if stufe: x, b = stufe; m = max(1, round(h / .1)); [bx(k, (LA3, LA2)[i % 2], (x, 0, d / 2 + .13 * (m - i) - .1), (b, h * (i + 1) / (m + 1), .15)) for i in range(m)]
def ring(rx, rz, n=22, e=2.8, dx=0., dz=0., w=0., ph=0.):
    """Abgerundetes Rechteck, vorn beginnend, von oben gegen den Uhrzeigersinn"""
    P = []
    for i in range(n): a = i / n * TAU; s, c = math.sin(a), math.cos(a); r = (abs(s) ** e + abs(c) ** e) ** (-1 / e) * (1 + w * math.sin(a * 3 + ph)); P.append((dx + s * r * rx, dz + c * r * rz))
    return P
def hebe(k, y, f):
    with k.at((0, y, 0)): f()
def rollmatte(k, a, b, r=.035, c=T): stange(k, c, a, b, r, 5, m=mt(c), anfang=True, ende=True)
def fale(k, p, L=1.8, B=1.1, h=.68, dh=.85, ry=0, plat=.12, wand=None, rollen=True, matte_=True, stufe=True, ns=4, ne=4, m=4, pfahl=0, wh=.6, rb=None, inhalt=True, **D):
    """Offenes Haus: Plattform, Pfosten rundum, Ringbalken, Blattdach. wand(i, x, z) = wahr: dort steht eine Mattenwand der Höhe wh·h; pfahl > 0: Boden auf Pfählen statt Plattform"""
    with k.at(p, ry):
        h = h + .09; rb = min(L / 2 - .02, B * .46) if rb is None else rb
        if pfahl:
            [stange(k, HO, (a * (L / 2 - .16), 0, b * (B / 2 - .1)), (a * (L / 2 - .16), pfahl, b * (B / 2 - .1)), .05, 6) for a in ((1, 0, -1) if L > 1.3 else (1, -1)) for b in (1, -1)]; [bx(k, HO2, (0, pfahl - .06, b * (B / 2 - .1)), (L - .1, .07, .07), ohne=()) for b in (1, -1)]; O = umriss(L + .1, B + .1, rb + .05, ns, ne); N = len(O); [fl(k, (HO3, HO)[i % 2], [(O[i][0], pfahl - .02, O[i][1]), (O[(i + 1) % N][0], pfahl - .02, O[(i + 1) % N][1]), (O[(i + 1) % N][0], pfahl + .035, O[(i + 1) % N][1]), (O[i][0], pfahl + .035, O[i][1])]) for i in range(N)]; fl(k, HO3, [(x, pfahl + .035, z) for x, z in O]); fl(k, HO2, [(x, pfahl - .02, z) for x, z in O[::-1]]); y = pfahl + .035
            leiter_(k, (0, 0, B / 2 + .34), (0, pfahl + .04, B / 2 + .06), .2)
        else: plat and paepae(k, (0, 0, 0), L + .34, B + .34, plat, 0, 22, stufe=(0, min(.7, L * .4)) if stufe else None); y = plat
        with k.at((0, y, 0)):
            O = umriss(L - .04, B - .04, rb - .02, ns, ne); N = len(O); fl(k, SI2, [(x, .014, z) for x, z in O]); matte_ and (qz(k, T, (0, .024, 0), (L * .5, B * .5)), [qz(k, TA, (q * L * .22, .03, 0), (.05, B * .5)) for q in (1, -1)])
            for i, (x, z) in enumerate(O):
                if i % 2 == 0 or ns + ne < 7 and i in (0, ns, ns + ne, 2 * ns + ne): stange(k, (HO, HO3)[i // 2 % 2], (x, 0, z), (x, h, z), .036, 5)
            [k.rod(HO2, (O[i][0], h - .02, O[i][1]), (O[(i + 2) % N][0], h - .02, O[(i + 2) % N][1]), .03, 4) for i in range(0, N, 2)]
            for i in range(N):
                (x0, z0), (x1, z1) = O[i], O[(i + 1) % N]; xm, zm = (x0 + x1) / 2, (z0 + z1) / 2; g = lambda f, x, z: (x * f, z * f)
                if wand and wand(i, xm, zm):
                    for f, s in ((1., 1), (.975, -1)):
                        q = lambda y, u, o=0.: (x0 * (f + o) + (x1 - x0) * (f + o) * u, y, z0 * (f + o) + (z1 - z0) * (f + o) * u); d = s * .007 / max(.3, math.hypot(xm, zm)) * 1.3; w = h * wh; fl(k, (SI, SI2, SI3)[i % 3], [q(.0, 0), q(0, 1), q(w, 1), q(w, 0)][::s])
                        if s > 0: [fl(k, TA2, [q(w * .62, u + .02, d), q(w * .62, u + .48, d), q(w * .92, u + .25, d)]) for u in (0, .5)]; fl(k, TA3, [q(.0, 0, d), q(0, 1, d), q(w * .1, 1, d), q(w * .1, 0, d)][::s])
                    k.rod(HO2, (x0, h * wh, z0), (x1, h * wh, z1), .018, 4)
                elif rollen and i % 2 == (0 if ns % 2 == 0 else 1) and abs(zm) > B * .3: d = .86; rollmatte(k, (x0 * d + xm * (1 - d), h - .1, z0 * 1.02), (x1 * d + xm * (1 - d), h - .1, z1 * 1.02), .036, T if (i // 2) % 2 == 0 else SI)
            for q in ((1, -1) if L > 1.25 else (1,)): x = q * L * .2; z = B / 2 - .11; stange(k, HO2, (x, h, z), (x, h - .17, z), .007, 3); lat(k, [(.035, -.15), (.056, -.11), (.05, -.03), (.02, 0)], 0xffd98a, 6, (x, h - .17, z), cap=HO2, m='g')      # Lampen aus Kerzennüssen, nachts hell
            if inhalt: korb(k, (L * .3, .014, -B * .2), .8, 0x9a6a3c, SI2); topf(k, (-L * .3, .014, -B * .24), .8, KOK, None, 2)
            return blattdach(k, L, B, h, dh, rb=rb, ns=ns, ne=ne, m=m, **D) + y
hinten = lambda i, x, z: z < -.05                                                  # Mattenwand nur hinten und an den Enden
def rundum(L): return lambda i, x, z: not (z > .1 and abs(x) < L * .24)            # rundum bis auf den Eingang
def schutzdach(k, p, L=1.2, B=.9, h=.66, ry=0, dh=.42, m=3, band=None, ov=.13, sattel=.09):
    """Offenes Satteldach auf Pfosten mit überragendem First (Kanudach, Kochhütte)"""
    with k.at(p, ry): [stange(k, HO, (a * (L / 2 - .06), 0, b * (B / 2 - .04)), (a * (L / 2 - .06), h, b * (B / 2 - .04)), .036, 5) for a in (1, -1) for b in (1, -1)]; [bx(k, HO2, (0, h - .03, b * (B / 2 - .04)), (L, .05, .05), ohne=()) for b in (1, -1)]; blattdach(k, L, B, h, dh, ov, .05, 3, 2, m, sattel, ende=False, band=band, muscheln=False, horn=.1, dick=.06)
def leiter_(k, a, b, w=.2):
    a, b = V3(a), V3(b); [stange(k, HO3, a + V3((q * w / 2, 0, 0)), b + V3((q * w / 2, .1, 0)), .018, 4, ende=True) for q in (1, -1)]; n = max(3, round((b - a).length / .14)); [k.rod(HO3, tuple(a.lerp(b, (i + .5) / n) + V3((-w / 2, 0, 0))), tuple(a.lerp(b, (i + .5) / n) + V3((w / 2, 0, 0))), .013, 3) for i in range(n)]
# ====================================================================== Boden und Pflanzen
def insel(k, w, d, gras=((-.36, -.34, .3, .26), (.38, .3, .24, .3), (.36, -.38, .24, .2), (-.38, .36, .22, .2))):
    """Heller Sandboden mit Grasflecken; gras = (x, z, Breite, Tiefe) als Anteil"""
    bod(k, w, d, SAND)
    drin = lambda q, r: abs(q) < w * .44 and abs(r) < d * .44 and abs(q) / w + abs(r) / d < .78
    for i, (x, z, a, b) in enumerate(gras):
        P = []
        for q, r in ring(a * w / 2 * 1.1, b * d / 2 * 1.1, 11, 2.4, x * w, z * d, .06, i * 1.3): t = next((t / 20 for t in range(20, 3, -1) if drin(x * w + (q - x * w) * t / 20, z * d + (r - z * d) * t / 20)), .15); P.append((x * w + (q - x * w) * t, .05, z * d + (r - z * d) * t))      # nicht über die abgeschrägten Ecken des Bodens
        fl(k, (WIE, WIE2)[i % 2], P)
def platz(k, p, w, d, c=SAND2, y=.056): fl(k, c, [(x, y, z) for x, z in ring(w / 2, d / 2, 14, 3., p[0], p[2], .02, 1.)])
def blatt_(k, c, B, ri, r, h, l=.1, n=2, fall=.3):
    """Überhängender Palmwedel, in der Mitte geknickt, mit gezacktem Rand"""
    x, z = math.sin(ri), math.cos(ri); bx_, by, bz = B; g = lambda t, w: (bx_ + x * r * t - z * w, by + h * math.sin(min(1, t * 1.15) * 2.0) - fall * t ** 2.4 - abs(w) * .55, bz + z * r * t + x * w)
    S = [(.02, .0), (.3, l * .9), (.6, l), (.84, l * .62), (1., 0)]; V = []
    for t, w in S: V += [g(t, -w), g(t, 0), g(t, w)]
    F = []
    for i in range(4): F += [(3 * i, 3 * i + 1, 3 * i + 4, 3 * i + 3), (3 * i + 1, 3 * i + 2, 3 * i + 5, 3 * i + 4)]
    F[0], F[1] = (0, 4, 3), (0, 5, 4); F[6], F[7] = (9, 10, 13), (10, 11, 13); k.add(V, F + [f[::-1] for f in F], c, jit=.05)
def palme(k, p, s=1., ry=0, h=1.45, neig=.34, n=8, nuss=True):
    """Kokospalme: schlanker gebogener Stamm, volle Krone, Nüsse"""
    with k.at(p, ry, s):
        P = [(0, -.02, 0), (neig * .12, h * .3, 0), (neig * .42, h * .66, 0), (neig, h, 0)]; schlauch(k, [0xa88a66, 0x9b7d5a, 0xa88a66], P, [.09, .06, .052, .05], 6); q = P[-1]
        for i in range(n): blatt_(k, (FA, FA2, FA3)[i % 3], q, i / n * TAU + .3 * (i % 2), .6 + .08 * (i % 3), (.17, .05)[i % 2], .1, 2, (.2, .32)[i % 2])
        nuss and [perle(k, (0x7a9a40, KOK, 0x9a7a3c)[i], (q[0] + math.sin(a) * .075, q[1] - .05, q[2] + math.cos(a) * .075), .046) for i, a in enumerate((.3, 2.5, 4.4))]
def banane(k, p, s=1., ry=0, frucht=True):
    """Bananenstaude: breite helle Blätter, Fruchtstand"""
    with k.at(p, ry, s):
        stange(k, 0x9fae62, (0, 0, 0), (.02, .5, 0), .06, 6, .7); [blatt_(k, (BAN, FA2, 0x7fbc52)[i % 3], (.02, .48, 0), i / 6 * TAU, .5, .42 if i % 2 else .3, .085, 2, .1) for i in range(6)]
        frucht and (stange(k, 0x7a9a40, (.02, .5, .02), (.1, .3, .16), .014, 4), [perle(k, BL3, (.1 + math.sin(a) * .03, .3 - y, .16 + math.cos(a) * .03), .032) for a, y in ((0, 0), (2.1, .03), (4.2, .05), (1, .08))])
def taro(k, p, s=1., n=5):
    with k.at(p, k.R(0, 6), s):
        for i in range(n): a = i / n * TAU; x, z = math.sin(a), math.cos(a); r = .13 + .03 * (i % 2); h = .2 + .05 * (i % 2); two_(k, (FA, FA2, BAN)[i % 3], [(x * r - x * .07, h + .03, z * r - z * .07), (x * r - z * .08, h, z * r + x * .08), (x * (r + .13), h - .06, z * (r + .13)), (x * r + z * .08, h, z * r - x * .08)]); k.rod(0xa9c070, (0, 0, 0), (x * r, h, z * r), .009, 3)
def feld(k, p, nx=3, nz=2, ry=0, d=.3):
    """Tarobeet: dunkle Erde mit Steinkante"""
    with k.at(p, ry): bx(k, ERD2, (0, .03, 0), (nx * d + .06, .05, nz * d + .06)); [bx(k, (LA2, LA3)[i % 2], (x, .03, z), (a, .08, b)) for i, (x, z, a, b) in enumerate(((0, nz * d / 2 + .05, nx * d + .18, .08), (0, -nz * d / 2 - .05, nx * d + .18, .08), (nx * d / 2 + .05, 0, .08, nz * d), (-nx * d / 2 - .05, 0, .08, nz * d)))]; [taro(k, ((i - (nx - 1) / 2) * d, .07, (j - (nz - 1) / 2) * d), .8, 4) for i in range(nx) for j in range(nz)]
def hibiskus(k, p, s=1., c=BL):
    with k.at(p, k.R(0, 6), s): k.blob(FA, (0, .15, 0), (.2, .17, .19), 0, .12); k.blob(FA2, (.09, .23, .05), (.12, .1, .12), 0, .1); [perle(k, (c, BL2, c)[i % 3], (math.sin(a) * r, y, math.cos(a) * r), .034) for i, (a, r, y) in enumerate(((0, .19, .2), (1.3, .2, .27), (2.5, .19, .18), (3.8, .18, .24), (5, .2, .16), (.6, .08, .34)))]
def steine(k, P, C=(LA, LA2, LA3)): [k.rock(C[i % len(C)], (x, r * .4, z), r, 9) for i, (x, z, r) in enumerate(P)]
def huhn(k, p, ry=0, s=1., c=0xc8743a):
    with k.at(p, ry, s): k.blob(c, (0, .09, 0), (.05, .05, .075), 0, .02); k.rod(c, (0, .11, .05), (0, .18, .075), .024, 4, .8); two_(k, 0x33483c, [(0, .1, -.05), (0, .2, -.12), (0, .13, -.15)]); perle(k, 0xd8382c, (0, .205, .08), .015); [k.rod(BL3, (q * .02, 0, 0), (q * .02, .05, 0), .007, 3) for q in (1, -1)]
# ====================================================================== Figuren und Beiwerk
def lt(k, p, ry=0, c=T, art='mann', s=1., haut=HAUT):
    """Zierfigur: mann, frau (langes Haar, Blüte), krieger (Paddelkeule, Umhang); Wickeltuch aus Tapa, Blattkranz"""
    with k.at(p, ry, s):
        lat(k, [(.09, 0), (.07, .17)], TA, 7, cap=False); [fl(k, TA2, [(math.sin(a - .2) * .0905, .012, math.cos(a - .2) * .0905), (math.sin(a + .2) * .0905, .012, math.cos(a + .2) * .0905), (math.sin(a) * .08, .1, math.cos(a) * .08)]) for a in (0, 1.05, 2.1, 3.14, 4.2, 5.25)]; lat(k, [(.078, .15), (.088, .24), (.055, .345)], c, 7, m=mt(c)); k.ball(haut, (0, .4, .004), .055, 0); k.ball(DU, (0, .42, -.014), (.056, .046, .05), 0); lat(k, [(.056, .425), (.07, .44), (.056, .458)], FA2, 7, (0, 0, -.002), cap=False)
        if art == 'frau': lat(k, [(.03, .28), (.052, .42)], DU, 5, (0, 0, -.035), cap=False); perle(k, BL, (.05, .45, .03), .022)
        else: perle(k, BL2, (0, .45, .062), .014)
        if art == 'krieger': keule(k, (.115, .12, .06), .42); two_(k, T, [(-.07, .34, -.055), (.07, .34, -.055), (.105, .08, -.11), (-.105, .08, -.11)])
def keule(k, p, L=.5, s=1., rx=0, c=HO2):
    """Flache Paddelkeule, aufrecht"""
    with k.at(p, 0, s, rx): stange(k, c, (0, -.08, 0), (0, L * .5, 0), .012, 4); two_(k, c, [(-.012, L * .4, 0), (.012, L * .4, 0), (.042, L * .72, 0), (.034, L, 0), (-.034, L, 0), (-.042, L * .72, 0)]); two_(k, KO, [(-.03, L * .8, .003), (.03, L * .8, .003), (0, L * .93, .003)])
def krebssegel(k, p, s=1., ry=0, w=1., nt=4, nu=4, C=None, holz=HO, b=.1, r=.016, rx=0):
    """Krebsscherensegel: zwei gebogene Spieren laufen unten spitz zusammen, die Oberkante ist tief ausgeschnitten; Höhe 1. C = Farbe je Querstreifen"""
    A = lambda t: (-.3 * w * t ** 1.5 - .05 * math.sin(PI * t), t); B = lambda t: (w * (.62 * t ** .75 + .06 * math.sin(PI * t)), .92 * t); C = C or (T, T, TA, T)
    def S(t, u): q = t * (1 - .42 * math.sin(PI * u)); (x0, y0), (x1, y1) = A(q), B(q); return (x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, b * math.sin(PI * u) * t)
    with k.at(p, ry, s, rx):
        for i in range(nt):
            for j in range(nu): c = C[i % len(C)]; P = [S(i / nt, j / nu), S(i / nt, (j + 1) / nu), S((i + 1) / nt, (j + 1) / nu), S((i + 1) / nt, j / nu)]; two_(k, c, P[1:] if i == 0 else P, .02)
            if C[i % len(C)] == TA and i: [k.add([(x, y, z + e * .008) for x, y, z in (S((i + .1) / nt, (j + .1) / nu), S((i + .1) / nt, (j + .9) / nu), S((i + .85) / nt, (j + .5) / nu))][::e], [(0, 1, 2)], TA2, jit=0) for j in range(nu) for e in (1, -1)]
        for f in (A, B): schlauch(k, holz, [(*f(t), 0) for t in (-.0, .25, .5, .75, 1.04)], [r, r, r, r, r * .6], 4, ende=True)
def fahne(k, p, h=1.5, s=.5, d=None):
    """Mast mit einem kleinen Krebsscherensegel in Spielerfarbe, oben Blattbüschel"""
    x, y, z = p; d = d or (-1 if x > .9 else 1); stange(k, HO, p, (x, y + h, z), .026, 5); krebssegel(k, (x + d * .03, y + h - s * 1.04, z + .03), s, 0 if d > 0 else PI, 1., 3, 3, (T, T, T), HO2, .06, .02); [blatt_(k, (FA2, BL3, FA)[i], (x, y + h, z), i * 2.1 + .4, .17, .14, .025, 2, .02) for i in range(3)]
def fackel(k, p, h=.62): x, y, z = p; stange(k, HO3, p, (x, y + h, z), .02, 5); lat(k, [(.022, 0), (.055, .1), (.04, .12)], SI2, 6, (x, y + h - .05, z), cap=DU); k.ball(0xffa040, (x, y + h + .11, z), (.036, .06, .036), 0, .1, m='g')
def paddelpfosten(k, p, h=1.2, s=1., ry=0, rz=0.):
    """Großes Steuerpaddel, aufrecht in den Boden gestellt: Blatt oben mit Zickzack und Feld in Spielerfarbe"""
    with k.at(p, ry, s, 0, rz):
        stange(k, HO, (0, 0, 0), (0, h * .62, 0), .034, 6); O = [(-.03, h * .5), (.03, h * .5), (.12, h * .68), (.125, h * .88), (.05, h), (-.05, h), (-.125, h * .88), (-.12, h * .68)]; k.add([(x, y, .02) for x, y in O] + [(x, y, -.02) for x, y in O], [tuple(range(8)), tuple(range(15, 7, -1))] + [(i, 8 + i, 8 + (i + 1) % 8, (i + 1) % 8) for i in range(8)], HO2, jit=.03)
        for e in (1, -1):
            with k.at((0, 0, e * .024), 0 if e > 0 else PI): fl(k, T, [(-.095, h * .7, 0), (.095, h * .7, 0), (.1, h * .87, 0), (-.1, h * .87, 0)]); [fl(k, TA, [(x - .03, h * .71, .004), (x + .03, h * .71, .004), (x, h * .8, .004)]) for x in (-.062, 0, .062)]
def matte(k, p, w=.7, d=.45, ry=0, c=T, c2=SI3):
    """Geflochtene Matte auf dem Boden"""
    with k.at(p, ry): bx(k, c2, (0, .045, 0), (w, .024, d)); qz(k, c, (0, .076, 0), (w * .8, d * .62)); [qz(k, TA2, (x, .081, 0), (.035, d * .62)) for x in (-w * .22, w * .22)]
def nussberg(k, p, s=1., C=(0x8aa648, KOK, 0x9a7a3c)):
    """Haufen Kokosnüsse"""
    with k.at(p, k.R(0, 6), s): [k.ball(C[i % 3], (x, y, z), .06, 0) for i, (x, y, z) in enumerate(((.07, .05, .04), (-.07, .05, .05), (0, .05, -.075), (.13, .05, -.06), (0, .14, .0), (-.12, .05, -.05)))]
def erdofen(k, p, s=1.):
    """Erdofen: heiße Steine unter Bananenblättern, Dampf"""
    with k.at(p, k.R(0, 6), s): [k.rock((LA2, LA3, LA)[i % 3], (math.sin(a) * .24, .05, math.cos(a) * .24), .075, 7) for i, a in enumerate([j * TAU / 7 for j in range(7)])]; lat(k, [(.21, .03), (.15, .11), (0, .14)], [EMBER, FA3], 7, cap=False); [blatt_(k, (BAN, FA2)[i % 2], (0, .13, 0), i * 1.57, .22, .02, .07, 2, .08) for i in range(4)]
    x, y, z = p; k.mark('smoke', (x, y + .25, z)); k.mark('fire', (x, y + .1, z))
def tapagestell(k, p, ry=0, w=.9, h=.72, n=2):
    """Gestell, an dem frische Tapabahnen trocknen"""
    with k.at(p, ry): [stange(k, HO, (q * w / 2, 0, 0), (q * w / 2, h + .06, 0), .028, 5, ende=True) for q in (1, -1)]; stange(k, HO3, (-w / 2 - .07, h, 0), (w / 2 + .07, h, 0), .018, 4, anfang=True, ende=True); [tapa(k, (-w / 2 + w * (i + .5) / n, h - .01, .02), w / n * .84, h * .8, 0, (T, TA3)[i % 2]) for i in range(n)]
def fischgestell(k, p, ry=0, w=.9, h=.62):
    with k.at(p, ry): [stange(k, HO, (q * w / 2, 0, 0), (q * w / 2, h + .05, 0), .026, 5, ende=True) for q in (1, -1)]; [stange(k, HO3, (-w / 2 - .05, y, 0), (w / 2 + .05, y, 0), .016, 4, anfang=True, ende=True) for y in (h, h * .55)]; [two_(k, (0xe88a5a, 0x8fc0c8, 0xf0c45a)[i % 3], [(x, y, .02), (x - .045, y - .1, .02), (x - .012, y - .18, .02), (x - .04, y - .24, .02), (x + .04, y - .24, .02), (x + .012, y - .18, .02), (x + .045, y - .1, .02)]) for y in (h, h * .55) for i, x in enumerate([-w / 2 + .12 + j * (w - .24) / 5 for j in range(6)]) if not (y < h and i % 2)]
def keulengestell(k, p, ry=0, w=.8, n=5):
    """Gestell mit Paddelkeulen und Speeren"""
    with k.at(p, ry):
        [stange(k, HO2, (q * w / 2, 0, 0), (q * w / 2, .46, 0), .03, 5, ende=True) for q in (1, -1)]; stange(k, HO3, (-w / 2 - .05, .4, 0), (w / 2 + .05, .4, 0), .022, 5, anfang=True, ende=True)
        for i in range(n):
            x = -w / 2 + w * (i + .5) / n
            if i % 2: stange(k, HO3, (x, 0, .15), (x, .82, -.08), .012, 4, ende=True); [k.cone(HO2, (x, .82 - .08 * j, -.08 + .022 * j), .026, .09, 4, (-.27, 0, 0)) for j in range(2)]
            else: keule(k, (x, .1, .1), .56, 1.15, -.24)
def brett(k, p, h=.85, c=T, rz=0., ry=0, rx=-.12, w=.13):
    """Wellenbrett aus leichtem Holz, aufrecht angelehnt"""
    with k.at(p, ry, 1, rx, rz):
        O = [(-.05, 0), (.05, 0), (w * .85, h * .22), (w, h * .6), (w * .7, h * .88), (0, h), (-w * .7, h * .88), (-w, h * .6), (-w * .85, h * .22)]; n = 9; k.add([(x, y, .018) for x, y in O] + [(x, y, -.018) for x, y in O], [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], c, mt(c), jit=.03); fl(k, TA if c == T else HO2, [(-.018, h * .08, .022), (.018, h * .08, .022), (.018, h * .9, .022), (-.018, h * .9, .022)]); [fl(k, TA2 if c != T else TA, [(q * w * .85 - q * .0, h * .5, .022), (q * w * .2, h * .56, .022), (q * w * .85, h * .62, .022)][::q]) for q in (1, -1)]
def trommel(k, p, s=1.):
    """Hohe Standtrommel aus Kokosholz"""
    lat(k, [(.1, 0), (.085, .12), (.12, .2), (.13, .42)], [HO2, HO2, HO], 8, p, cap=TA, s=s); lat(k, [(.134, .34), (.134, .41)], T, 8, p, cap=False, s=s)
def kanu(k, p, ry=0, s=1., rand=T, ausleger=1, last=True, segel=False, n=7):
    """Auslegerkanu: schlanker Rumpf mit hochgezogenen Steven, Bordrand in Spielerfarbe, Schwimmer an zwei Bogenstangen (ausleger = Seite ±1)"""
    with k.at(p, ry, s):
        S = [(-1.02, .012, .2), (-.8, .08, .09), (-.42, .13, .02), (.05, .14, 0), (.5, .115, .03), (.82, .065, .1), (1.04, .012, .23)]; n = 7
        for q in (1, -1):
            for w0, y0, w1, y1, c in ((.0, -.12, .8, .02, HO2), (.8, .02, 1., .12, HO)): V = [(q * w * w0, y0 + y, z) for z, w, y in S] + [(q * w * w1, y1 + y, z) for z, w, y in S]; F = [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)]; k.add(V, F + [f[::-1] for f in F], c, jit=.04)
            schlauch(k, rand, [(q * w * 1.02, .13 + y, z) for z, w, y in S], [.02] * 7, 4, mt(rand), ende=True)
        fl(k, HO3, [(w * .7, .02 + y, z) for z, w, y in S[::-1]] + [(-w * .7, .02 + y, z) for z, w, y in S]); [bx(k, HO3, (0, .09, z), (.24, .025, .07), ohne=()) for z in (-.3, .45)]
        if ausleger:
            e = ausleger * .44; schlauch(k, HO3, [(e, -.0, -.62), (e, -.05, -.4), (e, -.05, .4), (e, .06, .66)], [.02, .045, .045, .014], 5, anfang=True, ende=True); [schlauch(k, HO, [(-ausleger * .16, .15, z), (ausleger * .2, .2, z), (e * .95, .12, z), (e, -.03, z)], [.018] * 4, 4) for z in (-.25, .3)]
        last and korb(k, (0, .03, -.55), .7, 0x8aa648, SI2); segel and (stange(k, HO, (0, 0, .2), (0, .95, .2), .022, 5), krebssegel(k, (0, .16, .32), 1.05, PI / 2 - .35, .8, 3, 3, (T, TA, T), HO2))
def rumpfbau(k, p, ry=0, s=1., L=1.7):
    """Kanurumpf in Arbeit auf Rollhölzern: aus dem Stamm gehauen, Plankenkante mit Kokosschnur genäht"""
    with k.at(p, ry, s):
        [lg(k, (x, 0, 0), .55, .05, PI / 2, HO2) for x in (-L * .28, L * .28)]; S = [(-1, .015, .2), (-.7, .1, .06), (-.25, .15, .01), (.25, .15, .01), (.7, .1, .06), (1, .015, .22)]; n = 6
        for q in (1, -1): V = [(x * L / 2, .1 + y, 0) for x, w, y in S] + [(x * L / 2, .2 + y, q * w * .8) for x, w, y in S] + [(x * L / 2, .33 + y, q * w) for x, w, y in S]; F = [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(2) for i in range(n - 1)]; k.add(V, F + [f[::-1] for f in F], HO3, jit=.05); [k.rod(ROPE, (x * L, .24, q * .145), (x * L, .32, q * .155), .012, 3) for x in (-.16, -.05, .06, .17)]
        fl(k, HO, [(x * L / 2, .215 + y, w * .7) for x, w, y in S] + [(x * L / 2, .215 + y, -w * .7) for x, w, y in S[::-1]])
def ziel(k, p, ry=0, art=0):
    """Schleuderziel: runde Matte an zwei Pfosten (0) oder Kokosnüsse auf Stangen (1)"""
    with k.at(p, ry):
        if art: [(stange(k, HO, (x, 0, 0), (x, h, 0), .026, 5), k.ball(c, (x, h + .05, 0), .07, 0)) for x, h, c in ((-.22, .42, KOK), (0, .62, 0x8aa648), (.22, .5, KOK))]
        else: [k.beam(HO, (q * .24, 0, 0), (q * .2, .78, -.03), .045, .045, 0) for q in (1, -1)]; k.beam(HO, (0, 0, -.34), (0, .5, -.06), .04, .04, 0); [lat(k, [(0, -.002), (r, 0), (r, .05 + i * .012)][i > 0:], c, 12, (0, .43, -.02), rx=PI / 2 - .12, cap=c) for i, (r, c) in enumerate(((.28, SI2), (.22, T), (.14, TA), (.07, TA2)))]
def sternkreis(k, p, r=.45, s=1.):
    """Sternenkompass: Kreis aus Korallensteinen, in der Mitte ein kleines Kanu"""
    with k.at(p, 0, s): fl(k, SAND2, [(math.sin(i / 14 * TAU) * r * .95, .064, math.cos(i / 14 * TAU) * r * .95) for i in range(14)]); [k.rock((KO, LA2)[i % 2 if i % 4 else 0], (math.sin(i / 16 * TAU) * r, .06, math.cos(i / 16 * TAU) * r), .06 if i % 4 else .085, 7) for i in range(16)]; [bx(k, TA3, (0, .064, 0), (.018, .006, r * 1.7), (0, a, 0)) for a in (0, PI / 2)]; kanu(k, (0, .12, 0), .5, .22, T, 1, False)
def sternkarte(k, p, ry=0, w=.6, h=.5, rx=-.25):
    """Stabkarte: Kokosrippen zeigen die Dünung, Muscheln die Inseln"""
    with k.at(p, ry, 1, rx): [k.rod(HO3, a, b, .014, 4) for a, b in (((-w / 2, 0, 0), (w / 2, 0, 0)), ((-w / 2, h, 0), (w / 2, h, 0)), ((-w / 2, 0, 0), (-w / 2, h, 0)), ((w / 2, 0, 0), (w / 2, h, 0)), ((-w / 2, 0, 0), (w / 2, h, 0)), ((-w / 2, h, 0), (w / 2, 0, 0)))]; [schlauch(k, HO, [(-w / 2, h * a, .01), (0, h * b, .01), (w / 2, h * a, .01)], [.01] * 3, 3) for a, b in ((.25, .42), (.75, .58))]; [perle(k, KO3, (x * w, y * h, .025), .03) for x, y in ((-.3, .3), (.05, .5), (.28, .74), (.3, .22), (-.18, .76), (.0, .1))]
def becken(k, p, r=.5, h=.16, n=11):
    """Süßwasserbecken im Lavafels"""
    x, y, z = p; P = [(math.sin(i / n * TAU) * (1 + .1 * math.sin(i * 2.3)), math.cos(i / n * TAU) * (1 + .1 * math.cos(i * 1.7))) for i in range(n)]
    with k.at(p, 0, r): S = lambda q, u: [(a * q, u / r, b * q) for a, b in P]; A, B, C_, D = S(1.2, 0), S(1.08, h), S(.9, h + .02), S(.84, h * .62); [k.add(U + V, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], c, jit=.12) for U, V, c in ((A, B, LA2), (B, C_, LA3), (C_, D, LA))]; fl(k, WAS, D); fl(k, WAS2, [(a * .5, h * .62 / r + .006, b * .5) for a, b in P])
# ====================================================================== Haupthallen
def paddeltor(k, p, w=1.1, h=1.55, ry=0, s=1.):
    """Eingang: zwei gekreuzte Steuerpaddel auf Lavasockeln, dazwischen eine Blütenkette"""
    with k.at(p, ry, s):
        for q in (1, -1): lat(k, [(.2, 0), (.17, .16)], LA2, 7, (q * w / 2, 0, 0), cap=KO2); paddelpfosten(k, (q * w / 2, .1, 0), h, 1.1, 0, q * .1)
        n = 9; P = [(-w * .42 + w * .84 * i / n, h * .72 - .2 * math.sin(i / n * PI), 0) for i in range(n + 1)]; k.tube(FA, P, .02, 4); [perle(k, (BL, BL2, BL3)[i % 3], (x, y - .02, .02), .034) for i, (x, y, z) in enumerate(P)]
def hall_0_67(k):                                                       # Lager am Strand: Haus des Aliʻi auf Lavastein, Schlafhaus, Kochdach mit Erdofen, Kanu, Tarobeet
    insel(k, 5.9, 5.9); platz(k, (.1, 0, 1.0), 3.2, 2.2); fale(k, (-.2, 0, -1.3), 2.7, 1.6, .76, 1.1, 0, .16, hinten, ns=5, sattel=.18)
    fale(k, (-2.0, 0, .75), 1.15, .85, .52, .66, PI / 2, .08, rundum(1.15), m=3, muscheln=False); schutzdach(k, (2.05, 0, .1), 1.2, .95, .66, PI / 2); erdofen(k, (2.05, 0, .1), .95); kanu(k, (.95, .16, 2.05), 1.25, 1.05); [lg(k, (x, 0, 2.05), .4, .04, PI / 2, HO2) for x in (.5, 1.4)]; feld(k, (-1.75, 0, 2.2), 4, 2, .1, .27); tapagestell(k, (.95, 0, .3), -.5, .85)
    palme(k, (-2.45, 0, -1.9), 1.2, 1.2); palme(k, (2.35, 0, -2.2), 1.1, 2.6); palme(k, (2.45, 0, 1.5), .85, -.5); banane(k, (1.75, 0, -1.3), .95); hibiskus(k, (-1.95, 0, -.35), 1.); hibiskus(k, (1.7, 0, -2.45), 1., BL3); steine(k, [(-2.6, -1.1, .16), (-2.5, -.9, .1), (2.65, -.9, .13)])
    lt(k, (.3, 0, .45), .4, T, 'krieger'); lt(k, (-.55, 0, .95), .9, TA3, 'frau', 1, HAUT3); lt(k, (.55, 0, 1.15), -1.6, T, 'frau', 1, HAUT2); huhn(k, (-.2, 0, 1.6), 1.2); huhn(k, (.05, 0, 1.75), -.6, .85, 0xf0e6d4); [fahne(k, (q * 1.35 - .2, 0, -.05), 1.75, .56) for q in (1, -1)]; k.mark('spots', (-.3, 0, 2.3), PI)
def hall_1_67(k):                                                       # Dorf: großes Haus auf zwei Steinstufen, zwei Seitenhäuser, Kanudach, Tapa an der Leine
    insel(k, 5.9, 5.9); platz(k, (0, 0, 1.4), 3.1, 2.2); paepae(k, (0, 0, -1.15), 3.9, 2.75, .16, 0, 28); [bx(k, LA3, (0, 0, .35 - i * .0), (1., .08, .2)) for i in range(1)]
    with k.at((0, .16, 0)): fale(k, (0, 0, -1.2), 3.0, 1.8, .86, 1.3, 0, .14, hinten, ns=6, ne=4, m=5, sattel=.24, band=(4, 1))
    fale(k, (-2.15, 0, 1.05), 1.35, .95, .56, .74, PI / 2, .1, rundum(1.35), m=3); fale(k, (2.15, 0, 1.0), 1.35, .95, .56, .74, -PI / 2, .1, hinten, m=3); erdofen(k, (1.2, 0, 2.35), .8); feld(k, (-1.55, 0, 2.45), 3, 1, 0, .28); tapagestell(k, (1.05, 0, .72), -.3, .8, .66)
    palme(k, (-2.5, 0, -2.2), 1.25, .9); palme(k, (2.4, 0, -2.35), 1.15, 2.2); palme(k, (2.5, 0, 2.4), .85, 2.9); banane(k, (-2.4, 0, -.45), .95); hibiskus(k, (2.35, 0, -.5), 1.1); hibiskus(k, (-1.35, 0, .55), .85, BL3); paddelpfosten(k, (-.85, 0, .6), 1.25); paddelpfosten(k, (.6, 0, .6), 1.25)
    lt(k, (.15, 0, 1.3), .2, T, 'krieger'); lt(k, (-.55, 0, 1.75), .8, TA3, 'frau', 1, HAUT3); lt(k, (.75, 0, 1.75), -1.3, T, 'mann', 1, HAUT4); lt(k, (-.6, .32, -.75), .6, T, 'frau', 1, HAUT2); huhn(k, (.1, 0, 2.2), 2.); [fahne(k, (q * 1.45, 0, .55), 2., .62) for q in (1, -1)]; k.mark('spots', (0, 0, 2.6), PI)
def hall_2_67(k):                                                       # Stadt: Festhaus mit Doppeldach auf drei Stufen aus Lavastein, zwei Flügelhäuser, Paddeltor, Steinmauer
    insel(k, 5.9, 5.9, ((-.4, .3, .16, .3), (.4, .3, .16, .3), (.42, -.42, .16, .14), (-.42, -.42, .16, .14))); platz(k, (0, 0, 1.65), 3.3, 2.0, KO2); [paepae(k, (0, y, z), w, d, .17, 0, 30) for y, z, w, d in ((0, -1.1, 5.2, 3.0), (.17, -1.2, 4.3, 2.55))]; [bx(k, (LA3, LA2)[i % 2], (0, 0, .62 - i * .13), (1.3 - i * .1, .085 * (i + 1), .15)) for i in range(4)]
    with k.at((0, .34, 0)):
        fale(k, (0, 0, -1.25), 3.0, 2.0, .95, .98, 0, .12, hinten, ns=6, ne=4, m=4, sattel=.0, band=(1,), first=False, muscheln=False, c=.62, bauch=1.)
        with k.at((0, .12, -1.25)): O = umriss(1.9, .9, .4, 4, 4); N = len(O); [two_(k, (T, TA)[i % 2], [(O[i][0], 1.62, O[i][1]), (O[(i + 1) % N][0], 1.62, O[(i + 1) % N][1]), (O[(i + 1) % N][0], 2.12, O[(i + 1) % N][1]), (O[i][0], 2.12, O[i][1])]) for i in range(N)]; blattdach(k, 1.9, .95, 2.05, .95, .2, None, 5, 4, 3, .26, horn=.22, band=(2,))
    [fale(k, (q * 2.05, .17, -.75), 1.55, .8, .62, .78, PI / 2, .08, (lambda i, x, z, q=q: z * q < 0), m=3, stufe=False, inhalt=False, sattel=.12) for q in (1, -1)]; paddeltor(k, (0, 0, 2.5), 1.15, 1.6)
    for q in (1, -1): mauerstueck(k, (q * .85, 2.5), (q * 2.35, 2.5), .3); mauerstueck(k, (q * 2.55, 2.35), (q * 2.55, 1.0), .3); palme(k, (q * 2.5, 0, -2.55), 1.05, 1.57 - q * .4); hibiskus(k, (q * 2.1, 0, 2.05), 1., (BL, BL3)[q > 0]); fackel(k, (q * .85, 0, .75), .8); trommel(k, (q * 1.45, .17, .1), .95)
    lt(k, (.3, 0, 1.45), .2, T, 'krieger'); lt(k, (-.4, 0, 1.75), .5, TA3, 'frau', 1, HAUT3); lt(k, (1.0, 0, 1.6), -1.0, T, 'frau', 1, HAUT4); lt(k, (-1.1, 0, 1.35), 1.1, SI3, 'mann', 1, HAUT2); [fahne(k, (q * 1.5, 0, 1.0), 2.3, .7) for q in (1, -1)]; k.mark('spots', (0, 0, 2.05), PI)
def mauerstueck(k, a, b, h=.3, w=.26, c=True):
    """Niedrige Mauer aus Lavastein, oben weiße Korallenplatten"""
    L = math.dist(a, b); m = max(1, round(L / .3)); ry = -math.atan2(b[1] - a[1], b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), ry):
        for i in range(m):
            x0, x1 = -L / 2 + L * i / m, -L / 2 + L * (i + 1) / m
            for e in (1, -1): [fl(k, (LA, LA2, LA3, LA4)[(i * 2 + j + (e > 0)) % 4], [(x0, h * j / 2, e * w / 2 * (1 - .06 * j)), (x1, h * j / 2, e * w / 2 * (1 - .06 * j)), (x1, h * (j + 1) / 2, e * w / 2 * (.94 - .06 * j)), (x0, h * (j + 1) / 2, e * w / 2 * (.94 - .06 * j))][::e]) for j in range(2)]
        [fl(k, LA2, [(e * L / 2, 0, w / 2), (e * L / 2, 0, -w / 2), (e * L / 2, h, -w / 2 * .88), (e * L / 2, h, w / 2 * .88)][::e]) for e in (1, -1)]; bx(k, KO if c else LA3, (0, h, 0), (L + .02, .05, w + .03))
# ====================================================================== Wohnhäuser
def fhome_67_0(k):                                                      # a: kleines Haus, Kochstelle
    insel(k, 2.9, 2.9); platz(k, (.1, 0, .75), 1.6, 1.0); fale(k, (-.15, 0, -.45), 1.55, 1.05, .54, .78, 0, .08, hinten, m=3, muscheln=False); erdofen(k, (.8, 0, .75), .75); palme(k, (1.05, 0, -.95), .85, 2.4); hibiskus(k, (-1.1, 0, .55), .75); korb(k, (-.5, .05, .75), .85, 0x8aa648, SI2); lt(k, (.3, 0, .95), 1.3, T, 'frau', 1, HAUT3); k.mark('spots', (.0, 0, 1.2), PI)
def fhome_67_0_b(k):                                                    # b: Fischerhaus mit Netz und kleinem Kanu
    insel(k, 2.9, 2.9); platz(k, (0, 0, .65), 1.9, 1.0); fale(k, (.25, 0, -.55), 1.35, 1.0, .52, .74, 0, .08, rundum(1.35), m=3, muscheln=False); netrack(k, (-.95, 0, -.25), PI / 2 - .3, .75, .62); kanu(k, (-.45, .14, .85), 1.35, .56, T, -1, False); fischgestell(k, (.95, 0, .72), -.5, .55, .46); palme(k, (-1.0, 0, -1.05), .8, .6); lt(k, (.3, 0, .6), -.8, T, 'mann', 1, HAUT2); k.mark('spots', (.4, 0, 1.2), PI)
def fhome_67_0_c(k):                                                    # c: zwei winzige Dächer, Tarobeet
    insel(k, 2.9, 2.9); platz(k, (.1, 0, .6), 1.6, .9); fale(k, (-.45, 0, -.5), 1.15, .95, .52, .78, .15, .08, hinten, m=3, ne=5, muscheln=False); schutzdach(k, (.85, 0, -.35), .75, .7, .5, PI / 2, .34, 2); topf(k, (.85, 0, -.35), 1., KOK, None, 2); feld(k, (.7, 0, .85), 3, 2, 0, .25); banane(k, (-1.15, 0, .35), .75); hibiskus(k, (.35, 0, -1.15), .75, BL3); huhn(k, (-.35, 0, .85), 1.); huhn(k, (-.2, 0, 1.05), 2.2, .8, 0xf0e6d4); lt(k, (-.05, 0, .55), .7, T, 'frau', 1, HAUT4); k.mark('spots', (-.2, 0, 1.2), PI)
def fhome_67_1(k):                                                      # a: Haus auf Lavaplattform mit Bananen
    insel(k, 2.95, 2.95); platz(k, (0, 0, .9), 1.9, .9); fale(k, (-.1, 0, -.4), 1.85, 1.2, .62, .95, 0, .14, hinten, m=4); tapagestell(k, (-.95, 0, .85), .4, .55, .56, 1); banane(k, (1.1, 0, .45), .8, 1.); palme(k, (1.15, 0, -1.15), .85, 2.9); hibiskus(k, (-1.2, 0, .3), .7); lt(k, (.2, 0, .95), .4, T, 'mann'); lt(k, (.55, 0, 1.15), -1.1, TA3, 'frau', 1, HAUT3); k.mark('spots', (0, 0, 1.25), PI)
def fhome_67_1_b(k):                                                    # b: Haus auf Pfählen, darunter Vorräte
    insel(k, 2.95, 2.95); platz(k, (.1, 0, .8), 1.8, 1.0); fale(k, (0, 0, -.45), 1.65, 1.15, .56, .85, 0, 0, rundum(1.65), pfahl=.42, m=4); nussberg(k, (-.45, .04, -.35), .85); korb(k, (.4, .04, -.3), .9, BL3, SI2); kanu(k, (.85, .13, .75), .7, .52, T, 1, False); hibiskus(k, (-1.15, 0, .35), .75, BL3); palme(k, (-1.1, 0, -1.15), .85, .4); lt(k, (-.55, 0, .8), 1., T, 'frau', 1, HAUT2); k.mark('spots', (-.1, 0, 1.25), PI)
def fhome_67_1_c(k):                                                    # c: Haus der Tapamacherin
    insel(k, 2.95, 2.95); platz(k, (.1, 0, .75), 2.0, 1.1); fale(k, (.25, 0, -.5), 1.6, 1.15, .6, .92, 0, .12, hinten, m=4, ne=5); tapagestell(k, (-.95, 0, -.1), PI / 2 - .3, .95, .7); lg(k, (-.15, 0, .85), .7, .07, .2, HO); fl(k, TA, [(-.5, .15, .98), (.1, .15, .86), (.06, .15, .72), (-.54, .15, .84)]); taro(k, (1.15, 0, .3), .9); banane(k, (1.15, 0, -.9), .75); hibiskus(k, (-1.15, 0, -1.1), .8); lt(k, (-.2, 0, 1.12), PI + .2, T, 'frau', 1, HAUT3); lt(k, (.65, 0, .85), .3, TA3, 'mann', 1, HAUT4); k.mark('spots', (.3, 0, 1.25), PI)
def fhome_67_2(k):                                                      # a: großes Haus auf zwei Stufen, Steinmauer
    insel(k, 2.95, 2.95); platz(k, (0, 0, .95), 1.8, .8, KO2); paepae(k, (0, 0, -.35), 2.55, 1.95, .12, 0, 24)
    with k.at((0, .12, 0)): fale(k, (0, 0, -.38), 2.0, 1.35, .72, 1.12, 0, .1, hinten, ns=5, m=4, sattel=.18, band=(3, 1))
    [mauerstueck(k, (q * .5, 1.3), (q * 1.28, 1.3), .2, .18) for q in (1, -1)]; [hibiskus(k, (q * 1.15, 0, .95), .65, (BL, BL3)[q > 0]) for q in (1, -1)]; [fackel(k, (q * .5, 0, .92), .5) for q in (1, -1)]; lt(k, (.2, 0, .95), .2, T, 'krieger', 1, HAUT2); k.mark('spots', (0, 0, 1.2), PI)
def fhome_67_2_b(k):                                                    # b: Haus und Vorratshaus auf Pfählen
    insel(k, 2.95, 2.95); platz(k, (.1, 0, .8), 1.9, 1.0); fale(k, (.3, 0, -.45), 1.75, 1.3, .7, 1.08, 0, .16, hinten, ns=4, m=4, band=(3, 1)); fale(k, (-1.0, 0, .55), .72, .6, .34, .52, PI / 2, 0, rundum(.7), pfahl=.4, m=3, ns=3, ne=4, rollen=False, matte_=False, muscheln=False, inhalt=False, wh=.9); matte(k, (.35, 0, .95), .7, .42); trommel(k, (1.1, 0, .7), .8); palme(k, (-1.05, 0, -1.0), .9, .7); lt(k, (.3, .04, 1.0), PI, T, 'frau', 1, HAUT3); lt(k, (.85, 0, 1.05), -.9, TA3, 'mann', 1, HAUT4); k.mark('spots', (-.15, 0, 1.25), PI)
def fhome_67_2_c(k):                                                    # c: Doppelhaus, zwei Dächer hintereinander versetzt
    insel(k, 2.95, 2.95); platz(k, (.1, 0, .95), 1.9, .8); paepae(k, (0, 0, -.35), 2.6, 1.9, .12, 0, 24); 
    with k.at((0, .12, 0)): fale(k, (-.55, 0, -.45), 1.35, 1.1, .7, 1.05, PI / 2, .085, (lambda i, x, z: z < 0), m=4, stufe=False, band=(3, 1)); fale(k, (.62, 0, -.3), 1.0, .95, .56, .8, PI / 2, .06, (lambda i, x, z: z > .05), m=3, stufe=False, inhalt=False, muscheln=False)
    [bx(k, LA3, (0, 0, .68), (.6, .06, .16))]; erdofen(k, (-.9, 0, .95), .6); feld(k, (.85, 0, 1.0), 3, 1, 0, .24); hibiskus(k, (1.25, 0, .55), .6); fackel(k, (0, 0, .85), .55); lt(k, (.1, 0, 1.15), -.6, T, 'mann', 1, HAUT2); k.mark('spots', (.15, 0, 1.28), PI)
# ====================================================================== eigenes Gebäude: Kanuhaus
def doppelkanu(k, p, ry=0, s=1., L=4.3, gestell=True):
    """Doppelrumpfkanu auf Rollen: zwei gleich lange Rümpfe mit hohen Steven, Deck mit kleiner Hütte, Bordrand in Spielerfarbe"""
    with k.at(p, ry, s):
        n = 9; Z = [(-1., .01, .42), (-.86, .075, .2), (-.6, .125, .06), (-.3, .145, .01), (0, .15, 0), (.3, .145, .01), (.6, .125, .06), (.86, .07, .22), (1., .01, .46)]
        for x0 in (.42, -.42):
            for q in (1, -1): V = [(x0, .02 + y, z * L / 2) for z, w, y in Z] + [(x0 + q * w * .85, .16 + y, z * L / 2) for z, w, y in Z] + [(x0 + q * w, .36 + y, z * L / 2) for z, w, y in Z]; F = [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(2) for i in range(n - 1)]; k.add(V, F + [f[::-1] for f in F], HO, jit=.05); schlauch(k, T, [(x0 + q * w, .37 + y, z * L / 2) for z, w, y in Z], [.026] * n, 4, 't', ende=True, anfang=True); [fl(k, KO, [(x0 + q * (Z[i][1] + .006), .28 + Z[i][2], Z[i][0] * L / 2 - .05), (x0 + q * (Z[i][1] + .006), .28 + Z[i][2], Z[i][0] * L / 2 + .05), (x0 + q * (Z[i][1] + .004), .2 + Z[i][2], Z[i][0] * L / 2)][::q]) for i in range(2, 7)]
            fl(k, HO3, [(x0 + w * .8, .24 + y, z * L / 2) for z, w, y in Z[::-1]] + [(x0 - w * .8, .24 + y, z * L / 2) for z, w, y in Z])
        [bx(k, HO2, (0, .4, z), (1.3, .05, .07), ohne=()) for z in (-.95, -.3, .35, 1.0)]; [bx(k, (HO3, HO)[i % 2], (-.36 + i * .12, .45, .02), (.11, .03, 2.1), ohne=()) for i in range(7)]
        with k.at((0, .48, -.45)): [bx(k, SI, (0, 0, e * .26), (.5, .3, .02), ohne=(0,)) for e in (1, -1)]; bx(k, SI2, (-.25, 0, 0), (.02, .3, .52)); [fl(k, T if i % 2 else SI3, [(-math.cos(i / 4 * PI) * .31, .28 + math.sin(i / 4 * PI) * .16, .33), (-math.cos((i + 1) / 4 * PI) * .31, .28 + math.sin((i + 1) / 4 * PI) * .16, .33), (-math.cos((i + 1) / 4 * PI) * .31, .28 + math.sin((i + 1) / 4 * PI) * .16, -.33), (-math.cos(i / 4 * PI) * .31, .28 + math.sin(i / 4 * PI) * .16, -.33)][::-1]) for i in range(4)]; [fl(k, SI2, [(-math.cos(i / 4 * PI) * .3, .28 + math.sin(i / 4 * PI) * .15, e * .285) for i in range(5)][::-e]) for e in (1, -1)]
        gestell and [(lg(k, (0, -.08, z), 1.4, .055, 0, HO2)) for z in (-1.0, -.35, .35, 1.0)]
def segelrolle(k, p, L=1.5, ry=0):
    """Zusammengerolltes Krebsscherensegel auf zwei Böcken"""
    with k.at(p, ry): [(k.beam(HO2, (x - .1, 0, 0), (x + .05, .36, 0), .035, .035, 0), k.beam(HO2, (x + .1, 0, 0), (x - .05, .36, 0), .035, .035, 0)) for x in (-L * .32, L * .32)]; schlauch(k, [TA, T, TA, T, TA], [(-L / 2, .38, 0), (-L * .3, .37, 0), (-L * .1, .37, 0), (L * .1, .37, 0), (L * .3, .37, 0), (L / 2, .4, 0)], [.05, .08, .09, .09, .075, .035], 7, anfang=True, ende=True); stange(k, HO, (-L * .56, .42, .05), (L * .6, .46, .05), .018, 4, anfang=True, ende=True)
def paddelgestell(k, p, ry=0, w=.9, n=5):
    with k.at(p, ry):
        [stange(k, HO, (q * w / 2, 0, 0), (q * w / 2, .5, 0), .03, 5, ende=True) for q in (1, -1)]; stange(k, HO3, (-w / 2 - .05, .44, 0), (w / 2 + .05, .44, 0), .02, 5, anfang=True, ende=True)
        for i in range(n): x = -w / 2 + w * (i + .5) / n; stange(k, HO3, (x, 0, .16), (x, .55, -.02), .012, 4); two_(k, (T, HO2, T)[i % 3], [(x - .015, .5, .0), (x + .015, .5, .0), (x + .055, .64, -.045), (x + .035, .8, -.1), (x - .035, .8, -.1), (x - .055, .64, -.045)])
def uniq_67(k):                                                         # Kanuhaus: langes offenes Dach auf hohen Pfosten über einem Doppelrumpfkanu, Steven vorn und hinten frei
    insel(k, 4.45, 4.45, ((-.42, -.36, .16, .3), (.42, .36, .16, .24), (.42, -.38, .16, .24), (-.42, .4, .16, .18))); paepae(k, (0, 0, -.05), 2.55, 3.75, .1, 0, 26, 7, KO2, C=(LA, LA2, LA3, LA, LA4)); doppelkanu(k, (0, .26, 0), 0, 1., 4.35)
    with k.at((0, .1, -.05), PI / 2):
        L, B, h = 2.75, 1.9, 1.42; [(stange(k, HO, (x, 0, e * (B / 2 - .04)), (x, h, e * (B / 2 - .1)), .06, 6), lat(k, [(.1, 0), (.08, .09)], LA3, 6, (x, 0, e * (B / 2 - .04))), lat(k, [(.066, .55), (.066, .72)], T, 6, (x, 0, e * (B / 2 - .06)), cap=False), lat(k, [(.07, .72), (.07, .76)], TA, 6, (x, 0, e * (B / 2 - .065)), cap=False)) for x in (-1.25, -.42, .42, 1.25) for e in (1, -1)]; [bx(k, HO2, (0, h - .05, e * (B / 2 - .1)), (L + .1, .08, .08), ohne=()) for e in (1, -1)]; [bx(k, HO2, (x, h - .02, 0), (.07, .07, B - .1), ohne=()) for x in (-1.25, -.42, .42, 1.25)]
        blattdach(k, L, B, h, 1.4, .16, .05, 7, 2, 6, .28, c=1.72, ende=False, band=(5, 2), dick=.085, horn=.2, bauch=1.25); [k.rod(HO3, (x, h + .75 + abs(x) * .05, -.5), (x, h + .75 + abs(x) * .05, .5), .025, 4) for x in (-1.25, 1.25)]
        for e in (1, -1): tapa(k, (e * 1.36, h + .72, 0), .7, .5, e * PI / 2)
    segelrolle(k, (1.85, 0, .4), 1.7, PI / 2); paddelgestell(k, (-1.8, 0, .65), PI / 2, 1.1, 6); netrack(k, (-1.85, 0, -.75), PI / 2, .9, .62); nussberg(k, (1.75, 0, -.85), 1.05); korb(k, (1.75, 0, -1.25), 1., BL3, SI2); palme(k, (1.85, 0, -1.9), .95, 2.7); palme(k, (-1.85, 0, -1.85), .85, .5); hibiskus(k, (-1.85, 0, 1.75), .85); hibiskus(k, (1.85, 0, 1.7), .75, BL3)
    lt(k, (-1.1, 0, 1.95), .5, T, 'mann', 1, HAUT2); lt(k, (1.2, 0, 1.75), -.9, TA3, 'frau', 1, HAUT3); lt(k, (.0, .74, .55), 0, T, 'mann', 1, HAUT4); fahne(k, (-2.0, 0, 1.35), 1.7, .5); k.mark('spots', (-.35, 0, 2.05), PI)
# ====================================================================== Militär
def uebpfahl(k, p, h=.62): x, y, z = p; stange(k, HO, p, (x, y + h, z), .05, 6, ende=True); lat(k, [(.07, h * .3), (.085, h * .4), (.085, h * .72), (.07, h * .82)], [SI2, T, SI2], 7, p, cap=SI2)
def wurfsteine(k, p, s=1.): [k.ball((KO, LA3, KO2)[i % 3], (p[0] + x * s, p[1] + y * s, p[2] + z * s), .042 * s, 0) for i, (x, y, z) in enumerate(((.05, .035, .03), (-.05, .035, .035), (0, .035, -.05), (.0, .1, .0), (.1, .035, -.04)))]
def n67_barracks_0(k):                                                  # Kriegerhaus mit Ringplatz
    insel(k, 4.45, 4.45); platz(k, (.2, 0, .85), 3.1, 2.1); fale(k, (0, 0, -1.2), 3.1, 1.25, .68, 1.0, 0, .12, hinten, ns=6, m=4, sattel=.2); [k.rock((KO, LA3)[i % 2], (.25 + math.sin(i / 14 * TAU) * .85, .05, .95 + math.cos(i / 14 * TAU) * .7), .06, 7) for i in range(14)]; keulengestell(k, (1.65, 0, .1), -.35, .85); keulengestell(k, (-1.75, 0, .75), PI / 2 + .1, .85); [uebpfahl(k, (x, 0, .1)) for x in (-1.05, -.5)]
    lt(k, (0, 0, 1.0), PI / 2, T, 'krieger'); lt(k, (.5, 0, .95), -PI / 2, TA3, 'krieger', 1, HAUT2); lt(k, (-.8, 0, .55), PI, T, 'krieger', 1, HAUT4); trommel(k, (1.45, 0, 1.45)); palme(k, (1.95, 0, -1.95), .95, 2.7); palme(k, (-1.95, 0, 1.9), .8, .4); hibiskus(k, (-1.95, 0, -.4), .8); [fahne(k, (x, 0, 1.95), 1.6) for x in (-1.0, 1.95)]; k.mark('spots', (.2, 0, 1.95), PI)
def n67_barracks_1(k):                                                  # Kriegshof: großes Haus auf Steinstufen, Quartier, Ausguck, Paddeltor in der Steinmauer
    insel(k, 4.45, 4.45); platz(k, (.1, 0, .85), 2.6, 1.9); paepae(k, (0, 0, -1.2), 4.1, 1.8, .15, 0, 28)
    with k.at((0, .15, 0)): fale(k, (0, 0, -1.22), 3.2, 1.3, .78, 1.2, 0, .1, hinten, ns=6, m=5, sattel=.24, band=(4, 1))
    fale(k, (-1.5, 0, .6), 1.25, .85, .56, .72, PI / 2, .1, rundum(1.25), m=3); ausguck(k, (1.6, 0, .55), 1.15, .62); [mauerstueck(k, (q * .62, 2.02), (q * 2.02, 2.02), .34) for q in (1, -1)]; paddeltor(k, (0, 0, 2.02), .95, 1.35); [uebpfahl(k, (x, 0, .45)) for x in (-.3, .35)]; keulengestell(k, (1.4, 0, 1.45), -.3, .85); trommel(k, (-1.45, 0, 1.6))
    lt(k, (-.3, 0, .95), PI, T, 'krieger'); lt(k, (.4, 0, .95), PI, TA3, 'krieger', 1, HAUT2); lt(k, (.75, 0, 1.45), -.7, T, 'krieger', 1, HAUT4); hibiskus(k, (2., 0, -.1), .7); [fahne(k, (q * 1.95, 0, 1.7), 1.75) for q in (1, -1)]; k.mark('spots', (0, 0, 1.6), PI)
def n67_range_0(k):                                                     # Schleuderplatz: Haus, Kokosnüsse und Matten als Ziel, Haufen geschliffener Steine
    insel(k, 4.45, 4.45); platz(k, (.5, 0, .25), 2.9, 3.1); fale(k, (-1.4, 0, -.75), 1.9, 1.1, .62, .9, PI / 2, .1, (lambda i, x, z: z < 0), m=4); [ziel(k, (x, 0, -1.6), 0, a) for x, a in ((-.05, 0), (.8, 1), (1.6, 0))]; [lt(k, (x, 0, 1.0), PI, c, a, 1, h) for x, c, a, h in ((.0, T, 'mann', HAUT4), (.8, TA3, 'frau', HAUT3), (1.55, T, 'mann', HAUT2))]; [wurfsteine(k, (x, .06, 1.15), 1.15) for x in (.35, 1.2)]
    korb(k, (-.55, .06, 1.25), 1., LA3, SI2); palme(k, (-1.95, 0, 1.6), .85, .6); hibiskus(k, (1.95, 0, -.5), .8, BL3); [fahne(k, (x, 0, 1.98), 1.6) for x in (-.75, 1.98)]; k.mark('spots', (.7, 0, 1.75), PI)
def flinten(k, p, ry=0, n=4):
    with k.at(p, ry): [stange(k, HO2, (q * .3, 0, 0), (q * .3, .42, 0), .026, 5, ende=True) for q in (1, -1)]; stange(k, HO3, (-.36, .39, 0), (.36, .39, 0), .02, 4, anfang=True, ende=True); [(stange(k, 0x6a4426, (-.2 + i * .13, 0, .14), (-.2 + i * .13, .3, .04), .02, 4), stange(k, EIS, (-.2 + i * .13, .25, .055), (-.2 + i * .13, .68, -.06), .012, 4, ende=True)) for i in range(n)]
def fass(k, p, s=1.): lat(k, [(.1, 0), (.125, .1), (.125, .17), (.1, .27)], [HO, T, HO], 8, p, cap=HO3, s=s); [lat(k, [(.128, y), (.128, y + .018)], EIS, 8, p, cap=False, s=s) for y in (.07, .18)]
def n67_range_1(k):                                                     # Schießplatz: Brustwehr aus Lavastein und Matten, Schiffsbüchsen, gedeckte Ziele, Ausguck
    insel(k, 4.45, 4.45); platz(k, (.6, 0, .35), 2.8, 3.1); fale(k, (-1.35, 0, -.95), 2.05, 1.2, .72, 1.12, PI / 2, .14, (lambda i, x, z: z < 0), m=4, band=(3, 1)); schutzdach(k, (.8, 0, -1.65), 2.3, .7, .82, 0, .42, 2, (1,)); [ziel(k, (x, 0, -1.6), 0, a) for x, a in ((.05, 0), (.8, 0), (1.55, 0))]; ausguck(k, (-1.55, 0, 1.05), .98, .6)
    for x0, x1 in ((-.55, .35), (.85, 1.85)): mauerstueck(k, (x0, .62), (x1, .62), .3, .24, False); [rollmatte(k, (x0 + .04, .35 + .11 * j, .62), (x1 - .04, .35 + .11 * j, .62), .06, (T, SI)[j]) for j in (0, 1)]
    [lt(k, (x, 0, .98), PI, c, a, 1, h) for x, c, a, h in ((-.1, T, 'mann', HAUT2), (.6, TA3, 'mann', HAUT), (1.35, T, 'frau', HAUT4))]; flinten(k, (1.85, 0, 1.3), -PI / 2 + .3); [fass(k, (x, 0, z)) for x, z in ((-.65, 1.55), (-.35, 1.7))]; hibiskus(k, (2.0, 0, -.6), .7); [fahne(k, (x, 0, 2.), 1.65) for x in (-.8, 2.)]; k.mark('spots', (.6, 0, 1.75), PI)
def bretterreihe(k, p, ry=0, n=4, w=1.3, h=.82):
    """Wellenbretter an einem Querholz"""
    with k.at(p, ry): [stange(k, HO, (q * w / 2, 0, -.12), (q * w / 2, .58, -.12), .03, 5, ende=True) for q in (1, -1)]; stange(k, HO3, (-w / 2 - .06, .52, -.12), (w / 2 + .06, .52, -.12), .022, 5, anfang=True, ende=True); [brett(k, (-w / 2 + w * (i + .5) / n, .0, .02), h * (1, 1.12, .94)[i % 3], (T, HO3, TA3, T)[i % 4], w=.115) for i in range(n)]
def n67_stable_0(k):                                                    # Haus der Brandungsläufer: keine Pferde; Laufbahn mit Fähnchen, Wellenbretter
    insel(k, 4.45, 4.45); platz(k, (.1, 0, .85), 3.5, 2.0); fale(k, (-.35, 0, -1.2), 2.6, 1.2, .66, .95, 0, .1, hinten, ns=5, m=4); bretterreihe(k, (1.6, 0, -.55), -.35, 4, 1.05); [bx(k, KO3, (x, .05, .95), (.05, .012, .95), ohne=(0,)) for x in (-1.15, 1.15)]; [(stange(k, HO3, (x, 0, z), (x, .42, z), .014, 4), two_(k, T, [(x, .42, z), (x, .28, z), (x + .17, .35, z + .02)])) for x in (-1.15, 1.15) for z in (.42, 1.48)]
    lt(k, (-.45, 0, .7), PI / 2, T, 'mann', 1, HAUT2); lt(k, (.05, 0, 1.15), PI / 2, TA3, 'mann', 1, HAUT4); lt(k, (1.45, 0, .15), .4, T, 'frau', 1, HAUT3); palme(k, (-1.95, 0, -1.8), .95, .5); palme(k, (1.95, 0, -1.95), .85, 2.8); hibiskus(k, (-1.95, 0, -.1), .85); [fahne(k, (q * 2.0, 0, 2.0), 1.6) for q in (1, -1)]; k.mark('spots', (0, 0, 1.85), PI)
def federmaentel(k, p, ry=0, n=3):
    """Gestell mit Federumhängen und Federhelmen"""
    with k.at(p, ry):
        w = n * .4; [stange(k, HO, (q * w / 2, 0, 0), (q * w / 2, .66, 0), .028, 5, ende=True) for q in (1, -1)]; stange(k, HO3, (-w / 2 - .06, .62, 0), (w / 2 + .06, .62, 0), .02, 5, anfang=True, ende=True)
        for i in range(n):
            x = -w / 2 + (i + .5) * w / n; two_(k, T, [(x - .07, .62, .024), (x - .17, .22, .06), (x, .16, .07), (x + .17, .22, .06), (x + .07, .62, .024)]); [fl(k, BL3, [(x + a - .035, .28, .072), (x + a + .035, .28, .072), (x + a, .4, .058)][::e]) if e > 0 else None for a in (-.085, .085) for e in (1,)]; fl(k, BL3, [(x - .03, .45, .056), (x + .03, .45, .056), (x, .56, .042)]); helm(k, (x, .62, 0), .9)
def helm(k, p, s=1.):
    """Federhelm mit halbmondförmigem Kamm (Beiwerk)"""
    with k.at(p, 0, s): lat(k, [(.075, 0), (.07, .06), (0, .1)], T, 7, cap=False); two_(k, BL3, [(0, .03, .1), (0, .1, .11), (0, .165, .02), (0, .13, -.09), (0, .03, -.11), (0, .09, -.03), (0, .11, .03)])
def n67_stable_1(k):                                                    # Hof der Federhelme: großes Haus, Quartier der Läufer, Federmäntel, Wellenbretter
    insel(k, 4.45, 4.45); platz(k, (.1, 0, .8), 2.6, 2.4); paepae(k, (0, 0, -1.25), 4.15, 1.75, .13, 0, 28)
    with k.at((0, .13, 0)): fale(k, (0, 0, -1.28), 3.25, 1.25, .78, 1.2, 0, .1, hinten, ns=6, m=5, sattel=.26, band=(4, 1))
    fale(k, (-1.5, 0, .6), 1.4, .9, .56, .76, PI / 2, .1, (lambda i, x, z: z < 0), m=3); schutzdach(k, (1.6, 0, .4), 1.35, .8, .8, PI / 2, .42, 2, (1,)); federmaentel(k, (1.6, 0, .4), -PI / 2, 3); bretterreihe(k, (1.55, 0, 1.6), -PI / 4, 3, .8, .74); keulengestell(k, (-1.5, 0, 1.75), .2, .8); [fackel(k, (x, 0, z), .7) for x, z in ((-.65, -.15), (.7, -.15))]
    lt(k, (.05, 0, .45), .1, T, 'krieger'); lt(k, (.45, 0, .95), -.6, T, 'krieger', 1, HAUT4); lt(k, (-.4, 0, 1.2), 1., TA3, 'mann', 1, HAUT2); hibiskus(k, (-2.0, 0, -.25), .7, BL3); [fahne(k, (x, 0, 2.02), 1.7) for x in (-2.0, .7)]; k.mark('spots', (0, 0, 1.65), PI)
# ====================================================================== Markt, Heilerin, Türme
def stand67(k, p, ry=0, art=0):
    """Marktstand: niedriger Tisch unter gestreiftem Mattendach; hinter dem Tisch (−z) bleibt der Platz für den Händler frei, Kunden stehen davor (+z)"""
    with k.at(p, ry):
        bx(k, HO3, (0, .24, 0), (.86, .045, .32), ohne=()); [bx(k, HO, (q * .36, 0, e * .11), (.05, .24, .05)) for q in (1, -1) for e in (1, -1)]; fl(k, T, [(-.42, .06, .163), (.42, .06, .163), (.42, .25, .163), (-.42, .25, .163)]); fl(k, SI2, [(.42, .06, .158), (-.42, .06, .158), (-.42, .25, .158), (.42, .25, .158)]); zack(k, (0, .06, .168), .84, .07, 0, 7)
        if art == 0: [korb(k, (x, .285, 0), .8, c, SI2) for x, c in ((-.27, 0x8aa648), (0, BL3), (.27, 0xc86a4a))]
        elif art == 1: [k.blob(c, (-.32 + i * .16, .31, .0), (.045, .028, .12), 0, .02) for i, c in enumerate((0xe88a5a, 0x8fc0c8, 0xf0c45a, 0x6aa8b8, 0xe88a5a))]
        elif art == 2: [(lat(k, [(.065, 0), (.05, .05), (0, .13)], (KO3, 0xf2c0a4, KO)[i % 3], 6, (-.3 + i * .2, .285, .02 * (i % 2)), rx=.5, cap=False)) for i in range(4)]
        else: [stange(k, c, (-.3 + i * .2, .325, -.11), (-.3 + i * .2, .325, .11), .05, 6, m=mt(c), anfang=True, ende=True) for i, c in enumerate((TA, T, TA3, TA))]
        [stange(k, HO, (q * .48, 0, z), (q * .48, h, z), .022, 4) for q in (1, -1) for z, h in ((-.68, .8), (.2, .98))]; n = 6; X = [-.54 + 1.08 * i / n for i in range(n + 1)]; g = lambda x, t: (x, .8 + .22 * t + .05 * math.sin(PI * t), -.75 + 1.05 * t)
        for i in range(n):
            for a, b in ((0, .5), (.5, 1)): V = [g(X[i], a), g(X[i], b), g(X[i + 1], b), g(X[i + 1], a)]; fl(k, (T, SI3)[i % 2], V); fl(k, SI2, [(x, y - .012, z) for x, y, z in V[::-1]])
            a, b = g(X[i], 1), g(X[i + 1], 1); two_(k, (T, SI3)[i % 2], [a, b, ((a[0] + b[0]) / 2, a[1] - .1, a[2] + .01)])
def n67_market_0(k):                                                    # Tauschplatz am Strand: Halle, drei Stände, Fische am Gestell
    insel(k, 4.45, 4.45); platz(k, (0, 0, .75), 3.5, 2.7); fale(k, (0, 0, -1.4), 2.7, 1.1, .66, .92, 0, .1, hinten, ns=5, m=4); stand67(k, (-1.4, 0, .15), PI / 2, 0); stand67(k, (1.4, 0, .15), -PI / 2, 3); stand67(k, (-1.4, 0, 1.4), PI / 2, 2); fischgestell(k, (1.75, 0, 1.4), PI / 2 - .2); nussberg(k, (1.1, .04, 1.75), .9); huhn(k, (.35, 0, .5), 1.1); huhn(k, (.55, 0, .35), 2.4, .85, 0xf0e6d4)
    lt(k, (-.05, 0, 1.05), -PI / 2, T, 'mann', 1, HAUT4); lt(k, (.3, 0, 1.6), .5, TA3, 'frau', 1, HAUT3); palme(k, (-1.95, 0, -1.85), .95, .5); banane(k, (1.95, 0, -1.7), .8); [fahne(k, (q * 2.03, 0, 2.03), 1.55) for q in (1, -1)]; k.mark('spots', (.1, 0, 1.95), PI)
def n67_market_1(k):                                                    # Markt der Stadt: hohe offene Halle mit Muschelfirst, vier Stände, Kanu mit Fracht
    insel(k, 4.45, 4.45); platz(k, (0, 0, .75), 3.8, 2.8, KO2); fale(k, (-.35, 0, -1.4), 3.0, 1.2, .82, 1.2, 0, .14, None, ns=6, m=5, sattel=.24, band=(4, 1)); [ballen(k, (x, .16, -1.45), 1., TA) for x in (-1.1, -.8)]; fale(k, (1.75, 0, -1.4), .85, .7, .42, .62, PI / 2, 0, rundum(.8), pfahl=.42, m=3, ns=3, rollen=False, matte_=False, muscheln=False, inhalt=False, wh=.85)
    [stand67(k, p, a, i) for p, a, i in (((-1.45, 0, .2), PI / 2, 1), ((1.45, 0, .2), -PI / 2, 0), ((-1.45, 0, 1.45), PI / 2, 3), ((1.45, 0, 1.45), -PI / 2, 2))]; kanu(k, (0, .15, .35), .25, .66, T, 1, True); [korb(k, (x, .16, z), .55, c, SI2) for x, z, c in ((.05, .5, BL3), (-.02, .27, 0xc86a4a))]
    lt(k, (.55, 0, .95), 1.2, T, 'mann', 1, HAUT2); lt(k, (-.35, 0, 1.25), -.6, TA3, 'frau', 1, HAUT3); lt(k, (.1, 0, 1.65), .4, T, 'mann', 1, HAUT4); [fahne(k, (q * 2.05, 0, 2.05), 1.65) for q in (1, -1)]; k.mark('spots', (0, 0, 1.95), PI)
KRAUT = (0x3f8a48, BL3, 0x8cc65a, 0xf6eef2)
def kraeuter(k, p, w=1.1, d=.5, ry=0): beet(k, p, w, d, max(3, round(w / .24)), ry, KRAUT, LA2)
def wasserfall(k, p, h=1., ry=0, s=1.):
    """Lavafelsen mit kleinem Wasserfall"""
    with k.at(p, ry, s):
        [k.rock(c, (x, y, z), d, 13) for c, x, y, z, d in ((LA, -.45, .35, 0, (.38, .5, .36)), (LA2, .42, .3, .02, (.36, .45, .34)), (LA4, 0, .42, -.22, (.5, .62, .3)))]; W = [(.13, .92, -.2), (.14, .86, .12), (.15, .5, .2), (.17, .05, .27)]
        for (w0, y0, z0), (w1, y1, z1) in zip(W, W[1:]): fl(k, WAS2, [(-w1, y1, z1), (w1, y1, z1), (w0, y0, z0), (-w0, y0, z0)]); fl(k, 0xeafaf8, [(-w1 * .3, y1, z1 + .01), (w1 * .4, y1, z1 + .01), (w0 * .4, y0 + .005, z0 + .01), (-w0 * .3, y0 + .005, z0 + .01)])
        blatt_(k, FA2, (-.35, .75, .1), 5.5, .4, .15, .08); blatt_(k, FA, (.4, .68, .1), .8, .4, .15, .08); blatt_(k, FA3, (-.5, .7, 0), 4.2, .35, .15, .08)
def kava(k, p, s=1.):
    """Große Holzschale auf vier Füßen, Schöpfer aus Kokosnuss"""
    with k.at(p, 0, s): [k.cone(HO2, (math.sin(a) * .13, .1, math.cos(a) * .13), .035, -.1, 4) for a in (.8, 2.4, 3.9, 5.5)]; lat(k, [(.1, .07), (.21, .15), (.22, .19), (.18, .19), (.12, .13)], [HO2, HO, HO3, HO], 10, cap=0x9fae7a)
def n67_temple_0(k):                                                    # Haus der Heilerin am Süßwasserbecken unter dem Wasserfall
    insel(k, 4.45, 4.45); fale(k, (-.7, 0, -.9), 2.1, 1.4, .7, 1.05, 0, .13, hinten, ns=4, ne=5, m=4); wasserfall(k, (1.45, 0, -1.25), ry=-.25, s=1.1); becken(k, (1.3, 0, -.25), .62, .14); kraeuter(k, (-1.35, 0, 1.2), 1.15, .5); platz(k, (.1, 0, 1.1), 1.7, 1.2); kava(k, (.15, .06, 1.15), 1.1); steine(k, [(1.95, .45, .13), (.55, .1, .1), (1.75, .75, .09)]); kraeuterstange(k, (.95, 0, 1.6), .1)
    with k.at((-.7, .13 + .72, -.9)): stange(k, HO2, (0, -.0, .86), (0, -.18, .86), .012, 4); heil(k, (0, -.3, .85), .13)
    banane(k, (1.95, 0, -1.95), .85); palme(k, (-1.95, 0, -1.9), 1., .5); taro(k, (.7, 0, .5), .9); hibiskus(k, (-1.95, 0, .15), .85); lt(k, (-.2, 0, .85), .9, SI3, 'frau', 1, HAUT3); lt(k, (.55, 0, 1.35), -1.4, T, 'frau', 1, HAUT4); [fahne(k, (q * 2.0, 0, 2.0), 1.55) for q in (1, -1)]; k.mark('spots', (-.1, 0, 1.85), PI)
def kraeuterstange(k, p, ry=0):
    with k.at(p, ry): [stange(k, HO, (q * .4, 0, 0), (q * .4, .62, 0), .024, 5, ende=True) for q in (1, -1)]; stange(k, HO3, (-.46, .58, 0), (.46, .58, 0), .016, 4, anfang=True, ende=True); [lat(k, [(.02, .56), (.07, .4), (.0, .3)], c, 5, (-.3 + i * .15, 0, 0), cap=False) for i, c in enumerate((FA, BL3, FA2, BL, FA3))]
def n67_temple_1(k):                                                    # Heilergarten der Stadt: großes Haus, drei Becken in Stufen, Blumen
    insel(k, 4.45, 4.45); platz(k, (-.5, 0, 1.05), 2.1, 1.8, KO2); paepae(k, (-.8, 0, -1.0), 2.55, 2.0, .15, 0, 24)
    with k.at((0, .15, 0)):
        fale(k, (-.8, 0, -1.02), 1.95, 1.4, .82, 1.3, 0, .1, hinten, ns=4, ne=5, m=5, sattel=.18, band=(4, 1))
        with k.at((-.8, .1 + .84, -1.02)): stange(k, HO2, (0, 0, .86), (0, -.18, .86), .012, 4); heil(k, (0, -.32, .85), .14)
    wasserfall(k, (1.4, .3, -1.6), 1, -.1, 1.05); [becken(k, (x, 0, z), r, h) for x, z, r, h in ((1.35, -.85, .56, .42), (1.45, .15, .5, .24), (1.3, 1.0, .46, .1))]; [fl(k, WAS2, [(x - .1, y0, z0), (x + .1, y0, z0), (x + .08, y1, z1), (x - .08, y1, z1)]) for x, y0, z0, y1, z1 in ((1.4, .24, -.22, .44, -.36), (1.38, .1, .6, .27, .5))]; kraeuter(k, (.15, 0, 1.75), 1.2, .45); kava(k, (-.55, .06, 1.05), 1.15); kraeuterstange(k, (-1.55, 0, 1.75), 0)
    palme(k, (-1.98, 0, -1.95), .9, .4); hibiskus(k, (.45, 0, -.1), .9, BL3); hibiskus(k, (.6, 0, -1.95), .85); hibiskus(k, (1.95, 0, 1.55), .8); taro(k, (1.95, 0, -.4), .9); lt(k, (-.55, 0, .7), .1, SI3, 'frau', 1, HAUT3); lt(k, (-.1, 0, 1.1), -1.5, T, 'frau', 1, HAUT2); lt(k, (-1.15, 0, 1.15), 1.4, T, 'mann', 1, HAUT4); [fahne(k, (x, 0, 2.03), 1.65) for x in (-2.0, 2.02)]; k.mark('spots', (-.3, 0, 1.5), PI)
def ausguck(k, p, h=1.15, w=.62, ry=0, dach_=True, leiter=True, wache=True, s=1.):
    """Ausguck: Plattform auf vier schrägen Palmstämmen, Brüstung aus Matten, spitzes Blattdach"""
    with k.at(p, ry, s):
        W = w / 2; [stange(k, HO, (a * (W + .14), 0, b * (W + .14)), (a * W * .9, h, b * W * .9), .045, 6, .8) for a in (1, -1) for b in (1, -1)]; [k.rod(HO2, (q * (W + .08), h * .35, e * (W + .08)), (-q * (W + .02), h * .72, e * (W + .02)), .02, 4) for q, e in ((1, 1), (-1, -1))]; bx(k, HO3, (0, h, 0), (w + .12, .055, w + .12), ohne=())
        for r in (0, PI / 2, -PI / 2, PI):
            with k.at((0, h + .055, 0), r):
                if r != PI: fl(k, T, [(-W, .02, W + .02), (W, .02, W + .02), (W, .26, W + .02), (-W, .26, W + .02)]); fl(k, SI2, [(W, .02, W + .01), (-W, .02, W + .01), (-W, .26, W + .01), (W, .26, W + .01)]); zack(k, (0, .16, W + .024), w, .09, 0, 5); stange(k, HO3, (-W, .275, W + .015), (W, .275, W + .015), .022, 4)
                stange(k, HO, (W, 0, W), (W, .62 if dach_ else .34, W), .026, 4, ende=True)
        leiter and leiter_(k, (0, 0, -W - .36), (0, h + .06, -W - .04), .2); wache and lt(k, (W * .1, h + .055, W * .1), 0, T, 'krieger', .85)
        if dach_:
            with k.at((0, h + .62, 0)): blattdach(k, w + .02, w, 0, .5, .15, w * .42, 2, 3, 3, .12, muscheln=False, horn=.1, dick=.06)
def n67_tower_0(k):                                                     # Ausguck auf Lavasockel
    insel(k, 2.85, 2.85); paepae(k, (0, 0, -.1), 2.0, 1.85, .22, 0, 22, stufe=(0, .5)); ausguck(k, (0, .22, -.15), 1.35, .8); wurfsteine(k, (-.65, .22, .45), 1.2); trommel(k, (.68, .22, .4), .85); palme(k, (1.12, 0, -1.1), .8, 2.8); hibiskus(k, (-1.15, 0, .85), .65); fahne(k, (1.15, 0, 1.05), 1.4, .46); k.mark('spots', (0, 0, 1.28), PI)
def n67_tower_1(k):                                                     # Wachturm der Stadt: runder Stumpf aus Lavastein mit Korallenband, oben offenes Haus
    insel(k, 2.85, 2.85); paepae(k, (0, 0, -.12), 2.15, 2.1, .16, 0, 22, stufe=(0, .5))
    with k.at((0, .16, -.12)):
        n = 12; R = lambda y: .72 - .13 * y / 1.3; [[fl(k, (LA, LA2, LA3, LA4)[(i * 3 + j * 2) % 4], [(math.sin(a) * R(y0), y0, math.cos(a) * R(y0)), (math.sin(b) * R(y0), y0, math.cos(b) * R(y0)), (math.sin(b) * R(y1), y1, math.cos(b) * R(y1)), (math.sin(a) * R(y1), y1, math.cos(a) * R(y1))]) for i in range(n) for a, b in [((i - .5) / n * TAU, (i + .5) / n * TAU)]] for j in range(6) for y0, y1 in [(j * 1.3 / 6, (j + 1) * 1.3 / 6)]]
        lat(k, [(R(1.3) + .03, 1.2), (R(1.3) + .05, 1.3), (R(1.3) + .1, 1.36)], [KO, KO3], n, ph=PI / n, cap=HO3); lat(k, [(R(.8) + .012, .72), (R(.95) + .012, .95)], T, n, ph=PI / n, cap=False); [zack(k, (math.sin(a) * (R(.72) * .966 + .017), .735, math.cos(a) * (R(.72) * .966 + .017)), .3, .16, a, 3, None, TA) for a in [i / n * TAU for i in range(n)]]
        bx(k, HO2, (0, 0, .69), (.36, .56, .1)); qd(k, DU, (0, .03, .742), (.26, .47)); rollmatte(k, (-.15, .53, .755), (.15, .53, .755), .035)
        [stange(k, HO, (math.sin(a) * .5, 1.36, math.cos(a) * .5), (math.sin(a) * .5, 1.98, math.cos(a) * .5), .03, 5) for a in [(i + .5) / 6 * TAU for i in range(6)]]
        for i in range(12): a, b = (i - .5) / 12 * TAU, (i + .5) / 12 * TAU; two_(k, (T, TA)[i % 3 == 1], [(math.sin(a) * .56, 1.38, math.cos(a) * .56), (math.sin(b) * .56, 1.38, math.cos(b) * .56), (math.sin(b) * .56, 1.6, math.cos(b) * .56), (math.sin(a) * .56, 1.6, math.cos(a) * .56)])
        with k.at((0, 1.98, 0)): blattdach(k, 1.12, 1.08, 0, .78, .16, .5, 2, 5, 4, .12, band=(3, 1), horn=.14)
        lt(k, (0, 1.37, .15), 0, T, 'krieger', .9)
    hibiskus(k, (1.12, 0, -1.1), .7); lt(k, (.55, 0, 1.18), .3, T, 'krieger', 1, HAUT2); fahne(k, (-1.18, 0, 1.1), 1.6, .48); k.mark('spots', (0, 0, 1.3), PI)
# ====================================================================== Werkstätten und Lager
def basaltsaeulen(k, p, s=1., ry=0, n=9):
    """Sechseckige Basaltsäulen in ungleicher Höhe"""
    with k.at(p, ry, s):
        for i in range(n): r = i % 3; c = i // 3; lat(k, [(.155, 0), (.15, (.95, .7, .5)[r] * (1 - .13 * ((c * 2 + r) % 3)) + .08 * (c % 2))], (LA, LA2, LA3, LA4)[(i * 3) % 4], 6, ((c - (n // 3 - 1) / 2) * .27 + (.13 if r % 2 else 0), 0, (r - 1) * .235), cap=LA3)
def n67_arms_0(k):                                                      # Keulenwerkstatt: Hartholz, Haizähne, Schleifstein; hinten Esse für Schiffsbüchsen
    insel(k, 2.85, 2.85); fale(k, (-.5, 0, -.5), 1.45, 1.05, .6, .88, 0, .1, hinten, m=4, inhalt=False); schutzdach(k, (.85, 0, -.2), 1.05, .72, .72, PI / 2, .36, 2, (1,)); lat(k, [(.24, 0), (.22, .3), (.1, .42), (.085, 1.45)], [LA2, LA, LA3], 7, (.95, 0, -1.08), cap=DU); bx(k, EMBER, (.95, .1, -.87), (.18, .13, .04), m='g'); k.mark('smoke', (.95, 1.52, -1.08)); k.mark('fire', (.95, .24, -.8)); k.cyl(HO2, (.85, 0, -.3), .1, .2, 7); bx(k, EIS, (.85, .2, -.3), (.11, .08, .22))
    bx(k, HO3, (-.45, .2, .55), (.85, .05, .3), ohne=()); [bx(k, HO, (-.45 + q * .36, 0, .55), (.06, .2, .24)) for q in (1, -1)]
    with k.at((-.5, .27, .55), 0, 1, 0, PI / 2): haikeule(k, .62)
    keulengestell(k, (-1.0, 0, 1.05), .25, .5, 2); k.rock(LA2, (.35, .07, .85), .17, 9); bx(k, LA3, (.35, .15, .85), (.26, .05, .18), (0, 0, .06)); lt(k, (.35, 0, .55), 0, TA3, 'mann', 1, HAUT2); lt(k, (.85, 0, .12), PI, T, 'mann', 1, HAUT4); fahne(k, (1.2, 0, 1.08), 1.4, .46); k.mark('spots', (.05, 0, 1.25), PI)
def haikeule(k, L=.55, s=1.):
    """Flache Paddelkeule mit Haizähnen an beiden Kanten (Beiwerk), y = Stiel"""
    with k.at((0, 0, 0), 0, s): stange(k, HO2, (0, -.1, 0), (0, L * .35, 0), .016, 5, anfang=True); P = [(-.016, L * .3), (.016, L * .3), (.055, L * .5), (.06, L * .85), (.03, L), (-.03, L), (-.06, L * .85), (-.055, L * .5)]; k.add([(x, y, .014) for x, y in P] + [(x, y, -.014) for x, y in P], [tuple(range(8)), tuple(range(15, 7, -1))] + [(i, 8 + i, 8 + (i + 1) % 8, (i + 1) % 8) for i in range(8)], HO2); [two_(k, KO3, [(q * .054, L * (.5 + .1 * i), 0), (q * .058, L * (.59 + .1 * i), 0), (q * .092, L * (.56 + .1 * i), 0)]) for i in range(4) for q in (1, -1)]
def n67_know_0(k):                                                      # Haus der Sternkundigen: Stabkarte, Sternenkompass aus Steinen, Kanumodell
    insel(k, 2.85, 2.85); fale(k, (-.3, 0, -.5), 1.7, 1.15, .68, 1.05, 0, .13, hinten, m=4, ne=5, band=(3, 1)); sternkreis(k, (.55, 0, .75), .52); sternkarte(k, (-.75, .05, .78), .25, .62, .5); [stange(k, HO, (-.75 + q * .2, 0, .5), (-.75 + q * .2, .42, .68), .02, 4) for q in (1, -1)]; stange(k, HO, (1.05, 0, -.55), (1.05, 1.5, -.55), .03, 5); [k.rod(HO3, (1.05 - .2 * math.cos(a), 1.3, -.55 - .2 * math.sin(a)), (1.05 + .2 * math.cos(a), 1.3, -.55 + .2 * math.sin(a)), .012, 4) for a in (0, PI / 2)]; two_(k, TA, [(1.05, 1.5, -.55), (1.05, 1.36, -.55), (1.32, 1.4, -.5)])
    [perle(k, 0xfff0c0, (.55 + x, .11, .75 + z), .02, 'g') for x, z in ((-.22, -.2), (.25, -.24), (.2, .27), (-.28, .22))]; lt(k, (-.15, 0, .7), PI / 2, T, 'mann', 1, HAUT); lt(k, (-1.15, 0, .95), PI - .7, TA3, 'mann', .75, HAUT2); lt(k, (1.12, 0, .25), -.8, T, 'frau', 1, HAUT3); hibiskus(k, (1.15, 0, -1.12), .65); fahne(k, (-1.2, 0, 1.15), 1.4, .46); k.mark('spots', (-.15, 0, 1.25), PI)
def kanone67(k, p, ry=0, s=1.):
    with k.at(p, ry, s): [bx(k, HO, (q * .1, .1, -.05), (.05, .17, .56)) for q in (1, -1)]; [bx(k, HO2, (0, .08, z), (.28, .05, .06), ohne=()) for z in (.14, -.24)]; [lat(k, [(.075, -.02), (.075, .02)], HO3, 8, (q * .17, .075, z), rz=PI / 2, cap=HO2) for q in (1, -1) for z in (.14, -.24)]; lat(k, [(0, -.38), (.04, -.36), (.075, -.3), (.068, .1), (.052, .42), (.068, .44), (.068, .49), (.035, .49), (.033, .4)], [EIS, EIS, EIS, EIS, EIS, tint(EIS, .8), tint(EIS, .8), 0x1a1412], 8, (0, .3, 0), cap=False, rx=PI / 2 - .06); lat(k, [(.078, -.12), (.076, -.04)], T, 8, (0, .3, 0), cap=False, rx=PI / 2 - .06)
def ramme(k, p, ry=0, s=1.):
    """Rammbock: Palmstamm mit Lavakopf an Seilen, darüber ein Blattdach"""
    with k.at(p, ry, s):
        [stange(k, HO, (q * .34, 0, e * .46), (q * .3, .7, e * .46), .04, 5) for q in (1, -1) for e in (1, -1)]; [bx(k, HO2, (q * .34, .06, 0), (.07, .07, 1.2), ohne=()) for q in (1, -1)]; [bx(k, HO2, (0, .68, z), (.66, .06, .06), ohne=()) for z in (-.46, .46)]; stange(k, HO3, (0, .34, -.6), (0, .34, .78), .085, 7, anfang=True); lat(k, [(.11, 0), (.12, .1), (.03, .2)], [LA2, LA], 7, (0, .34, .72), rx=PI / 2); [k.rod(ROPE, (0, .7, z), (0, .41, z), .014, 3) for z in (-.46, .46)]
        with k.at((0, 0, 0), PI / 2): blattdach(k, 1.05, .72, .7, .32, .1, .05, 3, 2, 2, .06, ende=False, band=(1,), muscheln=False, horn=.07, dick=.05)
def n67_siege_0(k):                                                     # Werft für schweres Gerät: Haus, Rammbock, Schiffsgeschütz, Rumpf in Arbeit
    insel(k, 4.45, 4.45); platz(k, (.2, 0, .75), 3.4, 2.4); fale(k, (-.95, 0, -1.3), 2.1, 1.2, .68, 1.0, 0, .12, hinten, ns=4, m=4, band=(3, 1)); schutzdach(k, (1.25, 0, -1.25), 1.5, 1.15, .84, 0, .55, 3, (2,)); ramme(k, (.7, 0, .75), .15, 1.05); kanone67(k, (1.25, 0, -1.1), .35, 1.1); kanone67(k, (1.85, 0, .55), -.25, 1.05); rumpfbau(k, (-1.3, 0, .6), .3, 1.0, 1.75); [k.ball(EIS, p, .055, 0) for p in ((1.6, .055, 1.25), (1.72, .055, 1.25), (1.66, .055, 1.35), (1.66, .14, 1.28))]; stp(k, (-1.5, 0, 1.65), 2, 3, .95, .085, .1, HO, HO3); fass(k, (1.95, 0, -.4))
    lt(k, (-1.0, 0, 1.15), PI, T, 'mann', 1, HAUT2); lt(k, (-.25, 0, 1.25), 1.2, TA3, 'mann', 1, HAUT4); lt(k, (1.4, 0, .95), PI + .4, T, 'mann'); palme(k, (-1.98, 0, -.45), .8, 2.); [fahne(k, (q * 2.03, 0, 2.0), 1.6) for q in (1, -1)]; k.mark('spots', (-.1, 0, 1.9), PI)
def spiess(k, x, y, z, h=.34, r=.03, dx=0., dz=0., c=HO): stange(k, c, (x, y, z), (x + dx, y + h, z + dz), r, 4, .02)
def wehrmauer(k, a, b, h=.72, w=.46, spitzen=True):
    """Festungsmauer: unten Lavastein, oben Korallenblöcke, Holzspitzen schräg nach außen (rechts der Laufrichtung = +z)"""
    L = math.dist(a, b); m = max(1, round(L / .36)); ry = -math.atan2(b[1] - a[1], b[0] - a[0]); H = [0, h * .32, h * .62, h]; W = [w, w * .94, w * .88, w * .82]
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), ry):
        for j in range(3):
            C = (LA, LA2, LA3, LA4) if j < 2 else (KO, KO2, KO3, KO); o = .5 * (j % 2)
            for i in range(m + (1 if o else 0)):
                x0, x1 = -L / 2 + L * max(0, (i - o) / m), -L / 2 + L * min(1, (i + 1 - o) / m)
                for e in (1, -1): fl(k, C[(i * 3 + j + (e > 0)) % 4], [(x0, H[j], e * W[j] / 2), (x1, H[j], e * W[j] / 2), (x1, H[j + 1], e * W[j + 1] / 2), (x0, H[j + 1], e * W[j + 1] / 2)][::e])
        fl(k, SAND2, [(-L / 2, h, W[3] / 2), (L / 2, h, W[3] / 2), (L / 2, h, -W[3] / 2), (-L / 2, h, -W[3] / 2)]); [fl(k, LA2, [(e * L / 2, 0, w / 2), (e * L / 2, 0, -w / 2), (e * L / 2, h, -W[3] / 2), (e * L / 2, h, W[3] / 2)][::e]) for e in (1, -1)]
        if spitzen: n = max(2, round(L / .2)); [spiess(k, -L / 2 + L * (i + .5) / n, h - .06, W[3] * .32, .3 + .06 * (i % 2), .03, 0, .1, (HO, HO3)[i % 2]) for i in range(n)]
def n67_castle_0(k):                                                    # Küstenfestung: Lavamauer mit Korallenkrone und Spitzen, vier runde Bastionen mit Ausguck, Haus auf Stufenplattform
    insel(k, 6.0, 6.0, ((-.4, 0, .1, .4), (.4, 0, .1, .4), (0, -.42, .5, .1))); A = 2.45; g = .74; platz(k, (0, 0, 1.2), 1.4, 3.4, KO2); platz(k, (0, 0, .55), 3.6, 1.5, SAND2, .062)
    for a, b in (((-A + .4, A), (-g, A)), ((g, A), (A - .4, A)), ((A, A - .4), (A, -A + .4)), ((A - .4, -A), (-A + .4, -A)), ((-A, -A + .4), (-A, A - .4))): wehrmauer(k, a, b)
    for a in (1, -1):
        for b in (1, -1):
            with k.at((a * (A - .05), 0, b * (A - .05))): lat(k, [(.58, 0), (.54, .45), (.5, .82), (.54, .84), (.54, .94)], [LA, LA3, LA2, KO], 11, cap=KO2); ausguck(k, (0, .9, 0), .32 if b > 0 else .6, .56, 0 if b > 0 else PI, True, False, True)
    [(lat(k, [(.3, 0), (.27, .8), (.31, .82), (.31, .92)], [LA2, KO, KO3], 9, (q * (g + .02), 0, A), cap=KO2), paddelpfosten(k, (q * (g + .02), .9, A), 1.15, 1.05, 0, q * .08)) for q in (1, -1)]; n = 9; P = [(-g + 2 * g * i / n, 1.65 - .22 * math.sin(i / n * PI), A) for i in range(n + 1)]; k.tube(FA, P, .022, 4); [perle(k, (BL, BL2, BL3)[i % 3], (x, y - .02, z + .02), .038) for i, (x, y, z) in enumerate(P)]
    [paepae(k, (0, y, -.95), w, d, .2, 0, 28) for y, w, d in ((0, 3.5, 2.35), (.2, 2.9, 1.95))]; [bx(k, (LA3, LA2)[i % 2], (0, 0, .52 - i * .12), (.9, .1 * (i + 1), .14)) for i in range(4)]
    with k.at((0, .4, 0)): fale(k, (0, 0, -1.0), 2.2, 1.4, .82, 1.3, 0, .1, hinten, ns=5, m=5, sattel=.22, band=(4, 1), stufe=False)
    fale(k, (-1.5, 0, 1.05), 1.15, .8, .52, .7, PI / 2, .08, rundum(1.15), m=3); schutzdach(k, (1.55, 0, 1.05), 1.1, .75, .68, PI / 2, .38, 2, (1,)); keulengestell(k, (1.55, 0, 1.05), -PI / 2, .85); [trommel(k, (q * 1.35, .2, -.05), .95) for q in (1, -1)]; lt(k, (.25, 0, 1.1), .1, T, 'krieger'); lt(k, (-.4, 0, .85), .7, T, 'krieger', 1, HAUT4); lt(k, (.6, 0, .85), -.8, TA3, 'frau', 1, HAUT3); [fahne(k, (q * 1.0, 0, 1.75), 1.9, .6) for q in (1, -1)]; k.mark('spots', (0, 0, 2.85), PI)
def n67_store_0(k):                                                     # Vorräte: zwei Speicher auf Pfählen, Nüsse, Bananen, Tarobeet
    insel(k, 4.4, 2.9); platz(k, (0, 0, .8), 2.8, 1.0); fale(k, (-1.25, 0, -.45), 1.3, 1.0, .5, .82, 0, 0, rundum(1.3), pfahl=.5, m=4, wh=.85, rollen=False, inhalt=False); fale(k, (.3, 0, -.6), .9, .8, .42, .66, 0, 0, rundum(.9), pfahl=.46, m=3, wh=.85, ns=3, rollen=False, inhalt=False, muscheln=False); feld(k, (1.45, 0, -.55), 3, 4, 0, .27); nussberg(k, (-.45, .04, .75), 1.15); nussberg(k, (-.15, .04, .95), .9, (KOK, 0x9a7a3c, 0x8aa648)); [korb(k, (x, .05, z), 1.05, c, SI2) for x, z, c in ((.95, .85, BL3), (1.2, .98, 0xc86a4a), (.7, 1.02, 0x8aa648))]; fischgestell(k, (-1.85, 0, .8), .35, .7, .5)
    lt(k, (.3, 0, .7), .9, T, 'frau', 1, HAUT2); lt(k, (-.85, 0, .85), 1.2, TA3, 'mann', 1, HAUT4); banane(k, (1.0, 0, -1.15), .7); huhn(k, (1.55, 0, .65), -1.); fahne(k, (2.0, 0, 1.15), 1.4, .46); k.mark('spots', (.1, 0, 1.28), PI)
def beil(k, p, ry=0, s=1.):
    """Dechsel mit Basaltklinge"""
    with k.at(p, ry, s, 0, -.35): stange(k, HO3, (0, 0, 0), (0, .5, 0), .018, 4, ende=True); k.beam(LA2, (-.02, .47, 0), (.16, .42, 0), .05, .035, 0); stange(k, ROPE, (-.0, .43, 0), (-.0, .5, 0), .028, 5)
def n67_wood_0(k):                                                      # Holzplatz: Stämme, Kanurumpf mit Dechsel, Kanudach
    insel(k, 4.4, 2.9); schutzdach(k, (-1.25, 0, -.6), 1.6, 1.1, .82, 0, .55, 3, (2,)); brt(k, (-1.25, 0, -.6), 5, .65, 1.15, 0, HO3, HO); stp(k, (.55, 0, -.85), 4, 5, 1.3, .1, 0, 0x97795a, HO3); rumpfbau(k, (.3, 0, .5), PI * 0 + .05, 1.1, 2.1); k.cyl(HO, (1.7, 0, .66), .15, .23, 8); beil(k, (1.66, .22, .66)); [bx(k, HO3, (x, .055, .95 + z), (.1, .02, .05), (0, a, 0)) for x, z, a in ((.0, .05, .4), (.4, .08, 1.2), (.8, .02, 2.), (-.35, .05, .8))]
    lt(k, (.0, 0, .98), PI, T, 'mann', 1, HAUT2); lt(k, (.8, 0, .05), 0, TA3, 'mann', 1, HAUT4); lt(k, (-1.0, 0, .55), .6, T, 'mann'); palme(k, (1.9, 0, -.75), .95, 2.9); palme(k, (-1.95, 0, .85), .8, .3); fahne(k, (2.0, 0, 1.15), 1.4, .46); k.mark('spots', (-.9, 0, 1.28), PI)
def n67_stone_0(k):                                                     # Steinplatz: Basaltsäulen, Korallenblöcke, Schlitten
    insel(k, 4.4, 2.9); basaltsaeulen(k, (-1.35, 0, -.75), 1.15, .1, 12); basaltsaeulen(k, (-.2, 0, -1.0), .75, -.15, 9); [k.rock(c, p, d, 11) for c, p, d in ((LA, (-2.0, .14, -.0), (.3, .32, .3)), (LA2, (.35, .12, -.65), (.24, .26, .22)))]; schutzdach(k, (1.3, 0, -.65), 1.35, 1.0, .74, 0, .48, 2, (1,)); [bx(k, (KO, KO2, KO3)[(i + j) % 3], (1.0 + i * .31 + .15 * (j % 2), j * .19, -.75), (.29, .185, .3)) for j in range(2) for i in range(3 - j)]; bx(k, KO3, (1.35, .0, -.25), (.3, .2, .24), (0, .3, 0))
    with k.at((-.45, 0, .65), .25): [stange(k, HO, (q * .2, .05, -.55), (q * .2, .05, .55), .045, 5, anfang=True, ende=True) for q in (1, -1)]; [bx(k, HO3, (0, .08, z), (.5, .04, .1), ohne=()) for z in (-.35, 0, .35)]; lat(k, [(.13, -.42), (.13, .42)], LA2, 6, (0, .25, 0), rx=PI / 2, cap=LA3); k.add([(math.sin(i / 6 * TAU) * .13, .25 - math.cos(i / 6 * TAU) * .13 * -1, -.42) for i in range(6)], [tuple(range(6))], LA3); [k.rod(ROPE, (q * .22, .1, z), (q * .1, .37, z), .012, 3) for q in (1, -1) for z in (-.2, .2)]; [k.rod(ROPE, (q * .2, .08, .55), (0, .2, .95), .01, 3) for q in (1, -1)]
    lt(k, (-.2, 0, 1.2), .25, T, 'mann', 1, HAUT2); lt(k, (.95, 0, .1), PI + .5, TA3, 'mann', 1, HAUT4); lt(k, (.45, 0, .25), -1.8, T, 'frau', 1, HAUT3); steine(k, [(.3, .85, .1), (1.6, .7, .09), (1.35, .9, .07)], (LA3, KO, LA)); hibiskus(k, (-2.0, 0, .85), .7); fahne(k, (2.02, 0, 1.15), 1.4, .46); k.mark('spots', (.3, 0, 1.28), PI)
def n67_harbor_0(k):                                                    # Hafen: Kai aus Lavastein mit Korallenpflaster, Bootshaus, Stege, Kanus, bündige Treppe ins Wasser
    with k.at((0, 0, -1.55)): insel(k, 4.35, 2.85, ((-.4, -.36, .16, .2), (.4, -.38, .16, .2)))
    see(k); z1 = .275; bx(k, LA2, (0, -.45, -.25), (4.35, .62, 1.05), ohne=(0, 1, 2))
    for j in range(3):
        for i in range(13): o = .5 * (j % 2); x0, x1 = -2.175 + 4.35 * max(0, (i - o) / 12), -2.175 + 4.35 * min(1, (i + 1 - o) / 12); x1 > x0 + .01 and fl(k, (LA, LA2, LA3, LA4)[(i * 3 + j) % 4], [(x0, -.45 + j * .207, z1), (x1, -.45 + j * .207, z1), (x1, -.45 + (j + 1) * .207, z1), (x0, -.45 + (j + 1) * .207, z1)])
    [bx(k, (KO, KO2, KO3)[(i * 2 + j) % 3], (-2.175 + 4.35 * (i + .5) / 11, .17, z), (4.35 / 11 * .97, .035, .335)) for i in range(11) for j, z in enumerate((-.6, -.25, .1))]; [bx(k, (LA3, LA2)[i % 2], (.05, -.45, z1 + .085 + i * .17), (.95, .56 - i * .1, .17), ohne=(0, 3)) for i in range(4)]
    with k.at((-.8, 0, -1.7), PI / 2):
        L, B, h = 1.75, 1.45, 1.0; [stange(k, HO, (x, 0, e * (B / 2 - .04)), (x, h, e * (B / 2 - .08)), .05, 6) for x in (-.8, 0, .8) for e in (1, -1)]; [bx(k, HO2, (0, h - .04, e * (B / 2 - .08)), (L, .07, .07), ohne=()) for e in (1, -1)]; blattdach(k, L, B, h, 1.05, .17, .05, 5, 2, 5, .24, c=1.2, ende=False, band=(4, 1), horn=.16); tapa(k, (-.84, h + .5, 0), .55, .4, -PI / 2); [lg(k, (x, 0, 0), .8, .05, PI / 2, HO2) for x in (-.5, .5)]; kanu(k, (0, .22, 0), PI / 2, .95, T, 0, False)
    fale(k, (1.35, 0, -1.9), 1.25, .95, .5, .8, 0, 0, rundum(1.25), pfahl=.42, m=4, wh=.8, rollen=False, inhalt=False); [steg(k, x, .62, .25, 2.1, (HO3, HO), HO2) for x in (-1.45, 1.45)]; kanu(k, (.12, -.04, 1.55), .05, 1.0, T, 1, False, True); kanu(k, (-2.02, -.04, 1.4), -.03, .62, T, -1, False); fischgestell(k, (1.8, .2, -.5), .1, .6, .52); netrack(k, (.55, .2, -.55), .1, .8, .6); [korb(k, (x, .2, z), .9, c, SI2) for x, z, c in ((-.15, -.45, 0x8fc0c8), (-1.05, -.45, 0xe88a5a))]; nussberg(k, (-1.95, .2, -.5), .8); palme(k, (1.98, 0, -2.65), .95, 2.8); palme(k, (.35, 0, -2.7), .8, 1.4)
    lt(k, (-1.4, .23, .9), 0, T, 'mann', 1, HAUT2); lt(k, (.95, .2, -.1), .3, TA3, 'frau', 1, HAUT3); lt(k, (1.45, .23, 1.4), PI / 2, T, 'mann', 1, HAUT4); [fahne(k, (q * 2.02, .2, .05), 1.45, .5) for q in (1, -1)]; k.mark('spots', (0, .2, -.05), PI)
# ====================================================================== Mauern und Tor
def n67_walls_c(k):                                                     # Eckpfeiler: Lavafuß, Korallensteine, Band in Spielerfarbe, Holzspitzen, Muschel
    k.ao = .6; k.aos = .5; lat(k, [(.44, 0), (.41, .3)], LA2, 9, cap=False); lat(k, [(.41, .3), (.38, .55)], KO2, 9, cap=False); lat(k, [(.395, .55), (.385, .72)], T, 9, cap=False); lat(k, [(.37, .72), (.35, .95), (.4, .97), (.4, 1.05)], [KO, KO3, KO3], 9, cap=SAND2)
    [fl(k, TA, [(math.sin(a - .24) * .39, .57, math.cos(a - .24) * .39), (math.sin(a + .24) * .39, .57, math.cos(a + .24) * .39), (math.sin(a) * .378, .69, math.cos(a) * .378)]) for a in [(i + .5) / 9 * TAU for i in range(9)]]; [spiess(k, math.sin(a) * .28, 1.0, math.cos(a) * .28, .34, .035, math.sin(a) * .14, math.cos(a) * .14) for a in [(i + .5) / 7 * TAU for i in range(7)]]; lat(k, [(.13, 1.05), (.17, 1.14), (.1, 1.26), (0, 1.42)], [KO3, 0xf2c0a4, KO3], 7, cap=False)
def n67_walls_a(k):                                                     # Mauerstück: Lavastein, darauf Korallenblöcke, Holzspitzen
    k.ao = .6; k.aos = .3; H, W = (0, .24, .47, .7), (.38, .36, .34, .31)
    for j in range(3):
        for i in range(3 if j % 2 else 2):
            x0, x1 = ((0, .19), (.19, .56), (.56, .75))[i] if j % 2 else ((0, .375), (.375, .75))[i]
            for e in (1, -1): fl(k, ((LA, LA3, LA2) if j == 0 else (KO2, KO, KO3))[(i + j + (e > 0)) % 3], [(x0, H[j], e * W[j] / 2), (x1, H[j], e * W[j] / 2), (x1, H[j + 1], e * W[j + 1] / 2), (x0, H[j + 1], e * W[j + 1] / 2)][::e])
    [fl(k, T, [(0, .5, e * .1685), (.75, .5, e * .1685), (.75, .61, e * .1665), (0, .61, e * .1665)][::e]) for e in (1, -1)]
    fl(k, SAND2, [(0, .7, .155), (.75, .7, .155), (.75, .7, -.155), (0, .7, -.155)]); [spiess(k, .125 + .25 * i, .66, 0, (.38, .3, .36)[i], .04, 0, .06 * (1 if i % 2 else -1), (HO, HO3)[i % 2]) for i in range(3)]
def n67_gates(k):                                                       # Tor: zwei runde Türme aus Lava und Koralle mit Blattdach, dazwischen ein Kanubug als Sturz
    insel(k, 4.4, 1.5, ()); platz(k, (0, 0, 0), 1.35, 1.35, KO2); k.ao = .8; k.aos = .4
    for q in (1, -1):
        wehrmauer(k, (1.9, 0) if q > 0 else (-2.18, 0), (2.18, 0) if q > 0 else (-1.9, 0), .7, .4, False)
        with k.at((q * 1.45, 0, 0)): lat(k, [(.56, 0), (.53, .4), (.5, .78)], [LA, LA3], 10, cap=False); lat(k, [(.505, .78), (.49, 1.0)], T, 10, cap=False); lat(k, [(.48, 1.0), (.47, 1.15), (.54, 1.18), (.54, 1.27)], [KO, KO3, KO3], 10, cap=SAND2); [fl(k, TA, [(math.sin(a - .2) * .5, .8, math.cos(a - .2) * .5), (math.sin(a + .2) * .5, .8, math.cos(a + .2) * .5), (math.sin(a) * .485, .96, math.cos(a) * .485)]) for a in [(i + .5) / 10 * TAU for i in range(10)]]; [stange(k, HO, (math.sin(a) * .4, 1.25, math.cos(a) * .4), (math.sin(a) * .4, 1.85, math.cos(a) * .4), .032, 5) for a in [(i + .5) / 6 * TAU for i in range(6)]]; lt(k, (0, 1.27, .1), 0, T, 'krieger', .85)
        with k.at((q * 1.45, 1.85, 0)): blattdach(k, .98, .96, 0, .72, .15, .44, 2, 4, 3, .12, muscheln=False, horn=.12, dick=.06)
    [bx(k, HO, (q * .8, 0, 0), (.2, 1.32, .26)) for q in (1, -1)]; [bx(k, c, (q * .8, y, 0), (.21, .07, .27), ohne=()) for q in (1, -1) for y, c in ((.45, TA), (.8, TA))]; S = [(-1.02, 1.62, .03), (-.85, 1.42, .1), (-.45, 1.32, .15), (0, 1.3, .16), (.45, 1.32, .15), (.85, 1.42, .1), (1.02, 1.62, .03)]; n = 7
    for e in (1, -1): V = [(x, y, e * .02) for x, y, w in S] + [(x, y + .2, e * w) for x, y, w in S] + [(x, y + .28, e * w) for x, y, w in S]; [k.add(V[j * n:(j + 2) * n], [(i, i + 1, n + i + 1, n + i)[::e] for i in range(n - 1)], c, mt(c)) for j, c in ((0, HO2), (1, T))]
    k.add([(x, y + .28, w) for x, y, w in S] + [(x, y + .28, -w) for x, y, w in S], [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], HO3); [perle(k, KO3, (x, 1.52, e * .165), .035) for x in (-.4, -.2, 0, .2, .4) for e in (1, -1)]
    with k.part('door', (0, 0, 0)):
        for i in range(7): x = -.6 + i * .2; stange(k, (HO3, SI2, HO)[i % 3], (x, .03, 0), (x, 1.16 + .04 * (i % 2), 0), .098, 6, ende=True, anfang=True)
        for e in (1, -1): [bx(k, T, (0, y, e * .1), (1.36, .11, .025), ohne=()) for y in (.25, .85)]; zack(k, (0, .5, e * .104), 1.3, .16, 0 if e > 0 else PI, 9)
_G = dict(globals()); ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_67|fhome_67_\d(_[bc])?|uniq_67|n67_\w+)$', n)}
