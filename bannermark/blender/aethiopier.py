# Volk 55 Äthiopier (Hochland von Aksum bis Gondar), frei nach der Geschichte: Rundhäuser aus Bruchstein mit gestuftem Strohkegel, Tonkrug und Straußeneiern auf der Spitze; Bauten in der Art von Aksum
# (Stufensockel, vorspringende Ecken, Lagen aus Holzbalken und Kalkputz, runde Balkenköpfe, Stelen mit Scheinfenstern); Burgen wie in Gondar mit eiförmigen Kuppeln auf runden Ecktürmen.
# Dazu Kaffeesträucher und Kaffeerunden, Zierbananen, Schirmakazien, Kandelaberbäume, bunte Korbtische. Keine Schrift, keine religiösen Zeichen.
# Spielerfarbe im breiten Tuchring der Strohdächer, in Kuppelbändern, Zeremonienschirmen, Türvorhängen und Fahnen.
# Haupthallen, Wohnhäuser (je Stufe drei Fassungen), Volksbau Felsenhalle, alle Bauten, Mauern, Tor.
from contextlib import contextmanager
from mathutils import Vector
from imm import *
from schlank import kiste, schlauch, stange, perle
from berber import pol, rau
def bx(k, c, p, d, r=(0, 0, 0), m=None, ohne=(0,)): kiste(k, c, p, d, r, m or mt(c), None, ohne if not (r[0] or r[2]) else ())
TU, TU2, TU3, TU4 = 0xb8705a, 0x9a5646, 0x6c3b33, 0xd29580                # rötlicher Tuff, dunkler, Fugen, hell
GS, GS2, GS3, GS4 = 0xa88f74, 0x8a735d, 0x67564a, 0xc8b194                # Bruchstein
KA, KA2 = 0xf5ecda, 0xdccdb2                                            # Kalkputz, Pflaster
HO, HO2, HOD = 0x8f5f3a, 0x64402a, 0x3d271c                             # Wacholderholz
ST, ST2, ST3 = 0xcfae66, 0xb08c48, 0xe2c884                             # Stroh
GND, GND2, WEG = 0xb48a66, 0x9c7454, 0xc9a37e                           # Hochlanderde
GR, GR2, KAF, KAF2 = 0x86a24c, 0x6a8a3e, 0x35753a, 0x4c9248                # Gras, Kaffeelaub
BEE, ROT, GE, GRU, EI = 0xc8342c, 0xa8362a, 0xe6b03a, 0x3f7a4c, 0xfbf6ea   # Kaffeekirsche, Rot, Gelb, Grün, Straußenei
DUNK, FELL, TON = 0x2a1a16, 0x4c3428, 0x3a2a26                          # Öffnung, Fell, schwarzer Ton
HAUT = (0x6b4230, 0x7d4f38, 0x573426, 0x8c5c42)
WE = 0xfaf5ea
# ====================================================================== Grundformen
def bogP(w, h, n=6):
    """Umriss Rundbogenöffnung"""
    r = w / 2; return [(-r, 0), (r, 0)] + [(math.cos(PI * i / n) * r, h - r + math.sin(PI * i / n) * r) for i in range(n + 1)]
def platte(k, c, P, d, z=0., m=None, hinten=True):
    """Umriss P in x/y zu einer Platte der Dicke d ausgezogen"""
    n = len(P); A = sum(P[i][0] * P[(i + 1) % n][1] - P[(i + 1) % n][0] * P[i][1] for i in range(n)); P = P if A > 0 else P[::-1]
    k.add([(x, y, z + d / 2) for x, y in P] + [(x, y, z - d / 2) for x, y in P], [tuple(range(n))] + ([tuple(range(2 * n - 1, n - 1, -1))] if hinten else []) + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], c, m or mt(c), jit=.03)
def bruch(k, w, h, c=GS, y0=.05, z=.006, dicht=.5, a=.21, b=.13):
    """Einzelne Bruchsteine in einer Wandfläche (Blick +z, Mitte unten), im Verband, damit sich nichts überdeckt"""
    m, n = max(1, round(w / a)), max(1, round((h - y0) / b)); q, u = w / m, (h - y0) / n
    for j in range(n):
        for i in range(m - j % 2):
            if k.r.random() > dicht: continue
            x = -w / 2 + q * (i + .5 + .5 * (j % 2)); y = y0 + u * (j + .5); s, t = q * k.R(.3, .46), u * k.R(.3, .44); e = k.R(.4, .8); pol(k, mix(c, k.pick((GS4, GS2, TU, KA2)) if c != TU else k.pick((TU4, TU2, TU3)), k.R(.25, .6)), [(x - s, y - t * e), (x - s * e, y - t), (x + s * .9, y - t), (x + s, y + t * e), (x + s * e, y + t), (x - s * .85, y + t * .9)], z)
@contextmanager
def wand(k, q, w, d):
    """Bildebene einer senkrechten Wand: v vorn, h hinten, r rechts, l links"""
    r, o = {'v': (0, d / 2), 'h': (PI, d / 2), 'r': (PI / 2, w / 2), 'l': (-PI / 2, w / 2)}[q]
    with k.at((0, 0, 0), r), k.at((0, 0, o)): yield w if q in 'vh' else d
@contextmanager
def seg(k, p, r, a, n=14):
    """Ebene vor der Rundwand (n Seiten) in Richtung a, auf die nächste Seite gerückt"""
    a = round(a / (TAU / n)) * TAU / n
    with k.at(p, a), k.at((0, 0, r * math.cos(PI / n))): yield 2 * r * math.sin(PI / n)
def fen(k, p, w=.13, h=.2, ry=0, art=0, licht=True):
    """Fenster; art 0 Aksum: Balkenrahmen mit vier Eckköpfen · 1 Gondar: Rundbogen mit rotem Tuffrahmen"""
    with k.at(p, ry):
        offen(k, w * 1.6, h + .08)
        if art: pol(k, TU2, bogP(w + .09, h + .07), .01); pol(k, GLOW if licht else DUNK, [(x, y + .015) for x, y in bogP(w, h)], .017, 'g' if licht else None); bx(k, TU4, (0, -.025, .02), (w + .13, .03, .045), ohne=(3,))
        else:
            pol(k, HO2, [(-w * .78, -.04), (w * .78, -.04), (w * .78, h + .04), (-w * .78, h + .04)], .01); pol(k, GLOW if licht else DUNK, [(-w / 2, 0), (w / 2, 0), (w / 2, h), (-w / 2, h)], .017, 'g' if licht else None); [bx(k, HO, (x * w * .72, y, .018), (.045, .045, .035), ohne=(3,)) for x in (1, -1) for y in (-.045, h + .005)]
        pol(k, HOD, [(-.007, .015), (.007, .015), (.007, h * .95), (-.007, h * .95)], .023)
def tuer(k, p, w=.32, h=.6, ry=0, c=HO, vorhang=T, art=0):
    """Tür: Balkenrahmen mit Eckköpfen (0) oder Tuffbogen (1); halber Vorhang in Spielerfarbe, Trittstein"""
    with k.at(p, ry):
        offen(k, w + .2, h + .09)
        if art: pol(k, TU2, bogP(w + .14, h + .09), .012); pol(k, TU4, bogP(w + .07, h + .045), .018); pol(k, c, bogP(w, h), .024); pol(k, HOD, [(-.008, 0), (.008, 0), (.008, h * .9), (-.008, h * .9)], .03)
        else:
            bx(k, HO2, (0, h, .025), (w + .2, .07, .07), ohne=()); [bx(k, HO2, (e * (w / 2 + .035), 0, .02), (.07, h, .06)) for e in (1, -1)]; pol(k, c, [(-w / 2, 0), (w / 2, 0), (w / 2, h), (-w / 2, h)], .02); [bx(k, HO, (e * (w / 2 + .05), y, .06), (.075, .075, .075), ohne=(3,)) for e in (1, -1) for y in (.05, h + .0)]
        if vorhang: q = h * (.8 if art else .97); k.add([(-w * .46, q, .034), (-w * .02, q, .034), (-w * .18, h * .38, .05), (-w * .42, h * .3, .05)], [(3, 2, 1, 0)], vorhang, mt(vorhang), jit=.02); k.add([(w * .02, q, .034), (w * .46, q, .034), (w * .42, h * .3, .05), (w * .18, h * .38, .05)], [(3, 2, 1, 0)], vorhang, mt(vorhang), jit=.02)
        bx(k, GS4, (0, 0, .11), (w + .2, .045, .18))
def eier(k, p, s=1., topf=True):
    """Dachspitze: umwickelter Strohschopf, schwarzer Tonkrug, Stab mit Straußeneiern"""
    x, y, z = p; lat(k, [(.075 * s, -.07 * s), (.06 * s, .03 * s), (.085 * s, .07 * s)], ST2, 7, p, cap=False)
    if topf: lat(k, [(.05 * s, .04 * s), (.1 * s, .1 * s), (.085 * s, .16 * s), (.035 * s, .19 * s), (.045 * s, .22 * s)], TON, 7, p, cap=TON)
    k.rod(HO2, (x, y + .1 * s, z), (x, y + .42 * s, z), .012 * s, 4); k.ball(EI, (x, y + .44 * s, z), (.042 * s, .058 * s, .042 * s), 0)
    for i in range(3): a = i * TAU / 3 + .4; u, v = math.sin(a) * .13 * s, math.cos(a) * .13 * s; stange(k, HO2, (x, y + .23 * s, z), (x + u, y + .29 * s, z + v), .009 * s, 3); k.ball(EI, (x + u, y + .31 * s, z + v), (.034 * s, .048 * s, .034 * s), 0)
def kegel(k, p, r, h, n=16, lagen=3, band=T, spitze=1., ph=.1):
    """Gestuftes Strohdach: überlappende Lagen mit dicker Kante, breiter Tuchring in Spielerfarbe, Straußeneier; p = Traufhöhe"""
    R_ = lambda t: r * (1 - t) ** 1.06 + .03; x, y, z = p
    rev(k, [(r * .72, .05), (r + .03, 0)], ST2, n, None, p=p, ph=ph)
    for i in range(lagen):
        a, b = i / lagen, (i + 1) / lagen; q = R_(a) + (.035 if i else 0); rev(k, [(q - .02, h * a - .05 if i else 0), (q, h * a + (.0 if i else .055)), (R_(b), h * b)], (ST, ST3)[i % 2], n, ST2 if i % 2 == 0 else ST, p=p, ph=ph)
    if band:
        t0, t1 = (.44, .62) if lagen > 2 else (.56, .76); lat(k, [(R_(t0) + .05, h * t0 - .015), (R_(t0) + .055, h * t0 + .01), (R_(t1) + .035, h * t1), (R_(t1), h * t1 + .012)], [KA, T, KA], n, p, ph, False)
    spitze and eier(k, (x, y + h - .04, z), spitze)
def rund(k, p, r, h, dach=.95, tuer_=0., fenster=(), c=GS, putz=False, n=14, band=T, over=.24, lagen=3, spitze=1., dicht=.42, tw=.3, th=.56, vorhang=T, pfosten=False, ry=0.):
    """Rundhaus: Trommel aus Bruchstein (putz = oben gekalkt), Balkenkranz unter der Traufe, Strohkegel"""
    with k.at(p, ry):
        ph = -PI / n; lat(k, [(r * 1.05, 0), (r * 1.04, .1), (r, .12), (r * .985, h * .55), (r * .97, h)], [GS3, GS2, c, KA if putz else tint(c, 1.05)], n, (0, 0, 0), ph, False)
        for i in range(n):
            a = i * TAU / n
            if dicht:
                with seg(k, (0, 0, 0), r * 1.0, a, n) as w: bruch(k, w * .96, h * (.55 if putz else .93), c, .14, .007, dicht, w * .5, .15)
            if i % 2 == 0: b = a + PI / n; stange(k, HO2, (math.sin(b) * r * .9, h - .04, math.cos(b) * r * .9), (math.sin(b) * (r + .13), h - .07, math.cos(b) * (r + .13)), .026, 5, ende=True)
        if tuer_ is not None:
            with seg(k, (0, 0, 0), r * 1.01, tuer_, n): tuer(k, (0, 0, 0), tw, min(th, h - .1), vorhang=vorhang)
        for a in fenster:
            with seg(k, (0, 0, 0), r * .995, a, n): fen(k, (0, h * .42, .005), .11, .15)
        if pfosten:
            for i in range(8): a = (i + .5) * TAU / 8; stange(k, HO, (math.sin(a) * (r + over * .8), 0, math.cos(a) * (r + over * .8)), (math.sin(a) * (r + over * .8), h - .0, math.cos(a) * (r + over * .8)), .028, 5)
        dach and kegel(k, (0, h - .06, 0), r + over, dach, n + 2, lagen, band, spitze)
def koepfe(k, w, y, n, z=0., r=.034, l=.09, c=HO):
    """Reihe runder Balkenköpfe in einer Wandebene"""
    for i in range(n): x = -w / 2 + w * (i + .5) / n; KOEPFE.append((k.st[-1].copy(), c, x, y, z, l, r))
def offen(k, w, h, ry=0): LOCH.append((k.st[-1].copy(), w, h))                 # Öffnung: hier sitzt kein Balkenkopf
def fertig(f):
    """Setzt die Balkenköpfe erst am Schluss, wenn alle Türen und Fenster stehen, und lässt die in einer Öffnung weg"""
    def g(k, *a, **q):
        KOEPFE.clear(); LOCH.clear(); f(k, *a, **q); auf = [(m.inverted(), w, h) for m, w, h in LOCH]
        for m, c, x, y, z, l, r in KOEPFE:
            p = m @ Vector((x, y, z + l)); L = [(i @ p, w, h) for i, w, h in auf]
            if any(abs(v.x) < w / 2 + r and -r < v.y < h + r and abs(v.z) < .2 for v, w, h in L): continue
            k.st.append(m); stange(k, c, (x, y, z - .01), (x, y, z + l), r, 6, ende=True); k.st.pop()
        KOEPFE.clear(); LOCH.clear()
    g.__name__ = f.__name__; g.__doc__ = f.__doc__; return g
KOEPFE, LOCH = [], []
def aksum(k, p, w, h, d, ry=0, lagen=3, sockel=.2, eck=.24, vor=.07, fenster=None, hinten=2, dach=True, band=T, kopf=True, c=GS):
    """Bau in der Art von Aksum: Stufensockel, vorspringende Ecken, Lagen aus Balken und Kalkputz, runde Balkenköpfe, Flachdach mit Brüstung"""
    with k.at(p, ry):
        for i in range(2 if sockel else 0): bx(k, (GS2, GS4)[i], (0, i * sockel / 2, 0), (w + .36 - i * .16, sockel / 2, d + .36 - i * .16))
        with k.at((0, sockel, 0)):
            H = h - sockel; bx(k, KA, (0, 0, 0), (w - vor * 2, H, d - vor * 2)); [bx(k, c, (a * (w - eck) / 2, 0, b * (d - eck) / 2), (eck, H, eck)) for a in (1, -1) for b in (1, -1)]
            for i in range(lagen):
                y = H * (i + .5) / lagen; bx(k, HO2, (0, y, 0), (w - vor * 2 + .03, .055, d - vor * 2 + .03), ohne=()); [bx(k, HO2, (a * (w - eck) / 2, y, b * (d - eck) / 2), (eck + .02, .05, eck + .02), ohne=()) for a in (1, -1) for b in (1, -1)]
                if kopf:
                    for q in 'vhrl':
                        with wand(k, q, w, d) as L: koepfe(k, L - eck * 2 - .06, y + .027, max(2, round((L - eck * 2) / .31)), -vor + .01, .032, .075)
            [bx(k, tint(c, .9), (0, H * i / lagen + H * .02, 0), (w - vor * 2 + .012, H * .1, d - vor * 2 + .012), ohne=(0, 1)) for i in range(lagen)]
            if hinten:
                with wand(k, 'h', w, d): [fen(k, (-w / 2 + eck + (w - 2 * eck) * (i + .5) / hinten, H * .56, -vor + .014), .13, H * .2) for i in range(hinten)]
            if dach: bx(k, tint(c, 1.08), (0, H, 0), (w + .08, .07, d + .08), ohne=()); band and bx(k, band, (0, H + .07, 0), (w + .03, .092, d + .03)); bx(k, GND2 if not band else 0xc4a07e, (0, H + .165, 0), (w - .14, .012, d - .14)); [bx(k, KA, (0, H + .165, e * (d / 2 - .035)), (w + .06, .05, .1), ohne=()) for e in (1, -1)]; [bx(k, KA, (e * (w / 2 - .035), H + .165, 0), (.1, .05, d - .13), ohne=()) for e in (1, -1)]
def stele(k, p, h=2.2, w=.34, ry=0, c=TU, stock=4, d=None):
    """Aksum-Stele: Pfeiler mit Scheintür, Scheinfenstern und Balkenköpfen je Stockwerk, oben halbrund"""
    d = d or w * .62
    with k.at(p, ry):
        bx(k, GS2, (0, 0, 0), (w * 2., .08, w * 1.7)); bx(k, GS4, (0, .08, 0), (w * 1.55, .07, w * 1.25)); y0 = .15; w1 = w * .78; H = h - y0 - w1 * .5; V = lambda y: w + (w1 - w) * y / H
        platte(k, c, [(-w / 2, y0), (w / 2, y0), (w1 / 2, y0 + H)] + [(math.cos(PI * i / 6) * w1 / 2, y0 + H + math.sin(PI * i / 6) * w1 * .52) for i in range(1, 6)] + [(-w1 / 2, y0 + H)], d)
        for z, e in ((d / 2, 0), (d / 2, PI)):
            with k.at((0, y0, 0), e), k.at((0, 0, z)):
                pol(k, TU3, [(-w * .2, .02), (w * .2, .02), (w * .2, H * .13), (-w * .2, H * .13)], .006)
                for i in range(stock):
                    y = H * (.18 + .8 * i / stock); q = V(y); u = H * .8 / stock; bx(k, tint(c, .8), (0, y, .004), (q * .96, u * .13, .03), ohne=(3,)); [bx(k, TU4, (x * q, y + u * .02, .02), (q * .13, u * .09, .02), ohne=(3,)) for x in ((-.33, 0, .33) if stock > 3 else (-.3, .3))]; [pol(k, TU3, [(x * q - q * .13, y + u * .3), (x * q + q * .13, y + u * .3), (x * q + q * .13, y + u * .8), (x * q - q * .13, y + u * .8)], .006) for x in (-.23, .23)]
                pol(k, T, [(math.cos(TAU * i / 8) * w1 * .24, H + w1 * .12 + math.sin(TAU * i / 8) * w1 * .24) for i in range(8)], .007)
def mauer(k, a, b, h=.5, d=.22, c=GS, krone=False, dicht=.45):
    """Bruchsteinmauer mit unregelmäßiger Krone; krone = Zinnen wie in Gondar"""
    L = math.dist(a, b); r = -math.atan2(b[1] - a[1], b[0] - a[0])
    q = .005 if abs(b[0] - a[0]) > abs(b[1] - a[1]) else 0; h += q      # Mauern über Eck: Kronen und Sockel nie auf genau gleicher Höhe
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), r):
        bx(k, GS3, (0, 0, 0), (L + .02, .08 + q, d + .05)); bx(k, c, (0, .08, 0), (L, h - .08, d))
        for q in 'vh':
            with wand(k, q, L, d): bruch(k, L * .97, h * .97, c, .1, .006, dicht)
        if krone: bx(k, TU2, (0, h, 0), (L + .01, .045, d + .05), ohne=()); n = max(1, round(L / .3)); [zinne(k, (-L / 2 + L * (i + .5) / n, h + .045, 0), .16, .17, d * .8) for i in range(n)]
        else: n = max(2, round(L / .24)); [bx(k, mix(c, GS4, k.R(.1, .7)), (-L / 2 + L * (i + .5) / n, h - .01, k.R(-.015, .015)), (L / n * k.R(.84, .98), k.R(.05, .1), d * k.R(.86, 1.04)), (0, k.R(-.1, .1), 0)) for i in range(n)]
def zinne(k, p, w, h, d, c=GS):
    """Gondar-Zinne mit Spitze"""
    x, y, z = p; bx(k, c, p, (w, h * .6, d)); k.add([(x - w / 2, y + h * .6, z + d / 2), (x + w / 2, y + h * .6, z + d / 2), (x + w / 2, y + h * .6, z - d / 2), (x - w / 2, y + h * .6, z - d / 2), (x, y + h * 1.08, z)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], TU4, jit=.03)
def ei(k, p, r, h=None, band=T, n=12, c=GS4, knauf=True):
    """Eiförmige Kuppel mit Farbband und Knauf"""
    h = h or r * 1.5; f = [(1., 0), (1.05, .16), (.99, .36), (.82, .6), (.52, .82), (.22, .95), (0, 1.)]; lat(k, [(r * a, h * b) for a, b in f], [c, T, tint(c, 1.04), c, tint(c, 1.06), c] if band else [c, tint(c, 1.05)] * 3, n, p)
    x, y, z = p; knauf and (k.rod(TU2, (x, y + h * .97, z), (x, y + h + r * .3, z), r * .07, 5), k.ball(EI, (x, y + h + r * .38, z), (r * .11, r * .16, r * .11), 0))
def rturm(k, p, r=.45, h=1.7, kup=True, fe=(0.,), c=GS, zi=True, n=12, band=T, gurt=True, dicht=.35):
    """Runder Eckturm von Gondar: verjüngt, Tuffgurte, Zinnenkranz, Eikuppel"""
    with k.at(p):
        ph = -PI / n; r1 = r * .86; lat(k, [(r * 1.1, 0), (r * 1.08, .12), (r, .13), (r1, h)], [GS3, GS2, c], n, (0, 0, 0), ph, False); V = lambda y: r + (r1 - r) * y / h
        for i in range(n):
            a = i * TAU / n
            with k.at((0, 0, 0), a), k.at((0, 0, (r + (r - r1) * .13 / h) * math.cos(PI / n) + .002), 0, 1, -math.atan2(r - r1, h - .13)): bruch(k, 2 * r1 * math.sin(PI / n) * .98, h * .94, c, .15, .007, dicht, .2, .16)
        if gurt: y = h * .56; lat(k, [(V(y) + .03, y), (V(y) + .03, y + .055)], TU2, n, (0, 0, 0), ph, True)
        lat(k, [(r1, h), (r1 + .07, h + .04), (r1 + .07, h + .1)], [TU2, TU4], n, (0, 0, 0), ph, KA2)
        for a in fe:
            for y in ((h * .26, h * .66) if h > 1.3 else (h * .4,)):
                with k.at((0, 0, 0), a), k.at((0, 0, V(y + .1) * math.cos(PI / n) + .012)): fen(k, (0, y, 0), .11, .19, art=1)
        if zi: [zinne_r(k, r1 + .02, h + .1, (i + .5) * TAU / 8, c) for i in range(8)]
        if kup: lat(k, [(r1 * .7, h + .1), (r1 * .7, h + .24)], c, n, (0, 0, 0), ph, False); ei(k, (0, h + .23, 0), r1 * .76, r1 * 1.3, band, n)
def zinne_r(k, r, y, a, c):
    with k.at((0, y, 0), a): zinne(k, (0, 0, r), .13, .15, .09, c)
def burg(k, p, w, h, d, ry=0, c=GS, fv=3, fh=3, fs=2, reihen=(.5,), zi=True, band=None, art=1, fw=.15, fh_=.26):
    """Kantiger Gondar-Bau: Bruchstein mit Tuffecken, Bogenfenster, Gesims und Zinnen"""
    with k.at(p, ry):
        bx(k, GS3, (0, 0, 0), (w + .08, .12, d + .08)); bx(k, c, (0, .1, 0), (w, h - .1, d))
        for a in (1, -1):
            for b in (1, -1): [bx(k, (TU2, TU)[j % 2], (a * (w / 2 - (.07, .05)[j % 2]), .12 + .17 * j, b * (d / 2 - (.05, .07)[j % 2])), ((.17, .12)[j % 2], .15, (.12, .17)[j % 2])) for j in range(int((h - .2) / .17))]
        for q, n in zip('vhrl', (fv, fh, fs, fs)):
            with wand(k, q, w, d) as L:
                bruch(k, L - .34, h * .96, c, .14, .006, .4)
                for y in reihen: [fen(k, (-L / 2 + .12 + (L - .24) * (i + .5) / n, h * y, .008), fw, fh_, art=art) for i in range(n)]
        bx(k, TU2, (0, h, 0), (w + .09, .06, d + .09), ohne=()); band and bx(k, band, (0, h - .1, 0), (w + .03, .09, d + .03), ohne=(0,)); bx(k, KA2, (0, h + .06, 0), (w - .1, .012, d - .1))
        if zi:
            for q in 'vhrl':
                with wand(k, q, w, d) as L: n = max(2, round((L - .1) / .3)); [zinne(k, (-L / 2 + L * i / n, h + .06, -.045), .15, .17, .09, c) for i in range(n)]
def altan(k, p, w=.7, ry=0):
    """Hölzerner Altan auf Balkenköpfen, Tuch in Spielerfarbe"""
    with k.at(p, ry): koepfe(k, w * .9, -.03, 3, 0, .03, .24, HO2); bx(k, HO, (0, 0, .13), (w, .035, .28), ohne=()); bx(k, HO2, (0, .22, .26), (w, .035, .035), ohne=()); [bx(k, HO2, (x * w / 2, 0, .26), (.035, .24, .035)) for x in (-.96, 0, .96)]; tuch(k, (0, .22, .265), w * .86, .24)
def tor(k, p, w=1.3, h=1.35, d=.36, ow=.66, oh=.95, ry=0, c=GS, zi=True, tief=False):
    """Gondar-Torbau mit Rundbogen aus rotem Tuff"""
    from araber import bogenwand
    P = [(-ow / 2, 0)] + [(-math.cos(PI * i / 8) * ow / 2, oh - ow / 2 + math.sin(PI * i / 8) * ow / 2) for i in range(9)] + [(ow / 2, 0)]
    with k.at(p, ry):
        bogenwand(k, (0, 0, 0), w, h, d, P, c)
        for e in (0, PI):
            with k.at((0, 0, 0), e), k.at((0, 0, d / 2)):
                A = [(x * (1 + .0), y) for x, y in P[1:-1]]; [pol(k, (TU2, TU4)[i % 2], [A[i], A[i + 1], (A[i + 1][0] * 1.3, oh - ow / 2 + (A[i + 1][1] - oh + ow / 2) * 1.3), (A[i][0] * 1.3, oh - ow / 2 + (A[i][1] - oh + ow / 2) * 1.3)], .01) for i in range(len(A) - 1)]; [bx(k, (TU2, TU4)[j % 2], (s * (ow / 2 + .05), .16 * j, .0), (.1, .16, .03), ohne=(0, 3)) for s in (1, -1) for j in range(int((oh - ow / 2) / .16 + .3))]
                bx(k, T, (0, h - .15, 0), (w * .9, .1, .025), ohne=(3,))
        bx(k, TU2, (0, h, 0), (w + .06, .05, d + .06), ohne=()); n = max(2, round(w / .3)); zi and [zinne(k, (-w / 2 + w * (i + .5) / n, h + .05, 0), .16, .18, d * .7, c) for i in range(n)]
        if tief: pol(k, DUNK, P, -d / 2 + .03)
def schirm(k, p, h=1.35, r=.42, c=T, c2=GE):
    """Zeremonienschirm mit Fransen auf hohem Stab"""
    x, y, z = p; stange(k, HO2, p, (x, y + h, z), .02, 5); n = 10; a, b = (x, y + h - r * .42, z), r * .42
    rev(k, [(r, 0), (r * .62, b * .62), (0, b)], c, n, KA, m=mt(c), p=a) if c != T else [k.add([(math.sin(i / n * TAU) * r + x, a[1], math.cos(i / n * TAU) * r + z), (math.sin((i + 1) / n * TAU) * r + x, a[1], math.cos((i + 1) / n * TAU) * r + z), (math.sin((i + 1) / n * TAU) * r * .6 + x, a[1] + b * .66, math.cos((i + 1) / n * TAU) * r * .6 + z), (math.sin(i / n * TAU) * r * .6 + x, a[1] + b * .66, math.cos(i / n * TAU) * r * .6 + z), (x, a[1] + b, z)], [(0, 1, 2, 3), (3, 2, 4)], T if i % 5 else KA, 't' if i % 5 else 'v', jit=.02) for i in range(n)]
    k.add([(math.sin(i / n * TAU) * r * .99 + x, a[1] + .004, math.cos(i / n * TAU) * r * .99 + z) for i in range(n)], [tuple(range(n))[::-1]], ST2); lat(k, [(r * 1.0, -.075), (r * 1.01, .0)], c2, n, a, 0, False); lat(k, [(r * .985, .0), (r * .98, -.075)], c2, n, a, 0, False); k.ball(GOLD, (x, y + h + .03, z), .034, 0)
# ---------- Pflanzen ----------
def kaffee(k, p, s=1., bee=8):
    """Kaffeestrauch: runder, mehrtriebiger Busch mit glänzendem Laub, rote Kirschen in Büscheln"""
    with k.at(p, k.R(0, 6), s):
        for i, (x, y, z, r, c) in enumerate(((.1, .19, .03, .145, KAF), (-.1, .21, .06, .14, KAF2), (0, .2, -.1, .145, KAF), (.0, .35, .01, .15, KAF2))): k.ball(c, (x, y, z), (r, r * .92, r), 0, .12, (k.R(0, 3), k.R(0, 3), 0)); i < 3 and k.rod(HO2, (x * .2, 0, z * .2), (x, y, z), .015, 3)
        for i in range(bee): a = i * 2.4 + .4; h = (.16, .27, .4)[i % 3]; q = (.225, .215, .14)[i % 3]; perle(k, BEE, (math.cos(a) * q, h, math.sin(a) * q), .036)
def kreihe(k, a, b, n=4, s=1.): [kaffee(k, (a[0] + (b[0] - a[0]) * i / max(1, n - 1), 0, a[1] + (b[1] - a[1]) * i / max(1, n - 1)), s * k.R(.9, 1.1), 7) for i in range(n)]
def enset(k, p, s=1.):
    """Zierbanane: dicker Schaft, hoch stehende breite Blätter mit roter Rippe"""
    with k.at(p, k.R(0, 6), s):
        lat(k, [(.09, 0), (.07, .25), (.04, .38)], [0x8a5a4a, GR2], 6)
        for i in range(7):
            with k.at((0, .28, 0), i * TAU / 7 + .2 * (i % 2)): q = .8 + .2 * (i % 2); k.add([(0, 0, .02), (.075, .28 * q, .14), (.07, .5 * q, .3), (0, .56 * q, .46), (-.07, .5 * q, .3), (-.075, .28 * q, .14), (0, .31 * q, .11), (0, .54 * q, .28)], [f for g in ((0, 1, 6), (1, 2, 7, 6), (2, 3, 7), (3, 4, 7), (4, 5, 6, 7), (5, 0, 6)) for f in (g, g[::-1])], (GR, 0x9ab858)[i % 2], jit=.08)
def kandelaber(k, p, s=1.):
    """Kandelaber-Wolfsmilch"""
    with k.at(p, k.R(0, 6), s):
        k.rod(0x6b5a44, (0, 0, 0), (0, .42, 0), .06, 6, .85)
        for i in range(7): a = i * TAU / 7; r = .24 + .05 * (i % 2); schlauch(k, (GR2, 0x7f9a4c)[i % 2], [(0, .38, 0), (math.cos(a) * r, .5, math.sin(a) * r), (math.cos(a) * r * 1.12, .98 - .1 * (i % 2), math.sin(a) * r * 1.12)], [.045, .05, .032], 5, ende=True)
        stange(k, GR2, (0, .4, 0), (0, 1.05, 0), .05, 5, .7, ende=True)
def akazie(k, p, s=1.):
    """Schirmakazie"""
    with k.at(p, k.R(0, 6), s):
        k.tube(0x7d5e44, [(0, -.03, 0), (.04, .4, .02), (-.02, .78, 0)], [.085, .06, .05], 6)
        for a, r, y in ((.4, .42, 1.12), (2.5, .4, 1.06), (4.5, .44, 1.14)): stange(k, 0x7d5e44, (-.02, .7, 0), (math.cos(a) * r * .8, y, math.sin(a) * r * .8), .035, 4, .6); lat(k, [(.12, -.03), (.36, .03), (.28, .12), (0, .17)], [GR2, GR, 0x9cb45a], 8, (math.cos(a) * r, y, math.sin(a) * r), a, False, jit=.1)
        lat(k, [(.1, -.02), (.33, .04), (.24, .13), (0, .18)], [GR2, GR, 0x9cb45a], 8, (0, 1.24, 0), 0, False, jit=.1)
def gras(k, p, w, d, c=GR): x, y, z = p; flach(k, c, [(x + w / 2 * a, z + d / 2 * b) for a, b in ((-1, .6), (-.7, 1), (.6, 1), (1, .5), (1, -.7), (.6, -1), (-.8, -.95), (-1, -.4))], .058)
# ---------- Leute und Beiwerk ----------
def ae(k, p, ry=0, c=WE, s=1., haut=None, kopf=0, sitz=False):
    """Zierfigur in weißer Schamma mit breitem Farbstreifen; kopf 0 Haar, 1 Turban, 2 Tuch"""
    x, y, z = p; h = haut or k.pick(HAUT)
    with k.at(p, ry, s):
        if sitz: lat(k, [(.12, 0), (.125, .08), (.085, .14), (.062, .27)], [c, c, T if c != T else WE], 7, m=None if c != T else None); y0 = -.09; bx(k, HO, (0, 0, -.04), (.17, .06, .15))
        else: lat(k, [(.082, 0), (.088, .12), (.09, .19), (.06, .34)], [c, T if c != T else WE, c], 7); y0 = 0
        k.ball(h, (0, .4 + y0, .005), .054, 0)
        if kopf == 1: lat(k, [(.055, .41), (.072, .435), (.05, .475)], WE, 7, (0, y0, 0))
        elif kopf == 2: lat(k, [(.075, .32), (.064, .42), (.04, .465)], [WE, T], 7, (0, y0, -.012))
        else: k.ball(0x211714, (0, .425 + y0, -.012), (.06, .045, .058), 0)
def mesob(k, p, s=1., c=T):
    """Bunter geflochtener Korbtisch mit Spitzdeckel"""
    lat(k, [(.1, 0), (.06, .09), (.13, .17), (.135, .2)], [ROT, GE, c], 9, p, s=s, cap=False); lat(k, [(.14, .195), (.12, .24), (.05, .31), (.012, .36), (.02, .38)], [GE, c, ROT, GE], 9, p, s=s)
def kanne(k, p, s=1.):
    """Kaffeekanne (Jebena) aus schwarzem Ton: runder Bauch, langer Hals, Henkel, Tülle"""
    with k.at(p, 0, s): lat(k, [(.03, 0), (.075, .05), (.06, .11), (.022, .14), (.018, .22), (.032, .24)], TON, 8, cap=ST2); k.tube(TON, [(.02, .21, 0), (.085, .18, 0), (.07, .08, 0)], .01, 4); k.rod(TON, (-.05, .08, 0), (-.11, .15, 0), .014, 4, .7)
def kaffeerunde(k, p, ry=0, s=1., leute=3, sch=True):
    """Kaffeerunde: Gras gestreut, Kohlebecken mit Kanne, niedriger Tisch mit Tässchen, Sitzende auf Hockern"""
    with k.at(p, ry, s):
        flach(k, GR, [(math.cos(-a) * .55, math.sin(-a) * .5) for a in [i * TAU / 9 for i in range(9)]][::-1], .066); bx(k, HO, (0, .05, .12), (.36, .1, .2), ohne=()); [lat(k, [(.012, .15), (.022, .185)], WE, 5, (x, 0, z), cap=0x3a2016) for x in (-.12, -.04, .04, .12) for z in (.08, .16)]
        lat(k, [(.06, .05), (.045, .1), (.085, .15)], TON, 7, (-.02, 0, -.15), cap=EMBER, m=None); kanne(k, (-.02, .14, -.15), .85); k.mark('smoke', (-.02, .42, -.15))
        for x, z, r, q in ((-.4, .02, 1.5, 2), (.4, .0, -1.5, 1), (.08, -.42, 0, 0))[:leute]: ae(k, (x, .04, z), r, WE, 1., None, q, True)
def rschild(k, p, r=.2, ry=0, rx=-.15, c=T):
    """Runder gewölbter Fellschild mit Messingbeschlag, Rückseite Leder"""
    n = 10
    with k.at(p, ry), k.at((0, 0, 0)): offen(k, r * 2, r * 2)
    with k.at(p, ry, 1, rx), k.at((0, r, 0), 0, 1, PI / 2): lat(k, [(r * 1.05, -.02), (r, .012), (r * .62, .05), (r * .22, .085), (0, .1)], [GOLD, c, FELL, GOLD], n, cap=False)
    with k.at(p, ry, 1, rx), k.at((0, r, 0)): k.add([(math.sin(i / n * TAU) * r * 1.05, math.cos(i / n * TAU) * r * 1.05, -.02) for i in range(n)], [tuple(range(n))], HO2)
def krug(k, p, s=1.): topf(k, p, s, 0x9a4f38, 0x7a3c2c, 1)
def feldkorb(k, p, s=1.): korb(k, p, s, BEE, ST2)
def fahne(k, p, h=1.6): mast(k, p, h, .6, .42)
def rind(k, p, ry=0, c=0x8a5236, s=1.):
    """Buckelrind mit hohen Leierhörnern"""
    with k.at(p, ry, s):
        [stange(k, tint(c, .8), (x, 0, z), (x * .9, .3, z), .028, 5, 1.3) for x in (.08, -.08) for z in (.2, -.2)]; from units import loft
        loft(k, c, [(0, .38, -.32, .06, .08), (0, .37, -.22, .13, .13), (0, .36, .05, .13, .14), (0, .42, .24, .1, .13), (0, .46, .36, .05, .07)], 7); k.ball(c, (0, .53, .17), (.07, .07, .09), 0); k.rod(c, (0, .47, .3), (0, .44, .55), .062, 6, .6); [schlauch(k, 0xeadfc8, [(q * .04, .5, .38), (q * .14, .6, .38), (q * .15, .78, .36), (q * .1, .9, .36)], [.022, .02, .015, .004], 4) for q in (1, -1)]; k.tube(tint(c, .7), [(0, .42, -.32), (0, .2, -.38)], [.014, .02], 4); bx(k, T, (0, .49, -.06), (.2, .03, .26))
def pferd_(k, p, ry=0, c=0x6a4030, s=1.): nag(k, p, ry, c, s, True)
def ladung(k, p, n=3):
    """Kaffeesäcke"""
    x, y, z = p; [sck(k, (x + u, y + v, z + w), .95, 0xc9ad7c) for u, v, w in ((0, 0, 0), (.2, 0, .05), (.09, 0, .2), (.1, .17, .06))[:n]]
def pflaster(k, p, w, d): pfl(k, p, w, d, KA2, 0xc6a78c, .4)
def beetk(k, p, w, d, ry=0, n=None): beet(k, p, w, d, n or max(3, round(w / .24)), ry, (KAF2, BEE, GR, GE), GS2)
# ====================================================================== Haupthallen (4 × 4)
def hall_0_55(k):                                                       # Hof des Negus: großes Rundhaus mit doppeltem Strohkegel, zwei kleinere, Bruchsteinmauer, Kaffeerunde unterm Schirm
    bod(k, 5.85, 5.85, GND); gras(k, (-1.7, 0, 1.6), 1.5, 1.3); gras(k, (1.9, 0, .6), 1.2, 1.6); rund(k, (0, 0, -.85), 1.32, 1.12, .8, 0, (.9, -.9, 1.8, -1.8, 2.7, -2.7), over=.3, lagen=2, spitze=0, band=T, pfosten=True, tw=.42, th=.8, n=16)
    lat(k, [(.62, 1.5), (.6, 1.98)], KA, 12, (0, 0, -.85), cap=False); [fen(k, (math.sin(a) * .6, 1.68, -.85 + math.cos(a) * .6), .1, .16, a) for a in (0, 1.05, -1.05, 2.1, -2.1, PI)]; kegel(k, (0, 1.95, -.85), .86, .78, 14, 2, T, 1.25)
    rund(k, (-2.0, 0, -1.55), .62, .72, .68, .6, (-1.2,), lagen=2, spitze=.85); rund(k, (2.05, 0, -1.6), .56, .68, .62, -.6, (1.2,), lagen=2, spitze=.85)
    [mauer(k, a, b, .36, .2) for a, b in (((-2.62, -.9), (-2.66, .7)), ((-2.62, .85), (-2.05, 2.05)), ((-1.95, 2.15), (-.85, 2.5)), ((.85, 2.5), (1.95, 2.15)), ((2.05, 2.05), (2.62, .85)), ((2.66, .7), (2.62, -.95)), ((-1.2, -2.6), (1.2, -2.6)))]
    kaffeerunde(k, (1.35, 0, 1.15), -.3, 1.15); schirm(k, (1.95, 0, 1.55), 1.5, .5); stele(k, (-.98, 0, 1.75), 1.35, .24, stock=3); rind(k, (-1.75, 0, .55), .7); kreihe(k, (-2.15, 1.55), (-1.45, 1.95), 3); enset(k, (-1.55, 0, -2.3), 1.2); akazie(k, (2.2, 0, -.55), .95); kandelaber(k, (.95, 0, -2.35), .9)
    ae(k, (-.55, 0, .75), .2, WE, 1.05, None, 1); ae(k, (.5, 0, .7), -.3, WE, 1.05); [krug(k, (x, 0, z), 1.1) for x, z in ((.95, .3), (1.12, .42))]; [fahne(k, (e * .98, 0, 2.2), 1.9) for e in (1, -1)]; k.mark('spots', (0, 0, 2.4), PI)
def hall_1_55(k):                                                       # Palast von Aksum: Stufensockel, Balkenlagen, vier Ecktürme, Freitreppe zwischen zwei Stelen
    bod(k, 5.85, 5.85, GND); pflaster(k, (0, 0, 1.2), 2.2, 2.3); bx(k, GS2, (0, 0, -1.1), (4.5, .16, 2.75)); bx(k, GS4, (0, .16, -1.1), (4.3, .12, 2.55)); aksum(k, (0, .28, -1.15), 2.5, 1.55, 1.7, sockel=0, lagen=4, hinten=3)
    for e in (1, -1):
        for z, h in ((-.3, 1.75), (-1.95, 2.05)): aksum(k, (e * 1.6, .28, z), .92, h, .86, sockel=0, lagen=3, eck=.2, hinten=1 if z < -1 else 0); fen(k, (e * 1.6, .28 + h * .62, z + .367), .15, .24); fen(k, (e * 1.99, .28 + h * .6, z), .13, .22, e * PI / 2); ei(k, (e * 1.6, .28 + h + .17, z), .27, .34, T, 8)
    aksum(k, (0, 1.98, -1.25), 1.35, .72, .95, sockel=0, lagen=2, eck=.18, hinten=2); [fen(k, (x, 2.22, -.838), .15, .22) for x in (-.3, .3)]; tuer(k, (0, .28, -.362), .5, .82); [fen(k, (x, .85, -.365), .16, .28) for x in (-.66, .66)]; stu(k, (0, 0, .175), 1.1, 3, .17, .094, GS4)
    [stele(k, (e * 1.15, 0, 1.0), 2.1, .32) for e in (1, -1)];  rund(k, (-2.0, 0, 1.45), .5, .6, .55, .7, lagen=2, spitze=.75, over=.2); kaffeerunde(k, (1.9, 0, .72), -.6, .95, 1); [kreihe(k, (e * .95, 1.75), (e * .95, 2.35), 2, .95) for e in (1, -1)]; schirm(k, (.62, 0, .85), 1.4, .4); ae(k, (.62, 0, 1.05), 0, WE, 1.1, None, 1); ae(k, (-.5, 0, 1.0), .3); enset(k, (-2.45, 0, .5), 1.); kandelaber(k, (2.45, 0, 1.75), .85)
    [mauer(k, a, b, .34, .18) for a, b in (((-2.6, 2.4), (-1.1, 2.5)), ((1.1, 2.5), (2.6, 2.4)))]; [fahne(k, (e * 1.3, 0, 2.15), 1.8) for e in (1, -1)]; k.mark('spots', (0, 0, 2.6), PI)
def hall_2_55(k):                                                       # Schloss von Gondar: Wohnburg mit vier Eikuppeln, hoher Wachtturm, Freitreppe, Ringmauer, Kaffeegarten
    bod(k, 5.9, 5.9, GND, 22); pflaster(k, (0, 0, .95), 2.3, 2.7); [gras(k, (e * 1.85, 0, .95), 1.2, 2.2) for e in (1, -1)]; burg(k, (0, 0, -1.35), 2.7, 1.62, 1.75, fv=0, fh=4, fs=2, reihen=(.24, .62), band=T); [fen(k, (x, y, -.466), .16, .28, art=1) for x, y in ((-.75, .42), (.75, .42), (-.75, 1.03), (.75, 1.03))]
    [rturm(k, (e * 1.42, 0, z), .52, 2.0, fe=(0., e * PI / 2) if z > -1 else (PI, e * PI / 2)) for e in (1, -1) for z in (-.5, -2.18)]; burg(k, (-.42, 1.66, -1.6), 1.05, 1.35, 1.0, fv=2, fh=2, fs=1, reihen=(.5,), band=T); burg(k, (-.42, 3.05, -1.6), .5, .38, .48, fv=1, fh=1, fs=1, reihen=(.25,), fw=.11, fh_=.17); ei(k, (-.42, 3.5, -1.6), .24, .34, T, 10); ei(k, (.72, 1.67, -1.65), .42, .6, T)
    tuer(k, (0, .47, -.47), .46, .78, art=1); bx(k, GS2, (0, 0, -.22), (1.0, .47, .5)); bx(k, KA2, (0, .47, -.22), (1.04, .03, .54)); stu(k, (0, 0, .03), .8, 4, .16, .115, GS4); altan(k, (0, 1.42, -.47), .9)
    [mauer(k, a, b, .72, .24, krone=True) for a, b in (((-2.6, 2.3), (-.95, 2.3)), ((.95, 2.3), (2.6, 2.3)), ((-2.62, -.2), (-2.62, 2.0)), ((2.62, 2.0), (2.62, -.2)))]; tor(k, (0, 0, 2.3), 1.15, 1.3, .4, .7, .95); [rturm(k, (e * .8, 0, 2.3), .33, 1.3, fe=(0.,), n=10) for e in (1, -1)]; [rturm(k, (e * 2.5, 0, 2.25), .34, 1.05, fe=(0.,), n=10) for e in (1, -1)]
    [kreihe(k, (e * x, .55), (e * x, 1.65), 3) for e in (1, -1) for x in (1.45, 2.05)]; kaffeerunde(k, (-.72, 0, 1.15), .4, .9, 2); schirm(k, (.75, 0, .65), 1.45, .42); ae(k, (.7, 0, .9), 0, WE, 1.1, None, 1); ae(k, (.35, 0, 1.5), .3); stele(k, (2.35, 0, -1.4), 1.7, .28); stele(k, (-2.4, 0, -1.35), 1.35, .24, stock=3); enset(k, (-2.35, 0, -2.4), 1.1); enset(k, (2.4, 0, -2.4), 1.1); [fahne(k, (e * 1.35, 0, 2.68), 1.8) for e in (1, -1)]; k.mark('spots', (0, 0, 2.8), PI)
# ====================================================================== Wohnhäuser (2 × 2)
def fhome_55_0(k):                                                      # a: Rundhaus im Garten mit Zierbananen und Kaffee
    bod(k, 2.85, 2.85, GND); gras(k, (.85, 0, .5), 1., 1.2); rund(k, (-.25, 0, -.4), .72, .72, .78, .25, (1.7, -1.4, PI), spitze=.95); enset(k, (1.0, 0, -.75), .95); enset(k, (.75, 0, -1.12), .75); kreihe(k, (1.05, .1), (1.0, .85), 3, .9); mauer(k, (-1.3, .75), (-.75, 1.2), .22, .15); mauer(k, (.15, 1.25), (.8, 1.25), .22, .15); krug(k, (.4, 0, .25), .95); mesob(k, (-.65, .05, .65), .9); ae(k, (-.85, 0, .5), .9, WE, .95, None, 2); fahne(k, (-1.22, 0, .25), 1.25)
def fhome_55_0_b(k):                                                    # b: Haus und Speicher, Kaffeerunde vor der Tür
    bod(k, 2.85, 2.85, GND); rund(k, (.3, 0, -.5), .66, .68, .72, 0, (1.4, -1.6, PI), spitze=.9)
    with k.at((-.85, .22, -.75)): [stange(k, HO, (x, -.22, z), (x, .05, z), .035, 5) for x in (.2, -.2) for z in (.2, -.2)]; lat(k, [(.33, 0), (.38, .22), (.32, .46)], [HO, ST2], 10, cap=HO); lat(k, [(.33, .0), (.33, .001)], HO2, 10); kegel(k, (0, .43, 0), .5, .42, 12, 2, T, .7)
    kaffeerunde(k, (-.35, 0, .65), .3, .95); [krug(k, (x, 0, z), .9) for x, z in ((.95, .25), (1.08, .4))]; kreihe(k, (.65, 1.05), (1.15, .85), 2, .85); fahne(k, (1.22, 0, -.05), 1.25)
def fhome_55_0_c(k):                                                    # c: Hirtenhof: niedriges Haus im Steinring, Buckelrind
    bod(k, 2.85, 2.85, GND); rund(k, (-.4, 0, -.55), .64, .6, .8, .4, (1.8, -1.3, PI), spitze=.9, lagen=4); [mauer(k, (math.cos(a) * 1.22, math.sin(a) * 1.2), (math.cos(a + .5) * 1.22, math.sin(a + .5) * 1.2), .26, .15) for a in (-.75, -.22, .32, .85, 1.9, 2.45)]; rind(k, (.55, 0, .35), .7, 0x8a5236, .95); rind(k, (.8, 0, -.45), -.5, 0xd9c4a8, .72); trough(k, (.05, 0, .85), .2, .5, HO2, .2); ae(k, (-.3, 0, .55), .6); kandelaber(k, (.55, 0, -1.1), .75); fahne(k, (-1.2, 0, .25), 1.25)
def fhome_55_1(k):                                                      # a: Doppelhaus aus zwei Rundbauten mit Verbindungsgang
    bod(k, 2.9, 2.9, GND); rund(k, (-.52, 0, -.5), .68, .88, .8, 0, (1.5, -1.5, PI), putz=True, spitze=.95); rund(k, (.72, 0, -.72), .5, .72, .62, .3, (1.6, PI), spitze=.75, over=.2, lagen=2, dicht=.3); burg(k, (.2, 0, -.65), .5, .62, .42, fv=1, fh=1, fs=0, reihen=(.4,), zi=False, art=0, fw=.1, fh_=.15); kreihe(k, (.45, .8), (1.05, .5), 2, .95); gras(k, (.8, 0, .7), .9, .75); ae(k, (-1.15, 0, .7), 1.2, WE, .95, None, 2); krug(k, (-.05, 0, .25), .95); mauer(k, (-1.2, 1.2), (-.3, 1.25), .22, .15); fahne(k, (1.2, 0, 1.0), 1.4)
def fhome_55_1_b(k):                                                    # b: Haus der Weberin: Rundhaus mit Umgang, Grubenwebstuhl, Schammas auf der Leine
    bod(k, 2.9, 2.9, GND); rund(k, (0, 0, -.5), .7, .8, .88, 0, (1.4, -1.4, 2.4, -2.4), spitze=1., over=.38, pfosten=True, lagen=3); [stange(k, HO, (x, 0, .85), (x, .74, .85), .022, 4) for x in (.12, 1.2)]; k.rod(ROPE, (.12, .72, .85), (1.2, .72, .85), .01, 3); [(tuch(k, (.39 + i * .5, .72, .85), .4, .5, 0, WE), bx(k, T, (.39 + i * .5, .27, .885), (.405, .12, .03), ohne=())) for i in range(2)]
    with k.at((-.72, 0, .8), .3): [stange(k, HO2, (x, 0, z), (x, .5, z), .02, 4) for x in (.25, -.25) for z in (.18, -.18)]; [k.rod(HO, (-.28, .49, z), (.28, .49, z), .018, 4) for z in (.18, -.18)]; k.add([(-.2, .3, .3), (.2, .3, .3), (.2, .34, -.2), (-.2, .34, -.2)], [(0, 1, 2, 3), (3, 2, 1, 0)], WE); k.add([(-.2, .305, .22), (.2, .305, .22), (.2, .318, .06), (-.2, .318, .06)], [(0, 1, 2, 3)], T, 't')
    ae(k, (-.8, 0, .48), .3, WE, .95, None, 2); enset(k, (1.1, 0, -.95), .8); feldkorb(k, (.2, 0, .5), .9); fahne(k, (-1.22, 0, .2), 1.4)
def fhome_55_1_c(k):                                                    # c: Hidmo aus Tigray: kantiges Steinhaus mit Balkenköpfen, Dachgarten, Hofmauer
    bod(k, 2.9, 2.9, GND); aksum(k, (-.15, 0, -.7), 1.75, 1.0, 1.0, lagen=2, eck=.2, sockel=.12, hinten=2); tuer(k, (-.15, .12, -.265), .3, .56); [fen(k, (x, .5, -.262), .13, .2) for x in (-.7, .4)]; [bx(k, tint(GS4, 1 - .04 * (i % 2)), (1.0, 0, .3 - .13 * i), (.34, .15 * (i + 1), .13)) for i in range(6)]
    [mauer(k, a, b, .32, .15) for a, b in (((-1.2, -.1), (-1.2, 1.1)), ((-1.1, 1.18), (-.4, 1.18)), ((.4, 1.18), (1.15, 1.18)), ((1.22, 1.1), (1.22, .45)))]; mesob(k, (-.55, 1.13, -.75), .8); [krug(k, (x, 1.13, -.95), .8) for x in (.25, .42)]; kaffee(k, (-.85, 0, .75), .95); kaffee(k, (-.8, 0, .3), .85); feldkorb(k, (.75, 0, .75), 1.); ae(k, (.35, 0, .55), -.4, WE, 1., None, 1); fahne(k, (-1.0, 0, -1.28), 1.7)
def fhome_55_2(k):                                                      # a: zweistöckiges Rundhaus aus Lalibela mit Außentreppe
    bod(k, 2.95, 2.95, GND); rund(k, (-.15, 0, -.4), .82, 1.5, .85, 0, (), spitze=1.05, c=TU, dicht=.4, th=.6)
    lat(k, [(.86, .78), (.86, .86)], TU3, 14, (-.15, 0, -.4), -PI / 14, True)
    for a, y in ((.9, .4), (-.9, .4), (0, 1.02), (1.35, 1.02), (-1.35, 1.02), (2.7, 1.0), (-2.7, 1.0), (PI, .35)):
        with seg(k, (-.15, 0, -.4), .815, a): fen(k, (0, y, .004), .14, .22)
    for i in range(6): a = 1.0 + i * .2; bx(k, GS4, (-.15 + math.sin(a) * 1.02, 0, -.4 + math.cos(a) * 1.02), (.34, .13 * (i + 1), .22), (0, a, 0))
    kreihe(k, (.95, .75), (1.2, .1), 3, .85); kaffee(k, (.4, 0, 1.1), .9); mauer(k, (-1.25, .85), (-.7, 1.25), .24, .15); mesob(k, (-.75, .05, .75), 1.); ae(k, (-.45, 0, .85), -.6, WE, 1., None, 2); schirm(k, (.35, 0, .72), 1.15, .32); [krug(k, (-1.15, 0, z), .95) for z in (.25, .45)]; fahne(k, (1.2, 0, 1.15), 1.5)
def fhome_55_2_b(k):                                                    # b: Stadthaus in Gondar: Steinbau mit Eikuppel und Altan
    bod(k, 2.95, 2.95, GND); burg(k, (.2, 0, -.6), 1.5, 1.35, 1.15, fv=0, fh=2, fs=2, reihen=(.55,), band=T); rturm(k, (-.72, 0, -.35), .42, 1.55, fe=(0., -PI / 2)); tuer(k, (.2, 0, -.022), .34, .6, art=1); [fen(k, (.2 + e * .5, .28, -.018), .14, .24, art=1) for e in (1, -1)]; altan(k, (.35, .84, -.025), .72); [fen(k, (.35 + x, .9, -.018), .12, .22, art=1) for x in (-.18, .18)]; pflaster(k, (.1, 0, .75), 1.7, .9); kreihe(k, (.95, .45), (.95, 1.05), 2, .95); kaffeerunde(k, (-.55, 0, .82), .2, .8, 2); enset(k, (1.22, 0, -1.2), .7); fahne(k, (1.22, 0, 1.2), 1.5)
def fhome_55_2_c(k):                                                    # c: Kaffeehändler: Rundhaus mit Laden, Röstplatz, Säcke, Maultier
    bod(k, 2.95, 2.95, GND); rund(k, (-.45, 0, -.45), .8, .98, .9, 0, (1.4, -1.4, 2.6, -2.6), putz=True, spitze=1.); aksum(k, (.75, 0, -.75), .95, .85, .85, lagen=2, eck=.16, sockel=.1, hinten=1); tuer(k, (.75, .1, -.385), .28, .5); awn(k, (.75, .82, -.3), .95, .5, .16, 5, T, KA); ladung(k, (.35, 0, .15), 4); ladung(k, (1.0, 0, .2), 3); lat(k, [(.12, .1), (.2, .16), (.21, .18)], TON, 9, (-.15, 0, .95), cap=0x4a2a1c); [bx(k, GS2, (-.15 + x, 0, .95 + z), (.08, .12, .08)) for x, z in ((.12, .05), (-.1, .08), (0, -.12))]; ae(k, (-.5, 0, .95), 1.4, WE, 1., None, 1); kanne(k, (.1, .045, 1.05), .9); pferd_(k, (.75, 0, .95), -1.2, 0x7a6a5c, .72); kreihe(k, (-1.2, .5), (-1.15, 1.1), 2, .9); fahne(k, (1.25, 0, .55), 1.5)
# ====================================================================== Volksbau: Felsenhalle
def uniq_55(k):                                                         # In den Fels gehauen: Block aus rotem Tuff, umlaufender Graben, freistehende Halle mit Reliefdach (ineinandergesetzte Rechtecke), Treppe hinab
    bod(k, 4.45, 4.45, GND, 22); A, B, H, Y = 2.05, 1.42, .82, .055      # Außenkante, Grabenkante, Höhe des Felsrands, Grabensohle
    k.add([(-A, Y, -A), (A, Y, -A), (A, Y, A), (-A, Y, A)], [(3, 2, 1, 0)], TU3, jit=.02)
    g = .46                                                            # halbe Breite des Zugangs
    def rand(P, Q, h0=H, hq=H):
        """Randstück: innen senkrecht gehauene Wand, oben Fels mit Grasnarbe, außen Böschung in groben Stufen"""
        n = max(2, round(math.dist(P, Q) / .5)); L = V3((P[0], 0, P[1])); M = V3((Q[0], 0, Q[1])); d = (M - L).normalized(); o = V3((d.z, 0, -d.x)) if (V3((d.z, 0, -d.x))).dot((L + M) / 2) > 0 else V3((-d.z, 0, d.x)); R0 = []
        for i in range(n + 1): p = L.lerp(M, i / n); e = 0 if i in (0, n) else k.R(-.05, .05); R0.append((p, p + o * .16 + V3((0, H + e * .6, 0)), p + o * (.42 + e) + V3((0, H + k.R(-.06, .05), 0)), p + o * (.58 + e * .6) + V3((0, H * .45, 0)), p + o * .72))
        for i in range(n):
            a, b = R0[i], R0[i + 1]; tief = V3((0, H, 0)); q = lambda F, c, j=.05: k.add([tuple(v) for v in F], [(0, 1, 2, 3) if ((F[1] - F[0]).cross(F[2] - F[0])).dot(q.o) > 0 else (3, 2, 1, 0)], c, jit=j)
            q.o = -o; q((a[0], b[0], b[0] + tief, a[0] + tief), TU2); q.o = V3((0, 1, 0)); q((a[0] + tief, b[0] + tief, b[1], a[1]), TU4); q((a[1], b[1], b[2], a[2]), (GR, GR2)[i % 2]); q.o = o + V3((0, .5, 0)); q((a[2], b[2], b[3], a[3]), TU, .08); q((a[3], b[3], b[4], a[4]), (TU2, TU)[i % 2], .08)
        for p, s in ((R0[0], -1), (R0[-1], 1)): F = [p[0], p[0] + V3((0, H, 0)), p[1], p[2], p[3], p[4]]; n_ = (F[1] - F[0]).cross(F[3] - F[0]); f = tuple(range(6)); k.add([tuple(v) for v in F], [f if n_.dot(d * s) > 0 else f[::-1]], TU2, jit=.04)
    rand((-B, B), (-B, -B)); rand((-B, -B), (B, -B)); rand((B, -B), (B, B)); rand((g, B), (B, B)); rand((-B, B), (-g, B))
    for x, z in ((-1, -1), (1, -1), (1, 1), (-1, 1)):                      # Ecken: runde Felsklötze über Grasnarbe
        P = [(x * B, z * B), (x * (B + .55), z * B), (x * (B + .42), z * (B + .42)), (x * B, z * (B + .55))]; lat(k, [(.655, 0), (.53, H * .5), (.36, H * .98), (.0, H * 1.02)], [TU2, TU, GR2], 12, (x * (B + .16), 0, z * (B + .16)), .3, False, jit=.1); k.rock(TU, (x * (B + .28), H * .75, z * (B + .2)), (.2, .22, .18), 10)
    # Halle: 1,72 × 2,0, senkrecht aus dem Fels gehauen
    w, d, h = 1.72, 1.98, .93
    with k.at((0, Y, -.08)):
        [bx(k, (TU2, TU3)[i], (0, .05 * i, 0), (w + .22 - .1 * i, .05, d + .22 - .1 * i)) for i in range(2)]; bx(k, TU, (0, .1, 0), (w, h - .1, d)); [bx(k, TU4, (a * (w / 2 - .06), .1, b * (d / 2 - .06)), (.16, h - .1, .16)) for a in (1, -1) for b in (1, -1)]
        for q in 'vhrl':
            with wand(k, q, w, d) as L:
                bx(k, TU4, (0, h * .5, 0), (L - .16, .035, .03), ohne=(3,)); n = 3 if q in 'vh' else 4
                for i in range(n):
                    x = -L / 2 + L * (i + .5) / n
                    if q == 'v' and i == 1: continue
                    pol(k, TU4, [(x - .07, .17), (x + .07, .17), (x + .07, .43), (x - .07, .43)], .006); pol(k, DUNK, [(x - .022, .2), (x + .022, .2), (x + .022, .4), (x - .022, .4)], .011)
                    pol(k, TU4, bogP_(x, .58, .17, .25), .006); pol(k, GLOW, bogP_(x, .605, .1, .19), .011, 'g')
        tuer(k, (0, .1, d / 2), .34, .56); bx(k, TU2, (0, h, 0), (w + .1, .05, d + .1), ohne=()); y = h + .05
        for i, (f, c) in enumerate(((.98, TU4), (.82, T), (.58, TU4), (.4, T), (.17, TU4))): bx(k, c, (0, y + .022 * i, 0), (w * f + .06 * (i == 0), .024, d * f + .06 * (i == 0)))
        [bx(k, TU2, (x * w * .43, y + .022, z * d * .43), (.1, .035, .1)) for x in (1, -1) for z in (1, -1)]
    # Zugang: Rampe hinauf zur Felskante, dann Stufen hinab in den Graben
    n = 5; [bx(k, (TU4, tint(TU4, .92))[i % 2], (0, 0, 2.12 - .2 * i), (g * 2, .1 + .06 * i, .2)) for i in range(3)]; [bx(k, (TU4, tint(TU4, .92))[i % 2], (0, 0, 1.52 - .13 * i), (g * 2, .2 - .05 * i, .13)) for i in range(4)]
    [k.rock(mix(TU, TU4, k.R()), p, s, 10) for p, s in (((-.72, 0, 2.05), (.2, .3, .16)), ((.74, 0, 2.02), (.18, .26, .17)), ((-2.0, 0, .3), (.18, .3, .2)), ((2.0, 0, -.6), (.17, .28, .2)))]; [kandelaber(k, (x, H - .05, z), .55) for x, z in ((-1.75, -1.05), (1.76, .55))]; [kaffee(k, (x, H - .04, z), .8) for x, z in ((1.72, -.35), (1.7, -.75), (-1.72, .4), (-1.7, .0))]
    [fahne(k, (e * 1.5, H - .05, 1.85), 1.05) for e in (1, -1)]; [schirm(k, (e * 1.72, H - .05, e * -.75 if e < 0 else 1.1), .85, .3) for e in (1,)]; ae(k, (-1.0, H, 1.68), 0, WE, 1., None, 1); rschild(k, (1.05, H - .02, 1.75), .15, 0, -.25); ae(k, (.0, .15, 1.36), 0, WE, 1.); ae(k, (-1.14, Y, .5), 0, WE, .95); k.mark('spots', (0, 0, 2.1), PI)
def bogP_(x, y, w, h): return [(x + a, y + b) for a, b in bogP(w, h, 5)]
# ====================================================================== Höfe (3 × 3)
def puppe(k, p, ry=0):
    with k.at(p, ry): k.rod(HO2, (0, 0, 0), (0, .42, 0), .035, 5); lat(k, [(.08, .3), (.13, .42), (.1, .56), (.05, .6)], [ST, ST2, ST], 7); k.ball(ST, (0, .68, 0), .07, 0); rschild(k, (-.02, .33, .13), .12, 0, 0)
def shotel_(k, p, s=1., ry=0, rx=0):
    """Sichelschwert, flach in x/y, Griff unten"""
    with k.at(p, ry, s, rx): P = [(math.cos(a) * .16, math.sin(a) * .2) for a in [PI * (1.2 - 1.05 * i / 7) for i in range(8)]]; Q = [(math.cos(a) * (.125 + .034 * abs(i / 7 - .5) * 2), math.sin(a) * (.158 + .04 * abs(i / 7 - .5) * 2)) for i, a in enumerate([PI * (1.2 - 1.05 * i / 7) for i in range(8)])]; [[k.add([(*P[i], z), (*P[i + 1], z), (*Q[i + 1], z), (*Q[i], z)], [(0, 1, 2, 3) if (z > 0) ^ True else (3, 2, 1, 0)], 0xdfe5ea) for z in (.006, -.006)] for i in range(7)]; stange(k, HO2, (P[0][0] + .015, P[0][1] + .01, 0), (P[0][0] + .06, P[0][1] - .1, 0), .017, 5, anfang=True)
def gestell(k, p, ry=0, n=4, w=.9):
    """Waffengestell mit Sichelschwertern und Schilden"""
    with k.at(p, ry): [stange(k, HO2, (e * w / 2, 0, 0), (e * w / 2, .62, 0), .028, 5) for e in (1, -1)]; k.rod(HO, (-w / 2 - .05, .56, 0), (w / 2 + .05, .56, 0), .024, 5); [shotel_(k, (-w / 2 + w * (i + .5) / n, .42, .03), .85) for i in range(n)]; [rschild(k, (-w / 2 + w * (i + .5) / 3, 0, .12), .13, 0, -.2) for i in range(3)]
def n55_barracks_0(k):                                                  # Aufgebot: Rundhaus der Krieger, Schildreihe, Übungsplatz
    bod(k, 4.45, 4.45, GND); rund(k, (-.85, 0, -1.05), .92, .95, .95, .2, (1.6, -1.4, 2.6, -2.6), spitze=1.); rund(k, (1.25, 0, -1.4), .58, .7, .62, -.3, (1.5, PI), lagen=2, spitze=.8); sand(k, (0, 0, .85), 2.9, 1.5, WEG); gestell(k, (.95, 0, -.4), 0, 4, 1.); [puppe(k, (x, 0, .85), r) for x, r in ((-.75, .3), (.75, -.3))]; [ae(k, (x, 0, 1.4), PI) for x in (-.8, .7)]; [mauer(k, a, b, .34, .18) for a, b in (((-2.05, -.1), (-2.05, 1.7)), ((2.05, 1.7), (2.05, -.1)))]; akazie(k, (1.75, 0, .35), .85); [fahne(k, (e * 1.6, 0, 1.95), 1.6) for e in (1, -1)]; k.mark('spots', (0, 0, 1.6), PI)
def n55_barracks_1(k):                                                  # Haus der Leibwache: Aksumbau mit Ecktürmen, Schilde an der Wand
    bod(k, 4.45, 4.45, GND); aksum(k, (0, 0, -1.4), 2.6, 1.35, 1.2, lagen=3, hinten=3); [(aksum(k, (e * 1.6, 0, -1.35), .95, 1.95, 1.05, lagen=4, eck=.2, hinten=1, sockel=.23), fen(k, (e * 1.6, 1.25, -.89), .15, .24), fen(k, (e * 2.02, 1.2, -1.35), .14, .22, e * PI / 2), ei(k, (e * 1.6, 2.1, -1.35), .3, .42, T, 10)) for e in (1, -1)]; tuer(k, (0, .2, -.86), .42, .72); [rschild(k, (e * x, .55, -.845), .17, 0, 0) for e in (1, -1) for x in (.5, .9)]
    sand(k, (0, 0, .75), 2.6, 1.5, WEG); gestell(k, (-1.7, 0, .6), PI / 2, 4, 1.); stand_(k, (1.75, 0, .55), -PI / 2, .9, 'spear', 5, HO2); [ae(k, (x, 0, z), r) for x, z, r in ((-.55, .6, .5), (0, .9, 0), (.55, .6, -.5))]; [stele(k, (e * 1.1, 0, 1.75), 1.15, .2, stock=3) for e in (1, -1)]; [fahne(k, (e * 1.9, 0, 1.75), 1.8) for e in (1, -1)]; k.mark('spots', (0, 0, 1.75), PI)
def n55_range_0(k):                                                     # Schießplatz am Hang: Scheiben vor der Bruchsteinmauer, Schützenhütte
    bod(k, 4.45, 4.45, GND); [mauer(k, (x, -1.9), (x + 1.35, -1.9), .75, .26, dicht=.24) for x in (-2.05, -.65)]; [target(k, (x, 0, -1.45), 0, 1.) for x in (-1.5, -.7, .1)]; rund(k, (1.35, 0, -1.2), .62, .75, .7, -.5, (1.3, PI), spitze=.85, lagen=2, dicht=.25); [ae(k, (x, 0, .25), PI) for x in (-.7, .1)]; stand_(k, (1.7, 0, .35), -PI / 2, .9, 'bow', 3, HO2)
    [stange(k, HO, (-1.15 + x, 0, 1.05 + z), (-1.15 + x, .85, 1.05 + z), .03, 5) for x in (-.6, .6) for z in (-.38, .38)]; awn(k, (-1.15, 1.0, .62), 1.4, .95, .2, 6, T, KA); kaffeerunde(k, (-1.15, 0, 1.05), 0, .85, 1); kreihe(k, (1.15, 1.5), (1.75, 1.35), 2, .95); fahne(k, (.4, 0, 1.75), 1.5); k.mark('spots', (0, 0, 1.75), PI)
def n55_range_1(k):                                                     # Schützenhaus: Gondarturm, Laube unter Zinnen, Scheibenwand
    bod(k, 4.45, 4.45, GND); mauer(k, (-2.05, -1.9), (.7, -1.9), .95, .26, krone=True); [target(k, (x, 0, -1.5), 0, 1.05) for x in (-1.6, -.85, -.1)]; burg(k, (1.4, 0, -1.3), 1.15, 1.35, 1.1, fv=0, fh=2, fs=1, band=T); rturm(k, (.85, 0, -.8), .38, 1.75, fe=(0.,)); tuer(k, (1.55, 0, -.748), .3, .58, art=1); [fen(k, (1.55, .85, -.744), .15, .25, art=1)]
    [stange(k, HO2, (x, 0, z), (x, 1.05, z), .035, 5) for x in (-1.85, -.6, .65) for z in (.45, 1.25)]; bx(k, HO, (-.6, 1.05, .85), (2.65, .06, .95), ohne=()); bx(k, ST2, (-.6, 1.11, .85), (2.75, .07, 1.05)); bx(k, T, (-.6, 1.18, .85), (2.3, .03, .62)); tuch(k, (-.6, 1.05, 1.34), 2.6, .16, 0, T, KA, 9); bx(k, HO, (-.6, .34, .45), (2.5, .05, .1), ohne=()); [ae(k, (x, 0, .72), PI, WE, 1., None, q) for x, q in ((-1.5, 0), (-.8, 1), (.1, 0))]
    stand_(k, (1.75, 0, .45), -PI / 2, .8, 'bow', 4, HO2); kreihe(k, (1.25, 1.5), (1.85, 1.35), 2); [fahne(k, (e * 1.95, 0, 1.85), 1.6) for e in (1, -1)]; k.mark('spots', (0, 0, 1.8), PI)
def n55_stable_0(k):                                                    # Koppel mit Rundhaus, Pferde und Buckelrinder
    bod(k, 4.45, 4.45, GND); gras(k, (.4, 0, .6), 2.9, 2.2); rund(k, (-1.25, 0, -1.25), .74, .8, .8, .5, (1.9, PI), spitze=.9); [stange(k, HO, (x, 0, z), (x, .92, z), .035, 5) for x in (-.05, .95, 1.95) for z in (-1.85, -.95)]; k.add([(-.25, 1.12, -2.0), (2.1, 1.12, -2.0), (2.1, .88, -.75), (-.25, .88, -.75)], [(3, 2, 1, 0), (0, 1, 2, 3)], ST2); [k.rod((ST, ST3)[i % 2], (-.15 + i * .24, 1.13, -2.05), (-.15 + i * .24, .9, -.68), .07, 5, .8) for i in range(10)]; bx(k, T, (.92, 1.07, -1.4), (2.3, .03, .32), (.19, 0, 0))
    [pferd_(k, (x, 0, -1.35), r, c) for x, r, c in ((.42, .1, 0x5a3426), (1.45, -.1, 0xb9a48c))]; [mauer(k, a, b, .34, .18) for a, b in (((-2.05, -.3), (-2.05, 1.9)), ((2.05, 1.9), (2.05, -.5)), ((-2.0, 1.98), (-.6, 1.98)), ((.6, 1.98), (2.0, 1.98)))]; pferd_(k, (.9, 0, .7), -.7, 0x7a4630); rind(k, (-1.1, 0, .75), .7); rind(k, (-.35, 0, .35), -.4, 0xd9c4a8, .72); trough(k, (.45, 0, 1.35), .1, .9, HO2); ae(k, (1.35, 0, 1.2), -.8, WE, 1., None, 1); hayb(k, (-1.65, 0, 1.45), .2); [fahne(k, (e * 1.8, 0, 1.62), 1.6) for e in (1, -1)]; k.mark('spots', (0, 0, 2.0), PI)
def n55_stable_1(k):                                                    # Marstall: Steinflügel mit Bogenboxen unter Zinnen, Eikuppel über dem Tor
    bod(k, 4.45, 4.45, GND)
    for e in (1, -1): burg(k, (e * 1.3, 0, -1.5), 1.45, 1.05, .95, fv=0, fh=2, fs=1); [(pol(k, TU2, [(e * 1.3 + x + a, y) for a, y in bogP(.52, .78)], -1.016), pol(k, DUNK, [(e * 1.3 + x + a, y) for a, y in bogP(.4, .7)], -1.01), bx(k, HO, (e * 1.3 + x, 0, -.99), (.4, .32, .04)), roskopf_(k, (e * 1.3 + x, .5, -.96), c)) for x, c in ((-.33, 0x5a3426), (.33, 0xb08a68))]
    tor(k, (0, 0, -1.4), 1.15, 1.5, 1.05, .66, 1.0, tief=True); ei(k, (0, 1.56, -1.4), .42, .6, T); gras(k, (0, 0, .7), 3.4, 1.9); pferd_(k, (-1.0, 0, .55), .6, 0x7a4630, 1.05); pferd_(k, (1.05, 0, .75), -.8, 0xe2d6c4, 1.05); trough(k, (0, 0, .15), 0, .9, GS2); ae(k, (-.35, 0, .85), -.8, WE, 1., None, 1); [mauer(k, a, b, .36, .18) for a, b in (((-2.05, -.85), (-2.05, 1.7)), ((2.05, 1.7), (2.05, -.85)), ((-1.95, 1.9), (-.65, 1.9)), ((.65, 1.9), (1.95, 1.9)))]; hayb(k, (1.7, 0, -.4), .2); hayb(k, (-1.7, 0, -.4), -.1); akazie(k, (1.6, 0, 1.35), .75); [fahne(k, (e * .72, 0, 1.6), 1.7) for e in (1, -1)]; k.mark('spots', (0, 0, 1.95), PI)
def roskopf_(k, p, c): x, y, z = p; k.rod(c, (x, y - .08, z - .12), (x, y + .14, z), .07, 6, .75); k.rod(c, (x, y + .15, z - .02), (x, y + .04, z + .17), .05, 6, .7); [k.cone(c, (x + e * .03, y + .17, z - .02), .017, .06, 4) for e in (1, -1)]; bx(k, ROT, (x, y + .06, z + .09), (.1, .025, .06), (.5, 0, 0))
def stand55(k, p, art=0, ry=0):
    """Marktstand unter gestreiftem Tuch: Kaffee, Gewürze, Körbe, Stoffe"""
    with k.at(p, ry):
        [stange(k, HO, (x * .46, 0, z), (x * .46, .98 - (.12 if z > 0 else 0), z), .024, 5) for x in (1, -1) for z in (-.32, .34)]; awn(k, (0, 1.0, -.37), 1.05, .8, .2, 5, T, KA); bx(k, HO, (0, .26, .14), (.9, .045, .36), ohne=()); [bx(k, HO2, (x, 0, .14), (.05, .26, .3)) for x in (-.38, .38)]
        if art == 0: [(lat(k, [(.1, .305), (.115, .35)], ST2, 7, (x, 0, .14), cap=c), k.cone(c, (x, .35, .14), .09, .08, 7)) for x, c in ((-.3, 0x5a3222), (-.05, BEE), (.2, 0x7d5a34))]; kanne(k, (.37, .3, .15), .8)
        elif art == 1: [(lat(k, [(.08, .305), (.09, .335)], ST2, 7, (x, 0, z), cap=c), k.cone(c, (x, .335, z), .075, .13, 7)) for x, z, c in ((-.33, .14, 0xd9702a), (-.11, .14, GE), (.11, .14, ROT), (.33, .14, 0x7f8a3e))]
        elif art == 2: [mesob(k, (x, .3, .14), .75, c) for x, c in ((-.29, T), (0, GRU), (.29, T))]
        else: [(bx(k, WE, (x, .305, .14), (.2, .11, .26)), bx(k, c, (x, .35, .14), (.205, .035, .265))) for x, c in ((-.3, T), (-.05, GRU), (.2, T))]
        ae(k, (.05, 0, -.14), 0, WE, .95, None, (2, 1, 2, 0)[art])
def n55_market_0(k):                                                    # Wochenmarkt: Stände, Töpfe, Zierbananen, Maultiere
    bod(k, 4.45, 4.45, GND); rund(k, (0, 0, -1.4), .72, .8, .78, 0, (1.5, -1.5, PI), spitze=.95); [stand55(k, (e * 1.5, 0, -1.0), a, -e * .15) for e, a in ((-1, 0), (1, 1))]; stand55(k, (-1.55, 0, .7), 2, PI / 2); pferd_(k, (1.4, 0, .5), -.6, 0x7a6a5c, .85); ladung(k, (.75, 0, .5), 4); [krug(k, (-.55 + i * .2, 0, .3 + .1 * (i % 2)), 1.05) for i in range(4)]; mesob(k, (.2, .05, 1.0), 1.2); mesob(k, (.5, .05, 1.2), 1., GRU); [ae(k, (x, 0, z), r, WE, 1., None, q) for x, z, r, q in ((-.6, .85, 2., 2), (.35, -.45, PI, 1), (1.2, 1.3, .5, 0))]; enset(k, (-1.9, 0, 1.75), .85); feldkorb(k, (1.75, 0, 1.2), 1.2); [fahne(k, (e * .9, 0, 1.85), 1.6) for e in (1, -1)]; k.mark('spots', (0, 0, 1.75), PI)
def n55_market_1(k):                                                    # Kaffeemarkt: Aksumhalle mit Säulenlaube, Röstfeuer, Stände, Trockenmatten voller Kirschen
    bod(k, 4.45, 4.45, GND); aksum(k, (0, 0, -1.6), 3.6, 1.5, .95, lagen=3, hinten=4); tuer(k, (0, .2, -1.185), .4, .72); [fen(k, (x, .85, -1.18), .15, .26) for x in (-1.25, -.65, .65, 1.25)]
    [(stange(k, HO, (x, 0, -.6), (x, .98, -.6), .045, 6), bx(k, HO2, (x, .92, -.6), (.2, .06, .12), ohne=())) for x in (-1.65, -.85, .85, 1.65)]; bx(k, HO2, (0, .98, -.6), (3.6, .07, .09), ohne=()); awn(k, (0, 1.28, -1.1), 3.7, .72, .24, 13, T, KA)
    [(bx(k, HO, (x, .05, .35), (.95, .05, .55), ohne=()), bx(k, c, (x, .1, .35), (.85, .025, .46))) for x, c in ((-.62, BEE), (.62, 0x7d5236))]; [stand55(k, (x, 0, z), a, r) for x, z, a, r in ((-1.6, 1.35, 0, .55), (1.6, 1.35, 3, -.55))]; ladung(k, (1.55, 0, -.1), 4); ladung(k, (-1.75, 0, -.1), 4); lat(k, [(.14, .1), (.24, .17), (.25, .19)], TON, 9, (0, 0, 1.05), cap=0x4a2a1c); [bx(k, GS2, (math.cos(a) * .16, 0, 1.05 + math.sin(a) * .16), (.09, .13, .09), (0, a, 0)) for a in (.5, 2.6, 4.7)]; k.ball(EMBER, (0, .05, 1.05), (.1, .05, .1), 0, m='g'); k.mark('smoke', (0, .4, 1.05))
    [ae(k, (x, 0, z), r, WE, 1., None, q) for x, z, r, q in ((.35, 1.2, -1.6, 2), (-.6, .85, PI, 1), (1.05, .8, 2.6, 0))]; kanne(k, (-.3, .045, 1.15), 1.1); [fahne(k, (e * 2.05, 0, .55), 1.8) for e in (1, -1)]; k.mark('spots', (0, 0, 1.75), PI)
def n55_temple_0(k):                                                    # Haus der Heilerin: Rundhaus mit Umgang, Kräuterbeete, Kessel
    bod(k, 4.45, 4.45, GND); rund(k, (0, 0, -1.0), .92, .95, 1.0, 0, (1.3, -1.3, 2.5, -2.5), putz=True, spitze=1.1, over=.42, pfosten=True, tw=.34); heil(k, (0, .8, .0), .15); [beetk(k, (e * 1.35, 0, z), 1.0, .5) for e in (1, -1) for z in (.55, 1.35)]; kessel(k, (.45, 0, .5), 1.1); rund(k, (-1.6, 0, -1.45), .42, .55, .5, .7, (), lagen=2, spitze=.6, over=.18); enset(k, (1.7, 0, -1.3), 1.); enset(k, (1.35, 0, -1.8), .8); ae(k, (.8, 0, .85), -1.0, WE, 1., None, 2); ae(k, (-.4, 0, .75), .4, WE, 1., None, 1); [krug(k, (-1.0 + x, 0, -.35), .9) for x in (0, .18)]; [fahne(k, (e * 1.95, 0, 1.9), 1.5) for e in (1, -1)]; k.mark('spots', (0, 0, 1.85), PI)
def n55_temple_1(k):                                                    # Großes Heilerhaus: Rundbau mit Säulenumgang und doppeltem Kegel, zwei Krankenhäuser
    bod(k, 4.45, 4.45, GND); lat(k, [(1.62, 0), (1.6, .1), (1.48, .1), (1.46, .19)], [GS2, GS4, GS2], 18, (0, 0, -.75), cap=GS4)
    with k.at((0, .19, -.75)): rund(k, (0, 0, 0), .98, 1.0, .72, 0, (1.35, -1.35, 2.25, -2.25, PI), putz=True, spitze=0, over=.42, lagen=2, n=16, pfosten=True, tw=.36, th=.66); lat(k, [(.56, 1.36), (.54, 1.72)], KA, 12, cap=False); [fen(k, (math.sin(a) * .545, 1.5, math.cos(a) * .545), .1, .14, a) for a in (0, 1.05, -1.05, 2.1, -2.1, PI)]; kegel(k, (0, 1.68, 0), .78, .66, 14, 2, T, 1.2)
    stu(k, (0, 0, .74), .7, 2, .16, .095, GS4); heil(k, (0, 1.02, .35), .16); [rund(k, (e * 1.72, 0, .55), .44, .58, .52, -e * .9, (), lagen=2, spitze=.65, over=.18) for e in (1, -1)]; [beetk(k, (e * .95, 0, 1.5), .95, .5) for e in (1, -1)]; wasser(k, (0, 0, 1.35), .42, .5, rand=GS4); [stele(k, (e * 2.0, 0, -1.7), 1.3, .22, stock=3) for e in (1, -1)]; ae(k, (.6, 0, 1.0), -.6, WE, 1., None, 2); ae(k, (-.55, 0, 1.05), .4, WE, 1., None, 1); [fahne(k, (e * 1.7, 0, 1.95), 1.7) for e in (1, -1)]; k.mark('spots', (0, 0, 1.9), PI)
def n55_siege_0(k):                                                     # Werkhof: Holzhalle vor Bruchstein, Schleuder in Arbeit, Kanonenrohr aus Bronze
    bod(k, 4.45, 4.45, GND); mauer(k, (-1.95, -1.98), (1.95, -1.98), 1.05, .28); [rturm(k, (e * 1.88, 0, -1.65), .36, 1.35, fe=(0.,), n=10) for e in (1, -1)]; [stange(k, HO2, (x, 0, -.75), (x, .95, -.75), .045, 5) for x in (-1.35, 0, 1.35)]; k.add([(-1.5, 1.22, -1.9), (1.5, 1.22, -1.9), (1.5, .98, -.6), (-1.5, .98, -.6)], [(3, 2, 1, 0), (0, 1, 2, 3)], HO); [k.rod((ST, ST3)[i % 2], (-1.4 + i * .255, 1.24, -1.92), (-1.4 + i * .255, 1.0, -.52), .08, 5, .85) for i in range(12)]; tuch(k, (0, 1.0, -.55), 2.8, .16, 0, T, KA, 9)
    onager(k, (-.65, 0, .7), .3, .92); brt(k, (-.8, 0, -1.4), 4, .5, 1.0, 0, CUT, HO); [rad(k, (x, .26, -1.4), .26, PI / 2 + .1, .2, HOD) for x in (.45, .95)]
    with k.at((1.25, 0, .55), -.4): [bx(k, HO2, (0, 0, z), (.5, .16, .12)) for z in (-.3, .3)]; lat(k, [(.15, 0), (.12, .06), (.11, .5), (.085, .88), (.115, .92), (.115, .98)], [BRONZE, BRONZE, BRONZE, GOLD, BRONZE], 9, (0, .27, -.48), rx=PI / 2, cap=DUNK)
    [k.rock(GS, (x, 0, z), .14, 9) for x, z in ((.35, .1), (.55, .2), (.42, .38))]; ae(k, (.35, 0, 1.1), -.5, WE); ae(k, (1.75, 0, .95), -1.2, WE, 1., None, 1); ae(k, (-1.55, 0, .9), 1.2, WE); [bx(k, (HO, CUT)[i], (1.68, .2 * i, -.35 + .03 * i), (.44 - .1 * i, .2, .34 - .06 * i)) for i in range(2)]; bx(k, T, (1.68, .4, -.32), (.38, .03, .32), ohne=()); bx(k, T, (1.68, .22, -.165), (.3, .19, .02), ohne=()); [fahne(k, (e * 1.95, 0, 1.8), 1.6) for e in (1, -1)]; k.mark('spots', (.3, 0, 1.6), PI)
# ====================================================================== kleine Bauten
def n55_tower_0(k):                                                     # Wachturm: runder Bruchsteinturm mit Strohkegel auf Pfosten
    bod(k, 2.85, 2.85, GND); lat(k, [(.74, 0), (.7, .12), (.66, .13), (.54, 1.8)], [GS3, GS2, GS], 12, (0, 0, -.15), -PI / 12, KA2)
    for i in range(12):
        with k.at((0, 0, -.15), i * TAU / 12), k.at((0, 0, .6695 * math.cos(PI / 12) + .002), 0, 1, -math.atan2(.12, 1.67)): bruch(k, .27, 1.72, GS, .16, .007, .45, .16, .16)
    tuer(k, (0, 0, .49), .28, .52); [fen(k, (math.sin(a) * .57, 1.05, -.15 + math.cos(a) * .57), .1, .16, a) for a in (0, PI / 2, -PI / 2, PI)]; bx(k, HO, (0, 1.8, -.15), (1.24, .06, 1.24), ohne=()); [bx(k, T, (0, 1.88, -.15 + e * .6), (1.2, .22, .03)) for e in (1, -1)]; [bx(k, T, (e * .6, 1.88, -.15), (.03, .22, 1.17)) for e in (1, -1)]; [stange(k, HO2, (x * .57, 1.8, -.15 + z * .57), (x * .57, 2.5, -.15 + z * .57), .03, 5) for x in (1, -1) for z in (1, -1)]; kegel(k, (0, 2.45, -.15), .92, .62, 14, 2, T, .9)
    ae(k, (.12, 1.87, .1), .2, WE, 1., None, 1); mauer(k, (-1.25, .85), (-.6, 1.2), .26, .16); rschild(k, (.8, .02, .72), .17, .3, -.2); kaffee(k, (-1.0, 0, .3), .9); [krug(k, (x, 0, z), .9) for x, z in ((1.0, .1), (1.12, .28))]; fahne(k, (1.15, 0, .95), 1.4); k.mark('spots', (0, 0, 1.2), PI)
def n55_tower_1(k):                                                     # Turm von Gondar mit Eikuppel
    bod(k, 2.85, 2.85, GND); rturm(k, (0, 0, -.15), .82, 2.55, fe=(0., PI / 2, -PI / 2, PI), n=14); lat(k, [(.755, 1.62), (.755, 1.8)], T, 14, (0, 0, -.15), -PI / 14, True); tuer(k, (0, 0, .675), .32, .56, art=1); [fahne(k, (e * 1.12, 0, 1.0), 1.5) for e in (1, -1)]; ae(k, (-.62, 0, 1.0), .2, WE, 1., None, 1); rschild(k, (.6, .02, .95), .17, .1, -.2); kreihe(k, (-1.15, -.75), (-1.15, .05), 2, .9); enset(k, (1.1, 0, -.75), .8); k.mark('spots', (0, 0, 1.25), PI)
def n55_arms_0(k):                                                      # Schmiede: offener Rundbau, Esse, Sichelschwerter und Schilde
    bod(k, 2.85, 2.85, GND); [stange(k, HO, (-.3 + math.sin(a) * .82, 0, -.45 + math.cos(a) * .82), (-.3 + math.sin(a) * .82, .88, -.45 + math.cos(a) * .82), .038, 5) for a in [(i + .5) * TAU / 8 for i in range(8)]]
    n = 14
    for i in range(4, 11):
        with k.at((-.3, 0, -.45), i * TAU / n), k.at((0, 0, .74)): w = 2 * .76 * math.sin(PI / n); bx(k, GS, (0, 0, -.06), (w + .03, .56 + .012 * (i % 2), .14)); bruch(k, w, .54, GS, .05, .017, .6, .17, .14)
    kegel(k, (-.3, .84, -.45), 1.08, .85, 16, 3, T, .95); stumpf(k, GS2, (-.35, 0, -.75), .55, .5, .42, .36, .42); k.ball(EMBER, (-.35, .43, -.75), (.17, .07, .14), 0, .1, m='g'); k.mark('fire', (-.35, .5, -.75)); k.mark('smoke', (-.3, 1.9, -.45))
    bx(k, BARK, (-.1, 0, -.1), (.22, .24, .22)); bx(k, IRON, (-.1, .24, -.1), (.34, .08, .14)); k.cone(IRON, (.07, .28, -.1), .045, .14, 5, (0, 0, -PI / 2)); ae(k, (-.4, 0, -.15), 1.4, HO2, 1.); gestell(k, (.65, 0, .7), -.25, 3, .8); bx(k, HO, (-.85, .28, .78), (.62, .045, .28), ohne=()); [bx(k, HO2, (-.85 + x, 0, .78), (.05, .28, .22)) for x in (-.26, .26)]; [rschild(k, (-1.0 + i * .28, .33, .8), .1, 0, -.35) for i in range(2)]; lat(k, [(.14, 0), (.16, .22)], HO2, 8, (.95, 0, -.3), cap=0x3f7f9a); stp(k, (.98, 0, -.95), 2, 3, .55, .07, .2, HO2, HO); fahne(k, (1.2, 0, .3), 1.4); k.mark('spots', (0, 0, 1.2), PI)
def n55_know_0(k):                                                      # Haus der Gelehrten: Stele, Rundhaus der Schreiber, Lesepult, Schriftrollen
    bod(k, 2.85, 2.85, GND); aksum(k, (-.35, 0, -.7), 1.5, 1.05, .95, lagen=3, eck=.18, sockel=.16, hinten=2); tuer(k, (-.35, .16, -.29), .3, .56); [fen(k, (-.35 + e * .45, .55, -.288), .12, .2) for e in (1, -1)]; ei(k, (-.35, 1.2, -.7), .36, .5, T, 10); stele(k, (.95, 0, -.55), 2.35, .36, stock=5); stele(k, (1.12, 0, .3), 1.0, .19, stock=3)
    bx(k, HO, (-.6, .3, .6), (.55, .045, .32), (.25, 0, 0)); bx(k, HO2, (-.6, 0, .58), (.07, .3, .07)); bx(k, WE, (-.6, .345, .6), (.42, .02, .24), (.25, 0, 0)); [bx(k, c, (-.6 + x, .367, .6), (.1, .008, .16), (.25, 0, 0)) for x, c in ((-.12, T), (.1, ROT))]; lat(k, [(.12, 0), (.14, .16)], ST2, 7, (-.05, 0, .35), cap=DUNK); [k.rod(WE, (-.05 + u, .08, .35 + v), (-.05 + u * 1.5, .36, .35 + v * 1.4), .026, 5) for u, v in ((.05, 0), (-.05, .03), (0, -.05))]; ae(k, (-.6, 0, .95), PI, WE, 1., None, 1); [ae(k, (x, .04, z), r, WE, .9, None, 0, True) for x, z, r in ((.3, .75, -1.3), (.5, 1.05, -1.8))]; kaffee(k, (-1.15, 0, .35), .9); fahne(k, (-1.18, 0, 1.0), 1.4); k.mark('spots', (0, 0, 1.2), PI)
def n55_castle_0(k):                                                    # Kaiserburg: Mauergeviert mit vier Eikuppeltürmen, Torbau, hoher Palas
    bod(k, 6.0, 6.0, GND, 24); W = 2.38
    for a, b in (((W, -W), (-W, -W)), ((-W, -W), (-W, W)), ((W, W), (W, -W)), ((-W, W), (-.75, W)), ((.75, W), (W, W))): mauer(k, a, b, 1.05, .3, krone=True, dicht=.3)
    [rturm(k, (x * W, 0, z * W), .56, 2.0 if z < 0 else 1.75, fe=(0. if z > 0 else PI, x * PI / 2)) for x in (1, -1) for z in (1, -1)]; tor(k, (0, 0, W), 1.25, 1.55, .5, .8, 1.12); [rturm(k, (e * .85, 0, W), .38, 1.75, fe=(0.,), n=10) for e in (1, -1)]
    burg(k, (0, 0, -1.0), 2.15, 2.0, 1.55, fv=0, fh=3, fs=2, reihen=(.25, .65), band=T); [fen(k, (x, y, -.216), .17, .3, art=1) for x, y in ((-.68, .5), (.68, .5), (-.68, 1.3), (.68, 1.3))]; [rturm(k, (e * 1.1, 0, -.28), .4, 2.35, fe=(0., e * PI / 2)) for e in (1, -1)]; tuer(k, (0, 0, -.222), .46, .8, art=1); altan(k, (0, 1.2, -.225), .85); fen(k, (0, 1.27, -.216), .24, .42, art=1); burg(k, (0, 2.06, -1.1), 1.0, .72, .85, fv=2, fh=2, fs=1, reihen=(.35,), fw=.13, fh_=.22); ei(k, (0, 2.84, -1.1), .36, .52, T)
    sand(k, (0, 0, 1.15), 1.9, 1.5, WEG); rund(k, (-1.55, 0, .95), .46, .62, .55, .6, (), lagen=2, spitze=.7, over=.18); gestell(k, (1.75, 0, 1.15), -PI / 2, 4, 1.); pferd_(k, (1.2, 0, .55), -.6, 0x5a3426, .9); kreihe(k, (-1.9, .15), (-1.9, -1.4), 4, .85); [ae(k, (e * .5, 0, 1.75), 0, WE, 1., None, 1) for e in (1, -1)]; schirm(k, (-.6, 0, .5), 1.4, .38); [fahne(k, (e * 1.25, 0, 2.75), 1.7) for e in (1, -1)]; k.mark('spots', (0, 0, 2.8), PI)
def n55_store_0(k):                                                     # Vorratshof: Speicher auf Steinfüßen, Kaffeesäcke, Krüge
    bod(k, 4.4, 2.9, GND)
    for x, s in ((-1.35, 1.), (-.2, .9)):
        with k.at((x, 0, -.65), 0, s): [bx(k, GS2, (a * .28, 0, b * .28), (.16, .24, .16)) for a in (1, -1) for b in (1, -1)]; lat(k, [(.44, .22), (.52, .5), (.44, .92)], [HO, ST2], 12, cap=HO2); lat(k, [(.485, .36), (.515, .47)], T, 12, cap=False); lat(k, [(.001, .225), (.44, .225)], HO2, 12, cap=False); kegel(k, (0, .88, 0), .7, .6, 14, 2, T, .85); pol(k, HOD, [(-.1, .5), (.1, .5), (.1, .76), (-.1, .76)], .53)
    aksum(k, (1.25, 0, -.65), 1.35, .95, .95, lagen=2, eck=.2, sockel=.14, hinten=2); tuer(k, (1.25, .14, -.24), .34, .56); [krug(k, (x, 0, z), 1.35) for x, z in ((-1.9, .3), (-1.62, .4), (-1.85, .62))]; ladung(k, (-.95, 0, .45), 4); ladung(k, (-.35, 0, .5), 3); [feldkorb(k, (x, 0, z), 1.3) for x, z in ((.3, .3), (.55, .45))]; mesob(k, (.05, .05, .95), 1.2); karre(k, (1.25, 0, .75), .2, (BEE, 0x7d5236), HO2); ae(k, (-.65, 0, .95), PI, WE, 1., None, 1); fahne(k, (2.0, 0, 1.05), 1.6); k.mark('spots', (0, 0, 1.15), PI)
def n55_wood_0(k):                                                      # Holzplatz: Wacholderstämme, Sägebock, Schirmakazie
    bod(k, 4.4, 2.9, GND); [stange(k, HO2, (x, 0, z), (x, 1.0 - (.14 if z > -.5 else 0), z), .035, 5) for x in (-1.95, -.35) for z in (-1.15, -.3)]; k.add([(-2.05, 1.06, -1.25), (-.25, 1.06, -1.25), (-.25, .86, -.15), (-2.05, .86, -.15)], [(3, 2, 1, 0), (0, 1, 2, 3)], ST2); [k.rod((ST, ST3)[i % 2], (-1.95 + i * .228, 1.07, -1.3), (-1.95 + i * .228, .88, -.08), .07, 5, .85) for i in range(8)]; bx(k, T, (-1.15, 1.035, -.8), (1.75, .03, .3), (.18, 0, 0)); brt(k, (-1.15, 0, -.75), 5, .5, 1.1, 0, 0xc98a5a, HO); stp(k, (1.0, 0, -.8), 3, 4, 1.5, .115, 0, 0x7a4a34, 0xc07a50)
    with k.at((-.35, 0, .65)): [k.beam(HO2, (x + s * .14, 0, 0), (x - s * .12, .48, 0), .05, .05, 0) for x in (-.3, .3) for s in (1, -1)]; lg(k, (0, .32, 0), 1.0, .085, 0, HO)
    akazie(k, (1.8, 0, .65), .95); kandelaber(k, (-1.85, 0, .75), .8); axe(k, (.55, .1, .75), .4, .3, .55); ae(k, (-.35, 0, .3), 0, WE); ae(k, (.6, 0, .35), .6, WE, 1., None, 1); rind(k, (-1.15, 0, .7), .5, 0x6a3f2c, .8); fahne(k, (1.05, 0, 1.15), 1.5); k.mark('spots', (.2, 0, 1.0), PI)
def n55_stone_0(k):                                                     # Steinbruch: Tuffwand in gehauenen Stufen, halbfertige Stele auf Rollen
    bod(k, 4.4, 2.9, GND); [bx(k, (TU4, TU, TU4, TU, TU2)[i], p, d) for i, (p, d) in enumerate((((-1.72, 1.15, -1.08), (.55, .3, .42)), ((-.78, .82, -1.16), (.5, .2, .32)), ((-1.15, 0, -.68), (.5, .28, .3)), ((.62, 0, -1.02), (.5, .34, .4)), ((-2.0, 0, -.2), (.3, .3, .32))))]; [gras(k, (x, y, z), w, d) for x, y, z, w, d in ()]; [bx(k, HO, (x, .2 + .2 * i, -.68), (.05, .07, .02)) for x in (-1.9, -1.3) for i in range(3)]; [bx(k, (TU, TU2, TU4)[i % 3], (x, 0, z), (w, h, d)) for i, (x, z, w, h, d) in enumerate(((-1.55, -1.0, 1.0, 1.15, .62), (-.6, -1.08, .95, .82, .5), (.25, -1.1, .8, .5, .45), (-1.75, -.55, .63, .5, .35)))]; [pol(k, TU3, [(x - .3, y), (x + .3, y), (x + .3, y + .018), (x - .3, y + .018)], z) for x, y, z in ((-1.35, .75, -.685), (-1.35, .95, -.685), (-.6, .35, -.825), (-.6, .58, -.825))]; [k.rock(mix(TU2, GS, k.R(.1, .5)), (x, 0, z), s, 11) for x, z, s in ((-2.0, -.95, (.25, .9, .3)), (.8, -1.15, (.3, .3, .22)), (-.1, -.55, (.16, .13, .15)))]
    with k.at((.95, .16, .05), -.15): bx(k, TU, (0, 0, 0), (1.75, .2, .32), ohne=()); lat(k, [(.158, .004), (.158, .194)], TU, 10, (.88, 0, 0)); [bx(k, TU3, (-.6 + i * .4, .2, 0), (.18, .006, .16)) for i in range(4)]; [bx(k, T, (-.4 + i * .8, -.01, 0), (.12, .225, .34), ohne=()) for i in range(2)]
    [k.rod(HO, (x, .08, -.45), (x + .06, .08, .5), .075, 7) for x in (.35, .85, 1.4)]; ladder(k, (-.6, 0, -.6), (-.6, .85, -.88)); [bx(k, TU4, (x, y, z), (.32, .2, .24), (0, r, 0)) for x, y, z, r in ((-.95, 0, .55, .1), (-.55, 0, .6, -.1), (-.75, .2, .57, .2))]; ae(k, (-1.0, 0, -.1), PI, HO2, 1.); ae(k, (1.7, 0, .75), -2.6, WE); ae(k, (.35, 0, .8), 2.8, WE, 1., None, 1); karre(k, (-1.6, 0, .75), .3, (TU, TU4), HO2); fahne(k, (2.0, 0, 1.1), 1.6); k.mark('spots', (-.1, 0, 1.15), PI)
def tankwa(k, p, ry=0, s=1.):
    """Papyrusboot vom Tanasee: Bündel mit aufgebogenem Bug"""
    with k.at(p, ry, s): [schlauch(k, (ST, ST2)[i % 2], [(x * .5, .1, -.75), (x, .08, -.4), (x, .08, .3), (x * .7, .2, .7), (x * .2, .55, 1.0)], [.03, .075, .075, .06, .02], 5, anfang=True) for i, x in enumerate((-.21, -.07, .07, .21))]; [bx(k, HO2, (0, .13, z), (.5, .025, .03), ohne=()) for z in (-.35, .0, .32)]; bx(k, T, (0, .16, -.45), (.34, .1, .3))
def n55_harbor_0(k):                                                    # Hafen von Adulis: Zollhaus im Stil von Aksum, Feuerturm mit Eikuppel, Schilfboote, Elfenbeinfreie Fracht: Kaffee und Krüge
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, GND)
    see(k); bx(k, GS3, (0, -.45, -.25), (4.35, .65, 1.05)); pfl(k, (0, 0, -.25), 4.25, 1.0, KA2, 0xc6a78c, .36, .205); [steg(k, x, .7, .25, 2.7, (HO, HO2), HOD) for x in (-1.45, .45)]; stu(k, (1.45, -.45, .27), .5, 5, .1, .13, KA2)
    aksum(k, (-.95, 0, -1.9), 2.1, 1.2, .95, lagen=3, hinten=3); tuer(k, (-.95, .2, -1.49), .36, .64); [fen(k, (-.95 + x, .65, -1.488), .15, .24) for x in (-.6, .6)]; rturm(k, (1.35, 0, -1.85), .55, 1.55, kup=False, fe=(0., PI / 2, PI)); [stange(k, TU2, (1.35 + math.cos(a) * .24, 1.64, -1.85 + math.sin(a) * .24), (1.35 + math.cos(a) * .24, 2.1, -1.85 + math.sin(a) * .24), .03, 5) for a in (.8, 2.4, 3.9, 5.5)]; k.ball(GLOW, (1.35, 1.86, -1.85), .13, 1, m='g'); lat(k, [(.33, 2.08), (.33, 2.13)], TU2, 10, (1.35, 0, -1.85), cap=True); ei(k, (1.35, 2.12, -1.85), .28, .4, T, 10); k.mark('fire', (1.35, 1.86, -1.85))
    tankwa(k, (-.5, -.1, 1.5), .05, 1.1); tankwa(k, (1.35, -.1, 1.95), -.05, 1.); ladung(k, (-.6, .2, -.4), 4); [krug(k, (x, .2, z), 1.25) for x, z in ((1.6, -.35), (1.8, -.2), (1.65, -.05))]; feldkorb(k, (.75, .2, -.4), 1.2); net(k, (-1.75, .2, -.5), .75, .55, 0, 0xc9b07a, T); [mast(k, (x, .2, .1), 1.6, .62, .42) for x in (-2.0, 2.0)]; ae(k, (.45, .22, .3), 0, WE, 1., None, 1); ae(k, (-1.1, .22, -.1), .5, WE); k.mark('spots', (-.4, .2, .1), PI)
# ====================================================================== Mauern und Tor
def n55_walls_c(k):                                                     # Pfosten: runder Bruchsteinturm mit Eikuppel
    k.ao = .6; k.aos = .5; n = 10; lat(k, [(.36, 0), (.35, .12), (.32, .13), (.28, 1.02), (.34, 1.05), (.34, 1.11)], [GS3, GS2, GS, TU2, TU4], n, (0, 0, 0), -PI / n, KA2)
    for i in range(n):
        with k.at((0, 0, 0), i * TAU / n), k.at((0, 0, .326 * math.cos(PI / n) + .002), 0, 1, -math.atan2(.04, .89)): bruch(k, .18, .98, GS, .16, .007, .45, .18, .15)
    ei(k, (0, 1.11, 0), .25, .36, T, n)
def n55_walls_a(k):                                                     # Mauerstück: Bruchstein, Tuffgesims, spitze Zinnen
    k.ao = .6; k.aos = .35; bx(k, GS3, (.375, 0, 0), (.75, .13, .46), ohne=(0, 4, 5)); bx(k, GS, (.375, .13, 0), (.75, .75, .36), ohne=(0, 1, 4, 5)); bx(k, TU2, (.375, .88, 0), (.75, .05, .42), ohne=(4, 5))
    for e in (0, PI):
        with k.at((.375, 0, 0), e), k.at((0, 0, .18)): bruch(k, .73, .87, GS, .15, .006, .5)
    [zinne(k, (.375 * (.5 + i), .93, 0), .18, .2, .24) for i in range(2)]
def n55_gates(k):                                                       # Stadttor: zwei runde Türme mit Eikuppeln, Tuffbogen
    bod(k, 4.4, 1.5, GND, 18); k.ao = .9; k.aos = .5
    for s in (1, -1):
        bx(k, GS3, (s * 1.95, 0, 0), (.6, .13, .46)); bx(k, GS, (s * 1.95, .13, 0), (.6, .75, .36)); bx(k, TU2, (s * 1.95, .88, 0), (.6, .05, .42), ohne=()); [zinne(k, (s * (1.8 + .3 * i), .93, 0), .18, .2, .24) for i in range(2)]; rturm(k, (s * 1.2, 0, 0), .52, 1.85, fe=(0., PI))
        for e in (0, PI):
            with k.at((s * 1.95, 0, 0), e), k.at((0, 0, .18)): bruch(k, .5, .85, GS, .15, .006, .5)
    tor(k, (0, 0, 0), 1.75, 1.62, .6, 1.42, 1.32); [fahne(k, (e * .62, 1.67, 0), .75) for e in ()]
    with k.part('door', (0, 0, 0)): [bx(k, mix(HO, HO2, k.R()), (-.595 + i * .17, .04, 0), (.155, .62 + .56 * math.sin((i + .5) / 8 * PI), .08), ohne=()) for i in range(8)]; [bx(k, BRONZE, (0, y, 0), (1.36, .06, .11), ohne=()) for y in (.22, .52)]; [k.ball(GOLD, (x, y, e * .06), .024, 0) for x in (-.42, -.14, .14, .42) for y in (.25, .55) for e in (1, -1)]; bx(k, T, (0, .7, 0), (1.1, .14, .1), ohne=())
# ====================================================================== Verzeichnis
_G = dict(globals())
ALL = {n: fertig(_G[n]) for n in _G if callable(_G[n]) and re.match(r'(hall_\d_55|fhome_55_\d(_[bc])?|uniq_55|n55_\w+)$', n)}
