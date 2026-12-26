# Volk 23 Perser (Weltreich der Großkönige), frei nach der Geschichte: Lehmziegelhäuser mit Kuppeln und Windtürmen, Sandsteinterrassen mit Freitreppen,
# schlanke Säulen mit Doppelstier-Kapitellen, blau glasierte Ziegel mit goldenen Rosetten, Stufenzinnen, Torbögen (Iwan), Zypressen, Wasserbecken, Teppiche.
# Spielerfarbe in Teppichen, Sonnensegeln, Behängen, Ziegelbändern und Fahnen.
# Haupthallen, Wohnhäuser (je Stufe drei Varianten: fhome_23_<stufe>, …_b, …_c), Volksbau Apadana, alle Bauten, Mauern, Tor.
from imm import *
from schlank import kiste
def bx(k, c, p, d, r=(0, 0, 0), m=None, ohne=(0,)): kiste(k, c, p, d, r, m or mt(c), None, ohne if not (r[0] or r[2]) else ())
LEHM, LEHM2, LEHM3 = 0xd9b98a, 0xc7a473, 0xa98658
SAND, SAND2, SAND3 = 0xe9d8b2, 0xd6c196, 0xbfa679
BLAU, BLAU2, TUERK, GELB, ROT = 0x2f6f9f, 0x245880, 0x3f9f9c, 0xe6b440, 0xa8432f
HOLZ, HOLZ2, HOLZD = 0x9a6b40, 0x7a5232, 0x4a3222
DUNK, HAUT, GND = 0x2a1e18, 0xc08a5e, 0xb99a68
# ====================================================================== Grundformen
def lt(k, p, ry=0, c=T, s=1.):
    """Zierfigur mit hoher Filzkappe"""
    leute(k, p, ry, c, HAUT, s); x, y, z = p; k.cyl(0x2a1d18, (x, y + .37 * s, z + .012 * s), .05 * s, .05 * s, 6, .5); k.cyl(SAND, (x, y + .43 * s, z), .05 * s, .07 * s, 7, 1.1)
def zinnen(k, w, d, y, c=SAND, s=.2, seiten='vhlr', farb=T):
    """Stufenzinnen rund um ein Dach w × d auf Höhe y, abwechselnd mit farbigem Feld"""
    def reihe(L, f):
        n = max(2, round(L / (s * 1.45)))
        for i in range(n):
            u = -L / 2 + L * (i + .5) / n
            with k.at(f(u)): bx(k, c, (0, 0, 0), (s, s * .42, s * .5)); bx(k, tint(c, 1.05), (0, s * .42, 0), (s * .62, s * .34, s * .5)); bx(k, farb if i % 2 else GELB, (0, s * .76, 0), (s * .28, s * .28, s * .46))
    for q, z in (('v', d / 2 - s * .25), ('h', -d / 2 + s * .25)): q in seiten and reihe(w, lambda u, z=z: (u, y, z))
    for q, e in (('r', 1), ('l', -1)):
        if q in seiten:
            n = max(1, round((d - s) / (s * 1.45)))
            for i in range(n):
                with k.at((e * (w / 2 - s * .25), y, -d / 2 + s * .5 + (d - s) * (i + .5) / n), PI / 2): bx(k, c, (0, 0, 0), (s, s * .42, s * .5)); bx(k, tint(c, 1.05), (0, s * .42, 0), (s * .62, s * .34, s * .5)); bx(k, farb if i % 2 else GELB, (0, s * .76, 0), (s * .28, s * .28, s * .46))
def fries(k, w, d, y, h=.11, c=BLAU, seiten='vhlr'):
    """Glasiertes Ziegelband mit goldenen Rosetten"""
    bx(k, c, (0, y, 0), (w + .03, h, d + .03)); [bx(k, GELB, (0, y + q, 0), (w + .045, .014, d + .045)) for q in (-.012, h)]
    for q, L, o, r in (('v', w, d / 2, 0), ('h', w, d / 2, PI), ('r', d, w / 2, PI / 2), ('l', d, w / 2, -PI / 2)):
        if q in seiten:
            with k.at((0, y + h / 2, 0), r): n = max(2, round(L / .3)); [disc(k, SAND if i % 2 else GELB, (-L / 2 + L * (i + .5) / n, 0, o + .02), h * .33, 6) for i in range(n)]
def bogen(k, c, w, h, z=0., n=8, m=None):
    """Spitzbogenfläche, Mitte unten im Ursprung, Blick +z"""
    r = w / 2; y0 = h - r * 1.15; P = [(-r, 0), (r, 0), (r, y0)] + [(r * math.cos(i / n * PI) * (1 - .0 * i), y0 + r * 1.15 * math.sin(i / n * PI) ** .85) for i in range(1, n)] + [(-r, y0)]
    k.add([(x, y, z) for x, y in P], [tuple(range(len(P)))], c, m or mt(c), jit=0)
def tuer(k, p, w=.32, h=.6, ry=0, c=HOLZ2, rahm=T, glas=False):
    """Bogentür mit Rahmen, Nagelreihen und Trittstein"""
    with k.at(p, ry):
        bx(k, SAND2, (0, 0, .015), (w + .2, h + .12, .05)); bogen(k, BLAU if glas else SAND, w + .15, h + .08, .044); bogen(k, rahm, w + .07, h + .04, .049); bogen(k, c, w, h, .054); qd(k, tint(c, .6), (0, 0, .058), (.015, h * .92)); [k.ball(GELB, (x * w, h * y, .06), .014, 0) for x in (-.28, .28) for y in (.25, .5, .72)]; bx(k, SAND, (0, 0, .13), (w + .16, .05, .2))
def fenster(k, p, w=.17, h=.26, ry=0, rahm=SAND, gitter=True):
    """Bogenfenster mit warmem Licht und Holzgitter"""
    with k.at(p, ry):
        bogen(k, rahm, w + .08, h + .07, .012); bogen(k, GLOW, w, h, .018, 8, 'g')
        if gitter: [qd(k, HOLZ2, (x * w, 0, .022), (.014, h * .78)) for x in (-.2, .2)]; [qd(k, HOLZ2, (0, h * y, .023), (w, .013)) for y in (.3, .58)]
def nische(k, p, w=.3, h=.5, ry=0, c=SAND):
    """Dunkler Bogen in der Wand (Arkade, Werkstatt, Laden)"""
    with k.at(p, ry): bx(k, c, (0, 0, .01), (w + .12, .04, .06)); bogen(k, c, w + .1, h + .07, .012); bogen(k, DUNK, w, h, .02)
def luke(k, p, ry=0):
    with k.at(p, ry): qd(k, DUNK, (0, 0, .012), (.12, .12)); bx(k, HOLZ, (0, .12, .02), (.2, .03, .05))
def balken(k, w, y, z, n=5, c=HOLZ2):
    """Dachbalken, die aus der Lehmwand ragen"""
    [k.rod(c, (-w / 2 + w * (i + .5) / n, y, z), (-w / 2 + w * (i + .5) / n, y, z + .12), .026, 5) for i in range(n)]
def kuppel(k, p, r, h=None, c=LEHM, glas=False, spitze=True):
    """Kuppel: Lehm mit Ringen und Luftloch, oder glasiert mit goldener Spitze"""
    h = h or r * .95; P = [(r * math.cos(a), h * math.sin(a)) for a in (0, .3, .6, .9, 1.2, 1.42)]; C = [BLAU, TUERK, BLAU, TUERK, BLAU] if glas else [c, tint(c, 1.06), c, tint(c, 1.08), tint(c, 1.1)]
    lat(k, [(r * 1.06, -.06), (r * 1.06, .02)], GELB if glas else tint(c, .88), 12, p); lat(k, P, C, 12, p); x, y, z = p
    if glas and spitze: k.rod(GOLD, (x, y + h * .97, z), (x, y + h + .22, z), .016, 5); k.ball(GOLD, (x, y + h + .06, z), .04, 0); k.ball(GOLD, (x, y + h + .16, z), .025, 0)
    elif spitze: k.cyl(tint(c, .8), (x, y + h * .95, z), r * .16, .08, 7); k.cyl(DUNK, (x, y + h * .95 + .075, z), r * .1, .01, 7)
def tonne(k, p, w, d, h, c=LEHM, ry=0, n=7):
    """Tonnengewölbe, Achse entlang z; p = Mitte auf Traufhöhe"""
    with k.at(p, ry):
        A = [(-w / 2 * math.cos(i / n * PI), h * math.sin(i / n * PI)) for i in range(n + 1)]
        for i in range(n): (x0, y0), (x1, y1) = A[i], A[i + 1]; k.add([(x0, y0, d / 2), (x1, y1, d / 2), (x1, y1, -d / 2), (x0, y0, -d / 2)], [(0, 3, 2, 1)[::-1]], tint(c, 1 + .05 * (i % 2)), jit=.03)
        for e in (1, -1): V = [(x, y, e * d / 2) for x, y in A]; k.add(V, [tuple(range(n + 1))[::-1] if e > 0 else tuple(range(n + 1))], tint(c, .94))
        [k.tube(tint(c, 1.14), [(x * 1.02, y + .008, z) for x, y in A], .025, 4) for z in (-d * .48, 0, d * .48)]
def wand(k, p, w, h, d, c=LEHM, ry=0, sockel=True, putz=True):
    """Geböschte Lehmwand mit Sockel und einzelnen sichtbaren Ziegeln"""
    with k.at(p, ry):
        stumpf(k, c, (0, 0, 0), w + .07, d + .07, w - .01, d - .01, h); sockel and bx(k, LEHM3, (0, 0, 0), (w + .11, .09, d + .11))
        if putz: [bx(k, mix(c, LEHM3, k.R(.25, .7)), (k.R(-.42, .42) * w, k.R(.16, .85) * h, d / 2 + .004), (.13, .045, .03)) for _ in range(max(3, int(w * 4)))]; [bx(k, mix(c, LEHM3, k.R(.25, .7)), (e * (w / 2 + .004), k.R(.16, .85) * h, k.R(-.4, .4) * d), (.03, .045, .13)) for e in (1, -1) for _ in range(max(2, int(d * 3)))]
def haus(k, p, w, h, d, dach='flach', ry=0, c=LEHM, tx=0., fen=(), glas=False, band=None):
    """Wohnbau: dach = flach | zinne | kuppel | kuppeln | tonne. fen = x-Lagen der Fenster vorn"""
    with k.at(p, ry):
        wand(k, (0, 0, 0), w, h, d, c); tuer(k, (tx, 0, d / 2 + .02), .3, min(.56, h * .74), 0, HOLZ2, T, glas); [fenster(k, (x, h * .42, d / 2 + .01), .15, .22) for x in fen]; [luke(k, (e * w / 2, h * .62, 0), e * PI / 2) for e in (1, -1)]; luke(k, (0, h * .62, -d / 2), PI)
        if glas: fries(k, w, d, h - .14)
        if band: bx(k, band, (0, h - .1, 0), (w + .035, .06, d + .035))
        if dach in ('flach', 'zinne'):
            bx(k, mix(c, 0xfff4dc, .4), (0, h - .02, 0), (w - .02, .03, d - .02)); balken(k, w * .9, h - .16 if not glas else h - .24, d / 2 - .02, max(3, round(w / .3)))
            if dach == 'flach': [bx(k, tint(c, 1.06), (0, h, e * (d / 2 - .04)), (w, .1, .08)) for e in (1, -1)]; [bx(k, tint(c, 1.06), (e * (w / 2 - .04), h, 0), (.08, .1, d - .16)) for e in (1, -1)]
            else: zinnen(k, w, d, h)
        elif dach == 'kuppel': bx(k, tint(c, 1.05), (0, h, 0), (w * .98, .06, d * .98)); kuppel(k, (0, h + .06, 0), min(w, d) * .43, None, c, glas)
        elif dach == 'kuppeln': n = max(2, round(w / d)); bx(k, tint(c, 1.05), (0, h, 0), (w * .98, .06, d * .98)); [kuppel(k, (-w / 2 + w * (i + .5) / n, h + .06, 0), min(w / n, d) * .43, None, c, glas) for i in range(n)]
        elif dach == 'tonne': tonne(k, (0, h - .01, 0), w * .98, d * 1.0, w * .36, c)
def windturm(k, p, h=1.9, w=.42, c=LEHM, glas=False):
    """Windfänger (Badgir): Schaft mit hohen Schlitzen, Balken und Deckplatte"""
    with k.at(p):
        stumpf(k, c, (0, 0, 0), w * 1.12, w * 1.12, w * .96, w * .96, h * .68); bx(k, tint(c, .85), (0, h * .66, 0), (w * 1.12, .05, w * 1.12)); bx(k, DUNK, (0, h * .7, 0), (w * .74, h * .22, w * .74)); [bx(k, tint(c, 1.05), (x * w * .42, h * .7, z * w * .42), (w * .16, h * .22, w * .16)) for x in (1, -1) for z in (1, -1)]
        [bx(k, tint(c, 1.05), (q * w * .14, h * .7, e * w * .44), (w * .08, h * .22, w * .07)) for q in (1, -1) for e in (1, -1)]; [bx(k, tint(c, 1.05), (e * w * .44, h * .7, q * w * .14), (w * .07, h * .22, w * .08)) for q in (1, -1) for e in (1, -1)]
        bx(k, T if glas else tint(c, .9), (0, h * .92, 0), (w * 1.08, .05, w * 1.08)); bx(k, tint(c, 1.1), (0, h * .92 + .05, 0), (w * 1.16, .05, w * 1.16)); [k.rod(HOLZ2, (-w * .75, h * y, q * w * .28), (w * .75, h * y, q * w * .28), .018, 4) for y in (.63,) for q in (1, -1)]
def stierkopf(k, p, s=1., ry=0, c=SAND):
    with k.at(p, ry, s): bx(k, c, (0, 0, .1), (.11, .12, .2)); bx(k, c, (0, .06, .21), (.09, .09, .12)); [k.cone(GELB, (e * .045, .15, .2), .018, .09, 4, (0, 0, -e * .5)) for e in (1, -1)]; [k.ball(DUNK, (e * .045, .115, .27), .011, 0) for e in (1, -1)]
def saeule(k, p, h=1.4, r=.07, c=SAND, stier=True):
    """Schlanke Säule: Glockenbasis, kannelierter Schaft, Doppelstier-Kapitell"""
    with k.at(p):
        bx(k, SAND2, (0, 0, 0), (r * 3.2, .05, r * 3.2)); lat(k, [(r * 1.55, .05), (r * 1.3, .13), (r * 1.05, .18)], [SAND2, SAND], 10, cap=False); q = h - .24 if stier else h - .08; k.cyl(c, (0, .18, 0), r, q - .18, 10, .86, jit=.05); [k.cyl(cc, (0, y, 0), r * 1.08, .035, 10) for cc, y in ((T, q - .1), (GELB, q - .06))]
        if stier: bx(k, SAND2, (0, q - .02, 0), (r * 1.9, .06, r * 1.9)); [stierkopf(k, (0, q + .02, 0), r / .075 * .8, e * PI / 2) for e in (1, -1)]; bx(k, HOLZ2, (0, h - .05, 0), (r * 3.4, .05, r * 1.9))
        else: bx(k, SAND2, (0, h - .08, 0), (r * 2.6, .08, r * 2.6))
def halle(k, p, nx, nz, w, d, h, r=.07, dach=True, ry=0):
    """Offene Säulenhalle mit Flachdach, Balken und Zinnen"""
    with k.at(p, ry):
        for i in range(nx):
            for j in range(nz): saeule(k, (-w / 2 + w * i / max(1, nx - 1), 0, -d / 2 + d * j / max(1, nz - 1)), h, r)
        if dach: a, b = w + .36, d + .36; bx(k, HOLZ2, (0, h, 0), (a, .08, b)); fries(k, a, b, h + .09, .12); bx(k, SAND, (0, h + .22, 0), (a + .06, .05, b + .06)); zinnen(k, a, b, h + .27, SAND, .19)
def treppe(k, p, w, n=5, d=.13, h=.08, ry=0, c=SAND): 
    with k.at(p, ry): [bx(k, tint(c, 1 - .02 * i), (0, 0, d * i), (w, h * (n - i), d + .01)) for i in range(n)]
def terrasse(k, p, w, d, h, c=SAND, relief=True):
    """Sandsteinterrasse mit Relief der Gabenbringer an der Vorderseite"""
    with k.at(p):
        bx(k, c, (0, 0, 0), (w, h, d)); bx(k, SAND2, (0, h - .05, 0), (w + .07, .05, d + .07)); bx(k, SAND3, (0, 0, 0), (w + .06, .05, d + .06))
        if relief and h > .24:
            n = round(w / .2)
            for i in range(n): x = -w / 2 + w * (i + .5) / n; q = min(.2, h - .13); bx(k, SAND2, (x, .07, d / 2 + .006), (.07, q * .7, .025)); k.ball(SAND2, (x, .07 + q * .85, d / 2 + .012), .026, 0); i % 3 == 0 and bx(k, GELB, (x + .05, .07 + q * .4, d / 2 + .012), (.03, .05, .02))
def iwan(k, p, w=1.1, h=1.5, d=.5, ry=0, c=SAND, flagge=True):
    """Torbau mit tiefem Spitzbogen in glasierten Ziegeln"""
    with k.at(p, ry):
        for e in (1, -1): bx(k, c, (e * w * .4, 0, 0), (w * .2, h, d))
        bx(k, c, (0, h * .72, 0), (w * .62, h * .28, d)); bx(k, DUNK, (0, 0, -d * .36), (w * .62, h * .74, .04)); bogen(k, BLAU, w * .6, h * .78, -d * .3); bogen(k, 0x3a2a22, w * .5, h * .7, -d * .29)
        n = 9; [bx(k, BLAU if i % 2 else TUERK, (math.cos(a) * w * .335, h * .47 + math.sin(a) * h * .3, d / 2 + .012), (.075, .1, .04), (0, 0, a - PI / 2)) for i, a in enumerate((j + .5) / n * PI for j in range(n))]; [bx(k, BLAU if q % 2 else TUERK, (e * w * .335, .02 + q * .115, d / 2 + .004), (.07, .1, .035)) for e in (1, -1) for q in range(max(2, int(h * .45 / .115)))]
        fries(k, w, d, h - .16, .12); zinnen(k, w, d, h, c, .17, 'vh'); flagge and fluegel(k, (0, h * .885, d / 2 + .04), .8)
def fluegel(k, p, s=1.):
    """Goldene Flügelscheibe"""
    with k.at(p, 0, s): disc(k, GOLD, (0, 0, .02), .075, 10); disc(k, T, (0, 0, .028), .045, 8); [k.add([(e * .06, .035, .015), (e * .3, .055 - i * .022, .015), (e * .28, .03 - i * .022, .015), (e * .06, .005, .015)], [(0, 3, 2, 1) if e > 0 else (0, 1, 2, 3)], GOLD if i % 2 else BLAU, jit=0) for e in (1, -1) for i in range(3)]
def zypresse(k, p, s=1.): tree(k, p, s, 'cypress')
def teppich(k, p, w=.8, d=.5, ry=0, c=T):
    """Teppich mit Bordüre und Rauten"""
    with k.at(p, ry): y = .062; bx(k, ROT if c == T else T, (0, y, 0), (w, .012, d)); bx(k, c, (0, y + .008, 0), (w * .86, .01, d * .8)); [bx(k, GELB, (w * u, y + .013, 0), (.09, .009, .09), (0, PI / 4, 0)) for u in (-.25, 0, .25)]; [bx(k, SAND, (e * w * .52, y, 0), (.03, .008, d * .92)) for e in (1, -1)]
def leine(k, a, b, h=.75):
    """Teppiche zum Lüften auf einer Stange"""
    [k.rod(HOLZ2, (*[q[0]], 0, q[1]), (q[0], h, q[1]), .022, 4) for q in (a, b)]; k.rod(HOLZ, (a[0], h - .03, a[1]), (b[0], h - .03, b[1]), .016, 4); L = math.dist(a, b); r = -math.atan2(b[1] - a[1], b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, h - .02, (a[1] + b[1]) / 2), r): [tuch(k, (u * L, 0, .0), L * .36, h * .62, 0, c, c2, 5) for u, c, c2 in ((-.22, T, GELB), (.22, ROT, SAND))]
def garten(k, p, w=1.1, d=.55, ry=0):
    """Wasserbecken mit Einfassung, Blumen und Springstrahl"""
    with k.at(p, ry): wasser(k, (0, 0, 0), w, d, 0x4aa0b8, 0x8ad0dc, .06, SAND); lat(k, [(.07, 0), (.05, .14), (.09, .17)], SAND, 7, cap=0x8ad0dc); [k.ball(k.pick((0xd86bb0, 0xf2b705, 0xe4572e, 0x7fae4a)), (x, .09, e * (d / 2 + .15)), .055, 0) for e in (1, -1) for x in [-w / 2 + w * (i + .5) / 5 for i in range(5)]]
def ross(k, p, ry=0, c=0x8a5a34, s=1.): nag(k, p, ry, c, s, True)
def kamel(k, p, ry=0, s=1.): nag(k, p, ry, 0xc49a64, s, True, 0x8a6238, 'camel')
def krug(k, p, s=1.): topf(k, p, s, TERRA, BLAU, 1)
def mauer(k, a, b, h=.6, d=.24, z=True, c=LEHM):
    """Lehmmauer mit Stufenzinnen"""
    L = math.dist(a, b); r = -math.atan2(b[1] - a[1], b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), r): bx(k, LEHM3, (0, 0, 0), (L + .04, .08, d + .06)); stumpf(k, c, (0, 0, 0), L, d + .05, L, d - .02, h); bx(k, tint(c, 1.08), (0, h, 0), (L, .04, d + .03)); z and zinnen(k, L, d * .6, h + .04, c, .16, 'v')
def turm(k, p, w, h, c=LEHM, glas=False, d=None, spitz=True):
    """Rechteckiger Mauerturm mit Lisenen, Schießscharten und Zinnen"""
    d = d or w
    with k.at(p):
        stumpf(k, c, (0, 0, 0), w * 1.12, d * 1.12, w, d, h); bx(k, LEHM3 if c == LEHM else SAND3, (0, 0, 0), (w * 1.17, .12, d * 1.17)); [bx(k, tint(c, 1.07), (x * w * .3, .1, e * d * .515), (w * .13, h - .3, .06)) for x in (-1, 0, 1) for e in (1, -1)]; [bx(k, tint(c, 1.07), (e * w * .515, .1, x * d * .3), (.06, h - .3, d * .13)) for x in (-1, 0, 1) for e in (1, -1)]
        [slit(k, (x * w * .15, h * .6, d * .51), 0, .2) for x in (-1, 1)]; fries(k, w * 1.03, d * 1.03, h - .2, .11) if glas else bx(k, T, (0, h - .16, 0), (w * 1.05, .06, d * 1.05)); bx(k, tint(c, 1.1), (0, h - .03, 0), (w * 1.12, .06, d * 1.12)); zinnen(k, w * 1.1, d * 1.1, h + .03, c, min(.22, w * .24))
def zelt(k, p, w=1.0, d=.8, h=.75, ry=0):
    """Sonnensegel mit gestreiftem Dach auf vier Stangen"""
    with k.at(p, ry): [k.rod(HOLZ2, (x * w / 2, 0, z * d / 2), (x * w / 2, h - (.12 if z > 0 else 0), z * d / 2), .024, 4) for x in (1, -1) for z in (1, -1)]; awn(k, (0, h + .01, -d / 2), w * 1.1, d * 1.12, .16, 6)
def bude(k, p, art=0, ry=0):
    """Basarstand: Teppiche, Gewürze, Keramik oder Früchte"""
    with k.at(p, ry):
        zelt(k, (0, 0, 0), .95, .6, .88); bx(k, HOLZ, (0, .26, .1), (.88, .05, .38)); [bx(k, HOLZ2, (x, 0, .1), (.05, .26, .32)) for x in (-.38, .38)]; tuch(k, (0, .29, .27), .86, .2, 0, T, GELB, 7)
        if art == 0: [k.rod(c, (x, .355, -.05), (x, .355, .26), .045, 7, m=mt(c)) for x, c in ((-.3, ROT), (-.18, T), (-.06, BLAU), (.06, GELB), (.18, T))]; [k.rod(c, (x, .435, -.05), (x, .435, .26), .045, 7, m=mt(c)) for x, c in ((-.24, BLAU), (-.12, GELB), (0, ROT))]
        elif art == 1: [(lat(k, [(.075, .31), (.09, .36)], HOLZ, 7, (x, 0, .1), cap=False), k.cone(c, (x, .35, .1), .08, .1, 7)) for x, c in ((-.3, 0xd9702a), (-.1, 0xe6b440), (.1, 0xa8432f), (.3, 0x7f9a4a))]
        elif art == 2: [topf(k, (x, .31, .1), .7, BLAU if i % 2 else TUERK, SAND, i % 3) for i, x in enumerate((-.3, -.1, .1, .3))]
        else: [korb(k, (x, .31, .1), .9, c) for x, c in ((-.28, 0xd0342c), (0, 0xe6a030), (.28, 0x6a3a8a))]
        lt(k, (.05, 0, -.14), 0, (0x6a4a80, 0x3f6f5a, 0x8a3a3a, 0x35557a)[art], .95)
def lampe(k, p, h=.95):
    """Öllampe auf Bronzeständer"""
    x, y, z = p; k.rod(BRONZE, p, (x, y + h, z), .024, 5); k.cyl(BRONZE, p, .1, .04, 7); lat(k, [(.03, 0), (.1, .06), (.08, .09)], BRONZE, 8, (x, y + h, z)); k.ball(GLOW, (x, y + h + .13, z), (.045, .07, .045), 0, m='g')
def fahne(k, p, h=1.6): mast(k, p, h, .6, .42)
# ====================================================================== Haupthallen (4 × 4)
def hall_0_23(k):                                                       # Lager: Lehmhalle mit Kuppeln, großes Fürstenzelt, Mauer, Brunnen, Zypressen
    bod(k, 5.85, 5.85, GND); haus(k, (0, 0, -1.55), 3.2, .95, 1.4, 'kuppeln', 0, LEHM, 0, (-1.1, 1.1), False, T); haus(k, (-2.0, 0, .35), .95, .72, 1.15, 'tonne', PI / 2, LEHM2); windturm(k, (1.95, 0, -1.6), 1.75, .4)
    [mauer(k, a, b, .5) for a, b in (((-2.7, -2.65), (2.7, -2.65)), ((2.68, -2.5), (2.68, -.4)), ((-2.68, -.6), (-2.68, -2.5)))]
    with k.at((1.75, 0, .95)): [k.rod(HOLZ2, (x * .62, 0, z * .5), (x * .62, .8, z * .5), .03, 5) for x in (1, -1) for z in (1, -1)]; k.rod(HOLZ2, (0, 0, 0), (0, 1.5, 0), .035, 5); lat(k, [(1.0, .78), (.45, 1.12), (.05, 1.5)], [T, SAND], 8, ph=PI / 8, cap=False, m='t'); k.ball(GOLD, (0, 1.54, 0), .05, 0); teppich(k, (0, 0, 0), 1.0, .8); [topf(k, (x, .06, -.2), .8, BLAU, SAND, 1) for x in (-.3, .3)]
    garten(k, (-.2, 0, 1.15), 1.1, .6); [zypresse(k, (x, 0, z), s) for x, z, s in ((-2.45, 1.7, 1.1), (2.5, 2.35, 1.), (-1.2, -2.3, .9))]; leine(k, (-2.4, 2.45), (-1.0, 2.45)); [krug(k, (x, 0, z), 1.) for x, z in ((.75, -.6), (.95, -.5))]; kamel(k, (-1.3, 0, 1.75), .5); lt(k, (-.55, 0, .35), .4); lt(k, (.55, 0, 1.75), -1.1, 0x35557a); [fahne(k, (e * 1.0, 0, -.5), 1.8) for e in (1, -1)]; k.mark('spots', (0, 0, 2.2), PI)
def hall_1_23(k):                                                       # Dorf: Statthalterhaus auf Terrasse mit Säulenvorhalle, zwei Windtürme, Wassergarten
    bod(k, 5.85, 5.85, GND); terrasse(k, (0, 0, -1.3), 4.5, 2.35, .32); treppe(k, (0, 0, -.1), 1.5, 4)
    with k.at((0, .32, -1.3)): haus(k, (0, 0, -.35), 3.7, 1.15, 1.35, 'zinne', 0, SAND, 0, (-1.35, -.8, .8, 1.35), True); [windturm(k, (e * 1.55, 1.1, -.75), 1.15, .42, SAND, True) for e in (1, -1)]; kuppel(k, (0, 1.2, -.4), .5, .5, SAND, True); [saeule(k, (x, 0, .85), 1.1, .06) for x in (-1.35, -.55, .55, 1.35)]; bx(k, HOLZ2, (0, 1.1, .65), (3.1, .07, .75)); fries(k, 3.1, .75, 1.17, .1); bx(k, SAND, (0, 1.28, 0), (3.16, .04, .81)); zinnen(k, 3.1, .75, 1.32, SAND, .17, 'v')
    garten(k, (0, 0, 1.45), .8, 1.5); [zypresse(k, (e * .85, 0, z), .95) for e in (1, -1) for z in (.95, 2.15)]; haus(k, (-2.15, 0, 1.0), .95, .75, .9, 'kuppel', PI / 2, LEHM); zelt(k, (2.0, 0, 1.05), 1.0, .8, .85); teppich(k, (2.0, 0, 1.05), .8, .5); mauer(k, (-2.65, 2.62), (-1.1, 2.62), .42); mauer(k, (1.1, 2.62), (2.65, 2.62), .42); [lampe(k, (e * .95, 0, .35)) for e in (1, -1)]; ross(k, (1.6, 0, 2.05), -.6, 0xe8e0d0); lt(k, (2.0, .07, .95), 0, 0x35557a); lt(k, (-1.4, 0, 1.6), .8); [fahne(k, (e * 2.45, 0, -.0), 1.9) for e in (1, -1)]; k.mark('spots', (0, 0, 2.6), PI)
def hall_2_23(k):                                                       # Stadt: Großkönigspalast auf hoher Terrasse, doppelte Freitreppe, Säulenhalle, blaue Kuppel, Torbogen
    bod(k, 5.9, 5.9, GND); pfl(k, (0, 0, 1.7), 4.8, 2.1, SAND, SAND2, .42); terrasse(k, (0, 0, -1.15), 5.0, 2.9, .5)
    for e in (1, -1):                                                   # Doppeltreppe entlang der Front
        n = 7; [bx(k, tint(SAND, 1 - .015 * i), (e * (.62 + i * .19), 0, .5), (.2, .5 * (n - i) / n, .4)) for i in range(n)]; bx(k, SAND2, (e * 1.2, 0, .72), (1.5, .14, .05)); [bx(k, T if i % 2 else BLAU, (e * (.6 + i * .19), .5 * (n - i) / n * .4, .715), (.09, .09, .02)) for i in range(n - 1)]
    bx(k, SAND, (0, 0, .5), (1.06, .5, .4))
    with k.at((0, .5, -1.15)): haus(k, (0, 0, -.55), 4.2, 1.45, 1.6, 'zinne', 0, SAND, 0, (), True); [fenster(k, (x, .62, .27), .2, .34) for x in (-1.75, -1.25, 1.25, 1.75)]; [turm(k, (e * 2.1, 0, -.55), .72, 2.0, SAND, True, 1.5) for e in (1, -1)]; lat(k, [(.8, 1.4), (.78, 1.75)], [SAND], 12, (0, 0, -.55)); lat(k, [(.795, 1.62), (.795, 1.72)], T, 12, (0, 0, -.55), cap=False, m='t'); kuppel(k, (0, 1.78, -.55), .78, .85, SAND, True); halle(k, (0, 0, .82), 5, 2, 2.6, .6, 1.3, .06); 
    iwan(k, (0, 0, 2.35), 1.35, 1.35, .42); [zypresse(k, (e * x, 0, z), s) for e in (1, -1) for x, z, s in ((1.15, 2.2, .95), (2.6, 1.1, 1.1))]; [garten(k, (e * 1.65, 0, 1.55), .95, .6) for e in (1, -1)]; [lampe(k, (e * .72, 0, 1.1)) for e in (1, -1)]; [lt(k, (e * .42, 0, 1.35), e * -.4, c) for e, c in ((1, T), (-1, 0x35557a))]; [hang(k, (e * .62, 1.65, .02), .3, .6) for e in (1, -1)]; [fahne(k, (e * 2.65, 0, 2.1), 2.1) for e in (1, -1)]; k.mark('spots', (0, 0, 2.75), PI)
# ====================================================================== Wohnhäuser (2 × 2)
def fhome_23_0(k):                                                      # a: Lehmhaus mit Kuppel, Krüge, Teppich auf der Leine
    bod(k, 2.85, 2.85, GND); haus(k, (-.15, 0, -.5), 1.35, .72, 1.15, 'kuppel', 0, LEHM, .1, (-.38,)); leine(k, (-1.15, .75), (-.1, .75), .62); [krug(k, (x, 0, z), 1.) for x, z in ((.75, .15), (.92, .3))]; zypresse(k, (1.05, 0, -.75), .85); fahne(k, (1.15, 0, .85), 1.2)
def fhome_23_0_b(k):                                                    # b: zwei Tonnengewölbe über Eck, Lehmofen, Ziege im Hof
    bod(k, 2.85, 2.85, GND); haus(k, (-.45, 0, -.5), 1.0, .62, 1.3, 'tonne', 0, LEHM2); haus(k, (.65, 0, -.7), .85, .58, .9, 'tonne', 0, LEHM); lat(k, [(.26, 0), (.24, .2), (.1, .36), (.09, .4)], [LEHM3, LEHM, LEHM3], 9, (.75, 0, .45), cap=DUNK); k.ball(EMBER, (.75, .1, .68), .06, 0, m='g'); k.mark('smoke', (.75, .5, .45)); nag(k, (-.6, 0, .9), .9, 0xe0d2b8, .55, False, 0x8a7458); feuerstelle(k, (.1, 0, .9)); fahne(k, (-1.2, 0, .4), 1.2)
def fhome_23_0_c(k):                                                    # c: Flachdachhaus mit Schattendach und Kürbisgarten
    bod(k, 2.85, 2.85, GND); haus(k, (.1, 0, -.6), 1.7, .72, 1.0, 'flach', 0, LEHM, -.3, (.35,)); zelt(k, (.45, 0, .25), .85, .55, .66); teppich(k, (.45, 0, .25), .65, .4); beet(k, (-.75, 0, .75), .8, .55, 4, 0, (0xe0862c, 0x7fae4a), LEHM3); [krug(k, (.55 + i * .2, .73, -.75), .7) for i in range(2)]; bx(k, HOLZ, (-.35, .73, -.65), (.5, .02, .4)); fahne(k, (1.2, 0, .8), 1.2)
def fhome_23_1(k):                                                      # a: Hofhaus mit Windturm und blauem Ziegelband
    bod(k, 2.9, 2.9, GND); haus(k, (-.2, 0, -.55), 1.75, .95, 1.2, 'flach', 0, LEHM, 0, (-.55, .55), True); windturm(k, (.45, .9, -.85), 1.0, .36, LEHM, True); garten(k, (.55, 0, .75), .7, .45); mauer(k, (-1.3, 1.25), (-.35, 1.25), .32, .16, False); zypresse(k, (-1.05, 0, .75), .85); leine(k, (-.75, .55), (-.1, .55), .5); fahne(k, (1.2, 0, .05), 1.4)
def fhome_23_1_b(k):                                                    # b: Haus des Webers: zwei Kuppeln, Webstuhl unter dem Sonnensegel
    bod(k, 2.9, 2.9, GND); haus(k, (0, 0, -.65), 2.0, .85, 1.0, 'kuppeln', 0, LEHM, 0, (-.62, .62), False, BLAU)
    with k.at((-.65, 0, .55)): zelt(k, (0, 0, 0), .95, .6, .8); [k.rod(HOLZ, (x, 0, 0), (x, .62, -.08), .025, 4) for x in (-.28, .28)]; [k.rod(HOLZ2, (-.32, y, -.04), (.32, y, -.04), .02, 4) for y in (.12, .58)]; tuch(k, (0, .56, -.05), .5, .42, 0, T, GELB, 5); lt(k, (0, 0, .2), PI, 0x6a4a80)
    [k.rod(c, (.55 + i * .13, .1, .5), (.55 + i * .13, .1, .95), .05, 7, m=mt(c)) for i, c in enumerate((ROT, T, BLAU))]; [korb(k, (x, 0, z), 1., c) for x, z, c in ((.55, 1.15, 0xe6e0d0), (.85, 1.2, T))]; fahne(k, (1.2, 0, .2), 1.4)
def fhome_23_1_c(k):                                                    # c: Karawanenhaus: Bogengang, Kamel, Warenballen
    bod(k, 2.9, 2.9, GND); haus(k, (0, 0, -.7), 2.1, .92, 1.0, 'zinne', 0, LEHM2, -.65, ()); [nische(k, (x, 0, -.18), .3, .5) for x in (-.12, .32, .76)]; kamel(k, (.55, 0, .65), -.9, .95); [ballen(k, (x, 0, z), 1.) for x, z in ((-.65, .5), (-.85, .75), (-.55, .85))]; ballen(k, (-.7, .18, .65), .9); trough(k, (.2, 0, 1.15), 0, .7, HOLZ2); fahne(k, (-1.2, 0, .1), 1.4)
def fhome_23_2(k):                                                      # a: Stadthaus: zwei Geschosse, glasiertes Tor, Dachgarten
    bod(k, 2.95, 2.95, GND); haus(k, (0, 0, -.5), 2.0, 1.55, 1.35, 'zinne', 0, SAND, 0, (), True); bx(k, SAND2, (0, .76, -.5), (2.08, .06, 1.43)); [fenster(k, (x, .95, .19), .18, .28) for x in (-.65, 0, .65)]; [fenster(k, (x, .3, .19), .16, .24) for x in (-.65, .65)]; zelt(k, (-.35, 1.55, -.6), .8, .6, .55); [k.ball(0x7fae4a, (.45 + i * .18, 1.66, -.8), .09, 0) for i in range(3)]; pfl(k, (0, 0, .85), 2.1, .8, SAND, SAND2); [zypresse(k, (e * 1.1, 0, .7), .85) for e in (1, -1)]; lampe(k, (.55, 0, .75), .75); fahne(k, (-.75, 0, 1.15), 1.4)
def fhome_23_2_b(k):                                                    # b: Haus mit blauer Kuppel, Säulenvorhalle und Becken
    bod(k, 2.95, 2.95, GND); terrasse(k, (0, 0, -.5), 2.3, 1.6, .16, SAND, False); haus(k, (0, .16, -.65), 2.0, 1.0, 1.15, 'flach', 0, SAND, 0, (-.68, .68), True); lat(k, [(.46, 1.12), (.45, 1.36)], SAND, 12, (0, 0, -.65)); kuppel(k, (0, 1.38, -.65), .45, .48, SAND, True); [saeule(k, (x, .16, .2), .82, .045) for x in (-.8, -.28, .28, .8)]; bx(k, HOLZ2, (0, .98, .12), (1.9, .06, .42)); bx(k, T, (0, 1.04, .12), (1.94, .05, .46)); garten(k, (0, 0, .92), 1.1, .4); [zypresse(k, (e * 1.15, 0, .75), .8) for e in (1, -1)]; fahne(k, (1.25, 0, .2), 1.4)
def fhome_23_2_c(k):                                                    # c: Kaufmannshof: Torbogen, Seitenflügel, Windturm
    bod(k, 2.95, 2.95, GND); haus(k, (-.5, 0, -.7), 1.35, 1.35, .95, 'zinne', 0, SAND, -.35, (.25,), True); [fenster(k, (-.5 + x, .82, -.215), .15, .24) for x in (-.35, .3)]; haus(k, (.8, 0, -.45), 1.35, .85, .8, 'kuppel', -PI / 2, LEHM, 0, ()); windturm(k, (-.95, 1.3, -.95), .85, .34, SAND, True); iwan(k, (-.55, 0, .75), .85, 1.0, .3); [ballen(k, (x, 0, z), 1.) for x, z in ((.35, .7), (.6, .85))]; krug(k, (.95, 0, .75), 1.2); teppich(k, (.75, 0, 1.15), .6, .35); fahne(k, (1.25, 0, .55), 1.4)
# ====================================================================== Volksbau: Apadana
def uniq_23(k):                                                         # Apadana: Audienzhalle auf Terrasse, Säulenwald mit Stierkapitellen, Ecktürme, Freitreppe, Thron, Stierwächter
    bod(k, 4.45, 4.45, GND, 22); terrasse(k, (0, 0, -.65), 4.0, 2.7, .42); treppe(k, (0, 0, .75), 1.4, 6, .12, .07); [terrasse(k, (e * 1.3, 0, .9), 1.1, .45, .3) for e in (1, -1)]
    with k.at((0, .42, -.65)):
        [turm(k, (e * 1.68, 0, z), .52, 1.95, SAND, True) for e in (1, -1) for z in (-.98,)]; wand(k, (0, 0, -1.05), 2.95, 1.55, .36, SAND, 0, False, False); fries(k, 2.95, .38, 1.35, .14, BLAU, 'v')
        halle(k, (0, 0, -.05), 6, 3, 2.75, 1.45, 1.5, .062); teppich(k, (0, -.055, .1), .7, 1.4); bx(k, SAND2, (0, 0, -.62), (.7, .14, .4)); bx(k, GOLD, (0, .14, -.68), (.3, .2, .26)); bx(k, T, (0, .34, -.66), (.28, .04, .24)); bx(k, GOLD, (0, .34, -.8), (.3, .4, .05)); disc(k, T, (0, .62, -.77), .09, 8)
    for e in (1, -1):                                                   # Stierwächter
        with k.at((e * 1.3, .3, .92), 0, .95): bx(k, SAND2, (0, 0, 0), (.36, .07, .62)); k.blob(SAND, (0, .33, -.05), (.14, .15, .27), 1, .02); [bx(k, SAND, (x, .07, z), (.07, .22, .08)) for x in (-.09, .09) for z in (-.22, .15)]; stierkopf(k, (0, .38, .14), 1.3); [k.add([(s * .12, .36, .05), (s * .16, .72, -.2), (s * .15, .5, -.34), (s * .13, .36, -.2)], [(0, 1, 2, 3), (3, 2, 1, 0)], GELB) for s in (1, -1)]
    [zypresse(k, (e * 2.0, 0, 1.0), 1.) for e in (1, -1)]; [garten(k, (e * 1.35, 0, 1.7), .8, .42) for e in (1, -1)]; [lampe(k, (e * .82, 0, 1.35), .8) for e in (1, -1)]; [lt(k, (e * .35, 0, 1.75), PI, c) for e, c in ((1, T), (-1, 0x35557a))]; [fahne(k, (e * 2.05, 0, .55), 1.9) for e in (1, -1)]; k.mark('spots', (0, 0, 2.05), PI)
# ====================================================================== Höfe (3 × 3)
def puppe(k, p, ry=0):
    with k.at(p, ry): k.rod(HOLZ2, (0, 0, 0), (0, .42, 0), .035, 5); lat(k, [(.08, .3), (.13, .42), (.1, .56), (.05, .6)], [0xd2ae58, 0xc09c48, 0xd2ae58], 7); k.ball(0xd2ae58, (0, .68, 0), .07, 0); geflecht(k, (0, .22, .13), .3, .4)
def geflecht(k, p, w=.34, h=.6, ry=0, rx=0):
    """Weidenschild (Spara) mit Flechtmuster"""
    with k.at(p, ry, 1, rx): bx(k, STRAW2, (0, 0, 0), (w, h, .03)); [bx(k, T if (i + j) % 2 else 0xe8d8a8, (-w / 2 + w * (i + .5) / 3, h * (j + .5) / 5 - .04, .016), (w / 3.4, h / 6.2, .015)) for i in range(3) for j in range(5)]
def n23_barracks_0(k):                                                  # Aufgebot: Lehmkaserne mit Tonnengewölben, Weidenschilde, Sandplatz
    bod(k, 4.45, 4.45, GND); [haus(k, (x, 0, -1.35), 1.15, .75, 1.3, 'tonne', 0, c) for x, c in ((-1.3, LEHM), (0, LEHM2), (1.3, LEHM))]; sand(k, (0, 0, .7), 2.7, 1.6); [geflecht(k, (-1.0 + i * .5, 0, .0), .36, .62, 0, -.12) for i in range(5)]; stand_(k, (1.85, 0, .55), -PI / 2, .9, 'spear', 5, HOLZ2); [puppe(k, (x, 0, .75), r) for x, r in ((-.7, .3), (.7, -.3))]; [lt(k, (x, 0, 1.3), PI) for x in (-.7, .65)]; mauer(k, (-2.05, .3), (-2.05, 1.95), .4, .2, False); [fahne(k, (e * 1.65, 0, 1.8), 1.6) for e in (1, -1)]; k.mark('spots', (0, 0, 1.45), PI)
def n23_barracks_1(k):                                                  # Garnison der Unsterblichen: Hof mit Iwan, Türme, glasierter Fries
    bod(k, 4.45, 4.45, GND); haus(k, (0, 0, -1.45), 3.2, 1.2, 1.05, 'zinne', 0, SAND, 0, (-1.2, -.75, .75, 1.2), True); [turm(k, (e * 1.8, 0, -1.4), .62, 1.8, SAND, True) for e in (1, -1)]; iwan(k, (0, 0, -.85), 1.05, 1.5, .4); sand(k, (0, 0, .75), 2.6, 1.5); [geflecht(k, (e * (.95 + i * .4), 0, -.35), .34, .62, 0, -.12) for e in (1, -1) for i in range(2)]; stand_(k, (-1.75, 0, .55), PI / 2, .9, 'spear', 5, HOLZ2); stand_(k, (1.75, 0, .55), -PI / 2, .9, 'bow', 4, HOLZ2); [lt(k, (x, 0, z), r) for x, z, r in ((-.5, .7, .5), (0, .95, 0), (.5, .7, -.5))]; [lampe(k, (e * .75, 0, -.35), .8) for e in (1, -1)]; [fahne(k, (e * 1.9, 0, 1.75), 1.8) for e in (1, -1)]; k.mark('spots', (0, 0, 1.75), PI)
def n23_range_0(k):                                                     # Bogenplatz: Scheiben vor Lehmwand, Schattendach
    bod(k, 4.45, 4.45, GND); mauer(k, (-2.0, -1.85), (1.0, -1.85), 1.0, .3); [target(k, (x, 0, -1.4), 0, 1.) for x in (-1.5, -.7, .1)]; haus(k, (1.45, 0, -1.05), 1.15, .78, 1.1, 'kuppel', -PI / 2, LEHM); zelt(k, (-1.0, 0, 1.0), 1.5, .8, .9); stand_(k, (-1.0, 0, .85), 0, .9, 'bow', 4, HOLZ2); [lt(k, (x, 0, .45), PI, c) for x, c in ((-.3, T), (.3, 0x35557a))]; [krug(k, (x, 0, z), 1.) for x, z in ((1.3, .35), (1.5, .45))]; zypresse(k, (1.85, 0, 1.4), 1.); fahne(k, (.6, 0, 1.75), 1.5); k.mark('spots', (0, 0, 1.6), PI)
def n23_range_1(k):                                                     # Schule der Bogner: Säulengang, Turm, Scheiben
    bod(k, 4.45, 4.45, GND); mauer(k, (-2.0, -1.9), (2.0, -1.9), 1.0, .3, True, SAND); [target(k, (x, 0, -1.5), 0, 1.05) for x in (-1.5, -.75, 0)]; halle(k, (-.45, 0, .7), 5, 2, 2.5, .6, 1.05, .05); turm(k, (1.6, 0, -.85), .85, 2.0, SAND, True); tuer(k, (1.6, 0, -.36), .3, .56); stand_(k, (-.9, 0, .7), 0, .8, 'bow', 4, HOLZ2); [lt(k, (x, 0, .15), PI, c) for x, c in ((-1.1, T), (-.4, 0x35557a), (.3, T))]; zypresse(k, (1.75, 0, .75), 1.); [fahne(k, (e * 1.95, 0, 1.75), 1.6) for e in (1, -1)]; k.mark('spots', (0, 0, 1.9), PI)
def n23_stable_0(k):                                                    # Gestüt in Lehm: offener Bogenstall, Koppel, Nisäische Pferde
    bod(k, 4.45, 4.45, GND); wand(k, (0, 0, -1.5), 3.4, .95, .95); boxen(k, (0, 0, -.985), 4, 3.0, .68, (0x8a5a34, 0xe8e0d0, 0x3a2a22), HOLZ, SAND, HOLZD); [bx(k, tint(LEHM, 1.06), (0, .95, -1.5 + e * .43), (3.4, .1, .08)) for e in (1, -1)]; bx(k, T, (0, .82, -1.5), (3.44, .06, 1.0)); balken(k, 3.2, .76, -1.04, 9); [rail(k, a, b, HOLZ2, .36) for a, b in (((-2.0, -.75), (-2.0, 1.85)), ((2.0, -.75), (2.0, 1.85)), ((-2.0, 1.85), (-.55, 1.85)), ((.55, 1.85), (2.0, 1.85)))]; [ross(k, (x, 0, z), r, c) for x, z, r, c in ((-1.0, .5, .6, 0xe8e0d0), (.95, .75, -.7, 0x8a5a34), (1.2, -.2, 2.3, 0x3a2a22))]; trough(k, (-.2, 0, -.3), 0, .9, HOLZ2); [hayb(k, (x, 0, 1.3), .2) for x in (-1.6, -1.3)]; lt(k, (.1, 0, 1.0), 1.); [fahne(k, (e * 2.0, 0, 1.85), 1.6) for e in (1, -1)]; k.mark('spots', (0, 0, 2.0), PI)
def n23_stable_1(k):                                                    # Marstall: Hof mit Iwan, Streitwagen, Kamele
    bod(k, 4.45, 4.45, GND)
    with k.at((0, 0, -1.5)): wand(k, (0, 0, 0), 3.6, 1.1, 1.0, SAND, 0, True, False); fries(k, 3.6, 1.0, .92, .12); bx(k, SAND, (0, 1.08, 0), (3.62, .04, 1.02)); zinnen(k, 3.6, 1.0, 1.12)
    [boxen(k, (e * 1.18, 0, -.985), 2, 1.05, .7, (0xe8e0d0, 0x8a5a34), HOLZ, SAND, HOLZD) for e in (1, -1)]; iwan(k, (0, 0, -.95), .95, 1.4, .35); wagen(k, (-1.0, 0, .75), .5); ross(k, (1.2, 0, .45), -.5, 0xe8e0d0); kamel(k, (.95, 0, 1.45), 2.2); trough(k, (0, 0, .2), 0, .8, SAND2); lt(k, (.25, 0, 1.0), -.5); zypresse(k, (-1.9, 0, -.55), .95); [fahne(k, (e * 2.0, 0, 1.75), 1.8) for e in (1, -1)]; k.mark('spots', (0, 0, 1.95), PI)
def wagen(k, p, ry=0, s=1.):
    """Abgestellter Sichelwagen"""
    with k.at(p, ry, s): bx(k, HOLZ2, (0, .24, 0), (.5, .05, .42)); bx(k, T, (0, .29, .2), (.5, .3, .04)); [bx(k, T, (e * .24, .29, .02), (.03, .22, .36)) for e in (1, -1)]; bx(k, GELB, (0, .57, .2), (.52, .03, .05)); [rad(k, (e * .33, .25, -.03), .25, 0, 0, HOLZD, .05, GELB) for e in (1, -1)]; [k.add([(e * .37, .25, -.05), (e * .72, .24, .03), (e * .37, .25, .03)], [(0, 1, 2), (2, 1, 0)], STEEL) for e in (1, -1)]; k.rod(HOLZ, (0, .26, .2), (0, .12, 1.05), .03, 5)
def n23_market_0(k):                                                    # Basar unter Sonnensegeln, Kamel, Ballen
    bod(k, 4.45, 4.45, GND); [bude(k, (x, 0, -1.3), a) for x, a in ((-1.35, 0), (0, 1), (1.35, 2))]; bude(k, (-1.5, 0, .5), 3, PI / 2); kamel(k, (1.2, 0, .55), -.6); [ballen(k, (x, 0, z), 1.) for x, z in ((.45, .35), (.6, .65), (.35, .85))]; teppich(k, (-.3, 0, 1.2), .8, .5); teppich(k, (.65, 0, 1.4), .8, .5, .1, BLAU); [lt(k, (x, 0, z), PI, c) for x, z, c in ((-1.1, -.55, T), (.2, -.5, 0x8a3a5a), (1.4, -.5, T))]; [fahne(k, (e * 2.0, 0, -.45), 1.7) for e in (1, -1)]; k.mark('spots', (0, 0, 1.75), PI)
def n23_market_1(k):                                                    # Überdachter Basar: Kuppelreihe über Bögen, Karawanenhof
    bod(k, 4.45, 4.45, GND); [kuppel(k, (x, 1.06, -1.4), .5, .46, SAND, True) for x in (-1.25, 0, 1.25)]; [nische(k, (x, 0, -.77), .42, .66, 0, SAND2) for x in (-1.5, -.9, .9, 1.5)]; iwan(k, (0, 0, -.8), .95, 1.35, .3)
    with k.at((0, 0, -1.4)): wand(k, (0, 0, 0), 3.7, 1.0, 1.2, SAND, 0, True, False); fries(k, 3.7, 1.2, .82, .12); bx(k, SAND, (0, .99, 0), (3.75, .05, 1.25))
    pfl(k, (0, 0, .55), 3.4, 1.8, SAND, SAND2); [bude(k, (x, 0, .3), a) for x, a in ((-1.45, 2), (1.45, 0))]; garten(k, (0, 0, .55), .7, .5); kamel(k, (-.75, 0, 1.45), .9); [ballen(k, (x, 0, 1.45), 1.) for x in (.6, .9)]; [lt(k, (x, 0, z), r, c) for x, z, r, c in ((.7, .85, 3., T), (-.6, .1, 1., 0x3f6f5a))]; [fahne(k, (e * 2.0, 0, -.55), 1.8) for e in (1, -1)]; k.mark('spots', (0, 0, 1.75), PI)
def feuer(k, p, s=1.):
    """Feueraltar"""
    with k.at(p, 0, s): [bx(k, SAND2, (0, i * .07, 0), (.52 - i * .12, .07, .52 - i * .12)) for i in range(2)]; k.cyl(SAND, (0, .14, 0), .1, .3, 8, .85); [bx(k, SAND2, (0, .44 + i * .06, 0), (.26 + i * .09, .06, .26 + i * .09)) for i in range(2)]; k.ball(EMBER, (0, .62, 0), (.12, .06, .12), 0, .1, m='g'); k.cone(GLOW, (0, .62, 0), .08, .24, 6, m='g'); k.mark('fire', (0, .7, 0))
def n23_temple_0(k):                                                    # Garten der Heiler: Kuppelhaus, Kräuterbeete, Granatapfelbaum, Feueraltar
    bod(k, 4.45, 4.45, GND); haus(k, (.6, 0, -1.25), 1.9, .85, 1.15, 'kuppel', 0, LEHM, 0, (-.6, .6), False, T); heil(k, (.6, .92, -.62), .12); feuer(k, (-1.35, 0, -1.0), 1.1); beet(k, (-1.2, 0, .5), 1.1, .6, 5, 0, (0x8e6bd8, 0x7fae4a, 0xf2b705), SAND2); beet(k, (1.2, 0, .5), 1.1, .6, 5, 0, (0xd34a7a, 0x7fae4a, 0xf2b705), SAND2); garten(k, (0, 0, .55), .6, .9); [zypresse(k, (e * 1.9, 0, 1.5), .95) for e in (1, -1)]; [topf(k, (x, 0, 1.4), .9, BLAU, SAND, 1) for x in (-.7, -.5)]; lt(k, (.6, 0, 1.35), PI, 0xe9dcc0); [fahne(k, (e * 1.95, 0, -.4), 1.5) for e in (1, -1)]; k.mark('spots', (0, 0, 1.9), PI)
def n23_temple_1(k):                                                    # Feuertempel (Tschahar Taq): vier Bögen, blaue Kuppel, Altar in der Mitte
    bod(k, 4.45, 4.45, GND); terrasse(k, (0, 0, -.9), 3.0, 2.3, .26); treppe(k, (0, 0, .28), 1.2, 3, .13, .087)
    with k.at((0, .26, -.9)):
        [bx(k, SAND, (x * .78, 0, z * .72), (.42, 1.3, .42)) for x in (1, -1) for z in (1, -1)]; bx(k, SAND, (0, 1.2, 0), (1.98, .32, 1.86)); fries(k, 1.98, 1.86, 1.34, .13); [bx(k, BLAU if i % 2 else TUERK, (math.cos(a) * .6, .88 + math.sin(a) * .34, e * .94), (.13, .1, .04), (0, 0, a - PI / 2)) for e in (1, -1) for i, a in enumerate((j + .5) / 9 * PI for j in range(9))]; zinnen(k, 1.98, 1.86, 1.52, SAND, .18); lat(k, [(.78, 1.5), (.76, 1.72)], SAND, 12); kuppel(k, (0, 1.75, 0), .76, .8, SAND, True); feuer(k, (0, 0, 0), 1.05)
    [garten(k, (e * 1.4, 0, 1.0), .9, .6) for e in (1, -1)]; heil(k, (0, 1.5, .08), .13); [zypresse(k, (e * 1.9, 0, z), 1.) for e in (1, -1) for z in (-1.7, .1)]; [lampe(k, (e * .75, 0, .75), .8) for e in (1, -1)]; [lt(k, (e * .35, 0, 1.3), PI, 0xf2ead6) for e in (1, -1)]; [fahne(k, (e * 2.0, 0, 1.75), 1.7) for e in (1, -1)]; k.mark('spots', (0, 0, 1.9), PI)
def n23_siege_0(k):                                                     # Werkhof der Belagerer: Säulenhalle aus Holz, Wurfgeschütz, Rammbock, Naphthakrüge
    bod(k, 4.45, 4.45, GND); wand(k, (0, 0, -1.8), 3.6, 1.1, .3); [k.rod(HOLZ2, (x, 0, -.85), (x, 1.05, -.85), .05, 6) for x in (-1.7, -.57, .57, 1.7)]; bx(k, HOLZ, (0, 1.05, -1.35), (3.75, .07, 1.25)); balken(k, 3.6, 1.0, -.8, 10); bx(k, T, (0, 1.12, -.75), (3.75, .07, .05)); brt(k, (-1.1, 0, -1.35), 5, .5, 1.0, 0, CUT, HOLZ); [rad(k, (x, .26, -1.05), .26, PI / 2 + .1, .2, HOLZD) for x in (.55, 1.1)]; onager(k, (-.8, 0, .55), .35, 1.1); [k.rock(SAND3, (x, 0, z), .16, 9) for x, z in ((.75, .4), (1.05, .6), (.85, .78))]; [(topf(k, (x, 0, z), 1.2, DUNK, ROT, 0), k.ball(EMBER, (x, .32, z), .035, 0, m='g')) for x, z in ((1.5, 1.2), (1.72, 1.35), (1.45, 1.5))]; lg(k, (-.2, 0, 1.75), 1.1, .1, .2, HOLZ2); lt(k, (.3, 0, .95), .4); fahne(k, (-1.95, 0, 1.5), 1.6); fahne(k, (1.95, 0, .2), 1.6); k.mark('spots', (.2, 0, 1.1), PI)
# ====================================================================== kleine Bauten
def n23_tower_0(k):                                                     # Wachturm aus Lehmziegeln mit Schattendach
    bod(k, 2.85, 2.85, GND); turm(k, (0, 0, -.15), 1.05, 2.15, LEHM); tuer(k, (0, 0, .43), .28, .52); zelt(k, (0, 2.18, -.15), .75, .7, .72); lt(k, (.1, 2.18, .1), .2); ladder(k, (.95, 0, .35), (.62, 1.95, .05)); [krug(k, (x, 0, z), 1.) for x, z in ((-.9, .55), (-.75, .75))]; fahne(k, (-1.05, 0, .95), 1.4); k.mark('spots', (0, 0, 1.15), PI)
def n23_tower_1(k):                                                     # Königsturm: Sandstein, glasierter Fries, Signalfeuer
    bod(k, 2.85, 2.85, GND); turm(k, (0, 0, -.1), 1.25, 2.6, SAND, True); turm(k, (0, 2.6, -.1), .72, .75, SAND, True); feuer(k, (0, 3.42, -.1), .7); tuer(k, (0, 0, .62), .34, .62, 0, HOLZ2, T, True); [fenster(k, (x, 1.35, .55), .14, .24) for x in (0,)]; hang(k, (0, 2.2, .58), .4, .6); [lampe(k, (e * .5, 0, .95), .7) for e in (1, -1)]; [fahne(k, (e * 1.05, 0, .9), 1.5) for e in (1, -1)]; k.mark('spots', (0, 0, 1.2), PI)
def n23_arms_0(k):                                                      # Schmiede: Gewölbe mit Esse, Schuppenpanzer, Speere
    bod(k, 2.85, 2.85, GND); haus(k, (-.4, 0, -.75), 1.4, .8, .95, 'flach', 0, LEHM2, -.35, (), False, T); nische(k, (.02, 0, -.26), .36, .52)
    with k.at((.8, 0, -.65)): stumpf(k, LEHM3, (0, 0, 0), .62, .66, .34, .36, 1.1); k.cyl(LEHM2, (0, 1.1, 0), .14, .6, 8, .85); qd(k, DUNK, (0, .16, .33), (.3, .32)); k.ball(EMBER, (0, .26, .32), .1, 0, .1, m='g'); k.mark('smoke', (0, 1.85, 0)); k.mark('fire', (0, .35, .36))
    bx(k, BARK, (.15, 0, .45), (.24, .24, .24)); bx(k, IRON, (.15, .24, .45), (.36, .08, .14)); k.cone(IRON, (.33, .28, .45), .045, .14, 5, (0, 0, -PI / 2)); stand_(k, (-.75, 0, .65), .1, .8, 'spear', 5, HOLZ2)
    with k.at((.95, 0, .75)): k.rod(HOLZ2, (0, 0, 0), (0, .5, 0), .03, 4); lat(k, [(.13, .24), (.125, .32), (.12, .4), (.11, .48), (.05, .56)], [BRONZE, GOLD, BRONZE, GOLD], 8); k.ball(BRONZE, (0, .64, 0), .065, 1)
    lt(k, (.15, 0, .12), 0, 0x6a4a30); lat(k, [(.12, 0), (.14, .2)], HOLZ2, 8, (.55, 0, .3), cap=0x3f7f9a); fahne(k, (-1.2, 0, .95), 1.4); k.mark('spots', (0, 0, 1.15), PI)
def n23_know_0(k):                                                      # Haus der Schreiber: blaue Kuppel, Tontafeln, Sternscheibe
    bod(k, 2.85, 2.85, GND); haus(k, (-.15, 0, -.6), 1.9, 1.0, 1.15, 'zinne', 0, SAND, 0, (-.62, .62), True); lat(k, [(.46, .98), (.45, 1.25)], SAND, 12, (-.15, 0, -.6)); kuppel(k, (-.15, 1.28, -.6), .45, .5, SAND, True); [bx(k, HOLZ2, (-.75, .28, .6), (.6, .05, .36))]; [bx(k, HOLZD, (-.75 + x, 0, .6), (.05, .28, .3)) for x in (-.24, .24)]; [bx(k, LEHM, (-.92 + i * .16, .33, .6), (.12, .03, .16), (0, .1 * i, 0)) for i in range(3)]; lt(k, (-.75, 0, .28), 0, 0x35557a)
    with k.at((.8, 0, .6)): lat(k, [(.16, 0), (.08, .1), (.07, .45), (.12, .5)], SAND, 8); k.cyl(BRONZE, (0, .72, 0), .25, .03, 14, 1, (1.1, 0, 0)); rng(k, GOLD, (0, .72, .03), .2, .03, 12); [k.ball(GOLD, (math.cos(a) * .13, .72 + math.sin(a) * .13, .05), .016, 0) for a in (0, 1.2, 2.5, 3.8, 5.)]
    zypresse(k, (1.15, 0, -.75), .85); fahne(k, (1.2, 0, 1.05), 1.4); k.mark('spots', (0, 0, 1.2), PI)
def n23_castle_0(k):                                                    # Satrapenburg: Doppelmauer mit Türmen, Iwan-Tor, Palast mit Kuppel und Windtürmen
    bod(k, 6.0, 6.0, GND, 24); W = 2.6
    for a, b in (((W, -W), (-W, -W)), ((-W, -W), (-W, W)), ((W, W), (W, -W)), ((-W, W), (-.75, W)), ((.75, W), (W, W))): mauer(k, a, b, 1.05, .4, True, SAND)
    [turm(k, (x, 0, z), .85, 1.75, SAND, True) for x in (-W * .97, W * .97) for z in (-W * .97, W * .97)]; [turm(k, (e * .98, 0, W - .02), .58, 1.75, SAND, True) for e in (1, -1)]
    bx(k, SAND, (0, 1.15, W), (1.45, .4, .5)); [arch(k, (0, 1.15, W + e * .26), .56) for e in (1,)]
    with k.at((0, 0, W)): fries(k, 1.42, .52, 1.4, .12); bx(k, SAND, (0, 1.53, 0), (1.46, .03, .56)); zinnen(k, 1.42, .5, 1.56, SAND, .18, 'vh'); fluegel(k, (0, 1.28, .27), .8)
    terrasse(k, (0, 0, -1.0), 3.5, 2.2, .3); treppe(k, (0, 0, .14), 1.1, 4, .12, .075)
    with k.at((0, .3, -1.05)): haus(k, (0, 0, -.2), 2.6, 1.7, 1.4, 'zinne', 0, SAND, 0, (), True); [fenster(k, (x, y, .515), .18, .3) for x in (-.85, .85) for y in (.4, 1.0)]; fenster(k, (0, 1.0, .515), .18, .3); lat(k, [(.62, 1.65), (.6, 1.95)], SAND, 12, (0, 0, -.2)); kuppel(k, (0, 1.98, -.2), .6, .68, SAND, True); [windturm(k, (e * 1.02, 1.6, -.6), 1.05, .36, SAND, True) for e in (1, -1)]
    pfl(k, (0, 0, 1.35), 1.5, 1.8, SAND, SAND2); garten(k, (1.55, 0, 1.1), .7, .9); wagen(k, (-1.5, 0, 1.2), .4); [zypresse(k, (e * 2.05, 0, .1), .95) for e in (1, -1)]; [lt(k, (e * .45, 0, 1.95), 0) for e in (1, -1)]; [hang(k, (e * .98, 1.35, W + .3), .3, .6) for e in (1, -1)]; [fahne(k, (e * 1.0, 0, .75), 1.8) for e in (1, -1)]; k.mark('spots', (0, 0, 2.75), PI)
def arch(k, p, r, n=9):
    """Bogen aus glasierten Ziegeln über einem Durchgang"""
    x, y, z = p; [bx(k, BLAU if i % 2 else TUERK, (x + math.cos(a) * r, y + math.sin(a) * r * .5 - .04, z), (.13, .1, .06), (0, 0, a - PI / 2)) for i, a in enumerate((j + .5) / n * PI for j in range(n))]
def n23_store_0(k):                                                     # Speicher: Reihen von Kornkuppeln, Eishaus (Yachtschal), Vorratskrüge
    bod(k, 4.4, 2.9, GND); haus(k, (-1.15, 0, -.65), 1.7, .75, 1.0, 'kuppeln', 0, LEHM, 0, (-.5, .5), False, T); [lat(k, [(.62 - i * .1, i * .24), (.52 - i * .1, i * .24 + .24)], [LEHM if i % 2 else LEHM2], 12, (.75, 0, -.6)) for i in range(5)]; tuer(k, (.75, 0, -.02), .26, .46); [lat(k, [(.3, 0), (.32, .4), (.2, .72), (.05, .85)], [LEHM, tint(LEHM, 1.06), LEHM], 9, (x, 0, z)) for x, z in ((1.75, -.95), (1.8, -.2))]; [topf(k, (x, 0, z), 1.6, TERRA, SAND, 0) for x, z in ((-.2, .45), (.1, .6), (-.15, .85))]; [sck(k, (x, 0, z), 1.05) for x, z in ((-1.75, .45), (-1.55, .6), (-1.7, .75))]; karre(k, (.95, 0, .75), .2, (0xd9b04a, 0xe3bf5c), HOLZ2); lt(k, (-.7, 0, .6), .3); fahne(k, (2.0, 0, .9), 1.6); k.mark('spots', (0, 0, 1.1), PI)
def n23_wood_0(k):                                                      # Holzplatz: Zedern und Zypressen, Unterstand, Sägebock
    bod(k, 4.4, 2.9, GND); [k.rod(HOLZ2, (-1.1 + x * .8, 0, -.75 + z * .38), (-1.1 + x * .8, .9, -.75 + z * .38), .045, 5) for x in (1, -1) for z in (1, -1)]; bx(k, HOLZ, (-1.1, .9, -.75), (1.85, .06, 1.0)); awn(k, (-1.1, 1.0, -1.25), 1.9, 1.1, .14, 7); brt(k, (-1.3, 0, -.7), 5, .5, 1.0, 0, CUT, HOLZ); stp(k, (1.0, 0, -.8), 3, 4, 1.5, .11, 0, BARK, HOLZ2); [zypresse(k, (x, 0, z), s) for x, z, s in ((1.95, .75, 1.15), (-1.95, .95, 1.), (1.6, 1.1, .85))]
    with k.at((-.35, 0, .65)): [k.beam(HOLZ2, (x + s * .14, 0, 0), (x - s * .12, .48, 0), .05, .05, 0) for x in (-.3, .3) for s in (1, -1)]; lg(k, (0, .32, 0), 1.0, .085, 0, HOLZ)
    axe(k, (.55, .1, .75), .4, .3, .55); lt(k, (-.35, 0, .3), 0); lt(k, (.55, 0, .35), .6, 0x35557a); fahne(k, (.95, 0, 1.1), 1.5); k.mark('spots', (.2, 0, 1.0), PI)
def n23_stone_0(k):                                                     # Steinbruch: Felswand mit halbfertigem Stierkopf, Säulentrommeln, Flaschenzug
    bod(k, 4.4, 2.9, GND); [k.rock(mix(SAND3, SAND2, k.R()), (x, 0, z), (w, h, d), 13) for x, z, w, h, d in ((-1.75, -1.0, .5, .8, .45), (-.95, -1.15, .75, 1.3, .5), (.05, -1.1, .65, 1.0, .5), (.65, -1.1, .4, .65, .4))]; bx(k, SAND, (-.6, 0, -.45), (.62, .5, .5)); stierkopf(k, (-.6, .42, -.45), 2.0); [k.cyl(SAND, (x, y, z), .2, .22, 12, 1., (0, 0, 0)) for x, y, z in ((.35, 0, .55), (.35, .23, .55), (.85, 0, .7))]
    with k.at((1.45, 0, -.55)): [k.beam(HOLZ2, (math.cos(a) * .5, 0, math.sin(a) * .45), (0, 1.55, 0), .07, .07, 0) for a in (.5, 2.6, 4.7)]; k.rod(ROPE, (0, 1.5, 0), (0, .6, 0), .014, 4); bx(k, SAND, (0, .3, 0), (.34, .28, .28)); k.cyl(HOLZ, (0, 1.38, -.05), .07, .1, 8, 1, (PI / 2, 0, 0))
    [bx(k, mix(SAND, SAND3, k.R()), (x, 0, z), (.32, .22, .24), (0, k.R(-.2, .2), 0)) for x, z in ((-1.35, .4), (-1.0, .55), (-1.3, .8))]; lt(k, (-.2, 0, .1), PI, 0x6a4a30); lt(k, (1.3, 0, .35), .5); fahne(k, (2.0, 0, .75), 1.6); k.mark('spots', (.1, 0, 1.05), PI)
def dau(k, p, ry=0, s=1.):
    """Kleine Dau am Kai mit Schrägsegel"""
    with k.at(p, ry, s):
        U = [(-.62, .13, .3), (-.42, .22, .18), (0, .24, .14), (.42, .17, .18), (.72, .03, .38)]; V = []
        for z, w, y in U: V += [(-w, y, z), (w, y, z), (-w * .55, -.12, z * .85), (w * .55, -.12, z * .85)]
        k.add(V, [f for i in range(4) for a in (i * 4,) for f in ((a, a + 2, a + 6, a + 4), (a + 1, a + 5, a + 7, a + 3), (a, a + 4, a + 5, a + 1), (a + 2, a + 3, a + 7, a + 6))] + [(0, 1, 3, 2), (16, 18, 19, 17)], HOLZ2, jit=.05); [k.tube(BLAU, [(e * w, y + .01, z) for z, w, y in U], .022, 4) for e in (1, -1)]; k.rod(HOLZ, (0, .1, .1), (0, .95, .16), .022, 5); k.rod(HOLZ2, (0, .5, .62), (0, 1.15, -.35), .016, 4); k.add([(0, .52, .6), (0, 1.12, -.33), (.16, .34, -.42)], [(0, 1, 2), (2, 1, 0)], T, 't', jit=0); [ballen(k, (x, .14, -.25), .7) for x in (-.06, .08)]
def n23_harbor_0(k):                                                    # Hafen am Golf: Kai, Zollhaus mit Kuppel, Leuchtturm mit Feuer, zwei Dauen
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, GND)
    see(k); bx(k, SAND3, (0, -.45, -.25), (4.35, .65, 1.05)); pfl(k, (0, 0, -.25), 4.25, 1.0, SAND, SAND2, .36, .205); [steg(k, x, .7, .25, 2.7, (HOLZ, HOLZ2), HOLZD) for x in (-1.45, .45)]; stu(k, (1.45, -.45, .55), .5, 5, .1, .13, SAND)
    haus(k, (-1.05, 0, -1.7), 1.9, .95, 1.05, 'kuppeln', 0, SAND, 0, (-.6, .6), True); turm(k, (1.25, 0, -1.75), .8, 1.9, SAND, True); feuer(k, (1.25, 1.95, -1.75), .8); tuer(k, (1.25, 0, -1.3), .28, .52); dau(k, (-.5, -.18, 1.35), .05, 1.2); dau(k, (1.32, -.18, 1.95), -.05, .95); [ballen(k, (x, .2, z), 1.) for x, z in ((-.55, -.35), (-.3, -.45), (-.45, -.15))]; [topf(k, (x, .2, z), 1.2, TERRA, BLAU, 1) for x, z in ((1.6, -.35), (1.8, -.25), (1.7, -.1))]; net(k, (-1.75, .2, -.5), .75, .55, 0, 0xc9b07a, T); [mast(k, (x, .2, .1), 1.6, .62, .42) for x in (-2.0, 2.0)]; lt(k, (.45, .22, .3), 0); k.mark('spots', (-.4, .2, .1), PI)
# ====================================================================== Mauern und Tor
def n23_walls_c(k):                                                     # Pfosten: quadratischer Mauerturm mit blauem Band
    k.ao = .6; k.aos = .55; bx(k, SAND3, (0, 0, 0), (.78, .14, .78)); stumpf(k, SAND, (0, .1, 0), .7, .7, .6, .6, .95); [bx(k, SAND2, (x * .17, .16, e * .325), (.09, .66, .04)) for x in (-1, 1) for e in (1, -1)]; [bx(k, SAND2, (e * .325, .16, x * .17), (.04, .66, .09)) for x in (-1, 1) for e in (1, -1)]; bx(k, BLAU, (0, .88, 0), (.65, .09, .65)); bx(k, T, (0, .97, 0), (.66, .05, .66)); bx(k, SAND, (0, 1.02, 0), (.72, .07, .72)); zinnen(k, .7, .7, 1.09, SAND, .2)
def n23_walls_a(k):                                                     # Mauerstück: Sandstein mit Lisenen, Ziegelband, Stufenzinnen
    k.ao = .6; k.aos = .35; bx(k, SAND3, (.375, 0, 0), (.75, .13, .5)); bx(k, SAND, (.375, .13, 0), (.75, .75, .38)); bx(k, BLAU, (.375, .72, 0), (.75, .08, .4)); bx(k, SAND2, (.375, .86, 0), (.75, .06, .46))
    for e in (1, -1): [bx(k, SAND2, (x, .13, e * .19), (.08, .59, .035)) for x in (.12, .375, .63)]; [disc(k, GELB, (x, .76, .205), .028, 6) for x in (.1, .28, .47, .65)] if e > 0 else None; [bx(k, mix(SAND, SAND3, k.R(.3, .8)), (x, y, e * .185), (.1, .045, .02)) for x, y in ((.25, .3), (.5, .42), (.25, .55), (.5, .2))]
    for x in (.19, .56): bx(k, SAND, (x, .92, .12), (.24, .08, .13)); bx(k, tint(SAND, 1.05), (x, 1.0, .12), (.15, .07, .13)); bx(k, T, (x, 1.07, .12), (.07, .06, .12))
def n23_gates(k):                                                       # Tor der Völker: zwei Sandsteintürme, Bogen in blauen Ziegeln, Flügelscheibe
    bod(k, 4.4, 1.5, GND, 18); k.ao = .9; k.aos = .5
    for s in (1, -1): bx(k, SAND3, (s * 1.95, 0, 0), (.6, .13, .5)); bx(k, SAND, (s * 1.95, .13, 0), (.6, .75, .38)); bx(k, BLAU, (s * 1.95, .72, 0), (.6, .08, .4)); bx(k, SAND2, (s * 1.95, .86, 0), (.6, .06, .46)); turm(k, (s * 1.24, 0, 0), .84, 2.15, SAND, True); [hang(k, (s * 1.24, 1.55, e * .5), .3, .62, 0 if e > 0 else PI) for e in (1, -1)]
    bx(k, SAND, (0, 1.3, 0), (1.72, .5, .8)); arch(k, (0, 1.2, .41), .66)
    with k.at((0, 0, 0), PI): arch(k, (0, 1.2, .41), .66)
    fries(k, 1.7, .8, 1.68, .12, BLAU, 'vh'); bx(k, SAND, (0, 1.81, 0), (1.74, .03, .84)); zinnen(k, 1.7, .8, 1.82, SAND, .19, 'vh'); fluegel(k, (0, 1.56, .43), .75)
    with k.part('door', (0, 0, 0)): [bx(k, mix(HOLZ, HOLZ2, k.R()), (-.66 + i * .19, .04, 0), (.17, 1.2, .08)) for i in range(8)]; [bx(k, BRONZE, (0, y, 0), (1.52, .06, .11)) for y in (.25, .65, 1.05)]; [k.ball(GOLD, (x, y, e * .06), .024, 0) for x in (-.5, -.15, .15, .5) for y in (.28, .68, 1.08) for e in (1, -1)]
# ====================================================================== Verzeichnis
_G = dict(globals())
ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_23|fhome_23_\d(_[bc])?|uniq_23|n23_\w+)$', n)}
