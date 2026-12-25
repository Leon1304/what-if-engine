# Volk 21 Joseon (Korea, 15.–16. Jahrhundert), frei nach der Geschichte: Steinpodeste, dunkles Fachwerk mit weißem Putz oder Lehm, geschwungene graue Ziegeldächer (Giwa) mit weiß gekalktem First,
# runde Strohdächer mit Seilnetz (Choga), rote Säulen und grüne Balken mit bunten Tupfen (Dancheong) nur an Halle, Tempel und Volksbau, Krugterrassen (Onggi), frei stehende Schornsteine der Bodenheizung,
# Feldsteinmauern mit Ziegelkappe, Wächterpfähle, Festungsmauern aus Granit mit Schießscharten. Spielerfarbe in Balkenbändern, Vorhängen, Standarten und Laternen.
# Haupthallen, Wohnhäuser (je Stufe drei Varianten: fhome_21_<stufe>, …_b, …_c), Volksbau Lotospavillon, alle Bauten, Mauern, Tor.
from imm import *
from inka import leute, ballen, korb, feuerstelle
import east as E
from nations import qz
HOLZ, HOLZ2, HELL = 0x59402f, 0x7a5a42, 0xb48f62
PUTZ, LEHM, LEHM2, PAP = 0xf2ecdc, 0xc9a273, 0xb58c5e, 0xf7efd8
ROT, GRUN, GRUN2, BLAU, ORA, GELB = 0xa63a2b, 0x2f7f66, 0x57a488, 0x34609c, 0xe0813a, 0xe8bc44
GRA, GRA2, GRA3 = 0xb9b4a8, 0xa29d92, 0xcac5b8
KRUG, KRUG2 = 0x6b4030, 0x8a5640
KALK, DUNK, ZIE = 0xe9e5d8, 0x2a211b, 0x9a5a44
GND = 0xc2ab82
GIWA = dict(c=0x676d70, c2=0x868b8c, s=0xdedacd, g=0xc9c6ba, u=0x6a4c38, b=0x7a5a42)          # Ziegel am Wohnhaus: Holzuntersicht
GIWAF = {**GIWA, 'c': 0x5d6365, 'u': GRUN, 'b': ROT}                                         # an Halle und Tempel: grüne Untersicht, rote Windbretter
STROH, STROH2, STROH3 = 0xccae68, 0xb3924f, 0xd9be80
# ====================================================================== Dächer
def first21(k, L, h, fest=False, s=1.):
    """Gekalkter First entlang x: in der Mitte tief, zu den Enden hochgezogen, dunkle Kappe, aufgestellte Endziegel"""
    n = 6; f = lambda i: ((-1 + 2 * i / n) * L, h - .05 + .16 * s * abs(-1 + 2 * i / n) ** 2.2)
    for i in range(n):
        (x0, y0), (x1, y1) = f(i), f(i + 1); u, o, w, q = -.05 * s, .125 * s, .05 * s, .06 * s
        for e in (1, -1): E.ori(k, [(x0, y0 + u, e * w), (x1, y1 + u, e * w), (x1, y1 + o, e * w), (x0, y0 + o, e * w)], KALK, (0, 0, e)); E.ori(k, [(x0, y0 + o - .01, e * q), (x1, y1 + o - .01, e * q), (x1, y1 + o + .05 * s, 0), (x0, y0 + o + .05 * s, 0)], GIWA['c'], (0, 1, e))
    for g in (1, -1):
        x, y = g * L, f(n)[1]; bx(k, GIWA['c'], (x, y - .06 * s, 0), (.06 * s, .22 * s, .13 * s), (0, 0, -g * .25))
        if fest: k.add([(x + g * .02, y + .13, .04), (x - g * .08, y + .2, .0), (x + g * .05, y + .3, 0), (x + g * .09, y + .13, 0), (x + g * .02, y + .13, -.04)], [(0, 1, 2, 3), (3, 2, 1, 4), (4, 1, 0, 3)] if g < 0 else [(3, 2, 1, 0), (4, 1, 2, 3), (3, 0, 1, 4)], GIWA['c2'])
def giwa(k, p, w, d, h, over=.3, ry=0, fest=False, gi=.5, lift=None, tb=(), s=.41, n=None, figuren=False, fs=1.):
    """Geschwungenes graues Ziegeldach: gi .5 Fußwalm mit Backsteingiebel, None Walm, 0 Giebel. fest = Palastfarben, figuren = Wächterfiguren auf den Graten"""
    S = GIWAF if fest else GIWA; lift = (.26 if fest else .2) if lift is None else lift; B = d / 2 + over; A = w / 2 + over; n = n or max(2, round(B / s)); jg = n if gi is None else 0 if gi == 0 else min(n - 1, max(1, round(gi * n)))
    p = (p[0], p[1] + (.14 if fest else .06), p[2]); E.dach(k, p, w, d, h, over, ry, s, gi, lift, .5, S, tb, True, n, .1, ZIE if fest else PUTZ, False, .07, False)
    L = A - B * jg / n + (.1 if gi is not None else 0)
    with k.at(p, ry):
        first21(k, max(L, .16), h, fest, fs)
        if figuren:
            Y = E._Y(h, .5, over / B)
            for x in (1, -1):
                for z in (1, -1): [k.cone(0xd9d3c2, (x * (A - B * t), Y(t) + lift * (1 - t) ** 2 + .05, z * B * (1 - t)), .035, .12, 5) for t in (.06, .14, .22)]
def dachkranz(k, p, w, d, w2, d2, h, over=.3, fest=True, lift=.22, n=2): E.kranz(k, (p[0], p[1] + (.09 if fest else .06), p[2]), w, d, w2, d2, h, over, n, .36, lift, .4, GIWAF if fest else GIWA, (), True)
def choga(k, p, w, d, h, over=.2, ry=0, netz=True):
    """Dickes, rundes Strohdach mit Seilnetz und geflochtenem Firstzopf; p = Mitte auf Wandhöhe"""
    A, B = w / 2 + over, d / 2 + over; m = 14; R = [(0, -.1), (-.02, .03), (.1, .16), (.42, .58), (.72, .88), (.94, 1.)]
    def pt(a, i): q, y = R[i]; a_, b_ = max(A - B * q, .02), B * (1 - q); c, s = math.cos(a), math.sin(a); g = lambda v, e: math.copysign(abs(v) ** e, v); return (g(c, .62) * a_, y * h, g(s, .62) * b_)
    with k.at(p, ry):
        W = [(i + .5) / m * TAU for i in range(m)]
        for i in range(len(R) - 1):
            for j in range(m): a, b = W[j], W[(j + 1) % m]; k.add([pt(b, i), pt(a, i), pt(a, i + 1), pt(b, i + 1)], [(0, 1, 2, 3)], mix(STROH2, STROH3, k.R(.1, .9)) if i else mix(STROH2, 0x8a6a36, .45), jit=.07)
        k.add([pt(a, 0) for a in W], [tuple(range(m))], 0x7a5c32); k.add([pt(a, len(R) - 1) for a in W], [tuple(range(m))[::-1]], STROH)
        L = A - B * .85; k.tube(STROH3, [(-L, h * .97, 0), (-L * .5, h * 1.03, 0), (0, h * 1.0, 0), (L * .5, h * 1.03, 0), (L, h * .97, 0)], [.05, .075, .07, .075, .05], 6)
        n = max(3, round(L * 2 / .24)); [k.rod(STROH2, (-L + 2 * L * (i + .5) / n - .03, h - .01, .07), (-L + 2 * L * (i + .5) / n + .03, h + .05, -.05), .022, 3) for i in range(n)]
        if netz:                                                        # flache Seile auf der Strohfläche
            def seil(P, q):
                for a, b in zip(P, P[1:]): E.ori(k, [tuple(V3(a) - V3(q)), tuple(V3(b) - V3(q)), tuple(V3(b) + V3(q)), tuple(V3(a) + V3(q))], 0x9a7a4a)
            def auf(x, i, e): q, y = R[i]; a_, b_ = max(A - B * q, .02), B * (1 - q); return (x, y * h + .022, e * b_ * max(0, 1 - (abs(x) / a_) ** 1.613) ** .62 + e * .012)
            for x in [q * A * .66 for q in (-1, -.5, 0, .5, 1)]:
                for e in (1, -1): seil([auf(x, i, e) for i in range(1, 6) if abs(x) < (A - B * R[i][0]) * .97], (.013, 0, 0))
            for i in (2, 3): seil([tuple(c * (1.012 if j != 1 else 1) + (.02 if j == 1 else 0) for j, c in enumerate(pt(a, i))) for a in W + W[:1]], (0, .013, 0))
# ====================================================================== Wände, Podeste, Malerei
def gidan(k, p, w, d, h=.2, stufen=(0,), c=GRA, sw=.6, st=3):
    """Steinpodest aus Granitquadern mit Deckplatte und Treppen (x-Lagen vorn)"""
    with k.at(p):
        bx(k, tint(c, .82), (0, 0, 0), (w - .04, h - .05, d - .04)); bx(k, GRA3, (0, h - .055, 0), (w + .04, .055, d + .04)); n = max(3, round(w / .42)); m = max(2, round(d / .42)); H = h - .06
        for e in (0, PI):
            with k.at((0, 0, 0), e): [qd(k, mix(c, GRA2, k.R(0, .8)), (-w / 2 + w * (i + .5) / n, 0, d / 2 + .004), (w / n - .025, H)) for i in range(n)]
        for e in (1, -1):
            with k.at((0, 0, 0), e * PI / 2): [qd(k, mix(c, GRA2, k.R(0, .8)), (-d / 2 + d * (i + .5) / m, 0, w / 2 + .004), (d / m - .025, H)) for i in range(m)]
        for x in stufen: stu(k, (x, 0, d / 2), sw, st, .11, h / st, GRA3); [bx(k, GRA2, (x + e * (sw / 2 + .04), 0, d / 2 + .16), (.07, h * .62, .33)) for e in (1, -1)]
def feld21(k, a, x, y, w, h, fest=False):
    """Wandfeld zwischen zwei Pfosten: p Gittertür mit Papier, P dieselbe erleuchtet, f kleines Fenster über Putz, F erleuchtet, b Brettertür, o offene Diele, s Feldsteine im unteren Teil, w Putz, l Lehm, v Papiertür mit hochgebundenem Vorhang in Spielerfarbe"""
    r = GRUN if fest else HOLZ2
    if a in 'pPv':
        g = a == 'P'; qd(k, E.GL if g else PAP, (x, y, .012), (w, h), 'g' if g else 'v'); qd(k, r, (x, y, .02), (w, h * .2)); [qd(k, r, (x + q * w * .25, y + h * .2, .02), (w * .5 - .012, .03)) for q in (1, -1)]
        [qd(k, r, (x + w * u, y + h * .2, .021), (.016, h * .8)) for u in (-.36, -.18, .18, .36)]; qd(k, DUNK, (x, y, .022), (.02, h)); [qd(k, r, (x, y + h * v, .023), (w, .016)) for v in (.4, .6, .8)]; [k.ball(GOLD, (x + e * .04, y + h * .45, .03), .014, 0) for e in (1, -1)]
        if a == 'v': E.zwei(k, [(x - w * .52, y + h * .62, .075), (x + w * .52, y + h * .62, .075), (x + w * .5, y + h * 1.02, .035), (x - w * .5, y + h * 1.02, .035)], T); qd(k, KALK, (x, y + h * .64, .08), (w * 1.0, .03))
    elif a in 'fF':
        qd(k, r, (x, y + h * .38, .012), (w * .66, h * .46)); qd(k, E.GL if a == 'F' else PAP, (x, y + h * .42, .018), (w * .56, h * .38), 'g' if a == 'F' else 'v'); [qd(k, r, (x + w * u, y + h * .42, .024), (.014, h * .38)) for u in (-.14, 0, .14)]; [qd(k, r, (x, y + h * v, .026), (w * .56, .014)) for v in (.54, .67)]
    elif a == 'b': qd(k, HOLZ2, (x, y, .012), (w, h)); [qd(k, HOLZ, (x + w * u, y, .018), (.016, h)) for u in (-.25, 0, .25)]; [qd(k, IRON, (x, y + h * v, .022), (w * .9, .03)) for v in (.25, .75)]; k.ball(IRON, (x + .05, y + h * .5, .03), .02, 0)
    elif a == 'o': qd(k, DUNK, (x, y, .012), (w, h)); qd(k, HELL, (x, y, .03), (w, .05)); qd(k, 0x4a3628, (x, y + .05, .016), (w * .5, h * .5)); [qd(k, HOLZ, (x + w * u, y + .05, .02), (.012, h * .5)) for u in (-.12, .12)]
    if a in 'fFs' and h > .3:
        n = max(2, round(w / .15)); q = h * (.3 if a != 's' else .5); qd(k, KALK, (x, y, .011), (w, q)); [qd(k, mix(GRA2, 0x8f8578, k.R()), (x - w / 2 + w * (i + .5) / n, y + .012 + j * q / 2, .016), (w / n * k.R(.72, .9), q / 2 - .022)) for i in range(n) for j in range(2)]
def wand(k, p, w, d, h, vorn='fpf', seite='ww', hinten=None, c=PUTZ, ry=0, holz=None, fest=False, band=True):
    """Fachwerkbau: Wandkörper, Pfosten auf Steinen, Riegel, Felder. fest = rote Säulen und bemalte Balken"""
    holz = holz or (ROT if fest else HOLZ)
    with k.at(p, ry):
        bx(k, c, (0, 0, 0), (w, h, d))
        for q, code in ((0, vorn), (1, seite), (2, hinten), (3, seite)):
            if not code: continue
            W, D = (w, d) if q % 2 == 0 else (d, w); m = len(code); u = W / m
            with k.at((0, 0, 0), q * PI / 2), k.at((0, 0, D / 2)):
                pl(k, holz, (0, h - .1, 0), (W + .06, .1, .045)); pl(k, holz, (0, 0, 0), (W + .06, .05, .04)); [pl(k, holz, (-W / 2 + u * i, .05, 0), (.075, h - .1, .042)) for i in range(m + 1)]; [feld21(k, a, -W / 2 + u * (i + .5), .05, u - .075, h - .16, fest) for i, a in enumerate(code)]
        if fest: malerei(k, (0, h - .02, 0), w + .02, d + .02, band=band)
def malerei(k, p, w, d, h=.2, band=True):
    """Dancheong: grüner Balken mit Band in Spielerfarbe, darüber Kragholz mit bunten Köpfen rundum"""
    with k.at(p):
        bx(k, GRUN, (0, 0, 0), (w + .06, h * .5, d + .06)); band and bx(k, T, (0, h * .12, 0), (w + .075, h * .26, d + .075)); bx(k, GRUN2, (0, h * .5, 0), (w + .05, h * .75, d + .05))
        for W, D, a in ((w, d, 0), (w, d, PI), (d, w, PI / 2), (d, w, -PI / 2)):
            n = max(2, round(W / .4))
            with k.at((0, 0, 0), a), k.at((0, 0, D / 2 + .05)):
                for i in range(n): x = -W / 2 + W * (i + .5) / n; qd(k, (ORA, BLAU)[i % 2], (x, h * .55, -.018), (.2, h * .3)); pl(k, (GELB, ROT)[i % 2], (x, h * .5, 0), (.17, h * .2, .075))
def saeule(k, p, h, r=.055, c=ROT, stein=True):
    """Rundsäule auf Steinfuß, oben grüner Kragen"""
    stein and lat(k, [(r * 1.65, 0), (r * 1.4, .06)], GRA3, 6, p); lat(k, [(r, 0), (r * 1.02, h * .84), (r, h)], [c, GRUN] if c == ROT else c, 6, p, cap=False)
def veranda(k, p, w, d=.3, h=.16, n=None):
    """Holzdiele (Maru) auf kurzen Pfosten; p = Mitte"""
    with k.at(p): m = max(2, round(d / .13)); bx(k, HOLZ, (0, h - .07, 0), (w, .04, d)); [bx(k, mix(HELL, HOLZ2, k.R(0, .5)), (0, h - .035, -d / 2 + d * (i + .5) / m), (w, .04, d / m * .93)) for i in range(m)]; q = max(2, round(w / .7) + 1); [bx(k, GRA2, (-w / 2 + .05 + (w - .1) * i / (q - 1), 0, d / 2 - .05), (.08, h - .06, .08)) for i in range(q)]
# ====================================================================== Hof und Garten
def onggi(k, p, s=1., deckel=True, c=None):
    """Brauner Vorratskrug mit Deckel, hellem Fingerstrich und Glanz an der Schulter"""
    c = c or mix(KRUG, KRUG2, k.R()); lat(k, [(.085, 0), (.155, .12), (.16, .21), (.1, .31)], [c, tint(c, 1.12), tint(c, 1.3)], 7, p, k.R(), DUNK, s=s)
    if deckel: lat(k, [(.13, .3), (.125, .335), (.04, .38)], tint(c, .9), 7, p, k.R(), s=s)
def krugterrasse(k, p, w=.95, d=.55, ry=0, n=6, fuss=True):
    """Jangdokdae: niedriges Steinpodest voller Krüge, große hinten"""
    with k.at(p, ry):
        fuss and (bx(k, GRA2, (0, 0, 0), (w, .11, d)), [qd(k, mix(GRA, GRA3, k.R()), (-w / 2 + w * (i + .5) / 5, .005, d / 2 + .004), (w / 5 - .025, .085)) for i in range(5)]); y = .11 if fuss else 0; m = (n + 1) // 2
        [onggi(k, (-w / 2 + w * (i + .5) / m, y, -d * .22), 1.05 - .12 * (i % 2)) for i in range(m)]; [onggi(k, (-w / 2 + w * (i + .5) / (n - m) + .03, y, d * .22), .66 + .1 * (i % 2)) for i in range(n - m)]
def schlot21(k, p, h=.95, s=1., rauch=True):
    """Frei stehender Schornstein der Bodenheizung: Backstein mit Kalkfugen, Ziegelhütchen"""
    with k.at(p, 0, s):
        bx(k, GRA2, (0, 0, 0), (.34, .1, .34)); bx(k, ZIE, (0, .1, 0), (.26, h - .1, .26)); [bx(k, KALK, (0, y, 0), (.268, .014, .268)) for y in [.2 + i * .13 for i in range(int((h - .2) / .13))]]; bx(k, KALK, (0, h - .04, 0), (.3, .05, .3))
        [k.add([(e * .2, h, .2), (e * .2, h, -.2), (0, h + .14, -.2), (0, h + .14, .2)], [(0, 1, 2, 3) if e > 0 else (3, 2, 1, 0)], GIWA['c']) for e in (1, -1)]; k.gablewall(KALK, (0, h, 0), .36, .125, .34); bx(k, KALK, (0, h + .12, 0), (.05, .05, .42)); [k.box(ZIE, (0, h + .1, z), (.09, .12, .09), b=0) for z in (.0,)]; rauch and k.mark('smoke', (0, h + .28, 0))
def damjang(k, a, b, h=.5, t=.2, kappe=True, stroh=False):
    """Hofmauer aus Feldsteinen in Lehm mit Ziegel- oder Strohkappe"""
    L = math.dist(a, b); n = max(2, round(L / .24)); H = h * .78
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), math.atan2(-(b[1] - a[1]), b[0] - a[0])):
        bx(k, LEHM if stroh else 0xd9c9a4, (0, 0, 0), (L, H, t))
        for r in (0, PI):
            with k.at((0, 0, 0), r): [qd(k, mix(GRA2, 0x857a6c, k.R()), (-L / 2 + L * (i + .5 + .25 * (j % 2 - .5)) / n, .015 + j * H / 3, t / 2 + .006), (L / n * k.R(.7, .88), H / 3 - .035)) for j in range(3) for i in range(n)]
        if kappe:
            q = GIWA if not stroh else dict(c=STROH2, c2=STROH3, g=STROH); m = max(2, round(L / .2)); w = t / 2 + .1; y = H
            for g in (1, -1):
                [k.add([(-L / 2 + L * i / m, y, g * w), (-L / 2 + L * (i + 1) / m, y, g * w), (-L / 2 + L * (i + 1) / m, y + .13, 0), (-L / 2 + L * i / m, y + .13, 0)], [(0, 1, 2, 3) if g > 0 else (3, 2, 1, 0)], mix(q['c'], q['c2'], (i % 2) * .7 + k.R(0, .3))) for i in range(m)]; E.ori(k, [(-L / 2, y, g * w), (L / 2, y, g * w), (L / 2, y, 0), (-L / 2, y, 0)], 0x6a5a48, (0, -1, 0)); E.ori(k, [(g * L / 2, y, -w), (g * L / 2, y, w), (g * L / 2, y + .13, 0)], KALK if not stroh else STROH2, (g, 0, 0))
                stroh or E.ori(k, [(-L / 2, y - .012, g * (w + .003)), (L / 2, y - .012, g * (w + .003)), (L / 2, y + .028, g * (w - .012)), (-L / 2, y + .028, g * (w - .012))], KALK, (0, 0, g))
            bx(k, q['g'], (0, y + .1, 0), (L + .02, .07, .09))
def hoftor(k, p, w=.8, h=.95, ry=0, stroh=False, fest=False):
    """Hoftor mit eigenem Dächlein und offenen Torflügeln"""
    c = ROT if fest else HOLZ
    with k.at(p, ry):
        for e in (1, -1): bx(k, GRA2, (e * w / 2, 0, 0), (.16, .07, .22)); bx(k, c, (e * w / 2, .05, 0), (.09, h - .05, .11)); bx(k, HOLZ2 if not fest else GRUN, (e * (w / 2 - .05), .06, .17), (.03, h * .68, .3)); [k.ball(IRON, (e * (w / 2 - .07), y, .2), .02, 0) for y in (h * .3, h * .55)]
        bx(k, c, (0, h - .12, 0), (w + .22, .1, .13)); fest and bx(k, T, (0, h - .24, .0), (w - .08, .1, .06))
        if stroh: choga(k, (0, h, 0), w + .1, .3, .28, .12, 0, False)
        else: giwa(k, (0, h, 0), w + .16, .34, .26, .16, gi=0, n=2, fs=.6, fest=fest)
def baum21(k, p, s=1., art='kaki'):
    """kaki: Kakibaum mit orangen Früchten, ginkgo: goldgelber Ginkgo, ume: Pflaume in Weiß"""
    A, B = {'kaki': (0x6f8a3c, 0x93a648), 'ginkgo': (0xe0ae2e, 0xf0c94e), 'ume': (0xf3efe6, 0xe6dcd2)}[art]
    with k.at(p, k.R(0, 6), s):
        k.tube(0x5a4636, [(0, -.03, 0), (.04, .35, .02), (-.02, .72, .03)], [.085, .065, .05], 5); Q = [(.0, 1.12, 0, .34), (.27, .88, .1, .24), (-.25, .9, .12, .25), (.02, .86, -.28, .25), (.04, .8, .27, .2)]
        [k.rod(0x5a4636, (0, .5, .02), (x * .8, y - .05, z * .8), .032, 4, .5) for x, y, z, _ in Q[1:]]; [k.blob(mix(A, B, k.R()), (x, y, z), (r, r * (.95 if art == 'ginkgo' else .72), r), 1 if r > .3 else 0, .13) for x, y, z, r in Q]
        if art == 'kaki': [k.ball(0xe8702a, (math.sin(a) * .3, .86 + .14 * math.sin(a * 3), math.cos(a) * .3), .038, 0) for a in (0, .9, 1.8, 2.7, 3.7, 4.6, 5.5)]
        if art == 'ginkgo': [E.ori(k, [(k_x + math.cos(g) * .03, .062, k_z + math.sin(g) * .03) for g in (0, 1.6, 3.1, 4.7)], B) for k_x, k_z in [(k.R(-.45, .45), k.R(-.45, .45)) for _ in range(9)]]
def waechter(k, p, h=.95, ry=0, frau=False):
    """Jangseung: geschnitzter Wächterpfahl mit großen Augen und Zähnen"""
    with k.at(p, ry):
        c = 0x9a6f48 if not frau else 0x8a6248; k.cyl(c, (0, 0, 0), .095, h, 7, .92); k.cyl(DUNK if not frau else ROT, (0, h, 0), .12 if not frau else .09, .05, 7, .9); k.cyl(DUNK if not frau else ROT, (0, h + .05, 0), .075, .1, 7, .8)
        for e in (1, -1): k.ball(0xf4eee0, (e * .04, h * .84, .08), .034, 0); k.ball(0x1c1512, (e * .04, h * .84, .11), .015, 0); bx(k, 0x3a2a20, (e * .045, h * .89, .085), (.06, .02, .03), (0, 0, e * .3))
        k.cone(tint(c, 1.15), (0, h * .73, .08), .03, .1, 4, (-.25, 0, 0)); bx(k, 0x7a2a20, (0, h * .64, .075), (.1, .045, .03)); [bx(k, 0xf4eee0, (x, h * .645, .092), (.016, .03, .012)) for x in (-.03, 0, .03)]; bx(k, KALK, (0, h * .2, .075), (.07, h * .34, .03)); [bx(k, DUNK, (0, h * (.25 + i * .1), .091), (.035, .03, .006)) for i in range(3)]
def sotdae(k, p, h=1.6):
    """Pfahl mit geschnitzter Ente"""
    x, y, z = p; k.rod(HOLZ2, p, (x, y + h, z), .025, 5, .7); k.blob(HELL, (x, y + h + .04, z), (.05, .045, .11), 0, 0); k.rod(HELL, (x, y + h + .06, z + .07), (x, y + h + .15, z + .13), .02, 4); k.cone(ORA, (x, y + h + .15, z + .13), .02, .07, 4, (1.4, 0, 0))
def laterne21(k, p, s=1.):
    """Achteckige Steinlaterne"""
    with k.at(p, 0, s): lat(k, [(.17, 0), (.15, .07), (.06, .1), (.055, .36), (.15, .42), (.14, .47)], GRA, 8, cap=False); bx(k, E.GL, (0, .47, 0), (.13, .14, .13), m='g'); [k.rod(GRA2, (math.sin(a) * .1, .47, math.cos(a) * .1), (math.sin(a) * .1, .61, math.cos(a) * .1), .024, 4) for a in (.78, 2.35, 3.93, 5.5)]; lat(k, [(.24, .62), (.21, .64), (.07, .72), (.05, .78), (.06, .82), (0, .88)], [GRA2, GRA, GRA, GRA3, GRA3], 8)
def seidenlicht(k, p, s=1.):
    """Rot-blaue Seidenlaterne (Cheongsachorong) mit Band in Spielerfarbe"""
    with k.at(p, 0, s): lat(k, [(.075, .15), (.075, .27), (.04, .29)], [0xc8402e, HOLZ], 6, cap=HOLZ); lat(k, [(.075, .07), (.075, .15)], T, 6, cap=False); lat(k, [(.065, .035), (.075, .07)], E.GL, 6, cap=False, m='g'); k.cone(GOLD, (0, .035, 0), .03, -.1, 3)
def lichtpfahl(k, p, h=.95, r=1): x, y, z = p; k.rod(HOLZ, p, (x, y + h, z), .028, 5); k.tube(HOLZ, [(x, y + h - .03, z), (x + r * .12, y + h + .05, z), (x + r * .22, y + h, z)], .018, 4); seidenlicht(k, (x + r * .21, y + h - .3, z), 1.05)
def standarte(k, p, h=1.7, w=.5, l=.75, c=T, ry=0, zier=True, r=1):
    """Hochrechteckige Heeresstandarte mit gezacktem Saum (Flammenrand), Dreizackspitze und rotem Schweif"""
    if p[0] > 1.2: r = -1
    with k.at(p, ry):
        k.rod(HOLZ, (0, 0, 0), (0, h, 0), .028, 5, .8); k.rod(HOLZ, (-r * .03, h - .06, 0), (r * (w + .04), h - .06, 0), .016, 4); k.cone(0xd8dde2, (0, h, 0), .03, .14, 4); [k.cone(0xd8dde2, (e * .045, h + .01, 0), .014, .08, 3) for e in (1, -1)]; k.cyl(0xc8402e, (0, h - .03, 0), .045, .05, 6, .5)
        x0, x1 = sorted((r * .03, r * (w + .02))); y1 = h - .08; Z = lambda j: (0, .03, -.02, .03)[j]
        for j in range(3): E.zwei(k, [(x0, y1 - l * (j + 1) / 3, Z(j + 1)), (x1, y1 - l * (j + 1) / 3, Z(j + 1)), (x1, y1 - l * j / 3, Z(j)), (x0, y1 - l * j / 3, Z(j))], tint(c, 1 - .05 * (j % 2)) if c != T else T)
        q = r * (w + .02); [E.zwei(k, [(q, y1 - l * (i + 1) / 5, .01), (q + r * .09, y1 - l * (i + .85) / 5, .02), (q, y1 - l * i / 5, .01)], 0xc8402e) for i in range(5)]; [E.zwei(k, [(x0 + (x1 - x0) * i / 4, y1 - l, .03), (x0 + (x1 - x0) * (i + .5) / 4, y1 - l - .09, .03), (x0 + (x1 - x0) * (i + 1) / 4, y1 - l, .03)], 0xc8402e) for i in range(4)]
        zier and [stern21(k, ((x0 + x1) / 2, y1 - l * .5, .03 + e * .025), min(w, l) * .26, 0 if e > 0 else PI) for e in (1, -1)]
def stern21(k, p, r, ry=0):
    """Dreifacher Wirbel in Rot, Gelb und Blau auf heller Scheibe, wie auf alten Trommeln und Fächern"""
    with k.at(p, ry):
        disc(k, KALK, (0, 0, 0), r, 10)
        for i, c in enumerate((0xc8402e, GELB, BLAU)):
            g = lambda a, q: (math.cos(a + i * TAU / 3) * r * q, math.sin(a + i * TAU / 3) * r * q, .006); k.add([g(0, .82), g(.55, .84), g(1.1, .82), g(1.75, .76), g(1.6, .42), g(.9, .1), g(.3, .4)], [(0, 1, 2, 6), (2, 3, 4), (2, 4, 5, 6)], c, jit=0)
def trommel21(k, p, s=1., ry=0):
    """Große Trommel auf Gestell, Fass in Rot mit grünem Rand"""
    with k.at(p, ry, s): k.cyl(ROT, (0, .42, -.17), .2, .17, 10, 1.12, (PI / 2, 0, 0)); k.cyl(ROT, (0, .42, 0), .224, .17, 10, .9, (PI / 2, 0, 0)); k.cyl(GRUN, (0, .42, .13), .213, .035, 10, .98, (PI / 2, 0, 0)); disc(k, 0xf2e8d0, (0, .42, .173), .19, 12); stern21(k, (0, .42, .177), .1); [k.beam(HOLZ, (g * .24, 0, z), (g * .17, .36, -z * .3), .05, .05, 0) for g in (1, -1) for z in (.16, -.16)]; [bx(k, HOLZ, (0, .2, z), (.42, .05, .05)) for z in (.1, -.1)]
def feld_reis(k, p, w, d, art=0, ry=0):
    """Feld: 0 Reis im Wasser mit Damm, 1 Kohl, 2 Chili"""
    with k.at(p, ry):
        if art == 0:
            bx(k, 0x8a7048, (0, 0, 0), (w, .085, d)); qz(k, 0x6fa6a4, (0, .09, 0), (w - .12, d - .12)); n, m = max(3, round(w / .19)), max(2, round(d / .2))
            for i in range(n):
                for j in range(m): x, z = -w / 2 + .1 + (w - .2) * i / (n - 1), -d / 2 + .1 + (d - .2) * j / max(1, m - 1); k.cone(mix(0x7fae3a, 0xa9c850, k.R()), (x, .08, z), .038, k.R(.12, .17), 3, ph=k.R(0, 3))
        else:
            bx(k, 0x84603c, (0, 0, 0), (w, .06, d)); n, m = max(2, round(w / .25)), max(2, round(d / .24)); [bx(k, 0x9a7248, (0, .05, -d / 2 + d * (j + .5) / m), (w - .04, .035, d / m * .55)) for j in range(m)]
            for i in range(n):
                for j in range(m):
                    x, z = -w / 2 + w * (i + .5) / n, -d / 2 + d * (j + .5) / m
                    if art == 1: k.blob(mix(0x7faa48, 0x9cc060, k.R()), (x, .1, z), (.075, .05, .075), 0, .12); k.ball(0xd8e6a0, (x, .135, z), .035, 0)
                    else: k.cone(0x5f8a3a, (x, .07, z), .05, .17, 5); [k.ball(0xd2321e, (x + math.sin(a) * .045, .13, z + math.cos(a) * .045), .02, 0) for a in (0, 2, 4)]
def chilimatte(k, p, w=.5, d=.34, ry=0):
    """Strohmatte mit trocknenden Chilis"""
    with k.at(p, ry): bx(k, STROH, (0, .045, 0), (w, .02, d)); [bx(k, mix(0xd2321e, 0xa8261a, k.R()), (k.R(-w * .4, w * .4), .065, k.R(-d * .36, d * .36)), (.07, .018, .02), (0, k.R(0, 3), 0)) for _ in range(12)]
def tragegestell(k, p, ry=0, holz=True):
    """Jige: hölzernes Rückentragegestell, angelehnt an eine Gabelstütze"""
    with k.at(p, ry): [k.rod(HOLZ2, (e * .1, 0, .05), (e * .05, .62, -.1), .02, 4) for e in (1, -1)]; [k.rod(HOLZ2, (-.09, y, .04 - y * .22), (.09, y, .04 - y * .22), .014, 4) for y in (.18, .34, .5)]; [k.rod(HOLZ2, (e * .07, .26, .0), (e * .07, .32, .24), .016, 4) for e in (1, -1)]; k.rod(HOLZ, (0, 0, -.3), (0, .52, -.08), .016, 4); holz and [k.rod(mix(BARK, HOLZ2, k.R()), (-.22, .31 + (i // 3) * .06, .04 + (i % 3) * .065), (.22, .31 + (i // 3) * .06, .04 + (i % 3) * .065), .03, 5) for i in range(5)]
def brunnen21(k, p, s=1.):
    """Eckiger Ziehbrunnen aus Granitplatten mit Schöpfkürbis"""
    with k.at(p, 0, s): [bx(k, mix(GRA, GRA2, k.R()), (0, 0, e * .25), (.6, .28, .09)) for e in (1, -1)]; [bx(k, mix(GRA, GRA2, k.R()), (e * .25, 0, 0), (.09, .28, .42)) for e in (1, -1)]; qz(k, 0x3f7f95, (0, .2, 0), (.42, .42)); k.rod(HOLZ, (-.32, .3, .05), (.32, .3, -.05), .022, 5); lat(k, [(.03, .3), (.08, .34), (.085, .39)], 0xd9b060, 7, (.16, 0, .22), cap=DUNK)
def pagode(k, p, n=3, s=1.):
    """Granitpagode mit n Geschossen und Eisenspitze"""
    with k.at(p, 0, s):
        bx(k, GRA2, (0, 0, 0), (.8, .1, .8)); bx(k, GRA, (0, .1, 0), (.6, .22, .6)); bx(k, GRA3, (0, .32, 0), (.7, .06, .7)); y = .38
        for i in range(n):
            w = .44 - i * .09; h = .26 - i * .06; bx(k, GRA, (0, y, 0), (w, h, w)); [pl(k, GRA3, (e * w * .42, y, w / 2), (.04, h, .012)) for e in (1, -1)]; y += h; [bx(k, GRA3, (0, y + j * .022, 0), (w + .1 + j * .05, .022, w + .1 + j * .05)) for j in range(3)]; y += .066; W = w / 2 + .15
            k.add([(a * W, y + .03 * (abs(a * b) == 1), b * W) for a, b in ((-1, 1), (0, 1), (1, 1), (1, 0), (1, -1), (0, -1), (-1, -1), (-1, 0))] + [(a * w * .36, y + .085, b * w * .36) for a, b in ((-1, 1), (0, 1), (1, 1), (1, 0), (1, -1), (0, -1), (-1, -1), (-1, 0))] + [(a * W, y - .012, b * W) for a, b in ((-1, 1), (0, 1), (1, 1), (1, 0), (1, -1), (0, -1), (-1, -1), (-1, 0))], [(j, (j + 1) % 8, 8 + (j + 1) % 8, 8 + j) for j in range(8)] + [(16 + j, 16 + (j + 1) % 8, (j + 1) % 8, j) for j in range(8)] + [tuple(range(8, 16)), tuple(range(16, 24))[::-1]], GRA, jit=.03); y += .085
        k.rod(IRON, (0, y, 0), (0, y + .34, 0), .014, 5); [k.cyl(GRA3, (0, y + a, 0), r, .035, 8, .8) for a, r in ((.0, .07), (.07, .055), (.15, .045))]; k.ball(GOLD, (0, y + .34, 0), .03, 0)
def glocke21(k, p, s=1.):
    """Große Bronzeglocke mit Kranzfeldern, frei hängend; p = Unterkante Mitte"""
    lat(k, [(.2, 0), (.205, .04), (.19, .2), (.15, .36), (.07, .42)], [0x9a7a3a, 0x6f7f62, 0x7a8a6a, 0x6f7f62], 10, p, s=s); k.rod(0x6f7f62, (p[0], p[1] + .4 * s, p[2]), (p[0], p[1] + .52 * s, p[2]), .03 * s, 5)
def quader21(k, p, w, h, d, ry=0, reihen=None, tap=.05, c=GRA, seiten=(0, 1, 2, 3)):
    """Festungsmauer aus Granitquadern im Läuferverband, leicht geböscht"""
    n = reihen or max(2, round(h / .26))
    with k.at(p, ry):
        stumpf(k, tint(c, .84), (0, 0, 0), w - .03, d - .03, w - .03 - 2 * tap, d - .03 - 2 * tap, h)
        for q in seiten:
            W, D = (w, d) if q % 2 == 0 else (d, w); m = max(1, round(W / .46)); al = math.atan2(tap, h)
            with k.at((0, 0, 0), q * PI / 2), k.at((0, 0, D / 2 - .012), 0, 1, -al):
                for j in range(n):
                    W_ = W - 2 * tap * (j + .5) / n; o = .5 * (j % 2); X = [-W_ / 2] + [-W_ / 2 + W_ * (i + o) / m for i in range(1 if not o else 0, m)] + [W_ / 2]
                    for x0, x1 in zip(X, X[1:]):
                        if x1 - x0 > .05: qd(k, mix(c, mix(GRA2, 0xc8b89a, k.R(0, .6)), k.R(0, .9)), ((x0 + x1) / 2, h * j / n + .012, .014), (x1 - x0 - .022, h / n - .022))
def zinnen21(k, w, d, y, seiten='vh', h=.3, c=GRA2, sp=.46):
    """Brustwehr (Yeojang) aus Backstein mit Schießscharten und kleiner Ziegelschräge"""
    for e in seiten:
        W, D, a = {'v': (w, d, 0), 'h': (w, d, PI), 'l': (d, w, -PI / 2), 'r': (d, w, PI / 2)}[e]; n = max(1, round(W / sp))
        with k.at((0, y, 0), a), k.at((0, 0, D / 2 - .08)):
            for i in range(n): x = -W / 2 + W * (i + .5) / n; b = W / n - .06; bx(k, mix(c, 0x8f8a82, k.R()), (x, 0, 0), (b, h, .13)); [qd(k, DUNK, (x, h * .3, z), (.05, h * .4)) for z in (.067,)]; E.ori(k, [(x - b / 2 - .015, h, .09), (x + b / 2 + .015, h, .09), (x + b / 2 + .015, h + .07, 0), (x - b / 2 - .015, h + .07, 0)], KALK, (0, .5, 1)); E.ori(k, [(x - b / 2 - .015, h, -.09), (x + b / 2 + .015, h, -.09), (x + b / 2 + .015, h + .07, 0), (x - b / 2 - .015, h + .07, 0)], KALK, (0, .5, -1))
def pavillon(k, p, w, d, h, rh, nx=4, nz=2, fest=True, over=.32, gelaender=True, dach_=True, gi=.5, figuren=False):
    """Offener Pavillon auf Säulen; p = Mitte Bodenplatte"""
    c = ROT if fest else HOLZ
    with k.at(p):
        X = [-w / 2 + w * i / (nx - 1) for i in range(nx)]; Zz = [-d / 2 + d * i / (nz - 1) for i in range(nz)]; [saeule(k, (x, 0, z), h, .055, c) for x in X for z in Zz if x in (X[0], X[-1]) or z in (Zz[0], Zz[-1])]
        if gelaender:
            for z in (Zz[0], Zz[-1]): [k.rod(c, (-w / 2, y, z), (w / 2, y, z), .02, 4) for y in (.14, .26)]; [bx(k, GRUN if fest else HOLZ2, (-w / 2 + w * (i + .5) / 9, .05, z), (.05, .2, .03)) for i in range(9)]
            for x in (X[0], X[-1]): [k.rod(c, (x, y, -d / 2), (x, y, d / 2), .02, 4) for y in (.14, .26)]
        fest and malerei(k, (0, h - .07, 0), w + .02, d + .02); fest or bx(k, HOLZ, (0, h - .06, 0), (w + .12, .1, d + .12)); dach_ and giwa(k, (0, h + (.17 if fest else .04), 0), w, d, rh, over, fest=fest, gi=gi, figuren=figuren)
def pfeilbock(k, p, ry=0, n=10):
    """Köcherbock: stehende Pfeile in Holzkiste mit Band in Spielerfarbe"""
    with k.at(p, ry): bx(k, HOLZ2, (0, 0, 0), (.36, .26, .22)); bx(k, T, (0, .1, 0), (.37, .06, .23)); [(lambda x, z: (k.rod(HELL, (x, .2, z), (x * 1.15, .5, z * 1.2), .009, 3), bx(k, 0xf6f1e4, (x * 1.15, .44, z * 1.2), (.035, .07, .012))))(-.14 + .07 * (i % 5), (-.04, .05)[i // 5]) for i in range(n)]
def raketenkasten(k, p, ry=0, nx=6, ny=4, c=HOLZ2, w=.62, h=.42):
    """Kasten mit gebohrten Rohren und Feuerpfeilen, Front +z; p = Mitte hinten"""
    with k.at(p, ry):
        k.box(c, (0, -h / 2, -.1), (w, h, .36), b=.015); [bx(k, DUNK, (0, y, -.1), (w + .02, .035, .37)) for y in (-h / 2 + .03, h / 2 - .06)]
        for i in range(nx):
            for j in range(ny): x, y = -w / 2 + w * (i + .5) / nx, -h / 2 + .05 + (h - .1) * (j + .5) / ny; disc(k, DUNK, (x, y, .083), .032, 6); k.cone(0xc9ced4, (x, y, .085), .018, .075, 4, (PI / 2, 0, 0))
def puppe21(k, p, ry=0):
    """Übungspuppe aus Stroh mit Wams in Spielerfarbe"""
    with k.at(p, ry): k.rod(HOLZ, (0, 0, 0), (0, .72, 0), .03, 4); lat(k, [(.1, .2), (.13, .3)], STROH, 7, cap=False); lat(k, [(.135, .29), (.13, .5), (.06, .56)], T, 7, cap=STROH2); k.rod(HOLZ2, (-.26, .47, 0), (.26, .47, 0), .025, 4); k.ball(STROH3, (0, .64, 0), .085, 0); lat(k, [(.18, .69), (.09, .71), (.08, .78), (0, .79)], 0x2c2622, 9)
def schilde21(k, p, n=3, ry=0):
    """Bemalte Rundschilde (Tigerfratze) an einer Stange"""
    with k.at(p, ry): [k.rod(HOLZ, (e * (n * .19), 0, 0), (e * (n * .19), .5, 0), .025, 4) for e in (1, -1)]; k.rod(HOLZ, (-n * .19, .46, 0), (n * .19, .46, 0), .02, 4); [fratze(k, ((i - (n - 1) / 2) * .36, .3, .05), .165) for i in range(n)]
def fratze(k, p, r=.165, ry=0, rx=-.12):
    """Rundschild mit Dämonenfratze"""
    with k.at(p, ry, 1, rx):
        rng(k, HOLZ2, (0, 0, -.02), r * 1.04, .035, 12); disc(k, T, (0, 0, .016), r * .98, 12); disc(k, 0xf0c050, (0, -r * .05, .02), r * .62, 10)
        for e in (1, -1): disc(k, KALK, (e * r * .26, r * .14, .026), r * .17, 7); disc(k, 0x1c1512, (e * r * .26, r * .12, .03), r * .07, 6); k.add([(e * r * .1, r * .3, .028), (e * r * .5, r * .5, .028), (e * r * .45, r * .32, .028)], [(0, 1, 2)[::-e]], 0xc8402e, jit=0)
        bx(k, 0xa03024, (0, -r * .5, .02), (r * .62, r * .24, .012)); [bx(k, KALK, (x * r, -r * .42, .026), (r * .1, r * .15, .01)) for x in (-.2, -.07, .07, .2)]; k.cone(ORA, (0, -r * .16, .02), r * .12, r * .3, 4, (-.2, 0, 0))
def lanzen(k, p, ry=0, w=.8, n=5):
    """Ständer mit Dreizacken (Dangpa) und Mondsicheln (Woldo)"""
    with k.at(p, ry):
        [k.beam(HOLZ, (e * w / 2, 0, q * .14), (e * w / 2, .56, 0), .045, .045, 0) for e in (1, -1) for q in (1, -1)]; [bx(k, HOLZ2, (0, y, 0), (w + .1, .05, .06)) for y in (.2, .52)]
        for i in range(n):
            x = -w / 2 + w * (i + .5) / n; k.rod(HOLZ2, (x, .02, .05), (x, .98, .0), .014, 4); k.cyl(0xc8402e, (x, .94, .0), .035, .05, 5, .5)
            if i % 2: [k.cone(0xd0d6db, (x + e * .055, .98, 0), .014, .13 if e else .2, 3) for e in (-1, 0, 1)]; bx(k, 0xd0d6db, (x, .975, 0), (.13, .022, .02))
            else: k.add([(x, .97, .01), (x + .07, 1.04, 0), (x + .08, 1.16, 0), (x + .02, 1.28, 0), (x - .01, 1.1, 0), (x - .02, .98, 0), (x, .97, -.01)], [(0, 1, 2, 3, 4, 5), (6, 5, 4, 3, 2, 1)], 0xd0d6db)
def reissack(k, p, rows=2, n=3, ry=0): E.tawara(k, p, rows, n, ry)
def ross21(k, p, ry=0, c=0x8a5a34, s=.94, mane=0x2a1d16):
    nag(k, p, ry, c, s, True, mane, 'pony')
    with k.at(p, ry, s): [k.cone(0xc8402e, (e * .1, .34, .2), .025, -.09, 5) for e in (1, -1)]
# ====================================================================== Haupthallen
def hall_0_21(k):                                                       # Lager: Dorfvorsteherhof mit großem Strohdachhaus und Seitenflügel, Krugterrasse, Wächterpfähle, Gemüsebeet, Steinmauer mit Strohkappe
    bod(k, 5.85, 5.85, GND); gidan(k, (0, 0, -1.35), 3.5, 1.65, .18, (0,), 0xa79c8a, .7, 2)
    wand(k, (0, .18, -1.45), 3.0, 1.15, .82, 'fvovf', 'wf', None, LEHM); choga(k, (0, 1.0, -1.45), 3.0, 1.15, .82, .32); veranda(k, (0, .18, -.75), 1.8, .28, .13)
    wand(k, (-1.95, 0, .55), .95, 1.7, .72, 'b', 'sfs', None, LEHM2); choga(k, (-1.95, .72, .55), 1.7, .95, .6, .22, PI / 2); schlot21(k, (2.2, 0, -1.6), .95)
    krugterrasse(k, (1.95, 0, -.2), 1.15, .65, 0, 7); feld_reis(k, (1.75, 0, 1.0), 1.3, .85, 1); damjang(k, (.75, 2.35), (2.55, 2.35), .5, .2, True, True); damjang(k, (-2.55, 2.35), (-.75, 2.35), .5, .2, True, True)
    waechter(k, (-.62, 0, 2.5), 1.05, .1); waechter(k, (.62, 0, 2.5), .95, -.1, True); feuerstelle(k, (.15, 0, .55)); chilimatte(k, (.7, 0, .1), .5, .36, .2); tragegestell(k, (-1.1, 0, -.35), .6); baum21(k, (-2.35, 0, 1.95), .95, 'kaki'); sotdae(k, (2.55, 0, 1.9), 1.7)
    [standarte(k, (e * 1.65, 0, -.35), 1.75, .42, .62) for e in (1, -1)]; leute(k, (-.4, 0, .9), .5, T, 0xe0b890); leute(k, (.6, 0, 1.3), -2.4, PUTZ, 0xe0b890); k.mark('spots', (0, 0, 2.2), PI)
def hall_1_21(k):                                                       # Dorf: Amtshof (Dongheon) mit Ziegeldach auf Podest, offene Diele, Seitenhaus, Hofmauern, Tor, Trommel
    bod(k, 5.85, 5.85, GND); gidan(k, (0, 0, -1.45), 3.9, 1.9, .3, (0,), GRA, .8)
    wand(k, (0, .3, -1.6), 3.3, 1.3, 1.0, 'fvooovf', 'ff', None, PUTZ, 0, ROT, True); giwa(k, (0, 1.48, -1.6), 3.3, 1.3, .95, .36, fest=True, figuren=True); veranda(k, (0, .3, -.82), 2.3, .22, .1); bx(k, 0x1f2a34, (0, 1.16, -.86), (.62, .2, .03)); [qd(k, GOLD, (x, 1.2, -.842), (.09, .11)) for x in (-.18, 0, .18)]
    for e in (1, -1): damjang(k, (e * 2.6, -.9), (e * 2.6, 2.3), .62); damjang(k, (e * 2.6, 2.3), (e * .62, 2.3), .62)
    hoftor(k, (0, 0, 2.3), 1.0, 1.15, fest=True); wand(k, (-1.95, .08, .65), .9, 1.5, .78, 'b', 'fpf', None, PUTZ); bx(k, GRA2, (-1.95, 0, .65), (1.05, .09, 1.65)); giwa(k, (-1.95, .86, .65), 1.5, .9, .55, .22, PI / 2, gi=0)
    krugterrasse(k, (1.95, 0, -.15), 1.0, .6, 0, 6); trommel21(k, (1.75, 0, .95), 1.15, -.5); brunnen21(k, (.75, 0, .75), .9); baum21(k, (2.05, 0, 1.75), .85, 'ginkgo'); E.kiefer(k, (-2.1, 0, 1.85), .95); [laterne21(k, (e * .72, 0, -.1), .95) for e in (1, -1)]
    [standarte(k, (e * 2.25, 0, -.55), 2.0, .46, .7) for e in (1, -1)]; leute(k, (-.55, 0, 1.2), .3, T, 0xe0b890); schlot21(k, (2.45, 0, -2.2), 1.0); k.mark('spots', (0, 0, 2.7), PI)
def hall_2_21(k):                                                       # Stadt: Thronhalle auf doppelter Steinterrasse mit Geländer, zweistufigem Dach, Rangsteinen, Wandelgängen und Drachenpfeilern
    bod(k, 5.9, 5.9, GND); [bx(k, mix(GRA3, GRA, (i + j) % 2 * .5), (-1.1 + i * .55 - .0, .02, .6 + j * .52), (.53, .045, .5)) for i in range(5) for j in range(4)]
    gidan(k, (0, 0, -1.35), 4.6, 2.7, .28, (0,), GRA, 1.1); gidan(k, (0, .28, -1.42), 3.9, 2.15, .26, (0,), GRA3, .9)
    for W, z0, z1, y in ((4.5, -.05, -2.6, .28), (3.8, -.4, -2.4, .54)):   # Steingeländer
        for e in (1, -1): [(bx(k, GRA3, (e * x, y, z0), (.08, .24, .08)), k.ball(GRA3, (e * x, y + .27, z0), .05, 0)) for x in (.72, W * .32, W * .5 - .04)]; bx(k, GRA, (e * (W / 4 + .33), y + .13, z0), (W / 2 - .72, .05, .05)); bx(k, GRA, (e * (W / 2 - .04), y + .13, (z0 + z1) / 2), (.05, .05, z0 - z1)); [bx(k, GRA3, (e * (W / 2 - .04), y, z0 + (z1 - z0) * i / 4), (.08, .24, .08)) for i in range(1, 5)]
    wand(k, (0, .54, -1.5), 3.1, 1.5, 1.0, 'pPvPp', 'pp', 'pwp', PUTZ, 0, ROT, True); [saeule(k, (x, .54, -.68), 1.0, .06) for x in (-1.5, -.9, -.32, .32, .9, 1.5)]; malerei(k, (0, 1.5, -1.44), 3.2, 1.62)
    dachkranz(k, (0, 1.7, -1.44), 3.2, 1.62, 2.2, .95, .5, .4); wand(k, (0, 2.1, -1.5), 2.15, .9, .48, 'PpPpP', 'P', None, PUTZ, 0, ROT, True); giwa(k, (0, 2.75, -1.5), 2.2, .95, .85, .4, fest=True, figuren=True, lift=.3); bx(k, 0x1f2a34, (0, 2.24, -1.02), (.6, .22, .03), (.15, 0, 0)); [k.box(GOLD, (x, 2.29, -1.0), (.09, .12, .012), (.15, 0, 0), b=0) for x in (-.16, .0, .16)]
    for e in (1, -1):                                                   # Wandelgang und Ecktürmchen
        bx(k, GRA2, (e * 2.45, 0, .85), (.62, .12, 2.5)); [saeule(k, (e * 2.22, .12, -.25 + i * .55), .72, .042) for i in range(5)]; bx(k, PUTZ, (e * 2.62, .12, .85), (.1, .72, 2.4)); bx(k, GRUN, (e * 2.45, .8, .85), (.5, .07, 2.45)); giwa(k, (e * 2.45, .88, .85), 2.45, .5, .38, .16, PI / 2, gi=0, n=2, fs=.7, fest=True)
        [laterne21(k, (e * 1.35, 0, z), 1.0) for z in (.35,)]; standarte(k, (e * 1.55, .28, -.25), 2.1, .5, .75); [bx(k, GRA2, (e * .75, .06, .75 + i * .42), (.09, .2, .07)) for i in range(4)]
        k.cyl(0x9a7a3a, (e * .85, .54, -.25), .1, .1, 8, 1.35); k.ball(EMBER, (e * .85, .66, -.25), .07, 0, m='g'); k.mark('smoke', (e * .85, .78, -.25))
    hoftor(k, (0, 0, 2.5), 1.35, 1.3, fest=True); [damjang(k, (e * .78, 2.5), (e * 2.7, 2.5), .7) for e in (1, -1)]; [E.kiefer(k, (e * 2.5, 0, -2.35), 1.0) for e in (1, -1)]; [leute(k, (e * .45, .06, 1.7), PI, T, 0xe0b890) for e in (1, -1)]; k.mark('spots', (0, 0, 2.8), PI)
# ====================================================================== Wohnhäuser
def fhome_21_0(k):                                                      # a: Lehmhaus mit rundem Strohdach, Diele, Krüge, Kohlbeet, Steinmäuerchen
    bod(k, 2.85, 2.85, GND); bx(k, 0xa79c8a, (0, 0, -.6), (1.95, .12, 1.15)); wand(k, (0, .12, -.65), 1.7, .85, .66, 'fvo', 'f', None, LEHM); choga(k, (0, .78, -.65), 1.7, .85, .62, .24); veranda(k, (.3, .1, -.12), 1.0, .2, .1)
    krugterrasse(k, (.95, 0, .35), .62, .42, 0, 4); feld_reis(k, (-.65, 0, .85), 1.1, .6, 1); damjang(k, (.15, 1.25), (1.25, 1.25), .4, .17, True, True); tragegestell(k, (-1.1, 0, .0), .4); standarte(k, (-1.15, 0, -1.1), 1.35, .32, .46, zier=False)
def fhome_21_0_b(k):                                                    # b: Hakenhof: zwei Strohdachhäuser über Eck, Schweinekoben, Chilis auf der Matte
    bod(k, 2.85, 2.85, GND); wand(k, (-.2, .08, -.8), 1.6, .72, .62, 'pvf', 'w', None, LEHM); bx(k, 0xa79c8a, (-.2, 0, -.78), (1.75, .09, .9)); choga(k, (-.2, .7, -.8), 1.6, .72, .56, .2); wand(k, (.85, 0, .15), .7, 1.0, .55, 's', 'sb', None, LEHM2); choga(k, (.85, .55, .15), 1.0, .7, .5, .16, PI / 2)
    chilimatte(k, (-.2, 0, .15), .55, .38, .1); feuerstelle(k, (-.85, 0, .3), .8); feld_reis(k, (-.45, 0, .95), 1.3, .5, 2); onggi(k, (.25, 0, -.2), .8); onggi(k, (.42, 0, -.08), .65); sotdae(k, (-1.2, 0, -.05), 1.25); standarte(k, (1.2, 0, -1.05), 1.3, .32, .46, zier=False)
def fhome_21_0_c(k):                                                    # c: Fischer- oder Bauernhaus am Nassfeld, Holzstapel, Kakibaum
    bod(k, 2.85, 2.85, GND); wand(k, (.35, .1, -.7), 1.35, .9, .64, 'ov', 'sf', None, LEHM2); bx(k, 0xa79c8a, (.35, 0, -.66), (1.55, .11, 1.1)); choga(k, (.35, .74, -.7), 1.35, .9, .66, .24); schlot21(k, (1.22, 0, -1.0), .7, .8)
    feld_reis(k, (.3, 0, .85), 1.7, .75, 0); baum21(k, (-.95, 0, -.75), .82, 'kaki'); [k.rod(mix(BARK, HOLZ2, k.R()), (-1.15, .06 + j * .09, .1 + i * .1 + j * .05), (-.65, .06 + j * .09, .1 + i * .1 + j * .05), .045, 6) for j in range(3) for i in range(3 - j)]; standarte(k, (-1.15, 0, .75), 1.3, .32, .46, zier=False)
def fhome_21_1(k):                                                      # a: Ziegelhaus mit Seitenflügel (Hakenform), Diele, Hofmauer mit Tor
    bod(k, 2.9, 2.9, GND); gidan(k, (.0, 0, -.78), 2.35, 1.05, .16, (.2,), GRA, .45, 2); wand(k, (0, .16, -.82), 2.05, .8, .72, 'fvof', 'w', None, PUTZ); giwa(k, (0, .88, -.82), 2.05, .8, .58, .24); wand(k, (-.82, .08, .1), .62, .95, .68, 'f', 'pf', None, PUTZ); bx(k, GRA2, (-.82, 0, .1), (.74, .09, 1.05)); giwa(k, (-.82, .76, .15), 1.05, .62, .44, .18, PI / 2, gi=0, n=2, fs=.75)
    damjang(k, (.35, 1.25), (1.28, 1.25), .46, .17); damjang(k, (-1.28, 1.25), (-.45, 1.25), .46, .17); hoftor(k, (-.05, 0, 1.25), .62, .8); krugterrasse(k, (.95, 0, .2), .6, .42, 0, 4); schlot21(k, (1.25, 0, -.35), .72, .8); standarte(k, (1.2, 0, .8), 1.35, .34, .48, zier=False)
def fhome_21_1_b(k):                                                    # b: Töpferhaus: Ziegelhaus, Hangofen mit Glut, Krüge in Reihen
    bod(k, 2.9, 2.9, GND); wand(k, (-.25, .12, -.8), 1.8, .85, .72, 'fvf', 'f', None, PUTZ); bx(k, GRA2, (-.25, 0, -.77), (1.98, .13, 1.0)); giwa(k, (-.25, .84, -.8), 1.8, .85, .6, .22)
    with k.at((.65, 0, .55), -.35): [k.blob(mix(LEHM2, ZIE, .3 + .1 * i), (0, .02, .35 - i * .34), (.3 - .02 * i, .26 + .05 * i, .26), 1, .05) for i in range(3)]; bx(k, DUNK, (0, .02, .585), (.2, .2, .03)); k.ball(EMBER, (0, .08, .6), .06, 0, m='g'); k.mark('fire', (0, .1, .62)); k.cyl(ZIE, (0, .25, -.42), .07, .35, 7, .85); k.mark('smoke', (0, .66, -.42))
    [onggi(k, (-1.1 + i * .3, 0, .95 - (i % 2) * .08), .85) for i in range(4)]; [onggi(k, (-1.0 + i * .28, 0, .5), .6, False) for i in range(3)]; bx(k, HOLZ2, (-.85, 0, .1), (.6, .2, .22)); [lat(k, [(.03, .2), (.05, .26), (.02, .33)], c, 7, (-1.02 + i * .16, 0, .1)) for i, c in enumerate((0xa8c4b0, 0xdfe6dc, 0xa8c4b0))]; standarte(k, (1.2, 0, -.95), 1.45, .34, .48, zier=False)
def fhome_21_1_c(k):                                                    # c: Gasthaus: Ziegelhaus mit offener Schankdiele, Sitzpodest, Seidenlaternen
    bod(k, 2.9, 2.9, GND); wand(k, (.1, .1, -.8), 2.1, .85, .74, 'ovof', 'w', None, 0xe6d6b4); bx(k, GRA2, (.1, 0, -.75), (2.3, .11, 1.05)); giwa(k, (.1, .84, -.8), 2.1, .85, .62, .24, gi=0)
    [veranda(k, (x, 0, .45), .72, .55, .18) for x in (-.65, .4)]; [(bx(k, HOLZ, (x, .18, .45), (.26, .07, .2)), lat(k, [(.03, .25), (.045, .27)], KALK, 6, (x, 0, .45))) for x in (-.65, .4)]; [lichtpfahl(k, (x, 0, 1.12), .85, r) for x, r in ((-1.1, 1), (.95, -1))]; onggi(k, (1.15, 0, -.1), .95); onggi(k, (1.2, 0, .22), .75)
    k.rod(HOLZ, (-1.2, 0, -.1), (-1.2, 1.25, -.1), .02, 4); lat(k, [(.05, 1.05), (.1, 1.15), (.05, 1.28)], STROH, 7, (-1.2, 0, -.1)); baum21(k, (-1.05, 0, -1.1), .6, 'kaki'); standarte(k, (.0, 0, 1.2), 1.1, .3, .42, zier=False)
def fhome_21_2(k):                                                      # a: Gelehrtenhof (Yangban): hohes Fußwalmdach, erhöhte Pavillonecke auf Pfosten, Ziermauer, Kiefer
    bod(k, 2.95, 2.95, GND); gidan(k, (-.15, 0, -.72), 2.45, 1.2, .24, (-.35,), GRA, .5, 3); wand(k, (-.35, .24, -.78), 1.85, .95, .85, 'fvpf', 'ff', None, PUTZ); giwa(k, (-.35, 1.09, -.78), 1.85, .95, .75, .28, figuren=False)
    with k.at((.98, 0, -.2)): [k.rod(GRA2, (x, 0, z), (x, .3, z), .05, 6) for x in (-.34, .34) for z in (-.34, .34)]; bx(k, HOLZ, (0, .28, 0), (.86, .06, .86)); pavillon(k, (0, .34, 0), .68, .68, .72, .42, 2, 2, False, .2)
    damjang(k, (-1.32, 1.28), (.55, 1.28), .46, .16); krugterrasse(k, (-.95, 0, .3), .6, .42, 0, 4); E.kiefer(k, (.25, 0, .55), .75); laterne21(k, (-.25, 0, .7), .75); standarte(k, (1.2, 0, .95), 1.5, .36, .52)
def fhome_21_2_b(k):                                                    # b: Stadthaus der Händler: Laden zur Straße, Obergeschoss, Stoffballen, Laternen
    bod(k, 2.95, 2.95, GND); gidan(k, (0, 0, -.62), 2.45, 1.35, .14, (), GRA); wand(k, (0, .14, -.68), 2.2, 1.1, .75, 'vovo', 'fw', None, PUTZ); dachkranz(k, (0, .9, -.68), 2.2, 1.1, 1.75, .75, .28, .24, False, .16); wand(k, (0, 1.12, -.68), 1.7, .7, .5, 'FpF', 'F', None, PUTZ); giwa(k, (0, 1.62, -.68), 1.7, .7, .6, .26)
    bx(k, HOLZ2, (-.45, 0, .42), (1.0, .26, .3)); [k.rod(c, (-.8 + i * .17, .3, .3), (-.8 + i * .17, .3, .54), .045, 7, m='t' if c is T else 'v') for i, c in enumerate((T, KALK, 0xc8402e, GELB, T))]; [ballen(k, (x, 0, .5), .9, KALK) for x in (.45, .8)]; [seidenlicht(k, (x, .56, .02), 1.0) for x in (-.55, .55)]; lichtpfahl(k, (1.2, 0, 1.0), .95, -1); standarte(k, (-1.15, 0, .95), 1.6, .38, .56)
def fhome_21_2_c(k):                                                    # c: Vierkanthof mit Torbau, Innenhof und Lotosbecken
    bod(k, 2.95, 2.95, GND); wand(k, (0, .1, -.92), 2.3, .72, .8, 'fvovf', 'w', None, PUTZ); bx(k, GRA2, (0, 0, -.88), (2.5, .11, .9)); giwa(k, (0, .9, -.92), 2.3, .72, .58, .22)
    for e in (1, -1): wand(k, (e * .98, .06, .15), .55, 1.0, .68, 'f', 'pf' if e < 0 else 'fp', None, PUTZ); bx(k, GRA2, (e * .98, 0, .15), (.65, .07, 1.1)); giwa(k, (e * .98, .74, .22), 1.1, .55, .4, .15, PI / 2, gi=0, n=2, fs=.7)
    lat(k, [(.3, 0), (.29, .1)], GRA2, 10, (0, 0, .1), cap=0x4f93a4); [disc_(k, (x, .115, z), .06) for x, z in ((.1, .15), (-.08, .02))]; k.ball(0xf3a8bc, (.02, .13, .12), .035, 0); [damjang(k, (e * .4, 1.2), (e * 1.3, 1.2), .5, .17) for e in (1, -1)]; hoftor(k, (0, 0, 1.2), .72, .95); standarte(k, (1.22, 0, .92), 1.55, .34, .5)
def disc_(k, p, r=.07, c=0x5f9a4a): E.ori(k, [(p[0] + math.cos(a / 7 * TAU) * r, p[1], p[2] + math.sin(a / 7 * TAU) * r) for a in range(7)], c)
# ====================================================================== Volksbau: Pavillon im Lotosteich
def uniq_21(k):                                                         # Zweigeschossiger Festpavillon auf Granitpfeilern im viereckigen Lotosteich, Steinbrücke, Kiefern, Drachenboot
    bod(k, 4.45, 4.45, GND, 22); bx(k, GRA2, (0, 0, -.1), (4.1, .16, 3.7)); bx(k, 0x3f7f86, (0, .1, -.1), (3.8, .075, 3.4)); qz(k, 0x5a9aa0, (0, .178, -.1), (3.5, 3.1))
    for a, b, w, d in ((0, 1.72, 4.1, .16), (0, -1.92, 4.1, .16), (1.97, -.1, .16, 3.5), (-1.97, -.1, .16, 3.5)): bx(k, GRA3, (a, .12, b), (w, .12, d))
    gidan(k, (0, .1, -.35), 3.0, 2.0, .22, (), GRA); [k.box(GRA3, (x, .32, z), (.13, .62, .13), b=.02) for x in (-1.2, -.72, -.24, .24, .72, 1.2) for z in (-1.1, -.6, -.1, .4)]
    bx(k, ROT, (0, .92, -.35), (2.85, .06, 1.95)); bx(k, GRUN, (0, .98, -.35), (2.9, .07, 2.0)); bx(k, T, (0, 1.0, -.35), (2.915, .035, 2.015)); bx(k, HELL, (0, 1.05, -.35), (2.8, .035, 1.9)); pavillon(k, (0, 1.07, -.35), 2.5, 1.62, .85, 1.0, 6, 4, True, .42, True, True, .5, True)
    [E.zwei(k, [(x - .19, 1.72, .47), (x + .19, 1.72, .47), (x + .19, 1.88, .46), (x - .19, 1.88, .46)], T) for x in (-1.0, 0, 1.0)]
    for i in range(5): bx(k, mix(GRA3, GRA, i % 2 * .6), (0, .2 + .035 * (2 - abs(i - 2)), .78 + i * .24), (.62, .07, .235))
    [bx(k, GRA3, (e * .32, .2, .78 + i * .32), (.07, .3, .07)) for e in (1, -1) for i in range(4)]; [bx(k, GRA, (e * .32, .4, 1.26), (.05, .05, 1.05)) for e in (1, -1)]
    P = [(-1.6, .7), (-1.35, 1.05), (-1.7, 1.2), (1.45, .8), (1.7, 1.15), (1.2, 1.2), (-1.72, -.6), (1.72, -.9), (-1.7, -1.5), (-1.0, .95)]
    for i, (x, z) in enumerate(P): disc_(k, (x, .19 + .002 * i, z), k.R(.1, .15), mix(0x5f9a4a, 0x7fb05a, k.R())); i % 2 == 0 and (lat(k, [(.02, 0), (.06, .05), (.045, .1)], [0xf3a8bc, 0xf9ccd6], 6, (x + .03, .2, z), k.R(), GELB))
    with k.at((1.25, .17, 1.35), .9): k.blob(0x6a4a34, (0, .03, 0), (.1, .05, .26), 1, 0); bx(k, HELL, (0, .06, 0), (.12, .02, .3)); k.rod(ROT, (0, .06, .22), (0, .18, .3), .02, 4); k.ball(GOLD, (0, .2, .31), .03, 0)
    [E.kiefer(k, (e * 1.85, 0, -2.0), .7) for e in (1, -1)]; [laterne21(k, (e * .75, 0, 2.0), .75) for e in (1, -1)]; [standarte(k, (e * 1.95, 0, 1.95), 1.9, .48, .7) for e in (1, -1)]; k.mark('spots', (0, 0, 2.05), PI)
# ====================================================================== Höfe (3 × 3)
def n21_barracks_0(k):                                                  # Übungshof: Strohdachkaserne, Puppen mit Hut, Schildständer mit Fratzen, Dreizacke, Trommel
    bod(k, 4.45, 4.45, GND); bx(k, 0xa79c8a, (0, 0, -1.4), (3.7, .13, 1.2)); wand(k, (0, .13, -1.45), 3.4, .95, .74, 'sbvsbvs', 's', None, LEHM); choga(k, (0, .87, -1.45), 3.4, .95, .72, .26)
    sand(k, (0, 0, .55), 2.7, 1.5); [puppe21(k, (x, 0, z), r) for x, z, r in ((-.85, .35, .2), (.0, .15, 0), (.85, .35, -.2))]; schilde21(k, (1.6, 0, -.5), 2, -.3); lanzen(k, (-1.65, 0, -.4), .3, .7, 5); trommel21(k, (-1.75, 0, .75), 1.0, .5); [damjang(k, a, b, .42, .17, True, True) for a, b in (((-2.1, 1.85), (-.65, 1.85)), ((.65, 1.85), (2.1, 1.85)))]
    [standarte(k, (e * 2.0, 0, 1.45), 1.6, .42, .6) for e in (1, -1)]; [leute(k, (x, 0, 1.0), r, T, 0xe0b890) for x, r in ((-.45, PI + .3), (.5, PI - .3))]; k.mark('spots', (0, 0, 1.3), PI)
def n21_barracks_1(k):                                                  # Heeresamt: große Ziegelkaserne auf Podest, Flügel, Exerzierplatz, Kommandopodest mit Baldachin, Signalfahnen in fünf Farben
    bod(k, 4.45, 4.45, GND); gidan(k, (0, 0, -1.4), 3.9, 1.3, .24, (0,), GRA, .7); wand(k, (0, .24, -1.45), 3.5, .95, .92, 'fbvbvbf', 'ff', None, PUTZ, 0, ROT); giwa(k, (0, 1.16, -1.45), 3.5, .95, .82, .3)
    for e in (1, -1): wand(k, (e * 1.75, .06, .1), .62, 1.3, .7, 'f', 'fbf', None, PUTZ); bx(k, GRA2, (e * 1.75, 0, .1), (.74, .07, 1.42)); giwa(k, (e * 1.75, .76, .15), 1.35, .62, .46, .16, PI / 2, gi=0, n=2, fs=.75); damjang(k, (e * 2.05, 1.85), (e * .6, 1.85), .46, .17)
    sand(k, (0, 0, .5), 2.3, 1.5); schilde21(k, (.0, 0, -.45), 3); lanzen(k, (-.95, 0, -.3), .0, .6, 4); [puppe21(k, (x, 0, .75), 0) for x in (-.75, .75)]; trommel21(k, (.95, 0, -.25), .95, -.2); hoftor(k, (0, 0, 1.85), .9, 1.0)
    [standarte(k, (-1.0 + i * .5, 0, 1.45), 1.35, .26, .4, c, zier=False) for i, c in enumerate((BLAU, 0xc8402e, GELB, KALK, T)) if i != 2]; standarte(k, (-2.05, 0, 1.45), 1.8, .46, .66); standarte(k, (2.05, 0, 1.45), 1.8, .46, .66); [leute(k, (x, 0, .3), 0, T, 0xe0b890) for x in (-.35, .35)]; k.mark('spots', (0, 0, 1.3), PI)
def n21_range_0(k):                                                     # Bogenplatz: Scheiben am Erdwall, Strohdachstand, Köcherböcke
    bod(k, 4.45, 4.45, GND); stumpf(k, 0x8f7a52, (0, 0, -1.8), 4.0, .75, 3.6, .3, .5); [target(k, (x, .05, -1.3), 0, 1.05) for x in (-1.2, 0, 1.2)]; [E.zwei(k, [(x - .32, .55, -1.72), (x + .32, .55, -1.72), (x + .32, 1.05, -1.74), (x - .32, 1.05, -1.74)], KALK if i % 2 else T) for i, x in enumerate((-1.6, -.6, .6, 1.6))]
    [k.rod(HOLZ, (x, .3, -1.74), (x, 1.12, -1.74), .02, 4) for x in (-1.95, -1.25, -.95, -.25, .25, .95, 1.25, 1.95)]
    with k.at((0, 0, .95)): bx(k, 0xa79c8a, (0, 0, 0), (2.5, .1, 1.05)); [k.rod(HOLZ, (x, .1, z), (x, .95, z), .04, 5) for x in (-1.05, 0, 1.05) for z in (-.38, .38)]; choga(k, (0, .95, 0), 2.1, .76, .58, .24)
    [pfeilbock(k, (x, .1, .55), 0) for x in (-.55, .55)]; stand_(k, (-1.65, 0, .3), .4, .75, 'bow', 4, HOLZ); [leute(k, (x, 0, .1), PI, T, 0xe0b890) for x in (-.55, .55)]; baum21(k, (1.75, 0, 1.7), .8, 'kaki'); [standarte(k, (e * 2.0, 0, -.6), 1.5, .42, .6) for e in (1, -1)]; k.mark('spots', (0, 0, 1.75), PI)
def n21_range_1(k):                                                     # Schützenpavillon: offener roter Pavillon auf Podest, Scheiben, kleiner Hwacha-Übungsstand, Pulverkrüge
    bod(k, 4.45, 4.45, GND); damjang(k, (-2.0, -2.0), (2.0, -2.0), .8, .22); [target(k, (x, 0, -1.55), 0, 1.05) for x in (-1.3, -.45, .4)]
    gidan(k, (-.35, 0, .75), 2.9, 1.4, .24, (0,), GRA, .6); pavillon(k, (-.35, .24, .75), 2.4, .95, .85, .72, 4, 2, True, .32); [pfeilbock(k, (x, .24, .55), 0) for x in (-1.0, .3)]; stand_(k, (-.35, .24, .5), 0, .6, 'bow', 3, HOLZ)
    with k.at((1.6, 0, -.55), .35): [k.beam(HOLZ2, (e * .2, .0, -.3), (e * .2, .5, .05), .06, .06, 0) for e in (1, -1)]; [k.beam(HOLZ2, (e * .2, .0, .3), (e * .2, .5, .05), .06, .06, 0) for e in (1, -1)]; raketenkasten(k, (0, .62, 0), PI, 5, 4, HOLZ2, .52, .4)
    [onggi(k, (x, 0, z), .6) for x, z in ((1.75, .25), (1.95, .4), (1.7, .5))]; [standarte(k, (x, 0, z), 1.9, .48, .7) for x, z in ((-2.05, -.6), (2.05, 1.5))]; k.mark('spots', (.0, 0, 1.95), PI)
def n21_stable_0(k):                                                    # Pferch: Strohdachstall, Bergponys, Tränke, Steinmäuerchen
    bod(k, 4.45, 4.45, GND); bx(k, LEHM, (0, 0, -1.85), (3.5, .85, .12)); [bx(k, LEHM, (e * 1.7, 0, -1.45), (.12, .85, .85)) for e in (1, -1)]; [k.rod(HOLZ, (x, 0, -1.02), (x, .88, -1.02), .045, 5) for x in (-1.7, -.57, .57, 1.7)]; choga(k, (0, .85, -1.45), 3.4, .85, .7, .26); [bx(k, HOLZ2, (x, .3, -1.02), (.06, .05, .8)) for x in ()]
    [ross21(k, p, r, c) for p, r, c in (((-1.1, 0, -1.3), .1, 0x8a5a34), ((0, 0, -1.3), -.1, 0x5a4034), ((-.7, 0, .45), .8, 0xcbb08a), ((.75, 0, .35), -.7, 0x6a4430))]; trough(k, (1.1, 0, -.75), 0, .8, HOLZ); hayb(k, (1.35, 0, -1.4), .1); hayb(k, (1.3, .22, -1.45), .3, .9)
    [damjang(k, a, b, .42, .17, True, True) for a, b in (((-2.0, -.8), (-2.0, 1.75)), ((2.0, -.8), (2.0, 1.75)), ((-2.0, 1.75), (-.55, 1.75)), ((.55, 1.75), (2.0, 1.75)))]; brunnen21(k, (-1.45, 0, 1.2), .85); [standarte(k, (e * .62, 0, 1.75), 1.45, .4, .56) for e in (-1, 1)]; k.mark('spots', (0, 0, 2.0), PI)
def n21_stable_1(k):                                                    # Reiteramt: Ziegelstall mit Boxen, Schmiedeecke, Aufsitzstein, Reitbahn mit Kugelspiel (Gyeokgu)
    bod(k, 4.45, 4.45, GND); gidan(k, (0, 0, -1.45), 4.0, 1.15, .14, (), GRA); wand(k, (0, .14, -1.5), 3.6, .9, .92, None, 'ff', None, PUTZ); boxen(k, (0, .14, -1.05), 4, 3.3, .78, (0x8a5a34, 0xe8e0d0, 0x3a2a22, 0xb98a5a), HOLZ, HOLZ2, DUNK); giwa(k, (0, 1.06, -1.5), 3.6, .9, .78, .3)
    ross21(k, (-.6, 0, .5), .6, 0xe8e0d0, 1.0, 0x9a8a78); [k.rod(ROT, (e * .35 + .9, 0, .9), (e * .35 + .9, .8, .9), .03, 5) for e in (1, -1)]; k.rod(ROT, (.5, .78, .9), (1.3, .78, .9), .024, 4); E.zwei(k, [(.58, .5, .9), (1.22, .5, .9), (1.22, .76, .9), (.58, .76, .9)], T); k.ball(0xc8402e, (.6, .06, 1.3), .06, 0); bx(k, GRA2, (-1.35, 0, .2), (.35, .16, .3)); trough(k, (1.6, 0, .1), PI / 2, .8, HOLZ); hayb(k, (-1.75, 0, -.55), .1)
    [damjang(k, (e * 2.05, -.7), (e * 2.05, 1.85), .5, .18) for e in (1, -1)]; baum21(k, (-1.65, 0, 1.55), .8, 'ginkgo'); [standarte(k, (x, 0, 1.75), 1.7, .44, .64) for x in (-.9, 1.75)]; k.mark('spots', (0, 0, 1.8), PI)
def n21_market_0(k):                                                    # Markttag: Stände mit Strohmatten und Tuch, Krüge, Seidenrollen, Fisch, Getreide, Lastträger
    bod(k, 4.45, 4.45, GND)
    for x, c in ((-1.15, T), (1.15, KALK)):
        with k.at((x, 0, -1.2)): [k.rod(HOLZ, (q * .72, 0, z), (q * .72, .95 - .15 * (z > 0), z), .03, 4) for q in (1, -1) for z in (-.45, .45)]; n = 6; [E.zwei(k, [(-.85 + i * 1.7 / n, .78, .62), (-.85 + (i + 1) * 1.7 / n, .78, .62), (-.85 + (i + 1) * 1.7 / n, 1.02, -.55), (-.85 + i * 1.7 / n, 1.02, -.55)], (c, STROH3 if c == T else T)[i % 2]) for i in range(n)]; bx(k, HOLZ2, (0, 0, .1), (1.3, .26, .5))
    [k.rod(c, (-1.65 + i * .17, .31, -1.28), (-1.65 + i * .17, .31, -.95), .045, 7, m='t' if c is T else 'v') for i, c in enumerate((0xc8402e, T, GELB, KALK, BLAU, 0xd67a9a, T))]; [korb(k, (.7 + i * .3, .26, -1.1), .8, c) for i, c in enumerate((0xd2321e, 0xf0e6c8, 0x7faa48, 0xe8702a))]
    [onggi(k, (x, 0, z), s) for x, z, s in ((-1.75, .35, 1.0), (-1.4, .3, .85), (-1.6, .7, .7), (-1.3, .65, .6))]; reissack(k, (1.55, 0, .6), 2, 3, .2); bx(k, STROH2, (.15, 0, .35), (1.0, .055, .6)); [k.blob(mix(0x9ab4c0, 0x6f8fa0, k.R()), (-.2 + i * .17, .075, .3 + (i % 2) * .16), (.05, .02, .11), 0, .05) for i in range(5)]; chilimatte(k, (.45, .03, 1.15), .5, .34, .1); tragegestell(k, (-.5, 0, 1.45), -.4)
    [leute(k, (x, 0, z), r, c, 0xe0b890) for x, z, r, c in ((-1.1, -.45, PI, T), (1.1, -.45, PI, KALK), (.1, .95, PI, 0xd67a9a))]; [lichtpfahl(k, (e * 1.95, 0, 1.3), 1.05, -e) for e in (1, -1)]; [standarte(k, (e * 2.05, 0, -.35), 1.6, .44, .64) for e in (1, -1)]; k.mark('spots', (0, 0, 1.2), PI)
def n21_market_1(k):                                                    # Kaufhalle (Sijeon): lange Ladenzeile mit Obergeschoss, Vorhänge, Celadon, Ginseng, Lastkarren
    bod(k, 4.45, 4.45, GND); gidan(k, (0, 0, -1.35), 4.1, 1.35, .15, (), GRA); wand(k, (0, .15, -1.45), 3.7, 1.0, .82, 'ovovovo', 'ff', None, PUTZ); dachkranz(k, (0, .98, -1.45), 3.7, 1.0, 2.5, .7, .3, .28, False, .18); wand(k, (0, 1.22, -1.45), 2.4, .65, .48, 'FpFpF', 'F', None, PUTZ); giwa(k, (0, 1.7, -1.45), 2.4, .65, .62, .28)
    [seidenlicht(k, (x, .62, -.62), 1.05) for x in (-1.3, -.45, .45, 1.3)]; bx(k, HOLZ2, (-1.05, 0, -.3), (1.5, .28, .32)); [lat(k, [(.03, 0), (.06, .06), (.055, .1), (.025, .15), (.035, .18)], [0x9ec4ae, 0x86b29a, 0x9ec4ae, 0x86b29a], 8, (-1.65 + i * .24, .28, -.3)) for i in range(6)]; [ballen(k, (x, 0, -.25), 1.0, KALK) for x in (.7, 1.05, 1.4)]; ballen(k, (.88, .18, -.25), .95, 0xd9c08a)
    karre(k, (.95, 0, .85), .3, None, HOLZ2, 1.1); reissack(k, (.95, .28, .85), 1, 2, .3); [onggi(k, (-1.75 + i * .3, 0, .6), .85 - .1 * (i % 2)) for i in range(4)]; [leute(k, (x, 0, z), r, c, 0xe0b890) for x, z, r, c in ((-.7, .15, PI, T), (.15, .4, 2.6, KALK), (-.2, 1.2, .4, 0xd67a9a))]
    baum21(k, (1.8, 0, 1.65), .75, 'ginkgo'); [standarte(k, (x, 0, z), 1.8, .46, .66) for x, z in ((-2.0, 1.45), (2.05, -.35))]; k.mark('spots', (0, 0, 1.6), PI)
def n21_temple_0(k):                                                    # Bergklause: Gebetshalle mit Strohdach, dreistöckige Steinpagode, Heilkräuter
    bod(k, 4.45, 4.45, GND); gidan(k, (-.35, 0, -1.3), 2.7, 1.4, .22, (0,), 0xa79c8a, .5); wand(k, (-.35, .22, -1.35), 2.2, 1.0, .78, 'pvPp', 'wf', None, PUTZ, 0, ROT, True); choga(k, (-.35, 1.16, -1.35), 2.2, 1.0, .74, .3); heil(k, (-.35, 1.1, -.7), .11)
    pagode(k, (1.35, 0, -.35), 3, 1.0); beet(k, (-1.35, 0, .55), 1.1, .6, 5, 0, (0x8e6bd8, 0x7fae4a, 0xf2b705, 0x5f9440), GRA2); kessel(k, (-.15, 0, .55), .9, 0x4a3a30); [onggi(k, (x, 0, z), .6) for x, z in ((.35, .4), (.55, .55))]; [laterne21(k, (x, 0, z), .85) for x, z in ((.75, 1.3), (-.65, 1.4))]
    baum21(k, (1.7, 0, 1.35), .85, 'ume'); E.kiefer(k, (1.85, 0, -1.75), .9); wimpel(k, (-1.75, 1.05, -.6), (1.35, 1.5, -.35), 9, .25, (T, 0xc8402e, GELB, KALK, BLAU)); leute(k, (.35, 0, .95), PI, 0x9a9a92, 0xe0b890); standarte(k, (-1.95, 0, 1.55), 1.5, .42, .6); k.mark('spots', (0, 0, 1.85), PI)
def n21_temple_1(k):                                                    # Kloster der Heiler: Haupthalle in Dancheong auf Podest, Glockenpavillon, fünfstöckige Pagode, Laternen
    bod(k, 4.45, 4.45, GND); gidan(k, (0, 0, -1.35), 3.4, 1.65, .32, (0,), GRA, .7); wand(k, (0, .32, -1.42), 2.7, 1.1, .95, 'pvPvp', 'pf', None, 0xf0dcae, 0, ROT, True); [saeule(k, (x, .32, -.72), .95, .05) for x in (-1.35, -.45, .45, 1.35)]; malerei(k, (0, 1.23, -1.36), 2.8, 1.24); giwa(k, (0, 1.43, -1.36), 2.8, 1.24, .95, .36, fest=True, figuren=True, lift=.3); heil(k, (0, 1.05, -.63), .11)
    gidan(k, (1.45, 0, .45), 1.15, 1.15, .16, (), GRA); pavillon(k, (1.45, .16, .45), .8, .8, .85, .5, 2, 2, True, .26, False, True, .5); glocke21(k, (1.45, .4, .45), 1.05); pagode(k, (-1.35, 0, .35), 5, .92)
    [beet(k, (x, 0, 1.55), .95, .5, 4, 0, (0x8e6bd8, 0x7fae4a, 0xf2b705), GRA2) for x in (-1.3,)]; [laterne21(k, (e * .5, 0, .15), .9) for e in (1, -1)]; kessel(k, (.45, 0, 1.25), .85, 0x4a3a30); E.kiefer(k, (-1.95, 0, -.6), .7); baum21(k, (1.75, 0, 1.65), .7, 'ume'); wimpel(k, (-1.35, 1.6, .35), (1.1, 1.35, .45), 9, .25, (T, 0xc8402e, GELB, KALK, BLAU)); standarte(k, (-2.0, 0, 1.6), 1.6, .44, .64); k.mark('spots', (0, 0, 1.9), PI)
def n21_siege_0(k):                                                     # Pulverwerk: Hwacha in Arbeit, Pfeilbündel, Pulverkrüge, Mörser, Werkdach
    bod(k, 4.45, 4.45, GND)
    with k.at((0, 0, -1.4)): bx(k, 0xa79c8a, (0, 0, 0), (3.8, .1, 1.15)); [k.rod(HOLZ, (x, .1, z), (x, 1.05, z), .05, 6) for x in (-1.7, -.57, .57, 1.7) for z in (-.42, .45)]; bx(k, LEHM, (0, .1, -.45), (3.5, .55, .1)); giwa(k, (0, 1.05, 0), 3.4, .9, .72, .3, gi=0); bx(k, HOLZ2, (-1.0, .1, 0), (1.0, .32, .42)); [k.rod(HELL, (-1.4, .45 + (i // 5) * .035, -.14 + (i % 5) * .07), (-.62, .45 + (i // 5) * .035, -.14 + (i % 5) * .07), .013, 4) for i in range(9)]; [k.cyl(0xc8402e, (-.75, .45 + (i // 5) * .035, -.14 + (i % 5) * .07), .024, .12, 5, 1, (0, 0, PI / 2)) for i in range(9)]; [onggi(k, (x, .1, z), .75) for x, z in ((.35, -.1), (.7, .05), (1.05, -.1), (1.4, .05))]
    with k.at((-.35, 0, .55), .45):                                      # Hwacha auf Böcken, ein Rad fehlt noch
        [k.beam(HOLZ2, (e * .3, .36, .55), (e * .26, .3, -.75), .08, .08, 0) for e in (1, -1)]; bx(k, HOLZ2, (0, .3, .0), (.66, .08, .1)); [bx(k, HOLZ, (x, 0, z), (.12, .3, .12)) for x, z in ((-.3, .1), (0, .5))]; rad(k, (.42, .3, .05), .3, 0, 0, HOLZ, .07, HOLZ2)
        with k.at((0, .68, .1), 0, 1, -.3): raketenkasten(k, (0, 0, 0), 0, 7, 5, HOLZ2, .74, .5); bx(k, T, (0, -.31, -.1), (.76, .06, .38))
        rad(k, (-.75, .06, .35), .3, 0, PI / 2 - .12, HOLZ, .07, HOLZ2)
    with k.at((1.35, 0, .7), -.4): bx(k, HOLZ, (0, 0, 0), (.42, .14, .5)); lat(k, [(.11, 0), (.17, .08), (.17, .3), (.19, .34), (.12, .345)], [0x8a6a3a, 0xa07a40, 0x8a6a3a, 0x8a6a3a], 10, (0, .16, 0), cap=DUNK, rx=.5)
    [k.ball(0x4a4e54, (1.6 + (i % 3) * .14 - .1, .07 + (i // 3) * .11, 1.35 + (i % 2) * .12), .07, 0) for i in range(5)]; pfeilbock(k, (.75, 0, 1.35), .2); stp(k, (-1.55, 0, 1.55), 2, 3, .9, .08, .1, HOLZ2, HELL); leute(k, (.35, 0, .55), -1.2, T, 0xe0b890); [standarte(k, (e * 2.0, 0, -.55), 1.7, .46, .66) for e in (1, -1)]; k.mark('spots', (.35, 0, 1.2), PI)
# ====================================================================== kleine Bauten
def n21_tower_0(k):                                                     # Ausguck: Feldsteinsockel, Pfostenplattform mit Strohdach, Leiter, Alarmtrommel
    bod(k, 2.85, 2.85, GND); quader21(k, (0, 0, -.15), 1.35, .7, 1.35, 0, 3, .08, 0xab9f8c); [k.rod(HOLZ, (x * .46, .65, z * .46 - .15), (x * .42, 2.75, z * .42 - .15), .055, 6) for x in (1, -1) for z in (1, -1)]
    [k.beam(HOLZ2, (x * .46, .8, .31), (-x * .43, 1.75, .28), .045, .045, 0) for x in (1, -1)]; [k.beam(HOLZ2, (x * .45, .8, .3), (x * .43, 1.75, -.58), .045, .045, 0) for x in (1, -1)]; bx(k, HELL, (0, 1.85, -.15), (1.25, .07, 1.25)); [bx(k, HOLZ2, (0, 1.92 + .12 * j, -.15 + e * .58), (1.2, .05, .04)) for e in (1, -1) for j in (0, 1, 2)]; [bx(k, HOLZ2, (e * .58, 1.92 + .12 * j, -.15), (.04, .05, 1.2)) for e in (1, -1) for j in (0, 1, 2)]
    tuch(k, (0, 2.2, .47), 1.0, .3, 0, T, KALK, 5); choga(k, (0, 2.72, -.15), .95, .9, .62, .3); trommel21(k, (-.2, 1.92, -.35), .62, .3); ladder(k, (.62, 0, .85), (.42, 1.9, .5)); standarte(k, (-.95, 0, .75), 1.5, .36, .52, zier=False); onggi(k, (.95, 0, .5), .7); k.mark('spots', (0, 0, 1.15), PI)
def n21_tower_1(k):                                                     # Bastion (Podu): hoher Granitturm mit Backsteinbrüstung und rotem Wachhaus unter Ziegeldach
    bod(k, 2.85, 2.85, GND); quader21(k, (0, 0, -.1), 1.75, 1.75, 1.75, 0, 7, .14); bx(k, GRA3, (0, 1.75, -.1), (1.6, .07, 1.6))
    with k.at((0, 1.82, -.1)): zinnen21(k, 1.6, 1.6, 0, 'vhlr', .28, ZIE, .4)
    with k.at((0, 1.82, -.1)): wand(k, (0, 0, 0), 1.05, 1.05, .82, 'PvP', 'FF', None, PUTZ, 0, ROT, True); giwa(k, (0, .98, 0), 1.05, 1.05, .72, .34, fest=True, gi=None, lift=.28, n=3)
    qd(k, HOLZ, (0, 0, .79), (.42, .78)); [bx(k, IRON, (0, y, .77), (.42, .035, .05)) for y in (.2, .5)]; bx(k, GRA3, (0, .76, .74), (.62, .12, .1)); [hang(k, (e * .5, 1.62, .72), .3, .75) for e in (1, -1)]; [standarte(k, (e * 1.1, 0, .85), 1.7, .4, .56) for e in (1, -1)]; k.mark('spots', (0, 0, 1.2), PI)
def n21_arms_0(k):                                                      # Schmiede: Lehmesse mit Blasebalg unter Strohdach, Amboss, Dreizacke, Pfeilspitzen
    bod(k, 2.85, 2.85, GND); bx(k, LEHM2, (-.15, 0, -1.05), (2.1, .8, .12)); [k.rod(HOLZ, (x, 0, z), (x, .85, z), .045, 5) for x in (-1.1, .8) for z in (-.95, -.05)]; choga(k, (-.15, .82, -.5), 1.95, .95, .62, .22)
    with k.at((.95, 0, -.15)): lat(k, [(.34, 0), (.3, .4), (.18, .75), (.13, 1.0), (.15, 1.04)], [LEHM2, ZIE, LEHM2, ZIE], 9, cap=DUNK); bx(k, DUNK, (0, .1, .28), (.24, .24, .06)); k.ball(EMBER, (0, .2, .31), .085, 0, .1, m='g'); k.mark('fire', (0, .22, .34)); k.mark('smoke', (0, 1.12, 0)); bx(k, HOLZ2, (-.48, 0, .05), (.42, .24, .26)); bx(k, HOLZ, (-.48, .24, .05), (.46, .035, .3)); k.rod(HOLZ, (-.68, .12, .05), (-.85, .12, .05), .018, 4)
    anvil(k, (-.1, 0, .35), .3); lanzen(k, (-.75, 0, .15), .1, .6, 4); bx(k, HOLZ2, (.2, 0, .9), (.6, .2, .26)); [k.cone(0xc9ced4, (-.02 + i * .11, .21, .85), .022, .15, 4, (PI / 2, 0, 0)) for i in range(5)]; onggi(k, (1.15, 0, .55), .7); leute(k, (.05, 0, .0), .3, T, 0xe0b890); standarte(k, (-1.15, 0, .95), 1.35, .36, .5, zier=False); k.mark('spots', (-.2, 0, 1.15), PI)
def n21_know_0(k):                                                      # Gelehrtenakademie: Studierhalle in Dancheong, Regenmesser und Himmelskugel, Schriftrollen, Schüler
    bod(k, 2.85, 2.85, GND); gidan(k, (-.1, 0, -.68), 2.3, 1.1, .2, (0,), GRA, .5, 2); wand(k, (-.1, .2, -.72), 1.9, .78, .78, 'pvPp', 'f', None, PUTZ, 0, ROT, True); giwa(k, (-.1, 1.14, -.72), 1.9, .78, .62, .26, fest=True, n=2)
    with k.at((.85, 0, .35)): bx(k, GRA, (0, 0, 0), (.36, .26, .36)); [rng_(k, (0, .55, 0), .22, a, b) for a, b in ((0, 0), (PI / 2, .3), (0, PI / 2 - .4))]; k.ball(0xd9a93a, (0, .55, 0), .07, 0); [k.rod(0x8a6a3a, (math.sin(a) * .15, .26, math.cos(a) * .15), (math.sin(a) * .1, .38, math.cos(a) * .1), .018, 4) for a in (.8, 2.4, 3.9, 5.5)]
    with k.at((-1.0, 0, .3)): bx(k, GRA2, (0, 0, 0), (.24, .22, .24)); k.cyl(0x8a6a3a, (0, .22, 0), .07, .26, 8); k.cyl(DUNK, (0, .478, 0), .055, .01, 8)
    bx(k, HOLZ2, (-.3, .0, .42), (.6, .16, .26)); [k.rod(PAP, (-.48 + i * .13, .19, .34), (-.48 + i * .13, .19, .52), .026, 6) for i in range(4)]; book(k, (-.12, .16, .43), .5, 0); leute(k, (-.3, 0, .1), 0, 0x9fb8c8, 0xe0b890); [leute(k, (x, 0, .95), PI, c, 0xe0b890, .8) for x, c in ((-.55, T), (-.05, KALK))]; baum21(k, (1.05, 0, -1.05), .5, 'ume'); standarte(k, (1.15, 0, .98), 1.4, .36, .5); k.mark('spots', (-.3, 0, 1.2), PI)
def rng_(k, p, r, rx, rz, c=0xb08a3a, n=12):
    with k.at(p, 0, 1, rx, rz): k.tube(c, [(math.cos(i / n * TAU) * r, 0, math.sin(i / n * TAU) * r) for i in range(n + 1)], .016, 4)
def n21_castle_0(k):                                                    # Bergfestung: Granitmauern mit Backsteinzinnen, Bastionen, Torpavillon, Bergfried mit zweistufigem Dach, Signalfeuer
    bod(k, 6.0, 6.0, GND, 24); W = 2.55
    for a, b, l in (((0, -W), 0, 5.1), ((-W, 0), PI / 2, 5.1), ((W, 0), -PI / 2, 5.1)):
        with k.at((a[0], 0, a[1]), PI if a[1] < 0 else -b): quader21(k, (0, 0, 0), l, 1.05, .55, 0, 3, .05, seiten=(0, 2)); zinnen21(k, l - .5, .45, 1.05, 'v')
    for e in (1, -1):
        with k.at((e * 1.65, 0, W)): quader21(k, (0, 0, 0), 1.75, 1.05, .55, 0, 3, .05, seiten=(0, 2)); zinnen21(k, 1.4, .45, 1.05, 'v')
        for z in (W, -W): quader21(k, (e * W, 0, z), .95, 1.4, .95, 0, 4, .07); bx(k, GRA3, (e * W, 1.4, z), (.86, .05, .86)); [k.rod(ROT, (e * W + x * .3, 1.45, z + y * .3), (e * W + x * .3, 1.95, z + y * .3), .035, 6) for x in (1, -1) for y in (1, -1)]; bx(k, GRUN, (e * W, 1.92, z), (.72, .08, .72)); bx(k, T, (e * W, 1.935, z), (.735, .04, .735)); giwa(k, (e * W, 2.0, z), .66, .66, .42, .2, fest=True, gi=None, n=2, fs=.6)
        quader21(k, (e * .72, 0, W), .5, 1.35, .8, 0, 5, .03); standarte(k, (e * .95, 1.35, W + .1), 1.15, .42, .6)
    bx(k, GRA2, (0, 1.2, W), (1.1, .2, .78)); bx(k, GRA3, (0, 1.38, W), (2.0, .07, .86)); pavillon(k, (0, 1.45, W), 1.5, .52, .5, .5, 4, 2, True, .24, True, True, .5); [bx(k, HOLZ2, (e * .42, .04, W + .24), (.04, 1.1, .42)) for e in (1, -1)]
    gidan(k, (0, 0, -.75), 2.9, 2.1, .3, (0,), GRA, .7); wand(k, (0, .3, -.8), 2.3, 1.5, 1.05, 'fpvpf', 'ff', None, PUTZ, 0, ROT, True); dachkranz(k, (0, 1.53, -.8), 2.3, 1.5, 1.6, .85, .45, .34); wand(k, (0, 1.9, -.8), 1.55, .8, .55, 'FPF', 'F', None, PUTZ, 0, ROT, True); giwa(k, (0, 2.61, -.8), 1.55, .8, .78, .34, fest=True, figuren=True, lift=.3)
    [lat(k, [(.26, 0), (.2, .55), (.13, .8), (.14, .84)], [GRA, GRA2, GRA], 9, (e * 1.75, 0, -1.75), cap=DUNK) for e in (1, -1)]; k.ball(EMBER, (1.75, .86, -1.75), .09, 0, .1, m='g'); k.mark('fire', (1.75, .9, -1.75)); k.mark('smoke', (1.75, 1.05, -1.75)); lanzen(k, (-1.6, 0, .75), .5, .8, 3); schilde21(k, (1.5, 0, .85), 2, -.5); trommel21(k, (-1.55, 0, 1.55), 1.0, .4); [leute(k, (e * .4, 0, 1.4), PI, T, 0xe0b890) for e in (1, -1)]; k.mark('spots', (0, 0, 2.75), PI)
def n21_store_0(k):                                                     # Vorratshof: Pfahlspeicher mit Strohdach, Ziegellager, Krugterrasse, Reisballen
    bod(k, 4.4, 2.9, GND)
    with k.at((-1.35, 0, -.6)): [(k.rock(GRA2, (x, 0, z), .09, 6), k.rod(HOLZ, (x, .04, z), (x, .34, z), .05, 5)) for x in (-.5, .5) for z in (-.36, .36)]; bx(k, HOLZ, (0, .32, 0), (1.25, .07, .95)); [bx(k, mix(HELL, HOLZ2, k.R()), (0, .39 + i * .1, 0), (1.12, .094, .8)) for i in range(6)]; [bx(k, HOLZ, (x, .39, .41), (.07, .6, .03)) for x in (-.55, 0, .55)]; choga(k, (0, .99, 0), 1.12, .8, .56, .22); ladder(k, (.3, 0, .8), (.3, .4, .46), .22)
    wand(k, (.75, .12, -.65), 1.55, .8, .78, 'sbs', 's', None, PUTZ); bx(k, GRA2, (.75, 0, -.65), (1.7, .13, .95)); giwa(k, (.75, .9, -.65), 1.55, .8, .56, .2, gi=0); krugterrasse(k, (1.65, 0, .7), .85, .5, 0, 6); reissack(k, (.35, 0, .6), 3, 4); [sck(k, (x, 0, z), 1.0, 0xe0cb98) for x, z in ((-.75, .55), (-.5, .7))]; leute(k, (-.15, 0, .95), .4, T, 0xe0b890); standarte(k, (-2.0, 0, .9), 1.5, .42, .6); k.mark('spots', (0, 0, .95), PI)
def n21_wood_0(k):                                                      # Holzplatz: Kiefernstämme, Sägebock, Strohdachschuppen, Tragegestell
    bod(k, 4.4, 2.9, GND)
    with k.at((-1.15, 0, -.65)): [k.rod(HOLZ, (x, 0, z), (x, .85, z), .045, 5) for x in (-.75, .75) for z in (-.38, .42)]; choga(k, (0, .82, 0), 1.55, .8, .56, .2); brt(k, (0, 0, 0), 5, .5, 1.1, 0, HELL, HOLZ2)
    stp(k, (1.05, 0, -.75), 3, 4, 1.5, .1, 0, 0x8a5a40, HOLZ2); [k.beam(HOLZ, (x + e * .14, 0, .65), (x - e * .14, .45, .65), .05, .05, 0) for x in (.25, .95) for e in (1, -1)]; lg(k, (.6, .32, .65), 1.15, .09, 0, 0x8a5a40); k.add([(.6, .4, .66), (.6, .62, .5), (.6, .36, 1.0), (.6, .3, .95)], [(0, 1, 2, 3), (3, 2, 1, 0)], 0xc9ced4)
    tragegestell(k, (-.35, 0, .75), .3); axe(k, (-.9, .05, .7), .4, .3, .55); k.cyl(0x8a5a40, (-.85, 0, .72), .13, .16, 8); E.kiefer(k, (1.85, 0, .6), 1.0); E.kiefer(k, (-1.95, 0, .75), .85); leute(k, (.6, 0, 1.0), PI, T, 0xe0b890); standarte(k, (2.0, 0, -.35), 1.45, .4, .56, zier=False); k.mark('spots', (.0, 0, .95), PI)
def n21_stone_0(k):                                                     # Granitbruch: gespaltene Blöcke mit Keillöchern, Dreibein mit Seilzug, Schlitten, halbfertige Schildkröte
    bod(k, 4.4, 2.9, GND); [k.rock(mix(GRA, 0x9a948a, k.R()), (x, 0, z), (w, h, d), 13) for x, z, w, h, d in ((-1.6, -.95, .65, .9, .5), (-.75, -1.1, .65, 1.15, .42), (.15, -1.05, .6, .85, .45))]
    [bx(k, mix(GRA, GRA3, k.R()), p, d) for p, d in (((.95, 0, -.9), (.6, .3, .42)), ((1.6, 0, -.9), (.55, .3, .42)), ((1.25, .3, -.9), (.6, .28, .4)), ((-1.45, 0, .35), (.7, .32, .42)))]; [bx(k, DUNK, (-1.7 + i * .13, .3, .35), (.04, .025, .06)) for i in range(5)]
    [k.rod(HOLZ, (.15 + math.sin(a) * .5, 0, .25 + math.cos(a) * .42), (.15, 1.35, .25), .035, 5) for a in (.5, 2.6, 4.7)]; k.rod(ROPE, (.15, 1.3, .25), (.15, .5, .25), .012, 3); bx(k, GRA3, (.15, .22, .25), (.36, .28, .3)); bx(k, ROPE, (.15, .21, .25), (.05, .3, .32))
    with k.at((1.45, 0, .55), -.5): k.blob(GRA, (0, .16, 0), (.34, .2, .42), 1, .05); k.ball(GRA3, (0, .24, .46), (.12, .11, .15), 0); [k.blob(GRA2, (e * .27, .05, z), (.1, .07, .1), 0, .1) for e in (1, -1) for z in (.25, -.25)]; bx(k, GRA3, (0, .32, -.05), (.22, .5, .1))
    [k.rod(HOLZ2, (-.75 + e * .14, .05, .7), (-.75 + e * .14, .05, 1.2), .03, 4) for e in (1, -1)]; leute(k, (-.95, 0, .45), -1.3, T, 0xe0b890); axe(k, (-.35, 0, 1.0), .2, .35, .5, IRON); standarte(k, (2.0, 0, -.35), 1.45, .4, .56, zier=False); k.mark('spots', (.4, 0, .95), PI)
def n21_harbor_0(k):                                                    # Kriegshafen: Granitkai mit Stegen, Lagerhaus, Signalturm, Trockenfisch, Schildkrötenschiff auf der Helling als kleines Modell am Steg
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, GND)
    see(k); quader21(k, (0, -.45, -.25), 4.4, .67, 1.1, 0, 3, .04, seiten=(0, 1, 3)); bx(k, GRA3, (0, .2, -.25), (4.32, .035, 1.02)); [steg(k, x, .7, .25, 2.7, (HELL, 0xa07a50), HOLZ) for x in (-1.45, .45)]; stu(k, (1.5, -.45, .55), .5, 5, .1, .13, GRA3)
    wand(k, (-.65, .1, -1.85), 2.3, .85, .85, 'sbvbs', 'ff', None, PUTZ); bx(k, GRA2, (-.65, 0, -1.85), (2.5, .11, 1.02)); giwa(k, (-.65, .95, -1.85), 2.3, .85, .7, .28); [onggi(k, (1.0 + i * .28, 0, -2.4), .9 - .1 * (i % 2)) for i in range(4)]
    with k.at((1.55, 0, -1.5)): quader21(k, (0, 0, 0), .8, .85, .8, 0, 3, .05); [k.rod(ROT, (x * .26, .85, z * .26), (x * .26, 1.45, z * .26), .035, 6) for x in (1, -1) for z in (1, -1)]; bx(k, GRUN, (0, 1.42, 0), (.66, .08, .66)); bx(k, T, (0, 1.435, 0), (.675, .04, .675)); giwa(k, (0, 1.5, 0), .6, .6, .42, .2, fest=True, gi=None, n=2, fs=.6); k.ball(E.GL, (0, 1.1, 0), .1, 0, m='g'); k.mark('fire', (0, 1.1, 0))
    with k.at((-.5, -.42, 1.55)): boot21(k, 1.7)
    with k.at((-1.95, .2, -.55)): [k.rod(HOLZ, (e * .0, 0, z), (0, .6, z), .025, 4) for e in (1,) for z in (-.45, .35)]; k.rod(ROPE, (0, .56, -.45), (0, .56, .35), .01, 3); [k.blob(mix(0xb8b09a, 0x8f9aa0, k.R()), (0, .46, -.36 + i * .13), (.018, .09, .035), 0, .05) for i in range(6)]
    [ballen(k, (x, .22, -.45), .95, KALK) for x in (-1.2, -.9)]; reissack(k, (.35, .22, -.5), 2, 3); [standarte(k, (x, .2, .08), 1.55, .44, .62) for x in (-2.02, 2.02)]; leute(k, (.45, .22, .0), 0, T, 0xe0b890); k.mark('spots', (-.4, .2, .1), PI)
def boot21(k, L=1.7):
    """Kleines Lastboot mit flachem Boden zwischen den Stegen, Mattensegel gerefft; Wasserlinie y .42"""
    for i in range(6):
        t0, t1 = -1 + i / 3, -1 + (i + 1) / 3; W = lambda t: .26 * (1 - .35 * abs(t) ** 3); Y = lambda t: .62 + .12 * abs(t) ** 3; z0, z1 = t0 * L / 2, t1 * L / 2
        for e in (1, -1): E.zwei(k, [(e * W(t0) * .7, .28, z0), (e * W(t1) * .7, .28, z1), (e * W(t1), Y(t1), z1), (e * W(t0), Y(t0), z0)], mix(HOLZ2, HELL, k.R(0, .5))); k.rod(HOLZ, (e * W(t0), Y(t0), z0), (e * W(t1), Y(t1), z1), .022, 4)
        E.ori(k, [(-W(t0) * .85, .48, z0), (W(t0) * .85, .48, z0), (W(t1) * .85, .48, z1), (-W(t1) * .85, .48, z1)], HELL)
    [bx(k, HOLZ2, (0, .3, e * L / 2), (.36, .46, .04)) for e in (1, -1)]; k.rod(HOLZ, (0, .45, .1), (0, 1.6, .1), .028, 5); k.rod(HOLZ, (-.38, 1.3, .13), (.38, 1.42, .13), .018, 4); E.zwei(k, [(-.36, 1.12, .16), (.36, 1.24, .16), (.36, 1.41, .14), (-.36, 1.29, .14)], T); [onggi(k, (x, .48, z), .5) for x, z in ((.08, -.4), (-.1, -.3))]
# ====================================================================== Mauern und Tor
def n21_walls_c(k):
    k.ao = .6; k.aos = .5; quader21(k, (0, 0, 0), .74, 1.0, .74, 0, 4, .05); bx(k, GRA3, (0, 1.0, 0), (.68, .06, .68)); k.box(ZIE, (0, 1.06, 0), (.46, .14, .46), b=0); lat(k, [(.42, 1.2), (.36, 1.23), (.1, 1.38), (.06, 1.46)], [GIWA['c'], GIWA['c2'], GIWA['c']], 4, ph=PI / 4); k.ball(KALK, (0, 1.48, 0), .055, 0); k.rod(HOLZ, (.2, 1.06, .2), (.2, 1.66, .2), .018, 4); k.add([(.2, 1.64, .2), (.42, 1.57, .2), (.2, 1.46, .2)], [(0, 1, 2), (2, 1, 0)], T, 't', jit=0)
def n21_walls_a(k):
    k.ao = .6; k.aos = .35
    with k.at((.375, 0, 0)): quader21(k, (0, 0, 0), .76, .66, .5, 0, 3, .03, seiten=(0, 2)); bx(k, GRA3, (0, .66, 0), (.76, .04, .46)); zinnen21(k, .75, .4, .7, 'v', .2, ZIE, .38)
def n21_gates(k):                                                       # Festungstor im Stil von Hwaseong: Granitsockel mit Bogen, roter Pavillon darüber, eisenbeschlagene Flügel
    bod(k, 4.4, 1.5, GND, 18); k.ao = .9; k.aos = .5
    for s in (1, -1):
        with k.at((s * 1.95, 0, 0)): quader21(k, (0, 0, 0), .6, .66, .5, 0, 3, .03, seiten=(0, 2)); bx(k, GRA3, (0, .66, 0), (.6, .04, .46)); zinnen21(k, .6, .4, .7, 'v', .2, ZIE, .32)
        quader21(k, (s * 1.24, 0, 0), .9, 1.62, 1.15, 0, 6, .03); hang(k, (s * 1.24, 1.42, .6), .34, .8); hang(k, (s * 1.24, 1.42, -.6), .34, .8, PI)
        for e in (1, -1):                                               # Bogenzwickel
            P = [(s * .8, 1.02)] + [(s * .8 * math.cos(a), 1.02 + .3 * math.sin(a)) for a in (.35, .75, 1.15, PI / 2)] + [(0, 1.62), (s * .8, 1.62)]; E.ori(k, [(x, y, e * .53) for x, y in P], GRA, (0, 0, e))
        A = [(s * .8 * math.cos(a), 1.02 + .3 * math.sin(a)) for a in (0, .35, .75, 1.15, PI / 2)]; [E.ori(k, [(x0, y0, .53), (x1, y1, .53), (x1, y1, -.53), (x0, y0, -.53)], GRA2, (0, -1, 0)) for (x0, y0), (x1, y1) in zip(A, A[1:])]; [k.beam(GRA3, (x0, y0 + .02, e * .55), (x1, y1 + .02, e * .55), .06, .1, 0) for (x0, y0), (x1, y1) in zip(A, A[1:]) for e in (1, -1)]
    bx(k, GRA3, (0, 1.62, 0), (3.3, .07, 1.12))
    with k.at((0, 1.69, 0)): zinnen21(k, 3.2, 1.08, 0, 'vh', .2, ZIE, .4)
    pavillon(k, (0, 1.69, 0), 1.9, .5, .62, .6, 5, 2, True, .32, False, True, .5, True); wand(k, (0, 1.69, 0), 1.4, .34, .55, 'pPp', None, 'pPp', PUTZ, 0, ROT, False); bx(k, 0x1f2a34, (0, 2.13, .29), (.5, .18, .03), (.12, 0, 0)); [k.box(GOLD, (x, 2.17, .31), (.08, .1, .012), (.12, 0, 0), b=0) for x in (-.13, .13)]
    with k.part('door', (0, 0, 0)): [bx(k, mix(HOLZ2, 0x6a4a38, k.R()), (-.66 + i * .19, .04, 0), (.18, 1.18, .07)) for i in range(8)]; [bx(k, IRON, (0, y, 0), (1.52, .06, .095)) for y in (.22, .62, 1.0)]; [k.ball(0xb9a66a, (x, y, e * .055), .024, 0) for x in (-.6, -.36, -.12, .12, .36, .6) for y in (.25, .65, 1.03) for e in (1, -1)]; [disc(k, T, (e * .28, .8, .05), .11, 10) for e in (1, -1)]
# ====================================================================== Verzeichnis
_G = dict(globals())
ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_21|fhome_21_\d(_[bc])?|uniq_21|n21_\w+)$', n)}
