# Volk 29 Engländer (Tudorzeit, 15.–16. Jahrhundert), frei nach der Geschichte: schwarz-weißes Fachwerk mit Zierfeldern (Rauten, Sparren, Vierpässe, enge Ständer), Geschoss für Geschoss vorkragend,
# roter Backstein mit dunklem Rautennetz und hellen Eckquadern, Bündel hoher gedrehter Schornsteine, Erker mit bleigefassten Scheiben, achteckige Türmchen mit geschweiften Bleihauben, zinnenbewehrte Torhäuser,
# am Anfang weich gerundete Reetdächer mit ausgeschnittener Firstkrone. Knotengärten, Rosenbüsche, geschnittener Buchs, Schafe, Maibaum, Zielscheiben für den Langbogen. Die Rose als Zeichen ist frei gezeichnet.
# Spielerfarbe in Türen, Firstkronen, Traufreihen, Rosen, langen Standarten und Behängen. Haupthallen, Wohnhäuser (je Stufe drei Varianten), Volksbau Königliche Werft, alle Bauten, Mauern, Tor.
from schweiz import *
EI, EI2, EI3, EI4 = 0x2c2420, 0x453830, 0x6e523a, 0x94714c                # Eiche: geteert, verwittert, frisch, hell
KALK, KALK2, LEHM = 0xfffaec, 0xe8dcc4, 0xe6cf9f                          # Kalkputz, Lehmputz
BK, BK2, BK3, BKD = 0x9c4d3b, 0x84402f, 0xb4674e, 0x522b2a                # Backstein, dunkle Köpfe für das Rautennetz
HAU, HAU2, HAU3 = 0xdccfb4, 0xc2b498, 0x9d9484                            # Haustein
BLEI, BLEI2 = 0x7f8f98, 0x66757f
RASEN, KIES, PFL1, PFL2 = 0x7a9c4e, 0xc0ac84, 0xb8ab94, 0xa0937e
BUX, BUX2, ROSA = 0x3f6d3a, 0x568a48, 0xe08a98
ZT = (0xa3623f, 0x8a4f35, 0xba7a52, .3, .042, .03)                        # handgestrichene Dachziegel
BS = (0x7f8f98, 0x73838d, 0x8c9ba3, .3, .02, .0)                          # Bleibahnen
RT, RT2, RT3 = 0xc9a75e, 0xb18e4a, 0xdabd78                               # Reet, honiggelb
TRAUF = lambda u, i: i == 0
# ====================================================================== Fachwerk
def li(k, c, a, b, w=.035, z=.014):
    """Flacher Balken auf der Wand von a nach b (x, y)"""
    dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) or 1; nx, ny = -dy / L * w / 2, dx / L * w / 2; k.add([(a[0] - nx, a[1] - ny, z), (b[0] - nx, b[1] - ny, z), (b[0] + nx, b[1] + ny, z), (a[0] + nx, a[1] + ny, z)], [(0, 1, 2, 3)], c, mt(c), jit=.05)
def fach(k, w, h, art='raute', n=None, luecken=(), c=EI, putz=KALK, riegel=None):
    """Fachwerk auf der Wandfläche z = 0, Mitte unten im Ursprung. art: eng | raute | sparren | vier | strebe | kreuz; luecken = [(x, Breite)] bleiben für Fenster und Türen frei"""
    frei = lambda x, b=.0: all(abs(x - u) > (v + b) / 2 for u, v in luecken); pl(k, c, (0, 0, 0), (w, .06, .028)); pl(k, c, (0, h - .055, 0), (w, .055, .028)); [pl(k, c, (s * (w / 2 - .03), .06, 0), (.06, h - .115, .024)) for s in (1, -1)]
    if art == 'eng': m = max(3, round(w / .125)); [li(k, c, (x, .06), (x, h - .055), .042) for x in [-w / 2 + w * i / m for i in range(1, m)] if frei(x, .03)]; return
    n = n or max(1, round(w / max(.26, h * .62))); q = w / n; [li(k, c, (x, .06), (x, h - .055), .045, .016) for x in [-w / 2 + q * i for i in range(1, n)] if frei(x, .03)]; y0, y1 = .06, h - .055
    r = riegel if riegel is not None else art != 'strebe' and h > .42; ym = (y0 + y1) / 2; F = [(y0, ym), (ym, y1)] if r else [(y0, y1)]
    for i in range(n):
        x0, x1 = -w / 2 + q * i + .024, -w / 2 + q * (i + 1) - .024; x = (x0 + x1) / 2
        if not frei(x, -.1): continue
        r and li(k, c, (x0, ym), (x1, ym), .036, .015)
        if art == 'strebe': s = 1 if x < 0 else -1; li(k, c, (x0, y0), (x1, y1) if s > 0 else (x1, y0), .04) if s > 0 else li(k, c, (x1, y0), (x0, y1), .04); continue
        for a, b in F:
            m = (a + b) / 2
            if art == 'raute': [li(k, c, p, e, .03) for p, e in (((x0, m), (x, b)), ((x, b), (x1, m)), ((x1, m), (x, a)), ((x, a), (x0, m)))]
            elif art == 'sparren': g = (b - a) / 2; [(li(k, c, (x0, a + g * j), (x, a + g * (j + 1)), .032), li(k, c, (x, a + g * (j + 1)), (x1, a + g * j), .032)) for j in (0, 1)]
            elif art == 'kreuz': li(k, c, (x0, a), (x1, b), .034); li(k, c, (x0, b), (x1, a), .034)
            elif art == 'vier': g = min(x1 - x0, b - a) * .5; qd(k, c, (x, m - g, .012), (2 * g, 2 * g)); [disc(k, putz, (x + u * g * .44, m + v * g * .44, .016 + .001 * (u + 2 * v)), g * .4, 7) for u, v in ((1, 0), (-1, 0), (0, 1), (0, -1))]; qd(k, putz, (x, m - g * .2, .0195), (g * .4, g * .4))
def fen(k, p, w=.26, h=.3, ry=0, n=2, rahm=EI, licht=True, blei=True, sturz=False):
    """Fenster mit bleigefassten Rautenscheiben, n Bahnen; sturz = Haustein mit Wasserschlag darüber"""
    with k.at(p, ry):
        g = GLOW if licht else 0x5a6a70; pl(k, rahm, (0, -.03, 0), (w + .07, h + .06, .03)); qd(k, g, (0, 0, .032), (w, h), 'g' if licht else 'v'); q = w / n
        if blei: [li(k, 0x8a6a3e if licht else EI, (-w / 2 + q * i + .008, a), (-w / 2 + q * (i + 1) - .008, b), .009, .035) for i in range(n) for a, b in ((.01, h - .01), (h - .01, .01))]
        [qd(k, rahm, (-w / 2 + q * i, 0, .038), (.024, h)) for i in range(1, n)]; h > .27 and qd(k, rahm, (0, h * .56, .039), (w, .022)); pl(k, tint(rahm, 1.2), (0, -.055, 0), (w + .13, .03, .06))
        if sturz: pl(k, HAU2, (0, h + .035, 0), (w + .16, .035, .055)); [pl(k, HAU2, (s * (w / 2 + .065), h - .05, 0), (.03, .09, .045)) for s in (1, -1)]
def rose(k, p, r=.14, ry=0, blatt=True, ring=None):
    """Gezeichnete Rose: fünf Blätter in Spielerfarbe, darin fünf weiße, goldene Mitte"""
    with k.at(p, ry):
        if ring: disc(k, ring, (0, 0, .002), r * 1.32, 10)
        for i in range(5):
            a = i / 5 * TAU; blatt and k.add([(math.sin(a + PI / 5 - .22) * r * .8, math.cos(a + PI / 5 - .22) * r * .8, .005), (math.sin(a + PI / 5) * r * 1.2, math.cos(a + PI / 5) * r * 1.2, .005), (math.sin(a + PI / 5 + .22) * r * .8, math.cos(a + PI / 5 + .22) * r * .8, .005)], [(2, 1, 0)], BUX2, jit=0); disc(k, T, (math.sin(a) * r * .56, math.cos(a) * r * .56, .01 + i * .0012), r * .45, 6)
        for i in range(5): a = (i + .5) / 5 * TAU; disc(k, KREIDE, (math.sin(a) * r * .28, math.cos(a) * r * .28, .019 + i * .0012), r * .25, 5)
        disc(k, GOLD, (0, 0, .028), r * .17, 6)
def tor29(k, p, w=.36, h=.52, ry=0, rahm=HAU, c=T, zwei=False):
    """Tür unter flachem Tudorbogen, Blatt in Spielerfarbe mit Eisenbändern"""
    with k.at(p, ry):
        B = lambda e, z: [(-w / 2 - e, 0, z), (w / 2 + e, 0, z), (w / 2 + e, h * .78, z), (w * .34 + e * .7, h * .93 + e * .5, z), (0, h + e, z), (-w * .34 - e * .7, h * .93 + e * .5, z), (-w / 2 - e, h * .78, z)]; A, D = B(.065, .045), B(.065, -.01); k.add(A + D, [tuple(range(7))] + [(i, 7 + i, 7 + (i + 1) % 7, (i + 1) % 7) for i in range(1, 7)], rahm, mt(rahm)); k.add(B(0, .05), [tuple(range(7))], c, mt(c))
        [qd(k, tint(EI2, 1) if c != T else tint(T, .7), (x, .02, .053), (.012, h * .84), mt(c)) for x in ((-w / 6, w / 6) if not zwei else (-w / 4, 0, w / 4))]; [qd(k, IRON, (0, h * v, .056), (w * .88, .03)) for v in (.2, .62)]; k.ball(GOLD, (w * .3, h * .42, .065), .017, 0); bx(k, HAU3, (0, 0, .1), (w + .18, .045, .18))
# ====================================================================== Backstein, Haustein, Türmchen, Schornsteine
def netz(k, w, h, q=.34, c=BKD, y0=0., z=.006):
    """Rautennetz aus dunkel gebrannten Köpfen"""
    n, m = max(1, round(w / q)), max(1, round(h / q)); a, b = w / n, h / m
    for i in range(n):
        for j in range(m): x, y = -w / 2 + a * (i + .5), y0 + b * (j + .5); [li(k, c, p, e, .026, z) for p, e in (((x - a / 2, y), (x, y + b / 2)), ((x, y + b / 2), (x + a / 2, y)), ((x + a / 2, y), (x, y - b / 2)), ((x, y - b / 2), (x - a / 2, y)))]
def ziegel(k, p, w, h, d, ry=0, muster=(0,), quader=True, sockel=.14, c=BK, sims=True, eck=4):
    """Backsteinkörper mit Hausteinsockel und hellen Eckquadern; muster = Seiten (0 vorn, 1 rechts, 2 hinten, 3 links) mit Rautennetz"""
    with k.at(p, ry):
        if sockel: bx(k, HAU3, (0, 0, 0), (w + .07, sockel, d + .07))
        bx(k, c, (0, sockel, 0), (w, h - sockel, d))
        for s, (L, D) in enumerate(((w, d), (d, w), (w, d), (d, w))):
            with k.at((0, 0, 0), s * PI / 2), k.at((0, 0, D / 2)):
                if s in muster: netz(k, L - .22, h - sockel - .1, .42, BKD, sockel + .03)
                for _ in range(int(L * h * (5 if s != 2 else 2))): qd(k, mix(c, k.pick((BK2, BK3)), k.R(.4, 1)), (k.R(-.42, .42) * L, k.R(sockel + .02, max(sockel + .03, h - .12)), .004), (.12, .045))
        if quader: n = max(2, round((h - sockel) / .24)); [bx(k, HAU, (x * w / 2, sockel + (h - sockel) * i / n, z * d / 2), (.1 if (i + (x > 0)) % 2 else .17, (h - sockel) / n * .62, .17 if (i + (x > 0)) % 2 else .1)) for x in (1, -1) for z in ((1, -1) if eck == 4 else (1,)) for i in range(n)]
        if sims: bx(k, HAU, (0, h - .05, 0), (w + .07, .06, d + .07))
def zinnen(k, w, d, y, c=BK, sp=.32, h=.17, t=.1, p=(0, 0), seiten=(0, 1, 2, 3), kappe=HAU, brust=.09):
    """Brüstung mit Zinnen und hellen Deckplatten"""
    for s in seiten:
        L, D = (w, d) if s % 2 == 0 else (d, w); n = max(2, round(L / sp))
        with k.at((p[0], y, p[1]), s * PI / 2), k.at((0, 0, D / 2 - t / 2 + .02)):
            bx(k, c, (0, 0, 0), (L + .04, brust, t)); bx(k, kappe, (0, brust, 0), (L + .05, .022, t + .03))
            for i in range(n): x = -L / 2 + .08 + (L - .16) * i / (n - 1); bx(k, c, (x, brust, 0), (L / n * .52, h, t)); bx(k, kappe, (x, brust + h, 0), (L / n * .52 + .035, .03, t + .04))
def haube(k, p, r, h=None, n=8, c=BLEI, c2=BLEI2, ring=T, fahne=True, knauf=1.):
    """Geschweifte Bleihaube mit Farbring, Knauf und Wetterfahne"""
    h = h or r * 2.3; x, y, z = p
    lat(k, [(r * 1.1, 0), (r * 1.16, h * .05), (r * 1.1, h * .12)], [HAU, ring], n, p, PI / n, cap=False); lat(k, [(r * 1.08, h * .12), (r * 1.1, h * .24), (r * .92, h * .42), (r * .52, h * .58), (r * .24, h * .72), (r * .1, h * .88), (r * .05, h)], [c, tint(c, 1.1), c, c2, c, c2], n, p, PI / n); k.ball(GOLD, (x, y + h + .02, z), .045 * knauf, 0)
    if fahne: k.rod(GOLD, (x, y + h, z), (x, y + h + .32, z), .012, 4); k.add([(x, y + h + .31, z), (x + .2, y + h + .28, z), (x + .2, y + h + .17, z), (x, y + h + .16, z)], [(0, 1, 2, 3), (3, 2, 1, 0)], T, 't', jit=0)
def achteck(k, p, r, h, oben='haube', c=BK, baender=2, muster=False, schlitze=True, hh=None, fahne=True):
    """Achteckiges Türmchen: haube = Bleihaube, zinne = Zinnenkranz"""
    with k.at(p):
        f = PI / 8; lat(k, [(r * 1.13, 0), (r * 1.13, .15), (r, .18), (r, h - .16), (r * 1.14, h - .08), (r * 1.14, h)], [HAU3, HAU3, c, HAU2, HAU], 8, ph=f)
        [lat(k, [(r * 1.0, y), (r * 1.06, y + .02), (r * 1.06, y + .055), (r, y + .075)], HAU, 8, ph=f, cap=False) for y in [.18 + (h - .34) * (i + 1) / (baender + 1) for i in range(baender)]]
        ap = r * math.cos(f)
        if schlitze:
            for i, a in enumerate((0, PI / 2, -PI / 2, PI / 4, -PI / 4)):
                with k.at((0, 0, 0), a): y = h * (.72 if i % 2 == 0 else .4); y < h - .3 and (qd(k, HAU, (0, y - .02, ap + .003), (.11, .24)), qd(k, GLOW if i < 3 else HZD, (0, y, ap + .006), (.055, .19), 'g' if i < 3 else 'v'))
        if muster:
            for a in (0, PI / 4, -PI / 4, PI / 2, -PI / 2):
                with k.at((0, 0, 0), a), k.at((0, 0, ap)): netz(k, r * .7, h * .3, .3, BKD, .22)
        if oben == 'haube': haube(k, (0, h, 0), r, hh, fahne=fahne)
        else: lat(k, [(r * 1.14, h), (r * 1.14, h + .07), (r * .86, h + .07), (r * .86, h)], [c, HAU, c], 8, ph=f, cap=False); [(bx(k, c, (math.sin(a) * r * 1.0, h + .07, math.cos(a) * r * 1.0), (r * .42, .15, .09), (0, a, 0)), bx(k, HAU, (math.sin(a) * r * 1.0, h + .22, math.cos(a) * r * 1.0), (r * .42 + .03, .028, .12), (0, a, 0))) for a in [i / 8 * TAU for i in range(8)]]
def gedreht(k, p, r=.075, h=.7, art=0, c=BK3, c2=BK2):
    """Gedrehter Schornstein: art 0 Spirale, 1 Rautenmuster, 2 Gegenspirale; sternförmiger Kopf"""
    n, m = 8, 4; x, y, z = p; R = lambda i, j: (r if i % 2 else r * .8); A = lambda j: (.6 if art == 0 else -.6 if art == 2 else 0) * j
    lat(k, [(r * 1.35, 0), (r * 1.35, .05), (r, .08)], HAU2, 8, p, cap=False)
    P = [[(x + math.sin(i / n * TAU + A(j)) * R(i, j), y + .07 + (h - .16) * j / m, z + math.cos(i / n * TAU + A(j)) * R(i, j)) for i in range(n)] for j in range(m + 1)]
    for j in range(m):
        for i in range(n): q = (i + 1) % n; k.add([P[j][i], P[j][q], P[j + 1][q], P[j + 1][i]], [(0, 1, 2), (0, 2, 3)], (c if (i % 2 if art != 1 else (i // 2 + j) % 2) else c2), jit=.04)
    lat(k, [(r, h - .09), (r * 1.5, h - .05), (r * 1.2, h - .02), (r * 1.6, h + .02), (r * 1.55, h + .05), (r * .95, h + .05), (r * .9, h + .02)], [HAU2, c, HAU, c2, HAU2, 0x2a1d18], 8, p, cap=0x1c1512)
def schorn(k, p, h=.9, n=2, w=None, ry=0, fuss=.35, r=.075, rauch=True, c=BK):
    """Schornsteinblock aus Backstein mit n gedrehten Schäften; fuss = Höhe des Blocks"""
    w = w or n * r * 2.9 + .06
    with k.at(p, ry): bx(k, c, (0, 0, 0), (w, fuss, r * 3.2)); bx(k, HAU2, (0, fuss, 0), (w + .07, .05, r * 3.2 + .07)); [gedreht(k, ((i - (n - 1) / 2) * r * 2.9, fuss + .04, 0), r, h - fuss, i % 3) for i in range(n)]; rauch and k.mark('smoke', (0, h + .15, 0))
def erker29(k, p, w=.62, h=.6, t=.2, ry=0, stein=False, fuss=None, dach='blei', n=2):
    """Polygonaler Erker mit hohen Fensterbahnen; fuss = Höhe der Konsole (None) oder bis auf den Boden"""
    q = t * .8; O = [(-w / 2, 0), (-w / 2 + q, t), (w / 2 - q, t), (w / 2, 0)]; c = HAU if stein else EI
    with k.at(p, ry):
        if fuss is None: k.add([(x, 0, z) for x, z in O] + [(0, -.24, 0)], [(0, 4, 1), (1, 4, 2), (2, 4, 3)], HAU2 if stein else EI2, jit=.03)
        k.add([(x, y, z) for y in (0, h) for x, z in O] + [], [(i, i + 1, 5 + i, 4 + i) for i in range(3)] + [(7, 6, 5, 4)], HAU if stein else KALK, jit=.02)
        for (a, b), m in zip(zip(O, O[1:]), (1, n, 1)):
            L = math.dist(a, b); r = math.atan2(-(b[1] - a[1]), b[0] - a[0])
            with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), r):
                fen(k, (0, h * .36, -.012), L - .1, h * .52, 0, m, c, True, m > 1 and not stein); qd(k, T, (0, h * .06, .004), (L - .06, h * .2)); m > 1 and not stein and [li(k, KALK, (e * (L / 2 - .05), h * .07), (0, h * .25), .02, .008) for e in (1, -1)]
                for y in (0, h * .27, h - .05): pl(k, c, (0, y, 0), (L + .02, .045, .03))
        if dach == 'zinne': [bx(k, HAU, (x, h, z), (.1, .13, .08)) for x, z in ((-w / 2 + .05, .04), (-w * .17, t - .03), (w * .17, t - .03), (w / 2 - .05, .04))]
        elif dach: g = [(x * 1.12, h, z * 1.18 + .02) for x, z in O]; k.add(g + [(-w * .2, h + .2, 0), (w * .2, h + .2, 0)], [(0, 1, 4), (1, 2, 5, 4), (2, 3, 5), (3, 2, 1, 0)], BLEI if stein else ZT[0], jit=.04)
# ====================================================================== Häuser
def giebelfeld(k, w, rh, art='sparren', c=EI, putz=KALK, r=None, frei=0.):
    """Zierwerk im Giebeldreieck (z = 0, Mitte unten im Ursprung): sparren = ineinander gestellte Winkel, eng = Ständer, raute = Kehlbalken mit Rauten"""
    Y = lambda x: rh * (1 - abs(x) / (w / 2)); pl(k, c, (0, 0, 0), (w * .98, .055, .03))
    if art == 'eng': n = max(4, round(w / .13)); [li(k, c, (x, .05), (x, Y(x) - .03), .038) for x in [-w / 2 + w * i / n for i in range(1, n)] if Y(x) > .1 and abs(x) > frei]
    elif art == 'sparren':
        n = max(2, round(rh / .2)); li(k, c, (0, .05), (0, rh - .05), .045, .016)
        for i in range(1, n): f = 1 - i / n; [li(k, c, (e * w / 2 * f, .05), (0, rh * f), .036) for e in (1, -1)]
    else:
        y = rh * .42; b = w / 2 * (1 - .42); li(k, c, (-b, y), (b, y), .045); m = max(2, round(w / .3)); q = w * .8 / m
        for i in range(m): x = -w * .4 + q * (i + .5); g = min(q * .5, Y(x) * .4, y * .5); abs(x) > frei and [li(k, c, a, e, .028) for a, e in (((x - g, y / 2 + .03), (x, y / 2 + .03 + g)), ((x, y / 2 + .03 + g), (x + g, y / 2 + .03)), ((x + g, y / 2 + .03), (x, y / 2 + .03 - g)), ((x, y / 2 + .03 - g), (x - g, y / 2 + .03)))]
        [li(k, c, (e * b * .62, y), (0, rh * .94), .036) for e in (1, -1)]
    r and rose(k, (0, rh * (.3 if art != 'raute' else .56), .02), r, 0, True, KALK if art == 'sparren' else None)
def ortgang(k, w, rh, over, z, c=KALK, spitze=True):
    """Geschnitztes Windbrett: heller Zackenrand vor dem Giebel, darüber der Dachspieß"""
    y0 = -rh * over / (w / 2); X = w / 2 + over; n = max(4, round(math.hypot(X, rh - y0) / .13))
    for s in (1, -1):
        g = lambda t, o: (s * X * (1 - t), y0 + (rh - y0) * t - o, z); k.add([g(0, .0), g(1, .0), g(1, .075), g(0, .075)], [(0, 1, 2, 3) if s < 0 else (3, 2, 1, 0)], c, jit=.02)
        for i in range(n): k.add([g(i / n, .07), g((i + 1) / n, .07), g((i + .5) / n, .125)], [(0, 1, 2) if s < 0 else (2, 1, 0)], c, jit=.02)
    if spitze: lat(k, [(.03, -.2), (.03, .02), (.055, .06), (.02, .1), (.045, .16), (0, .3)], [EI, EI, GOLD, EI, EI], 5, (0, rh + .02, z - .03))
def geschoss(k, w, h, d, art='raute', seit='strebe', fe=(), sf=(), c=KALK, hint='strebe', sw=True):
    """Ein Fachwerkgeschoss mit allen vier Wänden. fe = Fenster vorn [(x, Breite, Bahnen)], sf = Fenster an den Seiten [z, …]"""
    bx(k, c, (0, 0, 0), (w, h, d)); y, g = max(.1, h * .34), min(.34, h * .5)
    with k.at((0, 0, d / 2)): fach(k, w, h, art, None, [(x, b + .1) for x, b, *_ in fe], putz=c); [fen(k, (x, y, .0), b, g, 0, m) for x, b, m in fe]
    for s in (1, -1):
        with k.at((s * w / 2, 0, 0), s * PI / 2): fach(k, d, h, seit, None, [(-s * z, .34) for z in sf], putz=c); [fen(k, (-s * z, y, 0), .24, g, 0, 2) for z in sf]
    with k.at((0, 0, -d / 2), PI): fach(k, w, h, hint)
def knaggen(k, w, d, h, v, n=None):
    """Bügen unter dem vorkragenden Geschoss, vorn"""
    n = n or max(2, round(w / .5)); [k.beam(EI3, (-w / 2 + .05 + (w - .1) * i / (n - 1), h - .2, d / 2 + .01), (-w / 2 + .05 + (w - .1) * i / (n - 1), h - .01, d / 2 + v + .02), .05, .05, 0) for i in range(n)]
def haus29(k, p, w, d, H, rh, ry=0, unten='ziegel', art=('raute', 'sparren', 'vier'), vor=.08, S=ZT, band=TRAUF, tx=0., nf=2, over=.13, eo=.17, rows=5, tw=.27, quer=False, giebel='sparren', gr=.09, tuer=True, sf=1, c=KALK, zier=True, tw_=.34, gfen=False, seit='strebe', fb=.28):
    """Fachwerkhaus: Erdgeschoss aus Backstein, Bruchstein oder Holz, jedes Obergeschoss kragt um vor aus. quer = First entlang x statt zur Straße. Rückgabe: Wandhöhe, Breite, Tiefe oben"""
    with k.at(p, ry):
        y = 0
        for s, h in enumerate(H):
            W, D = w + 2 * vor * s, d + 2 * vor * s; nn = nf; X = [(i - (nn - 1) / 2) * W / nn * .94 for i in range(nn)]; Z = [(-D * .24, D * .24), (0,)][D < 1.25] if sf else ()
            if s == 0:
                Fx = [x for x in X if abs(x - tx) > (tw_ + fb) / 2 + .08 or not tuer]
                if unten == 'holz':
                    bx(k, HAU3, (0, 0, 0), (W + .08, .1, D + .08))
                    with k.at((0, .1, 0)): geschoss(k, W, h - .1, D, 'eng' if art[0] != 'eng' else 'strebe', 'strebe', [(x, fb, 2) for x in Fx], Z, c)
                else:
                    (ziegel(k, (0, 0, 0), W, h, D, 0, (0, 1, 3), True, .12, sims=False) if unten == 'ziegel' else (bruch(k, (0, 0, 0), W, h, D, 0, HAU3, int((w + d) * h * 9)), [bx(k, HAU, (x * W / 2, i * h / 4, z * D / 2), (.1 if (i + (x > 0)) % 2 else .17, h / 4 * .62, .17 if (i + (x > 0)) % 2 else .1)) for x in (1, -1) for z in (1, -1) for i in range(4)]))
                    [fen(k, (x, h * .36, D / 2), fb, min(.3, h * .4), 0, 2, HAU, True, True, True) for x in Fx]; [fen(k, (e * W / 2, h * .36, z), .24, min(.3, h * .4), e * PI / 2, 2, HAU) for e in (1, -1) for z in Z]
                tuer and tor29(k, (tx, .02, D / 2 + .02), tw_, min(.56, h - .1))
            else:
                bx(k, EI2, (0, y - .03, 0), (W + .03, .08, D + .03), ohne=()); s and vor > .05 and knaggen(k, W - 2 * vor, D - 2 * vor, y, vor)
                with k.at((0, y + .03, 0)): geschoss(k, W, h - .03, D, art[(s - 1) % len(art)], seit, [(x, fb, 2) for x in X], Z, c)
            y += h
        if quer:
            gab(k, (0, y, 0), W, D, rh * .97, c); rf(k, S, (0, y, 0), W, D, rh, over, 0, rows, tw, band, EI, eo)
            for e in (1, -1):
                with k.at((e * W / 2, y, 0), e * PI / 2): giebelfeld(k, D, rh * .97, giebel, putz=c); zier and ortgang(k, D, rh, over, eo + .035)
        else:
            gab(k, (0, y, 0), D, W, rh * .97, c, PI / 2); rf(k, S, (0, y, 0), D, W, rh, over, PI / 2, rows, tw, band, EI, eo)
            with k.at((0, y, D / 2)):
                giebelfeld(k, W, rh * .97, giebel, putz=c, r=None if gfen else gr, frei=.16 if gfen else 0); zier and ortgang(k, W, rh, over, eo + .035)
                if gfen: fen(k, (0, rh * .16, .0), .24, min(.28, rh * .32)); gr and rose(k, (0, rh * .7, .02), gr * .8, 0, False)
            with k.at((0, y, -D / 2), PI): giebelfeld(k, W, rh * .97, 'eng')
    return y, W, D
def zwerch(k, x, w, y0, y1, z, t, rh, tief, S=ZT, art='raute', giebel='sparren', fb=None, gr=.08, n=3, over=.1, rows=4, band=TRAUF, buegen=True, c=KALK):
    """Zwerchhaus vor einer Längsfront: vorkragender Kasten von y0 bis y1, Vorderkante z + t, darüber eigener Giebel, dessen Dach um tief nach hinten in das Hauptdach läuft"""
    h = y1 - y0
    with k.at((x, 0, z)):
        bx(k, c, (0, y0, t / 2), (w, h, t), ohne=()); bx(k, EI2, (0, y0 - .03, t / 2 + .01), (w + .03, .07, t + .03), ohne=()); fb = (fb or w * .5) * .8; q = max(.1, h * .3); buegen and [k.beam(EI3, (e * (w / 2 - .06), y0 - .22, .01), (e * (w / 2 - .06), y0 - .02, t - .02), .05, .05, 0) for e in (1, -1)]
        with k.at((0, y0 + .03, t)): fach(k, w, h - .03, art, 3, [(0, fb + .1)], putz=c); fen(k, (0, q, 0), fb, min(.36, h * .56), 0, n)
        for e in (1, -1):
            with k.at((e * w / 2, y0, t / 2), e * PI / 2): [li(k, EI, (u * (t / 2 - .02), .0), (u * (t / 2 - .02), h), .04) for u in (1, -1)]
        k.gablewall(c, (0, y1, t - .04), w, rh * .97, .08); rf(k, S, (0, y1, (t - tief) / 2), t + tief, w, rh, over, PI / 2, rows, .25, band, EI, .1)
        with k.at((0, y1, t)): giebelfeld(k, w, rh * .96, giebel, putz=c, r=gr); ortgang(k, w, rh, over, .135)
def reetdach(k, p, w, d, h, over=.24, ry=0, eo=.2, krone=True, augen=(), S=(RT, RT2, RT3), rows=5):
    """Dickes, weich gerundetes Reetdach, First entlang x, p = Mitte auf Traufhöhe. krone = ausgeschnittene Firstkrone, augen = [x] runde Dachaugen vorn"""
    W, D = w / 2 + eo, d / 2 + over; dk = .13
    def g(t, o=0.): z = D * (1 - t); return (h * (1 - z / (d / 2)) + dk + .09 * math.sin(t * PI) + o, z)
    with k.at(p, ry):
        n = max(3, round(2 * W / .24)); T_ = [0, .1, .32, .55, .78, 1.][:rows + 1]
        for s in (1, -1):
            q = lambda x, t, o=0.: (x, g(t, o)[0], s * g(t, o)[1]); f = lambda *V: k.add(V, [(0, 1, 2, 3) if s > 0 else (3, 2, 1, 0)], F, jit=.05); m = n if s > 0 else max(2, n // 2)
            for j, (a, b) in enumerate(zip(T_, T_[1:])):
                for i in range(m): F = mix(S[j % 2], S[2], k.R(0, .75)) if j else S[1]; e = lambda x: math.copysign(W - .05 * (j == 0), x) if abs(abs(x) - W) < 1e-6 else x; x0, x1 = e(-W + 2 * W * i / m), e(-W + 2 * W * (i + 1) / m); f(q(x0, a, .022 if j else -.02), q(x1, a, .022 if j else -.02), q(x1, b), q(x0, b))
                F = tint(S[1], .78); j and f(q(-W, a), q(W, a), q(W, a, .022), q(-W, a, .022))
            y0, z0 = g(0, -.02); F = tint(S[1], .7); f((-W + .05, y0 - .11, s * (z0 - .05)), (W - .05, y0 - .11, s * (z0 - .05)), (W - .05, y0, s * z0), (-W + .05, y0, s * z0))
            for e in (1, -1):                                             # Stirnseiten: sichtbare Dicke
                P = [g(t) for t in T_]; [k.add([(e * W, ya, s * za), (e * W, yb, s * zb), (e * (W - .02), yb - dk - .06, s * zb), (e * (W - .02), ya - dk - .02, s * za)], [(0, 1, 2, 3) if e * s < 0 else (3, 2, 1, 0)], tint(S[0], .86), jit=.05) for (ya, za), (yb, zb) in zip(P, P[1:])]
            k.add([(-W, y0 - .11, s * (z0 - .05)), (W, y0 - .11, s * (z0 - .05)), (W, h, 0), (-W, h, 0)], [(3, 2, 1, 0) if s > 0 else (0, 1, 2, 3)], EI2, jit=0)
            if krone:
                m = max(4, round(2 * W / .3)); L = lambda x, t: q(x, t, .05); c = tint(S[1], .92); k.add([L(-W - .02, .82), L(W + .02, .82), (W + .02, h + dk + .09, 0), (-W - .02, h + dk + .09, 0)], [(0, 1, 2, 3) if s > 0 else (3, 2, 1, 0)], c, jit=.03)
                for i in range(m): x0, x1 = -W - .02 + (2 * W + .04) * i / m, -W - .02 + (2 * W + .04) * (i + 1) / m; cc = T if i % 2 == 0 else c; k.add([L(x0, .82), L((x0 * .8 + x1 * .2), .7), L((x0 + x1) / 2, .64), L((x0 * .2 + x1 * .8), .7), L(x1, .82)], [(0, 1, 2, 3, 4) if s > 0 else (4, 3, 2, 1, 0)], cc, mt(cc), jit=.03)
                for t in (.84, .94): a, b = q(-W, t, .062), q(W, t, .062); k.add([a, b, (b[0], b[1] + .02, b[2] - s * .012), (a[0], a[1] + .02, a[2] - s * .012)], [(0, 1, 2, 3) if s > 0 else (3, 2, 1, 0)], EI3, jit=0)
        if krone: [k.add([(e * (W + .02), h - .03, .02), (e * (W + .02), h + dk + .09, 0), (e * (W + .02), g(.82, .05)[0], g(.82)[1]), (e * (W + .02), g(.82, .05)[0], -g(.82)[1])], [(1, 2, 3) if e < 0 else (3, 2, 1)], tint(S[1], .75), jit=0) for e in (1, -1)]
        for x in augen:                                                   # Dachauge: Fenster unter geschwungener Reetwelle
            y, z = g(.24); R = .3; B = [(math.cos(i / 6 * PI) * R, .02 + math.sin(i / 6 * PI) * R * .92) for i in range(7)]; z += .02; y -= .1
            with k.at((x, y, 0)): k.add([(a * .82, b * .82 if i % 6 else 0, z) for i, (a, b) in enumerate(B)], [tuple(range(7))], KALK, jit=0); fen(k, (0, .03, z), .24, .15, 0, 2, EI, True, False); [k.add([(a[0], a[1], z + .07), (b[0], b[1], z + .07), (b[0], b[1] + .1, z - .5), (a[0], a[1] + .1, z - .5)], [(3, 2, 1, 0)], mix(S[0], S[2], k.R()), jit=.04) for a, b in zip(B[1:], B)]; [k.add([(a[0], a[1], z + .07), (b[0], b[1], z + .07), (b[0] * .8, b[1] * .8, z + .02), (a[0] * .8, a[1] * .8, z + .02)], [(0, 1, 2, 3)], tint(S[1], .85), jit=.03) for a, b in zip(B[1:], B)]
def kate(k, p, w, d, h, rh, ry=0, unten='holz', art='strebe', tx=0., nf=2, augen=(), over=.22, eo=.18, c=KALK, quer=True, giebel='eng', sf=1, tuer=True, krone=True, fb=.24):
    """Niedriges Haus mit Reetdach; First entlang x"""
    with k.at(p, ry):
        X = [(i - (nf - 1) / 2) * w / nf * .92 for i in range(nf)]; X = [x for x in X if abs(x - tx) > .34 or not tuer]
        if unten == 'stein': bruch(k, (0, 0, 0), w, h, d, 0, HAU3, int((w + d) * h * 9)); [fen(k, (x, h * .34, d / 2 + .01), fb, min(.26, h * .4), 0, 2, EI) for x in X]
        else: bx(k, HAU3, (0, 0, 0), (w + .08, .12, d + .08)); k.st.append(k.st[-1] @ Matrix.Translation((0, .12, 0))); geschoss(k, w, h - .12, d, art, 'strebe', [(x, fb, 2) for x in X], (0,) if sf else (), c); k.st.pop()
        tuer and tor29(k, (tx, .02, d / 2 + .02), .32, min(.52, h - .08), 0, EI3); gab(k, (0, h, 0), w, d, rh * .97, c)
        for e in (1, -1):
            with k.at((e * w / 2, h, 0), e * PI / 2): giebelfeld(k, d, rh * .97, giebel, putz=c)
        reetdach(k, (0, h, 0), w, d, rh, over, 0, eo, krone, augen)
from mathutils import Matrix
# ====================================================================== Fahnen, Garten, Leute, Vieh
def standarte(k, p, h=1.8, w=.95, l=.4, ry=0):
    """Lange, spitz zulaufende Standarte: am Mast weiß mit Rose, dann Spielerfarbe mit weißer Bahn, gespaltenes Ende"""
    x, y, z = p; ry = PI if not ry and x > .8 else ry; k.rod(EI3, p, (x, y + h, z), .026, 6, .7); k.ball(GOLD, (x, y + h + .03, z), .042, 0)
    with k.at((x, y + h - .05, z), ry):
        X = [0, .3, .62, 1.]; Z = (0, .045, -.025, .035); Y = lambda i: l / 2 * (1 - .42 * X[i]); q = lambda i, v, o=0.: (.02 + w * X[i], -l / 2 - .06 * X[i] + Y(i) * v, Z[i] + o)
        two(k, [q(0, -1), q(1, -1), q(1, 1), q(0, 1)], [(0, 1, 2, 3)], KREIDE); two(k, [q(1, -1), q(2, -1), q(2, 1), q(1, 1)], [(0, 1, 2, 3)], T, 't'); m = tuple((a + b) / 2 for a, b in zip(q(2, 0), q(3, 0))); two(k, [q(2, -1), q(3, -1), m, q(2, 0)], [(0, 1, 2, 3)], T, 't'); two(k, [q(2, 0), m, q(3, 1), q(2, 1)], [(0, 1, 2, 3)], T, 't')
        for e in (.008, -.008): k.add([q(1, -.22, e), q(2, -.22, e), q(2, .22, e), q(1, .22, e)], [(0, 1, 2, 3) if e > 0 else (3, 2, 1, 0)], KREIDE, jit=0)
        for e in (0, PI): rose(k, (.02 + w * .15, -l / 2 - .01, .022 + (.012 if e == 0 else -.012 - .02)), l * .3, e, False)
def two(k, V, F, c, m='v'): k.add(V, F + [tuple(reversed(f)) for f in F], c, m, jit=.02)
def behang29(k, p, w=.3, h=.7, ry=0):
    """Wandbanner in Spielerfarbe mit weißem Saum und Rose, unten gerade mit Fransen"""
    with k.at(p, ry): k.rod(GOLD, (-w / 2 - .05, .01, .025), (w / 2 + .05, .01, .025), .016, 4); qd(k, KREIDE, (0, -h, .03), (w, h)); qd(k, T, (0, -h + .05, .034), (w * .8, h - .05)); rose(k, (0, -h * .42, .037), min(w * .3, .13), 0, False, KREIDE); n = 4; [k.add([(-w / 2 + w * i / n, -h, .03), (-w / 2 + w * (i + 1) / n, -h, .03), (-w / 2 + w * (i + .5) / n, -h - .06, .03)], [(2, 1, 0)], GOLD, jit=0) for i in range(n)]
def rosenbusch(k, p, s=1., n=6):
    x, y, z = p; k.blob(mix(BUX, BUX2, k.R()), (x, y + .14 * s, z), (.17 * s, .16 * s, .17 * s), 1, .12)
    for i in range(n): a = i * 2.4; b = .3 + .9 * (i % 3) / 2; c = (T, KREIDE, ROSA)[i % 3]; k.ball(c, (x + math.sin(a) * math.cos(b) * .17 * s, y + .14 * s + math.sin(b) * .16 * s, z + math.cos(a) * math.cos(b) * .17 * s), .042 * s, 0, m=mt(c))
def buchs(k, p, s=1., art=0):
    """Geschnittener Buchs: 0 Kegel, 1 Kugeln übereinander, 2 Pfau"""
    x, y, z = p; k.rod(BARK, p, (x, y + .16 * s, z), .03 * s, 5); lat(k, [(.11 * s, 0), (.13 * s, .1 * s)], 0xb5653f, 7, p, cap=0x4a3626)
    if art == 0: lat(k, [(.06 * s, .14 * s), (.17 * s, .2 * s), (.1 * s, .5 * s), (0, .78 * s)], [BUX, BUX2, BUX], 8, p)
    elif art == 1: [k.ball(mix(BUX, BUX2, .3 + i * .3), (x, y + a * s, z), r * s, 1, .03) for i, (a, r) in enumerate(((.28, .16), (.52, .12), (.71, .08)))]
    else: k.blob(BUX2, (x, y + .3 * s, z), (.1 * s, .12 * s, .17 * s), 1, .04); k.rod(BUX2, (x, y + .34 * s, z + .1 * s), (x, y + .56 * s, z + .16 * s), .04 * s, 5, .8); k.ball(BUX, (x, y + .58 * s, z + .19 * s), .05 * s, 0); k.beam(BUX, (x, y + .3 * s, z - .1 * s), (x, y + .46 * s, z - .38 * s), .14 * s, .05 * s, 0)
def hecke(k, a, b, h=.2, t=.13): L = math.dist(a, b); r = math.atan2(-(b[1] - a[1]), b[0] - a[0]); k.box(mix(BUX, BUX2, k.R(0, .6)), ((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), (L, h, t), (0, r, 0), b=.025)
def knotengarten(k, p, w=1.5, d=1.1, ry=0):
    """Knotengarten: niedrige Hecken in verschlungenen Rauten, Blumenfelder in Weiß und Spielerfarbe, Buchskegel in der Mitte"""
    with k.at(p, ry):
        bx(k, KIES, (0, 0, 0), (w, .062, d)); W, D = w / 2 - .07, d / 2 - .07; H = lambda a, b, h=.14, t=.075, c=BUX: k.beam(c, (a[0], .06 + h / 2, a[1]), (b[0], .06 + h / 2, b[1]), t, h, 0); [H((-W, e * D), (W, e * D)) for e in (1, -1)]; [H((e * W, -D), (e * W, D)) for e in (1, -1)]
        for x in (-W / 2, W / 2): [H((x - W / 2, 0), (x, e * D), .12, .06, BUX2) or H((x, e * D), (x + W / 2, 0), .13, .06, BUX2) for e in (1, -1)]
        for i, (x, z) in enumerate([(-W / 2, 0), (W / 2, 0)] + [(e * W * .84, f * D * .72) for e in (1, -1) for f in (1, -1)] + [(0, f * D * .72) for f in (1, -1)]): big = i < 2; c = T if big else (KREIDE, ROSA)[i % 2]; [k.ball(c if j % 3 else 0xf0c63a, (x + math.sin(j * 2.4) * r_, .12, z + math.cos(j * 2.4) * r_ * .7), .045, 0, m=mt(c) if j % 3 else 'v') for j in range(6 if big else 3) for r_ in ((.035 + .035 * j) if big else .06,)]
        buchs(k, (0, .06, 0), .75, 0)
def schaf(k, p, ry=0, s=1., grast=False, c=0xf1ead9):
    with k.at(p, ry, s):
        [k.rod(0x3a312b, (x, 0, z), (x, .13, z), .018, 4) for x in (.055, -.055) for z in (.09, -.09)]; k.blob(c, (0, .2, 0), (.105, .1, .165), 1, .1); h = (0, .1, .24) if grast else (0, .28, .2); k.beam(0x3a312b, (0, h[1] + .05, h[2] - .04), (0, h[1] - .05, h[2] + .05), .065, .07, 0); [k.cone(0x3a312b, (e * .03, h[1] + .04, h[2] - .03), .018, .06, 3, (0, 0, -e * 1.7)) for e in (1, -1)]; k.ball(c, (0, h[1] + .055, h[2] - .05), .045, 0)
def lt29(k, p, ry=0, c=T, s=1., art=0):
    """Zierfigur: 0 Mann mit flachem Barett, 1 Frau mit weißer Haube und Schürze"""
    x, y, z = p
    with k.at(p, ry, s):
        if art: lat(k, [(.105, 0), (.075, .2), (.062, .35)], [c, c], 7, m=mt(c)); qd(k, KREIDE, (0, .03, .1), (.08, .16)); k.ball(0xecbd97, (0, .4, 0), .053, 0); lat(k, [(.062, .39), (.066, .43), (.03, .47)], KREIDE, 7, (0, 0, -.014))
        else: [k.rod(KREIDE, (e * .032, 0, 0), (e * .032, .1, 0), .02, 4) for e in (1, -1)]; lat(k, [(.09, .08), (.066, .2), (.075, .29), (.045, .35)], c, 7, m=mt(c)); lat(k, [(.06, .325), (.05, .36)], KREIDE, 7, cap=False); k.ball(0xecbd97, (0, .4, 0), .053, 0); lat(k, [(.06, .425), (.078, .435), (.06, .465)], EI, 8)
def maibaum(k, p, h=2.3, s=1., n=8, r=.85):
    """Maibaum: gewundene Bänder, Blumenkranz, lange Bänder zu Tanzenden"""
    x, y, z = p; m = 10; [k.cyl(T if i % 2 else KREIDE, (x, y + h * i / m, z), .04, h / m, 6, 1, m='t' if i % 2 else 'v') for i in range(m)]; k.tube(BUX2, [(x + math.cos(i / 10 * TAU) * .2, y + h - .14, z + math.sin(i / 10 * TAU) * .2) for i in range(11)], .045, 4); [k.ball((T, KREIDE, ROSA, 0xf0c63a)[i % 4], (x + math.cos(i / 8 * TAU) * .22, y + h - .11, z + math.sin(i / 8 * TAU) * .22), .045, 0, m='t' if i % 4 == 0 else 'v') for i in range(8)]; k.ball(GOLD, (x, y + h + .05, z), .06, 0)
    for i in range(n):
        a = (i + .3) / n * TAU; c = T if i % 2 else KREIDE; P = [(x + math.cos(a) * q, y + yy, z + math.sin(a) * q) for q, yy in ((.06, h - .04), (r * .5, h * .58), (r, .34))]; w = (-math.sin(a) * .02, 0, math.cos(a) * .02); [two(k, [tuple(u - v for u, v in zip(A, w)), tuple(u + v for u, v in zip(A, w)), tuple(u + v for u, v in zip(B, w)), tuple(u - v for u, v in zip(B, w))], [(0, 1, 2, 3)], c, mt(c)) for A, B in zip(P, P[1:])]
        i % 2 == 0 and lt29(k, (x + math.cos(a) * (r + .07), y, z + math.sin(a) * (r + .07)), -a - PI / 2 + .5, (T, 0x5a7a4a, 0xb5533a, 0x7a5a8a)[i // 2 % 4], .92, i // 2 % 2)
def zaun29(k, a, b, h=.3):
    """Lattenzaun aus gespaltener Eiche, weiß gekalkte Spitzen"""
    L = math.dist(a, b); n = max(2, round(L / .15)); r = math.atan2(-(b[1] - a[1]), b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), r): [bx(k, EI4, (0, h * t, -.012), (L, .035, .02), ohne=(0, 4, 5)) for t in (.3, .72)]; [k.add([(x - .035, 0, .008), (x + .035, 0, .008), (x + .035, h, .008), (x, h + .06, .008), (x - .035, h, .008)], [(0, 1, 2, 3, 4), (4, 3, 2, 1, 0)], mix(KALK2, EI4, k.R(0, .4)), jit=.03) for x in [-L / 2 + L * (i + .5) / n for i in range(n)]]
def rosenbogen(k, p, ry=0, w=.62, h=.95):
    """Laubenbogen mit Kletterrosen"""
    with k.at(p, ry):
        P = [(-w / 2, 0), (-w / 2, h * .62), (-w * .32, h * .88), (0, h), (w * .32, h * .88), (w / 2, h * .62), (w / 2, 0)]; [k.tube(EI4, [(x, y, z) for x, y in P], .02, 4) for z in (-.13, .13)]; i = 0
        for (a, b), (c, d) in zip(P, P[1:]):
            for t in (.3, .75): i += 1; x, y = a + (c - a) * t, b + (d - b) * t; k.blob(mix(BUX, BUX2, k.R()), (x, y, 0), (.09, .1, .17), 0, .1); cc = (T, KREIDE, ROSA)[i % 3]; [k.ball(cc, (x * 1.12, y + .06, z), .036, 0, m=mt(cc)) for z in (.1, -.08)]
def schild29(k, p, ry=0, c=T):
    """Wirtshausschild am Ausleger"""
    with k.at(p, ry): k.rod(IRON, (0, 0, 0), (0, 0, .4), .013, 4); k.rod(IRON, (0, -.14, 0), (0, 0, .24), .009, 3); bx(k, EI3, (0, -.32, .26), (.03, .26, .24)); [k.add([(e * .017, -.3, .16), (e * .017, -.3, .36), (e * .017, -.08, .36), (e * .017, -.08, .16)], [(0, 1, 2, 3) if e < 0 else (3, 2, 1, 0)], c, mt(c), jit=0) for e in (1, -1)]; [rose(k, (e * .02, -.19, .26), .06, e * PI / 2, False) for e in (1, -1)]
def bogengestell(k, p, ry=0, n=5, w=.95):
    """Ständer mit mannshohen Langbögen und Pfeilbündeln"""
    with k.at(p, ry):
        [k.beam(EI2, (q * w / 2, 0, e * .15), (q * w / 2, .7, 0), .05, .05, 0) for q in (1, -1) for e in (1, -1)]; bx(k, EI3, (0, .62, 0), (w + .14, .06, .06))
        for i in range(n): x = -w / 2 + w * (i + .5) / n; k.tube(0xb07a3e, [(x, .03, .16), (x, .3, .24), (x, .62, .2), (x, .95, .08), (x, 1.12, -.04)], .014, 4); k.rod(0xf2ede0, (x, .03, .16), (x, 1.12, -.04), .005, 3)
        [(lat(k, [(.05, 0), (.06, .2)], EI3, 6, (x, 0, .32)), [k.rod(CUT, (x + a, .15, .32 + b), (x + a * 1.6, .46, .32 + b * 1.6), .008, 3) for a, b in ((.02, 0), (-.02, .01), (0, -.02))], lat(k, [(.05, .4), (.055, .48)], KREIDE, 5, (x, 0, .32))) for x in (-w * .3, w * .3)]
def scheibe29(k, p, ry=0, s=1.):
    """Erdwall mit Strohscheibe, wie auf den Übungswiesen der Dörfer"""
    with k.at(p, ry, s): k.rock(0x7a8c4c, (0, 0, -.3), (.55, .62, .34), 11, 0); [k.beam(EI2, (e * .24, 0, .12), (e * .08, .82, -.02), .05, .05, 0) for e in (1, -1)]; k.st.append(k.st[-1] @ Matrix.Translation((0, .46, .08)) @ Matrix.Rotation(-.14, 4, 'X')); rng(k, STRAW, (0, 0, -.04), .3, .08, 12); [disc(k, c, (0, 0, .045 + i * .006), r, 11) for i, (c, r) in enumerate(((KREIDE, .27), (T, .2), (KREIDE, .125), (GOLD, .055)))]; [(k.rod(CUT, (x, y, .05), (x * 1.25, y + .05, .32), .009, 3), k.box(KREIDE, (x * 1.22, y + .025, .28), (.045, .045, .05), b=0)) for x, y in ((.05, .06), (-.1, -.05), (.02, -.12))]; k.st.pop()
def marktkreuz(k, p, s=1.):
    """Marktkreuz: achteckige Halle auf Pfeilern mit Bleidach, Laterne und Fiale"""
    with k.at(p, 0, s):
        [lat(k, [(.62 - i * .1, i * .07), (.62 - i * .1, i * .07 + .07)], (HAU3, HAU2)[i], 8, ph=PI / 8, cap=HAU2) for i in (0, 1)]; lat(k, [(.1, .14), (.07, .2), (.07, .8)], HAU2, 8); R = .47
        for i in range(8): a = (i + .5) / 8 * TAU; x, z = math.sin(a) * R, math.cos(a) * R; bx(k, HAU, (x, .14, z), (.09, .62, .09), (0, a, 0)); k.cone(HAU, (x * 1.04, .92, z * 1.04), .04, .2, 4)
        lat(k, [(.5, .74), (.56, .78), (.56, .93)], [HAU2, HAU], 8, ph=PI / 8, cap=False); lat(k, [(.56, .93), (.4, 1.05), (.2, 1.22), (.13, 1.34)], [T, BLEI, BLEI2], 8, ph=PI / 8); lat(k, [(.12, 1.32), (.12, 1.5), (.15, 1.53), (.05, 1.7), (0, 1.95)], [HAU, HAU2, HAU, HAU2], 8, ph=PI / 8); k.ball(GOLD, (0, 1.97, 0), .045, 0)
def brunnen29(k, p, s=1.):
    """Ziehbrunnen mit rundem Steinkranz und Reethaube"""
    with k.at(p, 0, s): lat(k, [(.3, 0), (.28, .32), (.32, .34), (.32, .39), (.2, .39), (.2, .2)], [HAU3, HAU2, HAU2, HAU, EI], 9, cap=0x3f7f9a); [bx(k, EI2, (e * .27, .3, 0), (.06, .62, .06)) for e in (1, -1)]; k.rod(EI3, (-.33, .7, 0), (.33, .7, 0), .04, 6); k.rod(ROPE, (.03, .7, .03), (.03, .5, .03), .01, 3); lat(k, [(.06, .36), (.08, .5)], EI4, 7, (.03, 0, .03), cap=0x3f7f9a); reetdach(k, (0, .88, 0), .6, .42, .3, .1, 0, .07, True, (), rows=5)
def eiche29(k, p, s=1.): bigoak(k, p, s)
# ====================================================================== Haupthallen
def dachreiter29(k, p, s=1., uhr=False):
    """Achteckiger Dachreiter mit offener Glockenlaterne und Bleihaube"""
    with k.at(p, 0, s): bx(k, KALK, (0, -.2, 0), (.46, .42, .46)); bx(k, HAU, (0, .2, 0), (.54, .05, .54)); [bx(k, EI2, (math.sin(a) * .19, .25, math.cos(a) * .19), (.05, .3, .05), (0, a, 0)) for a in [(i + .5) / 8 * TAU for i in range(8)]]; lat(k, [(.1, .3), (.075, .42), (.02, .48)], GOLD, 7); haube(k, (0, .55, 0), .23, .55)
def uhr29(k, p, r=.24, ry=0):
    """Turmuhr: blaues Blatt mit goldenen Strichen in quadratischem Steinrahmen"""
    with k.at(p, ry): pl(k, HAU, (0, -r * 1.25, 0), (r * 2.5, r * 2.5, .03)); disc(k, GOLD, (0, 0, .034), r * 1.08, 14); disc(k, 0x2b3f6e, (0, 0, .038), r, 14); [disc(k, GOLD, (math.sin(a) * r * .8, math.cos(a) * r * .8, .042), r * .08, 4) for a in [i / 12 * TAU for i in range(12)]]; rose(k, (0, 0, .043), r * .34, 0, False); [li(k, GOLD, (0, 0), (math.sin(a) * r * l, math.cos(a) * r * l), r * .09, .078) for a, l in ((.9, .74), (-1.1, .5))]
def hall_0_29(k):                                                       # Gutshalle: langes Fachwerkhaus unter Reet, Scheune, Ziehbrunnen, Bienenkörbe, Gemüse, Schafe, Eiche
    bod(k, 5.85, 5.85, RASEN); pfl(k, (0, 0, .55), .8, 2.0, PFL1, PFL2, .36)
    kate(k, (.1, 0, -1.45), 3.7, 1.5, 1.32, 1.05, 0, 'holz', 'raute', 0, 5, (-1.0, 1.0), .24, .2); erker29(k, (1.18, .12, -.625), .7, .8, .24, 0, False, 0, None, 2)
    with k.at((-.0, 0, -.45)): [bx(k, EI2, (e * .36, 0, .26), (.08, .72, .08)) for e in (1, -1)]; gab(k, (0, .72, .05), .55, .82, .42, KALK, PI / 2); reetdach(k, (0, .72, .05), .5, .8, .46, .12, PI / 2, .1, True, ()); k.st.append(k.st[-1] @ Matrix.Translation((0, .72, .33))); giebelfeld(k, .82, .4, 'sparren', r=.08); k.st.pop()
    schorn(k, (-1.75, 1.15, -1.75), 1.75, 1, .34, 0, 1.2, .085); bx(k, BRU, (-2.02, 0, -1.4), (.34, .9, .7)); bx(k, BRU2, (-2.02, .9, -1.4), (.26, 1.5, .4)); bx(k, HAU2, (-2.02, 2.4, -1.4), (.34, .07, .48)); k.mark('smoke', (-2.02, 2.6, -1.4))
    kate(k, (-1.95, 0, 1.0), 1.7, 1.1, .78, .9, PI / 2, 'holz', 'eng', 0, 2, (), .16, .12, LEHM); brunnen29(k, (1.35, 0, .75), 1.1); eiche29(k, (2.3, 0, -.35), 1.05)
    beet(k, (1.75, 0, 2.05), 1.25, .75, 6, 0, (0x7fae4a, 0xe8902c, 0x9cc070, 0xc8402e), EI3); bienen(k, (2.35, 0, 1.2), 1.1, -.5); [schaf(k, (x, 0, z), r, 1.15, g) for x, z, r, g in ((-.75, 1.75, .8, True), (-.35, 2.15, 2.2, False), (.45, 1.95, -.9, True))]
    zaun22(k, (-2.6, 2.55), (-.65, 2.65)); zaun22(k, (.65, 2.65), (2.6, 2.6)); zaun22(k, (2.64, 2.5), (2.64, 1.55)); [rosenbusch(k, (x, 0, -.32), .95) for x in (-1.45, -.75, .72)]; lt29(k, (-.55, 0, .5), .6, T, 1.05, 1); lt29(k, (.75, 0, 1.15), -1.5, 0x5a7a4a, 1.05)
    [standarte(k, (x, 0, .1), 1.95) for x in (-1.0, 2.62)]; hayb(k, (-1.2, 0, 1.0), .3, 1.1); k.mark('spots', (0, 0, 2.2), PI)
def hall_1_29(k):                                                       # Herrenhaus: Backstein unten, zwei vorkragende Giebelflügel, Halle mit hohem Erker, gedrehte Schornsteine, Maibaum auf dem Rasen
    bod(k, 5.85, 5.85, RASEN); pfl(k, (0, 0, .7), 1.0, 3.6, PFL1, PFL2, .38)
    haus29(k, (0, 0, -1.45), 2.6, 1.6, (.95, .85), 1.0, 0, 'ziegel', ('raute',), .0, tx=0, nf=5, quer=True, zier=False, tw_=.42, sf=0); erker29(k, (0, .98, -.65), .85, .72, .24, 0, False, None, None, 3); rose(k, (0, .74, -.62), .11, 0, False, KALK)
    [haus29(k, (e * 1.82, 0, -.95), 1.25, 2.1, (.95, .82), .95, 0, 'ziegel', ('vier',), .1, tx=9, nf=1, tuer=False, fb=.44, gfen=True, giebel='sparren') for e in (1, -1)]
    [schorn(k, (e * .78, 1.95, -2.0), 1.75, 3, None, 0, .75, .085, e > 0) for e in (1, -1)]; schorn(k, (-2.62, 0, -1.2), 3.7, 2, None, PI / 2, 2.6, .085)
    maibaum(k, (-1.45, 0, 1.55), 2.4, 1., 8, .8); knotengarten(k, (1.6, 0, 1.5), 1.7, 1.25); [zaun29(k, a, b) for a, b in (((-2.6, 2.65), (-.7, 2.65)), ((.7, 2.65), (2.6, 2.65)))]; rosenbogen(k, (0, 0, 2.6), 0, .95, 1.05); [rosenbusch(k, (x, 0, -.42), .95) for x in (-.95, .95)]; [buchs(k, (e * .62, 0, .05), .95, 1) for e in (1, -1)]
    [standarte(k, (x, 0, z), 2.05) for x, z in ((-.75, .55), (2.65, .55))]; lt29(k, (.35, 0, .65), .4, 0x7a3f5a, 1.05, 1); lt29(k, (.1, 0, 1.75), .2, T, 1.05); k.mark('spots', (0, 0, 2.75), PI)
def hall_2_29(k):                                                       # Palast: Torhaus aus Backstein mit achteckigen Haubentürmen, zinnenbekrönte Flügel mit Erkern, zwei hohe Fachwerkgiebel, Knotengarten im Ehrenhof
    bod(k, 5.9, 5.9, mix(RASEN, KIES, .5)); pfl(k, (0, 0, 1.4), 1.3, 2.7, PFL1, PFL2, .42)
    with k.at((0, 0, -1.4)):
        ziegel(k, (0, 0, 0), 4.3, 1.9, 1.9, 0, (0, 1, 3)); [bx(k, HAU, (0, y, 0), (4.38, .06, 1.98)) for y in (.95,)]; rf(k, ZT, (0, 1.88, -.05), 3.8, 1.45, .75, .0, 0, 4, .27, None, None, .0); [gab(k, (0, 1.88, -.05), 3.8, 1.4, .72, BK)]; zinnen(k, 4.3, 1.9, 1.88)
        [erker29(k, (e * 1.38, 0, .95), .8, 1.72, .26, 0, True, 0, 'zinne', 3) for e in (1, -1)]; [fen(k, (e * x, y, .952), .24, .36, 0, 2, HAU, True, True, True) for e in (1, -1) for x in (.82, 1.93) for y in (.38, 1.22)]; [fen(k, (e * 2.152, y, z), .26, .36, e * PI / 2, 2, HAU, True, True, True) for e in (1, -1) for z in (-.45, .45) for y in (.38, 1.22)]; [fen(k, (x, 1.2, -.952), .26, .36, PI, 2, HAU) for x in (-1.5, -.5, .5, 1.5)]
        [schorn(k, (e * x, 2.0, -.6), 1.55, 3, None, 0, .6, .085, x > 1) for e in (1, -1) for x in (.78, 1.62)]
    with k.at((0, 0, -.42)):                                            # Torhaus
        ziegel(k, (0, 0, 0), 1.35, 2.75, 1.1, 0, (0,)); zinnen(k, 1.35, 1.1, 2.73); tor29(k, (0, .02, .56), .62, .82, 0, HAU, T, True); [rose(k, (e * .47, .95, .565), .09, 0, False, HAU) for e in (1, -1)]
        erker29(k, (0, 1.12, .55), .78, .78, .2, 0, True, None, 'zinne', 3); uhr29(k, (0, 2.32, .562), .2); [achteck(k, (e * .72, 0, .5), .27, 3.05, 'haube', BK, 4, True) for e in (1, -1)]; [achteck(k, (e * .72, 0, -.5), .22, 2.95, 'haube', BK, 2, fahne=False, schlitze=False) for e in (1, -1)]
    [haus29(k, (e * 2.15, 0, .72), 1.05, 1.25, (.85, .72), .85, 0, 'ziegel', (a,), .09, nf=1, tx=0, tuer=False, fb=.38, gfen=True, gr=.1) for e, a in ((1, 'vier'), (-1, 'raute'))]
    [knotengarten(k, (e * 1.55, 0, 2.25), 1.6, .85) for e in (1, -1)]; [buchs(k, (e * .78, 0, 1.2), 1.1, 0) for e in (1, -1)]; [buchs(k, (e * .78, 0, 1.75), .95, 2) for e in (1, -1)]; [standarte(k, (e * 1.25, 0, 1.45), 2.2, 1.0, .44) for e in (1, -1)]; [lt29(k, (x, 0, z), r, c, 1.05, a) for x, z, r, c, a in ((-.3, 1.5, .7, T, 0), (-.05, 1.75, -2.2, 0x7a3f5a, 1), (.4, 2.4, .3, EI2, 0))]; k.mark('spots', (0, 0, 2.9), PI)
# ====================================================================== Wohnhäuser
def fhome_29_0(k):                                                      # Bauernkate: Reetdach mit Dachauge, Rosen an der Tür, Gemüse, Schaf
    bod(k, 2.85, 2.85, RASEN); kate(k, (-.05, 0, -.48), 1.85, 1.15, .82, .88, 0, 'holz', 'strebe', -.1, 3, (.5,), .2, .13); schorn(k, (-.62, .95, -.55), 1.15, 1, .28, 0, .75, .07); [rosenbusch(k, (x, 0, .3), .72) for x in (-.5, .28)]; beet(k, (.78, 0, .95), .75, .45, 4, 0, (0x7fae4a, 0xe8902c, 0x9cc070, 0xc8402e), EI3); schaf(k, (-.75, 0, .95), .9, 1.05, True); zaun29(k, (.2, 1.28), (1.2, 1.28)); pfl(k, (-.15, 0, .75), .36, .8, PFL1, PFL2, .3); lt29(k, (.12, 0, .62), .5, T)
def fhome_29_0_b(k):                                                    # Steinkate: Bruchstein und Reet, Giebel zur Straße, Bienenkörbe, Rosenbogen
    bod(k, 2.85, 2.85, RASEN); kate(k, (-.35, 0, -.4), 1.55, 1.15, .85, .95, PI / 2, 'stein', 'strebe', 9, 0, (), .18, .16, KALK, True, 'raute', tuer=False); tor29(k, (-.35, .02, .4), .32, .54, 0, HAU, T); [fen(k, (-.35 + e * .38, .32, .385), .2, .24, 0, 2, EI) for e in (1, -1)]
    with k.at((.62, 0, -.55)): bruch(k, (0, 0, 0), .8, .55, .9, 0, HAU3, 10); gab(k, (0, .55, 0), .8, .9, .55, KALK); reetdach(k, (0, .55, 0), .78, .9, .58, .14, 0, .08, True, ()); fen(k, (.0, .2, .455), .24, .2, 0, 2, EI)
    bx(k, BRU2, (-.35, 1.2, -1.05), (.26, .95, .24)); bx(k, HAU2, (-.35, 2.15, -1.05), (.33, .05, .31)); k.mark('smoke', (-.35, 2.3, -1.05)); bienen(k, (.85, 0, .45), 1., -.4); rosenbogen(k, (-.35, 0, .95), 0, .55, .8); [zaun29(k, a, b, .26) for a, b in (((-1.25, 1.0), (-.68, 1.0)), ((0, 1.0), (1.2, 1.0)))]; schaf(k, (.45, 0, 1.25), -1.2, .95); rosenbusch(k, (-1.0, 0, .45), .75); lt29(k, (.3, 0, .55), .4, 0x5a7a4a, 1, 1)
def fhome_29_0_c(k):                                                    # Weberkate: zwei versetzte Dächer, Tuchrahmen mit Bahn in Spielerfarbe
    bod(k, 2.85, 2.85, RASEN); kate(k, (.35, 0, -.65), 1.35, 1.0, .95, .85, 0, 'holz', 'raute', .3, 2, (), .16, .12, LEHM); kate(k, (-.72, 0, -.35), 1.05, .85, .72, .72, PI / 2, 'holz', 'eng', 9, 1, (), .14, .12, KALK, tuer=False, sf=0); fen(k, (-.72, .3, .19), .3, .24, 0, 2); schorn(k, (.8, 1.1, -.85), 1.0, 1, .26, 0, .6, .07)
    with k.at((.55, 0, .85), -.2): [k.rod(EI3, (x, 0, 0), (x, .55, 0), .025, 4) for x in (-.5, 0, .5)]; [k.rod(EI3, (-.55, y, 0), (.55, y, 0), .016, 4) for y in (.12, .52)]; k.add([(-.47, .13, .02), (.47, .13, .02), (.47, .5, .02), (-.47, .5, .02)], [(0, 1, 2, 3), (3, 2, 1, 0)], T, 't', jit=0); [qd(k, KREIDE, (x, .13, .026), (.05, .37)) for x in (-.3, .3)]
    [ballen(k, (x, 0, z), .8, 0xf1ead9) for x, z in ((-.35, .55), (-.15, .75))]; schaf(k, (-.95, 0, .95), .7, 1.05); schaf(k, (-.55, 0, 1.15), 2.4, .85, True); rosenbusch(k, (1.15, 0, -.0), .75); lt29(k, (.1, 0, .5), .6, T, 1, 1)
def fhome_29_1(k):                                                      # Kaufmannshaus: Backstein unten, vorkragender Giebel mit Erker
    bod(k, 2.9, 2.9, mix(RASEN, KIES, .35)); pfl(k, (0, 0, .85), 2.2, .75, PFL1, PFL2, .36); haus29(k, (-.2, 0, -.42), 1.45, 1.4, (.85, .76), .98, 0, 'ziegel', ('raute',), .1, tx=-.38, nf=2, gfen=True); erker29(k, (-.2, .95, .38), .66, .6, .17, 0, False, None, None, 2); schorn(k, (.72, 0, -.55), 2.75, 2, .34, PI / 2, 1.9, .075); beet(k, (.95, 0, .55), .5, .6, 3, 0, (0xc8402e, 0x7fae4a, KREIDE), HAU3); rosenbusch(k, (.35, 0, .55), .75); schild29(k, (-1.02, 1.2, .38), 0); lt29(k, (.2, 0, .95), .5, T); fass(k, (-1.15, 0, .35), .8)
def fhome_29_1_b(k):                                                    # Pfarrhof: Längsfront mit Zwerchhaus, enge Ständer, Steinsockel, Rosengarten
    bod(k, 2.9, 2.9, RASEN); pfl(k, (0, 0, .75), .5, 1.0, PFL1, PFL2, .32); haus29(k, (-.05, 0, -.62), 2.0, 1.1, (.78, .68), .72, 0, 'stein', ('eng',), .07, tx=0, nf=4, quer=True, giebel='raute', sf=1); zwerch(k, .62, .72, .8, 1.6, .0, .22, .55, .5, art='kreuz', fb=.38, n=2, gr=.07); schorn(k, (-.62, 1.65, -.75), 1.3, 2, None, 0, .55, .075)
    [zaun29(k, a, b, .26) for a, b in (((-1.3, 1.25), (-.32, 1.25)), ((.32, 1.25), (1.3, 1.25)))]; rosenbogen(k, (0, 0, 1.22), 0, .58, .85); [rosenbusch(k, (x, 0, z), .75) for x, z in ((-1.05, .15), (-.55, .2), (.55, .3), (1.1, .25))]; buchs(k, (-.95, 0, .75), .8, 1); lt29(k, (.35, 0, .7), .4, EI2)
def fhome_29_1_c(k):                                                    # Wirtshaus: Winkelbau mit Reet und Fachwerk, Schild mit Rose, Bierbänke und Fässer
    bod(k, 2.9, 2.9, mix(RASEN, KIES, .3)); kate(k, (.42, 0, -.7), 1.5, 1.05, 1.02, .9, 0, 'holz', 'raute', .1, 2, (), .16, .1); haus29(k, (-.68, 0, -.4), .95, 1.5, (.78, .7), .82, 0, 'holz', ('sparren',), .08, tx=0, nf=1, fb=.4, giebel='eng', gr=.09); schorn(k, (.95, 1.1, -.95), 1.25, 2, None, 0, .7, .07); schild29(k, (.0, 1.25, .3), 0); bx(k, EI4, (.55, .28, .55), (.85, .05, .3)); [bx(k, EI2, (.55 + e * .32, 0, .55), (.05, .28, .26)) for e in (1, -1)]; bx(k, EI4, (.55, .16, .86), (.85, .04, .13)); [bx(k, EI2, (.55 + e * .32, 0, .86), (.05, .16, .11)) for e in (1, -1)]; [lat(k, [(.03, .33), (.035, .41)], HAU2, 6, (x, 0, .55), cap=KREIDE) for x in (.35, .62, .8)]
    [fass(k, (x, 0, z), .85) for x, z in ((1.2, -.0), (1.2, .28))]; lt29(k, (.35, 0, 1.12), PI, T); lt29(k, (.72, 0, 1.1), PI - .3, 0x5a7a4a); rosenbusch(k, (-1.2, 0, .5), .65); buchs(k, (-.25, 0, .55), .7, 1)
def fhome_29_2(k):                                                      # Stadthaus: drei vorkragende Geschosse, jedes Feld anders verziert
    bod(k, 2.95, 2.95, PFL1); pfl(k, (0, 0, .95), 2.5, .8, PFL1, PFL2, .38); haus29(k, (-.12, 0, -.45), 1.45, 1.35, (.8, .72, .68), 1.0, 0, 'ziegel', ('vier', 'raute'), .1, tx=.38, nf=2, gfen=True); [erker29(k, (-.12, y, z), .7, .56, .16, 0, False, None, None, 2) for y, z in ((.88, .33), (1.6, .43))]; schorn(k, (.86, 0, -.55), 3.6, 3, .28, PI / 2, 2.55, .075); bx(k, BK, (.86, 0, -.55), (.24, 2.2, .8)); [lat(k, [(.1, 0), (.13, .2)], 0xb5653f, 7, (x, 0, .42)) or buchs(k, (x, 0, .42), .65, 0) for x in (-.95, .72)]; standarte(k, (1.25, 0, .35), 1.7, .7, .34, PI); lt29(k, (.1, 0, .85), .5, 0x7a3f5a, 1, 1); fass(k, (-1.2, 0, .1), .8); schild29(k, (-.75, 1.0, .33))
def fhome_29_2_b(k):                                                    # Ladenreihe: breite Front mit zwei Giebeln, offene Läden im Erdgeschoss
    bod(k, 2.95, 2.95, PFL1); pfl(k, (0, 0, .95), 2.5, .8, PFL1, PFL2, .38)
    with k.at((0, 0, -.5)):
        haus29(k, (0, 0, 0), 2.15, 1.25, (.82, .74), .7, 0, 'holz', ('eng',), .1, tx=0, nf=0, quer=True, giebel='raute', tuer=True, zier=False); [zwerch(k, e * .58, .98, .86, 1.6, .62, .24, .6, .5, art=a, fb=.5, n=3) for e, a in ((1, 'raute'), (-1, 'sparren'))]
        for e in (1, -1): qd(k, HZD, (e * .62, .32, .635), (.68, .36)); bx(k, EI4, (e * .62, .3, .74), (.74, .035, .24)); awn(k, (e * .62, .76, .72), .78, .3, .1, 5); [k.ball(c, (e * .62 + (i - 1.5) * .15, .37, .76), .05, 0, m=mt(c)) for i, c in enumerate((0xc8302c, 0x8fb04a, 0xe8b93a, T))]
    schorn(k, (0, 1.75, -.85), 1.35, 3, None, 0, .6, .078); lt29(k, (-.6, 0, .75), PI, T); lt29(k, (.5, 0, .85), PI, 0x5a7a4a, 1, 1); fass(k, (1.25, 0, .3), .8); buchs(k, (-1.25, 0, .4), .75, 1)
def fhome_29_2_c(k):                                                    # Backsteinhaus: Treppen-Türmchen mit Haube, Erker aus Haustein, Zinnen, Hofmauer
    bod(k, 2.95, 2.95, mix(RASEN, PFL1, .5)); pfl(k, (0, 0, .95), 2.5, .8, PFL1, PFL2, .38)
    with k.at((-.0, 0, -.5)):
        ziegel(k, (0, 0, 0), 1.75, 1.75, 1.3, 0, (0, 1, 3)); bx(k, HAU, (0, .9, 0), (1.82, .05, 1.37)); erker29(k, (.3, 0, .65), .78, 1.55, .22, 0, True, 0, 'zinne', 3); tor29(k, (-.42, .02, .665), .36, .58); fen(k, (-.42, 1.12, .652), .28, .36, 0, 2, HAU, True, True, True); [fen(k, (e * .877, y, 0), .28, .34, e * PI / 2, 2, HAU, True, True, True) for e in (1, -1) for y in (.36, 1.14)]
        gab(k, (0, 1.75, 0), 1.7, 1.2, .72, BK); rf(k, ZT, (0, 1.73, 0), 1.5, 1.2, .74, .0, 0, 4, .27, None, None, .0); zinnen(k, 1.75, 1.3, 1.73, seiten=(0, 2)); [(k.at((e * .86, 1.74, 0), PI / 2).__enter__(), treppen(k, (0, 0, 0), 1.3, .82, 4, .1, BK, HAU, False), k.st.pop()) for e in (1, -1)]
        achteck(k, (-.92, 0, .62), .24, 2.3, 'haube', BK, 3, True)
    schorn(k, (.45, 1.9, -.7), 1.5, 3, None, 0, .55, .078); rosenbusch(k, (.95, 0, .45), .75); buchs(k, (1.2, 0, .85), .8, 2); standarte(k, (1.28, 0, .1), 1.7, .7, .34, PI); lt29(k, (.05, 0, .75), .4, T); beet(k, (-1.05, 0, .8), .5, .35, 3, 0, (0xc8402e, KREIDE, 0x7fae4a), HAU3)
# ====================================================================== Schiffbau
def rumpf29(k, p, L=3.2, B=.62, H=.95, ry=0, haut=.55, streifen=True):
    """Galeonenrumpf im Bau auf der Helling, Kiel entlang z, Bug bei +z: hinten beplankt, vorn stehen die Spanten offen, dazu Stapelhölzer und Stützen. haut = beplankter Anteil"""
    with k.at(p, ry):
        S = 13; U = [-1 + 2 * i / (S - 1) for i in range(S)]; bw = lambda u: B * ((1 - max(0, u) ** 2.4) ** .8 if u > 0 else 1 - .42 * abs(u) ** 2.2); yk = .3; top = lambda u: H + .22 * max(0, -u) ** 1.6 * 1.6 + .12 * max(0, u) ** 2; Q = [(0, 0), (.42, .05), (.82, .24), (1, .5), (.97, .78), (.86, 1)]
        def P(u, j, s): w, y = Q[j]; b = bw(u); rk = max(0, u - .55) ** 2 * 1.1 + max(0, -u - .6) ** 2 * .7; y = max(y, 0) ; yy = yk + rk + (top(u) - rk) * y; return (s * b * w, yy, L / 2 * u + (.2 * max(0, u) ** 2 * y))
        cut = -1 + 2 * haut
        for i in range(S - 1):
            u0, u1 = U[i], U[i + 1]
            for s in (1, -1):
                for j in range(5):
                    if u0 >= cut + (.17 * (4 - j) - .3): continue
                    c = T if streifen and j == 3 else KREIDE if streifen and j == 4 and i % 2 else mix(EI3, EI4, .25 + .5 * ((i + j) % 2)); a = [P(u0, j, s), P(u1, j, s), P(u1, j + 1, s), P(u0, j + 1, s)]; k.add(a, [(0, 1, 2, 3) if s < 0 else (3, 2, 1, 0)], c, mt(c), jit=.05); k.add(a, [(3, 2, 1, 0) if s < 0 else (0, 1, 2, 3)], EI2, jit=.03)
        E = [P(-1, j, 1) for j in range(6)] + [P(-1, j, -1) for j in range(5, 0, -1)]; k.add(E, [tuple(range(len(E)))[::-1]], EI3, jit=0)
        with k.at((0, 0, -L / 2 - .01), PI): rose(k, (0, yk + H * .82, .02), .15, 0, False, KREIDE); [fen(k, (x, yk + H * .5, .0), .16, .16, 0, 2, GOLD) for x in (-.18, .18)]
        for u in U[1:-1] + [(a + b) / 2 for a, b in zip(U[6:], U[7:])]:
            if u > cut - .35: [k.beam(EI4, P(u, j, s), P(u, j + 1, s), .055, .06, 0) for s in (1, -1) for j in range(5)]; u < .8 and k.beam(EI3, P(u, 4, 1), P(u, 4, -1), .05, .05, 0)
        k.beam(EI2, (0, yk - .03, -L / 2 - .06), (0, yk - .03, L * .34), .1, .12, 0); k.tube(EI2, [(0, yk - .03, L * .33), (0, yk + .12, L * .44), (0, yk + .5, L * .54), (0, yk + H + .22, L * .63)], .065, 5); k.beam(EI2, (0, yk - .03, -L / 2 - .02), (0, yk + .8, -L / 2 - .1), .09, .1, 0)
        [bx(k, EI2, (0, 0, L * u), (.5, yk - .08, .16)) for u in (-.42, -.26, -.1, .06, .22)]; [k.beam(EI2, (s * .36, .1, -L * .62), (s * .36, .03, L * .62), .12, .12, 0) for s in (1, -1)]
        [k.beam(EI4, (s * (B + .42), 0, L * u), (s * bw(2 * u) * .97, yk + H * .5, L * u), .055, .055, 0) for s in (1, -1) for u in (-.36, -.12, .12, .33)]
def geruest(k, a, b, h=.75, w=.26):
    """Baugerüst mit zwei Laufbohlen"""
    L = math.dist(a, b); r = math.atan2(-(b[1] - a[1]), b[0] - a[0]); n = max(2, round(L / .7) + 1)
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), r): [k.rod(EI3, (-L / 2 + L * i / (n - 1), 0, e * w / 2), (-L / 2 + L * i / (n - 1), h + .3, e * w / 2), .025, 4) for i in range(n) for e in (1, -1)]; [bx(k, CUT, (0, h * q, 0), (L + .1, .035, w)) for q in (.55, 1)]; k.beam(EI3, (-L / 2, .05, w / 2 + .01), (L / 2, h, w / 2 + .01), .035, .03, 0)
def mastkran(k, p, ry=0, h=3.0, last='mast'):
    """Zweibock mit Flaschenzug zum Einsetzen der Masten"""
    with k.at(p, ry): [k.beam(EI3, (e * .5, 0, 0), (0, h, .5), .09, .09, 0) for e in (1, -1)]; [k.beam(EI2, (-.5 + q, h * f, .5 * f), (.5 - q, h * f, .5 * f), .06, .06, 0) for q, f in ((.15, .3), (.3, .6))]; k.rod(ROPE, (0, h, .5), (0, .1, -.42), .016, 4); bx(k, EI2, (0, 0, -.42), (.3, .16, .2)); k.ball(IRON, (0, h - .1, .52), .08, 0); k.rod(ROPE, (0, h - .12, .53), (0, h - .75, .53), .014, 4)
def anker29(k, p, ry=0, s=1.):
    """Stockanker, angelehnt"""
    with k.at(p, ry, s, rx=-.35): k.rod(IRON, (0, .05, 0), (0, .95, 0), .035, 6); k.tube(IRON, [(-.34, .32, 0), (-.24, .12, 0), (0, .03, 0), (.24, .12, 0), (.34, .32, 0)], .035, 5); [k.cone(IRON, (e * .34, .3, 0), .075, .16, 4, (0, 0, -e * .35)) for e in (1, -1)]; k.rod(EI2, (0, .78, -.3), (0, .78, .3), .045, 6); rng(k, IRON, (0, 1.02, -.02), .08, .03, 7)
def staende29(k, p, ry=0, art='obst', w=1.1):
    """Marktbude: Eichengestell mit steilem Streifendach und Rosenwimpel"""
    with k.at(p, ry):
        [bx(k, EI2, (x * w / 2, 0, z), (.05, .92 if z < 0 else .76, .05)) for x in (1, -1) for z in (-.3, .3)]; awn(k, (0, .96, -.36), w + .16, .76, .2, 7); bx(k, EI4, (0, .32, .06), (w - .04, .045, .46)); bx(k, EI3, (0, 0, .06), (w - .14, .32, .36))
        for i in range(4):
            x = -w / 2 + w * (i + .5) / 4
            if art == 'tuch': bx(k, (T, BK3, KREIDE, T)[i], (x, .365, .05), (.18, .1 + .07 * (i % 2), .32))
            elif art == 'wolle': k.blob(0xf1ead9, (x, .43, .05), (.11, .09, .14), 1, .1)
            elif art == 'fisch': bx(k, EI2, (x, .365, .05), (.2, .05, .34)); [k.beam(STEEL, (x + q * .05, .43, -.06), (x + q * .05, .43, .15), .045, .025, 0) for q in (1, -1)]
            elif art == 'zinn': lat(k, [(.05, 0), (.06, .1), (.045, .14)], HAU2, 7, (x, .365, .1)); disc(k, STEEL, (x, .45, -.1), .08, 8)
            else: [k.ball((0xc8302c, 0x8fb04a, 0xe8b93a, 0xc8302c)[i], (x + q * .05, .4, .05 + r * .08), .05, 0) for q in (1, -1) for r in (1, -1)]
def zelt29(k, p, r=.6, h=1.25, ry=0):
    """Rundes Feldzelt in Weiß und Spielerfarbe mit Rosenspitze"""
    with k.at(p, ry):
        n = 10
        for i in range(n):
            a, b = i / n * TAU, (i + 1) / n * TAU; c = T if i % 2 else KREIDE; q = lambda a, R, y: (math.sin(a) * R, y, math.cos(a) * R); i != 0 and k.add([q(a, r, 0), q(b, r, 0), q(b, r * .94, h * .5), q(a, r * .94, h * .5)], [(0, 1, 2, 3)], c, mt(c), jit=0); k.add([q(a, r * 1.06, h * .5), q(b, r * 1.06, h * .5), (0, h, 0)], [(0, 1, 2)], c, mt(c), jit=0); k.add([q(a, r * 1.06, h * .5), q(b, r * 1.06, h * .5), q(b, r * 1.07, h * .41), q((a + b) / 2, r * 1.07, h * .36), q(a, r * 1.07, h * .41)], [(4, 3, 2, 1, 0)], KREIDE if i % 2 else T, 'v' if i % 2 else 't', jit=0)
        with k.at((0, 0, 0), PI / n): qd(k, HZD, (0, 0, r * .9), (r * .55, h * .46))
        k.ball(GOLD, (0, h + .02, 0), .05, 0); k.rod(GOLD, (0, h, 0), (0, h + .3, 0), .012, 4); k.add([(0, h + .3, 0), (.26, h + .24, 0), (0, h + .16, 0)], [(0, 1, 2), (2, 1, 0)], T, 't', jit=0)
def hippen(k, p, ry=0, n=5, w=.9, h=1.45):
    """Gestell mit Hippen (Stangenwaffen) in Reih und Glied"""
    with k.at(p, ry):
        [bx(k, EI2, (e * w / 2, 0, 0), (.06, .75, .3)) for e in (1, -1)]; [bx(k, EI3, (0, y, 0), (w + .1, .05, .1)) for y in (.3, .68)]
        for i in range(n): x = -w * .42 + w * .84 * i / (n - 1); k.rod(EI4, (x, .02, .1), (x, h, -.02), .017, 4); two(k, [(x, h - .02, -.02), (x + .02, h + .24, -.03), (x + .1, h + .28, -.03), (x + .09, h + .2, -.03), (x + .05, h + .1, -.03), (x + .07, h, -.02)], [(0, 5, 4, 3, 2, 1)], STEEL); k.cone(STEEL, (x, h + .2, -.03), .022, .2, 4)
def uniq_29(k):                                                         # Königliche Werft: Galeone auf der Helling im gepflasterten Hof, Zeughaus mit Uhrturm, Mastenkran, Mastholz, Anker, Pechkessel
    bod(k, 4.45, 4.45, KIES); pfl(k, (0, 0, .35), 4.0, 3.2, PFL1, PFL2, .46)
    haus29(k, (-1.15, 0, -1.55), 1.9, 1.05, (.82, .7), .68, 0, 'ziegel', ('raute',), .08, tx=0, nf=3, quer=True, giebel='raute', tw_=.5, sf=0, tuer=True); haus29(k, (1.6, 0, -1.5), .95, 1.2, (.82, .7), .75, 0, 'ziegel', ('vier',), .08, tx=0, nf=1, fb=.34, gfen=True, gr=.09)
    with k.at((.42, 0, -1.6)): ziegel(k, (0, 0, 0), .95, 2.7, .95, 0, (0, 1, 3)); [bx(k, HAU, (0, y, 0), (1.02, .05, 1.02)) for y in (.95, 1.8)]; [uhr29(k, (math.sin(a) * .478, 2.22, math.cos(a) * .478), .2, a) for a in (0, PI / 2, -PI / 2)]; fen(k, (0, 1.15, .478), .3, .42, 0, 2, HAU, True, True, True); tor29(k, (0, .02, .49), .42, .62, 0, HAU, T, True); zinnen(k, .95, .95, 2.68, sp=.26); achteck(k, (0, 2.7, 0), .27, .55, 'haube', KALK, 0, False, False, .75)
    rumpf29(k, (-.12, .02, .42), 3.05, .56, .86, PI / 2, .5); geruest(k, (-1.75, -.42), (.1, -.42), .85); geruest(k, (-1.4, 1.3), (.25, 1.3), .6, .24)
    mastkran(k, (1.72, 0, .55), -PI / 2, 3.0); k.beam(CUT, (1.18, 1.0, .55), (1.18, 2.3, .55), .13, .13, 0)
    [k.rod(mix(EI4, CUT, k.R()), (-1.95, .1 + y, z), (.35, .1 + y, z), .085, 7, .72) for y, z in ((0, 1.72), (0, 1.9), (.15, 1.81))]; brt(k, (1.05, 0, 1.75), 4, .45, 1.0, PI / 2 + .1); anker29(k, (1.95, 0, 1.55), -.5, .95)
    kessel(k, (-2.0, 0, .55), .85, IRON, 0x1c1714, False); k.mark('fire', (-2.0, .12, .55)); k.mark('smoke', (-2.0, .75, .55)); [fass(k, (x, 0, z), .8) for x, z in ((2.0, -.45), (1.75, -.5))]
    [standarte(k, (x, 0, z), 2.2, .95, .42) for x, z in ((-2.05, -.75),)]; lt29(k, (-.55, .85, -.42), 0, T); lt29(k, (-1.3, .0, 1.5), PI, 0x5a7a4a); lt29(k, (.7, 0, 1.3), PI, T); lt29(k, (1.35, 0, -.55), .3, 0x7a3f5a); k.mark('spots', (.1, 0, 1.5), PI)
# ====================================================================== Truppen- und Wirtschaftsbauten
def n29_barracks_0(k):                                                  # Musterplatz: Reethalle, Hippen im Gestell, Zelt, Trommeln
    bod(k, 4.45, 4.45, RASEN); kate(k, (-.35, 0, -1.25), 2.7, 1.25, 1.1, .95, 0, 'holz', 'kreuz', 0, 4, (.75,), .2, .15); schorn(k, (-1.3, 1.25, -1.45), 1.2, 1, .28, 0, .7, .08); zelt29(k, (1.45, 0, .1), .62, 1.4, -.3); hippen(k, (-1.55, 0, .35), .3, 6, 1.0); lat(k, [(.16, 0), (.17, .03), (.17, .24), (.16, .27)], [EI2, T, EI2], 9, (.35, 0, .3), cap=KREIDE); lat(k, [(.13, 0), (.14, .03), (.14, .2), (.13, .22)], [EI2, KREIDE, EI2], 9, (.65, 0, .5), cap=KREIDE)
    for x in (-1.0, 1.0): bx(k, EI3, (x, 0, 1.5), (.07, .85, .07)); bx(k, EI3, (x, .62, 1.5), (.55, .06, .06)); lat(k, [(.12, .4), (.15, .62), (.08, .74)], STRAW, 7, (x, 0, 1.5)); k.ball(STRAW, (x, .86, 1.5), .1, 0); rose(k, (x, .56, 1.65), .07, 0, False, KREIDE)
    zaun29(k, (-2.05, 2.0), (-.6, 2.05)); [standarte(k, (x, 0, -.35), 1.95) for x in (-1.95, 2.0)]; lt29(k, (-.2, 0, .7), .5, T); k.mark('spots', (0, 0, 1.4), PI)
def n29_barracks_1(k):                                                  # Torkaserne: zinnenbekrönter Backsteinbau zwischen Haubentürmen, Hippen, Kanone
    bod(k, 4.45, 4.45, KIES); pfl(k, (0, 0, .85), 3.8, 1.9, PFL1, PFL2, .44)
    with k.at((0, 0, -1.15)):
        ziegel(k, (0, 0, 0), 3.0, 1.55, 1.45, 0, (0, 1, 3)); gab(k, (0, 1.54, 0), 2.9, 1.15, .6, BK); rf(k, ZT, (0, 1.54, 0), 2.75, 1.15, .62, .0, 0, 4, .27, None, None, .0); zinnen(k, 3.0, 1.45, 1.53); tor29(k, (0, .02, .745), .6, .8, 0, HAU, T, True); rose(k, (0, 1.2, .73), .15, 0, True, KREIDE)
        [fen(k, (e * x, y, .73), .26, .32, 0, 2, HAU, True, True, True) for e in (1, -1) for x in (.98,) for y in (.3, .98)]; [achteck(k, (e * .52, 0, .68), .2, 2.1, 'haube', BK, 3, True) for e in (1, -1)]; [achteck(k, (e * 1.5, 0, .7), .25, 1.95, 'zinne', BK, 2, True) for e in (1, -1)]; [schorn(k, (e * .9, 1.7, -.5), 1.35, 2, None, 0, .55, .08, e > 0) for e in (1, -1)]
    hippen(k, (-1.7, 0, .55), PI / 2 - .25, 6, 1.0); kanone22(k, (1.45, 0, .75), -.4, 1.05); [k.ball(IRON, (1.85 + (i % 2) * .12, .06 + (i // 2) * .1, 1.15), .06, 0) for i in range(3)]; [standarte(k, (x, 0, 1.6), 2.0) for x in (-2.0, 2.0)]; [lt29(k, (e * .5, 0, .1), 0, T) for e in (1, -1)]; [buchs(k, (e * .85, 0, -.2), .8, 0) for e in (1, -1)]; k.mark('spots', (0, 0, 1.4), PI)
def n29_range_0(k):                                                     # Übungswiese: Erdwälle mit Scheiben, Reetlaube, Bögen, Eibe
    bod(k, 4.45, 4.45, RASEN)
    with k.at((-1.05, 0, -1.2)): [bx(k, EI2, (x, 0, z), (.09, .95, .09)) for x in (-.85, 0, .85) for z in (-.45, .45)]; bx(k, KALK, (0, 0, -.42), (1.75, .95, .06)); k.at((0, 0, -.38)).__enter__(); fach(k, 1.75, .95, 'kreuz', 3); k.st.pop(); gab(k, (0, .95, 0), 1.75, .95, .62, KALK); reetdach(k, (0, .95, 0), 1.75, .95, .66, .2, 0, .14); bogengestell(k, (0, 0, 1.0), .1, 6, 1.3); zelt29(k, (2.75, 0, 2.55), .5, 1.15, -.5)
    [scheibe29(k, (x, 0, z), r, 1.1) for x, z, r in ((.6, -1.35, .05), (1.6, -1.2, -.12))]; [k.beam(EI3, (.3 + i * .32, 0, .62), (.36 + i * .32, .42, .85), .045, .045, 0) for i in range(5)]; hayb(k, (-1.95, 0, .15), .3); lt29(k, (.75, 0, .35), PI, T); lt29(k, (1.35, 0, .4), PI, 0x5a7a4a); [k.cone(mix(BUX, 0x274d2e, .5), (-1.75, y, 1.35), r, h, 8) for y, r, h in ((.15, .4, .8), (.55, .32, .75))]; k.rod(BARK, (-1.75, 0, 1.35), (-1.75, .3, 1.35), .07, 5); [standarte(k, (x, 0, z), 1.95) for x, z in ((-2.0, -.4), (2.05, .3))]; k.mark('spots', (0, 0, 1.55), PI)
def n29_range_1(k):                                                     # Schützengilde: Fachwerkhaus mit offener Schießlaube, Bogenmacher, Scheiben
    bod(k, 4.45, 4.45, mix(RASEN, KIES, .4)); pfl(k, (-.7, 0, .35), 2.5, 1.2, PFL1, PFL2, .42); haus29(k, (-.95, 0, -1.2), 2.1, 1.25, (.85, .74), .78, 0, 'ziegel', ('sparren',), .09, tx=-.6, nf=3, quer=True, giebel='sparren'); zwerch(k, -.95, .95, .92, 1.75, -.55, .3, .55, .62, art='raute', fb=.55); schorn(k, (-1.55, 1.8, -1.4), 1.3, 2, None, 0, .6, .078)
    [scheibe29(k, (x, 0, -1.45), r, 1.05) for x, r in ((.85, .06), (1.7, -.08))]; bogengestell(k, (-1.55, 0, .5), .35, 5, .9); bx(k, EI4, (1.35, .32, .35), (.95, .06, .26)); [bx(k, EI2, (1.35 + e * .36, 0, .35), (.06, .32, .2)) for e in (1, -1)]; k.tube(0xb07a3e, [(.95, .42, .35), (1.2, .47, .35), (1.5, .47, .35), (1.78, .42, .35)], .018, 4); lt29(k, (1.35, 0, .02), 0, 0x5a7a4a); lt29(k, (.35, 0, .2), PI + .4, T); [standarte(k, (x, 0, z), 2.0) for x, z in ((-2.05, .1), (2.05, .7))]; [rosenbusch(k, (x, 0, 1.75), .85) for x in (-1.7, 1.7)]; hecke(k, (.7, 1.75), (1.4, 1.75), .22); k.mark('spots', (0, 0, 1.65), PI)
def n29_stable_0(k):                                                    # Stall: langes Reetdach, Boxen, Koppel mit Pferd und Schafen
    bod(k, 4.45, 4.45, RASEN)
    with k.at((-.15, 0, -1.2)): bx(k, HAU3, (0, 0, 0), (3.1, .12, 1.3)); bx(k, KALK, (0, .12, 0), (3.0, .93, 1.2)); [k.at((e * 1.5, .12, 0), e * PI / 2).__enter__() and None or (fach(k, 1.2, .93, 'strebe'), k.st.pop()) for e in (1, -1)]; boxen(k, (0, .1, .62), 4, 2.9, .76, (0x8a5a34, 0xd8cbb4, None, 0x4a3426), EI3, EI2, HZD); [bx(k, EI2, (x, .1, .63), (.08, .93, .1)) for x in (-1.45, -.725, 0, .725, 1.45)]; gab(k, (0, 1.05, 0), 3.0, 1.2, .82, KALK); reetdach(k, (0, 1.05, 0), 3.0, 1.2, .85, .2, 0, .18)
    [zaun22(k, a, b) for a, b in (((-2.0, .35), (-1.95, 1.75)), ((-1.95, 1.75), (-.5, 1.95)))]; nag(k, (-1.15, 0, .95), .8, 0x7a4e30, 1.05); [schaf(k, (x, 0, z), r, 1.15, g) for x, z, r, g in ((1.35, .85, -.8, True), (1.75, 1.3, 2., False))]; trough(k, (.55, 0, .35), .1, .9); [hayb(k, (x, 0, z), .1) for x, z in ((1.8, -.1), (1.45, .1))]; standarte(k, (2.05, 0, .45), 1.9); lt29(k, (.2, 0, .85), .5, T); k.mark('spots', (.3, 0, 1.6), PI)
def n29_stable_1(k):                                                    # Marstall: Backsteinflügel mit Boxen, Fachwerkgiebel am Kopfende, Dachreiter
    bod(k, 4.45, 4.45, KIES); pfl(k, (-.2, 0, .3), 3.6, 1.3, PFL1, PFL2, .44)
    with k.at((-.75, 0, -1.25)): ziegel(k, (0, 0, 0), 2.8, 1.15, 1.25, 0, (3,), True, .12); boxen(k, (0, .06, .64), 4, 2.55, .76, (0x4a3426, 0xd8cbb4, 0x8a5a34, None), EI3, HAU, HZD); [rose(k, (x, .99, .635), .08, 0, False, KREIDE) for x in (-.96, -.32, .32, .96)]; gab(k, (0, 1.15, 0), 2.8, 1.25, .78, BK); rf(k, ZT, (0, 1.15, 0), 2.75, 1.25, .8, .14, 0, 5, .28, TRAUF, EI, .08); dachreiter29(k, (-.3, 1.95, 0), .85)
    haus29(k, (1.35, 0, -1.05), 1.1, 1.6, (.9, .74), .88, 0, 'ziegel', ('vier',), .09, tx=0, nf=1, fb=.36, gfen=True, gr=.09); schorn(k, (.72, 1.6, -1.5), 1.6, 2, None, 0, .7, .078); nag(k, (.55, 0, .6), -1., 0xd8cbb4, 1.05); lt29(k, (.1, 0, .55), 1.2, T); trough(k, (-1.35, 0, .55), 0, 1.0); [hayb(k, (-1.8, y, z), .1) for y, z in ((0, 1.35), (0, 1.65), (.24, 1.5))]; knotengarten(k, (1.4, 0, 1.5), 1.1, .75); [standarte(k, (x, 0, z), 2.0) for x, z in ((-2.05, .1), (2.08, .55))]; k.mark('spots', (0, 0, 1.75), PI)
def n29_market_0(k):                                                    # Dorfanger: Marktkreuz, Buden mit Wolle, Obst, Tuch, Schafpferch
    bod(k, 4.45, 4.45, RASEN); pfl(k, (0, 0, .2), 2.2, 2.2, PFL1, PFL2, .42); marktkreuz(k, (0, 0, -.2), .95); kate(k, (1.3, 0, -1.4), 1.3, 1.0, .85, .8, 0, 'holz', 'eng', 0, 1, (), .16, .12); staende29(k, (-1.3, 0, -1.3), .15, 'wolle'); staende29(k, (-1.55, 0, .45), PI / 2 - .2, 'obst'); staende29(k, (1.55, 0, .55), -PI / 2 + .2, 'tuch'); [zaun22(k, a, b, .28) for a, b in (((-1.95, 1.25), (-.7, 1.3)), ((-.7, 1.3), (-.65, 2.0)), ((-.65, 2.0), (-1.9, 1.95)), ((-1.9, 1.95), (-1.95, 1.25)))]; [schaf(k, (x, 0, 1.62), r, 1.05) for x, r in ((-1.6, .5), (-1.25, 2.5), (-.95, -.6))]; lt29(k, (-.85, 0, .4), -1.5, T); lt29(k, (.75, 0, .75), 1.5, 0x7a3f5a, 1, 1); [standarte(k, (x, 0, z), 1.95) for x, z in ((-2.05, -.5), (2.05, -.55))]; k.mark('spots', (.3, 0, 1.6), PI)
def n29_market_1(k):                                                    # Markthalle auf Eichenpfosten: offen unten, oben Fachwerk mit drei Giebeln, Dachreiter
    bod(k, 4.45, 4.45, KIES); pfl(k, (0, 0, .2), 4.0, 3.2, PFL1, PFL2, .44)
    with k.at((0, 0, -.95)):
        [(bx(k, HAU2, (x, 0, z), (.2, .14, .2)), bx(k, EI2, (x, .14, z), (.13, .86, .13)), z > 0 and [k.beam(EI3, (x, .72, z), (x + e * .24, .97, z), .055, .055, 0) for e in (1, -1)]) for x in (-1.5, -.75, 0, .75, 1.5) for z in (-.6, .6)]; bx(k, HZD, (0, 0, -.55), (2.9, 1.0, .05)); bx(k, EI2, (0, .97, 0), (3.5, .1, 1.65)); [bx(k, (T, BK3, 0xd2b98a, 0xf1ead9, EI3)[i % 5], (x, 0, -.1), (.36, .26 + .08 * (i % 3), .34)) for i, x in enumerate((-1.15, -.45, .3, 1.1))]
        with k.at((0, 1.05, 0)): geschoss(k, 3.4, .72, 1.55, 'raute', 'strebe', [], (-.35, .35))
        gab(k, (0, 1.77, 0), 3.4, 1.55, .85, KALK); rf(k, ZT, (0, 1.77, 0), 3.4, 1.55, .87, .14, 0, 5, .28, TRAUF, EI, .14); [(k.at((e * 1.7, 1.77, 0), e * PI / 2).__enter__(), giebelfeld(k, 1.55, .85, 'raute'), k.st.pop()) for e in (1, -1)]; [zwerch(k, x, .92, 1.0, 1.95, .78, .16, .58, .72, art=a, giebel='sparren', fb=.52, buegen=False) for x, a in ((-1.12, 'raute'), (0, 'sparren'), (1.12, 'vier'))]; dachreiter29(k, (0, 2.7, -.1), 1.)
    staende29(k, (-1.5, 0, .95), .3, 'fisch', 1.0); staende29(k, (1.5, 0, .95), -.3, 'zinn', 1.0); lt29(k, (-.55, 0, .3), .3, T); lt29(k, (.55, 0, .5), -.6, 0x7a3f5a, 1, 1); lt29(k, (-.2, 0, 1.3), 2.6, 0x5a7a4a); [fass(k, (x, 0, z), .85) for x, z in ((.2, 1.75), (.48, 1.65))]; [standarte(k, (x, 0, .25), 2.0) for x in (-2.05, 2.05)]; k.mark('spots', (0, 0, 1.8), PI)
def masswerk(k, p, w, h, ry=0, n=3):
    """Hohes Kirchenfenster im flachen Spitzbogen mit Maßwerk, bunte Felder"""
    with k.at(p, ry):
        A = lambda e, z: [(-w / 2 - e, -e * .5, z), (w / 2 + e, -e * .5, z), (w / 2 + e, h * .66, z), (w * .3 + e * .6, h * .87 + e * .5, z), (0, h + e, z), (-w * .3 - e * .6, h * .87 + e * .5, z), (-w / 2 - e, h * .66, z)]; k.add(A(.05, .02), [tuple(range(7))], HAU, jit=0); k.add(A(0, .026), [tuple(range(7))], GLOW, 'g', jit=0)
        q = w / n; [qd(k, HAU, (-w / 2 + q * i, 0, .034), (.028, h * .8)) for i in range(1, n)]; qd(k, HAU, (0, h * .36, .035), (w, .03)); [qd(k, (T, BK3, 0x3f6f9a, 0xd9a53a)[(i + j) % 4], (-w / 2 + q * (i + .5), h * (.12 + .36 * j), .03), (q * .5, h * .16)) for i in range(n) for j in (0, 1)]; [li(k, HAU, (-w / 2 + q * i, h * .62), (-w / 2 + q * (i + .5), h * .78), .022, .036) or li(k, HAU, (-w / 2 + q * (i + 1), h * .62), (-w / 2 + q * (i + .5), h * .78), .022, .036) for i in range(n)]
def fiale(k, p, h=.4, r=.05): lat(k, [(r, 0), (r, h * .4), (r * 1.5, h * .46), (r * .7, h * .55), (0, h)], [HAU, HAU2, HAU, HAU2], 4, p, PI / 4)
def grab29(k, p, ry=0): x, y, z = p; bx(k, HAU3, p, (.2, .26, .05), (0, ry, 0)); bx(k, HAU3, (x, y + .26, z), (.13, .05, .05), (0, ry, 0))
def n29_temple_0(k):                                                    # Dorfkirche: Feuerstein und Reet, gedrungener Westturm mit Schindelspitze, Eibe, Friedhofspforte
    bod(k, 4.45, 4.45, RASEN); pfl(k, (0, 0, 1.2), .5, 1.6, PFL1, PFL2, .34)
    with k.at((.35, 0, -.75)): bruch(k, (0, 0, 0), 2.3, 1.05, 1.35, 0, HAU3, 30); [bx(k, HAU, (x * 1.15, i * .26, z * .675), (.1 if i % 2 else .17, .17, .17 if i % 2 else .1)) for x in (1,) for z in (1, -1) for i in range(4)]; [masswerk(k, (x, .28, .69), .3, .6, 0, 2) for x in (-.05, .75)]; masswerk(k, (1.165, .3, 0), .5, .85, PI / 2, 3); gab(k, (0, 1.05, 0), 2.3, 1.35, .95, HAU3); reetdach(k, (0, 1.05, 0), 2.3, 1.35, .98, .18, 0, .1)
    with k.at((-1.1, 0, -.6)): bruch(k, (0, 0, 0), 1.1, 2.0, 1.1, 0, HAU3, 34); [bx(k, HAU, (x * .55, i * .3, z * .55), (.1 if i % 2 else .18, .2, .18 if i % 2 else .1)) for x in (1, -1) for z in (1, -1) for i in range(7)]; tor29(k, (0, .02, .56), .42, .62); [masswerk(k, (math.sin(a) * .56, 1.4, math.cos(a) * .56), .3, .42, a, 2) for a in (0, -PI / 2, PI / 2)]; rose(k, (0, 1.05, .565), .13, 0, True, KREIDE); zinnen(k, 1.1, 1.1, 1.98, HAU3, .3); cf(k, (0x8a7458, 0x7a664c, 0x9c8668, .3, .03, .06), (0, 2.1, 0), .47, 1.25, 8, 5, lambda i, j: j == 0, PI / 8, None); kreuz(k, (0, 3.33, 0), 1.0)
    with k.at((0, 0, 1.75)): [bx(k, EI2, (e * .34, 0, z), (.07, .72, .07)) for e in (1, -1) for z in (-.2, .2)]; gab(k, (0, .72, 0), .5, .7, .38, KALK, PI / 2); reetdach(k, (0, .72, 0), .45, .7, .4, .1, PI / 2, .07)
    [bruch(k, (e * 1.25, 0, 1.8), 1.65, .26, .2, 0, HAU3, 7) for e in (1, -1)]; [grab29(k, (x, 0, z), r) for x, z, r in ((.9, .45, .1), (1.3, .65, -.1), (1.65, .4, .05), (1.1, 1.05, 0), (-1.5, .75, .1))]; k.rod(BARK, (1.75, 0, 1.2), (1.75, .4, 1.2), .08, 5); k.blob(0x2f5a34, (1.75, .75, 1.2), (.34, .5, .34), 1, .1); lt29(k, (-.35, 0, .9), .5, EI2); standarte(k, (-2.0, 0, .55), 1.85); k.mark('spots', (.1, 0, 1.25), PI)
def n29_temple_1(k):                                                    # Kathedrale im senkrechten Stil: Doppelturm, riesiges Westfenster, Strebepfeiler mit Fialen, Bleidach
    bod(k, 4.45, 4.45, mix(RASEN, KIES, .4)); pfl(k, (0, 0, 1.35), 1.7, 1.4, PFL1, PFL2, .4)
    with k.at((0, 0, -.65)):
        bx(k, HAU3, (0, 0, 0), (1.75, .14, 2.75)); bx(k, HAU2, (0, .14, 0), (1.6, 1.7, 2.65)); rf(k, BS, (0, 1.84, -.1), 2.4, 1.5, .5, .0, PI / 2, 3, .22, None, HAU3, .0); zinnen(k, 1.6, 2.65, 1.82, HAU2, .24, .1, .08, seiten=(1, 3)); [bx(k, HAU2, (e * 1.15, 0, -.1), (.75, .95, 2.35)) for e in (1, -1)]; [k.add([(e * 1.54, .95, 1.09), (e * 1.54, .95, -1.29), (e * .8, 1.2, -1.29), (e * .8, 1.2, 1.09)], [(0, 1, 2, 3) if e > 0 else (3, 2, 1, 0)], BLEI, jit=0) for e in (1, -1)]
        for e in (1, -1):
            for z in (-1.1, -.45, .2, .85): bx(k, HAU, (e * 1.58, 0, z), (.18, 1.0, .14)); fiale(k, (e * 1.58, 1.0, z), .42, .055); k.beam(HAU, (e * 1.58, 1.02, z), (e * .82, 1.55, z), .07, .09, 0)
            [masswerk(k, (e * 1.526, .25, z), .36, .6, e * PI / 2, 2) for z in (-.78, -.12, .52)]; [masswerk(k, (e * .802, 1.22, z), .36, .5, e * PI / 2, 2) for z in (-.78, -.12, .52)]
        masswerk(k, (0, .55, -1.33), .9, 1.15, PI, 4); masswerk(k, (0, .95, 1.335), .92, 1.25, 0, 5); tor29(k, (0, .02, 1.36), .5, .74, 0, HAU, T, True); bx(k, HAU2, (0, 1.84, 1.24), (.9, .42, .16)); bx(k, HAU, (0, 2.26, 1.24), (.95, .05, .2)); [fiale(k, (x, 2.3, 1.24), .3, .045) for x in (-.3, 0, .3)]
        for e in (1, -1):
            with k.at((e * .98, 0, 1.1)):
                bx(k, HAU3, (0, 0, 0), (.95, .16, .95)); bx(k, HAU2, (0, .16, 0), (.82, 2.65, .82)); [bx(k, HAU, (x * .41, 0, z * .41), (.16, 2.75, .16)) for x in (1, -1) for z in (1, -1)]; [bx(k, HAU, (0, y, 0), (.9, .05, .9)) for y in (.95, 1.85, 2.76)]; [masswerk(k, (math.sin(a) * .41, 1.98, math.cos(a) * .41), .42, .7, a, 2) for a in (0, PI / 2, -PI / 2)]; masswerk(k, (0, 1.08, .41), .34, .65, 0, 2); behang29(k, (0, .88, .42), .3, .6); zinnen(k, .84, .84, 2.8, HAU2, .24, .12, .08); [fiale(k, (x * .4, 2.8, z * .4), .75, .075) for x in (1, -1) for z in (1, -1)]
    [grab29(k, (x, 0, z), r) for x, z, r in ((1.75, 1.35, .1), (1.45, 1.65, -.1))]; buchs(k, (-1.0, 0, 1.35), 1.0, 0); buchs(k, (1.0, 0, 1.35), 1.0, 0); knotengarten(k, (-1.65, 0, 1.65), .95, .7); lt29(k, (.3, 0, 1.2), .4, EI2); lt29(k, (-.2, 0, 1.65), 2.8, 0x7a3f5a, 1, 1); [standarte(k, (x, 0, 1.05), 2.0) for x in (-2.08, 2.08)]; k.mark('spots', (0, 0, 1.95), PI)
def n29_siege_0(k):                                                     # Stückgießerei: runder Backsteinofen, offene Gießhalle, Bronzerohre, Feldschlange, Blide
    bod(k, 4.45, 4.45, KIES); pfl(k, (0, 0, .2), 3.2, 1.6, PFL1, PFL2, .44)
    with k.at((-.8, 0, -1.3)): [bx(k, EI2, (x, 0, z), (.1, 1.1, .1)) for x in (-1.1, -.37, .37, 1.1) for z in (-.5, .5)]; bx(k, KALK, (0, 0, -.5), (2.25, 1.1, .07)); [k.beam(EI3, (x, .8, .5), (x + e * .22, 1.08, .5), .05, .05, 0) for x in (-.37, .37) for e in (1, -1)]; k.at((0, 0, -.46)).__enter__(); fach(k, 2.2, 1.1, 'kreuz', 4); k.st.pop(); gab(k, (0, 1.1, 0), 2.2, 1.1, .68, KALK); rf(k, ZT, (0, 1.1, 0), 2.2, 1.1, .7, .16, 0, 4, .28, TRAUF, EI, .12); [(k.at((e * 1.1, 1.1, 0), e * PI / 2).__enter__(), giebelfeld(k, 1.1, .68, 'eng'), k.st.pop()) for e in (1, -1)]
    with k.at((1.2, 0, -1.2)): lat(k, [(.62, 0), (.62, .12), (.56, .14), (.56, .85), (.6, .88), (.6, .96), (.34, 1.35), (.2, 1.6), (.2, 2.45), (.27, 2.52), (.27, 2.62), (.16, 2.62), (.15, 2.55)], [HAU3, HAU3, BK, HAU, HAU, BK2, BK, BK2, BK, HAU, BK2, BKD], 10, ph=PI / 10, cap=HZD); qd(k, HAU, (0, .08, .545), (.46, .5)); qd(k, 0x2b1f16, (0, .12, .55), (.36, .38)); qd(k, 0xff9a3c, (0, .14, .555), (.26, .26), 'g'); k.mark('smoke', (0, 2.8, 0)); k.mark('fire', (0, .2, .56))
    k.rod(BRONZE, (-1.55, .34, -1.2), (-.4, .34, -1.2), .12, 9, .75); [bx(k, EI3, (x, 0, -1.2), (.14, .24, .4)) for x in (-1.3, -.6)]; kanone22(k, (1.0, 0, .35), -.35, 1.3); onager(k, (-1.15, 0, .75), .25, .95); [k.ball(IRON, (1.7 + (i % 3) * .13 - (.13 if i > 2 else 0), .07 + (i // 3) * .1, 1.15), .065, 0) for i in range(5)]; lt29(k, (.35, 0, -.35), .8, T); lt29(k, (.2, 0, .95), -.8, 0x5a7a4a); brt(k, (1.55, 0, 1.65), 3, .4, .9, .1); [standarte(k, (x, 0, -.3), 2.0) for x in (-2.05, 2.05)]; k.mark('spots', (.1, 0, 1.5), PI)
# ====================================================================== kleine Bauten
def n29_tower_0(k):                                                     # Wachtturm: Backsteinsockel, vorkragende Fachwerkstube, Ziegelhelm, Feuerkorb
    bod(k, 2.85, 2.85, RASEN)
    with k.at((0, 0, -.1)): ziegel(k, (0, 0, 0), 1.15, 1.15, 1.15, 0, (0, 1, 3)); bx(k, EI2, (0, 1.12, 0), (1.4, .09, 1.4)); [k.beam(EI3, (math.sin(a) * .58 + math.cos(a) * u, .88, math.cos(a) * .58 - math.sin(a) * u), (math.sin(a) * .7 + math.cos(a) * u, 1.12, math.cos(a) * .7 - math.sin(a) * u), .06, .06, 0) for a in (0, PI / 2, -PI / 2) for u in (-.4, .4)]; k.at((0, 1.2, 0)).__enter__(); geschoss(k, 1.36, .72, 1.36, 'sparren', 'sparren', [(0, .42, 3)], (0,), hint='sparren'); k.st.pop(); wf(k, ZT, (0, 1.92, 0), 1.36, 1.36, .95, .16, 0, 5, .24, lambda u, j, i: j == 0, EI); k.rod(GOLD, (0, 2.8, 0), (0, 3.25, 0), .014, 4); two(k, [(0, 3.23, 0), (.26, 3.16, 0), (0, 3.05, 0)], [(0, 1, 2)], T, 't'); tor29(k, (0, .02, .59), .34, .54)
    k.rod(IRON, (-1.0, 0, .75), (-1.0, .8, .75), .03, 5); lat(k, [(.06, .78), (.15, .98)], IRON, 7, (-1.0, 0, .75), cap=EMBER); k.mark('fire', (-1.0, 1.0, .75)); standarte(k, (1.15, 0, .55), 1.75, .75, .36, PI); rosenbusch(k, (.75, 0, .8), .75); lt29(k, (.35, 0, .85), .3, T); k.mark('spots', (0, 0, 1.25), PI)
def n29_tower_1(k):                                                     # Bergfried aus Backstein: vier achteckige Ecktürme mit Bleihauben, wie die alte Königsfeste
    bod(k, 2.85, 2.85, mix(RASEN, KIES, .5))
    with k.at((0, 0, -.15)): ziegel(k, (0, 0, 0), 1.5, 2.55, 1.5, 0, (0, 1, 3)); [bx(k, HAU, (0, y, 0), (1.56, .05, 1.56)) for y in (1.0, 1.8)]; zinnen(k, 1.5, 1.5, 2.53, sp=.28); [achteck(k, (x * .74, 0, z * .74), .23, 2.95, 'haube', BK, 3, z > 0, True, .7) for x in (1, -1) for z in (1, -1)]; tor29(k, (0, .02, .77), .42, .62); [fen(k, (math.sin(a) * .752, y, math.cos(a) * .752), .32, .4, a, 2, HAU, True, True, True) for a in (0, PI / 2, -PI / 2) for y in (1.2, 1.98)]; rose(k, (0, .88, .76), .1, 0, False, KREIDE)
    [standarte(k, (x, 0, .95), 1.7, .65, .34, r) for x, r in ((-1.2, .001), (1.2, PI))]; lt29(k, (.4, 0, 1.05), .3, T); k.mark('spots', (0, 0, 1.25), PI)
def n29_arms_0(k):                                                      # Plattnerei: Backsteinesse, Amboss, Harnische, Hippen
    bod(k, 2.85, 2.85, KIES); haus29(k, (-.4, 0, -.65), 1.35, 1.0, (.95,), .72, 0, 'ziegel', ('raute',), .0, tx=-.3, nf=2, giebel='raute', gr=.1, tw_=.36)
    with k.at((.8, 0, -.55)): ziegel(k, (0, 0, 0), .72, .55, .65, 0, (), False, .08); bx(k, BK, (0, .55, -.1), (.46, .9, .4)); bx(k, HAU2, (0, 1.45, -.1), (.54, .06, .48)); gedreht(k, (0, 1.5, -.1), .11, .75, 0); qd(k, 0xff9a3c, (0, .3, .332), (.32, .18), 'g'); k.mark('smoke', (0, 2.4, -.1)); k.mark('fire', (0, .5, .15))
    anvil(k, (.6, 0, .25)); hippen(k, (-.95, 0, .55), .4, 5, .65, 1.15); lt29(k, (.95, 0, .35), -1.9, T); [(k.rod(EI3, (x, 0, .85), (x, .35, .85), .03, 5), lat(k, [(.09, .3), (.12, .45), (.07, .56)], STEEL, 7, (x, 0, .85)), lat(k, [(.08, .58), (.08, .66), (0, .73)], STEEL, 7, (x, 0, .85))) for x in (.5, .85)]; standarte(k, (-1.22, 0, -.05), 1.6, .7, .34); fass(k, (1.2, 0, .1), .75); k.mark('spots', (-.1, 0, 1.2), PI)
def n29_know_0(k):                                                      # Kolleg: Backsteinhof mit Haubentürmchen, großem Erker, Globus und Büchern
    bod(k, 2.85, 2.85, mix(RASEN, PFL1, .5)); pfl(k, (0, 0, .85), 2.2, .7, PFL1, PFL2, .36)
    with k.at((-.05, 0, -.5)):
        ziegel(k, (0, 0, 0), 1.75, 1.7, 1.15, 0, (0, 1, 3)); masswerk(k, (.38, .55, .578), .6, .95, 0, 4); tor29(k, (-.4, .02, .59), .38, .6); fen(k, (-.4, 1.1, .578), .3, .32, 0, 2, HAU, True, True, True); gab(k, (0, 1.7, 0), 1.7, 1.05, .62, BK); rf(k, ZT, (0, 1.68, 0), 1.55, 1.05, .64, .0, 0, 4, .26, None, None, .0); zinnen(k, 1.75, 1.15, 1.68, seiten=(0, 1, 2, 3)); dachreiter29(k, (0, 2.32, 0), .8); [achteck(k, (e * .88, 0, .55), .19, 2.2, 'haube', BK, 3, True) for e in (1, -1)]; [fen(k, (e * .877, y, -.1), .26, .32, e * PI / 2, 2, HAU, True, True, True) for e in (1, -1) for y in (.36, 1.1)]
    lat(k, [(.12, 0), (.06, .1), (.05, .4)], HAU, 7, (.95, 0, .7)); k.ball(0x2b5a7a, (.95, .56, .7), .15, 1); k.tube(GOLD, [(.95 + math.cos(a) * .2, .56 + math.sin(a) * .1, .7 + math.sin(a) * .17) for a in [i / 9 * TAU for i in range(10)]], .014, 3); bx(k, EI3, (-.95, .26, .72), (.5, .04, .3)); [bx(k, EI2, (-.95 + x, 0, .72), (.05, .26, .26)) for x in (-.18, .18)]; [book(k, (-1.05 + i * .2, .3, .72), .8, .2 * i, .1, c) for i, c in enumerate((0x8a3226, 0x3f5f92))]; lt29(k, (.4, 0, .8), 1.2, EI2); lt29(k, (-.45, 0, .85), .6, T); standarte(k, (1.24, 0, .1), 1.7, .7, .34, PI); k.mark('spots', (0, 0, 1.25), PI)
def n29_castle_0(k):                                                    # Burg: Backsteinring mit Ecktürmen, Torhaus mit Haubentürmen, Bergfried, Fachwerkpalas
    bod(k, 6.0, 6.0, KIES); pfl(k, (0, 0, .6), 2.4, 3.6, PFL1, PFL2, .46)
    def ring(a, b, h=1.1, m=True):
        L = math.dist(a, b); r = math.atan2(-(b[1] - a[1]), b[0] - a[0])
        with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), r): bx(k, HAU3, (0, 0, 0), (L, .2, .52)); bx(k, BK, (0, .2, 0), (L, h - .2, .4)); bx(k, HAU, (0, h - .02, 0), (L, .05, .5)); [(k.at((0, 0, 0), a_).__enter__(), k.at((0, 0, .2)).__enter__(), netz(k, L - .1, h - .32, .36, BKD, .25), k.st.pop(), k.st.pop()) for a_ in ((0, PI) if m else (0,))]; zinnen(k, L, .46, h + .02, sp=.32, seiten=(0,))
    ring((-2.5, 2.35), (-.8, 2.35)); ring((.8, 2.35), (2.5, 2.35)); ring((-2.45, -2.4), (-2.45, 2.3), m=False); ring((2.45, 2.3), (2.45, -2.4), m=False); ring((2.4, -2.45), (-2.4, -2.45), m=False)
    [achteck(k, (x * 2.45, 0, z * 2.4), .46, 1.75, 'haube' if z > 0 else 'zinne', BK, 2, True, True, .95) for x in (1, -1) for z in (1, -1)]
    with k.at((0, 0, 2.2)): ziegel(k, (0, 0, 0), 1.5, 1.95, .95, 0, (0,)); zinnen(k, 1.5, .95, 1.93); tor29(k, (0, .02, .48), .74, .92, 0, HAU, HZD); [k.rod(IRON, (x, .02, .56), (x, .82, .56), .018, 4) for x in (-.24, -.08, .08, .24)]; [k.rod(IRON, (-.36, y, .565), (.36, y, .565), .016, 4) for y in (.3, .58)]; rose(k, (0, 1.4, .485), .2, 0, True, KREIDE); [achteck(k, (e * .85, 0, .3), .3, 2.35, 'haube', BK, 3, True) for e in (1, -1)]
    with k.at((-.95, 0, -1.2)): ziegel(k, (0, 0, 0), 1.65, 3.3, 1.65, 0, (0, 1, 3)); [bx(k, HAU, (0, y, 0), (1.71, .06, 1.71)) for y in (1.25, 2.3)]; zinnen(k, 1.65, 1.65, 3.28, sp=.3); [achteck(k, (x * .82, 0, z * .82), .25, 3.7, 'haube', BK, 3, False, z > 0, .8) for x in (1, -1) for z in (1, -1)]; [fen(k, (x, y, .827), .28, .42, 0, 2, HAU, True, True, True) for x in (-.32, .32) for y in (1.45,)]; behang29(k, (0, 3.12, .83), .5, 1.0); tor29(k, (0, .02, .84), .44, .66)
    haus29(k, (1.35, 0, -1.2), 1.35, 1.6, (.95, .78), .98, 0, 'ziegel', ('raute',), .1, tx=-.32, nf=2, gfen=True); erker29(k, (1.35, 1.05, -.3), .6, .6, .17, 0, False, None, None, 2); schorn(k, (.62, 1.85, -1.75), 1.75, 3, None, 0, .75, .085); brunnen29(k, (1.55, 0, .75), .85); hippen(k, (-1.75, 0, .55), .4, 5, .8); bogengestell(k, (-1.6, 0, 1.25), .2, 4, .75); kanone22(k, (1.6, 0, 1.45), .3, .85); lt29(k, (.2, 0, .5), .4, T); lt29(k, (-.35, 0, 1.1), 0, T); [standarte(k, (x, 0, 2.95), 1.75, .75, .36, r) for x, r in ((-1.35, PI), (1.35, .001))]; k.mark('spots', (0, 0, .8), PI)
def n29_store_0(k):                                                     # Zehntscheune: langes Reetdach auf Fachwerk, Einfahrt, Wollballen, Karren
    bod(k, 4.4, 2.9, RASEN); kate(k, (-.45, 0, -.5), 2.9, 1.25, 1.05, 1.0, 0, 'holz', 'eng', 9, 0, (), .2, .16, tuer=False, sf=0)
    with k.at((-.45, 0, .14)): bx(k, KALK, (0, 0, .1), (.95, 1.35, .3)); tor29(k, (0, .02, .27), .66, .98, 0, EI2, T, True); gab(k, (0, 1.35, 0), .5, .95, .5, KALK, PI / 2); k.at((0, 1.35, .25)).__enter__(); giebelfeld(k, .95, .48, 'eng'); k.st.pop(); reetdach(k, (0, 1.35, -.1), .75, .95, .52, .12, PI / 2, .08, True, ())
    karre(k, (1.45, 0, .75), .15, (0xe2b356, 0xd09a3c), s=1.1); [ballen(k, (x, y, z), .95, 0xf1ead9) for x, y, z in ((1.5, 0, -.55), (1.85, 0, -.5), (1.65, .25, -.55), (1.7, 0, -.15))]; [sck(k, p, 1.15) for p in ((-1.35, 0, .55), (-1.6, 0, .45), (.4, 0, .6))]; lt29(k, (.15, 0, .85), .5, T); standarte(k, (-2.0, 0, .45), 1.7, .75, .36); k.mark('spots', (.3, 0, 1.1), PI)
def n29_wood_0(k):                                                      # Sägegrube im Eichenwald: Reetdach, Stamm auf Böcken, Krummhölzer für den Schiffbau
    bod(k, 4.4, 2.9, RASEN)
    with k.at((-.75, 0, -.55)): [bx(k, EI2, (x, 0, z), (.1, 1.0, .1)) for x in (-.95, .95) for z in (-.45, .45)]; [k.beam(EI3, (e * .95, .72, .45), (e * .7, .98, .45), .05, .05, 0) for e in (1, -1)]; gab(k, (0, 1.0, 0), 1.95, .95, .66, KALK); reetdach(k, (0, 1.0, 0), 1.95, .95, .7, .2, 0, .16); bx(k, HZD, (0, .0, .1), (1.5, .03, .5)); lg(k, (0, .62, .1), 1.7, .14, 0, EI4); [k.beam(EI2, (x, 0, .1 + e * .22), (x, .5, .1 + e * .05), .06, .06, 0) for x in (-.6, .6) for e in (1, -1)]; bx(k, STEEL, (.1, .25, .1), (.02, .85, .1)); lt29(k, (.1, .76, .12), PI / 2, T)
    bigoak(k, (1.85, 0, -.95), .95); stp(k, (1.05, 0, -.2), 3, 3, 1.2, .12, 0, BARK, EI4); brt(k, (.6, 0, .85), 4, .5, 1.1, PI / 2); [k.tube(EI4, [(1.5 + i * .2, .06, .95), (1.55 + i * .2, .12, .65), (1.75 + i * .2, .3, .45)], .055, 5) for i in range(2)]; axe(k, (-1.35, 0, .8), 0, .3, .55); standarte(k, (-2.0, 0, .3), 1.7, .75, .36); lt29(k, (-.35, 0, .8), 1.2, 0x5a7a4a); k.mark('spots', (0, 0, 1.05), PI)
def n29_stone_0(k):                                                     # Ziegelei: Meiler mit Rauch, Lehmgrube, gestapelte Ziegel, Trockenschuppen
    bod(k, 4.4, 2.9, mix(RASEN, LEHM, .45))
    with k.at((-1.05, 0, -.55)): bx(k, BK2, (0, 0, 0), (1.5, .2, 1.15)); k.add([(x * .72, .2, z * .55) for x, z in ((-1, 1), (1, 1), (1, -1), (-1, -1))] + [(x * .5, 1.25, z * .36) for x, z in ((-1, 1), (1, 1), (1, -1), (-1, -1))], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)], BK, jit=.05); [bx(k, BK2 if y != .72 else BKD, (0, y, 0), (1.47 - .42 * (y - .2), .06, 1.13 - .36 * (y - .2)), ohne=()) for y in (.46, .72, .98)]; [bx(k, BK3, (x, 1.25, z), (.24, .1, .2)) for x in (-.3, 0, .3) for z in (-.18, .18)]; [(qd(k, HAU2, (x, .1, .585), (.3, .36)), qd(k, 0x2b1f16, (x, .12, .59), (.22, .28)), qd(k, 0xff9a3c, (x, .13, .595), (.15, .16), 'g')) for x in (-.4, .15)]; k.mark('smoke', (0, 1.45, 0)); k.mark('fire', (-.4, .2, .6))
    with k.at((.75, 0, -.85)): [bx(k, EI2, (x, 0, z), (.07, .75, .07)) for x in (-.6, .6) for z in (-.3, .3)]; gab(k, (0, .75, 0), 1.25, .65, .4, KALK); rf(k, ZT, (0, .75, 0), 1.25, .65, .42, .14, 0, 3, .26, TRAUF, EI, .1); [bx(k, (LEHM, BK3)[(i + j) % 2], (-.42 + i * .28, .02 + j * .15, 0), (.22, .11, .36)) for i in range(4) for j in range(3)]
    k.rock(0xb98a5a, (1.75, .02, .1), (.5, .3, .42), 13); k.rock(0xa87a4c, (1.5, 0, .5), (.28, .16, .24), 11); [bx(k, mix(BK, BK3, k.R()), (.1 + (i % 3) * .24, (i // 3) * .13, .55), (.21, .11, .3)) for i in range(8)]; karre(k, (-.65, 0, .65), .3, (BK, BK3)); [bx(k, HAU, (x, 0, .95), (.3, .2, .24)) for x in (1.1, 1.45)]; lt29(k, (.95, 0, .25), .8, T); lt29(k, (-.15, 0, .15), -1.2, 0x5a7a4a); standarte(k, (2.0, 0, -.45), 1.7, .75, .36); k.mark('spots', (.4, 0, 1.15), PI)
def boot29(k, p, ry=0, s=1., segel=True):
    """Kleine Pinasse: gerundeter Rumpf mit Farbstreifen, Sprietsegel mit Rose"""
    with k.at(p, ry, s):
        U = [(-.74, .17, .2), (-.45, .25, .13), (0, .28, .11), (.42, .21, .15), (.8, .02, .28)]; n = 3; V = []
        for z, w, y in U: V += [(-w, y, z), (w, y, z), (-w * .86, y - .13, z * .97), (w * .86, y - .13, z * .97), (0, -.14 + max(0, z - .35) * .5, z * .9)]
        k.add(V, [f for i in range(4) for a in (i * 5,) for f in ((a + 2, a + 7, a + 5, a), (a + 1, a + 6, a + 8, a + 3))], T, 't', jit=.02); k.add(V, [f for i in range(4) for a in (i * 5,) for f in ((a + 4, a + 9, a + 7, a + 2), (a + 3, a + 8, a + 9, a + 4))] + [(0, 1, 3, 4, 2)], EI3, jit=.05); k.add([(x * .93, y - .06, z * .96) for z, w, y in U for x in (-w, w)], [(i * 2, i * 2 + 1, i * 2 + 3, i * 2 + 2)[::-1] for i in range(4)], EI4, jit=.03); [k.tube(KREIDE, [(e * w, y + .01, z) for z, w, y in U], .02, 4) for e in (1, -1)]; [bx(k, EI2, (0, .07, z), (.44, .03, .1)) for z in (-.4, .3)]
        if segel: k.rod(EI3, (0, .05, .15), (0, 1.15, .15), .022, 5); q = [(0, 1.1, .13), (0, .3, .13), (.4, .32, -.36), (.34, 1.22, -.3)]; two(k, q, [(0, 1, 2, 3)], KREIDE); k.rod(EI3, (.0, .35, .13), (.35, 1.24, -.31), .012, 4); [rose(k, (.17 + e * .022, .72, -.09 + e * .02), .13, a, False) for e, a in ((1, .85), (-1, .85 + PI))]
def n29_harbor_0(k):                                                    # Hafen: Kontore im Fachwerk, Backstein-Zollturm, Kran, zwei Stege, Pinassen
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, KIES)
    see(k); bx(k, HAU3, (0, -.45, -.25), (4.35, .65, 1.05)); pfl(k, (0, 0, -.25), 4.25, 1.0, PFL1, PFL2, .4, .205); [steg(k, x, .7, .25, 2.7, (EI4, 0xa58258), EI3) for x in (-1.45, .45)]; stu(k, (1.5, -.45, .55), .5, 5, .1, .13, HAU2)
    haus29(k, (-1.4, 0, -1.7), 1.0, 1.3, (.8, .7), .8, 0, 'ziegel', ('raute',), .08, tx=0, nf=1, fb=.4, gfen=True, gr=.08); haus29(k, (-.22, 0, -1.75), 1.0, 1.2, (.85, .75), .82, 0, 'holz', ('sparren',), .08, tx=0, nf=1, fb=.4, gfen=True, gr=.08, giebel='eng')
    with k.at((1.35, 0, -1.7)): ziegel(k, (0, 0, 0), 1.1, 2.0, 1.1, 0, (0, 1)); zinnen(k, 1.1, 1.1, 1.98, sp=.28); [achteck(k, (e * .52, 0, .52), .19, 2.35, 'haube', BK, 2, True) for e in (1, -1)]; tor29(k, (0, .02, .565), .4, .6); uhr29(k, (0, 1.42, .555), .2); schorn(k, (.2, 2.0, -.3), 1.1, 2, None, 0, .4, .078)
    k.beam(EI2, (-1.0, .2, -.25), (-1.0, 1.75, -.25), .13, .13, 0); k.beam(EI3, (-1.05, 1.35, -.45), (-.95, 2.0, .75), .1, .1, 0); k.beam(EI3, (-1.0, .9, -.22), (-.98, 1.6, .15), .07, .07, 0); k.rod(ROPE, (-.95, 1.98, .72), (-.95, 1.0, .72), .014, 4); bx(k, EI4, (-.95, .72, .72), (.28, .28, .26))
    boot29(k, (-.5, -.3, 1.5), .05, 1.15); boot29(k, (1.5, -.3, 1.95), -.06, .95); net(k, (-1.85, .2, -.45), .5, .5, .2, 0xc9b07a, T); [fass(k, (x, .2, z), .85) for x, z in ((-.45, -.5), (-.25, -.35))]; [ballen(k, (1.8, .2, z), .8, 0xf1ead9) for z in (-.45, -.1)]; anker29(k, (.9, .2, -.45), .3, .7); lt29(k, (.3, .2, -.1), 0, T); lt29(k, (-1.5, .2, .0), .5, 0x5a7a4a); [standarte(k, (x, .2, .12), 1.6, .8, .38, r) for x, r in ((-2.02, .001), (2.02, PI))]; k.mark('spots', (.1, .2, .1), PI)
# ====================================================================== Mauern und Tor
def n29_walls_c(k):                                                     # Pfosten: achteckiges Backsteintürmchen mit Bleihaube
    k.ao = .6; k.aos = .5; achteck(k, (0, 0, 0), .33, 1.12, 'haube', BK, 1, True, False, .6)
def n29_walls_a(k):                                                     # Mauerstück: Backstein mit Rautennetz auf Hausteinsockel, Zinnen mit hellen Deckplatten
    k.ao = .6; k.aos = .35; bx(k, HAU3, (.375, 0, 0), (.75, .16, .5)); bx(k, BK, (.375, .16, 0), (.75, .58, .36)); bx(k, HAU, (.375, .74, 0), (.75, .05, .46)); [bx(k, BK, (.375, .79, e * .17), (.75, .08, .08)) for e in (1, -1)]; [(bx(k, BK, (x, .87, e * .17), (.2, .15, .08)), bx(k, HAU, (x, 1.02, e * .17), (.235, .03, .12))) for x in (.1875, .5625) for e in (1, -1)]
    for e in (0, PI):
        with k.at((.375, 0, 0), e), k.at((0, 0, .18)): netz(k, .75, .5, .375, BKD, .2)
def n29_gates(k):                                                       # Tor: Backsteintorhaus mit vier achteckigen Haubentürmen, Tudorbogen, Rose und Uhr
    bod(k, 4.4, 1.5, KIES, 18); k.ao = .9; k.aos = .5
    for s in (1, -1):
        bx(k, HAU3, (s * 1.8, 0, 0), (.95, .16, .5)); bx(k, BK, (s * 1.8, .16, 0), (.95, .58, .36)); bx(k, HAU, (s * 1.8, .74, 0), (.95, .05, .46)); zinnen(k, .95, .4, .79, sp=.32, h=.15, t=.08, p=(s * 1.8, 0), seiten=(0, 2), brust=.08); [(k.at((s * 1.8, 0, 0), a).__enter__(), k.at((0, 0, .18)).__enter__(), netz(k, .9, .5, .375, BKD, .2), k.st.pop(), k.st.pop()) for a in (0, PI)]
        bx(k, HAU3, (s * 1.05, 0, 0), (.5, .14, 1.06)); bx(k, BK, (s * 1.05, .14, 0), (.46, 1.24, 1.0)); [achteck(k, (s * 1.14, 0, e * .5), .25, 2.75, 'haube', BK, 4, True, e > 0, .75) for e in (1, -1)]
    bx(k, BK, (0, 1.36, 0), (2.2, 1.05, 1.0)); bx(k, HAU, (0, 2.4, 0), (2.26, .06, 1.06)); zinnen(k, 2.1, 1.0, 2.44, sp=.3)
    for e in (0, PI):
        with k.at((0, 0, 0), e), k.at((0, 0, .5)):
            X = [(-.83, .92), (-.83, 1.05), (-.5, 1.28), (0, 1.38), (.5, 1.28), (.83, 1.05), (.83, .92)]; [k.beam(HAU, (a[0], a[1], .0), (b[0], b[1], .0), .1, .12, 0) for a, b in zip(X[1:], X[2:-1])]; [k.add([(e_ * .83, 1.0, -.02), (e_ * .83, 1.37, -.02), (0, 1.37, -.02), (e_ * .5, 1.27, -.02)], [(0, 1, 2, 3) if e_ < 0 else (3, 2, 1, 0)], BK2, jit=0) for e_ in (1, -1)]; [bx(k, HAU, (e_ * .84, 0, .0), (.09, 1.05, .12)) for e_ in (1, -1)]
            rose(k, (0, 1.88, .01), .24, 0, True, KREIDE); [fen(k, (x, 1.68, .002), .26, .4, 0, 2, HAU, True, True, True) for x in (-.52, .52)]
    with k.part('door', (0, 0, 0)): [bx(k, T if i in (1, 6) else mix(EI3, EI4, k.R()), (-.66 + i * .19, .04, 0), (.18, 1.18, .07)) for i in range(8)]; [bx(k, IRON, (0, y, 0), (1.52, .05, .1)) for y in (.2, .6, 1.02)]
# ====================================================================== Verzeichnis
_G = dict(globals())
def hell(f):                                                             # weicherer Umgebungsschatten, damit der Kalkputz zwischen den Balken hell bleibt
    def g(k): k.ao = .75; k.aos = .5; f(k)
    return g
ALL = {n: hell(_G[n]) for n in _G if callable(_G[n]) and re.match(r'(hall_\d_29|fhome_29_\d(_[bc])?|uniq_29|n29_\w+)$', n)}
