"""Zusatzteile für die Völker des Orients und Afrikas (Osmanen 12, Mali 19, Abbasiden 36, Moguln 37, Äthiopier 55, Seldschuken 64). Setzt auf stilbaukit.py und stilextra_antike.py auf, ändert dort nichts.
Zeichen (k, r) für wappen und banner: z_mond z_achtstern z_sonne z_scheibe z_kreuz (z_adler2 z_loewe aus stilextra_antike)
Bauteile: alem minarett trommelkuppel kuppelhalle erker gesims_ quaderbau brunnenhaus geschuetz · wendelturm windfang · iwan grabturm sternflaeche · chhatri vordach bangla langbecken · torbalken lehmzinne lehmturm_ speicherkrug · tukul stele kreuzkirche schirm · kamel_ kissen buch astrolab
Höfe (Haus als Funktion, der Rest gemeinsam): holzhof steinhof lagerhof werkhof hafenhof"""
import sys, os, contextlib; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilextra_antike import *
from stilextra_antike import _f, _teile
BLEI, BLEI2, TUERKIS, TUERKIS2, KOBALT, NACHT, WASS = 0x8b95a3, 0x76808e, 0x35a9a4, 0x2a8a8c, 0x2d5fa8, 0x2c2018, 0x3f9dbb; BRONZE, BRONZE2 = 0xc08a3c, 0x9a6a2a
@contextlib.contextmanager
def an(k, x, y, z, a=0.):
    """Kurzform für with k.at((x, y, z), a)"""
    with k.at((x, y, z), a): yield
# ====================================================================== Zeichen
def _ring(q, n=10, x=0., y=0., ph=0.): return [(x + math.sin(ph + i / n * TAU) * q, y + math.cos(ph + i / n * TAU) * q) for i in range(n)]
def z_mond(k, r, c=WEISS):
    """Offener Mond mit Stern"""
    n = 10; A = [(.763 + (TAU - 1.526) * i / n) for i in range(n + 1)]; B = [(1.043 + (TAU - 2.086) * i / n) for i in range(n + 1)]; q = r * .86; X = -r * .12; O = [(X + math.cos(a) * q, math.sin(a) * q) for a in A]; I = [(X + .32 * q + math.cos(b) * .8 * q, math.sin(b) * .8 * q) for b in B]
    for i in range(n): _f(k, [O[i], O[i + 1], I[i + 1], I[i]] if 0 < i < n - 1 else [O[i], O[i + 1], I[i + 1]] if i == 0 else [O[i], O[i + 1], I[i]], c)
    S = [(a + r * .5, b) for a, b in stern(r * .36, 5)]; [_f(k, [(r * .5, 0), S[i], S[(i + 1) % len(S)]], c) for i in range(len(S))]
def z_achtstern(k, r, c=GOLD, c2=None):
    for a in (0, PI / 4): _f(k, _ring(r * .95, 4, ph=a), c, .045 + a * .004)
    _f(k, _ring(r * .38, 8), c2 or WEISS, .054)
def z_sonne(k, r, c=GOLD):
    n = 12
    for i in range(n): a = i / n * TAU; q = r * (1 if i % 2 else .8); _f(k, [(math.sin(a - .17) * r * .5, math.cos(a - .17) * r * .5), (math.sin(a) * q, math.cos(a) * q), (math.sin(a + .17) * r * .5, math.cos(a + .17) * r * .5)], c)
    _f(k, _ring(r * .54), c, .048); _f(k, _ring(r * .3, 8), WEISS, .053)
def z_scheibe(k, r, c=GOLD):
    """Goldscheibe mit Kranz aus Kugeln (Mali)"""
    _f(k, _ring(r * .58), c); _f(k, _ring(r * .4), 0xa8701c, .05); _f(k, _ring(r * .24, 8), c, .055); [_f(k, _ring(r * .15, 6, math.sin(a) * r * .82, math.cos(a) * r * .82), c) for a in [i / 8 * TAU for i in range(8)]]
def z_kreuz(k, r, c=GOLD):
    """Kreuz mit ausgestellten Armen und Zwickeln (Äthiopien)"""
    for i in range(4):
        a = i * PI / 2; s, o = math.sin(a), math.cos(a); P = lambda x, y: ((x * o + y * s) * r, (-x * s + y * o) * r); _f(k, [P(-.13, .1), P(.13, .1), P(.34, .98), P(-.34, .98)], c, .045 + .001 * i); b = a + PI / 4; _f(k, _ring(r * .19, 4, math.sin(b) * r * .52, math.cos(b) * r * .52), c, .05)
    _f(k, _ring(r * .24, 8), c, .052); _f(k, _ring(r * .11, 4), 0x7a2a22, .058)
def sternflaeche(k, p, w, h, ry=0, n=None, c=TUERKIS, c2=WEISS, rand=None):
    """Kachelfeld mit Achtsternen auf einer Wand; p = Mitte unten"""
    with k.at(p, ry):
        flach(k, c, (0, 0, .012), w, h); m = n or max(1, round(w / h)); v = max(1, round(h / (w / m))); s = min(w / m, h / v)
        for i in range(m):
            for j in range(v):
                with an(k, -w / 2 + w * (i + .5) / m, h * (j + .5) / v, -.028): z_achtstern(k, s * .44, c2, GOLD)
        if rand is not None: [rel(k, rand, (0, y, 0), w + .1, .06, .05, b=0) for y in (-.05, h)]; [rel(k, rand, (e * (w / 2 + .03), -.05, 0), .06, h + .1, .05, b=0) for e in (1, -1)]
def fenster_mini(k, w, h, c=0xe6dac6):
    """Kleines Spitzfenster im Ursprung der Wandfläche"""
    faces(k, [(w / 2, 0, .012), (w / 2, h * .7, .012), (0, h, .012), (-w / 2, h * .7, .012), (-w / 2, 0, .012)], [(0, 1, 2, 3, 4)], [rgb(GLUT)], 'g')
    for e in (1, -1): leiste(k, c, (e * w / 2, 0, 0), (e * w / 2, h * .7, 0), .05, .035); leiste(k, c, (e * w / 2, h * .7, 0), (0, h, 0), .05, .035)
# ====================================================================== Osmanen, allgemein Islam
def alem(k, p, s=1., mond=True, c=GOLD):
    """Kuppelspitze: Kugeln, oben offener Mond"""
    with k.at(p, 0, s):
        dreh(k, c, [(.05, -.05), (.075, .03), (.03, .08), (.055, .14), (.02, .19), (.015, .27)], 7)
        if mond: P = [(math.sin(a) * .08, .345 - math.cos(a) * .08) for a in [(-.78 + 1.56 * i / 6) * PI for i in range(7)]]; [k.beam(c, (*a, 0), (*b, 0), .03 if 0 < i < 5 else .018, .024, 0) for i, (a, b) in enumerate(zip(P, P[1:]))]
        else: knauf(k, c, (0, .3, 0), .045)
def minarett(k, p, h=3.6, r=.19, c=0xf1e9da, balkone=(.66,), sp=.85, deck=BLEI, band=None, n=10, fuss=.5, mond=True):
    """Schlankes Minarett: Kantfuß, Schaft, Umgänge, Bleistiftspitze. h = Höhe ohne Zierde; deck = T für Spielerfarbe"""
    with k.at(p):
        y1 = h - sp; k.box(tint(c, .93), (0, 0, 0), (r * 3, fuss, r * 3), b=.02); k.box(tint(c, 1.03), (0, fuss - .02, 0), (r * 3.15, .07, r * 3.15), b=0); dreh(k, [tint(c, .95), c, c, tint(c, 1.02)], [(r * 1.5, fuss), (r * 1.02, fuss + .3), (r * .96, h * .5), (r * .9, y1)], n)
        for f in balkone: y = y1 * f if f <= 1 else f; dreh(k, [tint(c, .84), tint(c, .95), c, tint(c, 1.05), tint(c, .8), tint(c, .8)], [(r * .92, y - .2), (r * 1.25, y - .1), (r * 1.65, y), (r * 1.68, y + .15), (r * 1.5, y + .15), (r * 1.5, y + .03), (r * .9, y + .03)], n); flach(k, NACHT, (0, y + .04, r * .97), r * .7, .26)
        if band is not None: dreh(k, band, [(r * 1.03, y1 * .36), (r * 1.03, y1 * .36 + .1)], n, 't' if band == T else 'v')
        t = deck == T; d = tint(ZIEGEL, .68) if t else deck; dreh(k, tint(c, 1.04), [(r * .9, y1 - .1), (r * 1.18, y1 - .04), (r * 1.18, y1 + .04)], n); dreh(k, [d, tint(d, 1.06), tint(d, 1.1)], [(r * 1.2, y1 + .02), (r * .98, y1 + .1), (r * .55, y1 + sp * .55), (.012, h)], n, 't' if t else 'v'); alem(k, (0, h, 0), .8, mond)
def trommelkuppel(k, p, r, th=.3, h=None, form='rund', c=BLEI, c2=None, wand=0xf1e9da, n=16, fenster=8, rippen=None, spitze=True, m=None, band=None, mond=True, s=1.):
    """Kuppel auf Fensterring. Gibt die Spitze zurück"""
    h = h or r * .85
    with k.at(p):
        dreh(k, [wand, wand, tint(wand, 1.04), tint(wand, 1.04)], [(r * 1.02, 0), (r * 1.02, th), (r * 1.1, th + .02), (r * 1.1, th + .09), (r * .9, th + .09)], n); band is not None and dreh(k, band, [(r * 1.035, th * .78), (r * 1.035, th * .97)], n, 't' if band == T else 'v')
        if fenster and th > .16:
            for i in range(fenster):
                a = (i + .5) / fenster * TAU
                with an(k, math.sin(a) * r * 1.015, th * .12, math.cos(a) * r * 1.015, a): fenster_mini(k, min(.2, r * .3), th * .62)
        kuppel(k, (0, th + .08, 0), r, h, form, c, c2, n, rippen, None, None, m); spitze and alem(k, (0, th + .06 + h, 0), max(.7, min(1.5, r * 1.3)) * s, mond)
    return p[1] + th + h + .08
def bogensteine(k, x0, z, w, h, art, cb, b=.13):
    """Bogen aus Keilsteinen in zwei Farben"""
    O = bogenlinie(w, h, art); [leiste(k, cb[j % 2], (x0 + a[0], a[1], z), (x0 + c[0], c[1], z), b, .045) for j, (a, c) in enumerate(zip(O, O[1:]))]
def kuppelhalle(k, p, w, h, d, n, art='spitz', c=0xf1e9da, cb=(0xb5392c, 0xf3ead8), ck=BLEI, r=None, kh=None, form='rund', dunkel=None, kuppeln=True, seiten_=True, m=None, spitze=True):
    """Vorhalle mit Bögen und einer Kuppel je Feld; p = Mitte der Rückseite am Boden, ragt d nach vorn. cb = Bogensteine im Wechsel. Gibt die Dachfläche zurück"""
    with k.at(p):
        s = w / n; bogenwand(k, (0, 0, d - .1), w, h, .2, n, s * .76, h * .86, art, c, cb[1], steine=False, kaempfer=False, deckel=False, dunkel=dunkel)
        for i in range(n): bogensteine(k, -w / 2 + s * (i + .5), d, s * .76, h * .86, art, cb)
        seiten_ and [bogenwand(k, (e * (w / 2 - .1), 0, d / 2), d, h, .2, 1, d * .6, h * .82, art, c, cb[1], e * PI / 2, steine=False, kaempfer=False, deckel=False) for e in (1, -1)]
        k.box(tint(c, 1.04), (0, h - .01, d / 2), (w + .14, .1, d + .14), b=0); R = r or min(s, d) * .42
        kuppeln and [kuppel(k, (-w / 2 + s * (i + .5), h + .1, d / 2), R, kh or R * .8, form, ck, None, 10, None, GOLD if spitze else None, tint(c, 1.03), m) for i in range(n)]
    return p[1] + h + .09
def gesims_(k, w, d, y, p=(0, 0), c=0xf1e9da, aus=.12, h=.09): k.box(tint(c, 1.04), (p[0], y, p[1]), (w + aus, h, d + aus), b=0)
def quaderbau(k, p, w, d, h, wand=None, c=0xf1e9da, so=True, streifen=None, decke=BLEI, fuss=None):
    """Kubischer Steinbau mit Sockel, Gesims, flachem Dach; streifen = Farbe dünner Lagen. Gibt die Dachfläche zurück"""
    with k.at(p):
        so and k.box(fuss or tint(c, .86), (0, 0, 0), (w + .12, .2, d + .12), b=.02); y = .1 if so else 0; (wand or partial(wand_quader, c=c, c2=(tint(c, 1.03), tint(c, .93), tint(c, .97)), dichte=.3))(k, (0, y, 0), w, h - y, d)
        if streifen is not None: [k.box(streifen, (0, h * f, 0), (w + .07, .07, d + .07), b=0) for f in (.32, .62)]
        gesims_(k, w, d, h, c=c); k.box(decke, (0, h + .07, 0), (w - .04, .04, d - .04), b=0)
    return p[1] + h + .1
def erker(k, p, w=1., h=.62, d=.34, ry=0, c=0x8a5a34, deck=None, licht=GLUT, buege=True, tuch=None, n=None, dh=.16):
    """Holzerker mit Gitterfenstern auf Bügen, p = Mitte der Unterkante an der Wand"""
    with k.at(p, ry):
        k.box(tint(c, .9), (0, -.06, d / 2 - .03), (w + .08, .08, d + .1), b=0); k.box(c, (0, 0, d / 2 - .04), (w, h, d + .08), b=0); m = n or max(2, round(w / .3)); b = w / m; g = tint(c, .7)
        for i in range(m): x = -w / 2 + b * (i + .5); flach(k, licht, (x, h * .36, d + .012), b * .66, h * .48, m='g'); [flach(k, g, (x, h * (.36 + .48 * q), d + .02), b * .66, .028) for q in (.33, .66)]; flach(k, g, (x, h * .36, d + .021), .028, h * .48); rel(k, tint(c, 1.2), (x, h * .06, d), b * .72, h * .2, .025, b=0)
        for e in (1, -1): flach(k, licht, (e * (w / 2 + .012), h * .36, d * .5), d * .5, h * .48, e * PI / 2, 'g'); flach(k, g, (e * (w / 2 + .02), h * .36, d * .5), .028, h * .48, e * PI / 2)
        if buege: [k.beam(tint(c, .8), (x, -.36, -.02), (x, -.04, d - .02), .07, .07, 0) for x in ((-w * .4, w * .4) if w < 1.3 else (-w * .42, 0, w * .42))]
        if deck is not None: pultdach(k, (0, h + dh + .01, -.02), w + .06, d + .16, dh, 0, deck, .04, rand=None)
        if tuch: flach(k, T, (0, h - .1, d + .025), w, .1, m='t')
def brunnenhaus(k, p, r=.5, h=.62, c=0xf1e9da, dach_=BLEI, m=None, kh=None, n=8):
    """Achteckiger Brunnen unter Kuppeldach auf Säulen"""
    with k.at(p):
        dreh(k, [tint(c, .9), c, c], [(r, 0), (r, .24), (r * .8, .24), (r * .8, .18)], n); flach_oben(k, WASS, (0, .2, 0), r * .82, n); dreh(k, [c, c], [(r * .2, .1), (r * .14, .34), (r * .3, .4), (0, .38)], n); [saeule(k, (math.sin(a) * r * .9, .2, math.cos(a) * r * .9), h, .035, 'rund', c) for a in [(i + .5) / n * TAU for i in range(0, n, 2)]]
        dreh(k, tint(c, 1.04), [(0, h + .17), (r * 1.25, h + .18), (r * 1.25, h + .25), (0, h + .25)], n); kuppel(k, (0, h + .24, 0), r * 1.05, kh or r * .75, 'rund', dach_, None, n * 2, None, GOLD, None, m)
def geschuetz(k, p, ry=0, s=1., c=BRONZE, rad=True, neig=.16, holz=0x7a4a28):
    """Kanone auf Lafette für Höfe (feste Figur)"""
    with k.at(p, ry, s):
        [k.beam(holz, (e * .12, .1, -.55), (e * .12, .36, .2), .08, .14, 0) for e in (1, -1)]; k.box(holz, (0, .2, -.1), (.2, .08, .2), b=0)
        if rad: [rad_(k, (e * .26, .24, .05), .24, 0, 0x8a5a34) for e in (1, -1)]; k.rod(EISEN, (-.3, .24, .05), (.3, .24, .05), .035, 6)
        with k.at((0, .43, 0), 0, 1, PI / 2 - neig): dreh(k, [tint(c, .85), c, tint(c, 1.15), c, c, tint(c, 1.15), tint(c, 1.15), 0x1c1512, 0x1c1512], [(0, -.52), (.05, -.5), (.13, -.44), (.145, -.38), (.125, -.34), (.1, .5), (.135, .54), (.135, .64), (.07, .64), (.065, .5)], 12)
# ====================================================================== Abbasiden
def wendelturm(k, p, r=.8, h=2.6, win=3.5, c=0xd9b478, oben=.34, n=14, haube=True, band=None):
    """Spiralminarett wie in Samarra: Die Rampe läuft außen in win Windungen hinauf"""
    with k.at(p):
        k.box(tint(c, .9), (0, 0, 0), (r * 2.25, .28, r * 2.25), b=.03); N = round(win * n); H = h - .28; rk = r * oben * .86; Y = lambda j: .28 + H * max(0, min(N, j)) / N; R = lambda j: r * (1 - (1 - oben) * max(0, min(N, j)) / N); P = lambda j, q, y: (math.sin(-j / n * TAU) * q, y, math.cos(-j / n * TAU) * q); I = lambda j: R(j + n) if j + n <= N else rk; V, F, C = [], [], []
        for j in range(N): o = len(V); a, b = j, j + 1; V += [P(a, R(a), Y(a - n) - .02), P(b, R(b), Y(b - n) - .02), P(b, R(b), Y(b)), P(a, R(a), Y(a)), P(b, I(b), Y(b)), P(a, I(a), Y(a))]; F += [(o + 1, o, o + 3, o + 2), (o + 2, o + 3, o + 5, o + 4)]; C += [tint(c, k.R(.94, 1.03)), tint(c, 1.14)]
        koerper(k, V, F, C); E_ = [P(N, R(N), Y(N)), P(N, rk, Y(N)), P(N, rk, Y(N - n)), P(N, R(N), Y(N - n))]; faces(k, E_, [(0, 1, 2, 3), (3, 2, 1, 0)], [rgb(tint(c, .85))] * 2)
        [k.beam(tint(c, 1.08), P(j, R(j), Y(j) + .04), P(j + 1, R(j + 1), Y(j + 1) + .04), .05, .1, 0) for j in range(N)]; dreh(k, [c, c, tint(c, 1.08), tint(c, 1.08)], [(rk, Y(N - n) - .05), (rk, h + .34), (rk * 1.15, h + .38), (rk * 1.15, h + .46), (0, h + .46)], 12); [flach(k, NACHT, (math.sin(a) * rk * 1.02, h + .02, math.cos(a) * rk * 1.02), rk * .45, .26, a) for a in [i / 6 * TAU for i in range(6)]]
        if haube: kuppel(k, (0, h + .45, 0), rk, rk * .9, 'spitz', T if haube is True else haube, None, 12, None, GOLD, None)
        if band is not None: dreh(k, band, [(rk * 1.04, h + .28), (rk * 1.04, h + .36)], 12)
def windfang(k, p, w=.42, h=.7, ry=0, c=0xd9b478):
    """Windfänger auf dem Dach: schräge Haube, Öffnung nach vorn"""
    with k.at(p, ry): koerper(k, [(x * w / 2, y, z * w / 2) for x, y, z in ((-1, 0, 1), (1, 0, 1), (1, 0, -1), (-1, 0, -1), (-1, h, 1), (1, h, 1), (1, h * .55, -1), (-1, h * .55, -1))], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)], [c, tint(c, .94), c, tint(c, .94), tint(c, 1.1)]); flach(k, NACHT, (0, h * .45, w / 2 + .012), w * .72, h * .42); [k.beam(EICHE2, (x, h * .45, w / 2 + .02), (x, h * .87, w / 2 + .02), .03, .03, 0) for x in (-w * .12, w * .12)]; k.box(EICHE2, (0, h * .42, w / 2), (w + .06, .05, .08), b=0)
# ====================================================================== Seldschuken
def iwan(k, p, w=1.5, h=2.1, d=.5, ry=0, c=0xc9b596, c2=0xe2d2b4, kachel=TUERKIS, nische=.56, art='spitz', tuer_=True, tuerc=0x5a3626, stern_=True, krone=True, zacken=True, tb=None):
    """Hohes Steinportal (Pischtak): Nische mit Zellenwerk, Kachelrahmen, Sternband. p = Mitte der Rückseite am Boden. Gibt die Oberkante zurück"""
    bw = w * nische; bh = h * .74
    with k.at(p, ry):
        bogenwand(k, (0, 0, d / 2), w, h, d, 1, bw, bh, art, c, c2, steine=True, kaempfer=False, deckel=False, dunkel=tint(c, .7)); [rel(k, c2, (e * (w / 2 - .06), 0, d), .11, h, .05, b=0) for e in (1, -1)]; rel(k, c2, (0, h - .1, d), w, .1, .06, b=0); q = (w - bw) / 2 - .2; y0 = bh + .07; hb = h - y0 - .14
        if q > .05:
            for e in (1, -1):
                x = e * (bw / 2 + .09 + q / 2); flach(k, kachel, (x, .2, d + .012), q, bh - .25)
                for i in range(5 if stern_ else 0):
                    with an(k, x, .32 + (bh - .45) * i / 4, d - .026): z_achtstern(k, min(q * .62, .1), c2, GOLD)
        flach(k, kachel, (0, y0, d + .012), w - .26, hb); m = max(2, round(w / .32))
        for i in range(m if stern_ else 0):
            with an(k, -(w - .5) / 2 + (w - .5) * i / (m - 1), y0 + hb / 2, d - .024): z_achtstern(k, hb * .42, WEISS, GOLD)
        s = bw / 5.6
        if zacken: [[k.box(tint(c2, .95 + .05 * ((i + j) % 2)), (-(nn - 1) / 2 * s + i * s, yy, .06 + (2 - j) * .05), (s * .92, .1, .12 + (2 - j) * .08), b=0) for i in range(nn)] for j, (nn, yy) in enumerate(((3, bh * .8), (5, bh * .72), (5, bh * .64)))]
        if tuer_: tuer_art(k, (0, 0, .02), tb or bw * .58, bh * .56, 0, 'flach', tuerc, c2, GOLD, stufe=False)
        if krone: k.box(c2, (0, h - .01, d / 2), (w + .1, .09, d + .1), b=0)
    return p[1] + h + .08
def grabturm(k, p, r=.7, h=1.3, dh=1.1, n=8, c=0xc9b596, c2=0xe2d2b4, deck=None, kachel=TUERKIS, tuer_=True, blend=True, treppe_=True):
    """Kümbet: vieleckiger Turm mit Blendbögen, Kachelkranz und Pyramidendach (deck = Farbe, T = Spielerfarbe). Gibt die Spitze zurück"""
    with k.at(p):
        k.box(tint(c, .86), (0, 0, 0), (r * 2.15, .24, r * 2.15), b=.03); k.box(tint(c, .96), (0, .22, 0), (r * 1.98, .1, r * 1.98), b=0); y = .3; ph = PI / n
        def prisma(P, C, mm='v'): V = [(math.sin(ph + i / n * TAU) * a, b, math.cos(ph + i / n * TAU) * a) for a, b in P for i in range(n)]; faces(k, V, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(P) - 1) for i in range(n)], [rgb(tint(C[j], k.R(.96, 1.04))) for j in range(len(P) - 1) for i in range(n)], mm)
        t = kachel == T; prisma([(r, y), (r, y + h)], [c]); prisma([(r * 1.035, y + h * .84), (r * 1.035, y + h * .97)], [tint(ZIEGEL, .7) if t else kachel], 't' if t else 'v'); prisma([(r * .98, y + h), (r * 1.13, y + h + .05), (r * 1.13, y + h + .12), (r * .9, y + h + .12)], [c2, c2, c2]); ap = r * math.cos(PI / n); sb = 2 * r * math.sin(PI / n)
        for i in range(n):
            a = i / n * TAU
            with an(k, math.sin(a) * ap, y, math.cos(a) * ap, a):
                if i == 0 and tuer_: tuer_art(k, (0, 0, 0), sb * .62, h * .66, 0, 'spitz', 0x5a3626, c2, GOLD, stufe=False)
                elif blend and abs(math.sin(a / 2)) < .95:
                    O = bogenlinie(sb * .66, h * .74, 'spitz', 4); [leiste(k, c2, (u[0], u[1], 0), (v[0], v[1], 0), .06, .04) for u, v in zip(O, O[1:])]; [rel(k, c2, (e * sb * .33, .04, 0), .06, O[0][1] - .03, .035, b=0) for e in (1, -1)]; flach(k, tint(c, .82), (0, .05, .008), sb * .62, O[0][1]); i % 2 and fenster_mini(k, sb * .26, h * .34)
        t = deck == T; d = tint(ZIEGEL, 1.02) if t else deck or tint(c, .92); yk = y + h + .1; V = [(math.sin(ph + i / n * TAU) * r * 1.1, yk, math.cos(ph + i / n * TAU) * r * 1.1) for i in range(n)] + [(0, yk + dh, 0)]; faces(k, V, [(i, (i + 1) % n, n) for i in range(n)], [rgb(tint(d, 1.06 if i % 2 else .94)) for i in range(n)], 't' if t else 'v'); [k.beam(c2 if t else tint(d, 1.15), V[i], (V[i][0] * .04, yk + dh * .97, V[i][2] * .04), .05, .05, 0) for i in range(n)]; alem(k, (0, yk + dh, 0), .85, False); treppe_ and treppe(k, (0, 0, r * 1.05), sb * .8, 2, c=c2, h=.15, tief=.16)
    return p[1] + yk + dh
# ====================================================================== Moguln
ROTSAND, ROTSAND2, ROTSAND3 = 0xb4573c, 0xa04a33, 0xc46a4a
def vordach(k, w, d, y, p=(0, 0), aus=.24, c=0xe9dfcc, fall=.1, balken_=True, cb=None, dicke=.045):
    """Chajja: schräges Steinvordach rings um einen Bau auf Konsolen"""
    Q = ((-1, 1), (1, 1), (1, -1), (-1, -1)); E = lambda X, yy, Z: [(a * X, yy, b * Z) for a, b in Q]; X, Z, x, z = w / 2 + aus, d / 2 + aus, w / 2 - .02, d / 2 - .02; V = E(x, y + fall, z) + E(X, y, Z) + E(X, y - dicke, Z) + E(x, y + fall - .06, z); F, C = [], []
    for i in range(4): j = (i + 1) % 4; F += [(4 + i, 4 + j, j, i), (8 + i, 8 + j, 4 + j, 4 + i), (12 + i, 12 + j, 8 + j, 8 + i)]; C += [rgb(tint(c, 1.04 if i % 2 == 0 else .97)), rgb(tint(c, .9)), rgb(tint(c, .7))]
    with k.at((p[0], 0, p[1])):
        faces(k, V, F, C)
        for i, (L, q) in enumerate(((w, d), (d, w), (w, d), (d, w))):
            if i == 2 or not balken_: continue
            with k.at((0, 0, 0), i * PI / 2): m = max(2, round(L / .36)); [k.beam(cb or tint(c, .85), (-L / 2 + .08 + (L - .16) * j / (m - 1), y - .17, q / 2 - .02), (-L / 2 + .08 + (L - .16) * j / (m - 1), y - .01, q / 2 + aus * .7), .05, .06, 0) for j in range(m)]
def chhatri(k, p, r=.34, h=.44, c=0xefe7d8, kc=0xf3ece0, n=4, form='zwiebel', m=None, kh=None, sockel_=True, mond=False):
    """Kleiner Pavillon auf Säulen mit Vordach und Kuppel. Gibt die Spitze zurück"""
    with k.at(p):
        y = 0
        if sockel_: k.box(tint(c, .93), (0, 0, 0), (r * 2.15, .07, r * 2.15), b=0) if n == 4 else dreh(k, tint(c, .93), [(r * 1.12, 0), (r * 1.12, .07), (0, .07)], n * 2); y = .06
        for i in range(n): a = (i + .5) / n * TAU; q = r * (1.3 if n == 4 else 1); k.box(c, (math.sin(a) * q * .98, y, math.cos(a) * q * .98), (.075, h, .075), (0, a if n > 4 else 0, 0), b=0)
        if n == 4: k.box(tint(c, .97), (0, y + h - .03, 0), (r * 2.05, .12, r * 2.05), b=0); vordach(k, r * 2, r * 2, y + h + .05, aus=.13, c=c, fall=.06, balken_=False)
        else: dreh(k, [tint(c, .8), tint(c, .95), c, c], [(r * .9, y + h - .02), (r * 1.4, y + h), (r * 1.4, y + h + .035), (r * 1.02, y + h + .1), (r * .9, y + h + .1)], n * 2)
        R = r * .92; H = kh or R * 1.15; kuppel(k, (0, y + h + .08, 0), R, H, form, kc, None, 12, None, None, None, m); alem(k, (0, y + h + .06 + H, 0), .62, mond)
    return p[1] + y + h + .09 + H
def bangla(k, p, w, d, h=.62, ry=0, over=.2, deck=D_STROH, sack_=.26, first=GOLD, c=0xe9dfcc):
    """Bengalisches Dach: Traufe und First nach unten geschwungen. First entlang x, Rückgabe Firsthöhe"""
    Z = d / 2 + over; L = w / 2 + over; Y = lambda x, f: h * max(0., 1 - f) ** .8 - sack_ * (x / L) ** 2 * (.45 + .55 * f)
    with k.at(p, ry):
        for s in (0, PI):
            with k.at((0, 0, 0), s): decken(k, lambda x, f: (x, Y(x, f), f * Z), lambda f: L, deck)
        for e in (1, -1): V = [(e * w / 2, Y(w / 2, abs(z) / Z) - .03, z) for z in [d / 2 * q for q in (-1, -.6, -.3, 0, .3, .6, 1)]] + [(e * w / 2, -sack_ - .1, d / 2), (e * w / 2, -sack_ - .1, -d / 2)]; faces(k, V, [tuple(range(9)) if e < 0 else tuple(reversed(range(9)))], [rgb(c)])
        if first is not None: Q = [L * (1 - i / 4) for i in range(9)]; [k.beam(first, (a, Y(a, 0) + .05, 0), (b, Y(b, 0) + .05, 0), .09, .1, 0) for a, b in zip(Q, Q[1:])]
    return p[1] + Y(0, 0)
def langbecken(k, p, w=.7, l=1.8, ry=0, c=0xf3ece0, fontaenen=3):
    """Langes Wasserbecken mit Marmorrand und kleinen Fontänen"""
    with k.at(p, ry): [k.box(c, (e * (w / 2 + .05), 0, 0), (.12, .16, l + .2), b=0) for e in (1, -1)]; [k.box(c, (0, 0, e * (l / 2 + .05)), (w, .16, .12), b=0) for e in (1, -1)]; flach_oben_r(k, WASS, .11, w, l); [(k.rod(0xdff2f6, (0, .1, z), (0, .34, z), .02, 5, .4), knauf(k, 0xdff2f6, (0, .36, z), .04)) for z in [-l / 2 + l * (i + .5) / fontaenen for i in range(fontaenen)]]
# ====================================================================== Mali
LEHMR, LEHMR2, LEHMR3 = 0xc98752, 0xb87545, 0xd99a62
def torbalken(k, w, d, y, p=(0, 0), n=None, l=.18, c=0x6b4426, seiten=(0, 1, 3), r=.035, abst=.36):
    """Toron: Reihe herausragender Palmholzbalken"""
    for i, (L, q) in enumerate(((w, d), (d, w), (w, d), (d, w))):
        if i not in seiten: continue
        with k.at((p[0], y, p[1]), i * PI / 2): m = n or max(2, round(L / abst)); [k.beam(tint(c, k.R(.9, 1.15)), (-L / 2 + L * (j + .5) / m, 0, q / 2 - .06), (-L / 2 + L * (j + .5) / m, k.R(-.012, .012), q / 2 + l), r * 2, r * 2, 0) for j in range(m)]
def lehmzinne(k, p, h=.4, r=.11, c=LEHMR, ei=True):
    """Runder Lehmkegel auf der Mauerkrone, oben ein Straußenei"""
    dreh(k, [tint(c, .97), c, tint(c, 1.06)], [(r, -.04), (r * .92, h * .45), (r * .5, h * .85), (r * .2, h)], 7, p=p); ei and knauf(k, 0xf6efe0, (p[0], p[1] + h + .03, p[2]), r * .42)
def lehmturm_(k, p, w=.8, h=2.2, d=None, c=LEHMR, reihen=3, zu=.16, zinnen_=True, ei=True, seiten=(0, 1, 3), l=.18, rippen=True):
    """Geböschter Lehmturm mit Rippen, Toron und Kegelkranz. Gibt die Oberkante zurück"""
    d = d or w; q = lambda y: 1 - zu * y / h
    with k.at(p):
        V = [(a * x, y, b * z) for y, x, z in ((0, w / 2, d / 2), (h, w / 2 * (1 - zu), d / 2 * (1 - zu))) for a, b in ((-1, 1), (1, 1), (1, -1), (-1, -1))]; koerper(k, V, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)], [tint(c, 1.16), tint(c, 1.1), tint(c, 1.16), tint(c, 1.1), tint(c, 1.16)]); [torbalken(k, w * q(h * f), d * q(h * f), h * f, l=l, seiten=seiten) for f in [(i + 1) / (reihen + .6) for i in range(reihen)]]
        for i in (seiten if rippen else ()):
            L, t = (w, d) if i in (0, 2) else (d, w)
            with k.at((0, 0, 0), i * PI / 2): [k.beam(tint(c, 1.07), (x * L / 2, 0, t / 2 - .02), (x * L / 2 * (1 - zu), h + .02, t / 2 * (1 - zu) - .02), .13, .11, .02) for x in ((-.86, .86) if L < 1 else (-.9, 0, .9))]
        if zinnen_: W, D = w * (1 - zu) - .12, d * (1 - zu) - .12; [lehmzinne(k, (x * W / 2, h, z * D / 2), .36, .11, c, ei) for x in ((1, -1) if W < .8 else (1, 0, -1)) for z in (1, -1)]
    return p[1] + h
def speicherkrug(k, p, r=.34, h=.62, c=LEHMR, deck=D_STROH, ry=0):
    """Runder Kornspeicher auf Steinfüßen mit Strohhut"""
    with k.at(p, ry): [k.box(FELS, (math.sin(a) * r * .6, 0, math.cos(a) * r * .6), (.13, .14, .13), b=0) for a in (.6, 2.2, 3.8, 5.4)]; dreh(k, [tint(c, .9), c, c, tint(c, 1.05)], [(0, .12), (r * .8, .12), (r, .12 + h * .35), (r * .95, .12 + h * .75), (r * .7, .12 + h)], 10); flach(k, NACHT, (0, .12 + h * .5, r * .99), .17, .2); rel(k, EICHE2, (0, .12 + h * .42, r * .97), .26, .05, .05, b=0); spitzdach(k, (0, .07 + h, 0), r * 1.3, r * 1.25, n=8, deck=deck, spitze=False)
# ====================================================================== Äthiopier
TUFF_, TUFF2_, TUFF3_ = 0xb96a50, 0xa65a44, 0xc97d60; BASALT, BASALT2, BASALT3 = 0xa0907a, 0x8c7d69, 0xb3a48d
def kreuz_(k, p, h=.32, c=GOLD):
    """Kleines Kreuz mit ausgestellten Armen auf Dach und Stab (von vorn und hinten)"""
    k.rod(c, (p[0], p[1] - .04, p[2]), (p[0], p[1] + h * .4, p[2]), .022, 5)
    for a in (0, PI):
        with an(k, p[0], p[1] + h * .72, p[2] - .03 * math.cos(a), a): z_kreuz(k, h * .4, c)
def tukul(k, p, r=1., h=.85, dh=1.05, c=BASALT, c2=(BASALT2, BASALT3, 0x978671), deck=D_STROH, lagen=1, tuer_=True, band=None, spitze='krug', rauch=True, fenster_=2, tw=.46, tc=0x8a4a2a, h2=0., over=1.3, n=12):
    """Rundhaus aus Bruchstein mit tiefem Strohdach; lagen = 2 gestuftes Dach, h2 = helles Obergeschoss. Gibt die Spitze zurück"""
    with k.at(p):
        dreh(k, [tint(c, .84), c, c], [(r * 1.05, 0), (r, .16), (r * .97, h * .6), (r * .96, h)], 16); y = h
        for j in range(int((h - .2) / .2)):
            for a in [(i + (j % 2) * .5) / 11 * TAU + .15 for i in range(11)]:
                if (.3 if tuer_ else 0) < abs(math.sin(a / 2)) < .97: rel(k, mix(c, k.pick(c2), k.R(.3, 1)), (math.sin(a) * r * .975, .12 + .2 * j, math.cos(a) * r * .975), k.R(.2, .3), .15, .045, a)
        if h2: dreh(k, [0xe9d9b6, 0xf0e2c2], [(r * .99, h - .02), (r * .97, h + h2)], 16); dreh(k, EICHE2, [(r * 1.0, h - .06), (r * 1.04, h - .03), (r * 1.04, h + .04), (r * .98, h + .06)], 16); [fenster(k, (math.sin(a) * r * .975, h + h2 * .28, math.cos(a) * r * .975), .24, .26, a, False, False) for a in (-.95, 0, .95)]; y += h2
        if band is not None: dreh(k, band, [(r * .99, y - .2), (r * .985, y - .06)], 16, 't' if band == T else 'v')
        if lagen == 2: spitzdach(k, (0, y - .1, 0), r * over, dh * .62, n=n, deck=deck, spitze=False); spitzdach(k, (0, y - .1 + dh * .36, 0), r * over * .66, dh * .66, n=n, deck=deck.neu(hell=(1.04, 1.16)), spitze=False); top = y - .1 + dh * 1.02
        else: spitzdach(k, (0, y - .1, 0), r * over, dh, n=n, deck=deck, spitze=False, R=lambda f: r * over * max(0., f) ** .93); top = y - .1 + dh
        dreh(k, [0x8a6a3a, HALM], [(r * .2, top - .22), (r * .14, top - .08), (.05, top + .02)], 8)
        if spitze == 'krug': dreh(k, [0xa04a2c, 0xb9583a, 0xa04a2c], [(.06, top - .04), (.13, top + .05), (.07, top + .14), (.09, top + .18), (0, top + .18)], 8)
        elif spitze == 'kreuz': kreuz_(k, (0, top, 0), .34)
        rauch and k.mark('smoke', (0, top + .1, 0)); tuer_ and tuer_art(k, (0, .02, r * .985), tw, min(.82, h * .9), 0, 'flach', tc, EICHE2, 0x50321c, stufe=True, fluegel=1); [fenster(k, (math.sin(a) * r * .985, h * .42, math.cos(a) * r * .985), .22, .24, a, False, False, EICHE2) for a in ((-.85, .85) if fenster_ == 2 else ())]
    return p[1] + top
def stele(k, p, h=2.6, w=.34, c=0xa9a59e, stock=6, ry=0, neig=0.):
    """Stele von Aksum: Scheintür, Fensterreihen, runder Kopf"""
    with k.at(p, ry, 1, 0, neig):
        E = lambda y, x, z: [(a * x, y, b * z) for a, b in ((-1, 1), (1, 1), (1, -1), (-1, -1))]; k.box(tint(c, .85), (0, 0, 0), (w * 2, .14, w * 1.7), b=.02); koerper(k, E(.1, w / 2, w * .36) + E(h * .92, w * .36, w * .26), [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], [c, tint(c, .94), c, tint(c, .94)]); O = [(math.cos(i / 6 * PI) * w * .36, h * .92 + math.sin(i / 6 * PI) * h * .08) for i in range(7)]; z = w * .26; koerper(k, [(x, y, z) for x, y in O] + [(x, y, -z) for x, y in O], [tuple(range(7)), tuple(reversed(range(7, 14)))] + [(i + 1, i, 7 + i, 8 + i) for i in range(6)], [tint(c, 1.05), c] + [tint(c, 1.1)] * 6)
        zf = lambda y: w * (.36 - .1 * (y - .1) / (h * .92 - .1)); xf = lambda y: w * (.5 - .14 * (y - .1) / (h * .92 - .1)); flach(k, 0x4a443e, (0, .14, zf(.14) + .008), w * .4, h * .1); rel(k, tint(c, 1.1), (0, .14 + h * .1, zf(.14 + h * .1)), w * .6, .05, .03, b=0)
        for i in range(stock): y = h * .22 + h * .66 * i / stock; rel(k, tint(c, 1.12), (0, y, zf(y)), xf(y) * 2 - .02, .04, .03, b=0); [flach(k, 0x4a443e, (e * xf(y) * .45, y + .07, zf(y + .07) + .006), xf(y) * .42, h * .045) for e in (1, -1)]
def dachkreuz(k, y, w, a, c, m='v'): k.box(c, (0, y - .03, 0), (w, .04, a), b=0, m=m); k.box(c, (0, y - .03, 0), (a, .0405, w), b=0, m=m)
def kreuzkirche(k, p, w=1.6, h=1.3, arm=.6, c=TUFF_, c2=TUFF3_, dach_=True, tuer_=True, stufen=3):
    """Aus dem Fels gehauene Kirche auf Kreuzgrundriss mit dreifachem Kreuz auf dem Dach. Gibt die Dachhöhe zurück"""
    b = w * arm; y = stufen * .09
    with k.at(p):
        for i in range(stufen): a = .12 * (stufen - i); [k.box(tint(c, .84 + .05 * i), (0, i * .09, 0), d, b=0) for d in ((w + a * 2, .1, b + a * 2), (b + a * 2, .1, w + a * 2))]
        kern(k, c, w, y + h, b, .6); kern(k, c, b, y + h + .001, w, .6)
        for L in range(4):
            with k.at((0, y, 0), L * PI / 2):
                [rel(k, c2, (0, h * f, w / 2), b + .05, .07, .045, b=0) for f in (.34, .68, .95)]; [rel(k, c2, (e * (b / 2 - .04), 0, w / 2), .1, h, .045, b=0) for e in (1, -1)]
                for e in (1, -1):
                    for yy, ww, hh in ((.42, .17, .2), (.75, .14, .16)):
                        with an(k, e * b * .24, h * yy, w / 2): fenster_mini(k, ww, h * hh, c2)
                if L == 0 and tuer_: tuer_art(k, (0, -.02, w / 2), .36, h * .33 + .02, 0, 'flach', 0x6a3a20, c2, GOLD, stufe=False)
        if dach_: [dachkreuz(k, y + h + .005 + .035 * i, w * (.98 - .2 * i), b * (.96 - .27 * i), (tint(c, 1.12), tint(c, .5), 0xeedcc8)[i]) for i in range(3)]
    return p[1] + y + h
def schirm(k, p, r=.4, h=1.25, c=T, c2=GOLD, n=10, stock=True, fransen=True):
    """Zeremonienschirm mit Fransen (Äthiopien, Mali, Moguln)"""
    with k.at(p): stock and k.rod(EICHE2, (0, 0, 0), (0, h, 0), .025, 5); t = c == T; cc = tint(ZIEGEL, .72) if t else c; mm = 't' if t else 'v'; dreh(k, [cc, tint(cc, 1.1)], [(r, h - r * .42), (r * .62, h - r * .1), (0, h + .02)], n, mm); dreh(k, tint(cc, .6), [(0, h - .04), (r * .95, h - r * .44)], n, mm); fransen and dreh(k, c2, [(r * .99, h - r * .42 - .1), (r * 1.01, h - r * .42 + .02)], n); knauf(k, c2, (0, h + .05, 0), .05)
# ====================================================================== Tiere und Kleinkram
def kamel_(k, p, ry=0, c=0xc79a62, decke=True, s=1., last=False, liegt=False):
    """Stehendes oder liegendes Dromedar (feste Figur)"""
    with k.at(p, ry, s):
        o = -.42 if liegt else 0
        if liegt: [k.box(tint(c, .85), (x, 0, z), (.12, .12, .36), b=.02) for x in (.14, -.14) for z in (.2, -.28)]
        else: [dreh(k, [tint(c, .8), c, c], [(.05, 0), (.035, .1), (.04, .34), (.075, .6)], 6, p=(x, 0, z)) for x, z in ((.12, .28), (-.12, .28), (.12, -.3), (-.12, -.3))]
        rohr(k, c, [(0, .72 + o, -.46, .06, .08), (0, .7 + o, -.36, .16, .18), (0, .68 + o, 0, .19, .2), (0, .7 + o, .3, .15, .17), (0, .74 + o, .4, .08, .1)], 9, 1, up=(0, 1, 0)); kugel(k, tint(c, .94), (0, .92 + o, -.05), (.12, .17, .17), 8)
        rohr(k, tint(c, 1.03), [(0, .72 + o, .32, .08, .1), (0, .72 + o, .52, .065, .08), (0, .88 + o, .68, .05, .06), (0, 1.12 + o, .7, .045, .05), (0, 1.2 + o, .76, .06, .06), (0, 1.14 + o, .92, .04, .035)], 7, 1); [k.cone(c, (e * .04, 1.23 + o, .74), .022, .06, 4) for e in (1, -1)]; k.beam(c, (0, .74 + o, -.44), (0, .46 + o * .7, -.54), .03, .03, 0)
        if decke: P = [(.2, .52 + o), (.2, .78 + o), (.13, .98 + o), (0, 1.1 + o), (-.13, .98 + o), (-.2, .78 + o), (-.2, .52 + o)]; faces(k, [(x, y, z) for z in (.14, -.24) for x, y in P], [(i, i + 1, 8 + i, 7 + i) for i in range(6)], [rgb(tint(ZIEGEL, .74))] * 6, 't'); [leiste(k, GOLD, (e * .2, .54 + o, .14), (e * .2, .54 + o, -.24), .05, .02, (e, 0, 0)) for e in (1, -1)]
        if last: [k.box(0xa9743f if e > 0 else 0xd6c39a, (e * .28, .56 + o, -.06), (.2, .26, .34), b=.02) for e in (1, -1)]
def kissen(k, p, w=.34, c=T, ry=0): k.box(tint(ZIEGEL, .75) if c == T else c, p, (w, .09, w * .7), (0, ry, 0), b=.03, m='t' if c == T else 'v')
def buch(k, p, ry=0):
    """Lesepult mit offenem Buch"""
    with k.at(p, ry): k.beam(EICHE2, (0, 0, 0), (0, .46, 0), .07, .07, 0); k.box(EICHE2, (0, .44, 0), (.44, .05, .3), (.4, 0, 0), b=0); k.box(0xf6ecd0, (0, .485, .01), (.36, .03, .22), (.4, 0, 0), b=0)
def astrolab(k, p, s=1., c=GOLD):
    """Armillarsphäre auf Fuß"""
    with k.at(p, .4, s):
        dreh(k, [MARMOR2, MARMOR], [(.16, 0), (.07, .1), (.06, .4), (.12, .44), (0, .44)], 8); R = .22; Q = lambda r, i: (Matrix.Rotation(r, 4, 'Z') @ Vector((math.sin(i / 10 * TAU) * R, 0, math.cos(i / 10 * TAU) * R)) + Vector((0, .7, 0)))[:]; [k.beam(c, Q(r, i), Q(r, i + 1), .03, .03, 0) for r in (.4, PI / 2, PI - .5) for i in range(10)]; knauf(k, 0x3a6fb0, (0, .7, 0), .07); k.rod(c, (0, .44, 0), (0, .5, 0), .02, 4)
# ====================================================================== Höfe: das Haus kommt vom Volk, Gerät und Waren sind gemeinsam, aber je nach v anders gestellt
def holzhof(k, haus_, c=0xcfa76c, v=0, baum_=None):
    """Holzplatz ±2,1 × ±1,45; haus_(k) steht bei x −1, z −.6 (etwa 1,9 × 1,25)"""
    q = v % 2; platz(k, (0, 0, 0), 4.2, 2.85, c, n=14); haus_(k); [holzstoss(k, *a) for a in ((((1.1, 0, -.78), 5, 1.5, PI / 2, .14, 3),) if not q else (((.85, 0, -.8), 4, 1.3, PI / 2, .13, 3), ((1.75, 0, -.65), 3, 1.1, 0, .11, 2)))]; saegebock(k, (1.25, 0, .6) if not q else (.45, 0, .55), .15 if not q else -.35, 1.5); bretterstapel(k, (.25, 0, .85) if not q else (1.45, 0, .7), 6, .55, 1.1, .1)
    k.cyl(0x8a5f38, (-1.35, 0, .85), .2, .26, 8); k.beam(EICHE2, (-1.3, .26, .85), (-1.05, .68, .8), .045, .045, 0); k.box(STAHL, (-1.36, .26, .85), (.18, .13, .05), (0, 0, -.5), b=0); [knauf(k, 0xe0bd8c, (-1.35 + math.sin(a) * .34, .03, .85 + math.cos(a) * .3), .05) for a in (.4, 1.6, 3.)]; fahne(k, (-2.0, 0, 1.15), 1.5, .5, .32); baum_ and baum(k, (1.95, 0, 1.15), .7, baum_)
def steinhof(k, C, v=0, dach_=None, pfosten=EICHE, zeichen=None, c=None, erz=GOLD):
    """Steinbruch ±2,1 × ±1,45: Felswand mit Stollen, Lore, Haspel (dach_(k, x, z) darüber), behauene Blöcke"""
    platz(k, (0, 0, 0), 4.2, 2.85, c or mix(SAND, C[0], .5), n=14); s = -1 if v % 2 else 1; [felswand(k, (x * s, 0, z), d, C, n) for (x, z), d, n in (((-1.3, -.85), (1.3, 1.3, 1.0), 5), ((-.4, -.92), (1.4, 1.85, .95), 7), ((.5, -.9), (1.05, 1.15, .85), 5), ((-1.75, -.2), (.6, .5, .6), 3), ((1.1, -.85), (.6, .5, .55), 2))]
    x = -.55 * s; flach(k, 0x1f1814, (x, 0, -.3), .62, .86); [balken(k, (x + e * .39, 0, -.26), (x + e * .35, .93, -.26), .14, pfosten) for e in (1, -1)]; balken(k, (x - .55, .97, -.25), (x + .55, .97, -.25), .17, pfosten); wappen(k, (x, 1.02, -.13), .16, zeichen=zeichen); [k.beam(EISEN, (x + a * .14, .04, -.28), (x + .15 * s + a * .14, .04, 1.0), .03, .03, 0) for a in (1, -1)]
    with k.at((x + .12 * s, .05, .7), .12 * s): k.box(EICHE2, (0, .14, 0), (.42, .28, .56), b=.02); [rad_(k, (e * .2, .1, z), .1, n=6, t=.03) for e in (1, -1) for z in (.17, -.17)]; [k.rock(erz, (k.R(-.1, .1), .44, k.R(-.16, .16)), .13, 7) for _ in range(5)]
    X = 1.35 * s
    with k.at((X, 0, -.3)): [k.beam(pfosten, (a * .4, 0, b * .32), (a * .05, 1.4, b * .05), .09, .09, 0) for a in (1, -1) for b in (1, -1)]; k.rod(EICHE2, (-.4, .82, 0), (.4, .82, 0), .09, 7); k.beam(ROPE, (0, .82, 0), (0, .35, 0), .025, .025, 0); dreh(k, EICHE2, [(.1, .2), (.13, .38), (0, .36)], 7)
    dach_ and dach_(k, X, -.3); [k.box(tint(k.pick(C), 1.06), (X + a, y, b), (.34, .24, .28), (0, r, 0), b=.02) for a, y, b, r in ((-.45, 0, .95, .1), (-.05, 0, .9, -.1), (.35, 0, 1.0, .15), (-.24, .24, .93, 0))]; fahne(k, (-2.0, 0, 1.15), 1.5, .5, .32); korb(k, (x - .6 * s, 0, .55), .15, ware=(0xe6c15a, 0xbab2a5))
def lagerhof(k, bau_, c=SAND, v=0, ware='krug', tier=None):
    """Speicher ±2,1 × ±1,45; bau_(k) steht bei x −.55, z −.55 (etwa 2,5 × 1,4)"""
    platz(k, (0, 0, 0), 4.2, 2.85, c, n=14); bau_(k); karren(k, (1.55, 0, .6), .35, .95, ('heu', 'kisten', 'tuch')[v % 3]); [sack(k, p) for p in ((-1.78, 0, .68), (-1.52, 0, .82), (-1.65, .3, .74))]; kiste(k, (.72, 0, .85), .32, .2); korb(k, (.35, 0, .95), .15, ware=(0xe6c15a, 0xd9a84e)); fahne(k, (-2.0, 0, 1.2), 1.5, .5, .32)
    for i, (x, z) in enumerate(((1.2, -.8), (1.55, -.95), (1.85, -.7), (1.4, -.5), (1.75, -.4))): amphore(k, (x, 0, z), k.R(.85, 1.05), k.pick([TON, 0xb9583a, 0xd07f4c])) if ware == 'krug' else sack(k, (x, 0, z), 1.05) if ware == 'sack' else korb(k, (x, 0, z), .17, ware=((0xe6c15a, 0xd0882c) if i % 2 else (0xd0342c, 0xe6a52e)))
    tier and tier(k)
def werkhof(k, halle_, geraet, c=SAND, v=0, pfosten=EICHE):
    """Belagerungswerk ±2,2: halle_(k) steht links hinten (x −.6, z −1), geraet(k) davor"""
    platz(k, (0, 0, 0), 4.4, 4.4, c, n=16); halle_(k); geraet(k); kran(k, (1.5, 0, -.9), .3, 2.0, 1.35, 'kiste' if v % 2 else 'block', pfosten); bretterstapel(k, (1.6, 0, 1.0), 6, .6, 1.3, .1); holzstoss(k, (-1.65, 0, 1.6), 5, 1.0, .1, .085); werkbank(k, (-1.55, 0, -1.5), .8); [k.cyl(FELS2, (.5 + i * .25, 0, 1.85), .12, .22, 7) for i in range(3)]; [rad_(k, (-1.95, .28, .45 + .12 * i), .28) for i in range(2)]; kiste(k, (2.0, 0, .05), .34, .2); fahne(k, (2.05, 0, 1.95), 1.7, .55, .36); fass(k, (.55, 0, .25), .95)
    [anker(k, 'laterne', (x, 0, 1.15)) for x in (-1.3, .25)]; anker(k, 'kessel', (1.95, 0, -1.9), .95); anker(k, 'rohr', (1.95, .75, -1.9), [(1.95, 1.3, -1.9), (.8, 1.3, -1.9)]); anker(k, 'schlot', (-1.5, 1.6, -1.75), 1.3, .15)
def hafenhof(k, speicher, c=SAND, kaic=(MARMOR3, (MARMOR2, MARMOR, 0xd6c6a4)), v=0, pc=EICHE2):
    """Hafen: Speicher (x −.5, z −2) und Nebenbau vom Volk, Kai, Stege, Waren, Kran"""
    platz(k, (0, 0, -1.9), 4.3, 2.2, c, n=14); kai(k, *kaic); stege(k, pc=pc); speicher(k); kran(k, (1.55, .18, -.55), .12, 1.75, 1.2, 'kiste', pc); [amphore(k, (x, .2, z), s) for x, z, s in ((-1.9, -.4, 1), (-1.68, -.48, .95), (-1.8, -.18, .9), (-1.5, -.25, 1))] if v % 2 == 0 else [sack(k, (x, .2, z)) for x, z in ((-1.9, -.4), (-1.62, -.45), (-1.78, -.15))]; kiste(k, (-.95, .2, -.4), .34, .2); kiste(k, (-.6, .2, -.45), .28, -.1); korb(k, (.1, .2, -.35), .16, ware=(0xa9bcc2, 0x8fa4ac)); netz(k, (.6, .1, -.62), .9, .55); fahne(k, (-2.0, .2, .08), 1.6, .55, .36); [mastlaterne(k, (x, .2, 2.72), .7, EISEN) for x in (1.98, -1.98)]; sack(k, (1.6, .22, .8)); fass(k, (-1.85, .22, 1.2), .85); anker(k, 'laterne', (1.0, .2, 0)); anker(k, 'schlot', (-1.4, 1.5, -2.35), 1.4, .14)
# ====================================================================== Truppen (Figurenmaße aus stilkit.py): hüte und Helme im Kopfmaß, alle Teile rechnen Nah- und Fernfassung selbst
def _ring_(K, r, n=18, y=0., a=0., z=0., w=0.): n = K.q(n, max(7, n // 2)); return [(math.sin(i / n * TAU) * r, y + a * math.sin(i / n * TAU + w), z + math.cos(i / n * TAU) * r) for i in range(n + 1)]
def wulst(k, c, y, r, d, a=0., w=0., z=0., n=18, dreh_=.05):
    """Gewickelter Tuchring im Kopfmaß, um a geneigt"""
    import stilkit as K; rohr(k, c, [(*p, d * 1.05, d) for p in _ring_(K, r, n, y, a, z, w)], 9, 1, K.mt(c), up=(0, 1, 0), ends=(False, False), fold=lambda t, h: 1 + dreh_ * math.cos(h * 4 + t * 20))
def boerk(k, c=WEISS, band=T, feder=None, h=1., faecher=None):
    """Hohe Filzmütze der Janitscharen: steigt an, knickt nach hinten und fällt als Lappen über den Nacken; vorn goldene Hülse (Löffelhalter). faecher = großer Federkamm (Solak)"""
    import stilkit as K
    with K.im_kopf(k):
        rohr(k, c, [(0, .112, 0, .088, .09), (0, .15, 0, .086, .088), (0, .15 + .09 * h, -.008, .078, .07), (0, .15 + .135 * h, -.035, .074, .05), (0, .15 + .13 * h, -.085, .074, .032), (0, .15 + .05 * h, -.125, .076, .02), (0, .08, -.138, .078, .016), (0, -.02, -.14, .07, .012)], 18, 3, K.mt(c), (.84, 1.12), up=(0, 0, 1)); K.reifband(k, K.M_GOLD, .112, .0895, .012); K.reifband(k, band, .124, .0885, .022)
        with K.wichtig(k): platte(k, K.M_GOLD, [(-.016, 0), (.016, 0), (.02, .07), (0, .092), (-.02, .07)], .012, (0, .125, .092), (-.06, 0, 0)); knauf_(k, K.ROT, (0, .165, .1), .009)
        if feder: K.federn(k, [(feder, 0, .2, .085, 1.15)])
        if faecher:
            for i in range(K.q(7, 5)): a = (i / (K.q(7, 5) - 1) - .5) * 1.9; rohr(k, faecher[i % len(faecher)], [(math.sin(a) * .03, .2, .075, .006, .006), (math.sin(a) * .11, .2 + math.cos(a) * .11, .07, .022, .008), (math.sin(a) * .17, .2 + math.cos(a) * .18, .05, .024, .008), (math.sin(a) * .19, .2 + math.cos(a) * .2, .02, .005, .004)], 7, 2, K.mt(faecher[i % len(faecher)]), (.8, 1.15), up=(0, 0, 1))
def knauf_(k, c, p, r):
    import stilkit as K; kugel(k, c, p, r, 7, K.mt(c))
def kavuk(k, c=WEISS, kappe=None, h=1., feder=None, rippen=7, juwel=True):
    """Hoher Staatsturban: gerippte Kappe ragt aus dem weißen Wulst"""
    import stilkit as K; kappe = T if kappe is None else kappe
    with K.im_kopf(k):
        rohr(k, kappe, [(0, .12, 0, .08, .08), (0, .16 + .05 * h, 0, .082, .082), (0, .16 + .11 * h, 0, .076, .076), (0, .16 + .145 * h, 0, .05, .05), (0, .16 + .155 * h, 0, .01, .01)], 18, 2, K.mt(kappe), (.75, 1.15), fold=lambda t, a: 1 + .05 * math.cos(a * rippen * 2))
        for y, r, d, a, w in ((.132, .094, .03, .014, 0), (.158, .096, .03, .016, 2.2), (.184, .088, .024, .012, 4.1)): wulst(k, c, y, r, d, a, w)
        if juwel:
            with K.wichtig(k): platte(k, K.M_GOLD, K.stern(.028, 6, .6)[::-1], .012, (0, .16, .124), wolb=.004); knauf_(k, K.ROT, (0, .16, .134), .011)
        if feder: K.federn(k, [(feder, 0, .18, .11, 1.15)])
def pagri(k, c=T, band=WEISS, feder=None, juwel=None, ende=None, hoch=1.):
    """Flacher Turban Indiens: vorn schmal, hinten hoch gewölbt, Querband"""
    import stilkit as K
    with K.im_kopf(k):
        rohr(k, c, [(0, .108, .004, .086, .089), (0, .135, 0, .097, .098), (0, .165, -.012, .098, .1), (0, .165 + .035 * hoch, -.03, .08, .08), (0, .165 + .05 * hoch, -.045, .03, .03)], 18, 2, K.mt(c), (.72, 1.16), fold=lambda t, a: 1 + .035 * math.cos(a * 6 + t * 16)); wulst(k, tint(c, .9), .124, .094, .02, .012, 1.); rohr(k, band, [(*p, .013, .009) for p in _ring_(K, .101, 18, .152, .022, -.008, 1.57)], 7, 1, K.mt(band), up=(0, 1, 0), ends=(False, False))
        if juwel:
            with K.wichtig(k): platte(k, K.M_GOLD, [(-.02, 0), (.02, 0), (.026, .03), (0, .07), (-.026, .03)], .012, (0, .135, .105), (-.15, 0, 0)); knauf_(k, juwel, (0, .158, .115), .011)
        if feder: K.federn(k, [(feder, 0, .185, .09, 1.2)])
        if ende: rohr(k, ende, [(-.02, .15, -.11, .026, .012), (-.02, .06, -.14, .034, .01), (-.02, -.08, -.14, .036, .008)], 8, 2, K.mt(ende), (1, .8))
def fes(k, c=0xb5322a, quaste=T, band=None, h=1.):
    """Fes mit Quaste; band = umgewickeltes Tuch"""
    import stilkit as K
    with K.im_kopf(k):
        rohr(k, c, [(0, .115, 0, .0865, .088), (0, .15, 0, .085, .086), (0, .15 + .075 * h, -.006, .07, .071), (0, .15 + .08 * h, -.006, .02, .02)], 18, 2, K.mt(c), (.8, 1.15)); rohr(k, quaste, [(0, .15 + .085 * h, -.006, .007, .007), (.03, .15 + .085 * h, -.05, .007, .007), (.045, .15 + .04 * h, -.085, .014, .014), (.046, .1, -.095, .018, .018), (.046, .075, -.095, .005, .005)], 7, 2, K.mt(quaste)); band and [wulst(k, band, .126 + i * .022, .093 - i * .003, .019, .01, i * 2.) for i in range(2)]
def zoepfe(k, c=None, l=.3, band=T):
    """Zwei lange Zöpfe vor den Schultern (Oghusen)"""
    import stilkit as K; c = c or K.HAAR[0]
    for s in (1, -1): rohr(k, c, [(s * .072, .6, .02, .022, .02), (s * .088, .54, .05, .02, .02), (s * .078, .5, .095, .02, .018), (s * .066, .5 - l * .5, .125, .018, .016), (s * .062, .5 - l, .12, .012, .012)][::K.q(1, 2)], 8, 4, 'v', (1.05, .8), fold=lambda t, h: 1 + .16 * math.cos(t * 40)); rohr(k, band, [(s * .062, .5 - l * .9, .121, .017, .017), (s * .062, .5 - l * .97, .12, .018, .018)], 7, 1, K.mt(band))
def maehne(k, c=0xb8702c, c2=0x7a4420, band=T):
    """Kopfputz aus Löwenmähne (Äthiopien): zottiger Kranz um den Kopf, das Gesicht bleibt frei"""
    import stilkit as K
    with K.im_kopf(k):
        n = K.q(20, 11)
        for r, d, cc, z0, f in ((.108, .04, c2, -.035, 9), (.095, .034, c, .0, 7)): P = [(a, r) for a in [-2.45 + 4.9 * i / n for i in range(n + 1)]]; rohr(k, cc, [(math.sin(a) * r_ * 1.02, .095 + math.cos(a) * r_ * 1.05, z0, d * (1 + .28 * (i % 2)), d * .8) for i, (a, r_) in enumerate(P)], 8, 1, 'v', (.8, 1.15), up=(0, 0, 1))
        K.haube(k, c, [(.08, .11), (.088, .14), (.06, .185), (0, .2)], .06); K.reifband(k, band, .118, .091, .018)
def schamma(k, c=WEISS, rand=T):
    """Weißer Baumwollumhang mit farbiger Borte, schräg über die linke Schulter, hinten bis zur Wade"""
    import stilkit as K; P = [(-.075, .505, -.05), (-.1, .515, .01), (-.065, .46, .088), (.01, .39, .118), (.085, .31, .09), (.122, .27, .005), (.085, .3, -.095), (-.01, .41, -.11), (-.075, .505, -.05)]
    rohr(k, c, [(*p, .046, .02) for p in P], 9, 2, K.mt(c), (.75, 1.12), fold=lambda t, h: 1 + .08 * math.cos(h * 3 + t * 20)); rohr(k, rand, [(x * 1.02, y - .046, z * 1.03, .013, .022) for x, y, z in P], 7, 2, K.mt(rand), up=(0, .2, 1))
    f = lambda u, v: ((u - .5) * (.2 + .1 * v), .5 - .36 * v, -.1 - .055 * v - .018 * abs(math.sin(u * 9))); K.tuch(k, c, f, 9, 6, lambda u, v: rand if v > .84 else c)
def dhal(k, H, r=.14, c=T, knoepfe=None, reiter=False, rand=None, ring=None, buckel=4, wolb=.045):
    """Runder Leder- oder Stahlschild mit vier (oder mehr) Metallbuckeln"""
    import stilkit as K; G = K.M_GOLD if knoepfe is None else knoepfe; p = (-.1, H[1], H[2]) if reiter else (-.045, H[1], H[2] + .05)
    def z_(k):
        with K.wichtig(k):
            for i in range(buckel): a = (i + .5) / buckel * TAU; dreh(k, G, [(.026, -.012), (.018, .006), (0, .012)], K.q(8, 5), K.mt(G), (math.sin(a) * r * .5, math.cos(a) * r * .5, .012), (PI / 2, 0, 0))
            dreh(k, G, [(.026, -.004), (.014, .014), (0, .034)], K.q(8, 5), K.mt(G), (0, 0, .022), (PI / 2, 0, 0))
    K.schild(k, p, 'rund', (r, r), -1.05 if reiter else -.4, farben=K.muster('ring', c, ring) if ring is not None else c, rand=G if rand is None else rand, wolb=wolb, buckel=None, zeichen=z_)
def kalkan(k, H, r=.15, c=T, c2=WEISS, c3=0xa8322d, reiter=False, buckel=None):
    """Geflochtener Rundschild der Türken: Ringe aus bunter Seide, großer Buckel"""
    import stilkit as K; p = (-.1, H[1], H[2]) if reiter else (-.045, H[1], H[2] + .05); K.schild(k, p, 'rund', (r, r), -1.05 if reiter else -.4, farben=K.muster('ringe', c3, c2, c), rand=K.M_GOLD, wolb=.05, buckel=K.M_GOLD if buckel is None else buckel)
def steppdecke(k, c=T, c2=WEISS, c3=None, hals=True):
    """Gesteppte Panzerdecke aus Baumwolle für Pferde (Mali, Sahel): bunte Rauten, reicht bis zu den Knien"""
    import stilkit as K; c3 = c if c3 is None else c3; n, R = K.q(28, 16), K.q(7, 4)
    def P(i, t): h = i / n * TAU; h_ = .552 - .1 * min(1, t * 2.2) ** 2 - .27 * max(0, t - .18); r = min(1, .18 + 1.1 * math.sin(min(1, t * 2.6) * PI / 2)); a, b = (.156 + .03 * t) * r, .346 * r; sx, cz = math.sin(h), math.cos(h); e = (abs(sx) ** 2.6 + abs(cz) ** 2.6) ** (-1 / 2.6) * (1 + .035 * (i % 2) * t); return sx * e * a, h_, cz * e * b - .01
    K.gitter(k, [[P(i, j / R) for i in range(n)] for j in range(R + 1)], lambda j, i: (c3, .95) if j == R - 1 else ((c if (i // 2 + j) % 2 else c2), 1.05 - .25 * j / R), True, None, True)
    if hals: m = K.q(6, 3); [rohr(k, c if i % 2 else c2, [(0, .5 + .215 * t, .2 + .137 * t, .096 - .036 * t, .124 - .05 * t) for t in (i / m, (i + 1.15) / m)], K.q(16, 9), 1, K.mt(c if i % 2 else c2), (.76, 1.12)) for i in range(m)]
def katar(k, H, L=.2):
    """Faustdolch mit Quergriff"""
    import stilkit as K
    with k.at(H, 0, 1, .9): platte(k, K.STAHL, [(0, L), (-.032, .05), (.032, .05)], .014, wolb=.004, c2=0xf2f5f8); [rohr(k, K.M_GOLD, [(s * .03, -.05, 0, .006, .006), (s * .03, .05, 0, .007, .007)], 6, 1) for s in (1, -1)]; rohr(k, K.M_GOLD, [(-.034, .05, 0, .01, .01), (.034, .05, 0, .01, .01)], 6, 1, up=(0, 1, 0))
def rakete(k, H, c=T, L=.95):
    """Eiserne Rakete am Bambusstab (Mysore), die Lunte glüht"""
    import stilkit as K; b = K.schaft(k, H, L, .34, K.STROH, .011)
    with K.wichtig(k), k.at(tuple(b), 0, 1, .1): dreh(k, [0x4a4e58, 0x6d7680, 0x6d7680, c, c, 0x4a4e58], [(.02, -.2), (.034, -.19), (.034, -.03), (.035, -.02), (.035, .03), (.004, .11)], 10, p=(.0, .05, .034)); dreh(k, c, [(.037, -.13), (.037, -.08)], 10, K.mt(c), (0, .05, .034)); knauf_g(k, (0, -.17, .034), .018)
def knauf_g(k, p, r): kugel(k, 0xffb04a, p, r, 7, 'g')
def kora(k, c=0xc99052):
    """Kora: halbe Kalebasse mit Fell und langem Hals, vor dem Bauch"""
    import stilkit as K
    with k.at((0, .31, .15), 0, 1, .12): kugel(k, c, (0, 0, 0), (.1, .1, .075), 14); dreh(k, [0xefe2c2, 0xf6ecd2], [(.094, .0), (0, .008)], 16, p=(0, 0, .03), r=(PI / 2, 0, 0)); dreh(k, T, [(.099, -.014), (.101, .004), (.094, .006)], 16, 't', (0, 0, .03), (PI / 2, 0, 0)); rohr(k, K.HOLZ2, [(0, -.12, .02, .012, .012), (0, .42, .05, .0125, .0125)], 8, 1); [rohr(k, 0xf2ead8, [(x, -.05, .05, .0025, .0025), (x * .2, .36, .065, .0025, .0025)], 4, 1) for x in (-.03, .0, .03)]; platte(k, K.HOLZ2, [(-.03, -.02), (.03, -.02), (.03, .02), (-.03, .02)], .02, (0, .0, .048)); [rohr(k, K.M_GOLD, [(0, y, .046, .016, .016), (0, y + .012, .046, .016, .016)], 7, 1) for y in (.2, .28, .36)]
def paukenpaar(k, c=None, r=.072):
    """Zwei Kesselpauken am Gurt"""
    import stilkit as K; c = K.M_KUPFER if c is None else c
    for s in (1, -1): dreh(k, [tint(c, .7), c, c, T, K.M_GOLD, 0xf4e8ca], [(0, -.1), (r * .55, -.085), (r * .9, -.03), (r, .0), (r * 1.06, .008), (r * .98, .016)], 14, p=(s * .078, .32, .19), r=(.25, 0, 0)); dreh(k, [0xf4e8ca, 0xfaf2dc], [(r * .98, .016), (0, .02)], 14, p=(s * .078, .32, .19), r=(.25, 0, 0)); dreh(k, T, [(r * .92, -.03), (r * 1.03, -.004)], 14, 't', (s * .078, .32, .19), (.25, 0, 0))
def schlegel(k, H, c=None):
    import stilkit as K
    with k.at(H, 0, 1, .9): rohr(k, K.HOLZ, [(0, -.04, 0, .009, .009), (0, .15, 0, .008, .008)], 6, 1); kugel(k, 0xefe2c2, (0, .165, 0), .022, 8)
def fluegel(k, C=(WEISS, 0x6a4a34), n=6, l=.34):
    """Aufrechte Schwingen auf dem Rücken (Deli)"""
    import stilkit as K
    for s in (1, -1):
        for i in range(K.q(n, 4)): a = .12 + .2 * i; c = C[i % len(C)]; rohr(k, c, [(s * .045, .44, -.13, .01, .008), (s * (.05 + math.sin(a) * l * .5), .44 + math.cos(a) * l * .55, -.16, .03, .008), (s * (.05 + math.sin(a) * l * .9), .44 + math.cos(a) * l, -.19, .026, .007), (s * (.05 + math.sin(a) * l), .44 + math.cos(a) * l * 1.1, -.21, .004, .003)], 7, 2, K.mt(c), (.8, 1.15))
def mantelsack(k, c=T, c2=WEISS):
    """Gerollter Teppich hinter dem Sattel"""
    import stilkit as K; rohr(k, c, [(-.15, .575, -.22, .04, .04), (.15, .575, -.22, .04, .04)], 12, 1, K.mt(c), up=(0, 1, 0)); [rohr(k, c2, [(x - .012, .575, -.22, .043, .043), (x + .012, .575, -.22, .043, .043)], 12, 1, K.mt(c2), up=(0, 1, 0)) for x in (-.11, 0, .11)]
def fest(f):
    """Waffe in der Faust, die das Kürzen nicht anrührt"""
    def g(k, H):
        import stilkit as K
        with K.wichtig(k): f(k, H)
    return g
