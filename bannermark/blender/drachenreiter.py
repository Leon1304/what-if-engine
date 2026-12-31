# Volk 50 Drachenreiter, frei erfunden: ein Bergvolk, das mit Drachen lebt. Hallen halb in den Fels gebaut, dunkler Basalt (Blöcke und sechseckige Säulen), schwere Eichenbalken, steile, geschwungene Dächer aus rotbraunen
# Drachenschuppen mit Stachelfirst, Drachenköpfe an den Giebeln, Glutschalen, Türme mit Hornspitzen, Fahnen wie Schwingen. Keine Langschiffdächer, keine Schildreihen, kein Fachwerk: das sind die Nordvölker.
# Die Spielerfarbe liegt als Schuppenreihen in den Dächern, auf Giebelschilden, Behängen und Fahnen.
# Haupthallen, Wohnhäuser (je Stufe drei Fassungen: fhome_50_<stufe>, …_b, …_c), Volksbau Drachenhorst, alle Bauten, Mauern, Tor.
from imm import *
from nations import qz
from schlank import kiste, stange, schlauch, rohr, perle
from units import two
from volk_drachenreiter import wurm, fell_, bh, zacke, L3, SCHU, SCHU2, SCHU3, GLUT, FLAM, KOHLE, BEIN, BRO, LED, LED2_, FELL, H50
def bx(k, c, p, d, r=(0, 0, 0), m=None, ohne=(0,)): kiste(k, c, p, d, r, m or mt(c), None, ohne if not (r[0] or r[2]) else ())
def mit(k, p, ry, f):
    with k.at(p, ry): f()
BA, BA2, BA3, BA4 = 0x55525b, 0x46434c, 0x6a6770, 0x37343c                # Basalt
EI, EI2, EID, EIH = 0x8a5f3a, 0x67442a, 0x40291c, 0xb0824e                # Eiche
DS, DS2, DS3, DSD = 0x9a3f2a, 0x7e3022, 0xb5573a, 0x4c1f19                # Dachschuppen
DU, GND, ASCH, FLEI = 0x1d1715, 0x7d7658, 0x67615c, 0xb8574a
# ====================================================================== Fels
HEX = [(0, 0), (1, 0), (.5, 1), (-.5, 1), (-1, 0), (-.5, -1), (.5, -1), (1.5, 1), (2, 0), (1.5, -1), (-1.5, 1), (-2, 0), (-1.5, -1), (0, 2), (1, 2), (-1, 2)]
def saeulen(k, p, hs, r=.17, ry=0, c=BA):
    """Bündel sechseckiger Basaltsäulen; hs = Höhen der Säulen um die Mitte (Reihenfolge HEX), helle Bruchflächen oben"""
    with k.at(p, ry):
        for (a, b), h in zip(HEX, hs):
            if h <= 0: continue
            x, z = a * r * 1.76, b * r * 1.52; q = mix(c, BA2, k.R(0, .8)); V = [(x + math.sin(i / 6 * TAU) * r, y, z + math.cos(i / 6 * TAU) * r) for y in (-.05, h) for i in range(6)]; k.add(V, [(i, (i + 1) % 6, 6 + (i + 1) % 6, 6 + i) for i in range(6)], q, jit=.08); k.add(V[6:], [tuple(range(6))], tint(q, 1.32), jit=.05)
def fels(k, p, d, c=BA, n=11): k.rock(mix(c, BA2, k.R(0, .6)), p, d, n)
def massiv(k, x, z, w, h, d, n=8):
    """Kantiger Felsblock mit flacher, schräger Kuppe"""
    A = [k.R(-.2, .2) for _ in range(n)]; V = []; sx, sz = k.R(-.12, .12), k.R(-.05, .1)
    for t, q in ((-.03, 1.04), (.45, 1.), (.86, .84), (1, .56)):
        for i in range(n): a = (i + A[i] * .8) / n * TAU; o = 1 + A[(i * 3 + round(t * 5)) % n] * .5; V.append((x + math.sin(a) * w * q * o + sx * t * w, h * t * (1 + (A[i] * .55 if t > .3 else 0)), z + math.cos(a) * d * q * min(1.02, o) + sz * t * d))
    F = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(3) for i in range(n)]
    for f in F: k.add([V[i] for i in f], [(0, 1, 2), (0, 2, 3)], mix(BA, BA2, k.R()), jit=.08)
    k.add(V[-n:] + [(x + sx * w, h * 1.03, z + sz * d)], [(i, (i + 1) % n, n) for i in range(n)], BA3, jit=.06)
def felswand(k, P, s=1.):
    """Reihe von Felsbrocken: P = [(x, z, Breite, Höhe, Tiefe), …]"""
    for x, z, w, h, d in P:                                            # bleibt auf dem Bauplatz
        L = 2.9 if max(abs(x), abs(z)) > 1.5 else 1.4; w, d = w * s, d * s; x = max(-L + w * 1.06, min(L - w * 1.06, x)); z = max(-L + d * 1.06, min(L - d * 1.06, z)); massiv(k, x, z, w, h * s, d)
def steine(k, P): [k.rock(mix(BA3, GND, k.R(0, .4)), (x, 0, z), (r, r * .7, r), 7) for x, z, r in P]
# ====================================================================== Dach aus Drachenschuppen
def dach(k, p, w, d, h, ry=0, over=.2, rows=5, band=(2,), kopf=(), kopfs=1., cols=None, C=(DS, DS2, DS3), giebel=EI, stachel=True, zier=True, pw=1.32, brett=EID):
    """Steiles Satteldach, First längs x, Flächen nach innen geschwungen wie ein Drachenrücken, Reihen spitzer Schuppen (band = Reihen in Spielerfarbe). p = Mitte auf Wandhöhe.
    kopf = Enden (1 = +x, −1 = −x) mit Drachenkopf; giebel = Farbe der Giebelwand; zier = Schuppenschild in Spielerfarbe im Giebel"""
    W, D = w / 2 + over, d / 2 + over; f = lambda t: (D * (1 - t) ** pw, h * t - over * .3 * (1 - t)); n = cols or max(3, round(2 * W / .3))
    with k.at(p, ry):
        for q in (1, -1):
            for j in range(rows):
                t0, t1 = j / rows, (j + 1) / rows; (z0, y0), (z1, y1) = f(t0), f(t1); l = math.hypot(z1 - z0, y1 - y0); nz, ny = (y1 - y0) / l, -(z1 - z0) / l; g = lambda u, o: (z0 + (z1 - z0) * u + nz * o, y0 + (y1 - y0) * u + ny * o)
                b = 2 * W / n; X = [-W + i * b for i in range(n + 1)] if j % 2 == 0 else [-W] + [-W + (i + .5) * b for i in range(n)] + [W]; T_ = j in band; (za, ya), (zb, yb), (zc, yc) = g(.26, .03), g(-.22, .035), g(1.24 if j < rows - 1 else 1., .004)
                for x0, x1 in zip(X, X[1:]): e = T if T_ else C[0] if (r_ := k.r.random()) < .5 else C[1] if r_ < .82 else C[2]; k.add([(x0, ya, q * za), ((x0 + x1) / 2, yb, q * zb), (x1, ya, q * za), (x1, yc, q * zc), (x0, yc, q * zc)], [(0, 1, 2, 3, 4)[::q]], e, mt(e), jit=.07)
                k.add([(-W, y0 - .02, q * (z0 - .02)), (W, y0 - .02, q * (z0 - .02)), (W, y1 - .02, q * (z1 - .02)), (-W, y1 - .02, q * (z1 - .02))], [(3, 2, 1, 0)[::q]], DSD, jit=.03)
        m = max(3, rows - 1); P = [f(i / m) for i in range(m + 1)]
        for e in (1, -1):
            if giebel is not None: G = [(e * w / 2, y - .015, z * .97) for z, y in P if y > -.02 or 1]; G = [(e * w / 2, max(-.02, y - .02), min(z, d / 2)) for z, y in P]; k.add(G + [(x, y, -z) for x, y, z in G[::-1][1:]], [tuple(range(2 * len(G) - 1))[::e]], giebel, jit=.03); [k.beam(EID, (e * (w / 2 + .012), .0, a * d * .26), (e * (w / 2 + .012), h * .56, a * d * .06), .06, .05, 0) for a in (1, -1)]; k.beam(EI2, (e * (w / 2 + .015), .015, -d / 2), (e * (w / 2 + .015), .015, d / 2), .09, .07, 0)
            for q in (1, -1):
                for (z0, y0), (z1, y1) in zip(P, P[1:]): k.beam(brett, (e * (W + .01), y0 + .005, q * z0), (e * (W + .01), y1 + .005, q * z1), .05, .11, 0)
            if zier and giebel is not None: schuppe50(k, (e * (w / 2 + .045), h * .33, 0), min(.2, d * .16), e * PI / 2)
        k.beam(brett, (-W - .03, h + .015, 0), (W + .03, h + .015, 0), .09, .09, 0)
        if stachel:
            a = W - (.22 if kopf else .05); m = max(2, round(2 * a / .3))
            for i in range(m + 1): x = -a + 2 * a * i / m; s = 1 + .35 * math.sin(PI * i / m); k.add([(x - .07, h + .04, 0), (x, h + .04, .028), (x + .07, h + .04, 0), (x, h + .04, -.028), (x - .07, h + .06 + .15 * s, 0)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], BEIN if i % 2 else KOHLE)
        for e in kopf: dkopf(k, (e * (W - .02), h + .02, 0), kopfs, e * PI / 2)
def schuppe50(k, p, s=.2, ry=0, c=T, rand=BRO, auge=True):
    """Schild in Form einer Drachenschuppe mit Drachenauge, Blick +z"""
    O = [(-.62, .8), (-1, .3), (-.82, -.35), (0, -1.05), (.82, -.35), (1, .3), (.62, .8), (0, .95)]
    with k.at(p, ry): n = 8; k.add([(x * s * 1.16, y * s * 1.16, -.01) for x, y in O], [tuple(range(n))], rand, jit=.03); k.add([(x * s, y * s, .0) for x, y in O] + [(0, 0, s * .28)], [(i, (i + 1) % n, n) for i in range(n)], c, mt(c), jit=.03); auge and k.add([(-s * .42, .0, s * .22), (0, -s * .3, s * .235), (s * .42, 0, s * .22), (0, s * .3, s * .235), (0, 0, s * .32)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], GLUT, 'g')
def dkopf(k, p, s=1., ry=0, c=EI2, horn=BEIN, glut=True):
    """Geschnitzter Drachenkopf am Giebel: Hals steigt aus dem First, offenes Maul, Hörner, Glutaugen. Blick +z"""
    with k.at(p, ry, s):
        co = lambda j, i: tint(c, .78) if i in (1, 2) else tint(c, 1.22) if i in (4, 5) else c
        wurm(k, [(-.05, -.16, .085, .1), (.06, .04, .08, .1), (.2, .12, .07, .085), (.31, .17, .065, .07)], co, 6, (False, False)); wurm(k, [(.33, .07, .06, .06), (.37, .17, .095, .085), (.345, .31, .07, .06), (.32, .47, .045, .035)], co, 6); wurm(k, [(.28, .17, .065, .03), (.23, .3, .05, .022), (.22, .42, .025, .015)], co, 6)
        for e in (1, -1):
            schlauch(k, [KOHLE, horn], [(e * .05, .42, .14), (e * .1, .5, .03), (e * .09, .58, -.1)], [.03, .022, 0], 4); glut and k.add([(e * .088, .385, .2), (e * .082, .36, .235), (e * .07, .39, .265)], [(0, 1, 2)[::e]], FLAM, 'g', jit=0); stange(k, BEIN, (e * .03, .305, .43), (e * .03, .25, .435), .012, 3, 0); bh(k, [(e * .07, .35, .1), (e * .17, .42, .0), (e * .13, .33, -.0)], T, 't', s=e)
        for i, (y, z) in enumerate(((.44, .12), (.34, .03), (.2, -.03))): zacke(k, (0, y, z), .08, .08, GLUT if i == 0 else KOHLE, .012)
def kegel(k, p, r, h, n=8, rows=4, band=(1,), over=.12, horn=True, pw=1.3):
    """Rundes Schuppendach mit Hornspitze"""
    with k.at(p):
        R = lambda t: (r + over) * (1 - t) ** pw + .02; Y = lambda t: h * t - over * .3 * (1 - t)
        for j in range(rows):
            a0, a1 = (R(j / rows), Y(j / rows)), (R((j + 1) / rows), Y((j + 1) / rows)); T_ = j in band; g = lambda u, o: (a0[0] + (a1[0] - a0[0]) * u + o, a0[1] + (a1[1] - a0[1]) * u + o * .4)
            for i in range(n):
                b0, bm, b1 = [(i + (j % 2) * .5 + q) / n * TAU for q in (0, .5, 1)]; (ra, ya), (rb, yb), (rc, yc) = g(.24, .02), g(-.2, .03), g(1.2 if j < rows - 1 else 1, .0); c = T if T_ else k.pick([DS, DS, DS2, DS3]); w = lambda a, r, y: (math.sin(a) * r, y, math.cos(a) * r); k.add([w(b0, ra, ya), w(bm, rb, yb), w(b1, ra, ya), w(b1, rc, yc), w(b0, rc, yc)], [(0, 1, 2, 3, 4)], c, mt(c), jit=.07)
        lat(k, [(R(0) * .5, .0), (R(0) * .97, Y(0) - .02)], DSD, n, cap=False); k.add([(math.sin(i / n * TAU) * R(0) * .97, Y(0) - .02, math.cos(i / n * TAU) * R(0) * .97) for i in range(n)], [tuple(range(n))[::-1]], DSD)
        horn and (lat(k, [(.05, h - .08), (.06, h + .0), (.03, h + .06)], BRO, 6, cap=False), schlauch(k, [KOHLE, BEIN], [(0, h, 0), (.03, h + .18, 0), (-.03, h + .4, 0)], [.045, .032, 0], 5))
# ====================================================================== Wände, Öffnungen, Kleinteile
def wand(k, p, w, h, d, ry=0, c=BA, n=None, pf=True, pc=EI2, sock=True, kopfband=True):
    """Mauer aus Basaltblöcken mit schweren Eichenpfosten an den Ecken und Rähm unter dem Dach"""
    with k.at(p, ry):
        bx(k, c, (0, 0, 0), (w, h, d), ohne=(0,)); sock and bx(k, BA2, (0, 0, 0), (w + .1, .12, d + .1)); n = n if n is not None else max(6, round((w + d) * h * 5))
        for _ in range(n):
            q, r, u = k.R(.17, .34), k.R(.1, .17), k.R(-.42, .42); col = k.pick([BA2, BA3, BA3, BA4, tint(BA, 1.12)]); y = k.R(.12, max(.13, h - r - .1)); s = k.pick([-1, 1, 1])
            if k.r.random() < w / (w + d): bx(k, col, (u * (w - q), y, s * (d / 2 + .008)), (q, r, .03), ohne=(3 if s > 0 else 2,))
            else: bx(k, col, (s * (w / 2 + .008), y, u * (d - q)), (.03, r, q), ohne=(5 if s > 0 else 4,))
        if pf: [bx(k, pc, (e * (w / 2), 0, g * (d / 2)), (.13, h, .13)) for e in (1, -1) for g in (1, -1)]
        if kopfband: [bx(k, pc, (0, h - .09, g * d / 2), (w + .16, .1, .12), ohne=()) for g in (1, -1)]; [bx(k, pc, (e * w / 2, h - .085, 0), (.12, .09, d + .14), ohne=()) for e in (1, -1)]
def tuer(k, p, w=.34, h=.6, ry=0, c=EI, rahmen=EID, band=BRO, stufe=True):
    """Bohlentür mit Spitzbogen, Bronzebändern wie Krallen und schwerem Rahmen"""
    b = lambda q, r, z: [(-w * q / 2, 0, z), (w * q / 2, 0, z), (w * q / 2, h * .66 * r, z), (w * q * .3, h * .88 * r, z), (0, h * r, z), (-w * q * .3, h * .88 * r, z), (-w * q / 2, h * .66 * r, z)]
    with k.at(p, ry):
        k.add(b(1.32, 1.12, .02) + b(1.32, 1.12, -.02), [tuple(range(7))] + [(i, 7 + i, 7 + (i + 1) % 7, (i + 1) % 7) for i in range(7)], rahmen, jit=.03); k.add(b(1, 1, .026), [tuple(range(7))], c, mt(c), jit=.02); [qd(k, tint(c, .66) if c != T else EID, (x, .02, .029), (.012, h * .74)) for x in (-w * .17, w * .17)]
        for y in (h * .2, h * .52): k.add([(-w * .48, y, .031), (w * .1, y + .012, .031), (w * .36, y + .035, .031), (w * .1, y + .045, .031), (-w * .48, y + .05, .031)], [(0, 1, 2, 3, 4)], band, jit=0)
        perle(k, BEIN, (w * .33, h * .42, .04), .022); stufe and bx(k, BA3, (0, 0, .1), (w + .2, .05, .18))
def fen(k, p, w=.2, h=.32, ry=0, laden=T, glut=False):
    """Spitzbogenfenster mit Eichenrahmen, Läden in Spielerfarbe"""
    b = lambda q, z: [(-w * q / 2, -.02 * (q > 1), z), (w * q / 2, -.02 * (q > 1), z), (w * q / 2, h * (.62 + .05 * (q > 1)), z), (0, h * (1.12 if q > 1 else 1), z), (-w * q / 2, h * (.62 + .05 * (q > 1)), z)]
    with k.at(p, ry):
        k.add(b(1.42, .01), [(0, 1, 2, 3, 4)], EIH, jit=.02); k.add(b(1, .016), [(0, 1, 2, 3, 4)], EMBER if glut else DU, 'g' if glut else 'v', jit=0); qd(k, EID, (0, 0, .02), (.02, h * .95)); qd(k, EID, (0, h * .45, .021), (w, .02)); bx(k, EI2, (0, -.06, .03), (w * 1.6, .035, .07), ohne=(3,))
        if laden is not None:
            for q in (1, -1): bx(k, laden, (q * w * 1.0, -.01, .014), (w * .5, h * .72, .025), ohne=(0, 3)); qd(k, BEIN, (q * w * 1.0, h * .3, .029), (w * .36, .02))
def glutschale(k, p, s=1., h=.42, fire=False):
    """Glutschale aus Basalt auf drei Krallen, Flammen"""
    with k.at(p, 0, s):
        for i in range(3): a = i * TAU / 3 + .5; schlauch(k, KOHLE, [(math.sin(a) * .15, 0, math.cos(a) * .15), (math.sin(a) * .1, h * .5, math.cos(a) * .1), (math.sin(a) * .17, h, math.cos(a) * .17)], [.028, .032, .022], 4)
        lat(k, [(.06, h - .1), (.17, h - .02), (.2, h + .06), (.15, h + .05)], [BA4, BA3, BA2], 8, cap=EMBER, jit=.06); [k.cone(c, (x, h + .03, z), r, l, 4, (z * 1.5, 0, -x * 1.5), m='g') for c, x, z, r, l in ((EMBER, .05, .02, .075, .22), (0xffb04a, -.03, .03, .065, .28), (0xff8a30, .0, -.06, .065, .19))]; fire and k.mark('fire', (0, h + .1, 0))
def schwingenfahne(k, p, h=1.6, s=1., ry=0, c=T):
    """Feldzeichen: Fahne in Form einer Drachenschwinge an gespreizten Rippen"""
    x, y, z = p; ry = PI if x > 1. and not ry else ry
    with k.at(p, ry):
        k.rod(EID, (0, 0, 0), (0, h, 0), .03, 5, .8); schlauch(k, [KOHLE, BEIN], [(0, h - .02, 0), (.03, h + .1, 0), (-.03, h + .22, 0)], [.032, .024, 0], 4); w = (.02, h - .06, 0); F = [(.62 * s, h - .02, .04), (.7 * s, h - .3 * s, .07), (.52 * s, h - .56 * s, .05), (.2 * s, h - .68 * s, .02)]; R = (.0, h - .5 * s, 0)
        for i, (a, b) in enumerate(zip(F, F[1:] + [R])): m = L3(L3(a, b, .5), w, .2); two(k, [w, a, m, b], [(0, 1, 2, 3)], tint(c, .92) if i % 2 else c, mt(c))
        [stange(k, EID, w, L3(w, f, 1.05), .017, 4, .3) for f in F]
        for e in (1, -1): k.add([(.33 * s - .05, h - .27 * s, .045 + e * .02), (.33 * s, h - .34 * s, .045 + e * .02), (.33 * s + .05, h - .27 * s, .045 + e * .02), (.33 * s, h - .2 * s, .045 + e * .02)], [(0, 1, 2, 3)[::e]], GLUT, 'g', jit=0)
def behang(k, p, w=.34, h=.8, ry=0, c=T):
    """Behang mit Schuppensaum und Drachenauge; p = Mitte oben, Blick +z"""
    with k.at(p, ry):
        k.rod(BRO, (-w / 2 - .05, 0, .03), (w / 2 + .05, 0, .03), .02, 4); z = .035; k.add([(-w / 2, 0, z), (w / 2, 0, z), (w / 2, -h * .8, z + .025), (w * .25, -h, z + .03), (0, -h * .84, z + .025), (-w * .25, -h, z + .03), (-w / 2, -h * .8, z + .025)], [(0, 6, 5, 4), (0, 4, 1), (1, 4, 3, 2)], c, mt(c), jit=.02); k.add([(-w / 2, -.05, z + .005), (w / 2, -.05, z + .005), (w / 2, -.1, z + .007), (-w / 2, -.1, z + .007)], [(0, 3, 2, 1)], BRO); k.add([(-w * .24, -h * .4, z + .02), (0, -h * .52, z + .024), (w * .24, -h * .4, z + .02), (0, -h * .28, z + .018)], [(0, 1, 2, 3)], GLUT, 'g', jit=0)
def hoerner(k, p, r, n=4, h=.4, ph=PI / 4, s=1.):
    """Kranz gebogener Hornspitzen um einen Turm"""
    with k.at(p):
        for i in range(n): a = ph + i / n * TAU; u = lambda q, y: (math.sin(a) * q, y, math.cos(a) * q); schlauch(k, [KOHLE, KOHLE, BEIN], [u(r * .92, -.12), u(r * 1.22, h * .16), u(r * 1.2, h * .6), u(r * .92, h * 1.1)], [.07 * s, .062 * s, .042 * s, 0], 5)
def turm(k, p, r=.5, h=1.7, n=8, spitz=0., band=(1,), horn=.45, tuch=True, fenster=True, ph=PI / 8, rows=4):
    """Basaltturm mit leichtem Anzug, Balkenkranz, Brüstung aus spitzen Zinnen und Hornspitzen; spitz = Höhe des Schuppendachs (0 = offene Plattform)"""
    with k.at(p):
        m = max(3, round(h / .34)); R = lambda t: r * (1.18 - .2 * t)
        Z = [q for j in range(m) for q in ((R(j / m) * (1.02 if j % 2 else 1), h * j / m), (R((j + 1) / m) * (1.02 if j % 2 else 1), h * (j + 1) / m - .001))]; lat(k, Z, [(BA, BA2)[(j // 2) % 2] for j in range(len(Z) - 1)], n, ph=ph, cap=False, jit=.09)
        for _ in range(round(h * n * .7)): i, y = k.r.randrange(n), k.R(.1, h - .3); a = ph + (i + .5) / n * TAU; q = R(y / h) * math.cos(PI / n) + .008; mit(k, (math.sin(a) * q, y, math.cos(a) * q), a, lambda: bx(k, k.pick([BA3, BA4, BA2]), (k.R(-.12, .12) * r, 0, 0), (r * k.R(.3, .45), .12, .03), ohne=(3,)))
        q = r * 1.16; lat(k, [(r * .98, h - .12), (q, h - .02), (q, h + .05)], [EID, EI2], n, ph=ph, cap=EI); [(lambda a: k.add([(math.sin(a + b) * q * f, y, math.cos(a + b) * q * f) for f in (1., .86) for b, y in ((-.36 * 8 / n, h + .05), (.36 * 8 / n, h + .05), (.3 * 8 / n, h + .2), (0, h + .32), (-.3 * 8 / n, h + .2))], [(0, 1, 2, 3, 4), (9, 8, 7, 6, 5), (1, 6, 7, 2), (2, 7, 8, 3), (3, 8, 9, 4), (4, 9, 5, 0)], (BA, BA3)[i % 2]))(ph + (i + .5) / n * TAU) for i in range(n)]
        horn and hoerner(k, (0, h, 0), q, 4, horn, ph + (PI / n if n == 8 else 0) * 0 + PI / 8 * (n == 8))
        if spitz: [k.rod(EID, (math.sin(a) * r * .74, h, math.cos(a) * r * .74), (math.sin(a) * r * .74, h + .62, math.cos(a) * r * .74), .035, 4) for a in (PI / 4, 3 * PI / 4, 5 * PI / 4, 7 * PI / 4)]; kegel(k, (0, h + .6, 0), r * .92, spitz, n, rows, band)
        if tuch: behang(k, (0, h - .14, r * 1.0), r * .62, h * .5)
        if fenster: [fen(k, (math.sin(a) * R(.6) * .95, h * .5, math.cos(a) * R(.6) * .95), .11, .26, a, None) for a in ((PI / 2, -PI / 2, PI) if tuch else (0, PI / 2, -PI / 2, PI))]
def ei(k, p, s=1., c=DS3, flecken=T, rz=0.):
    """Drachenei mit Schuppenflecken"""
    with k.at(p, k.R(0, 6), s, 0, rz):
        P = [(.0, 0), (.095, .05), (.13, .14), (.105, .25), (.05, .32), (0, .345)]; lat(k, P, [tint(c, .85), c, tint(c, 1.1), tint(c, 1.2), tint(c, 1.25)], 8, cap=False)
        for i in range(7): a, y = i * 2.4, .08 + .19 * ((i * .38) % 1); r = .128 - abs(y - .14) * .28; u = lambda b, v: (math.sin(a + b) * (r + .006), y + v, math.cos(a + b) * (r + .006)); k.add([u(-.2, 0), u(0, -.035), u(.2, 0), u(0, .045)], [(0, 1, 2, 3)], flecken, mt(flecken), jit=.03)
def nest(k, p, r=.5, eier=((0, 0, 1.),), n=30, h=.2):
    """Nest aus dicken Ästen, mit Fell und Stroh ausgelegt"""
    with k.at(p):
        lat(k, [(r * .9, 0), (r * 1.02, h * .45), (r * .9, h), (r * .62, h * .55), (r * .3, h * .35)], [EID, EI2, 0x8f6e46, 0xb8975e], 10, cap=0xc9ab6c, jit=.14)
        for i in range(n): a = i * 2.39996; b = a + k.R(.5, .95) * k.pick([1, -1]); y0, y1 = k.R(.02, h * .8), k.R(h * .3, h * 1.25); q0, q1 = r * k.R(.88, 1.04), r * k.R(.95, 1.18); k.rod(k.pick([EI, EI2, EID, 0x9a7a54]), (math.sin(a) * q0, y0, math.cos(a) * q0), (math.sin(b) * q1, y1, math.cos(b) * q1), k.R(.018, .032), 4, .6)
        [ei(k, (x, h * .35, z), s, (DS3, 0x4f5a6a, 0xc9a24a)[i % 3], (T, BRO, DS)[i % 3], k.R(-.2, .2)) for i, (x, z, s) in enumerate(eier)]
def fisch(k, p, s=1., ry=0, rx=0): 
    with k.at(p, ry, s, rx): k.add([(0, 0, .16), (.035, 0, .04), (0, .05, .03), (-.035, 0, .04), (0, -.04, .03), (0, 0, -.1), (0, .06, -.17), (0, -.05, -.17)], [(0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 1), (5, 2, 1), (5, 3, 2), (5, 4, 3), (5, 1, 4), (5, 6, 7), (5, 7, 6)], 0x93aab8)
def futtertrog(k, p, ry=0, l=.95, s=1.):
    """Trog aus einem halben Stamm auf Krallenfüßen, voll Fisch"""
    with k.at(p, ry, s): k.add([(e * l / 2, y, z) for e in (1, -1) for y, z in ((.3, .17), (.12, .13), (.06, 0), (.12, -.13), (.3, -.17))], [(0, 1, 2, 3, 4)[::-1], (5, 6, 7, 8, 9), (0, 5, 6, 1)[::-1], (1, 6, 7, 2)[::-1], (2, 7, 8, 3)[::-1], (3, 8, 9, 4)[::-1]], EI); k.add([(e * l / 2 * .96, .23, z) for e in (1, -1) for z in (.14, -.14)], [(0, 1, 3, 2)], 0x54646e); [bx(k, EID, (e * l * .32, 0, 0), (.08, .14, .3)) for e in (1, -1)]; [bx(k, BRO, (e * l * .5, .05, 0), (.03, .28, .37), ohne=()) for e in (1, -1)]; [fisch(k, (-l * .36 + i * l * .18, .27 + .02 * (i % 2), k.R(-.05, .05)), .95, k.R(0, 6)) for i in range(5)]
def lt50(k, p, ry=0, c=T, art='haube', s=1.):
    """Zierfigur: haube = Drachenhaube mit Hörnern · kahl = offenes Haar · wache = mit Speer und Umhang · frau = Zopf und Schürze · schmied"""
    with k.at(p, ry, s):
        leute(k, (0, 0, 0), 0, c, H50); k.cyl(LED2_, (0, .17, 0), .094, .03, 6); lat(k, [(.1, .27), (.06, .345)], (SCHU, LED, SCHU2)[k.r.randrange(3)] if c == T else T, 6, cap=False, m=None if c == T else 't')
        if art in ('haube', 'wache'): lat(k, [(.066, .4), (.064, .44), (.035, .475), (0, .48)], SCHU2 if art == 'haube' else BRO, 6, (0, 0, -.006), cap=False); [schlauch(k, [KOHLE, BEIN], [(e * .045, .45, -.01), (e * .075, .49, -.05), (e * .065, .52, -.11)], [.017, .012, 0], 3) for e in (1, -1)]; k.cone(GLUT, (0, .47, -.02), .014, .05, 3)
        else: k.ball((0x241b1a, 0x7a3420, 0x9a928a)[k.r.randrange(3)], (0, .415, -.018), (.06, .055, .055), 0)
        if art == 'frau': k.rod(0x7a3420, (0, .41, -.06), (0, .22, -.08), .02, 4, .5); bx(k, BEIN, (0, .06, .078), (.08, .15, .012), ohne=())
        if art == 'schmied': bx(k, LED2_, (0, .05, .078), (.11, .2, .014), ohne=())
        if art == 'wache': two(k, [(-.07, .34, -.05), (.07, .34, -.05), (.11, .06, -.11), (0, .1, -.12), (-.11, .06, -.11)], [(0, 1, 2, 3, 4)], T, 't'); k.rod(EID, (.13, 0, .03), (.13, .72, .03), .013, 4); k.cone(0xb3bac2, (.13, .72, .03), .026, .14, 4); [stange(k, BEIN, (.13, .7, .03), (.13 + e * .05, .78, .03), .012, 3, 0) for e in (1, -1)]
def pony(k, p, ry=0, c=0x7a5a40, s=.95, cloth=True): nag(k, p, ry, c, s, cloth, 0x2e221c, 'pony')
def zaun50(k, a, b, h=.36):
    """Koppelzaun aus krummen Ästen, Pfosten mit Hornspitzen"""
    L = math.dist(a, b); n = max(1, round(L / .55))
    for i in range(n + 1): f = i / n; x, z = a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f; k.rod(EID, (x, 0, z), (x, h, z), .035, 5); k.cone(BEIN if i % 2 == 0 else EIH, (x, h, z), .032, .11, 4)
    for y in (h * .45, h * .85): [k.rod(EI, (a[0] + (b[0] - a[0]) * i / n, y + k.R(-.02, .02), a[1] + (b[1] - a[1]) * i / n), (a[0] + (b[0] - a[0]) * (i + 1) / n, y + k.R(-.02, .02), a[1] + (b[1] - a[1]) * (i + 1) / n), .022, 4) for i in range(n)]
def mauer50(k, a, b, h=.42, w=.2):
    """Niedrige Mauer aus Basaltblöcken mit gezackter Krone"""
    L = math.dist(a, b); n = max(1, round(L / .3)); ry = math.atan2(-(b[1] - a[1]), b[0] - a[0])
    for i in range(n): f = (i + .5) / n; q = h * k.R(.82, 1.1); e = L / n / 2; V = [(x, y, z) for z in (w / 2, -w / 2) for x, y in ((-e, 0), (e, 0), (e, q * .78), (0, q), (-e, q * .7))]; mit(k, (a[0] + (b[0] - a[0]) * f, 0, a[1] + (b[1] - a[1]) * f), ry, lambda: k.add(V, [(0, 1, 2, 3, 4), (9, 8, 7, 6, 5), (1, 6, 7, 2), (2, 7, 8, 3), (3, 8, 9, 4), (4, 9, 5, 0)], (BA, BA2, BA3)[(i * 7 + round(a[0] * 3)) % 3], jit=.08))
def kiefer(k, p, s=1.):
    """Krumme Bergkiefer"""
    with k.at(p, k.R(0, 6), s): k.tube(0x6a4c38, [(0, -.03, 0), (.05, .4, 0), (-.02, .85, .02), (.03, 1.25, 0)], [.075, .06, .045, .02], 5); [k.cone(mix(0x3f5f3c, 0x5a7a46, k.R()), (x, y, z), r, h_, 7, (k.R(-.1, .1), 0, k.R(-.1, .1))) for x, y, z, r, h_ in ((.04, .5, .0, .36, .4), (-.03, .8, .02, .29, .4), (.02, 1.1, 0, .2, .42))]
def haus(k, p, w, h, d, ry=0, dh=.9, tueren=(0,), fenster=(), hint=(), seit=(), over=.17, rows=5, band=(2,), kopf=(1,), kopfs=.9, tc=EI, front='trauf', rauch=None, laden=T, giebel=EI, n=None, cols=None, tw=.34, th=.6):
    """Haus aus Basalt und Eiche. front: 'giebel' = Giebel schaut nach +z (w = Breite der Front), 'trauf' = Traufe vorn. seit = Fenster an beiden Seiten (Lage z)"""
    with k.at(p, ry):
        wand(k, (0, 0, 0), w, h, d, n=n)
        for x in tueren: tuer(k, (x, 0, d / 2 + .02), tw, min(th, h * .82), 0, tc)
        for x in fenster: fen(k, (x, h * .34, d / 2 + .024), .18, min(.32, h * .4), 0, laden)
        for x in hint: fen(k, (x, h * .34, -d / 2 - .024), .17, min(.3, h * .4), PI, laden)
        for z in seit: [fen(k, (e * (w / 2 + .024), h * .34, z), .17, min(.3, h * .4), e * PI / 2, laden) for e in (1, -1)]
        if front == 'giebel': dach(k, (0, h, 0), d, w, dh, -PI / 2, over, rows, band, kopf, kopfs, giebel=giebel, cols=cols)
        else: dach(k, (0, h, 0), w, d, dh, 0, over, rows, band, kopf, kopfs, giebel=giebel, cols=cols)
        if rauch is not None: x, z = rauch; y = h + dh * .95; bx(k, BA2, (x, h, z), (.24, y - h, .24)); bx(k, BA4, (x, y, z), (.3, .07, .3), ohne=()); qz(k, DU, (x, y + .071, z), (.15, .15)); [k.cone(BEIN, (x + a * .12, y + .06, z + b * .12), .025, .1, 4) for a in (1, -1) for b in (1, -1)]; k.mark('smoke', (x, y + .15, z))
def lavarinne(k, P, w=.16):
    """Schmale Glutrinne zwischen Basaltkanten durch die Punkte P (x, z)"""
    for (a, b), (c, d) in zip(P, P[1:]): L = math.hypot(c - a, d - b); mit(k, ((a + c) / 2, 0, (b + d) / 2), math.atan2(-(d - b), c - a), lambda: (bx(k, EMBER, (0, .03, 0), (L, .04, w), m='g', ohne=(0, 2, 3)), [bx(k, BA4, (0, 0, e * (w / 2 + .04)), (L + .1, .1, .08)) for e in (1, -1)]))
# ====================================================================== Haupthallen
def hall_0_50(k):                                                       # Lager: Schuppenhalle, die halb in einem Basaltfelsen steckt, Glutschalen, Schlafhöhle, Fischtrog
    bod(k, 5.85, 5.85, GND); sand(k, (0, 0, 1.2), 1.7, 2.6, 0x9a8a66)
    felswand(k, ((-1.55, -2.05, 1.1, 1.5, .8), (.2, -2.3, 1.3, 1.9, .55), (1.75, -1.95, 1.0, 1.35, .85), (-2.45, -1.2, .45, .75, .65), (2.5, -1.15, .4, .6, .55))); saeulen(k, (-1.55, 0, -1.35), (1.15, .9, .75, 1.0, .7, 1.45, 1.3), .19); saeulen(k, (1.7, 0, -1.3), (.95, .75, .6, .8, 1.15, 1.35, 1.2), .19)
    haus(k, (0, 0, -.95), 2.0, .8, 2.3, 0, 1.45, (0,), (-.68, .68), (), (), .24, 7, (2, 3), (1,), 1.5, T, 'giebel', (.45, -.75), tw=.46, th=.66); [k.beam(EI2, (q * 1.42, 0, .22), (q * .98, .82, .22), .11, .11, 0) for q in (1, -1)]
    for q in (1, -1): glutschale(k, (q * .82, 0, .75), 1.05, fire=q > 0); schwingenfahne(k, (q * 1.0, 0, 2.55), 1.65, .95, PI if q < 0 else 0)
    haus(k, (-2.0, 0, .55), 1.1, .5, 1.05, .5, .8, (0,), (), (), (), .14, 4, (1,), (1,), .7, EI, 'giebel', cols=4); futtertrog(k, (1.95, 0, .45), -.35, 1.1); [k.rod(EID, (1.5 + i * .85, 0, 1.5), (1.5 + i * .85, .8, 1.5), .04, 5) for i in (0, 1)]; k.rod(EI, (1.4, .76, 1.5), (2.45, .76, 1.5), .03, 5); [fisch(k, (1.65 + i * .18, .62, 1.5), 1., 0, PI / 2) for i in range(4)]
    mauer50(k, (-2.7, 2.65), (-1.35, 2.7)); mauer50(k, (1.35, 2.7), (2.7, 2.65)); mauer50(k, (-2.72, 2.5), (-2.72, 1.4)); mauer50(k, (2.72, 2.5), (2.72, 2.0)); steine(k, ((-1.0, 2.1, .12), (2.3, -.2, .14), (-2.4, 1.6, .1)))
    lt50(k, (-.4, 0, 1.35), 1.1); lt50(k, (.45, 0, 1.6), -1.3, SCHU, 'kahl'); lt50(k, (1.5, 0, .9), .9, T, 'frau'); lt50(k, (.62, 0, .3), 0, T, 'wache'); stp(k, (-1.75, 0, 1.75), 3, 4, .8, .075, .2, EI2, EIH); k.mark('spots', (0, 0, 2.2), PI)
def hall_1_50(k):                                                       # Dorf: hohe Drachenhalle mit Querflügel im Fels, runder Glutturm, Schmiede, Hof aus Basaltplatten
    bod(k, 5.85, 5.85, GND); pfl(k, (0, 0, 1.45), 2.4, 2.2, 0x807b7c, 0x6c676c, .42)
    felswand(k, ((-2.1, -2.1, .85, 1.7, .75), (-.6, -2.45, 1.1, 2.1, .42), (1.0, -2.4, 1.0, 1.7, .48), (2.35, -2.0, .55, 1.0, .8))); saeulen(k, (-2.3, 0, -1.15), (1.5, 1.2, .9, 1.1, .75, 1.75, 1.6), .19); saeulen(k, (2.35, 0, -.95), (.7, .5, .4, .55, .45, 1.0, .8), .18)
    haus(k, (0, 0, -1.25), 3.5, .85, 1.45, 0, 1.05, (), (-1.35, 1.35), (-1.1, 0, 1.1), (0,), .2, 5, (2,), (1, -1), 1.05); haus(k, (0, 0, -.85), 1.75, 1.15, 2.1, 0, 1.5, (0,), (-.6, .6), (), (), .24, 8, (2, 3), (1,), 1.6, T, 'giebel', tw=.5, th=.78)
    [k.beam(EI2, (q * 1.28, 0, .28), (q * .87, 1.1, .28), .12, .12, 0) for q in (1, -1)];
    turm(k, (2.05, 0, .35), .5, 1.75, 8, .85, (1,), .4); haus(k, (-2.0, 0, .55), 1.25, .62, 1.2, PI / 2 * 0, .8, (.22,), (-.33,), (0,), (0,), .16, 4, (1,), (1,), .8, EI, 'giebel', (.35, -.3))
    for q in (1, -1): glutschale(k, (q * .85, 0, .75), 1.1, fire=q > 0); mauer50(k, (q * 2.75, 2.7), (q * .95, 2.72), .45); mauer50(k, (q * 2.75, 2.6), (q * 2.75, 1.4), .45); schwingenfahne(k, (q * .95, 0, 2.6), 1.8, 1., PI if q < 0 else 0)
    bx(k, EID, (-1.75, 0, 1.75), (.26, .2, .26)); bx(k, 0x4a4d54, (-1.75, .2, 1.75), (.34, .12, .16), ohne=()); lt50(k, (-1.75, 0, 2.08), PI, SCHU, 'schmied'); [bar(k, (x, 0, z), .95, EI) for x, z in ((1.5, 1.9), (1.75, 2.05), (1.62, 1.68))]; kiefer(k, (-2.55, 0, 1.75), .8); pony(k, (2.1, 0, 1.6), -2.2); lt50(k, (.45, 0, 1.35), -.8); lt50(k, (-.35, 0, 1.75), 1.2, LED, 'frau'); lt50(k, (.55, 0, .45), 0, T, 'wache'); lt50(k, (-.55, 0, .45), 0, T, 'wache'); k.mark('spots', (0, 0, 2.3), PI)
def schaedel(k, p, s=1., ry=0):
    """Gewaltiger Drachenschädel als Torbogenschmuck: Bein, lange Hörner, Glut in den Augenhöhlen"""
    with k.at(p, ry, s):
        co = lambda j, i: tint(BEIN, (1, .9)[(i + j) % 2]); wurm(k, [(.1, -.15, .2, .17), (.13, .02, .27, .21), (.06, .26, .19, .14), (.0, .5, .13, .09), (-.03, .62, .08, .05)], co, 8)
        for e in (1, -1): schlauch(k, [tint(BEIN, .7), tint(BEIN, .85), BEIN], [(e * .2, .22, -.02), (e * .42, .4, -.1), (e * .56, .7, -.08), (e * .5, 1.0, .08)], [.085, .07, .045, 0], 6); k.add([(e * .2, .19, .15), (e * .235, .09, .14), (e * .185, .06, .26), (e * .165, .15, .27)], [(0, 1, 2, 3)[::e]], DU, jit=0); k.ball(FLAM, (e * .19, .125, .205), .035, 0, m='g'); [stange(k, BEIN, (e * (.13 - .02 * i), -.06, .3 + .1 * i), (e * (.13 - .02 * i), -.2, .31 + .1 * i), .024, 4, 0) for i in range(3)]; k.add([(e * .05, .07, .56), (e * .07, .03, .56), (e * .055, .03, .6)], [(0, 1, 2)[::e]], DU, jit=0)
def hall_2_50(k):                                                       # Stadt: Bergfeste der Drachenherren: dreifacher Schuppengiebel aus der Felswand, Drachenschädel über dem Tor, zwei Hornspitzentürme, Glutrinnen
    bod(k, 5.9, 5.9, GND); pfl(k, (0, 0, 1.75), 3.0, 2.1, 0x807b7c, 0x6c676c, .42)
    felswand(k, ((-2.3, -2.2, .65, 2.3, .72), (-1.1, -2.5, .85, 2.9, .4), (.35, -2.55, 1.0, 3.3, .36), (1.6, -2.45, .8, 2.6, .45), (2.45, -2.1, .5, 1.9, .75))); saeulen(k, (-2.3, 0, -1.35), (1.9, 1.6, 1.2, 1.4, 1.1, 2.3, 2.1), .19); saeulen(k, (2.3, 0, -1.35), (1.7, 1.35, 1.1, 1.3, 1.5, 2.2, 2.0), .19)
    bx(k, BA2, (0, 0, -.75), (3.9, .22, 2.9)); stu(k, (0, 0, .7), 1.35, 2, .18, .11, BA3)
    with k.at((0, .22, 0)):
        haus(k, (0, 0, -1.25), 3.7, 1.15, 1.5, 0, 1.25, (), (-1.5, 1.5), (-1.2, -.4, .4, 1.2), (0,), .2, 6, (2,), (1, -1), 1.25)
        for q in (1, -1): haus(k, (q * 1.22, 0, -.65), 1.1, 1.25, 1.75, 0, 1.25, (), (0,), (), (), .16, 6, (2,), (1,), 1.1, EI, 'giebel')
        haus(k, (0, 0, -.6), 1.75, 1.75, 2.3, 0, 1.75, (), (-.62, .62), (), (.75,), .24, 9, (3, 4), (1,), 1.8, T, 'giebel', n=26)
        tuer(k, (0, 0, .57), .72, 1.0, 0, T); schaedel(k, (0, 1.32, .62), .82)
    for q in (1, -1):
        turm(k, (q * 2.25, 0, .7), .52, 2.35, 8, .95, (1, 2), .5); glutschale(k, (q * .98, 0, 1.25), 1.25, fire=q > 0); lavarinne(k, ((q * 1.62, .95), (q * 1.62, 2.45))); mauer50(k, (q * 2.8, 2.72), (q * 1.05, 2.75), .52, .24); schwingenfahne(k, (q * 1.0, 0, 2.7), 2.0, 1.1, PI if q < 0 else 0); mauer50(k, (q * 2.78, 2.6), (q * 2.78, 1.5), .5)
    lt50(k, (.4, 0, 1.7), -.6); lt50(k, (-.4, 0, 1.95), .8, LED, 'frau'); lt50(k, (.62, .22, .82), 0, T, 'wache'); lt50(k, (-.62, .22, .82), 0, T, 'wache'); futtertrog(k, (2.25, 0, 2.0), 0, .9, .9); ballen(k, (-2.2, 0, 1.9)); bar(k, (-2.45, 0, 2.2), 1., EI); bar(k, (-2.15, 0, 2.3), .9, EI); k.mark('spots', (.0, 0, 2.75), PI)
# ====================================================================== Wohnhäuser
def rueckfels(k, P, hs=None, x=0, z=0, r=.13): felswand(k, P); hs and saeulen(k, (x, 0, z), hs, r)
def fhome_50_0(k):                                                      # a: kleine Schuppenhütte am Fels
    bod(k, 2.85, 2.85, GND); rueckfels(k, ((-.55, -1.05, .6, .75, .32), (.5, -1.1, .6, .55, .28)), (.7, .5, .4, .55, .8, .9, .6), .95, -.7); haus(k, (-.1, 0, -.4), 1.3, .58, 1.1, 0, .92, (0,), (-.42, .42), (), (0,), .15, 5, (2,), (1,), .85, EI, 'giebel', (.3, -.25)); glutschale(k, (.95, 0, .45), .75); lt50(k, (.35, 0, .75), .3, T, 'frau'); schwingenfahne(k, (-1.15, 0, .75), 1.2, .7); mauer50(k, (.35, 1.25), (1.3, 1.25), .28, .15); steine(k, ((-.6, 1.1, .1), (-.75, .95, .07)))
def fhome_50_0_b(k):                                                    # b: Höhlenwohnung: Fels mit gezimmerter Front und Schuppenvordach
    bod(k, 2.85, 2.85, GND); felswand(k, ((-.1, -.72, .92, 1.15, .6), (-.95, -.55, .42, .7, .55), (.85, -.6, .45, .85, .55))); saeulen(k, (.95, 0, -.05), (.5, .35, .25, .4, .65, .75, .6), .13)
    with k.at((-.1, 0, -.28)): wand(k, (0, 0, 0), 1.25, .72, .8, n=8); tuer(k, (0, 0, .42), .34, .58, 0, T); [fen(k, (q * .42, .26, .424), .15, .26, 0, None, q > 0) for q in (1, -1)]; dach(k, (0, .72, .12), .75, 1.3, .7, -PI / 2, .14, 4, (1,), (1,), .8, 3)
    bx(k, BA2, (-.45, .95, -.75), (.2, .75, .2)); bx(k, BA4, (-.45, 1.7, -.75), (.26, .06, .26), ohne=()); k.mark('smoke', (-.45, 1.85, -.75)); k.rod(EID, (-1.15, 0, .75), (-1.15, .7, .75), .03, 5); k.rod(EID, (-.45, 0, .95), (-.45, .7, .95), .03, 5); k.rod(EI, (-1.2, .68, .73), (-.4, .68, .97), .025, 4); [fisch(k, (-1.0 + i * .17, .56, .8 + i * .055), .85, .3, PI / 2) for i in range(3)]; lt50(k, (.45, 0, .8), -.3); schwingenfahne(k, (1.2, 0, .85), 1.15, .7)
def fhome_50_0_c(k):                                                    # c: Rundhütte des Eiersammlers mit kleinem Nest auf dem Felsen
    bod(k, 2.85, 2.85, GND); lat(k, [(.72, 0), (.68, .3), (.62, .62)], [BA2, BA], 9, (-.4, 0, -.3), cap=False, jit=.1); lat(k, [(.66, .52), (.66, .62)], EI2, 9, (-.4, 0, -.3), cap=False); kegel(k, (-.4, .62, -.3), .66, 1.0, 9, 5, (2,), .16); tuer(k, (-.4, 0, .4), .32, .52); fen(k, (.24, .2, -.12), .14, .24, 1.25, None); fen(k, (-.4, .22, -.97), .15, .24, PI, T); fen(k, (-1.04, .2, -.12), .14, .24, -1.25, None); saeulen(k, (.85, 0, -.6), (.62, .62, .6, .5, .62, .7, .55), .15); nest(k, (.85, .6, -.6), .3, ((0, 0, .7),), 14, .13); ladder(k, (.75, 0, .05), (.8, .6, -.22)); lt50(k, (.45, 0, .55), .5, SCHU, 'kahl'); futtertrog(k, (.8, 0, .95), .15, .7, .8); schwingenfahne(k, (-1.2, 0, .8), 1.15, .7)
def fhome_50_1(k):                                                      # a: Giebelhaus mit Anbau und Glutschale
    bod(k, 2.85, 2.85, GND); rueckfels(k, ((-.9, -1.1, .4, .8, .26), (.35, -1.15, .75, .7, .24))); haus(k, (-.2, 0, -.35), 1.35, .82, 1.45, 0, 1.15, (0,), (-.44, .44), (-.3, .3), (-.2,), .17, 6, (2, 3), (1,), 1.05, T, 'giebel', (.35, -.45)); haus(k, (.9, 0, -.45), .8, .52, .9, 0, .55, (), (0,), (0,), (), .1, 3, (1,), (), giebel=EI); glutschale(k, (.62, 0, .7), .8); lt50(k, (.2, 0, .95), .2); mauer50(k, (-1.3, 1.27), (-.4, 1.27), .3, .15); mauer50(k, (.8, 1.27), (1.3, 1.27), .3, .15); schwingenfahne(k, (-1.2, 0, .85), 1.35, .75); [bar(k, (x, 0, z), .75, EI) for x, z in ((1.15, .35), (.95, .3))]
def fhome_50_1_b(k):                                                    # b: Traufhaus mit Erker und Kräutergarten
    bod(k, 2.85, 2.85, GND); rueckfels(k, ((1.0, -1.05, .35, .75, .3), (0, -1.2, .7, .55, .2)), (.6, .4, .5, .6, .7, .8, .5), -1.0, -.95); haus(k, (.05, 0, -.45), 1.95, .74, 1.1, 0, .95, (.0,), (-.65, .65), (-.6, 0, .6), (0,), .17, 5, (1, 3), (1, -1), .95, EI, 'trauf', (.55, -.2)); wand(k, (0, .68, .02), .6, .42, .5, n=2, sock=False); fen(k, (0, .8, .294), .17, .24, 0, None); dach(k, (0, 1.08, .0), .55, .6, .55, -PI / 2, .1, 3, (1,), (1,), .7, 3, zier=False); [k.beam(EID, (q * .24, .7, .24), (q * .24, .5, .1), .05, .05, 0) for q in (1, -1)]
    beet(k, (-.75, 0, .75), .75, .42, 3, 0, (0x7fae4a, 0xd0742c, 0x5f9440), BA3); lt50(k, (.45, 0, .6), -.2, T, 'frau'); schwingenfahne(k, (1.2, 0, .55), 1.35, .7); crt(k, (.95, 0, .95), .26, .3, 0xc9803a, EI2); zaun50(k, (-1.3, 1.25), (.2, 1.25), .28)
def fhome_50_1_c(k):                                                    # c: Haus des Knochenschnitzers: hoher Speicher auf Basaltsäulen
    bod(k, 2.85, 2.85, GND); saeulen(k, (-.45, 0, -.45), (.5, .5, .5, .5, .5, .5, .5, .45, .5, .4, .4, .48, .5), .2); haus(k, (-.45, .48, -.45), 1.15, .62, 1.05, 0, 1.0, (0,), (), (0,), (0,), .15, 5, (2,), (1,), 1., T, 'giebel', n=6, tw=.32, th=.5); [bx(k, BA3, (-.45, 0, .3 + i * .16), (.5, .4 - i * .13, .16)) for i in range(3)]
    haus(k, (.85, 0, -.55), .85, .5, .95, 0, .62, (), (.0,), (0,), (), .1, 3, (1,), (), giebel=EI); k.mark('smoke', (.85, 1.3, -.55)); [schlauch(k, [tint(BEIN, .8), BEIN], [(.75 + q * .1, .0, .55), (.75 + q * .3, .35, .55), (.75 + q * .18, .75, .6)], [.05, .04, 0], 5) for q in (1, -1)]; bx(k, EI, (.75, .0, .75), (.5, .22, .22)); lt50(k, (.35, 0, .85), .9, T, 'kahl'); schwingenfahne(k, (-1.2, 0, .8), 1.3, .7); steine(k, ((1.15, 1.05, .1), (1.0, 1.15, .07)))
def fhome_50_2(k):                                                      # a: Stadthaus mit zwei Geschossen und Hornturm
    bod(k, 2.85, 2.85, GND); rueckfels(k, ((-.6, -1.18, .7, .8, .2),)); haus(k, (-.3, 0, -.3), 1.45, 1.2, 1.5, 0, 1.2, (0,), (), (-.35, .35), (-.3,), .17, 6, (2, 3), (1,), 1.15, T, 'giebel', (-.4, -.45)); [fen(k, (-.3 + q * .42, .72, .474), .16, .3, 0) for q in (1, -1)]; bx(k, EID, (-.3, .64, .5), (1.6, .07, .14), ohne=()); turm(k, (.88, 0, -.45), .36, 1.55, 8, .75, (1,), .28, False); glutschale(k, (.35, 0, .85), .8); lt50(k, (.0, 0, .95), .1); mauer50(k, (-1.32, 1.28), (-.55, 1.28), .32, .16); mauer50(k, (.75, 1.28), (1.32, 1.28), .32, .16); schwingenfahne(k, (-1.22, 0, .95), 1.5, .75)
def fhome_50_2_b(k):                                                    # b: Doppelgiebel mit Brücke dazwischen
    bod(k, 2.85, 2.85, GND); [haus(k, (q * .78, 0, -.35), 1.05, .95 + .18 * (q < 0), 1.45, 0, 1.0, (0,) if q < 0 else (), (0,) if q > 0 else (), (0,), (), .13, 5, (2,), (1,), 1., T, 'giebel', (.2, -.5) if q > 0 else None) for q in (1, -1)]; bx(k, EI2, (0, .72, -.1), (.55, .08, .6), ohne=()); [bx(k, EID, (0, .8, -.1 + e * .28), (.55, .16, .04), ohne=()) for e in (1, -1)]; behang(k, (0, .72, .22), .36, .42); [fen(k, (-.78 + 0, .74, .398), .15, .26, 0, None) for _ in (0,)]; [fen(k, (q * 1.328, .35, -.5), .15, .3, q * PI / 2) for q in (1, -1)]; saeulen(k, (0, 0, -.95), (.6, .4, .3, .35, .5, .8, .7), .14); glutschale(k, (0, 0, .75), .85); lt50(k, (.45, 0, .85), -.4, SCHU, 'frau'); lt50(k, (-.45, 0, .75), .5); schwingenfahne(k, (1.22, 0, .95), 1.5, .75); schwingenfahne(k, (-1.22, 0, .95), 1.5, .75, 0)
def fhome_50_2_c(k):                                                    # c: Haus des Eierhüters: Halle mit Nestterrasse auf Basaltsäulen
    bod(k, 2.85, 2.85, GND); haus(k, (-.5, 0, -.35), 1.35, 1.05, 1.55, 0, 1.15, (0,), (-.44, .44), (-.3, .3), (-.3,), .16, 6, (2,), (1,), 1.1, T, 'giebel', (-.35, -.5)); saeulen(k, (.82, 0, -.55), (.95, .95, .93, .95, .9, 1.0, .95), .22); nest(k, (.82, .93, -.55), .42, ((-.08, .02, .85), (.12, -.03, .7)), 20, .17); saeulen(k, (.82, 0, .12), (.55, .3, .0, .0, .35, .75, .7), .13)
    futtertrog(k, (.75, 0, .85), 0, .75, .85); lt50(k, (.1, 0, .85), .3, T, 'frau'); schwingenfahne(k, (-1.22, 0, .95), 1.5, .75); mauer50(k, (.4, 1.28), (1.32, 1.28), .28, .15)
# ====================================================================== Volksbau: Drachenhorst
def uniq_50(k):                                                         # gedrungener Felsturm mit Plattform nach vorn, zwei Nester mit Eiern, Futtertrog, Treppe außen herum
    bod(k, 4.45, 4.45, GND, 18); H = 4.35; k.aos = .5
    def ring(t, a): return (1.62 - .42 * t ** .8) * (1 + .07 * math.sin(a * 3 + 1) + .05 * math.sin(a * 5 + t * 4))
    n, m = 14, 7
    for j in range(m):                                                 # Fels: Bänder aus Basaltblöcken, nach oben enger
        for i in range(n): a0, a1 = [(i + (j % 2) * .5 + q) / n * TAU for q in (.02, .98)]; o = k.R(-.03, .06); g = lambda a, t: ((ring(t, a) + o) * math.sin(a), H * t, (ring(t, a) + o) * math.cos(a) - .3); t0, t1 = j / m, (j + 1) / m + .004; k.add([g(a0, t0), g(a1, t0), g(a1, t1), g(a0, t1), (g(a0, t1)[0] * .8, H * t1, (g(a0, t1)[2] + .3) * .8 - .3), (g(a1, t1)[0] * .8, H * t1, (g(a1, t1)[2] + .3) * .8 - .3)], [(0, 1, 2, 3), (3, 2, 5, 4)], k.pick([BA, BA2, BA3, BA, BA2]), jit=.1)
    lat(k, [(1.5, 0), (1.08, H)], BA4, 12, (0, 0, -.3), cap=False); saeulen(k, (-1.55, 0, -1.2), (1.5, 1.2, 1.0, 1.1, 1.0, 1.9, 1.6), .2); saeulen(k, (1.55, 0, -1.25), (1.9, 1.1, .9, 1.4, 1.6, 2.2, 1.3), .2); saeulen(k, (-1.75, 0, .75), (.6, .4, .3, .5), .18)
    # Treppe: Stufen in einer Viertelkehre um die Ostseite und vorn hoch
    S = 26
    for i in range(S): t = (i + 1) / S; a = -.75 - 4.75 * t; y = H * t * .985; r0 = ring(t * .98, a % TAU) - .08; r1 = r0 + .42; b = .115; w = lambda r, q, y: (math.sin(q) * r, y, math.cos(q) * r - .3); V = [w(r0, a - b, y - .16), w(r1, a - b, y - .16), w(r1, a + b, y - .16), w(r0, a + b, y - .16), w(r0, a - b, y), w(r1, a - b, y), w(r1, a + b, y), w(r0, a + b, y)]; k.add(V, [(0, 1, 2, 3)[::-1], (4, 5, 6, 7), (1, 0, 4, 5)[::-1], (2, 1, 5, 6)[::-1], (3, 2, 6, 7)[::-1]], (EI, EI2)[i % 2], jit=.05); i % 3 == 1 and (k.rod(EID, w(r1 - .04, a, y), w(r1 - .04, a, y + .34), .022, 4), k.beam(EID, w(r1 - .04, a, y - .1), w(r0 + .02, a, y - .42 if y > .5 else 0), .05, .05, 0))
    P = [(lambda t, a: (lambda r: (math.sin(a) * r, H * t * .985 + .32, math.cos(a) * r - .3))(ring(t * .98, a % TAU) + .3))((i + 1) / S, -.75 - 4.75 * (i + 1) / S) for i in range(1, S, 3)]; k.tube(ROPE, P, .014, 3)
    # Plattform aus Eichenbohlen, ragt nach +z vor
    y = H; X, Z0, Z1 = 1.62, -1.62, 1.98; O = [(-1.1, Z0), (1.1, Z0), (X, -.95), (X, .75), (1.15, Z1), (-1.15, Z1), (-X, .75), (-X, -.95)]
    k.add([(x, y + .02, z) for x, z in O] + [(x, y - .12, z) for x, z in O], [(i, 8 + i, 8 + (i + 1) % 8, (i + 1) % 8)[::1] for i in range(8)] + [tuple(range(8, 16))], EID, jit=.04)
    def breite(z): return 1.1 + (X - 1.1) * (z - Z0) / (-.95 - Z0) if z < -.95 else X if z < .75 else X + (1.15 - X) * (z - .75) / (Z1 - .75)
    N = 17
    for i in range(N): z0, z1 = Z0 + (Z1 - Z0) * i / N, Z0 + (Z1 - Z0) * (i + .94) / N; a, b = breite(z0) + .02, breite(z1) + .02; c = mix(EI, EIH, k.R(0, .8)); o = k.R(.03, .045); k.add([(-a, y + o, z0), (-b, y + o, z1), (b, y + o, z1), (a, y + o, z0)], [(0, 1, 2, 3)], c, jit=.05)
    for x in (-.75, 0, .75): k.beam(EI2, (x, y - .16, Z1 - .12), (x, y - .16, -.2), .15, .13, 0); k.beam(EI2, (x * .8, y - 1.45, .72), (x, y - .2, Z1 - .35), .16, .16, 0); k.beam(EID, (x * .8, y - .85, .72), (x, y - .2, 1.25), .1, .1, 0)
    [k.beam(EI2, (q * .9, y - 1.1, -.3), (q * (X - .15), y - .16, -.3), .13, .13, 0) for q in (1, -1)]; [behang(k, (x, y - .02, Z1 + .0), .52, .95) for x in (-.62, .62)]; dkopf(k, (0, y - .28, Z1 + .02), 1.35, 0, EI2)
    for a, b in ((0, 1), (2, 3), (5, 6), (6, 7), (7, 0)):               # niedrige Brüstung, vorn offen zum Abflug
        (x0, z0), (x1, z1) = O[a], O[b]; m = 3; [k.rod(EID, (x0 + (x1 - x0) * i / m * .98, y, z0 + (z1 - z0) * i / m), (x0 + (x1 - x0) * i / m * .98, y + .34, z0 + (z1 - z0) * i / m), .032, 5) for i in range(m + 1)]; k.beam(EI, (x0, y + .3, z0), (x1, y + .3, z1), .055, .05, 0)
    nest(k, (-.72, y + .04, -.72), .62, ((-.1, .05, 1.15), (.17, -.1, .95)), 40, .28); nest(k, (.72, y + .04, .35), .56, ((0, 0, 1.2),), 36, .26); futtertrog(k, (-.8, y + .04, .75), PI / 2 - .2, 1.0); [schlauch(k, [KOHLE, KOHLE, BEIN], [(q * a, y - .1, z), (q * (a + .2), y + .25, z + o * .4), (q * (a + .16), y + .65, z + o * .5), (q * (a - .12), y + 1.05, z + o * .1)], [.1, .088, .06, 0], 6) for q in (1, -1) for a, z, o in ((1.42, -1.1, -.3), (1.5, 1.0, .3))]
    glutschale(k, (.85, y + .04, -1.0), 1., fire=True); lt50(k, (-.1, y + .04, .1), .5); [glutschale(k, (q * .72, 0, 1.75), 1.) for q in (1, -1)]; tuer(k, (0, 0, 1.37), .5, .85, 0, T); [k.beam(EI2, (q * .42, 0, 1.4), (q * .3, 1.12, 1.24), .14, .12, 0) for q in (1, -1)]; bx(k, EI2, (0, 1.05, 1.24), (.95, .13, .2), ohne=()); schuppe50(k, (0, 1.5, 1.32), .24)
    schwingenfahne(k, (-1.75, 0, 1.75), 1.8, .85); schwingenfahne(k, (1.75, 0, 1.75), 1.8, .85); lt50(k, (.5, 0, 2.0), -.3, SCHU, 'kahl'); lt50(k, (-.95, 0, 1.45), .5, T, 'wache'); futtertrog(k, (1.6, 0, .85), PI / 2, .8, .9); k.mark('spots', (0, 0, 2.05), PI)
# ====================================================================== Militär und Wirtschaft
def balliste(k, p, ry=0, s=1.):
    """Schleuder der Drachenknappen: Bock mit Hornbogen und Glutbolzen"""
    with k.at(p, ry, s):
        [k.beam(EI2, (e * .24, .1, -.42), (e * .24, .1, .42), .09, .12, 0) for e in (1, -1)]; [bx(k, EID, (0, .06, z), (.5, .08, .08)) for z in (-.3, .3)]; [k.beam(EI2, (e * .22, .12, z), (0, .62, 0), .06, .06, 0) for e in (1, -1) for z in (.25, -.25)]
        with k.at((0, .62, 0), 0, 1, -.2): bx(k, EI, (0, 0, .05), (.12, .1, 1.05)); [schlauch(k, [KOHLE, KOHLE, BEIN], [(e * .05, .08, .42), (e * .3, .12, .52), (e * .55, .1, .38), (e * .62, .12, .22)], [.05, .045, .032, 0], 5) for e in (1, -1)]; [stange(k, ROPE, (e * .58, .1, .3), (0, .12, -.28), .01, 3, 0) for e in (1, -1)]; k.rod(EID, (0, .13, -.28), (0, .13, .62), .022, 4); k.cone(BRO, (0, .13, .6), .05, .18, 4, (PI / 2, 0, 0)); bx(k, T, (0, -.02, -.32), (.2, .16, .22), ohne=())
        for e in (1, -1):
            for z in (.28, -.28): mit(k, (e * .32, .16, z), e * PI / 2, lambda: (disc(k, EI, (0, 0, .03), .16, 10), disc(k, BRO, (0, 0, .036), .05, 6), lat(k, [(.16, -.03), (.16, .03)], EID, 10, rx=PI / 2, cap=False)))
def puppe(k, p, ry=0):
    """Übungspuppe aus Stroh mit Drachenschuppen-Brust"""
    with k.at(p, ry): k.rod(EID, (0, 0, 0), (0, .62, 0), .03, 5); k.rod(EI, (-.2, .42, 0), (.2, .42, 0), .022, 4); lat(k, [(.07, .2), (.11, .3), (.1, .48), (.03, .54)], 0xd0b063, 7, cap=False); k.ball(0xd0b063, (0, .62, 0), (.07, .08, .07), 0); schuppe50(k, (0, .37, .095), .09, 0, T, BRO, False)
def scheibe(k, p, ry=0, s=1.):
    """Zielscheibe als Drachenauge"""
    with k.at(p, ry, s):
        [k.beam(EI2, (e * .2, 0, .1), (e * .08, .72, -.04), .05, .05, 0) for e in (1, -1)]; k.beam(EI2, (0, 0, -.3), (0, .62, -.06), .05, .05, 0)
        zy = lambda c, r, z0, z1: k.add([(math.sin(i / 12 * TAU) * r, .44 + math.cos(i / 12 * TAU) * r, z) for z in (z0, z1) for i in range(12)], [tuple(range(12, 24))[::-1], tuple(range(12))] + [(i, 12 + i, 12 + (i + 1) % 12, (i + 1) % 12)[::-1] for i in range(12)], c, mt(c), jit=.02)
        zy(EI, .3, -.02, .03); zy(0xd9bd7c, .265, .03, .045); zy(T, .2, .045, .056); k.add([(-.15, .44, .062), (0, .35, .062), (.15, .44, .062), (0, .53, .062)], [(0, 1, 2, 3)], 0xf0b040, jit=0); k.add([(-.025, .44, .068), (0, .355, .068), (.025, .44, .068), (0, .525, .068)], [(0, 1, 2, 3)], DU, jit=0)
def reihe50(k, x0, z0, nx, nz, dx=.34, dz=.36, art='wache', ry=0): [lt50(k, (x0 + i * dx, 0, z0 - j * dz), ry, T, art) for j in range(nz) for i in range(nx)]
def halle_offen(k, p, w, d, h, ry=0, dh=.6, over=.15, rows=4, band=(1,), kopf=(1,), kopfs=.8, zier=True, giebel=EI, pf=3):
    """Offene Schuppenhalle auf Eichenpfosten"""
    with k.at(p, ry): [bx(k, EI2, (-w / 2 + .08 + (w - .16) * i / (pf - 1), 0, e * (d / 2 - .08)), (.12, h, .12)) for i in range(pf) for e in (1, -1)]; [bx(k, EID, (0, h - .09, e * (d / 2 - .08)), (w, .1, .1), ohne=()) for e in (1, -1)]; dach(k, (0, h, 0), w, d, dh, 0, over, rows, band, kopf, kopfs, giebel=giebel, zier=zier); k.add([(-w / 2, h - .0, -d / 2), (w / 2, h - .0, -d / 2), (w / 2, h - .0, d / 2), (-w / 2, h - .0, d / 2)], [(0, 1, 2, 3)], DSD)
def n50_barracks_0(k):                                                  # Speerplatz: Schuppenhütte am Fels, Übungspuppen, Speerständer
    bod(k, 4.45, 4.45, GND); sand(k, (.4, 0, .9), 1.5, 1.1, 0x9a8a66); felswand(k, ((-1.5, -1.8, .7, .95, .4), (.6, -1.9, .9, .8, .32))); saeulen(k, (1.75, 0, -1.55), (.9, .7, .5, .6, .8, 1.1, .7), .18)
    haus(k, (-.65, 0, -.85), 2.5, .72, 1.25, 0, 1.0, (.3,), (-.55, .95), (-.6, .6), (0,), .2, 5, (1, 3), (1, -1), 1.05, T, 'trauf', (-.7, -.25)); [puppe(k, (x, 0, z), r) for x, z, r in ((-.4, 1.15, .4), (.5, 1.45, -.2), (1.3, 1.0, -.5))]; stand_(k, (-1.65, 0, .55), .2, .9, 'spear', 4, EI2); stand_(k, (1.6, 0, -.15), -.5, .7, 'axe', 3, EI2)
    lt50(k, (-.1, 0, .75), -.6, T, 'wache'); lt50(k, (.95, 0, .85), .4, T, 'wache'); lt50(k, (.0, 0, 1.75), 2.6, T); schwingenfahne(k, (-2.0, 0, 1.75), 1.6, .95); schwingenfahne(k, (2.0, 0, 1.75), 1.6, .95); mauer50(k, (-1.8, 2.05), (-.6, 2.08), .35); mauer50(k, (.7, 2.08), (1.8, 2.05), .35); k.mark('spots', (0, 0, 1.75), PI)
def n50_barracks_1(k):                                                  # Kaserne der Schuppenwache: langer Basaltbau mit Torgiebel und Hornturm
    bod(k, 4.45, 4.45, GND); pfl(k, (.2, 0, 1.05), 2.9, 1.7, 0x807b7c, 0x6c676c, .42); felswand(k, ((-1.2, -1.95, .75, 1.5, .24), (.7, -1.95, .8, 1.2, .24)))
    haus(k, (-.25, 0, -.95), 3.2, 1.0, 1.35, 0, 1.05, (), (-1.25, 1.2), (-1.0, 0, 1.0), (0,), .18, 5, (2,), (-1,), 1.05, laden=T); haus(k, (-.1, 0, -.6), 1.2, 1.15, 1.5, 0, 1.15, (0,), (), (), (), .18, 6, (2, 3), (1,), 1.25, T, 'giebel', tw=.5, th=.86); [behang(k, (-.1 + q * .43, 1.08, .2), .17, .55) for q in (1, -1)]
    turm(k, (1.72, 0, -.65), .44, 1.95, 8, .8, (1,), .38); reihe50(k, -.55, 1.35, 4, 2); lt50(k, (1.35, 0, 1.2), -PI / 2, SCHU, 'kahl'); stand_(k, (-1.75, 0, .4), .3, .75, 'sword', 4, EI2); puppe(k, (-1.75, 0, 1.15), .5); glutschale(k, (.75, 0, .5), .9); glutschale(k, (-.95, 0, .5), .9)
    schwingenfahne(k, (-2.0, 0, 1.8), 1.8, 1.); schwingenfahne(k, (2.0, 0, 1.8), 1.8, 1.); [mauer50(k, (q * 1.8, 2.06), (q * .9, 2.08), .4) for q in (1, -1)]; k.mark('spots', (0, 0, 1.8), PI)
def n50_range_0(k):                                                     # Schießplatz: Unterstand, Augenscheiben vor Basaltsäulen
    bod(k, 4.45, 4.45, GND); sand(k, (.2, 0, .1), 1.7, 1.6, 0x9a8a66); saeulen(k, (-.75, 0, -1.72), (.9, .8, .6, .7, .85, 1.0, .9, .6, .8, .9), .19); saeulen(k, (1.15, 0, -1.72), (.8, .65, .5, .55, .75, 1.1, .95, .5, .55, .7), .19); felswand(k, ((.2, -1.9, .5, 1.1, .3),))
    [scheibe(k, (x, 0, -.95), r) for x, r in ((-1.0, .1), (0.1, 0), (1.2, -.1))]; haus(k, (-1.55, 0, .75), 1.0, .62, 1.15, 0, .8, (.0,), (), (0,), (0,), .14, 4, (1, 2), (1,), .85, T, 'giebel'); [lt50(k, (x, 0, 1.05), PI, T, a) for x, a in ((-.4, 'haube'), (.3, 'kahl'), (1.05, 'haube'))]; stand_(k, (1.75, 0, .55), -PI / 2, .8, 'bow', 3, EI2)
    [k.rod(0xe9e0c8, (x + .03 * i, .46 + .05 * i, -.9), (x + .05 * i, .5 + .06 * i, -.62), .008, 3) for x in (-1.0, .1, 1.2) for i in (0, 1)]; schwingenfahne(k, (2.0, 0, 1.8), 1.55, .9); mauer50(k, (-.5, 2.06), (1.7, 2.06), .3, .16); crt(k, (.75, 0, 1.55), .28, .3, 0x9a8a66, EI2); k.mark('spots', (.3, 0, 1.6), PI)
def n50_range_1(k):                                                     # Bogenhalle: offene Schützengalerie unter Schuppendach, Hornturm
    bod(k, 4.45, 4.45, GND); sand(k, (.3, 0, .35), 1.6, 1.2, 0x9a8a66); saeulen(k, (-1.75, 0, .75), (.45, .3, .2, .3), .16); felswand(k, ((1.2, -1.95, .7, 1.0, .24),))
    bx(k, BA2, (.25, 0, -1.35), (3.2, .16, 1.25)); wand(k, (.25, .16, -1.85), 3.1, .95, .16, n=10); [fen(k, (.25 + x, .5, -1.944), .18, .32, PI) for x in (-1.0, 0, 1.0)]; halle_offen(k, (.25, .16, -1.35), 3.1, 1.15, .95, 0, 1.0, .18, 5, (1, 3), (1, -1), 1.05, pf=4); dach(k, (.25, 1.11, -.89), .6, 1.0, .95, -PI / 2, .14, 5, (2,), (1,), 1.1, 3)
    turm(k, (-1.65, 0, -.95), .46, 2.0, 8, .85, (1,), .38); [scheibe(k, (x, 0, z), r) for x, z, r in ((-.75, 1.2, PI - .2), (.35, 1.45, PI), (1.45, 1.2, PI + .2))]; [lt50(k, (x, .16, -.95), 0, T, a) for x, a in ((-.65, 'haube'), (.0, 'haube'), (.65, 'kahl'), (1.3, 'haube'))]; stand_(k, (1.85, 0, .1), -PI / 2, .8, 'bow', 4, EI2); behang(k, (-.4, 1.05, -.77), .24, .4); behang(k, (.95, 1.05, -.77), .24, .4)
    schwingenfahne(k, (2.0, 0, 1.85), 1.7, .95); schwingenfahne(k, (-2.0, 0, 1.85), 1.7, .95); mauer50(k, (-1.7, 2.06), (1.7, 2.06), .3, .16); k.mark('spots', (.3, 0, .9), PI)
def stallfront(k, p, n, w, cs, h=.62): boxen(k, p, n, w, h, cs, EI, EID, DU)
def n50_stable_0(k):                                                    # Bergpferdestall mit Koppel
    bod(k, 4.45, 4.45, GND); felswand(k, ((-1.0, -1.92, .8, .85, .28), (1.2, -1.95, .7, .7, .25))); haus(k, (-.1, 0, -1.1), 3.1, .78, 1.15, 0, .95, (), (), (-1., 0, 1.), (0,), .2, 5, (1, 3), (1, -1), 1.05); stallfront(k, (-.1, 0, -.505), 4, 2.75, (0x7a5a40, None, 0x5a4334, 0xa8896a))
    zaun50(k, (-1.95, 1.95), (1.95, 1.95)); zaun50(k, (-1.95, 1.95), (-1.95, .15)); zaun50(k, (1.95, 1.95), (1.95, .15)); pony(k, (-1.0, 0, .85), .7); pony(k, (.95, 0, 1.1), -1.2, 0xa8896a); pony(k, (1.35, 0, .35), 2.5, 0x5a4334); trough(k, (-.25, 0, 1.5), 0, .9, EI2); hayb(k, (-1.5, 0, .25)); lt50(k, (.15, 0, .55), -.5, T); schwingenfahne(k, (2.05, 0, -.3), 1.7, .85); k.mark('spots', (0, 0, 1.1), PI)
def n50_stable_1(k):                                                    # Reiterhof: Winkelbau mit Torgiebel, Reitbahn, Rosse mit Schuppendecke
    bod(k, 4.45, 4.45, GND); sand(k, (.35, 0, .95), 1.45, .95, 0x9a8a66); felswand(k, ((-.6, -1.97, .8, 1.1, .22), (1.3, -1.97, .7, .9, .22))); haus(k, (.1, 0, -1.2), 3.5, .92, 1.2, 0, 1.0, (), (), (-1.2, 0, 1.2), (0,), .18, 5, (2,), (1,), 1.1); stallfront(k, (.95, 0, -.58), 2, 1.5, (0x7a5a40, 0xa8896a), .7); stallfront(k, (-1.0, 0, -.58), 1, .75, (0x5a4334,), .7)
    haus(k, (-.15, 0, -1.0), 1.0, 1.1, 1.15, 0, 1.05, (0,), (), (), (), .16, 5, (1, 3), (1,), 1.25, T, 'giebel', tw=.5, th=.85); haus(k, (-1.65, 0, .25), .85, .75, 1.5, 0, .8, (0,), (), (0,), (0,), .13, 4, (2,), (1,), .9, EI, 'giebel')
    zaun50(k, (-.95, 1.95), (1.98, 1.95)); zaun50(k, (1.98, 1.95), (1.98, .1)); [nag(k, (x, 0, z), r, c, 1.05, True, 0x2e221c, 'pony') for x, z, r, c in ((.0, .85, .8, 0x5a4334), (1.2, 1.2, -1.1, 0x7a5a40), (1.35, .35, 2.2, 0xa8896a))]; lt50(k, (.55, 0, .75), -.3, T); lt50(k, (-.95, 0, 1.4), .5, LED, 'kahl'); hayb(k, (-1.6, 0, 1.5)); trough(k, (.45, 0, 1.62), 0, .9, EI2); schwingenfahne(k, (2.05, 0, -.35), 1.85, .9); k.mark('spots', (.3, 0, 1.2), PI)
def bude50(k, p, ry=0, w=1.05, art=0):
    """Marktstand: Schwingendach aus Flughaut in Spielerfarbe über Hornstützen"""
    with k.at(p, ry):
        [k.rod(EID, (e * w / 2, 0, z), (e * w / 2, h, z), .03, 5) for e in (1, -1) for z, h in ((.3, .78), (-.3, 1.0))]; n = 4; P = [(-w / 2 - .1 + (w + .2) * i / n) for i in range(n + 1)]
        for i in range(n): a, b = P[i], P[i + 1]; c = T if i % 2 == 0 else 0xe2d3b4; two(k, [(a, .82, .36), ((a + b) / 2, .7, .44), (b, .82, .36), (b, 1.05, -.36), (a, 1.05, -.36)], [(0, 1, 2, 3, 4)], c, mt(c))
        [stange(k, EID, (x, .825, .36), (x, 1.055, -.36), .016, 4, 0) for x in P]; [k.cone(BEIN, (x, 1.05, -.37), .025, .12, 4, (-.5, 0, 0)) for x in P[::2]]; bx(k, EI, (0, .32, .12), (w, .05, .4), ohne=()); bx(k, EI2, (0, 0, .12), (w - .1, .32, .3))
        for i in range(4):
            x = -w * .36 + i * w * .24
            if art == 0: fisch(k, (x, .4, .14), .95, .3)
            elif art == 1: ei(k, (x, .36, .12), .5, (DS3, 0x4f5a6a, 0xc9a24a, 0x6f8a5a)[i], (BRO, BEIN)[i % 2])
            elif art == 2: korb(k, (x, .37, .12), .8, (0xd0742c, 0x7fae4a, 0xf2b705, 0x9a3f2a)[i])
            else: topf(k, (x, .37, .12), .8, (0x9a5a3a, 0x4a4d54)[i % 2], None, i % 2)
def n50_market_0(k):                                                    # Tauschplatz: Schwingenstände um eine Glutschale
    bod(k, 4.45, 4.45, GND); sand(k, (0, 0, .4), 1.6, 1.5, 0x9a8a66); felswand(k, ((1.5, -1.8, .55, .8, .38),)); haus(k, (-.35, 0, -1.3), 2.0, .72, 1.05, 0, .9, (0,), (-.65, .65), (-.5, .5), (0,), .18, 5, (2,), (1, -1), 1., T); bude50(k, (-1.4, 0, .15), .6, 1.05, 0); bude50(k, (1.45, 0, -.2), -.6, 1.05, 2); bude50(k, (-1.25, 0, 1.45), 1.2, 1.0, 3); bude50(k, (1.4, 0, 1.3), -1.1, 1.0, 1); glutschale(k, (0, 0, .35), 1.1, .3)
    [lt50(k, p, r, c, a) for p, r, c, a in (((-.75, 0, .65), -2.3, T, 'frau'), ((.75, 0, .1), 2.1, SCHU, 'kahl'), ((.6, 0, 1.0), 1.4, T, 'haube'), ((-.3, 0, 1.25), .5, LED, 'frau'))]; [ballen(k, (x, 0, z)) for x, z in ((.3, 1.75), (.0, 1.85))]; bar(k, (.65, 0, 1.8), 1., EI); karre(k, (-.2, 0, -.35), .4, 'tuch', EI2); schwingenfahne(k, (2.05, 0, -1.2), 1.6, .85); k.mark('spots', (0, 0, 1.55), PI)
def n50_market_1(k):                                                    # Handelshalle: offene Halle mit drei Drachengiebeln, Stände, Schuppen- und Eierhandel
    bod(k, 4.45, 4.45, GND); pfl(k, (0, 0, .65), 3.6, 2.6, 0x807b7c, 0x6c676c, .45); felswand(k, ((0, -1.98, 1.0, 1.3, .2),)); wand(k, (0, 0, -1.72), 3.5, 1.15, .18, n=12); [fen(k, (x, .42, -1.834), .18, .34, PI) for x in (-1.1, 0, 1.1)]; halle_offen(k, (0, 0, -1.15), 3.6, 1.3, 1.1, 0, 1.1, .16, 5, (2,), (1, -1), 1.15, pf=4)
    for x in (-1.15, 0, 1.15): dach(k, (x, 1.1, -.69), .6, .95, .75 + .2 * (x == 0), -PI / 2, .1, 4, (1, 2) if x == 0 else (1,), (1,), 1.1 if x == 0 else .85, 3)
    [bude50(k, *a) for a in (((-1.5, 0, .55), .5, 1.0, 0), ((1.5, 0, .55), -.5, 1.0, 1), ((-1.4, 0, 1.55), 1.1, .95, 2), ((1.4, 0, 1.55), -1.1, .95, 3))]; bx(k, EI, (-.6, 0, -1.05), (.9, .34, .35)); bx(k, EI, (.7, 0, -1.05), (.9, .34, .35)); [ballen(k, (x, .34, -1.05), .9) for x in (-.8, -.45)]; [ei(k, (x, .34, -1.05), .6, c) for x, c in ((.5, DS3), (.72, 0x4f5a6a), (.94, 0xc9a24a))]; glutschale(k, (0, 0, .55), 1.1, .3)
    [lt50(k, p, r, c, a) for p, r, c, a in (((-.7, 0, .75), -1.2, T, 'frau'), ((.7, 0, .6), 1.2, SCHU, 'haube'), ((.45, 0, 1.35), 1.6, T, 'kahl'), ((-.35, 0, 1.5), -1.4, LED, 'frau'), ((-.1, 0, -.35), .2, T, 'haube'))]; [schwingenfahne(k, (q * 2.05, 0, -.35), 1.95, .8, 0 if q < 0 else PI) for q in (1, -1)]; k.mark('spots', (0, 0, 1.6), PI)
def n50_temple_0(k):                                                    # Heilstätte: Rundhaus der Feuerhüterin in einem Säulenkreis, Kräuter, Kessel
    bod(k, 4.45, 4.45, GND); pfl(k, (0, 0, .95), 1.5, 1.7, 0x807b7c, 0x6c676c, .4); z = -.65; lat(k, [(1.02, 0), (.98, .4), (.9, .85)], [BA2, BA], 10, (0, 0, z), PI / 10, cap=False, jit=.1); lat(k, [(.95, .74), (.95, .85)], EI2, 10, (0, 0, z), PI / 10, cap=False); kegel(k, (0, .85, z), .95, 1.45, 10, 6, (2, 3), .2); tuer(k, (0, 0, z + .97), .42, .7, 0, T); [fen(k, (math.sin(a) * .925, .3, z + math.cos(a) * .925), .17, .34, a, None, i % 2) for i, a in enumerate((PI * .4, -PI * .4, PI * .8, -PI * .8))]
    heil(k, (.68, .62, z + .86), .13, .7); [saeulen(k, (math.sin(a) * 1.75, 0, math.cos(a) * 1.75 - .1), (h, h * .6, h * .4), .16, a) for a, h in ((PI * .62, .9), (PI * .8, 1.1), (PI, 1.3), (-PI * .8, 1.1), (-PI * .62, .9))]; [glutschale(k, (q * .72, 0, .75), .95, fire=q > 0) for q in (1, -1)]; beet(k, (-1.4, 0, 1.0), .8, .5, 4, 0, (0x8e6bd8, 0x7fae4a, 0xf2b705, 0x5f9440), BA3); kessel(k, (1.45, 0, .95), 1.1, KOHLE)
    lt50(k, (1.1, 0, 1.25), 1.6, T, 'frau'); lt50(k, (-.85, 0, 1.35), -.8, LED, 'frau'); lt50(k, (.1, 0, 1.2), .2); [schwingenfahne(k, (q * 1.95, 0, 1.75), 1.5, .8) for q in (1, -1)]; k.mark('spots', (0, 0, 1.75), PI)
def n50_temple_1(k):                                                    # Glutdom: Kuppelbau mit steinerner Flamme, Drachenschädel, zwei Hornbögen
    bod(k, 4.45, 4.45, GND); pfl(k, (0, 0, 1.2), 2.2, 1.5, 0x807b7c, 0x6c676c, .4); z = -.65; bx(k, BA2, (0, 0, z), (3.1, .16, 2.55)); stu(k, (0, 0, .82), 1.0, 1, .16, .16, BA3); lat(k, [(1.22, .16), (1.16, .7), (1.05, 1.3)], [BA2, BA], 12, (0, 0, z), PI / 12, cap=False, jit=.1); lat(k, [(1.1, 1.18), (1.1, 1.3)], EI2, 12, (0, 0, z), PI / 12, cap=False)
    kegel(k, (0, 1.3, z), 1.08, 1.35, 12, 6, (2, 3), .2, False, 1.0); lat(k, [(.14, 2.45), (.3, 2.62), (.33, 2.72), (.26, 2.7)], [BA4, BRO, BA2], 8, (0, 0, z), cap=EMBER); [k.cone(c, (x, 2.68, z + q), r, l, 5, (q * 1.2, 0, -x * 1.2), m='g') for c, x, q, r, l in ((EMBER, .07, .03, .12, .42), (0xffb04a, -.05, .05, .1, .55), (0xff8a30, .0, -.08, .11, .36))]; k.mark('fire', (0, 2.8, z))
    haus(k, (0, .16, .2), 1.15, 1.15, .9, 0, 1.05, (0,), (), (), (), .16, 5, (1, 3), (1,), 1.2, T, 'giebel', tw=.52, th=.85); schaedel(k, (0, 1.32, .72), .5); heil(k, (.42, .85, .68), .11); [fen(k, (math.sin(a) * 1.13, .55, z + math.cos(a) * 1.13), .2, .44, a, T if abs(a) > 2 else None, abs(a) < 2) for a in (PI * .42, -PI * .42, PI * .7, -PI * .7, PI)]
    for q in (1, -1): [schlauch(k, [KOHLE, BA4, BEIN], [(q * 1.75, 0, zz), (q * 1.95, .8, zz), (q * 1.75, 1.6, zz), (q * 1.25, 2.1, zz)], [.15, .13, .09, 0], 6) for zz in (.0, -1.35)]; glutschale(k, (q * .95, 0, 1.05), 1.05); schwingenfahne(k, (q * 1.95, 0, 1.8), 1.8, .95); mauer50(k, (q * 1.75, 2.08), (q * .7, 2.08), .35)
    lt50(k, (.35, 0, 1.45), .2, T, 'frau'); lt50(k, (-.35, 0, 1.6), .9, LED, 'haube'); beet(k, (-1.5, 0, 1.15), .7, .4, 3, 0, (0x8e6bd8, 0x7fae4a, 0xf2b705), BA3); k.mark('spots', (0, 0, 1.85), PI)
def n50_siege_0(k):                                                     # Belagerungswerkstatt: offene Halle, Hornbalisten, Feuerfässer
    bod(k, 4.45, 4.45, GND); felswand(k, ((-1.3, -1.92, .7, 1.0, .28),)); halle_offen(k, (-.45, 0, -.95), 2.5, 1.5, .95, 0, 1.05, .2, 5, (1, 3), (1, -1), 1.15); wand(k, (-.45, 0, -1.62), 2.4, .85, .16, n=8); [fen(k, (-.45 + x, .32, -1.724), .18, .32, PI) for x in (-.7, .7)]; balliste(k, (-.45, 0, -.75), .15, .95); balliste(k, (1.05, 0, 1.0), -.4, 1.15); haus(k, (1.6, 0, -1.0), .85, .8, 1.1, 0, .85, (0,), (), (0,), (0,), .13, 4, (2,), (1,), .9, T, 'giebel', (.15, -.3))
    stp(k, (-1.55, 0, .75), 3, 4, .9, .085, .3, EI2, EIH); [bar(k, (x, 0, z), 1.05, EI) for x, z in ((-.75, 1.55), (-.45, 1.7), (-.5, 1.4))]; [k.ball(EMBER, (x, .06 + .1 * (i == 3), z), (.075,) * 3, 0, m='g') for i, (x, z) in enumerate(((.1, 1.75), (.27, 1.8), (.2, 1.62), (.19, 1.72)))]; bx(k, EI2, (1.85, 0, .35), (.4, .3, .3)); bx(k, 0x4a4d54, (1.85, .3, .35), (.3, .1, .14), ohne=())
    lt50(k, (.4, 0, .75), 1.0, T, 'schmied'); lt50(k, (-.95, 0, .3), 2.6, SCHU, 'schmied'); lt50(k, (1.7, 0, 1.6), -2.4, T, 'haube'); schwingenfahne(k, (-2.0, 0, 1.8), 1.7, .95); mauer50(k, (-1.7, 2.06), (-.3, 2.06), .35); k.mark('spots', (.1, 0, 1.3), PI)
def n50_tower_0(k):                                                     # Wachturm: Basaltsockel, offene Eichenplattform unter Schuppendach
    bod(k, 2.85, 2.85, GND); saeulen(k, (-.85, 0, -.7), (.8, .6, .4, .5, .6, 1.0, .8), .15); turm(k, (0, 0, -.1), .66, 2.2, 8, .95, (1, 2), .42); tuer(k, (0, 0, .68), .34, .6); lt50(k, (0, 2.26, .3), 0, T, 'wache'); glutschale(k, (.85, 0, .75), .85); schwingenfahne(k, (-1.15, 0, .85), 1.5, .8); lt50(k, (.35, 0, 1.0), .2, T, 'wache'); mauer50(k, (.4, 1.27), (1.3, 1.27), .3, .15); k.mark('spots', (0, 0, 1.1), PI)
def n50_tower_1(k):                                                     # Drachenturm: hoher Turm mit Hornkrone, Glutfeuer oben und Drachenköpfen nach vier Seiten
    bod(k, 2.85, 2.85, GND); saeulen(k, (.9, 0, -.8), (1.0, .7, .5, .6, .7, 1.3, 1.0), .15); lat(k, [(.98, 0), (.92, .5), (.84, .56)], [BA4, BA3], 8, (0, 0, -.1), PI / 8, cap=BA3); turm(k, (0, .5, -.1), .62, 2.75, 8, 0, (1,), .75); [dkopf(k, (math.sin(a) * .58, 2.72, -.1 + math.cos(a) * .58), 1., a) for a in (PI / 2, PI, -PI / 2)]; dkopf(k, (0, 3.02, .6), 1.15); glutschale(k, (0, 3.3, -.1), 1.5, .3, True); tuer(k, (0, .0, .87), .4, .7, 0, T); [bx(k, BA3, (e * .36, 0, .92), (.18, .3, .3)) for e in (1, -1)]; [fen(k, (math.sin(a) * .66, 1.05, -.1 + math.cos(a) * .66), .13, .3, a) for a in (PI / 2, -PI / 2, PI)]
    lt50(k, (.4, 0, 1.15), .1, T, 'wache'); schwingenfahne(k, (-1.15, 0, .85), 1.7, .85); mauer50(k, (-1.3, 1.27), (-.45, 1.27), .3, .15); k.mark('spots', (0, 0, 1.15), PI)
def n50_arms_0(k):                                                      # Schmiede: Glutesse im Fels, Amboss, Schuppenpanzer am Ständer
    bod(k, 2.85, 2.85, GND); felswand(k, ((-.75, -1.2, .5, .6, .2),)); haus(k, (-.15, 0, -.65), 1.7, .72, .95, 0, .85, (-.35,), (.4,), (-.45, .45), (0,), .15, 5, (2,), (1, -1), .9, EI, 'trauf', (.5, -.2)); [k.rod(EID, (x, 0, .45), (x, .66, .45), .035, 5) for x in (.15, 1.0)]; k.add([(.05, .74, -.02), (1.1, .74, -.02), (1.1, .64, .52), (.05, .64, .52)] + [(.05, .71, -.02), (1.1, .71, -.02), (1.1, .61, .52), (.05, .61, .52)], [(3, 2, 1, 0), (4, 5, 6, 7), (3, 7, 6, 2)], T, 't')
    stumpf(k, BA2, (.75, 0, .05), .5, .4, .4, .34, .34); bx(k, EMBER, (.75, .335, .05), (.3, .03, .24), m='g'); k.mark('fire', (.75, .4, .05)); bx(k, EID, (.3, 0, .75), (.2, .18, .2)); bx(k, 0x4a4d54, (.3, .18, .75), (.32, .11, .13), ohne=()); lt50(k, (.0, 0, .85), 1.4, SCHU, 'schmied'); puppe(k, (-.85, 0, .6), .3); stand_(k, (-.75, 0, 1.1), .1, .6, 'sword', 3, EI2); bar(k, (1.15, 0, .85), .8, EI); schwingenfahne(k, (1.2, 0, 1.15), 1.25, .65); k.mark('spots', (.2, 0, 1.15), PI)
def n50_know_0(k):                                                      # Haus der Drachenkunde: Rundturm mit Ei in der Glutmulde, Schriftrollen, Knochenflügel über dem Dach
    bod(k, 2.85, 2.85, GND); turm(k, (-.45, 0, -.45), .6, 1.45, 8, 1.0, (1, 2), .3, False); tuer(k, (-.45, 0, .27), .34, .6, 0, T); haus(k, (.75, 0, -.55), .95, .72, 1.0, 0, .8, (), (0,), (0,), (), .13, 4, (1, 2), (1,), .95, EI, 'giebel')
    for q in (1, -1): F = [(q * .55, 2.75, 0), (q * .8, 2.45, 0), (q * .75, 2.15, 0)]; w = (q * .03, 2.35, 0); mit(k, (-.45, .0, -.45), 0, lambda: [bh(k, [w, a, b], T, 't', s=1) for a, b in zip(F, F[1:])] + [stange(k, BEIN, w, f, .022, 4, .4) for f in F])
    lat(k, [(.3, 0), (.34, .1), (.26, .13)], [BA4, BA3], 9, (.65, 0, .7), cap=EMBER); ei(k, (.65, .1, .7), 1.25); bx(k, EI, (-.55, 0, .85), (.6, .28, .28)); book(k, (-.65, .3, .85), .9, 0, .2, 0x8f3f2c); [k.rod(BEIN, (-.42 + i * .07, .31, .78), (-.42 + i * .07, .31, .95), .022, 5) for i in range(3)]; lt50(k, (-.55, 0, 1.15), PI, T, 'kahl'); lt50(k, (.2, 0, .85), 1.7, LED, 'frau'); schwingenfahne(k, (1.22, 0, 1.0), 1.35, .7); k.mark('spots', (0, 0, 1.15), PI)
def n50_castle_0(k):                                                    # Burg der Drachenwacht: Basaltring mit vier Hornspitzentürmen, Schädeltor, Wohnturm mit Drachenlandeplatz
    bod(k, 6.0, 6.0, GND); pfl(k, (0, 0, .9), 2.6, 2.6, 0x807b7c, 0x6c676c, .45); R = 2.25; h = 1.15
    for i in range(4):
        with k.at((0, 0, 0), i * PI / 2):
            for x0, x1 in (((-R + .4, -.62), (.62, R - .4)) if i == 0 else ((-R + .4, R - .4),)):
                w, x = x1 - x0, (x0 + x1) / 2; wand(k, (x, 0, R), w, h, .42, n=round(w * 4.5), pf=False, kopfband=False); bx(k, EI2, (x, h, R - .06), (w, .05, .52), ohne=()); m = max(2, round(w / .32)); [mit(k, (x0 + w * (j + .5) / m, h + .05, R + .13), 0, lambda q=w / m / 2 - .015, y=.3 + .06 * (j % 2): k.add([(a, b, c) for c in (.07, -.07) for a, b in ((-q, 0), (q, 0), (q, y * .6), (0, y), (-q, y * .6))], [(0, 1, 2, 3, 4), (9, 8, 7, 6, 5), (1, 6, 7, 2), (2, 7, 8, 3), (3, 8, 9, 4), (4, 9, 5, 0)], (BA, BA3)[j % 2])) for j in range(m)]
            if i: behang(k, (0, 1.0, R + .22), .42, .72); [fen(k, (q * 1.0, .4, R + .22), .13, .34, 0, None) for q in (1, -1)]
    for q in (1, -1):
        for e in (1, -1): turm(k, (q * R, 0, e * R), .56, 2.0, 8, .95, (1, 2), .48, e > 0)
        turm(k, (q * .82, 0, R + .02), .36, 1.55, 8, 0, (1,), .32); glutschale(k, (q * .55, 0, R + .55), .85)
    bx(k, BA2, (0, 1.02, R), (1.1, .42, .6), ohne=()); bx(k, EID, (0, 0, R), (1.1, 1.03, .1)); tuer(k, (0, 0, R + .06), .82, 1.02, 0, T, stufe=False); dach(k, (0, 1.44, R), .75, 1.0, .75, -PI / 2, .1, 4, (1, 2), (1, -1), 1.05, 3, zier=False); schaedel(k, (0, 1.2, R + .34), .52)
    haus(k, (0, 0, -1.0), 1.7, 1.75, 1.6, 0, 1.55, (0,), (-.58, .58), (-.5, .5), (0,), .22, 7, (2, 3), (1, -1), 1.6, T, 'giebel', n=20, tw=.5, th=.85); [fen(k, (q * .5, 1.12, -.176), .18, .36) for q in (1, -1)]; behang(k, (0, 1.62, -.18), .34, .62)
    haus(k, (-1.45, 0, -.3), .8, .7, 1.2, PI / 2, .7, (0,), (), (), (), .12, 4, (1,), (1,), .8, EI, 'giebel', cols=3); bx(k, EI2, (1.45, 0, -.35), (.95, .5, 1.1)); nest(k, (1.45, .5, -.35), .42, ((-.08, .05, .8), (.12, -.05, .7)), 18, .18); lt50(k, (.45, 0, .5), -.3, T, 'wache'); lt50(k, (-.45, 0, .5), .3, T, 'wache'); lt50(k, (.0, 0, 1.2), .2); futtertrog(k, (1.2, 0, .9), .2, .9); balliste(k, (-1.15, 0, .95), .2, .85); [lt50(k, (q * 1.35, h + .05, R - .12), 0, T, 'wache') for q in (1, -1)]; k.mark('spots', (0, 0, 2.8), PI)
def n50_store_0(k):                                                     # Speicher: Doppelscheune auf Säulenstümpfen, Fässer, Ballen, Fischgestell
    bod(k, 4.4, 2.9, GND); saeulen(k, (1.9, 0, -.95), (.6, .4, .3, .4, .5, .8, .6), .13); [bx(k, BA3, (-.55 + x * .95, 0, -.45 + z * .45), (.3, .18, .3)) for x in (-1, 0, 1) for z in (-1, 1)]; haus(k, (-.55, .16, -.45), 2.3, .75, 1.25, 0, 1.0, (-.5,), (.55,), (-.6, .6), (0,), .2, 5, (1, 3), (1, -1), 1.05, T); bx(k, BA3, (-1.05, 0, .35), (.5, .1, .3)); haus(k, (1.25, 0, -.35), .95, .6, 1.2, 0, .75, (0,), (), (0,), (0,), .14, 4, (2,), (1,), .85, EI, 'giebel')
    [bar(k, (x, y, z), 1., EI) for x, y, z in ((-1.85, 0, .55), (-1.6, 0, .75), (-1.85, 0, .9))]; [ballen(k, (x, y, z), 1.1) for x, y, z in ((-.1, 0, .6), (.25, 0, .75), (.08, .2, .67))]; [sck(k, (x, 0, z), 1.1) for x, z in ((.75, .95), (.95, 1.05), (.6, 1.15))]; [k.rod(EID, (1.2 + i * .75, 0, 1.0), (1.2 + i * .75, .72, 1.0), .035, 5) for i in (0, 1)]; k.rod(EI, (1.12, .68, 1.0), (2.03, .68, 1.0), .026, 5); [fisch(k, (1.32 + i * .17, .55, 1.0), 1., 0, PI / 2) for i in range(4)]; karre(k, (-1.0, 0, 1.0), .2, 'tuch', EI2); lt50(k, (-.45, 0, 1.0), -1.3); lt50(k, (.55, 0, .45), .6, SCHU, 'kahl'); k.mark('spots', (0, 0, 1.2), PI)
def baumstumpf(k, p, s=1.): lat(k, [(.13, 0), (.1, .08), (.1, .2)], [0x5a4030, 0x6a4c38], 7, p, cap=EIH, s=s)
def n50_wood_0(k):                                                      # Holzfäller: Schuppenschuppen, Stapel, Sägebock, Kiefern
    bod(k, 4.4, 2.9, GND); haus(k, (-1.1, 0, -.45), 1.5, .68, 1.1, 0, .9, (0,), (-.48, .48), (0,), (0,), .18, 5, (1, 2), (1,), 1.05, T, 'giebel', (.4, -.25)); halle_offen(k, (.55, 0, -.75), 1.5, .85, .72, 0, .5, .12, 3, (1,), (), 1., False, None, 2); stp(k, (.55, 0, -.75), 4, 4, 1.2, .08, 0, EI2, EIH); [kiefer(k, (x, 0, z), s) for x, z, s in ((1.75, -.95, 1.), (1.95, -.1, .8))]; [baumstumpf(k, (x, 0, z), 1.1) for x, z in ((1.45, .1), (1.85, .75))]
    [k.beam(EI2, (x + e * .14, 0, .75), (x - e * .1, .42, .75), .05, .05, 0) for x in (.25, .85) for e in (1, -1)]; k.rod(EI, (.0, .4, .75), (1.15, .4, .75), .085, 7); lt50(k, (.55, 0, 1.05), PI, T, 'schmied'); lt50(k, (-.35, 0, .7), .6, SCHU, 'kahl'); axe(k, (1.45, .16, .1), .4, .5, .5); stp(k, (-1.5, 0, .9), 3, 4, .85, .08, .15, EI2, EIH); schwingenfahne(k, (-2.0, 0, .65), 1.3, .65, 0); k.mark('spots', (.0, 0, 1.15), PI)
def n50_stone_0(k):                                                     # Steinbruch: Wand aus Basaltsäulen mit Glutspalte, Kran aus Horn, Blöcke
    bod(k, 4.4, 2.9, GND); [saeulen(k, (x, 0, -.95), H, .2, 0) for x, H in ((-1.45, (1.3, 1.1, .7, .8, 1.0, 1.6, 1.45)), (-.35, (1.5, 1.2, .5, .6, 1.3, 1.75, 1.65)), (.75, (1.1, .9, .45, .5, .9, 1.4, 1.3)))]; halle_offen(k, (1.65, 0, -.35), .9, 1.0, .75, 0, .6, .12, 3, (1,), (1,), .8, False)
    [bx(k, BA3, (x, y, z), (.3, .2, .24), (0, r, 0)) for x, y, z, r in ((1.55, 0, -.45, .1), (1.85, 0, -.2, -.2), (1.68, .2, -.33, .3))]; schlauch(k, [EID, EI2, BEIN], [(-.9, 0, .25), (-1.0, .9, .3), (-.65, 1.45, .5), (-.2, 1.5, .7)], [.08, .07, .055, .03], 6); k.rod(ROPE, (-.25, 1.48, .68), (-.25, .62, .68), .012, 3); bx(k, BA3, (-.25, .38, .68), (.34, .24, .26), (0, .3, 0)); karre(k, (.75, 0, .75), .2, (BA, BA3), EI2)
    steine(k, ((-1.2, .75, .12), (-1.5, .95, .16), (-1.75, .6, .1), (.3, .3, .1), (1.4, .85, .12))); lt50(k, (-.65, 0, .95), .9, T, 'schmied'); lt50(k, (.3, 0, 1.0), -1.2, SCHU, 'kahl'); schwingenfahne(k, (-1.95, 0, .3), 1.35, .65, 0); lt50(k, (-1.45, 0, .1), PI, T); k.mark('spots', (.0, 0, 1.2), PI)
def n50_harbor_0(k):                                                    # Hafen: Bootshalle aus Schuppen, Basaltkai, Stege mit Hornpollern, Drachenkahn
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, GND)
    see(k); bx(k, BA2, (0, -.45, -.25), (4.4, .65, 1.1)); [bx(k, k.pick([BA, BA3, BA4]), (-2.0 + i * .4 + (j % 2) * .1, -.38 + j * .19, .305), (.36, .17, .03), ohne=(3,)) for i in range(10) for j in range(3)]; [bx(k, mix(EI, EIH, k.R(0, .7)), (-2.05 + i * .315, .2, -.25), (.3, .035, 1.04)) for i in range(14)]
    [steg(k, x, .75, .28, 2.7, (EI, EIH), EI2) for x in (-1.45, .55)]
    for x, z in ((-1.86, .55), (-1.04, .55), (-1.86, 2.55), (-1.04, 2.55), (.14, .55), (.96, .55), (.14, 2.55), (.96, 2.55)): lat(k, [(.08, -1.4), (.075, .36)], EID, 6, (x, 0, z), cap=False); schlauch(k, [KOHLE, BEIN], [(x, .34, z), (x, .5, z + .03), (x, .66, z - .04)], [.075, .05, 0], 5)
    haus(k, (-.75, 0, -1.85), 2.4, .85, 1.35, 0, 1.15, (0,), (-.75, .75), (-.7, 0, .7), (0,), .2, 6, (2, 3), (1, -1), 1.25, T, tw=.55, th=.75); turm(k, (1.45, 0, -1.75), .48, 1.55, 8, 0, (1,), .42); glutschale(k, (1.45, 1.6, -1.75), 1.2, .25, True); tuer(k, (1.45, 0, -1.2), .3, .52)
    with k.at((-.45, -.36, 1.65), .06):                                # Drachenkahn
        S = [(-.75, .06, .2), (-.45, .2, .06), (0, .25, .02), (.45, .2, .06), (.75, .05, .2)]
        for (z0, w0, y0), (z1, w1, y1) in zip(S, S[1:]):
            for e in (1, -1): A = [(e * w0, y0 + .24, z0), (e * w1, y1 + .24, z1), (e * w1 * .55, y1, z1), (e * w0 * .55, y0, z0)]; two(k, A, [(0, 1, 2, 3)], EI2); k.beam(T, (e * w0, y0 + .24, z0), (e * w1, y1 + .24, z1), .035, .06, 0)
            two(k, [(w0 * .55, y0 + .03, z0), (w1 * .55, y1 + .03, z1), (-w1 * .55, y1 + .03, z1), (-w0 * .55, y0 + .03, z0)], [(0, 1, 2, 3)], EID)
        dkopf(k, (0, .42, .72), .75); [bx(k, EI, (0, .16, z), (.4, .03, .1), ohne=()) for z in (-.3, .15)]; k.beam(EI2, (0, .2, -.72), (0, .62, -.86), .06, .05, .3)
    [bar(k, (x, .235, z), 1., EI) for x, z in ((1.75, -.45), (1.95, -.2), (1.7, -.1))]; [ballen(k, (x, .235, z), 1.1) for x, z in ((-.25, -.45), (.05, -.35))]; crt(k, (1.2, .235, -.4), .3, .2, 0x93aab8, EI2); [k.rod(EID, (-2.0 + i * .8, .23, -.55), (-2.0 + i * .8, .95, -.55), .035, 5) for i in (0, 1)]; k.rod(EI, (-2.1, .9, -.55), (-1.1, .9, -.55), .026, 5); [fisch(k, (-1.85 + i * .17, .78, -.55), 1., 0, PI / 2) for i in range(4)]
    schwingenfahne(k, (2.0, .2, .15), 1.7, .85); lt50(k, (-1.45, .235, 1.5), .3, T); lt50(k, (.6, .235, 1.2), .2, SCHU, 'kahl'); lt50(k, (.35, .235, -.2), .2, T, 'frau'); k.mark('spots', (-.4, .22, .0), PI)
# ====================================================================== Mauern und Tor
def n50_walls_c(k):                                                     # Eckpfeiler: gedrungener Basaltpfeiler mit vier Hornspitzen und Glut
    k.ao = .6; k.aos = .5; stumpf(k, BA2, (0, 0, 0), .8, .8, .66, .66, .62); stumpf(k, BA, (0, .62, 0), .68, .68, .6, .6, .5); bx(k, EI2, (0, 1.1, 0), (.74, .08, .74), ohne=()); bx(k, BA3, (0, 1.18, 0), (.5, .1, .5)); [bx(k, k.pick([BA3, BA4]), (x, y, z), d, ohne=()) for x, y, z, d in ((.1, .3, .365, (.3, .16, .04)), (-.15, .75, .325, (.26, .15, .04)), (.365, .5, -.1, (.04, .15, .28)), (-.37, .35, .1, (.04, .16, .3)), (.0, .5, -.35, (.3, .16, .04)))]
    [schlauch(k, [KOHLE, BEIN], [(x * .3, 1.16, z * .3), (x * .38, 1.36, z * .38), (x * .24, 1.62, z * .24)], [.065, .045, 0], 4) for x in (1, -1) for z in (1, -1)]; [k.cone(c, (x, 1.27, z), .1, l, 5, m='g') for c, x, z, l in ((EMBER, .05, 0, .2), (0xffb04a, -.05, .03, .26))]; [behang(k, (0, 1.06, e * .345), .28, .5, 0 if e > 0 else PI) for e in (1, -1)]
def n50_walls_a(k):                                                     # Mauerstück 0,75: Basaltblöcke mit gezackter Krone
    k.ao = .6; k.aos = .35; bx(k, BA2, (.375, 0, 0), (.75, .3, .5), ohne=(0, 4, 5)); bx(k, BA, (.375, .3, 0), (.75, .36, .42), ohne=(0, 4, 5)); bx(k, BA4, (.375, .66, 0), (.75, .06, .5), ohne=(4, 5))
    for i, (y, c) in enumerate(((1.04, BA3), (.94, BA), (1.0, BA2))): x = .125 + i * .25; k.add([(x + a, b, z) for z in (.16, -.16) for a, b in ((-.122, .72), (.122, .72), (.122, y - .13), (0, y), (-.122, y - .13))], [(0, 1, 2, 3, 4), (9, 8, 7, 6, 5), (1, 6, 7, 2), (2, 7, 8, 3), (3, 8, 9, 4), (4, 9, 5, 0)], c)
    for e in (1, -1): [bx(k, c, (x, y, e * (z + .01)), (w, .15, .03), ohne=(0, 3 if e > 0 else 2)) for x, y, z, w, c in ((.2, .1, .25, .28, BA), (.56, .12, .25, .26, BA3), (.36, .38, .21, .3, BA3))]
def n50_gates(k):                                                       # Tor: zwei Horntürme, Schuppengiebel mit Drachenkopf über dem Tor
    bod(k, 4.4, 1.5, GND, 18); k.ao = .9; k.aos = .5
    for s in (1, -1):
        with k.at((s * 1.95, 0, 0)): bx(k, BA2, (0, 0, 0), (.56, .3, .5)); bx(k, BA, (0, .3, 0), (.56, .36, .42)); bx(k, BA4, (0, .66, 0), (.56, .06, .5)); [k.add([(x + a, b, z) for z in (.16, -.16) for a, b in ((-.135, .72), (.135, .72), (.135, .88), (0, 1.0), (-.135, .88))], [(0, 1, 2, 3, 4), (9, 8, 7, 6, 5), (1, 6, 7, 2), (2, 7, 8, 3), (3, 8, 9, 4), (4, 9, 5, 0)], c) for x, c in ((-.14, BA3), (.14, BA))]
        turm(k, (s * 1.2, 0, 0), .5, 1.75, 8, .75, (1,), .42); behang(k, (s * 1.2, 1.55, -.52), .3, .85, PI)
    for e in (1, -1): k.beam(EI2, (-.8, 1.3, e * .3), (.8, 1.3, e * .3), .16, .16, 0)
    bx(k, BA2, (0, 1.36, 0), (1.55, .2, .7), ohne=()); dach(k, (0, 1.56, 0), .75, 1.2, .8, -PI / 2, .14, 5, (1, 3), (1, -1), 1.3, 4); [schaedel(k, (0, 1.4, .36), .36)]; [schuppe50(k, (q * .5, 1.44, e * .36), .1, 0 if e > 0 else PI) for q in (1, -1) for e in (1, -1)]
    with k.part('door', (0, 0, 0)):
        [bx(k, mix(EI, EI2, k.R()), (-.66 + (i + .5) * .165, .03, 0), (.158, 1.17, .08)) for i in range(8)]; [bx(k, BRO, (0, y, 0), (1.32, .06, .1), ohne=()) for y in (.18, .98)]
        for e in (1, -1): schuppe50(k, (0, .6, e * .05), .26, 0 if e > 0 else PI)
# ====================================================================== Verzeichnis
_G = dict(globals()); ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_50|fhome_50_\d(_[bc])?|uniq_50|n50_\w+)$', n)}
