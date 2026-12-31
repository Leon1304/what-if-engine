# Sichtbare Verbesserungen: Zusatzmodelle, die js/gear.js über jede Figur legt (gleiche Gelenke wie units.py, Reiter um die Sattelhöhe angehoben).
# k_plate_<stil>_<1–5> Schultern, Brust, Arm- und Beinschienen (Schmiede: Schutz gegen Hiebe) · k_mail_<stil>_<1–5> Halsschutz und Schurz (Schutz gegen Geschosse)
# k_rang_<stil>_<1–5> Umhang, Schärpe, Rückenfahne in Spielerfarbe (Truppenstufe) · k_ross_<1–5> Decke und Harnisch für Reittiere (Truppenstufe)
# Stile: a Stahl, b Bronze, l Lamellen mit Lack, h Fell, Baumwolle, Perlen. Alles absichtlich etwas zu groß, damit man es von oben sieht.
from units import *
from nations import lat, disc, mt
from sea import feather
import east, sea
W_, S1, S2, S3, S4, GO, GO2 = 0x7a5232, 0x8d949c, 0xbfc6cd, 0xe6eaee, 0x39445a, 0xe0b24a, 0xf2cf6e
BR1, BR2, BR3 = 0x9a6a34, 0xc98a3a, 0xe3a84e; RO, SW, LA = 0xb5342a, 0x2a2630, 0x8c2a22; HI, HI2, KN, TU, KO = 0xa97a4c, 0x7d5535, 0xf0e6cf, 0x2fa7a0, 0xc46a34
# Grundton, Zweitton, Kante je Stufe
FARBE = {'a': [(W_, 0x55381f, 0x3a2716), (S1, 0x6d747c, W_), (S2, S1, 0x6d747c), (S3, S2, GO), (S4, 0x56647e, GO2)],
         'b': [(0xe6dcc4, W_, BR2), (BR1, W_, BR2), (BR2, BR1, BR3), (BR3, RO, S3), (0x4a3428, BR3, GO2)],
         'l': [(0x5b4636, SW, W_), (0x4a4e58, RO, SW), (LA, SW, GO), (SW, GO, GO2), (0xc23a2c, GO, GO2)],
         'h': [(HI, HI2, KN), (0xe4d3ac, TU, HI2), (KN, HI2, RO), (TU, KN, KO), (KO, KN, GO2)]}
def ring(k, P, C, n=9, s=.8, ph=0.): lat(k, P, C, n, (0, 0, 0), ph, False, s=(1, 1, s), jit=.03)
def schiene(k, s, c, kante, w=1.):
    """Armschiene am Unterarm (Arm gebeugt: Ellbogen (.03,-.095,0) → Hand (.02,-.125,.105))"""
    a, b = Vector((s * .029, -.1, .016)), Vector((s * .022, -.12, .08)); k.rod(c, a, b, .04 * w, 6, .92); k.rod(kante, a - (b - a) * .06, a + (b - a) * .14, .044 * w, 6, 1.)
def bein(k, c, kante, knie=False):
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * .052, HIP, 0)): k.rod(c, (0, -.145, .004), (0, -.05, .004), .046, 6, 1.06); knie and k.ball(kante, (0, -.045, .036), (.03, .028, .022), 0, 0, (0, 0, 0)); k.cyl(kante, (0, -.15, .004), .049, .014, 6)
def schulter(k, n, c, kante, r, lagen, stil):
    for s in (1, -1):
        for j in range(lagen):
            with k.at((s * (SX + .012 + j * .022), .418 - j * .032, 0), 0, 1, 0, -s * (.35 + j * .28)):
                if stil == 'l': k.box(c if j % 2 == 0 else kante, (0, -.012, 0), (r * 1.15, .022, r * 1.75), b=0)
                else: lat(k, [(r * 1.04, -r * .2), (r * .86, r * .34), (0, r * .62)], [kante if n > 3 and j == lagen - 1 else tint(c, .9), c], 7, s=(1, 1, 1.14), cap=False, jit=.03)
            if n > 2 and j == lagen - 1: k.cone(kante, (s * (SX + .03), .452, 0), .018, .04 + .012 * n, 4, (0, 0, -s * .5))
def plate(stil, n):
    def f(k):
        c, d, e = FARBE[stil][n - 1]; r0, r1 = .108 + .002 * n, .114 + .003 * n; y0, y1 = .232, .402
        if stil == 'l': m = 4 if n > 1 else 3; [ring(k, [(r0 + (i % 2) * .004, y0 + (y1 - y0) * i / m), (r0 - .002 + (i % 2) * .004, y0 + (y1 - y0) * (i + 1.12) / m)], c if i % 2 == 0 else d, 8) for i in range(m)]
        elif stil == 'h' and n > 2:                                         # Brustschmuck aus Röhrenperlen: Reihen über dem Hemd
            ring(k, [(r0, y0), (r0, y1)], d, 8); [k.rod(c if i % 2 == 0 else e, (-.058, .262 + i * .026, .088 + .004 * n), (.058, .262 + i * .026, .088 + .004 * n), .011, 4) for i in range(5)]; [k.rod(e, (x, .25, .096 + .004 * n), (x, .39, .096 + .004 * n), .007, 3) for x in (-.06, 0, .06)]
        elif n == 2 and stil in 'ab': [ring(k, [(r0 + .003 * (i % 2), y0 - .03 + i * .04), (r0 + .003 * (i % 2), y0 + .016 + i * .04)], c if i % 2 else d, 9) for i in range(5)]                                           # Kettenreihen
        else: ring(k, [(r0 - .004, y0), (r1, .31), (r1, .37), (.07, .43)], [c, c, tint(c, 1.06)], 8, ph=PI / 8)
        if n > 2 and stil in 'ab': k.box(e, (0, .25, .094 + .002 * n), (.016, .14, .014), b=0); ring(k, [(r0 + .004, y0 - .006), (r0 + .006, y0 + .018)], e, 8, ph=PI / 8)      # Grat und Saum
        if n == 1: [k.box(d, (s * .05, .245, .0), (.022, .165, .2), b=0) for s in (1, -1)]                                                                     # Riemen
        if n > 3: disc(k, e, (0, .345, .108 + .003 * n), .032, 8)
        if n == 5: k.ball(0xfff0c0 if stil != 'h' else 0xbff5ea, (0, .345, .124), (.014, .014, .008), 0, 0, (0, 0, 0), m='g')
        schulter(k, n, c, e, [.06, .066, .078, .086, .094][n - 1], [1, 1, 2, 2, 3][n - 1], stil)
        for s, a in ((1, 'armR'), (-1, 'armL')):
            with k.part(a, (s * SX, SHO, 0)): k.rod(c, (0, -.005, 0), (s * .016, -.055, 0), .047, 6, .95); n > 1 and schiene(k, s, c, e, 1 + .03 * n)
        if n > 1: bein(k, c if n > 2 else d, e, n > 2)
    return f
def mail(stil, n):
    def f(k):
        c, d, e = FARBE[stil][n - 1]; r = .078 + .005 * n; ring(k, [(r + .02, .392), (r, .425), (.058, .45 + .004 * n)], [d, c], 8, .86); n > 2 and ring(k, [(r + .024, .386), (r + .023, .4)], e, 8, .86)      # Halsschutz
        with k.part('rock', (0, 0, 0)):                                     # Schurz aus Platten, Schuppen oder Fransen
            m = 8; L = .07 + .012 * n
            for i in range(m):
                a = (i + .5) / m * TAU; x, z = math.sin(a), math.cos(a) * .84; q = lambda o, v, y: (x * o + z * v, y, z * o - x * v)
                for j in range(1 if n < 3 else 2): y = .236 - j * L * .5; o = .122 + j * .012; h = .047 - j * .004; cc = (c, d)[(i + j) % 2] if n != 3 else (c if j == 0 else d); V = [q(o, -h, y), q(o, h, y), q(o + .022, h * 1.1, y - L * .62), q(o + .024, 0, y - L * .74), q(o + .022, -h * 1.1, y - L * .62)]; k.add(V, [(0, 4, 3, 2, 1)], cc, jit=.03); n > 3 and j and k.add([q(o + .023, h, y - L * .5), q(o + .025, h * 1.1, y - L * .62), q(o + .027, 0, y - L * .74), q(o + .025, -h * 1.1, y - L * .62), q(o + .023, -h, y - L * .5), q(o + .022, 0, y - L * .6)], [(5, 4, 3, 2), (0, 5, 2, 1)], e, jit=.02)
        ring(k, [(.112, .222), (.116, .25)], e, 8)                          # Gürtel
    return f
def tuch(k, l, w, c=T, saum=None, zacken=False, z=-.078, y=.425):
    """Umhang bis knapp über den Boden; saum = Borte unten"""
    P = []
    for q, b, o in ((0, .8, -.012), (.35, 1.02, .02), (.7, 1.25, .06), (.86, 1.34, .082), (1, 1.42, .098)): P += [(-w * b, y - l * q, z - o + .018), (-w * b * .5, y - l * q, z - o - .012), (0, y - l * q, z - o - .024), (w * b * .5, y - l * q, z - o - .012), (w * b, y - l * q, z - o + .018)]
    F = [(i * 5 + j, i * 5 + j + 1, i * 5 + j + 6, i * 5 + j + 5) for i in range(4) for j in range(4)]; two(k, P, F[:12], c, mt(c)); two(k, P, F[12:], saum or c, mt(saum or c))
    if zacken: [two(k, [P[20 + j], P[21 + j], tuple((a + b) / 2 - (0, .045, 0)[i] for i, (a, b) in enumerate(zip(P[20 + j], P[21 + j])))], [(0, 1, 2)], saum or c, mt(saum or c)) for j in range(4)]
def fahne(k, x, h, w, l, spitze, rand, ast=1):
    """Rückenfahne an einer Stange hinter der Schulter"""
    k.rod(WOOD2, (x, .2, -.115), (x, h, -.14), .011, 4); k.cone(spitze, (x, h, -.14), .024, .075, 4)
    for s in (1, -1)[:ast]: two(k, [(x, h - .02, -.14), (x + s * w, h - .04, -.15), (x + s * w * .8, h - l * .5, -.135), (x + s * w, h - l, -.16), (x, h - l * .86, -.14)], [(0, 1, 2, 4), (2, 3, 4)], T, 't'); two(k, [(x, h - .02, -.14), (x + s * w, h - .04, -.15), (x + s * w, h - .075, -.15), (x, h - .055, -.14)], [(0, 1, 2, 3)], rand)
def rang(stil, n):
    def f(k):
        h = stil == 'h'; g, g2 = (KN, RO) if h else (GO, GO2); pelz = 0xf1ece0 if not h else 0xb98d5c
        k.rod(T, (-.1, .425, .052), (.1, .235, .1), .02, 4, m='t')          # Schärpe quer über die Brust
        if n == 1: ring(k, [(.15, .345), (.128, .4), (.07, .44)], [T, T], 9, .92); ring(k, [(.153, .338), (.15, .352)], g, 9, .92); return
        tuch(k, [0, .3, .34, .37, .4][n - 1], .115 + .006 * n, T, g, h or n > 3); ring(k, [(.158, .35), (.135, .405), (.07, .445)], [pelz if n > 2 else T, pelz if n > 2 else T], 9, .92)
        [k.ball(g, (s * .062, .405, .084), (.018, .018, .012), 0, 0, (0, 0, 0)) for s in (1, -1)]
        if h:                                                               # Perlenbänder
            if n > 2: [k.rod((RO, TU, KN)[i], (-.1 - .014 * i, .31 - i * .06, -.118 - i * .018), (.1 + .014 * i, .31 - i * .06, -.118 - i * .018), .012, 4) for i in range(3)]
            if n > 4: disc(k, KO, (0, .4, .108), .03, 8)
            return
        if n == 4: [k.box(GO, (s * .15, .385, 0), (.03, .07, .11), (0, 0, s * .3), b=0) for s in (1, -1)]
        if n == 5: [k.box(GO, (s * .155, .38, 0), (.034, .08, .12), (0, 0, s * .3), b=0) for s in (1, -1)]; [k.cone(GO2, (math.sin(a) * .07, .47 + math.cos(a) * .05, -.13), .016, .16, 4, (0, 0, -a)) for a in (-1.1, -.55, 0, .55, 1.1)]
    return f
def rfahne(stil, n):
    """Rückenfahne zum Rang: trägt nur vereinzelt ein Soldat (js/gear.js), darum eigenes Stück. h = gefiederte Stäbe statt Fahnen"""
    def f(k):
        if stil == 'h':
            [(k.rod(WOOD2, (s * .06, .24, -.12), (s * .13, .72 + .06 * (n - 4), -.16), .01, 4), [feather(k, (s * (.13 - .012 * j), .7 - j * .07 + .06 * (n - 4), -.16), .12, KN, SW, .03, (0, 0, -s * (1.1 + .2 * j))) for j in range(3)], k.ball(TU, (s * .13, .73 + .06 * (n - 4), -.16), .018, 0)) for s in ((1, -1) if n > 4 else (1,))]
        elif n == 3: fahne(k, -.07, .84, .16, .2, GO, GO)
        elif n == 4: fahne(k, -.07, .94, .2, .26, GO2, GO2)
        else: [fahne(k, s * .085, 1.0, s * .19, .3, GO2, GO2) for s in (1, -1)]
    return f
def ross(n):
    """Nullpunkt wie beim Reiter: Füße des Reiters auf Höhe 0, Pferderücken bei y .21 (Sattel), Rumpf z −.3 … +.29"""
    def f(k):
        y = .455 - SY; g = [WOOD2, GO, GO, GO, GO2][n - 1]; l = [.1, .15, .2, .25, .28][n - 1]
        def decke(z0, z1, c, lg, o=0.):                                     # Tuch über den Rücken, beidseits herab
            S = [(-.15 - o, y + .03 - lg), (-.135 - o, y + .03), (-.07, y + .128 + o), (.07, y + .128 + o), (.135 + o, y + .03), (.15 + o, y + .03 - lg)]; m = len(S); V = [(a, b, z) for z in (z0, z1) for a, b in S]; k.add(V, [f_ for i in range(m - 1) for f_ in ((i, m + i, m + i + 1, i + 1), (i, i + 1, m + i + 1, m + i))], c, mt(c), jit=.02)
        decke(-.3 if n > 1 else -.16, -.02 if n < 3 else .2, T, l); decke(-.31 if n > 1 else -.17, -.275 if n > 1 else -.145, g, l + .006, .004); n > 2 and decke(.18, .205, g, l + .006, .004)
        [k.rod(g, (s * .12, y + .06, .16), (s * .03, y - .02, .315), .014 + .002 * n, 4) for s in (1, -1)]; k.ball(g, (0, y - .03, .32), (.03, .035, .02), 0, 0, (0, 0, 0))                                                              # Brustriemen
        if n > 2: c = [0, 0, S2, S3, S4][n - 1]; k.add([(-.1, y + .1, .24), (.1, y + .1, .24), (.12, y - .06, .25), (0, y - .12, .345), (-.12, y - .06, .25), (0, y + .06, .335)], [(0, 4, 3, 5), (5, 3, 2, 1), (0, 5, 1)], c, jit=.03); k.ball(g, (0, y, .352), (.026, .026, .014), 0, 0, (0, 0, 0))      # Brustpanzer
        if n > 3: [k.ball(S3 if n == 4 else S4, (s * .085, y + .07, -.24), (.07, .06, .085), 1, 0, (0, 0, 0)) for s in (1, -1)]; [k.cone(g, (s * .155, y + .02 - l, z), .016, -.04, 4) for s in (1, -1) for z in (-.22, -.1, .04, .15)]
        if n == 5: k.rod(GO2, (0, y + .12, -.2), (0, y + .34, -.27), .012, 4); two(k, [(0, y + .34, -.27), (0, y + .18, -.22), (.0, y + .2, -.46), (0, y + .3, -.5)], [(0, 1, 2, 3)], T, 't')
    return f
def ele(n, haudah=False):
    """Kriegselefant: Decken an den Flanken, Schilde, Fahnen am Turm (haudah: ohne Fahnen, sie stünden mitten in der Haudah der Inder)"""
    def f(k):
        g = GO if n < 5 else GO2; l = .3 + .06 * n
        for s in (1, -1):
            V = [(s * .4, 1.34, -.62), (s * .4, 1.34, .34), (s * .5, 1.34 - l * .6, -.64), (s * .5, 1.34 - l * .6, .36), (s * .5, 1.34 - l, -.64), (s * .5, 1.34 - l, .36)]; two(k, V[:4], [(0, 1, 3, 2)], T, 't'); two(k, V[2:], [(0, 1, 3, 2)], T, 't'); [two(k, [(s * .512, y, -.65), (s * .512, y, .37), (s * .512, y - .05, .37), (s * .512, y - .05, -.65)], [(0, 1, 2, 3)], g) for y in (1.38 - l, 1.5 - l)[:1 if n < 2 else 2]]
            for i in range(min(3, n - 1)): k.cyl(S2 if n < 4 else S4, (s * .51, 1.2, -.46 + i * .32), .12, .03, 8, .8, (0, 0, -s * PI / 2)); k.cone(g, (s * .54, 1.2, -.46 + i * .32), .04, .06, 5, (0, 0, -s * PI / 2))
        for i, (x, z) in enumerate(((.2, -.42), (-.2, -.42), (.2, .14), (-.2, .14))[:0 if haudah else n - 1]): k.rod(WOOD2, (x, 1.5, z), (x, 2.5 + .06 * n, z), .015, 4); k.cone(g, (x, 2.5 + .06 * n, z), .03, .1, 4); two(k, [(x, 2.48 + .06 * n, z), (x, 2.2 + .06 * n, z), (x * 1.1, 2.24 + .06 * n, z - .34), (x * 1.1, 2.4 + .06 * n, z - .38)], [(0, 1, 2, 3)], T, 't')
    return f
def war(n):
    """Kriegsschiff: Wimpel an der Reling, vergoldete Bordwand, Rundschilde, Heckbanner"""
    def f(k):
        g = GO if n < 5 else GO2
        for s in (1, -1):
            for i in range(n + 1): z = -1.35 + i * 2.5 / n; w = .5 * (1 - .95 * abs(z / 2) ** 3.4) + .02; k.rod(WOOD2, (s * w, .42, z), (s * (w + .05), 1.02, z), .016, 4); k.cone(g, (s * (w + .05), 1.02, z), .03, .08, 4); two(k, [(s * (w + .05), 1.0, z), (s * (w + .045), .78, z), (s * (w + .05), .84, z - .3)], [(0, 1, 2)], T, 't')
            if n > 1: [(lambda w: (k.cyl(T if i % 2 else (S2 if n < 4 else S4), (s * w, .42, z), .13, .035, 8, .85, (0, 0, -s * PI / 2), m='t' if i % 2 else 'v'), k.cone(g, (s * (w + .03), .42, z), .04, .05, 5, (0, 0, -s * PI / 2))))(.5 * (1 - .95 * abs(z / 2) ** 3.4) + .03) for i in range(2 * n - 1) for z in (-1.1 + i * 2.1 / (2 * n - 2),)]
        if n > 2: k.rod(WOOD2, (0, .6, -1.95), (0, 2.0 + .1 * n, -2.1), .028, 5); k.cone(g, (0, 2.0 + .1 * n, -2.1), .05, .14, 5); y = 1.96 + .1 * n; two(k, [(0, y, -2.1), (0, y - .62, -2.05), (.05, y - .5, -2.5), (-.04, y - .56, -2.86), (.03, y - .06, -2.9), (0, y - .02, -2.5)], [(0, 1, 2, 5), (5, 2, 3, 4)], T, 't'); two(k, [(0, y + .01, -2.1), (0, y - .06, -2.1), (.03, y - .12, -2.9), (.03, y - .05, -2.9)], [(0, 1, 2, 3)], g)
        if n > 3: k.ball(0xffc060, (0, 1.16, -2.0), .07, 0, m='g'); [k.rod(g, (s * .05, 1.05, -2.0), (s * .05, 1.27, -2.0), .012, 4) for s in (1, -1)]
    return f
ALL = {**{f'k_eleh_{n}': U(ele(n, True)) for n in range(1, 6)}, **{f'k_{t}_{s}_{n}': U(g(s, n)) for t, g in (('plate', plate), ('mail', mail)) for s in 'ablh' for n in range(1, 6)}, **{f'k_rang_{s}_{n}': U(rang(s, n)) for s in 'ah' for n in range(1, 6)}, **{f'k_rf_{s}_{n}': U(rfahne(s, n)) for s, a in (('a', 3), ('h', 4)) for n in range(a, 6)}, 'k_rf_10': U(east.sashi10), 'k_rf_6': U(sea.banner6), **{f'k_{t}_{n}': U(g(n)) for t, g in (('ross', ross), ('ele', ele), ('war', war)) for n in range(1, 6)}}
