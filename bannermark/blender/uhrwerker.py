# Volk 52 Uhrwerker (Zyklus Sage und Technik): eine Stadt wie aus dem Spielzeugladen eines Uhrmachers. Eichenfachwerk mit Messingbändern und Nieten auf Backsteinsockel, runde Tonnendächer aus Messing- und Kupferblech,
# Kupferkessel mit Reifen, Schornsteine mit Kappe, Zahnräder an den Wänden, Fenster rund wie Zifferblätter. Jeder Turm ist ein Uhrturm mit Zifferblatt auf allen vier Seiten, jedes Haus hat seinen Aufziehschlüssel.
# Spielerfarbe in Dachbahnen, Türen, Fahnen und Bändern. Haupthallen, Wohnhäuser (je Stufe drei Fassungen), Volksbau Große Uhr (Teil sails = Minutenzeiger), alle Bauten, Mauern, Tor.
from imm import *
from nations import dg, ziel0, lat as lat_
from schlank import kiste, schlauch, perle, stange
from volk_uhrwerker import rad_, zahn_zeichen, rng, disc
def bx(k, c, p, d, r=(0, 0, 0), m=None, ohne=(0,)): kiste(k, c, p, d, r, m or mt(c), None, ohne if not (r[0] or r[2]) else ())
PU, PU2 = 0xdcc79e, 0xc2a878                                            # Putz sandfarben
BA, BA2 = 0x6e4630, 0x87593a                                            # Eiche
ZI, ZI2, ZI3 = 0xa75d43, 0x8c4a36, 0xbd7354                             # Backstein
ST, ST2, ST3 = 0xa09a8e, 0x857f76, 0xbab3a4                             # Stein
DA, DA2, DA3 = 0xa8752e, 0x8c5e28, 0xc08c3e                             # Dachblech
MS, MS2, MS3 = 0xd09c40, 0xecc872, 0x94692a                             # Messing
KU, KU2, KU3 = 0xbe6a3c, 0x93492c, 0xd98a58                             # Kupfer
PAT, EI, EI2 = 0x6ba894, 0x5d646e, 0x3a4048                             # Grünspan, Eisen
HO, HO2 = 0x9a6a40, 0x744a2c                                            # Holz
EM, SW, RO, DU = 0xf6edd6, 0x2a2522, 0xbe3f34, 0x2b211c                 # Emaille, Schwarz, Lackrot, Dunkel
GND, KOH, GLUT = 0x978c66, 0x35302f, 0xff9a3a
def lat(k, P, C, *a, **kw): lat_(k, P, (C + C[-1:] * len(P))[:len(P) - 1] if isinstance(C, list) else C, *a, **kw)
def vi(k, c, P, z=0., m=None): k.add([(x, y, z) for x, y in P], [tuple(range(len(P)))], c, m or mt(c), jit=.01)      # Umriss gegen den Uhrzeigersinn, Blick +z
def two_(k, V, c, m=None): n = tuple(range(len(V))); k.add(V, [n, n[::-1]], c, m or mt(c), jit=.02)
def kreis(r, n=10, x=0., y=0.): return [(x - math.sin(i / n * TAU) * r, y + math.cos(i / n * TAU) * r) for i in range(n)]
def rundP(w, h, n=6): r = w / 2; return [(-r, 0), (r, 0)] + [(math.cos(i / n * PI) * r, h - r + math.sin(i / n * PI) * r) for i in range(n + 1)]
def recht(w, d): return [(-w / 2, d / 2), (w / 2, d / 2), (w / 2, -d / 2), (-w / 2, -d / 2)]
# ====================================================================== Uhren, Räder, Kessel
def uhr(k, p, r=.2, ry=0, h=.6, m_=-.9, marken=4, n=12, zeiger=True, rand=MS, c=EM, hell=True, tief=.05):
    """Zifferblatt mit Messingrahmen, Strichen und Zeigern, Blick +z"""
    g = lambda q, z: [(math.sin(i / n * TAU) * q, math.cos(i / n * TAU) * q, z) for i in range(n)]
    with k.at(p, ry):
        k.add(g(r * 1.2, 0) + g(r * 1.16, tief) + g(r * .98, tief) + g(r * .96, tief * .45), [(j * n + i, j * n + n + i, j * n + n + (i + 1) % n, j * n + (i + 1) % n) for j in range(3) for i in range(n)], rand, jit=.03); k.add(g(r * .97, tief * .5), [tuple(range(n))[::-1]], c, 'g' if hell else 'v', jit=0); z = tief * .5 + .008
        for a in range(marken): u = a / marken * TAU; x, y = math.sin(u), math.cos(u); w = .05 if a % (marken // 4) == 0 else .025; k.add([(x * r * q + y * e * r * w, y * r * q - x * e * r * w, z) for q, e in ((.74, -1), (.74, 1), (.92, 1), (.92, -1))], [(0, 1, 2, 3)], SW, jit=0)
        if zeiger:
            for a, l, w, o in ((h, .5, .085, .006), (m_, .78, .055, .012)): x, y = math.sin(a), math.cos(a); k.add([(-x * r * .14, -y * r * .14, z + o), (y * r * w + x * l * r * .55, -x * r * w + y * l * r * .55, z + o), (x * r * l, y * r * l, z + o), (-y * r * w + x * l * r * .55, x * r * w + y * l * r * .55, z + o)], [(0, 1, 2, 3)], SW, jit=0)
            perle(k, MS3, (0, 0, z + .014), r * .08)
def rfen(k, p, r=.1, ry=0, n=8):
    """Rundes Fenster wie ein kleines Zifferblatt: warmes Licht, zwei Sprossen als Zeiger"""
    with k.at(p, ry): g = lambda q, z: [(math.sin(i / n * TAU) * q, math.cos(i / n * TAU) * q, z) for i in range(n)]; k.add(g(r * 1.35, .004) + g(r * 1.18, .04) + g(r * .95, .03), [(j * n + i, j * n + n + i, j * n + n + (i + 1) % n, j * n + (i + 1) % n) for j in range(2) for i in range(n)], KU, jit=.03); k.add(g(r * .98, .029), [tuple(range(n))[::-1]], GLOW, 'g', jit=0); vi(k, SW, [(-.09 * r, -.1 * r), (.09 * r, -.1 * r), (.07 * r, .95 * r), (-.07 * r, .95 * r)], .036); vi(k, SW, [(-.1 * r, -.09 * r), (.62 * r, -.07 * r), (.62 * r, .07 * r), (-.1 * r, .09 * r)], .037)
def zrad(k, p, r=.25, ry=0, c=MS, n=9, nabe=KU2, t=.06, rz=0., speichen=False):
    """Zahnrad flach an einer Wand (Blick +z), mit Achse"""
    with k.at(p, ry): rad_(k, c, (0, 0, t / 2 + .01), r, n, t, rz=rz, nabe=nabe, m=mt(c))
    if speichen:
        with k.at(p, ry): [vi(k, DU, [(math.sin(a - .36) * r * .42, math.cos(a - .36) * r * .42), (math.sin(a - .36) * r * .66, math.cos(a - .36) * r * .66), (math.sin(a + .36) * r * .66, math.cos(a + .36) * r * .66), (math.sin(a + .36) * r * .42, math.cos(a + .36) * r * .42)][::-1], t + .014) for i in range(4) for a in [i * PI / 2 + rz + .4]]
def aufzug(k, p, s=1., ry=0, rz=.35, c=MS2, l=.16):
    """Großer Aufziehschlüssel in der Wand, Schaft nach +z"""
    with k.at(p, ry, s, 0, rz):
        lat(k, [(.11, 0), (.09, .05), (0, .055)], KU, 8, rx=PI / 2); stange(k, MS3, (0, 0, .03), (0, 0, l + .02), .032, 6); n = 8
        for q in (1, -1): g = lambda w, y: [(q * .135 + math.cos(i / n * TAU) * w * 1.15, y, l + .02 + math.sin(i / n * TAU) * w) for i in range(n)]; V = g(.125, .018) + g(.055, .018) + g(.125, -.018) + g(.055, -.018); k.add(V, [f for i in range(n) for j in [(i + 1) % n] for f in ((i, n + i, n + j, j), (2 * n + j, 3 * n + j, 3 * n + i, 2 * n + i), (i, j, 2 * n + j, 2 * n + i), (n + j, n + i, 3 * n + i, 3 * n + j))], c, jit=.03)
def nietreihe(k, a, b, n, c=MS2, r=.018): A, B = V3(a), V3(b); [perle(k, c, tuple(A.lerp(B, (i + .5) / n)), r) for i in range(n)]
def kessel_(k, p, r=.35, h=.8, c=KU, reifen=2, kuppel=True, n=10, uhr_=0., band=None):
    """Stehender Kupferkessel mit Reifen und Kuppel; uhr_ = Drehung des Druckmessers (None = keiner)"""
    with k.at(p):
        lat(k, [(r * 1.08, 0), (r * 1.08, .07), (r, .09), (r, h)] + ([(r * .86, h + r * .32), (r * .45, h + r * .56), (0, h + r * .62)] if kuppel else []), [ZI2, ZI, c] + ([tint(c, 1.1)] * 3 if kuppel else []), n, cap=not kuppel and c); [lat(k, [(r * 1.04, y), (r * 1.04, y + .05)], MS, n, cap=False) for y in [h * (i + 1) / (reifen + 1) for i in range(reifen)]]; band and lat(k, [(r * 1.03, h * band), (r * 1.03, h * band + .12)], T, n, cap=False, m='t')
        if uhr_ is not None:
            with k.at((0, 0, 0), uhr_): uhr(k, (0, h * .52, r * math.cos(PI / n) + .02), min(.1, r * .3), 0, 1.2, 1.2, 4, 8, False); vi(k, RO, [(-.01, 0), (.012, 0), (.05, .06)], 0) if 0 else None
def liegkessel(k, p, r=.25, l=.9, ry=0, c=KU, n=9, beine=True):
    """Liegender Kessel entlang x auf Böcken"""
    with k.at(p, ry):
        y = r + .14; [lat(k, [(r, 0), (r, l / 2), (r * .75, l / 2 + r * .28), (0, l / 2 + r * .36)], [c, tint(c, 1.12), tint(c, 1.12)], n, (0, y, 0), rz=-s * PI / 2) for s in (1, -1)]; [lat(k, [(r * 1.05, x - .025), (r * 1.05, x + .025)], MS, n, (0, y, 0), rz=-PI / 2, cap=False) for x in (-l * .36, 0, l * .36)]; beine and [bx(k, EI2, (x, 0, 0), (.09, .2, r * 1.5)) for x in (-l * .3, l * .3)]
def schlot(k, p, h=.9, r=.09, c=ZI, rauch=False, kappe=True):
    """Schornstein mit Messingring und Blechkappe auf Stützen; p = Fuß"""
    x, y, z = p; lat(k, [(r * 1.25, 0), (r * 1.2, h * .2), (r, h * .22), (r * .9, h)], [tint(c, .9), tint(c, .9), c], 7, p, cap=KOH); lat(k, [(r * 1.12, h - .1), (r * 1.18, h - .04), (r * 1.0, h + .005)], MS, 7, p, cap=False)
    if kappe: [stange(k, EI2, (x + a * r * .7, y + h - .02, z), (x + a * r * .8, y + h + .12, z), .012, 3) for a in (1, -1)]; lat(k, [(r * 1.5, h + .11), (0, h + .22)], T, 7, p, m='t', cap=False); k.add([(x + math.sin(i / 7 * TAU) * r * 1.5, y + h + .11, z + math.cos(i / 7 * TAU) * r * 1.5) for i in range(7)], [tuple(range(7))[::-1]], EI2)
    rauch and k.mark('smoke', (x, y + h + .26, z))
def leitung(k, P, r=.035, c=KU): schlauch(k, c, P, [r] * len(P), 5); [perle(k, MS, p, r * 1.5) for p in P[1:-1]]
def ventil(k, p, ry=0, r=.08):
    with k.at(p, ry): stange(k, EI, (0, 0, 0), (0, 0, .07), .014, 4); g = lambda q: [(math.sin(i / 7 * TAU) * q, math.cos(i / 7 * TAU) * q, .075) for i in range(7)]; k.add(g(r) + g(r * .7), [f for i in range(7) for a in [(i, 7 + i, 7 + (i + 1) % 7, (i + 1) % 7)] for f in (a, a[::-1])], RO); two_(k, [(-r * .8, -.012, .074), (r * .8, -.012, .074), (r * .8, .012, .074), (-r * .8, .012, .074)], RO)
# ====================================================================== Wände, Türen
def ziegel(k, p, w, h, d, ry=0, c=ZI, n=None):
    """Backsteinmauer mit einzelnen vorstehenden Steinen"""
    with k.at(p, ry):
        bx(k, c, (0, 0, 0), (w, h, d)); n = n if n is not None else int((w + d) * h * 7)
        for i in range(n):
            s = (0, PI / 2, PI, -PI / 2)[i % 4]; L, o = (w, d / 2) if i % 2 == 0 else (d, w / 2)
            if L < .3 or h < .09: continue
            with k.at((0, 0, 0), s): pl(k, mix(ZI2, ZI3, k.R()), (k.R(-.5, .5) * (L - .2), .015 + round(k.R(0, 1) * max(0, (h - .09) / .08)) * .08, o), (.15, .065, .018))
def wand(k, p, w, h, d, n=3, ry=0, sock=.14, c=PU, streben=True, band=MS, niet=True):
    """Eichenfachwerk mit Backsteinsockel und genietetem Messingband unter der Traufe"""
    with k.at(p, ry):
        sock and ziegel(k, (0, 0, 0), w + .08, sock, d + .08, 0, ZI, int((w + d) * 3)); bx(k, c, (0, sock, 0), (w, h - sock, d)); H = h - sock
        for r, L, o in ((0, w, d / 2), (PI, w, d / 2), (PI / 2, d, w / 2), (-PI / 2, d, w / 2)):
            m = n if L == w else max(1, round(n * d / w))
            with k.at((0, sock, 0), r), k.at((0, 0, o)):
                pl(k, BA, (0, 0, 0), (L + .06, .06, .035)); band and pl(k, band, (0, H - .08, 0), (L + .07, .08, .042)); band and niet and r == 0 and nietreihe(k, (-L / 2, H - .04, .045), (L / 2, H - .04, .045), max(3, round(L / .22)), MS2, .016); [pl(k, BA, (-L / 2 + L * i / m, .05, 0), (.07, H - .05, .035)) for i in range(m + 1)]; q = L / m
                streben and [dg(k, BA2, (e * (L / 2 - .02), .06), (e * (L / 2 - q + .04), H - .1), .05, .026) for e in ((1, -1) if m > 1 else (1,))]
def fen(k, p, w=.17, h=.27, ry=0, laden=False):
    """Hochfenster mit Kupferrahmen; laden = Klappen in Spielerfarbe"""
    with k.at(p, ry): pl(k, KU, (0, -.03, 0), (w + .06, h + .06, .036)); qd(k, GLOW, (0, 0, .04), (w, h), 'g'); qd(k, SW, (0, 0, .045), (.018, h)); qd(k, SW, (0, h * .5, .045), (w, .018)); laden and [pl(k, T, (e * (w * .5 + .08), -.02, 0), (.075, h + .04, .03)) for e in (1, -1)]
def tuer(k, p, w=.32, h=.56, ry=0, c=T, stufe=True):
    """Rundbogentür aus genietetem Blech in Spielerfarbe, Messingrahmen, Bullauge"""
    with k.at(p, ry): vi(k, MS, rundP(w + .11, h + .06), .02); vi(k, BA, rundP(w + .03, h + .02), .026); vi(k, c, rundP(w, h), .032); vi(k, KU, kreis(w * .22, 7, 0, h * .64), .038); vi(k, GLOW, kreis(w * .15, 7, 0, h * .64), .043, 'g'); qd(k, MS3, (0, h * .26, .038), (w * .92, .04)); perle(k, MS2, (w * .34, h * .42, .045), .02); stufe and bx(k, ST3, (0, 0, .08), (w + .18, .05, .17))
def tor_(k, p, w=.8, h=.9, ry=0):
    """Werkstatttor: dunkle Öffnung, zur Seite geschobene Blechflügel in Spielerfarbe"""
    with k.at(p, ry): vi(k, MS, rundP(w + .14, h + .07), .02); vi(k, DU, rundP(w, h), .03); [pl(k, T, (e * (w * .5 + .1), 0, .0), (.2, h * .66, .05)) for e in (1, -1)]; [pl(k, MS, (e * (w * .5 + .1), y * h, .045), (.21, .04, .015)) for e in (1, -1) for y in (.14, .5)]
# ====================================================================== Dächer
def tonnendach(k, p, w, l, h, ry=0, over=.12, eo=.1, n=8, m=None, band=(1,), giebel=PU, rippen=True, c=(DA, DA2, DA3)):
    """Rundes Blechdach (halbe Tonne), Achse entlang z, Giebel vorn und hinten; p = Mitte auf der Mauerkrone, band = Bahnen in Spielerfarbe"""
    m = m or max(3, round(l / .45)); W = w / 2 + over; L = l / 2 + eo; A = lambda q, o=0.: [(-math.cos(i / n * PI) * (q + o), math.sin(i / n * PI) ** .9 * (h * q / W + o), i) for i in range(n + 1)]
    with k.at(p, ry), k.at((0, .01, 0)):
        O = A(W)
        for j in range(m):
            z0, z1 = L - 2 * L * j / m, L - 2 * L * (j + 1) / m; f = T if j in band or j - m in band else c[(j * 2 + 1) % 3]
            for i in range(n): (x0, y0, _), (x1, y1, _) = O[i], O[i + 1]; q = f if f == T else mix(f, c[(i + j) % 3], .35); k.add([(x0, y0, z1), (x0, y0, z0), (x1, y1, z0), (x1, y1, z1)], [(0, 1, 2, 3)], q, mt(q), jit=.04)
        if rippen:
            R_ = A(W, .035)
            for z, s in ((L, 1), (-L, -1)):
                V = [(x, y, z) for x, y, _ in A(W, -.03)] + [(x, y, z + s * .02) for x, y, _ in R_] + [(x, y, z - s * .07) for x, y, _ in R_]; e = n + 1; F = [f for i in range(n) for f in ((i, e + i, e + i + 1, i + 1), (e + i, 2 * e + i, 2 * e + i + 1, e + i + 1))]; k.add(V, F if s < 0 else [f[::-1] for f in F], MS, jit=.03)
        k.add([(x, y, s * L) for s in (1, -1) for x, y, _ in A(W)[:1] + A(W, -.03)[1:-1] + A(W)[-1:]], [(n + 1 + i, n + 2 + i, i + 1, i) for i in range(n)], BA, jit=0)
        if giebel is not None:                                          # Giebelwand reicht genau bis unter die Dachhaut
            C = [(x, y) for x, y, _ in O]; g = lambda X: next(y0 + (y1 - y0) * (X - x0) / (x1 - x0) for (x0, y0), (x1, y1) in zip(C, C[1:]) if x0 <= X <= x1); I = [(-w / 2, 0), (-w / 2, g(-w / 2))] + [q for q in C if abs(q[0]) < w / 2 - .01] + [(w / 2, g(w / 2)), (w / 2, 0)]; [k.add([(x, y - .004, s * l / 2) for x, y in (I[::-1] if s > 0 else I)], [tuple(range(len(I)))], giebel, mt(giebel), jit=.01) for s in (1, -1)]
def satt(k, p, w, d, h, over=.15, ry=0, eo=.1, reihen=3, band=(1,), tw=.42, giebel=PU, c=(DA, DA2, DA3)):
    """Satteldach aus Blechtafeln, First entlang x"""
    D = d / 2 + over; g = over / D * h; W = w + 2 * eo; Y = lambda t: h * t * (1 + over / (d / 2)) - g * (1 + over / (d / 2)) if 0 else (h + h * over / (d / 2)) * t - h * over / (d / 2); m = max(2, round(W / tw))
    with k.at(p, ry), k.at((0, .02, 0)):
        for s in (1, -1):
            q = lambda u, t, o=0.: (s * (-W / 2 + W * u), Y(t) + o, s * D * (1 - t))
            for j in range(reihen):
                t_ = j / reihen; j and k.add([q(0, t_, .008), q(1, t_, .008), q(1, t_, .036), q(0, t_, .036)], [(0, 1, 2, 3)], DA2, jit=0)      # Stufe zwischen den Bahnen schließen
                for i in range(m): f = T if j in band else mix(c[(i + j) % 3], c[(i * 2 + 1) % 3], .4); a, b = j / reihen, (j + 1) / reihen; k.add([q(i / m, a, .035), q((i + 1) / m, a, .035), q((i + 1) / m, b, .01), q(i / m, b, .01)], [(0, 1, 2, 3)], f, mt(f), jit=.04)
            k.add([q(0, 0, -.02), q(1, 0, -.02), q(1, 0, .035), q(0, 0, .035)], [(0, 1, 2, 3)], MS, jit=0); k.add([q(0, 0, -.02), q(1, 0, -.02), q(1, 1, -.02), q(0, 1, -.02)], [(3, 2, 1, 0)], BA, jit=0); [k.beam(MS, (e * W / 2, Y(0) + .01, s * D), (e * W / 2, h + .01, 0), .05, .08, 0) for e in (1, -1)]
        stange(k, KU, (-W / 2 - .03, h + .02, 0), (W / 2 + .03, h + .02, 0), .05, 6, anfang=True, ende=True)
        if giebel is not None: [k.add([(e * w / 2, -.03, e * d / 2), (e * w / 2, -.03, -e * d / 2), (e * w / 2, h - .02, 0)], [(0, 1, 2)], giebel, mt(giebel)) for e in (1, -1)]
def haube(k, p, w, P, C, d=None, n=4, spitze=True, m=None):
    """Geschweifte Haube über quadratischem (n = 4) oder rundem Turm; P = [(Anteil der halben Breite, Höhe)], C = Farben"""
    f = 1 / math.cos(PI / n); lat(k, [(w / 2 * f * q, y) for q, y in P], C, n, p, ph=PI / n, cap=False, s=(1, 1, (d or w) / w), m=m); r = w / 2 * f * P[0][0]; a = P[0][1]; k.add([(p[0] + math.sin((i + .5) / n * TAU) * r, p[1] + a, p[2] + math.cos((i + .5) / n * TAU) * r * (d or w) / w) for i in range(n)], [tuple(range(n))[::-1]], BA, jit=0); y = p[1] + P[-1][1]
    spitze and (stange(k, MS, (p[0], y - .05, p[2]), (p[0], y + .2, p[2]), .018, 5), k.ball(MS2, (p[0], y + .08, p[2]), .05, 0), k.cone(MS2, (p[0], y + .2, p[2]), .022, .1, 5)); return p[0], y + .3, p[2]
GLO = [(1.16, 0), (1.02, .16), (.72, .3), (.6, .5), (.34, .72), (.1, .86), (0, .92)]      # Glockenhaube, Höhe rund .9
GC = [KU, T, DA, DA3, DA, KU]
def glohaube(k, p, w, h=1., C=None, n=4, d=None): return haube(k, p, w, [(q, y * h) for q, y in GLO], C or GC, d, n)
def halbkugel(k, p, r, h=None, C=(PAT,), n=10, band=True):
    h = h or r; m = 4; lat(k, [(math.cos(i / m * PI / 2) * r, math.sin(i / m * PI / 2) * h) for i in range(m + 1)], [C[i % len(C)] for i in range(m)], n, p, cap=False); band and lat(k, [(r * 1.07, -.03), (r * 1.07, .06), (r * .98, .1)], T, n, p, cap=False, m='t'); x, y, z = p; k.add([(x + math.sin(i / n * TAU) * r * 1.07, y - .03, z + math.cos(i / n * TAU) * r * 1.07) for i in range(n)], [tuple(range(n))[::-1]], BA, jit=0); perle(k, MS2, (x, y + h + .04, z), .06); return x, y + h, z
# ====================================================================== Häuser und Türme
def haus(k, p, w=1.2, d=1.2, h=.68, st=1, ry=0, dach=.6, art='tonne', tx=0., f=(), n=3, jet=.0, r=None, uhr_=True, hinten=True, seiten=True, laden=False, band=(1,), sock=.14, schl=None, over=.12, fw=.16):
    """Fachwerkhaus: art tonne (Runddach, Giebel vorn) | giebel (Satteldach, Giebel vorn) | traufe (Satteldach, First quer) | quer (Runddach quer); r = Größe der Giebeluhr, schl = Schlüssel an der Seite (1 rechts, -1 links, 0 hinten)"""
    with k.at(p, ry):
        y = 0; W, D = w, d
        for i in range(st):
            wand(k, (0, y, 0), W, h, D, n, 0, sock if i == 0 else 0, streben=i == st - 1 or st == 1); q = y + (h * .38 if i == 0 else h * .24)
            [fen(k, (x, q, D / 2), fw, h * .4, 0, laden) for x in f if i or tx is None or abs(x - tx) > .3]
            if hinten: m = max(1, round(W / .65)); [fen(k, (-W / 2 + W * (j + .5) / m, q, -D / 2), .16, h * .4, PI) for j in range(m)]
            if seiten: m = max(1, round(D / .75)); [fen(k, (e * W / 2, q, -D / 2 + D * (j + .5) / m), .16, h * .4, e * PI / 2) for e in (1, -1) for j in range(m) if not (schl == e and i == 0)]
            if i == 0 and tx is not None: tuer(k, (tx, 0, D / 2 + .04), .3, min(.54, h * .8))
            y += h; W += 2 * jet if i < st - 1 else 0; D += 2 * jet if i < st - 1 else 0
        if art in ('tonne', 'giebel'):
            tonnendach(k, (0, y, 0), W, D, dach, 0, over, band=band) if art == 'tonne' else satt(k, (0, y, 0), D, W, dach, over, PI / 2, band=band); r = r or min(W * .24, dach * .4)
            if uhr_: uhr(k, (0, y + dach * (.44 if art == 'tonne' else .36), D / 2), r, 0, 8 if r > .3 else 4, marken=8 if r > .24 else 4)
            rfen(k, (0, y + dach * .4, -D / 2), r * .62, PI)
        else:
            satt(k, (0, y, 0), W, D, dach, over, 0, band=band) if art == 'traufe' else tonnendach(k, (0, y, 0), D, W, dach, PI / 2, over, band=band); [rfen(k, (e * W / 2, y + dach * .36, 0), min(.12, dach * .22), e * PI / 2) for e in (1, -1)]
        if schl is not None: aufzug(k, ((schl * w / 2, h * .55, 0) if schl else (0, h * .5, -d / 2)), .95, schl * PI / 2 if schl else PI)
        return y
def uhrturm(k, p, w=.8, h=2.2, r=None, ry=0, sock=.7, hut=1., st=1, tuer_=False, kopf=.86, hc=None, zr=True, vor=.06, fen_=True, n=2, marken=8):
    """Uhrturm: Backsteinfuß, Fachwerkschaft, vorkragender Uhrenkasten mit Zifferblatt auf allen vier Seiten, geschweifte Haube"""
    with k.at(p, ry):
        ziegel(k, (0, 0, 0), w + .1, sock, w + .1, 0, ZI, int(w * 16)); bx(k, ST3, (0, sock, 0), (w + .16, .06, w + .16), ohne=()); hs = h - kopf - sock - .06; hs > .1 and wand(k, (0, sock + .06, 0), w, hs, w, n, 0, 0, niet=False); y = h - kopf; K = w + 2 * vor
        bx(k, MS, (0, y, 0), (K + .1, .07, K + .1), ohne=()); bx(k, BA2, (0, y + .07, 0), (K, kopf - .07, K)); R = r or min(K * .37, kopf * .38)
        for a in range(4):
            with k.at((0, 0, 0), a * PI / 2):
                uhr(k, (0, y + .07 + (kopf - .07) / 2, K / 2), R, 0, .55, -.95, marken); [pl(k, MS, (e * (K / 2 - .03), y + .07, K / 2), (.06, kopf - .07, .03)) for e in (1, -1)]
                if hs > .5 and fen_ and (a or not tuer_ or sock > .55): fen(k, (0, sock + .06 + hs * .3, w / 2), .15, min(.34, hs * .45))
                elif fen_ and sock > .5 and a: rfen(k, (0, sock * .55, w / 2 + .05), .09)
        if zr: [zrad(k, (e * (w / 2 + .0), sock + .06 + hs * .5 if hs > .5 else sock * .5, 0), w * .24, e * PI / 2, (MS, KU)[e > 0]) for e in (1, -1)] if not fen_ else None
        tuer_ and tuer(k, (0, 0, w / 2 + .055), .28, .5); return glohaube(k, (0, h, 0), K, hut, hc)
# ====================================================================== Beiwerk
def blech(k, p, ry=0, s=1., c=T, kopf=MS, hut=KU, art=0):
    """Zierfigur: kleiner Blechmann mit Glasaugen und Schlüssel im Rücken; art 0 Trichterhut, 1 Zylinder, 2 Kugelkopf"""
    with k.at(p, ry, s):
        [bx(k, HO2, (e * .05, 0, .012), (.065, .13, .09), ohne=(0, 1)) for e in (1, -1)]; lat(k, [(.075, .12), (.115, .17), (.11, .33), (.06, .39)], [KU, c, c], 7, m=None, cap=MS3); lat(k, [(.068, .4), (.072, .5), (.05, .535)], kopf, 7, cap=kopf); [disc(k, 0xe8f8ff, (e * .028, .47, .071), .022, 6, 'g') for e in (1, -1)]; [disc(k, SW, (e * .028, .47, .074), .01, 4) for e in (1, -1)]
        lat(k, [(.085, .53), (.02, .59), (.015, .63)], hut, 7, cap=hut, m=None) if art == 0 else lat(k, [(.1, .53), (.062, .535), (.06, .64)], hut, 7, cap=hut, m=None) if art == 1 else perle(k, hut, (0, .56, 0), .035, mt(hut))
        [stange(k, MS, (e * .115, .35, 0), (e * .15, .2, .05), .026, 4, ende=True) for e in (1, -1)]; stange(k, MS3, (0, .28, -.1), (0, .28, -.16), .012, 3); two_(k, [(-.1, .25, -.17), (-.1, .31, -.17), (-.02, .285, -.17), (.02, .285, -.17), (.1, .31, -.17), (.1, .25, -.17), (.02, .275, -.17), (-.02, .275, -.17)], MS2)
def fahne(k, p, h=1.6, w=.6, l=.42, ry=0):
    """Mast mit Fahne in Spielerfarbe und Zahnradzeichen"""
    x, y, z = p; ry = PI if not ry and x > .95 else ry; k.rod(HO2, p, (x, y + h, z), .026, 6, .7); lat(k, [(.0, 0), (.045, .05), (0, .1)], MS2, 6, (x, y + h - .02, z), cap=False)
    with k.at((x, y + h - l - .05, z), ry):
        X = [(0, 0), (w * .3, .03), (w * .65, -.02), (w, .01)]
        for a, b in zip(X, X[1:]): two_(k, [(a[0], 0, a[1]), (b[0], 0, b[1]), (b[0], l, b[1]), (a[0], l, a[1])], T)
        two_(k, [(w, 0, .01), (w * 1.15, 0, .02), (w, l * .5, .01)], T); two_(k, [(w, l * .5, .01), (w * 1.15, l, .02), (w, l, .01)], T)
        for e in (1, -1):
            with k.at((w * .5, l * .5, .004 + e * .05), 0 if e > 0 else PI): zahn_zeichen(k, l * .33)
def behang(k, p, w=.3, h=.7, ry=0):
    """Hängende Bahn mit Zahnradzeichen"""
    with k.at(p, ry):
        stange(k, MS, (-w / 2 - .04, 0, .03), (w / 2 + .04, 0, .03), .016, 4, anfang=True, ende=True); two_(k, [(-w / 2, 0, .03), (-w / 2, -h, .045), (0, -h * 1.14, .047), (w / 2, -h, .045), (w / 2, 0, .03)], T)
        with k.at((0, -h * .45, .046)): zahn_zeichen(k, w * .34)
def lampe(k, p, h=.7):
    """Gaslaterne"""
    x, y, z = p; lat(k, [(.08, 0), (.035, .07), (.022, h)], EI2, 6, p, cap=False); lat(k, [(.045, h), (.075, h + .12)], GLOW, 6, p, cap=False, m='g'); lat(k, [(.1, h + .115), (0, h + .19)], MS, 6, p, cap=False)
def raeder(k, p, s=1.):
    """Stapel Ersatzräder"""
    with k.at(p, k.R(0, 6), s): [rad_(k, c, (x, y, z), r, n, .05, rx=-PI / 2 + t, nabe=nb) for x, y, z, r, n, c, nb, t in ((0, .03, 0), ) for x, y, z, r, n, c, nb, t in ((0, .03, 0, .2, 9, MS, KU2, 0), (.03, .085, .02, .15, 8, KU, MS2, 0), (-.01, .14, 0, .1, 7, MS2, KU2, 0))] if 0 else [rad_(k, c, (x, y, z), r, n, .05, rx=-PI / 2, nabe=nb) for x, y, z, r, n, c, nb in ((0, .03, 0, .2, 9, MS, KU2), (.03, .085, .02, .15, 8, KU, MS2), (-.01, .14, 0, .1, 7, MS2, KU2))]; rad_(k, KU, (.2, .11, .04), .13, 8, .04, rx=-.25, ry=1.2, nabe=MS2, hinten=True)
def feder(k, p, r=.07, h=.3, c=EI, n=16): schlauch(k, c, [(p[0] + math.sin(i * 1.4) * r, p[1] + .01 + h * i / n, p[2] + math.cos(i * 1.4) * r) for i in range(n + 1)], [.014] * (n + 1), 3)
def werkbank(k, p, ry=0, w=.8):
    """Werkbank mit Schraubstock, Rädchen und Lampe"""
    with k.at(p, ry): bx(k, HO, (0, .3, 0), (w, .05, .36), ohne=()); [bx(k, HO2, (x * (w / 2 - .05), 0, z * .13), (.06, .3, .06)) for x in (1, -1) for z in (1, -1)]; bx(k, EI, (-w * .32, .35, .1), (.1, .1, .1)); stange(k, EI2, (-w * .32, .4, .14), (-w * .32, .4, .26), .014, 4, ende=True); rad_(k, MS2, (w * .05, .37, .02), .1, 8, .03, rx=-PI / 2, nabe=KU2); rad_(k, KU, (w * .3, .36, -.07), .065, 7, .025, rx=-PI / 2, nabe=MS2); bx(k, T, (w * .3, .35, .1), (.16, .07, .1))
def kiste_(k, p, s=.26, ry=0, voll=True): 
    with k.at(p, ry): bx(k, HO, (0, 0, 0), (s, s * .8, s)); [bx(k, MS3, (0, y, 0), (s * 1.06, .035, s * 1.06), ohne=(0,)) for y in (.02, s * .62)]; voll and rad_(k, MS2, (0, s * .8 + .015, 0), s * .36, 7, .03, rx=-PI / 2, nabe=KU2)
def fass(k, p, s=.9): lat(k, [(.1, 0), (.135, .11), (.135, .23), (.1, .34)], [HO, T, HO], 8, p, s=s, cap=HO2, m=None)
def kohle(k, p, s=1.): [k.rock(mix(KOH, 0x55504e, k.R()), (p[0] + x * s, p[1], p[2] + z * s), (a * s, a * .8 * s, a * s), 8) for x, z, a in ((0, 0, .17), (.17, .08, .12), (-.14, .1, .13), (.04, -.15, .12))]
def zaun(k, a, b, h=.34):
    """Eisenzaun mit Messingknäufen"""
    A, B = V3((a[0], 0, a[1])), V3((b[0], 0, b[1])); L = (B - A).length; n = max(2, round(L / .4)); u = V3((0, 1, 0)); [(bx(k, BA, tuple(A.lerp(B, i / n)), (.055, h, .055), ohne=(0, 1)), perle(k, MS2, tuple(A.lerp(B, i / n) + u * (h + .02)), .04)) for i in range(n + 1)]; [stange(k, EI, tuple(A + u * h * y), tuple(B + u * h * y), .016, 4) for y in (.35, .8)]
def pflaster(k, p, w, d): pfl(k, p, w, d, ST3, ST, .36)
def baum(k, p, s=1.):
    """Zierbaum im Kübel: Blechkugeln wie Formschnitt"""
    x, y, z = p; lat(k, [(.11, 0), (.14, .16)], KU, 7, p, cap=0x6a4a30, s=s); stange(k, BA, (x, y + .14 * s, z), (x, y + .4 * s, z), .025 * s, 5); [k.ball(mix(0x5f8a4a, 0x7da65c, k.R()), (x, y + h * s, z), r * s, 1, .04) for h, r in ((.48, .18), (.76, .13))]
def kran(k, p, ry=0, h=1.8, l=1.1, last=True):
    """Drehkran mit Zahnkranz und Seilwinde"""
    with k.at(p, ry):
        bx(k, ZI, (0, 0, 0), (.5, .22, .5)); rad_(k, MS, (0, .25, 0), .27, 11, .06, rx=-PI / 2, nabe=None); k.beam(BA, (0, .22, 0), (0, h, 0), .13, .13, 0); k.beam(BA, (0, h - .05, -.35), (0, h + .12, l), .09, .1, 0); k.beam(BA2, (0, h * .55, .05), (0, h, l * .55), .07, .07, 0); rad_(k, KU, (.1, h * .4, 0), .15, 8, .05, ry=PI / 2, nabe=MS2); bx(k, EI2, (0, h - .22, -.34), (.2, .2, .18), ohne=()); lat(k, [(.05, -.02), (.05, .02)], MS, 7, (0, h + .06, l - .02), rz=PI / 2, cap=MS); stange(k, ROPE, (0, h + .04, l), (0, .55, l), .01, 3); stange(k, ROPE, (0, h + .13, l - .05), (.05, h * .42, .05), .01, 3); last and kiste_(k, (0, .33, l), .24)
def blumen(k, p, w=.5, ry=0):
    with k.at(p, ry): bx(k, KU, (0, 0, 0), (w, .12, .15)); n = max(2, round(w / .13)); [(k.cone(0x6a9450, (-w / 2 + w * (i + .5) / n, .1, 0), .055, .12, 5), perle(k, (RO, MS2, EM)[i % 3], (-w / 2 + w * (i + .5) / n, .23, 0), .035)) for i in range(n)]
def staender(k, p, ry=0, w=.8, kind='spear', n=4): stand_(k, p, ry, w, kind, n, HO2)
def hinten_(k, c, p, r, n=12):
    with k.at(p, PI): disc(k, c, (0, 0, 0), r, n)
def ziel(k, p, ry=0, s=1.):
    """Zielscheibe als Uhr"""
    with k.at(p, ry, s): [k.beam(HO2, (e * .22, 0, .05), (e * .1, .72, -.1), .05, .05, 0) for e in (1, -1)]; k.beam(HO2, (0, 0, -.36), (0, .6, -.1), .05, .05, 0); rng(k, HO, (0, .55, -.04), .32, .05, 12); hinten_(k, HO, (0, .55, -.05), .32); [disc(k, c, (0, .55, .014 + i * .008), .32 * q, 12) for i, (c, q) in enumerate(((T, .92), (EM, .66), (RO, .36)))]; [k.rod(HO, (x, y, .03), (x * 1.2, y + .06, .24), .011, 3) for x, y in ((.08, .62), (-.05, .5))]
def puppe(k, p, ry=0):
    """Übungsgegner: Stehaufmännchen aus Blech"""
    with k.at(p, ry): lat(k, [(.05, 0), (.19, .09), (.2, .2), (.13, .36), (.08, .42)], [EI, RO, EM, RO], 9, cap=RO); k.ball(MS, (0, .53, 0), .11, 1); [disc(k, SW, (e * .04, .55, .1), .02, 5) for e in (1, -1)]; k.cone(T, (0, .61, 0), .08, .14, 7, m='t')
def haspel(k, p, ry=0, s=1.):
    """Schaugetriebe: zwei große Zahnräder im Eichenrahmen"""
    with k.at(p, ry, s): [bx(k, BA, (e * .5, 0, 0), (.09, 1., .12)) for e in (1, -1)]; bx(k, BA, (0, .98, 0), (1.18, .09, .14), ohne=()); bx(k, BA2, (0, 0, 0), (1.1, .1, .3)); rad_(k, MS, (-.16, .52, 0), .3, 12, .08, nabe=KU2, hinten=True); rad_(k, KU, (.25, .66, .0), .17, 8, .08, rz=.2, nabe=MS2, hinten=True); [k.rod(EI, (x, y, -.12), (x, y, .12), .03, 6) for x, y in ((-.16, .52), (.25, .66))]
def glockenstuhl(k, p, r=.2, h=.5, ry=0):
    with k.at(p, ry): [bx(k, BA, (e * (r + .12), 0, 0), (.07, h, .07)) for e in (1, -1)]; bx(k, BA, (0, h - .03, 0), (2 * r + .36, .07, .1), ohne=()); lat(k, [(r, h - .08 - r * 1.7), (r * .8, h - .05 - r * 1.4), (r * .55, h - .1 - r * .5), (r * .4, h - .08)], MS2, 9, cap=False); lat(k, [(r * .55, h - .1 - r * .5), (r * .8, h - .05 - r * 1.4), (r, h - .08 - r * 1.7)][::1], MS3, 9, cap=False) if 0 else None; k.ball(EI2, (0, h - .1 - r * 1.75, 0), r * .24, 0)
# ====================================================================== Haupthallen (4 × 4)
def hall_0_52(k):                                                       # Erfinderlager: Tonnenhaus mit Giebeluhr, Kesselhütte, kleiner Uhrturm, Werkbank, Räderstapel
    bod(k, 5.85, 5.85, GND); pflaster(k, (0, 0, 1.5), 3.0, 1.7); haus(k, (-.35, 0, -.9), 2.3, 2.1, .85, 1, 0, 1.05, 'tonne', 0., (-.78, .78), 4, r=.42, schl=-1, band=(1, 3)); kesselhaus(k, (1.75, 0, -1.2), .72, .75, 0, True); uhrturm(k, (1.65, 0, .55), .62, 1.95, None, 0, .5, .62, kopf=.72, fen_=False)
    zrad(k, (.8, .55, .15), .2, 0, MS); zrad(k, (.55, .8, .15), .13, 0, KU, 8); werkbank(k, (-2.0, 0, .75), .5, .9); raeder(k, (-1.55, 0, 1.55)); [(blech(k, p, r, 1.1, c, art=a, hut=h_)) for p, r, c, a, h_ in (((-1.2, .04, 1.1), 1.8, T, 0, KU), ((.55, .05, 1.35), -.5, KU, 1, T), ((1.5, .02, 1.6), -.3, T, 2, RO))]
    kohle(k, (2.35, 0, -.2), .9); [kiste_(k, (x, 0, z), s, r) for x, z, s, r in ((-2.25, -.35, .3, .3), (-2.3, 0, .24, -.2))]; fass(k, (-2.35, 0, -.8)); [fahne(k, (e * 2.45, 0, 2.3), 1.7) for e in (1, -1)]; lampe(k, (-.75, .05, 1.0)); lampe(k, (.75, .05, 1.0)) if 0 else None; schlot(k, (.45, 1.6, -1.5), .75, .09, ZI, True); k.mark('spots', (0, 0, 2.5), PI)
def kesselhaus(k, p, r=.7, h=.8, ry=0, rauch=False, tuer_=True, n=10, C=(PAT, KU), hoch=.62):
    """Rundes Haus aus einem alten Kupferkessel mit Kuppel, Bullaugen und Schornstein"""
    with k.at(p, ry):
        lat(k, [(r * 1.07, 0), (r * 1.07, .12), (r, .14), (r, h)], [ZI2, ZI, KU], n, ph=PI / n, cap=False); [lat(k, [(r * 1.03, y), (r * 1.03, y + .06)], MS, n, ph=PI / n, cap=False) for y in (h * .3, h * .82)]; a = r * math.cos(PI / n); halbkugel(k, (0, h, 0), r * 1.04, r * .72, C, n)
        tuer_ and tuer(k, (0, 0, a + .05), .28, h * .72); [rfen(k, (math.sin(b) * a, h * .58, math.cos(b) * a), .1, b) for b in (TAU / n * 2, -TAU / n * 2, TAU / n * 4, -TAU / n * 4)]; schlot(k, (r * .45, h + r * .3, -r * .35), hoch, .07, KU2, rauch); leitung(k, [(-r * .55, h * .9, -r * .75), (-r * .85, h * .9, -r * .95), (-r * .85, 0, -r * .95)], .04)
def hall_1_52(k):                                                       # Zunfthaus: zwei Geschosse unter dem Runddach, Uhrturm rechts, Kesselanbau links, offenes Getriebe
    bod(k, 5.85, 5.85, GND); pflaster(k, (0, 0, 1.6), 3.6, 2.0); haus(k, (0, 0, -.95), 2.9, 2.2, .82, 2, 0, 1.3, 'tonne', 0., (-1.05, -.55, .55, 1.05), 5, r=.56, band=(1, 3), laden=True); uhrturm(k, (1.95, 0, -.15), .95, 3.05, None, 0, .85, 1.0, tuer_=True)
    haus(k, (-2.0, 0, -1.05), 1.1, 1.7, .8, 1, 0, .55, 'tonne', None, (), 2, uhr_=False, schl=-1, band=(0,)); kessel_(k, (-2.05, 0, .35), .36, .85, KU, 2, uhr_=0.); leitung(k, [(-1.72, .7, .35), (-1.4, .7, .35), (-1.4, .7, .1)], .045); [zrad(k, (x, y, .16), r, 0, c, n, rz=o) for x, y, r, c, n, o in ((-1.05, .92, .2, MS, 9, 0), (-.74, 1.02, .13, KU, 7, .2))]; behang(k, (.0, 1.62, .15), .4, .72)
    schlot(k, (-.9, 2.3, -1.6), 1.0, .11, ZI, True); schlot(k, (-2.1, 1.2, -1.5), .7, .08, ZI); [blech(k, p, r, 1.1, c, art=a, hut=h_) for p, r, c, a, h_ in (((-.9, .06, 1.2), .6, T, 1, SW), ((.85, .06, 1.35), -.7, KU, 0, T), ((1.6, .05, 1.0), .1, T, 2, RO), ((-1.7, .03, 1.5), 1.2, PAT, 0, T))]; haspel(k, (-2.0, 0, 2.0), .35, .75); raeder(k, (2.2, 0, 1.2)); [fahne(k, (e * 2.5, 0, 2.35), 1.9) for e in (1, -1)]; [lampe(k, (e * .62, .06, .75), .75) for e in (1, -1)]; k.mark('spots', (0, 0, 2.6), PI)
def hall_2_52(k):                                                       # Palast der Uhrmacher: großes Runddach mit Riesenuhr und Räderwerk, zwei Uhrtürme, Kuppel, Kesselhöfe, Schlüssel im Rücken
    bod(k, 5.9, 5.9, GND, 22); pflaster(k, (0, 0, 1.75), 4.4, 1.9); haus(k, (0, 0, -.85), 2.7, 2.7, 1.0, 2, 0, 1.45, 'tonne', 0., (-1.0, -.52, .52, 1.0), 5, r=.62, band=(1, 4), laden=True, over=.14, sock=.2)
    [uhrturm(k, (e * 1.95, 0, -.05), 1.02, 3.6, None, 0, 1.0, 1.15, st=1, tuer_=True, kopf=1.0) for e in (1, -1)]; [haus(k, (e * 2.05, 0, -1.65), 1.15, 1.7, .95, 1, 0, .6, 'tonne', None, (), 2, uhr_=False, band=(1,)) for e in (1, -1)]
    halbkugel(k, (0, 3.42, -1.45), .5, .55, (PAT, KU), 10); lat(k, [(.5, 3.1), (.5, 3.42)], KU, 10, (0, 0, -1.45), cap=False); [rfen(k, (math.sin(b) * .48, 3.27, -1.45 + math.cos(b) * .48), .07, b, 7) for b in (0, PI / 2, PI, -PI / 2)]
    bx(k, BA, (0, 1.93, .54), (2.3, .1, .16), ohne=()); [zrad(k, (e * x, y, .53), r, 0, c, n, rz=o) for x, y, r, c, n, o in ((.98, 2.32, .24, MS, 10, 0), (.72, 2.02, .15, KU, 8, .1)) for e in (1, -1)]; aufzug(k, (0, 1.04, -2.2), 1.6, PI, .3)
    [schlot(k, (e * 1.05, 2.9, -1.75), 1.05, .11, ZI, e > 0) for e in (1, -1)]; [kessel_(k, (e * 2.55, 0, .75), .28, .75, KU, 2, uhr_=0.) for e in (1, -1)]; [behang(k, (e * .52, 1.0 - .02, .53), .24, .5) for e in (1, -1)] if 0 else [behang(k, (e * 1.95, 2.35, .47), .4, .8) for e in (1, -1)]
    [blech(k, p, r, 1.1, c, art=a, hut=h_) for p, r, c, a, h_ in (((-.95, .06, 1.3), .5, T, 1, SW), ((.95, .06, 1.3), -.5, T, 1, SW), ((-1.75, .05, 1.8), 1.0, KU, 0, T), ((1.5, .05, 1.95), -1.2, PAT, 2, T))]; haspel(k, (-2.2, 0, 2.15), .3, .8); baum(k, (2.3, 0, 2.0), 1.15); [lampe(k, (e * .62, .06, 1.0), .8) for e in (1, -1)]; [fahne(k, (e * 2.6, 0, 2.55), 2.0) for e in (1, -1)]; k.mark('spots', (0, 0, 2.8), PI)
# ====================================================================== Wohnhäuser (2 × 2)
def kuckuck(k, p, w=1.0, d=.95, h=.7, dach=.8, ry=0, st=1, zapfen=True, f=(), band=(1,)):
    """Kuckucksuhrhaus: steiles Giebeldach mit geschnitztem Laub, große Uhr, darüber das Türchen des Kuckucks, Zapfen als Gewichte"""
    with k.at(p, ry):
        y = haus(k, (0, 0, 0), w, d, h, st, 0, dach, 'giebel', 0., f, 3, uhr_=False, band=band, over=.17); z = d / 2; uhr(k, (0, y + dach * .13, z + .02), min(.2, w * .2), 0, .6, -.9, 8); kiste(k, HO2, (0, y + dach * .5, z + .06), (.17, .18, .12), ohne=()); vi(k, SW, rundP(.1, .14), 0) if 0 else None
        with k.at((0, y + dach * .5, z + .12)): vi(k, DU, rundP(.11, .15), .004); k.ball(RO, (0, .07, .05), (.04, .04, .06), 0); k.cone(MS2, (0, .075, .1), .015, .05, 4, (PI / 2, 0, 0))
        [k.cone(c, (e * (w * .5 + .02) * q, y - .04 - (1 - q) * dach * -.9, z + .13), .07, .16, 4, (0, 0, e * .9)) for q in (.95, .6) for e in (1, -1) for c in (0x6a9450,)]
        if zapfen: [(stange(k, EI, (x, y - .02, z + .07), (x, y - l, z + .07), .008, 3), lat(k, [(0, -.17), (.045, -.1), (.03, 0)], MS3, 6, (x, y - l, z + .07), cap=MS3)) for x, l in ((-.24, .2), (.24, .34))]
        return y
def fhome_52_0(k):                                                      # a: Tonnenhäuschen mit Giebeluhr, Schlüssel an der Seite
    bod(k, 2.85, 2.85, GND); haus(k, (-.15, 0, -.35), 1.5, 1.35, .7, 1, 0, .7, 'tonne', 0., (-.5, .5), 3, r=.24, schl=1); schlot(k, (-.55, 1.1, -.7), .62, .07, ZI, True); raeder(k, (.95, 0, .7), .85); fass(k, (-1.05, 0, .55)); blech(k, (.35, 0, .85), .5, 1.05); blumen(k, (-.65, 0, .5), .4)
def fhome_52_0_b(k):                                                    # b: Kesselhaus mit Kuppel
    bod(k, 2.85, 2.85, GND); kesselhaus(k, (-.1, 0, -.25), .82, .82, 0, True); werkbank(k, (.95, 0, .75), -.6, .7); kiste_(k, (-1.0, 0, .65), .26, .3); blech(k, (-.3, 0, .95), -.3, 1.05, KU, hut=T, art=1); ventil(k, (-.8, .35, .25), -1.1); feder(k, (1.05, 0, -.75), .08, .32)
def fhome_52_0_c(k):                                                    # c: Kuckucksuhrhäuschen
    bod(k, 2.85, 2.85, GND); kuckuck(k, (0, 0, -.3), 1.25, 1.2, .72, .95, f=(-.42, .42)); schlot(k, (.35, 1.05, -.6), .6, .07, ZI, True); blech(k, (-.7, 0, .8), .4, 1.05, PAT, hut=T); lampe(k, (.6, 0, .7), .6); kiste_(k, (1.05, 0, .3), .24, .4); aufzug(k, (-.625, .42, -.3), .85, -PI / 2)
def fhome_52_1(k):                                                      # a: Fachwerkhaus mit Runddach, Kessel an der Seite, Getriebe über der Tür
    bod(k, 2.85, 2.85, GND); haus(k, (-.25, 0, -.35), 1.55, 1.6, .9, 1, 0, .85, 'tonne', -.05, (-.55, .48), 3, r=.32, schl=-1, laden=True, band=(1, 3)); kessel_(k, (.92, 0, -.45), .3, .95, KU, 2, uhr_=.4, band=.72); leitung(k, [(.7, .8, -.45), (.62, .8, -.45), (.52, .8, -.45)], .04); schlot(k, (.1, 1.45, -.85), .7, .08, ZI, True); zrad(k, (.68, .2, .46), .15, 0, MS); blech(k, (.35, 0, .95), .3, 1.05); blumen(k, (-.75, 0, .58), .45); raeder(k, (1.05, 0, .55), .7)
def fhome_52_1_b(k):                                                    # b: hohe Kuckucksuhr, zwei Geschosse
    bod(k, 2.85, 2.85, GND); kuckuck(k, (-.1, 0, -.35), 1.3, 1.35, .68, 1.0, 0, 2, True, (-.42, .42), (1,)); schlot(k, (.28, 1.75, -.75), .65, .08, ZI, True); liegkessel(k, (.95, 0, -.4), .2, .8, PI / 2); aufzug(k, (-.75, .5, -.35), .95, -PI / 2); blech(k, (.65, 0, .85), -.4, 1.05, T, hut=RO, art=2); lampe(k, (-.75, 0, .75), .65); fass(k, (1.05, 0, .45))
def fhome_52_1_c(k):                                                    # c: Kesselhaus mit Fachwerkflügel
    bod(k, 2.85, 2.85, GND); haus(k, (.45, 0, -.45), 1.35, 1.25, .85, 1, 0, .65, 'traufe', .15, (.48,), 3, laden=True, schl=1); kesselhaus(k, (-.62, 0, -.3), .62, 1.25, 0, True, False, 10, (PAT, KU), .6); uhr(k, (-.62, .78, .33), .2, 0, 2.2, .3, 8); zrad(k, (.02, .95, .19), .14, 0, KU, 8); werkbank(k, (.85, 0, .7), -.2, .7); blech(k, (-.35, 0, .85), .3, 1.05, KU, hut=T); kohle(k, (-1.1, 0, .6), .7)
def fhome_52_2(k):                                                      # a: hohes Uhrmacherhaus, drei Geschosse, Erker mit Getriebe
    bod(k, 2.85, 2.85, GND); haus(k, (-.1, 0, -.3), 1.65, 1.6, .74, 3, 0, .95, 'tonne', 0., (-.55, .55), 3, r=.36, laden=True, band=(1, 3), schl=-1); [schlot(k, (e * .5 - .1, 2.65, -.75), .75, .08, ZI, e > 0) for e in (1, -1)]; bx(k, MS, (-.1, 1.5, .6), (.6, .06, .26), ohne=()); bx(k, BA2, (-.1, .92, .58), (.52, .58, .2), ohne=(3,)); zrad(k, (-.2, 1.26, .68), .15, 0, MS2, 9); zrad(k, (.03, 1.12, .68), .1, 0, KU, 7, rz=.2); kessel_(k, (1.05, 0, -.5), .25, 1.1, KU, 3, uhr_=.3); blech(k, (.55, 0, .95), -.3, 1.05, T, hut=SW, art=1); lampe(k, (-.75, 0, .9), .7); blumen(k, (-.62, 0, .62), .4)
def fhome_52_2_b(k):                                                    # b: Spieldosenhaus: offene Stiftwalze in der Front, Deckelhaube, tanzende Figur auf dem Dach
    bod(k, 2.85, 2.85, GND); wand(k, (0, 0, -.35), 1.75, .8, 1.5, 4, sock=.16); tuer(k, (0, 0, .44), .3, .56); [fen(k, (e * .55, .3, .4), .17, .3, 0, True) for e in (1, -1)]; [fen(k, (x, .3, -1.1), .16, .3, PI) for x in (-.5, .5)]; [fen(k, (e * .875, .3, -.35), .16, .3, e * PI / 2) for e in (1,)]; aufzug(k, (-.875, .45, -.35), 1.0, -PI / 2)
    bx(k, HO2, (0, .8, -.35), (1.9, .08, 1.65), ohne=()); bx(k, HO, (0, .88, -.5), (1.7, .72, 1.1)); bx(k, DU, (0, .92, .08), (1.4, .62, .1), ohne=()); lat(k, [(.25, -.62), (.25, .62)], MS, 10, (0, 1.24, .13), rz=-PI / 2, cap=MS3); [perle(k, KU2, (k.R(-.55, .55), 1.24 + math.sin(a) * .25, .13 + math.cos(a) * .25), .022) for a in [k.R(-.4, 1.4) for _ in range(12)]]; [bx(k, MS2, (-.49 + i * .14, .94, .36), (.1, .035, .24 - i * .012), (-.25, 0, 0)) for i in range(8)]; [fen(k, (x, 1.05, -1.05), .16, .32, PI) for x in (-.5, 0, .5)]; [rfen(k, (e * .85, 1.24, -.5), .13, e * PI / 2) for e in (1, -1)]
    bx(k, HO2, (0, 1.6, -.4), (1.9, .07, 1.45), ohne=()); glohaube(k, (0, 1.67, -.5), 1.25, .75, [KU, T, DA, DA3, KU]); blech(k, (.72, 1.67, .05), .5, .85, RO, hut=MS2); blech(k, (-.72, 1.67, .05), -.5, .85, T, hut=MS2); schlot(k, (.72, 1.67, -.85), .75, .08, ZI, True); blech(k, (.6, 0, .95), -.4, 1.05, KU, hut=T); lampe(k, (-.6, 0, .85), .65)
def fhome_52_2_c(k):                                                    # c: Zwillingshaus mit Brücke und gemeinsamem Getriebe
    bod(k, 2.85, 2.85, GND); [haus(k, (e * .68, 0, -.35), 1.05, 1.5, .8, 2 if e > 0 else 1, 0, .6, 'tonne', 0., (-.32, .32), 2, r=.2, band=(1,), fw=.13) for e in (1, -1)]; schlot(k, (.9, 2.0, -.8), .7, .075, ZI, True); schlot(k, (-.9, 1.2, -.8), .8, .075, ZI); bx(k, BA, (0, .9, .2), (.5, .08, .3), ohne=()); halbkugel(k, (-.68, 1.36, -.55), .28, .3, (PAT, KU), 8)
    zrad(k, (-.12, 1.32, .42), .26, 0, MS, 11); zrad(k, (.2, 1.13, .42), .15, 0, KU, 8, rz=.25); [bx(k, BA, (x, .94, .36), (.07, .6, .1), ohne=()) for x in (-.12,)]; aufzug(k, (-1.205, .5, -.35), .9, -PI / 2); leitung(k, [(1.2, .3, -.8), (1.3, .3, -.8), (1.3, 1.3, -.8), (1.2, 1.3, -.8)], .04); blech(k, (0, 0, .95), .1, 1.05, T, hut=SW, art=1); raeder(k, (-.02, 0, .6), .55); blumen(k, (1.05, 0, .62), .35)
# ====================================================================== Volksbau: Große Uhr
def glocke(k, p, r=.3, c=MS2): lat(k, [(r, 0), (r * .92, r * .18), (r * .68, r * .6), (r * .6, r * 1.15), (r * .3, r * 1.45), (0, r * 1.5)], [KU, c, c, c, c], 10, p, cap=False); lat(k, [(r * .9, .01), (r * .5, r * .5)], MS3, 10, p, cap=False); x, y, z = p; k.add([(x + math.sin(i / 10 * TAU) * r * .97, y + .015, z + math.cos(i / 10 * TAU) * r * .97) for i in range(10)], [tuple(range(10))[::-1]], MS3, jit=0); k.ball(EI2, (x, y - .03, z), r * .18, 0); stange(k, EI, (x, y + r * 1.45, z), (x, y + r * 1.8, z), .03, 5)
def hammermann(k, p, s=1., seite=1):
    """Blechmann mit erhobenem Hammer, schlägt zur Mitte (seite = Richtung der Glocke auf x)"""
    with k.at(p, seite * PI / 2, s):
        blech(k, (0, 0, 0), 0, 1., T if seite > 0 else RO, hut=SW, art=1); stange(k, MS, (-.1, .35, 0), (-.05, .5, .16), .03, 4, ende=True); stange(k, HO2, (-.05, .42, .1), (-.05, .66, .3), .018, 4); k.box(KU2, (-.05, .62, .3), (.1, .1, .2), (.7, 0, 0), b=0)
def uniq_52(k):                                                         # Große Uhr: quadratischer Turm, unten offenes Räderwerk zwischen Eichenpfeilern, darüber das Riesenzifferblatt, oben zwei Glocken mit Hammermännchen
    bod(k, 4.4, 4.4, GND, 20); pflaster(k, (0, 0, .9), 3.9, 2.2); z0 = -.35
    with k.at((0, 0, z0)):
        stumpf(k, ST2, (0, 0, 0), 2.75, 2.5, 2.55, 2.3, .16); ziegel(k, (0, .16, 0), 2.4, .3, 2.15, 0, ZI, 26); bx(k, MS, (0, .46, 0), (2.5, .07, 2.25), ohne=())
        [(bx(k, BA, (x * 1.05, .53, z * .92), (.26, 1.5, .26)), [bx(k, MS, (x * 1.05, y, z * .92), (.3, .07, .3), ohne=()) for y in (.75, 1.65)]) for x in (1, -1) for z in (1, -1)]; bx(k, DU, (0, .53, -.35), (1.75, 1.5, 1.0), ohne=(0, 1)); [k.beam(BA2, (e * .95, 1.55, s * .92), (e * .55, 2.0, s * .92), .1, .1, 0) for e in (1, -1) for s in (1, -1)]
        for x, y, r, c, n, o, z in ((-.35, 1.2, .52, MS, 14, 0, .5), (.42, 1.47, .33, KU, 10, .1, .5), (.5, .87, .27, MS2, 9, .2, .53), (-.82, .78, .2, KU, 8, 0, .56), (.02, 1.72, .17, EI, 8, .1, .6)): rad_(k, c, (x, y, z), r, n, .1, rz=o, nabe=KU2 if c != KU else MS2); r > .4 and [vi(k, DU, [(x + math.sin(a + b) * r * q, y + math.cos(a + b) * r * q) for q, b in ((.42, -.3), (.42, .3), (.68, .42), (.68, -.42))][::-1] if 0 else [(x + math.sin(a + b) * r * q, y + math.cos(a + b) * r * q) for q, b in ((.44, .3), (.44, -.3), (.68, -.36), (.68, .36))][::-1], z + .055) for i in range(5) for a in [i / 5 * TAU]]; k.rod(EI, (x, y, .1), (x, y, z + .07), .04, 6)
        [[zrad(k, (e * .88, y, z), r, e * PI / 2, c, n) for y, z, r, c, n in ((1.35, -.3, .38, MS, 12), (.85, .1, .22, KU, 9))] for e in (1, -1)]; tuer(k, (0, .53, -.86), .36, .7, PI, stufe=False); [bx(k, ST3, (0, 0, -1.5 + i * .14), (.7, .16 + i * .15, .16)) for i in range(3)]; [zrad(k, (e * .6, 1.45, -.85), .24, PI, MS, 9) for e in (1, -1)]
        bx(k, MS, (0, 2.0, 0), (2.62, .1, 2.35), ohne=()); nietreihe(k, (-1.3, 2.05, 1.19), (1.3, 2.05, 1.19), 11, MS2, .03); y0, B, D, H = 2.1, 2.55, 2.25, 2.5; bx(k, PU, (0, y0, 0), (B, H, D))
        for a, L, o in ((0, B, D / 2), (PI / 2, D, B / 2), (PI, B, D / 2), (-PI / 2, D, B / 2)):
            with k.at((0, y0, 0), a), k.at((0, 0, o)): [pl(k, BA, (e * (L / 2 - .05), 0, 0), (.16, H, .05)) for e in (1, -1)]; [pl(k, BA, (0, y, 0), (L, .12, .045)) for y in (0, H - .12)]; [dg(k, BA2, (e * (L / 2 - .1), yy), (e * (L / 2 - .62), y2), .08, .035) for e in (1, -1) for yy, y2 in ((.55, .1), (H - .55, H - .1))]; a and (uhr(k, (0, H / 2, 0), .72, 0, .9, -.4, 12, 14, tief=.07), [rfen(k, (e * .85, .3, 0), .1) for e in (1, -1)])
        cy = y0 + H / 2; R = 1.06; Z = D / 2; n = 20; g = lambda q, z: [(math.sin(i / n * TAU) * q, cy + math.cos(i / n * TAU) * q, z) for i in range(n)]
        k.add(g(R * 1.17, Z) + g(R * 1.14, Z + .1) + g(R * 1.02, Z + .1) + g(R, Z + .05), [(j * n + i, j * n + n + i, j * n + n + (i + 1) % n, j * n + (i + 1) % n) for j in range(3) for i in range(n)], MS, jit=.03); k.add(g(R * 1.005, Z + .055), [tuple(range(n))[::-1]], EM, 'g', jit=0); k.add(g(R * .62, Z + .06) + g(R * .58, Z + .06), [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)][::1], MS, jit=0)
        for i in range(12): a = i / 12 * TAU; w = .055 if i % 3 == 0 else .03; x, y = math.sin(a), math.cos(a); k.add([(x * R * q + y * e * w, cy + y * R * q - x * e * w, Z + .064) for q, e in ((.7, -1), (.7, 1), (.93, 1), (.93, -1))], [(0, 1, 2, 3)], T if i % 3 == 0 else SW, 't' if i % 3 == 0 else 'v', jit=0)
        with k.at((0, cy, Z + .07), 0, 1, 0, -1.05): zeiger_(k, .58, .075, SW)                    # Stundenzeiger fest, steht auf zwei Uhr
        bx(k, MS, (0, y0 + H, 0), (B + .2, .1, D + .2), ohne=()); bx(k, T, (0, y0 + H + .1, 0), (B + .08, .1, D + .08), ohne=(0,)); yb = y0 + H + .2
        [(bx(k, BA, (x * 1.16, yb, z * 1.0), (.13, .34, .13)), perle(k, MS2, (x * 1.16, yb + .38, z * 1.0), .08)) for x in (1, -1) for z in (1, -1)]; [stange(k, MS, a_, b_, .03, 4) for a_, b_ in (((-1.16, yb + .26, 1.), (1.16, yb + .26, 1.)), ((-1.16, yb + .26, -1.), (1.16, yb + .26, -1.)), ((-1.16, yb + .26, -1.), (-1.16, yb + .26, 1.)), ((1.16, yb + .26, -1.), (1.16, yb + .26, 1.)))]
        [bx(k, BA, (x, yb, z), (.11, 1.12, .11)) for x in (-.76, 0, .76) for z in (-.3,)]; [k.beam(BA2, (x, yb, .35), (x, yb + 1.06, -.26), .07, .07, 0) for x in (-.76, .76)]; bx(k, BA, (0, yb + 1.05, -.12), (1.75, .1, .5), ohne=()); [glocke(k, (e * .38, yb + .42, .02), .33) for e in (1, -1)]; [hammermann(k, (-e * .93, yb, .3), 1.2, e) for e in (1, -1)]
        satt(k, (0, yb + 1.13, -.12), 1.7, .5, .32, .1, 0, .08, 2, (0,), .45, PU); rad_(k, MS2, (0, yb + 1.24, .26), .16, 9, .05, nabe=KU2)
    k.L; 
    with k.part('sails', (0, cy, z0 + Z + .1)): zeiger_(k, .93, .06, KU2); k.ball(MS2, (0, 0, .03), .085, 0)
    aufzug(k, (1.19, .3, .1 - .35), 1.2, PI / 2, .3) if 0 else None; [lampe(k, (e * .8, .05, 1.55), .75) for e in (1, -1)]; [fahne(k, (e * 2.02, 0, 2.0), 1.75) for e in (1, -1)]; blech(k, (-.45, .05, 1.35), 2.8, 1.05, T, hut=KU); blech(k, (.35, .05, 1.6), 3.5, 1.05, PAT, hut=T, art=1); haspel(k, (-1.75, 0, .55), PI / 2 - .3, .7); raeder(k, (1.75, 0, .45), 1.); [baum(k, (e * 1.8, 0, -1.7), 1.) for e in (1, -1)]; k.mark('spots', (0, 0, 2.1), PI)
def zeiger_(k, l, w, c, z=0.):
    """Spatenzeiger vom Ursprung nach oben, flach, 3 Zentimeter dick"""
    P = [(-w * .7, -l * .2), (w * .7, -l * .2), (w * .55, l * .58), (w * 2., l * .7), (0, l), (-w * 2., l * .7), (-w * .55, l * .58)]; n = len(P); k.add([(x, y, z + .035) for x, y in P] + [(x, y, z) for x, y in P], [tuple(range(n)), tuple(range(n, 2 * n))[::-1]] + [(n + i, n + (i + 1) % n, (i + 1) % n, i) for i in range(n)], c, jit=0)
# ====================================================================== Bauten 3 × 3
def n52_barracks_0(k):                                                  # Zinnsoldatenkammer: langes Tonnenhaus mit offener Schachtel, Stehaufmännchen
    bod(k, 4.4, 4.4, GND, 18); haus(k, (-.5, 0, -1.05), 2.3, 1.55, .8, 1, 0, .8, 'quer', 0., (-.75, .75), 5, laden=True, band=(1, 3), schl=None); uhr(k, (-.5, 1.02, -.12), .22, 0, 1., -.5, 8); schachtel(k, (1.4, 0, -.95)); sand(k, (0, 0, 1.0), 3.3, 1.6, 0xb8a676); [puppe(k, (x, .05, .85), r) for x, r in ((-1.0, .2), (0, 0), (1.0, -.2))]; staender(k, (-1.75, 0, .2), .3, .8); schlot(k, (-1.2, 1.2, -1.4), .75, .08, ZI, True); blech(k, (-.5, .05, 1.45), 2.9, 1.05, T, hut=SW, art=1); blech(k, (.5, .05, 1.45), 3.4, 1.05, T, hut=SW, art=1); [fahne(k, (e * 1.95, 0, 1.95), 1.6) for e in (1, -1)]; k.mark('spots', (0, 0, 2.0), PI)
def schachtel(k, p, ry=0, w=.95, d=.75, h=.5):
    """Riesige Spielzeugschachtel, darin aufgereihte Zinnsoldaten, Deckel lehnt daneben"""
    with k.at(p, ry): bx(k, RO, (0, 0, 0), (w, h, d)); bx(k, tint(RO, .8), (0, h - .1, d / 2), (w + .02, .06, .02), ohne=()) if 0 else None; bx(k, EM, (0, h * .25, d / 2), (w * .7, h * .5, .02), ohne=(3,)); zrad(k, (0, h * .5, d / 2 + .005), .1, 0, MS, 8, t=.03); bx(k, EM, (0, h, 0), (w * .88, .02, d * .86)); [blech(k, (x, h, z), 0, .85, T, hut=SW, art=1) for x in (-.27, 0, .27) for z in (-.15, .17)]; bx(k, RO, (w * .5 + .1, 0, 0), (.06, .72, d + .05), (0, 0, .12), ohne=())
def n52_barracks_1(k):                                                  # Kaserne: zwei Geschosse, Mittelbau mit Uhr, Zinnsoldaten in Nischen, Exerzierplatz
    bod(k, 4.4, 4.4, GND, 18); pflaster(k, (0, 0, .95), 3.6, 1.9); [haus(k, (e * 1.18, 0, -1.2), 1.35, 1.35, .74, 2, 0, .7, 'quer', None, (-.33, .33), 3, band=(1,), laden=True) for e in (1, -1)]; haus(k, (0, 0, -.95), 1.25, 1.7, .85, 2, 0, .8, 'tonne', 0., (), 2, r=.36, band=(1, 3), hinten=False, seiten=False); [nische(k, (e * .38, 1.0, -.1)) for e in (1, -1)]; rfen(k, (0, 1.25, -.1), .14); [schlot(k, (e * 1.55, 2.0, -1.5), .8, .09, ZI, e > 0) for e in (1, -1)]; behang(k, (0, .0, 0), .01, .01) if 0 else None
    [fen(k, (x, y, -1.8), .16, .3, PI) for x in (-.3, .3) for y in (.3, 1.1)]; [(staender(k, (e * 1.6, .05, -.1), -e * .2, .75, 'sword' if e > 0 else 'spear'), fahne(k, (e * 2.0, 0, 1.95), 1.8), lampe(k, (e * .55, .05, .2), .7), puppe(k, (e * 1.2, .06, .95), -e * .3)) for e in (1, -1)]; [blech(k, (x, .06, z), r, 1.05, T, hut=SW, art=1) for x, z, r in ((-.45, 1.0, 0), (0, 1.0, 0), (.45, 1.0, 0), (0, 1.55, PI))]; k.mark('spots', (0, 0, 2.0), PI)
def nische(k, p):
    with k.at(p): vi(k, MS, rundP(.3, .6), .012); vi(k, DU, rundP(.24, .56), .018); bx(k, MS, (0, -.04, .06), (.3, .04, .14), ohne=()); blech(k, (0, 0, .07), 0, .75, T, hut=SW, art=1)
def n52_range_0(k):                                                     # Schießbude: gestreifte Bude, Uhren als Scheiben, laufende Blechenten
    bod(k, 4.4, 4.4, GND, 18); haus(k, (-1.25, 0, -1.05), 1.4, 1.35, .72, 1, 0, .6, 'giebel', 0., (), 3, r=.18); [ziel(k, (x, 0, -1.35), 0, 1.05) for x in (.1, .95, 1.75)]; zaun(k, (-.35, -1.95), (2.05, -1.95), .42); zaun(k, (2.05, -1.95), (2.05, .1), .42); entenbahn(k, (.95, 0, -.45)); sand(k, (.3, 0, .75), 3.2, 1.7, 0xb8a676); staender(k, (-1.6, 0, .35), .3, .7, 'bow', 3); blech(k, (.2, .05, 1.2), PI, 1.05); blech(k, (1.1, .05, 1.25), PI + .15, 1.05, KU, hut=T); werkbank(k, (-1.55, 0, 1.3), .4, .75); [fahne(k, (e * 1.95, 0, 1.95), 1.55) for e in (1, -1)]; k.mark('spots', (0, 0, 2.0), PI)
def entenbahn(k, p, w=1.6, ry=0):
    """Laufband mit Blechenten auf Zahnrädern"""
    with k.at(p, ry): bx(k, HO, (0, .12, 0), (w, .1, .16), ohne=()); [rad_(k, KU, (e * w / 2, .17, .1), .14, 8, .04, nabe=MS2, hinten=True) for e in (1, -1)]; [bx(k, HO2, (e * w * .35, 0, 0), (.07, .13, .12)) for e in (1, -1)]; [(k.ball(MS2, (x, .3, 0), (.11, .07, .05), 0, 0, (0, 0, 0)), k.ball(c, (x + .08, .39, 0), .045, 0, m=mt(c)), k.cone(RO, (x + .11, .39, 0), .018, .05, 4, (0, 0, -PI / 2))) for x, c in ((-.5, T), (0, RO), (.5, T))]
def n52_range_1(k):                                                     # Schützenhaus: Halle mit Uhrturm, überdachte Bahn
    bod(k, 4.4, 4.4, GND, 18); haus(k, (-.95, 0, -1.0), 1.9, 1.75, .82, 2, 0, .85, 'tonne', 0., (-.62, .62), 4, r=.32, laden=True, band=(1, 3)); uhrturm(k, (.55, 0, -1.35), .8, 2.75, None, 0, .7, .85); [(bx(k, BA, (x, 0, z), (.09, 1.0, .09))) for x in (1.15, 2.0) for z in (-1.9, -.6, .5)]; tonnendach(k, (1.58, 1.0, -.7), .95, 2.5, .42, 0, .08, giebel=None, band=(1, 3)); [ziel(k, (x, 0, -1.65), 0, .85) for x in (1.38, 1.8)]; entenbahn(k, (1.58, 0, -.6), .7); schlot(k, (-1.45, 2.1, -1.4), .8, .09, ZI, True); pflaster(k, (-.4, 0, .9), 2.9, 1.6)
    staender(k, (-1.6, .05, .45), .2, .75, 'bow', 3); blech(k, (1.58, .02, .95), PI, 1.05); blech(k, (.35, .05, 1.0), -2.4, 1.05, KU, hut=T); blech(k, (-.7, .05, 1.2), .5, 1.05, T, hut=SW, art=1); kiste_(k, (.6, .05, .05), .26); werkbank(k, (-1.5, 0, 1.4), .3, .7); [fahne(k, (e * 1.98, 0, 1.95), 1.75) for e in (1, -1)]; k.mark('spots', (0, 0, 2.0), PI)
def messingpferd(k, p, ry=0, c=HO, s=1.05, decke=True):
    """Stehendes Spielzeugpferd aus Holz und Messing mit Schlüssel an der Flanke"""
    with k.at(p, ry, s):
        [(stange(k, MS, (x, .2, z), (x, .4, z), .032, 5, 1.3), stange(k, EI, (x, .03, z), (x, .2, z), .02, 4), bx(k, HO2, (x, 0, z), (.07, .05, .08))) for x in (.075, -.075) for z in (.18, -.18)]
        from units import loft
        loft(k, c, [(0, .47, -.3, .06, .07), (0, .46, -.2, .12, .12), (0, .46, .16, .115, .12), (0, .49, .28, .06, .07)], 7); stange(k, MS, (0, .48, .18), (0, .72, .34), .078, 6, .66); perle(k, MS3, (0, .73, .345), .06); stange(k, c, (0, .745, .31), (0, .66, .51), .062, 6, .75, ende=True, anfang=True); two_(k, [(0, .56, .14), (0, .83, .3), (0, .81, .37), (0, .6, .21)], RO); schlauch(k, RO, [(0, .5, -.29), (0, .48, -.37), (0, .24, -.38)], [.02, .035, .012], 4); [disc(k, 0xe8f8ff, (0, 0, 0), .02, 6, 'g') for _ in ()]
        for e in (1, -1):
            with k.at((e * .052, .735, .39), e * PI / 2): disc(k, 0xe8f8ff, (0, 0, .004), .022, 6, 'g'); disc(k, SW, (0, 0, .007), .01, 4)
        decke and [k.add([(e * .125, .4, -.13), (e * .125, .4, .1), (0, .592, .1), (0, .592, -.13)], [(0, 1, 2, 3)[::e]] , T, 't') for e in (-1, 1)]; stange(k, MS3, (.1, .48, -.2), (.2, .48, -.2), .012, 3); two_(k, [(.2, .42, -.26), (.2, .42, -.14), (.2, .48, -.19), (.2, .54, -.14), (.2, .54, -.26), (.2, .48, -.21)], MS2)
def n52_stable_0(k):                                                    # Pferch: offener Unterstand mit Runddach, Aufziehpferde, Wippe
    bod(k, 4.4, 4.4, GND, 18); [bx(k, BA, (x, 0, z), (.1, .95, .1)) for x in (-1.85, -.62, .62, 1.85) for z in (-1.8, -.75)]; bx(k, PU, (0, 0, -1.8), (3.7, .75, .06)); [pl(k, BA, (x, 0, -1.77), (.08, .75, .03)) for x in (-1.2, 0, 1.2)]; [fen(k, (x, .28, -1.83), .16, .28, PI) for x in (-1.25, 0, 1.25)]; bx(k, MS, (0, .92, -.75), (3.85, .08, .12), ohne=()); tonnendach(k, (0, .98, -1.28), 1.2, 3.8, .55, PI / 2, .1, band=(1, 4, 7), m=8); uhr(k, (0, 1.0, -.56), .2, 0, 2., .4, 8); [messingpferd(k, (x, 0, -1.2), r, c) for x, r, c in ((-1.25, .1, HO), (0, -.1, KU), (1.25, .15, BA2))]
    messingpferd(k, (.9, 0, .55), 1.9, HO); zaun(k, (-1.95, .1), (-1.95, 1.7)); zaun(k, (1.95, .1), (1.95, 1.7)); zaun(k, (-1.95, 1.7), (-.6, 1.7)); zaun(k, (.6, 1.7), (1.95, 1.7)); blech(k, (.2, 0, .75), 1.4, 1.05); trough(k, (-1.3, 0, .3), 0, .8, HO2); raeder(k, (-1.4, 0, 1.15), .8); [fahne(k, (e * 1.98, 0, 1.98), 1.55) for e in (1, -1)]; k.mark('spots', (0, 0, 2.0), PI)
def n52_stable_1(k):                                                    # Marstall: lange Halle mit Boxen, Karussell in der Mitte
    bod(k, 4.4, 4.4, GND, 18); pflaster(k, (0, 0, .8), 3.6, 1.8); haus(k, (0, 0, -1.3), 3.9, 1.2, .95, 1, 0, .7, 'quer', None, (), 8, band=(1, 4, 7), sock=.18, uhr_=False, seiten=True); boxen(k, (0, .02, -.665), 4, 3.6, .8, (HO, None, KU, BA2), HO2, BA); haus(k, (0, 0, -1.14), 1.05, 1.8, 1.15, 1, 0, .6, 'tonne', None, (), 2, r=.3, hinten=True, seiten=False, band=(1,)); tor_(k, (0, 0, -.2), .6, .85); schlot(k, (1.3, 1.5, -1.5), .7, .09, ZI, True); karussell(k, (0, .05, .95))
    messingpferd(k, (-1.55, .03, .5), .5, KU); blech(k, (-1.2, .03, .85), -.5, 1.05); blech(k, (1.5, .03, .4), -.6, 1.05, KU, hut=T, art=1); hayb(k, (1.75, 0, -.35), .3); [fahne(k, (e * 2.0, 0, 1.95), 1.7) for e in (1, -1)]; k.mark('spots', (0, 0, 2.0), PI)
def karussell(k, p, r=.72):
    with k.at(p): lat(k, [(r, 0), (r, .08)], MS, 12, cap=HO); stange(k, KU, (0, .08, 0), (0, 1.1, 0), .06, 7); lat(k, [(r * 1.08, .98), (r * 1.08, 1.08), (0, 1.5)], [T, T], 12, m='t', cap=False); [k.add([(math.sin(a) * r * 1.09, .985, math.cos(a) * r * 1.09), (math.sin(b) * r * 1.09, .985, math.cos(b) * r * 1.09), (0, 1.505, 0)], [(0, 1, 2)], EM) for i in range(0, 12, 2) for a, b in [(i / 12 * TAU, (i + 1) / 12 * TAU)]]; k.add([(math.sin(i / 12 * TAU) * r * 1.08, .98, math.cos(i / 12 * TAU) * r * 1.08) for i in range(12)], [tuple(range(12))[::-1]], BA2); perle(k, MS2, (0, 1.53, 0), .06); [(stange(k, MS2, (math.sin(a) * r * .68, .08, math.cos(a) * r * .68), (math.sin(a) * r * .68, 1.05, math.cos(a) * r * .68), .013, 4), messingpferd(k, (math.sin(a) * r * .68, .16, math.cos(a) * r * .68), a + PI / 2, c, .62, True)) for i, c in enumerate((HO, KU, BA2)) for a in [i / 3 * TAU + .4]]
def bude(k, p, ry=0, w=1.1, waren=0, C=(T, EM)):
    """Marktstand mit gestreiftem Tuch; waren 0 Uhren, 1 Rädchen, 2 Blechspielzeug"""
    with k.at(p, ry):
        [bx(k, BA, (x * w / 2, 0, z), (.06, .95 if z > 0 else 1.15, .06)) for x in (1, -1) for z in (.3, -.3)]; awn(k, (0, 1.17, -.36), w + .14, .82, .24, 6, C[0], C[1], 0, 't', 'v'); bx(k, HO, (0, .36, .12), (w, .05, .4), ohne=()); bx(k, HO2, (0, 0, .28), (w - .04, .36, .04), ohne=(0,)); zrad(k, (0, .19, .3), .11, 0, MS, 8, t=.03)
        if waren == 0: [(uhr(k, (x, .56, -.02), .1, 0, a, b, 4, 8, hell=False)) for x, a, b in ((-w * .33, 1, 0), (0, .4, 2), (w * .33, 2, -1))]; [bx(k, c, (x, .41, -.08), (.13, .3, .1)) for x, c in ((-w * .33, HO2), (0, KU), (w * .33, HO))]
        elif waren == 1: [rad_(k, c, (x, .43 + j * .035, z), r, 8, .03, rx=-PI / 2, nabe=n) for j, x, z, r, c, n in ((0, -w * .3, .15, .11, MS, KU2), (1, -w * .3, .15, .08, KU, MS2), (0, 0, .12, .12, KU, MS2), (0, w * .3, .16, .09, MS2, KU2))]; feder(k, (w * .05, .43, .0), .045, .16, EI, 9)
        else: [blech(k, (x, .41, .12), 0, .55, c, hut=h, art=a) for x, c, h, a in ((-w * .33, RO, MS2, 0), (0, T, SW, 1), (w * .33, PAT, RO, 2))]
def n52_market_0(k):                                                    # Trödelmarkt der Uhrmacher
    bod(k, 4.4, 4.4, GND, 18); pflaster(k, (0, 0, .2), 3.4, 3.2); bude(k, (-1.3, .02, -1.25), .25, 1.15, 0); bude(k, (.1, .02, -1.5), 0, 1.15, 1, (EM, T)); bude(k, (1.45, .02, -1.15), -.3, 1.1, 2); werkbank(k, (-1.6, .02, .45), 1.2, .8); standuhr(k, (.0, .04, .1), 1.); [kiste_(k, p, s, r) for p, s, r in (((1.6, 0, .4), .3, .2), ((1.75, 0, .75), .24, -.3), ((-.75, 0, -1.75), .24, .1))]; blech(k, (.6, .04, -.5), 2.7, 1.05); blech(k, (-.6, .04, -.2), -2.4, 1.05, KU, hut=T, art=1); blech(k, (.95, .04, .9), -.8, 1.05, PAT, hut=T); [fahne(k, (e * 1.98, 0, 1.95), 1.6) for e in (1, -1)]; k.mark('spots', (0, 0, 2.0), PI)
def standuhr(k, p, s=1.):
    """Freistehende Marktuhr auf Säule mit vier Zifferblättern"""
    with k.at(p, 0, s):
        lat(k, [(.26, 0), (.24, .12), (.12, .2), (.07, .3), (.06, 1.05), (.12, 1.12)], [ST2, ST3, EI2, EI2, MS], 8, cap=MS); bx(k, BA2, (0, 1.12, 0), (.42, .44, .42), ohne=()); [uhr(k, (0, 0, 0), .15) for _ in ()]
        for a in range(4):
            with k.at((0, 1.34, 0), a * PI / 2): uhr(k, (0, 0, .21), .155, 0, .7, -.8, 4, 10)
        haube(k, (0, 1.56, 0), .46, [(1.15, 0), (.8, .1), (.3, .22), (0, .34)], [T, KU, DA])
def n52_market_1(k):                                                    # Uhrenbörse: offene Halle im Erdgeschoss, darüber Fachwerk mit Runddach, Marktuhr davor
    bod(k, 4.4, 4.4, GND, 18); pflaster(k, (0, 0, .3), 3.9, 3.4); [bx(k, ZI, (x, 0, z), (.24, .95, .24)) for x in (-1.6, -.55, .55, 1.6) for z in (-.35, -1.75)]; [bx(k, ST3, (x, .9, z), (.32, .07, .32), ohne=()) for x in (-1.6, -.55, .55, 1.6) for z in (-.35, -1.75)]; bx(k, mix(PU2, DU, .4), (0, 0, -1.4), (3.2, .95, .06)); [fen(k, (x, .3, -1.43), .2, .4, PI) for x in (-1.05, 0, 1.05)]; bx(k, BA, (0, .95, -1.05), (3.7, .1, 1.75), ohne=()); haus(k, (0, 1.05, -1.05), 3.5, 1.55, .72, 1, 0, .8, 'quer', None, (-1.35, -.8, .8, 1.35), 7, sock=0, laden=True, band=(1, 4, 7)); haus(k, (0, 1.05, -1.05), 1.05, 1.85, .85, 1, 0, .65, 'tonne', None, (), 2, r=.34, sock=0, hinten=True, seiten=False, band=(1,)); rfen(k, (0, 1.42, -.125), .15)
    [bude(k, (e * 1.08, .04, -.85), 0, .85, i) for i, e in enumerate((1, -1))]; bx(k, HO, (0, .03, -.95), (.7, .3, .4)); raeder(k, (0, .33, -.95), .6); standuhr(k, (0, .05, .75), 1.05); [schlot(k, (e * 1.4, 2.2, -1.45), .75, .09, ZI, e > 0) for e in (1, -1)]; bude(k, (-1.55, .03, .75), .9, .95, 2); [blech(k, p, r, 1.05, c, art=a, hut=h) for p, r, c, a, h in (((.75, .05, .3), 2.2, T, 0, KU), ((-.6, .05, 1.3), -1.0, KU, 1, T), ((1.3, .05, 1.1), -2.3, PAT, 2, T))]; [kiste_(k, (1.7, 0, z), s, r) for z, s, r in ((.35, .3, .2), (.7, .24, -.2))]; [fahne(k, (e * 2.0, 0, 1.95), 1.75) for e in (1, -1)]; k.mark('spots', (0, 0, 2.0), PI)
def oelbrunnen(k, p, s=1.):
    """Ölbrunnen: Messingschale mit goldenem Öl, darüber eine Ölkanne"""
    with k.at(p, 0, s): lat(k, [(.44, 0), (.46, .2), (.38, .22), (.36, .14)], [ZI, MS, MS], 11, cap=0xd8a030); lat(k, [(.08, .14), (.06, .5)], KU, 7, cap=False); lat(k, [(.2, .5), (.23, .54), (.16, .5)], MS2, 9, cap=0xd8a030); lat(k, [(.13, .56), (.14, .68), (.04, .78), (.03, .84)], [T, T, MS2], 8, m=None, cap=MS2); stange(k, MS2, (.05, .7, 0), (.26, .82, 0), .025, 4, .5); stange(k, 0xe8b440, (.26, .81, 0), (.29, .16, 0), .012, 4)
def n52_temple_0(k):                                                    # Reparaturstube: Kesselhaus mit Heilzeichen, Ölbrunnen, Werkbänke
    bod(k, 4.4, 4.4, GND, 18); kesselhaus(k, (-.9, 0, -1.05), .95, .95, 0, True, True, 10, (EM, PAT)); heil(k, (-.9, 1.2, -.1), .19); haus(k, (.85, 0, -1.2), 1.3, 1.2, .72, 1, 0, .6, 'tonne', 0., (), 3, r=.18, uhr_=True, schl=1); oelbrunnen(k, (.3, .02, .55), 1.05); liege(k, (-1.35, 0, .45), .4); liege(k, (1.55, 0, .35), -.4); werkbank(k, (-.45, 0, 1.45), .15, .75); blech(k, (-.95, 0, .55), -1.2, 1.05, EM, hut=T); blech(k, (1.05, 0, .75), .9, 1.05, EM, hut=T); blumen(k, (1.5, 0, -.45), .4); raeder(k, (1.4, 0, 1.35), .7); [fahne(k, (e * 1.98, 0, 1.95), 1.55) for e in (1, -1)]; k.mark('spots', (0, 0, 2.0), PI)
def liege(k, p, ry=0):
    """Werkliege, darauf ein Blechmann, dem ein Rad fehlt"""
    with k.at(p, ry): bx(k, HO, (0, .22, 0), (.34, .05, .75), ohne=()); [bx(k, HO2, (x * .13, 0, z * .3), (.05, .22, .05)) for x in (1, -1) for z in (1, -1)]; bx(k, T, (0, .27, .16), (.3, .025, .36)); 
    with k.at(p, ry), k.at((0, .36, .28), 0, .9, -PI / 2): blech(k, (0, 0, 0), 0, 1., KU, hut=MS2, art=2)
def n52_temple_1(k):                                                    # Haus der Heilung: Kuppelbau mit Emaillekacheln, zwei Seitenflügel, Ölbrunnen
    bod(k, 4.4, 4.4, GND, 18); pflaster(k, (0, 0, .95), 3.6, 1.9); n = 12; r = 1.08
    with k.at((0, 0, -.95)):
        lat(k, [(r * 1.06, 0), (r * 1.06, .16), (r, .18), (r, 1.35), (r * 1.08, 1.4), (r * 1.08, 1.5)], [ZI2, ZI, EM, MS, MS], n, ph=PI / n, cap=False); a_ = r * math.cos(PI / n); [bx(k, BA, (math.sin((i + .5) / n * TAU) * r, .16, math.cos((i + .5) / n * TAU) * r), (.09, 1.2, .09), (0, (i + .5) / n * TAU, 0)) for i in range(n)]; lat(k, [(r * 1.02, .8), (r * 1.02, .9)], T, n, ph=PI / n, cap=False, m='t'); [rfen(k, (math.sin(b) * a_, 1.12, math.cos(b) * a_), .13, b) for i in range(n) for b in [i / n * TAU] if i % 2 == 0]; [fen(k, (math.sin(b) * a_, .36, math.cos(b) * a_), .16, .32, b) for i in (4, 6, 8) for b in [i / n * TAU]]
        halbkugel(k, (0, 1.5, 0), r * 1.06, .85, (PAT, tint(PAT, 1.12)), n); lat(k, [(.26, 2.25), (.26, 2.6)], GLOW, 8, cap=False, m='g'); [bx(k, BA, (math.sin((i + .5) / 4 * TAU) * .25, 2.25, math.cos((i + .5) / 4 * TAU) * .25), (.06, .36, .06)) for i in range(4)]; halbkugel(k, (0, 2.6, 0), .3, .28, (KU,), 8); tuer(k, (0, 0, a_ + .05), .42, .68); heil(k, (0, 1.12, a_ + .03), .2)
    [haus(k, (e * 1.55, 0, -1.1), 1.0, 1.25, .75, 1, 0, .5, 'tonne', None, (0.,), 2, r=.18, band=(1,)) for e in (1, -1)]; schlot(k, (1.75, 1.0, -1.5), .8, .08, ZI, True); oelbrunnen(k, (0, .05, .95), 1.); liege(k, (-1.35, .05, .55), .3); [blech(k, p, r, 1.05, EM, hut=T, art=a) for p, r, a in (((-.95, .05, .85), -1.2, 0), ((.8, .05, .5), -.6, 1), ((1.35, .05, 1.1), -1.2, 2))]; [baum(k, (e * 1.85, 0, .1), .9) for e in (1,)]; blumen(k, (-1.75, 0, 1.4), .4); [fahne(k, (e * 2.0, 0, 1.95), 1.7) for e in (1, -1)]; k.mark('spots', (0, 0, 2.0), PI)
def n52_siege_0(k):                                                     # Werkhalle: Sheddach mit Glas, Kran, halbfertiges Geschütz, großes Getriebe
    bod(k, 4.4, 4.4, GND, 18); pflaster(k, (0, 0, .9), 3.7, 1.9); W, D, H = 2.9, 1.6, 1.2; X, Z = -.35, -1.15
    with k.at((X, 0, Z)):
        wand(k, (0, 0, 0), W, H, D, 6, sock=.2); tor_(k, (-.55, 0, D / 2 + .045), .95, .95); [fen(k, (x, .5, -D / 2), .22, .4, PI) for x in (-1.05, -.35, .35, 1.05)]; [fen(k, (e * W / 2, .5, 0), .22, .4, e * PI / 2) for e in (-1,)]; fen(k, (.6, .5, D / 2), .24, .42, 0, True)
        for i in range(3):
            x0, x1 = -W / 2 - .06 + (W + .12) * i / 3, -W / 2 - .06 + (W + .12) * (i + 1) / 3; z = D / 2 + .08; c = T if i == 1 else (DA, DA3)[i // 2]; k.add([(x0, H + .5, z), (x1, H + .02, z), (x1, H + .02, -z), (x0, H + .5, -z)], [(0, 1, 2, 3)], c, mt(c)); k.add([(x0, H, z), (x0, H + .5, z), (x0, H + .5, -z), (x0, H, -z)], [(0, 1, 2, 3)], MS); [k.add([(x0 - .008, H + .1, q0), (x0 - .008, H + .42, q0), (x0 - .008, H + .42, q1), (x0 - .008, H + .1, q1)], [(0, 1, 2, 3)], GLOW, 'g') for q0, q1 in ((z - .1, .32), (.24, -.24), (-.32, .1 - z))]; [k.add([(x0, H, s * z), (x1, H, s * z), (x0, H + .5, s * z)], [(0, 1, 2)[::s]], PU) for s in (1, -1)]; bx(k, KU, (x0, H + .48, 0), (.07, .05, 2 * z + .04), ohne=())
        zrad(k, (.0, .86 + .05, D / 2 + .04), .16, 0, MS, 9) if 0 else None; bx(k, MS, (0, H - .02, D / 2 + .05), (W + .14, .06, .08), ohne=())
    schlot(k, (1.35, 0, -1.65), 2.4, .15, ZI, True); kessel_(k, (1.55, 0, -.85), .34, 1.0, KU, 2, uhr_=0.); kran(k, (1.45, .02, .35), -1.9, 1.6, .95); geschuetz(k, (-.85, .05, .75), .25); haspel(k, (-1.8, 0, .1), .5, .7) if 0 else None; werkbank(k, (.35, .03, -.05), 0, .7); [blech(k, p, r, 1.05, c, art=a, hut=h) for p, r, c, a, h in (((-.25, .05, .55), -1.4, T, 0, KU), ((-1.5, .05, 1.0), 1.4, KU, 1, T))]; raeder(k, (.6, 0, 1.4), .9); brt(k, (-1.65, 0, 1.6), 2, .4, .8, .2, HO, HO2); [fahne(k, (e * 2.0, 0, 1.95), 1.6) for e in (1, -1)]; k.mark('spots', (0, 0, 2.0), PI)
def geschuetz(k, p, ry=0):
    """Halbfertiges Federgeschütz auf Zahnrädern"""
    with k.at(p, ry): [rad_(k, KU, (e * .3, .24, 0), .24, 11, .07, ry=PI / 2, nabe=MS2, hinten=True) for e in (1, -1)]; k.rod(EI, (-.32, .24, 0), (.32, .24, 0), .03, 5); [k.beam(HO2, (e * .14, .28, .25), (e * .14, .1, -.75), .07, .1, 0) for e in (1, -1)]; k.rod(MS, (0, .36, -.3), (0, .56, .6), .1, 9, .85); lat(k, [(.12, -.03), (.12, .03)], T, 9, (0, .54, .5), rx=PI / 2 - .22, cap=False, m='t'); k.add([(math.sin(i / 8 * TAU) * .06, .56 + math.cos(i / 8 * TAU) * .06, .607) for i in range(8)], [tuple(range(8))[::-1]], DU); feder(k, (0, .3, -.45), .06, .2, EI, 10)
# ====================================================================== Türme, Forschung, Burg (2 × 2, 4 × 4)
def n52_tower_0(k):                                                     # Uhrturm aus Holz: Eichengerüst mit Pendel, Uhrenkasten mit vier Zifferblättern
    bod(k, 2.85, 2.85, GND); w = .62; h = 1.75
    [k.beam(BA, (x * w, 0, z * w), (x * .45, h + .05, z * .45), .13, .13, 0) for x in (1, -1) for z in (1, -1)]; ziegel(k, (0, 0, 0), 1.0, .28, 1.0, 0, ZI, 12); [bx(k, ST3, (x * w, 0, z * w), (.26, .12, .26)) for x in (1, -1) for z in (1, -1)]
    for a in range(4):
        with k.at((0, 0, 0), a * PI / 2): q = .56; k.beam(BA2, (-q, .45, q), (.47, 1.6, .47), .07, .06, 0); a % 2 == 0 and k.beam(BA2, (q, .45, q), (-.47, 1.6, .47), .07, .05, 0); bx(k, MS, (0, .95, .525), (1.12, .07, .07), ohne=())
    stange(k, MS2, (0, h, 0), (0, .62, 0), .025, 5); lat(k, [(.17, -.03), (.17, .03)], MS, 10, (0, .62, 0), rx=PI / 2, cap=MS2); lat(k, [(.17, 0), (.17, .001)], MS2, 10, (0, .62, -.03), rx=-PI / 2) if 0 else None
    bx(k, BA, (0, h, 0), (1.42, .1, 1.42), ohne=()); bx(k, BA2, (0, h + .1, 0), (1.16, 1.0, 1.16)); bx(k, MS, (0, h + 1.1, 0), (1.26, .08, 1.26), ohne=())
    for a in range(4):
        with k.at((0, h + .1, 0), a * PI / 2): uhr(k, (0, .5, .58), .4, 0, .6, -.9, 12, 14, tief=.06); [pl(k, MS, (e * .55, 0, .58), (.07, 1.0, .03)) for e in (1, -1)]; [perle(k, MS2, (e * .42, y, .59), .03) for e in (1, -1) for y in (.09, .91)]
    glohaube(k, (0, h + 1.18, 0), 1.22, 1.0); k.beam(HO2, (.95, 0, .05), (.62, h + .05, .05), .05, .05, 0) if 0 else None; leiter(k, (.0, 0, .98), (0, h, .72)); raeder(k, (-.95, 0, .9), .7); blech(k, (.75, 0, 1.0), -.3, 1.05); fahne(k, (-1.15, 0, -.95), 1.5, .5, .36)
def leiter(k, a, b, w=.26):
    A, B = V3(a), V3(b); n = round((B - A).length / .2); [k.beam(HO2, tuple(A + V3((e * w / 2, 0, 0))), tuple(B + V3((e * w / 2, 0, 0))), .035, .035, 0) for e in (1, -1)]; [stange(k, HO, tuple(A.lerp(B, (i + .5) / n) - V3((w / 2, 0, 0))), tuple(A.lerp(B, (i + .5) / n) + V3((w / 2, 0, 0))), .013, 3) for i in range(n)]
def n52_tower_1(k):                                                     # Großer Uhrturm: Backsteinschaft, Räderwerk hinter Eichenrahmen, vier große Zifferblätter, Glocke unter der Haube
    bod(k, 2.85, 2.85, GND); stumpf(k, ST2, (0, 0, 0), 1.75, 1.75, 1.6, 1.6, .16); ziegel(k, (0, .16, 0), 1.35, 1.0, 1.35, 0, ZI, 44); bx(k, MS, (0, 1.16, 0), (1.46, .08, 1.46), ohne=()); wand(k, (0, 1.24, 0), 1.22, 1.0, 1.22, 2, 0, 0, niet=False); tuer(k, (0, .16, .695), .34, .62, stufe=False); bx(k, ST3, (0, 0, .9), (.6, .17, .25))
    for a in range(4):
        with k.at((0, 0, 0), a * PI / 2): a and rfen(k, (0, .7, .675), .13); zrad(k, (-.27, 1.82, .62), .22, 0, MS, 10); zrad(k, (.1, 1.62, .62), .15, 0, KU, 8, rz=.2); fen(k, (.38, 1.72, .61), .13, .3)
    y = 2.24; bx(k, BA, (0, y, 0), (1.52, .1, 1.52), ohne=()); bx(k, BA2, (0, y + .1, 0), (1.4, 1.2, 1.4)); bx(k, MS, (0, y + 1.3, 0), (1.52, .09, 1.52), ohne=())
    for a in range(4):
        with k.at((0, y + .1, 0), a * PI / 2): uhr(k, (0, .6, .7), .49, 0, .6, -.9, 12, 16, tief=.07); [pl(k, MS, (e * .665, 0, .7), (.07, 1.2, .035)) for e in (1, -1)]; [perle(k, MS2, (e * .53, q, .715), .035) for e in (1, -1) for q in (.1, 1.1)]
    yb = y + 1.39; [bx(k, BA, (x * .55, yb, z * .55), (.1, .55, .1)) for x in (1, -1) for z in (1, -1)]; glocke(k, (0, yb + .1, 0), .26); bx(k, MS, (0, yb + .53, 0), (1.3, .07, 1.3), ohne=()); glohaube(k, (0, yb + .6, 0), 1.25, .95); [bx(k, T, (0, yb + .08, e * .56), (1.0, .2, .03), ohne=()) for e in (1, -1)]; [bx(k, T, (e * .56, yb + .08, 0), (.03, .2, 1.0), ohne=()) for e in (1, -1)]; blech(k, (.8, 0, 1.05), -.3, 1.05, T, hut=SW, art=1); raeder(k, (-1.0, 0, .95), .7); lampe(k, (-.55, 0, 1.05), .6); fahne(k, (-1.15, 0, -1.1), 1.6, .5, .36)
def n52_arms_0(k):                                                      # Schmiede: offene Esse, Hammerwerk mit Zahnrad, Kessel
    bod(k, 2.85, 2.85, GND); [bx(k, BA, (x, 0, .35), (.11, .95, .11)) for x in (-1.1, .15)]; wand(k, (-.48, 0, -.95), 1.4, .95, .4, 3, sock=.16); [fen(k, (x, .4, -1.15), .16, .3, PI) for x in (-.8, -.15)]; bx(k, MS, (-.48, .92, .35), (1.5, .08, .12), ohne=()); tonnendach(k, (-.48, .98, -.4), 1.4, 1.55, .55, 0, .1, band=(1,)); uhr(k, (-.48, 1.2, .385), .18, 0, 1.5, .2, 8); [pl(k, BA2, (-1.16, .1 + i * .24, -.35), (.7, .1, .04), -PI / 2) for i in range(3)]
    ziegel(k, (.82, 0, -.75), .7, .5, .7, 0, ZI, 14); lat(k, [(.42, .92), (.2, 1.3), (.12, 1.35)], [KU, KU], 8, (.82, 0, -.75), cap=False); [bx(k, EI2, (.82 + x * .28, .5, -.75 + z * .28), (.05, .45, .05)) for x in (1, -1) for z in (1, -1)]; schlot(k, (.82, 1.25, -.75), 1.0, .12, ZI, True); k.ball(GLUT, (.82, .5, -.75), (.2, .08, .2), 1, .1, m='g'); k.mark('fire', (.82, .55, -.75)); hammerwerk(k, (.1, 0, .55), -.2); anvil(k, (-.6, 0, .25), .3); blech(k, (-.55, 0, .75), 2.9, 1.05, KU, hut=T); staender(k, (-.5, .02, -.6), 0, .8, 'sword', 3); fass(k, (-1.15, 0, .8)); fahne(k, (1.1, 0, 1.0), 1.45, .45, .34, PI)
def hammerwerk(k, p, ry=0):
    with k.at(p, ry): [bx(k, BA, (e * .18, 0, 0), (.08, .75, .12)) for e in (1, -1)]; k.beam(HO2, (0, .62, -.35), (0, .5, .4), .08, .09, 0); bx(k, EI2, (0, .32, .36), (.16, .24, .16), ohne=()); bx(k, EI, (0, 0, .36), (.24, .2, .22)); rad_(k, KU, (0, .42, -.32), .17, 6, .07, ry=PI / 2, nabe=MS2, hinten=True); bx(k, GLUT, (0, .2, .36), (.1, .03, .12), m='g'); rad_(k, MS, (.26, .55, 0), .2, 9, .05, ry=PI / 2, nabe=KU2, hinten=True)
def n52_know_0(k):                                                      # Sternwarte der Erfinder: Turm mit drehbarer Kuppel und Fernrohr, Planetenuhr, Bücher
    bod(k, 2.85, 2.85, GND); haus(k, (-.45, 0, -.4), 1.15, 1.35, .72, 2, 0, .6, 'tonne', 0., (-.35, .35), 3, r=.2, laden=False, band=(1,)); n = 10; r = .52
    with k.at((.65, 0, -.45)): lat(k, [(r * 1.1, 0), (r * 1.1, .4), (r, .44), (r, 2.0), (r * 1.12, 2.05), (r * 1.12, 2.15)], [ZI2, ZI, PU, MS, MS], n, ph=PI / n, cap=False); a_ = r * math.cos(PI / n); [bx(k, BA, (math.sin((i + .5) / n * TAU) * r, .42, math.cos((i + .5) / n * TAU) * r), (.07, 1.6, .07), (0, (i + .5) / n * TAU, 0)) for i in range(n)]; [rfen(k, (math.sin(b) * a_, y, math.cos(b) * a_), .09, b, 7) for b, y in ((0, 1.65), (0, 1.0), (TAU * .2, 1.4), (TAU * .4, 1.0), (TAU * .5, 1.65), (-TAU * .4, 1.3), (TAU * .2, .8))]; halbkugel(k, (0, 2.15, 0), .56, .52, (PAT, KU), 10); k.rod(MS, (0, 2.3, .1), (0, 2.85, .75), .1, 8, 1.25); k.rod(KU, (0, 2.78, .67), (0, 2.88, .79), .15, 8); k.add([(math.sin(i / 8 * TAU) * .11, 2.89 + math.cos(i / 8 * TAU) * .085, .8 + math.cos(i / 8 * TAU) * -.07) for i in range(8)], [tuple(range(8))[::-1]], 0xbfe8ff, 'g'); tuer(k, (0, 0, a_ + .07), .28, .5)
    planeten(k, (-.55, 0, .85)); blech(k, (.05, 0, .95), -1.3, 1.05, T, hut=SW, art=1); bx(k, HO, (.85, 0, .65), (.45, .32, .3)); book(k, (.85, .33, .65), .5, .1, .2, 0x9a3a30); schlot(k, (-.75, 1.75, -.8), .6, .07, ZI, True); fahne(k, (1.15, 0, .95), 1.4, .45, .34, PI)
def planeten(k, p, s=1.):
    """Planetenuhr: Kugeln an Armen um eine goldene Sonne"""
    with k.at(p, 0, s): lat(k, [(.24, 0), (.22, .1), (.06, .16), (.04, .62)], [ZI, MS, KU], 8, cap=KU); k.ball(0xffd26a, (0, .7, 0), .1, 1, m='g'); [(stange(k, EI, (0, h, 0), (math.sin(a) * l, h, math.cos(a) * l), .011, 3), stange(k, EI, (math.sin(a) * l, h, math.cos(a) * l), (math.sin(a) * l, h + .1, math.cos(a) * l), .011, 3), k.ball(c, (math.sin(a) * l, h + .13, math.cos(a) * l), r, 0, m=mt(c))) for a, l, h, r, c in ((.5, .22, .52, .04, RO), (2.4, .32, .46, .055, T), (4.4, .42, .4, .07, KU))]
def n52_castle_0(k):                                                    # Burg: genietete Mauern, vier Ecktürme mit Uhren, Bergfried als mächtiges Uhrwerk
    bod(k, 5.95, 5.95, GND, 22); S = 2.2
    for a in range(4):
        with k.at((0, 0, 0), a * PI / 2):
            for x, L in (((-1.12, 1.5), (1.12, 1.5)) if a == 0 else ((0, 3.6),)): platten(k, (x, 0, S), L, 1.15, .4)
            a and [rfen(k, (x, .82, S + .2), .1) for x in (-.9, 0, .9)]
    for x in (1, -1):
        for z in (1, -1):
            uhrturm(k, (x * S, 0, z * S), .92, 2.35, None, 0, 1.1, .85, kopf=.85, fen_=False, zr=False)
            for a in range(4):
                with k.at((x * S, 0, z * S), a * PI / 2): (a in (0, 2) or 1) and rfen(k, (0, .78, .51), .08, 0, 7) if a % 2 == (0 if z * (1 - a) > 0 or z * (a - 1) > 0 else 1) or 1 else None
    with k.at((0, 0, S)): ziegel(k, (0, 1.1, 0), .95, .45, .55, 0, ZI, 8); bx(k, MS, (0, 1.55, 0), (1.05, .07, .65), ohne=()); [vi(k, MS, rundP(.78, 1.12), .29) if e > 0 else None for e in (1,)]; vi(k, DU, rundP(.64, 1.04), .296); zrad(k, (0, 1.36, .28), .16, 0, MS, 9); [bx(k, HO2, (-.24 + i * .16, .0, .3), (.03, .98 - abs(i - 1.5) * .06, .03)) for i in range(4)]; [bx(k, HO2, (0, y, .302), (.62, .03, .03), ohne=()) for y in (.3, .65)]; [behang(k, (e * .66, 1.05, .2), .24, .6) for e in (1, -1)]
    with k.at((0, 0, -.35)):
        ziegel(k, (0, 0, 0), 1.95, 1.05, 1.95, 0, ZI, 40); bx(k, MS, (0, 1.05, 0), (2.06, .09, 2.06), ohne=()); wand(k, (0, 1.14, 0), 1.8, 1.05, 1.8, 4, 0, 0); tuer(k, (0, 0, 1.02), .42, .72); y = 2.19; bx(k, BA, (0, y, 0), (2.1, .1, 2.1), ohne=()); bx(k, BA2, (0, y + .1, 0), (1.95, 1.45, 1.95)); bx(k, MS, (0, y + 1.55, 0), (2.1, .1, 2.1), ohne=())
        for a in range(4):
            with k.at((0, 0, 0), a * PI / 2): [fen(k, (x, 1.38, .9), .17, .38, 0, True) for x in (-.55, .55)]; zrad(k, (0, 1.66, .9), .26, 0, MS, 11); uhr(k, (0, y + .82, .975), .6, 0, .6, -.9, 12, 16, tief=.08); [pl(k, MS, (e * .93, y + .1, .975), (.09, 1.45, .04)) for e in (1, -1)]; a and [rfen(k, (x, .55, .975), .11) for x in (-.5, .5)]
        glohaube(k, (0, y + 1.65, 0), 1.9, 1.45); [schlot(k, (e * .72, y + 1.6, -.72), .95, .1, ZI, e > 0) for e in (1, -1)]
    [kessel_(k, (e * 1.5, 0, -1.45), .3, .8, KU, 2, uhr_=0.) for e in (1, -1)]; geschuetz(k, (-1.25, 0, 1.25), .3); puppe(k, (1.35, 0, 1.2), -.3); staender(k, (1.5, 0, .3), -PI / 2, .8); [blech(k, p, r, 1.05, T, hut=SW, art=1) for p, r in (((-.6, 0, 1.35), .2), ((.55, 0, 1.4), -.2), ((-1.12, 1.24, 2.2), 0), ((1.12, 1.24, 2.2), 0))]; [fahne(k, (e * .75, 0, 2.72), 1.5, .5, .36) for e in (1, -1)]; k.mark('spots', (0, 0, 2.85), PI)
def platten(k, p, L, h=1.15, d=.4):
    """Mauer aus genieteten Messingplatten auf Steinsockel, entlang x, mit Wehrgang und Zinnen"""
    with k.at(p):
        bx(k, ST2, (0, 0, 0), (L, .34, d + .1), ohne=(0, 4, 5)); bx(k, MS3, (0, .34, 0), (L, h - .34, d), ohne=(0, 4, 5)); n = max(2, round(L / .5))
        for e in (0, PI):
            with k.at((0, 0, 0), e): [(pl(k, (MS, KU)[i % 2], (-L / 2 + L * (i + .5) / n, .4, d / 2), (L / n - .04, h - .5, .025)), [perle(k, MS2, (-L / 2 + L * (i + .5) / n + a * (L / n / 2 - .07), .47 + b * (h - .64), d / 2 + .03), .02) for a in (1, -1) for b in (0, 1)]) for i in range(n)]
        bx(k, ST3, (0, h, 0), (L, .07, d + .1), ohne=(0, 4, 5)); [bx(k, MS, (-L / 2 + L * (i + .5) / n, h + .07, d / 2 - .02), (L / n * .55, .18, .1)) for i in range(n)]
# ====================================================================== Wirtschaft
def n52_store_0(k):                                                     # Lagerhaus: zwei Tonnenhallen, Förderband mit Zahnrädern, Kisten
    bod(k, 4.35, 2.85, GND, 18); haus(k, (-1.0, 0, -.45), 1.6, 1.45, .95, 1, 0, .8, 'tonne', None, (), 3, r=.24, band=(1, 3), sock=.2); tor_(k, (-1.0, 0, .32), .62, .76); haus(k, (.7, 0, -.55), 1.35, 1.25, .8, 1, 0, .65, 'tonne', None, (), 3, r=.18, band=(1,), sock=.2, schl=None); tor_(k, (.7, 0, .12), .5, .62); schlot(k, (-.15, 0, -.95), 1.9, .1, ZI, True); band_(k, (1.55, 0, .35), 0); [kiste_(k, p, s, r) for p, s, r in (((-.15, 0, .45), .32, .1), ((.12, 0, .62), .26, -.3), ((-.12, .27, .47), .22, .4), ((1.75, 0, -.35), .3, .2), ((1.75, 0, -.8), .3, -.1))]; fass(k, (-1.85, 0, .6)); fass(k, (-1.6, 0, .75)); raeder(k, (-.6, 0, 1.0), .7); blech(k, (.65, 0, .85), 1.2, 1.05); blech(k, (-1.15, 0, .95), .3, 1.05, KU, hut=T); fahne(k, (-1.95, 0, 1.1), 1.5, .5, .36)
def band_(k, p, ry=0, l=1.3):
    """Förderband auf Zahnrädern mit Kiste"""
    with k.at(p, ry): k.beam(HO2, (0, .28, -l / 2), (0, .5, l / 2), .3, .05, 0); [k.beam(BA, (e * .17, .28, -l / 2), (e * .17, .5, l / 2), .05, .11, 0) for e in (1, -1)]; [rad_(k, KU, (e * .21, y, z), .13, 8, .05, ry=PI / 2, nabe=MS2, hinten=True) for e in (1, -1) for y, z in ((.28, -l / 2), (.5, l / 2))]; [bx(k, BA, (e * .15, 0, z), (.06, y, .06)) for e in (1, -1) for y, z in ((.32, -l * .3), (.42, l * .3))]; bx(k, T, (0, .43, 0), (.2, .16, .2), ohne=())
def n52_wood_0(k):                                                      # Sägewerk: Dampfsäge mit großem Sägeblatt, Stämme, Bretter
    bod(k, 4.35, 2.85, GND, 18); [bx(k, BA, (x, 0, z), (.11, 1.0, .11)) for x in (-1.75, -.2) for z in (-1.0, .25)]; bx(k, PU, (-.98, 0, -1.0), (1.5, .8, .06)); [fen(k, (x, .3, -1.03), .16, .28, PI) for x in (-1.35, -.6)]; bx(k, MS, (-.98, .97, .25), (1.75, .07, .12), ohne=()); bx(k, MS, (-.98, .97, -1.0), (1.75, .07, .12), ohne=()); tonnendach(k, (-.98, 1.02, -.38), 1.35, 1.7, .5, PI / 2, .1, band=(1, 2)); bx(k, HO, (-.98, .3, -.3), (1.3, .06, .45), ohne=()); [bx(k, HO2, (-.98 + x * .55, 0, -.3 + z * .16), (.07, .3, .07)) for x in (1, -1) for z in (1, -1)]; rad_(k, 0xc3c9ce, (-.98, .42, -.3), .3, 16, .025, nabe=KU, hinten=True, tief=.88); lg(k, (-1.4, .36, -.16), .5, .07) if 0 else lg(k, (-1.2, .36, -.44), .8, .07)
    kessel_(k, (.35, 0, -.75), .33, .85, KU, 2, uhr_=0.); schlot(k, (.85, 0, -1.0), 1.7, .1, ZI, True); rad_(k, MS, (-.12, .62, -.4), .28, 11, .06, ry=PI / 2, nabe=KU2, hinten=True); k.rod(EI, (-.2, .62, -.4), (.1, .62, -.55), .025, 5); stp(k, (1.45, 0, -.55), 3, 4, 1.0, .095, 0, BARK, WOOD); stp(k, (-1.35, 0, .85), 2, 3, .9, .09, .05, BARK, WOOD); brt(k, (.3, 0, .55), 4, .45, 1.0, .1, HO, HO2); stumpf_axt(k, (1.2, 0, .55)); blech(k, (-.45, 0, .85), -.4, 1.05); blech(k, (1.65, 0, .75), -1.6, 1.05, KU, hut=T); fahne(k, (1.95, 0, 1.1), 1.5, .5, .36)
def stumpf_axt(k, p): lat(k, [(.15, 0), (.13, .2)], BARK, 8, p, cap=CUT); x, y, z = p; k.beam(HO, (x + .02, y + .2, z), (x + .25, y + .48, z), .03, .03, 0); bx(k, EI, (x, y + .16, z), (.05, .11, .13), (0, 0, -.7))
def n52_stone_0(k):                                                     # Steinbruch: Dampfbohrer, Kran, Loren auf Schienen
    bod(k, 4.35, 2.85, 0xa39a86, 18); [stumpf(k, mix(ST, ST3, k.R()), p, w, d, w * .85, d * .8, h, r) for p, w, d, h, r in (((-1.35, 0, -.8), 1.5, 1.1, .75, .08), ((-.35, 0, -1.0), 1.1, .75, 1.05, -.05), ((.5, 0, -1.05), 1.0, .65, .6, .06), ((-1.6, .7, -.85), .8, .7, .4, .1), ((-.9, 0, -.2), .8, .5, .35, -.12))]; [k.rock(mix(ST2, ST3, k.R()), p, (r, r * .8, r), 9) for p, r in (((.2, 0, -.35), .2),)]; bohrer(k, (-.15, 0, .15), PI - .1); kran(k, (1.45, 0, -.65), -.5, 1.7, 1.0, False); bx(k, ST3, (1.0, .32, .25), (.36, .26, .3), (0, -.4, 0), ohne=()) if 0 else None
    with k.at((1.45, 0, -.65), -.5): bx(k, ST3, (0, .32, 1.0), (.32, .25, .28), ohne=())
    [bx(k, EI2, (0, .03, .9 + e * .14), (3.6, .03, .035), ohne=()) for e in (1, -1)]; [bx(k, HO2, (-1.6 + i * .8, 0, .9), (.1, .035, .46)) for i in range(5)]; lore(k, (-.9, .05, .9), True); blech(k, (.2, 0, .5), 3.0, 1.05, KU, hut=T, art=2); [bx(k, mix(ST, ST3, k.R()), (1.7 + (i % 2) * .02, (i // 2) * .2, .1 + (i % 2) * .33), (.4, .19, .3)) for i in range(2)]; fahne(k, (1.95, 0, 1.15), 1.45, .5, .36)
def bohrer(k, p, ry=0):
    with k.at(p, ry): liegkessel(k, (0, .02, -.35), .17, .5, PI / 2); [rad_(k, EI2, (e * .2, .13, z), .13, 8, .05, ry=PI / 2, nabe=MS2, hinten=True) for e in (1, -1) for z in (-.55, -.15)]; k.rod(KU, (0, .33, -.05), (0, .42, .3), .07, 7); k.cone(EI, (0, .41, .29), .09, .32, 6, (PI / 2 - .25, 0, 0)); lat(k, [(.05, 0), (.045, .35)], EI2, 6, (0, .42, -.5), cap=KOH); bx(k, T, (0, .47, -.3), (.2, .08, .2), ohne=(0,))
def lore(k, p, voll=True, ry=0):
    with k.at(p, ry): V = [(x * (.24 if y < .2 else .32), y, z * (.13 if y < .2 else .2)) for y in (.14, .4) for x in (-1, 1) for z in (-1, 1)]; k.add(V, [(1, 3, 7, 5), (2, 0, 4, 6), (3, 2, 6, 7), (0, 1, 5, 4), (0, 2, 3, 1)], KU, jit=.03); bx(k, T, (0, .37, 0), (.68, .05, .44), ohne=(1,)) if voll else [bx(k, T, (0, .37, e * .2), (.68, .05, .035), ohne=()) for e in (1, -1)]; k.add([(x * .3, .34, z * .185) for x in (-1, 1) for z in (-1, 1)], [(0, 1, 3, 2)], ST2 if voll else KU2); [rad(k, (x * .16, .08, z * .15), .08, PI / 2, 0, EI2, .04, MS) for x in (1, -1) for z in (1, -1)]; voll and [k.rock(mix(ST, ST3, k.R()), (x, .34, z), (.11, .1, .1), 8) for x, z in ((-.15, .03), (.05, -.05), (.18, .05))]
def n52_harbor_0(k):                                                    # Hafen: Zollhaus, Uhrturm als Leuchtfeuer, Dampfkran, kleiner Raddampfer
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, GND)
    see(k); ziegel(k, (0, -.45, -.25), 4.35, .64, 1.05, 0, ZI, 16); bx(k, ST3, (0, .13, .24), (4.39, .08, .12), ohne=()); pfl(k, (0, 0, -.25), 4.25, .95, ST3, ST, .4, .205); [steg(k, x, .62, .25, 2.7, (HO, tint(HO, .85)), HO2) for x in (-1.55, 1.55)]
    haus(k, (-.75, 0, -1.75), 1.9, 1.5, .8, 2, 0, .85, 'tonne', 0., (-.6, .6), 4, r=.32, laden=True, band=(1, 3), schl=-1); schlot(k, (-1.3, 1.95, -2.1), .8, .09, ZI, True); uhrturm(k, (1.25, 0, -1.75), .95, 2.75, None, 0, .85, .95, tuer_=True); kran(k, (.42, .2, -.35), .55, 1.6, 1.0)
    with k.at((-.05, -.06, 1.65)):                                      # kleiner Raddampfer
        O = [(-.95, .16), (-.6, .8), (0, 1.), (.55, .8), (.95, .1)]; V = [(e * .3 * b * q, y, z * f) for y, q, f in ((-.14, .7, .94), (.16, 1., 1.)) for z, b in O for e in (-1, 1)]; m = len(O); F = []
        for i in range(m - 1): a = i * 2; b = a + 2 * m; F += [(a + 1, a + 3, b + 3, b + 1), (a + 2, a, b, b + 2)]
        k.add(V, F + [(0, 1, 2 * m + 1, 2 * m), (2 * m - 1, 2 * m - 2, 4 * m - 2, 4 * m - 1)], HO2, jit=.06); k.add([(x * .94, y - .04, z) for x, y, z in V[2 * m:]], [(i * 2, i * 2 + 2, i * 2 + 3, i * 2 + 1) for i in range(m - 1)], HO, jit=.05); [bx(k, T, (e * .29, .13, 0), (.03, .06, .9), ohne=()) for e in (1, -1)]; bx(k, EM, (0, .12, -.4), (.34, .34, .4)); bx(k, T, (0, .46, -.4), (.42, .05, .5), ohne=()); [rfen(k, (e * .17, .32, -.4), .06, e * PI / 2, 7) for e in (1, -1)]; lat(k, [(.055, .1), (.05, .75), (.065, .8)], [EI2, MS], 7, (0, 0, .12), cap=KOH); [(rad_(k, KU, (e * .39, .08, .1), .24, 8, .1, ry=PI / 2, nabe=MS2, hinten=True, tief=.6)) for e in (1, -1)]
    [kiste_(k, p, s, r) for p, s, r in (((-1.9, .2, -.45), .3, .1), ((-1.6, .2, -.55), .24, .4), ((1.9, .2, -.4), .26, 0))]; fass(k, (-.35, .2, -.55)); blech(k, (-.5, .22, -.2), .4, 1.05, T, hut=SW, art=1); blech(k, (1.55, .28, 1.3), .2, 1.05, KU, hut=T); [fahne(k, (x, .2, -.05), 1.6) for x in (-2.02, 2.02)]; [lampe(k, (x, .28, 2.35), .5) for x in (-1.55, 1.55)]; k.mark('spots', (0, .2, .1), PI)
# ====================================================================== Mauern und Tor
def n52_walls_c(k):                                                     # Pfosten: Steinsockel, genieteter Messingpfeiler, kleine Haube
    k.ao = .6; k.aos = .5; stumpf(k, ST2, (0, 0, 0), .64, .64, .56, .56, .3); bx(k, MS3, (0, .3, 0), (.46, .72, .46)); [(pl(k, KU if a % 2 else MS, (math.sin(a * PI / 2) * .23, .34, math.cos(a * PI / 2) * .23), (.36, .5, .025), a * PI / 2)) for a in range(4)]; [perle(k, MS2, (x * .2, y, z * .235), .025) for x in (1, -1) for z in (1, -1) for y in (.4, .77)]; bx(k, T, (0, .87, 0), (.5, .13, .5), ohne=(0, 1)); bx(k, ST3, (0, 1.0, 0), (.6, .07, .6), ohne=()); lat(k, [(.4, 1.07), (.34, 1.16), (.14, 1.3), (.06, 1.5), (0, 1.54)], [KU, DA, DA3, MS2], 4, ph=PI / 4, cap=False)
def n52_walls_a(k):                                                     # Mauerstück: genietete Platten auf Steinsockel, oben ein Rohr
    k.ao = .6; k.aos = .35; bx(k, ST, (.375, 0, 0), (.75, .34, .4), ohne=(0, 1, 4, 5)); k.add([(0, .34, .2), (.75, .34, .2), (.75, .34, -.2), (0, .34, -.2)], [(0, 1, 2, 3)], ST3); bx(k, MS3, (.375, .34, 0), (.75, .64, .3), ohne=(0, 1, 4, 5))
    for e in (1, -1):
        with k.at((.375, 0, 0), 0 if e > 0 else PI): [(pl(k, c, (x, .4, .15), (.33, .5, .025)), [perle(k, MS2, (x + a * .12, y, .18), .02) for a in (1, -1) for y in (.47, .83)]) for x, c in ((-.1875, MS), (.1875, KU))]; [pl(k, ST2 if i % 2 else ST3, (x, y, .2), (.2, .11, .02)) for i, (x, y) in enumerate(((-.22, .04), (.12, .19)))]
    bx(k, ST3, (.375, .98, 0), (.75, .08, .42), ohne=(4, 5)); [bx(k, MS, (.1875 + i * .375, 1.06, 0), (.2, .13, .2)) for i in (0, 1)]
def n52_gates(k):                                                       # Stadttor: zwei Uhrtürme, dazwischen ein Bogen mit Räderwerk
    bod(k, 4.4, 1.5, GND, 18); k.ao = .9; k.aos = .5
    for s in (1, -1):
        with k.at((s * 2.0, 0, 0)): bx(k, ST, (0, 0, 0), (.5, .34, .4)); bx(k, MS3, (0, .34, 0), (.5, .64, .3)); [pl(k, KU, (0, .4, e * .15), (.4, .5, .025), 0 if e > 0 else PI) for e in (1, -1)]; bx(k, ST3, (0, .98, 0), (.5, .08, .42), ohne=())
        with k.at((s * 1.24, 0, 0)):
            stumpf(k, ST2, (0, 0, 0), .98, .98, .88, .88, .24); uhrturm(k, (0, .24, 0), .74, 2.1, None, 0, .85, .75, kopf=.82, fen_=False, zr=False, vor=.07, marken=8)
            for e in (0, PI):
                with k.at((0, 0, 0), e): behang(k, (0, 1.22, .42), .3, .62)
    bx(k, ZI, (0, 1.28, 0), (1.72, .2, .66), ohne=()); n = 8; P = [(-.73, 0)] + [(-math.cos(i / n * PI) * .73, .72 + math.sin(i / n * PI) * .5) for i in range(n + 1)] + [(.73, 0)]
    for e in (1, -1): Q = [(x, y, e * .31) for x, y in P]; q = [(-.86, 0, e * .31), (-.86, 1.3, e * .31), (.86, 1.3, e * .31), (.86, 0, e * .31)]; m = len(P); V = Q + q; h_ = m // 2; F = [tuple([m, m + 1] + list(range(h_, -1, -1))), tuple([m + 1, m + 2, h_]), tuple([m + 2, m + 3] + list(range(m - 1, h_ - 1, -1)))]; k.add(V, [f if e < 0 else f[::-1] for f in F], ZI, jit=.03)
    k.add([(x, y, .31) for x, y in P] + [(x, y, -.31) for x, y in P], [(i, i + 1, len(P) + i + 1, len(P) + i)[::-1] for i in range(len(P) - 1)], ZI2, jit=.03); bx(k, MS, (0, 1.48, 0), (1.74, .08, .74), ohne=())
    for e in (0, PI):
        with k.at((0, 0, 0), e): [zrad(k, (x, y, .31), r, 0, c, m_, rz=o) for x, y, r, c, m_, o in ((0, 1.72, .3, MS, 12, 0), (-.4, 1.62, .15, KU, 8, .2), (.42, 1.66, .17, KU, 8, .1))]
    bx(k, BA, (0, 1.56, 0), (1.5, .42, .6)); bx(k, T, (0, 1.98, 0), (1.6, .08, .72), ohne=()); [bx(k, MS, (x, 2.06, 0), (.18, .14, .5)) for x in (-.6, -.2, .2, .6)]
    with k.part('door', (0, 0, 0)): [bx(k, mix(HO, HO2, k.R()), (-.63 + i * .18, .04, 0), (.165, .74 + .38 * math.sin((i + .5) / 8 * PI), .08), ohne=()) for i in range(8)]; [bx(k, MS, (0, y, 0), (1.38, .07, .11), ohne=()) for y in (.2, .68)]; [bx(k, T, (x, .34, 0), (.3, .24, .12), ohne=()) for x in (-.35, .35)]
# ====================================================================== Verzeichnis
_G = dict(globals())
ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_52|fhome_52_\d(_[bc])?|uniq_52|n52_\w+)$', n)}
