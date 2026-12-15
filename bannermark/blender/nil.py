# Volk 18: Ägypter. Lehmziegel und weißer Kalkstein, Hohlkehlen-Gesims mit bunten Streifen, geböschte Wände, Pylone mit Fahnenmasten,
# Papyrussäulen, Obelisken, Sphingen, Dattelpalmen, Kornkuppeln, Sonnensegel. Grundrisse aus drei.py, eigene Bauten hier. Zeichen frei erfunden.
import sys
from drei import *
import drei as D
F = 18
GND18 = 0xdcc893
SAND = 0xe3d2a2
LEHM, LEHM2, LEHM3 = 0xc99c68, 0xb5885a, 0xdbb07a                               # Lehmziegel
KALK, KALK2, KALK3 = 0xf3e7c8, 0xe4d3ac, 0xcbb68c                               # Kalkstein, verputzt
HOLZ, HOLZ2, HOLZ3 = 0x8a6038, 0xa8784a, 0x5e4028
LAPIS, FAY, ROT, OCKER, PAP = 0x2a64b0, 0x2fa3a0, 0xb8412e, 0xd99a3a, 0x4f9a5a     # Bemalung
FELS, FELS2, KRONE = KALK2, KALK3, KALK
def base(k, w=4.42, d=4.42, n=13): yard(k, w, d, GND18, n)
# ---------- Mauerkörper, Gesims, Säulen ----------
def block(k, p, w, d, h, c=LEHM, b=.04, ry=0, top=True):
    """Geböschter Block (Wände leicht nach innen geneigt), ohne Boden"""
    with k.at(p, ry):
        W, Dd = w / 2, d / 2; V = [(-W, 0, Dd), (W, 0, Dd), (W, 0, -Dd), (-W, 0, -Dd), (-W + b, h, Dd - b), (W - b, h, Dd - b), (W - b, h, -Dd + b), (-W + b, h, -Dd + b)]
        k.add(V, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)] + ([(4, 5, 6, 7)] if top else []), c, jit=.03)
def kehle(k, p, w, d, h=.13, o=.07, s=.24, ry=0, c=KALK2, bunt=True):
    """Hohlkehlen-Gesims mit Rundstab auf einem Rechteck w×d (p = Mitte der Oberkante); Streifen Blau, Rot, Grün im Wechsel"""
    with k.at(p, ry):
        for q in range(4):
            L, D_ = (w, d) if q % 2 == 0 else (d, w)
            with k.at((0, 0, 0), q * PI / 2):
                n = max(2, round(L / s)); z0 = D_ / 2
                for i in range(n):
                    x0, x1 = -L / 2 + L * i / n, -L / 2 + L * (i + 1) / n; e0, e1 = x0 * (1 + 2 * o / L), x1 * (1 + 2 * o / L); cc = (LAPIS, ROT, PAP)[i % 3] if bunt and i % 2 == 0 else c
                    fq(k, [(x0, 0, z0), (x1, 0, z0), (x1 + (e1 - x1) * .3, h * .55, z0 + o * .3), (x0 + (e0 - x0) * .3, h * .55, z0 + o * .3)], (0, -.3, 1), cc, jit=.02); fq(k, [(x0 + (e0 - x0) * .3, h * .55, z0 + o * .3), (x1 + (e1 - x1) * .3, h * .55, z0 + o * .3), (e1, h, z0 + o), (e0, h, z0 + o)], (0, -.6, 1), cc, jit=.02)
                k.box(OCKER, (0, -.035, z0 + .005), (L + .02, .035, .03), b=0)
        k.add([(-w / 2 - o, h, d / 2 + o), (w / 2 + o, h, d / 2 + o), (w / 2 + o, h, -d / 2 - o), (-w / 2 - o, h, -d / 2 - o)], [(0, 1, 2, 3)], KALK, jit=.02); k.box(KALK2, (0, h - .03, 0), (w + 2 * o + .02, .03, d + 2 * o + .02), b=0)
def flach(k, p, w, d, h, c=LEHM, bru=.1, ry=0, fen=2, tuer=True, kehl=False, tx=0.):
    """Flachdachhaus: geböschte Wände, kleine hohe Fenster, Tür vorn (+z), Brüstung oder Gesims oben. Gibt Dachhöhe zurück"""
    with k.at(p, ry):
        block(k, (0, 0, 0), w, d, h, c, .035); k.box(mix(c, 0x000000, .12), (0, 0, 0), (w + .02, .06, d + .02), b=0)
        for i in range(fen): x = -w / 2 + w * (i + .5) / fen; abs(x - tx) > .25 and fq(k, [(x - .07, h * .7, d / 2 - .02), (x + .07, h * .7, d / 2 - .02), (x + .07, h * .82, d / 2 - .03), (x - .07, h * .82, d / 2 - .03)], (0, 0, 1), 0x2a1e16)
        if tuer: fq(k, [(tx - .16, 0, d / 2 + .004), (tx + .16, 0, d / 2 + .004), (tx + .16, min(.52, h * .72), d / 2 - .01), (tx - .16, min(.52, h * .72), d / 2 - .01)], (0, 0, 1), 0x2a1e16); k.box(KALK if c != KALK else KALK3, (tx, min(.52, h * .72), d / 2 - .01), (.44, .07, .06), b=0); k.box(T, (tx, min(.52, h * .72) + .07, d / 2 - .01), (.36, .04, .03), b=0, m='t')
        if kehl: kehle(k, (0, h, 0), w - .07, d - .07); dachdeko(k, w, d, h + .13, True); return h + .13
        if bru: [k.box(mix(c, 0xffffff, .12), (0, h - .01, g * (d / 2 - .07)), (w - .07, bru * .6, .07), b=0) for g in (1, -1)]; [k.box(mix(c, 0xffffff, .12), (g * (w / 2 - .07), h - .01, 0), (.07, bru * .6, d - .1), b=0) for g in (1, -1)]
        k.add([(-w / 2 + .04, h - .005, d / 2 - .04), (w / 2 - .04, h - .005, d / 2 - .04), (w / 2 - .04, h - .005, -d / 2 + .04), (-w / 2 + .04, h - .005, -d / 2 + .04)], [(0, 1, 2, 3)], mix(c, 0xfff4dc, .45)); dachdeko(k, w, d, h - .005)
    return h
def dachdeko(k, w, d, y, kalk=False):
    """Dinge auf dem Flachdach: Luke, Schilfmatte mit Streifen, Krüge oder Teppich in Spielerfarbe"""
    if w < .9: return
    k.box(HOLZ3, (w * .26, y, -d * .18), (.24, .03, .24), b=0); k.box(0x1e1610, (w * .26, y + .006, -d * .18), (.16, .03, .16), b=0)
    if kalk: k.box(T, (-w * .18, y, d * .05), (w * .3, .012, d * .32), b=0, m='t'); k.box(GOLD, (-w * .18, y + .004, d * .05), (w * .24, .012, .03), b=0); return
    with k.at((-w * .18, y, d * .08), .15): k.box(0xdcc07e, (0, 0, 0), (w * .32, .014, d * .3), b=0); [k.box(0xc4a462, (-w * .14 + i * w * .07, .004, 0), (.02, .014, d * .3), b=0) for i in range(5)]
    krug(k, (w * .36, y, d * .22), .65); krug(k, (w * .28, y, d * .3), .55, 0xc8885a)
def saeule(k, p, h=1.0, r=.08, kind='papyrus', c=KALK):
    """Säule: Schaft mit Farbbändern, Kapitell als offene Papyrusdolde oder geschlossene Knospe, Deckplatte"""
    with k.at(p):
        lat(k, [(r * 1.25, 0), (r * 1.2, .05), (r, .07), (r * 1.06, h * .5), (r * .9, h * .8)], [KALK2, c, c, c], 8, cap=False)
        [lat(k, [(r * .92, h * y), (r * .92, h * y + .025)], col, 8, cap=False) for y, col in ((.8, LAPIS), (.83, ROT), (.86, LAPIS))]
        if kind == 'papyrus': lat(k, [(r * .9, h * .88), (r * 1.25, h * .93), (r * 1.75, h * .99), (r * 1.6, h * 1.0)], [PAP, PAP, FAY], 8, cap=KALK2)
        else: lat(k, [(r * .9, h * .88), (r * 1.4, h * .94), (r * 1.1, h * 1.0)], [PAP, FAY], 8, cap=KALK2)
        k.box(KALK, (0, h, 0), (r * 2.6, h * .05, r * 2.6), b=0)
def obelisk(k, p, h=2.0, s=1., ry=0):
    """Obelisk auf Stufensockel: verjüngter Schaft, goldene Spitze, Zeichenreihe"""
    w = h * .1
    with k.at(p, ry, s):
        k.box(KALK3, (0, 0, 0), (w * 2.4, h * .06, w * 2.4), b=0); k.box(KALK2, (0, h * .06, 0), (w * 1.7, h * .05, w * 1.7), b=0); y = h * .11; H = h * .8; a, b = w / 2, w * .32
        V = [(-a, y, a), (a, y, a), (a, y, -a), (-a, y, -a), (-b, y + H, b), (b, y + H, b), (b, y + H, -b), (-b, y + H, -b)]; k.add(V, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], mix(0xd8b49a, KALK, .5), jit=.03)
        k.add([V[4], V[5], V[6], V[7], (0, y + H + w * .55, 0)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], GOLD, jit=0)
        for i in range(6): t = .12 + i * .13; q = a + (b - a) * t; fq(k, [(-q * .45, y + H * t, q + .002), (q * .45, y + H * t, q + .002), (q * .45, y + H * t + H * .07, q + .002), (-q * .45, y + H * t + H * .07, q + .002)], (0, 0, 1), (0x6a4a3a, LAPIS)[i % 2])
        fq(k, [(-a * .9, y + H * .9, a * .92), (a * .9, y + H * .9, a * .92), (b * .95, y + H * .99, b * 1.01), (-b * .95, y + H * .99, b * 1.01)], (0, .1, 1), T, 't')
def sphinx(k, p, s=1., ry=0):
    """Liegende Sphinx mit Kopftuch in Spielerfarbe"""
    with k.at(p, ry, s):
        k.box(KALK3, (0, 0, -.05), (.4, .1, .95), b=0); k.blob(KALK2, (0, .22, -.15), (.15, .13, .32), 1, .02); k.blob(KALK2, (0, .2, -.42), (.14, .12, .14), 0, .02); [k.box(KALK2, (g * .09, .1, .2), (.08, .07, .3), b=0) for g in (1, -1)]
        k.box(KALK2, (0, .26, .1), (.2, .2, .14), (-.2, 0, 0), b=0); k.blob(KALK, (0, .5, .14), (.08, .1, .08), 0, 0)
        for g in (1, -1): fq(k, [(g * .07, .58, .1), (g * .13, .45, .12), (g * .12, .3, .16), (g * .07, .32, .17)], (g, 0, .3), T, 't')
        fq(k, [(-.1, .58, .1), (.1, .58, .1), (.07, .62, .2), (-.07, .62, .2)], (0, 1, 0), T, 't'); k.cone(GOLD, (0, .6, .19), .02, .07, 4)
def fahne(k, p, h=1.8, w=.46, l=.9, ry=0):
    """Zedernmast mit langem Wimpel in Spielerfarbe, Sockel aus Kalkstein"""
    x, y, z = p; k.box(KALK2, p, (.2, .12, .2), b=0); k.rod(HOLZ, (x, y + .12, z), (x, y + h, z), .04, 5, .7); k.ball(GOLD, (x, y + h + .02, z), .045, 0); flag(k, (x, y + h - .25, z), w * 1.2, l * .38, 'pennant', PI if x > .95 else ry); hang(k, (x, y + h * .62, z + .06), w * .8, l * .5, ry, GOLD, 2)
def licht(k, p, s=1.):
    """Feuerschale auf Bronzeständer mit Papyrusfuß"""
    with k.at(p, 0, s): [k.rod(BRONZE, (math.cos(a) * .12, 0, math.sin(a) * .12), (0, .2, 0), .014, 4) for a in (.3, 2.4, 4.5)]; k.rod(BRONZE, (0, .2, 0), (0, .6, 0), .02, 5); lat(k, [(.04, .58), (.14, .66), (.15, .7)], BRONZE, 8, cap=EMBER); k.ball(EMBER, (0, .72, 0), .07, 0, .2, m='g'); k.mark('fire', (0, .74, 0))
def krug(k, p, s=1., c=0xb5603a): lat(k, [(.04, 0), (.1, .1), (.11, .2), (.06, .32), (.045, .36), (.06, .38)], [c, c, tint(c, 1.1), c, c], 7, p, cap=0x3a2418, s=s)
def vorrat(k, p, n=2, s=1.):
    with k.at(p, 0, s): krug(k, (0, 0, 0), 1.0); n > 1 and krug(k, (.24, 0, .1), .85, 0xc8885a); n > 1 and basket(k, (-.12, 0, .3), .9, 0xd8b040); n > 2 and sack(k, (.32, 0, .38), 0xe6d8b0, .85)
def zaun(k, P, h=.42):
    """Lehmmauer mit gerundeter Krone"""
    for a, b in zip(P, P[1:]):
        L = math.dist(a, b); r = math.atan2(-(b[1] - a[1]), b[0] - a[0])
        with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), r): k.box(LEHM, (0, 0, 0), (L + .1, h, .12), b=0); k.cyl(LEHM3, (-L / 2 - .05, h, 0), .06, L + .1, 5, 1, (0, 0, -PI / 2))
def schild(k, p, r=.15, ry=0, rx=0):
    """Schild mit rundem Oberteil, Fell in Spielerfarbe mit Flecken"""
    with k.at(p, ry, 1, rx):
        O = [(-.6, -1.1), (.6, -1.1), (.65, .3)] + [(math.cos(a) * .65, .3 + math.sin(a) * .7) for a in (.6, 1.2, 1.94, 2.54)] + [(-.65, .3)]; n = len(O)
        k.add([(x * r, y * r, -.01) for x, y in O], [tuple(range(n))[::-1]], HOLZ3); k.add([(x * r * 1.0, y * r, .012) for x, y in O], [tuple(range(n))], T, 't', jit=0)
        [k.add([(x * r + a, y * r + b, .016) for a, b in ((-.02, 0), (0, -.016), (.022, 0), (0, .018))], [(0, 1, 2, 3)], c, jit=0) for x, y, c in ((-.3, .4, 0x2a2220), (.25, -.2, 0x2a2220), (-.2, -.7, 0xf2ead6), (.3, .7, 0xf2ead6))]
def ross(k, p, ry=0, i=0, s=1.): nag(k, p, ry, (0x8a5a34, 0xe8e0d0, 0x6a4028, 0xb98a5a, 0x3a2a22)[i % 5], s, True, 0x2a1d16, 'horse')
def bogen(k, p, ry=0, s=1.):
    with k.at(p, ry, s): k.tube(HOLZ, [(0, -.45, 0), (0, -.25, -.07), (0, 0, -.09), (0, .25, -.07), (0, .45, 0)], .014, 4); k.rod(0xe8dcc0, (0, -.44, 0), (0, .44, 0), .004, 3)
def khopesch(k, p, ry=0):
    with k.at(p, ry): k.rod(HOLZ3, (0, 0, 0), (0, .14, 0), .015, 4); k.tube(BRONZE, [(0, .14, 0), (0, .3, 0), (0, .38, .06), (0, .36, .14), (0, .3, .16)], .016, 3)
def waffen(k, p, ry=0, n=4, kind='spear'):
    """Ständer: Speere, Sichelschwerter, Bögen, Schilde"""
    w = n * .2
    with k.at(p, ry):
        [k.rod(HOLZ3, (g * w / 2, 0, 0), (g * w / 2, .62, 0), .03, 4) for g in (1, -1)]; k.rod(HOLZ3, (-w / 2 - .05, .58, 0), (w / 2 + .05, .58, 0), .025, 4)
        for i in range(n):
            x = -w / 2 + w * (i + .5) / n
            if kind == 'bow': bogen(k, (x, .52, .05), 0, .9)
            elif i % 2: k.rod(HOLZ2, (x, .02, .07), (x, 1.05, -.02), .015, 4); k.cone(BRONZE, (x, 1.03, -.024), .03, .18, 4)
            else: khopesch(k, (x, .32, .04))
def ziel(k, p, ry=0, s=1.):
    """Zielscheibe: Holztafel mit Ringen auf zwei Pfosten"""
    with k.at(p, ry, s): [k.rod(HOLZ3, (g * .2, 0, 0), (g * .2, .7, 0), .025, 4) for g in (1, -1)]; k.box(HOLZ2, (0, .28, .0), (.5, .4, .04), b=0); [k.cyl(c, (0, .48, .02 + i * .004), q, .005, 10, 1, (PI / 2, 0, 0), m=mt(c)) for i, (c, q) in enumerate(((KALK, .17), (T, .12), (ROT, .05)))]; [k.rod(HOLZ2, (x, .48 + y, .03), (x * 1.3, .5 + y, .25), .006, 3) for x, y in ((.04, .04), (-.07, -.03))]
def koecher(k, p): x, y, z = p; k.cyl(0x8a5a32, p, .045, .32, 6, 1.1); k.cyl(T, (x, y + .2, z), .048, .06, 6, m='t'); [k.rod(HOLZ2, (x + a, y + .28, z + b), (x + a * 1.6, y + .48, z + b * 1.6), .006, 3) for a, b in ((.02, .01), (-.02, .015), (0, -.02))]
def stand(k, p, ry=0, i=0):
    """Marktplatz: Schilfmatte, Sonnensegel auf Stangen, Waren"""
    with k.at(p, ry):
        k.box(0xd8bc78, (0, 0, .05), (1.0, .02, .7), b=0); [k.box(0xc4a462, (-.45 + j * .1, .01, .05), (.02, .02, .7), b=0) for j in range(10)]
        [k.rod(HOLZ3, (g * .5, 0, -.3), (g * .5, .85, -.3), .025, 4) for g in (1, -1)]; [k.rod(HOLZ3, (g * .5, 0, .3), (g * .5, .7, .3), .025, 4) for g in (1, -1)]; awn(k, (0, .85, -.34), 1.1, .7, .16, 4, T, KALK, 0)
        if i % 4 == 0: [k.blob(0xc8883a, (-.3 + j * .15, .06, .05 + (j % 2) * .12), (.07, .04, .07), 0, .05) for j in range(5)]; basket(k, (.3, .02, -.1), .9, 0xd8a040)
        elif i % 4 == 1: [krug(k, (-.3 + j * .2, .02, .05), .8, (0xb5603a, 0xc8885a, 0x8a4a2a, 0x2fa3a0)[j]) for j in range(4)]
        elif i % 4 == 2: [k.cyl(c, (-.3 + j * .2, .03, .05), .05, .34, 7, 1, (PI / 2, 0, 0)) for j, c in enumerate((0xf6f0e0, 0xe8dcc0, 0xf6f0e0, 0x2a64b0))]
        else: [k.box(0xa8b8b8, (-.3 + j * .12, .02, .05), (.05, .02, .2), (0, .3, 0), b=0) for j in range(5)]; [k.ball(c, (.2 + j * .1, .06, .2), .05, 0) for j, c in enumerate((0xe8a030, 0x6a2a4a, 0x8aa040))]
def esse(k, p):
    """Schmelzofen aus Lehm mit Blasrohren und Tretbälgen"""
    with k.at(p): lat(k, [(.3, 0), (.3, .2), (.24, .5), (.14, .7), (.1, .72)], [LEHM2, LEHM, LEHM, LEHM3], 9, cap=0x2a1e16); k.box(EMBER, (0, .05, .27), (.16, .14, .06), b=0, m='g'); [(k.blob(0x7a4a30, (g * .34, .05, -.2), (.12, .06, .12), 0, .04), k.rod(0x9a6a4a, (g * .3, .08, -.15), (g * .1, .25, .05), .015, 3)) for g in (1, -1)]; k.mark('smoke', (0, .76, 0)); k.mark('fire', (0, .1, .3))
def wissen(k):
    """Haus des Lebens: Schreibertische mit Papyrusrollen, Krüge mit Rollen, Ibisstatue"""
    for x, z in ((.3, .75), (-.5, .9)): k.box(HOLZ2, (x, 0, z), (.55, .3, .3), b=0); k.box(0xf2e6c0, (x, .3, z), (.4, .01, .2), b=0); [k.box(0x2a2220, (x - .12 + j * .08, .31, z), (.04, .004, .12), b=0) for j in range(3)]; k.cyl(0xf2e6c0, (x + .18, .32, z), .025, .2, 5, 1, (PI / 2, 0, 0))
    [krug(k, (x, 0, 1.25), .9, 0xc8885a) for x in (-1.1, -.85)]; [k.cyl(0xf2e6c0, (-1.0 + a, .3, 1.25 + b), .02, .14, 4) for a, b in ((0, 0), (.05, .03), (-.04, .02))]
    with k.at((1.0, 0, .55)): k.box(KALK2, (0, 0, 0), (.3, .3, .3), b=0); k.blob(0xf4f0e6, (0, .42, 0), (.08, .1, .12), 0, 0); k.tube(0x2a2220, [(0, .48, .08), (0, .56, .14), (0, .5, .24)], [.025, .02, .01], 4); [k.rod(0x2a2220, (g * .03, .3, 0), (g * .03, .36, 0), .012, 3) for g in (1, -1)]
def kuppel(k, p, r=.32, c=KALK):
    """Bienenkorb-Kornspeicher mit Luke"""
    with k.at(p): lat(k, [(r, 0), (r, r * .5), (r * .85, r * 1.2), (r * .5, r * 1.75), (.0, r * 2.0)], [c, c, mix(c, LEHM, .2), c], 9); k.box(0x3a2a1c, (0, r * 1.5, r * .55), (.12, .1, .06), (-.6, 0, 0), b=0); k.box(HOLZ3, (0, .12, r * .98), (.14, .16, .04), b=0)
def speicher(k):
    zaun(k, [(-2.0, .35), (-2.0, -1.3), (2.0, -1.3), (2.0, .35)], .5); [kuppel(k, (x, 0, -.65), .36, (KALK, LEHM3)[i % 2]) for i, x in enumerate((-1.45, -.6, .25))]; flach(k, (1.35, 0, -.6), .9, .95, .72, LEHM, .08, 0, 1, True)
    [sack(k, (x, 0, z), 0xe6d8b0, 1.05) for x, z in ((.6, .75), (.85, .95), (1.15, .8))]; vorrat(k, (-1.2, 0, .85), 3); k.rod(HOLZ3, (-.1, 0, -.15), (-.25, 1.05, -.6), .02, 3); k.rod(HOLZ3, (.05, 0, -.15), (-.1, 1.05, -.6), .02, 3)
def haus(k, l, p, w, d): return flach(k, p, w, d, .75 + .12 * l, KALK if l else LEHM, .1, 0, max(2, round(w / .6)), True, bool(l))
def dach(k, l, p, w, d, h=1.0):
    """Säulenhalle mit flachem Dach (Stufe 1: Papyrussäulen und Gesims), sonst Palmstämme mit Mattendach"""
    with k.at(p):
        n = max(2, round(w / .75))
        for i in range(n + 1):
            x = -w / 2 + .1 + (w - .2) * i / n
            for e in (1, -1): saeule(k, (x, 0, e * (d / 2 - .12)), h, .065, 'papyrus' if i % 2 else 'lotus') if l else k.rod(HOLZ3, (x, 0, e * (d / 2 - .1)), (x, h, e * (d / 2 - .1)), .05, 5, .85)
        if l: kehle(k, (0, h + .05, 0), w, d, .11, .06, .3)
        else: k.box(HOLZ3, (0, h, 0), (w + .1, .05, d + .1), b=0); [k.box(mix(0xd8bc78, 0xc4a462, k.R()), (0, h + .05, -d / 2 + d * (j + .5) / 5), (w + .16, .03, d / 5 - .01), b=0) for j in range(5)]; k.box(T, (0, h + .02, d / 2 + .06), (w + .1, .08, .015), b=0, m='t')
        fq(k, [(-w / 2, 0, -d / 2 + .02), (w / 2, 0, -d / 2 + .02), (w / 2, h, -d / 2 + .02), (-w / 2, h, -d / 2 + .02)], (0, 0, 1), LEHM2)
D.K[F] = sys.modules[__name__]
# ---------- Kleinzeug ----------
def pylon(k, p, w, d, h, ry=0, masten=True, tor=True):
    """Pylon: zwei geböschte Tortürme mit Gesims, Rundstab, Band in Spielerfarbe, Fahnenmasten; dazwischen das Tor"""
    with k.at(p, ry):
        tw = w * .38
        for g in (1, -1):
            with k.at((g * (w / 2 - tw / 2), 0, 0)):
                block(k, (0, 0, 0), tw, d, h, KALK, .12); kehle(k, (0, h, 0), tw - .24, d - .24, .14, .08, .26)
                fq(k, [(-tw / 2 + .1, h * .55, d / 2 - .08), (tw / 2 - .1, h * .55, d / 2 - .08), (tw / 2 - .11, h * .85, d / 2 - .1), (-tw / 2 + .11, h * .85, d / 2 - .1)], (0, .3, 1), T, 't', jit=0)
                [fq(k, [(x - .04, h * .58, d / 2 - .079), (x + .04, h * .58, d / 2 - .079), (x + .04, h * .8, d / 2 - .098), (x - .04, h * .8, d / 2 - .098)], (0, .3, 1), (0x2a2220, LAPIS, GOLD)[i % 3], jit=0) for i, x in enumerate((-tw * .25, 0, tw * .25))]
                masten and [(k.rod(HOLZ, (x, 0, d / 2 + .05), (x, h * 1.45, d / 2 + .05), .03, 5, .7), flag(k, (x, h * 1.35, d / 2 + .05), .45, .12, 'pennant', 0)) for x in (-tw * .22, tw * .22)]
        if tor: block(k, (0, 0, 0), w - 2 * tw + .04, d * .7, h * .72, KALK2, .0); kehle(k, (0, h * .72, 0), w - 2 * tw, d * .7, .1, .05, .26); fq(k, [(-(w / 2 - tw) + .08, 0, d * .35 + .005), ((w / 2 - tw) - .08, 0, d * .35 + .005), ((w / 2 - tw) - .08, h * .6, d * .35 + .005), (-(w / 2 - tw) + .08, h * .6, d * .35 + .005)], (0, 0, 1), 0x2a1e16); flg(k, (0, h * .65, d * .35 + .02), (w - 2 * tw) * .45)
def flg(k, p, w=.6):
    """Geflügelte Sonnenscheibe über dem Tor"""
    x, y, z = p; k.cyl(GOLD, (x, y, z - .01), w * .12, .03, 10, 1, (PI / 2, 0, 0)); [fq(k, [(x + g * w * .1, y + .03, z + .012), (x + g * w * .5, y + .05, z + .012), (x + g * w * .48, y - .02, z + .012), (x + g * w * .1, y - .04, z + .012)], (0, 0, 1), c, jit=0) for g in (1, -1) for c in (LAPIS,)]; [fq(k, [(x + g * w * .12, y + .0, z + .016), (x + g * w * .44, y + .02, z + .016), (x + g * w * .42, y - .005, z + .016), (x + g * w * .12, y - .02, z + .016)], (0, 0, 1), T, 't') for g in (1, -1)]
def becken(k, p, w, d):
    """Wasserbecken mit Kalksteinrand und Lotus"""
    with k.at(p): [k.box(KALK2, (g * w / 2, 0, 0), (.1, .12, d + .1), b=0) for g in (1, -1)]; [k.box(KALK2, (0, 0, g * d / 2), (w + .1, .12, .1), b=0) for g in (1, -1)]; k.box(0x4a9ab8, (0, 0, 0), (w, .07, d), b=0); [(k.cyl(PAP, (x, .07, z), .06, .01, 6), k.cone(0xf0c8d8, (x, .075, z), .03, .05, 4)) for x, z in ((-w * .25, d * .1), (w * .2, -d * .2), (w * .1, d * .25))]
def treppe(k, p, n=4, w=.3, ry=0, c=LEHM2, h=.12, d=.14):
    with k.at(p, ry): [k.box(c, (0, 0, -i * d), (w, h * (i + 1), d), b=0) for i in range(n)]
def windfang(k, p, s=1.):
    """Windfänger auf dem Dach: schräge Haube"""
    with k.at(p, 0, s): k.box(KALK2, (0, 0, 0), (.3, .3, .26), b=0); k.add([(-.15, .3, .13), (.15, .3, .13), (.15, .5, -.13), (-.15, .5, -.13), (.15, .3, -.13), (-.15, .3, -.13)], [(0, 1, 2, 3), (1, 4, 2), (5, 0, 3), (4, 5, 3, 2)], KALK, jit=.02); fq(k, [(-.12, .3, .135), (.12, .3, .135), (.12, .46, -.08), (-.12, .46, -.08)], (0, .5, 1), 0x2a1e16)
def schilf(k, p, w=1.0, d=.9, h=.75, ry=0):
    """Schilfhütte mit gewölbtem Dach aus Bündeln"""
    with k.at(p, ry):
        n = 6
        for i in range(n): a, b = i / n * PI, (i + 1) / n * PI; [fq(k, [(math.cos(a) * w / 2, math.sin(a) * h, z0), (math.cos(b) * w / 2, math.sin(b) * h, z0), (math.cos(b) * w / 2, math.sin(b) * h, z1), (math.cos(a) * w / 2, math.sin(a) * h, z1)], (math.cos((a + b) / 2), math.sin((a + b) / 2), 0), mix(0xc8b070, 0xa8904e, ((i + j) % 2) * .8), jit=.04) for j, (z0, z1) in enumerate(((-d / 2, -d / 6), (-d / 6, d / 6), (d / 6, d / 2)))]
        for g in (1, -1): fq(k, [(math.cos(i / 8 * PI) * w / 2, math.sin(i / 8 * PI) * h, g * d / 2) for i in range(9)], (0, 0, g), 0xb89a5a)
        fq(k, [(-.14, 0, d / 2 + .01), (.14, 0, d / 2 + .01), (.14, h * .6, d / 2 + .01), (-.14, h * .6, d / 2 + .01)], (0, 0, 1), 0x2a1e16); [k.rod(0x8a7040, (math.cos(a) * w / 2 * 1.02, math.sin(a) * h * 1.02, -d / 2 - .02), (math.cos(a) * w / 2 * 1.02, math.sin(a) * h * 1.02, d / 2 + .02), .018, 3) for a in (.5, PI / 2, PI - .5)]
        k.box(T, (0, h * .88, d / 2 + .02), (.36, .06, .015), b=0, m='t')
def ofen(k, p):
    """Brotofen aus Lehm"""
    with k.at(p): lat(k, [(.18, 0), (.17, .2), (.1, .32), (.05, .34)], LEHM2, 8, cap=0x2a1e16); k.box(EMBER, (0, .03, .16), (.08, .07, .04), b=0, m='g')
# ---------- Haupthallen ----------
def hall_0(k):                                                          # Lager am Fluss: Lehmhaus mit Sonnensegel, Schilfhütten, Palmen, Kornkuppel
    yard(k, 5.8, 5.8, GND18); flach(k, (-.2, 0, -1.0), 2.8, 1.6, .9, LEHM, .1, 0, 4, True); awn(k, (-.2, .9, -.15), 2.2, .9, .2, 6, T, KALK)
    schilf(k, (-2.0, 0, .9), .9, .85, .7, .5); schilf(k, (1.95, 0, .9), .9, .85, .7, -.5); kuppel(k, (1.85, 0, -1.5), .38); [palm(k, (x, 0, z), s) for x, z, s in ((-2.3, -1.85, 1.1), (2.35, -.6, .95), (-1.0, 1.85, .9))]
    ofen(k, (.6, 0, .9)); vorrat(k, (-.6, 0, .95), 3); [fahne(k, (g * 1.1, 0, 2.3), 2.0, .46, .9) for g in (1, -1)]; licht(k, (.3, 0, 1.8), .9); k.mark('spots', (0, 0, 2.45), PI)
def hall_1(k):                                                          # Gutshof des Gaufürsten: Kalksteinhaus mit Gesims, Säulenhalle, Hofmauer mit Tor, Kornkuppeln, Palmen
    yard(k, 5.85, 5.85, GND18); Y = flach(k, (0, 0, -1.05), 3.2, 1.6, 1.1, KALK, .1, 0, 4, False, True); dach(k, 1, (0, 0, .15), 2.4, .85, .95); fq(k, [(-.25, 0, -.24), (.25, 0, -.24), (.25, .7, -.24), (-.25, .7, -.24)], (0, 0, 1), 0x2a1e16)
    windfang(k, (-.9, Y, -1.2)); windfang(k, (.9, Y, -1.2))
    zaun(k, [(-2.75, 1.1), (-2.75, 2.7), (-.75, 2.7)], .55); zaun(k, [(.75, 2.7), (2.75, 2.7), (2.75, 1.1)], .55); pylon(k, (0, 0, 2.65), 1.5, .4, 1.0, 0, False)
    [kuppel(k, (x, 0, z), .34) for x, z in ((-2.25, .35), (-2.2, -.45))]; [palm(k, (x, 0, z), s) for x, z, s in ((2.2, .2, 1.05), (2.4, -1.0, .9), (-2.4, -1.9, 1.0))]; [fahne(k, (g * 1.1, 0, 2.15), 2.2, .5, 1.0) for g in (1, -1)]; becken(k, (1.55, 0, 1.6), .8, .6); vorrat(k, (-1.6, 0, 1.65), 3)
    k.mark('spots', (0, 0, 2.6), PI)
def hall_2(k):                                                          # Palast: Pylon mit Masten, Säulenhof, Kalksteinpalast mit Gesims, Obelisken, Becken mit Palmen
    yard(k, 5.9, 5.9, GND18); k.box(KALK3, (0, 0, -.6), (5.2, .14, 3.9), b=0); k.box(KALK2, (0, .13, -.6), (5.0, .02, 3.7), b=0)
    Y = flach(k, (0, .14, -1.6), 3.6, 1.5, 1.35, KALK, .1, 0, 5, False, True); [windfang(k, (x, Y + .14, -1.75), 1.1) for x in (-1.2, 1.2)]
    with k.at((0, Y + .14, -1.7)): block(k, (0, 0, 0), 1.3, .8, .6, KALK, .03); kehle(k, (0, .6, 0), 1.24, .74, .11, .06, .25); flg(k, (0, .4, .42), .8)
    for i in range(6): x = -1.6 + i * .64; saeule(k, (x, .14, -.55), 1.3, .085, 'papyrus' if i % 2 else 'lotus')
    kehle(k, (0, 1.48, -.55), 3.4, .25, .1, .05, .3); [k.box(KALK2, (x, 1.44, -1.1), (.12, .06, 1.1), b=0) for x in (-1.6, 1.6)]
    for g in (1, -1): obelisk(k, (g * 1.05, .14, .75), 2.2); sphinx(k, (g * 2.05, .14, .55), .9, 0); palm(k, (g * 2.45, 0, -2.2), 1.1); becken(k, (g * 1.85, .14, -.05), .75, .55); licht(k, (g * .55, .14, .4), .95)
    pylon(k, (0, 0, 2.3), 3.2, .7, 1.55); k.mark('spots', (0, 0, 2.85), PI)
# ---------- Wohnhäuser ----------
def home_0a(k):                                                         # Schilfhütte mit Krügen und Feuerstelle
    yard(k, 2.8, 2.8, GND18, 13); schilf(k, (0, 0, -.35), 1.2, 1.05, .82); hearth(k, (.8, 0, .85), .7); krug(k, (-.75, 0, .8), 1.0); krug(k, (-.5, 0, .95), .8, 0xc8885a); palm(k, (-1.0, 0, -1.0), .8)
def home_0b(k):                                                         # kleines Lehmhaus mit Sonnensegel auf Stangen, Brotofen
    yard(k, 2.8, 2.8, GND18, 13); flach(k, (-.2, 0, -.45), 1.4, 1.0, .7, LEHM, .08, 0, 2); [k.rod(HOLZ3, (x, 0, .7), (x, .62, .7), .025, 4) for x in (-.8, .4)]; awn(k, (-.2, .7, .05), 1.25, .65, .1, 4, T, KALK); ofen(k, (.85, 0, .4)); basket(k, (.9, 0, .95), .9, 0xd8a040)
def home_0c(k):                                                         # Lager aus zwei Schilfhütten, Palme, Wasserkrüge
    yard(k, 2.8, 2.8, GND18, 13); schilf(k, (-.4, 0, -.45), .95, .9, .7, .15); schilf(k, (.75, 0, -.25), .7, .7, .55, -.4); palm(k, (.9, 0, .9), .85); [krug(k, (x, 0, z), s) for x, z, s in ((-.8, .85, 1.0), (-.55, 1.0, .85), (-.3, .85, .9))]
def home_1a(k):                                                         # Lehmhaus mit Dachterrasse, Außentreppe, Sonnensegel auf dem Dach
    yard(k, 2.85, 2.85, GND18, 13); Y = flach(k, (-.15, 0, -.4), 1.75, 1.3, .85, LEHM, .1, 0, 3); treppe(k, (.95, 0, .1), 5, .26, 0, LEHM2, .16, .17)
    [k.rod(HOLZ3, (x, Y, z), (x, Y + .5, z), .02, 3) for x in (-.85, .4) for z in (-.9, -.2)]; awn(k, (-.22, Y + .52, -.95), 1.35, .8, .06, 4, T, KALK); krug(k, (-.8, 0, .75), 1.0); ofen(k, (-.3, 0, .95)); palm(k, (1.05, 0, .95), .75)
def home_1b(k):                                                         # Hofhaus: Lehmhaus, Hofmauer, Palme, Brotofen, Ziegen
    yard(k, 2.85, 2.85, GND18, 13); flach(k, (-.3, 0, -.65), 1.85, .95, .8, LEHM, .1, 0, 3); zaun(k, [(-1.3, -.15), (-1.3, 1.25), (-.2, 1.25)], .45); zaun(k, [(.4, 1.25), (1.3, 1.25), (1.3, -.15)], .45)
    palm(k, (.85, 0, .35), .85); ofen(k, (-.85, 0, .55)); krug(k, (-.55, 0, .85), .9); k.blob(0x8a7a6a, (.2, .2, .55), (.1, .09, .15), 1, .1); [k.rod(0x3a3430, (.2 + x, 0, .55 + z), (.2 + x, .14, .55 + z), .015, 4) for x in (.05, -.05) for z in (.08, -.08)]
def home_1c(k):                                                         # Zwei Räume mit Kornkuppeln, Taubenturm
    yard(k, 2.85, 2.85, GND18, 13); flach(k, (-.35, 0, -.45), 1.5, 1.2, .8, LEHM, .1, 0, 2); [kuppel(k, (x, 0, z), .26, (KALK, LEHM3)[i]) for i, (x, z) in enumerate(((.85, -.75), (.95, -.1)))]
    with k.at((.85, 0, .75)): lat(k, [(.22, 0), (.2, .6), (.12, 1.0), (.02, 1.1)], [LEHM3, LEHM, KALK], 8); [k.rod(HOLZ3, (math.sin(a) * .2, .3 + .2 * (i % 2), math.cos(a) * .2), (math.sin(a) * .3, .3 + .2 * (i % 2), math.cos(a) * .3), .012, 3) for i, a in enumerate((0, 1.2, 2.4, 3.6, 4.8))]
    krug(k, (-.85, 0, .8), 1.0); sack(k, (-.5, 0, .9), 0xe6d8b0, .9)
def home_2a(k):                                                         # weiß verputztes Stadthaus, zwei Geschosse, Windfänger, Dachgarten
    yard(k, 2.9, 2.9, GND18, 13); Y = flach(k, (-.1, 0, -.55), 1.8, 1.3, 1.25, KALK, .1, 0, 3, True, False)
    [fq(k, [(x - .07, .95, .1 + .002), (x + .07, .95, .1 + .002), (x + .07, 1.07, .1 - .003), (x - .07, 1.07, .1 - .003)], (0, 0, 1), 0x2a1e16) for x in (-.6, -.1, .4)]; k.box(T, (-.1, .85, .12), (1.7, .05, .02), b=0, m='t')
    windfang(k, (-.6, Y, -.8)); [k.box(0x7a5a3a, (x, Y, -.25), (.3, .12, .22), b=0) for x in (.25, .6)]; [k.blob(PAP, (x, Y + .17, -.25), (.12, .1, .1), 1, .1) for x in (.25, .6)]; treppe(k, (1.0, 0, .3), 5, .24, 0, KALK2, .24, .17)
    palm(k, (-1.0, 0, .85), .9); vorrat(k, (.2, 0, .9), 2); licht(k, (.75, 0, 1.05), .7)
def home_2b(k):                                                         # Villa mit Säulenvorhalle, Becken und Palmen
    yard(k, 2.9, 2.9, GND18, 13); flach(k, (0, 0, -.75), 2.2, 1.0, .95, KALK, .1, 0, 3, False, True); dach(k, 1, (0, 0, .15), 1.7, .6, .8)
    fq(k, [(-.18, 0, -.24), (.18, 0, -.24), (.18, .6, -.24), (-.18, .6, -.24)], (0, 0, 1), 0x2a1e16); k.box(T, (0, .66, -.24), (.5, .06, .03), b=0, m='t'); fahne(k, (-1.2, 0, 1.15), 1.4, .34, .66); becken(k, (-.45, 0, .95), .7, .45); palm(k, (-1.15, 0, .65), .8); palm(k, (1.1, 0, .9), .85); krug(k, (.45, 0, .95), .9)
def home_2c(k):                                                         # Gehöft hinter Mauer mit kleinem Pylontor, Kornkuppeln, Haus mit Gesims
    yard(k, 2.9, 2.9, GND18, 13); flach(k, (-.35, 0, -.75), 1.8, .95, .9, KALK, .1, 0, 3, True, True); zaun(k, [(-1.35, .35), (-1.35, 1.3), (-.4, 1.3)], .5); zaun(k, [(.4, 1.3), (1.35, 1.3), (1.35, .35)], .5)
    pylon(k, (0, 0, 1.3), .95, .28, .72, 0, False); [kuppel(k, (x, 0, z), .25, (KALK, LEHM3)[i]) for i, (x, z) in enumerate(((.95, -.85), (1.0, -.25)))]; palm(k, (-.9, 0, .55), .8); ofen(k, (.75, 0, .55))
# ---------- Monument ----------
def uniq(k):                                                            # Monument: Pyramide mit goldener Spitze, zwei Obelisken, Sphinx, Prozessionsweg
    base(k); k.box(KALK3, (0, 0, -.6), (3.4, .1, 2.9), b=0)
    with k.at((0, .1, -.85)):
        a, h = 1.25, 1.55; V = [(-a, 0, a), (a, 0, a), (a, 0, -a), (-a, 0, -a), (0, h, 0)]; k.add(V, [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], mix(KALK, 0xf8f0d8, .5), jit=.02)
        t = .82; k.add([(x * (1 - t), h * t, z * (1 - t)) for x, _, z in V[:4]] + [(0, h + .005, 0)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], GOLD, jit=0)
        for i in range(1, 6): t = i / 6.2; q = a * (1 - t); fq(k, [(-q, h * t, q + .006), (q, h * t, q + .006), (q * .995, h * t + .012, q * .995 + .006), (-q * .995, h * t + .012, q * .995 + .006)], (0, .4, 1), KALK3)
        fq(k, [(-a * .5, h * .02, a * .99), (a * .5, h * .02, a * .99), (a * .44, h * .1, a * .89), (-a * .44, h * .1, a * .89)], (0, .4, 1), T, 't'); fq(k, [(-.12, 0, a + .005), (.12, 0, a + .005), (.12, .3, a * .77), (-.12, .3, a * .77)], (0, .4, 1), 0x2a1e16)
    for g in (1, -1): obelisk(k, (g * .9, 0, .9), 2.0); sphinx(k, (g * 1.75, 0, .9), .85, 0); licht(k, (g * .45, 0, 1.6), .85); fahne(k, (g * 1.9, 0, -1.9), 2.0)
    [k.box(KALK2, (0, 0, .5 + i * .3), (.55, .03, .26), b=0) for i in range(5)]; k.mark('spots', (0, 0, 1.75), PI)
# ---------- eigene Bauten ----------
def b_temple(k, l):                                                     # Stufe 0: Schrein mit Pylonfront, Opfertisch, zwei Sphingen; Stufe 1: Tempel mit Pylon, Säulenhof, Obelisken
    base(k)
    if l:
        Y = flach(k, (0, 0, -1.55), 2.6, 1.0, 1.1, KALK, .1, 0, 0, False, True); flg(k, (0, .85, -1.03), 1.0)
        for i in range(4): saeule(k, (-1.05 + i * .7, 0, -.75), 1.0, .08, 'papyrus')
        kehle(k, (0, 1.05, -.8), 2.5, .3, .1, .05, .3); pylon(k, (0, 0, .2), 2.9, .55, 1.4); [obelisk(k, (g * .55, 0, 1.25), 1.7) for g in (1, -1)]
    else:
        pylon(k, (0, 0, -1.15), 2.2, .5, 1.05, 0, True); k.box(KALK3, (0, 0, -1.65), (1.3, .7, .6), b=0); kehle(k, (0, .7, -1.65), 1.25, .55, .08, .04, .25)
        k.box(KALK2, (0, 0, .25), (.7, .32, .42), b=.02); [k.box(c, (-.2 + i * .2, .32, .25), (.12, .06, .12), b=0) for i, c in enumerate((0xc8883a, PAP, 0xe8a030))]
    [sphinx(k, (g * 1.35, 0, .75 if not l else 1.0), .75, 0) for g in (1, -1)]; [licht(k, (g * .75, 0, 1.45 if not l else 1.65), .9) for g in (1, -1)]; [fahne(k, (g * 1.98, 0, 1.95), 1.9 + .2 * l) for g in (1, -1)]; [palm(k, (g * 1.9, 0, -.9), 1.0) for g in (1, -1)]
    k.mark('spots', (0, 0, 1.55), PI)
def zinnen(k, w, d, y, c=LEHM3):
    """Gerundete Zinnen auf einem Rechteck"""
    for (L, q, rot) in ((w, d, 0), (d, w, 1)):
        n = max(2, round(L / .3))
        for g in (1, -1):
            for i in range(n):
                x = -L / 2 + L * (i + .5) / n; P = (x, y, g * q / 2) if not rot else (g * q / 2, y, x); k.box(c, P, (.14, .12, .1) if not rot else (.1, .12, .14), b=0); k.cyl(c, (P[0], y + .12, P[2]), .07, .06, 6, .5)
def b_tower(k, l):                                                      # Lehmturm mit Rundzinnen; Stufe 1 Kalkstein mit Gesims, Wimpel, Signalfeuer
    base(k, 2.85, 2.85, 10); h = 2.1 if l else 1.5; c = KALK if l else LEHM
    block(k, (0, 0, -.1), 1.25, 1.25, h, c, .1); [k.box(mix(c, 0x000000, .15), (0, y, -.1), (1.25 - y * .16, .03, 1.25 - y * .16 + .005), b=0) for y in (h * .3, h * .62)]; fq(k, [(-.06, h * .75, .465), (.06, h * .75, .465), (.06, h * .88, .462), (-.06, h * .88, .462)], (0, 0, 1), 0x2a1e16)
    if l: kehle(k, (0, h, -.1), 1.05, 1.05, .12, .07, .26); k.box(T, (0, h * .45, .45), (.6, .14, .03), (0.1, 0, 0), b=0, m='t'); licht(k, (0, h + .13, -.1), 1.0); [k.rod(HOLZ, (g * .35, h + .1, .3), (g * .35, h + 1.0, .3), .02, 4) for g in (1, -1)]; [flag(k, (g * .35, h + .9, .3), .4, .1, 'pennant') for g in (1, -1)]
    else: zinnen(k, 1.05, 1.05, h, LEHM3); k.add([(-.52, h, .43), (.52, h, .43), (.52, h, -.63), (-.52, h, -.63)], [(0, 1, 2, 3)], LEHM2)
    fq(k, [(-.18, 0, .53), (.18, 0, .53), (.18, .55, .5), (-.18, .55, .5)], (0, 0, 1), 0x2a1e16); treppe(k, (0, 0, .85), 3, .4, 0, LEHM2, .06, .12)
    fahne(k, (-1.15, 0, .95), 1.5 + .2 * l, .38, .75); vorrat(k, (1.0, 0, .85), 2, .9); palm(k, (-1.05, 0, -1.0), .8); k.mark('spots', (0, h + .05, -.1), 0)
def b_castle(k, l=0):                                                   # Grenzfestung: Lehmmauern mit Bastionen und Rundzinnen, Pylontor, Kommandantenhaus, Kornkuppeln
    base(k, 5.8, 5.8, 16); Z = 2.45; H = 1.0
    for q in range(4):
        with k.at((0, 0, 0), q * PI / 2):
            for a, b in (((-Z, Z),) if q else ((-Z, -.75), (.75, Z))):
                L = b - a; k.box(LEHM, ((a + b) / 2, 0, Z), (L + .3, H, .3), b=0); k.box(LEHM2, ((a + b) / 2, H * .45, Z + .155), (L + .3, .03, .005), b=0); n = max(2, round(L / .3)); [(k.box(LEHM3, (a + L * (i + .5) / n, H, Z + .1), (.14, .12, .1), b=0), k.cyl(LEHM3, (a + L * (i + .5) / n, H + .12, Z + .1), .07, .06, 6, .5)) for i in range(n)]
                [block(k, (x, 0, Z + .1), .4, .35, H + .1, LEHM3, .04) for x in [a + L * (i + .5) / 3 for i in range(3)] if L > 1.5]
    for a in (1, -1):
        for b in (1, -1): block(k, (a * Z, 0, b * Z), .8, .8, 1.45, LEHM3, .08); zinnen(k, .62, .62, 1.45, LEHM3) if False else k.box(T, (a * Z, 1.2, b * Z + .36), (.5, .12, .02), b=0, m='t'); kehle(k, (a * Z, 1.45, b * Z), .64, .64, .1, .05, .32, LEHM3, False)
    pylon(k, (0, 0, Z), 2.1, .7, 1.6)
    Y = flach(k, (0, 0, -.9), 2.4, 1.3, 1.15, KALK, .1, 0, 4, True, True); windfang(k, (-.7, Y, -1.1)); [kuppel(k, (x, 0, -1.65), .3) for x in (-1.7, 1.7)]; [saeule(k, (g * .6, 0, .05), .95, .07, 'papyrus') for g in (1, -1)]; kehle(k, (0, 1.0, -.2), 1.5, .5, .08, .04, .3)
    [palm(k, (g * 1.75, 0, .55), 1.0) for g in (1, -1)]; [licht(k, (g * .9, 0, 1.4), 1.0) for g in (1, -1)]; [fahne(k, (g * 1.6, 0, 1.75), 2.2) for g in (1, -1)]; k.mark('spots', (0, 0, 2.95), PI)
def nilboot(k, p, s=1., ry=0, segel=True):
    """Holzboot mit hochgezogenen Papyrusenden und Rahsegel"""
    with k.at(p, ry, s):
        boat(k, (0, 0, 0), .8, .26, .2, PI / 2, HOLZ2, 9, .7, .3); [k.tube(PAP, [(0, .14, e * .76), (0, .3, e * .9), (0, .42, e * .86)], [.035, .03, .02], 4) for e in (1, -1)]; [k.cone(0x6aa860, (0, .42, e * .86), .05, .08, 5) for e in (1, -1)]; [k.box(T, (g * .21, .13, 0), (.015, .04, 1.0), b=0, m='t') for g in (1, -1)]
        k.box(KALK, (0, .1, -.35), (.3, .16, .26), b=0); k.box(T, (0, .26, -.35), (.34, .03, .3), b=0, m='t')
        if segel: k.rod(HOLZ3, (0, .05, .1), (0, 1.1, .1), .02, 4); [k.rod(HOLZ2, (-.36, y, .12), (.36, y, .12), .015, 3) for y in (1.0, .45)]; [fq(k, [(-.34, .98, .13), (.34, .98, .13), (.34, .47, .17), (-.34, .47, .17)], (0, 0, e), T if e > 0 else KALK, 't' if e > 0 else 'v') for e in (1, -1)]
def b_harbor(k, l=0):                                                   # Kai aus Kalkstein, Lagerhaus mit Gesims, Nilboot mit Segel, Papyrusbündel, Palmen
    seewasser(k, F)
    with k.at((0, 0, -1.5)): base(k, 4.42, 2.95, 16)
    c, c2 = KALK2, KALK3; quay(k, -2.22, .45, -.6, .62, .22, c, c2); quay(k, 1.5, 2.22, -.6, .62, .22, c, c2); jetty(k, -2.2, -1.42, .62, 3.0, 1); jetty(k, 1.54, 2.2, .62, 3.0, 1)
    flach(k, (-1.0, 0, -1.85), 2.1, 1.25, 1.0, LEHM, .1, 0, 3, True, True); slipway(k, 1.05, -2.6, .95, .95, False); nilboot(k, (1.05, .27, -1.4), .9, 0, False); nilboot(k, (-1.0, -.18, 1.85), 1.0, 0, True)
    [k.cyl(mix(0xc8b070, 0x8aa050, k.R()), (1.75 + i * .2, .3, .7 + (i % 2) * .15), .08, .5, 6, .8, (PI / 2, .3, 0)) for i in range(3)]; [krug(k, (x, .22, z), .9) for x, z in ((1.85, .0), (2.05, .2), (1.7, .25))]; palm(k, (-2.0, 0, -.9), .9)
    [fahne(k, (x, 0, z), 1.8, .44, .88) for x, z in ((-.02, -.8), (2.06, -.82))]; licht(k, (1.87, .22, 2.75), .7); k.mark('spots', (-.6, .22, .3), 0)
# ---------- Mauern und Tor ----------
def walls_c(k):
    k.ao = .6; block(k, (0, 0, 0), .62, .62, 1.0, LEHM3, .05); [k.box(LEHM2, (0, y, 0), (.62 - y * .1, .025, .62 - y * .1 + .002), b=0) for y in (.35, .7)]; kehle(k, (0, 1.0, 0), .5, .5, .1, .05, .25, KALK2); k.box(T, (0, .78, 0), (.6, .1, .6), b=0, m='t'); k.cone(GOLD, (0, 1.1, 0), .06, .14, 4)
def walls_a(k, x0=0., w=.75):
    k.ao = .6
    with k.at((x0 + w / 2, 0, 0)):
        block(k, (0, 0, 0), w + .02, .44, .72, LEHM, .03); [k.box(LEHM2, (0, .3, g * .2), (w, .025, .01), b=0) for g in (1, -1)]; n = max(2, round(w / .25)); [(k.box(LEHM3, (-w / 2 + w * (i + .5) / n, .72, 0), (.14, .12, .3), b=0), k.cyl(LEHM3, (-w / 2 + w * (i + .5) / n, .84, 0), .07, .06, 6, .5)) for i in range(n)]
        [k.box(T, (0, .55, g * .195), (w, .08, .01), b=0, m='t') for g in (1, -1)]
def gates(k):
    base(k, 4.4, 1.4, 11); k.ao = .9
    for s in (1, -1):
        with k.at((s * 1.955, 0, 0)): walls_a(k, -.295, .59)
    for s in (1, -1):
        with k.at((s * 1.22, 0, 0)):
            block(k, (0, 0, 0), .84, 1.15, 1.7, KALK, .1); kehle(k, (0, 1.7, 0), .64, .95, .13, .07, .26); [fq(k, [(-.3, .8, g * .53), (.3, .8, g * .53), (.28, 1.35, g * .51), (-.28, 1.35, g * .51)], (0, .2, g), T, 't', jit=0) for g in (1, -1)]
            [(k.rod(HOLZ, (x, 0, .62), (x, 2.4, .62), .028, 5, .7), flag(k, (x, 2.25, .62), .45, .12, 'pennant')) for x in (-.2 * s,)]
    k.box(KALK2, (0, 1.4, 0), (1.7, .3, .8), b=0); kehle(k, (0, 1.7, 0), 1.6, .7, .1, .05, .26); flg(k, (0, 1.55, .42), .9)
    with k.part('door', (0, 0, 0)):
        for g in (1, -1):
            with k.at((g * .38, 0, 0)): k.box(HOLZ2, (0, 0, 0), (.74, 1.36, .08), b=0); [k.box(BRONZE, (0, y, .045), (.7, .06, .01), b=0) for y in (.2, .65, 1.1)]; [k.ball(BRONZE, (x, y, .05), .02, 0) for x in (-.25, 0, .25) for y in (.42, .88)]
D.K[F] = sys.modules[__name__]
ALL = D.alle(F, globals())
