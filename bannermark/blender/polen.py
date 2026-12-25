# Volk 22 Polen-Litauen (Adelsrepublik, 16.–17. Jahrhundert), frei nach der Geschichte: Blockbau aus Vierkantstämmen mit steilem Schindeldach und bemalten Fensterläden,
# weißer Gutshof (Dwór) mit gebrochenem Walmdach und Säulenvorbau, Hallen mit Attika der polnischen Renaissance, Holzkirche mit Zwiebelhaube, Backsteintürme,
# Ziehbrunnen, Storchennest, Bienenkörbe, Kopfweiden, Flechtzäune, Getreidehandel auf der Weichsel. Spielerfarbe in Läden, Dachstreifen, Fahnen, Behängen und Pferdedecken.
# Haupthallen, Wohnhäuser (je Stufe drei Varianten: fhome_22_<stufe>, …_b, …_c), Volksbau Folwark, alle Bauten, Mauern, Tor.
from imm import *
from inka import acker
from schlank import kiste
# Sparsame Grundteile: unverdrehte Quader ohne Unterseite (von oben nie zu sehen), Schornstein ohne Fasen
def bx(k, c, p, d, r=(0, 0, 0), m=None, ohne=(0,)): kiste(k, c, p, d, r, m or mt(c), None, ohne if not (r[0] or r[2]) else ())
def chimney(k, p, h=.5, c=0xa4482f, w=.24, pot=True):
    with k.at(p): bx(k, c, (0, 0, 0), (w, h, w)); [bx(k, tint(c, k.R(.8, 1.15)), (k.R(-.05, .05), h * y, w / 2), (w * .45, .05, .02)) for y in (.55, .75)]; bx(k, tint(c, .8), (0, h - .03, 0), (w + .07, .07, w + .07)); pot and k.cyl(0xb5673a, (0, h + .03, 0), w * .26, .13, 6, .85); k.mark('smoke', (0, h + .2, 0))
HOLZ, HOLZ2, HOLZD = 0xa8743f, 0x865731, 0x4f3420
WEISS, WEISS2, KREIDE = 0xf3ecdc, 0xe2d6be, 0xfaf6ec
ZIEG, ZIEG2, FELD, FELD2 = 0xb35a40, 0x964632, 0x99948a, 0x7f7a70
KUPF, KUPF2, HAUT = 0x6fae94, 0x548f79, 0xe3b08a
ROT, BLAU, GRUEN, GELB = 0xb23a34, 0x3c639a, 0x4f8a4a, 0xe8b93a
GND, STEIN = 0x8f7a4e, 0xbdb3a0
SCH = (0x8a6c50, 0x74583f, 0x9c8266, .3, .05, .12)                      # Holzschindeln
STR = (0xc2a158, 0xab8b48, 0x94793e, .35, .075, .3)                     # Strohdach
ZGL = (0xb5553a, 0xa04a32, 0xc56a48, .3, .05, .03)                      # rote Dachziegel
STREIF = lambda u, i: .07 < u < .15 or .85 < u < .93                    # zwei Streifen in Spielerfarbe
# ====================================================================== Grundformen
def lt(k, p, ry=0, c=T, s=1.):
    """Zierfigur mit Pelzmütze"""
    leute(k, p, ry, c, HAUT, s); k.cyl(0x6a4a30, (p[0], p[1] + .425 * s, p[2]), .058 * s, .035 * s, 6); k.cone(c, (p[0], p[1] + .455 * s, p[2]), .045 * s, .05 * s, 6, m=mt(c))
def block(k, p, w, h, d, ry=0, c=HOLZ, r=.13, sockel=True):
    """Blockwand aus Vierkantstämmen mit überstehenden Ecken auf Feldsteinsockel; p = Mitte unten, Wandfläche vorn bei d/2 + .045"""
    with k.at(p, ry):
        s0 = .1 if sockel else 0; bx(k, mix(c, HOLZD, .75), (0, s0, 0), (w - .06, h - s0, d - .06)); n = max(2, round((h - s0) / r)); q = (h - s0) / n
        if sockel: bx(k, FELD, (0, 0, 0), (w + .1, .1, d + .1)); [bx(k, mix(FELD2, STEIN, k.R()), (k.R(-.45, .45) * w, .0, d / 2 + .05), (.16, .08, .03)) for _ in range(max(2, int(w * 2)))]
        for i in range(n):
            y = s0 + i * q; a, b = (.24, .06) if i % 2 else (.06, .24)
            for s in (1, -1): bx(k, mix(c, HOLZ2, k.R(0, .8)), (0, y, s * d / 2), (w + a, q * .9, .09), ohne=(0, 3 if s > 0 else 2)); bx(k, mix(c, HOLZ2, k.R(0, .8)), (s * w / 2, y, 0), (.09, q * .9, d + b), ohne=(0, 5 if s > 0 else 4))
def giebel(k, p, w, d, h, c=HOLZ2, ry=0, zier=T):
    """Verbretterte Giebel an beiden Enden (First entlang x) mit Deckleisten und rundem Sonnenzeichen; p = Mitte auf Traufhöhe"""
    gab(k, p, w, d, h, c, ry)
    with k.at(p, ry):
        for s in (1, -1):
            with k.at((s * w / 2, 0, 0), s * PI / 2):
                n = max(2, round(d / .2)); [pl(k, tint(c, .8), (u, 0, 0), (.03, max(.04, h * (1 - abs(u) / (d / 2)) - .03), .02)) for u in [-d / 2 + d * (i + 1) / (n + 1) for i in range(n)]]; pl(k, tint(c, 1.2), (0, 0, 0), (d, .06, .04))
                if zier is not None and h > .35: rng(k, WEISS, (0, h * .36, .0), min(.13, h * .2), .035, 8); disc(k, zier, (0, h * .36, .04), min(.1, h * .15), 8)
def haus(k, p, w, h, d, rh, ry=0, S=SCH, c=HOLZ, band=None, rows=5, over=.1, tw=.24, zier=T):
    """Blockhaus mit steilem Satteldach; First entlang x (ry = PI/2: Giebel nach vorn)"""
    with k.at(p, ry):
        block(k, (0, 0, 0), w, h, d, 0, c); giebel(k, (0, h, 0), w + .06, d + .06, rh * .96, mix(c, HOLZ2, .6), 0, zier); rf(k, S, (0, h - .02, 0), w, d + .04, rh, over, 0, rows, tw, band, tint(HOLZD, 1.3), .16)
        for s in (1, -1):                                               # gekreuzte Windbretter am First
            for q in (1, -1): k.beam(HOLZ, (s * (w / 2 + .15), h + rh - .02, q * .06), (s * (w / 2 + .15), h + rh + .2, -q * .1), .035, .05, 0)
def laden(k, p, w=.2, h=.26, ry=0, c=T, rahm=WEISS, kasten=False):
    """Fenster mit warmem Licht, weißem Rahmen und bemalten Läden (Blüte auf jedem Flügel)"""
    with k.at(p, ry):
        pl(k, rahm, (0, -.04, 0), (w + .08, h + .08, .03)); qd(k, GLOW, (0, 0, .032), (w, h), 'g'); qd(k, rahm, (0, 0, .036), (.025, h)); qd(k, rahm, (0, h * .55, .037), (w, .022)); pl(k, tint(rahm, .85), (0, -.06, 0), (w + .14, .03, .07))
        for s in (1, -1): x = s * (w / 2 + .1); pl(k, c, (x, -.02, 0), (.12, h + .04, .035)); disc(k, WEISS, (x, h * .5, .038), .035, 6); disc(k, GELB, (x, h * .5, .041), .014, 5)
        if kasten: pl(k, HOLZ2, (0, -.14, 0), (w + .06, .08, .1)); [k.ball(q, (u * w * .36, -.04, .06), .035, 0) for u, q in ((-1, 0xd8402c), (0, 0xf7f0e0), (1, 0xd8402c))]
def tuer22(k, p, w=.34, h=.62, ry=0, c=HOLZ2, rahm=T, bogen=False):
    """Bohlentür mit bemaltem Rahmen, Eisenbändern und Trittstein"""
    with k.at(p, ry):
        pl(k, rahm, (0, 0, 0), (w + .13, h + .08, .035)); qd(k, HOLZD, (0, 0, .038), (w, h)); n = 3; [pl(k, mix(c, HOLZ, k.R(0, .6)), (-w / 2 + w * (i + .5) / n, 0, .038), (w / n * .92, h * .97, .015)) for i in range(n)]
        [qd(k, IRON, (0, h * y, .056), (w * .9, .035)) for y in (.2, .7)]; k.ball(GOLD, (w * .3, h * .45, .065), .02, 0); bx(k, STEIN, (0, 0, .13), (w + .16, .05, .2))
        if bogen: disc(k, rahm, (0, h + .06, .034), w * .5, 8); disc(k, WEISS, (0, h + .09, .04), w * .28, 7)
def saeule(k, p, h, r=.055, c=KREIDE):
    """Weiße Säule mit Basis und Kapitell, sparsam"""
    x, y, z = p; bx(k, c, (x, y, z), (r * 3, .06, r * 3)); lat(k, [(r * 1.15, .06), (r * 1.1, h * .4), (r * .85, h - .1), (r * 1.4, h - .05)], c, 7, p, cap=False); bx(k, c, (x, y + h - .05, z), (r * 3, .05, r * 3))
def lamany(k, p, w, d, h, S=SCH, band=None, over=.2, rows=3, tw=.26):
    """Gebrochenes polnisches Walmdach: untere Schräge, weißes Band, oberes Walmdach; p = Mitte auf Traufhöhe"""
    W, D = w / 2 + over, d / 2 + over; i, h0 = min(w, d) * .27 + over * .6, h * .5; w1, d1 = W - i, D - i
    with k.at(p):
        a = [(-W, 0, D), (W, 0, D), (W, 0, -D), (-W, 0, -D)]; b = [(-w1, h0, d1), (w1, h0, d1), (w1, h0, -d1), (-w1, h0, -d1)]
        for j in range(4): q = (j + 1) % 4; slope(k, a[j], a[q], b[q], b[j], S, rows, max(2, round(math.dist(a[j], a[q]) / tw)), band and (lambda u, i, j=j: band(u, i) if j % 2 == 0 else False), wide=.02); k.rod(tint(S[1], .8), a[j], b[j], .035, 4)
        bx(k, mix(S[0], 0x1c120c, .45), (0, -.06, 0), (2 * W - .05, .06, 2 * D - .05)); bx(k, WEISS, (0, h0 - .03, 0), (2 * w1 - .06, .13, 2 * d1 - .06)); wf(k, S, (0, h0 + .1, 0), 2 * w1 - .1, 2 * d1 - .1, h * .5, .1, 0, rows, tw)
def dwor(k, p, w, h, d, rh, S=SCH, vorbau=True, band=STREIF, vb=1.1, ry=0):
    """Weiß gekalktes Gutshaus mit gebrochenem Walmdach, Eckpfeilern und Säulenvorbau"""
    with k.at(p, ry):
        bx(k, FELD, (0, 0, 0), (w + .1, .12, d + .1)); bx(k, WEISS, (0, .12, 0), (w, h - .12, d)); [bx(k, KREIDE, (x * w / 2, .1, z * d / 2), (.16, h - .1, .16)) for x in (1, -1) for z in (1, -1)]; bx(k, KREIDE, (0, h - .09, 0), (w + .1, .08, d + .1)); lamany(k, (0, h, 0), w, d, rh, S, band)
        if vorbau:
            t, z1 = .55, d / 2 + .55; bx(k, STEIN, (0, 0, d / 2 + t / 2), (vb + .2, .12, t + .1)); stu(k, (0, 0, z1), vb * .7, 2, .12, .06, STEIN); [saeule(k, (x * vb / 2, .12, z1 - .1), h - .06) for x in (-1, -.36, .36, 1)]; [saeule(k, (x * vb / 2, .12, d / 2 + .1), h - .06, .045) for x in (-1, 1)]
            y = h + .06; bx(k, KREIDE, (0, y, d / 2 + t / 2 - .02), (vb + .22, .1, t + .12)); rf(k, S, (0, y + .08, d / 2 + t / 2 - .1), t + .3, vb + .16, .42, .08, PI / 2, 3, .22, None, KREIDE, .02)
            with k.at((0, y + .1, z1 - .02)): k.gablewall(WEISS, (0, 0, 0), vb + .1, .38, .05); rng(k, GOLD, (0, .17, .02), .1, .03, 9); disc(k, T, (0, .17, .055), .08, 9)
def attika(k, w, d, y, h=.42, c=WEISS, seiten='vhlr', nische=T, hoch=1.):
    """Attika der polnischen Renaissance: hohe Brüstung mit Blendbögen, Gesimsen und bekrönenden Zinnen aus Voluten und Kugeln"""
    for e, (L, D, r) in (('v', (w, d, 0)), ('r', (d, w, PI / 2)), ('h', (w, d, PI)), ('l', (d, w, -PI / 2))):
        if e not in seiten: continue
        with k.at((0, y, 0), r), k.at((0, 0, D / 2)):
            bx(k, c, (0, 0, -.05), (L + .02, h, .1)); bx(k, tint(c, .9), (0, -.03, -.03), (L + .1, .06, .18)); bx(k, tint(c, .95), (0, h - .02, -.04), (L + .07, .05, .15)); n = max(2, round(L / .37)); q = L / n
            for i in range(n):
                x = -L / 2 + q * (i + .5)
                if e == 'v' or n <= 6: qd(k, nische, (x, .07, .003), (q * .5, h * .42)); disc(k, nische, (x, .07 + h * .42, .003), q * .25, 8)
                g = i % 2 == 0; s = min(1.1, q / .3) * hoch
                if g: k.add([(x - .12 * s, h, -.0), (x + .12 * s, h, -.0), (x + .07 * s, h + .1 * s, -.0), (x + .09 * s, h + .18 * s, -.0), (x, h + .3 * s, -.0), (x - .09 * s, h + .18 * s, -.0), (x - .07 * s, h + .1 * s, -.0)] + [(x - .12 * s, h, -.08), (x + .12 * s, h, -.08), (x + .07 * s, h + .1 * s, -.08), (x + .09 * s, h + .18 * s, -.08), (x, h + .3 * s, -.08), (x - .09 * s, h + .18 * s, -.08), (x - .07 * s, h + .1 * s, -.08)], [(0, 1, 2, 3, 4, 5, 6), (13, 12, 11, 10, 9, 8, 7)] + [(a, 7 + a, 7 + (a + 1) % 7, (a + 1) % 7) for a in range(7)], c, jit=.03); k.ball(GOLD, (x, h + .33 * s, -.04), .04 * s, 0)
                else: lat(k, [(.055 * s, 0), (.03 * s, .06), (.05 * s, .11), (0, .2 * s)], tint(c, .95), 5, (x, h, -.04))
def arkade(k, p, w, h, n, ry=0, c=WEISS, tief=0x4a3a2e, r=.05):
    """Bogenreihe vor dunklem Grund: Säulen, Bögen, Gesims. p = Mitte unten der Wandfläche, Blick +z"""
    with k.at(p, ry):
        q = w / n; f = q * .42; y = h - f - .1
        for i in range(n):
            x = -w / 2 + q * (i + .5); qd(k, tief, (x, 0, .004), (2 * f, y)); disc_half(k, tief, (x, y, .004), f); m = 8
            P = [(x + math.cos(j / m * PI) * f * s, y + math.sin(j / m * PI) * f * s, .05) for s in (1, 1.2) for j in range(m + 1)]; k.add(P, [(j, m + 1 + j, m + 2 + j, j + 1) for j in range(m)], KREIDE, jit=.02)
        for i in range(n + 1): x = -w / 2 + q * i; lat(k, [(r * 1.3, 0), (r, .06), (r * .85, y - .05), (r * 1.4, y)], KREIDE, 6, (x, 0, .05), cap=True)
        bx(k, c, (0, h - .06, .03), (w + .1, .06, .1))
def disc_half(k, c, p, r, n=8):
    x, y, z = p; k.add([(x + math.cos(i / n * PI) * r, y + math.sin(i / n * PI) * r, z) for i in range(n + 1)], [tuple(range(n + 1))], c, jit=.02)
def kreuz(k, p, s=1., c=GOLD): x, y, z = p; bx(k, c, (x, y, z), (.03 * s, .26 * s, .03 * s)); bx(k, c, (x, y + .15 * s, z), (.15 * s, .03 * s, .03 * s))
def zwiebel(k, p, r, h, c=KUPF, c2=KUPF2, n=10, spitze='kreuz', bund=T):
    """Zwiebelhaube mit Traufkranz, Laternenhals und Bekrönung; p = Mitte auf Traufhöhe"""
    with k.at(p):
        lat(k, [(r * 1.22, -.03), (r * 1.18, .04), (r * .82, h * .1)], [c2, c2], n, cap=False); lat(k, [(r * .82, h * .08), (r * 1.02, h * .2), (r * 1.08, h * .32), (r * .95, h * .46), (r * .6, h * .6), (r * .28, h * .72), (r * .13, h * .84), (r * .07, h)], [c, tint(c, 1.08), c, tint(c, 1.05), c, c2, c2], n); lat(k, [(r * .24, h * .73), (r * .2, h * .78)], bund, 7, cap=False); k.ball(GOLD, (0, h + .03, 0), .05, 0)
        if spitze == 'kreuz': kreuz(k, (0, h + .06, 0), 1.)
        elif spitze == 'fahne': k.rod(IRON, (0, h, 0), (0, h + .4, 0), .014, 4); k.add([(0, h + .38, 0), (.26, h + .34, 0), (.18, h + .28, 0), (.26, h + .22, 0), (0, h + .2, 0)], [(0, 1, 2, 3, 4), (4, 3, 2, 1, 0)], T, 't', jit=0)
def ziegelbau(k, p, w, h, d, c=ZIEG, ry=0, sockel=.18, putz=True, fries=True, n=None):
    """Backsteinkörper auf Feldsteinsockel mit einzelnen Steinen, Eckquadern und gemauertem Fries"""
    with k.at(p, ry):
        bx(k, FELD, (0, 0, 0), (w + .08, sockel, d + .08)); bx(k, c, (0, sockel, 0), (w, h - sockel, d))
        for _ in range(n if n is not None else int(w * h * 7)):
            s = k.pick((0, 0, 1, 2, 3)); L, D, r = ((w, d, 0), (d, w, PI / 2), (w, d, PI), (d, w, -PI / 2))[s]
            with k.at((0, 0, 0), r): pl(k, mix(c, k.pick((ZIEG2, 0xc97a5a, 0x7f3a2a)), k.R(.3, .8)), (k.R(-.42, .42) * L, k.R(sockel, h - .12), D / 2), (.15, .055, .012))
        if putz: [bx(k, STEIN, (x * w / 2, sockel + (h - sockel) * i / 4, z * d / 2), (.12 if i % 2 else .18, (h - sockel) / 4 * .55, .18 if i % 2 else .12)) for x in (1, -1) for z in (1, -1) for i in range(4)]
        if fries: bx(k, tint(c, .85), (0, h - .07, 0), (w + .08, .07, d + .08)); m = max(3, round(w / .2)); [pl(k, WEISS, (-w / 2 + w * (i + .5) / m, h - .19, e * d / 2), (w / m * .5, .09, .012), 0 if e > 0 else PI) for i in range(m) for e in (1, -1)]
def rturm(k, p, r, h, c=ZIEG, n=12, zinnen=True, sockel=.22, steine_=10):
    """Runder Backsteinturm mit Maschikuli-Kranz, Blendstreifen und Zinnen"""
    with k.at(p):
        lat(k, [(r * 1.14, 0), (r * 1.1, sockel)], FELD, n); lat(k, [(r, sockel), (r * .96, h - .34), (r * 1.14, h - .2), (r * 1.14, h)], [c, tint(c, .88), c], n, cap=0x6b5a4c); lat(k, [(r * .99, h * .52), (r * .985, h * .52 + .06)], WEISS, n, cap=False); lat(k, [(r * .975, h - .42), (r * .975, h - .36)], STEIN, n, cap=False)
        for _ in range(steine_): a = k.R(0, TAU); pl(k, mix(c, k.pick((ZIEG2, 0xc97a5a)), .6), (math.sin(a) * r * .975, k.R(sockel, h - .5), math.cos(a) * r * .975), (.15, .055, .02), a)
        zinnen and [bx(k, tint(c, k.R(.92, 1.06)), (math.sin(a) * r * 1.06, h, math.cos(a) * r * 1.06), (r * .34, .17, .1), (0, a, 0)) for a in [i / 8 * TAU for i in range(8)]]
def brunnen22(k, p, s=1., ry=0):
    """Ziehbrunnen: Kasten aus Balken, Gabelpfosten, langer Schwingbaum mit Gegengewicht, Stange und Eimer"""
    with k.at(p, ry, s):
        for i in range(3): [bx(k, mix(HOLZ, HOLZ2, k.R()), (0, i * .11, e * .22), (.58, .1, .08)) for e in (1, -1)]; [bx(k, mix(HOLZ, HOLZ2, k.R()), (e * .22, i * .11, 0), (.08, .1, .5)) for e in (1, -1)]
        bx(k, 0x2f5f78, (0, .12, 0), (.36, .02, .36)); k.rod(HOLZD, (-.75, 0, 0), (-.75, 1.05, 0), .05, 5, .8); [k.rod(HOLZD, (-.75, 1.0, 0), (-.75, 1.2, e * .09), .028, 4) for e in (1, -1)]; k.rod(HOLZ2, (-1.35, .7, 0), (0, 1.62, 0), .035, 5, .6); [k.rock(FELD2, (-1.28 + q, .62, 0), .09, 6) for q in (0, .09)]; k.rod(ROPE, (0, 1.6, 0), (0, .5, 0), .012, 4); lat(k, [(.07, .34), (.09, .5)], HOLZ2, 7, cap=0x3f7f9a); lat(k, [(.088, .42), (.09, .45)], IRON, 7, cap=False)
def storch(k, p, ry=0, s=1.):
    """Storch auf einem Bein"""
    with k.at(p, ry, s): k.rod(0xd0452c, (0, 0, 0), (0, .2, 0), .009, 3); k.blob(0xf7f4ec, (0, .26, 0), (.05, .055, .1), 1, 0); k.blob(0x26221f, (0, .265, -.085), (.045, .035, .06), 0, 0); k.rod(0xf7f4ec, (0, .29, .07), (0, .42, .1), .02, 4, .8); k.ball(0xf7f4ec, (0, .44, .11), .032, 0); k.rod(0xd0452c, (0, .44, .13), (0, .4, .28), .012, 3, .2)
def nest(k, p, h=1.4, s=1., junge=True):
    """Storchennest auf Wagenrad und Pfahl; h = 0: nur das Nest (Dachfirst)"""
    x, y, z = p; h and k.rod(HOLZD, p, (x, y + h, z), .04, 5, .8)
    with k.at((x, y + h, z), 0, s): lat(k, [(.2, 0), (.22, .03)], HOLZ2, 8); lat(k, [(.13, .03), (.25, .1), (.24, .19), (.15, .17)], [0x8a6d45, 0x74593a, 0x9a7d50], 9, cap=0x5f4a30); [k.rod(k.pick((0x8a6d45, 0x6a5034)), (math.sin(a) * .17, .11, math.cos(a) * .17), (math.sin(a + .5) * .31, k.R(.08, .2), math.cos(a + .5) * .31), .011, 3) for a in [i / 7 * TAU for i in range(7)]]; storch(k, (.02, .16, 0), .5, 1.); junge and storch(k, (-.1, .1, .06), -.8, .55)
def zaun22(k, a, b, h=.34):
    """Flechtzaun aus Weidenruten zwischen Pfählen (a, b in x/z), Krüge auf einzelnen Pfählen"""
    L = math.dist(a, b); n = max(1, round(L / .36)); r = math.atan2(-(b[1] - a[1]), b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), r):
        for i in range(n + 1): x = -L / 2 + L * i / n; t = h * k.R(1.05, 1.3); k.rod(HOLZD, (x, 0, 0), (x, t, 0), .025, 4); k.r.random() < .14 and topf(k, (x, t - .04, 0), .5, TERRA)
        for j in range(3): y = h * (j + .5) / 3; [bx(k, mix(0x9a7a4c, 0x75593a, k.R()), (-L / 2 + L * (i + .5) / n, y - .03, .022 * (1 if (i + j) % 2 else -1)), (L / n + .02, h / 3 * .8, .025), ohne=(0, 4, 5)) for i in range(n)]
def weide(k, p, s=1.):
    """Kopfweide: knorriger Stamm, dicker Kopf, Rutenschopf"""
    with k.at(p, k.R(0, 6), s): k.tube(0x6d5a45, [(0, 0, 0), (.05, .3, .02), (0, .62, 0)], [.13, .1, .12], 6); k.blob(0x5f4d3a, (0, .68, 0), (.16, .12, .16), 0, .1); [k.rod(0x9a9450, (0, .7, 0), (math.sin(a) * .34, 1.2 + k.R(-.08, .1), math.cos(a) * .34), .018, 3) for a in [i / 6 * TAU for i in range(6)]]; [k.blob(mix(0x8fae58, 0xa9c06c, k.R()), (math.sin(a) * .3, 1.16 + k.R(-.05, .1), math.cos(a) * .3), (.17, .24, .17), 0, .15) for a in [i / 6 * TAU for i in range(6)]]; k.blob(0x9cb962, (0, 1.32, 0), (.22, .24, .22), 1, .12)
def birke(k, p, s=1.):
    with k.at(p, k.R(0, 6), s): k.tube(0xece8dc, [(0, 0, 0), (.03, .5, 0), (0, 1.05, .02)], [.06, .05, .03], 6); [bx(k, 0x3a3430, (.03 * math.sin(i), .15 + i * .16, .042), (.05, .02, .02)) for i in range(4)]; [k.blob(mix(0x86ab4c, 0xa3c263, k.R()), (math.sin(a) * r, y, math.cos(a) * r), (.22, .26, .22), 1, .14) for a, r, y in ((0, .16, .85), (2.1, .17, .95), (4.2, .16, .9), (1, .06, 1.25))]
def bienen(k, p, s=1., ry=0):
    """Bienenkorb aus Stroh auf Bank"""
    with k.at(p, ry, s): [bx(k, HOLZD, (e * .2, 0, 0), (.05, .14, .2)) for e in (1, -1)]; bx(k, HOLZ, (0, .14, 0), (.6, .04, .26)); [lat(k, [(.11, .18), (.12, .26), (.09, .36), (0, .41)], [0xd6b35c, 0xc7a34f, 0xd6b35c], 8, (x, 0, 0), cap=False) for x in (-.15, .15)]; [disc(k, HOLZD, (x, .22, .118), .022, 5) for x in (-.15, .15)]
def gans(k, p, ry=0, s=1.):
    with k.at(p, ry, s): k.blob(0xf5f2ea, (0, .1, 0), (.06, .06, .1), 1, 0); k.rod(0xf5f2ea, (0, .12, .07), (0, .22, .09), .02, 4, .8); k.ball(0xf5f2ea, (0, .235, .1), .026, 0); k.cone(0xe8902c, (0, .23, .12), .013, .045, 4, (PI / 2, 0, 0)); k.cone(0xf5f2ea, (0, .13, -.08), .035, .07, 4, (-1.2, 0, 0)); [k.rod(0xe8902c, (e * .025, 0, 0), (e * .025, .06, 0), .008, 3) for e in (1, -1)]
def garbe(k, p, s=1.): lat(k, [(.1, 0), (.06, .16), (.13, .3), (.05, .36)], [0xd9b04a, 0xe3bf5c, 0xc99e3e], 6, p, k.R(), s=s); lat(k, [(.07, .14), (.07, .18)], ROPE, 6, p, cap=False, s=s)
def fass(k, p, s=1.): bar(k, p, s, HOLZ2, HOLZ)
def feld22(k, p, w, d, art='korn'):
    """Kornfeld oder Kohlgarten"""
    x, _, z = p; bx(k, 0x6f5236, (x, 0, z), (w, .065, d))
    if art == 'korn': n, m = max(2, round(d / .13)), max(3, round(w / .12)); [k.cone(mix(0xd9b34a, 0xe8c765, k.R()), (x - w / 2 + w * (i + .5) / m + k.R(-.02, .02), .06, z - d / 2 + d * (j + .5) / n), .05, .28 * k.R(.85, 1.1), 4, (k.R(-.1, .1), k.R(), k.R(-.1, .1))) for i in range(m) for j in range(n)]
    else: n, m = max(1, round(d / .2)), max(2, round(w / .2)); [lat(k, [(.05, .05), (.085, .09), (.055, .15)], [0x6f9a4a, 0x9cc070], 6, (x - w / 2 + w * (i + .5) / m, 0, z - d / 2 + d * (j + .5) / n), k.R()) for i in range(m) for j in range(n)]
def ross22(k, p, ry=0, c=0x8a5a34, s=1., feder=False):
    """Pferd mit breiter Schabracke in Spielerfarbe, Goldkante und rotem Halsbehang"""
    nag(k, p, ry, c, s)
    with k.at(p, ry, s): [k.add([(e * .128, .31, -.2), (e * .128, .31, .08), (e * .135, .46, .08), (e * .135, .46, -.2)], [(0, 1, 2, 3) if e < 0 else (3, 2, 1, 0)], T, 't') for e in (1, -1)]; [k.rod(GOLD, (e * .135, .31, -.2), (e * .135, .31, .08), .012, 3) for e in (1, -1)]
def kanone22(k, p, ry=0, s=1.):
    with k.at(p, ry, s): [rad(k, (e * .2, .2, 0), .2, 0, 0, HOLZD, .06, HOLZ2) for e in (1, -1)]; k.beam(HOLZ2, (0, .22, .05), (0, .05, -.6), .12, .09, 0); k.rod(BRONZE, (0, .3, -.18), (0, .38, .5), .07, 8, .75); k.rod(BRONZE, (0, .372, .46), (0, .385, .52), .07, 8); k.ball(BRONZE, (0, .29, -.22), .045, 0)
def husarflug(k, p, ry=0, s=1.):
    """Ständer mit zwei Husarenflügeln: Holzbögen voller Federn"""
    with k.at(p, ry, s):
        bx(k, HOLZD, (0, 0, 0), (.5, .05, .2))
        for e in (1, -1):
            P = [(e * .12, .04, 0), (e * .13, .4, 0), (e * .12, .72, .04), (e * .1, .9, .16)]; k.tube(ROT, P, .016, 4); [k.add([(e * .125, y, z), (e * .125, y + .1, z), (e * .125, y + .07 + g, z - .17), (e * .125, y - .02 + g, z - .15)], [(0, 1, 2, 3), (3, 2, 1, 0)], c, mt(c), jit=.03) for y, z, g, c in ((.16, 0, 0, KREIDE), (.28, 0, .01, T), (.4, 0, .02, KREIDE), (.52, .01, .04, T), (.64, .03, .06, KREIDE), (.74, .05, .1, T))]
def lanzen22(k, p, ry=0, n=4, w=.8):
    """Gestell mit langen Kopien und zweizipfligen Wimpeln"""
    with k.at(p, ry):
        [k.beam(HOLZ2, (q * w / 2, 0, e * .13), (q * w / 2, .6, 0), .05, .05, 0) for q in (1, -1) for e in (1, -1)]; bx(k, HOLZ, (0, .56, 0), (w + .12, .06, .06))
        for i in range(n): x = -w / 2 + w * (i + .5) / n; k.rod(ROT if i % 2 else HOLZ, (x, .02, .12), (x, 1.35, -.1), .016, 4); k.cone(STEEL, (x, 1.35, -.1), .024, .11, 4); c = T if i % 2 == 0 else WEISS; k.add([(x, 1.32, -.095), (x + .24, 1.3, -.1), (x + .14, 1.24, -.1), (x + .24, 1.17, -.1), (x, 1.17, -.07)], [(0, 1, 2, 3, 4), (4, 3, 2, 1, 0)], c, mt(c), jit=0)
def scheune(k, p, w, h, d, S=STR, ry=0):
    """Offene Scheune auf Pfosten, hinten Bretterwand"""
    with k.at(p, ry):
        [(bx(k, HOLZ2, (x, 0, z), (.1, h, .1)), bx(k, FELD, (x, 0, z), (.16, .07, .16))) for x in (-w / 2, 0, w / 2) for z in (-d / 2, d / 2)]; [bx(k, HOLZ, (0, h - .1, z), (w + .2, .1, .09)) for z in (-d / 2, d / 2)]; [bx(k, mix(HOLZ, HOLZ2, k.R()), (-w / 2 + w * (i + .5) / 9, 0, -d / 2), (w / 9 * .93, h - .1, .05)) for i in range(9)]
        [k.beam(HOLZ2, (x, h - .35, d / 2), (x + s * .24, h - .05, d / 2), .06, .06, 0) for x, s in ((-w / 2, 1), (0, 1), (0, -1), (w / 2, -1))]; giebel(k, (0, h, 0), w + .1, d + .1, d * .55, HOLZ2); rf(k, S, (0, h - .02, 0), w, d + .04, d * .6, .2, 0, 4, .28, STREIF, HOLZD, .16)
def pal22(k, a, b, h=.7, c=HOLZ2):
    """Palisade aus angespitzten Stämmen"""
    n = max(2, round(math.dist(a, b) / .15))
    for i in range(n): x, z = a[0] + (b[0] - a[0]) * (i + .5) / n, a[1] + (b[1] - a[1]) * (i + .5) / n; t = h * k.R(.92, 1.08); lat(k, [(.075, 0), (.072, t), (0, t + .12)], [mix(c, HOLZD, k.R(0, .5)), CUT], 5, (x, 0, z), k.R())
# ====================================================================== Haupthallen
def hall_0_22(k):                                                       # Lager: Blockhalle mit Strohdach, Nebenhütte, Palisade, Ziehbrunnen, Storchennest, Heu, Gänse
    bod(k, 5.85, 5.85, GND); haus(k, (0, 0, -1.5), 3.0, 1.0, 1.45, 1.2, 0, STR, HOLZ, STREIF, 5); tuer22(k, (0, 0, -.73), .4, .68); [laden(k, (x, .42, -.73)) for x in (-.95, .95)]
    haus(k, (-2.0, 0, .55), 1.15, .72, 1.05, .85, PI / 2, STR, HOLZ2, None, 4); tuer22(k, (-1.36, 0, .55), .3, .55, PI / 2, HOLZ2, T)
    pal22(k, (-2.7, -2.62), (2.7, -2.62), .75); pal22(k, (2.68, -2.5), (2.68, -.9), .75); pal22(k, (-2.68, -2.5), (-2.68, -.55), .75); brunnen22(k, (1.15, 0, .55), 1., .3); nest(k, (2.2, 0, -.55), 1.55); scheune(k, (2.0, 0, 1.75), 1.1, .6, .8); [hayb(k, (x, 0, 1.7), .2) for x in (1.75, 2.2)]
    zaun22(k, (-2.6, 1.5), (-2.6, 2.6)); zaun22(k, (-2.6, 2.6), (-.9, 2.6)); feld22(k, (-1.85, 0, 2.05), 1.1, .7); [gans(k, (x, 0, z), r) for x, z, r in ((-.5, 1.6, .5), (-.25, 1.75, 1.2), (.65, 2.2, -.6))]; feuerstelle(k, (-.15, 0, .45)); [mast(k, (e * 1.05, 0, -.2), 1.8, .62, .42) for e in (1, -1)]; lt(k, (-.5, 0, .5), 1.2); k.mark('spots', (0, 0, 2.2), PI)
def hall_1_22(k):                                                       # Dorf: Gutshof (Dwór) mit gebrochenem Walmdach und Säulenvorbau, zwei Alkoven-Erker, Hofzaun, Speicher, Linden
    bod(k, 5.85, 5.85, GND); dwor(k, (0, 0, -1.35), 3.7, 1.05, 1.6, 1.35, SCH, True, STREIF, 1.35); tuer22(k, (0, .12, -.55), .42, .72, 0, HOLZ2, T, False); [laden(k, (x, .5, -.55), .22, .3, kasten=True) for x in (-1.45, -.98, .98, 1.45)]; [laden(k, (e * 1.85, .5, -1.35), .22, .3, e * PI / 2) for e in (1, -1)]
    [chimney(k, (x, 1.8, -1.45), .75, ZIEG, .22) for x in (-.95, .95)]; [laden(k, (x, .5, -2.15), .22, .3, PI) for x in (-1.2, -.4, .4, 1.2)]
    pfl(k, (0, 0, 1.35), 1.1, 2.2, STEIN, FELD); haus(k, (-2.0, 0, 1.35), 1.35, .75, .95, .85, PI / 2, SCH, HOLZ, None, 4); tuer22(k, (-1.47, 0, 1.35), .32, .56, PI / 2); brunnen22(k, (1.75, 0, 1.35), .95, -PI / 2 + .3); nest(k, (2.4, 0, .1), 1.6); bienen(k, (2.05, 0, 2.25), 1.1, -.4)
    zaun22(k, (.75, 2.62), (2.6, 2.62)); zaun22(k, (-2.6, 2.62), (-.75, 2.62)); [k.box(WEISS, (x, 0, 2.62), (.2, .75, .2), b=.02) for x in (-.7, .7)]; [k.ball(GOLD, (x, .82, 2.62), .07, 0) for x in (-.7, .7)]; [birke(k, (x, 0, z), .95) for x, z in ((-2.45, -.1), (1.05, 2.1))]
    [mast(k, (e * .95, 0, .5), 1.9, .62, .42) for e in (1, -1)]; ross22(k, (-.85, 0, 1.75), .5); lt(k, (-.55, 0, 2.05), .6); [gans(k, (x, 0, 1.8), r) for x, r in ((.45, .5), (.62, -.8))]; k.mark('spots', (0, 0, 2.6), PI)
def helm22(k, p, w, h, spitze='fahne', c=KUPF):
    """Renaissancehelm: gestufte Haube, achteckige Laterne, Zwiebel; p = Mitte auf Traufhöhe, w = Turmbreite"""
    with k.at(p): stumpf(k, c, (0, 0, 0), w * 1.16, w * 1.16, w * .56, w * .56, h * .24); lat(k, [(w * .27, h * .22), (w * .25, h * .42)], WEISS, 8, ph=PI / 8); [qd8(k, GLOW, i, w * .245, h * .26, w * .1, h * .12) for i in range(0, 8, 2)]; zwiebel(k, (0, h * .42, 0), w * .28, h * .58, c, KUPF2, 8, spitze)
def qd8(k, c, i, r, y, w, h):
    with k.at((0, 0, 0), i / 8 * TAU): qd(k, c, (0, y, r), (w, h), 'g')
def hall_2_22(k):                                                       # Stadt: Tuchhalle mit Arkaden und Attika nach Krakauer Art, Rathausturm mit Kupferhelm, Eckrisalite, Marktplatz
    bod(k, 5.9, 5.9, GND); pfl(k, (0, 0, 1.55), 4.6, 2.3, STEIN, FELD, .42)
    with k.at((0, 0, -1.35)):
        bx(k, STEIN, (0, 0, 0), (4.5, .12, 1.95)); bx(k, WEISS, (0, .12, 0), (4.35, 1.55, 1.8)); arkade(k, (-1.28, .12, .9), 1.7, .85, 4); arkade(k, (1.28, .12, .9), 1.7, .85, 4); [arkade(k, (e * 2.175, .12, 0), 1.6, .85, 3, e * PI / 2) for e in (1, -1)]
        bx(k, KREIDE, (0, .98, 0), (4.45, .07, 1.9)); [laden(k, (x, 1.16, .9), .17, .26, 0, T, KREIDE) for x in (-1.95, -1.4, -.85, .85, 1.4, 1.95)]; [laden(k, (x, 1.12, -.9), .17, .26, PI, T, KREIDE) for x in (-1.6, -.55, .55, 1.6)]; [laden(k, (x, .5, -.9), .17, .26, PI, T, KREIDE) for x in (-1.6, .55)]
        rf(k, ZGL, (0, 1.72, -.05), 4.0, 1.4, .72, .0, 0, 4, .24, None, None, .0); attika(k, 4.4, 1.85, 1.66, .46)
        ziegelbau(k, (0, 0, .62), .95, 3.0, .95, ZIEG, 0, .16, True, True, 16); tuer22(k, (0, .0, 1.1), .42, .78, 0, HOLZ2, T, True); [laden(k, (0, y, 1.1), .2, .32, 0, T, KREIDE) for y in (1.25, 1.95)]
        with k.at((0, 2.62, 1.1)): rng(k, GOLD, (0, 0, 0), .19, .04, 12); disc(k, KREIDE, (0, 0, .045), .155, 12); bx(k, HOLZD, (0, 0, .05), (.02, .12, .01)); bx(k, HOLZD, (.035, -.01, .05), (.08, .02, .01))
        bx(k, STEIN, (0, 3.0, .62), (1.12, .08, 1.12)); helm22(k, (0, 3.08, .62), .98, 1.55)
    [hang(k, (x, 1.62, -.38), .3, .52) for x in (-1.13, 1.13)]; [ziehstand(k, (e * 1.75, 0, .85), e) for e in (1, -1)]; lamp22(k, (.8, 0, 2.4)); lamp22(k, (-.8, 0, 2.4)); ross22(k, (-1.15, 0, 1.95), 1.1, 0xe8e0d0); [lt(k, (x, 0, z), r, c) for x, z, r, c in ((-.7, 1.6, .3, T), (.75, 1.35, PI, 0x3f6f5a), (1.35, 2.05, 2., T))]
    brunnen22(k, (2.2, 0, 2.2), .8, 0); [mast(k, (e * 2.55, 0, .1), 2.1, .66, .44) for e in (1, -1)]; [birke(k, (e * 2.55, 0, 1.55), .85) for e in (-1,)]; k.mark('spots', (0, 0, 2.6), PI)
def ziehstand(k, p, e=1):
    """Marktstand der Tuchhändler: Tisch, Stoffballen, gestreiftes Dach"""
    with k.at(p): [k.rod(HOLZ2, (x, 0, z), (x, .85 if z < 0 else .7, z), .025, 4) for x in (-.42, .42) for z in (-.2, .3)]; bx(k, HOLZ, (0, .28, .08), (.9, .05, .4)); awn(k, (0, .86, -.24), 1.0, .62, .17, 5); [k.rod(c, (x, .37, -.06), (x, .37, .24), .045, 6, m=mt(c)) for x, c in ((-.3, ROT), (-.18, T), (-.06, BLAU), (.08, GELB))]; [topf(k, (x, .33, .1), .55) for x in (.24, .36)]; lt(k, (0, 0, -.16), 0, 0x6a4a80, .95)
def lamp22(k, p, h=1.05): k.rod(IRON, p, (p[0], h, p[2]), .025, 5); k.box(IRON, (p[0], h, p[2]), (.13, .03, .13), b=0); k.box(GLOW, (p[0], h + .03, p[2]), (.1, .13, .1), b=0, m='g'); k.cone(IRON, (p[0], h + .16, p[2]), .1, .1, 4, ph=PI / 4)
# ====================================================================== Wohnhäuser
def fhome_22_0(k):                                                      # a: Blockhütte mit Strohdach und bemalten Läden, Flechtzaun, Kornfeld
    bod(k, 2.85, 2.85, GND); haus(k, (-.15, 0, -.55), 1.6, .8, 1.05, .9, 0, STR, HOLZ, STREIF, 4); tuer22(k, (.1, 0, .02), .32, .54); laden(k, (-.55, .3, .02)); chimney(k, (.35, 1.1, -.7), .55, FELD, .2); zaun22(k, (-1.28, .35), (-1.28, 1.25)); zaun22(k, (-1.28, 1.25), (-.1, 1.25)); feld22(k, (-.68, 0, .8), .95, .62)
    [gans(k, (x, 0, z), r) for x, z, r in ((.55, .75, .4), (.78, .95, 1.3))]; mast(k, (1.15, 0, .15), 1.3, .46, .32)
def fhome_22_0_b(k):                                                    # b: Giebelhütte mit Heuschober und Ziehbrunnen
    bod(k, 2.85, 2.85, GND); haus(k, (-.5, 0, -.45), 1.35, .74, 1.1, 1.0, PI / 2, STR, HOLZ2, None, 4); tuer22(k, (-.5, 0, .27), .32, .54); [laden(k, (-1.1, .3, -.5), .18, .22, -PI / 2), laden(k, (.1, .3, -.5), .18, .22, PI / 2)]; laden(k, (-.5, 1.0, .29), .13, .16)
    with k.at((.85, 0, -.75)): [k.rod(HOLZD, (x, 0, z), (x, 1.05, z), .03, 4) for x in (-.3, .3) for z in (-.3, .3)]; lat(k, [(.34, 0), (.38, .3), (.2, .62), (0, .7)], [0xd2ae58, 0xc09c48, 0xd2ae58], 9); wf(k, STR, (0, .95, 0), .62, .62, .4, .1, 0, 3, .3)
    brunnen22(k, (.75, 0, .65), .72, 0); garbe(k, (-.95, 0, .8)); garbe(k, (-.75, 0, .95)); mast(k, (-1.2, 0, .6), 1.3, .46, .32)
def fhome_22_0_c(k):                                                    # c: niedriges Blockhaus mit Stallanbau, Storchennest auf dem First, Kohlgarten, Schwein am Trog
    bod(k, 2.85, 2.85, GND); haus(k, (.2, 0, -.6), 1.9, .76, .95, .82, 0, STR, HOLZ, None, 4); tuer22(k, (-.15, 0, -.08), .3, .52); laden(k, (.6, .28, -.08)); laden(k, (-.6, .28, -.08), .15, .2); nest(k, (.65, 1.5, -.6), 0, .9)
    feld22(k, (-.7, 0, .75), .9, .6, 'kohl'); zaun22(k, (-1.28, .3), (-1.28, 1.25), .28); zaun22(k, (-1.28, 1.25), (-.1, 1.25), .28); trough(k, (.75, 0, .8), 0, .5, HOLZ2, .2)
    with k.at((.75, 0, .45), .2): k.blob(0xe3a795, (0, .15, 0), (.09, .1, .17), 1, .02); k.blob(0xe3a795, (0, .17, .18), (.055, .06, .06), 0, 0); k.cyl(0xc98474, (0, .15, .22), .025, .03, 6, 1, (PI / 2, 0, 0)); [k.rod(0xc98474, (x, 0, z), (x, .1, z), .02, 4) for x in (-.05, .05) for z in (-.1, .1)]
    mast(k, (-1.15, 0, -.4), 1.35, .46, .32)
def fhome_22_1(k):                                                      # a: Blockhaus mit Schindeldach, geschnitzter Laube vorn, Blumenkästen, Bienenkörben
    bod(k, 2.9, 2.9, GND); haus(k, (0, 0, -.6), 2.0, .92, 1.15, 1.1, 0, SCH, HOLZ, STREIF, 5); tuer22(k, (0, 0, .02), .34, .62); [laden(k, (x, .36, .02), .2, .26, kasten=True) for x in (-.62, .62)]; chimney(k, (-.45, 1.45, -.75), .6, ZIEG, .2); gaube22(k, (.0, 1.1, -.16), .5, .32)
    bienen(k, (.85, 0, .85), 1., -.3); zaun22(k, (-1.3, 1.25), (-.35, 1.25)); zaun22(k, (-1.3, .3), (-1.3, 1.25)); [k.ball(q, (x, .22, 1.05), .05, 0) for x, q in ((-1.1, 0xd86bb0), (-.9, 0xf2b705), (-.7, 0xe4572e))]; [k.rod(LEAF, (x, 0, 1.05), (x, .2, 1.05), .018, 3) for x in (-1.1, -.9, -.7)]; mast(k, (1.2, 0, .2), 1.5, .46, .32)
def gaube22(k, p, w, h, S=SCH):
    """Dacherker mit Fenster; p = Mitte unten der Front"""
    with k.at(p): bx(k, HOLZ, (0, 0, -.3), (w, h, .6)); laden(k, (0, h * .22, 0), .15, h * .6); k.gablewall(HOLZ2, (0, h, -.03), w + .04, w * .5, .06); rf(k, S, (0, h, -.32), .66, w + .02, w * .52, .07, PI / 2, 2, .2, None, HOLZD, .04)
def fhome_22_1_b(k):                                                    # b: Giebelhaus mit Laubengang auf geschnitzten Pfosten, Weide, Fässer
    bod(k, 2.9, 2.9, GND); haus(k, (-.25, 0, -.65), 1.4, .9, 1.45, 1.25, PI / 2, SCH, HOLZ2, STREIF, 5); tuer22(k, (-.25, 0, .1), .34, .62); [laden(k, (-.25 + x, .4, .1), .16, .24) for x in (-.5, .5)]; laden(k, (-.25, 1.15, .12), .17, .22, kasten=True)
    with k.at((-.25, 0, .42)): [bx(k, HOLZ, (x, 0, .06), (.08, .82, .08)) for x in (-.75, -.28, .28, .75)]; [k.beam(HOLZ, (x, .6, .06), (x + s * .16, .8, .06), .05, .05, 0) for x, s in ((-.75, 1), (-.28, -1), (.28, 1), (.75, -1))]; pf(k, SCH, (0, .85, -.12), 1.6, .4, .16, .08, 0, 2, .22, None, HOLZD); bx(k, T, (0, .76, .1), (1.56, .05, .03))
    weide(k, (1.05, 0, -.75), .9); [fass(k, (x, 0, z), .9) for x, z in ((.85, .4), (1.05, .55))]; ross22(k, (.6, 0, .95), 1.2, 0xb98a58, .85); mast(k, (-1.25, 0, .75), 1.5, .46, .32)
def fhome_22_1_c(k):                                                    # c: Müllerhaus am Bach: Blockhaus im Winkel, Schindelwalm, Mühlrad, Säcke
    bod(k, 2.9, 2.9, GND); haus(k, (-.3, 0, -.75), 1.7, .85, .95, 1.0, 0, SCH, HOLZ, None, 4); haus(k, (.1, 0, .1), .95, .8, .85, .8, PI / 2, SCH, HOLZ2, None, 4); tuer22(k, (.1, 0, .62), .32, .56); laden(k, (-.75, .36, -.23)); laden(k, (.1, .92, .64), .14, .18)
    wasser(k, (1.12, 0, 0), .42, 2.4, 0x4f8fa8, 0x86c0d0, .05)
    with k.at((.95, .42, -.6)):
        for q in (-.07, .07): lat(k, [(.42, 0), (.42, .035)], HOLZD, 12, (q, 0, 0), rz=-PI / 2)
        [k.box(HOLZ, (0, math.cos(a) * .42, math.sin(a) * .42), (.2, .03, .14), (a, 0, 0), b=0) for a in [i / 10 * TAU for i in range(10)]]; k.rod(IRON, (-.3, 0, 0), (.16, 0, 0), .035, 6)
    [sck(k, (x, 0, z), .9) for x, z in ((-.55, .55), (-.75, .65), (-.6, .8))]; weide(k, (-1.05, 0, .95), .7); mast(k, (-1.2, 0, .1), 1.4, .46, .32)
def buerger(k, p, w, h, d, c=WEISS, S=ZGL, at=.42, ry=0):
    """Bürgerhaus mit Attika: verputzt, Gesimse, dahinter flaches Ziegeldach"""
    with k.at(p, ry): bx(k, FELD, (0, 0, 0), (w + .08, .12, d + .08)); bx(k, c, (0, .12, 0), (w, h - .12, d)); bx(k, KREIDE, (0, h * .5, 0), (w + .07, .06, d + .07)); [bx(k, KREIDE, (x * (w / 2 - .02), .1, z * (d / 2 - .02)), (.13, h - .1, .13)) for x in (1, -1) for z in (1, -1)]; attika(k, w, d, h, at, WEISS, 'vhlr', T); wf(k, S, (0, h + .06, 0), w - .28, d - .28, .36, .02, 0, 3, .24)
def fhome_22_2(k):                                                      # a: Bürgerhaus mit Attika, Arkade im Erdgeschoss, bemalten Läden
    bod(k, 2.95, 2.95, GND); buerger(k, (0, 0, -.5), 2.0, 1.6, 1.4, 0xf0d9a8); arkade(k, (0, .05, .2), 1.85, .72, 4, 0, KREIDE); tuer22(k, (-.23, .0, .2), .28, .5, 0, HOLZ2, T); [laden(k, (x, 1.0, .2), .19, .3, 0, T, KREIDE, True) for x in (-.62, 0, .62)]; [laden(k, (x, y, -1.2), .17, .26, PI, T, KREIDE) for x in (-.5, .5) for y in (.4, 1.0)]
    pfl(k, (0, 0, .85), 2.1, .8, STEIN, FELD); lamp22(k, (1.1, 0, .7), .9); [fass(k, (x, 0, z), .85) for x, z in ((-1.1, .55), (-1.15, .8))]; mast(k, (-1.2, 0, 1.1), 1.5, .5, .34)
def fhome_22_2_b(k):                                                    # b: städtischer Dwór mit Säulenvorbau, Kamin, Gartenbeeten
    bod(k, 2.95, 2.95, GND); dwor(k, (0, 0, -.65), 2.2, .95, 1.15, 1.05, ZGL, True, STREIF, .95); tuer22(k, (0, .12, -.07), .34, .62, 0, HOLZ2, T); [laden(k, (x, .46, -.07), .19, .27, kasten=True) for x in (-.78, .78)]; [laden(k, (e * 1.1, .46, -.65), .19, .27, e * PI / 2) for e in (1, -1)]; [chimney(k, (x, 1.45, -.75), .55, ZIEG, .18) for x in (-.55, .55)]; [laden(k, (x, .46, -1.225), .19, .27, PI) for x in (-.6, .6)]
    [beet(k, (e * .92, 0, .92), .75, .4, 4, 0, (0xd86bb0, 0x7fae4a, 0xf2b705, 0xe4572e), STEIN) for e in (1, -1)]; mast(k, (-1.25, 0, .4), 1.5, .5, .34)
def fhome_22_2_c(k):                                                    # c: Backsteinhaus mit Staffelgiebel nach vorn, Erker, Ausleger der Zunft
    bod(k, 2.95, 2.95, GND); w, d, h = 1.55, 1.7, 1.35; ziegelbau(k, (-.15, 0, -.45), w, h, d, ZIEG, 0, .14, True, True, 14)
    with k.at((-.15, h, -.45)):
        rf(k, ZGL, (0, 0, 0), d - .16, w, 1.1, .04, PI / 2, 5, .22, STREIF, None, .0)
        for z in (d / 2 - .06, -d / 2 + .06):
            for i in range(5): v = w * (1 - i / 5) ; bx(k, tint(ZIEG, 1 + .03 * (i % 2)), (0, i * .26, z), (v, .27, .14)); [bx(k, STEIN, (e * (v / 2 - .05), i * .26 + .27, z), (.16, .045, .18)) for e in (1, -1)]
            k.ball(GOLD, (0, 1.42, z), .06, 0)
        [disc(k, WEISS, (x, y, d / 2 + .012), .09, 8) for x, y in ((-.3, .24), (.3, .24))]; laden(k, (0, .5, d / 2 + .01), .17, .26, 0, T, KREIDE)
    tuer22(k, (-.4, 0, .4), .32, .58, 0, HOLZ2, T, True); laden(k, (.25, .36, .4), .2, .26, 0, T, KREIDE, True); [laden(k, (x, .92, .4), .17, .24, 0, T, KREIDE) for x in (-.5, .2)]; [laden(k, (-.15 + x, .8, -1.3), .17, .24, PI, T, KREIDE) for x in (-.35, .35)]; k.rod(IRON, (.6, 1.1, .4), (.6, 1.1, .75), .015, 4); rng(k, GOLD, (.6, .93, .62), .1, .03, 9); k.rod(IRON, (.6, 1.1, .64), (.6, 1.02, .64), .008, 3); [ballen(k, (x, 0, z), 1.) for x, z in ((.95, .35), (1.0, .65))]; birke(k, (1.05, 0, -.8), .85); lamp22(k, (-1.15, 0, .75), .9); mast(k, (1.2, 0, 1.0), 1.4, .46, .32)
# ====================================================================== Volksbau: Folwark
def uniq_22(k):                                                         # Folwark: Gutshof eines Magnaten mit Kornspeicher, Gestüt, Kornfeld, Ziehbrunnen, Storchennest und Husarenflügeln vor dem Tor
    bod(k, 4.45, 4.45, GND, 22); dwor(k, (-.55, 0, -1.3), 2.3, 1.0, 1.15, 1.15, SCH, True, STREIF, .95); tuer22(k, (-.55, .12, -.72), .36, .64, 0, HOLZ2, T); [laden(k, (-.55 + x, .48, -.72), .2, .28, kasten=True) for x in (-.82, .82)]; [laden(k, (-.55 + x, .48, -1.88), .2, .28, PI) for x in (-.6, .6)]; [chimney(k, (-.55 + x, 1.55, -1.4), .6, ZIEG, .2) for x in (-.6, .6)]
    with k.at((-.55, 2.12, -1.3)): bx(k, WEISS, (0, -.1, 0), (.32, .28, .32)); zwiebel(k, (0, .18, 0), .21, .6, KUPF, KUPF2, 8, 'fahne')
    with k.at((1.45, 0, -1.15)):                                        # Kornspeicher mit Laubengang
        block(k, (0, 0, 0), 1.05, .72, 1.25, 0, HOLZ); bx(k, WEISS, (0, .72, -.1), (1.0, .5, 1.0)); bx(k, HOLZ2, (0, .7, .05), (1.2, .06, 1.45)); [bx(k, HOLZ2, (x, .76, .7), (.06, .48, .06)) for x in (-.55, 0, .55)]; [bx(k, T, (-.5 + i * .2, .78, .72), (.13, .18, .025)) for i in range(6)]; bx(k, HOLZ, (0, .97, .72), (1.16, .045, .05)); rf(k, SCH, (0, 1.22, .02), 1.3, 1.05, .95, .12, PI / 2, 5, .24, STREIF, HOLZD, .08); giebel(k, (0, 1.22, -.02), 1.18, 1.05, .9, HOLZ2, PI / 2); tuer22(k, (0, 0, .67), .36, .54); laden(k, (0, .84, .4), .16, .24)
    with k.at((-1.75, 0, .55), PI / 2):                                 # Stall, Front nach innen
        bx(k, FELD, (0, 0, 0), (1.75, .1, .66)); block(k, (0, 0, 0), 1.65, .78, .56, 0, HOLZ2); boxen(k, (0, .0, .33), 3, 1.5, .62, (0x8a5a34, 0xe8e0d0, 0x3a2a22), HOLZ, KREIDE, HOLZD); giebel(k, (0, .78, 0), 1.7, .62, .5, HOLZ2); rf(k, STR, (0, .76, 0), 1.65, .6, .55, .1, 0, 3, .26, STREIF, HOLZD, .1)
    feld22(k, (1.35, 0, 1.35), 1.35, .95); zaun22(k, (.6, 1.95), (2.05, 1.95), .28); zaun22(k, (2.05, .8), (2.05, 1.95), .28); brunnen22(k, (.95, 0, .3), .78, 0); nest(k, (2.0, 0, .3), 1.65, .9); husarflug(k, (-1.05, 0, 1.55), .25, 1.05); ross22(k, (-.3, 0, .95), .7, 0xd8c3a0, 1.); lt(k, (.05, 0, .8), -.8)
    karre(k, (.05, 0, 1.7), .15, 'hay', HOLZ2); [sck(k, (x, 0, z), .95) for x, z in ((.75, -.35), (.62, -.2))]; [mast(k, (e * .98 - .55, 0, -.1), 1.7, .55, .38) for e in (1, -1)]; k.mark('spots', (-.4, 0, 2.05), PI)
# ====================================================================== Höfe (3 × 3)
def n22_barracks_0(k):                                                  # Lager des Aufgebots: Blockhalle mit Strohdach, Palisade, Übungsplatz, Kopien und Berdysche
    bod(k, 4.45, 4.45, GND); haus(k, (0, 0, -1.35), 3.3, .88, 1.15, .95, 0, STR, HOLZ2, STREIF, 4); [tuer22(k, (x, 0, -.73), .34, .58) for x in (-.85, .85)]; [laden(k, (x, .36, -.73), .17, .22) for x in (-1.4, 0, 1.4)]
    sand(k, (0, 0, .55), 2.6, 1.5); lanzen22(k, (-1.75, 0, .0), .4, 4, .7); stand_(k, (1.7, 0, .05), -.3, .7, 'axe', 3, HOLZ2); pal22(k, (-2.05, .7), (-2.05, 1.95), .6); pal22(k, (2.05, .7), (2.05, 1.95), .6); [dummy22(k, (x, 0, .75), r) for x, r in ((-.75, .3), (.75, -.3))]; [lt(k, (x, 0, 1.25), PI + r) for x, r in ((-.7, .2), (.6, -.3))]
    [mast(k, (e * 1.6, 0, 1.75), 1.6, .6, .4) for e in (1, -1)]; k.mark('spots', (0, 0, 1.3), PI)
def dummy22(k, p, ry=0):
    """Strohpuppe mit Schild in Spielerfarbe"""
    with k.at(p, ry): k.rod(HOLZ2, (0, 0, 0), (0, .4, 0), .035, 5); lat(k, [(.08, .3), (.13, .42), (.1, .56), (.05, .6)], [0xd2ae58, 0xc09c48, 0xd2ae58], 7); k.ball(0xd2ae58, (0, .68, 0), .07, 0); k.rod(HOLZ2, (-.24, .5, 0), (.24, .5, 0), .025, 4); rng(k, WEISS, (-.14, .42, .1), .11, .025, 9); disc(k, T, (-.14, .42, .13), .085, 9)
def n22_barracks_1(k):                                                  # Zeughaus der Haiduken: Backsteinhalle mit Attika, zwei Ecktürme, Kanone, Musketenständer
    bod(k, 4.45, 4.45, GND); ziegelbau(k, (0, 0, -1.35), 2.8, 1.3, 1.25, ZIEG)
    with k.at((0, 0, -1.35)): attika(k, 2.8, 1.25, 1.3, .36, WEISS, 'vhlr', T); wf(k, ZGL, (0, 1.36, 0), 2.5, .95, .4, .02, 0, 3, .25)
    [(rturm(k, (e * 1.65, 0, -1.2), .4, 1.85, ZIEG, 10, False), cf(k, SCH, (e * 1.65, 1.85, -1.2), .56, .95, 10, 3, lambda i, j: j == 0)) for e in (1, -1)]; tuer22(k, (0, 0, -.72), .48, .78, 0, HOLZ2, T, True); [laden(k, (x, .55, -.72), .2, .3, 0, T, KREIDE) for x in (-.85, .85)]; [hang(k, (x, 1.2, -.68), .26, .5) for x in (-.42, .42)]
    pfl(k, (0, 0, .45), 3.0, 1.7, STEIN, FELD); kanone22(k, (1.25, 0, .5), -.4); ball22(k, (1.65, 0, .95)); lanzen22(k, (-1.55, 0, .1), .2, 4, .7); [lt(k, (x, 0, .75), 0, T) for x in (-.8, -.4, 0, .4)]; [bx(k, HOLZD, (x + .1, .05, .82), (.02, .55, .02)) for x in (-.8, -.4, 0, .4)]; [mast(k, (e * 1.95, 0, 1.6), 1.7, .6, .42) for e in (1, -1)]; k.mark('spots', (0, 0, 1.75), PI)
def ball22(k, p): [k.ball(0x4a4f57, (p[0] + x * .07, .07 + y * .1, p[2] + z * .07), .07, 0) for x, y, z in ((-1, 0, -.8), (1, 0, -.8), (0, 0, 1), (0, 1, -.1))]
def n22_range_0(k):                                                     # Schießplatz: Erdwall mit Scheiben, Blockhütte der Schützen, Bogenständer, Weiden
    bod(k, 4.45, 4.45, GND); stumpf(k, 0x7d8a48, (0, 0, -1.75), 4.0, .85, 3.5, .3, .55); [target(k, (x, .05, -1.15), 0, 1.0) for x in (-1.5, -.75, 0)]; [hayb(k, (x, 0, -.95), .1) for x in (-1.12, -.38)]
    haus(k, (1.3, 0, -.65), 1.2, .72, .95, .85, PI / 2, STR, HOLZ, STREIF, 4); tuer22(k, (.78, 0, -.65), .3, .54, -PI / 2); stand_(k, (-1.55, 0, .75), .3, .8, 'bow', 4, HOLZ2); fence22(k, (-.95, .35), (.35, .35)); [lt(k, (x, 0, .75), PI) for x in (-.7, .1)]; [fass(k, (x, 0, z), .85) for x, z in ((1.3, .5), (1.5, .7))]; weide(k, (-1.8, 0, 1.6), .8); [mast(k, (e * 1.95, 0, .2), 1.5, .55, .38) for e in (-1,)]; mast(k, (1.7, 0, 1.6), 1.5, .55, .38); k.mark('spots', (0, 0, 1.8), PI)
def fence22(k, a, b): rail(k, a, b, HOLZ2, .36)
def n22_range_1(k):                                                     # Schützengilde: Schießhaus mit Arkaden und Attika, Bahnen mit Hahn auf der Stange (Kurkowe)
    bod(k, 4.45, 4.45, GND); wall22(k, (-2.0, -1.95), (2.0, -1.95), .95); [target(k, (x, 0, -1.5), 0, 1.05) for x in (-1.4, -.5)]; k.rod(HOLZ2, (.35, 0, -1.4), (.35, 1.75, -1.4), .035, 5); hahn(k, (.35, 1.75, -1.4), 1.)
    with k.at((-.35, 0, .55)): bx(k, WEISS, (0, 0, 0), (2.7, 1.0, .7)); arkade(k, (0, 0, .35), 2.5, .78, 5); attika(k, 2.7, .7, 1.0, .32, WEISS, 'vhlr', T); wf(k, ZGL, (0, 1.05, 0), 2.45, .45, .26, .02, 0, 2, .25); [hang(k, (x, .95, .42), .22, .32) for x in (-.5, .5)]
    rturm(k, (1.6, 0, -.6), .45, 2.0, ZIEG, 10, False); cf(k, SCH, (1.6, 2.0, -.6), .62, .95, 10, 3, lambda i, j: j == 0); mast(k, (1.75, 0, 1.0), 1.6, .5, .36); stand_(k, (-1.4, 0, 1.6), .2, .8, 'bow', 4, HOLZ2); [lt(k, (x, 0, 1.5), PI, c) for x, c in ((-.2, T), (.3, 0x3f6f5a))]; k.mark('spots', (0, 0, 1.8), PI)
def hahn(k, p, s=1.):
    """Schützenhahn aus Holz"""
    with k.at(p, 0, s): k.blob(ROT, (0, .1, 0), (.12, .1, .06), 0, 0); k.blob(GELB, (.12, .22, 0), (.05, .07, .04), 0, 0); k.cone(ROT, (.13, .27, 0), .03, .07, 4); [k.add([(-.08, .1, 0), (-.28, .14 + i * .1, 0), (-.24, .22 + i * .1, 0), (-.06, .16, 0)], [(0, 1, 2, 3), (3, 2, 1, 0)], c) for i, c in enumerate((GRUEN, GELB, BLAU))]
def wall22(k, a, b, h=.6, d=.24, kappe=True):
    """Hofmauer aus Backstein auf Feldstein mit Schindelkappe"""
    L = math.dist(a, b); r = math.atan2(-(b[1] - a[1]), b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), r): bx(k, FELD, (0, 0, 0), (L, .16, d + .06)); bx(k, ZIEG, (0, .16, 0), (L, h - .16, d)); [pl(k, mix(ZIEG, ZIEG2, k.R(.3, 1)), (k.R(-.46, .46) * L, k.R(.18, h - .1), e * d / 2), (.15, .055, .012), 0 if e > 0 else PI) for _ in range(int(L * 4)) for e in (1, -1)]; kappe and [k.add([(-L / 2, h - .02, e * (d / 2 + .07)), (L / 2, h - .02, e * (d / 2 + .07)), (L / 2, h + .13, 0), (-L / 2, h + .13, 0)], [(0, 1, 2, 3) if e > 0 else (3, 2, 1, 0)], SCH[0]) for e in (1, -1)]
def n22_stable_0(k):                                                    # Gestüt: offener Strohdachstall, Koppel aus Stangen, Pferde mit Schabracken, Heu
    bod(k, 4.45, 4.45, GND); scheune(k, (0, 0, -1.45), 3.3, .85, .95); [bx(k, HOLZ, (x, .3, -1.0), (.06, .4, .6)) for x in (-.85, .85)]; [ross22(k, (x, 0, -1.25), r, c) for x, r, c in ((-1.2, .15, 0x6a4226), (.45, -.2, 0xd8c3a0))]; [hayb(k, (x, 0, -1.4), .3) for x in (1.2, 1.45)]
    for a, b in (((-2.0, -.75), (-2.0, 1.85)), ((2.0, -.75), (2.0, 1.85)), ((-2.0, 1.85), (-.55, 1.85)), ((.55, 1.85), (2.0, 1.85))): fence22(k, a, b)
    [ross22(k, (x, 0, z), r, c) for x, z, r, c in ((-1.0, .5, .6, 0x8a5a34), (.8, .75, -.7, 0xe8e0d0), (1.2, -.15, 2.3, 0x3a2a22))]; trough(k, (-.2, 0, -.3), 0, .9, HOLZ2); nest(k, (-1.8, 0, -.45), 1.5, .85); lt(k, (.1, 0, 1.0), 1.); [mast(k, (e * 2.0, 0, 1.85), 1.6, .5, .36) for e in (1, -1)]; k.mark('spots', (0, 0, 2.0), PI)
def n22_stable_1(k):                                                    # Hof der Flügelhusaren: Marstall mit gebrochenem Dach und Boxen, Ständer mit Flügeln und Kopien
    bod(k, 4.45, 4.45, GND); bx(k, FELD, (0, 0, -1.4), (3.75, .12, 1.25)); bx(k, WEISS, (0, .12, -1.4), (3.65, .9, 1.15)); lamany(k, (0, 1.02, -1.4), 3.65, 1.15, 1.05, SCH, STREIF); boxen(k, (0, .0, -.82), 4, 3.3, .8, (0x8a5a34, 0xe8e0d0, None, 0x3a2a22), HOLZ2, HOLZ, HOLZD); [bx(k, KREIDE, (x, .05, -.8), (.12, .95, .12)) for x in (-1.72, -.83, 0, .83, 1.72)]
    with k.at((0, 2.1, -1.4)): bx(k, WEISS, (0, -.12, 0), (.36, .3, .36)); zwiebel(k, (0, .18, 0), .24, .62, KUPF, KUPF2, 8, 'fahne')
    pfl(k, (0, 0, .3), 2.8, 1.5, STEIN, FELD); [husarflug(k, (x, 0, .0), 0, 1.0) for x in (-1.6,)]; lanzen22(k, (1.6, 0, -.05), -.2, 4, .7); ross22(k, (.35, 0, .55), .5, 0xd8c3a0, 1.05); lt(k, (-.05, 0, .75), .9); trough(k, (-1.55, 0, 1.0), PI / 2, .8, HOLZ2); brunnen22(k, (1.6, 0, 1.5), .75, -PI / 2); [wall22(k, a, b, .5, .2) for a, b in (((-2.05, .6), (-2.05, 1.95)), ((2.05, .6), (2.05, 1.95)))]; [mast(k, (e * 1.1, 0, 1.75), 1.7, .55, .38) for e in (1, -1)]; k.mark('spots', (0, 0, 1.75), PI)
def n22_market_0(k):                                                    # Jahrmarkt: Buden mit gestreiften Dächern, Getreide, Honig, Felle, Bernstein, Töpferware
    bod(k, 4.45, 4.45, GND); [ziehstand(k, (x, 0, -1.35), 1) for x in (-1.35, 0)]
    with k.at((1.35, 0, -1.35)): [k.rod(HOLZ2, (x, 0, z), (x, .85 if z < 0 else .7, z), .025, 4) for x in (-.42, .42) for z in (-.2, .3)]; bx(k, HOLZ, (0, .28, .08), (.9, .05, .4)); awn(k, (0, .86, -.24), 1.0, .62, .17, 5); [lat(k, [(.05, .33), (.065, .4), (.05, .45)], 0xe0962c, 7, (x, 0, .1)) for x in (-.32, -.18, -.04)]; [k.ball(0xf0a030, (.15 + i * .08, .36, .08 + (i % 2) * .08), .03, 0) for i in range(4)]; lt(k, (0, 0, -.16), 0, 0x3f6f5a, .95)
    karre(k, (-.95, 0, .55), .2, 'hay', HOLZ2); [garbe(k, (x, 0, z)) for x, z in ((-1.75, .5), (-1.6, .7))]; [sck(k, (x, 0, z), 1.) for x, z in ((.6, .4), (.8, .55), (.62, .68))]; [k.blob(c, (1.5, .1 + i * .06, .5), (.26, .05, .18), 0, .1) for i, c in enumerate((0x7a5434, 0x9a7650, 0x5a4030))]; [topf(k, (x, 0, z), 1., TERRA, 0xe9dcc0, i % 3) for i, (x, z) in enumerate(((1.2, 1.15), (1.4, 1.2), (1.6, 1.1), (1.3, 1.4)))]
    [gans(k, (x, 0, z), r) for x, z, r in ((-.2, 1.5, .4), (.0, 1.7, 1.2), (-.4, 1.75, -.4))]; [lt(k, (x, 0, z), PI, c) for x, z, c in ((-1.2, -.6, T), (.2, -.55, 0x8a3a5a), (1.4, -.55, T))]; [mast(k, (e * 2.0, 0, -.5), 1.7, .62, .42) for e in (1, -1)]; k.mark('spots', (0, 0, 1.2), PI)
def n22_market_1(k):                                                    # Tuchhalle: Arkadenhalle mit Attika, Waage, Getreidefuhre, Stände
    bod(k, 4.45, 4.45, GND); bx(k, STEIN, (0, 0, -1.4), (3.75, .1, 1.35)); bx(k, 0xf0d9a8, (0, .1, -1.4), (3.6, 1.2, 1.2)); arkade(k, (0, .1, -.8), 3.45, .85, 7)
    with k.at((0, 0, -1.4)): attika(k, 3.62, 1.22, 1.3, .42, WEISS, 'vhlr', T); wf(k, ZGL, (0, 1.36, 0), 3.3, .92, .45, .02, 0, 3, .25); bx(k, KREIDE, (0, 1.7, .52), (.5, .5, .12)); rng(k, GOLD, (0, 1.96, .58), .15, .03, 10); disc(k, T, (0, 1.96, .615), .12, 10)
    pfl(k, (0, 0, .5), 3.4, 1.8, STEIN, FELD); [ziehstand(k, (x, 0, .25), 1) for x in (-1.45, 1.45)]
    with k.at((.35, 0, .5)): k.rod(HOLZ2, (0, 0, 0), (0, .8, 0), .035, 5); k.rod(IRON, (-.35, .76, .04), (.35, .84, .04), .018, 4); [(k.rod(ROPE, (x, y, .04), (x, y - .4, .04), .006, 3), k.cyl(BRONZE, (x, y - .42, .04), .11, .02, 8)) for x, y in ((-.35, .76), (.35, .84))]; sck(k, (-.35, .36, .04), .6)
    karre(k, (-.45, 0, 1.45), .3, (0xd9b04a, 0xe3bf5c), HOLZ2); [ballen(k, (x, 0, 1.4), 1.) for x in (.9, 1.2)]; [lt(k, (x, 0, z), r, c) for x, z, r, c in ((0, .15, 0, 0x3f6f5a), (.75, .75, 3., T))]; [mast(k, (e * 2.0, 0, -.55), 1.8, .62, .42) for e in (1, -1)]; k.mark('spots', (0, 0, 1.6), PI)
def n22_temple_0(k):                                                    # Kräuterhof: Blockhaus der Kräuterfrau, Beete, Kessel, Bildstock, Bienen
    bod(k, 4.45, 4.45, GND); haus(k, (.7, 0, -1.2), 2.0, .88, 1.1, 1.0, 0, STR, HOLZ, STREIF, 4); tuer22(k, (.45, 0, -.6), .34, .58); laden(k, (1.15, .34, -.6)); heil(k, (.45, .98, -.46), .12); kapliczka(k, (-1.35, 0, -1.25))
    beet(k, (-1.2, 0, .45), 1.1, .6, 5, 0, (0x8e6bd8, 0x7fae4a, 0xf2b705, 0x5f9440), HOLZ2); beet(k, (1.2, 0, .45), 1.1, .6, 5, 0, (0xd34a7a, 0x7fae4a, 0xf2b705), HOLZ2); kessel(k, (0, 0, .4), .95); bienen(k, (1.65, 0, 1.45), 1., -.4); birke(k, (-1.7, 0, 1.55), .95); [topf(k, (x, 0, 1.3), .9, TERRA, None, 1) for x in (-.6, -.42)]; lt(k, (.35, 0, .95), PI, 0x7a4a7a); mast(k, (-1.95, 0, -.4), 1.5, .5, .36); mast(k, (1.95, 0, -.3), 1.5, .5, .36); k.mark('spots', (0, 0, 1.9), PI)
def kapliczka(k, p, s=1.):
    """Bildstock am Weg: Pfosten, Schrein mit Dach, Lichtlein, Blumen"""
    with k.at(p, 0, s): bx(k, FELD, (0, 0, 0), (.4, .12, .4)); bx(k, WEISS, (0, .12, 0), (.26, .7, .26)); bx(k, KREIDE, (0, .8, 0), (.42, .06, .4)); bx(k, WEISS, (0, .86, 0), (.36, .4, .34)); qd(k, BLAU, (0, .9, .175), (.22, .3)); k.ball(GLOW, (0, .98, .19), .035, 0, m='g'); k.gablewall(WEISS, (0, 1.26, 0), .38, .22, .34); rf(k, SCH, (0, 1.26, 0), .34, .38, .24, .07, PI / 2, 2, .16, None, None, .04); kreuz(k, (0, 1.5, 0), .9); [k.ball(c, (x, .16, .2), .045, 0) for x, c in ((-.12, 0xe4572e), (0, 0xf2b705), (.12, 0xd86bb0))]
def n22_temple_1(k):                                                    # Holzkirche als Haus der Heilung mit Zwiebelhauben: Blockbau, umlaufender Laubengang (Soboty), Glockenturm mit Überkragung, Dachreiter, Friedhofszaun, Linden
    bod(k, 4.45, 4.45, GND, 22); bx(k, FELD, (0, 0, -.35), (2.7, .14, 3.1)); block(k, (0, .1, -.55), 1.55, 1.25, 1.9, 0, HOLZ, .13, False); block(k, (0, .1, -1.75), 1.0, 1.0, .75, 0, HOLZ, .13, False)
    for w, z0, z1, y in ((2.35, -1.75, .55, .92),):                     # Laubengang mit Pultdach auf Pfosten
        for e in (1, -1):
            slope(k, *(((e * w / 2 * 1.06, .62, z0 if e > 0 else z1), (e * w / 2 * 1.06, .62, z1 if e > 0 else z0), (e * .8, 1.02, z1 if e > 0 else z0), (e * .8, 1.02, z0 if e > 0 else z1))[i] for i in ((1, 0, 3, 2))), SCH, 3, 9, wide=.02)
            for i in range(6): z = z0 + .08 + (z1 - z0 - .16) * i / 5; bx(k, HOLZ2, (e * w / 2 * .98, .12, z), (.07, .54, .07)); i < 5 and [k.beam(HOLZ2, (e * w / 2 * .98, .45, z + (.03 if q > 0 else (z1 - z0 - .16) / 5 - .03)), (e * w / 2 * .98, .62, z + (z1 - z0 - .16) / 5 * (.5 - q * .12)), .045, .045, 0) for q in (1, -1)]
            bx(k, HOLZ2, (e * w / 2 * .98, .28, (z0 + z1) / 2), (.045, .05, z1 - z0 - .1)); [laden(k, (e * .82, 1.08, z), .16, .22, e * PI / 2) for z in (-1.1, -.55, 0)]
    rf(k, SCH, (0, 1.33, -.55), 1.95, 1.6, 1.3, .16, PI / 2, 6, .22, STREIF, HOLZD, .06); giebel(k, (0, 1.33, -.55), 1.98, 1.6, 1.24, HOLZ2, PI / 2); rf(k, SCH, (0, 1.08, -1.75), .85, 1.05, .9, .12, PI / 2, 4, .22, None, HOLZD, .08); giebel(k, (0, 1.08, -1.75), .84, 1.05, .86, HOLZ2, PI / 2)
    with k.at((0, 2.55, -.85)): bx(k, HOLZ, (0, 0, 0), (.36, .3, .36)); zwiebel(k, (0, .3, 0), .24, .72, KUPF, KUPF2, 8)
    with k.at((0, 0, .95)):                                             # Glockenturm
        block(k, (0, 0, 0), 1.12, .7, 1.05, 0, HOLZ); stumpf(k, HOLZ2, (0, .7, 0), 1.14, 1.08, .92, .88, 1.35)
        for e, (a, t) in enumerate(((0, .54), (PI / 2, .57), (PI, .54), (-PI / 2, .57))):
            with k.at((0, .7, 0), a): [k.beam(tint(HOLZ, .9), (x, .0, t + .005), (x * .8, 1.34, t - .1), .035, .03, 0) for x in (-.5, -.25, 0, .25, .5)]
        bx(k, HOLZD, (0, 2.02, 0), (1.2, .08, 1.16)); bx(k, HOLZ, (0, 2.1, 0), (1.14, .5, 1.1)); [pl(k, HOLZ2, (x * .19, 2.1, .55 * e), (.03, .48, .02), 0 if e > 0 else PI) for x in range(-2, 3) for e in (1, -1)]
        for a, t in ((0, .55), (PI / 2, .57), (PI, .55), (-PI / 2, .57)):
            with k.at((0, 2.2, 0), a): [(qd(k, GLOW if a in (0,) else HOLZD, (x, .02, t + .024), (.15, .26), 'g' if a == 0 else 'v'), pl(k, WEISS, (x, -.03, t + .0), (.2, .04, .04))) for x in (-.24, .24)]
        k.ball(BRONZE, (0, 2.3, .59), .07, 1); stumpf(k, SCH[0], (0, 2.6, 0), 1.4, 1.36, .62, .62, .34); lat(k, [(.32, 2.9), (.3, 3.12)], WEISS, 8, ph=PI / 8); zwiebel(k, (0, 3.12, 0), .36, 1.1, KUPF, KUPF2, 10)
        tuer22(k, (0, 0, .57), .42, .56, 0, HOLZ2, T); rf(k, SCH, (0, .74, .66), .34, .62, .34, .06, PI / 2, 2, .2, None, HOLZ, .04); [bx(k, HOLZ2, (e * .3, 0, .82), (.06, .74, .06)) for e in (1, -1)]
    heil(k, (0, 1.42, 1.44), .13); [beet(k, (e * 1.35, 0, 1.6), 1.0, .5, 4, 0, (0x8e6bd8, 0x7fae4a, 0xf2b705), HOLZ2) for e in (1, -1)]; kessel(k, (.75, 0, 1.15), .85); [birke(k, (e * 1.85, 0, .85), .95) for e in (1, -1)]; weide(k, (-1.85, 0, -1.6), .85); [(bx(k, HOLZ2, (x, 0, z), (.05, .42, .05)), bx(k, HOLZ2, (x, .26, z), (.22, .05, .05))) for x, z in ((1.75, -.9), (1.95, -.5), (1.7, -.15))]; [mast(k, (e * .85, 0, 1.75), 1.5, .5, .36) for e in (1, -1)]; lt(k, (.0, 0, 1.75), PI, 0x4a4038); k.mark('spots', (0, 0, 1.95), PI)
def n22_siege_0(k):                                                     # Werkplatz der Artillerie: offene Scheune, Wurfgeschütz in Arbeit, Kanonenrohr, Räder, Balken
    bod(k, 4.45, 4.45, GND); scheune(k, (0, 0, -1.4), 3.5, 1.0, 1.0, SCH); brt(k, (-1.1, 0, -1.35), 5, .5, 1.0, 0, CUT, HOLZ); [rad(k, (x, .26, -1.05), .26, PI / 2 + .1, .2, HOLZD) for x in (.55, 1.1)]; k.rod(BRONZE, (.3, .12, -1.5), (1.4, .12, -1.5), .1, 8, .8); onager(k, (-.8, 0, .55), .35, 1.1); [k.rock(FELD, (x, 0, z), .16, 9) for x, z in ((.9, .4), (1.25, .6), (1.05, .78))]; kanone22(k, (1.45, 0, 1.45), -.5); ball22(k, (.8, 0, 1.55)); lg(k, (-.2, 0, 1.75), 1.1, .1, .2, HOLZ2); lt(k, (.35, 0, .95), .4); mast(k, (-1.95, 0, 1.5), 1.6, .55, .38); mast(k, (1.95, 0, .2), 1.6, .55, .38); k.mark('spots', (.2, 0, 1.0), PI)
# ====================================================================== kleine Bauten
def n22_tower_0(k):                                                     # Wachturm aus Holz: Blockunterbau, Streben, offene Plattform mit Schindelwalm, Leiter
    bod(k, 2.85, 2.85, GND); block(k, (0, 0, -.15), 1.25, .85, 1.25, 0, HOLZ); tuer22(k, (0, 0, .52), .3, .55); C = [(x * .5, z * .5 - .15) for x in (1, -1) for z in (1, -1)]
    [k.beam(HOLZ2, (x * 1.05, .85, z), (x, 2.95, z), .1, .1, 0) for x, z in C]; [k.beam(HOLZ, (a * .52, .9, z), (-a * .5, 1.85, z), .06, .05, 0) for a in (1, -1) for z in (.37, -.67)]; [k.beam(HOLZ, (x, .9, -.15 + a * .5), (x, 1.85, -.15 - a * .5), .06, .05, 0) for a in (1, -1) for x in (.52, -.52)]
    bx(k, HOLZ2, (0, 1.9, -.15), (1.45, .09, 1.45)); [bx(k, mix(HOLZ, HOLZ2, k.R()), (-.68 + i * .194, 2.0, e * .68 - .15), (.17, .36, .05)) for i in range(8) for e in (1, -1)]; [bx(k, mix(HOLZ, HOLZ2, k.R()), (e * .7, 2.0, -.8 + i * .186), (.05, .36, .165)) for i in range(8) for e in (1, -1)]; wf(k, SCH, (0, 2.95, -.15), 1.2, 1.2, .95, .22, 0, 4, .24, lambda u, j, i=0: j == 0); k.ball(GOLD, (0, 3.98, -.15), .06, 0); lt(k, (.1, 1.99, .1), .2); ladder(k, (.95, 0, .3), (.72, 1.95, .05))
    mast(k, (-1.05, 0, .8), 1.5, .46, .32); fass(k, (1.0, 0, .85), .9); k.mark('spots', (0, 0, 1.15), PI)
def n22_tower_1(k):                                                     # Basteiturm: runder Backsteinturm mit Maschikuli, Schießscharten und spitzem Helm
    bod(k, 2.85, 2.85, GND); rturm(k, (0, 0, -.1), .8, 2.75, ZIEG, 14, True, .3, 22); lat(k, [(.62, 2.75), (.6, 3.05)], WEISS, 12, (0, 0, -.1)); cf(k, SCH, (0, 3.03, -.1), .86, 1.15, 12, 4, lambda i, j: j == 0); k.rod(IRON, (0, 4.1, -.1), (0, 4.55, -.1), .016, 4); k.add([(0, 4.52, -.1), (.34, 4.47, -.1), (.24, 4.4, -.1), (.34, 4.33, -.1), (0, 4.28, -.1)], [(0, 1, 2, 3, 4), (4, 3, 2, 1, 0)], T, 't', jit=0)
    tuer22(k, (0, 0, .7), .36, .64, 0, HOLZ2, T, True); [laden(k, (0, y, .675), .15, .26, 0, T, KREIDE) for y in (1.2,)]; [slit(k, (math.sin(a) * .785, y, math.cos(a) * .785 - .1), a) for a, y in ((.9, 1.7), (-.9, 1.7), (0, 1.95), (.9, .9), (-.9, .9))]; [mast(k, (e * .98, 0, .9), 1.5, .45, .32) for e in (1, -1)]; ball22(k, (.6, 0, 1.05)); k.mark('spots', (0, 0, 1.2), PI)
def n22_arms_0(k):                                                      # Schmiede: Blockbau mit offener Front, gemauerte Esse, Amboss, Säbel und Kürass
    bod(k, 2.85, 2.85, GND); haus(k, (-.4, 0, -.75), 1.5, .86, .9, .8, 0, SCH, HOLZ2, STREIF, 4); qd(k, HOLZD, (-.55, .1, -.25), (.75, .58)); bx(k, HOLZ, (-.55, .66, -.24), (.9, .06, .06)); qd(k, EMBER, (-.5, .16, -.245), (.3, .18), 'g')
    with k.at((.8, 0, -.65)): ziegelbau(k, (0, 0, 0), .55, 1.0, .6, ZIEG, 0, .12, False, False, 8); stumpf(k, ZIEG2, (0, 1.0, 0), .55, .6, .28, .28, .4); bx(k, ZIEG, (0, 1.4, 0), (.26, .7, .26)); bx(k, STEIN, (0, 2.08, 0), (.34, .06, .34)); qd(k, 0x1f1612, (0, .3, .305), (.34, .34)); k.ball(EMBER, (0, .36, .3), .1, 0, .1, m='g'); k.mark('smoke', (0, 2.25, 0)); k.mark('fire', (0, .45, .34))
    bx(k, BARK, (.15, 0, .45), (.24, .24, .24)); bx(k, IRON, (.15, .24, .45), (.36, .08, .14)); k.cone(IRON, (.33, .28, .45), .045, .14, 5, (0, 0, -PI / 2)); stand_(k, (-.75, 0, .65), .1, .7, 'sword', 4, HOLZ2)
    with k.at((.95, 0, .75)): k.rod(HOLZ2, (0, 0, 0), (0, .5, 0), .03, 4); lat(k, [(.1, .28), (.12, .4), (.11, .52), (.05, .56)], STEEL, 8); k.ball(STEEL, (0, .64, 0), .065, 1); bx(k, GOLD, (0, .3, .1), (.03, .22, .02))
    lt(k, (.15, 0, .12), 0, 0x6a4a30); lat(k, [(.12, 0), (.14, .2)], HOLZ2, 8, (.55, 0, .3), cap=0x3f7f9a); mast(k, (-1.2, 0, .95), 1.4, .45, .32); k.mark('spots', (0, 0, 1.15), PI)
def n22_know_0(k):                                                      # Akademie: Hof mit gotischem Backstein und Sternkugel (Kopernikus), Treppengiebel, Bücher
    bod(k, 2.85, 2.85, GND); ziegelbau(k, (-.2, 0, -.6), 1.9, 1.05, 1.1, ZIEG, 0, .14, True, True, 10); rf(k, ZGL, (-.2, 1.05, -.6), 1.72, 1.1, .95, .06, 0, 5, .22, STREIF, None, .0)
    with k.at((-.2, 1.05, -.6)):
        for x in (-.9, .9):
            for i in range(4): v = 1.1 * (1 - i / 4.4); bx(k, ZIEG, (x, i * .27, 0), (.13, .28, v)); [bx(k, STEIN, (x, i * .27 + .28, e * (v / 2 - .05)), (.17, .04, .14)) for e in (1, -1)]
    tuer22(k, (-.2, 0, -.05), .34, .62, 0, HOLZ2, T, True); [laden(k, (-.2 + x, .42, -.05), .17, .3, 0, T, KREIDE) for x in (-.62, .62)]
    with k.at((.75, 0, .6)): lat(k, [(.16, 0), (.08, .1), (.07, .4), (.12, .46)], STEIN, 8); [ring3(k, (0, .72, 0), .24, a, b) for a, b in ((0, 0), (PI / 2, 0), (.5, .4))]; k.ball(GOLD, (0, .72, 0), .07, 1); k.rod(IRON, (0, .44, 0), (0, 1.0, 0), .012, 4)
    [bx(k, HOLZ2, (-.75, .3, .7), (.6, .05, .36))]; [bx(k, HOLZD, (-.75 + x, 0, .7), (.05, .3, .3)) for x in (-.24, .24)]; book(k, (-.75, .35, .7), .8, .1, .1); [bx(k, c, (-.55, .35 + i * .05, .62), (.16, .045, .12)) for i, c in enumerate((ROT, GRUEN, BLAU))]; lt(k, (-.75, 0, .35), 0, 0x3a3a4a); mast(k, (1.2, 0, -.2), 1.5, .45, .32); k.mark('spots', (0, 0, 1.2), PI)
def ring3(k, p, r, rx, rz, c=GOLD, n=12): 
    with k.at(p, 0, 1, rx, rz): k.tube(c, [(math.sin(i / n * TAU) * r, 0, math.cos(i / n * TAU) * r) for i in range(n + 1)], .014, 3)
def n22_castle_0(k):                                                    # Festung: Backsteinmauern mit runden Basteien, Torbau mit Attika, Wohnturm mit Helm, Hof
    bod(k, 6.0, 6.0, GND, 24); W = 2.6
    for a, b in (((-W, -W), (W, -W)), ((-W, -W), (-W, W)), ((W, -W), (W, W)), ((-W, W), (-.7, W)), ((.7, W), (W, W))):
        wall22(k, a, b, 1.05, .42, False); L = math.dist(a, b); n = round(L / .42); [bx(k, tint(ZIEG, k.R(.92, 1.08)), (a[0] + (b[0] - a[0]) * (i + .5) / n, 1.05, a[1] + (b[1] - a[1]) * (i + .5) / n), (.22, .2, .16) if a[1] == b[1] else (.16, .2, .22)) for i in range(n)]
    for x, z in ((-W, -W), (W, -W), (-W, W), (W, W)): rturm(k, (x * .97, 0, z * .97), .5, 1.75, ZIEG, 12, False, .25, 8); cf(k, SCH, (x * .97, 1.75, z * .97), .7, .95, 10, 3, lambda i, j: j == 0)
    for e in (1, -1): ziegelbau(k, (e * .88, 0, W - .02), .66, 1.9, .8, ZIEG, 0, .2, True, True, 6); bx(k, STEIN, (e * .88, 1.9, W - .02), (.8, .07, .94)); helm22(k, (e * .88, 1.97, W - .02), .72, 1.0)
    bx(k, ZIEG, (0, 1.15, W), (1.2, .4, .6)); arch22(k, (0, 1.15, W + .3), .5); 
    with k.at((0, 0, W)): attika(k, 1.15, .62, 1.55, .24, WEISS, 'vh', T, .7)
    ziegelbau(k, (0, 0, -.95), 2.5, 2.1, 1.7, ZIEG, 0, .25, True, True, 26)
    with k.at((0, 0, -.95)): attika(k, 2.52, 1.72, 2.1, .44, WEISS, 'vhlr', T); wf(k, ZGL, (0, 2.16, 0), 2.2, 1.4, .55, .02, 0, 3, .25); bx(k, WEISS, (0, 2.3, -.2), (.85, 1.0, .85)); bx(k, STEIN, (0, 3.3, -.2), (.98, .07, .98)); helm22(k, (0, 3.37, -.2), .88, 1.35); laden(k, (0, 2.75, .23), .2, .3, 0, T, KREIDE)
    tuer22(k, (0, 0, -.1), .48, .85, 0, HOLZ2, T, True); [laden(k, (x, y, -.1), .2, .32, 0, T, KREIDE) for x in (-.8, .8) for y in (.6, 1.35)]; hang(k, (0, 1.85, -.05), .45, .6); [hang(k, (e * .88, 1.55, W + .42), .3, .6) for e in (1, -1)]; pfl(k, (0, 0, 1.05), 1.8, 2.0, STEIN, FELD); brunnen22(k, (1.6, 0, .9), .8, PI); kanone22(k, (-1.5, 0, 1.1), .4); ball22(k, (-1.1, 0, 1.5)); [lt(k, (e * .5, 0, 2.0), 0) for e in (1, -1)]; [mast(k, (e * 1.9, 0, .1), 1.9, .6, .4) for e in (1, -1)]; k.mark('spots', (0, 0, 2.75), PI)
def arch22(k, p, r, c=STEIN, n=9, w=.09):
    """Steinbogen über einem Durchgang, Blick +z; p = Mitte der Unterkante des Sturzes"""
    x, y, z = p; [bx(k, tint(c, k.R(.94, 1.06)), (x + math.cos(a) * r, y + math.sin(a) * r * .5 - .04, z), (.13, .1, w), (0, 0, a - PI / 2)) for a in [(i + .5) / n * PI for i in range(n)]]
def n22_store_0(k):                                                     # Kornspeicher (Spichlerz): zweigeschossig mit Laubengang und Schindelwalm, Säcke, Karren
    bod(k, 4.4, 2.9, GND); block(k, (-.7, 0, -.6), 2.0, .8, 1.05, 0, HOLZ); bx(k, WEISS, (-.7, .8, -.72), (1.95, .6, .82)); bx(k, HOLZ2, (-.7, .78, -.5), (2.25, .07, 1.35)); [bx(k, HOLZ2, (-.7 + x, .85, .1), (.07, .55, .07)) for x in (-1.02, -.51, 0, .51, 1.02)]; [k.beam(HOLZ, (-.7 + x, 1.2, .1), (-.7 + x + s * .13, 1.38, .1), .04, .04, 0) for x in (-.51, 0, .51) for s in (1, -1)]; bx(k, HOLZ, (-.7, 1.05, .1), (2.1, .05, .05)); [bx(k, T, (-.7 - .95 + i * .19, .86, .1), (.12, .19, .025)) for i in range(11)]
    lamany(k, (-.7, 1.4, -.55), 2.05, 1.15, 1.0, SCH, STREIF, .16); tuer22(k, (-1.1, 0, -.03), .38, .6); laden(k, (-.35, .34, -.03), .18, .22); [laden(k, (-.7 + x, .95, -.31), .16, .24) for x in (-.6, .6)]
    scheune(k, (1.45, 0, -.65), 1.1, .7, .85); [garbe(k, (x, 0, z), 1.05) for x, z in ((1.15, -.55), (1.4, -.6), (1.7, -.5), (1.3, -.3))]; [sck(k, (x, 0, z), 1.05) for x, z in ((-1.75, .45), (-1.55, .6), (-1.7, .75))]; karre(k, (.25, 0, .75), .2, (0xd9b04a, 0xe3bf5c), HOLZ2); [fass(k, (x, 0, z), 1.) for x, z in ((1.3, .5), (1.55, .6))]; lt(k, (-.6, 0, .6), .3); mast(k, (2.0, 0, .9), 1.6, .55, .38); k.mark('spots', (0, 0, .95), PI)
def n22_wood_0(k):                                                      # Holzplatz im Wald (Bialowieza): Unterstand, Stämme, Sägebock, Birken und Fichten, Flößerhaken
    bod(k, 4.4, 2.9, GND); scheune(k, (-1.1, 0, -.75), 1.7, .85, .8, SCH); brt(k, (-1.3, 0, -.7), 5, .5, 1.0, 0, CUT, HOLZ); stp(k, (1.0, 0, -.8), 3, 4, 1.5, .11, 0, BARK, HOLZ2); [tree(k, (x, 0, z), s, 'cypress') for x, z, s in ((1.95, .75, 1.1), (-1.95, .95, 1.))]; birke(k, (1.55, 0, 1.05), .85)
    with k.at((-.35, 0, .65)): [k.beam(HOLZ2, (x + s * .14, 0, 0), (x - s * .12, .48, 0), .05, .05, 0) for x in (-.3, .3) for s in (1, -1)]; lg(k, (0, .32, 0), 1.0, .085, 0, 0xe0dccf); [k.rod(k.pick((HOLZ, CUT)), (.55, .03 + i * .06, -.1 + i * .02), (.55, .03 + i * .06, .3), .04, 5) for i in range(2)]
    axe(k, (.55, .1, .75), .4, .3, .55); lt(k, (-.35, 0, .3), 0); lt(k, (.55, 0, .35), .6, 0x4f6a3a); mast(k, (.95, 0, 1.1), 1.5, .5, .34); k.mark('spots', (.2, 0, .95), PI)
def n22_stone_0(k):                                                     # Salzbergwerk (Wieliczka): Holzstollen im Hang, Göpel mit Seilrad, Salzblöcke, Karren
    bod(k, 4.4, 2.9, GND); [k.rock(mix(0x8f8c84, 0x73706a, k.R()), (x, 0, z), (w, h, d), 13) for x, z, w, h, d in ((-1.75, -1.0, .5, .75, .45), (-.95, -1.15, .75, 1.25, .5), (.05, -1.1, .65, .95, .5), (.65, -1.1, .4, .6, .4))]
    with k.at((-.9, 0, -.55)): qd(k, 0x17120f, (0, 0, .02), (.52, .66)); [bx(k, HOLZ2, (e * .3, 0, .05), (.1, .72, .14)) for e in (1, -1)]; bx(k, HOLZ, (0, .7, .05), (.84, .1, .18)); bx(k, T, (0, .82, .05), (.5, .12, .04)); [bx(k, HOLZD, (0, .02, .2 + i * .16), (.4, .03, .06)) for i in range(5)]; [bx(k, IRON, (e * .13, .045, .52), (.025, .03, .85)) for e in (1, -1)]
    with k.at((1.45, 0, -.6)): [k.beam(HOLZ2, (x, 0, z), (x * .25, 1.5, z * .4), .08, .08, 0) for x in (-.55, .55) for z in (-.4, .4)]; k.rod(HOLZ, (0, 1.45, -.25), (0, 1.45, .25), .09, 8); wf(k, SCH, (0, 1.6, 0), .55, .65, .35, .1, 0, 2, .24); k.rod(ROPE, (.07, 1.45, 0), (.07, .55, 0), .014, 4); k.box(0xf1ece2, (.07, .3, 0), (.26, .26, .22), b=.02); bx(k, 0x17120f, (0, .06, 0), (.5, .02, .45)); [bx(k, HOLZ, (0, 0, e * .26), (.62, .12, .08)) for e in (1, -1)]; [bx(k, HOLZ, (e * .3, 0, 0), (.08, .12, .5)) for e in (1, -1)]
    with k.at((-.9, 0, .55)): bx(k, HOLZ2, (0, .1, 0), (.36, .2, .46)); [rad(k, (e * .2, .08, z), .08, 0, 0, HOLZD, .04) for e in (1, -1) for z in (-.14, .14)]; [k.rock(0xeee6dc, (x, .28, z), .1, 7) for x, z in ((-.07, -.1), (.08, 0), (-.04, .12))]
    [k.box(mix(0xf4eee4, 0xd9c8bc, k.R()), (x, y, z), (.3, .2, .22), (0, k.R(-.1, .1), 0), b=.02) for x, y, z in ((.15, 0, .5), (.5, 0, .55), (.32, .2, .52), (.2, 0, .85), (.6, 0, .9))]; k.rod(HOLZ2, (-.35, 0, .75), (-.3, .55, .6), .016, 4); k.tube(IRON, [(-.42, .5, .55), (-.3, .56, .6), (-.17, .5, .63)], .018, 4); lt(k, (-.3, 0, .95), .4); mast(k, (2.0, 0, .7), 1.6, .5, .34); k.mark('spots', (.4, 0, .95), PI)
def szkuta(k, p, ry=0, s=1.):
    """Kleiner Weichselkahn am Kai: flacher Rumpf, Hüttchen, Segelmast, Korn"""
    with k.at(p, ry, s):
        U = [(-.62, .1, .26), (-.45, .2, .16), (0, .22, .13), (.45, .2, .16), (.66, .08, .3)]; V = []
        for z, w, y in U: V += [(-w, y, z), (w, y, z), (-w * .7, -.12, z * .9), (w * .7, -.12, z * .9)]
        k.add(V, [f for i in range(4) for a in (i * 4,) for f in ((a, a + 2, a + 6, a + 4), (a + 1, a + 5, a + 7, a + 3), (a, a + 4, a + 5, a + 1), (a + 2, a + 3, a + 7, a + 6))] + [(0, 1, 3, 2), (16, 18, 19, 17)], HOLZ2, jit=.05); [k.tube(HOLZD, [(e * w, y + .01, z) for z, w, y in U], .022, 4) for e in (1, -1)]; k.blob(0xd9b04a, (0, .16, .15), (.14, .07, .2), 1, .05); bx(k, HOLZ, (0, .12, -.3), (.26, .16, .24)); rf(k, SCH, (0, .28, -.3), .24, .26, .12, .03, PI / 2, 1, .14, None, None, .02); k.rod(HOLZ, (0, .15, .05), (0, .85, .05), .02, 5); k.rod(HOLZ2, (-.22, .78, .07), (.22, .78, .07), .014, 4); k.add([(-.2, .77, .08), (.2, .77, .08), (.18, .4, .12), (-.18, .4, .12)], [(3, 2, 1, 0), (0, 1, 2, 3)], T, 't', jit=0)
def n22_harbor_0(k):                                                    # Weichselhafen (Danzig): Kai, Krantor aus Holz, Speicherhaus, Kähne, Netze, Leuchtfeuer
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, GND)
    see(k); bx(k, FELD, (0, -.45, -.25), (4.35, .65, 1.05)); pfl(k, (0, 0, -.25), 4.25, 1.0, STEIN, FELD, .36, .205); [steg(k, x, .7, .25, 2.7, (HOLZ, HOLZ2), HOLZD) for x in (-1.45, .45)]; stu(k, (1.45, -.45, .55), .5, 5, .1, .13, STEIN)
    with k.at((-1.15, 0, -1.75)): ziegelbau(k, (0, 0, 0), 1.5, 1.25, 1.1, ZIEG, 0, .16, True, True, 8); rf(k, ZGL, (0, 1.25, 0), 1.0, 1.5, .95, .04, PI / 2, 4, .22, STREIF, None, .0); [bx(k, ZIEG, (0, 1.25 + i * .25, z), (1.5 * (1 - i / 4.4), .26, .12)) for i in range(4) for z in (.5, -.5)]; tuer22(k, (-.3, 0, .55), .36, .6); laden(k, (.35, .4, .55), .18, .24, 0, T, KREIDE); laden(k, (0, 1.45, .57), .15, .22, 0, T, KREIDE)
    with k.at((1.0, 0, -1.65)):                                         # Krantor
        [bx(k, ZIEG, (e * .52, 0, 0), (.4, 1.15, .75)) for e in (1, -1)]; bx(k, HOLZD, (0, 1.15, .1), (1.5, .8, .95)); [pl(k, HOLZ2, (-.65 + i * .186, 1.17, .575), (.15, .76, .02)) for i in range(8)]; rf(k, SCH, (0, 1.95, .1), .95, 1.5, .85, .1, PI / 2, 4, .22, None, HOLZD, .1); k.gablewall(HOLZ2, (0, 1.95, .5), 1.5, .82, .08); k.beam(HOLZ, (0, 2.05, .3), (0, 2.2, 1.25), .1, .1, 0); k.rod(ROPE, (0, 2.18, 1.2), (0, .95, 1.2), .014, 4); [k.box(c, (x, .7, 1.2), (.2, .24, .2), b=.01) for x, c in ((-.0, 0xd2b98a),)]; laden(k, (0, 1.4, .58), .18, .24)
    szkuta(k, (-.5, -.18, 1.35), .05, 1.25); szkuta(k, (1.32, -.18, 1.95), -.05, .95)
    with k.at((2.0, -.45, 2.45)): lat(k, [(.24, 0), (.19, 1.5)], ZIEG, 9, cap=STEIN); k.box(GLOW, (0, 1.5, 0), (.16, .18, .16), b=0, m='g'); cf(k, SCH, (0, 1.68, 0), .24, .3, 8, 1); k.mark('fire', (0, 1.6, 0))
    net(k, (-1.75, .2, -.5), .75, .55, 0, 0xc9b07a, T); [sck(k, (x, .2, z), .95) for x, z in ((-.65, -.35), (-.45, -.45), (-.55, -.2))]; [fass(k, (x, .2, z), .9) for x, z in ((1.6, -.35), (1.8, -.25))]; [mast(k, (x, .2, .1), 1.6, .62, .42) for x in (-2.0, 2.0)]; lt(k, (.45, .22, .3), 0); k.mark('spots', (-.4, .2, .1), PI)
# ====================================================================== Mauern und Tor
def n22_walls_c(k):                                                     # Pfosten: runder Backsteinturm mit Schindelhut und Wimpel
    k.ao = .6; k.aos = .55; lat(k, [(.4, 0), (.38, .2)], FELD, 10, cap=False); lat(k, [(.34, .2), (.33, .92), (.4, 1.0), (.4, 1.15)], [ZIEG, ZIEG2, ZIEG], 10, cap=ZIEG2); lat(k, [(.338, .56), (.337, .62)], WEISS, 10, cap=False); [pl(k, mix(ZIEG, ZIEG2, k.R(.4, 1)), (math.sin(a) * .325, y, math.cos(a) * .325), (.13, .05, .015), a) for a, y in ((.2, .3), (1.1, .75), (2.3, .4), (3.6, .7), (4.6, .35), (5.6, .8))]
    cf(k, SCH, (0, 1.17, 0), .46, .46, 8, 2, lambda i, j: j == 0, 0., None); k.rod(IRON, (0, 1.58, 0), (0, 1.85, 0), .013, 4); k.add([(0, 1.84, 0), (.22, 1.79, 0), (0, 1.7, 0)], [(0, 1, 2), (2, 1, 0)], T, 't', jit=0)
def n22_walls_a(k):                                                     # Mauerstück: Backstein auf Feldstein, Blendbogenfries, Zinnen mit Schindelkappen
    k.ao = .6; k.aos = .35; bx(k, FELD, (.375, 0, 0), (.75, .2, .5)); [bx(k, mix(FELD2, STEIN, k.R()), (x, .03 + (i % 2) * .08, e * .25), (.17, .08, .025)) for i, x in enumerate((.1, .32, .53, .66)) for e in (1, -1)]; bx(k, ZIEG, (.375, .2, 0), (.75, .72, .38)); bx(k, ZIEG2, (.375, .8, 0), (.75, .06, .46))
    for e in (1, -1): [pl(k, WEISS, (x, .67, e * .19), (.12, .11, .012), 0 if e > 0 else PI) for x in (.125, .375, .625)]; [pl(k, mix(ZIEG, ZIEG2, k.R(.4, 1)), (x, y, e * .19), (.14, .05, .012), 0 if e > 0 else PI) for x, y in ((.15, .28), (.45, .36), (.6, .52), (.28, .5))]
    for x in (.19, .56): bx(k, ZIEG, (x, .92, .12), (.24, .17, .13)); k.add([(x - .14, 1.09, .2), (x + .14, 1.09, .2), (x + .14, 1.17, .12), (x - .14, 1.17, .12), (x + .14, 1.09, .04), (x - .14, 1.09, .04)], [(0, 1, 2, 3), (3, 2, 4, 5), (1, 4, 2), (5, 0, 3)], SCH[0])
def n22_gates(k):                                                       # Tor: zwei runde Backsteinbasteien mit spitzen Helmen, Torbau mit Blendbögen und Attika
    bod(k, 4.4, 1.5, GND, 18); k.ao = .9; k.aos = .5
    for s in (1, -1):
        bx(k, FELD, (s * 1.95, 0, 0), (.6, .2, .5)); bx(k, ZIEG, (s * 1.95, .2, 0), (.6, .72, .38)); bx(k, ZIEG2, (s * 1.95, .8, 0), (.6, .06, .46)); x = s * 1.25; rturm(k, (x, 0, 0), .46, 2.2, ZIEG, 12, True, .24, 10); lat(k, [(.36, 2.2), (.35, 2.46)], WEISS, 10, (x, 0, 0)); cf(k, SCH, (x, 2.44, 0), .56, .95, 10, 3, lambda i, j: j == 0); [hang(k, (x, 1.7, e * .5), .3, .62, 0 if e > 0 else PI) for e in (1, -1)]; [slit(k, (x, 1.86, e * .53), 0 if e > 0 else PI, .16) for e in (1, -1)]
    bx(k, ZIEG, (0, 1.3, 0), (1.75, .55, .85)); [arch22(k, (0, 1.2, e * .43), .66) for e in (1, -1)]; [rng(k, GOLD, (0, 1.62, .425), .13, .03, 10), disc(k, T, (0, 1.62, .46), .1, 10)]; attika(k, 1.66, .86, 1.85, .26, WEISS, 'vh', T, .75)
    with k.part('door', (0, 0, 0)): [bx(k, mix(HOLZ, HOLZ2, k.R()), (-.66 + i * .19, .04, 0), (.17, 1.2, .08)) for i in range(8)]; [bx(k, IRON, (0, y, 0), (1.52, .05, .11)) for y in (.25, .65, 1.05)]; [k.ball(GOLD, (x, y, e * .06), .02, 0) for x in (-.5, -.15, .15, .5) for y in (.25, .65, 1.05) for e in (1, -1)]
# ====================================================================== Verzeichnis
_G = dict(globals())
ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_22|fhome_22_\d(_[bc])?|uniq_22|n22_\w+)$', n)}
