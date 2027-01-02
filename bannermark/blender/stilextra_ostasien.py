"""Zusatzteile für die Völker Ost- und Südostasiens (Samurai 10, Joseon 21, Ming 24, Vietnamesen 44, Khmer 54, Tibeter 66). Setzt auf stilbaukit.py auf, ändert dort nichts.
Decken: ziegel(Farben) große Mönch-Nonne-Ziegel · D_BLAU dasselbe in Spielerfarbe · D_REIS Strohdach
Dächer: krag (Kraggebälk unter der Traufe) · gaube (Ziergiebel) · fischzier · flachwalm
Bauteile: boeschung (geböschter Steinsockel) stelzen leiter torii teich lotos bruecke reisfeld nobori schriftrolle bambus_ bambuszaun veranda gelaender feuerschale gong trommel_ kruege drachenzier naga fahnenschnur yak elefant_ boot_ geschirr
Zeichen (k, r): z_raute z_wolke z_bluete z_sonne z_lotos z_berg
Truppen: leute (feste Figur) mager (spart Punkte statt Teile) · Geräte: flachzeichen"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilbaukit import *
from mathutils import Vector
from stil import mt
from stilextra_antike import mager, leute, flachzeichen, _f
WEISS = 0xf6efdd
def ziegel(C, br=.42, la=.66, hell=(.85, 1.12), unter=0x2c2a2e): return Deck('moench', list(C), 'v', br, la, hell, unter=unter)
D_BLAU = D_MOENCH_T.neu(br=.42, la=.66)
D_REIS = D_STROH.neu(c=[0xd8b878, 0xc9a866, 0xe2c68a], br=.42, la=.5)
# ---------- Zeichen ----------
def _ring(k, r0, r1, c, n=14, z=.045):
    for i in range(n): a, b = i / n * TAU, (i + 1) / n * TAU; _f(k, [(math.sin(a) * r0, math.cos(a) * r0), (math.sin(a) * r1, math.cos(a) * r1), (math.sin(b) * r1, math.cos(b) * r1), (math.sin(b) * r0, math.cos(b) * r0)], c, z)
def z_raute(k, r, c=WEISS): _ring(k, r * .68, r * .95, c); _f(k, [(0, r * .46), (r * .3, 0), (0, -r * .46), (-r * .3, 0)], c)
def z_bluete(k, r, c=WEISS):      # Pflaumenblüte
    for i in range(5): a = i / 5 * TAU; x, y = math.sin(a) * r * .55, math.cos(a) * r * .55; _f(k, [(x + math.sin(q / 7 * TAU) * r * .36, y + math.cos(q / 7 * TAU) * r * .36) for q in range(7)], c)
    _f(k, [(math.sin(q / 6 * TAU) * r * .22, math.cos(q / 6 * TAU) * r * .22) for q in range(6)], GOLD, .055)
def z_wolke(k, r, c=GOLD):      # Wolkenkopf
    for x, y, q in ((-.48, .05, .4), (.48, .05, .4), (0, .36, .46)): _f(k, [(x * r + math.sin(i / 8 * TAU) * r * q, y * r + math.cos(i / 8 * TAU) * r * q) for i in range(8)], c)
    _f(k, [(-r * .3, r * .0), (r * .3, r * .0), (r * .12, -r * .8), (-r * .12, -r * .8)], c, .05)
def z_sonne(k, r, c=GOLD, n=12):      # Strahlenstern der Bronzetrommeln
    _ring(k, r * .84, r, c)
    for i in range(n): a = i / n * TAU; w = .2; _f(k, [(math.sin(a - w) * r * .3, math.cos(a - w) * r * .3), (math.sin(a) * r * .76, math.cos(a) * r * .76), (math.sin(a + w) * r * .3, math.cos(a + w) * r * .3)], c)
    _f(k, [(math.sin(i / 8 * TAU) * r * .32, math.cos(i / 8 * TAU) * r * .32) for i in range(8)], c, .05)
def z_lotos(k, r, c=GOLD):
    for a, l in ((-1.05, .8), (1.05, .8), (-.52, .95), (.52, .95), (0, 1.05)): s, o = math.sin(a), math.cos(a); _f(k, [(0, -r * .5), (s * l * r * .55 + o * r * .22, -r * .5 + o * l * r * .7 - s * r * .22), (s * l * r * 1.0, -r * .5 + o * l * r * 1.3), (s * l * r * .55 - o * r * .22, -r * .5 + o * l * r * .7 + s * r * .22)], c if l != .95 else tint(c, .8), .045 + l * .01)
def z_berg(k, r, c=WEISS):      # Schneeberg mit aufgehender Sonne
    _f(k, [(math.sin(i / 10 * TAU) * r * .38, r * .42 + math.cos(i / 10 * TAU) * r * .38) for i in range(10)], GOLD); _f(k, [(-r * .9, -r * .6), (r * .9, -r * .6), (0, r * .62)], c, .052); _f(k, [(r * .1, -r * .6), (r * .9, -r * .6), (r * .5, r * .12)], tint(c, .8), .058)
# ---------- Dächer ----------
def krag(k, p, w, d, c=0x8c2f22, c2=None, h=.14, aus=.13, abst=.42):
    """Kraggebälk unter der Traufe: vorkragender Balken und Konsolen in Wechselfarben. p = Mitte auf Höhe der Wandkrone"""
    with k.at(p):
        k.box(c, (0, -h * 1.1, 0), (w + .08, h * .5, d + .08), b=0)
        for L, t, r in ((w, d, 0), (d, w, PI / 2), (w, d, PI), (d, w, -PI / 2)):
            n = max(2, round(L / abst))
            with k.at((0, 0, 0), r): [k.box((c2 or c) if i % 2 else c, (-L / 2 + L * i / n, -h * 1.15, t / 2 + aus / 2), (.1, h * .7, aus), b=0) for i in range(n + 1)]
def gaube(k, p, w=.8, h=.5, tief=.7, ry=0, deck=None, rand=0x3a3d45, giebel=0xf3ead6, zier=GOLD):
    """Ziergiebel auf der Dachfläche (Chidori): p = Mitte der Vorderkante auf Traufhöhe des Giebels"""
    with k.at(p, ry): dach(k, (0, 0, -tief / 2), tief, w * .7, h, PI / 2, w * .15 + .06, .04, sag=0, kurve=1.35, deck=deck or ziegel([0x565c67]), giebel=giebel, fach=False, rand=rand, first=rand); knauf(k, zier, (0, h * .48, .08), .07) if zier else None
def fischzier(k, p, s=1., ry=0, c=GOLD):
    """Goldener Fisch am Firstende (Shachihoko), Schwanz nach oben"""
    with k.at(p, ry, s): k.rod(c, (0, -.03, .02), (0, .14, .1), .07, 6, .8); k.rod(c, (0, .14, .1), (0, .32, .0), .056, 5, .5); [k.tri(c, [(e * .02, .28, .02), (e * .16, .44, -.02), (0, .36, 0)]) for e in (1, -1)]
def flachwalm(k, p, w, d, h, ry=0, over=.3, deck=None, auf=.12, grat=0x3a3d45, lang=None, kurve=1.35): return walmdach(k, p, w, d, h, ry, over, deck, kurve, auf, grat, lang=lang)
def rundach(k, p, r, h, n=12, C=T, grat=0x4a4f58, ry=0., aus=1.7, reihen=3, unter=0x2c2a2e):
    """Rundes oder vieleckiges Ziegeldach aus breiten Bahnen mit Stufen und Graten, unten ausgeschwungen. C = Farbe oder Liste, T = Spielerfarbe"""
    C = C if isinstance(C, (list, tuple)) else [C]; m = mt(C[0]); R = lambda f: r * f; Y = lambda f: h * max(0., 1 - f) ** aus * .75 + h * .25 * (1 - f); P = lambda a, f, o=0.: (math.sin(a) * R(f), Y(f) + o, math.cos(a) * R(f))
    with k.at(p, ry):
        V = [P((i + .5) / n * TAU, 1, -.01) for i in range(n)]; faces(k, V, [tuple(range(n))[::-1]], [rgb(unter)])
        for i in range(n):
            a, b = (i - .5) / n * TAU, (i + .5) / n * TAU; t0 = 1.06 if i % 2 else .94
            for j in range(reihen):
                f0, f1 = max(.02, j / reihen), (j + 1) / reihen + (.03 if j < reihen - 1 else 0); c = tint(k.pick(C), t0 * k.R(.93, 1.06)); o = .045; c_ = (a + b) / 2; G = [P(a, f0, .0), P(b, f0, .0), P(b, f1, o), P(a, f1, o), P(a, f1, 0), P(b, f1, 0)]; faces(k, G, [(0, 3, 2, 1), (3, 4, 5, 2)], [c, tint(c, .68)], m)
            if grat is not None: Q = [P(b, f, .05) for f in (.03, .35, .68, 1.02)]; [k.beam(grat, u, v, .07, .06, 0) for u, v in zip(Q, Q[1:])]
# ---------- Steinwerk, Stelzen, Wasser ----------
def boeschung(k, p, w, h, d, c=0x8c8f94, c2=(0x9fa2a6, 0x777b82, 0xaaa9a4), zu=.22, n=16, ecken=True):
    """Geböschte Burgmauer aus großen Steinen, oben um zu je Meter schmaler"""
    mauer(k, p, w, h, d, n, c, ecken, zu, c2, c2[0]); q = 2 * zu * h; k.box(tint(c2[0], 1.08), (p[0], p[1] + h - .05, p[2]), (w - q + .06, .08, d - q + .06), b=0)
def leiter(k, a, b, w=.3, c=0xa9743f, n=5):
    a, b = Vector(a), Vector(b); x = Vector((w / 2, 0, 0)) if abs(b.z - a.z) >= abs(b.x - a.x) else Vector((0, 0, w / 2)); [k.beam(c, a + e * x, b + e * x, .05, .05, 0) for e in (1, -1)]; [k.beam(tint(c, 1.1), a + (b - a) * ((i + .5) / n) - x, a + (b - a) * ((i + .5) / n) + x, .035, .035, 0) for i in range(n)]
def stelzen(k, p, w, d, h, c=0x7a5230, nx=3, nz=2, boden=0xa97a48, r=.06, rand=.1):
    """Pfahlrost mit Boden; gibt die Oberkante zurück"""
    with k.at(p):
        for i in range(nx):
            for j in range(nz): x, z = (i / (nx - 1) - .5) * (w - .12), (j / (nz - 1) - .5) * (d - .12); k.cyl(tint(c, k.R(.9, 1.1)), (x, 0, z), r, h, 6)
        [k.beam(c, (-w / 2, h - .05, e * (d / 2 - .06)), (w / 2, h - .05, e * (d / 2 - .06)), .09, .09, 0) for e in (1, -1)]; k.box(boden, (0, h, 0), (w + 2 * rand, .07, d + 2 * rand), b=0)
    return p[1] + h + .07
def torii(k, p, w=1.3, h=1.5, ry=0, c=0xc23a26, dunkel=0x2e2a2e):
    with k.at(p, ry):
        for e in (1, -1): k.cyl(dunkel, (e * w / 2, 0, 0), .1, .14, 8); k.rod(c, (e * w / 2, .1, 0), (e * w * .46, h * .96, 0), .075, 8, .88)
        k.box(c, (0, h * .68, 0), (w * 1.18, .1, .1), b=0); k.box(c, (0, h * .76, 0), (.1, h * .18, .08), b=0); n = 6; X = lambda t: (t - .5) * w * 1.5; Y = lambda t: h * .95 + .34 * (t - .5) ** 2
        for i in range(n): a, b = i / n, (i + 1) / n; k.beam(c, (X(a), Y(a), 0), (X(b), Y(b), 0), .16, .11, 0); k.beam(dunkel, (X(a) * 1.05, Y(a) + .1, 0), (X(b) * 1.05, Y(b) + .1, 0), .22, .08, 0)
def teich(k, p, w=1.4, d=.9, rand=(0xa9abad, 0x8c8f94, 0xbdbdb8), eckig=False, ry=0, blaetter=3, wasser=0x3f8fa6):
    """Teich mit Steinrand und Lotosblättern; leicht über dem Platz"""
    with k.at(p, ry):
        n = 4 if eckig else 12; O = [(-w / 2, -d / 2), (-w / 2, d / 2), (w / 2, d / 2), (w / 2, -d / 2)] if eckig else [(math.cos(a) * w / 2 * k.R(.92, 1.06), -math.sin(a) * d / 2 * k.R(.92, 1.06)) for a in [-i / n * TAU for i in range(n)]]
        if not eckig: O = O[::-1]
        a_ = sum(x0 * z1 - x1 * z0 for (x0, z0), (x1, z1) in zip(O, O[1:] + O[:1])); O = O if a_ < 0 else O[::-1]; faces(k, [(x, .055, z) for x, z in O], [tuple(range(len(O)))], [rgb(wasser)])
        if eckig: [k.box(tint(rand[0], k.R(.95, 1.05)), q, s, b=.015) for q, s in (((0, 0, d / 2), (w + .16, .13, .14)), ((0, 0, -d / 2), (w + .16, .13, .14)), ((w / 2, 0, 0), (.14, .13, d)), ((-w / 2, 0, 0), (.14, .13, d)))]
        else: [k.rock(k.pick(rand), (x * 1.03, .05, z * 1.03), (.3 * k.R(.8, 1.1), .16, .2), 7) for x, z in [O[i] for i in range(len(O))]]
        [lotos(k, (k.R(-.3, .3) * w, .06, k.R(-.3, .3) * d), i % 2) for i in range(blaetter)]
def lotos(k, p, bluete=True, s=1., c=0xf0a8b8):
    r = .11 * s; faces(k, [(p[0] + math.cos(-i / 7 * TAU) * r, p[1] + .012, p[2] + math.sin(-i / 7 * TAU) * r) for i in range(7)][::1], [tuple(range(7))], [rgb(0x5f9a4a)]); bluete and [k.cone(tint(c, 1 + .1 * (i % 2)), (p[0] + math.sin(a) * .03 * s, p[1] + .012, p[2] + math.cos(a) * .03 * s), .035 * s, .1 * s, 4, (math.cos(a) * .5, 0, -math.sin(a) * .5)) for i, a in enumerate((0, 1.57, 3.14, 4.71))]
def bruecke(k, p, l=1.4, w=.4, ry=0, c=0xb5392c, hoch=.3, boden=0xa9743f, gel=True):
    """Bogenbrücke entlang z, Enden auf dem Boden"""
    with k.at(p, ry):
        n = 6; Y = lambda t: hoch * math.sin(t * PI) + .05; Z = lambda t: (t - .5) * l
        for i in range(n):
            a, b = i / n, (i + 1) / n; k.beam(boden if i % 2 else tint(boden, 1.1), (0, Y(a), Z(a)), (0, Y(b), Z(b)), w, .06, 0)
            if gel: [k.beam(c, (e * w / 2, Y(a) + .26, Z(a)), (e * w / 2, Y(b) + .26, Z(b)), .05, .05, 0) for e in (1, -1)]
        gel and [k.box(c, (e * w / 2, Y(t) - .02, Z(t)), (.06, .34, .06), b=0) for e in (1, -1) for t in (.02, .35, .65, .98)]; [k.beam(c, (e * w / 2, Y(a) - .06, Z(a)), (e * w / 2, Y(b) - .06, Z(b)), .07, .09, 0) for e in (1, -1) for a, b in ((0, .33), (.33, .67), (.67, 1))]
def reisfeld(k, p, w=1., d=.6, ry=0, reihen=3, c=(0x8fb548, 0x7aa33c)):
    """Kleines Nassfeld: Erddamm, Wasser, Reisbüschel"""
    with k.at(p, ry): k.box(0x8a6a42, (0, 0, 0), (w, .09, d), b=.03); flach_oben_r(k, 0x6fa8b0, .096, w - .14, d - .14); n = max(2, int(w / .2)); [k.cone(k.pick(c), ((i - (n - 1) / 2) * (w - .2) / n, .09, (j - (reihen - 1) / 2) * (d - .2) / reihen), .05, k.R(.16, .24), 4) for i in range(n) for j in range(reihen)]
def bambuszaun(k, a, b, h=.5, c=(0xb9a050, 0xa08a3e, 0xc9b468)):
    L = math.dist(a, b); n = max(2, round(L / .13)); q = lambda t, y: (a[0] + (b[0] - a[0]) * t, y, a[1] + (b[1] - a[1]) * t); [k.beam(k.pick(c), q(i / n, 0), q(i / n, h * k.R(.92, 1.08)), .055, .055, 0) for i in range(n + 1)]; [k.beam(0x8a6a3a, q(0, h * y), q(1, h * y), .075, .045, 0) for y in (.3, .75)]
def gelaender(k, a, b, y=0., h=.3, c=0xb5392c, n=None, fuellung=True):
    """Geländer von a nach b (x, z) auf Höhe y"""
    L = math.dist(a, b); n = n or max(1, round(L / .5)); q = lambda t, v: (a[0] + (b[0] - a[0]) * t, y + v, a[1] + (b[1] - a[1]) * t); [k.beam(c, q(i / n, 0), q(i / n, h + .05), .065, .065, 0) for i in range(n + 1)]; k.beam(c, q(0, h), q(1, h), .06, .06, 0); fuellung and k.beam(tint(c, .85), q(0, h * .5), q(1, h * .5), .04, .04, 0)
def steinbruestung(k, a, b, y=0., h=.28, c=0xf0ebdf):
    """Marmorbrüstung mit Pfosten und Platten"""
    L = math.dist(a, b); n = max(1, round(L / .45)); ry = math.atan2(-(b[1] - a[1]), b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, y, (a[1] + b[1]) / 2), ry): k.box(tint(c, .93), (0, 0, 0), (L, h * .72, .06), b=0); [(k.box(c, (-L / 2 + L * i / n, 0, 0), (.1, h, .11), b=0), knauf(k, tint(c, 1.05), (-L / 2 + L * i / n, h + .04, 0), .06)) for i in range(n + 1)]
# ---------- Fahnen, Feuer, Hausrat ----------
def nobori(k, p, h=1.9, w=.34, l=1.2, zeichen=z_raute, c2=WEISS, holz=0x3a302c):
    """Hohe schmale Standfahne in Spielerfarbe"""
    x, y, z = p; k.rod(holz, p, (x, y + h, z), .03, 5, .8); k.rod(holz, (x - .04, y + h - .06, z), (x + w + .04, y + h - .06, z), .02, 4); knauf(k, GOLD, (x, y + h + .03, z), .05)
    for s in (1, -1): n = 4; V = [(x + .02 + w * i, y + h - .08 - l * j / n, z + s * .006 + .03 * math.sin(j * 1.3) * (1 if i else .4)) for j in range(n + 1) for i in (0, 1)]; faces(k, V, [(2 * j, 2 * j + 2, 2 * j + 3, 2 * j + 1) if s > 0 else (2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(n)], [tint(T, 1 - .05 * j) for j in range(n)], 't')
    for y_ in (.1, .92): flach(k, c2, (x + .02 + w / 2, y + h - .08 - l * y_, z + .045), w, .05)
    with k.at((x + .02 + w / 2, y + h - .08 - l * .42, z)): zeichen and zeichen(k, w * .4)
def feuerschale(k, p, r=.18, h=.4, c=0x5a5d66, rauch=False, marke=True):
    """Becken auf Fuß mit Glut"""
    with k.at(p):
        dreh(k, [c, c, tint(c, 1.2), 0x3a2a20], [(r * .55, 0), (r * .25, h * .35), (r, h * .8), (r * 1.05, h), (r * .85, h), (0, h - .04)], 9); [knauf(k, 0xffa03a, (math.sin(a) * r * .35, h + .03, math.cos(a) * r * .35), r * .38, 'g') for a in (0, 2.1, 4.2)]; marke and k.mark('fire', (0, h + .02, 0)); rauch and k.mark('smoke', (0, h + .15, 0))
def gong(k, p, ry=0, h=1., c=0xb5392c):
    with k.at(p, ry): [k.beam(c, (e * .32, 0, 0), (e * .32, h, 0), .07, .07, 0) for e in (1, -1)]; k.beam(c, (-.42, h, 0), (.42, h, 0), .09, .09, 0); dreh(k, [GOLD, tint(GOLD, .8), GOLD], [(.24, -.03), (.25, .03), (.1, .05), (0, .07)], 12, p=(0, h * .55, 0), r=(PI / 2, 0, 0)); [k.rod(ROPE, (e * .12, h * .75, 0), (e * .12, h, 0), .01, 3) for e in (1, -1)]
def trommel_(k, p, r=.26, ry=0, c=0xa8362a, fell=0xe8dcc0, h=.3, l=.4):
    """Große Trommel auf Bock, Fell nach vorn"""
    with k.at(p, ry): [k.beam(0x5a3626, (e * r * .9, 0, s * .12), (e * r * .6, h + r * .5, s * .1), .06, .06, 0) for e in (1, -1) for s in (1, -1)]; dreh(k, [c, c, tint(c, .9), GOLD, fell], [(0, -l / 2), (r * .85, -l / 2), (r, 0), (r * .88, l / 2 - .04), (r * .84, l / 2), (0, l / 2 + .01)], 12, p=(0, h + r, 0), r=(PI / 2, 0, 0)); [knauf(k, GOLD, (math.sin(a) * r * .9, h + r + math.cos(a) * r * .9, l / 2 - .05), .03) for a in [i / 8 * TAU for i in range(8)]]
def kruege(k, p, n=3, s=1., c=(0x7a5038, 0x5a6a5c, 0x8f6648)):
    """Steinzeugtöpfe mit Deckel"""
    for i in range(n): x, z, q = p[0] + (i % 3) * .24 * s + (i // 3) * .1, p[2] - (i // 3) * .24 * s + k.R(-.03, .03), s * k.R(.85, 1.1); dreh(k, [k.pick(c), k.pick(c), 0x4a3a30], [(.07 * q, 0), (.125 * q, .12 * q), (.115 * q, .22 * q), (.075 * q, .27 * q), (.095 * q, .29 * q), (0, .33 * q)], 7, p=(x, p[1], z))
def strohballen(k, p, n=3, ry=0):
    """Reisballen, liegend gestapelt"""
    with k.at(p, ry):
        for i, (x, y) in enumerate(((-.17, .15), (.17, .15), (0, .42))[:n]): k.cyl(0xd9be82, (x, y, -.24), .15, .48, 7, 1, (PI / 2, 0, 0)); [k.cyl(0x9a7a44, (x, y, z), .157, .03, 7, 1, (PI / 2, 0, 0)) for z in (-.14, .1)]
def sonnenschirm(k, p, r=.5, h=1.15, c=T, c2=WEISS):
    """Papierschirm"""
    n = 10; x, y, z = p; k.rod(0x5a3626, p, (x, y + h, z), .022, 4); V = [(x, y + h + .02, z)] + [(x + math.sin(i / n * TAU) * r, y + h - .2, z + math.cos(i / n * TAU) * r) for i in range(n)]
    for i in range(n): q = c if i % 2 else c2; faces(k, [V[0], V[1 + i], V[1 + (i + 1) % n]], [(0, 1, 2)], [rgb(q)], 't' if q == T else 'v'); faces(k, [V[0], V[1 + i], V[1 + (i + 1) % n]], [(0, 2, 1)], [tint(q, .7)], 't' if q == T else 'v')
def lampion(k, p, c=0xd8452f, s=1.):
    """Roter Papierlampion, leuchtet abends; p = Aufhängung oben"""
    dreh(k, [GOLD, 0xff8a50, 0xff9a5a, GOLD], [(.03 * s, -.26 * s), (.05 * s, -.24 * s), (.1 * s, -.15 * s), (.055 * s, -.06 * s), (.0, -.03 * s)], 7, 'g', p); k.rod(0x3a2a20, (p[0], p[1] - .04 * s, p[2]), p, .01, 3)
def fahnenschnur(k, a, b, n=10, durch=.25, C=(0x3f78c8, 0xf4efe2, 0xc8402f, 0x4f9a4a, 0xe8bf3a), w=.14, h=.17):
    """Schnur mit kleinen bunten Tüchern von a nach b; durch = Durchhang"""
    a, b = Vector(a), Vector(b); P = [a + (b - a) * (i / n) - Vector((0, durch * 4 * (i / n) * (1 - i / n), 0)) for i in range(n + 1)]; [k.beam(0x6a5a48, P[i], P[i + 1], .014, .014, 0) for i in range(0, n)]; r = math.atan2(-(b.z - a.z), b.x - a.x)
    for i in range(n): m = (P[i] + P[i + 1]) / 2; [flach(k, C[i % 5], (m.x, m.y - h, m.z), w, h, r + q) for q in (0, PI)]
def yak(k, p, ry=0, c=0x3a2c24, decke=True, s=1.):
    """Zottiges Yak mit Hörnern und Satteldecke"""
    with k.at(p, ry, s):
        k.ball(c, (0, .5, -.02), (.24, .25, .42), 1); k.ball(tint(c, 1.1), (0, .66, .2), (.19, .18, .2), 1); [k.cone(c, (e * .17, .42, z), .13, -.3, 5) for e in (1, -1) for z in (-.28, -.05, .2)]; [k.box(tint(c, .9), (e * .13, 0, z), (.1, .3, .11), b=0) for e in (1, -1) for z in (-.24, .24)]; k.ball(c, (0, .5, .48), (.11, .14, .17), 1); k.ball(0x8a7a6a, (0, .42, .62), (.07, .06, .06), 0)
        for e in (1, -1): k.rod(0xd8cdb8, (e * .09, .6, .46), (e * .24, .64, .5), .03, 5, .8); k.rod(0xd8cdb8, (e * .24, .64, .5), (e * .25, .82, .56), .024, 5, .3)
        k.cone(c, (0, .55, -.42), .07, -.4, 5)
        if decke: k.box(T, (0, .72, -.1), (.42, .05, .4), b=0, m='t'); [flach(k, T, (e * .235, .48, -.1), .38, .27, e * PI / 2, 't') for e in (1, -1)]
def elefant_(k, p, ry=0, s=.5, c=0x8f8883, decke=T):
    """Arbeitselefant mit Rückendecke"""
    with k.at(p, ry, s):
        k.ball(c, (0, 1.05, -.05), (.44, .46, .72), 1); [k.cyl(tint(c, .92), (e * .26, 0, z), .15, .75, 7, 1) for e in (1, -1) for z in (-.42, .4)]; k.ball(c, (0, 1.3, .72), (.29, .32, .3), 1); k.tube(c, [(0, 1.2, .95), (0, .85, 1.1), (0, .45, 1.08), (0, .28, 1.2)], .1, 6); [k.rod(0xf0e6d0, (e * .14, 1.08, .92), (e * .17, .9, 1.25), .045, 5, .4) for e in (1, -1)]; [k.ball(tint(c, .9), (e * .38, 1.3, .6), (.05, .28, .22), 0) for e in (1, -1)]; k.rod(c, (0, 1.15, -.74), (0, .6, -.85), .03, 4)
        if decke is not None: k.box(decke, (0, 1.5, -.08), (.5, .05, .62), b=0, m='t' if decke == T else 'v'); [faces(k, [(e * .46, 1.48, .24), (e * .46, 1.48, -.4), (e * .47, .95, -.4), (e * .47, .95, .24)], [(0, 3, 2, 1) if e < 0 else (0, 1, 2, 3)], [rgb(decke)], 't' if decke == T else 'v') for e in (1, -1)]; k.beam(GOLD, (.25, 1.55, -.4), (-.25, 1.55, -.4), .04, .04, 0)
def dschunke(k, p, ry=0, l=1.5, c=0x8a5a34, segel=T, latten=5, h=1.2):
    """Kleines Boot mit Lattensegel"""
    with k.at(p, ry): boot(k, (0, 0, 0), 0, l, c, False); k.rod(0x5a3626, (0, .1, .05), (0, h + .25, .05), .03, 5); W = lambda t: .32 + .22 * math.sin(t * 2.4); [[faces(k, [(.04, .3 + h * .85 * i / latten, .05), (.04, .3 + h * .85 * (i + 1) / latten, .05), (.04 + .04, .3 + h * .85 * (i + 1) / latten, .05 - W((i + 1) / latten)), (.04 + .04, .3 + h * .85 * i / latten, .05 - W(i / latten))], [(0, 1, 2, 3) if s > 0 else (3, 2, 1, 0)], [tint(segel, 1 if i % 2 else .88)], 't' if segel == T else 'v') for i in range(latten)] for s in (1, -1)]
def naga(k, p, ry=0, s=1., c=0xb9a88a, c2=None, koepfe=5, leib=.0):
    """Nagaschlange: gefächerte Hauben auf gebogenem Hals, blickt nach +z; leib = Länge des Geländers dahinter"""
    with k.at(p, ry, s):
        c2 = c2 or tint(c, 1.12); k.rod(c, (0, 0, 0), (0, .34, .16), .11, 6, .95); n = koepfe; F = [(math.sin(a) * .36, .36 + math.cos(a) * .36) for a in [(i / (n - 1) - .5) * 2.1 for i in range(n)]]; V = [(-.1, .22, .16), (.1, .22, .16)] + [(x, y, .2) for x, y in F[::-1]]; faces(k, V, [tuple(range(len(V)))], [rgb(c2)]); faces(k, [(x, y, z - .07) for x, y, z in V], [tuple(reversed(range(len(V))))], [tint(c, .8)]); [k.ball(c2, (x, y + .02, .22), (.075, .09, .08), 0) for x, y in F]; leib and [k.beam(c, (0, .12, 0), (0, .12, -leib), .15, .16, 0)]
def drachenzier(k, p, ry=0, s=1., c=GOLD):
    """Geschwungener Firstdrache: Hals, Maul, Hörner; blickt nach +z"""
    with k.at(p, ry, s): k.tube(c, [(0, 0, -.1), (0, .12, .02), (0, .24, -.02), (0, .32, .08)], .05, 5); k.box(c, (0, .28, .14), (.1, .09, .18), b=0); [k.rod(c, (e * .03, .36, .06), (e * .08, .5, -.06), .018, 4, .3) for e in (1, -1)]
def steinloewe(k, p, s=1., ry=0, c=0xd8d4ca):
    """Sitzender Wächterlöwe auf Sockel"""
    with k.at(p, ry, s): k.box(tint(c, .85), (0, 0, 0), (.36, .24, .44), b=.02); k.ball(c, (0, .42, -.05), (.14, .2, .17), 1); k.ball(tint(c, 1.05), (0, .64, .06), (.16, .15, .15), 1); k.box(c, (0, .56, .2), (.12, .09, .08), b=0); [k.cyl(c, (e * .08, .24, .12), .045, .26, 5) for e in (1, -1)]
# ---------- Mauern ----------
def mauer_dach(k, hs=.42, hw=.34, t=.42, tw=.3, sc=0x8c8f94, sc2=(0x9fa2a6, 0x777b82, 0xaaa9a4), wc=0xf3eee2, band=None, dc=0x565c67, luke=0x2e2a2e, zu=.06, dh=.2, steine=True):
    """Mauerstück (Arm x 0 … 0,75) mit Steinfuß, verputzter Wand und Ziegelkrone; wiederholt sich alle 0,375. hw = 0: Ziegel direkt auf dem Stein"""
    k.ao, k.aos = .6, .35; y1 = hs + hw
    for z in (1, -1):
        with k.at((.375, 0, 0), 0 if z > 0 else PI):
            P = [(0, t / 2 + .02, sc), (hs, t / 2 - zu, tint(sc, 1.08)), (hs + .002, tw / 2 if hw else t / 2 - zu, sc2[0])] + ([(y1, tw / 2, wc)] if hw else []); [faces(k, [(x, y, q) for y, q in ((a[0], a[1]), (b[0], b[1])) for x in (-.375, .375)], [(0, 1, 3, 2)], [rgb(b[2])]) for a, b in zip(P, P[1:])]
            steine and [rel(k, mix(sc, k.pick(sc2), k.R(.3, 1)), (x, y, t / 2 - zu * y / hs), w, .16, .035) for x, y, w in ((-.27, .04, .2), (.02, .06, .24), (.28, .03, .16), (-.13, .23, .24), (.17, .22, .2)) if y + .16 < hs]
            if band is not None: flach(k, band, (0, y1 - .12, (tw / 2 if hw else t / 2 - zu) + .012), .75, .09, m='t' if band == T else 'v')
            luke is not None and hw and [flach(k, luke, (x, hs + hw * .35, tw / 2 + .008), .07, .1) for x in (-.1875, .1875)]
            zk = tw / 2 + .13; faces(k, [(x, y, q) for y, q in ((y1 - .02, zk), (y1 + .035, zk), (y1 + dh, 0)) for x in (-.375, .375)], [(0, 1, 3, 2), (2, 3, 5, 4)], [tint(dc, .7), rgb(dc)]); [k.beam(tint(dc, 1.2), (x, y1 + .05, zk), (x, y1 + dh + .01, .02), .06, .05, 0) for x in (-.28, -.09, .09, .28)]
    k.beam(tint(dc, .85), (0, y1 + dh + .02, 0), (.75, y1 + dh + .02, 0), .12, .1, 0)
def mauer_zinne(k, h=.72, t=.46, c=0x8e8f92, c2=(0x9fa0a2, 0x7d7f84, 0xa9a8a4), ck=None, zh=.24, lagen=5, band=None):
    """Ziegelmauer mit breiten Zinnen und Schießscharten (Große Mauer)"""
    k.ao, k.aos = .6, .35; ck = ck or c2[0]
    for z in (1, -1):
        with k.at((.375, 0, 0), 0 if z > 0 else PI):
            P = [(0, t / 2 + .06), (h, t / 2), (h + .01, t / 2 + .05), (h + .08, t / 2 + .05), (h + .08, 0)]; faces(k, [(x, y, q) for y, q in P for x in (-.375, .375)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(4)], [rgb(c), tint(c, .8), tint(ck, 1.05), tint(ck, .95)])
            for j in range(lagen): y = h * (j + .15) / lagen; [rel(k, k.pick(c2), (x + (.09 if j % 2 else 0) - .05, y, t / 2 + .06 * (1 - y / h) - .01), .17, h / lagen * .8, .025, b=.008) for x in (-.28, .0935) if k.r.random() < .75]
            band is not None and flach(k, band, (0, h - .13, t / 2 + .02), .75, .08, m='t' if band == T else 'v')
            for x in (-.1875, .1875): k.box(tint(ck, k.R(.95, 1.05)), (x, h + .08, t / 2 - .03), (.26, zh, .12), b=0); flach(k, 0x2a2622, (x, h + .14, t / 2 + .032), .06, .1)
# ---------- Säulenhallen und gestaffelte Dächer ----------
def saal(k, p, w, d, h, dach_, wand, tuer=None, so=.3, sc=(0xbfc1c4, 0xa9acb1, 0xd0d1d0), pc=0xa8362a, kc=None, vor=.4, n=4, tx=(0.,), tw=.56, th=.8, fen=None, fx=(), ry=0, stufen=True, pr=.07, sockel=None, basis=None):
    """Halle auf Steinterrasse: Wandkörper w × d, davor Säulengang der Tiefe vor (0 = ohne), Kraggebälk kc = (Farbe, Farbe2), Dach dach_(k, p, w, d) → Firsthöhe über allem. tx, fx = x-Stellen der Türen und Fenster. Gibt (Traufe, First, z der Wand) zurück"""
    D, zc = d + vor, vor / 2; z = d / 2
    with k.at(p, ry):
        if so: sockel(k, w + .36, D + .36, so, (0, zc)) if sockel else (k.box(sc[0], (0, 0, zc), (w + .36, so, D + .36), b=.02), k.box(sc[2], (0, so - .07, zc), (w + .44, .07, D + .44), b=0), [rel(k, k.pick(sc), (-w / 2 + (w * (i + .5)) / max(2, round(w / .5)), .03, zc + D / 2 + .18), w / max(2, round(w / .5)) * .9, so * .55, .03, b=.01) for i in range(max(2, round(w / .5)))])
        wand(k, (0, so, 0), w, h, d); [(tuer or tuer_art)(k, (x, so, z), tw, h * th) for x in tx]; fen and [fen(k, (x, so + h * .3, z), .36, h * .48) for x in fx]
        if vor:
            for i in range(n): x = (i / (n - 1) - .5) * (w - .12); k.cyl(basis or sc[2], (x, so, z + vor - .08), pr * 1.5, .07, 8); k.cyl(pc, (x, so + .05, z + vor - .08), pr, h - .05, 8)
            k.beam(pc, (-w / 2, so + h - .1, z + vor - .08), (w / 2, so + h - .1, z + vor - .08), .09, .12, 0)
        if kc: krag(k, (0, so + h + .05, zc), w, D, kc[0], kc[1])
        if stufen and so > .12: m = max(2, round(so / .13)); treppe(k, ((tx or (0,))[0], 0, zc + D / 2 + .2), tw * 1.5, m, c=sc[1], h=so / m, tief=.15)
        f = dach_(k, (0, so + h, zc), w, D)
    return p[1] + so + h, p[1] + f, z
def stockwerke(k, p, w, d, H, dach_, schuerze, wand, schmal=.76, kc=None, fen=None, fw_=.3, sprung=.1):
    """Gestaffelter Bau: H = Liste der Wandhöhen; zwischen den Geschossen ein umlaufendes Schleppdach schuerze(k, p, w, d), oben dach_(k, p, w, d) → Firsthöhe"""
    x, y, z = p
    for i, h in enumerate(H):
        W, D = w * schmal ** i, d * (schmal ** i); wand(k, (x, y, z), W, h, D); fen and [fen(k, (x - W / 2 + W * (j + .5) / max(1, round(W / .6)), y + h * .3, z + D / 2), fw_, h * .5) for j in range(max(1, round(W / .6)))]; y += h; kc and krag(k, (x, y + .04, z), W, D, kc[0], kc[1], .11, .13)
        if i < len(H) - 1: schuerze(k, (x, y, z), W, D); y += sprung
    return dach_(k, (x, y, z), W, D)
def steinmauer(k, a, b, h=.5, c=0xb3a48c, c2=(0xc4b69c, 0x9f927e, 0xd0c4ac), deck=None, grat=0x4a5264, t=.2, putz=None):
    """Niedrige Hofmauer von a nach b (x, z) mit Ziegelkrone; putz = Farbe des oberen Felds"""
    L = math.dist(a, b); ry = math.atan2(-(b[1] - a[1]), b[0] - a[0]); n = max(2, round(L / .3))
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), ry): k.box(c, (0, 0, 0), (L, h, t), b=0); putz is not None and [flach(k, putz, (0, h * .45, e * (t / 2 + .006)), L, h * .55, 0 if e > 0 else PI) for e in (1, -1)]; [rel(k, k.pick(c2), (-L / 2 + L * (i + .5) / n, h * (.05 + .34 * (i % 2) * (putz is None)), e * t / 2) if e > 0 else (-L / 2 + L * (i + .5) / n, h * .05, -t / 2), L / n * .8, h * .3, .025, 0 if e > 0 else PI, b=.01) for i in range(n) for e in (1, -1)]; deck and dach(k, (0, h, 0), L, t, .16, 0, .11, .02, sag=0, deck=deck, giebel=None, rand=None, first=grat)
def hafen_ost(k, A, haus, kaic=None, fracht=None, segel=T, rauch=(1.5, 0, -2.3)):
    """Hafen mit eigenem Speicherhaus: haus(k) baut es an Land (Mitte x −0,45, z −1,85, Vorderwand z um −1,05). Kai, Stege, Kran, Dschunke, Fracht; rauch = Feuerstelle an Land"""
    platz(k, (0, 0, -1.9), 4.3, 2.2, A.platz, n=14); kai(k, *(kaic or (A.stein[0], A.stein[1:] * 2))); stege(k, pc=A.holz); haus(k); kran(k, (1.62, .18, -.75), .15, 2.1, 1.45); herdstelle(k, rauch, .2, True, True, A.stein)
    (fracht or (lambda k: (kruege(k, (-1.9, .2, -.35), 3, 1.1), strohballen(k, (.35, .2, -.35), 3))))(k); kiste(k, (-.95, .2, -.35), .34, .2); korb(k, (-.5, .2, -.4), .17, ware=(0xa9bcc2, 0x8fa4ac)); netz(k, (1.05, 0, -.72), .7, .6); [mastlaterne(k, (x, .2, 2.6), .7) for x in (1.98, -1.98)]; sack(k, (1.6, .22, .7)); kiste(k, (-1.85, .22, 1.1), .3, .1); anker(k, 'laterne', (1.1, .2, 0)); anker(k, 'schlot', (-1.4, 1.1, -2.6), 1.4, .14)
def feldfahne(k, p, h=1.8, w=.62, l=.5, zeichen=None, saum=0xf0c34a, holz=0x6b432a, art='zacken', spitze=GOLD):
    """Große Feldfahne in Spielerfarbe mit Flammensaum: art = zacken (rechteckig) | dreieck"""
    x, y, z = p; k.rod(holz, p, (x, y + h, z), .03, 5, .8); k.cone(spitze, (x, y + h, z), .05, .16, 5); y1 = y + h - .06; n = 4; W = lambda t: .05 * math.sin(t * 5) * t
    P = [(t, v) for t in [i / n for i in range(n + 1)] for v in (0, 1)]; H = lambda t, v: y1 - l * (v if art == 'zacken' else .5 + (v - .5) * (1 - t * .96)); V = [(x + .03 + w * t, H(t, v), z + W(t)) for t, v in P]
    faces(k, V, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n)], [tint(T, 1 - .04 * i) for i in range(n)], 't'); faces(k, [(a, b, c - .008) for a, b, c in V], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)], [tint(T, .9)] * n, 't')
    if saum is not None:
        for v in (0, 1):
            for i in range(n): a, b = i / n, (i + 1) / n; m = (a + b) / 2; s_ = 1 if v == 0 else -1; A_, B_, C_ = (x + .03 + w * a, H(a, v), z + W(a)), (x + .03 + w * b, H(b, v), z + W(b)), (x + .03 + w * (m + .06), H(m, v) + s_ * .1, z + W(m)); [faces(k, [A_, B_, C_], [q], [rgb(saum)]) for q in ((0, 1, 2), (0, 2, 1))]
    if zeichen:
        for q in (0, PI):
            with k.at((x + .03 + w * (.42 if art == 'zacken' else .28), y1 - l * .5, z + W(.4) * .9), q): zeichen(k, l * (.34 if art == 'zacken' else .24))
def klein(f, s=.95):
    """Ganzes Gebäude um s verkleinern (Gerüst, das über das alte Maß ragt)"""
    def g(k):
        with k.at((0, 0, 0), 0, s): f(k)
    return g
# ---------- Truppen (Maße und Grundteile aus stilkit.py, erst beim Aufruf geladen) ----------
HAAR_OST = 0x2a211f
def schwarzhaar(c=HAAR_OST):
    """Haar, Brauen und Bärte der ganzen Datei dunkel (vor volk() aufrufen)"""
    import stil as S; S.HAAR[:] = [rgb(c)] * 4
def spitzbart(k, l=.1, c=HAAR_OST, schnurr=True):
    """Schmaler Kinnbart mit dünnem Schnurrbart"""
    import stilkit as K
    with K.im_kopf(k): K.rohr(k, c, [(0, .034, .066, .02, .012), (0, .01, .072, .017, .014), (0, .01 - l * .6, .076, .01, .009), (0, .01 - l, .078, .002, .002)], 8, 2); schnurr and [K.rohr(k, c, [(0, .062, .084, .007, .006), (s * .026, .056, .078, .007, .006), (s * .046, .03, .066, .002, .002)], 6, 2) for s in (1, -1)]
def dutt(k, band=None, c=HAAR_OST, hoch=.0):
    """Straffes Haar mit Knoten auf dem Scheitel; band = Stirntuch"""
    import stilkit as K; K.haar(k, 'dutt', c, None)
    with K.im_kopf(k): band is not None and K.reifband(k, band, .112, .0815, .024)
def rueckenfahne(k, c=T, zeichen=None, h=.44, w=.17, y=.72, x=0., c2=WEISS, schraeg=0.):
    """Sashimono: schmale Fahne am Stab auf dem Rücken"""
    import stilkit as K
    with K.wichtig(k), k.at((x, .3, -.125), 0, 1, -.06, schraeg):
        K.rohr(k, 0x3a302c, [(0, 0, 0, .009, .009), (0, y, 0, .008, .008)], 6, 1); K.rohr(k, 0x3a302c, [(-.01, y - .01, 0, .006, .006), (w + .01, y - .01, 0, .006, .006)], 5, 1, up=(0, 1, 0)); K.tuch(k, c, lambda u, v: (.008 + w * u, y - .015 - h * v, .012 * math.sin(v * 5) * u), 2, 5); [K.platte(k, c2, [(-w * .46, -.018), (w * .46, -.018), (w * .46, .018), (-w * .46, .018)], .004, (w * .52, y - .05, q_ * .008), (0, 0 if q_ > 0 else PI, 0), m='v') for q_ in (1, -1)]
        if zeichen:
            for q_ in (1, -1):
                with k.at((w * .52, y - h * .5, q_ * .012), 0 if q_ > 0 else PI): zeichen(k)
def langbogen(k, H, L=.5, c=0x2c2a33, band=0xb5392c, tief=.36):
    """Yumi: sehr langer Bogen, unter der Mitte gegriffen"""
    import stilkit as K
    with k.at(H, 0, 1, 0, .2):
        o, u = L * 1.12, L * tief * 1.5
        with K.fern_fest(k): K.rohr(k, c, [(0, -u, -.1, .006, .006), (0, -u * .8, -.05, .01, .009), (0, -u * .35, .008, .013, .011), (0, 0, .018, .014, .013), (0, o * .4, .02, .0125, .011), (0, o * .78, -.045, .01, .008), (0, o, -.12, .005, .005)], 8, 3, up=(1, 0, 0))
        [K.rohr(k, band, [(0, y, z, .0155, .0155), (0, y + .02, z, .0155, .0155)], 8, 1, up=(1, 0, 0)) for y, z in ((.05, .019), (.16, .021), (-.07, .013))]; K.rohr(k, 0xf2ead6, [(0, -u, -.1, .0028, .0028), (0, o, -.12, .0028, .0028)], 5, 1, up=(1, 0, 0))
def hornbogen(k, H, L=.33, c=0x3a302c, innen=0xe0c48a):
    """Kurzer Kompositbogen mit weit nach vorn schwingenden Enden"""
    import stilkit as K
    with k.at(H, 0, 1, 0, .2):
        with K.fern_fest(k): K.rohr(k, c, [(0, -L * .86, .05, .005, .005), (0, -L, -.02, .01, .009), (0, -L * .62, -.075, .014, .011), (0, -L * .2, .004, .015, .012), (0, 0, .016, .0145, .0145), (0, L * .2, .004, .015, .012), (0, L * .62, -.075, .014, .011), (0, L, -.02, .01, .009), (0, L * .86, .05, .005, .005)], 8, 3, up=(1, 0, 0))
        K.rohr(k, innen, [(0, -.045, .02, .018, .018), (0, .045, .02, .018, .018)], 8, 1, up=(1, 0, 0)); K.rohr(k, 0xf2ead6, [(0, -L * .9, .03, .0028, .0028), (0, 0, -.075, .0028, .0028), (0, L * .9, .03, .0028, .0028)], 5, 1, up=(1, 0, 0))
def rundhut(k, c=0x26222a, r=.15, krone=.075, hoch=.06, band=T, zier=None, busch=None, filz=True):
    """Breitkrempiger Filz- oder Eisenhut mit runder Krone (Jeonrip, Ming-Hut); busch = Haarbusch auf der Spitze"""
    import stilkit as K
    with K.im_kopf(k):
        K.dreh(k, [tint(c, .6), c, tint(c, 1.35), c, tint(c, 1.2), tint(c, 1.3)], [(.05, .122), (r, .112), (r + .002, .12), (krone + .012, .136), (krone * .95, .136 + hoch * .7), (krone * .5, .136 + hoch * 1.15), (0, .136 + hoch * 1.25)], 24, mt(c), (0, 0, -.006), defo=lambda a, R, y: (R * (1 - .16 * max(0, math.cos(a)) * (R > .1)), y)); band is not None and K.dreh(k, band, [(krone + .012, .138), (krone + .014, .139), (krone + .01, .156), (krone + .004, .157)], 20, mt(band), (0, 0, -.006)); zier and K.dreh(k, zier, [(.012, .134 + hoch * 1.2), (.01, .16 + hoch * 1.2), (0, .175 + hoch * 1.2)], 8)
        busch is not None and K.rohr(k, busch, [(0, .145 + hoch * 1.2, 0, .012, .012), (0, .19 + hoch * 1.2, -.01, .024, .024), (0, .16 + hoch * 1.2, -.05, .024, .022), (0, .1 + hoch, -.085, .006, .006)], 9, 2, mt(busch), (1.1, .8))
def topfhelm(k, c=0x8d97a5, rand=GOLD, busch=T, nacken=T, schirm_=True, h=.1, platten=0):
    """Ostasiatischer Helm: runde Glocke mit Stirnschirm, hohe Spitze mit Busch, Nackentuch aus Platten"""
    import stilkit as K
    with K.im_kopf(k):
        K.haube(k, c, [(.086, .108), (.091, .118), (.088, .145), (.066, .175), (.03, .192), (0, .197)], .03); K.reifband(k, rand, .112, .089, .014); K.rohr(k, rand, [(0, .125, .094, .01, .006), (0, .16, .078, .009, .006), (0, .192, .02, .008, .006)], 6, 2); schirm_ and K.schirm(k, tint(c, .8), .124, .03); nacken is not None and [K.nackenschutz(k, cc, .05, .5, 12, .112 - .042 * i, .012, mt(cc), .09 + .012 * i) for i, cc in enumerate((nacken, rand if platten else tint(nacken, .85), nacken)[:3 if platten else 2])]
        K.rohr(k, rand, [(0, .19, 0, .014, .014), (0, .2 + h, 0, .005, .005)], 7, 1)
        if busch is not None: K.rohr(k, busch, [(0, .2 + h, 0, .008, .008), (0, .215 + h, -.006, .026, .026), (0, .17 + h, -.03, .03, .028), (0, .12 + h, -.045, .008, .008)], 9, 2, mt(busch), (1.15, .8))
def nietenrock(k, c=T, niete=GOLD, saum=None, l=.1, w=.15, guertel_=LED2, n=4):
    """Knielanger Stoffpanzer mit Nietenreihen (Dujeonggap, Brigantine)"""
    import stilkit as K; hemd_ = K.hemd(k, c, 1.07, 1.09); K.schoss(k, c, l, w, .29, 0, .0, saum); K.rohr(k, saum or tint(c, .8), [(0, .47, .1, .01, .006), (0, .38, .112, .01, .006), (0, .285, .102, .01, .006), (0, l + .01, w * .88, .012, .006)], 6, 2, mt(saum or c), up=(0, 0, 1)); guertel_ is not None and K.guertel(k, guertel_)
    for y in ((.43, .36, .22, .15) if K.FEIN[0] else (.4, .2)):
        m = K.q(12, 6); a, b = (K.rad(y)[0] * 1.075, K.rad(y)[1] * 1.1 + K.rad(y)[2]) if y > .29 else ((lambda t: (.1 + (w - .1) * t, (.1 + (w - .1) * t) * .87))((.29 - y) / (.29 - l))); [K.kugel(k, niete, (math.sin(j / m * TAU + .26) * a, y, math.cos(j / m * TAU + .26) * b), (.008, .008, .006), 5) for j in range(m)]
# ---------- Belagerungsgeräte ----------
def g_nobori(k, p, h=.8, w=.16, l=.5, zeichen=None, holz=0x38303a, c=T):
    """Standfahne am Gerät, Tuch zur +x-Seite"""
    from stilgkit import walze, tuch
    x, y, z = p; walze(k, holz, p, (x, y + h, z), .013, .011, 5); walze(k, holz, (x - .01, y + h - .02, z), (x + w + .02, y + h - .02, z), .009, .009, 4); a, b = x + .01, x + .01 + w; t, u = y + h - .03, y + h - .03 - l; tuch(k, [(a, t, z), (b, t, z), (b, u, z + .03), (a, u, z + .03)], c, None, 4)
    if zeichen:
        for q in (0, PI):
            with k.at((x + .01 + w / 2, t - l * .45, z + .015 + (.022 if q == 0 else -.022)), q): zeichen(k, w * .36)
def g_bambus(k, a, b, r=.045, c=0xc4ad58, n=5):
    """Bambusrohr mit Knoten"""
    from stilgkit import walze
    a, b = Vector(a), Vector(b); walze(k, c, tuple(a), tuple(b), r, r * .85, 7); [walze(k, tint(c, .75), tuple(a + (b - a) * (i / n)), tuple(a + (b - a) * (i / n + .015)), r * 1.15, r * 1.15, 7) for i in range(1, n)]
