# Volk 49 Terrakotta-Heer (Qin, um 210 v. Chr.), frei nach der Geschichte: Mauern und Terrassen aus gestampftem Lehm mit sichtbaren Schichten und Rüstlöchern, rote Holzsäulen, gerade graue Ziegeldächer mit runden
# Stirnziegeln, Tortürme (Que), Brennöfen, Tonkrieger auf Fußplatten neben den Türen, Bronzeglocken und Dreifußkessel, Bambusrollen, Streitwagen, Höhlenhäuser im Lössboden, runde Kornspeicher. Volksbau: der Grabhügel
# des Kaisers, davor zwei offene Gruben voller Tonkrieger. Anders als bei den Chinesen (ming.py) kein Marmor, keine glasierten oder goldenen Dächer, keine Backsteinmauern.
# Spielerfarbe in Firstbändern, Balken, Türtüchern, langen Bannern und der frischen Bemalung der Tonfiguren. Grundformen teilt es sich mit joseon.py und east.py.
from joseon import *
LEHM, LEHM2, LEHM3, LEHM4, LEHMD = 0xc99b63, 0xb68650, 0xd9b27c, 0xa57743, 0x7d5a38             # gestampfter Lehm, Schicht um Schicht
ROTS, ROTS2, BALK, BALK2, DIEL, DIEL2, DUNK = 0xa63426, 0x842a20, 0x4b3227, 0x6b4632, 0x94694a, 0xb08a62, 0x261a15
TON, TON2, TON3, TON4, HAAR = 0xbd7650, 0x9d5c40, 0xd09a72, 0x7f4934, 0x4b352c
BRZ, BRZ2, BRZ3, KNO, SCHW, GSP, PUR = 0xb48a48, 0x7c8f70, 0x8a6a36, 0xeadfc8, 0x33292a, 0x6f9c8a, 0x7d5877
ERD49, GRAS, GRAS2, GRAS3, STN, STN2, HGR = 0xbc9a6c, 0x7f9a52, 0x92ab60, 0x6d8748, 0x9b958a, 0xb5afa2, 0x9aa06a
QIN = dict(c=0x666b6e, c2=0x868c8e, s=0xb2b2a8, g=0x4d5357, u=0x4b342a, b=0x5e4032)                # unglasierte graue Ziegel
# ====================================================================== Lehm, Säulen, Dächer
def lehm(k, p, w, h, d, ry=0, tap=.05, n=None, loch=True, seiten=(0, 1, 2, 3)):
    """Wand oder Block aus gestampftem Lehm: Schichten in wechselnden Tönen, geböscht, mit Rüstlöchern"""
    n = n or max(1, round(h / .17)); f = lambda t: 2 * tap * t
    with k.at(p, ry):
        for j in range(n):
            a, b = j / n, (j + 1) / n; e = .012 if j % 2 else 0; W0, D0, W1, D1 = w - f(a) - e, d - f(a) - e, w - f(b) - e, d - f(b) - e; y0, y1 = h * a, h * b; c = mix((LEHM, LEHM2, LEHM3, LEHM)[j % 4], LEHM, k.R(0, .5))
            V = [(-W0 / 2, y0, D0 / 2), (W0 / 2, y0, D0 / 2), (W0 / 2, y0, -D0 / 2), (-W0 / 2, y0, -D0 / 2), (-W1 / 2, y1, D1 / 2), (W1 / 2, y1, D1 / 2), (W1 / 2, y1, -D1 / 2), (-W1 / 2, y1, -D1 / 2)]; k.add(V, [q for i, q in enumerate(((0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7))) if i in seiten] + [(4, 5, 6, 7)], c, jit=.03)
        if loch and h > .5:
            al = math.atan2(tap, h)
            for q in seiten:
                W, D = (w, d) if q % 2 == 0 else (d, w); m = max(1, round(W / .55))
                if W < .45: continue
                with k.at((0, 0, 0), q * PI / 2), k.at((0, 0, D / 2), 0, 1, -al): [qd(k, LEHMD, (-W / 2 + W * (i + .5) / m, y, .006), (.05, .05)) for i in range(m) for y in ([h * .62] if h < 1 else [h * .36, h * .74])]
def terrasse(k, p, w, d, h=.24, stufen=(0,), sw=.8, st=2, rand=STN):
    """Lehmterrasse mit Steinkante und Holztreppe"""
    with k.at(p): lehm(k, (0, 0, 0), w, h - .04, d, 0, .02, max(1, round(h / .12)), False); bx(k, rand, (0, h - .045, 0), (w + .04, .05, d + .04)); bx(k, LEHM3, (0, h + .004, 0), (w - .08, .006, d - .08)); [(stu(k, (x, 0, d / 2), sw, st, .13, h / st, STN2), [bx(k, LEHM2, (x + e * (sw / 2 + .045), 0, d / 2 + .065 * st), (.08, h * .72, .13 * st)) for e in (1, -1)]) for x in stufen]
def saeule(k, p, h, r=.055, c=ROTS, stein=True, kopf=True, band=False):
    """Rote Holzsäule auf Stein, oben schwarzer Kapitellbalken"""
    stein and lat(k, [(r * 1.7, 0), (r * 1.5, .045)], STN, 6, p, cap=False); lat(k, [(r, .02), (r * .88, h)], c, 7, p, cap=False); band and lat(k, [(r * 1.08, h * .66), (r * 1.06, h * .8)], T, 7, p, cap=False); kopf and (bx(k, SCHW, (p[0], p[1] + h - .1, p[2]), (r * 3.6, .05, r * 1.7)), bx(k, ROTS2, (p[0], p[1] + h - .05, p[2]), (r * 2.6, .05, r * 2.6)))
def qdach(k, p, w, d, h, over=.3, ry=0, gi=.55, zier=1, band=True, n=None, fs=1., stirn=True, S=QIN, s=.36):
    """Gerades graues Ziegeldach: kaum geschwungen, First mit Band in Spielerfarbe und Stufenklötzen an den Enden, runde Stirnziegel an der Traufe"""
    B, A = d / 2 + over, w / 2 + over; n = n or max(2, round(B / .27)); jg = n if gi is None else 0 if gi == 0 else min(n - 1, max(1, round(gi * n))); p = (p[0], p[1] + .09, p[2]); lift = .03
    E.dach(k, p, w, d, h, over, ry, s, gi, lift, .14, S, (), False, n, .09, LEHM3, False, .06, False); L = A - B * jg / n + (.09 if gi is not None else 0) if jg else A; Y = E._Y(h, .14, over / B)
    with k.at(p, ry):
        if 0 < jg < n: R, r = A - B * jg / n + .09, A - B * jg / n - .04; [E.ori(k, [(g * R, Y(t0) - .02, e * B * (1 - t0)), (g * R, Y(t1) - .02, e * B * (1 - t1)), (g * r, Y(t1) - .02, e * B * (1 - t1)), (g * r, Y(t0) - .02, e * B * (1 - t0))], S['u'], (0, -1, 0)) for g in (1, -1) for e in (1, -1) for t0, t1 in [(j / n, (j + 1) / n) for j in range(jg, n)]]
        if L > .14:
            bx(k, S['g'], (0, h - .05, 0), (2 * L, .13 * fs + .03, .13 * fs)); band and bx(k, T, (0, h - .02, 0), (2 * L * .92, .08 * fs, .155 * fs))
            for g in (1, -1): bx(k, S['g'], (g * (L - .03 * fs), h - .06, 0), (.13 * fs, .24 * fs, .17 * fs)); zier and (bx(k, S['c'], (g * (L - .0 * fs), h + .16 * fs, 0), (.1 * fs, .12 * fs, .13 * fs)), bx(k, S['c2'], (g * (L + .035 * fs), h + .26 * fs, 0), (.07 * fs, .07 * fs, .1 * fs)))
        else: lat(k, [(.13 * fs, h - .07), (.1 * fs, h + .06), (.13 * fs, h + .1), (.05 * fs, h + .19), (0, h + .27)], [S['g'], T, BRZ, BRZ], 6)
        if stirn:
            y = Y(0) - .025
            for q in range(4):
                if q % 2 and jg == 0: continue
                a, b = (A, B) if q % 2 == 0 else (B, A); m = max(3, round(2 * a / .27))
                with k.at((0, 0, 0), q * PI / 2): [disc(k, S['s'] if i % 2 else T, (-a + 2 * a * (i + .5) / m, y + .005, b + .012), .042 * min(1.15, .5 + fs * .55), 6) for i in range(m)]
def qkranz(k, p, w, d, w2, d2, h, over=.3, n=2, fs=1.):
    """Dachkranz zwischen zwei Geschossen"""
    p = (p[0], p[1] + .09, p[2]); E.kranz(k, p, w, d, w2, d2, h, over, n, .36, .03, .14, QIN, (), False, dick=.06); A, B = w / 2 + over, d / 2 + over; y = E._Y(h, .14, over / (A - w2 / 2 + .01))(0) - .02
    with k.at(p):
        for q in range(4):
            a, b = (A, B) if q % 2 == 0 else (B, A); m = max(3, round(2 * a / .27))
            with k.at((0, 0, 0), q * PI / 2): [disc(k, QIN['s'] if i % 2 else T, (-a + 2 * a * (i + .5) / m, y, b + .012), .042, 6) for i in range(m)]
def rundach(k, p, r, h, c=QIN, n=12, spitze_=True):
    """Kegeldach der Speicher und Rundtempel, graue Ziegelringe"""
    lat(k, [(r, 0), (r * .98, .045), (r * .66, h * .4), (r * .64, h * .44), (r * .32, h * .74), (r * .3, h * .78), (.05, h)], [c['s'], c['c2'], c['g'], c['c'], c['g'], c['c2']], n, p); k.add([(p[0] + math.sin(i / n * TAU) * r, p[1] - .002, p[2] + math.cos(i / n * TAU) * r) for i in range(n)], [tuple(range(n))[::-1]], c['u']); spitze_ and lat(k, [(.09, h - .05), (.1, h + .05), (.055, h + .08), (.07, h + .15), (0, h + .24)], [T, T, BRZ, BRZ], 7, p)
def feld49(k, a, x, y, w, h):
    """Wandfeld: c Gitterfenster (C erleuchtet), w Lehm mit Farbrest, t Bohlentür, v offene Tür mit Tuch in Spielerfarbe, g Falttüren (G erleuchtet), b rote Bretter, o offen, z Wolkenband gemalt"""
    if a in 'cC':
        qd(k, BALK, (x, y + h * .36, .008), (w * .8, h * .52)); qd(k, E.GL if a == 'C' else DUNK, (x, y + h * .41, .014), (w * .7, h * .42), 'g' if a == 'C' else 'v'); n = max(2, round(w / .13)); [qd(k, ROTS, (x - w * .35 + w * .7 * (i + .5) / n, y + h * .41, .02), (.022, h * .42)) for i in range(n)]; qd(k, ROTS, (x, y + h * .6, .022), (w * .7, .022))
    elif a in 'gG':
        q = max(2, round(w / .22)); u = w / q
        for i in range(q): X = x - w / 2 + u * (i + .5); qd(k, ROTS if i % 2 else ROTS2, (X, y, .012), (u - .014, h)); qd(k, E.GL if a == 'G' else DUNK, (X, y + h * .45, .018), (u * .62, h * .43), 'g' if a == 'G' else 'v'); [qd(k, BALK, (X, y + h * v, .023), (u * .62, .02)) for v in (.58, .72)]; k.ball(BRZ, (X, y + h * .3, .025), .02, 0)
    elif a == 't': [qd(k, (ROTS2, ROTS)[i % 2], (x + w * (i - 1.5) / 4, y, .012), (w / 4 - .01, h)) for i in range(4)]; [qd(k, BRZ3, (x, y + h * v, .018), (w, .045)) for v in (.2, .75)]; [k.ball(BRZ, (x + e * .055, y + h * .48, .028), .024, 0) for e in (1, -1)]
    elif a in 'vo':
        qd(k, DUNK, (x, y, .01), (w, h))
        if a == 'v': E.zwei(k, [(x - w * .5, y + h * .42, .07), (x, y + h * .34, .06), (x + w * .5, y + h * .42, .07), (x + w * .5, y + h, .03), (x - w * .5, y + h, .03)], T); qd(k, KNO, (x, y + h * .86, .062), (w, .035))
    elif a == 'b': n = max(2, round(w / .17)); [qd(k, mix(ROTS, ROTS2, k.R()), (x - w / 2 + w * (i + .5) / n, y, .01), (w / n - .012, h)) for i in range(n)]
    elif a == 'z': qd(k, KNO, (x, y + h * .3, .008), (w * .82, h * .44)); [qd(k, c, (x - w * .3 + w * .2 * i, y + h * (.42 + .1 * (i % 2)), .013), (w * .14, h * .12)) for i, c in enumerate((T, TON2, T, TON2))]
    elif a == 'w': qd(k, LEHM2, (x, y + h * .3, .006), (w, .02)); qd(k, LEHM2, (x, y + h * .64, .006), (w, .02))
def bau49(k, p, w, d, h, vorn='cvc', seite='wc', hinten='wcw', ry=0, c=LEHM3, brett=True, rot=True):
    """Hauskörper: Lehmwände zwischen roten Ständern, schwarzer Schwellbalken, oben Balken in Spielerfarbe"""
    with k.at(p, ry):
        bx(k, c, (0, 0, 0), (w, h, d))
        for q, code in ((0, vorn), (1, seite), (2, hinten), (3, seite)):
            if not code: continue
            W, D = (w, d) if q % 2 == 0 else (d, w); m = len(code); u = W / m
            with k.at((0, 0, 0), q * PI / 2), k.at((0, 0, D / 2)): pl(k, BALK, (0, 0, 0), (W + .06, .07, .045)); pl(k, BALK, (0, h - .12, 0), (W + .06, .12, .04)); [pl(k, ROTS if rot else BALK2, (-W / 2 + u * i, .05, 0), (.07, h - .12, .05)) for i in range(m + 1)]; [feld49(k, a, -W / 2 + u * (i + .5), .07, u - .09, h - .2) for i, a in enumerate(code)]
        brett and bx(k, T, (0, h - .12, 0), (w + .11, .07, d + .11))
def halle(k, p, w, d, hw, rh, vorn='cGvGc', seite='wcw', hinten='wcwcw', over=.3, nx=None, laube=.34, gi=.55, zier=1, fs=1.):
    """Halle mit Säulenreihe vor der Front und geradem grauem Dach"""
    with k.at(p):
        bau49(k, (0, 0, -laube / 2), w - .1, d - laube, hw, vorn, seite, hinten, brett=False); nx = nx or max(3, round(w / .72) + 1); [saeule(k, (-w / 2 + .06 + (w - .12) * i / (nx - 1), 0, d / 2 - .04), hw, .05 * min(1.1, .5 + fs * .5), band=i in (0, nx - 1)) for i in range(nx)]
        bx(k, BALK, (0, hw - .07, 0), (w + .06, .09, d + .06)); bx(k, T, (0, hw - .055, 0), (w + .085, .06, d + .085)); qdach(k, (0, hw + .02, 0), w, d, rh, over, gi=gi, zier=zier, fs=fs)
def que(k, p, h=1.5, s=1., ry=0):
    """Torturm (Que): schlanker Lehmturm auf Steinsockel, Holzkranz, kleines Dach mit Stufe"""
    with k.at(p, ry, s): bx(k, STN, (0, 0, 0), (.58, .1, .5)); lehm(k, (0, .1, 0), .5, h - .1, .42, 0, .05, loch=False); qd(k, T, (0, h * .3, .206), (.2, h * .42)); maske(k, (0, h * .3 + h * .24, .211), .75); bx(k, BALK, (0, h, 0), (.5, .06, .42)); bx(k, ROTS, (0, h + .06, 0), (.42, .15, .34)); [qd(k, E.GL, (x, h + .09, .172), (.1, .09), 'g') for x in (-.11, .11)]; bx(k, T, (0, h + .165, 0), (.5, .05, .42)); qdach(k, (0, h + .22, 0), .46, .36, .3, .16, gi=None, n=2, fs=.6)
def rahmentor(k, p, w=1., h=1.2, ry=0):
    """Hoftor: zwei rote Pfosten, Balken in Spielerfarbe, kleines Ziegeldach"""
    with k.at(p, ry): [saeule(k, (e * w / 2, 0, 0), h, .055, kopf=False) for e in (1, -1)]; bx(k, BALK, (0, h - .2, 0), (w + .3, .08, .09)); bx(k, T, (0, h - .1, 0), (w + .36, .09, .1)); qdach(k, (0, h, 0), w + .2, .16, .24, .14, gi=0, n=2, fs=.6, s=.4)
def lehmzaun(k, a, b, h=.45, t=.2, ziegel=True):
    """Hofmauer aus Lehm mit Ziegelkappe"""
    L = math.dist(a, b); ry = -math.atan2(b[1] - a[1], b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), ry):
        lehm(k, (0, 0, 0), L, h, t, 0, .015, max(2, round(h / .15)), False)
        if ziegel: [E.ori(k, [(-L / 2 - .03, h - .01, e * (t / 2 + .06)), (L / 2 + .03, h - .01, e * (t / 2 + .06)), (L / 2 + .03, h + .1, 0), (-L / 2 - .03, h + .1, 0)], QIN['c2' if e > 0 else 'c'], (0, 1, e)) for e in (1, -1)]; [E.ori(k, [(g * (L / 2 + .03), h - .01, -t / 2 - .06), (g * (L / 2 + .03), h - .01, t / 2 + .06), (g * (L / 2 + .03), h + .1, 0)], QIN['g'], (g, 0, 0)) for g in (1, -1)]; bx(k, QIN['g'], (0, h + .075, 0), (L + .08, .05, .07))
# ====================================================================== Tonfiguren, Bronze, Hof
def krieger(k, p, ry=0, s=1., art=0, farbe=T, ton=TON, platte=True):
    """Tonkrieger als Standbild auf Fußplatte: 0 mit Hellebarde, 1 kniender Schütze, 2 General mit Schwert, 3 schlicht in der Grube, 4 frisch geformt ohne Farbe"""
    t2, t3 = tint(ton, .82), tint(ton, 1.16)
    with k.at(p, ry, s):
        platte and bx(k, t2, (0, 0, 0), (.24, .035, .22)); y = .03 if platte else 0
        if art == 1:
            lat(k, [(.135, 0), (.12, .1), (.085, .15), (.1, .19), (.09, .3), (.045, .345)], [t3, t2, farbe, ton, farbe], 6, (0, y, 0)); bx(k, t2, (.05, y, .11), (.07, .14, .1)); bx(k, SCHW, (.02, y + .2, .15), (.03, .03, .26)); E.zwei(k, [(-.13, y + .21, .18), (.02, y + .21, .27), (.17, y + .21, .18), (.02, y + .22, .235)], SCHW); h = y + .4
        else:
            bx(k, t2, (0, y, .01), (.13, .07, .13)); lat(k, [(.115, .05), (.105, .1), (.075, .2), (.092, .23), (.094, .34), (.045, .395)] if art != 3 else [(.11, 0), (.075, .2), (.09, .32), (.045, .385)], ([farbe, farbe, t2, t2, farbe] if art != 4 else [ton, ton, t2, t3, ton]) if art != 3 else [farbe if farbe is T else t3, t2, ton], 6 if art != 3 else 5, (0, y, 0)); h = y + .45
            if art != 3: [k.rod(farbe if art != 4 else ton, (e * .095, y + .345, 0), (e * .115, y + .2, .05), .034, 4, .8, m=mt(farbe) if art != 4 else 'v') for e in (1, -1)]
            if art == 0: k.rod(BALK, (.13, y, .07), (.13, y + .92, .07), .012, 3); E.zwei(k, [(.13, y + .74, .07), (.13, y + .86, .07), (.13, y + .83, .25), (.13, y + .78, .26)], BRZ); k.cone(BRZ, (.13, y + .9, .07), .02, .13, 3)
            if art == 2: k.rod(BRZ, (0, y + .04, .125), (0, y + .28, .115), .014, 4); bx(k, BRZ2, (0, y + .27, .115), (.07, .02, .03)); [k.ball(ton, (e * .02, y + .29, .115), .03, 0) for e in (1, -1)]
        lat(k, [(.038, h - .062), (.06, h - .025), (.057, h + .035)], ton, 6, ph=PI / 6, cap=False); k.cone(tint(ton, .7), (0, h + .025, -.004), .066, .055, 6); art != 3 and [k.add([(e * .021 - .008, h - .004, .0535), (e * .021 + .008, h - .004, .0535), (e * .021 + .008, h + .015, .0525), (e * .021 - .008, h + .015, .0525)], [(0, 1, 2, 3)], 0x22160f if art != 4 else TON4, jit=0) for e in (1, -1)]
        if art == 2: bx(k, tint(ton, .55), (0, h + .052, -.01), (.105, .024, .13)); E.zwei(k, [(-.045, h + .07, -.045), (.045, h + .07, -.045), (.075, h + .115, -.12), (0, h + .098, -.115), (-.075, h + .115, -.12)], T)
        else: k.ball(tint(ton, .7), (.034, h + .085, -.01), .026, 0)
def gaul49(k, p, ry=0, s=1., c=TON2, tuch_=True): nag(k, p, ry, c, s, tuch_, tint(c, .72), 'horse')
def torschild(k, ry):
    """Bemaltes Feld mit Tigermaske auf dem Torflügel"""
    with k.at((0, 0, 0), ry): qd(k, T, (0, .3, .05), (.5, .64)); maske(k, (0, .62, .056), 1.9)
def maske(k, p, s=1., ry=0, rx=0.):
    """Goldene Tigermaske (Taotie) als Zeichen auf Tuch und Wand, ohne Scheibe dahinter; .2 breit bei s = 1"""
    f = lambda Q, d, c: k.add([(x, y, d / s) for x, y in Q], [tuple(range(len(Q)))], c, jit=0)
    with k.at(p, ry, s, rx): f([(-.1, .1), (-.106, -.025), (-.052, -.101), (.052, -.101), (.106, -.025), (.1, .1), (.032, .061), (-.032, .061)], 0, 0x2a1f19); f([(-.085, .075), (-.09, -.02), (-.045, -.085), (.045, -.085), (.09, -.02), (.085, .075), (.03, .045), (-.03, .045)], .005, 0xd9b04a); [f([(e * .058, .025), (e * .02, .005), (e * .022, -.02), (e * .055, -.005)][::e], .01, 0x2a1f19) for e in (1, -1)]; f([(-.032, -.062), (.032, -.062), (.032, -.047), (-.032, -.047)], .01, 0x2a1f19)
def banner49(k, p, h=1.9, w=.36, l=1.0, ry=0, r=1):
    """Langes schmales Heerbanner am Querarm, Zungen unten, Bronzescheibe"""
    with k.at(p, ry):
        k.rod(BALK, (0, 0, 0), (0, h, 0), .032, 5, .8); k.cone(BRZ, (0, h - .01, 0), .04, .13, 5); k.rod(BALK, (0, h - .07, 0), (r * (w + .06), h - .07, 0), .018, 4); x0, x1 = sorted((r * .04, r * (w + .04))); m = 3; f = lambda j: (h - .08 - l * j / m, (0, .03, -.015, .035)[j])
        for j in range(m): (ya, za), (yb, zb) = f(j), f(j + 1); E.zwei(k, [(x0, yb, zb), (x1, yb, zb), (x1, ya, za), (x0, ya, za)], T)
        [E.zwei(k, [(x0 + (x1 - x0) * i / 3, f(3)[0] + .002, .035), (x0 + (x1 - x0) * (i + 1) / 3, f(3)[0] + .002, .035), (x0 + (x1 - x0) * (i + .5) / 3, f(3)[0] - .12, .045)], T) for i in range(3)]
        X = (x0 + x1) / 2; [maske(k, (X, h - .08 - l * .42, .02 + e * .026), w * 3.1, 0 if e > 0 else PI) for e in (1, -1)]; bx(k, BALK2, (X, h - .15, .004), (w + .01, .05, .03))
def ding(k, p, s=1., feuer=False):
    """Bronzener Dreifußkessel mit Henkeln"""
    with k.at(p, 0, s): [k.rod(BRZ3, (math.sin(a) * .15, 0, math.cos(a) * .15), (math.sin(a) * .12, .2, math.cos(a) * .12), .032, 5, 1.2) for a in (0, 2.1, 4.2)]; lat(k, [(.1, .15), (.19, .22), (.2, .34), (.225, .37)], [BRZ3, BRZ2, BRZ], 9, cap=EMBER if feuer else DUNK); [k.tube(BRZ, [(e * .19, .36, -.06), (e * .22, .48, -.05), (e * .22, .48, .05), (e * .19, .36, .06)], .018, 4) for e in (1, -1)]; feuer and (k.mark('fire', (0, .4, 0)), k.mark('smoke', (0, .6, 0)))
def glocken(k, p, ry=0, n=4, w=1.0):
    """Glockenspiel (Bianzhong): Bronzeglocken am roten Balken"""
    with k.at(p, ry): [(bx(k, BALK, (e * w / 2, 0, 0), (.16, .06, .3)), k.rod(ROTS, (e * w / 2, .05, 0), (e * w / 2, .84, 0), .032, 5)) for e in (1, -1)]; [bx(k, c, (0, y, 0), (w + .2, .065, .075)) for y, c in ((.8, T), (.44, ROTS))]; [lat(k, [(.075 - .008 * i, 0), (.055 - .006 * i, .17 - .015 * i)], BRZ2 if i % 2 else BRZ, 6, (-w / 2 + w * (i + .6) / n * .97, .6 + .012 * i, 0), s=(1, 1, .75)) for i in range(n)]; [lat(k, [(.045, 0), (.034, .1)], BRZ, 5, (-w / 2 + w * (i + .6) / (n + 1), .32, 0)) for i in range(n + 1)]
def trommel49(k, p, s=1., ry=0):
    """Große Kriegstrommel auf Pfahl mit Vogelfuß, Bespannung hell"""
    with k.at(p, ry, s): bx(k, BALK, (0, 0, 0), (.46, .06, .1)); bx(k, BALK, (0, 0, 0), (.1, .06, .46)); k.rod(ROTS, (0, .05, 0), (0, .95, 0), .03, 5); lat(k, [(.22, -.2), (.27, -.08), (.27, .08), (.22, .2)], [ROTS, T, ROTS], 10, (0, .62, 0), rx=PI / 2, cap=0xc79a62); E.ori(k, [(math.sin(i / 10 * TAU) * .22, .62 + math.cos(i / 10 * TAU) * .22, -.201) for i in range(10)], 0xc79a62, (0, 0, -1)); k.cone(BRZ, (0, .93, 0), .05, .12, 5)
def ofen49(k, p, s=1., ry=0, rauch=True):
    """Brennofen: bauchige Lehmkuppel mit Feuerloch, Schlot"""
    with k.at(p, ry, s): lat(k, [(.5, 0), (.54, .16), (.48, .4), (.3, .6), (.14, .68)], [LEHM2, LEHM, LEHM2, LEHM4], 10, cap=False); lat(k, [(.15, .62), (.12, .95), (.14, .96), (.14, 1.02)], [LEHM4, LEHM2, LEHMD], 7, cap=DUNK); lat(k, [(.548, .15), (.52, .23)], T, 10, cap=False); bx(k, LEHM4, (0, 0, .47), (.42, .42, .14)); qd(k, DUNK, (0, .03, .543), (.26, .3)); k.ball(EMBER, (0, .1, .54), .085, 0, m='g'); k.mark('fire', (0, .12, .58)); rauch and k.mark('smoke', (0, 1.08, 0))
def krug49(k, p, s=1., c=None): c = c or mix(TON2, TON3, k.R()); lat(k, [(.07, 0), (.14, .11), (.14, .2), (.08, .29), (.1, .33)], [c, tint(c, 1.12), c, tint(c, .85)], 7, p, k.R(), DUNK, s=s)
def tonhaufen(k, p, s=1.): [k.blob(c, (p[0] + x * s, p[1] + y * s, p[2] + z * s), (r * s, r * .7 * s, r * s), 0, .12) for x, y, z, r, c in ((0, .06, 0, .2, TON), (.18, .03, .06, .13, TON2), (-.15, .04, .08, .14, TON3))]
def ziegelstapel(k, p, ry=0, n=4, m=3, c=(TON2, TON)):
    with k.at(p, ry): [bx(k, mix(*c, k.R()), (-.3 + .2 * i + (.05 if j % 2 else 0), .085 * j, 0), (.18, .075, .2)) for j in range(m) for i in range(n - (j > 1))]
def zypresse(k, p, h=1.1, s=1.): x, y, z = p; k.rod(BALK2, p, (x, y + h * .25, z), .04 * s, 5); lat(k, [(.13, .1), (.2, .26), (.15, .62), (0, 1.)], [0x4d6a3c, 0x5c7b45, 0x6b8a4e], 7, (x, y, z), k.R(), s=(s * h, h, s * h), jit=.08)
def kiefer49(k, p, s=1.): E.kiefer(k, p, s)
def staender(k, p, ry=0, w=.8, n=5):
    """Waffenbock mit Hellebarden und Speeren aus Bronze"""
    with k.at(p, ry):
        [k.beam(BALK, (e * w / 2, 0, q * .13), (e * w / 2, .55, 0), .045, .045, 0) for e in (1, -1) for q in (1, -1)]; [bx(k, ROTS, (0, y, 0), (w + .1, .05, .06)) for y in (.2, .5)]
        for i in range(n): x = -w / 2 + w * (i + .5) / n; k.rod(BALK2, (x, .02, .06), (x, .98, 0), .015, 4); k.cone(T, (x, .84, 0), .035, .09, 5, m='t'); k.cone(BRZ, (x, .97, 0), .024, .17, 4); i % 2 == 0 and E.zwei(k, [(x, .9, 0), (x, .98, 0), (x + .15, .95, 0), (x + .16, .91, 0)], BRZ)
def bogenbock(k, p, ry=0, n=3):
    """Gestell mit hängenden Armbrüsten"""
    with k.at(p, ry):
        w = n * .34; [k.rod(ROTS, (e * w / 2, 0, 0), (e * w / 2, .82, 0), .03, 5) for e in (1, -1)]; bx(k, T, (0, .76, 0), (w + .12, .05, .05))
        for i in range(n): x = -w / 2 + w * (i + .5) / n; bx(k, BALK2, (x, .3, .03), (.04, .44, .04)); k.tube(SCHW, [(x - .15, .55, .06), (x - .08, .66, .05), (x + .08, .66, .05), (x + .15, .55, .06)], .015, 4); k.rod(KNO, (x - .15, .55, .06), (x + .15, .55, .06), .005, 3); bx(k, BRZ, (x, .42, .055), (.03, .05, .02))
def wagen49(k, p, ry=0, schirm=True, s=1.):
    """Abgestellter Streitwagen, Deichsel nach +z, Schirm in Spielerfarbe"""
    with k.at(p, ry, s):
        for e in (1, -1): lat(k, [(.27, -.02), (.27, .02)], BRZ3, 10, (e * .4, .27, 0), rz=PI / 2, cap=False); [k.beam(BALK2, (e * .4, .27 - math.cos(a) * .25, -math.sin(a) * .25), (e * .4, .27 + math.cos(a) * .25, math.sin(a) * .25), .03, .025, 0) for a in (0, 1.05, 2.1)]; [E.ori(k, [(e * .4 + g * .021, .27 + math.cos(i / 10 * TAU) * q, math.sin(i / 10 * TAU) * q) for i in range(10)][::1], c, (g, 0, 0)) for g in (1, -1) for q, c in ((.05, BRZ),)]; [E.zwei(k, [(e * .4, .27 + math.cos(i / 10 * TAU) * .27, math.sin(i / 10 * TAU) * .27), (e * .4, .27 + math.cos((i + 1) / 10 * TAU) * .27, math.sin((i + 1) / 10 * TAU) * .27), (e * .4, .27 + math.cos((i + 1) / 10 * TAU) * .22, math.sin((i + 1) / 10 * TAU) * .22), (e * .4, .27 + math.cos(i / 10 * TAU) * .22, math.sin(i / 10 * TAU) * .22)], BRZ) for i in range(10)]
        k.rod(BALK, (-.44, .27, 0), (.44, .27, 0), .025, 5); bx(k, BALK2, (0, .3, 0), (.64, .05, .5)); bx(k, T, (0, .35, .24), (.64, .26, .035)); [bx(k, T, (e * .31, .35, 0), (.035, .2, .48)) for e in (1, -1)]; bx(k, BRZ, (0, .6, .24), (.68, .035, .05)); k.beam(BALK2, (0, .3, .2), (0, .12, 1.15), .05, .05, 0); bx(k, BALK2, (0, .1, 1.1), (.62, .04, .05))
        if schirm: k.rod(BRZ, (0, .34, -.05), (0, 1.12, -.05), .018, 5); lat(k, [(.44, 1.02), (.42, 1.06), (0, 1.17)], [KNO, T], 10, (0, 0, -.05)); k.add([(math.sin(i / 10 * TAU) * .44, 1.02, math.cos(i / 10 * TAU) * .44 - .05) for i in range(10)], [tuple(range(10))[::-1]], TON2)
def fackel(k, p, h=.75):
    """Bronzene Feuerschale auf Pfahl"""
    x, y, z = p; k.rod(BALK, p, (x, y + h, z), .03, 5); lat(k, [(.05, 0), (.13, .1)], BRZ3, 7, (x, y + h - .02, z), cap=DUNK); k.ball(0xffb04a, (x, y + h + .12, z), (.075, .1, .075), 0, .1, m='g'); k.mark('fire', (x, y + h + .1, z))
def loess(k, p, w, h, d, ry=0):
    """Lösswand mit gewölbten Höhlentüren: Block mit Grasdecke"""
    with k.at(p, ry): lehm(k, (0, 0, 0), w, h, d, 0, .1, max(4, round(h / .2)), False); bx(k, GRAS, (0, h - .02, 0), (w - .14, .07, d - .14)); [lat(k, [(.09, 0), (.05, .05)], GRAS2, 6, (k.R(-w * .4, w * .4), h + .04, k.R(-d * .3, d * .3))) for _ in range(4)]
def hoehlentuer(k, p, w=.5, h=.7, ry=0, art='t'):
    """Bogentür im Löss: Ziegelbogen, Gitter oben, Tuch oder Tür"""
    with k.at(p, ry):
        O = lambda q, z: [(-w / 2 * q, 0, z), (w / 2 * q, 0, z)] + [(w / 2 * q * math.cos(a), h - w / 2 + w / 2 * q * math.sin(a), z) for a in (0, .5, 1.05, PI / 2, 2.09, 2.64, PI)]; E.ori(k, O(1.28, .02), QIN['c2'], (0, 0, 1)); E.ori(k, O(1.0, .03), DUNK if art == 'v' else BALK, (0, 0, 1)); E.ori(k, [(w / 2 * .82 * math.cos(a), h - w / 2 + .03 + w / 2 * .8 * math.sin(a), .036) for a in (0, .5, 1.05, PI / 2, 2.09, 2.64, PI)], E.GL, (0, 0, 1), 'g'); [qd(k, ROTS, (x * w * .2, h - w / 2 + .02, .042), (.02, w * .36)) for x in (-1, 0, 1)]
        if art == 'v': E.zwei(k, [(-w / 2, h * .2, .09), (0, h * .14, .08), (w / 2, h * .2, .09), (w / 2, h - w / 2 + .02, .045), (-w / 2, h - w / 2 + .02, .045)], T)
        else: [qd(k, (ROTS, ROTS2)[i % 2], (-w * .36 + w * .24 * i, 0, .038), (w * .22, h - w / 2)) for i in range(4)]
def zinne49(k, x0, x1, z, y, n=None, ax=0, c=LEHM3, h=.18):
    """Brustwehr mit Lücken"""
    L = abs(x1 - x0); n = n or max(2, round(L / .32)); [bx(k, c if i % 2 else LEHM, (z, y, x0 + (x1 - x0) * (i + .5) / n) if ax else (x0 + (x1 - x0) * (i + .5) / n, y, z), (.12, h, L / n * .62) if ax else (L / n * .62, h, .12)) for i in range(n)]
def marktstand(k, p, ry=0, w=.9, waren='krug', c=T):
    """Stand mit rotem Gestell und schrägem Tuch"""
    with k.at(p, ry):
        [k.rod(ROTS, (x * w / 2, 0, z), (x * w / 2, h, z), .028, 5) for x in (1, -1) for z, h in ((.26, .78), (-.26, .98))]; m = 4
        for i in range(m): x0, x1 = -w / 2 - .06 + (w + .12) * i / m, -w / 2 - .06 + (w + .12) * (i + 1) / m; q = c if i % 2 == 0 else KNO; E.zwei(k, [(x0, .74, .38), (x1, .74, .38), (x1, 1.02, -.32), (x0, 1.02, -.32)], q); E.zwei(k, [(x0, .74, .38), (x1, .74, .38), ((x0 + x1) / 2, .64, .39)], q)
        bx(k, DIEL, (0, .28, .02), (w, .05, .44)); bx(k, BALK2, (0, 0, .02), (w - .1, .28, .34))
        for i in range(4):
            x = -w * .37 + w * .247 * i
            if waren == 'krug': krug49(k, (x, .33, .02), .62)
            elif waren == 'figur': krieger(k, (x, .33, .04), 0, .42, 4 if i % 2 else 3, T, TON, False)
            elif waren == 'seide': k.rod((T, KNO, PUR, GSP)[i], (x, .375, -.13), (x, .375, .17), .055, 6, m='t' if i == 0 else 'v')
            elif waren == 'korn': korb(k, (x, .33, .02), .72, (0xe0b84e, 0xc8702e, 0xeadfa8, 0x8fae4a)[i])
            else: lat(k, [(.05, 0), (.03, .05), (.075, .1), (.085, .15)], (BRZ, BRZ2)[i % 2], 7, (x, .33, .02), cap=DUNK)
def handwerker(k, p, ry=0, c=T): leute(k, p, ry, c, TON, 1.); k.cone(HAAR, (p[0], p[1] + .43, p[2]), .05, .06, 5)
def formgestell(k, p, ry=0, w=1.2):
    """Trockengestell unter Strohdach: Beine, Rümpfe und Köpfe der Tonkrieger als Gussteile, sauber aufgereiht"""
    with k.at(p, ry): [k.rod(BALK2, (x * w / 2, 0, z * .22), (x * w / 2, .92, z * .22), .028, 5) for x in (1, -1) for z in (1, -1)]; [bx(k, DIEL, (0, y, 0), (w, .04, .42)) for y in (.1, .5)]; n = round(w / .24); [lat(k, [(.075, 0), (.06, .12), (.08, .22), (.035, .27)], (TON, TON3)[i % 2], 6, (-w / 2 + w * (i + .5) / n, .14, 0)) for i in range(n)]; [lat(k, [(.05, 0), (.062, .05), (.055, .1), (.02, .14)], (TON3, TON)[i % 2], 6, (-w / 2 + w * (i + .5) / n, .54, .02)) for i in range(n)]; [E.zwei(k, [(-w / 2 - .1, .86, e * .38), (w / 2 + .1, .86, e * .38), (w / 2 + .1, 1.06, 0), (-w / 2 - .1, 1.06, 0)], (0xb59a5c, 0xc9ae6c)[e > 0]) for e in (1, -1)]
# ====================================================================== Haupthallen
def hall_0_49(k):                                                       # Lager: Lehmhalle auf niedriger Terrasse, Brennofen, erste Tonkrieger, Hofmauer
    bod(k, 5.85, 5.85, ERD49); terrasse(k, (-.2, 0, -1.45), 3.7, 2.0, .2, (0,), .8, 2); halle(k, (-.2, .2, -1.5), 3.2, 1.6, .74, .95, 'cwvwc', 'wcw', 'wcwcw', .32, 5, .36, .5)
    ofen49(k, (2.15, 0, .15), 1.1, -.5); tonhaufen(k, (1.5, 0, 1.15), 1.2); formgestell(k, (2.05, 0, 1.75), -.35, 1.1); [krieger(k, (-.2 + e * .72, 0, .0), 0, 1.35, 0) for e in (1, -1)]; [krieger(k, (-2.2 + i * .42, 0, .75), .2, 1.05, 4) for i in range(3)]
    lehmzaun(k, (-2.7, -2.4), (-2.7, .3), .42); lehmzaun(k, (-2.7, 2.45), (-.75, 2.45), .42); banner49(k, (-.75, 0, 1.95), 2.0, .4, 1.05); banner49(k, (.6, 0, 1.95), 2.0, .4, 1.05, r=-1); [krug49(k, (x, 0, z), s) for x, z, s in ((-2.35, 1.75, 1.1), (-2.05, 1.9, .85), (-2.35, 2.05, .8))]; zypresse(k, (2.45, 0, -2.2), 1.6); zypresse(k, (2.35, 0, -1.2), 1.25); feuerstelle(k, (.1, 0, 1.25)); handwerker(k, (1.3, 0, 1.65), .8); k.mark('spots', (0, 0, 2.3), PI)
def hall_1_49(k):                                                       # Dorf: Amtshalle auf zwei Terrassen, Tortürme, Werkhof mit Ofen, Glockenspiel, Seitenhaus
    bod(k, 5.85, 5.85, ERD49); terrasse(k, (0, 0, -1.25), 4.6, 2.7, .24, (0,), 1.0, 2); terrasse(k, (0, .24, -1.45), 3.9, 2.05, .26, (0,), .9, 2); halle(k, (0, .5, -1.5), 3.4, 1.65, .84, .7, 'cGGvGGc', 'wcw', 'wcwcwcw', .34, 6, .36, None, 0); bau49(k, (0, 1.72, -1.5), 1.9, .72, .42, 'CzCzC', 'C', 'CCC'); qdach(k, (0, 2.14, -1.5), 1.9, .72, .62, .32, fs=1.05)
    [que(k, (e * 1.3, 0, 2.2), 1.45, 1.05) for e in (1, -1)]; [lehmzaun(k, (e * 1.65, 2.3), (e * 2.72, 2.3), .5) for e in (1, -1)]; [krieger(k, (e * .8, .24, -.12), 0, 1.35, 0 if e > 0 else 2) for e in (1, -1)]; [krieger(k, (e * .62, 0, 1.15), 0, 1.1, 1) for e in (1, -1)]
    with k.at((-2.2, 0, 1.0), PI / 2): bau49(k, (0, 0, 0), 1.6, .7, .62, 'cvc', 'w', 'wcw'); qdach(k, (0, .62, 0), 1.6, .7, .5, .22, fs=.8)
    ofen49(k, (2.2, 0, 1.0), .95, -PI / 2); [krieger(k, (1.55, 0, .75 + i * .4), -.3, .95, 4) for i in range(2)]; glocken(k, (-1.15, 0, .7), .5, 4, .85); ding(k, (0, 0, .55), 1.15, True); banner49(k, (-2.55, 0, 2.6), 2.1, .36, 1.1); banner49(k, (2.55, 0, 2.6), 2.1, .36, 1.1, r=-1); zypresse(k, (2.6, 0, -2.5), 1.5); zypresse(k, (-2.6, 0, -2.5), 1.5); k.mark('spots', (0, 0, 2.7), PI)
def hall_2_49(k):                                                       # Stadt: Palast von Xianyang als Terrassenbau: dreistufiger Lehmkern mit Säulengängen, darauf die Thronhalle, hohe Tortürme, Tonwachen
    bod(k, 5.9, 5.9, ERD49); pfl(k, (0, 0, 1.75), 1.3, 1.9, STN2, LEHM3, .4)
    lehm(k, (0, 0, -.95), 5.1, .62, 3.5, 0, .06, 4); bx(k, STN, (0, .62, -.95), (5.02, .05, 3.42)); stu(k, (0, 0, .78), 1.25, 5, .15, .134, STN2); [bx(k, LEHM2, (e * .7, 0, 1.12), (.12, .42, .7)) for e in (1, -1)]
    # unterer Säulengang um den Kern
    lehm(k, (0, .67, -1.15), 3.7, .78, 2.3, 0, .04, 5, False); X = [-2.0 + i * .667 for i in range(7)]; Z = [-2.45, -1.6, -.75, .1]
    [saeule(k, (x, .67, z), .74, .05, band=z > 0) for x in X for z in (Z[0], Z[-1])]; [saeule(k, (e * 2.0, .67, z), .74, .05) for e in (1, -1) for z in Z[1:-1]]; bx(k, BALK, (0, 1.34, -1.175), (4.16, .09, 2.71)); bx(k, T, (0, 1.36, -1.175), (4.2, .06, 2.75))
    with k.at((0, .67, 0)):
        with k.at((0, 0, .02)): [feld49(k, a, -1.5 + i * .6, .03, .48, .62) for i, a in enumerate('CGvvGC')]
        with k.at((0, 0, -2.32), PI): [feld49(k, a, -1.5 + i * .6, .03, .48, .62) for i, a in enumerate('cbccbc')]
        for e in (1, -1):
            with k.at((e * 1.87, 0, -1.15), e * PI / 2): [feld49(k, a, -.72 + i * .72, .03, .52, .62) for i, a in enumerate('cbc')]
    qkranz(k, (0, 1.49, -1.175), 4.05, 2.6, 3.0, 1.55, .36, .26)
    lehm(k, (0, 1.8, -1.2), 3.05, .2, 1.65, 0, .02, 1, False); bx(k, STN, (0, 1.98, -1.2), (3.1, .04, 1.7)); halle(k, (0, 2.02, -1.25), 2.6, 1.2, .68, .5, 'cGvvGc', 'cwc', 'wcwcw', .3, 6, .3, None, 0); bau49(k, (0, 3.03, -1.25), 1.25, .5, .34, 'CCC', 'C', 'CC'); qdach(k, (0, 3.37, -1.25), 1.25, .5, .5, .28, fs=1.)
    for e in (1, -1):
        que(k, (e * 1.75, 0, 2.15), 1.95, 1.15); krieger(k, (e * .98, .67, .5), 0, 1.35, 0); krieger(k, (e * .86, 0, 1.75), -e * .5, 1.2, 2 if e > 0 else 0); krieger(k, (e * 1.75, .67, .52), 0, 1.15, 1); lehmzaun(k, (e * 2.15, 2.25), (e * 2.78, 2.25), .55); banner49(k, (e * 2.55, .0, 1.35), 2.5, .4, 1.3, r=-e); fackel(k, (e * 1.12, 0, 2.55), .7)
        with k.at((e * 2.3, .67, -.05)): glocken(k, (0, 0, .35), 0, 3, .55) if e > 0 else trommel49(k, (0, 0, .4), .85, .3)
    ding(k, (0, .67, .55), .9, True); k.mark('spots', (0, 0, 2.8), PI)
# ====================================================================== Wohnhäuser
def fhome_49_0(k):                                                      # a: Lehmhaus mit grauem Satteldach, Tonkrieger neben der Tür
    bod(k, 2.85, 2.85, ERD49); lehm(k, (-.1, 0, -.65), 2.05, .1, 1.15, 0, .01, 1, False); bau49(k, (-.1, .1, -.7), 1.8, .85, .6, 'cvw', 'wc', 'wcw', rot=False); qdach(k, (-.1, .7, -.7), 1.8, .85, .62, .24, gi=0, zier=0, fs=.8); krieger(k, (-.45, 0, .05), 0, 1., 0); [krug49(k, (x, 0, z), s) for x, z, s in ((.95, .1, 1.), (.72, .3, .75))]; lehmzaun(k, (-1.25, 1.15), (-.1, 1.15), .34, .16); handwerker(k, (.4, 0, .75), .3); banner49(k, (1.15, 0, 1.0), 1.35, .26, .65, r=-1)
def fhome_49_0_b(k):                                                    # b: Höhlenhaus im Lössboden (Yaodong), zwei Bogentüren, Gras auf dem Dach
    bod(k, 2.85, 2.85, ERD49); loess(k, (0, 0, -.65), 2.45, 1.05, 1.3); [hoehlentuer(k, (x, .0, .0), .56, .78, 0, a) for x, a in ((-.55, 'v'), (.5, 't'))]; bx(k, QIN['c2'], (0, .93, -.03), (2.2, .05, .22)); lehm(k, (.85, 1.03, -.95), .3, .34, .3, 0, .03, 2, False); k.mark('smoke', (.85, 1.5, -.95))
    krieger(k, (0, 0, .28), 0, .95, 1); [krug49(k, (1.0 - .24 * i, 0, .55 + .05 * i), .85) for i in range(2)]; korb(k, (-1.0, 0, .5), 1.1, 0xe0b84e); lehmzaun(k, (.2, 1.2), (1.2, 1.2), .32, .16); banner49(k, (-1.1, 0, 1.0), 1.35, .26, .65); kiefer49(k, (-.7, 1.05, -.8), .4)
    with k.at((0, 0, -1.3), PI): qd(k, DUNK, (.4, .45, .06), (.26, .22)); [qd(k, BALK2, (.4 + x, .45, .066), (.025, .22)) for x in (-.07, 0, .07)]; [bx(k, BALK2, (-.55, y, .06), (.5, .035, .12)) for y in (.3, .52)]; [k.rod(BALK2, (-.55 + e * .22, 0, .1), (-.55 + e * .22, .55, .06), .02, 4) for e in (1, -1)]
def fhome_49_0_c(k):                                                    # c: Töpferhütte: runder Lehmbau mit Kegeldach, kleiner Ofen, Töpferscheibe
    bod(k, 2.85, 2.85, ERD49); lat(k, [(.74, 0), (.72, .16), (.7, .33), (.68, .5), (.67, .64)], [LEHM, LEHM2, LEHM3, LEHM], 12, (-.4, 0, -.55), cap=False); lat(k, [(.705, .54), (.7, .62)], T, 12, (-.4, 0, -.55), cap=False); rundach(k, (-.4, .62, -.55), .92, .75)
    for a, q in ((.2, 'v'), (1.75, 'c'), (PI + .2, 'c'), (4.5, 'c')):
        with k.at((-.4, 0, -.55), a), k.at((0, .02, .712)): bx(k, ROTS, (0, 0 if q == 'v' else .22, -.03), (.46 if q == 'v' else .36, .56 if q == 'v' else .3, .06)); feld49(k, q, 0, 0 if q == 'v' else .06, .36, .52)
    ofen49(k, (.85, 0, -.45), .72, -.3); lat(k, [(.05, 0), (.05, .2), (.17, .2), (.17, .24)], [BALK2, DIEL2, DIEL2], 9, (.35, 0, .6)); lat(k, [(.08, .24), (.09, .32), (.05, .42)], TON3, 7, (.35, 0, .6), cap=DUNK); handwerker(k, (.35, 0, .95), PI); krieger(k, (-1.0, 0, .55), .2, .95, 4); [krug49(k, (1.1, 0, .5 + i * .27), .8) for i in range(2)]; banner49(k, (-1.15, 0, 1.05), 1.35, .26, .65)
def fhome_49_1(k):                                                      # a: Hofhaus: Halle mit Säulen, Seitenflügel, Hofmauer mit Tor
    bod(k, 2.9, 2.9, ERD49); terrasse(k, (-.17, 0, -.8), 2.35, 1.15, .14, (-.1,), .5, 1); halle(k, (-.17, .14, -.82), 1.95, .95, .62, .66, 'cvGc', 'wc', 'wcw', .24, 4, .24, .5, 1, .85)
    with k.at((-1.0, 0, .35), PI / 2): bau49(k, (0, 0, 0), .95, .5, .5, 'cc', 'w', 'cw'); qdach(k, (0, .5, 0), .95, .5, .36, .16, fs=.65)
    lehmzaun(k, (-1.3, 1.2), (-.3, 1.2), .38, .16); lehmzaun(k, (.62, 1.2), (1.3, 1.2), .38, .16); rahmentor(k, (.16, 0, 1.2), .7, .82); krieger(k, (.62, 0, -.02), 0, 1., 0); [krug49(k, (1.15, 0, .2 + i * .25), .85 - .1 * i) for i in range(2)]; zypresse(k, (1.15, 0, .75), .8)
def fhome_49_1_b(k):                                                    # b: Werkstatt der Kriegerbauer: offene Halle mit Figuren in Arbeit, Farbtöpfe, Formteile
    bod(k, 2.9, 2.9, ERD49); lehm(k, (0, 0, -.6), 2.5, .1, 1.5, 0, .01, 1, False); bau49(k, (-.65, .1, -.72), 1.0, 1.05, .66, 'cv', 'wc', 'cw', brett=False); [saeule(k, (x, .1, z), .66, .045) for x in (.35, 1.05) for z in (-.02, -1.18)]; saeule(k, (-1.1, .1, -.02), .66, .045); bx(k, T, (0, .7, -.6), (2.35, .07, 1.3)); qdach(k, (0, .83, -.6), 2.35, 1.3, .7, .22, gi=.5, fs=.85); lehm(k, (.7, .1, -1.16), .7, .5, .1, 0, .0, 3, False)
    krieger(k, (.45, .1, -.55), 0, 1., 4); krieger(k, (.92, .1, -.55), 0, 1., 2); krieger(k, (.6, 0, .55), -.3, 1.05, 0); handwerker(k, (.95, 0, .8), -1.9); [lat(k, [(.05, 0), (.06, .08)], TON2, 6, (.35 + i * .15, 0, .95), cap=c) for i, c in enumerate((T, KNO, GSP, PUR))]; formgestell(k, (-.7, 0, .6), 0, .95); tonhaufen(k, (-1.0, 0, 1.15), .8); banner49(k, (1.2, 0, 1.2), 1.4, .26, .7, r=-1)
def fhome_49_1_c(k):                                                    # c: Bronzegießer: Lehmhaus mit Schmelzofen, Kessel, Glocken im Hof
    bod(k, 2.9, 2.9, ERD49); bau49(k, (-.42, 0, -.8), 1.7, .85, .66, 'cvzc', 'cw', 'wcw'); qdach(k, (-.42, .66, -.8), 1.7, .85, .66, .26, fs=.85); lehm(k, (1.05, 0, -.5), .56, 1.25, .56, 0, .09, 7, False); bx(k, DUNK, (1.05, 1.24, -.5), (.26, .03, .26)); k.mark('smoke', (1.05, 1.4, -.5)); qd(k, DUNK, (1.05, .06, -.205), (.26, .26)); k.ball(EMBER, (1.05, .12, -.2), .08, 0, m='g'); k.mark('fire', (1.05, .14, -.16))
    ding(k, (.55, 0, .35), .95); glocken(k, (-.65, 0, .55), .1, 3, .7); krieger(k, (.05, 0, -.12), 0, .95, 2); bx(k, STN, (1.0, 0, .55), (.34, .2, .24)); [bx(k, BRZ, (.94 + i * .1, .2, .55), (.07, .04, .2)) for i in range(2)]; handwerker(k, (.95, 0, .95), 2.7); banner49(k, (-1.2, 0, 1.1), 1.4, .26, .7)
def fhome_49_2(k):                                                      # a: Turmhaus der Beamten: drei Geschosse über Lehmsockel, Hofmauer mit Tor
    bod(k, 2.95, 2.95, ERD49); lehm(k, (-.15, 0, -.65), 2.0, .5, 1.5, 0, .05, 3); bx(k, STN, (-.15, .5, -.65), (1.94, .045, 1.44)); stu(k, (-.15, 0, .1), .55, 4, .12, .125, STN2); bau49(k, (-.15, .54, -.75), 1.6, .95, .55, 'cGvGc', 'cc', 'wcw'); qkranz(k, (-.15, 1.09, -.75), 1.6, .95, 1.15, .6, .3, .24); bau49(k, (-.15, 1.36, -.75), 1.1, .6, .42, 'CCC', 'C', 'CC'); qdach(k, (-.15, 1.78, -.75), 1.1, .6, .55, .28, fs=.9)
    [krieger(k, (-.15 + e * .52, 0, .42), 0, 1., 0 if e > 0 else 2) for e in (1, -1)]; bau49(k, (1.12, 0, -.4), .42, 1.2, .48, 'c', 'cc', 'w'); qdach(k, (1.12, .48, -.4), 1.2, .42, .3, .14, PI / 2, fs=.6); lehmzaun(k, (-1.3, 1.22), (-.55, 1.22), .4, .16); lehmzaun(k, (.35, 1.22), (1.3, 1.22), .4, .16); rahmentor(k, (-.1, 0, 1.22), .7, .9); zypresse(k, (-1.2, 0, .55), .9); ding(k, (.85, 0, .75), .75)
def fhome_49_2_b(k):                                                    # b: Kaufmannshaus: Laden im Erdgeschoss, Seitenturm (Que), Krüge und Seide
    bod(k, 2.95, 2.95, ERD49); terrasse(k, (0, 0, -.55), 2.6, 1.6, .14, (), 0, 1); bau49(k, (-.3, .14, -.7), 1.8, 1.15, .62, 'ovo', 'cw', 'wcw'); qkranz(k, (-.3, .76, -.7), 1.8, 1.15, 1.55, .9, .2, .26, 1); bau49(k, (-.3, .92, -.7), 1.5, .9, .5, 'CGGC', 'Cc', 'cCc'); qdach(k, (-.3, 1.42, -.7), 1.5, .9, .62, .26, fs=.9); que(k, (.98, .14, -.6), 1.55, .95)
    marktstand(k, (-.75, 0, .62), 0, .85, 'seide'); marktstand(k, (.45, 0, .65), 0, .85, 'krug'); krieger(k, (-.15, 0, .5), 0, 1., 0); handwerker(k, (-.1, 0, 1.15), PI); [krug49(k, (1.18, 0, .3 + i * .27), .95 - i * .1) for i in range(3)]; banner49(k, (-1.25, 0, 1.2), 1.5, .28, .75)
def fhome_49_2_c(k):                                                    # c: Gelehrtenhof: Bibliothekspavillon auf Lehmterrasse, Bambus, Teich, Bambusrollen
    bod(k, 2.95, 2.95, ERD49); lehm(k, (.2, 0, -.75), 2.1, .36, 1.25, 0, .03, 2, False); bx(k, STN, (.2, .36, -.75), (2.08, .04, 1.23)); stu(k, (.2, 0, -.12), .5, 3, .12, .13, STN2); halle(k, (.2, .4, -.78), 1.8, .95, .66, .4, 'cGvGc', 'cw', 'cwc', .24, 4, .24, None, 0, .85); bau49(k, (.2, 1.34, -.78), .8, .4, .3, 'CC', 'C', 'CC'); qdach(k, (.2, 1.64, -.78), .8, .4, .42, .22, gi=None, n=2, fs=.8)
    E.bambus(k, (-1.1, 0, -.6), 6, 1.4); wasser(k, (-.6, 0, .6), .85, .6, rand=STN); krieger(k, (.75, 0, .2), 0, 1., 2); bx(k, ROTS, (.75, 0, .75), (.6, .2, .32)); [k.rod(DIEL2, (.55 + i * .13, .25, .63), (.55 + i * .13, .25, .87), .05, 6) for i in range(3)]; [k.rod(T, (.55 + i * .13, .25, .73), (.55 + i * .13, .25, .77), .053, 6, m='t') for i in range(3)]; lehmzaun(k, (-1.3, 1.22), (-.2, 1.22), .32, .15); banner49(k, (1.2, 0, 1.15), 1.5, .28, .75, r=-1)
# ====================================================================== Volksbau: Grabhügel des Kaisers
def uniq_49(k):                                                         # Abgestufter Grashügel mit Schrein, Eingang zwischen Wächtern, davor zwei offene Gruben mit Reihen von Tonkriegern, Pferden und Lehmstegen
    bod(k, 4.45, 4.45, ERD49, 22); zc = -.85
    for y, w, d, w1, d1, h, c in ((0, 4.0, 2.75, 3.3, 2.1, .85, GRAS), (.85, 2.85, 1.7, 2.2, 1.12, .75, GRAS2), (1.6, 1.8, .86, 1.3, .46, .62, GRAS)):
        stumpf(k, c, (0, y, zc), w, d, w1, d1, h, jit=.05); bx(k, HGR, (0, y + h - .015, zc), (w1 + .03, .04, d1 + .03)); [(lambda e, t, x: k.blob(mix(GRAS3, GRAS2, k.R()), (x * (w / 2 - .1 - (w - w1) / 2 * t), y + h * t, zc + e * (d / 2 - (d - d1) / 2 * t)), (.12, .05, .06), 0, .15))(k.pick((1, -1)), k.R(.15, .7), k.R(-.9, .9)) for _ in range(7)]
    y = 2.22; bau49(k, (0, y, zc), .72, .3, .34, 'cvc', 'c', 'cc'); qdach(k, (0, y + .34, zc), .74, .32, .36, .17, fs=.75); [banner49(k, (e * .56, y, zc + .1), 1.1, .2, .6, r=e) for e in (1, -1)]
    with k.at((0, 0, zc), PI): [bx(k, STN2 if i % 2 else STN, (0, .85 * i / 6, 1.375 - .325 * i / 6 + .0), (.6, .16, .1)) for i in range(1, 6)]; [bx(k, STN2 if i % 2 else STN, (0, .85 + .75 * i / 6, .85 - .29 * i / 6), (.46, .15, .1)) for i in range(1, 6)]      # Stufen auf der Rückseite
    for x, z, h in ((1.45, -.35, .62), (-1.45, -.35, .62), (1.45, -1.5, .7), (-1.45, -1.5, .7)): zypresse(k, (x, .84, z), h)
    [zypresse(k, (e * .92, 1.58, zc + .05), .5) for e in (1, -1)]
    with k.at((0, 0, .36)):                                             # Eingang: Steinrahmen, rote Säulen, Bronzetor, Dach
        lehm(k, (0, 0, -.12), 1.75, .98, .62, 0, .04, 6, False); qd(k, BALK, (0, .02, .195), (.86, .8)); [(qd(k, BRZ2, (e * .2, .03, .2), (.37, .74)), [k.ball(BRZ, (e * (.1 + .1 * i), .2 + .2 * j, .205), .022, 0) for i in range(3) for j in range(3)], disc(k, T, (e * .2, .44, .204), .05, 6)) for e in (1, -1)]; [saeule(k, (e * .62, 0, .36), .98, .06, band=True) for e in (1, -1)]; bx(k, T, (0, .88, .16), (1.62, .09, .56)); qdach(k, (0, 1.02, .1), 1.7, .5, .42, .2, fs=.95, n=2)
    [krieger(k, (e * .98, 0, .98), 0, 1.75, 0 if e > 0 else 2) for e in (1, -1)]; [fackel(k, (e * .36, 0, 1.02), .55) for e in (1, -1)]
    for e in (1, -1):                                                   # Gruben: Lehmrand, dunkler Boden, Stege zwischen den Reihen
        x0, x1, z0, z1 = .42, 2.1, 1.16, 2.12; xm = e * (x0 + x1) / 2; W, D = x1 - x0, z1 - z0; bx(k, 0x6f4e33, (xm, 0, (z0 + z1) / 2), (W, .07, D))
        lehm(k, (xm, 0, z1 - .05), W, .24, .1, 0, .01, 2, False); lehm(k, (xm, 0, z0 + .05), W, .24, .1, 0, .01, 2, False); [lehm(k, (e * x, 0, (z0 + z1) / 2), .1, .24, D - .16, 0, .01, 2, False) for x in (x0 + .05, x1 - .05)]; [bx(k, LEHM2 if i else LEHM, (e * (x0 + W * (i + 1) / 3), .06, (z0 + z1) / 2), (.07, .13, D - .2)) for i in range(2)]
        for i in range(3):
            for s in (-1, 1):
                for j in range(3):
                    x = e * (x0 + W * (i + .5) / 3 + s * .115); z = z0 + .24 + j * .25; f = (T, TON3, TON2)[(i + j + (s > 0)) % 3]; j == 2 and i == 1 and s > 0 or krieger(k, (x, .07, z), 0, .82, 3 if j < 2 else (1 if i != 1 else 0), f if j < 2 else T, k.pick((TON, TON2, 0xa9674a)), False)
        lehmzaun(k, (e * 2.17, -.1), (e * 2.17, .85), .3, .12)
    k.mark('spots', (0, 0, 2.0), PI)
# ====================================================================== Truppen- und Wirtschaftsbauten (3 × 3)
def n49_barracks_0(k):                                                  # Kaserne: Lehmlanghaus, Exerzierfeld mit angetretenen Tonkriegern, Waffenbock
    bod(k, 4.45, 4.45, ERD49); lehm(k, (0, 0, -1.3), 3.7, .14, 1.5, 0, .01, 1, False); halle(k, (0, .14, -1.35), 3.3, 1.2, .72, .8, 'cwvwc', 'wc', 'wcwcw', .26, 5, .28, 0, 0, .95); sand(k, (.1, 0, .85), 2.6, 1.9, LEHM3); [krieger(k, (-.75 + i * .55, .06, .35 + j * .55), 0, 1.05, 3 if j else 0, T if (i + j) % 2 else TON3) for i in range(4) for j in range(2)]; staender(k, (-1.75, 0, .7), PI / 2, .9); trommel49(k, (1.8, 0, .1), .95, -.5); banner49(k, (-1.75, 0, 1.75), 1.9, .36, 1.); banner49(k, (1.8, 0, 1.75), 1.9, .36, 1., r=-1); k.mark('spots', (.1, 0, 1.75), PI)
def n49_barracks_1(k):                                                  # Heerlager: zweigeschossige Halle, Seitenflügel, Mauer mit Tor, General vor den Reihen
    bod(k, 4.45, 4.45, ERD49); lehm(k, (0, 0, -1.3), 4.0, .3, 1.6, 0, .03, 2, False); bx(k, STN, (0, .3, -1.3), (3.96, .04, 1.56)); stu(k, (0, 0, -.5), .8, 3, .12, .11, STN2); halle(k, (0, .34, -1.35), 2.9, 1.25, .74, .52, 'cGwvwGc', 'wc', 'wcwcw', .28, 6, .3, None, 0); bau49(k, (0, 1.42, -1.35), 1.7, .5, .4, 'CzCzC', 'C', 'CCC'); qdach(k, (0, 1.82, -1.35), 1.7, .5, .52, .28, fs=1.)
    for e in (1, -1):
        with k.at((e * 1.85, 0, .45), -e * PI / 2): bau49(k, (0, 0, 0), 1.5, .5, .56, 'cvc', 'w', 'wcw'); qdach(k, (0, .56, 0), 1.5, .5, .4, .17, fs=.7)
        lehmzaun(k, (e * .62, 2.02), (e * 2.05, 2.02), .48, .18); banner49(k, (e * .68, 0, 1.75), 2.0, .36, 1.05, r=e)
    rahmentor(k, (0, 0, 2.02), 1.0, 1.15); [krieger(k, (-.75 + i * .5, 0, .35 + j * .45), 0, 1.0, 3 if j else 0, T if (i + j) % 2 else TON2) for i in range(4) for j in range(2)]; krieger(k, (0, 0, 1.35), PI, 1.15, 2); staender(k, (-1.05, 0, -.12), 0, .6, 4); trommel49(k, (1.2, .34, -.68), .7, 0); k.mark('spots', (.5, 0, 1.6), PI)
def ziel49(k, p, ry=0, s=1.):
    """Lehmscheibe vor Erdwall"""
    with k.at(p, ry, s): lehm(k, (0, 0, -.12), .85, .78, .3, 0, .07, 4, False); [disc(k, c, (0, .42, .09 + i * .008), r, 10) for i, (r, c) in enumerate(((.27, 0xc79a62), (.2, 0xa57743), (.12, 0xd9b27c), (.05, ROTS)))]; [k.rod(BALK2, (x, y, .08), (x * 1.3, y + .05, .34), .011, 3) for x, y in ((.05, .45), (-.09, .36))]
def n49_range_0(k):                                                     # Schützenplatz: Schuppen mit Armbrüsten, Erdwall mit Scheiben, kniende Schützen aus Ton
    bod(k, 4.45, 4.45, ERD49); lehm(k, (-1.1, 0, -1.4), 1.9, .12, 1.3, 0, .01, 1, False); bau49(k, (-1.1, .12, -1.45), 1.6, .95, .66, 'cvc', 'wc', 'wcw'); qdach(k, (-1.1, .78, -1.45), 1.6, .95, .66, .25, fs=.9); [ziel49(k, (x, 0, -1.6), 0, 1.) for x in (.6, 1.6)]; sand(k, (1.1, 0, .1), 1.9, 2.4, LEHM3); [krieger(k, (.6 + i * .55, .06, 1.05), PI, 1.15, 1) for i in range(3)]; bogenbock(k, (-1.3, 0, .25), .2, 3); [bx(k, BALK2, (-1.6 + i * .3, 0, 1.0), (.24, .2, .24)) for i in range(2)]; [k.rod(KNO, (-1.68 + i * .055, .1, 1.0), (-1.68 + i * .055, .42, 1.02), .009, 3) for i in range(8)]; banner49(k, (-1.75, 0, 1.7), 1.9, .36, 1.); krieger(k, (-.45, 0, -.55), 0, 1.1, 0); k.mark('spots', (1.1, 0, 1.6), PI)
def n49_range_1(k):                                                     # Armbrustschule: Lehmterrasse mit offener Schießhalle, zwei Türme, Mauer mit Scheiben
    bod(k, 4.45, 4.45, ERD49); lehm(k, (0, 0, -1.35), 4.0, .36, 1.4, 0, .03, 2, False); bx(k, STN, (0, .36, -1.35), (3.96, .04, 1.36)); stu(k, (0, 0, -.65), .7, 3, .12, .13, STN2); bau49(k, (0, .4, -1.7), 2.6, .55, .72, 'czvzc', 'c', 'wcwcw', brett=False); [saeule(k, (x, .4, -.85), .72, .05, band=True) for x in (-1.25, -.42, .42, 1.25)]; bx(k, T, (0, 1.06, -1.38), (2.72, .07, 1.22)); qdach(k, (0, 1.14, -1.38), 2.65, 1.15, .72, .26, fs=.95); [bogenbock(k, (e * .85, .4, -1.2), 0, 2) for e in (1, -1)]
    for e in (1, -1): que(k, (e * 1.72, .4, -1.35), 1.25, .95); krieger(k, (e * .6, .4, -.78), 0, 1.05, 2); ziel49(k, (e * 1.55, 0, 1.7), PI, .95); banner49(k, (e * 1.95, 0, -.3), 1.9, .34, 1., r=-e)
    sand(k, (0, 0, .7), 3.4, 1.7, LEHM3); [krieger(k, (e * 1.25 + (i - .5) * .5, .06, .35), 0, 1.1, 1) for e in (1, -1) for i in range(2)]; ding(k, (0, 0, .9), .9, True); k.mark('spots', (0, 0, 1.5), PI)
def stall(k, p, w, d, h, n, C, rh=.7):
    """Offener Stall: Lehmrückwand, rote Säulen, Tonpferde schauen aus den Ständen"""
    with k.at(p):
        lehm(k, (0, 0, -d / 2 + .08), w, h, .16, 0, .0, 4, False); [lehm(k, (e * (w / 2 - .06), 0, 0), .12, h, d - .1, 0, .0, 4, False) for e in (1, -1)]; u = (w - .2) / n; [saeule(k, (-w / 2 + .1 + u * i, 0, d / 2 - .08), h, .045, stein=False) for i in range(n + 1)]; bx(k, DUNK, (0, .042, 0), (w - .2, .01, d - .2)); [bx(k, BALK2, (-w / 2 + .1 + u * i, 0, 0), (.04, .4, d - .3)) for i in range(1, n)]
        for i, c in enumerate(C):
            x = -w / 2 + .1 + u * (i + .5); [bx(k, DIEL, (x, y, d / 2 - .1), (u - .1, .05, .04)) for y in (.16, .32)]; c and gaul49(k, (x, .04, -.08), 0, .92, c)
        bx(k, T, (0, h - .1, d / 2 - .06), (w + .04, .08, .08)); qdach(k, (0, h, 0), w, d, rh, .22, gi=0, zier=1, fs=.9)
        with k.at((0, 0, -d / 2), PI): m = max(2, round(w / 1.1)); [(qd(k, DUNK, (-w / 2 + w * (i + .5) / m, h * .45, .006), (.3, .2)), [qd(k, ROTS, (-w / 2 + w * (i + .5) / m + a, h * .45, .012), (.025, .2)) for a in (-.08, 0, .08)]) for i in range(m)]
def n49_stable_0(k):                                                    # Pferdestall: offene Stände mit Tonpferden, abgestellter Wagen, Tränke
    bod(k, 4.45, 4.45, ERD49); stall(k, (-.35, 0, -1.3), 3.0, 1.35, .95, 3, (TON2, None, 0x8a7a6c)); gaul49(k, (-1.2, 0, .75), .7, 1., TON); wagen49(k, (.95, 0, .55), .35); trough(k, (-.1, 0, 1.45), .1, .9, STN); [hayb(k, (1.7, 0, -1.3 + i * .34), .2) for i in range(2)]; krieger(k, (1.55, 0, -.45), 0, 1.1, 0); banner49(k, (-1.8, 0, 1.75), 1.9, .36, 1.); [lehmzaun(k, (-2.0, a), (-2.0, b), .34, .14) for a, b in ((-.3, 1.4),)]; k.mark('spots', (.4, 0, 1.75), PI)
def n49_stable_1(k):                                                    # Marstall der Bronzewagen: lange Stallhalle, Wagenschuppen, Hofmauer, zwei Gespanne
    bod(k, 4.45, 4.45, ERD49); lehm(k, (0, 0, -1.4), 4.05, .16, 1.55, 0, .01, 1, False); stall(k, (-.22, .16, -1.4), 3.4, 1.35, 1.0, 4, (TON2, 0x8a7a6c, TON3, None), .55); bau49(k, (-.22, 1.42, -1.4), 1.3, .5, .4, 'CzC', 'C', 'CC'); qdach(k, (-.22, 1.82, -1.4), 1.3, .5, .46, .25, fs=.9)
    with k.at((1.5, 0, .75)): [saeule(k, (x * .5, 0, z * .62), .95, .045, stein=False) for x in (1, -1) for z in (1, -1)]; bx(k, T, (0, .88, 0), (1.12, .08, 1.36)); qdach(k, (0, .97, 0), 1.3, 1.0, .5, .18, PI / 2, gi=0, fs=.8); wagen49(k, (0, 0, -.25), 0, False)
    wagen49(k, (-.75, 0, .35), -.15); [gaul49(k, (-1.75 + i * .42, 0, 1.25), .1, .92, c) for i, c in enumerate((TON, TON2))]; krieger(k, (.35, 0, .1), 0, 1.15, 2); lehmzaun(k, (-2.02, 2.02), (-.6, 2.02), .4, .16); trough(k, (.35, 0, 1.35), PI / 2, .7, STN); banner49(k, (-.4, 0, 1.95), 1.9, .36, 1.); banner49(k, (.75, 0, 1.95), 1.9, .36, 1., r=-1); hayb(k, (-1.9, 0, -.2), .3); k.mark('spots', (.2, 0, 1.8), PI)
def n49_market_0(k):                                                    # Markt: Stände mit Krügen, Korn, Seide und Tonfiguren vor dem Lagerhaus
    bod(k, 4.45, 4.45, ERD49); bau49(k, (-.6, 0, -1.55), 2.4, .85, .72, 'cvoc', 'wc', 'wcwc'); qdach(k, (-.6, .72, -1.55), 2.4, .85, .64, .26, fs=.95); marktstand(k, (-1.3, 0, .1), .15, 1.0, 'krug'); marktstand(k, (.25, 0, .1), 0, 1.0, 'korn'); marktstand(k, (1.55, 0, -.1), -.3, .95, 'figur'); marktstand(k, (-1.35, 0, 1.4), .1, .95, 'seide'); handwerker(k, (-.5, 0, .85), .4); handwerker(k, (.7, 0, 1.2), -2.4, 0x7a5a44); handwerker(k, (-.35, 0, 1.55), PI, GSP)
    [krug49(k, (1.1 + i * .3, 0, -1.55 + .1 * (i % 2)), 1.15) for i in range(3)]; ballen(k, (1.55, 0, -1.1)); krieger(k, (1.75, 0, 1.0), -.4, 1.1, 0); ding(k, (.75, 0, -.95), .8); banner49(k, (1.75, 0, 1.75), 1.9, .36, 1., r=-1); banner49(k, (-1.95, 0, 1.85), 1.6, .3, .8); k.mark('spots', (.2, 0, 1.75), PI)
def n49_market_1(k):                                                    # Marktturm: Trommelturm über dem Kreuzweg, Ladenreihen, Waage mit Gewichten
    bod(k, 4.45, 4.45, ERD49); lehm(k, (0, 0, -.95), 1.75, .95, 1.4, 0, .07, 6); hoehlentuer(k, (0, 0, -.265), .62, .82, 0, 'v'); bx(k, STN, (0, .95, -.95), (1.68, .05, 1.33)); bau49(k, (0, 1.0, -.95), 1.25, .85, .55, 'cvc', 'CC', 'cCc'); qkranz(k, (0, 1.55, -.95), 1.25, .85, .85, .5, .24, .28); bau49(k, (0, 1.78, -.95), .8, .5, .4, 'GG', 'C', 'CC'); qdach(k, (0, 2.18, -.95), .8, .5, .5, .28, fs=.9)
    for e in (1, -1):
        with k.at((e * 1.55, 0, -1.2), -e * .0): bau49(k, (0, 0, 0), 1.05, 1.2, .6, 'ov', 'wc', 'cw'); qdach(k, (0, .6, 0), 1.2, 1.05, .46, .16, PI / 2, fs=.75)
        krieger(k, (e * .58, 0, .0), 0, 1.1, 0 if e > 0 else 2); marktstand(k, (e * 1.55, 0, .35), 0, .95, 'bronze' if e > 0 else 'krug'); marktstand(k, (e * 1.45, 0, 1.55), 0, .95, 'figur' if e > 0 else 'korn'); banner49(k, (e * .62, 0, 1.9), 1.9, .34, 1., r=e)
    with k.at((0, 0, .85)): bx(k, BALK, (0, 0, 0), (.4, .06, .24)); k.rod(ROTS, (0, .05, 0), (0, .85, 0), .03, 5); bx(k, T, (0, .8, 0), (.8, .05, .05)); [(k.rod(ROPE, (e * .37, .8, 0), (e * .37, .45, 0), .008, 3), lat(k, [(.06, 0), (.14, .06)], BRZ, 8, (e * .37, .4, 0), cap=BRZ3)) for e in (1, -1)]; k.ball(BRZ2, (.37, .5, 0), .055, 0); korb(k, (-.37, .42, 0), .5, 0xe0b84e)
    handwerker(k, (.35, 0, 1.3), -2.6); handwerker(k, (-.5, 0, 1.05), .6, GSP); k.mark('spots', (0, 0, 1.8), PI)
def n49_temple_0(k):                                                    # Haus der Heiler: Ahnenschrein mit Kräuterhof, Dreifußkessel, Heilzeichen
    bod(k, 4.45, 4.45, ERD49); terrasse(k, (0, 0, -1.15), 3.3, 1.9, .26, (0,), .8, 2); halle(k, (0, .26, -1.2), 2.6, 1.35, .78, .86, 'cGvGc', 'wc', 'wcw', .3, 5, .32, .5); heil(k, (0, 1.24, -.3), .15); ding(k, (0, 0, .75), 1.2, True); [krieger(k, (e * .62, 0, .15), 0, 1.15, 2) for e in (1, -1)]; [beet(k, (e * 1.45, 0, .85), .95, .85, 4, 0, (GSP, 0x7fae4a, PUR, 0x5f9440), STN) for e in (1, -1)]; [zypresse(k, (e * 1.95, 0, -.7), 1.1) for e in (1, -1)]; [krug49(k, (1.35 + i * .25, 0, -.05), .8) for i in range(2)]; banner49(k, (-1.0, 0, 1.75), 1.8, .34, .95); banner49(k, (1.0, 0, 1.75), 1.8, .34, .95, r=-1); k.mark('spots', (0, 0, 1.6), PI)
def n49_temple_1(k):                                                    # Lichthalle (Mingtang): quadratischer Lehmbau, darüber runder Tempel mit Kegeldach, Wasserring mit Quecksilberglanz
    bod(k, 4.45, 4.45, ERD49); terrasse(k, (0, 0, -.75), 3.3, 2.75, .3, (0,), .9, 3); lehm(k, (0, .3, -.8), 2.35, .74, 1.95, 0, .03, 5, False)
    for q, code in ((0, 'CGvGC'), (1, 'cGc'), (2, 'cbCbc'), (3, 'cGc')):
        W, D = (2.35, 1.95) if q % 2 == 0 else (1.95, 2.35); m = len(code)
        with k.at((0, .3, -.8), q * PI / 2), k.at((0, 0, D / 2)): [feld49(k, a, -W / 2 + W * (i + .5) / m, .04, W / m - .1, .6) for i, a in enumerate(code)]; [saeule(k, (-W / 2 + W * i / m, 0, .06), .74, .045, stein=False, kopf=False) for i in range(m)]
    bx(k, T, (0, .97, -.8), (2.5, .08, 2.1)); qkranz(k, (0, 1.05, -.8), 2.35, 1.95, 1.5, 1.4, .34, .28); bx(k, QIN['g'], (0, 1.33, -.8), (1.52, .045, 1.42)); lat(k, [(.74, 1.36), (.72, 1.86)], LEHM3, 12, (0, 0, -.8), cap=False); [saeule(k, (math.sin(a) * .76, 1.36, -.8 + math.cos(a) * .76), .5, .035, stein=False, kopf=False) for a in [i / 8 * TAU + PI / 8 for i in range(8)]]; lat(k, [(.8, 1.78), (.8, 1.86)], T, 12, (0, 0, -.8), cap=False)
    for i in range(8):
        with k.at((0, 1.42, -.8), i / 8 * TAU), k.at((0, 0, .745)): feld49(k, 'C' if i % 2 == 0 else 'z', 0, 0, .34, .36)
    rundach(k, (0, 1.87, -.8), 1.02, .72, n=12); heil(k, (0, 1.2, .52), .16); [krieger(k, (e * .72, .3, .42), 0, 1.15, 2) for e in (1, -1)]; [wasser(k, (e * 1.45, 0, 1.3), .95, .75, 0xa9b6bc, 0xdfe7ea, rand=STN) for e in (1, -1)]; ding(k, (0, 0, 1.45), 1.1, True); [zypresse(k, (e * 1.95, 0, .35), 1.) for e in (1, -1)]; [zypresse(k, (e * 1.95, 0, -1.9), 1.2) for e in (1, -1)]; [banner49(k, (e * .72, 0, 1.95), 1.8, .32, .95, r=e) for e in (1, -1)]; k.mark('spots', (0, 0, 1.95), PI)
def pavillon(k, p, w, d, h, rh=.4, over=.2, code='CC', s=1.):
    """Offene Wachstube: Ecksäulen, Brüstung, Dach"""
    with k.at(p): [saeule(k, (x * (w / 2 - .04), 0, z * (d / 2 - .04)), h, .035, stein=False, kopf=False) for x in (1, -1) for z in (1, -1)]; [bx(k, ROTS2, (0, 0, e * (d / 2 - .02)), (w, h * .34, .04)) for e in (1, -1)]; [bx(k, ROTS2, (e * (w / 2 - .02), 0, 0), (.04, h * .34, d)) for e in (1, -1)]; bx(k, T, (0, h - .115, 0), (w + .05, .08, d + .05)); qdach(k, (0, h, 0), w, d, rh, over, gi=None, n=2, fs=.75)
def n49_tower_0(k):                                                     # Signalturm: geböschter Lehmturm mit Rauchfeuer, Leiter und Schuppen
    bod(k, 2.85, 2.85, ERD49); lehm(k, (0, 0, -.2), 1.4, 1.75, 1.4, 0, .2, 10); bx(k, STN, (0, 1.75, -.2), (1.1, .06, 1.1)); [zinne49(k, -.52, .52, z, 1.81, 4) for z in (.29, -.69)]; [zinne49(k, -.62, .22, x, 1.81, 3, 1) for x in (.49, -.49)]; ding(k, (0, 1.8, -.2), 1.05, True); hoehlentuer(k, (0, .0, .515), .42, .66, 0, 't'); E.ori(k, [(-.22, .82, .405), (.22, .82, .405), (.22, 1.55, .325), (-.22, 1.55, .325)], T, (0, 0, 1)); maske(k, (0, 1.24, .372), 1.6, 0, -.11)
    ladder(k, (.95, 0, -.2), (.56, 1.8, -.2), .28); krieger(k, (-.6, 0, .75), 0, 1.05, 0); krieger(k, (.6, 0, .75), 0, 1.05, 1); [stp(k, (-1.05, 0, -.6), 2, 3, .55, .06, PI / 2)]; banner49(k, (-1.1, 0, 1.0), 1.7, .3, .85)
def n49_tower_1(k):                                                     # Wachturm: hoher Lehmturm mit umlaufender Galerie, zweistöckiger Wachstube und Signalbalken
    bod(k, 2.85, 2.85, ERD49); bx(k, STN, (0, 0, -.15), (1.72, .16, 1.72)); lehm(k, (0, .16, -.15), 1.55, 1.75, 1.55, 0, .16, 10); bx(k, BALK, (0, 1.88, -.15), (1.66, .07, 1.66)); [k.beam(BALK2, (x * .6, 1.62, -.15 + z * .6), (x * .8, 1.9, -.15 + z * .8), .06, .06, 0) for x in (1, -1) for z in (1, -1)]
    for q in range(4):
        with k.at((0, 1.95, -.15), q * PI / 2): bx(k, ROTS, (0, .2, .79), (1.6, .045, .045)); [k.rod(ROTS2, (-.78 + i * .26, 0, .79), (-.78 + i * .26, .21, .79), .02, 4) for i in range(7)]
    bau49(k, (0, 1.95, -.15), 1.05, 1.05, .52, 'cvc', 'CC', 'cCc'); qkranz(k, (0, 2.47, -.15), 1.05, 1.05, .7, .7, .22, .3); bau49(k, (0, 2.68, -.15), .66, .66, .34, 'CC', 'CC', 'CC'); qdach(k, (0, 3.02, -.15), .66, .66, .46, .26, gi=None, n=3, fs=.95)
    hoehlentuer(k, (0, .16, .63), .44, .7, 0, 't'); stu(k, (0, 0, .71), .6, 2, .1, .08, STN2); E.ori(k, [(-.24, .98, .555), (.24, .98, .555), (.24, 1.75, .49), (-.24, 1.75, .49)], T, (0, 0, 1)); maske(k, (0, 1.4, .533), 1.75, 0, -.085); [krieger(k, (e * .72, 0, .95), 0, 1.1, 0 if e > 0 else 2) for e in (1, -1)]; [banner49(k, (e * 1.2, 0, 1.1), 1.9, .3, .95, r=-e) for e in (1, -1)]
def n49_arms_0(k):                                                      # Bronzegießerei: Schmelzofen, Gussformen, Waffenbock unter grauem Dach
    bod(k, 2.85, 2.85, ERD49); bau49(k, (-.42, 0, -.85), 1.6, .75, .7, 'cov', 'cw', 'wcw'); qdach(k, (-.42, .7, -.85), 1.6, .75, .58, .24, fs=.85); lehm(k, (.98, 0, -.7), .62, 1.4, .62, 0, .1, 8, False); bx(k, DUNK, (.98, 1.39, -.7), (.28, .03, .28)); k.mark('smoke', (.98, 1.6, -.7)); qd(k, DUNK, (.98, .06, -.375), (.3, .3)); k.ball(EMBER, (.98, .14, -.37), .1, 0, m='g'); k.mark('fire', (.98, .16, -.33)); lat(k, [(.36, .52), (.33, .66)], T, 4, (.98, 0, -.7), PI / 4, cap=False)
    bx(k, STN, (.6, 0, .35), (.62, .16, .42)); [(bx(k, LEHM2, (.44 + i * .16, .16, .35), (.12, .06, .36)), bx(k, 0xffa040 if i == 0 else BRZ, (.44 + i * .16, .205, .35), (.04, .02, .28), m='g' if i == 0 else None)) for i in range(3)]; anvil(k, (-.1, 0, .55)); staender(k, (-.85, 0, .4), .15, .7, 4); krieger(k, (.25, 0, -.2), 0, 1., 0); handwerker(k, (.15, 0, .95), PI); [korb(k, (1.1, 0, .1), 1., BRZ3)]; banner49(k, (-1.15, 0, 1.15), 1.6, .3, .8)
def n49_know_0(k):                                                      # Archiv: Halle auf hohem Lehmsockel, Bambusrollen, Schriftstele, Sternrahmen aus Bronze
    bod(k, 2.85, 2.85, ERD49)
    with k.at((-.14, 0, 0)): lehm(k, (0, 0, -.6), 2.35, .5, 1.45, 0, .04, 3); bx(k, STN, (0, .5, -.6), (2.32, .045, 1.42)); stu(k, (0, 0, .13), .6, 4, .12, .125, STN2); halle(k, (0, .54, -.65), 1.9, 1.05, .66, .42, 'cGvGc', 'cc', 'cwc', .24, 4, .26, None, 0, .85); bau49(k, (0, 1.48, -.65), .9, .42, .34, 'CCC', 'C', 'CC'); qdach(k, (0, 1.82, -.65), .9, .42, .45, .24, fs=.85)
    with k.at((-.95, 0, .75), .3): bx(k, ROTS, (0, 0, 0), (.62, .22, .34)); [k.rod(DIEL2, (-.2 + i * .13, .27, -.13), (-.2 + i * .13, .27, .13), .055, 7) for i in range(4)]; [k.rod(T, (-.2 + i * .13, .27, -.02), (-.2 + i * .13, .27, .02), .058, 7, m='t') for i in range(4)]
    with k.at((.95, 0, .75)): lat(k, [(.18, 0), (.14, .1), (.05, .14), (.05, .34)], [STN, STN2, BRZ3], 7); [k.tube(c, [tuple(V3((math.cos(i / 10 * TAU) * .24, .58 + math.sin(i / 10 * TAU) * .24 * ca, math.sin(i / 10 * TAU) * .24 * sa))) for i in range(11)], .016, 4) for c, ca, sa in ((BRZ, 1, 0), (BRZ2, .5, .87), (BRZ, .5, -.87))]; k.ball(T, (0, .58, 0), .06, 0, m='t')
    [krieger(k, (e * .5, 0, .62), 0, 1.0, 2) for e in (1, -1)]; banner49(k, (-1.25, 0, .2), 1.6, .28, .8, r=1)
def wallarmbrust(k, p, ry=0, s=1.):
    """Große Bettarmbrust: Holzrahmen, drei Bogen, dicker Bolzen, Winde"""
    with k.at(p, ry, s): [bx(k, BALK2, (e * .24, .3, 0), (.09, .1, 1.35)) for e in (1, -1)]; [bx(k, BALK2, (0, .3, z), (.56, .09, .09)) for z in (-.6, 0, .6)]; [k.beam(BALK, (e * .24, 0, z + q * .14), (e * .24, .32, z), .06, .06, 0) for e in (1, -1) for z in (-.5, .5) for q in (1, -1)]; bx(k, ROTS, (0, .4, 0), (.12, .09, 1.45)); [k.tube(c, [(-w, .47, z - .22), (-w * .55, .48, z), (w * .55, .48, z), (w, .47, z - .22)], .03, 5) for c, w, z in ((SCHW, .72, .6), (ROTS2, .58, .42))]; [k.rod(ROPE, (e * .72, .47, .38), (0, .5, -.35), .012, 3) for e in (1, -1)]; k.rod(DIEL2, (0, .53, -.35), (0, .53, .85), .025, 5); k.cone(BRZ, (0, .53, .84), .06, .2, 5, (PI / 2, 0, 0)); [E.zwei(k, [(0, .53, -.35), (e * .09, .53, -.42), (e * .09, .53, -.2), (0, .53, -.12)], T) for e in (1, -1)]; k.rod(BALK, (-.36, .46, -.55), (.36, .46, -.55), .05, 7); [k.rod(BALK2, (e * .34, .3, -.55), (e * .34, .62, -.55), .016, 4) for e in (1, -1)]
def n49_siege_0(k):                                                     # Belagerungswerkstatt: hohe offene Halle, Bettarmbrust im Bau, Leiterwagen, Räder und Balken
    bod(k, 4.45, 4.45, ERD49); lehm(k, (0, 0, -1.2), 4.0, .12, 1.8, 0, .01, 1, False); [saeule(k, (x, .12, z), 1.2, .06) for x in (-1.7, -.57, .57, 1.7) for z in (-.45, -1.95)]; lehm(k, (0, .12, -1.98), 3.4, .85, .14, 0, .0, 5, False); bx(k, T, (0, 1.24, -1.2), (3.6, .09, 1.68)); qdach(k, (0, 1.34, -1.2), 3.55, 1.6, .86, .26, gi=.5)
    with k.at((0, .12, -2.05), PI): [(qd(k, DUNK, (x, .4, .01), (.4, .24)), [qd(k, ROTS, (x + a, .4, .016), (.03, .24)) for a in (-.1, 0, .1)]) for x in (-1.1, 0, 1.1)]
    wallarmbrust(k, (-.85, .12, -1.1), 0, .95); wagen49(k, (.95, .12, -1.5), 0, False, .95); wallarmbrust(k, (1.15, 0, .95), .25, 1.05); brt(k, (-1.45, 0, .5), 3, .5, 1.1, .1, DIEL2, DIEL); [rad(k, (-1.0 + i * .12, .25, 1.5), .25, PI / 2 - .25, 0, BALK, .06, BRZ3) for i in range(2)]; stp(k, (-1.55, 0, 1.4), 2, 3, .8, .08, .2, BALK2); krieger(k, (0, 0, .25), 0, 1.15, 0); handwerker(k, (.3, 0, 1.4), 1.2); banner49(k, (-.35, 0, 1.85), 1.9, .36, 1.); k.mark('spots', (0, 0, 1.75), PI)
def n49_castle_0(k):                                                    # Lehmfestung: hoher geböschter Wall mit Ecktürmen, Tor mit Halle darüber, Terrassenpalast in der Mitte
    bod(k, 6.0, 6.0, ERD49, 20); R, H, t = 2.55, 1.25, .56
    lehm(k, (0, 0, -R), 2 * R, H, t, 0, .07); [lehm(k, (e * R, 0, 0), t, H, 2 * R, 0, .07) for e in (1, -1)]; [lehm(k, (e * 1.55, 0, R), 2.0, H, t, 0, .07) for e in (1, -1)]
    zinne49(k, -R, R, -R - .17, H, 13); [zinne49(k, -R, R, e * (R + .17), H, 13, 1) for e in (1, -1)]; [zinne49(k, a, b, R + .17, H, 4) for a, b in ((-2.1, -.85), (.85, 2.1))]
    for x in (1, -1):
        for z in (1, -1): lehm(k, (x * R, 0, z * R), .92, 1.6, .92, 0, .08, 9); bx(k, STN, (x * R, 1.6, z * R), (.84, .05, .84)); pavillon(k, (x * R, 1.65, z * R), .68, .68, .5, .42, .22)
    lehm(k, (0, H, R), 1.9, .35, t, 0, .02, 2, False); bx(k, BALK, (0, 1.2, R), (1.15, .1, t + .02)); [lehm(k, (e * .72, 0, R), .36, 1.25, t + .1, 0, .02, 7, False) for e in (1, -1)]; [qd(k, DUNK, (0, .02, R - .1), (1.1, 1.2))]; [bx(k, ROTS2, (e * .5, .02, R + .2), (.07, 1.18, .5), (0, e * .3, 0)) for e in (1, -1)]; [bx(k, BRZ, (e * .52, y, R + .2), (.085, .05, .5), (0, e * .3, 0)) for e in (1, -1) for y in (.25, .85)]
    bx(k, STN, (0, 1.6, R), (1.95, .05, .62)); bau49(k, (0, 1.65, R), 1.6, .46, .5, 'cGvGc', 'C', 'cCCc'); qdach(k, (0, 2.15, R), 1.6, .46, .46, .24, fs=.9)
    # Palast im Hof
    lehm(k, (0, 0, -.65), 2.9, .55, 2.2, 0, .06, 3); bx(k, STN, (0, .55, -.65), (2.84, .05, 2.12)); stu(k, (0, 0, .42), .9, 4, .14, .145, STN2); halle(k, (0, .6, -.75), 2.3, 1.45, .74, .5, 'cGvvGc', 'cwc', 'wcwcw', .3, 5, .32, None, 0); lehm(k, (0, 1.36, -.75), 1.2, .5, .7, 0, .0, 1, False); bau49(k, (0, 1.72, -.75), 1.3, .72, .5, 'CGGC', 'CC', 'cCc'); qkranz(k, (0, 2.22, -.75), 1.3, .72, .9, .4, .26, .28); bau49(k, (0, 2.46, -.75), .85, .36, .3, 'CCC', 'C', 'CC'); qdach(k, (0, 2.76, -.75), .85, .36, .46, .26, fs=.95)
    [krieger(k, (e * .7, 0, .95), 0, 1.15, 0) for e in (1, -1)]; [krieger(k, (e * 1.25, 0, .9 + j * .45), 0, 1., 3, T if j else TON3) for e in (1, -1) for j in range(3)]; [krieger(k, (e * .95, 0, R + .46), 0, 1.15, 0 if e > 0 else 2) for e in (1, -1)]; staender(k, (1.85, 0, -.2), -PI / 2, .8, 4); trommel49(k, (-1.85, 0, .2), .9, .6); [banner49(k, (e * 1.55, H, R - .1), 1.15, .28, .75, r=e) for e in (1, -1)]; k.mark('spots', (0, 0, 1.7), PI)
def speicher(k, p, r=.6, h=.85, s=1.):
    """Runder Kornspeicher aus Lehm mit Kegeldach und Luke"""
    with k.at(p, 0, s): [bx(k, STN, (math.sin(a) * r * .75, 0, math.cos(a) * r * .75), (.14, .14, .14)) for a in (.8, 2.4, 3.9, 5.5)]; lat(k, [(r * .98, .13), (r, .3), (r * .97, .5), (r * .95, .7), (r * .93, h)], [LEHM2, LEHM, LEHM3, LEHM], 11, cap=False); lat(k, [(0, .13), (r * .98, .131)], DIEL, 11, cap=False); lat(k, [(r * .965, h - .1), (r * .95, h - .03)], T, 11, cap=False); rundach(k, (0, h, 0), r * 1.32, .62, n=11); bx(k, BALK2, (0, .34, r * .96), (.34, .34, .06)); qd(k, ROTS, (0, .37, r * .96 + .032), (.26, .28)); k.ball(BRZ, (.08, .5, r * .96 + .04), .022, 0)
def n49_store_0(k):                                                     # Speicher: zwei runde Kornhäuser, Lehmschuppen, Krüge, Karren
    bod(k, 4.4, 2.9, ERD49); speicher(k, (-1.4, 0, -.45), .62, .9); speicher(k, (.1, 0, -.55), .56, .8); bau49(k, (1.45, 0, -.55), 1.05, 1.1, .66, 'to', 'cw', 'wc'); qdach(k, (1.45, .66, -.55), 1.1, 1.05, .52, .18, PI / 2, fs=.8); reissack(k, (-.45, 0, .7), 2, 3); [krug49(k, (.62 + i * .28, 0, .8 + .1 * (i % 2)), 1.05) for i in range(3)]; ladder(k, (-1.4, 0, .75), (-1.4, .55, .2), .28); krieger(k, (.6, 0, .32), 0, 1., 0); korb(k, (-.95, 0, .95), 1.1, 0xe0b84e); korb(k, (1.6, 0, .55), 1.1, 0xc8702e); banner49(k, (1.95, 0, .95), 1.6, .3, .8, r=-1); handwerker(k, (-.05, 0, 1.05), 2.8)
def n49_wood_0(k):                                                      # Holzhof: Säge unter Ziegeldach, rote Säulen in Arbeit, Stämme
    bod(k, 4.4, 2.9, ERD49); [saeule(k, (x, 0, z), .95, .05) for x in (-1.7, -.2) for z in (-.95, .15)]; bx(k, T, (-.95, .9, -.4), (1.68, .08, 1.26)); qdach(k, (-.95, .98, -.4), 1.65, 1.2, .62, .22, gi=0, fs=.85); lehm(k, (-.95, 0, -.98), 1.4, .6, .12, 0, .0, 4, False); [k.beam(BALK2, (-1.45, .0, z), (-1.45, .42, z), .06, .06, 0) for z in (-.6, -.1)]; [k.beam(BALK2, (-.5, .0, z), (-.5, .42, z), .06, .06, 0) for z in (-.6, -.1)]; k.rod(CUT, (-1.65, .5, -.35), (-.3, .5, -.35), .1, 8); bx(k, STEEL, (-.95, .36, -.35), (.02, .5, .06)); [bx(k, ROTS, (-.95, y, -.35), (.05, .05, .22)) for y in (.33, .84)]
    stp(k, (.85, 0, -.65), 3, 4, 1.3, .12, PI / 2, BALK2, DIEL); [k.rod(ROTS, (1.6 + .18 * i, .09, -1.05), (1.6 + .18 * i, .09, .35), .08, 7) for i in range(2)]; k.rod(ROTS, (1.69, .24, -1.05), (1.69, .24, .35), .08, 7); brt(k, (.35, 0, .85), 4, .5, 1.1, 0, DIEL2, DIEL); axe(k, (-.4, .0, .8), .4, .2); lat(k, [(.18, 0), (.17, .22)], BALK2, 9, (-.45, 0, .8), cap=CUT); krieger(k, (-1.75, 0, .8), 0, 1., 0); handwerker(k, (1.2, 0, .85), -2.2); banner49(k, (1.95, 0, .95), 1.6, .3, .8, r=-1)
def n49_stone_0(k):                                                     # Lehmgrube: abgestufter Abbau, Ziegelformen, Tonkarren
    bod(k, 4.4, 2.9, ERD49); [lehm(k, (x, 0, z), w, h, d, ry, .12, None, False) for x, z, w, h, d, ry in ((-1.25, -.7, 1.75, 1.05, 1.1, .05), (.25, -.85, 1.6, .7, .8, -.06), (-.1, -.25, 1.1, .32, .6, .1))]; [bx(k, GRAS, (x, y, z), (w, .06, d), (0, ry, 0)) for x, y, z, w, d, ry in ((-1.25, 1.03, -.72, 1.42, .8, .05), (.3, .68, -.9, 1.2, .45, -.06))]; zypresse(k, (-1.5, 1.05, -.85), .75); tonhaufen(k, (.75, 0, .2), 1.3)
    [k.rock(STN if i % 2 else STN2, (x, .05, z), r) for i, (x, z, r) in enumerate(((-.55, .4, .16), (-.25, .55, .11), (-1.7, .25, .14), (1.2, -.85, .2)))]; ziegelstapel(k, (1.55, 0, -.3), .1, 4, 4); ziegelstapel(k, (1.5, 0, .3), 0, 4, 3, (QIN['c'], QIN['c2'])); [bx(k, TON3, (-1.3 + i * .26, .04, .85), (.2, .06, .14)) for i in range(4)]; [bx(k, TON3, (-1.3 + i * .26, .04, 1.1), (.2, .06, .14)) for i in range(4)]
    with k.at((.35, 0, .8), .3): bx(k, DIEL, (0, .24, 0), (.5, .05, .62)); [bx(k, T, (e * .25, .28, 0), (.035, .17, .62)) for e in (1, -1)]; bx(k, BALK2, (0, .28, -.3), (.5, .17, .035)); k.blob(TON, (0, .36, 0), (.2, .13, .26), 0, .12); [rad(k, (e * .31, .2, -.02), .2, 0, 0, BALK, .05, BRZ3) for e in (1, -1)]; [k.beam(BALK2, (e * .16, .26, .3), (e * .16, .06, .78), .04, .04, 0) for e in (1, -1)]
    krieger(k, (1.05, 0, .75), 0, 1., 4); handwerker(k, (-.35, 0, 1.0), .6); banner49(k, (1.95, 0, .95), 1.6, .3, .8, r=-1)
def n49_harbor_0(k):                                                    # Hafen: Lehmkai mit Holzstegen, Lagerhalle, Ladekran, Signalturm, Boot voll Tonkrieger
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, ERD49)
    see(k); lehm(k, (0, -.45, -.25), 4.4, .66, 1.1, 0, .04, 5, False); bx(k, STN, (0, .2, -.25), (4.32, .035, 1.02)); [steg(k, x, .7, .25, 2.7, (DIEL, DIEL2), BALK) for x in (-1.45, .45)]; stu(k, (1.55, -.45, .26), .5, 5, .1, .13, STN2)
    bau49(k, (-.75, 0, -1.85), 2.5, .95, .74, 'cvovc', 'wc', 'wcwcw'); qdach(k, (-.75, .74, -1.85), 2.5, .95, .7, .26, fs=.95); lehm(k, (1.5, 0, -1.65), .95, 1.15, .95, 0, .09, 7); bx(k, STN, (1.5, 1.15, -1.65), (.84, .05, .84)); pavillon(k, (1.5, 1.2, -1.65), .7, .7, .52, .42, .22); ding(k, (1.5, 1.22, -1.65), .75, True); [krug49(k, (.75, 0, -2.4 + i * .28), 1.0) for i in range(2)]
    with k.at((1.55, .22, -.2)): bx(k, BALK, (0, 0, 0), (.42, .08, .42)); k.rod(ROTS, (0, .05, 0), (0, 1.15, 0), .05, 6); k.beam(BALK2, (0, .95, -.35), (0, 1.35, 1.0), .06, .06, 0); k.rod(ROPE, (0, 1.32, .95), (0, .75, .95), .01, 3); bx(k, DIEL2, (0, .5, .95), (.3, .26, .26)); bx(k, T, (0, .49, .95), (.31, .28, .06)); k.box(STN, (0, .82, -.4), (.2, .18, .16), b=0)
    with k.at((-.5, -.5, 1.55)): lat(k, [(.12, 0), (.27, .12), (.3, .2), (.32, .28)], [BALK2, DIEL, T], 10, s=(1, 1, 2.3), cap=False); lat(k, [(.32, .28), (.29, .28), (.22, .14)], [DIEL2, BALK2], 10, s=(1, 1, 2.3), cap=BALK2); [krieger(k, (0, .12, z), .0, .8, 3, T if i % 2 else TON3, TON, False) for i, z in enumerate((-.4, -.14, .12, .38))]
    [krieger(k, (x, .22, .12), 0, 1., 0) for x in (-1.95, .98)]; ballen(k, (-.5, .22, -.3), 1.1, KNO); ballen(k, (-.15, .22, -.35), 1., LEHM3); [krug49(k, (-1.0 + i * .22, .22, -.5), .75) for i in range(2)]; handwerker(k, (.45, .22, 1.4), .3); banner49(k, (-1.95, .22, -.3), 1.6, .32, .85); k.mark('spots', (-.4, .2, .1), PI)
# ====================================================================== Mauern und Tor
def wehrgang(k, w, y=.6, z=.2, n=2):
    [bx(k, LEHM3 if i % 2 else LEHM, (-w / 2 + w * (i + .5) / n, y, z), (w / n * .62, .16, .1)) for i in range(n)]
def n49_walls_c(k):
    k.ao = .6; k.aos = .5; lehm(k, (0, 0, 0), .74, .95, .74, 0, .05, 6); bx(k, STN, (0, .95, 0), (.7, .05, .7)); [k.rod(ROTS, (x * .23, 1.0, z * .23), (x * .23, 1.34, z * .23), .03, 4) for x in (1, -1) for z in (1, -1)]; bx(k, ROTS2, (0, 1.0, 0), (.44, .12, .44)); bx(k, T, (0, 1.28, 0), (.54, .07, .54)); qdach(k, (0, 1.34, 0), .46, .46, .3, .14, gi=None, n=2, fs=.6, stirn=False)
def n49_walls_a(k):
    k.ao = .6; k.aos = .35
    with k.at((.375, 0, 0)): lehm(k, (0, 0, 0), .76, .6, .52, 0, .0, 4, False, (0, 2)); [qd(k, LEHMD, (x, .4, .262), (.045, .045)) for x in (-.19, .19)]; wehrgang(k, .76); bx(k, QIN['c'], (0, .6, -.2), (.76, .05, .1))
def n49_gates(k):                                                       # Stadttor: zwei geböschte Lehmtürme, Holzsturz, Torhalle mit Wächtern
    bod(k, 4.4, 1.5, ERD49, 18); k.ao = .9; k.aos = .5
    for s in (1, -1):
        with k.at((s * 1.95, 0, 0)): lehm(k, (0, 0, 0), .6, .6, .52, 0, .0, 4, False, (0, 2)); wehrgang(k, .56); bx(k, QIN['c'], (0, .6, -.2), (.56, .05, .1))
        lehm(k, (s * 1.24, 0, 0), .92, 1.55, 1.2, 0, .05, 9); bx(k, STN, (s * 1.24, 1.55, 0), (.86, .05, 1.14))
        for e in (1, -1):
            with k.at((s * 1.24, 0, 0), 0 if e > 0 else PI), k.at((0, 0, .6), 0, 1, -.032): qd(k, T, (0, .5, .008), (.3, .85)); maske(k, (0, 1.05, .013), 1.15)
        pavillon(k, (s * 1.37, 1.6, 0), .66, .66, .46, .34, .17)
    [bx(k, BALK, (0, 1.24, z), (1.7, .13, .14)) for z in (-.42, -.14, .14, .42)]; bx(k, DIEL, (0, 1.36, 0), (1.62, .07, 1.1)); bx(k, T, (0, 1.42, 0), (1.7, .09, 1.14)); bau49(k, (0, 1.5, 0), 1.35, .62, .52, 'cGvGc', 'C', 'cGvGc'); qdach(k, (0, 2.02, 0), 1.4, .66, .56, .26, fs=.95)
    with k.part('door', (0, 0, 0)): [bx(k, mix(ROTS, ROTS2, k.R()), (-.66 + i * .19, .04, 0), (.18, 1.14, .07)) for i in range(8)]; [bx(k, BRZ3, (0, y, 0), (1.52, .06, .095)) for y in (.2, .98)]; [k.ball(BRZ, (x, y, e * .045), .028, 0) for x in (-.6, -.36, .36, .6) for y in (.4, .6, .8) for e in (1, -1)]; [torschild(k, e) for e in (0, PI)]
# ====================================================================== Verzeichnis
_G = dict(globals())
ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_49|fhome_49_\d(_[bc])?|uniq_49|n49_\w+)$', n)}
