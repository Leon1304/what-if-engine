# Volk 14: Nordmänner. Langhäuser auf Steinsockel mit Grassoden- oder Schuppenschindeldach, gekreuzte Windbretter mit Drachenköpfen,
# bemalte Rundschilde, Runensteine, Fjordpferde. Grundrisse aus drei.py, eigene Bauten (Tempel, Turm, Ringburg, Hafen, Thingplatz) hier.
# Maße wie tribes2.py/south.py: Zelle 1,5, Vorderseite +z. Muster und Zeichen frei erfunden.
import sys
from drei import *
import drei as D
F = 14
GND14 = 0xb2ad80
SAND, HOLZ, HOLZ2, HOLZ3 = 0xbfa97c, 0x6e4c34, 0x8c6644, 0x4a3324                 # festgetretene Erde, geteertes Holz hell/dunkel
SOD, SOD2, SOD3, ERDE = 0x7d9a48, 0x96b158, 0x627c38, 0x6b5338                     # Grassoden
SCH, SCH2 = 0x76604a, 0x92745a                                                    # Holzschindeln
FELS, FELS2 = 0x9b9c93, 0x7a7c75; KRONE = SOD
ROT, GELB, RAB = 0xb4432e, 0xdcae48, 0x2a2420                                    # Bemalung, Rabe
DUN = (0xd8c49a, 0xb8925e, 0xe4d6b6, 0x8a6a48, 0xc9ad7c)                          # Fjordpferde
def base(k, w=4.42, d=4.42, n=13): yard(k, w, d, GND14, n)
# ---------- Wände, Dächer, Giebel ----------
def planken(k, p, w, d, h, c=HOLZ):
    """Stabwand: dunkler Kern, senkrechte Planken außen, Eckpfosten, Rähm"""
    with k.at(p):
        k.box(HOLZ3, (0, 0, 0), (w, h, d), b=0)
        for q in range(4):
            W, Dd = (w, d) if q % 2 == 0 else (d, w)
            with k.at((0, 0, 0), q * PI / 2):
                m = max(2, round(W / .24))
                for i in range(m): x0, x1 = -W / 2 + W * i / m + .008, -W / 2 + W * (i + 1) / m - .008; fq(k, [(x0, .03, Dd / 2 + .012), (x1, .03, Dd / 2 + .012), (x1, h - .05, Dd / 2 + .012), (x0, h - .05, Dd / 2 + .012)], (0, 0, 1), mix(c, HOLZ2, k.R(0, .8)), jit=.03)
        [k.box(HOLZ3, (gx * w / 2, 0, gz * d / 2), (.085, h, .085), b=0) for gx in (1, -1) for gz in (1, -1)]; k.box(HOLZ3, (0, h - .07, 0), (w + .07, .07, d + .07), b=0)
def sockel(k, p, w, d, h=.12):
    """Trockenmauer-Sockel aus Feldsteinen"""
    with k.at(p):
        k.box(FELS2, (0, 0, 0), (w + .12, h, d + .12), b=0)
        for q in range(4):
            W, Dd = (w + .12, d + .12) if q % 2 == 0 else (d + .12, w + .12)
            with k.at((0, 0, 0), q * PI / 2): m = max(2, round(W / .3)); [fq(k, [(-W / 2 + W * (i + .1) / m, .01, Dd / 2 + .01), (-W / 2 + W * (i + .9) / m, .01, Dd / 2 + .01), (-W / 2 + W * (i + .85) / m, h - .015, Dd / 2 + .01), (-W / 2 + W * (i + .15) / m, h - .015, Dd / 2 + .01)], (0, 0, 1), mix(FELS, FELS2, k.R(0, .6)), jit=.06) for i in range(m)]
def dachflaeche(w, d, h, over, sag):
    W, Dd = w + 2 * over, d / 2 + over; y0 = -h * over / (d / 2); H = h - y0
    return W, Dd, y0, H, (lambda u, v: y0 + H * v - sag * (1 - u * u) * (.35 + .65 * v))
def rasen(k, p, w, d, h, over=.2, sag=.05, tufts=5, ry=0):
    """Grassodendach, First entlang x, p = Mitte auf Traufhöhe; buckelige Soden, unregelmäßige Traufe, der First hängt in der Mitte leicht durch"""
    W, Dd, y0, H, Y = dachflaeche(w, d, h, over, sag); nx = max(3, round(W / .42)); ny = 3; th = .1
    with k.at(p, ry):
        for s in (1, -1):
            J = {(i, j): (k.R(-.015, .04) if 0 < j < ny and 0 < i < nx else 0.) for i in range(nx + 1) for j in range(ny + 1)}; E = [k.R(-.05, .03) for _ in range(nx + 1)]
            P = lambda i, j, e=0.: (-W / 2 + W * i / nx, Y(2 * i / nx - 1, j / ny) + e + (J.get((i, j), 0.) if e else 0), s * (Dd * (1 - j / ny) + (E[i] if j == 0 else 0)))
            for i in range(nx):
                for j in range(ny):
                    u = k.R(); c = mix(0x8a7a4a, SOD3, .4) if u < .08 else mix(SOD3, SOD2 if u > .8 else SOD, k.R(.35, .85))
                    fq(k, [P(i, j, th), P(i + 1, j, th), P(i + 1, j + 1, th), P(i, j + 1, th)], (0, 1, s), c, jit=.03)
                fq(k, [P(i, 0), P(i + 1, 0), P(i + 1, ny), P(i, ny)], (0, -1, -s * .4), HOLZ3); fq(k, [P(i, 0), P(i + 1, 0), P(i + 1, 0, th), P(i, 0, th)], (0, 0, s), ERDE)
                fq(k, [P(i, ny - .4, th + .02), P(i + 1, ny - .4, th + .02), (P(i + 1, ny)[0], P(i + 1, ny, th)[1] + .07, 0), (P(i, ny)[0], P(i, ny, th)[1] + .07, 0)], (0, 1, s), mix(SOD3, SOD, .3))
            for g, i in ((-1, 0), (1, nx)): fq(k, [P(i, 0), P(i, ny), P(i, ny, th), P(i, 0, th)], (g, 0, 0), ERDE)
        for _ in range(tufts): u = k.R(-.85, .85); v = k.R(.05, .85); s = k.pick((1, -1)); tuft(k, (u * W / 2, Y(u, v) + th - .02, s * Dd * (1 - v)), k.R(.8, 1.4))
        for _ in range(tufts // 2): u = k.R(-.8, .8); v = k.R(.1, .8); s = k.pick((1, -1)); x, y, z = u * W / 2, Y(u, v) + th + .012, s * Dd * (1 - v); c = k.pick((0xf4f0e0, 0xf0d050, 0xd8a0c8)); [k.add([(x + a, y, z + b), (x + a + .03, y + .01, z + b), (x + a + .015, y + .02, z + b + .025)], [(0, 1, 2), (2, 1, 0)], c, jit=0) for a, b in ((0, 0), (.06, .03), (-.04, .05))]
    return y0 + H + th
def schindel(k, p, w, d, h, over=.2, sag=.03, band=1, ry=0, c=SCH, c2=SCH2):
    """Dach aus spitzen Schuppenschindeln in Reihen, eine Reihe in Spielerfarbe; First als Brett mit Spielerfarbe"""
    W, Dd, y0, H, Y = dachflaeche(w, d, h, over, sag); ny = max(3, round(math.hypot(H, Dd) / .27)); nx = max(4, round(W / .28)); th = .05
    with k.at(p, ry):
        for s in (1, -1):
            P = lambda x, j, e=0.: (x, Y(2 * x / W, j / ny) + e, s * Dd * (1 - j / ny))
            fq(k, [P(-W / 2, 0), P(W / 2, 0), P(W / 2, ny), P(-W / 2, ny)], (0, -1, -s * .4), HOLZ3)
            for j in range(ny):
                tt = band and j == ny - 2; cc = T if tt else None
                for i in range(nx):
                    a, b = -W / 2 + W * i / nx, -W / 2 + W * (i + 1) / nx; m = (a + b) / 2; v0 = j - .32 if j else 0; col = cc or mix(c, c2, k.R())
                    fq(k, [P(a, j, th), P(m, v0, th + .02), P(b, j, th), P(b, j + 1.05, th), P(a, j + 1.05, th)], (0, 1, s), col, mt(col), jit=0 if tt else .05)
            fq(k, [P(-W / 2, 0), P(W / 2, 0), P(W / 2, 0, th), P(-W / 2, 0, th)], (0, 0, s), HOLZ3)
            for i in range(4): a, b = -W / 2 + W * i / 4, -W / 2 + W * (i + 1) / 4; fq(k, [P(a, ny - .7, th + .015), P(b, ny - .7, th + .015), (b, Y(2 * b / W, 1) + th + .07, 0), (a, Y(2 * a / W, 1) + th + .07, 0)], (0, 1, s), T, 't', jit=0)
    return y0 + H + th + .1
def windbrett(k, p, D_, H, g, drache=False, s=1.):
    """Gekreuzte Windbretter am Giebel (Giebel bei x = p.x, zeigt nach g·x), oben geschnitzte Köpfe"""
    x, y, z = p
    for e in (1, -1):
        a, b = (x, y - .04, e * (D_ + .02)), (x, y + H + .3 * s, -e * .24 * s); k.beam(HOLZ3, a, b, .08, .14); k.beam(T, (x + g * .045, a[1] + .05, a[2] * .92), (x + g * .03, b[1] - .08, b[2] * .7), .012, .06, m='t')
        if not drache: k.tube(ROT, [b, (x, b[1] + .08 * s, b[2] - e * .02), (x, b[1] + .1 * s, b[2] - e * .1 * s), (x, b[1] + .03 * s, b[2] - e * .1 * s)], .028 * s, 4)
    if drache: [dragon(k, (x, y + H - .02, e * .05), .62 * s, e * 0 + (PI / 2 if g > 0 else -PI / 2), HOLZ3, GELB) for e in (1,)]
def langhaus(k, p, w, d, h=.6, kind='sod', ry=0, drache=False, tuer=True, sock=.12, rh=None, schilde=2, vordach=False, tx=0., tufts=5):
    """Langhaus: Steinsockel, Stabwand, Grassoden- oder Schindeldach, Giebelbretter, Tür vorn (+z). Gibt Firsthöhe zurück"""
    rh = rh or d * .6
    with k.at(p, ry):
        sock and sockel(k, (0, 0, 0), w, d, sock); y = sock; planken(k, (0, y, 0), w, d, h); gab(k, (0, y + h, 0), w, d, rh * .96, HOLZ3, 0, .08)
        top = rasen(k, (0, y + h, 0), w, d, rh, tufts=tufts) if kind == 'sod' else schindel(k, (0, y + h, 0), w, d, rh)
        for g in (1, -1): windbrett(k, (g * (w / 2 + .2), y + h, 0), d / 2 + .2, rh, g, drache)
        tuer and tor(k, (tx, y, d / 2 + .01), .4, min(.62, h - .05), vordach)
        for i in range(schilde): x = (-1) ** i * (w / 2 - .32 - .4 * (i // 2)); abs(x - tx) > .4 and schild(k, (x, y + h * .58, d / 2 + .04), .14)
        k.mark('smoke', (w * .25, y + h + rh, 0))
    return y + top
def tor(k, p, w=.4, h=.6, vordach=False):
    """Tür mit geschnitzten Pfosten, bemaltem Sturz, Trittstein; vordach = kleines Giebeldach auf zwei Pfosten"""
    with k.at(p):
        fq(k, [(-w / 2, 0, .02), (w / 2, 0, .02), (w / 2, h, .02), (-w / 2, h, .02)], (0, 0, 1), 0x1e1610)
        with k.at((-w / 2, 0, .03), -.7): [k.box(mix(HOLZ2, CUT, .25 * (i % 2)), (w * (i + .5) / 3, 0, 0), (w / 3 - .01, h - .02, .03), b=0) for i in range(3)]; k.box(IRON, (w / 2, h * .3, .02), (w * .9, .025, .02), b=0)
        [k.box(HOLZ3, (g * (w / 2 + .04), 0, .03), (.07, h + .04, .07), b=0) for g in (1, -1)]; k.box(HOLZ3, (0, h, .03), (w + .22, .08, .08), b=0); k.box(T, (0, h + .015, .075), (w + .12, .05, .012), b=0, m='t'); [k.ball(ROT, (g * (w / 2 + .04), h + .1, .05), .035, 0) for g in (1, -1)]
        k.box(FELS, (0, -.04, .16), (w + .12, .06, .22), b=0)
        if vordach:
            [k.rod(HOLZ3, (g * (w / 2 + .14), -.04, .5), (g * (w / 2 + .14), h + .05, .5), .035, 5) for g in (1, -1)]
            with k.at((0, h + .05, .28), PI / 2): rasen(k, (0, 0, 0), .48, w + .36, .22, .06, 0, 1)
def schild(k, p, r=.15, ry=0, rx=0, kind=None):
    """Bemalter Rundschild: Holzrand, vier Felder (zwei in Spielerfarbe), Eisenbuckel"""
    kind = k.r.randrange(3) if kind is None else kind
    with k.at(p, ry, 1, rx):
        k.cyl(HOLZ3, (0, 0, -.02), r * 1.08, .025, 10, 1, (PI / 2, 0, 0)); n = 10
        for i in range(n):
            a, b = i / n * TAU, (i + 1) / n * TAU; c = (T if (i * 2 // n) % 2 == 0 else 0xece2c8) if kind == 0 else (T if i % 2 == 0 else (ROT if kind == 1 else 0xece2c8))
            k.add([(0, 0, .01), (math.sin(a) * r, math.cos(a) * r, .008), (math.sin(b) * r, math.cos(b) * r, .008)], [(0, 1, 2)], c, mt(c), jit=0)
        k.ball(IRON, (0, 0, .012), (r * .24, r * .24, r * .16), 0)
def fahne(k, p, h=1.8, w=.46, l=.9, ry=0):
    """Fahnenstange mit Querholz, Banner in Spielerfarbe mit Rabe, oben eine vergoldete Wetterfahne"""
    x, y, z = p; k.rod(HOLZ3, p, (x, y + h, z), .045, 5, .8); hang(k, (x, y + h - .14, z + .07), w, l, ry, HOLZ3, 3)
    with k.at((x, y + h - .14 - l * .42, z + .1), ry): k.add([(-.1, .02, 0), (.0, .08, 0), (.11, .03, 0), (.04, -.02, 0), (.13, -.1, 0), (-.02, -.05, 0)], [(0, 1, 2, 3, 5), (3, 4, 5)], RAB, jit=0)
    with k.at((x, y + h, z), ry): k.add([(0, 0, 0), (0, .2, 0), (.1, .19, 0), (.18, .12, 0), (.21, .02, 0)], [(0, 1, 2, 3, 4), (4, 3, 2, 1, 0)], GOLD, jit=0); k.cone(GOLD, (0, .2, 0), .02, .08, 4)
def licht(k, p, s=1.):
    """Feuerkorb auf Eisendreibein"""
    with k.at(p, 0, s): [k.rod(IRON, (math.cos(a) * .14, 0, math.sin(a) * .14), (0, .6, 0), .014, 4) for a in (.3, 2.4, 4.5)]; k.cyl(IRON, (0, .58, 0), .07, .12, 6, 1.5); k.ball(EMBER, (0, .7, 0), .07, 0, .2, m='g'); k.mark('fire', (0, .74, 0))
def truhe(k, p, ry=0, s=1.):
    with k.at(p, ry, s): k.box(HOLZ2, (0, 0, 0), (.36, .2, .22), b=0); k.cyl(HOLZ, (0, .2, 0), .11, .36, 6, 1, (0, 0, PI / 2), sq=1.0); [k.box(IRON, (x, -.005, 0), (.03, .27, .232), b=0) for x in (-.12, .12)]; k.box(GOLD, (0, .12, .115), (.05, .06, .01), b=0)
def fell(k, p, ry=0, c=0x9a7a5a):
    with k.at(p, ry): k.add([(-.2, 0, -.14), (.18, 0, -.16), (.24, 0, .12), (.02, 0, .2), (-.22, 0, .1)], [(4, 3, 2, 1, 0)], c); k.add([(-.2, .03, -.14), (.18, .03, -.16), (.24, .03, .12), (.02, .03, .2), (-.22, .03, .1)], [(0, 1, 2, 3, 4)], tint(c, 1.15))
def vorrat(k, p, n=2, s=1.):
    """Fässer, Truhe, Felle"""
    with k.at(p, 0, s): barrel(k, (0, 0, 0), 1.); n > 1 and truhe(k, (.34, 0, .12), -.3); n > 2 and barrel(k, (-.22, 0, .25), .85); n > 2 and fell(k, (.1, .2, .14), .3)
def zaun(k, P, h=.42):
    """Flechtzaun zwischen Pfosten"""
    for a, b in zip(P, P[1:]):
        L = math.dist(a, b); n = max(1, round(L / .5)); u = ((b[0] - a[0]) / L, (b[1] - a[1]) / L)
        for i in range(n + 1): x, z = a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n; k.rod(HOLZ3, (x, 0, z), (x, h + .06, z), .03, 4)
        for j in range(3): y = .1 + j * (h - .1) / 2.4; fq(k, [(a[0], y, a[1]), (b[0], y, b[1]), (b[0], y + .1, b[1]), (a[0], y + .1, a[1])], (-u[1], 0, u[0]), mix(0x9a7a52, 0x7a5c3c, j / 2), jit=.06); fq(k, [(a[0], y, a[1]), (b[0], y, b[1]), (b[0], y + .1, b[1]), (a[0], y + .1, a[1])], (u[1], 0, -u[0]), mix(0x8a6a48, 0x6a4c30, j / 2), jit=.06)
def ross(k, p, ry=0, i=0, s=1.): nag(k, p, ry, DUN[i % len(DUN)], s, True, 0x2e241c, 'pony')
def waffen(k, p, ry=0, n=4, kind='spear'):
    """Waffenständer: Speere und Bartäxte, oder Langbögen"""
    w = n * .2
    with k.at(p, ry):
        [k.rod(HOLZ3, (g * w / 2, 0, 0), (g * w / 2, .62, 0), .03, 4) for g in (1, -1)]; k.rod(HOLZ3, (-w / 2 - .05, .56, 0), (w / 2 + .05, .56, 0), .025, 4); k.rod(HOLZ3, (-w / 2, .12, .06), (w / 2, .12, .06), .02, 4)
        for i in range(n):
            x = -w / 2 + w * (i + .5) / n
            if kind == 'bow': k.tube(HOLZ2, [(x, .06, .04), (x, .5, .08), (x, 1.0, .04)], .014, 4); k.rod(0xe8dcc0, (x, .08, .04), (x, .98, .04), .004, 3)
            elif i % 2: k.rod(HOLZ2, (x, .04, .07), (x, .98, -.02), .015, 4); k.cone(STEEL, (x, .96, -.024), .03, .2, 4)
            else: k.rod(HOLZ2, (x, .04, .07), (x, .84, -.01), .016, 4); fq(k, [(x, .84, -.01), (x + .14, .9, -.012), (x + .15, .7, -.01), (x + .03, .74, -.01)], (0, 0, 1), STEEL); fq(k, [(x, .84, -.01), (x + .14, .9, -.012), (x + .15, .7, -.01), (x + .03, .74, -.01)], (0, 0, -1), STEEL)
def ziel(k, p, ry=0, s=1.):
    """Zielscheibe aus Stroh mit bemalten Ringen auf Bock"""
    with k.at(p, ry, s):
        [k.rod(HOLZ3, (g * .18, 0, .1), (g * .1, .55, -.04), .022, 4) for g in (1, -1)]; k.rod(HOLZ3, (0, 0, -.28), (0, .5, -.05), .022, 4)
        k.cyl(STRAW, (0, .48, 0), .25, .08, 10, 1, (PI / 2, 0, 0)); [k.cyl(c, (0, .48, .075 + i * .004), r, .006, 10, 1, (PI / 2, 0, 0), m=mt(c)) for i, (c, r) in enumerate(((T, .2), (0xf2ead6, .13), (ROT, .06)))]
        [k.rod(HOLZ2, (x, .48 + y, .08), (x * 1.3, .48 + y * 1.2, .3), .006, 3) for x, y in ((.05, .03), (-.08, -.04))]
def koecher(k, p): x, y, z = p; k.cyl(0x7a5432, p, .05, .3, 6, 1.1); [k.rod(HOLZ2, (x + a, y + .25, z + b), (x + a * 1.6, y + .45, z + b * 1.6), .006, 3) for a, b in ((.02, .01), (-.02, .015), (0, -.02))]; [k.box(0xf2ead6, (x + a * 1.6, y + .42, z + b * 1.6), (.025, .05, .006), b=0) for a, b in ((.02, .01), (-.02, .015))]
def stand(k, p, ry=0, i=0):
    """Marktstand: Bretttisch unter gestreiftem Tuch, Waren je nach i"""
    with k.at(p, ry):
        [k.rod(HOLZ3, (g * .5, 0, e * .3), (g * .5, .7 + .14 * (e < 0), e * .3), .03, 4) for g in (1, -1) for e in (1, -1)]; awn(k, (0, .86, -.34), 1.1, .7, .16, 4); k.box(HOLZ2, (0, .32, .05), (.95, .04, .45), b=0); [k.box(HOLZ3, (g * .4, 0, .05), (.05, .32, .4), b=0) for g in (1, -1)]
        if i % 4 == 0: [fell(k, (-.2 + j * .22, .36 + j * .03, .05), j * .4, c) for j, c in enumerate((0x9a7a5a, 0xd8ccb8, 0x5a4636))]
        elif i % 4 == 1: [k.cyl(0xc8b49a, (-.32 + j * .16, .36, .02 + (j % 2) * .1), .025, .3, 5, .6, (0, 0, PI / 2 - .2)) for j in range(5)]; [k.rod(0x8a7a62, (-.4 + j * .2, .72, -.25), (-.4 + j * .2, .5, -.25), .02, 4) for j in range(5)]
        elif i % 4 == 2: [k.ball(c, (-.3 + j * .12, .38, .05 + (j % 2) * .1), .04, 0) for j, c in enumerate((0xe8a030, 0xd88a20, GOLD, 0xf0b840, 0xc87a1a, STEEL))]; truhe(k, (.25, .36, .05), .2, .7)
        else: [jar(k, (-.3 + j * .2, .36, .05), .6, (0xb5835a, 0x8a6a4a, 0xa0603a)[j % 3]) for j in range(4)]; barrel(k, (.62, 0, .3), .8)
def esse(k, p): forge(k, p, 0, FELS2, 1.05, .9)
def runenstein(k, p, h=.9, ry=0, s=1.):
    """Runenstein mit Schlangenband in Spielerfarbe"""
    with k.at(p, ry, s):
        O = [(-.2, 0), (.2, 0), (.24, h * .55), (.16, h * .9), (0, h), (-.18, h * .88), (-.25, h * .5)]; n = len(O)
        k.add([(x, y, -.07) for x, y in O] + [(x, y, .07) for x, y in O], [tuple(range(n - 1, -1, -1)), tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], mix(FELS, 0xb0b0a6, .4), jit=.05)
        A = [(math.sin(a) * .15, h * .5 + math.cos(a) * h * .34) for a in [i / 9 * TAU * .85 + .5 for i in range(10)]]
        for i in range(len(A) - 1): (x0, y0), (x1, y1) = A[i], A[i + 1]; dx, dy = y1 - y0, -(x1 - x0); L = math.hypot(dx, dy) or 1; dx, dy = dx / L * .022, dy / L * .022; k.add([(x0 - dx, y0 - dy, .072), (x1 - dx, y1 - dy, .072), (x1 + dx, y1 + dy, .072), (x0 + dx, y0 + dy, .072)], [(0, 1, 2, 3)], T, 't', jit=0)
        k.add([(-.04, h * .3, .072), (.05, h * .32, .072), (0, h * .4, .072)], [(0, 1, 2)], ROT, jit=0)
def wissen(k):
    runenstein(k, (.8, 0, .55), 1.0, -.3); runenstein(k, (-.85, 0, .75), .75, .4); table(k, (.05, 0, .8), .7, .36, .32); [k.box(0xe8dcc0, (-.1 + i * .16, .32, .8), (.1, .02, .16), (0, .2 * i, 0), b=0) for i in range(3)]; k.rod(HOLZ2, (.3, .32, .7), (.4, .34, .95), .012, 3)
    [k.box(mix(HOLZ, HOLZ2, k.R()), (-.25 + i * .12, 0, 1.2), (.08, .7 + .05 * i, .04), (0, 0, .08 * (i - 1)), b=0) for i in range(4)]; k.box(T, (-.07, .55, 1.23), (.5, .06, .015), b=0, m='t')
def stabbur(k, p, w=.9, d=.7, ry=0, kind='sch'):
    """Vorratshaus auf Pfosten mit Steinplatten, Treppe, Galerie"""
    with k.at(p, ry):
        for gx in (1, -1):
            for gz in (1, -1): k.rod(HOLZ3, (gx * (w / 2 - .06), 0, gz * (d / 2 - .06)), (gx * (w / 2 - .06), .3, gz * (d / 2 - .06)), .045, 5); k.box(FELS, (gx * (w / 2 - .06), .3, gz * (d / 2 - .06)), (.16, .04, .16), b=0)
        k.box(HOLZ, (0, .34, 0), (w + .1, .06, d + .1), b=0); planken(k, (0, .4, -.04), w, d - .08, .5); k.box(HOLZ3, (0, .4, d / 2), (w + .06, .04, .14), b=0); [k.rod(HOLZ3, (x, .44, d / 2 + .05), (x, .62, d / 2 + .05), .015, 3) for x in (-w / 2 + .03, -.15, .15, w / 2 - .03)]; k.rod(HOLZ3, (-w / 2, .62, d / 2 + .05), (w / 2, .62, d / 2 + .05), .015, 3)
        (rasen(k, (0, .9, -.04), w, d - .08, .35, .14, 0, 2) if kind == 'sod' else schindel(k, (0, .9, -.04), w, d - .08, .35, .14, 0, 1)); gab(k, (0, .9, -.04), w, d - .08, .34, HOLZ3, 0, .06); fq(k, [(-.12, .4, d / 2 - .1 + .02), (.12, .4, d / 2 - .1 + .02), (.12, .78, d / 2 - .1 + .02), (-.12, .78, d / 2 - .1 + .02)], (0, 0, 1), 0x1e1610)
        [k.box(HOLZ2, (w / 2 + .08 + i * .09, .06 * i, d / 2 + .02), (.12, .06 * (4 - i), .2), b=0) for i in range(0)]; ladder(k, (w / 2 + .2, 0, d / 2 + .02), (w / 2 - .05, .42, d / 2 + .02), .18)
def speicher(k):
    stabbur(k, (-1.2, 0, -.55), 1.15, .9); stabbur(k, (.35, 0, -.6), 1.0, .8, 0, 'sod'); [barrel(k, (1.45 + x, 0, -.75 + z), 1.05) for x, z in ((0, 0), (.32, .1), (.15, -.3))]; truhe(k, (-1.5, 0, .7), .3); fell(k, (-1.05, .0, .85), .2)
def dach(k, l, p, w, d, h=1.0):
    """Offenes Schutzdach: Pfosten, Rückwand, Grassoden- oder Schindeldach"""
    with k.at(p):
        [k.rod(HOLZ3, (g * (w / 2 - .08), 0, e * (d / 2 - .08)), (g * (w / 2 - .08), h, e * (d / 2 - .08)), .045, 5) for g in (1, -1) for e in (1, -1)]; k.box(HOLZ3, (0, h - .06, 0), (w, .06, d), b=0)
        planken(k, (0, 0, -d / 2 + .05), w - .1, .06, h - .06); (schindel(k, (0, h, 0), w, d, d * .45, .14, 0, 1) if l else rasen(k, (0, h, 0), w, d, d * .45, .14, .02, 2)); gab(k, (0, h, 0), w, d, d * .44, HOLZ3, 0, .05)
def haus(k, l, p, w, d): return langhaus(k, p, w, d, .58 + .08 * l, 'sch' if l else 'sod', 0, bool(l), True, .12, None, 2, bool(l))
D.K[F] = sys.modules[__name__]
# ---------- Kleinzeug für Höfe ----------
def holzstoss(k, p, ry=0, w=.6): stp(k, p, 2, 3, w, .07, ry, BARK, CUT)
def schaf(k, p, ry=0, c=0xece4d4):
    with k.at(p, ry): [k.rod(0x3a3430, (x, 0, z), (x, .14, z), .015, 4) for x in (.05, -.05) for z in (.08, -.08)]; k.blob(c, (0, .2, 0), (.1, .09, .15), 1, .12); k.blob(0x3a3430, (0, .24, .16), (.04, .045, .065), 0, 0)
def beet(k, p, w=.7, d=.4, kind='cabbage'):
    with k.at(p): k.box(HOLZ3, (0, 0, 0), (w + .06, .06, d + .06), b=0); k.box(0x5a4430, (0, .0, 0), (w, .07, d), b=0); veg(k, (0, .07, 0), w * .9, d * .8, kind)
def zelt(k, p, w=1.2, d=1.0, h=1.0, ry=0, drache=True):
    """Satteldachzelt auf geschnitzten Giebelbrettern (First entlang z, Eingang vorn)"""
    with k.at(p, ry):
        for s in (1, -1):
            for i in range(3): z0, z1 = -d / 2 + d * i / 3, -d / 2 + d * (i + 1) / 3; c = T if i == 1 else 0xe6dcc4; fq(k, [(s * w / 2, 0, z0), (s * w / 2, 0, z1), (0, h, z1), (0, h, z0)], (s, h / w, 0), c, mt(c), jit=.03)
        fq(k, [(-w / 2, 0, -d / 2), (w / 2, 0, -d / 2), (0, h, -d / 2)], (0, 0, -1), 0xd8ccb0); fq(k, [(-w / 2, 0, d / 2), (-.12, 0, d / 2), (0, h * .8, d / 2 + .01), (0, h, d / 2)], (0, 0, 1), 0xd8ccb0); fq(k, [(w / 2, 0, d / 2), (0, h, d / 2), (0, h * .8, d / 2 + .01), (.12, 0, d / 2)], (0, 0, 1), 0xd8ccb0); fq(k, [(-.12, 0, d / 2 - .02), (.12, 0, d / 2 - .02), (0, h * .8, d / 2 - .02)], (0, 0, 1), 0x2a1e16)
        k.rod(HOLZ3, (0, h + .03, -d / 2 - .05), (0, h + .03, d / 2 + .05), .028, 4)
        for e in (1, -1):
            for g in (1, -1): k.beam(HOLZ3, (g * (w / 2 + .03), -.01, e * (d / 2 + .02)), (-g * .12, h + .2, e * (d / 2 + .02)), .05, .05)
            drache and dragon(k, (0, h + .14, e * (d / 2 + .04)), .45, 0 if e > 0 else PI, HOLZ3, GELB)
# ---------- Haupthallen ----------
def hall_0(k):                                                          # Landnahme: Langhaus mit Grassodendach, Zelt, Feuerstelle, Boot auf Rollen
    yard(k, 5.8, 5.8, GND14); langhaus(k, (-.2, 0, -.85), 3.4, 1.55, .6, 'sod', 0, False, True, .12, None, 3); zelt(k, (1.75, 0, .9), .95, 1.05, .9, 0)
    hearth(k, (-.4, 0, 1.0), 1.1); [k.box(HOLZ2, (x, 0, z), (.5, .14, .14), (0, r, 0), b=0) for x, z, r in ((-1.0, 1.15, .3), (.2, 1.3, -.3))]; boat(k, (-1.9, 0, 1.6), .7, .24, .22, PI / 2 + .1, HOLZ2, 8, .55); [k.rod(BARK, (-1.9 + x, .03, 1.6), (-1.9 + x, .03, 1.9), .03, 4) for x in (-.4, .3)]
    holzstoss(k, (1.85, 0, -1.6), 0, .8); vorrat(k, (1.4, 0, -.7), 3); zaun(k, [(-2.6, .2), (-2.6, -2.4), (1.0, -2.4)]); [fahne(k, (g * 1.1, 0, 2.25), 1.95, .48, .95) for g in (1, -1)]; schaf(k, (-2.0, 0, -.2), .6); schaf(k, (-2.25, 0, .25), 2.2, 0x5a4a40); licht(k, (.6, 0, 2.2), .9)
    k.mark('spots', (0, 0, 2.45), PI)
def hall_1(k):                                                          # Häuptlingshof: großes Langhaus mit Schindeldach, Stabbur, Werkhaus, Flechtzaun
    yard(k, 5.85, 5.85, GND14); langhaus(k, (0, 0, -.75), 3.9, 1.75, .7, 'sch', 0, True, True, .16, None, 4, True)
    langhaus(k, (-2.0, 0, 1.0), 1.1, 1.45, .5, 'sod', PI / 2, False, True, .1, .7, 0, False, 0, 2); stabbur(k, (2.0, 0, .95), .95, .8, -PI / 2)
    zaun(k, [(-2.75, -.5), (-2.75, -2.6), (2.75, -2.6), (2.75, -.2)]); [fahne(k, (g * .95, 0, 2.3), 2.15, .5, 1.0) for g in (1, -1)]; [licht(k, (g * .62, 0, .9), .95) for g in (1, -1)]; runenstein(k, (1.6, 0, 2.2), .85, -.3); vorrat(k, (-1.2, 0, 1.75), 3); holzstoss(k, (2.2, 0, -1.9), PI / 2, .7)
    ross(k, (1.0, 0, 1.6), -.9, 0, 1.0); schaf(k, (-.9, 0, 2.3), .4); k.mark('spots', (0, 0, 2.6), PI)
def hall_2(k):                                                          # Jarlshalle: große Methalle mit Drachengiebeln auf Steinterrasse, Seitenhallen, Palisade, Runensteine
    yard(k, 5.9, 5.9, GND14); k.box(FELS2, (0, 0, -.7), (4.9, .22, 2.6), b=0); sockel(k, (0, 0, -.7), 4.75, 2.45, .22); steps(k, (0, 0, .72), 1.1, 2, FELS, 0, .14, .11)
    Y = langhaus(k, (0, .22, -.75), 4.1, 1.85, .82, 'sch', 0, True, True, .0, 1.25, 4, True)
    with k.at((0, Y - .05, -.75)): k.box(HOLZ3, (0, 0, 0), (.3, .32, .3), b=0); schindel(k, (0, .32, 0), .3, .3, .22, .06, 0, 0); [dragon(k, (g * .18, .42, 0), .4, g * PI / 2, HOLZ3, GELB) for g in (1, -1)]
    for g in (1, -1):
        langhaus(k, (g * 2.15, 0, 1.0), 1.45, 1.1, .55, 'sod', g * PI / 2, False, True, .1, .66, 1, False, 0, 3); fahne(k, (g * 1.0, 0, 2.55), 2.4, .52, 1.05); licht(k, (g * .7, .0, 1.35), 1.0); runenstein(k, (g * 1.45, 0, 2.45), .95, -g * .25)
        P = [(g * 2.85, -.4), (g * 2.85, -2.75), (g * .3, -2.75)]; [k.rod(mix(HOLZ, HOLZ3, k.R()), (P[0][0] + (P[1][0] - P[0][0]) * t, 0, P[0][1] + (P[1][1] - P[0][1]) * t), (P[0][0] + (P[1][0] - P[0][0]) * t, .85 + k.R(0, .08), P[0][1] + (P[1][1] - P[0][1]) * t), .065, 5, .6) for t in [i / 9 for i in range(10)]]
        [k.rod(mix(HOLZ, HOLZ3, k.R()), (g * (2.85 - 2.55 * t), 0, -2.75), (g * (2.85 - 2.55 * t), .85 + k.R(0, .08), -2.75), .065, 5, .6) for t in [i / 8 for i in range(1, 9)]]
    vorrat(k, (-1.3, 0, 1.85), 3); ross(k, (1.25, 0, 1.75), -.7, 2, 1.0); k.mark('spots', (0, 0, 2.75), PI)
# ---------- Wohnhäuser: drei Varianten je Stufe ----------
def home_0a(k):                                                         # Grubenhaus: Grassodendach bis auf den Boden, Feuerstelle
    yard(k, 2.8, 2.8, GND14, 13)
    with k.at((0, 0, -.3), PI / 2): k.box(HOLZ3, (0, 0, 0), (1.5, .14, 1.05), b=0); rasen(k, (0, .1, 0), 1.5, 1.05, .82, .12, .03, 3); gab(k, (0, .1, 0), 1.5, 1.05, .8, HOLZ3, 0, .06); [windbrett(k, (g * .87, .1, 0), .66, .8, g) for g in (1, -1)]
    tor(k, (0, 0, .48), .34, .5); fq(k, [(-.44, .1, .47), (.44, .1, .47), (0, .86, .47)], (0, 0, 1), HOLZ2)
    hearth(k, (.75, 0, .85), .7); holzstoss(k, (-.85, 0, .85), .3, .55); schild(k, (-.4, .25, .75), .13, .2, -.25)
def home_0b(k):                                                         # Prunkzelt mit Drachengiebeln, Kochfeuer, Kessel
    yard(k, 2.8, 2.8, GND14, 13); zelt(k, (0, 0, -.25), 1.25, 1.4, 1.15); hearth(k, (.75, 0, .9), .75); [k.rod(IRON, (.75 + g * .18, 0, .9), (.75, .5, .9), .012, 3) for g in (1, -1)]; k.cyl(IRON, (.75, .26, .9), .09, .1, 7, .85)
    truhe(k, (-.8, 0, .85), .3); fell(k, (-.3, .0, 1.0), -.4); schild(k, (-.85, .22, .55), .13, -.5, -.25); [k.rod(HOLZ3, (x, 0, .8), (x, .7, .8), .02, 3) for x in (.95,)]
def home_0c(k):                                                         # kleine Hütte mit Pultdach aus Soden, Holzstoß und Trockengestell
    yard(k, 2.8, 2.8, GND14, 13); langhaus(k, (-.2, 0, -.3), 1.3, 1.0, .5, 'sod', -PI / 2, False, False, .08, .5, 0, False, 0, 2); tor(k, (-.2, .08, .37), .34, .46)
    holzstoss(k, (.95, 0, -.35), PI / 2, .7); [k.rod(HOLZ3, (x, 0, .85), (x, .72, .85), .025, 4) for x in (-1.0, -.3)]; k.rod(HOLZ3, (-1.05, .7, .85), (-.25, .7, .85), .02, 4); [k.cyl(0xc8b49a, (-.95 + j * .14, .45, .85), .025, .24, 5, .6) for j in range(5)]; barrel(k, (.8, 0, .8), .9)
def home_1a(k):                                                         # Langhaus mit Grassodendach, Flechtzaun, Gemüsebeet
    yard(k, 2.85, 2.85, GND14, 13); langhaus(k, (0, 0, -.45), 2.1, 1.15, .58, 'sod', 0, False, True, .12, None, 2, False, -.35, 4)
    zaun(k, [(-1.35, .35), (-1.35, 1.3), (-.2, 1.3)]); beet(k, (-.75, 0, .85), .65, .45); holzstoss(k, (1.0, 0, .75), 0, .55); barrel(k, (.55, 0, .95), .9)
def home_1b(k):                                                         # Flechtwerkhaus mit Lehmputz und Schindeldach, Vorbau, Ziegenstall
    yard(k, 2.85, 2.85, GND14, 13)
    with k.at((-.2, 0, -.4)):
        sockel(k, (0, 0, 0), 1.6, 1.15, .1); k.box(0xd8c8a4, (0, .1, 0), (1.6, .56, 1.15), b=0); [k.box(HOLZ3, (x, .1, 0), (.08, .56, 1.2), b=0) for x in (-.8, -.27, .27, .8)]; k.box(HOLZ3, (0, .62, 0), (1.66, .06, 1.2), b=0)
        schindel(k, (0, .66, 0), 1.6, 1.15, .7, .2, .02, 1); gab(k, (0, .66, 0), 1.6, 1.15, .68, HOLZ3, 0, .06); [windbrett(k, (g * 1.0, .66, 0), .78, .68, g) for g in (1, -1)]; tor(k, (.2, .1, .585), .34, .48)
    with k.at((1.05, 0, -.45)): [k.rod(HOLZ3, (g * .26, 0, e * .35), (g * .26, .55 - .1 * (g < 0) * 0, e * .35), .03, 4) for g in (1, -1) for e in (1, -1)]; rasen(k, (0, .55, 0), .7, .52, .22, .08, 0, 1, PI / 2)
    schaf(k, (1.05, 0, .4), .4, 0xd8ccb8); schaf(k, (.75, 0, .85), 2.0); zaun(k, [(.45, .2), (.45, 1.25), (1.35, 1.25)]); beet(k, (-.75, 0, .85), .6, .4, 'carrot'); schild(k, (-.55, .4, .2), .13, 0, -.2)
def home_1c(k):                                                         # Hof: kurzes Langhaus mit Seitentür, Stabbur, Brunnen
    yard(k, 2.85, 2.85, GND14, 13); langhaus(k, (.4, 0, -.35), 1.75, 1.05, .55, 'sod', -PI / 2, False, False, .1, None, 0, False, 0, 3); tor(k, (.4, .1, .525), .34, .44); schild(k, (-.17, .4, .1), .13, -PI / 2)
    stabbur(k, (-.85, 0, -.35), .7, .6, .3, 'sod'); k.cyl(FELS2, (-.75, 0, .85), .22, .3, 8); k.cyl(0x3a5a6a, (-.75, .28, .85), .17, .02, 8); [k.rod(HOLZ3, (-.75 + g * .2, .3, .85), (-.75 + g * .05, .75, .85), .02, 3) for g in (1, -1)]; k.rod(HOLZ2, (-.9, .74, .85), (-.6, .74, .85), .02, 3)
    holzstoss(k, (1.05, 0, 1.0), PI / 2, .5); barrel(k, (-.15, 0, 1.05), .85)
def home_2a(k):                                                         # großes Langhaus: Schindeldach, Drachenköpfe, Vordach, Schildreihe
    yard(k, 2.9, 2.9, GND14, 13); langhaus(k, (0, 0, -.45), 2.35, 1.3, .66, 'sch', 0, True, True, .14, None, 4, True, 0, 0)
    vorrat(k, (-1.05, 0, .9), 3); fahne(k, (1.15, 0, .95), 1.5, .38, .72); beet(k, (.6, 0, 1.05), .55, .3); licht(k, (-.5, 0, 1.15), .75)
def home_2b(k):                                                         # zweigeschossiges Haus mit Galerie, Stabbur, Sodendach
    yard(k, 2.9, 2.9, GND14, 13)
    with k.at((-.3, 0, -.5)):
        sockel(k, (0, 0, 0), 1.6, 1.15, .14); planken(k, (0, .14, 0), 1.6, 1.15, .55); k.box(HOLZ3, (0, .69, .02), (1.85, .06, 1.42), b=0); planken(k, (0, .75, -.06), 1.75, 1.15, .45, HOLZ2)
        [k.rod(HOLZ3, (x, .75, .66), (x, 1.12, .66), .02, 3) for x in (-.86, -.43, 0, .43, .86)]; k.rod(HOLZ3, (-.88, .98, .66), (.88, .98, .66), .02, 3); [k.box(T if i % 2 == 0 else 0xece2c8, (-.7 + i * .28, .82, .665), (.24, .14, .01), b=0, m=mt(T if i % 2 == 0 else 0)) for i in range(6)]
        schindel(k, (0, 1.2, -.06), 1.75, 1.15, .66, .2, .02, 1); gab(k, (0, 1.2, -.06), 1.75, 1.15, .64, HOLZ3, 0, .06); [windbrett(k, (g * 1.08, 1.2, -.06), .78, .64, g, True, .8) for g in (1, -1)]; tor(k, (0, .14, .585), .34, .5); ladder(k, (1.0, 0, .5), (.88, .76, .5), .18)
    stabbur(k, (1.05, 0, .55), .62, .55, -.4, 'sod'); [schild(k, (x, .3, 1.15), .13, 0, -.2) for x in (-.9, -.6)]; beet(k, (-.25, 0, 1.05), .5, .3, 'carrot')
def home_2c(k):                                                         # Hakenhof: zwei Häuser im Winkel, Hofplatz mit Brunnen und Runenstein
    yard(k, 2.9, 2.9, GND14, 13); langhaus(k, (.25, 0, -.75), 2.0, .95, .6, 'sch', 0, True, True, .12, None, 2, False, .2, 0)
    langhaus(k, (-.95, 0, .35), 1.25, .8, .52, 'sod', PI / 2, False, True, .1, .55, 0, False, 0, 2)
    k.cyl(FELS2, (.55, 0, .6), .2, .28, 8); k.cyl(0x3a5a6a, (.55, .26, .6), .15, .02, 8); k.rod(HOLZ3, (.55, 0, .35), (.55, 1.0, .35), .03, 4); k.rod(HOLZ2, (.15, 1.05, .35), (.9, .85, .55), .02, 3)
    runenstein(k, (.95, 0, 1.05), .6, -.4); barrel(k, (-.3, 0, 1.1), .85); ross(k, (.0, 0, .85), 1.4, 1, .85)
# ---------- Thingplatz ----------
def uniq(k):                                                            # Thingplatz: Hügel mit Hochsitz, Haselpfosten mit Seil, Bänke, Schiffssetzung, Runenstein
    base(k); R = 2.0; k.cyl(mix(SOD, ERDE, .3), (0, 0, -.7), .95, .32, 12, .82); k.cyl(SOD2, (0, .32, -.7), .78, .02, 12)
    with k.at((0, .34, -.85)): k.box(HOLZ3, (0, 0, 0), (.6, .3, .45), b=0); k.box(HOLZ2, (0, .3, .04), (.62, .04, .5), b=0); k.box(HOLZ3, (0, .3, -.2), (.62, .62, .08), b=0); k.box(T, (0, .5, -.15), (.5, .3, .012), b=0, m='t'); [k.rod(HOLZ3, (g * .29, .3, -.2), (g * .29, 1.02, -.2), .035, 5) for g in (1, -1)]; [dragon(k, (g * .29, .98, -.2), .4, 0, HOLZ3, GELB) for g in (1, -1)]; fell(k, (0, .35, .05), 0, 0xd8ccb8)
    steps(k, (0, 0, .2), .5, 2, FELS, 0, .12, .12)
    A = [i / 16 * TAU for i in range(17)]; P = [(math.sin(a) * R, math.cos(a) * R * .95 - .1) for a in A]; gap = lambda x, z: z > 1.4 and abs(x) < .5
    for i in range(16):
        (x0, z0), (x1, z1) = P[i], P[i + 1]; k.rod(0x9a7a52, (x0, 0, z0), (x0, .62, z0), .03, 4); not (gap(x0, z0) or gap(x1, z1)) and ropeline(k, [(x0, .55, z0), ((x0 + x1) / 2, .5, (z0 + z1) / 2), (x1, .55, z1)], .012, 0xd9c79a)
    for i in range(12): a = i / 12 * TAU; x, z = math.sin(a) * .3 * (1 - abs(math.cos(a)) ** 3 * .6), math.cos(a) * .82; k.rock(mix(FELS, FELS2, k.R()), (-1.2 + x, .05, .55 + z), (.07, .16 + .1 * (i in (0, 6)), .07), 9)
    [k.box(HOLZ2, (g * .75, 0, .55), (.62, .16, .16), (0, g * .35, 0), b=0) for g in (1,)]; k.box(HOLZ2, (.7, 0, 1.0), (.62, .16, .16), (0, .2, 0), b=0); [fahne(k, (g * 1.45, 0, -1.6), 2.1, .5, 1.0) for g in (1, -1)]; runenstein(k, (1.35, 0, .2), .75, -.4); [licht(k, (g * .9, 0, -.05), .85) for g in (1, -1)]
    k.mark('spots', (0, 0, 1.6), PI)
# ---------- eigene Bauten ----------
def b_temple(k, l):                                                     # Stufe 0: Hain mit Esche, Götterpfählen, Steinaltar; Stufe 1: Tempelhalle mit gestuftem Schuppendach
    base(k)
    if l:
        with k.at((0, 0, -1.0)):
            sockel(k, (0, 0, 0), 2.3, 1.75, .18); planken(k, (0, .18, 0), 2.3, 1.75, .7); schindel(k, (0, .88, 0), 2.3, 1.75, .9, .3, 0, 1); gab(k, (0, .88, 0), 2.3, 1.75, .88, HOLZ3, 0, .08); [windbrett(k, (g * 1.45, .88, 0), 1.18, .88, g, True) for g in (1, -1)]
            planken(k, (0, 1.65, 0), .9, 1.1, .5); schindel(k, (0, 2.15, 0), 1.1, .9, .58, .2, 0, 1, PI / 2); gab(k, (0, 2.15, 0), 1.1, .9, .56, HOLZ3, PI / 2, .05)
            [dragon(k, (0, 2.68, g * .7), .5, 0 if g > 0 else PI, HOLZ3, GELB) for g in (1, -1)]; k.rod(GOLD, (0, 2.78, 0), (0, 3.1, 0), .025, 4); k.ball(GOLD, (0, 3.12, 0), .05, 0); tor(k, (0, .18, .885), .46, .62, True); [schild(k, (g * .75, .6, .9), .16) for g in (1, -1)]
        tree(k, (1.6, 0, -1.6), 1.25); [k.box(HOLZ3, (g * .95, 0, .55), (.14, .95, .14), (0, .3 * g, 0), b=0) for g in (1, -1)]
    else:
        tree(k, (0, 0, -1.2), 1.9); [k.blob(mix(0x7a9a4a, 0x5f7f3a, k.R()), (k.R(-.6, .6), 1.6 + k.R(0, .5), -1.2 + k.R(-.5, .5)), (.42, .3, .42), 1, .1) for _ in range(4)]
        for i, a in enumerate((-.8, 0, .8)): x, z = math.sin(a) * 1.3, -1.2 + math.cos(a) * 1.0; k.cyl(HOLZ, (x, 0, z), .09, .85 + .1 * (i == 1), 6, .9); k.ball(HOLZ2, (x, .95 + .1 * (i == 1), z), (.1, .13, .1), 0); k.box(T, (x, .55, z), (.2, .08, .2), b=0, m='t'); [k.ball(RAB, (x + g * .04, .98 + .1 * (i == 1), z + .08), .018, 0) for g in (1, -1)]
        zaun(k, [(-2.0, -.1), (-2.0, -2.0), (2.0, -2.0), (2.0, -.1)], .32)
    k.box(FELS2, (0, 0, .7), (.9, .36, .55), b=.03); k.box(FELS, (0, .36, .7), (.95, .06, .6), b=0); hearth(k, (0, .42, .7), .5); [runenstein(k, (g * 1.55, 0, .9), .75, g * .3) for g in (1, -1)]; [licht(k, (g * .75, 0, 1.4), .85) for g in (1, -1)]; [fahne(k, (g * 1.95, 0, 1.95), 1.9 + .2 * l) for g in (1, -1)]
    k.mark('spots', (0, 0, 1.55), PI)
def b_tower(k, l):                                                      # Wachturm: Pfostenbühne mit Sodendach und Horn; Stufe 1 auf Steinsockel mit Schindeldach und Signalfeuer
    base(k, 2.85, 2.85, 10); h = 2.3 if l else 1.65; y0 = .45 if l else 0
    if l: sockel(k, (0, 0, -.1), 1.3, 1.3, .45)
    with k.at((0, y0, -.1)):
        H = h - y0; [k.rod(HOLZ3, (g * .6, 0, e * .6), (g * .5, H, e * .5), .06, 5, .85) for g in (1, -1) for e in (1, -1)]; [k.beam(HOLZ2, (-.6, H * .15, e * .62), (.55, H * .75, e * .56), .05, .03) for e in (1, -1)]; [k.beam(HOLZ2, (e * .62, H * .15, -.6), (e * .56, H * .75, .55), .05, .03) for e in (1, -1)]
        k.box(HOLZ2, (0, H - .05, 0), (1.3, .08, 1.3), b=0); [planken(k, (0, H + .03, g * .6), 1.2, .06, .32) for g in (1, -1)]; [planken(k, (g * .6, H + .03, 0), .06, 1.1, .32) for g in (1, -1)]; [schild(k, (x, H + .2, .66), .13) for x in (-.35, .35)]
        [k.rod(HOLZ3, (g * .55, H + .3, e * .55), (g * .5, H + .95, e * .5), .03, 4) for g in (1, -1) for e in (1, -1)]; (schindel(k, (0, H + .92, 0), 1.0, 1.0, .5, .14, 0, 1) if l else rasen(k, (0, H + .92, 0), 1.0, 1.0, .5, .14, 0, 2)); gab(k, (0, H + .92, 0), 1.0, 1.0, .48, HOLZ3, 0, .05)
        k.tube(0xe8dcc0, [(.4, H + .45, .45), (.5, H + .55, .5), (.52, H + .7, .45)], [.02, .035, .05], 5)
        ladder(k, (.0, -y0, .95), (0, H, .62), .24)
    l and licht(k, (-1.0, 0, 1.0), 1.0); fahne(k, (-1.2, 0, .9) if not l else (1.15, 0, .95), 1.5 + .1 * l, .38, .75); vorrat(k, (1.0, 0, .9) if not l else (-1.0, 0, -1.0), 2, .9); k.mark('spots', (0, h + .05, -.1), 0)
def b_castle(k, l=0):                                                   # Ringburg: Erdwall mit Palisade, vier Tore, vier Langhäuser im Geviert
    base(k, 5.8, 5.8, 16); R = 2.55; n = 28
    for i in range(n):
        a, b = i / n * TAU, (i + 1) / n * TAU; m = (a + b) / 2
        if any(abs(((m - g + PI) % TAU) - PI) < .2 for g in (0, PI / 2, PI, 3 * PI / 2)): continue
        P = lambda r, y, t: (math.sin(t) * r, y, math.cos(t) * r)
        fq(k, [P(R + .35, 0, a), P(R + .35, 0, b), P(R + .05, .5, b), P(R + .05, .5, a)], (math.sin(m), .6, math.cos(m)), mix(SOD, SOD3, k.R()), jit=.05); fq(k, [P(R - .35, 0, a), P(R - .35, 0, b), P(R - .05, .5, b), P(R - .05, .5, a)], (-math.sin(m), .6, -math.cos(m)), mix(SOD, SOD2, k.R()), jit=.05); fq(k, [P(R + .05, .5, a), P(R + .05, .5, b), P(R - .05, .5, b), P(R - .05, .5, a)], (0, 1, 0), SOD3)
        for j in range(3): t = a + (b - a) * (j + .5) / 3; k.rod(mix(HOLZ, HOLZ3, k.R()), P(R + .06, .45, t), P(R + .06, 1.05 + k.R(0, .06), t), .062, 5, .55)
        i % 3 == 0 and schild(k, P(R + .16, .78, m), .14, m)
    for q in range(4):
        with k.at((0, 0, 0), q * PI / 2):
            for g in (1, -1): k.box(HOLZ3, (g * .45, 0, R), (.18, 1.45, .7), b=0); k.ball(T, (g * .45, 1.5, R), .07, 0, m='t')
            k.box(HOLZ3, (0, 1.2, R), (1.1, .14, .7), b=0); rasen(k, (0, 1.34, R), 1.2, .7, .26, .08, 0, 1) if q else schindel(k, (0, 1.34, R), 1.2, .7, .3, .1, 0, 1)
            not q and fahne(k, (.8, 0, R + .55), 2.0, .46, .9)
    for x, z in ((-.9, -.9), (.9, -.9), (-.9, .9), (.9, .9)):
        with k.at((x, 0, z), PI / 2 * (x * z > 0)): langhaus(k, (0, 0, 0), 1.1, .6, .45, 'sch' if z < 0 else 'sod', 0, z < 0 and x < 0, False, .06, .42, 0, False, 0, 1)
    hearth(k, (0, 0, 0), .8); licht(k, (0, 0, 1.9), 1.0); ross(k, (1.6, 0, .05), .3, 3, 1.0); vorrat(k, (-1.6, 0, .1), 3); k.mark('spots', (0, 0, 2.9), PI)
def b_harbor(k, l=0):                                                   # Bootshaus (Naust) mit Sodendach, Stege, Langschiff am Liegeplatz, Trockenfischgestelle
    seewasser(k, F)
    with k.at((0, 0, -1.5)): base(k, 4.42, 2.95, 16)
    plankway(k, -2.2, .42, -.42, .62, .22, HOLZ2, False); plankway(k, 1.5, 2.2, -.42, .62, .22, HOLZ2, False); [k.rod(HOLZ3, (x, -1.4, .52), (x, .2, .52), .07, 5) for x in (-2.1, -.9, .34, 2.12)]; jetty(k, -2.2, -1.42, .62, 2.98, 0, poles=2); jetty(k, 1.54, 2.2, .62, 2.98, 0, poles=2)
    with k.at((-1.0, 0, -1.75)):
        sockel(k, (0, 0, 0), 2.0, 1.35, .3); rasen(k, (0, .3, 0), 1.35, 2.0, .9, .2, .04, 3, PI / 2); gab(k, (0, .3, 0), 1.35, 2.0, .88, HOLZ3, PI / 2, .07); fq(k, [(-.55, .02, .75), (.55, .02, .75), (.55, .3, .75), (0, .95, .7), (-.55, .3, .75)], (0, 0, 1), 0x1e1610)
        [k.beam(HOLZ3, (g * 1.22, .1, .88), (-g * .2, 1.45, .88), .13, .05) for g in (1, -1)]; [k.beam(T, (g * 1.1, .2, .91), (-g * .1, 1.32, .91), .06, .012, m='t') for g in (1, -1)]; dragon(k, (0, 1.22, .9), .55, 0, HOLZ3, GELB)
    slipway(k, 1.05, -2.6, .95, .95, False); kahn(k, (1.05, .3, -1.45), .82, 0); kahn(k, (-1.0, -.2, 1.85), .9, 0, True)
    for x in (-1.95,): [k.rod(HOLZ3, (x, .22, z), (x, 1.05, z), .03, 4) for z in (1.2, 2.2)]; k.rod(HOLZ3, (x, 1.0, 1.15), (x, 1.0, 2.25), .025, 4); [k.cyl(0xc8b49a, (x, .7, 1.25 + j * .12), .03, .3, 5, .55) for j in range(9)]
    netrack(k, (1.9, .22, 1.6), PI / 2, .9, .66); barrel(k, (1.75, .22, .2), .9); truhe(k, (2.0, .22, -.1), PI / 2, .9); [fahne(k, (x, 0, z), 1.8, .44, .88) for x, z in ((-.02, -.8), (2.06, -.82))]; licht(k, (1.87, .22, 2.75), .7); k.mark('spots', (-.6, .22, .3), 0)
def kahn(k, p, s=1., ry=0, mast_=False):
    """Kleines Ruderboot mit hochgezogenen Steven, Spielerfarbe-Streifen"""
    with k.at(p, ry, s):
        boat(k, (0, 0, 0), .78, .24, .24, PI / 2, HOLZ2, 9, .7, .3); [k.tube(HOLZ3, [(0, .18, e * .74), (0, .38, e * .86), (0, .5, e * .8)], .028, 4) for e in (1, -1)]; [k.box(T, (g * .2, .15, 0), (.015, .04, 1.0), b=0, m='t') for g in (1, -1)]
        if mast_: k.rod(HOLZ3, (0, .05, .05), (0, 1.0, .05), .02, 4); k.rod(HOLZ2, (-.3, .9, .08), (.3, .9, .08), .015, 3); [fq(k, [(-.28, .88, .09), (.28, .88, .09), (.26, .45, .14), (-.26, .45, .14)], (0, 0, e), T if e > 0 else 0xe8dcc4, 't') for e in (1, -1)]
# ---------- Mauern und Tor (Maße wie walls.py) ----------
def walls_c(k):
    k.ao = .6; sockel(k, (0, 0, 0), .5, .5, .3); [k.rod(mix(HOLZ, HOLZ3, k.R()), (math.cos(a) * .17, .28, math.sin(a) * .17), (math.cos(a) * .17, .95 + .05 * (i % 2), math.sin(a) * .17), .07, 5, .55) for i, a in enumerate([j / 6 * TAU for j in range(6)])]
    k.cyl(HOLZ3, (0, .3, 0), .2, .62, 6); rev(k, [(.24, .8), (.24, .9)], T, 8, None, 't'); k.cone(T, (0, 1.0, 0), .13, .26, 6, m='t'); k.ball(GOLD, (0, 1.28, 0), .035, 0)
def walls_a(k, x0=0., w=.75):
    k.ao = .6
    with k.at((x0 + w / 2, 0, 0)):
        for g in (1, -1): fq(k, [(-w / 2, 0, g * .36), (w / 2, 0, g * .36), (w / 2, .34, g * .12), (-w / 2, .34, g * .12)], (0, .7, g), mix(SOD, SOD3, .3 + .3 * (g < 0)), jit=.04); fq(k, [(-w / 2, .34, .12), (w / 2, .34, .12), (w / 2, .34, -.12), (-w / 2, .34, -.12)], (0, 1, 0), SOD3)
        n = max(2, round(w / .14)); [k.rod(mix(HOLZ, HOLZ3, k.R()), (-w / 2 + w * (i + .5) / n, .3, 0), (-w / 2 + w * (i + .5) / n, .86 + .05 * (i % 2), 0), .066, 5, .55) for i in range(n)]
        for g in (1, -1): k.box(HOLZ3, (0, .6, g * .07), (w, .07, .03), b=0); k.box(T, (0, .66, g * .085), (w, .04, .01), b=0, m='t')
def gates(k):
    base(k, 4.4, 1.4, 11); k.ao = .9
    for s in (1, -1):
        with k.at((s * 1.955, 0, 0)): walls_a(k, -.295, .59)
    for s in (1, -1):
        with k.at((s * 1.22, 0, 0)):
            sockel(k, (0, 0, 0), .8, 1.05, .5); planken(k, (0, .5, 0), .8, 1.05, .85); k.box(HOLZ2, (0, 1.35, 0), (1.0, .08, 1.25), b=0); [planken(k, (0, 1.43, g * .58), .96, .05, .28) for g in (1, -1)]
            [k.rod(HOLZ3, (g * .42, 1.43, e * .55), (g * .42, 2.0, e * .55), .035, 4) for g in (1, -1) for e in (1, -1)]; schindel(k, (0, 1.98, 0), 1.15, 1.0, .55, .12, 0, 1, PI / 2); [schild(k, (0, 1.6, g * .63), .15, 0 if g > 0 else PI) for g in (1, -1)]
            [dragon(k, (0, 2.46, g * .62), .4, 0 if g > 0 else PI, HOLZ3, GELB) for g in (1, -1)]
    for z in (.42, -.42): k.box(HOLZ3, (0, 1.5, z), (1.8, .14, .16), b=0); k.box(T, (0, 1.56, z + (.085 if z > 0 else -.085)), (1.6, .07, .01), b=0, m='t')
    [k.beam(HOLZ3, (g * .82, 1.52, .42), (-g * .1, 1.92, .42), .05, .12) for g in (1, -1)]; dragon(k, (0, 1.74, .46), .5, 0, HOLZ3, GELB)
    with k.part('door', (0, 0, 0)):
        for g in (1, -1):
            with k.at((g * .38, 0, 0)): [k.box(mix(HOLZ2, HOLZ, k.R()), (-.3 + i * .15, 0, 0), (.14, 1.32, .08), b=0) for i in range(5)]; [k.box(IRON, (0, y, .045), (.74, .05, .02), b=0) for y in (.3, 1.0)]; k.beam(HOLZ3, (-.33, .3, .05), (.33, 1.0, .05), .06, .03)
# ---------- Langschiff (eigene Einheit) ----------
def u_f14(k):                                                           # Drachenschiff: Klinkerrumpf, hohe Steven mit Drachenkopf und Schwanz, Schildreihe, gestreiftes Rahsegel
    from units import two
    h = Hull(4.1, lambda u: .46 * (1 - .96 * abs(u) ** 2.8), lambda u: .4 + .5 * abs(u) ** 5, lambda u: -.3 + .26 * abs(u) ** 3, .55, (.2, .2))
    shell(k, h, lambda j, i: ((T, 't') if i % 2 == 0 else (0xf0e6cc, 'v')) if j == 0 else (mix(0x7a5232, 0x5e3e26, (j * .45 + i * .11) % 1), 'v'), 14, 4, .2, .04, .02, strips=3, rail=HOLZ3, rh=.022, ends=(HOLZ3, HOLZ3))
    stem(k, h, 1, HOLZ3, .045, .5, curl=.05); stem(k, h, -1, HOLZ3, .042, .42, curl=-.12)
    dragon(k, (0, .88, 2.1), .75, 0, HOLZ3, GOLD); [k.box(ROT, (q * .045, 1.2, 2.32), (.012, .03, .08), b=0) for q in (1, -1)]
    k.tube(HOLZ3, [(0, .82, -2.08), (0, 1.0, -2.2), (0, 1.12, -2.08), (0, 1.06, -1.98)], [.045, .036, .026, .015], 5)
    for z in (1.86, 1.95, 2.02): k.box(GOLD, (0, h.top(z / 2.05) + .02, z), (.1, .02, .05), b=0)
    Z = [-1.25 + i * .36 for i in range(8)]
    for s in (1, -1):
        for i, z in enumerate(Z):
            x = h.x(z / 2.05, .36) + .03
            with k.at((s * x, .38, z), s * PI / 2, 1, -.1):
                O = [(math.sin(a), math.cos(a)) for a in [(j + .5) / 8 * TAU for j in range(8)]]; c = (T, 0xf0e6cc, 0x2a2420)[i % 3] if i % 3 != 0 else T
                k.add([(a * .15, b * .15, -.012) for a, b in O], [tuple(range(8))], HOLZ3); k.add([(a * .15, b * .15, .008) for a, b in O] + [(0, 0, .02)], [((j + 1) % 8, j, 8) for j in range(8)], c, 't' if c == T else 'v')
                c2 = 0xf0e6cc if c != 0xf0e6cc else T; fq(k, [(-.15, -.018, .013), (.15, -.018, .013), (.15, .018, .013), (-.15, .018, .013)], (0, 0, 1), c2, 't' if c2 == T else 'v', jit=0); k.cone(0x8a9098, (0, 0, .015), .035, .03, 5, (PI / 2, 0, 0))
        oars(k, s, (.44, .3, 0), [-1.1 + i * .36 for i in range(7)], (-.12, .04), (.62, -.2), .015, bl=.16, bw=.05, tip=None)
    dais(k, h, (-1, -.86, -.66), .3, .2); k.box(HOLZ2, (0, .2, 0), (.18, .05, 2.6), b=0); [k.box(0x9a7a52, (q * .22, .24, z), (.24, .03, .1), b=0) for q in (1, -1) for z in (-.8, .8)]
    truhe(k, (.2, .24, -1.05), 0); k.blob(0x8a7a5a, (-.18, .3, .95), (.12, .1, .16), 1, .1); k.cyl(HOLZ, (.15, .24, .98), .08, .14, 7)
    with k.part('mast', (0, .27, .1)):
        k.rod(HOLZ, (0, 0, 0), (0, 2.1, 0), .045, 7, .6); nx, ny, w1, w2, y1, y2, B = 6, 4, 1.5, 1.45, 1.86, .62, .32
        f = lambda i, j: ((w1 + (w2 - w1) * j / ny) * (i / nx - .5), y1 + (y2 - y1) * j / ny + .08 * (1 - (2 * i / nx - 1) ** 2) * j / ny, .05 + B * math.sin(PI * .82 * j / ny) * (1 - .72 * abs(2 * i / nx - 1) ** 2))
        for i in range(nx):
            for j in range(ny): c = T if i % 2 == 0 else 0xf0e6cc; two(k, [f(i, j), f(i, j + 1), f(i + 1, j + 1), f(i + 1, j)], [(0, 1, 2, 3)], tint(c, (1, .94)[j % 2]), 't' if c == T else 'v')
        k.rod(HOLZ3, f(0, ny), f(nx, ny), .012, 4)
        yard_(k, 1.56, 1.88, .05, HOLZ3, .03); k.cone(GOLD, (0, 2.1, 0), .05, .16, 5); pennon(k, (0, 2.06, 0), .5, .16)
        [ropeline(k, [(0, 1.95, 0), (q * .42, .12, -.35)], .009) for q in (1, -1)]; ropeline(k, [(0, 2.0, 0), (0, .5, 1.9)], .009); ropeline(k, [(0, 2.0, 0), (0, .5, -1.7)], .009)
    k.tube(HOLZ3, [(.36, .52, -1.5), (.48, .3, -1.68), (.5, -.25, -1.78)], [.018, .02, .02], 4); k.box(HOLZ3, (.5, -.34, -1.8), (.03, .3, .14), b=0)
D.K[F] = sys.modules[__name__]
ALL = D.alle(F, globals()) | {'u_f14': lift(u_f14)}
