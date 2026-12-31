# Bauwerke und Schmuck der Karten Gezeiteninsel (kt_), Lawinenpass (kl_), Stauseetal (kd_) und Verlassene Zitadelle (kz_, pburg) → karten3.glb. Lage: js/maps_c.js, Bild: js/mapview_c.js.
# Zelle 1,5, Vorderseite +z. Mauerstücke und Staumauer liegen entlang x. Was auf begehbaren Zellen liegt (Dammpflaster, Geröll, Schwemmholz), bleibt flach.
from common import *
from karten1 import stein, voll, pal, moss, vine, courses, fahne, MOSS, MOSS2
from settle import waterwheel
GRAN = (0x9a958c, 0xb4aea2, 0x827d75, 0xa79f90); SAND = (0xb9a988, 0xcbbd9c, 0x9d8e70, 0xaea084); BURG = (0x948b7d, 0xaaa08f, 0x7b7368, 0x9f9788); SLATE, SLATE2 = 0x4c5a68, 0x67788a; TILE, TILE2 = 0xa8553a, 0xc2714c; WET, KELP, WASH = 0x5e6156, 0x4d5a30, 0x8d8068; BERG = (0x767d88, 0x8d949f, 0x626975, 0x9a9fa6); DUNKEL = 0x1d1815
def rund(k, r, h, L, y=0., top=None, row=.34, w=.6, t=.12, taper=0.):
    """Rundmauer aus einzelnen Quadern, top(a) = Höhe dort, taper = verjüngt sich nach oben"""
    m = max(1, round(h / row)); row = h / m; n = max(6, round(TAU * r / w))
    for j in range(m):
        q = r - taper * j / m; b = TAU * q / n
        for i in range(n):
            a = (i + (.5 if j % 2 else 0)) / n * TAU
            if top and (j + .7) * row > top(a): continue
            with k.at((0, y + j * row, 0), a): stein(k, pal(k, L), 0, 0, q - .1, b - .015, row - .015, t + k.R(-.03, .03), 1, .035)
def zinnen(k, r, y, n, L, s=.3, h=.34, skip=0.): [k.box(pal(k, L), (math.sin(a) * r, y, math.cos(a) * r), (s * 1.3, h, s), (0, a, 0), b=.03) for a in [(i + .5) / n * TAU for i in range(n)] if k.R() >= skip]
def geroell(k, P, L, n=8): [k.rock(pal(k, L), (x + k.R(-r, r), y - .05, z + k.R(-r, r)), k.R(.1, .26), 8) for x, y, z, r in P for _ in range(n)]
def fenster(k, p, w=.2, h=.44, ry=0, c=DUNKEL, rahmen=None):
    """Rundbogenfenster mit Gewände"""
    with k.at(p, ry):
        k.box(c, (0, 0, .0), (w, h - w * .4, .05), b=0); k.cyl(c, (0, h - w * .4, -.025), w / 2, .05, 10, 1, (PI / 2, 0, 0))
        if rahmen: [k.box(rahmen, (s * (w / 2 + .035), -.02, .02), (.07, h - w * .3, .08), b=.01) for s in (1, -1)]; k.box(rahmen, (0, -.08, .03), (w + .2, .07, .12), b=.01); [k.box(rahmen, (math.sin(a) * (w / 2 + .04), h - w * .4 + math.cos(a) * (w / 2 + .04) - .035, .02), (.085, .08, .08), (0, 0, -a), b=.01) for a in (-1.1, -.55, 0, .55, 1.1)]
def spitz(k, p, w, h, c=SLATE, c2=SLATE2, rows=8, d=None):
    """Steiler Helm aus Schieferreihen über einem Viereck"""
    d = d or w
    with k.at(p):
        for j in range(rows):
            u, v = 1 - j / rows, 1 - (j + 1) / rows; y0, y1 = h * j / rows - .02, h * (j + 1) / rows; a, b = u * 1.05, max(.02, v * .98)
            V = [(sx * q * w / 2, y, sz * q * d / 2) for y, q in ((y0, a), (y1, b)) for sx, sz in ((-1, 1), (1, 1), (1, -1), (-1, -1))]; k.add(V, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (3, 2, 1, 0)], mix(c, c2, k.R()), jit=.08)
        k.rod(IRON, (0, h - .05, 0), (0, h + .42, 0), .025, 5); k.ball(GOLD, (0, h + .1, 0), .06, 1)
def kreuz(k, p, h=1., c=WOOD, ry=0, d=.09):
    with k.at(p, ry): k.box(c, (0, 0, 0), (d, h, d), b=.015); k.box(c, (0, h * .64, 0), (h * .56, d, d * .9), b=.015)
def haus(k, p, w, d, h, rh, ry=0, wall=0xe0d3b6, dach='slate', balken=DARK, licht=True):
    """Kleines Haus: Steinsockel, Fachwerk, Tür, Fenster, Schornstein"""
    with k.at(p, ry):
        k.box(pal(k, GRAN), (0, -.3, 0), (w + .06, .42, d + .06), b=.02); frame(k, (0, .1, 0), w, h, d, wall, balken, 2, k.R() < .6, 0, True); roof(k, dach, (0, h + .1, 0), w, d, rh, .12)
        door(k, (-w * .2, .1, d / 2 + .02), 0, .2, .38); window(k, (w * .22, .3, d / 2 + .02), 0, .16, .18, licht); window(k, (w / 2 + .02, .32, 0), PI / 2, .15, .17, licht); chimney(k, (w * .28, h + .1 + rh * .35, -d * .18), .4, pal(k, GRAN), .15, True)
# ---------- Gezeiteninsel ----------
def kt_mount(k):                                                        # Klosterberg, 9 × 9: Ringmauer am Wasser, Gassen, darüber die Abtei mit Vierungsturm
    k.ao = 1.6; R = k.R
    for r, y, h, n in ((4.35, -.5, 1.0, 17), (3.75, .3, 1.15, 15), (3.0, 1.2, 1.25, 13), (2.25, 2.2, 1.1, 12)):
        V = [(math.sin((i + R(-.18, .18)) / n * TAU), math.cos((i + R(-.18, .18)) / n * TAU)) for i in range(n)]; A = [R(.95, 1.02) for _ in V]; B = [q * R(.86, .93) for q in A]
        k.add([(x * r * q, y, z * r * q) for (x, z), q in zip(V, A)] + [(x * r * q, y + h, z * r * q) for (x, z), q in zip(V, B)], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(range(n, 2 * n))], mix(0x837a6b, 0x9a9080, R()), jit=.1)
    for i in range(46):                                                 # Felsblöcke und Buschwerk an den Hängen
        a, q = R(0, TAU), R(0, 1); r = 4.1 - q * 2.0; y = .1 + q * 2.3
        if abs(math.sin(a)) < .3 and math.cos(a) > 0: continue
        k.rock(pal(k, (0x837a6b, 0x9a9080, 0x6f6759)), (math.sin(a) * r, y - .2, math.cos(a) * r), (R(.25, .5), R(.3, .7), R(.25, .45)), 11)
        if i % 3 == 0: k.blob(mix(0x5f7a3a, 0x86a04c, R()), (math.sin(a + .12) * r, y + .22, math.cos(a + .12) * r), (R(.2, .36), R(.16, .3), R(.2, .34)), 1, .16)
    for i in range(26):                                                 # Ringmauer mit Zinnen und Türmen
        a = (i + .5) / 26 * TAU
        if abs(math.sin(a)) < .15 and math.cos(a) > 0: continue
        with k.at((math.sin(a) * 4.12, 0, math.cos(a) * 4.12), a):
            k.box(tint(SAND[2], .85), (0, -.4, -.02), (1.05, 1.42, .26), b=0); [stein(k, pal(k, SAND), x, j * .24 - .1, .06, .34, .23, .1) for j in range(4) for x in (-.36 + (j % 2) * .1, 0 + (j % 2) * .1, .36 - (j % 2) * .16)]; k.box(SAND[1], (0, .98, .03), (1.04, .08, .4), b=.02); [k.box(pal(k, SAND), (x, 1.05, .12), (.2, .2, .16), b=.02) for x in (-.36, 0, .36)]
    for a in (.95, 2.2, 3.5, 4.4, 5.35):
        with k.at((math.sin(a) * 4.08, -.4, math.cos(a) * 4.08)): rund(k, .52, 1.9, SAND, 0, None, .27, .36, .08, .08); k.cyl(tint(SAND[2], .8), (0, 0, 0), .44, 1.9, 10); k.cyl(SAND[1], (0, 1.86, 0), .58, .1, 12, 1.04); conic(k, SLATE, SLATE2, (0, 1.95, 0), .66, .85, 12, 5); slit(k, (0, 1.1, .5), 0, .3)
    with k.at((0, 0, 4.0)):                                             # Tor mit zwei Rundtürmen und Fallgitter
        for s in (1, -1):
            with k.at((s * .72, -.4, 0)): rund(k, .42, 2.1, SAND, 0, None, .28, .34, .08); k.cyl(tint(SAND[2], .8), (0, 0, 0), .36, 2.1, 10); zinnen(k, .38, 2.1, 7, SAND, .16, .18); slit(k, (0, 1.4, .41), 0, .28)
        k.box(SAND[3], (0, .85, 0), (1.0, .75, .5), b=.03); k.box(DUNKEL, (0, -.1, .2), (.72, .98, .1), b=0); [k.rod(IRON, (x, .35, .27), (x, .9, .27), .02, 4) for x in (-.27, -.09, .09, .27)]; k.rod(IRON, (-.35, .62, .27), (.35, .62, .27), .02, 4); [k.box(pal(k, SAND), (x, 1.6, .12), (.16, .17, .2), b=.02) for x in (-.36, -.12, .12, .36)]
    P = [(math.sin(a) * r, y, math.cos(a) * r) for a, r, y in ((0, 3.7, .12), (.32, 3.42, .35), (.8, 3.2, .7), (1.35, 3.05, 1.02), (1.9, 2.9, 1.3), (2.5, 2.75, 1.6), (3.1, 2.6, 1.9), (3.8, 2.45, 2.2), (4.5, 2.35, 2.5), (5.2, 2.25, 2.85), (5.9, 2.1, 3.12))]
    for i in range(len(P) - 1):                                         # Gasse windet sich hinauf
        (x0, y0, z0), (x1, y1, z1) = P[i], P[i + 1]
        for j in range(6): t = j / 6; k.box(pal(k, SAND), (x0 + (x1 - x0) * t, y0 + (y1 - y0) * t - .1, z0 + (z1 - z0) * t), (.46, .18, .3), (0, math.atan2(x1 - x0, z1 - z0) + R(-.06, .06), 0), b=.02)
    for a, r, y, w, d, h, rh, c in ((.62, 3.45, .5, .8, .66, .5, .5, 0xe0d3b6), (1.08, 3.35, .72, .74, .62, .62, .46, 0xd6c3a0), (1.62, 3.45, .75, .86, .64, .46, .5, 0xe6dcc4), (2.12, 3.3, .95, .7, .64, .6, .5, 0xd9c8a4), (2.72, 3.4, 1.0, .82, .62, .5, .48, 0xe0d3b6), (3.32, 3.3, 1.15, .74, .66, .62, .5, 0xcfbf9f), (4.0, 3.35, 1.15, .8, .64, .5, .5, 0xe6dcc4), (4.7, 3.3, 1.2, .72, .6, .62, .5, 0xd9c8a4), (5.35, 3.35, .85, .8, .64, .5, .48, 0xe0d3b6), (5.95, 3.3, .62, .66, .6, .52, .46, 0xd6c3a0)): haus(k, (math.sin(a) * r, y, math.cos(a) * r), w, d, h, rh, a, c, 'slate' if k.R() < .6 else 'tile')
    with k.at((0, 3.15, -.1)):                                          # Abtei: Unterbau, Langhaus, Querhaus, Chor, Strebepfeiler
        k.box(SAND[2], (0, -.9, 0), (3.3, 1.1, 2.6), b=.04); courses(k, -1.62, 1.62, .95, 2.62, 0, SAND, None, .24, .3, .5); [k.box(SAND[1], (s * 1.62, -.6, z), (.16, 1.1, .2), (0, 0, s * .12), b=.02) for s in (1, -1) for z in (-1, -.4, .3, .95)]
        k.box(SAND[1], (0, .95, 0), (3.36, .1, 2.68), b=.02); y = 1.02
        k.box(SAND[3], (-.1, y, 0), (2.9, 1.0, .92), b=0); [k.box(pal(k, SAND), (-1.5 + i * .36, y + .04, s * .47), (.33, .94, .04), b=.01) for i in range(8) for s in (1, -1)]
        with k.at((-.1, y + 1.0, 0), PI / 2): roof(k, 'slate', (0, 0, 0), .92, 2.9, .78, .1); [k.add([(-.46, 0, s * 1.44), (.46, 0, s * 1.44), (0, .76, s * 1.44)], [(0, 1, 2), (2, 1, 0)], SAND[1]) for s in (1, -1)]
        for i in range(6):                                              # hohe Fenster und Strebebögen
            x = -1.3 + i * .46
            for s in (1, -1): fenster(k, (x, y + .3, s * .5), .14, .5, 0 if s > 0 else PI, 0x2c3a4c, SAND[1]); k.box(pal(k, SAND), (x + .23, y - .05, s * .98), (.13, .8, .18), b=.02); k.beam(SAND[1], (x + .23, y + .72, s * .95), (x + .23, y + .98, s * .48), .08, .08, 0); k.cone(SAND[1], (x + .23, y + .75, s * .98), .08, .24, 4)
        for s in (1, -1):                                               # niedrige Seitenschiffe, Querhausgiebel mit Rose
            with k.at((-.1, y, s * .72)): k.box(SAND[0], (0, 0, 0), (2.8, .42, .4), b=.02); k.box(SLATE, (0, .46, s * -.02), (2.86, .06, .5), (s * .5, 0, 0), b=.01)
            with k.at((.42, y, s * .78), 0 if s > 0 else PI): k.box(SAND[1], (0, 0, 0), (.86, 1.02, .66), b=.02); k.add([(-.43, 1.0, .34), (.43, 1.0, .34), (0, 1.72, .34)], [(0, 1, 2)], SAND[1]); roof(k, 'slate', (0, 1.0, 0), .86, .66, .74, .08); k.cyl(0x2c3a4c, (0, .84, .33), .2, .03, 12, 1, (PI / 2, 0, 0)); [k.rod(SAND[1], (0, .84, .37), (math.sin(a) * .2, .84 + math.cos(a) * .2, .37), .014, 4) for a in [i / 8 * TAU for i in range(8)]]; fenster(k, (0, .12, .345), .24, .46, 0, WOOD2, SAND[1])
        k.cyl(SAND[3], (1.38, y, 0), .46, .98, 9, 1); conic(k, SLATE, SLATE2, (1.38, y + .98, 0), .52, .55, 9, 4); [fenster(k, (1.38 + math.sin(a) * .45, y + .3, math.cos(a) * .45), .12, .44, a, 0x2c3a4c, SAND[1]) for a in (.7, 1.57, 2.44)]
        with k.at((.42, y + .8, 0)):                                    # Vierungsturm, Glockenstube, Helm mit goldener Figur
            for j in range(9): [k.box(pal(k, SAND), (0 if ax else sx * .4, j * .21, sx * .4 if ax else 0), (.86, .2, .1) if ax else (.1, .2, .86), b=.012) for ax in (0, 1) for sx in (1, -1)]
            k.box(tint(SAND[2], .8), (0, 0, 0), (.78, 1.9, .78), b=0); [fenster(k, (math.sin(a) * .455, 1.15, math.cos(a) * .455), .15, .52, a, DUNKEL, SAND[1]) for a in (0, PI / 2, PI, -PI / 2)]; k.box(SAND[1], (0, 1.9, 0), (1.04, .1, 1.04), b=.02); [k.cone(SAND[1], (sx * .45, 2.0, sz * .45), .1, .5, 4) for sx in (1, -1) for sz in (1, -1)]; spitz(k, (0, 1.98, 0), .86, 2.3, SLATE, SLATE2, 10); k.ball(GOLD, (0, 4.72, 0), .07, 1); k.rod(GOLD, (0, 4.7, 0), (0, 4.95, 0), .045, 6, .5); [k.tri(GOLD, [(0, 4.88, 0), (s * .24, 5.02, -.04), (s * .06, 4.74, 0)]) for s in (1, -1)]
    k.mark('fire', (.7, 1.9, 4.1)); torch(k, (.36, .1, 4.42), .8); torch(k, (-.36, .1, 4.42), .8)
    for a in R(0, 1), 2, 4.2, 5: k.blob(mix(0x5f7a3a, 0x86a04c, R()), (math.sin(a) * 2.6, 2.9, math.cos(a) * 2.5), (.4, .42, .4), 1, .15)
    geroell(k, [(math.sin(a) * 4.25, 0, math.cos(a) * 4.25, .16) for a in (.7, 1.6, 2.7, 3.9, 5, 5.9)], (WET, 0x6f6759, 0x837a6b), 4)
def steg(k, a, b, y, w=.6): 
    L = math.dist(a, b); n = max(2, round(L / .16)); ry = math.atan2(b[0] - a[0], b[1] - a[1]); [k.box(mix(WASH, WOOD2, k.R()), (a[0] + (b[0] - a[0]) * (i + .5) / n, y + k.R(-.01, .01), a[1] + (b[1] - a[1]) * (i + .5) / n), (w, .04, .14), (0, ry + k.R(-.04, .04), 0), b=0) for i in range(n)]
def boot(k, p, ry=0, s=1., rz=0, c=0x5f7f8c):
    """Ruderboot: Planken in Klinkerart, Duchten, Riemen"""
    with k.at(p, ry, s, 0, rz):
        S = [(-.95, .1, .16), (-.6, .3, .05), (0, .38, 0), (.55, .28, .05), (.98, .04, .22)]
        for i in range(4):
            (z0, w0, y0), (z1, w1, y1) = S[i], S[i + 1]
            for q in (1, -1):
                for j in range(3): f = lambda w, y, u: (q * w * (.35 + .65 * (u / 3) ** .6), y + .34 * u / 3); a, b, d, e = f(w0, y0, j), f(w1, y1, j), f(w1, y1, j + 1), f(w0, y0, j + 1); k.add([(a[0], a[1], z0), (b[0], b[1], z1), (d[0] + q * .015, d[1], z1), (e[0] + q * .015, e[1], z0)], [(0, 1, 2, 3), (3, 2, 1, 0)], c if j == 2 else mix(WOOD2, WASH, k.R()), jit=.08)
            k.add([(-w0 * .35, y0, z0), (w0 * .35, y0, z0), (w1 * .35, y1, z1), (-w1 * .35, y1, z1)], [(0, 3, 2, 1), (0, 1, 2, 3)], WOOD)
        [k.box(WOOD2, (0, .24, z), (.6, .035, .13), b=0) for z in (-.4, .2)]; [k.rod(0xb9a27a, (s2 * .16, .3, -.75), (s2 * .22, .33, .8), .018, 5) for s2 in (1, -1)]
def kt_hut(k):                                                          # Fischerhütte auf Pfählen, 3 × 3: Netze, Räucherrahmen, Boot
    k.ao = .7; [k.rod(mix(WOOD, WASH, .4), (x, -.4, z), (x + k.R(-.03, .03), .62, z), .06, 6) for x in (-1.0, -.1, .8) for z in (-1.05, -.25, .5)]; steg(k, (-1.15, -.28), (.95, -.28), .58, 1.75); steg(k, (.95, -.1), (1.35, .9), .4, .5); [k.box(mix(WASH, WOOD2, k.R()), (1.32 , .3 - i * .1, .98 + i * .1), (.5, .035, .12), b=0) for i in range(4)]
    with k.at((-.25, .6, -.35)):
        logs(k, (0, 0, 0), 1.35, .62, 1.05, .06, mix(WOOD, WASH, .35)); k.box(mix(WOOD2, WASH, .5), (0, 0, 0), (1.2, .64, .92), b=0); roof(k, 'thatch', (0, .62, 0), 1.35, 1.05, .62, .2); door(k, (-.2, 0, .56), 0, .26, .46); window(k, (.35, .24, .56), 0, .18, .18); window(k, (.7, .24, 0), PI / 2, .18, .18); k.cyl(STONE3, (.4, .75, -.3), .09, .55, 7); buckler(k, (.02, .46, .58), .1, 0xc0502e, 0xeee6d2)
    for x0, z0, x1, z1 in ((-1.3, 1.25, -.2, 1.3), ):                   # Netz zum Trocknen
        k.rod(WOOD, (x0, 0, z0), (x0, 1.0, z0), .03, 5); k.rod(WOOD, (x1, 0, z1), (x1, 1.0, z1), .03, 5); k.rod(ROPE, (x0, .95, z0), (x1, .95, z1), .012, 4)
        for i in range(9): x = x0 + (x1 - x0) * i / 8; k.rod(0x9fae9a, (x, .94, z0), (x + k.R(-.05, .05), .18 + abs(i - 4) * .05, z0 + .05), .007, 3)
        for j in range(5): k.rod(0x9fae9a, (x0, .84 - j * .15, z0), (x1, .84 - j * .15, z0 + .03), .007, 3)
        [k.ball(0xc0502e, (x0 + (x1 - x0) * i / 6, .2 + abs(i - 3) * .05, z0 + .06), .035, 0) for i in range(7)]
    boot(k, (.75, .02, 1.0), 1.25, .78, .16); barrel(k, (1.25, 0, -.8), .8); barrel(k, (1.2, 0, -.45), .7); [k.rod(0xa8b4b8, (1.0 + i * .08, .98, -1.15), (1.0 + i * .08, .8, -1.15), .022, 5, .4) for i in range(5)]; k.rod(WOOD, (.95, 0, -1.15), (.95, 1.0, -1.15), .025, 5); k.rod(WOOD, (1.4, 0, -1.15), (1.4, 1.0, -1.15), .025, 5); k.rod(WOOD, (.92, .98, -1.15), (1.43, .98, -1.15), .018, 4); geroell(k, [(-1.2, 0, .9, .2), (1.2, 0, .2, .15)], (WET, WASH), 4)
def kt_light(k):                                                        # Leuchtturm, 3 × 3, 6 hoch: Feuerkorb unter Kupferhaube
    k.ao = 1.; k.cyl(tint(GRAN[2], .9), (0, -.3, 0), 1.35, .55, 12, .92, b=.05); [k.rock(pal(k, GRAN), (math.sin(a) * 1.28, -.1, math.cos(a) * 1.28), k.R(.18, .34), 10) for a in [i / 11 * TAU + k.R(-.1, .1) for i in range(11)]]
    L = (0xe6e0d2, 0xf0ebdf, 0xd8d0be); rund(k, .92, 4.1, L, .2, None, .34, .42, .08, .32); k.cyl(tint(L[2], .85), (0, .2, 0), .84, 4.1, 12, .64)
    for y in (1.35, 2.75): rund(k, .93 - .078 * (y - .2), .5, (0xa8432f, 0xb95238), y, None, .25, .42, .11, .03)
    door(k, (0, .25, .94), 0, .34, .66, 'plank', WOOD2); [fenster(k, (math.sin(a) * (.9 - y * .075), y, math.cos(a) * (.9 - y * .075)), .15, .32, a, 0xffd890, GRAN[1]) for a, y in ((.1, 2.05), (1.9, 1.3), (3.4, 2.4), (4.7, 3.4), (.4, 3.5))]; steps(k, (0, .0, 1.15), .5, 3, GRAN[1])
    k.cyl(GRAN[1], (0, 4.3, 0), .7, .12, 12, 1.12, b=.02); [k.rod(IRON, (math.sin(a) * .72, 4.42, math.cos(a) * .72), (math.sin(a) * .72, 4.72, math.cos(a) * .72), .014, 4) for a in [i / 12 * TAU for i in range(12)]]; k.tube(IRON, [(math.sin(a) * .72, 4.72, math.cos(a) * .72) for a in [i / 12 * TAU for i in range(13)]], .016, 4)
    [k.rod(COPPER, (math.sin(a) * .4, 4.42, math.cos(a) * .4), (math.sin(a) * .4, 5.1, math.cos(a) * .4), .03, 5) for a in [i / 6 * TAU for i in range(6)]]; k.cyl(IRON, (0, 4.42, 0), .2, .2, 8, 1.35); k.ball(EMBER, (0, 4.72, 0), .2, 1, .15, m='g'); k.cone(0xffc85a, (0, 4.75, 0), .13, .34, 7, m='g'); conic(k, VERDI, COPPER, (0, 5.08, 0), .56, .5, 10, 4); k.rod(IRON, (0, 5.5, 0), (0, 5.95, 0), .02, 4); k.mark('fire', (0, 4.7, 0)); rail(k, (-1.0, 1.1), (-1.3, .4), WOOD)
def kt_way(v):
    def f(k):                                                           # Dammpflaster, 1,5 lang (x), 3,5 breit: große Platten, an den Rändern Steinpackung und Tang
        k.ao = .12
        for i in range(4):
            for j in range(6): w = .56 + k.R(-.03, .03); k.box(pal(k, SAND + (WASH,)), (-.57 + i * .38 + k.R(-.015, .015), -.13 + k.R(0, .025), -1.25 + j * .5 + (.12 if i % 2 else -.1) + k.R(-.02, .02)), (.37, .16, w - .08), (k.R(-.02, .02), k.R(-.03, .03), k.R(-.02, .02)), b=.03)
        for s in (1, -1):
            for i in range(8): r = k.R(.16, .3); k.rock(pal(k, (WET, 0x7a7362, 0x6b6557)), (k.R(-.72, .72), -.42 + k.R(-.05, .1), s * k.R(1.62, 1.95)), (r, r * 1.1, r), 9)
            for i in range(3): k.blob(mix(KELP, 0x6f7a3c, k.R()), (k.R(-.7, .7), -.22, s * k.R(1.7, 2.0)), (k.R(.12, .24), .04, k.R(.1, .2)), 1, .2)
    return f
def kt_pole(k):                                                         # Seezeichen am Damm: Pfahl mit Muscheln, Wassermarke und Laterne
    k.ao = .3; k.cyl(mix(WOOD, WET, .4), (0, -.7, 0), .11, 2.2, 8, .8); k.cyl(KELP, (0, -.6, 0), .13, .62, 8, .96); [k.ball(0xd8d4c4, (math.sin(a) * .12, y, math.cos(a) * .12), .03, 0) for a, y in ((.3, -.1), (1.4, -.2), (2.6, 0), (3.9, -.15), (5.2, -.05), (4.5, -.25))]; [k.cyl(c, (0, y, 0), .112, .12, 8) for y, c in ((.45, 0xf0ebdf), (.6, 0xa8432f), (.75, 0xf0ebdf))]
    k.beam(WOOD, (0, 1.38, 0), (.34, 1.38, 0), .05, .05, 0); k.beam(WOOD, (0, 1.18, 0), (.22, 1.36, 0), .04, .04, 0); lantern(k, (.32, 1.08, 0), .9)
def kt_wreck(k):                                                        # Gestrandetes Schiff im Watt: Spanten, Kiel, gebrochener Mast; Flut reicht bis an die Bordwand
    k.ao = .9; W1, W2 = 0x544634, 0x6d5c46
    with k.at((0, -.55, 0), 0, 1, 0, .3):
        S = [(-2.6, .5, .35), (-1.9, .82, .1), (-1.0, 1.0, 0), (0, 1.05, 0), (1.0, .95, 0), (1.9, .66, .12), (2.6, .2, .5)]; f = lambda w, y, u, s: (s * w * math.sin(u * PI / 2) ** .75, y + (1.5 - y) * u ** 1.6); k.beam(W1, (0, -.05, -2.6), (0, -.05, 2.6), .16, .2, 0)
        for i in range(6):
            (z0, w0, y0), (z1, w1, y1) = S[i], S[i + 1]
            for s in (1, -1):
                for j in range(6):
                    if (s > 0 and j > 2 and i in (2, 3)) or k.R() < (.32 if j > 3 else .08): continue
                    a, b, c, d = f(w0, y0, j / 6, s), f(w1, y1, j / 6, s), f(w1, y1, (j + 1) / 6, s), f(w0, y0, (j + 1) / 6, s); k.add([(a[0], a[1], z0), (b[0], b[1], z1), (c[0], c[1], z1), (d[0], d[1], z0)], [(0, 1, 2, 3), (3, 2, 1, 0)], mix(W1, W2, k.R()), jit=.12)
        for z, w, y in S[1:6]: [k.tube(W1, [(*f(w * .96, y, u, s), z) for u in (0, .3, .55, .8, 1.12)], .05, 5) for s in (1, -1)]
        k.rod(W2, (0, 0, -.5), (.2, 2.1, -.7), .1, 7, .8); k.rod(W2, (.25, 2.0, -.7), (1.6, .9, -1.1), .08, 6, .6); [k.add([(.3, 1.9, -.72), (1.4, 1.05, -1.05), (1.2, .7 - i * .1, -.98), (.5, 1.2, -.8)], [(0, 1, 2, 3), (3, 2, 1, 0)], 0xb8ad94) for i in range(1)]; [k.box(W2, (0, .95, z), (1.6, .05, .14), (0, k.R(-.1, .1), k.R(-.1, .1)), b=0) for z in (-1.5, -1.2, 1.2, 1.5)]
    [k.blob(mix(KELP, 0x6f7a3c, k.R()), (k.R(-1, 1), -.45, k.R(-2.3, 2.3)), (.3, .07, .22), 1, .2) for _ in range(9)]; [k.box(mix(W1, W2, k.R()), (k.R(-1.7, 1.7), -.5, k.R(-2.3, 2.3)), (k.R(.4, .9), .05, .12), (0, k.R(0, 3), 0), b=0) for _ in range(8)]
def kt_boat(k): k.ao = .3; boot(k, (0, -.5, 0), 0, 1.1, .2, 0x3f6f86); k.rod(ROPE, (0, -.2, .95), (.4, -.42, 1.7), .015, 4); k.rod(IRON, (.4, -.42, 1.7), (.52, -.3, 1.85), .03, 5)
def kt_rocks(k):                                                        # Muschelbank mit Tang im Watt
    k.ao = .4; [k.rock(pal(k, (WET, 0x4f5248, 0x74705f)), (k.R(-.9, .9), -.62, k.R(-.7, .7)), (k.R(.2, .45), k.R(.2, .42), k.R(.2, .4)), 10) for _ in range(9)]; [k.blob(mix(KELP, 0x7c8a42, k.R()), (k.R(-1, 1), -.42, k.R(-.8, .8)), (k.R(.15, .3), .06, k.R(.12, .22)), 1, .2) for _ in range(8)]; [k.ball(k.pick((0x2f3442, 0xd8d4c4)), (k.R(-.8, .8), -.32 + k.R(-.08, .02), k.R(-.6, .6)), .045, 0) for _ in range(22)]
# ---------- Lawinenpass ----------
def eis(k, P): [k.cone(0xcfe4f0, (x, y, z), k.R(.025, .045), l, 5, (PI, 0, 0)) for x, y, z, l in P]
def kl_peak(v):
    def f(k):                                                           # Felszacken mit Schneehauben und Eiszapfen
        k.ao = 1.5; G = (((0, 0, 1.75, 4.6), (1.15, .5, 1.1, 3.0), (-1.2, -.3, 1.2, 3.4), (.2, -1.1, 1.05, 2.5), (-.4, 1.1, .95, 1.9)), ((0, 0, 1.6, 3.5), (-1.1, .6, 1.05, 2.6), (1.2, -.4, 1.1, 2.2), (.4, 1.15, .85, 1.5)), ((-.3, 0, 1.35, 5.4), (.95, .3, 1.0, 3.7), (-1.2, .5, .9, 2.2), (.4, -1.0, .95, 2.6)))[v]
        for x, z, r, h in G:
            n = 8; lx, lz = k.R(-.25, .25) * h * .2, k.R(-.25, .25) * h * .2; Q = [(q, [(math.cos((i + j * .3) / n * TAU) * r * w * k.R(.78, 1.16), math.sin((i + j * .3) / n * TAU) * r * w * k.R(.78, 1.16)) for i in range(n)]) for j, (q, w) in enumerate(((-.1, 1.), (.28, .8), (.56, .56), (.8, .3)))]; V = [(x + a + lx * q, h * q, z + b + lz * q) for q, O in Q for a, b in O] + [(x + lx, h, z + lz)]
            for j in range(3):
                for i in range(n): a, b = j * n + i, j * n + (i + 1) % n; k.add([V[a], V[b], V[b + n], V[a + n]], [(3, 2, 1), (3, 1, 0)], pal(k, BERG), jit=.1)
            for i in range(n): k.add([V[3 * n + i], V[3 * n + (i + 1) % n], V[-1]], [(2, 1, 0)], SNOW, jit=.03)
            for j in (1, 2):                                            # Schnee auf den Bändern
                for i in range(n):
                    if k.R() < .72: a, b = V[j * n + i], V[j * n + (i + 1) % n]; m = [(p + q) / 2 for p, q in zip(a, b)]; k.blob(SNOW, (m[0], m[1] - .06, m[2]), (r * k.R(.2, .32), h * .055, r * k.R(.18, .3)), 1, .12, jit=.02)
            eis(k, [(x + math.cos(a) * r * .72, h * .4, z + math.sin(a) * r * .72, k.R(.2, .5)) for a in [k.R(0, TAU) for _ in range(5)]])
        [k.rock(pal(k, BERG), (math.sin(a) * 2.1, -.1, math.cos(a) * 2.0), k.R(.2, .42), 10) for a in [i / 9 * TAU + k.R(-.2, .2) for i in range(9)]]; [k.blob(SNOW, (math.sin(a) * 1.75, -.08, math.cos(a) * 1.7), (.62, .26, .52), 1, .12, jit=.02) for a in [i / 8 * TAU for i in range(8)]]
    return f
def kl_cross(k): k.ao = .4; [k.rock(pal(k, BERG), (k.R(-.35, .35), -.08, k.R(-.35, .35)), k.R(.18, .32), 10) for _ in range(8)]; kreuz(k, (0, .1, 0), 1.9, 0x6b4c32, 0, .13); k.box(SNOW, (0, 1.42, 0), (1.0, .05, .12), b=.02); k.box(SNOW, (0, 1.99, 0), (.15, .06, .15), b=.02); [k.rod(ROPE, (s * .06, 1.25, 0), (s * .8, .02, .5), .012, 4) for s in (1, -1)]; [k.tri(c, [(.1 + i * .13, 1.18 - i * .19, .06 + i * .08), (.2 + i * .13, 1.03 - i * .19, .12 + i * .08), (.13 + i * .13, .9 - i * .19, .1 + i * .08)]) for i, c in enumerate((0xb5382e, 0xe0b040, 0x3f6f9a, 0x5f8f4a))]
def kl_pole(k): k.ao = .2; k.rod(0xa8432f, (0, -.1, 0), (.04, 1.5, 0), .04, 6); [k.cyl(0xf2f2ee, (.02, y, 0), .043, .16, 6) for y in (.5, .95)]; k.tri(0xe8b83c, [(.04, 1.48, 0), (.42, 1.36, .05), (.04, 1.2, 0)]); k.blob(SNOW, (0, -.02, 0), (.24, .12, .22), 1, .1)
def kl_lump(v):
    def f(k):                                                           # Lawinenschutt: Schneebrocken, darin Felsen und geknickte Stämme
        k.ao = .7; [k.rock(mix(SNOW, 0xc4d6e6, k.R(0, .7)), (k.R(-1.0, 1.0), k.R(-.2, .1), k.R(-1.0, 1.0)), (k.R(.25, .6), k.R(.25, .55), k.R(.25, .55)), 11) for _ in range(13)]; [k.rock(pal(k, BERG), (k.R(-1, 1), .1, k.R(-1, 1)), k.R(.15, .3), 9) for _ in range(4)]
        for i in range(3 if v else 1):
            x, z, a = k.R(-.5, .5), k.R(-.5, .5), k.R(0, TAU); b = (x + math.sin(a) * 1.3, k.R(.7, 1.3), z + math.cos(a) * 1.3); k.rod(BARK, (x, .05, z), b, .11, 7, .6); [k.rod(BARK, (x + (b[0] - x) * t, .05 + (b[1] - .05) * t, z + (b[2] - z) * t), (x + (b[0] - x) * t + k.R(-.35, .35), .3 + b[1] * t, z + (b[2] - z) * t + k.R(-.35, .35)), .03, 4, .4) for t in (.45, .6, .75, .9)]; [k.blob(0x3f5f42, (x + (b[0] - x) * t + k.R(-.2, .2), .2 + b[1] * t, z + (b[2] - z) * t), (.24, .1, .2), 1, .2) for t in (.6, .8)]
    return f
def kl_bridge(k):                                                       # Hängebrücke hoch über dem Pass, entlang x, 12,6 lang: Pfeiler aus Bruchstein, Seile, Bohlen, Gebetsfahnen. Lauffläche an den Enden bei y = 0, in der Mitte 0,9 tiefer
    k.ao = .7; L = 6.3; Y = lambda x: -.9 * (1 - (x / 5.4) ** 2) if abs(x) < 5.4 else 0
    for s in (1, -1):
        masonry(k, (s * 5.75, -2.2, 0), 1.15, 2.25, 1.75, GRAN[0], 26); k.box(GRAN[1], (s * 5.75, 0, 0), (1.25, .12, 1.85), b=.03)
        for z in (.62, -.62): k.box(WOOD, (s * 5.45, .05, z), (.17, 1.75, .17), b=.02); k.box(SNOW, (s * 5.45, 1.8, z), (.22, .08, .22), b=.02); k.rod(ROPE, (s * 5.45, 1.65, z), (s * 6.5, -.3, z * 1.15), .03, 5)
        k.box(WOOD2, (s * 5.45, 1.35, 0), (.14, .14, 1.5), b=.02); k.box(SNOW, (s * 5.45, 1.49, 0), (.16, .06, 1.3), b=.02); lantern(k, (s * 5.3, .9, .62), 1.1)
    X = [-5.4 + i * .27 for i in range(41)]
    for i, x in enumerate(X):
        if i in (13, 27): continue                                      # eine Bohle fehlt
        k.box(mix(WOOD, WOOD2, k.R()), (x, Y(x) - .03, k.R(-.03, .03)), (.22, .06, k.R(1.05, 1.2)), (0, k.R(-.04, .04), math.atan(2 * .9 * x / 5.4 ** 2)), b=.01)
        if i % 4 == 1: k.box(SNOW, (x, Y(x) + .03, k.R(-.3, .3)), (.2, .04, k.R(.3, .6)), b=.02)
    for z in (.6, -.6):
        for y0, dip, r in ((1.6, 1.15, .035), (0, .9, .03)): P = [(x, y0 - dip * (1 - (x / 5.4) ** 2), z) for x in [-5.4 + i * .9 for i in range(13)]]; [k.rod(ROPE, a, b, r, 5) for a, b in zip(P, P[1:])]
        [k.rod(ROPE, (x, Y(x), z), (x, 1.6 - 1.15 * (1 - (x / 5.4) ** 2), z), .014, 4) for x in X[1::3]]
    for i in range(18): x = -5 + i * .59; y = 1.6 - 1.15 * (1 - (x / 5.4) ** 2); c = (0xb5382e, 0xe0b040, 0x3f6f9a, 0x5f8f4a, 0xf0ece0)[i % 5]; k.add([(x, y, .63), (x + .4, y, .63), (x + .38, y - .42, .7), (x + .03, y - .4, .68)], [(0, 1, 2, 3), (3, 2, 1, 0)], c)
def kl_walk(v):
    def f(k):                                                           # Knüppeldamm im Pass, 2,6 breit (x) und 2,2 lang (z), flach und stellenweise verweht
        k.ao = .15
        for i in range(10):
            z = -1.0 + i * .222; w = k.R(1.12, 1.36)
            if (i + v * 4) % 9 == 5: continue
            k.rod(mix(0x6b4c32, 0x8a6a48, k.R()), (-w, .03, z + k.R(-.03, .03)), (w, .03, z + k.R(-.03, .03)), k.R(.085, .11), 6)
        for _ in range(5): k.blob(SNOW, (k.R(-1.1, 1.1), .02, k.R(-1, 1)), (k.R(.15, .4), .1, k.R(.12, .26)), 1, .12)
    return f
def kl_snag(k):                                                         # Lawinenholz: entwurzelter Stamm mit Wurzelteller und Astresten, 3 lang
    k.ao = .5; k.rod(BARK, (-1.4, .1, 0), (1.5, .5, .1), .17, 8, .55); [k.rod(BARK, (-1.4, .1, 0), (-1.65 + k.R(-.15, .1), .1 + math.sin(a) * .62, math.cos(a) * .62), .07, 5, .3) for a in [i / 9 * TAU for i in range(9)]]; k.blob(0x5b4a38, (-1.45, .1, 0), (.16, .42, .42), 1, .2)
    for i in range(13): t = k.R(.25, .95); a = k.R(0, TAU); x = -1.4 + 2.9 * t; k.rod(BARK, (x, .1 + .4 * t, .1 * t), (x + .3, .1 + .4 * t + math.sin(a) * .55, math.cos(a) * .55), .03, 4, .4)
    [k.blob(0x3f5f42, (.6 + i * .2, .5 + k.R(-.1, .2), k.R(-.3, .3)), (.26, .1, .24), 1, .25) for i in range(5)]; [k.blob(SNOW, (x, .32 + x * .12, 0), (.3, .08, .16), 1, .1) for x in (-.6, .2)]
def schneedach(k, w, d, h, rh, over=.2):
    """Dicke Schneeauflage auf einem Satteldach (First entlang z), mit Eiszapfen an der Traufe"""
    a = math.atan2(rh, w / 2)
    for s in (1, -1):
        L = math.hypot(w / 2 + over, rh * (1 + over * 2 / w)); m = 4
        for i in range(m): z = -d / 2 - over * .6 + (i + .5) * (d + over * 1.2) / m; k.box(mix(SNOW, 0xdde8f2, k.R(0, .5)), (s * (w / 4 + over * .4), h + rh * .5 - .02 - over * .1, z), (L * .94, k.R(.13, .19), (d + over * 1.2) / m + .02), (0, 0, -s * a), b=.05)
        eis(k, [(s * (w / 2 + over * .8), h - rh * over * 1.4 / w + .02, k.R(-d / 2, d / 2), k.R(.12, .3)) for _ in range(7)])
def kl_hut(k):                                                          # Säumerhütte, 4,5 × 3: Blockbau auf Steinsockel, Holzstoß, Schlitten
    k.ao = .9; masonry(k, (-.35, -.3, -.15), 2.5, .75, 1.95, GRAN[0], 26); logs(k, (-.35, .45, -.15), 2.4, .8, 1.85, .085, 0x7a5638); k.box(0x5f442e, (-.35, .4, -.15), (2.25, .85, 1.7), b=0)
    with k.at((-.35, 0, -.15), PI / 2): roof(k, 'shingle', (0, 1.25, 0), 1.85, 2.4, .8, .28); schneedach(k, 1.85, 2.4, 1.25, .8, .28); [k.add([(-.9, 1.25, s * 1.18), (.9, 1.25, s * 1.18), (0, 2.02, s * 1.18)], [(0, 1, 2), (2, 1, 0)], 0x6b4c32) for s in (1, -1)]
    door(k, (-.7, .45, .83), 0, .4, .64, 'plank', WOOD2); steps(k, (-.7, 0, 1.05), .6, 4, GRAN[1], 0, .13, .11); [window(k, (x, .72, .82), 0, .26, .26, True, 0xa8432f) for x in (.1, .5)]; window(k, (.89, .72, -.15), PI / 2, .26, .26, True, 0xa8432f); masonry(k, (.45, 1.3, -.55), .36, 1.15, .36, GRAN[2], 8); k.box(SNOW, (.45, 2.45, -.55), (.42, .08, .42), b=.03); k.mark('smoke', (.45, 2.5, -.55))
    pile(k, (1.45, 0, -.6), 4, 5, .9, .08, 0); k.box(SNOW, (1.45, .58, -.6), (.95, .1, .5), b=.04); [k.tube(WOOD2, [(1.2 + s * .15, .32, 1.25), (1.2 + s * .15, .06, 1.12), (1.2 + s * .15, .04, .3)], .022, 5) for s in (1, -1)]; [k.box(WOOD2, (1.2, .17, .4 + i * .16), (.42, .03, .1), b=0) for i in range(5)]; sack(k, (1.2, .18, .55)); rail(k, (-2.0, 1.25), (-1.15, 1.25)); [k.blob(SNOW, (x, -.05, z), (w, .26, w * .8), 1, .1, jit=.02) for x, z, w in ((-1.9, .5, .4), (-1.8, -.9, .5), (.4, 1.2, .35), (1.9, .3, .35), (0, -1.3, .5))]; lantern(k, (-1.05, 1.0, .9), 1.1)
def kl_chapel(k):                                                       # Bergkapelle, 3 × 4,5: Bruchstein, Glockentürmchen, Eiszapfen
    k.ao = .9; masonry(k, (0, -.3, -.2), 1.75, 1.75, 2.7, 0xc9c4b8, 46); roof(k, 'slate', (0, 1.45, -.2), 1.75, 2.7, 1.15, .18); schneedach(k, 1.75, 2.7, 1.45, 1.15, .18); [k.add([(-.86, 1.45, -.2 + s * 1.34), (.86, 1.45, -.2 + s * 1.34), (0, 2.56, -.2 + s * 1.34)], [(0, 1, 2), (2, 1, 0)], 0xc9c4b8) for s in (1, -1)]
    k.cyl(0xc0bbb0, (0, -.3, -1.55), .72, 1.6, 9); conic(k, SLATE, SLATE2, (0, 1.3, -1.55), .82, .6, 9, 4); door(k, (0, 0, 1.17), 0, .44, .8, 'plank', 0x7a4630); [k.box(GRAN[1], (s * .3, 0, 1.18), (.12, .9, .12), b=.02) for s in (1, -1)]; k.box(GRAN[1], (0, .88, 1.18), (.76, .12, .14), b=.02); k.cyl(0x2c3a4c, (0, 1.5, 1.16), .17, .04, 12, 1, (PI / 2, 0, 0)); [fenster(k, (s * .885, .55, z), .18, .56, s * PI / 2, 0x33465c, GRAN[1]) for s in (1, -1) for z in (-1.0, -.2, .6)]
    with k.at((0, 2.3, .75)): [k.box(WOOD, (sx * .22, 0, sz * .22), (.08, .85, .08), b=0) for sx in (1, -1) for sz in (1, -1)]; k.box(GRAN[1], (0, -.1, 0), (.6, .25, .6), b=.02); k.cyl(BRONZE, (0, .38, 0), .15, .22, 9, .5); spitz(k, (0, .82, 0), .72, 1.05, SLATE, SLATE2, 5); k.blob(SNOW, (0, 1.1, 0), (.26, .2, .26), 1, .1)
    kreuz(k, (0, 4.1, .75), .5, GOLD, 0, .05); steps(k, (0, -.02, 1.45), .7, 2, GRAN[1]); [kreuz(k, (x, -.05, z), h, GRAN[0], r, .08) for x, z, h, r in ((1.2, 1.5, .55, .2), (1.25, .7, .48, -.15), (-1.2, 1.35, .52, -.1))]; [k.blob(SNOW, (x, -.06, z), (w, .24, w), 1, .1, jit=.02) for x, z, w in ((-1.15, .3, .36), (1.15, -.7, .4), (-1.1, -1.2, .42), (.7, 1.8, .3))]
# ---------- Stauseetal ----------
def dam_(v):
    def f(k):                                                           # Staumauer, 15,6 lang (x), Talseite +z, 3,1 hoch; in der Mitte das Schleusenwerk. v 0 heil · 1 rissig und leckend · 2 gebrochen
        k.ao = 1.5; H = 3.0; X = 7.8; gap = 2.35 if v == 2 else 0; brk = (lambda x: H if abs(x) > 3.6 else max(.2, (abs(x) - 2.0) * 2.0 + .25 * math.sin(x * 7))) if v == 2 else None
        for s in (1, -1):                                               # zwei Flügel mit geböschter Talseite und Stützpfeilern
            a, b = (s * (gap or 0), s * X); x0, x1 = min(a, b), max(a, b); n = 11; row = H / n
            k.add([(x, y, z) for x in (x0 + (.4 if v == 2 and s > 0 else 0), x1 - (.4 if v == 2 and s < 0 else 0)) for y, z in ((-.6, 1.55), (-.6, -.95), (H * (.98 if v < 2 else .62), -.75), (H * (.98 if v < 2 else .62), .6))], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 3, 7, 4), (3, 2, 6, 7), (2, 1, 5, 6)], tint(GRAN[2], .78))
            for j in range(n):
                y = j * row - .1; zf, zb = 1.5 - .92 * j / n, .8; x = x0 - (.3 if j % 2 else 0)
                while x < x1 - .1:
                    w = k.R(.5, .85); p, q = max(x0, x), min(x1, x + w); m = (p + q) / 2; x += w
                    if q - p < .14 or (brk and y + row * .5 > brk(m)): continue
                    if v == 1 and abs(m - .3 - (y - 1) * .7) < .16 and y > .3: continue                                                          # Riss
                    c = mix(pal(k, GRAN), MOSS2, k.R(0, .3) if j < 4 else 0); stein(k, c, m, y, zf - .12, q - p - .02, row - .015, .13 + k.R(-.03, .05), 1, .04); (j > 5 or v == 2) and stein(k, pal(k, GRAN), m, y, -zb + .06, q - p - .02, row - .015, .13, -1, .04)
            for x in (3.4, 5.3, 7.1):
                with k.at((s * x, 0, 0)): k.add([(sx * .3, y, z) for sx in (-1, 1) for y, z in ((-.5, 2.35), (H - .35, 1.0), (H - .35, .4), (-.5, .4))], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2)], GRAN[2]); [k.box(pal(k, GRAN), (0, i * .37 - .15, 2.1 - i * .185), (.7, .35, .5), b=.04) for i in range(8)]; k.box(GRAN[1], (0, H - .32, .75), (.8, .12, .95), b=.03)
        L = round(X * 2 / .52)
        for i in range(L):                                              # Krone: Deckplatten, Brüstung, Geländer
            x = -X + (i + .5) * X * 2 / L
            if v == 2 and abs(x) < 3.7: continue
            k.box(pal(k, (GRAN[1], GRAN[3])), (x, H - .06, -.08), (.5, .16, 1.75), b=.03); [k.box(pal(k, GRAN), (x, H + .1, z), (.46 if i % 2 else .3, .34 if i % 2 else .2, .2), b=.03) for z in (.68, -.84)]
        for s in (1, -1):                                               # Wärterhäuschen auf den Enden
            with k.at((s * 6.7, H + .08, -.08)): masonry(k, (0, 0, 0), 1.15, .95, 1.15, GRAN[3], 16); spitz(k, (0, .93, 0), 1.5, .95, TILE, TILE2, 5); door(k, (0, 0, .59), 0, .3, .55); window(k, (-s * .59, .4, 0), -s * PI / 2, .22, .24, v == 0)
        if v < 2:                                                       # Schleusenwerk: zwei Pfeiler, Schütztafeln, Windwerk, Speier
            for s in (1, -1): masonry(k, (s * 1.75, -.4, .55), .95, H + 1.0, 2.3, GRAN[1], 40); k.box(GRAN[1], (s * 1.75, H + .6, .55), (1.12, .14, 2.45), b=.03); [k.box(pal(k, GRAN), (s * 1.75 + x, H + .74, .55 + z), (.26, .24, .26), b=.03) for x in (-.36, .36) for z in (-.95, -.3, .35, 1.0)]
            k.box(DUNKEL, (0, -.2, 1.0), (2.6, 2.3, .3), b=0)
            for x in (-.62, .62): [k.box(mix(WOOD, DARK, k.R(.1, .6)), (x, .35 + j * .24, 1.25), (1.12, .22, .12), (0, 0, k.R(-.03, .03) * v), b=.01) for j in range(8) if not (v and x > 0 and j in (2, 3))]; [k.box(IRON, (x + q * .4, .3, 1.33), (.07, 2.0, .04), b=0) for q in (1, -1)]; k.rod(IRON, (x, 2.2, 1.2), (x, H + .95, 1.1), .035, 6)
            k.beam(WOOD, (-1.5, H + 1.15, 1.1), (1.5, H + 1.15, 1.1), .16, .16, 0); [k.beam(WOOD, (s * 1.35, H + .3, 1.1), (s * 1.35, H + 1.2, 1.1), .14, .14, 0) for s in (1, -1)]; [k.cyl(IRON, (x - .05, H + 1.15, 1.32), .3, .07, 14, 1, (0, 0, -PI / 2)) for x in (-.62, .62)]; [k.rod(WOOD2, (-.62, H + 1.15, 1.32), (-.62, H + 1.15 + math.cos(a) * .42, 1.32 + math.sin(a) * .42), .025, 4) for a in [i / 6 * TAU for i in range(6)]]
            k.box(GRAN[1], (0, H - .3, 1.05), (2.6, .3, .5), b=.03); [k.box(GRAN[0], (x, .12, 1.75), (.36, .3, .8), b=.05) for x in (-.62, .62)]
        else:                                                           # Bresche: Zacken der Pfeiler, Trümmer im Durchlass bleiben am Rand
            for s in (1, -1): courses(k, *(sorted((s * 2.1, s * 2.95))), 2.3, 2.1, .4, GRAN, lambda x: 2.3 - k.R(0, .7), .3); [k.rock(pal(k, GRAN), (s * k.R(1.9, 3.3), k.R(-.2, .3), k.R(-1.2, 2.3)), (k.R(.25, .55), k.R(.25, .5), k.R(.25, .5)), 11) for _ in range(12)]; k.beam(mix(WOOD, DARK, .3), (s * 2.2, .1, 1.9), (s * 2.9, 1.7, 1.0), .16, .16, 0)
            [k.box(pal(k, GRAN), (k.R(-1.9, 1.9), -.09, k.R(-1.5, 3.2)), (k.R(.3, .6), .16, k.R(.3, .45)), (k.R(-.1, .1), k.R(0, 3), k.R(-.1, .1)), b=.03) for _ in range(13)]
        if v == 1:                                                      # Risse, Rinnsale
            for x, y in ((.3, 1.0), (1.0, 2.0), (-4.3, 1.2), (4.4, 1.7), (-2.7, .8)): k.tube(DUNKEL, [(x, y, 1.62 - y * .3), (x + .12, y + .3, 1.56 - y * .3), (x - .05, y + .62, 1.46 - y * .3), (x + .16, y + .95, 1.38 - y * .3)], .035, 4); k.add([(x - .1, y, 1.68 - y * .3), (x + .1, y, 1.68 - y * .3), (x + .22, .02, 2.0), (x - .22, .02, 2.0)], [(0, 3, 2, 1), (0, 1, 2, 3)], 0xbfe0ee, jit=0)
        moss(k, [((k.R(-7.4, 7.4) if v < 2 else k.pick((1, -1)) * k.R(3.8, 7.4), k.R(.1, 1.1), 1.55), k.R(.16, .34)) for _ in range(16)]); [vine(k, (s * x, H - .1, .75), k.R(.7, 1.4)) for s in (1, -1) for x in (4.1, 4.6, 5.9, 6.3)]; geroell(k, [(s * x, 0, 2.1, .3) for s in (1, -1) for x in (4.3, 6.2, 7.4)], GRAN, 5)
        [tuft(k, (s * k.R(3.3, 7.4), 0, k.R(1.9, 2.6)), 1.2) for s in (1, -1) for _ in range(6)]
    return f
def kd_mill(k):                                                         # Wassermühle, 4,5 × 3: Bruchsteinsockel, Fachwerk, Rad im Gerinne
    k.ao = 1.; masonry(k, (-.4, -.3, -.1), 2.4, 1.25, 1.95, GRAN[3], 38); frame(k, (-.4, .95, -.1), 2.4, .85, 1.95, 0xe6dcc4, DARK, 3, True, 0, True)
    with k.at((-.4, 0, -.1), PI / 2): roof(k, 'tile', (0, 1.8, 0), 1.95, 2.4, 1.1, .24); [k.add([(-.96, 1.8, s * 1.18), (.96, 1.8, s * 1.18), (0, 2.86, s * 1.18)], [(0, 1, 2), (2, 1, 0)], 0xe6dcc4) for s in (1, -1)]
    door(k, (-.8, 0, .9), 0, .42, .72, 'plank', WOOD2); [window(k, (x, 1.25, .9), 0, .24, .3, True, GREEN) for x in (-1.1, -.4, .3)]; window(k, (.05, .35, .9), 0, .22, .24); masonry(k, (-1.1, 2.1, -.45), .34, 1.05, .34, BRICK, 8); k.mark('smoke', (-1.1, 3.2, -.45))
    with k.at((1.35, .72, -.1), PI / 2): [k.tube(mix(WOOD, DARK, .3), [(math.cos(i / 14 * TAU) * .82, math.sin(i / 14 * TAU) * .82, z) for i in range(15)], .05, 5) for z in (-.2, .2)]; [k.beam(WOOD, (0, 0, z), (math.cos(i / 7 * TAU) * .8, math.sin(i / 7 * TAU) * .8, z), .05, .05, 0) for i in range(7) for z in (-.2, .2)]; [k.box(WOOD2, (math.cos(a) * .84, math.sin(a) * .84 - .1, 0), (.2, .035, .42), (0, 0, a), b=0) for a in [i / 14 * TAU for i in range(14)]]; k.rod(WOOD, (0, 0, -.45), (0, 0, .4), .08, 7)
    k.box(GRAN[2], (1.35, -.25, -.1), (.75, .32, 2.7), b=.03); k.box(0x4f8296, (1.35, .055, -.1), (.52, .03, 2.7), b=0); steg(k, (1.35, -1.45), (1.35, -.75), 1.55, .4); [k.rod(WOOD, (1.35 + s * .16, 0, -1.35), (1.35 + s * .16, 1.55, -1.35), .04, 5) for s in (1, -1)]
    [sack(k, (x, 0, 1.2)) for x in (.35, .6)]; sack(k, (.48, .2, 1.2)); k.cyl(STONE2, (-1.55, 0, 1.15), .32, .12, 14, 1, (.0, 0, 0), b=.02); hayb(k, (-1.85, 0, .4)); barrel(k, (-.25, 0, 1.12), .85); [tuft(k, (k.R(-2, 2), 0, k.R(1.2, 1.4)), 1.) for _ in range(5)]
def kd_barn(k):                                                         # Scheune, 4,5 × 3: offene Tore, Heuboden, Leiterwagen
    k.ao = 1.; k.box(GRAN[2], (-.3, -.25, -.15), (3.1, .4, 2.05), b=.03); [k.box(mix(0x8a5a3a, 0x6e4630, k.R()), (-1.82 + i * .17, .1, s * 1.0 - .15), (.16, 1.35, .05), b=0) for i in range(19) for s in (1, -1) if not (s > 0 and 5 < i < 12)]; [k.box(mix(0x8a5a3a, 0x6e4630, k.R()), (-.3 + s * 1.52, .1, -1.1 + i * .17), (.05, 1.35, .16), b=0) for i in range(12) for s in (1, -1)]; k.box(0x2a1f18, (-.3, .1, -.15), (2.9, 1.3, 1.85), b=0)
    with k.at((-.3, 0, -.15), PI / 2): roof(k, 'thatch', (0, 1.45, 0), 2.05, 3.05, 1.2, .28); [k.add([(-1.0, 1.45, s * 1.5), (1.0, 1.45, s * 1.5), (0, 2.6, s * 1.5)], [(0, 1, 2), (2, 1, 0)], 0x7a4f36) for s in (1, -1)]
    for s in (1, -1):
        with k.at((-.3 + s * .6, .1, .88), s * .9): [k.box(mix(0x9a4a34, 0x84402e, k.R()), (s * (.08 + i * .13), 0, 0), (.12, 1.2, .05), b=0) for i in range(4)]; k.beam(0xe6dcc4, (s * .03, .1, .04), (s * .5, 1.1, .04), .05, .03, 0)
    [k.blob(mix(STRAW, 0xd9b34a, k.R()), (-.3 + k.R(-.5, .5), .12, .7 + k.R(-.1, .3)), (.3, .22, .24), 1, .2) for _ in range(5)]; k.box(STRAW, (-.3, 1.1, .8), (1.0, .25, .3), b=.04); haystack(k, (1.85, 0, -.7), .8); hayb(k, (1.75, 0, .75), .4); fence(k, (-2.1, 1.3), (-1.2, 1.35)); [hayb(k, (x, 0, z), r) for x, z, r in ((1.2, 1.15, .2), (-1.6, 1.12, 1.2))]; ladder(k, (.5, 0, 1.15), (.35, 1.4, .95)); [tuft(k, (k.R(-2, 2), 0, 1.35), 1.) for _ in range(6)]
def kd_stone(k):                                                        # Hochwasserstein: gemeißelte Wellen und Jahresmarken
    k.ao = .4; k.box(GRAN[2], (0, -.15, 0), (.8, .3, .62), b=.05); k.box(GRAN[1], (0, .12, 0), (.52, 1.05, .32), (0, 0, .04), b=.05); k.cyl(GRAN[1], (-.045, 1.16, -.16), .26, .32, 12, 1, (PI / 2, 0, 0)); [k.tube(0x4f6f86, [(-.2 + i * .066, y + (.025 if i % 2 else -.01), .175) for i in range(7)], .016, 4) for y in (.42, .62, .86)]; [k.box(DUNKEL, (.1, y + .05, .172), (.14, .02, .02), b=0) for y in (.42, .62, .86)]; moss(k, [((.1, 1.36, 0), .16), ((-.3, .16, .2), .14)]); [tuft(k, (x, 0, z), 1.) for x, z in ((.45, .3), (-.45, .25), (.3, -.4))]
def kd_spire(k):                                                        # Versunkene Kirche im See: Turm mit Helm ragt aus dem Wasser, das Schiff liegt darunter
    k.ao = 1.2; L = (0xa8a08c, 0x948d7a, 0xb8b09a); courses(k, -.62, .62, 3.1, 1.24, 0, L, None, .28)
    with k.at((0, 0, 0), PI / 2): courses(k, -.6, .6, 3.1, 1.24, 0, L, None, .28)
    k.box(tint(L[1], .75), (0, -.3, 0), (1.1, 3.4, 1.1), b=0); [fenster(k, (math.sin(a) * .64, 2.2, math.cos(a) * .64), .26, .66, a, DUNKEL, L[2]) for a in (0, PI / 2, PI, -PI / 2)]; k.box(L[2], (0, 3.08, 0), (1.42, .14, 1.42), b=.03); spitz(k, (0, 3.2, 0), 1.34, 2.2, 0x5a6a5f, VERDI, 8); kreuz(k, (0, 5.55, 0), .55, IRON, .3, .05); [k.blob(mix(KELP, MOSS, k.R()), (math.sin(a) * .62, y, math.cos(a) * .62), (.24, .16, .2), 1, .2) for a, y in ((.4, .3), (1.8, .8), (3, .4), (4.2, 1.2), (5.4, .6), (2.4, 1.5))]
    t = lambda x: 1.1 + .35 * math.sin(x * 3); 
    for s in (1, -1):
        with k.at((s * 1.0, 0, -1.9), PI / 2): courses(k, -1.2, 1.2, 1.3, .3, 0, L, t, .26)
    with k.at((0, 0, -3.1)): courses(k, -1.1, 1.1, 1.5, .3, 0, L, lambda x: 1.5 - abs(x) * .4, .26)
    geroell(k, [(.4, 0, -2.0, .5), (-.4, 0, -1.4, .4), (1.2, 0, .6, .3)], L, 5); boot(k, (1.9, .0, .9), .6, .9, .25, 0x7a5a42)
def kd_mudw(k):                                                         # Schwemmgut nach der Flut: Balken, Äste, Schlammkuchen, flach
    k.ao = .15; [k.blob(mix(0x5a4a34, 0x6f5c42, k.R()), (k.R(-1, 1), -.05, k.R(-1, 1)), (k.R(.3, .6), .08, k.R(.25, .5)), 1, .14) for _ in range(6)]; [k.rod(mix(WASH, BARK, k.R()), (x, .04, z), (x + math.sin(a) * l, .08, z + math.cos(a) * l), r, 6, .7) for x, z, a, l, r in [(k.R(-.8, .8), k.R(-.8, .8), k.R(0, TAU), k.R(.5, 1.2), k.R(.03, .07)) for _ in range(6)]]; [k.box(mix(WOOD2, WASH, k.R()), (k.R(-.8, .8), 0, k.R(-.8, .8)), (.7, .05, .12), (0, k.R(0, 3), 0), b=0) for _ in range(4)]
# ---------- Verlassene Zitadelle ----------
def kz_wall(v):
    def f(k):                                                           # Mauerstück, 1,66 lang, 2,0 tief, 3,3 hoch. v 0 Zinnen · 1 Krone ausgebrochen, Efeu · 2 Schießscharte und Strebepfeiler
        k.ao = 1.; H = (3.2, 2.7, 3.2)[v]; t = (lambda x: 2.75 - .55 * abs(math.sin(x * 2.2 + 1)) - (.25 if x > 0 else 0)) if v == 1 else None; k.box(tint(BURG[2], .8), (0, -.4, 0), (1.66, H * (.78 if v == 1 else 1) + .38, 1.72), b=0); courses(k, -.83, .83, H, 2.0, 0, BURG, t, .29, .36, .62); [k.box(pal(k, BURG), (x, -.12, s * .98), (.8, .34, .3), b=.04) for x in (-.42, .42) for s in (1, -1)]
        if v != 1:
            k.box(BURG[1], (0, H, 0), (1.66, .12, 2.1), b=.02); [k.box(pal(k, BURG), (x, H + .1, .88), (.5, .56, .3), b=.03) for x in (-.55, .28)]; [k.box(pal(k, BURG), (x, H + .1, -.9), (.8, .26, .24), b=.03) for x in (-.41, .41)]; [k.box(mix(WOOD2, WASH, k.R()), (-.7 + i * .2, H + .12, 0), (.18, .04, 1.3), (0, k.R(-.04, .04), 0), b=0) for i in range(8) if k.R() > .2]
        else: geroell(k, [(0, 2.0, 0, .55)], BURG, 11); [tuft(k, (k.R(-.6, .6), 2.15, k.R(-.6, .6)), 1.1) for _ in range(4)]; [vine(k, (x, t(x) - .1, s * 1.03), k.R(.8, 1.8), 0 if s > 0 else PI, 7) for s in (1, -1) for x in (-.55, -.2, .15, .5)]
        if v == 2:
            for s in (1, -1): slit(k, (0, 1.6, s * 1.03), 0, .62); k.box(BURG[1], (0, 1.45, s * 1.02), (.34, .1, .12), b=.02); k.box(BURG[1], (0, 2.24, s * 1.02), (.34, .1, .12), b=.02)
            [k.box(pal(k, BURG), (.0, i * .4 - .1, 1.32 - i * .06), (.56, .38, .5 - i * .05), b=.04) for i in range(4)]; vine(k, (-.6, 3.0, 1.03), 1.3)
        moss(k, [((k.R(-.7, .7), .16, s * 1.08), k.R(.14, .24)) for s in (1, -1) for _ in range(2)]); [tuft(k, (k.R(-.7, .7), 0, s * 1.2), 1.) for s in (1, -1) for _ in range(2)]
    return f
def kz_gate(k):                                                         # Torhaus: lichte Weite 6,6, Spitzbogen 3,2 hoch, Wehrgang darüber, Reste des Fallgitters
    k.ao = 1.2; H = 4.3
    for s in (1, -1):
        with k.at((s * 3.95, 0, 0)):
            k.box(tint(BURG[2], .8), (0, -.4, 0), (1.05, H + .4, 2.35), b=0); courses(k, -.62, .62, H, 2.6, 0, BURG, None, .3, .34, .56)
            with k.at((0, 0, 0), PI / 2): courses(k, -1.28, 1.28, H, 1.26, 0, BURG, None, .3, .34, .56)
            k.box(BURG[1], (0, -.1, 0), (1.5, .3, 2.85), b=.05); [slit(k, (0, y, q * 1.32), 0, .5) for y in (1.4, 2.8) for q in (1, -1)]; k.rod(IRON, (-s * .7, 1.5, .9), (-s * .72, 1.5, 1.2), .03, 5); torch(k, (-s * .72, 1.3, 1.22), .5); k.mark('fire', (s * 3.23, 1.85, 1.22)); vine(k, (s * .2, H - .4, 1.32), 1.7, 0, 8); vine(k, (-s * .3, H - .2, -1.32), 1.4, PI, 7)
    n = 15
    for i in range(n):                                                  # Bogensteine und Mauerwerk darüber
        a = -PI / 2 + (i + .5) / n * PI; x, y = math.sin(a) * 3.35, 1.25 + math.cos(a) * 2.0; [k.box(pal(k, (BURG[1], BURG[3])), (x, y - .2, z), (.62, .46, .42), (0, 0, -a * .8), b=.04) for z in (.98, 0, -.98)]
    for z in (1.0, -1.0):
        for j in range(5):
            y = 2.3 + j * .4; x = -3.4 + (j % 2) * .25
            while x < 3.3:
                w = k.R(.45, .7); m = x + w / 2; x += w
                if ((m / 3.55) ** 2 + (max(0, y + .15 - 1.25) / 2.35) ** 2) < 1: continue
                k.box(pal(k, BURG), (m, y, z), (w - .02, .38, .4), b=.03)
    k.box(tint(BURG[2], .85), (0, 3.55, 0), (6.8, .75, 1.7), b=0); k.box(BURG[1], (0, H, 0), (9.3, .16, 2.75), b=.03); [k.box(pal(k, BURG), (x, H + .14, z), (.5, .58, .3), b=.03) for x in [-4.3 + i * .78 for i in range(12)] for z in (1.15, -1.15) if k.R() > (.16 if z > 0 else .3)]; [k.box(BURG[3], (x, H - .22, 1.42), (.2, .24, .3), b=.02) for x in [-4.2 + i * .7 for i in range(13)]]
    [k.rod(IRON, (x, 3.25 - abs(x) * .22, .35), (x, 2.55 + k.R(-.2, .2) - abs(x) * .3, .35), .04, 5) for x in [-2.2 + i * .44 for i in range(11)]]; k.box(0x7f2f28, (0, 3.45, 1.24), (.9, .85, .05), b=0); k.add([(-.45, 3.45, 1.24), (.45, 3.45, 1.24), (.2, 3.0, 1.24), (0, 3.2, 1.24), (-.25, 2.95, 1.24)], [(0, 4, 3, 2, 1), (1, 2, 3, 4, 0)], 0x7f2f28); k.ball(0xd9a83c, (0, 3.85, 1.28), (.2, .2, .03), 1)
    geroell(k, [(s * 4.4, 0, z, .4) for s in (1, -1) for z in (1.7, -1.7)], BURG, 6); fahne(k, (3.95, H + .1, 0), 1.7, 1, 0x7f2f28, 0xd9a83c)
def kz_breach(k):                                                       # Geröll in der Bresche, 7 lang, höchstens .13 hoch: man läuft darüber
    k.ao = .1
    for i in range(170): a, r = k.R(0, TAU), k.R() ** .7; q = k.R(.05, .22) * (1.15 - r * .5); k.rock(pal(k, BURG + (0x6f6a5c,)), (math.cos(a) * r * 3.4, -.02, math.sin(a) * r * 2.7), (q, min(.12, q * .6), q), 7)
    [k.box(pal(k, BURG), (k.R(-2.8, 2.8), -.06, k.R(-1.8, 1.8)), (k.R(.3, .55), .15, k.R(.26, .36)), (k.R(-.06, .06), k.R(0, 3), k.R(-.06, .06)), b=.02) for _ in range(18)]; [k.beam(mix(WOOD, DARK, k.R()), (x, .03, z), (x + 1.1, .06, z + .4), .1, .08, 0) for x, z in ((-2.4, -1.6), (.9, 1.7))]
def kz_pave(k):                                                         # Hofpflaster, 2,8 × 2,8, ausgetreten, mit Lücken: flach, darüber wird gelaufen
    k.ao = .1; [k.box(pal(k, BURG + (0xa79c86,)), (-1.05 + i * .7 + k.R(-.03, .03), -.09 + k.R(0, .02), -1.05 + j * .7 + (.2 if i % 2 else -.1) + k.R(-.03, .03)), (.66, .12, k.R(.58, .68)), (k.R(-.025, .025), k.R(-.05, .05), k.R(-.025, .025)), b=.03) for i in range(4) for j in range(4) if k.R() > .16]; [tuft(k, (k.R(-1.2, 1.2), 0, k.R(-1.2, 1.2)), .8) for _ in range(3)]
def kz_end(k):                                                          # Abgebrochenes Mauerende: fällt nach +x zur Bresche ab
    k.ao = 1.; t = lambda x: 3.0 - max(0, x + .75) * 1.55 + math.sin(x * 9) * .18; courses(k, -.85, .8, 3.1, 2.0, 0, BURG, t, .29, .34, .58); k.add([(-.83, -.3, .9), (-.83, -.3, -.9), (-.83, 2.6, -.82), (-.83, 2.6, .82), (.75, -.3, .85), (.75, -.3, -.85), (.65, .3, -.7), (.65, .3, .7)], [(3, 7, 6, 2), (0, 4, 7, 3), (1, 2, 6, 5), (4, 5, 6, 7)], tint(BURG[2], .8))
    for i in range(44): x = k.R(-.75, .95); y = .2 + (1 - (x + .8) / 1.75) * 2.1; r = k.R(.13, .3); (k.rock(pal(k, BURG), (x, max(-.05, y - r * .7), k.R(-.95, .95)), (r, r * .8, r), 8) if i % 3 else k.box(pal(k, BURG), (x, max(0, y - .1), k.R(-.9, .9)), (k.R(.32, .5), .24, .3), (k.R(-.4, .4), k.R(0, 3), k.R(-.9, -.4)), b=.03))
    [vine(k, (x, t(x) - .15, s * 1.03), 1.1, 0 if s > 0 else PI, 6) for x, s in ((-.5, 1), (-.4, -1), (0, 1))]
def kz_tower(v):
    def f(k):                                                           # Eckturm, Halbmesser 2,6. v 0 mit Dach und Fahne · 1 aufgerissen
        k.ao = 1.4; H = (5.0, 4.6)[v]; t = (lambda a: 4.6 - 2.7 * max(0, math.cos(a - .7)) ** 1.5 + .2 * math.sin(a * 5)) if v else None; rund(k, 2.75, .9, BURG, -.3, None, .3, .72, .12, .3); rund(k, 2.45, H - .6, BURG, .6, (lambda a: t(a) - .6) if v else None, .31, .62, .12, .12)
        if v == 0:
            k.cyl(tint(BURG[2], .8), (0, -.3, 0), 2.36, H + .3, 18, .97); k.cyl(BURG[1], (0, H, 0), 2.62, .18, 20, 1.03, b=.03); [k.box(BURG[3], (math.sin(a) * 2.5, H - .3, math.cos(a) * 2.5), (.22, .32, .34), (0, a, 0), b=.02) for a in [i / 20 * TAU for i in range(20)]]; zinnen(k, 2.45, H + .16, 13, BURG, .42, .58, .1); [k.rod(WOOD, (math.sin(a) * 1.7, H, math.cos(a) * 1.7), (math.sin(a) * 1.7, H + 1.0, math.cos(a) * 1.7), .08, 6) for a in [i / 8 * TAU for i in range(8)]]; conic(k, SLATE, SLATE2, (0, H + .95, 0), 2.15, 1.9, 18, 8, .1); fahne(k, (0, H + 2.75, 0), 1.2, 1, 0x7f2f28, 0xd9a83c)
        else:
            m = 20; V = [(math.sin(i / m * TAU) * q, y(i / m * TAU), math.cos(i / m * TAU) * q) for q, y in ((2.34, lambda a: -.3), (2.3, lambda a: t(a) - .2), (1.75, lambda a: t(a) - .25), (1.75, lambda a: .5)) for i in range(m)]; k.add(V, [(j * m + i, j * m + (i + 1) % m, (j + 1) * m + (i + 1) % m, (j + 1) * m + i) for j in range(3) for i in range(m)], tint(BURG[2], .82)); k.cyl(0x5a4f42, (0, .42, 0), 1.78, .1, 16); geroell(k, [(math.sin(a) * r, .5, math.cos(a) * r, .35) for a, r in ((.7, 1.0), (.5, 1.6), (1.1, 1.5), (0, .3))], BURG, 6)
            [k.rock(pal(k, BURG), (math.sin(a) * r, -.05, math.cos(a) * r), (k.R(.25, .5), k.R(.2, .45), k.R(.25, .45)), 11) for a, r in [(.7 + k.R(-.6, .6), k.R(2.1, 2.85)) for _ in range(12)]]; [k.beam(mix(WOOD, DARK, k.R()), (math.sin(a) * 1.7, 3.0, math.cos(a) * 1.7), (math.sin(a + 2.4) * 1.5, 2.9 + k.R(-.6, .2), math.cos(a + 2.4) * 1.5), .13, .15, 0) for a in (2.4, 3.1, 4.0)]
        [slit(k, (math.sin(a) * 2.47, y, math.cos(a) * 2.47), a, .55) for a, y in ((2.2, 1.7), (3.3, 2.9), (4.4, 1.7), (5.4, 2.9))]; [vine(k, (math.sin(a) * 2.5, h, math.cos(a) * 2.5), l, a, 8) for a, h, l in ((2.6, 3.6, 2.0), (2.75, 3.3, 1.6), (4.0, 3.9, 1.5), (5.0, 3.4, 2.2), (5.15, 3.0, 1.4))]; moss(k, [((math.sin(a) * 2.75, .2, math.cos(a) * 2.75), k.R(.2, .3)) for a in (.2, 1.6, 2.9, 4.3, 5.6)])
    return f
def kz_hall(k):                                                         # Ruine einer Halle, 6 × 4,5: Spitzbogenfenster ohne Dach, Säulen, Baum im Schiff
    k.ao = 1.1; t = lambda x: 2.6 - .8 * abs(math.sin(x * 1.3 + .6)) - (.9 if x > 1.4 else 0)
    for s in (1, -1):
        with k.at((0, 0, s * 1.85)):
            for i, (a, b) in enumerate(((-2.75, -2.0), (-1.3, -.5), (.2, 1.0), (1.7, 2.7))): courses(k, a, b, 2.6, .5, 0, BURG, t, .28)
            [courses(k, a, b, .75, .5, 0, BURG, None, .25) for a, b in ((-2.0, -1.3), (-.5, .2), (1.0, 1.7))]; [k.box(BURG[1], (x, .74, 0), (.78, .09, .62), b=.02) for x in (-1.65, -.15, 1.35)]; [k.box(BURG[1], (-1.65 + e * .2, 1.95, 0), (.12, .5, .46), (0, 0, e * -.6), b=.02) for e in (1, -1)]; [k.box(BURG[1], (-.15 + e * .2, 1.75, 0), (.12, .5, .46), (0, 0, e * -.6), b=.02) for e in (1, -1)]
    with k.at((-2.7, 0, 0), PI / 2): courses(k, -1.8, -.6, 2.7, .5, 0, BURG, None, .28); courses(k, .6, 1.8, 2.7, .5, 0, BURG, lambda x: 2.7 - (x - .6) * .8, .28); [k.box(BURG[1], (math.sin(a) * .72, 1.6 + math.cos(a) * .72, 0), (.34, .24, .56), (0, 0, -a), b=.03) for a in [-1.4 + i * .4 for i in range(8)]]
    [k.box(pal(k, BURG), (x + k.R(-.03, .03), -.06, z), (.66, .1, .66), (k.R(-.04, .04), k.R(-.05, .05), k.R(-.04, .04)), b=.02) for x in [-2.1 + i * .7 for i in range(7)] for z in (-1.05, -.35, .35, 1.05) if k.R() > .25]; [(k.cyl(BURG[1], (x, 0, z), .22, h, 10, .95), k.box(BURG[3], (x, -.02, z), (.56, .16, .56), b=.03), h > 1.6 and k.box(BURG[1], (x, h, z), (.52, .18, .52), b=.04)) for x, z, h in ((-1.4, .8, 2.0), (-1.4, -.8, 1.1), (.2, .8, .7), (.2, -.8, 2.0))]; [k.cyl(BURG[1], (1.2 + i * .42, .2, -.5 + i * .1), .21, .36, 10, 1, (0, .2, PI / 2)) for i in range(3)]
    with k.at((1.6, 0, .4)): k.tube(BARK, [(0, -.1, 0), (.1, .9, .05), (-.05, 1.8, 0), (.1, 2.5, .1)], [.2, .15, .11, .07], 7); [k.rod(BARK, (0, 1.5, 0), (math.cos(a) * .7, 2.4, math.sin(a) * .7), .06, 5, .5) for a in (.4, 2.4, 4.5)]; [k.blob(mix(0x5f8038, 0x86a34c, k.R()), (math.cos(a) * r, y, math.sin(a) * r), (.6, .42, .56), 1, .16) for a, r, y in ((0, .55, 2.5), (1.3, .6, 2.7), (2.6, .55, 2.45), (3.9, .6, 2.75), (5.2, .5, 2.55), (0, 0, 3.0))]
    geroell(k, [(2.3, 0, -1.2, .4), (2.4, 0, 1.4, .4), (-.6, 0, .2, .4)], BURG, 7); [vine(k, (x, t(x) - .1, s * 2.12), k.R(.9, 1.6), 0 if s > 0 else PI, 7) for s in (1, -1) for x in (-2.4, -.9, .6)]; [tuft(k, (k.R(-2.4, 2.4), 0, k.R(-1.4, 1.4)), 1.) for _ in range(9)]
def kz_well(k):                                                         # Brunnen im Hof, 3 × 3
    k.ao = .6; [k.box(pal(k, BURG), (x * .62 + k.R(-.02, .02), -.08, z * .62), (.6, .12, .6), (k.R(-.04, .04), k.R(-.06, .06), k.R(-.04, .04)), b=.02) for x in (-2, -1, 0, 1, 2) for z in (-2, -1, 0, 1, 2) if (x or z) and k.R() > .2]; rund(k, .72, .62, BURG, 0, None, .21, .32, .08); k.cyl(DUNKEL, (0, .1, 0), .56, .45, 12); k.cyl(0x33586a, (0, .52, 0), .57, .03, 12); [k.box(pal(k, (BURG[1], BURG[3])), (math.sin(a) * .7, .6, math.cos(a) * .7), (.4, .12, .32), (0, a, 0), b=.03) for a in [i / 11 * TAU for i in range(11)]]
    [k.beam(mix(WOOD, DARK, .3), (s * .74, 0, 0), (s * .74, 1.75, 0), .11, .11, 0) for s in (1, -1)]; k.rod(WOOD2, (-.9, 1.4, 0), (.9, 1.4, 0), .065, 7); k.rod(ROPE, (-.2, 1.4, 0), (.2, 1.4, 0), .1, 8); k.rod(ROPE, (0, 1.34, .1), (0, .85, .1), .014, 4); k.cyl(WOOD, (0, .66, .1), .11, .2, 8, 1.2)
    with k.at((0, 1.72, 0), PI / 2): roof(k, 'shingle', (0, 0, 0), 1.0, 1.65, .5, .12)
    jar(k, (.95, 0, .85), 1.2); barrel(k, (-1.0, 0, .8), .8); [tuft(k, (k.R(-1.3, 1.3), 0, s * 1.25), 1.) for s in (1, -1) for _ in range(3)]
def kz_statue(k):                                                       # Standbild des letzten Burgherrn, 3 × 3: Ritter mit gesenktem Schwert, ein Arm fehlt
    k.ao = .7; C = 0xb5b0a4; D = 0x948f84; [k.box(D if i % 2 else C, (0, i * .2 - .1, 0), (1.9 - i * .38, .22, 1.9 - i * .38), b=.04) for i in range(3)]; k.box(C, (0, .5, 0), (.92, .95, .92), b=.05); k.box(D, (0, .85, .47), (.6, .32, .03), b=.01); k.box(C, (0, 1.42, 0), (1.08, .14, 1.08), b=.04)
    with k.at((0, 1.56, 0)):
        [(k.rod(C, (s * .13, 0, .02), (s * .12, .62, 0), .1, 8, 1.1), k.box(C, (s * .13, 0, .07), (.17, .1, .32), b=.03)) for s in (1, -1)]; k.cyl(C, (0, .5, 0), .27, .3, 10, .8); k.cyl(D, (0, .74, 0), .22, .06, 10); k.cyl(C, (0, .78, 0), .22, .48, 10, 1.25, sq=.8); [k.ball(C, (s * .3, 1.2, 0), .13, 1) for s in (1, -1)]; k.rod(C, (.31, 1.2, 0), (.34, .85, .12), .075, 7); k.rod(C, (.34, .85, .12), (.08, .72, .3), .065, 7); k.rod(D, (-.31, 1.18, 0), (-.38, 1.02, .02), .08, 7); k.cyl(C, (0, 1.26, 0), .09, .1, 8); k.ball(C, (0, 1.48, 0), (.14, .18, .15), 2); k.box(D, (0, 1.46, .13), (.18, .035, .04), b=0); k.cone(C, (0, 1.6, 0), .13, .16, 8); k.box(D, (.05, .1, .34), (.07, .66, .03), b=.01); k.box(D, (.05, .72, .34), (.32, .06, .06), b=.015); k.add([(-.32, 1.2, -.12), (.32, 1.2, -.12), (.4, .06, -.3), (0, .02, -.36), (-.4, .1, -.3)], [(0, 4, 3, 2, 1), (0, 1, 2, 3, 4)], D)
    moss(k, [((.4, 1.6, .3), .15), ((-.7, .12, .5), .2), ((.6, .34, -.4), .18), ((.25, 2.8, 0), .1)]); vine(k, (-.3, 1.4, .55), .8); k.box(C, (.95, -.02, .9), (.4, .16, .16), (0, .6, .1), b=.04); geroell(k, [(1.0, 0, -.8, .2)], (C, D), 5); [tuft(k, (math.sin(a) * 1.25, 0, math.cos(a) * 1.25), 1.) for a in (.5, 1.7, 3.2, 4.6, 5.5)]
def kz_watch(k):                                                        # Halb verfallener Vorposten, 3 × 3
    k.ao = 1.; t = lambda a: 2.9 - 1.5 * max(0, math.cos(a - .5)); rund(k, 1.18, 3.0, BURG, -.1, t, .3, .5, .1, .1); m = 14; V = [(math.sin(i / m * TAU) * q, y(i / m * TAU), math.cos(i / m * TAU) * q) for q, y in ((1.08, lambda a: -.3), (1.05, lambda a: t(a) - .2), (.75, lambda a: t(a) - .3), (.75, lambda a: .3)) for i in range(m)]; k.add(V, [(j * m + i, j * m + (i + 1) % m, (j + 1) * m + (i + 1) % m, (j + 1) * m + i) for j in range(3) for i in range(m)], tint(BURG[2], .8)); k.cyl(0x5a4f42, (0, .2, 0), .8, .1, 12)
    fenster(k, (0, 0, 1.2), .46, .95, 0, DUNKEL, BURG[1]); [slit(k, (math.sin(a) * 1.18, 1.5, math.cos(a) * 1.18), a, .4) for a in (2, 3.4, 4.8)]; [vine(k, (math.sin(a) * 1.2, 2.2, math.cos(a) * 1.2), 1.4, a, 7) for a in (2.5, 4.1, 5.2)]; geroell(k, [(1.0, 0, 1.0, .25), (.6, 0, 1.3, .2), (-1.1, 0, .9, .2)], BURG, 5); [k.beam(mix(WOOD, DARK, .3), (-.7, 1.9, z), (.7, 1.75, z), .1, .1, 0) for z in (-.35, .1)]; fahne(k, (-.5, 2.2, -.6), 1.4, 1, 0x7f2f28, 0xd9a83c); [tuft(k, (math.sin(a) * 1.35, 0, math.cos(a) * 1.35), 1.) for a in (1, 2, 3, 4, 5)]
def kz_camp(k):                                                         # Belagerungslager von einst, 4,5 × 3: morsches Katapult, zerrissenes Zelt, Schilde
    k.ao = .7; W1 = mix(WOOD, WASH, .4)
    with k.at((-.95, 0, -.1), .35): [k.beam(W1, (s * .42, .3, -1.0), (s * .42, .3, 1.0), .13, .16, 0) for s in (1, -1)]; [k.beam(W1, (-.5, .3, z), (.5, .3, z), .11, .12, 0) for z in (-.85, 0, .85)]; [k.beam(W1, (s * .42, .35, 0), (s * .42, 1.35, .1), .12, .12, 0) for s in (1, -1)]; [k.beam(W1, (s * .42, .35, .8), (s * .42, 1.3, .12), .08, .08, 0) for s in (1, -1)]; k.beam(W1, (-.55, 1.32, .1), (.55, 1.32, .1), .14, .14, 0); k.rod(ROPE, (-.4, .5, 0), (.4, .5, 0), .1, 8); k.rod(W1, (0, .5, 0), (.1, 1.0, -1.35), .07, 7, .8); k.cyl(WOOD2, (.1, .95, -1.42), .17, .08, 9, 1.3); [k.cyl(W1, (s * .56 - .04, .26, z), .27, .08, 12, 1, (0, 0, -PI / 2)) for s, z in ((1, .75), (1, -.75), (-1, -.75))]; k.cyl(W1, (-.95, .03, .9), .27, .08, 12)
    with k.at((1.05, 0, -.2), -.3): [k.rod(W1, (s * .55, 0, z), (0, 1.25, z), .035, 5) for s in (1, -1) for z in (-.7, .7)]; k.rod(W1, (0, 1.25, -.8), (0, 1.25, .8), .035, 5); [k.add([(0, 1.24, z0), (0, 1.24, z1), (s * .62, k.R(.02, .25), z1), (s * .62, k.R(.02, .25), z0)], [(0, 1, 2, 3), (3, 2, 1, 0)], mix(0xb8ac8e, 0x8f8468, k.R()), jit=.05) for s in (1, -1) for z0, z1 in ((-.72, -.25), (-.25, .25), (.25, .72)) if not (s > 0 and z0 < -.7)]
    [k.ball(pal(k, BURG), (x, .13, z), .14, 1) for x, z in ((-.1, 1.1), (.18, 1.15), (.05, .9))]; k.ball(BURG[0], (.05, .33, 1.06), .13, 1); [buckler(k, (x, .22, 1.2), .24, c, IRON, r, -.5) for x, c, r in ((.75, 0x7f2f28, .3), (1.25, 0x4f6a7a, -.4))]; [spear(k, (1.7 + i * .06, 0, .9), (1.75 + i * .02, 1.2, .55)) for i in range(3)]; fahne(k, (1.95, 0, -1.1), 1.7, -1, 0x7f2f28, 0xd9a83c); crate(k, (.2, 0, -1.15), .3, .4); barrel(k, (-1.95, 0, .95), .8); [tuft(k, (k.R(-2, 2), 0, k.R(-1.3, 1.3)), 1.) for _ in range(10)]
def pburg(k):                                                           # Bergfried im Hof, 4,5 × 4,5, eroberbar: Quaderturm mit Eckerkern, Freitreppe, Banner in Spielerfarbe
    k.ao = 1.4; [k.box(pal(k, BURG), (x * .7 + k.R(-.02, .02), -.1, z * .7), (.68, .14, .68), (k.R(-.03, .03), k.R(-.04, .04), k.R(-.03, .03)), b=.02) for x in range(-3, 4) for z in range(-3, 4) if max(abs(x), abs(z)) > 1 and k.R() > .1]; r, H = 1.35, 4.4; k.box(tint(BURG[2], .82), (0, -.3, -.2), (r * 2 - .2, H + .3, r * 2 - .2), b=0)
    for a in range(4):
        with k.at((0, 0, -.2), a * PI / 2):
            n = 15; row = H / n
            for j in range(n):
                x = -r - (.25 if j % 2 else 0); z = r - .1 + (.16 if j < 2 else 0)
                while x < r - .05: w = k.R(.38, .62); p, q = max(-r, x), min(r, x + w); x += w; q - p > .1 and stein(k, pal(k, BURG), (p + q) / 2, j * row, z, q - p - .015, row - .015, .11 + k.R(-.02, .04))
            for y in (1.75, 3.0):
                if not (a == 0 and y < 2): [fenster(k, (x, y, r + .03), .2, .52, 0, 0xffcf7a if a == 0 else DUNKEL, BURG[1]) for x in (-.42, .42)]
            k.box(BURG[1], (0, 2.6, r + .02), (r * 2 + .12, .12, .14), b=.02); [k.box(BURG[3], (x, H - .28, r + .1), (.16, .3, .3), b=.02) for x in [-1.1 + i * .366 for i in range(7)]]
    with k.at((0, H, -.2)):
        k.box(BURG[1], (0, 0, 0), (r * 2 + .5, .16, r * 2 + .5), b=.03); [k.box(pal(k, BURG), (x if ax else s * 1.45, .14, s * 1.45 if ax else x), (.36, .46, .24) if ax else (.24, .46, .36), b=.03) for ax in (0, 1) for s in (1, -1) for x in (-.72, 0, .72)]
        for sx in (1, -1):
            for sz in (1, -1):
                with k.at((sx * 1.42, -.75, sz * 1.42)): k.cone(BURG[2], (0, 0, 0), .4, .5, 9, (PI, 0, 0)); rund(k, .42, 1.35, BURG, 0, None, .27, .34, .07); k.cyl(tint(BURG[2], .8), (0, 0, 0), .37, 1.35, 9); conic(k, SLATE, SLATE2, (0, 1.33, 0), .56, .85, 10, 5); k.ball(GOLD, (0, 2.2, 0), .05, 0)
        spitz(k, (0, .14, 0), 2.0, 1.5, SLATE, SLATE2, 7); standard(k, (0, 1.55, 0), 1.7, .9, .62)
    steps(k, (0, 0, 1.6), 1.0, 6, BURG[1], 0, .17, .13); [k.box(BURG[3], (s * .62, 0, 1.55), (.2, .55, .95), b=.03) for s in (1, -1)]; door(k, (0, .75, 1.3), 0, .56, .9, 'plank', WOOD2); [k.box(BURG[1], (s * .37, .72, 1.3), (.13, 1.0, .16), b=.02) for s in (1, -1)]; k.box(BURG[1], (0, 1.68, 1.3), (.94, .15, .2), b=.03); [hang(k, (s * .98, 2.95, 1.32), .46, 1.35) for s in (1, -1)]; [hang(k, (s * 1.52, 2.9, -.2), .5, 1.2, s * PI / 2) for s in (1, -1)]; hang(k, (0, 2.55, 1.34), .5, .75)
    [fire(k, (s * 1.35, .0, 1.75), .7) for s in (1, -1)]; [vine(k, p, l, a, 8) for p, l, a in (((-1.15, 2.4, 1.2), 1.6, 0), ((1.0, 1.9, 1.2), 1.2, 0), ((-1.42, 2.6, -.7), 1.8, -PI / 2), ((1.42, 2.2, .3), 1.5, PI / 2))]; crate(k, (1.75, 0, .7), .3, .2); barrel(k, (1.75, 0, .2), .85); moss(k, [((-1.3, .2, 1.3), .2), ((1.35, .2, -1.6), .2), ((-1.5, .1, -1.4), .24)])
ALL = {'kt_mount': kt_mount, 'kt_hut': kt_hut, 'kt_light': kt_light, 'kt_way0': kt_way(0), 'kt_way1': kt_way(1), 'kt_pole': kt_pole, 'kt_wreck': kt_wreck, 'kt_boat': kt_boat, 'kt_rocks': kt_rocks, 'kl_peak0': kl_peak(0), 'kl_peak1': kl_peak(1), 'kl_peak2': kl_peak(2), 'kl_cross': kl_cross, 'kl_pole': kl_pole, 'kl_lump0': kl_lump(0), 'kl_lump1': kl_lump(1), 'kl_bridge': kl_bridge, 'kl_snag': kl_snag, 'kl_walk0': kl_walk(0), 'kl_walk1': kl_walk(1), 'kl_hut': kl_hut, 'kl_chapel': kl_chapel, 'kd_dam0': dam_(0), 'kd_dam1': dam_(1), 'kd_dam2': dam_(2), 'kd_mill': kd_mill, 'kd_barn': kd_barn, 'kd_stone': kd_stone, 'kd_spire': kd_spire, 'kd_mudw': kd_mudw, 'kz_wall0': kz_wall(0), 'kz_wall1': kz_wall(1), 'kz_wall2': kz_wall(2), 'kz_gate': kz_gate, 'kz_breach': kz_breach, 'kz_end': kz_end, 'kz_pave': kz_pave, 'kz_tower0': kz_tower(0), 'kz_tower1': kz_tower(1), 'kz_hall': kz_hall, 'kz_well': kz_well, 'kz_statue': kz_statue, 'kz_watch': kz_watch, 'kz_camp': kz_camp, 'pburg': pburg}
