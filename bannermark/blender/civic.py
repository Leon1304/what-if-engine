# Neue Bauten je Baustil s = 0…5: Vorposten, Wirtshaus, Viehweide, Windmühle, Leuchtturm, Pulvermühle. Dazu für alle gleich: Brunnen, Spieße, Fußangeln, Fallgrube, Pechkessel, Rind.
# Stile: 0 Fachwerk und Naturstein · 1 Lehm und Kalkstein · 2 Zelte, Grasgeflecht, Fell · 3 Pfahlbau, Blattdächer, behauener Stein · 4 Säulen, Putz, rote Ziegel · 5 geschwungene Ziegeldächer, Holzständer, Papierfenster
# Aufbau: Werkzeuge für alle · je Stil Baukasten und sechs Bauten · Kleinbauten · Rind · ALL
from nations import *
import empires as E
from sea import body_
from kit import rot
from mathutils import Matrix
CRM, TAN, RUST, OCK, ROT, GELB = 0xeadcbc, 0xd0ae7a, 0xa8452e, 0xd48e36, 0xc8382a, 0xf2c23a
WAS, WAS2, HEU, DUNK, WEISS = 0x3f8fae, 0x7cc4d8, 0xd6b45c, 0x241a14, 0xfbf4e4
# ====================================================================== Werkzeuge für alle
def lage(k, P, rows, s, c, c2, o=.014, gap=.022, jit=.06):
    """Einzelne Quader auf der Viereckfläche P (unten links, unten rechts, oben rechts, oben links, von außen gesehen), je Stein zwei Dreiecke"""
    A, B, C, D = map(V3, P); n = (B - A).cross(D - A).normalized() * o; L, H = (B - A).length, (D - A).length; q = lambda u, v: tuple((A * (1 - u) + B * u) * (1 - v) + (D * (1 - u) + C * u) * v + n); m = max(1, round(L / s)); g, h = gap / L / 2, gap / H / 2
    for j in range(rows):
        e = j % 2 and m > 1; U = [0.] + [(i + (.5 if e else 1)) / m + k.R(-.1, .1) / m for i in range(m if e else m - 1)] + [1.]
        for a, b in zip(U, U[1:]): k.add([q(a + g, j / rows + h), q(b - g, j / rows + h), q(b - g, (j + 1) / rows - h), q(a + g, (j + 1) / rows - h)], [(0, 1, 2, 3)], mix(c, c2, k.R()), jit=jit)
def mw(k, p, w, h, d, c, c2, rows=4, s=.4, t=1., ry=0, sides=(0, 1, 3), fug=.64):
    """Quadermauerwerk auf allen Seiten, oben um den Anteil t schmaler"""
    with k.at(p, ry):
        fru(k, tint(c, fug), (0, 0, 0), w, h, d, t)
        for q in sides:
            W, D = (w / 2, d / 2) if q % 2 == 0 else (d / 2, w / 2)
            with k.at((0, 0, 0), q * PI / 2): lage(k, ((-W, 0, D), (W, 0, D), (W * t, h, D * t), (-W * t, h, D * t)), rows, s, c, c2)
def rmw(k, p, r0, r1, h, n, c, c2, rows=6, fug=.64, o=.014, g=.022, band=None, ph=None, cap=True):
    """Rundes Mauerwerk: je Feld ein ganzer oder zwei halbe Steine im Wechsel; band(reihe) → andere Farbe"""
    ph = -PI / n if ph is None else ph; q = lambda a, y: tuple(V3((math.sin(a), 0, math.cos(a))) * ((r0 + (r1 - r0) * y / h)) + V3((0, y, 0)))
    with k.at(p):
        lat(k, [(r0 - o, 0), (r1 - o, h)], tint(c, fug), n, ph=ph, cap=tint(c, .9) if cap else False)
        for j in range(rows):
            own = band and band(j); y0, y1 = h * j / rows + g / 2, h * (j + 1) / rows - g / 2
            for i in range(n):
                a, b = ph + i / n * TAU, ph + (i + 1) / n * TAU; A, B, C, D = (V3(q(*e)) for e in ((a, y0), (b, y0), (b, y1), (a, y1))); L = (B - A).length; u = [(g / L / 2, .5 - g / L / 2), (.5 + g / L / 2, 1 - g / L / 2)] if (i + j) % 2 else [(g / L / 2, 1 - g / L / 2)]
                for s, t in u: k.add([tuple(A.lerp(B, s)), tuple(A.lerp(B, t)), tuple(D.lerp(C, t)), tuple(D.lerp(C, s))], [(0, 1, 2, 3)], own or mix(c, c2, k.R()), mt(own) if own else 'v', jit=.02 if own else .06)
def zwei(k, P, c=T, jit=.02):
    """Tuchstück aus Punkten, von beiden Seiten sichtbar"""
    q = tuple(range(len(P))); k.add(P, [q, q[::-1]], c, mt(c), jit=jit)
def humpen(k, p, s=1., c=0xb98a4e, f=WEISS): lat(k, [(.036, 0), (.04, .085)], c, 5, p, k.R(), f, s=s)
def tisch(k, p, ry=0, w=.74, d=.36, h=.3, c=WOOD2, c2=WOOD, mug=3, bank=True, tuch=True):
    """Tisch mit zwei Bänken, Läufer in Spielerfarbe und Humpen"""
    with k.at(p, ry):
        [bx(k, tint(c, q), (0, h - .045, e * d / 4), (w, .045, d / 2 * .95)) for e, q in ((1, 1.1), (-1, .96))]; [bx(k, tint(c2, .8), (e * w * .34, 0, 0), (.06, h - .04, d * .7)) for e in (1, -1)]; tuch and qz(k, T, (0, h + .004, 0), (w * .3, d))
        bank and [(bx(k, c2, (0, .15, e * (d / 2 + .16)), (w * .95, .04, .13)), bx(k, tint(c2, .7), (0, 0, e * (d / 2 + .16)), (w * .62, .15, .06))) for e in (1, -1)]; [humpen(k, (-w * .36 + i * w * .72 / max(1, mug - 1), h, (-1) ** i * d * .2)) for i in range(mug)]
def emblem(k, art, s=1.):
    """Wirtshauszeichen auf einer Tafel (Blick +z): krug, horn, schale, flasche, kanne"""
    W = lambda P, c=0xfff0c2, z=0.: k.add([(x * s, y * s, z) for x, y in P], [tuple(range(len(P)))], c, jit=0)
    if art == 'krug': W([(-.09, -.12), (.07, -.12), (.08, .09), (-.1, .09)]); W([(.07, -.07), (.15, -.04), (.15, .05), (.08, .07), (.08, .04), (.12, .025), (.12, -.02), (.075, -.035)]); W([(-.12, .08), (.1, .08), (.12, .13), (.04, .17), (-.05, .155), (-.13, .15)], WEISS, .004)
    elif art == 'kanne': W([(-.09, -.13), (.07, -.13), (.1, -.04), (.06, .06), (-.08, .06), (-.12, -.04)]); W([(-.1, -.07), (-.2, .06), (-.165, .085), (-.09, .01)]); W([(-.08, .068), (.06, .068), (.02, .11), (-.04, .11)], GOLD); W([(-.03, .112), (.01, .112), (-.01, .16)], GOLD); W([(.08, .03), (.17, .06), (.15, .025), (.085, -.005)]); W([(.17, .06), (.16, -.08), (.135, -.06), (.14, .04)][::-1]); W([(.16, -.08), (.085, -.1), (.09, -.07), (.135, -.06)][::-1])
    elif art == 'horn': W([(-.16, .1), (-.02, .13), (.02, .02), (-.08, -.03)][::-1]); W([(-.08, -.03), (.02, .02), (.12, .0), (.16, .12), (.17, -.02), (.08, -.11), (-.03, -.1)][::-1]); W([(-.17, .08), (-.17, .12), (-.02, .155), (-.01, .115)][::-1], GOLD, .004)
    elif art == 'schale': W([(-.15, .0), (-.1, -.1), (.1, -.1), (.15, .0)]); W([(-.15, .0), (.15, .0), (.08, .07), (-.08, .07)], GOLD, .003); [W([(x, .08), (x + .025, .08), (x + .045, .17)], WEISS) for x in (-.07, -.01, .05)]
    else: W([(-.07, -.13), (.07, -.13), (.09, -.02), (.03, .06), (-.03, .06), (-.09, -.02)]); W([(-.03, .06), (.03, .06), (.05, .14), (-.05, .14)]); W([(-.085, -.07), (.085, -.07), (.088, -.03), (-.088, -.03)], GOLD, .004)
def tafel(k, p, art, ry=0, w=.5, h=.5, rim=GOLD, two=True):
    """Hängetafel in Spielerfarbe mit Wirtshauszeichen, p = Mitte oben"""
    with k.at(p, ry):
        bx(k, rim, (0, -h, 0), (w, h, .05))
        for e in (1, -1) if two else (1,):
            with k.at((0, -h / 2, 0), 0 if e > 0 else PI): qd(k, T, (0, -h / 2 + .035, .028), (w - .07, h - .07)); k.st.append(k.st[-1] @ Matrix.Translation((0, 0, .034))); emblem(k, art, w * 1.9); k.st.pop()
def ausleger(k, p, art, h=1.35, ry=0, c=WOOD, w=.52):
    """Wirtshausschild am freistehenden Pfosten mit Ausleger"""
    with k.at(p, ry): bx(k, STONE3, (0, 0, 0), (.2, .1, .2)); bx(k, c, (0, 0, 0), (.1, h, .1)); bx(k, c, (w * .5, h - .12, 0), (w + .3, .07, .07)); k.beam(c, (.03, h - .42, 0), (w * .5, h - .12, 0), .05, .05, 0); [k.rod(IRON, (w * .62 + e * w * .3, h - .2, 0), (w * .62 + e * w * .3, h - .1, 0), .015, 3) for e in (1, -1)]; tafel(k, (w * .62, h - .18, 0), art, 0, w, w); lat(k, [(.075, 0), (0, .1)], GOLD, 4, (0, h, 0), PI / 4)
def liegfass(k, p, ry=0, s=1., c=WOOD):
    """Liegendes Fass, Boden nach vorn (+z), mit Zapfhahn"""
    with k.at(p, ry, s): lat(k, [(.12, 0), (.155, .12), (.165, .2), (.155, .28), (.12, .4)], [c, IRON, c, c], 8, (0, .16, -.2), cap=DARK, rx=PI / 2); bx(k, GOLD, (0, .06, .2), (.03, .03, .07)); [bx(k, DARK, (0, 0, z), (.3, .05, .06)) for z in (.1, -.12)]
def pfass(k, p, s=1., ry=None, c=0x9a6a3c):
    """Pulverfass: roter Anstrich mit gelbem Ring als Warnung"""
    lat(k, [(.1, 0), (.132, .1), (.14, .16), (.132, .24), (.1, .34)], [c, ROT, GELB, ROT], 7, p, k.R() if ry is None else ry, 0x4a2c1c, s=s)
def warn(k, p, ry=0, s=.4, pole=None, c=GELB):
    """Warntafel: gelbe Raute mit roter Flamme; pole = Höhe eines eigenen Pfostens"""
    with k.at(p, ry):
        if pole: bx(k, DARK, (0, -p[1], -.04), (.06, pole + s * .6, .05))
        q = s * .7; k.add([(0, -q, .0), (q, 0, .0), (0, q, .0), (-q, 0, .0), (0, -q, .035), (q, 0, .035), (0, q, .035), (-q, 0, .035)], [(4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (3, 2, 1, 0)], ROT, jit=.02); z = .04; q *= .8; k.add([(0, -q, z), (q, 0, z), (0, q, z), (-q, 0, z)], [(0, 1, 2, 3)], c, jit=.02); F = [(-.17, -.3), (.17, -.3), (.24, -.05), (.12, .1), (.08, .0), (.02, .34), (-.12, .1), (-.2, .05), (-.24, -.1)]; k.add([(x * q * 1.35, y * q * 1.35, z + .006) for x, y in F], [tuple(range(9))], ROT, jit=0)
def feu(k, p, s=1., topf=False):
    """Feuerstelle im Steinkreis; topf = Kessel am Dreibein"""
    with k.at(p, 0, s):
        lat(k, [(.2, 0), (.17, .02)], 0x2a211c, 7); [bx(k, mix(STONE, STONE3, k.R()), (math.cos(i / 7 * TAU) * .21, 0, math.sin(i / 7 * TAU) * .21), (.12, .08, .1), (0, k.R(0, 3), 0)) for i in range(7)]; [k.rod(BARK, (math.cos(a) * .16, .02, math.sin(a) * .16), (-math.cos(a) * .04, .17, -math.sin(a) * .04), .028, 3) for a in (0, 1.6, 3.1, 4.7)]; k.ball(EMBER, (0, .05, 0), .085, 0, .2, m='g'); k.mark('fire', (0, .06, 0))
        if topf: [k.rod(WOOD, (math.sin(a) * .3, 0, math.cos(a) * .3), (0, .66, 0), .018, 3) for a in (.5, 2.6, 4.7)]; k.rod(IRON, (0, .64, 0), (0, .4, 0), .008, 3); lat(k, [(.05, .2), (.12, .26), (.11, .4)], IRON, 7, cap=0x8a4a2a)
def heug(k, p, ry=0, s=1.):
    """Heuballen"""
    with k.at(p, ry, s): bx(k, HEU, (0, 0, 0), (.44, .27, .29)); [bx(k, 0x8a6a30, (x, -.004, 0), (.025, .28, .3)) for x in (-.12, .12)]
def heuh(k, p, s=1., ry=None):
    """Heuhaufen mit Stange"""
    lat(k, [(.36, 0), (.38, .16), (.26, .4), (0, .62)], [tint(HEU, .9), HEU, tint(HEU, 1.1)], 9, p, k.R(0, 3) if ry is None else ry, jit=.1, s=s); k.rod(WOOD, (p[0], p[1] + .5 * s, p[2]), (p[0] + .02, p[1] + .8 * s, p[2]), .02, 4)
def raufe(k, p, ry=0, w=.9, c=WOOD):
    """Heuraufe: zwei schräge Leiterwände voll Heu"""
    with k.at(p, ry): [k.beam(c, (e * w / 2, 0, g * .22), (e * w / 2, .42, -g * .1), .05, .05, 0) for e in (1, -1) for g in (1, -1)]; k.add([(-w / 2, .17, .03), (w / 2, .17, .03), (w / 2, .5, .24), (-w / 2, .5, .24), (-w / 2, .17, -.03), (w / 2, .17, -.03), (w / 2, .5, -.24), (-w / 2, .5, -.24), (-w / 2 + .06, .6, 0), (w / 2 - .06, .6, 0)], [(0, 1, 2, 3), (5, 4, 7, 6), (3, 2, 9, 8), (6, 7, 8, 9), (1, 5, 6, 2), (2, 6, 9), (4, 0, 3, 7), (7, 3, 8)], HEU, jit=.1); [k.rod(tint(c, 1.15), (x, .14, g * .05), (x, .52, g * .27), .014, 3) for g in (1, -1) for x in [-w / 2 + w * (i + .5) / 5 for i in range(5)]]
def trog(k, p, ry=0, l=1., w=.32, h=.24, c=WOOD, rim=None, fill=WAS):
    """Tränke: Wände mit Stärke, Wasser liegt tiefer"""
    with k.at(p, ry): [bx(k, c, (0, 0, e * (w / 2 - .03)), (l, h, .06)) for e in (1, -1)]; [bx(k, rim or tint(c, .85), (e * (l / 2 - .03), 0, 0), (.07, h + .03, w + .04)) for e in (1, -1)]; qz(k, fill, (0, h - .05, 0), (l - .1, w - .1)); qz(k, WAS2, (-l * .12, h - .044, .02), (l * .4, .03))
def eimer(k, p, s=1., c=WOOD, f=WAS): lat(k, [(.07, 0), (.095, .14)], c, 6, p, k.R(), f, s=s)
def msack(k, p, s=1.): sck(k, p, s, 0xeee2c8)
def mstein(k, p, r=.3, ry=0, rx=0):
    """Mühlstein mit Loch und Rillen"""
    with k.at(p, ry, 1, rx): lat(k, [(r, 0), (r, .1)], STONE2, 10, cap=0xc9c4b8); [qz(k, STONE3, (0, .104 + i * .002, 0), (r * 1.7, .025) if i == 0 else (.025, r * 1.7)) for i in range(2)]; lat(k, [(r * .24, .1), (r * .24, .112)], DARK, 6, cap=DUNK)
def wrad(k, p, r=.62, w=.3, n=10, spd=.9, c=WOOD, c2=WOOD2, eim=None):
    """Mühlrad als eigenes Teil »wheel«, dreht um x; eim = Farbe von Schöpfkästen"""
    with k.part('wheel', p, [spd, 0, 0]):
        P = lambda i, q, x: (x, math.cos(i / n * TAU) * q, math.sin(i / n * TAU) * q)
        for x in (-w / 2, w / 2):
            for i in range(n): V = [P(i, r, x), P(i + 1, r, x), P(i + 1, r * .8, x), P(i, r * .8, x)]; s = .022; k.add([(a + e * s, b, d) for e in (1, -1) for a, b, d in V], [(0, 1, 2, 3)[::-1], (4, 5, 6, 7), (0, 4, 5, 1)[::-1], (3, 2, 6, 7)[::-1]], mix(c, c2, (i % 2) * .5), jit=.04)
            [k.beam(tint(c, .85), P(i, r * .84, x), P(i + n / 2, r * .84, x), .05, .05, 0) for i in (0, n / 4)]
        for i in range(n):
            a = (i + .5) / n * TAU; bx(k, tint(c2, 1.08), (0, math.cos(a) * r * .9, math.sin(a) * r * .9), (w - .02, .03 if eim is None else .12, r * .3), (a - PI / 2, 0, 0))
        lat(k, [(.075, 0), (.075, w + .34)], IRON, 6, (-w / 2 - .17, 0, 0), cap=True, rz=-PI / 2)
def gerinne(k, p, w, d, c=STONE2, ry=0):
    """Mühlgraben mit Steinrand"""
    with k.at(p, ry): [bx(k, mix(c, STONE3, k.R(0, .6)), (e * (w / 2 + .04), 0, -d / 2 + d * (i + .5) / 5), (.14, .1 + .02 * (i % 2), d / 5 * .94)) for e in (1, -1) for i in range(5)]; qz(k, WAS, (0, .052, 0), (w, d)); [qz(k, WAS2, (x * w, .058, z * d), (.04, d * .22)) for x, z in ((-.2, -.2), (.15, .12), (-.05, .34))]
def stampf(k, p, ry=0, n=3, w=.95, h=1.0, c=WOOD, c2=CUT):
    """Stampfwerk: Nockenwelle hebt die Stößel über den Mörsern"""
    with k.at(p, ry):
        [bx(k, c, (e * w / 2, 0, 0), (.1, h, .12)) for e in (1, -1)]; [bx(k, c, (0, y, 0), (w + .1, .08, .14)) for y in (h * .55, h - .04)]; bx(k, tint(c, .8), (0, 0, .02), (w - .1, .2, .34)); k.rod(tint(c, 1.15), (-w / 2 - .12, h * .42, -.2), (w / 2 + .12, h * .42, -.2), .075, 6)
        for i in range(n): x = -w / 2 + w * (i + .5) / n; y = (.0, .16, .07)[i % 3]; bx(k, c2, (x, .32 + y, 0), (.085, h * .82, .085)); bx(k, IRON, (x, .22 + y, 0), (.11, .12, .11)); qz(k, 0x3c3a3a, (x, .204, .09), (.15, .13)); bx(k, tint(c, .9), (x, h * .42 - .02, -.12 - .02 * i), (.05, .05, .2))
def leit(k, a, b, w=.22, c=WOOD2):
    """Leiter aus dreikantigen Stangen"""
    n = max(3, round(math.dist(a, b) / .2)); [k.rod(c, (a[0] + e * w / 2, a[1], a[2]), (b[0] + e * w / 2, b[1], b[2]), .024, 3) for e in (1, -1)]; [k.rod(tint(c, .85), tuple(a[j] + (b[j] - a[j]) * i / n - (w / 2 if j == 0 else 0) for j in range(3)), tuple(a[j] + (b[j] - a[j]) * i / n + (w / 2 if j == 0 else 0) for j in range(3)), .017, 3) for i in range(1, n)]
def wag(k, p, ry=0, load=None, c=WOOD, s=1.):
    """Handkarren, sparsam; load = Farbe der Ladung (T = Plane in Spielerfarbe)"""
    with k.at(p, ry, s):
        bx(k, c, (0, .2, 0), (.74, .2, .42)); [k.rod(tint(c, 1.15), (.34, .24, e * .16), (.84, .04, e * .16), .025, 3) for e in (1, -1)]; qz(k, tint(c, .55), (0, .404, 0), (.66, .34))
        for e in (1, -1): lat(k, [(.2, 0), (.2, .05)], DARK, 9, (-.06, .2, e * .225 - (.05 if e < 0 else 0)), rx=PI / 2, cap=WOOD2)
        lat(k, [(.2, 0), (.0, .004)], WOOD2, 9, (-.06, .2, -.276), rx=-PI / 2)
        load is not None and k.add([(-.37, .38, .22), (.37, .38, .22), (.37, .38, -.22), (-.37, .38, -.22), (-.2, .56, .0), (.2, .56, .0)], [(0, 1, 5, 4), (2, 3, 4, 5), (1, 2, 5), (3, 0, 4)], load, mt(load), jit=.04)
def fleck(k, x, z, r, c, d=1., y=.05, n=7):
    """Flacher Bodenfleck (Trampelpfad, Grasbüschel, Lehm)"""
    f = k.R(0, 3); k.add([(x + math.sin(f + i / n * TAU) * r * k.R(.8, 1.15), y, z + math.cos(f + i / n * TAU) * r * d * k.R(.8, 1.15)) for i in range(n)], [tuple(range(n))], c, jit=.03)
def boden(k, w, d, c, n=15, tu=3, st=2, fl=4):
    """Boden mit helleren und dunkleren Flecken"""
    E.bod(k, w, d, c, n, tu, st); [fleck(k, k.R(-.36, .36) * w, k.R(-.1, .4) * d, k.R(.2, .42), tint(c, k.pick([1.24, 1.3, 1.05])), k.R(.6, 1), .046 + i * .003) for i in range(fl)]
def fluegel(k, p, f, spd=.55, hub=GOLD, r=.1):
    """Windrad als eigenes Teil »sails«, Drehpunkt auf der Achse, dreht um z; f zeichnet die Flügel"""
    with k.part('sails', p, [0, 0, spd]): f(); lat(k, [(r, -.1), (r * 1.05, .06), (r * .6, .14), (0, .2)], [DARK, hub, hub], 7, rx=PI / 2, cap=False)
def gitterfl(k, R, w=.36, n=4, a=.3, m=5, cs=(T, WEISS, T), c=WOOD, rim=WOOD2, taper=1., own=None):
    """Flügel mit Holm, Sprossen und Bespannung auf der Vorderseite der Sprossen"""
    for i in range(n):
        with k.at((0, 0, 0), 0, 1, 0, i / n * TAU + PI / n):
            bx(k, c, (0, 0, -.03), (.075, R, .06)); W = lambda y: w * (1 + (taper - 1) * (y - a) / (R - a)); [bx(k, rim, (W(y) / 2 * 1.0, y - .013, .0), (W(y) + .06, .026, .026)) for y in [a + (R - a - .02) * j / (m - 1) for j in range(m)]]; k.beam(rim, (W(a), a - .02, .012), (W(R), R, .012), .03, .03, 0); q = len(cs)
            for j in range(q): y0, y1 = a + (R - a - .02) * j / q, a + (R - a - .02) * (j + 1) / q; z = lambda y: .03 + .03 * (1 - y / R); zwei(k, [(.02, y0, z(y0)), (W(y0), y0, z(y0) + .035), (W(y1), y1, z(y1) + .035), (.02, y1, z(y1))], cs[(j + (i % 2 if own else 0)) % q])
def laterne(k, p, r, h, n=8, c=IRON):
    """Verglaste Laterne: leuchtende Scheiben, dunkler Fuß und Kranz, Feuer als Marke in der Mitte"""
    with k.at(p): lat(k, [(r * 1.12, 0), (r * 1.12, .07)], c, n, ph=PI / n, cap=True); lat(k, [(r, .07), (r, h * .5), (r, h)], [0xffb648, 0xffdf94], n, ph=PI / n, m='g', cap=False, jit=.02); [k.rod(c, (math.sin(a) * r * 1.02, .05, math.cos(a) * r * 1.02), (math.sin(a) * r * 1.02, h, math.cos(a) * r * 1.02), .018, 3) for a in [(i + .5) / n * TAU for i in range(n)]]; lat(k, [(r * 1.1, h - .02), (r * 1.1, h + .05)], c, n, ph=PI / n, cap=False); k.mark('fire', (0, h * .42, 0))
# ====================================================================== Stil 0: Fachwerk, Feldstein, Schindeln
def wn(k, *P, **kw): [wn0(k, p, r, **kw) for p, r in P]
def s0_tavern(k):                                                       # Gasthof: Steinstock mit Fachwerk, Querbau mit Schaugiebel, gestreiftes Vordach, Fassstapel
    boden(k, 4.45, 4.45, 0x9c8a62); z = -1.2; fs(k, (.25, 0, z), 3.3, .8, 1.45, n=15); fw(k, (.25, .8, z), 3.42, .75, 1.58, 5, sk=0, back=False); gab(k, (.25, 1.55, z), 3.38, 1.56, 1.1, CREAM); rf(k, SHI, (.25, 1.55, z), 3.42, 1.58, 1.1, .1, rows=4, tw=.36, band=lambda u, i: abs(u - .62) < .07 or abs(u - .9) < .07, eo=.1)
    fs(k, (-1.2, 0, -.55), 1.4, .8, 1.9, n=12); fw(k, (-1.2, .8, -.5), 1.54, .85, 2.0, 3, sk=0, back=False); gb0(k, (-1.2, 1.65, .5), 1.54, 1.25, crest=False); rf(k, SHI, (-1.2, 1.65, -.6), 1.8, 1.54, 1.25, .17, PI / 2, 5, .36, band=mid_(.16)); tafel(k, (-1.2, 2.45, .6), 'krug', 0, .5, .5, two=False)
    wn(k, ((-1.55, 1.05, .5), 0), ((-.85, 1.05, .5), 0), w=.26, h=.32, box=True); wn(k, ((.05, 1.02, z + .79), 0), ((.75, 1.02, z + .79), 0), ((1.45, 1.02, z + .79), 0), w=.26, h=.3); wn(k, ((1.45, .3, z + .73), 0), ((.7, .3, z + .73), 0), w=.3, h=.3, sh=None); wn(k, ((-1.93, .3, -.5), -PI / 2), ((1.98, 1.02, z), PI / 2), sh=None)
    dr0(k, (-1.2, .02, .4), 0, .5, .68, 0x8a3a2c, arch=True); dr0(k, (.05, .02, z + .73), 0, .42, .62); ch0(k, (1.45, 2.2, z - .35), .85, .3); awn(k, (.95, 1.22, z + .78), 2.1, .72, .22, 8); [k.rod(OAKB, (x, 0, z + 1.46), (x, .95, z + 1.46), .035, 5) for x in (.0, 1.9)]; [lamp(k, (x, .86, .42), 1.5) for x in (-1.62, -.78)]
    tisch(k, (.55, 0, -.05), 0); tisch(k, (1.5, 0, -.02), .1); tisch(k, (.2, 0, 1.1), -.35); tisch(k, (1.35, 0, 1.2), .3); ausleger(k, (-.55, 0, 1.75), 'krug', 1.45)
    [liegfass(k, (-1.98 + x, y, 1.2), .0, 1.05) for x, y in ((0, 0), (.36, 0), (.18, .29))]; bar(k, (-1.2, 0, 1.35), 1.1); bar(k, (2.0, 0, .55), 1.1); mast(k, (2.0, 0, 1.85), 1.8, .75, .48); lampost(k, (.8, 0, 1.95), .8); k.mark('spots', (-.4, 0, .7), PI)
def s0_outpost(k):                                                      # Vorposten: Eichenausguck, Zelt, Lagerfeuer hinter Palisaden
    boden(k, 2.85, 2.85, G0); x, z = -.5, -.45; P = [(a, b) for a in (1, -1) for b in (1, -1)]; [(k.beam(OAKB, (x + a * .6, 0, z + b * .6), (x + a * .48, 1.4, z + b * .48), .13, .13), bx(k, FIELD, (x + a * .6, 0, z + b * .6), (.28, .16, .28))) for a, b in P]; [k.beam(WOOD, (x - e * .55, .25, z + .6), (x + e * .5, 1.25, z + .52), .07, .05, 0) for e in (1, -1)]; k.beam(WOOD, (x + .6, .25, z + .55), (x + .52, 1.25, z - .5), .05, .07, 0)
    bx(k, OAKB, (x, 1.34, z), (1.32, .08, 1.32)); [bx(k, mix(WOOD2, WOOD, k.R()), (x - .52 + i * .26, 1.42, z), (.245, .035, 1.4)) for i in range(5)]
    for s in range(4):
        with k.at((x, 1.44, z), s * PI / 2): [bx(k, mix(OAKB, WOOD, k.R(0, .6)), (-.5 + i * .25, 0, .63), (.23, .32 * k.R(.9, 1.1), .05)) for i in range(5)]; s != 2 and hang(k, (0, .3, .69), .56, .6)
    [bx(k, OAKB, (x + a * .58, 1.44, z + b * .58), (.09, .72, .09)) for a, b in P]; wf(k, MOS, (x, 2.14, z), 1.25, 1.25, .75, .16, rows=3, tw=.36, band=lambda u, i, q: i == 0); mast(k, (x, 2.85, z), .6, .62, .4); leit(k, (x + .1, 0, .75), (x + .1, 1.6, .18), .26)
    E.zelt8(k, (.85, 0, .0), .95, 1.2, .9, -.25, 5, (0, 2, 4), 0xf0e4c6, zip_=False); feu(k, (.2, 0, 1.0), .95, True); palis(k, (-1.32, .5), (-1.3, 1.3), .5); palis(k, (.35, -1.33), (1.3, -1.28), .55); stp(k, (1.15, 0, 1.0), 2, 3, .5, .07, .5); bar(k, (-.95, 0, .8)); k.mark('spots', (x, 1.46, z), 0)
def s0_pasture(k):                                                      # Weide: Eichenzaun, offener Stall mit Schindeldach, Heuraufe, Tränke
    boden(k, 4.45, 4.45, 0x8fa055, 16, 4, 2, 7); z = -1.38; fs(k, (0, 0, z - .5), 3.7, .55, .16, n=9); [fs(k, (e * 1.8, 0, z), .16, .55, 1.05, n=4) for e in (1, -1)]; bx(k, 0x6b4a2e, (0, .5, z - .5), (3.6, .55, .08)); [bx(k, OAKB, (x, 0, z + .48), (.12, 1.08, .12)) for x in (-1.78, -.6, .6, 1.78)]; bx(k, OAKB, (0, 1.02, z + .48), (3.8, .1, .12)); [k.beam(OAKB, (x + e * .03, .72, z + .48), (x + e * .3, 1.04, z + .48), .06, .06, 0) for x in (-.6, .6) for e in (1, -1)]; [bx(k, WOOD, (x, 0, z), (.06, .62, .95)) for x in (-.6, .6)]
    gab(k, (0, 1.08, z), 3.6, 1.1, .8, WOOD); rf(k, SHI, (0, 1.08, z), 3.65, 1.12, .8, .15, rows=4, tw=.36, band=two_(.27, .09), eo=.12); [k.blob(HEU, (x, .12, z - .1), (.42, .26, .32), 0, .12) for x in (-1.2, 1.2)]; qz(k, STRAW2, (0, .052, z), (1.1, .9)); raufe(k, (0, 0, z - .15), 0, .85)
    P = [(-2.1, -1.0), (-2.1, 2.08), (-.55, 2.1), None, (.55, 2.1), (2.1, 2.08), (2.1, -1.0)]; [(rail(k, a, b, WOOD, .5), k.rod(tint(WOOD, 1.2), (a[0], .14, a[1]), (b[0], .14, b[1]), .024, 4)) for a, b in zip(P, P[1:]) if a and b]
    [(bx(k, OAKB, (e * .58, 0, 2.1), (.13, 1.15, .13)), lat(k, [(.1, 0), (0, .12)], GOLD, 4, (e * .58, 1.15, 2.1), PI / 4)) for e in (1, -1)]; bx(k, OAKB, (0, 1.0, 2.1), (1.5, .1, .1)); hang(k, (0, 1.0, 2.17), .7, .42)
    with k.at((-.5, 0, 2.06), 1.9): [bx(k, WOOD2, (.5, y, 0), (1.0, .06, .04)) for y in (.14, .28, .42)]; dg(k, WOOD, (.06, .14), (.94, .46), .05, .03)
    trog(k, (1.78, 0, .5), PI / 2, 1.1); heuh(k, (-1.75, 0, -.55), .8); eimer(k, (1.72, 0, -.35)); [mast(k, (e * 2.08, 0, -.98), 1.75, .7, .46) for e in (1, -1)]; k.rock(0xe9dcd6, (1.8, 0, 1.75), (.14, .14, .12), 8); k.mark('spots', (0, 0, 1.0), PI)
def s0_windmill(k):                                                     # Holländermühle: Feldsteinsockel, achteckiger Fachwerkturm, Schindelhaube, Gitterflügel
    boden(k, 2.85, 2.85, 0x9a9858); z = -.4; rmw(k, (0, 0, z), .86, .8, .62, 10, FIELD, STONE2, 3); lat(k, [(1.0, .6), (1.0, .68)], OAKB, 8, (0, 0, z), PI / 8, WOOD2)
    R = [(.72, .68), (.5, 2.15)]; lat(k, R, CREAM, 8, (0, 0, z), PI / 8, False); A = [(PI / 8 + i / 8 * TAU) for i in range(8)]; q = lambda a, t, o=.0: ((R[0][0] + (R[1][0] - R[0][0]) * t + o) * math.sin(a), R[0][1] + (R[1][1] - R[0][1]) * t, z + (R[0][0] + (R[1][0] - R[0][0]) * t + o) * math.cos(a)); [k.beam(OAKB, q(a, 0), q(a, 1), .09, .09, 0) for a in A]
    [k.beam(OAKB, q(a, t, .01), q(b, t, .01), .07, .05, 0) for t in (.04, .5, .95) for a, b in zip(A, A[1:] + A[:1])]; [k.beam(OAKB, q(A[i], .08, .005), q(A[i + 1], .47, .005), .05, .04, 0) for i in (0, 2, 5)]
    for i in range(8): a = i / 8 * TAU; b = a + TAU / 8; [k.rod(OAKB, (math.sin(b - .39) * .96, .66, z + math.cos(b - .39) * .96), (math.sin(b - .39) * .96, .92, z + math.cos(b - .39) * .96), .022, 3)]; k.rod(WOOD2, (math.sin(a - .39) * .96, .92, z + math.cos(a - .39) * .96), (math.sin(b - .39) * .96, .92, z + math.cos(b - .39) * .96), .02, 3)
    bx(k, WOOD, (0, 2.1, z), (1.0, .34, 1.15)); gb0(k, (0, 2.44, z + .58), 1.0, .62, crest=False); rf(k, SHI, (0, 2.44, z), 1.15, 1.0, .62, .1, PI / 2, 3, .3, band=lambda u, i: abs(u - .5) < .24, eo=.1); k.rod(DARK, (0, 2.3, z), (0, 2.3, .66), .07, 6)
    fluegel(k, (0, 2.3, .72), lambda: gitterfl(k, 1.4, .34, cs=(T, WEISS, T, T))); dr0(k, (0, .02, z + .84), 0, .4, .56, 0x8a3a2c); wn(k, ((0, 1.1, z + .62), 0), w=.2, h=.24); hang(k, (.0, .62, .62), .9, .3); mstein(k, (.95, 0, .85), .27, 0, -.0); [msack(k, (x, 0, w), 1.25) for x, w in ((-.95, .75), (-.72, .92), (-1.05, 1.0))]; wag(k, (.2, 0, 1.12), .2, T, s=.8); k.mark('spots', (-.4, 0, .9), PI)
def s0_lighthouse(k):                                                   # Leuchtturm: Feldsteinrundturm mit Farbband, Holzgalerie, offene Laterne unter Schindelkegel
    boden(k, 2.85, 2.85, 0x9a9c7c); z = -.2; rmw(k, (0, 0, z), .92, .86, .4, 12, STONE3, FIELD, 2); rmw(k, (0, .4, z), .76, .5, 2.3, 12, 0xeae2d0, 0xd6ccb8, 8, .72, band=lambda j: T if j in (2, 3, 6) else None, cap=False)
    with k.at((0, 2.7, z)): lat(k, [(.5, -.16), (.76, .02), (.76, .1)], [OAKB, OAKB], 12, cap=WOOD2); [k.rod(OAKB, (math.sin(a) * .7, .1, math.cos(a) * .7), (math.sin(a) * .7, .36, math.cos(a) * .7), .02, 3) for a in [i / 8 * TAU for i in range(8)]]; [k.rod(WOOD2, (math.sin(a) * .7, .35, math.cos(a) * .7), (math.sin(a + TAU / 8) * .7, .35, math.cos(a + TAU / 8) * .7), .022, 3) for a in [i / 8 * TAU for i in range(8)]]; laterne(k, (0, .1, 0), .37, .78); cf(k, SHI, (0, .9, 0), .54, .66, 8, 3, band=lambda i, j: j == 0 or (j == 1 and i % 2 == 0), ph=PI / 8); mast(k, (0, 1.52, 0), .45, .5, .32)
    dr0(k, (0, .02, z + .85), 0, .38, .58, arch=True); wn(k, ((0, 1.0, z + .73), 0), w=.2, h=.26, sh=None); fw(k, (.95, 0, -.75), .8, .6, .85, 1, diag=False, back=False); rf(k, SHI, (.95, .6, -.75), .85, .8, .5, .05, PI / 2, 3, .3); gb0(k, (.95, .6, -.32), .8, .5, crest=False); wn(k, ((.95, .22, -.31), 0), w=.22, h=.22, sh=None)
    bar(k, (-.95, 0, .65), 1.1); bar(k, (-1.12, 0, .32)); [k.rock(mix(STONE, STONE2, k.R()), (x, -.02, w), (.2, .16, .18), 8) for x, w in ((1.12, .95), (.8, 1.15), (-1.2, -.95))]; lat(k, [(.16, 0), (.17, .05), (.09, .06)], ROPE, 8, (-.45, .03, .95), cap=0x6a5a3a); k.mark('spots', (.3, 0, 1.0), PI)
def s0_powdermill(k):                                                   # Pulvermühle: dicke Steinmauern mit leichtem Dach, Mühlrad, offenes Stampfwerk, erdgedecktes Lager
    boden(k, 4.45, 2.9, 0x8d8a62); gerinne(k, (-1.85, 0, 0), .42, 2.75); wrad(k, (-1.85, .66, -.25), .66, .3); x, z = -.72, -.45; fs(k, (x, 0, z), 1.6, 1.0, 1.5, n=15); [fs(k, (x + e * .78, 0, .34), .28, .72, .3, n=3) for e in (1, -1)]; bx(k, STONE3, (-1.55, .48, -.25), (.16, .34, .34)); gab(k, (x, 1.0, z), 1.56, 1.5, .75, WOOD); rf(k, BRE_, (x, 1.0, z), 1.6, 1.5, .75, .16, rows=3, tw=.42, band=mid_(.17)); ch0(k, (x - .45, 1.3, -.95), .75, .24)
    dr0(k, (x, .02, .31), 0, .46, .64, 0x9a2f24); wn(k, ((x + .44, .4, .3), 0), w=.16, h=.22, sh=None); warn(k, (-.1, .78, .95), 0, .42, pole=.78); [hang(k, (x + e * .78, .92, .53), .3, .5) for e in (1, -1)]
    [bx(k, OAKB, (q, 0, -1.0), (.1, 1.35, .1)) for q in (.3, 1.1)]; stampf(k, (.7, 0, -.32), 0, 3, .78, .95); pf(k, SHI, (.7, 1.12, -.78), .9, .62, .3, .1, 0, 2, .34, band=lambda u, i: i == 0); k.mark('spots', (.7, 0, .6), PI)
    with k.at((1.66, 0, -.66)): lat(k, [(.6, 0), (.55, .36), (.34, .6), (0, .7)], [0x7f9146, 0x8fa050, 0x9fb05a], 9, jit=.1); fs(k, (0, 0, .46), .74, .64, .3, n=5); pl(k, IRON, (0, .02, .61), (.42, .5, .04)); [qd(k, ROT, (0, y, .655), (.38, .06)) for y in (.1, .34)]; tuft(k, (.1, .64, 0), 1.4)
    [pfass(k, p) for p in ((1.5, 0, .5), (1.8, 0, .42), (1.67, 0, .72), (1.66, .34, .55), (.28, 0, .62))]; mau(k, (1.2, 1.28), (2.1, 1.12), .3, .18); mast(k, (-1.35, 0, 1.2), 1.75, .75, .48); crt(k, (.55, 0, 1.05), .3, .3, 0x4a4a48)
BRE_ = (0x8f7a60, 0x75614a, 0x7c8848, .12, .05, .12)
# ====================================================================== Stil 1: Lehm und Kalkstein, flache Dächer, Kuppeln, Sonnensegel
KAL1, KAL2 = 0xf0e4c8, 0xdcc9a0
def lmau(k, a, b, h=.42, w=.2, c=LEHM):
    """Lehmmauer mit abgerundeter Krone und einzelnen Ziegeln"""
    L = math.dist(a, b)
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), math.atan2(a[1] - b[1], b[0] - a[0])):
        fru(k, mix(c, LEHM2, k.R()), (0, 0, 0), L + w * .7, h, w, .98); k.add([(x, y, z) for x in (-(L + w * .7) / 2, (L + w * .7) / 2) for y, z in ((h - .02, w * .62), (h + .05, w * .3), (h + .05, -w * .3), (h - .02, -w * .62))], [(0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (0, 1, 2, 3), (7, 6, 5, 4)], tint(c, 1.07)); [pl(k, 0xb98a5e, (k.R(-.4, .4) * L, k.R(.08, h - .12), w / 2), (.14, .055, .012)) for _ in range(round(L))]
def rzelt(k, p, r, hw, h, n=8, ry=0, c2=WEISS, tuer=True):
    """Rundzelt mit gestreiften Wänden und offenem Eingang nach +z"""
    with k.at(p, ry):
        X = lambda i, q=r * .93: (math.sin((i - .5) / n * TAU) * q, math.cos((i - .5) / n * TAU) * q)
        for i in range(n):
            (a, b), (c, d) = X(i), X(i + 1); V = [(a, 0, b), (c, 0, d), (c, hw, d), (a, hw, b)]
            if i == 0 and tuer: k.add([(x * .985, y, z * .985) for x, y, z in V], [(0, 1, 2, 3)], DUNK); [zwei(k, [(e * a, 0, b), (e * a * .45, 0, b + .06), (e * a * .25, hw, b + .01), (e * a, hw, b)], T) for e in (1, -1)]
            else: k.add(V, [(0, 1, 2, 3)], T if i % 2 == 0 else c2, 't' if i % 2 == 0 else 'v', jit=.02)
        zelt1(k, (0, hw + .06, 0), r, h, n, c2)
def ndt(k, p, n=4, s=1., tee=True):
    """Niedriger Messingtisch mit Sitzkissen und Teekanne"""
    with k.at(p, k.R(0, 1), s):
        lat(k, [(.12, 0), (.1, .13), (.25, .17), (.25, .2)], [WOOD, WOOD, GOLD], 9, cap=0xe9c46a); [bx(k, (T, 0xb5432f, T, 0xd98a2b)[i % 4], (math.sin(a) * .42, 0, math.cos(a) * .42), (.24, .09, .24), (0, a, 0)) for i, a in enumerate([(i + .5) / n * TAU for i in range(n)])]; tee and (lat(k, [(.05, 0), (.075, .05), (.02, .12)], TEAL, 5, (0, .2, 0)), [humpen(k, (math.sin(a) * .16, .2, math.cos(a) * .16), .6, WEISS, 0x8a4a22) for a in (.6, 2.7, 4.6)])
def lichter(k, a, b, n=5, sag=.14, cs=(0xffd27a, 0xff9a5a, 0xffe6a8)):
    """Seil mit bunten Lampen"""
    P = [tuple(a[j] + (b[j] - a[j]) * i / (n + 1) - (sag * 4 * (i / (n + 1)) * (1 - i / (n + 1)) if j == 1 else 0) for j in range(3)) for i in range(n + 2)]; [k.rod(DARK, P[i], P[i + 1], .01, 3) for i in range(n + 1)]; [lat(k, [(.02, -.02), (.05, -.08), (.0, -.15)][::-1], cs[i % len(cs)], 5, P[i + 1], m='g', cap=False) for i in range(n)]
def s1_tavern(k):                                                       # Karawanserei: Bogengang, Kuppelzimmer, Dachterrasse unter dem Segel, Tische auf Teppichen
    boden(k, 4.45, 4.45, G1); z = -1.5; lw(k, (0, 0, z), 4.1, 1.2, 1.2, kach=True, fl=0, par=.16); E.ark(k, (-.62, 0, -.52), 2.7, 1.0, 3, .62, .84, .2, 0, LEHM, rear=False, bog=0xc98a5a); bx(k, LEHM, (-.62, .98, -.68), (2.8, .1, .58)); [pl(k, T, (-.62 + (i - 1) * .9, .99, -.39), (.5, .16, .02)) for i in range(3)]; [bg(k, (-.62 + (i - 1) * .9, 0, z + .59), 0, .44, .8, GLOW, KACH, 'g') for i in range(3)]
    bg(k, (1.35, 0, z + .59), 0, .5, .84, 0x2c5568, SUNW, leaf=0x8a4a2a); lw(k, (1.25, 1.2, z), 1.45, .85, 1.05, KAL1, par=.12, fl=0, sock=False); [bg(k, (1.25 + e * .36, 1.36, z + .52), 0, .28, .46, GLOW, TEAL, 'g') for e in (1, -1)]; trom(k, (1.25, 2.1, z), .47, .26, KAL1, 10, 0); kup(k, (1.25, 2.36, z), .47, .48, (T, WEISS), 10, 3)
    segel(k, -1.85, .35, -1.95, -1.05, 1.95, 1.75, 6, base=1.2, sag=.12); tep(k, (-.9, 1.17, z), 1.2, .6); [bx(k, c, (x, 1.22, z + .05), (.24, .12, .24)) for x, c in ((-1.4, T), (-.9, 0xb5432f), (-.4, T))]
    tep(k, (-1.15, 0, .55), 1.35, 1.2, 0); ndt(k, (-1.15, .03, .55)); tep(k, (.45, 0, .75), 1.3, 1.2, .15, 0x9a3a2c); ndt(k, (.45, .03, .75)); ndt(k, (-.3, 0, 1.75), 3, .9); segel(k, -1.95, -.35, -.1, 1.15, 1.45, 1.1, 6, 0xf6e2b0, .1)
    ofen(k, (1.78, 0, -.25), 0, .36, .55); [lat(k, [(.08, 0), (.06, .05)], 0xd9a05a, 6, (1.5, i * .05, .25)) for i in range(2)]; ausleger(k, (.95, 0, 1.7), 'kanne', 1.4, 0, PALMW); plm(k, (-1.68, 0, 1.68), .92); [krug(k, q) for q in ((1.9, .75), (1.65, .95), (1.98, 1.1))]; liegfass(k, (1.7, 0, 1.5), -.4, 1.0); lichter(k, (-.35, 1.12, 1.15), (.95, 1.3, 1.7), 4); mast(k, (2.0, 1.36, -1.0), 1.35, .7, .46); k.mark('spots', (1.3, 0, .6), PI)
def s1_outpost(k):                                                      # Wüstenposten: Lehmturm mit Zinnen und Sonnendach, Rundzelt, Teekessel über dem Feuer
    boden(k, 2.85, 2.85, G1); x, z = -.55, -.5; lw(k, (x, 0, z), 1.3, 1.7, 1.3, zack=True, balk=3, fl=3, t=.88); bg(k, (x, 0, z + .64), 0, .42, .66, leaf=0x8a4a2a); bg(k, (x + .61, .95, z), PI / 2, .2, .36, GLOW, TEAL, 'g'); [k.rod(PALMW, (x + a * .42, 1.7, z + b * .42), (x + a * .42, 2.45, z + b * .42), .035, 4) for a in (1, -1) for b in (1, -1)]; tent(k, [(x - .62, 2.5, z - .6), (x + .62, 2.5, z - .6), (x + .62, 2.32, z + .62), (x - .62, 2.32, z + .62)], 5, .1, WEISS); hang(k, (x, 1.5, z + .64), .5, .62); mast(k, (x + .42, 2.45, z - .42), .55, .6, .4)
    leit(k, (x - .42, 0, .55), (x - .42, 1.85, .1), .24, PALMW); rzelt(k, (.82, 0, .0), .62, .5, .62, 8, .3); feu(k, (-.1, 0, .95), .9, True); tep(k, (.55, 0, 1.05), .62, .42, .4); krug(k, (-1.15, .75), (-1.0, 1.02)); spr(k, (1.25, 0, .85), (1.2, .95, .8)); plm(k, (.97, 0, -.97), .7); k.mark('spots', (x, 1.74, z), 0)
def s1_pasture(k):                                                      # Viehhof: Lehmmauern, schattiger Stall mit Mattendach auf Palmstämmen, gekachelte Tränke
    boden(k, 4.45, 4.45, 0xd2bb7e, 16, 4, 2, 5); [fleck(k, x, w, r, 0xa3ab5c, .7, .062) for x, w, r in ((-.9, .6, .42), (.7, 1.2, .38), (.2, -.2, .3))]; z = -1.5; lw(k, (0, 0, z - .5), 4.0, 1.15, .24, par=.1, fl=0); [lmau(k, (e * 1.9, -2.0), (e * 1.9, -1.0), .8, .22) for e in (1, -1)]; [pl(k, 0xb98a5e, (x, y, z - .37), (.16, .06, .015)) for x, y in ((-1.2, .4), (-1.05, .47), (.3, .5), (1.3, .35))]
    [k.rod(PALMW, (x, 0, -.95), (x, 1.02, -.95), .075, 6, .85) for x in (-1.75, -.6, .6, 1.75)]; k.rod(PALMW, (-1.95, 1.04, -.95), (1.95, 1.04, -.95), .05, 5); pf(k, MATTE, (0, 1.02, z + .05), 3.75, 1.05, .22, .14, 0, 3, .42, barge=PALMW); [(k.add([(x - .34, 1.09, -.72), (x + .34, 1.09, -.72), (x + .34, 1.37, -2.0), (x - .34, 1.37, -2.0), (x - .34, .9, -.69), (x + .34, .9, -.69)], [(0, 1, 2, 3), (4, 5, 1, 0)], T, 't', jit=.02)) for x in (-1.15, 0, 1.15)]
    [k.blob(HEU, (x, .12, z), (.42, .25, .3), 0, .12) for x in (-1.2, 1.2)]; raufe(k, (0, 0, z + .05), 0, .9, PALMW); P = [(-2.08, -.95), (-2.08, 2.05), (-.72, 2.05), None, (.72, 2.05), (2.08, 2.05), (2.08, -.95)]; [lmau(k, a, b, .42, .18) for a, b in zip(P, P[1:]) if a and b]; [(lw(k, (e * .68, 0, 2.02), .32, .85, .32, par=.08, fl=0), kup(k, (e * .68, .95, 2.02), .14, .16, (T, WEISS), 6, 2, tip=False)) for e in (1, -1)]
    with k.at((-.5, 0, 1.95), 1.75): [bx(k, PALMW, (.5, y, 0), (.95, .06, .04)) for y in (.12, .27, .42)]; [bx(k, WOOD, (q, .06, .0), (.06, .5, .05)) for q in (.1, .9)]
    with k.at((1.75, 0, .5), PI / 2): bx(k, SUNW, (0, 0, 0), (1.15, .26, .36)); qz(k, WAS, (0, .268, 0), (1.0, .22)); qz(k, WAS2, (-.1, .274, .03), (.45, .04)); kf(k, (0, .08, -.18), 1.12, PI, .1)
    plm(k, (-1.7, 0, 1.7), 1.0); krug(k, (1.75, -.35), (1.6, -.55)); heug(k, (-1.75, 0, -.4), .2); heug(k, (-1.72, .27, -.4), -.1, .9); [mast(k, (e * 1.95, .9, -1.05), 1.0, .68, .44) for e in (1, -1)]; k.mark('spots', (0, 0, 1.0), PI)
def jib(k, R, n=8, cs=(T, WEISS), c=PALMW):
    """Segelrad: dreieckige Tücher zwischen Speichen, die Spitzen durch Seile verbunden"""
    q = lambda a, r, z=0.: (math.sin(a) * r, math.cos(a) * r, z); s = TAU / n
    for i in range(n): a = i * s; k.rod(c, q(a, .05), q(a, R), .022, 3); zwei(k, [q(a, R * .95, .02), q(a, R * .26, .02), q(a + s * .74, R * .6, .1)], cs[i % len(cs)]); k.rod(ROPE, q(a, R * .98), q(a + s, R * .98), .009, 3); k.rod(ROPE, q(a + s * .74, R * .6, .1), q(a + s, R * .7, .01), .008, 3)
    k.rod(c, (0, 0, 0), (0, 0, .42), .03, 4, .6)
def s1_windmill(k):                                                     # Segelmühle: weißer Kalkturm, Mattenkegel, acht Dreieckssegel
    boden(k, 2.85, 2.85, 0xcdb98a); z = -.42; rmw(k, (0, 0, z), .84, .8, .3, 12, KAL2, 0xc9b084, 1); rmw(k, (0, .3, z), .78, .64, 2.0, 12, WEISS, KAL1, 7, .8, o=.01, band=lambda j: T if j == 6 else None); lat(k, [(.7, 2.28), (.74, 2.36)], KAL2, 12, (0, 0, z), cap=False); cf(k, (0xc4a45c, 0xa88846, 0x9aa050, .12, .05, .28), (0, 2.36, z), .88, .75, 10, 3, band=lambda i, j: j == 0 and i % 2 == 0, cols=1)
    k.rod(PALMW, (0, 2.12, z), (0, 2.12, .66), .06, 6); fluegel(k, (0, 2.12, .62), lambda: jib(k, 1.38), .5, PALMW, .085); bg(k, (0, 0, z + .78), 0, .44, .7, leaf=0x2f7fa6, f=KACH); [bg(k, (math.sin(a) * .72, 1.15, z + math.cos(a) * .72), a, .18, .3, GLOW, KAL2, 'g') for a in (.85, -.85)]; bx(k, KAL1, (0, 0, .52), (.8, .06, .3))
    with k.at((-.62, 0, .12), -.7): [bx(k, KAL1, (0, 0, .2 + i * .14), (.42, .4 - i * .12, .15)) for i in range(3)]
    mstein(k, (1.0, 0, .85), .26); [msack(k, (x, 0, w), 1.2) for x, w in ((-1.0, .85), (-.78, 1.05), (-1.12, 1.1))]; krug(k, (.62, .95), (1.18, .4)); lmau(k, (1.2, -.2), (1.2, -1.2), .34, .18); lat(k, [(.18, 0), (.2, .12)], STRAW2, 8, (.35, 0, 1.15), cap=0xe6c466); k.mark('spots', (-.2, 0, 1.0), PI)
def s1_lighthouse(k):                                                   # Leuchtturm: drei Absätze aus Kalkstein, Kachelband, offene Säulenlaterne mit Kuppel
    boden(k, 2.85, 2.85, 0xd3c39a); z = -.25; mw(k, (0, 0, z), 1.75, .22, 1.75, KAL2, 0xc9b084, 1, .5); mw(k, (0, .2, z), 1.5, 1.25, 1.5, KAL1, KAL2, 5, .42, .9); bx(k, KAL1, (0, 1.42, z), (1.5, .1, 1.5)); kfz = lambda y, w: [kf(k, (math.sin(a) * w / 2, y, z + math.cos(a) * w / 2), w * .96, a, .12) for a in (0, PI / 2, -PI / 2)]; kfz(1.24, 1.4)
    [k.cone(KAL1, (a * .62, 1.5, z + b * .62), .13, .24, 4, ph=PI / 4) for a in (1, -1) for b in (1, -1)]; rmw(k, (0, 1.5, z), .56, .47, 1.1, 8, KAL1, KAL2, 4, .7, band=lambda j: T if j in (1, 2) else None); lat(k, [(.5, 2.58), (.62, 2.66), (.62, 2.76)], [KAL2, KAL1], 8, (0, 0, z), PI / 8, KAL2)
    laterne(k, (0, 2.76, z), .34, .8, 8, BRONZE); [lat(k, [(.055, 2.74), (.045, 3.6)], WEISS, 5, (math.sin(a) * .47, 0, z + math.cos(a) * .47), cap=False) for a in [(i + .5) / 6 * TAU for i in range(6)]]; lat(k, [(.54, 3.58), (.54, 3.68)], TEAL, 10, (0, 0, z), cap=KAL1); kup(k, (0, 3.68, z), .46, .42, (T, WEISS), 10, 3)
    bg(k, (0, .2, z + .74), 0, .44, .74, leaf=0x8a4a2a, f=KACH); [bx(k, KAL1, (0, 0, .75 + i * .16), (.7, .2 - i * .1, .17)) for i in range(2)]; [bg(k, (e * .72, .75, z), e * PI / 2, .2, .34, GLOW, SUNW, 'g') for e in (1, -1)]; hang(k, (-.48, 1.2, z + .73), .3, .6); hang(k, (.48, 1.2, z + .73), .3, .6); krug(k, (.85, .95), (1.1, .75)); plm(k, (-1.06, 0, .92), .82); crt(k, (1.1, 0, 1.15), .28, .3, 0xe6a52e); k.mark('spots', (.4, 0, 1.15), PI)
def s1_powdermill(k):                                                   # Pulvermühle: wuchtiger Lehmbau mit Kuppel, Schöpfrad, Stampfwerk unter dem Flachdach, Trockenschalen
    boden(k, 4.45, 2.9, G1); gerinne(k, (-1.86, 0, 0), .4, 2.75, SUNW); wrad(k, (-1.86, .7, -.3), .7, .28, eim=0xb5673a, c=PALMW); x, z = -.72, -.5; lw(k, (x, 0, z), 1.65, 1.1, 1.5, par=.14, fl=3, t=.93); [fru(k, LEHM2, (x + e * .7, 0, .28), .3, .9, .36, .75) for e in (1, -1)]; trom(k, (x, 1.12, z), .55, .24, SUNW, 10, 0, ROT); kup(k, (x, 1.36, z), .54, .46, (T, WEISS), 10, 3); bx(k, SUNW, (-1.58, .52, -.3), (.2, .34, .34))
    bg(k, (x, 0, .22), 0, .46, .72, leaf=0x9a2f24); warn(k, (.02, .8, .95), 0, .42, pole=.8); [bg(k, (x + e * .42, .62, .22), 0, .13, .22, GLOW, SUNW, 'g') for e in (1, -1)]
    stampf(k, (.75, 0, -.35), 0, 3, .85, .95, PALMW); [k.rod(PALMW, (q, 0, w), (q, 1.3 - (w > -.5) * .12, w), .05, 5) for q in (.25, 1.25) for w in (-1.25, .05)]; tent(k, [(.12, 1.38, -1.35), (1.38, 1.38, -1.35), (1.38, 1.22, -.42), (.12, 1.22, -.42)], 5, .08, WEISS)
    with k.at((1.75, 0, -.75)): lw(k, (0, 0, 0), .78, .62, .95, LEHM2, par=.08, fl=0, t=.9); kup(k, (0, .62, 0), .33, .3, (WEISS, ROT), 8, 2, tip=False); bg(k, (0, 0, .45), 0, .34, .5, leaf=ROT)
    [pfass(k, p) for p in ((1.5, 0, .15), (1.85, 0, .12), (1.68, 0, .42), (1.68, .34, .22), (.3, 0, .5))]; [(lat(k, [(.2, 0), (.23, .05)], TERRA, 8, (q, 0, w), cap=0x46443f)) for q, w in ((.75, .75), (1.2, .95), (.8, 1.2))]; lmau(k, (1.65, 1.2), (2.12, 1.05), .3, .16); mast(k, (-1.3, 0, 1.15), 1.75, .75, .48); k.mark('spots', (.4, 0, .9), PI)
# ====================================================================== Stil 2: Zelte, Grasgeflecht, Pfosten, Fell
GRA, STEPPE = (0xb79a4e, 0x9a8040, 0xcdb568, .2, .07, .34), 0xa39456
def pf2(k, x, z, h, r=.05, y=0, c=None): k.rod(c or mix(WOOD, BARK, k.R()), (x, y, z), (x + k.R(-.02, .02), y + h, z + k.R(-.02, .02)), r, 5, .8)
def zelt2(k, p, r, h, n=8, ry=0, tuer=True, st=5):
    """Stangenzelt aus Fellbahnen: Band in Spielerfarbe, Zackenreihe, gekreuzte Stangen"""
    with k.at(p, ry):
        e = h * .84; q = lambda i, f: (math.sin((i - .5) / n * TAU) * r * (1 - f * .9), e * f, math.cos((i - .5) / n * TAU) * r * (1 - f * .9))
        for i in range(n):
            for f, g, c in ((0, .26, T), (.26, .68, mix(CRM, TAN, k.R(0, .5))), (.68, .8, T), (.8, 1., mix(TAN, 0x9c8460, .6))): k.add([q(i, f), q(i + 1, f), q(i + 1, g), q(i, g)], [(0, 1, 2, 3)], c, mt(c), jit=.03)
            m = [a + (b - a) * .5 for a, b in zip(q(i, .46), q(i + 1, .46))]; k.add([tuple(v * 1.02 if j != 1 else v for j, v in enumerate(w)) for w in (q(i, .265), q(i + 1, .265), m)], [(0, 1, 2)], RUST, jit=.02)
        for i in range(st): a = (i + .5) / st * TAU; k.rod(mix(WOOD, BARK, k.R()), (math.sin(a) * r * .08, e * .94, math.cos(a) * r * .08), (-math.sin(a) * r * .24, h * 1.04, -math.cos(a) * r * .24), .022, 3)
        tuer and (k.add([(-r * .24, .01, r * .95), (r * .24, .01, r * .95), (0, h * .46, r * .56)], [(0, 1, 2)], DUNK), zwei(k, [(r * .24, .01, r * .95), (r * .5, .05, r * 1.12), (r * .16, h * .42, r * .7), (0, h * .46, r * .57)], OCK))
def ghut(k, p, r, h, n=12, ry=0, tuer=True, band=True):
    """Kuppelhütte aus geflochtenem Gras mit Flechtbändern"""
    with k.at(p, ry):
        C = [0xb79a4e, T if band else 0xa88a44, 0xc7ab5c, 0xb0924a, 0xcdb568]; P = [(math.cos(f) * r, math.sin(f) * h) for f in (0, .32, .5, .85, 1.2)] + [(0, h)]; lat(k, [(r * 1.02, 0)] + P[1:], C, n, jit=.07, cap=False)
        for f in (.32, .5, .85): k.add([(math.sin(i / n * TAU) * (math.cos(f) * r + .012), math.sin(f) * h + d, math.cos(i / n * TAU) * (math.cos(f) * r + .012)) for d in (-.018, .022) for i in range(n)], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], 0x7a5c30, jit=.04)
        if tuer:
            with k.at((0, 0, r * .72)): A = [(math.cos(i / 6 * PI) * .24, math.sin(i / 6 * PI) * .5, r * .3) for i in range(7)]; k.add(A, [tuple(range(7))], DUNK, jit=0); k.tube(0x8a6a36, A, .035, 3)
        lat(k, [(.1, -.03), (.05, .08), (0, .2)], 0x8a6a36, 6, (0, h, 0), cap=False)
def flz(k, a, b, h=.46, s=.72):
    """Flechtzaun: Pfosten, dazwischen Rutengeflecht in zwei Lagen"""
    n = max(1, round(math.dist(a, b) / s)); P = [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n + 1)]; ry = math.atan2(a[1] - b[1], b[0] - a[0]); L = math.dist(a, b) / n; [k.rod(mix(BARK, WOOD, k.R()), (x, 0, z), (x, h * k.R(1.15, 1.35), z), .04, 4, .8) for x, z in P]
    for i, ((x, z), (u, w)) in enumerate(zip(P, P[1:])):
        with k.at(((x + u) / 2, 0, (z + w) / 2), ry): [bx(k, mix(0xa88448, 0x8a6a3c, k.R()), (0, .05 + j * h * .46, .03 * (-1) ** (i + j)), (L * 1.02, h * .42, .05), (0, 0, k.R(-.02, .02))) for j in range(2)]
def felldach(k, x0, x1, z0, z1, y0, y1, n=5, base=0., pf=True):
    """Fellbahnen zwischen Pfosten gespannt, jede zweite in Spielerfarbe, mit Zackensaum"""
    f = lambda i, t: (x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * t - .09 * math.sin(t * PI), z0 + (z1 - z0) * t)
    for i in range(n):
        c = T if i % 2 == 0 else mix(CRM, TAN, k.R(0, .6)); [zwei(k, [f(i, v), f(i, u), f(i + 1, u), f(i + 1, v)], c) for u, v in ((0, .5), (.5, 1))]; A, B = f(i, 1), f(i + 1, 1); zwei(k, [A, ((A[0] + B[0]) / 2, A[1] - .15, A[2] + .02), B], RUST if i % 2 == 0 else OCK)
    pf and [pf2(k, x, z, y + .16 - base, .045, base) for x, z, y in ((x0, z0, y0), (x1, z0, y0), (x1, z1, y1), (x0, z1, y1))]
def schild2(k, p, ry=0, s=1., c=T):
    """Fellschild auf Stangen"""
    with k.at(p, ry, s, -.16): k.add([(math.sin(a) * .17, .34 + math.cos(a) * .32, 0) for a in [i / 8 * TAU for i in range(8)]], [tuple(range(8))[::-1], tuple(range(8))], c, mt(c), jit=0); k.add([(math.sin(a) * .17, .34 + math.cos(a) * .32, .012) for a in (PI / 4, PI * .1, -PI * .1, -PI / 4)] + [(-.16, .36, .012), (.16, .36, .012)], [(0, 1, 2, 3, 4, 5)], CRM, jit=0); k.rod(WOOD, (0, 0, .02), (0, .76, .02), .014, 3)
def bannerp(k, p, h=1.6, w=.46, l=.8, ry=0):
    """Banner am gekreuzten Pfosten mit Zackenmuster"""
    with k.at(p, ry): k.rod(BARK, (0, 0, 0), (0, h, 0), .05, 5, .8); hang(k, (0, h - .1, .07), w, l, rod=WOOD2); [k.add([(-w * .32, h - y, .125), (0, h - y - w * .26, .125), (w * .32, h - y, .125), (w * .32, h - y + .07, .125), (0, h - y - w * .26 + .07, .125), (-w * .32, h - y + .07, .125)], [(0, 1, 4, 5), (1, 2, 3, 4)], c, jit=0) for y, c in ((l * .42, CRM), (l * .62, RUST))]; k.ball(BONE, (0, h + .02, 0), .06, 0)
def kalb(k, p, s=1., c=0xcfa565): lat(k, [(.06, 0), (.11, .08), (.045, .19), (.065, .26), (.03, .34)], [c, c, tint(c, .9), c], 6, p, k.R(), 0x6a4424, s=s)
def ampel(k, p, h=.7, c=BARK):
    """Feuerkorb auf Pfahl"""
    k.rod(c, p, (p[0], p[1] + h, p[2]), .035, 4); lat(k, [(.05, 0), (.1, .1)], 0x6b4a2e, 5, (p[0], p[1] + h, p[2]), cap=0x2a1a12); k.ball(EMBER, (p[0], p[1] + h + .13, p[2]), .075, 0, .15, m='g')
def grosszelt(k, p, L, W, h, n=7, hinten=.0, vorn=1.0):
    """Offenes Versammlungszelt: zwei Maste, Bahnen quer über den First, hinten bis zum Boden, vorn hochgebunden"""
    with k.at(p):
        X = lambda i: -L / 2 + L * i / n; H = lambda i: h * (.84 + .16 * math.sin(TAU * i / n) ** 2) if 0 < i < n else h * .8; R = lambda i: (X(i), H(i), 0.); M = lambda i, s: (X(i), (H(i) + (vorn if s > 0 else .55)) / 2 - .1, s * W * .27); A = lambda i: (X(i), vorn, W / 2); B = lambda i: (X(i), .55, -W / 2); C = lambda i: (X(i), hinten, -W / 2 - .12)
        for i in range(n):
            t = i % 2 == 0; c = T if t else mix(CRM, TAN, k.R(0, .4)); f = lambda P: k.add(P, [(0, 1, 2), (0, 2, 3), (2, 1, 0), (3, 2, 0)], c, mt(c), jit=.015); f([M(i, 1), A(i), A(i + 1), M(i + 1, 1)][::-1]); f([R(i), M(i, 1), M(i + 1, 1), R(i + 1)][::-1]); f([R(i + 1), M(i + 1, -1), M(i, -1), R(i)]); f([M(i + 1, -1), B(i + 1), B(i), M(i, -1)]); f([B(i + 1), C(i + 1), C(i), B(i)]); P, Q = A(i), A(i + 1); zwei(k, [P, ((P[0] + Q[0]) / 2, vorn - .17, W / 2 + .03), Q], RUST if t else OCK); zwei(k, [(P[0], P[1] + .07, P[2] - .05), (P[0], P[1], P[2] + .012), (Q[0], Q[1], Q[2] + .012), (Q[0], Q[1] + .07, Q[2] - .05)], RUST)
        for e in (1, -1): i = n if e > 0 else 0; x = X(i); u = x + e * .32; zwei(k, [R(i), M(i, -1), B(i), (u, 0, -W * .42), (u, 0, -W * .1)], TAN, .04); k.rod(WOOD, (e * L / 4, 0, 0), (e * L / 4, h + .42, 0), .06, 6, .7); zwei(k, [(e * L / 4, h + .4, 0), (e * L / 4 + .42, h + .3, .03), (e * L / 4, h + .18, 0)], T)
        for i in (0, 2, 5, 7): x = X(i); k.rod(mix(WOOD, BARK, k.R()), (x, 0, W / 2 + .02), (x, vorn + .12, W / 2 - .02), .038, 4); k.rod(ROPE, (x, vorn + .05, W / 2), (x * 1.03, .0, W / 2 + .42), .01, 3)
def s2_tavern(k):                                                       # Rasthaus der Steppe: offenes Großzelt, Grashütte als Vorratslager, Braten über dem Feuer
    boden(k, 4.45, 4.45, STEPPE); grosszelt(k, (-.42, 0, -1.0), 3.0, 1.75, 1.75); qz(k, 0x7a3a2a, (-.42, .056, -.95), (2.8, 1.5)); [qz(k, c, (-.42 + x, .062, -.6), (.5, 1.0)) for x, c in ((-.95, T), (0, OCK), (.95, T))]; [qz(k, RUST, (-.42 + x, .068, -.6), (.2, .7)) for x in (-.95, .95)]
    bx(k, WOOD2, (-.42, .0, -1.2), (1.9, .42, .3)); bx(k, CUT, (-.42, .42, -1.2), (2.0, .05, .38)); [humpen(k, (-1.2 + i * .3, .47, -1.15), 1.1) for i in range(4)]; [lamp(k, (-.42 + x, .7, -.18), 1.6, DARK) for x in (-.64, .64)]; liegfass(k, (.2, .47, -1.25), 0, .8)
    ghut(k, (1.57, 0, -1.4), .66, 1.0, 12, -.2); bannerp(k, (-1.95, 0, .75), 1.7); [kalb(k, (x, 0, z), 1.15, c) for x, z, c in ((1.95, -.5, 0xd9a24e), (1.7, -.35, 0xb5673a), (2.02, -.2, 0xe0b45c))]
    with k.at((.25, 0, .95)): feu(k, (0, 0, 0), 1.35); [k.beam(BARK, (e * .52, 0, g * .1), (e * .46, .56, -g * .04), .045, .045, 0) for e in (1, -1) for g in (1, -1)]; k.rod(WOOD, (-.62, .52, 0), (.62, .52, 0), .022, 4); k.blob(0x9a5230, (0, .52, 0), (.26, .13, .13), 0, .06); [k.rod(0x8a4628, (e * .2, .5, .06), (e * .34, .42, .1), .035, 4, .5) for e in (1, -1)]
    [lg(k, p, .8, .1, r) for p, r in (((-.62, 0, .85), PI / 2 + .15), ((.1, 0, 1.75), .1), ((1.1, 0, 1.1), PI / 2 - .25))]; [(bx(k, WOOD2, (x, 0, z), (.3, .24, .3), (0, r, 0)), qz(k, T, (x, .245, z), (.16, .3)), humpen(k, (x, .24, z), 1.1)) for x, z, r in ((-1.2, .55, .0), (-1.25, 1.3, .0), (.85, 1.85, 0))]
    with k.at((1.75, 0, 1.0)): [k.beam(BARK, (e * .32, 0, 0), (-e * .08, 1.35, 0), .07, .07, 0) for e in (1, -1)]; k.rod(WOOD2, (-.4, 1.12, 0), (.4, 1.12, 0), .035, 4); tafel(k, (0, 1.08, .06), 'horn', 0, .56, .5, WOOD2)
    ampel(k, (1.35, 0, .2), .8); ampel(k, (-1.0, 0, 1.85), .75); bar(k, (1.45, 0, 1.75), 1.1); bar(k, (1.8, 0, 1.72), 1.1); schild2(k, (-2.0, 0, -.1), .4); k.mark('spots', (-.4, 0, .25), PI)
def s2_outpost(k):                                                      # Späherlager: Hochsitz aus verschnürten Pfosten mit Felldach, Stangenzelt, Feuer, Schilde
    boden(k, 2.85, 2.85, STEPPE); x, z = -.5, -.5; Q = [(a, b) for a in (1, -1) for b in (1, -1)]; [k.rod(mix(WOOD, BARK, k.R()), (x + a * .6, 0, z + b * .6), (x + a * .41, 2.36, z + b * .41), .06, 5, .75) for a, b in Q]; [k.rod(WOOD2, (x - e * .56, .35, z + .56), (x + e * .5, 1.35, z + .49), .03, 4) for e in (1, -1)]; [k.rod(WOOD2, (x + .56, .35, z + e * .5), (x + .5, 1.35, z - e * .46), .03, 4) for e in (1, -1)]
    [k.rod(mix(WOOD2, WOOD, k.R()), (x - .62, 1.45, z - .56 + i * .16), (x + .62, 1.45, z - .56 + i * .16), .065, 4) for i in range(8)]
    for s in range(4):
        with k.at((x, 1.5, z), s * PI / 2): P = [(-.5, .04, .52), (.5, .04, .52), (.47, .42, .5), (-.47, .42, .5)]; zwei(k, P, T if s % 2 == 0 else CRM); s == 0 and zwei(k, [(-.5, .16, .525), (.5, .16, .525), (.49, .24, .525), (-.49, .24, .525)], CRM)
    n = 8; [zwei(k, [(x + math.sin((i - .5) / n * TAU) * .8, 2.28, z + math.cos((i - .5) / n * TAU) * .78), (x + math.sin((i + .5) / n * TAU) * .8, 2.28, z + math.cos((i + .5) / n * TAU) * .78), (x, 2.9, z)], (T, CRM, T, RUST)[i % 4]) for i in range(n)]; [k.rod(BARK, (x - math.sin(a) * .05, 2.75, z - math.cos(a) * .05), (x + math.sin(a) * .16, 3.1, z + math.cos(a) * .16), .018, 3) for a in (.4, 2.5, 4.6)]; leit(k, (x - .05, 0, .55), (x - .05, 1.6, .06), .26)
    zelt2(k, (.78, 0, -.12), .64, 1.35, 8, .25); feu(k, (.0, 0, 1.0), .95, True); [schild2(k, (a, 0, b), r) for a, b, r in ((-1.15, .85, .5), (-.82, 1.08, .25))]; spr(k, (-1.25, 0, .62), (-1.3, .95, .58)); lg(k, (.62, 0, 1.1), .6, .085, .5); bannerp(k, (1.2, 0, .85), 1.35, .4, .62); kalb(k, (.5, 0, .72)); k.mark('spots', (x, 1.52, z), 0)
def s2_pasture(k):                                                      # Viehkral: runder Flechtzaun, offener Schutzbau mit Grasdach und Fellbahnen, Baumtrog
    boden(k, 4.45, 4.45, 0x9aa052, 16, 4, 2, 7); z = -1.36; [pf2(k, x, w, h, .06) for x in (-1.7, -.57, .57, 1.7) for w, h in ((-1.95, .95), (-.95, 1.15))]; [k.rod(WOOD, (-1.8, y, w), (1.8, y, w), .045, 4) for y, w in ((.92, -1.95), (1.12, -.95))]; flz(k, (-1.75, -2.0), (1.75, -2.0), .7, .9)
    rf(k, GRA, (0, 1.02, z), 3.45, 1.15, .62, .13, rows=4, tw=.4, barge=None, eo=.14, ridge=0x8a6a36); [runner(k, (x, 1.02, z), .62, .62, .62, .0, 1.12, 0, RUST, .13, (1, -1), .12) for x in (-1.1, 0, 1.1)]; [k.blob(HEU, (x, .12, z - .05), (.42, .26, .3), 0, .12) for x in (-1.15, 1.15)]; raufe(k, (0, 0, z), 0, .85, BARK)
    R = [(-2.02, -.95), (-2.1, .2), (-1.95, 1.2), (-1.45, 1.9), (-.62, 2.1), None, (.62, 2.1), (1.45, 1.9), (1.95, 1.2), (2.1, .2), (2.02, -.95)]; [flz(k, a, b, .46, 1.0) for a, b in zip(R, R[1:]) if a and b]; [k.rod(BARK, (e * .6, 0, 2.08), (e * .52, 1.5, 2.08), .07, 5, .8) for e in (1, -1)]; k.rod(WOOD, (-.85, 1.25, 2.08), (.85, 1.25, 2.08), .05, 5); [zwei(k, [(x - .2, 1.24, 2.13), (x - .17, .92, 2.15), (x, .8, 2.15), (x + .17, .92, 2.15), (x + .2, 1.24, 2.13)], c) for x, c in ((-.42, RUST), (0, T), (.42, RUST))]
    with k.at((-.5, 0, 2.02), 1.9): [k.rod(WOOD2, (.05, y, 0), (.98, y, 0), .03, 4) for y in (.14, .28, .42)]; [k.rod(BARK, (q, .06, 0), (q, .5, 0), .03, 4) for q in (.1, .9)]
    with k.at((1.72, 0, .35), PI / 2): k.rod(BARK, (-.6, .15, 0), (.6, .15, 0), .17, 7); qz(k, 0x5a3c24, (0, .318, 0), (1.06, .24)); qz(k, WAS, (0, .324, 0), (.98, .17)); qz(k, WAS2, (-.1, .33, .02), (.4, .03))
    heuh(k, (-1.72, 0, -.4), .8); [kalb(k, (x, 0, w), 1.1) for x, w in ((1.78, -.5), (1.55, -.62))]; [bannerp(k, (e * 1.97, 0, -1.05), 1.75, .42, .7) for e in (1, -1)]; k.mark('spots', (0, 0, 1.0), PI)
def s2_windmill(k):                                                     # Bockmühle: Grasgeflecht-Haube auf Pfostengestell, vier Flügel aus bemalten Fellen
    boden(k, 2.85, 2.85, STEPPE); z = -.4; [k.beam(mix(BARK, WOOD, k.R()), (math.sin(a) * .95, 0, z + math.cos(a) * .95), (math.sin(a) * .2, 1.3, z + math.cos(a) * .2), .12, .12) for a in [(i + .5) / 6 * TAU for i in range(6)]]; [k.rod(ROPE, (math.sin(a) * .62, .58, z + math.cos(a) * .62), (math.sin(b) * .62, .58, z + math.cos(b) * .62), .035, 4) for a, b in [((i + .5) / 6 * TAU, (i + 1.5) / 6 * TAU) for i in range(6)]]; k.rod(BARK, (0, 0, z), (0, 1.4, z), .13, 7)
    flecht = [0xb79a4e, 0xa4873f, T, 0xc7ab5c, 0xb0924a, 0xcdb568]; lat(k, [(.42, 1.2), (.62, 1.34), (.66, 1.62), (.64, 1.8), (.6, 2.1), (.44, 2.5), (0, 2.82)], flecht, 10, (0, 0, z), cap=False, jit=.08); k.add([(math.sin(i / 10 * TAU) * .4, 1.2, z + math.cos(i / 10 * TAU) * .4) for i in range(10)], [tuple(range(10))[::-1]], DARK); [lat(k, [(r, y - .02), (r, y + .025)], 0x7a5c30, 10, (0, 0, z), cap=False) for r, y in ((.675, 1.62), (.655, 1.8), (.612, 2.1))]; lat(k, [(.09, 0), (.04, .1), (0, .26)], 0x7a5c30, 6, (0, 2.76, z), cap=False); [k.rod(BARK, (0, 2.78, z), (math.sin(a) * .22, 3.1, z + math.cos(a) * .22), .018, 3) for a in (.5, 2.6, 4.7)]
    zwei(k, [(-.2, 1.38, z + .68), (.2, 1.38, z + .68), (.15, 1.8, z + .66), (-.15, 1.8, z + .66)], DUNK); k.rod(BARK, (0, 2.05, z), (0, 2.05, .62), .065, 6)
    def f():
        for i in range(4):
            with k.at((0, 0, 0), 0, 1, 0, i * PI / 2 + PI / 4): k.rod(BARK, (0, 0, 0), (0, 1.4, 0), .032, 4, .8); [k.rod(WOOD2, (-w, y, .02), (w, y, .02), .018, 3) for y, w in ((.36, .16), (1.3, .26))]; [zwei(k, [(-a, y0, .03), (a, y0, .03), (b, y1, .03), (-b, y1, .03)], c) for y0, y1, a, b, c in ((.36, .66, .16, .14, T), (.66, .98, .14, .18, CRM), (.98, 1.3, .18, .27, T))]; zwei(k, [(-.13, .67, .036), (.13, .67, .036), (0, .94, .036)], RUST); [k.rod(ROPE, (e * .14, .37, .03), (e * .24, 1.3, .03), .009, 3) for e in (1, -1)]
    fluegel(k, (0, 2.05, .64), f, .5, OCK, .09); leit(k, (.0, 0, .62), (.0, 1.42, .28), .28); [msack(k, (x, 0, w), 1.2) for x, w in ((-1.0, .8), (-.75, 1.0))]; mstein(k, (1.0, 0, .85), .27); [lat(k, [(.1, 0), (.17, .12), (.15, .2)], 0xb79a4e, 8, (x, 0, w), cap=0xe6c466) for x, w in ((.55, 1.08), (-1.12, .35))]; bannerp(k, (1.15, 0, -.2), 1.45, .4, .65); kalb(k, (.75, 0, .5)); k.mark('spots', (-.35, 0, 1.0), PI)
def s2_lighthouse(k):                                                   # Feuerturm: hoher Stangenturm mit Flechtwand, Lehmschale mit Küstenfeuer unter dem Fellschirm
    boden(k, 2.85, 2.85, STEPPE); z = -.25; H = 2.65; q = lambda a, y: (math.sin(a) * (.92 - .5 * y / H), y, z + math.cos(a) * (.92 - .5 * y / H)); A = [(i + .5) / 6 * TAU for i in range(6)]; [k.rod(mix(BARK, WOOD, k.R()), q(a, 0), q(a, H), .07, 5, .8) for a in A]; [k.rod(WOOD2, q(A[i], y), q(A[(i + 1) % 6], y + d), .032, 4) for i in range(6) for y, d in ((1.3, .55), (1.85, .55))]
    for y0, y1, c in ((.0, .3, 0xa88448), (.3, .55, T), (.55, .85, 0xb79a4e), (.85, 1.1, 0x9a7a40)): [zwei(k, [tuple(V3(q(A[i], y0))), tuple(V3(q(A[(i + 1) % 6], y0))), tuple(V3(q(A[(i + 1) % 6], y1))), tuple(V3(q(A[i], y1)))], c, .08) for i in range(6)]
    zwei(k, [(-.2, .02, z + .83), (.2, .02, z + .83), (.16, .66, z + .72), (-.16, .66, z + .72)], DUNK); zwei(k, [(.2, .02, z + .86), (.4, .06, z + 1.0), (.3, .66, z + .86), (.12, .68, z + .74)], T); [bx(k, STONE2 if i % 2 else STONE3, (math.sin(a) * .98, 0, z + math.cos(a) * .98), (.3, .18, .26), (0, a, 0)) for i, a in enumerate(A)]
    lat(k, [(.4, H - .1), (.66, H), (.66, H + .08)], [BARK, WOOD2], 8, (0, 0, z), PI / 8, WOOD2); [k.rod(WOOD2, (math.sin(a) * .6, H + .06, z + math.cos(a) * .6), (math.sin(a) * .6, H + .4, z + math.cos(a) * .6), .022, 3) for a in A]; [zwei(k, [(math.sin(a) * .61, H + .16, z + math.cos(a) * .61), (math.sin(b) * .61, H + .16, z + math.cos(b) * .61), (math.sin(b) * .61, H + .38, z + math.cos(b) * .61), (math.sin(a) * .61, H + .38, z + math.cos(a) * .61)], T if i % 2 == 0 else CRM) for i, (a, b) in enumerate(zip(A, A[1:] + [A[0] + TAU]))]
    lat(k, [(.2, 0), (.15, .12), (.34, .3), (.36, .38)], [TERRA, 0xb5673a, RUST], 9, (0, H + .08, z), cap=0x3a2018); [k.ball(c, (a, H + .48, z + b), r, 0, .15, m='g') for a, b, r, c in ((0, 0, .17, 0xffb03a), (.14, .08, .1, EMBER), (-.13, .07, .1, EMBER), (.0, -.15, .1, EMBER))]; k.mark('fire', (0, H + .5, z))
    S = [PI + (i - 2.5) * .52 for i in range(6)]; [zwei(k, [(math.sin(a) * .64, H + .36, z + math.cos(a) * .64), (math.sin(b) * .64, H + .36, z + math.cos(b) * .64), (math.sin(b) * .56, H + 1.12, z + math.cos(b) * .56), (math.sin(a) * .56, H + 1.12, z + math.cos(a) * .56)], (T, CRM)[i % 2]) for i, (a, b) in enumerate(zip(S, S[1:]))]; [zwei(k, [(math.sin(a) * .56, H + 1.12, z + math.cos(a) * .56), (math.sin(b) * .56, H + 1.12, z + math.cos(b) * .56), (math.sin(b) * .2, H + 1.42, z + math.cos(b) * .2 + .05), (math.sin(a) * .2, H + 1.42, z + math.cos(a) * .2 + .05)], (T, RUST)[i % 2]) for i, (a, b) in enumerate(zip(S, S[1:]))]; [k.rod(BARK, (math.sin(a) * .64, H + .05, z + math.cos(a) * .64), (math.sin(a) * .55, H + 1.2, z + math.cos(a) * .55), .026, 3) for a in (S[0], S[2], S[3], S[5])]; k.mark('smoke', (0, H + 1.65, z))
    leit(k, (.28, 1.0, z + .78), (.2, H + .1, z + .5), .24); bannerp(k, (-1.1, 0, .75), 1.5, .42, .7); stp(k, (1.05, 0, .6), 2, 3, .55, .07, PI / 2 - .2); [k.rock(mix(STONE, STONE2, k.R()), (x, -.02, w), (.2, .16, .18), 7) for x, w in ((.6, 1.2), (-.6, 1.2))]; kalb(k, (-.75, 0, .55)); k.mark('spots', (.0, 0, 1.1), PI)
def s2_powdermill(k):                                                   # Pulvermühle: dick mit Grassoden gedecktes Erdhaus, Stampfwerk unter Fellen, Rad am Bach
    boden(k, 4.45, 2.9, STEPPE); gerinne(k, (-1.86, 0, 0), .4, 2.75, STONE3); wrad(k, (-1.86, .64, -.3), .64, .3, c=BARK); z = -.4; x = -.72; lat(k, [(.92, 0), (.9, .3), (.74, .68), (.45, .95), (.14, 1.04)], [0x8a6a44, 0x7c8e44, 0x8c9c4e, 0x98a656], 11, (x, 0, z), jit=.1, cap=DUNK); [k.rod(mix(BARK, WOOD, k.R()), (x + math.sin(a) * .96, 0, z + math.cos(a) * .96), (x + math.sin(a) * .9, .42, z + math.cos(a) * .9), .07, 5) for a in [i / 12 * TAU for i in range(2, 11)]]; [tuft(k, (x + math.sin(a) * .62, .78, z + math.cos(a) * .62), 1.5) for a in (.9, 2.4, 4.0, 5.4)]; k.mark('smoke', (x, 1.1, z))
    with k.at((x, 0, z + .72)): [k.rod(WOOD, (e * .34, 0, .0), (e * .3, .78, .28), .07, 5) for e in (1, -1)]; [bx(k, 0x6b4a2e, (e * .4, 0, .1), (.14, .62, .4)) for e in (1, -1)]; k.rod(WOOD, (-.5, .76, .28), (.5, .76, .28), .07, 5); qd(k, DUNK, (0, .02, .27), (.62, .74)); zwei(k, [(-.3, .72, .33), (-.3, .06, .36), (-.04, .06, .38), (.02, .72, .33)], ROT); zwei(k, [(-.52, .84, -.05), (-.52, .84, .42), (.52, .84, .42), (.52, .84, -.05)], T); zwei(k, [(-.52, .84, .42), (-.26, .66, .45), (0, .84, .42)], T); zwei(k, [(.0, .84, .42), (.26, .66, .45), (.52, .84, .42)], T)
    [zwei(k, [(x + math.sin(a) * .9, .58, z + math.cos(a) * .9), (x + math.sin(a + .5) * .9, .58, z + math.cos(a + .5) * .9), (x + math.sin(a + .5) * .52, 1.0, z + math.cos(a + .5) * .52), (x + math.sin(a) * .52, 1.0, z + math.cos(a) * .52)], T) for a in (.75, -1.25)]
    stampf(k, (.8, 0, -.45), 0, 3, .85, .95, BARK); felldach(k, .2, 1.42, -1.35, -.42, 1.32, 1.22, 5); warn(k, (.12, .78, .95), 0, .42, pole=.78)
    with k.at((1.72, 0, -.85)): lat(k, [(.5, 0), (.48, .2), (.34, .48), (0, .62)], [0x8a6a44, 0x7c8e44, 0x8c9c4e], 9, jit=.1); bx(k, WOOD, (0, 0, .46), (.46, .42, .12)); qd(k, ROT, (0, .03, .525), (.32, .34))
    [pfass(k, p) for p in ((1.5, 0, .12), (1.86, 0, .1), (1.68, 0, .4), (1.68, .34, .2), (.42, 0, .5))]; bannerp(k, (-1.3, 0, 1.1), 1.6, .46, .8); flz(k, (1.0, 1.3), (2.05, 1.1), .36, .6); [lat(k, [(.18, 0), (.21, .05)], TERRA, 8, (a, 0, b), cap=0x46443f) for a, b in ((.85, .62), (.72, 1.05))]; k.mark('spots', (.7, 0, .4), PI)
# ====================================================================== Stil 3: Holzpfahlbau, Blattdächer, behauener Stein
PAL, BAM, BAM2, TEAKW, DSCH = (0xa08a48, 0xc2a85e, 0x77723c, .22, .075, .34), 0xcdb268, 0xa98a48, 0x7a5232, 0x74753c
JS, JS2, JS3, JADE, JRED, JOC = 0xc6bb9f, 0xdcd3ba, 0xaa9f83, 0x2f9f88, 0xb5402c, 0xe2a338
def bam(k, p, w, h, d, ry=0, s=.15, band=True, sides=(0, 1, 3)):
    """Wand aus Bambusrohren mit Querhölzern, Band in Spielerfarbe"""
    with k.at(p, ry):
        bx(k, tint(BAM2, .5), (0, 0, 0), (w - .03, h, d - .03))
        for q in sides:
            W, D = (w / 2, d / 2) if q % 2 == 0 else (d / 2, w / 2)
            with k.at((0, 0, 0), q * PI / 2): lage(k, ((-W, 0, D), (W, 0, D), (W, h, D), (-W, h, D)), 1, s, BAM, BAM2, .008, .024); pl(k, TEAKW, (0, h * .12, D + .004), (2 * W + .04, .05, .03)); pl(k, T if band else TEAKW, (0, h * .78, D + .004), (2 * W + .04, .09, .03))
        [bx(k, TEAKW, (a * w / 2, 0, b * d / 2), (.09, h + .02, .09)) for a in (1, -1) for b in (1, -1)]
def bohlen(k, p, w, d, h, nx=3, nz=2, under=True):
    """Bohlenplattform auf Pfählen; Oberkante p.y + h"""
    with k.at(p):
        bx(k, tint(TEAKW, .75), (0, h - .09, 0), (w, .08, d)); n = max(3, round(w / .24)); [qz(k, mix(TEAKW, 0xa87a48, k.R()), (-w / 2 + w * (i + .5) / n, h - .003, 0), (w / n - .02, d)) for i in range(n)]; under and bx(k, 0x2e2416, (0, 0, -.05), (w - .3, h - .09, d - .3)); [k.rod(mix(BARK, TEAKW, k.R()), (-w / 2 + .08 + (w - .16) * i / (nx - 1), 0, -d / 2 + .07 + (d - .14) * j / (nz - 1)), (-w / 2 + .08 + (w - .16) * i / (nx - 1), h - .05, -d / 2 + .07 + (d - .14) * j / (nz - 1)), .06, 5) for i in range(nx) for j in range(nz)]
def tuch3(k, p, w, d, h, ry=0, f1=1.1, up=.15, sides=(1, -1)):
    """Webtuch über dem First: Spielerfarbe mit hellem und jadegrünem Muster"""
    runner(k, p, w, d, h, 0, f1, ry, JOC, up, sides, .13)
    with k.at(p, ry):
        for s in sides: f = lambda x, t: (x, h * (1 - t) + up + .04, s * d * t); D = lambda m, q, c, o: k.add([(x, y + o, z) for x, y, z in (f(0, m - q), f(w * .3, m), f(0, m + q), f(-w * .3, m))], [(3, 2, 1, 0) if s > 0 else (0, 1, 2, 3)], c, jit=0); D(f1 * .55, .16, 0xf6e7a8, 0); D(f1 * .55, .08, JADE, .008)
def banane(k, p, s=1., n=6):
    """Bananenstaude"""
    with k.at(p, k.R(0, 6), s):
        k.rod(0x8f8a48, (0, 0, 0), (0, .8, 0), .08, 5, .6)
        for i in range(n):
            a = i / n * TAU + k.R(-.15, .15); L = k.R(.6, .75); q = lambda t, y, b: (math.sin(a) * t * L + math.cos(a) * b, .78 + y, math.cos(a) * t * L - math.sin(a) * b); c = mix(0x4f8f38, 0x8abf4a, k.R()); zwei(k, [q(.05, 0, 0), q(.5, .2, .13), q(1.05, -.1, .0), q(.5, .26, 0)], c, .06); zwei(k, [q(.05, 0, 0), q(.5, .26, 0), q(1.05, -.1, 0), q(.5, .2, -.13)], tint(c, .86), .06)
def ampel3(k, p, h=.75, c=TEAKW):
    """Lampenpfahl mit Blattschirm"""
    k.rod(c, p, (p[0], p[1] + h, p[2]), .035, 4); bx(k, GLOW, (p[0], p[1] + h, p[2]), (.11, .13, .11), m='g'); k.cone(0x8a7a3c, (p[0], p[1] + h + .12, p[2]), .13, .12, 6)
def banner3(k, p, h=1.7, w=.46, l=.8, ry=0):
    """Banner mit Rautenmuster auf Steinsockel"""
    with k.at(p, ry): bx(k, JS, (0, 0, 0), (.24, .16, .24)); k.rod(TEAKW, (0, .1, 0), (0, h, 0), .045, 5); hang(k, (0, h - .1, .07), w, l, rod=JOC); z = .125; [k.add([(0, h - .1 - l * .5 - q, z + o), (q, h - .1 - l * .5, z + o), (0, h - .1 - l * .5 + q, z + o), (-q, h - .1 - l * .5, z + o)], [(0, 1, 2, 3)], c, jit=0) for q, c, o in ((w * .3, 0xf6e7a8, 0), (w * .16, JADE, .006))]; k.cone(JOC, (0, h, 0), .07, .12, 4)
def obst(k, p, cs=(0xe6b93a, 0xd8483c, 0x7fae4a)): lat(k, [(.08, 0), (.13, .06)], BAM2, 7, p, cap=0x6a5228); [k.ball(cs[i % 3], (p[0] + math.sin(i * 2.1) * .055, p[1] + .085, p[2] + math.cos(i * 2.1) * .055), .05, 0) for i in range(3)]
def s3_tavern(k):                                                       # Gasthaus auf Pfählen: Steinsockel, Bambuswände, großes Blattdach, runde Schankhütte, Lichterketten
    boden(k, 4.45, 4.45, DSCH, 16, 5, 2, 5); z = -1.2; mw(k, (-.35, 0, z), 3.5, .34, 1.75, JS, JS2, 2, .46, .97); bohlen(k, (-.35, .3, z + .14), 3.3, 1.75, .1, under=False); bam(k, (-.35, .4, z - .12), 2.7, .8, 1.1); qd(k, DUNK, (-.35, .42, z + .45), (.5, .68)); zwei(k, [(-.6, 1.12, z + .5), (-.34, 1.12, z + .5), (-.42, .46, z + .55), (-.6, .46, z + .52)], T)
    for x in (-1.3, .6): pl(k, TEAKW, (x, .6, z + .43), (.5, .44, .04)); qd(k, GLOW, (x, .64, z + .475), (.4, .34), 'g'); [qd(k, TEAKW, (x + e * .1, .64, z + .48), (.03, .34)) for e in (1, -1)]
    [k.rod(TEAKW, (-.35 + x, .4, z + .92), (-.35 + x, 1.22, z + .92), .05, 5) for x in (-1.55, -.55, .55, 1.55)]; [k.rod(BAM2, (-.35 + a, .68, z + .92), (-.35 + b, .68, z + .92), .03, 4) for a, b in ((-1.55, -.55), (.55, 1.55))]; wf(k, PAL, (-.35, 1.2, z + .02), 2.95, 1.5, 1.2, .18, rows=5, tw=.4, hipc=0x77723c, e=1.0, under=True); [tuch3(k, (a, 1.2, z + .02), .5, .93, 1.2, 0, .97) for a in (-1.0, .3)]; [k.beam(TEAKW, (-.35 + x, 2.28, z + e * .24), (-.35 + x, 2.6, z - e * .1), .05, .05, 0) for x in (-.95, 0, .95) for e in (1, -1)]
    [bx(k, JS2, (-.35, 0, z + 1.1 + i * .17), (.8, .28 - i * .14, .18)) for i in range(2)]; [ampel3(k, (-.35 + e * .55, 0, z + 1.2), .7) for e in (1, -1)]
    with k.at((1.35, 0, .05)): lat(k, [(.62, 0), (.62, .4)], BAM2, 9, cap=0x6a5228); lat(k, [(.66, .38), (.66, .44)], 0xa87a48, 9, cap=0xc2935c); lat(k, [(.46, .44), (.44, .46)], TEAKW, 9, cap=0x4a3420); [k.rod(TEAKW, (math.sin(a) * .56, 0, math.cos(a) * .56), (math.sin(a) * .54, 1.1, math.cos(a) * .54), .04, 4) for a in (.75, 2.35, 3.95, 5.5)]; cf(k, PAL, (0, 1.04, 0), .8, .7, 9, 3, band=lambda i, j: j == 1 and i % 3 != 2, tip=JOC); [humpen(k, (math.sin(a) * .55, .44, math.cos(a) * .55), 1.05, JS2, 0xe6b93a) for a in (-.6, .0, .5, 1.1)]; jug(k, (.1, .46, -.1), 1.1, JRED, JOC); liegfass(k, (-.18, .46, .02), .3, .7)
    tisch(k, (-1.35, 0, .55), .1, c=0xa87a48, c2=TEAKW); tisch(k, (-.1, 0, .85), -.2, c=0xa87a48, c2=TEAKW); obst(k, (-1.3, .3, .58)); obst(k, (-.05, .3, .83)); [bx(k, TEAKW, (1.45 + math.sin(a) * .95, 0, .05 + math.cos(a) * .95), (.17, .24, .17)) for a in (-.35, .2, .75)]
    ausleger(k, (.35, 0, 1.75), 'schale', 1.4, 0, TEAKW); lichter(k, (-1.9, 1.15, z + .92), (-1.95, 1.4, 1.5), 4, .16); lichter(k, (-1.95, 1.45, 1.6), (.35, 1.3, 1.75), 6, .22); banner3(k, (-1.95, 0, 1.6), 1.7); banane(k, (1.7, 0, -1.7), .7); banane(k, (1.78, 0, 1.78), .58, 5); [krug(k, q) for q in ((-1.0, 1.75), (-.75, 1.9))]; bar(k, (1.4, 0, 1.75), 1.1); k.mark('spots', (.6, 0, 1.1), PI)
def s3_outpost(k):                                                      # Waldposten: Pfahlausguck mit Blattdach, Hängematte, Steinplatten und Feuer
    boden(k, 2.85, 2.85, DSCH, 15, 5, 2, 4); x, z = -.5, -.5; mw(k, (x, 0, z), 1.35, .24, 1.35, JS, JS2, 1, .42, .96); [k.rod(mix(BARK, TEAKW, k.R()), (x + a * .55, .2, z + b * .55), (x + a * .42, 2.4, z + b * .42), .06, 5, .85) for a in (1, -1) for b in (1, -1)]; [k.rod(BAM2, (x - e * .52, .4, z + .55), (x + e * .48, 1.3, z + .5), .032, 4) for e in (1, -1)]; [k.rod(BAM2, (x + .54, .4, z + e * .5), (x + .49, 1.3, z - e * .46), .032, 4) for e in (1, -1)]; bohlen(k, (x, 1.3, z), 1.25, 1.25, .14, 2, 2, False)
    for s in range(4):
        with k.at((x, 1.44, z), s * PI / 2): [k.rod(BAM if i % 2 else BAM2, (-.5 + i * .2, 0, .56), (-.5 + i * .2, .34, .56), .035, 4) for i in range(6)] if s < 2 else pl(k, BAM2, (0, 0, .54), (1.1, .34, .04)); k.rod(TEAKW, (-.58, .34, .56), (.58, .34, .56), .035, 4); s != 2 and zwei(k, [(-.34, .34, .62), (-.34, -.12, .62), (0, -.24, .63), (.34, -.12, .62), (.34, .34, .62)], T)
    cf(k, PAL, (x, 2.28, z), .88, .85, 9, 4, band=lambda i, j: i % 3 == 0 and j < 3, tip=JOC); leit(k, (x + .1, 0, .55), (x + .1, 1.55, .12), .26, BAM2)
    [k.rod(TEAKW, p, (p[0], .9, p[2]), .05, 5) for p in ((.45, 0, -.65), (1.25, 0, .35))]; n = 5; q = lambda i, e: (.45 + .8 * i / n - .10 * e * math.sin(i / n * PI) * 1.6, .78 - .9 * (i / n) * (1 - i / n) + abs(e) * .06, -.65 + 1.0 * i / n + .08 * e * math.sin(i / n * PI) * 1.6); [zwei(k, [q(i, 1), q(i + 1, 1), q(i + 1, -1), q(i, -1)], T if i % 2 == 0 else JOC) for i in range(n)]
    pf(k, PAL, (.95, 1.0, -.55), .85, .75, .28, .1, 0, 2, .4, barge=TEAKW); [k.rod(TEAKW, (a, 0, b), (a, h, b), .04, 4) for a, b, h in ((.62, -.2, 1.0), (1.32, -.2, 1.0), (.62, -.92, 1.25), (1.32, -.92, 1.25))]; feu(k, (.15, 0, .95), .9, True); banner3(k, (1.15, 0, .95), 1.35, .4, .65); krug(k, (-1.15, .8), (-.95, 1.05)); obst(k, (.65, 0, 1.15)); banane(k, (-1.0, 0, .45), .6, 5); k.mark('spots', (x, 1.46, z), 0)
def s3_pasture(k):                                                      # Waldweide: Bambuszaun zwischen Steinpfosten, offener Stall mit Blattdach, Steintrog
    boden(k, 4.45, 4.45, 0x83914a, 16, 5, 2, 7); z = -1.42; mw(k, (0, 0, z), 3.9, .12, 1.15, JS3, JS, 1, .5, .99); [fru(k, JS, (x, 0, z + .44), .24, .36, .24, .85) for x in (-1.75, -.6, .6, 1.75)]; [k.rod(TEAKW, (x, .1, z + w), (x, h, z + w), .06, 5) for x in (-1.75, -.6, .6, 1.75) for w, h in ((.44, 1.12), (-.44, 1.12))]; [k.rod(TEAKW, (-1.9, 1.1, z + w), (1.9, 1.1, z + w), .05, 4) for w in (.44, -.44)]; bam(k, (0, .1, z - .46), 3.5, .62, .08, 0, .2, sides=(0,))
    wf(k, PAL, (0, 1.08, z), 3.5, 1.0, .8, .18, rows=4, tw=.47, hipc=0x77723c, e=1.35); [tuch3(k, (x, 1.08, z), .54, .68, .8, 0, .97) for x in (-.95, 0, .95)]; [k.blob(HEU, (x, .2, z - .05), (.42, .24, .3), 0, .12) for x in (-1.15, 1.15)]; raufe(k, (0, .1, z), 0, .85, TEAKW)
    P = [(-2.08, -.9), (-2.08, .55), (-2.05, 2.05), (-.65, 2.08), None, (.65, 2.08), (2.05, 2.05), (2.08, .55), (2.08, -.9)]
    for a, b in zip(P, P[1:]):
        if a and b: [k.rod(BAM if i % 2 else BAM2, (a[0], y, a[1]), (b[0], y, b[1]), .04, 4) for i, y in enumerate((.16, .4))]; m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); k.rod(TEAKW, (m[0], 0, m[1]), (m[0], .55, m[1]), .045, 4)
    [(fru(k, mix(JS, JS3, k.R()), (a, 0, b), .26, .56, .26, .82), k.cone(JS2, (a, .56, b), .16, .11, 4, ph=PI / 4)) for a, b in (P[1], P[2], P[6], P[7])]; [(mw(k, (e * .65, 0, 2.08), .3, .95, .28, JS, JS2, 3, .32, .86), bx(k, JRED, (e * .65, .95, 2.08), (.32, .08, .3)), k.cone(JS2, (e * .65, 1.03, 2.08), .17, .14, 4, ph=PI / 4)) for e in (1, -1)]
    with k.at((-.5, 0, 2.0), 1.9): [k.rod(BAM, (.03, y, 0), (.98, y, 0), .03, 4) for y in (.14, .28, .42)]; [k.rod(TEAKW, (q, .06, 0), (q, .5, 0), .035, 4) for q in (.1, .9)]
    with k.at((1.74, 0, .4), PI / 2): mw(k, (0, 0, 0), 1.1, .26, .38, JS, JS2, 1, .36, 1., sides=(0, 1, 2, 3)); qz(k, WAS, (0, .268, 0), (.94, .24)); qz(k, WAS2, (-.1, .274, .03), (.4, .04))
    banane(k, (-1.72, 0, 1.64), .74); heuh(k, (-1.72, 0, -.4), .78); obst(k, (1.75, 0, -.45)); [banner3(k, (e * 1.95, 0, -.98), 1.7, .42, .7) for e in (1, -1)]; k.mark('spots', (0, 0, 1.0), PI)
def s3_windmill(k):                                                     # Blattflügelmühle: gestufter Steinsockel, Bambusturm, Blattkegel, sechs geflochtene Flügel
    boden(k, 2.85, 2.85, DSCH, 15, 5, 2, 4); z = -.42; mw(k, (0, 0, z), 1.75, .3, 1.75, JS, JS2, 1, .45, .95); mw(k, (0, .3, z), 1.45, .34, 1.45, JS2, JS, 1, .42, .95); [bx(k, JS2, (0, 0, z + .78 + i * .17), (.6, .52 - i * .17, .18)) for i in range(3)]; n = 8
    r = lambda y: .62 - .17 * (y - .64) / 1.5; lat(k, [(r(.64) - .015, .64), (r(2.14) - .015, 2.14)], tint(BAM2, .5), n, (0, 0, z), PI / n, False); Q = lambda a, y, o=0.: (math.sin(a) * (r(y) + o), y, z + math.cos(a) * (r(y) + o))
    for i in range(n): a, b = (i - .5) / n * TAU, (i + .5) / n * TAU; lage(k, (Q(a, .64), Q(b, .64), Q(b, 2.14), Q(a, 2.14)), 1, .15, BAM, BAM2, .0, .02); k.rod(TEAKW, Q(a, .62, .0), Q(a, 2.16, .0), .045, 4); [k.add([Q(a, y, .03), Q(b, y, .03), Q(b, y + d, .03), Q(a, y + d, .03)], [(0, 1, 2, 3)], c, mt(c), jit=.02) for y, d, c in ((.95, .06, TEAKW), (1.5, .2, T), (1.95, .06, TEAKW))]
    cf(k, PAL, (0, 2.1, z), .82, .85, 9, 4, band=lambda i, j: j == 1, tip=JOC); k.rod(TEAKW, (0, 2.0, z), (0, 2.0, .62), .065, 6); qd(k, DUNK, (0, .66, z + .6), (.34, .56)); zwei(k, [(-.17, 1.2, z + .62), (.02, 1.2, z + .62), (-.05, .7, z + .68), (-.17, .7, z + .66)], T)
    def f():
        for i in range(6):
            with k.at((0, 0, 0), 0, 1, 0, i * TAU / 6): k.rod(TEAKW, (0, 0, 0), (0, 1.36, 0), .026, 4, .7); L = [(0, .2), (.15, .5), (.19, .85), (.12, 1.15), (0, 1.38)]; [(zwei(k, [(0, .2, .02), (e * .15, .5, .05), (e * .185, .72, .055), (0, .72, .02)], PAL[1] if e > 0 else PAL[0], .05), zwei(k, [(0, .72, .02), (e * .185, .72, .055), (e * .17, .95, .05), (e * .1, 1.18, .04), (0, 1.38, .02)], T if e > 0 else JOC if i % 2 else T)) for e in (1, -1)]
    fluegel(k, (0, 2.0, .64), f, .5, JOC, .09); [msack(k, (x, 0, w), 1.2) for x, w in ((-1.08, .72), (-.85, .95))]; mstein(k, (1.02, 0, .85), .27); [obst(k, (x, 0, w), c) for x, w, c in ((.6, 1.12, (0xe6c466, 0xf2d27a, 0xe6b93a)), (-1.15, 1.12, (0xe6c466, 0xf2d27a, 0xe6b93a)))]; banane(k, (1.03, 0, -1.02), .6, 5); krug(k, (1.2, .35)); k.mark('spots', (-.45, 0, 1.15), PI)
def s3_lighthouse(k):                                                   # Leuchtturm: schlanker Turm aus behauenem Stein, Bohlengalerie auf Streben, Feuerschale unter hohem Blattdach
    boden(k, 2.85, 2.85, DSCH, 15, 5, 2, 4); z = -.3; mw(k, (0, 0, z), 1.75, .45, 1.75, JS3, JS, 1, .5, .95); mw(k, (0, .45, z), 1.3, 1.75, 1.3, JS, JS2, 6, .42, .78); H = 2.36
    for a in range(4):
        with k.at((0, 0, z), a * PI / 2): w = lambda y: .65 - .143 * (y - .45) / 1.75; [k.add([(-w(y), y, w(y) + .022), (w(y), y, w(y) + .022), (w(y + d), y + d, w(y + d) + .022), (-w(y + d), y + d, w(y + d) + .022)], [(0, 1, 2, 3)], c, mt(c), jit=.02) for y, d, c in (((1.42, .3, T), (1.34, .07, JOC), (1.73, .07, JOC)) if a != 2 else ())]; [k.beam(TEAKW, (e * .42, 1.85, .5), (e * .6, H - .04, .74), .07, .07, 0) for e in (1, -1)]
    bohlen(k, (0, H - .12, z), 1.6, 1.6, .16, 2, 2, False); [k.rod(BAM2, (math.sin(a) * .74 + math.cos(a) * u, H + .02, z + math.cos(a) * .74 - math.sin(a) * u), (math.sin(a) * .74 + math.cos(a) * u, H + .34, z + math.cos(a) * .74 - math.sin(a) * u), .026, 3) for a in (0, PI / 2, PI, -PI / 2) for u in (-.74, -.25, .25)]; [k.rod(BAM, (math.sin(a) * .74 - math.cos(a) * .76, H + y, z + math.cos(a) * .74 + math.sin(a) * .76), (math.sin(a) * .74 + math.cos(a) * .76, H + y, z + math.cos(a) * .74 - math.sin(a) * .76), .028, 4) for a in (0, PI / 2, PI, -PI / 2) for y in (.2, .34)]
    [k.rod(TEAKW, (a * .46, H, z + b * .46), (a * .36, H + 1.26, z + b * .36), .045, 5) for a in (1, -1) for b in (1, -1)]; lat(k, [(.2, 0), (.14, .08), (.34, .26), (.36, .34)], [JS, JRED, JOC], 9, (0, H + .04, z + .05), cap=0x3a2018); [k.ball(c, (a, H + .42, z + .05 + b), r, 0, .15, m='g') for a, b, r, c in ((0, 0, .17, 0xffb03a), (.14, .1, .1, EMBER), (-.13, .09, .1, EMBER), (.02, -.15, .1, EMBER))]; k.mark('fire', (0, H + .44, z + .05)); cf(k, PAL, (0, H + 1.2, z - .04), .64, .66, 9, 3, band=lambda i, j: i % 3 == 0, tip=JOC); k.mark('smoke', (0, H + 1.95, z))
    pl(k, JADE, (0, .45, z + .63), (.5, .78, .06)); qd(k, 0x6b3f24, (0, .45, z + .695), (.36, .64)); qd(k, JOC, (0, .72, z + .7), (.36, .05)); [bx(k, JS2 if i else JS, (0, 0, z + 1.0 + i * .16), (.62, .3 - i * .15, .17)) for i in range(2)]; [k.add([(e * .66, .86, z + .11), (e * .66, .86, z - .11), (e * .635, 1.2, z - .11), (e * .635, 1.2, z + .11)], [(0, 1, 2, 3) if e > 0 else (3, 2, 1, 0)], GLOW, 'g') for e in (1, -1)]
    [banner3(k, (e * 1.08, 0, .82), 1.45, .4, .68) for e in (1, -1)]; banane(k, (-1.05, 0, -.95), .72); [k.rock(mix(JS3, STONE, k.R()), (x, -.02, w), (.2, .15, .17), 7) for x, w in ((1.22, -.2), (-.72, 1.2))]; krug(k, (.72, 1.1), (.5, 1.22)); stp(k, (1.15, 0, .15), 2, 3, .5, .07, PI / 2); k.mark('spots', (0, 0, 1.15), PI)
def s3_powdermill(k):                                                   # Pulvermühle: starke Quadermauern mit leichtem Blattdach, Bambusrad, offenes Stampfwerk, Steinlager
    boden(k, 4.45, 2.9, DSCH, 15, 4, 2, 4); gerinne(k, (-1.86, 0, 0), .4, 2.75, JS); wrad(k, (-1.86, .66, -.3), .66, .3, c=BAM2, c2=BAM); x, z = -.72, -.48; mw(k, (x, 0, z), 1.65, .98, 1.5, JS, JS2, 4, .42, .93); bx(k, JRED, (x, .97, z), (1.62, .12, 1.48)); [mw(k, (x + e * .76, 0, .3), .3, .78, .34, JS3, JS, 3, .3, .8) for e in (1, -1)]; [k.rod(TEAKW, (x + a * .6, 1.08, z + b * .54), (x + a * .6, 1.4, z + b * .54), .05, 4) for a in (1, -1) for b in (1, -1)]; wf(k, PAL, (x, 1.36, z), 1.4, 1.25, .75, .2, rows=3, tw=.4, hipc=0x77723c, e=.35); tuch3(k, (x, 1.36, z), .54, .825, .75, 0, .97)
    pl(k, JADE, (x, 0, .25), (.62, .82, .05)); qd(k, 0x9a2f24, (x, .0, .31), (.46, .68)); [qd(k, JOC, (x, y, .316), (.46, .05)) for y in (.18, .48)]; warn(k, (.0, .78, .95), 0, .42, pole=.78); stampf(k, (.75, 0, -.38), 0, 3, .85, .95, TEAKW); [k.rod(TEAKW, (q, 0, w), (q, 1.25, w), .045, 4) for q in (.22, 1.28) for w in (-1.25, -.62)]; pf(k, PAL, (.75, 1.2, -.92), 1.1, .62, .26, .12, 0, 2, .4, barge=TEAKW, band=lambda u, i: i == 0)
    with k.at((1.74, 0, -.75)): mw(k, (0, 0, 0), .8, .56, .9, JS3, JS, 2, .4, .9); bx(k, JS2, (0, .55, 0), (.84, .12, .94)); bx(k, JS, (0, .67, 0), (.6, .1, .7)); pl(k, ROT, (0, .0, .44), (.36, .44, .03)); qd(k, JOC, (0, .2, .475), (.36, .05))
    [pfass(k, p) for p in ((1.5, 0, .18), (1.86, 0, .14), (1.68, 0, .44), (1.68, .34, .24), (.35, 0, .5))]; banner3(k, (-1.3, 0, 1.12), 1.6, .46, .75); [lat(k, [(.2, 0), (.23, .05)], BAM2, 8, (a, 0, b), cap=0x46443f) for a, b in ((.85, .7), (.7, 1.12))]; mw(k, (1.65, 0, 1.18), .95, .3, .22, JS, JS2, 2, .34, .96, .12); banane(k, (.28, 0, -1.1), .48, 5); k.mark('spots', (.6, 0, .5), PI)
# ====================================================================== Stil 4: Putz, Säulen, rote Ziegel, Marmor
ZG = (0xd8734a, 0xc35d3a, 0xe69a68, .14, .05, 0)
def sae(k, p, h, r=.08, c=E.MARM, n=6):
    """Schlanke Säule, sparsam"""
    with k.at(p): bx(k, tint(c, .94), (0, 0, 0), (r * 2.8, .06, r * 2.8)); lat(k, [(r * 1.1, .06), (r * .86, h - .1), (r * 1.3, h - .05)], [c, tint(c, 1.02)], n, jit=.02, cap=False); bx(k, tint(c, .98), (0, h - .05, 0), (r * 2.8, .05, r * 2.8))
def laube(k, p, w, d, h=1.05, trauben=True):
    """Weinlaube: Pfosten, Balken, Blätter und Trauben"""
    with k.at(p):
        [bx(k, OAKW, (a * w / 2, 0, b * d / 2), (.08, h, .08)) for a in (1, -1) for b in (1, -1)]; [bx(k, OAKW, (0, h, b * d / 2), (w + .3, .07, .07)) for b in (1, -1)]; [bx(k, tint(OAKW, 1.2), (-w / 2 + w * i / 4, h + .06, 0), (.05, .05, d + .3)) for i in range(5)]
        nx, nz = 6, 5; G = [[(-w / 2 - .12 + (w + .24) * i / nx + k.R(-.07, .07), h + k.R(.1, .34), -d / 2 - .12 + (d + .24) * j / nz + k.R(-.07, .07)) for i in range(nx + 1)] for j in range(nz + 1)]; loch = {(1, 1), (4, 2), (2, 3), (5, 0), (0, 4), (3, 0)}
        for j in range(nz):
            for i in range(nx): (i, j) in loch or k.add([G[j + 1][i], G[j + 1][i + 1], G[j][i + 1], G[j][i]], [(0, 1, 2), (0, 2, 3)], k.pick([0x4a7f34, 0x6ea042, 0x8ab850, 0x5c9038, 0xa2b64c]), jit=.2)
        for i in range(nx): A, B = G[nz][i], G[nz][i + 1]; k.add([A, ((A[0] + B[0]) / 2, h - k.R(.06, .2), d / 2 + .16), B], [(0, 1, 2)], mix(0x4a8236, 0x84b452, k.R()), jit=.1)
        trauben and [lat(k, [(0, -.17), (.065, -.05), (.04, .02)], 0x7a3f8a, 5, (-w / 2 + w * (i + .5) / 4, h, d / 2 + .05), k.R(), cap=False) for i in range(4)]
def kra(k, p, s=1., c=TERRA): lat(k, [(.03, 0), (.1, .13), (.09, .24), (.035, .32), (.055, .38)], [c, 0x2f2622, c, c], 7, p, k.R(), 0x3a2418, s=s)
def zaun4(k, a, b, h=.46):
    """Lattenzaun mit gekreuzten Streben"""
    L = math.dist(a, b); n = max(1, round(L / .72)); ry = math.atan2(a[1] - b[1], b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), ry): [bx(k, E.BALK, (-L / 2 + L * i / n, 0, 0), (.08, h + .06, .08)) for i in range(n + 1)]; bx(k, tint(E.BALK, 1.2), (0, h - .07, 0), (L, .06, .05)); [k.beam(tint(E.BALK, 1.1), (-L / 2 + L * i / n, .05 if e > 0 else h - .08, .0), (-L / 2 + L * (i + 1) / n, h - .08 if e > 0 else .05, .0), .04, .03, 0) for i in range(n) for e in (1, -1)]
def s4_tavern(k):                                                       # Schankhaus: Theke mit eingelassenen Krügen, Ziegeldach, Turmzimmer, Weinlaube, Amphoren
    E.bod(k, 4.45, 4.45, 0xc2ad7c, 16, 3, 2); E.pfl(k, (.35, 0, .9), 3.2, 2.3, s=.56, y=.05); z = -1.35; E.vw(k, (-.3, 0, z), 3.2, 1.15, 1.35, zi=2); E.zd(k, (-.3, 1.15, z), 3.2, 1.35, .55, .14, rows=3, tw=.4, band=lambda u, i: abs(u - .24) < .07 or abs(u - .5) < .06, geis=None); E.gie(k, (-1.86, 1.15, z), 1.35, .5, -PI / 2, E.PUTZ)
    E.vw(k, (1.35, 0, z + .1), 1.3, 1.95, 1.5, sock=E.SOCK, zi=1); E.zw(k, (1.35, 1.95, z + .1), 1.3, 1.5, .5, .13, rows=2, tw=.4, band=lambda u, i, q: i == 0); [E.bo(k, (1.35 + e * .3, 1.28, z + .85), .24, .44, 0, GLOW, E.MARM, 'g', e=.05) for e in (1, -1)]; E.bo(k, (2.0, 1.28, z + .1), .24, .44, PI / 2, GLOW, E.MARM, 'g', e=.05)
    E.bo(k, (-1.4, 0, z + .675), .5, .84, leaf=0x8a3a2a); [E.bo(k, (x, .36, z + .675), .36, .5, 0, GLOW, E.MARM, 'g', e=.06) for x in (-.65, .05)]; hang(k, (-.3, 1.0, z + .72), .3, .42)
    with k.at((1.2, 0, -.05)):                                          # Theke über Eck, darin drei Krüge, darüber Markise
        for p, d in (((0, 0, .35), (1.55, .5, .34)), ((-.62, 0, -.12), (.34, .5, .66))): bx(k, E.ZIEG, p, d); bx(k, E.MARM, (p[0], .5, p[2]), (d[0] + .08, .06, d[2] + .08))
        pl(k, T, (0, .1, .522), (1.4, .28, .02)); [pl(k, E.BRZ2, (x, .14, .545), (.2, .2, .01)) for x in (-.5, 0, .5)]; [lat(k, [(.13, .56), (.12, .6)], TERRA, 8, (x, 0, w), cap=0x4a1a20) for x, w in ((-.25, .35), (.12, .35), (.49, .35), (-.62, -.1))]; [humpen(k, (x, .56, .46), 1.1, TERRA, 0x7a2a3a) for x in (-.6, -.05, .62)]
    awn(k, (1.2, 1.2, -.48), 1.7, 1.0, .18, 6); [k.rod(E.BALK, (1.2 + e * .8, 0, .48), (1.2 + e * .8, 1.02, .48), .03, 4) for e in (1, -1)]
    laube(k, (-1.15, 0, .55), 1.5, 1.3, 1.05); tisch(k, (-1.15, 0, .55), 0, .8, c=0xb98a5a, c2=E.MARM2); tisch(k, (.1, 0, 1.45), .25, c=0xb98a5a, c2=E.MARM2); tisch(k, (1.35, 0, 1.4), -.15, c=0xb98a5a, c2=E.MARM2); ausleger(k, (-.62, 0, 1.85), 'flasche', 1.4, 0, E.BALK)
    [kra(k, p, 1.1, c) for p, c in (((-1.95, 0, 1.6), TERRA), ((-1.7, 0, 1.75), 0xd9a55a), ((-1.98, 0, 1.95), 0xb5573a), ((2.02, 0, -.25), TERRA))]; liegfass(k, (2.0, 0, .75), -.2); mast(k, (2.05, 0, 2.0), 1.75, .75, .46); E.zyp(k, (-2.02, 0, -.45), .85); k.mark('spots', (.0, 0, .55), PI)
def s4_outpost(k):                                                      # Signalposten: Steinsockel mit Holzgeschoss und Ziegeldach, Lederzelt, Feuer hinter Schanzpfählen
    E.bod(k, 2.85, 2.85, E.G8, 14, 3, 2); fleck(k, .4, .6, .4, tint(E.G8, 1.3)); x, z = -.5, -.5; mw(k, (x, 0, z), 1.3, .95, 1.3, 0xd9c9a4, 0xc4b088, 3, .4, .97); bx(k, E.MARM2, (x, .93, z), (1.36, .07, 1.36)); E.bo(k, (x, 0, z + .645), .38, .62, leaf=0x8a3a2a)
    [bx(k, E.BALK, (x + a * .52, 1.0, z + b * .52), (.1, 1.0, .1)) for a in (1, -1) for b in (1, -1)]; bx(k, 0xa87a48, (x, 1.0, z), (1.5, .07, 1.5))
    for s in range(4):
        with k.at((x, 1.07, z), s * PI / 2): bx(k, E.BALK, (0, .3, .7), (1.48, .06, .06)); [k.beam(E.BALK, (e * .7, .02, .7), (0, .32, .7), .04, .04, 0) for e in (1, -1)]; s != 2 and hang(k, (0, .3, .75), .5, .55)
    E.zw(k, (x, 2.0, z), 1.2, 1.2, .5, .16, rows=2, tw=.38, band=lambda u, i, q: i == 0); mast(k, (x, 2.55, z), .5, .6, .38); leit(k, (x + .48, 0, .5), (x + .48, 1.15, .22), .24)
    E.zelt8(k, (.82, 0, -.05), .95, 1.25, .92, -.2, 5, (0, 2, 4), E.LEDER, zip_=False); feu(k, (.05, 0, 1.0), .95, True); palis(k, (-1.32, .45), (-1.28, 1.25), .45); palis(k, (.4, -1.3), (1.3, -1.25), .5); kra(k, (-.85, 0, .75)); kra(k, (-1.0, 0, 1.0), .9, 0xd9a55a); E.scu(k, (.6, .22, 1.2), ry=.3, rx=-.3); spr(k, (1.2, 0, .75), (1.22, 1.0, .72)); k.mark('spots', (x, 1.1, z), 0)
def s4_pasture(k):                                                      # Viehhof: offene Säulenhalle mit Ziegeldach, Balkenzaun, Marmortränke, Ölbaum
    E.bod(k, 4.45, 4.45, 0xa2a55e, 16, 4, 2); [fleck(k, k.R(-1.4, 1.4), k.R(-.4, 1.6), k.R(.25, .4), tint(0xa2a55e, q), .7, .046 + i * .003) for i, q in enumerate((1.25, 1.15, 1.3, 1.2))]; z = -1.5; E.vw(k, (0, 0, z - .46), 3.9, 1.05, .2, zi=2, ges=False); [E.vw(k, (e * 1.85, 0, z), .2, 1.05, 1.1, zi=0, ges=False) for e in (1, -1)]; [sae(k, (x, 0, z + .46), 1.05, .085) for x in (-.62, .62)]; bx(k, E.MARM, (0, 1.04, z + .46), (3.95, .09, .22))
    E.zd(k, (0, 1.12, z), 3.75, 1.1, .5, .12, rows=3, tw=.44, band=lambda u, i: abs(abs(u - .5) - .28) < .09, geis=None); [E.gie(k, (e * 1.86, 1.1, z), 1.1, .46, e * PI / 2, E.PUTZ) for e in (1, -1)]; [k.blob(HEU, (x, .12, z), (.42, .26, .3), 0, .12) for x in (-1.2, 1.2)]; raufe(k, (0, 0, z), 0, .85, E.BALK)
    P = [(-2.08, -.9), (-2.08, 2.06), (-.6, 2.08), None, (.6, 2.08), (2.08, 2.06), (2.08, -.9)]; [zaun4(k, a, b) for a, b in zip(P, P[1:]) if a and b]; [(bx(k, E.PUTZ, (e * .6, 0, 2.08), (.26, .9, .24)), bx(k, E.SOCK, (e * .6, 0, 2.08), (.28, .18, .26)), bx(k, E.MARM, (e * .6, .9, 2.08), (.34, .07, .32)), k.ball(E.MARM, (e * .6, 1.04, 2.08), .1, 0)) for e in (1, -1)]
    with k.at((-.45, 0, 2.02), 1.9): [bx(k, E.BALK, (.5, y, 0), (.95, .06, .04)) for y in (.14, .28, .42)]; dg(k, E.BALK, (.06, .14), (.94, .46), .05, .03)
    with k.at((1.74, 0, .35), PI / 2): bx(k, E.MARM2, (0, 0, 0), (1.15, .06, .42)); bx(k, E.MARM, (0, .05, 0), (1.08, .22, .34)); qz(k, WAS, (0, .278, 0), (.94, .22)); qz(k, WAS2, (-.1, .284, .03), (.4, .04))
    E.oliv(k, (-1.75, 0, 1.6), .85); heug(k, (-1.75, 0, -.35), .2); heug(k, (-1.74, .27, -.35), -.1, .9); eimer(k, (1.72, 0, -.4), 1., TERRA); [mast(k, (e * 2.08, 0, -.85), 1.85, .72, .46) for e in (1, -1)]; k.mark('spots', (0, 0, 1.0), PI)
def s4_windmill(k):                                                     # Windmühle: verputzter Rundturm mit Ziegelbändern und Pilastern, Ziegelkegel, Tuchflügel
    E.bod(k, 2.85, 2.85, 0xbfae78, 14, 3, 2); z = -.42; lat(k, [(.94, 0), (.94, .1), (.88, .1), (.88, .2)], [E.MARM2, E.MARM, E.MARM], 12, (0, 0, z), PI / 12); lat(k, [(.8, .18), (.785, .42), (.765, .78), (.755, .9), (.7, 1.75), (.69, 1.87), (.67, 2.2)], [E.SOCK, E.PUTZ, E.ZIEG, E.PUTZ, E.ZIEG, E.PUTZ], 12, (0, 0, z), PI / 12, False, jit=.03); lat(k, [(.7, 2.16), (.8, 2.24), (.8, 2.3)], E.MARM, 12, (0, 0, z), PI / 12)
    [pl(k, E.MARM, (math.sin(a) * .74, .42, z + math.cos(a) * .74), (.14, 1.78, .05), a) for a in [(i + .5) / 6 * TAU for i in range(6)]]; cf(k, ZG, (0, 2.3, z), .9, .72, 12, 3, band=lambda i, j: i % 3 == 0, ph=PI / 12, tip=E.BRZ); k.rod(E.BALK, (0, 2.06, z), (0, 2.06, .66), .07, 6)
    fluegel(k, (0, 2.06, .68), lambda: gitterfl(k, 1.38, .34, 4, .34, 4, (WEISS, T, T), E.BALK, 0xa87a48, 1.25), .5, E.BRZ); E.bo(k, (0, .1, z + .76), .44, .72, leaf=0x8a3a2a); [E.bo(k, (math.sin(a) * .72, 1.08, z + math.cos(a) * .72), .18, .36, a, GLOW, E.MARM, 'g', e=.045) for a in (PI / 3, -PI / 3)]; bx(k, E.MARM2, (0, 0, .58), (.8, .08, .34)); [hang(k, (math.sin(a) * .76, 1.0, z + math.cos(a) * .8), .3, .5, a) for a in (.52, -.52)]
    mstein(k, (1.02, 0, .88), .27); [msack(k, (x, 0, w), 1.2) for x, w in ((-1.05, .72), (-.82, .95))]; kra(k, (1.2, 0, .4)); kra(k, (1.02, 0, .25), .9, 0xd9a55a); wag(k, (-.15, 0, 1.18), .1, HEU, E.BALK, .75); E.zyp(k, (-1.15, 0, -1.0), .8); k.mark('spots', (.4, 0, 1.05), PI)
def s4_lighthouse(k):                                                   # Leuchtturm: quadratischer Quaderbau, Achteck, runde Säulenlaterne mit Ziegelkegel
    E.bod(k, 2.85, 2.85, 0xc0b184, 14, 3, 2); z = -.25; mw(k, (0, 0, z), 1.8, .2, 1.8, E.MARM2, 0xcdbd98, 1, .5, 1.); mw(k, (0, .2, z), 1.46, 1.15, 1.46, 0xf4e6c8, 0xe0cda6, 5, .42, .95); bx(k, E.MARM, (0, 1.33, z), (1.56, .1, 1.56)); [k.ball(E.BRZ2, (a * .68, 1.5, z + b * .68), .08, 0) for a in (1, -1) for b in (1, -1)]
    lat(k, [(.62, 1.43), (.6, 1.56), (.56, 2.3), (.6, 2.36), (.68, 2.44), (.68, 2.52)], [E.SOCK, E.PUTZ, E.ZIEG, E.MARM, E.MARM], 8, (0, 0, z), PI / 8, E.MARM2, jit=.03); [pl(k, T, (math.sin(a) * .54, 1.72, z + math.cos(a) * .54), (.26, .48, .02), a) for a in [i / 4 * TAU for i in range(4)]]; [pl(k, E.MARM, (math.sin(a) * .575, 1.5, z + math.cos(a) * .575), (.09, .82, .04), a) for a in [(i + .5) / 8 * TAU for i in range(8)]]; disc(k, E.BRZ2, (0, 1.98, z + .568), .09, 8)
    laterne(k, (0, 2.52, z), .33, .78, 8, E.BRZ); [sae(k, (math.sin(a) * .53, 2.52, z + math.cos(a) * .53), .84, .05) for a in [(i + .5) / 6 * TAU for i in range(6)]]; lat(k, [(.64, 3.35), (.66, 3.45)], E.MARM, 10, (0, 0, z), cap=E.MARM2); cf(k, ZG, (0, 3.45, z), .7, .42, 10, 2, band=lambda i, j: i % 2 == 0, tip=E.BRZ)
    E.bo(k, (0, .2, z + .73), .46, .78, leaf=0x8a3a2a, key=True); E.stu(k, (0, 0, z + .9), .8, 2, .18, .1); [E.bo(k, (e * .71, .62, z), .22, .4, e * PI / 2, GLOW, E.MARM, 'g', e=.05) for e in (1, -1)]; [hang(k, (e * .48, 1.22, z + .76), .3, .62) for e in (1, -1)]; kra(k, (-.95, 0, .95)); kra(k, (-.75, 0, 1.15), .9, 0xd9a55a); E.zyp(k, (1.1, 0, .75), .75); [k.rock(mix(STONE2, 0xd9c9a4, k.R()), (x, -.02, w), (.2, .14, .17), 7) for x, w in ((-1.2, .2), (.65, 1.25))]; k.mark('spots', (0, 0, 1.1), PI)
def tonne(k, p, w, d, h, n=7, cs=(0xd9c9a4,), band=(), rim=E.MARM2):
    """Tonnengewölbe entlang x mit Stirnwänden, Reifen in Spielerfarbe"""
    with k.at(p):
        q = lambda i, o=0.: (math.sin(i / n * PI) * (h + o), math.cos(i / n * PI) * (d / 2 + o)); [k.add([(x0, *q(i)), (x1, *q(i)), (x1, *q(i + 1)), (x0, *q(i + 1))], [(0, 1, 2, 3)], mix(cs[0], 0xbfae84, k.R()), jit=.04) for i in range(n) for x0, x1 in ((-w / 2, 0), (0, w / 2))]
        for e in (1, -1): k.add([(e * w / 2, *q(i)) for i in range(n + 1)], [tuple(range(n + 1)) if e > 0 else tuple(range(n + 1))[::-1]], E.ZIEG)
        for x, b, c in [(-w / 2, .1, rim), (w / 2, .1, rim)] + [(x, b, T) for x, b in band]: k.add([(x + e * b / 2, *q(i, o)) for e, o in ((-1, .0), (-1, .04), (1, .04), (1, .0)) for i in range(n + 1)], [(j * (n + 1) + i, (j + 1) * (n + 1) + i, (j + 1) * (n + 1) + i + 1, j * (n + 1) + i + 1) for j in range(3) for i in range(n)], c, mt(c), jit=.03)
def s4_powdermill(k):                                                   # Pulvermühle: Ziegelmauern mit Strebepfeilern und Tonnengewölbe, Mühlrad am Aquädukt, Stampfwerk unter Säulen
    E.bod(k, 4.45, 2.9, 0xb8a474, 16, 3, 2); gerinne(k, (-1.86, 0, .35), .4, 2.05, E.MARM2); wrad(k, (-1.86, .62, -.1), .6, .3, c=E.BALK, c2=0xa87a48); E.ark(k, (-1.86, 0, -1.05), .78, 1.3, 1, .4, .8, .36, PI / 2, 0xd9c9a4); bx(k, E.MARM2, (-1.86, 1.28, -.95), (.46, .08, 1.0)); qz(k, WAS, (-1.86, 1.368, -.95), (.26, .98)); k.add([(-1.99, 1.36, -.46), (-1.73, 1.36, -.46), (-1.73, .9, -.36), (-1.99, .9, -.36)], [(3, 2, 1, 0)], WAS2)
    x, z = -.68, -.45; E.zm(k, (x, 0, z), 1.6, .95, 1.5, n=14, band=3); [bx(k, E.ZIEG2, (x + e * .72, 0, .36), (.24, .75, .22)) for e in (1, -1)]; [bx(k, E.MARM2, (x + e * .72, .75, .36), (.28, .06, .26)) for e in (1, -1)]; bx(k, E.MARM2, (x, .94, z), (1.7, .08, 1.6)); tonne(k, (x, 1.0, z), 1.6, 1.4, .62, band=((-.38, .2), (.38, .2))); E.bo(k, (x, 0, .31), .46, .74, leaf=0x9a2f24, f=E.MARM2); warn(k, (-.02, .78, .95), 0, .42, pole=.78)
    [sae(k, (.75 + e * .55, 0, -.35), 1.2, .07) for e in (1, -1)]; bx(k, E.ZIEG, (.75, 0, -1.2), (1.3, 1.3, .12)); bx(k, E.MARM, (.75, 1.2, -.35), (1.35, .08, .16)); stampf(k, (.75, 0, -.62), 0, 3, .85, .95, E.BALK); E.zp(k, (.75, 1.28, -.8), 1.2, .84, .22, .1, rows=2, tw=.36, band=lambda u, i: i == 0)
    with k.at((1.78, 0, -.72)): E.zm(k, (0, 0, 0), .7, .55, .85, n=4, band=2); tonne(k, (0, .55, 0), .7, .85, .34, 6); pl(k, ROT, (0, .0, .425), (.34, .46, .03)); [qd(k, GELB, (0, y, .458), (.34, .05)) for y in (.1, .32)]
    [pfass(k, p) for p in ((1.52, 0, .2), (1.88, 0, .16), (1.7, 0, .46), (1.7, .34, .26), (.38, 0, .45))]; mast(k, (-1.3, 0, 1.15), 1.75, .75, .48); bx(k, E.ZIEG, (1.68, 0, 1.18), (.9, .26, .18), (0, .12, 0)); bx(k, E.MARM2, (1.68, .26, 1.18), (.94, .05, .22), (0, .12, 0)); kra(k, (.55, 0, 1.05), 1., 0x5a5652); kra(k, (.78, 0, 1.15), .9); k.mark('spots', (.6, 0, .4), PI)
# ====================================================================== Stil 5: geschwungene Ziegeldächer, Holzständer, Papierfenster
ZI5, HZ, HZ2, HZ3, PU5, PAPI, ISHI, ISHI2, G5 = (0x5a6876, 0x495663, 0x8393a1), 0x6f4830, 0x4a3022, 0x9a6b42, 0xf7f1e2, 0xffd78a, 0x9a978f, 0x7f7d78, 0xa79a72
def kd(k, p, w, d, h, over=.26, ry=0, e=None, gi=True, ns=3, tw=.32, band=None, lift=.13, S=ZI5, rib=1, kam=True):
    """Geschwungenes Walmdach: hohl ansteigend, Ecken hochgezogen; gi = mit kleinem Giebel über dem Walm. band(u, seite) → Spielerfarbe"""
    if w < d - .01: return kd(k, p, d, w, h, over, ry + PI / 2, e, gi, ns, tw, band, lift, S, rib, kam)
    W, D = w / 2 + over, d / 2 + over; fb = .52 if gi else 1.; xg = (w / 2 * .8 if gi else max(.0, W - D)) if e is None else e; xs = lambda f: W - (W - xg) * min(1, f / fb); Y = lambda f, u: h * f ** 1.4 + lift * min(1, abs(u)) ** 3 * (1 - f) ** 2
    A = lambda x, f: (x, Y(f, x / xs(f) if xs(f) > 1e-4 else 1), D * (1 - f)); B = lambda s, f: (xs(f), Y(f, s / max(1e-4, D * (1 - f))), -s); dn = lambda q, o=.0: (q[0], q[1] - o, q[2])
    def seite(P, X0, fm, n, nr, ns=ns, rib=rib):
        if nr == 2: ns, rib, n = 2, rib * 2, max(3, round(n * .75))
        X = [-X0 + 2 * X0 * i / n for i in range(n + 1)]
        for i in range(n):
            a, b = X[i], X[i + 1]; fa, fb_ = fm(a), fm(b); own = band and band((i + .5) / n, nr)
            for j in range(ns):
                q = ([P(a, fa * j / ns)] if fa > 1e-6 or j == 0 else [P(a, 0)]) + ([P(b, fb_ * j / ns)] if fb_ > 1e-6 or j == 0 else []) + ([P(b, fb_ * (j + 1) / ns)] if fb_ > 1e-6 else [P(b, 0)] if j else []) + ([P(a, fa * (j + 1) / ns)] if fa > 1e-6 else []); c = T if own else mix(S[0], S[1], (j % 2) * .7 + k.R(0, .3)) if k.r.random() > .1 else S[2]; k.add(q, [tuple(range(len(q)))], c, 't' if own else 'v', jit=.02 if own else .05)
            k.add([dn(P(a, 0), .07), dn(P(b, 0), .07), P(b, 0), P(a, 0)], [(0, 1, 2, 3)], HZ3, jit=.03)
            if i and i % rib == 0: f = [fa * j / ns for j in range(ns + 1)]; t = .028; V = []; [V.extend(((P(a, g)[0] + (-t if nr % 2 == 0 else 0), P(a, g)[1] + .004, P(a, g)[2] + (t if nr % 2 else 0)), (P(a, g)[0], P(a, g)[1] + .05, P(a, g)[2]), (P(a, g)[0] + (t if nr % 2 == 0 else 0), P(a, g)[1] + .004, P(a, g)[2] - (t if nr % 2 else 0)))) for g in f]; o2 = own and band((i - .5) / n, nr); k.add(V, [(0, 2, 1)] + [q for j in range(ns) for q in ((3 * j, 3 * j + 1, 3 * j + 4, 3 * j + 3), (3 * j + 1, 3 * j + 2, 3 * j + 5, 3 * j + 4))], T if o2 else tint(S[0], 1.18), 't' if o2 else 'v', jit=.02)
    with k.at(p, ry):
        na, nb = max(3, round(2 * W / tw)), max(3, round(2 * D / tw)); nb += (nb % 2 == 0) * (xg < .05)
        for s in (0, 1):
            with k.at((0, 0, 0), s * PI): seite(A, W, lambda x: 1. if abs(x) <= xg else (W - abs(x)) / (W - xg) * fb, na, s * 2); seite(B, D, lambda z: min(fb, 1 - abs(z) / D), nb, s * 2 + 1)
            with k.at((0, 0, 0), s * PI):
                for m in (1, -1): Q = [(m * xs(f), Y(f, 1) + .03, D * (1 - f)) for f in (0, fb * .5, fb)]; [k.rod(tint(S[0], .8), Q[i], Q[i + 1], .045, 4) for i in (0, 1)]
                if gi: y = Y(fb, 0); g = D * (1 - fb); k.add([(xg + .02, y, g), (xg + .02, y, -g), (xg + .02, h, 0)], [(0, 1, 2)], PU5); [k.beam(HZ2, (xg + .04, y + .01, m * g * 1.04), (xg + .04, h + .02, 0), .05, .06, 0) for m in (1, -1)]; pl(k, HZ, (xg + .02, y, 0), (.05, h - y, .03), PI / 2)
        bx(k, HZ2, (0, -.1, 0), (2 * W - .2, .07, 2 * D - .2))
        if kam: bx(k, tint(S[0], .8), (0, h - .03, 0), (2 * xg + .1, .12, .13)); [bx(k, S[2], (m * (xg + .04), h - .04, 0), (.09, .22, .17)) for m in (1, -1)]
def pap(k, p, ry=0, w=.5, h=.5, nx=3, ny=2, lit=True):
    """Papierfenster mit Holzgitter, von innen erleuchtet"""
    with k.at(p, ry): pl(k, HZ2, (0, -.03, 0), (w + .08, h + .06, .035)); qd(k, PAPI if lit else 0xf2ead4, (0, 0, .04), (w, h), 'g' if lit else 'v'); [qd(k, HZ2, (-w / 2 + w * i / nx, 0, .046), (.022, h)) for i in range(1, nx)]; [qd(k, HZ2, (0, h * i / ny - .01, .048), (w, .022)) for i in range(1, ny)]
def st5(k, p, w, h, d, ry=0, n=3, sock=.14, zone=.3, back=False, nd=None):
    """Ständerbau: Steinsockel, weißer Putz, dunkle Pfosten und Riegel, unten Bretter"""
    with k.at(p, ry):
        sock and mw(k, (0, 0, 0), w + .12, sock, d + .12, ISHI, ISHI2, 1, .34); bx(k, PU5, (0, sock, 0), (w, h - sock, d)); H = h - sock; nd = nd or max(1, round(n * d / w))
        for s, L, o, m in ((0, w, d / 2, n), (PI / 2, d, w / 2, nd), (-PI / 2, d, w / 2, nd)) + (((PI, w, d / 2, 2),) if back else ()):
            with k.at((0, sock, 0), s), k.at((0, 0, o)): zone and pl(k, HZ3, (0, 0, 0), (L, H * zone, .015)); [pl(k, HZ, (0, y, 0), (L + .05, .07, .035)) for y in ((H * zone, H - .07) if zone else (0, H - .07))]; [pl(k, HZ, (-L / 2 + L * i / m, 0, 0), (.085, H, .04)) for i in range(m + 1)]
def noren(k, p, w=.8, h=.36, n=4, ry=0, c2=WEISS):
    """Geteilter Türvorhang in Spielerfarbe mit hellem Kreisring"""
    with k.at(p, ry): k.rod(HZ3, (-w / 2 - .08, 0, 0), (w / 2 + .08, 0, 0), .02, 4); q = w / n; [zwei(k, [(-w / 2 + q * i + .012, 0, .0), (-w / 2 + q * i + .02, -h, .03 + .02 * (i % 2)), (-w / 2 + q * (i + 1) - .02, -h, .03 + .02 * (i % 2)), (-w / 2 + q * (i + 1) - .012, 0, .0)], T) for i in range(n)]; [disc(k, c, (0, -h * .5, .062 + o), r, 8) for c, r, o in ((c2, h * .26, 0), (T, h * .16, .004))]
def lat5(k, p, s=1., c=0xffb85a):
    """Papierlaterne"""
    with k.at(p, 0, s): lat(k, [(.045, 0), (.09, .05), (.09, .16), (.045, .21)], c, 7, m='g', cap=False, jit=.02); lat(k, [(.055, -.02), (.055, .01)], HZ2, 6); lat(k, [(.055, .2), (.055, .23)], HZ2, 6)
def reisfass(k, p, s=1., ry=None): lat(k, [(.12, 0), (.15, .06), (.15, .12), (.15, .22), (.13, .3)], [0xc9ab66, CRM, T, CRM], 8, p, k.R(0, .3) if ry is None else ry, 0xe2cf98, s=s)
def zaun5(k, a, b, h=.46):
    """Zaun aus Holzpfosten und Bambusriegeln"""
    L = math.dist(a, b); n = max(1, round(L / .8)); ry = math.atan2(a[1] - b[1], b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), ry): [bx(k, HZ, (-L / 2 + L * i / n, 0, 0), (.08, h + .08, .08)) for i in range(n + 1)]; [k.rod((0xb9b068, 0xa39a55)[i % 2], (-L / 2, y, .05 * (-1) ** i), (L / 2, y, .05 * (-1) ** i), .03, 4) for i, y in enumerate((.14, .28, .42))]
def kief(k, p, s=1.):
    """Kiefer mit Wolkenkronen"""
    with k.at(p, k.R(0, 6), s): k.tube(0x7a4e34, [(0, 0, 0), (.12, .4, 0), (-.02, .8, .06), (.06, 1.15, .02)], [.09, .07, .055, .04], 5); [lat(k, [(r, 0), (r * .86, .12), (0, .2)], c, 7, (x, y, z), x, jit=.08) for x, y, z, r, c in ((.26, .5, .06, .3, 0x4f7a46), (-.2, .74, .1, .28, 0x5c8a4c), (.1, 1.08, 0, .32, 0x679656))]
def vorh(k, a, b, h=.62, n=5):
    """Lagertuch zwischen Pfosten mit hellem Streifen"""
    P = [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n + 1)]; [k.rod(HZ, (x, 0, z), (x, h + .12, z), .025, 4) for i, (x, z) in enumerate(P) if i % 2 == 0 or i == n]; dx, dz = (b[1] - a[1]) / math.dist(a, b), -(b[0] - a[0]) / math.dist(a, b)
    for (x, z), (u, w), i in zip(P, P[1:], range(n)): o, q = .04 * (i % 2), .04 * ((i + 1) % 2); [zwei(k, [(x + dx * o, y0, z + dz * o), (u + dx * q, y0, w + dz * q), (u + dx * q * .5, y1, w + dz * q * .5), (x + dx * o * .5, y1, z + dz * o * .5)], c) for y0, y1, c in ((.06, .26, T), (.26, .4, WEISS), (.4, h, T))]
def s5_tavern(k):                                                       # Gasthaus: zwei Geschosse unter geschwungenen Dächern, Türvorhang, Papierlaternen, Reisfässer, Holzterrasse
    boden(k, 4.45, 4.45, G5, 16, 3, 2, 3); z = -1.15; st5(k, (-.2, 0, z), 3.3, 1.0, 1.5, 0, 5, zone=0); kd(k, (-.2, 1.04, z), 3.3, 1.5, .62, .3, 0, 1.2, False, 2, .5, band=lambda u, s: s == 0 and abs(abs(u - .5) - .3) < .1, rib=1, lift=.1, kam=False); st5(k, (-.2, 1.3, z - .05), 2.3, .72, 1.0, 0, 4, 0, .34); kd(k, (-.2, 2.06, z - .05), 2.3, 1.0, .72, .27, 0, None, True, 3, .4, band=lambda u, s: s in (0, 2) and abs(u - .5) < .09, lift=.14)
    [pap(k, (-.2 + x, 1.62, z + .47), 0, .44, .28, 3, 2) for x in (-.86, -.29, .29, .86)]; [pap(k, (-.2 + x, .3, z + .77), 0, .5, .5, 3, 2) for x in (-1.32, -.66, 1.32)]; qd(k, DUNK, (-.2 + .33, .14, z + .77), (1.1, .78)); pl(k, HZ3, (-.2 + .33, .14, z + .772), (.04, .78, .03)); noren(k, (.13, .92, z + .84), 1.15, .42, 5); tafel(k, (.13, 1.5, z + 1.05), 'schale', 0, .62, .4, HZ2, two=False)
    [(lat5(k, (-.2 + x, .64, z + 1.02), 1.25, c)) for x, c in ((-1.55, 0xffa94a), (-.42, 0xffa94a), (1.12, 0xffa94a), (1.62, 0xffa94a))]; bx(k, HZ3, (-.2, .0, z + 1.02), (3.3, .13, .4)); [qz(k, tint(HZ3, 1.15), (-.2, .134, z + .9 + i * .12), (3.3, .1)) for i in range(3)]
    st5(k, (1.64, 0, .05), .9, .8, 1.0, 0, 1, zone=.4, nd=2); kd(k, (1.64, .84, .05), .9, 1.0, .45, .13, 0, None, False, 2, .34, lift=.08, rib=2); pap(k, (1.64, .42, .56), 0, .5, .26, 3, 1); k.mark('smoke', (1.64, 1.3, .05))
    [reisfass(k, (-1.9 + i * .35 + (j * .175), .3 * j, .3), 1.1) for j, m in ((0, 2), (1, 1)) for i in range(m)]; [tisch(k, p, r, .78, .4, .24, HZ3, HZ, 3) for p, r in (((-.95, 0, 1.05), .1), ((.3, 0, .75), -.12), ((1.2, 0, 1.45), .2))]; ausleger(k, (-.2, 0, 1.75), 'flasche', 1.4, 0, HZ)
    vorh(k, (-2.05, 1.95), (-1.0, 2.08), .42, 3); kief(k, (-1.95, 0, 1.2), .9); mast(k, (2.05, 0, 1.9), 1.75, .7, .46, 'pennant'); [bx(k, ISHI, (.13 + x, 0, zz), (.36, .05, .3), (0, r, 0)) for x, zz, r in ((.0, .28, .2), (-.35, 1.35, -.3), (.35, 1.95, .1))]; jug(k, (2.02, 0, .95), 1.2, 0x3f5a6a, CRM); k.mark('spots', (.1, 0, .35), PI)
def s5_outpost(k):                                                      # Wachposten: offener Holzturm mit geschwungenem Dach, Lagertuch, Zelt, Feuerkorb
    boden(k, 2.85, 2.85, G5, 14, 3, 2, 3); x, z = -.5, -.5; mw(k, (x, 0, z), 1.45, .26, 1.45, ISHI, ISHI2, 1, .36, .92); [k.beam(HZ, (x + a * .52, .22, z + b * .52), (x + a * .44, 1.5, z + b * .44), .11, .11, 0) for a in (1, -1) for b in (1, -1)]; [k.beam(HZ3, (x - e * .48, .4, z + .52), (x + e * .44, 1.36, z + .46), .05, .04, 0) for e in (1, -1)]; [k.beam(HZ3, (x + .52, .4, z + e * .46), (x + .46, 1.36, z - e * .42), .04, .05, 0) for e in (1, -1)]
    bx(k, HZ2, (x, 1.42, z), (1.24, .09, 1.24)); [qz(k, mix(HZ3, 0xb58a5a, k.R()), (x - .48 + i * .24, 1.514, z), (.22, 1.2)) for i in range(5)]
    for s in range(4):
        with k.at((x, 1.51, z), s * PI / 2): bx(k, HZ3, (0, .0, .58), (1.1, .3, .04)); bx(k, HZ2, (0, .3, .58), (1.24, .05, .07)); s != 2 and hang(k, (0, .28, .63), .56, .6, rod=HZ2)
    [bx(k, HZ, (x + a * .5, 1.51, z + b * .5), (.08, .74, .08)) for a in (1, -1) for b in (1, -1)]; kd(k, (x, 2.26, z), 1.08, 1.08, .62, .28, 0, .12, False, 3, .3, band=lambda u, s: abs(u - .5) < .12, rib=2); leit(k, (x + .05, 0, .6), (x + .05, 1.7, .12), .26, HZ3)
    E.zelt8(k, (.85, 0, -.2), .9, 1.1, .85, -.2, 5, (0, 4), 0xefe6d0, zip_=False); vorh(k, (.1, -1.32), (1.35, -1.2), .62, 5)
    with k.at((.2, 0, .95)): [k.rod(HZ, (math.sin(a) * .24, 0, math.cos(a) * .24), (math.sin(a) * -.05, .5, math.cos(a) * -.05), .024, 3) for a in (.3, 2.4, 4.5)]; lat(k, [(.08, .36), (.19, .52), (.2, .6)], IRON, 7, cap=0x2a1a12); [k.ball(c, (a, .62, b), r, 0, .15, m='g') for a, b, r, c in ((0, 0, .11, 0xffb03a), (.09, .04, .07, EMBER), (-.08, .05, .07, EMBER))]; k.mark('fire', (0, .64, 0))
    [reisfass(k, p, .95) for p in ((-1.12, 0, .75), (-.85, 0, .95))]; stand_(k, (.95, 0, 1.0), 0, .6, 'spear', 3, HZ); lg(k, (.55, 0, 1.25), .4, .08, .2); k.mark('spots', (x, 1.53, z), 0)
def s5_pasture(k):                                                      # Weide: Holz- und Bambuszaun, offener Stall mit geschwungenem Dach, Heugestelle, Holztrog
    boden(k, 4.45, 4.45, 0x9ba65e, 16, 4, 2, 7); z = -1.5; st5(k, (0, 0, z - .48), 3.7, 1.02, .14, 0, 4, .12, .5); [bx(k, ISHI, (x, 0, z + .46), (.2, .14, .2)) for x in (-1.72, -.58, .58, 1.72)]; [bx(k, HZ, (x, .1, z + .46), (.1, .95, .1)) for x in (-1.72, -.58, .58, 1.72)]; bx(k, HZ, (0, .98, z + .46), (3.7, .09, .1)); kd(k, (0, 1.12, z), 3.5, 1.0, .68, .22, 0, 1.5, True, 2, .45, band=lambda u, s: s in (0, 2) and abs(abs(u - .5) - .24) < .07, lift=.1)
    [k.blob(HEU, (x, .12, z - .05), (.42, .25, .3), 0, .12) for x in (-1.15, 1.15)]; raufe(k, (0, 0, z - .02), 0, .85, HZ); P = [(-2.08, -.85), (-2.08, 2.06), (-.6, 2.08), None, (.6, 2.08), (2.08, 2.06), (2.08, -.85)]; [zaun5(k, a, b) for a, b in zip(P, P[1:]) if a and b]; [(bx(k, HZ, (e * .62, 0, 2.08), (.13, 1.2, .13)), bx(k, ISHI, (e * .62, 0, 2.08), (.24, .14, .24)), pl(k, T, (e * .62, .55, 2.15), (.2, .56, .02))) for e in (1, -1)]
    with k.at((-.5, 0, 2.02), 1.9): [bx(k, HZ3, (.5, y, 0), (.95, .06, .04)) for y in (.14, .28, .42)]; [bx(k, HZ, (q, .06, 0), (.06, .46, .05)) for q in (.1, .9)]
    trog(k, (1.75, 0, .35), PI / 2, 1.1, .34, .26, HZ3, HZ)
    with k.at((-1.74, 0, .25), PI / 2): [k.beam(HZ, (e * .48, 0, g * .14), (e * .48, .72, -g * .05), .04, .04, 0) for e in (1, -1) for g in (1, -1)]; k.rod(0xb9b068, (-.62, .66, 0), (.62, .66, 0), .03, 4); [k.add([(x - .12, .1, .16), (x + .12, .1, .16), (x + .1, .74, 0), (x - .1, .74, 0), (x - .12, .1, -.16), (x + .12, .1, -.16)], [(0, 1, 2, 3), (5, 4, 3, 2), (1, 5, 2), (4, 0, 3)], mix(HEU, STRAW2, k.R()), jit=.08) for x in (-.36, -.12, .12, .36)]
    kief(k, (-1.75, 0, 1.62), .85); eimer(k, (1.72, 0, -.4), 1., HZ3); [mast(k, (e * 2.08, 0, -.85), 1.8, .72, .46) for e in (1, -1)]; k.mark('spots', (0, 0, 1.0), PI)
def s5_windmill(k):                                                     # Windmühle: Holzständerturm auf Steinsockel, geschwungenes Dach, Lattenflügel mit Stoffbahnen
    boden(k, 2.85, 2.85, G5, 14, 3, 2, 3); z = -.45; mw(k, (0, 0, z), 1.6, .5, 1.6, ISHI, ISHI2, 2, .38, .9); t = .78; w = 1.2; y0, H = .5, 1.65
    with k.at((0, y0, z)):
        fru(k, PU5, (0, 0, 0), w, H, w, t); m = lambda y: (1 + (t - 1) * y / H) * w / 2
        for s in range(4):
            with k.at((0, 0, 0), s * PI / 2):
                q = lambda u, y, o=.02: (u * m(y), y, m(y) + o); Pb = lambda u0, u1, a, b, c: k.add([q(u0, a), q(u1, a), q(u1, b), q(u0, b)], [(0, 1, 2, 3)], c, mt(c), jit=.03); Pb(-1, 1, .0, .5, HZ3); Pb(-1, 1, 1.22, 1.45, T); k.beam(HZ, q(-1, 0, 0), q(-1, H, 0), .08, .08, 0); [k.beam(HZ, q(0, y, .0), q(0, y + .07, .0), 2 * m(y) + .06, .07, 0) for y in (.0, .5, 1.15, H - .08)]; [k.beam(HZ, q(u, .0, .0), q(u, H, .0), .05, .05, 0) for u in (-.33, .33) if s != 2]
    kd(k, (0, 2.2, z), .94, .94, .66, .34, 0, .16, False, 3, .3, band=lambda u, s: abs(u - .5) < .12, rib=2); k.rod(HZ, (0, 2.0, z), (0, 2.0, .62), .065, 6); fluegel(k, (0, 2.0, .64), lambda: gitterfl(k, 1.36, .4, 4, .26, 6, (WEISS, T, WEISS, T), HZ2, HZ3, .72), .5, HZ2)
    pap(k, (0, 1.12, z + .56), 0, .34, .34, 3, 2); qd(k, DUNK, (0, .5, z + .66), (.4, .5)); noren(k, (0, 1.02, z + .69), .5, .26, 3); [bx(k, ISHI, (0, 0, z + .86 + i * .16), (.62, .42 - i * .15, .17)) for i in range(3)]; mstein(k, (1.02, 0, .85), .27); [reisfass(k, p, .95) for p in ((-1.1, 0, .6), (-.85, 0, .85))]; [msack(k, p, 1.1) for p in ((-1.15, 0, .95), (-.9, 0, 1.15))]; kief(k, (1.15, 0, -1.0), .8); lat5(k, (.46, .52, .5), 1.2); k.mark('spots', (-.3, 0, 1.15), PI)
def s5_lighthouse(k):                                                   # Leuchtturm: geneigter Steinsockel, Holzturm, Papierlaterne unter geschwungenem Dach
    boden(k, 2.85, 2.85, G5, 14, 3, 2, 3); z = -.3; mw(k, (0, 0, z), 1.85, 1.15, 1.85, ISHI, ISHI2, 4, .4, .76); bx(k, HZ2, (0, 1.15, z), (1.56, .09, 1.56)); st5(k, (0, 1.24, z), 1.05, .95, 1.05, 0, 3, 0, .42, nd=3); bx(k, HZ2, (0, 2.19, z), (1.3, .08, 1.3)); [k.beam(HZ, (a * .5, 1.95, z + b * .5), (a * .62, 2.2, z + b * .62), .06, .06, 0) for a in (1, -1) for b in (1, -1)]; [(bx(k, HZ, (math.sin(a) * .6, 2.45, z + math.cos(a) * .6), (1.26, .045, .045), (0, a, 0)), bx(k, HZ, (math.sin(a) * .6 + math.cos(a) * .6, 2.26, z + math.cos(a) * .6 - math.sin(a) * .6), (.055, .24, .055))) for a in (0, PI / 2, PI, -PI / 2)]
    [bx(k, HZ, (a * .72, 1.24, z + b * .72), (.06, .34, .06)) for a in (1, -1) for b in (1, -1)]; [bx(k, HZ, (math.sin(a) * .72, y, z + math.cos(a) * .72), (1.5, .045, .045), (0, a, 0)) for a in (0, PI / 2, PI, -PI / 2) for y in (1.38, 1.54)]
    with k.at((0, 2.27, z)): bx(k, 0xffc45e, (0, 0, 0), (.78, .78, .78), m='g'); [pap(k, (math.sin(a) * .39, .05, math.cos(a) * .39), a, .7, .68, 3, 3) for a in (0, PI / 2, PI, -PI / 2)]; [bx(k, HZ, (a * .41, 0, b * .41), (.08, .84, .08)) for a in (1, -1) for b in (1, -1)]; k.mark('fire', (0, .4, 0)); kd(k, (0, .9, 0), .86, .86, .62, .27, 0, .12, False, 2, .36, band=lambda u, s: abs(u - .5) < .2, rib=2); lat(k, [(.06, 0), (.03, .08), (.06, .13), (0, .26)], GOLD, 5, (0, 1.56, 0), cap=False)
    [hang(k, (math.sin(a) * .78, 1.2, z + math.cos(a) * .78), .4, .74, a, HZ2) for a in (PI / 2, -PI / 2)]; [hang(k, (e * .46, 1.2, z + .8), .34, .74, 0, HZ2) for e in (1, -1)]; pap(k, (0, 1.72, z + .53), 0, .36, .3, 3, 2); pl(k, HZ2, (0, .0, z + .9), (.5, .74, .06)); [qd(k, HZ3, (e * .11, .02, z + .965), (.2, .66)) for e in (1, -1)]; bx(k, ISHI, (0, 0, z + 1.12), (.7, .08, .3))
    kief(k, (1.02, 0, .82), .78); [lat5(k, (e * .42, .42, z + .98), 1.1) for e in (1, -1)]; [k.rock(mix(ISHI, STONE, k.R()), (x, -.02, w), (.2, .15, .17), 7) for x, w in ((-1.2, .3), (.55, 1.22))]; reisfass(k, (-.95, 0, .85), .95); lat(k, [(.16, 0), (.17, .05), (.09, .06)], ROPE, 8, (-.6, .03, 1.1), cap=0x6a5a3a); k.mark('spots', (.1, 0, 1.15), PI)
def s5_powdermill(k):                                                   # Pulvermühle: Speicherhaus mit dicken weißen Wänden und Plattensockel, Mühlrad, Stampfwerk unter Strohdach
    boden(k, 4.45, 2.9, G5, 15, 3, 2, 4); gerinne(k, (-1.86, 0, 0), .4, 2.75, ISHI); wrad(k, (-1.86, .66, -.3), .66, .3, c=HZ, c2=HZ3); x, z = -.7, -.5; mw(k, (x, 0, z), 1.72, .16, 1.56, ISHI, ISHI2, 1, .36); bx(k, PU5, (x, .16, z), (1.6, 1.2, 1.44))
    for s in (0, 1, 3):
        W, D = (.8, .72) if s % 2 == 0 else (.72, .8)
        with k.at((x, .16, z), s * PI / 2): lage(k, ((-W, 0, D), (W, 0, D), (W, .48, D), (-W, .48, D)), 2, .3, 0x4c5763, 0x5d6a77, .012, .05); [pl(k, tint(PU5, .96), (0, y, D), (2 * W + .06, .07, .035)) for y in (.5, 1.1)]
    kd(k, (x, 1.42, z), 1.6, 1.44, .78, .2, 0, .5, True, 3, .5, band=lambda u, s: s in (0, 2) and abs(u - .5) < .15, lift=.08); pl(k, tint(PU5, .9), (x, .16, .22), (.66, .84, .06)); qd(k, 0x9a2f24, (x, .16, .285), (.5, .7)); [qd(k, IRON, (x, y, .29), (.5, .05)) for y in (.32, .64)]; pap(k, (x, 1.12, .24), 0, .3, .18, 3, 1); bx(k, ISHI, (x, 0, .4), (.7, .1, .24)); warn(k, (.02, .78, .95), 0, .42, pole=.78); lat5(k, (x + .5, .62, .42), 1.1); [k.rod(HZ, (x + .5, .84, .24), (x + .5, .86, .44), .015, 3)]
    [bx(k, HZ, (q, 0, w), (.09, 1.22, .09)) for q in (.25, 1.27) for w in (-1.2, -.05)]; stampf(k, (.76, 0, -.5), 0, 3, .82, .95, HZ, HZ3); pf(k, (0xb79a4e, 0x9a8040, 0xcdb568, .2, .09, .22), (.76, 1.18, -.8), 1.05, .8, .34, .14, 0, 3, .4, barge=HZ, band=lambda u, i: i == 1)
    with k.at((1.78, 0, -.72)): mw(k, (0, 0, 0), .74, .14, .84, ISHI, ISHI2, 1, .3); bx(k, PU5, (0, .14, 0), (.66, .5, .76)); kd(k, (0, .68, 0), .66, .76, .34, .09, 0, None, False, 2, .5, lift=.05, rib=2); pl(k, ROT, (0, .14, .38), (.36, .42, .03)); qd(k, GELB, (0, .32, .412), (.36, .05))
    [pfass(k, p) for p in ((1.52, 0, .2), (1.88, 0, .16), (1.7, 0, .46), (1.7, .34, .26), (.38, 0, .45))]; mast(k, (-1.3, 0, 1.15), 1.75, .75, .48); mw(k, (1.65, 0, 1.2), .9, .28, .2, ISHI, ISHI2, 1, .3, .96, .1, sides=(0,)); [(lat(k, [(.2, 0), (.22, .05)], HZ3, 8, (a, 0, b), cap=0x46443f)) for a, b in ((.72, .75), (.62, 1.15))]; k.mark('spots', (.6, 0, .5), PI)
# ====================================================================== Für alle gleich: Brunnen, Spieße, Fußangeln, Fallgrube, Pechkessel, Rind
def well(k):                                                            # Ziehbrunnen: Steinring, Haspel mit Kurbel, Eimer am Seil, Schindeldach
    k.ao = .9; k.aos = .6; n = 10; lat(k, [(.62, -.02), (.58, .035), (.0, .04)], 0x9a9078, 11, jit=.05, cap=False); rmw(k, (0, .02, 0), .42, .4, .34, n, STONE2, FIELD, 2, cap=False); lat(k, [(.43, .36), (.45, .42), (.3, .43), (.29, .22)], [STONE2, 0xc6bfb0, 0x4a463e], n, ph=PI / n, cap=WAS)
    [bx(k, OAKB, (e * .47, 0, 0), (.09, 1.02, .1)) for e in (1, -1)]; [k.beam(OAKB, (e * .47, .74, 0), (e * .3, 1.0, 0), .05, .05, 0) for e in (1, -1)]; k.rod(WOOD2, (-.54, .72, 0), (.56, .72, 0), .055, 6); k.rod(IRON, (.56, .72, 0), (.57, .56, .1), .018, 3); k.rod(IRON, (.56, .56, .1), (.66, .56, .1), .02, 3); [k.rod(ROPE, (x, .72, 0), (x + .05, .72, 0), .075, 6) for x in (-.1, -.02, .06)]; k.rod(ROPE, (.0, .72, .06), (.0, .5, .06), .012, 3); eimer(k, (0, .34, .06), 1.15); eimer(k, (-.5, .03, .42), 1.1)
    rf(k, SHI, (0, 1.0, 0), .98, .62, .36, .14, rows=2, tw=.28, barge=OAKB, eo=.12)
def spikes(k):                                                          # Spieße: angespitzte Pfähle schräg nach +z, Abstand 0,3 → aneinandergereiht ohne Lücke
    k.ao = .5; k.aos = .4; X = (-.75, -.45, -.1, .3, .75); Z = [(.3, .12, -.16, -.4)] + [(.3 + k.R(-.04, .06), .12, -.16, -.4 + k.R(-.06, .04)) for _ in range(3)] + [(.3, .12, -.16, -.4)]; Y = (.0, .09, .1, .0); V = [(x, y + (k.R(-.02, .03) if 0 < i < 4 and y else 0), z) for i, (x, q) in enumerate(zip(X, Z)) for y, z in zip(Y, q)]; k.add(V, [(4 * i + j, 4 * i + 4 + j, 4 * i + 5 + j, 4 * i + 1 + j) for i in range(4) for j in range(3)], 0x8a7448, jit=.1)
    for i in range(5): L = k.R(.8, .92); lat(k, [(.075, 0), (.068, L), (0, L + .32)], [mix(0xa87a4c, 0xbd8f5e, k.R()), 0xf0d29a], 5, (-.6 + i * .3, -.02, -.26), k.R(), rx=.52, cap=False)
    for i in range(4): L = k.R(.42, .52); lat(k, [(.06, 0), (.055, L), (0, L + .26)], [mix(WOOD, 0xa87a4c, k.R()), 0xf0d29a], 4, (-.45 + i * .3, -.02, .02), k.R(), rx=.62, cap=False)
    k.rod(OAKB, (-.75, .4, -.13), (.75, .4, -.13), .045, 4); [lat(k, [(.092, 0), (.088, .1)], T if i == 2 else ROPE, 5, (-.6 + i * .3, .34, -.054), rx=.52, cap=False) for i in (0, 2, 4)]
def caltrop(k):                                                         # Fußangeln: verstreute eiserne Vierzacke
    k.ao = .25; k.aos = .4; Z = [(0, 1, 0), (.94, -.33, 0), (-.47, -.33, .82), (-.47, -.33, -.82)]; P = [(-.55, -.5), (-.15, -.58), (.28, -.48), (.6, -.25), (-.38, -.15), (.06, -.2), (.36, .05), (-.62, .18), (-.14, .16), (.58, .36), (.16, .42), (-.38, .52), (-.04, .64), (.42, .62), (-.6, -.12)]
    for x, z in P:
        s = k.R(.11, .14); f = k.R(0, 6); c = mix(0xb9c0c8, 0x7a828c, k.R()); R = rot((k.R(-.15, .15), f, k.R(-.15, .15)))
        for q in Z:
            a = V3(q); b = a.orthogonal().normalized(); d = a.cross(b); W = [R @ (b * math.cos(t) * .2 + d * math.sin(t) * .2) for t in (0, TAU / 3, 2 * TAU / 3)]; e = R @ a; k.add([(x + w.x * s, .33 * s + .02 + w.y * s, z + w.z * s) for w in (*W, e)], [(0, 1, 3), (1, 2, 3), (2, 0, 3)], c, jit=.12)
    [fleck(k, x, z, .13, 0x7a6a4a, .8, .014, 5) for x, z in ((-.3, -.36), (.3, -.18), (-.1, .42), (.45, .45))]
LAUB = [0x7f9a45, 0x97a84e, 0xa88b45, 0x8a6a38, 0x6f8a3c, 0xb09a52]
def grubenrand(k, c=0x7a6242, n=11):
    """Aufgeworfener Erdrand; liefert die Randpunkte"""
    k.ao = .35; k.aos = .4; A = [(math.sin(i / n * TAU + .2), math.cos(i / n * TAU + .2)) for i in range(n)]; O, I = [k.R(.66, .74) for _ in A], [k.R(.5, .56) for _ in A]; V = [(x * o, .0, z * o) for (x, z), o in zip(A, O)] + [(x * (o + i) / 2, .055, z * (o + i) / 2) for (x, z), o, i in zip(A, O, I)] + [(x * i, .03, z * i) for (x, z), i in zip(A, I)]
    k.add(V, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in (0, 1) for i in range(n)], c, jit=.1); return [(x * i, z * i) for (x, z), i in zip(A, I)]
def blatt(k, x, y, z, s, c, a=None):
    """Einzelnes geknicktes Blatt"""
    a = k.R(0, 6) if a is None else a; u, v = math.sin(a), math.cos(a); k.add([(x - u * s, y, z - v * s), (x + v * s * .5, y + s * .3, z - u * s * .5), (x + u * s, y + .01, z + v * s), (x - v * s * .5, y + s * .25, z + u * s * .5)], [(2, 1, 0), (3, 2, 0)], c, jit=.1)
def pit(k):                                                             # Fallgrube: Geflecht aus Zweigen, Laub und Grasbüscheln über der Öffnung
    R = grubenrand(k, 0x8a7c4e); k.add([(x * 1.02, .035, z * 1.02) for x, z in R], [tuple(range(len(R)))], 0x6a5a34, jit=.02)
    for i in range(9): a = (i % 2) * PI / 2 + k.R(-.25, .25); o = -.42 + (i // 2) * .21; x, z = math.cos(a), math.sin(a); L = .6 * math.sqrt(1 - (o / .6) ** 2); k.rod(mix(BARK, WOOD, k.R()), (-x * L - z * o, .05 + .012 * (i % 2), -z * L + x * o), (x * L - z * o, .055 + .012 * (i % 2), z * L + x * o), .016, 3)
    for i in range(44): a, r = i * 2.4, .62 * math.sqrt((i + .5) / 44); blatt(k, math.sin(a) * r, .07 + .012 * (i % 3), math.cos(a) * r, k.R(.075, .115), k.pick(LAUB))
    [tuft(k, (x, .03, z), 1.1) for x, z in ((-.5, .4), (.55, -.3), (.2, .58), (-.25, -.55))]
def pit_open(k):                                                        # Eingebrochene Fallgrube: dunkler Schlund, helle Pfahlspitzen, geknickte Zweige
    R = grubenrand(k); k.ao = 0; n = len(R); ring_ = lambda f, y: [(x * f, y, z * f - (1 - f) * .05) for x, z in R]; st_ = [(1., .03, 0x5a4228), (.86, .026, 0x3a2918), (.7, .022, 0x1c130c), (.5, .02, 0x0a0705)]
    for (f, y, c), (g, u, d) in zip(st_, st_[1:]): k.add(ring_(f, y) + ring_(g, u), [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], c, jit=.06)
    k.add(ring_(.5, .02), [tuple(range(n))], 0x060403, jit=0)
    for x, z, h in ((-.2, -.14, .17), (.06, -.22, .15), (.25, -.06, .18), (-.06, .04, .2), (.14, .17, .16), (-.25, .16, .15)): lat(k, [(.045, .02), (.036, h * .55), (0, h)], [0x2a1c10, 0xd0ac74], 5, (x, 0, z), k.R(), cap=False, jit=.04)
    [k.rod(mix(BARK, WOOD, k.R()), (math.sin(a) * .64, .07, math.cos(a) * .64), (math.sin(a + b) * .3, .05, math.cos(a + b) * .3), .018, 3) for a, b in ((.3, .2), (1.2, -.25), (2.3, .3), (3.3, -.2), (4.2, .25), (5.4, -.3))]; [blatt(k, math.sin(a) * r, .065, math.cos(a) * r, k.R(.07, .1), k.pick(LAUB)) for a, r in [(i * .58 + k.R(0, .2), k.R(.5, .68)) for i in range(11)]]
# ---------- Fallen: alle zeigen nach +z
EIS, EIS2, PECH = 0x8d969e, 0xc4ccd2, 0x1b1512
def laub(k, n, r, y=.03, x0=0., z0=0., s=.1):
    """Blätter zur Tarnung, locker um einen Punkt gestreut"""
    for i in range(n): a, q = i * 2.4, r * math.sqrt((i + .5) / n); blatt(k, x0 + math.sin(a) * q, y + .012 * (i % 3), z0 + math.cos(a) * q, k.R(s * .75, s * 1.15), k.pick(LAUB))
def spikes_1(k):                                                        # Eisenspieße: spanischer Reiter, gekreuzte Pfähle mit Eisenspitzen und Bändern auf einem Balken, nahtlos aneinander
    k.ao = .5; k.aos = .4; k.rod(OAKB, (-.75, .42, 0), (.75, .42, 0), .075, 6); [k.rod(EIS, (x - .03, .42, 0), (x + .03, .42, 0), .086, 6) for x in (-.6, 0, .6)]
    for i in range(5):
        x, L = -.6 + i * .3, k.R(1.0, 1.1); lat(k, [(.056, 0), (.05, L)], mix(0xa87a4c, 0xbd8f5e, k.R()), 5, (x, -.02, -.5), k.R(), rx=.86, cap=False); lat(k, [(.06, L - .06), (.062, L), (0, L + .3)], [EIS, EIS2], 5, (x, -.02, -.5), k.R(), rx=.86, cap=False)
    for i in range(4): x, L = -.45 + i * .3, k.R(.8, .88); lat(k, [(.05, 0), (.045, L)], mix(WOOD, 0xa87a4c, k.R()), 5, (x, -.02, .4), k.R(), rx=-.82, cap=False); lat(k, [(.054, L - .04), (0, L + .2)], EIS, 4, (x, -.02, .4), k.R(), rx=-.82, cap=False)
    [lat(k, [(.09, 0), (.086, .09)], T, 6, (x, .37, 0), cap=False) for x in (-.3, .3)]
def caltrop_1(k):                                                       # Stachelbretter: halb vergrabene Bretter mit langen Eisendornen, dazwischen Vierzacke
    k.ao = .3; k.aos = .4
    for j, (x, z, r) in enumerate(((-.38, -.42, .12), (.36, -.46, -.1), (0, -.08, .06), (-.4, .3, -.14), (.38, .28, .1), (.02, .6, -.05))):
        bx(k, mix(0x8d6b45, 0xa98355, k.R()), (x, .035, z), (.68, .05, .15), (k.R(-.05, .05), r, 0))
        for i in range(5): e = (i - 2) * .13; X, Z = x + math.cos(r) * e, z - math.sin(r) * e; lat(k, [(.026, .05), (.02, .1), (0, k.R(.22, .28))], [EIS, EIS2], 4, (X, 0, Z + k.R(-.025, .025)), k.R(), rx=.22, cap=False)
    laub(k, 14, .7, .02, s=.08); [fleck(k, x, z, .16, 0x7a6a4a, .8, .012, 6) for x, z in ((-.2, -.25), (.2, .1), (-.15, .5))]
def pit_1(k):                                                           # Speergrube: breiteres Geflecht, angespitzte Pfähle schauen am Rand heraus
    pit(k); [lat(k, [(.034, -.02), (.03, .16), (0, .28)], [WOOD, 0xf0d29a], 5, (math.sin(a) * .66, 0, math.cos(a) * .66), k.R(), rx=.5 * math.cos(a), cap=False) for a in [i * TAU / 7 + .3 for i in range(7)]]; [k.rod(EIS, (math.sin(a) * .62, .06, math.cos(a) * .62), (math.sin(a + .5) * .62, .06, math.cos(a + .5) * .62), .014, 3) for a in [i * TAU / 4 for i in range(4)]]
def pit_2(k):                                                           # Pechgrube: Geflecht mit schwarzen Pechlachen, kleines Pechfass und Lunte am Rand
    pit(k); [fleck(k, x, z, r, PECH, .85, .115, 8) for x, z, r in ((-.2, .12, .2), (.24, -.16, .17), (.1, .34, .12), (-.26, -.3, .11))]
    with k.at((.56, .0, .5)): lat(k, [(.1, 0), (.13, .11), (.13, .17), (.1, .28)], [WOOD, OAKB, WOOD], 8, cap=PECH); lat(k, [(.128, .05), (.134, .085)], EIS, 8, cap=False); lat(k, [(.134, .19), (.128, .22)], EIS, 8, cap=False)
    k.tube(PECH, [(.56, .28, .5), (.4, .13, .42), (.2, .12, .3)], [.03, .024, .02], 4)
def bolzen(k, x, y, z, L=.34):
    k.rod(0xc8a672, (x, y, z), (x, y + .03, z + L), .013, 3); lat(k, [(.026, 0), (0, .1)], EIS2, 4, (x, y + .03, z + L), rx=PI / 2 - .09, cap=False)
def bolt_(k, rows):                                                     # Bolzenfalle: Kasten mit Bolzen nach +z, Bogen darüber, Stolperschnur davor, Laub zur Tarnung
    k.ao = .45; k.aos = .4; h = .13 * rows; y0 = .12; [k.beam(OAKB, (e * .4, 0, -.42), (e * .4, y0 + h + .04, -.42), .07, .07, 0) for e in (1, -1)]; [k.beam(OAKB, (e * .4, 0, .05), (e * .4, y0 + h + .04, .05), .07, .07, 0) for e in (1, -1)]
    bx(k, WOOD, (0, y0 + h / 2, -.2), (.74, h + .05, .5)); bx(k, tint(WOOD, 1.15), (0, y0 + h + .045, -.2), (.84, .04, .58)); [bx(k, EIS, (x, y0 + h / 2, -.2), (.03, h + .07, .52)) for x in (-.3, .3)]; bx(k, 0x2a1c12, (0, y0 + h / 2, .052), (.64, h - .02, .012))
    for j in range(rows):
        for i in range(5): bolzen(k, -.24 + i * .12, y0 + .065 + j * .13, -.02)
    k.tube(OAKB, [(-.5, y0 + h + .08, -.16), (-.3, y0 + h + .09, .04), (0, y0 + h + .1, .1), (.3, y0 + h + .09, .04), (.5, y0 + h + .08, -.16)], [.02, .03, .036, .03, .02], 4); k.tube(0xe8dcc0, [(-.5, y0 + h + .08, -.16), (0, y0 + h + .09, -.34), (.5, y0 + h + .08, -.16)], [.008, .008, .008], 3)
    [lat(k, [(.024, 0), (.02, .2), (0, .26)], WOOD2, 4, (e * .62, 0, .62), cap=False) for e in (1, -1)]; k.rod(0xe8dcc0, (-.62, .15, .62), (.62, .15, .62), .007, 3); k.rod(0xe8dcc0, (.62, .15, .62), (.4, .16, .05), .007, 3); lat(k, [(.05, 0), (.05, .07)], T, 5, (0, y0 + h + .065, -.36), cap=True)
    laub(k, 30, .5, y0 + h + .075, 0, -.2, .1); laub(k, 22, .74, .02); [tuft(k, (x, .0, z), 1.2) for x, z in ((-.58, -.3), (.6, -.36), (-.5, .3), (.52, .26), (0, -.6))]
def bolt(k): bolt_(k, 1)
def bolt_1(k): bolt_(k, 2)
def stamm(k, p, L, r, c=BARK, ry=0.):
    """Liegender Stamm entlang x: Rinde, helle Schnittflächen mit Jahresring"""
    with k.at(p, ry):
        k.rod(c, (-L / 2, 0, 0), (L / 2, 0, 0), r, 7)
        for e in (1, -1):
            for q, d, f in ((r * .99, .003, 0xd9b27c), (r * .55, .006, 0xc0925c)): O = [(e * (L / 2 + d), math.cos(i / 7 * TAU) * q, math.sin(i / 7 * TAU) * q) for i in range(7)]; k.add(O, [tuple(range(7)) if e < 0 else tuple(range(6, -1, -1))], f, jit=.02)
def log_roll(k): k.ao = .2; stamm(k, (0, 0, 0), 1.36, .17); [k.add([(x, .165, -.02), (x + .12, .165, -.02), (x + .12, .172, .03), (x, .172, .03)], [(0, 3, 2, 1)], 0x6f8a3c, jit=.1) for x in (-.4, .2)]; [k.rod(BARK, (x, 0, 0), (x + .04, y, z), .03, 4) for x, y, z in ((-.3, .2, .1), (.36, -.16, .16))]
def logs_(k, tar):                                                      # Rollstämme: fünf Stämme auf schräger Rampe, vorn zwei Haltepflöcke mit Seil
    k.ao = .5; k.aos = .4; [(k.beam(OAKB, (e * .42, .0, .42), (e * .42, .36, -.6), .08, .07, 0), k.beam(OAKB, (e * .42, .0, -.58), (e * .42, .4, -.58), .07, .07, 0), k.beam(WOOD2, (e * .42, 0, .48), (e * .42, .46, .5), .06, .06, 0)) for e in (1, -1)]
    for y, z in ((.22, .3), (.34, -.02), (.46, -.34), (.5, .13), (.62, -.19)): stamm(k, (k.R(-.03, .03), y, z), 1.36, .165, PECH if tar else mix(BARK, 0x7a5a3c, k.R()), k.R(-.02, .02)); tar and [k.rod(T if i == 1 else 0xb9a27a, (x - .06, y, z), (x + .06, y, z), .178, 7) for i, x in enumerate((-.42, 0, .42))]
    k.rod(ROPE, (-.42, .42, .5), (.42, .42, .5), .018, 4); k.rod(ROPE, (.42, .42, .5), (.66, .02, .1), .014, 4); bx(k, WOOD, (.66, .05, .1), (.07, .1, .07)); [lat(k, [(.05, 0), (.046, .08)], T, 5, (e * .42, .36, .5), cap=False) for e in (1, -1)]
    laub(k, 22, .8, .02); laub(k, 12, .5, .72, 0, -.1, .1); [tuft(k, (x, .0, z), 1.3) for x, z in ((-.66, .35), (.68, -.4), (-.64, -.5))]
def logs(k): logs_(k, 0)
def logs_1(k): logs_(k, 1)
def fass(k, p, s=1., nagel=False, rz=0.):
    with k.at(p):
        lat(k, [(.17 * s, 0), (.22 * s, .13 * s), (.225 * s, .23 * s), (.17 * s, .4 * s)], [WOOD, 0x9a6b40, WOOD], 9, cap=0x7a5230); [lat(k, [(r * s, y * s), (r * s + .004, (y + .045) * s)], EIS, 9, cap=False) for y, r in ((.05, .2), (.17, .232), (.29, .205))]
        if nagel: [lat(k, [(.012, 0), (0, .1)], EIS2, 3, (math.sin(a) * .2 * s, y * s, math.cos(a) * .2 * s), a, rx=PI / 2, cap=False) for y in (.12, .25) for a in [i * TAU / 9 + y for i in range(9)]]
def blast(k):                                                            # Sprengfass: halb vergrabenes Pulverfass unter Laub, Trittbrett mit Feuerstein davor
    k.ao = .45; k.aos = .4; fleck(k, 0, 0, .66, 0x7a6242, 1, .012, 10); fass(k, (0, -.08, -.14)); bx(k, WOOD, (0, .06, .3), (.5, .035, .26), (-.12, 0, 0)); bx(k, EIS, (0, .1, .14), (.08, .05, .1)); k.tube(0xd8cba6, [(0, .1, .14), (.05, .22, .04), (0, .34, -.14)], [.012] * 3, 3); bx(k, T, (0, .33, -.14), (.1, .02, .1)); laub(k, 34, .62, .02); laub(k, 10, .2, .33, 0, -.14, .08); [tuft(k, (x, .0, z), 1.1) for x, z in ((-.5, .2), (.5, -.3), (-.3, -.5))]
def blast_1(k):                                                          # Nagelfass: drei Fässer, das mittlere mit Nägeln gespickt
    k.ao = .45; k.aos = .4; fleck(k, 0, 0, .74, 0x7a6242, 1, .012, 10); fass(k, (0, -.06, -.1), 1.1, True); fass(k, (-.4, -.1, -.24), .85); fass(k, (.4, -.1, -.22), .85); bx(k, WOOD, (0, .06, .4), (.56, .035, .26), (-.12, 0, 0)); bx(k, EIS, (0, .1, .24), (.08, .05, .1)); k.tube(0xd8cba6, [(0, .1, .24), (.05, .24, .12), (0, .39, -.1)], [.012] * 3, 3); [k.tube(0xd8cba6, [(0, .39, -.1), (e * .2, .34, -.16), (e * .4, .25, -.23)], [.011] * 3, 3) for e in (1, -1)]; bx(k, T, (0, .39, -.1), (.1, .02, .1)); laub(k, 36, .72, .02); [tuft(k, (x, .0, z), 1.1) for x, z in ((-.62, .3), (.64, .24), (0, -.62))]
FALLEN = (spikes_1, caltrop_1, pit_1, pit_2, bolt, bolt_1, logs, logs_1, log_roll, blast, blast_1)
def kettle(k):                                                          # Pechkessel: Eisenkessel kippbar im Holzgestell über der Glutpfanne; Fuß 0,8 × 0,56
    k.ao = .5; k.aos = .5; k.cull = False; [(k.beam(OAKB, (e * .35, 0, .25), (e * .31, .62, 0), .06, .06, 0), k.beam(OAKB, (e * .35, 0, -.25), (e * .31, .62, 0), .06, .06, 0), bx(k, OAKB, (e * .35, 0, 0), (.07, .05, .56)), bx(k, IRON, (e * .31, .56, 0), (.085, .1, .1))) for e in (1, -1)]; bx(k, OAKB, (0, .01, -.2), (.7, .05, .05)); bx(k, IRON, (0, .03, 0), (.42, .06, .34)); [bx(k, c, (x, .07, z), (.15, .05, .12), (0, r, 0), m='g') for x, z, r, c in ((-.1, .05, .3, EMBER), (.08, -.05, -.4, 0xffa83a), (.1, .08, .9, EMBER), (-.08, -.08, 1.2, 0xff7a2a))]
    lat(k, [(.07, .2), (.2, .28), (.245, .42), (.22, .56), (.25, .62), (.2, .64), (.19, .58)], [0x3a3d42, 0x44484e, 0x4a4e55, IRON, IRON, 0x2a2422], 10, cap=0x1a100a); [lat(k, [(r, 0), (0, .035)], c, 6, (x, .582, z), m=m, cap=False) for x, z, r, c, m in ((.05, .05, .07, 0xff8a2a, 'g'), (-.08, .02, .05, 0x3a2416, 'v'), (.02, -.09, .05, 0xff6a1a, 'g'))]; k.rod(IRON, (-.4, .6, 0), (.4, .6, 0), .02, 4); k.rod(WOOD2, (.38, .6, 0), (.38, .72, -.26), .022, 4); k.mark('fire', (0, .13, 0)); k.mark('smoke', (0, .66, 0))
def a_cow(k):                                                           # Rind: gescheckt, Teile head und leg0…3 wie die übrigen Weidetiere
    k.ao = .25; W, B, N = 0xf2e8d6, 0x8a4e2c, 0xdb9f96; fl = {(0, 1), (0, 2), (0, 3), (1, 1), (1, 2), (2, 5), (2, 6), (3, 2), (3, 3), (3, 1), (1, 7), (2, 0), (4, 3), (4, 4)}
    S = [(.36, -.31, .07, .08), (.355, -.27, .125, .125), (.345, -.08, .15, .15), (.345, .1, .145, .15), (.37, .22, .115, .135), (.4, .29, .07, .09)]; body_(k, S, lambda j, i: B if (j, i) in fl else W)
    for i, (x, z) in enumerate(((.08, .18), (-.08, .18), (.085, -.21), (-.085, -.21))):
        with k.part(f'leg{i}', (x, .26, z)): lat(k, [(.046, .05), (.034, -.11), (.028, -.21), (.036, -.262)], [B if i in (0, 3) else W, W, 0x2e221b], 5, cap=False, jit=.03)
    k.tube(W, [(0, .42, -.31), (0, .3, -.37), (0, .16, -.36)], [.016, .011, .009], 3); k.ball(B, (0, .15, -.36), (.022, .04, .022), 0, 0, (0, 0, 0)); lat(k, [(.0, .17), (.055, .2), (.06, .24)], N, 6, (0, 0, -.14), cap=False)
    with k.part('head', (0, .46, .29)):
        k.rod(W, (0, -.09, -.06), (0, .03, .05), .075, 5, .8); body_(k, [(.045, .0, .05, .05), (.045, .05, .07, .068), (.0, .15, .05, .05), (-.02, .2, .046, .042)], lambda j, i: N if j == 2 else (W if i in (2,) else B), 6)
        for q in (1, -1): k.add([(q * .05, .085, .02), (q * .15, .07, -.0), (q * .13, .03, .0), (q * .055, .045, .03)], [(0, 1, 2, 3), (3, 2, 1, 0)], B, jit=.03); k.tube(BONE, [(q * .035, .1, .03), (q * .1, .125, .03), (q * .115, .19, .05)], [.02, .015, .005], 4); k.add([(q * .0665, .05, .085), (q * .057, .05, .118), (q * .06, .072, .1)], [(0, 1, 2) if q < 0 else (2, 1, 0)], 0x15100e, jit=0)
K = ('outpost', 'tavern', 'pasture', 'windmill', 'lighthouse', 'powdermill')
ALL = {f's{s}_{a}': globals()[f's{s}_{a}'] for s in range(6) for a in K} | {f.__name__: f for f in (well, spikes, caltrop, pit, pit_open, kettle, a_cow, *FALLEN)}
