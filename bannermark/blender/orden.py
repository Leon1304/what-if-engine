# Volk 33 Deutscher Orden (Ordensland an der Ostsee, 13.–15. Jahrhundert), frei nach der Geschichte: norddeutsch-baltische Backsteingotik aus dunkelrotem Ziegel mit schwarz glasierten Rauten,
# weiß verputzten Blendnischen, gestuften Pfeilergiebeln, steilen Ziegeldächern, Spitzbogen und Feldsteinsockeln; die frühen Häuser aus Bohlen und Feldstein mit Reetdach und Palisade.
# Kiefern, Findlinge, Bernstein, Heringsfässer, Kornspeicher, Ziegelstapel, Vogelstange. Zeichen: schlichtes schwarzes Balkenkreuz mit langem Fuß auf weißem Feld, wie im Hochmittelalter.
# Spielerfarbe in Fahnen, Wandbannern, Dachreihen, Türen und Fensterläden. Haupthallen, Wohnhäuser (je Stufe drei Varianten), Volksbau Ordensburg, alle Bauten, Mauern, Tor.
from polen import *
ZR, ZR2, ZR3, SG = 0x84362a, 0x62281f, 0x9f4c3a, 0x2a2024                # Backstein dunkelrot, Schatten, hell gebrannt, schwarz glasiert
KALK, KALK2, FST, FST2, FST3 = 0xf0eadb, 0xd8cfbc, 0x8d8f92, 0x6f7276, 0xa9a59c   # Putz der Blenden, Feldstein
LEIN = 0xd9cdb0
HB, HB2, HB3, HBD = 0x7a6650, 0x5c4a38, 0x967f62, 0x2f251c               # verwitterte Bohlen, graubraun
HEIDE, HOFP, SANDB, BERN = 0x7f8a58, 0x918b82, 0xb7a273, 0xf0a02c        # Heide, Hofpflaster, Sandboden, Bernstein
ZDG = (0x9a4a33, 0x823b2a, 0xb0603f, .3, .05, .015)                      # Mönch-Nonne-Dach, orangerot
REET = (0x8d7f62, 0x77694f, 0xa39474, .35, .09, .25)                     # graues Reet
TRAUF = lambda u, i: i == 1                                              # eine Reihe in Spielerfarbe
KANTE = lambda u, i: u < .08 or u > .92
def rings(w, d): return [(w, d, 0), (d, w, PI / 2), (w, d, PI), (d, w, -PI / 2)]      # Länge, Tiefe, Drehung: vorn, rechts, hinten, links
# ====================================================================== Grundformen
def sbog(w, h, m=3):
    """Umriss eines Spitzbogenfeldes, Höhe h samt Bogen"""
    b = min(.866 * w, h * .8); f = b / (.866 * w); s = h - b; R = [(-w / 2 + w * math.cos(i / m * PI / 3), s + w * math.sin(i / m * PI / 3) * f) for i in range(m + 1)]; return [(-w / 2, 0), (w / 2, 0)] + R + [(-x, y) for x, y in R[:-1][::-1]]
def spitz33(k, c, p, w, h, m=None, n=3):
    """Flaches Spitzbogenfeld, Blick +z; p = Mitte unten"""
    x, y, z = p; P = sbog(w, h, n); k.add([(x + a, y + b, z) for a, b in P], [tuple(range(len(P)))], c, m or mt(c), jit=.02)
def spitzp(k, c, p, w, h, t, n=3):
    """Spitzbogenplatte mit Dicke t"""
    x, y, z = p; P = sbog(w, h, n); m = len(P); k.add([(x + a, y + b, z + t) for a, b in P] + [(x + a, y + b, z) for a, b in P], [tuple(range(m))] + [((i + 1) % m, i, m + i, m + (i + 1) % m) for i in range(1, m)], c, mt(c), jit=.03)
def balkenkreuz(k, p, h=.3, ry=0, c=SG, w=None):
    """Schlichtes gerades Kreuz mit langem Fuß; p = Mitte unten"""
    x, y, z = p; b = h * .17; w = w or h * .68
    with k.at((x, y, z), ry): qd(k, c, (0, 0, 0), (b, h)); qd(k, c, (0, h * .56, .002), (w, b))
def schild33(k, p, s=.3, ry=0, rand=SG):
    """Wappenschild: weiß mit schwarzem Kreuz, Rand aus Eisen; p = Mitte"""
    with k.at(p, ry):
        O = lambda q, z: [(x * s * q, y * s * q, z) for x, y in ((-.5, .55), (-.5, -.05), (-.3, -.42), (0, -.66), (.3, -.42), (.5, -.05), (.5, .55))]; k.add(O(1.2, .03) + O(1.2, 0), [tuple(range(7))] + [((i + 1) % 7, i, 7 + i, 7 + (i + 1) % 7) for i in range(7)], rand, mt(rand), jit=.02); k.add(O(.98, .036), [tuple(range(7))], KREIDE, jit=0); qd(k, SG, (0, -.6 * s, .04), (.17 * s, 1.12 * s)); qd(k, SG, (0, .06 * s, .042), (.94 * s, .17 * s))
def raute33(k, x, y, r, z, c=SG, innen=ZR):
    """Raute aus schwarz glasierten Köpfen: r = halbe Breite, etwas höher als breit"""
    for q, f, e in ((c, 1., 0), (innen, .56, .003)): k.add([(x - r * f, y, z + e), (x, y - r * 1.25 * f, z + e), (x + r * f, y, z + e), (x, y + r * 1.25 * f, z + e)], [(0, 1, 2, 3)], q, jit=.02)
def muster33(k, w, y0, y1, z, n=None, innen=ZR):
    """Netz aus Rauten über die Wandbreite w zwischen y0 und y1"""
    n = n or max(1, round(w / .3)); r = w / n / 2; m = max(1, int((y1 - y0) / (r * 2.5))); q = (y1 - y0) / m
    for j in range(m): [raute33(k, -w / 2 + r * (2 * i + 1), y0 + q * (j + .5), min(r, q / 2.5) * .98, z, SG, innen) for i in range(n)]
def feldstein(k, w, h, d, n=None, c=FST):
    """Sockel aus Findlingen: Körper mit einzelnen runden Steinen vorn, hinten und seitlich"""
    bx(k, c, (0, 0, 0), (w, h, d))
    for L, D, r in rings(w, d):
        with k.at((0, 0, 0), r):
            m = n or max(2, round(L / .24)); a = L / m
            for i in range(m): x = -L / 2 + a * (i + .5); s = k.R(.36, .47) * a; y = h * k.R(.3, .62); u = min(h * .42, s); k.add([(x + math.cos(q) * s, y + math.sin(q) * u, D / 2 + .004) for q in [j / 6 * TAU + .3 for j in range(6)]] + [(x, y, D / 2 + .035)], [(j, (j + 1) % 6, 6) for j in range(6)], mix(FST2, FST3, k.R()), jit=.05)
def ziegel33(k, p, w, h, d, ry=0, sockel=.16, c=ZR, n=None, ohne=()):
    """Backsteinkörper auf Feldsteinsockel mit einzelnen dunklen und hellen Steinen"""
    with k.at(p, ry):
        sockel and feldstein(k, w + .07, sockel, d + .07); bx(k, c, (0, sockel, 0), (w, h - sockel, d), ohne=(0, *ohne)); R_ = rings(w, d)
        for i in range(n if n is not None else int((w + d) * h * 7)):
            L, D, r = R_[(0, 1, 0, 3, 2)[i % 5]]
            with k.at((0, 0, 0), r): qd(k, mix(c, k.pick((ZR2, SG, ZR3, ZR3)), k.R(.4, .85)), (k.R(-.45, .45) * (L - .13), k.R(sockel + .02, h - .08), D / 2 + .002), (.12, .045))
def fries33(k, w, d, y, h=.1, zahn=True):
    """Umlaufendes weißes Putzband mit schwarzen Zähnen, darüber Ziegelgesims"""
    bx(k, KALK, (0, y, 0), (w + .02, h, d + .02)); bx(k, ZR3, (0, y + h, 0), (w + .09, .05, d + .09), ohne=()); bx(k, SG, (0, y - .03, 0), (w + .04, .03, d + .04), ohne=())
    if zahn: n = max(3, round(w / .16)); q = w / n; [k.add([(-w / 2 + q * i, y, d / 2 + .013), (-w / 2 + q * (i + 1), y, d / 2 + .013), (-w / 2 + q * (i + .5), y + h * .9, d / 2 + .013)], [(0, 1, 2)], SG if i % 2 else ZR, jit=0) for i in range(n)]
def fen33(k, p, w=.24, h=.46, ry=0, zwei=True, licht=True, laden=False, rand=SG):
    """Spitzbogenfenster in weißer Blendnische mit schwarz glasierter Kante, ein oder zwei Lanzetten; laden = Bretterläden in Spielerfarbe"""
    with k.at(p, ry):
        spitz33(k, rand, (0, -.025, .004), w + .075, h + .07); spitz33(k, KALK, (0, 0, .008), w, h); g = GLOW if licht else 0x3a4248; m = 'g' if licht else 'v'
        if zwei: [spitz33(k, g, (e * w * .235, .03, .012), w * .36, h * .72, m, 2) for e in (1, -1)]; k.add([(0, h * .72, .012), (w * .1, h * .8, .012), (0, h * .88, .012), (-w * .1, h * .8, .012)], [(0, 1, 2, 3)], g, m, jit=0)
        else: spitz33(k, g, (0, .03, .012), w * .56, h * .84, m, 2)
        pl(k, FST3, (0, -.055, 0), (w + .12, .035, .05))
        if laden: [pl(k, T, (e * (w / 2 + .09), 0, .002), (.1, h * .66, .03)) for e in (1, -1)]
def tor33(k, p, w=.36, h=.6, ry=0, c=HB2, offen=False, stufe=True, gew=2):
    """Gestuftes Spitzbogenportal: heller und schwarz glasierter Ziegel im Wechsel, Bohlentür mit Eisenbändern"""
    with k.at(p, ry):
        for i in range(gew): f = (gew - i) * .1; spitzp(k, (ZR3, SG)[(i + gew) % 2], (0, 0, 0), w + f, h + f * .75, .03 + .02 * i)
        z = .015 + .02 * gew; spitz33(k, HBD if offen else c, (0, 0, z), w, h)
        if not offen: [qd(k, HBD, (x * w, .02, z + .003), (.012, h * .72)) for x in (-.24, 0, .24)]; [qd(k, IRON, (0, h * y, z + .006), (w * .92, .035)) for y in (.16, .5)]; k.ball(GOLD, (w * .3, h * .36, z + .01), .018, 0)
        stufe and bx(k, FST3, (0, 0, .13), (w + .2, .045, .2))
def keil33(k, c, p, w, t, h):
    """Schräge Abdeckung: an der Wand h hoch, außen null"""
    x, y, z = p; k.add([(x - w / 2, y, z + t), (x + w / 2, y, z + t), (x + w / 2, y + h, z), (x - w / 2, y + h, z)], [(0, 1, 2, 3)], c, mt(c), jit=.03); [k.add([(x + e * w / 2, y, z), (x + e * w / 2, y, z + t), (x + e * w / 2, y + h, z)], [(0, 2, 1) if e > 0 else (0, 1, 2)], tint(c, .8), mt(c), jit=0) for e in (1, -1)]
def strebe33(k, p, h, ry=0, w=.14, t=.2, c=ZR):
    """Abgetreppter Strebepfeiler mit Ziegelschrägen, p = an der Wand"""
    with k.at(p, ry): bx(k, FST2, (0, 0, t / 2), (w + .04, .14, t + .04)); bx(k, c, (0, .14, t / 2), (w, h * .52 - .14, t)); keil33(k, ZDG[0], (0, h * .52, .0), w + .03, t + .02, .13); bx(k, c, (0, h * .52, t * .28), (w, h * .36, t * .56)); keil33(k, ZDG[0], (0, h * .88, 0), w + .03, t * .56 + .03, .12)
def giebel33(k, p, w, h, n=5, t=.14, c=ZR, blick=True, fenster=1, kreuz_=False, nz=True):
    """Gestufter Pfeilergiebel: Staffeln mit weißen Spitzbogenblenden, dazwischen Pfeiler mit Ziegelhelmchen; p = Mitte auf Traufhöhe, Schauseite +z, h = Firsthöhe"""
    with k.at(p):
        q = w / n; H = [h * (1 - max(0., abs(-w / 2 + q * (i + .5)) - q / 2) / (w / 2)) + .09 for i in range(n)]; z = t / 2
        for i in range(n):
            x = -w / 2 + q * (i + .5); bx(k, c, (x, 0, 0), (q, H[i], t), ohne=(0,)); bx(k, ZDG[1], (x, H[i], 0), (q + .02, .035, t + .05))
            for e in ((1, -1) if nz else (1,)) if blick else ():
                b = q * .6; g = H[i] - .1
                if g < .16: continue
                with k.at((x, .04, 0), 0 if e > 0 else PI):
                    spitz33(k, SG, (0, -.01, z + .003), b + .035, g + .025); spitz33(k, KALK, (0, .01, z + .007), b, g - .01)
                    if fenster and e > 0 and g > .42 and (fenster > 1 or i == n // 2): spitz33(k, GLOW, (0, .05, z + .011), b * .55, min(.3, g * .5), 'g', 2)
        for i in range(n + 1): x = -w / 2 + q * i; a = max(H[max(0, i - 1)], H[min(n - 1, i)]) + .06; s = min(.085, q * .34); bx(k, ZR3 if i % 2 else c, (x, -.02 if 0 < i < n else -.12, 0), (s, a, t + .06)); k.cone(ZDG[0], (x, a - .02, 0), s * .85, .13, 4, ph=PI / 4)
        kreuz_ and kreuz(k, (0, H[n // 2] + .02, 0), .95, IRON)
def dach33(k, w, L, h, rh, S=ZDG, over=.12, rows=5, band=TRAUF, tw=.24, eo=.0, barge=None, ridge=0x6a2e22):
    """Steiles Satteldach, First entlang z (Giebel vorn), im örtlichen System; h = Traufhöhe, w = Breite, L = Länge"""
    rf(k, S, (0, h, 0), L, w, rh, over, PI / 2, rows, tw, band, barge, eo, ridge)
def haus33(k, p, w, h, d, rh, ry=0, n=5, stock=1, nf=2, tx=0., tor=True, muster=True, rows=5, tw=.24, band=TRAUF, hinten=True, seite=True, sockel=.16, tw_=.32, th=.52, wappen=True, fenster=1, laden=False, kreuz_=False, c=ZR, sf=None):
    """Backsteinhaus mit Pfeilergiebel zur Front; h = Traufhöhe"""
    with k.at(p, ry):
        ziegel33(k, (0, 0, 0), w, h, d, 0, sockel, c); dach33(k, w - .02, d - .16, h, rh, ZDG, .1, rows, band, tw); z = d / 2 + .001; giebel33(k, (0, h, d / 2 - .07), w + .02, rh, n, .14, c, True, fenster, kreuz_, False)
        if hinten: k.st.append(k.st[-1] @ Mx.Rotation(PI, 4, 'Y')); giebel33(k, (0, h, d / 2 - .07), w + .02, rh, n, .14, c, True, 0, False, False); k.st.pop()
        fries33(k, w, d, h - .15); e = (h - sockel - .15) / stock
        if tor: tor33(k, (tx, .02, z), tw_, min(th, e + sockel - .08), 0)
        for s in range(stock):
            y = sockel + e * s; q = min(.44, e - .16)
            for i in range(nf):
                x = (i - (nf - 1) / 2) * w / nf * .94
                if s or not tor or abs(x - tx) > tw_ / 2 + .2: fen33(k, (x, y + (e - q) * .5, z), min(.24, w / nf * .5), q, 0, w / nf > .42, True, laden)
            if s and muster: muster33(k, w * .96, y - .02, y + .1, z + .001, max(4, round(w / .16)), c)
        if muster and stock == 1 and nf < 2: muster33(k, w * .9, sockel + .04, h - .2, z + .001, None, c)
        wappen and schild33(k, (tx, min(h - .02, .02 + th + .27), z + .015), .17)
        if seite: [fen33(k, (s * (w / 2 + .001), sockel + e * j + (e - min(.42, e - .16)) * .5, u), .2, min(.42, e - .16), s * PI / 2, False) for s in (1, -1) for j in range(stock) for u in (sf or ((-d * .24, d * .24) if d > 1.05 else (0,)))]
        fen33(k, (0, sockel + e * .28, -z), .2, min(.4, e - .16), PI, False)
Mx = __import__('mathutils').Matrix
def zinnen33(k, w, d, y, c=ZR, s=.17, h=.17, t=.1, seiten=(0, 1, 2, 3)):
    """Zinnenkranz mit Ziegelschräge"""
    for i, (L, D, r) in enumerate(rings(w, d)):
        if i not in seiten: continue
        with k.at((0, y, 0), r):
            m = max(2, round(L / (s * 1.9))); [(bx(k, c, (x, 0, D / 2 - t / 2), (s, h, t)), bx(k, ZDG[0], (x, h, D / 2 - t / 2), (s + .03, .03, t + .04))) for x in [-L / 2 + s / 2 + (L - s) * j / (m - 1) for j in range(m)]]
def helm33(k, p, w, h, n=4, rows=5, over=.1, kreuz_=False, band=lambda i, j: j == 1, S=ZDG, fahne=False):
    """Steiler Turmhelm; Spitze mit Knauf und Kreuz oder Wetterfahne"""
    x, y, z = p; r = (w / 2 + over) * (math.sqrt(2) if n == 4 else 1); cf(k, S, p, r, h, n, rows, band, PI / 4 if n == 4 else PI / n, None, max(2, round(w / .3)) if n == 4 else 1); k.ball(GOLD, (x, y + h + .02, z), .045, 0)
    if kreuz_: kreuz(k, (x, y + h + .04, z), 1.1, IRON)
    if fahne: k.rod(IRON, (x, y + h, z), (x, y + h + .36, z), .012, 4); k.add([(x, y + h + .34, z), (x + .26, y + h + .27, z), (x, y + h + .19, z)], [(0, 1, 2), (2, 1, 0)], T, 't', jit=0)
def turm33(k, p, w, h, helm=1.2, ry=0, kopf='helm', nischen=2, muster=True, kreuz_=False, fahne=False, c=ZR, sockel=.24, rows=5, tor=None, eck=False):
    """Quadratischer Backsteinturm: Rauten unten, hohe weiße Blenden oben, vorkragendes Obergeschoss; kopf helm | zinnen | beides"""
    with k.at(p, ry):
        ziegel33(k, (0, 0, 0), w, h, w, 0, sockel, c); a, b = h * .42, h - .42
        for L, D, r in rings(w, w):
            with k.at((0, 0, 0), r):
                z = w / 2 + .003; muster and muster33(k, w * .92, sockel + .06, a - .06, z, max(2, round(w / .36)), c)
                for i in range(nischen): fen33(k, ((i - (nischen - 1) / 2) * w / nischen * .92, a + .06, z), min(.26, w / nischen * .56), b - a - .1, 0, False, True)
        fries33(k, w, w, h - .32, .1); W = w + .14; bx(k, c, (0, h - .17, 0), (W, .2 if kopf == 'helm' else .3, W), ohne=())
        for L, D, r in rings(W, W):
            with k.at((0, h - .17, 0), r): m = max(2, round(L / .22)); [bx(k, ZR3, (-L / 2 + L * (i + .5) / m, -.06, D / 2 - .03), (.07, .07, .06), ohne=(0, 1)) for i in range(m)]
        y = h + (.03 if kopf == 'helm' else .13)
        if kopf == 'helm': helm33(k, (0, y, 0), W, helm, 4, rows, .06, kreuz_, fahne=fahne)
        else:
            bx(k, FST2, (0, y - .02, 0), (W - .18, .03, W - .18)); zinnen33(k, W, W, y, c)
            if kopf == 'beides': bx(k, c, (0, y, 0), (W * .66, .3, W * .66)); helm33(k, (0, y + .3, 0), W * .66, helm, 4, rows, .07, kreuz_, fahne=fahne)
        if eck: [(bx(k, ZR3, (e * W / 2, h - .35, g * W / 2), (.2, .62, .2)), k.cone(ZDG[0], (e * W / 2, h + .27, g * W / 2), .17, .42, 4, ph=PI / 4)) for e in (1, -1) for g in (1, -1)]
        if tor: tor33(k, (0, .02, w / 2 + .002), tor, h * .3, 0)
def rturm33(k, p, r, h, helm=.9, n=8, zinnen=False, c=ZR, fahne=False, kreuz_=False, sockel=.2, rows=4, nischen=True, muster=True):
    """Achteckiger Turm mit weißen Blenden und Spitzhelm"""
    with k.at(p):
        ph = PI / n; lat(k, [(r * 1.12, 0), (r * 1.08, sockel)], FST, n, ph=ph, cap=FST2); lat(k, [(r, sockel), (r, h - .3)], c, n, ph=ph, cap=False); f = r * math.cos(PI / n); b = 2 * r * math.sin(PI / n)
        for i in range(n):
            with k.at((0, 0, 0), i / n * TAU): muster and i % 2 == 0 and raute33(k, 0, sockel + (h - sockel) * .2, b * .36, f + .003, SG, c); nischen and (spitz33(k, SG, (0, h * .44, f + .003), b * .66, h * .56 - .4), spitz33(k, KALK, (0, h * .44 + .015, f + .006), b * .54, h * .56 - .44), i % 2 == 0 and spitz33(k, HBD, (0, h * .46, f + .01), b * .22, h * .22, 'v', 2))
        lat(k, [(r * 1.02, h - .3), (r * 1.02, h - .22)], KALK, n, ph=ph, cap=False); lat(k, [(r * 1.0, h - .22), (r * 1.18, h - .1), (r * 1.18, h)], [ZR3, c], n, ph=ph, cap=FST2)
        if zinnen: [(bx(k, c, (math.sin(a) * r * 1.06, h, math.cos(a) * r * 1.06), (b * .62, .16, .1), (0, a, 0)), bx(k, ZDG[0], (math.sin(a) * r * 1.06, h + .16, math.cos(a) * r * 1.06), (b * .68, .03, .14), (0, a, 0))) for a in [i / n * TAU for i in range(n)]]
        if helm: q = .72 if zinnen else 1.18; zinnen and lat(k, [(r * q, h), (r * q, h + .24)], c, n, ph=ph, cap=False); helm33(k, (0, h + (.24 if zinnen else 0), 0), r * q * 2, helm, n, rows, .06, kreuz_, fahne=fahne)
def arkade33(k, p, w, h, n, ry=0, tief=HBD, c=ZR3):
    """Spitzbogengang: Pfeiler und Bögen aus hellem Ziegel vor dunklem Grund, weiße Bogenkante"""
    with k.at(p, ry): q = w / n; [(spitzp(k, c, (-w / 2 + q * (i + .5), 0, 0), q * .98, h, .05), spitz33(k, KALK, (-w / 2 + q * (i + .5), 0, .054), q * .8, h * .92), spitz33(k, tief, (-w / 2 + q * (i + .5), 0, .058), q * .64, h * .84)) for i in range(n)]; [bx(k, FST3, (-w / 2 + q * i, 0, .04), (q * .2, .08, .1)) for i in range(n + 1)]
def bohlen33(k, p, w, h, d, ry=0, c=HB, sockel=.2, gefach=None):
    """Ständerbau aus senkrechten Bohlen zwischen kräftigen Pfosten auf Feldsteinsockel; Wandfläche vorn bei d/2 + .03"""
    with k.at(p, ry):
        feldstein(k, w + .1, sockel, d + .1); bx(k, mix(c, HBD, .55), (0, sockel, 0), (w, h - sockel, d))
        for L, D, r in rings(w, d):
            with k.at((0, 0, 0), r): n = max(3, round(L / .17)); [pl(k, mix(c, k.pick((HB2, HB3)), k.R(0, .75)), (-L / 2 + L * (i + .5) / n, sockel, D / 2), (L / n * .88, h - sockel, .03)) for i in range(n)]; pl(k, HB2, (0, sockel, D / 2 + .02), (L, .08, .04)); pl(k, HB2, (0, h - .09, D / 2 + .02), (L, .09, .04))
        [bx(k, HB2, (x * w / 2, sockel, z * d / 2), (.13, h - sockel, .13)) for x in (1, -1) for z in (1, -1)]
def luke33(k, p, w=.18, h=.2, ry=0, licht=True):
    """Kleines Fenster im Bohlenbau mit Läden in Spielerfarbe"""
    with k.at(p, ry): pl(k, HB2, (0, -.03, 0), (w + .08, h + .07, .03)); qd(k, GLOW if licht else HBD, (0, 0, .032), (w, h), 'g' if licht else 'v'); qd(k, HB2, (0, 0, .035), (.02, h)); [pl(k, T, (e * (w / 2 + .085), -.01, .01), (.1, h + .03, .025)) for e in (1, -1)]
def tuer33(k, p, w=.32, h=.5, ry=0, c=T):
    """Bohlentür des Holzbaus mit Eisenbändern und Balkensturz"""
    with k.at(p, ry): pl(k, HB2, (0, 0, 0), (w + .13, h + .07, .035)); qd(k, HBD, (0, 0, .037), (w, h)); [pl(k, c, (-w / 2 + w * (i + .5) / 3, 0, .038), (w / 3 * .9, h * .98, .014)) for i in range(3)]; [qd(k, IRON, (0, h * y, .054), (w * .92, .035)) for y in (.2, .72)]; bx(k, FST3, (0, 0, .12), (w + .16, .05, .2))
def giebel33h(k, p, w, h, d, ry=0, kreuz_=True):
    """Verbretterte Giebel des Holzhauses an beiden Enden (First entlang z), weißes Schild mit Kreuz an der Schauseite"""
    with k.at(p, ry):
        for e in (1, -1):
            with k.at((0, 0, 0), 0 if e > 0 else PI):
                k.add([(-w / 2, 0, d / 2), (w / 2, 0, d / 2), (0, h, d / 2)], [(0, 1, 2)], HB2, jit=.02); n = max(4, round(w / .17)); [k.add([(x - w / n * .43, 0, d / 2 + .02), (x + w / n * .43, 0, d / 2 + .02), (x + w / n * .43, max(.01, h * (1 - abs(x + w / n * .43) / (w / 2))), d / 2 + .02), (x - w / n * .43, max(.01, h * (1 - abs(x - w / n * .43) / (w / 2))), d / 2 + .02)], [(0, 1, 2, 3)], mix(HB, k.pick((HB2, HB3)), k.R(0, .7)), jit=0) for x in [-w / 2 + w * (i + .5) / n for i in range(n)]]
        kreuz_ and h > .45 and schild33(k, (0, h * .4, d / 2 + .025), min(.26, h * .3))
def holzhaus33(k, p, w, h, d, rh, ry=0, nf=2, tx=0., band=None, rows=4, over=.26, eo=.22, sockel=.22, tuer=True, fenster=True, wappen=True, S=REET, latten=True, c=HB):
    """Frühes Ordenshaus: Bohlenwände auf Feldstein, steiles Reetdach mit Firstreitern, Giebel zur Front"""
    with k.at(p, ry):
        bohlen33(k, (0, 0, 0), w, h, d, 0, c, sockel); giebel33h(k, (0, h, 0), w + .02, rh * .97, d + .08, 0, wappen); rf(k, S, (0, h, 0), d, w, rh, over, PI / 2, rows, .32, band, HB2, eo, HB2); z = d / 2 + .03
        if latten: [[k.beam(HB2, (s * .16, h + rh - .1, q), (-s * .05, h + rh + .16, q), .04, .04, 0) for s in (1, -1)] for q in [-d / 2 + d * i / max(1, round(d / .5)) for i in range(max(1, round(d / .5)) + 1)]]
        if tuer: tuer33(k, (tx, .02, z + .01), .3, min(.5, h - .16))
        if fenster: [luke33(k, (x, sockel + (h - sockel) * .32, z), .17, min(.22, h - sockel - .24)) for x in [(i - (nf - 1) / 2) * w / nf * .95 for i in range(nf)] if not tuer or abs(x - tx) > .36]; luke33(k, (0, sockel + (h - sockel) * .32, -z), .18, min(.22, h - sockel - .24), PI); [luke33(k, (s * (w / 2 + .03), sockel + (h - sockel) * .32, 0), .16, min(.2, h - sockel - .24), s * PI / 2) for s in (1, -1)]
def pal33(k, a, b, h=.85, r=.075):
    """Palisade aus angespitzten, geschälten Stämmen mit Querriegel; a, b in x/z"""
    n = max(2, round(math.dist(a, b) / (r * 2.05)))
    for i in range(n): t = (i + .5) / n; x, z = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t; g = h * k.R(.92, 1.06); lat(k, [(r, 0), (r * .95, g - .15), (0, g)], [mix(HB, k.pick((HB2, HB3)), k.R(0, .8)), HB3], 5, (x, 0, z), k.R(), False)
    L = math.dist(a, b); q = math.atan2(-(b[1] - a[1]), b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), q): [bx(k, HB2, (0, h * .55, e * r), (L, .06, .05)) for e in (1, -1)]
def mauer33(k, a, b, h=1.0, d=.36, dach=False, blenden=True):
    """Backsteinmauer auf Findlingen mit weißen Blenden und Zinnen oder gedecktem Wehrgang; a, b in x/z"""
    L = math.dist(a, b); r = math.atan2(-(b[1] - a[1]), b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), r):
        ziegel33(k, (0, 0, 0), L, h, d, 0, .2, ZR, int(L * 7)); bx(k, ZR3, (0, h, 0), (L, .05, d + .08), ohne=()); n = max(1, round(L / .42))
        if blenden: [blende33(k, (-L / 2 + L * (i + .5) / n, .27, e * (d / 2 + .003)), .17, h - .38, 0 if e > 0 else PI) for i in range(n) for e in (1, -1)]
        if dach: [bx(k, HB2, (-L / 2 + .05 + (L - .1) * i / n, h + .05, e * d / 2), (.06, .36, .06)) for i in range(n + 1) for e in (1, -1)]; [bx(k, ZR, (0, h + .05, e * d / 2), (L, .16, .06)) for e in (1, -1)]; rf(k, ZDG, (0, h + .41, 0), L - .02, d + .1, .26, .09, 0, 2, .26, None, None, 0., 0x6a2e22)
        else: m = max(2, round(L / .33)); [(bx(k, ZR, (-L / 2 + L * (i + .5) / m, h + .05, d / 2 - .05), (.18, .17, .1)), bx(k, ZDG[0], (-L / 2 + L * (i + .5) / m, h + .22, d / 2 - .05), (.21, .03, .14))) for i in range(m)]
def blende33(k, p, w, h, ry=0):
    """Weiße Spitzbogenblende mit schwarz glasierter Kante"""
    with k.at(p, ry): spitz33(k, SG, (0, 0, 0), w + .05, h + .04, None, 2); spitz33(k, KALK, (0, .015, .004), w, h - .005, None, 2)
def fahne33(k, p, h=1.7, w=.52, l=.4, ry=0, r=.026):
    """Zweizipflige Fahne in Spielerfarbe mit weißem Balken; bewusst ohne Kreuz (nie schwarz auf weiß in rotem Tuch)"""
    x, y, z = p; ry = PI if not ry and x > .95 else ry; k.rod(HB2, p, (x, y + h, z), r, 6, .7); k.cone(STEEL, (x, y + h, z), .03, .12, 4)
    with k.at((x, y + h - l - .04, z), ry):
        X = [(0, 0), (w * .42, .03), (w * .74, -.02)]
        for a, b in zip(X, X[1:]): k.add([(a[0], 0, a[1]), (b[0], 0, b[1]), (b[0], l, b[1]), (a[0], l, a[1])], [(0, 1, 2, 3), (3, 2, 1, 0)], T, 't', jit=0)
        a = X[-1]; [k.add([(a[0], l * u, a[1]), (w, l * v, .03), (a[0], l * .5, a[1])], [(0, 1, 2) if u == 0 else (2, 1, 0), (2, 1, 0) if u == 0 else (0, 1, 2)], T, 't', jit=0) for u, v in ((0, .04), (1, .96))]
        for e in (1, -1): o = e * .006; k.add([(0, l * .4, o), (w * .42, l * .4, .03 + o), (w * .74, l * .4, -.02 + o), (w * .74, l * .6, -.02 + o), (w * .42, l * .6, .03 + o), (0, l * .6, o)], [(0, 1, 4, 5), (1, 2, 3, 4)] if e > 0 else [(5, 4, 1, 0), (4, 3, 2, 1)], KREIDE, jit=0)
def behang33(k, p, w=.3, h=.75, ry=0):
    """Wandbanner: oben breites Tuch in Spielerfarbe, darunter weißes Feld mit schwarzem Kreuz, ohne farbigen Rand; p = Mitte oben"""
    with k.at(p, ry): k.rod(HB2, (-w / 2 - .05, .01, .02), (w / 2 + .05, .01, .02), .018, 4); q = h * .36; k.add([(-w / 2, 0, .03), (-w / 2, -q, .032), (w / 2, -q, .032), (w / 2, 0, .03)], [(0, 1, 2, 3)], T, 't', jit=0); k.add([(-w / 2, -q, .032), (-w / 2, -h * .88, .036), (0, -h, .038), (w / 2, -h * .88, .036), (w / 2, -q, .032)], [(0, 1, 2, 3, 4)], KREIDE, jit=0); balkenkreuz(k, (0, -h * .9, .041), h * .48, 0, SG, w * .62)
# ====================================================================== Beiwerk
def ritter33(k, p, ry=0, s=1.05, schwert=True):
    """Ordensbruder als Zierfigur: weißer Mantel, schwarzes Kreuz, Topfhelm"""
    with k.at(p, ry, s):
        lat(k, [(.075, 0), (.105, .02), (.09, .2), (.06, .345)], [KREIDE, KREIDE, KREIDE], 7); qd(k, SG, (0, .07, .101), (.022, .2)); k.add([(-.045, .2, .098), (.045, .2, .098), (.045, .222, .096), (-.045, .222, .096)], [(0, 1, 2, 3)], SG, jit=0); lat(k, [(.056, .34), (.058, .45), (.045, .465)], [0xb8bec4], 7, cap=True); qd(k, HBD, (0, .405, .056), (.07, .014)); lat(k, [(.102, .19), (.099, .22)], T, 7, (0, 0, -.004), cap=False)
        schwert and swd(k, (.0, .0, .13), 0, 0, .27)
def bruder33(k, p, ry=0, c=T, s=1., haube=0x8a8478):
    """Knecht oder Bürger mit Gugel"""
    with k.at(p, ry, s): lat(k, [(.075, 0), (.09, .2), (.055, .35)], c, 6, m=mt(c)); k.ball(0xe6b590, (0, .4, .012), .05, 0); lat(k, [(.075, .335), (.062, .4), (.04, .455), (0, .47)], haube, 6, (0, 0, -.014), m=mt(haube))
def kiefer(k, p, s=1.):
    """Strandkiefer: hoher rötlicher Stamm, flache dunkle Schirme"""
    with k.at(p, k.R(0, 6), s):
        k.tube(0x9a5a3a, [(0, 0, 0), (.04, .5, .02), (.02, 1.0, 0), (.08, 1.35, .03)], [.075, .06, .05, .035], 6); k.rod(0x8a5236, (.03, .82, 0), (-.22, 1.02, .08), .03, 4, .6)
        [k.blob(mix(0x3d6042, 0x55784a, k.R()), q, (r, r * .42, r * .9), 1, .14) for q, r in (((.1, 1.42, .03), .36), ((-.24, 1.1, .1), .24), ((.24, 1.16, -.12), .24), ((.02, 1.66, .0), .22))]
def findling(k, p, s=1.): k.rock(mix(FST2, FST3, k.R()), p, (.19 * s, .13 * s, .15 * s), 8)
def heide(k, p, n=5, r=.17):
    """Heidebüschel, violett"""
    for i in range(n): a = i * 2.4; q = r * math.sqrt((i + .5) / n); k.cone(mix(0x9a5a92, 0xb87aae, k.R()) if i % 3 else 0x6a7a44, (p[0] + math.sin(a) * q, .03, p[2] + math.cos(a) * q), .055, .11, 5)
def bernstein(k, p, s=1.):
    """Offene Truhe mit Bernstein"""
    x, y, z = p; bx(k, HB2, p, (.32 * s, .16 * s, .22 * s)); bx(k, IRON, (x, y + .06 * s, z), (.33 * s, .03 * s, .23 * s)); [k.rock(mix(BERN, 0xd9761c, k.R()), (x + (i % 3 - 1) * .09 * s, y + .19 * s, z + (i // 3 - .5) * .09 * s), .055 * s, 6) for i in range(6)]
def hering(k, p, s=1.):
    """Offenes Heringsfass"""
    x, y, z = p; lat(k, [(.12 * s, 0), (.145 * s, .12 * s), (.13 * s, .26 * s)], [HB, HB3], 8, p, cap=0xc9d2d4); lat(k, [(.138 * s, .07 * s), (.142 * s, .1 * s)], T, 8, p, cap=False); [k.beam(mix(0xa9bcc6, 0xe2e8ea, k.R()), (x + q * .05 * s, y + .27 * s, z - .07 * s), (x + q * .04 * s, y + .29 * s, z + .08 * s), .035 * s, .025 * s, 0) for q in (-1, 0, 1)]
def ziegelstapel(k, p, w=.5, h=3, d=.3, ry=0):
    """Gestapelte Backsteine, einige glasiert"""
    with k.at(p, ry): m = max(2, round(w / .15)); [bx(k, k.pick((ZR, ZR, ZR3, ZR2, SG)), (-w / 2 + w * (i + .5) / m, j * .085, 0), (w / m * .92, .078, d * (1 if j % 2 else .95))) for j in range(h) for i in range(m if j < h - 1 else max(1, m - 2))]
def bruecke33(k, a, b, h=1.0, w=.4, n=3):
    """Gedeckter Gang auf Spitzbogen von a nach b (x, z)"""
    L = math.dist(a, b); r = math.atan2(-(b[1] - a[1]), b[0] - a[0]); q = L / n; P = sbog(q * .68, h * .8)[1:] + [(-q * .34, 0)]; m = len(P)
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), r):
        for i in range(n):
            x0 = -L / 2 + q * (i + .5)
            for e in (1, -1): k.add([(x0 + u, y, e * w / 2) for u, v in P for y in (v, h)], [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) if e > 0 else (2 * j + 2, 2 * j + 3, 2 * j + 1, 2 * j) for j in range(1, m - 2)], ZR, jit=.04); [k.add([(x0 + s * q * .34, 0, e * w / 2), (x0 + s * q / 2, 0, e * w / 2), (x0 + s * q / 2, h, e * w / 2), (x0 + s * q * .34, h, e * w / 2)], [(0, 1, 2, 3) if s * e > 0 else (3, 2, 1, 0)], ZR, jit=.04) for s in (1, -1)]
            k.add([(x0 + u, v, z) for u, v in P for z in (w / 2, -w / 2)], [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(m - 1)], ZR2, jit=.04)
        [k.add([(e * L / 2, 0, -w / 2), (e * L / 2, 0, w / 2), (e * L / 2, h, w / 2), (e * L / 2, h, -w / 2)], [(0, 1, 2, 3) if e < 0 else (3, 2, 1, 0)], ZR) for e in (1, -1)]
        [bx(k, FST, (-L / 2 + q * i, 0, 0), (q * .36, .12, w + .1)) for i in range(n + 1)]; bx(k, ZR, (0, h, 0), (L, .36, w), ohne=()); bx(k, KALK, (0, h - .03, 0), (L, .06, w + .02), ohne=())
        [blende33(k, (-L / 2 + q * (i + .5), h + .07, e * (w / 2 + .003)), .13, .23, 0 if e > 0 else PI) for i in range(n) for e in (1, -1)]; rf(k, ZDG, (0, h + .36, 0), L, w, .3, .07, 0, 3, .24, None, None, 0., 0x6a2e22)
def brunnen33(k, p, s=1.):
    """Hofbrunnen mit Ziegelrand und steilem Dach auf vier Pfosten, darauf ein Pelikan aus Kupfer"""
    with k.at(p, 0, s):
        lat(k, [(.37, 0), (.36, .08), (.31, .08), (.31, .36), (.34, .4), (.25, .4), (.25, .3)], [FST, FST2, ZR, KALK, ZR3, ZR2], 8, ph=PI / 8, cap=0x3f8fae); [bx(k, HB2, (x * .3, .1, z * .3), (.06, .95, .06)) for x in (1, -1) for z in (1, -1)]; k.rod(HB, (-.3, .8, 0), (.3, .8, 0), .035, 5); k.rod(ROPE, (0, .8, 0), (0, .5, 0), .012, 3); lat(k, [(.05, .42), (.07, .54)], HB3, 6); helm33(k, (0, 1.05, 0), .62, .6, 4, 3, .1); k.blob(KUPF, (0, 1.72, 0), (.05, .06, .1), 0, 0); k.rod(KUPF, (0, 1.74, .06), (0, 1.82, .12), .018, 4); [k.add([(e * .03, 1.74, .04), (e * .2, 1.84, -.02), (e * .03, 1.74, -.08)], [(0, 1, 2), (2, 1, 0)], KUPF2, jit=.03) for e in (1, -1)]
def schuppen33(k, p, w, h, d, ry=0, S=ZDG, rh=None, band=KANTE):
    """Offener Schuppen: Ständer auf Findlingen, Rückwand aus Bohlen, steiles Dach"""
    with k.at(p, ry):
        [(bx(k, HB2, (x, 0, z), (.1, h, .1)), bx(k, FST, (x, 0, z), (.17, .08, .17))) for x in (-w / 2, 0, w / 2) for z in (-d / 2, d / 2)]; [bx(k, HB, (0, h - .1, z), (w + .16, .1, .09)) for z in (-d / 2, d / 2)]; n = max(4, round(w / .2)); [bx(k, mix(HB, k.pick((HB2, HB3)), k.R(0, .8)), (-w / 2 + w * (i + .5) / n, 0, -d / 2), (w / n * .93, h - .1, .05), ohne=(0, 1)) for i in range(n)]
        [k.beam(HB2, (x, h - .34, d / 2), (x + s * .24, h - .05, d / 2), .06, .06, 0) for x, s in ((-w / 2, 1), (0, 1), (0, -1), (w / 2, -1))]; rh = rh or d * .62; rf(k, S, (0, h - .02, 0), w, d + .04, rh, .18, 0, 4, .26, band, HB2, .14)
        for e in (1, -1):
            with k.at((e * (w / 2 + .02), h, 0), e * PI / 2): k.add([(-d / 2, 0, 0), (d / 2, 0, 0), (0, rh * .96, 0)], [(0, 1, 2), (2, 1, 0)], HB, jit=.03)
# ====================================================================== Haupthallen
def palisadenring(k, L, h=.8): [pal33(k, a, b, h) for a, b in zip(L, L[1:])]
def hall_0_33(k):                                                       # Komturei der Gründerzeit: große Bohlenhalle auf Findlingen, Kapelle mit Glocke, hölzerner Wachturm, Palisade
    bod(k, 5.85, 5.85, HEIDE); pfl(k, (.1, 0, .5), 1.5, 2.6, FST, FST3, .36); holzhaus33(k, (.15, 0, -1.15), 2.5, 1.25, 2.1, 1.75, 0, 3, 0., KANTE, 6, .3, .3, .3); [behang33(k, (.15 + e * .98, 1.42, .02), .26, .62) for e in (1, -1)]
    with k.at((-1.95, 0, .35)):                                         # Wachturm
        [(findling(k, (x * .42, .02, z * .42), 1.1), bx(k, FST2, (x * .42, .06, z * .42), (.17, .12, .17))) for x in (1, -1) for z in (1, -1)]; stp(k, (0, 0, -.1), 2, 3, .6, .08, 0); hering(k, (.05, 0, .28), .9); [k.beam(HB2, (x * .42, .12, z * .42), (x * .36, 2.05, z * .36), .1, .1, 0) for x in (1, -1) for z in (1, -1)]; [k.beam(HB, (e * .41, .25, .42), (-e * .36, 1.95, .37), .06, .05, 0) for e in (1, -1)]; [k.beam(HB, (.42 * e, .25, .4), (.37 * e, 1.95, -.35), .05, .06, 0) for e in (1, -1)]
        bx(k, HB2, (0, 2.02, 0), (1.15, .08, 1.15), ohne=()); [[pl(k, mix(HB, HB3, k.R()), (u, 2.1, .52), (.14, .34, .04)) for u in (-.48, -.32, -.16, 0, .16, .32, .48)] for r in range(4) for _ in [k.st.append(k.st[-1] @ Mx.Rotation(r * PI / 2, 4, 'Y'))]]; [k.st.pop() for _ in range(4)]
        [bx(k, HB2, (x * .48, 2.1, z * .48), (.08, .8, .08)) for x in (1, -1) for z in (1, -1)]; schild33(k, (0, 2.27, .575), .26); wf(k, REET, (0, 2.92, 0), 1.1, 1.1, .75, .16, 0, 4, .3, lambda u, j, i: j == 0, HB2); k.rod(HB2, (0, 3.6, 0), (0, 3.95, 0), .022, 4); k.add([(0, 3.93, 0), (.3, 3.84, 0), (0, 3.74, 0)], [(0, 1, 2), (2, 1, 0)], T, 't', jit=0); ladder(k, (.72, 0, .3), (.5, 2.05, .2))
    with k.at((2.05, 0, -.35), -.12):                                   # Glockenstuhl
        [k.beam(HB2, (e * .35, 0, .2), (e * .2, 1.25, 0), .08, .08, 0) for e in (1, -1)]; [k.beam(HB2, (e * .35, 0, -.2), (e * .2, 1.25, 0), .08, .08, 0) for e in (1, -1)]; bx(k, HB2, (0, 1.22, 0), (.62, .09, .1)); lat(k, [(.17, .72), (.13, .82), (.1, 1.04), (.03, 1.12)], [BRONZE, 0xd9a24a, BRONZE], 8, cap=BRONZE); rf(k, REET, (0, 1.3, 0), .7, .36, .3, .14, 0, 2, .3, KANTE, HB2, .06)
    palisadenring(k, [(-2.72, -.6), (-2.65, -2.35), (-1.5, -2.72)], .95); palisadenring(k, [(1.75, -2.68), (2.68, -2.2), (2.75, -1.0)], .95); pal33(k, (-2.62, 1.35), (-2.2, 2.45), .8); pal33(k, (-2.2, 2.45), (-.95, 2.72), .8); pal33(k, (1.15, 2.72), (2.3, 2.45), .8); pal33(k, (2.3, 2.45), (2.72, 1.4), .8)
    ritter33(k, (-.75, 0, 1.15), .3); ritter33(k, (.95, 0, 1.15), -.3); bruder33(k, (1.75, 0, 1.35), -1.2); [fahne33(k, (e * .85 + .1, 0, 2.05), 1.9) for e in (1, -1)]; hering(k, (2.1, 0, .55)); hering(k, (2.32, 0, .8)); sck(k, (1.95, 0, .8), 1.1); kiefer(k, (2.35, 0, -1.75), 1.25); kiefer(k, (-1.75, 0, -2.05), 1.1); kiefer(k, (-2.3, 0, -1.3), .9)
    [findling(k, (x, 0, z), s) for x, z, s in ((1.7, 1.95, 1.3), (-1.5, 1.95, 1.1), (-.6, 2.5, .8))]; [heide(k, (x, 0, z)) for x, z in ((1.35, 2.3), (-1.75, 1.55), (-.35, 2.2))]; stp(k, (1.75, 0, -2.05), 2, 3, .7, .09, 0); k.mark('smoke', (.15, 3.0, -1.5)); k.mark('spots', (.1, 0, 2.3), PI)
def hall_1_33(k):                                                       # Ordenshaus: Backsteinflügel mit Schaugiebel, quer die Halle, achteckiger Treppenturm, alte Holzscheune, Mauer
    bod(k, 5.85, 5.85, mix(HEIDE, HOFP, .5)); pfl(k, (.2, 0, .95), 3.4, 2.7, FST, FST3, .42)
    with k.at((.85, 0, -1.35)):                                         # Halle, First quer
        ziegel33(k, (0, 0, 0), 2.9, 1.35, 1.7); fries33(k, 2.9, 1.7, 1.18); rf(k, ZDG, (0, 1.35, 0), 2.62, 1.7, 1.45, .12, 0, 6, .25, TRAUF, None, 0., 0x6a2e22); [fen33(k, (x, .38, .853), .3, .68, 0) for x in (.05, .6, 1.15)]; [strebe33(k, (x, 0, .85), 1.1) for x in (-.22, .32, .88, 1.4)]; [fen33(k, (x, .4, -.853), .28, .64, PI) for x in (-.9, 0, .9)]
        with k.at((1.38, 1.35, 0), PI / 2): giebel33(k, (0, 0, 0), 1.74, 1.45, 7, .14)
        fen33(k, (1.453, .4, -.35), .28, .62, PI / 2); fen33(k, (1.453, .4, .35), .28, .62, PI / 2)
    haus33(k, (-1.05, 0, -.7), 1.75, 1.75, 2.4, 1.55, 0, 7, 2, 3, 0., tw_=.42, th=.68, rows=6, fenster=2); rturm33(k, (.05, 0, -.1), .36, 2.35, 1.15, 8, fahne=True, kreuz_=False); tor33(k, (.05, .02, .335), .22, .46, 0, T, gew=1)
    schuppen33(k, (2.1, 0, .55), 1.0, .85, .95, -PI / 2, REET, .7); [sck(k, (2.2, 0, z), 1.1) for z in (.3, .55)]; hering(k, (2.0, 0, .85), .95); mauer33(k, (-2.7, 2.35), (-.95, 2.35), .55, .28, False, False); mauer33(k, (1.25, 2.35), (2.7, 2.35), .55, .28, False, False)
    brunnen33(k, (1.0, 0, 1.05), .85); ritter33(k, (-.5, 0, 1.2), .4); ritter33(k, (-1.55, 0, 1.2), -.2); bruder33(k, (.15, 0, 1.65), 1.2); [fahne33(k, (x, 0, 2.05), 1.9) for x in (-.8, 1.1)]; [behang33(k, (-1.05 + e * .62, 1.02, .515), .22, .6) for e in (1, -1)]; ziegelstapel(k, (-2.35, 0, 1.3), .5, 4, .3, .2); kiefer(k, (-2.45, 0, -1.9), 1.35); kiefer(k, (-2.35, 0, .55), .95); heide(k, (-2.1, 0, 1.85)); k.mark('smoke', (1.5, 3.0, -1.4)); chim33(k, (1.6, 2.1, -1.85), .7); k.mark('spots', (.15, 0, 2.6), PI)
def chim33(k, p, h=.6, w=.22):
    """Backsteinkamin mit weißem Band und Ziegelhut"""
    with k.at(p): bx(k, ZR, (0, 0, 0), (w, h, w)); bx(k, KALK, (0, h - .16, 0), (w + .015, .05, w + .015)); bx(k, ZR3, (0, h - .03, 0), (w + .07, .06, w + .07)); [bx(k, ZR2, (x * w * .36, h + .03, 0), (.05, .1, w)) for x in (1, -1)]; bx(k, ZDG[0], (0, h + .13, 0), (w + .08, .04, w + .06)); k.mark('smoke', (0, h + .25, 0))
def hall_2_33(k):                                                       # Hochmeisterpalast: hohe Schaufront mit Pfeilerfenstern und Zinnenerkern, dahinter das große Dach, zwei Giebelflügel, Bogengang, Hofbrunnen
    bod(k, 5.9, 5.9, HOFP); pfl(k, (0, 0, 1.35), 4.9, 2.7, FST, FST3, .46)
    with k.at((0, 0, -1.3)):
        ziegel33(k, (0, 0, 0), 2.5, 2.35, 2.5, 0, .28, ZR, 40); fries33(k, 2.5, 2.5, 2.02, .12); muster33(k, 2.4, .95, 1.3, 1.253, 9); z = 1.253
        [fen33(k, (x, 1.36, z), .3, .62, 0) for x in (-.9, -.45, .45, .9)]; fen33(k, (0, 1.36, z), .36, .64, 0); [fen33(k, (e * 1.253, y, u), .3, .6, e * PI / 2) for e in (1, -1) for u in (-.75, 0, .75) for y in (.5, 1.35)]; [fen33(k, (x, y, -1.253), .3, .6, PI) for x in (-.75, 0, .75) for y in (.5, 1.35)]
        bx(k, ZR, (0, 2.35, 0), (2.62, .28, 2.62)); [bx(k, ZR3, (x, 2.24, e * 1.27), (.09, .12, .08), ohne=(0, 1)) for e in (1, -1) for x in [-1.15 + i * .23 for i in range(11)]]; [bx(k, ZR3, (e * 1.27, 2.24, x), (.08, .12, .09), ohne=(0, 1)) for e in (1, -1) for x in [-1.15 + i * .23 for i in range(11)]]; zinnen33(k, 2.62, 2.62, 2.63, ZR, .19, .2, .11)
        wf(k, ZDG, (0, 2.5, 0), 2.2, 2.2, 1.95, .0, 0, 7, .27, lambda u, j, i: j == 1, 0x6a2e22, .32); [(k.rod(IRON, (e * .32, 4.4, 0), (e * .32, 4.75, 0), .014, 4), k.ball(GOLD, (e * .32, 4.5, 0), .05, 0)) for e in (1, -1)]; k.add([(.32, 4.75, 0), (.6, 4.67, 0), (.32, 4.58, 0)], [(0, 1, 2), (2, 1, 0)], T, 't', jit=0)
        for x, y in ((-1.28, 1.28), (1.28, 1.28), (-1.28, -1.28), (1.28, -1.28)):      # achteckige Ecktürmchen auf Konsolen
            with k.at((x, 0, y)): lat(k, [(.06, 1.72), (.3, 2.08), (.3, 3.0), (.35, 3.08), (.35, 3.2)], [ZR2, ZR, KALK, ZR3], 8, ph=PI / 8, cap=ZR2); [blende33(k, (math.sin(a) * .281, 2.2, math.cos(a) * .281), .12, .66, a) for a in [i * PI / 4 for i in range(8)]]; helm33(k, (0, 3.2, 0), .66, .8, 8, 3, .04)
        tor33(k, (0, .02, z), .56, .82, 0, HB2, gew=3); arkade33(k, (-.84, .02, z), .66, .72, 2); arkade33(k, (.84, .02, z), .66, .72, 2); schild33(k, (0, 1.12, z + .02), .34)
    for e in (1, -1):
        haus33(k, (e * 2.02, 0, -.35), 1.3, 1.6, 2.6, 1.25, 0, 5, 2, 2, 0., tw_=.34, th=.56, rows=5, sf=(-.8, 0, .8), fenster=2)
    brunnen33(k, (0, 0, 1.45), 1.); [fahne33(k, (e * 1.2, 0, 1.35), 2.2, .56, .44, 0 if e > 0 else PI) for e in (1, -1)]; [ritter33(k, (e * .55, 0, .35), 0) for e in (1, -1)]; ritter33(k, (-1.75, 0, 1.75), .5); bruder33(k, (.85, 0, 2.15), -.8); bruder33(k, (1.05, 0, 1.95), 2.2, 0x8d8f92)
    for e in (1, -1): mauer33(k, (e * 2.72, 2.72) if e < 0 else (1.35, 2.72), (-1.35, 2.72) if e < 0 else (2.72, 2.72), .42, .24, False, False); lampost(k, (e * 1.3, 0, 2.6), .85, IRON, 1.15); linde33(k, (e * 1.85, 0, 2.3), .8)
    chim33(k, (.95, 2.6, -2.1), 1.0); k.mark('spots', (0, 0, 2.9), PI)
def linde33(k, p, s=1.):
    """Junge Linde mit runder Krone"""
    with k.at(p, k.R(0, 6), s): k.tube(0x5f4c3a, [(0, 0, 0), (.02, .35, 0), (0, .7, .01)], [.07, .05, .04], 6); k.blob(0x7fa548, (0, .95, 0), (.34, .38, .34), 1, .13); k.blob(0x94b858, (.08, 1.15, .05), (.2, .2, .2), 1, .13)
# ====================================================================== Wohnhäuser
def fhome_33_0(k):                                                      # Siedlerhaus: Bohlenbau mit Reetdach, Räucherfass, Kiefer
    bod(k, 2.85, 2.85, HEIDE); holzhaus33(k, (-.1, 0, -.45), 1.45, .85, 1.35, 1.0, 0, 2, 0., None, 4, .22, .2, .2); pfl(k, (-.1, 0, .6), .4, .7, FST, FST3, .3); kiefer(k, (1.08, 0, -.95), .95); hering(k, (.85, 0, .2)); stp(k, (-1.15, 0, -.2), 3, 3, .6, .08, PI / 2); findling(k, (.75, 0, .95), 1.2); heide(k, (-.75, 0, 1.0)); bruder33(k, (.35, 0, .8), .4); pal33(k, (.55, 1.22), (1.25, .8), .45, .05); fahne33(k, (-1.15, 0, .7), 1.25, .4, .32); k.mark('smoke', (-.1, 1.95, -.6))
def fhome_33_0_b(k):                                                    # Fischerkate: First quer, Reetdach tief herab, umgedrehtes Boot, Netz, Heringsfässer
    bod(k, 2.85, 2.85, mix(HEIDE, SANDB, .5))
    with k.at((0, 0, -.5)):
        bohlen33(k, (0, 0, 0), 1.9, .72, 1.05); rf(k, REET, (0, .72, 0), 1.9, 1.05, .95, .24, 0, 5, .32, KANTE, HB2, .2, HB2)
        for e in (1, -1):
            with k.at((0, .72, 0), e * PI / 2): k.add([(-.55, 0, .96), (.55, 0, .96), (0, .93, .96)], [(0, 1, 2)], HB3, jit=.03); luke33(k, (0, .22, .965), .15, .18)
        tuer33(k, (-.35, .02, .565), .3, .46); luke33(k, (.35, .34, .555), .18, .2); k.mark('smoke', (.3, 1.75, 0))
    chim33(k, (.55, 1.25, -.6), .5, .2)
    with k.at((.75, .0, .75), .5): V = [(math.cos(i / 6 * PI) * r, math.sin(i / 6 * PI) * r * .95, z) for z, r in ((-.52, .04), (-.25, .21), (.1, .24), (.5, .05)) for i in range(7)]; k.add(V, [(j * 7 + i, j * 7 + i + 1, j * 7 + i + 8, j * 7 + i + 7)[::-1] for j in range(3) for i in range(6)], HB3, jit=.1); k.tube(T, [(0, .05, -.53), (0, .22, -.25), (0, .25, .1), (0, .06, .52)], .022, 4, 't')
    net(k, (-.85, 0, .75), .75, .55, .25, 0xc9b07a, T); hering(k, (1.15, 0, .05)); hering(k, (-1.2, 0, .1), .9); findling(k, (.15, 0, 1.15)); kiefer(k, (-1.18, 0, -1.05), .8); heide(k, (-.2, 0, 1.0), 4)
def fhome_33_0_c(k):                                                    # Hof mit zwei Dächern: Wohnkate und Kornspeicher auf Findlingen, Flechtzaun, Garben
    bod(k, 2.85, 2.85, HEIDE); holzhaus33(k, (-.6, 0, -.45), 1.15, .75, 1.35, .8, 0, 1, 0., KANTE, 4, .18, .18, .18, wappen=False, fenster=False); luke33(k, (-.6, 1.0, .29), .15, .17); [findling(k, (.72 + x * .38, .06, -.6 + z * .4), .75) for x in (1, -1) for z in (1, -1)]
    with k.at((.72, .18, -.6)): bohlen33(k, (0, 0, 0), .85, .75, .9, 0, HB3, .06); giebel33h(k, (0, .75, 0), .87, .6, .94, 0, True); rf(k, REET, (0, .75, 0), .9, .85, .62, .16, PI / 2, 3, .3, None, HB2, .14); tuer33(k, (0, .1, .48), .26, .42); k.beam(HB3, (0, -.16, .95), (0, .1, .5), .24, .04, 0)
    [garbe(k, (x, 0, z), 1.1) for x, z in ((1.12, .35), (.95, .55), (1.2, .62))]; zaun22(k, (-1.25, 1.1), (-.35, 1.22)); beet(k, (-.75, 0, .75), .7, .35, 4, 0, (0x7fae4a, 0x9a5a92, 0x5f9440, 0xe8b93a), FST3); bruder33(k, (.2, 0, .55), .6); hering(k, (.18, 0, -.05), .85); kiefer(k, (-.05, 0, -1.2), .7); fahne33(k, (1.2, 0, 1.05), 1.2, .38, .3); k.mark('smoke', (-.6, 1.7, -.6))
def fhome_33_1(k):                                                      # Giebelhaus: Backstein mit Pfeilergiebel, Beischlag, Heringsfässer
    bod(k, 2.9, 2.9, mix(HEIDE, HOFP, .4)); haus33(k, (-.2, 0, -.45), 1.45, 1.1, 1.55, 1.15, 0, 5, 1, 2, 0., tw_=.32, th=.52, rows=5, fenster=2, laden=False); pfl(k, (-.2, 0, .75), .9, .8, FST, FST3, .34); [bx(k, FST3, (-.2 + e * .42, 0, .5), (.1, .3, .36)) for e in (1, -1)]; [bx(k, HB2, (-.2 + e * .6, .2, .47), (.22, .04, .2)) for e in (1, -1)]
    schuppen33(k, (1.0, 0, -.55), .85, .62, .55, -PI / 2, ZDG, .4, None); ziegelstapel(k, (1.0, 0, -.6), .5, 3, .25, PI / 2); hering(k, (.85, 0, .3)); hering(k, (1.12, 0, .42), .85); chim33(k, (.15, 1.65, -.85), .55, .2); linde33(k, (1.05, 0, .95), .7); beet(k, (-1.05, 0, .85), .55, .35, 3, 0, (0x9a5a92, 0x7fae4a, 0xe8b93a, 0x5f9440), FST3); bruder33(k, (.4, 0, .85), .2); fahne33(k, (-1.22, 0, .45), 1.35, .4, .32)
def fhome_33_1_b(k):                                                    # Haus mit Vorlaube: unten Backstein, oben Bohlenstock auf Holzpfosten, Kornsäcke unter der Laube
    bod(k, 2.9, 2.9, mix(HEIDE, HOFP, .4))
    with k.at((-.1, 0, -.5)):
        ziegel33(k, (0, 0, 0), 1.7, .9, 1.3); tor33(k, (-.35, .02, .652), .32, .54, 0); fen33(k, (.35, .3, .652), .26, .42); [fen33(k, (e * .852, .3, 0), .24, .42, e * PI / 2) for e in (1, -1)]; [(bx(k, HB2, (x, .06, 1.02), (.1, .86, .1)), bx(k, FST, (x, 0, 1.02), (.18, .08, .18)), k.beam(HB2, (x, .66, 1.02), (x + (.2 if x < 0 else -.2), .92, 1.02), .05, .05, 0)) for x in (-.75, 0, .75)]
        with k.at((0, .92, .2)): bx(k, HB2, (0, 0, 0), (1.82, .08, 1.76), ohne=()); bohlen33(k, (0, .08, 0), 1.7, .55, 1.62, 0, HB3, .02); [luke33(k, (x, .22, .845), .18, .24) for x in (-.5, 0, .5)]; [luke33(k, (e * .885, .22, 0), .17, .22, e * PI / 2) for e in (1, -1)]; giebel33h(k, (0, .63, 0), 1.72, 1.1, 1.66); rf(k, ZDG, (0, .63, 0), 1.62, 1.7, 1.14, .14, PI / 2, 5, .25, TRAUF, HB2, .14, 0x6a2e22)
    [sck(k, (x, 0, .3), 1.1) for x in (.1, .35, .55)]; chim33(k, (.3, 2.1, -.95), .5, .2); ritter33(k, (-.5, 0, 1.0), .3, .95); hering(k, (1.1, 0, .35)); linde33(k, (1.12, 0, -.55), .6); beet(k, (.75, 0, 1.05), .7, .35, 4, 0, (0x7fae4a, 0x9a5a92, 0x5f9440, 0xe8b93a), FST3); fahne33(k, (-1.22, 0, .75), 1.3, .4, .32)
def fhome_33_1_c(k):                                                    # Handwerkerhof: breites Haus mit First quer, Ziegelofen, Schwebegiebel, Holzlager
    bod(k, 2.9, 2.9, mix(HEIDE, HOFP, .4))
    with k.at((-.15, 0, -.55)):
        ziegel33(k, (0, 0, 0), 2.05, .95, 1.2); fries33(k, 2.05, 1.2, .79); rf(k, ZDG, (0, .95, 0), 1.8, 1.2, 1.05, .1, 0, 5, .24, TRAUF, None, 0., 0x6a2e22); tor33(k, (0, .02, .602), .34, .52); [fen33(k, (x, .28, .602), .25, .42) for x in (-.66, .66)]
        for e in (1, -1):
            with k.at((e * .955, .95, 0), e * PI / 2): giebel33(k, (0, 0, 0), 1.22, 1.05, 5, .13, ZR, True, 0)
            fen33(k, (e * 1.027, .28, 0), .24, .42, e * PI / 2)
        with k.at((0, .95, .3)): giebel33(k, (0, 0, .3), .74, .68, 3, .12, ZR, True, 1, False, False); rf(k, ZDG, (0, .0, 0), .58, .72, .66, .04, PI / 2, 3, .24, None, None, 0., 0x6a2e22)
    with k.at((.95, 0, .5)): lat(k, [(.34, 0), (.34, .3), (.24, .5), (.1, .62), (.1, .8)], [ZR2, ZR, ZR, ZR3], 8, ph=PI / 8, cap=HBD); spitz33(k, HBD, (0, .06, .325), .22, .26); spitz33(k, 0xff9a3c, (0, .07, .33), .14, .18, 'g'); k.mark('smoke', (0, .9, 0)); k.mark('fire', (0, .1, .3))
    ziegelstapel(k, (.35, 0, .95), .5, 4, .26, .1); ziegelstapel(k, (-.35, 0, .85), .4, 2, .26, -.2); chim33(k, (.45, 1.4, -.85), .55, .2); bruder33(k, (.55, 0, .5), .9, 0x8d6a4a); stp(k, (-1.1, 0, .55), 3, 3, .6, .08, .2); kiefer(k, (1.2, 0, -1.1), .75); fahne33(k, (-1.22, 0, 1.0), 1.2, .38, .3)
def fhome_33_2(k):                                                      # Kaufmannshaus: drei Stockwerke, hoher Staffelgiebel mit sieben Achsen, Rautenbänder, Beischlag mit Treppe
    bod(k, 2.95, 2.95, HOFP); pfl(k, (0, 0, .95), 2.5, .85, FST, FST3, .38); haus33(k, (-.12, 0, -.45), 1.6, 2.05, 1.65, 1.35, 0, 7, 3, 3, -.45, tw_=.32, th=.54, rows=5, fenster=2, hinten=True, wappen=False); [k.add([(e * .5 + .25, .06, .75), (e * .5 + .25, .34, .75), (e * .5 + .25, .34, .4), (e * .5 + .25, .06, .4)], [(0, 1, 2, 3), (3, 2, 1, 0)], FST3) for e in (1, -1)]; bx(k, FST2, (.25, 0, .58), (1.05, .1, .4)); [k.ball(FST3, (.25 + e * .5, .38, .74), .06, 0) for e in (1, -1)]
    with k.at((1.0, 0, -.6)): ziegel33(k, (0, 0, 0), .62, .95, 1.15); pf(k, ZDG, (0, .95, 0), .56, 1.12, .45, .06, 0, 3, .24, None, None); fen33(k, (0, .3, .577), .24, .42)
    chim33(k, (.3, 2.7, -.95), .65, .2); bruder33(k, (.55, 0, 1.05), 2.6); bernstein(k, (.05, .1, .6), .7); hering(k, (1.1, 0, .25), .9); linde33(k, (1.18, 0, .85), .62); fahne33(k, (-1.25, 0, .6), 1.6, .42, .34); lampost(k, (-.95, 0, 1.15), .7, IRON, 1.)
def fhome_33_2_b(k):                                                    # Eckhaus: First quer, achteckiger Eckturm, Bogengang für den Markt, Zwerchgiebel
    bod(k, 2.95, 2.95, HOFP); pfl(k, (0, 0, .95), 2.5, .85, FST, FST3, .38)
    with k.at((.08, 0, -.45)):
        w, d, h = 2.0, 1.4, 1.65; ziegel33(k, (0, 0, 0), w, h, d); fries33(k, w, d, h - .15); arkade33(k, (.2, .02, d / 2 + .002), 1.5, .78, 3); muster33(k, 1.6, .84, .99, d / 2 + .003, 10); [fen33(k, (x, .98, d / 2 + .003), .26, .46) for x in (-.3, .2, .7)]; [fen33(k, (w / 2 + .003, y, u), .24, .46, PI / 2) for y in (.3, .98) for u in (-.35, .3)]; [fen33(k, (x, .98, -d / 2 - .003), .24, .46, PI) for x in (-.5, 0, .5)]
        rf(k, ZDG, (0, h, 0), w - .25, d, 1.15, .1, 0, 5, .24, TRAUF, None, 0., 0x6a2e22)
        for e in (1, -1):
            with k.at((e * (w / 2 - .07), h, 0), e * PI / 2): giebel33(k, (0, 0, 0), d + .02, 1.15, 5, .14, ZR, True, 1)
        with k.at((.25, h, .3)): giebel33(k, (0, -.02, d / 2 - .26), .8, .85, 5, .12, ZR, True, 1, False, False); rf(k, ZDG, (0, 0, 0), .72, .78, .82, .04, PI / 2, 3, .22, None, None, 0., 0x6a2e22)
        rturm33(k, (-w / 2, 0, d / 2), .33, 2.45, 1.05, 8, fahne=True); tor33(k, (-w / 2, .02, d / 2 + .31), .2, .44, 0, T, gew=1)
    chim33(k, (.75, 2.3, -.8), .6, .2); [bx(k, HB2, (.55 + x, 0, .62), (.06, .28, .28)) for x in (-.38, .38)]; bx(k, HB3, (.55, .27, .62), (.95, .05, .34)); [(ballen(k, (.3 + i * .24, .32, .62), .55, (0xe9dcc0, 0xb23a34, 0x3c639a)[i], T)) for i in range(3)]; awn(k, (.55, .86, .36), 1.05, .45, .16, 5); bruder33(k, (.55, 0, 1.0), PI, 0xb23a34); linde33(k, (-.45, 0, 1.0), .55); hering(k, (1.22, 0, .55), .85)
def fhome_33_2_c(k):                                                    # Speicherpaar: zwei schmale hohe Giebel mit Ladeluken und Aufzug, Durchgang, Säcke
    bod(k, 2.95, 2.95, HOFP); pfl(k, (0, 0, .95), 2.5, .85, FST, FST3, .38); haus33(k, (-.68, 0, -.5), 1.05, 2.15, 1.5, 1.1, 0, 5, 3, 2, 0., tw_=.3, th=.52, rows=4, wappen=False, fenster=0); haus33(k, (.55, 0, -.6), 1.2, 1.7, 1.3, 1.15, 0, 5, 2, 2, 0., tw_=.44, th=.58, rows=5, wappen=False, c=mix(ZR, ZR3, .55), fenster=0)
    [(pl(k, T, (-.68, y, .26), (.24, .3, .03)), qd(k, HBD, (-.68, y + .02, .292), (.02, .26))) for y in (1.02,)]; k.beam(HB2, (-.68, 2.62, .15), (-.68, 2.62, .72), .07, .07, 0); k.rod(ROPE, (-.68, 2.6, .66), (-.68, 1.0, .66), .012, 3); sck(k, (-.68, .72, .66), 1.0); schild33(k, (.55, .86, .07), .2)
    [sck(k, (x, 0, z), 1.1) for x, z in ((-1.1, .55), (-.95, .72), (-.25, .5))]; karre(k, (.7, 0, .75), .2, (0xd2b98a, 0xc4a878)); bruder33(k, (-.45, 0, 1.0), -.4); hering(k, (1.2, 0, .35)); chim33(k, (.85, 2.15, -1.0), .55, .18); fahne33(k, (1.24, 0, .85), 1.45, .4, .32); linde33(k, (-1.2, 0, 1.0), .5)
# ====================================================================== Volksbau
def uniq_33(k):                                                         # Ordensburg nach Art der Marienburg: vier hohe Flügel um den Hof, Hauptturm, Kapelle mit Chor, Wehrgang, Dansker auf Spitzbogen im Wasser
    bod(k, 4.45, 4.45, mix(HEIDE, HOFP, .55)); [k.add([(-1.68 + math.cos(i / 12 * TAU) * a * (1 + .08 * math.sin(i * 2.3)), y, .85 + math.sin(i / 12 * TAU) * b * (1 + .06 * math.cos(i * 1.7))) for i in range(12)], [tuple(range(12))[::-1]], c, jit=0) for a, b, y, c in ((.66, 1.38, .022, 0x8a7d5c), (.57, 1.26, .034, 0x4a87a0), (.3, .8, .042, 0x67a3b8))]; [findling(k, (-1.68 + math.cos(a) * .62, 0, .85 + math.sin(a) * 1.32), .7) for a in (.5, 1.1, 1.7, 2.5, 3.7, 4.4)]
    with k.at((.42, 0, -.62)):
        w, b, h, rh = 2.75, .82, 1.72, .92; x = w / 2 - b / 2                    # Flügelbreite b, Hof in der Mitte
        for e in (1, -1):
            with k.at((e * x, 0, 0)):
                ziegel33(k, (0, 0, 0), b, h, w, 0, .26, ZR, 26); fries33(k, b, w, h - .16); dach33(k, b, w - .16, h, rh, ZDG, .07, 5, TRAUF, .25); [giebel33(k, (0, h, w / 2 - .07), b + .02, rh, 5, .14, ZR, True, 1, False, False)]
                with k.at((0, 0, 0), PI): giebel33(k, (0, h, w / 2 - .07), b + .02, rh, 5, .14, ZR, True, 0, False, False)
                muster33(k, b * .9, .3, .78, w / 2 + .003, 2); [fen33(k, (q * .19, .75, -w / 2 - .003), .2, .6, PI) for q in (1, -1)]; [fen33(k, (q * .19, .88, w / 2 + .003), .2, .56) for q in (1, -1)]; [fen33(k, (e * (b / 2 + .003), 1.0, u), .24, .5, e * PI / 2) for u in (-1.0, -.5, 0, .5, 1.0)]; [fen33(k, (e * (b / 2 + .003), .42, u), .18, .32, e * PI / 2, False) for u in (-.75, -.25, .25, .75)]; [arkade33(k, (-e * (b / 2 + .002), y, 0), 1.05, .62, 3, -e * PI / 2) for y in (.05, .8)]
        l = w - 2 * b
        for e in (1, -1):
            with k.at((0, 0, e * x)):
                ziegel33(k, (0, 0, 0), l, h - .1, b, 0, .26, ZR, 10); fries33(k, l, b, h - .26); rf(k, ZDG, (0, h - .1, 0), l, b, rh - .08, .07, 0, 5, .25, TRAUF, None, 0., 0x6a2e22); [arkade33(k, (0, y, -e * (b / 2 + .002)), 1.05, .62, 3, PI if e > 0 else 0) for y in (.05, .8)]
        with k.at((0, 0, w / 2)): tor33(k, (0, .02, .002), .46, .78, 0, HB2, gew=3); schild33(k, (0, 1.12, .02), .3); [fen33(k, (q * .4, 1.02, .003), .18, .38, 0, False) for q in (1, -1)]; [strebe33(k, (q * .5, 0, 0), .95) for q in (1, -1)]
        pfl(k, (0, 0, 0), 1.0, 1.0, FST, FST3, .3); brunnen33(k, (0, 0, 0), .62)
        with k.at((-x, 0, -x)): ziegel33(k, (0, 0, 0), .98, 3.1, .98, 0, .3, ZR, 18); turm_ob33(k, .98, 1.9, 3.35, 1.25)                      # Hauptturm
        for a in (-PI / 2, PI):
            with k.at((-x, 0, -x), a): (muster33(k, .9, .4, 1.1, .494, 3), [blende33(k, (u, 1.2, .494), .2, .5) for u in (-.25, .25)])
        with k.at((x + .05, 0, 1.3)):                                     # Kapelle: hoher Chor vorn rechts
            lat(k, [(.5, 0), (.48, .22)], FST, 8, ph=PI / 8); lat(k, [(.44, .22), (.44, 1.55), (.48, 1.6), (.48, 1.68)], [ZR, KALK, ZR3], 8, ph=PI / 8, cap=False); [fen33(k, (math.sin(a) * .408, .5, math.cos(a) * .408), .24, .88, a) for a in (0, PI / 4, -PI / 4, PI / 2, -PI / 2)]; [strebe33(k, (math.sin(a) * .43, 0, math.cos(a) * .43), 1.5, a, .09, .16) for a in (PI / 8, -PI / 8, 3 * PI / 8, -3 * PI / 8)]; helm33(k, (0, 1.68, 0), .92, .8, 8, 3, .05, True)
    bruecke33(k, (-.95, .5), (-1.52, .5), 1.02, .4, 1)                                     # Dansker
    with k.at((-1.72, 0, .5)):
        for x in (1, -1):
            for z in (1, -1): bx(k, FST, (x * .32, 0, z * .32), (.3, .16, .3)); bx(k, ZR, (x * .32, .16, z * .32), (.22, .86, .22), ohne=())
        for a in range(4):
            with k.at((0, 0, 0), a * PI / 2): k.add([(-.21, .55, .43), (0, .9, .43), (.21, .55, .43), (.21, 1.02, .43), (-.21, 1.02, .43)], [(0, 1, 4), (1, 3, 4), (1, 2, 3)], ZR3, jit=.03)
        with k.at((0, 1.0, 0)): bx(k, ZR, (0, 0, 0), (.86, 1.15, .86), ohne=()); fries33(k, .86, .86, .98, .09); [blende33(k, (math.sin(a) * .433 + math.cos(a) * u, .22, math.cos(a) * .433 - math.sin(a) * u), .17, .62, a) for a in (0, PI / 2, PI, -PI / 2) for u in (-.24, 0, .24)]; helm33(k, (0, 1.17, 0), .86, .95, 4, 4, .1, fahne=True)
    mauer33(k, (-.75, 1.98), (.1, 1.98), .62, .28, True, False); mauer33(k, (.95, 1.98), (2.05, 1.98), .62, .28, True, False); [(bx(k, FST, (x, 0, 1.98), (.3, .2, .36)), bx(k, ZR, (x, .2, 1.98), (.26, .75, .32)), k.cone(ZDG[0], (x, .95, 1.98), .24, .34, 4, ph=PI / 4)) for x in (.18, .88)]
    [fahne33(k, (x, 0, 1.6), 1.6, .44, .34, r) for x, r in ((-.55, .01), (1.75, PI))]; ritter33(k, (.3, 0, 1.55), .2, .95); ritter33(k, (.78, 0, 1.5), -.2, .95); kiefer(k, (-1.65, 0, -1.65), 1.0); kiefer(k, (-1.95, 0, -1.05), .75); k.mark('spots', (.53, 0, 2.15), PI)
def turm_ob33(k, w, y, h, helm):
    """Oberteil des Hauptturms ab Höhe y: hohe Blenden, Friese, Zinnen, Spitzhelm"""
    for a in range(4):
        with k.at((0, 0, 0), a * PI / 2): [fen33(k, (u, y + .12, w / 2 + .003), .22, h - y - .55, 0, False, True) for u in (-.27, .27)]
    fries33(k, w, w, h - .32, .1); W = w + .14; bx(k, ZR, (0, h - .17, 0), (W, .22, W), ohne=()); zinnen33(k, W, W, h + .05, ZR, .17, .17, .1); bx(k, FST2, (0, h + .03, 0), (W - .18, .03, W - .18)); bx(k, ZR, (0, h + .04, 0), (W * .7, .28, W * .7)); helm33(k, (0, h + .32, 0), W * .7, helm, 4, 4, .07, True)
# ====================================================================== Truppenbauten
def quintane(k, p, ry=0):
    """Stechpuppe: drehbarer Arm mit Schild und Sandsack auf einem Pfosten"""
    with k.at(p, ry): findling(k, (.1, 0, 0), .9); findling(k, (-.1, 0, .02), .8); k.rod(HB2, (0, 0, 0), (0, .85, 0), .045, 6); k.beam(HB, (-.42, .86, 0), (.42, .86, 0), .07, .06, 0); schild33(k, (-.36, .72, .02), .32); schild33(k, (-.36, .72, -.02), .32, PI); k.rod(ROPE, (.38, .84, 0), (.38, .6, 0), .012, 3); k.ball(LEIN, (.38, .52, 0), (.085, .12, .085), 1); k.cone(HB2, (0, .89, 0), .05, .1, 5)
def puppe33(k, p, ry=0): x, y, z = p; k.rod(HB2, p, (x, y + .5, z), .035, 5); k.beam(HB2, (x - .2, y + .42, z), (x + .2, y + .42, z), .05, .05, 0); lat(k, [(.09, .2), (.12, .32), (.08, .5)], [0xd9bc72, T], 7, p); k.ball(0xd9bc72, (x, y + .58, z), .075, 0); lat(k, [(.08, .6), (.05, .69)], IRON, 7, p)
def scheibe33(k, p, ry=0, s=1.):
    with k.at(p, ry, s): [k.beam(HB2, (e * .34, 0, .05), (e * .08, 1.05, -.03), .06, .06, 0) for e in (1, -1)]; k.beam(HB2, (0, 0, -.4), (0, .9, -.05), .05, .05, 0); k.cyl(0xd9bc72, (0, .58, -.02), .34, .1, 12, 1., (PI / 2, 0, 0)); [disc(k, c, (0, .58, .085 + i * .006), r, 12) for i, (c, r) in enumerate(((KREIDE, .3), (T, .22), (KREIDE, .13), (SG, .06)))]
def vogelstange(k, p, h=2.5):
    """Hohe Stange mit hölzernem Papagei als Ziel der Armbrustschützen"""
    x, y, z = p; findling(k, (x + .1, y, z), .9); findling(k, (x - .08, y, z + .07), .8); k.rod(HB3, p, (x, y + h, z), .04, 6, .6); [k.rod(HB2, (x, y + h * q, z), (x + (.12 if i % 2 else -.12), y + h * q + .02, z), .014, 4) for i, q in enumerate((.25, .38, .5, .62, .75))]; k.blob(T, (x, y + h + .1, z), (.07, .1, .14), 0, 0, 't'); k.ball(BERN, (x, y + h + .22, z + .1), .05, 0); [k.add([(x + e * .04, y + h + .14, z + .04), (x + e * .3, y + h + .24, z - .02), (x + e * .04, y + h + .04, z - .1)], [(0, 1, 2), (2, 1, 0)], BERN if e > 0 else 0xb23a34, jit=0) for e in (1, -1)]
def n33_barracks_0(k):                                                  # Heerlager: Bohlenhaus, Zelt, Stechpuppe, Spießgestelle, Palisade
    bod(k, 4.45, 4.45, HEIDE); holzhaus33(k, (-.45, 0, -1.05), 1.85, .95, 1.7, 1.25, 0, 2, 0., KANTE, 5, .22, .24, .22); pal33(k, (-2.0, -.3), (-1.75, -1.95), .85); pal33(k, (.9, -2.05), (2.0, -1.8), .85); pal33(k, (2.0, -1.8), (2.05, -.7), .85); quintane(k, (1.1, 0, .85), -.25); [puppe33(k, (x, 0, z)) for x, z in ((-1.35, 1.35), (-.75, 1.7))]
    with k.at((1.25, 0, -.85), -.2): lat(k, [(.52, 0), (.52, .5), (.02, 1.2)], [KREIDE, T], 8, ph=PI / 8, cap=False); [qd(k, HBD, (0, 0, .485), (.26, .5))]; k.ball(GOLD, (0, 1.24, 0), .05, 0)
    lanzen22(k, (-1.75, 0, .55), PI / 2 - .3, 5, .9); stand_(k, (1.75, 0, .2), -PI / 2 + .3, .8, 'sword', 4, HB2); ritter33(k, (.2, 0, .75), .5); bruder33(k, (.45, 0, 1.3), -2.4); [fahne33(k, (x, 0, z), 1.85, .5, .4, r) for x, z, r in ((-1.95, 1.0, .01), (2.0, 1.45, PI))]; kiefer(k, (.55, 0, -1.85), 1.); k.mark('smoke', (-.45, 2.2, -1.3)); k.mark('spots', (0, 0, 1.6), PI)
def n33_barracks_1(k):                                                  # Zeughaus des Ordens: breiter Schaugiebel mit zwei Toren, Remterflügel, Kanone, Stechbahn
    bod(k, 4.45, 4.45, HOFP); pfl(k, (0, 0, .85), 3.7, 1.9, FST, FST3, .44); haus33(k, (-.75, 0, -.95), 2.2, 1.5, 1.95, 1.65, 0, 7, 2, 4, 0., tw_=.5, th=.62, rows=6, fenster=2)
    with k.at((1.12, 0, -1.15)): ziegel33(k, (0, 0, 0), 1.55, 1.05, 1.4); fries33(k, 1.55, 1.4, .89); rf(k, ZDG, (0, 1.05, 0), 1.38, 1.4, 1.1, .1, 0, 5, .24, TRAUF, None, 0., 0x6a2e22); [fen33(k, (x, .3, .703), .26, .46) for x in (-.1, .45)]; [fen33(k, (x, .3, -.703), .26, .46, PI) for x in (-.3, .4)]; fen33(k, (.778, .3, 0), .26, .46, PI / 2); strebe33(k, (.18, 0, .7), .85); [k.st.append(k.st[-1] @ Mx.Translation((.71, 1.05, 0)) @ Mx.Rotation(PI / 2, 4, 'Y')), giebel33(k, (0, 0, 0), 1.44, 1.1, 5, .13, ZR, True, 1), k.st.pop()]
    [behang33(k, (-.75 + e * .78, 1.12, .04), .24, .62) for e in (1, -1)]; kanone22(k, (1.45, 0, .45), -.4, 1.1); [k.ball(IRON, (1.0 + (i % 2) * .13, .07 + (i // 2) * .1, .4), .065, 0) for i in range(3)]; lanzen22(k, (-1.95, 0, .6), PI / 2 - .2, 5, .9); quintane(k, (1.35, 0, 1.55), -.4); [ritter33(k, (x, 0, .45), 0) for x in (-1.2, -.3)]; [fahne33(k, (x, 0, 1.35), 1.95, .5, .4, r) for x, r in ((-2.0, .01), (.35, PI))]; k.mark('spots', (-.4, 0, 1.7), PI)
def n33_range_0(k):                                                     # Schießplatz der Armbrustbrüder: offener Stand, Strohscheiben, Vogelstange
    bod(k, 4.45, 4.45, HEIDE); schuppen33(k, (-.95, 0, -1.2), 2.0, .95, 1.05, 0, REET, .85); stand_(k, (-1.0, 0, -1.15), 0, 1.2, 'bow', 4, HB2); [scheibe33(k, (x, 0, -1.45), 0, 1.05) for x in (.75, 1.6)]; pal33(k, (.35, -1.95), (2.0, -1.9), 1.05); vogelstange(k, (1.6, 0, .55), 2.6); zaun22(k, (.2, .4), (1.2, .4)); hayb(k, (-1.95, 0, .2), .3); hayb(k, (-1.8, 0, .55), -.2); bruder33(k, (.7, 0, .95), PI); ritter33(k, (-.3, 0, .35), .5); hering(k, (-1.3, 0, .15)); [findling(k, q, s) for q, s in (((-1.6, 0, 1.4), 1.3), ((1.9, 0, 1.3), 1.))]; heide(k, (-1.1, 0, 1.65)); heide(k, (1.5, 0, 1.6)); kiefer(k, (-2.0, 0, -.6), 1.1); [fahne33(k, (x, 0, z), 1.8, .48, .4, r) for x, z, r in ((-2.0, 1.0, .01), (2.05, 1.05, PI))]; k.mark('spots', (0, 0, 1.7), PI)
def n33_range_1(k):                                                     # Schützenhof: Backsteinhalle mit Spitzbogengang, Schießwand mit Blenden, Vogelstange
    bod(k, 4.45, 4.45, HOFP); pfl(k, (-.55, 0, .45), 2.7, 1.3, FST, FST3, .42)
    with k.at((-.8, 0, -1.05)):
        ziegel33(k, (0, 0, 0), 2.45, 1.45, 1.6); fries33(k, 2.45, 1.6, 1.29); arkade33(k, (-.2, .03, .802), 1.8, .8, 4); fen33(k, (.96, .32, .803), .26, .5); muster33(k, 2.3, .88, 1.24, .803, 7); rf(k, ZDG, (0, 1.45, 0), 2.2, 1.6, 1.3, .1, 0, 6, .24, TRAUF, None, 0., 0x6a2e22)
        for e in (1, -1):
            with k.at((e * 1.155, 1.45, 0), e * PI / 2): giebel33(k, (0, 0, 0), 1.64, 1.3, 7, .13)
            fen33(k, (e * 1.228, .5, 0), .28, .56, e * PI / 2)
        [fen33(k, (x, .5, -.803), .26, .52, PI) for x in (-.7, 0, .7)]; k.st.append(k.st[-1] @ Mx.Translation((.2, 1.43, .45))); giebel33(k, (0, 0, .34), .86, .8, 5, .12, ZR, True, 1, False, False); rf(k, ZDG, (0, 0, 0), .74, .8, .78, .04, PI / 2, 3, .22, None, None, 0., 0x6a2e22); k.st.pop()
    mauer33(k, (.62, -1.85), (2.1, -1.85), 1.25, .3); [scheibe33(k, (x, 0, -1.45), 0, 1.) for x in (1.0, 1.7)]; vogelstange(k, (1.75, 0, .6), 2.7); stand_(k, (1.1, 0, .75), -.3, .9, 'bow', 4, HB2); ritter33(k, (-.7, 0, .75), .4); bruder33(k, (.45, 0, .5), 1.6); bruder33(k, (.75, 0, 1.4), 2.8, 0x8d8f92); hering(k, (-1.75, 0, .7)); linde33(k, (-1.6, 0, 1.45), .9); [fahne33(k, (x, 0, z), 1.9, .5, .4, r) for x, z, r in ((-2.05, .95, .01), (2.05, -.35, PI))]; k.mark('spots', (0, 0, 1.75), PI)
def n33_stable_0(k):                                                    # Rossstall: langer Bohlenbau mit Boxen unter Reet, Koppel
    bod(k, 4.45, 4.45, HEIDE)
    with k.at((-.15, 0, -1.15)):
        feldstein(k, 3.2, .16, 1.3); bx(k, mix(HB, HBD, .3), (0, .16, 0), (3.05, .84, 1.15)); boxen(k, (0, .1, .6), 4, 2.9, .74, (0x3a2a20, None, 0x8a5a34, 0xd8cbb4), HB2, HB3, HBD); rf(k, REET, (0, 1.13, 0), 3.0, 1.3, .9, .13, 0, 5, .3, KANTE, HB2, .2, HB2); [bx(k, HB2, (0, .98, e * .62), (3.05, .14, .09)) for e in (1, -1)]; [k.beam(HB2, (x, 1.98, s * .16), (x, 2.22, -s * .05), .04, .04, 0) for x in (-1.3, -.65, 0, .65, 1.3) for s in (1, -1)]
        for e in (1, -1):
            with k.at((0, 1.0, 0), e * PI / 2): k.add([(-.64, 0, 1.53), (.64, 0, 1.53), (0, .99, 1.53)], [(0, 1, 2)], HB2, jit=.03); schild33(k, (0, .34, 1.55), .24)
        [luke33(k, (x, .45, -.6), .2, .22, PI) for x in (-.9, 0, .9)]
    zaun22(k, (-2.0, .4), (-2.0, 1.75)); zaun22(k, (-2.0, 1.75), (-.65, 1.95)); nag(k, (-1.25, 0, 1.0), .6, 0x8a5a34, 1.05, False); nag(k, (1.2, 0, .75), -.9, 0x3a2a20, 1.05); bruder33(k, (.65, 0, .85), 1.4); hayb(k, (1.85, 0, -.15), .2); hayb(k, (1.8, 0, .2), -.1); bx(k, HB2, (.2, 0, 1.65), (.8, .2, .3)); bx(k, 0x5aa6c4, (.2, .19, 1.65), (.7, .02, .2)); fahne33(k, (2.05, 0, 1.2), 1.8, .48, .4, PI); findling(k, (1.55, 0, 1.75), 1.2); k.mark('spots', (.5, 0, 2.0), PI)
def n33_stable_1(k):                                                    # Marstall und Karwan: Backsteinbau mit Boxenreihe, Giebelhaus am Kopf, Wagen
    bod(k, 4.45, 4.45, HOFP); pfl(k, (-.2, 0, .3), 3.4, 1.2, FST, FST3, .44); haus33(k, (1.1, 0, -1.0), 1.4, 1.35, 1.85, 1.35, 0, 5, 2, 2, 0., tw_=.42, th=.56, rows=5, fenster=2)
    with k.at((-.85, 0, -1.15)):
        ziegel33(k, (0, 0, 0), 2.55, 1.1, 1.4, 0, .14); fries33(k, 2.55, 1.4, .95); boxen(k, (0, .06, .705), 4, 2.4, .72, (0x5a3c26, 0xd8cbb4, None, 0x2f2620), HB2, HB3, HBD); rf(k, ZDG, (0, 1.1, 0), 2.35, 1.4, 1.1, .12, 0, 5, .26, TRAUF, None, 0., 0x6a2e22); [fen33(k, (x, .4, -.703), .24, .42, PI) for x in (-.8, 0, .8)]
        with k.at((-1.2, 1.1, 0), -PI / 2): giebel33(k, (0, 0, 0), 1.44, 1.1, 5, .13)
        fen33(k, (-1.278, .4, 0), .28, .5, -PI / 2)
    nag(k, (.2, 0, .85), -1., 0x2f2620, 1.05); ritter33(k, (-.35, 0, .75), 1.3); karre(k, (-1.4, 0, 1.1), .3, (0xd9bc72, 0xc9a85c)); hayb(k, (1.85, 0, .55), .1); hayb(k, (1.6, 0, .85), .3); brunnen33(k, (1.35, 0, 1.55), .6); [fahne33(k, (x, 0, z), 1.9, .5, .4, r) for x, z, r in ((-2.05, .3, .01), (.55, 1.5, PI))]; k.mark('spots', (0, 0, 2.05), PI)
def stand33(k, p, ry=0, art='fisch', w=1.1):
    """Marktstand mit Streifendach: Fisch, Bernstein, Tuch"""
    with k.at(p, ry):
        [k.rod(HB2, (x * w / 2, 0, z), (x * w / 2, .95 if z < 0 else .74, z), .03, 5) for x in (1, -1) for z in (-.3, .3)]; awn(k, (0, .97, -.34), w + .16, .72, .24, 6); bx(k, HB3, (0, .3, .05), (w - .06, .05, .46)); bx(k, HB, (0, 0, .05), (w - .16, .3, .36))
        for i in range(4):
            x = -w / 2 + w * (i + .5) / 4
            if art == 'fisch': [k.beam(mix(0xa9bcc6, 0xe2e8ea, k.R()), (x + q * .06, .37, -.08), (x + q * .05, .37, .16), .05, .03, 0) for q in (-1, 0, 1)]
            elif art == 'tuch': bx(k, (T, 0xb23a34, 0xe9dcc0, T)[i], (x, .35, .05), (.17, .1 + .06 * (i % 2), .3))
            else: bx(k, HB2, (x, .35, .05), (.18, .05, .3)); [k.rock(mix(BERN, 0xd9761c, k.R()), (x + q * .045, .41, .05 + r * .08), .045, 5) for q in (1, -1) for r in (1, -1)]
def roland33(k, p, h=1.0):
    """Roland: steinerner Ritter mit Schwert auf hohem Sockel, Zeichen der Marktfreiheit"""
    with k.at(p): lat(k, [(.34, 0), (.34, .1), (.24, .1), (.2, .5), (.26, .56)], [FST, FST2, FST3], 8, ph=PI / 8, cap=FST3)
    x, y, z = p
    with k.at((x, y + .56, z), 0, 1.45): lat(k, [(.075, 0), (.09, .03), (.07, .2), (.1, .3), (.05, .37)], FST3, 7); k.ball(FST3, (0, .42, 0), .055, 1); lat(k, [(.06, .43), (.03, .49)], GOLD, 7); swd(k, (.11, .02, .09), 0, 0, .4); schild33(k, (-.03, .22, .1), .13)
def n33_market_0(k):                                                    # Fischer- und Bernsteinmarkt am Speicher
    bod(k, 4.45, 4.45, mix(HEIDE, SANDB, .3)); pfl(k, (0, 0, .2), 2.4, 2.0, FST, FST3, .42); holzhaus33(k, (1.05, 0, -1.3), 1.35, .9, 1.3, .95, 0, 1, 0., KANTE, 4, .2, .2, .2, fenster=False); stand33(k, (-1.15, 0, -1.25), .12, 'fisch'); stand33(k, (-1.55, 0, .4), PI / 2 - .2, 'bernstein'); stand33(k, (1.55, 0, .55), -PI / 2 + .2, 'tuch'); [hering(k, (x, 0, z), s) for x, z, s in ((-.35, -1.45, 1.), (-.1, -1.25, .9), (-1.95, -.75, 1.))]; net(k, (-.95, 0, 1.75), .8, .55, .1, 0xc9b07a, T); bernstein(k, (-.95, 0, .85), .9); karre(k, (1.1, 0, 1.6), .3, (0xc9d2d4, 0xa9bcc6)); bruder33(k, (-.8, 0, -.45), PI); bruder33(k, (.6, 0, .55), 1.5, 0xb23a34); bruder33(k, (-.6, 0, .4), -1.3, 0x6a8a5a); kiefer(k, (-1.9, 0, -1.8), 1.1); [fahne33(k, (x, 0, z), 1.85, .48, .4, r) for x, z, r in ((-2.05, 1.2, .01), (2.05, -.3, PI))]; k.mark('spots', (0, 0, 1.75), PI)
def n33_market_1(k):                                                    # Rathaus der Hansestadt: Schauwand mit Windöffnungen und Türmchen, Laubengang, Roland davor
    bod(k, 4.45, 4.45, HOFP); pfl(k, (0, 0, .8), 3.8, 2.0, FST, FST3, .44)
    with k.at((0, 0, -1.1)):
        w, d, h = 3.3, 1.55, 1.55; z = d / 2 + .003; ziegel33(k, (0, 0, 0), w, h, d); arkade33(k, (0, .03, z), 3.1, .78, 6); muster33(k, 3.2, .84, 1.0, z, 18); [fen33(k, (x, 1.03, z), .28, .42, 0, True, True) for x in (-1.25, -.75, -.25, .25, .75, 1.25)]; rf(k, ZDG, (0, h, -.08), w - .3, d - .2, 1.15, .1, 0, 5, .25, TRAUF, None, 0., 0x6a2e22); [fen33(k, (x, .55, -z), .28, .6, PI) for x in (-1.1, -.4, .4, 1.1)]; [fen33(k, (e * 1.653, .55, 0), .28, .6, e * PI / 2) for e in (1, -1)]
        for e in (1, -1):
            with k.at((e * (w / 2 - .08), h, -.08), e * PI / 2): giebel33(k, (0, 0, 0), d - .14, 1.15, 5, .13)
        fries33(k, w, d, h - .06, .09); bx(k, ZR, (0, h, d / 2 - .07), (w, .75, .13)); m = 3                       # Schauwand
        for i in range(m):
            with k.at((-w / 2 + w * (i + .5) / m, h + .75, d / 2 - .07)): giebel33(k, (0, 0, 0), w / m * .98, .55, 5, .13, ZR, True, 0, i == 1)
            for e in (1, -1):
                with k.at((-w / 2 + w * (i + .5) / m, h + .42, d / 2 - .07), 0 if e > 0 else PI): disc(k, SG, (0, 0, .068), .27, 12); disc(k, KALK, (0, 0, .072), .235, 12); [disc(k, 0x8fc4e0 if e > 0 else HBD, (math.sin(a) * .13, math.cos(a) * .13, .076), .075, 6) for a in [j / 6 * TAU for j in range(6)]]; disc(k, SG, (0, 0, .078), .05, 6)
        for i in range(m + 1): x = -w / 2 + w * i / m; lat(k, [(.13, 0), (.11, .1), (.11, 1.3), (.15, 1.36), (.15, 1.42)], [ZR3, ZR, ZR3, ZR3], 8, (x, h - .3, d / 2 - .04), ph=PI / 8); cf(k, ZDG, (x, h + 1.12, d / 2 - .04), .19, .62, 8, 3, lambda i, j: j == 0, PI / 8, None, 1); k.ball(GOLD, (x, h + 1.77, d / 2 - .04), .045, 0)
    roland33(k, (0, 0, 1.2)); stand33(k, (-1.5, 0, .75), .3, 'bernstein'); stand33(k, (1.5, 0, .75), -.3, 'tuch'); bruder33(k, (-.75, 0, .55), 2.8); bruder33(k, (.85, 0, 1.55), -.6, 0xb23a34); ritter33(k, (.55, 0, .35), 0); hering(k, (-1.2, 0, 1.55)); hering(k, (-1.42, 0, 1.75), .9); [fahne33(k, (x, 0, 1.4), 1.8, .46, .38, r) for x, r in ((-2.0, .01), (2.0, PI))]; k.mark('spots', (0, 0, 1.95), PI)
def grab33(k, p, s=1.): x, y, z = p; bx(k, FST3, (x, y, z), (.2 * s, .07, .1)); balkenkreuz(k, (x, y + .06, z), .36 * s, 0, FST2); balkenkreuz(k, (x, y + .06, z), .36 * s, PI, FST2)
def n33_temple_0(k):                                                    # Holzkirche der Siedler: hoher Bohlenbau, gestaffeltes Reetdach, freier Glockenturm
    bod(k, 4.45, 4.45, HEIDE); pfl(k, (.25, 0, .95), .55, 1.6, FST, FST3, .3)
    with k.at((.25, 0, -.75)):
        bohlen33(k, (0, 0, 0), 1.5, 1.0, 2.0, 0, HB); giebel33h(k, (0, 1.0, 0), 1.52, 1.5, 2.08, 0, False); rf(k, REET, (0, 1.0, 0), 2.0, 1.5, 1.55, .24, PI / 2, 6, .32, KANTE, HB2, .2, HB2); [k.beam(HB3, (s * .2, 2.42, 1.2), (-s * .12, 2.78, 1.2), .05, .05, 0) for s in (1, -1)]; tuer33(k, (0, .02, 1.04), .38, .6); disc(k, HB2, (0, 1.5, 1.065), .24, 10); disc(k, GLOW, (0, 1.5, 1.07), .18, 10, 'g'); qd(k, HB2, (0, 1.32, 1.075), (.03, .36)); qd(k, HB2, (0, 1.485, 1.075), (.36, .03)); [behang33(k, (e * .5, 1.02, 1.05), .22, .6) for e in (1, -1)]; [luke33(k, (e * .78, .45, z), .16, .3, e * PI / 2) for e in (1, -1) for z in (-.55, .1, .7)]; luke33(k, (0, .45, -1.03), .2, .34, PI)
        k.st.append(k.st[-1] @ Mx.Translation((0, 2.35, -.25))); bx(k, HB2, (0, 0, 0), (.36, .5, .36)); [qd(k, HBD, (0, .2, .184), (.18, .22))]; cf(k, REET, (0, .5, 0), .36, .85, 4, 3, lambda i, j: j == 0, PI / 4, HB2, 1); kreuz(k, (0, 1.33, 0), 1., IRON); k.st.pop()
    with k.at((-1.45, 0, .1)):
        [(findling(k, (x * .4, .02, z * .4), 1.), k.beam(HB2, (x * .4, .08, z * .4), (x * .24, 1.35, z * .24), .1, .1, 0)) for x in (1, -1) for z in (1, -1)]; [(k.beam(HB, (-e * .36, .3, q * .34), (e * .28, 1.1, q * .28), .06, .05, 0)) for e in (1, -1) for q in (1, -1)]; bx(k, HB, (0, 1.32, 0), (.72, .08, .72)); lat(k, [(.18, .85), (.14, .97), (.1, 1.18), (.03, 1.27)], [BRONZE, 0xd9a24a, BRONZE], 8, cap=BRONZE); cf(k, REET, (0, 1.4, 0), .64, .75, 4, 4, lambda i, j: j == 0, PI / 4, HB2, 1)
    [grab33(k, (x, 0, z)) for x, z in ((1.55, .1), (1.8, .6), (1.5, .95))]; pal33(k, (1.95, -1.9), (2.1, -.5), .7); kiefer(k, (-1.75, 0, -1.4), 1.35); kiefer(k, (1.65, 0, -1.2), 1.1); ritter33(k, (.75, 0, .85), .3); bruder33(k, (-.3, 0, 1.1), 2.6, 0x8d8f92); heide(k, (1.2, 0, 1.6)); heide(k, (-1.1, 0, 1.3)); findling(k, (-.8, 0, 1.65), 1.2); fahne33(k, (1.95, 0, 1.35), 1.75, .46, .38, PI); k.mark('spots', (.25, 0, 1.9), PI)
def n33_temple_1(k):                                                    # Marienkirche: hohes Backsteinschiff mit Strebepfeilern, Schaugiebel, Westturm mit spitzem Helm, Chor
    bod(k, 4.45, 4.45, mix(HEIDE, HOFP, .6)); pfl(k, (.15, 0, 1.45), 2.4, 1.3, FST, FST3, .4)
    with k.at((.45, 0, -.55)):
        w, d, h = 1.75, 2.35, 1.75; ziegel33(k, (0, 0, 0), w, h, d, 0, .2); fries33(k, w, d, h - .14); dach33(k, w - .02, d - .16, h, 1.55, ZDG, .1, 6, TRAUF, .25); giebel33(k, (0, h, d / 2 - .07), w + .02, 1.55, 7, .14, ZR, True, 2, True, False); tor33(k, (0, .02, d / 2 + .002), .46, .78, gew=3); schild33(k, (0, 1.12, d / 2 + .015), .22); [fen33(k, (e * .58, .4, d / 2 + .003), .28, .95) for e in (1, -1)]
        for e in (1, -1): [fen33(k, (e * (w / 2 + .002), .4, u), .3, 1.05, e * PI / 2) for u in (-.72, 0, .72)]; [strebe33(k, (e * w / 2, 0, u), 1.6, e * PI / 2, .13, .22) for u in (-1.08, -.36, .36, 1.08)]
        with k.at((0, h, -d / 2 + .07), PI): giebel33(k, (0, 0, 0), w + .02, 1.55, 7, .14, ZR, True, 0, False, False)
        with k.at((0, 0, -d / 2 - .1)): lat(k, [(.62, 0), (.6, .2)], FST, 8, ph=PI / 8); lat(k, [(.55, .2), (.55, 1.25), (.6, 1.32)], [ZR, KALK], 8, ph=PI / 8, cap=False); [fen33(k, (math.sin(a) * .512, .4, math.cos(a) * .512), .24, .72, a) for a in (PI, 3 * PI / 4, -3 * PI / 4)]; helm33(k, (0, 1.32, 0), 1.16, .7, 8, 3, .05)
        [k.st.append(k.st[-1] @ Mx.Translation((0, h + 1.5, -.2))), lat(k, [(.13, 0), (.13, .4), (.17, .44)], [ZR, KALK], 6), cf(k, (KUPF, KUPF2, tint(KUPF, 1.1), .3, .03, 0.), (0, .44, 0), .2, .8, 6, 3, None, 0., None, 1), kreuz(k, (0, 1.22, 0), .8, GOLD), k.st.pop()]
    turm33(k, (-1.05, 0, .05), 1.05, 3.0, 1.6, 0, 'helm', 2, True, True, eck=True, rows=6)
    [grab33(k, (x, 0, z)) for x, z in ((1.85, .85), (1.7, 1.3))]; linde33(k, (-1.7, 0, 1.35), 1.0); kiefer(k, (-1.65, 0, -1.55), 1.2); [ritter33(k, (x, 0, 1.15), r) for x, r in ((-.05, .2), (.95, -.2))]; fahne33(k, (2.0, 0, 1.7), 1.75, .46, .38, PI); beet(k, (-1.0, 0, 1.7), .8, .4, 4, 0, (KREIDE, 0x9a5a92, 0xe8b93a, 0x7fae4a), FST3); k.mark('spots', (.45, 0, 2.1), PI)
def n33_siege_0(k):                                                     # Geschützgießerei: Schmelzofen, offene Halle, große Steinbüchse, Blide
    bod(k, 4.45, 4.45, HOFP); schuppen33(k, (-.85, 0, -1.25), 2.2, 1.0, 1.15, 0, ZDG, .9, TRAUF)
    with k.at((1.1, 0, -1.2)): ziegel33(k, (0, 0, 0), 1.1, 1.0, 1.1, 0, .2); fries33(k, 1.1, 1.1, .88); lat(k, [(.5, 1.03), (.24, 1.6), (.2, 2.3), (.26, 2.36), (.26, 2.46)], [ZR2, ZR, ZR3, SG], 8, ph=PI / 8, cap=HBD); spitzp(k, SG, (0, .02, .55), .56, .66, .04); spitz33(k, 0x2b1f16, (0, .05, .595), .44, .56); spitz33(k, 0xff9a3c, (0, .06, .6), .3, .38, 'g'); [blende33(k, (e * .553, .3, 0), .3, .52, e * PI / 2) for e in (1, -1)]; k.mark('smoke', (0, 2.55, 0)); k.mark('fire', (0, .2, .6))
    k.rod(BRONZE, (-1.6, .34, -1.2), (-.4, .34, -1.2), .13, 9, .8); [bx(k, HB2, (x, 0, -1.2), (.14, .24, .42)) for x in (-1.35, -.65)]
    with k.at((.95, 0, .45), -.35): bx(k, HB2, (0, 0, 0), (.5, .16, 1.25)); [bx(k, HB, (e * .2, .14, .05), (.1, .2, .9)) for e in (1, -1)]; k.rod(IRON, (0, .32, -.5), (0, .4, .1), .1, 9); k.rod(IRON, (0, .37, .0), (0, .5, .72), .2, 10); [k.rod(GOLD if j == 1 else IRON, (0, .37 + q * .13, q * .72), (0, .37 + q * .13 + .01, q * .72 + .05), .225, 10) for j, q in enumerate((.1, .5, .93))]; k.cyl(HBD, (0, .502, .725), .13, .01, 10, 1., (PI / 2 - .18, 0, 0))
    [k.ball(FST3, (1.7 + (i % 2) * .22, .11 + (i // 2) * .17, 1.05 + (i // 2) * .05), .12, 1) for i in range(3)]; onager(k, (-1.15, 0, .75), .25, .95); brt(k, (1.55, 0, 1.75), 3, .4, .9, .1); bruder33(k, (.3, 0, .15), .8, 0x8d6a4a); ritter33(k, (.35, 0, 1.15), .4); [fahne33(k, (x, 0, z), 1.85, .48, .4, r) for x, z, r in ((-2.05, -.2, .01), (2.05, -.35, PI))]; k.mark('spots', (.1, 0, 1.65), PI)
# ====================================================================== kleine Bauten
def n33_tower_0(k):                                                     # Wartturm: hölzerne Plattform auf Findlingssockel, Reethaube, Signalfeuer, Spitzpfähle
    bod(k, 2.85, 2.85, HEIDE)
    with k.at((0, 0, -.15)):
        feldstein(k, 1.3, .7, 1.3, 5); feldstein(k, 1.42, .3, 1.42, 5); tuer33(k, (-.2, .02, .715), .28, .48); [k.beam(HB2, (x * .5, .7, z * .5), (x * .44, 1.85, z * .44), .11, .11, 0) for x in (1, -1) for z in (1, -1)]
        for a in range(4):
            with k.at((0, 0, 0), a * PI / 2): [k.beam(HB, (e * .48, .78, .5), (-e * .43, 1.78, .45), .06, .05, 0) for e in (1, -1)]; [pl(k, mix(HB, k.pick((HB3, HB2)), k.R()), (u, 1.92, .66), (.17, .34, .04)) for u in (-.6, -.4, -.2, 0, .2, .4, .6)]; pl(k, T, (0, 2.02, .695), (1.42, .09, .02))
        bx(k, HB2, (0, 1.82, 0), (1.42, .1, 1.42), ohne=()); [bx(k, HB2, (x * .58, 1.92, z * .58), (.09, .85, .09)) for x in (1, -1) for z in (1, -1)]; schild33(k, (0, 2.1, .72), .28); wf(k, REET, (0, 2.75, 0), 1.35, 1.35, .95, .18, 0, 4, .32, lambda u, j, i: j == 0, HB2); fz33(k, (0, 3.62, 0))
    ladder(k, (.5, 0, 1.0), (.38, 1.9, .6)); k.rod(IRON, (-1.0, 0, .8), (-1.0, .75, .8), .03, 5); lat(k, [(.06, .73), (.16, .95)], IRON, 7, (-1.0, 0, .8), cap=EMBER); k.mark('fire', (-1.0, .97, .8)); [k.rod(HB3, (x, 0, z), (x * 1.18, .42, z * 1.12), .04, 5, .15) for x, z in ((1.05, .55), (1.1, .2), (1.1, -.15), (-1.1, -.2), (-1.1, .15))]; kiefer(k, (1.05, 0, -1.0), .95); findling(k, (.95, 0, 1.0), 1.1); k.mark('spots', (0, 0, 1.25), PI)
def fz33(k, p, h=.42): x, y, z = p; k.rod(IRON, p, (x, y + h, z), .016, 4); k.add([(x, y + h - .02, z), (x + .32, y + h - .11, z), (x, y + h - .22, z)], [(0, 1, 2), (2, 1, 0)], T, 't', jit=0)
def n33_tower_1(k):                                                     # Bergfried: quadratischer Backsteinturm mit Rauten, Blenden, Zinnenkranz und Helm
    bod(k, 2.85, 2.85, mix(HEIDE, HOFP, .6)); turm33(k, (0, 0, -.1), 1.45, 2.75, 1.25, 0, 'beides', 2, True, False, True, tor=.42, rows=5); [strebe33(k, (e * .725, 0, -.1 + g * .5), 1.3, e * PI / 2, .16, .2) for e in (1, -1) for g in (1, -1)]; [behang33(k, (e * .48, 1.02, .645), .2, .5) for e in (1, -1)]; [fahne33(k, (x, 0, .9), 1.45, .4, .34, r) for x, r in ((-1.2, .01), (1.2, PI))]; ritter33(k, (.45, 0, .85), 0); hering(k, (-1.1, 0, .35), .9); k.mark('spots', (0, 0, 1.25), PI)
def n33_arms_0(k):                                                      # Harnischkammer: Backsteinschmiede mit Vordach, Amboss, Topfhelme auf der Stange
    bod(k, 2.85, 2.85, HOFP); haus33(k, (-.4, 0, -.55), 1.3, 1.05, 1.35, 1.0, 0, 5, 1, 2, .0, tw_=.34, th=.52, rows=4, fenster=2)
    with k.at((.75, 0, -.5)): [bx(k, HB2, (.5, 0, z), (.09, .85, .09)) for z in (-.45, .5)]; pf(k, ZDG, (.12, .85, 0), 1.0, 1.15, .35, .08, PI / 2, 3, .26, None, HB2)
    with k.at((.78, 0, -.8)): bx(k, ZR, (0, 0, 0), (.6, .5, .5)); bx(k, ZR3, (0, .5, 0), (.66, .06, .56)); [k.ball(EMBER, (x, .57, .02), .07, 0, m='g') for x in (-.1, .05, .16)]; lat(k, [(.3, .8), (.13, 1.15), (.13, 1.9), (.18, 1.95), (.18, 2.03)], [ZR2, ZR, KALK, SG], 4, (0, 0, -.08), ph=PI / 4, cap=HBD); k.mark('smoke', (0, 2.1, -.08)); k.mark('fire', (0, .58, .05))
    anvil(k, (.7, 0, .1), .3); bruder33(k, (.42, 0, .25), 1.2, 0x8d6a4a); k.rod(HB2, (-1.0, .62, .6), (-.35, .62, .75), .03, 5); [k.rod(HB2, (x, 0, z), (x, .65, z), .03, 5) for x, z in ((-1.0, .6), (-.35, .75))]; [(lat(k, [(.08, .58), (.085, .74), (.06, .77)], 0xb8bec4, 7, (x, 0, z)), qd(k, HBD, (x, .69, z + .087), (.1, .018))) for x, z in ((-.88, .63), (-.68, .675), (-.48, .72))]; [schild33(k, (x, .3, z), .24, .2) for x, z in ((-.85, .66), (-.5, .74))]; stand_(k, (.95, 0, .75), -.4, .7, 'sword', 4, HB2); hering(k, (1.15, 0, .3), .9); fahne33(k, (-1.22, 0, .15), 1.4, .4, .34); k.mark('spots', (.1, 0, 1.2), PI)
def n33_know_0(k):                                                      # Domschule mit Sternwarte: Backsteinhaus, achteckiger Turm mit Ringkugel, Lesepult im Kräutergarten
    bod(k, 2.85, 2.85, mix(HEIDE, HOFP, .5)); haus33(k, (-.4, 0, -.5), 1.3, 1.5, 1.4, 1.1, 0, 5, 2, 2, 0., tw_=.32, th=.5, rows=4, fenster=2); rturm33(k, (.72, 0, -.45), .42, 1.95, None, 8, True)
    with k.at((.72, 1.98, -.45)):
        lat(k, [(.12, 0), (.05, .1), (.05, .3)], HB2, 6)
        for q, (rx, rz) in enumerate(((0, 0), (PI / 2, 0), (0, PI / 2 + .4))):
            with k.at((0, .56, 0), 0, 1, rx, rz): k.tube((GOLD, BRONZE, GOLD)[q], [(math.cos(i / 12 * TAU) * .28, 0, math.sin(i / 12 * TAU) * .28) for i in range(13)], .02, 4)
        k.ball(BERN, (0, .56, 0), .08, 1); k.rod(IRON, (-.12, .24, 0), (.12, .88, 0), .012, 4)
    with k.at((.65, 0, .75), -.4): bx(k, HB2, (0, 0, 0), (.08, .42, .08)); book(k, (0, .46, .02), 1.2)
    ritter33(k, (.35, 0, .6), .6, 1.05, False); beet(k, (-.75, 0, .95), .75, .4, 4, 0, (0x9a5a92, 0x7fae4a, KREIDE, 0x5f9440), FST3); lampost(k, (1.2, 0, .25), .7, IRON, 1.); linde33(k, (1.1, 0, 1.05), .55); fahne33(k, (-1.22, 0, .4), 1.4, .4, .34); behang33(k, (.72, 1.0, -.04), .18, .42); k.mark('spots', (0, 0, 1.25), PI)
def n33_castle_0(k):                                                    # Grenzburg des Ordens: Vierflügelburg mit Ecktürmen, Hauptturm, Torhaus, Graben mit Pfahlbrücke, Parcham
    bod(k, 6.0, 6.0, mix(HEIDE, HOFP, .5)); pfl(k, (0, 0, 0), 2.6, 2.6, FST, FST3, .44)
    with k.at((0, 0, -.15)):
        a = 2.2; [mauer33(k, p, q, 1.25, .42, True) for p, q in (((-a, -a), (a, -a)), ((a, -a), (a, a)), ((-a, a), (-a, -a)))]; [mauer33(k, (e * .62, a) if e > 0 else (-a, a), (a, a) if e > 0 else (-.62, a), 1.25, .42, True) for e in (1, -1)]
        [turm33(k, (x * a, 0, z * a), .95, 2.0, .95, 0, 'helm', 2, z > 0, fahne=(x > 0 and z > 0), rows=4) for x in (1, -1) for z in (1, -1)]; ziegel33(k, (0, 0, a), 1.3, 1.6, .85, 0, .22); k.st.append(k.st[-1] @ Mx.Translation((0, 0, a))); fries33(k, 1.3, .85, 1.45); k.st.pop(); rf(k, ZDG, (0, 1.6, a), .72, 1.28, 1.05, .08, PI / 2, 4, .25, TRAUF, None, 0., 0x6a2e22); giebel33(k, (0, 1.6, a + .36), 1.32, 1.05, 5, .14, ZR, True, 1, False, False); giebel33(k, (0, 1.6, a - .36), 1.32, 1.05, 5, .14, ZR, True, 0, False); tor33(k, (0, .02, a + .426), .6, .9, 0, HB2, gew=3); schild33(k, (0, 1.24, a + .45), .3); [fen33(k, (e * .47, .85, a + .428), .18, .42, 0, False) for e in (1, -1)]; [behang33(k, (e * 1.4, 1.2, a + .23), .26, .7) for e in (1, -1)]
        with k.at((-.35, 0, -.95)): turm33(k, (-.75, 0, 0), 1.2, 3.2, 1.35, 0, 'beides', 2, True, True, rows=5)                       # Hauptturm und Konventshaus
        haus33(k, (.75, 0, -.95), 1.6, 1.5, 1.7, 1.35, 0, 5, 2, 2, 0., tw_=.36, th=.56, rows=5, fenster=2)
    brunnen33(k, (-.75, 0, .75), .8); schuppen33(k, (1.45, 0, .75), .9, .7, .6, -PI / 2, ZDG, .45, None); hayb(k, (1.5, 0, .75), 1.6); [ritter33(k, (x, 0, 2.62), 0) for x in (-.5, .5)]; bruder33(k, (.4, 0, .9), 1.)
    [fahne33(k, (x, 0, 2.7), 1.9, .5, .4, r) for x, r in ((-1.0, .01), (1.0, PI))]; [k.rod(HB3, (x, 0, 2.75), (x * 1.04, .4, 2.92), .045, 5, .15) for x in (-2.6, -2.35, -2.1, -1.85, -1.6, 1.6, 1.85, 2.1, 2.35, 2.6)]; k.mark('spots', (0, 0, 2.95), PI)
def n33_store_0(k):                                                     # Kornspeicher: zwei schmale Speicherhäuser mit Ladeluken und Kranbalken, Fässer, Säcke
    bod(k, 4.35, 2.85, HOFP); pfl(k, (0, 0, .85), 3.9, .95, FST, FST3, .42)
    for x, w, h, s, n in ((-1.35, 1.1, 1.3, 2, 5), (-.15, 1.15, 1.6, 2, 5)):
        haus33(k, (x, 0, -.45), w, h, 1.5, 1.05, 0, n, s, 2, 0., tw_=.4, th=.54, rows=4, wappen=False, fenster=0, c=ZR if x < -1 else mix(ZR, ZR3, .55)); k.beam(HB2, (x, h + .72, .2), (x, h + .72, .78), .07, .07, 0); k.rod(ROPE, (x, h + .7, .72), (x, .95, .72), .012, 3); pl(k, T, (x, h - .62, .31), (.22, .3, .03))
    sck(k, (-1.35, .66, .72), 1.05); crt(k, (-.15, .64, .72), .28); schuppen33(k, (1.3, 0, -.55), 1.45, .95, 1.1, 0, ZDG, .8, TRAUF); [fass(k, (x, 0, z), 1.05) for x, z in ((.95, -.55), (1.3, -.6), (1.65, -.55))]; [sck(k, (1.05 + i * .24, 0, -.1), 1.1) for i in range(3)]; [hering(k, (x, 0, z)) for x, z in ((1.75, .55), (1.95, .8), (1.55, .85))]; karre(k, (.65, 0, .75), .3, (0xd2b98a, 0xc4a878)); bruder33(k, (-.75, 0, .85), 1.2); bernstein(k, (-1.85, 0, .85), 1.); fahne33(k, (-2.05, 0, .55), 1.5, .42, .34); k.mark('spots', (0, 0, 1.2), PI)
def n33_wood_0(k):                                                      # Holzhof: Sägebock, Flößerstämme, Bohlenschuppen, Teermeiler
    bod(k, 4.35, 2.85, HEIDE); schuppen33(k, (-1.05, 0, -.6), 1.7, .95, 1.05, 0, REET, .85); brt(k, (-1.4, 0, -.6), 5, .5, 1.0, 0); brt(k, (-.75, 0, -.6), 3, .5, 1.0, 0); stp(k, (.75, 0, -.8), 3, 4, 1.3, .11, 0, 0x8a5a3e)
    with k.at((.65, 0, .5)): [(k.beam(HB2, (x - .14, 0, z), (x + .1, .5, 0), .06, .06, 0), k.beam(HB2, (x + .14, 0, z), (x - .1, .5, 0), .06, .06, 0)) for x in (-.4, .4) for z in (-.16, .16)]; lg(k, (0, .5, 0), 1.35, .12, 0); k.beam(STEEL, (0, .58, -.5), (0, .72, .5), .012, .09, 0); [k.rod(HB2, (0, .52 + q * .14, q * .5), (0, .82 + q * .1, q * .5), .025, 4) for q in (1, -1)]
    bruder33(k, (.62, 0, 1.12), PI, 0x8d6a4a); bruder33(k, (.62, 0, -.08), 0)
    with k.at((1.65, 0, .3)): lat(k, [(.42, 0), (.38, .3), (.2, .55), (.07, .62)], [0x4a4038, 0x3a322c, 0x2f2823], 9, cap=EMBER); [k.rod(HB2, (math.sin(a) * .42, 0, math.cos(a) * .42), (math.sin(a) * .1, .66, math.cos(a) * .1), .025, 4) for a in (0, 1.3, 2.6, 3.9, 5.2)]; k.mark('smoke', (0, .7, 0))
    [lat(k, [(.12, 0), (.1, .16)], HB3, 8, (x, 0, z), cap=CUT) for x, z in ((-.35, .75), (-1.55, .85))]; axe(k, (-.35, .16, .75), .3, .3, .5); fass(k, (1.95, 0, -.35), .95); kiefer(k, (1.9, 0, -1.05), 1.1); kiefer(k, (-2.0, 0, -1.1), 1.2); fahne33(k, (-2.0, 0, .75), 1.45, .42, .34); heide(k, (-1.0, 0, 1.1)); k.mark('spots', (0, 0, 1.25), PI)
def n33_stone_0(k):                                                     # Ziegelei und Findlingsplatz: Brennofen mit Glut, Lehmgrube, Trockengestell, Ziegelstapel
    bod(k, 4.35, 2.85, mix(HEIDE, SANDB, .5))
    with k.at((-1.2, 0, -.55)): ziegel33(k, (0, 0, 0), 1.4, .75, 1.15, 0, .16); lat(k, [(.78, .75), (.55, 1.05), (.2, 1.15), (.2, 1.75), (.26, 1.8), (.26, 1.88)], [ZR2, ZR, ZR, KALK, SG], 8, ph=PI / 8, cap=HBD); [(spitzp(k, ZR3, (x, .02, .575), .42, .56, .04), spitz33(k, 0x2b1f16, (x, .04, .618), .32, .46), spitz33(k, 0xff9a3c, (x, .05, .622), .22, .3, 'g')) for x in (-.36, .36)]; k.mark('smoke', (0, 1.95, 0)); k.mark('fire', (.36, .15, .65))
    schuppen33(k, (.45, 0, -.7), 1.3, .8, .75, 0, ZDG, .5, TRAUF); [bx(k, mix(ZR3, KALK2, .35), (.02 + i * .215, .1 + j * .2, -.7), (.17, .08, .5)) for i in range(5) for j in range(3)]; [bx(k, HB3, (.45, .06 + j * .2, -.7), (1.15, .03, .56)) for j in range(3)]
    k.add([(1.55 + math.cos(i / 9 * TAU) * .5, .03, .5 + math.sin(i / 9 * TAU) * .42) for i in range(9)], [tuple(range(9))[::-1]], 0x9a6a48); [k.rock(0xa8714a, (1.55 + math.cos(a) * .52, 0, .5 + math.sin(a) * .44), (.16, .12, .14), 7) for a in (0, .8, 1.5, 3.4, 4.2, 5, 5.7)]; k.cone(0xb07a50, (1.5, .02, .45), .24, .24, 7)
    ziegelstapel(k, (-.35, 0, .75), .75, 5, .32, .1); ziegelstapel(k, (.55, 0, .65), .6, 3, .32, -.15); [k.rock(mix(FST, FST3, k.R()), p, d, 9) for p, d in (((1.65, 0, -.85), (.36, .34, .32)), ((2.0, 0, -.45), (.22, .2, .2)), ((-1.95, 0, .55), (.25, .22, .22)))]; karre(k, (-1.15, 0, .75), .3, (ZR, ZR3)); bruder33(k, (.98, 0, .3), 1.4, 0x8d6a4a); bruder33(k, (.08, 0, .3), 1.); fahne33(k, (2.05, 0, 1.0), 1.45, .42, .34, PI); k.mark('spots', (0, 0, 1.25), PI)
def n33_harbor_0(k):                                                    # Krantor: zwei runde Backsteintürme, dazwischen das hölzerne Kranhaus, Kai, Kogge am Steg
    see(k)
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, HOFP); pfl(k, (0, 0, .4), 4.0, 1.7, FST, FST3, .44)
    bx(k, FST, (0, -.45, -.25), (4.35, .65, 1.05)); [bx(k, FST2, (x, -.4, .29), (.16, .55, .06)) for x in (-1.9, -1.2, -.5, .5, 1.2, 1.9)]
    with k.at((-.55, 0, -1.35)):
        for e in (1, -1):
            lat(k, [(.56, 0), (.54, .22)], FST, 10, (e * .78, 0, 0)); lat(k, [(.5, .22), (.5, 1.5), (.55, 1.58), (.55, 1.7)], [ZR, KALK, ZR3], 10, (e * .78, 0, 0), cap=ZR2)
            for a in (0, .63, -.63, PI, PI / 2 * e):
                with k.at((e * .78 + math.sin(a) * .482, 0, math.cos(a) * .482), a): blende33(k, (0, .85, .004), .17, .55); raute33(k, 0, .55, .1, .004)
            cf(k, ZDG, (e * .78, 1.7, 0), .64, .95, 10, 4, lambda i, j: j == 1, 0., None, 1); k.ball(GOLD, (e * .78, 2.67, 0), .05, 0)
        bohlen33(k, (0, .75, 0), .95, 1.75, 1.15, 0, HB2, .02); bohlen33(k, (0, 1.75, .28), .98, .8, 1.35, 0, HB, .02); giebel33h(k, (0, 2.55, .22), 1.0, .8, 1.55, 0, True); rf(k, ZDG, (0, 2.55, .22), 1.5, .95, .82, .13, PI / 2, 4, .26, TRAUF, HB2, .14, 0x6a2e22); k.beam(HB2, (0, 2.45, .8), (0, 2.45, 1.85), .13, .13, 0); k.beam(HB2, (0, 2.0, .95), (0, 2.4, 1.5), .07, .07, 0); k.rod(ROPE, (0, 2.45, 1.75), (0, .95, 1.75), .014, 3); crt(k, (0, .66, 1.75), .34); luke33(k, (0, 1.98, .99), .3, .32); bx(k, HBD, (0, 0, 0), (.5, .72, .8))
    haus33(k, (1.45, 0, -1.6), 1.2, 1.15, 1.4, 1.05, 0, 5, 1, 2, 0., tw_=.34, th=.52, rows=4, wappen=False, fenster=2); steg(k, 1.35, .7, .2, 2.0, y=.2, st=.2); hering(k, (.6, .2, -.2)); hering(k, (.85, .2, -.05), .9); [fass(k, (x, .2, z), .9) for x, z in ((-1.75, -.05), (-1.5, .05))]; sck(k, (-1.2, .2, .05), 1.1); net(k, (2.0, .2, -.35), .6, .5, -PI / 2, 0xc9b07a, T); bruder33(k, (.2, .2, -.25), -.5); ritter33(k, (1.2, .2, .1), .4); fahne33(k, (2.05, .0, -1.0), 1.7, .46, .38, PI)
    with k.at((.15, -.3, 1.25), .12):                                  # Schute mit Ladung
        P = [(-.28, -.5), (-.34, .1), (-.2, .62), (0, .8), (.2, .62), (.34, .1), (.28, -.5)]; n = 7; k.add([(x * .75, .0, z * .9) for x, z in P] + [(x, .36 + (.1 if abs(z) > .55 else 0), z) for x, z in P], [(i, (i + 1) % n, n + (i + 1) % n, n + i)[::-1] for i in range(n)] + [tuple(range(n))], HB); k.add([(x * .92, .24, z * .92) for x, z in P], [tuple(range(n))[::-1]], HB3); k.tube(T, [(x * 1.02, .37 + (.1 if abs(z) > .55 else 0), z * 1.02) for x, z in P + P[:1]], .03, 4, 't'); fass(k, (0, .24, -.15), .8); sck(k, (.02, .24, .3), 1.)
    k.mark('spots', (0, 0, -.35), PI)
# ====================================================================== Mauern und Tor
def n33_walls_c(k):                                                     # Mauerturm: Backsteinpfeiler auf Findlingen, Blenden, Ziegelhelm
    k.ao = .6; k.aos = .5; feldstein(k, .74, .24, .74, 3); bx(k, ZR, (0, .24, 0), (.64, 1.02, .64), ohne=(0,))
    for a in range(4):
        with k.at((0, 0, 0), a * PI / 2): blende33(k, (0, .62, .323), .24, .5); raute33(k, 0, .43, .12, .323)
    bx(k, KALK, (0, 1.2, 0), (.67, .06, .67)); bx(k, ZR3, (0, 1.26, 0), (.74, .1, .74), ohne=()); cf(k, ZDG, (0, 1.36, 0), .54, .5, 4, 2, lambda i, j: j == 0, PI / 4, None, 2); k.ball(GOLD, (0, 1.88, 0), .045, 0)
def n33_walls_a(k):                                                     # Mauerstück: Findlinge, Ziegel mit Blenden, Zinnen beidseitig gedeckt
    k.ao = .6; k.aos = .35
    with k.at((.375, 0, 0)):
        feldstein(k, .75, .22, .44, 3); bx(k, ZR, (0, .22, 0), (.75, .68, .36), ohne=(0,)); bx(k, ZR3, (0, .88, 0), (.75, .06, .44), ohne=())
        for e in (1, -1):
            with k.at((0, 0, 0), 0 if e > 0 else PI): [blende33(k, (x, .34, .183), .19, .46) for x in (-.19, .19)]; [qd(k, c, (x, y, .184), (.1, .04)) for x, y, c in ((0, .4, SG), (-.02, .7, ZR3), (.33, .52, ZR2))]; [(bx(k, ZR, (x, .94, .16), (.2, .17, .1)), bx(k, ZDG[0], (x, 1.11, .16), (.23, .04, .14))) for x in (-.19, .19)]
def n33_gates(k):                                                       # Stadttor: zwei schlanke Backsteintürme, Bogen mit Blenden und Staffelgiebel, Bohlentor
    bod(k, 4.4, 1.5, mix(HEIDE, HOFP, .5), 18); k.ao = .9; k.aos = .5
    for e in (1, -1):
        with k.at((e * 1.72, 0, 0)): feldstein(k, 1.06, .22, .46, 4); bx(k, ZR, (0, .22, 0), (1.04, .7, .38), ohne=(0,)); bx(k, ZR3, (0, .9, 0), (1.04, .06, .46), ohne=()); [blende33(k, (x, .36, g * .193), .19, .46, 0 if g > 0 else PI) for x in (-.05, .3) for g in (1, -1)] if e > 0 else [blende33(k, (x, .36, g * .193), .19, .46, 0 if g > 0 else PI) for x in (-.3, .05) for g in (1, -1)]; [(bx(k, ZR, (x, .96, g * .17), (.2, .17, .1)), bx(k, ZDG[0], (x, 1.13, g * .17), (.23, .04, .14))) for x in (-.32, 0, .32) for g in (1, -1)]
        turm33(k, (e * 1.08, 0, 0), .62, 1.95, .85, 0, 'helm', 1, True, fahne=True, rows=4)
    P = sbog(1.56, 1.36, 4); m = len(P)
    for g in (1, -1): k.add([(x, y, g * .24) for x, y in P[2:]] + [(x, 1.75, g * .24) for x, y in P[2:]], [(j, j + 1, m - 2 + j + 1, m - 2 + j)[::1 if g < 0 else -1] for j in range(m - 3)], ZR, jit=.03)
    k.add([(x, y, z) for z in (.24, -.24) for x, y in P[1:] + P[:1]], [(j, j + 1, m + j + 1, m + j) for j in range(m - 1)], ZR2); bx(k, KALK, (0, 1.66, 0), (1.6, .09, .5)); bx(k, ZR, (0, 1.75, 0), (1.6, .12, .5)); giebel33(k, (0, 1.87, 0), 1.45, .75, 5, .2, ZR, True, 0, False); schild33(k, (0, 1.5, .25), .3); schild33(k, (0, 1.5, -.25), .3, PI)
    with k.part('door', (0, 0, 0)):
        [bx(k, mix(HB, k.pick((HB2, HB3)), k.R()), (-.7 + i * .2, .02, 0), (.185, 1.18, .08)) for i in range(8)]; [bx(k, IRON, (0, y, g * .045), (1.56, .07, .02)) for y in (.25, .85) for g in (1, -1)]; [bx(k, T, (0, .5, g * .045), (1.56, .16, .015)) for g in (1, -1)]
    k.mark('spots', (0, 0, 1.0), PI)
_G = dict(globals()); ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_33|fhome_33_\d(_[bc])?|uniq_33|n33_\w+)$', n)}
