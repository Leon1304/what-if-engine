# Eigene Schiffe je Volk (js/ships.js): Kriegsschiff u_war_v<f> für jedes Volk außer den Nordmännern, dazu Lastkahn u_cog_v<f> und Truppenschiff u_troop_v<f> dort, wo das gemeinsame Modell nicht passt.
# Bug +z, Wasserlinie y 0, Teile mast (Drehpunkt Mastfuß), oarL (+x), oarR (−x) wie in sea.py. Länge rund 4 (Krieg), 4 (Lastkahn), 5,6 (Truppen), Deck der Kriegsschiffe .25, Bug- und Heckdeck .41/.42: dort steht die Besatzung aus js/pose.js.
# Zeichen, Segelmuster und Figuren sind frei erfunden, nur die Bauart folgt dem Vorbild.
from sea import *
from nations import lat, mt
from merc import pipe, band, dot, srev, bandA
SCHW, SCHW2, ROTBR, HELLH, SCHILF, SCHILF2, BAMB, LACK, WEISSL, GLUT = 0x3a2c24, 0x2a211c, 0x7a4430, 0xa87a4a, 0xc9ab62, 0xa88a48, 0xd0b26a, 0x9a2e22, 0xf2ead8, 0xff8a34
plk = lambda a, b: (lambda j, i: (mix(a, b, (j * .45 + i * .09) % 1), 'v'))      # Planken aus zwei Tönen
def streif_(a, b, top): return lambda j, i: top(i) if j == 0 else (mix(a, b, (j * .45 + i * .09) % 1), 'v')
zwei = lambda c, m='v': (lambda i: (T, 't') if i % 2 == 0 else (c, m))
def rumpf(k, L=4.0, w=.5, top=.44, bow=.2, stern=.3, keel=-.33, rake=(.12, .3), col=None, deck=.25, n=12, e=3.4, strips=3, rail=DARK, ends=(None, None), full=.5, pb=4, th=.045):
    h = Hull(L, lambda u: w * (1 - .95 * abs(u) ** e), lambda u: top + bow * max(0, u) ** pb + stern * max(0, -u) ** pb, lambda u: keel + .22 * abs(u) ** 4, full, rake)
    shell(k, h, col or plk(0x8a5530, 0x6e4224), n, 4, deck, th, .02, strips=strips, rail=rail, rh=.022, ends=ends); return h
def bug(h, q=1, dy=0., dz=0.): y = h.top(q); return (0, y + dy, h.z(q, y) + q * dz)      # Spitze des Stevens an Bug (1) oder Heck (−1)
def decks(k, h, c=(CUT, WOOD2), wall=WOOD): dais(k, h, (.58, .74, .95), .41, .25, c, wall); dais(k, h, (-.98, -.82, -.6), .42, .25, c, wall)
def riemen(k, x=.5, y=.22, n=7, z0=-1.03, d=.36, c=PINE, tip=None, l=.6, lo=-.17):
    for s in (1, -1): oars(k, s, (x, y, 0), [z0 + i * d for i in range(n)], (-.1, .03), (l, lo), .016, c, bl=.17, bw=.055, tip=tip)
def ruder(k, z=-1.75, x=.5, c=PINE, beide=True): [(k.tube(c, [(q * (x - .26), .76, z + .4), (q * (x - .06), .5, z + .1), (q * x, -.25, z - .15)], [.018, .02, .02], 4), k.box(c, (q * x, -.36, z - .18), (.03, .32, .13), b=0)) for q in ((1, -1) if beide else (1,))]
def auge(k, h, u, y, r=.075, c=CREAM):
    """Aufgemaltes Auge am Bug, beide Seiten"""
    for s in (1, -1):
        O = lambda a, b, o: h.q(u + a, y + b, o, s); fq(k, [O(-r * .62, 0, .014), O(0, r * .62, .014), O(r * .72, 0, .014), O(0, -r * .62, .014)], (s, 0, 0), c, jit=0); fq(k, [O(-r * .22, 0, .019), O(0, r * .36, .019), O(r * .24, 0, .019), O(0, -r * .36, .019)], (s, 0, 0), OBSI, jit=0)
def sporn(k, z=2.0, c=BRONZE, L=.42, y=.03, drei=False):
    with k.at((0, y, z)):
        V = [(-.1, .1, 0), (.1, .1, 0), (.1, -.1, 0), (-.1, -.1, 0), (-.035, .055, L), (.035, .055, L), (.035, -.02, L), (-.035, -.02, L)]; k.add(V, [(4, 7, 6, 5), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], c); k.box(0x7c5230, (0, -.09, -.22), (.16, .18, .3), b=0)
        [k.box(tint(c, 1.15), (0, yy, L * .6), (.17 if drei else .15, .024, L * (.9 if drei else .55)), b=0) for yy in ((.09, .02, -.05) if drei else (.045, -.02))]
def rund_(k, p, r, ry, c=T, rim=GOLD, zeichen=0):
    """Schild an der Bordwand"""
    with k.at(p, ry, 1, -.12):
        O = [(math.sin(a), math.cos(a)) for a in [(i + .5) / 8 * TAU for i in range(8)]]; k.add([(a * r, b * r, -.012) for a, b in O], [tuple(range(8))], WOOD2); k.add([(a * r, b * r, -.012) for a, b in O] + [(a * r, b * r, .01) for a, b in O], [(i, (i + 1) % 8, 8 + (i + 1) % 8, 8 + i)[::-1] for i in range(8)] + [tuple(range(15, 7, -1))], rim)
        k.add([(a * r * .83, b * r * .83, .013) for a, b in O] + [(0, 0, .035)], [(8, (i + 1) % 8, i) for i in range(8)], c, 't' if c is T else 'v')
        if zeichen == 0: k.add([(.04, 0, .028), (0, .04, .028), (-.04, 0, .028), (0, -.04, .028), (0, 0, .06)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], rim)
        elif zeichen == 1: [k.box(CREAM, (0, 0, .026), (r * 1.5, .03, .008), (0, 0, a), b=0) for a in (.6, -.6)]
def schilde(k, h, Z, r=.16, c=(T,), rim=GOLD, z=0, y=.44): [rund_(k, (s * (h.x(q / h.L, y - .02) + .035), y, q), r, s * PI / 2 - .06 * q * s, c[i % len(c)], rim, z) for s in (1, -1) for i, q in enumerate(Z)]
def ovale(k, h, Z, c=(T,), m2=0x2a2420, y=.42, hh=.26, w=.12):
    """Hochovale Fellschilde"""
    for s in (1, -1):
        for i, q in enumerate(Z):
            with k.at((s * (h.x(q / h.L, y - .05) + .04), y, q), s * PI / 2, 1, -.12):
                O = [(math.sin(a) * w, math.cos(a) * hh) for a in [(j + .5) / 8 * TAU for j in range(8)]]; cc = c[i % len(c)]; k.add([(a, b, 0) for a, b in O], [tuple(range(7, -1, -1)), tuple(range(8))], cc, 't' if cc is T else 'v'); [k.box(m2 if cc != m2 else CREAM, (x, yy, .008), (.028, .04, .006), b=0) for x in (-.03, .03) for yy in (-.13, -.04, .05, .14)]; k.rod(WOOD2, (0, -hh * 1.15, .012), (0, hh * 1.2, .012), .009, 3)
# ---------- Segel ----------
def lateiner(k, z=0., H=2.1, L=2.3, B=.34, tilt=.62, c=(T, T), m='t', y0=.42, stripe=None, r=.045, wood=WOOD, seg=5):
    """Dreieckssegel an schräger Rute: Rute von vorn unten nach hinten oben, Schothorn hinten unten; bauscht zur Seite (+x)"""
    k.rod(wood, (0, 0, z), (0, H, z), r, 7, .6); M = Vector((.05, H * .9, z)); d = Vector((0, math.sin(tilt), -math.cos(tilt))); a, b = M - d * L * .52, M + d * L * .56; k.rod(WOOD2, a, b, .026, 5, .6); C_ = Vector((.1, y0, z - L * .42)); ny = 4
    f = lambda i, j: (lambda P: (P.x + B * math.sin(PI * min(1, i / seg * .85 + .1)) * math.sin(PI * (j / ny) * .8 + .2), P.y, P.z))((a + d * .1).lerp(b - d * .08, i / seg).lerp(C_ if i > 0 else a.lerp(C_, .12), j / ny * (.97 if i else 1)))
    for i in range(seg):
        for j in range(ny): s = stripe is not None and i % 2 == 1; two(k, [f(i, j), f(i, j + 1), f(i + 1, j + 1), f(i + 1, j)], [(0, 1, 2, 3)], stripe if s else tint(c[0], (1, .93)[(i + j) % 2]), 'v' if s else m)
    [ropeline(k, [(0, H * .92, z), (q * .44, .1, z - .3)], .009) for q in (1, -1)]; ropeline(k, [f(seg, ny), (.25, .12, z - L * .5)], .009); return f
def dschunke(k, z=0., H=2.2, w=1.15, n=5, y0=.5, c=(T, 't'), c2=(CREAM, 'v'), ry=.5, B=.14, r=.05):
    """Mattensegel mit Bambuslatten, Oberkante schräg"""
    k.rod(WOOD, (0, 0, z), (0, H, z), r, 7, .6)
    with k.at((0, 0, z + .05), ry):
        dh = (H * .96 - y0) / n; P = lambda i, u: (-w * .36 + w * u * (1 - .1 * i / n) + .02 * i, y0 + dh * i + .1 * u * i / n + (.16 * u if i == n else 0), .05 + B * math.sin(PI * u))
        for i in range(n):
            q = c if i % 2 == 0 else c2
            for j in range(3): two(k, [P(i, j / 3), P(i, (j + 1) / 3), P(i + 1, (j + 1) / 3), P(i + 1, j / 3)], [(0, 1, 2, 3)], tint(q[0], (1, .94)[j % 2]), q[1])
        for i in range(n + 1): pipe(k, BAMB, [P(i, 0), P(i, .5), P(i, 1)], .014, 4, caps=(False, False))
    [ropeline(k, [(0, H * .95, z), (q * .42, .1, z - .35)], .009) for q in (1, -1)]
def rah(k, z=0., H=2.2, w1=1.36, w2=1.26, y1=1.9, y2=.66, B=.36, stripe=None, zeichen=True, r=.048, pen=True, edge=None, wood=WOOD, zc=GOLD):
    k.rod(wood, (0, 0, z), (0, H, z), r, 7, .6); nx = 6 if stripe is not None else 5
    if stripe is not None:
        f = lambda i, j: ((w1 + (w2 - w1) * j / 4) * (i / nx - .5), y1 + (y2 - y1) * j / 4 + .1 * (1 - (2 * i / nx - 1) ** 2) * j / 4, z + .05 + B * math.sin(PI * .82 * j / 4) * (1 - .72 * abs(2 * i / nx - 1) ** 2))
        for i in range(nx):
            for j in range(4): s = i % 2; two(k, [f(i, j), f(i, j + 1), f(i + 1, j + 1), f(i + 1, j)], [(0, 1, 2, 3)], tint(stripe if s else T, (1, .94)[j % 2]), 'v' if s else 't')
    else: f = sheet_(k, w1, w2, y1, y2, z + .05, B, 5, 4, arch=.12, edge=edge)
    yard_(k, w1, y1 + .02, z + .05, r=.026); pen and pennon(k, (0, H - .06, z), .55, .17); [ropeline(k, [(0, H * .9, z), (q * .46, .1, z - .32)], .009) for q in (1, -1)]; ropeline(k, [(0, H * .92, z), (0, .12, z - 1.4)], .009); [ropeline(k, [(q * w2 * .49, y2 + .03, z + .08), (q * .42, .1, z - .75)], .008) for q in (1, -1)]
    if zeichen: crest(k, f, nx / 2, 2., .78, .76, zc)
    return f
def mast_(k, f, y=.31, z=.05):
    with k.part('mast', (0, y, z)): f(k)
def zinnen(k, x0, x1, z0, z1, y, h=.2, c=WOOD, cap=GOLD, top=T, tm='t', off=True):
    """Kampfplattform: Brüstung mit Zinnen und Farbband auf Pfosten"""
    k.box(CUT, ((x0 + x1) / 2, y - .04, (z0 + z1) / 2), (x1 - x0, .04, z1 - z0), b=0)
    for a, b, ax in (((x0, z0), (x1, z0), 0), ((x0, z1), (x1, z1), 0), ((x0, z0), (x0, z1), 1), ((x1, z0), (x1, z1), 1)):
        L = abs(b[1 - 0] - a[1]) if ax else abs(b[0] - a[0]); mx, mz = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2; D = (lambda l, w=.04: (w, None, l)) if ax else (lambda l, w=.04: (l, None, w)); d = D(L + .04); k.box(top, (mx, y, mz), (d[0], h * .6, d[2]), b=0, m=tm); d = D(L + .06, .055); k.box(cap, (mx, y + h * .58, mz), (d[0], .025, d[2]), b=0); n = max(2, round(L / .17))
        for i in range(n): t = (i + .5) / n; d = D(L / n * .55); k.box(c, (a[0] + (b[0] - a[0]) * t, y + h * .6, a[1] + (b[1] - a[1]) * t), (d[0], h * .42, d[2]), b=0)
def last(k, s=1., y=.32, z=-1.1, art=0):
    """Ladung am Heck: Fässer, Körbe, Säcke oder Krüge"""
    if art == 0: cask(k, (.48 * s, y, z), .8); cask(k, (.24 * s, y, z - .06), .7); crate(k, (-.34 * s, y, z), .26, .2)
    elif art == 1: [lat(k, [(.03, 0), (.09, .06), (.11, .17), (.06, .27), (.045, .32), (.06, .34)], c, 7, (x * s, y, z + d)) for x, d, c in ((.46, 0, 0xb5673a), (.25, -.08, 0xc47a48), (-.42, .02, 0xb5673a))]; k.blob(0xd2b98a, (-.2 * s, y + .08, z), (.11, .1, .12), 0)
    else: [k.cyl(c, (x * s, y, z + d), .1, .17, 8, 1.25) for x, d, c in ((.45, 0, STRAW), (.22, -.06, STRAW2), (-.42, 0, STRAW))]; [k.ball(c, (x * s, y + .19, z + d), .055, 0) for x, d, c in ((.42, .03, 0xe6a52e), (.49, -.03, 0xd8602e), (.22, -.06, 0x7fae4a), (-.42, 0, 0xe6a52e))]; k.blob(0xd2b98a, (-.2 * s, y + .08, z), (.11, .1, .12), 0)
# ---------- Kriegsschiffe ----------
def u_war_v0(k):                                                        # Bogenkogge: gedrungen, Kampfkastelle an Bug und Heck, Mastkorb, gestreiftes Segel
    h = rumpf(k, 3.9, .58, .48, .16, .2, -.36, (.3, .14), streif_(0x94633a, 0x75492a, zwei(CREAM)), rail=WOOD2, ends=(0x7c5230, None), e=3., full=.42); decks(k, h); stem(k, h, 1, up=.16, r=.05); k.box(DARK, (0, -.34, -2.0), (.05, .85, .2), b=0)
    zinnen(k, -.3, .3, 1.24, 1.72, .72, .2, WOOD); zinnen(k, -.42, .42, -1.86, -1.14, .82, .22, WOOD); [k.rod(WOOD2, (x, .3, z), (x, y, z), .026, 4) for x, z, y in ((.27, 1.27, .7), (-.27, 1.27, .7), (.4, -1.17, .8), (-.4, -1.17, .8), (.34, -1.8, .8), (-.34, -1.8, .8))]
    riemen(k, .56, .24, 5, -.8, .42); cask(k, (.3, .25, .75), .7); k.box(LEA, (-.3, .25, .7), (.16, .14, .24), b=0)
    def m(k): rah(k, 0, 2.3, 1.5, 1.44, 1.84, .66, .4, CREAM, r=.055); lat(k, [(.09, 0), (.15, .16), (.155, .2)], [WOOD2, GOLD], 8, (0, 1.96, 0)); k.cyl(DARK, (0, 1.95, 0), .1, .02, 8)
    mast_(k, m)
def u_war_v1(k):                                                        # Flussfeluke: schlank, zwei hohe Lateinersegel, helles Holz mit farbigem Band
    h = rumpf(k, 4.1, .47, .4, .4, .3, -.3, (.35, .2), streif_(0xb58a58, 0x94683e, lambda i: (T, 't')), rail=GOLD, e=2.8, pb=3); decks(k, h, (0xe0c08a, 0xb98a56)); stem(k, h, 1, 0x7a4a2a, .045, .3, curl=.22); stem(k, h, -1, 0x7a4a2a, .04, .1); auge(k, h, .82, .42, .07); k.box(DARK, (0, -.3, -2.08), (.04, .8, .18), b=0)
    schilde(k, h, [-1.0, -.5, 0, .5, 1.0], .14, (0xe0c08a, T), GOLD); riemen(k, .47, .2, 6, -.9, .36, HELLH); two(k, [(-.42, .95, -1.0), (.42, .95, -1.0), (.36, .9, -1.72), (-.36, .9, -1.72)], [(0, 1, 2, 3)], CREAM); two(k, [(-.42, .95, -1.0), (.42, .95, -1.0), (.42, .84, -.98), (-.42, .84, -.98)], [(0, 1, 2, 3)], T, 't'); [k.rod(WOOD2, (q * .4, .3, z), (q * .4, .94, z), .014, 4) for q in (1, -1) for z in (-1.02, -1.68)]
    mast_(k, lambda k: (lateiner(k, .5, 1.95, 2.3, .3, .72, stripe=CREAM), lateiner(k, -.85, 1.65, 1.8, .26, .72, y0=.62), pennon(k, (0, 1.9, .5), .5, .15)), .31, .05)
def u_war_v2(k):                                                        # Eisschnigge: dunkler Klinkerrumpf, eisenbeschlagener Bug, Widderkopf mit Hörnern, Felle, Pelzschilde
    h = rumpf(k, 4.0, .5, .44, .36, .34, -.33, (.2, .22), streif_(0x54443a, 0x3e322a, zwei(0xd8e4ea)), rail=0x2f2620, e=3.); decks(k, h, (0x9a8a78, 0x7a6a58), 0x5a4a3c); stem(k, h, 1, 0x3a2e26, .055, .16, curl=.04); stem(k, h, -1, 0x3a2e26, .05, .3, curl=-.1)
    k.add([(q * w, y, z) for q in (1, -1) for w, y, z in ((.0, .62, 2.12), (.12, .5, 1.86), (.13, .06, 1.8), (0, -.1, 1.98))], [(0, 3, 2, 1), (4, 5, 6, 7)], 0xa9b6c0); [k.box(0xc9d4dc, (0, y, 2.08 - (.5 - y) * .12), (.09, .03, .06), b=0) for y in (.1, .28, .46)]
    with k.at(bug(h, 1, -1.0, -2.1)): k.ball(0x6a5a4a, (0, 1.12, 2.16), (.1, .11, .14), 1, .1); k.cone(0x4a3e34, (0, 1.05, 2.26), .07, .12, 5, (PI / 2, 0, 0)); [pipe(k, 0xe6dcc4, [(q * .07, 1.18, 2.12), (q * .19, 1.24, 2.06), (q * .22, 1.12, 2.02), (q * .17, 1.04, 2.1)], [.036, .032, .022, .008], 5) for q in (1, -1)]; [k.box(0x8fe0ff, (q * .06, 1.15, 2.26), (.02, .025, .02), b=0, m='g') for q in (1, -1)]
    schilde(k, h, [-1.05 + i * .42 for i in range(6)], .155, (T, 0xd8e4ea), 0x8a969e, 1); riemen(k); [k.blob(c, (x, .28, z), (.16, .07, .2), 0, .14) for x, z, c in ((.2, .85, 0x8a7a68), (-.18, -.9, 0xb8b0a4))]; ruder(k, beide=False)
    mast_(k, lambda k: rah(k, 0, 2.2, 1.44, 1.34, 1.9, .68, .36, 0xe4ecf0, zc=0x9fb4c0))
def u_war_v3(k):                                                        # Glutgaleere: geschwärzter Rumpf mit Eisenplatten, Glutbecken am Bug, Esse mittschiffs, dunkelrotes Segel mit Glutrand
    h = rumpf(k, 4.0, .52, .46, .2, .3, -.34, (.14, .3), streif_(0x3e332e, 0x2c2522, lambda i: (0x6a6f76, 'v') if i % 2 else (0x575c63, 'v')), rail=0x8a4a2a, e=3.4); decks(k, h, (0x7a6252, 0x5a463a), 0x3a2e28); stem(k, h, 1, 0x2c2522, .05, .1); sporn(k, 1.98, 0x5c6168, .46, drei=True); stem(k, h, -1, 0x2c2522, .045, .22, curl=-.2)
    [dot(k, 0x9aa0a8, (s * (h.x(z / 2, .42) + .02), .42, z), .018) for s in (1, -1) for z in [-1.5 + i * .3 for i in range(11)]]; lat(k, [(.07, 0), (.05, .16), (.17, .24), (.2, .36)], [0x4c5158, 0x4c5158, 0x5f656c], 8, (0, .52, 1.72), cap=False); k.ball(GLUT, (0, .87, 1.72), (.16, .07, .16), 0, .2, m='g'); [k.cone(c, (x, .88, 1.72 + z), r, H, 5, (0, 0, 0), m='g') for x, z, r, H, c in ((0, 0, .1, .3, GLUT), (.06, .05, .06, .2, 0xffc45a), (-.06, -.03, .06, .22, 0xffa040))]
    [k.box(T, (s * (h.x(z / 2, .5) + .03), .42, z), (.02, .2, .3), (0, 0, 0), b=0, m='t') for s in (1, -1) for z in (-.95, -.35, .25, .85)]; k.box(0x4c5158, (0, .25, -.72), (.36, .3, .3), b=.02); k.box(GLUT, (0, .3, -.565), (.2, .13, .012), b=0, m='g'); lat(k, [(.09, 0), (.075, .5), (.1, .54), (.1, .6)], 0x4c5158, 7, (0, .55, -.78), cap=0x17120f); riemen(k, c=0x8a6a4a); ruder(k)
    mast_(k, lambda k: rah(k, 0, 2.1, 1.34, 1.24, 1.84, .68, .34, None, edge=0xd8602e, zc=0xffb04a), .31, .3)
def u_war_v4(k):                                                        # Doppelkanu der Ebene: zwei Rümpfe mit Plattform, Lederzelt, bemalte Häute, Federschmuck, Spitzsegel aus Bisonleder
    HX = .4
    for s in (1, -1):
        h = Hull(3.8 if s > 0 else 3.5, lambda u: .2 * (1 - .95 * abs(u) ** 2.6), lambda u: .3 + .34 * abs(u) ** 4, lambda u: -.24 + .3 * abs(u) ** 4, .5, (.2, .2))
        with k.at((s * HX, 0, 0)):
            shell(k, h, lambda j, i: (T, 't') if j == 0 and i % 3 == 0 else (mix(0xc9a878, 0xa8845a, (j * .4 + i * .21) % 1), 'v'), 12, 3, .1, .03, 0, 0x7a5a3a, 0x6a4a2c, .016, 2, (0xb08a5a, 0x8a6840)); stem(k, h, 1, 0x6a4a2c, .026, .1); stem(k, h, -1, 0x6a4a2c, .026, .08); [feather(k, (0, h.top(1) + .04 + j * .02, h.z(1, h.top(1)) - .06), .2, (CREAM, RED, T)[j], 0x2a2420, .025, (-.5 + j * .3, 0, (j - 1) * .5)) for j in range(3)]
            for q in (1, -1): [fq(k, [h.q(u - .05, .06, .01, q), h.q(u, .2, .01, q), h.q(u + .05, .06, .01, q)], (q, 0, 0), RED if j % 2 else 0x2a2420, jit=0) for j, u in enumerate((-.5, -.25, 0, .25, .5))]
    [k.rod(WOOD, (-.72, .32, z), (.72, .32, z), .026, 5) for z in (-1.15, -.6, 0, .6, 1.15)]; [k.box(mix(CUT, WOOD2, i * .37 % 1), (-.4 + i * .16, .34, 0), (.15, .03, 2.5), b=0) for i in range(6)]
    with k.at((0, .37, -.75)): [two(k, [(math.sin(a) * .4, 0, math.cos(a) * .4), (math.sin(a + TAU / 7) * .4, 0, math.cos(a + TAU / 7) * .4), (math.sin(a + TAU / 7) * .05, .72, math.cos(a + TAU / 7) * .05), (math.sin(a) * .05, .72, math.cos(a) * .05)], [(0, 1, 2, 3)], T if i % 3 == 1 else tint(0xe0c898, (1, .92)[i % 2]), 't' if i % 3 == 1 else 'v') for i, a in enumerate(j / 7 * TAU + .45 for j in range(7))]; [k.rod(WOOD2, (0, .6, 0), (math.sin(a) * .1, .92, math.cos(a) * .1), .011, 3) for a in (.3, 2.2, 4.4)]
    [rund_(k, (s * .66, .42, z), .15, s * PI / 2, c, 0x7a5a3a, 1) for s in (1, -1) for z, c in ((-.2, T), (.35, 0xe0c898), (.9, T))]; riemen(k, .62, .24, 4, -.5, .5, tip=T)
    def m(k):
        k.rod(WOOD, (0, 0, 0), (0, 1.95, 0), .04, 6, .6); A, B_, C_ = Vector((0, .25, .1)), Vector((-.85, 1.75, .1)), Vector((.85, 1.75, .1))
        for i in range(4):
            for j in range(3): P = lambda a, b: (lambda q: (q.x, q.y - .14 * math.sin(PI * a / 4) * (b / 3), q.z + .3 * math.sin(PI * a / 4) * math.sin(PI * b / 3 * .8)))(A.lerp(B_.lerp(C_, a / 4), max(.06, b / 3))); two(k, [P(i, j), P(i + 1, j), P(i + 1, j + 1), P(i, j + 1)], [(0, 1, 2, 3)], T if j == 1 else tint(0xe6d0a4, (1, .93)[(i + j) % 2]), 't' if j == 1 else 'v')
        k.rod(WOOD2, A, B_ + Vector((-.06, .1, 0)), .022, 4); k.rod(WOOD2, A, C_ + Vector((.06, .1, 0)), .022, 4); [feather(k, (q * .88, 1.8, .1), .18, CREAM, RED, .024, (0, 0, -q * .5)) for q in (1, -1)]
    mast_(k, m, .37, .3)
def u_war_v5(k):                                                        # Jagdpiroge: langer Einbaum mit Ausleger, Kaimankopf, Blätterdach, Köcher voller Blasrohre
    h = rumpf(k, 4.3, .32, .34, .3, .34, -.26, (.3, .28), lambda j, i: ((T, 't') if i % 2 == 0 else (CREAM, 'v')) if j == 0 and (i > 9 or i < 3) else (mix(0x6e4526, 0x85583a, (j * .5 + i * .37) % 1), 'v'), .25, 14, 3., 2, 0x5a3820, pb=4, th=.035); dais(k, h, (.58, .74, .95), .41, .25, (0x8f6240, 0x7a5030), 0x6e4526); dais(k, h, (-.98, -.82, -.6), .42, .25, (0x8f6240, 0x7a5030), 0x6e4526)
    with k.at(bug(h, 1, -.03, .02)):
        loft(k, 0x5f8a4a, [(0, .02, -.2, .1, .08), (0, .05, .0, .13, .09), (0, .02, .2, .09, .05), (0, .02, .44, .07, .035)], 6); loft(k, 0x4a6e3a, [(0, -.05, -.1, .09, .03), (0, -.09, .16, .08, .025), (0, -.12, .4, .06, .02)], 6); [k.cone(CREAM, (q * .06, -.02, z), .013, -.05, 3) for q in (1, -1) for z in (.14, .24, .34)]; [k.ball(GOLD, (q * .08, .13, .02), .032, 0) for q in (1, -1)]; [k.cone(0x4a6e3a, (0, .1, z), .035, .08, 4) for z in (-.14, -.26)]
    for q in (1, -1): [fq(k, [h.q(u - .035, .2, .012, q), h.q(u, .28, .012, q), h.q(u + .035, .2, .012, q), h.q(u, .12, .012, q)], (q, 0, 0), (RED, GOLD, TEAL)[i % 3], jit=0) for i, u in enumerate((-.4, -.24, -.08, .08, .24, .4))]
    loft(k, 0x8a6440, [(-.98, .02, -1.25, .02, .02), (-.98, .02, -1.0, .075, .075), (-.98, .02, .95, .08, .08), (-.98, .1, 1.3, .03, .03)], 6); [k.tube(BAMB, [(.3, .38, z), (-.5, .42, z), (-.98, .1, z)], [.02, .02, .018], 4) for z in (-.8, 0, .72)]
    for i in range(6): a = -.9 + i * .36; two(k, [(math.sin(a) * .36, .62 + math.cos(a) * .3, -.95), (math.sin(a + .36) * .36, .62 + math.cos(a + .36) * .3, -.95), (math.sin(a + .36) * .36, .62 + math.cos(a + .36) * .3, -.2), (math.sin(a) * .36, .62 + math.cos(a) * .3, -.2)], [(0, 1, 2, 3)], (0x6f9a4a, 0x5a8440)[i % 2])
    [k.rod(BAMB, (q * .27, .3, z), (q * .3, .82, z), .014, 4) for q in (1, -1) for z in (-.92, -.24)]; k.cyl(LEA, (.12, .25, .8), .06, .22, 7); [k.rod(c, (.12 + x, .3, .8 + z), (.12 + x * 2.4, .95, .8 + z), .01, 3) for x, z, c in ((.02, .02, BAMB), (-.03, 0, 0x8a6440), (0, -.03, BAMB))]
    for s in (1, -1):
        with k.part('oarL' if s > 0 else 'oarR', (s * .32, .3, 0)):
            for z in (-1.2, -.5, .2, .9): A, B_ = Vector((-s * .2, .34, z)), Vector((s * .18, -.34, z)); k.rod(PINE, A, B_, .014, 4); d = (B_ - A).normalized(); e = Vector((-d.y, d.x, 0)) * .5 + Vector((0, 0, .85)); two(k, [B_ - d * .05, B_ + d * .05 + e * .055, B_ + d * .2, B_ + d * .05 - e * .055], [(0, 1, 2, 3)], T, 't')
    mast_(k, lambda k: (k.rod(BAMB, (0, 0, 0), (0, 1.5, 0), .028, 5, .7), pennon(k, (0, 1.46, 0), .55, .22, 'swallow'), [feather(k, (0, 1.5, 0), .22, c, 0x2a2420, .026, (a, 0, b)) for c, a, b in ((RED, -.4, .5), (GOLD, -.4, -.5), (0x5f9440, -.7, 0))]), .27, .45)
def schlange(k, p, s=1., c=JADE, c2=RED):
    """Gefiederter Schlangenkopf, Blick nach +z"""
    with k.at(p, 0, s):
        loft(k, c, [(0, 0, -.16, .11, .11), (0, .03, .0, .15, .13), (0, .02, .18, .12, .08), (0, .0, .36, .09, .05)], 6); loft(k, tint(c, .75), [(0, -.09, -.06, .1, .035), (0, -.14, .14, .085, .03), (0, -.15, .3, .06, .02)], 6); [k.cone(CREAM, (q * .07, -.05, .3), .018, -.09, 4) for q in (1, -1)]; [k.ball(GOLD, (q * .12, .09, .06), .038, 0) for q in (1, -1)]; two(k, [(-.02, -.09, .3), (.02, -.09, .3), (.05, -.14, .52), (-.05, -.14, .52)], [(0, 1, 2, 3)], c2)
        for i in range(9): a = -1.5 + i * .375; two(k, [(math.sin(a) * .1, math.cos(a) * .1, -.08), (math.sin(a + .16) * .22, math.cos(a + .16) * .22, -.14), (math.sin(a) * .34, math.cos(a) * .34, -.2), (math.sin(a - .16) * .22, math.cos(a - .16) * .22, -.14)], [(0, 1, 2, 3)], (c2, T, GOLD)[i % 3], 't' if i % 3 == 1 else 'v')
def u_war_v6(k):                                                        # Federschlangenboot: jadegrüner Schlangenkopf und Schwanz, Stufenmuster, Stufenaltar mit Räucherschale
    h = rumpf(k, 4.1, .46, .4, .3, .34, -.3, (.28, .24), lambda j, i: ((T, 't') if i % 2 else (0xe6d8b4, 'v')) if j == 0 else (mix(0x8a5a38, 0x70462a, (j * .45 + i * .11) % 1), 'v'), rail=JADE, e=3.); decks(k, h, (0xd8b884, 0xb08a5a), 0x9a6a44); stem(k, h, 1, JADE, .07, .26, curl=.1); schlange(k, bug(h, 1, .3, .02), 1.); pipe(k, JADE, [(0, .62, -2.06), (0, 1.0, -2.3), (0, 1.28, -2.2), (0, 1.36, -1.98)], [.08, .065, .05, .035], 6); [feather(k, (0, 1.33, -1.99), .32, c, 0x2f6a50, .045, (.9, 0, a), 't' if c is T else 'v') for a, c in ((-.7, RED), (0, T), (.7, GOLD))]
    for s in (1, -1): [[fq(k, [h.q(u - d, y, .013, s), h.q(u + d, y, .013, s), h.q(u + d, y + .05, .013, s), h.q(u - d, y + .05, .013, s)], (s, 0, 0), GOLD if i % 2 else RED, jit=0) for y, d in ((.06, .05), (.11, .032), (.16, .014))] for i, u in enumerate((-.6, -.4, -.2, 0, .2, .4, .6))]
    [k.box(c, (0, .25 + .1 * i, -.72), (.5 - .13 * i, .1, .5 - .13 * i), b=0) for i, c in enumerate((0xc9c0aa, 0xb8ae96, 0xc9c0aa))]; lat(k, [(.05, 0), (.1, .08), (.11, .11)], JADE, 7, (0, .55, -.72), cap=False); k.ball(EMBER, (0, .65, -.72), (.08, .035, .08), 0, m='g'); schilde(k, h, [-.2, .25, .7, 1.1], .15, (T, 0xe6d8b4), JADE); riemen(k, .46, .2, 7, tip=T)
    mast_(k, lambda k: (rah(k, 0, 2.0, 1.24, 1.12, 1.76, .7, .3, 0xe6d8b4, zeichen=False), [feather(k, (0, 1.98, 0), .24, c, 0x2f6a50, .028, (a, 0, b)) for c, a, b in ((JADE, -.3, .6), (RED, -.3, -.6), (JADE, -.7, 0))]), .31, .35)
def u_war_v7(k):                                                        # Sturmkutter: scharfer Bug mit langem Bugspriet, Gaffelsegel und Klüver, kleine Drehbassen, Leuchtlaterne
    h = rumpf(k, 4.0, .56, .5, .2, .16, -.38, (.42, .1), streif_(0x5f6f7c, 0x4a5966, lambda i: (WEISSL, 'v')), rail=0x5a3820, ends=(0x4a5966, None), e=2.6, full=.42, pb=3); decks(k, h, (0xe0c08a, 0xb98a56)); stem(k, h, 1, 0x5a3820, .05, .05); k.rod(WOOD, (0, .6, 1.5), (0, .98, 2.95), .036, 6, .6)
    pipe(k, T, [h.q(u, .3, .02, 1) for u in (-.98, -.5, 0, .5, .9)], .022, 4, 't', caps=(False, False)); pipe(k, T, [h.q(u, .3, .02, -1) for u in (-.98, -.5, 0, .5, .9)], .022, 4, 't', caps=(False, False)); [(k.rod(IRN, (s * (h.x(z / 2, .45) - .01), .5, z), (s * (h.x(z / 2, .45) - .01), .64, z), .016, 4), k.rod(0x4c5158, (s * (h.x(z / 2, .45) - .14), .67, z), (s * (h.x(z / 2, .45) + .2), .66, z), .036, 6, .8)) for s in (1, -1) for z in (-.7, .0, .7)]
    k.box(DARK, (0, -.34, -2.05), (.05, .85, .18), b=0); k.box(WOOD, (0, .25, -.55), (.42, .24, .5), b=0); k.box(tint(WOOD, 1.2), (0, .49, -.55), (.48, .03, .56), b=0); [k.box(GLOW, (q * .215, .36, -.55), (.01, .1, .14), b=0, m='g') for q in (1, -1)]; k.rod(IRN, (0, .56, -1.92), (0, 1.02, -1.98), .02, 4); k.box(GLOW, (0, 1.0, -1.98), (.1, .13, .1), b=0, m='g'); k.cone(GOLD, (0, 1.13, -1.98), .08, .08, 4, ph=PI / 4); k.ball(0xe6702e, (0, .42, 1.62), .07, 0); riemen(k, .55, .3, 3, -.45, .5)
    def m(k):
        k.rod(WOOD, (0, 0, 0), (0, 2.6, 0), .05, 7, .55); f = lambda i, j: (.05 + .26 * math.sin(PI * i / 5) * math.sin(PI * (j / 4) * .8 + .3), (.34 + (1.72 - .34) * j / 4) + (.42 * i / 5) * (j / 4), -.05 - 1.5 * (i / 5) * (1 - .2 * j / 4))
        for i in range(5):
            for j in range(4): s = j == 2; two(k, [f(i, j), f(i + 1, j), f(i + 1, j + 1), f(i, j + 1)], [(0, 1, 2, 3)], WEISSL if s else tint(T, (1, .93)[(i + j) % 2]), 'v' if s else 't')
        k.rod(WOOD2, (0, .32, 0), (.05, .32, -1.62), .026, 5); k.rod(WOOD2, (0, 1.72, 0), (.05, 2.2, -1.32), .024, 5)
        for a, b, c, col, mm in (((0, 2.2, .06), (0, .62, 2.6), (.14, .42, .55), WEISSL, 'v'),):
            A, B_, C_ = map(Vector, (a, b, c)); g = lambda i, j: (lambda P: (P.x + .2 * math.sin(PI * i / 4) * math.sin(PI * j / 3 * .8 + .2), P.y, P.z))(A.lerp(B_, i / 4).lerp(A.lerp(C_, max(.08, i / 4)), j / 3)); [two(k, [g(i, j), g(i + 1, j), g(i + 1, j + 1), g(i, j + 1)], [(0, 1, 2, 3)], tint(col, (1, .94)[(i + j) % 2]), mm) for i in range(4) for j in range(3)]
        pennon(k, (0, 2.54, 0), .6, .18); [ropeline(k, [(0, 2.1, 0), (q * .5, .16, -.35)], .009) for q in (1, -1)]
    mast_(k, m, .27, .3)
def antike(k, w=.5, sch=(T,), zeich=0, spz=BRONZE, c1=0x9a6238, c2=0x7a4a2a, band_=None, heck=T, drei=False, L=4.0, tip=None):
    """Gemeinsamer Rumpf der alten Mittelmeervölker: Rammsporn, Augen, geschwungenes Heck"""
    h = rumpf(k, L, w, .46, .22, .34, -.33, (.12, .3), streif_(c1, c2, band_ or (lambda i: (T, 't'))), rail=GOLD); decks(k, h, (0xe0c08a, 0xb98a56)); stem(k, h, 1, 0x7a4a2a, .045, .24, curl=-.16); sporn(k, L / 2, spz, .46, drei=drei); auge(k, h, .88, .4, .085)
    for a, m in ((-.4, .9), (0, 1.), (.4, .9)): pipe(k, heck if m == 1. else GOLD, [(0, .72, -L * .52), (a * .1, 1.02, -L * .57), (a * .25, 1.3 * m, -L * .53), (a * .35, 1.38 * m, -L * .45)], [.05, .042, .03, .012], 5, 't' if heck is T and m == 1. else None)
    ruder(k); return h
def u_war_v8(k):                                                        # Trireme: drei Reihen Riemen, Enterbrücke am Bug, Turm mittschiffs, Rechteckschilde
    h = antike(k, .54, drei=True)
    for s in (1, -1):
        with k.part('oarL' if s > 0 else 'oarR', (s * .52, .22, 0)):
            for r, (y, l, lo) in enumerate(((.1, .6, -.3), (0, .46, -.3), (-.1, .32, -.24))):
                for i in range(6): z = -1.08 + i * .4 + r * .12; A, B_ = Vector((-s * .06, y + .02, z)), Vector((s * l, lo, z)); k.rod(PINE, A, B_, .013, 3); d = (B_ - A).normalized(); two(k, [B_ + Vector((0, 0, -.03)), B_ + Vector((0, 0, .03)), B_ + d * .14 + Vector((0, 0, .045)), B_ + d * .14 - Vector((0, 0, .045))], [(0, 1, 2, 3)], tint(PINE, 1.15))
        for i in range(6):
            z = -1.0 + i * .4; x = h.x(z / 2, .42) + .035
            with k.at((s * x, .52, z), s * PI / 2, 1, -.1): k.box(GOLD, (0, -.15, -.008), (.23, .3, .014), b=0); k.box(T, (0, -.13, 0), (.19, .26, .02), b=0, m='t'); k.box(GOLD, (0, -.02, .012), (.05, .05, .02), (0, 0, PI / 4), b=0); [k.box(GOLD, (0, yy, .012), (.13, .012, .008), (0, 0, a), b=0) for yy, a in ((.06, .5), (-.09, -.5))]
    zinnen(k, -.24, .24, -.98, -.5, .78, .22, WOOD); k.box(0x9a6238, (0, .25, -.74), (.44, .5, .44), b=0); [k.box(WOOD2, (q * .225, .25, -.74), (.012, .5, .05), b=0) for q in (1, -1)]
    k.rod(WOOD, (0, .4, 1.3), (0, 1.35, 1.3), .036, 6); [k.box(mix(CUT, WOOD2, i * .4 % 1), (-.1 + i * .1, .92, 1.62), (.095, .025, .9), (-.62, 0, 0), b=0) for i in range(3)]; k.cone(IRN, (0, 1.2, 1.98), .035, -.18, 4); ropeline(k, [(0, 1.33, 1.3), (0, 1.22, 1.94)], .01)      # Enterbrücke mit Dorn
    mast_(k, lambda k: rah(k, 0, 2.2, 1.44, 1.34, 1.92, .74, .36, None, edge=CREAM), .31, .22)
def u_war_v9(k):                                                        # Pentekontere: schlank und niedrig, langer dreifacher Sporn, Rundschilde mit Winkel, rotes Heckband
    h = antike(k, .43, band_=lambda i: (0x2f2a28, 'v') if i % 2 else (0x3a3230, 'v'), c1=0xa8683c, c2=0x86502e, drei=True, L=4.2); [rund_(k, (s * (h.x(q / 2.1, .42) + .035), .46, q), .17, s * PI / 2, (T, BRONZE)[i % 2], BRONZE, 1) for s in (1, -1) for i, q in enumerate([-1.1 + j * .44 for j in range(6)])]; riemen(k, .43, .2, 8, -1.2, .34, l=.66)
    two(k, [(0, 1.3, -1.95), (.02, 1.18, -2.0), (.3, 1.0, -2.36), (.26, 1.16, -2.34)], [(0, 1, 2, 3)], 0xa02a20); k.box(BRONZE, (0, .42, -1.3), (.12, .24, .12), b=0)
    mast_(k, lambda k: rah(k, 0, 2.0, 1.2, 1.1, 1.76, .7, .3, None, edge=0x2f2a28, zc=CREAM), .31, .1)
def dach(k, x, z0, z1, y, h=.2, c=0x4a5058, n=5, tr=GOLD, ov=.1):
    """Geschwungenes Walmdach mit Rippen und Firstbalken"""
    for s in (1, -1):
        for i in range(n):
            a, b = z0 - ov + (z1 - z0 + 2 * ov) * i / n, z0 - ov + (z1 - z0 + 2 * ov) * (i + 1) / n; P = [(s * (x + ov), y - .02), (s * x * .55, y + h * .42), (0, y + h)]; [two(k, [(P[j][0], P[j][1], a), (P[j][0], P[j][1], b), (P[j + 1][0], P[j + 1][1], b), (P[j + 1][0], P[j + 1][1], a)], [(0, 1, 2, 3)], tint(c, (1, 1.1)[(i + j) % 2])) for j in range(2)]
            k.rod(tint(c, .75), (P[0][0], P[0][1] + .012, b), (P[2][0], P[2][1] + .012, b), .012, 3) if i < n - 1 else None
    k.rod(tr, (0, y + h + .01, z0 - ov), (0, y + h + .01, z1 + ov), .022, 5); [k.ball(tr, (0, y + h + .05, z), .035, 0) for z in (z0 - ov, z1 + ov)]
def u_war_v10(k):                                                       # Atakebune: schwimmende Festung, umlaufende Brustwehr mit Schießscharten, Turm mit Schwungdach, Banner, viele Riemen
    h = rumpf(k, 3.9, .56, .4, .22, .2, -.34, (.34, .16), plk(0x6a4a34, 0x523726), rail=SCHW, ends=(0x523726, None), e=3.6, full=.45, th=.05); decks(k, h, (0xd8b884, 0xb08a5a)); stem(k, h, 1, SCHW, .055, .1); k.box(DARK, (0, -.34, -2.0), (.05, .85, .2), b=0)
    for s in (1, -1):                                                   # Brustwehr aus Tafeln, jede zweite in Spielerfarbe
        for i in range(7):
            z = -1.2 + i * .4; k.box(T if i % 2 else 0x3a2c26, (s * .56, .42, z), (.05, .34, .38), b=0, m='t' if i % 2 else 'v'); k.box(0x17120f, (s * .588, .56, z), (.006, .05, .16), b=0); k.box(GOLD, (s * .588, .47, z - .19), (.008, .24, .014), b=0)
        k.box(SCHW2, (s * .56, .76, 0), (.08, .035, 2.86), b=0); k.box(SCHW2, (s * .56, .405, 0), (.075, .03, 2.86), b=0)
    k.box(0x3a2c26, (0, .42, 1.4), (1.12, .3, .05), b=0); k.box(T, (0, .46, 1.43), (.5, .2, .012), b=0, m='t'); k.add([(math.cos(i / 8 * TAU) * .07, .56 + math.sin(i / 8 * TAU) * .07, 1.442) for i in range(8)], [tuple(range(8))], CREAM, jit=0); k.box(0x3a2c26, (0, .42, -1.4), (1.12, .3, .05), b=0)
    k.box(0xf0e8d8, (0, .25, -.72), (.66, .62, .72), b=0); [k.box(SCHW2, (q * .335, .25, z), (.012, .62, .04), b=0) for q in (1, -1) for z in (-1.06, -.72, -.38)]; [k.box(SCHW2, (x, .25, -.355), (.04, .62, .012), b=0) for x in (-.31, 0, .31)]; k.box(SCHW2, (0, .6, -.72), (.69, .035, .75), b=0); dach(k, .36, -1.08, -.36, .87, .24); [k.box(0xffd890, (q * .337, .66, -.55), (.008, .12, .16), b=0, m='g') for q in (1, -1)]
    [(k.rod(BAMB, (x, .4, z), (x, 1.5, z), .013, 4), two(k, [(x, 1.48, z), (x, 1.48, z - .2), (x, .92, z - .2), (x, .92, z)], [(0, 1, 2, 3)], T, 't'), k.box(CREAM, (x, 1.2, z - .1), (.012, .12, .12), b=0)) for x, z in ((.5, -1.32), (-.5, -1.32), (.5, 1.36), (-.5, 1.36))]; riemen(k, .54, .16, 9, -1.3, .32, HELLH, l=.55, lo=-.16)
    mast_(k, lambda k: dschunke(k, 0, 2.05, 1.05, 5, .62, (T, 't'), (0xf0e8d0, 'v'), .35), .31, .5)
def u_war_v11(k):                                                       # Quinquereme: schwer und breit, Pferdekopf am Bug, Purpurstreifen, zwei Türme, große Rundschilde
    h = antike(k, .6, c1=0x8a5230, c2=0x6a3c22, band_=zwei(0xf0e0b8), L=4.1, spz=0x9a7a3a, drei=True); schilde(k, h, [-1.1 + i * .44 for i in range(6)], .17, (T, 0xf0e0b8), 0xc89a3a); riemen(k, .6, .2, 6, -1.0, .4); [oars(k, s, (.58, .1, 0), [-.82 + i * .4 for i in range(5)], (-.06, .02), (.44, -.2), .014, bl=.14, bw=.05, tip=None) for s in ()]
    with k.at(bug(h, 1, .12, -.0)): loft(k, 0xc89a3a, [(0, -.12, -.08, .075, .1), (0, .1, -.02, .075, .1), (0, .24, .06, .07, .085)], 6); k.rod(0xc89a3a, (0, .26, .04), (0, .12, .26), .062, 6, .7); [k.cone(0xc89a3a, (q * .035, .32, -.0), .02, .08, 3) for q in (1, -1)]; [k.box(T, (0, .26 - i * .07, -.08 - i * .012), (.02, .08, .05), b=0, m='t') for i in range(5)]
    zinnen(k, -.24, .24, .52, .96, .74, .2, WOOD); zinnen(k, -.27, .27, -1.0, -.5, .84, .22, WOOD); [k.box(0x8a5a34, (0, .25, z), (w, y, w), b=0) for z, w, y in ((.74, .4, .46), (-.75, .46, .56))]
    mast_(k, lambda k: rah(k, 0, 2.3, 1.56, 1.46, 1.98, .82, .38, 0xf0e0b8, zc=0xc89a3a), .31, .0)
def u_war_v12(k):                                                       # Kadırga: rot lackierte Galeere mit Goldband, langer Schnabel, großes Lateinersegel, Heckzelt mit Kuppel, Buggeschütz
    h = rumpf(k, 4.1, .5, .42, .16, .34, -.32, (.2, .26), streif_(0x9a3a28, 0x7e2c20, lambda i: (GOLD, 'v') if i % 3 == 0 else (T, 't')), rail=GOLD, e=3.2); decks(k, h, (0xe0c08a, 0xb98a56)); k.rod(0x7e2c20, (0, .5, 1.7), (0, .62, 2.75), .05, 6, .35); k.ball(GOLD, (0, .62, 2.76), .045, 0); stem(k, h, 1, GOLD, .04, .02)
    for s in (1, -1): k.box(0x7e2c20, (s * .53, .4, -.05), (.12, .05, 2.4), b=0); k.box(GOLD, (s * .595, .4, -.05), (.012, .055, 2.4), b=0)
    riemen(k, .56, .24, 9, -1.15, .29, 0xd8b884, tip=T, l=.7); lathe(k, [(.05, -.2), (.055, .1), (.045, .36), (.06, .4), (0, .4)], 0xb08a3a, 7, (0, .55, 1.62)); k.box(WOOD2, (0, .42, 1.6), (.14, .1, .3), b=0)
    for i in range(8): a = i / 8 * TAU; b = a + TAU / 8; two(k, [(math.sin(a) * .36, .92, -1.55 + math.cos(a) * .36), (math.sin(b) * .36, .92, -1.55 + math.cos(b) * .36), (math.sin(b) * .22, 1.16, -1.55 + math.cos(b) * .22), (math.sin(a) * .22, 1.16, -1.55 + math.cos(a) * .22)], [(0, 1, 2, 3)], T if i % 2 else CREAM, 't' if i % 2 else 'v'); two(k, [(math.sin(a) * .22, 1.16, -1.55 + math.cos(a) * .22), (math.sin(b) * .22, 1.16, -1.55 + math.cos(b) * .22), (0, 1.26, -1.55)], [(0, 1, 2)], T if i % 2 else CREAM, 't' if i % 2 else 'v')
    [k.rod(GOLD, (math.sin(a) * .34, .42, -1.55 + math.cos(a) * .34), (math.sin(a) * .34, .93, -1.55 + math.cos(a) * .34), .014, 4) for a in (.8, 2.35, 3.93, 5.5)]; k.cone(GOLD, (0, 1.25, -1.55), .035, .16, 5); ruder(k, beide=False)
    mast_(k, lambda k: (lateiner(k, .2, 2.2, 2.9, .36, .66, stripe=0xf4e8c8), pennon(k, (0, 2.16, .2), .6, .17, 'swallow')), .31, .05)
def floss(k, L, W, n, c=(0x9a7248, 0x7a5636), y=.12, r=.11, deck=.25, spitz=.35, m=(CUT, WOOD2)):
    """Floß aus runden Stämmen mit Querhölzern und Deck; vorn läuft es spitz zu"""
    for i in range(n): x = (i / (n - 1) - .5) * (W - 2 * r); e = L / 2 + spitz * (1 - abs(2 * i / (n - 1) - 1)); loft(k, mix(*c, (i * .37) % 1), [(x, y, -L / 2 - .05 * (i % 2), r * .9, r * .9), (x, y, 0, r, r), (x, y + .02, e - .12, r * .92, r * .92), (x, y + .04, e, r * .5, r * .5)], 7)
    [k.rod(c[1], (-W / 2 - .04, y + r + .02, z * L), (W / 2 + .04, y + r + .02, z * L), .036, 5) for z in (-.44, -.15, .15, .42)]; nb = round(L * .84 / .2); [k.box(mix(*m, (i * .43) % 1), (0, deck - .03, -L * .43 + (i + .5) * L * .86 / nb), (W * .92, .035, L * .86 / nb - .012), b=0) for i in range(nb)]
def u_war_v13(k):                                                       # Schildfloß: schwere Stämme, dichte Wand aus Ochsenhautschilden, Rundhütte, Speere, Feldzeichen mit Hörnern
    floss(k, 3.6, 1.16, 7)
    for s in (1, -1):
        k.rod(WOOD2, (s * .55, .5, -1.4), (s * .55, .5, 1.35), .02, 4); [k.rod(WOOD2, (s * .55, .2, z), (s * .55, .56, z), .022, 4) for z in (-1.38, -.45, .45, 1.33)]
        for i in range(8):
            z = -1.2 + i * .34; cc = (T, 0x4a3224, CREAM, T)[i % 4]
            with k.at((s * .6, .52, z), s * PI / 2, 1, -.1): O = [(math.sin(a) * .15, math.cos(a) * .3) for a in [(j + .5) / 8 * TAU for j in range(8)]]; k.add([(a, b, 0) for a, b in O], [tuple(range(7, -1, -1)), tuple(range(8))], cc, 't' if cc is T else 'v'); [k.box(CREAM if cc != CREAM else 0x4a3224, (x, yy, .008), (.034, .05, .006), b=0) for x in (-.035, .035) for yy in (-.15, -.05, .05, .15)]; k.rod(WOOD2, (0, -.34, .012), (0, .38, .012), .01, 3)
    lat(k, [(.44, 0), (.42, .16), (.32, .34), (.16, .46), (0, .5)], [STRAW, STRAW2, STRAW, STRAW2], 10, (0, .25, -.86)); [band(k, 0x7a5a34, (0, .25 + y, -.86), r + .012, .02, 10) for y, r in ((.16, .42), (.34, .32))]; k.box(0x2a1c14, (0, .25, -.44), (.2, .24, .06), b=0); k.box(0x6a4a30, (0, .25, 1.35), (.5, .16, .3), b=0); k.box(0x6a4a30, (0, .25, -1.42), (.6, .17, .3), b=0)
    [(k.rod(WOOD, (x, .25, .75 + z), (x * 1.3, 1.2, .75 + z), .012, 4), k.cone(STL, (x * 1.3, 1.2, .75 + z), .028, .16, 4)) for x, z in ((.3, 0), (.36, .12), (-.32, .05), (-.38, .16))]; riemen(k, .6, .3, 5, -.9, .45, HELLH, l=.55, lo=-.36)
    mast_(k, lambda k: (k.rod(WOOD, (0, 0, 0), (0, 1.95, 0), .042, 6, .7), sheet_(k, 1.0, 1.1, 1.62, .7, .04, .26, 4, 3, arch=.08, edge=0x4a3224), yard_(k, 1.0, 1.64, .04), [pipe(k, CREAM, [(0, 1.93, 0), (q * .14, 1.98, 0), (q * .2, 2.12, 0), (q * .15, 2.24, 0)], [.03, .028, .02, .006], 5) for q in (1, -1)], [k.cone(CREAM, (q * .06, 1.8, .03), .03, -.16, 4) for q in (1, -1)]), .25, .2)
def u_war_v15(k):                                                       # Flussdschunke: hohes Heck, kantiger Bug mit Augen, zwei Lattensegel, Filzzelt an Deck, Rossschweif-Standarte
    h = rumpf(k, 3.9, .56, .44, .24, .42, -.34, (.3, .24), streif_(0x8a5a38, 0x6e4428, lambda i: (LACK, 'v') if i % 3 else (T, 't')), rail=LACK, ends=(LACK, 0x6e4428), e=2., full=.4, pb=2.6); decks(k, h); auge(k, h, .8, .36, .1); k.box(DARK, (0, -.32, -2.05), (.05, .8, .2), b=0)
    zinnen(k, -.4, .4, -1.9, -1.2, .82, .16, LACK, GOLD); [k.rod(LACK, (x, .3, z), (x, .8, z), .024, 4) for x in (.37, -.37) for z in (-1.24, -1.84)]; lat(k, [(.3, 0), (.31, .2), (.2, .36), (.07, .42), (0, .42)], [WEISSL, WEISSL, tint(WEISSL, .93), 0x6a4a30], 10, (0, .25, -.55)); band(k, T, (0, .42, -.55), .318, .045, 10, m='t'); k.box(LACK, (0, .25, -.255), (.15, .2, .03), b=0); schilde(k, h, [-.1, .35, .8], .15, (T, LACK), GOLD); riemen(k, .54, .24, 4, -.6, .46)
    mast_(k, lambda k: (dschunke(k, -.1, 2.25, 1.2, 6, .55, (T, 't'), (0xe8d8a8, 'v'), .5), dschunke(k, 1.05, 1.55, .78, 4, .5, (0xe8d8a8, 'v'), (T, 't'), .5, r=.036), k.ball(GOLD, (0, 2.3, -.1), .05, 0), [pipe(k, 0x2a2018, [(0, 2.24, -.1), (math.sin(a) * .09, 2.16, -.1 + math.cos(a) * .09), (math.sin(a) * .1, 1.95, -.1 + math.cos(a) * .1)], [.022, .026, .008], 3) for a in (0, 1.25, 2.5, 3.75, 5.0)]), .31, .05)
def schilfboot(k, L, w, y=.12, hoch=.75, n=16, c=(SCHILF, SCHILF2), r=.2, deck=None, bund=T):
    """Boot aus Schilfbündeln: zwei dicke Wülste, Bug und Heck hochgezogen, Bindungen in Spielerfarbe"""
    f = lambda u: (y + hoch * abs(u) ** 5, L / 2 * u); R = lambda u: r * (1 - .72 * abs(u) ** 3.2)
    for s in (1, -1):
        U_ = [-1 + 2 * i / n for i in range(n + 1)]; P = [(s * (w - r) * (1 - abs(u) ** 3) , f(u)[0], f(u)[1]) for u in U_]; pipe(k, c[0], P, [R(u) for u in U_], 8)
        for d in (-1, 1): pipe(k, c[1], [(p[0] + s * R(u) * .74, p[1] + R(u) * .55 * d, p[2]) for p, u in zip(P, U_)][1:-1], [.02] * (n - 1), 3)
        for i in range(2, n - 1): a, b = Vector(P[i]), Vector(P[i + 1]); q = (b - a) * .16; bandA(k, bund if i % 2 else 0x7a5a30, a - q, a + q, R(U_[i]) + .012, .05, 8, 't' if i % 2 and bund is T else 'v')
    for z in (1, -1): k.ball(c[0], (0, f(1)[0] + .02, z * L / 2), (.1, .1, .08), 0)
    return f
def puma(k, p, s=1., ry=0, c=0xc9a050):
    with k.at(p, ry, s): k.ball(c, (0, 0, 0), (.14, .13, .14), 1, .04); k.ball(tint(c, 1.15), (0, -.04, .12), (.08, .06, .07), 0); k.box(0x4a2a1c, (0, -.01, .185), (.05, .025, .02), b=0); [k.cone(c, (q * .09, .09, -.02), .045, .08, 4) for q in (1, -1)]; [k.box(0xf2c83a, (q * .055, .03, .12), (.03, .025, .02), b=0) for q in (1, -1)]; [k.cone(CREAM, (q * .035, -.07, .15), .012, -.05, 3) for q in (1, -1)]; [k.box(RED, (q * .11, -.04, .05), (.02, .03, .08), b=0) for q in (1, -1)]
def u_war_v16(k):                                                       # Schilfboot: Totora-Bündel, Pumaköpfe an beiden Enden, gewebtes Mattensegel am Zweibeinmast, Schleudersteine
    f = schilfboot(k, 4.2, .54, .14, .78); [k.box(mix(SCHILF, SCHILF2, i * .4 % 1), (0, .235, -1.3 + i * .2), (.62, .035, .19), b=0) for i in range(14)]; puma(k, (0, 1.02, 2.12), 1.25); puma(k, (0, 1.02, -2.12), 1.05, PI); k.box(SCHILF2, (0, .24, 1.42), (.5, .17, .36), b=0); k.box(SCHILF2, (0, .24, -1.4), (.5, .18, .36), b=0)
    for s in (1, -1): [k.box(c, (s * .585, .2 + dy, -.96 + i * .32), (.02, .07, .07 + w), b=0, m='t' if c is T else 'v') for i in range(7) for dy, w, c in ((-.08, .12, RED), (-.01, .06, T), (.06, .0, GOLD))]
    k.cyl(SCHILF, (.22, .25, .72), .12, .13, 8, 1.2); [k.ball(STONE2, (.22 + x, .4, .72 + z), .045, 0) for x, z in ((0, 0), (.06, .04), (-.05, .05), (.02, -.06))]; k.blob(0xb8553a, (-.2, .3, -.85), (.14, .07, .18), 0, .1); riemen(k, .54, .3, 6, -.95, .38, HELLH, tip=T, l=.55, lo=-.36)
    def m(k):
        [k.rod(BAMB, (q * .3, 0, 0), (q * .02, 2.0, 0), .03, 5, .7) for q in (1, -1)]; w1, w2, y1, y2 = 1.2, 1.24, 1.82, .62; g = lambda i, j: ((w1 + (w2 - w1) * j / 6) * (i / 4 - .5), y1 + (y2 - y1) * j / 6, .06 + .26 * math.sin(PI * j / 6 * .85) * (1 - .7 * abs(i / 2 - 1) ** 2)); K = [(SCHILF, 'v'), (T, 't'), (0xe6d0a0, 'v'), (RED, 'v'), (T, 't'), (SCHILF, 'v')]
        for i in range(4):
            for j in range(6): two(k, [g(i, j), g(i, j + 1), g(i + 1, j + 1), g(i + 1, j)], [(0, 1, 2, 3)], tint(K[j][0], (1, .93)[i % 2]), K[j][1])
        k.rod(BAMB, (-.66, 1.84, .06), (.66, 1.84, .06), .024, 5); k.ball(GOLD, (0, 2.02, 0), (.1, .1, .03), 1, 0); [k.cone(GOLD, (math.sin(a) * .1, 2.02 + math.cos(a) * .1, 0), .022, .08, 3, (0, 0, -a)) for a in (i / 8 * TAU for i in range(8))]
    mast_(k, m, .27, .2)
def u_war_v17(k):                                                       # Kriegskanu: breiter Einbaum mit Schutzwänden, Adlerkopf am Bug, Federschilde, Federstandarten, viele Paddel
    h = rumpf(k, 4.2, .42, .36, .3, .3, -.27, (.34, .2), lambda j, i: ((T, 't') if i % 2 else (0xf2ead6, 'v')) if j == 0 else (mix(0x7a4c2c, 0x62391f, (j * .5 + i * .23) % 1), 'v'), rail=0xc89a3a, n=14, e=2.8); decks(k, h, (0xd0a874, 0xa87a4a))
    with k.at(bug(h, 1, .04, -.02)): k.ball(0x5a3e28, (0, .06, 0), (.13, .13, .16), 1, .05); k.cone(0xf0b830, (0, .04, .13), .065, .2, 5, (PI / 2 + .35, 0, 0)); [k.ball(CREAM, (q * .1, .1, .06), .035, 0) for q in (1, -1)]; [k.ball(OBSI, (q * .125, .1, .075), .018, 0) for q in (1, -1)]; [feather(k, (x, .15, -.06), .26, c, 0x2f6a50, .032, (-.55, 0, -x * 5), 't' if c is T else 'v') for x, c in ((-.1, T), (-.05, CREAM), (0, 0x3f9a6a), (.05, CREAM), (.1, T))]
    schilde(k, h, [-1.05 + i * .42 for i in range(6)], .16, (T, 0xf2ead6, 0xc84a32), 0xc89a3a); [[feather(k, (s * (h.x(z / 2.1, .4) + .06), .33, z + d), -.17, (CREAM, 0x3f9a6a)[i % 2], RED, .016, (0, 0, 0)) for i, d in enumerate((-.08, 0, .08))] for s in (1, -1) for z in [-1.05 + i * .42 for i in range(6)]]
    k.box(0xc9c0aa, (0, .25, -.75), (.4, .13, .4), b=0); k.box(0xb8ae96, (0, .38, -.75), (.26, .12, .26), b=0); k.ball(0x3fae86, (0, .56, -.75), .07, 1, 0)
    for s in (1, -1):
        with k.part('oarL' if s > 0 else 'oarR', (s * .42, .3, 0)):
            for i in range(7): z = -1.15 + i * .38; A, B_ = Vector((-s * .2, .32, z)), Vector((s * .22, -.36, z)); k.rod(PINE, A, B_, .013, 3); d = (B_ - A).normalized(); e = Vector((-d.y, d.x, 0)) * .5 + Vector((0, 0, .85)); two(k, [B_ - d * .05, B_ + d * .06 + e * .05, B_ + d * .18, B_ + d * .06 - e * .05], [(0, 1, 2, 3)], T if i % 2 else 0xc89a3a, 't' if i % 2 else 'v')
    def m(k):
        k.rod(WOOD, (0, 0, 0), (0, 1.75, 0), .032, 6, .7); k.ball(0xf2ead6, (0, 1.5, .03), (.19, .19, .03), 1, 0); k.ball(T, (0, 1.5, .05), (.12, .12, .03), 1, 0, m='t'); [feather(k, (math.sin(a) * .17, 1.5 + math.cos(a) * .17, 0), .3, (0x3f9a6a, T, 0x3f9a6a, RED)[i % 4], 0x1f5a40, .04, (0, 0, -a), 't' if i % 4 == 1 else 'v') for i, a in enumerate(j / 9 * PI * 1.5 - PI * .75 for j in range(10))]
        two(k, [(-.2, 1.22, .02), (.2, 1.22, .02), (.16, .62, .06), (0, .5, .06), (-.16, .62, .06)], [(0, 1, 2, 3, 4)], T, 't'); [two(k, [(-.18, y, .055), (.18, y, .055), (.17, y - .05, .058), (-.17, y - .05, .058)], [(0, 1, 2, 3)], 0xc89a3a) for y in (1.1, .8)]
    mast_(k, m, .31, .45)
def u_war_v18(k):                                                       # Nilgaleere: Papyrusdolden an Bug und Heck, Löwenkopf als Ramme, Kampfstände, breites Segel
    h = rumpf(k, 4.1, .5, .38, .34, .44, -.28, (.3, .36), streif_(0xc09058, 0x9a6e40, lambda i: (T, 't') if i % 3 else (0xe8c050, 'v')), rail=0xe8c050, e=2.8, pb=3); decks(k, h, (0xe6c890, 0xc09a60))
    for q, z, l in ((1, 2.2, .3), (-1, -2.22, .5)): pipe(k, 0x3f8a6a, [(0, .66, z - q * .08), (0, .9 + l * .5, z + q * .12), (0, 1.0 + l, z - q * .02)], [.06, .055, .05], 6); lat(k, [(.05, 0), (.08, .06), (.17, .22), (.19, .25)], [0xe8c050, 0x3f8a6a, T], 8, (0, 1.0 + l - .02, z - q * .02), cap=0xe8c050, rx=-q * .35)
    with k.at((0, .16, h.z(1, .2) - .02)): k.ball(0xe8c050, (0, .06, .1), (.13, .13, .16), 1, 0); k.ball(0xc89a3a, (0, .06, -.0), (.19, .19, .12), 1, .05); k.ball(0xf0d070, (0, .01, .26), (.075, .06, .07), 0); [k.ball(0xc89a3a, (q * .11, .18, .05), .045, 0) for q in (1, -1)]; [k.box(OBSI, (q * .055, .1, .225), (.028, .02, .02), b=0) for q in (1, -1)]
    auge(k, h, .74, .3, .1); zinnen(k, -.27, .27, 1.2, 1.66, .74, .18, 0xc09058, 0xe8c050); zinnen(k, -.32, .32, -1.76, -1.2, .78, .18, 0xc09058, 0xe8c050); [k.rod(0xc09058, (x, .3, z), (x, .74, z), .022, 4) for x, z in ((.25, 1.24), (-.25, 1.24), (.3, -1.24), (-.3, -1.24), (.26, -1.7), (-.26, -1.7))]
    schilde(k, h, [-.8, -.35, .1, .55, .95], .15, (0xf0e0b8, T), 0xe8c050); riemen(k, .5, .2, 7, c=0xc09058); ruder(k)
    def m(k): f = rah(k, 0, 1.95, 1.8, 1.7, 1.72, .72, .34, 0xf4e8c8, zeichen=False); k.rod(0xc09058, (-.92, .7, .1), (.92, .7, .1), .022, 5); k.ball(0xe8a030, (0, 1.24, .42), (.15, .15, .02), 1, 0); [two(k, [(q * .15, 1.27, .42), (q * .5, 1.36, .37), (q * .44, 1.2, .38), (q * .15, 1.2, .42)], [(0, 1, 2, 3)], 0x3f8a6a) for q in (1, -1)]; lat(k, [(.07, 0), (.12, .12), (.125, .15)], [0xc09058, 0xe8c050], 8, (0, 1.82, 0))
    mast_(k, m, .31, .1)
def dhau(k, L=4.0, w=.54, deck=.25, c1=0x8a5a34, c2=0x6e4426, muster=None, top=.44, rail=0x5a3820, stern=.34, bow=.4, dl=True):
    h = Hull(L, lambda u: w * (1 - .95 * max(0, u) ** 2.4) * (1 - .3 * max(0, -u) ** 3), lambda u: top + bow * max(0, u) ** 3 + stern * max(0, -u) ** 3, lambda u: -.36 + .26 * max(0, u) ** 3 + .1 * max(0, -u) ** 3, .45, (.55, .12)); shell(k, h, streif_(c1, c2, muster or (lambda i: (T, 't') if i % 2 else (0xf0e0b8, 'v'))), 12, 4, deck, .05, .022, strips=4, rail=rail, rh=.024, ends=(c2, None)); stem(k, h, 1, rail, .045, .14, curl=.12); k.box(DARK, (0, -.34, -L / 2 - .06), (.05, .9, .2), b=0); dl and decks(k, h); return h
def u_war_v19(k):                                                       # Kriegsdau: Bogolan-Muster, weit vorspringender Bug, großes Lateinersegel, Stoffdach, Lederschilde
    ER, ER2, KR = 0x5a3420, 0x3a2216, 0xf0e0b8; h = dhau(k, 4.1, .54, muster=lambda i: (ER2, 'v') if i % 2 else (T, 't'))
    for s in (1, -1):
        for i, u in enumerate((-.7, -.5, -.3, -.1, .1, .3, .5)): O = lambda a, y: h.q(u + a, y, .024, s); (fq(k, [O(-.06, .34), O(-.045, .34), O(0, .42), O(0, .39)], (s, 0, 0), KR, jit=0), fq(k, [O(0, .39), O(0, .42), O(.045, .34), O(.06, .34)], (s, 0, 0), KR, jit=0)) if i % 2 else [fq(k, [O(x - .012, y - .018), O(x + .012, y - .018), O(x + .012, y + .018), O(x - .012, y + .018)], (s, 0, 0), KR, jit=0) for x, y in ((-.04, .36), (0, .4), (.04, .36))]
    ovale(k, h, [-1.0, -.55, -.1, .35, .8], (0x8a5a34, T), KR, .5, .2, .13); riemen(k, .53, .26, 5, -.8, .4, HELLH); [k.rod(WOOD2, (q * .4, .3, z), (q * .4, 1.0, z), .016, 4) for q in (1, -1) for z in (-1.0, -1.72)]; [two(k, [(-.46 + .23 * i, 1.0 + .05 * (i in (1, 2, 3)), -.94), (-.46 + .23 * (i + 1), 1.0 + .05 * (i + 1 in (1, 2, 3)), -.94), (-.46 + .23 * (i + 1), .96 + .05 * (i + 1 in (1, 2, 3)), -1.8), (-.46 + .23 * i, .96 + .05 * (i in (1, 2, 3)), -1.8)], [(0, 1, 2, 3)], T if i % 2 else KR, 't' if i % 2 else 'v') for i in range(4)]
    k.cyl(0x7a4a2a, (.2, .25, .7), .1, .24, 8, .8); k.cyl(KR, (.2, .49, .7), .085, .012, 8); k.cyl(0x7a4a2a, (-.2, .25, .78), .08, .18, 8, .8); k.cyl(KR, (-.2, .43, .78), .068, .012, 8)      # Trommeln
    mast_(k, lambda k: (lateiner(k, .35, 2.2, 3.1, .4, .64, c=(0xf4e8c8, 0), m='v', stripe=None), [0], pennon(k, (0, 2.16, .35), .55, .18)), .31, .05)
# ---------- Lastkähne und Truppenschiffe in der Bauart des Volkes ----------
DACH = {4: (0xe0c898, 0xc9a878), 5: (0x6f9a4a, 0x5a8440), 6: (0xe6d8b4, JADE), 17: (0xf2ead6, 0xc89a3a)}
def fracht(art, big, C1, C2, X=None, f_=0):
    """art: dhau, dschunke, floss, kanu, nil, schilf. big = Truppenschiff (Deck .64 breit genug für 24 Mann), sonst Lastkahn (Deck .32)"""
    L, W, D = (5.5, 1.0, .5) if big else (3.96, .76, .32); H = 2.9 if big else 2.4; s = 1.35 if big else 1.; zb = -L / 2 * .72
    def schmuck(k, h, q):
        """Bugzier der Plattformkanus: Federn (Weitgras), Kaimanrücken (Grünstrom), Schlangenkopf (Jadehöh), Federschilde (Mexica)"""
        x, y, z = bug(h, 1, .06, -.08)
        if f_ == 6: schlange(k, bug(h, 1, .1, .0), .62)
        elif f_ == 5: loft(k, 0x5f8a4a, [(0, y - .08, z - .1, .08, .07), (0, y - .06, z + .08, .1, .07), (0, y - .08, z + .26, .07, .04), (0, y - .1, z + .44, .05, .025)], 6); [k.ball(GOLD, (e * .06, y + .03, z + .08), .025, 0) for e in (1, -1)]
        else: [feather(k, (0, y, z), .26, c, 0x2a2420, .03, (-.4, 0, a)) for c, a in ((RED, .4), (CREAM, 0), (0x3f9a6a if f_ == 17 else CREAM, -.4))]
        if f_ in (4, 17): [rund_(k, (q * (h.x(z_, D - .16) + .035), D - .14, z_ * L / 2), .15, q * PI / 2, (T, 0xf2ead6)[i % 2], 0xc89a3a if f_ == 17 else 0x7a5a3a, f_ == 4) for i, z_ in enumerate((-.5, -.25, 0, .25, .5))]
    def segel(k, y, z, f):
        with k.part('mast', (0, y, z)): f(k)
    def g(k):
        if art == 'dhau':
            h = dhau(k, L, W, D, C1, C2, X, .62 if not big else .84, dl=False); dais(k, h, (-1, -.86, -.68), D + .3, D, n=4); [k.rod(WOOD2, (q * W * .72, D + .3, z), (q * W * .72, D + 1.06, z), .02, 4) for q in (1, -1) for z in (zb, zb - .5)]; two(k, [(-W * .8, D + 1.08, zb + .06), (W * .8, D + 1.08, zb + .06), (W * .8, D + 1.02, zb - .56), (-W * .8, D + 1.02, zb - .56)], [(0, 1, 2, 3)], T, 't')
            segel(k, D, .25, lambda k: (lateiner(k, 0, H, H * 1.35, .5, .64, stripe=CREAM, y0=.75, r=.06), lateiner(k, -L * .27, H * .72, H * .85, .34, .64, y0=.95) if big else None, pennon(k, (0, H - .05, 0), .6, .2)))
        elif art == 'dschunke':
            h = Hull(L, lambda u: W * (1 - .42 * max(0, u) ** 3) * (1 - .24 * max(0, -u) ** 3), lambda u: (.66 if not big else .92) + .2 * max(0, u) ** 3 + .42 * max(0, -u) ** 2.6, lambda u: -.38 + .24 * abs(u) ** 4, .4, (.34, .2)); shell(k, h, streif_(C1, C2, X or zwei(LACK)), 12, 4, D, .055, .024, strips=5, rail=LACK, ends=(C2, C2)); auge(k, h, .9, .5 if not big else .7, .1); k.box(DARK, (0, -.36, -L / 2 - .08), (.06, .9, .24), b=0); dais(k, h, (-1, -.86, -.7), D + .32, D, n=5); y = D + .32
            [k.rod(SCHW, (q * W * .6, y, z), (q * W * .6, y + .5, z), .022, 4) for q in (1, -1) for z in (zb - .06, zb - .58)]; dach(k, W * .62, zb - .6, zb - .04, y + .5, .2); segel(k, D, .1, lambda k: (dschunke(k, 0, H, 1.5 * s, 6, .75, (T, 't'), (0xf0e8d0, 'v'), .4, r=.06), dschunke(k, L * .3, H * .66, .9 * s, 4, .75, (0xf0e8d0, 'v'), (T, 't'), .4, r=.04)))
        elif art == 'floss':
            floss(k, L - .3, W * 2, 11 if big else 9, (C1, C2), .14, .12 if not big else .13, D, .45); [k.box(C2, (0, .24, z * L), (W * 1.9, D - .27, .1), b=0) for z in (-.38, -.13, .13, .36)] if D > .33 else None
            for q in (1, -1): k.rod(BAMB, (q * W * .96, D + .34, -L * .44), (q * W * .96, D + .34, L * .38), .02, 4); [k.rod(BAMB, (q * W * .96, D - .06, z * L), (q * W * .96, D + .38, z * L), .022, 4) for z in (-.43, -.22, 0, .2, .37)]; [k.box(T if i % 2 else CREAM, (q * W * .97, D + .02, -L * .4 + i * L * .13), (.02, .24, L * .11), b=0, m='t' if i % 2 else 'v') for i in range(7)]
            z = -L * .37; [k.rod(BAMB, (x * W * .62, D, z + d), (x * W * .62, D + .5, z + d), .022, 4) for x in (1, -1) for d in (-.3, .3)]; [two(k, [(q * W * .8, D + .46, z - .4), (q * W * .8, D + .46, z + .4), (0, D + .8, z + .36), (0, D + .8, z - .36)], [(0, 1, 2, 3)], STRAW if q > 0 else STRAW2) for q in (1, -1)]; segel(k, D, .3, lambda k: (rah(k, 0, H * .9, 1.35 * s, 1.45 * s, H * .78, .8, .36, CREAM, zeichen=False, r=.055)))
        elif art == 'kanu':
            for q in (1, -1):
                h = Hull(L + .1 * q, lambda u: W * .42 * (1 - .95 * abs(u) ** 3), lambda u: D - .08 + .5 * abs(u) ** 5, lambda u: -.28 + .3 * abs(u) ** 4, .5, (.3, .24))
                with k.at((q * W * .72, 0, 0)): shell(k, h, streif_(C1, C2, X or zwei(CREAM)), 14, 3, D - .16, .04, 0, 0x5a3820, C2, .02, 2); stem(k, h, 1, C2, .04, .14); stem(k, h, -1, C2, .035, .1); schmuck(k, h, q)
            [k.rod(WOOD, (-W * 1.12, D - .05, z * L), (W * 1.12, D - .05, z * L), .03, 5) for z in (-.36, -.18, 0, .18, .34)]; n = 9 if big else 7; [k.box(mix(CUT, WOOD2, i * .37 % 1), (-W * .96 + (i + .5) * W * 1.92 / n, D - .035, -.05), (W * 1.92 / n - .012, .035, L * .74), b=0) for i in range(n)]; z = -L * .33
            for i in range(6): a = -1.2 + i * .4; R_ = W * .72; two(k, [(math.sin(a) * R_, D + .2 + math.cos(a) * .5, z - .42), (math.sin(a + .4) * R_, D + .2 + math.cos(a + .4) * .5, z - .42), (math.sin(a + .4) * R_, D + .2 + math.cos(a + .4) * .5, z + .42), (math.sin(a) * R_, D + .2 + math.cos(a) * .5, z + .42)], [(0, 1, 2, 3)], T if i % 2 and f_ != 5 else DACH[f_][i % 2], 't' if i % 2 and f_ != 5 else 'v')
            [k.rod(BAMB, (q * W * .68, D, z + d), (q * W * .68, D + .42, z + d), .02, 4) for q in (1, -1) for d in (-.4, .4)]; segel(k, D, .3, lambda k: rah(k, 0, H * .86, 1.3 * s, 1.36 * s, H * .74, .8, .34, 0xe6d0a4, zeichen=False, r=.05))
        elif art == 'nil':
            h = Hull(L, lambda u: W * (1 - .6 * max(0, u) ** 3) * (1 - .45 * max(0, -u) ** 3), lambda u: (.56 if not big else .76) + .4 * max(0, u) ** 4 + .55 * max(0, -u) ** 4, lambda u: -.32 + .3 * abs(u) ** 4, .42, (.4, .4)); shell(k, h, streif_(C1, C2, lambda i: (T, 't') if i % 3 else (0xe8c050, 'v')), 12, 4, D, .055, .02, strips=5, rail=0xe8c050, ends=(C2, C2))
            for q in (1, -1): z = q * (L / 2 + .16); y = h.top(q); pipe(k, 0x3f8a6a, [(0, y - .1, z - q * .1), (0, y + .28, z + q * .1), (0, y + .52, z)], [.08, .065, .055], 6); lat(k, [(.055, 0), (.09, .07), (.19, .24), (.21, .27)], [0xe8c050, 0x3f8a6a, T], 8, (0, y + .5, z), cap=0xe8c050, rx=-q * .3)
            z = zb + .1; k.box(0xf0e0b8, (0, D, z), (W * 1.05, .52, .62), b=0); [k.box(c, (0, D + dy, z), (W * 1.07, .05, .64), b=0, m='t' if c is T else 'v') for dy, c in ((.42, T), (.02, 0x3f8a6a))]; k.box(0xe8c050, (0, D + .52, z), (W * 1.2, .05, .76), b=0); k.box(0x3a2418, (0, D, z + .312), (.2, .36, .01), b=0); [[k.rod(PINE, (q * (W * .85), .8, z - .55), (q * (W + .1), -.35, z - .95), .026, 4)] for q in (1, -1)]; segel(k, D, .3, lambda k: rah(k, 0, H * .84, 2.0 * s, 1.9 * s, H * .74, .85, .4, 0xf4e8c8, zeichen=False, r=.06))
        else:                                                           # Schilf: breites Binsenfloß mit hochgezogenen Enden
            schilfboot(k, L, W * 1.02, .16, .8, 16, r=.27 if not big else .36); n = round(L * .74 / .2); [k.box(mix(SCHILF, SCHILF2, i * .4 % 1), (0, D - .04, -L * .37 + (i + .5) * L * .74 / n), (W * 1.7, .045, L * .74 / n - .01), b=0) for i in range(n)]; [k.box(SCHILF2, (0, .2, z * L), (W * 1.5, max(.05, D - .24), .14), b=0) for z in (-.3, 0, .3)]; puma(k, (0, 1.06, L / 2), 1.3 * s ** .5); z = -L * .29
            [k.rod(BAMB, (x * W * .6, D, z + d), (x * W * .6, D + .46, z + d), .022, 4) for x in (1, -1) for d in (-.32, .32)]; [two(k, [(q * W * .78, D + .4, z - .42), (q * W * .78, D + .4, z + .42), (0, D + .74, z + .4), (0, D + .74, z - .4)], [(0, 1, 2, 3)], T if q > 0 else SCHILF, 't' if q > 0 else 'v') for q in (1, -1)]; segel(k, D, .3, lambda k: rah(k, 0, H * .84, 1.4 * s, 1.46 * s, H * .74, .78, .36, 0xe6d0a0, zeichen=False, r=.05))
        Z = (-.6, 0, .6, 1.2) if big else (-.45, .1, .65)
        for q in (1, -1): oars(k, q, ((1.12 if art in ('kanu',) else 1.) * W, D + .3 if art not in ('floss', 'schilf', 'kanu') else D + .1, 0), Z, (-.24, .1), (.66, -D - .24), .022, bl=.22, bw=.08)
        last(k, W / .76, D, (zb + .78) if art == 'dhau' else L * .3, {'dhau': 1, 'nil': 1, 'dschunke': 0}.get(art, 2))
    return g
FR = {1: ('dhau', 0xb58a58, 0x94683e, lambda i: (T, 't')), 4: ('kanu', 0xc9a878, 0xa8845a, None), 5: ('kanu', 0x85583a, 0x6e4526, None), 6: ('kanu', 0x8a5a38, 0x70462a, zwei(JADE)), 10: ('dschunke', 0x6a4a34, 0x523726, zwei(SCHW)), 12: ('dhau', 0x9a3a28, 0x7e2c20, zwei(GOLD)), 13: ('floss', 0x9a7248, 0x7a5636, None), 15: ('dschunke', 0x8a5a38, 0x6e4428, None), 16: ('schilf', 0, 0, None), 17: ('kanu', 0x7a4c2c, 0x62391f, zwei(0xc89a3a)), 18: ('nil', 0xc09058, 0x9a6e40, None), 19: ('dhau', 0x8a5a34, 0x6e4426, lambda i: (0x3a2216, 'v') if i % 2 else (T, 't'))}
KRIEG = [globals()[f'u_war_v{f}'] for f in range(20) if f != 14]
ALL = {f.__name__: lift(f) for f in KRIEG} | {f'u_{t}_v{f}': lift(fracht(a, t == 'troop', c1, c2, x, f)) for f, (a, c1, c2, x) in FR.items() for t in ('cog', 'troop')}
