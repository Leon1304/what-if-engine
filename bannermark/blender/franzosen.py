# Volk 28 Franzosen (Königreich Frankreich, 13.–17. Jahrhundert), frei nach der Geschichte: normannisches Fachwerk mit Reetdach und Schwertlilien auf dem First, Taubenhäuser, Apfelbäume, Weinreben;
# dann Herrenhäuser aus hellem Kalkstein mit steilen blaugrauen Schieferdächern, Lukarnen, hohen Kaminen und runden Treppentürmen mit Kegelhelm; in der Stadt Loire-Renaissance mit Laternen, Arkaden und Gartenparterre.
# Spielerfarbe in Dachbahnen, Läden, Fahnen und Behängen, dazu Königsblau und Gold; Schmuck sind stilisierte goldene Lilien.
# Haupthallen, Wohnhäuser (je Stufe drei Varianten), Volksbau Königsschloss, alle Bauten, Mauern, Tor.
from polen import *
from schweiz import bruch, zaun27, piken, puppe27, holzbeige
from nations import dg
from mathutils import Matrix
KALK, KALK2, KALK3, KALKS = 0xf2e8d2, 0xdccfb2, 0xc4b594, 0xa99c82       # heller Kalkstein, Gesimse, Sockel, Schatten
SCHI = (0x56687f, 0x47576d, 0x6d7f95, .3, .04, .015)                     # Schiefer
REET = (0xb99a5c, 0x9f8248, 0x8a7440, .35, .08, .3)                     # Reet
BIB = (0xa8644a, 0x93543d, 0xba7658, .3, .045, .03)                     # flache Tonziegel
PUTZ, FAW, FAW2, FAW3 = 0xf0e4ca, 0x6e4a30, 0x543723, 0x8f6440          # Lehmputz und Balken
KBL, KBL2, BLEI, DUNK, WEIN = 0x27459a, 0x1c3274, 0x8995a3, 0x2c2622, 0x6d2342
GRAS, HOF, KIES = 0x7f9a50, 0xb5a582, 0xd6c8a4
ROTS = 0xb35f48                                                        # Backstein der Ziergefache
RAND = lambda u, i: u < .07 or u > .93                                  # Ortgang in Spielerfarbe
FUSS = lambda u, i: i == 1
# ====================================================================== Schmuck
def poly_(k, P, c, z=0., m=None, hinten=False): k.add([(x, y, z) for x, y in P], [tuple(range(len(P)))] + ([tuple(range(len(P)))[::-1]] if hinten else []), c, m or mt(c), jit=.01)
def lilie(k, p, s=.2, ry=0, c=GOLD, fein=False, hinten=False):
    """Stilisierte Lilie, p = Mitte unten, s = Höhe, Blick +z"""
    with k.at(p, ry, s):
        poly_(k, [(0, 1), (-.13, .74), (-.075, .36), (.075, .36), (.13, .74)], c, 0, None, hinten)
        for e in (1, -1):
            Q = [[(.06, .42), (.17, .34), (.33, .64), (.2, .68)], [(.2, .68), (.3, .56), (.47, .47), (.44, .66), (.33, .77)], [(.07, .34), (.1, .16), (.25, .09), (.18, .34)]] if fein else [[(.06, .4), (.18, .36), (.47, .46), (.42, .68), (.24, .7)]]
            for q in Q: P = [(e * x, y) for x, y in q]; poly_(k, P if e > 0 else P[::-1], c, 0, None, hinten)
        poly_(k, [(0, 0), (.07, .34), (-.07, .34)], c, 0, None, hinten); poly_(k, [(-.21, .34), (.21, .34), (.21, .42), (-.21, .42)], c, .02, None, hinten)
def wappen28(k, p, s=.3, ry=0, c=T, rand=GOLD):
    """Schild mit drei goldenen Lilien; p = Mitte"""
    with k.at(p, ry, s): O = [(-.42, .5), (-.42, -.1), (-.26, -.38), (0, -.55), (.26, -.38), (.42, -.1), (.42, .5)]; k.add([(x * 1.14, y * 1.12, 0) for x, y in O] + [(x * 1.14, y * 1.12, .06) for x, y in O], [tuple(range(7, 14))] + [(i, (i + 1) % 7, 7 + (i + 1) % 7, 7 + i) for i in range(7)], rand, jit=.02); poly_(k, O, c, .075); [lilie(k, (x, y, .09), .34) for x, y in ((-.2, .1), (.2, .1), (0, -.36))]
def fahne28(k, p, h=1.8, w=.6, l=.42, ry=0, r=.026):
    """Banner in Spielerfarbe, Schwalbenschwanz, goldene Lilie, blauer Saum am Mast"""
    x, y, z = p; ry = PI if not ry and x > .95 else ry; k.rod(FAW, p, (x, y + h, z), r, 6, .7); lilie(k, (x, y + h - .02, z), .17, 0, GOLD, False, True)
    with k.at((x, y + h - l - .06, z), ry):
        X = [(0, 0), (w * .22, .02), (w * .62, -.03), (w, .03)]; f = lambda u: next(a[1] + (b[1] - a[1]) * (u - a[0]) / (b[0] - a[0]) for a, b in zip(X, X[1:]) if u <= b[0] + 1e-6)
        q = lambda V, c, o=0: [k.add([(a, b, f(a) + e * o) for a, b in V], [tuple(range(len(V)))[::e]], c, mt(c), jit=0) for e in (1, -1)]
        q([(0, 0), (w * .22, 0), (w * .22, l), (0, l)], KBL); q([(w * .22, 0), (w * .62, 0), (w * .62, l), (w * .22, l)], T); q([(w * .62, 0), (w, 0), (w * .8, l / 2), (w * .62, l / 2)], T); q([(w * .62, l / 2), (w * .8, l / 2), (w, l), (w * .62, l)], T)
        for e in (1, -1): lilie(k, (w * .44, l * .16, -.018 + e * .022), l * .7, 0 if e > 0 else PI); lilie(k, (w * .11, l * .28, .01 + e * .014), l * .42, 0 if e > 0 else PI)
def behang28(k, p, w=.3, h=.7, ry=0, c=T):
    """Wandbehang: Spielerfarbe, goldene Kante, Lilie, spitzer Fuß"""
    with k.at(p, ry): k.rod(GOLD, (-w / 2 - .05, .01, .025), (w / 2 + .05, .01, .025), .017, 5); poly_(k, [(-w / 2, 0), (-w / 2, -h * .82), (0, -h), (w / 2, -h * .82), (w / 2, 0)], c, .03); poly_(k, [(-w / 2, -h * .82), (0, -h), (w / 2, -h * .82), (w / 2, -h * .75), (0, -h * .93), (-w / 2, -h * .75)], GOLD, .034); lilie(k, (0, -h * .66, .036), min(w * .9, h * .42), 0, GOLD, True)
def knauf28(k, p, s=1., art='fahne'):
    """Turmspitze: Goldkugel und Wetterfahne oder Lilie"""
    x, y, z = p; k.ball(GOLD, (x, y + .03 * s, z), .05 * s, 0); k.rod(GOLD, (x, y, z), (x, y + .36 * s, z), .012 * s, 4)
    if art == 'lilie': lilie(k, (x, y + .2 * s, z), .34 * s, 0, GOLD, True, True)
    elif art == 'fahne': k.add([(x, y + .36 * s, z), (x + .26 * s, y + .33 * s, z), (x + .17 * s, y + .27 * s, z), (x + .26 * s, y + .2 * s, z), (x, y + .18 * s, z)], [(0, 1, 2, 3, 4), (4, 3, 2, 1, 0)], T, 't', jit=0)
# ====================================================================== Fenster, Türen, Bögen
def fen28(k, p, w=.18, h=.3, ry=0, rahm=KALK2, laeden=False, dach=False, licht=True):
    """Kreuzstockfenster aus Kalkstein, auf Wunsch Läden in Spielerfarbe oder kleiner Giebel"""
    with k.at(p, ry):
        pl(k, rahm, (0, -.035, 0), (w + .075, h + .07, .025)); qd(k, GLOW if licht else 0x46545c, (0, 0, .027), (w, h), 'g' if licht else 'v'); qd(k, rahm, (0, 0, .031), (.022, h)); qd(k, rahm, (0, h * .58, .032), (w, .022)); pl(k, tint(rahm, .9), (0, -.06, 0), (w + .13, .03, .05))
        laeden and [pl(k, T, (s * (w / 2 + .085), -.02, 0), (.085, h + .04, .03)) for s in (1, -1)]
        if dach: poly_(k, [(-w * .75, h + .05), (w * .75, h + .05), (0, h + .05 + w * .62)], rahm, .03); disc(k, GOLD, (0, h + .05 + w * .22, .034), w * .12, 6)
def spitz(w, h, n=3):
    """Umriss eines Spitzbogens: Breite w, Höhe h"""
    s = max(h - w * .95, h * .35); R = [(w / 2 * math.cos(a) ** 1.0 if i < n else 0., s + (h - s) * math.sin(a) ** .85) for i, a in enumerate(PI / 2 * j / n for j in range(n + 1))]; return [(-w / 2, 0), (w / 2, 0)] + R[:-1] + [(0, h)] + [(-x, y) for x, y in R[:-1][::-1]]
def gfen(k, p, w=.2, h=.7, ry=0, rahm=KALK2, c=GLOW):
    """Gotisches Fenster mit Pfosten und kleiner Rose"""
    with k.at(p, ry): k.st.append(k.st[-1] @ Matrix.Translation((0, -.035, 0))); poly_(k, spitz(w + .09, h + .09), rahm, .008); k.st.pop(); poly_(k, spitz(w, h), c, .014, 'g' if c == GLOW else None); qd(k, rahm, (0, 0, .018), (.02, h * .62)); disc(k, KBL, (0, h * .73, .02), w * .2, 6); qd(k, rahm, (0, h * .36, .019), (w, .02))
def portal28(k, p, w=.4, h=.7, ry=0, c=FAW3, rahm=KALK2, stufen=2, giebel_=False):
    """Spitzbogenportal mit gestuften Laibungen und Bohlentür"""
    with k.at(p, ry):
        for i in range(stufen): q = (stufen - i) * .075; poly_(k, spitz(w + 2 * q, h + q * 1.2), (rahm, KALK3)[i % 2], .012 + .012 * i)
        z = .012 + .012 * stufen; poly_(k, spitz(w, h), c, z); [qd(k, FAW2, (x, 0, z + .004), (.012, h * (.95 if x == 0 else .8))) for x in (-w * .25, 0, w * .25)]; [qd(k, IRON, (0, h * y, z + .006), (w * .9, .026)) for y in (.2, .52)]; bx(k, KALK3, (0, 0, .12), (w + .22, .05, .22))
        if giebel_: q = w / 2 + .16; k.add([(-q, h * .72, z + .01), (0, h + w * .75, z + .01), (0, h + w * .75 - .09, z + .01), (-q + .07, h * .72, z + .01), (q, h * .72, z + .01), (q - .07, h * .72, z + .01)], [(3, 2, 1, 0), (5, 4, 1, 2)], rahm, jit=.02); lilie(k, (0, h + w * .72, z + .01), .16, 0, GOLD)
def tuer28(k, p, w=.3, h=.5, ry=0, c=T, rahm=FAW, stein_=True):
    """Bohlentür mit Rahmen und Trittstein"""
    with k.at(p, ry): pl(k, rahm, (0, 0, 0), (w + .1, h + .05, .03)); qd(k, c, (0, 0, .033), (w, h)); [qd(k, FAW2, (x, 0, .036), (.012, h)) for x in (-w / 6, w / 6)]; [qd(k, IRON, (0, h * y, .038), (w * .9, .025)) for y in (.22, .72)]; k.ball(GOLD, (w * .32, h * .48, .045), .018, 0); stein_ and bx(k, KALK3, (0, 0, .11), (w + .14, .045, .18))
def rundtor(k, p, w=.4, h=.62, ry=0, c=FAW3, rahm=KALK2):
    """Rundbogentor der Renaissance mit Pilastern und Gesims"""
    with k.at(p, ry): pl(k, rahm, (0, 0, 0), (w + .2, h + .06, .03)); [pl(k, KALK, (s * (w / 2 + .06), 0, .03), (.06, h, .025)) for s in (1, -1)]; pl(k, KALK, (0, h, .01), (w + .28, .06, .06)); r = w / 2 - .01; y = h - r - .05; qd(k, c, (0, 0, .034), (2 * r, y)); disc_half(k, KBL, (0, y, .034), r, 8); lilie(k, (0, y + .01, .038), r * .8); qd(k, FAW2, (0, 0, .038), (.014, y)); bx(k, KALK3, (0, 0, .12), (w + .24, .05, .2))
# ====================================================================== Fachwerk
def fach(k, L, H, n=3, F=(), art='K', w=.05, c=FAW, unten=True):
    """Fachwerk auf der Wand z = 0, x −L/2…L/2, y 0…H; F = Felder mit Fenster, art: K Kreuz, S Strebe, R Riegel, G Gitter, Z Ziegel, - leer (reihum)"""
    q = (L - w) / n; X = [-L / 2 + w / 2 + q * i for i in range(n + 1)]; [pl(k, c, (x, 0, 0), (w, H, .025)) for x in X]; [pl(k, c, (0, y, .0), (L, w * 1.1, .035)) for y in ((0, H - w) if unten else (H - w,))]
    for i in range(n):
        a, b = X[i] + w / 2, X[i + 1] - w / 2; m = (a + b) / 2; y0, y1 = w, H - w; g = art[i % len(art)]
        if i in F: fen28(k, (m, H * .3, 0), min(.2, (b - a) * .62), H * .46, 0, c, False); continue
        if g in 'KG': dg(k, c, (a, y0), (b, y1), w * .8, .018); dg(k, c, (b, y0), (a, y1), w * .8, .022)
        elif g == 'S': (dg(k, c, (a, y1), (b, y0), w * .85, .02) if i < n / 2 else dg(k, c, (a, y0), (b, y1), w * .85, .02))
        elif g == 'R': pl(k, c, (m, H * .5, 0), (b - a, w * .8, .02))
        elif g == 'Z': qd(k, ROTS, (m, y0, .006), (b - a, y1 - y0)); [qd(k, PUTZ, (m, y0 + (y1 - y0) * t, .009), (b - a, .012)) for t in (.25, .5, .75)]; pl(k, c, (m, H * .5, 0), (b - a, w * .8, .02))
def gfach(k, W, H, c=FAW, w=.05, fenster_=True):
    """Fachwerk im Giebeldreieck: Kehlbalken, Säulen, Streben; z = 0"""
    y = H * .42; g = lambda x: H * (1 - abs(x) / (W / 2)); pl(k, c, (0, 0, 0), (W * .98, w * 1.1, .035)); pl(k, c, (0, y, 0), (W * (1 - .42) - .04, w, .03)); [pl(k, c, (s * W * .15, 0, 0), (w * .9, y, .022)) for s in (1, -1)]; [dg(k, c, (s * W * .15, y * .1), (s * W * .37, g(W * .37) * .8), w * .8, .02) for s in (1, -1)]
    if fenster_: fen28(k, (0, y * .28, 0), min(.18, W * .16), y * .55, 0, c)
    pl(k, c, (0, y, 0), (w * .8, H * .5, .024))
def essek(k, p, h=.8, w=.24, c=ROTS):
    """Einfacher Schornstein aus Backstein mit Kalksteinkranz"""
    with k.at(p): bx(k, c, (0, 0, 0), (w, h, w)); [bx(k, tint(c, 1.18), (k.R(-.04, .04), h * y, w / 2 - .01), (w * .5, .05, .03)) for y in (.55, .75)]; bx(k, KALK3, (0, h - .02, 0), (w + .07, .06, w + .07)); bx(k, DUNK, (0, h + .04, 0), (w * .6, .012, w * .6)); k.mark('smoke', (0, h + .15, 0))
def lilienfirst(k, L, y, n=6, z=0.):
    """Lehmfirst des Reetdachs mit Schwertlilien"""
    bx(k, 0x7a6a44, (0, y, z), (L, .07, .16)); 
    for i in range(n): x = -L / 2 + L * (i + .5) / n + k.R(-.04, .04); k.cone(0x6f9a4a, (x, y + .06, z), .05, .15, 4, ph=k.R()); k.cone((0x6a55c0, 0xf2ead8, 0x4f66cc)[i % 3], (x, y + .19, z), .04, .07, 4, ph=k.R())
def kate(k, p, w, h, d, rh, ry=0, giebel_=False, sh=.18, S=REET, n=4, F=(1,), art='SKKS', tuer=0, over=.2, band=RAND, rows=4, first=True, c=PUTZ, ruecks=True, tw=.32, seite=2, steil=None):
    """Fachwerkhaus auf Bruchsteinsockel; giebel_ = Giebel zur Front, sonst Traufe. tuer = x-Lage oder None"""
    with k.at(p, ry):
        L, D = (w, d); bx(k, KALKS, (0, 0, 0), (w + .07, sh, d + .07)); bx(k, c, (0, sh, 0), (w, h - sh, d)); H = h - sh
        with k.at((0, sh, d / 2)): fach(k, w, H, n, F, art)
        for s in (1, -1):
            with k.at((s * w / 2, sh, 0), s * PI / 2): fach(k, d, H, seite, (0,) if d > 1.1 else (), 'S')
        if giebel_:
            gab(k, (0, h, 0), d, w, rh * .97, c, PI / 2)
            with k.at((0, h, d / 2)): gfach(k, w, rh * .97)
            rf(k, S, (0, h, 0), d, w, rh, over, PI / 2, rows, tw, band, FAW2, .14)
            if first and S is REET:
                with k.at((0, 0, 0), PI / 2): lilienfirst(k, d + .3, h + rh + .08, max(3, round(d / .3)))
        else:
            gab(k, (0, h, 0), w, d, rh * .97, c)
            for s in (1, -1):
                with k.at((s * w / 2, h, 0), s * PI / 2): gfach(k, d, rh * .97)
            rf(k, S, (0, h, 0), w, d, rh, over, 0, rows, tw, band, FAW2, .16); first and S is REET and lilienfirst(k, w + .34, h + rh + .08, max(3, round(w / .3)))
        if tuer is not None: tuer28(k, (tuer, .0, d / 2 + .036), .28, min(.5, h - .12))
# ====================================================================== Kalkstein und Schiefer
def quader(k, w, h, d, n=5, y0=0., c=KALK2): [bx(k, c, (x * w / 2, y0 + i * h / n, z * d / 2), (.09 if i % 2 else .15, h / n * .62, .15 if i % 2 else .09)) for x in (1, -1) for z in (1, -1) for i in range(n)]
def lukarne(k, p, w=.32, h=.34, t=.42, ry=0, c=KALK, S=SCHI, g=None, gross=False, laden_=False):
    """Steinernes Dachfenster der Loire-Schlösser: Pilaster, Kreuzstock, Giebel mit Fialen; p = Mitte unten der Vorderseite, läuft um t ins Dach zurück"""
    g = g or w * .85
    with k.at(p, ry):
        bx(k, c, (0, 0, -t / 2), (w, h, t)); qd(k, GLOW, (0, .05, .006), (w * .5, h * .74), 'g'); qd(k, KALK2, (0, .05, .011), (.02, h * .74)); qd(k, KALK2, (0, .05 + h * .44, .012), (w * .5, .02)); [pl(k, KALK2, (s * w * .4, 0, 0), (w * .15, h, .025)) for s in (1, -1)]; pl(k, KALK2, (0, h - .03, 0), (w + .06, .05, .05))
        k.add([(-w / 2, h, .02), (w / 2, h, .02), (0, h + g, .02)], [(0, 1, 2)], c, jit=.02); q = w / 2 + .05; [k.add([(e * q, h - .03, .05), (0, h + g + .03, .05), (0, h + g + .03, -t - .12), (e * q, h - .03, -t * .75)], [(0, 3, 2, 1) if e < 0 else (0, 1, 2, 3), ((0, 3, 2, 1) if e < 0 else (0, 1, 2, 3))[::-1]], tint(S[0], (1.1, .92)[e < 0]), jit=.03) for e in (1, -1)]
        [k.beam(KALK2, (e * q, h, .035), (0, h + g + .02, .035), .035, .05, 0) for e in (1, -1)]; [k.cone(KALK2, (e * w * .46, h + .0, .02), .035, .17 if not gross else .24, 4, ph=PI / 4) for e in (1, -1)]; disc(k, T, (0, h + g * .32, .03), g * .17, 8); k.ball(GOLD, (0, h + g + .07, .02), .032, 0)
def kamin28(k, p, h=.9, w=.24, d=None, rauch=True):
    """Hoher Kamin mit Pilastern, Schieferrauten und Gesims"""
    d = d or w * .8
    with k.at(p):
        bx(k, KALK, (0, 0, 0), (w, h, d)); bx(k, KALK2, (0, h * .3, 0), (w + .05, .04, d + .05)); bx(k, KALK2, (0, h - .03, 0), (w + .09, .06, d + .09)); bx(k, KALK, (0, h + .03, 0), (w + .02, .05, d + .02)); y = h * .64; r = w * .28; poly_(k, [(-r, y), (0, y - r * 1.5), (r, y), (0, y + r * 1.5)], SCHI[1], d / 2 + .005); [k.cyl(ROTS, (x, h + .07, 0), w * .15, .1, 6, .85) for x in ((-w * .25, w * .25) if w > .2 else (0,))]; rauch and k.mark('smoke', (0, h + .2, 0))
def rundturm(k, p, r=.42, h=2.2, kh=1.1, n=10, S=SCHI, kranz=True, fens=((0, .45), (0, .75)), band=None, art='fahne', c=KALK, sockel=.22, rows=4, streif=T, ueber=.12):
    """Runder Turm: Sockel, Gurte, Pechnasenkranz, Fenster (Winkel, Höhenanteil), Kegelhelm aus Schiefer"""
    with k.at(p):
        PH, PF = PI / n, math.cos(PI / n)
        lat(k, [(r * 1.16, 0), (r * 1.05, sockel)], KALK3, n, ph=PH); y = h * .5
        if kranz: lat(k, [(r, sockel), (r * .97, h - .5), (r * 1.17, h - .36), (r * 1.17, h)], [c, KALK2, c], n, ph=PH); [k.add([(math.sin(a - .13) * r * 1.0, h - .5, math.cos(a - .13) * r * 1.0), (math.sin(a + .13) * r * 1.0, h - .5, math.cos(a + .13) * r * 1.0), (math.sin(a + .15) * r * 1.19, h - .34, math.cos(a + .15) * r * 1.19), (math.sin(a - .15) * r * 1.19, h - .34, math.cos(a - .15) * r * 1.19)], [(0, 1, 2, 3)], KALKS, jit=.03) for a in [i / n * TAU for i in range(n)]]; R = r * 1.17
        else: lat(k, [(r, sockel), (r * .97, h - .1), (r * 1.09, h - .06), (r * 1.09, h)], [c, KALK2, KALK2], n, ph=PH); R = r * 1.09
        lat(k, [(r * 1.02, y), (r * 1.02, y + .045)], KALK2, n, ph=PH, cap=False); streif and lat(k, [(R * 1.012, h - .12), (R * 1.012, h - .04)], streif, n, ph=PH, cap=False)
        for a, t in fens:
            with k.at((0, 0, 0), round(a / TAU * n) * TAU / n): fen28(k, (0, h * t - .1, r * PF), .13, .24)
        cf(k, S, (0, h, 0), R + ueber, kh, n, rows, band or (lambda i, j: j == 1), PH, None, 1); knauf28(k, (0, h + kh - .03, 0), 1., art)
def krone(k, L, y, n=None, z=0., ry=0):
    """Bleikamm auf dem First: goldene Spitzen, Lilien an den Enden"""
    with k.at((0, y, z), ry): bx(k, BLEI, (0, 0, 0), (L + .06, .05, .1)); n = n or max(2, round(L / .22)); [k.cone(GOLD, (-L / 2 + L * i / n, .04, 0), .024, .1, 4) for i in range(1, n)]; [lilie(k, (s * L / 2, .03, 0), .26, 0, GOLD, True, True) for s in (1, -1)]
def logis(k, p, w, h, d, rh, ry=0, stock=2, nf=4, luk=(), kam=(), tor='rund', tx=0, S=SCHI, band=None, rows=5, e=None, c=KALK, laeden=False, arkaden=0, ecken=True, hinten=True, seiten=True, frei=(), dachf=True, lw=.32, tw=.26, kh=.95):
    """Kalksteinflügel mit steilem Walmdach: Gurtgesimse, Kreuzstockfenster, Lukarnen (x), Kamine (x), First entlang x"""
    with k.at(p, ry):
        bx(k, KALK3, (0, 0, 0), (w + .08, .14, d + .08)); bx(k, c, (0, .14, 0), (w, h - .14, d)); z = d / 2 + .002; q = (h - .14) / stock; [bx(k, KALK2, (0, .14 + q * i - .03, 0), (w + .06, .05, d + .06)) for i in range(1, stock)]; bx(k, KALK2, (0, h - .05, 0), (w + .12, .08, d + .12)); ecken and quader(k, w, h - .2, d, max(4, round(h / .28)), .14)
        e_ = e if e is not None else max(.05, w / 2 - d * .3); wf(k, S, (0, h + .03, 0), w, d, rh, .09, 0, rows, tw, band, None, e_); dachf and krone(k, 2 * e_, h + rh + .05)
        if arkaden: arkade(k, (0, .1, z), w * .94, q + .0, arkaden, 0, c, 0x4a4038, .04)
        for s in range(stock):
            if arkaden and s == 0: continue
            for i in range(nf):
                x = (i - (nf - 1) / 2) * w / nf
                if (s == 0 and tor and abs(x - tx) < .32) or (s, i) in frei: continue
                fen28(k, (x, .14 + q * s + q * .24, z), min(.19, w / nf * .5), q * .52, 0, KALK2, laeden and s > 0, s == stock - 1 and not luk and q > .55)
        if hinten: [fen28(k, ((i - 1) * w / 3, .14 + q * (stock - 1) + q * .24, -z), .17, q * .5, PI) for i in range(3)]
        if seiten: [fen28(k, (s * (w / 2 + .002), .14 + q * j + q * .24, 0), .17, q * .5, s * PI / 2) for s in (1, -1) for j in range(stock)]
        if tor == 'rund': rundtor(k, (tx, 0, z), .34, min(.62, q - .02))
        elif tor == 'spitz': portal28(k, (tx, 0, z), .32, min(.62, q - .05))
        elif tor: tuer28(k, (tx, 0, z), .3, min(.52, q - .08))
        D = d / 2 + .09; [lukarne(k, (x, h + .0, z + .01), lw, .36, .2 + (.36 + lw * .5) * D / rh) for x in luk]
        for x in kam: y0 = h + rh * .35; kamin28(k, (x, y0, -d * .16), rh * .65 + kh * .45, .26)
def giebelhaus(k, p, w, h, d, rh, ry=0, sh=.72, stock=2, nf=3, c=PUTZ, S=SCHI, art='KRK', tor=0, band=RAND, laden_=True, rows=5, vor=.07, ecken=True, erd=KALK, gf=True, F=None, seite=2, laube=False, schild_=None):
    """Bürgerhaus: Erdgeschoss aus Kalkstein, vorkragendes Fachwerk, steiler Schiefergiebel zur Front"""
    with k.at(p, ry):
        bx(k, KALK3, (0, 0, 0), (w + .06, .1, d + .06)); bx(k, erd, (0, .1, 0), (w, sh - .1, d)); ecken and quader(k, w, sh - .12, d, 3, .1); z = d / 2 + .002
        if laube: arkade(k, (0, .08, z), w * .92, sh - .08, laube, 0, erd, 0x4a4038, .035)
        else: tor is not None and rundtor(k, (tor, 0, z), .26, sh - .12); [fen28(k, (x, sh * .36, z), .16, sh * .4, 0, KALK2, laden_) for x in (-w * .28, w * .28) if tor is None or abs(x - tor) > .34]
        W, D = w + 2 * vor, d + 2 * vor; q = (h - sh) / (stock - 1); zz = D / 2
        for s in range(stock - 1):
            y = sh + q * s; bx(k, FAW2, (0, y - .02, 0), (W + .03, .06, D + .03), ohne=()); bx(k, c, (0, y + .04, 0), (W, q - .04, D))
            with k.at((0, y + .03, zz)): fach(k, W, q - .03, nf, F if F is not None else tuple(range(0, nf, 2)) if nf > 2 else tuple(range(nf)), art[s % 2:] + art[:s % 2])
            for e in (1, -1):
                with k.at((e * W / 2, y + .03, 0), e * PI / 2): fach(k, D, q - .03, seite, (0,), 'SK')
            [k.beam(FAW, (x, y - .16, d / 2), (x, y - .01, zz - .02), .045, .045, 0) for x in (-w * .46, w * .46)] if s == 0 else None
        gab(k, (0, h, 0), D, W, rh * .97, c, PI / 2)
        with k.at((0, h, zz)): gfach(k, W, rh * .97)
        rf(k, S, (0, h, 0), D, W, rh, .13, PI / 2, rows, .26, band, FAW2, .12); knauf28(k, (0, h + rh + .08, zz + .08), .8, 'lilie')
        if schild_: k.rod(IRON, (W * .4, sh + .28, zz), (W * .4, sh + .28, zz + .34), .012, 4); bx(k, schild_, (W * .4, sh + .04, zz + .22), (.03, .2, .2), ohne=()); lilie(k, (W * .4 + .02, sh + .06, zz + .22), .16, PI / 2); lilie(k, (W * .4 - .02, sh + .06, zz + .22), .16, -PI / 2)
def laterne28(k, p, r=.3, h=.8, kh=.7, art='lilie', n=8, kuppel=True):
    """Offene Steinlaterne mit Strebepfeilern, Kuppelhaube und goldener Lilie"""
    with k.at(p):
        lat(k, [(r * 1.25, 0), (r * 1.25, .08)], KALK2, n); lat(k, [(r * .55, .08), (r * .55, h)], GLOW, n, cap=False, m='g'); [bx(k, KALK, (math.sin(a) * r * .92, .08, math.cos(a) * r * .92), (.065, h - .08, .065), (0, a, 0)) for a in [i / n * TAU for i in range(n)]]; lat(k, [(r * 1.18, h), (r * 1.24, h + .07)], KALK2, n); [k.cone(KALK2, (math.sin(a) * r * 1.12, h + .06, math.cos(a) * r * 1.12), .035, .15, 4) for a in [i / n * TAU for i in range(0, n, 2)]]
        if kuppel: lat(k, [(r * 1.05, h + .07), (r * .98, h + .07 + kh * .3), (r * .6, h + .07 + kh * .62), (r * .22, h + .07 + kh * .8), (r * .2, h + .07 + kh)], [SCHI[0], T, SCHI[1], KALK2], n, m=None)
        else: cf(k, SCHI, (0, h + .07, 0), r * 1.2, kh, n, 3, lambda i, j: j == 0, 0., None)
        knauf28(k, (0, h + .07 + kh, 0), 1.25, art)
# ====================================================================== Hof und Garten
def lt28(k, p, ry=0, c=T, s=1., hut=KBL, frau=False):
    """Zierfigur mit Barett oder Haube"""
    x, y, z = p
    with k.at(p, ry, s):
        lat(k, [(.1 if frau else .075, 0), (.085, .2), (.055, .35)], [c, c], 6, m=mt(c)); k.ball(0xe8bd9a, (0, .4, 0), .053, 0)
        if frau: k.cone(KREIDE, (0, .42, -.02), .055, .13, 6, (-.35, 0, 0)); qd(k, KREIDE, (0, .05, .096), (.07, .18))
        else: k.cyl(hut, (0, .425, 0), .078, .03, 7, .85, m=mt(hut)); k.cone(KREIDE, (.045, .445, -.02), .014, .11, 3, (-.6, 0, -.3))
def pappel(k, p, s=1.): x, y, z = p; k.cyl(0x6a5236, p, .045 * s, .25 * s, 5, .8); lat(k, [(.06, .18), (.17, .5), (.16, .95), (.07, 1.4), (0, 1.62)], [0x5f8a44, 0x6b9a4c, 0x76a654, 0x82b05c], 6, p, k.R(), s=s, jit=.1)
def apfelbaum(k, p, s=1.):
    with k.at(p, k.R(0, 6), s): k.tube(0x6d5538, [(0, 0, 0), (.03, .28, 0), (0, .5, .02)], [.055, .045, .035], 5); [k.blob(mix(0x6f9f48, 0x8ab85a, k.R()), q, r, 1, .12) for q, r in (((0, .72, 0), (.33, .27, .33)), ((.2, .6, .1), (.2, .17, .2)), ((-.19, .62, -.06), (.2, .18, .2)))]; [k.ball(0xd23a30, (math.sin(a) * .3, .6 + .1 * math.sin(a * 3), math.cos(a) * .3), .034, 0) for a in (.2, 1.2, 2.3, 3.4, 4.4, 5.5)]
def buchs(k, p, s=1., art=0):
    """Formschnitt: Kegel, Kugel oder Säule im Kübel"""
    x, y, z = p; lat(k, [(.08, 0), (.1, .12)], KALK2, 6, p, s=s, cap=0x5a4632)
    if art == 0: k.cone(0x4f7f42, (x, y + .11 * s, z), .13 * s, .42 * s, 7)
    else: k.rod(0x6a5236, (x, y + .1 * s, z), (x, y + .24 * s, z), .015 * s, 4); k.ball(0x4f7f42, (x, y + .33 * s, z), .12 * s, 1, .05)
def parterre(k, p, w, d, ry=0, m2=GOLD):
    """Gartenparterre: niedrige Buchshecken als Rahmen und Raute, Kies, Blüten in den Zwickeln"""
    with k.at(p, ry):
        g = 0x4d7f42; bx(k, KIES, (0, 0, 0), (w, .055, d)); [bx(k, g, (0, .02, e * (d / 2 - .03)), (w, .1, .06)) for e in (1, -1)]; [bx(k, g, (e * (w / 2 - .03), .02, 0), (.06, .1, d - .12)) for e in (1, -1)]; a, b = w / 2 - .07, d / 2 - .07; [k.beam(g, (q * a, .08, 0), (0, .08, e * b), .07, .05, 0) for q in (1, -1) for e in (1, -1)]
        [k.ball(c, (q * a * f, .1, e * b * f), .045, 0) for q in (1, -1) for e in (1, -1) for f, c in ((.72, KREIDE), (.9, T if q * e > 0 else m2))]; k.cone(g, (0, .05, 0), .08, .26, 6)
def reben(k, p, w, n=2, d=.32, ry=0):
    """Weinreben in Reihen an Pfählen mit blauen Trauben"""
    with k.at(p, ry):
        for j in range(n):
            z = (j - (n - 1) / 2) * d; m = max(2, round(w / .28)); [k.rod(FAW3, (-w / 2 + w * i / m, 0, z), (-w / 2 + w * i / m, .42, z), .014, 4) for i in range(m + 1)]; [k.blob(mix(0x6c9a45, 0x8bb255, k.R()), (-w / 2 + w * (i + .5) / m, .3, z), (w / m * .5, .11, .08), 0, .15) for i in range(m)]; [k.cone(WEIN, (-w / 2 + w * (i + .5) / m + .03, .27, z + .075), .032, -.1, 5) for i in range(m)]
def weinfass(k, p, ry=0, s=1.):
    """Liegendes Weinfass auf Böcken, Boden mit Kreidelilie"""
    with k.at(p, ry, s): [bx(k, FAW2, (0, 0, z), (.34, .08, .06)) for z in (-.13, .13)]; k.st.append(k.st[-1] @ Matrix.Translation((0, .22, -.24)) @ Matrix.Rotation(PI / 2, 4, 'X')); lat(k, [(.12, 0), (.155, .12), (.165, .24), (.155, .36), (.12, .48)], [FAW3, 0xa5764a, 0xa5764a, FAW3], 8, cap=0xb98a58); [lat(k, [(.158, y), (.162, y + .035)], IRON, 8, cap=False) for y in (.09, .35)]; k.st.pop(); lilie(k, (0, .15, .245), .14, 0, KREIDE)
def hahn28(k, p, ry=0, s=1.):
    with k.at(p, ry, s): k.blob(0xb5482c, (0, .13, 0), (.05, .06, .085), 0, 0); k.rod(0xe0a040, (0, .15, .05), (0, .25, .08), .032, 5, .7); k.ball(0xe8b04a, (0, .265, .085), .03, 0); k.cone(0xd23028, (0, .28, .08), .02, .05, 3); k.cone(0xe8902c, (0, .262, .11), .011, .035, 3, (PI / 2, 0, 0)); [k.rod(0xe8902c, (e * .02, 0, 0), (e * .02, .08, 0), .007, 3) for e in (1, -1)]; k.add([(0, .16, -.06), (0, .3, -.1), (0, .27, -.19), (0, .15, -.17)], [(0, 1, 2, 3), (3, 2, 1, 0)], 0x2f5a4a, jit=0)
def taubenhaus(k, p, r=.42, h=1.15, kh=.75, S=REET):
    """Rundes Taubenhaus mit Fluglöchern und Tauben"""
    with k.at(p): lat(k, [(r * 1.08, 0), (r, .16)], KALKS, 10); lat(k, [(r, .16), (r * .96, h)], PUTZ if S is REET else KALK, 10); lat(k, [(r * 1.0, h * .5), (r * 1.07, h * .53), (r * 1.0, h * .56)], KALK2, 10, cap=False); [(lambda a: (k.st.append(k.st[-1] @ Matrix.Rotation(a, 4, 'Y')), disc_half(k, DUNK, (0, h * .63, r * .94), .045, 5), k.st.pop()))(a) for a in (.314, -.314, .942, -.942)]; cf(k, S, (0, h, 0), r * 1.2, kh, 10, 3, lambda i, j: j == 0, 0., None); k.ball(GOLD, (0, h + kh + .02, 0), .045, 0); tuer28(k, (0, 0, r * .97), .22, .4, 0, FAW3); [(k.blob(KREIDE, (math.sin(a) * r * 1.08, h * .59, math.cos(a) * r * 1.08), (.03, .03, .05), 0, 0)) for a in (.35, -.9)]
def ziehbr(k, p, s=1., ry=0):
    """Brunnen aus Kalkstein mit Schieferdächlein und Haspel"""
    with k.at(p, ry, s): lat(k, [(.3, 0), (.27, .3), (.31, .32), (.31, .37)], [KALK, KALK2, KALK2], 8, cap=0x3f6f86); [bx(k, FAW, (e * .26, .3, 0), (.05, .55, .05)) for e in (1, -1)]; k.rod(FAW3, (-.28, .68, 0), (.34, .68, 0), .03, 5); k.rod(ROPE, (0, .68, 0), (0, .42, 0), .01, 3); lat(k, [(.045, .32), (.06, .43)], FAW3, 6); rf(k, SCHI, (0, .84, 0), .55, .36, .3, .08, 0, 2, .2, None, None, .05)
def spring28(k, p, s=1.):
    """Schalenbrunnen: achteckiges Becken, zwei Schalen, goldene Lilie"""
    with k.at(p, 0, s): lat(k, [(.56, 0), (.56, .07), (.48, .08), (.5, .27), (.53, .32), (.44, .32), (.43, .25)], [KALK3, KALK3, KALK, KALK2, KALK2, KALK2], 8, ph=PI / 8, cap=0x6fc0d6); lat(k, [(.09, .24), (.06, .5), (.26, .58), (.28, .63)], [KALK2, KALK, KALK2], 8, cap=0x8fd4e4); lat(k, [(.045, .6), (.04, .8), (.13, .86), (.14, .89)], [KALK2, KALK, KALK2], 7, cap=0x8fd4e4); k.rod(GOLD, (0, .87, 0), (0, 1.0, 0), .02, 5); lilie(k, (0, .96, 0), .3, 0, GOLD, True, True); [k.tube(0xcfeef4, [(math.sin(a) * .27, .61, math.cos(a) * .27), (math.sin(a) * .35, .5, math.cos(a) * .35), (math.sin(a) * .37, .27, math.cos(a) * .37)], .012, 3) for a in [i / 6 * TAU for i in range(6)]]
def lilienbeet(k, p, n=5, r=.15):
    """Büschel weißer und blauer Lilien"""
    for i in range(n): a = i * 2.4; q = r * math.sqrt((i + .5) / n); x, z = p[0] + math.sin(a) * q, p[2] + math.cos(a) * q; k.cone(0x6a9848, (x, .03, z), .035, .15, 4); lat(k, [(.012, .15), (.05, .22)], (KREIDE, 0x5a63c8, 0xf0c63a)[i % 3], 5, (x, 0, z), k.R())
def heck(k, a, b, h=.24, w=.12): L = math.dist(a, b); r = math.atan2(-(b[1] - a[1]), b[0] - a[0]); bx(k, 0x568846, ((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), (L, h, w), (0, r, 0))
def bal(k, a, b, h=.3):
    """Balustrade aus Kalkstein"""
    L = math.dist(a, b); r = math.atan2(-(b[1] - a[1]), b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), r): bx(k, KALK2, (0, 0, 0), (L, .06, .13)); bx(k, KALK2, (0, h - .05, 0), (L, .05, .13)); n = max(2, round(L / .14)); [lat(k, [(.02, .05), (.038, .12), (.02, h - .05)], KALK, 5, (-L / 2 + L * (i + .5) / n, 0, 0), cap=False) for i in range(n)]; [bx(k, KALK, (e * L / 2, 0, 0), (.13, h + .06, .15)) for e in (1, -1)]
def zinn28(k, w, d, y, p=(0, 0), s=.17, h=.17, t=.1, c=KALK, seiten='vhlr'):
    """Zinnenkranz auf rechteckigem Bau"""
    for e, (L, D, r) in dict(v=(w, d, 0), h=(w, d, PI), r=(d, w, PI / 2), l=(d, w, -PI / 2)).items():
        if e in seiten:
            with k.at((p[0], y, p[1]), r): n = max(2, round(L / (s * 1.9))); [bx(k, c, (-L / 2 + L * (i + .5) / n, 0, D / 2 - t / 2), (L / n * .56, h, t)) for i in range(n)]
def kanone28(k, p, ry=0, s=1.):
    """Bronzekanone mit Lilie, blaue Lafette"""
    with k.at(p, ry, s): [rad(k, (e * .2, .2, 0), .2, 0, 0, KBL2, .06, KBL) for e in (1, -1)]; k.beam(KBL, (0, .22, .05), (0, .05, -.62), .12, .09, 0); k.rod(BRONZE, (0, .3, -.18), (0, .39, .56), .07, 8, .72); [k.rod(GOLD, (0, .3 + q * .12, -.18 + q), (0, .306 + q * .12, -.13 + q), .074 - q * .012, 8) for q in (.0, .3)]; k.rod(BRONZE, (0, .382, .52), (0, .392, .58), .066, 8); k.ball(BRONZE, (0, .29, -.22), .045, 0)
def nag28(k, p, ry=0, c=0x8a5a34, s=1.):
    """Pferd mit Decke in Spielerfarbe und Goldlilie"""
    nag(k, p, ry, c, s, False)
    with k.at(p, ry, s): [k.add([(e * .135, .27, -.2), (e * .135, .27, .1), (e * .14, .47, .1), (e * .14, .47, -.2)], [(0, 1, 2, 3) if e < 0 else (3, 2, 1, 0)], T, 't') for e in (1, -1)]; [lilie(k, (e * .142, .3, -.05), .15, e * PI / 2) for e in (1, -1)]
# ====================================================================== Haupthallen
def hall_0_28(k):                                                       # Meierhof: langes Fachwerkhaus mit Reetdach und Lilienfirst, Taubenhaus, Backofen, Apfelbäume, Gemüse, Hahn
    bod(k, 5.85, 5.85, GRAS); pfl(k, (0, 0, .3), 1.5, 1.1, HOF, KIES, .4); kate(k, (.1, 0, -1.3), 3.3, 1.42, 1.5, 1.05, 0, False, .24, REET, 7, (1, 5), 'KSRKRSK', 0, .13, RAND, 5, True)
    with k.at((.1, .27, -.72)): bx(k, PUTZ, (0, 1.0, -.1), (.85, .4, .7)); gab(k, (0, 1.4, -.1), .72, .85, .62, PUTZ, PI / 2); rf(k, REET, (0, 1.4, -.12), .74, .85, .62, .12, PI / 2, 3, .3, None, FAW2, .06); [pl(k, FAW, (x, 1.0, .25), (.05, .4, .025)) for x in (-.4, .4)]; pl(k, FAW, (0, 1.38, .25), (.85, .05, .03)); fen28(k, (0, 1.12, .25), .22, .2, 0, FAW); lilie(k, (0, 1.5, .28), .3, 0, GOLD, True)
    essek(k, (1.35, 2.0, -1.55), 1.0, .32); taubenhaus(k, (-2.0, 0, .75), .5, 1.25, .85); ziehbr(k, (1.35, 0, .75), 1.05, .2)
    with k.at((2.25, 0, -.35), -PI / 2 + .25): bx(k, KALKS, (0, 0, 0), (.75, .3, .7)); k.blob(PUTZ, (0, .32, 0), (.36, .34, .33), 1, .03); qd(k, 0x2b1f16, (0, .32, .345), (.24, .2)); qd(k, 0xff9a3c, (0, .33, .35), (.17, .11), 'g'); bx(k, KALKS, (0, .55, -.2), (.18, .45, .18)); k.mark('smoke', (0, 1.05, -.2)); k.mark('fire', (0, .4, .3))
    apfelbaum(k, (-2.3, 0, -1.9), 1.35); apfelbaum(k, (2.35, 0, -2.1), 1.3); apfelbaum(k, (2.2, 0, 1.9), 1.1); beet(k, (-1.75, 0, 2.1), 1.2, .7, 5, 0, (0x7fae4a, 0xe07a2f, 0x5f9440, WEIN), FAW3); zaun27(k, (-2.55, 1.55), (-2.55, 2.55)); zaun27(k, (-2.55, 2.6), (-.85, 2.6)); zaun27(k, (.9, 2.62), (2.5, 2.4))
    hahn28(k, (-.6, 0, 1.6), .6); [k.blob(0xe9dfcf, (x, .08, z), (.05, .055, .075), 0, .05) for x, z in ((-.35, 1.75), (-.85, 1.9))]; [gans(k, (x, 0, z), r) for x, z, r in ((.75, 1.75, -.7), (1.0, 1.95, .4))]; lt28(k, (-.95, 0, .85), .8, T, 1., KBL, True); lt28(k, (.6, 0, 1.15), -.5, KBL, 1., T); [fahne28(k, (e * .92, 0, .1) if e < 0 else (1.05, 0, .1), 1.95) for e in (-1, 1)]; [lilienbeet(k, (x, 0, z)) for x, z in ((-.95, -.35), (.55, 2.3))]; k.mark('spots', (0, 0, 2.15), PI)
def hall_1_28(k):                                                       # Herrenhaus (Manoir): Kalksteinstock mit Fachwerk darüber, Treppenturm, steinerner Flügel mit Lukarnen, Weinreben, Brunnen
    bod(k, 5.85, 5.85, mix(GRAS, KIES, .35)); pfl(k, (.1, 0, .85), 3.2, 2.4, HOF, KIES, .42); logis(k, (1.2, 0, -1.45), 2.6, 1.55, 1.7, 1.35, 0, 2, 4, (-.55, .55), (.75,), 'spitz', -.65, SCHI, None, 6, None, KALK, True)
    giebelhaus(k, (-1.45, 0, -1.2), 1.75, 1.75, 1.95, 1.35, 0, .8, 2, 4, PUTZ, SCHI, 'KRRK', 0, RAND, True, 6)
    rundturm(k, (-.25, 0, -.35), .46, 2.55, 1.5, 10, SCHI, False, ((0, .28), (.3, .55), (-.2, .82)), lambda i, j: j == 1, 'lilie', KALK, .22, 5); portal28(k, (-.25, 0, .115), .26, .48, 0, T); wappen28(k, (-.25, .82, .135), .28)
    ziehbr(k, (1.55, 0, .75), 1.1, .25); reben(k, (-1.75, 0, 1.9), 1.5, 2, .42); weinfass(k, (-2.35, 0, .5), .5, 1.1); weinfass(k, (-1.95, 0, .72), .35, 1.); bar(k, (-2.5, 0, 1.0)); heck(k, (.85, 2.6), (2.45, 2.6)); heck(k, (2.5, 2.5), (2.5, 1.1)); parterre(k, (1.7, 0, 2.0), 1.2, .75); [pappel(k, (x, 0, z), s) for x, z, s in ((-2.55, -2.2, 1.45), (-2.6, -.4, 1.05), (2.62, -.2, 1.2))]
    nag28(k, (-.05, 0, 1.55), .7, 0x6a4430, .95); lt28(k, (.35, 0, 1.35), -.8); lt28(k, (.75, 0, 1.1), 2.2, WEIN, 1., KBL, True); hahn28(k, (.35, 0, 2.35), -.8); [fahne28(k, (x, 0, z), 2.0) for x, z in ((-.85, .55), (2.45, .35))]; k.mark('spots', (-.2, 0, 2.7), PI)
def hall_2_28(k):                                                       # Stadtschloss der Renaissance: Mittelpavillon mit Laterne, Arkadenflügel, runde Ecktürme, Schalenbrunnen, Parterres
    bod(k, 5.9, 5.9, KIES); pfl(k, (0, 0, .7), 4.2, 1.5, KALK2, HOF, .46)
    logis(k, (0, 0, -1.5), 4.3, 1.65, 1.7, 1.25, 0, 2, 8, (-1.5, -.95, .95, 1.5), (-1.22, 1.22), None, 0, SCHI, None, 6, 1.75, KALK, False, 9, True, True, True, ((1, 3), (1, 4)), True, .3)
    for e in (1, -1): rundturm(k, (e * 2.2, 0, -.75), .5, 2.2, 1.5, 12, SCHI, True, ((0, .22), (0, .58), (e * .9, .58)), lambda i, j: j == 1, 'fahne', KALK, .22, 5)
    with k.at((0, 0, -.95)):                                            # Mittelpavillon
        w, d, h = 1.35, 1.35, 2.35; bx(k, KALK3, (0, 0, 0), (w + .1, .14, d + .1)); bx(k, KALK, (0, .14, 0), (w, h - .14, d)); z = d / 2 + .002; [bx(k, KALK2, (0, y, 0), (w + .08, .06, d + .08)) for y in (.86, 1.6)]; bx(k, KALK2, (0, h - .06, 0), (w + .16, .1, d + .16)); [pl(k, KALK2, (x, y, z), (.1, .62, .035)) for x in (-.58, -.3, .3, .58) for y in (.95, 1.69)]
        portal28(k, (0, 0, z), .44, .68, 0, FAW3, KALK2, 2); [gfen(k, (s * .47, .22, z), .13, .46) for s in (1, -1)]; fen28(k, (0, .98, z), .3, .5, 0, KALK2); wappen28(k, (0, 1.96, z + .01), .52); [behang28(k, (s * .445, 1.5, z), .16, .5) for s in (1, -1)]; [fen28(k, (s * .445, 1.75, z), .13, .4) for s in (1, -1)]; [fen28(k, (s * (w / 2 + .002), 1.75, .3), .15, .4, s * PI / 2) for s in (1, -1)]
        wf(k, SCHI, (0, h + .06, 0), w, d, 1.25, .12, 0, 6, .26, lambda u, i, j: i == 1, None, .3); lukarne(k, (0, h + .03, z + .01), .44, .44, .7, 0, KALK, SCHI, .42, True); laterne28(k, (0, h + 1.2, 0), .27, .62, .6)
    spring28(k, (0, 0, 1.25), 1.05); [parterre(k, (e * 1.85, 0, 1.75), 1.35, 1.25) for e in (1, -1)]; [buchs(k, (e * x, 0, z), 1.05, a) for e in (1, -1) for x, z, a in ((.95, .55, 0), (.95, 2.45, 1), (2.7, .75, 0))]; [bal(k, (e * .75, 2.7), (e * 2.4, 2.7)) for e in (1, -1)]; [fahne28(k, (e * .98, 0, .15), 2.2, .62, .46, .01 if e < 0 else PI) for e in (1, -1)]
    [lt28(k, (x, 0, z), r, c, 1., h_, f) for x, z, r, c, h_, f in ((-.85, 1.65, .8, T, KBL, False), (-.98, 1.9, 2.4, KBL, KBL, True), (.75, 1.95, -.9, WEIN, T, False))]; [lampost(k, (e * .6, 0, 2.62), .85, IRON, 1.15) for e in (1, -1)]; k.mark('spots', (0, 0, 2.85), PI)
# ====================================================================== Wohnhäuser
def fhome_28_0(k):                                                      # Normannische Kate: Reetdach mit Lilienfirst, Backhaus, Apfelbaum, Hühner
    bod(k, 2.85, 2.85, GRAS); kate(k, (-.12, 0, -.5), 1.85, .98, 1.1, .8, 0, False, .14, REET, 5, (1, 3), 'KRRRK', .0, .12, RAND, 4); essek(k, (.6, 1.1, -.72), .8); apfelbaum(k, (1.0, 0, .55), .85); hahn28(k, (-.3, 0, .75), .8); k.blob(0xe9dfcf, (.05, .08, .95), (.05, .055, .075), 0, .05); beet(k, (-.85, 0, .85), .65, .5, 4, 0, (0x7fae4a, 0xe07a2f, 0x5f9440), FAW3); lilienbeet(k, (.35, 0, .3), 4, .12); zaun27(k, (-1.25, 1.22), (-.35, 1.24)); lt28(k, (.35, 0, .85), -.4, T, .95, KBL, True)
def fhome_28_0_b(k):                                                    # Giebelkate mit Holzlager und Bienenkörben
    bod(k, 2.85, 2.85, GRAS); kate(k, (-.3, 0, -.4), 1.3, .85, 1.5, 1.0, 0, True, .16, REET, 4, (3,), 'SKRR', -.28, .2, RAND, 4, seite=3); essek(k, (.15, 1.2, -.8), .8, .22); holzbeige(k, (.72, 0, -.45), .9, PI / 2, 4); bienen(k, (.88, 0, .55), .95, -.4); pappel(k, (1.15, 0, -1.0), .95); fahne28(k, (-1.18, 0, .55), 1.4, .42, .3, .01); gans(k, (.35, 0, .95), .8, .9); gans(k, (.6, 0, 1.1), -.4, .9); lilienbeet(k, (-.85, 0, .85), 5, .14); pfl(k, (-.55, 0, .75), .4, .6, HOF, KIES, .3)
def fhome_28_0_c(k):                                                    # Bretonische Steinkate: Bruchstein, weiße Fensterrahmen, Taubenhäuschen
    bod(k, 2.85, 2.85, GRAS)
    with k.at((-.3, 0, -.45)):
        w, h, d, rh = 1.6, 1.02, 1.1, .78; bruch(k, (0, 0, 0), w, h, d, 0, 0xa79c8a, 24, .15); gab(k, (0, h, 0), w, d, rh * .97, 0xa79c8a); rf(k, REET, (0, h, 0), w, d, rh, .1, 0, 4, .3, RAND, None, .06); lilienfirst(k, w + .1, h + rh + .08, 5); tuer28(k, (-.1, 0, d / 2 + .01), .28, .5, 0, T, KALK); [fen28(k, (x, .3, d / 2 + .01), .18, .24, 0, KALK, True) for x in (-.55, .42)]; [bx(k, 0xa79c8a, (s * (w / 2 - .1), h + rh * .7, 0), (.24, .55, .3)) for s in (1, -1)]; [bx(k, KALK2, (s * (w / 2 - .1), h + rh * .7 + .53, 0), (.3, .05, .36)) for s in (1, -1)]; [bx(k, DUNK, (s * (w / 2 - .1), h + rh * .7 + .58, 0), (.14, .012, .2)) for s in (1, -1)]; k.mark('smoke', (w / 2 - .1, 2.2, 0))
    taubenhaus(k, (.92, 0, .15), .3, .9, .55); beet(k, (-.75, 0, .85), .7, .45, 4, 0, (0x7fae4a, 0xf2b705, 0x5f9440), KALK3); weinfass(k, (.25, 0, .65), .3, .8); lt28(k, (.2, 0, 1.1), .4, KBL); mauer_ = bruch(k, (-1.25, 0, .35), .14, .28, 1.2, 0, 0xa79c8a, 6); lilienbeet(k, (.85, 0, .95), 4)
def fhome_28_1(k):                                                      # Winzerhaus: Kalksteinstock, vorkragendes Fachwerk, Reben, Fässer
    bod(k, 2.9, 2.9, mix(GRAS, KIES, .3)); giebelhaus(k, (-.28, 0, -.48), 1.5, 1.42, 1.5, 1.1, 0, .72, 2, 4, PUTZ, SCHI, 'KRRK', -.3, RAND, True, 5); kamin28(k, (.12, 1.75, -.85), .8, .2); reben(k, (.62, 0, 1.0), 1.0, 1, .3); weinfass(k, (.9, 0, .1), -.5, .95); weinfass(k, (1.02, 0, -.35), -.4, .95); sck(k, (.68, 0, .42), .8); lt28(k, (-.15, 0, .75), .5, T); beet(k, (-.95, 0, .85), .55, .4, 3, 0, (KREIDE, 0x7fae4a, 0x5a63c8), KALK3); pappel(k, (1.2, 0, -1.1), .95)
def fhome_28_1_b(k):                                                    # Turmhaus: Traufseite mit Lukarnen, runder Treppenturm
    bod(k, 2.9, 2.9, mix(GRAS, KIES, .3)); logis(k, (.12, 0, -.55), 1.95, 1.15, 1.25, 1.0, 0, 2, 3, (.12, .62), (.75,), 'rund', .1, SCHI, None, 5, None, KALK, False, 0, True, True, True, (), False, .28); rundturm(k, (-.8, 0, .02), .34, 1.75, 1.05, 10, SCHI, False, ((.2, .4), (0, .78)), None, 'fahne'); ziehbr(k, (.8, 0, .85), .72, .2); buchs(k, (-.25, 0, .4), .8); buchs(k, (.45, 0, .4), .8); lilienbeet(k, (-.75, 0, .95), 6, .16); lt28(k, (.15, 0, .95), -.3, WEIN, 1., KBL, True); heck(k, (-1.2, 1.22), (-.35, 1.22))
def fhome_28_1_c(k):                                                    # Elsässer Hof: Winkelbau aus Fachwerk mit Biberschwanzdach, Laube, Storchennest
    bod(k, 2.9, 2.9, mix(GRAS, KIES, .3)); kate(k, (.38, 0, -.7), 1.5, 1.32, 1.0, .75, 0, False, .3, BIB, 4, (1, 2), 'KRRK', None, .1, RAND, 4, False, 0xe9c49a); kate(k, (-.6, 0, -.3), 1.05, 1.3, 1.6, .95, 0, True, .35, BIB, 3, (0, 2), 'RKR', 0, .16, RAND, 5, False, 0xf0dcc0, seite=3)
    with k.at((.42, 0, -.19)): bx(k, FAW2, (0, .62, .16), (1.05, .05, .34), ohne=()); [bx(k, FAW, (x, 0, .3), (.05, 1.15, .05)) for x in (-.48, 0, .48)]; [pl(k, FAW3 if i % 3 else T, (-.48 + .96 * (i + .5) / 9, .67, .31), (.075, .2, .02)) for i in range(9)]; bx(k, FAW, (0, .87, .32), (1.05, .04, .05)); tuer28(k, (0, 0, .03), .26, .48)
    nest(k, (-.6, 2.28, -.75), 0, .75); weinfass(k, (.95, 0, .55), -.3, .9); beet(k, (.15, 0, .95), .7, .3, 4, 0, (0xd23a3f, 0x7fae4a, KREIDE), FAW3); hahn28(k, (-.55, 0, 1.0), 1.); lt28(k, (.55, 0, .55), .4)
def fhome_28_2(k):                                                      # Stadtpalais (Hôtel): Kalkstein, Arkade, Lukarnen, Eckpavillon
    bod(k, 2.95, 2.95, KIES); pfl(k, (0, 0, .95), 2.4, .8, KALK2, HOF, .38); logis(k, (.43, 0, -.52), 1.62, 1.75, 1.3, 1.05, 0, 2, 3, (-.42, .06, .54), (.3,), None, 0, SCHI, None, 5, None, KALK, False, 3, True, True, True, (), False, .28, .24)
    with k.at((-.85, 0, -.28)): bx(k, KALK3, (0, 0, 0), (.88, .14, 1.13)); bx(k, KALK, (0, .14, 0), (.8, 2.05, 1.05)); [bx(k, KALK2, (0, y, 0), (.88, .06, 1.13)) for y in (.95, 1.55, 2.14)]; rundtor(k, (0, 0, .527), .32, .68); [fen28(k, (0, y, .527), .22, .36) for y in (1.06, 1.66)]; [fen28(k, (-.402, y, 0), .18, .34, -PI / 2) for y in (.4, 1.06, 1.66)]; wf(k, SCHI, (0, 2.22, 0), .8, 1.05, .95, .1, 0, 5, .24, lambda u, i, j: i == 1, None, .12); knauf28(k, (0, 3.15, 0), 1.1, 'lilie')
    [buchs(k, (x, 0, .72), .85, a) for x, a in ((-.42, 0), (1.2, 0))]; parterre(k, (.55, 0, .95), .95, .55); lt28(k, (-.55, 0, 1.0), .5); lt28(k, (-.35, 0, 1.1), -.8, KBL, 1., T, True); fahne28(k, (1.28, 0, .35), 1.6, .42, .34, PI)
def fhome_28_2_b(k):                                                    # Bürgerhaus der Loire: hoher Fachwerkgiebel in drei Stöcken über Steinlaube, Erkerturm
    bod(k, 2.95, 2.95, KIES); pfl(k, (0, 0, .95), 2.4, .8, KALK2, HOF, .38); giebelhaus(k, (-.2, 0, -.5), 1.6, 2.15, 1.5, 1.15, 0, .78, 3, 4, PUTZ, SCHI, 'KRRK', None, RAND, False, 6, .06, True, KALK, True, None, 2, 3)
    with k.at((.72, 0, .32)): lat(k, [(.05, .62), (.29, .84), (.29, 2.1), (.33, 2.15)], [KALK2, KALK, KALK2], 8, cap=False); [fen28(k, (math.sin(a) * .275, y, math.cos(a) * .275), .13, .28, a) for a in (0, .785, 1.57) for y in (1.0, 1.58)]; lat(k, [(.3, 1.45), (.3, 1.5)], T, 8, cap=False); cf(k, SCHI, (0, 2.15, 0), .42, .95, 8, 4, lambda i, j: j == 1, 0., None); knauf28(k, (0, 3.08, 0), 1.)
    kamin28(k, (.1, 2.55, -.85), .85, .2); awn(k, (-.45, .82, .28), .9, .4, .14, 5, T, KREIDE); bx(k, FAW3, (-.45, .24, .52), (.8, .05, .28)); [bx(k, FAW2, (-.45 + x, 0, .52), (.05, .24, .24)) for x in (-.34, .34)]; [k.rod(0xd9a55a, (-.75 + i * .13, .33, .42), (-.72 + i * .13, .33, .62), .035, 5) for i in range(5)]; lt28(k, (-.2, 0, .95), PI, KBL, 1., T, True); lt28(k, (.75, 0, .85), -.6); buchs(k, (1.2, 0, .9), .8, 1); lampost(k, (-1.15, 0, .95), .8, IRON, 1.)
def fhome_28_2_c(k):                                                    # Ziegel und Kalkstein (Louis XIII.): Backsteinfelder mit weißen Quaderketten, Gartenhof
    bod(k, 2.95, 2.95, KIES); w, d, h = 2.0, 1.35, 1.75
    with k.at((0, 0, -.5)):
        logis(k, (0, 0, 0), w, h, d, 1.1, 0, 2, 3, (-.62, 0, .62), (-.35, .8), 'rund', 0, SCHI, lambda u, i, j: i == 1 and j != 1, 5, None, 0xb8664c, True, 0, False, True, True, (), True, .3, .24); quader(k, w, h - .2, d, 7, .14, KREIDE); [pl(k, KREIDE, (x, .14 + i * .22, d / 2), (.1 if i % 2 else .16, .15, .02)) for x in (-.33, .33) for i in range(7)]
    parterre(k, (-.72, 0, .85), .85, .65); parterre(k, (.72, 0, .85), .85, .65); [buchs(k, (x, 0, .4), .8) for x in (-.3, .3)]; bal(k, (-1.2, 1.25), (-.35, 1.25), .22); bal(k, (.35, 1.25), (1.2, 1.25), .22); lt28(k, (.05, 0, .85), .2, KBL); fahne28(k, (-1.28, 0, .1), 1.6, .42, .34, .01)
# ====================================================================== Volksbau
def uniq_28(k):                                                         # Königsschloss: Donjon mit vier runden Türmen, Dachwald aus Laternen, Kaminen und Lukarnen, große Mittellaterne mit Goldlilie, Wassergraben mit Brücke
    bod(k, 4.45, 4.45, KIES); wasser(k, (0, 0, 1.12), 3.95, .56, 0x4a93b4, 0x8accdf); [bx(k, KALK2, (0, 0, 1.12 + e * .32), (4.05, .14, .09)) for e in (1, -1)]; [bx(k, KALK2, (e * 2.0, 0, 1.12), (.09, .14, .6)) for e in (1, -1)]
    with k.at((0, 0, -.68)):
        w, d, h = 2.1, 1.85, 1.75; bx(k, KALK3, (0, 0, 0), (w + .1, .2, d + .1)); bx(k, KALK, (0, .2, 0), (w, h - .2, d)); z = d / 2 + .002; [bx(k, KALK2, (0, y, 0), (w + .06, .05, d + .06)) for y in (.92,)]; bx(k, KALK2, (0, h - .05, 0), (w + .12, .09, d + .12))
        [pl(k, KALK2, (x, .2, z), (.07, h - .25, .03)) for x in (-.62, -.27, .27, .62)]; [fen28(k, (e * .44, y, z), .17, .4) for e in (1, -1) for y in (.36, 1.12)]; portal28(k, (0, 0, z), .34, .64, 0, FAW3, KALK2, 1); fen28(k, (0, 1.1, z), .22, .44); [fen28(k, (e * (w / 2 + .002), y, 0), .17, .4, e * PI / 2) for e in (1, -1) for y in (.36, 1.12)]; [fen28(k, (x, 1.12, -z), .17, .4, PI) for x in (-.4, .4)]
        wf(k, SCHI, (0, h + .04, 0), w, d, 1.1, .08, 0, 5, .26, None, None, .4); zinn28(k, w + .1, d + .1, h + .02, (0, 0), .2, .1, .05, KALK2, 'v'); lukarne(k, (0, h + .02, z + .02), .46, .5, .75, 0, KALK, SCHI, .44, True); [lukarne(k, (e * .52, h + .02, z + .01), .28, .36, .6, 0) for e in (1, -1)]
        [kamin28(k, (x, h + .45, zz), .95 if zz < 0 else .75, .22, None, i < 2) for i, (x, zz) in enumerate(((-.62, -.3), (.62, -.3), (-.42, .3), (.42, .3)))]
        laterne28(k, (0, h + .95, 0), .36, .8, .62, None); laterne28(k, (0, h + .95 + .8 + .07 + .5, 0), .18, .42, .34, 'lilie', 6)
        for x, zz in ((-1.12, .82), (1.12, .82), (-1.12, -.82), (1.12, -.82)):
            with k.at((x, 0, zz)): rundturm(k, (0, 0, 0), .5, 1.95, 1.2, 12, SCHI, False, ((0, .3), (0, .72), (PI / 2 * (1 if x > 0 else -1), .72)) if zz > 0 else ((PI / 2 * (1 if x > 0 else -1), .72),), lambda i, j: j == 1, None, KALK, .24, 5, T, .1)
            laterne28(k, (x, 3.02, zz), .15, .3, .24, 'lilie' if zz > 0 else 'fahne', 6); zz > 0 and [lukarne(k, (x + math.sin(a) * .5, 1.95, zz + math.cos(a) * .5), .24, .26, .28, a) for a in (0,)]
    bx(k, KALK2, (0, .1, 1.12), (.62, .07, .82)); [(bx(k, KALK, (e * .29, .16, 1.12), (.07, .13, .82)), [bx(k, KALK2, (e * .29, .1, 1.12 + q * .4), (.14, .32, .14)) for q in (1, -1)], [k.ball(GOLD, (e * .29, .45, 1.12 + q * .4), .045, 0) for q in (1, -1)]) for e in (1, -1)]; pl(k, 0x35302a, (0, .0, 1.41), (.4, .1, .01))
    parterre(k, (-1.3, 0, 1.82), 1.1, .5); parterre(k, (1.3, 0, 1.82), 1.1, .5); [fahne28(k, (e * .5, 0, 1.72), 1.35, .44, .34, .01 if e < 0 else PI) for e in (1, -1)]; nag28(k, (.12, 0, 1.8), 2.6, 0xe8e2d6, .85); k.mark('spots', (0, 0, 2.1), PI)
# ====================================================================== Höfe
def quintaine(k, p, ry=0, s=1.):
    """Stechpuppe: Drehkreuz mit Schild und Sandsack"""
    with k.at(p, ry, s): bx(k, FAW2, (0, 0, 0), (.5, .07, .09)); bx(k, FAW2, (0, 0, 0), (.09, .07, .5)); k.rod(FAW, (0, 0, 0), (0, .85, 0), .04, 6); k.beam(FAW3, (-.42, .8, 0), (.42, .8, 0), .05, .05, 0); k.ball(PUTZ, (0, 1.0, 0), .08, 0); lat(k, [(.1, .82), (.07, .95)], T, 6, cap=True); k.cone(STEEL, (0, 1.04, 0), .09, .1, 7); wappen28(k, (-.38, .74, .04), .3); k.rod(ROPE, (.4, .8, 0), (.4, .6, 0), .01, 3); sck(k, (.4, .38, 0), .75)
def waffen28(k, p, ry=0, n=5, w=.8):
    """Gestell mit Glefen und Lanzen"""
    with k.at(p, ry):
        [k.beam(FAW2, (q * w / 2, 0, e * .14), (q * w / 2, .62, 0), .05, .05, 0) for q in (1, -1) for e in (1, -1)]; bx(k, FAW3, (0, .57, 0), (w + .12, .06, .06))
        for i in range(n):
            x = -w / 2 + w * (i + .5) / n; h = 1.35 if i % 2 else 1.15; k.rod(FAW3 if i % 2 else KBL, (x, .02, .14), (x, h, -.1), .016, 4)
            if i % 2: k.cone(STEEL, (x, h - .01, -.1), .024, .12, 4); k.add([(x, h - .04, -.09), (x + .2, h - .08, -.09), (x, h - .16, -.07)], [(0, 1, 2), (2, 1, 0)], T, 't', jit=0)
            else: k.add([(x - .02, h - .02, -.1), (x + .05, h - .0, -.1), (x + .075, h + .14, -.115), (x - .01, h + .3, -.13)], [(0, 1, 2, 3), (3, 2, 1, 0)], STEEL, jit=.02)
def n28_barracks_0(k):                                                  # Lager der Gendarmen: Fachwerkhalle, Stechpuppe, Zelt mit Lilien, Waffengestell
    bod(k, 4.45, 4.45, GRAS); kate(k, (-.35, 0, -1.2), 2.6, 1.25, 1.35, .95, 0, False, .22, REET, 6, (1, 4), 'KSRRSK', 0, .12, RAND, 5); quintaine(k, (.95, 0, .85), -.35, 1.05); puppe27(k, (-.55, 0, 1.65)); waffen28(k, (-1.65, 0, .35), PI / 2 - .3, 6, 1.0)
    with k.at((1.55, 0, -.75)): n = 8; [k.add([(math.sin(a) * .52, 0, math.cos(a) * .52), (math.sin(b) * .52, 0, math.cos(b) * .52), (math.sin(b) * .5, .62, math.cos(b) * .5), (math.sin(a) * .5, .62, math.cos(a) * .5)], [(0, 1, 2, 3)], c, mt(c), jit=.02) or k.add([(math.sin(a) * .56, .6, math.cos(a) * .56), (math.sin(b) * .56, .6, math.cos(b) * .56), (0, 1.35, 0)], [(0, 1, 2)], c2, mt(c2), jit=.02) for i in range(n) for a, b, c, c2 in ((i / n * TAU - PI / n, (i + 1) / n * TAU - PI / n, (T, KREIDE)[i % 2], (KREIDE, T)[i % 2]),)]; lat(k, [(.565, .55), (.565, .62)], GOLD, 8, ph=PI / 8, cap=False); qd(k, KBL2, (0, 0, .49), (.2, .5)); knauf28(k, (0, 1.32, 0), 1.1, 'lilie')
    [fahne28(k, (x, 0, z), 1.9, .55, .42, r) for x, z, r in ((-2.0, -.3, .01), (2.0, .35, PI))]; nag28(k, (.15, 0, .35), 1.9, 0x5a3c28); lt28(k, (-.95, 0, .9), .6, T, 1.05); apfelbaum(k, (-1.85, 0, -1.75), .95); k.mark('spots', (0, 0, 1.5), PI)
def n28_barracks_1(k):                                                  # Gardekaserne der Musketiere: Torbau mit Schieferhelm, zwei Flügel, Kanone, Fechtplatz
    bod(k, 4.45, 4.45, KIES); pfl(k, (0, 0, .65), 3.4, 1.7, KALK2, HOF, .44); logis(k, (0, 0, -1.25), 3.7, 1.35, 1.3, 1.0, 0, 2, 7, (-1.45, -.9, .9, 1.45), (-1.15,), None, 0, SCHI, None, 5, 1.55, KALK, True, 0, True, True, True, ((0, 3), (1, 3), (0, 2), (0, 4), (1, 1), (1, 5)), False, .28)
    with k.at((0, 0, -1.0)): w, d, h = 1.15, 1.3, 2.0; bx(k, KALK3, (0, 0, 0), (w + .08, .14, d + .08)); bx(k, KALK, (0, .14, 0), (w, h - .14, d)); quader(k, w, h - .2, d, 7, .14); portal28(k, (0, 0, d / 2), .5, .8, 0, FAW3, KALK2, 2); wappen28(k, (0, 1.38, d / 2 + .01), .5); bx(k, KALK2, (0, h - .06, 0), (w + .14, .1, d + .14)); zinn28(k, w + .1, d + .1, h + .03, (0, 0), .16, .14, .09); wf(k, SCHI, (0, h + .06, 0), w - .16, d - .16, 1.1, .02, 0, 5, .24, lambda u, i, j: i == 1, None, .15); knauf28(k, (0, h + 1.12, 0), 1.2, 'fahne'); [rundturm(k, (e * w / 2, 0, d / 2), .2, 2.1, .7, 8, SCHI, False, ((0, .7),), lambda i, j: False, None, KALK, .2, 3, None, .07) for e in (1, -1)]
    [behang28(k, (e * 1.06, 1.28, -.59), .3, .56) for e in (1, -1)]; kanone28(k, (1.45, 0, .55), -.35, 1.1); [k.ball(IRON, (1.85 + (i % 2) * .12, .06 + (i // 2) * .1, 1.0), .06, 0) for i in range(3)]; waffen28(k, (-1.7, 0, .5), PI / 2 - .2, 6, 1.0); quintaine(k, (-1.1, 0, 1.55), .3); [fahne28(k, (x, 0, 1.45), 1.95, .56, .42, r) for x, r in ((-2.0, .01), (2.0, PI))]; [lt28(k, (x, 0, z), r, c, 1., T) for x, z, r, c in ((.35, .65, 1.6, KBL), (.75, .75, -1.6, KBL))]; [k.rod(STEEL, (a, .24, .7), (b, .4, .7), .008, 3) for a, b in ((.43, .62), (.67, .5))]; k.mark('spots', (0, 0, 1.4), PI)
def scheibe28(k, p, ry=0, s=1.):
    with k.at(p, ry, s): [k.beam(FAW, (x, 0, .1), (x * .4, 1.05, -.05), .05, .05, 0) for x in (-.3, .3)]; k.beam(FAW, (0, 0, -.4), (0, 1.0, -.08), .05, .05, 0); k.st.append(k.st[-1] @ Matrix.Translation((0, .58, .07)) @ Matrix.Rotation(-.12, 4, 'X')); rng(k, STRAW, (0, 0, -.06), .34, .07, 12); [disc(k, c, (0, 0, .016 + i * .008), r, 12) for i, (c, r) in enumerate(((KREIDE, .3), (T, .22), (GOLD, .13), (KBL, .06)))]; k.st.pop()
def n28_range_0(k):                                                     # Schützenwiese der Armbrustgilde: Fachwerkhütte, Scheiben, Papagei auf der Stange
    bod(k, 4.45, 4.45, GRAS); kate(k, (-1.0, 0, -1.2), 1.7, 1.1, 1.25, .9, 0, True, .2, REET, 5, (1, 3), 'KRRRK', 0, .13, RAND, 5); [scheibe28(k, (x, 0, -1.35), 0, 1.1) for x in (.65, 1.55)]; bx(k, 0x86995a, (1.1, 0, -1.85), (2.0, .55, .4)); papagei(k, (1.95, 0, .3)); zaun27(k, (.1, .55), (1.75, .55)); stand_(k, (-.75, 0, .45), .2, 1., 'bow', 4, FAW3); hayb(k, (-1.85, 0, .2), .3); hayb(k, (-1.7, 0, .6), -.2); lt28(k, (.75, 0, 1.0), PI, T); lt28(k, (1.2, 0, 1.1), PI, KBL, 1., T); weinfass(k, (-1.6, 0, 1.4), .5, 1.); [fahne28(k, (x, 0, z), 1.85, .52, .4, r) for x, z, r in ((-2.05, -.45, .01),)]; apfelbaum(k, (-1.95, 0, -1.95), .8); k.mark('spots', (0, 0, 1.95), PI)
def papagei(k, p): x, y, z = p; k.rod(FAW, p, (x, y + 2.1, z), .035, 6, .7); k.blob(0x3f9a4a, (x, y + 2.18, z), (.05, .06, .08), 0, 0); k.ball(0xd23a30, (x, y + 2.26, z + .05), .035, 0); k.add([(x, y + 2.17, z - .06), (x + .02, y + 2.05, z - .2), (x - .02, y + 2.05, z - .2)], [(0, 1, 2), (2, 1, 0)], 0x2f55c8, jit=0)
def n28_range_1(k):                                                     # Schützenhaus: Kalksteinbau mit Schießlaube, Treppenturm, Scheibenstand vor der Mauer
    bod(k, 4.45, 4.45, mix(GRAS, KIES, .5)); pfl(k, (-.6, 0, .4), 2.6, 1.3, KALK2, HOF, .42); logis(k, (-.8, 0, -1.1), 2.2, 1.45, 1.4, 1.1, 0, 2, 3, (-.5, .5), (0,), None, 0, SCHI, None, 5, None, KALK, True, 4); rundturm(k, (.42, 0, -.45), .32, 1.95, 1.1, 10, SCHI, False, ((0, .4), (0, .78)), None, 'fahne'); [scheibe28(k, (x, 0, -1.4), 0, 1.) for x in (1.2, 1.85)]; bruch(k, (1.5, 0, -1.85), 1.35, 1.25, .2, 0, KALK2, 16); bx(k, KALK3, (1.5, 1.25, -1.85), (1.42, .06, .28)); papagei(k, (2.0, 0, .3)); stand_(k, (1.35, 0, .6), -.3, .9, 'bow', 4, FAW3); fahne28(k, (-2.05, 0, .35), 1.95, .54, .42, .01); lt28(k, (-.6, 0, .75), .4, T); lt28(k, (1.0, 0, 1.2), PI, KBL, 1., T); parterre(k, (-1.4, 0, 1.55), 1.1, .6); k.mark('spots', (.1, 0, 1.75), PI)
def n28_stable_0(k):                                                    # Gestüt: Fachwerkstall mit Boxen, Koppel, Schmiedeeisen, Heu
    bod(k, 4.45, 4.45, GRAS)
    with k.at((-.2, 0, -1.2)): bx(k, KALKS, (0, 0, 0), (3.1, .16, 1.35)); bx(k, PUTZ, (0, .16, 0), (3.0, 1.04, 1.25)); boxen(k, (0, .1, .63), 4, 2.85, .8, (0x8a5a34, None, 0x5a3c26, 0xd8cbb4), FAW3, FAW, DUNK); pl(k, FAW, (0, 1.08, .625), (3.0, .1, .05)); gab(k, (0, 1.2, 0), 3.0, 1.25, .9, PUTZ); [(k.st.append(k.st[-1] @ Matrix.Translation((s * 1.5, 1.2, 0)) @ Matrix.Rotation(s * PI / 2, 4, 'Y')), gfach(k, 1.25, .9), k.st.pop()) for s in (1, -1)]; rf(k, REET, (0, 1.2, 0), 3.0, 1.25, .92, .14, 0, 5, .32, RAND, FAW2, .14); lilienfirst(k, 3.3, 2.18, 9)
    zaun27(k, (-2.0, .4), (-1.95, 1.7)); zaun27(k, (-1.95, 1.7), (-.7, 1.9)); nag28(k, (-1.25, 0, 1.0), .7, 0xe6dccb, 1.05); nag28(k, (1.2, 0, .75), -.9, 0x4a3226, 1.05); trough(k, (1.6, 0, 1.55), .2, .95); hayb(k, (1.85, 0, -.1), .2); hayb(k, (1.75, 0, -.5), -.1); lt28(k, (.75, 0, .95), 1.2, KBL, 1., T); fahne28(k, (2.05, 0, .1), 1.85, .52, .4, PI); k.mark('spots', (0, 0, 2.0), PI)
def reiterbild(k, p, ry=0, s=1.):
    """Bronzenes Reiterstandbild auf Kalksteinsockel"""
    with k.at(p, ry, s): bx(k, KALK3, (0, 0, 0), (.62, .08, .92)); bx(k, KALK, (0, .08, 0), (.46, .5, .76)); bx(k, KALK2, (0, .56, 0), (.56, .07, .86)); wappen28(k, (0, .33, .385), .24); nag(k, (0, .63, 0), 0, 0x6f8f7c, .92, False, 0x55705f); k.st.append(k.st[-1] @ Matrix.Translation((0, 1.08, -.03))); lat(k, [(.08, 0), (.1, .16), (.055, .26)], 0x6f8f7c, 7); k.ball(0x7da08c, (0, .31, 0), .055, 0); k.cyl(0x55705f, (0, .335, 0), .085, .03, 7, .8); k.rod(0x6f8f7c, (.09, .19, 0), (.18, .3, .16), .022, 4); k.st.pop()
def n28_stable_1(k):                                                    # Große Stallungen (Grande Écurie): Bogenflügel, Mittelpavillon mit Pferdekopf, Reiterstandbild
    bod(k, 4.45, 4.45, KIES); pfl(k, (0, 0, .2), 3.5, 1.1, KALK2, HOF, .44)
    for e in (1, -1):
        with k.at((e * 1.2, 0, -1.25)): bx(k, KALK3, (0, 0, 0), (1.65, .12, 1.35)); bx(k, KALK, (0, .12, 0), (1.55, 1.0, 1.25)); boxen(k, (0, .06, .63), 2, 1.45, .8, (0x5a3c26, 0xe6dccb) if e > 0 else (None, 0x8a5a34), FAW3, KALK2, DUNK); bx(k, KALK2, (0, 1.06, 0), (1.67, .08, 1.37)); wf(k, SCHI, (0, 1.14, 0), 1.55, 1.25, .95, .08, 0, 5, .26, None, None, .45); lukarne(k, (0, 1.12, .64), .3, .32, .55); krone(k, .9, 2.12)
    with k.at((0, 0, -1.0)): w, d, h = 1.0, 1.35, 1.6; bx(k, KALK3, (0, 0, 0), (w + .08, .14, d + .08)); bx(k, KALK, (0, .14, 0), (w, h - .14, d)); quader(k, w, h - .2, d, 6, .14); rundtor(k, (0, 0, d / 2), .5, .86); bx(k, KALK2, (0, h - .05, 0), (w + .14, .09, d + .14)); k.gablewall(KALK, (0, h + .03, d / 2 - .02), w + .06, .4, .1); disc(k, KBL, (0, h + .16, d / 2 + .035), .11, 10); wf(k, SCHI, (0, h + .04, -.05), w, d - .1, 1.0, .06, 0, 5, .24, lambda u, i, j: i == 1, None, .1); laterne28(k, (0, h + .92, -.05), .19, .38, .36, 'lilie', 8)
    lilie(k, (0, 1.14, -.3), .22, 0, GOLD, True)
    reiterbild(k, (0, 0, 1.05), .0, 1.); nag28(k, (1.25, 0, .55), -1., 0x3a2a20, 1.05); lt28(k, (.85, 0, .45), 1.2, KBL, 1., T); trough(k, (-1.5, 0, .3), 0, 1.05); [hayb(k, (-1.85, y, z), .1) for y, z in ((0, 1.35), (0, 1.65), (.24, 1.5))]; [fahne28(k, (x, 0, z), 1.95, .54, .42, r) for x, z, r in ((-2.05, .0, .01), (2.05, .9, PI))]; k.mark('spots', (0, 0, 2.05), PI)
def stand28(k, p, ry=0, art='brot', w=1.1):
    """Marktstand mit Streifendach: Brot, Wein, Käse, Tuch, Blumen"""
    with k.at(p, ry):
        [k.rod(FAW, (x * w / 2, 0, z), (x * w / 2, .95 if z < 0 else .74, z), .03, 5) for x in (1, -1) for z in (-.3, .3)]; awn(k, (0, .97, -.34), w + .16, .72, .24, 6, T, KREIDE); bx(k, FAW3, (0, .3, .05), (w - .06, .05, .46)); bx(k, FAW, (0, 0, .05), (w - .16, .3, .36))
        for i in range(5):
            x = -w / 2 + w * (i + .5) / 5
            if art == 'brot': k.rod((0xd9a55a, 0xc98f48)[i % 2], (x - .02, .39, -.12), (x + .03, .39, .22), .042, 5, .9)
            elif art == 'wein': lat(k, [(.045, 0), (.05, .14), (.018, .2), (.02, .27)], (0x2f5a3a, WEIN)[i % 2], 6, (x, .35, .05))
            elif art == 'kaese': lat(k, [(.08, 0), (.085, .05), (.075, .065)], (0xf0e2b4, 0xe2b356)[i % 2], 8, (x, .35, .05))
            elif art == 'tuch': bx(k, (T, KBL, KREIDE, WEIN, T)[i], (x, .35, .05), (.15, .08 + .06 * (i % 2), .3))
            else: [k.ball((KREIDE, 0xd86bb0, 0xf2b705, 0x5a63c8, T)[(i + j) % 5], (x, .4 + .02 * j, -.06 + j * .13), .05, 0) for j in range(3)]
def n28_market_0(k):                                                    # Wochenmarkt: Stände mit Brot, Wein und Käse, Fachwerkhaus, Weinkarren
    bod(k, 4.45, 4.45, mix(GRAS, KIES, .35)); pfl(k, (0, 0, .1), 2.4, 2.0, HOF, KIES, .42); kate(k, (1.05, 0, -1.4), 1.6, 1.15, 1.1, .85, 0, True, .2, REET, 4, (0, 3), 'KRRK', 0, .12, RAND, 4); stand28(k, (-1.3, 0, -1.2), .15, 'brot'); stand28(k, (-1.55, 0, .45), PI / 2 - .2, 'kaese'); stand28(k, (1.6, 0, .5), -PI / 2 + .2, 'wein'); [weinfass(k, (x, 0, z), r, 1.) for x, z, r in ((1.3, 1.6, -.3), (1.75, 1.5, -.3))]; ziehbr(k, (0, 0, .55), 1.0, .3); karre(k, (-.9, 0, 1.75), 1.4, (WEIN, 0x7a5aa0)); [lt28(k, (x, 0, z), r, c, 1., KBL, f) for x, z, r, c, f in ((-.95, -.4, PI, T, True), (.75, .5, 1.5, KBL, False), (-.75, .55, -1.4, WEIN, True))]; fahne28(k, (-2.0, 0, -.45), 1.85, .52, .4, .01); hahn28(k, (.35, 0, 1.55), .4); k.mark('spots', (.2, 0, 1.95), PI)
def n28_market_1(k):                                                    # Halle (Les Halles): große offene Zimmermannshalle unter steilem Schieferdach mit Dachreiter, Stände darunter, Schalenbrunnen
    bod(k, 4.45, 4.45, KIES); pfl(k, (0, 0, -.1), 3.9, 3.3, KALK2, HOF, .46)
    with k.at((0, 0, -.95)):
        L, D, h = 3.5, 1.9, 1.15
        for i in range(5):
            x = -L / 2 + L * i / 4
            for z in (-D / 2, D / 2): bx(k, KALK2, (x, 0, z), (.2, .2, .2)); bx(k, FAW, (x, .2, z), (.12, h - .2, .12)); [k.beam(FAW, (x, h - .34, z), (x + s * .3, h - .04, z), .06, .06, 0) for s in (1, -1) if abs(x + s * .3) < L / 2 + .05]
        [bx(k, FAW2, (0, h - .06, z), (L + .16, .12, .13), ohne=()) for z in (-D / 2, D / 2)]; gab(k, (0, h + .04, 0), L, D, 1.38, PUTZ); [(k.st.append(k.st[-1] @ Matrix.Translation((s * L / 2, h + .04, 0)) @ Matrix.Rotation(s * PI / 2, 4, 'Y')), gfach(k, D, 1.36), k.st.pop()) for s in (1, -1)]
        rf(k, SCHI, (0, h + .04, 0), L, D, 1.42, .14, 0, 7, .26, lambda u, j: RAND(u, j) or j == 0, FAW2, .12); [lukarne(k, (x, h + .3, D / 2 - .2), .32, .3, .6, 0) for x in (-1.05, 1.05)]; laterne28(k, (0, h + 1.4, 0), .24, .45, .55, 'lilie', 8, False)
        [bx(k, FAW3, (-L / 2 + L * (i + .5) / 4, 0, -D / 2), (L / 4 - .16, .5, .05)) for i in range(4)]
        for x, c in ((-1.3, (0xd9a55a, 0xc98f48)), (-.45, (0xf0e2b4, 0xe2b356)), (.45, (0xc8302c, 0x8fb04a)), (1.3, (WEIN, 0x7a5aa0))): bx(k, FAW3, (x, .3, .35), (.62, .05, .4)); bx(k, FAW2, (x, 0, .35), (.5, .3, .3)); [k.ball(c[(i + j) % 2], (x + (i - 1.5) * .14, .39, .27 + j * .14), .055, 0) for i in range(4) for j in range(2)]
    stand28(k, (-1.5, 0, 1.0), .25, 'tuch'); stand28(k, (1.5, 0, 1.0), -.25, 'blumen'); spring28(k, (0, 0, 1.3), .72); [lt28(k, (x, 0, z), r, c, 1., KBL, f) for x, z, r, c, f in ((-.7, .85, .5, T, True), (.75, 1.6, 2.4, WEIN, False), (-.45, -.35, PI, KBL, True), (1.3, -.3, .2, T, False))]; [fahne28(k, (x, 0, .35), 2.05, .54, .42, r) for x, r in ((-2.05, .01), (2.05, PI))]; k.mark('spots', (0, 0, 1.95), PI)
def n28_temple_0(k):                                                    # Landkapelle: Apsis aus Kalkstein, Schieferdach, Dachreiter, Kräutergarten der Schwestern
    bod(k, 4.45, 4.45, GRAS)
    with k.at((0, 0, -.75)):
        bx(k, KALK3, (0, 0, 0), (1.72, .16, 2.3)); bx(k, KALK, (0, .16, 0), (1.55, 1.15, 2.1)); gab(k, (0, 1.3, 0), 2.1, 1.55, 1.3, KALK, PI / 2); rf(k, SCHI, (0, 1.3, 0), 2.1, 1.55, 1.32, .1, PI / 2, 6, .26, RAND, KALK2, .06); [bx(k, KALK2, (s * .84, 0, z), (.18, 1.0, .16)) for s in (1, -1) for z in (-.95, -.1, .95)]; [bx(k, KALK2, (e * .68, 0, 1.1), (.2, 1.25, .18)) for e in (1, -1)]; portal28(k, (0, 0, 1.052), .42, .68, 0, FAW3, KALK2, 2, True)
        rose28(k, (0, 1.62, 1.055), .27); [gfen(k, (s * .778, .42, z), .17, .66, s * PI / 2) for s in (1, -1) for z in (-.5, .4)]; kreuz(k, (0, 2.66, 1.1), 1.1); [behang28(k, (x, 1.12, 1.06), .18, .5) for x in (-.5, .5)]
        with k.at((0, 2.5, .1)): bx(k, FAW, (0, -.1, 0), (.36, .55, .36)); [qd(k, DUNK, (0, .1, .184), (.18, .24)) for _ in (0,)]; lat(k, [(.06, .14), (.04, .24)], GOLD, 6, (0, 0, .19)); cf(k, SCHI, (0, .45, 0), .34, 1.0, 4, 4, lambda i, j: j == 0, PI / 4, None); kreuz(k, (0, 1.42, 0), .8)
    beet(k, (-1.55, 0, .3), .7, .5, 4, 0, (0x8e6bd8, 0x7fae4a, KREIDE), KALK3); beet(k, (-1.55, 0, 1.1), .7, .5, 4, 0, (0x7fae4a, 0xf2b705, 0x8e6bd8), KALK3); [lt28(k, (x, 0, z), r, c, 1., KBL, True) for x, z, r, c in ((-.95, .7, -1.3, 0x4a4a55), (.85, 1.2, .4, 0x4a4a55))]; ziehbr(k, (1.45, 0, .75), 1., .3); pappel(k, (1.85, 0, -1.6), 1.35); pappel(k, (1.75, 0, -.7), 1.1); apfelbaum(k, (-1.75, 0, -1.5), 1.1); lilienbeet(k, (1.2, 0, 1.75), 7, .2); fahne28(k, (2.0, 0, .15), 1.75, .5, .4, PI); k.mark('spots', (.1, 0, 1.85), PI)
def rose28(k, p, r=.3, ry=0):
    """Fensterrose: Kalksteinring, blaues Glas, zwölf helle Blätter"""
    with k.at(p, ry): rng(k, KALK2, (0, 0, 0), r * 1.2, .035, 16); disc(k, KBL, (0, 0, .038), r, 16); [disc(k, GLOW if i % 2 else 0xe46a5a, (math.sin(a) * r * .68, math.cos(a) * r * .68, .042), r * .21, 6, 'g' if i % 2 else None) for i, a in enumerate([j / 8 * TAU for j in range(8)])]; disc(k, GLOW, (0, 0, .043), r * .28, 8, 'g'); [k.beam(KALK2, (math.sin(a) * r * .26, math.cos(a) * r * .26, .044), (math.sin(a) * r, math.cos(a) * r, .044), .018, .012, 0) for a in [(j + .5) / 8 * TAU for j in range(8)]]
def n28_temple_1(k):                                                    # Kathedrale: Doppelturmfront mit drei Portalen, Königsgalerie und Rose, Strebebögen, Dachreiter
    bod(k, 4.45, 4.45, KIES); pfl(k, (0, 0, 1.55), 2.6, 1.0, KALK2, HOF, .42)
    with k.at((0, 0, -.35)):
        zf = 1.02                                                       # Turmfront
        bx(k, KALK, (0, .1, -.75), (1.3, 1.95, 2.3)); [(bx(k, KALK3, (e * .95, 0, -.75), (.62, .12, 2.3)), bx(k, KALK, (e * .92, .1, -.75), (.56, .85, 2.2)), k.add([(e * 1.24, .98, .35), (e * 1.24, .98, -1.88), (e * .64, 1.3, -1.88), (e * .64, 1.3, .35)], [(0, 1, 2, 3) if e > 0 else (3, 2, 1, 0)], SCHI[1], jit=.03)) for e in (1, -1)]
        rf(k, SCHI, (0, 2.02, -.8), 2.3, 1.3, 1.25, .1, PI / 2, 6, .26, RAND, KALK2, .02); gab(k, (0, 2.02, -.8), 2.3, 1.3, 1.2, KALK, PI / 2)
        for e in (1, -1):
            for z in (-1.6, -.95, -.3): bx(k, KALK2, (e * 1.36, 0, z), (.2, 1.35, .15)); k.cone(KALK2, (e * 1.36, 1.35, z), .11, .32, 4, ph=PI / 4); k.beam(KALK2, (e * 1.33, 1.22, z), (e * .66, 1.78, z), .08, .11, 0); gfen(k, (e * .652, 1.38, z + .32), .16, .5, e * PI / 2); gfen(k, (e * 1.202, .3, z + .32), .18, .48, e * PI / 2)
        with k.at((0, 3.1, -1.1)): bx(k, KALK2, (0, .0, 0), (.3, .28, .3)); cf(k, BL28, (0, .26, 0), .24, 1.35, 6, 4, None, 0., None); kreuz(k, (0, 1.6, 0), 1.)
        bx(k, KALK3, (0, 0, .7), (2.35, .16, .75)); bx(k, KALK, (0, .16, .7), (2.2, 1.75, .66)); [bx(k, KALK, (e * .77, 1.91, .7), (.66, 1.0, .66)) for e in (1, -1)]; z = .7 + .33 + .002
        [bx(k, KALK2, (x, 0, zf + .04), (.13, 1.85, .13)) for x in (-1.08, -.4, .4, 1.08)]; [bx(k, KALK2, (0, y, .7), (2.3, .07, .76)) for y in (.98, 1.86)]; [bx(k, KALK2, (x + .0, 1.93, z - .03), (.11, .92, .11)) for x in (-1.08, -.46, .46, 1.08)]
        portal28(k, (0, 0, z), .36, .62, 0, KBL, KALK2, 2, True); [portal28(k, (e * .74, 0, z), .26, .55, 0, KBL, KALK2, 2) for e in (1, -1)]; [pl(k, KALK2, (-1.0 + i * .182, 1.05, z), (.09, .16, .03)) for i in range(12)]; [k.ball(T if i % 2 else GOLD, (-1.0 + i * .182, 1.235, z + .02), .028, 0) for i in range(12)]
        rose28(k, (0, 1.57, z), .23); [gfen(k, (e * .74 + q * .13, 1.32, z), .15, .46) for e in (1, -1) for q in (1, -1)]; [gfen(k, (e * .77 + q * .13, 2.02, z), .15, .7, 0, KALK2, DUNK) for e in (1, -1) for q in (1, -1)]; [gfen(k, (e * 1.102, 2.02, .7), .2, .7, e * PI / 2, KALK2, DUNK) for e in (1, -1)]
        for e in (1, -1): bx(k, KALK2, (e * .77, 2.9, .7), (.78, .08, .78)); zinn28(k, .76, .76, 2.98, (e * .77, .7), .13, .1, .07, KALK); [k.cone(KALK2, (e * .77 + a * .34, 2.98, .7 + b * .34), .07, .34, 4, ph=PI / 4) for a in (1, -1) for b in (1, -1)]
        [bx(k, KALK2, (0, 1.93, z - .02), (.85, .2, .05))]; [k.cone(KALK2, (x, 2.1, z - .02), .035, .14, 4) for x in (-.3, 0, .3)]
        [fahne28(k, (e * .77, 2.98, .7), 1.0, .42, .32, .01 if e < 0 else PI) for e in (1, -1)]
    [buchs(k, (e * 1.55, 0, 1.25), 1.) for e in (1, -1)]; beet(k, (-1.6, 0, 1.75), .7, .4, 4, 0, (0x8e6bd8, 0x7fae4a, KREIDE), KALK3); lt28(k, (.45, 0, 1.45), .6, 0x4a4a55, 1., KBL, True); lt28(k, (-.4, 0, 1.6), -.5, T); lampost(k, (1.6, 0, 1.8), .85, IRON, 1.1); k.mark('spots', (0, 0, 2.1), PI)
BL28 = (0x8995a3, 0x7a8795, 0x98a4b0, .3, .03, 0)                       # Bleideckung
def n28_siege_0(k):                                                     # Geschützpark (Arsenal): Gießhaus mit Schmelzofen, Kanonen auf blauen Lafetten, Blide
    bod(k, 4.45, 4.45, KIES); pfl(k, (0, 0, .3), 3.4, 2.0, KALK2, HOF, .46); logis(k, (-.75, 0, -1.3), 2.35, 1.05, 1.25, .9, 0, 1, 4, (-.65, .65), (0,), None, 0, SCHI, None, 5, None, KALK, False, 3)
    with k.at((1.25, 0, -1.25)): bruch(k, (0, 0, 0), 1.0, .95, 1.0, 0, ROTS, 24); quader(k, 1.0, .95, 1.0, 4); lat(k, [(.42, .95), (.2, 1.5), (.18, 2.3), (.23, 2.35), (.23, 2.45)], ROTS, 8, ph=PI / 8, cap=DUNK); lat(k, [(.215, 1.75), (.213, 1.83)], T, 8, ph=PI / 8, cap=False); qd(k, 0x2b1f16, (0, .12, .505), (.4, .4)); qd(k, 0xff9a3c, (0, .14, .51), (.28, .26), 'g'); k.mark('smoke', (0, 2.55, 0)); k.mark('fire', (0, .2, .5))
    k.rod(BRONZE, (-1.7, .24, -.42), (-.7, .24, -.42), .1, 9, .75); [bx(k, FAW2, (x, 0, -.42), (.1, .16, .34)) for x in (-1.5, -.9)]; kanone28(k, (1.0, 0, .35), -.35, 1.3); kanone28(k, (.1, 0, .75), -.1, 1.15); onager(k, (-1.3, 0, .95), .25, .95); [k.ball(IRON, (1.6 + (i % 3) * .13 - (.13 if i > 2 else 0), .07 + (i // 3) * .1, 1.15), .065, 0) for i in range(5)]; brt(k, (1.5, 0, 1.7), 3, .4, .9, .1); lt28(k, (.5, 0, -.45), .6, FAW3, 1., KBL); lt28(k, (.6, 0, 1.2), PI, T); [fahne28(k, (x, 0, -.15), 1.95, .54, .42, r) for x, r in ((-2.05, .01), (2.05, PI))]; k.mark('spots', (.1, 0, 1.75), PI)
def n28_tower_0(k):                                                     # Wachturm (Donjon) aus Bruchstein mit Fachwerk-Hurde und steilem Zeltdach, Feuerkorb
    bod(k, 2.85, 2.85, GRAS)
    with k.at((0, 0, -.1)):
        bruch(k, (0, 0, 0), 1.3, .3, 1.3, 0, KALKS, 12); bruch(k, (0, .3, 0), 1.16, 1.3, 1.16, 0, KALK3, 26); quader(k, 1.16, 1.25, 1.16, 5, .3); [k.beam(FAW2, (math.sin(a) * .58 + math.cos(a) * u, 1.32, math.cos(a) * .58 - math.sin(a) * u), (math.sin(a) * .74 + math.cos(a) * u, 1.6, math.cos(a) * .74 - math.sin(a) * u), .06, .06, 0) for a in (0, PI / 2, PI, -PI / 2) for u in (-.48, 0, .48)]
        bx(k, FAW2, (0, 1.58, 0), (1.52, .07, 1.52), ohne=()); bx(k, PUTZ, (0, 1.65, 0), (1.44, .62, 1.44)); [(k.st.append(k.st[-1] @ Matrix.Rotation(a, 4, 'Y') @ Matrix.Translation((0, 1.65, .72))), fach(k, 1.44, .62, 4, (), 'KRRK'), [qd(k, DUNK, (x, .2, .008), (.12, .2)) for x in (-.18, .18)], k.st.pop()) for a in (0, PI / 2, PI, -PI / 2)]
        cf(k, REET, (0, 2.27, 0), 1.2, 1.15, 4, 5, lambda i, j: j == 1, PI / 4, None, 2); knauf28(k, (0, 3.36, 0), 1.2, 'fahne'); behang28(k, (0, 1.42, .585), .34, .62); tuer28(k, (0, .0, .655), .3, .5)
    k.rod(IRON, (-1.0, 0, .75), (-1.0, .8, .75), .03, 5); lat(k, [(.06, .78), (.15, .98)], IRON, 7, (-1.0, 0, .75), cap=EMBER); k.mark('fire', (-1.0, 1.0, .75)); fahne28(k, (1.12, 0, .55), 1.7, .44, .36, PI); apfelbaum(k, (1.1, 0, -1.05), .8); lilienbeet(k, (.75, 0, .95), 5); k.mark('spots', (0, 0, 1.25), PI)
def n28_tower_1(k):                                                     # Runder Festungsturm mit Pechnasenkranz, Zinnen, Kegelhelm und Laterne
    bod(k, 2.85, 2.85, KIES)
    with k.at((0, 0, -.1)):
        n, PH = 12, PI / 12; lat(k, [(.92, 0), (.76, .4)], KALK3, n, ph=PH); lat(k, [(.76, .4), (.7, 1.85), (.88, 2.05), (.88, 2.3)], [KALK, KALK2, KALK], n, ph=PH, cap=KALK3); lat(k, [(.745, 1.0), (.745, 1.07)], KALK2, n, ph=PH, cap=False); lat(k, [(.892, 2.1), (.892, 2.2)], T, n, ph=PH, cap=False)
        for i in range(n):
            a = i / n * TAU
            with k.at((0, 0, 0), a): k.beam(KALKS, (0, 1.72, .69), (0, 2.03, .8), .07, .14, 0); bx(k, KALK, (0, 2.3, .8), (.24, .2, .12)); i % 3 == 0 and (fen28(k, (0, 1.32, .71), .13, .28), qd(k, DUNK, (0, .62, .735), (.06, .24)) if i else None)
        lat(k, [(.62, 2.3), (.62, 2.72), (.68, 2.76)], [KALK, KALK2], n, ph=PH); [(lambda a: (k.st.append(k.st[-1] @ Matrix.Rotation(a, 4, 'Y')), qd(k, GLOW, (0, 2.42, .605), (.12, .2), 'g'), k.st.pop()))(i / 6 * TAU) for i in range(6)]; cf(k, SCHI, (0, 2.74, 0), .8, 1.25, n, 5, lambda i, j: j == 1, PH, None); laterne28(k, (0, 3.72, 0), .15, .3, .26, 'fahne', 6); portal28(k, (0, .03, .84), .34, .56, 0, FAW3, KALK2, 1); wappen28(k, (0, 1.0, .755), .34)
    [fahne28(k, (x, 0, .85), 1.6, .44, .36, r) for x, r in ((-1.18, .01), (1.18, PI))]; [buchs(k, (e * .62, 0, 1.0), .75) for e in (1, -1)]; k.mark('spots', (0, 0, 1.25), PI)
def n28_arms_0(k):                                                      # Plattnerei: Kalksteinhaus, Esse, Amboss, Harnische, Lanzen
    bod(k, 2.85, 2.85, mix(GRAS, KIES, .6)); giebelhaus(k, (-.42, 0, -.55), 1.35, 1.35, 1.3, .95, 0, .72, 2, 3, PUTZ, SCHI, 'KRK', -.05, RAND, False, 5)
    with k.at((.88, 0, -.5)): bruch(k, (0, 0, 0), .68, .5, .7, 0, ROTS, 12); lat(k, [(.36, .5), (.17, .95), (.15, 1.85), (.2, 1.9), (.2, 2.0)], ROTS, 6, ph=PI / 6, cap=DUNK); lat(k, [(.18, 1.3), (.178, 1.38)], T, 6, ph=PI / 6, cap=False); qd(k, 0xff9a3c, (0, .14, .352), (.32, .22), 'g'); k.mark('smoke', (0, 2.1, 0)); k.mark('fire', (0, .3, .3))
    anvil(k, (.55, 0, .3)); waffen28(k, (-1.05, 0, .65), .35, 5, .62); lt28(k, (.85, 0, .45), -1.9, FAW3, 1., KBL)
    for x in (.45, .85, 1.15): k.rod(FAW, (x, 0, .9), (x, .32, .9), .025, 5); lat(k, [(.08, .28), (.115, .42), (.06, .53)], STEEL, 7, (x, 0, .9)); k.ball(STEEL, (x, .6, .9), .07, 0); k.cone(T, (x, .65, .87), .035, .16, 4, (-.4, 0, 0))
    fahne28(k, (-1.25, 0, -.1), 1.6, .42, .34, .01); k.mark('spots', (-.2, 0, 1.2), PI)
def n28_know_0(k):                                                      # Universität (Sorbonne): Kolleg mit Treppenturm und Bibliotheksfenstern, Himmelskugel, Bücherbank
    bod(k, 2.85, 2.85, KIES); pfl(k, (0, 0, .85), 2.3, .7, KALK2, HOF, .36)
    with k.at((-.1, 0, -.5)):
        w, d, h = 1.7, 1.2, 1.35; bx(k, KALK3, (0, 0, 0), (w + .08, .12, d + .08)); bx(k, KALK, (0, .12, 0), (w, h - .12, d)); [gfen(k, (x, .3, d / 2 + .002), .24, .86) for x in (-.62, -.25, .12)]; [bx(k, KALK2, (x, 0, d / 2), (.09, 1.15, .1)) for x in (-.82, -.435, -.065, .32)]; bx(k, KALK2, (0, h - .05, 0), (w + .12, .08, d + .12)); wf(k, SCHI, (0, h + .03, 0), w, d, 1.05, .08, 0, 5, .24, lambda u, i, j: i == 1, None, .45); krone(k, .9, h + 1.08); lukarne(k, (-.25, h + .02, d / 2 + .02), .3, .34, .55); [gfen(k, (s * w / 2 + s * .002, .3, 0), .24, .86, s * PI / 2) for s in (1, -1)]; kamin28(k, (-.5, h + .5, -.25), .85, .2)
    rundturm(k, (.72, 0, -.05), .35, 1.95, 1.1, 10, SCHI, False, ((0, .55), (0, .82), (1.26, .6)), None, 'lilie'); portal28(k, (.72, .0, .335), .24, .45, 0, T, KALK2, 1)
    lat(k, [(.13, 0), (.06, .1), (.05, .36)], KALK2, 7, (-.95, 0, .75)); k.ball(KBL, (-.95, .52, .75), .14, 1); k.tube(GOLD, [(-.95 + math.cos(a) * .19, .52 + math.sin(a) * .1, .75 + math.sin(a) * .16) for a in [i / 9 * TAU for i in range(10)]], .014, 3); bx(k, FAW3, (-.25, .26, .75), (.55, .04, .3)); [bx(k, FAW2, (-.25 + x, 0, .75), (.05, .26, .26)) for x in (-.2, .2)]; [book(k, (-.4 + i * .27, .3, .75), .8, .2 * i, .1, c) for i, c in enumerate((WEIN, KBL))]; lt28(k, (.2, 0, .85), -1.2, 0x3a3a48, 1., T); lt28(k, (.75, 0, 1.0), .5, T, 1., KBL, True); buchs(k, (1.2, 0, .55), .8, 1); k.mark('spots', (-.25, 0, 1.25), PI)
def ringmauer(k, a, b, h=1.15, d=.42):
    """Ringmauer aus Kalkstein mit Gurt und Zinnen, von a nach b (x, z)"""
    L = math.dist(a, b); r = math.atan2(-(b[1] - a[1]), b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), r): bx(k, KALK3, (0, 0, 0), (L, .2, d + .12)); bx(k, KALK, (0, .2, 0), (L, h - .2, d)); bx(k, KALK2, (0, h, 0), (L, .07, d + .12)); n = max(2, round(L / .36)); [bx(k, KALK, (-L / 2 + L * (i + .5) / n, h + .07, e * (d / 2 + .0)), (L / n * .56, .2, .11)) for i in range(n) for e in (1, -1)]; [pl(k, mix(KALK2, KALK3, k.R()), (k.R(-L / 2 + .2, L / 2 - .2), k.R(.3, h - .25), e * d / 2), (.2, .1, .014), 0 if e > 0 else PI) for e in (1, -1) for _ in range(round(L * 1.6))]
def n28_castle_0(k):                                                    # Burg nach Art von Pierrefonds und Vincennes: Ringmauer, vier Rundtürme, Torhaus, hoher Donjon, Palas, Burgkapelle
    bod(k, 6.0, 6.0, mix(GRAS, KIES, .55)); pfl(k, (0, 0, .7), 2.6, 2.2, KALK2, HOF, .5); [ringmauer(k, a, b) for a, b in (((-2.15, 2.2), (-.75, 2.2)), ((.75, 2.2), (2.15, 2.2)), ((-2.35, -2.0), (-2.35, 1.95)), ((2.35, 1.95), (2.35, -2.0)), ((2.1, -2.3), (-2.1, -2.3)))]
    [rundturm(k, (x, 0, z), .52, 2.15, 1.25, 10, SCHI, True, ((0, .45), (PI / 2 * (1 if x > 0 else -1), .45)) if z > 0 else ((PI / 2 * (1 if x > 0 else -1), .45),), lambda i, j: j == 1, 'fahne' if z > 0 else None, KALK, .25, 4, T, .06) for x, z in ((-2.28, 2.15), (2.28, 2.15), (-2.2, -2.2), (2.2, -2.2))]
    with k.at((0, 0, 2.2)):
        [rundturm(k, (e * .68, 0, .12), .33, 1.75, .9, 10, SCHI, False, ((0, .6),), lambda i, j: j == 1, 'lilie', KALK, .22, 4) for e in (1, -1)]; bx(k, KALK, (0, 1.05, 0), (1.1, .7, .66)); [bx(k, KALK, (e * .5, 0, 0), (.24, 1.1, .66)) for e in (1, -1)]; [arch22(k, (0, .98, e * .34), .4, KALK2) for e in (1, -1)]; qd(k, DUNK, (0, .02, -.1), (.8, 1.1)); [k.rod(IRON, (x, .02, .22), (x, 1.15, .22), .018, 4) for x in (-.27, -.09, .09, .27)]; k.rod(IRON, (-.36, .6, .22), (.36, .6, .22), .016, 4); wappen28(k, (0, 1.5, .335), .36); bx(k, KALK2, (0, 1.72, 0), (1.1, .07, .78)); zinn28(k, .9, .74, 1.79, (0, 0), .16, .17, .1, KALK, 'vh')
    with k.at((-.95, 0, -1.0)):                                         # Donjon
        w, h = 1.35, 3.0; bx(k, KALK3, (0, 0, 0), (w + .16, .25, w + .16)); bx(k, KALK, (0, .25, 0), (w, h - .25, w)); [bx(k, KALK2, (0, y, 0), (w + .06, .06, w + .06)) for y in (1.0, 1.9)]; [fen28(k, (math.sin(a) * w / 2 + math.cos(a) * u, y, math.cos(a) * w / 2 - math.sin(a) * u), .18, .4, a) for a in (0, PI / 2, -PI / 2, PI) for u, y in ((-.25, 1.2), (.25, 1.2))]; behang28(k, (0, 2.72, w / 2 + .01), .46, .95); bx(k, KALK2, (0, h - .12, 0), (w + .22, .14, w + .22)); zinn28(k, w + .2, w + .2, h + .02, (0, 0), .2, .2, .1)
        [rundturm(k, (x * w / 2, 0, z * w / 2), .27, h + .28, .8, 8, SCHI, False, ((0, .75),) if z > 0 else (), lambda i, j: j == 0, 'fahne' if z > 0 else None, KALK, .28, 3, T, .06) for x in (1, -1) for z in (1, -1)]; wf(k, SCHI, (0, h + .02, 0), w - .25, w - .25, 1.15, 0, 0, 5, .24, lambda u, i, j: i == 1, None, .15); knauf28(k, (0, h + 1.12, 0), 1.5, 'lilie'); portal28(k, (0, 0, w / 2 + .085), .32, .62, 0, FAW3, KALK2, 1)
    logis(k, (1.0, 0, -1.1), 1.65, 1.65, 1.45, 1.15, 0, 2, 3, (-.42, .42), (.35,), 'spitz', 0, SCHI, lambda u, i, j: i == 1 and j != 1, 6, None, KALK, True)
    ziehbr(k, (1.45, 0, .75), 1.05, .2); kanone28(k, (-1.4, 0, .85), .3, 1.05); waffen28(k, (-1.85, 0, .1), PI / 2, 5, .8); lt28(k, (.45, 0, .9), .5, T); lt28(k, (-.35, 0, 1.25), -.6, KBL, 1., T); nag28(k, (.75, 0, 1.25), -.6, 0xe6dccb, .95); [fahne28(k, (x, 0, 2.62), 1.7, .46, .36, .01 if x < 0 else PI) for x in (-1.25, 1.25)]; k.mark('spots', (0, 0, 2.75), PI)
def n28_store_0(k):                                                     # Zehntscheune: Kalksteinpfeiler unter mächtigem Dach, Kornwagen, Weinfässer
    bod(k, 4.4, 2.9, GRAS)
    with k.at((-.45, 0, -.45)): w, d, h = 2.6, 1.5, .95; bx(k, KALKS, (0, 0, 0), (w + .08, .12, d + .08)); bx(k, KALK3, (0, .12, 0), (w, h - .12, d)); [bx(k, KALK2, (x, 0, z * (d / 2 + .04)), (.16, .8, .14)) for x in (-1.22, -.42, .42, 1.22) for z in (1, -1)]; pl(k, FAW, (0, .02, d / 2), (.66, .84, .03)); [pl(k, (T, FAW3)[i % 2], (-.225 + i * .15, .04, d / 2 + .03), (.14, .76, .02)) for i in range(4)]; [fen28(k, (x, .4, d / 2), .16, .28, 0, KALK2) for x in (-.82, .82)]; gab(k, (0, h, 0), w, d, 1.2, KALK3); [fen28(k, (s * w / 2, h + .2, 0), .18, .34, s * PI / 2) for s in (1, -1)]; rf(k, REET, (0, h, 0), w, d, 1.22, .15, 0, 5, .32, RAND, FAW2, .12); lilienfirst(k, w + .28, h + 1.29, 8)
    [weinfass(k, p, r, .95) for p, r in (((1.35, 0, -.55), -PI / 2), ((1.35, 0, -.12), -PI / 2), ((1.35, .33, -.34), -PI / 2))]; karre(k, (1.4, 0, .75), .2, (0xe2c45a, 0xd0a840), s=1.05); [garbe(k, (x, 0, z), .9) for x, z in ((-1.95, .45), (-1.75, .7))]; [sck(k, p, 1.1) for p in ((.5, 0, .65), (.72, 0, .55), (.62, 0, .85))]; lt28(k, (.1, 0, .85), .5, T); fahne28(k, (-2.0, 0, .05), 1.65, .46, .36, .01); hahn28(k, (-.6, 0, .85), .4); k.mark('spots', (-.1, 0, 1.15), PI)
def n28_wood_0(k):                                                      # Zimmerhof: offener Schuppen, Sägebock, Stammholz, gebogene Fassdauben
    bod(k, 4.4, 2.9, GRAS)
    with k.at((-.95, 0, -.6)): w, d, h = 1.9, 1.05, 1.0; [bx(k, FAW, (x * w / 2, 0, z * d / 2), (.09, h, .09)) for x in (-1, 0, 1) for z in (1, -1)]; [k.beam(FAW, (x * w / 2 + s * .05, h - .3, d / 2), (x * w / 2 + s * .3, h - .02, d / 2), .05, .05, 0) for x, s in ((-1, 1), (0, 1), (0, -1), (1, -1))]; bx(k, FAW3, (0, 0, -d / 2), (w, .85, .05)); bx(k, FAW2, (0, h - .04, 0), (w + .14, .08, d + .1)); gab(k, (0, h + .03, 0), w, d, .8, PUTZ); [(k.st.append(k.st[-1] @ Matrix.Translation((s * w / 2, h + .03, 0)) @ Matrix.Rotation(s * PI / 2, 4, 'Y')), gfach(k, d, .8, fenster_=False), k.st.pop()) for s in (1, -1)]; rf(k, BIB, (0, h + .03, 0), w, d, .82, .15, 0, 4, .26, RAND, FAW2, .12); lg(k, (0, .34, .05), 1.4, .11, 0, FAW3); [bx(k, FAW2, (x, 0, .05), (.1, .34, .3)) for x in (-.5, .5)]
    stp(k, (1.1, 0, -.7), 3, 4, 1.25, .12, 0, BARK, 0xc79a62); brt(k, (1.4, 0, .6), 5, .5, 1.1, .1); axe(k, (.35, 0, .75), 0, .3, .5); lt28(k, (.1, 0, .55), 1.2, T); weinfass(k, (-1.75, 0, .6), .3, .85); [k.rod(0xc79a62, (-.9 + i * .1, .02, .62), (-1.05 + i * .1, .62, .42), .025, 4) for i in range(5)]; bx(k, FAW2, (-.75, 0, .4), (.65, .4, .05)); fahne28(k, (2.0, 0, .05), 1.65, .46, .36, PI); pappel(k, (1.95, 0, -1.1), 1.15); k.mark('spots', (.2, 0, 1.0), PI)
def n28_stone_0(k):                                                     # Kalksteinbruch an der Loire: helle Wand mit Stollen, Quader, Tretradkran
    bod(k, 4.4, 2.9, KIES); [k.rock(mix(KALK2, KALK3, k.R()), (x, .05, z), q, 13) for x, z, q in ((-1.5, -.85, (.65, 1.15, .5)), (-.65, -1.0, (.72, .95, .42)), (.2, -1.05, (.5, .6, .36)), (-1.85, -.1, (.3, .5, .4)))]; poly_(k, [(x - .95, y) for x, y in spitz(.44, .6)], DUNK, -.42); [bx(k, FAW, (-.95 + e * .25, 0, -.42), (.08, .6, .1)) for e in (1, -1)]; bx(k, FAW, (-.95, .58, -.42), (.66, .09, .12)); [bx(k, mix(KALK, KALK2, k.R()), p, (.36, .22, .26)) for p in ((1.25, 0, .6), (1.65, 0, .6), (1.45, .22, .6), (-.95, 0, .7), (-.5, 0, .85))]
    k.beam(FAW2, (1.3, 0, -.6), (1.3, 1.65, -.6), .12, .12, 0); k.beam(FAW, (1.45, 1.3, -.65), (.4, 1.85, -.15), .09, .09, 0); k.beam(FAW, (1.3, .85, -.6), (.85, 1.58, -.38), .06, .06, 0); k.rod(ROPE, (.42, 1.82, -.15), (.42, .75, -.15), .013, 4); bx(k, KALK, (.42, .52, -.15), (.32, .23, .26)); rad(k, (1.55, .42, -.6), .4, 0, 0, FAW, .16, FAW3); bx(k, FAW2, (1.6, 0, -.6), (.6, .08, .5)); lt28(k, (-.05, 0, .55), -.8, T); lt28(k, (.85, 0, .7), 1.4, FAW3, 1., KBL); karre(k, (-1.5, 0, .5), .4, (KALK, KALK2), s=.9); fahne28(k, (2.0, 0, .1), 1.65, .46, .36, PI); lilienbeet(k, (.35, 0, 1.1), 4); k.mark('spots', (.4, 0, .95), PI)
def boot28(k, p, ry=0, s=1.):
    """Fischerboot mit Lateinersegel in Spielerfarbe"""
    with k.at(p, ry, s):
        U = [(-.7, .18, .16), (-.4, .25, .1), (0, .27, .1), (.42, .19, .15), (.76, .02, .32)]; V = []
        for z, w, y in U: V += [(-w, y, z), (w, y, z), (-w * .7, -.13, z * .92), (w * .7, -.13, z * .92)]
        k.add(V, [f for i in range(4) for a in (i * 4,) for f in ((a, a + 2, a + 6, a + 4), (a + 1, a + 5, a + 7, a + 3), (a, a + 4, a + 5, a + 1))] + [(0, 1, 3, 2), (16, 18, 19, 17)], KBL, jit=.05); [k.tube(GOLD if e else FAW2, [(e * w, y + .01, z) for z, w, y in U], .022, 4) for e in (1, -1)]; k.rod(FAW, (0, .08, .12), (0, 1.0, .12), .022, 5); k.rod(FAW3, (.02, .42, .62), (.02, 1.3, -.32), .016, 4); k.add([(.02, .45, .58), (.02, 1.27, -.3), (.1, .4, -.52)], [(0, 1, 2), (2, 1, 0)], T, 't', jit=0); lat(k, [(.08, .08), (.1, .2)], FAW3, 6, (0, 0, -.35), cap=0x9fb4bd)
def n28_harbor_0(k):                                                    # Hafen: Kontor mit Uhrturm-Leuchte, Holzkran, zwei Stege, Boote mit Lateinersegel, Weinfässer
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, KIES)
    see(k); bx(k, KALK3, (0, -.45, -.25), (4.35, .65, 1.05)); pfl(k, (0, 0, -.25), 4.25, 1.0, KALK2, HOF, .4, .205); [steg(k, x, .7, .25, 2.7, (FAW3, 0xa58258), FAW) for x in (-1.45, .45)]; stu(k, (1.5, -.45, .55), .5, 5, .1, .13, KALK2); logis(k, (-.9, 0, -1.75), 2.0, 1.4, 1.3, 1.0, 0, 2, 4, (-.5, .5), (0,), None, 0, SCHI, None, 5, None, KALK, True, 4)
    with k.at((1.45, 0, -1.7)): lat(k, [(.56, 0), (.46, .3), (.42, 1.95), (.54, 2.1), (.54, 2.2)], [KALK3, KALK, KALK2, KALK2], 10, ph=PI / 10, cap=KALK3); [lat(k, [(.45, y), (.445, y + .22)], T, 10, ph=PI / 10, cap=False) for y in (.75, 1.35)]; tuer28(k, (0, .1, .5), .26, .46, 0, FAW3); fen28(k, (0, 1.05, .43), .13, .24); laterne28(k, (0, 2.2, 0), .34, .55, .5, 'lilie', 8); k.mark('fire', (0, 2.45, 0))
    k.beam(FAW2, (.55, .2, -.45), (.55, 1.5, -.45), .11, .11, 0); k.beam(FAW, (.55, 1.4, -.6), (.95, 1.75, .55), .08, .08, 0); k.beam(FAW, (.55, .95, -.45), (.78, 1.5, .1), .055, .055, 0); k.rod(ROPE, (.94, 1.72, .5), (.94, .95, .5), .013, 4); bx(k, FAW3, (.94, .72, .5), (.24, .24, .24))
    boot28(k, (-.5, -.3, 1.45), .3, 1.1); boot28(k, (1.5, -.3, 1.95), -.5, .95); net(k, (-1.8, .2, -.45), .6, .5, .2, 0xc9b07a, T); [weinfass(k, p, r, .85) for p, r in (((-.75, .2, -.45), .3), ((-.35, .2, -.4), .2))]; lt28(k, (.15, .2, -.1), 0, T); lt28(k, (-1.15, .2, 0), .6, KBL, 1., T); [fahne28(k, (x, .2, .1), 1.6, .46, .36, r) for x, r in ((-2.02, .01), (2.02, PI))]; k.mark('spots', (-.4, .2, .1), PI)
# ====================================================================== Mauern und Tor
def n28_walls_c(k):                                                     # Pfosten: runder Mauerturm mit Kegelhelm
    k.ao = .6; k.aos = .5; PH = PI / 8; lat(k, [(.42, 0), (.36, .16)], KALK3, 8, ph=PH); lat(k, [(.36, .16), (.34, .84), (.4, .92), (.4, 1.06)], [KALK, KALK2, KALK], 8, ph=PH); lat(k, [(.405, .95), (.405, 1.02)], T, 8, ph=PH, cap=False); [qd(k, DUNK, (0, .48, e * .34), (.06, .24)) if e > 0 else None for e in (1, -1)]; cf(k, SCHI, (0, 1.06, 0), .46, .62, 8, 3, lambda i, j: j == 0, PH, None, 2); k.ball(GOLD, (0, 1.7, 0), .045, 0); k.rod(GOLD, (0, 1.68, 0), (0, 1.95, 0), .012, 4); k.add([(0, 1.94, 0), (.22, 1.89, 0), (0, 1.8, 0)], [(0, 1, 2), (2, 1, 0)], T, 't', jit=0)
def n28_walls_a(k):                                                     # Mauerstück: Kalkstein, Gurt und Zinnen
    k.ao = .6; k.aos = .35; bx(k, KALK3, (.375, 0, 0), (.75, .16, .5)); bx(k, KALK, (.375, .16, 0), (.75, .58, .38)); [pl(k, mix(KALK2, KALK3, k.R()), (x, y, e * .19), (.17, .09, .014), 0 if e > 0 else PI) for x, y in ((.15, .27), (.52, .42), (.27, .57)) for e in (1, -1)]; bx(k, KALK2, (.375, .74, 0), (.75, .06, .5)); [bx(k, KALK, (x, .8, e * .19), (.21, .2, .1)) for x in (.1875, .5625) for e in (1, -1)]; [bx(k, SCHI[0], (x, 1.0, e * .19), (.24, .035, .14)) for x in (.1875, .5625) for e in (1, -1)]
def n28_gates(k):                                                       # Tor: Torhaus zwischen zwei Rundtürmen mit Kegelhelm, Wappen und Behänge
    bod(k, 4.4, 1.5, KIES, 18); k.ao = .9; k.aos = .5
    for s in (1, -1): bx(k, KALK3, (s * 1.86, 0, 0), (.78, .16, .5)); bx(k, KALK, (s * 1.86, .16, 0), (.78, .58, .38)); bx(k, KALK2, (s * 1.86, .74, 0), (.78, .06, .5)); [(bx(k, KALK, (s * x, .8, e * .19), (.21, .2, .1)), bx(k, SCHI[0], (s * x, 1.0, e * .19), (.24, .035, .14))) for x in (1.76, 2.1) for e in (1, -1)]; bx(k, KALK, (s * .92, 0, 0), (.24, 1.3, 1.0)); rundturm(k, (s * 1.3, 0, 0), .46, 2.35, 1.35, 12, SCHI, True, ((0, .5), (PI, .5)), lambda i, j: j == 1, 'fahne', KALK, .24, 5)
    bx(k, KALK, (0, 1.28, 0), (2.0, .95, 1.0)); [arch22(k, (0, 1.16, e * .51), .8, KALK2, 11) for e in (1, -1)]; bx(k, KALK2, (0, 2.22, 0), (1.9, .08, 1.16)); zinn28(k, 1.75, 1.12, 2.3, (0, 0), .18, .16, .1, KALK, 'vh'); wf(k, SCHI, (0, 2.28, 0), 1.7, .84, .95, .0, 0, 4, .26, lambda u, i, j: i == 1, None, .5); krone(k, 1.0, 3.24)
    for e in (0, PI):
        with k.at((0, 0, 0), e): wappen28(k, (0, 1.86, .505), .44); [behang28(k, (x, 2.1, .51), .24, .6) for x in (-.5, .5)]
    with k.part('door', (0, 0, 0)): [bx(k, mix(FAW, FAW3, k.R()), (-.66 + i * .19, .04, 0), (.18, 1.18, .07)) for i in range(8)]; [bx(k, IRON, (0, y, 0), (1.52, .05, .1)) for y in (.2, .6, 1.02)]; [lilie(k, (x, .62, e * .055), .36, 0 if e > 0 else PI) for x in (-.36, .36) for e in (1, -1)]
# ====================================================================== Verzeichnis
_G = dict(globals())
ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_28|fhome_28_\d(_[bc])?|uniq_28|n28_\w+)$', n)}
