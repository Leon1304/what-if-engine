"""Umgebung im neuen Bildstil, Teil Rohstoffe und Kleinteile: Gold, Stein, Beeren, Fischschwarm, Trümmer, Fundamente, getragene Güter, Werkzeug, Schätze, Lager, Dorfschmuck, Fallen, Geschosse, Hofgerät, eroberbare Orte.
    Blender -b --factory-startup --python bannermark/blender/stilu_rohstoffe.py [-- nur=gold_*,d_lamp]      danach: node bannermark/tools/einsetzen.mjs bannermark/assets/raw/um/u_rohstoffe.glb
Namen, Maße, Drehpunkte und Marken wie in common.py, neutral.py, sea.py, props.py, civic.py, dorf.py, dorf2.py und orte.py. Je Eintrag unten in ALLE: Bauweise und Stoff
('ziegel' = Stein und Putz ohne Foto, 'glatt' = runde Flächen mit Metallmarken, None = kantig, Stoffe rät der Lader).
Gold: Gestein im Netz v, Gold im Netz g; js/flora.js macht daraus die leuchtenden Brocken (MAT.gem). Steine und Beeren nimmt js/flora.js ebenfalls von hier."""
import sys, os, fnmatch, traceback, zlib; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, math
from mathutils import Euler
from stilbaukit import *
from stil import M_GOLD, M_BRONZE, FELL_BRAUN
from kit import _hull
G1, G2, G3 = 0xffc61f, 0xf5a615, 0xffe066; S1, S2, S3 = 0xc3c7c9, 0xa9b0b6, 0xdcdcd6; R1, R2 = 0x74767d, 0x5f626b; MUENZ = 0xf6c93c; SCHNITT = 0xe0bd8c; ERDE, ERDE2 = 0xa08a68, 0x85725a      # Erde immer unter 40 % Sättigung, sonst legt der Lader Holzmaserung darauf
# ====================================================================== Brocken und Blöcke
def brocken(k, c, p, d, n=10, m='v', ry=None, rx=0., rz=0., hell=(.74, 1.22), v=.1):
    """Facettierter Brocken: konvexe Hülle weniger, gut verteilter Punkte; oben hell, unten dunkel. Mitte der Grundfläche bei p"""
    P = []
    for i in range(n): y = 1 - 1.55 * (i + .5) / n; a = i * 2.4 + k.R(-.25, .25); q = math.sqrt(max(0, 1 - y * y)); f = k.R(1 - v, 1 + v); P.append((math.cos(a) * q * d[0] * f, y * d[1] * f, math.sin(a) * q * d[2] * f))
    P += [(math.cos(a) * d[0] * .8, -.45 * d[1], math.sin(a) * d[2] * .8) for a in (.5, 2.6, 4.7)]; V, F = _hull(P); C = []
    for f in F: a, b, e = (Vector(V[i]) for i in f[:3]); N = (b - a).cross(e - a).normalized(); C.append(tint(c, hell[0] + (hell[1] - hell[0]) * (.5 + .5 * N.y) + .1 * N.x))
    with k.at(p, k.R(0, TAU) if ry is None else ry, 1, rx, rz): faces(k, V, F, C, m)
def klotz(k, c, p, d, ry=0., rx=0., rz=0., b=.2, schief=.12, m='v', boden=True):
    """Behauener Block mit breit gefasten Kanten, leicht unregelmäßig; d = Breite, Höhe, Tiefe; p = Mitte unten"""
    w, h, t = d; e = min(d) * b; S = []
    for y in (0, 1):
        for x, z in ((-1, -1), (1, -1), (1, 1), (-1, 1)): o = [k.R(-schief, schief) * q / 2 for q in d]; f = 1 - .12 * y; S.append((x, 1 if y else -1, z, Vector((x * w / 2 * f + o[0], h * y + o[1] * y, z * t / 2 * f + o[2]))))
    V = []
    for x, y, z, q in S: V += [tuple(q + Vector(v)) for v in ((0, -y * e, -z * e), (-x * e, 0, -z * e), (-x * e, -y * e, 0))]
    i = lambda y, j, a: (y * 4 + j % 4) * 3 + a; F, C = [], []; c = rgb(c)
    def f(q, h_): F.append(q); C.append(tint(c, h_ * k.R(.97, 1.03)))
    f(tuple(i(1, j, 1) for j in range(4)), 1.1); boden and f(tuple(i(0, j, 1) for j in range(4)), .7)
    for j, a in enumerate((2, 0, 2, 0)):
        o = 0 if a == 2 else 2; f((i(0, j, a), i(0, j + 1, a), i(1, j + 1, a), i(1, j, a)), (.8, .94, 1.0, .88)[j]); f((i(1, j, a), i(1, j + 1, a), i(1, j + 1, 1), i(1, j, 1)), 1.24); f((i(0, j, a), i(0, j + 1, a), i(0, j + 1, 1), i(0, j, 1)), .72)
        f((i(0, j + 1, a), i(1, j + 1, a), i(1, j + 1, o), i(0, j + 1, o)), 1.12); f((i(1, j, 0), i(1, j, 1), i(1, j, 2)), 1.28)
    with k.at(p, ry, 1, rx, rz): koerper(k, V, F, C, m)
def spalte(k, c, p, h, r, rx=0., rz=0., m='v', n=5, c2=None):
    """Dicker Kristall: fünf Seiten, schräge Spitze"""
    a0 = k.R(0, TAU); V = [(math.sin(a0 + i / n * TAU) * r * q, y, math.cos(a0 + i / n * TAU) * r * q) for q, y in ((.8, 0), (1, h * .62)) for i in range(n)] + [(r * .25, h, 0)]
    F = [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [(n + i, n + (i + 1) % n, 2 * n) for i in range(n)]
    with k.at(p, 0, 1, rx, rz): koerper(k, V, F, [tint(c, (.82, 1., .9, 1.08, .95)[i % 5]) for i in range(n)] + [tint(c2 or c, (1.05, 1.22, 1.1, 1.28, 1.15)[i % 5]) for i in range(n)], m)
def gold(v):
    """Goldvorkommen: dunkler Fels, den breite Goldadern durchziehen, darauf und davor große Goldbrocken"""
    F = [[(-.14, -.2, .62, .5, .56, .3), (.34, .02, .42, .34, .44, -.5), (-.36, .3, .38, .24, .36, .9)], [(.16, -.18, .6, .56, .5, -.25), (-.34, -.02, .44, .38, .46, .5), (.28, .34, .36, .22, .34, -.9)], [(0, -.24, .56, .44, .5, .1), (-.38, .1, .38, .36, .4, .7), (.38, .12, .4, .3, .42, -.6)]][v]
    B = [[(-.16, .46, -.16, .25, .24), (.14, .38, .02, .17, .17), (.38, .28, .1, .16, .16), (.1, 0, .44, .21, .21), (-.38, .2, .32, .14, .14)], [(.2, .5, -.16, .22, .22), (-.1, .36, .04, .19, .19), (-.38, .33, .06, .15, .15), (-.08, 0, .46, .2, .2), (.34, .18, .36, .14, .14)], [(.04, .4, -.22, .25, .24), (.36, .26, .1, .17, .17), (-.34, .32, .1, .17, .17), (0, 0, .34, .24, .22), (.3, 0, .46, .12, .12)]][v]
    def f(k):
        k.ao = .5; k.aos = .6; k.st.append(k.st[-1] @ Matrix.Diagonal((1.05, 1.24, 1.05, 1)))
        for i, (x, z, w, h, t, a) in enumerate(F):
            klotz(k, (R1, R2, 0x6b6d75)[i], (x, -.06, z), (w, h + .06, t), a, k.R(-.08, .08), k.R(-.1, .1), .2, .16, boden=False)
            klotz(k, G2, (x, h * (.4, .42, .36)[i] - .03, z), (w * .985, h * .17, t * .985), a, (.12, -.1, .15)[i], (.3, -.34, .26)[i] * (1 if v != 1 else -1), .22, .05, 'g')
        for i, (x, y, z, r, h) in enumerate(B): brocken(k, (G1, G2, G1, G1, G2)[i], (x, y, z), (r, h, r * .94), 9, 'g', hell=(.7, 1.16), v=.08)
        for i, (x, y, z, r, h) in enumerate(B[:2]): spalte(k, G1, (x + (.13 if i else -.12), y - .02, z + .1), h * 1.5, r * .42, .35, -.5 if i == 0 else .5, 'g', 5, G3)
        for a in [v + .4 + i * 1.05 for i in range(6)]: x, z = math.sin(a) * .58, math.cos(a) * .56; k.R() < .65 and knauf(k, G1, (x, .045, z), k.R(.055, .085), 'g')
        for a in (2.2 + v, 3.9 + v): brocken(k, R1, (math.sin(a) * .56, .0, math.cos(a) * .56), (.13, .11, .12), 7)
        k.st.pop()
    return f
def rock(v):
    """Steinvorkommen: helle, klar behauene Blöcke übereinander, kühl im Ton, damit sie auf Gras, Sand und Erde stehen"""
    B = [[(-.24, 0, -.18, .6, .46, .5, .2), (.36, 0, -.06, .44, .34, .5, -.35), (-.14, .42, -.16, .44, .3, .36, .5), (.02, 0, .4, .46, .24, .32, .1), (-.5, 0, .3, .24, .2, .26, .7)], [(.2, 0, -.2, .62, .4, .48, -.15), (-.36, 0, .0, .46, .52, .46, .3), (.22, .38, -.2, .4, .36, .36, .25), (.18, 0, .38, .48, .26, .34, -.25), (.56, 0, .2, .22, .18, .24, .6)], [(-.04, 0, -.26, .7, .34, .42, .05), (-.4, 0, .18, .4, .3, .44, .4), (.36, 0, .2, .46, .42, .42, -.3), (-.2, .32, -.24, .4, .3, .34, .35), (-.02, 0, .46, .34, .2, .28, .1)]][v]
    def f(k):
        k.ao = .5; k.aos = .62
        for i, (x, y, z, w, h, t, a) in enumerate(B): klotz(k, (S1, S2, S3, S1, S2)[i], (x, y - .03, z), (w, h + .03, t), a, k.R(-.05, .05), k.R(-.06, .06), .17, .1, boden=False)
        x, y, z, w, h, t, a = B[0]; X, Y, Z, W, H, T_, A = B[1 if v else 0]
        with k.at((X, 0, Z), A): [flach(k, 0x7d858c, (W * q, H * .22, T_ / 2 + .006), .035, H * .5, 0, rz=.06) for q in (-.2, .12)]      # Bohrlöcher vom Brechen
        for a in [v * .7 + i * 1.3 for i in range(5)]: brocken(k, S1, (math.sin(a) * .6, 0, math.cos(a) * .56), (k.R(.07, .12), .08, .09), 7)
    return f
KUPPEN = [(0, .02, -.06, .36, .5), (.34, 0, .06, .27, .36), (-.33, 0, .1, .28, .38), (.12, 0, .34, .26, .32), (-.14, 0, -.36, .27, .36), (.26, 0, -.3, .24, .33)]
def berry(k):
    """Beerenbusch: sattgrüne Kuppen, darauf dicke rote Früchte; js/flora.js legt das Laub darüber"""
    k.ao = .45; k.aos = .55
    for i, (x, y, z, r, h) in enumerate(KUPPEN): brocken(k, mix(0x3f7f2c, 0x5d9c38, (i * .37) % 1), (x, y + h * .3, z), (r, h * .78, r), 9, hell=(.7, 1.2))
    for i in range(26):
        x, y, z, r, h = KUPPEN[i % 6]; a = i * 2.4 + .5; e = k.R(.25, 1.15); q = math.cos(e); X, Y, Z = x + math.cos(a) * q * r * 1.06, y + h * .3 + math.sin(e) * h * .8, z + math.sin(a) * q * r * 1.06
        if math.hypot(X, Z) < .2 and Y < .4: Y = .5
        beere(k, (X, Y, Z), k.R(.06, .082), k.pick((0xe0182e, 0xf02a3c, 0xc9103a)))
def beere(k, p, r, c):
    V = [(0, 1, 0), (0, -1, 0)] + [(math.sin(a) * .95, y, math.cos(a) * .95) for y, o in ((.3, 0), (-.35, .6)) for a in [o + i / 5 * TAU for i in range(5)]]
    F = [(0, 2 + i, 2 + (i + 1) % 5) for i in range(5)] + [(2 + i, 7 + i, 2 + (i + 1) % 5) for i in range(5)] + [(7 + i, 7 + (i + 1) % 5, 2 + (i + 1) % 5) for i in range(5)]
    with k.at(p, k.R(0, TAU)): koerper(k, [tuple(x * r for x in v) for v in V], F, [tint(c, (1.5, 1.25, 1.35, 1.15, 1.45)[i]) for i in range(5)] + [tint(c, .95)] * 5 + [tint(c, .75)] * 5)
def ring_(k, r, w, y=.012, n=18, c=0x8fb9c6, x=0., z=0., luecke=0): faces(k, [(x + math.sin(i / n * TAU) * q, y, z + math.cos(i / n * TAU) * q) for q in (r - w, r) for i in range(n)], [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n) if not luecke or i % luecke], [rgb(c)] * len([i for i in range(n) if not luecke or i % luecke]))
def fisch(k, p, a, s, c, bauch=0xf4f2e6, ry=0):
    """Dicker Fisch mit großer Schwanzflosse, schwimmt nach +z"""
    with k.at(p, a, s):
        L = [(.5, .02, .03), (.3, .125, .135), (-.02, .13, .145), (-.34, .035, .05)]; n = 5; V = [(math.sin(i / n * TAU) * w, math.cos(i / n * TAU) * h, z) for z, w, h in L for i in range(n)]
        F = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(3) for i in range(n)]; koerper(k, V, F, [tint(c if i in (0, 4) else mix(c, bauch, .55) if i == 1 else bauch, 1.12 if i == 0 else 1.) for j in range(3) for i in range(n)])
        S = [(0, .0, -.3), (0, .2, -.58), (0, .0, -.48), (0, -.14, -.56)]; faces(k, S + [(x + .012, y, z) for x, y, z in S], [(0, 1, 2), (0, 2, 3), (6, 5, 4), (7, 6, 4)], [tint(c, .85)] * 4); D = [(0, .13, .2), (0, .28, -.04), (0, .1, -.16)]; faces(k, D + D, [(0, 1, 2), (5, 4, 3)], [tint(c, .8)] * 2)
        with k.at((0, .05, -.52)): faces(k, [(-.17, 0, -.14), (0, 0, .1), (.17, 0, -.14), (0, .0, -.04)], [(0, 1, 3), (1, 2, 3)], [tint(c, .95)] * 2)
        [knauf(k, 0x1c1a20, (e * .095, .05, .34), .03) for e in (1, -1)]
def fish(k):
    """Fischschwarm: sieben Fische im Kreis, dreht js/schwarm.js langsam; darum helle Wellenringe"""
    k.ao = 0; k.cull = False; C = [0xf0813a, 0x5f9fb4, 0xf3a640, 0x7fb9c6, 0xee6c3c, 0x5a93ac, 0xf0b95a]
    for i in range(7): a = i / 7 * TAU + k.R(-.12, .12); r = (.42, .3, .46, .34, .44, .28, .4)[i]; fisch(k, (math.sin(a) * r, k.R(.03, .08), math.cos(a) * r), a + PI / 2 + .12, k.R(.34, .42), C[i])
    ring_(k, .6, .018, .01, 20, 0x8fb9c6, luecke=3); ring_(k, .17, .014, .012, 10, 0x8fb9c6, luecke=4)
def stuecke(v):
    def f(k): k.ao = .2; klotz(k, (S2, FELS2, FELS)[v], (0, 0, 0), ((.2, .15, .17), (.17, .17, .15), (.22, .11, .16))[v], v, .1, .08, .2, .15, boden=False); v == 1 and brocken(k, FELS, (.11, 0, .06), (.05, .05, .05), 6)
    return f
# ====================================================================== Kleine Bausteine
HOLZF = (0x9a6a3c, 0x85592f, 0xa97a48); MOOS = 0x7fa04a; AQUA = 0x6fe8f0; EIS1, EIS2 = 0x9aa3ac, 0xcfd6dc; PECH = 0x1f1916; BEIN1, BEIN2 = 0xf0e6cc, 0xd9ccab; LAUBF = (0x8aa648, 0xa4b352, 0xb8944a, 0x96743c, 0x789540)
def steinkranz(k, x, z, r, n=8, s=.17, y=-.01): [klotz(k, k.pick((S1, S2, FELS2)), (x + math.sin(a) * r, y, z + math.cos(a) * r), (s, s * .68, s * .8), a, b=.22, boden=False) for a in [i / n * TAU for i in range(n)]]
def feuer(k, x, z, r=.3, y=.02, marke=True, n=8):
    """Lagerfeuer: dicke Ringsteine, gekreuzte Scheite, Glut"""
    flach_oben(k, 0x3a2c24, (x, y, z), r * .95, 8); steinkranz(k, x, z, r, n, r * .56, y - .02); [k.rod(EICHE, (x + math.sin(a) * r * .72, y + .03, z + math.cos(a) * r * .72), (x - math.sin(a) * r * .1, y + r * .55, z - math.cos(a) * r * .1), r * .15, 5) for a in (.3, 2.4, 4.5)]
    [knauf(k, c, (x + math.sin(a) * r * .32, y + r * .16, z + math.cos(a) * r * .32), r * .2, 'g') for a, c in ((1.3, 0xff8a24), (3.4, 0xffb340), (5.5, 0xff6a1c))]; marke and k.mark('fire', (x, y + .06, z))
def stamm(k, p, l, r, ry=0, c=None):
    """Liegender Stamm mit hellen Schnittflächen, Achse entlang x"""
    c = c or k.pick(HOLZF)
    with k.at(p, ry): dreh(k, [SCHNITT, c, c, SCHNITT], [(0, -l / 2 - .004), (r * .94, -l / 2), (r, -l / 2 + .03), (r, l / 2 - .03), (r * .94, l / 2), (0, l / 2 + .004)][:6], 7, p=(0, r, 0), r=(0, 0, PI / 2)) if False else (k.cyl(c, (-l / 2, r, 0), r, l, 7, 1, (0, 0, -PI / 2)), [faces(k, [(e * (l / 2 + .004), r + math.cos(a) * r * .78, math.sin(a) * r * .78) for a in [-e * j / 7 * TAU for j in range(7)]], [tuple(range(7))], [rgb(SCHNITT)]) for e in (1, -1)])
def spitz(k, p, h, r=.06, rx=0., rz=0., c=None, cs=0xf0d29a, n=5, ry=0, hs=None):
    """Angespitzter Pfahl"""
    with k.at(p, ry, 1, rx, rz): dreh(k, [c or k.pick(HOLZF), cs], [(r, 0), (r * .96, h - (hs or r * 3)), (0, h)], n)
def muenzen(k, p, r, n=7, m='v'):
    for i in range(n): a, q = i * 2.4, r * math.sqrt((i + .3) / n); k.cyl(k.pick((MUENZ, 0xe9ad28, 0xffdf70)), (p[0] + math.sin(a) * q, p[1], p[2] + math.cos(a) * q), .045, .016, 6, 1, (k.R(-.5, .5), 0, k.R(-.5, .5)), m)
def muenzberg(k, p, w, d, h, n=16):
    """Gewölbter Berg aus Gold, obenauf einzelne große Münzen und Edelsteine"""
    with k.at(p):
        kugel(k, 0xe9ac24, (0, 0, 0), (w / 2, h, d / 2), 8)
        for i in range(n): a = i * 2.4; q = math.sqrt((i + .4) / n) * .88; x, z = math.sin(a) * q * w / 2, math.cos(a) * q * d / 2; y = h * math.sqrt(max(0, 1 - q * q)); k.cyl((MUENZ, 0xffe07a, 0xf0b02c)[i % 3], (x, y - .005, z), .058, .022, 7, 1, (z / d * 1.6 + k.R(-.2, .2), 0, -x / w * 1.6 + k.R(-.2, .2)))
def edelstein(k, p, r, c): k.cone(c, p, r, r * 1.1, 6, m='g'); k.cone(tint(c, .8), (p[0], p[1], p[2]), r, r * .7, 6, (PI, 0, 0), 'g')
def truhe(k, W, D, H, voll=.2, n=16):
    """Große offene Schatztruhe: dicke Bohlen, breite Goldbeschläge, gewölbter Deckel nach hinten geklappt"""
    C = (0x9a5f30, 0x86502a); q = H / 2
    for i in range(2): klotz(k, C[i], (0, q * i, 0), (W, q * .97, D), b=.07, schief=0, boden=False)
    faces(k, [(x * W * .42, H * .965, z * D * .4) for x, z in ((-1, 1), (1, 1), (1, -1), (-1, -1))], [(0, 1, 2, 3)], [rgb(0x3a2418)])
    for x in (-.33, .33): k.box(GOLD, (x * W, -.0, 0), (W * .1, H * 1.01, D * 1.05), b=0)
    for e in (1, -1): [k.box(GOLD, (e * W * .47, 0, s * D * .45), (W * .11, H * 1.02, D * .17), b=.01) for s in (1, -1)]; rohrring = dreh(k, EISEN, [(.055, -.014), (.07, 0), (.055, .014), (.04, 0), (.055, -.014)], 7, p=(e * W * .53, H * .55, 0), r=(0, 0, PI / 2))
    klotz(k, GOLD, (0, H * .42, D * .5), (W * .2, H * .52, .05), schief=0, b=.2); k.box(0x3a2418, (0, H * .58, D * .5 + .051), (.03, .07, .006), b=0)
    with k.at((0, H, -D / 2), 0, 1, -1.3):                                # Deckel: halbe Tonne
        A = [i / 5 * PI for i in range(6)]; V = [(x, math.sin(a) * D * .5 + .02, D / 2 - math.cos(a) * D / 2) for x in (-W / 2, W / 2) for a in A]; koerper(k, V, [tuple(reversed((i, i + 1, 7 + i, 6 + i))) for i in range(5)] + [tuple(range(6)), tuple(reversed(range(6, 12)))], [tint(C[i % 2], 1.02) for i in range(5)] + [rgb(C[1])] * 2)
        faces(k, [(x * W * .45, .021, D / 2 + z * D * .44) for x, z in ((-1, 1), (1, 1), (1, -1), (-1, -1))], [(3, 2, 1, 0)], [rgb(0x5a3820)])
        for x in (-.43, 0, .43): V = [(x * W + e * W * .05, math.sin(a) * D * .53 + .02, D / 2 - math.cos(a) * D * .53) for e in (-1, 1) for a in A]; koerper(k, V, [tuple(reversed((i, i + 1, 7 + i, 6 + i))) for i in range(5)] + [tuple(range(6)), tuple(reversed(range(6, 12)))], [rgb(GOLD)] * 7)
    muenzberg(k, (0, H * .86, 0), W * .84, D * .8, voll, n); [edelstein(k, (x * W, H * .86 + voll * y, z * D), .05, c) for x, y, z, c in ((-.2, .95, .12, 0xff4a5a), (.17, 1.0, .1, 0x3ad08a), (.28, .7, -.1, 0x5aa8ff))]
def pflock_zelt(k, p, w, d, h, ry, deck=D_LEDER, c=0xdcc79c): zelt(k, p, w, d, h, ry, deck, True, c)
def grasbueschel(k, p, s=1.): [k.cone(k.pick((0x7a9c3e, 0x93b04c)), (p[0] + math.sin(a) * .04 * s, p[1], p[2] + math.cos(a) * .04 * s), .03 * s, .2 * s, 3, (math.cos(a) * .4, 0, -math.sin(a) * .4)) for a in (.3, 2.4, 4.5)]
# ====================================================================== Baustellen und Trümmer
def rubble(s):
    def f(k):
        k.ao = .5; k.aos = .6; R_ = s * .72; n = {2: 11, 3: 18, 4: 26}[s]; platz(k, (0, 0, 0), s * 1.42, s * 1.42, 0x6d5d4c)
        kugel(k, 0x7c7266, (0, -.02, 0), (R_ * .78, .2 + s * .05, R_ * .74), 9); kugel(k, 0x8a7f72, (R_ * .4, -.02, -R_ * .38), (R_ * .42, .2 + s * .05, R_ * .4), 7)
        for i in range(n): a = i * 2.4; q = R_ * math.sqrt((i + .5) / n) * .95; w = k.R(.28, .46); klotz(k, k.pick((FELS, FELS2, FELS3, 0xd9ccb4)), (math.sin(a) * q, max(0., .24 - q * .17), math.cos(a) * q), (w, k.R(.2, .32), w * .75), a, k.R(-.35, .35), k.R(-.35, .35), .18, .15)
        for e, g in ((-1, -1), (1, -1)):                                  # stehen gebliebene Mauerecken
            for j, (x, z, h) in enumerate(((0, 0, 1.), (-e * .38, 0, .62), (0, .38, .5))): hh = (.5 + s * .11) * h; klotz(k, FELS2 if j % 2 else FELS, (e * R_ * .84 + x, -.02, g * R_ * .84 + z), (.37, hh, .37), 0, b=.13, schief=.06, boden=False)
        for a, l, h in ((.5, 1.0, .5), (2.2, 1.2, .62), (3.9, .9, .42), (5.2, 1.1, .5))[:s + 1]: x, z = math.sin(a) * R_ * .7, math.cos(a) * R_ * .7; balken(k, (x, .05, z), (x * .1 + k.R(-.1, .1), h, z * .1), .13, k.pick((0x3a2e28, 0x5a4030, EICHE)))
        [flach_oben(k, c, (math.sin(a) * R_ * .45, .245, math.cos(a) * R_ * .45), .1, 6, 'g') for a, c in ((1., 0xff7a24), (3.1, 0xffa03a), (5., 0xff6a1c))]; [knauf(k, 0xff8a2a, (math.sin(a) * R_ * .5, .27, math.cos(a) * R_ * .5), .07, 'g') for a in (.8, 2.9, 4.8)]
        for x, z in ((-.55, .6), (.2, .78), (.72, .3)): rel(k, 0xb5502f, (x * R_, .03, z * R_), .26, .05, .2, k.R(0, 3))
        k.mark('smoke', (0, .4, 0)); s == 3 and k.mark('smoke', (.99, .3, -.81)); s == 4 and k.mark('smoke', (1.32, .3, -1.08))
    return f
def found(w, d):
    """Abgestecktes Fundament: festgetretene Erde, große Grundsteine, Pflöcke mit Schnur, Bretter und Schaufel"""
    def f(k):
        k.ao = .3; k.aos = .7; W, D = w * 1.5, d * 1.5; X, Z = W / 2 - .14, D / 2 - .14; x, z = X - .28, Z - .28; flach_oben_r(k, 0xa48c68, .02, W - .14, D - .14); flach_oben_r(k, 0xbaa27c, .028, 2 * x - .3, 2 * z - .3)
        nx, nz = round(2 * x / .44), round(2 * z / .44)
        for q in (1, -1):
            [klotz(k, k.pick((FELS, FELS2, S1)), (-x + 2 * x * (i + .5) / nx, .0, q * z), (2 * x / nx * .95, k.R(.11, .15), .26), b=.16, schief=.05, boden=False) for i in range(nx) if q < 0 or i < nx * .45]
            [klotz(k, k.pick((FELS, FELS2, S1)), (q * x, .0, -z + 2 * z * (i + .5) / nz), (.26, k.R(.11, .15), 2 * z / nz * .95), b=.16, schief=.05, boden=False) for i in range(nz) if q < 0 or i < nz * .6]
        C = [(-X, -Z), (X, -Z), (X, Z), (-X, Z)]
        for i, (a, b) in enumerate(C): e = C[(i + 1) % 4]; k.box(0xc99a5c, (a, -.02, b), (.09, .27, .09), b=0); k.box(0xd2402e, (a, .2, b), (.1, .05, .1), b=0); k.beam(ROPE, (a, .17, b), (e[0], .17, e[1]), .018, .018, 0)
        bretterstapel(k, (-x * .35, .03, z * .3), 2, .4, .85, .25); [klotz(k, S1, (x * .45 + a, .03, -z * .3 + b), (.24, .17, .2), a * 3) for a, b in ((0, 0), (.27, .07), (.1, .25))]
        k.rod(EICHE2, (x * .15, .05, z * .55), (x * .15 + .5, .08, z * .65), .028, 5); k.box(EIS1, (x * .15 + .58, .04, z * .665), (.17, .04, .14), (0, -.2, 0), b=0)
    return f
def scaf(w, d):
    """Gerüst um die Baustelle: dicke Stangen, ein Laufboden, Streben"""
    def f(k):
        W, D = w * .75 - .08, d * .75 - .08; P = [(x, z) for x in [(-1 + 2 * i / w) * W for i in range(w + 1)] for z in (-D, D)] + [(x, z) for z in [(-1 + 2 * i / d) * D for i in range(1, d)] for x in (-W, W)]
        [k.rod(k.pick(HOLZF), (x, 0, z), (x, k.R(1.42, 1.52), z), .05, 6) for x, z in P]
        for y in (.72, 1.3): [k.beam(EICHE2, (-W, y, e * D), (W, y, e * D), .07, .07, 0) for e in (1, -1)]; [k.beam(EICHE2, (e * W, y, -D), (e * W, y, D), .07, .07, 0) for e in (1, -1)]
        [k.box(k.pick((0xc99a5c, 0xb98a4e)), (-W + 2 * W * (i + .5) / (w * 2), .76, e * (D - .16)), (W / w * .96, .05, .34), b=0) for i in range(w * 2) for e in (1, -1)]; [k.box(k.pick((0xc99a5c, 0xb98a4e)), (e * (W - .16), .76, -D + .34 + (2 * D - .68) * (i + .5) / (d * 2)), (.34, .05, (D - .34) / d * .96), b=0) for i in range(d * 2) for e in (1, -1)]
        [k.beam(EICHE, (-W, .05, e * D), (-W + 1.2, .74, e * D), .06, .06, 0) for e in (1, -1)]; [k.beam(EICHE, (e * W, .05, D), (e * W, .74, D - 1.2), .06, .06, 0) for e in (1, -1)]
    return f
def chest(k):
    """Kleine offene Truhe"""
    k.ao = .3; k.aos = .6; truhe(k, .7, .44, .28, .12, 5)
def mark(k):
    """Markstein: zwei runde Stufen, kantiger dunkler Stein mit leuchtenden Zeichen, zwei Masten mit Tuch in Spielerfarbe"""
    k.ao = .8; k.aos = .7; platz(k, (0, 0, 0), 2.75, 2.75, 0x9c9a68); dreh(k, [S2, S1, S2, S3, S1], [(1.15, 0), (1.14, .12), (.86, .14), (.84, .26), (.82, .28), (0, .28)], 12)
    k.add([(x, y, z) for x, y, z in ((-.5, .26, -.32), (.5, .26, -.32), (.5, .26, .32), (-.5, .26, .32), (-.36, 2.55, -.23), (.36, 2.72, -.23), (.36, 2.72, .23), (-.36, 2.55, .23), (-.2, 2.86, -.12), (.18, 2.96, -.12), (.18, 2.96, .12), (-.2, 2.86, .12))], [(8, 11, 10, 9), (3, 2, 6, 7), (1, 0, 4, 5), (2, 1, 5, 6), (0, 3, 7, 4), (7, 6, 10, 11), (5, 4, 8, 9), (6, 5, 9, 10), (4, 7, 11, 8)], 0x5d6a80, light=(0, 5, 6))
    for s in (1, -1):
        with k.at((0, 0, 0), 0 if s > 0 else PI, 1, 0):
            Zf = lambda y: .32 - (y - .26) * .039 + .012; B = lambda a, b, w=.065: k.beam(AQUA, (a[0], a[1], Zf(a[1])), (b[0], b[1], Zf(b[1])), w, .03, 0, m='g'); Lp = lambda P: [B(P[i], P[(i + 1) % len(P)]) for i in range(len(P))]
            Lp([(0, 2.4), (.15, 2.2), (0, 2.0), (-.15, 2.2)]); Lp([(math.sin(i / 6 * TAU) * .15, 1.6 + math.cos(i / 6 * TAU) * .15) for i in range(6)]); knauf(k, AQUA, (0, 1.6, Zf(1.6)), .05, 'g'); [(B((-.21, y), (-.07, y + .09)), B((-.07, y + .09), (.07, y)), B((.07, y), (.21, y + .09))) for y in (1.14, .96)]; Lp([(-.22, .68), (0, .83), (.22, .68), (0, .53)])
    for s in (1, -1): balken(k, (s * 1.0, .0, .35), (s * 1.0, 2.75, .35), .11, EICHE2); knauf(k, GOLD, (s * 1.0, 2.84, .35), .1); k.beam(EICHE2, (s * 1.0, 2.55, .35), (s * .58, 2.55, .35), .07, .07, 0); banner(k, (s * .78, 2.5, .36), .32, .95, hinten=True)
    for a in (.55, 2.4, 3.6, 5.6): klotz(k, k.pick((S1, S2)), (math.sin(a) * 1.2, -.02, math.cos(a) * 1.2), (.3, k.R(.16, .26), .24), a)
    [busch(k, (x, 0, z), .16) for x, z in ((-1.1, .75), (1.15, -.6))]; k.mark('spots', (0, .26, .8), 3.14)
# ====================================================================== Getragenes und Werkzeug (Griff im Ursprung, Blatt nach +z)
def c_food(k): k.cull = False; korb(k, (0, -.05, .11), .088, 0xd0a05c, (0xe0303a, 0xf0a52c, 0x8fbf3c))
def c_gold(k):
    k.cull = False; k.box(0x9a6a3c, (0, -.05, .11), (.2, .07, .17), b=.012); [k.box(EISEN, (x, -.052, .11), (.025, .076, .178), b=0) for x in (-.07, .07)]
    [brocken(k, c, (x, .035, z), (r, r, r), 7) for x, z, r, c in ((-.045, .09, .055, G1), (.05, .11, .05, G2), (0, .15, .045, G1), (.005, .07, .04, G3))]
def c_stone(k): k.cull = False; klotz(k, S1, (0, -.05, .11), (.19, .13, .16), .1, b=.18, schief=.06)
def c_wood(k): k.cull = False; [stamm(k, (0, y, z), l, .038, 0, c) for y, z, l, c in ((.0, .068, .36, 0x9a6a3c), (.0, .145, .34, 0x85592f), (.066, .107, .36, 0xa97a48))]; [k.box(ROPE, (x, -.004, .107), (.018, .152, .158), b=0) for x in (-.09, .09)]
def stiel(k, y0, y1, r=.014, c=0xa97a48): k.rod(c, (0, y0, 0), (0, y1, 0), r, 5)
def blatt(k, c, P, w, schneide=None):
    """Blatt aus (z, y), Dicke w entlang x; die Schneide (Punktnummern) läuft dünn aus"""
    n = len(P); A = sum(P[i][0] * P[(i + 1) % n][1] - P[(i + 1) % n][0] * P[i][1] for i in range(n)); q = (lambda i: .25 if schneide and i in schneide else 1)
    V = [(e * w / 2 * q(i), y, z) for e in (1, -1) for i, (z, y) in enumerate(P)]; f = tuple(range(n)); F = [tuple(reversed(f)), tuple(i + n for i in f)] + [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)]; F = F if A > 0 else [tuple(reversed(g)) for g in F]; faces(k, V, F, [tint(c, 1.06), tint(c, .92)] + [tint(c, 1.25) if schneide and (i in schneide or (i + 1) % n in schneide) else tint(c, .85) for i in range(n)])
def t_axe2(k): k.cull = False; stiel(k, -.07, .33); blatt(k, STAHL, [(-.035, .24), (-.03, .31), (.04, .31), (.145, .35), (.15, .2), (.04, .245)], .036, (3, 4))
def t_pick(k): k.cull = False; stiel(k, -.07, .33); k.beam(STAHL, (0, .315, -.01), (0, .27, .18), .034, .036, 0); k.beam(STAHL, (0, .315, .01), (0, .285, -.11), .034, .036, 0); k.box(EISEN, (0, .285, 0), (.045, .06, .05), b=0)
def t_basket(k): k.cull = False; korb(k, (0, -.1, .06), .085, 0xd0a05c, (0xe0303a, 0xd81f34)); k.tube(0xa87a44, [(-.085, -.01, .06), (-.05, .06, .06), (.05, .06, .06), (.085, -.01, .06)], .011, 4)
def t_hammer(k): k.cull = False; stiel(k, -.06, .22); klotz(k, EIS1, (0, .17, .01), (.05, .06, .13), b=.2, schief=0)
def t_hoe(k): k.cull = False; stiel(k, -.07, .41); k.beam(STAHL, (0, .39, -.01), (0, .385, .07), .03, .03, 0); blatt(k, STAHL, [(.06, .4), (.085, .4), (.14, .26), (.115, .26)], .11)
def t_knife(k): k.cull = False; stiel(k, -.06, .04, .016, LEDER if 'LEDER' in globals() else 0x7a4a2c); blatt(k, STAHL2 if 'STAHL2' in globals() else EIS2, [(-.018, .04), (.03, .04), (.034, .13), (0, .22), (-.018, .15)], .018, (1, 2, 3))
def t_sword(k): k.cull = False; stiel(k, -.06, .03, .017, 0x6a3c26); knauf(k, GOLD, (0, -.07, 0), .025); k.beam(GOLD, (0, .035, -.07), (0, .035, .09), .03, .032, 0); blatt(k, EIS2, [(-.026, .045), (.032, .045), (.03, .34), (.003, .44), (-.024, .34)], .02, (0, 1, 2, 3, 4))
def t_torch(k): k.cull = False; k.rod(EICHE2, (0, -.08, 0), (0, .27, .04), .018, 5); k.cyl(EISEN, (0, .25, .038), .036, .05, 6, 1.25); knauf(k, 0xffb03a, (0, .33, .05), .045, 'g'); k.cone(0xffe080, (0, .34, .052), .03, .07, 5, m='g'); k.mark('fire', (0, .38, .055))
def t_wisch(k): k.cull = False; k.rod(EICHE2, (0, -.16, 0), (0, .5, 0), .016, 5); dreh(k, [0xf1e6cc, 0xf1e6cc], [(.03, .45), (.048, .49), (.044, .57), (0, .6)], 7); k.cyl(EISEN, (0, .44, 0), .032, .025, 6)
def c_shot(k): [k.ball(0x4a505a, p, (.062,) * 3, 1) for p in ((-.06, .05, -.02), (.065, .05, -.02), (0, .05, .07), (0, .145, .01))]; fass(k, (.02, -.01, -.3), .58)
def c_stones(k): [k.ball(c, p, (r,) * 3, 1, .04) for p, r, c in (((0, .11, .13), .13, S1), ((.05, .11, -.1), .13, S2), ((.03, .3, .02), .125, S3), ((-.15, .08, -.02), .09, S2))]
def c_bolts(k):
    klotz(k, 0x9a6a3c, (0, .01, 0), (.24, .22, .32), b=.08, schief=0); [k.box(EISEN, (x, .008, 0), (.03, .23, .33), b=0) for x in (-.07, .07)]; faces(k, [(x * .09, .236, z * .13) for x, z in ((-1, 1), (1, 1), (1, -1), (-1, -1))], [(0, 1, 2, 3)], [rgb(0x2a1a12)])
    for x, z, t in ((-.05, -.07, .1), (.04, -.04, -.08), (-.02, .06, .05), (.055, .09, -.05)): k.rod(0xc99a5c, (x, .15, z), (x + t * .6, .48, z + t), .018, 4); [k.box(0xe04a34, (x + t * .6, .41, z + t), q, b=0) for q in ((.07, .11, .012), (.012, .11, .07))]
# ====================================================================== Geschosse (fliegen nach +z)
def feder(k, c, z, l, r): [k.box(c, (0, -r if q[1] > .02 else -.006, z), q, b=0) for q in ((r * 2, .012, l), (.012, r * 2, l))]
def p_arrow(k): k.cull = False; k.rod(0xc99a5c, (0, 0, -.17), (0, 0, .15), .009, 4); k.cone(EIS2, (0, 0, .12), .024, .08, 4, (PI / 2, 0, 0)); feder(k, 0xf4ead2, -.14, .08, .028)
def p_bolt(k): k.cull = False; k.rod(0xb07c46, (0, 0, -.33), (0, 0, .32), .024, 5); k.cone(EIS2, (0, 0, .28), .055, .17, 4, (PI / 2, 0, 0)); feder(k, 0xe04a34, -.24, .17, .068)
def p_fire(k): k.cull = False; k.rod(0x6a4a30, (0, 0, -.33), (0, 0, .0), .014, 4); k.ball(0xff8a1e, (0, 0, .02), (.07, .07, .09), 1, .1, m='g')
def p_stone(k): k.cull = False; brocken(k, S1, (0, -.03, 0), (.115, .125, .11), 8)
def p_ball(k): k.cull = False; k.ball(0x4a505a, (0, 0, 0), (.09,) * 3, 1)
def p_dart(k): k.cull = False; k.rod(0xc99a5c, (0, 0, -.09), (0, 0, .07), .007, 4); k.cone(EIS2, (0, 0, .05), .014, .06, 4, (PI / 2, 0, 0)); k.cone(0xe04a34, (0, 0, -.07), .02, .05, 5, (-PI / 2, 0, 0))
def p_bomb(k): k.cull = False; k.ball(0x454b56, (0, 0, 0), (.07,) * 3, 1); k.cyl(GOLD, (0, .06, 0), .025, .025, 6); k.rod(ROPE, (0, .08, 0), (.01, .125, 0), .01, 4); k.ball(0xffb03a, (.012, .145, 0), (.027,) * 3, 1, m='g')
# ====================================================================== Schätze, Lager, Wrack
def treasure(k):
    k.ao = .35; k.aos = .6; truhe(k, 1.08, .62, .44, .26, 22); muenzen(k, (.1, .012, .44), .26, 10); [edelstein(k, (x, .05, z), .05, c) for x, z, c in ((-.42, .42, 0x5aa8ff), (.5, .42, 0xff4a5a))]; dreh(k, [GOLD, GOLD, G3, GOLD], [(.07, 0), (.03, .03), (.03, .09), (.08, .13), (.085, .2), (.065, .2)], 8, 'v', p=(-.3, .0, .46))
def hoard(k): k.ao = .35; k.aos = .6; truhe(k, .84, .5, .36, .21, 13); muenzen(k, (.0, .012, .33), .15, 6)
def camp(k):
    """Söldnerlager: zwei Lederzelte, Feuer mit Kessel, Waffenständer, Fass und Kisten"""
    k.ao = .7; k.aos = .7; platz(k, (0, 0, 0), 2.95, 2.95, 0xb59d76); zelt(k, (-.74, .02, -.66), 1.15, 1.3, 1.15, .5, D_LEDER, True, 0xdcc79c); zelt(k, (.78, .02, -.76), 1.0, 1.15, 1.0, -.5, Deck('tuch', [0xa9543c, 0x96462f, 0xb7614a], 'v', .42), True, 0xdcc79c)
    feuer(k, .02, .42, .27, .02, False); k.mark('fire', (.02, .078, .42)); [k.beam(EICHE, (.02 + e * .36, 0, .42), (.02 + e * .3, .62, .42), .06, .06, 0) for e in (1, -1)]; k.beam(EICHE2, (-.36, .6, .42), (.4, .6, .42), .05, .05, 0); dreh(k, [EISEN, 0x4a505a, EISEN], [(.07, .3), (.13, .37), (.11, .47), (.125, .49), (0, .46)], 8, p=(.02, 0, .42))
    stamm(k, (-.66, .02, .62), .66, .1, 1.35); stamm(k, (.1, .02, 1.12), .74, .1, .1); waffenstaender(k, (1.0, .02, .5), -1.15, 'speer'); fass(k, (-1.18, .02, .2), .9); kiste(k, (-1.15, .02, 1.05), .34, .4); kiste(k, (.05, .02, -1.12), .3, .2)
def den(k):
    """Räuberlager: Palisade mit breitem Eingang, zwei geflickte Zelte, Feuer, Totenkopffahne; Mitte frei für die Truhe"""
    k.ao = .7; k.aos = .7; platz(k, (0, 0, 0), 4.0, 4.0, 0xa8926e); FL = Deck('tuch', [0x8a4636, 0xcdb78a, 0x6f7348, 0xb59a6a], 'v', .34)
    zelt(k, (-1.0, .01, -.98), 1.2, 1.3, 1.2, .76, FL, True, 0xc9b184); zelt(k, (1.06, .01, -1.0), 1.1, 1.2, 1.05, -.84, Deck('tuch', [0x9a7c50, 0x86683e, 0x7a3c30], 'v', .36), True, 0xc9b184)
    Wn = lambda a: (lambda c, d: (c * max(abs(c), abs(d)) ** -.75 * 1.86, d * max(abs(c), abs(d)) ** -.75 * 1.86))(math.cos(a), math.sin(a))
    for a0, a1, n in ((2.12, 3.02, 6), (3.42, 4.5, 8), (4.86, 5.98, 8), (6.28, 7.25, 6)):
        for i in range(n): x, z = Wn(a0 + (a1 - a0) * (i + .5) / n); spitz(k, (x, -.04, z), k.R(.8, 1.08), .11, k.R(-.05, .05), k.R(-.05, .05), n=6)
        P = [Wn(a0 + (a1 - a0) * t) for t in (.06, .94)]; k.beam(EICHE2, (P[0][0] * .95, .5, P[0][1] * .95), (P[1][0] * .95, .5, P[1][1] * .95), .07, .07, 0)
    feuer(k, -1.02, .98, .25, .03, False); k.mark('fire', (-1.02, .082, .98)); [k.beam(EICHE, (-1.02 + e * .36, 0, .98), (-1.02 + e * .32, .5, .98), .05, .05, 0) for e in (1, -1)]; k.beam(EICHE2, (-1.42, .48, .98), (-.62, .48, .98), .035, .035, 0); kugel(k, 0xa8542c, (-1.02, .48, .98), (.17, .09, .09), 7)
    fass(k, (1.3, .02, .95), 1.); fass(k, (1.58, .02, .62), .85); kiste(k, (1.0, .02, 1.3), .36, .5); stamm(k, (-.42, .02, 1.42), .62, .1, -.5)
    balken(k, (.05, 0, -1.45), (.05, 2.2, -1.45), .1, EICHE); knauf(k, BEIN1, (.05, 2.26, -1.45), .1)
    with k.part('cloth', (.4, 1.82, -1.45)):
        V = [(x, y + .05 * math.sin(x * 9), .05 * math.sin(x * 8 + 1)) for y in (.3, -.3) for x in (-.33, -.05, .22, .46)]; V[-1] = (.38, -.2, V[-1][2]); F = [(4 + i, 5 + i, 1 + i, i) for i in range(3)]; faces(k, V, F, [rgb(0x2c2830), rgb(0x3a3540), rgb(0x2c2830)]); faces(k, [(x, y, z - .01) for x, y, z in V], [tuple(reversed(f)) for f in F], [rgb(0x2c2830)] * 3)
        for s in (1, -1): kugel(k, BEIN1, (.0, .05, s * .03), (.12, .11, .03), 7); k.box(BEIN1, (.0, -.11, s * .03), (.12, .08, .03), b=0); [knauf(k, 0x1c1a20, (e * .045, .05, s * .058), .026) for e in (1, -1)]
def wreck(k):
    """Gestrandetes Wrack: halber Rumpf mit hellen Spanten auf einer Sandbank, gebrochener Mast mit Segelfetzen"""
    k.ao = .6; k.aos = .65; kugel(k, 0xe3cf9c, (-.1, -.06, .05), (1.25, .14, .95), 12); kugel(k, 0xd8c28c, (.55, -.05, -.35), (.55, .2, .38), 8); BR = (0x8a6444, 0x75543a, 0x9c7450)
    with k.at((-.05, .2, 0), -1.25 + PI / 2, 1, .0, .3):
        n = 6; S = [(-1.15, .44, .6, .0), (-.7, .5, .64, 0), (-.2, .52, .64, 0), (.3, .48, .66, .0), (.75, .34, .74, .04), (1.1, .06, .74, .14)]; R_ = lambda s, i: (s[0], s[3] + (s[2] - s[3]) * (abs(i - 3) / 3) ** 1.6, s[1] * math.copysign((abs(i - 3) / 3) ** .55, i - 3)) ; V = [R_(s, i) for s in S for i in range(7)]; fehlt = {(0, 0), (1, 0), (2, 5), (0, 5), (3, 0), (1, 5)}
        F = [(j * 7 + i, (j + 1) * 7 + i, (j + 1) * 7 + i + 1, j * 7 + i + 1) for j in range(5) for i in range(6) if (j, i) not in fehlt]; C = [tint(k.pick(BR), k.R(.92, 1.08)) for _ in F]; faces(k, V, [tuple(reversed(f)) for f in F], C); faces(k, [(x, y + .03, z * .94) for x, y, z in V], F, [tint(c, .72) for c in C])
        for s in S[:5]: P = [R_(s, i) for i in range(7)]; [k.beam(0xc79a62, (a[0], a[1] + .02, a[2] * .96), (b[0], b[1] + (.1 if i in (-1, 5) else .02), b[2] * .96), .08, .08, 0) for i, (a, b) in enumerate(zip(P, P[1:]))]
        k.beam(EICHE, (-1.2, -.05, 0), (.8, -.05, 0), .1, .1, 0); k.beam(EICHE, (.8, -.05, 0), (1.16, .8, 0), .1, .1, 0); balken(k, (.1, .05, 0), (.0, .84, .1), .13, 0xb98a54); [k.beam(0xe8cf9c, (0 + a, .8, .1 + b), (a * 2, .92, .1 + b * 2), .04, .04, 0) for a, b in ((.03, .02), (-.03, -.02))]
    V = [(.1, .62, .42), (.62, .5, .5), (.72, .06, .92), (.2, .04, 1.0), (-.1, .2, .8)]; faces(k, V, [(4, 3, 2, 1, 0)], [rgb(0xefe4c8)]); faces(k, [(x, y - .01, z) for x, y, z in V], [(0, 1, 2, 3, 4)], [rgb(0xd8cba8)])
    fass(k, (-.95, -.0, .55), .9); kiste(k, (.95, .02, .35), .3, .5); [k.box(k.pick(BR), (x, .05, z), (.62, .05, .15), (0, a, .05), b=0) for x, z, a in ((-.95, -.45, .5), (-.5, .82, -.3), (.95, -.5, 1.1))]
def bones(k):
    """Gerippe: großer Schädel, Rippenbogen, Helm und Schild"""
    k.ao = .2; k.aos = .6; platz(k, (0, 0, 0), .62, .6, 0xa8956f, n=9); kugel(k, BEIN1, (0, .07, .22), (.075, .07, .08), 7); k.box(BEIN2, (0, .012, .275), (.085, .045, .05), b=0); [knauf(k, 0x2a211c, (e * .03, .075, .288), .018) for e in (1, -1)]
    k.rod(BEIN2, (0, .035, .15), (0, .03, -.1), .017, 5); [k.tube(BEIN1, [(0, .04, z), (e * .075, .085, z), (e * .095, .01, z + .02)], .013, 4) for z in (.1, .04, -.02) for e in (1, -1)]; kugel(k, BEIN2, (0, .03, -.11), (.07, .035, .04), 6)
    for a, b in (((.05, .025, -.13), (.1, .025, -.28)), ((-.05, .025, -.13), (-.13, .025, -.25)), ((.1, .025, .12), (.22, .025, .02)), ((-.1, .025, .12), (-.2, .025, .17))): k.rod(BEIN1, a, b, .015, 5); knauf(k, BEIN2, b, .024)
    with k.at((.2, .0, .2), .5, 1, 0, -.35): dreh(k, [EIS1, EIS2, EIS1], [(.085, 0), (.085, .05), (.06, .1), (0, .13)], 8); k.box(GOLD, (0, .0, .08), (.17, .03, .02), b=0)
    with k.at((-.19, .035, -.05), .4, 1, -PI / 2 + .25): dreh(k, [0xa9432f, 0xa9432f, GOLD], [(.12, 0), (.1, .02), (.035, .03), (0, .05)], 9, r=(PI / 2, 0, 0))
# ====================================================================== Dorfschmuck
def well(k): k.ao = .8; k.aos = .65; brunnen(k, (0, 0, 0), D_HOLZ, .42)
def d_well(k): k.ao = .7; k.aos = .65; brunnen(k, (0, 0, 0), DT, .4)
def d_barrel(k): fass(k, (-.13, 0, -.05), .92); fass(k, (.17, 0, .12), .72)
def d_crates(k): kiste(k, (-.15, 0, -.03), .36, .1); kiste(k, (.2, 0, .1), .28, -.3); kiste(k, (-.13, .29, -.03), .25, .5)
def d_hay(k): heuballen(k, (-.14, 0, -.04), .1, 1.3); heuballen(k, (.22, 0, .26), 1.2, 1.15); heuballen(k, (-.08, .36, .0), -.2, 1.2)
def d_logs(k): holzstoss(k, (0, 0, 0), 4, .84, PI / 2 * 0, .115, 3); [k.beam(EICHE, (e * .5, 0, 0), (e * .5, .42, 0), .07, .07, 0) for e in (1, -1)]
def d_fence(k): zaun(k, (-.7, 0), (.7, 0), .56)
def d_bench(k): k.box(0xa9743f, (0, .22, .0), (.8, .07, .26), b=0); [klotz(k, EICHE, (e * .28, 0, 0), (.1, .23, .22), schief=0, b=.1) for e in (1, -1)]; k.box(0xb98248, (0, .38, -.15), (.8, .16, .05), (-.15, 0, 0), b=0); [k.beam(EICHE, (e * .3, .2, -.12), (e * .3, .56, -.18), .06, .05, 0) for e in (1, -1)]; rel(k, T, (.0, .4, -.125), .26, .1, .02, m='t', b=0)
def d_pots(k): amphore(k, (-.15, 0, 0), 1.0); amphore(k, (.17, 0, .08), .76, 0x8f9fae); amphore(k, (.3, .07, -.12), .6, 0xd98a4e, 1.2)
def d_rack(k): waffenstaender(k, (0, 0, 0), 0, 'speer'); wappen(k, (0, .36, .1), .15)
def d_anvil(k): k.st.append(k.st[-1] @ Matrix.Scale(1.25, 4)); amboss(k, (0, 0, 0)); k.st.pop()
def d_cart(k):                                                            # Deichsel nach +x wie bisher
    karren(k, (0, 0, 0), PI / 2, .82, 'tuch')
def d_sign(k):
    balken(k, (0, 0, 0), (0, 1.3, 0), .1, EICHE); steinkranz(k, 0, 0, .13, 5, .14)
    for y, a, c in ((1.0, .2, 0xc99a5c), (.74, -.35, 0xb98248)):
        with k.at((0, y, .0), a): s = 1 if a > 0 else -1; P = [(-s * .16, 0), (s * .33, 0), (s * .45, .095), (s * .33, .19), (-s * .16, .19)]; P = P if s > 0 else P[::-1]; koerper(k, [(x, y_, z) for z in (.09, .05) for x, y_ in P], [(0, 1, 2, 3, 4), (9, 8, 7, 6, 5)] + [(i, i + 5, (i + 1) % 5 + 5, (i + 1) % 5) for i in range(5)], c)
    knauf(k, GOLD, (0, 1.34, 0), .07)
def d_lamp(k):
    """Laterne auf Steinfuß: dicker Pfosten, großes Licht, kleines Dach in Spielerfarbe"""
    klotz(k, FELS2, (0, 0, 0), (.32, .24, .32), b=.15, schief=0); balken(k, (0, .2, 0), (0, 1.1, 0), .09, 0x3e434d); k.box(0x3e434d, (0, 1.08, 0), (.22, .05, .22), b=0); k.box(0xffc24a, (0, 1.13, 0), (.15, .2, .15), b=0, m='g'); [k.box(0x3e434d, (x * .09, 1.12, z * .09), (.03, .22, .03), b=0) for x in (1, -1) for z in (1, -1)]; k.cone(T, (0, 1.33, 0), .2, .14, 4, m='t', ph=PI / 4); knauf(k, GOLD, (0, 1.48, 0), .04); k.mark('fire', (0, 1.26, 0))
def d_brazier(k): klotz(k, FELS2, (0, 0, 0), (.36, .14, .36), b=.15, schief=0); dreh(k, [FELS, FELS2, 0x3e434d, GOLD, 0xff8a2a], [(.1, .12), (.08, .52), (.16, .58), (.27, .78), (.28, .83), (0, .8)], 8); [knauf(k, c, (math.sin(a) * .1, .85, math.cos(a) * .1), .08, 'g') for a, c in ((0, 0xffa03a), (2.1, 0xff7a24), (4.2, 0xffc050))]; k.mark('fire', (0, .86, 0))
def d_torch(k): [klotz(k, S2, (math.sin(a) * .09, 0, math.cos(a) * .09), (.13, .11, .11), a) for a in (.3, 2.4, 4.5)]; k.rod(EICHE2, (0, 0, 0), (.01, 1.3, 0), .045, 6); dreh(k, [0x3e434d, GOLD], [(.05, 1.22), (.1, 1.36), (.1, 1.4), (0, 1.38)], 7, p=(.012, 0, 0)); knauf(k, 0xffa03a, (.012, 1.43, 0), .08, 'g'); k.mark('fire', (.012, 1.47, 0))
def d_torchw(k): k.box(0x3e434d, (0, -.06, .015), (.11, .2, .03), b=0); k.beam(0x3e434d, (0, -.02, .02), (0, .1, .17), .04, .04, 0); k.rod(EICHE2, (0, -.14, .14), (0, .32, .205), .034, 6); dreh(k, [0x3e434d, GOLD], [(.04, .28), (.075, .38), (.075, .41), (0, .4)], 7, p=(0, 0, .21)); knauf(k, 0xffa03a, (0, .43, .215), .065, 'g'); k.mark('fire', (0, .48, .215))
def d_washing(k): waschleine(k, (0, 0, 0), 1.24, 0, .95, 3)
def d_flowers(k): beet(k, (0, 0, 0), .9, .5)
def d_stall(k): marktstand(k, (0, 0, -.05), 1.15, tief=.66)
def d_statue(k): statue(k, (0, 0, 0), 1.0, GOLD, S1); wappen(k, (0, .18, .22), .11)
def tuch_(k, x0, y0, L, H, stern=True):
    """Wehendes Tuch in Spielerfarbe mit Goldrand, von beiden Seiten"""
    n = 5; W = lambda u: math.sin(u * 5.2) * .06 * (.25 + u); q = lambda u, v: (x0 + L * u * (1 - .18 * (1 - abs(2 * v - 1)) * (u > .99)), y0 - H * v - .05 * u, W(u))
    for s in (1, -1):
        P = [(x, y, z + s * .006) for v in (0, .5, 1) for x, y, z in [q(i / n, v) for i in range(n + 1)]]; F = [(j * 6 + 6 + i, j * 6 + 7 + i, j * 6 + 1 + i, j * 6 + i) for j in range(2) for i in range(n)]; faces(k, P, F if s > 0 else [tuple(reversed(f)) for f in F], [tint(T, .92 + .1 * (i % 2)) for j in range(2) for i in range(n)], 't')
        P = [(x, y, z + s * .012) for a, b in ((.0, .1), (.9, 1.)) for v in (a, b) for x, y, z in [q(i / n * .97, v) for i in range(n + 1)]]; F = [(g + 6 + i, g + 7 + i, g + 1 + i, g + i) for g in (0, 12) for i in range(n)]; faces(k, P, F if s > 0 else [tuple(reversed(f)) for f in F], [rgb(GOLD)] * 10)
    if stern: x, y, z = q(.42, .5); [sternchen(k, (x, y, z + s * .02), H * .26, ry=0 if s > 0 else PI) for s in (1, -1)]
def d_flag(k):
    steinkranz(k, 0, 0, .09, 5, .12); k.rod(EICHE2, (0, 0, 0), (0, 2.04, 0), .04, 6, .8); knauf(k, GOLD, (0, 2.08, 0), .06)
    with k.part('cloth', (.33, 1.71, -.01)): tuch_(k, -.3, .28, .66, .5)
def d_rally(k):
    steinkranz(k, 0, 0, .2, 6, .22); k.rod(EICHE2, (0, 0, 0), (0, 2.12, 0), .05, 7, .8); knauf(k, GOLD, (0, 2.19, 0), .085); [k.cyl(GOLD, (0, y, 0), .058, .05, 7) for y in (.9, 2.03)]
    with k.part('cloth', CLOTH): x, y, _ = CLOTH; tuch_(k, .04 - 0, 0 - .0, 1.05, .74) 
CLOTH = (0, 1.98, 0)
# ====================================================================== Fallen (zeigen nach +z, Feld 1,5)
def streu(k, n, r, y=.02, s=.1): [flach_oben(k, k.pick(LAUBF), (math.sin(i * 2.4) * r * math.sqrt((i + .5) / n), y + .006 * (i % 3), math.cos(i * 2.4) * r * math.sqrt((i + .5) / n)), s * k.R(.8, 1.2), 5) for i in range(n)]
def spikes(k):
    k.ao = .45; k.aos = .5; k.box(ERDE, (0, -.05, -.1), (1.5, .16, .62), b=0); [spitz(k, (-.6 + i * .3, .02, -.24), k.R(1.05, 1.18), .085, .55, c=HOLZF[i % 3]) for i in range(5)]; [spitz(k, (-.45 + i * .3, .02, .04), k.R(.62, .74), .07, .7, c=HOLZF[(i + 1) % 3]) for i in range(4)]
    k.beam(EICHE, (-.75, .42, -.1), (.75, .42, -.1), .09, .09, 0); k.box(T, (0, .37, -.1), (.13, .13, .13), b=0, m='t')
def spikes_1(k):
    k.ao = .45; k.aos = .5; k.beam(EICHE, (-.75, .44, 0), (.75, .44, 0), .15, .15, 0); [k.box(EISEN, (x, .35, 0), (.07, .18, .18), b=0) for x in (-.6, .6)]; [k.box(T, (x, .35, 0), (.1, .18, .18), b=0, m='t') for x in (-.15, .15)]
    [spitz(k, (-.6 + i * .3, -.02, -.5), k.R(1.25, 1.34), .062, .86, c=HOLZF[i % 3], cs=EIS2, hs=.3) for i in range(5)]; [spitz(k, (-.45 + i * .3, -.02, .48), k.R(1.05, 1.15), .055, -.82, c=HOLZF[(i + 1) % 3], cs=EIS2, hs=.26) for i in range(4)]
def angel(k, x, z, s):
    R = Euler((k.R(-.15, .15), k.R(0, 6), k.R(-.15, .15))).to_matrix()
    for q in ((0, 1, 0), (.94, -.33, 0), (-.47, -.33, .82), (-.47, -.33, -.82)): a = R @ Vector(q); k.rod(k.pick((EIS1, EIS2, 0xb5bec7)), (x, .33 * s + .02, z), (x + a.x * s, .34 * s + .02 + a.y * s, z + a.z * s), .24 * s, 3, .05)
def caltrop(k): k.ao = .2; k.aos = .55; [angel(k, x, z, k.R(.17, .2)) for x, z in ((-.5, -.45), (.05, -.52), (.52, -.3), (-.2, -.1), (.3, .1), (-.55, .2), (.56, .5), (-.1, .42), (-.42, .58))]; [flach_oben(k, ERDE, (x, .012, z), .15, 6) for x, z in ((-.2, -.3), (.45, .3), (-.25, .3))]
def caltrop_1(k):
    k.ao = .25; k.aos = .55
    for x, z, r in ((-.34, -.42, .12), (.36, -.34, -.1), (-.3, .1, .06), (.34, .2, -.14), (-.1, .56, .1)):
        k.box(k.pick(HOLZF), (x, .0, z), (.68, .08, .2), (0, r, 0), b=0); [k.cone(EIS2, (x + math.cos(r) * e, .07, z - math.sin(r) * e), .038, k.R(.2, .25), 4, (.2, 0, 0)) for e in (-.24, -.08, .08, .24)]
def grube(k, c=ERDE):
    n = 10; A = [-i / n * TAU for i in range(n)]; P = [(f, y) for f, y in ((.72, .0), (.66, .09), (.56, .08))]; r = [k.R(.94, 1.02) for _ in A]; V = [(math.cos(a) * f * q, y, math.sin(a) * f * q) for f, y in P for a, q in zip(A, r)]
    faces(k, V, [(j * n + i, j * n + (i + 1) % n, j * n + n + (i + 1) % n, j * n + n + i) for j in range(2) for i in range(n)], [tint(c, k.R(.94, 1.06) * (1. if j == 0 else 1.15)) for j in range(2) for i in range(n)]); return A
def pit(k):
    k.ao = .25; k.aos = .7; grube(k); flach_oben(k, ERDE2, (0, .05, 0), .6, 10)
    for i in range(6): a = (i % 2) * PI / 2 + .3; o = -.3 + (i // 2) * .3; x, z = math.cos(a), math.sin(a); L = .6 * math.sqrt(1 - (o / .66) ** 2); k.beam(k.pick(HOLZF), (-x * L - z * o, .09 + .03 * (i % 2), -z * L + x * o), (x * L - z * o, .09 + .03 * (i % 2), z * L + x * o), .045, .035, 0)
    streu(k, 20, .55, .135, .12); [grasbueschel(k, (x, .04, z), 1.1) for x, z in ((-.5, .4), (.55, -.3), (.1, .6))]
def pit_open(k):
    k.ao = 0; A = grube(k); n = 10; V = [(math.cos(a) * f, y, math.sin(a) * f) for f, y in ((.57, .075), (.5, .04), (.36, .03)) for a in A]; faces(k, V + [(0, .025, 0)], [(j * n + i, j * n + (i + 1) % n, j * n + n + (i + 1) % n, j * n + n + i) for j in range(2) for i in range(n)] + [(20 + i, 20 + (i + 1) % n, 30) for i in range(n)], [rgb(0x4a3422)] * n + [rgb(0x2a1c12)] * n + [rgb(0x120c08)] * n)
    [spitz(k, (x, .02, z), h, .055, c=0x6a4a2c, cs=0xe8c88c) for x, z, h in ((-.24, -.14, .22), (.05, -.26, .2), (.28, -.04, .23), (-.04, .04, .26), (.16, .22, .21), (-.24, .2, .2))]; [k.beam(k.pick(HOLZF), (math.sin(a) * .66, .1, math.cos(a) * .66), (math.sin(a + b) * .32, .06, math.cos(a + b) * .32), .045, .035, 0) for a, b in ((.3, .2), (1.6, -.25), (3.3, -.2), (4.8, .25))]; [flach_oben(k, k.pick(LAUBF), (math.sin(a) * .62, .1, math.cos(a) * .62), .09, 5) for a in (.9, 2.4, 4.1, 5.5)]
def pit_1(k): pit(k); [spitz(k, (math.sin(a) * .64, -.02, math.cos(a) * .64), .34, .05, .45 * math.cos(a), -.45 * math.sin(a), c=EICHE2) for a in [i * TAU / 7 + .3 for i in range(7)]]
def pit_2(k): pit(k); [flach_oben(k, PECH, (x, .165, z), r, 8) for x, z, r in ((-.18, .1, .2), (.24, -.16, .17), (-.26, -.3, .12))]; fass(k, (.52, 0, .46), .68, EICHE); flach_oben(k, PECH, (.52, .275, .46), .085, 7)
def stolper(k, z=.68, w=.62): [k.beam(EICHE2, (e * w, 0, z), (e * w, .25, z), .055, .055, 0) for e in (1, -1)]; k.beam(0xf0e4c8, (-w, .15, z), (w, .15, z), .016, .016, 0)
def bolzenfalle(rows):
    def f(k):
        k.ao = .4; k.aos = .6; h = .17 * rows; y = .1; [k.beam(EICHE, (e * .38, 0, z), (e * .38, y + .04, z), .1, .1, 0) for e in (1, -1) for z in (-.38, .02)]; klotz(k, 0x9a6a3c, (0, y, -.18), (.84, h + .06, .56), schief=0, b=.06); [k.box(EISEN, (x, y - .005, -.18), (.06, h + .075, .58), b=0) for x in (-.33, .33)]; rel(k, 0x2a1a12, (0, y + .03, .1), .54, h, .01)
        [(k.rod(0xc99a5c, (-.19 + i * .127, y + .11 + j * .17, .05), (-.19 + i * .127, y + .11 + j * .17, .3), .018, 4), k.cone(EIS2, (-.19 + i * .127, y + .11 + j * .17, .28), .036, .12, 4, (PI / 2, 0, 0))) for i in range(4) for j in range(rows)]
        Y = y + h + .09; P = [(-.56, Y, -.2), (-.32, Y, .06), (0, Y + .01, .13), (.32, Y, .06), (.56, Y, -.2)]; [k.beam(EICHE2, a, b, .07, .06, 0) for a, b in zip(P, P[1:])]; [k.beam(0xf0e4c8, P[i], (0, Y, -.36), .018, .018, 0) for i in (0, 4)]; rel(k, T, (0, y + h * .5 - .04 + .0, -.462), .2, .12, .02, PI, m='t', b=0); k.box(T, (0, Y - .04, -.3), (.16, .07, .16), b=0, m='t'); stolper(k); [flach_oben(k, k.pick(LAUBF), (math.sin(a) * .6, .015, math.cos(a) * .6), .1, 5) for a in (1.2, 2.2, 3.6, 4.6, 5.3)]
    return f
def sprengfalle(n):
    def f(k):
        k.ao = .3; k.aos = .6; kugel(k, ERDE, (0, -.05, -.05), (.64, .14, .58), 9); P = ((-.2, -.16, .78), (.2, -.12, .72), (0, .2, .66), (.02, -.14, .6))[:2 + n]
        for i, (x, z, s) in enumerate(P): y = .3 if i == 3 else .03; fass(k, (x, y, z), s, 0xa9432f); flach_oben(k, 0x2a211c, (x, y + .385 * s, z), .06, 6)
        k.tube(0xf0e4c8, [(0, .32, .1), (.25, .1, .3), (.42, .04, .2), (.6, .04, .42)], .022, 4); k.box(T, (-.44, .02, .34), (.16, .17, .05), (0, .4, 0), b=0, m='t'); k.beam(EICHE2, (-.44, 0, .31), (-.44, .1, .31), .04, .04, 0); [klotz(k, k.pick((S1, S2)), (math.sin(a) * .58, -.01, math.cos(a) * .5), (.17, .12, .14), a) for a in ((2.2, 3.4, 4.6, 5.4) if n > 1 else (2.4, 4.4))]; n > 1 and [k.cone(EIS2, (math.sin(a) * .5, .04, -.05 + math.cos(a) * .44), .035, .2, 4, (math.cos(a) * .5, 0, -math.sin(a) * .5)) for a in [i * TAU / 7 for i in range(7)]]
    return f
def stammfalle(n):
    def f(k):
        k.ao = .5; k.aos = .6; [balken(k, (e * .6, 0, .32), (e * .6, .72, .32), .12, EICHE) for e in (1, -1)]; [k.beam(EICHE2, (e * .6, .5, .32), (e * .6, .0, .66), .08, .08, 0) for e in (1, -1)]; [k.beam(EICHE, (e * .5, .03, .3), (e * .5, .22, -.66), .1, .1, 0) for e in (1, -1)]
        for x, y, z in ((0, .1, .14), (0, .15, -.18), (0, .2, -.5), (0, .42, -.02), (0, .47, -.34))[:5]: stamm(k, (x, y, z), 1.38, .165, 0); n > 1 and [k.cone(EIS2, (-.48 + i * .32, y + .31, z), .045, .17, 4) for i in range(4)]
        k.beam(ROPE, (-.6, .6, .26), (.6, .6, .26), .035, .035, 0); rel(k, T, (.0, .52, .28), .22, .17, .02, m='t', b=0); stolper(k, .8, .5)
    return f
def log_roll(k): k.cull = False; stamm(k, (0, -.17, 0), 1.38, .17, 0, HOLZF[0]); [k.cyl(EISEN, (x - .03, 0, 0), .178, .06, 7, 1, (0, 0, -PI / 2)) for x in (-.45, .45)]
def kettle(k):
    k.ao = .35; k.aos = .6; [k.beam(EICHE, (e * .33, 0, z * .22), (e * .33, .72, 0), .07, .07, 0) for e in (1, -1) for z in (1, -1)]; k.beam(EICHE2, (-.4, .7, 0), (.4, .7, 0), .07, .07, 0); dreh(k, [0x3a3f49, 0x4a505c, 0x3a3f49, 0x5d6470, PECH], [(.08, .26), (.21, .38), (.22, .5), (.19, .58), (.23, .61), (0, .58)], 9); [k.beam(EISEN, (e * .18, .58, 0), (e * .1, .7, 0), .03, .03, 0) for e in (1, -1)]
    feuer(k, 0, 0, .22, .01, False, 6); k.mark('smoke', (0, .66, 0)); k.mark('fire', (0, .13, 0))
# ====================================================================== Hofgerät
def d_campfire(k): k.ao = .25; k.aos = .65; platz(k, (0, 0, 0), 1.4, 1.4, 0xb09873, n=10); feuer(k, 0, 0, .25, .015, False, 8); k.mark('fire', (0, .08, 0)); [stamm(k, (math.sin(a) * .56, .0, math.cos(a) * .56), .52, .08, a) for a in (.4, 2.5, 4.6)]
def t_hoop(k): k.cull = False; dreh(k, [0xb98248, 0xd0a064, 0xb98248, 0x9a6a3c], [(.125, -.014), (.15, -.014), (.15, .014), (.125, .014), (.125, -.014)], 14, p=(0, .14, 0), r=(0, 0, PI / 2))
def t_hstick(k): k.cull = False; k.rod(0xa97a48, (0, 0, 0), (0, .25, .0), .012, 4); k.beam(0xa97a48, (0, .25, 0), (0, .262, .025), .018, .018, 0)
def t_kball(k): k.cull = False; V = [0xd8402e, 0xf4ead2]; n = 8; dreh(k, [V[0], V[1], V[0]], [(0, 0), (.04, .015), (.052, .045), (.04, .077), (0, .092)], n)
def bett(art):
    def f(k):
        k.ao = .12; k.aos = .75; klotz(k, 0xa9743f, (0, 0, 0), (1.16, .075, .52), schief=0, b=.14, boden=False); flach_oben_r(k, 0x5a3c26, .078, 1.04, .4)
        for z in (-.1, .1): k.box(0x6b4930, (0, .06, z), (1.02, .035, .13), b=0)
        for i in range(5):
            x = -.42 + i * .21
            if art == 0: [knauf(k, c, (x, y, -.1), r) for y, r, c in ((.115, .062, 0x6fa33e), (.15, .042, 0xa6cc62))]; k.cone(0xf08a2c, (x, .09, .1), .03, .05, 5); [k.cone(0x6fa33e, (x + e * .012, .115, .1), .02, .09, 3, (0, 0, -e * .4)) for e in (1, -1)]
            else: [k.cone(k.pick((0x6fa33e, 0x86b84c)), (x + e * .025, .085, -.1), .022, .11, 3, (0, 0, -e * .35)) for e in (1, -1)]; knauf(k, (0xe2483a, 0xffd04a, 0xf3ead2, 0xc85ab0, 0xf08a2c)[i], (x, .19, -.1), .042); knauf(k, 0xf08a2c, (x, .115, .1), .052); k.cone(0x6fa33e, (x, .15, .1), .02, .04, 3)
    return f
def d_bank(k): klotz(k, 0xb98248, (0, .135, 0), (.68, .055, .18), schief=0, b=.16); [klotz(k, EICHE, (e * .24, 0, 0), (.075, .14, .14), schief=0, b=.12, boden=False) for e in (1, -1)]
def d_herd(k):
    k.ao = .15; flach_oben(k, 0x2e2622, (0, .008, 0), .17, 9); steinkranz(k, 0, 0, .185, 8, .1); [k.rod(EICHE, (math.sin(a) * .13, .02, math.cos(a) * .13), (0, .08, 0), .022, 5) for a in (.2, 2.3, 4.4)]; [knauf(k, 0xff8a2c, (math.sin(a) * .06, .04, math.cos(a) * .06), .028, 'g') for a in (1.2, 3.3, 5.4)]
    [k.rod(EICHE2, (math.sin(a) * .23, 0, math.cos(a) * .23), (math.sin(a + PI) * .03, .5, math.cos(a + PI) * .03), .019, 5) for a in (.5, 2.6, 4.7)]; k.rod(EISEN, (0, .46, 0), (0, .27, 0), .008, 3); dreh(k, [0x3a3f49, 0x4a505c, 0x5d6470, 0xc27a3a], [(.05, .15), (.09, .2), (.082, .25), (.095, .265), (0, .255)], 9); k.mark('fire', (0, .05, 0)); k.mark('smoke', (0, .3, 0))
def d_klotz(k): k.ao = .12; dreh(k, [0x85592f, 0x85592f, SCHNITT, 0xc99a5c, SCHNITT], [(.14, 0), (.12, .05), (.12, .172), (.1, .18), (.05, .181), (0, .18)], 9); [k.box(k.pick((SCHNITT, 0xb98248)), (x, 0, z), (.1, .05, .055), (0, a, 0), b=0) for x, z, a in ((-.17, .1, .4), (.18, .06, 1.2), (.1, -.17, 2.), (-.15, -.13, 1.))]
def d_stapel(k): k.ao = .12; holzstoss(k, (0, 0, 0), 6, .17, 0, .043, 4); [k.box(EICHE, (e * .275, 0, 0), (.035, .32, .07), b=0) for e in (1, -1)]
def d_leine(k): [(k.beam(EICHE2, (e * .65, 0, 0), (e * .65, .76, 0), .055, .055, 0), k.beam(EICHE2, (e * .65, .7, -.07), (e * .65, .7, .07), .035, .035, 0)) for e in (1, -1)]; k.tube(0xe8d9b4, [(-.65, .73, 0), (-.3, .715, 0), (.3, .715, 0), (.65, .73, 0)], .008, 3)
def d_tuer(k): [k.box(k.pick((0xa9743f, 0x9a6a3c)), (.125 + i * .25, 0, 0), (.245, 1, .034), b=0) for i in range(4)]; [k.box(EISEN, (.47, y, .024), (.9, .09, .018), b=0) for y in (.17, .74)]; knauf(k, GOLD, (.84, .5, .035), .045)
def d_laden(k): k.box(T, (.5, 0, 0), (1, 1, .022), b=0, m='t'); [k.box(0xb98248, (.5, y, .014), (.98, .11, .016), b=0) for y in (.1, .79)]
# ====================================================================== Eroberbare Orte (4,2 × 4,2, Front nach +z)
def grund(k, c): platz(k, (0, -.01, 0), 4.3, 4.24, c, n=16)
def mast_(k, x, z, h=2.3, w=.62, l=.44): balken(k, (x, 0, z), (x, h, z), .1, EICHE2); knauf(k, GOLD, (x, h + .05, z), .075); wimpel(k, (x + .04, h - l / 2 - .05, z), w, l)
def gleis(k, z0, z1, x=0.): [k.box(EICHE, (x, .0, z0 + (z1 - z0) * i / 7), (.66, .05, .13), b=0) for i in range(8)]; [k.box(EIS1, (x + e * .2, .05, (z0 + z1) / 2), (.05, .05, z1 - z0), b=0) for e in (1, -1)]
def pmine(k):
    """Goldstollen: großer Fels mit Goldadern, schwere Türstöcke, Lore voller Gold auf dem Gleis"""
    k.ao = .9; k.aos = .62; grund(k, 0xb59d78)
    for x, z, w, h, d in ((-1.3, -1.25, 1.5, 2.1, 1.4), (1.3, -1.25, 1.5, 1.75, 1.4), (0, -1.45, 1.6, 2.95, 1.2), (-1.62, -.3, .8, .95, .8), (1.62, -.3, .8, .8, .8)): felswand(k, (x, -.05, z), (w, h, d), (0x8d8a88, 0x7b797b, 0xa3a09c), 4)
    k.box(0x1a120e, (0, 0, -.62), (1.0, 1.15, .6), b=0)
    for z in (-.26, .08): [balken(k, (e * .58, 0, z), (e * .5, 1.18, z), .17, EICHE2) for e in (1, -1)]; balken(k, (-.8, 1.24, z), (.8, 1.24, z), .18, 0xa9743f)
    [k.box(k.pick(HOLZF), (-.6 + i * .3, 1.34, -.09), (.28, .06, .6), b=0) for i in range(5)]; wappen(k, (0, 1.25, .19), .2); [(laterne(k, (e * .72, 1.12, .0), 0), k.mark('fire', (.74 if e > 0 else -.7, 1.01, .12))) for e in (-1, 1)]
    for x, y, z, r in ((-1.15, .75, -.55, .2), (1.2, .7, -.55, .19), (-1.55, 1.55, -.72, .18), (1.05, 1.5, -.72, .17), (.32, 2.1, -.9, .19), (-.35, 1.85, -.86, .15), (1.65, .6, .08, .13)): brocken(k, G1, (x, y, z), (r, r * 1.05, r), 9); spalte(k, G3, (x + r * .5, y + r * .2, z + r * .4), r * 1.3, r * .4, .5, -.4)
    gleis(k, -.3, 1.95); klotz(k, 0x8a5a32, (0, .24, 1.05), (.62, .36, .8), schief=0, b=.07); [k.box(EISEN, (0, .26, 1.05 + e * .26), (.65, .36, .07), b=0) for e in (1, -1)]; [dreh(k, EISEN, [(0, -.03), (.13, -.03), (.13, .03), (0, .035)], 8, p=(e * .24, .18, 1.05 + s * .24), r=(0, 0, PI / 2)) for e in (1, -1) for s in (1, -1)]
    [brocken(k, c, (x, .62, 1.05 + z), (r, r, r), 8) for x, z, r, c in ((-.13, -.18, .17, G1), (.14, -.05, .18, G2), (-.08, .18, .17, G1), (.13, .25, .12, G3))]
    brunnenwinde(k, (-1.35, 0, .85)); [klotz(k, k.pick((0x8d8a88, 0xa3a09c)), (x, -.02, z), (s, s * .7, s * .8), x * 3) for x, z, s in ((1.3, .75, .4), (1.65, 1.1, .3), (1.15, 1.25, .26), (-1.8, 1.6, .28))]; [brocken(k, G1, (x, .02, z), (r,) * 3, 8) for x, z, r in ((1.42, 1.0, .13), (.95, 1.0, .1))]; mast_(k, 1.75, 1.65); amph = fass(k, (-1.75, 0, .2), 1.)
def brunnenwinde(k, p):
    """Haspel über einem Schacht"""
    with k.at(p, .5): steinkranz(k, 0, 0, .36, 8, .26); flach_oben(k, 0x1a120e, (0, .06, 0), .3, 8); [balken(k, (e * .48, 0, 0), (e * .48, .95, 0), .1, EICHE) for e in (1, -1)]; k.cyl(0xb98248, (-.5, .86, 0), .09, 1.0, 7, 1, (0, 0, -PI / 2)); k.beam(ROPE, (0, .8, .08), (0, .3, .08), .035, .035, 0); korb(k, (0, .18, .08), .12, ware=None)
def pquarry(k):
    """Steinbruch: helle Abbaustufen aus großen Blöcken, fertige Quader, Kran mit Block"""
    k.ao = .9; k.aos = .62; grund(k, 0xc2b590)
    for j, (z, d, h, x0, x1) in enumerate(((-1.68, .8, 2.3, -2.05, 1.2), (-1.0, .7, 1.45, -2.05, .7), (-.36, .62, .75, -2.05, .1))):
        n = round((x1 - x0) / .62)
        for i in range(n):
            x, w = x0 + (x1 - x0) * (i + .5) / n, (x1 - x0) / n; y = -.03; hh = h * (1. - .28 * ((i * 7 + j * 3) % 4 == 3)); m = max(1, round(hh / .7))
            for q in range(m): klotz(k, mix(S1, k.pick((S2, S3, 0xd6cfc0)), k.R(0, .9)), (x + k.R(-.02, .02), y, z + k.R(-.05, .05)), (w * .985, hh / m, d), 0, b=.1, schief=.04, boden=False); y += hh / m
    [busch(k, (x, y, z), .2) for x, y, z in ((-1.7, 2.24, -1.75), (.75, 2.24, -1.7))]; kran(k, (1.35, 0, -.55), -.35, 2.45, 1.45, None); klotz(k, S3, (.87, .72, .78), (.5, .38, .42), -.35, schief=0); [k.beam(ROPE, (.87 + e * .2, 1.08, .78), (.87, 1.35, .78), .025, .025, 0) for e in (1, -1)]
    for x, y, z, a in ((-1.45, 0, .7, .0), (-.9, 0, .72, .03), (-1.18, .38, .7, -.04), (-1.5, 0, 1.3, .1)): klotz(k, k.pick((S1, S3, 0xd6cfc0)), (x, y, z), (.52, .38, .44), a, schief=.02, b=.1)
    with k.at((.1, 0, 1.45), .2): [stamm(k, (0, 0, z), 1.0, .07, 0) for z in (-.2, .2)]; klotz(k, S1, (0, .14, 0), (.62, .42, .5), schief=.02, b=.1); k.beam(EICHE2, (.2, .05, .3), (.42, .6, .36), .05, .05, 0); k.box(EIS1, (.42, .58, .36), (.22, .09, .1), (0, 0, -.4), b=0)
    mast_(k, 1.75, 1.65); [klotz(k, k.pick((S1, S2)), (x, -.01, z), (s, s * .7, s * .8), x * 4) for x, z, s in ((1.5, .9, .26), (.9, 1.75, .2), (-.5, 1.75, .22), (.5, .3, .22))]
def pmerc(k):
    """Söldnerhof: Palisade, rundes Hauptzelt in Spielerfarbe, zwei Lederzelte, Feuer, Waffen und Strohmann"""
    k.ao = .9; k.aos = .65; grund(k, 0xb8a07a)
    for i in range(23): a = PI - 2.25 + i * 4.5 / 22; x, z = math.sin(a) * 1.96, math.cos(a) * 1.96; spitz(k, (x, -.04, z), k.R(.9, 1.1), .125, c=HOLZF[i % 3], n=6)
    P = [(math.sin(a) * 1.82, .58, math.cos(a) * 1.82) for a in [PI - 2.2 + i * .55 for i in range(9)]]; [k.beam(EICHE, a, b, .08, .08, 0) for a, b in zip(P, P[1:])]
    rundzelt(k, (0, 0, -1.0), .74, .8, 1.5) if True else None; zelt(k, (-1.12, .01, -.15), 1.1, 1.25, 1.1, .9, D_LEDER, True, 0xdcc79c); zelt(k, (1.14, .01, -.15), 1.1, 1.25, 1.1, -.9, D_LEDER, True, 0xdcc79c)
    feuer(k, 0, .42, .3, .02, False); k.mark('fire', (0, .085, .42)); [k.beam(EICHE, (e * .42, 0, .42), (e * .36, .66, .42), .07, .07, 0) for e in (1, -1)]; k.beam(EICHE2, (-.46, .64, .42), (.46, .64, .42), .055, .055, 0); dreh(k, [EISEN, 0x4a505a, EISEN], [(.08, .32), (.15, .4), (.13, .52), (.145, .54), (0, .5)], 9, p=(0, 0, .42))
    stamm(k, (-.05, .0, 1.15), .9, .11, .06); waffenstaender(k, (-1.35, 0, 1.25), .35, 'speer'); strohmann(k, (1.35, 0, 1.2), -.3); fass(k, (.75, 0, 1.55), .95); kiste(k, (-.72, 0, 1.6), .34, .3); wappen(k, (-1.95, 1.1, .78), .2, -.6); wappen(k, (1.95, 1.1, .78), .2, .6)
def pspring(k):
    """Heilige Quelle: rundes Steinbecken mit leuchtendem Wasser, Felsen mit Wasserfall, Säulen mit Tüchern"""
    k.ao = .9; k.aos = .65; grund(k, 0x8fae58); dreh(k, [0xd6cfc0, 0xe6e0d2], [(1.72, .0), (1.7, .05), (0, .052)], 18, p=(0, 0, .15))
    n = 14; [klotz(k, (S3, 0xe9e2d2)[i % 2], (math.sin(a) * 1.16, .02, .15 + math.cos(a) * 1.16), (.5, .3, .26), a, b=.15, schief=.02, boden=False) for i, a in enumerate([i / n * TAU for i in range(n)])]; flach_oben(k, 0x35a5bd, (0, .2, .15), 1.08, 18); [ring_(k, r, .05, .206, 18, c, 0, .15) for r, c in ((.86, 0x9df2f2), (.5, 0xb8fafa))]; dreh(k, 0x7fe6ea, [(.34, .208), (0, .212)], 12, 'g', p=(0, 0, .15))
    for x, z, w, h, d in ((-.75, -1.45, 1.0, 1.5, .9), (.78, -1.45, 1.0, 1.75, .9), (0, -1.6, 1.0, 2.45, .8), (-1.5, -1.3, .7, .65, .7), (1.5, -1.3, .7, .75, .7)): felswand(k, (x, -.04, z), (w, h, d), (0x9aa39c, 0x868f8a, 0xb4bab0), 4)
    W_ = [(1.95, -1.24, .2), (1.88, -1.02, .22), (1.05, -.94, .27), (.24, -.86, .32)]
    for i in range(3): a, b = W_[i], W_[i + 1]; [faces(k, [(u * a[2], a[0], a[1]), (v * a[2], a[0], a[1]), (v * b[2], b[0], b[1]), (u * b[2], b[0], b[1])], [(0, 3, 2, 1)], [rgb(c)], m) for u, v, c, m in ((-1, -.35, 0x6fd6e4, 'v'), (-.35, .3, 0xc8f8fa, 'g'), (.3, 1, 0x58c4d8, 'v'))]
    [knauf(k, 0xf2ffff, (math.sin(a) * .3, .23, -.82 + math.cos(a) * .1), .075) for a in (.2, 1.3, -1.1, 1.9, -1.8)]
    for e in (1, -1):
        for x, z in ((1.6, .95), (1.72, -.35)): saeule(k, (e * x, 0, z), 2.0, .14, 'ionisch', 0xf0eadc)
        k.beam(0xf0eadc, (e * 1.6, 2.07, 1.1), (e * 1.72, 2.07, -.5), .2, .14, 0); banner(k, (e * 1.52, 1.99, .3), .46, .95, -e * PI / 2, True)
    [busch(k, (x, 0, z), s) for x, z, s in ((-1.25, 1.65, .26), (1.3, 1.65, .24), (-1.95, .3, .2), (1.95, .35, .2))]; [knauf(k, k.pick((0xffffff, 0xffb0d0, 0xffe07a)), (x + k.R(-.2, .2), .24, z + k.R(-.1, .1)), .055) for x, z in ((-1.25, 1.75), (-1.1, 1.72), (1.3, 1.75), (1.2, 1.78), (1.4, 1.8))]
def pwatch(k):
    """Alter Wachturm: runder Steinturm mit ausgebrochener Krone, hölzerner Ausguck mit Dach, Leiter und Feuerkorb"""
    k.ao = .95; k.aos = .62; grund(k, 0xa3a268); R = 10; ZZ = -.15
    for a, s in ((.9, .7), (2.3, .8), (4.0, .75), (5.4, .65)): klotz(k, k.pick((FELS, FELS3)), (math.sin(a) * 1.15, -.04, ZZ + math.cos(a) * 1.1), (s, s * .45, s * .8), a, b=.18)
    dreh(k, [FELS3, FELS], [(1.06, 0), (1.0, .36), (.9, .4), (0, .4)], 12, p=(0, 0, ZZ))
    for y in range(7):
        r = .9 - y * .02
        for i in range(R):
            a = (i + .5 * (y % 2)) / R * TAU
            if y > 5 and math.cos(a - 2.3) > .1: continue
            if y < 3 and abs(math.sin(a) * r) < .28 and math.cos(a) > 0: continue
            klotz(k, mix(FELS, k.pick((FELS2, FELS3, 0xcfc4b0)), k.R(0, .9)), (math.sin(a) * r, .38 + y * .34, ZZ + math.cos(a) * r), (TAU * r / R * 1.02, .335, .3), a, b=.1, schief=.04, boden=False)
    k.cyl(0x4a4038, (0, .38, ZZ), .74, 2.1, 10, .95); tuer(k, (0, .36, ZZ + .88), .5, .95) if 'tuer' in globals() else None; treppe(k, (0, 0, ZZ + 1.3), .7, 2, .22, .18) if False else [k.box(FELS2, (0, 0, ZZ + 1.0 + i * .22), (.8, .36 - i * .14, .24), b=.02) for i in range(2)]
    Y = 2.72; [k.beam(EICHE, (math.sin(a) * .5, Y - .6, ZZ + math.cos(a) * .5), (math.sin(a) * 1.06, Y, ZZ + math.cos(a) * 1.06), .11, .11, 0) for a in [PI / 4 + i * PI / 2 for i in range(4)]]; [k.box(k.pick(HOLZF), (-.84 + i * .28, Y, ZZ), (.27, .09, 1.96), b=0) for i in range(7)]; [balken(k, (x * .84, Y + .05, ZZ + z * .84), (x * .84, Y + 1.15, ZZ + z * .84), .13, EICHE2) for x in (1, -1) for z in (1, -1)]
    for e in (1, -1): [k.beam(EICHE2, (-.9, Y + h, ZZ + e * .88), (.9, Y + h, ZZ + e * .88), .08, .08, 0) for h in (.3, .5)]; [k.beam(EICHE2, (e * .88, Y + h, ZZ - .9), (e * .88, Y + h, ZZ + .9), .08, .08, 0) for h in (.3, .5)]
    spitzdach(k, (0, Y + 1.15, ZZ), 2.2, .95) if False else dachpyr(k, (0, Y + 1.12, ZZ), 1.24, .98); [wappen(k, (x, Y + .4, ZZ + .94), .17) for x in (-.5, .5)]
    with k.at((-.45, Y + .07, .3 - .0)): dreh(k, [EISEN, 0x4a505a, 0xff8a2a], [(.08, 0), (.16, .12), (.17, .16), (0, .14)], 7); [knauf(k, 0xffa03a, (math.sin(a) * .06, .17, math.cos(a) * .06), .06, 'g') for a in (0, 2, 4)]
    k.mark('fire', (-.45, 2.78 + .16, .3)); [k.beam(0xb98248, (1.2 + e * .17, .0, .5), (.92 + e * .0, Y + .1, .1 + e * .17), .07, .07, 0) for e in (1, -1)]; [k.beam(0xc99a5c, (1.2 - .28 * t + .17 * (1 - t), Y * t, .5 - .4 * t + .17 * t), (1.2 - .28 * t - .17 * (1 - t), Y * t, .5 - .4 * t - .17 * t), .05, .05, 0) for t in [(i + .7) / 8 for i in range(8)]]
    fass(k, (-1.4, 0, .9), 1.); kiste(k, (-1.55, 0, 1.4), .36, .3); holzstoss(k, (1.5, 0, 1.3), 3, .6, .2, .09); [busch(k, (x, 0, z), .24) for x, z in ((-1.75, -1.3), (1.75, -1.2))]; mast_(k, -1.0, 1.6, 1.9, .5, .38)
def dachpyr(k, p, r, h):
    """Zeltdach mit vier Flächen in Spielerfarbe, drei Ziegelreihen"""
    with k.at(p):
        for j in range(3):
            a, b = 1 - j / 3, 1 - (j + 1) / 3; r0, r1, y0, y1 = r * a + (.05 if j else 0), r * b, h * j / 3, h * (j + 1) / 3
            for s in range(4): k.st.append(k.st[-1] @ Matrix.Rotation(s * PI / 2, 4, 'Y')); koerper(k, [(-r0, y0, r0), (r0, y0, r0), (r1, y1, r1), (-r1, y1, r1), (-r0, y0 - .07, r0 - .02), (r0, y0 - .07, r0 - .02)], [(0, 1, 2, 3), (4, 5, 1, 0)], [tint(T, (.9, 1., 1.06)[j] * (1, .93, .86, .95)[s]), tint(T, .7)], 't'); k.st.pop()
        faces(k, [(-r, -.06, r), (r, -.06, r), (r, -.06, -r), (-r, -.06, -r)], [(3, 2, 1, 0)], [rgb(0x5a3c26)]); knauf(k, GOLD, (0, h + .06, 0), .1)
def feldlager(k):
    """Feldlager des Helden: helles Zelt, Feuer, Verbandskiste mit rotem Kreuz, Standarte"""
    k.ao = .6; k.aos = .7; zelt(k, (-.72, .0, -.42), 1.15, 1.25, 1.15, .6, D_TUCH, True, 0xf1e6cc); feuer(k, .35, .25, .25, .0, False); k.mark('fire', (.35, .052, .25)); [stamm(k, (.35 + math.sin(a) * .58, 0, .25 + math.cos(a) * .54), .5, .085, a) for a in (1.3, 2.9)]
    klotz(k, 0xf1e6cc, (.95, 0, -.5), (.42, .32, .34), .3, schief=0, b=.1)
    with k.at((.95, .322, -.5), .3): [flach_oben_r(k, 0xd2402e, .004 * (i + 1), w, d) for i, (w, d) in enumerate(((.24, .08), (.08, .24)))]
    sack(k, (-.1, 0, -1.05), 1.); amphore(k, (1.2, 0, -.05), .8); balken(k, (.25, 0, -.85), (.25, 1.85, -.85), .08, EICHE2); knauf(k, GOLD, (.25, 1.9, -.85), .07); wimpel(k, (.29, 1.58, -.85), .6, .42)
# ====================================================================== Liste, Bau
Z, G_ = 'ziegel', None
ALLE = {**{f'gold_{i}': (gold(i), Z) for i in range(3)}, **{f'rock_{i}': (rock(i), Z) for i in range(3)}, 'berry': (berry, None), 'fish': (fish, Z), **{f'n{30 + i}': (stuecke(i), Z) for i in range(3)}}
ALLE.update({f'rubble_{i}': (rubble(i), Z) for i in (2, 3, 4)}); ALLE.update({f'{n}_{w}{d}': (f(w, d), Z) for n, f in (('found', found), ('scaf', scaf)) for w, d in ((2, 2), (3, 2), (3, 3), (4, 4), (5, 5))})
ALLE.update({f.__name__: (f, None) for f in (c_food, c_gold, c_stone, c_wood, t_axe2, t_pick, t_basket, t_hammer, t_hoe, t_knife, t_sword, t_torch, t_wisch, c_shot, c_stones, c_bolts, p_arrow, p_bolt, p_fire, p_stone, p_ball, p_dart, p_bomb, t_hoop, t_hstick, t_kball)})
ALLE.update({f.__name__: (f, Z) for f in (chest, mark, treasure, hoard, camp, den, wreck, bones, well, d_well, d_barrel, d_crates, d_hay, d_logs, d_fence, d_bench, d_pots, d_rack, d_anvil, d_cart, d_sign, d_lamp, d_brazier, d_torch, d_torchw, d_washing, d_flowers, d_stall, d_statue, d_flag, d_rally, spikes, spikes_1, caltrop, caltrop_1, pit, pit_open, pit_1, pit_2, log_roll, kettle, d_campfire, d_bank, d_herd, d_klotz, d_stapel, d_leine, d_tuer, d_laden, pmine, pquarry, pmerc, pspring, pwatch, feldlager)})
ALLE.update({'bolt': (bolzenfalle(1), Z), 'bolt_1': (bolzenfalle(2), Z), 'blast': (sprengfalle(1), Z), 'blast_1': (sprengfalle(2), Z), 'logs': (stammfalle(1), Z), 'logs_1': (stammfalle(2), Z), 'd_beet': (bett(0), Z), 'd_beet1': (bett(1), Z)})
def bauen():
    nur = next((a[4:].split(',') for a in sys.argv if a.startswith('nur=')), ['*']); bpy.ops.wm.read_factory_settings(use_empty=True); coll = bpy.data.collections.new('um'); bpy.context.scene.collection.children.link(coll); stil.SPAR[0] = True; stil.FEIN[0] = True; n_ = 0
    for n, (f, stoff) in ALLE.items():
        if not any(fnmatch.fnmatch(n, q) for q in nur): continue
        k = Kit(zlib.crc32(n.encode()) % 9973); k.jit = .05; k.ao = .6; k.aos = .7; k.anker = []
        try: f(k)
        except Exception: traceback.print_exc(); print('FEHLER in', n, flush=True); continue
        alt = set(coll.objects); k.build(n, coll); O = [o for o in coll.objects if o not in alt]; haengen(O); w = next(o for o in O if not o.get('part')); n_ += 1
        if stoff: w['stoff'] = stoff
        bpy.context.view_layer.update(); P = [o.matrix_world @ v.co for o in O for v in o.data.vertices]; mm = [min(p[0] for p in P), min(p[2] for p in P), min(-p[1] for p in P), max(p[0] for p in P), max(p[2] for p in P), max(-p[1] for p in P)]; print('BAU', n, k.tris(), *[round(x, 2) for x in mm], [(o['part'], [round(x, 2) for x in o['p']]) for o in O if o.get('part')], k.smoke, k.fire, flush=True)
    d = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'raw', 'um'); os.makedirs(d, exist_ok=True); export(os.path.join(d, 'u_rohstoffe.glb'), coll); print(n_, 'Modelle', flush=True)
if __name__ == '__main__': bauen()
