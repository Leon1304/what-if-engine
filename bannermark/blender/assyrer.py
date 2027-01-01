# Volk 35 Assyrer (Herren der Belagerung zwischen Euphrat und Tigris), frei nach der Geschichte: rötliche Lehmziegelbauten mit Pfeilern und Nischen, Flachdächer,
# dreistufige Zinnen, Zikkurats mit farbigen Stufen und Rampen, Rundbogentore mit blau und gelb glasierten Ziegeln (Rosetten, schreitende Löwen), Alabasterreliefs,
# geflügelte Torwächter (Lamassu), Lebensbaum, Dattelpalmen. Keine Kuppeln, keine Säulenhallen.
# Haupthallen, Wohnhäuser (je Stufe drei Fassungen: fhome_35_<stufe>, …_b, …_c), Volksbau Palast mit Löwentor, alle Bauten, Mauern, Tor.
from imm import *
from schlank import kiste
def bx(k, c, p, d, r=(0, 0, 0), m=None, ohne=(0,)): kiste(k, c, p, d, r, m or mt(c), None, ohne if not (r[0] or r[2]) else ())
LEHM, LEHM2, LEHM3 = 0xcf9464, 0xb97c50, 0x8a583a
ALAB, ALAB2, ALAB3 = 0xeee4d2, 0xd3c5ad, 0xa3927a
BLAU, BLAU2, HELLB, GELB, WEIS = 0x23539f, 0x1b3f7c, 0x55a0cc, 0xf0b52e, 0xf6eedc
ROT, SCHW, PECH = 0xa8452c, 0x3b302c, 0x2b2320
HOLZ, HOLZ2, HOLZD = 0xa26c3e, 0x7c4f30, 0x4c3322
DUNK, HAUT, GND = 0x2a1e18, 0xb67c52, 0xb08a5a
# ====================================================================== Grundformen
def lt(k, p, ry=0, c=T, s=1., helm=False):
    """Zierfigur mit gelocktem Bart: Krieger mit Spitzhelm oder Bürger mit Stirnband"""
    with k.at(p, ry, s):
        leute(k, (0, 0, 0), 0, c, HAUT); bx(k, 0x241812, (0, .3, .045), (.07, .085, .045)); k.cyl(GELB if c == T else T, (0, .07, 0), .088, .022, 6, 1., m=mt(GELB if c == T else T))
        if helm: k.cone(BRONZE, (0, .425, 0), .06, .15, 7)
        else: k.cyl(0x241812, (0, .41, -.008), .06, .045, 7, .7); k.cyl(GELB, (0, .405, 0), .061, .014, 7)
def zacke(k, c, s, d, kappe=T):
    """Eine Zinne: drei Stufen, Mitte unten im Ursprung, oberste Stufe farbig glasiert"""
    O = [(-.5, 0), (.5, 0), (.5, .3), (.33, .3), (.33, .58), (-.33, .58), (-.33, .3), (-.5, .3)]; n = 8; V = [(x * s, y * s, e * d / 2) for e in (1, -1) for x, y in O]
    k.add(V, [(0, 1, 2, 7), (6, 3, 4, 5), (n + 7, n + 2, n + 1, n), (n + 5, n + 4, n + 3, n + 6)] + [(i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(1, n)], c); bx(k, kappe or c, (0, s * .58, 0), (s * .33, s * .27, d * 1.02))
def zinnen(k, w, d, y, c=LEHM, s=.24, seiten='vhlr', kappen=(T, WEIS)):
    """Stufenzinnen rund um ein Dach w × d auf Höhe y"""
    t = s * .42
    for q, L, o, r in (('v', w, d / 2, 0), ('h', w, d / 2, PI), ('r', d - t * 2, w / 2, PI / 2), ('l', d - t * 2, w / 2, -PI / 2)):
        if q in seiten:
            n = max(1, round(L / (s * 1.5)))
            with k.at((0, y, 0), r):
                for i in range(n):
                    with k.at((-L / 2 + L * (i + .5) / n, 0, o - t / 2)): zacke(k, c, s, t, kappen[i % len(kappen)])
def rund(k, c, w, h, z=0., n=8, m=None):
    """Rundbogenfläche, Mitte unten im Ursprung, Blick +z"""
    r = w / 2; y0 = max(.02, h - r); P = [(-r, 0), (r, 0)] + [(r * math.cos(i / n * PI), y0 + r * math.sin(i / n * PI)) for i in range(n + 1)]; k.add([(x, y, z) for x, y in P], [tuple(range(len(P)))], c, m or mt(c), jit=0)
def rosette(k, x, y, z, r=.04, c=WEIS): disc(k, c, (x, y, z), r, 7); disc(k, GELB if c != GELB else WEIS, (x, y, z + .004), r * .45, 5)
def loewe(k, p, s=.4, ri=1, c=GELB, ry=0):
    """Schreitender Löwe als glasiertes Relief, Länge s, Blickrichtung ri"""
    O = [(-.46, 0), (-.35, 0), (-.29, .2), (-.2, 0), (-.1, 0), (-.15, .25), (.12, .25), (.12, 0), (.23, 0), (.25, .2), (.35, 0), (.46, 0), (.35, .27), (.4, .3), (.58, .3), (.6, .42), (.47, .58), (.44, .66), (.38, .6), (.28, .58), (.16, .5), (-.3, .46), (-.42, .36)]; M_ = [(.16, .24), (.27, .28), (.3, .4), (.27, .55), (.17, .54), (.08, .44), (.08, .3)]; S_ = [(-.42, .36), (-.38, .42), (-.52, .6), (-.6, .57), (-.51, .52)]
    with k.at(p, ry, s):
        for P, z, f in ((O, .012, c), (S_, .012, c), (M_, .03, 0xb8641e if c == GELB else GELB)): k.add([(x * ri, y, z) for x, y in P], [tuple(range(len(P))) if ri > 0 else tuple(reversed(range(len(P))))], f, mt(f), jit=0)
def glasur(k, w, y, z, h=.16, ry=0, c=BLAU, tier=False, p=(0, 0, 0), farb=T):
    """Glasiertes Ziegelband an einer Wand: Rosetten, bei tier dazwischen schreitende Löwen, Kante in Spielerfarbe"""
    with k.at(p, ry):
        bx(k, c, (0, y, z), (w, h, .03)); [bx(k, q, (0, y + o, z), (w + .015, h * .11, .045)) for q, o in ((GELB, -.01), (farb, h * .95))]
        if tier: n = max(1, round(w / (h * 2.6))); [loewe(k, (-w / 2 + w * (i + .5) / n, y + h * .2, z + .016), h * 1.15, 1 if i < n / 2 else -1) for i in range(n)]; [rosette(k, -w / 2 + w * i / n, y + h * .53, z + .02, h * .2) for i in range(1, n)]
        else: n = max(2, round(w / (h * 1.7))); [rosette(k, -w / 2 + w * (i + .5) / n, y + h * .53, z + .02, h * .27, WEIS if i % 2 else GELB) for i in range(n)]
def ring(k, w, d, y, h=.13, c=BLAU, tier=False, seiten='vhlr'):
    """Ziegelband rund um den Bau"""
    [glasur(k, L + .03, y, o - .005, h, r, c, tier and q == 'v') for q, L, o, r in (('v', w, d / 2, 0), ('h', w, d / 2, PI), ('r', d, w / 2, PI / 2), ('l', d, w / 2, -PI / 2)) if q in seiten]
def pfeiler(k, w, h, o, n, c, ry=0, y=0., t=.055):
    """Senkrechte Wandvorlagen im Wechsel mit Nischen"""
    with k.at((0, y, 0), ry): [bx(k, c, (-w / 2 + w * (i + .5) / n, 0, o), (w / n * .5, h, t * 2)) for i in range(n)]
def ziegel(k, w, h, d, c, n=5): [bx(k, mix(c, LEHM3, k.R(.25, .7)), (k.R(-.42, .42) * w, k.R(.14, .85) * h, d / 2 + .003), (.14, .045, .02)) for _ in range(n)]; [bx(k, mix(c, LEHM3, k.R(.25, .7)), (e * (w / 2 + .003), k.R(.14, .85) * h, k.R(-.4, .4) * d), (.02, .045, .14)) for e in (1, -1) for _ in range(max(1, n // 2))]
def tuer(k, p, w=.32, h=.62, ry=0, glanz=True, c=HOLZ2):
    """Rundbogentür: Alabasterlaibung, blauer Ziegelbogen mit Rosetten, Holzblatt mit Bronzebändern"""
    with k.at(p, ry):
        r = w / 2; y0 = h - r; bx(k, ALAB2, (0, 0, .0), (w + .2, .12, .07)); rund(k, BLAU if glanz else ALAB, w + .22, h + .11, .012); rund(k, GELB if glanz else T, w + .06, h + .03, .018); rund(k, c, w, h, .024); qd(k, tint(c, .55), (0, 0, .028), (.014, h * .95)); [qd(k, BRONZE, (0, h * y, .03), (w * .96, .035)) for y in (.18, .45, .7)]
        if glanz: [disc(k, WEIS, (math.cos(a) * (r + .07), y0 + math.sin(a) * (r + .07), .02), .021, 5) for a in (.35, 1.05, PI / 2, PI - 1.05, PI - .35)]; [disc(k, WEIS, (e * (r + .07), y0 * q, .02), .021, 5) for e in (1, -1) for q in (.4, .8)]
        bx(k, ALAB2, (0, 0, .1), (w + .14, .055, .2))
def fenster(k, p, w=.16, h=.24, ry=0, rahm=ALAB2, licht=True):
    """Rechteckiges Fenster hoch in der Wand mit Tonrost und warmem Licht"""
    with k.at(p, ry): qd(k, rahm, (0, -.03, .01), (w + .08, h + .07)); qd(k, GLOW if licht else DUNK, (0, 0, .015), (w, h), 'g' if licht else 'v'); [qd(k, HOLZD, (x * w, 0, .02), (.02, h)) for x in (-.18, .18)]; bx(k, T, (0, h + .03, .01), (w + .13, .035, .05))
def luke(k, p, ry=0):
    with k.at(p, ry): qd(k, DUNK, (0, 0, .012), (.11, .13)); bx(k, HOLZ, (0, .13, .015), (.19, .03, .05))
def relief(k, p, w, h, ry=0, n=3, art='mann'):
    """Alabasterplatte mit Flachrelief: schreitende Krieger, Löwe oder Lebensbaum"""
    with k.at(p, ry):
        bx(k, ALAB, (0, 0, 0), (w, h, .05)); bx(k, ALAB3, (0, 0, .004), (w + .01, .035, .055)); bx(k, ALAB2, (0, h - .035, .004), (w + .01, .035, .055))
        if art == 'loewe': loewe(k, (0, h * .2, .026), min(w * .8, h * 1.05), 1, ALAB3); return
        if art == 'baum': lbaum(k, (0, .035, .03), h * .85, ALAB3, ALAB3, flach_=True); return
        for i in range(n):
            x = -w / 2 + w * (i + .5) / n; q = h * .8; P = [(-.12, .06), (.1, .06), (.09, .42), (.13, .66), (.05, .7), (.055, .8), (.0, .99), (-.055, .8), (-.05, .7), (-.12, .66), (-.08, .42)]
            k.add([(x + a * q, b * q, .031) for a, b in P], [tuple(range(len(P)))], ALAB3, jit=0); k.add([(x + a * q, b * q, .034) for a, b in ((.15, .06), (.18, .06), (.18, 1.), (.15, 1.))], [(0, 1, 2, 3)], T if i % 2 else ALAB3, 't' if i % 2 else 'v', jit=0)
def lbaum(k, p, h=.8, c=BRONZE, c2=GOLD, flach_=False):
    """Lebensbaum: Standarte mit Palmetten"""
    with k.at(p, 0, h):
        bx(k, c, (-.0, 0, 0), (.05, .8, .02 if flach_ else .05))
        for y, r in ((.32, .17), (.58, .2), (.8, .22)):
            for a in ((-1.25, 1.25) if y < .8 else (-1.2, -.6, 0, .6, 1.2)): x1, y1 = math.sin(a) * r, y + math.cos(a) * r; dx, dy = math.cos(a) * .04, -math.sin(a) * .04; k.add([(0, y, .02), (x1 - dx, y1 - dy, .02), (x1 + dx, y1 + dy, .02)], [(0, 1, 2), (2, 1, 0)] if not flach_ else [(0, 2, 1)], c2, jit=0)
def dattel(k, p, s=1.):
    """Dattelpalme mit reifen Fruchtbüscheln"""
    palm(k, p, s); x, y, z = p
    for i in range(4): a = i * 1.57 + .5; k.ball(0xc8642a if i % 2 else 0xe08a30, (x + math.cos(a) * .15 * s, y + 1.1 * s, z + math.sin(a) * .15 * s), (.06 * s, .11 * s, .06 * s), 0, .12)
def dachrand(k, w, d, h, c):
    """Flachdach: Lehmestrich, Schilfkante, niedrige Brüstung"""
    bx(k, mix(c, 0xffe6c0, .45), (0, h - .02, 0), (w - .02, .03, d - .02)); [bx(k, tint(c, 1.08), (0, h, e * (d / 2 - .035)), (w, .1, .07)) for e in (1, -1)]; [bx(k, tint(c, 1.08), (e * (w / 2 - .035), h, 0), (.07, .1, d - .14)) for e in (1, -1)]
def haus(k, p, w, h, d, ry=0, c=LEHM, tx=0., fen=(), dach='flach', band=T, tier=False, tor=True, n=None, t=None):
    """Lehmziegelbau: Sockel mit Pech, Wandpfeiler, Rundbogentür. dach = flach | zinne | nackt; band = T oder 'ziegel'; fen = x-Lagen der Fenster vorn"""
    with k.at(p, ry):
        stumpf(k, c, (0, 0, 0), w + .06, d + .06, w, d, h); bx(k, SCHW if band == 'ziegel' else LEHM3, (0, 0, 0), (w + .1, .1, d + .1)); ziegel(k, w, h, d, c, max(3, int(w * 2.5))); hb = h - (.3 if band == 'ziegel' else .16)
        m = n or max(2, round(w / .42)); [pfeiler(k, L, hb - .1, o, q, tint(c, 1.09), r, .1) for L, o, q, r in ((d, w / 2, max(2, round(d / .42)), PI / 2), (d, w / 2, max(2, round(d / .42)), -PI / 2), (w, d / 2, m, PI))]
        X = [x for x in (-w / 2 + .07, w / 2 - .07) if abs(x - tx) > .3]; [bx(k, tint(c, 1.09), (x, .1, d / 2), (.14, hb - .1, .11)) for x in X]
        if band == 'ziegel': ring(k, w, d, h - .27, .17, BLAU, tier)
        elif band: bx(k, band, (0, h - .13, 0), (w + .05, .06, d + .05))
        tor and tuer(k, (tx, 0, d / 2 + .045), *(t or (.3, min(.58, h * .68)))); [fenster(k, (x, h * .42, d / 2 + .02), .15, .2) for x in fen]; [luke(k, (x * w, hb * .62, -d / 2 - .06), PI) for x in (-.25, .25)]
        if dach == 'flach': dachrand(k, w, d, h, c)
        elif dach == 'zinne': bx(k, mix(c, 0xffe6c0, .4), (0, h - .02, 0), (w + .06, .05, d + .06)); zinnen(k, w + .04, d + .04, h + .03, c)
def turm(k, p, w, h, d=None, c=LEHM, glanz=True, s=None, luken=True):
    """Rechteckiger Mauerturm mit Pfeilern, vorkragendem Kranz auf Balken und Stufenzinnen"""
    d = d or w
    with k.at(p):
        stumpf(k, c, (0, 0, 0), w * 1.1, d * 1.1, w, d, h); bx(k, SCHW, (0, 0, 0), (w * 1.16, .13, d * 1.16)); [pfeiler(k, L * .94, h - .42, o * 1.02, 3, tint(c, 1.09), r, .1, .05) for L, o, r in ((w, d / 2, 0), (w, d / 2, PI), (d, w / 2, PI / 2), (d, w / 2, -PI / 2))]
        luken and [luke(k, (x * w * .165, h * .6, d * .535), 0) for x in (-1, 1)]; a, b = w * 1.14, d * 1.14; bx(k, tint(c, .9), (0, h - .3, 0), (a - .03, .05, b - .03))
        if glanz: bx(k, c, (0, h - .25, 0), (a - .02, .25, b - .02)); ring(k, a - .03, b - .03, h - .22, .15)
        else: bx(k, tint(c, 1.05), (0, h - .25, 0), (a, .25, b)); bx(k, T, (0, h - .17, 0), (a + .025, .07, b + .025))
        bx(k, mix(c, 0xffe6c0, .4), (0, h, 0), (a + .05, .05, b + .05)); zinnen(k, a, b, h + .05, c, s or min(.26, w * .3))
def mauer(k, a, b, h=.6, d=.24, c=LEHM, z=True):
    """Lehmziegelmauer mit Pfeilern und Stufenzinnen; Schauseite rechts der Laufrichtung a → b"""
    L = math.dist(a, b); r = -math.atan2(b[1] - a[1], b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), r): bx(k, LEHM3, (0, 0, 0), (L + .04, .09, d + .07)); bx(k, c, (0, 0, 0), (L, h, d)); [pfeiler(k, L, h - .1, d / 2, max(1, round(L / .5)), tint(c, 1.09), q, 0, .035) for q in (0, PI)]; bx(k, T, (0, h - .1, 0), (L, .05, d + .03)); bx(k, tint(c, 1.1), (0, h, 0), (L, .04, d + .05)); z and zinnen(k, L, d * .8, h + .04, c, .2, 'v')
def rampe(k, p, w, l, h, ry=0, c=ALAB2, wange=LEHM):
    """Gerade Rampe: steigt von +z nach −z auf Höhe h, mit Wangen"""
    with k.at(p, ry):
        k.add([(-w / 2, 0, l / 2), (w / 2, 0, l / 2), (w / 2, h, -l / 2), (-w / 2, h, -l / 2), (-w / 2, 0, -l / 2), (w / 2, 0, -l / 2)], [(0, 1, 2, 3), (1, 5, 2), (0, 3, 4)], c); m = max(3, round(l / .16)); [bx(k, tint(c, .9), (0, h * (i + .5) / m - .012, l / 2 - l * (i + .5) / m), (w, .02, .03)) for i in range(m)]
        for e in (1, -1): x0, x1 = e * w / 2 - .05, e * w / 2 + .05; k.add([(x, y, z) for x in (x0, x1) for y, z in ((0, l / 2 + .04), (.12, l / 2 + .04), (h + .12, -l / 2), (0, -l / 2))], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2)], wange); 
def terrasse(k, p, w, d, h, c=ALAB, reliefs=True, sockel=ALAB3):
    """Palastterrasse, vorn mit Alabasterplatten verkleidet"""
    with k.at(p):
        bx(k, LEHM2, (0, 0, 0), (w, h, d)); bx(k, sockel, (0, 0, 0), (w + .08, .06, d + .08)); bx(k, ALAB2, (0, h - .045, 0), (w + .08, .05, d + .08))
        for q, L, o in ((0, w, d / 2), (PI / 2, d, w / 2), (-PI / 2, d, w / 2)):
            with k.at((0, 0, 0), q): n = max(1, round(L / .52)); [relief(k, (-L / 2 + L * (i + .5) / n, .06, o), L / n - .03, h - .1, 0, 3, 'loewe' if i % 2 and h > .3 else 'mann') for i in range(n)] if reliefs else pfeiler(k, L, h - .06, o, n * 2, tint(LEHM2, 1.1), 0, 0, .03)
STUFEN = (WEIS, SCHW, ROT, BLAU, HELLB)
def zikkurat(k, p, B=((1.7, .5, WEIS), (1.3, .42, ROT), (.92, .36, BLAU)), schrein=True, ry=0, treppe=True, s=.9):
    """Stufenturm: B = (Breite, Höhe, Farbe) je Stufe, umlaufende Rampe als Band, oben Schrein in Spielerfarbe"""
    with k.at(p, ry):
        y = 0; bx(k, LEHM3, (0, 0, 0), (B[0][0] + .12, .08, B[0][0] + .12))
        for i, (w, h, c) in enumerate(B):
            stumpf(k, c, (0, y, 0), w, w, w * .955, w * .955, h); [pfeiler(k, w * .92, h - .07, w * .478, max(3, round(w / .3)), tint(c, 1.13 if c != SCHW else 1.4), r, y, .035) for r in (0, PI / 2, PI, -PI / 2)]; y += h; bx(k, LEHM, (0, y - .02, 0), (w * .99, .05, w * .99)); y += .03
        if treppe:
            H = 0; z0 = B[0][0] / 2
            for i, (w, h, c) in enumerate(B): l = .42 if i == 0 else (B[i - 1][0] - w) / 2 + .12; n = 5; [bx(k, ALAB if q % 2 else ALAB2, (0, H - .02, w / 2 + l * (n - q) / n / 2 - .02), (.34 - i * .04, (h + .05) * (q + 1) / n, l * (n - q) / n)) for q in range(n)]; H += h + .03
        if schrein: w = B[-1][0] * .56; bx(k, T, (0, y, -.03), (w, w * .8, w)); [glasur(k, w, y + w * .56, w / 2, .1, r, p=(0, 0, -.03)) for r in (0, PI / 2, PI, -PI / 2)]; tuer(k, (0, y, w / 2 - .015), w * .32, w * .5, 0, False); bx(k, ALAB, (0, y + w * .8, -.03), (w + .06, .04, w + .06)); zinnen(k, w, w, y + w * .8 + .04, ALAB, .15, kappen=(GOLD,))
        return y
def torbogen(k, w, h, H, d, c=LEHM, n=8, glanz=True, scheitel=None):
    """Durchgang mit Rundbogen: Breite w, Kämpfer h, Oberkante H, Tiefe d, scheitel = Höhe des Bogens; blaue Ziegel um den Bogen"""
    r = w / 2; f = ((scheitel or min(h + r, H - .08)) - h) / r; A = [(-r * math.cos(i / n * PI), h + r * f * math.sin(i / n * PI)) for i in range(n + 1)]
    for (x0, a), (x1, b) in zip(A, A[1:]): k.add([(x0, a, d / 2), (x1, b, d / 2), (x1, H, d / 2), (x0, H, d / 2)], [(0, 1, 2, 3)], c, mt(c)); k.add([(x0, a, -d / 2), (x1, b, -d / 2), (x1, H, -d / 2), (x0, H, -d / 2)], [(3, 2, 1, 0)], c, mt(c)); k.add([(x0, a, d / 2), (x1, b, d / 2), (x1, b, -d / 2), (x0, a, -d / 2)], [(3, 2, 1, 0)], BLAU2)
    k.add([(-r, H, d / 2), (r, H, d / 2), (r, H, -d / 2), (-r, H, -d / 2)], [(0, 1, 2, 3)], tint(c, 1.1), mt(c))
    if glanz:
        for e in (0, PI):
            with k.at((0, 0, 0), e):
                for q0, q1, z, cc in ((1.0, 1.2, .012, BLAU), (1.0, 1.05, .02, GELB), (1.17, 1.22, .02, T)):
                    for i in range(n): a, b = i / n * PI, (i + 1) / n * PI; P = [(-math.cos(a) * r * q0, h + math.sin(a) * r * f * q0), (-math.cos(b) * r * q0, h + math.sin(b) * r * f * q0), (-math.cos(b) * r * q1, h + math.sin(b) * r * f * q1), (-math.cos(a) * r * q1, h + math.sin(a) * r * f * q1)]; k.add([(x, y, d / 2 + z) for x, y in P], [(0, 1, 2, 3)], cc, mt(cc), jit=0)
                [rosette(k, -math.cos(a) * r * 1.11, h + math.sin(a) * r * f * 1.11, d / 2 + .022, .034) for a in [(i + .5) / 7 * PI for i in range(7)]]
def lamassu(k, p, s=1., ry=0, sockel=True):
    """Geflügelter Torwächter: Stierleib, Flügel in Lagen, bärtiger Kopf mit Hörnerkrone"""
    with k.at(p, ry, s):
        y = 0
        if sockel: bx(k, ALAB3, (0, 0, 0), (.4, .1, .86)); y = .1
        for x in (.095, -.095):
            for z in (.27, -.27): bx(k, ALAB, (x, y, z), (.1, .3, .12)); bx(k, ALAB3, (x, y, z + .012), (.11, .05, .14))
        bx(k, ALAB2, (0, y, 0), (.05, .28, .6)); stumpf(k, ALAB, (0, y + .27, 0), .3, .72, .25, .62, .27, unten=True); bx(k, T, (0, y + .33, .345), (.2, .15, .03)); bx(k, GELB, (0, y + .47, .335), (.22, .03, .04)); k.rod(ALAB2, (0, y + .5, -.34), (0, y + .08, -.42), .025, 4)
        for e in (1, -1):                                               # Flügel: drei Lagen Schwungfedern von der Schulter nach hinten oben
            for i, (l, hh, c) in enumerate(((.62, .52, BLAU), (.5, .4, GELB), (.36, .3, WEIS))):
                x = e * (.15 + i * .014); P = [(x, y + .3, .22), (x, y + .52, .3), (x + e * hh * .32, y + .5 + hh * .75, .1 - l * .5), (x + e * hh * .4, y + .42 + hh, .16 - l), (x + e * hh * .2, y + .42 + hh * .4, .22 - l), (x, y + .34, .16 - l * .7)]; k.add(P, [(0, 1, 2, 3, 4, 5), (5, 4, 3, 2, 1, 0)], c, mt(c), jit=0)
        q = y + .52; k.rod(ALAB, (0, q - .06, .24), (0, q + .1, .3), .085, 6); bx(k, 0xf0d9b8, (0, q + .06, .32), (.16, .17, .14)); [bx(k, SCHW, (e * .037, q + .155, .392), (.028, .02, .01)) for e in (1, -1)]; bx(k, BLAU2, (0, q - .08, .375), (.15, .19, .07)); [bx(k, tint(BLAU2, 1.5), (0, q - .06 + i * .055, .412), (.13, .014, .012)) for i in range(3)]; [bx(k, BLAU2, (e * .095, q - .02, .27), (.05, .22, .12)) for e in (1, -1)]
        k.cyl(ALAB, (0, q + .22, .3), .1, .14, 8, 1.06); k.cyl(GELB, (0, q + .22, .3), .107, .03, 8); k.cyl(T, (0, q + .33, .3), .113, .035, 8, m='t'); [k.tube(GELB, [(e * .1, q + .25, .33), (e * .11, q + .29, .4), (e * .03, q + .32, .415)], [.02, .017, .004], 4) for e in (1, -1)]
def loewenbild(k, p, s=1., ry=0, c=ALAB):
    """Sitzender Steinlöwe"""
    with k.at(p, ry, s): bx(k, ALAB3, (0, 0, 0), (.3, .08, .46)); bx(k, c, (0, .08, -.1), (.22, .2, .24)); stumpf(k, c, (0, .2, -.02), .2, .26, .16, .16, .24); [bx(k, c, (e * .065, .08, .14), (.07, .28, .08)) for e in (1, -1)]; k.ball(0xb8641e, (0, .46, .02), (.13, .14, .11), 0); bx(k, c, (0, .4, .06), (.13, .14, .13)); bx(k, c, (0, .4, .15), (.08, .07, .07)); [bx(k, SCHW, (e * .035, .49, .127), (.02, .02, .008)) for e in (1, -1)]
def stele(k, p, h=.8, ry=0):
    """Siegesstele mit rundem Kopf"""
    with k.at(p, ry, h): bx(k, ALAB3, (0, 0, 0), (.62, .1, .34)); bx(k, ALAB, (0, .1, -.05), (.46, .7, .1)); rund(k, ALAB2, .46, .92, .0); k.add([(math.cos(i / 8 * PI) * .23, .69 + math.sin(i / 8 * PI) * .23, -.1) for i in range(9)], [tuple(reversed(range(9)))], ALAB2); rund(k, ALAB, .38, .84, .004); k.add([(a, b, .01) for a, b in ((-.09, .12), (.09, .12), (.07, .45), (.1, .58), (.03, .62), (0, .78), (-.03, .62), (-.1, .58), (-.07, .45))], [tuple(range(9))], T, 't', jit=0); disc(k, GELB, (.13, .74, .012), .035, 7); disc(k, GELB, (-.13, .74, .012), .035, 7)
def feuer(k, p, s=1.):
    """Bronzebecken auf Dreibein"""
    with k.at(p, 0, s): [k.rod(BRONZE, (math.cos(a) * .15, 0, math.sin(a) * .15), (math.cos(a) * .1, .5, math.sin(a) * .1), .018, 4) for a in (.5, 2.6, 4.7)]; lat(k, [(.06, .44), (.17, .54), (.18, .6)], BRONZE, 8, cap=False); k.ball(EMBER, (0, .58, 0), (.14, .05, .14), 0, .1, m='g'); k.cone(GLOW, (0, .6, 0), .085, .24, 6, m='g'); k.mark('fire', (0, .68, 0))
def segel(k, p, w=1., d=.8, h=.8, ry=0):
    """Fransensegel auf vier Stangen"""
    with k.at(p, ry): [k.rod(HOLZ2, (x * w / 2, 0, z * d / 2), (x * w / 2, h, z * d / 2), .024, 4) for x in (1, -1) for z in (1, -1)]; a, b = w / 2 + .05, d / 2 + .05; k.add([(-a, h, b), (a, h, b), (a, h, -b), (-a, h, -b), (0, h + .12, 0)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (4, 1, 0), (4, 2, 1), (4, 3, 2), (4, 0, 3)], T, 't'); [tuch(k, q, L, .13, r, T, WEIS, max(3, round(L / .13)), 0) for q, L, r in (((0, h, b), 2 * a, 0), ((0, h, -b), 2 * a, PI), ((a, h, 0), 2 * b, PI / 2), ((-a, h, 0), 2 * b, -PI / 2))]
def bude(k, p, art=0, ry=0):
    """Marktstand unter Fransensegel: Stoffe, Datteln, Bronze, Krüge"""
    with k.at(p, ry):
        segel(k, (0, 0, 0), .95, .6, .86); bx(k, LEHM2, (0, 0, .12), (.86, .28, .3)); bx(k, HOLZ, (0, .28, .12), (.92, .04, .36)); tuch(k, (0, .28, .295), .86, .19, 0, T, GELB, 7)
        if art == 0: [k.rod(c, (x, .365, -.02), (x, .365, .27), .045, 7, m=mt(c)) for x, c in ((-.3, ROT), (-.18, T), (-.06, BLAU), (.06, GELB), (.18, T))]; [k.rod(c, (x, .445, -.02), (x, .445, .27), .045, 7, m=mt(c)) for x, c in ((-.24, BLAU), (-.12, WEIS), (0, ROT))]
        elif art == 1: [korb(k, (x, .32, .13), .95, c) for x, c in ((-.3, 0xc8642a), (0, 0x7a3a22), (.3, 0xe0a030))]
        elif art == 2: [lat(k, [(.05, .32), (.09, .4), (.1, .45)], BRONZE, 8, (x, 0, .1), cap=0x7a4a1a) for x in (-.3, -.08)]; [k.cone(BRONZE, (x, .32, .12), .075, .2, 7) for x in (.14, .33)]
        else: [topf(k, (x, .32, .12), .75, TERRA, (BLAU, WEIS)[i % 2], i % 3) for i, x in enumerate((-.3, -.1, .1, .3))]
        lt(k, (.05, 0, -.13), 0, (0x6a4a80, 0x3f6f5a, 0x8a3a3a, 0x35557a)[art], .98)
def ross(k, p, ry=0, c=0x7a4a2c, s=1.): nag(k, p, ry, c, s, True)
def krug(k, p, s=1.): topf(k, p, s, TERRA, WEIS, 1)
def pithos(k, p, s=1.): lat(k, [(.13, 0), (.22, .16), (.23, .3), (.15, .45), (.17, .5)], [TERRA, tint(TERRA, 1.1), T, TERRA], 9, p, 0, 0x2a1d16, s=s)
def fahne(k, p, h=1.6): mast(k, p, h, .6, .42)
def speichenrad(k, p, r=.25, t=.05, ry=0, c=HOLZD):
    """Speichenrad, Achse entlang x"""
    with k.at(p, ry):
        n = 12; q = r * .78; C_ = [(math.cos(i / n * TAU), math.sin(i / n * TAU)) for i in range(n)]
        for e in (1, -1): k.add([(e * t / 2, u * w, v * w) for w in (r, q) for u, v in C_], [(i, (i + 1) % n, n + (i + 1) % n, n + i)[::e] for i in range(n)], c)
        [k.rod(HOLZ, (0, 0, 0), (0, math.cos(a) * r * .86, math.sin(a) * r * .86), .018, 4) for a in [i / 6 * TAU for i in range(6)]]; k.rod(BRONZE, (-t, 0, 0), (t, 0, 0), .045, 6)
        k.add([(x, math.cos(i / n * TAU) * r, math.sin(i / n * TAU) * r) for x in (-t / 2, t / 2) for i in range(n)], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], IRON); k.add([(x, math.cos(i / n * TAU) * q, math.sin(i / n * TAU) * q) for x in (-t / 2, t / 2) for i in range(n)], [(n + i, n + (i + 1) % n, (i + 1) % n, i) for i in range(n)], c)
def wagen(k, p, ry=0, s=1.):
    """Königlicher Streitwagen: Kasten mit Goldrand, Köcher, Fransenschirm"""
    with k.at(p, ry, s): bx(k, HOLZ2, (0, .26, 0), (.5, .05, .46)); bx(k, T, (0, .31, .21), (.5, .32, .04)); [bx(k, T, (e * .24, .31, .02), (.03, .26, .38)) for e in (1, -1)]; bx(k, GELB, (0, .61, .21), (.52, .035, .055)); rosette(k, 0, .47, .235, .08); [speichenrad(k, (e * .34, .27, -.03), .27) for e in (1, -1)]; k.rod(HOLZ, (0, .28, .2), (0, .16, 1.0), .028, 5); k.rod(HOLZ2, (0, .3, -.1), (0, 1.15, -.1), .018, 4); k.cone(T, (0, 1.08, -.1), .36, .16, 8, m='t'); k.cyl(GELB, (0, 1.06, -.1), .362, .03, 8)
def schild(k, p, h=.85, ry=0, rx=-.16):
    """Setzschild aus Rohrgeflecht mit umgebogener Spitze"""
    with k.at(p, ry, 1, rx): bx(k, 0xd2ae5e, (0, 0, 0), (.3, h * .82, .035)); [bx(k, c, (0, h * y, .004), (.31, .05, .04)) for y, c in ((.12, T), (.36, 0x9a7638), (.6, T))]; k.add([(-.15, h * .82, .0175), (.15, h * .82, .0175), (.12, h, -.09), (-.12, h, -.09)], [(0, 1, 2, 3), (3, 2, 1, 0)], 0xb8923e)
def ramme(k, p, ry=0, s=1.):
    """Rammbock unter Fellen auf vier Scheibenrädern, bronzener Keilkopf"""
    with k.at(p, ry, s):
        [rad(k, (e * .36, .2, z), .2, 0, 0, HOLZD, .07, HOLZ) for e in (1, -1) for z in (.34, -.34)]; bx(k, HOLZ2, (0, .2, 0), (.6, .06, 1.05)); [k.rod(HOLZ, (e * .26, .26, z), (e * .26, .74, z), .028, 5) for e in (1, -1) for z in (.44, -.44)]
        for e in (1, -1): k.add([(e * .36, .62, .56), (e * .36, .62, -.56), (0, .98, -.56), (0, .98, .56)], [(0, 1, 2, 3), (3, 2, 1, 0)], T if e > 0 else 0x9a6b44, 't' if e > 0 else 'v'); [bx(k, 0x6a4630, (e * .345, .3 + i * .16, -.02), (.02, .15, 1.0 - i * .05)) for i in range(2)]
        k.rod(HOLZ, (0, .46, -.55), (0, .46, .8), .06, 7); k.cone(BRONZE, (0, .46, .78), .085, .24, 5, (PI / 2, 0, 0)); [k.rod(ROPE, (0, .5, z), (0, .92, z), .012, 3) for z in (.3, -.3)]
def tafeln(k, p, ry=0, n=5):
    """Regal mit Keilschrifttafeln"""
    with k.at(p, ry): bx(k, HOLZ2, (0, 0, -.06), (.8, .62, .04)); [bx(k, HOLZ, (0, y, 0), (.8, .03, .16)) for y in (.05, .3, .56)]; [bx(k, mix(LEHM, ALAB2, k.R()), (-.32 + i * .16, y + .03, 0), (.1, .15, .045), (0, k.R(-.15, .15), 0)) for i in range(n) for y in (.05, .3)]
# ====================================================================== Haupthallen (4 × 4)
def hall_0_35(k):                                                       # Lager: Fürstenhaus mit Wandpfeilern, kleine Zikkurat, Palmenhof, Mauer, Brunnen
    bod(k, 5.85, 5.85, GND); haus(k, (-.55, 0, -1.5), 3.1, 1.1, 1.5, 0, LEHM, 0, (-1.1, 1.1), 'zinne'); haus(k, (-2.0, 0, .3), 1.35, .74, .95, PI / 2, LEHM2, 0, (), 'flach'); haus(k, (-1.2, 1.08, -1.75), 1.0, .5, .8, 0, LEHM2, 0, (), 'flach', T, tor=False)
    zikkurat(k, (1.95, 0, -1.65), ((1.35, .42, WEIS), (.95, .36, ROT)), True); [mauer(k, a, b, .5) for a, b in (((-2.7, 2.6), (-.85, 2.6)), ((.85, 2.6), (2.7, 2.6)))]; [turm(k, (e * .78, 0, 2.58), .42, .82, None, LEHM, False, .16, False) for e in (1, -1)]
    with k.at((1.3, 0, .7)): lat(k, [(.42, 0), (.42, .24), (.32, .24), (.32, .1)], [LEHM3, ALAB2, LEHM2], 10, cap=0x4a9ab8); [k.rod(HOLZ2, (e * .4, 0, 0), (e * .4, .9, 0), .035, 5) for e in (1, -1)]; k.rod(HOLZ, (-.46, .88, 0), (.46, .88, 0), .03, 5); k.rod(ROPE, (0, .88, 0), (0, .4, 0), .01, 3); lat(k, [(.05, .28), (.07, .4)], HOLZ2, 7, cap=DUNK)
    [dattel(k, (x, 0, z), s) for x, z, s in ((2.35, .1, 1.15), (2.3, 1.75, .95), (-2.45, 1.75, 1.05))]; segel(k, (-.95, 0, 1.45), 1.15, .75, .8); [topf(k, (x, 0, z), 1.1, TERRA, BLAU, 1) for x, z in ((-1.2, 1.35), (-.95, 1.3))]; lt(k, (-.65, 0, 1.45), .4, 0x35557a); lt(k, (.75, 0, 1.5), -.9); [lt(k, (e * .45, 0, -.45), 0, T, 1., True) for e in (1, -1)]; feuerstelle(k, (.15, 0, .8)); [fahne(k, (-.55 + e * 1.35, 0, -.45), 1.9) for e in (1, -1)]; k.mark('spots', (0, 0, 2.2), PI)
def hall_1_35(k):                                                       # Dorf: Statthalterpalast auf Alabasterterrasse, Rampe, Rundbogentor zwischen Türmen, Zikkurat dahinter
    bod(k, 5.85, 5.85, GND); terrasse(k, (0, 0, -1.2), 5.0, 2.5, .42); rampe(k, (0, 0, .62), 1.15, 1.2, .42)
    with k.at((0, .42, -1.2)):
        haus(k, (0, 0, .1), 3.9, 1.15, 1.35, 0, LEHM, 0, (-1.55, -1.05, 1.05, 1.55), 'zinne', 'ziegel', True, False); [turm(k, (e * .62, 0, .78), .52, 1.65) for e in (1, -1)]; tuer(k, (0, 0, .82), .46, .86); zikkurat(k, (-1.4, 0, -.62), ((1.15, 1.35, WEIS), (.85, .38, ROT), (.58, .32, BLAU)), True, 0, False)
        bx(k, LEHM2, (1.35, 1.1, -.25), (1.1, .5, .6)); dachrand_(k, (1.35, 1.6, -.25), 1.1, .6, LEHM2); [fenster(k, (1.35 + x, 1.22, .055), .15, .2) for x in (-.3, .3)]
    [loewenbild(k, (e * .85, 0, 1.3), 1.05) for e in (1, -1)]; pfl(k, (0, 0, 1.95), 1.5, 1.5, ALAB2, ALAB3, .32); haus(k, (-2.1, 0, 1.15), 1.3, .78, .95, PI / 2, LEHM2, 0, ()); segel(k, (2.05, 0, 1.05), 1.0, .8, .85); [pithos(k, (x, 0, z), .9) for x, z in ((1.8, .85), (2.3, .9))]; wagen(k, (1.75, 0, 2.05), -.5, .8); [dattel(k, (x, 0, z), s) for x, z, s in ((-1.5, 2.3, 1.), (2.55, .35, 1.05), (-2.55, .3, .95))]; [feuer(k, (e * .85, .42, -.15), .8) for e in (1, -1)]; lt(k, (-.35, 0, 1.75), .3, 0x35557a); [lt(k, (e * .45, .42, -.12), 0, T, 1., True) for e in (1, -1)]; [fahne(k, (e * 2.35, .42, -.1), 1.7) for e in (1, -1)]; k.mark('spots', (0, 0, 2.55), PI)
def dachrand_(k, p, w, d, c):
    with k.at(p): dachrand(k, w, d, 0, c); zinnen(k, w, d, .03, c, .18)
def hall_2_35(k):                                                       # Stadt: Königsstadt in Klein: Torburg mit Lamassu, Palastflügel, vierfarbige Zikkurat mit goldenem Schrein
    bod(k, 5.9, 5.9, GND); terrasse(k, (0, 0, -.95), 5.4, 3.5, .4); rampe(k, (0, 0, 1.32), 1.15, 1.1, .4); pfl(k, (0, 0, 2.3), 2.6, 1.0, ALAB, ALAB2, .34)
    with k.at((0, .4, -.95)):
        zikkurat(k, (0, 0, -.62), ((2.1, .82, WEIS), (1.66, .56, SCHW), (1.26, .5, ROT), (.88, .44, BLAU)), True)
        for e in (1, -1): haus(k, (e * 1.9, 0, -.35), 1.25, 1.2, 2.5, 0, LEHM, 0, (), 'zinne', 'ziegel', False, False); fenster(k, (e * 1.9 - .3, .5, .92), .15, .24); fenster(k, (e * 1.9 + .3, .5, .92), .15, .24); [fenster(k, (e * 2.535, .5, z), .15, .24, e * PI / 2) for z in (-1.1, -.35, .4)]
        for e in (1, -1): turm(k, (e * .98, 0, 1.32), .78, 1.6, .62); mauer(k, *(((-2.6, 1.5), (-1.4, 1.5)) if e < 0 else ((1.4, 1.5), (2.6, 1.5))), .55, .24)
        with k.at((0, 0, 1.32)): torbogen(k, 1.14, .62, 1.42, .5); glasur(k, 1.14, 1.24, .25, .15, 0, BLAU, True); bx(k, LEHM, (0, 1.42, 0), (1.18, .04, .56)); zinnen(k, 1.14, .5, 1.46, LEHM, .22, 'vh')
        [lamassu(k, (e * .52, 0, 1.52), .82, e * -.12, True) for e in (1, -1)]
    [loewenbild(k, (e * .9, 0, 2.05), 1.05) for e in (1, -1)]; [dattel(k, (e * x, 0, z), s) for e in (1, -1) for x, z, s in ((2.45, 1.75, 1.05), (1.6, 2.35, .9))]; [feuer(k, (e * 1.35, 0, 1.45), .95) for e in (1, -1)]; [hang(k, (e * .98, .4 + 1.12, .73), .34, .66) for e in (1, -1)]; stele(k, (-2.15, 0, 2.3), .75, .3); wagen(k, (2.15, 0, 2.3), -.35, .72); [lt(k, (e * .35, 0, 2.35), e * -.4, c) for e, c in ((1, T), (-1, 0x35557a))]; [fahne(k, (e * 2.62, .4, .65), 1.9) for e in (1, -1)]; k.mark('spots', (0, 0, 2.75), PI)
# ====================================================================== Wohnhäuser (2 × 2)
def ofen(k, p, s=1.):
    with k.at(p, 0, s): lat(k, [(.24, 0), (.24, .18), (.15, .36), (.1, .4)], [LEHM3, LEHM, LEHM2], 9, cap=DUNK); k.ball(EMBER, (0, .09, .2), .07, 0, m='g'); k.mark('smoke', (0, .45, 0))
def fhome_35_0(k):                                                      # a: Lehmziegelhaus mit Dachterrasse, Leiter, Backofen
    bod(k, 2.85, 2.85, GND); haus(k, (-.2, 0, -.5), 1.6, .76, 1.15, 0, LEHM, .15, (-.45,)); ladder(k, (.85, 0, .1), (.55, .85, -.15)); ofen(k, (.85, 0, .75)); [krug(k, (-.75 + i * .2, .78, -.7), .75) for i in range(2)]; bx(k, STRAW, (.2, .78, -.6), (.55, .02, .4)); [krug(k, (x, 0, z), 1.) for x, z in ((-1.1, .35), (-.95, .5))]; dattel(k, (-1.05, 0, .95), .75); fahne(k, (1.2, 0, -.2), 1.2)
def fhome_35_0_b(k):                                                    # b: zwei Hütten über Eck um einen Hof mit Schilfdach, Ziege
    bod(k, 2.85, 2.85, GND); haus(k, (-.55, 0, -.6), 1.15, .7, .95, 0, LEHM2, 0, ()); haus(k, (.65, 0, -.55), 1.05, .58, .75, -PI / 2, LEHM, 0, ()); [k.rod(HOLZ2, (x, 0, z), (x, .6, z), .025, 4) for x in (-1.05, -.15) for z in (.15, .7)]; bx(k, STRAW, (-.6, .6, .4), (1.05, .05, .7)); [bx(k, STRAW2, (-.6, .65, .15 + i * .24), (1.07, .015, .04)) for i in range(3)]; feuerstelle(k, (.6, 0, .75)); nag(k, (-.55, 0, .95), 1.1, 0xe0d2b8, .55, False, 0x8a7458); korb(k, (-.95, 0, .5), 1.1, 0xc8642a); fahne(k, (1.2, 0, .85), 1.2)
def fhome_35_0_c(k):                                                    # c: Gärtnerhaus: Palme, Beete am Kanal
    bod(k, 2.85, 2.85, GND); haus(k, (.25, 0, -.65), 1.5, .74, .95, 0, LEHM, -.25, (.4,)); beet(k, (-.6, 0, .75), 1.0, .5, 4, 0, (0x7fae4a, 0xc8642a), LEHM3); wasser(k, (.2, 0, .32), 2.2, .16, rand=LEHM2); dattel(k, (-.95, 0, -.6), .95); dattel(k, (1.05, 0, .95), .7); [krug(k, (.6 + i * .19, .76, -.8), .75) for i in range(2)]; fahne(k, (.35, 0, 1.05), 1.2)
def fhome_35_1(k):                                                      # a: Hofhaus mit Obergeschoss, Webstuhl auf dem Dach
    bod(k, 2.9, 2.9, GND); haus(k, (0, 0, -.5), 2.1, .92, 1.3, 0, LEHM, .35, (-.35, .85)); haus(k, (-.5, .9, -.65), 1.05, .62, .95, 0, LEHM2, 0, (-.0,), 'zinne', T, tor=False); segel(k, (.6, .92, -.5), .75, .8, .55); [krug(k, (x, .92, -.75), .8) for x in (.4, .6)]; mauer(k, (-1.3, 1.2), (-.3, 1.2), .34, .16, LEHM2, False); topf(k, (-1.0, 0, .75), 1.5, TERRA, BLAU, 0); topf(k, (-.7, 0, .8), 1.2, TERRA, WEIS, 1); dattel(k, (1.1, 0, .85), .8); fahne(k, (-1.2, 0, .3), 1.4)
def fhome_35_1_b(k):                                                    # b: Haus des Webers: Tuchleinen, Färberkübel
    bod(k, 2.9, 2.9, GND); haus(k, (-.15, 0, -.65), 1.9, .95, 1.05, 0, LEHM2, -.4, (.15, .6), 'zinne', T); [k.rod(HOLZ2, (x, 0, .55), (x, .82, .55), .025, 4) for x in (-1.15, -.05, 1.05)]; k.rod(HOLZ, (-1.2, .8, .55), (1.1, .8, .55), .017, 4); [tuch(k, (x, .79, .53), .42, .6, 0, c, c2, 5) for x, c, c2 in ((-.85, T, WEIS), (-.35, BLAU, GELB), (.25, ROT, WEIS), (.75, T, GELB))]; [lat(k, [(.13, 0), (.16, .2)], TERRA, 8, (x, 0, 1.0), cap=c, m='v') for x, c in ((-.5, BLAU), (-.1, 0xb03a2a), (.3, GELB))]; lt(k, (.65, 0, .95), -.6, 0x6a4a80); fahne(k, (1.2, 0, -.1), 1.4)
def fhome_35_1_c(k):                                                    # c: Bäckerhof: zwei Bauten, Getreidekrüge, Esel
    bod(k, 2.9, 2.9, GND); haus(k, (-.55, 0, -.55), 1.45, 1.05, 1.2, 0, LEHM, 0, (-.45, .45), 'zinne', T); haus(k, (.8, 0, -.55), 1.1, .72, .85, -PI / 2, LEHM2, 0, ()); ofen(k, (.85, 0, .6), 1.15); [pithos(k, (x, 0, z), .85) for x, z in ((-1.1, .45), (-.72, .4))]; [sck(k, (x, 0, z), 1.) for x, z in ((-.2, .4), (-.05, .55))]; nag(k, (-.45, 0, 1.0), 1.7, 0x9a8f84, .72, False, 0x5a5048); fahne(k, (1.2, 0, 1.05), 1.4)
def fhome_35_2(k):                                                      # a: Stadthaus: zwei Geschosse, Glasurfries, Löwentür
    bod(k, 2.95, 2.95, GND); haus(k, (0, 0, -.5), 2.1, 1.05, 1.4, 0, LEHM, 0, (-.72, .72), 'nackt', 'ziegel', True, True, None, (.36, .66)); haus(k, (0, 1.04, -.6), 1.7, .75, 1.05, 0, tint(LEHM, 1.08), 0, (-.55, 0, .55), 'zinne', T, tor=False); bx(k, ALAB2, (0, 1.03, -.5), (2.2, .05, 1.5)); [zacke_an(k, (x, 1.08, .22), 0, .2) for x in (-.9, -.6, -.3, 0, .3, .6, .9)]; [loewenbild(k, (e * .5, 0, .5), .75) for e in (1, -1)]; pfl(k, (0, 0, .85), 1.5, .8, ALAB, ALAB2); [dattel(k, (e * 1.12, 0, .75), .8) for e in (1, -1)]; fahne(k, (-.75, 0, 1.15), 1.4)
def zacke_an(k, p, ry=0, s=.22, c=LEHM, kap=T):
    with k.at(p, ry): zacke(k, c, s, s * .42, kap)
def fhome_35_2_b(k):                                                    # b: Terrassenhaus mit hängendem Garten
    bod(k, 2.95, 2.95, GND); B = ((2.3, 1.75, .62, 0.), (1.75, 1.2, .6, -.22), (1.15, .7, .58, -.42)); y = 0
    for i, (w, d, h, z) in enumerate(B): haus(k, (0, y, -.4 + z), w, h, d, 0, (LEHM, LEHM2, tint(LEHM, 1.08))[i], 0, (() if i == 0 else (-.5, .5) if i == 1 else (0,)), 'zinne' if i == 2 else 'flach', 'ziegel' if i == 2 else T, tor=i == 0, t=(.32, .5)); y += h
    for y, z, w in ((.6, .33, 2.0), (1.2, -.12, 1.5)): [k.ball(k.pick((0x6fa044, 0x86b454, 0x5d8f3c)), (x + k.R(-.04, .04), y + .14, z), (.13, .1, .1), 0, .15) for x in [-w / 2 + w * (i + .5) / 10 for i in range(10)]]; [k.add([(x - .08, y + .1, z + .12), (x + .08, y + .1, z + .12), (x + .02, y - .16, z + .13)], [(0, 2, 1)], 0x6fa044) for x in (-w * .38, w * .4)]
    wasser(k, (0, 0, .98), 1.1, .34, rand=ALAB2); dattel(k, (-1.1, 0, .8), .75); [topf(k, (x, 0, .75), 1.1, TERRA, BLAU, 1) for x in (.85, 1.05)]; fahne(k, (1.2, 0, 1.0), 1.4)
def fhome_35_2_c(k):                                                    # c: Haus des Beamten: Torturm, Hof, Alabasterplatten
    bod(k, 2.95, 2.95, GND); haus(k, (-.35, 0, -.7), 1.95, 1.2, 1.0, 0, LEHM, .3, (-.55,), 'zinne', 'ziegel'); haus(k, (.95, 0, -.2), 1.5, .8, .75, -PI / 2, LEHM2, 0, ()); turm(k, (-1.0, 0, .15), .62, 1.75, None, LEHM); [relief(k, (x, .1, -.17), .34, .5, 0, 2, 'loewe') for x in (-.35,)]; stele(k, (.0, 0, .85), .62); wasser(k, (.75, 0, .95), .7, .35, rand=ALAB2); [pithos(k, (x, 0, .75), .75) for x in (-.65, -.4)]; fahne(k, (-1.15, 0, .85), 1.4)
# ====================================================================== Volksbau: Palast mit Löwentor
def uniq_35(k):                                                         # Löwentor mit Lamassu und schreitenden Löwen, Prozessionsweg, Palastterrasse mit Thronbau
    bod(k, 4.45, 4.45, GND, 22); terrasse(k, (0, 0, -1.15), 4.1, 1.95, .5); pfl(k, (0, 0, 1.7), 1.15, .95, ALAB, ALAB2, .3); rampe(k, (0, 0, .1), .95, .62, .5)
    with k.at((0, .5, -1.25)):                                          # Thronbau
        haus(k, (0, 0, -.1), 3.4, 1.25, 1.25, 0, LEHM, 0, (-1.35, 1.35), 'zinne', 'ziegel', True, False); haus(k, (0, 1.24, -.25), 1.7, .72, .8, 0, tint(LEHM, 1.07), 0, (-.55, 0, .55), 'zinne', T, tor=False); tuer(k, (0, 0, .58), .5, .82); [relief(k, (e * x, .1, .55), .42, .62, 0, 2, a) for e in (1, -1) for x, a in ((.55, 'mann'), (1.0, 'baum'))]; [turm(k, (e * 1.75, 0, -.05), .56, 1.75) for e in (1, -1)]
        [lbaum(k, (e * .46, 0, .82), .75) for e in (1, -1)]
    with k.at((0, 0, .95)):                                             # Löwentor
        for e in (1, -1):
            turm(k, (e * 1.14, 0, 0), 1.02, 2.15, .74, LEHM, True, .27, False)
            with k.at((e * 1.14, 0, .4)): bx(k, BLAU, (0, .42, 0), (.98, .98, .06)); [bx(k, q, (0, y, .004), (1.0, .035, .065)) for y, q in ((.42, GELB), (.9, T), (1.37, GELB))]; [loewe(k, (0, y, .036), .68, -e) for y in (.48, .95)]; [rosette(k, x, y, .036, .04) for x in (-.4, .4) for y in (.84, 1.31)]
            mauer(k, *(((-2.15, 0), (-1.65, 0)) if e < 0 else ((1.65, 0), (2.15, 0))), .85, .3)
        torbogen(k, 1.26, .72, 1.72, .56, BLAU2); glasur(k, 1.26, 1.5, .28, .2, 0, BLAU, True); glasur(k, 1.26, 1.5, .28, .2, PI, BLAU); bx(k, LEHM, (0, 1.72, 0), (1.3, .05, .62)); zinnen(k, 1.26, .56, 1.77, LEHM, .25, 'vh', (T, GOLD)); [lamassu(k, (e * .56, 0, .42), 1.12, e * -.1) for e in (1, -1)]
    [dattel(k, (e * 1.95, 0, 1.85), .95) for e in (1, -1)]; [feuer(k, (e * 1.4, 0, 1.75), .85) for e in (1, -1)]; [lt(k, (e * .85, 0, 1.95), 0, T, 1.05, True) for e in (1, -1)]; [fahne(k, (e * 1.95, .5, -.4), 1.6) for e in (1, -1)]; k.mark('spots', (0, 0, 2.05), PI)
# ====================================================================== Höfe (3 × 3)
def puppe(k, p, ry=0):
    with k.at(p, ry): k.rod(HOLZ2, (0, 0, 0), (0, .42, 0), .035, 5); lat(k, [(.08, .3), (.13, .42), (.1, .56), (.05, .6)], [0xd2ae58, 0xc09c48, 0xd2ae58], 7); k.ball(0xd2ae58, (0, .68, 0), .07, 0); k.cone(BRONZE, (0, .7, 0), .075, .17, 7); k.cyl(T, (0, .4, .1), .13, .025, 10, 1., (PI / 2, 0, 0), m='t')
def n35_barracks_0(k):                                                  # Aufgebot: Langhaus mit Pfeilern, Setzschilde, Sandplatz
    bod(k, 4.45, 4.45, GND); haus(k, (-.3, 0, -1.45), 3.3, .95, 1.15, 0, LEHM, 0, (-1.2, -.7, .7, 1.2), 'flach'); haus(k, (1.55, 0, -.95), 1.3, .7, .9, -PI / 2, LEHM2, 0, ()); sand(k, (-.1, 0, .75), 2.7, 1.6); [schild(k, (x, 0, -.5), .8) for x in (-1.55, -1.15, -.75, .15, .55)]; stand_(k, (-1.85, 0, .7), PI / 2, .9, 'spear', 5, HOLZ2); [puppe(k, (x, 0, .7), r) for x, r in ((-.7, .3), (.6, -.3))]; [lt(k, (x, 0, 1.3), PI, T, 1., True) for x in (-.7, .6)]; dattel(k, (1.85, 0, 1.55), .85); [fahne(k, (e * 1.7, 0, 1.85 if e < 0 else .3), 1.6) for e in (1, -1)]; k.mark('spots', (0, 0, 1.55), PI)
def n35_barracks_1(k):                                                  # Garnison des Königs: Torbau mit Türmen, Glasurfries, Reliefs, Übungshof
    bod(k, 4.45, 4.45, GND); haus(k, (0, 0, -1.45), 3.7, 1.2, 1.1, 0, LEHM, 0, (-1.4, 1.4), 'zinne', 'ziegel', True, False); [turm(k, (e * .72, 0, -.95), .62, 1.85) for e in (1, -1)]; tuer(k, (0, 0, -.86), .5, .85); [haus(k, (e * 1.75, 0, -.15), 1.3, .8, .7, -e * PI / 2, LEHM2, 0, (), 'zinne') for e in (1, -1)]; [relief(k, (e * 1.2, .1, -.86), .3, .55, 0, 2) for e in (1, -1)]; sand(k, (0, 0, .85), 2.5, 1.6); [schild(k, (e * (.75 + i * .4), 0, .0), .82) for e in (1, -1) for i in range(1)]; stand_(k, (-1.55, 0, 1.25), PI / 2, .9, 'spear', 5, HOLZ2); stand_(k, (1.55, 0, 1.25), -PI / 2, .9, 'bow', 4, HOLZ2); [lt(k, (x, 0, z), r, T, 1., True) for x, z, r in ((-.5, .75, .5), (0, 1.0, 0), (.5, .75, -.5))]; [feuer(k, (e * .72, 0, -.4), .8) for e in (1, -1)]; [fahne(k, (e * 1.95, 0, 1.9), 1.8) for e in (1, -1)]; k.mark('spots', (0, 0, 1.85), PI)
def n35_range_0(k):                                                     # Bogenplatz: Scheiben vor der Ziegelmauer, Pfeilmacher unter dem Segel
    bod(k, 4.45, 4.45, GND); mauer(k, (-2.0, -1.85), (.95, -1.85), .95, .28); [target(k, (x, 0, -1.4), 0, 1.) for x in (-1.5, -.7, .1)]; haus(k, (1.45, 0, -1.1), 1.35, .82, 1.0, -PI / 2, LEHM, 0, ()); segel(k, (-1.05, 0, 1.0), 1.5, .8, .88); stand_(k, (-1.05, 0, .85), 0, .9, 'bow', 4, HOLZ2); [schild(k, (x, 0, .15), .85, PI, .12) for x in (-.5, .3)]; [lt(k, (x, 0, .5), PI, c, 1., True) for x, c in ((-.5, T), (.3, 0x35557a))]; [krug(k, (x, 0, z), 1.) for x, z in ((1.1, .35), (1.3, .45))]; dattel(k, (1.8, 0, 1.4), .95); fahne(k, (.7, 0, 1.75), 1.5); k.mark('spots', (0, 0, 1.6), PI)
def n35_range_1(k):                                                     # Schule der Bogner: Turm mit Glasurkranz, Pfeilerhalle, Löwenjagd-Reliefs
    bod(k, 4.45, 4.45, GND); mauer(k, (-2.05, -1.9), (.95, -1.9), 1.0, .28); [relief(k, (x, .1, -1.73), .5, .6, 0, 3, a) for x, a in ((-1.1, 'loewe'), (-.3, 'loewe'))]; [target(k, (x, 0, -1.4), 0, 1.05) for x in (-1.6, -.7, .15)]; turm(k, (1.5, 0, -1.3), 1.0, 2.1); tuer(k, (1.5, 0, -.72), .34, .62); haus(k, (-1.5, 0, .65), 1.7, .85, .85, PI / 2, LEHM2, 0, (-.55, .55), 'zinne'); haus(k, (1.6, 0, .45), 1.2, .8, .8, -PI / 2, LEHM2, 0, (), 'zinne'); stand_(k, (-.6, 0, 1.4), .3, .8, 'bow', 4, HOLZ2); [lt(k, (x, 0, .1), PI, c, 1., True) for x, c in ((-.75, T), (0, 0x35557a), (.7, T))]; [fahne(k, (e * 1.95, 0, 1.8), 1.6) for e in (1, -1)]; k.mark('spots', (0, 0, 1.9), PI)
def n35_stable_0(k):                                                    # Gestüt: offener Ziegelstall, Koppel, Streitwagen
    bod(k, 4.45, 4.45, GND); haus(k, (0, 0, -1.5), 3.5, .98, 1.0, 0, LEHM, 0, (), 'flach', T, tor=False); boxen(k, (0, 0, -.965), 4, 3.05, .68, (0x7a4a2c, 0xe8e0d0, 0x3a2a22), HOLZ, ALAB2, HOLZD); [rail(k, a, b, HOLZ2, .36) for a, b in (((-2.0, -.75), (-2.0, 1.85)), ((2.0, -.75), (2.0, 1.85)), ((-2.0, 1.85), (-.55, 1.85)), ((.55, 1.85), (2.0, 1.85)))]; [ross(k, (x, 0, z), r, c) for x, z, r, c in ((-1.1, .35, .6, 0xe8e0d0), (1.3, -.1, 2.3, 0x3a2a22))]; wagen(k, (1.05, 0, .95), -.5, .85); trough(k, (-.2, 0, -.3), 0, .9, LEHM2); [hayb(k, (x, 0, 1.35), .2) for x in (-1.6, -1.3)]; lt(k, (-.1, 0, 1.0), 1.); [fahne(k, (e * 2.0, 0, 1.85), 1.6) for e in (1, -1)]; k.mark('spots', (0, 0, 2.0), PI)
def n35_stable_1(k):                                                    # Marstall der Wagenkämpfer: Torturm, zwei Flügel, Wagen und Rosse
    bod(k, 4.45, 4.45, GND); haus(k, (0, 0, -1.5), 3.8, 1.12, 1.05, 0, LEHM, 0, (), 'zinne', 'ziegel', True, False); [boxen(k, (e * 1.2, 0, -.945), 2, 1.1, .66, (0xe8e0d0, 0x7a4a2c), HOLZ, ALAB2, HOLZD) for e in (1, -1)]; turm(k, (0, 0, -1.15), .95, 1.85, .8); tuer(k, (0, 0, -.68), .42, .78); [haus(k, (e * 1.8, 0, .1), 1.35, .75, .65, -e * PI / 2, LEHM2, 0, (), 'flach') for e in (1, -1)]; wagen(k, (-.65, 0, .75), .4, .95); ross(k, (.8, 0, .35), -.5, 0xe8e0d0); ross(k, (.65, 0, 1.4), 2.2, 0x7a4a2c); trough(k, (0, 0, -.15), 0, .8, ALAB2); lt(k, (.1, 0, 1.15), -.5); dattel(k, (-1.75, 0, 1.45), .85); [fahne(k, (e * 2.0, 0, 1.9), 1.8) for e in (1, -1)]; k.mark('spots', (0, 0, 1.95), PI)
def n35_market_0(k):                                                    # Markt am Kanal: Fransensegel, Esel, Krüge
    bod(k, 4.45, 4.45, GND); [bude(k, (x, 0, -1.35), a) for x, a in ((-1.35, 0), (0, 1), (1.35, 2))]; bude(k, (-1.5, 0, .4), 3, PI / 2); nag(k, (1.2, 0, .45), -.6, 0x9a8f84, .85, True, 0x5a5048); [ballen(k, (x, 0, z), 1.) for x, z in ((.45, .3), (.6, .6), (.35, .8))]; [pithos(k, (x, 0, z), .9) for x, z in ((1.7, 1.15), (1.35, 1.35))]; stele(k, (-.35, 0, .45), .7); dattel(k, (-1.75, 0, 1.6), .85); [lt(k, (x, 0, z), PI, c) for x, z, c in ((-1.1, -.6, T), (.2, -.55, 0x8a3a5a), (1.4, -.55, T))]; [fahne(k, (e * 2.0, 0, -.5), 1.7) for e in (1, -1)]; k.mark('spots', (0, 0, 1.75), PI)
def n35_market_1(k):                                                    # Handelshof (Karum): Hallen im Hufeisen, Torbogen, Waage
    bod(k, 4.45, 4.45, GND); haus(k, (0, 0, -1.5), 3.8, 1.15, 1.05, 0, LEHM, 0, (-1.45, -1.0, 1.0, 1.45), 'zinne', 'ziegel', True, True, None, (.5, .74)); [haus(k, (e * 1.75, 0, -.0), 1.8, .8, .75, -e * PI / 2, LEHM2, 0, (), 'zinne', tor=False) for e in (1, -1)]
    for e in (1, -1):
        for z in (-.4, .35):
            with k.at((e * 1.35, 0, z), -e * PI / 2): rund(k, GELB, .5, .6, .03); rund(k, DUNK, .42, .55, .036); bx(k, HOLZ, (0, 0, .16), (.5, .26, .2)); korb(k, (-.1, .26, .16), .8, 0xc8642a); topf(k, (.12, .26, .16), .8, BLAU, WEIS, 1)
    pfl(k, (0, 0, .5), 2.2, 2.0, ALAB, ALAB2)
    with k.at((0, .06, .3)): bx(k, ALAB2, (0, 0, 0), (.6, .12, .4)); k.rod(BRONZE, (0, .12, 0), (0, .95, 0), .03, 6); k.rod(BRONZE, (-.42, .9, 0), (.42, .9, 0), .022, 5); [(k.rod(ROPE, (e * .4, .9, 0), (e * .4, .5, 0), .008, 3), lat(k, [(.05, .44), (.14, .5)], BRONZE, 8, (e * .4, 0, 0), cap=GOLD)) for e in (1, -1)]; k.ball(T, (0, .98, 0), .055, 0, m='t')
    [ballen(k, (x, 0, z), 1.) for x, z in ((.9, 1.35), (1.15, 1.2), (1.0, 1.6))]; nag(k, (-.95, 0, 1.45), .9, 0xc49a64, .95, True, 0x8a6238, 'camel'); [lt(k, (x, 0, z), r, c) for x, z, r, c in ((.55, .85, 3., T), (-.55, .75, 1., 0x3f6f5a))]; [fahne(k, (e * 2.0, 0, 1.75), 1.8) for e in (1, -1)]; k.mark('spots', (0, 0, 1.85), PI)
def n35_temple_0(k):                                                    # Haus der Heiler: Breitraumtempel mit kleiner Zikkurat, Kräuterbeete, Quellbecken
    bod(k, 4.45, 4.45, GND); haus(k, (.75, 0, -1.3), 2.2, .95, 1.15, 0, LEHM, 0, (-.75, .75), 'zinne'); heil(k, (.75, .82, -.64), .12); zikkurat(k, (-1.25, 0, -1.2), ((1.3, .45, WEIS), (.9, .38, HELLB)), True); beet(k, (-1.25, 0, .7), 1.1, .6, 5, 0, (0x8e6bd8, 0x7fae4a, 0xf2b705), ALAB2); beet(k, (1.25, 0, .7), 1.1, .6, 5, 0, (0xd34a7a, 0x7fae4a, 0xf2b705), ALAB2); wasser(k, (0, 0, .7), .65, .95, rand=ALAB2); [dattel(k, (e * 1.85, 0, 1.6), .85) for e in (1, -1)]; lt(k, (.6, 0, 1.45), PI, 0xf2ead6); feuer(k, (.0, 0, -.35), .8); [fahne(k, (e * 2.0, 0, -.3), 1.5) for e in (1, -1)]; k.mark('spots', (0, 0, 1.9), PI)
def n35_temple_1(k):                                                    # Hochtempel: dreifarbige Zikkurat mit blauem Schrein, Torwächter, Lebensbäume
    bod(k, 4.45, 4.45, GND); zikkurat(k, (0, 0, -.95), ((2.5, .62, WEIS), (1.95, .52, ROT), (1.4, .46, BLAU)), True); heil(k, (0, 1.42, .32), .15); [turm(k, (e * 1.72, 0, -1.65), .58, 1.35) for e in (1, -1)]; [lamassu(k, (e * .55, 0, .95), .85) for e in (1, -1)]; [lbaum(k, (e * .5, .65, .12), .6) for e in (1, -1)]; pfl(k, (0, 0, 1.35), 1.2, 1.4, ALAB, ALAB2); [beet(k, (e * 1.5, 0, .75), .95, .55, 5, 0, (0x8e6bd8, 0x7fae4a, 0xf2b705), ALAB2) for e in (1, -1)]; [wasser(k, (e * 1.45, 0, 1.5), .85, .4, rand=ALAB2) for e in (1, -1)]; [lt(k, (e * .3, 0, 1.5), PI, 0xf2ead6) for e in (1, -1)]; [feuer(k, (e * .95, .65, .05), .7) for e in (1, -1)]; [dattel(k, (e * 1.95, 0, .05), .9) for e in (1, -1)]; [fahne(k, (e * 2.0, 0, 1.85), 1.7) for e in (1, -1)]; k.mark('spots', (0, 0, 1.95), PI)
def n35_siege_0(k):                                                     # Belagerungshof: Halle, Rammbock, halbfertiger Belagerungsturm, Leitern, Felle
    bod(k, 4.45, 4.45, GND); haus(k, (-.55, 0, -1.6), 2.9, 1.15, .95, 0, LEHM, 0, (), 'zinne', T, tor=False)
    for x in (-1.35, .15):
        with k.at((x, 0, -1.06)): rund(k, GELB, 1.0, .88, .03); rund(k, DUNK, .88, .82, .036)
    ramme(k, (-1.05, 0, .25), .3, 1.15)
    with k.at((1.4, 0, -.85), -.15):                                    # Turmgerippe
        [rad(k, (e * .42, .2, z), .2, 0, 0, HOLZD, .07, HOLZ) for e in (1, -1) for z in (.34, -.34)]; bx(k, HOLZ2, (0, .2, 0), (.76, .07, 1.0)); [k.beam(HOLZ, (x * .32, .27, z * .4), (x * .28, 1.75, z * .32), .06, .06, 0) for x in (1, -1) for z in (1, -1)]; [bx(k, HOLZ2, (0, y, 0), (.68, .05, .82)) for y in (.85, 1.35)]; [k.rod(HOLZ2, (e * .33, .3, -.38), (e * .33, .85, .38), .025, 4) for e in (1, -1)]; [bx(k, c, (0, .3 + i * .14, .43), (.68, .13, .03)) for i, c in enumerate((0x9a6b44, T, 0x7a5236, 0x9a6b44))]
    ladder(k, (.45, 0, -.5), (.2, 1.2, -1.0)); [k.beam(HOLZ, (-.1 + i * .14, .06, .75), (-.0 + i * .14, .06, 1.85), .09, .09, 0) for i in range(4)]; bx(k, HOLZ2, (1.5, 0, 1.15), (.8, .3, .4)); tuch(k, (1.5, .3, 1.33), .7, .22, 0, 0x9a6b44, 0x7a5236, 4); k.cone(BRONZE, (1.35, .3, 1.1), .09, .24, 5); feuerstelle(k, (.75, 0, .5)); [schild(k, (-1.95, 0, z), .8, PI / 2) for z in (-.55, -.15)]; lt(k, (.45, 0, 1.0), -.5); lt(k, (1.0, 0, 1.45), 1.2, 0x6a4a30); [fahne(k, (e * 1.95, 0, 1.75), 1.6) for e in (1, -1)]; k.mark('spots', (.1, 0, 1.75), PI)
# ====================================================================== kleine Bauten
def n35_tower_0(k):                                                     # Wachturm aus Lehmziegeln mit Leiter
    bod(k, 2.85, 2.85, GND); turm(k, (0, 0, -.15), 1.0, 2.05, None, LEHM, False); tuer(k, (0, 0, .44), .28, .52, 0, False); segel(k, (0, 2.1, -.15), .7, .7, .62); lt(k, (.1, 2.1, .1), .2, T, 1., True); ladder(k, (.98, 0, .4), (.62, 1.85, .05)); [krug(k, (x, 0, z), 1.) for x, z in ((-.95, .55), (-.8, .75))]; schild(k, (.75, 0, .75), .75); fahne(k, (-1.05, 0, 1.0), 1.4); k.mark('spots', (0, 0, 1.15), PI)
def n35_tower_1(k):                                                     # Königsturm: drei Absätze, Glasurfries mit Löwen, Signalfeuer
    bod(k, 2.85, 2.85, GND); turm(k, (0, 0, -.15), 1.3, 1.9); turm(k, (0, 1.95, -.15), .82, .95); feuer(k, (0, 2.95, -.15), .8); tuer(k, (0, 0, .62), .36, .66)
    with k.at((0, 0, .595)): bx(k, BLAU, (0, .95, 0), (1.2, .4, .05)); [bx(k, q, (0, y, .004), (1.22, .03, .055)) for y, q in ((.94, GELB), (1.34, T))]; [loewe(k, (e * .3, 1.02, .03), .5, -e) for e in (1, -1)]
    [loewenbild(k, (e * .5, 0, .95), .8) for e in (1, -1)]; [fahne(k, (e * 1.1, 0, .85), 1.5) for e in (1, -1)]; dattel(k, (-1.1, 0, -.9), .8); k.mark('spots', (0, 0, 1.25), PI)
def n35_arms_0(k):                                                      # Schmiede: Eisen und Bronze, Esse, Spitzhelme, Schuppenpanzer
    bod(k, 2.85, 2.85, GND); haus(k, (-.4, 0, -.75), 1.55, .9, 1.0, 0, LEHM2, -.4, (), 'zinne'); 
    with k.at((.05, 0, -.23)): rund(k, GELB, .5, .6, .03); rund(k, DUNK, .42, .55, .036)
    with k.at((.88, 0, -.65)): stumpf(k, LEHM3, (0, 0, 0), .66, .66, .4, .4, 1.0); stumpf(k, LEHM, (0, 1.0, 0), .34, .34, .26, .26, .7); bx(k, T, (0, 1.55, 0), (.33, .06, .33)); rund(k, DUNK, .32, .36, .335); k.ball(EMBER, (0, .14, .33), .1, 0, .1, m='g'); k.mark('smoke', (0, 1.8, 0)); k.mark('fire', (0, .3, .38))
    bx(k, BARK, (.2, 0, .45), (.24, .24, .24)); bx(k, IRON, (.2, .24, .45), (.36, .08, .14)); k.cone(IRON, (.38, .28, .45), .045, .14, 5, (0, 0, -PI / 2)); stand_(k, (-.8, 0, .55), .1, .8, 'spear', 5, HOLZ2); bx(k, HOLZ, (-.55, 0, 1.0), (.7, .24, .26)); [k.cone(c, (-.78 + i * .22, .24, 1.0), .075, .22, 7) for i, c in enumerate((BRONZE, IRON, BRONZE))]
    with k.at((.95, 0, .7)): k.rod(HOLZ2, (0, 0, 0), (0, .5, 0), .03, 4); lat(k, [(.14, .2), (.135, .28), (.13, .36), (.12, .44), (.05, .54)], [BRONZE, IRON, BRONZE, T], 8); k.cone(BRONZE, (0, .56, 0), .07, .2, 7)
    lt(k, (.2, 0, .12), 0, 0x6a4a30); fahne(k, (-1.2, 0, .2), 1.4); k.mark('spots', (0, 0, 1.2), PI)
def n35_know_0(k):                                                      # Tafelhaus: Bibliothek der Keilschrift, Schreiber, Sternwarte auf dem Dach
    bod(k, 2.85, 2.85, GND); haus(k, (-.1, 0, -.65), 2.0, 1.05, 1.15, 0, LEHM, 0, (-.65, .65), 'zinne', 'ziegel'); zikkurat(k, (-.1, 1.05, -.7), ((.85, .26, WEIS), (.6, .24, ROT)), False, 0, False)
    with k.at((-.1, 1.6, -.7)): k.rod(BRONZE, (0, 0, 0), (0, .3, 0), .025, 5); [rng(k, GOLD, (0, .5, 0), .2, .03, 12) for _ in (0,)]; k.ball(T, (0, .5, 0), .07, 0, m='t')
    with k.at((-.1, 1.6, -.7), PI): rng(k, GOLD, (0, .5, 0), .2, .03, 12)
    tafeln(k, (.95, 0, .35), -.5); bx(k, HOLZ2, (-.75, .26, .65), (.6, .05, .36)); [bx(k, HOLZD, (-.75 + x, 0, .65), (.05, .27, .3)) for x in (-.24, .24)]; [bx(k, ALAB2, (-.92 + i * .16, .31, .65), (.11, .03, .15), (0, .1 * i, 0)) for i in range(3)]; lt(k, (-.75, 0, .32), 0, 0x35557a); stele(k, (.35, 0, .95), .55); dattel(k, (-1.15, 0, .15), .7); fahne(k, (1.2, 0, 1.0), 1.4); k.mark('spots', (0, 0, 1.2), PI)
def n35_castle_0(k):                                                    # Zitadelle: Doppelmauer mit Türmen, Löwentor mit Lamassu, Palastburg auf Terrasse
    bod(k, 6.0, 6.0, GND, 24); W = 2.6
    for a, b in (((W, -W), (-W, -W)), ((-W, -W), (-W, W)), ((W, W), (W, -W)), ((-W, W), (-1.35, W)), ((1.35, W), (W, W))): mauer(k, a, b, 1.05, .4)
    [turm(k, (x, 0, z), .82, 1.75, None, LEHM, True, .3) for x in (-W * .97, W * .97) for z in (-W * .97, W * .97)]; [turm(k, (x, 0, z), .55, 1.45, None, LEHM, False, .18) for x, z in ((-W, 0), (W, 0), (0, -W))]
    with k.at((0, 0, W - .05)): [turm(k, (e * 1.05, 0, 0), .72, 2.0, .7) for e in (1, -1)]; torbogen(k, 1.32, .72, 1.6, .5); glasur(k, 1.32, 1.4, .25, .17, 0, BLAU, True); bx(k, LEHM, (0, 1.6, 0), (1.36, .05, .56)); zinnen(k, 1.32, .5, 1.65, LEHM, .22, 'vh'); [lamassu(k, (e * .56, 0, .16), .8, 0, True) for e in (1, -1)]
    terrasse(k, (0, 0, -.95), 3.5, 2.2, .45); rampe(k, (0, 0, .5), 1.0, .72, .45)
    with k.at((0, .45, -1.0)): haus(k, (0, 0, -.1), 2.9, 1.3, 1.6, 0, LEHM, 0, (-1.1, -.65, .65, 1.1), 'zinne', 'ziegel', True, True, None, (.44, .76)); turm(k, (0, 1.3, -.25), 1.15, 1.25, .95); fenster(k, (0, 1.75, .3), .18, .28); fahne(k, (0, 2.6, -.25), 1.0)
    pfl(k, (0, 0, 1.55), 1.3, 1.6, ALAB, ALAB2); [schild(k, (-1.95, 0, .4 + i * .4), .85, PI / 2) for i in range(3)]; wagen(k, (1.65, 0, 1.25), -.4, .95); [dattel(k, (e * 2.0, 0, .0), .9) for e in (1, -1)]; [lt(k, (e * .5, 0, 1.75), 0, T, 1., True) for e in (1, -1)]; [hang(k, (e * 1.05, 1.62, W + .37), .3, .7) for e in (1, -1)]; k.mark('spots', (0, 0, 2.8), PI)
def n35_store_0(k):                                                     # Kornspeicher: gestufter Ziegelspeicher mit Schüttluken, Vorratskrüge, Karren
    bod(k, 4.4, 2.9, GND); haus(k, (-.75, 0, -.7), 2.4, .85, 1.2, 0, LEHM, 0, (), 'nackt', T); bx(k, tint(LEHM, 1.1), (-.75, .84, -.7), (2.46, .05, 1.26)); haus(k, (-.75, .88, -.78), 1.8, .5, .85, 0, LEHM2, 0, (), 'zinne', T, tor=False); [bx(k, DUNK, (-.75 + x, 1.0, -.345), (.22, .22, .03)) for x in (-.55, 0, .55)]; [k.ball(0xe0b84a, (-.75 + x, 1.0, -.33), (.09, .05, .05), 0) for x in (-.55, .55)]; ladder(k, (.75, 0, .15), (.48, .95, -.35)); haus(k, (1.45, 0, -.75), 1.1, .95, 1.0, 0, LEHM2, 0, ()); [pithos(k, (x, 0, z), 1.05) for x, z in ((-1.85, .3), (-1.4, .4), (-1.75, .75))]; [sck(k, (x, 0, z), 1.05) for x, z in ((.05, .55), (.25, .7), (.0, .85))]; karre(k, (1.05, 0, .75), .2, (0xd9b04a, 0xe3bf5c), HOLZ2); lt(k, (-.6, 0, .75), .3); fahne(k, (2.0, 0, .9), 1.6); k.mark('spots', (0, 0, 1.15), PI)
def n35_wood_0(k):                                                      # Holzplatz: Zedernstämme aus dem Gebirge, Schilfdach, Sägebock
    bod(k, 4.4, 2.9, GND); haus(k, (-1.75, 0, -.8), .8, .85, .9, 0, LEHM, 0, ()); [k.rod(HOLZ2, (x, 0, z), (x, .9, z), .045, 5) for x in (-1.15, .35) for z in (-1.15, -.35)]; bx(k, STRAW, (-.4, .9, -.75), (1.75, .06, 1.05)); [bx(k, STRAW2, (-.4, .96, -1.15 + i * .27), (1.77, .015, .05)) for i in range(4)]; [tuch(k, (-.4, .93, -.225), 1.7, .13, 0, T, WEIS, 9)]; brt(k, (-.4, 0, -.75), 5, .5, 1.1, 0, CUT, HOLZ); stp(k, (1.35, 0, -.75), 3, 4, 1.4, .115, 0, 0x8a4f34, HOLZ2); dattel(k, (1.95, 0, .75), 1.); dattel(k, (-1.95, 0, .85), .85)
    with k.at((-.45, 0, .65)): [k.beam(HOLZ2, (x + s * .14, 0, 0), (x - s * .12, .48, 0), .05, .05, 0) for x in (-.3, .3) for s in (1, -1)]; lg(k, (0, .32, 0), 1.0, .085, 0, 0x8a4f34)
    axe(k, (.5, .1, .8), .4, .3, .55); lt(k, (-.45, 0, .3), 0); lt(k, (.55, 0, .35), .6, 0x35557a); fahne(k, (1.1, 0, 1.1), 1.5); k.mark('spots', (.2, 0, 1.05), PI)
def n35_stone_0(k):                                                     # Alabasterbruch: Felswand, Lamassu im Rohblock auf dem Schlitten, Rollen, Seile
    bod(k, 4.4, 2.9, GND); [k.rock(mix(ALAB3, ALAB2, k.R(.2, .9)), (x, 0, z), (w, h, d), 13) for x, z, w, h, d in ((-1.8, -1.0, .45, .8, .42), (-1.05, -1.15, .7, 1.35, .48), (-.1, -1.12, .65, 1.05, .48), (.6, -1.12, .4, .7, .4))]
    with k.at((-.35, 0, -.05), PI / 2): [bx(k, HOLZ2, (e * .2, .1, 0), (.09, .09, 1.35)) for e in (1, -1)]; [k.rod(HOLZ, (-.4, .05, z), (.4, .05, z), .05, 6) for z in (-.5, -.15, .2, .55)]; lamassu(k, (0, .19, .08), 1.05, 0, True); [k.rod(ROPE, (e * .2, .15, .68), (e * .32, .1, 1.35), .014, 4) for e in (1, -1)]
    with k.at((1.5, 0, -.6)): [k.beam(HOLZ2, (math.cos(a) * .5, 0, math.sin(a) * .45), (0, 1.55, 0), .07, .07, 0) for a in (.5, 2.6, 4.7)]; k.rod(ROPE, (0, 1.5, 0), (0, .6, 0), .014, 4); bx(k, ALAB, (0, .3, 0), (.36, .3, .28))
    [bx(k, mix(ALAB, ALAB2, k.R()), (x, 0, z), (.34, .22, .24), (0, k.R(-.2, .2), 0)) for x, z in ((-1.55, .65), (-1.15, .75), (1.5, .55), (1.55, .9))]; relief(k, (.55, 0, .75), .55, .5, -.1, 2, 'loewe'); lt(k, (1.05, 0, .12), PI / 2, 0x6a4a30); lt(k, (1.05, 0, -.2), PI / 2); lt(k, (-.2, 0, .8), PI, 0x35557a); fahne(k, (2.0, 0, .75), 1.6); k.mark('spots', (0, 0, 1.2), PI)
def rundboot(k, p, s=1.):
    """Guffa: rundes Flechtboot, mit Pech gedichtet"""
    with k.at(p, 0, s): lat(k, [(.22, -.12), (.4, .02), (.42, .18), (.36, .2), (.34, .06)], [PECH, 0x9a7440, 0xc9a45c, 0x7a5a30], 11, cap=0x6a4a2a); [ballen(k, (x, .06, z), .85) for x, z in ((-.1, .08), (.13, -.06))]; k.rod(HOLZ, (.25, .1, .2), (.5, .5, .45), .018, 4)
def kahn(k, p, ry=0, s=1.):
    """Tigriskahn mit Pferdekopf-Steven und Rahsegel"""
    with k.at(p, ry, s):
        U = [(-.7, .05, .36), (-.42, .2, .18), (0, .24, .14), (.42, .18, .18), (.72, .04, .38)]; V = []
        for z, w, y in U: V += [(-w, y, z), (w, y, z), (-w * .55, -.12, z * .85), (w * .55, -.12, z * .85)]
        k.add(V, [f for i in range(4) for a in (i * 4,) for f in ((a, a + 2, a + 6, a + 4), (a + 1, a + 5, a + 7, a + 3), (a, a + 4, a + 5, a + 1), (a + 2, a + 3, a + 7, a + 6))] + [(0, 1, 3, 2), (16, 18, 19, 17)], HOLZ2, jit=.05); [k.tube(BLAU, [(e * w, y + .01, z) for z, w, y in U], .022, 4) for e in (1, -1)]
        k.rod(HOLZ, (0, .3, .7), (0, .62, .8), .04, 5); bx(k, HOLZ, (0, .58, .86), (.07, .09, .2)); k.rod(HOLZ, (0, .1, .05), (0, 1.05, .05), .022, 5); k.rod(HOLZ2, (-.4, .98, .06), (.4, .98, .06), .016, 4); k.add([(-.38, .97, .07), (.38, .97, .07), (.34, .42, .16), (-.34, .42, .16)], [(3, 2, 1, 0), (0, 1, 2, 3)], T, 't', jit=0); k.add([(-.37, .75, .125), (.37, .75, .125), (.36, .66, .14), (-.36, .66, .14)], [(3, 2, 1, 0)], WEIS, jit=0); [ballen(k, (x, .14, -.3), .7) for x in (-.06, .08)]
def n35_harbor_0(k):                                                    # Flusshafen: Ziegelkai, Speicher, Turm mit Feuer, Rundboote und Kahn
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, GND)
    see(k); bx(k, LEHM2, (0, -.45, -.25), (4.35, .65, 1.05)); bx(k, PECH, (0, -.45, -.25), (4.38, .45, 1.08)); pfl(k, (0, 0, -.25), 4.25, 1.0, ALAB2, ALAB3, .36, .205); [steg(k, x, .7, .25, 2.7, (HOLZ, HOLZ2), HOLZD) for x in (-1.45, .45)]; stu(k, (1.45, -.45, .27), .5, 5, .1, .13, ALAB2)
    haus(k, (-1.0, 0, -1.75), 2.1, 1.05, 1.05, 0, LEHM, 0, (-.7, .7), 'zinne', 'ziegel'); turm(k, (1.25, 0, -1.8), .85, 1.9); tuer(k, (1.25, 0, -1.31), .28, .52); feuer(k, (1.25, 1.95, -1.8), .8); kahn(k, (-.5, -.18, 1.35), .05, 1.2); rundboot(k, (1.35, -.14, 1.35), 1.05); rundboot(k, (1.5, -.14, 2.35), .85); [ballen(k, (x, .2, z), 1.) for x, z in ((-.55, -.35), (-.3, -.45), (-.45, -.15))]; [pithos(k, (x, .2, z), .8) for x, z in ((1.6, -.4), (1.88, -.3))]; net(k, (-1.75, .2, -.5), .75, .55, 0, 0xc9b07a, T); [mast(k, (x, .2, .1), 1.6, .62, .42) for x in (-2.0, 2.0)]; lt(k, (.45, .22, .3), 0); k.mark('spots', (-.4, .2, .1), PI)
# ====================================================================== Mauern und Tor
def n35_walls_c(k):                                                     # Pfosten: Lehmziegelturm mit blauem Band
    k.ao = .6; k.aos = .55; bx(k, SCHW, (0, 0, 0), (.78, .14, .78)); stumpf(k, LEHM, (0, .1, 0), .7, .7, .64, .64, .9); [pfeiler(k, .62, .72, .335, 2, tint(LEHM, 1.09), r, .12, .035) for r in (0, PI / 2, PI, -PI / 2)]; [glasur(k, .68, .84, .325, .13, r) for r in (0, PI / 2, PI, -PI / 2)]; bx(k, tint(LEHM, 1.08), (0, .99, 0), (.76, .06, .76)); zinnen(k, .74, .74, 1.05, LEHM, .23)
def n35_walls_a(k):                                                     # Mauerstück: Ziegel, Pfeiler, Glasurband, Stufenzinnen
    k.ao = .6; k.aos = .35; bx(k, SCHW, (.375, 0, 0), (.75, .13, .5)); bx(k, LEHM, (.375, .13, 0), (.75, .75, .38)); bx(k, tint(LEHM, 1.1), (.375, .86, 0), (.75, .06, .46))
    for e in (1, -1): [bx(k, tint(LEHM, 1.09), (x, .13, e * .19), (.13, .57, .05)) for x in (.19, .56)]; bx(k, BLAU, (.375, .72, e * .19), (.75, .12, .035)); [bx(k, GELB, (.375, y, e * .19), (.75, .014, .045)) for y in (.71, .835)]; [bx(k, WEIS, (x, .755, e * .2), (.05, .05, .03)) for x in (.1, .28, .47, .65)]; [bx(k, mix(LEHM, LEHM3, k.R(.3, .8)), (x, y, e * .185), (.12, .045, .02)) for x, y in ((.375, .3), (.375, .52), (.05, .42), (.72, .25))]
    [zacke_an(k, (x, .92, .13), 0, .27, LEHM, None) for x in (.19, .56)]; [bx(k, T, (x, .92 + .27 * .7, .13), (.095, .045, .125)) for x in (.19, .56)]
def n35_gates(k):                                                       # Löwentor der Stadt: zwei Türme, blauer Bogen, Torwächter
    bod(k, 4.4, 1.5, GND, 18); k.ao = .9; k.aos = .5
    for s in (1, -1):
        bx(k, SCHW, (s * 1.95, 0, 0), (.6, .13, .5)); bx(k, LEHM, (s * 1.95, .13, 0), (.6, .75, .38)); bx(k, tint(LEHM, 1.1), (s * 1.95, .86, 0), (.6, .06, .46)); [bx(k, BLAU, (s * 1.95, .72, e * .19), (.6, .12, .035)) for e in (1, -1)]; turm(k, (s * 1.24, 0, 0), .82, 2.1, .82)
        for e in (0, PI):
            with k.at((s * 1.24, 0, 0), e): bx(k, BLAU, (0, .85, .435), (.78, .42, .05)); [bx(k, q, (0, y, .44), (.8, .03, .055)) for y, q in ((.84, GELB), (1.26, T))]; loewe(k, (0, .92, .462), .52, -s if e == 0 else s)
        lamassu(k, (s * .98, 0, .5), .62, 0); lamassu(k, (s * .98, 0, -.5), .62, PI)
    torbogen(k, 1.62, .78, 1.72, .7, scheitel=1.32); [glasur(k, 1.62, 1.58, .35, .14, r) for r in (0, PI)]; bx(k, LEHM, (0, 1.72, 0), (1.66, .05, .76)); zinnen(k, 1.62, .72, 1.77, LEHM, .24, 'vh')
    with k.part('door', (0, 0, 0)): [bx(k, mix(HOLZ, HOLZ2, k.R()), (-.66 + i * .19, .04, 0), (.17, 1.2, .08)) for i in range(8)]; [bx(k, BRONZE, (0, y, 0), (1.52, .07, .11)) for y in (.2, .5, .8, 1.08)]; [k.ball(GOLD, (x, y, e * .06), .024, 0) for x in (-.5, -.15, .15, .5) for y in (.235, .835) for e in (1, -1)]
# ====================================================================== Verzeichnis
_G = dict(globals())
ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_35|fhome_35_\d(_[bc])?|uniq_35|n35_\w+)$', n)}
