# Volk 59 Māori, frei nach der Geschichte (Aotearoa): Versammlungshäuser mit tiefer Vorhalle, rot bemalten Giebelbrettern und weit ausgestreckten Dachsparren, Schilfwände, silbergraue Schilfdächer; Vorratshäuser auf Pfählen,
# Kochhütten, Kūmara-Hügelbeete und halb eingegrabene Vorratskeller; Pā mit Gräben, Terrassen, Palisaden aus ungleich hohen Pfählen und Kampfständen. Dazu Kohlbäume, Baumfarne, Flachsbüsche, warme Quellen, Drachen aus Rinde.
# Mit Respekt: keine Ahnenfiguren, keine Masken oder Tiki, keine nachgebildeten Schnitzereien. Zu sehen sind nur schlichte, frei erfundene Spiralen (junges Farnblatt), Kerben und Dreiecke.
# Bewusst anders als Volk 5 (Regenwald, Rundhütten), 67 (Palmblattdächer, Strand) und 13. Spielerfarbe in Firstmatte, Türen, gewebten Matten, Umhängen und Fahnen.
from imm import *
from mathutils import Matrix
from nations import qz
from schlank import kiste, stange, schlauch
from tribes import netrack
def bx(k, c, p, d, r=(0, 0, 0), m=None, ohne=(0,)): kiste(k, c, p, d, r, m or mt(c), None, ohne if not (r[0] or r[2]) else ())
def fl(k, c, P, m=None, jit=.03): k.add(P, [tuple(range(len(P)))], c, m or mt(c), jit=jit)      # eine Seite, gegen den Uhrzeigersinn
def two_(k, c, P): n = tuple(range(len(P))); k.add(P, [n, n[::-1]], c, mt(c), jit=.03)
DA, DA2, DA3, DAD = 0xa39d8f, 0x969083, 0xafa99b, 0x5a554d                   # silbergraues Schilfdach
RO, RO2, SW, WE = 0xb23a26, 0x7d2519, 0x251e1c, 0xf6f0e2                     # Ocker-Rot, Schwarz, Weiß
SI, SI2, SI3 = 0xd9c48a, 0xc7b173, 0xe6d6a4                                  # Schilfwände, Flachs
HO, HO2, HO3 = 0x7c5638, 0x543827, 0x9c7650                                  # Hartholz
PA, PA2, PA3 = 0x94826a, 0x7a6953, 0xac9b82                                  # verwitterte Pfähle
WAL, WAL2, ERD, ERD2, GND, WEG = 0x7ba04a, 0x8db256, 0x94744e, 0x7a5c3c, 0x9ab45c, 0xceb588
FA, FA2, FA3, STAM = 0x4d8a44, 0x6aa650, 0x3c7340, 0x4a3a30                  # Farn
DU, GS, GS2, STE, STE2, STE3, BE, EIS = 0x2a201a, 0x2f8a66, 0x5ab892, 0x8f9088, 0x74766f, 0xaaaba2, 0xefe6cc, 0x5c6269
HAUT, HAUT2, HAUT3, HAUT4 = 0xa87148, 0x8c5a38, 0xc08a5e, 0x74492e
# ====================================================================== Muster (flach, Blick +z)
def koru(k, p, s=.1, c=WE, ry=0, d=1, rz=0., n=8, um=1.35, b=.16):
    """Schlichte Farnspirale; p = Mitte, d = Drehsinn"""
    with k.at(p, ry, 1, 0, rz):
        P = [(d * s * .55, -s * 1.1)] + [(d * math.cos(i / n * TAU * um - .5) * (1 - i / n * .82) * s, math.sin(i / n * TAU * um - .5) * (1 - i / n * .82) * s) for i in range(n + 1)]; m = len(P); L, R = [], []
        for i, (x, y) in enumerate(P): (x0, y0), (x1, y1) = P[max(0, i - 1)], P[min(m - 1, i + 1)]; l = math.hypot(x1 - x0, y1 - y0); w = b * s * (1.1 - .4 * i / m); nx, ny = -(y1 - y0) / l * w, (x1 - x0) / l * w; L.append((x + nx, y + ny, 0)); R.append((x - nx, y - ny, 0))
        k.add(L + R, [(i, i + m, i + 1 + m, i + 1) for i in range(m - 1)], c, mt(c), jit=0)
def kerben(k, p, w, h, ry=0, n=6, grund=SW, C=(WE, RO)):
    """Band aus Dreiecken; p = Mitte unten"""
    with k.at(p, ry):
        qd(k, grund, (0, 0, 0), (w, h)); u = w / n
        for i in range(n): x = -w / 2 + i * u; fl(k, C[i % len(C)], [(x + u * .06, h * .08, .004), (x + u * .94, h * .08, .004), (x + u / 2, h * .9, .004)])
def tafel(k, p, w, h, ry=0, art=0):
    """Wandfeld der Vorhalle: 0 rotes Brett mit Spirale, 1 geflochtenes Feld mit Stufenrauten"""
    with k.at(p, ry):
        if art == 0: qd(k, RO2, (0, 0, 0), (w, h)); s = min(w * .33, h * .17); koru(k, (0, h * .7, .005), s, WE, 0, 1); koru(k, (0, h * .3, .005), s, WE, 0, -1, 0, 8); qd(k, SW, (0, 0, .004), (w, h * .06))
        else: qd(k, SI3, (0, 0, 0), (w, h)); [fl(k, c, [(-w * .36, h * y, .004), (0, h * (y - .13), .004), (w * .36, h * y, .004), (0, h * (y + .13), .004)]) for y, c in ((.22, SW), (.5, T), (.78, SW))]
# ====================================================================== Dach und Haus
def dach(k, B, L, h, dh, ov=.2, oz=.14, vz=.14, n=3, first=T, band=(), seg=None, dick=.085):
    """Schilfdach, First entlang z, in Lagen; vorn reicht es um vz, hinten um oz über. Firstmatte mit Zacken in Spielerfarbe"""
    z0, z1 = -L / 2 - oz, L / 2 + vz; sl = dh / (B / 2); X = B / 2 + ov; Y0 = h - sl * ov; H = h + dh; m = seg or max(2, round((z1 - z0) / .6)); q = math.hypot(X, H - Y0); ux, uy = (H - Y0) / q, X / q
    pt = lambda t, o: (X * (1 - t) + ux * o, Y0 + (H - Y0) * t + uy * o)
    for s in (1, -1):
        def F(c, Q, mm=None): fl(k, c, [(s * x, y, z) for x, y, z in (Q if s > 0 else Q[::-1])], mm)
        for j in range(n):
            t0, t1 = j / n - (.04 if j else 0), (j + 1) / n; f = T if j in band else None; oa, ob = dick * (1.1 if j == 0 else 1.), dick * .55; Z = [z0 + (z1 - z0) * i / m for i in range(m + 1)]; J = [k.R(-.02, .02) for _ in Z]
            for i in range(m):
                g = f or (DA, DA2, DA3)[(i * 2 + j + (k.R() < .4)) % 3]; (xa, ya), (xb, yb), (xc, yc) = pt(t0 + J[i], oa), pt(t0 + J[i + 1], oa), pt(t1, ob); F(g, [(xa, ya, Z[i]), (xc, yc, Z[i]), (xc, yc, Z[i + 1]), (xb, yb, Z[i + 1])]); (x0, y0), (x1, y1) = pt(t0 + J[i], 0), pt(t0 + J[i + 1], 0); F(tint(g, .66), [(x0, y0, Z[i]), (xa, ya, Z[i]), (xb, yb, Z[i + 1]), (x1, y1, Z[i + 1])], mt(g))
            (xa, ya), (xc, yc), (x0, y0), (x1, y1) = pt(t0, oa), pt(t1, ob), pt(t0, 0), pt(t1, 0); e = .002 * (j % 2); F(DA2, [(x1, y1, z0 - e), (xc, yc, z0 - e), (xa, ya, z0 - e), (x0, y0, z0 - e)])
        F(DAD, [(X, Y0, z0), (X, Y0, z1), (0, H, z1), (0, H, z0)])
        if first:
            o = dick * 1.0; tm = 1 - max(.13, .16 / q); (xa, ya), (xb, yb) = pt(tm, o), pt(tm - .07, o); top = H + dick * 1.35; mz = max(3, round((z1 - z0) / .26)); w0, w1 = z0 - .015, z1; F(first, [(xa, ya, w0), (0, top, w0), (0, top, w1), (xa, ya, w1)])
            for i in range(mz): a, b = w0 + (w1 - w0) * i / mz, w0 + (w1 - w0) * (i + 1) / mz; F(first, [(xa, ya, a), (xa, ya, b), (xb, yb, (a + b) / 2)])
            F(tint(first, .75), [pt(tm, 0) + (w0,), (0, H, w0), (0, top, w0), (xa, ya, w0)], mt(first))
    return H
def giebelbretter(k, B, h, dh, ov, z, e=1, reich=1, ext=None, w=None, c=RO):
    """Bemalte Giebelbretter; die Enden ragen als ausgestreckte Sparren mit drei Fingern über die Traufe hinaus. reich: 0 glatt, 1 Kerben, 2 dazu Spiralen"""
    sl = dh / (B / 2); X = B / 2 + ov; Y0 = h - sl * ov; H = h + dh; q = math.hypot(X, H - Y0); ca, sa = X / q, (H - Y0) / q; w = w or max(.085, min(.15, B * .085)); ext = max(.12, min(.3, B * .16)) if ext is None else ext; D = .022; lo = -.025
    for s in (1, -1):
        g = lambda t, o: (s * (X - t * ca + o * sa), Y0 + t * sa + o * ca); tt = lambda o: (X + o * sa) / ca
        def brett(A, c_, z_=z, d=D, rand=True):
            P = [g(*a) for a in A]; P = P if s > 0 else P[::-1]; n = len(P); P = P if e > 0 else P                 # von vorn gegen den Uhrzeigersinn
            V = [(x, y, z_ + d) for x, y in P] + [(x, y, z_ - d) for x, y in P]; k.add(V, [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + ([((i + 1) % n, i, n + i, n + (i + 1) % n) for i in range(n)] if rand else []), c_, mt(c_), jit=.03)
        a = -ext * .45; brett([(a, lo), (a, lo + w), (tt(lo + w), lo + w), (tt(lo), lo)], c)
        for i in range(3): y0 = lo + w * (i / 3 + .04); y1 = lo + w * ((i + 1) / 3 - .04); t = -ext * (1. - .12 * abs(i - 1)); brett([(t, y0 + w * .05), (t, y1 - w * .05), (a + .01, y1), (a + .01, y0)], c, z, D * .8)
        zz = z + e * (D + .003)
        def bild(A, c_): P = [g(*a_) + (zz,) for a_ in A]; P = P if s > 0 else P[::-1]; fl(k, c_, P if e > 0 else P[::-1])
        if reich:
            L = tt(lo); n = max(3, round(L / .19)); bild([(a, lo + w * .8), (a, lo + w * .93), (tt(lo + w * .93), lo + w * .93), (tt(lo + w * .8), lo + w * .8)], WE)
            for i in range(n): t0, t1 = L * i / n, L * (i + 1) / n; bild([(t0 + .01, lo + w * .06), ((t0 + t1) / 2, lo + w * .68), (t1 - .01, lo + w * .06)], SW if i % 2 else WE)
        if reich > 1: bild([(a + .012, lo + w * .1), (a + .012, lo + w * .7), (-.012, lo + w * .7), (-.012, lo + w * .1)], SW)
def firstzier(k, y, z, s=1., c=T):
    """Aufsatz am Giebel: schlichtes Brett mit Spirale, darüber ein Federbusch in Spielerfarbe"""
    with k.at((0, y, z), 0, s): bx(k, RO, (0, -.1, 0), (.1, .24, .05)); [koru(k, (0, .03, e * .029), .034, WE, 0 if e > 0 else PI, 1, 0, 6, 1.1, .2) for e in (1, -1)]; lat(k, [(.03, .13), (.07, .2), (.05, .3), (0, .38)], [WE, c, c], 6)
def schilfwand(k, p, L, h, ry=0, pf=True, c=(SI, SI2, SI3, SI)):
    """Wand aus gebündeltem Schilf mit Querlatten und roten Pfosten; Blick +z, p = Mitte unten"""
    with k.at(p, ry):
        m = max(2, round(L / .22)); u = L / m; [qd(k, c[(i * 3 + i // 3) % len(c)], (-L / 2 + (i + .5) * u, 0, .006 * (i % 2)), (u, h)) for i in range(m)]; [bx(k, HO2, (0, h * y, .012), (L, .028, .022), ohne=(3, 4, 5)) for y in (.3, .72)]
        if pf: n = max(1, round(L / .75)); [bx(k, RO2, (-L / 2 + L * (i + .5) / n, 0, .012), (.055, h, .035), ohne=(0, 1, 3)) for i in range(n)]
def fenster(k, p, w=.2, h=.2, ry=0, matte=True):
    """Kleines Fenster mit rotem Rahmen, darüber eine aufgerollte Matte"""
    with k.at(p, ry): pl(k, RO, (0, -.035, 0), (w + .08, h + .07, .02)); qd(k, DU, (0, 0, .024), (w, h)); qd(k, WE, (0, -.026, .0225), (w + .05, .014)); matte and stange(k, T, (-w / 2 - .02, h + .01, .045), (w / 2 + .02, h + .01, .045), .028, 5, m='t', anfang=True, ende=True)
def tuer(k, p, w=.3, h=.52, ry=0, reich=True, c=T):
    """Schiebetür im roten Rahmen, Sturzbrett mit zwei Spiralen"""
    with k.at(p, ry):
        [bx(k, RO, (q * (w / 2 + .035), 0, 0), (.07, h, .06), ohne=(0, 3)) for q in (1, -1)]; bx(k, RO, (0, h, .008), (w + .26, .12 if reich else .07, .07), ohne=(3,)); bx(k, c, (0, 0, 0), (w, h, .03), ohne=(0, 1, 3)); qd(k, WE, (0, h * .74, .0165), (w * .9, .022)); fl(k, SW, [(-w * .3, h * .34, .017), (w * .3, h * .34, .017), (0, h * .62, .017)])
        if reich: [koru(k, (q * w * .32, h + .062, .0465), .036, WE, 0, q, 0, 6, 1.1, .2) for q in (1, -1)]; qd(k, WE, (0, h + .006, .0455), (w + .24, .012))
def whare(k, p, B=1.2, L=1.9, h=.62, dh=.62, ry=0, vor=.4, n=3, reich=1, tx=None, fx=None, hinten=True, ov=.2, oz=.13, vz=.13, first=T, band=(), zier=True, sockel=.05, pfost=False, seite=True, fb=0, seg=None, tc=T):
    """Haus mit Giebel nach +z: Vorhalle der Tiefe vor, bemalte Rückwand mit Tür (tx) und Fenster (fx), Seitenwände aus Schilf, hinten Fenster fb"""
    with k.at(p, ry):
        H = h + dh; zf = L / 2 - vor; tx = -B * .14 if tx is None else tx; fx = B * .26 if fx is None else fx; bx(k, HO2, (0, 0, 0), (B + .06, sockel, L + .06)); y = sockel
        for s in (1, -1): schilfwand(k, (s * B / 2, y, 0), L, h - y, s * PI / 2, seite)
        fl(k, SI2, [(B / 2, y, -L / 2), (-B / 2, y, -L / 2), (-B / 2, h, -L / 2), (0, H, -L / 2), (B / 2, h, -L / 2)]); bx(k, RO2, (0, h - .05, -L / 2 - .012), (B, .055, .03), ohne=(2,)); [bx(k, HO2, (q * B * .25, y, -L / 2 - .01), (.045, h - y, .025), ohne=(0, 1, 2)) for q in (1, -1)]
        if hinten: fenster(k, (fb, y + (h - y) * .42, -L / 2 - .004), .2, .19, PI)
        if L >= 1.5 and h >= .44 and seite: [fenster(k, (s * (B / 2 + .008), y + (h - y) * .4, 0 if round(L / .75) % 2 == 0 else L / round(L / .75) * .5), .24, (h - y) * .34, s * PI / 2) for s in (1, -1)]
        if vor:                                                              # Rückwand der Vorhalle und Innenseiten
            fl(k, RO, [(-B / 2, y, zf), (B / 2, y, zf), (B / 2, h, zf), (0, H, zf), (-B / 2, h, zf)]); w = B / max(3, round(B / .3)); m = round(B / w); hh = h - y - .08
            for i in range(m):
                x = -B / 2 + (i + .5) * w
                if abs(x - tx) > .15 + w * .5 + .03: tafel(k, (x, y + .02, zf + .005), w * .86, hh, 0, i % 2 if reich else 1)
            bx(k, SW, (0, h - .033, zf + .016), (B, .05, .032), ohne=(3, 4, 5)); reich and kerben(k, (0, h - .025, zf + .034), B * .92, .04, 0, max(4, round(B / .16))); [fl(k, SI2, [(-s * (B / 2 - .008), y, zf), (-s * (B / 2 - .008), y, L / 2), (-s * (B / 2 - .008), h, L / 2), (-s * (B / 2 - .008), h, zf)][::-s]) for s in (1, -1)]
            if dh > .5 and reich: [bx(k, WE, (x, h + .02, zf + .008), (.03, dh * (1 - abs(x) / (B / 2)) * .8, .012), ohne=(0, 3)) for x in (-B * .26, -B * .13, B * .13, B * .26)]
        else: fl(k, SI, [(-B / 2, y, zf), (B / 2, y, zf), (B / 2, h, zf), (0, H, zf), (-B / 2, h, zf)]); bx(k, RO2, (0, h - .05, zf + .012), (B, .055, .03), ohne=(3,))
        tuer(k, (tx, y, zf + .012), .28 if B > .8 else .24, min(.52, (h - y) * .82), 0, reich > 0, tc); (fx is not False) and fenster(k, (fx, y + (h - y) * .42, zf + .008), .2 if B > .8 else .15, .19)
        if vor: bx(k, RO, (0, y - .02, L / 2 + .01), (B + .1, .1, .06), ohne=(0,)); reich and kerben(k, (0, y - .008, L / 2 + .042), B, .075, 0, max(4, round(B / .2)))
        dach(k, B, L, h, dh, ov, oz, vz, n, first, band, seg); zg = L / 2 + vz; giebelbretter(k, B, h, dh, ov, zg + .012, 1, reich); giebelbretter(k, B, h, dh, ov, -L / 2 - oz - .025, -1, 0, .06)
        for s in (1, -1):                                                    # Stützbretter unter den Sparren
            bx(k, RO, (s * (B / 2 + .02), 0, zg - .03), (.1, h - .01, .055), ohne=(0,)); reich and [fl(k, c, [(s * (B / 2 + .02) - .04, a * h, zg + .001), (s * (B / 2 + .02) + .04, a * h, zg + .001), (s * (B / 2 + .02), (a + .15) * h, zg + .001)]) for a, c in ((.12, WE), (.34, SW), (.56, WE), (.76, SW))]
        pfost and (bx(k, RO, (0, 0, zg - .05), (.075, H - .06, .06)), [qd(k, c, (0, H * a, zg - .0185), (.075, .06)) for a, c in ((.2, WE), (.35, SW), (.5, WE))]); zier and firstzier(k, H + .1, zg + .012, .8 if B < 1 else 1.1 if B < 1.5 else 1.35)
        return H
def schuppen(k, p, w=1.2, d=.9, h=.62, ry=0, first=T, dh=None, n=2):
    """Offenes Schilfdach auf Pfosten, First entlang x"""
    with k.at(p, ry):
        [stange(k, HO, (q * (w / 2 - .05), 0, e * (d / 2 - .05)), (q * (w / 2 - .05), h + .03, e * (d / 2 - .05)), .036, 5) for q in (1, -1) for e in (1, -1)]; [bx(k, HO2, (0, h - .02, e * (d / 2 - .05)), (w, .05, .05), ohne=()) for e in (1, -1)]; k.st.append(k.st[-1] @ Matrix.Rotation(PI / 2, 4, 'Y')); dh = dh or d * .42; dach(k, d, w, h + .04, dh, .12, .06, .06, n, first, dick=.07); [giebelbretter(k, d, h + .04, dh, .12, e * (w / 2 + .075), e, 0, .08, .07) for e in (1, -1)]; k.st.pop()
def pataka(k, p, ry=0, B=.72, L=.95, hp=.46, s=1., reich=2, leiter=True, h=.4, dh=.42):
    """Vorratshaus auf Pfählen: Holzteller gegen Ratten, bemalte Front, tiefe Vorhalle, Kerbstamm als Leiter"""
    with k.at(p, ry, s):
        [(stange(k, HO, (a * (B / 2 - .07), 0, b * (L / 2 - .1)), (a * (B / 2 - .07), hp, b * (L / 2 - .1)), .048, 6), lat(k, [(.05, hp * .55), (.115, hp * .66), (.05, hp * .72)], HO3, 6, (a * (B / 2 - .07), 0, b * (L / 2 - .1)), cap=False)) for a in (1, -1) for b in (1, -1)]; [bx(k, HO2, (q * (B / 2 - .07), hp - .06, 0), (.08, .08, L + .1), ohne=()) for q in (1, -1)]
        k.st.append(k.st[-1] @ Matrix.Translation((0, hp, 0))); whare(k, (0, 0, 0), B, L, h, dh, 0, .24, 2, reich, 0, False, False, .15, .1, .1, T, (), True, .06, seite=False); kerben(k, (0, -.055, L / 2 + .058), B + .04, .09, 0, 5, RO2, (WE, SW)); k.st.pop()
        if leiter: a, b = V3((.0, 0, L / 2 + .42)), V3((0, hp + .02, L / 2 + .09)); stange(k, HO3, a, b, .045, 6, anfang=True, ende=True); [bx(k, HO2, tuple(a.lerp(b, t) + V3((0, .025, .02))), (.1, .018, .05), ohne=()) for t in (.25, .5, .75)]
def erdkeller(k, p, ry=0, s=1.):
    """Halb eingegrabener Kūmara-Keller: niedriges Dach auf Erdhügel, kleine rote Front"""
    with k.at(p, ry, s):
        lat(k, [(.62, 0), (.52, .12), (.38, .2)], [WAL, WAL2], 9, (0, 0, -.12), cap=WAL2, s=(1, 1, 1.05)); whare(k, (0, .03, 0), .62, .8, .2, .36, 0, 0, 2, 1, 0, False, False, .16, .08, .12, T, (), False, .05, seite=False)
# ====================================================================== Palisaden, Wälle, Hügel
def pfahl(k, x, z, h, w=.12, y=0., c=PA, kopf=False):
    """Pfahl: oben spitz oder mit Kerbe und Knauf"""
    a = w * .5; V = [(x - a, y, z), (x, y, z + a * .85), (x + a, y, z), (x, y, z - a * .85)]
    if kopf: hh = h * .82; V += [(p, y + hh, r) for p, _, r in V[:4]]; k.add(V, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)], c, jit=.06); lat(k, [(a * .55, hh), (a * .5, hh + .05), (a * .92, hh + .08), (a * .8, hh + .19), (0, hh + .25)], [SW, RO, RO2, RO2], 5, (x, y, z), cap=False)
    else: V += [(p, y + h, r) for p, _, r in V[:4]] + [(x, y + h + w * 1.0, z)]; k.add(V, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 8), (5, 6, 8), (6, 7, 8), (7, 4, 8)], c, jit=.06)
HP = (0, .09, .02, .13, .05, .1, -.02, .07)                                  # ungleiche Höhen
def palisade(k, P, h=.5, y=0., st=.15, kopf=5, bund=None, zu=False, latten=True, i0=0):
    """Pfähle entlang des Linienzugs P [(x, z), …], jeder kopf-te höher mit rotem Knauf; außen (rechts der Laufrichtung) eine Querlatte, bund = Spielerfarbe"""
    P = list(P) + ([P[0]] if zu else []); j = i0
    for a, b in zip(P, P[1:]):
        L = math.hypot(b[0] - a[0], b[1] - a[1]); m = max(1, round(L / st)); u = L / m
        for i in range(m): t = (i + .5) / m; gr = kopf and j % kopf == 2; pfahl(k, a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, h + (.26 if gr else HP[j % 8]), u * (1.08 if gr else .92), y, (PA, PA3, PA2, PA)[j % 4], gr); j += 1
        if latten:
            ry = -math.atan2(b[1] - a[1], b[0] - a[0])
            with k.at(((a[0] + b[0]) / 2, y, (a[1] + b[1]) / 2), ry): [bx(k, c, (0, h * f, e * st * .47), (L + .02, .04, .03), ohne=()) for e, f, c in ((1, .62, bund or HO2), (-1, .5, HO2))]
    return j
def ring(rx, rz, n=22, e=2.8, dx=0., dz=0., w=.03, ph=0.):
    """Umriss eines abgerundeten Hügels, vorn beginnend, gegen den Uhrzeigersinn von oben"""
    P = []
    for i in range(n): a = i / n * TAU; s, c = math.sin(a), math.cos(a); r = (abs(s) ** e + abs(c) ** e) ** (-1 / e) * (1 + w * math.sin(a * 3 + ph)); P.append((dx + s * r * rx, dz + c * r * rz))
    return P
def band_(k, A, ya, B, yb, c):
    """Böschung oder Terrasse zwischen den Umrissen A (außen) und B (innen)"""
    n = len(A); [fl(k, c[i % len(c)] if isinstance(c, tuple) else c, [(A[i][0], ya, A[i][1]), (A[(i + 1) % n][0], ya, A[(i + 1) % n][1]), (B[(i + 1) % n][0], yb, B[(i + 1) % n][1]), (B[i][0], yb, B[i][1])]) for i in range(n)]
def deckel(k, A, y, c): fl(k, c, [(x, y, z) for x, z in A])
def rampe(k, a, b, w=.3, yu=0., c=WEG, s=WAL, vorn=True):
    """Aufgang von a nach b (x, y, z), Breite nach vorn; Seiten bis yu hinab"""
    (x0, y0, z0), (x1, y1, z1) = a, b; e = 1 if x1 > x0 else -1; P = [(x0, y0, z0 + w / 2), (x1, y1, z1 + w / 2), (x1, y1, z1 - w / 2), (x0, y0, z0 - w / 2)]; fl(k, c, P[::e] if e > 0 else P[::-1]); fl(k, s, [(x0, yu, z0 + w / 2 + .06), (x1, yu, z1 + w / 2 + .06), (x1, y1, z1 + w / 2), (x0, y0, z0 + w / 2)][::e]); fl(k, ERD, [(x1, yu, z1 + w / 2 + .06), (x1, yu, z1 - w / 2), (x1, y1, z1 - w / 2), (x1, y1, z1 + w / 2)][::e])
    n = max(2, round(math.dist(a, b) / .17)); [bx(k, HO3, (x0 + (x1 - x0) * t, y0 + (y1 - y0) * t - .012, z0 + (z1 - z0) * t), (.035, .03, w * .92), ohne=()) for t in [(i + .5) / n for i in range(n)]]
def wall(k, a, b, h=.3, w=.5, wo=.24, graben=0., c=(WAL, WAL2)):
    """Erdwall von a nach b (x, z); graben = Breite des Grabens an der Außenseite (rechts der Laufrichtung)"""
    L = math.hypot(b[0] - a[0], b[1] - a[1]); ry = -math.atan2(b[1] - a[1], b[0] - a[0]); m = max(1, round(L / .7))
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), ry):
        for i in range(m): x0, x1 = -L / 2 + L * i / m, -L / 2 + L * (i + 1) / m; g = c[i % 2]; [fl(k, g if e > 0 else tint(g, .95), [(x0, 0, e * w / 2), (x1, 0, e * w / 2), (x1, h, e * wo / 2), (x0, h, e * wo / 2)][::e]) for e in (1, -1)]; fl(k, WEG, [(x0, h, wo / 2), (x1, h, wo / 2), (x1, h, -wo / 2), (x0, h, -wo / 2)])
        [fl(k, ERD, [(e * L / 2, 0, w / 2), (e * L / 2, 0, -w / 2), (e * L / 2, h, -wo / 2), (e * L / 2, h, wo / 2)][::e]) for e in (1, -1)]
        if graben: fl(k, ERD2, [(-L / 2, .055, w / 2 + graben), (L / 2, .055, w / 2 + graben), (L / 2, .055, w / 2), (-L / 2, .055, w / 2)])
def kampfstand(k, p, h=1.1, w=.62, ry=0, dach_=False, leiter=True, wache=True, s=1.):
    """Taumaihi: Plattform auf vier schrägen Pfosten mit gewebter Brüstung in Spielerfarbe, Steinhaufen, Leiter hinten"""
    with k.at(p, ry, s):
        W = w / 2; [k.beam(HO, (a * (W + .08), 0, b * (W + .08)), (a * W * .86, h, b * W * .86), .065, .065, 0) for a in (1, -1) for b in (1, -1)]; [k.beam(HO2, (q * (W + .04), h * .28, e * (W + .04)), (-q * (W - .02), h * .74, e * (W - .02)), .035, .035, 0) for q, e in ((1, 1), (-1, -1))]; bx(k, HO3, (0, h, 0), (w + .1, .055, w + .1), ohne=())
        for r in (0, PI / 2, -PI / 2, PI):
            with k.at((0, h + .055, 0), r):
                if r != PI: fl(k, T, [(-W, .02, W + .02), (W, .02, W + .02), (W, .25, W + .02), (-W, .25, W + .02)]); fl(k, SI2, [(W, .02, W + .01), (-W, .02, W + .01), (-W, .25, W + .01), (W, .25, W + .01)]); kerben(k, (0, .17, W + .024), w, .07, 0, 5)
                stange(k, HO, (W, 0, W), (W, .34 if not dach_ else .56, W), .026, 4, ende=True); r != PI and stange(k, RO, (-W, .26, W + .015), (W, .26, W + .015), .022, 4)
        [k.ball(STE, (x, h + .1, z), .05, 0) for x, z in ((-W * .5, W * .5), (-W * .2, W * .62), (-W * .62, W * .15))]; leiter and leiter_(k, (.0, 0, -W - .3), (.0, h + .06, -W - .02), .2); wache and lt(k, (W * .25, h + .055, 0), 0, T, 'krieger', .85)
        if dach_:
            with k.at((0, h + .6, 0)): dach(k, w + .06, w + .06, 0, .34, .12, .1, .1, 2, T, dick=.06); [giebelbretter(k, w + .06, 0, .34, .12, e * (W + .16), e, 1 if e > 0 else 0, .1, .07) for e in (1, -1)]; [fl(k, SI2, [(-W - .03, 0, e * W), (W + .03, 0, e * W), (0, .34, e * W)][::e]) for e in (1, -1)]
def leiter_(k, a, b, w=.2):
    a, b = V3(a), V3(b); [stange(k, HO3, a + V3((q * w / 2, 0, 0)), b + V3((q * w / 2, .1, 0)), .018, 4, ende=True) for q in (1, -1)]; n = max(3, round((b - a).length / .14)); [k.rod(HO3, tuple(a.lerp(b, (i + .5) / n) + V3((-w / 2, 0, 0))), tuple(a.lerp(b, (i + .5) / n) + V3((w / 2, 0, 0))), .013, 3) for i in range(n)]
# ====================================================================== Pflanzen und Tiere
def kohlbaum(k, p, s=1., ry=0):
    """Tī kōuka: gegabelter Stamm, oben Schöpfe aus langen Schwertblättern"""
    with k.at(p, ry, s):
        A = [(-.24, 1.0, .06), (.2, 1.16, -.1), (.05, .92, .26)]; stange(k, 0x8c7a62, (0, 0, 0), (.02, .62, 0), .07, 6, .72)
        for j, a in enumerate(A):
            stange(k, 0x9a876c, (.02, .58, 0), a, .045, 5, .75); x, y, z = a; k.ball(FA3, (x, y + .03, z), .08, 0)
            for i in range(14): t = i / 14 * TAU + j; e = (.95, -.2, .45, .1)[i % 4]; l = .29; dx, dz = math.sin(t), math.cos(t); c = math.cos(e); q = (x + dx * l * c, y + .03 + l * math.sin(e), z + dz * l * c); u = (dz * .02, 0, -dx * .02); m = tuple((q[n] - (x, y + .03, z)[n]) * .55 + (x, y + .03, z)[n] + (0, .03, 0)[n] for n in range(3)); two_(k, (FA, FA2, 0x86b45a)[i % 3], [(x, y + .03, z), (m[0] - u[0], m[1], m[2] - u[2]), q, (m[0] + u[0], m[1], m[2] + u[2])])
def ponga(k, p, s=1., ry=0, n=9, h=.85):
    """Baumfarn: dunkler Stamm, Schirm aus überhängenden Wedeln, in der Mitte eingerollte junge Blätter"""
    with k.at(p, ry, s):
        lat(k, [(.085, 0), (.06, h * .4), (.055, h * .8), (.08, h)], [STAM, tint(STAM, 1.2), 0x6e5238], 6, cap=FA3)
        for i in range(n):
            t = i / n * TAU + .2; x, z = math.sin(t), math.cos(t); r = .52 + .06 * (i % 2); c = (FA, FA2, FA3)[i % 3]; g = lambda q, y, w: ((x * q - z * w, y, z * q + x * w), (x * q + z * w, y, z * q - x * w)); a, b, d = g(.05, h, .02), g(r * .5, h + .15, .095), g(r * .85, h + .06, .075); e = (x * r * 1.12, h - .1, z * r * 1.12); V = [*a, *b, *d, e]; F = [(0, 1, 3, 2), (2, 3, 5, 4), (4, 5, 6)]; k.add(V, F + [f[::-1] for f in F], c, jit=.06)
        [schlauch(k, FA2, [(q * .02, h, 0), (q * .05, h + .2, .02), (q * .09, h + .24, .02), (q * .1, h + .19, .02)], [.016, .014, .014, .008], 4) for q in (1, -1)]
def farn(k, p, s=1., n=6):
    with k.at(p, k.R(0, 6), s):
        for i in range(n): t = i / n * TAU; x, z = math.sin(t), math.cos(t); c = (FA, FA2)[i % 2]; V = [(0, .02, 0), (x * .13 - z * .045, .13, z * .13 + x * .045), (x * .27, .09, z * .27), (x * .13 + z * .045, .13, z * .13 - x * .045)]; two_(k, c, V)
def flachs(k, p, s=1.):
    """Harakeke: Büschel aus aufrechten Schwertblättern, dunkler Blütenstängel"""
    with k.at(p, k.R(0, 6), s):
        for i in range(8): t = i / 8 * TAU; x, z = math.sin(t), math.cos(t); r = (.1, .2)[i % 2]; l = (.42, .32)[i % 2]; two_(k, (0x5f8f58, 0x7ba86a, 0x4f7d50)[i % 3], [(x * .03 - z * .025, 0, z * .03 + x * .025), (x * r * .5 - z * .022, l * .7, z * r * .5 + x * .022), (x * r * 1.2, l, z * r * 1.2), (x * .03 + z * .025, 0, z * .03 - x * .025)])
        stange(k, 0x4a2a20, (0, .1, 0), (.03, .62, 0), .012, 4); [k.cone(0xa03a28, (.03 + q * .03, .5 + i * .05, 0), .018, .06, 4) for i, q in enumerate((1, -1, 1))]
def kuri(k, p, ry=0, s=1., c=0xf0e6d4, c2=0x6a4a34):
    """Kurī: kleiner stämmiger Hund mit buschigem Schwanz und spitzen Ohren"""
    with k.at(p, ry, s): [k.rod(c, (x, 0, z), (x, .13, z), .024, 4) for x in (.045, -.045) for z in (.09, -.1)]; k.blob(c, (0, .17, 0), (.075, .07, .15), 0, .02); k.blob(c2, (.02, .2, -.04), (.066, .05, .07), 0, .02); k.rod(c, (0, .2, .12), (0, .24, .24), .055, 5, .55); [k.cone(c2, (q * .034, .255, .14), .022, .055, 3) for q in (1, -1)]; k.rod(c, (0, .2, -.14), (0, .31, -.2), .035, 5, .4)
# ====================================================================== Beiwerk
def lt(k, p, ry=0, c=T, art='mann', s=1., haut=HAUT):
    """Zierfigur: mann, frau (langes Haar, Umhang), krieger (Taiaha, Federn)"""
    with k.at(p, ry, s):
        lat(k, [(.088, 0), (.07, .15)], SI3 if c != SI3 else SW, 7, cap=False); [fl(k, SW, [(math.sin(a - .16) * .0885, .01, math.cos(a - .16) * .0885), (math.sin(a + .16) * .0885, .01, math.cos(a + .16) * .0885), (math.sin(a) * .076, .13, math.cos(a) * .076)]) for a in (0, 1.57, 3.14, 4.71)]; lat(k, [(.078, .14), (.09, .2), (.06, .35)], c, 7, m=mt(c)); k.ball(haut, (0, .4, .004), .055, 0); k.ball(SW, (0, .42, -.014), (.056, .046, .05), 0)
        if art == 'frau': lat(k, [(.03, .3), (.05, .42)], SW, 5, (0, 0, -.035), cap=False); lat(k, [(.058, .425), (.057, .443)], T if c != T else WE, 7, cap=False)
        else: k.ball(SW, (0, .475, -.012), .026, 0); two_(k, SW, [(-.004, .47, -.03), (.012, .47, -.03), (.03, .57, -.05), (.01, .58, -.05)]); two_(k, WE, [(.01, .58, -.05), (.03, .57, -.05), (.03, .61, -.056)])
        if art == 'krieger': stange(k, HO, (.105, 0, .05), (.105, .5, .05), .011, 4); lat(k, [(.012, .5), (.028, .53), (.012, .56)], RO, 5, (.105, 0, .05), cap=False); k.cone(HO2, (.105, .55, .05), .02, .1, 4)
def fahne(k, p, h=1.5, w=.52, hh=.36, d=None):
    """Mast mit wehender Fahne: weiße Farnspirale, Endfeld mit Dreiecken"""
    x, y, z = p; d = d or (-1 if x > .9 else 1); stange(k, HO, p, (x, y + h, z), .024, 5); lat(k, [(.02, -.02), (.05, .02), (.02, .09)], [RO, WE], 6, (x, y + h, z), cap=False); k.cone(BE, (x, y + h + .06, z), .022, .1, 5); t = y + h - .06; f = lambda u: (x + d * w * u, z + math.sin(u * 4.4) * .03 * u); X = [f(0), f(.33), f(.66), f(.82), f(1)]
    for i in range(4): (a, b), (c, e) = X[i], X[i + 1]; two_(k, T if i < 3 else SW, [(a, t - hh, b), (c, t - hh, e), (c, t, e), (a, t, b)])
    (a, b), (c, e) = X[3], X[4]
    for q in (1, -1):
        for i in range(3): V = [(a, t - hh * i / 3, b + q * .004), (a, t - hh * (i + 1) / 3, b + q * .004), (c, t - hh * (i + .5) / 3, e + q * .004)]; fl(k, RO if i % 2 else WE, V if (d > 0) == (q > 0) else V[::-1])
        koru(k, (x + d * w * .4, t - hh * .5, f(.4)[1] + q * .024), hh * .3, WE, 0 if q > 0 else PI, 1, PI / 2 * d * q, 8)
def pfosten(k, p, h=.9, s=1., knauf=T):
    """Roter Pfosten mit Kerbbändern, oben Federkranz"""
    with k.at(p, 0, s): bx(k, RO, (0, 0, 0), (.1, h, .1)); [bx(k, c, (0, h * y, 0), (.108, .045, .108), ohne=()) for y, c in ((.3, SW), (.36, WE), (.62, SW), (.68, WE))]; lat(k, [(.05, 0), (.085, .05), (.03, .13)], [WE, knauf], 6, (0, h, 0), cap=False)
def matte(k, p, w=.7, d=.45, ry=0, c=T, c2=SI3):
    """Geflochtene Matte auf dem Boden"""
    with k.at(p, ry): bx(k, c2, (0, .045, 0), (w, .024, d)); qz(k, c, (0, .076, 0), (w * .8, d * .62)); [qz(k, SW, (x, .081, 0), (.035, d * .62)) for x in (-w * .22, w * .22)]
def kete(k, p, s=1., voll=0xb8643a):
    """Flachskorb mit Kūmara"""
    lat(k, [(.085, 0), (.12, .1), (.11, .17)], [SI2, SI], 7, p, k.R(), 0x5a4030, s=s); x, y, z = p; voll and [k.ball(tint(voll, k.R(.9, 1.15)), (x + a * s, y + .17 * s, z + b * s), (.055 * s, .036 * s, .036 * s), 0) for a, b in ((.03, .02), (-.045, .015), (0, -.045))]
def puke(k, p, nx=4, nz=2, ry=0, d=.27):
    """Kūmara-Beet: runde Erdhügel in versetzten Reihen mit Ranken"""
    with k.at(p, ry):
        for i in range(nx):
            for j in range(nz): x, z = (i - (nx - 1) / 2) * d + (.5 * d if j % 2 else 0) - .25 * d, (j - (nz - 1) / 2) * d; lat(k, [(.13, .03), (.09, .09), (0, .115)], [ERD2, ERD], 7, (x, 0, z)); lat(k, [(.0, .1), (.075, .13), (0, .17)], [FA, FA2], 5, (x, 0, z), k.R())
def fischgestell(k, p, ry=0, w=.9, h=.62):
    """Trockengestell mit aufgespaltenen Fischen und Aalen"""
    with k.at(p, ry): [stange(k, HO, (q * w / 2, 0, 0), (q * w / 2, h + .05, 0), .026, 5, ende=True) for q in (1, -1)]; [stange(k, HO3, (-w / 2 - .05, y, 0), (w / 2 + .05, y, 0), .016, 4, anfang=True, ende=True) for y in (h, h * .55)]; [two_(k, (0xd8c4a4, 0xb9c4c8, 0xcaa88a)[i % 3], [(x - .02, y - .02, .02), (x - .04, y - .14, .02), (x - .025, y - .22, .02), (x + .025, y - .22, .02), (x + .04, y - .14, .02), (x + .02, y - .02, .02)]) for y in (h, h * .55) for i, x in enumerate([-w / 2 + .12 + j * (w - .24) / 5 for j in range(6)]) if not (y < h and i % 2)]
def waffengestell(k, p, ry=0, w=.8):
    """Gestell mit Taiaha und Tewhatewha"""
    with k.at(p, ry):
        [stange(k, HO2, (q * w / 2, 0, 0), (q * w / 2, .46, 0), .03, 5, ende=True) for q in (1, -1)]; stange(k, HO3, (-w / 2 - .05, .42, 0), (w / 2 + .05, .42, 0), .022, 5, anfang=True, ende=True)
        for i in range(4):
            x = -w / 2 + w * (i + .6) / 4.2; stange(k, HO, (x, 0, .13), (x, .74, -.05), .014, 4); a = V3((x, .74, -.05))
            if i % 2: fl(k, HO2, [(x, .62, -.02), (x + .1, .64, -.02), (x + .09, .73, -.045), (x, .78, -.05)]); fl(k, HO2, [(x, .78, -.055), (x + .09, .73, -.05), (x + .1, .64, -.025), (x, .62, -.025)])
            else: lat(k, [(.014, -.06), (.035, -.02), (.014, .02)], [RO, WE], 5, tuple(a), cap=False); k.cone(HO2, tuple(a), .022, .13, 4)
def ziel(k, p, ry=0):
    """Wurfziel: runde geflochtene Matte mit Ringen an zwei Pfosten"""
    with k.at(p, ry): [k.beam(HO, (q * .24, 0, .0), (q * .2, .78, -.03), .045, .045, 0) for q in (1, -1)]; k.beam(HO, (0, 0, -.34), (0, .5, -.06), .04, .04, 0); [lat(k, [(0, -.002), (r, 0), (r, .05 + i * .012)][i > 0:], c, 12, (0, .43, -.02), rx=PI / 2 - .12, cap=c) for i, (r, c) in enumerate(((.28, SI2), (.22, T), (.14, WE), (.07, RO)))]; stange(k, HO, (.07, .47, .03), (.12, .56, .34), .01, 4); stange(k, HO, (-.1, .36, .03), (-.13, .43, .32), .01, 4)
def quelle(k, p, r=.45, dampf=True):
    """Warme Quelle: Becken aus Sinter, türkisgrünes Wasser, Dampf"""
    x, y, z = p; n = 9; P = [(math.sin(i / n * TAU) * (1 + .12 * math.sin(i * 2.3)), math.cos(i / n * TAU) * (1 + .1 * math.cos(i * 1.7))) for i in range(n)]
    with k.at(p, 0, r): S = lambda q, h: [(a * q, h, b * q) for a, b in P]; A, B, C, D = S(1.18, 0), S(1.08, .22), S(.9, .24), S(.84, .15); [k.add(U + V, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], c, jit=.06) for U, V, c in ((A, B, STE3), (B, C, 0xe8dcc4), (C, D, 0xe0a860))]; fl(k, 0x62c4bc, D); fl(k, 0xa8e4da, [(a * .5, .16, b * .5) for a, b in P])
    if dampf: k.mark('smoke', (x, y + .3, z)); [k.ball(0xf2f6f4, (x + a * r, y + b, z + c * r), q, 0) for a, b, c, q in ((-.2, .26, .1, .055), (.12, .36, -.1, .07), (-.05, .5, 0, .05))]
def drachen(k, p, s=1., ry=0, h=.9):
    """Manu tukutuku: Vogeldrachen aus Rinde und Schilf auf einer Stange"""
    x, y, z = p
    with k.at(p, ry): stange(k, HO, (0, 0, 0), (0, h, 0), .02, 5)
    with k.at((x, y + h, z), ry, s, -.35): two_(k, T, [(0, .26, 0), (-.12, .16, 0), (-.52, .2, 0), (-.46, .02, 0), (-.1, -.02, 0), (0, -.22, 0), (.1, -.02, 0), (.46, .02, 0), (.52, .2, 0), (.12, .16, 0)]); [fl(k, WE, [(q * .16, .03, e * .006), (q * .3, .04, e * .006), (q * .23, .15, e * .006)][::e * q]) for q in (1, -1) for e in (1, -1)]; [two_(k, SW, [(q * .5 - .012, .02, 0), (q * .5 + .012, .02, 0), (q * .5 + .02, -.14, 0), (q * .5 - .02, -.14, 0)]) for q in (1, -1)]; [two_(k, (RO, WE)[i % 2], [(-.03, -.22 - i * .09, 0), (.03, -.22 - i * .09, 0), (0, -.3 - i * .09, 0)]) for i in range(3)]
def zaun(k, P, h=.3, st=.13):
    """Niedriger Zaun aus Mānuka-Stangen"""
    for a, b in zip(P, P[1:]):
        L = math.hypot(b[0] - a[0], b[1] - a[1]); m = max(1, round(L / st)); [stange(k, (PA3, HO3)[i % 2], (a[0] + (b[0] - a[0]) * (i + .5) / m, 0, a[1] + (b[1] - a[1]) * (i + .5) / m), (a[0] + (b[0] - a[0]) * (i + .5) / m, h * (1 + .15 * (i % 3 - 1)), a[1] + (b[1] - a[1]) * (i + .5) / m), .016, 3, .6) for i in range(m)]; k.rod(HO2, (a[0], h * .6, a[1]), (b[0], h * .6, b[1]), .013, 4)
def feuer(k, p, s=.75): feuerstelle(k, p, s)
def platz(k, p, w, d, y=.052):
    """Festgetretener Vorplatz, unregelmäßiger Rand"""
    x, _, z = p; n = 14; P = ring(w / 2, d / 2, n, 3.2, x, z, .025, 1.); fl(k, WEG, [(a, y, b) for a, b in P]); fl(k, tint(WEG, 1.07), [(x + (a - x) * .62, y + .008, z + (b - z) * .62) for a, b in P])
def kanurumpf(k, p, ry=0, s=1., L=1.5, fertig=False):
    """Kanurumpf auf Rollhölzern, aus dem Stamm gehauen"""
    with k.at(p, ry, s):
        [lg(k, (x, 0, 0), .5, .05, PI / 2, HO2) for x in (-L * .28, L * .28)]; n = 6; S = [(-1, .02, .16), (-.7, .13, .06), (-.25, .18, .02), (.25, .18, .02), (.7, .13, .06), (1, .02, .16)]
        for q in (1, -1): V = [(x * L / 2, .2 + y, q * w * .45) for x, w, y in S] + [(x * L / 2, .32 + y * .8, q * w) for x, w, y in S]; F = [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)]; k.add(V, F + [f[::-1] for f in F], HO3 if not fertig else RO, jit=.05)
        fl(k, HO2, [(x * L / 2, .215 + y, w * .45) for x, w, y in S] + [(x * L / 2, .215 + y, -w * .45) for x, w, y in S[::-1]]); V = [(x * L / 2, .1 + y * 1.1, 0) for x, w, y in S]; [k.add(V + [(x * L / 2, .2 + y, q * w * .45) for x, w, y in S], [(i, i + 1, n + i + 1, n + i)[::q] for i in range(n - 1)], tint(HO3 if not fertig else RO, .85), jit=.05) for q in (1, -1)]
def waka(k, p, ry=0, s=1.):
    """Kleines Kanu mit rotem Rumpf, bemalten Bordbrettern und aufragendem Heck"""
    with k.at(p, ry, s):
        S = [(-1, .02, .12), (-.8, .11, .05), (-.4, .19, 0), (.1, .2, 0), (.55, .16, .02), (.85, .09, .07), (1.02, .02, .14)]; n = len(S)
        for q in (1, -1):
            for w0, y0, w1, y1, c in ((.0, -.12, .75, .02, HO2), (.75, .02, 1., .14, RO)): V = [(q * w * w0, y0 + y, z) for z, w, y in S] + [(q * w * w1, y1 + y, z) for z, w, y in S]; F = [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)]; k.add(V, F + [f[::-1] for f in F], c, jit=.04)
            k.tube(T, [(q * w * 1.02, .15 + y, z) for z, w, y in S], .02, 4, 't')
        fl(k, HO3, [(w * .7, .02 + y, z) for z, w, y in S[::-1]] + [(-w * .7, .02 + y, z) for z, w, y in S]); [bx(k, HO3, (0, .1, z), (.36, .025, .08), ohne=()) for z in (-.35, .1, .5)]
        two_(k, RO, [(0, .1, -.97), (0, .55, -1.12), (0, .6, -1.03), (0, .2, -.84)]); [two_(k, WE, [(x, .3, -1.0), (x, .42, -1.045), (x, .4, -.97)]) for x in (.004, -.004)]; two_(k, RO, [(0, .14, .95), (0, .2, 1.22), (0, .3, 1.24), (0, .27, .98)])
# ====================================================================== Haupthallen
def hall_0_59(k):                                                       # Lager: Haus des Rangatira, Schlafhaus, Vorratshaus, Kochhütte, Beete
    bod(k, 5.9, 5.9, GND); platz(k, (.1, 0, 1.0), 3.2, 2.9); whare(k, (-.35, 0, -1.25), 1.75, 2.5, .72, .86, 0, .6, 4, 2, pfost=True, oz=.16)
    whare(k, (-2.05, 0, .55), .85, 1.15, .42, .46, PI / 2 - .15, .26, 2, 1, zier=False); pataka(k, (1.75, 0, -1.35), -.25, .82, 1.1, .52); schuppen(k, (1.95, 0, .55), 1.05, .85, .58, -PI / 2 + .1); feuer(k, (1.9, 0, .5), .9); [kete(k, (2.35, 0, z)) for z in (.15, .85)]
    puke(k, (-1.75, 0, 2.05), 5, 2, .12); fischgestell(k, (1.75, 0, 1.75), -.6); kohlbaum(k, (-2.35, 0, -1.7), 1.25, .4); ponga(k, (2.45, 0, -2.35), 1.1); farn(k, (-2.35, 0, -.55), 1.2); flachs(k, (.95, 0, -2.45), 1.1); [farn(k, p) for p in ((2.6, 0, -1.4), (-1.55, 0, -2.6), (-2.6, 0, 1.4))]
    lt(k, (.35, 0, 1.0), .5, T, 'krieger'); lt(k, (-.6, 0, 1.45), .9, 0x7a4a34, 'frau', 1, HAUT3); lt(k, (1.3, 0, .95), -1.9, T, 'frau', 1, HAUT2); kuri(k, (-.05, 0, 1.75), 1.2); [fahne(k, (q * 1.0 - .35, 0, .55), 1.75) for q in (1, -1)]; k.mark('spots', (.3, 0, 2.3), PI)
def marae_wall(k, A=2.6, h=.34, tor=.62, st=.17):
    """Palisade um den Hof, vorn offen"""
    palisade(k, [(-tor, A), (-A + .3, A), (-A, A - .3), (-A, -A + .3), (-A + .3, -A), (A - .3, -A), (A, -A + .3), (A, A - .3), (A - .3, A), (tor, A)][::-1], h, .02, st)
def torbogen(k, p, w=1.0, h=1.25, ry=0, s=1.):
    """Eingang: zwei rote Pfosten, Sturzbrett mit Spiralen, Federn"""
    with k.at(p, ry, s):
        [bx(k, RO, (q * w / 2, 0, 0), (.13, h, .13)) for q in (1, -1)]; [bx(k, c, (q * w / 2, h * y, 0), (.138, .05, .138), ohne=()) for q in (1, -1) for y, c in ((.25, SW), (.32, WE), (.6, SW), (.67, WE))]; bx(k, RO, (0, h, 0), (w + .5, .2, .1), ohne=()); P = [(-w / 2 - .25, h + .2), (w / 2 + .25, h + .2), (w * .22, h + .33), (-w * .22, h + .33)]; V = [(x, y, .04) for x, y in P] + [(x, y, -.04) for x, y in P]; k.add(V, [(0, 1, 2, 3), (7, 6, 5, 4), (1, 5, 6, 2), (3, 2, 6, 7), (0, 3, 7, 4)], RO2, jit=.03)
        for e in (1, -1):
            ry_ = 0 if e > 0 else PI; [koru(k, (x, h + .1, e * .054), .062, WE, ry_, q * e, 0, 8) for x, q in ((-w * .36, 1), (w * .36, -1))]; [fl(k, c, [(x - .07, h + .03, e * .054), (x + .07, h + .03, e * .054), (x, h + .17, e * .054)][::e]) for x, c in ((-.1, SW), (.1, SW))]; qd_(k, T, (0, h + .22, e * .045), (w * .3, .08), ry_)
        lat(k, [(.03, 0), (.07, .06), (.05, .16), (0, .24)], [WE, T, T], 6, (0, h + .33, 0))
def qd_(k, c, p, d, ry=0):
    with k.at(p, ry): qd(k, c, (0, 0, 0), d)
def hall_1_59(k):                                                       # Dorf: Versammlungshaus auf Erdstufe, Seitenhäuser, Vorratshaus, Palisade hinten
    bod(k, 5.9, 5.9, GND); platz(k, (0, 0, 1.35), 3.0, 2.6); O, I = ring(1.55, 1.95, 18, 4, 0, -1.0, .01), ring(1.4, 1.8, 18, 4, 0, -1.0, .01); band_(k, O, 0, I, .2, (WAL, WAL2)); deckel(k, I, .2, WEG); [bx(k, HO3, (0, .0 + i * .07, 1.12 - i * .1), (.7, .07, .14), ohne=(0,)) for i in range(3)]
    k.st.append(k.st[-1] @ Matrix.Translation((0, .2, 0))); whare(k, (0, 0, -1.0), 2.05, 3.1, .86, 1.02, 0, .75, 4, 2, pfost=True, oz=.18, band=(0,)); k.st.pop()
    whare(k, (-2.2, 0, .65), 1.0, 1.35, .5, .55, PI / 2, .3, 3, 1); pataka(k, (2.15, 0, -.75), -PI / 2 + .35, .85, 1.15, .55); whare(k, (2.2, 0, 1.0), .9, 1.15, .46, .5, -PI / 2, .28, 2, 1, zier=False); palisade(k, [(-2.65, -.6), (-2.65, -2.5), (-2.4, -2.7), (2.4, -2.7), (2.65, -2.5), (2.65, -1.7)][::-1], .55, .02, .19)
    puke(k, (-1.75, 0, 2.3), 4, 2, 0); schuppen(k, (1.95, 0, 2.25), .95, .72, .52, 0); feuer(k, (1.95, 0, 2.25), .8); kohlbaum(k, (-2.15, 0, -1.45), 1.3, 1.2); ponga(k, (2.2, 0, -2.2), 1.15); [farn(k, p, 1.1) for p in ((1.75, 0, -2.4), (-1.75, 0, -.3), (1.7, 0, .35))]; flachs(k, (-2.5, 0, 1.75), 1.); [pfosten(k, (q * .85, 0, 1.45), .75) for q in (1, -1)]
    lt(k, (.2, 0, 1.65), .2, T, 'krieger'); lt(k, (-.55, 0, 1.95), .8, SI3, 'frau', 1, HAUT3); lt(k, (.8, 0, 2.15), -1.3, 0x7a4a34, 'mann', 1, HAUT4); lt(k, (1.35, 0, 1.75), .6, T, 'frau', 1, HAUT2); [fahne(k, (q * 1.45, 0, 1.45), 1.95, .56, .4) for q in (1, -1)]; k.mark('spots', (0, 0, 2.6), PI)
def hall_2_59(k):                                                       # Stadt: großes Versammlungshaus mit zwei Flügelhäusern, Speisehaus, zwei Vorratshäuser, Eingang mit Sturzbrett
    bod(k, 5.9, 5.9, GND); platz(k, (0, 0, 1.55), 3.2, 2.4); O, I = ring(2.45, 1.75, 24, 5, 0, -1.05, .006), ring(2.28, 1.58, 24, 5, 0, -1.05, .006); band_(k, O, 0, I, .26, (WAL, WAL2)); deckel(k, I, .26, WEG); [bx(k, HO3, (0, i * .087, .94 - i * .11), (1.1, .087, .15), ohne=(0,)) for i in range(3)]; [bx(k, STE3, (q * .68, 0, .78), (.16, .36, .42)) for q in (1, -1)]
    k.st.append(k.st[-1] @ Matrix.Translation((0, .26, -.0))); whare(k, (0, 0, -1.0), 2.05, 2.95, 1.05, 1.18, 0, .8, 5, 2, pfost=True, oz=.16, band=(1,)); [whare(k, (q * 1.62, 0, -1.25), .92, 1.95, .66, .62, 0, .42, 3, 2, tx=-.1, fx=.24, ov=.13, oz=.12) for q in (1, -1)]; k.st.pop()
    whare(k, (-2.15, 0, 1.35), .95, 1.35, .52, .55, PI / 2, .3, 3, 1); pataka(k, (2.2, 0, 1.15), -PI / 2, .85, 1.1, .5); [pfosten(k, (q * 1.15, 0, .98), .85) for q in (1, -1)]; torbogen(k, (0, 0, 2.55), 1.0, 1.0); palisade(k, [(-2.72, 2.05), (-2.55, 2.55), (-.62, 2.55)], .36, .02, .17); palisade(k, [(.62, 2.55), (2.55, 2.55), (2.72, 2.05)], .36, .02, .17, i0=3)
    kohlbaum(k, (2.55, 0, -2.45), 1.15, .5); ponga(k, (-2.55, 0, -2.5), 1.0); [flachs(k, p, .95) for p in ((-2.65, 0, .55), (2.65, 0, .35))]; [farn(k, p, 1.) for p in ((-1.6, 0, .95), (1.6, 0, 2.2))]
    lt(k, (.3, 0, 1.55), .2, T, 'krieger'); lt(k, (-.35, 0, 1.75), .5, SI3, 'frau', 1, HAUT3); lt(k, (.95, 0, 1.7), -1.0, T, 'frau', 1, HAUT4); lt(k, (-1.05, 0, 1.6), 1.1, 0x7a4a34, 'mann', 1, HAUT2); [fahne(k, (q * 1.45, 0, 1.6), 2.15, .6, .42) for q in (1, -1)]; k.mark('spots', (0, 0, 2.1), PI)
# ====================================================================== Wohnhäuser
def fhome_59_0(k):                                                      # a: niedriges Schlafhaus mit Beet
    bod(k, 2.9, 2.9, GND); platz(k, (.1, 0, .75), 1.5, 1.1); whare(k, (-.25, 0, -.4), 1.15, 1.5, .46, .56, 0, .34, 3, 1); puke(k, (-.75, 0, 1.0), 2, 2, 0, .25); kete(k, (.62, 0, .55)); feuer(k, (.65, 0, 1.0), .7); ponga(k, (1.05, 0, -.8), .85); farn(k, (1.1, 0, .1)); farn(k, (-1.15, 0, -1.15), .9); lt(k, (.2, 0, 1.05), -1.4, T, 'frau', 1, HAUT3); k.mark('spots', (.1, 0, 1.2), PI)
def fhome_59_0_b(k):                                                    # b: Haus quer mit Kochhütte
    bod(k, 2.9, 2.9, GND); platz(k, (.1, 0, .6), 1.7, 1.2); whare(k, (-.2, 0, -.65), 1.05, 1.7, .44, .52, PI / 2, .34, 3, 1); schuppen(k, (.85, 0, .75), .75, .7, .5, 0, SI2); feuer(k, (.85, 0, .75), .7); fischgestell(k, (-.8, 0, .85), .35, .7, .5); flachs(k, (-1.15, 0, .3), .85); kohlbaum(k, (1.1, 0, -.95), .85); farn(k, (-1.15, 0, -1.15)); lt(k, (.25, 0, .55), 1.1, T, 'mann', 1, HAUT2); k.mark('spots', (.0, 0, 1.15), PI)
def fhome_59_0_c(k):                                                    # c: Schlafhaus mit Erdkeller
    bod(k, 2.9, 2.9, GND); platz(k, (0, 0, .7), 1.6, 1.1); whare(k, (-.5, 0, -.45), 1.0, 1.35, .44, .5, .12, .3, 3, 1, zier=False); erdkeller(k, (.8, 0, -.45), -.25, .85); puke(k, (.75, 0, .9), 3, 2, 0, .24); kete(k, (.15, 0, .55), .9); zaun(k, [(-1.25, .5), (-1.2, 1.15), (-.55, 1.25)], .28); farn(k, (-1.1, 0, -1.2)); ponga(k, (.4, 0, -1.15), .75); lt(k, (-.35, 0, .85), .9, T, 'frau', 1, HAUT4); k.mark('spots', (.0, 0, 1.2), PI)
def fhome_59_1(k):                                                      # a: Haus mit tiefer Vorhalle und Vorratshaus
    bod(k, 2.95, 2.95, GND); platz(k, (0, 0, .85), 1.8, 1.0); whare(k, (-.45, 0, -.4), 1.3, 1.75, .6, .68, 0, .46, 3, 2); pataka(k, (.85, 0, -.55), -.12, .62, .85, .42); puke(k, (.9, 0, .85), 3, 2, 0, .24); farn(k, (-1.2, 0, .75)); flachs(k, (1.15, 0, .3), .75); lt(k, (-.05, 0, .95), .4, T, 'mann'); lt(k, (.3, 0, 1.15), -1.1, SI3, 'frau', 1, HAUT3); k.mark('spots', (0, 0, 1.2), PI)
def fhome_59_1_b(k):                                                    # b: zwei Häuser im Winkel
    bod(k, 2.95, 2.95, GND); platz(k, (.1, 0, .65), 1.6, 1.3); whare(k, (.05, 0, -.72), 1.15, 2.1, .58, .64, PI / 2, .42, 3, 2); whare(k, (-.85, 0, .6), .8, 1.05, .44, .46, .0, .26, 2, 1, zier=False); feuer(k, (.55, 0, .6), .75); matte(k, (.35, 0, 1.05), .55, .36, .3); kete(k, (.95, 0, .85)); kohlbaum(k, (1.12, 0, .2), .8, 1.); farn(k, (1.15, 0, 1.1), .85); farn(k, (-1.2, 0, -.55), .85); lt(k, (.05, 0, .65), 1.4, T, 'frau', 1, HAUT2); k.mark('spots', (.1, 0, 1.2), PI)
def fhome_59_1_c(k):                                                    # c: Weberhaus mit Flachs
    bod(k, 2.95, 2.95, GND); platz(k, (.3, 0, .75), 1.7, 1.1); whare(k, (.25, 0, -.45), 1.35, 1.6, .58, .7, 0, .5, 3, 2, tx=.2, fx=-.36); schuppen(k, (-.95, 0, .35), .7, .8, .52, PI / 2, T); [flachs(k, p, .85) for p in ((-1.1, 0, -.75), (-.8, 0, -1.15), (1.2, 0, .55))]
    with k.at((-.95, 0, .35), PI / 2 - .2): [stange(k, HO, (q * .2, 0, 0), (q * .2, .42, 0), .02, 4, ende=True) for q in (1, -1)]; two_(k, T, [(-.18, .12, 0), (.18, .12, 0), (.18, .38, 0), (-.18, .38, 0)]); two_(k, SW, [(-.18, .06, 0), (.18, .06, 0), (.18, .12, 0), (-.18, .12, 0)])
    lt(k, (-.5, 0, .5), -1.6, SI3, 'frau', 1, HAUT3); lt(k, (.45, 0, .95), .3, T, 'frau', 1, HAUT4); kete(k, (.95, 0, 1.0), .9, 0xe8dcb4); farn(k, (-1.1, 0, 1.15), .85); k.mark('spots', (.1, 0, 1.2), PI)
def fhome_59_2(k):                                                      # a: großes Haus mit geschnitzter Front, Hofzaun
    bod(k, 2.95, 2.95, GND); platz(k, (0, 0, .95), 1.9, .9); whare(k, (0, 0, -.35), 1.6, 1.95, .76, .84, 0, .56, 4, 2, pfost=True, band=(0,)); palisade(k, [(-.45, 1.28), (-1.3, 1.28), (-1.3, .3)][::-1], .28, .02, .17); palisade(k, [(.45, 1.28), (1.3, 1.28), (1.3, .3)], .28, .02, .17, i0=2); ponga(k, (1.18, 0, -1.1), .8); flachs(k, (-1.15, 0, .95), .7); farn(k, (1.05, 0, .95), .8); lt(k, (.25, 0, 1.0), .2, T, 'krieger', 1, HAUT2); k.mark('spots', (0, 0, 1.2), PI)
def fhome_59_2_b(k):                                                    # b: langes Haus quer, Vorratshaus davor
    bod(k, 2.95, 2.95, GND); platz(k, (.2, 0, .7), 1.7, 1.2); whare(k, (-.05, 0, -.68), 1.35, 2.25, .7, .76, PI / 2, .55, 4, 2, band=(0,)); pataka(k, (-.85, 0, .72), .0, .66, .85, .42); matte(k, (.45, 0, .75), .7, .42); [pfosten(k, (1.2, 0, z), .6, .8) for z in (.3, 1.1)]; kete(k, (.0, 0, .4), .9); farn(k, (1.2, 0, .7), .8); farn(k, (-1.25, 0, .15), .8); lt(k, (.4, 0, 1.1), PI, T, 'frau', 1, HAUT3); lt(k, (.75, 0, .4), -.5, 0x7a4a34, 'mann', 1, HAUT4); k.mark('spots', (.15, 0, 1.25), PI)
def fhome_59_2_c(k):                                                    # c: Doppelhaus, zwei Giebel nebeneinander
    bod(k, 2.95, 2.95, GND); platz(k, (0, 0, .85), 2.0, 1.0); whare(k, (-.62, 0, -.5), 1.05, 1.7, .66, .7, 0, .46, 3, 2, tx=-.16, fx=.24, ov=.14, band=(0,)); whare(k, (.68, 0, -.35), .95, 1.35, .54, .56, 0, .36, 3, 1, tx=.15, fx=-.24, ov=.14); schuppen(k, (-.85, 0, .88), .75, .6, .46, 0, SI2); feuer(k, (-.85, 0, .88), .65); puke(k, (.85, 0, .95), 3, 2, 0, .24); farn(k, (1.2, 0, -1.2)); kohlbaum(k, (.25, 0, -1.2), .8, 2.); lt(k, (.05, 0, .85), -.6, T, 'mann', 1, HAUT2); k.mark('spots', (.1, 0, 1.2), PI)
# ====================================================================== eigenes Gebäude: Pā
def uniq_59(k):                                                         # Pā: Hügel in drei Stufen mit Gräben und Palisaden, Zickzack-Aufgang vorn, oben zwei Häuser und ein Kampfstand
    k.ao = .95; k.aos = .5; n = 24; e = 2.7; R = lambda a: ring(a, a - .1, n, e, 0, -.16, .012, .7)
    A0, A1, G1, G2 = R(2.16), R(1.86), R(1.68), R(1.52); band_(k, A0, -.02, A1, .42, (WAL, WAL2)); band_(k, A1, .42, G1, .42, WEG); band_(k, G1, .42, R(1.62), .3, ERD); band_(k, R(1.62), .3, G2, .3, ERD2)
    B1, H1, H2 = R(1.32), R(1.16), R(1.04); band_(k, G2, .3, B1, .98, (WAL2, WAL)); band_(k, B1, .98, H1, .98, WEG); band_(k, H1, .98, H2, .87, ERD2); C1 = R(.88); band_(k, H2, .87, C1, 1.5, (WAL, WAL2)); deckel(k, C1, 1.5, WEG)
    def zeile(r, y, h, auf, st, i0): P = ring(r, r - .1, 40, e, 0, -.16, .012, .7); Q = P[auf[0]:40 - auf[1]]; palisade(k, Q[::1], h, y, st, 5, None, False, True, i0)
    zeile(1.77, .4, .4, (8, 3), .19, 0); zeile(1.24, .96, .36, (4, 7), .18, 3); zeile(.8, 1.48, .3, (6, 2), .17, 1)
    rampe(k, (-.85, .02, 2.03), (.72, .42, 1.76), .3, 0., WEG, WAL); rampe(k, (.6, .42, 1.34), (-.62, .98, 1.2), .27, .3, WEG, WAL2); rampe(k, (-.52, .98, .86), (.36, 1.5, .76), .24, .87, WEG, WAL)
    k.st.append(k.st[-1] @ Matrix.Translation((0, 1.5, 0))); whare(k, (-.27, 0, -.2), .56, .72, .34, .42, .06, .22, 2, 1, ov=.13, hinten=True); whare(k, (.44, 0, -.42), .4, .42, .3, .36, -.1, .16, 2, 1, ov=.12, zier=False, fx=False, tx=0); k.st.pop(); kampfstand(k, (.46, 1.5, .17), .92, .42, 0, True, True, True, .95); torbogen(k, (.78, .42, 1.6), .42, .6, PI / 2, .8)
    [lt(k, p, a, T, 'krieger', .8, h) for p, a, h in (((.05, .42, 1.53), 0, HAUT2), ((-.95, .98, .75), -.8, HAUT), ((1.05, .98, .6), 1., HAUT4))]; lt(k, (-.02, 1.5, .36), .2, SI3, 'frau', .8, HAUT3); [farn(k, p, .85) for p in ((-1.72, .02, 1.5), (1.95, .02, 1.1), (1.98, .02, -1.55), (-1.98, .02, -1.5))]; [fahne(k, (q, y, z), h_, .42, .3) for q, y, z, h_ in ((-.68, 1.5, .33, 1.3), (1.3, .42, 1.2, 1.0), (-1.3, .42, 1.1, 1.05))]; k.mark('spots', (-.3, 0, 2.15), PI)
# ====================================================================== Militär
def uebpfahl(k, p, h=.62):
    """Übungspfahl, mit Flachs umwickelt"""
    x, y, z = p; stange(k, HO, p, (x, y + h, z), .05, 6, ende=True); lat(k, [(.07, h * .3), (.085, h * .4), (.085, h * .72), (.07, h * .82)], [SI2, T, SI2], 7, p, cap=SI2)
def n59_barracks_0(k):                                                  # Haus der Krieger mit Übungsplatz
    bod(k, 4.45, 4.45, GND); platz(k, (.3, 0, .8), 3.0, 2.3); whare(k, (-.1, 0, -1.2), 1.45, 2.9, .66, .76, PI / 2, .55, 4, 2, band=(0,)); [uebpfahl(k, (x, 0, .75)) for x in (-1.1, -.35, .4)]; waffengestell(k, (1.45, 0, .1), -.25); waffengestell(k, (-1.75, 0, .2), PI / 2 + .1, .7); [palisade(k, P, .42, .02, .17) for P in ([(-2.0, 1.95), (-2.0, .95)],)]
    lt(k, (-1.05, 0, 1.2), PI, T, 'krieger'); lt(k, (-.3, 0, 1.25), PI, SW, 'krieger', 1, HAUT2); lt(k, (.95, 0, 1.0), -.8, T, 'krieger', 1, HAUT4); ponga(k, (1.9, 0, -.55), .9); farn(k, (1.95, 0, .75)); [fahne(k, (q * 2.0, 0, 2.0), 1.6) for q in (1, -1)]; k.mark('spots', (.2, 0, 1.9), PI)
def n59_barracks_1(k):                                                  # Kriegshof: großes Haus auf Erdstufe, Quartier, Kampfstand, Palisade mit Eingang
    bod(k, 4.45, 4.45, GND); platz(k, (.1, 0, .85), 2.4, 2.0); O, I = ring(2.02, .95, 20, 6, 0, -1.18, .004), ring(1.92, .85, 20, 6, 0, -1.18, .004); band_(k, O, 0, I, .14, (WAL, WAL2)); deckel(k, I, .14, WEG); k.st.append(k.st[-1] @ Matrix.Translation((0, .14, 0))); whare(k, (.05, 0, -1.2), 1.4, 3.3, .8, .92, PI / 2, .65, 4, 2, band=(0,)); k.st.pop()
    whare(k, (-1.5, 0, .65), 1.0, 1.35, .56, .6, PI / 2, .34, 3, 1); kampfstand(k, (1.65, 0, .35), 1.15, .62, 0, True); palisade(k, [(-2.08, 1.55), (-2.08, 2.05), (-.55, 2.05)], .5, .02, .17); palisade(k, [(.55, 2.05), (2.08, 2.05), (2.08, 1.0)], .5, .02, .17, i0=3); torbogen(k, (0, 0, 2.05), .9, .98); [uebpfahl(k, (x, 0, .55)) for x in (-.35, .35)]; waffengestell(k, (1.45, 0, 1.45), -.35)
    lt(k, (-.35, 0, 1.0), PI, T, 'krieger'); lt(k, (.4, 0, 1.0), PI, SW, 'krieger', 1, HAUT2); lt(k, (.75, 0, 1.45), -.7, T, 'krieger', 1, HAUT4); [fahne(k, (q * .72, 0, 2.05), 1.75) for q in (1, -1)]; k.mark('spots', (0, 0, 1.65), PI)
def n59_range_0(k):                                                     # Wurfplatz: offene Halle, drei Matten als Ziel
    bod(k, 4.45, 4.45, GND); platz(k, (.45, 0, .25), 2.9, 3.2); whare(k, (-1.4, 0, -.75), 1.15, 2.1, .58, .64, 0, .45, 3, 1); [ziel(k, (x, 0, -1.6)) for x in (-.1, .75, 1.6)]; [lt(k, (x, 0, 1.0), PI, c, a, 1, h) for x, c, a, h in ((.05, T, 'mann', HAUT4), (.8, SI3, 'frau', HAUT3), (1.5, T, 'mann', HAUT2))]
    with k.at((-1.35, 0, 1.05), .25): [stange(k, HO2, (q * .32, 0, 0), (q * .32, .4, 0), .026, 5, ende=True) for q in (1, -1)]; stange(k, HO3, (-.38, .37, 0), (.38, .37, 0), .02, 4, anfang=True, ende=True); [stange(k, (HO, HO3)[i % 2], (-.27 + i * .09, 0, .14), (-.27 + i * .09, .72, -.05), .011, 4, .5) for i in range(7)]
    flachs(k, (-2.0, 0, .75), .9); farn(k, (1.95, 0, -.6)); ponga(k, (1.95, 0, .3), .75); kete(k, (-.6, 0, 1.45)); [fahne(k, (x, 0, 2.0), 1.55) for x in (-.55, 2.0)]; k.mark('spots', (.7, 0, 1.75), PI)
def n59_range_1(k):                                                     # Schützengraben: gedeckter Laufgraben mit Brustwehr aus Flachsmatten, Musketen, Pulverhaus
    bod(k, 4.45, 4.45, GND); platz(k, (.6, 0, .35), 2.7, 3.2); whare(k, (-1.35, 0, -.95), 1.3, 2.1, .72, .8, 0, .5, 4, 2, band=(0,)); schuppen(k, (.75, 0, -1.65), 2.4, .62, .78, 0, T); [ziel(k, (x, 0, -1.6)) for x in (0, .75, 1.5)]; kampfstand(k, (-1.55, 0, 1.0), .95, .6)
    for x0, x1 in ((-.55, .35), (.85, 1.85)): wall(k, (x0, .62), (x1, .62), .2, .34, .16); [bx(k, SI2 if i % 2 else SI, (x0 + (i + .5) * (x1 - x0) / 4, .2, .62), ((x1 - x0) / 4 * .96, .17, .13)) for i in range(4)]; bx(k, T, ((x0 + x1) / 2, .37, .62), (x1 - x0, .025, .15), ohne=())
    [lt(k, (x, 0, .95), PI, c, a, 1, h) for x, c, a, h in ((-.1, T, 'mann', HAUT2), (.6, 0x2c3c5c, 'mann', HAUT), (1.35, T, 'frau', HAUT4))]
    with k.at((1.85, 0, 1.3), -PI / 2 + .3): [stange(k, HO2, (q * .3, 0, 0), (q * .3, .42, 0), .026, 5, ende=True) for q in (1, -1)]; stange(k, HO3, (-.36, .39, 0), (.36, .39, 0), .02, 4, anfang=True, ende=True); [(stange(k, 0x6a4426, (-.2 + i * .13, 0, .14), (-.2 + i * .13, .3, .04), .02, 4), stange(k, EIS, (-.2 + i * .13, .25, .055), (-.2 + i * .13, .68, -.06), .012, 4, ende=True)) for i in range(4)]
    [cask_(k, (x, 0, z)) for x, z in ((-.65, 1.55), (-.35, 1.7))]; farn(k, (2.0, 0, -.6)); [fahne(k, (x, 0, 2.02), 1.65) for x in (-.75, 2.02)]; k.mark('spots', (.6, 0, 1.75), PI)
def cask_(k, p, s=1.): lat(k, [(.1, 0), (.125, .1), (.125, .17), (.1, .27)], [HO, T, HO], 8, p, cap=HO3, s=s); [lat(k, [(.128, y), (.128, y + .018)], EIS, 8, p, cap=False, s=s) for y in (.07, .18)]
def n59_stable_0(k):                                                    # Haus der Läufer: keine Pferde; Laufbahn, Umhänge am Gestell, Hunde
    bod(k, 4.45, 4.45, GND); platz(k, (.1, 0, .8), 3.4, 2.2); whare(k, (-.45, 0, -1.2), 1.3, 2.6, .6, .68, PI / 2, .5, 3, 2); hundehaus(k, (1.6, 0, -1.1), -.2); umhaenge(k, (-1.55, 0, .45), .35); [pfosten(k, (x, 0, z), .55, .9) for x, z in ((-.7, .35), (1.4, .35), (1.4, 1.5), (-.7, 1.5))]; [bx(k, SI3, (x, .06, .92), (.05, .012, .9), ohne=(0,)) for x in (-.35, 1.05)]
    kuri(k, (1.55, 0, -.35), .6); kuri(k, (1.95, 0, -.15), -1.2, .9, 0x4a3628, 0xf0e6d4); lt(k, (.1, 0, .75), PI / 2, T, 'mann', 1, HAUT2); lt(k, (.55, 0, 1.15), PI / 2, SI3, 'mann', 1, HAUT4); lt(k, (-1.15, 0, .85), 2.4, T, 'frau', 1, HAUT3); farn(k, (2.0, 0, .75)); flachs(k, (-1.95, 0, 1.2), .9); [fahne(k, (q * 2.0, 0, 2.02), 1.55) for q in (1, -1)]; k.mark('spots', (0, 0, 1.85), PI)
def hundehaus(k, p, ry=0):
    with k.at(p, ry): whare(k, (0, 0, 0), .7, .8, .3, .4, 0, .2, 2, 0, 0, False, False, .14, .08, .1, T, (), False); 
def umhaenge(k, p, ry=0, n=3):
    """Gestell mit Umhängen: Spielerfarbe, Flachs, Kiwifedern"""
    with k.at(p, ry):
        w = n * .34; [stange(k, HO, (q * w / 2, 0, 0), (q * w / 2, .62, 0), .028, 5, ende=True) for q in (1, -1)]; stange(k, HO3, (-w / 2 - .06, .58, 0), (w / 2 + .06, .58, 0), .02, 5, anfang=True, ende=True)
        for i in range(n):
            x = -w / 2 + (i + .5) * w / n; c = (T, SI3, 0x6e4a30)[i % 3]; two_(k, c, [(x - .13, .58, .024), (x - .15, .2, .05), (x + .15, .2, .05), (x + .13, .58, .024)]); kerben(k, (x, .13, .052), .3, .07, 0, 4); fl(k, SW, [(x + .15, .13, .05), (x - .15, .13, .05), (x - .15, .2, .05), (x + .15, .2, .05)]); [fl(k, SW if c != SW else WE, [(x + a - .008, .5, .031), (x + a, .32, .047), (x + a + .008, .5, .031)]) for a in (-.08, 0, .08)]
def n59_stable_1(k):                                                    # Hof der Elitekrieger: großes Haus, Quartier der Läufer, Umhanghaus, Muschelhorn-Posten
    bod(k, 4.45, 4.45, GND); platz(k, (.1, 0, .8), 2.6, 2.5); whare(k, (0, 0, -1.3), 1.45, 3.4, .78, .88, PI / 2, .62, 4, 2, band=(0,)); whare(k, (-1.55, 0, .65), 1.0, 1.5, .56, .6, PI / 2, .36, 3, 1); schuppen(k, (1.55, 0, .45), 1.35, .75, .72, PI / 2, T); umhaenge(k, (1.55, 0, .45), -PI / 2, 3); hundehaus(k, (1.6, 0, 1.6), -PI / 2 + .3); kuri(k, (.95, 0, 1.55), -.9); [pfosten(k, (x, 0, z), .7) for x, z in ((-.65, -.25), (.75, -.25), (-.65, 1.85), (.65, 1.95))]; waffengestell(k, (-1.45, 0, 1.75), .2, .8)
    lt(k, (.05, 0, .45), .1, T, 'krieger'); lt(k, (.4, 0, .95), -.6, T, 'krieger', 1, HAUT4); lt(k, (-.35, 0, 1.15), 1., 0x7a4a34, 'mann', 1, HAUT2); farn(k, (-2.0, 0, -.35)); farn(k, (2.0, 0, -.4)); [fahne(k, (q * 2.05, 0, 2.05), 1.65) for q in (1, -1)]; k.mark('spots', (0, 0, 1.65), PI)
WARE = ('kumara', 'fisch', 'stein', 'flachs', 'hut')
def stand59(k, p, ry=0, art=0, dach_=True):
    """Marktstand: niedriger Tisch unter Mattendach, dahinter der Händler; Kunden stehen davor (+z)"""
    with k.at(p, ry):
        bx(k, HO3, (0, .24, 0), (.86, .045, .34), ohne=()); [bx(k, HO, (q * .36, 0, e * .12), (.05, .24, .05)) for q in (1, -1) for e in (1, -1)]; two_(k, T, [(-.42, .08, .176), (.42, .08, .176), (.42, .26, .176), (-.42, .26, .176)]); kerben(k, (0, .08, .18), .84, .06, 0, 6)
        if art == 0: [kete(k, (x, .285, 0), .8, c) for x, c in ((-.26, 0xb8643a), (0, 0xd8a85a), (.26, 0x8a3a4a))]
        elif art == 1: [k.blob(c, (-.3 + i * .15, .31, .0), (.045, .028, .12), 0, .02) for i, c in enumerate((0x9ab4bc, 0xb9c4c8, 0x7a98a4, 0xc4b49a, 0x9ab4bc))]
        elif art == 2: [k.rock(c, (x, .32, z), r, 8) for x, z, r, c in ((-.28, 0, .075, GS), (-.1, .05, .055, GS2), (.05, -.04, .065, GS))]; [k.cone(GS2, (.2 + i * .08, .285, 0), .022, .12, 4) for i in range(3)]
        elif art == 3: [stange(k, c, (-.3 + i * .2, .325, -.12), (-.3 + i * .2, .325, .12), .05, 6, m=mt(c), anfang=True, ende=True) for i, c in enumerate((SI3, T, WE, SI2))]
        else: [lat(k, [(.13, 0), (.07, .015), (.065, .08)], [SI2, T, SI2][i % 2:i % 2 + 1] * 2, 8, (-.26 + i * .26, .285, 0), cap=SI) for i in range(3)]
        lt(k, (0, 0, -.34), 0, SI3 if art % 2 else 0x7a4a34, 'frau' if art % 2 else 'mann', 1, (HAUT3, HAUT, HAUT4, HAUT2, HAUT)[art])
        if dach_: [stange(k, HO, (q * .46, 0, z), (q * .46, h, z), .022, 4) for q in (1, -1) for z, h in ((-.55, .72), (.2, .92))]; V = [(-.52, .7, -.62), (.52, .7, -.62), (.52, .95, .3), (-.52, .95, .3)]; fl(k, SI2, [(x, y - .012, z) for x, y, z in V]); [fl(k, T if i % 2 == 0 else SI3, [(-.52 + i * .208, .7, -.62), (-.52 + i * .208, .95, .3), (-.312 + i * .208, .95, .3), (-.312 + i * .208, .7, -.62)]) for i in range(5)]
def n59_market_0(k):                                                    # Tauschplatz: Halle, drei Stände, Fischgestell
    bod(k, 4.45, 4.45, GND); platz(k, (0, 0, .75), 3.4, 2.7); whare(k, (0, 0, -1.4), 1.2, 2.7, .6, .66, PI / 2, .5, 3, 2); stand59(k, (-1.5, 0, .1), PI / 2, 0); stand59(k, (1.5, 0, .1), -PI / 2, 3); stand59(k, (-1.5, 0, 1.4), PI / 2, 2); fischgestell(k, (1.75, 0, 1.45), PI / 2 - .2); [kete(k, (x, 0, z)) for x, z in ((1.2, 1.75), (1.45, 1.95))]; [ballen(k, (-2.0, 0, z), .8, SI3) for z in (.72,)]
    lt(k, (-.75, 0, .15), -PI / 2, T, 'frau', 1, HAUT2); lt(k, (.75, 0, .2), PI / 2, T, 'mann', 1, HAUT4); lt(k, (-.2, 0, 1.4), -PI / 2, SI3, 'mann'); farn(k, (1.95, 0, -1.9)); kohlbaum(k, (-1.9, 0, -1.75), .95); [fahne(k, (q * 2.05, 0, 2.05), 1.5) for q in (1, -1)]; k.mark('spots', (.1, 0, 1.95), PI)
def n59_market_1(k):                                                    # Markt der Stadt: hohe offene Halle, vier Stände, Kanu mit Fracht, Vorratshaus
    bod(k, 4.45, 4.45, GND); platz(k, (0, 0, .7), 3.8, 2.9); W, D, h = 2.6, 1.15, .88
    with k.at((-.55, 0, -1.4)):
        bx(k, HO2, (0, 0, 0), (W + .06, .06, D + .06)); [bx(k, RO, (x, .06, e * (D / 2 - .07)), (.1, h - .06, .1)) for x in (-1.22, -.41, .41, 1.22) for e in (1, -1)]; [bx(k, c, (x, .3 + i * .07, D / 2 - .07), (.108, .045, .108), ohne=()) for x in (-1.22, -.41, .41, 1.22) for i, c in enumerate((SW, WE))]; [bx(k, RO2, (0, h, e * (D / 2 - .07)), (W + .1, .08, .1), ohne=()) for e in (1, -1)]; kerben(k, (0, h + .005, D / 2 - .016), W, .07, 0, 14); [kete(k, (x, .06, -.15), 1.1, c) for x, c in ((-.85, 0xb8643a), (-.6, 0xd8a85a), (.75, 0xe8dcb4))]; [ballen(k, (x, .06, -.1), 1., SI3) for x in (.0, .3)]
        k.st.append(k.st[-1] @ Matrix.Rotation(PI / 2, 4, 'Y')); dach(k, D, W, h + .08, .8, .2, .13, .13, 4, T, (0,)); [(giebelbretter(k, D, h + .08, .8, .2, e * (W / 2 + .145), e, 2), fl(k, SI2, [(-D / 2, h + .08, e * W / 2), (D / 2, h + .08, e * W / 2), (0, h + .88, e * W / 2)][::e]), kerben(k, (0, h + .1, e * (W / 2 + .006)), D * .7, .1, 0 if e > 0 else PI, 6)) for e in (1, -1)]; firstzier(k, h + .98, W / 2 + .145, 1.1); k.st.pop()
    pataka(k, (1.7, 0, -1.35), 0, .8, 1.05, .52); [stand59(k, p, a, i) for p, a, i in (((-1.6, 0, .25), PI / 2, 1), ((1.6, 0, .25), -PI / 2, 0), ((-1.6, 0, 1.45), PI / 2, 3), ((1.6, 0, 1.45), -PI / 2, 2))]; waka(k, (0, .1, .35), .25, .62); [kete(k, (x, .16, z), .7, c) for x, z, c in ((.04, .4, 0xb8643a), (-.03, .18, 0xd8a85a))]
    lt(k, (-.85, 0, .85), -2.0, T, 'frau', 1, HAUT3); lt(k, (.85, 0, 1.0), 1.2, SI3, 'mann', 1, HAUT2); lt(k, (.1, 0, 1.5), .4, T, 'mann', 1, HAUT4); [fahne(k, (q * 2.08, 0, 2.08), 1.6) for q in (1, -1)]; k.mark('spots', (0, 0, 1.95), PI)
KRAUT = (0x3f8a48, 0xf2c84a, 0x6aa650, 0xe8e2f0)
def kraeuter(k, p, w=1.1, d=.5, ry=0): beet(k, p, w, d, max(3, round(w / .24)), ry, KRAUT, STE2)
def n59_temple_0(k):                                                    # Haus der Heilerin an der warmen Quelle
    bod(k, 4.45, 4.45, GND); whare(k, (-.75, 0, -.95), 1.35, 2.1, .62, .72, 0, .5, 3, 2); heil(k, (-.75, 1.0, .125), .11); quelle(k, (1.1, 0, .2), .62); quelle(k, (1.75, 0, -.75), .36); quelle(k, (.75, .03, -.75), .28, False); [k.rock(STE, p, r, 9) for p, r in (((1.85, .05, .25), .14), ((.35, .05, .6), .11), ((1.35, .08, -1.15), .2))]; kraeuter(k, (-1.35, 0, 1.15), 1.2, .5); trockengestell(k, (.75, 0, 1.5), .1)
    ponga(k, (1.85, 0, -1.7), 1.2); ponga(k, (.7, 0, -1.8), .85, 1.); [farn(k, p) for p in ((-1.95, 0, -.4), (1.95, 0, 1.0), (-1.9, 0, -1.8))]; lt(k, (-.3, 0, .7), .9, SI3, 'frau', 1, HAUT3); lt(k, (.05, 0, 1.1), -.8, T, 'frau', 1, HAUT4); [fahne(k, (q * 2.0, 0, 2.02), 1.5) for q in (1, -1)]; k.mark('spots', (-.1, 0, 1.8), PI)
def trockengestell(k, p, ry=0):
    """Kräuterbündel an der Stange"""
    with k.at(p, ry): [stange(k, HO, (q * .4, 0, 0), (q * .4, .62, 0), .024, 5, ende=True) for q in (1, -1)]; stange(k, HO3, (-.46, .58, 0), (.46, .58, 0), .016, 4, anfang=True, ende=True); [lat(k, [(.02, .56), (.07, .4), (.0, .3)], c, 5, (-.3 + i * .15, 0, 0), cap=False) for i, c in enumerate((FA, 0xc8d06a, FA2, 0xa8543a, FA3))]
def n59_temple_1(k):                                                    # Badehaus und Heilerhaus der Stadt über drei Sinterterrassen
    bod(k, 4.45, 4.45, GND); platz(k, (-.65, 0, 1.0), 1.9, 2.0); whare(k, (-.85, 0, -1.0), 1.6, 2.35, .84, .92, 0, .6, 4, 2, pfost=True, band=(0,)); heil(k, (-.85, 1.42, .325), .13); Q = lambda x, z, r, h: (lat(k, [(r * 1.12, 0), (r * 1.04, h)], 0xe8dcc4, 11, (x, 0, z), cap=0xe0b070), quelle(k, (x, h - .02, z), r * .82))
    Q(1.35, -1.25, .68, .5); Q(.98, -.1, .58, .26); Q(1.55, .72, .5, .08); [fl(k, 0x8ed8d0, [(x - .1, y0, z0), (x + .1, y0, z0), (x + .08, y1, z1), (x - .08, y1, z1)]) for x, y0, z0, y1, z1 in ((1.12, .24, -.43, .5, -.6), (1.35, .1, .34, .31, .3))]; schuppen(k, (-1.75, 0, .95), .75, .6, .56, PI / 2, T); kraeuter(k, (.45, 0, 1.7), 1.0, .45); trockengestell(k, (-1.4, 0, 1.75), 0); ponga(k, (.45, 0, -1.8), 1.0); ponga(k, (1.95, 0, -.35), .8); [farn(k, p) for p in ((2.0, 0, 1.4), (-1.95, 0, -.4))]; [pfosten(k, (-.85 + q * .62, 0, .72), .65) for q in (1, -1)]
    lt(k, (-.55, 0, 1.15), .3, SI3, 'frau', 1, HAUT3); lt(k, (.2, 0, .95), 1.2, T, 'frau', 1, HAUT2); lt(k, (-1.2, 0, 1.1), 1.4, T, 'mann', 1, HAUT4); [fahne(k, (x, 0, 2.05), 1.6) for x in (-2.02, 2.02)]; k.mark('spots', (-.3, 0, 1.6), PI)
def n59_tower_0(k):                                                     # Kampfstand auf Erdhügel
    bod(k, 2.85, 2.85, GND); O, I = ring(1.12, 1.12, 14, 2.4, 0, -.15), ring(.86, .86, 14, 2.4, 0, -.15); band_(k, O, 0, I, .32, (WAL, WAL2)); deckel(k, I, .32, WEG); kampfstand(k, (0, .32, -.15), 1.35, .74, 0, False); P = ring(.98, .98, 24, 2.4, 0, -.15); palisade(k, P[3:22], .42, .16, .17); [bx(k, HO3, (0, .0 + i * .08, 1.02 - i * .08), (.4, .08, .12), ohne=(0,)) for i in range(4)]; [k.ball(STE, (x, .06, z), .06, 0) for x, z in ((-.95, 1.05), (-.82, 1.12), (-.88, .98))]; farn(k, (1.1, 0, -1.15), .9); fahne(k, (1.15, 0, 1.05), 1.4, .44, .32); k.mark('spots', (0, 0, 1.2), PI)
def n59_tower_1(k):                                                     # Kampfturm der Stadt: zwei Stockwerke, Dach, doppelte Palisade
    bod(k, 2.85, 2.85, GND); O, I = ring(1.2, 1.2, 16, 3, 0, -.12), ring(1.0, 1.0, 16, 3, 0, -.12); band_(k, O, 0, I, .3, (WAL, WAL2)); deckel(k, I, .3, WEG); P = ring(1.06, 1.06, 28, 3, 0, -.12); palisade(k, P[3:26], .5, .2, .165); [bx(k, HO3, (0, .0 + i * .1, 1.12 - i * .09), (.42, .1, .13), ohne=(0,)) for i in range(3)]
    with k.at((0, .3, -.12)):
        w = .86; [k.beam(RO, (a * .5, 0, b * .5), (a * .36, 1.95, b * .36), .085, .085, 0) for a in (1, -1) for b in (1, -1)]
        for r in (0, PI / 2, PI, -PI / 2):
            with k.at((0, 0, 0), r): schilfwand(k, (0, .02, .42), .84, .72, 0, False); bx(k, RO, (0, .74, .44), (.96, .1, .05), ohne=()); kerben(k, (0, .75, .467), .9, .075, 0, 7); r and fenster(k, (0, .3, .432), .16, .18, 0, False)
        tuer(k, (0, .02, .436), .28, .5, 0, True); bx(k, HO3, (0, .8, 0), (1.02, .05, 1.02), ohne=())
    kampfstand(k, (0, 1.15, -.12), .75, .78, 0, True, False, True); leiter_(k, (.36, 1.15, -.12 - .8), (.36, 1.95, -.12 - .43), .18); farn(k, (1.2, 0, -1.2), .8); lt(k, (.55, 0, 1.12), .3, T, 'krieger', 1, HAUT2); fahne(k, (-1.18, 0, 1.1), 1.6, .46, .34); k.mark('spots', (0, 0, 1.28), PI)
# ====================================================================== Werkstätten und Lager
def schleifstein(k, p, ry=0, s=1.):
    with k.at(p, ry, s): k.rock(STE2, (0, .07, 0), .2, 10); bx(k, STE3, (0, .16, 0), (.3, .05, .2), (0, 0, .06)); k.add([(-.08, .235, -.03), (.08, .245, -.03), (.08, .245, .03), (-.08, .235, .03)], [(3, 2, 1, 0)], GS2)
def n59_arms_0(k):                                                      # Waffenwerkstatt: Hartholz schnitzen, Grünstein schleifen, Esse für Gewehrschlösser
    bod(k, 2.85, 2.85, GND); whare(k, (-.6, 0, -.55), 1.05, 1.45, .56, .62, 0, .4, 3, 1); schuppen(k, (.72, 0, -.35), .95, 1.05, .74, 0, T); lat(k, [(.24, 0), (.22, .3), (.1, .42), (.085, 1.45)], [STE2, STE, STE3], 7, (.88, 0, -1.08), cap=DU); bx(k, EMBER, (.88, .1, -.87), (.18, .13, .04), m='g'); k.mark('smoke', (.88, 1.52, -1.08)); k.mark('fire', (.88, .24, -.78)); k.cyl(HO2, (.6, 0, -.25), .1, .2, 7); bx(k, EIS, (.6, .2, -.25), (.11, .08, .22)); schleifstein(k, (.35, 0, .65), .3); waffengestell(k, (-.65, 0, .85), .1, .75); [k.rock(c, p, r, 8) for c, p, r in ((GS, (1.1, .06, .55), .11), (GS2, (1.22, .05, .35), .08))]
    lt(k, (.35, 0, .28), PI * .1, SI3, 'mann', 1, HAUT2); lt(k, (.95, 0, .1), PI, T, 'mann', 1, HAUT4); fahne(k, (1.2, 0, 1.08), 1.4, .44, .32); k.mark('spots', (0, 0, 1.25), PI)
def n59_know_0(k):                                                      # Haus des Wissens: Versammlungshaus, Drachen, Sternenplatz, Wissenskörbe
    bod(k, 2.85, 2.85, GND); whare(k, (-.3, 0, -.5), 1.3, 1.65, .68, .76, 0, .48, 4, 2, band=(0,)); drachen(k, (.95, 0, -.45), .95, -.2, 1.15); [kete(k, (-1.15 + i * .24, 0, .85 + .06 * (i % 2)), .95, c) for i, c in enumerate((None, None, None))]
    fl(k, SW, [(.7 + math.sin(i / 10 * TAU) * .4, .062, .7 + math.cos(i / 10 * TAU) * .4) for i in range(10)]); [k.rock(STE3, (.7 + math.sin(i / 7 * TAU) * .43, .05, .7 + math.cos(i / 7 * TAU) * .43), .065, 8) for i in range(7)]; [k.ball(0xfff0c0, (.7 + x, .08, .7 + z), .022, 0) for x, z in ((-.12, -.1), (.02, -.17), (.1, -.05), (.0, .02), (-.1, .06), (.13, .1), (.02, .14))]
    lt(k, (.05, 0, .8), PI / 2, T, 'mann', 1, HAUT); lt(k, (1.1, 0, .15), -.5, SI3, 'frau', 1, HAUT3); lt(k, (.5, 0, 1.22), PI - .3, 0x7a4a34, 'mann', .72, HAUT2); farn(k, (1.15, 0, -1.15), .9); fahne(k, (-1.2, 0, 1.12), 1.4, .44, .32); k.mark('spots', (.0, 0, 1.25), PI)
def kanone59(k, p, ry=0, s=1.):
    """Schiffsgeschütz auf niedriger Holzlafette"""
    with k.at(p, ry, s): [bx(k, HO, (q * .1, .1, -.05), (.05, .17, .56)) for q in (1, -1)]; [bx(k, HO2, (0, .08, z), (.28, .05, .06), ohne=()) for z in (.14, -.24)]; [lat(k, [(.075, -.02), (.075, .02)], HO3, 8, (q * .17, .075, z), rz=PI / 2, cap=HO2) for q in (1, -1) for z in (.14, -.24)]; lat(k, [(0, -.38), (.04, -.36), (.075, -.3), (.068, .1), (.052, .42), (.068, .44), (.068, .49), (.035, .49), (.033, .4)], [EIS, EIS, EIS, EIS, EIS, tint(EIS, .8), tint(EIS, .8), 0x1a1412], 8, (0, .3, 0), cap=False, rx=PI / 2 - .06); lat(k, [(.078, -.12), (.076, -.04)], T, 8, (0, .3, 0), cap=False, rx=PI / 2 - .06)
def ramme(k, p, ry=0, s=1.):
    """Rammbock: Stamm an Seilen unter einem Gestell mit Mattendach"""
    with k.at(p, ry, s):
        [k.beam(HO, (q * .36, 0, e * .46), (q * .1, .85, e * .46), .07, .07, 0) for q in (1, -1) for e in (1, -1)]; bx(k, HO2, (0, .82, 0), (.1, .08, 1.15), ohne=()); [bx(k, HO2, (q * .33, .06, 0), (.07, .07, 1.2), ohne=()) for q in (1, -1)]; stange(k, HO3, (0, .36, -.6), (0, .36, .78), .085, 7, anfang=True, ende=True); lat(k, [(.1, 0), (.11, .1), (.02, .2)], [STE2, EIS], 7, (0, .36, .72), rx=PI / 2); [k.rod(ROPE, (0, .84, z), (0, .43, z), .014, 3) for z in (-.35, .35)]; [fl(k, T if s_ > 0 else T, [(s_ * .42, .56, -.6), (s_ * .42, .56, .6), (0, .96, .6), (0, .96, -.6)][::-s_]) for s_ in (1, -1)]; [fl(k, SI2, [(s_ * .42, .55, -.6), (s_ * .42, .55, .6), (0, .95, .6), (0, .95, -.6)][::s_]) for s_ in (1, -1)]
def n59_siege_0(k):                                                     # Werkhof: Haus, Rammbock unter Matten, Schiffsgeschütz, Rumpf in Arbeit
    bod(k, 4.45, 4.45, GND); platz(k, (.2, 0, .7), 3.4, 2.5); whare(k, (-.95, 0, -1.3), 1.3, 2.1, .64, .72, PI / 2, .5, 3, 2, band=(0,)); schuppen(k, (1.25, 0, -1.25), 1.6, 1.15, .84, 0, T); ramme(k, (.75, 0, .75), .15, 1.05); kanone59(k, (1.25, 0, -1.1), .35, 1.1); kanone59(k, (1.85, 0, .55), -.25, 1.05); kanurumpf(k, (-1.35, 0, .55), .25, 1.0, 1.35); [k.ball(EIS, p, .055, 0) for p in ((1.6, .055, 1.25), (1.72, .055, 1.25), (1.66, .055, 1.35), (1.66, .14, 1.28))]; stp(k, (-1.55, 0, 1.55), 2, 3, .95, .085, .1, 0x6a5038, HO3); cask_(k, (1.95, 0, -.45))
    lt(k, (-1.35, 0, 1.0), PI, T, 'mann', 1, HAUT2); lt(k, (-.35, 0, 1.15), 1.2, SI3, 'mann', 1, HAUT4); lt(k, (1.45, 0, .95), PI + .4, T, 'mann'); farn(k, (-2.0, 0, -.35)); [fahne(k, (q * 2.05, 0, 2.02), 1.55) for q in (1, -1)]; k.mark('spots', (-.1, 0, 1.9), PI)
def n59_castle_0(k):                                                    # Große Pā: Graben, Wall, doppelte Palisade, vier Kampfstände, Tor mit Sturzbrett, Haus auf der inneren Stufe
    bod(k, 6.0, 6.0, GND); A = 2.42; g = .72; E = [(-g, A), (-A + .35, A), (-A, A - .35), (-A, -A + .35), (-A + .35, -A), (A - .35, -A), (A, -A + .35), (A, A - .35), (A - .35, A), (g, A)][::-1]
    for a, b in zip(E, E[1:]): wall(k, a, b, .34, .82, .5, .16)
    [lat(k, [(.44, 0), (.27, .335)], [WAL2], 8, (x, 0, z), cap=WEG, ph=PI / 8) for x, z in E[1:-1]]
    q = (A + .12) / A; palisade(k, [(x * q if abs(x) > g + .01 else x, z * q) for x, z in E], .52, .3, .17, 5, T); q = (A - .34) / A; platz(k, (0, 0, 1.1), 1.3, 3.2); platz(k, (0, 0, .35), 3.6, 1.4, .058)
    [kampfstand(k, (a * (A - .02), .32, b * (A - .02)), 1.2 if b > 0 else 1.45, .66, (0 if b > 0 else PI), True, False, True) for a in (1, -1) for b in (1, -1)]; [kampfstand(k, (q * 1.0, 0, A - .28), 1.0, .5, 0, False, True, True) for q in (1, -1)]; torbogen(k, (0, 0, A + .1), 1.15, 1.28); [bx(k, PA, (q * .64, 0, A - .15), (.09, .95, .5)) for q in (1, -1)]
    O, I = ring(1.62, 1.12, 20, 5, 0, -1.0, .006), ring(1.52, 1.0, 20, 5, 0, -1.0, .006); band_(k, O, 0, I, .3, (WAL2, WAL)); deckel(k, I, .3, WEG); [bx(k, HO3, (0, i * .096, .2 - i * .11), (.8, .096, .15), ohne=(0,)) for i in range(3)]; k.st.append(k.st[-1] @ Matrix.Translation((0, .3, 0))); whare(k, (0, 0, -1.02), 1.5, 1.75, .8, .92, 0, .52, 4, 2, pfost=True, band=(0,)); k.st.pop()
    whare(k, (-1.45, 0, .85), .95, 1.2, .5, .54, PI / 2, .3, 3, 1); pataka(k, (1.5, 0, .75), -PI / 2, .75, .95, .46); [pataka(k, (q * 1.18, .3, -1.35), 0, .5, .62, .3, 1., 1, False, .3, .32) for q in (1, -1)]; waffengestell(k, (-.95, 0, 1.6), .3); lt(k, (.25, 0, 1.0), .1, T, 'krieger'); lt(k, (-.4, 0, .65), .7, T, 'krieger', 1, HAUT4); lt(k, (.55, 0, .45), -.8, SI3, 'frau', 1, HAUT3); [fahne(k, (q * 1.35, 0, 1.5), 1.75, .52, .38) for q in (1, -1)]; k.mark('spots', (0, 0, 2.85), PI)
def n59_store_0(k):                                                     # Vorräte: zwei Vorratshäuser, Erdkeller, Beete
    bod(k, 4.4, 2.9, GND); platz(k, (0, 0, .75), 2.8, 1.0); pataka(k, (-1.3, 0, -.45), .08, 1.05, 1.35, .58, 1., 2, True, .5, .58); pataka(k, (.15, 0, -.6), -.05, .72, .95, .46); erdkeller(k, (1.45, 0, -.5), -.12, 1.0); puke(k, (1.35, 0, .85), 5, 2, 0, .26); [kete(k, (x, 0, z), 1.1, c) for x, z, c in ((-.55, .8, 0xb8643a), (-.3, .95, 0xd8a85a), (-.6, 1.05, 0x8a3a4a))]; fischgestell(k, (-1.85, 0, .85), .35, .7, .5); lt(k, (.25, 0, .75), .9, T, 'frau', 1, HAUT2); lt(k, (.0, 0, 1.05), -.9, SI3, 'mann', 1, HAUT4); farn(k, (1.95, 0, -1.15)); fahne(k, (2.0, 0, 1.18), 1.35, .44, .32); k.mark('spots', (0, 0, 1.28), PI)
def n59_wood_0(k):                                                      # Holzplatz: Tōtara-Stämme, Rumpf auf Rollen, Schuppen
    bod(k, 4.4, 2.9, GND); schuppen(k, (-1.3, 0, -.6), 1.5, 1.05, .8, 0, T); brt(k, (-1.3, 0, -.6), 5, .65, 1.15, 0, 0xb8845a, HO); stp(k, (.55, 0, -.85), 4, 5, 1.3, .1, 0, 0x7a5a42, 0xb07a52); kanurumpf(k, (.35, 0, .45), .08, 1.15, 1.9); axe(k, (1.7, 0, .7), .4, .3, .5, STE2); k.cyl(0x8a6248, (1.7, 0, .66), .15, .23, 8); [bx(k, HO3, (x, .01 + .03, .95 + z), (.1, .02, .05), (0, a, 0)) for x, z, a in ((.0, 0, .4), (.4, .08, 1.2), (.8, -.02, 2.), (-.35, .05, .8))]
    lt(k, (.05, 0, .92), PI, T, 'mann', 1, HAUT2); lt(k, (.8, 0, .02), 0, SI3, 'mann', 1, HAUT4); lt(k, (-1.0, 0, .5), .6, T, 'mann'); ponga(k, (1.85, 0, -.75), 1.1); farn(k, (-.75, 0, 1.2)); kohlbaum(k, (-1.85, 0, .85), .9); fahne(k, (2.0, 0, 1.18), 1.35, .44, .32); k.mark('spots', (0, 0, 1.28), PI)
def n59_stone_0(k):                                                     # Steinplatz: Felsen mit Grünsteinadern, Schleifplatz, Schlitten
    bod(k, 4.4, 2.9, GND); [k.rock(c, p, d, 13) for c, p, d in ((STE2, (-1.2, .32, -.75), (.95, .8, .55)), (STE, (-.15, .22, -.95), (.75, .55, .4)), (tint(STE2, .92), (-1.85, .16, -.15), (.4, .45, .4)))]; [k.rock(c, p, r, 9) for c, p, r in ((GS, (-.75, .32, -.35), .2), (GS2, (-1.4, .3, -.22), .15), (GS, (.2, .16, -.55), .17), (GS2, (-.4, .5, -.72), .13))]; schuppen(k, (1.25, 0, -.65), 1.3, .95, .72, 0, T); [schleifstein(k, (x, 0, z), a, 1.1) for x, z, a in ((1.0, -.6, .2), (1.55, -.6, -.3))]
    with k.at((-.55, 0, .65), .25): [k.beam(HO, (q * .2, .05, -.55), (q * .2, .05, .55), .07, .07, 0) for q in (1, -1)]; [bx(k, HO3, (0, .08, z), (.5, .04, .1), ohne=()) for z in (-.35, 0, .35)]; k.rock(GS, (0, .26, 0), (.24, .2, .3), 11); [k.rod(ROPE, (q * .22, .13, .0), (q * .06, .44, 0), .012, 3) for q in (1, -1)]; [k.rod(ROPE, (q * .2, .08, .55), (0, .2, .95), .01, 3) for q in (1, -1)]
    lt(k, (-.3, 0, 1.2), .25, T, 'mann', 1, HAUT2); lt(k, (1.0, 0, -.2), PI, SI3, 'mann', 1, HAUT4); lt(k, (.55, 0, .25), -1.8, T, 'frau', 1, HAUT3); [k.rock(c, p, .08, 8) for c, p in ((STE3, (.35, .05, .8)), (GS2, (1.3, .05, .55)), (STE, (1.6, .05, .7)))]; farn(k, (-2.0, 0, .9)); fahne(k, (2.02, 0, 1.18), 1.35, .44, .32); k.mark('spots', (.2, 0, 1.28), PI)
def n59_harbor_0(k):                                                    # Hafen: Bootshaus für die Waka, Vorratshaus, zwei Stege, Netze
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, GND)
    see(k); bx(k, HO2, (0, -.45, -.25), (4.35, .62, 1.05)); [bx(k, mix(HO3, HO, k.R()), (-2.05 + i * .273, .17, -.25), (.262, .03, 1.07), ohne=(0,)) for i in range(16)]; [stange(k, HO, (-2.05 + i * .58, -1.4, .28), (-2.05 + i * .58, .34, .28), .06, 6, ende=True) for i in range(8) if abs(abs(-2.05 + i * .58) - 1.35) > .36]
    with k.at((-.75, 0, -1.7)):                                          # Bootshaus, vorn offen
        B, L, h, dh = 1.45, 2.0, .85, .82; [schilfwand(k, (s * B / 2, 0, 0), L, h, s * PI / 2) for s in (1, -1)]; [fl(k, SI2, [(-s * (B / 2 - .008), 0, -L / 2), (-s * (B / 2 - .008), 0, L / 2), (-s * (B / 2 - .008), h, L / 2), (-s * (B / 2 - .008), h, -L / 2)][::-s]) for s in (1, -1)]; [fl(k, SI2, [(-B / 2, 0, -L / 2), (B / 2, 0, -L / 2), (B / 2, h, -L / 2), (0, h + dh, -L / 2), (-B / 2, h, -L / 2)][::e]) for e in (-1, 1)]; fenster(k, (0, .4, -L / 2 - .004), .24, .22, PI); bx(k, RO2, (0, h - .05, -L / 2 - .012), (B, .06, .03), ohne=(2,)); [bx(k, HO2, (q * B * .25, 0, -L / 2 - .01), (.05, h - .05, .03), ohne=(0, 1, 2)) for q in (1, -1)]; dach(k, B, L, h, dh, .2, .14, .16, 4, T, (0,)); giebelbretter(k, B, h, dh, .2, L / 2 + .175, 1, 2); giebelbretter(k, B, h, dh, .2, -L / 2 - .165, -1, 0, .06); firstzier(k, h + dh + .1, L / 2 + .175, 1.2); [bx(k, RO, (s * (B / 2 - .02), 0, L / 2 + .06), (.12, h, .08)) for s in (1, -1)]; bx(k, RO2, (0, h - .03, L / 2 + .05), (B, .1, .06), ohne=()); kerben(k, (0, h - .02, L / 2 + .083), B * .94, .08, 0, 9); [lg(k, (0, 0, z), .8, .05, 0, HO2) for z in (-.5, .1, .7)]; waka(k, (0, .22, .05), 0, .92)
    pataka(k, (1.4, 0, -1.85), 0, .82, 1.05, .5); [steg(k, x, .62, .25, 2.1, (HO3, HO), HO2) for x in (-1.35, 1.35)]; waka(k, (.05, -.08, 1.25), .05, 1.05); waka(k, (-2.0, -.08, 1.3), -.04, .72); fischgestell(k, (1.75, .2, -.45), .15, .7, .55); netrack(k, (.45, .2, -.45), .1, .8, .6); [kete(k, (x, .2, z), .95, c) for x, z, c in ((-.15, -.2, 0x9ab4bc), (-.95, -.05, 0xb9c4c8))]; ponga(k, (1.95, 0, -2.55), .9); farn(k, (.55, 0, -1.2), .9)
    lt(k, (-1.3, .23, .8), 0, T, 'mann', 1, HAUT2); lt(k, (.95, .2, -.1), .3, SI3, 'frau', 1, HAUT3); lt(k, (1.35, .23, 1.4), PI / 2, T, 'mann', 1, HAUT4); [fahne(k, (q * 2.02, .2, .05), 1.45, .46, .34) for q in (1, -1)]; k.mark('spots', (0, .2, .1), PI)
# ====================================================================== Mauern und Tor
def n59_walls_c(k):                                                     # Eckstück: Erdhügel, Pfahlkranz, hoher Mittelpfosten mit Federkranz und Mattenband
    k.ao = .6; k.aos = .5; lat(k, [(.54, 0), (.42, .3)], [WAL2], 8, cap=WEG, ph=PI / 8); [pfahl(k, math.sin(a) * .33, math.cos(a) * .33, (.62, .74, .56, .7)[i % 4], .19, .27, (PA, PA3, PA2)[i % 3], i % 5 == 0) for i, a in enumerate([j * TAU / 11 for j in range(11)])]; lat(k, [(.435, .62), (.435, .74)], T, 11, cap=False); lat(k, [(.44, .59), (.44, .62)], SW, 11, cap=False); lat(k, [(.44, .74), (.44, .77)], WE, 11, cap=False)
    bx(k, RO, (0, .3, 0), (.15, 1.0, .15)); [bx(k, c, (0, y, 0), (.158, .05, .158), ohne=()) for y, c in ((.98, SW), (1.04, WE), (1.16, SW))]; lat(k, [(.08, 0), (.16, .07), (.12, .16), (.0, .28)], [WE, T, T], 7, (0, 1.3, 0))
def n59_walls_a(k):                                                     # Mauerstück: Erdwall mit Palisade aus ungleich hohen Pfählen
    k.ao = .6; k.aos = .3; h = .27; [fl(k, WAL if e > 0 else WAL2, [(0, 0, e * .27), (.75, 0, e * .27), (.75, h, e * .13), (0, h, e * .13)][::e]) for e in (1, -1)]; fl(k, WEG, [(0, h, .13), (.75, h, .13), (.75, h, -.13), (0, h, -.13)]); [pfahl(k, .075 + i * .15, 0, (.55, .42, .64, .47, .52)[i], .15, h - .02, (PA, PA3, PA2, PA, PA3)[i], i == 2) for i in range(5)]; [fl(k, c, [(0, y, e * .068), (.75, y, e * .068), (.75, y + .045, e * .068), (0, y + .045, e * .068)][::e]) for y, c in ((.42, HO2), (.6, RO2)) for e in (1, -1)]
def n59_gates(k):                                                       # Tor der Pā: Palisade, Sturzbrett, kleiner Kampfstand daneben
    bod(k, 4.4, 1.5, GND); platz(k, (0, 0, 0), 1.3, 1.4); k.ao = .8; k.aos = .4
    for q in (1, -1):
        wall(k, (q * 1.6 - .62, 0), (q * 1.6 + .62, 0), .27, .54, .26); palisade(k, [(q * 1.6 - .66, 0), (q * 1.6 + .62, 0)], .5, .25, .155, 4, T, i0=0 if q > 0 else 2); pfosten(k, (q * 1.0, 0, .42), .8)
        with k.at((q * 1.55, .25, 0)): kampfstand(k, (0, 0, 0), .86, .56, 0, True, False, True)
    [bx(k, RO, (q * .8, 0, 0), (.2, 1.3, .24)) for q in (1, -1)]; [bx(k, c, (q * .8, y, 0), (.21, .06, .25), ohne=()) for q in (1, -1) for y, c in ((.3, SW), (.37, WE), (.75, SW), (.82, WE))]; bx(k, RO, (0, 1.3, 0), (2.15, .26, .2), ohne=()); P = [(-1.07, 1.56), (1.07, 1.56), (.38, 1.8), (-.38, 1.8)]; V = [(x, y, .07) for x, y in P] + [(x, y, -.07) for x, y in P]; k.add(V, [(0, 1, 2, 3), (7, 6, 5, 4), (1, 5, 6, 2), (3, 2, 6, 7), (0, 3, 7, 4)], RO2, jit=.03)
    for e in (1, -1):
        r = 0 if e > 0 else PI; [koru(k, (x, 1.43, e * .104), .085, WE, r, q_ * e, 0, 9) for x, q_ in ((-.72, 1), (-.4, -1), (.4, 1), (.72, -1))]; [fl(k, SW, [(x - .09, 1.33, e * .104), (x + .09, 1.33, e * .104), (x, 1.53, e * .104)][::e]) for x in (-.12, .12)]; qd_(k, T, (0, 1.59, e * .074), (.7, .13), r); koru(k, (0, 1.655, e * .078), .045, WE, r, 1, 0, 7)
    lat(k, [(.05, 0), (.11, .08), (.08, .2), (0, .32)], [WE, T, T], 7, (0, 1.8, 0))
    with k.part('door', (0, 0, 0)):
        for i in range(7): x = -.6 + i * .2; bx(k, (PA3, PA, HO3)[i % 3], (x, .03, 0), (.185, 1.1 + .05 * (i % 2), .07), ohne=())
        for e in (1, -1): [bx(k, T, (0, y, e * .045), (1.36, .1, .02), ohne=()) for y in (.25, .85)]; kerben(k, (0, .5, e * .037), 1.3, .16, 0 if e > 0 else PI, 9)
_G = dict(globals()); ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_59|fhome_59_\d(_[bc])?|uniq_59|n59_\w+)$', n)}
