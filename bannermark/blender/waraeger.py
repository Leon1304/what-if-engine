# Volk 62 Waräger der Rus, frei nach der Geschichte (Flusswege von der Ostsee zum Dnepr, 9. bis 11. Jahrhundert): Blockhäuser aus runden, silbergrau verwitterten Stämmen mit überstehenden Köpfen an den Ecken,
# Hallen auf hohem Unterstock mit überdachter Außentreppe, Teremtürme mit auskragender Stube und steilem Zeltdach, zimtbraune Holzschindeln mit gezackter Kante, bemalte Windbretter mit weißen Zacken und hängendem Schmuckbrett,
# Bohlenwege wie in Nowgorod, Palisaden auf Stelzen, Mauern aus erdgefüllten Holzkästen mit überdachtem Wehrgang. Handel mit Pelzen, Honig (Klotzbeuten) und Bernstein; Einbäume, Winden, Rollenbahn.
# Bewusst anders als Volk 14 (Grasdach, Drachengiebel), 2 (dunkle Schindeln, Schnee), 32 (goldene Stämme, graue Dächer, Zwiebeln, Bögen) und 58 (stehende Bohlen, gelbes Stroh, gekreuzte Balken).
# Zeichen: schreitender Bär, dazu Rabe als Wetterfahne; keine Runen, keine Sonnenräder, kein Dreizack, keine Hoheitszeichen. Spielerfarbe in Dachbahnen, Windbrettern, Stuben, Läden, Türen, Schilden und Fahnen.
from imm import *
from mathutils import Matrix
from nations import qz, roskopf
from schlank import kiste, stange, schlauch
def bx(k, c, p, d, r=(0, 0, 0), m=None, ohne=(0,)): kiste(k, c, p, d, r, m or mt(c), None, ohne if not (r[0] or r[2]) else ())
ST, ST2, ST3, STD = 0x9a8570, 0x7d6853, 0xb09a82, 0x4a3b30                    # verwitterte Stämme
HI, HI2, BO, BO2 = 0xe2c69a, 0xc8a878, 0xb08c62, 0x8d6c49                     # Hirnholz, frische Bohlen
SC, SC2, SC3, SCD = 0xa3713f, 0x8a5930, 0xb98650, 0x4c3424                    # Espenschindeln, zimtbraun
WS, BE, BE2, RT = 0xf7f0e0, 0xeba02e, 0xf8c766, 0x8c2f2c                      # Kalkweiß, Bernstein, Beerenrot
GND, WEG, ERD, MOO, FI, FI2 = 0x8fa65a, 0xb99a6c, 0x7d6244, 0x7c9148, 0x3f6d48, 0x51815a
STE, STE2, DU, EIS, STA, SEIL = 0xa8a79e, 0x8b8a82, 0x2b2320, 0x656c74, 0xc6ced4, 0xd6bd8a
PE, PE2, PE3, PE4 = 0x5c3d2a, 0xefe8dc, 0xc2662c, 0x3a2a22                    # Zobel, Hermelin, Fuchs, Marder
HAUT, HAUT2, HAUT3, HAUT4 = 0xe8b890, 0xc89468, 0xf2ceae, 0x8a5c3e
RO = (0x7a5236, 0x5a4030, 0xb08a5c, 0x8c8074, 0x3c2c24)                       # Waldpferde
def fl(k, c, P, m=None): k.add(P, [tuple(range(len(P)))], c, m or mt(c), jit=.03)      # eine Seite, gegen den Uhrzeigersinn
def two_(k, c, P): n = tuple(range(len(P))); k.add(P, [n, n[::-1]], c, mt(c), jit=.03)
def brett(k, c, P, d=.03, rand=None, achse='z'):
    """Ausgesägtes Brett: Umriss P (x, y) gegen den Uhrzeigersinn, Dicke d; achse x = Brett steht längs (x wird z)"""
    n = len(P); g = (lambda x, y, e: (x, y, e * d / 2)) if achse == 'z' else (lambda x, y, e: (-e * d / 2, y, x)); V = [g(x, y, 1) for x, y in P] + [g(x, y, -1) for x, y in P]; k.add(V, [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))], c, mt(c), jit=.03); k.add(V, [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], rand or tint(c, .72), mt(rand or c), jit=.03)
# ---------- Zeichen (flach, Blick +z) ----------
BAER = [(1.02, .02), (.98, .16), (.84, .24), (.74, .4), (.7, .52), (.58, .52), (.55, .43), (.3, .52), (.02, .46), (-.3, .5), (-.66, .42), (-.88, .2), (-.94, -.1), (-.9, -.6), (-.6, -.6), (-.6, -.46), (-.46, -.14), (-.3, -.3), (-.38, -.6), (-.1, -.6), (-.06, -.2), (.22, -.18), (.28, -.6), (.54, -.6), (.54, -.46), (.5, -.12), (.66, -.3), (.62, -.6), (.88, -.6), (.88, -.44), (.8, -.1), (.86, -.02)]
RABE = [(1.0, .3), (.72, .42), (.6, .56), (.4, .58), (.26, .44), (.2, .2), (-.2, .12), (-.62, .5), (-1.05, .66), (-.86, .3), (-1.1, .2), (-.7, -.06), (-.86, -.3), (-.3, -.24), (.1, -.26), (.4, -.1), (.58, .14), (.66, .28)]
def baer(k, p, s=.2, c=WS, ry=0, d=1):
    with k.at(p, ry): P = [(x * s * d, y * s, 0) for x, y in BAER]; fl(k, c, P if d > 0 else P[::-1])
def rabe(k, p, s=.2, c=DU, ry=0, achse='z', d=.022):
    with k.at(p, ry): brett(k, c, [(x * s, y * s) for x, y in RABE], d, None, achse)
def rauten(k, p, w, h=.07, ry=0, n=None, grund=T, c=WS, c2=BE, z=0.):
    """Bemalte Leiste: weiße und bernsteinfarbene Rauten auf Spielerfarbe, p = Mitte"""
    with k.at(p, ry):
        n = n or max(2, round(w / h / 1.7)); qd(k, WS, (0, -h * .64, z), (w, h * 1.28)); qd(k, grund, (0, -h * .46, z + .004), (w, h * .92)); u = w / n
        for i in range(n): x = -w / 2 + (i + .5) * u; a = min(u * .42, h * .62); fl(k, c if i % 2 == 0 else c2, [(x, -h * .34, z + .008), (x + a, 0, z + .008), (x, h * .34, z + .008), (x - a, 0, z + .008)])
def rundschild(k, p, r=.16, ry=0, c=T, c2=WS, n=10):
    """Runder Schild: Ring in Spielerfarbe, helles Mittelfeld, Eisenbuckel"""
    with k.at(p, ry):
        g = lambda e, z: [(math.cos(i / n * TAU) * r * e, math.sin(i / n * TAU) * r * e, z) for i in range(n)]; A, B, C = g(1.08, 0), g(.96, .02), g(.52, .03); f = lambda i: (i, (i + 1) % n, n + (i + 1) % n, n + i); k.add(A + B, [f(i) for i in range(n)], EIS, jit=.03); k.add(B + C, [f(i) for i in range(n)], c, mt(c), jit=.03); fl(k, c2, C); k.cone(EIS, (0, 0, .03), r * .28, r * .26, 6, (PI / 2, 0, 0))
# ---------- Blockbau ----------
U, TI = .145, .15                                                            # Stammhöhe, Stammdicke
def stamm(k, a, b, c=ST, u=U, t=TI, kopf=HI, enden=(1, 1)):
    """Waagrechter Stamm von a nach b (Mitte der Achse), sechskantig, helles Hirnholz"""
    A, B = V3(a), V3(b); d = (B - A).normalized(); q = V3((0, 1, 0)); s = d.cross(q); O = [(t / 2, u * .24), (t / 2, -u * .24), (0, -u / 2), (-t / 2, -u * .24), (-t / 2, u * .24), (0, u / 2)]; V = [P + s * x + q * y for P in (A, B) for x, y in O]; n = 6
    k.add(V, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], c, mt(c), jit=.1); enden[0] and k.add(V, [tuple(range(n))[::-1]], kopf, mt(kopf), jit=.08); enden[1] and k.add(V, [tuple(range(n, 2 * n))], kopf, mt(kopf), jit=.08)
def block(k, B, L, n, y=0., u=U, t=TI, ue=.11, C=(ST, ST3, ST, ST2), seiten=(1, 1, 1, 1), kopf=HI):
    """Blockwand um B × L: n Lagen, Längswände (x = ±B/2) eine halbe Lage höher, Stammköpfe stehen an den Ecken über. Oberkante der Längswände y + (n + .5) · u"""
    for i in range(n):
        for j, e in enumerate((1, -1)):
            c = C[(i * 3 + j) % len(C)]; g = ue + (.02 if (i + j) % 2 else -.01)
            seiten[j] and stamm(k, (-B / 2 - g, y + (i + .5) * u, e * L / 2), (B / 2 + g, y + (i + .5) * u, e * L / 2), c, u, t, kopf)
            seiten[2 + j] and stamm(k, (e * B / 2, y + (i + 1) * u, -L / 2 - g), (e * B / 2, y + (i + 1) * u, L / 2 + g), C[(i * 3 + j + 2) % len(C)], u, t, kopf)
def giebelst(k, B, y, dh, z, u=U, t=TI, C=(ST3, ST, ST2)):
    """Giebel aus immer kürzeren Stämmen, dahinter dunkle Wand"""
    m = max(2, int(dh / u - .35)); [fl(k, STD, [(-B / 2, y, z + e * .02), (B / 2, y, z + e * .02), (0, y + dh, z + e * .02)][::e]) for e in (1, -1)]
    for i in range(m): w = B / 2 * (1 - (i + .85) * u / dh); w > .05 and stamm(k, (-w, y + (i + .5) * u, z), (w, y + (i + .5) * u, z), C[i % 3], u, t)
# ---------- Schindeldach ----------
def bahn(k, a, b, c, d, F, m, o=.034, zahn=.055, stirn=False, mm=None, o2=.012):
    """Eine Lage Schindeln: a, b unten links und rechts, c, d oben rechts und links (von außen gesehen), unten gezackt; F = Farben"""
    a, b, c, d = V3(a), V3(b), V3(c), V3(d); q = ((c + d) - (a + b)) / 2; X = b - a; N = X.cross(q).normalized(); h = q.normalized(); spitz = (c - d).length < 1e-3
    for i in range(m):
        s, t = i / m, (i + 1) / m; A, B_, C, D = a.lerp(b, s) + N * o, a.lerp(b, t) + N * o, d.lerp(c, t) + N * o2, d.lerp(c, s) + N * o2; Z = (A + B_) / 2 - h * zahn * k.R(.8, 1.1); f = F[(i * 2 + (k.R() < .35)) % len(F)]
        k.add([A, Z, B_, C] + ([] if spitz else [D]), [(0, 1, 2, 3) if spitz else (0, 1, 2, 3, 4)], f, mm or mt(f), jit=.07)
        if stirn: k.add([A, Z, B_, A - N * o, Z - N * o, B_ - N * o], [(0, 3, 4, 1), (1, 4, 5, 2)], tint(f, .6), mm or mt(f), jit=.03)
SF = (SC, SC3, SC2, SC)
def dach(k, B, L, h, dh, ov=.2, oz=.22, n=4, band=(1,), wind=T, st=.27, first=T, kopf=True, zier=True, schwung=.05, wb=.1):
    """Steiles Satteldach, First entlang z, leicht geschwungen; bemalte Windbretter mit weißen Zacken, Firststamm mit Rabenkopf, hängendes Schmuckbrett. h = Oberkante der Längswand"""
    Z = L / 2 + oz; sl = dh / (B / 2); X = B / 2 + ov; Y0 = h + .02 - ov * sl * .72; H = h + dh + .02; m = max(2, round(2 * Z / st)); pt = lambda t: (X * (1 - t), Y0 + (H - Y0) * t - math.sin(t * PI) * schwung)
    for s in (1, -1):
        W = lambda x, y, z: (s * x, y, z); a, c = pt(0), pt(1); M = [pt(t) for t in (0, .5, 1)]
        for (x0, y0), (x1, y1) in zip(M, M[1:]): F = [W(x0, y0, Z), W(x0, y0, -Z), W(x1, y1, -Z), W(x1, y1, Z)]; k.add(F, [(0, 1, 2, 3)[::s], (3, 2, 1, 0)[::s]], SCD, jit=.03)
        for j in range(n):
            (x0, y0), (x1, y1) = pt(j / n), pt(min(1, (j + 1.05) / n)); P = [W(x0, y0, Z), W(x0, y0, -Z), W(x1, y1, -Z), W(x1, y1, Z)]; P = P if s > 0 else [P[1], P[0], P[3], P[2]]; bahn(k, *P, (T,) if j in band else SF, m, stirn=j == 0)
        for e in (1, -1):                                                    # Windbrett mit Zacken
            z = e * (Z + .014 + (.004 if s > 0 else 0)); K = 4; Q = [pt(i / K) for i in range(K + 1)]; dn = wb
            for i in range(K):
                (x0, y0), (x1, y1) = Q[i], Q[i + 1]; V = [(s * x0, y0 - dn * .7, z), (s * x1, y1 - dn * .7, z), (s * x1, y1 + dn * .62, z), (s * x0, y0 + dn * .62, z)]; F = [(0, 1, 2, 3), (3, 2, 1, 0)]; k.add(V, F, wind, mt(wind), jit=.02)
                if zier: P = [(s * x0, y0 - dn * .66, z + e * .008), (s * (x0 + x1) / 2, (y0 + y1) / 2 - dn * 1.35, z + e * .008), (s * x1, y1 - dn * .66, z + e * .008), (s * x1, y1 - dn * .28, z + e * .008), (s * x0, y0 - dn * .28, z + e * .008)]; fl(k, WS, P if s * e < 0 else P[::-1])
            x0, y0 = Q[0]; zier and brett_scheibe(k, (s * (x0 + .015), y0 - .03, z + e * .012), wb * .85, e)
    for e in (1, -1):
        zier and schmuckb(k, (0, H - wb * .4, e * (Z + .036)), wb, e)
        if kopf:
            with k.at((0, H + .05, e * (Z + .02)), 0 if e > 0 else PI): brett(k, ST2, [(-.12, -.05), (.06, -.05), (.12, .05), (.2, .06), (.3, .02), (.26, .1), (.18, .17), (.08, .18), (0, .08), (-.12, .05)], .07, None, 'x')
    stamm(k, (0, H + .045, -Z - .02), (0, H + .045, Z + .02), first or ST2, .1, .11, first or HI)
def brett_scheibe(k, p, r, e):
    with k.at(p, 0 if e > 0 else PI): n = 7; O = [(math.cos(i / n * TAU) * r, math.sin(i / n * TAU) * r, 0) for i in range(n)]; two_(k, WS, O); fl(k, BE, [(0, -r * .55, .005), (r * .55, 0, .005), (0, r * .55, .005), (-r * .55, 0, .005)])
def schmuckb(k, p, w, e):
    """Hängendes Schmuckbrett am Giebel"""
    with k.at(p, 0 if e > 0 else PI): w *= .62; l = w * 5.2; two_(k, WS, [(-w, 0, 0), (-w, -l * .7, 0), (-w * 1.5, -l * .82, 0), (0, -l, 0), (w * 1.5, -l * .82, 0), (w, -l * .7, 0), (w, 0, 0)]); [fl(k, c, [(0, y - w * .75, .006), (w * .62, y, .006), (0, y + w * .75, .006), (-w * .62, y, .006)]) for y, c in ((-l * .3, T), (-l * .66, BE))]; fl(k, T, [(-w * 1.3, 0, .004), (0, -w * 1.1, .004), (w * 1.3, 0, .004), (0, w * 1.6, .004)])
def fahne_rabe(k, p, h=.34, s=.16):
    x, y, z = p; k.rod(EIS, (x, y - .06, z), (x, y + h, z), .016, 4); k.ball(BE, (x, y + .04, z), .05, 0); rabe(k, (x, y + h, z), s, DU, .3)
def zelt(k, p, w, d, H, n=5, band=(1,), ecken=4, ov=.16, st=.27, spitze=True, schwung=.13, grat=T):
    """Steiles Zeltdach mit ausgestellter Traufe; ecken 4 (w × d) oder 8, p = Mitte auf Höhe der Wandoberkante"""
    with k.at(p):
        N = ecken; r8 = 1 / math.cos(PI / N); D = [(math.sin((i - .5) / N * TAU) * r8, math.cos((i - .5) / N * TAU) * r8) for i in range(N)]; T0 = lambda t: ((1 - t) * (1 - schwung * math.sin(min(1, t * 1.25) * PI)), -.1 + (H + .1) * t); W, V_ = w / 2 + ov, d / 2 + ov
        P = lambda i, t: (lambda r, y: (D[i % N][0] * r * W, y, D[i % N][1] * r * V_))(*T0(t)); [k.add([P(i, 0), P(i + 1, 0), (0, -.1 + .12, 0)], [(1, 0, 2)], SCD, jit=.03) for i in range(N)]
        for j in range(n):
            t0, t1 = j / n, min(1, (j + 1.04) / n) if j < n - 1 else 1
            for i in range(N): a, b, c, e = (V3(q) for q in (P(i, t0), P(i + 1, t0), P(i + 1, t1), P(i, t1))); g = (b - a).normalized() * .042 * math.tan(PI / N); m = max(1, round((b - a).length / st)); a, b, c, e = a - g, b + g, c + g * .45, e - g * .45; bahn(k, a, b, c, e, (T,) if j in band else SF, m, stirn=j == 0)
        if grat: [[k.beam(grat, tuple(q * 1.03 if u != 1 else q + .02 for u, q in enumerate(P(i, t0))), tuple(q * 1.03 if u != 1 else q + .02 for u, q in enumerate(P(i, t1))), .05, .05, 0, mt(grat)) for t0, t1 in ((0, .4), (.4, .985))] for i in range(N)] if N == 4 else None
        k.cone(ST2, (0, H - .1, 0), .07, .2, 6); spitze and fahne_rabe(k, (0, H + .04, 0))
# ---------- Öffnungen ----------
def fenst(k, p, w=.17, h=.22, ry=0, laden=True, g=TI / 2 + .012):
    """Kleines Fenster: weißer geschnitzter Rahmen mit Giebelchen, Läden in Spielerfarbe; g = Abstand von der Wandachse"""
    with k.at(p, ry), k.at((0, 0, g)):
        qd(k, WS, (0, -.03, 0), (w + .08, h + .06)); fl(k, WS, [(-w * .8, h + .03, .002), (w * .8, h + .03, .002), (0, h + .13, .002)]); qd(k, DU, (0, 0, .006), (w, h)); qd(k, WS, (0, 0, .01), (.02, h)); fl(k, BE, [(0, h + .045, .008), (.03, h + .07, .008), (0, h + .1, .008), (-.03, h + .07, .008)])
        if laden: [(bx(k, T, (e * (w / 2 + .085), -.01, .006), (w * .52, h + .02, .02), ohne=(0, 3)), fl(k, WS, [(e * (w / 2 + .085), h * .25, .018), (e * (w / 2 + .085) + .025, h * .5, .018), (e * (w / 2 + .085), h * .75, .018), (e * (w / 2 + .085) - .025, h * .5, .018)])) for e in (1, -1)]
def tuer(k, p, w=.32, h=.52, ry=0, c=T, g=TI / 2 + .005, stufe=False):
    """Bohlentür im weißen Rahmen mit Kielbogen aus Schnitzwerk"""
    with k.at(p, ry), k.at((0, 0, g)):
        [bx(k, BO2, (e * (w / 2 + .045), 0, .01), (.08, h + .04, .06), ohne=(0, 3)) for e in (1, -1)]; bx(k, BO2, (0, h + .02, .015), (w + .24, .08, .08), ohne=(3,)); fl(k, WS, [(-w * .62, h + .1, .02), (w * .62, h + .1, .02), (w * .4, h + .17, .02), (0, h + .24, .02), (-w * .4, h + .17, .02)]); fl(k, T, [(-.05, h + .15, .026), (0, h + .11, .026), (.05, h + .15, .026), (0, h + .2, .026)])
        qd(k, c, (0, 0, .012), (w, h + .02)); [qd(k, EIS, (0, h * y, .017), (w * .94, .035)) for y in (.2, .72)]; fl(k, WS, [(0, h * .36, .018), (w * .24, h * .5, .018), (0, h * .64, .018), (-w * .24, h * .5, .018)]); k.ball(BE, (w * .34, h * .46, .03), .02, 0); stufe and bx(k, STE, (0, 0, .13), (w + .2, .05, .18))
def pfosten(k, x, z, y0, y1, w=.075):
    """Geschnitzter Pfosten mit hellen und farbigen Ringen"""
    h = y1 - y0; bx(k, BO2, (x, y0, z), (w, h, w), ohne=(0, 1)); [bx(k, c, (x, y0 + h * a, z), (w * 1.35, h * .1, w * 1.35), ohne=()) for a, c in ((.34, WS), (.48, T))]
def treppe(k, p, h=.5, l=.8, ry=0, w=.5, vor=.46, tuer_=True, hd=.68, dachb=T, tz=0.):
    """Überdachte Außentreppe: Podest vor der Tür (Wand bei z = 0), Lauf fällt nach +z ab, geneigtes Schindeldach auf geschnitzten Pfosten"""
    with k.at(p, ry):
        n = max(2, round(h / .115)); z1 = vor; z2 = vor + l; block(k, w - .04, vor - .1, max(1, int((h - .1) / .13)), 0, .13, .11, .05, seiten=(1, 0, 1, 1)) if h > .3 else None
        bx(k, BO, (0, h - .06, vor / 2 + .02), (w + .1, .06, vor), ohne=()); tuer_ and tuer(k, (0, h, 0), .3, .5, 0, g=TI / 2 + .005)
        for i in range(n): y = h * (n - i) / (n + 1); bx(k, BO if i % 2 else HI2, (0, 0, z1 + l * (i + .5) / n), (w - .04, y, l / n), ohne=(0, 3))
        for e in (1, -1):
            x = e * w / 2; k.beam(T, (x, h * .98 - .02, z1), (x, .0, z2 + .02), .045, .15, 0, 't'); [pfosten(k, x, z, y, y + hd, .06) for z, y in ((z1, h), (z2 - .02, .03))]; k.beam(WS, (x, h + .3, z1), (x, .33, z2), .035, .05, 0); bx(k, T, (x, h, vor / 2), (.03, .26, vor - .05), ohne=()); bx(k, WS, (x, h + .26, vor / 2), (.045, .035, vor), ohne=())
        W = w / 2 + .12; R = w * .62; za, zb = -.02 if tz == 0 else tz, z1 + .03; o = hd
        for s in (1, -1):                                                    # Dach: waagrecht über dem Podest, dann geneigt
            for (q0, y0), (q1, y1) in (((za, h + o), (zb, h + o)), ((zb, h + o), (z2 + .12, o + .0))):
                L = math.dist((q0, y0), (q1, y1)); m = max(1, round(L / .24)); E = lambda f: [(s * W * (1 - f), y1 + R * f - .05, q1), (s * W * (1 - f), y0 + R * f - .05, q0)]
                k.add([*E(0), *E(1)[::-1]], [(0, 1, 2, 3)[::s], (3, 2, 1, 0)[::s]], SCD, jit=.03)
                for f0, f1, F in ((0, .55, SF), (.5, 1, (T,))): (a, b), (d, c) = E(f0), E(f1); P = (a, b, c, d) if s > 0 else (b, a, d, c); bahn(k, *P, F, m, .026, .04, f0 == 0)
        with k.at((0, o, z2 + .125)): fl(k, WS, [(-W, -.05, 0), (W, -.05, 0), (0, R - .02, 0)]); fl(k, WS, [(W, -.05, -.018), (-W, -.05, -.018), (0, R - .02, -.018)]); fl(k, T, [(-W * .5, .02, .006), (W * .5, .02, .006), (0, R * .62, .006)]); [k.beam(T, (s * (W + .02), -.07, .012), (0, R + .01, .012), .06, .03, 0, 't') for s in (1, -1)]
        k.rod(ST2, (0, h + o + R - .04, za), (0, h + o + R - .04, zb), .03, 5); k.rod(ST2, (0, h + o + R - .04, zb), (0, o + R - .04, z2 + .14), .03, 5)
# ---------- Haus und Terem ----------
def haus(k, p, B=1.2, L=1.8, n=5, dh=.85, ry=0, bo=0., band=(1,), dn=4, tv=None, th=None, fv=(), fh=(), fr=(), fl_=(), tr=None, tr2=None, u=U, ov=.2, oz=.22, rauch=None, laden=True, kopf=True, zeichen=None, st=.27, y=0., sockel=True, tl=.8, gl=None):
    """Blockhaus, First entlang z, Giebel nach +z. bo = Höhe des Wohnbodens (Unterstock darunter), tr = z der überdachten Treppe an der rechten Langseite (+x), tr2 = x der Treppe am Giebel vorn, tv/th = Türen ebenerdig, fr/fl_ = Fenster rechts/links (z), fv/fh vorn/hinten (x)"""
    with k.at(p, ry):
        y0 = y + (.07 if sockel else 0)
        if sockel: bx(k, STE2, (0, y, 0), (B + .1, .085, L + .1))
        block(k, B, L, n, y0, u); h = y0 + (n + .5) * u; hg = y0 + n * u; [giebelst(k, B, hg, dh + h - hg, e * L / 2, u) for e in (1, -1)]; dach(k, B, L, h, dh, ov, oz, dn, band, st=st, kopf=kopf)
        fy = y0 + bo + (.27 if bo == 0 or n * u - bo > .62 else .2); fh_ = min(.24, y0 + n * u - fy - .14)
        [fenst(k, (x, fy, L / 2), .16, fh_, 0, laden) for x in fv]; [fenst(k, (x, fy, -L / 2), .16, fh_, PI, laden) for x in fh]
        for s, ff in ((1, fr), (-1, fl_)): [fenst(k, (s * B / 2, fy, z), .16, fh_, s * PI / 2, laden) for z in ff]
        if bo > .3: [[qd_schlitz(k, (s * B / 2, y0 + .16, z), s * PI / 2) for z in ff[::2]] for s, ff in ((1, fr), (-1, fl_))]
        (gl if gl is not None else dh > .7) and [fenst(k, (0, hg + dh * .22, e * L / 2), .15, .2, 0 if e > 0 else PI, False) for e in (1, -1)]
        tv is not None and tuer(k, (tv, y, L / 2), .3, min(.52, n * u - .18), stufe=True); th is not None and tuer(k, (th, y, -L / 2), .28, min(.5, n * u - .18), PI, stufe=True)
        tr is not None and treppe(k, (B / 2, y, tr), y0 + bo, tl, PI / 2, tz=.06); tr2 is not None and treppe(k, (tr2, y, L / 2), y0 + bo, tl, 0, tz=.06)
        rauch is not None and rauchf(k, (0, h + dh + .0, rauch))
def qd_schlitz(k, p, ry):
    with k.at(p, ry): qd(k, BO2, (0, -.02, TI / 2 + .01), (.2, .12)); qd(k, DU, (0, 0, TI / 2 + .016), (.14, .07))
def rauchf(k, p, s=1.):
    """Hölzerner Rauchabzug mit Schindelhäubchen"""
    x, y, z = p
    with k.at(p, 0, s): bx(k, BO2, (0, -.12, 0), (.17, .36, .17)); [bx(k, BO2, (a * .08, .24, b * .08), (.03, .08, .03)) for a in (1, -1) for b in (1, -1)]; stumpf(k, SC2, (0, .31, 0), .3, .3, .02, .02, .16, unten=True)
    k.mark('smoke', (x, y + .5 * s, z))
def terem(k, p, w=1.0, n=8, H=1.5, h2=.55, aus=.16, ry=0, dn=5, band=(1,), u=U, tuer_=True, d=None, fens=3, spitze=True, unten=True, y=0., hoch=True):
    """Teremturm: Blockbau, darüber auskragende Stube in Spielerfarbe mit weißen Arkadenfenstern, steiles Zeltdach mit Rabe"""
    d = d or w
    with k.at(p, ry):
        unten and bx(k, STE2, (0, y, 0), (w + .12, .09, d + .12)); y0 = y + (.07 if unten else 0); block(k, w, d, n, y0, u, ue=.1); h = y0 + (n + .5) * u; W, D = w + 2 * aus, d + 2 * aus
        [k.beam(BO2, (a * w / 2, h - .3, b * d / 2), (a * (W / 2 - .06), h + .0, b * (D / 2 - .06)), .09, .09, 0) for a in (1, -1) for b in (1, -1)]; bx(k, BO2, (0, h - .02, 0), (W + .04, .09, D + .04), ohne=()); bx(k, T, (0, h + .07, 0), (W, h2, D), ohne=(0, 1)); bx(k, BO2, (0, h + .07 + h2, 0), (W + .06, .07, D + .06), ohne=())
        for r, a, b in ((0, W, D), (PI / 2, D, W), (PI, W, D), (-PI / 2, D, W)):
            with k.at((0, h + .07, 0), r):
                z = b / 2 + .006; m = fens if a >= W - 1e-3 or fens < 3 else fens; v = a / m
                for i in range(m):
                    x = -a / 2 + (i + .5) * v; q = min(.17, v * .55); g = lambda e, z_: [(x - q * e / 2, h2 * .3 - (.03 if e > 1 else 0), z_), (x + q * e / 2, h2 * .3 - (.03 if e > 1 else 0), z_), (x + q * e / 2, h2 * .62, z_), (x, h2 * .62 + q * .62 * e, z_), (x - q * e / 2, h2 * .62, z_)]; fl(k, WS, g(1.4, z)); fl(k, DU, g(1, z + .006))
                [bx(k, WS, (e * (a / 2 - .012), 0, b / 2 - .012), (.05, h2, .05), ohne=(0, 1)) for e in (1,)]; rauten(k, (0, h2 * .13, z), a - .06, .055, 0, grund=RT, c=WS, c2=BE)
                hoch and n > 6 and not (tuer_ and r == 0 and n < 9) and fenst(k, (0, (n * .5) * u - h - .07 + y0, b / 2 - aus), .15, .2, 0, False)
        tuer_ and tuer(k, (0, y, d / 2), .32, .52, stufe=True); zelt(k, (0, h + h2 + .14, 0), W, D, H, dn, band, spitze=spitze); return h
# ---------- Pfähle, Holzkästen, Gerüste ----------
def pfahl(k, c, x, z, h, w=.13, y=0.):
    """Runder Palisadenpfahl mit angespitztem, frischem Kopf"""
    n = 5; r = w * .54; A = [(math.cos(i / n * TAU) * r, math.sin(i / n * TAU) * r) for i in range(n)]; V = [(x + a, y, z + b) for a, b in A] + [(x + a, y + h, z + b) for a, b in A] + [(x, y + h + w * 1.25, z)]; k.add(V, [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], c, jit=.1); k.add(V, [(n + i, 2 * n, n + (i + 1) % n) for i in range(n)], HI2, jit=.08)
def palisade(k, a, b, h=.6, y=0., st=.15, bund=T):
    L = math.dist(a, b); m = max(2, round(L / st)); ry = -math.atan2(b[1] - a[1], b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, y, (a[1] + b[1]) / 2), ry): [pfahl(k, (ST, ST3, ST2)[(i * 2 + i // 4) % 3], (i + .5) / m * L - L / 2, 0, h * (1 + .05 * ((i * 3) % 4 - 1.5)), L / m) for i in range(m)]; [bx(k, c, (0, h * .62, e * L / m * .56), (L, .07, .03), ohne=()) for e, c in ((1, BO2), (-1, bund))]
def stelzen(k, a, b, h=.5, t=.5, hp=.5, st=.15, gel=True):
    """Palisade auf Stelzen: Pfosten mit Streben, Bohlensteg, außen (rechts der Laufrichtung) Spitzpfähle"""
    L = math.dist(a, b); m = max(1, round(L / .75)); ry = -math.atan2(b[1] - a[1], b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), ry):
        for i in range(m + 1):
            x = -L / 2 + .06 + (L - .12) * i / m; [k.rod(ST2, (x, 0, e * (t / 2 - .05)), (x, h, e * (t / 2 - .05)), .05, 5) for e in (1, -1)]
            if i < m: x1 = x + (L - .12) / m; k.beam(ST, (x, .05, -t / 2 + .02), (x1, h - .05, -t / 2 + .02), .045, .045, 0); k.beam(ST, (x1, .05, -t / 2 + .0), (x, h - .05, -t / 2 + .0), .045, .045, 0)
        bx(k, BO, (0, h - .02, 0), (L, .07, t), ohne=()); w = max(2, round(L / st)); [pfahl(k, (ST, ST3, ST2)[(i * 2 + i // 4) % 3], (i + .5) / w * L - L / 2, -t / 2 + .06, hp * (1 + .05 * ((i * 3) % 4 - 1.5)), L / w, h + .03) for i in range(w)]; bx(k, T, (0, h + hp * .62, -t / 2 - .02), (L, .07, .03), ohne=())
        if gel: bx(k, BO2, (0, h + .3, t / 2 - .04), (L, .045, .045), ohne=()); [bx(k, BO2, (-L / 2 + .05 + (L - .1) * i / m, h, t / 2 - .04), (.045, .32, .045)) for i in range(m + 1)]
def gorod(k, a, b, n=5, t=.5, u=.16, dach_=True, hb=.3, farbe=True, st=.75, innen=True):
    """Mauer aus Holzkästen, mit Erde gefüllt: liegende Stämme, Köpfe der Querwände in Reihen, darüber überdachter Wehrgang. Außen = links der Laufrichtung (+z im Bau)"""
    L = math.dist(a, b); ry = -math.atan2(b[1] - a[1], b[0] - a[0]); h = n * u; m = max(1, round(L / st)); C = (ST, ST3, ST, ST2)
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), ry):
        for i in range(n):
            for e in (1, -1): stamm(k, (-L / 2, (i + .5) * u, e * t / 2), (L / 2, (i + .5) * u, e * t / 2), C[(i * 3 + (e > 0)) % 4], u, .14, enden=(1, 1))
            for j in range(m): x = -L / 2 + (j + .5) * L / m; i % 2 == 0 and stamm(k, (x, (i + 1) * u - u / 2, -t / 2 - .13), (x, (i + 1) * u - u / 2, t / 2 + .13), ST2, u * .92, .14)
        qz(k, WEG, (0, h - .01, 0), (L, t))
        if dach_: wehrgang(k, L, h, t, hb, farbe)
def wehrgang(k, L, y, t, hb=.3, farbe=True, teile=None):
    """Brüstung aus Halbstämmen mit Schießschlitzen, Pfosten, kleines Schindeldach; +z = außen"""
    m = teile or max(1, round(L / .75)); bx(k, ST3, (0, y, t / 2 + .02), (L, hb, .09)); [qd(k, DU, (-L / 2 + (i + .5) * L / m, y + hb * .42, t / 2 + .07), (.05, hb * .5)) for i in range(m)]; farbe and bx(k, T, (0, y + hb, t / 2 + .02), (L, .055, .12), ohne=())
    q = max(1, round(L / 1.1)); H = y + hb + .34; [k.rod(BO2, (-L / 2 + .06 + (L - .12) * i / q, y, e * (t / 2 - .02)), (-L / 2 + .06 + (L - .12) * i / q, H, e * (t / 2 - .02)), .035, 4) for i in range(q + 1) for e in (1, -1)]
    W = t / 2 + .16; R = .3; n = max(2, round(L / .25))
    for s in (1, -1):
        A = [(s * L / 2, H - .06, s * W), (-s * L / 2, H - .06, s * W), (-s * L / 2, H + R, 0), (s * L / 2, H + R, 0)]; A = [A[1], A[0], A[3], A[2]]; k.add(A, [(3, 2, 1, 0)], SCD, jit=.03); M = [V3(A[1]).lerp(V3(A[2]), .5), V3(A[0]).lerp(V3(A[3]), .5)]; bahn(k, A[0], A[1], M[0], M[1], SF, n, .028, .045, True); bahn(k, M[1], M[0], A[2], A[3], (T,) if farbe else SF, n, .028, .045)
    [fl(k, SCD, [(e * L / 2, H - .06, e * -W), (e * L / 2, H - .06, e * W), (e * L / 2, H + R, 0)][::-1]) for e in (1, -1)]; k.rod(ST2, (-L / 2, H + R + .02, 0), (L / 2, H + R + .02, 0), .035, 5)
def schuppen(k, p, w, d, h, ry=0, dh=None, band=(1,), dn=3, wand=False, wind=T):
    """Offener Schuppen auf Pfosten, First entlang z; wand = Rückwand aus Bohlen"""
    with k.at(p, ry):
        m = max(1, round(d / 1.1)); [pfosten(k, e * (w / 2 - .05), -d / 2 + .06 + (d - .12) * i / m, 0, h) for i in range(m + 1) for e in (1, -1)]; [bx(k, BO2, (e * (w / 2 - .05), h - .02, 0), (.08, .08, d), ohne=()) for e in (1, -1)]; [bx(k, BO2, (0, h - .02, e * (d / 2 - .06)), (w, .08, .08), ohne=()) for e in (1, -1)]; dh = dh or w * .62; dach(k, w, d, h + .04, dh, .14, .14, dn, band, wind, first=ST2, kopf=False, wb=.085)
        wand and [fl(k, (BO, HI2, BO2)[i % 3], [(-w / 2 + .05 + i * (w - .1) / 6, 0, -d / 2 + .06), (-w / 2 + .05 + (i + 1) * (w - .1) / 6, 0, -d / 2 + .06), (-w / 2 + .05 + (i + 1) * (w - .1) / 6, h, -d / 2 + .06), (-w / 2 + .05 + i * (w - .1) / 6, h, -d / 2 + .06)][::e]) for i in range(6) for e in (1, -1)]
# ---------- Beiwerk ----------
def weg(k, p, w, d, ry=0, st=.2):
    """Bohlenweg: Bretter quer auf zwei Längsbalken (wie in Nowgorod)"""
    with k.at(p, ry): m = max(2, round(d / st)); [bx(k, STD, (e * w * .36, .03, 0), (.08, .02, d)) for e in (1, -1)]; [bx(k, (BO, HI2, BO2, BO, ST3)[(i * 3) % 5], (k.R(-.025, .025), .035, -d / 2 + (i + .5) * d / m), (w * k.R(.95, 1.03), .035, d / m * .9)) for i in range(m)]
def platz(k, p, w, d, y=.06): sand(k, p, w, d, WEG, y)
def bannert(k, p, w, h, d=1):
    """Keilfahne: lange spitze Bahn mit weißem Rand und Bär, von beiden Seiten; p = oben an der Stange"""
    x, y, z = p; f = lambda t: math.sin(t * 4.) * .04 * t; m = 4; Y = lambda t: h * (1 - .72 * t ** 1.5)
    for i in range(m):
        a, b = i / m, (i + 1) / m; two_(k, T, [(x + d * w * a, y - Y(a), z + f(a)), (x + d * w * b, y - Y(b), z + f(b)), (x + d * w * b, y - .02 * b, z + f(b)), (x + d * w * a, y - .02 * a, z + f(a))]); two_(k, WS, [(x + d * w * a, y - Y(a) - .035, z + f(a)), (x + d * w * b, y - Y(b) - .035, z + f(b)), (x + d * w * b, y - Y(b), z + f(b)), (x + d * w * a, y - Y(a), z + f(a))])
    s = min(h * .42, w * .3); baer(k, (x + d * w * .34, y - h * .4, z + .034), s, WS, 0, d); baer(k, (x + d * w * .34, y - h * .4, z - .02), s, WS, PI, -d)
def fahne62(k, p, h=1.6, w=.66, hh=.42, d=None):
    x, y, z = p; d = d or (-1 if x > .9 else 1); k.rod(BO2, p, (x, y + h, z), .026, 5); k.cone(STA, (x, y + h - .02, z), .035, .17, 4); k.ball(BE, (x, y + h - .02, z), .04, 0); bannert(k, (x + d * .02, y + h - .07, z), w, hh, d)
def baerpf(k, p, h=1.0, ry=0, s=1.):
    """Geschnitzter Torpfahl mit Bär"""
    with k.at(p, ry, s): k.rod(ST2, (0, 0, 0), (0, h, 0), .085, 7); [lat(k, [(.1, h * y), (.1, h * y + .08)], c, 7, cap=False) for y, c in ((.3, T), (.42, WS), (.54, T))]; bx(k, BO2, (0, h, 0), (.36, .05, .15), ohne=()); k.st.append(k.st[-1] @ Matrix.Translation((0, h + .18, 0))); brett(k, BO, [(x * .2, y * .22) for x, y in BAER][::1], .07); k.st.pop()
def fichte(k, p, s=1.):
    x, y, z = p; k.rod(0x6a4c36, p, (x, y + .3 * s, z), .055 * s, 5, .8); [lat(k, [(r * s, a * s), (r * .34 * s, b * s)] if i < 2 else [(r * s, a * s), (0, b * s)], c, 7, (x, y, z), k.R(0, 1), cap=False, jit=.12) or k.add([(x + math.sin(q / 7 * TAU) * r * s, y + a * s, z + math.cos(q / 7 * TAU) * r * s) for q in range(7)], [tuple(range(7))[::-1]], tint(c, .6)) for i, (r, a, b, c) in enumerate(((.36, .24, .66, FI), (.29, .55, .95, FI2), (.21, .85, 1.36, FI)))]
FELL = [(-.1, .5), (.1, .5), (.16, .42), (.34, .46), (.36, .34), (.2, .24), (.18, -.12), (.34, -.3), (.26, -.4), (.1, -.3), (.05, -.42), (.035, -.68), (-.035, -.68), (-.05, -.42), (-.1, -.3), (-.26, -.4), (-.34, -.3), (-.18, -.12), (-.2, .24), (-.36, .34), (-.34, .46), (-.16, .42)]
def fell(k, p, s=.4, c=PE, ry=0):
    with k.at(p, ry): two_(k, c, [(x * s, y * s, 0) for x, y in FELL[::-1]])
def pelze(k, p, ry=0, n=3, h=.62):
    """Trockengestell mit gespannten Pelzen"""
    C = (PE, PE2, PE3, PE4, PE)
    with k.at(p, ry): L = n * .34; [k.rod(BO2, (-L / 2 + i * .34, 0, 0), (-L / 2 + i * .34, h + .06, 0), .024, 4) for i in range(n + 1)]; [k.rod(BO, (-L / 2 - .06, y, 0), (L / 2 + .06, y, 0), .02, 4) for y in (.1, h)]; [fell(k, (-L / 2 + .17 + i * .34, h * .62, .022), .43, C[i % 5]) for i in range(n)]
def fellstapel(k, p, s=1.):
    with k.at(p, k.R(-.3, .3), s): [bx(k, c, (k.R(-.02, .02), i * .055, 0), (.34 - i * .015, .052, .26), (0, k.R(-.2, .2), 0)) for i, c in enumerate((PE4, PE2, PE3, PE))]; [bx(k, SEIL, (x, -.002, 0), (.025, .225, .275)) for x in (-.08, .08)]
def beute(k, p, s=1., ry=0):
    """Klotzbeute: ausgehöhlter Stamm als Bienenstock mit Schindelhut"""
    with k.at(p, ry, s): k.rod(ST2, (0, 0, 0), (0, .16, 0), .05, 5); lat(k, [(.13, .14), (.14, .4), (.13, .66)], [ST, ST3], 8, cap=HI); lat(k, [(.2, .64), (0, .86)], SC, 7, cap=False); lat(k, [(.2, .645), (.02, .65)], SCD, 7, cap=False); qd(k, DU, (0, .34, .137), (.035, .18)); [k.ball(BE, (x, y, .17), .016, 0) for x, y in ((.05, .5), (-.06, .32))]
def honig(k, p, s=1.): jug(k, p, s, 0xc07a34, BE2); lat(k, [(.06, .28), (.065, .31)], WS, 7, p, cap=WS, s=s)
def bernst(k, p, s=1.):
    """Korb mit Bernstein"""
    x, y, z = p; lat(k, [(.1, 0), (.14, .1), (.145, .15)], HI2, 8, p, cap=PE4, s=s); [k.rock((BE, BE2, 0xd9801c)[i % 3], (x + math.sin(i * 1.3) * .075 * s, y + .14 * s, z + math.cos(i * 1.3) * .075 * s), .05 * s, 7) for i in range(5)]
def fischg(k, p, ry=0, n=5):
    """Gestell mit Trockenfisch"""
    with k.at(p, ry): L = n * .13 + .1; [k.beam(BO2, (e * L / 2, 0, q * .14), (e * L / 2, .62, 0), .035, .035, 0) for e in (1, -1) for q in (1, -1)]; k.rod(BO, (-L / 2 - .05, .6, 0), (L / 2 + .05, .6, 0), .018, 4); [two_(k, 0xb9c4c8 if i % 2 else 0xa3b0b4, [(x - .02, .58, 0), (x + .02, .58, 0), (x + .042, .44, 0), (x + .012, .32, 0), (x + .045, .25, 0), (x - .045, .25, 0), (x - .012, .32, 0), (x - .042, .44, 0)][::-1]) for i in range(n) for x in ((i - (n - 1) / 2) * .13,)]
def lt(k, p, ry=0, c=T, art='pelz', s=1., haut=HAUT):
    """Zierfigur: pelz = Pelzmütze · helm = Kegelhelm mit Kettenvorhang und Rundschild · frau = Kopftuch · bar = blond mit Stirnband · kapuze"""
    with k.at(p, ry, s):
        leute(k, (0, 0, 0), 0, c, haut); lat(k, [(.094, .17), (.09, .2)], PE4 if c == T else T, 6, cap=False); k.box(WS, (0, .21, .071), (.03, .12, .014), (-.18, 0, 0), b=0)
        if art == 'frau': lat(k, [(.07, .36), (.058, .45), (0, .475)], WS if c == T else T, 6, (0, 0, -.014)); lat(k, [(.064, .425), (.06, .445)], BE, 6, (0, 0, -.01), cap=False)
        elif art == 'pelz': lat(k, [(.075, .41), (.08, .45)], PE, 7, cap=False); lat(k, [(.06, .45), (.045, .5), (0, .52)], T if c != T else RT, 7)
        elif art == 'helm': lat(k, [(.066, .4), (.05, .47), (0, .57)], [STA, 0xaab2ba], 7); lat(k, [(.092, .31), (.064, .41)], EIS, 7, (0, 0, -.018), cap=False); rundschild(k, (-.13, .2, .06), .11, -.3, T, WS, 8)
        elif art == 'kapuze': lat(k, [(.085, .33), (.068, .44), (0, .52)], T if c != T else 0x6c5a44, 6, (0, 0, -.016))
        else: k.ball(0xd8a84e, (0, .425, -.012), .057, 0); lat(k, [(.062, .405), (.06, .425)], T if c != T else BE, 7, cap=False)
def stand62(k, p, ry=0, art=0, w=.95):
    """Marktstand unter Segeltuch: 0 Honig und Wachs, 1 Pelze, 2 Bernstein und Schmuck, 3 Fisch, 4 Salz und Korn"""
    with k.at(p, ry):
        [stamm(k, (-w / 2, .06 + i * .12, .28), (w / 2, .06 + i * .12, .28), (ST, ST3)[i % 2], .12, .1) for i in range(2)]; bx(k, BO, (0, .26, .06), (w, .04, .54), ohne=()); [bx(k, BO2, (q * w * .42, 0, -.12), (.06, .26, .06)) for q in (1, -1)]; [k.rod(BO2, (q * w * .47, 0, z), (q * w * .47, 1.0 if z < 0 else .81, z), .024, 5) for q in (1, -1) for z in (-.28, .36)]
        tent_ = [(-w / 2 - .1, 1.02, -.32), (w / 2 + .1, 1.02, -.32), (w / 2 + .1, .8, .46), (-w / 2 - .1, .8, .46)]; m = 5; q = lambda u, v: tuple(V3(tent_[0]).lerp(V3(tent_[1]), u).lerp(V3(tent_[3]).lerp(V3(tent_[2]), u), v)); [two_(k, T if i % 2 == 0 else WS, [q(i / m, 1), q((i + 1) / m, 1), q((i + 1) / m, 0), q(i / m, 0)]) for i in range(m)]; [two_(k, WS if i % 2 == 0 else T, [q(i / m, 1), (lambda a: (a[0], a[1] - .1, a[2]))(q((i + .5) / m, 1)), q((i + 1) / m, 1)]) for i in range(m)]
        if art == 0: [honig(k, (x, .3, z), .6) for x, z in ((-.34, .1), (-.15, .02), (.04, .14))]; lat(k, [(.09, 0), (.09, .08)], BE2, 8, (.3, .3, .06)); lat(k, [(.07, .08), (.07, .14)], BE, 8, (.3, .3, .06))
        elif art == 1: fellstapel(k, (-.26, .3, .06), .85); [fell(k, (x, .56, .38), .36, c) for x, c in ((-.3, PE3), (.0, PE2), (.3, PE))]; fellstapel(k, (.24, .3, .06), .75)
        elif art == 2: bernst(k, (-.28, .3, .06), .9); bernst(k, (.02, .3, .08), .75); qz(k, RT, (.3, .306, .06), (.24, .34)); [k.ball(BE2, (.23 + i * .07, .325, .06 + .06 * (i % 2)), .026, 0) for i in range(3)]
        elif art == 3: [k.add([(x - .05, .325, z - .14), (x + .05, .325, z - .14), (x, .35, z), (x, .32, z + .16), (x + .05, .325, z + .22), (x - .05, .325, z + .22)], [(2, 1, 0), (0, 3, 2), (2, 3, 1), (5, 4, 3)], 0xa9bcc4, jit=.08) for x, z in ((-.33, .05), (-.18, .08), (-.03, .04))]; bar(k, (.28, .3, .04), .6, BO)
        else: [sck(k, (x, .3, .06), .7, c) for x, c in ((-.3, WS), (-.05, HI2))]; korb(k, (.26, .3, .08), .85, 0xe8d28a)
def wagen(k, p, ry=0, s=1., ladung='fell'):
    """Lastschlitten mit hohen Kufen"""
    with k.at(p, ry, s):
        [schlauch(k, BO2, [(q * .18, .03, -.48), (q * .18, .03, .3), (q * .17, .1, .5), (q * .15, .3, .6)], [.026] * 4, 4, ende=True, anfang=True) for q in (1, -1)]; [bx(k, BO, (0, .1, z), (.44, .04, .06), ohne=()) for z in (-.35, 0, .3)]; [bx(k, BO2, (q * .18, .03, z), (.035, .09, .035)) for q in (1, -1) for z in (-.35, 0, .3)]; bx(k, HI2, (0, .14, -.03), (.44, .03, .84), ohne=()); [bx(k, T, (q * .215, .16, -.03), (.03, .13, .84), ohne=()) for q in (1, -1)]
        if ladung == 'fell': [fellstapel(k, (0, .17, z), .95) for z in (-.24, .12)]
        elif ladung == 'faesser': [bar(k, (0, .17, z), .85, BO) for z in (-.26, .06)]
        elif ladung == 'holz': stp(k, (0, .17, -.02), 2, 3, .8, .06, PI / 2, 0x7a5a42, ST)
        elif ladung == 'stein': [k.rock(STE, (x, .24, z), .13, 9) for x, z in ((-.08, -.24), (.09, .0), (-.05, .2))]
def rumpfb(k, p, ry=0, s=1., kopf=True, schilde=True, c=BO, riemen=False, y=0.):
    """Kleines Drachenboot: vier Plankengänge, oberster in Spielerfarbe, geschwungene Steven, kleiner Drachenkopf (Bug nach +z); Kiel bei y"""
    with k.at(p, ry, s), k.at((0, y, 0)):
        S = [(-1.12, .015, .34, .3), (-.78, .2, .14, .1), (-.35, .31, .04, .0), (.1, .32, .02, 0), (.55, .25, .07, .03), (.88, .13, .2, .14), (1.12, .015, .38, .34)]; W = (.12, .62, .88, 1.0, 1.04); YY = (0, .3, .58, .8, 1.); n = len(S); q = lambda i, j, e: (lambda z, w, t, b: (e * (w * W[j] + .012 * j), b + (.36 + t - b) * YY[j], z))(*S[i])
        for j in range(4):
            cc = T if j == 3 else (tint(c, .82), c, tint(c, 1.14))[j]
            for e in (1, -1): V = [q(i, j, e) for i in range(n)] + [q(i, j + 1, e) for i in range(n)]; F = [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)]; k.add(V, [f if e < 0 else f[::-1] for f in F], cc, mt(cc), jit=.05); k.add(V, [f[::-1] if e < 0 else f for f in F], BO2, jit=.04)
        fl(k, BO2, [(e_ * S[i][1] * .8, .2 + S[i][3] * .7, S[i][0]) for e_, R in ((1, range(n - 1, -1, -1)), (-1, range(n))) for i in R]); [bx(k, HI2, (0, .3, z), (.5, .03, .09), ohne=()) for z in (-.45, -.1, .28)]; stamm(k, (0, .015, -.8), (0, .015, .9), STD, .07, .06, STD)
        [schlauch(k, STD, P, R, 5, ende=True) for P, R in (([(0, .28, 1.02), (0, .62, 1.17), (0, .86, 1.2), (0, 1.0, 1.28)], [.05, .045, .04, .04]), ([(0, .28, -1.02), (0, .62, -1.17), (0, .84, -1.18), (0, .92, -1.1)], [.05, .042, .035, .02]))]
        if kopf: drachenk(k, (0, .98, 1.28), .9)
        schilde and [rundschild(k, (e * (S_ + .05), .37, z), .12, e * PI / 2, (T, RT)[i % 2], (WS, BE)[i % 2], 8) for e in (1, -1) for i, (z, S_) in enumerate(((-.55, .28), (-.22, .33), (.12, .34), (.45, .29)))]
        riemen and [k.rod(HI2, (q_ * .1, .36, -.6), (q_ * .16, .4, .7), .014, 4) for q_ in (1, -1)]
def drachenk(k, p, s=1.):
    """Kleiner geschnitzter Drachenkopf, Blick +z"""
    with k.at(p, 0, s): brett(k, BO2, [(-.08, -.06), (.05, -.08), (.2, -.03), (.23, .03), (.13, .035), (.22, .07), (.2, .12), (.1, .12), (.06, .2), (.02, .12), (-.04, .18), (-.08, .08)], .08, None, 'x'); [k.ball(BE, (e * .044, .075, .07), .018, 0) for e in (1, -1)]
def winde(k, p, ry=0, s=1.):
    """Große Seilwinde: stehendes Gestell, Trommel mit Tauwerk, Kreuz aus Handspaken an beiden Enden; Achse entlang x"""
    with k.at(p, ry, s):
        [bx(k, ST2, (e * .34, 0, 0), (.12, .1, .9)) for e in (1, -1)]; [k.beam(BO2, (e * .34, .08, q * .34), (e * .34, .66, 0), .09, .09, 0) for e in (1, -1) for q in (1, -1)]; [bx(k, T, (e * .34, .56, 0), (.13, .2, .17), ohne=()) for e in (1, -1)]; k.rod(ST3, (-.52, .62, 0), (.52, .62, 0), .06, 6); k.rod(SEIL, (-.2, .62, 0), (.2, .62, 0), .13, 9); [k.rod(tint(SEIL, .78), (x - .012, .62, 0), (x + .012, .62, 0), .137, 9) for x in (-.13, -.045, .045, .13)]
        for e in (1, -1): [k.beam(HI2, (e * .47, .62 - math.sin(a) * .42, -math.cos(a) * .42), (e * .47, .62 + math.sin(a) * .42, math.cos(a) * .42), .05, .05, 0) for a in (.35, .35 + PI / 2)]
def rollbahn(k, p, L, w=.9, ry=0, h0=0., h1=0., st=.3, kufen=True):
    """Rollenbahn entlang z: zwei Längsbalken, quer liegende Rundhölzer; h0/h1 = Höhe hinten/vorn"""
    with k.at(p, ry):
        [k.beam(ST2, (e * w * .32, h0 + .05, -L / 2), (e * w * .32, h1 + .05, L / 2), .1, .1, 0) for e in (1, -1)] if kufen else None; m = round(L / st)
        for i in range(m): t = (i + .5) / m; y = h0 + (h1 - h0) * t + .145; stamm(k, (-w / 2, y, -L / 2 + L * t), (w / 2, y, -L / 2 + L * t), (ST, ST3, ST2, BO)[i % 4], .11, .12)
def brunnen62(k, p, s=1., ry=0):
    """Blockbrunnen mit Schindeldach"""
    with k.at(p, ry, s): block(k, .5, .5, 2, 0, .15, .11, .07); qz(k, 0x5fa0bc, (0, .24, 0), (.44, .44)); [pfosten(k, e * .3, 0, 0, .92, .06) for e in (1, -1)]; k.rod(BO, (-.32, .66, 0), (.32, .66, 0), .035, 6); k.rod(SEIL, (0, .66, 0), (0, .46, 0), .012, 3); lat(k, [(.055, .34), (.07, .48)], HI2, 7, cap=0x5fa0bc); [bahn(k, (e * -.4, .86, e * .32), (e * .4, .86, e * .32), (e * .4, 1.16, 0), (e * -.4, 1.16, 0), (T,) if e > 0 else SF, 3, .03, .05, True) for e in (1, -1)]
def bank(k, p, ry=0, L=.8):
    """Tafel aus halbiertem Stamm mit Honigtopf und Brot"""
    with k.at(p, ry): bx(k, HI2, (0, .24, 0), (L, .05, .28), ohne=()); [stamm(k, (e * L * .34, .06, -.16), (e * L * .34, .06, .16), ST2, .12, .12) for e in (1, -1)]; [bx(k, BO2, (e * L * .34, .1, 0), (.08, .15, .16)) for e in (1, -1)]; [stamm(k, (-L * .45, .07, e * .3), (L * .45, .07, e * .3), (ST, ST3)[e > 0], .14, .13) for e in (1, -1)]; honig(k, (-L * .28, .29, 0), .5); k.blob(0xb5783c, (.05, .32, .02), (.09, .045, .07), 0, .05)
def schildw(k, p, n=3, ry=0):
    with k.at(p, ry): L = n * .34; [bx(k, BO2, (q * L / 2, 0, 0), (.06, .55, .06)) for q in (1, -1)]; [bx(k, BO, (0, y, 0), (L, .045, .035), ohne=()) for y in (.14, .42)]; [rundschild(k, ((i + .5) / n * L - L / 2, .3, .024), .15, 0, (T, RT, T, BO2)[i % 4], (WS, BE, BE, WS)[i % 4]) for i in range(n)]
def speerst(k, p, ry=0, n=4): stand_(k, p, ry, .9, 'spear', n)
def axtst(k, p, ry=0, n=4): stand_(k, p, ry, .9, 'axe', n)
def zaun(k, P, h=.3):
    """Stangenzaun aus gespaltenen Hölzern"""
    for (a, b), (c, d) in zip(P, P[1:]): L = math.hypot(c - a, d - b); n = max(1, round(L / .5)); [k.rod(ST2, (a + (c - a) * i / n, 0, b + (d - b) * i / n), (a + (c - a) * i / n, h + .08, b + (d - b) * i / n), .03, 4) for i in range(n + 1)]; [k.rod((ST3, BO)[j], (a, y, b), (c, y, d), .02, 4) for j, y in enumerate((h * .5, h))]
# ====================================================================== Haupthallen
def hall_0_62(k):                                                       # Lager am Fluss: Blockhalle auf Unterstock mit Außentreppe, Palisade auf Stelzen, Boot auf Böcken, Pelzgestell
    bod(k, 5.85, 5.85, GND); weg(k, (.35, 0, 1.55), 1.0, 2.3)
    haus(k, (.1, 0, -1.2), 1.7, 3.4, 7, 1.15, -PI / 2, .5, (1,), 5, fv=(-.35, .35), fh=(-.35, .35), fr=(-1.15, .75, 1.3), fl_=(-1.1, 0, 1.1), tr=-.15, rauch=.9, u=.155, tl=.95)
    stelzen(k, (-2.7, -2.62), (2.7, -2.62), .5, .5, .5, .19); stelzen(k, (-2.66, 1.4), (-2.66, -2.3), .5, .5, .5, .19)
    [baerpf(k, (.35 + q * .78, 0, 2.62), 1.0) for q in (1, -1)]
    [k.beam(BO2, (-1.6 + e * .36, 0, z), (-1.6 - e * .36, .5, z), .07, .07, 0) for e in (1, -1) for z in (.8, 1.75)]; rumpfb(k, (-1.6, .28, 1.27), 0, .98, True, False); lt(k, (-.95, 0, 1.35), -PI / 2, 0x8a6a48, 'bar', 1, HAUT2); pelze(k, (1.95, 0, .75), -.35, 3); bank(k, (1.95, 0, 1.75), .15, .95); feuerstelle(k, (1.25, 0, 1.2), .85); fichte(k, (2.45, 0, -.65), 1.15); fichte(k, (2.5, 0, .1), .85)
    lt(k, (.3, 0, 1.75), .2, T, 'helm'); lt(k, (1.5, 0, 2.1), 2.6, T, 'pelz', 1, HAUT4); lt(k, (.75, 0, .95), -.6, WS, 'frau', 1, HAUT3); fahne62(k, (-2.3, 0, 2.55), 1.9); fahne62(k, (2.6, 0, 2.5), 1.8); k.mark('spots', (.35, 0, 2.2), PI)
def hall_1_62(k):                                                       # Fürstenhof: Terem mit zwei Türmen, hoher Halle und großer Freitreppe, Speicher, Bohlenplatz
    bod(k, 5.88, 5.88, GND); weg(k, (0, 0, 1.55), 1.25, 2.5, 0, .22); weg(k, (0, .014, .62), 3.4, .55, 0, .3)
    haus(k, (.35, 0, -1.45), 1.75, 2.9, 9, 1.3, -PI / 2, .72, (1, 2), 6, fv=(-.4, .4), fh=(-.4, .4), fr=(-1.0, 1.0), fl_=(-1.0, 0, 1.0), tr=0., rauch=.7, u=.155, tl=1.1)
    terem(k, (-1.85, 0, -1.45), 1.25, 13, 1.9, .62, .17, 0, 6, (1,), .155, True); terem(k, (2.3, 0, -1.55), .82, 7, 1.15, .45, .12, 0, 5, (1,), .155, False, fens=2)
    haus(k, (-1.95, 0, .85), 1.15, 1.7, 5, .85, 0, 0, (1,), 4, tv=0, fr=(-.3, .4), fl_=(-.5, .4), rauch=None); schuppen(k, (2.05, 0, .75), 1.15, 1.6, .85, 0); [bar(k, (x, 0, z), .95, BO) for x, z in ((1.75, .25), (2.05, .2), (1.9, .52))]; fellstapel(k, (2.3, 0, .75)); fellstapel(k, (2.05, 0, 1.2), .9); [beute(k, (x, 0, 2.25), 1.) for x in (1.45, 1.95)]
    [baerpf(k, (q * .85, 0, 2.62), 1.15) for q in (1, -1)]; brunnen62(k, (-.85, 0, 1.75), .8, .2); schildw(k, (-1.95, 0, 2.15), 3, .1)
    lt(k, (-.35, 0, 1.55), .4, T, 'helm'); lt(k, (.3, 0, 2.05), -.4, RT, 'frau', 1, HAUT3); lt(k, (.4, 0, 1.35), .1, T, 'helm', 1, HAUT4); [fahne62(k, (q * 2.75, 0, 2.55), 1.7) for q in (1, -1)]; k.mark('spots', (0, 0, 2.3), PI)
def hall_2_62(k):                                                       # Fürstenburg: Halle über zwei Stockwerke zwischen drei Teremtürmen, Doppeltreppe, verbundene Seitenflügel mit Galerie
    bod(k, 5.9, 5.9, GND); weg(k, (0, 0, 1.75), 1.5, 2.2, 0, .24); weg(k, (0, .014, .72), 3.0, .5, 0, .3)
    haus(k, (0, 0, -1.35), 1.95, 3.3, 11, 1.4, -PI / 2, .8, (1, 2), 6, fr=(-.75, .75), fl_=(-1.2, -.4, .4, 1.2), tr=0., rauch=None, u=.16, st=.3, tl=1.15)
    terem(k, (0, 0, -1.7), 1.15, 6, 2.0, .66, .2, 0, 6, (1,), .16, False, hoch=False, unten=False, y=1.6); [terem(k, (q * 2.15, 0, -1.45), 1.15, 12, 1.7, .6, .15, 0, 6, (1,), .16, False) for q in (1, -1)]
    for q in (1, -1): haus(k, (q * 2.05, 0, .75), 1.2, 2.0, 6, .95, 0, 0, (1,), 4, tv=0, fr=(-.5, .5), fl_=(-.5, .5), rauch=.1, u=.155)
    [baerpf(k, (q * 1.0, 0, 2.62), 1.3) for q in (1, -1)]; [beute(k, (-1.2, 0, z), .9, PI / 2) for z in (1.35, 1.7)]; bernst(k, (1.15, 0, 1.45), 1.2); fellstapel(k, (1.15, 0, 1.05))
    lt(k, (-.6, 0, 1.6), .5, T, 'helm'); lt(k, (.55, 0, 1.75), -.7, RT, 'frau', 1, HAUT3); lt(k, (.15, 0, 2.2), 2.4, T, 'pelz', 1, HAUT2); lt(k, (-.55, 0, 2.3), .3, T, 'helm', 1, HAUT4); [fahne62(k, (q * 2.75, 0, 2.65), 1.8) for q in (1, -1)]; k.mark('spots', (0, 0, 2.35), PI)
# ====================================================================== Wohnhäuser
def fhome_62_0(k):                                                      # a: Fallensteller: kleines Blockhaus, Pelze am Gestell
    bod(k, 2.85, 2.85, GND); haus(k, (-.3, 0, -.4), 1.15, 1.45, 5, .9, 0, 0, (1,), 4, tv=0, fr=(-.3, .3), fl_=(0,), fh=(0,), rauch=-.25); pelze(k, (.85, 0, .5), -.3, 2); lt(k, (.35, 0, .85), .8, T, 'pelz', 1, HAUT2); stp(k, (.75, 0, -.6), 3, 3, .7, .07, PI / 2, 0x7a5a42, ST); weg(k, (-.3, 0, 1.0), .5, .6); fahne62(k, (1.2, 0, 1.0), 1.3, .5, .32)
def fhome_62_0_b(k):                                                    # b: Fischerkate auf Pfählen mit Außentreppe, Einbaum, Trockenfisch
    bod(k, 2.85, 2.85, GND)
    with k.at((-.1, 0, -.6)): [k.rod(ST2, (a * x, 0, b * .4), (a * x, .4, b * .4), .06, 6) for a in (1, -1) for b in (1, -1) for x in (.35, .75)]; bx(k, BO, (0, .36, 0), (1.95, .07, 1.12), ohne=()); haus(k, (0, .4, 0), .95, 1.6, 4, .8, -PI / 2, 0, (1,), 4, fr=(.5,), fl_=(-.4, .4), fv=(0,), rauch=.45, sockel=False); treppe(k, (-.25, 0, .54), .46, .62, 0, .5, .34, True, .62)
    fischg(k, (.8, 0, .55), .2, 5); rumpfb(k, (.7, .0, 1.12), PI / 2 - .1, .5, False, False); lt(k, (-.85, 0, .75), .3, T, 'bar', 1, HAUT3); fahne62(k, (-1.25, 0, 1.05), 1.3, .5, .32)
def fhome_62_0_c(k):                                                    # c: Zeidler: Haus, Klotzbeuten, Fichten
    bod(k, 2.85, 2.85, GND); haus(k, (.0, 0, -.7), 1.0, 1.75, 5, .82, -PI / 2, 0, (1,), 4, fr=(-.5, .55), fl_=(-.4, .4), fv=(0,), fh=(0,), rauch=-.4); tuer(k, (.05, 0, -.2), .3, .52, stufe=True); [beute(k, (x, 0, z), 1.) for x, z in ((-1.0, .35), (-.62, .55), (-1.0, .85))]; fichte(k, (1.05, 0, .1), .95); lt(k, (-.35, 0, 1.0), -.9, T, 'kapuze', 1, HAUT); [honig(k, (x, 0, z), .8) for x, z in ((.25, .8), (.45, .95))]; fahne62(k, (1.22, 0, 1.0), 1.3, .5, .32)
def fhome_62_1(k):                                                      # a: Hof mit hohem Haus und überdachter Treppe, Brunnen
    bod(k, 2.9, 2.9, GND); haus(k, (0, 0, -.6), 1.15, 1.9, 7, .95, -PI / 2, .42, (1,), 4, fr=(-.6, .65), fl_=(-.5, .5), fh=(0,), tr=.05, rauch=.5, tl=.7); beute(k, (-1.0, 0, .55), 1.); beute(k, (-.75, 0, .75), .95); fichte(k, (1.15, 0, .45), .8); lt(k, (.6, 0, 1.05), -.5, T, 'frau', 1, HAUT3); lt(k, (-.45, 0, 1.15), .5, 0x8a6a48, 'pelz', 1, HAUT2); fahne62(k, (-1.3, 0, .2), 1.5, .5, .34)
def fhome_62_1_b(k):                                                    # b: Haus des Pelzhändlers mit Schuppen voller Ballen, Lastschlitten
    bod(k, 2.9, 2.9, GND); haus(k, (-.6, 0, -.35), 1.15, 1.75, 6, .95, 0, 0, (1,), 4, tv=0, fr=(-.45,), fl_=(-.45, .1), fh=(0,), rauch=-.35); schuppen(k, (.75, 0, -.35), .95, 1.35, .7, 0, .6); [fellstapel(k, (.75, 0, z), .95) for z in (-.75, -.3)]; pelze(k, (.75, 0, .28), 0, 2, .55); wagen(k, (.7, 0, 1.0), PI / 2 - .2, .75); lt(k, (-.05, 0, .95), .9, T, 'pelz', 1, HAUT); fahne62(k, (-1.28, 0, 1.05), 1.5, .5, .34)
def fhome_62_1_c(k):                                                    # c: Bernsteinschnitzer: zwei Häuser im Winkel, Werkbank mit Körben
    bod(k, 2.9, 2.9, GND); haus(k, (.05, 0, -.8), .98, 2.1, 6, .85, -PI / 2, 0, (1,), 4, fr=(.75,), fl_=(-.6, 0, .6), fv=(0,), rauch=None); haus(k, (-.68, 0, .35), .82, 1.05, 5, .7, 0, 0, (0,), 3, tv=0, fl_=(0,), fr=(), ov=.15, oz=.14); tuer(k, (.3, 0, -.31), .28, .5, stufe=True); bank(k, (.65, 0, .55), .1, .8); bernst(k, (.72, .29, .55), .6); bernst(k, (1.15, 0, .75), 1.); lt(k, (.55, 0, .95), PI, T, 'bar', 1, HAUT2); fahne62(k, (-1.3, 0, 1.1), 1.5, .5, .34)
def fhome_62_2(k):                                                      # a: Bojarenhaus: Haus mit Teremturm und Freitreppe
    bod(k, 2.95, 2.95, GND); haus(k, (.4, 0, -.6), 1.2, 1.55, 8, .95, -PI / 2, .55, (1,), 4, fl_=(-.35, .35), fv=(0,), fr=(), tr=0., rauch=.35, tl=.75); terem(k, (-.75, 0, -.65), .88, 9, 1.25, .5, .13, 0, 5, (1,), .15, True, fens=2); lt(k, (-.3, 0, .75), .5, T, 'helm'); lt(k, (.95, 0, .8), -.3, RT, 'frau', 1, HAUT3); fichte(k, (1.25, 0, .3), .7); [beute(k, (x, 0, .75), .8) for x in (-1.15, -.85)]; fahne62(k, (-1.3, 0, 1.15), 1.6, .52, .36)
def fhome_62_2_b(k):                                                    # b: Schiffsherr: Haus über offenem Bootsschuppen, das Boot ragt heraus
    bod(k, 2.95, 2.95, GND)
    with k.at((-.3, 0, -.35)): [stamm(k, (e * .72, (i + .5) * .15, -.95), (e * .72, (i + .5) * .15, .8), (ST, ST3, ST2)[i % 3], .15, .15) for i in range(5) for e in (1, -1)]; [stamm(k, (-.82, (i + .5) * .15, -.8), (.82, (i + .5) * .15, -.8), (ST3, ST)[i % 2], .15, .15) for i in range(5)]; bx(k, BO2, (0, .74, -.0), (1.72, .08, 1.9), ohne=()); haus(k, (0, .78, -.05), 1.35, 1.55, 5, 1.0, 0, 0, (1,), 4, fv=(-.36, .36), fh=(-.3, .3), fr=(-.4, .35), fl_=(-.4, .35), sockel=False, rauch=-.3); [bx(k, WS, (0, .84, .93), (1.72, .03, .03), ohne=()), bx(k, T, (0, .8, .94), (1.72, .05, .06), ohne=())]
    rumpfb(k, (-.3, .06, .1), 0, .92, True, False); rollbahn(k, (-.3, 0, .72), 1.3, .8, 0, -.05, -.05, .26, False)
    [bx(k, BO, (.72, 0, .75 - i * .2), (.4, .1 + i * .155, .2), ohne=(0,)) for i in range(5)]; lt(k, (.35, 0, 1.05), -.7, T, 'pelz', 1, HAUT2); bar(k, (1.15, 0, .7), .9, BO); bar(k, (1.15, 0, .98), .85, BO); fahne62(k, (1.3, 0, 1.2), 1.6, .52, .36, -1)
def fhome_62_2_c(k):                                                    # c: Badehaus und Methaus unter zwei Dächern, Tafel im Freien
    bod(k, 2.95, 2.95, GND); haus(k, (.0, 0, -.75), 1.15, 2.2, 7, .98, -PI / 2, .3, (1,), 4, fr=(-.75, .75), fl_=(-.6, 0, .6), fv=(0,), fh=(0,), tr=-.05, rauch=.6, tl=.55); haus(k, (-.92, 0, .5), .8, .95, 4, .65, 0, 0, (0,), 3, tv=0, fl_=(0,), ov=.14, oz=.13, rauch=-.1); bank(k, (.85, 0, .75), .1, .9); [bar(k, (x, 0, .12), .9, BO) for x in (.75, 1.05)]; lt(k, (.7, 0, 1.2), PI, T, 'bar', 1, HAUT); lt(k, (1.15, 0, 1.2), PI + .3, RT, 'pelz', 1, HAUT4); lt(k, (.05, 0, 1.15), .3, T, 'frau', 1, HAUT3); fahne62(k, (-1.3, 0, 1.2), 1.5, .52, .36)
# ====================================================================== Volksbau: Wolok
def uniq_62(k):                                                         # Schleppstelle: Rollenbahn quer über den Platz, darauf ein Drachenboot, zwei große Winden mit Seilen, Bootsschuppen, Haus des Lotsen
    bod(k, 4.45, 4.45, GND); platz(k, (.1, 0, .35), 1.7, 3.6)
    with k.at((.05, 0, .1)):
        [k.beam(ST2, (e * .36, .1, -1.0), (e * .36, .1, 2.0), .14, .14, 0) for e in (1, -1)]; [k.beam(ST2, (e * .36, .1, -.95), (e * .36, .72, -2.1), .14, .14, 0) for e in (1, -1)]
        for i in range(14): z = 1.92 - i * .3; y = .235 if z > -.95 else .235 + (-.95 - z) * .54; stamm(k, (-.72, y, z), (.72, y, z), (ST3, BO, ST, ST2)[i % 4], .15, .15)
        [[k.rod(ST2, (e * .36, 0, z), (e * .36, h, z), .07, 6) for e in (1, -1)] for z, h in ((-1.55, .36), (-2.05, .64))]
        for z in (-.45, .62): stamm(k, (-.55, .36, z), (.55, .36, z), BO2, .13, .16); [k.beam(BO2, (e * .52, .3, z), (e * .37, .68, z), .08, .08, 0) for e in (1, -1)]
        k.st.append(k.st[-1] @ Matrix.Translation((0, .42, .08))); rumpfb(k, (0, 0, 0), 0, 1.25, True, True); k.st.pop()
        [k.rod(SEIL, (e * .1, .82, 1.44), (e * 1.42, .7, 1.78), .018, 4) for e in (1, -1)]; [k.rod(SEIL, (e * .28, .7, -.9), (e * .9, .05, -1.55), .014, 4) for e in (1, -1)]; [k.rod(ST2, (e * .9, 0, -1.55), (e * .93, .22, -1.62), .045, 5) for e in (1, -1)]
    [winde(k, (e * 1.55 + .05, 0, 1.62), PI / 2 - e * .25 if False else 0, .95) for e in (1, -1)]
    schuppen(k, (-1.5, 0, -.9), 1.05, 2.0, 1.15, 0, .85, (1,), 4); rumpfb(k, (-1.5, .1, -.85), 0, .8, False, False, ST3); [bx(k, BO2, (-1.5, 0, z), (.7, .12, .1)) for z in (-1.4, -.35)]
    haus(k, (1.6, 0, -1.1), .95, 1.35, 7, .85, 0, 0, (1,), 4, tv=0, fr=(-.3, .3), fl_=(-.25, .3), fh=(0,), rauch=-.3, ov=.16, oz=.18); stp(k, (1.6, 0, .35), 3, 4, .8, .09, 0, 0x7a5a42, ST); lat(k, [(.19, 0), (.2, .05), (.19, .1), (.2, .15), (.12, .17)], [SEIL, tint(SEIL, .85), SEIL, tint(SEIL, .9)], 9, (-1.5, 0, .65), cap=DU); fellstapel(k, (-1.95, 0, .85)); bar(k, (-1.15, 0, .7), .95, BO)
    lt(k, (1.02, 0, 1.75), .7, T, 'bar', 1, HAUT); lt(k, (-.95, 0, 1.75), -.7, T, 'pelz', 1, HAUT2); lt(k, (.95, 0, .55), -PI / 2, T, 'helm', 1, HAUT4); lt(k, (-.85, 0, .25), PI / 2, 0x8a6a48, 'bar', 1, HAUT3); [fahne62(k, (x, 0, z), 1.7) for x, z in ((-2.05, 2.0), (2.08, 2.0))]; k.mark('spots', (.05, 0, 2.05), PI)
# ====================================================================== Militär
def puppe62(k, p, ry=0):
    with k.at(p, ry): k.rod(ST2, (0, 0, 0), (0, .62, 0), .05, 6); k.rod(BO2, (-.24, .46, 0), (.24, .46, 0), .028, 5); lat(k, [(.1, .22), (.11, .4), (.07, .52)], [HI2, T], 7); lat(k, [(.075, .6), (.055, .68), (0, .78)], [EIS, STA], 7); rundschild(k, (.2, .4, .05), .13, 0, T, WS, 8)
def n62_barracks_0(k):                                                  # Halle der Druschina: Blockhalle, Übungsplatz, Schildgestell, Äxte
    bod(k, 4.45, 4.45, GND); platz(k, (0, 0, .95), 2.8, 2.0); haus(k, (0, 0, -1.2), 1.35, 3.0, 7, 1.0, -PI / 2, .3, (1,), 4, fr=(-1.1, 1.1), fl_=(-1.0, 0, 1.0), fv=(-.25, .25), fh=(0,), tr=0., rauch=.9, tl=.55); [puppe62(k, (x, 0, .85), a) for x, a in ((-1.25, .3), (1.2, -.3))]; schildw(k, (1.6, 0, 1.5), 2, -.5); axtst(k, (-1.65, 0, 1.55), .5); lt(k, (-.95, 0, 1.35), PI, T, 'helm'); lt(k, (.85, 0, 1.45), PI - .4, T, 'helm', 1, HAUT2); lt(k, (.05, 0, 1.4), .2, 0x8a6a48, 'pelz', 1, HAUT3); [fahne62(k, (q * 2.0, 0, 2.02), 1.6) for q in (1, -1)]; k.mark('spots', (.1, 0, 1.9), PI)
def n62_barracks_1(k):                                                  # Hof der Leibwache: Halle mit Teremturm, Flügel, Palisade auf Stelzen
    bod(k, 4.45, 4.45, GND); platz(k, (.1, 0, 1.0), 1.9, 2.0); haus(k, (.5, 0, -1.2), 1.45, 2.4, 8, 1.1, -PI / 2, .45, (1,), 5, fr=(-.85, .85), fl_=(-.8, 0, .8), fv=(-.28, .28), tr=0., rauch=.6, tl=.7); terem(k, (-1.4, 0, -1.2), 1.05, 11, 1.5, .55, .15, 0, 5, (1,), .15, True); haus(k, (1.55, 0, .85), .9, 1.35, 5, .75, 0, 0, (1,), 3, tv=0, fr=(0,), fl_=(-.3, .3), ov=.16, oz=.17); stelzen(k, (-1.95, 1.75), (-1.95, -.35), .45, .42, .42, .17); schildw(k, (-1.35, 0, 1.2), 2, .6); puppe62(k, (-.55, 0, 1.0), .2); lt(k, (-.45, 0, 1.55), PI, T, 'helm'); lt(k, (.25, 0, 1.3), .4, T, 'helm', 1, HAUT4); lt(k, (.75, 0, 1.75), -.5, RT, 'bar', 1, HAUT2); [fahne62(k, (x, 0, 2.08), 1.65) for x in (-1.45, 2.08)]; k.mark('spots', (.05, 0, 1.95), PI)
def ziel(k, p, ry=0):
    """Zielscheibe aus Baumscheibe mit Bärenfell-Ring"""
    with k.at(p, ry): [k.beam(BO2, (e * .22, 0, .04), (e * .1, .66, -.05), .04, .04, 0) for e in (1, -1)]; k.beam(BO2, (0, 0, -.34), (0, .55, -.05), .04, .04, 0); [lat(k, [(r, 0), (r, .03)], c, 11, (0, .4, z), rx=PI / 2, cap=c) for r, c, z in ((.27, HI2, 0), (.21, T, .012), (.14, WS, .024), (.07, BE, .036))]; [k.rod(BO, (x, .4 + y, .06), (x * 1.3, .45 + y, .3), .011, 4) for x, y in ((.05, .03), (-.08, .09))]
def n62_range_0(k):                                                     # Schießplatz der Jäger am Waldrand
    bod(k, 4.45, 4.45, GND); platz(k, (.5, 0, .35), 2.5, 2.9); haus(k, (-1.4, 0, -.7), 1.1, 1.9, 6, .9, 0, 0, (1,), 4, tv=0, fr=(-.5, .2), fl_=(-.5, .3), rauch=None); [ziel(k, (x, 0, -1.45), 0) for x in (.1, .85, 1.6)]; zaun(k, ((-.35, -2.0), (2.05, -2.0), (2.05, -.6)), .36); stand_(k, (-.15, 0, 1.55), .3, .8, 'bow', 3); pelze(k, (-1.45, 0, 1.2), .15, 3); [lt(k, (x, 0, .95), PI, c, a, 1, h) for x, c, a, h in ((.4, T, 'pelz', HAUT), (1.15, T, 'kapuze', HAUT2))]; fichte(k, (1.95, 0, .3), 1.); [fahne62(k, (2.02 if q > 0 else -.4, 0, 2.02), 1.55) for q in (1, -1)]; k.mark('spots', (.4, 0, 1.9), PI)
def n62_range_1(k):                                                     # Schützenhof: Haus auf Unterstock, überdachte Bahn, Schützensteg auf Stelzen
    bod(k, 4.45, 4.45, GND); platz(k, (.6, 0, .45), 2.5, 2.8); haus(k, (-1.4, 0, -.2), 1.15, 2.1, 8, .95, 0, .5, (1,), 4, fr=(-.6, .5), fl_=(-.6, .0, .6), fh=(0,), tr2=0., rauch=-.4, tl=.8)
    with k.at((.85, 0, -1.65), PI / 2): schuppen(k, (0, 0, 0), .8, 2.3, .85, 0, .5, (1,), 3)
    [ziel(k, (x, 0, -1.6), 0) for x in (.1, .85, 1.6)]; terem(k, (-1.45, 0, -1.7), .6, 9, .85, .4, .1, 0, 4, (1,), .15, False, fens=2) if False else None; stelzen(k, (1.95, 1.15), (.15, 1.15), .42, .42, .2, .16, False); [lt(k, (x, .45, 1.2), PI, c, a, .95, h) for x, c, a, h in ((.45, T, 'pelz', HAUT), (1.05, T, 'helm', HAUT4), (1.6, T, 'kapuze', HAUT3))]; stand_(k, (.05, 0, 1.65), .2, .8, 'bow', 3); fellstapel(k, (1.75, 0, 1.75)); [fahne62(k, (2.05 if q > 0 else -.62, 0, 2.05), 1.65) for q in (1, -1)]; k.mark('spots', (.6, 0, 1.9), PI)
def stallh(k, p, L, B=1.1, n_=6, dh=.85, n=4, cs=RO, ry=0, **kw):
    """Pferdestall: rechte Langseite (+x) mit offenen Boxen, darin Pferdeköpfe"""
    with k.at(p, ry):
        haus(k, (0, 0, 0), B, L, n_, dh, 0, 0, (1,), 4, fl_=[(i + .5) / 3 * L - L / 2 for i in range(3)], fv=(0,), fh=(0,), ov=.14, **kw); hh = min(.62, n_ * U - .22)
        for i in range(n):
            z = (i + .5) / n * L - L / 2; w = L / n - .16
            with k.at((B / 2 + TI / 2 + .012, .07, z), PI / 2): qd(k, DU, (0, 0, 0), (w, hh)); bx(k, T, (0, 0, .02), (w, .26, .03), ohne=(0, 3)); fl(k, WS, [(-w * .3, .13, .037), (0, .05, .037), (w * .3, .13, .037), (0, .21, .037)]); [bx(k, BO2, (q * (w / 2 + .035), 0, .012), (.07, hh + .04, .05), ohne=(0, 3)) for q in (1, -1)]; bx(k, BO2, (0, hh, .012), (w + .14, .07, .06), ohne=(3,)); c = cs[i % len(cs)]; c and roskopf(k, (0, .3, -.02), c, .78)
def n62_stable_0(k):                                                    # Stall der Waldpferde mit Koppel aus Stangen
    bod(k, 4.45, 4.45, GND); stallh(k, (0, 0, -1.2), 3.1, 1.15, 6, .95, 5, (RO[0], None, RO[2], RO[3], RO[1]), -PI / 2, rauch=None); zaun(k, ((.35, .2), (2.0, .2), (2.0, 1.75), (.35, 1.75), (.35, .2)), .36); nag(k, (1.2, 0, 1.0), 1.9, RO[2], .78, False, 0x3a2a20, 'pony'); trough(k, (-.55, 0, .3), 0, .8); [hayb(k, (x, y, .4), a, 1.1) for x, y, a in ((-1.7, 0, .2), (-1.35, 0, -.1), (-1.52, .26, .3))]; lt(k, (-.6, 0, .85), PI, T, 'pelz', 1, HAUT2); fichte(k, (-1.85, 0, 1.25), .9); [fahne62(k, (q * 2.02, 0, 2.05), 1.55) for q in (1, -1)]; k.mark('spots', (-.2, 0, 1.85), PI)
def n62_stable_1(k):                                                    # Marstall des Fürsten: Halle mit Treppe, zwei Ställe, Reitplatz
    bod(k, 4.45, 4.45, GND); platz(k, (0, 0, .95), 1.7, 2.1); haus(k, (0, 0, -1.3), 1.35, 2.3, 8, 1.1, -PI / 2, .4, (1,), 5, fr=(-.8, .8), fl_=(-.8, 0, .8), fv=(-.25, .25), fh=(0,), tr=0., rauch=.6, tl=.6)
    for q in (1, -1): stallh(k, (q * 1.6, 0, .75), 1.75, .85, 5, .75, 3, ((RO[0], RO[2], None), (RO[3], None, RO[1]))[q > 0], 0 if q < 0 else PI, oz=.15)
    fichte(k, (-1.75, 0, -1.6), 1.15); fichte(k, (1.75, 0, -1.65), .95)
    [baerpf(k, (q * .72, 0, 2.05), 1.) for q in (1, -1)]; nag(k, (-.25, 0, 1.15), .5, RO[3], .8, True, 0x4a3a30, 'pony'); lt(k, (.35, 0, 1.2), -1.2, T, 'helm'); [fahne62(k, (q * 2.1, 0, 2.1), 1.65) for q in (1, -1)]; k.mark('spots', (0, 0, 1.8), PI)
def n62_market_0(k):                                                    # Flussmarkt: Speicherhaus, drei Stände, Schlitten, Bohlenweg
    bod(k, 4.45, 4.45, GND); weg(k, (0, 0, .85), 1.5, 2.3, 0, .24); haus(k, (0, 0, -1.3), 1.25, 2.6, 7, .95, -PI / 2, .3, (1,), 4, fr=(-.95, .95), fl_=(-.6, .6), fv=(0,), fh=(), tr=0., rauch=.8, tl=.5); stand62(k, (-1.6, 0, .25), PI / 2, 0); stand62(k, (1.6, 0, .3), -PI / 2, 1); stand62(k, (-1.6, 0, 1.4), PI / 2, 3); wagen(k, (1.55, 0, 1.45), .35, .85); lt(k, (-.85, 0, .75), -.9, T, 'frau', 1, HAUT3); lt(k, (.75, 0, .8), .9, RT, 'pelz', 1, HAUT2); lt(k, (-.25, 0, 1.55), -.9, T, 'bar', 1, HAUT4); bernst(k, (.95, 0, 1.75), 1.); [fahne62(k, (q * 2.05, 0, 2.05), 1.5) for q in (1, -1)]; k.mark('spots', (.1, 0, 1.95), PI)
def n62_market_1(k):                                                    # Handelshof am Warägerweg: offene Pfeilerhalle mit Obergeschoss und Teremturm, vier Stände, Waage
    bod(k, 4.45, 4.45, GND); weg(k, (0, 0, .75), 3.7, 2.6, 0, .26)
    with k.at((-.3, 0, -1.35)):
        W, D = 2.7, 1.2; [pfosten(k, x, e * (D / 2 - .06), .06, .84, .11) for x in (-1.28, -.43, .43, 1.28) for e in (1, -1)]; bx(k, BO2, (0, .82, 0), (W + .1, .09, D + .12), ohne=()); [bar(k, (x, .06, -.1), .95, BO) for x in (-1.0, -.72)]; [fellstapel(k, (x, .06, -.05), 1.) for x in (0, .75)]; [sck(k, (x, .06, .1), .9, WS) for x in (-.4,)]
        k.st.append(k.st[-1] @ Matrix.Translation((0, .88, 0)) @ Matrix.Rotation(-PI / 2, 4, 'Y')); haus(k, (0, 0, 0), D, W, 4, 1.0, 0, 0, (1,), 5, fr=(-1.0, -.35, .35, 1.0), fl_=(-.8, 0, .8), fv=(0,), fh=(0,), rauch=.4, sockel=False); k.st.pop(); rauten(k, (0, .865, D / 2 + .065), W, .075)
    terem(k, (1.55, 0, -1.35), .78, 11, 1.35, .48, .12, 0, 5, (1,), .15, True, fens=2)
    [stand62(k, p, a, i) for p, a, i in (((-1.62, 0, .3), PI / 2, 2), ((1.62, 0, .35), -PI / 2, 1), ((-1.62, 0, 1.42), PI / 2, 0), ((1.62, 0, 1.45), -PI / 2, 4))]
    k.rod(BO2, (0, .04, .75), (0, .82, .75), .04, 6); k.rod(BE, (-.32, .8, .75), (.32, .8, .75), .018, 5); [(k.rod(SEIL, (e * .3, .8, .75), (e * .3, .52, .75), .008, 3), lat(k, [(.02, .48), (.12, .53)], BE, 8, (e * .3, 0, .75))) for e in (1, -1)]; fellstapel(k, (.3, .53, .75), .5)
    lt(k, (-.75, 0, .85), -1.2, T, 'frau', 1, HAUT3); lt(k, (.75, 0, 1.25), .9, RT, 'bar', 1, HAUT2); lt(k, (.05, 0, 1.55), .3, T, 'pelz', 1, HAUT4); lt(k, (.0, 0, 1.1), PI, 0x8a6a48, 'pelz', 1, HAUT); [fahne62(k, (q * 2.08, 0, 2.05), 1.6) for q in (1, -1)]; k.mark('spots', (0, 0, 1.95), PI)
def n62_temple_0(k):                                                    # Heilerhof: Haus der Kräuterkundigen, Schwitzbad, Beete, Honig
    bod(k, 4.45, 4.45, GND); haus(k, (-.5, 0, -1.05), 1.25, 2.2, 7, .98, -PI / 2, .3, (1,), 4, fr=(-.7, .75), fl_=(-.7, 0, .7), fv=(0,), fh=(0,), tr=.05, rauch=.6, tl=.5); heil(k, (.05, .62, -.33), .13); garten(k, (-1.3, 0, 1.25), 1.2, .5, 0, (0x8e6bd8, MOO, BE2)); schuppen(k, (1.4, 0, .75), 1.1, .95, .8, 0, .55); kessel(k, (1.4, 0, .75), .8); haus(k, (1.35, 0, -1.2), .85, 1.0, 5, .68, 0, 0, (0,), 3, tv=0, fr=(0,), fl_=(0,), ov=.15, oz=.15, rauch=-.1); [beute(k, (-1.85, 0, z), 1., PI / 2) for z in (-.05, .35, .75)]; [k.cone(c, (1.0 + i * .2, .78, 1.18), .05, -.2, 5) for i, c in enumerate((MOO, 0x8e6bd8, MOO, 0x7a9a55, MOO))]; lt(k, (.75, 0, 1.15), 1., WS, 'frau', 1, HAUT3); lt(k, (.1, 0, 1.4), .2, T, 'frau', 1, HAUT4); [fahne62(k, (q * 2.0, 0, 2.0), 1.5) for q in (1, -1)]; k.mark('spots', (.1, 0, 1.8), PI)
def garten(k, p, w, d, ry=0, C=(0x7da648, 0xb8c85a, 0x5f8a42)): beet(k, p, w, d, max(3, round(w / .25)), ry, C, BO2)
def n62_temple_1(k):                                                    # Heilerhaus der Stadt: achteckiger Blockturm mit hohem Zeltdach, Flügelhaus, Heilquelle im Blockbecken
    bod(k, 4.45, 4.45, GND); weg(k, (-.6, 0, 1.25), 1.0, 1.7); okto(k, (-.85, 0, -.75), 1.6, 9, 2.0, .15); heil(k, (-.85, 1.0, .165), .15); haus(k, (1.0, 0, -1.05), 1.15, 1.75, 7, .95, -PI / 2, 0, (1,), 4, fr=(-.35, .35), fl_=(-.4, .4), fv=(0,), rauch=.45); haus(k, (1.5, 0, .7), .8, 1.25, 5, .68, 0, 0, (1,), 3, tv=0, fr=(-.3, .3), fl_=(-.3, .3), ov=.15, oz=.16)
    garten(k, (-1.6, 0, 1.25), .5, 1.1, 0, (0x8e6bd8, MOO, BE2)); block(k, .62, .62, 2, 0, .15, .12, .07) if False else None
    with k.at((.4, 0, 1.15)): block(k, .62, .62, 2, 0, .14, .12, .07); qz(k, 0x7fd0d4, (0, .24, 0), (.56, .56)); [k.ball(0xe8f4f2, (x, .3 + y, z), r, 0) for x, y, z, r in ((0, 0, 0, .06), (.1, .1, .04, .05))]
    lt(k, (.95, 0, 1.6), -.6, WS, 'frau', 1, HAUT3); lt(k, (-.35, 0, .95), .9, T, 'frau', 1, HAUT2); beute(k, (-2.0, 0, -.05), .95, PI / 2); [fahne62(k, (x, 0, 2.05), 1.6) for x in (.1, 2.05)]; k.mark('spots', (-.4, 0, 1.8), PI)
def okto(k, p, w=1.5, n=9, H=1.9, u=.15, tuer_=True, dn=6, band=(1,), fens=True, ry=0, y=0., spitze=True, kranz=True):
    """Achteckiger Blockturm mit hohem Zeltdach"""
    with k.at(p, ry):
        R = w / 2 / math.cos(PI / 8); s = w * math.tan(PI / 8) / 2; h = y + .07 + (n + .5) * u; lat(k, [(R * 1.05, y), (R * 1.05, y + .09)], STE2, 8, ph=PI / 8, cap=False)
        for i in range(n):
            for j in range(8):
                a = j / 8 * TAU; d = (math.sin(a), math.cos(a)); t = (math.cos(a), -math.sin(a)); yy = y + .07 + (i + .5 + .5 * (j % 2)) * u; g = s + .1; P = [(d[0] * w / 2 + e * t[0] * g, yy, d[1] * w / 2 + e * t[1] * g) for e in (-1, 1)]; stamm(k, *P, (ST, ST3, ST, ST2)[(i * 3 + j) % 4], u, TI)
        for j in range(8):
            with k.at((0, 0, 0), j * PI / 4): fens and not (tuer_ and j == 0) and fenst(k, (0, y + .07 + n * u * .52, w / 2), .16, .24, 0, j % 2 == 0)
        tuer_ and tuer(k, (0, y, w / 2), .32, .54, stufe=True)
        if kranz: lat(k, [(R * 1.02, h - .12), (R * 1.2, h + .02), (R * 1.2, h + .09)], [BO2, T], 8, ph=PI / 8, cap=BO2)
        zelt(k, (0, h + .14, 0), w, w, H, dn, band, 8, .2, spitze=spitze)
def n62_tower_0(k):                                                     # Wachturm auf Stelzen: hoher Bock mit Streben, Stube, Leiter, Signalfeuer
    bod(k, 2.85, 2.85, GND)
    with k.at((0, 0, -.2)):
        [k.beam(ST, (a * .62, 0, b * .62), (a * .4, 1.3, b * .4), .12, .12, 0) for a in (1, -1) for b in (1, -1)]
        for r in (0, PI / 2, PI, -PI / 2):
            with k.at((0, 0, 0), r): k.beam(ST2, (-.55, .3, .56), (.44, 1.15, .44), .07, .07, 0); k.beam(ST2, (.55, .3, .56), (-.44, 1.15, .44), .07, .07, 0); k.rod(ST3, (-.64, .3, .57), (.64, .3, .57), .05, 6)
        bx(k, BO, (0, 1.28, 0), (1.25, .08, 1.25), ohne=()); block(k, 1.05, 1.05, 2, 1.36, .14, .12, .08); [pfosten(k, a * .5, b * .5, 1.36, 2.14, .06) for a in (1, -1) for b in (1, -1)]; [bx(k, T, (0, 1.7, 0), (1.17, .06, 1.17), ohne=())] if False else [bx(k, T, (e * .53 if q else 0, 1.7, 0 if q else e * .53), (.1, .07, 1.16) if q else (1.16, .07, .1), ohne=()) for q in (0, 1) for e in (1, -1)]; bx(k, BO2, (0, 2.12, 0), (1.1, .07, 1.1), ohne=()); zelt(k, (0, 2.24, 0), 1.0, 1.0, 1.25, 5, (1,)); [rundschild(k, (x, 1.52, .605), .1, 0, T, WS, 8) for x in (-.3, .0, .3)]
        [k.beam(BO, (e * .13, 0, .95), (e * .13, 1.42, .66), .04, .04, 0) for e in (1, -1)]; [k.rod(HI2, (-.13, .12 + i * .16, .95 - (.12 + i * .16) * .205), (.13, .12 + i * .16, .95 - (.12 + i * .16) * .205), .017, 4) for i in range(8)]; lt(k, (.12, 1.38, .1), .3, T, 'helm', .9)
    palisade(k, (1.15, -1.2), (-1.15, -1.2), .55); palisade(k, (-1.2, -1.1), (-1.2, .6), .55, bund=T); feuerstelle(k, (.95, 0, .85), .8); axtst(k, (-.85, 0, .95), .3, 3); fahne62(k, (1.2, 0, .35), 1.4, .5, .34); k.mark('spots', (0, 0, 1.2), PI)
def n62_tower_1(k):                                                     # Turm der Stadt: hoher Terem auf Erdkasten mit Wehrstube und Freitreppe
    bod(k, 2.85, 2.85, GND); terem(k, (0, 0, -.35), 1.15, 13, 1.6, .62, .19, 0, 6, (1,), .15, False); treppe(k, (0, 0, .28), .5, .5, 0, .46, .36, True, .62); speerst(k, (.95, 0, .75), -.4); lt(k, (.55, 0, 1.0), .2, T, 'helm'); lt(k, (-.55, 0, .95), -.2, T, 'helm', 1, HAUT4); fahne62(k, (-1.2, 0, .85), 1.5, .5, .34); k.mark('spots', (0, 0, 1.3), PI)
# ====================================================================== Schmiede, Wissen, Belagerung, Burg, Lager
def n62_arms_0(k):                                                      # Klingenschmiede: Haus, offene Esse, Amboss, Kettenhemd am Ständer
    bod(k, 2.85, 2.85, GND); haus(k, (-.65, 0, -.45), 1.0, 1.5, 6, .85, 0, 0, (1,), 4, tv=0, fl_=(-.3, .35), rauch=None, ov=.17); schuppen(k, (.7, 0, -.4), 1.0, 1.2, .82, 0, .58); lat(k, [(.27, 0), (.25, .42), (.13, .6), (.11, 1.7)], [STE2, STE, STE2], 7, (.95, 0, -1.15), cap=DU); bx(k, EMBER, (.95, .16, -.91), (.2, .15, .05), m='g'); k.mark('smoke', (.95, 1.78, -1.15)); k.mark('fire', (.95, .3, -.8)); k.cyl(ST2, (.62, 0, -.1), .12, .22, 7); bx(k, EIS, (.62, .22, -.1), (.13, .1, .26)); k.cone(EIS, (.62, .27, .02), .045, .12, 5, (PI / 2, 0, 0)); axtst(k, (-.6, 0, 1.0), .05, 3)
    k.rod(BO2, (.35, 0, .75), (.35, .5, .75), .03, 5); k.rod(BO2, (.17, .46, .75), (.53, .46, .75), .025, 4); lat(k, [(.13, .14), (.11, .36), (.07, .49)], [EIS, 0x7d868e], 7, (.35, 0, .75)); lat(k, [(.06, .52), (.045, .6), (0, .7)], [EIS, STA], 7, (.35, 0, .75)); lt(k, (.35, 0, .15), 1.9, 0x8a6a48, 'bar', 1, HAUT2); fahne62(k, (1.22, 0, 1.12), 1.4, .5, .34); k.mark('spots', (.1, 0, 1.25), PI)
def n62_know_0(k):                                                      # Haus der Lotsen: Birkenrindenbriefe, Flusskarte auf der Tafel, Terem mit Ausguck
    bod(k, 2.85, 2.85, GND); haus(k, (.4, 0, -.6), 1.05, 1.5, 6, .85, -PI / 2, 0, (1,), 4, fr=(.4,), fl_=(-.35, .35), rauch=None); tuer(k, (.6, 0, -.075), .28, .5, stufe=True); terem(k, (-.72, 0, -.6), .85, 9, 1.2, .5, .13, 0, 5, (1,), .15, True, fens=2)
    [k.rod(BO2, (x, 0, .75), (x, .75, .7), .03, 5) for x in (.35, 1.15)]; bx(k, BO2, (.75, .28, .72), (.86, .46, .03), ohne=()); qd(k, HI, (.75, .31, .738), (.78, .4)); [fl(k, 0x4f88a8, [(.42 + a, .36 + b, .744), (.42 + a + .1, .36 + b + d, .744), (.42 + a + .1, .4 + b + d, .744), (.42 + a, .4 + b, .744)]) for a, b, d in ((0, 0, .06), (.1, .06, -.03), (.2, .03, .08), (.3, .11, .04), (.4, .15, -.05), (.5, .1, .09))]; [k.ball(RT, (x, y, .75), .022, 0) for x, y in ((.5, .48), (.82, .42), (1.0, .56))]
    bank(k, (-.45, 0, .95), .1, .7); [two_(k, HI, [(-.62 + i * .16, .3, 1.02), (-.5 + i * .16, .3, 1.02), (-.5 + i * .16, .302, .92), (-.62 + i * .16, .302, .92)]) for i in range(2)]; lt(k, (-.45, 0, .55), .1, T, 'pelz', 1, HAUT3); lt(k, (.35, 0, 1.05), PI - .5, RT, 'bar', 1, HAUT4); fahne62(k, (-1.25, 0, 1.1), 1.4, .5, .34); k.mark('spots', (.1, 0, 1.28), PI)
def rammbock(k, p, ry=0, s=1.):
    """Widder unter Schindeldach auf Rollen"""
    with k.at(p, ry, s): [stamm(k, (-.42, .09, z), (.42, .09, z), ST2, .17, .17) for z in (-.5, 0, .5)]; [bx(k, BO2, (e * .3, .17, 0), (.1, .1, 1.35), ohne=()) for e in (1, -1)]; [k.beam(BO, (e * .32, .25, z), (e * .1, .98, z), .06, .06, 0) for e in (1, -1) for z in (-.52, .52)]; k.rod(ST3, (0, .5, -.7), (0, .5, .85), .095, 7); k.cone(EIS, (0, .5, .84), .11, .2, 7, (PI / 2, 0, 0)); [k.rod(SEIL, (0, .92, z), (0, .58, z), .014, 3) for z in (-.4, .4)]; [bahn(k, (e * .5, .5, e * .68), (e * .5, .5, -e * .68), (0, 1.08, -e * .68), (0, 1.08, e * .68), F, 5, .03, .05, True) for e, F in ((1, (T,)), (-1, (T,)))]; [bahn(k, (e * .25, .8, e * .68), (e * .25, .8, -e * .68), (0, 1.1, -e * .68), (0, 1.1, e * .68), SF, 5, .045, .05) for e in (1, -1)]
def n62_siege_0(k):                                                     # Zimmerhof: Rammbock auf Baumrollen, Zugblide, Balkenstapel, Halle
    bod(k, 4.45, 4.45, GND); platz(k, (.3, 0, .7), 3.2, 2.4); haus(k, (-.8, 0, -1.3), 1.25, 2.3, 7, .98, -PI / 2, 0, (1,), 4, fr=(-.75, .75), fl_=(-.7, 0, .7), fv=(0,), fh=(0,), rauch=.7); tuer(k, (-.8, 0, -.675), .34, .56, stufe=True); schuppen(k, (1.35, 0, -1.25), 1.2, 1.4, 1.0, 0, .65); rammbock(k, (.95, 0, .85), .25, 1.05); stp(k, (1.35, 0, -1.3), 3, 4, 1.1, .09, PI / 2, 0x7a5a42, ST)
    with k.at((-1.0, 0, .75), .3): [bx(k, ST2, (q * .3, 0, 0), (.1, .1, 1.1)) for q in (1, -1)]; [k.beam(BO, (q * .3, .08, e * .42), (q * .26, .95, 0), .07, .07, 0) for q in (1, -1) for e in (1, -1)]; k.rod(ST2, (-.36, .95, 0), (.36, .95, 0), .045, 6); k.beam(HI2, (0, 1.2, .42), (0, .25, -.9), .07, .08, 0); bx(k, T, (0, 1.1, .3), (.11, .13, .13), (.4, 0, 0)); [k.rod(SEIL, (x * .4, 1.18, .4), (x, .5, .52), .011, 3) for x in (-.16, -.05, .05, .16)]; k.rock(STE2, (0, .06, -.6), .09, 9)
    [k.rock(STE, (x, y, z), .11, 9) for x, y, z in ((-1.75, .06, .35), (-1.7, .06, .6), (-1.72, .22, .47))]; lt(k, (.15, 0, 1.45), .9, T, 'bar', 1, HAUT2); lt(k, (-.35, 0, .35), -.9, 0x8a6a48, 'pelz', 1, HAUT); lt(k, (1.75, 0, .95), -1.2, T, 'kapuze', 1, HAUT4); [fahne62(k, (q * 2.05, 0, 2.02), 1.55) for q in (1, -1)]; k.mark('spots', (-.1, 0, 1.9), PI)
def n62_castle_0(k):                                                    # Detinez: Mauern aus erdgefüllten Holzkästen mit überdachtem Wehrgang, vier Zeltdachtürme, Torturm, Terem des Fürsten
    bod(k, 6.0, 6.0, GND); A = 2.35; weg(k, (0, 0, 1.55), 1.1, 2.7, 0, .26); weg(k, (0, .014, .1), 3.2, .6, 0, .3)
    for a, b in (((-A + .4, A), (-.72, A)), ((.72, A), (A - .4, A)), ((A, A - .4), (A, -A + .4)), ((A - .4, -A), (-A + .4, -A)), ((-A, -A + .4), (-A, A - .4))): gorod(k, a, b, 4, .42, .21, True, .26, True, 1.0)
    for q in (1, -1): okto(k, (q * A, 0, A), .92, 5, 1.25, .25, False, 5, (1,), False); okto(k, (q * A, 0, -A), .92, 6, 1.35, .25, False, 5, (1,), False)
    with k.at((0, 0, A)):                                                # Torturm
        [block(k, .001, .8, 7, 0, .16, .17, .1, seiten=(0, 0, 1, 0)) if False else [stamm(k, (q * x, (i + .5) * .24, -.48), (q * x, (i + .5) * .24, .48), (ST, ST3, ST2)[i % 3], .24, .17, enden=(1, 1)) for i in range(4) for x in (.52, .68)] for q in (1, -1)]; bx(k, BO2, (0, .95, 0), (1.72, .1, 1.1), ohne=()); block(k, 1.36, .8, 3, 1.05, .2, .15, .1); [fenst(k, (x, 1.24, e * .4), .15, .24, 0 if e > 0 else PI, False) for x in (-.4, 0, .4) for e in (1, -1)]; rauten(k, (0, 1.0, .556), 1.68, .085); [k.rod(EIS, (-.3 + i * .15, .42, .2), (-.3 + i * .15, .95, .2), .018, 4) for i in range(5)]; bx(k, EIS, (0, .6, .2), (.8, .03, .03), ohne=()); zelt(k, (0, 1.76, 0), 1.4, .9, 1.25, 5, (1,), 4, .17)
    haus(k, (.45, 0, -.95), 1.4, 2.3, 7, 1.1, -PI / 2, .55, (1,), 5, fr=(-.8, .8), fl_=(-.7, 0, .7), fv=(-.25, .25), fh=(), tr=0., rauch=.6, u=.2, st=.3, tl=.8); terem(k, (-1.3, 0, -1.05), 1.15, 11, 1.8, .62, .18, 0, 6, (1,), .21, True)
    brunnen62(k, (-1.25, 0, .9), .85, .3); schildw(k, (1.55, 0, .35), 2, -.2)
    lt(k, (-.15, 0, 1.5), .1, T, 'helm'); lt(k, (-.6, 0, 1.2), 1., T, 'helm', 1, HAUT4); lt(k, (.35, 0, 1.3), -.6, RT, 'frau', 1, HAUT3); [hang(k, (q * 1.45, .8, A + .36), .34, .6, rod=BO2) for q in (1, -1)]; k.mark('spots', (0, 0, 2.85), PI)
def speicher(k, p, B=.9, L=1.1, ry=0):
    """Vorratshaus auf hohen Stümpfen gegen Mäuse und Hochwasser"""
    with k.at(p, ry): [(k.rod(ST2, (a * (B / 2 - .05), 0, b * (L / 2 - .08)), (a * (B / 2 - .05), .42, b * (L / 2 - .08)), .07, 6, .8), lat(k, [(.13, .4), (.12, .46)], HI2, 7, (a * (B / 2 - .05), 0, b * (L / 2 - .08)))) for a in (1, -1) for b in (1, -1)]; haus(k, (0, .46, 0), B, L, 4, .75, 0, 0, (1,), 4, tv=0, fr=(0,), fl_=(0,), sockel=False, ov=.16, oz=.17); [k.beam(BO, (e * .12, 0, L / 2 + .42), (e * .12, .5, L / 2 + .12), .035, .035, 0) for e in (1, -1)]; [k.rod(HI2, (-.12, .1 + i * .12, L / 2 + .37 - i * .07), (.12, .1 + i * .12, L / 2 + .37 - i * .07), .016, 4) for i in range(4)]
def n62_store_0(k):                                                     # Speicherhof: zwei Vorratshäuser auf Stümpfen, Schuppen mit Fässern, Schlitten
    bod(k, 4.4, 2.9, GND); speicher(k, (-1.45, 0, -.5)); speicher(k, (-.2, 0, -.55), .85, 1.0); schuppen(k, (1.2, 0, -.5), 1.4, 1.2, .85, 0, .7); [bar(k, (x, 0, z), 1., BO) for x, z in ((.8, -.7), (1.1, -.75), (.95, -.42))]; fellstapel(k, (1.55, 0, -.6)); fellstapel(k, (1.55, 0, -.2)); wagen(k, (.95, 0, .85), PI / 2 + .15, .9, 'faesser'); [honig(k, (x, 0, z), 1.) for x, z in ((-.75, .8), (-.95, .92))]; bernst(k, (-.5, 0, .95), 1.); lt(k, (.2, 0, .85), .8, T, 'pelz', 1, HAUT2); lt(k, (-1.75, 0, .85), .3, WS, 'frau', 1, HAUT3); fahne62(k, (2.0, 0, 1.15), 1.35, .5, .34); k.mark('spots', (0, 0, 1.25), PI)
def n62_wood_0(k):                                                      # Holzplatz: Stammstapel, Einbaum in Arbeit, Fichten, Schuppen
    bod(k, 4.4, 2.9, GND); schuppen(k, (-1.3, 0, -.55), 1.3, 1.3, .9, 0, .7); brt(k, (-1.3, 0, -.55), 5, .7, 1.0, 0, BO, HI2); stp(k, (.35, 0, -.8), 4, 5, 1.3, .1, 0, 0x7a5a42, ST); [bx(k, ST2, (x, 0, .5), (.12, .14, .4)) for x in (-.35, .55)]; rumpfb(k, (.1, .1, .5), PI / 2, .72, False, False, HI2); lt(k, (.2, 0, 1.0), PI, T, 'bar', 1, HAUT2); lt(k, (-.6, 0, .75), 1.2, T, 'pelz', 1, HAUT3); axe(k, (1.45, 0, .72), .4, .3); k.cyl(ST2, (1.45, 0, .7), .16, .25, 8); fichte(k, (1.85, 0, -.95), 1.25); fichte(k, (1.4, 0, -.65), .95); [k.cyl(ST2, (x, 0, z), .1, .12, 7) for x, z in ((1.85, -.2), (-1.85, .85))]; lt(k, (1.2, 0, .3), .7, 0x8a6a48, 'kapuze', 1, HAUT4); fahne62(k, (2.0, 0, 1.15), 1.35, .5, .34); k.mark('spots', (0, 0, 1.25), PI)
def n62_stone_0(k):                                                     # Steinbruch: Granitfindlinge, Hebebaum, Schlitten mit Steinen, Raseneisenerz
    bod(k, 4.4, 2.9, GND); [k.rock(c, p, d, 13) for c, p, d in ((STE2, (-1.2, .32, -.75), (.95, .85, .55)), (STE, (-.15, .24, -.95), (.75, .62, .4)), (tint(STE2, .9), (-1.85, .18, -.15), (.4, .5, .4)))]; fichte(k, (-.68, 0, -1.2), .8)
    with k.at((.95, 0, -.4)): [k.beam(ST2, (math.sin(a) * .5, 0, math.cos(a) * .5), (0, 1.5, 0), .08, .08, 0) for a in (.5, 2.6, 4.7)]; bx(k, T, (0, 1.4, 0), (.19, .17, .19), ohne=()); k.rod(SEIL, (0, 1.4, 0), (0, .72, 0), .014, 3); k.rock(STE, (0, .52, 0), .2, 10); [k.rod(SEIL, (0, .74, 0), (math.sin(a) * .17, .5, math.cos(a) * .17), .01, 3) for a in (0, 2.1, 4.2)]
    rollbahn(k, (1.75, 0, -.2), 1.6, .55, 0, 0, 0, .3); k.rock(STE, (1.75, .34, -.45), .24, 11); wagen(k, (-.45, 0, .75), PI / 2, .95, 'stein'); lt(k, (.25, 0, .85), -PI / 2, T, 'bar', 1, HAUT2); lt(k, (1.2, 0, .55), 1.2, 0x8a6a48, 'pelz', 1, HAUT4); lt(k, (-.55, 0, .1), PI, T, 'kapuze', 1, HAUT3); [k.rock(0xb0602c, p, .1, 9) for p in ((-1.35, .06, .65), (-1.5, .06, .85), (-1.2, .06, .85))]; fahne62(k, (2.05, 0, 1.15), 1.35, .5, .34); k.mark('spots', (.2, 0, 1.25), PI)
def n62_harbor_0(k):                                                    # Flusshafen: Bootsschuppen über dem Wasser, Speicherhaus, Bohlenkai, Winde, Drachenboot und Einbäume
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, GND)
    see(k); [stamm(k, (-2.17, -.5 + i * .16, .24), (2.17, -.5 + i * .16, .24), (ST2, ST, ST3, ST)[i % 4], .16, .16) for i in range(4)]; bx(k, ST2, (0, -.45, -.25), (4.3, .62, .95)); [bx(k, (BO, HI2, BO2, BO)[(i * 3) % 4], (-2.03 + i * .29, .17, -.25), (.275, .035, 1.05), ohne=(0,)) for i in range(15)]; [stange(k, ST2, (-2.05 + i * .58, -1.4, .36), (-2.05 + i * .58, .36, .36), .06, 6, ende=True) for i in range(8) if abs(abs(-2.05 + i * .58) - 1.35) > .36]
    haus(k, (-1.0, 0, -1.7), 1.2, 1.95, 7, .98, -PI / 2, 0, (1,), 4, fr=(-.65, .65), fl_=(-.6, 0, .6), fv=(0,), fh=(0,), rauch=.5); tuer(k, (-1.0, 0, -1.1), .34, .56, stufe=True); schuppen(k, (.95, 0, -1.65), 1.3, 1.7, 1.05, 0, .85, (1,), 4); rumpfb(k, (.95, .08, -1.6), 0, .75, True, False); rollbahn(k, (.95, 0, -1.6), 1.6, .8, 0, -.08, -.08, .3, False)
    [steg(k, x, .62, .25, 2.1, (BO, BO2), ST2) for x in (-1.35, 1.35)]; rumpfb(k, (.0, -.14, 1.2), .06, 1.0, True, True, BO, True); rumpfb(k, (-2.0, -.1, 1.25), -.03, .55, False, False, ST3); winde(k, (.3, .2, -.4), 0, .62)
    net(k, (-.6, .205, -.55), .6, .5, .1); [bar(k, p, .9, BO) for p in ((-2.0, .205, -.5), (-1.78, .205, -.35))]; fellstapel(k, (1.75, .205, -.4)); fellstapel(k, (1.3, .205, -.55), .9); bernst(k, (-.15, .205, -.2), .9); lt(k, (-1.35, .22, .9), 0, T, 'pelz', 1, HAUT2); lt(k, (1.35, .22, 1.2), .2, RT, 'bar', 1, HAUT4); lt(k, (.85, .205, -.35), .6, WS, 'frau', 1, HAUT3)
    for x, z in ((2.05, .75), (-.75, 2.0), (.85, 1.95)): [k.rod((0x7a9a45, 0x93ac54)[i % 2], (x + math.sin(i * 2.4) * .1, -.4, z + math.cos(i * 2.4) * .1), (x + math.sin(i * 2.4) * .17, .4 + .1 * (i % 3), z + math.cos(i * 2.4) * .17), .014, 3) for i in range(8)]; k.rod(0x7a5230, (x, .5, z), (x, .64, z), .026, 5)
    fahne62(k, (2.02, .19, .1), 1.5, .55, .38); fahne62(k, (-2.02, .19, .1), 1.5, .55, .38); k.mark('spots', (.1, .2, .1), 0)
# ====================================================================== Mauern: erdgefüllte Holzkästen
def n62_walls_c(k):                                                     # Ecke: kurzer achteckiger Blockturm mit Zeltdach
    k.ao = .6; k.aos = .45; n, u, w = 5, .19, .74; R = w / 2 / math.cos(PI / 8)
    for i in range(n): lat(k, [(R * .97, i * u), (R * 1.06, (i + .5) * u), (R * .97, (i + 1) * u)], (ST, ST3, ST2)[i % 3], 8, ph=PI / 8, cap=False)
    lat(k, [(R * 1.0, .93), (R * 1.18, 1.0), (R * 1.18, 1.24)], [BO2, T], 8, ph=PI / 8, cap=WEG); [qd_(k, math.sin(a) * w * .598, 1.05, math.cos(a) * w * .598, a) for a in [i * PI / 4 for i in range(8)]]
    [k.rod(BO2, (a * .24, 1.2, b * .24), (a * .24, 1.56, b * .24), .035, 4) for a in (1, -1) for b in (1, -1)]; zelt(k, (0, 1.6, 0), .74, .74, .78, 3, (1,), 8, .1, .4, False)
def qd_(k, x, y, z, a):
    with k.at((x, y, z), a): qd(k, DU, (0, 0, 0), (.05, .13))
def n62_walls_a(k):                                                     # Mauerstück: Holzkasten mit überdachtem Wehrgang
    k.ao = .6; k.aos = .3; t, u, n = .4, .19, 4
    for e in (1, -1):
        for i in range(n): y = i * u; c = (ST, ST3, ST2, ST)[(i * 2 + (e > 0)) % 4]; [fl(k, tint(c, f), [(0, y0, z0 * e), (.75, y0, z0 * e), (.75, y1, z1 * e), (0, y1, z1 * e)][::e]) for y0, z0, y1, z1, f in ((y, t / 2 - .03, y + u / 2, t / 2 + .035, .86), (y + u / 2, t / 2 + .035, y + u, t / 2 - .03, 1.06))]
        for i in (0, 1, 2, 3): r = .078; yy = (i + .5) * u; O = [(.375 + math.cos(q / 6 * TAU) * r, yy + math.sin(q / 6 * TAU) * r) for q in range(6)]; za, zb = t / 2 - .02, t / 2 + .1; k.add([(x, y, za * e) for x, y in O] + [(x, y, zb * e) for x, y in O], [(q, (q + 1) % 6, 6 + (q + 1) % 6, 6 + q)[::e] for q in range(6)], ST2, jit=.06); fl(k, HI, [(x, y, zb * e) for x, y in O][::e])
    h = n * u; qz(k, WEG, (.375, h - .005, 0), (.75, t)); [fl(k, c, P) for c, P in ((ST3, [(0, h - .02, t / 2 + .06), (.75, h - .02, t / 2 + .06), (.75, h + .27, t / 2 + .06), (0, h + .27, t / 2 + .06)]), (BO2, [(.75, h, t / 2 - .02), (0, h, t / 2 - .02), (0, h + .27, t / 2 - .02), (.75, h + .27, t / 2 - .02)]), (HI2, [(0, h + .27, t / 2 + .06), (.75, h + .27, t / 2 + .06), (.75, h + .27, t / 2 - .02), (0, h + .27, t / 2 - .02)]))]; qd(k, DU, (.375, h + .08, t / 2 + .066), (.055, .14))
    [k.rod(BO2, (.375, h, e * (t / 2 - .04)), (.375, h + .62, e * (t / 2 - .04)), .035, 4) for e in (1, -1)]; H = h + .58
    for e in (1, -1): A = [(0, H, .32), (.75, H, .32), (.75, H + .3, 0), (0, H + .3, 0)] if e > 0 else [(.75, H, -.32), (0, H, -.32), (0, H + .3, 0), (.75, H + .3, 0)]; k.add(A, [(3, 2, 1, 0)], SCD, jit=.03); M = [V3(A[1]).lerp(V3(A[2]), .5), V3(A[0]).lerp(V3(A[3]), .5)]; bahn(k, A[0], A[1], M[0], M[1], SF, 3, .025, .045); bahn(k, M[1], M[0], A[2], A[3], SF, 3, .025, .045)
def n62_gates(k):                                                       # Tor: zwei Blocktürme mit Zeltdach, dazwischen überdachter Wehrgang
    bod(k, 4.4, 1.5, GND, 18); k.ao = .9; k.aos = .5
    for q in (1, -1):
        with k.at((q * 1.93 - .27, 0, 0)): [stamm(k, (0, (i + .5) * .19, e * .2), (.54, (i + .5) * .19, e * .2), (ST, ST3, ST2, ST)[i], .19, .15) for i in range(4) for e in (1, -1)]; qz(k, WEG, (.27, .75, 0), (.54, .4)); bx(k, ST3, (.27, .74, .22), (.54, .27, .08))
        with k.at((q * 1.15, 0, 0)):
            block(k, .8, .95, 8, 0, .155, .15, .08); h = 1.24; bx(k, BO2, (0, h - .02, 0), (1.06, .08, 1.22), ohne=()); bx(k, T, (0, h + .06, 0), (1.0, .4, 1.14), ohne=(0, 1)); bx(k, BO2, (0, h + .46, 0), (1.06, .06, 1.2), ohne=())
            for e in (1, -1):
                with k.at((0, h + .06, 0), 0 if e > 0 else PI): [(qd(k, WS, (x, .09, .576), (.2, .24)), qd(k, DU, (x, .12, .582), (.12, .18))) for x in (-.27, .27)]; fenst(k, (0, -.68, .475), .15, .24, 0, False); rundschild(k, (0, .2, .575), .1, 0, WS, RT, 8)
            [fl(k, WS, [(e * .506, h + .15, .3), (e * .506, h + .15, -.3), (e * .506, h + .37, -.3), (e * .506, h + .37, .3)][::e]) for e in (q,)]; [fl(k, DU, [(e * .511, h + .19, .22), (e * .511, h + .19, -.22), (e * .511, h + .33, -.22), (e * .511, h + .33, .22)][::e]) for e in (q,)]; zelt(k, (0, h + .6, 0), 1.0, 1.14, 1.2, 4, (1,), 4, .12)
    bx(k, BO2, (0, 1.2, 0), (1.5, .1, .7), ohne=()); [rauten(k, (0, 1.25, e * .352), 1.4, .08, 0 if e > 0 else PI) for e in (1, -1)]
    with k.at((0, 1.3, 0)): [bx(k, ST3, (0, 0, e * .3), (1.3, .26, .08)) for e in (1, -1)]; [baer(k, (0, .14, e * .345), .12, T, 0 if e > 0 else PI, 1) for e in (1, -1)]
    [bahn(k, (-e * .66, 1.86, e * .5), (e * .66, 1.86, e * .5), (e * .66, 2.02, e * .22), (-e * .66, 2.02, e * .22), SF, 5, .03, .05, True) for e in (1, -1)]; [bahn(k, (-e * .66, 2.0, e * .25), (e * .66, 2.0, e * .25), (e * .66, 2.16, 0), (-e * .66, 2.16, 0), (T,), 5, .03, .05) for e in (1, -1)]; k.add([(-.66, 1.84, .5), (.66, 1.84, .5), (.66, 2.14, 0), (-.66, 2.14, 0), (.66, 1.84, -.5), (-.66, 1.84, -.5)], [(3, 2, 1, 0), (2, 3, 5, 4)], SCD, jit=.03); k.rod(ST2, (-.68, 2.18, 0), (.68, 2.18, 0), .04, 5); [k.rod(BO2, (0, 1.5, e * .28), (0, 1.98, e * .28), .035, 4) for e in (1, -1)]
    with k.part('door', (0, 0, 0)):
        for i in range(6): x = -.55 + i * .22; bx(k, (BO, HI2, BO2)[i % 3], (x, .03, 0), (.212, 1.1, .07), ohne=())
        for e in (1, -1): [bx(k, T, (0, y, e * .045), (1.3, .1, .02), ohne=()) for y in (.25, .82)]; [k.ball(BE, (x, y, e * .06), .024, 0) for x in (-.5, -.17, .17, .5) for y in (.3, .87)]
_G = dict(globals()); ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_62|fhome_62_\d(_[bc])?|uniq_62|n62_\w+)$', n)}
