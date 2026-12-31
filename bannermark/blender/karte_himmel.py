# Bauwerke, Fels und Schmuck der Himmelsinseln (sk_, pwind) → karte_himmel.glb. Lage: js/maps_himmel.js, Bild: js/mapview_himmel.js.
# Zelle 1,5, Vorderseite +z. Was unter den Inseln hängt (Felszapfen, Wurzeln, Kristalle, Treibinseln), ist von der Spitze (y = 0) nach oben gebaut; H_... = Höhe bis zur Oberkante, so weit setzt das Spiel es unter den Rand.
from common import *
from mathutils import Vector, Matrix
from kit import rot
from karten1 import stein, voll, pal, moss, vine, courses, fahne, MOSS, MOSS2
MARM = (0xe6dfcf, 0xf3eee2, 0xd3cab8, 0xddd5c4); FELS = (0xb8a48c, 0xcbb9a2, 0x9f8d79, 0xc0ab8f); TIEF = (0x94867c, 0xa5978c, 0x83776f); BLAU, BLAU2, HELL = 0x3fb7c9, 0x7fe3e8, 0xc9fbff; GRAS = (0x648a40, 0x739a48, 0x567a38); WURZ = (0x6a4f38, 0x7d6147, 0x584130); BRONZ, KETTE = 0xb98544, 0x6f7276; HOLZ = (0x9c7448, 0xb08556, 0x86623c)
def kristall(k, p, h, r, rx=0., rz=0., glut=True):
    """Sechskantkristall mit Spitze; der Kern leuchtet"""
    with k.at(p, k.R(0, TAU), 1, rx, rz):
        k.cyl(mix(BLAU, BLAU2, k.R()), (0, 0, 0), r * .82, h * .72, 6, 1.22, jit=.1); k.cone(BLAU2, (0, h * .72, 0), r, h * .28, 6, jit=.14)
        if glut: k.cyl(HELL, (0, h * .1, 0), r * .5, h * .7, 5, .9, m='g'); [k.box(BLAU2, (math.sin(a) * r * .9, h * .25, math.cos(a) * r * .9), (r * .16, h * .4, r * .06), (0, a, 0), b=0, m='g') for a in (.5, 2.6, 4.7)]
def saeule(k, p, h, r=.26, brk=False, ry=0., gold=False):
    """Kannelierte Marmorsäule mit Basis und Kapitell"""
    with k.at(p, ry):
        k.box(pal(k, MARM), (0, 0, 0), (r * 3, .14, r * 3), b=.03); k.cyl(MARM[1], (0, .14, 0), r * 1.32, .1, 14, .94); n = max(2, round(h / .75)); q = h / n
        for j in range(n): R0 = r * (1 - .13 * j / n); k.cyl(pal(k, MARM), (k.R(-.012, .012), .24 + j * q, k.R(-.012, .012)), R0, q - .02, 14, .985, ph=j * .2); [k.box(MARM[2], (math.sin(a) * R0 * .985, .26 + j * q, math.cos(a) * R0 * .985), (.035, q - .08, .03), (0, a, 0), b=0) for a in [i / 9 * TAU for i in range(9)]]
        y = .24 + h
        if brk: k.rock(MARM[0], (0, y - .1, 0), (r * .85, .3, r * .85), 10); return
        k.cyl(BRONZ if gold else MARM[2], (0, y, 0), r * .92, .08, 14); k.cyl(MARM[1], (0, y + .08, 0), r * .95, .16, 14, 1.45); k.box(MARM[1], (0, y + .24, 0), (r * 3.1, .12, r * 3.1), b=.03); [k.ball(MARM[0], (sx * r * 1.25, y + .17, sz * r * 1.25), r * .3, 1) for sx in (1, -1) for sz in (1, -1)]
def boden(k, r, n=26, y=0.):
    """Zersprungenes Marmorpflaster, rund"""
    for i in range(n): a, q = k.R(0, TAU), r * math.sqrt(k.R()); k.box(pal(k, MARM), (math.sin(a) * q, y - .06, math.cos(a) * q), (k.R(.4, .75), k.R(.08, .13), k.R(.4, .7)), (k.R(-.03, .03), k.R(0, 3), k.R(-.03, .03)), b=.02)
def gruen(k, P): [tuft(k, p, k.R(.8, 1.2)) for p in P]
# ---------- Ruinen auf den Inseln ----------
def sk_ruin(k):                                                         # Tempelruine, 6 × 4,5: Stufen, Säulenreihen, eingestürzter Giebel
    k.ao = 1.2; [k.box(pal(k, MARM), (x * .95, -.1 + j * .16, z * .92), (.93, .2, .9), (k.R(-.015, .015), 0, k.R(-.015, .015)), b=.03) for j in range(2) for x in range(-3 + j, 4 - j) for z in range(-2 + j, 3 - j) if k.R() > .06 + .1 * j]
    H = {(-2.2, 1): (2.3, 0), (-1.1, 1): (2.3, 0), (0, 1): (1.3, 1), (1.1, 1): (2.3, 0), (2.2, 1): (.7, 1), (-2.2, -1): (2.3, 0), (-1.1, -1): (2.3, 0), (0, -1): (2.3, 0), (1.1, -1): (1.7, 1), (2.2, -1): (2.3, 0)}
    for (x, s), (h, b) in H.items(): saeule(k, (x, .22, s * 1.35), h, .23, bool(b))
    for x0, x1, s in ((-2.45, -.85, 1), (-2.45, .25, -1)): k.box(MARM[0], ((x0 + x1) / 2, 2.8, s * 1.35), (x1 - x0, .3, .5), b=.04); k.box(MARM[1], ((x0 + x1) / 2, 3.1, s * 1.35), (x1 - x0 + .16, .12, .64), b=.03); [k.box(MARM[2], (x0 + .2 + i * .32, 2.86, s * 1.35 + s * .26), (.12, .2, .04), b=.01) for i in range(int((x1 - x0) / .32))]
    k.box(MARM[0], (-2.25, 2.8, 0), (.44, .3, 2.4), b=.04)
    with k.at((-2.25, 3.2, 0), PI / 2): k.gablewall(MARM[1], (0, 0, 0), 2.9, .85, .34); k.ball(BRONZ, (0, .3, .2), .2, 1); [k.box(MARM[2], (s * .75, .36, 0), (1.75, .12, .5), (0, 0, -s * .53), b=.02) for s in (1, -1)]
    with k.at((1.3, .3, .15), .5, 1, PI / 2 - .1, .1): k.cyl(MARM[0], (0, 0, 0), .24, 1.7, 14, .95); k.box(MARM[1], (0, 1.7, 0), (.66, .13, .66), b=.03)
    [k.rock(pal(k, MARM), (k.R(-.6, 2.6), .1, k.R(-1.6, 1.9)), k.R(.12, .32), 9) for _ in range(14)]; [vine(k, p, l, a, 9) for p, l, a in (((-2.2, 2.7, 1.62), 2.0, 0), ((-1.1, 2.9, 1.65), 1.4, 0), ((-2.5, 3.0, .6), 1.9, -PI / 2), ((.0, 2.7, -1.62), 1.7, PI))]; moss(k, [((-.6, .24, .5), .35), ((.7, .24, -.6), .3), ((-1.7, .24, -.3), .3), ((2.3, .1, 1.2), .3), ((-1.5, 3.23, 1.35), .28)]); gruen(k, [(k.R(-2.9, 2.9), 0, s * k.R(2.0, 2.25)) for s in (1, -1) for _ in range(5)]); k.cyl(BRONZ, (-1.2, .24, 0), .34, .16, 12, .8); k.cyl(MARM[2], (-1.2, .4, 0), .2, .5, 10, 1.3); k.cyl(BRONZ, (-1.2, .9, 0), .42, .14, 14, 1.15); kristall(k, (-1.2, .98, 0), .75, .15)
def sk_arch(k):                                                         # Torbogen, 6 × 1,5, in der Mitte zwei Zellen frei
    k.ao = 1.2
    for s in (1, -1):
        with k.at((s * 2.2, 0, 0)):
            k.box(MARM[2], (0, -.1, 0), (1.3, .34, 1.4), b=.05); [k.box(pal(k, MARM), (k.R(-.02, .02), .24 + j * .42, k.R(-.02, .02)), (1.02 - (j % 2) * .06, .4, 1.06 - (j % 2) * .06), (0, k.R(-.02, .02), 0), b=.035) for j in range(6)]; k.box(MARM[1], (0, 2.76, 0), (1.24, .16, 1.26), b=.04)
            for z in (.56, -.56): k.box(MARM[1], (0, .5, z), (.5, 1.9, .06), b=.02); k.cyl(BRONZ, (0, 1.75, z * 1.02 - .03), .19, .06, 12, 1, (PI / 2, 0, 0)); k.ball(HELL, (0, 1.75, z * 1.1), .08, 1, m='g')
    n = 13
    for i in range(n):
        a = -PI / 2 + (i + .5) / n * PI
        if i in (9, 10): continue
        k.box(pal(k, MARM), (math.sin(a) * 1.95, 2.86 + math.cos(a) * 1.35 - .28, 0), (.5, .56, 1.0 + (.12 if i == 6 else 0)), (0, 0, -a * .9), b=.04)
    k.ball(BRONZ, (0, 4.25, .56), .17, 1); k.box(MARM[1], (-.75, 4.42, 0), (1.9, .2, 1.1), (0, 0, .06), b=.04); [k.rock(pal(k, MARM), (k.R(1.2, 2.7), .06, k.R(.7, 1.0)), k.R(.14, .3), 9) for _ in range(5)]; [vine(k, p, l, a, 10) for p, l, a in (((-1.5, 3.9, .54), 1.7, 0), ((-2.5, 2.8, .64), 2.0, 0), ((2.3, 2.8, .64), 1.5, 0), ((-2.2, 2.8, -.64), 1.8, PI))]; moss(k, [((-1.0, 4.62, .1), .4), ((2.2, 2.92, .1), .36), ((-2.3, 2.92, -.1), .32)]); gruen(k, [(s * k.R(1.7, 2.9), 0, k.R(.75, .95) * z) for s in (1, -1) for z in (1, -1) for _ in range(2)])
def sk_col(k):                                                          # Einzelne Säule, oben abgebrochen, mit Efeu
    k.ao = 1.; k.box(MARM[2], (0, -.1, 0), (1.15, .26, 1.15), b=.04); saeule(k, (0, .14, 0), 2.4, .27, True); vine(k, (0, 2.3, .28), 1.7, 0, 10); vine(k, (-.2, 1.6, -.24), 1.2, PI, 8); moss(k, [((.3, .16, .35), .2), ((-.35, .16, -.2), .2)]); [k.rock(pal(k, MARM), (k.R(-.6, .6), .03, k.R(-.6, .6)), k.R(.08, .16), 8) for _ in range(5)]; gruen(k, [(.55, 0, .5), (-.6, 0, .3), (.2, 0, -.62)])
def sk_statue(k):                                                       # Windgeist: geflügelte Figur auf Rundsockel, 3 × 3
    k.ao = 1.; [k.cyl(pal(k, MARM), (0, j * .2 - .08, 0), 1.25 - j * .25, .22, 18, .97) for j in range(3)]; k.cyl(MARM[1], (0, .5, 0), .58, .75, 14, .92); k.cyl(BRONZ, (0, .62, 0), .6, .07, 14); k.cyl(MARM[2], (0, 1.24, 0), .66, .1, 14)
    with k.at((0, 1.34, 0)):
        k.cyl(MARM[1], (0, 0, 0), .42, .95, 12, .52, sq=.85); [k.box(MARM[2], (math.sin(a) * .33, .02, math.cos(a) * .29), (.05, .85, .05), (-.12 * math.cos(a), a, .12 * math.sin(a)), b=0) for a in [i / 11 * TAU for i in range(11)]]; k.cyl(MARM[1], (0, .92, 0), .21, .46, 10, 1.3, sq=.72); k.ball(MARM[1], (0, 1.66, .02), .16, 2); k.blob(MARM[0], (0, 1.72, -.05), (.19, .15, .18), 1, .08); k.cyl(BRONZ, (0, 1.7, 0), .175, .05, 12)
        k.rod(MARM[1], (.26, 1.36, 0), (.52, 1.62, .2), .06, 7); k.rod(MARM[1], (.52, 1.62, .2), (.62, 2.1, .26), .05, 7); k.rod(MARM[1], (-.26, 1.36, 0), (-.42, .98, .22), .06, 7); k.rod(MARM[1], (-.42, .98, .22), (-.2, .86, .4), .05, 7); kristall(k, (.63, 2.12, .27), .4, .09)
        for s in (1, -1):
            for j in range(8): a = .25 + j * .2; L = 1.35 - j * .09; k.box(pal(k, MARM), (s * (.16 + j * .035), 1.28 - j * .035, -.2 - j * .012), (.15, L, .035), (-.16, 0, -s * a), b=.012)
            [k.box(MARM[2], (s * (.15 + j * .05), 1.24 - j * .04, -.17), (.13, .55, .04), (-.12, 0, -s * (.3 + j * .24)), b=.01) for j in range(5)]
    vine(k, (-.3, 1.2, .56), .9, 0, 7); moss(k, [((.8, .15, .5), .22), ((-.7, .35, -.5), .2), ((-.9, .13, .55), .2)]); gruen(k, [(math.sin(a) * 1.4, 0, math.cos(a) * 1.4) for a in (.3, 1.2, 2.4, 3.6, 4.4, 5.5)])
def sk_kris(k):                                                         # Kristallgruppe im Fels, 3 × 3
    k.ao = 1.; [k.rock(pal(k, FELS), (math.sin(a) * r, -.1, math.cos(a) * r), (k.R(.35, .6), k.R(.3, .55), k.R(.35, .6)), 12) for a, r in ((.2, .7), (1.3, .8), (2.5, .75), (3.6, .85), (4.7, .7), (5.6, .8), (0, 0))]
    for x, z, h, r, a, b in ((0, 0, 2.3, .34, .05, -.06), (.45, .25, 1.6, .24, .2, -.35), (-.42, .2, 1.8, .26, .15, .3), (.12, -.48, 1.3, .22, -.4, -.05), (-.3, -.4, 1.0, .18, -.35, .3), (.75, -.15, .9, .17, -.05, -.6), (-.8, -.05, .85, .16, 0, .6), (.1, .7, .8, .15, .55, 0)): kristall(k, (x, .1, z), h, r, a, b)
    [k.rock(mix(BLAU, FELS[0], .4), (k.R(-1.3, 1.3), .0, k.R(-1.3, 1.3)), k.R(.06, .13), 7) for _ in range(9)]; moss(k, [((.8, .28, .6), .24), ((-.7, .3, -.7), .24), ((-.9, .25, .5), .2)]); gruen(k, [(math.sin(a) * 1.35, 0, math.cos(a) * 1.35) for a in (.6, 1.9, 3.1, 4.2, 5.2)])
def sk_hof(k):                                                          # Runder Hof mit Windschale, 4,5 × 4,5
    k.ao = 1.; boden(k, 1.95, 34); [k.cyl(pal(k, MARM), (0, -.05 + j * .15, 0), 1.0 - j * .22, .17, 18, .97) for j in range(2)]; k.cyl(MARM[1], (0, .25, 0), .3, .55, 12, .8); k.cyl(BRONZ, (0, .8, 0), .34, .3, 16, 1.9); k.cyl(0x5a4024, (0, 1.08, 0), .6, .03, 16); [k.ball(HELL, (k.R(-.25, .25), 1.14, k.R(-.25, .25)), .11, 1, m='g') for _ in range(4)]
    for i, h in enumerate((1.9, .8, 1.9, 1.9, 1.2, 1.9)): a = (i + .5) / 6 * TAU; saeule(k, (math.sin(a) * 1.85, 0, math.cos(a) * 1.85), h, .17, i in (1, 4))
    a0, a1 = 2.5 / 6 * TAU, 3.5 / 6 * TAU; A, B = [(math.sin(a) * 1.85, 2.44, math.cos(a) * 1.85) for a in (a0, a1)]; k.beam(MARM[0], A, B, .4, .26, .03); [k.rock(pal(k, MARM), (math.sin(a) * r, .04, math.cos(a) * r), k.R(.1, .22), 9) for a, r in ((1.3, 2.0), (1.6, 1.6), (4.6, 2.0), (4.9, 1.7), (.3, 1.5))]; vine(k, (A[0], 2.3, A[2] - .2), 1.4, PI, 8); moss(k, [((1.2, .06, .4), .28), ((-1.1, .06, -.9), .26), ((-.4, .06, 1.5), .24)]); gruen(k, [(math.sin(a) * 2.15, 0, math.cos(a) * 2.15) for a in (.1, 1.0, 2.0, 3.0, 4.1, 5.1)])
# ---------- Unterseite der Inseln ----------
def zapfen(k, h, r, y=0., n=9, L=FELS, lean=(0., 0.), stufen=7):
    """Hängender Fels in Bänken: unten spitz, nach oben breiter, jede Bank eckig und leicht verschoben"""
    V, m = [], n
    for j in range(stufen + 1):
        t = j / stufen; q = r * (.06 + .94 * t ** .72) * k.R(.88, 1.1); cx, cz = lean[0] * (1 - t), lean[1] * (1 - t); yy = y + h * t + (k.R(-.1, .1) * h / stufen if 0 < j < stufen else 0)
        for i in range(m): a = i / m * TAU + j * .13; w = q * (1 + .2 * math.sin(i * 2.4 + j * 1.7) + k.R(-.08, .08)); V.append((cx + math.sin(a) * w, yy + k.R(-.05, .05) * h / stufen, cz + math.cos(a) * w))
    for j in range(stufen): c = mix(pal(k, TIEF), pal(k, L), min(1, .15 + j / stufen * 1.1)); k.add(V, [(j * m + i, j * m + (i + 1) % m, (j + 1) * m + (i + 1) % m, (j + 1) * m + i) for i in range(m)], c, jit=.13)
    k.add(V, [tuple(reversed(range(m)))], TIEF[2]); k.add(V, [tuple(range(stufen * m, stufen * m + m))], L[1])
def wurzel(k, p, l, r=.07, a=0., weit=.5):
    """Wurzel, die von p nach unten hängt und sich verästelt"""
    P = [p]; x, y, z = p
    for j in range(5): t = (j + 1) / 5; P.append((x + math.sin(a) * weit * t + k.R(-.12, .12), y - l * t, z + math.cos(a) * weit * t + k.R(-.12, .12)))
    k.tube(pal(k, WURZ), P, [r * (1 - .16 * j) for j in range(6)], 5)
    for j in (2, 3): q = P[j]; b = a + k.R(-1.4, 1.4); k.tube(pal(k, WURZ), [q, (q[0] + math.sin(b) * .2, q[1] - l * .16, q[2] + math.cos(b) * .2), (q[0] + math.sin(b) * .28, q[1] - l * .34, q[2] + math.cos(b) * .28)], [r * .5, r * .34, r * .16], 4)
def sk_fels(v):                                                         # Felszapfen am Rand und unter der Insel. Höhe 10 / 7,5 / 12 / 5
    def f(k):
        k.ao = 1.6; k.aos = .5; k.cull = False; h, r = ((10, 2.3), (7.5, 1.9), (12, 2.9), (5, 1.6))[v]; zapfen(k, h, r, 0, 10, FELS, (k.R(-.6, .6), k.R(-.6, .6)), 9)
        for i in range((5, 4, 7, 3)[v]):
            a = i * 2.4 + v; q = r * k.R(.5, .78); hh = h * k.R(.34, .6)
            with k.at((math.sin(a) * q, h - hh - k.R(0, .5), math.cos(a) * q)): zapfen(k, hh, r * k.R(.34, .52), 0, 7, FELS, (math.sin(a) * -.2, math.cos(a) * -.2), 5)
        for j in range((9, 7, 12, 5)[v]): a = k.R(0, TAU); t = k.R(.45, .95); q = r * (.06 + .94 * t ** .72); k.rock(pal(k, FELS), (math.sin(a) * q, h * t, math.cos(a) * q), (k.R(.25, .55), k.R(.2, .4), k.R(.25, .5)), 10)
        for j in range((8, 6, 9, 5)[v]): a = k.R(0, TAU); t = k.R(.72, .99); q = r * (.06 + .94 * t ** .72) * 1.02; k.blob(mix(MOSS, MOSS2, k.R()), (math.sin(a) * q, h * t, math.cos(a) * q), (k.R(.25, .5), k.R(.1, .2), k.R(.2, .45)), 1, .2)
        if v != 1: [kristall(k, (math.sin(a) * r * .5, h * .42, math.cos(a) * r * .5), k.R(.7, 1.2), k.R(.12, .2), math.cos(a) * 2.2, -math.sin(a) * 2.2) for a in (v + .4, v + .9, v + 3.4)]
        for j in range(3): a = j * 2.1 + .7 * v; wurzel(k, (math.sin(a) * r * .8, h * .93, math.cos(a) * r * .8), h * k.R(.3, .5), .07, a, .5)
    return f
def sk_wurz(v):                                                         # Wurzelbündel, hängt 5 / 3,5 unter dem Rand
    def f(k):
        k.ao = 1.; k.cull = False; h = (5, 3.5)[v]; [wurzel(k, (k.R(-.8, .8), h - k.R(0, .2), k.R(-.25, .3)), h * k.R(.5, .97), k.R(.05, .12), k.R(-.9, .9), k.R(.2, .6)) for _ in range(9 - v * 2)]
        for i in range(14 - v * 4): x, y = k.R(-.9, .9), h - k.R(0, 1.5); k.blob(mix(MOSS, MOSS2, k.R()), (x, y, k.R(.0, .4)), (k.R(.12, .26), k.R(.12, .3), k.R(.1, .2)), 1, .2)
        for i in range(5): x = k.R(-.8, .8); [k.blob(pal(k, GRAS), (x + math.sin(j) * .05, h - .2 - j * .26, .35), (.09, .15, .06), 0, .2) for j in range(int(k.R(4, 10)))]
    return f
def sk_krist(v):                                                        # Kristalldruse unter dem Rand, zeigt nach unten und außen (+z)
    def f(k):
        k.ao = 1.; k.cull = False; h = (3.2, 2.2)[v]; [k.rock(pal(k, FELS), (k.R(-.7, .7), h - k.R(.1, .5), k.R(-.3, .1)), (k.R(.35, .6), k.R(.3, .5), k.R(.3, .5)), 11) for _ in range(5)]
        for i in range(8 - v * 2): kristall(k, (k.R(-.6, .6), h - .35, k.R(-.1, .3)), k.R(.9, 1.0) * (h * (.9 if i == 0 else k.R(.35, .68))), k.R(.14, .27) * (1.25 if i == 0 else 1), PI - k.R(.05, .75), k.R(-.55, .55))
    return f
def sk_rand(v):                                                         # Kante der Insel, 2,4 lang entlang x, außen +z: Steine, überhängendes Gras, Ranken
    def f(k):
        k.ao = .8; k.cull = False
        with k.at((0, 2, 0)):
            for i in range(5): x = -1.0 + i * .5 + k.R(-.1, .1); k.rock(pal(k, FELS), (x, -.34 + k.R(-.08, .04), k.R(-.05, .14)), (k.R(.28, .42), k.R(.26, .36), k.R(.26, .4)), 11)
            for i in range(9): x = -1.1 + i * .275; k.blob(pal(k, GRAS), (x, k.R(-.03, .04), k.R(-.05, .2)), (k.R(.2, .32), k.R(.09, .15), k.R(.2, .34)), 1, .16)
            for i in range(8 + v * 3):
                x, l, z = k.R(-1.1, 1.1), k.R(.35, 1.1 + v * .6), k.R(.26, .44); n = max(2, int(l / .17))
                for j in range(n): t = j / n; k.blob(mix(GRAS[2], MOSS, k.R()), (x + math.sin(j * 1.3 + i) * .04, -t * l, z + .03 * math.sin(j)), (.085 * (1.2 - t), .13, .05), 0, .25)
            [tuft(k, (k.R(-1.1, 1.1), .02, k.R(-.3, .1)), k.R(.7, 1.1)) for _ in range(4)]
            if v: [k.ball(c, (k.R(-1, 1), .12, k.R(-.1, .25)), .055, 0) for c in (0xf4e6f0, 0xe9a8c8, 0xf4d35a, 0xf4e6f0, 0xb79ae0) for _ in range(2)]
    return f
# ---------- Kettenbrücke und Treibinsel ----------
def glieder(k, a, b, s=.075, c=KETTE, n=None):
    """Kette aus einzelnen Gliedern von a nach b, jedes zweite gedreht"""
    A, B = Vector(a), Vector(b); d = (B - A); l = d.length; n = n or max(2, round(l / (s * 2.1))); u = d / l; q = Vector((1, 0, 0)).rotation_difference(u).to_matrix().to_4x4()
    for i in range(n):
        p = A + d * ((i + .5) / n); M = Matrix.Translation(p) @ q @ rot((PI / 2 * (i % 2), 0, 0)); L, w, t = l / n * .74, s * .62, s * .3
        for (x, y), (dx, dy) in (((0, w), (L * 2 * .62, t)), ((0, -w), (L * 2 * .62, t)), ((L * .62, 0), (t, w * 2)), ((-L * .62, 0), (t, w * 2))): k.add([(x + sx * dx / 2, y + sy * dy / 2, sz * t / 2) for sx, sy, sz in ((-1, -1, -1), (1, -1, -1), (1, 1, -1), (-1, 1, -1), (-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1))], [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (2, 3, 7, 6), (1, 2, 6, 5), (3, 0, 4, 7)], c, M=M, jit=.05)
def sk_steg(k):                                                         # Ein Feld der Kettenbrücke, 1,2 lang entlang x, 3,3 breit: Bohlen, Tragketten, Handketten
    k.ao = .5; k.cull = False
    with k.at((0, 1, 0)):
        for i in range(4): x = -.45 + i * .3; k.box(pal(k, HOLZ), (x, -.09, k.R(-.03, .03)), (.255, .09, 3.0 + k.R(-.12, .1)), (k.R(-.012, .012), k.R(-.02, .02), k.R(-.03, .03)), b=.018); [k.box(KETTE, (x, .0, s * 1.36), (.09, .025, .1), b=0) for s in (1, -1)]
        for s in (1, -1): k.box(HOLZ[2], (0, -.2, s * 1.1), (1.2, .12, .14), b=.02); glieder(k, (-.6, -.12, s * 1.6), (.6, -.12, s * 1.6), .09, KETTE, 6); glieder(k, (-.6, .8, s * 1.62), (.6, .8, s * 1.62), .075, BRONZ, 7); k.rod(KETTE, (0, -.12, s * 1.6), (0, .8, s * 1.62), .022, 5); k.box(HOLZ[2], (0, -.24, s * 1.52), (.16, .16, .3), b=.02); k.ball(BRONZ, (0, .82, s * 1.62), .055, 1)
def sk_kopf(k):                                                         # Brückenkopf, Brücke geht nach +x: zwei Pfeiler mit Umlenkrolle, Ketten, Windlicht; Schwelle dazwischen
    k.ao = .9; k.box(MARM[2], (-.1, -.12, 0), (.8, .16, 3.3), b=.03); [k.box(pal(k, MARM), (-.75 + k.R(-.08, .08), -.12, -1.2 + i * .6), (.6, .15, .55), (0, k.R(-.06, .06), 0), b=.02) for i in range(5)]
    for s in (1, -1):
        with k.at((-.15, 0, s * 1.95)):
            k.box(FELS[2], (0, -.4, 0), (1.0, .7, .92), b=.05); [k.box(pal(k, MARM), (k.R(-.015, .015), .3 + j * .36, 0), (.74 - j * .04, .35, .7 - j * .04), (0, k.R(-.03, .03), 0), b=.035) for j in range(4)]; k.box(MARM[1], (0, 1.74, 0), (.86, .13, .82), b=.03); k.cyl(BRONZ, (.36, 1.1, -s * .06 - .12), .26, .24, 14, 1, (PI / 2, 0, 0)); k.cyl(KETTE, (.36, 1.1, -s * .06 - .16), .1, .32, 8, 1, (PI / 2, 0, 0)); k.box(BRONZ, (.2, .95, -s * .06), (.5, .3, .36), b=.03)
            k.box(BRONZ, (0, 1.87, 0), (.44, .07, .44), b=.01); [k.rod(BRONZ, (sx * .17, 1.92, sz * .17), (sx * .13, 2.34, sz * .13), .022, 4) for sx in (1, -1) for sz in (1, -1)]; k.ball(0xffd98a, (0, 2.12, 0), .14, 1, m='g'); k.cone(BRONZ, (0, 2.33, 0), .28, .26, 8); k.ball(GOLD, (0, 2.6, 0), .045, 0)
            glieder(k, (-.36, 1.4, 0), (-1.5, -.02, s * .3), .085, KETTE); k.box(KETTE, (-1.55, -.1, s * .32), (.34, .2, .3), (0, .3, 0), b=.03); moss(k, [((.2, 1.88, .3), .16), ((-.3, .32, .4 * s), .2)])
    vine(k, (-.2, 1.6, 2.32), 1.3, 0, 7); gruen(k, [(-.9, 0, 2.3), (-1.2, 0, -2.2), (.2, 0, 2.6), (.1, 0, -2.6)])
def sk_treib(v):                                                        # Treibinsel: Radius 3,2, Oberkante auf y = 7, Weg entlang x (3 breit) bleibt frei
    def f(k):
        k.ao = 1.4; k.aos = .55; k.cull = False; H = 7.; n = 18; W = [1 + .09 * math.sin(i * 1.9 + v) + k.R(-.04, .04) for i in range(n)]; ring = lambda r, y, w=1.: [(math.sin(i / n * TAU) * r * (1 + (W[i] - 1) * w), y + k.R(-.05, .05), math.cos(i / n * TAU) * r * (1 + (W[i] - 1) * w)) for i in range(n)]
        V = ring(.25, 0) + ring(.8, 1.3) + ring(1.35, 2.7) + ring(2.1, 4.0) + ring(2.75, 5.2) + ring(3.15, 6.2) + ring(3.25, 6.75); [k.add(V, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for i in range(n)], mix(pal(k, TIEF), pal(k, FELS), min(1, .1 + j * .24)), jit=.14) for j in range(6)]; k.add(V, [tuple(reversed(range(n)))], TIEF[2])
        T = ring(3.3, 6.72) + ring(3.1, H - .02) + ring(1.6, H); k.add(T, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(2) for i in range(n)] + [tuple(range(2 * n, 3 * n))], GRAS[0], jit=.09)
        for i in range(8):
            a = i * .785 + v * .3; r = k.R(1.3, 2.5); hh = k.R(1.8, 3.4)
            with k.at((math.sin(a) * r, 6.2 - hh - (2.6 - r) * 1.1, math.cos(a) * r)): zapfen(k, hh, k.R(.45, .8), 0, 7, FELS, (0, 0), 5)
        for i in range(24): a = i / 24 * TAU; k.blob(pal(k, GRAS), (math.sin(a) * 3.2, H - .1, math.cos(a) * 3.2), (k.R(.25, .4), k.R(.12, .2), k.R(.25, .4)), 1, .18)
        for i in range(9): a = k.R(0, TAU); wurzel(k, (math.sin(a) * 2.9, 6.4, math.cos(a) * 2.9), k.R(1.6, 3.6), k.R(.04, .09), a, .3)
        for a in (.8 + v, 2.9 + v, 4.6 + v): [kristall(k, (math.sin(a + d) * 1.7, 3.5, math.cos(a + d) * 1.7), k.R(.8, 1.5), k.R(.12, .22), math.cos(a) * 2.0, -math.sin(a) * 2.0) for d in (-.2, 0, .25)]
        [k.box(pal(k, MARM), (-2.9 + i * .58 + k.R(-.03, .03), H - .08, j * .85 + k.R(-.04, .04)), (.54, .12, .78), (0, k.R(-.05, .05), 0), b=.02) for i in range(11) for j in (-1, 0, 1) if k.R() > .1]
        for s in (1, -1):                                               # Ringe für die Ketten an beiden Enden
            for z in (1.62, -1.62): k.box(MARM[2], (s * 2.85, H - .2, z), (.5, 1.1, .5), b=.04); k.box(BRONZ, (s * 2.85, H + .88, z), (.58, .1, .58), b=.02); k.ball(BRONZ, (s * 2.85, H + 1.05, z), .15, 1)
        if v == 0: saeule(k, (.4, H, -2.35), 1.9, .2, True); saeule(k, (-1.0, H, -2.25), 1.0, .2, True); [k.rock(pal(k, MARM), (k.R(-.6, 1.2), H, -2.2 + k.R(-.3, .4)), k.R(.1, .2), 8) for _ in range(4)]; busch(k, (.6, H, 2.4), .55); busch(k, (-1.0, H, 2.35), .42)
        if v == 1: baum(k, (-.5, H, -2.35), 1.0); busch(k, (.9, H, -2.3), .4); kristall(k, (.7, H - .1, 2.35), 1.0, .17, .1, -.1); kristall(k, (.4, H - .1, 2.5), .6, .12, .2, .3); busch(k, (-.7, H, 2.4), .45)
        if v == 2: baum(k, (.8, H, 2.3), .85); saeule(k, (-.9, H, 2.35), 1.5, .19, True); busch(k, (.3, H, -2.4), .5); busch(k, (-1.0, H, -2.3), .4); k.rock(pal(k, FELS), (1.3, H, -2.2), .35, 11)
        gruen(k, [(k.R(-2, 2), H, s * k.R(1.8, 2.8)) for s in (1, -1) for _ in range(6)]); [k.ball(c, (k.R(-1.8, 1.8), H + .14, s * k.R(1.8, 2.7)), .06, 0) for c in (0xf4e6f0, 0xe9a8c8, 0xf4d35a) for s in (1, -1)]
    return f
def busch(k, p, r): [k.blob(mix(0x5f8f3a, 0x8fbf55, k.R()), (p[0] + k.R(-.5, .5) * r, p[1] + r * k.R(.35, .8), p[2] + k.R(-.5, .5) * r), (r * k.R(.5, .75), r * k.R(.45, .65), r * k.R(.5, .75)), 1, .14) for _ in range(6)]
def baum(k, p, s=1.):
    with k.at(p, k.R(0, 6), s): k.tube(0x7a5532, [(0, -.1, 0), (.06, .5, .03), (-.02, 1.0, .08), (.1, 1.5, .05)], [.15, .11, .09, .06], 7); [k.blob(mix(0xe9a8c8, 0xf7d3e2, k.R()), (math.sin(a) * r, y, math.cos(a) * r), (d, d * .72, d), 1, .13) for a, r, y, d in ((0, 0, 1.95, .55), (.7, .5, 1.6, .42), (2.0, .55, 1.7, .4), (3.2, .5, 1.55, .44), (4.4, .52, 1.75, .4), (5.5, .45, 1.6, .38))]
# ---------- Ferne ----------
def sk_fern(v):                                                         # Ferne Insel, Radius ~9 / 7 / 5: Fels, Bäume, Tempel, Kristalle; Oberkante auf y = 14 / 11 / 9
    def f(k):
        k.ao = 2.5; k.aos = .5; k.cull = False; H, r = ((14, 9), (11, 7), (9, 5))[v]; n = 20; W = [1 + .14 * math.sin(i * 1.3 + v * 2) + k.R(-.06, .06) for i in range(n)]; P = ((.06, 0), (.16, .16), (.3, .34), (.5, .52), (.72, .68), (.9, .82), (1.0, .93), (1.02, .985)); V = [(math.sin(i / n * TAU + j * .08) * r * q * W[i] * k.R(.94, 1.05), H * y + k.R(-.02, .02) * H, math.cos(i / n * TAU + j * .08) * r * q * W[i]) for j, (q, y) in enumerate(P) for i in range(n)]
        [k.add(V, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for i in range(n)], mix(pal(k, TIEF), pal(k, FELS), min(1, .1 + j * .2)), jit=.14) for j in range(7)]; T = [(math.sin(i / n * TAU + .56) * r * q * W[i], H * (.985 if q > 1 else 1) + (1.0 - q) * .9, math.cos(i / n * TAU + .56) * r * q * W[i]) for q in (1.04, .8, .4) for i in range(n)]; k.add(T, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(2) for i in range(n)] + [tuple(range(2 * n, 3 * n))], GRAS[0], jit=.1)
        for i in range(9 - v * 2):
            a = i * 2.4; q = r * k.R(.3, .78); hh = H * k.R(.3, .5)
            with k.at((math.sin(a) * q, H * (.5 + .4 * q / r) - hh * .8, math.cos(a) * q)): zapfen(k, hh, r * k.R(.13, .22), 0, 7, FELS, (0, 0), 5)
        for i in range(26 - v * 6): a = k.R(0, TAU); q = r * k.R(.35, .9); busch(k, (math.sin(a) * q, H + .2, math.cos(a) * q), k.R(.5, .95)) if i % 3 else baum(k, (math.sin(a) * q, H + .1, math.cos(a) * q), k.R(.9, 1.4))
        [kristall(k, (math.sin(a) * r * .5, H * .5, math.cos(a) * r * .5), k.R(1.4, 2.6), k.R(.25, .4), math.cos(a) * 2.1, -math.sin(a) * 2.1) for a in (.5, .8, 2.7, 4.4, 4.7)]
        if v < 2:
            with k.at((r * .1, H + .5, 0), .4 + v, 1.25):
                [k.cyl(MARM[j % 2], (0, j * .18, 0), 2.0 - j * .3, .2, 16, .97) for j in range(3)]; [saeule(k, (math.sin(a) * 1.15, .5, math.cos(a) * 1.15), 1.9, .15) for a in [i / 7 * TAU for i in range(7)]]; k.cyl(MARM[1], (0, 2.95, 0), 1.45, .2, 16); dome(k, (0, 3.13, 0), 1.3, 1.0, 0x5fa8a8, 0x4a8f92, 14, 4)
        else: saeule(k, (.8, H + .3, .4), 2.6, .3, True); saeule(k, (-.9, H + .3, -.5), 1.6, .3, True)
    return f
def sk_vogel(k):                                                        # Weißer Vogel, Flügel gestreckt entlang x (der Schlag kommt aus dem Bild), fliegt nach +z
    k.ao = 0; k.cull = False; k.blob(0xf6f6f2, (0, 0, 0), (.09, .08, .28), 1, .03); k.ball(0xf6f6f2, (0, .05, .3), .07, 1); k.cone(0xe8a040, (0, .045, .35), .025, .12, 5, (PI / 2, 0, 0)); k.tri(0xd9dadb, [(-.03, .01, -.2), (.03, .01, -.2), (.1, .02, -.5), (-.1, .02, -.5)])
    for s in (1, -1): k.tri(0xf6f6f2, [(s * .05, .03, .14), (s * .05, .03, -.12), (s * .5, .05, -.1), (s * .5, .05, .16)]); k.tri(0xe3e6e8, [(s * .5, .05, .16), (s * .5, .05, -.1), (s * .95, .04, -.12), (s * 1.0, .04, .02)]); k.tri(0x4a5058, [(s * .95, .04, -.12), (s * 1.0, .04, .02), (s * 1.16, .035, -.12)])
# ---------- Windtempel ----------
def sk_platz(k):                                                        # Vorplatz des Windtempels, Radius 5,4: flaches Pflaster in Ringen, Windrose aus Bronze, darüber schwebende Kristalle
    k.ao = .5
    for j, (r, n) in enumerate(((2.75, 22), (3.35, 27), (3.95, 32), (4.55, 36), (5.1, 40))):
        for i in range(n):
            a = (i + .5 * (j % 2)) / n * TAU
            if k.R() < (0, .03, .08, .2, .45)[j]: continue
            k.box(pal(k, MARM) if (i + j) % 5 else 0x8fb9b6, (math.sin(a) * r, -.06, math.cos(a) * r), (TAU * r / n - .035, .1 + k.R(0, .015), .56), (k.R(-.012, .012), a, k.R(-.012, .012)), b=.015)
    for i in range(8):
        a = i / 8 * TAU; l = 4.9 if i % 2 == 0 else 4.0
        with k.at((math.sin(a) * 2.45, .045, math.cos(a) * 2.45), a): k.add([(-.16, 0, 0), (.16, 0, 0), (0, .012, l - 2.45), (0, .02, .0)], [(0, 2, 3), (3, 2, 1)], 0xe3b548 if i % 2 == 0 else BRONZ)
    for i in range(6):
        a = (i + .5) / 6 * TAU; y = 2.7 + .5 * (i % 2); p = (math.sin(a) * 4.0, y, math.cos(a) * 4.0); kristall(k, p, .85, .17, .12 * math.cos(a), -.12 * math.sin(a)); k.cone(BLAU2, p, .14, .45, 6, (PI, 0, 0)); [k.box(0xe3b548, (p[0] + math.sin(b) * .32, y + .22, p[2] + math.cos(b) * .32), (.2, .035, .04), (0, b, 0), b=0) for b in [q / 6 * TAU for q in range(6)]]
    gruen(k, [(math.sin(a) * 5.2, 0, math.cos(a) * 5.2) for a in [i / 14 * TAU + .1 for i in range(14)]])
def pwind(k):                                                           # Windtempel in der Mitte, 4,5 × 4,5, eroberbar: Rundtempel, schwebender Kristall, Windrad auf der Kuppel, Banner in Spielerfarbe
    k.ao = 1.3; GO = 0xe3b548
    for j in range(3): r = 2.3 - j * .3; k.cyl(MARM[(1, 0, 1)[j]], (0, j * .2 - .06, 0), r, .22, 28, .985, b=.03); [k.box(MARM[2], (math.sin(a) * (r - .03), j * .2 + .0, math.cos(a) * (r - .03)), (.03, .15, .04), (0, a, 0), b=0) for a in [i / 20 * TAU + j * .15 for i in range(20)]]
    k.cyl(0x7fb6b8, (0, .55, 0), 1.35, .05, 24); [k.box(GO, (math.sin(a) * .85, .59, math.cos(a) * .85), (.05, .025, .85), (0, a, 0), b=0) for a in [i / 8 * TAU for i in range(8)]]; k.cyl(GO, (0, .59, 0), .38, .03, 16); k.cyl(MARM[1], (0, .58, 0), .42, .3, 14, .78); k.cyl(GO, (0, .88, 0), .36, .07, 14, 1.2)
    for i in range(8): a = (i + .5) / 8 * TAU; saeule(k, (math.sin(a) * 1.52, .54, math.cos(a) * 1.52), 2.15, .165, False, a, True)
    k.cyl(MARM[1], (0, 3.12, 0), 1.86, .22, 28, 1.02); k.cyl(GO, (0, 3.33, 0), 1.84, .07, 28); k.cyl(MARM[0], (0, 3.4, 0), 1.95, .13, 28, .97); [k.box(MARM[2], (math.sin(a) * 1.84, 3.15, math.cos(a) * 1.84), (.13, .15, .08), (0, a, 0), b=.01) for a in [i / 24 * TAU for i in range(24)]]
    dome(k, (0, 3.52, 0), 1.62, 1.25, 0x4fa7ab, 0x3c8d95, 20, 6); [k.tube(GO, [(math.sin(a) * 1.64 * math.cos(t), 3.52 + 1.27 * math.sin(t), math.cos(a) * 1.64 * math.cos(t)) for t in [j / 5 * PI / 2 * .93 for j in range(6)]], .032, 5) for a in [(i + .5) / 8 * TAU for i in range(8)]]; k.cyl(MARM[1], (0, 4.68, 0), .3, .3, 12, .85); k.cyl(GO, (0, 4.96, 0), .34, .07, 12)
    with k.part('rotor', (0, 5.05, 0), [0, 1.3, 0]):
        k.rod(BRONZ, (0, 0, 0), (0, .95, 0), .05, 8); k.ball(GO, (0, 1.0, 0), .12, 1)
        for i in range(6):
            with k.at((0, .5, 0), i / 6 * TAU): k.rod(BRONZ, (0, .05, 0), (.62, .05, 0), .022, 5); k.add([(.5, -.3, .02), (1.02, -.2, .2), (1.02, .34, .2), (.5, .4, .02), (.72, .05, .2)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (4, 1, 0), (4, 2, 1), (4, 3, 2), (4, 0, 3)], T, 't')
    with k.part('kern', (0, 1.75, 0), [0, .7, 0]): kristall(k, (0, -.1, 0), .85, .24); k.cone(BLAU2, (0, -.1, 0), .24, .42, 6, (PI, 0, 0)); [k.box(GO, (math.sin(a) * .5, .1, math.cos(a) * .5), (.3, .04, .05), (0, a, .3), b=0) for a in [i / 8 * TAU for i in range(8)]]
    steps(k, (0, 0, 2.05), 1.1, 3, MARM[1], 0, .16, .19); [k.box(MARM[2], (s * .7, 0, 2.2), (.22, .62, .5), b=.03) for s in (1, -1)]; [(k.cyl(GO, (s * .7, .62, 2.2), .1, .1, 10, 1.7), k.ball(HELL, (s * .7, .78, 2.2), .1, 1, m='g')) for s in (1, -1)]
    [hang(k, (math.sin(a) * 1.93, 3.1, math.cos(a) * 1.93), .52, 1.5, a, GO, 3) for a in (0, PI / 2, PI, -PI / 2)]; [standard(k, (s * 1.95, .1, 1.15), 2.6, .5, 1.0) for s in (1, -1)]; [vine(k, (math.sin(a) * 1.72, 2.6, math.cos(a) * 1.72), 1.5, a, 8) for a in (2.0, 3.5, 5.1)]; moss(k, [((1.9, .15, -.9), .22), ((-1.8, .16, -1.0), .24), ((-1.6, .35, 1.0), .18)]); gruen(k, [(math.sin(a) * 2.3, 0, math.cos(a) * 2.3) for a in (.6, 1.3, 2.3, 3.4, 4.2, 5.4)])
ALL = {'sk_ruin': sk_ruin, 'sk_arch': sk_arch, 'sk_col': sk_col, 'sk_statue': sk_statue, 'sk_kris': sk_kris, 'sk_hof': sk_hof, **{f'sk_fels{i}': sk_fels(i) for i in range(4)}, 'sk_wurz0': sk_wurz(0), 'sk_wurz1': sk_wurz(1), 'sk_krist0': sk_krist(0), 'sk_krist1': sk_krist(1), 'sk_rand0': sk_rand(0), 'sk_rand1': sk_rand(1), 'sk_steg': sk_steg, 'sk_kopf': sk_kopf, **{f'sk_treib{i}': sk_treib(i) for i in range(3)}, **{f'sk_fern{i}': sk_fern(i) for i in range(3)}, 'sk_vogel': sk_vogel, 'sk_platz': sk_platz, 'pwind': pwind}
