# Volk 40 Venezianer (Republik Venedig, 13.–16. Jahrhundert), frei nach der Geschichte: rosenroter Backstein mit weißem Istrienstein, Kielbogenfenster in Reihen mit Vierpassfries, Loggien und Altane, rosa-weißes Rautenmauerwerk,
# weiße Blattzinnen, flache Walmdächer mit weißer Steinrinne, trichterförmige Kamine, Dachterrassen aus Holz, bleigedeckte Kuppeln, schlanke Glockentürme mit grünem Pyramidenhelm, Wendeltreppenturm, Brunnenköpfe,
# geringelte Pfähle, Gondeln in kleinen Becken (stimmen auch mitten im Land). Frühe Zeit: Fischerhäuser der Lagune (Casoni) mit steilem Schilfdach, Pfahlbauten, Netze, Salzgärten. Zeichen: der goldene geflügelte Löwe mit dem Buch.
# Spielerfarbe in Traufreihen, Balkontüchern, Markisen, Ringelpfählen, Fensterläden, Kaminhüten, Kuppelbändern und Fahnen.
# Haupthallen, Wohnhäuser (je Stufe drei Fassungen), Volksbau Arsenal, alle Bauten, Mauern, Tor.
from imm import *
from schlank import kiste, schlauch
from araber import bild, bogenwand
from mathutils import Matrix
def bx(k, c, p, d, r=(0, 0, 0), m=None, ohne=(0,)): kiste(k, c, p, d, r, m or mt(c), None, ohne if not (r[0] or r[2]) else ())
ZB, ZB2, ZB3 = 0xb85f4c, 0x984839, 0xcf7f68                             # Backstein, dunkle Lage, helle Lage
IS, IS2, IS3 = 0xf4f0e6, 0xdcd6c8, 0xb8b1a3                             # Istrienstein, Schatten, Sockel
RP, RP2 = 0xf0c0aa, 0xd9937c                                            # rosa Rautenwand
PU, PU2 = 0xe58f76, 0xc4694f                                            # Putz altrosa
BL, BL2, KUP, KUP2 = 0x93a3b1, 0x748492, 0x69ab93, 0x4f8c78             # Blei, Grünspan
DZ = (0x9a4a3c, 0xb2614c, 0x7a382c)                                     # Dachziegel: Nonne, Mönch, First
HO, HO2, HOD = 0x82593a, 0x5b3a26, 0x33221a                             # Holz (Lärche, geteert)
RE, RE2 = 0xc4a765, 0x9f8548                                            # Schilfdach
KA, KA2 = 0xf6efe0, 0xe2d6bf                                            # Kalkputz der Fischerhäuser
PF, PF2, GND, WA, WA2 = 0xb3aea8, 0x99948f, 0xc6b28d, 0x2f8f8a, 0x7fd2c2     # Trachytpflaster, Sand, Lagune
DUNK, SW, HAUT, SALZ = 0x2a1d1a, 0x26222a, 0xe0b08c, 0xfbfaf5
KAR, BLAU, SAF, GLA = 0xa8283a, 0x2c4f94, 0xeaa83a, 0x4fb8c4            # Karmesin, Ultramarin, Safran, Muranoglas
# ====================================================================== Grundformen
def two_(k, V, c, m=None): n = tuple(range(len(V))); k.add(V, [n, n[::-1]], c, m or mt(c), jit=.02)
def vi(k, c, P, z=0., m=None): k.add([(x, y, z) for x, y in P], [tuple(range(len(P)))], c, m or mt(c), jit=.01)      # Umriss gegen den Uhrzeigersinn, Blick +z
def kielP(w, h, H=None):
    """Venezianischer Kielbogen, schlicht: von links unten nach rechts unten"""
    r = w / 2; H = H or min(w * .85, h * .7); y = h - H; L = [(-r, 0), (-r, y), (-r * .8, y + H * .42), (-r * .3, y + H * .7)]; return L + [(0, h)] + [(-a, b) for a, b in reversed(L)]
def passP(w, h, H=None):
    """Kielbogen mit Dreipass-Nasen"""
    r = w / 2; H = H or min(w * .95, h * .75); y = h - H; L = [(-r, 0), (-r, y), (-r * .96, y + H * .2), (-r * .78, y + H * .38), (-r * .56, y + H * .42), (-r * .58, y + H * .54), (-r * .42, y + H * .7), (-r * .14, y + H * .83)]; return L + [(0, h)] + [(-a, b) for a, b in reversed(L)]
def rundP(w, h, n=6): r = w / 2; return [(-r, 0)] + [(-math.cos(i / n * PI) * r, h - r + math.sin(i / n * PI) * r) for i in range(n + 1)] + [(r, 0)]
def vierpass(k, c, x, y, z, r, m=None): vi(k, c, [(x + math.cos(i / 8 * TAU) * r * (1 if i % 2 == 0 else .56), y + math.sin(i / 8 * TAU) * r * (1 if i % 2 == 0 else .56)) for i in range(8)], z, m)
def venez(k, p, ry=0, c=T, hut=KAR, s=1., art='kappe'):
    """Zierfigur: Bürger mit flacher Kappe, Schiffer mit Strohhut, Dame mit Schleier"""
    leute(k, p, ry, c, HAUT, s)
    with k.at(p, ry, s):
        if art == 'kappe': lat(k, [(.05, .425), (.075, .445), (.07, .475)], hut, 7, m=mt(hut))
        elif art == 'schiffer': lat(k, [(.1, .43), (.055, .44), (.05, .475)], [RE, T], 8, cap=RE)
        else: lat(k, [(.08, .3), (.064, .43), (.03, .468)], hut, 7, (0, 0, -.014), m=mt(hut))
def loewe(k, p, ry=0, s=1., c=GOLD, fluegel=True):
    """Geflügelter Löwe von San Marco, schreitet nach +z, die Pranke auf dem Buch"""
    c2 = tint(c, 1.22); c3 = tint(c, .72)
    with k.at(p, ry, s):
        k.blob(c, (0, .25, -.02), (.09, .1, .23), 1, .02); k.blob(c3, (0, .35, .2), (.12, .13, .11), 1, .05); k.blob(c, (0, .36, .27), (.075, .08, .08), 0, 0); k.box(c2, (0, .31, .33), (.07, .055, .06), b=0); [k.rod(c, (x, .24, z), (x * 1.1, .0, z + dz), .035, 5) for x, z, dz in ((.06, .12, .03), (.055, -.17, -.02), (-.055, -.15, .03))]; k.rod(c, (-.06, .24, .14), (-.07, .13, .28), .034, 5)
        k.box(IS, (-.06, .0, .28), (.17, .14, .07), (-.2, 0, 0), b=0); k.tube(c, [(0, .28, -.22), (0, .24, -.36), (0, .44, -.42)], [.02, .017, .015], 4); k.ball(c3, (0, .47, -.42), .035, 0)
        if fluegel:
            for e in (1, -1): two_(k, [(e * .07, .3, .1), (e * .12, .52, .06), (e * .2, .74, -.1), (e * .24, .8, -.34), (e * .18, .6, -.3), (e * .19, .58, -.42), (e * .13, .42, -.3), (e * .08, .3, -.14)], c2)
LEIB = [(-.45, 0), (-.33, 0), (-.29, .16), (-.2, .21), (.07, .21), (.12, 0), (.24, 0), (.22, .22), (.36, .17), (.48, .17), (.46, .28), (.34, .36), (.46, .42), (.48, .52), (.36, .66), (.21, .63), (.11, .5), (-.2, .44), (-.38, .42), (-.46, .3)]
FLUEG = [(.13, .44), (.1, .64), (-.03, .84), (-.32, 1.0), (-.25, .82), (-.4, .78), (-.27, .67), (-.36, .6), (-.13, .42)]
def loewenbild(k, p, w=.5, ry=0, c=GOLD, z=0., buch=IS, sx=1):
    """Flaches Löwenzeichen, Blick +z; p = Mitte unten"""
    with k.at(p, ry):
        f = lambda P: [(x * w * sx, y * w) for x, y in (P if sx > 0 else P[::-1])]; vi(k, c, f(LEIB), z + .006); vi(k, c, f([(-.42, .4), (-.5, .52), (-.46, .64), (-.5, .68), (-.58, .52), (-.46, .34)]), z + .006); vi(k, tint(c, 1.25), f(FLUEG), z + .013); vi(k, buch, f([(.34, .0), (.54, .0), (.54, .17), (.34, .17)]), z + .016)
def tafel(k, p, w=.5, ry=0, rahm=IS, sx=1):
    """Löwe auf Feld in Spielerfarbe im Steinrahmen; p = Mitte unten auf der Wand"""
    with k.at(p, ry): pl(k, rahm, (0, 0, 0), (w * 1.28, w * 1.2, .03)); qd(k, T, (0, w * .06, .034), (w * 1.16, w * 1.08)); loewenbild(k, (0, w * .1, .036), w * .9, sx=sx)
def pfahl(k, p, h=1., r=.045, wasser=False):
    """Ringelpfahl: Schraubenstreifen in Spielerfarbe und Weiß, goldener Knauf"""
    x, y, z = p; n, m = 6, max(4, round(h / .15)); q = lambda i, j: (x + math.sin((i + j * .5) / n * TAU) * r, y + h * j / m, z + math.cos((i + j * .5) / n * TAU) * r)
    for e, c in ((0, T), (1, IS)): k.add([q(i, j) for j in range(m + 1) for i in range(n)], [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m) for i in range(n) if (i // 3) % 2 == e], c, mt(c), jit=.02)
    lat(k, [(r * 1.2, 0), (r * 1.2, r * .5), (r * .5, r * .9), (r * 1.1, r * 2.), (0, r * 3.4)], GOLD, 6, (x, y + h, z)); wasser and k.rod(HO2, (x, y - .6, z), (x, y + .01, z), r, 6)
def fahne(k, p, h=1.6, w=.62, l=.4, ry=0):
    """Mast mit der Löwenfahne: Spielerfarbe, goldener Löwe, drei Flammenzungen am Ende"""
    x, y, z = p; ry = PI if not ry and x > .95 else ry; k.rod(HO2, p, (x, y + h, z), .026, 6, .7); k.ball(GOLD, (x, y + h + .03, z), .045, 0)
    with k.at((x, y + h - l - .05, z), ry):
        X = [(0, 0), (w * .3, .03), (w * .6, -.02), (w * .72, .0)]
        for a, b in zip(X, X[1:]): two_(k, [(a[0], 0, a[1]), (b[0], 0, b[1]), (b[0], l, b[1]), (a[0], l, a[1])], T)
        for i in range(3): y0 = l * i / 3; two_(k, [(w * .72, y0 + .01, 0), (w * (1.12 if i == 1 else 1.02), y0 + l * .13, .04), (w * .72, y0 + l / 3 - .01, 0)], T if i != 1 else GOLD)
        f = lambda u: next(a[1] + (b[1] - a[1]) * (u - a[0]) / (b[0] - a[0]) for a, b in zip(X, X[1:]) if u <= b[0] + 1e-6); g = l * .66
        for s in (1, -1):
            for P, o, c in ((LEIB, .014, GOLD), (FLUEG, .02, tint(GOLD, 1.25))): Q = [(w * .36 + s * u * g * .94, l * .17 + v * g * .96) for u, v in P]; Q = Q if s > 0 else Q[::-1]; V = [(u, v, .0 + s * (o + .02)) for u, v in Q]; k.add(V, [tuple(range(len(V))) if s > 0 else tuple(range(len(V)))[::-1]] if s > 0 else [tuple(range(len(V)))[::-1]], c, jit=.01)
def behang(k, p, w=.3, h=.7, ry=0):
    """Hängende Bahn mit Löwe und Goldsaum"""
    with k.at(p, ry): k.rod(GOLD, (-w / 2 - .04, 0, .025), (w / 2 + .04, 0, .025), .015, 4); k.add([(-w / 2, 0, .025), (w / 2, 0, .025), (w / 2, -h, .035), (w / 4, -h * 1.12, .036), (0, -h, .035), (-w / 4, -h * 1.12, .036), (-w / 2, -h, .035)], [(6, 5, 4, 3, 2, 1, 0), (0, 1, 2, 3, 4, 5, 6)], T, 't', jit=0); qd(k, GOLD, (0, -.07, .031), (w, .025)); loewenbild(k, (0, -h * .5 - w * .3, .034), w * .82)
# ---------- Dächer ----------
def coppi(k, A, B, C, D, cw=.17, br=(0, .2, 1.), S=DZ, farb=0, m=None):
    """Hohlziegelfläche als gewellte Bahnen: A, B Traufe links und rechts, C, D oben rechts und links (von außen gesehen); br = Grenzen der Lagen, farb = Lage in Spielerfarbe"""
    a, b, e, d = V3(A), V3(B), V3(C), V3(D); X = b - a; W = X.length; X /= W; Y = (d + e) / 2 - (a + b) / 2; Y -= X * Y.dot(X); H = Y.length; Y /= H; N = X.cross(Y); xl, xr = (d - a).dot(X), (e - a).dot(X)
    cut = lambda x: max(0., min(1., x / xl if xl > .01 else 1., (W - x) / (W - xr) if W - xr > .01 else 1.)); f = lambda x, t, o: tuple(a + X * x + Y * (H * t) + N * o); n = max(2, round(W / cw)); k.add([tuple(a), tuple(b), tuple(e), tuple(d)] if xr - xl > .01 else [tuple(a), tuple(b), tuple(e)], [(3, 2, 1, 0)[::-1] if xr - xl > .01 else (0, 1, 2)], tint(S[2], .7), jit=0)
    for i in range(n):
        x0, x1 = W * i / n, W * (i + 1) / n; xm = (x0 + x1) / 2; s = k.R(-.07, .07)
        for xa, oa, xb, ob, he in ((x0, .01, xm, .05, 0), (xm, .05, x1, .01, 1)):
            ca, cb = cut(xa), cut(xb)
            for r in range(len(br) - 1):
                t0, t1 = br[r], br[r + 1]
                if min(t0, ca) == ca and min(t0, cb) == cb: continue
                P = [f(xa, min(t0, ca), oa), f(xb, min(t0, cb), ob), f(xb, min(t1, cb), ob - .012), f(xa, min(t1, ca), oa - .004)]; Q = [q for j, q in enumerate(P) if j == 0 or math.dist(q, P[j - 1]) > .004]; Q = Q[:-1] if math.dist(Q[0], Q[-1]) < .004 else Q
                if len(Q) < 3: continue
                t = r == farb; c = T if t else tint(mix(S[0], S[1], .85 if he == 0 else .25), 1 + s + .05 * r); k.add(Q, [tuple(range(len(Q)))], c, 't' if t else 'v', jit=.02)
def walm(k, p, w, d, h, over=.13, ry=0, cw=.17, br=(0, .24, 1.), S=DZ, rinne=IS, spitz=.92, farb=0):
    """Walmdach auf weißer Steinrinne, unterste Lage in Spielerfarbe; p = Mitte auf Mauerkrone"""
    if w < d - .01: return walm(k, p, d, w, h, over, ry + PI / 2, cw, br, S, rinne, spitz, farb)
    A, B = w / 2 + over, d / 2 + over; L = max(0., A - B * spitz); y = .045
    with k.at(p, ry):
        bx(k, rinne, (0, -.01, 0), (2 * A + .05, .055, 2 * B + .05), ohne=()); bx(k, IS2, (0, -.07, 0), (w + over * .9, .06, d + over * .9), ohne=(1,))
        for s in (1, -1): coppi(k, (-s * A, y, s * B), (s * A, y, s * B), (s * L, h, 0), (-s * L, h, 0), cw, br, S, farb); coppi(k, (s * A, y, s * B), (s * A, y, -s * B), (s * L, h, 0), (s * L, h, 0), cw, br, S, farb)
        [k.rod(S[1], (sx * A, y + .02, sz * B), (sx * L, h + .02, 0), .034, 4) for sx in (1, -1) for sz in (1, -1)]; L > .06 and k.rod(S[1], (-L - .02, h + .025, 0), (L + .02, h + .025, 0), .046, 5)
def satteld(k, p, w, d, h, over=.12, ry=0, cw=.17, br=(0, .24, 1.), S=DZ, gc=ZB, farb=0, eo=.07, giebel=True):
    """Satteldach, First entlang x"""
    A, B = w / 2 + eo, d / 2 + over; y = -h * over / (d / 2) + .05
    with k.at(p, ry):
        for s in (1, -1): coppi(k, (-s * A, y, s * B), (s * A, y, s * B), (s * A, h + .05, 0), (-s * A, h + .05, 0), cw, br, S, farb)
        k.rod(S[1], (-A, h + .075, 0), (A, h + .075, 0), .046, 5)
        for s in (1, -1):
            if giebel:
                with k.at((s * w / 2, 0, 0), s * PI / 2): vi(k, gc, [(-d / 2, 0), (d / 2, 0), (0, h)], .001)
            [k.beam(IS, (s * (A - .03), y - .02, z * B), (s * (A - .03), h + .03, 0), .05, .07, 0) for z in (1, -1)]
def kamin(k, p, h=.6, s=1., c=ZB, rauch=False):
    """Venezianischer Trichterkamin mit Hut in Spielerfarbe"""
    x, y, z = p; q = .085 * s; lat(k, [(q, -.12), (q, h * .5), (q * 1.25, h * .53), (q * 1.05, h * .56), (q * 2.15, h * .9), (q * 2.15, h), (q * 1.2, h * 1.02)], [c, IS, c, tint(c, 1.08), T, T], 8, p, PI / 8, DUNK); rauch and k.mark('smoke', (x, y + h + .08, z))
def altana(k, p, w=.9, d=.6, h=.34, ry=0, segel=True):
    """Dachterrasse aus Holz auf Pfeilern, darüber ein gestreiftes Tuch"""
    with k.at(p, ry):
        [bx(k, ZB, (x * (w / 2 - .07), -.35, z * (d / 2 - .07)), (.08, h + .35, .08)) for x in (1, -1) for z in (1, -1)]; bx(k, HO, (0, h, 0), (w, .04, d), ohne=()); [k.rod(HO2, (x * w / 2, h, z * d / 2), (x * w / 2, h + (.52 if segel else .2), z * d / 2), .016, 4) for x in (1, -1) for z in (1, -1)]; [k.rod(HO2, (-w / 2, h + .19, z * d / 2), (w / 2, h + .19, z * d / 2), .013, 4) for z in (1, -1)]; [k.rod(HO2, (x * w / 2, h + .19, -d / 2), (x * w / 2, h + .19, d / 2), .013, 4) for x in (1, -1)]
        if segel:
            n = 5; q = w * 1.08 / n
            for i in range(n): c = T if i % 2 == 0 else IS; a = -w * .54 + q * i; two_(k, [(a, h + .47, d * .56), (a + q, h + .47, d * .56), (a + q, h + .55, -d * .5), (a, h + .55, -d * .5)], c)
def kuppel(k, p, r=.5, h=None, tromm=.22, n=14, lat_=True, c=BL, c2=BL2):
    """Bleikuppel: Tambour mit Bogenfenstern, Band in Spielerfarbe, gestelzte Schale mit Rippen, kleine Zwiebellaterne mit Goldkugel"""
    h = h or r * 1.25; x, y, z = p
    with k.at(p):
        lat(k, [(r * 1.0, 0), (r * 1.0, tromm), (r * 1.1, tromm + .02), (r * 1.1, tromm + .06)], [ZB3, IS, IS], n, cap=IS2); m = n // 2
        for i in range(m):
            with k.at((0, .03, 0), (i + .5) / m * TAU): b = r * .24; bild(k, IS, rundP(b + .04, tromm * .86, 4), r * math.cos(PI / n) + .006); bild(k, GLOW, rundP(b, tromm * .74, 4), r * math.cos(PI / n) + .013, 'g')
        P = [(1.02, 0), (1.04, .16), (1.0, .4), (.86, .64), (.6, .84), (.28, .97), (.12, 1.0)]; y0 = tromm + .06; V = lambda i, j: (math.sin(i / n * TAU) * P[j][0] * r, y0 + P[j][1] * h, math.cos(i / n * TAU) * P[j][0] * r)
        for j in range(6):
            for i in range(n): cc = T if j == 0 else (c if i % 2 else c2); k.add([V(i, j), V(i + 1, j), V(i + 1, j + 1), V(i, j + 1)], [(0, 1, 2, 3)], cc, mt(cc), jit=.03)
        if lat_:
            q = r * .16; Y = y0 + h * .985; lat(k, [(q, 0), (q, q * 1.5), (q * 1.4, q * 1.6), (q * 1.5, q * 2.6), (q * .9, q * 3.8), (q * .15, q * 4.8)], [IS, IS, T, T, BL], 8, (0, Y, 0), cap=False); k.rod(GOLD, (0, Y + q * 4.6, 0), (0, Y + q * 7.4, 0), q * .16, 4); [k.ball(GOLD, (0, Y + q * u, 0), q * v, 0) for u, v in ((5.6, .5), (7.4, .36))]
def schilf(k, p, w, d, h, over=.2, ry=0, spitz=.8, saum=T):
    """Steiles Schilfdach der Lagunenhäuser: Walm mit dicker Traufe, Farbsaum und Firstwulst"""
    if w < d - .01: return schilf(k, p, d, w, h, over, ry + PI / 2, spitz, saum)
    A, B = w / 2 + over, d / 2 + over; L = max(.08, A - B * spitz)
    with k.at(p, ry):
        R = [(1., -.1), (1.0, .0), (.86, h * .17), (.5, h * .58), (0., h)]; q = lambda f, yy: [(sx * (L + (A - L) * f), yy, sz * B * f) for sx, sz in ((-1, 1), (1, 1), (1, -1), (-1, -1))]
        for j, c in enumerate((RE2, saum, RE, tint(RE, .92))): k.add(q(*R[j]) + q(*R[j + 1]), [(i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i) for i in range(4)], c, mt(c), jit=.07)
        k.add(q(1., -.1), [(3, 2, 1, 0)], tint(RE2, .55), jit=0); k.rod(RE2, (-L - .05, h, 0), (L + .05, h, 0), .06, 6); [k.beam(HO2, (x - .07, h - .06, .11 * e), (x + .07, h + .13, -.02 * e), .025, .025, 0) for x in ((-L, L) if L > .3 else (0,)) for e in (1, -1)]
# ---------- Fenster, Türen, Loggien ----------
def fen(k, p, w=.16, h=.34, ry=0, rahm=IS, laden=False, kreuz=True):
    """Kielbogenfenster im weißen Rahmen mit Kreuzblume und Sohlbank"""
    with k.at(p, ry):
        bild(k, rahm, kielP(w + .09, h + .08), .012); bild(k, GLOW, kielP(w, h), .02, 'g'); qd(k, IS2, (0, 0, .024), (.014, h * .8)); pl(k, rahm, (0, -.045, 0), (w + .13, .045, .05)); kreuz and vi(k, rahm, [(-.022, h + .06), (0, h + .035), (.022, h + .06), (0, h + .13)], .014)
        if laden: [pl(k, T, (e * (w * .5 + .085), 0, 0), (.07, h * .68, .025)) for e in (1, -1)]
def rfen(k, p, w=.15, h=.24, ry=0, laden=True):
    """Einfaches Rechteckfenster mit Steinrahmen und Läden"""
    with k.at(p, ry): pl(k, IS, (0, -.03, 0), (w + .06, h + .06, .018)); qd(k, GLOW, (0, 0, .021), (w, h), 'g'); qd(k, HO2, (0, 0, .024), (.013, h)); laden and [pl(k, T, (e * (w * .5 + .065), -.01, 0), (.065, h + .02, .025)) for e in (1, -1)]
def polifora(k, p, n=4, q=.21, h=.44, ry=0, balkon=True, tuch_=True, pass_=True, licht=True):
    """Fensterreihe des Saals: n Kielbögen mit Säulchen, darüber Vierpassfries, davor Balkon mit Tuch in Spielerfarbe; p = Mitte unten auf der Wand"""
    with k.at(p, ry):
        w = n * q; H = h + (q * .62 if pass_ else .04); pl(k, IS, (0, -.03, 0), (w + .12, H + .1, .025)); pl(k, IS2, (0, H + .07, 0), (w + .18, .035, .05))
        for i in range(n):
            x = -w / 2 + q * (i + .5); vi(k, GLOW if licht else DUNK, [(x + a, b) for a, b in reversed(passP(q * .78, h))], .03, 'g' if licht else 'v'); pass_ and vierpass(k, DUNK, x, h + q * .34, .031, q * .27)
        [k.rod(IS, (-w / 2 + q * i, 0, .04), (-w / 2 + q * i, h * .56, .04), .02, 5) for i in range(n + 1)]; [bx(k, IS2, (-w / 2 + q * i, h * .56, .035), (.06, .035, .05)) for i in range(n + 1)]
        if balkon:
            bx(k, IS, (0, -.06, .09), (w + .16, .05, .2), ohne=()); bx(k, IS, (0, .12, .175), (w + .16, .03, .035), ohne=()); m = n * 2; [bx(k, IS, (-w / 2 - .06 + (w + .12) * i / m, -.01, .175), (.022, .13, .022)) for i in range(m + 1)]; [bx(k, IS, (e * (w / 2 + .065), -.01, .1), (.025, .15, .16)) for e in (1, -1)]; [bx(k, IS2, (e * w * .33, -.13, .06), (.05, .07, .1), ohne=()) for e in (1, -1)]
            tuch_ and (qd(k, T, (0, -.13, .198), (w * .62, .28)), qd(k, GOLD, (0, -.13, .202), (w * .62, .025)))
def tor(k, p, w=.34, h=.62, ry=0, c=HO2, wappen=True):
    """Portal: Kielbogen aus Istrienstein mit Fialen, Türflügel mit Nägeln"""
    with k.at(p, ry):
        bild(k, IS, kielP(w + .2, h + .2), .014); bild(k, T, kielP(w + .11, h + .1), .022); bild(k, c, rundP(w, h * .92), .03); qd(k, HOD, (0, 0, .034), (.014, h * .86)); [qd(k, GOLD, (e * w * .22, h * y, .034), (w * .3, .018)) for e in (1, -1) for y in (.2, .5)]; bx(k, IS2, (0, 0, .08), (w + .22, .045, .18)); [(pl(k, IS, (e * (w / 2 + .1), 0, 0), (.05, h * .95, .05)), k.cone(IS, (e * (w / 2 + .1), h * .95, .025), .035, .16, 4)) for e in (1, -1)]; wappen and vi(k, GOLD, [(-.03, h + .07), (0, h + .03), (.03, h + .07), (0, h + .12)], .03)
def rtor(k, p, w=.4, h=.6, ry=0, c=HO2, farb=None):
    """Bohlentor im Rundbogen aus weißem und rotem Stein"""
    with k.at(p, ry): bild(k, IS, rundP(w + .14, h + .07), .012); bild(k, c, rundP(w, h), .022); [qd(k, tint(c, .7) if c != T else IS2, (x * w, 0, .026), (.012, h * .8)) for x in (-.25, 0, .25)]; qd(k, IRON, (0, h * .25, .028), (w * .9, .025)); bx(k, IS2, (0, 0, .06), (w + .14, .04, .13))
def rauten(k, p, w, h, ry=0, s=.17):
    """Rosa Mauerwerk mit weißem und rotem Rautenmuster (Dogenpalast)"""
    with k.at(p, ry):
        nx = max(2, round(w / s)); ny = max(2, round(h / (s * .8))); u, v = w / nx, h / ny
        for j in range(ny):
            for i in range(nx): x, y = -w / 2 + u * (i + .5), v * (j + .5); c = IS if (i + j) % 2 == 0 else RP2; vi(k, c, [(x - u * .4, y), (x, y - v * .4), (x + u * .4, y), (x, y + v * .4)], .004)
def blattzinnen(k, w, d, y, c=IS, s=.2, seiten='vhlr', p=(0, 0, 0)):
    """Weiße, spitze Blattzinnen der Paläste"""
    P = [(-.34, 0), (.34, 0), (.2, .3), (.42, .62), (.1, .95), (0, 1.35), (-.1, .95), (-.42, .62), (-.2, .3)]; n_ = len(P); q = .035; V = [(x * s, yy * s, z) for z in (q / 2, -q / 2) for x, yy in P]; F = [tuple(range(n_)), tuple(range(n_, 2 * n_))[::-1]] + [(i, n_ + i, n_ + (i + 1) % n_, (i + 1) % n_) for i in (1, 2, 3, 4, 5, 6, 7, 8)]
    for o, L, b, r in (('v', w, d / 2, 0), ('h', w, d / 2, PI), ('r', d, w / 2, PI / 2), ('l', d, w / 2, -PI / 2)):
        if o in seiten:
            n = max(2, round(L / (s * 1.35)))
            with k.at(p), k.at((0, y, 0), r):
                for i in range(n):
                    with k.at((-L / 2 + L * (i + .5) / n, 0, b - q)): k.add(V, F, c, mt(c), jit=.03)
def schwalben(k, w, d, y, c=ZB, s=.22, seiten='vhlr', t=.12, haube=IS):
    """Schwalbenschwanzzinnen der Festungen mit weißer Abdeckung"""
    P = [(-.5, 0), (.5, 0), (.5, 1.1), (0, .72), (-.5, 1.1)]; V = [(x * s, yy * s, z) for z in (t / 2, -t / 2) for x, yy in P]; F = [(0, 1, 2, 3, 4), (9, 8, 7, 6, 5), (1, 6, 7, 2), (4, 9, 5, 0)]
    for o, L, b, r in (('v', w, d / 2, 0), ('h', w, d / 2, PI), ('r', d, w / 2, PI / 2), ('l', d, w / 2, -PI / 2)):
        if o in seiten:
            n = max(2, round(L / (s * 1.7)))
            with k.at((0, y, 0), r):
                for i in range(n):
                    with k.at((-L / 2 + L * (i + .5) / n, 0, b - t / 2)): k.add(V, F, c, mt(c), jit=.05); k.add(V, [(2, 7, 8, 3), (3, 8, 9, 4)], haube, mt(haube), jit=.03)
def loggia(k, p, w, h, d, n, ry=0, c=IS, rand=None, o=.78, oh=.86, art=passP, hinten=True, saeulen=True):
    """Offene Bogenreihe aus Istrienstein mit Säulen"""
    q = w / n
    with k.at(p, ry):
        [bogenwand(k, (-w / 2 + q * (i + .5), 0, 0), q, h, d, art(q * o, h * oh), c, 0, ((-1,) if i == 0 else ()) + ((1,) if i == n - 1 else ()), True, rand, hinten) for i in range(n)]
        if saeulen: y = h * oh - min(q * o * .95, h * oh * .75); [(bx(k, IS2, (-w / 2 + q * i, y - .05, 0), (q * (1 - o) + .07, .06, d + .06), ohne=()), bx(k, IS3, (-w / 2 + q * i, 0, 0), (q * (1 - o) + .06, .06, d + .05))) for i in range(n + 1)]
def fries(k, w, z, y, n, r=.07, c=IS): qd(k, c, (0, y - r * 1.2, z), (w, r * 2.4)); [vierpass(k, DUNK, -w / 2 + w * (i + .5) / n, y, z + .006, r) for i in range(n)]      # Vierpassfries
def ecken(k, w, h, d, c=IS, s=.08, y=0): [bx(k, c, (x * (w / 2 - s / 2 + .012), y, z * (d / 2 - s / 2 + .012)), (s, h, s)) for x in (1, -1) for z in (1, -1)]      # Ecksteine als Stab
def haus(k, p, w=1.8, h=1.2, d=1.1, ry=0, c=ZB, stock=1, saal=0, f=(), tx=None, dach=.42, fb=(), kam=(), hinten=True, seiten=True, q=.2, art='walm', eck=True, laden=False, rauch=False, fw=.15):
    """Venezianisches Haus: Backstein oder Putz, Steinsockel, Gesimse je Geschoss, Kielbogenfenster rundum. saal = Zahl der Bögen in der Fensterreihe oben, f = Fenster vorn (jedes Geschoss), fb = Fenster nur oben,
    tx = Lage der Tür, kam = Kamine (x, z), art walm | zinnen"""
    c2 = {ZB: ZB2, PU: PU2, RP: RP2, T: IS2}.get(c, IS3); H = h / stock; z = d / 2
    with k.at(p, ry):
        bx(k, c, (0, 0, 0), (w, h, d)); bx(k, IS3, (0, 0, 0), (w + .06, .11, d + .06)); [bx(k, IS, (0, H * i - .02, 0), (w + .045, .04, d + .045), ohne=()) for i in range(1, stock)]; eck and ecken(k, w, h, d)
        fh = min(.36, H * .5); Y = [H * i + (.2 if i == 0 else H * .24) for i in range(stock)]
        for i, y in enumerate(Y): [fen(k, (x, y, z), fw, fh, 0, IS, laden) for x in f]
        [fen(k, (x, Y[-1], z), fw, fh, 0, IS, laden) for x in fb]; saal and polifora(k, (0, H * (stock - 1) + H * .22, z), saal, q, H * .46); tx is not None and tor(k, (tx, 0, z), .27, min(.52, H * .62))
        if hinten: m = max(2, round(w / .6)); [fen(k, (-w / 2 + w * (j + .5) / m, y, -z), fw, fh, PI) for j in range(m) for y in Y]
        if seiten: m = max(1, round(d / .62)); [fen(k, (e * w / 2, y, -d / 2 + d * (j + .5) / m), fw, fh, e * PI / 2) for e in (1, -1) for j in range(m) for y in Y]
        if art == 'walm': bx(k, T, (0, h - .11, 0), (w + .02, .06, d + .02), ohne=(0, 1)); walm(k, (0, h, 0), w, d, dach)
        elif art == 'zinnen': bx(k, IS, (0, h - .05, 0), (w + .1, .06, d + .1), ohne=()); bx(k, T, (0, h - .12, 0), (w + .03, .07, d + .03), ohne=(0, 1)); bx(k, BL, (0, h, 0), (w - .02, .02, d - .02)); blattzinnen(k, w + .06, d + .06, h + .01, IS, .17)
        [kamin(k, (x, h + dach * (.55 if art == 'walm' else 0), zz), .62, 1., ZB if c != ZB else PU, rauch and i == 0) for i, (x, zz) in enumerate(kam)]
def campanile(k, p, w=.62, h=2.6, stube=.42, helm=.75, uhr_=False, ziegel=ZB, engel=True):
    """Glockenturm: Backsteinschaft mit Lisenen, weiße Glockenstube mit Rundbögen, Würfel mit Löwentafel, grüner Pyramidenhelm, goldene Engelsfahne"""
    with k.at(p):
        bx(k, IS3, (0, 0, 0), (w + .14, .14, w + .14)); bx(k, ziegel, (0, .14, 0), (w, h - .14, w)); [bx(k, IS, (0, h * y, 0), (w + .03, .035, w + .03), ohne=()) for y in (.36, .68)]; bx(k, IS, (0, h, 0), (w + .13, .06, w + .13), ohne=()); a = w * .5
        for r in range(4):
            with k.at((0, 0, 0), r * PI / 2):
                [pl(k, ZB3 if ziegel == ZB else tint(ziegel, 1.12), (x * w, .16, a), (w * .1, h - .2, .025)) for x in (-.4, -.14, .14, .4)]; [qd(k, DUNK, (0, h * y, a + .003), (w * .1, .14)) for y in (.2, .5, .82)]
                m = 3; q = w / m; [bogenwand(k, (-a + q * (i + .5), h + .06, a - .045), q, stube, .08, rundP(q * .64, stube * .84, 4), IS, 0, (), True, None, False) for i in range(m)]
        bx(k, DUNK, (0, h + .07, 0), (w - .19, stube - .02, w - .19)); lat(k, [(.1, 0), (.075, .06), (.05, .14), (.02, .16)], GOLD, 7, (0, h + .2, 0)); y = h + .06 + stube; bx(k, IS, (0, y, 0), (w + .13, .05, w + .13), ohne=()); g = w * .62; bx(k, ziegel, (0, y + .05, 0), (w * .84, g, w * .84)); bx(k, T, (0, y + .05, 0), (w * .85, .06, w * .85), ohne=(0, 1))
        for r in range(4):
            with k.at((0, y + .05, 0), r * PI / 2): loewenbild(k, (0, g * .24, w * .42), w * .52, sx=1 if r % 2 == 0 else -1)
        y += .05 + g; bx(k, IS, (0, y, 0), (w * .92, .05, w * .92), ohne=()); R = w * .84 / 2 * 1.414; lat(k, [(R, 0), (R * .74, helm * .26), (R * .62, helm * .38), (0, helm)], [KUP, T, KUP2], 4, (0, y + .05, 0), PI / 4)
        if engel: Y = y + .05 + helm; k.rod(GOLD, (0, Y - .06, 0), (0, Y + .1, 0), .018, 4); lat(k, [(.045, 0), (.03, .12), (.012, .16)], GOLD, 5, (0, Y + .06, 0)); k.ball(GOLD, (0, Y + .24, 0), .03, 0); [two_(k, [(e * .02, Y + .18, 0), (e * .13, Y + .3, -.03), (e * .1, Y + .1, -.02)], GOLD) for e in (1, -1)]
def saeule(k, p, h=1.3, art='loewe', s=1.):
    """Granitsäule mit weißem Kapitell; oben Löwe oder Standbild"""
    with k.at(p): lat(k, [(.24, 0), (.24, .07), (.19, .07), (.19, .14)], [IS2, IS2, IS], 8, ph=PI / 8, cap=IS); lat(k, [(.075, .14), (.068, h)], 0xc99a8a, 8, cap=False); lat(k, [(.075, h), (.13, h + .1), (.13, h + .14)], IS, 8, ph=PI / 8); (loewe(k, (0, h + .14, 0), PI / 2, .62 * s) if art == 'loewe' else (lat(k, [(.07, 0), (.05, .2), (.06, .28), (.03, .32)], IS, 6, (0, h + .14, 0)), k.ball(IS, (0, h + .51, 0), .04, 0), k.rod(GOLD, (.07, h + .16, .02), (.07, h + .68, .02), .009, 3)))
def vera(k, p, s=1.):
    """Brunnenkopf (Vera da pozzo): achteckiger Marmorblock auf Stufe, Medaillons, eiserner Bügel mit Eimer"""
    with k.at(p, 0, s):
        lat(k, [(.42, 0), (.42, .07)], IS2, 8, ph=PI / 8); lat(k, [(.23, .07), (.21, .13), (.25, .34), (.31, .4), (.31, .46), (.2, .46), (.2, .38)], [IS, IS, IS2, IS, IS, IS2], 8, ph=PI / 8, cap=WA)
        for i in range(8):
            with k.at((0, .24, 0), i / 8 * TAU, 1, -.17): disc(k, T if i % 2 == 0 else GOLD, (0, 0, .222), .062, 7)
        k.tube(IRON, [(-.25, .44, 0), (-.25, .8, 0), (0, .95, 0), (.25, .8, 0), (.25, .44, 0)], .016, 4); k.rod(ROPE, (0, .94, 0), (0, .62, 0), .008, 3); lat(k, [(.04, .52), (.055, .62)], BRONZE, 6, cap=DUNK)
def lampe(k, p, h=.62, c=IRON):
    """Laterne der Kais: schwarzer Kandelaber mit rosa Glas"""
    x, y, z = p; lat(k, [(.085, 0), (.08, .06), (.035, .09), (.022, h)], [IS2, c, c], 6, p, cap=False); k.rod(c, (x - .11, y + h - .06, z), (x + .11, y + h - .06, z), .013, 4)
    for dx, dy in ((-.11, -.03), (0, .05), (.11, -.03)): lat(k, [(.028, 0), (.045, .09)], 0xffc9b4, 6, (x + dx, y + h + dy, z), cap=False, m='g'); lat(k, [(.055, .085), (0, .14)], T if dx == 0 else c, 6, (x + dx, y + h + dy, z), m=mt(T) if dx == 0 else 'v')
def gondel(k, p, ry=0, s=1., mann=True, felze=True, c=SW):
    """Gondel: schwarzer, an beiden Enden hochgezogener Rumpf, Kammbug, Verdeck mit Tuch in Spielerfarbe, Gondoliere"""
    with k.at(p, ry, s):
        U_ = [(-.66, .02, .42), (-.5, .22, .24), (-.28, .72, .12), (0, 1., .09), (.28, .74, .12), (.5, .24, .22), (.66, .02, .44)]; w = .16; V = []; L = 1.
        for z, b, y in U_: V += [(-w * b, y, z * L), (w * b, y, z * L), (-w * b * .5, y - .13 if abs(z) < .5 else y - .09, z * L * .95), (w * b * .5, y - .13 if abs(z) < .5 else y - .09, z * L * .95)]
        k.add(V, [f for i in range(6) for a in (i * 4,) for f in ((a, a + 2, a + 6, a + 4), (a + 1, a + 5, a + 7, a + 3))], c, jit=.05); k.add(V, [(i * 4 + 4, i * 4 + 5, i * 4 + 1, i * 4) for i in (0, 1, 4, 5)], tint(c, 1.7), jit=.03); k.add([(-w * .72, .06, -.28), (w * .72, .06, -.28), (w, .05, 0), (w * .74, .06, .28), (-w * .74, .06, .28), (-w, .05, 0)], [(5, 4, 3, 2, 1, 0)], HO); [k.tube(GOLD, [(e * w * b, y + .006, z * L) for z, b, y in U_[1:6]], .011, 3) for e in (1, -1)]
        two_(k, [(0, .4, .65), (0, .56, .67), (0, .6, .74), (0, .5, .79), (0, .47, .72), (0, .42, .77), (0, .39, .71), (0, .33, .74), (0, .32, .67)], STEEL); k.rod(STEEL, (0, .42, -.66), (0, .52, -.7), .012, 4)
        if felze: A = [(-math.cos(i / 4 * PI) * w * .8, .06 + math.sin(i / 4 * PI) * .25) for i in range(5)]; [two_(k, [(*A[i], .14), (*A[i + 1], .14), (*A[i + 1], -.16), (*A[i], -.16)], T) for i in range(4)]; [k.tube(GOLD, [(*a, z) for a in A], .01, 3) for z in (.145, -.165)]
        else: [bx(k, KAR, (0, .06, z), (.2, .06, .08)) for z in (-.1, .1)]
        if mann: venez(k, (0, .17, -.42), 0, IS, KAR, .86, 'schiffer'); k.rod(HO, (.06, .5, -.4), (.3, -.02, -.62), .011, 4); k.rod(HO, (.03, .43, -.38), (.09, .46, -.38), .02, 4)
def kahn(k, p, ry=0, s=1., c=HO, segel=False, fisch=True):
    """Flacher Lagunenkahn (Sandolo), mit segel=True das bemalte Luggersegel"""
    with k.at(p, ry, s):
        U_ = [(-.5, .62, .18), (-.25, .95, .12), (0, 1., .11), (.3, .7, .13), (.56, .05, .24)]; w = .19; V = []
        for z, b, y in U_: V += [(-w * b, y, z), (w * b, y, z), (-w * b * .72, -.03, z * .93), (w * b * .72, -.03, z * .93)]
        k.add(V, [f for i in range(4) for a in (i * 4,) for f in ((a, a + 2, a + 6, a + 4), (a + 1, a + 5, a + 7, a + 3))] + [(0, 1, 3, 2)], c, jit=.05); k.add([(-w * .5, .035, -.46), (w * .5, .035, -.46), (w * .9, .035, 0), (w * .6, .04, .3), (0, .06, .5), (-w * .6, .04, .3), (-w * .9, .035, 0)], [(6, 5, 4, 3, 2, 1, 0)], tint(HO, 1.2)); [k.tube(T, [(e * w * b, y + .008, z) for z, b, y in U_], .017, 4, 't') for e in (1, -1)]; bx(k, HO2, (0, .08, -.18), (.34, .03, .08), ohne=())
        fisch and [k.ball(c_, (x, .06, z), (.05, .025, .07), 0) for x, z, c_ in ((-.05, .16, STEEL), (.05, .1, 0xb9c6cc), (0, .22, STEEL))]
        if segel: k.rod(HO2, (0, .03, .05), (0, 1.12, .02), .022, 5); luggersegel(k, (0, .28, .02), .85, .8)
def luggersegel(k, p, w=.9, h=.85, ry=PI / 2, sonne=True, c=T, c2=SAF):
    """Bemaltes Luggersegel der Adria: Spielerfarbe, Saum und Sonne in Safran"""
    with k.at(p, ry):
        P = lambda u, v: (-w * .42 + w * u * (1 - .12 * v), h * v * (.72 + .3 * u) if v else 0, .02 + .1 * math.sin(PI * u) * math.sin(PI * (v * .7 + .15))); n, m = 4, 3
        for i in range(n):
            for j in range(m): cc = c2 if j == 0 else c; two_(k, [P(i / n, j / m), P((i + 1) / n, j / m), P((i + 1) / n, (j + 1) / m), P(i / n, (j + 1) / m)], cc)
        k.rod(HO2, P(0, 1), P(1, 1), .018, 4); k.rod(HO2, P(0, 0), P(1, 0), .016, 4)
        if sonne:
            for e in (1, -1): C = P(.5, .62); N = 14; V = [(C[0] + math.sin(i / N * TAU) * h * .17 * (1 if i % 2 else .62), C[1] + math.cos(i / N * TAU) * h * .17 * (1 if i % 2 else .62), C[2] + e * .035) for i in range(N)]; k.add(V, [tuple(range(N))[::-1] if e > 0 else tuple(range(N))], IS if c2 == SAF else GOLD, jit=0)
def becken(k, p, w=1.6, d=.7, ry=0, c=IS):
    """Kleines Kanalbecken: gemauerter Rand, grünes Lagunenwasser"""
    with k.at(p, ry): bx(k, WA, (0, .03, 0), (w, .045, d)); bx(k, WA2, (0, .05, 0), (w * .55, .03, d * .12)); bx(k, WA2, (-w * .2, .05, d * .28), (w * .3, .03, .03)); [bx(k, c, (0, 0, e * (d / 2 + .05)), (w + .2, .13, .1)) for e in (1, -1)]; [bx(k, c, (e * (w / 2 + .05), 0, 0), (.1, .13, d)) for e in (1, -1)]
def bruecke(k, p, w=.55, d=1., h=.34, ry=0, c=IS):
    """Kleine Bogenbrücke mit Stufen, führt entlang z"""
    with k.at(p, ry):
        n = 8; Y = lambda t: h * math.sin(PI * t) ** .8 + .1
        for i in range(n): t0, t1 = i / n, (i + 1) / n; y = min(Y(t0), Y(t1)) if i not in (3, 4) else Y(.5); z0, z1 = -d / 2 + d * t0, -d / 2 + d * t1; yu = max(0, h * .78 * math.sin(PI * min(1, max(0, (((t0 + t1) / 2) - .14) / .72)))) if .14 < (t0 + t1) / 2 < .86 else 0; bx(k, ZB if i in (0, 7) else ZB3, (0, yu, (z0 + z1) / 2), (w, y - yu - .02, z1 - z0), ohne=()); bx(k, c, (0, y - .03, (z0 + z1) / 2), (w + .02, .04, z1 - z0 + .02), ohne=())
        for e in (1, -1): pts = [(e * w / 2, Y(i / 6) + .13, -d / 2 + d * i / 6) for i in range(7)]; [k.beam(c, (a[0], a[1] - .17, a[2]), (b[0], b[1] - .17, b[2]), .05, .17, 0) for a, b in zip(pts, pts[1:])]; [k.tube(T, pts, .025, 4, 't')]
def zypresse(k, p, s=1.):
    with k.at(p, k.R(0, 3), s): k.rod(BARK, (0, 0, 0), (0, .2, 0), .035, 4); lat(k, [(.05, .12), (.14, .32), (.13, .62), (.07, .98), (0, 1.2)], [0x35683f, 0x437a48, 0x3a7044, 0x4c874e], 7, jit=.1)
def kuebel(k, p, s=1., c=0xf08aa0):
    """Oleander im Kübel"""
    with k.at(p, 0, s): lat(k, [(.1, 0), (.14, .16), (.15, .18)], [T, IS], 7, cap=MUD); [k.blob(0x5f9548, q, (.13, .12, .13), 0, .12) for q in ((0, .34, 0), (.08, .28, .04))]; [k.ball(c, (math.sin(a) * .13, .36 + .05 * (i % 2), math.cos(a) * .13), .032, 0) for i, a in enumerate((.2, 1.4, 2.7, 3.9, 5.1))]
def kiefer(k, p, s=1.):
    """Schirmkiefer der Küste"""
    with k.at(p, k.R(0, 6), s): k.tube(0x8a6248, [(0, 0, 0), (.04, .5, 0), (0, .95, .03)], [.07, .055, .045], 6); [k.blob(mix(0x4c8248, 0x6fa254, k.R()), q, (r, r * .5, r), 1, .1) for q, r in (((0, 1.08, 0), .42), ((.24, 1.02, .1), .26), ((-.22, 1.0, -.12), .28))]
def bude(k, p, art=0, ry=0):
    """Marktstand mit gestreifter Markise: 0 Fisch, 1 Gewürze und Früchte, 2 Muranoglas, 3 Stoffe und Masken"""
    with k.at(p, ry):
        [k.rod(HO, (x, 0, z), (x, .78 + .12 * (z < 0), z), .025, 4) for x in (-.44, .44) for z in (-.24, .3)]; awn(k, (0, .92, -.27), .98, .64, .16, 6, T, IS); bx(k, HO, (0, .27, .1), (.88, .05, .36), ohne=()); [bx(k, HO2, (x, 0, .1), (.05, .27, .3)) for x in (-.38, .38)]; tuch(k, (0, .3, .265), .86, .2, 0, T, IS, 7)
        if art == 0: bx(k, 0xd8eef2, (0, .315, .1), (.8, .03, .3)); [(k.ball(c, (-.3 + i * .12, .365, .04 + .12 * (i % 2)), (.035, .025, .075), 0), k.add([(-.3 + i * .12 + dx, .37, .04 + .12 * (i % 2) - .07 - dz) for dx, dz in ((0, 0), (-.03, .05), (.03, .05))], [(0, 2, 1), (0, 1, 2)], c)) for i, c in enumerate((STEEL, 0xe08a6a, 0xb8c8d0, STEEL, 0xe08a6a, 0xb8c8d0))]
        elif art == 1: [korb(k, (x, .32, .1), .85, c) for x, c in ((-.3, SAF), (-.04, 0xc8372f))]; [(lat(k, [(.07, 0), (.085, .05)], 0xc9a45c, 7, (x, .32, z), cap=False), lat(k, [(.08, .045), (0, .15)], c, 7, (x, .32, z))) for x, z, c in ((.2, .18, 0xf2c02e), (.36, .18, 0xb5502a), (.2, 0, DUNK), (.36, 0, 0xd9702a))]
        elif art == 2: [glas(k, (x, .32, z), c, a, .9) for x, z, c, a in ((-.34, .16, GLA, 0), (-.2, 0, KAR, 1), (-.08, .18, SAF, 2), (.06, .02, BLAU, 0), (.2, .18, 0x5fb06a, 1), (.34, .02, 0xd46a9a, 2))]
        else: [k.rod(c, (x, .355, -.04), (x, .355, .24), .042, 7, m=mt(c)) for x, c in ((-.32, KAR), (-.22, T), (-.12, BLAU), (-.02, SAF))]; [k.rod(c, (x, .43, -.04), (x, .43, .24), .042, 7, m=mt(c)) for x, c in ((-.27, IS), (-.17, KAR), (-.07, T))]; [maske(k, (x, .36, .16), c) for x, c in ((.16, IS), (.34, GOLD))]
        venez(k, (.02, 0, -.12), 0, (0x6a7f9a, KAR, BLAU, SW)[art], T, .98)
def glas(k, p, c, art=0, s=1.):
    """Muranoglas: Vase, Kelch, Flasche"""
    P = ([(.03, 0), (.055, .07), (.03, .14), (.05, .19)], [(.045, 0), (.01, .02), (.012, .1), (.055, .19)], [(.045, 0), (.06, .06), (.018, .13), (.02, .2)])[art]; lat(k, P, [c, tint(c, 1.3), c], 7, p, cap=tint(c, 1.5), s=s)
def maske(k, p, c=IS, s=1.):
    with k.at(p, 0, s, -.25): vi(k, c, [(-.055, .06), (-.03, -.02), (0, -.05), (.03, -.02), (.055, .06), (.03, .12), (-.03, .12)], .01); [vi(k, DUNK, [(e * .025 - .012, .055), (e * .025 + .012, .055), (e * .025, .072)], .014) for e in (1, -1)]; k.rod(HO, (0, -.05, 0), (0, -.09, 0), .008, 3); two_(k, [(-.03, .12, .0), (-.05, .2, 0), (0, .16, 0), (.05, .2, 0), (.03, .12, 0)], T)
def kanone(k, p, ry=0, s=1.):
    """Bronzegeschütz auf Radlafette, Band in Spielerfarbe"""
    with k.at(p, ry, s):
        [rad(k, (e * .19, .19, 0), .19, PI / 2, c2=KAR) for e in (1, -1)]; k.beam(HO, (0, .2, .1), (0, .05, -.6), .14, .1, 0); k.rod(HO2, (-.23, .19, 0), (.23, .19, 0), .03, 5)
        with k.at((0, .29, -.32), 0, 1, PI / 2 - .1): lat(k, [(.04, -.08), (.09, -.02), (.1, .02), (.09, .32), (.07, .66), (.1, .76), (.09, .78), (.045, .78)], [GOLD, BRONZE, BRONZE, BRONZE, GOLD, GOLD, DUNK], 9, cap=DUNK); [lat(k, [(.102, y), (.1, y + .045)], c, 9, cap=False, m=mt(c)) for y, c in ((.06, T), (.27, GOLD))]
def pavese(k, w=.62, h=.95, c=T, stuetze=True, tief=.05):
    """Setzschild: gewölbt, mit Mittelgrat, Goldrand und Löwe; Unterkante y 0, Blick +z"""
    X = [-.5, -.17, -.09, .09, .17, .5]; Z = [-.035, .01, tief, tief, .01, -.035]; O = lambda u: h * (1 - .1 * (abs(u) * 2) ** 2); B = lambda u: h * .02 * (abs(u) * 2) ** 2; f = lambda i, g, o=0: (X[i] * w * g, 0, Z[i] + o)
    for i in range(5): a, b = f(i, 1), f(i + 1, 1); k.add([(a[0], B(X[i]), a[2]), (b[0], B(X[i + 1]), b[2]), (b[0], O(X[i + 1]), b[2]), (a[0], O(X[i]), a[2])], [(0, 1, 2, 3)], c, mt(c), jit=.01); k.add([(a[0], B(X[i]), a[2] - .02), (b[0], B(X[i + 1]), b[2] - .02), (b[0], O(X[i + 1]), b[2] - .02), (a[0], O(X[i]), a[2] - .02)], [(3, 2, 1, 0)], HO, jit=.03); k.beam(GOLD, (a[0], O(X[i]), a[2] - .008), (b[0], O(X[i + 1]), b[2] - .008), .028, .03, 0); k.beam(GOLD, (a[0], B(X[i]) + .01, a[2] - .008), (b[0], B(X[i + 1]) + .01, b[2] - .008), .028, .03, 0)
    [k.box(GOLD, (e * w * .5, B(.5), -.043), (.03, O(.5) - B(.5), .03), b=0) for e in (1, -1)]; [k.box(IS, (e * w * .13, h * .06, .034), (w * .025, h * .86, .012), b=0) for e in (1, -1)]
def setzschild(k, p, ry=0, s=1.):
    """Aufgestellter Setzschild mit Stütze"""
    with k.at(p, ry, s), k.at((0, 0, 0), 0, 1, -.1): pavese(k, .5, .78); loewenbild(k, (0, .3, .062), .3); k.beam(HO2, (0, .5, -.03), (0, .03, -.3), .03, .03, 0)
def puppe(k, p, ry=0):
    with k.at(p, ry): k.rod(HO2, (0, 0, 0), (0, .42, 0), .035, 5); lat(k, [(.08, .3), (.13, .42), (.1, .56), (.05, .6)], [RE, RE2, RE], 7); k.ball(RE, (0, .68, 0), .07, 0); lat(k, [(.08, .69), (.085, .73), (.03, .78)], STEEL, 7); k.rod(HO2, (-.24, .5, 0), (.24, .5, 0), .022, 4); k.box(T, (.02, .36, .12), (.18, .22, .02), b=0, m='t')
def mauer(k, a, b, h=.6, d=.2, c=ZB, kr=True):
    """Backsteinmauer mit weißer Abdeckung und Schwalbenschwänzen"""
    L = math.dist(a, b); r = -math.atan2(b[1] - a[1], b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), r): bx(k, IS3, (0, 0, 0), (L + .02, .1, d + .07)); bx(k, c, (0, .1, 0), (L, h - .1, d)); bx(k, ZB2 if c == ZB else tint(c, .85), (0, h * .55, 0), (L - .02, .035, d + .015), ohne=()); bx(k, IS, (0, h, 0), (L + .02, .04, d + .05), ohne=()); kr and schwalben(k, L, d, h + .04, c, .17, 'v', .1)
def flecht(k, a, b, h=.34):
    """Flechtzaun aus Weiden"""
    L = math.dist(a, b); r = -math.atan2(b[1] - a[1], b[0] - a[0]); n = max(2, round(L / .28))
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), r): [k.rod(HO2, (-L / 2 + L * i / n, 0, 0), (-L / 2 + L * i / n, h + .07, 0), .02, 4) for i in range(n + 1)]; [bx(k, RE2 if j % 2 else RE, (0, .03 + j * h / 4, .012 * (1 if j % 2 else -1)), (L, h / 4.3, .035), ohne=()) for j in range(4)]
def casone(k, p, w=1.3, h=.55, d=.9, ry=0, dach=.95, tx=0., f=(), kam=True, boden=0., rauch=False, saum=T):
    """Fischerhaus der Lagune: niedrige gekalkte Wände, sehr steiles Schilfdach, farbige Tür und Läden; boden > 0 = auf Pfählen"""
    with k.at(p, ry):
        if boden: [k.rod(HO2, (x, -.02, z), (x, boden, z), .05, 5) for x in (-w * .5, 0, w * .5) for z in (-d * .5, d * .72)]; bx(k, HO, (0, boden - .06, d * .13), (w + .3, .06, d + .52), ohne=())
        with k.at((0, boden, 0)):
            bx(k, KA, (0, 0, 0), (w, h, d)); bx(k, KA2, (0, 0, 0), (w + .03, .09, d + .03)); pl(k, IS2, (tx, 0, d / 2), (.32, h * .86, .015)); qd(k, T, (tx, 0, d / 2 + .02), (.25, h * .78)); qd(k, HOD, (tx, 0, d / 2 + .024), (.013, h * .78)); [rfen(k, (x, h * .34, d / 2), .13, .17) for x in f]; [rfen(k, (x, h * .34, -d / 2), .13, .17, PI) for x in ((-w * .28, w * .28) if w > 1 else (0,))]; [rfen(k, (e * w / 2, h * .34, 0), .13, .17, e * PI / 2) for e in (1, -1)]
            schilf(k, (0, h, 0), w, d, dach, .17, 0, .72, saum); kam and kamin(k, (w * .3, h + dach * .55, -d * .12), .55, .95, KA, rauch)
def fischgestell(k, p, ry=0, w=.8):
    """Stockfisch am Trockengestell"""
    with k.at(p, ry): [k.beam(HO, (e * w / 2, 0, s * .14), (e * w / 2, .62, 0), .035, .035, 0) for e in (1, -1) for s in (1, -1)]; k.rod(HO2, (-w / 2 - .06, .6, 0), (w / 2 + .06, .6, 0), .018, 4); n = 6; [two_(k, [(-w / 2 + w * (i + .5) / n - .03, .59, .01), (-w / 2 + w * (i + .5) / n + .03, .59, .01), (-w / 2 + w * (i + .5) / n + .045, .42, .03), (-w / 2 + w * (i + .5) / n, .3, .03), (-w / 2 + w * (i + .5) / n - .045, .42, .03)], (0xd8d2c4, 0xc4bcae)[i % 2]) for i in range(n)]
def salzhauf(k, p, r=.24, h=.3): lat(k, [(r, 0), (r * .62, h * .55), (r * .2, h * .95), (0, h)], [SALZ, 0xffffff, SALZ], 9, p, k.R(), jit=.05)
def laub(k, p, w, d): x, y, z = p; bx(k, IS2, p, (w + .06, .06, d + .06)); beet(k, (x, y + .045, z), w, d, max(3, round(w / .22)), 0, (0xf08aa0, 0x7fae4a, IS, 0x6a9a44, SAF), IS2)
def campo(k, p, w, d, linien=2):
    """Platz aus grauem Trachyt mit weißen Steinbändern"""
    pfl(k, p, w, d, PF, PF2, .42); x, _, z = p; [k.add([(x + e * w * .5 * q - .035, .068, z + d / 2), (x + e * w * .5 * q + .035, .068, z + d / 2), (x + e * w * .5 * q + .035, .068, z - d / 2), (x + e * w * .5 * q - .035, .068, z - d / 2)], [(0, 1, 2, 3)], IS) for q in ((.55, .94) if linien == 2 else (.94,)) for e in (1, -1)]; [k.add([(x - w * .47, .069, z + e * d * .47 + .035), (x + w * .47, .069, z + e * d * .47 + .035), (x + w * .47, .069, z + e * d * .47 - .035), (x - w * .47, .069, z + e * d * .47 - .035)], [(0, 1, 2, 3)], IS) for e in (1, -1)]
# ====================================================================== Haupthallen (4 × 4)
def hall_0_40(k):                                                       # Fischerdorf der Lagune: großes Pfahlhaus mit steilem Schilfdach, Nebenhütte, Priel mit Kahn und Steg, Netze, Fischgestell
    bod(k, 5.85, 5.85, GND); casone(k, (-.35, 0, -1.35), 2.7, .72, 1.35, 0, 1.35, 0, (-.85, .85), True, .3, True); [bx(k, HO, (-.35, 0, .2 - i * .16), (.7, .1 + i * .1, .17)) for i in range(3)]
    casone(k, (2.05, 0, -1.55), .95, .52, .85, 0, .85, 0, (), True); casone(k, (-2.2, 0, .45), .85, .48, .8, PI / 2, .78, 0, (), False)
    becken(k, (.95, 0, 1.0), 2.5, .85, 0, HO); kahn(k, (1.45, .09, .98), PI / 2 + .1, 1.05, HO2); kahn(k, (.2, .09, 1.05), -PI / 2 + .1, .8, HO, False, False); [pfahl(k, (x, 0, z), .95, .04) for x, z in ((-.42, .55), (2.33, .5), (2.33, 1.5))]
    net(k, (2.0, 0, -.35), 1.1, .7, -.1, 0xd9cba4, SAF); fischgestell(k, (.95, 0, -.25), .1); fischgestell(k, (-2.0, 0, 1.75), .5); feuerstelle(k, (-.85, 0, 1.25)); [flecht(k, a, b) for a, b in (((-2.6, 2.4), (-1.0, 2.4)), ((1.0, 2.4), (2.6, 2.4)))]
    venez(k, (-1.15, 0, 1.5), 2.4); venez(k, (-.65, 0, 1.6), -2.6, IS, T, 1., 'schiffer'); venez(k, (.65, 0, 1.95), .3, T, IS, 1., 'dame'); [bar(k, (x, 0, z), 1., HO, T) for x, z in ((-1.95, -.45), (-1.7, -.3))]; [korb(k, (x, 0, z), 1.1, c) for x, z, c in ((.35, 1.85, STEEL), (.1, 1.9, 0xe08a6a))]; [k.tube(0x8aa04e, [(x + d, 0, z), (x + d * 1.6, .34, z + d)], [.014, .006], 3) for x, z in ((2.55, .1), (2.6, 1.9), (-2.55, -.6)) for d in (-.07, 0, .07)]
    [fahne(k, (e * .95, 0, 2.55), 1.9) for e in (1, -1)]; k.mark('smoke', (-.85, .4, 1.25)); k.mark('spots', (0, 0, 2.5), PI)
def hall_1_40(k):                                                       # Fondaco: Handelspalast der frühen Republik, offene Halle unten, lange Fensterreihe oben, zwei Ecktürme, Seitenflügel, Hof mit Brunnenkopf und Löwensäule
    bod(k, 5.85, 5.85, GND); campo(k, (0, 0, .75), 3.3, 2.7)
    with k.at((0, 0, -1.65)):
        bx(k, ZB, (0, 0, -.18), (3.3, 1.5, 1.05)); bx(k, DUNK, (0, .05, .35), (3.2, .66, .02)); loggia(k, (0, 0, .62), 3.3, .74, .14, 7, art=lambda w, h: rundP(w, h, 6)); bx(k, ZB, (0, .74, .5), (3.3, .76, .4)); bx(k, IS, (0, .72, .5), (3.36, .05, .5), ohne=()); bx(k, HO, (0, .02, .48), (3.2, .04, .28))
        polifora(k, (0, .92, .7), 6, .2, .36); [fen(k, (e * x, .95, .7), .16, .34) for e in (1, -1) for x in (.98, 1.38)]; [fen(k, (x, y, -.705), .16, .34, PI) for x in (-1.35, -.8, -.27, .27, .8, 1.35) for y in (.22, .95)]; bx(k, IS, (0, .72, -.18), (3.35, .04, 1.1), ohne=()); walm(k, (0, 1.5, 0), 3.3, 1.4, .5); [kamin(k, (x, 1.72, -.3), .66) for x in (-1.0, 1.0)]
        for e in (1, -1): haus(k, (e * 2.05, 0, .05), .86, 2.05, 1.35, 0, ZB, 3, 0, (0,), None, .4, q=.2); kamin(k, (e * 2.3, 2.2, -.2), .55, .9, PU)
    for e in (1, -1): haus(k, (e * 2.25, 0, .62), 1.7, .95, .85, -e * PI / 2, PU, 1, 0, (-.5, .5), 0., .36, eck=False)
    vera(k, (0, 0, .85), 1.1); saeule(k, (-1.15, 0, 1.75), 1.25); saeule(k, (1.15, 0, 1.75), 1.25, 'mann'); [kuebel(k, (e * 1.5, 0, -.65), 1.1) for e in (1, -1)]; bude(k, (-1.2, 0, .35), 1, .5); [ballen(k, (x, 0, z), 1.) for x, z in ((1.15, .2), (1.42, .35), (1.25, .5))]; [bar(k, (x, 0, z), .9, HO, T) for x, z in ((1.05, -.2), (1.3, -.12))]
    venez(k, (.5, 0, 1.4), .5); venez(k, (-.45, 0, 1.55), 1.2, KAR, T, 1., 'dame'); venez(k, (.7, 0, .3), 2., SW, T); [pfahl(k, (e * .62, 0, 2.55), 1.15) for e in (1, -1)]; [fahne(k, (e * 2.1, 0, 2.5), 1.9) for e in (1, -1)]; [lampe(k, (e * 1.55, 0, 2.55), .66) for e in (1, -1)]; k.mark('spots', (0, 0, 2.6), PI)
def hall_2_40(k):                                                       # Dogenpalast: zwei Loggien, darüber die rosa Rautenwand mit Altan und Blattzinnen, dahinter Bleikuppeln und Campanile; vorn Molo mit Löwensäulen, Kanal, Brücke und Gondeln
    bod(k, 5.9, 5.9, GND, 22); campo(k, (0, 0, .35), 4.9, 1.75); X0, Z0, W, DD = -.55, -1.35, 3.9, 1.7
    with k.at((X0, 0, Z0)):
        bx(k, IS3, (0, 0, 0), (W + .1, .06, DD + .1)); bx(k, ZB, (0, .06, -.14), (W - .02, 1.3, DD - .3)); bx(k, DUNK, (0, .08, DD / 2 - .28), (W - .12, .66, .02)); loggia(k, (0, .06, DD / 2 - .08), W, .72, .15, 9, o=.8, art=kielP); bx(k, IS, (0, .78, .02), (W + .06, .05, DD + .06), ohne=()); bx(k, DUNK, (0, .84, DD / 2 - .24), (W - .12, .5, .02)); [bx(k, GLOW, (-W / 2 + W * (i + .5) / 9, .86, DD / 2 - .225), (.16, .3, .01), m='g') for i in (1, 3, 5, 7)]
        loggia(k, (0, .83, DD / 2 - .08), W, .42, .13, 18, o=.72, oh=.9, art=kielP, saeulen=False); fries(k, W, DD / 2 - .012, 1.33, 18, .072); bx(k, IS, (0, 1.25, DD / 2 - .085), (W, .17, .14), ohne=(0,)); bx(k, IS, (0, 1.42, 0), (W + .06, .05, DD + .06), ohne=()); m = 26; [bx(k, IS, (-W / 2 + W * (i + .5) / m, .83, DD / 2 + .0), (.025, .13, .025)) for i in range(m)]; bx(k, IS, (0, .95, DD / 2 + .0), (W + .04, .025, .04), ohne=())
        bx(k, RP, (0, 1.47, 0), (W, .92, DD)); rauten(k, (0, 1.47, DD / 2), W, .88); [rauten(k, (e * W / 2, 1.47, 0), DD, .88, e * PI / 2, .24) for e in (1, -1)]; rauten(k, (0, 1.47, -DD / 2), W, .88, PI, .28); [fen(k, (x, 1.62, DD / 2 + .004), .26, .52) for x in (-1.6, -1.02, 1.02, 1.6)]; [fen(k, (x, 1.62, -DD / 2 - .004), .24, .5, PI) for x in (-1.5, -.75, 0, .75, 1.5)]; [fen(k, (e * (W / 2 + .004), 1.62, z), .24, .5, e * PI / 2) for e in (1, -1) for z in (-.45, .4)]
        polifora(k, (0, 1.56, DD / 2 + .004), 3, .24, .42); tafel(k, (0, 2.22, DD / 2 + .01), .34); [pl(k, IS, (e * .47, 1.45, DD / 2), (.06, 1.05, .05)) for e in (1, -1)]; [k.cone(IS, (e * .47, 2.5, DD / 2 + .025), .045, .24, 4) for e in (1, -1)]
        bx(k, IS, (0, 2.39, 0), (W + .1, .06, DD + .1), ohne=()); bx(k, T, (0, 2.31, 0), (W + .03, .08, DD + .03), ohne=(0, 1)); blattzinnen(k, W + .04, DD + .04, 2.45, IS, .2); walm(k, (0, 2.42, 0), W - .4, DD - .4, .4, .05, br=(0, .3, 1.), S=(BL, tint(BL, 1.12), BL2))
        for r, x, q in ((PI, 0, W), (PI / 2, W / 2, DD), (-PI / 2, -W / 2, DD)):                                             # Rück- und Seitenwände der beiden unteren Geschosse
            n = 6 if q == W else 2; o = (DD if q == W else W) / 2 - .01 + (0 if q == W else .01)
            with k.at((0, 0, 0), r): [fen(k, (-q / 2 + q * (i + .5) / n, y, o if q != W else .99), .2, .38, 0) for i in range(n) for y in (.24, .92)] if q == W else [fen(k, (-.4 + i * .6, y, W / 2 - .01), .2, .38, 0) for i in range(2) for y in (.24, .92)]
    campanile(k, (2.15, 0, -1.95), .72, 2.75, .46, .85)
    with k.at((2.12, 0, -.75)): bx(k, IS, (0, 0, 0), (1.25, 1.05, .95)); bx(k, IS3, (0, 0, 0), (1.31, .1, 1.01)); [(bild(k, KAR if i % 2 else GOLD, [(-.4 + i * .4 + a, b) for a, b in rundP(.34, .72)], .478), bild(k, HO2, [(-.4 + i * .4 + a, b) for a, b in rundP(.22, .5)], .486)) for i in range(3)]; [vi(k, IS, [(-.4 + i * .4 - .2, 1.05), (-.4 + i * .4 + .2, 1.05), (-.4 + i * .4 + .15, 1.18), (-.4 + i * .4, 1.32), (-.4 + i * .4 - .15, 1.18)], .47) for i in range(3)]; [vi(k, T, [(-.4 + i * .4 - .13, 1.07), (-.4 + i * .4 + .13, 1.07), (-.4 + i * .4, 1.22)], .476) for i in range(3)]; bx(k, IS2, (0, 1.05, 0), (1.29, .04, .97), ohne=()); [fen(k, (.625, .3, z), .16, .4, PI / 2) for z in (-.22, .22)]; [fen(k, (x, .3, -.475), .16, .4, PI) for x in (-.3, .3)]; kuppel(k, (0, 1.09, -.05), .4, .52, .16, 12); [kuppel(k, (e * .45, 1.09, .2), .16, .22, .08, 8, False) for e in (1, -1)]
    becken(k, (-1.55, 0, 1.95), 2.3, .72); becken(k, (1.55, 0, 1.95), 2.3, .72); gondel(k, (-1.45, .12, 1.95), PI / 2, .95); gondel(k, (1.75, .12, 1.98), -PI / 2 + .06, .95, True, True); [pfahl(k, (x, 0, 1.52), 1.05, .045) for x in (-2.55, -.75, .75, 2.55)]; bx(k, IS, (0, 0, 1.95), (.8, .1, 1.5)); [bx(k, IS2, (e * .37, .1, 1.95), (.06, .14, 1.3)) for e in (1, -1)]; [bx(k, T, (e * .37, .24, 1.95), (.08, .03, 1.34), ohne=()) for e in (1, -1)]
    saeule(k, (-1.55, 0, .85), 1.35, 'loewe', 1.1); saeule(k, (1.35, 0, .85), 1.35, 'mann'); [behang(k, (X0 + e * .72, 2.12, Z0 + DD / 2 + .03), .24, .6) for e in (1, -1)]; venez(k, (.3, .06, .55), .4, KAR, GOLD); venez(k, (-.35, .06, .75), -.3, T, SW); venez(k, (.75, .06, .25), 1.2, T, IS, 1., 'dame'); venez(k, (0, .1, 1.7), 0, SW, T); [lampe(k, (e * .62, 0, 2.62), .6) for e in (1, -1)]; [fahne(k, (e * 2.35, 0, 1.05), 2.1) for e in (1, -1)]; k.mark('spots', (0, 0, 2.8), PI)
# ====================================================================== Wohnhäuser (2 × 2)
def fhome_40_0(k):                                                      # a: Casone mit Kahn auf Böcken und Fischgestell
    bod(k, 2.85, 2.85, GND); casone(k, (-.2, 0, -.5), 1.55, .58, .95, 0, 1.0, -.1, (-.52, .4), rauch=True); fischgestell(k, (.95, 0, .35), -.4, .6); [k.beam(HO2, (-.55 + x, 0, .85 + e * .13), (-.55 + x, .24, .85 - e * .1), .04, .04, 0) for x in (-.25, .3) for e in (1, -1)]; kahn(k, (-.5, .24, .85), PI / 2, .95, HO, False, False); korb(k, (.35, 0, .85), 1., STEEL); venez(k, (.2, 0, .5), .5, T, KAR, .95, 'schiffer'); fahne(k, (1.2, 0, 1.05), 1.2)
def fhome_40_0_b(k):                                                    # b: Pfahlhaus über dem Priel, Steg, Reuse, Netz
    bod(k, 2.85, 2.85, GND); becken(k, (0, 0, .15), 2.1, 1.5, 0, HO2); casone(k, (-.05, .05, -.3), 1.2, .52, .8, 0, .88, .1, (-.38,), True, .42); [k.rod(HO2, (.22 + e * .1, .08, .72), (.22 + e * .1, .5, .42), .02, 4) for e in (1, -1)]; [k.rod(HO, (.12, .16 + i * .1, .67 - i * .07), (.32, .16 + i * .1, .67 - i * .07), .014, 4) for i in range(4)]; kahn(k, (-.45, .09, .62), PI / 2 + .15, .8, HO2); net(k, (.85, 0, 1.15), .7, .55, -.3, 0xd9cba4, SAF); pfahl(k, (-1.12, 0, .98), .8, .038); venez(k, (.35, 0, 1.2), .2, IS, T, .95, 'schiffer'); fahne(k, (-1.2, 0, -.95), 1.3)
def fhome_40_0_c(k):                                                    # c: Haus des Salzsieders: Salzgärten, weiße Haufen, Schieber
    bod(k, 2.85, 2.85, GND); casone(k, (-.45, 0, -.7), 1.25, .52, .75, 0, .82, .25, (-.28,))
    for x, z, w in ((-.65, .35, .8), (.3, .35, .8), (-.65, .95, .8), (.3, .95, .8)): bx(k, 0x9fd6d2 if (x > 0) == (z > .5) else 0xe9efe9, (x, .03, z), (w, .035, .46)); [bx(k, HO, (x, 0, z + e * .26), (w + .1, .1, .05)) for e in (1, -1)]; [bx(k, HO, (x + e * (w / 2 + .03), 0, z), (.05, .1, .52)) for e in (1, -1)]
    [salzhauf(k, (x, 0, z), r, h) for x, z, r, h in ((.75, -.7, .3, .36), (1.12, -.45, .22, .26), (.62, -.32, .18, .2))]; [salzhauf(k, (x, .06, z), .1, .12) for x, z in ((-.8, .3), (-.45, .4), (.45, 1.0))]; venez(k, (.05, .04, .66), -.9, T, IS, .95, 'schiffer'); k.rod(HO, (.02, .3, .68), (-.4, .08, .5), .012, 4); fahne(k, (1.2, 0, .95), 1.2)
def fhome_40_1(k):                                                      # a: Bürgerhaus: Backstein, dreiteiliges Saalfenster, Trichterkamin, Brunnenkopf
    bod(k, 2.9, 2.9, GND); haus(k, (-.1, 0, -.5), 1.85, 1.35, 1.2, 0, ZB, 2, 3, (-.68, .68), 0., .44, (), ((.55, -.25), (-.62, -.3)), rauch=True); vera(k, (.72, 0, .75), .82); [kuebel(k, (x, 0, .32), .9) for x in (-.5, .35)]; venez(k, (.05, 0, .85), .3, KAR, T, .95, 'dame'); flecht(k, (-1.25, .95), (-.6, .95), .2); laub(k, (-.9, 0, .65), .55, .35); fahne(k, (1.2, 0, 1.1), 1.4)
def fhome_40_1_b(k):                                                    # b: Glasbläserei von Murano: Kuppelofen, Werkbank, bunte Gefäße, Haus mit Schaufenster
    bod(k, 2.9, 2.9, GND); haus(k, (.4, 0, -.65), 1.4, 1.15, .95, 0, PU, 2, 2, (), .3, .38, (-.45, .45), ((.75, -.6),), eck=False); pl(k, IS, (-.02, .2, -.175), (.42, .32, .03)); [glas(k, (-.13 + i * .11, .235, -.12), c, i, .8) for i, c in enumerate((GLA, SAF, KAR))]; bx(k, HO, (-.02, .2, -.12), (.46, .03, .12), ohne=())
    with k.at((-.8, 0, -.35)): lat(k, [(.46, 0), (.45, .12), (.4, .12), (.4, .34), (.3, .58), (.12, .72), (.12, .8)], [IS3, IS3, ZB, ZB3, ZB, IS], 10, cap=DUNK); lat(k, [(.405, .24), (.403, .32)], T, 10, cap=False, m='t')
    for a in (-.7, .1, .9):
        with k.at((-.8, .12, -.35), a): bild(k, IS2, rundP(.24, .24, 4), .4); bild(k, EMBER, rundP(.16, .19, 4), .408, 'g')
    k.mark('smoke', (-.8, .95, -.35)); k.mark('fire', (-.8, .3, .1)); bx(k, HO, (.3, .28, .75), (.95, .045, .36), ohne=()); [bx(k, HO2, (.3 + e * .4, 0, .75), (.05, .28, .3)) for e in (1, -1)]; [glas(k, (-.08 + i * .125, .325, .72 + .1 * (i % 2)), c, i % 3, 1.05) for i, c in enumerate((GLA, KAR, 0x5fb06a, BLAU, SAF, 0xd46a9a, GLA))]; venez(k, (-.4, 0, .55), 2.6, T, IS, .95); k.rod(IRON, (-.38, .3, .5), (-.65, .32, .02), .012, 4); k.ball(0xffa84a, (-.66, .32, 0), .05, 0, m='g'); fahne(k, (-1.2, 0, .95), 1.4)
def fhome_40_1_c(k):                                                    # c: Buntes Fischerhaus von Burano in Spielerfarbe, Wäscheleine, Kahn mit bemaltem Segel im Becken
    bod(k, 2.9, 2.9, GND); haus(k, (-.65, 0, -.65), .95, 1.2, 1.0, 0, T, 2, 0, (-.22, .24), None, .36, (), ((.2, -.1),), eck=False); haus(k, (.42, 0, -.75), 1.12, .95, .8, 0, PU, 1, 0, (-.32,), .2, .34, (), ((-.25, -.05),), eck=False, laden=True)
    becken(k, (.1, 0, .85), 1.9, .6); kahn(k, (.3, .09, .85), PI / 2, .95, HO2, True); [pfahl(k, (x, 0, .45), .75, .036) for x in (-.9, 1.1)]; [k.rod(HO, (x, 0, z), (x, .85, z), .02, 4) for x, z in ((-1.25, .2), (-.35, .2))]; k.rod(ROPE, (-1.25, .82, .2), (-.35, .82, .2), .008, 3); [two_(k, [(x, .82, .2), (x + .15, .82, .2), (x + .15, .55, .22), (x, .55, .22)], c) for x, c in ((-1.18, IS), (-.98, SAF), (-.78, IS), (-.58, KAR))]; venez(k, (.65, 0, .1), .4, IS, KAR, .95, 'dame'); fahne(k, (-1.2, 0, 1.2), 1.4)
def fhome_40_2(k):                                                      # a: Goldenes Haus: weiße Kanalfront mit zwei Loggien übereinander links und Eckturm rechts, Blattzinnen, Gondel vor der Tür
    bod(k, 2.95, 2.95, GND)
    with k.at((0, 0, -.6)):
        W, D_ = 2.1, 1.15; bx(k, ZB, (0, 0, -.12), (W, 1.75, D_ - .24)); bx(k, IS3, (0, 0, 0), (W + .06, .1, D_ + .06)); bx(k, DUNK, (-.36, .05, D_ / 2 - .2), (1.32, 1.6, .02)); z = D_ / 2 - .06
        for j, (y, h, n) in enumerate(((.05, .5, 3), (.62, .5, 5), (1.17, .5, 5))): loggia(k, (-.36, y, z), 1.38, h, .12, n, o=.78, oh=.9, art=kielP, saeulen=j == 0); bx(k, IS, (-.36, y + h, z), (1.44, .06, .2), ohne=())
        [qd(k, GLOW, (-.92 + i * .28, y, D_ / 2 - .185), (.15, .28), 'g') for i in range(5) for y in (.68, 1.23)]; [(bx(k, IS, (-.36, y + .1, z + .07), (1.4, .02, .025), ohne=()), [bx(k, IS, (-1.03 + i * .134, y, z + .07), (.018, .1, .018)) for i in range(11)]) for y in (.68, 1.23)]; [(qd(k, T, (-.36, y - .1, z + .088), (.5, .2)), qd(k, GOLD, (-.36, y - .1, z + .092), (.5, .02))) for y in (.68, 1.23)]
        bx(k, IS, (.69, .05, z - .1), (.74, 1.7, .32)); rauten(k, (.69, 1.2, z + .06), .7, .5, 0, .16); [fen(k, (.69, y, z + .064), .17, .32, 0, RP2 if y > 1 else GOLD) for y in (.18, .72, 1.27)]; bx(k, IS, (0, 1.75, 0), (W + .1, .06, D_ + .1), ohne=()); bx(k, T, (0, 1.67, -.12), (W + .02, .08, D_ - .22), ohne=(0, 1)); qd(k, T, (0, 1.68, D_ / 2 + .004), (W, .06)); blattzinnen(k, W + .04, D_ + .04, 1.81, IS, .2); walm(k, (0, 1.78, 0), W - .3, D_ - .28, .3, .02)
        [fen(k, (x, y, -D_ / 2), .16, .34, PI) for x in (-.7, 0, .7) for y in (.2, .75, 1.28)]; [fen(k, (e * W / 2, y, -.2), .16, .34, e * PI / 2) for e in (1, -1) for y in (.2, .75, 1.28)]; kamin(k, (.55, 1.95, -.3), .55)
    becken(k, (0, 0, .75), 2.3, .55); gondel(k, (-.25, .12, .76), PI / 2, .88); [pfahl(k, (x, 0, .3), .95, .042) for x in (-1.1, -.5, .75)]; venez(k, (.55, 0, 1.2), .2, SW, T); lampe(k, (-.6, 0, 1.22), .5); fahne(k, (1.28, 0, 1.15), 1.4)
def fhome_40_2_b(k):                                                    # b: Roter Palast mit Dachterrasse, vierteiligem Saalfenster, zwei Trichterkaminen und Garten
    bod(k, 2.95, 2.95, GND); haus(k, (0, 0, -.55), 2.1, 1.7, 1.25, 0, PU2, 3, 0, (-.78, .78), None, .46, (), ((-.75, -.25), (.8, -.25))); tor(k, (0, 0, .075), .32, .5); [polifora(k, (0, y, .075), 4, .19, .3, tuch_=y > 1) for y in (.7, 1.26)]; altana(k, (.1, 2.02, -.5), .95, .62, .26); campo(k, (0, 0, .85), 1.9, .75, 1); [laub(k, (e * 1.05, 0, .75), .4, .6) for e in (1, -1)]; [kuebel(k, (e * .4, 0, .3), .95) for e in (1, -1)]; [zypresse(k, (e * 1.25, 0, .2), .85) for e in (1, -1)]; venez(k, (.3, .06, .85), .3, KAR, T, .95, 'dame'); venez(k, (0, .06, .95), -.5, T, SW, .95); fahne(k, (-1.28, 0, 1.25), 1.5)
def bovolo(k, p, r=.4, h=2.1, n=12):
    """Wendeltreppenturm: aufsteigende weiße Rundbögen um einen Backsteinzylinder, Bleihaube"""
    with k.at(p):
        lat(k, [(r * 1.08, 0), (r * 1.06, .1), (r * .8, .1), (r * .8, h)], [IS3, IS3, ZB2], n, cap=ZB2); st = 3; H = (h - .3) / st; a = lambda i: i / n * TAU; q = lambda i, rr, y: (math.sin(a(i)) * rr, y, math.cos(a(i)) * rr)
        for s in range(st):
            for i in range(n):
                y0 = .1 + H * (s + i / n); y1 = .1 + H * (s + (i + 1) / n); k.add([q(i, r, y0), q(i + 1, r, y1), q(i + 1, r, y1 + .13), q(i, r, y0 + .13)], [(0, 1, 2, 3)], IS, jit=.02); k.add([q(i, r, y0 + .13), q(i + 1, r, y1 + .13), q(i + 1, r * .8, y1 + .13), q(i, r * .8, y0 + .13)], [(0, 1, 2, 3)], T if s % 2 == 0 or True else IS, 't', jit=.02)
                yt = min(h, y0 + H - .13), min(h, y1 + H - .13); k.rod(IS, q(i, r * .97, y0 + .1), q(i, r * .97, yt[0] + .02), .022, 4)
                k.add([q(i, r, yt[0]), q(i, r, yt[0] + .14 if s < st - 1 else h), q(i + 1, r, yt[1] + .14 if s < st - 1 else h), q(i + 1, r, yt[1]), q(i + .5, r, (yt[0] + yt[1]) / 2 + .1)], [(4, 1, 0), (4, 3, 2), (4, 2, 1)], ZB, jit=.03) if yt[1] < h - .01 else None
        lat(k, [(r * 1.12, h), (r * 1.12, h + .07)], IS, n, cap=IS2); lat(k, [(r * 1.02, h + .07), (r * .98, h + .16), (r * .7, h + .36), (r * .25, h + .47), (0, h + .5)], [T, BL, BL2, BL], n); k.rod(GOLD, (0, h + .48, 0), (0, h + .68, 0), .012, 4); k.ball(GOLD, (0, h + .68, 0), .035, 0)
def fhome_40_2_c(k):                                                    # c: Haus des Kaufherrn mit Wendeltreppenturm (Bovolo), Ladebogen, Waren der Levante
    bod(k, 2.95, 2.95, GND); haus(k, (.3, 0, -.65), 1.75, 1.6, 1.1, 0, ZB, 3, 3, (.62,), None, .42, (-.62,), ((.65, -.2),)); rtor(k, (.15, 0, -.1), .42, .42, 0, T); [fen(k, (x, .73, -.1), .15, .27) for x in (0, .3)]; bovolo(k, (-.88, 0, -.3), .4, 1.85); campo(k, (.1, 0, .75), 2.1, .85, 1); [ballen(k, (x, .05, z), 1.) for x, z in ((.7, .45), (.98, .55), (.82, .75))]; [bar(k, (x, .05, z), .9, HO, T) for x, z in ((.35, .3), (.12, .32))]; crt(k, (-.35, .05, .6), .26, .2, SAF); nag(k, (-.55, .05, .95), PI / 2 + .3, 0x9a8a7a, .9); venez(k, (.35, .05, .95), .4, SW, KAR); fahne(k, (1.3, 0, 1.1), 1.5)
# ====================================================================== Volksbau: Arsenal
def galeere(k, p, ry=0, s=1., fertig=True):
    """Galeerenrumpf auf dem Schlitten: Spanten, Planken in Spielerfarbe oben, Sporn, Kiel auf Stapelhölzern"""
    with k.at(p, ry, s):
        U_ = [(-1.35, .35, .72), (-1.05, .7, .6), (-.5, .97, .53), (.1, 1., .52), (.65, .8, .55), (1.05, .42, .62), (1.3, .04, .72)]; w = .36; R = lambda z, b, y: [(w * b, y, z), (w * b * 1.0, y - .13, z), (w * b * .78, y - .3, z * .985), (0.02, .1, z * .95)]; V = [R(*u) for u in U_]
        for e in (1, -1):
            for i in range(6):
                for j in range(3): a, b, c, d = V[i][j], V[i][j + 1], V[i + 1][j + 1], V[i + 1][j]; Q = [(e * x, y, z) for x, y, z in (a, b, c, d)]; cc = T if j == 0 else (HO, tint(HO, 1.2))[(i + j) % 2]; k.add(Q, [(0, 1, 2, 3) if e > 0 else (3, 2, 1, 0)], cc, mt(cc), jit=.04)
            k.tube(GOLD, [(e * v[0][0], v[0][1] + .01, v[0][2]) for v in V], .017, 4)
        k.add([(e * V[i][0][0] * .92, V[i][0][1] - .08, V[i][0][2]) for i in range(6) for e in (-1, 1)], [(2 * i + 2, 2 * i + 3, 2 * i + 1, 2 * i) for i in range(5)], CUT); [bx(k, HO2, (0, .47, -1.0 + i * .28), (.58 - abs(i - 3) * .03, .035, .07), ohne=()) for i in range(7)]; k.add([(x, y, -1.35) for x, y in ((-w * .35, .72), (w * .35, .72), (w * .27, .42), (0, .1), (-w * .27, .42))], [(0, 1, 2, 3, 4)], HO2)
        k.rod(HO2, (0, .6, 1.2), (0, .72, 1.72), .05, 5, .4); k.cone(GOLD, (0, .71, 1.69), .03, .14, 5, (PI / 2 - .2, 0, 0)); k.beam(HO2, (0, .08, -1.3), (0, .08, 1.22), .06, .08, 0)
        if fertig: loewe(k, (0, .66, 1.02), 0, .4); k.rod(HO, (0, .5, .1), (0, 1.0, .1), .035, 6)
        [bx(k, HOD, (0, 0, z), (.5, .07, .1)) for z in (-1.0, -.4, .2, .8)]; [k.beam(HO2, (e * .5, 0, z), (e * .3, .34, z), .045, .045, 0) for e in (1, -1) for z in (-.8, 0, .75)]
def uniq_40(k):                                                         # Arsenal: Tor mit zwei Uhrentürmen, weißem Triumphbogen und Löwe, daneben die überdachte Helling mit einer Galeere auf dem Schlitten, dahinter Gießofen und Seilerei; steht ganz auf trockenem Boden
    bod(k, 4.45, 4.45, GND, 22); campo(k, (-1.15, 0, 1.55), 1.9, .95, 1)
    with k.at((-1.15, 0, .8)):                                          # Tor
        for e in (1, -1):
            with k.at((e * .72, 0, 0)):
                bx(k, IS3, (0, 0, 0), (.62, .16, .62)); bx(k, ZB, (0, .16, 0), (.54, 1.84, .54)); ecken(k, .54, 1.84, .54, IS, .07, .16); [bx(k, IS, (0, y, 0), (.58, .04, .58), ohne=()) for y in (.95, 1.5)]; bx(k, IS, (0, 2.0, 0), (.66, .06, .66), ohne=()); bx(k, T, (0, 1.92, 0), (.57, .08, .57), ohne=(0, 1)); schwalben(k, .64, .64, 2.06, ZB, .19); bx(k, PF2, (0, 2.06, 0), (.42, .015, .42))
                with k.at((0, 1.72, .271)): rng(k, IS, (0, 0, 0), .17, .02, 12); disc(k, BLAU, (0, 0, .026), .14, 12); [k.beam(GOLD, (0, 0, .034), (math.sin(a) * l, math.cos(a) * l, .034), .02, .008, 0) for a, l in ((.6 * e, .11), (3.6, .08))]
                behang(k, (0, 1.42, .275), .26, .55); [fen(k, (0, y, -.27), .14, .3, PI) for y in (.4, 1.05, 1.58)]; [fen(k, (e * .27, y, 0), .14, .3, e * PI / 2) for y in (.4, 1.05)]
        bogenwand(k, (0, 0, 0), .92, 1.12, .4, rundP(.56, .86, 8), IS, rand=T); [(lat(k, [(.055, 0), (.045, .06), (.04, .74), (.065, .82)], IS2, 7, (e * .38, .04, .25), cap=IS), bx(k, IS3, (e * .38, 0, .25), (.14, .05, .14))) for e in (1, -1)]; bx(k, IS, (0, .88, .16), (.96, .08, .32), ohne=()); bx(k, IS, (0, 1.12, 0), (.94, .06, .46), ohne=()); bx(k, IS, (0, 1.18, 0), (.88, .42, .36)); qd(k, T, (0, 1.21, .186), (.72, .37)); loewenbild(k, (-.02, 1.22, .19), .36)
        with k.at((0, 0, 0), PI): qd(k, T, (0, 1.21, .186), (.72, .37)); loewenbild(k, (0, 1.22, .19), .36)
        bx(k, IS, (0, 1.6, 0), (.96, .05, .44), ohne=()); V = [(-.48, 1.65, .2), (.48, 1.65, .2), (0, 1.9, .2), (-.48, 1.65, -.2), (.48, 1.65, -.2), (0, 1.9, -.2)]; k.add(V, [(0, 1, 2), (4, 3, 5), (1, 4, 5, 2), (3, 0, 2, 5)], IS); vi(k, GOLD, [(-.06, 1.69), (.06, 1.69), (.0, 1.79)], .205); k.ball(GOLD, (0, 1.96, 0), .05, 0)
        for e in (1, -1): bx(k, IS2, (e * .62, 0, .62), (.24, .26, .42)); loewe(k, (e * .62, .26, .6), 0, .62, IS, False)     # die beiden Steinlöwen
        with k.at((0, 0, -.12)): [bx(k, HO2, (e * .33, 0, -.12), (.05, .62, .3)) for e in (1, -1)]
    with k.at((1.08, 0, -.9)):                                         # überdachte Helling
        W, DD, H = 1.75, 2.3, 1.22; n = 4
        for e in (1, -1): [bx(k, ZB, (e * W / 2, 0, -DD / 2 + DD * i / n), (.17, H, .17)) for i in range(n + 1)]; [bx(k, IS, (e * W / 2, H * .62, -DD / 2 + DD * i / n), (.21, .05, .21), ohne=()) for i in range(n + 1)]; [bogenwand(k, (e * W / 2, H * .62 + .05, -DD / 2 + DD * (i + .5) / n), DD / n - .17, H * .38 - .05, .12, [(-.2, 0), (-.19, .1), (-.12, .2), (0, .24), (.12, .2), (.19, .1), (.2, 0)], ZB, PI / 2, ()) for i in range(n)]; bx(k, IS, (e * W / 2, H, 0), (.2, .05, DD + .2), ohne=())
        [k.beam(HO, (-W / 2, H - .04, z), (W / 2, H - .04, z), .06, .07, 0) for z in (-1.1, -.4, .3, .9)]; [k.beam(HO, (e * W / 2, H, z), (0, H + .5, z), .05, .06, 0) for e in (1, -1) for z in (-.6, .3, 1.1)]; bx(k, ZB, (0, 0, -DD / 2), (W - .1, H, .12)); [fen(k, (x, .4, -DD / 2 - .06), .2, .44, PI) for x in (-.5, 0, .5)]; satteld(k, (0, H + .05, 0), DD, W + .1, .55, .14, PI / 2, .19, gc=ZB, giebel=False)
        with k.at((0, 0, -DD / 2), PI): vi(k, ZB, [(-W / 2 - .04, H + .03), (W / 2 + .04, H + .03), (0, H + .58)], .06)
        with k.at((0, 0, DD / 2)): bx(k, IS, (0, H - .02, 0), (W + .12, .1, .1), ohne=()); vi(k, ZB, [(-W / 2, H + .08), (W / 2, H + .08), (0, H + .57)], .0); vi(k, ZB, [(0, H + .57), (W / 2, H + .08), (-W / 2, H + .08)], -.002); tafel(k, (0, H + .1, .0), .26)
        [k.beam(HOD, (e * .26, .03, -.95), (e * .26, .03, 2.75), .07, .06, 0) for e in (1, -1)]; [bx(k, HO2, (0, 0, -.9 + i * .45), (.75, .035, .09)) for i in range(9)]; galeere(k, (0, .03, .82), 0, 1.06)
    with k.at((-1.35, 0, -1.4)):                                        # Gießerei mit Ofen
        bx(k, ZB, (0, 0, 0), (1.45, .92, .95)); bx(k, IS3, (0, 0, 0), (1.51, .1, 1.01)); ecken(k, 1.45, .92, .95); [(bild(k, IS, [(x + a, b) for a, b in rundP(.42, .62)], .478), bild(k, 0x3a1c14, [(x + a, b) for a, b in rundP(.32, .55)], .486)) for x in (-.4, .4)]; k.ball(EMBER, (-.4, .1, .5), (.12, .09, .03), 0, .1, m='g'); bild(k, 0xff9a3a, [(.4 + a, b) for a, b in rundP(.2, .34)], .492, 'g'); [fen(k, (x, .3, -.475), .16, .32, PI) for x in (-.42, .06)]; [fen(k, (-.725, .3, 0), .16, .32, -PI / 2)]; bx(k, T, (0, .83, 0), (1.47, .06, .97), ohne=(0, 1)); walm(k, (0, .92, 0), 1.45, .95, .36, .1)
        with k.at((.62, 0, -.42)): bx(k, ZB2, (0, 0, 0), (.36, 1.2, .34)); lat(k, [(.17, 1.2), (.14, 1.72), (.2, 1.74), (.16, 1.78), (.3, 2.06), (.3, 2.16), (.18, 2.18)], [ZB, IS, ZB, ZB, T, T], 8, ph=PI / 8, cap=DUNK); k.mark('smoke', (0, 2.25, 0))
        k.mark('fire', (.4, .2, .55))
    kanone(k, (-1.75, 0, -.35), .5, .95); [k.rod(BRONZE, (-1.1 + i * .16, .07, -.55), (-1.1 + i * .16, .07, .02), .055, 7, .75) for i in range(3)]; [k.ball(IRON, (-.6 + x * .13, .065 + y, -.35 + z * .12), .062, 0) for x, y, z in ((0, 0, 0), (1, 0, 0), (0, 0, 1), (1, 0, 1), (.5, .1, .5))]; mauer(k, (-2.12, .55), (-2.12, -1.1), .6, .16)
    stp(k, (.05, 0, 1.6), 2, 3, .6, .06, PI / 2, 0x9a7048, HO); setzschild(k, (-.12, 0, 1.1), .1, .8); venez(k, (-1.15, .06, 1.6), 0, T, SW); venez(k, (.3, 0, 1.15), 1.4, IS, KAR); venez(k, (1.85, 0, 1.35), -1.8, T, KAR)
    with k.at((1.95, 0, 1.75), .4, 1, -1.2): k.rod(IRON, (0, 0, 0), (0, .5, 0), .025, 5); k.tube(IRON, [(-.2, .12, 0), (-.1, .0, 0), (0, -.03, 0), (.1, .0, 0), (.2, .12, 0)], .024, 4); k.rod(HO2, (-.16, .44, 0), (.16, .44, 0), .022, 4)
    [fahne(k, (x, 0, z), 1.9) for x, z in ((-2.05, 1.95), (.35, 2.0))]; k.mark('spots', (-1.15, 0, 2.05), PI)
# ====================================================================== Höfe (3 × 3)
def rundgiebel(k, p, w=1.2, h=.5, d=.2, c=IS, rad_=T):
    """Halbrunder Giebel der Bruderschaftshäuser mit Fächer in Spielerfarbe"""
    with k.at(p):
        n = 8; P = [(math.cos(i / n * PI) * w / 2, math.sin(i / n * PI) * h) for i in range(n + 1)]; vi(k, c, P, d / 2); k.add([(x, y, -d / 2) for x, y in P], [tuple(range(n + 1))[::-1]], c, jit=.01); k.add([(x, y, z) for z in (d / 2, -d / 2) for x, y in P], [(i, n + 1 + i, n + 2 + i, i + 1) for i in range(n)], IS2, jit=.02)
        for i in range(n): a = P[i]; b = P[i + 1]; cc = rad_ if i % 2 == 0 else IS; vi(k, cc, [(a[0] * .2, a[1] * .2 + .015), (a[0] * .8, a[1] * .8 + .015), (b[0] * .8, b[1] * .8 + .015), (b[0] * .2, b[1] * .2 + .015)], d / 2 + .006)
        k.ball(GOLD, (0, h + .06, 0), .055, 0)
def uebungsplatz(k, p, w=1.8, d=1.2):
    with k.at(p): sand(k, (0, 0, 0), w, d, 0xd6bf92); [bx(k, IS2, (0, 0, e * (d / 2 + .04)), (w + .16, .09, .08)) for e in (1, -1)]; [bx(k, IS2, (e * (w / 2 + .04), 0, 0), (.08, .09, d)) for e in (1, -1)]; [pfahl(k, (x * (w / 2 + .04), 0, z * (d / 2 + .04)), .5, .034) for x in (1, -1) for z in (1, -1)]
def n40_barracks_0(k):                                                  # Aufgebot der Lagune: langes Casone, Setzschilde, Übungspuppen
    bod(k, 4.45, 4.45, GND); casone(k, (-.4, 0, -1.35), 2.6, .7, 1.05, 0, 1.15, 0, (-.85, .85), rauch=True); uebungsplatz(k, (0, 0, .7), 2.0, 1.2); venez(k, (-.3, .06, .7), PI / 2); venez(k, (.2, .06, .7), -PI / 2, KAR, T); [puppe(k, (x, 0, z), r) for x, z, r in ((1.35, -.45, -.2), (1.8, -.2, -.3))]; stand_(k, (-1.75, 0, .55), PI / 2, .9, 'spear', 5, HO2); [setzschild(k, (1.65, 0, .5 + i * .5), -PI / 2 + .2, .85) for i in range(3)]; flecht(k, (-2.0, 1.9), (-.7, 1.9), .3); flecht(k, (.7, 1.9), (2.0, 1.9), .3); kiefer(k, (1.7, 0, -1.55), 1.05); [fahne(k, (e * .72, 0, 2.0), 1.7) for e in (1, -1)]; k.mark('spots', (0, 0, 1.85), PI)
def n40_barracks_1(k):                                                  # Haus der Schützenbruderschaft: weiße Schaufront mit drei runden Giebeln, Exerzierplatz mit Setzschildwand
    bod(k, 4.45, 4.45, GND); haus(k, (0, 0, -1.45), 3.7, 1.35, 1.15, 0, ZB, 2, 0, (-1.55, 1.55), None, .42, (), ((-1.35, -.2), (1.35, -.2)))
    with k.at((0, 0, -.86)): bx(k, IS, (0, 0, 0), (2.6, 1.5, .16)); bx(k, IS3, (0, 0, 0), (2.66, .1, .22)); bx(k, IS2, (0, .72, 0), (2.66, .06, .22), ohne=()); [pl(k, KAR if i % 2 else BL2, (x, .84, .08), (.3, .5, .012)) for i, x in enumerate((-1.05, -.45, .45, 1.05))]; [fen(k, (x, .9, .09), .18, .36) for x in (-1.05, -.45, .45, 1.05)]; [lat(k, [(.045, 0), (.038, .1), (.034, .6), (.055, .66)], IS2, 6, (x, .08, .12), cap=IS) for x in (-1.27, -.78, .78, 1.27)]; tor(k, (0, 0, .08), .42, .56); tafel(k, (0, .86, .08), .4); bx(k, IS, (0, 1.5, 0), (2.7, .06, .24), ohne=()); rundgiebel(k, (0, 1.56, 0), 1.15, .56); [rundgiebel(k, (e * .95, 1.56, 0), .72, .36) for e in (1, -1)]; [rtor(k, (e * .9, .06, .08), .26, .44, 0, T) for e in (1, -1)]
    uebungsplatz(k, (0, 0, .75), 2.1, 1.2); [setzschild(k, (-.55 + i * .55, .06, .5), 0, .85) for i in range(3)]; [venez(k, (-.55 + i * .55, .06, .85), PI, T, (STEEL, KAR, STEEL)[i]) for i in range(3)]; stand_(k, (-1.8, 0, .6), PI / 2, .9, 'spear', 5, HO2); [puppe(k, (1.75, 0, z), -PI / 2) for z in (.35, .95)]; [lampe(k, (e * 1.45, 0, -.45)) for e in (1, -1)]; [fahne(k, (e * 1.95, 0, 1.75), 1.8) for e in (1, -1)]; k.mark('spots', (0, 0, 1.8), PI)
def armbrust(k, p, ry=0, s=1.):
    """Große Übungsarmbrust auf Bock"""
    with k.at(p, ry, s): [k.beam(HO2, (e * .16, 0, z), (0, .42, 0), .04, .04, 0) for e, z in ((1, .1), (-1, .1), (0, -.22))]; k.beam(HO, (0, .43, -.34), (0, .47, .4), .07, .07, 0); k.tube(STEEL, [(-.38, .47, .14), (-.2, .47, .3), (0, .47, .35), (.2, .47, .3), (.38, .47, .14)], .022, 4); [k.rod(ROPE, (e * .38, .47, .14), (0, .48, -.1), .008, 3) for e in (1, -1)]; k.rod(T, (0, .5, -.05), (0, .52, .42), .013, 4, m='t'); k.cone(STEEL, (0, .52, .4), .025, .09, 4, (PI / 2, 0, 0))
def n40_range_0(k):                                                     # Schießbahn: Scheiben vor dem Flechtzaun, Schilfdach auf Pfosten
    bod(k, 4.45, 4.45, GND); flecht(k, (-2.0, -1.85), (.8, -1.85), .85); [target(k, (x, 0, -1.45), 0, 1.05) for x in (-1.6, -.85, -.1)]; casone(k, (1.45, 0, -1.35), .95, .55, .8, 0, .82, 0, ()); [k.rod(HO, (-.95 + x * .7, 0, .95 + z * .4), (-.95 + x * .7, .72, .95 + z * .4), .04, 5) for x in (1, -1) for z in (1, -1)]; schilf(k, (-.95, .78, .95), 1.45, .85, .62, .16); armbrust(k, (.35, 0, .35), PI, 1.1); [venez(k, (x, 0, .1), PI, c, h) for x, c, h in ((-1.5, T, KAR), (-.7, KAR, T))]; stand_(k, (1.75, 0, .3), -PI / 2, .8, 'bow', 4, HO2); setzschild(k, (.85, 0, 1.1), -.3, .9); [korb(k, (x, 0, 1.45), 1., None) for x in (.35, .6)]; kiefer(k, (1.8, 0, 1.3), .85); fahne(k, (0, 0, 1.85), 1.6); k.mark('spots', (.3, 0, 1.75), PI)
def n40_range_1(k):                                                     # Bersaglio: Schützenhof mit Backsteinmauer, offener Loggia und Altan
    bod(k, 4.45, 4.45, GND); mauer(k, (-2.1, -1.9), (.75, -1.9), 1.0, .2); [(lambda x: [k.st.append(k.st[-1] @ Matrix.Translation((x, 0, -2.0)) @ Matrix.Rotation(PI, 4, 'Y')), bild(k, IS, rundP(.46, .72), .012), bild(k, ZB2, rundP(.36, .64), .02), k.st.pop()])(x) for x in (-1.75, -1.0, -.25, .45)]; [target(k, (x, 0, -1.5), 0, 1.1) for x in (-1.65, -.85, -.05)]; haus(k, (1.45, 0, -1.3), 1.2, 1.55, 1.2, 0, ZB, 2, 3, (), 0., .4, (), ((.3, -.25),), q=.19)
    with k.at((-.55, 0, .9)):
        for r in (0, PI):
            with k.at((0, 0, 0), r): loggia(k, (0, .06, .42), 2.7, .74, .13, 5, art=kielP)
        bx(k, IS3, (0, 0, 0), (2.85, .06, 1.05)); bx(k, IS, (0, .8, 0), (2.8, .05, 1.0), ohne=()); bx(k, T, (0, .85, 0), (2.74, .07, .94), ohne=(0,)); walm(k, (0, .93, 0), 2.7, .92, .4)
    [venez(k, (x, 0, -.15), PI, c, h) for x, c, h in ((-1.6, T, STEEL), (-.8, KAR, T), (0, T, STEEL))]; [setzschild(k, (x, 0, -.55), PI, .85) for x in (-1.6, 0)]; armbrust(k, (1.2, 0, .1), PI + .2, 1.1); stand_(k, (1.8, 0, .75), -PI / 2, .8, 'bow', 4, HO2); kuebel(k, (1.35, 0, 1.35), 1.1); [fahne(k, (e * 1.98, 0, 1.85), 1.7) for e in (1, -1)]; k.mark('spots', (.3, 0, 1.95), PI)
def n40_stable_0(k):                                                    # Pferch unter Schilfdach, Pferde der Stradioten
    bod(k, 4.45, 4.45, GND); bx(k, KA, (0, 0, -1.95), (3.5, .75, .14)); bx(k, KA2, (0, 0, -1.95), (3.56, .1, .2)); [rfen(k, (x, .3, -2.02), .18, .2, PI) for x in (-1.2, 0, 1.2)]; [bx(k, KA, (e * 1.7, 0, -1.5), (.14, .75, .8)) for e in (1, -1)]; [k.rod(HO, (x, 0, -.8), (x, .84, -.8), .05, 6) for x in (-1.7, -.57, .57, 1.7)]; bx(k, HO2, (0, .8, -.8), (3.6, .07, .08), ohne=()); schilf(k, (0, .88, -1.38), 3.5, 1.2, .85, .2)
    nag(k, (-1.15, 0, -1.2), .1, 0x7a4a30); nag(k, (0, 0, -1.2), -.1, 0xd9cdbc); nag(k, (1.15, 0, -1.2), .1, 0x3c2c28); [flecht(k, a, b, .34) for a, b in (((-2.0, -.7), (-2.0, 1.85)), ((2.0, 1.85), (2.0, -.7)), ((-2.0, 1.85), (-.55, 1.85)), ((.55, 1.85), (2.0, 1.85)))]; nag(k, (-.85, 0, .8), .9, 0x8f5c3a); nag(k, (.95, 0, .95), -.8, 0xb58a64); trough(k, (.3, 0, .1), 0, 1.0, HO2); [hayb(k, (x, 0, 1.45), .2) for x in (-1.5, -1.2)]; venez(k, (.1, 0, 1.0), -1.); karre(k, (1.45, 0, .1), .6, 'hay', HO); [fahne(k, (e * .62, 0, 1.95), 1.6) for e in (1, -1)]; k.mark('spots', (0, 0, 2.0), PI)
def n40_stable_1(k):                                                    # Marstall: lange Backsteinhalle mit weißen Bögen, Mittelgiebel mit Löwe, Reitplatz
    bod(k, 4.45, 4.45, GND); bx(k, ZB, (0, 0, -1.92), (4.0, 1.0, .16)); [fen(k, (x, .34, -2.0), .18, .36, PI) for x in (-1.6, -.8, 0, .8, 1.6)]; [bx(k, ZB, (e * 1.93, 0, -1.45), (.14, 1.0, .85)) for e in (1, -1)]; [fen(k, (e * 2.0, .34, -1.45), .18, .36, e * PI / 2) for e in (1, -1)]; loggia(k, (0, 0, -.98), 4.0, 1.0, .18, 5, c=ZB, rand=IS, o=.76, oh=.84, art=lambda w, h: rundP(w, h, 8)); bx(k, IS, (0, 1.0, -1.45), (4.08, .05, 1.14), ohne=()); bx(k, T, (0, .92, -1.45), (4.03, .07, 1.09), ohne=(0, 1)); [bx(k, ZB2, (x, 0, -1.5), (.08, .95, .8)) for x in (-1.2, -.4, .4, 1.2)]
    walm(k, (0, 1.05, -1.45), 4.0, 1.08, .44)
    with k.at((0, 0, -.94)): bx(k, IS, (0, 1.0, .02), (1.0, .5, .16)); tafel(k, (0, 1.04, .1), .34); vi(k, IS, [(-.55, 1.5), (.55, 1.5), (0, 1.8)], .1); k.add([(-.55, 1.5, -.06), (.55, 1.5, -.06), (0, 1.8, -.06)], [(2, 1, 0)], IS); k.add([(-.55, 1.5, .1), (0, 1.8, .1), (0, 1.8, -.06), (-.55, 1.5, -.06), (.55, 1.5, .1), (.55, 1.5, -.06)], [(0, 1, 2, 3), (1, 4, 5, 2)], IS2); k.ball(GOLD, (0, 1.85, .02), .05, 0)
    [nag(k, (x, 0, -1.2), 0, c) for x, c in ((-1.6, 0x7a4a30), (-.8, 0xd9cdbc), (.8, 0x3c2c28), (1.6, 0x9a6a44))]; uebungsplatz(k, (0, 0, .75), 2.6, 1.5); nag(k, (-.6, .06, .7), 1.2, 0xe4dccd, 1.05); nag(k, (.75, .06, .9), -.9, 0x54382a, 1.05); venez(k, (.05, .06, .85), 1.5); trough(k, (1.75, 0, .5), PI / 2, .9, IS2); [hayb(k, (-1.8, y, z), r) for y, z, r in ((0, .3, .2), (0, .65, .1), (.24, .48, .3))]; [fahne(k, (e * 2.0, 0, 1.8), 1.8) for e in (1, -1)]; k.mark('spots', (0, 0, 1.95), PI)
def n40_market_0(k):                                                    # Fischmarkt am Priel: Kähne mit bemalten Segeln, Stände, Körbe
    bod(k, 4.45, 4.45, GND); becken(k, (0, 0, -1.4), 3.6, .95, 0, HO); kahn(k, (-1.05, .09, -1.35), PI / 2, 1.25, HO2, True); kahn(k, (.75, .09, -1.45), -PI / 2, 1.2, HO, True); [pfahl(k, (x, 0, -.8), .95) for x in (-1.9, 0, 1.9)]; [bude(k, p, a, r) for p, a, r in (((-1.5, 0, .1), 0, .25), ((1.5, 0, .1), 1, -.25), ((-1.45, 0, 1.25), 3, .5))]; fischgestell(k, (1.55, 0, 1.2), -.4); [korb(k, (x, 0, z), 1.1, c) for x, z, c in ((-.35, .15, STEEL), (-.1, .3, 0xe08a6a), (.2, .15, SAF))]; [bar(k, (x, 0, z), .9, HO, T) for x, z in ((.55, -.4), (.8, -.35))]; venez(k, (-.45, 0, .85), 1.8, T, KAR); venez(k, (.35, 0, .8), -1.5, SAF, T, 1., 'dame'); venez(k, (.7, 0, 1.45), 2.6, IS, T, 1., 'schiffer'); [fahne(k, (e * 1.95, 0, 1.9), 1.6) for e in (1, -1)]; k.mark('spots', (.1, 0, 1.75), PI)
def n40_market_1(k):                                                    # Rialto: große weiße Brücke über das Kanalbecken, darauf zwei Reihen Läden mit Bogen in der Mitte, Gondel, Stände davor
    bod(k, 4.45, 4.45, GND); becken(k, (0, 0, -1.1), 1.75, 1.75)
    with k.at((0, 0, -1.1)):
        W, D_, H = 4.1, 1.3, .82; Y = lambda x: .1 + (H - .1) * max(0, 1 - abs(x) / (W / 2)) if abs(x) > .45 else .1 + (H - .1) * (1 - .45 / (W / 2)); n = 12; B = lambda x: .62 * math.sqrt(max(0, 1 - (x / .85) ** 2))
        for i in range(n):
            x0, x1 = -W / 2 + W * i / n, -W / 2 + W * (i + 1) / n; y0, y1 = Y(x0), Y(x1); u0, u1 = B(x0) if abs(x0) < .85 else 0, B(x1) if abs(x1) < .85 else 0
            for e in (1, -1): V = [(x0, u0, e * D_ / 2), (x1, u1, e * D_ / 2), (x1, y1, e * D_ / 2), (x0, y0, e * D_ / 2)]; k.add(V, [(0, 1, 2, 3) if e > 0 else (3, 2, 1, 0)], IS if i % 2 else tint(IS, .96), jit=.02)
            k.add([(x0, y0, D_ / 2), (x1, y1, D_ / 2), (x1, y1, -D_ / 2), (x0, y0, -D_ / 2)], [(0, 1, 2, 3)], PF if i % 2 else IS2, jit=.02); (u0 or u1) and k.add([(x0, u0, D_ / 2), (x1, u1, D_ / 2), (x1, u1, -D_ / 2), (x0, u0, -D_ / 2)], [(3, 2, 1, 0)], IS3)
        for e in (1, -1):
            P = [(x, Y(x), e * (D_ / 2 + .02)) for x in (-W / 2, -.45, .45, W / 2)]; [k.beam(IS, (a[0], a[1] + .02, a[2]), (b[0], b[1] + .02, b[2]), .06, .05, 0) for a, b in zip(P, P[1:])]; [k.beam(IS, (a[0], a[1] + .18, a[2]), (b[0], b[1] + .18, b[2]), .05, .05, 0) for a, b in zip(P, P[1:])]; [bx(k, IS, (x, Y(x), e * (D_ / 2 + .02)), (.03, .2, .03)) for x in [-W / 2 + W * i / 20 for i in range(21)]]; tafel(k, (e * 1.12, .12, D_ / 2 + .004), .26, sx=e); tafel(k, (e * 1.12, .12, -D_ / 2 - .004), .26, PI, sx=e)
            for i in range(3):                                          # Läden: treppen sich zur Mitte hoch
                x = e * (.72 + i * .46); y = Y(x + e * .2) - .02; h = .62 + (Y(x - e * .2) - Y(x + e * .2)); bx(k, IS, (x, y, 0), (.44, h, .62)); [(bild(k, HO2, [(x + a, y + h - .56 + b) for a, b in rundP(.32, .46, 6)], zz) if zz > 0 else None) for zz in (.318,)]; [bx(k, T, (x, y + h - .24, s * .37), (.4, .025, .16), (s * .5, 0, 0), ohne=()) for s in (1, -1)]
                with k.at((x, y + h - .56, -.318), PI): bild(k, HO2, rundP(.32, .46, 6), 0)
                with k.at((x, y + h, 0)): bx(k, IS2, (0, 0, 0), (.48, .035, .7), ohne=()); satteld(k, (0, .035, 0), .4, .62, .2, .05, 0, .15, (0, .3, 1.), giebel=True, gc=IS)
        with k.at((0, Y(0) - .02, 0)): loggia(k, (0, 0, .0), .94, .95, .72, 1, art=lambda w, h: rundP(w, h, 8), o=.66, oh=.86, saeulen=False, rand=T); bx(k, IS, (0, .95, 0), (1.02, .06, .8), ohne=()); [vi(k, IS, [(-.5, 1.01), (.5, 1.01), (0, 1.3)], .38)]; k.add([(-.5, 1.01, -.38), (.5, 1.01, -.38), (0, 1.3, -.38)], [(2, 1, 0)], IS); k.add([(-.5, 1.01, .38), (0, 1.3, .38), (0, 1.3, -.38), (-.5, 1.01, -.38), (.5, 1.01, .38), (.5, 1.01, -.38)], [(0, 1, 2, 3), (1, 4, 5, 2)], T, 't'); loewenbild(k, (0, 1.03, .385), .24); k.ball(GOLD, (0, 1.36, 0), .055, 0)
    gondel(k, (.1, .12, -.38), PI / 2 + .04, .95); [pfahl(k, (x, 0, .0), .9) for x in (-.95, .95)]; campo(k, (0, 0, 1.15), 3.4, 1.2); [bude(k, (x, 0, z), a, r) for x, z, a, r in ((-1.55, .75, 2, .35), (1.55, .75, 3, -.35))]; [ballen(k, (x, .05, 1.35), 1.) for x in (-.9, -.62)]; [korb(k, (x, .05, 1.4), 1., c) for x, c in ((.75, SAF), (1.0, 0xc8372f))]; venez(k, (-.3, .06, .85), 1.8, KAR, T, 1., 'dame'); venez(k, (.35, .06, .95), -1.5, SW, T); venez(k, (.6, .06, .7), 2.4, T, KAR); [fahne(k, (e * 2.02, 0, 1.75), 1.8) for e in (1, -1)]; k.mark('spots', (0, 0, 1.85), PI)
def kraeuter(k, p, w, d): x, y, z = p; bx(k, IS2, p, (w + .06, .06, d + .06)); beet(k, (x, y + .045, z), w, d, max(3, round(w / .22)), 0, (0x7fae4a, SAF, 0x9ac45c, 0xb48ad8, 0x5f9440), IS2)
def krug(k, p, c=IS, s=1.): lat(k, [(.06, 0), (.085, .06), (.06, .14), (.085, .2)], [c, T, c], 8, p, cap=BLAU, s=s)      # Apothekergefäß
def n40_temple_0(k):                                                    # Kräuterhaus der Lagune: Casone mit Heilzeichen, Beete, Destillierkessel
    bod(k, 4.45, 4.45, GND); casone(k, (.6, 0, -1.35), 2.0, .7, 1.05, 0, 1.1, 0, (-.62, .62), rauch=True); heil(k, (.6, .98, -.7), .14); [kraeuter(k, (e * 1.2, 0, z), 1.15, .5) for e in (1, -1) for z in (.35, 1.2)]; kiefer(k, (-1.5, 0, -1.4), 1.2); kessel(k, (-.75, 0, -.45), 1.1); venez(k, (-1.1, 0, -.35), .9, IS, T); venez(k, (.25, 0, .8), -1.2, IS, T, 1., 'dame'); [krug(k, (x, 0, -.4), IS, 1.1) for x in (1.75, 1.95)]; [fahne(k, (e * 1.95, 0, 1.9), 1.5) for e in (1, -1)]; k.mark('spots', (0, 0, 1.85), PI)
def n40_temple_1(k):                                                    # Spital: achteckiger weißer Kuppelbau mit mächtigen Voluten, zweite kleine Kuppel, Freitreppe, Kräutergärten
    bod(k, 4.45, 4.45, GND); bx(k, IS3, (0, 0, -1.05), (2.45, .1, 2.0)); bx(k, IS2, (0, .1, -1.05), (2.35, .1, 1.9)); stu(k, (0, 0, -.1), 1.1, 3, .13, .07, IS)
    with k.at((0, .2, -1.1)):
        r = .92; q = r * math.cos(PI / 8); lat(k, [(r * 1.05, 0), (r * 1.04, .08), (r, .08), (r, .8), (r * 1.06, .82), (r * 1.06, .88)], [IS3, IS3, IS, IS, IS], 8, ph=PI / 8, cap=IS2); lat(k, [(r * 1.008, .7), (r * 1.008, .79)], T, 8, ph=PI / 8, cap=False, m='t')
        for i in range(8):
            with k.at((0, 0, 0), i * PI / 4):
                if i: bild(k, IS2, rundP(.5, .66), q + .012); bild(k, GLOW, rundP(.3, .5), q + .02, 'g'); qd(k, IS2, (0, .02, q + .026), (.02, .46))
                [lat(k, [(.035, 0), (.03, .6), (.045, .66)], IS, 5, (e * .33, .08, q + .02), cap=IS) for e in (1, -1)]
                with k.at((0, .88, 0), PI / 8):                         # Volute
                    P = [(.6, 0), (.96, 0), (1.0, .08), (.98, .18), (.9, .22), (.84, .16), (.76, .22), (.7, .36), (.66, .5), (.58, .5)]; V = [(s * .055, y, z * r) for s in (1, -1) for z, y in P]; m = len(P); k.add(V, [tuple(range(m))[::-1], tuple(range(m, 2 * m))] + [(j, (j + 1) % m, m + (j + 1) % m, m + j) for j in range(m)], IS, jit=.02); disc(k, T, (0, .11, 1.0 * r + .002), .05, 7); k.cone(IS, (0, .22, .9 * r), .035, .2, 4)
        lat(k, [(r * .66, .88), (r * .66, 1.32)], IS, 8, ph=PI / 8, cap=False); [(lambda i: [k.st.append(k.st[-1] @ Matrix.Rotation(i * PI / 4, 4, 'Y')), bild(k, GLOW, [(a, 1.0 + b) for a, b in rundP(.15, .26, 4)], r * .66 * math.cos(PI / 8) + .008, 'g'), k.st.pop()])(i) for i in range(8)]; kuppel(k, (0, 1.32, 0), .66, .82, .06, 16)
        with k.at((0, 0, q - .04)): bx(k, IS, (0, 0, 0), (.86, 1.02, .24)); bild(k, T, rundP(.54, .84), .124); bild(k, IS, rundP(.46, .78), .13); bild(k, HO2, rundP(.34, .64), .136); qd(k, HOD, (0, 0, .14), (.014, .5)); vi(k, IS, [(-.48, 1.02), (.48, 1.02), (0, 1.3)], .13); [lat(k, [(.05, 0), (.04, .8), (.06, .86)], IS2, 6, (e * .36, .0, .16), cap=IS) for e in (1, -1)]; k.add([(-.48, 1.02, .13), (0, 1.3, .13), (0, 1.3, -.1), (-.48, 1.02, -.1), (.48, 1.02, .13), (.48, 1.02, -.1)], [(0, 1, 2, 3), (1, 4, 5, 2)], IS2); bx(k, IS, (0, 1.0, .02), (.98, .04, .28), ohne=()); heil(k, (0, 1.12, .135), .1)
    for e in (1, -1): [kraeuter(k, (e * 1.45, 0, z), .95, .45) for z in (.55, 1.25)]; zypresse(k, (e * 1.85, 0, -.2), 1.05); zypresse(k, (e * 1.8, 0, -1.05), 1.05)
    campo(k, (0, 0, .95), 1.5, 1.4, 1); vera(k, (0, 0, .85), .85); [krug(k, (.55, .06, .4 + i * .2), IS, 1.1) for i in range(2)]; venez(k, (-.5, .06, 1.2), .8, IS, T); venez(k, (.5, .06, 1.35), -.6, IS, T, 1., 'dame'); [fahne(k, (e * 1.0, 0, 1.98), 1.7) for e in (1, -1)]; k.mark('spots', (0, 0, 1.9), PI)
def balliste(k, p, ry=0, s=1.):
    """Schwere Standarmbrust auf Rädern"""
    with k.at(p, ry, s): [rad(k, (e * .3, .2, -.05), .2, PI / 2, c2=HO) for e in (1, -1)]; k.beam(HO, (0, .3, -.65), (0, .42, .55), .13, .1, 0); k.tube(STEEL, [(-.62, .42, .2), (-.34, .42, .42), (0, .42, .5), (.34, .42, .42), (.62, .42, .2)], .034, 5); [k.rod(ROPE, (e * .62, .42, .2), (0, .42, -.25), .012, 3) for e in (1, -1)]; bx(k, T, (0, .3, .1), (.2, .12, .26)); k.rod(HO2, (0, .42, -.2), (0, .5, .7), .02, 4); k.cone(IRON, (0, .5, .68), .04, .14, 4, (PI / 2 - .08, 0, 0)); k.rod(HO2, (-.22, .32, -.55), (.22, .32, -.55), .03, 5)
def n40_siege_0(k):                                                     # Zeughaus (Getto): Bogenhalle mit Treppengiebel-Mittelbau, Geschütze, Standarmbrust, Formgruben
    bod(k, 4.45, 4.45, GND); bx(k, ZB, (0, 0, -1.95), (3.9, 1.1, .16)); [fen(k, (x, .38, -2.03), .2, .4, PI) for x in (-1.5, -.75, 0, .75, 1.5)]; [bx(k, ZB, (e * 1.88, 0, -1.45), (.14, 1.1, .9)) for e in (1, -1)]; [fen(k, (e * 1.95, .38, -1.45), .2, .4, e * PI / 2) for e in (1, -1)]; loggia(k, (0, 0, -.92), 3.9, 1.1, .2, 4, c=ZB, rand=IS, o=.76, oh=.82, art=lambda w, h: rundP(w, h, 8)); bx(k, IS, (0, 1.1, -1.43), (4.0, .06, 1.22), ohne=()); bx(k, T, (0, 1.0, -1.43), (3.93, .09, 1.15), ohne=(0, 1)); [satteld(k, (x, 1.16, -1.43), 1.1, 1.9, .52, .05, PI / 2, .19, gc=ZB, eo=.05) for x in (-.97, .97)]; [(rng(k, IS, (x, 1.4, -.86), .13, .02, 8), disc(k, GLOW, (x, 1.4, -.835), .1, 8, 'g')) for x in (-.97, .97)]
    kamin(k, (0, 1.5, -1.5), .9, 1.7, ZB2, True); brt(k, (-1.45, 0, -1.4), 5, .5, .8, 0, CUT, HO); [rad(k, (x, .25, -1.35), .25, PI / 2 + .1, .2, HOD) for x in (.3, .75)]; kanone(k, (-1.0, 0, .35), .35, 1.35); balliste(k, (.75, 0, .35), -.25, 1.1); [k.rod(BRONZE, (1.5 + i * .17, .075, -.45), (1.5 + i * .17, .075, .25), .06, 7, .72) for i in range(3)]; [k.ball(IRON, (-1.75 + x * .14, .07 + y, 1.05 + z * .13), .07, 0) for x, y, z in ((0, 0, 0), (1, 0, 0), (0, 0, 1), (1, 0, 1), (.5, .11, .5))]; [bar(k, (x, 0, z), .9, HO, T) for x, z in ((-.1, 1.2), (.15, 1.3))]; venez(k, (-.35, 0, .85), -.8, T, KAR); venez(k, (1.35, 0, .95), -1.6, HO2, T); [fahne(k, (e * 1.95, 0, 1.75), 1.6) for e in (1, -1)]; k.mark('spots', (.2, 0, 1.75), PI)
# ====================================================================== kleine Bauten
def n40_tower_0(k):                                                     # Ausguck der Lagune: Pfahlturm mit Leiter, Schilfhaube, Feuerkorb
    bod(k, 2.85, 2.85, GND); P = [(x, z) for x in (1, -1) for z in (1, -1)]; [k.rod(HO2, (x * .52, 0, -.1 + z * .52), (x * .38, 2.35, -.1 + z * .38), .055, 6) for x, z in P]; [k.beam(HO, (x * .5, .2, -.1 + s * .5), (-x * .42, 1.35, -.1 + s * .42), .045, .045, 0) for x in (1, -1) for s in (1, -1)]; [k.beam(HO, (s * .5, .2, -.1 + x * .5), (s * .42, 1.35, -.1 - x * .42), .045, .045, 0) for x in (1, -1) for s in (1, -1)]; bx(k, KA, (0, 0, -.1), (.86, .62, .86)); bx(k, KA2, (0, 0, -.1), (.9, .09, .9)); qd(k, IS2, (0, 0, .335), (.36, .54)); qd(k, T, (0, 0, .34), (.28, .48)); [rfen(k, (0, .24, -.53), .14, .18, PI)]; [rfen(k, (e * .43, .24, -.1), .14, .18, e * PI / 2) for e in (1, -1)]; bx(k, HO, (0, 1.42, -.1), (1.14, .07, 1.14), ohne=())
    for a in range(4):
        with k.at((0, 1.49, -.1), a * PI / 2): bx(k, HO2, (0, .28, .52), (1.08, .04, .04), ohne=()); tuch(k, (0, .28, .525), 1.0, .27, 0, T, IS, 5)
    schilf(k, (0, 2.32, -.1), .85, .85, .75, .2); venez(k, (.12, 1.49, 0), .2, KAR, STEEL); ladder(k, (1.0, 0, .5), (.55, 1.42, .1)); net(k, (-.95, 0, .75), .75, .5, .3, 0xd9cba4, SAF); pfahl(k, (.75, 0, 1.05), .7); fahne(k, (-1.15, 0, -.95), 1.6); k.mark('spots', (0, 0, 1.15), PI)
def n40_tower_1(k):                                                     # Wachtturm als Campanile: Backstein, Wehrgang mit Schwalbenschwänzen, Glockenstube, grüner Helm
    bod(k, 2.85, 2.85, GND)
    with k.at((0, 0, -.15)):
        stumpf(k, IS3, (0, 0, 0), 1.5, 1.5, 1.24, 1.24, .42); bx(k, IS, (0, .42, 0), (1.28, .05, 1.28), ohne=()); bx(k, ZB, (0, .47, 0), (1.06, 1.0, 1.06)); ecken(k, 1.06, 1.0, 1.06, IS, .09, .47)
        for r in range(4):
            with k.at((0, 0, 0), r * PI / 2): [bx(k, IS, (x, 1.34, .57), (.07, .13, .12), ohne=()) for x in (-.45, -.15, .15, .45)]; r and fen(k, (0, .75, .53), .18, .4)
        bx(k, IS, (0, 1.47, 0), (1.32, .06, 1.32), ohne=()); bx(k, T, (0, 1.53, 0), (1.26, .1, 1.26), ohne=(0,)); schwalben(k, 1.3, 1.3, 1.6, ZB, .23); tor(k, (0, .42, .53), .26, .52); stu(k, (0, 0, .7), .6, 4, .11, .105, IS)
        campanile(k, (0, 1.55, 0), .56, .62, .36, .55)
    [setzschild(k, (e * .85, 0, .95), e * .15, .85) for e in (1, -1)]; venez(k, (.45, 0, 1.2), .2, T, STEEL); [fahne(k, (e * 1.15, 0, .35), 1.5) for e in (1, -1)]; k.mark('spots', (0, 0, 1.3), PI)
def schiavona(k, p, L=.34, ry=0):
    """Korbschwert, flach liegend"""
    with k.at(p, ry): bx(k, 0xdfe6ea, (0, 0, -L / 2), (.035, .012, L)); bx(k, GOLD, (0, -.002, .02), (.1, .02, .05)); bx(k, T, (0, 0, .08), (.025, .016, .07)); k.ball(GOLD, (0, .008, .13), .02, 0)
def n40_arms_0(k):                                                      # Waffenschmiede: Backsteinhalle mit offenen Bögen, großer Trichterkamin, Amboss, Korbschwerter, Setzschilde
    bod(k, 2.85, 2.85, GND); haus(k, (-.4, 0, -.75), 1.5, .95, .95, 0, ZB, 1, 0, (), None, .36, (), ()); [(bild(k, IS, [(x + a, b) for a, b in rundP(.5, .7)], -.27), bild(k, DUNK, [(x + a, b) for a, b in rundP(.38, .62)], -.262)) for x in (-.76, -.12)]; k.ball(EMBER, (-.76, .1, -.24), (.12, .06, .02), 0, .1, m='g')
    with k.at((.8, 0, -.65)): bx(k, IS3, (0, 0, 0), (.78, .1, .78)); bx(k, ZB, (0, .1, 0), (.7, .7, .7)); bx(k, IS, (0, .8, 0), (.76, .05, .76), ohne=()); lat(k, [(.26, .85), (.2, 1.3), (.26, 1.33), (.21, 1.38), (.4, 1.72), (.4, 1.86), (.26, 1.88)], [ZB, IS, ZB, ZB3, T, T], 8, ph=PI / 8, cap=DUNK); bild(k, IS, rundP(.42, .52), .356); bild(k, 0x3a1c14, rundP(.32, .45), .364); k.ball(EMBER, (0, .12, .37), (.12, .09, .03), 0, .1, m='g'); fen(k, (0, .2, -.35), .16, .32, PI); fen(k, (.35, .2, 0), .16, .32, PI / 2); k.mark('smoke', (0, 1.95, 0)); k.mark('fire', (0, .25, .42))
    bx(k, BARK, (.2, 0, .4), (.24, .24, .24)); bx(k, IRON, (.2, .24, .4), (.36, .08, .14)); k.cone(IRON, (.38, .28, .4), .045, .14, 5, (0, 0, -PI / 2)); bx(k, EMBER, (.15, .325, .4), (.3, .015, .04), m='g'); bx(k, HO, (-.75, .32, .65), (.9, .05, .38), ohne=()); [bx(k, HO2, (-.75 + x, 0, .65), (.05, .32, .3)) for x in (-.38, .38)]; [schiavona(k, (-1.08 + i * .17, .375, .72), .32) for i in range(5)]; setzschild(k, (.85, 0, .75), -.2, .85); venez(k, (.2, 0, .1), 0, HO2, T); fahne(k, (-1.2, 0, 1.15), 1.4); k.mark('spots', (0, 0, 1.15), PI)
def uhrblatt(k, r=.4):
    """Sternenuhr: blaues Blatt, goldene Tierkreisringe, 24 Marken, Sonnenzeiger"""
    rng(k, IS, (0, 0, 0), r * 1.18, .03, 16); disc(k, GOLD, (0, 0, .034), r * 1.06, 16); disc(k, BLAU, (0, 0, .038), r, 16); N = 12; [k.add([(math.sin(a) * r * .97 + math.cos(a) * d * .022, math.cos(a) * r * .97 - math.sin(a) * d * .022, .043) for a, d in ((i / N * TAU, -1), (i / N * TAU, 1))] + [(math.sin(i / N * TAU) * r * .78, math.cos(i / N * TAU) * r * .78, .043)], [(0, 2, 1)], GOLD, jit=0) for i in range(N)]; rng(k, GOLD, (0, 0, .03), r * .66, .015, 14); disc(k, 0x1f3a78, (0, 0, .048), r * .61, 14); [k.add([(x * r + dx * .02, y * r + dy * .02, .052) for dx, dy in ((0, -1), (1, 0), (0, 1), (-1, 0))], [(0, 1, 2, 3)], GOLD) for x, y in ((.3, .25), (-.32, .1), (-.1, -.38), (.25, -.3), (.05, .42))]
    k.beam(GOLD, (0, 0, .056), (r * .55, r * .62, .056), .03, .01, 0); rosette_(k, (r * .42, r * .47, .062), r * .15); k.ball(GOLD, (0, 0, .055), r * .13, 0)
def rosette_(k, p, r, c=GOLD): x, y, z = p; k.add([(x + math.sin(i / 16 * TAU) * r * (1 if i % 2 == 0 else .6), y + math.cos(i / 16 * TAU) * r * (1 if i % 2 == 0 else .6), z) for i in range(16)], [tuple(range(16))[::-1]], c, jit=0)
def mohr(k, p, ry=0, s=1.):
    """Bronzener Glockenschläger mit Hammer"""
    with k.at(p, ry, s): lat(k, [(.07, 0), (.09, .16), (.07, .3), (.03, .34)], 0x5f5236, 7); k.ball(0x5f5236, (0, .4, 0), .055, 0); k.rod(0x5f5236, (.06, .27, .02), (.05, .3, .17), .024, 4); k.rod(HO2, (.05, .28, .16), (.05, .4, .32), .013, 4); bx(k, IRON, (.05, .39, .31), (.05, .05, .1), ohne=())
def n40_know_0(k):                                                      # Uhrturm: großes blaues Sternenblatt, Löwentafel vor Sternenhimmel, zwei bronzene Glockenschläger, daneben die Bücherei mit Loggia
    bod(k, 2.85, 2.85, GND)
    with k.at((-.3, 0, -.5)):
        W, D_ = 1.02, .92; bogenwand(k, (0, 0, 0), W, .82, D_, rundP(.52, .66, 8), IS, rand=T); bx(k, IS, (0, .82, 0), (W + .08, .05, D_ + .08), ohne=()); bx(k, IS, (0, .87, 0), (W, 1.5, D_)); ecken(k, W, 1.5, D_, ZB3, .1, .87)
        with k.at((0, 1.38, D_ / 2)): uhrblatt(k, .37)
        bx(k, IS2, (0, 1.86, 0), (W + .06, .04, D_ + .06), ohne=()); qd(k, BLAU, (0, 1.93, D_ / 2 + .004), (.8, .38)); [k.add([(x + dx * .02, y + dy * .02, D_ / 2 + .008) for dx, dy in ((0, -1), (1, 0), (0, 1), (-1, 0))], [(0, 1, 2, 3)], GOLD) for x, y in ((-.33, 2.24), (-.35, 2.02), (.34, 2.22), (.33, 2.06), (.24, 2.27))]; loewenbild(k, (-.02, 1.95, D_ / 2 + .006), .33)
        with k.at((0, 1.38, -D_ / 2), PI): uhrblatt(k, .3)
        [fen(k, (e * W / 2, y, 0), .18, .4, e * PI / 2) for e in (1, -1) for y in (1.05, 1.88)]; fen(k, (0, 1.95, -D_ / 2), .18, .32, PI); bx(k, IS, (0, 2.37, 0), (W + .12, .06, D_ + .12), ohne=()); bx(k, T, (0, 2.43, 0), (W + .02, .05, D_ + .02), ohne=(0,)); [bx(k, IS, (x * W / 2, 2.43, z * D_ / 2), (.07, .2, .07)) for x in (1, -1) for z in (1, -1)]
        k.rod(HO2, (0, 2.43, 0), (0, 2.98, 0), .025, 5); lat(k, [(.17, 0), (.14, .06), (.12, .2), (.05, .28)], [GOLD, BRONZE, BRONZE], 9, (0, 2.6, 0)); k.ball(GOLD, (0, 3.02, 0), .045, 0); mohr(k, (.36, 2.48, 0), -PI / 2, .95); mohr(k, (-.36, 2.48, 0), PI / 2, .95)
    with k.at((.75, 0, -.6)): bx(k, PU, (0, 0, -.08), (1.02, 1.05, .7)); loggia(k, (0, 0, .33), 1.02, .56, .12, 3, art=lambda w, h: rundP(w, h, 6)); bx(k, DUNK, (0, .02, .272), (.98, .5, .01)); bx(k, PU, (0, .56, .32), (1.02, .49, .13)); polifora(k, (0, .66, .385), 3, .22, .26, balkon=False, pass_=False); [fen(k, (.51, y, -.1), .15, .28, PI / 2) for y in (.18, .66)]; [fen(k, (x, y, -.43), .15, .28, PI) for x in (-.22, .22) for y in (.18, .66)]; walm(k, (0, 1.05, -.02), 1.02, .82, .34, .1); kamin(k, (.25, 1.15, -.2), .5, .85)
    globus(k, (.75, 0, .55)); bx(k, HO, (-.55, .3, .75), (.6, .04, .34), ohne=()); [bx(k, HO2, (-.55 + e * .24, 0, .75), (.05, .3, .28)) for e in (1, -1)]; book(k, (-.55, .36, .75), .62, .1, .2, KAR); venez(k, (-.05, 0, .85), -1.1, SW, KAR); venez(k, (.35, 0, .85), 1.6, T, SW); fahne(k, (1.2, 0, 1.1), 1.5); k.mark('spots', (.1, 0, 1.25), PI)
def globus(k, p, s=1.):
    """Erdglobus im Messingring"""
    with k.at(p, 0, s): lat(k, [(.16, 0), (.12, .05), (.03, .08), (.03, .26)], HO2, 8, cap=False); k.ball(BLAU, (0, .48, 0), .2, 1); [k.blob(0x7fae4a, q, (.09, .07, .05), 0, .15) for q in ((.05, .52, .165), (-.1, .42, .14))]; k.tube(GOLD, [(math.sin(a) * .235, .48 + math.cos(a) * .235, 0) for a in [i / 10 * TAU for i in range(11)]], .016, 4)
def bastion(k, p, r=.75, h=.85, a0=0., c=ZB):
    """Pfeilspitzenbastion: geböschter weißer Fuß, Backstein, runder Kordon, Schießscharten mit Geschütz"""
    with k.at(p, a0):
        P = [(-.62, -.5), (-.95, .1), (0, 1.15), (.95, .1), (.62, -.5)]; q = lambda f, y: [(x * r * f, y, z * r * f) for x, z in P]; n = 5; R = [(1.12, 0, IS3), (1.0, h * .34, IS), (1.0, h * .4, c), (.95, h * .9, IS), (1.0, h * .94, IS), (1.0, h, None)]
        for (f, y, cc), (g, u, _) in zip(R, R[1:]): k.add(q(f, y) + q(g, u), [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)] + [(n - 1, 0, n, 2 * n - 1)], cc, mt(cc), jit=.03)
        k.add(q(1., h), [tuple(range(n))], PF, jit=.02); A = q(.93, h)
        for i in range(n - 1):
            a, b = V3(A[i]), V3(A[i + 1]); m = 2 if (b - a).length > .6 * r + .3 else 1; [k.beam(T if j % 2 == 0 else c, tuple(a.lerp(b, (j + .04) / (m * 2)) + V3((0, .07, 0))), tuple(a.lerp(b, (j + .72) / (m * 2)) + V3((0, .07, 0))), .11, .15, 0, m='t' if j % 2 == 0 else 'v') for j in range(m * 2)]
def n40_castle_0(k):                                                    # Seefestung: vier Pfeilspitzenbastionen, weißer Böschungsfuß, Löwentor, hoher Maschio mit Leuchtfeuer, Kaserne, Geschütze auf den Wällen
    bod(k, 6.0, 6.0, GND, 24); W = 1.95
    for x in (1, -1):
        for z in (1, -1): bastion(k, (x * W, 0, z * W), .86, 1.0, math.atan2(x, z)); kanone(k, (x * (W + .02), 1.0, z * (W + .02)), math.atan2(x, z), .85)
    for r, off in ((PI, 0), (PI / 2, 0), (-PI / 2, 0)):                 # Kurtinen
        with k.at((0, 0, 0), r): V = [(x, y, z) for x in (-1.6, 1.6) for y, z in ((0, W + .16), (.34, W + .05), (.98, W), (.98, W - .42), (0, W - .42))]; k.add(V, [(0, 5, 6, 1)], IS3); k.add(V, [(1, 6, 7, 2)], ZB, jit=.03); k.add(V, [(2, 7, 8, 3)], PF); k.add(V, [(3, 8, 9, 4)], ZB); bx(k, IS, (0, .86, W + .02), (3.0, .05, .08), ohne=()); bx(k, T, (0, .74, W + .03), (2.6, .07, .03), ohne=()); [fen(k, (x, .44, W + .045), .13, .2) for x in (-.8, 0, .8)] if r == PI else None
        with k.at((0, 0, 0), r), k.at((0, 0, W - .06)): schwalben(k, 2.5, .12, .98, ZB, .2, 'v')
    for e in (1, -1): bx(k, ZB, (e * 1.05, 0, W - .16), (.85, .98, .42)); bx(k, IS3, (e * 1.05, 0, W - .14), (.87, .34, .5)); bx(k, IS, (e * 1.05, .86, W + .06), (.85, .05, .08), ohne=()); qd(k, T, (e * 1.05, .7, W + .056), (.8, .08))
    [schwalb_(k, (e * 1.05, .98, W + .0), .8) for e in (1, -1)]
    with k.at((0, 0, W + .02)):                                         # Löwentor
        bogenwand(k, (0, 0, 0), 1.35, 1.3, .55, rundP(.66, .96, 8), IS, rand=T); [(bx(k, IS2, (e * .5, 0, .3), (.2, 1.16, .1)), [bx(k, IS3, (e * .5, .12 + i * .2, .31), (.23, .07, .1), ohne=()) for i in range(5)]) for e in (1, -1)]; bx(k, IS, (0, 1.16, .05), (1.45, .08, .62), ohne=()); bx(k, IS, (0, 1.3, 0), (1.05, .5, .45)); tafel(k, (0, 1.32, .225), .4); tafel(k, (0, 1.32, -.225), .4, PI); vi(k, IS, [(-.62, 1.8), (.62, 1.8), (0, 2.08)], .25); k.add([(-.62, 1.8, -.25), (.62, 1.8, -.25), (0, 2.08, -.25)], [(2, 1, 0)], IS); k.add([(-.62, 1.8, .25), (0, 2.08, .25), (0, 2.08, -.25), (-.62, 1.8, -.25), (.62, 1.8, .25), (.62, 1.8, -.25)], [(0, 1, 2, 3), (1, 4, 5, 2), (3, 5, 4, 0)], IS2); k.ball(GOLD, (0, 2.14, 0), .06, 0); [bx(k, HO2, (e * .36, .02, -.34), (.05, .8, .34)) for e in (1, -1)]
    with k.at((-.55, 0, -.75)):                                         # Maschio
        stumpf(k, IS3, (0, 0, 0), 1.5, 1.5, 1.26, 1.26, .45); bx(k, ZB, (0, .45, 0), (1.18, 1.75, 1.18)); ecken(k, 1.18, 1.75, 1.18, IS, .1, .45); [bx(k, IS, (0, y, 0), (1.22, .05, 1.22), ohne=()) for y in (.45, 1.3)]; [(lambda r: [k.st.append(k.st[-1] @ Matrix.Rotation(r * PI / 2, 4, 'Y')), [bx(k, IS, (x, 2.06, .63), (.08, .15, .13), ohne=()) for x in (-.48, -.16, .16, .48)], [fen(k, (x, 1.45, .59), .17, .38) for x in (-.27, .27)], fen(k, (0, .68, .59), .17, .38) if r else tor(k, (0, .45, .59), .28, .5), k.st.pop()])(r) for r in range(4)]; bx(k, IS, (0, 2.2, 0), (1.46, .06, 1.46), ohne=()); bx(k, T, (0, 2.26, 0), (1.4, .1, 1.4), ohne=(0,)); schwalben(k, 1.44, 1.44, 2.34, ZB, .24); bx(k, ZB, (0, 2.3, 0), (.62, .55, .62)); [(lambda r: [k.st.append(k.st[-1] @ Matrix.Rotation(r * PI / 2, 4, 'Y')), fen(k, (0, 2.42, .31), .16, .28), k.st.pop()])(r) for r in range(4)]; walm(k, (0, 2.85, 0), .62, .62, .35, .1, cw=.16); [k.ball(GOLD, (0, 3.25, 0), .05, 0)]; stu(k, (0, 0, .62), .6, 4, .12, .11, IS)
    haus(k, (1.05, 0, -.85), 1.25, .95, .95, 0, PU, 1, 0, (-.4, .4), 0., .36, (), ((.3, -.1),), eck=False); campo(k, (.15, 0, .7), 2.2, 1.5, 1); vera(k, (.75, .03, .65), .8); stand_(k, (-1.15, 0, .55), PI / 2, .8, 'spear', 5, HO2); [setzschild(k, (-.75 + i * .5, .06, 1.05), 0, .75) for i in range(2)]; [venez(k, (e * .42, 0, 2.55), 0, T, STEEL) for e in (1, -1)]; [fahne(k, (x, 0, z), 2.0) for x, z in ((-1.35, 1.35), (1.35, 1.35))]; k.mark('spots', (0, 0, 2.8), PI)
def schwalb_(k, p, w):
    with k.at(p): schwalben(k, w, .12, 0, ZB, .2, 'v')
def n40_store_0(k):                                                     # Salzmagazin: drei Backsteingiebel nebeneinander mit farbigen Bohlentoren, Salzberg, Fässer, Karren
    bod(k, 4.4, 2.9, GND)
    for i in range(3):
        x = -1.35 + i * 1.15; bx(k, ZB, (x, 0, -.6), (1.15, .78, 1.45)); satteld(k, (x, .78, -.6), 1.45, 1.15, .55, .02, PI / 2, .19, (0, .26, 1.), gc=ZB, eo=.05)
        with k.at((x, 0, .125)): [pl(k, IS, (e * .55, 0, 0), (.07, .8, .03)) for e in (1, -1)]; rtor(k, (0, 0, 0), .5, .6, 0, T); rng(k, IS, (0, .92, 0), .13, .02, 8); disc(k, GLOW, (0, .92, .026), .095, 8, 'g')
        with k.at((x, 0, -1.325), PI): fen(k, (0, .3, 0), .2, .36); rng(k, IS, (0, .92, 0), .12, .02, 8); disc(k, DUNK, (0, .92, .026), .09, 8)
    bx(k, IS3, (-.2, 0, -.6), (3.52, .1, 1.52)); [fen(k, (-.2 + e * 1.73, .28, z), .16, .32, e * PI / 2) for e in (1, -1) for z in (-.95, -.3)]; salzhauf(k, (1.95, 0, -.75), .34, .44); salzhauf(k, (1.82, 0, -.2), .24, .3); k.rod(HO, (1.75, .1, .0), (1.95, .55, -.2), .014, 4); [bar(k, (x, 0, z), 1., HO, T) for x, z in ((-1.85, .55), (-1.6, .62), (-1.75, .85))]; [sck(k, (x, 0, z), 1.1) for x, z in ((-.62, .45), (-.42, .5), (-.52, .7))]; karre(k, (.65, 0, .75), .15, (SALZ, 0xf0f4f4), HO); venez(k, (.05, 0, .8), 1.4, T, IS, 1., 'schiffer'); venez(k, (1.6, 0, .6), -1.9, KAR, T); [ballen(k, (x, 0, .95), .95) for x in (-1.1, -.85)]; fahne(k, (2.05, 0, 1.15), 1.6); k.mark('spots', (0, 0, 1.2), PI)
def n40_wood_0(k):                                                      # Squero: Bootswerft mit Holzhaus, Gondel auf Böcken, Bohlenstapel, Sägebock
    bod(k, 4.4, 2.9, GND); [bx(k, ZB, (-1.25 + x * .82, 0, -.75 + z * .42), (.14, .85, .14)) for x in (1, 0, -1) for z in (1, -1)]; [bx(k, HO if i % 2 else tint(HO, .88), (-2.03 + i * .195, 0, -1.2), (.185, .85, .05)) for i in range(9)]; bx(k, IS, (-1.25, .85, -.75), (1.86, .05, 1.06), ohne=()); satteld(k, (-1.25, .9, -.75), 1.75, 1.0, .5, .14, 0, .19, gc=HO); brt(k, (-1.35, 0, -.8), 6, .5, 1.1, 0, CUT, HO); kamin(k, (-.75, 1.15, -.9), .45, .9)
    with k.at((.45, 0, .45), -.2): [k.beam(HO2, (x + s * .16, 0, z), (x - s * .12, .3, z), .045, .045, 0) for x in (-.4, .4) for s in (1, -1) for z in (0,)]; gondel(k, (0, .42, 0), PI / 2, 1.05, False, False)
    stp(k, (1.35, 0, -.85), 3, 4, 1.4, .11, 0, 0x9a7048, HO)
    with k.at((-1.05, 0, .65)): [k.beam(HO2, (x + s * .14, 0, 0), (x - s * .12, .48, 0), .05, .05, 0) for x in (-.3, .3) for s in (1, -1)]; lg(k, (0, .32, 0), 1.0, .085, 0, HO)
    axe(k, (-.35, .1, .95), .4, .3, .55); venez(k, (-1.05, 0, .3), 0, T, KAR); venez(k, (.35, 0, .95), PI, IS, T); kessel(k, (1.35, 0, .55), .9, IRON, SW); kiefer(k, (1.95, 0, .25), 1.0); fahne(k, (-1.95, 0, 1.15), 1.5); k.mark('spots', (.4, 0, 1.2), PI)
def n40_stone_0(k):                                                     # Bruch von Istrienstein: weiße Bänke, Laufradkran, Löwenrohling, Steinmetz
    bod(k, 4.4, 2.9, GND)
    for x, z, w, h, d, c in ((-1.75, -1.0, .75, .7, .6, IS2), (-1.15, -1.1, .7, 1.15, .5, IS), (-.5, -1.1, .7, .85, .5, IS2), (-1.3, -.6, .8, .42, .4, IS), (-.55, -.65, .6, .28, .4, IS3), (.05, -1.1, .5, .45, .45, IS)): bx(k, c, (x, 0, z), (w, h, d), (0, k.R(-.08, .08), 0)); bx(k, tint(c, .82), (x, h * .5, z), (w + .012, .025, d + .012), ohne=(0, 1))
    with k.at((.85, 0, -.7)):                                           # Laufradkran
        [k.beam(HO2, (e * .3, 0, .22), (0, 1.15, 0), .06, .06, 0) for e in (1, -1)]; [k.beam(HO2, (e * .3, 0, -.45), (0, 1.15, 0), .06, .06, 0) for e in (1, -1)]; k.beam(HO, (0, .95, -.35), (0, 1.5, .75), .07, .07, 0); k.rod(ROPE, (0, 1.47, .72), (0, .68, .72), .012, 3); bx(k, IS, (0, .4, .72), (.32, .24, .26), ohne=()); bx(k, T, (0, .395, .72), (.06, .25, .27), ohne=())
        for s in (.17, -.17): k.tube(HO, [(s, .42 + math.cos(a) * .36, -.25 + math.sin(a) * .36) for a in [i / 10 * TAU for i in range(11)]], .028, 4); [k.rod(HO, (s, .42 - math.cos(a) * .34, -.25 - math.sin(a) * .34), (s, .42 + math.cos(a) * .34, -.25 + math.sin(a) * .34), .018, 4) for a in (0, PI / 2)]
        [bx(k, HO2, (0, .42 + math.cos(a) * .35 - .01, -.25 + math.sin(a) * .35), (.36, .02, .05), (a, 0, 0), ohne=()) for a in [i / 10 * TAU for i in range(10)]]
    [bx(k, c, (x, y, z), (.36, .22, .28), (0, r, 0)) for x, y, z, r, c in ((1.55, 0, -.85, .1, IS), (1.95, 0, -.8, -.1, IS2), (1.75, .22, -.82, .05, IS), (1.8, 0, -.4, .2, IS3))]; [k.rod(IS, (.1, .09, .45 + i * .2), (.9, .09, .45 + i * .2), .085, 8) for i in range(2)]; bx(k, HO, (-1.0, 0, .45), (.4, .2, .6)); loewe(k, (-1.0, .2, .45), 0, .7, IS); venez(k, (-.6, 0, .6), -1.4, T, KAR); venez(k, (-.1, 0, 0), .4, IS, T); k.rod(HO, (-.68, .32, .58), (-.82, .42, .5), .012, 4); [k.rock(IS2, (x, 0, z), .07, 6) for x, z in ((-.65, .1), (-1.5, .15), (-.45, 1.0))]; awn(k, (1.75, .85, .25), .8, .65, .14, 5, T, IS); [k.rod(HO, (x, 0, z), (x, .85 - .13 * (z > .5), z), .022, 4) for x in (1.38, 2.1) for z in (.27, .86)]; fahne(k, (-1.95, 0, 1.05), 1.6); k.mark('spots', (.0, 0, 1.2), PI)
def n40_harbor_0(k):                                                    # Kai mit Zollhaus: Ecktürmchen mit goldener Weltkugel und Fortuna, Bogenhalle, Ringelpfähle, Gondeln, Trabakel, Hebekran
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, GND)
    see(k); bx(k, IS3, (0, -.45, -.25), (4.35, .64, 1.05)); bx(k, IS, (0, .13, .24), (4.39, .08, .12), ohne=()); pfl(k, (0, 0, -.25), 4.25, .95, PF, PF2, .4, .205); [bx(k, (IS, IS2, IS3)[i % 3], (0, -.45, .33 + i * .13), (1.1, .54 - i * .11, .14)) for i in range(4)]; [steg(k, x, .62, .25, 2.7, (HO, tint(HO, .85)), HO2) for x in (-1.62, 1.62)]
    with k.at((-.55, 0, -1.85)):                                        # Zollhaus
        bx(k, ZB, (0, 0, -.08), (2.7, .92, .8)); bx(k, DUNK, (0, .05, .34), (2.6, .62, .01)); loggia(k, (0, 0, .42), 2.7, .72, .14, 6, art=lambda w, h: rundP(w, h, 6)); bx(k, IS, (0, .72, .3), (2.74, .2, .38), ohne=()); bx(k, T, (0, .8, .0), (2.76, .07, 1.0), ohne=(0, 1)); [fen(k, (x, .28, -.48), .17, .34, PI) for x in (-1.0, -.35, .35, 1.0)]; [fen(k, (-1.35, .28, -.1), .17, .34, -PI / 2)]; walm(k, (0, .92, 0), 2.7, .96, .4)
    with k.at((1.35, 0, -1.7)):                                         # Zollturm mit Weltkugel
        bx(k, IS3, (0, 0, 0), (1.06, .12, 1.06)); bx(k, IS, (0, .12, 0), (.96, 1.0, .96)); [(lambda r: [k.st.append(k.st[-1] @ Matrix.Rotation(r * PI / 2, 4, 'Y')), [(lat(k, [(.05, .12), (.042, .9), (.065, .98)], IS2, 6, (x, 0, .5), cap=IS)) for x in (-.4, .4)], (rtor(k, (0, .1, .48), .36, .66, 0, T) if r == 0 else (bild(k, IS2, [(a, .25 + b) for a, b in rundP(.4, .6)], .487), bild(k, GLOW, [(a, .27 + b) for a, b in rundP(.28, .5)], .494, 'g'))), k.st.pop()])(r) for r in range(4)]; bx(k, IS, (0, 1.12, 0), (1.16, .08, 1.16), ohne=()); bx(k, T, (0, 1.2, 0), (1.02, .07, 1.02), ohne=(0,)); bx(k, IS, (0, 1.24, 0), (.6, .3, .6)); [(lambda r: [k.st.append(k.st[-1] @ Matrix.Rotation(r * PI / 2, 4, 'Y')), qd(k, T, (0, 1.29, .304), (.4, .2)), k.st.pop()])(r) for r in range(4)]; bx(k, IS2, (0, 1.54, 0), (.68, .05, .68), ohne=()); lat(k, [(.2, 1.59), (.1, 1.72), (.12, 1.78)], BL2, 8); k.ball(GOLD, (0, 1.98, 0), .22, 1, jit=.02); lat(k, [(.05, 0), (.035, .16), (.045, .2), (.02, .24)], KUP, 6, (0, 2.18, 0)); k.ball(KUP, (0, 2.45, 0), .035, 0); k.rod(KUP, (.03, 2.38, 0), (.12, 2.6, 0), .012, 4); two_(k, [(.11, 2.58, 0), (.32, 2.62, -.03), (.28, 2.44, -.05), (.1, 2.42, 0)], GOLD); k.ball(GLOW, (0, 1.74, .16), .045, 0, m='g')
    [pfahl(k, (x, -.1, z), 1.15, .05, True) for x, z in ((-1.02, 1.05), (-1.02, 2.15), (1.02, 1.05), (1.02, 2.15))]; gondel(k, (-.5, -.1, 1.55), .08, 1.1); gondel(k, (.52, -.1, 1.65), -.06, 1.05);
    with k.at((-1.75, .2, -.45)): k.rod(HO2, (0, 0, 0), (0, 1.05, 0), .06, 6); k.beam(HO, (0, .85, -.25), (0, 1.3, .8), .07, .07, 0); k.rod(ROPE, (0, 1.27, .76), (0, .68, .76), .012, 3); ballen(k, (0, .5, .76), .9)
    [ballen(k, (x, .2, z), 1.) for x, z in ((-1.05, -.4), (-.8, -.5), (-.95, -.15))]; [bar(k, (x, .2, z), .9, HO, T) for x, z in ((.75, -.5), (.98, -.42))]; crt(k, (.55, .2, -.1), .26, .3, SAF); [fahne(k, (x, .2, -.05), 1.6) for x in (-2.02, 2.02)]; venez(k, (.2, .22, -.2), .3, SW, KAR); venez(k, (-.35, .22, .0), -.5, T, KAR); lampe(k, (1.45, .2, -.35), .6); k.mark('spots', (0, .2, .1), PI)
# ====================================================================== Mauern und Tor
def n40_walls_c(k):                                                     # Pfosten: Backsteinpfeiler mit weißen Ecken, Farbband und Steinkugel
    k.ao = .6; k.aos = .5; stumpf(k, IS3, (0, 0, 0), .66, .66, .54, .54, .24); bx(k, ZB, (0, .24, 0), (.48, .84, .48)); ecken(k, .48, .84, .48, IS, .07, .24); bx(k, IS, (0, 1.08, 0), (.6, .06, .6), ohne=()); bx(k, T, (0, .95, 0), (.5, .11, .5), ohne=(0, 1)); lat(k, [(.36, 1.14), (.1, 1.36)], IS2, 4, ph=PI / 4); k.ball(IS, (0, 1.44, 0), .11, 1, jit=.02)
def n40_walls_a(k):                                                     # Mauerstück: Backstein über weißem Böschungsfuß, Schwalbenschwanzzinnen, Blendbögen auf Konsolen
    k.ao = .6; k.aos = .35
    for e in (1, -1): V = [(x, y, e * z) for x in (0, .75) for y, z in ((0, .27), (.22, .18))]; k.add(V, [(0, 2, 3, 1) if e > 0 else (1, 3, 2, 0)], IS3, jit=.03)
    bx(k, ZB, (.375, .22, 0), (.75, .62, .34), ohne=(0, 1, 4, 5)); bx(k, IS, (.375, .2, 0), (.75, .035, .38), ohne=(4, 5)); bx(k, IS, (.375, .84, 0), (.75, .05, .46), ohne=(4, 5)); bx(k, PF, (.375, .885, -.07), (.75, .012, .24), ohne=(4, 5)); bx(k, ZB2, (.375, .5, 0), (.75, .03, .35), ohne=(4, 5))
    for e in (1, -1):
        with k.at((.375, 0, 0), 0 if e > 0 else PI): [bild(k, IS2, [(x + a, .6 + b) for a, b in rundP(.17, .19, 4)], .178) for x in (-.28, 0, .28)]; [bild(k, ZB2, [(x + a, .6 + b) for a, b in rundP(.11, .15, 4)], .184) for x in (-.28, 0, .28)]
    with k.at((.375, .89, .12)): schwalben(k, .75, .1, 0, ZB, .22, 'v', .1)
def n40_gates(k):                                                       # Stadttor: zwei Backsteintürme mit Schwalbenschwänzen, weißer Torbau mit Löwentafel und Giebel, Bohlenflügel
    bod(k, 4.4, 1.5, GND, 18); k.ao = .9; k.aos = .5
    for s in (1, -1):
        with k.at((s * 1.95, 0, 0)):
            stumpf(k, IS3, (0, 0, 0), .6, .54, .6, .36, .22); bx(k, ZB, (0, .22, 0), (.6, .62, .34)); bx(k, IS, (0, .84, 0), (.6, .05, .46), ohne=()); bx(k, IS, (0, .2, 0), (.6, .035, .38), ohne=())
            with k.at((0, .89, .12)): schwalben(k, .6, .1, 0, ZB, .2, 'v', .1)
        with k.at((s * 1.22, 0, 0)):
            stumpf(k, IS3, (0, 0, 0), .98, .98, .84, .84, .3); bx(k, ZB, (0, .3, 0), (.78, 1.55, .78)); ecken(k, .78, 1.55, .78, IS, .08, .3); bx(k, IS, (0, 1.85, 0), (.94, .06, .94), ohne=()); bx(k, T, (0, 1.76, 0), (.81, .09, .81), ohne=(0, 1)); schwalben(k, .92, .92, 1.91, ZB, .21); [behang(k, (0, 1.66, e * .395), .28, .66, 0 if e > 0 else PI) for e in (1, -1)]; [fen(k, (0, .55, e * .39), .15, .3, 0 if e > 0 else PI) for e in (1, -1)]; walm(k, (0, 1.92, 0), .55, .55, .36, .02, cw=.18)
    bogenwand(k, (0, 0, 0), 1.7, 1.45, .62, rundP(1.46, 1.3, 10), IS, 0, (), rand=T); bx(k, IS, (0, 1.45, 0), (1.66, .06, .7), ohne=()); bx(k, IS, (0, 1.51, 0), (1.0, .42, .4)); [tafel(k, (0, 1.53, e * .2), .32, 0 if e > 0 else PI) for e in (1, -1)]; [k.add([(-.56, 1.93, e * .22), (.56, 1.93, e * .22), (0, 2.18, e * .22)], [(0, 1, 2) if e > 0 else (2, 1, 0)], IS) for e in (1, -1)]; k.add([(-.56, 1.93, .22), (0, 2.18, .22), (0, 2.18, -.22), (-.56, 1.93, -.22), (.56, 1.93, .22), (.56, 1.93, -.22)], [(0, 1, 2, 3), (1, 4, 5, 2), (3, 5, 4, 0)], T, 't'); k.ball(GOLD, (0, 2.24, 0), .06, 0); [k.ball(IS, (e * .68, 1.6, 0), .09, 1, jit=.02) for e in (1, -1)]
    with k.part('door', (0, 0, 0)): [bx(k, mix(HO, HO2, k.R()), (-.65 + i * .186, .04, 0), (.17, .92 + .24 * math.sin((i + .5) / 8 * PI), .08), ohne=()) for i in range(8)]; [bx(k, IRON, (0, y, 0), (1.42, .06, .11), ohne=()) for y in (.25, .75)]; [bx(k, T, (x, .4, 0), (.3, .2, .12), ohne=()) for x in (-.35, .35)]
# ====================================================================== Verzeichnis
_G = dict(globals())
ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_40|fhome_40_\d(_[bc])?|uniq_40|n40_\w+)$', n)}
