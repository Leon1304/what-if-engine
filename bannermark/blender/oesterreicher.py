# Volk 61 Österreicher (Habsburgische Erblande, 14.–19. Jahrhundert), frei nach der Geschichte: Alpenhöfe mit weiß gekalktem Erdgeschoss, dunklem Blockbau darüber, goldbraunen Lärchenschindeln und Zwiebeltürmchen auf dem First,
# dazu Maibaum, Heuharpfe und Heuriger; später Barock in Kaisergelb mit weißen Pilastern, grünen und grauen Mansarddächern, geschweiften Giebeln, Ochsenaugen und Doppelzwiebeln aus Kupfer.
# Zeichen: Edelweiß, Krone, Lyra (kein Adler, keine Hoheitszeichen). Fahnen hängen als lange Hausfahnen am Querarm. Bewusst anders als 27 (graue Steindächer, Treppengiebel), 28 (Schiefer, Kegeltürme), 31 (Ocker und Ziegelrot), 56 (Schilf).
# Die Spielerfarbe liegt in Markisen, Dachkanten, Türen, Balkonbrettern, Turmkränzen und Fahnen. Haupthallen, Wohnhäuser (je Stufe drei Fassungen), Volksbau Wiener Kaffeehaus, alle Bauten, Mauern, Tor.
from preussen import *
from schweiz import kuh, tanne, trog as trog27
from nations import roskopf
KG, KG2, KG3, WEI, WEI2, SOK, SOK2 = 0xffd877, 0xf0c45c, 0xfdefc8, 0xfaf6ec, 0xe6e0d2, 0xc4bcac, 0xa49c8c      # Kaisergelb, Schatten, helles Erdgeschoss, Stuck, Sandstein
KU, KU2, KU3, MG, MG2, MG3 = 0x5fb08f, 0x4b967a, 0x7cc6a8, 0x8f9398, 0x7b7f85, 0xa5a9ad                          # Kupfergrün, graues Mansarddach
ZIE, ZIE2, ZIE3 = 0xb5573c, 0x9c4833, 0xc66a4c
LS = (0xbd9259, 0xa27b47, 0xd1aa70, .3, .05, .12)                                                               # Lärchenschindeln
HOA, HOB, HOC, GRL, ROS, DUN = 0x80532f, 0x5c3a23, 0xaa7746, 0x3d7a52, 0xd8433f, 0x2a211c
WIE, KIE, PF, PF2, MES = 0x8aa552, 0xd6c69e, 0xc8c1b2, 0xb0a898, 0xe2b23e
# ====================================================================== Zeichen und Fahnen
def edelweiss(k, p, s=.1, ry=0, kn=5):
    """Edelweiß als Blüte: zehn schmale Blätter, fünf lange und fünf kurze, aufrecht; große gelbe Mitte mit kn Köpfchen; s = Halbmesser.
    Nie sechs Zacken (Davidstern) und nie vier lange schräge Blätter (Windrad), auch nicht in der Mitte"""
    with k.at(p, ry):
        for i in range(10): a = i / 10 * TAU; r = s * (1. if i % 2 == 0 else .74); f = lambda a, r: (math.sin(a) * r, math.cos(a) * r, 0); k.add([(0, 0, 0), f(a + .23, r * .66), f(a, r), f(a - .23, r * .66)], [(0, 1, 2, 3)], WEI if i % 2 == 0 else WEI2, jit=0)
        disc(k, MES, (0, 0, .005), s * .31, 5); [disc(k, 0xf8e08a, (math.sin(i / kn * TAU) * s * .17, math.cos(i / kn * TAU) * s * .17, .008), s * .085, 4) for i in range(kn)]
def krone(k, p, s=.1, ry=0, c=GOLD):
    """Schlichte Krone mit fünf Zacken, s = halbe Breite"""
    with k.at(p, ry):
        k.add([(x * s, y * s, 0) for x, y in ((-.7, -.5), (.7, -.5), (1, .5), (.42, .05), (0, .8), (-.42, .05), (-1, .5))], [(0, 1, 3), (1, 2, 3), (0, 3, 5), (3, 4, 5), (0, 5, 6)], c, jit=0); [disc(k, tint(c, 1.12), (x * s, y * s, .004), .15 * s, 6) for x, y in ((1, .56), (0, .88), (-1, .56))]; qd(k, tint(c, .8), (0, -.62 * s, .004), (1.5 * s, .22 * s))
def lyra(k, p, s=.1, ry=0, c=GOLD):
    """Lyra: zwei geschwungene Arme, Joch, vier Saiten; s = halbe Höhe"""
    with k.at(p, ry):
        for e in (1, -1):
            P = [(.12, -.75), (.52, -.45), (.56, -.02), (.3, .4), (.48, .85)]; Q = [(.05, -.9), (.74, -.6), (.78, .0), (.52, .4), (.72, .8)]; V = [(e * x * s, y * s, 0) for a, b in zip(P, Q) for x, y in (a, b)]; F = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(4)]; k.add(V, [f if e > 0 else f[::-1] for f in F], c, jit=0)
        qd(k, c, (0, .52 * s, .003), (1.0 * s, .15 * s)); qd(k, c, (0, -1.02 * s, .003), (.7 * s, .22 * s)); [qd(k, tint(c, 1.1), (x * s, -.82 * s, .001), (.045 * s, 1.36 * s)) for x in (-.18, 0, .18)]
ZEI = {'edel': edelweiss, 'krone': krone, 'lyra': lyra}
def fahne61(k, p, h=1.8, w=.34, l=.95, ry=0, zei='edel', r=.026):
    """Lange Hausfahne am Querarm: Spielerfarbe, goldene Borte, zwei Zungen, Edelweiß; hängt beim rechten Mast nach innen"""
    x, y, z = p; ry = PI if not ry and x > .95 else ry; l = min(l, h * .62); k.rod(WEI, p, (x, y + h, z), r, 6, .75); k.ball(GOLD, (x, y + h + .035, z), .05, 0); k.cone(GOLD, (x, y + h + .06, z), .022, .1, 4)
    with k.at((x, y + h - .1, z), ry):
        k.rod(HOB, (-.05, 0, 0), (w + .1, 0, 0), .017, 4); k.ball(GOLD, (w + .11, 0, 0), .026, 0); a = .05; Y = [0, -l * .33, -l * .66, -l * .84]; Z = [0, .035, -.01, .03]; g = lambda u, i: (a + u * w, Y[i], Z[i])
        for i in range(3): k.add([g(0, i + 1), g(1, i + 1), g(1, i), g(0, i)], [(0, 1, 2, 3), (3, 2, 1, 0)], T, 't', jit=0)
        for u in (0, .5): k.add([g(u, 3), g(u + .5, 3), (a + (u + .25) * w, -l, .05)], [(0, 2, 1), (1, 2, 0)], T, 't', jit=0)
        for e in (.006, -.006):
            for u in (0, .9): V = [(X, Yy, Zz + e) for i in range(3) for X, Yy, Zz in (g(u, i + 1), g(u + .1, i + 1), g(u + .1, i), g(u, i))]; k.add(V, [q if e > 0 else q[::-1] for q in ((0, 1, 2, 3), (4, 5, 6, 7), (8, 9, 10, 11))], GOLD, jit=0)
            if zei:                                                      # Zeichen liegt geneigt auf der mittleren Stoffbahn, damit auf keiner Seite Blätter im Tuch verschwinden
                with k.at((a + w / 2, -l * .495, .0125), 0, 1, math.atan(.045 / (l * .33))): ZEI[zei](k, (0, 0, .01 if e > 0 else -.01), w * (.41 if zei == 'edel' else .34), 0 if e > 0 else PI)
def banner61(k, p, w=.3, h=.7, ry=0, zei='edel'):
    """Wandbehang in Spielerfarbe mit Goldborte und zwei Zungen"""
    with k.at(p, ry): k.rod(GOLD, (-w / 2 - .05, .01, .03), (w / 2 + .05, .01, .03), .017, 4); k.add([(-w / 2, 0, .034), (-w / 2, -h, .034), (0, -h * .84, .034), (w / 2, -h, .034), (w / 2, 0, .034)], [(0, 1, 2), (0, 2, 4), (4, 2, 3)], T, 't', jit=0); [qd(k, GOLD, (e * w * .44, -h * .8, .037), (w * .07, h * .8)) for e in (1, -1)]; ZEI[zei](k, (0, -h * .4, .04), w * .33)
def kartusche(k, p, r=.15, ry=0, zei='krone', c=T):
    """Ovales Stuckfeld in Spielerfarbe mit Goldzeichen"""
    with k.at(p, ry, (1, 1.2, 1)): disc(k, GOLD, (0, 0, .004), r * 1.22, 12); disc(k, c, (0, 0, .012), r, 12); ZEI[zei](k, (0, 0, .018), r * (.86 if zei == 'edel' else .6))
# ====================================================================== Figuren und Hof
def lt61(k, p, ry=0, c=T, s=1., hut='hut', gewehr=False, haut=HAUT):
    """Zierfigur: hut = Tirolerhut mit Feder · baer = Grenadier mit Bärenfell · kask = Musketier im weißen Rock · frau = Dirndl · zyl = Bürger mit Zylinder · ober = Kellner mit Tablett"""
    with k.at(p, ry, s):
        rock = {'baer': WEI, 'kask': WEI, 'ober': 0x2b2a30}.get(hut, c); beine = {'baer': T, 'kask': T, 'zyl': 0x5a5650, 'ober': 0x2b2a30, 'hut': 0x6b4c34}.get(hut, rock)
        lat(k, [(.095 if hut == 'frau' else .065, 0), (.092, .15), (.06, .355)], [beine, rock], 6); k.ball(haut, (0, .4, 0), .055, 0)
        if hut == 'hut': lat(k, [(.105, .435), (.058, .425), (.05, .5), (0, .515)], [0x3f6b46, T, 0x3f6b46], 7); k.add([(.045, .45, .03), (.075, .58, -.03), (.05, .6, -.05)], [(0, 1, 2), (2, 1, 0)], WEI)
        elif hut == 'baer': lat(k, [(.062, .425), (.076, .5), (.07, .6), (0, .635)], 0x2e221b, 7); k.add([(-.035, .435, .066), (.035, .435, .066), (.03, .51, .078), (0, .54, .078), (-.03, .51, .078)], [(0, 1, 2, 3, 4)], GOLD, jit=0)
        elif hut == 'kask': lat(k, [(.062, .425), (.058, .5), (0, .51)], 0x2b2523, 7); qd(k, GOLD, (0, .44, .062), (.05, .08))
        elif hut == 'frau': k.ball(0x7a4a2a, (0, .425, -.015), (.06, .05, .056), 0); k.ball(0x7a4a2a, (0, .47, -.03), .026, 0); k.add([(-.045, .02, .098), (.045, .02, .098), (.035, .2, .08), (-.035, .2, .08)], [(0, 1, 2, 3)], WEI, jit=0); k.ball(WEI, (.07, .31, .0), .032, 0); k.ball(WEI, (-.07, .31, .0), .032, 0)
        elif hut == 'zyl': lat(k, [(.08, .43), (.052, .432), (.05, .55), (0, .552)], [0x2b2a30, T, 0x2b2a30], 7)
        elif hut == 'ober': k.ball(0x3a261a, (0, .425, -.012), .055, 0); qd(k, WEI, (0, .02, .09), (.1, .18)); k.rod(0x2b2a30, (.06, .3, .02), (.12, .3, .12), .02, 4); lat(k, [(.07, .33), (.075, .34)], 0xd9dde2, 8, (.13, 0, .14)); lat(k, [(.018, .342), (.026, .385)], WEI, 6, (.115, 0, .14)); lat(k, [(.018, .342), (.026, .385)], WEI, 6, (.155, 0, .15))
        if hut in ('baer', 'kask'): [k.beam(T, (e * .06, .33, .05), (e * .012, .2, .085), .022, .01, 0, 't') for e in (1, -1)]
        if gewehr: k.rod(HOA, (.1, .1, .05), (.1, .52, .0), .014, 4); k.cone(STEEL, (.1, .52, 0), .012, .13, 3)
def maibaum(k, p, h=2.9, s=1.):
    """Maibaum: hoher geschälter Stamm mit Girlande, zwei Kränzen mit Bändern, grünem Wipfel"""
    with k.at(p, 0, s):
        lat(k, [(.16, 0), (.12, .14)], SOK, 7); k.rod(0xe8d2a2, (0, 0, 0), (0, h, 0), .045, 6, .6); n = 16; k.tube(0x4f8a45, [(math.sin(i * 1.35) * .06, .3 + (h * .55 - .3) * i / n, math.cos(i * 1.35) * .06) for i in range(n + 1)], .02, 3); k.cone(0x3f7a45, (0, h - .12, 0), .16, .42, 6); k.cone(0x4f8a45, (0, h + .1, 0), .11, .34, 6)
        for y, r in ((h * .84, .17), (h * .66, .27)):
            k.tube(0x3f7a45, [(math.sin(i / 10 * TAU) * r, y, math.cos(i / 10 * TAU) * r) for i in range(11)], .035, 4); [k.rod(ROPE, (math.sin(a) * r, y, math.cos(a) * r), (0, y + .22, 0), .007, 3) for a in (0, 2.1, 4.2)]
            for i in range(6): a = i / 6 * TAU; q = lambda da, yy, rr=r: (math.sin(a + da) * rr, yy, math.cos(a + da) * rr); two_(k, [q(-.13, y - .02), q(.13, y - .02), q(.13, y - .26), q(-.13, y - .26)], T if i % 2 == 0 else WEI)
def heu61(k, p, s=1.): lat(k, [(.2, 0), (.26, .16), (.2, .38), (.08, .58), (0, .62)], [0xd8bf72, 0xc7ab5c, 0xe0ca84, 0xcdb468], 7, p, jit=.1, s=s); x, y, z = p; k.rod(HOB, (x, y + .5 * s, z), (x, y + .78 * s, z), .018, 4)
def harpfe(k, p, ry=0, w=1.3, h=1.0, n=3):
    """Heuharpfe: überdachtes Gestell mit waagrechten Stangen, voll Heu"""
    with k.at(p, ry):
        [(bx(k, HOB, (-w / 2 + w * i / (n - 1), 0, 0), (.08, h, .08)), bx(k, SOK2, (-w / 2 + w * i / (n - 1), 0, 0), (.14, .06, .14))) for i in range(n)]
        for j in range(4): y = .16 + j * (h - .26) / 3.4; j < 3 and k.add([(-w / 2 + .06, y - .02, .075), (w / 2 - .06, y - .02, .075), (w / 2 - .06, y + .2, .03), (-w / 2 + .06, y + .2, .03), (w / 2 - .06, y - .02, -.075), (-w / 2 + .06, y - .02, -.075)], [(0, 1, 2, 3), (4, 5, 3, 2), (5, 4, 1, 0), (1, 4, 2), (5, 0, 3)], mix(0xdcc67a, 0xc4a95c, (j * .37) % 1), jit=.08); k.rod(HOC, (-w / 2 - .08, y, 0), (w / 2 + .08, y, 0), .02, 4)
        rf(k, LS, (0, h - .02, 0), w, .3, .16, .12, 0, 1, .3, None, HOB, .14)
def holzbeige(k, p, w=.7, ry=0, r=3):
    """Aufgeschichtetes Scheitholz unter einem Schindelbrett"""
    with k.at(p, ry): [k.cyl(k.pick((0xd2a86c, 0xc79a62, 0xb98a55)), (-w / 2 + .06 + i * .115 + (j % 2) * .03, .06 + j * .1, .13), .055, .26, 5, 1, (-PI / 2, 0, 0)) for j in range(r) for i in range(int(w / .115) - 1)]; [bx(k, HOB, (s * w / 2, 0, 0), (.04, r * .1 + .12, .26)) for s in (1, -1)]; k.box(LS[1], (0, r * .1 + .1, .02), (w + .14, .03, .38), (.14, 0, 0), b=0)
def blumenkasten(k, p, w, ry=0, c=ROS):
    with k.at(p, ry): bx(k, HOA, (0, 0, .045), (w, .055, .08), ohne=(3,)); n = max(2, round(w / .085)); [bx(k, (c, 0x4f8a45, WEI if c == ROS else c, 0x5f9a4a)[i % 4], (-w / 2 + w * (i + .5) / n, .05, .05), (w / n * .95, .05 + .02 * (i % 2), .07), ohne=(0, 3)) for i in range(n)]
def fen61(k, p, w=.18, h=.24, ry=0, laden=True, blume=True, malerei=False):
    """Bauernfenster: weiße Fasche, grüne Läden mit Herz, Blumenkasten; malerei = gemalter Giebel darüber"""
    with k.at(p, ry):
        pl(k, WEI, (0, -.03, 0), (w + .07, h + .06, .018)); qd(k, GLOW, (0, 0, .021), (w, h), 'g'); qd(k, WEI, (0, 0, .025), (.018, h)); qd(k, WEI, (0, h * .52, .026), (w, .017))
        if laden: [(pl(k, GRL, (e * (w / 2 + .085), -.02, 0), (.095, h + .04, .02)), k.add([(e * (w / 2 + .085) + x, h * .56 + y, .023) for x, y in ((0, -.04), (.028, .005), (.012, .022), (0, .008), (-.012, .022), (-.028, .005))], [(0, 1, 2, 3), (0, 3, 4, 5)], WEI, jit=0)) for e in (1, -1)]
        malerei and k.add([(x * w, h + .045 + y * .1, .006) for x, y in ((-.72, 0), (.72, 0), (.5, .55), (.2, .6), (0, 1.3), (-.2, .6), (-.5, .55))], [(0, 1, 2, 3, 5, 6), (3, 4, 5)], KG, jit=0); blume and blumenkasten(k, (0, -.09, .01), w + .06)
def btuer(k, p, w=.32, h=.54, ry=0, c=T):
    """Bauerntür mit Rundbogen, gelb gemaltem Rahmen und Rautenfüllung"""
    with k.at(p, ry): pl(k, KG, (0, 0, 0), (w + .14, h, .014)); disc_half(k, KG, (0, h, .014), w / 2 + .07, 8); qd(k, c, (0, 0, .018), (w, h)); disc_half(k, c, (0, h - .005, .018), w / 2, 8); [k.add([(e * w * .24 + x * w * .17, h * y0 + y * h * .19, .023) for x, y in ((0, -1), (1, 0), (0, 1), (-1, 0))], [(0, 1, 2, 3)], WEI, jit=0) for e in (1, -1) for y0 in (.3, .74)]; qd(k, tint(HOB, 1.) if c != HOB else HOA, (0, 0, .022), (.014, h)); k.ball(GOLD, (.045, h * .5, .03), .017, 0); bx(k, SOK, (0, 0, .1), (w + .2, .05, .18))
# ====================================================================== Kupfer: Mansarddach, Zwiebel, Ochsenauge
def blech(k, a, b, C=(KU, KU2, KU3), s=.3):
    """Dachkranz aus Blechbahnen zwischen zwei Rechtecken a, b = (halbe Breite, halbe Tiefe, Höhe)"""
    P = [(-1, 1), (1, 1), (1, -1), (-1, -1)]; g = lambda q, j: V3((P[j % 4][0] * q[0], q[2], P[j % 4][1] * q[1]))
    for j in range(4):
        A, B, D, E = g(a, j), g(a, j + 1), g(b, j + 1), g(b, j); n = max(1, round((B - A).length / s)) if isinstance(C, tuple) else 1
        for i in range(n): c = C if not isinstance(C, tuple) else C[(i * 7 + j) % len(C)]; V = [tuple(A.lerp(B, i / n)), tuple(A.lerp(B, (i + 1) / n)), tuple(E.lerp(D, (i + 1) / n)), tuple(E.lerp(D, i / n))]; k.add(V, [(0, 1, 2, 3)], c, mt(c), jit=.03)
KUP3, GRA3 = (KU, KU2, KU3), (MG, MG2, MG3)
def mansard61(k, p, w, d, h, ry=0, C=KUP3, over=.14, ring=T, first=True, s=.3):
    """Mansarddach mit geschweiftem Fuß: Traufe schwingt aus, Knick mit Ring in Spielerfarbe, flacher Walm. Gibt (halbe Tiefe des Knicks, Höhe des Knicks) zurück"""
    W, D = w / 2, d / 2; hk = h * .62; q = min(W, D)
    with k.at(p, ry):
        bx(k, WEI, (0, -.02, 0), (w + 2 * over - .06, .05, d + 2 * over - .06), ohne=()); blech(k, (W + over, D + over, .03), (W + over * .15, D + over * .15, h * .15), C, s); blech(k, (W + over * .15, D + over * .15, h * .15), (W - q * .16, D - q * .16, hk), C, s); a, b = W - q * .16, D - q * .16; bx(k, ring or WEI, (0, hk - .015, 0), (2 * a + .08, .07, 2 * b + .08), ohne=()); m = min(a, b); blech(k, (a, b, hk + .055), (a - m + .03, b - m + .03, h), C, s)
        first and (a > b + .05 and [k.ball(GOLD, (e * (a - m), h + .05, 0), .042, 0) for e in (1, -1)] or a <= b + .05 and k.ball(GOLD, (0, h + .05, 0), .05, 0))
    return D - q * .16, hk
def auge61(k, p, ry=0, w=.26, t=.34, C=KU2):
    """Ochsenauge: runde Gaube mit Stuckrahmen, p = Mitte unten vorn"""
    with k.at(p, ry):
        r = w / 2; n = 8; P = [(math.cos(i / n * PI) * r, r * .7 + math.sin(i / n * PI) * r) for i in range(n + 1)]; P = [(r, 0)] + P + [(-r, 0)]; m = len(P); k.add([(x, y, 0) for x, y in P], [tuple(range(m))], WEI, jit=0); Q = [(x * 1.16, y * 1.1) for x, y in P]; k.add([(x, y, z) for z in (.03, -t) for x, y in Q], [(i, m + i, m + i + 1, i + 1) for i in range(m - 1)], C, jit=.04); k.add([(x, y, .03) for x, y in Q] + [(x, y, .001) for x, y in P], [(i, i + 1, m + i + 1, m + i) for i in range(m - 1)], C, jit=.02); disc(k, GLOW, (0, r * .72, .006), r * .62, 10, 'g'); qd(k, WEI, (0, r * .1, .01), (.016, r * 1.24)); qd(k, WEI, (0, r * .68, .011), (r * 1.24, .016))
def zwiebel61(k, p, r, h=None, n=10, C=KUP3, doppelt=True, ring=T, kreuz=False):
    """Barocke Zwiebelhaube: ausschwingende Traufe, Bauch, Laterne, kleine zweite Zwiebel, goldene Kugel mit Wimpel"""
    h = h or r * 2.6; ph = PI / n; a, b, c = C
    with k.at(p):
        P = [(1.24, 0), (1.05, .055), (.86, .11), (1.0, .2), (1.05, .28), (.95, .38), (.62, .5), (.34, .57), (.27, .6)]; lat(k, [(x * r, y * h) for x, y in P], [ring or a, a, b, a, c, a, b, a], n, ph=ph, cap=False); lat(k, [(r * .2, -.01), (r * 1.24, 0)], tint(b, .6), n, ph=ph, cap=False)
        if doppelt: lat(k, [(x * r, y * h) for x, y in ((.27, .6), (.25, .74), (.42, .76), (.3, .795), (.37, .84), (.34, .88), (.12, .95), (.03, 1.0))], [WEI, WEI, a, b, c, a, b], 8, ph=PI / 8, cap=False)
        else: lat(k, [(x * r, y * h) for x, y in ((.27, .6), (.12, .72), (.03, .86))], [a, b], 7, cap=False)
        y = h * (1. if doppelt else .86); k.rod(GOLD, (0, y - .03, 0), (0, y + r * .5, 0), .014, 4); k.ball(GOLD, (0, y + .04, 0), r * .13 + .012, 0); r > .2 and k.add([(0, y + r * .48, 0), (r * .5, y + r * .4, 0), (r * .36, y + r * .3, 0), (r * .5, y + r * .2, 0), (0, y + r * .16, 0)], [(0, 4, 3, 2), (0, 2, 1), (2, 3, 4, 0), (1, 2, 0)], T, 't', jit=0)
def schweif61(k, p, w, h, ry=0, t=.14, c=KG, zei='krone', rand=WEI, deck=KU):
    """Barocker Schweifgiebel mit Voluten und Segmentkappe, Blick +z und −z"""
    with k.at(p, ry):
        R = [(.5, 0), (.5, .13), (.43, .17), (.36, .3), (.325, .5), (.32, .6), (.26, .75), (.15, .88)]; P = [(x * w, y * h) for x, y in R]; Q = P + [(0, h * .93)] + [(-x, y) for x, y in P[::-1]]; n, m = len(Q), len(R); F = [(i + 1, n - 2 - i, n - 1 - i, i) for i in range(m - 1)] + [(m, m + 1, m - 1)]
        for e in (1, -1): k.add([(x * e, y, e * t / 2) for x, y in Q], [f[::-1] for f in F], c, mt(c), jit=.02)
        o = .035; k.add([(x, y, z) for z in (t / 2 + o, -t / 2 - o) for x, y in Q], [(i, n + i, n + i + 1, i + 1) for i in range(n - 1)], deck, mt(deck), jit=.03); I = [(x * .9, y - .05 if i not in (0, n - 1) else y) for i, (x, y) in enumerate(Q)]
        for e in (1, -1): k.add([(x * e, y, e * (t / 2 + o)) for x, y in Q] + [(x * e, max(0, y), e * (t / 2 + o)) for x, y in I], [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], rand, jit=.02)
        [k.ball(GOLD, (e * w * .46, h * .2, 0), .045, 0) for e in (1, -1)]; k.ball(GOLD, (0, h * .98, 0), .05, 0); zei and kartusche(k, (0, h * .43, t / 2 + .004), min(w * .17, h * .22), 0, zei)
# ====================================================================== Barockbau
def fenster61(k, p, w=.17, h=.34, ry=0, art=0, licht=True):
    """Hohes Sprossenfenster im Stuckrahmen; art 1 = Segmentgiebel, 2 = Schürze in Spielerfarbe, 3 = beides, 4 = Rundbogen, 5 = grüne Läden"""
    with k.at(p, ry):
        g = GLOW if licht else 0x51606a; pl(k, WEI, (0, -.035, 0), (w + .08, h + .07, .02)); qd(k, g, (0, 0, .023), (w, h), 'g' if licht else 'v')
        if art == 4: disc_half(k, WEI, (0, h, .014), w / 2 + .04, 8); disc_half(k, g, (0, h - .002, .0245), w / 2, 8) if not licht else k.add([(math.cos(i / 8 * PI) * w / 2, h - .002 + math.sin(i / 8 * PI) * w / 2, .0245) for i in range(9)], [tuple(range(9))], g, 'g', jit=0)
        qd(k, WEI, (0, 0, .027), (.017, h)); [qd(k, WEI, (0, h * t, .028), (w, .015)) for t in ((.35, .68) if h > .3 else (.5,))]; pl(k, WEI2, (0, -.058, 0), (w + .12, .026, .04))
        if art in (1, 3): k.add([(x * (w / 2 + .075), h + .045 + y * .085, .028) for x, y in ((-1, 0), (1, 0), (.72, .55), (.25, .95), (-.25, .95), (-.72, .55))], [(0, 1, 2, 3, 4, 5)], WEI, jit=0)
        if art in (2, 3): qd(k, T, (0, -.06 - h * .24, .006), (w + .02, h * .2))
        if art == 5: [pl(k, GRL, (e * (w / 2 + .075), -.02, 0), (.075, h + .04, .022)) for e in (1, -1)]
def bau61(k, p, w, h, d, rh, ry=0, c=KG, st=2, nf=5, ris=0., tuer=True, ga=2, C=KUP3, ns=2, gh=None, tx=0., zei='krone', art=1, rt=.12, hinten=True, unten=KG3, laden=False, arkade_=False, rf_=None, ring=T, stufen=2, eg=.5):
    """Barocker Putzbau in Kaisergelb: helles gequadertes Erdgeschoss, Eckpilaster, Kranzgesims, Fensterachsen, geschweiftes Mansarddach mit Ochsenaugen; ris = Breite des Mittelrisalits mit Schweifgiebel"""
    with k.at(p, ry):
        z, s0 = d / 2, .1; h1 = s0 + (h - s0) * eg if st > 1 else h; bx(k, SOK, (0, 0, 0), (w + .07, s0, d + .07)); bx(k, unten if st > 1 else c, (0, s0, 0), (w, h1 - s0, d)); st > 1 and (bx(k, c, (0, h1, 0), (w, h - h1, d)), [bx(k, tint(unten, .9), (0, s0 + (h1 - s0) * t, 0), (w + .006, .014, d + .006), ohne=(0, 1)) for t in (.25, .5, .75)], bx(k, WEI, (0, h1 - .03, 0), (w + .05, .05, d + .05), ohne=()))
        [bx(k, WEI, (x * (w / 2 - .04), h1 if st > 1 else s0, y * (d / 2 - .04)), (.13, h - (h1 if st > 1 else s0) - .05, .13)) for x in (1, -1) for y in (1, -1)]; bx(k, WEI, (0, h - .07, 0), (w + .13, .08, d + .13), ohne=()); fw = min(.18, w / nf * .44); X = [(i - (nf - 1) / 2) * (w - .16) / nf for i in range(nf)]; n2 = max(1, st - 1); q = (h - h1 - .08) / n2 if st > 1 else 0
        def reihe(X, z_, ry_, nur=None, a1=art, front=False):
            for x in X:
                P = (x, 0, z_) if ry_ in (0, PI) else (0, 0, 0); g = lambda y: (x, y, z_) if ry_ == 0 else (-x, y, -z_) if ry_ == PI else (math.sin(ry_) * z_, y, -math.sin(ry_) * x)
                if not (front and (ris and abs(x) < ris / 2 + .05 or tuer and abs(x - tx) < .26)) and not (front and arkade_): fenster61(k, g(s0 + (h1 - s0) * .3), fw, (h1 - s0) * (.5 if st > 1 else .46), ry_, 5 if laden else 0)
                if st > 1 and not (front and ris and abs(x) < ris / 2 + .05): [fenster61(k, g(h1 + q * j + q * .22), fw, q * .52, ry_, a1 if j == 0 else 0) for j in range(n2)]
        reihe(X, z, 0, front=True); hinten and reihe(X[::2] if nf > 3 else X, z, PI, a1=0); Y = [(i - (ns - 1) / 2) * (d - .12) / ns for i in range(ns)]; [reihe(Y, w / 2, e * PI / 2, a1=0) for e in (1, -1)]
        if arkade_: arkade(k, (0, s0 * .3, z + .004), w - .2, h1 - s0 - .02, max(3, round(w / .5)), 0, WEI, 0x5a4a3a, .04)
        dk, hk = mansard61(k, (0, h + .01, 0), w, d, rh, 0, C, .13, ring); X2 = [(i - (ga - 1) / 2) * w / ga for i in range(ga)] if not ris else [e * (ris / 2 + (w - ris) / 2 * (i + .5) / max(1, ga // 2)) for i in range(ga // 2) for e in (1, -1)]; zg = z - min(w, d) / 2 * .06; [auge61(k, (x, h + rh * .16, zg + .06), 0, min(.27, w / 6)) for x in X2]
        if ris:
            zz = z + rt; bx(k, SOK, (0, 0, z + rt / 2), (ris + .05, s0, rt)); bx(k, unten if st > 1 else c, (0, s0, z + rt / 2), (ris, h1 - s0, rt), ohne=(0, 3)); st > 1 and (bx(k, c, (0, h1, z + rt / 2), (ris, h - h1, rt), ohne=(0, 3)), bx(k, WEI, (0, h1 - .037, z + rt / 2), (ris + .05, .064, rt + .05), ohne=())); bx(k, WEI, (0, h - .078, z + rt / 2), (ris + .12, .096, rt + .1), ohne=()); m = 4 if ris > .9 else 2; ya = h1 if st > 1 else s0
            [pilaster(k, x, zz, ya, h - .05, .085, .035, WEI) for x in [(-1 + 2 * i / (m - 1)) * (ris / 2 - .07) for i in range(m)]]; nr = 3 if ris > 1. else 1
            for j in range(n2 if st > 1 else 0): [fenster61(k, ((i - (nr - 1) / 2) * ris / 3.1, h1 + q * j + q * .18, zz), min(.2, fw * 1.1), q * .5, 0, 4) for i in range(nr)]
            nr > 1 and [fenster61(k, (e * ris / 3.1, s0 + (h1 - s0) * .3, zz), fw, (h1 - s0) * .5) for e in (1, -1)]; tuer and tor61(k, (0, 0, zz), min(.36, ris * .42), (h1 - s0) * .62 + s0, stufen); schweif61(k, (0, h + .012, zz - .054), ris + .04, gh or ris * .62, 0, .14, c, zei); g_ = gh or ris * .62; q_ = .42; rf(k, (*C, .3, .04, .02), (0, h + .02, zz - .1 - q_ / 2), q_, ris * .62, min(g_ * .7, rh * .55), 0, PI / 2, 1, .28, None, None, 0, C[1])
        elif tuer: tor61(k, (tx, 0, z), min(.34, w * .2), (h1 - s0) * .6 + s0, stufen)
    return h1
def tor61(k, p, w=.34, h=.6, stufen=2, ry=0, c=T):
    """Portal: Rundbogen mit Stuckrahmen, Schlussstein, Doppeltür in Spielerfarbe, Oberlicht"""
    with k.at(p, ry):
        pl(k, WEI, (0, 0, 0), (w + .16, h, .04)); disc_half(k, WEI, (0, h, .04), w / 2 + .08, 10); qd(k, c, (0, 0, .044), (w, h)); k.add([(math.cos(i / 8 * PI) * w / 2, h + math.sin(i / 8 * PI) * w / 2, .045) for i in range(9)], [tuple(range(9))], GLOW, 'g', jit=0); qd(k, WEI, (0, h - .012, .05), (w, .024)); [k.beam(WEI, (0, h, .05), (math.cos(a) * w * .48, h + math.sin(a) * w * .48, .05), .014, .008, 0) for a in (PI / 4, PI / 2, 3 * PI / 4)]
        [qd(k, GOLD if c == T else WEI, (e * w * .25, h * y, .048), (w * .3, .016)) for e in (1, -1) for y in (.12, .44, .54, .86)]; qd(k, DUN, (0, 0, .048), (.012, h)); k.ball(GOLD, (.035, h * .48, .056), .017, 0); pl(k, WEI, (0, h + w / 2 - .01, .04), (.08, .12, .03)); stufen and stu(k, (0, 0, .034), w + .26, stufen, .1, .045, SOK)
def turm61(k, p, w=.8, h=2.4, hz=None, st=3, uhr=True, c=KG, tuer=False, ry=0, glocke=True, C=KUP3, rund=False):
    """Quadratischer Barockturm mit Eckpilastern, Uhr, Schallöffnungen und Doppelzwiebel"""
    with k.at(p, ry):
        bx(k, SOK, (0, 0, 0), (w + .1, .155, w + .1)); bx(k, c, (0, .14, 0), (w, h - .14, w)); [bx(k, WEI, (x * (w / 2 - .03), .14, z * (w / 2 - .03)), (.12, h - .16, .12)) for x in (1, -1) for z in (1, -1)]; Y = [.14 + (h - .14) * i / st for i in range(1, st)]; [bx(k, WEI, (0, y - .025, 0), (w + .05, .05, w + .05), ohne=()) for y in Y]; q = (h - .14) / st
        for a in range(4):
            with k.at((0, 0, 0), a * PI / 2):
                for i in range(st):
                    y = .14 + q * i
                    if i == st - 1: fenster61(k, (0, y + q * .16, w / 2), w * .3, q * .42, 0, 4, not glocke); glocke and qd(k, DUN, (0, y + q * .18, w / 2 + .03), (w * .24, q * .4))
                    elif i == st - 2 and uhr: uhr31(k, (0, y + q * .5, w / 2 + .004), min(w * .3, q * .4))
                    elif not (a == 0 and tuer and i == 0): fenster61(k, (0, y + q * .3, w / 2), w * .2, q * .42)
        bx(k, WEI, (0, h, 0), (w + .18, .09, w + .18), ohne=()); tuer and tor61(k, (0, 0, w / 2), w * .4, min(.55, q * .62), 1); stumpf(k, KU2, (0, h + .09, 0), w + .16, w + .16, w * .92, w * .92, .07); zwiebel61(k, (0, h + .14, 0), w * .53, hz or w * 1.55, 8, C)
# ====================================================================== Alpenhof
def giebel(k, p, w, h, ry=0, c=HOA, t=.05):
    with k.at(p, ry): k.gablewall(c, (0, 0, 0), w, h, t)
def bretter(k, w, h0, h1, d, c=HOA):
    """Blockwand: Balkenlagen mit dunklen Fugen und Eckköpfen"""
    bx(k, c, (0, h0, 0), (w, h1 - h0, d), ohne=()); n = max(2, round((h1 - h0) / .15)); [bx(k, HOB, (0, h0 + (h1 - h0) * i / n - .008, 0), (w + .014, .018, d + .014), ohne=(0, 1)) for i in range(1, n)]; [bx(k, tint(HOC, .95), (x * (w / 2 + .03), h0 + .02, z * (d / 2 + .03)), (.09, h1 - h0 - .02, .09)) for x in (1, -1) for z in (1, -1)]
def schopf61(k, p, w, L, h, over=.3, eo=.34, S=LS, rows=4, tw=.32, f=.66, ry=0, brett=T, tuermchen=None, gw=HOA):
    """Alpenländisches Dach, First entlang z, mit Schopf (kleiner Walm) an beiden Giebeln, Bretterwand im Giebel, Windbretter in Spielerfarbe; p = Mitte auf Traufhöhe"""
    with k.at(p, ry):
        for e in (1, -1):                                               # Giebelwände
            y1 = h * f; x1 = w / 2 * (1 - f); z = e * L / 2; V = [(-w / 2, 0, z), (w / 2, 0, z), (x1, y1, z), (-x1, y1, z)]; k.add(V, [(0, 1, 2, 3) if e > 0 else (3, 2, 1, 0)], gw, jit=.03); [k.beam(HOB, (x, .02, z + e * .008), (x, h * (1 - abs(x) / (w / 2)) * .96 if abs(x) > x1 else y1, z + e * .008), .022, .016, 0) for x in [w * (i / 6 - .5) for i in range(1, 6)]]
        W, y0 = w / 2 + over, -h * over / (w / 2); Z = L / 2 + eo; yk = h * f; xk = w / 2 * (1 - f); zf = max(.12, Z - (h - yk) * 1.05)
        with k.at((0, .05, 0)):
            for s in (1, -1): slope(k, (s * W, y0, s * Z), (s * W, y0, -s * Z), (s * xk, yk, -s * Z), (s * xk, yk, s * Z), S, max(2, rows - 1), max(2, round(2 * Z / tw)), None); slope(k, (s * xk, yk, s * Z), (s * xk, yk, -s * Z), (0, h, -s * zf), (0, h, s * zf), S, 1, max(2, round(2 * Z / tw)), None); slope(k, (-s * xk, yk, s * Z), (s * xk, yk, s * Z), (0, h, s * zf), (0, h, s * zf), S, 1, 2, None)
            for e in (1, -1): z = e * (Z + .01); [k.beam(brett, (s * W, y0 - .052, z), (s * xk, yk - .052, z), .05, .13, 0, mt(brett)) for s in (1, -1)]; k.beam(brett, (-xk - .03, yk - .047, z), (xk + .03, yk - .047, z), .05, .1, 0, mt(brett)); [k.ball(WEI, (s * (W + xk) / 2, (y0 + yk) / 2 - .02, z + e * .025), .026, 0) for s in (1, -1)]
            k.rod(HOB, (0, h + .015, -zf), (0, h + .015, zf), .045, 5)
            if tuermchen is not None:                                   # Glockentürmchen mit Zwiebel
                with k.at((0, h - .1, tuermchen)): bx(k, HOA, (0, 0, 0), (.26, .2, .26)); [bx(k, HOB, (a * .1, .2, b * .1), (.05, .2, .05)) for a in (1, -1) for b in (1, -1)]; lat(k, [(.075, .24), (.05, .34), (.02, .38)], GOLD, 7, cap=False); bx(k, HOB, (0, .4, 0), (.28, .03, .28), ohne=()); zwiebel61(k, (0, .43, 0), .17, .44, 8, KUP3, False)
def balkon61(k, z, y, w, t=.24, h=.17, blume=True, ry=0, st=None):
    """Holzbalkon vor der Giebelwand: geschnitzte Bretter, jedes zweite in Spielerfarbe, Geranien"""
    with k.at((0, 0, 0), ry):
        bx(k, HOB, (0, y - .05, z + t / 2), (w, .05, t), ohne=()); n = max(4, round(w / .13)); [bx(k, T if i % 2 == 0 else HOC, (-w / 2 + w * (i + .5) / n, y, z + t - .02), (w / n * .84, h, .025), ohne=(0, 3)) for i in range(n)]; bx(k, HOB, (0, y + h, z + t - .02), (w + .04, .035, .05), ohne=()); [bx(k, T, (e * (w / 2 - .012), y, z + t / 2 - .01), (.024, h, t - .03), ohne=(0,)) for e in (1, -1)]
        blume and blumenkasten(k, (0, y + h * .52, z + t - .005), w * .92); [k.beam(HOB, (x, y - .22, z), (x, y - .04, z + t - .04), .05, .05, 0) for x in [w * (i / (st or 3) - .5) * .9 for i in range((st or 3) + 1)]]
def alm61(k, p, w=2.4, L=1.8, h0=.62, h1=.5, dh=.85, ry=0, tx=0., tuermchen=None, balk=True, nf=3, rows=4, over=.32, eo=.34, giebelfenster=True, hinten=True, laden=True, stein=False):
    """Alpenhof: Giebel nach +z, gekalktes Erdgeschoss, Blockstock darüber, Balkon mit Geranien, breites Schindeldach mit Schopf"""
    H = h0 + h1
    with k.at(p, ry):
        bruch(k, (0, 0, 0), w + .06, .14, L + .06, 0, SOK2, 6); bruch(k, (0, .14, 0), w, h0 - .14, L, 0, 0xb3ab9c, 26) if stein else bx(k, WEI, (0, .14, 0), (w, h0 - .14, L)); X = [(i - (nf - 1) / 2) * w / nf for i in range(nf)]; bretter(k, w + .05, h0, H, L + .05); schopf61(k, (0, H, 0), w + .05, L + .05, dh, over, eo, LS, rows, .32, .66, 0, T, tuermchen)
        o = .018 if stein else 0; [fen61(k, (x, .28, L / 2 + o), .17, .2, 0, laden, not balk or True, True and not stein) for x in X if abs(x - tx) > .28]; btuer(k, (tx, 0, L / 2 + o), .3, .4); [fen61(k, (x, h0 + .12, L / 2 + .025), .16, .2, 0, laden and nf < 4, False) for x in X]; balk and balkon61(k, L / 2 + .025, h0 + .02, w + .1, .26); giebelfenster and fen61(k, (0, H + dh * .16, L / 2 + .025), .16, .19, 0, False, True)
        for e in (1, -1): [fen61(k, (e * (w / 2 + o), .28, z), .16, .2, e * PI / 2, laden, False) for z in (-L * .24, L * .24)]; [fen61(k, (e * (w / 2 + .025), h0 + .14, z), .15, .19, e * PI / 2, False, False) for z in (-L * .24, L * .24)]
        hinten and [fen61(k, (x, y, -L / 2 - b), .15, .19, PI, False, False) for x in X[::2] for y, b in ((.28, o), (h0 + .14, .025))]
def traufe(k, p, w, d, h, over, ry=0, c=T):
    """Dachrinne in Spielerfarbe an beiden Traufen eines rf-Dachs"""
    with k.at(p, ry): D = d / 2 + over; y = -h * over / (d / 2) - .035; [k.beam(c, (-w / 2, y, e * D), (w / 2, y, e * D), .06, .1, 0, mt(c)) for e in (1, -1)]
def kamin61(k, p, h=.55, w=.2):
    """Verputzter Schornstein mit kleinem Dach"""
    with k.at(p): bx(k, WEI, (0, 0, 0), (w, h, w)); bx(k, SOK2, (0, h * .8, 0), (w + .05, .04, w + .05), ohne=()); [bx(k, WEI2, (e * w * .36, h, 0), (.04, .07, w)) for e in (1, -1)]; k.add([(-w * .7, h + .07, w * .65), (w * .7, h + .07, w * .65), (w * .7, h + .07, -w * .65), (-w * .7, h + .07, -w * .65), (0, h + .17, w * .65), (0, h + .17, -w * .65)], [(1, 2, 5, 4), (3, 0, 4, 5), (0, 1, 4), (2, 3, 5), (3, 2, 1, 0)], LS[1]); k.mark('smoke', (0, h + .2, 0))
# ====================================================================== Stadt und Garten
def laterne61(k, p, h=.95):
    """Wiener Gaslaterne: gusseiserner Mast, sechseckiges Glas, Krönchen"""
    with k.at(p): lat(k, [(.075, 0), (.05, .14), (.026, .2), (.022, h)], GUSS, 6, cap=False); lat(k, [(.034, h * .5), (.034, h * .55)], T, 6, cap=False); k.rod(GUSS, (-.1, h * .84, 0), (.1, h * .84, 0), .012, 4); lat(k, [(.04, h), (.075, h + .16)], GLOW, 6, cap=False, m='g'); lat(k, [(.092, h + .16), (.05, h + .23), (0, h + .27)], GUSS, 6); k.ball(GOLD, (0, h + .28, 0), .02, 0)
def schirm61(k, p, r=.34, h=.78, c=T):
    """Sonnenschirm mit Volant"""
    with k.at(p):
        k.rod(WEI, (0, 0, 0), (0, h + .12, 0), .015, 5); n = 8
        for i in range(n): a, b = i / n * TAU, (i + 1) / n * TAU; q = c if i % 2 == 0 else WEI; P = [(math.sin(a) * r, h - .1, math.cos(a) * r), (math.sin(b) * r, h - .1, math.cos(b) * r), (0, h + .08, 0)]; k.add(P + [(P[1][0], h - .16, P[1][2]), (P[0][0], h - .16, P[0][2])], [(0, 1, 2), (2, 1, 0), (4, 3, 1, 0), (0, 1, 3, 4)], q, mt(q), jit=.02)
        k.ball(GOLD, (0, h + .13, 0), .024, 0)
def tisch61(k, p, ry=0, schirm=True, zeitung=True, stuehle=3, gast=()):
    """Kaffeehaustisch: runde Marmorplatte auf Gussfuß, Bugholzstühle, Melange, Zeitung im Halter"""
    with k.at(p, ry):
        lat(k, [(.1, 0), (.03, .04), (.022, .26)], GUSS, 6, cap=False); lat(k, [(.17, .26), (.175, .29)], [0xf2efe8], 10, cap=0xfbf9f4); [disc_t(k, 0xc9c6c0, (x, .292, z), r) for x, z, r in ((.05, .06, .035), (-.07, -.03, .03))]
        for i in range(stuehle):
            a = i / stuehle * TAU + .6; x, z = math.sin(a) * .3, math.cos(a) * .3
            with k.at((x, 0, z), a + PI): lat(k, [(.07, .16), (.072, .18)], HOA, 7, cap=T); [k.rod(HOB, (u * .055, 0, v * .055), (u * .045, .17, v * .045), .011, 3) for u in (1, -1) for v in (1, -1)]; k.tube(HOB, [(-.06, .17, -.055), (-.055, .34, -.075), (0, .4, -.08), (.055, .34, -.075), (.06, .17, -.055)], .012, 3)
        lat(k, [(.02, .292), (.034, .335)], WEI, 7, (-.03, 0, .09), cap=0x6b3f22); lat(k, [(.05, .291), (.052, .297)], WEI, 8, (-.03, 0, .09)); lat(k, [(.02, .292), (.022, .35)], 0xbfe3ec, 6, (.075, 0, .02)); lat(k, [(.05, .292), (.045, .33), (0, .335)], 0x5a3320, 7, (-.05, 0, -.07))
        if zeitung: k.add([(.0, .297, -.02), (.13, .297, -.05), (.1, .297, -.14), (-.02, .297, -.1)], [(0, 1, 2, 3)], 0xf6f3ea, jit=0); [k.beam(0x8a857c, (.02 + t * .02, .299, -.04 - t * .03), (.1 + t * .01, .299, -.06 - t * .03), .008, .002, 0) for t in range(3)]; k.rod(HOB, (.0, .3, -.015), (.15, .3, -.055), .008, 3)
        for i, c, hut in gast: a = i / stuehle * TAU + .6; lt61(k, (math.sin(a) * .29, .02, math.cos(a) * .29), a + PI, c, .92, hut)
        schirm and schirm61(k, (0, .29, 0), .36, .66)
def disc_t(k, c, p, r, n=7): x, y, z = p; k.add([(x + math.sin(i / n * TAU) * r, y, z + math.cos(i / n * TAU) * r) for i in range(n)], [tuple(range(n))], c, jit=0)
def brunnen61(k, p, r=.5, s=1.):
    """Barocker Schalenbrunnen mit Wasserstrahlen"""
    with k.at(p, 0, s): W = 0x6fc0d6; lat(k, [(r * 1.1, 0), (r * 1.1, .06), (r, .08), (r, .22), (r * 1.06, .25), (r * .9, .25), (r * .9, .17)], [SOK2, SOK, SOK, SOK, WEI2, SOK], 14, cap=W); lat(k, [(.11, .17), (.07, .3), (.1, .44), (.06, .5), (.24, .6), (.25, .63)], [WEI2, WEI, WEI2, WEI, WEI], 9, cap=W); lat(k, [(.05, .63), (.035, .78), (.1, .85)], WEI, 7, cap=W); [k.tube(0xc4e8f2, [(math.sin(a) * .06, .86, math.cos(a) * .06), (math.sin(a) * .2, .98, math.cos(a) * .2), (math.sin(a) * .36, .6, math.cos(a) * .36), (math.sin(a) * .4, .2, math.cos(a) * .4)], [.016, .016, .013, .008], 3) for a in [i / 6 * TAU for i in range(6)]]; lat(k, [(.02, .85), (.014, 1.1), (0, 1.16)], 0xd8f0f6, 5)
def parterre(k, p, w=1., d=.8, ry=0):
    """Broderie-Beet: Buchsband, Blumen in Spielerfarbe und Weiß, Kegelbäumchen"""
    with k.at(p, ry):
        bx(k, 0xe6d9b8, (0, 0, 0), (w - .03, .065, d - .03)); [bx(k, 0x3f7a45, (0, .0, e * (d / 2 - .03)), (w, .12, .06)) for e in (1, -1)]; [bx(k, 0x3f7a45, (e * (w / 2 - .03), 0, 0), (.06, .12, d - .12)) for e in (1, -1)]; [k.tube(0x4f8a45, [(e * w * .36, .07, -d * .3), (e * w * .12, .07, -d * .2), (e * w * .1, .07, d * .05), (e * w * .32, .07, d * .12), (e * w * .34, .07, d * .3), (e * w * .1, .07, d * .32)], .03, 4) for e in (1, -1)]; [k.ball((T, WEI)[i % 2], (x * w, .075, z * d), .042, 0, m=mt((T, WEI)[i % 2])) for i, (x, z) in enumerate(((.23, -.05), (-.23, -.05), (.22, .22), (-.22, .22), (.38, 0), (-.38, 0)))]; k.cone(0x3a7040, (0, .04, 0), .09, .36, 7)
def fiaker(k, p, ry=0, s=1., kutscher=True):
    """Fiaker: zwei Schimmel vor offener schwarzer Kutsche mit Verdeck in Spielerfarbe, Kutscher mit Melone"""
    with k.at(p, ry, s):
        for x in (.15, -.15): nag(k, (x, 0, .62), 0, 0xece6da, .84, False, 0xc9c2b4); k.beam(0x2b2523, (x, .43, .38), (x, .43, .84), .2, .03, 0); k.beam(T, (x - .1, .4, .72), (x + .1, .4, .72), .04, .05, 0, 't')
        k.rod(HOB, (0, .3, .2), (0, .36, .95), .017, 4); [rad61(k, (e * .24, r, z), r) for z, r in ((.12, .14), (-.5, .2)) for e in (1, -1)]
        S = [(-.62, .52), (-.6, .3), (-.42, .2), (-.12, .2), (.02, .3), (.06, .42)]; V = [(e * .17, y, z) for e in (1, -1) for z, y in S]; k.add(V, [tuple(range(6)), tuple(range(11, 5, -1))] + [(i, 6 + i, 7 + i, i + 1) for i in range(5)] + [(i + 1, 7 + i, 6 + i, i) for i in range(5)], 0x26242a, jit=.02); k.box(ROTP, (0, .32, -.46), (.3, .06, .2), b=0); k.box(ROTP, (0, .36, -.57), (.3, .18, .05), (-.15, 0, 0), b=0); k.box(HOB, (0, .42, .1), (.28, .04, .16), b=0); [k.beam(MES, (e * .175, .5, -.6), (e * .175, .33, -.1), .02, .012, 0) for e in (1, -1)]
        A = [(math.cos(a) * .24, math.sin(a) * .26) for a in (PI * 1.02, PI * .83, PI * .64, PI * .47)]
        for (a, b), (c, d) in zip(A, A[1:]): two_(k, [(-.2, .5 + b, -.44 + a), (.2, .5 + b, -.44 + a), (.2, .5 + d, -.44 + c), (-.2, .5 + d, -.44 + c)], T)
        [lat(k, [(.02, 0), (.035, .07), (.0, .1)], [GLOW, GUSS], 5, (e * .2, .42, .06), m=None) for e in (1, -1)]; kutscher and (lat(k, [(.07, .45), (.075, .56), (.05, .7)], 0x3a3640, 6, (0, 0, .1)), k.ball(HAUT, (0, .75, .1), .05, 0), lat(k, [(.075, .78), (.05, .785), (.045, .83), (0, .85)], [0x26242a, T, 0x26242a], 7, (0, 0, .1)), k.rod(HOB, (.08, .56, .16), (.16, .95, .4), .008, 3))
def rad61(k, p, r, c=MES):
    """Kutschenrad: Eisenreif und sechs Speichen, Achse x"""
    with k.at(p, PI / 2): lat(k, [(r, -.018), (r, .018), (r * .84, .018), (r * .84, -.018)], [0x26242a, c, c], 12, cap=False, rx=PI / 2); [k.beam(c, (math.cos(a) * -r * .88, math.sin(a) * -r * .88, 0), (math.cos(a) * r * .88, math.sin(a) * r * .88, 0), .022, .018, 0) for a in (0, PI / 3, 2 * PI / 3)]; k.cyl(0x26242a, (0, 0, -.035), .03, .07, 6, 1, (PI / 2, 0, 0))
def riesenrad(k, p, r=1.1, ry=0, n=8):
    """Riesenrad: Speichenrad mit geschlossenen Gondeln (abwechselnd Spielerfarbe und Kirschrot), Stützböcke, Kassenhäuschen"""
    H = r + .42
    with k.at(p, ry):
        bx(k, SOK, (0, 0, 0), (1.3, .07, .72))
        for e in (1, -1):
            [k.beam(GUSS, (x, .05, e * .3), (0, H, e * .17), .055, .055, 0) for x in (-.55, .55)]; k.beam(GUSS, (-.36, .53, e * .255), (.36, .53, e * .255), .035, .035, 0); P = [(math.sin(i / 16 * TAU) * r, H + math.cos(i / 16 * TAU) * r, e * .1) for i in range(17)]; k.tube(0xb9402f, P, .026, 4); k.tube(0xb9402f, [(x * .55, H + (y - H) * .55, z) for x, y, z in P[::2]], .016, 3); [k.rod(0xd9dde2, (0, H, e * .1), P[2 * i], .012, 3) for i in range(8)]
        k.rod(GUSS, (0, H, -.24), (0, H, .24), .06, 8); [k.ball(GOLD, (0, H, e * .26), .055, 0) for e in (1, -1)]
        for i in range(n): a = (i + .5) / n * TAU; x, y = math.sin(a) * r, H + math.cos(a) * r; k.rod(GUSS, (x, y, -.12), (x, y, .12), .016, 4); c = T if i % 2 == 0 else ROS; bx(k, c, (x, y - .27, 0), (.24, .2, .17), ohne=()); bx(k, GLOW, (x, y - .2, 0), (.2, .08, .176), m='g', ohne=()); bx(k, WEI, (x, y - .07, 0), (.27, .025, .2), ohne=()); k.rod(GUSS, (x, y - .06, 0), (x, y, 0), .012, 3)
def konditorei(k, p, w=.7, h=.5, ry=0):
    """Schaufenster der Konditorei: Glasregal mit Torten, Krapfen und Gugelhupf"""
    with k.at(p, ry):
        bx(k, HOB, (0, 0, .07), (w + .06, .14, .16)); qd(k, 0x6b4a34, (0, .14, .004), (w, h)); [bx(k, 0xe9d9b4, (0, .14 + h * t, .06), (w, .018, .11), ohne=()) for t in (.0, .48)]; [bx(k, WEI, (e * (w / 2 + .015), .14, .07), (.045, h, .15)) for e in (1, -1)]; bx(k, WEI, (0, .14 + h, .07), (w + .1, .05, .18), ohne=())
        for j in range(2):
            y = .158 + h * .48 * j
            for i in range(4):
                x = (i - 1.5) * w * .235; c, c2 = ((0x5a3320, 0x3f2418), (0xf6e0e4, ROS), (0xd9a45a, WEI), (0xf3e6c4, 0x5f9a4a))[(i + j * 2) % 4]; lat(k, [(w * .085, 0), (w * .085, .06)], c, 8, (x, y, .06), cap=c2); k.ball(ROS if (i + j) % 2 else WEI, (x, y + .072, .06), .016, 0)
def stand61(k, p, ry=0, art='brezn', w=1.05):
    """Kirtagstand: gestreifte Plane, Theke mit Brezn, Kürbissen, Lebkuchenherzen oder Loden"""
    with k.at(p, ry):
        [k.rod(HOB, (x * w / 2, 0, z), (x * w / 2, .96 if z < 0 else .76, z), .03, 5) for x in (1, -1) for z in (-.3, .3)]; awn(k, (0, .98, -.34), w + .16, .74, .22, 6, T, WEI); bx(k, HOC, (0, .3, .05), (w - .06, .05, .46), ohne=()); bx(k, HOA, (0, 0, .05), (w - .14, .3, .36)); edelweiss(k, (0, .16, .234), .09, 0, 0)
        for i in range(4):
            x = -w / 2 + w * (i + .5) / 4
            if art == 'brezn': k.tube(0xb06a32, [(x - .06, .37, .1), (x - .08, .37, .0), (x, .37, .05), (x + .08, .37, .0), (x + .06, .37, .1), (x, .37, .0), (x - .06, .37, .1)], .016, 4); i % 2 and k.blob(0xc98a4a, (x, .39, -.06), (.08, .045, .06), 0, 0)
            elif art == 'kuerbis': [k.blob(c, (x + q * .05, .4, .04 + q * .05), (.062, .05, .062), 0, .05) for q, c in ((1, 0xe88a2c), (-1, 0x7f9a45))]
            elif art == 'herz': [k.add([(x + a * .06, .5 + b * .06, .2) for a, b in ((0, -1), (.9, .1), (.5, .75), (0, .4), (-.5, .75), (-.9, .1))], [(0, 1, 2, 3), (0, 3, 4, 5)], (0x9a5a2c, ROS)[i % 2], jit=0), k.rod(WEI, (x, .54, .2), (x, .82, .24), .006, 3)]; lat(k, [(.06, 0), (.07, .1)], 0xd9a45a, 7, (x, .35, .0), cap=(ROS, WEI)[i % 2])
            else: bx(k, (T, GRL, 0x8a857c, T)[i], (x, .35, .05), (.18, .1 + .05 * (i % 2), .3), ohne=())
def weinstock(k, p, n=4, ry=0, l=1.2):
    """Rebzeile an Pfählen mit blauen Trauben"""
    with k.at(p, ry):
        [k.rod(HOB, (0, .34 + .14 * j, -l / 2), (0, .34 + .14 * j, l / 2), .008, 3) for j in range(2)]
        for i in range(n): z = -l / 2 + l * (i + .5) / n; k.rod(HOB, (0, 0, z), (0, .58, z), .02, 4); k.blob(mix(0x6f9a3c, 0x8db04c, k.R()), (0, .4, z), (.09, .13, .14), 0, .12); [k.cone(0x5a3f7a, (e * .08, .4, z + e * .04), .035, -.11, 5) for e in (1, -1)]
# ====================================================================== Haupthallen
def hall_0_61(k):                                                       # Almhof: großer Einfirsthof mit Zwiebeltürmchen, Stadel, Heuharpfe, Maibaum, Kuh am Brunnentrog
    bod(k, 5.85, 5.85, WIE); pfl(k, (0, 0, 1.25), 2.6, 2.3, PF, PF2, .44)
    alm61(k, (-.35, 0, -1.05), 2.75, 2.35, .72, .62, 1.05, 0, 0., .55, True, 3, 5); kamin61(k, (-1.0, 1.95, -1.5), .62)
    with k.at((1.98, 0, -1.35), 0): bruch(k, (0, 0, 0), 1.2, .32, 1.7, 0, SOK2, 14); bretter(k, 1.2, .32, .95, 1.7); schopf61(k, (0, .95, 0), 1.2, 1.7, .62, .2, .22, LS, 3, .32, .6); qd(k, HOB, (0, .34, .864), (.62, .56)); [k.beam(HOC, (e * .28, .37, .872), (0, .87, .872), .045, .02, 0) for e in (1, -1)]; hayb(k, (0, 0, 1.15), .3)
    harpfe(k, (1.95, 0, .85), PI / 2 - .12, 1.5, 1.05); maibaum(k, (-1.95, 0, 1.45), 3.1); trog27(k, (.95, 0, 1.95), -.35, .95); kuh(k, (.75, 0, 1.4), 1.9, .95, 0x9a6a42); kuh(k, (2.35, 0, 1.85), 2.8, .95, 0xb98a5c, None, True); [heu61(k, p, s) for p, s in (((-2.45, 0, .55), .95), ((-2.4, 0, .05), .8))]
    [fahne61(k, (x, 0, 1.1), 1.95, .36, .98, r, z) for x, r, z in ((-1.5, .01, 'edel'), (.75, PI, 'krone'))]; lt61(k, (-.75, 0, 1.55), .3, T); lt61(k, (-.45, 0, 1.75), -1.0, ROS, .95, 'frau', haut=0xdba97e); [tanne(k, (x, 0, z), s) for x, z, s in ((-2.45, -2.4, 1.25), (-2.55, -1.5, .95), (2.6, -2.5, 1.05))]; k.mark('spots', (0, 0, 2.65), PI)
def hall_1_61(k):                                                       # Landhaus der Marktstadt: Laubengang, Schweifgiebel, Rautendach in Kupfer und Gelb, Zwiebelturm mit Uhr, Alpenhaus als Flügel, Brunnen
    bod(k, 5.85, 5.85, mix(WIE, PF2, .5)); pfl(k, (0, 0, 1.15), 4.6, 2.9, PF, PF2, .42)
    with k.at((.75, 0, -1.3)):
        w, h, d, rh = 2.7, 1.6, 1.9, 1.25; z = d / 2; bx(k, SOK, (0, 0, 0), (w + .08, .12, d + .08)); bx(k, KG3, (0, .12, 0), (w, .7, d)); bx(k, KG, (0, .82, 0), (w, h - .82, d)); bx(k, WEI, (0, .8, 0), (w + .06, .05, d + .06), ohne=()); [bx(k, WEI, (x * (w / 2 - .05), .85, y * (d / 2 - .05)), (.14, h - .87, .14)) for x in (1, -1) for y in (1, -1)]; bx(k, WEI, (0, h - .06, 0), (w + .1, .07, d + .1), ohne=())
        arkade(k, (0, .04, z + .004), w - .3, .74, 5, 0, WEI, 0x5a4a3a, .04); [fenster61(k, (x, 1.0, z), .19, .36, 0, 1) for x in (-1.05, -.52, 0, .52, 1.05)]; [fenster61(k, (x, y, -z), .18, .3, PI, 5) for x in (-.9, -.3, .3, .9) for y in (.32, 1.02)]; [fenster61(k, (e * w / 2, y, q), .18, .3, e * PI / 2, 5) for e in (1, -1) for q in (-.45, .45) for y in (.32, 1.02)]
        rf(k, LS, (0, h, 0), w - .2, d, rh, .16, 0, 5, .3, None, None, -.02, HOB); traufe(k, (0, h, 0), w - .24, d, rh, .16); [schweif61(k, (e * (w / 2 - .07), h, 0), d + .16, rh + .28, e * PI / 2, .16, KG, z_) for e, z_ in ((1, 'krone'), (-1, None))]; [auge61(k, (x, h + .3, z - .22), 0, .27, .5) for x in (-.75, .75)]
        with k.at((0, h, z - .02)): schweif61(k, (0, 0, 0), 1.0, .95, 0, .16, KG, 'edel'); rf(k, LS, (0, .02, -.55), 1.0, .72, .56, .0, PI / 2, 2, .3, None, None, .02, HOB)
        tor61(k, (0, 0, z + .03), .34, .5, 2)
    turm61(k, (-1.0, 0, -1.2), .88, 2.75, 1.35, 3, True, KG, True); alm61(k, (-2.13, 0, -1.35), 1.3, 1.6, .62, .5, .6, 0, 0., None, True, 2, 3, .2, .22, False); kamin61(k, (1.4, 2.15, -1.75), .72)
    brunnen61(k, (1.55, 0, 1.25), .52); stand61(k, (-1.75, 0, .95), .5, 'brezn', 1.0); maibaum(k, (-.55, 0, 1.9), 2.6, .95); [sck(k, p, .9) for p in ((-2.35, 0, 1.5), (-2.15, 0, 1.62))]
    lt61(k, (.35, 0, .45), .2, T, 1.05, 'kask', True); lt61(k, (.55, 0, 1.75), -.6, 0x6b4a7a, 1., 'zyl', haut=0xc89468); lt61(k, (.25, 0, 1.9), .8, T, .97, 'frau'); [fahne61(k, (x, 0, z), 2.1, .38, 1.1, r, q) for x, z, r, q in ((-.4, .35, .01, 'edel'), (2.55, .1, PI, 'krone'))]; [formbaum(k, (x, 0, z), s, 'kegel') for x, z, s in ((2.42, 1.95, .9), (-2.3, 2.05, .85))]; laterne61(k, (1.0, 0, 2.5)); k.mark('spots', (0, 0, 2.7), PI)
def pavillon61(k, p, w=.95, d=1.15, h=.95, ry=0):
    """Eckpavillon mit kleiner Zwiebel auf dem Mansarddach"""
    with k.at(p, ry): bau61(k, (0, 0, 0), w, h, d, .55, 0, KG, 1, 2, 0., True, 0, KUP3, 2, art=0, stufen=1); zwiebel61(k, (0, h + .5, 0), .2, .62, 8, KUP3, False)
def hall_2_61(k):                                                       # Lustschloss: langer gelber Hauptbau mit Schweifgiebel, zwei Zwiebeltürme, Eckpavillons, Ehrenhof mit Schalenbrunnen, Beeten und Fiaker
    bod(k, 5.9, 5.9, mix(KIE, WEI, .15)); pfl(k, (0, 0, 1.35), 2.2, 2.7, PF, PF2, .44)
    bau61(k, (0, 0, -1.55), 4.7, 1.85, 1.7, 1.05, 0, KG, 3, 9, 1.55, True, 4, KUP3, 3, 1.15, 0, 'krone', 1, .16, True, eg=.4)
    [turm61(k, (e * 1.22, 0, -1.35), .74, 2.75, 1.2, 4) for e in (1, -1)]; [pavillon61(k, (e * 2.28, 0, .2)) for e in (1, -1)]
    brunnen61(k, (0, 0, 1.35), .56, 1.1); [parterre(k, (e * 1.75, 0, 1.75), 1.15, 1.15) for e in (1, -1)]; fiaker(k, (.78, 0, 1.2), 0.05, .9)
    [fahne61(k, (e * 1.02, 0, .25), 2.3, .4, 1.2, .01 if e < 0 else PI, 'krone') for e in (1, -1)]; [lt61(k, (e * .5, 0, -.15), 0, T, 1.08, 'baer', True) for e in (1, -1)]; lt61(k, (-.75, 0, 1.75), .7, 0x7a4a6a, 1., 'zyl'); lt61(k, (-.95, 0, 2.0), .6, T, .97, 'frau', haut=0xb98058); [laterne61(k, (e * .98, 0, 2.6), 1.0) for e in (1, -1)]; [formbaum(k, (e * x, 0, z), s, a) for e in (1, -1) for x, z, s, a in ((2.5, .98, .7, 'kugel'), (1.05, .72, .75, 'kugel'))]; k.mark('spots', (0, 0, 2.8), PI)
# ====================================================================== Wohnhäuser
def fhome_61_0(k):                                                      # a: Alm mit Zwiebeltürmchen, Heumandl, Ziege, Zaun
    bod(k, 2.85, 2.85, WIE); alm61(k, (-.2, 0, -.5), 1.6, 1.3, .52, .42, .62, 0, 0., .25, True, 2, 3, .22, .24, False); kamin61(k, (.25, 1.2, -.85), .42, .17); heu61(k, (1.0, 0, .2), .95); kuh(k, (.75, 0, .95), -1.9, .8, 0x9a6a42, None, True); fahne61(k, (-1.15, 0, .55), 1.35, .27, .7)
def blumen_(k, p, n=7, r=.24, C=(T, WEI, MES)):
    """Blumenbeet mit Holzrand"""
    x, y, z = p; bx(k, 0x7a5536, (x, 0, z), (r * 2.2, .075, r * 1.5)); [(k.cone(0x4f8a45, (x + a, .05, z + b), .045, .1, 4), k.ball(C[i % 3], (x + a, .16, z + b), .034, 0, m=mt(C[i % 3]))) for i in range(n) for a, b in (((i / (n - 1) - .5) * r * 1.8, (.06, -.06)[i % 2]),)]
def fhome_61_0_b(k):                                                    # b: Bergbauernhof quer zum Hang: First längs zur Straße, Laube über die ganze Breite, Harpfe
    bod(k, 2.85, 2.85, WIE)
    with k.at((-.1, 0, -.6)):
        w, d, h0, H = 1.9, 1.1, .5, .92; bruch(k, (0, 0, 0), w, h0, d, 0, 0xb3ab9c, 20); bretter(k, w + .05, h0, H, d + .05); rf(k, LS, (0, H, 0), w, d + .05, .6, .2, 0, 4, .3, None, T, .2, HOB); [giebel(k, (e * w / 2, H - .02, 0), d, .6, PI / 2) for e in (1, -1)]
        btuer(k, (.3, 0, d / 2 + .022), .28, .34); [fen61(k, (x, .2, d / 2 + .024), .15, .17, 0, True, False) for x in (-.55,)]; [fen61(k, (x, h0 + .14, d / 2 + .025), .14, .16, 0, False, False) for x in (-.65, 0, .65)]; balkon61(k, d / 2 + .025, h0 + .02, w * .92, .22, .14); [fen61(k, (x, .22, -d / 2 - .024), .14, .16, PI, False, False) for x in (-.5, .5)]; [fen61(k, (e * (w / 2 + .025), h0 + .12, 0), .15, .17, e * PI / 2, True, False) for e in (1, -1)]; kamin61(k, (-.5, H + .3, -.2), .5, .17); zwiebel61(k, (.55, H + .56, 0), .13, .36, 8, KUP3, False)
    harpfe(k, (.75, 0, .75), .08, .95, .78); [gans(k, (x, 0, z), r) for x, z, r in ((-.4, .65, .3), (-.15, .85, 1.4))]; trog27(k, (-.8, 0, .85), .3, .62); tanne(k, (1.2, 0, -1.2), .85); fahne61(k, (1.22, 0, .15), 1.35, .27, .7, PI)
def fhome_61_0_c(k):                                                    # c: Weinbauernhaus: niedriges gelbes Haus mit Strohbuschen über dem Tor, Rebzeilen, Heurigentisch
    bod(k, 2.85, 2.85, mix(WIE, KIE, .4))
    with k.at((-.45, 0, -.45)):
        w, L, h = 1.25, 1.6, .78; bx(k, SOK, (0, 0, 0), (w + .06, .12, L + .06)); bx(k, KG, (0, .12, 0), (w, h - .12, L)); rf(k, LS, (0, h, 0), L, w, .66, .13, PI / 2, 4, .28, None, None, -.03, HOB); traufe(k, (0, h, 0), L - .06, w, .66, .13, PI / 2); schweif61(k, (0, h - .02, L / 2 - .05), w + .2, .92, 0, .13, KG, 'edel'); schweif61(k, (0, h - .02, -L / 2 + .05), w + .2, .92, PI, .13, KG, None)
        tor61(k, (.28, 0, L / 2), .34, .42, 1); fenster61(k, (-.3, .3, L / 2), .19, .26, 0, 5); blumenkasten(k, (-.3, .21, L / 2 + .02), .26); [fenster61(k, (e * w / 2, .3, z), .17, .24, e * PI / 2, 5) for e in (1, -1) for z in (-.42, .3)]; fenster61(k, (0, .3, -L / 2), .18, .24, PI, 5); k.rod(HOB, (.28, .72, L / 2), (.28, .8, L / 2 + .3), .013, 4); k.ball(0x4f8a45, (.28, .68, L / 2 + .28), .085, 0); kamin61(k, (-.2, h + .32, -.35), .5, .17)
    [weinstock(k, (x, 0, -.5), 4, 0, 1.35) for x in (.62, .95, 1.25)]; bx(k, HOC, (.55, .24, .85), (.6, .035, .26), ohne=()); [bx(k, HOA, (.55 + e * .24, 0, .85), (.04, .25, .2)) for e in (1, -1)]; [bx(k, HOA, (.55, .12, .85 + e * .24), (.6, .03, .1), ohne=()) or [bx(k, HOB, (.55 + q * .24, 0, .85 + e * .24), (.04, .12, .08)) for q in (1, -1)] for e in (1, -1)]; jug(k, (.45, .275, .85), .5); lat(k, [(.03, .275), (.035, .34)], 0xe9e2b0, 6, (.7, 0, .82)); bar(k, (1.15, 0, .55), .75); fahne61(k, (-1.22, 0, .85), 1.35, .27, .7)
def fhome_61_1(k):                                                      # a: Marktbürgerhaus: gelb, geschweifter Giebel, Erker mit Zwiebel, Läden
    bod(k, 2.9, 2.9, mix(WIE, PF2, .5)); pfl(k, (0, 0, .85), 2.2, .9, PF, PF2, .36)
    with k.at((-.15, 0, -.45)):
        w, L, h = 1.5, 1.6, 1.4; z = L / 2; bx(k, SOK, (0, 0, 0), (w + .06, .12, L + .06)); bx(k, KG3, (0, .12, 0), (w, .56, L)); bx(k, KG, (0, .68, 0), (w, h - .68, L)); bx(k, WEI, (0, .66, 0), (w + .05, .045, L + .05), ohne=()); [bx(k, WEI, (x * (w / 2 - .04), .7, y * (z - .04)), (.12, h - .7, .12)) for x in (1, -1) for y in (1, -1)]; rf(k, LS, (0, h, 0), L, w, .82, .14, PI / 2, 5, .28, None, None, -.03, HOB); traufe(k, (0, h, 0), L - .06, w, .82, .14, PI / 2); schweif61(k, (0, h, z - .06), w + .1, 1.12, 0, .15, KG, 'edel'); schweif61(k, (0, h, -z + .06), w + .1, 1.12, PI, .15, KG, None)
        tor61(k, (-.35, 0, z), .34, .42, 2); fenster61(k, (.3, .26, z), .22, .26, 0, 5); [fenster61(k, (x, .86, z), .18, .32, 0, 1) for x in (-.45,)]; [fenster61(k, (e * w / 2, y, q), .17, .28, e * PI / 2, 5) for e in (1, -1) for q in (-.4, .35) for y in (.26, .88)]; [fenster61(k, (x, y, -z), .17, .28, PI, 5) for x in (-.36, .36) for y in (.26, .88)]
        with k.at((.32, 0, z + .1)): stumpf(k, WEI2, (0, .6, 0), .18, .06, .5, .3, .16); bx(k, KG3, (0, .76, 0), (.46, .5, .3)); [fenster61(k, (0, .86, .15), .2, .28)]; [fenster61(k, (e * .23, .88, 0), .1, .26, e * PI / 2) for e in (1, -1)]; bx(k, WEI, (0, 1.26, 0), (.52, .05, .36), ohne=()); zwiebel61(k, (0, 1.31, 0), .23, .5, 8, KUP3, False)
        kamin61(k, (-.35, h + .35, -.4), .5, .18)
    beet_(k, (1.05, 0, -.3)); lt61(k, (.65, 0, .85), -.5, T, 1., 'frau'); laterne61(k, (-1.15, 0, 1.0), .8); formbaum(k, (1.15, 0, -1.1), .8, 'kegel'); fahne61(k, (1.2, 0, .7), 1.65, .3, .85, PI)
def beet_(k, p, w=.55, d=.95):
    """Gemüsebeet mit Kraut und Kürbissen"""
    x, y, z = p; bx(k, 0x6d4c33, (x, 0, z), (w, .07, d)); [k.ball((0x7fae5a, 0x8f6aa0, 0xe88a2c)[(i + j) % 3], (x + (i - .5) * w * .5, .1, z + (j - 1) * d * .3), .075, 0) for i in range(2) for j in range(3)]
def fhome_61_1_b(k):                                                    # b: Salzkammergut-Haus: hoher weißer Sockel, zwei Balkone, Holz und Garten
    bod(k, 2.9, 2.9, WIE); alm61(k, (-.1, 0, -.5), 1.75, 1.6, .72, .62, .8, 0, -.35, .4, True, 3, 4, .26, .28, True, laden=False); balkon61_(k); kamin61(k, (.45, 1.75, -.95), .5, .19); blumen_(k, (.75, 0, .95)); holzbeige(k, (1.15, 0, -.35), .55, PI / 2); lt61(k, (.15, 0, .85), .3, T); formbaum(k, (-1.2, 0, .75), .65, 'kugel'); tanne(k, (1.18, 0, .28), .6); fahne61(k, (-1.18, 0, .3), 1.65, .3, .85, .01, 'lyra')
def balkon61_(k):
    with k.at((-.1, 0, -.5)): balkon61(k, .825, 1.36, 1.0, .2, .13, True)
def fhome_61_1_c(k):                                                    # c: Vierkanthof im Kleinen: gelbes Haus quer, Torbogen und Stadel, Hof mit Brunnen
    bod(k, 2.9, 2.9, WIE); pfl(k, (.1, 0, .45), 1.4, 1.3, PF, PF2, .36)
    with k.at((0, 0, -.85)):
        w, d, h = 2.3, .95, 1.12; z = d / 2; bx(k, SOK, (0, 0, 0), (w + .06, .12, d + .06)); bx(k, KG, (0, .12, 0), (w, h - .12, d)); bx(k, WEI, (0, .62, 0), (w + .03, .04, d + .03), ohne=()); rf(k, LS, (0, h, 0), w - .1, d, .72, .13, 0, 4, .28, None, None, .0, HOB); traufe(k, (0, h, 0), w - .12, d, .72, .13); [schweif61(k, (e * (w / 2 - .06), h - .02, 0), d + .16, .95, e * PI / 2, .14, KG, 'krone' if e > 0 else None) for e in (1, -1)]; tor61(k, (0, 0, z), .34, .4, 1); [fenster61(k, (x, y, z), .17, .22, 0, 5) for x in (-.8, .8) for y in (.28, .76)]; fenster61(k, (0, .8, z), .17, .2, 0, 5); [fenster61(k, (x, y, -z), .17, .22, PI, 5) for x in (-.7, 0, .7) for y in (.28, .76)]; [fenster61(k, (e * w / 2, .5, 0), .17, .28, e * PI / 2, 5) for e in (1, -1)]; kamin61(k, (.6, h + .4, -.1), .5, .18)
    with k.at((-1.02, 0, .32)): bretter(k, .62, .0, .66, 1.05); rf(k, LS, (0, .66, 0), 1.05, .62, .36, .12, PI / 2, 3, .28, None, T, .12, HOB); [k.gablewall(HOA, (0, .65, e * .52), .62, .36, .05) for e in (1, -1)]; qd(k, HOB, (0, .02, .56), (.36, .46)); [k.beam(HOC, (e * .16, .04, .566), (-e * .16, .46, .57 + e * .003), .04, .012, 0) for e in (1, -1)]
    trog27(k, (.75, 0, .3), PI / 2, .7); gans(k, (.2, 0, .75), .5); gans(k, (.4, 0, .95), 1.2); heu61(k, (-.95, 0, 1.1), .6); weinstock(k, (1.2, 0, .3), 4, 0, 1.2); fahne61(k, (.75, 0, 1.15), 1.6, .3, .82, PI)
def fhome_61_2(k):                                                      # a: Wiener Bürgerpalais: drei Stockwerke, Mansarde in Kupfer, Ochsenaugen, Portal
    bod(k, 2.95, 2.95, PF2); pfl(k, (0, 0, 1.0), 2.6, .75, PF, PF2, .36); bau61(k, (0, 0, -.4), 2.05, 1.95, 1.6, .78, 0, KG, 3, 5, .82, True, 2, KUP3, 3, .72, 0, 'lyra', 1, .1, eg=.38); [formbaum(k, (e * 1.1, 0, .9), .62, 'kugel') for e in (1, -1)]; laterne61(k, (.62, 0, 1.2), .85); lt61(k, (-.4, 0, 1.15), .4, T, 1., 'frau'); lt61(k, (-.65, 0, 1.2), 1.2, 0x3f4a63, 1., 'zyl'); fahne61(k, (-1.28, 0, .75), 1.85, .3, .95)
def fhome_61_2_b(k):                                                    # b: Eckhaus mit rundem Erkerturm und Doppelzwiebel, graues Mansarddach, Ladenmarkise
    bod(k, 2.95, 2.95, PF2); pfl(k, (0, 0, 1.0), 2.6, .75, PF, PF2, .36); bau61(k, (-.12, 0, -.4), 1.9, 1.75, 1.55, .72, 0, 0xf8e4b0, 3, 4, 0., False, 2, GRA3, 3, art=1, eg=.4, unten=WEI2)
    with k.at((.85, 0, .42)): n = 10; lat(k, [(.36, 0), (.36, .12), (.33, .12), (.33, .78), (.37, .8), (.37, .85), (.32, .85), (.32, 2.0), (.38, 2.03), (.38, 2.1)], [SOK, SOK, KG3, WEI, WEI, WEI, KG, WEI, WEI], n, ph=PI / n); [fenster61(k, (math.sin(a) * .317, y, math.cos(a) * .317), .13, .3, a) for a in (0, TAU / 5, -TAU / 5) for y in (.98, 1.5)]; [fenster61(k, (math.sin(a) * .325, .3, math.cos(a) * .325), .13, .3, a) for a in (0, TAU / 5)]; zwiebel61(k, (0, 2.1, 0), .33, 1.0, n)
    tor61(k, (-.12, 0, .375), .3, .42, 1); awn(k, (-.68, .74, .39), .62, .34, .14, 4, T, WEI); [bx(k, HOC, (-.68, .0, .62), (.5, .2, .2)), [k.ball((ROS, 0x7fae5a, MES, 0xe88a2c)[i], (-.86 + i * .12, .23, .62), .055, 0) for i in range(4)]]; laterne61(k, (.1, 0, 1.2), .85); lt61(k, (-.35, 0, 1.0), -.9, T, 1., 'frau', haut=0xc89468); formbaum(k, (-1.2, 0, 1.0), .6, 'kegel'); fahne61(k, (1.28, 0, 1.0), 1.7, .28, .9, PI)
def fhome_61_2_c(k):                                                    # c: Zinshaus mit Durchgang: zwei Häuser, eines gelb mit Schweifgiebel, eines weiß mit Balkon, Hofbaum
    bod(k, 2.95, 2.95, PF2); pfl(k, (0, 0, 1.0), 2.6, .75, PF, PF2, .36); bau61(k, (-.68, 0, -.4), 1.15, 1.7, 1.5, .5, 0, KG, 3, 3, .72, True, 0, KUP3, 3, .8, 0, 'edel', 0, .08, eg=.4); bau61(k, (.72, 0, -.45), 1.1, 1.95, 1.4, .72, 0, 0xf3ead2, 3, 3, 0., True, 2, GRA3, 3, art=0, eg=.36, unten=0xd8cdb4, laden=True)
    with k.at((.72, 0, .25)): bx(k, WEI2, (0, .84, .13), (.8, .05, .26), ohne=()); [k.beam(WEI, (e * .3, .66, .0), (e * .3, .84, .2), .06, .06, 0) for e in (1, -1)]; [bx(k, T, (x, .89, .245), (.055, .16, .02)) for x in [-.36 + i * .12 for i in range(7)]]; bx(k, GUSS, (0, 1.05, .245), (.82, .025, .04), ohne=()); blumenkasten(k, (0, .97, .25), .6)
    brunnen61(k, (.1, 0, .95), .26, .8); lt61(k, (-.6, 0, .95), .3, T, 1., 'zyl'); laterne61(k, (1.2, 0, 1.15), .85); fahne61(k, (-1.32, 0, .8), 1.8, .28, .9)
# ====================================================================== Volksbau: Wiener Kaffeehaus
def uniq_61(k):                                                         # Kaffeehaus: gelbes Stadthaus, hohe Bogenfenster, Markise, Schanigarten mit vier Marmortischen, Konditorei-Vitrine, dampfende Kanne als Hauszeichen
    bod(k, 4.45, 4.45, PF2); pfl(k, (0, 0, 1.25), 4.0, 1.7, PF, PF2, .4); w, d, h1, h = 3.5, 1.9, 1.05, 2.05
    with k.at((0, 0, -1.0)):
        z = d / 2; bx(k, SOK, (0, 0, 0), (w + .08, .12, d + .055)); bx(k, KG3, (0, .12, 0), (w, h1 - .12, d)); bx(k, KG, (0, h1, 0), (w, h - h1, d)); bx(k, WEI, (0, h1 - .02, 0), (w + .06, .06, d + .06), ohne=()); bx(k, WEI, (0, h - .07, 0), (w + .14, .09, d + .14), ohne=()); [bx(k, WEI, (x * (w / 2 - .05), .12, y * (z - .05)), (.16, h - .16, .16)) for x in (1, -1) for y in (1, -1)]
        [fenster61(k, (x, .28, z), .4, .42, 0, 4) for x in (-1.35, -.72, .72, 1.35)]; [qd(k, HOB, (x + e * .1, .3, z + .03), (.022, .4)) for x in (-1.35, -.72, .72, 1.35) for e in (1, -1)]; tor61(k, (0, 0, z), .44, .56, 2); [fenster61(k, (x, 1.24, z), .21, .42, 0, 1) for x in (-1.4, -.95, .95, 1.4)]; [fenster61(k, (x, 1.22, z + .06), .24, .4, 0, 4) for x in (-.3, .3)]; [pilaster(k, x, z, h1 + .04, h - .07, .1, .06, WEI) for x in (-.62, 0, .62)]
        [fenster61(k, (x, y, -z), .22, q, PI, 5) for x in (-1.2, -.6, 0, .6, 1.2) for y, q in ((.36, .4), (1.26, .4))]; [fenster61(k, (e * w / 2, y, q), .22, r, e * PI / 2, 5) for e in (1, -1) for q in (-.5, .45) for y, r in ((.36, .4), (1.26, .4))]
        mansard61(k, (0, h + .02, 0), w, d, .95, 0, KUP3, .14, T); schweif61(k, (0, h + .02, z), 1.36, 1.05, 0, .16, KG, None); lyra(k, (0, h + .52, z + .09), .26); [auge61(k, (x, h + .2, z - .02), 0, .3) for x in (-1.2, 1.2)]; rf(k, (KU, KU2, KU3, .3, .04, .02), (0, h + .02, z - .28), .5, .8, .52, 0, PI / 2, 2, .3, None, None, 0, KU2); [auge61(k, (x, h + .2, -z + .02), PI, .28) for x in (-.9, .9)]; kamin61(k, (-1.0, h + .72, -.3), .5, .22)
        [awn(k, (e * 1.06, h1 - .04, z + .03), 1.22, .5, .2, 7, T, WEI) for e in (1, -1)]; [k.rod(MES, (e * 1.06 + q * .57, h1 - .28, z + .5), (e * 1.06 + q * .57, h1 - .5, z + .04), .012, 4) for e in (1, -1) for q in (1, -1)]
        # Kanne am Ausleger, dampfend
        k.rod(GUSS, (0, h1 + .34, z + .06), (0, h1 + .34, z + .56), .02, 5); k.beam(GUSS, (0, h1 + .1, z + .06), (0, h1 + .33, z + .42), .02, .02, 0)
        with k.at((0, h1 - .1, z + .52)): [k.rod(GUSS, (e * .06, .3, 0), (e * .03, .44, 0), .009, 3) for e in (1, -1)]; lat(k, [(.09, 0), (.15, .05), (.16, .13), (.1, .25), (.075, .3), (.09, .33)], [MES, MES, T, MES, GOLD], 10, cap=0x5a3320); k.tube(MES, [(.14, .1, 0), (.21, .14, 0), (.22, .24, 0), (.27, .28, 0)], [.03, .026, .02, .016], 5); k.tube(MES, [(-.13, .06, 0), (-.23, .1, 0), (-.23, .22, 0), (-.1, .26, 0)], .017, 4); k.mark('smoke', (0, .4, 0))
    P = [(-1.45, .72, .3), (-.62, 1.35, -.4), (.72, 1.3, .9), (1.5, .75, 2.)]; G = [((0, T, 'zyl'), (1, ROS, 'frau')), ((1, 0x3f4a63, 'zyl'),), ((0, T, 'frau'), (2, 0x7a5a42, 'zyl')), ()]
    [tisch61(k, (x, 0, z), r, True, True, 3, g) for (x, z, r), g in zip(P, G)]; lt61(k, (.12, 0, .62), .3, T, 1.05, 'ober')
    with k.at((-1.95, 0, 1.55), .5): [k.rod(HOB, (e * .16, 0, 0), (e * .16, .72, 0), .016, 4) for e in (1, -1)]; [(k.rod(HOB, (-.18, y, .02), (.18, y, .02), .01, 3), [k.add([(x - .07, y, .03), (x + .07, y, .03), (x + .07, y - .19, .055), (x - .07, y - .19, .055)], [(0, 1, 2, 3)[::-1], (0, 1, 2, 3)], 0xf6f3ea, jit=0) for x in (-.085, .085)], [bx(k, 0x6f6a62, (x, y - .05 - j * .04, .046 + j * .004), (.1, .012, .012)) for x in (-.085, .085) for j in range(3)]) for y in (.7, .44)]
    with k.at((1.78, 0, -.62), PI / 2): konditorei(k, (0, 0, .0), .62, .56)
    [formbaum(k, (e * 2.0, 0, .12), .55, 'kugel') for e in (1, -1)]; [laterne61(k, (e * 1.98, 0, 1.98), .95) for e in (1, -1)]; [blumen_(k, (e * 1.25, 0, 2.02), 7, .3) for e in (1, -1)]; [banner61(k, (e * 1.175, 1.86, -.045), .2, .6, 0, 'lyra') for e in (1, -1)]; k.mark('spots', (0, 0, 1.0), PI); [k.mark('spots', (x, 0, z), PI) for x, z in ((-1.0, 1.9), (1.0, 1.9))]
# ====================================================================== Bauten
def schiess61(k, p, ry=0, s=1., c=GRL):
    """Gemalte Schützenscheibe: Holzrund mit Kranz, Ringen und Blume auf Bock"""
    with k.at(p, ry, s): [k.beam(HOB, (e * .2, 0, .06), (e * .06, .95, 0), .05, .05, 0) for e in (1, -1)]; k.beam(HOB, (0, 0, -.32), (0, .8, -.02), .05, .05, 0); lat(k, [(0, 0), (.33, 0), (.33, .05)], [HOC, HOA], 14, (0, .62, .03), rx=PI / 2, cap=WEI); [disc(k, q, (0, .62, .083 + i * .003), r, 14) for i, (r, q) in enumerate(((.29, c), (.24, WEI), (.17, T), (.1, WEI)))]; edelweiss(k, (0, .62, .096), .085); k.rod(HOB, (.12, .74, .1), (.14, .77, .34), .009, 3)
def spiesse(k, p, ry=0, n=5, w=.8, h=1.25):
    """Gestell mit Spießen, Wimpel in Spielerfarbe"""
    with k.at(p, ry):
        [k.rod(HOB, (e * w / 2, 0, 0), (e * w / 2, .62, 0), .03, 5) for e in (1, -1)]; k.rod(HOC, (-w / 2, .58, 0), (w / 2, .58, 0), .02, 4); k.rod(HOC, (-w / 2, .2, 0), (w / 2, .2, 0), .02, 4)
        for i in range(n): x = -w / 2 + w * (i + .5) / n; k.rod(HOC, (x, .03, .1), (x, h, -.07), .013, 4); k.cone(STEEL, (x, h, -.07), .024, .15, 4); i % 2 == 0 and k.add([(x, h - .02, -.068), (x + .13, h - .07, -.06), (x, h - .13, -.06)], [(0, 1, 2), (2, 1, 0)], T, 't', jit=0)
def n61_barracks_0(k):                                                  # Landsturm: Blockhaus mit offener Waffenlaube, Spießgestell, Strohpuppen, Trommel
    bod(k, 4.45, 4.45, WIE); pfl(k, (.2, 0, .95), 2.6, 1.5, 0xc9b48a, 0xb89f74, .5); alm61(k, (-.9, 0, -.95), 1.9, 1.75, .6, .48, .72, 0, 0., .35, True, 3, 4, .24, .26, False); kamin61(k, (-1.4, 1.45, -1.35), .5, .18)
    with k.at((1.15, 0, -1.05)): [bx(k, HOB, (x, 0, z), (.09, .95, .09)) for x in (-.65, .65) for z in (-.5, .5)]; bx(k, HOA, (0, 0, -.5), (1.3, .9, .07)); rf(k, LS, (0, .95, 0), 1.3, 1.05, .48, .16, 0, 3, .3, None, T, .12, HOB); [giebel(k, (e * .65, .94, 0), 1.05, .46, PI / 2) for e in (1, -1)]; [k.rod(HOC, (x, .05, -.3), (x, .85, -.43), .014, 4) for x in (-.4, -.2, 0, .2, .4)]; [k.cone(STEEL, (x, .8, -.42), .025, .14, 4) for x in (-.4, -.2, 0, .2, .4)]; crate(k, (-.35, 0, .1), .34); bar(k, (.35, 0, .1), .8)
    [puppe31(k, (x, 0, z), r) for x, z, r in ((1.2, .35, -.3), (1.75, .75, -.6))]; spiesse(k, (-1.55, 0, .75), .15, 5, .85, 1.3); trommel(k, (.45, 0, 1.35)); lt61(k, (.35, 0, .55), 1.2, T); lt61(k, (.8, 0, 1.2), .5, T, 1., haut=0xc89468); lt61(k, (-.35, 0, 1.45), .2, 0x7a5a42, 1.); fahne61(k, (-.15, 0, .15), 1.9, .34, .95); fahne61(k, (2.05, 0, 1.45), 1.7, .32, .85, PI, 'krone'); tanne(k, (-1.95, 0, -1.95), 1.); k.mark('spots', (0, 0, 1.75), PI)
def schild61(k, p, ry=0):
    """Schilderhaus: schräg gestreift in Spielerfarbe und Gelb, Kupferspitze"""
    with k.at(p, ry):
        bx(k, WEI, (0, 0, 0), (.4, .78, .36)); qd(k, 0x4a3a2c, (0, .03, .184), (.22, .58)); disc_half(k, 0x4a3a2c, (0, .605, .184), .11, 7)
        for e in (1, -1): [k.add([(e * .204, y, .18), (e * .204, y, -.18), (e * .204, y + .13, -.18), (e * .204, y + .13, .18)][::1 if e > 0 else -1], [(0, 1, 2, 3)], T, 't', jit=0) for y in (.08, .34, .6)]
        [qd(k, T, (e * .155, y, .183), (.075, .1)) for e in (1, -1) for y in (.08, .34, .6)]; bx(k, WEI, (0, .78, 0), (.5, .04, .46), ohne=()); stumpf(k, KU, (0, .82, 0), .5, .46, .2, .18, .14); stumpf(k, KU2, (0, .96, 0), .2, .18, .02, .02, .2); k.ball(GOLD, (0, 1.17, 0), .04, 0)
def n61_barracks_1(k):                                                  # Kaserne: langer gelber Bau mit Torrisalit, Schilderhäuser, Exerzierplatz, Musketen, Kanone
    bod(k, 4.45, 4.45, mix(KIE, PF2, .4)); pfl(k, (0, 0, .95), 3.6, 1.9, PF, PF2, .42); bau61(k, (0, 0, -1.15), 3.85, 1.45, 1.45, .85, 0, KG, 2, 7, 1.0, True, 4, GRA3, 3, .82, 0, 'krone', 1, .14); zwiebel61(k, (0, 2.27, -1.2), .27, .8, 8)
    [schild61(k, (e * .98, 0, .1)) for e in (1, -1)]; [gewehre(k, (x, 0, z), r) for x, z, r in ((-1.45, .7, .3), (1.5, 1.35, -.2))]; kanone31(k, (-1.5, 0, 1.45), .25); kugeln(k, (-.95, 0, 1.75)); trommel(k, (1.1, 0, .85)); [lt61(k, (e * .98, 0, .42), 0, T, 1.02, 'kask', True) for e in (1, -1)]; [lt61(k, (x, 0, 1.15), .1, T, 1.02, 'kask', True, h) for x, h in ((-.45, HAUT), (0, 0xc89468), (.45, HAUT))]; [fahne61(k, (e * 1.85, 0, .05), 2.05, .36, 1.0, .01 if e < 0 else PI, 'krone') for e in (1, -1)]; k.mark('spots', (0, 0, 1.8), PI)
def n61_range_0(k):                                                     # Schießstand: offene Hütte mit Bögen, gemalte Scheiben vor Heumandl, Edelweißwiese
    bod(k, 4.45, 4.45, WIE)
    with k.at((-1.1, 0, -1.0)): bruch(k, (0, 0, 0), 1.7, .3, 1.3, 0, SOK2, 14); bretter(k, 1.7, .3, 1.0, .5); [bx(k, HOB, (x, .3, .58), (.09, .72, .09)) for x in (-.78, 0, .78)]; rf(k, LS, (0, 1.02, .02), 1.7, 1.3, .62, .2, 0, 4, .3, None, T, .16, HOB); [giebel(k, (e * .83, 1.0, .02), 1.25, .58, PI / 2) for e in (1, -1)]; [k.tube(HOC, [(x, .42, .3), (x + .1, .62, .28), (x + .1, .78, .28), (x, .98, .3)], .014, 4) for x in (-.55, -.3, .25, .5)]; [bx(k, T, (x, .32, .6), (.66, .26, .03), ohne=(0,)) for x in (-.39, .39)]; [qd(k, GOLD, (x, .54, .617), (.66, .03)) for x in (-.39, .39)]; [edelweiss(k, (x, .43, .618), .08) for x in (-.39, .39)]
    [schiess61(k, (x, 0, z), r, s) for x, z, r, s in ((.75, -1.45, -.1, 1.1), (1.55, -1.3, -.25, 1.05), (1.85, -.45, -.6, .9))]; [heu61(k, (x, 0, z), s) for x, z, s in ((1.15, -1.9, 1.), (2.0, -1.0, .7))]; [blumen_(k, (x, 0, 1.75), 7, .3) for x in (-1.5, 1.4)]; lt61(k, (-.4, 0, .65), .7, T); lt61(k, (.3, 0, .75), .5, 0x5a7a4a, 1., haut=0xc89468); k.rod(HOB, (.9, 0, .8), (.9, .5, .8), .02, 4); lat(k, [(.06, .3), (.07, .55)], HOA, 7, (.9, 0, .8)); [k.rod(WEI, (.9 + a, .5, .8 + b), (.9 + a * 1.8, .7, .8 + b * 1.8), .008, 3) for a, b in ((.03, 0), (-.03, .02), (0, -.03))]; [fahne61(k, (x, 0, z), 1.8, .34, .9, r) for x, z, r in ((-2.05, .35, .01), (2.05, .75, PI))]; [tanne(k, (x, 0, -2.0), s) for x, s in ((-2.0, 1.1), (-1.4, .8))]; k.mark('spots', (0, 0, 1.4), PI)
def n61_range_1(k):                                                     # Schützenhaus: gelber Festbau mit Bogenlaube und Balkon, Scheibenwand, Fass und Trophäengeweihe
    bod(k, 4.45, 4.45, mix(WIE, PF2, .4)); pfl(k, (-.6, 0, .65), 2.7, 1.5, PF, PF2, .42)
    with k.at((-.75, 0, -1.1)):
        w, d, h = 2.5, 1.45, 1.5; z = d / 2; bx(k, SOK, (0, 0, 0), (w + .07, .12, d + .07)); bx(k, KG3, (0, .12, 0), (w, .66, d)); bx(k, KG, (0, .78, 0), (w, h - .78, d)); bx(k, WEI, (0, .76, 0), (w + .06, .05, d + .06), ohne=()); arkade(k, (0, .04, z + .004), w - .24, .7, 5, 0, WEI, 0x5a4a3a, .04); [bx(k, WEI, (x * (w / 2 - .05), .82, y * (z - .05)), (.14, h - .84, .14)) for x in (1, -1) for y in (1, -1)]; [fenster61(k, (x, .92, z), .19, .34, 0, 4) for x in (-.95, -.5, 0, .5, .95)]; [fenster61(k, (x, y, -z), .19, .3, PI, 5) for x in (-.8, 0, .8) for y in (.3, .95)]; [fenster61(k, (e * w / 2, y, q), .19, .3, e * PI / 2, 5) for e in (1, -1) for q in (-.35, .35) for y in (.3, .95)]
        mansard61(k, (0, h + .01, 0), w, d, .82, 0, KUP3); schweif61(k, (0, h + .02, z - .03), 1.05, .85, 0, .14, KG, 'edel'); rf(k, (*KUP3, .3, .04, .02), (0, h + .02, z - .28), .4, .66, .44, 0, PI / 2, 1, .28, None, None, 0, KU2); [auge61(k, (x, h + .15, z), 0, .26) for x in (-.9, .9)]; tor61(k, (0, 0, z + .03), .34, .46, 1)
    bx(k, HOA, (1.5, 0, -1.55), (1.25, 1.15, .1)); rf(k, LS, (1.5, 1.15, -1.55), 1.25, .3, .2, .12, 0, 1, .3, None, T, .08, HOB); [disc(k, q, (x, y, -1.49 + i * .004), r, 14) for x, y in ((1.2, .75), (1.78, .75), (1.5, .33)) for i, (r, q) in enumerate(((.25, GRL), (.21, WEI), (.14, T)))]; [edelweiss(k, (x, y, -1.475), .08) for x, y in ((1.2, .75), (1.78, .75), (1.5, .33))]; [schiess61(k, (x, 0, z), r, .95) for x, z, r in ((1.75, -.6, -.35),)]
    bx(k, HOC, (.95, .4, .5), (.9, .05, .3), ohne=()); [bx(k, HOB, (.95 + e * .36, 0, .5), (.06, .4, .24)) for e in (1, -1)]; [k.rod(HOB, (.6 + i * .2, .46, .58), (.75 + i * .2, .47, .42), .018, 4) for i in range(3)]; lt61(k, (.95, 0, .9), PI + .2, T, 1., 'hut', True); lt61(k, (.35, 0, 1.0), .9, 0x5a7a4a, 1., 'hut', True, 0xc89468); lt61(k, (-1.3, 0, .55), .3, ROS, 1., 'frau'); bar(k, (-1.85, 0, .35), 1.); bar(k, (-1.65, 0, .6), .8); [fahne61(k, (x, 0, z), 2.0, .36, 1.0, r) for x, z, r in ((-2.05, 1.05, .01), (2.05, .7, PI))]; [formbaum(k, (x, 0, 1.75), .75, 'kugel') for x in (-.85, .85)]; k.mark('spots', (0, 0, 1.5), PI)
def zaun61(k, a, b, h=.34):
    """Schrägzaun: gespaltene Latten zwischen Pfosten"""
    A, B = V3(a), V3(b); L = (B - A).length; n = max(1, round(L / .5)); u = (B - A).normalized(); P = [A + (B - A) * i / n for i in range(n + 1)]; [k.rod(HOB, tuple(p), (p.x, p.y + h, p.z), .022, 4) for p in P]; [k.beam(HOC, (p.x, p.y + h * t, p.z), (q.x, q.y + h * (t + .12), q.z), .022, .04, 0) for p, q in zip(P, P[1:]) for t in (.3, .72)]
def n61_stable_0(k):                                                    # Rossstall: großer Stadel mit Boxen, Haflinger auf der Weide, Harpfe
    bod(k, 4.45, 4.45, WIE); alm61(k, (-1.0, 0, -.95), 1.95, 1.9, .66, .4, .78, 0, 0., None, False, 3, 4, .26, .28, True, True, True, True); qd(k, HOB, (-1.0, .02, .02), (.7, .62)); [k.beam(HOC, (-1.0 + e * .3, .05, .035), (-1.0 - e * .02, .6, .035), .045, .02, 0) for e in (1, -1)]; [bx(k, T, (-1.0 + e * .53, .02, .06), (.36, .62, .03)) for e in (1, -1)]; [k.beam(WEI, (-1.0 + e * .68, .06, .08), (-1.0 + e * .38, .6, .08), .03, .012, 0) for e in (1, -1)]
    harpfe(k, (1.45, 0, -1.55), .05, 1.35, 1.0); zaun61(k, (.3, 0, .1), (2.05, 0, .1)); zaun61(k, (2.05, 0, .1), (2.05, 0, 1.75)); zaun61(k, (.3, 0, 1.75), (2.05, 0, 1.75)); nag(k, (.95, 0, .6), .7, 0xb8743a, 1.05, True, 0xf0dcb0); nag(k, (1.5, 0, 1.25), 2.2, 0xa8642e, 1., False, 0xf0dcb0); heu61(k, (.55, 0, -.6), .8); lt61(k, (-.4, 0, .6), .9, T); lt61(k, (-1.5, 0, 1.1), .3, 0x7a5a42, 1.); fahne61(k, (-2.0, 0, .75), 1.75, .34, .9, 0, 'krone'); tanne(k, (-2.0, 0, -2.0), .9); k.mark('spots', (0, 0, 1.85), PI)
def lipizzaner(k, p, ry=0, s=1.05, reiter=True):
    """Schimmel mit Schabracke in Spielerfarbe, Bereiter im braunen Frack mit Zweispitz"""
    nag(k, p, ry, 0xf6f3ec, s, True, 0xe2ddd2)
    if reiter:
        with k.at(p, ry, s): [k.rod(WEI, (e * .07, .58, .02), (e * .15, .42, .1), .032, 5) for e in (1, -1)]; [k.rod(0x2b2523, (e * .15, .42, .1), (e * .15, .24, .06), .028, 5) for e in (1, -1)]; lat(k, [(.075, .55), (.095, .68), (.06, .82)], 0x6b4028, 7, (0, 0, .0)); k.ball(HAUT, (0, .88, .01), .055, 0); k.add([(-.12, .91, 0), (.12, .91, 0), (0, .9, .06), (0, 1.0, .02), (0, .9, -.05)], [(0, 2, 3), (2, 1, 3), (1, 4, 3), (4, 0, 3), (0, 4, 1, 2)], 0x2b2523); [k.rod(0x6b4028, (e * .075, .78, 0), (e * .05, .65, .15), .022, 4) for e in (1, -1)]
def n61_stable_1(k):                                                    # Hofreitschule: gelbe Reithalle mit hohen Bogenfenstern und Kupferdach, Bahn mit Schimmeln, Pilaren
    bod(k, 4.45, 4.45, mix(KIE, WEI, .1))
    with k.at((0, 0, -1.2)):
        w, d, h = 3.9, 1.45, 1.35; z = d / 2; bx(k, SOK, (0, 0, 0), (w + .07, .12, d + .07)); bx(k, KG, (0, .12, 0), (w, h - .12, d)); bx(k, WEI, (0, h - .07, 0), (w + .13, .09, d + .13), ohne=()); X = (-1.6, -1.05, 1.05, 1.6); [fenster61(k, (x, .34, e * z), .28, .5, 0 if e > 0 else PI, 4) for x in X for e in (1, -1)]; [pilaster(k, x, z, .12, h - .06, .1, .04, WEI) for x in (-1.88, -1.32, -.76, .76, 1.32, 1.88)]; [fenster61(k, (e * w / 2, .34, q), .26, .5, e * PI / 2, 4) for e in (1, -1) for q in (-.35, .35)]; [fenster61(k, (x, .34, -z), .28, .5, PI, 4) for x in (-.35, .35)]
        mansard61(k, (0, h + .01, 0), w, d, .82, 0, KUP3); [auge61(k, (x, h + .15, z), 0, .26) for x in (-1.32, 1.32)]; bx(k, KG3, (0, 0, z + .07), (1.3, h, .14)); [pilaster(k, x, z + .14, .1, h - .04, .1, .04, WEI) for x in (-.58, .58)]; bx(k, WEI, (0, h - .05, z + .07), (1.42, .08, .24), ohne=()); schweif61(k, (0, h + .03, z + .08), 1.3, .85, 0, .14, KG, 'krone'); rf(k, (*KUP3, .3, .04, .02), (0, h + .03, z - .16), .4, .8, .45, 0, PI / 2, 1, .28, None, None, 0, KU2); pl(k, WEI, (0, 0, z + .14), (.72, .74, .03)); disc_half(k, WEI, (0, .74, z + .17), .36, 10); qd(k, T, (0, .02, z + .174), (.58, .7)); disc_half(k, GLOW, (0, .715, z + .175), .29, 9); [qd(k, GOLD, (e * .145, y, z + .178), (.2, .02)) for e in (1, -1) for y in (.15, .4, .62)]; qd(k, DUN, (0, .02, z + .178), (.014, .7))
    bx(k, 0xd9b98a, (.35, .0, .95), (2.9, .06, 1.75)); [bx(k, WEI, (x, 0, z), (.07, .3, .07)) for x in (-1.1, .35, 1.8) for z in (.07, 1.83)]; [bx(k, T, (.35, .2, z), (2.9, .055, .035), ohne=()) for z in (.07, 1.83)]; [bx(k, WEI, (x, .2, .95), (.035, .055, 1.75), ohne=()) for x in (-1.1, 1.8)]; [(k.rod(WEI, (x, .05, .95), (x, .8, .95), .035, 6), k.rod(T, (x, .5, .95), (x, .6, .95), .038, 6, m='t'), k.ball(GOLD, (x, .84, .95), .05, 0)) for x in (.1, .75)]
    lipizzaner(k, (-.45, .06, .75), .5); lipizzaner(k, (1.3, .06, 1.2), -2.4); lt61(k, (-1.6, 0, .75), 1.0, T, 1., 'zyl'); lt61(k, (-1.65, 0, 1.15), 1.4, ROS, 1., 'frau'); hayb(k, (-1.8, 0, .2), .26); [fahne61(k, (x, 0, z), 2.0, .36, 1.0, r, 'krone') for x, z, r in ((-2.05, 1.6, .01), (2.08, .05, PI))]; k.mark('spots', (0, 0, 2.0), PI)
def n61_market_0(k):                                                    # Kirtag: Stände mit Brezn und Kürbissen, Maibaum, Viehtrieb mit geschmückter Kuh, Bude
    bod(k, 4.45, 4.45, WIE); pfl(k, (0, 0, .55), 3.6, 2.7, 0xcdbb92, 0xb9a57c, .5); alm61(k, (-1.15, 0, -1.25), 1.6, 1.4, .56, .42, .62, 0, 0., .2, True, 2, 3, .22, .24, False); stand61(k, (.55, 0, -1.15), 0, 'brezn', 1.2); stand61(k, (1.65, 0, -.35), -.75, 'kuerbis', 1.05); stand61(k, (-1.5, 0, .75), .7, 'herz', 1.0); maibaum(k, (.25, 0, .55), 2.7, .95)
    kuh(k, (1.35, 0, 1.25), -.5, 1.05, 0x9a6a42); [k.ball(c, (1.35 + a, .62, 1.25 + b), .045, 0, m=mt(c)) for a, b, c in ((-.22, .25, T), (-.13, .29, WEI), (-.27, .19, MES))]; lt61(k, (.55, 0, -.4), PI, T); lt61(k, (.9, 0, 1.45), .8, 0x7a5a42); lt61(k, (-.75, 0, 1.0), -1.3, ROS, 1., 'frau'); lt61(k, (-.35, 0, 1.45), .4, T, 1., 'frau', haut=0xc89468); fahne61(k, (-2.0, 0, 1.65), 1.75, .34, .9); fahne61(k, (2.05, 0, .55), 1.75, .34, .9, PI, 'krone'); k.mark('spots', (0, 0, 1.85), PI)
def n61_market_1(k):                                                    # Praterfest: gläserne Markthalle mit Kupferbogen, Riesenrad, Wurstelstände, Drehorgel
    bod(k, 4.45, 4.45, mix(KIE, PF2, .3)); pfl(k, (0, 0, .85), 4.0, 2.2, PF, PF2, .42)
    with k.at((-.95, 0, -1.25)):
        w, d, h = 2.2, 1.4, 1.15; z = d / 2; bx(k, SOK, (0, 0, 0), (w + .07, .12, d + .07)); bx(k, KG, (0, .12, 0), (w, h - .12, d)); [fenster61(k, (e * .8, .3, z), .3, .42, 0, 4) for e in (1, -1)]; [fenster61(k, (x, .3, -z), .26, .42, PI, 4) for x in (-.7, 0, .7)]; [fenster61(k, (e * w / 2, .3, q), .26, .42, e * PI / 2, 4) for e in (1, -1) for q in (-.34, .34)]; bx(k, WEI, (0, h - .05, 0), (w + .12, .08, d + .12), ohne=()); n = 8; R = [(math.cos(i / n * PI) * d * .5, math.sin(i / n * PI) * .62) for i in range(n + 1)]; k.add([(x, h + .03 + y, zz) for x in (-w / 2, w / 2) for zz, y in R], [(n + 1 + i, n + 2 + i, i + 1, i) for i in range(n)], KU, jit=.05); [k.add([(e * w / 2, h + .03 + y, zz) for zz, y in R], [tuple(range(n + 1))[::1 if e < 0 else -1]], GLOW, 'g', jit=0) for e in (1, -1)]; [k.tube(WEI, [(x, h + .035 + y * 1.03, zz * 1.03) for zz, y in R], .03, 4) for x in (-w / 2, -w / 6, w / 6, w / 2)]; [k.rod(WEI, (e * w / 2 + e * .012, h + .03, zz), (e * w / 2 + e * .012, h + .03 + y, zz), .014, 3) for e in (1, -1) for zz, y in R[2:-1:2]]
        tor61(k, (0, 0, z + .1), .48, .6, 1); bx(k, KG3, (0, .0, z + .05), (.9, h, .1)); schweif61(k, (0, h, z + .04), 1.0, .8, 0, .14, KG, 'edel'); [awn(k, (e * .8, .92, z + .03), .56, .34, .14, 4, T, WEI) for e in (1, -1)]
    riesenrad(k, (1.35, 0, -1.3), 1.05, 0); stand61(k, (-1.5, 0, .55), .35, 'herz', 1.0); stand61(k, (1.6, 0, .35), -.45, 'brezn', 1.0)
    with k.at((.35, 0, .75), .3): bx(k, HOA, (0, .16, 0), (.36, .3, .24)); bx(k, T, (0, .46, 0), (.42, .04, .3), ohne=()); [k.cyl(MES, (-.12 + i * .06, .5, 0), .018, .12 + .03 * (2 - abs(i - 2)), 5) for i in range(5)]; [rad61(k, (e * .2, .12, 0), .12) for e in (1, -1)]; edelweiss(k, (0, .31, .124), .07)
    lt61(k, (.3, 0, .4), .2, 0x3f4a63, 1., 'zyl'); lt61(k, (-.45, 0, 1.2), .3, T, 1., 'frau'); lt61(k, (-.7, 0, 1.3), 1.3, 0x5a5650, 1., 'zyl', haut=0xc89468); lt61(k, (.95, 0, 1.25), -.6, T); lt61(k, (1.15, 0, 1.4), -1.4, ROS, .75, 'frau'); [laterne61(k, (e * .85, 0, 1.75), .95) for e in (1, -1)]; [formbaum(k, (x, 0, z), .65, 'kugel') for x, z in ((1.95, 1.2), (-1.35, 1.6))]; fahne61(k, (-2.08, 0, 1.0), 1.95, .34, .95, .01, 'lyra'); k.mark('spots', (0, 0, 1.6), PI)
def kuppel61(k, p, r=.7, h=.9, n=12, tamb=.4, rahmen=WEI):
    """Kirchenkuppel: gelber Tambour mit Fenstern, Kupferschale mit weißen Rippen, Laterne mit Zwiebel"""
    with k.at(p):
        ph = PI / n; lat(k, [(r * .94, 0), (r * .94, tamb)], KG, n, ph=ph, cap=False); [fenster61(k, (math.sin(a) * r * .9, tamb * .2, math.cos(a) * r * .9), r * .22, tamb * .42, a, 4) for a in [i / 6 * TAU for i in range(6)]]; lat(k, [(r * 1.12, tamb), (r * 1.12, tamb + .06), (r, tamb + .08)], [T, WEI], n, ph=ph, cap=False); lat(k, [(r * .9, tamb), (r * 1.12, tamb)], WEI2, n, ph=ph, cap=False)
        P = [(math.cos(i / 6 * PI / 2) * r, tamb + .07 + math.sin(i / 6 * PI / 2) * h) for i in range(6)] + [(r * .2, tamb + .07 + h)]; lat(k, P, [KU, KU3, KU, KU2, KU, KU3], n, ph=ph, cap=False); [k.tube(WEI, [(math.sin(a) * q * 1.01, y, math.cos(a) * q * 1.01) for q, y in P], .017, 3) for a in [i / 6 * TAU + PI / 6 for i in range(6)]]; y = tamb + .05 + h; lat(k, [(r * .24, y), (r * .2, y + .24)], [GLOW], 8, cap=False, m='g'); [k.rod(WEI, (math.sin(a) * r * .24, y, math.cos(a) * r * .24), (math.sin(a) * r * .21, y + .24, math.cos(a) * r * .21), .016, 4) for a in [i / 4 * TAU + .39 for i in range(4)]]; zwiebel61(k, (0, y + .22, 0), r * .23, r * .75, 8, KUP3, False)
def n61_temple_0(k):                                                    # Bergkapelle: gekalkt mit gelben Kanten, Schindeldach, schlanker Zwiebelturm, Lärchen, Steinmauer
    bod(k, 4.45, 4.45, WIE); pfl(k, (.2, 0, 1.0), .9, 1.9, 0xcfc6b2, 0xbab09a, .4)
    with k.at((.2, 0, -.6)):
        w, L, h = 1.35, 1.9, 1.0; z = L / 2; bruch(k, (0, 0, 0), w + .08, .14, L + .08, 0, SOK2, 8); bx(k, WEI, (0, .14, 0), (w, h - .14, L)); [bx(k, KG, (x * (w / 2 - .03), .14, y * (z - .03)), (.12, h - .15, .12)) for x in (1, -1) for y in (1, -1)]; rf(k, LS, (0, h, 0), L, w, .98, .18, PI / 2, 5, .3, None, T, .16, HOB); [giebel(k, (0, h - .01, e * (z - .025)), w, .94, 0, WEI) for e in (1, -1)]; [fenster61(k, (e * w / 2, .34, q), .19, .32, e * PI / 2, 4) for e in (1, -1) for q in (-.55, .0, .55)]; btuer(k, (0, 0, z), .36, .5); [fen61(k, (e * .45, .4, z), .14, .2, 0, False, True) for e in (1, -1)]; fenster61(k, (0, 1.12, z), .2, .22, 0, 4); lat(k, [(.5, 0), (.5, h - .05), (.6, h), (.6, h + .03), (.3, h + .42), (0, h + .55)], [WEI, KG, HOB, LS[0], LS[1]], 8, (0, 0, -z - .05), ph=PI / 8); [fenster61(k, (math.sin(a) * .465, .36, -z - .05 + math.cos(a) * .465), .15, .28, a, 4) for a in (PI, PI * 3 / 4, -PI * 3 / 4)]
    turm61(k, (-.98, 0, -.5), .62, 2.3, 1.45, 3, True, WEI, True, 0, True)
    for x0, x1, z0, z1 in ((-2.0, -.45, 1.7, 1.7), (.85, 2.0, 1.7, 1.7), (2.0, 2.0, -.2, 1.7), (-2.0, -2.0, .2, 1.7)): bruch(k, ((x0 + x1) / 2, 0, (z0 + z1) / 2), max(.16, abs(x1 - x0)), .26, max(.16, abs(z1 - z0)), 0, 0xb3ab9c, 12)
    [(bx(k, 0xcfc6b2, (x, 0, z), (.2, .07, .16)), lat(k, [(.05, .07), (.03, .3), (.055, .36), (0, .42)], 0xb8ae9a, 6, (x, 0, z))) for x, z in ((1.3, .75), (1.65, .3), (1.6, 1.2))]; [blumen_(k, (x, 0, z), 5, .2) for x, z in ((1.25, .45), (-1.4, 1.3))]; bx(k, HOA, (-1.35, .2, .75), (.7, .05, .2), ohne=()); [bx(k, HOB, (-1.35 + e * .26, 0, .75), (.06, .2, .18)) for e in (1, -1)]; lt61(k, (-.25, 0, 1.0), .2, T, 1., 'frau'); lt61(k, (.65, 0, 1.15), -.5, 0x6b4c34, 1., haut=0xc89468); fahne61(k, (-.55, 0, 1.45), 1.7, .32, .9, .01, 'edel'); [tanne(k, (x, 0, z), s) for x, z, s in ((-1.95, -1.9, 1.25), (1.75, -1.75, 1.1), (1.95, -1.05, .85))]; k.mark('spots', (.2, 0, 2.0), PI)
def n61_temple_1(k):                                                    # Stiftskirche: geschwungene Front zwischen zwei Doppelzwiebeltürmen, Tambourkuppel, Kreuzgang-Garten
    bod(k, 4.45, 4.45, mix(KIE, PF2, .3)); pfl(k, (0, 0, 1.2), 2.6, 1.8, PF, PF2, .42)
    with k.at((0, 0, -.75)):
        w, d, h = 2.0, 2.5, 1.55; z = d / 2; bx(k, SOK, (0, 0, 0), (w + .08, .12, d + .08)); bx(k, KG, (0, .12, 0), (w, h - .12, d)); bx(k, WEI, (0, h - .07, 0), (w + .13, .09, d + .13), ohne=()); [fenster61(k, (e * w / 2, .45, q), .26, .6, e * PI / 2, 4) for e in (1, -1) for q in (-.8, -.2, .4)]; [bx(k, WEI, (e * (w / 2 + .02), .12, q), (.08, h - .2, .12)) for e in (1, -1) for q in (-1.12, -.5, .1, .7)]; mansard61(k, (0, h + .01, 0), w, d, .72, 0, KUP3, first=False); fenster61(k, (0, .45, -z), .3, .6, PI, 4); [bx(k, WEI, (e * (w / 2 - .05), .12, -z + .0), (.16, h - .2, .1)) for e in (1, -1)]
        kuppel61(k, (0, h + .62, -.38), .68, .72, 12, .36)
        bx(k, KG3, (0, 0, z + .12), (1.16, h + .1, .26)); [pilaster(k, x, z + .25, .1, h + .02, .1, .05, WEI) for x in (-.5, -.24, .24, .5)]; bx(k, WEI, (0, h + .06, z + .12), (1.26, .09, .38), ohne=()); schweif61(k, (0, h + .15, z + .14), 1.16, .95, 0, .16, KG, None); fenster61(k, (0, h + .3, z + .222), .2, .22, 0, 4); tor61(k, (0, 0, z + .25), .4, .62, 3); fenster61(k, (0, 1.12, z + .25), .26, .28, 0, 4); [turm61(k, (e * .98, 0, z + .02), .74, 2.55, 1.35, 4, True, KG) for e in (1, -1)]
    [parterre(k, (e * 1.65, 0, 1.45), .75, .95) for e in (1, -1)]; [formbaum(k, (e * 1.85, 0, z), .75, 'kegel') for e in (1, -1) for z in (-.4, -1.5)]; [fahne61(k, (e * .68, 0, 1.2), 1.95, .34, .98, .01 if e < 0 else PI, 'edel') for e in (1, -1)]; lt61(k, (-.25, 0, 1.6), .3, T, 1., 'frau'); lt61(k, (.35, 0, 1.75), -.5, 0x4a4640, 1., 'zyl'); k.mark('spots', (0, 0, 1.95), PI)
def n61_siege_0(k):                                                     # Stückgießerei: Schmelzofen mit Glut, offene Halle, Bronzerohre in der Formgrube, Mörser, Kanone
    bod(k, 4.45, 4.45, mix(PF2, 0x8a7a60, .4)); pfl(k, (.2, 0, .85), 3.4, 2.0, PF, PF2, .44)
    with k.at((-1.15, 0, -1.15)):
        w, d, h = 1.75, 1.65, 1.35; z = d / 2; bx(k, SOK, (0, 0, 0), (w + .07, .14, d + .07)); bx(k, KG, (0, .14, 0), (w, h - .14, d)); [bx(k, SOK, (x * (w / 2 - .04), .14, y * (z - .04)), (.16, h - .15, .16)) for x in (1, -1) for y in (1, -1)]; rf(k, (*GRA3, .3, .04, .02), (0, h, 0), d, w, .8, .13, PI / 2, 4, .3, None, None, -.03, MG2); traufe(k, (0, h, 0), d - .06, w, .8, .13, PI / 2); [schweif61(k, (0, h, e * (z - .05)), w + .08, 1.05, 0 if e > 0 else PI, .14, KG, 'krone' if e > 0 else None) for e in (1, -1)]; tor61(k, (0, 0, z), .52, .6, 0); [fenster61(k, (e * w / 2, .5, q), .22, .4, e * PI / 2, 4) for e in (1, -1) for q in (-.42, .42)]; [fenster61(k, (x, .5, -z), .22, .4, PI, 4) for x in (-.42, .42)]
    with k.at((.75, 0, -1.35)): lat(k, [(.55, 0), (.55, .5), (.48, .8), (.24, 1.1), (.2, 2.1), (.25, 2.14), (.25, 2.24)], [ZIE, ZIE2, ZIE, ZIE2, ZIE, SOK], 12, cap=0x17120f); lat(k, [(.565, .5), (.565, .58)], T, 12, cap=False); [lat(k, [(.225 - i * .008, 1.35 + i * .32), (.225 - i * .008, 1.4 + i * .32)], GUSS, 10, cap=False) for i in range(2)]; qd(k, 0x2b1f16, (0, .06, .56), (.36, .32)); qd(k, 0xff9a3c, (0, .08, .566), (.25, .22), 'g'); k.mark('smoke', (0, 2.32, 0)); k.mark('fire', (0, .18, .58))
    [bx(k, HOB, (x, 0, z), (.1, 1.05, .1)) for x in (1.45, 2.0) for z in (-1.75, -.65)]; rf(k, (*GRA3, .3, .04, .02), (1.72, 1.05, -1.2), .62, 1.25, .4, .12, 0, 3, .3, None, T, .1, MG2)
    bx(k, 0x5a4632, (.95, 0, -.25), (1.1, .07, .62)); [lat(k, [(.11, .06), (.1, .3), (.085, .62), (.1, .66), (.1, .7)], [0xd9943f, 0xc98238, 0xe0a24c, 0xd9943f], 9, (.65 + i * .3, 0, -.25), cap=0x2b1f16) for i in range(3)]; kanone31(k, (-.95, 0, .85), .3); moerser(k, (.35, 0, 1.0), -.2); kugeln(k, (-.25, 0, 1.45)); kugeln(k, (.95, 0, 1.35)); crate(k, (1.7, 0, .6), .32); lt61(k, (.35, 0, .3), 2.6, T, 1.); lt61(k, (1.45, 0, .2), -1.6, 0x7a5a42, 1., haut=0xc89468); [fahne61(k, (x, 0, z), 1.95, .34, .95, r, 'krone') for x, z, r in ((-2.05, .1, .01), (2.05, 1.1, PI))]; k.mark('spots', (0, 0, 1.8), PI)
def n61_tower_0(k):                                                     # Hochwacht am Pass: Steinsockel, Blockstube mit umlaufendem Gang, Zwiebelhaube, Kreidfeuer
    bod(k, 2.85, 2.85, WIE); stumpf(k, 0xb3ab9c, (0, 0, 0), 1.4, 1.4, 1.15, 1.15, .75); [bx(k, mix(SOK, SOK2, k.R()), (x, y, z), (.24, .11, .05)) for x, y, z in ((-.35, .16, .63), (.4, .3, .62), (-.3, .5, .585), (.25, .06, .66))]; btuer(k, (0, 0, .66), .3, .42); bretter(k, 1.0, .75, 1.75, 1.0); [k.beam(HOB, (x * .42, .95, z * .42), (x * .74, 1.36, z * .74), .07, .07, 0) for x in (1, -1) for z in (1, -1)]; bx(k, HOB, (0, 1.36, 0), (1.62, .07, 1.62), ohne=())
    for a in range(4):
        with k.at((0, 0, 0), a * PI / 2): [bx(k, T if i % 2 == 0 else HOC, (-.7 + i * .2, 1.43, .775), (.17, .24, .03), ohne=(0, 3)) for i in range(8)]; bx(k, HOB, (0, 1.67, .775), (1.6, .04, .06), ohne=()); bx(k, HOB, (.76, 1.43, .76), (.07, .68, .07)); fen61(k, (0, 1.46, .5), .2, .2, 0, False, False)
    bx(k, HOB, (0, 2.08, 0), (1.64, .06, 1.64), ohne=()); blech(k, (.98, .98, 2.1), (.5, .5, 2.42), (LS[0], LS[1], LS[2]), .24); blech(k, (.5, .5, 2.42), (.3, .3, 2.5), LS[1]); zwiebel61(k, (0, 2.4, 0), .44, 1.15, 8); [k.ball(GOLD, (x * .97, 2.12, z * .97), .04, 0) for x in (1, -1) for z in (1, -1)]
    with k.at((1.05, 0, .85)): lat(k, [(.05, 0), (.04, .5), (.16, .6), (.19, .74)], [GUSS, GUSS, IRON], 7, cap=0x2b1f16); [k.cone(c, (x, .72, z), r, h, 5, m='g') for c, x, z, r, h in ((0xff9a3c, 0, 0, .12, .3), (0xffd060, .04, .03, .07, .2))]; k.mark('fire', (0, .8, 0))
    lt61(k, (-.75, 0, 1.0), .3, T); fahne61(k, (-1.15, 0, .55), 1.75, .3, .9); tanne(k, (-1.1, 0, -1.1), .8); k.mark('spots', (0, 0, 1.2), PI)
def n61_tower_1(k):                                                     # Uhrturm am Schlossberg: heller Steinturm, riesige Uhren, Holzwehrgang mit Erkern, steiles Walmdach mit Türmchen
    bod(k, 2.85, 2.85, mix(WIE, PF2, .4)); stumpf(k, SOK2, (0, 0, 0), 1.5, 1.5, 1.24, 1.24, .4); bx(k, WEI, (0, .4, 0), (1.14, 1.95, 1.14)); [bx(k, SOK, (x * .54, .4 + i * .28, z * .54), (.12 if i % 2 else .2, .2, .2 if i % 2 else .12)) for x in (1, -1) for z in (1, -1) for i in range(7)]; tor61(k, (0, 0, .69), .34, .5, 2)
    for a in range(4):
        with k.at((0, 0, 0), a * PI / 2): uhr31(k, (0, 1.88, .575), .36); fenster61(k, (0, 1.0, .57), .18, .32, 0, 4); [k.beam(HOB, (x, 2.15, .55), (x, 2.38, .8), .07, .07, 0) for x in (-.5, .5)]; [bx(k, T if i % 2 == 0 else HOA, (-.735 + i * .21, 2.42, .85), (.2, .3, .035), ohne=(0, 3)) for i in range(8)]; [qd(k, DUN, (x, 2.75, .845), (.24, .16)) for x in (-.5, 0, .5)]
    bx(k, HOB, (0, 2.36, 0), (1.74, .07, 1.74), ohne=()); bx(k, HOA, (0, 2.43, 0), (1.68, .55, 1.68)); bx(k, HOB, (0, 2.95, 0), (1.8, .05, 1.8), ohne=()); blech(k, (1.0, 1.0, 3.0), (.82, .82, 3.16), KUP3, .28); blech(k, (.82, .82, 3.16), (.2, .2, 4.0), KUP3, .28); [auge61(k, (0, 3.3, .66), 0, .3, .3)]; auge61(k, (0, 3.3, -.66), PI, .3, .3); zwiebel61(k, (0, 3.98, 0), .22, .62, 8, KUP3, False)
    [banner61(k, (e * .4, 1.5, .575), .22, .7, 0, 'krone') for e in (1, -1)]; lt61(k, (.75, 0, .95), -.2, T, 1.02, 'kask', True); laterne61(k, (-.75, 0, 1.0), .85); formbaum(k, (1.1, 0, -1.05), .7, 'kegel'); [k.rock(SOK2, (x, .02, z), (.2, .18, .16), 11) for x, z in ((-1.0, -.6), (-.95, -.95))]; k.mark('spots', (0, 0, 1.25), PI)
def n61_arms_0(k):                                                      # Hammerschmiede: Bruchsteinhaus mit Wasserrad, Esse, Amboss, Harnisch und Sensen
    bod(k, 2.85, 2.85, mix(WIE, PF2, .5)); bruch(k, (-.1, 0, -.55), 1.55, 1.0, 1.25, 0, 0xb3ab9c, 34); schopf61(k, (-.1, 1.0, -.55), 1.55, 1.25, .72, .2, .24, LS, 4, .28, .62); bx(k, 0x2b1f16, (-.1, .02, .1), (.66, .66, .05), ohne=(0, 3)); disc_half(k, 0x2b1f16, (-.1, .675, .125), .33, 8); arch31(k, (-.1, .66, .1), .36, SOK); qd(k, 0xff9a3c, (-.22, .1, .13), (.26, .24), 'g'); k.mark('fire', (-.22, .2, .14)); [fen61(k, (.68, .4, z), .17, .22, PI / 2, True, False) for z in (-.85, -.25)]; [fen61(k, (x, .4, -1.18), .17, .22, PI, False, False) for x in (-.5, .3)]; kamin61(k, (.25, 1.25, -.85), .72, .28)
    wasser(k, (-1.12, 0, -.35), .34, 1.6, 0x4f93a8, 0x86bccb)
    with k.at((-1.1, .42, -.55)): [k.beam(HOA, (e * .09, math.cos(a) * .42, math.sin(a) * .42), (e * .09, math.cos(a + TAU / 8) * .42, math.sin(a + TAU / 8) * .42), .035, .06, 0) for a in [i / 8 * TAU for i in range(8)] for e in (1, -1)]; [k.beam(HOB, (0, math.cos(a) * .34, math.sin(a) * .34), (0, math.cos(a) * .47, math.sin(a) * .47), .2, .025, 0) for a in [i / 8 * TAU for i in range(8)]]; [k.beam(HOB, (0, math.cos(a) * .42, math.sin(a) * .42), (0, -math.cos(a) * .42, -math.sin(a) * .42), .045, .045, 0) for a in (0, PI / 2)]; k.rod(HOB, (-.1, 0, 0), (.3, 0, 0), .045, 6)
    with k.at((.15, 0, .6)): lat(k, [(.13, 0), (.12, .22)], HOA, 7, cap=HOB); bx(k, IRON, (0, .22, 0), (.12, .06, .1)); bx(k, STEEL, (0, .28, 0), (.3, .07, .13)); k.cone(STEEL, (.15, .315, 0), .045, .14, 5, (0, 0, -PI / 2))
    with k.at((.85, 0, .5), -.35): k.rod(HOB, (0, 0, 0), (0, .3, 0), .03, 5); lat(k, [(.11, .28), (.15, .45), (.16, .56), (.08, .64)], STEEL, 9); [k.beam(T, (-.12, y, .13), (.12, y, .13), .03, .015, 0, 't') for y in (.36,)]; lat(k, [(.06, .68), (.09, .74), (.085, .82), (.02, .9)], STEEL, 8); k.beam(MES, (0, .74, -.09), (0, .92, .0), .02, .05, 0)
    [(k.rod(HOC, (x, .02, .3), (x, .75, .13), .013, 4), k.tube(STEEL, [(x, .74, .14), (x + .1, .8, .15), (x + .2, .76, .18)], [.02, .016, .004], 3)) for x in (.5, .62)]; lt61(k, (-.25, 0, .75), .9, T, 1., haut=0xc89468); fahne61(k, (1.18, 0, 1.0), 1.55, .28, .8, PI, 'krone'); crate(k, (-.55, 0, 1.0), .24); k.mark('spots', (0, 0, 1.25), PI)
def n61_know_0(k):                                                      # Hofbibliothek: kleiner Kuppelbau in Gelb, Himmelsglobus, Fernrohr, Bücherbank
    bod(k, 2.85, 2.85, mix(KIE, PF2, .3)); pfl(k, (0, 0, .85), 2.2, .95, PF, PF2, .36); bau61(k, (0, 0, -.5), 2.15, 1.2, 1.3, .5, 0, KG, 2, 5, .72, True, 2, KUP3, 2, .55, 0, 'lyra', 1, .1); kuppel61(k, (0, 1.66, -.62), .46, .5, 10, .26)
    with k.at((-.85, 0, .75)): lat(k, [(.13, 0), (.05, .1), (.04, .26)], HOA, 7, cap=False); k.ball(0x3f6fa8, (0, .44, 0), .17, 2); k.tube(MES, [(math.sin(a) * .2, .44 + math.cos(a) * .2, 0) for a in [i / 12 * TAU for i in range(13)]], .014, 4); k.tube(MES, [(math.sin(a) * .2, .44, math.cos(a) * .2) for a in [i / 12 * TAU for i in range(13)]], .012, 4); [k.ball(WEI, (math.sin(a) * .168, .44 + b, math.cos(a) * .165), .013, 0) for a, b in ((0, .02), (.5, .06), (-.6, -.04), (1.2, .03), (2.6, .05))]
    with k.at((.85, 0, .7), -.4): [k.rod(HOB, (math.sin(a) * .15, 0, math.cos(a) * .15), (0, .42, 0), .014, 4) for a in (0, 2.1, 4.2)]; k.rod(MES, (0, .38, -.16), (0, .62, .24), .035, 7); k.rod(T, (0, .43, -.08), (0, .47, 0), .04, 7, m='t')
    [bx(k, (T, ROTP, GRL, MES)[i], (.42 + .02 * (i % 2), .05 * i, .82 + .015 * (i % 3)), (.18, .05, .14)) for i in range(4)]; lt61(k, (-.35, 0, .95), -.9, T, 1., 'zyl'); lt61(k, (.15, 0, 1.05), .3, 0x6b4a7a, 1., 'frau', haut=0xc89468); fahne61(k, (-1.22, 0, .35), 1.6, .28, .82, .01, 'lyra'); formbaum(k, (1.2, 0, .25), .55, 'kugel'); k.mark('spots', (0, 0, 1.2), PI)
def eck61(k, p, r=.24, h=.42):
    """Wachtürmchen (Echauguette) mit Kupferhaube auf dem Mauereck"""
    with k.at(p): lat(k, [(.04, -.34), (r, -.04), (r * 1.1, 0)], [SOK2, SOK], 8, ph=PI / 8, cap=False); lat(k, [(r, 0), (r, h)], KG, 8, ph=PI / 8, cap=False); [qd61(k, DUN, r * .93, h * .35, a, r * .3, h * .4) for a in (0, PI / 2, PI, -PI / 2)]; zwiebel61(k, (0, h, 0), r * .92, r * 2.1, 8, KUP3, False)
def qd61(k, c, r, y, a, w, h):
    with k.at((0, 0, 0), a): qd(k, c, (0, y, r + .003), (w, h))
def bastei(k, P, h, y0=0, sch=.13, c=None):
    """Bastion über einem Vieleck: geböschte Ziegelmauer, Sandsteinkordon, Brustwehr und Rasen; P gegen den Uhrzeigersinn von oben (x, z)"""
    c = c or ZIE; n = len(P); cx, cz = sum(p[0] for p in P) / n, sum(p[1] for p in P) / n; D = max(math.dist(p, (cx, cz)) for p in P); I = lambda t: [(cx + (x - cx) * (1 - t / D), cz + (z - cz) * (1 - t / D)) for x, z in P]; A, B, C, E = P, I(sch), I(sch + .16), I(sch - .035); R = lambda Q, y: [(x, y, z) for x, z in Q]; F = [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]; y1 = y0 + h
    k.add(R(A, y0) + R(B, y1), F, c, jit=.05); k.add(R(E, y1) + R(E, y1 + .06), F, SOK, jit=.03); k.add(R(B, y1) + R(E, y1), F, SOK2); k.add(R(E, y1 + .06) + R(B, y1 + .06), F, SOK); k.add(R(B, y1 + .06) + R(B, y1 + .22), F, ZIE2, jit=.04); k.add(R(B, y1 + .22) + R(C, y1 + .22), F, SOK, jit=.03); k.add(R(C, y1 + .22) + R(C, y1 + .1), F, ZIE2); k.add(R(C, y1 + .1), [tuple(range(n))], WIE, jit=.03)
    for (x, z), (u, w) in zip(A, B): k.beam(SOK, (x, y0 + .02, z), (u, y1, w), .1, .1, 0)
def n61_castle_0(k):                                                    # Festung: Sternschanze aus Ziegeln mit Sandsteinkanten, darauf die Burg mit Zwiebeltürmen, gelber Palas, Kanonen
    bod(k, 6.0, 6.0, WIE); m = 8; P = []
    for i in range(4): a = i * PI / 2; c_, s_ = math.cos(a), math.sin(a); P += [(x * c_ - z * s_, x * s_ + z * c_) for x, z in ((1.75, 1.0), (2.72, 2.72), (1.0, 1.75))]
    P = P[::-1]; bastei(k, P, .62)
    y = .72; bx(k, SOK2, (0, y, -.35), (3.3, .1, 2.5)); bx(k, WEI, (0, y + .1, -.35), (3.2, .85, 2.4)); bx(k, SOK, (0, y + .95, -.35), (3.32, .07, 2.52), ohne=()); [bx(k, WEI2, (-1.5 + i * .333, y + 1.02, z), (.18, .16, .12)) for i in range(10) for z in (.85, -1.55)]; [bx(k, WEI2, (e * 1.6, y + 1.02, -1.3 + i * .38), (.12, .16, .18)) for e in (1, -1) for i in range(6)]
    [fenster61(k, (x, y + .4, .85), .16, .3, 0, 5) for x in (-.95, .95)]; [fenster61(k, (x, y + .4, -1.55), .16, .3, PI, 5) for x in (-.9, 0, .9)]; [fenster61(k, (e * 1.6, y + .4, z), .16, .3, e * PI / 2, 5) for e in (1, -1) for z in (-.8, .1)]
    with k.at((0, y + .9, -.7)): bau61(k, (0, 0, 0), 2.1, 1.35, 1.2, .8, 0, KG, 2, 5, .8, False, 2, KUP3, 2, .7, 0, 'krone', 1, .12, True, eg=.42)
    for e in (1, -1):
        with k.at((e * 1.55, y, .8)): lat(k, [(.46, 0), (.4, .25), (.4, 1.45), (.48, 1.55), (.48, 1.8)], [SOK2, WEI, SOK, WEI], 10, ph=PI / 10, cap=False); [fenster61(k, (math.sin(a) * .385, .85, math.cos(a) * .385), .14, .28, a, 4) for a in (0, e * TAU / 5 * 1, PI)]; zwiebel61(k, (0, 1.8, 0), .43, 1.2, 10)
        with k.at((e * 1.55, y, -1.5)): lat(k, [(.4, 0), (.34, .25), (.34, 1.15), (.4, 1.22), (.4, 1.42)], [SOK2, WEI, SOK, WEI], 9, cap=False); zwiebel61(k, (0, 1.42, 0), .36, .8, 9, KUP3, False)
    with k.at((0, y, .85)): bx(k, KG, (0, 0, .1), (.85, 1.25, .34)); tor61(k, (0, .02, .27), .4, .5, 0); schweif61(k, (0, 1.25, .1), .9, .55, 0, .34, KG, 'krone'); [bx(k, WEI, (e * .386, 0, .28), (.09, 1.22, .05)) for e in (1, -1)]
    rampe(k, (0, 0, 1.5), .78, .74, 1.45)
    [eck61(k, (x * 2.42, .86, z * 2.42), .2, .36) for x in (1, -1) for z in (1, -1)]; [kanone_(k, (x, .74, z), r) for x, z, r in ((1.9, 1.95, .75), (-1.9, 1.95, -.75))]; [lt61(k, (e * .62, .74, 1.38), 0, T, 1.05, 'baer', True) for e in (1, -1)]; [fahne61(k, (x, .74, z), 2.0, .36, 1.05, r, 'krone') for x, z, r in ((-.95, 1.25, .01), (.951, 1.25, PI))]; lt61(k, (.85, 0, 2.55), -.3, T, 1.05, 'kask', True); k.mark('spots', (0, 0, 2.85), PI)
def rampe(k, p, w, h, l):
    """Steile Rampe mit Wangen: von p (Höhe h) nach vorn hinunter auf den Boden"""
    x, y, z = p; z1 = z + l; k.add([(x - w / 2, y, z1), (x + w / 2, y, z1), (x + w / 2, y + h + .02, z), (x - w / 2, y + h + .02, z)], [(0, 1, 2, 3)], PF, jit=.02); [k.beam(PF2, (x - w / 2, y + h * t + .03, z1 - l * t), (x + w / 2, y + h * t + .03, z1 - l * t), .03, .03, 0) for t in (.15, .3, .45, .6, .75, .9)]; [k.add([(X, y, z1 + .08), (X + .12, y, z1 + .08), (X + .12, y, z), (X, y, z), (X, y + h + .16, z), (X + .12, y + h + .16, z), (X, y + .14, z1 + .08), (X + .12, y + .14, z1 + .08)], [(0, 1, 7, 6), (6, 7, 5, 4), (3, 0, 6, 4), (1, 2, 5, 7), (2, 3, 4, 5)], SOK, jit=.03) for X in (x - w / 2 - .12, x + w / 2)]
def kanone_(k, p, ry=0, s=.8):
    with k.at(p, ry, s): kanone31(k, (0, 0, 0), 0)
def n61_store_0(k):                                                     # Salzstadel: langer Stadel mit Schopfdach, Salzfässer und Salzkegel, Fuhrwerk
    bod(k, 4.4, 2.9, WIE); pfl(k, (0, 0, .85), 3.6, .85, 0xcdbb92, 0xb9a57c, .44)
    with k.at((-.55, 0, -.5)): bruch(k, (0, 0, 0), 2.5, .36, 1.35, 0, 0xb3ab9c, 26); bretter(k, 2.5, .36, 1.0, 1.35); schopf61(k, (0, 1.0, 0), 1.35, 2.5, .78, .24, .2, LS, 4, .32, .62, PI / 2); bx(k, HOB, (0, .02, .69), (.72, .78, .05), ohne=(0, 3)); [bx(k, T, (e * .53, .02, .71), (.36, .8, .035)) for e in (1, -1)]; [k.beam(WEI, (e * .68, .08, .75), (e * .38, .76, .75), .03, .014, 0) for e in (1, -1)]; [fen61(k, (x, .5, .7), .15, .18, 0, False, True) for x in (-1.0, 1.0)]; [fen61(k, (x, .5, -.7), .15, .18, PI, False, False) for x in (-.8, 0, .8)]
    [(bar(k, (x, 0, z), .95), lat(k, [(.1, .36), (.03, .47), (0, .48)], WEI, 7, (x, 0, z))) for x, z in ((1.15, -.35), (1.45, -.15), (1.2, .05))]; [lat(k, [(.2, 0), (.12, .2), (0, .38)], [0xf2efe8, WEI], 8, (x, 0, z)) for x, z in ((1.75, -.65), (1.35, -.85))]; karre(k, (.85, 0, .75), 1.35) ; [sck(k, p, .9) for p in ((-1.75, 0, .55), (-1.55, 0, .7))]; lt61(k, (.2, 0, .85), .9, T); lt61(k, (-.95, 0, .75), .2, 0x7a5a42, 1., haut=0xc89468); fahne61(k, (2.02, 0, .55), 1.6, .3, .82, PI, 'krone'); k.mark('spots', (0, 0, 1.1), PI)
def n61_wood_0(k):                                                      # Venezianergatter im Gebirge: Sägehütte mit Wasserrad, Holzriese (Rutsche), Lärchenstämme, Bretterstapel
    bod(k, 4.4, 2.9, WIE); wasser(k, (-1.75, 0, 0), .5, 2.1, 0x4f93a8, 0x86bccb)
    with k.at((-.55, 0, -.6)): [bx(k, HOB, (x, 0, z), (.1, .95, .1)) for x in (-.8, 0, .8) for z in (.5, -.5)]; bx(k, HOA, (0, 0, -.52), (1.67, .94, .05)); schopf61(k, (0, .95, 0), 1.15, 1.75, .7, .2, .2, LS, 4, .3, .62, PI / 2); lg(k, (0, .22, .05), 1.3, .12, 0, 0xb5794a); [bx(k, HOB, (x, 0, .05), (.12, .22, .34)) for x in (-.42, .42)]; bx(k, STEEL, (.1, .28, .05), (.02, .5, .1)); [bx(k, HOC, (.1, .12, .05 + e * .2), (.08, .8, .06)) for e in (1, -1)]; [fen61(k, (x, .4, -.56), .15, .18, PI, False, False) for x in (-.45, .45)]
    with k.at((-1.62, .5, -.6)): [k.beam(HOA, (e * .1, math.cos(a) * .5, math.sin(a) * .5), (e * .1, math.cos(a + TAU / 8) * .5, math.sin(a + TAU / 8) * .5), .04, .07, 0) for a in [i / 8 * TAU for i in range(8)] for e in (1, -1)]; [k.beam(HOB, (0, math.cos(a) * .4, math.sin(a) * .4), (0, math.cos(a) * .56, math.sin(a) * .56), .24, .03, 0) for a in [i / 8 * TAU for i in range(8)]]; [k.beam(HOB, (0, math.cos(a) * .5, math.sin(a) * .5), (0, -math.cos(a) * .5, -math.sin(a) * .5), .05, .05, 0) for a in (0, PI / 2)]; k.rod(GUSS, (-.16, 0, 0), (.4, 0, 0), .05, 6)
    [k.beam(HOC, (1.75 + e * .14, .95, -1.05), (1.2 + e * .14, .12, .5), .05, .07, 0) for e in (1, -1)]; k.add([(1.61, .93, -1.05), (1.89, .93, -1.05), (1.34, .1, .5), (1.06, .1, .5)], [(0, 3, 2, 1), (1, 2, 3, 0)], HOA); [bx(k, HOB, (x, 0, z), (.08, h, .08)) for x, z, h in ((1.61, -1.0, .88), (1.89, -1.0, .88), (1.36, -.2, .46), (1.66, -.2, .46))]; k.rod(0xb5794a, (1.62, .72, -.55), (1.36, .33, .18), .08, 7); stp(k, (.55, 0, .85), 3, 3, 1.0, .1, 0, 0xb5794a, HOB); brt(k, (1.75, 0, .75), 4, .4, .8, .1); axe(k, (-.2, 0, .65), 0, .3, .5); lt61(k, (-.55, 0, .45), .4, T); lt61(k, (1.15, 0, .95), -1.0, 0x7a5a42, 1., haut=0xc89468); fahne61(k, (-1.2, 0, .85), 1.5, .3, .8); [tanne(k, (x, 0, z), s) for x, z, s in ((.75, -1.1, 1.2), (1.1, -1.2, .95), (2.0, -.3, .7))]; k.mark('spots', (0, 0, 1.0), PI)
def n61_stone_0(k):                                                     # Erzberg: abgetreppter Bruch, Stollenmund mit Holzrahmen, Hunt auf Schienen, Marmorblöcke
    bod(k, 4.4, 2.9, mix(WIE, 0xb0a894, .4)); G = (0xb9b2a4, 0xa39b8c, 0xc9b9a0); [k.rock(mix(G[i % 3], 0x9a8f80, k.R()), (x, .03, z), d, 13) for i, (x, z, d) in enumerate(((-1.55, -.95, (.62, 1.3, .48)), (-.75, -1.05, (.7, 1.05, .42)), (.15, -1.1, (.6, .75, .36)), (-1.85, -.15, (.32, .6, .45)), (.8, -1.15, (.4, .45, .3))))]
    with k.at((-.75, 0, -.52)): bx(k, DUN, (0, 0, 0), (.62, .66, .2)); [bx(k, HOA, (e * .33, 0, .1), (.1, .7, .14)) for e in (1, -1)]; bx(k, HOB, (0, .7, .1), (.9, .11, .18), ohne=()); kartusche(k, (0, .95, .06), .11, 0, 'krone'); bx(k, HOC, (0, .81, .03), (.34, .3, .05))
    [bx(k, GUSS, (-.75 + e * .12, .045, .2), (.025, .025, 1.5), ohne=()) for e in (1, -1)]; [bx(k, HOB, (-.75, .02, -.3 + i * .24), (.38, .03, .07), ohne=()) for i in range(6)]
    with k.at((-.75, .07, .4)): [rad61(k, (e * .14, .07, z), .07, GUSS) for e in (1, -1) for z in (.12, -.12)]; stumpf(k, HOA, (0, .1, 0), .24, .36, .34, .46, .22); [k.rock(c, (x, .3, z), (.07, .07, .07), 9) for c, x, z in ((0xb5623c, -.05, .08), (0x8f8a80, .05, -.02), (0xc4744a, -.02, -.12))]; bx(k, T, (0, .3, .235), (.3, .035, .02))
    [bx(k, mix(WEI, 0xe3ddd0, k.R()), (x, y, z), (.42, .24, .3)) for x, y, z in ((.55, 0, -.25), (1.05, 0, -.3), (.8, .24, -.28))]
    with k.at((1.6, 0, -.35)): k.beam(HOA, (0, 0, 0), (0, 1.35, 0), .1, .1, 0); k.beam(HOA, (.1, 1.28, 0), (-.72, 1.5, .1), .08, .08, 0); k.beam(HOB, (0, .85, 0), (-.4, 1.4, .05), .06, .06, 0); k.rod(ROPE, (-.68, 1.47, .1), (-.68, .85, .1), .012, 3); bx(k, WEI, (-.68, .62, .1), (.3, .2, .24)); [k.beam(HOB, (a, 0, b), (0, .4, 0), .06, .06, 0) for a, b in ((.3, 0), (-.25, .2), (-.25, -.2))]
    lt61(k, (-.2, 0, .55), -.9, T); lt61(k, (.75, 0, .4), 2.8, 0x7a5a42, 1., haut=0xc89468); lt61(k, (1.2, 0, .7), -.4, 0x5a7a4a, 1.); fahne61(k, (2.02, 0, .55), 1.55, .3, .82, PI, 'krone'); tanne(k, (1.95, 0, -1.1), .9); k.mark('spots', (.1, 0, 1.1), PI)
def zille61(k, p, ry=0, s=1., zelt=True):
    """Kleine Donauzille: flach, beidseits hochgezogene Schnäbel, Plane in Spielerfarbe, Salzfässer"""
    with k.at(p, ry, s):
        U = [(-.92, .05, .32), (-.62, .19, .15), (0, .25, .1), (.62, .19, .15), (.92, .05, .32)]; V = []
        for z, w, y in U: V += [(-w, y, z), (w, y, z), (-w * .78, -.12 + max(0, abs(z) - .4) * .7, z * .93), (w * .78, -.12 + max(0, abs(z) - .4) * .7, z * .93)]
        k.add(V, [f for i in range(4) for a in (i * 4,) for f in ((a, a + 2, a + 6, a + 4), (a + 1, a + 5, a + 7, a + 3), (a + 2, a + 3, a + 7, a + 6)[::-1])] + [(0, 1, 3, 2), (16, 18, 19, 17)], HOA, jit=.05); k.add([(e * w * .95, y - .05, z) for z, w, y in U for e in (-1, 1)], [(i * 2, i * 2 + 2, i * 2 + 3, i * 2 + 1) for i in range(4)], HOC, jit=.04); [k.tube(T, [(e * w, y + .01, z) for z, w, y in U], .02, 4, m='t') for e in (1, -1)]
        if zelt: Q = [(math.cos(i / 6 * PI) * .2, .06 + math.sin(i / 6 * PI) * .3) for i in range(7)]; k.add([(x, y, z) for z in (.05, -.5) for x, y in Q], [(i, i + 1, 8 + i, 7 + i)[::-1] for i in range(6)] + [(i, i + 1, 8 + i, 7 + i) for i in range(6)], T, 't', jit=.03); [k.tube(HOB, [(x * 1.03, y + .01, z) for x, y in Q], .014, 3) for z in (.05, -.5)]
        [lat(k, [(.075, .05), (.09, .13), (.075, .2)], HOC, 7, (x, 0, z), cap=WEI) for x, z in ((-.08, .28), (.09, .36), (0, .5))]; k.rod(HOB, (.12, .1, -.7), (.3, .45, -1.25), .014, 4)
def n61_harbor_0(k):                                                    # Donaulände: Schiffamt mit Zwiebel, Salzspeicher mit Kranbalken, Quai, zwei Stege, Zillen
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, PF2)
    see(k); bx(k, SOK2, (0, -.45, -.25), (4.35, .65, 1.05)); pfl(k, (0, 0, -.25), 4.25, 1.0, PF, PF2, .4, .205); [steg(k, x, .7, .25, 2.7, (HOA, HOC), HOB) for x in (-1.45, .45)]; stu(k, (1.5, -.45, .27), .5, 5, .1, .13, SOK)
    bau61(k, (-1.05, 0, -1.75), 1.9, 1.35, 1.25, .7, 0, KG, 2, 4, 0., False, 2, KUP3, 2, art=1); tor61(k, (-1.05, 0, -1.125), .36, .52, 1); zwiebel61(k, (-1.05, 2.02, -1.75), .24, .72, 8)
    with k.at((1.05, 0, -1.7)): bruch(k, (0, 0, 0), 1.35, .4, 1.15, 0, 0xb3ab9c, 14); bretter(k, 1.35, .4, 1.1, 1.15); schopf61(k, (0, 1.1, 0), 1.35, 1.15, .72, .2, .2, LS, 4, .3, .62); bx(k, HOB, (0, .02, .59), (.52, .6, .05), ohne=(0, 3)); [bx(k, T, (e * .4, .02, .61), (.26, .62, .035)) for e in (1, -1)]; fen61(k, (0, 1.18, .58), .16, .18, 0, False, False); k.beam(HOB, (.45, 1.0, .5), (.45, 1.25, 1.35), .09, .09, 0); k.beam(HOB, (.45, .6, .6), (.45, 1.08, 1.0), .07, .07, 0); k.rod(ROPE, (.45, 1.2, 1.3), (.45, .72, 1.3), .013, 4); bar(k, (.45, .42, 1.3), .8); [fen61(k, (x, .55, -.6), .15, .18, PI, False, False) for x in (-.35, .35)]
    zille61(k, (-.5, -.28, 1.55), .04, 1.15); zille61(k, (1.45, -.28, 1.95), -.08, 1.0, False); [bar(k, (x, .2, z), .85) for x, z in ((-.95, -.45), (-.7, -.3))]; [sck(k, (x, .2, z), .9) for x, z in ((1.75, -.45), (1.95, -.35))]; laterne61(k, (-1.0, .2, .12), .85); laterne61(k, (1.1, .2, .12), .85); lt61(k, (.3, .2, -.1), 0, T); lt61(k, (-1.55, .2, -.2), .4, T, 1.02, 'kask', True); lt61(k, (.75, .2, -.35), -.8, 0x7a5a42, 1., haut=0xc89468); [fahne61(k, (x, .2, .1), 1.7, .32, .9, r, 'krone') for x, r in ((-2.02, .01), (2.02, PI))]; k.mark('spots', (-.4, .2, .1), PI)
# ====================================================================== Mauern und Tor
def n61_walls_c(k):                                                     # Pfosten: geböschter Ziegelpfeiler mit Sandsteinkanten, Wachtürmchen mit Zwiebelhaube
    k.ao = .6; k.aos = .5; stumpf(k, ZIE, (0, 0, 0), .78, .78, .62, .62, .86); [k.beam(SOK, (x * .375, .01, z * .375), (x * .3, .86, z * .3), .12, .12, 0) for x in (1, -1) for z in (1, -1)]; bx(k, SOK, (0, .86, 0), (.72, .07, .72), ohne=()); lat(k, [(.27, .93), (.27, 1.2)], KG, 8, ph=PI / 8, cap=False); [qd61(k, DUN, .25, .99, a, .1, .14) for a in (0, PI / 2, PI, -PI / 2)]; lat(k, [(.37, 1.19), (.35, 1.25), (.25, 1.29), (.29, 1.38), (.22, 1.5), (.06, 1.6), (.02, 1.68)], [T, KU, KU, KU2, KU, KU3], 8, ph=PI / 8); lat(k, [(.2, 1.18), (.37, 1.19)], WEI2, 8, ph=PI / 8, cap=False); k.ball(GOLD, (0, 1.7, 0), .05, 0)
def n61_walls_a(k):                                                     # Mauerstück: geböschte Kurtine, Ziegel mit Sandsteinband, Rasenkrone
    k.ao = .6; k.aos = .35; W = [(.29, 0), (.22, .7), (.255, .7), (.255, .77), (.19, .77), (.19, .92), (.09, .92), (.0, .82)]; C = [ZIE, SOK2, SOK, SOK, ZIE2, SOK, WIE]
    for e in (1, -1):
        for (z0, y0), (z1, y1), c in zip(W, W[1:], C): V = [(0, y0, e * z0), (.75, y0, e * z0), (.75, y1, e * z1), (0, y1, e * z1)]; k.add(V, [(0, 1, 2, 3) if e > 0 else (3, 2, 1, 0)], c, jit=.03)
        for x, y in ((.1, .16), (.46, .3), (.24, .47), (.62, .56), (.6, .12)): z = .29 - .07 * y / .7; z2 = .29 - .07 * (y + .06) / .7; V = [(x - .065, y, e * (z + .006)), (x + .065, y, e * (z + .006)), (x + .065, y + .06, e * (z2 + .006)), (x - .065, y + .06, e * (z2 + .006))]; k.add(V, [(0, 1, 2, 3) if e > 0 else (3, 2, 1, 0)], (ZIE2, ZIE3)[int(x * 10) % 2], jit=0)
def n61_gates(k):                                                       # Festungstor: gelber Torbau mit Rundbogen, Mansarddach und Zwiebel, geböschte Ziegelflanken, Schilderhäuser
    bod(k, 4.4, 1.5, PF2, 18); k.ao = .9; k.aos = .5
    for s in (1, -1):
        stumpf(k, ZIE, (s * 1.74, 0, 0), 1.04, .58, 1.0, .44, .7); [k.beam(SOK, (s * 2.22, .01, z * .27), (s * 2.2, .7, z * .2), .1, .1, 0) for z in (1, -1)]; bx(k, SOK, (s * 1.74, .7, 0), (1.06, .07, .51)); bx(k, ZIE2, (s * 1.74, .77, 0), (1.0, .13, .38)); bx(k, SOK, (s * 1.74, .9, 0), (1.03, .04, .42), ohne=()); k.ball(SOK, (s * 2.15, 1.02, 0), .09, 1)
        bx(k, SOK, (s * 1.03, 0, 0), (.5, .2, 1.06)); bx(k, KG, (s * 1.03, .2, 0), (.46, 1.75, .86)); [bx(k, WEI, (s * x, .2, e * .445), (.1, 1.7, .05)) for x in (.87, 1.2) for e in (1, -1)]; [banner61(k, (s * 1.035, 1.62, e * .435), .2, .85, 0 if e > 0 else PI, 'krone') for e in (1, -1)]; fenster61(k, (s * 1.262, .95, 0), .2, .4, s * PI / 2, 4)
    [(k.add([(math.cos(PI - i / 12 * PI) * r, 1.0 + math.sin(i / 12 * PI) * r, e * .447) for r in (.8, .9) for i in range(13)], [((i, i + 1, 14 + i, 13 + i) if e < 0 else (13 + i, 14 + i, i + 1, i)) for i in range(12)], WEI, jit=.02), k.add([(-.82, 1.95, e * .431), (-.82, 1.0, e * .431)] + [(math.cos(PI - i / 10 * PI) * .8, 1.0 + math.sin(i / 10 * PI) * .8, e * .431) for i in range(11)] + [(.82, 1.0, e * .431), (.82, 1.95, e * .431)], [f if e > 0 else f[::-1] for f in [(0, 1, 2, 3), (0, 3, 4), (0, 4, 5), (0, 5, 6), (0, 6, 7, 14), (14, 7, 8), (14, 8, 9), (14, 9, 10), (14, 10, 11), (14, 11, 12, 13)]], KG, jit=.03)) for e in (1, -1)]
    k.add([(math.cos(PI - i / 10 * PI) * .8, 1.0 + math.sin(i / 10 * PI) * .8, e * .43) for e in (1, -1) for i in range(11)], [(i, i + 1, 12 + i, 11 + i)[::-1] for i in range(10)], KG2, jit=.03); bx(k, WEI, (0, 1.88, 0), (2.62, .1, 1.04), ohne=()); mansard61(k, (0, 1.99, 0), 2.5, .86, .62, 0, KUP3, .1, T, False); [schweif61(k, (0, 1.99, e * .42), 1.05, .8, 0 if e > 0 else PI, .12, KG, 'krone') for e in (1, -1)]; zwiebel61(k, (0, 2.58, 0), .26, .85, 8); [auge61(k, (e * .88, 2.08, q * .47), 0 if q > 0 else PI, .22, .2) for e in (1, -1) for q in (1, -1)]
    with k.part('door', (0, 0, 0)):
        for s in (1, -1): V = [(0, .0)] + [(.79, 0), (.79, 1.0)] + [(math.cos(i / 6 * PI / 2) * .79, 1.0 + math.sin(i / 6 * PI / 2) * .79) for i in range(1, 7)]; n = len(V); [k.add([(s * x, y, z) for x, y in V], [tuple(range(n))[::1 if (z > 0) == (s > 0) else -1]], HOA, jit=.03) for z in (.05, -.05)]; [bx(k, T, (s * .4, y, 0), (.72, .16, .13), ohne=()) for y in (.25, .85)]; bx(k, GUSS, (s * .4, .6, 0), (.74, .06, .125), ohne=()); [k.ball(GOLD, (s * .1, .6, e * .08), .035, 0) for e in (1, -1)]
_G = dict(globals()); ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_61|fhome_61_\d(_[bc])?|uniq_61|n61_\w+)$', n)}
