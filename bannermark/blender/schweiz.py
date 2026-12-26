# Volk 27 Schweizer (Alte Eidgenossenschaft, 14.–16. Jahrhundert), frei nach der Geschichte: Chalets aus dunklem Blockholz auf hellem Steinsockel, breite flache Schindeldächer
# mit weitem Vorsprung und Steinen darauf, geschnitzte Lauben mit Geranien, Stadel auf Stelzen mit Steinplatten; in der Stadt verputzte Steinhäuser mit Treppengiebel, Erker,
# bemalter Fassade und Dächern aus glasierten Rautenziegeln. Kühe mit Glocken, Käse, Alphorn, Tannen, Enzian, Brunnen mit Bannerträger. Alle Zeichen sind erfunden (Berg mit Stern).
# Spielerfarbe in geflammten Läden und Fahnen, Rauten der Dächer, Behängen. Haupthallen, Wohnhäuser (je Stufe drei Varianten), Volksbau Rathaus mit Holzbrücke, alle Bauten, Mauern, Tor.
from polen import *
HZ, HZ2, HZ3, HZD = 0x7d4b2b, 0x5d3a22, 0x9a6438, 0x38241a               # sonnenverbranntes Holz
PUTZ, PUTZ2, BRU, BRU2, SAND, SAND2 = 0xf1e8d6, 0xddd0b8, 0xaaa396, 0x8c867b, 0xc3bd9c, 0xa8a280   # Kalkputz, Bruchstein, grünlicher Sandstein
WIESE, GASSE, OCK, KARM, GEIST = 0x7f9450, 0x978a6c, 0xd9a441, 0xa8402f, 0xd23a3f
SCHW = (0x8f8778, 0x756c5f, 0xa79f8e, .3, .045, .1)                     # verwitterte Schindeln, silbergrau
ZGB = (0x8f4a36, 0x7a3d2d, 0xa65b42, .3, .045, .02)                     # Biberschwanzziegel, dunkelrot
RAND = lambda u, i: u < .09 or u > .91                                  # Ortgang in Spielerfarbe
BAND = lambda u, i: .1 < u < .22 or .78 < u < .9
# ====================================================================== Grundformen
def zeichen27(k, p, r=.14, ry=0, rahm=GOLD):
    """Erfundenes Zeichen: weißer Doppelberg mit Stern auf Spielerfarbe, runder Rahmen"""
    with k.at(p, ry): rng(k, rahm, (0, 0, 0), r * 1.22, .025, 10); disc(k, T, (0, 0, .03), r, 10); k.add([(-.8 * r, -.45 * r, .036), (.8 * r, -.45 * r, .036), (.42 * r, .15 * r, .036), (.12 * r, -.12 * r, .036), (-.22 * r, .4 * r, .036)], [(0, 3, 4), (0, 1, 3), (1, 2, 3)], KREIDE, jit=0); disc(k, GOLD, (.32 * r, .5 * r, .036), .17 * r, 4)
def flammen(k, w, h, z, n=2, c=KREIDE, s=1):
    """Geflammtes Muster: weiße Zungen von der Außenkante schräg nach innen; Fläche ab (0, 0) mit Breite w, Höhe h"""
    for i in range(n): y = h * i / n; q = h / n; k.add([(s * -w / 2, y + q * .05, z), (s * w * .1, y + q * .3, z), (s * w / 2, y + q * .95, z), (s * -w * .1, y + q * .72, z), (s * -w / 2, y + q * .55, z)], [(0, 1, 2, 3, 4) if s > 0 else (4, 3, 2, 1, 0)], c, jit=0)
def blumen(k, p, w, n=4, c=GEIST):
    """Kasten voller Geranien"""
    x, y, z = p; pl(k, HZ2, (x, y, z), (w, .07, .09)); [k.cone(mix(c, 0xf0808a, k.R(0, .5)) if i % 3 else 0x5f8f3f, (x - w / 2 + w * (i + .5) / n, y + .05, z + .05), w / n * .62, .1, 5) for i in range(n)]
def fen(k, p, w=.17, h=.24, ry=0, rahm=PUTZ2, laeden=True, blume=False, licht=True, sims=True):
    """Fenster mit geflammten Läden in Spielerfarbe"""
    with k.at(p, ry):
        pl(k, rahm, (0, -.03, 0), (w + .07, h + .06, .025)); qd(k, GLOW if licht else 0x4b5a60, (0, 0, .027), (w, h), 'g' if licht else 'v'); qd(k, rahm, (0, 0, .031), (.02, h)); qd(k, rahm, (0, h * .52, .032), (w, .02))
        if laeden:
            for s in (1, -1):
                with k.at((s * (w / 2 + .095), -.02, 0)): pl(k, T, (0, 0, 0), (.11, h + .04, .03)); flammen(k, .11, h + .04, .033, 2, KREIDE, s)
        if blume: blumen(k, (0, -.11, .005), w + .1, 3)
        elif sims: pl(k, tint(rahm, .85), (0, -.06, 0), (w + .12, .03, .055))
def tor27(k, p, w=.34, h=.56, ry=0, rahm=SAND, c=HZ3, bogen=True):
    """Bohlentür, auf Wunsch mit rundem Steinbogen"""
    with k.at(p, ry):
        pl(k, rahm, (0, 0, 0), (w + .14, h, .035)); qd(k, HZD, (0, 0, .037), (w, h)); [pl(k, mix(c, HZ, k.R(0, .7)), (-w / 2 + w * (i + .5) / 3, 0, .037), (w / 3 * .9, h * .98, .015)) for i in range(3)]; [qd(k, IRON, (0, h * y, .055), (w * .9, .03)) for y in (.22, .72)]; k.ball(GOLD, (w * .3, h * .46, .062), .018, 0)
        if bogen: disc_half(k, rahm, (0, h, .035), w / 2 + .07, 7); disc_half(k, c, (0, h, .04), w / 2 - .01, 7)
        bx(k, FELD, (0, 0, .1), (w + .14, .045, .18))
def balken(k, p, w, h, d, ry=0, c=HZ, r=.15):
    """Blockwand, dunkel, mit gekreuzten Eckköpfen; Wandfläche vorn bei d/2 + .04"""
    with k.at(p, ry):
        bx(k, mix(c, HZD, .6), (0, 0, 0), (w - .04, h, d - .04)); n = max(2, round(h / r)); q = h / n
        for i in range(n):
            a, b = (.2, .06) if i % 2 else (.06, .2); y = i * q
            for s in (1, -1): bx(k, mix(c, HZ2, k.R(0, .8)), (0, y, s * d / 2), (w + a, q * .9, .08), ohne=(0, 3 if s > 0 else 2)); bx(k, mix(c, HZ2, k.R(0, .8)), (s * w / 2, y, 0), (.08, q * .9, d + b), ohne=(0, 5 if s > 0 else 4))
def dach27(k, w, L, h, rh, S=SCHW, over=.3, eo=.3, rows=3, band=None, tw=.32, steine=3, barge=HZ2):
    """Flaches Satteldach, First entlang z (Giebel vorn), mit Schwerstangen und Steinen; im örtlichen System, Traufhöhe h"""
    rf(k, S, (0, h, 0), L, w, rh, over, PI / 2, rows, tw, band, barge, eo, HZ2)
    for s in (1, -1):
        for f in (.3, .72) if steine else ():
            x = f * (w / 2 + over); y = h + rh * (1 - x / (w / 2)) + .12; l = L / 2 + eo - .12; k.rod(HZ3, (s * x, y, -l), (s * x, y, l), .022, 4)
            for i in range(steine): k.rock(mix(BRU, BRU2, k.R()), (s * (x + .02), y + .035, -l + 2 * l * (i + k.R(.25, .75)) / steine), (.085, .06, .075), 5)
def laube(k, p, w, t=.24, h=.2, n=None, kasten=True, stuetz=True):
    """Geschnitzte Laube (Balkon) mit ausgesägten Brettern, Bügen und Geranien; p = Mitte unten an der Wand"""
    with k.at(p):
        bx(k, HZ2, (0, 0, t / 2), (w, .05, t), ohne=()); n = n or max(4, round(w / .13)); [pl(k, T if i % 4 == 1 else mix(HZ3, HZ, k.R()), (-w / 2 + w * (i + .5) / n, .03, t - .03), (w / n * .74, h, .025)) for i in range(n)]; bx(k, HZ3, (0, h + .03, t - .015), (w + .04, .035, .05)); [bx(k, HZ, (s * (w / 2 - .02), .05, t / 2), (.03, h, t - .04)) for s in (1, -1)]
        if stuetz: [k.beam(HZ2, (s * w * .4, -.2, .0), (s * w * .4, .0, t - .05), .05, .05, 0) for s in (1, -1)]
        if kasten: m = max(1, round(w / .55)); [blumen(k, (-w / 2 + w * (i + .5) / m, h - .06, t - .005), w / m * .72, 4) for i in range(m)]
def chalet(k, p, w, h, d, rh, ry=0, sh=.45, sock=PUTZ, S=SCHW, over=.3, eo=.32, rows=3, band=None, nf=3, lauben=1, tx=0, steine=3, c=HZ, tuer=True, sfen=True, tw=.32, zier=True):
    """Chalet: heller Steinsockel (Höhe sh), Blockbau, Giebel zur Front, Laube mit Geranien, weit vorspringendes Steindach. h = Traufhöhe"""
    with k.at(p, ry):
        bx(k, FELD, (0, 0, 0), (w + .1, .1, d + .1)); bx(k, sock, (0, .1, 0), (w + .03, sh - .1, d + .03)); [bx(k, mix(BRU, BRU2, k.R()), (x * w / 2, .1 + i * (sh - .1) / 2, z * d / 2), (.16 if i else .22, (sh - .1) / 2 * .8, .22 if i else .16)) for x in (1, -1) for z in (1, -1) for i in range(2)]
        balken(k, (0, sh, 0), w, h - sh, d, 0, c); gab(k, (0, h, 0), d + .06, w + .1, rh * .97, mix(c, HZ2, .5), PI / 2); dach27(k, w, d, h, rh, S, over, eo, rows, band, tw, steine)
        z = d / 2 + .04; zw = d / 2 + .05                                 # Vorderkante Holz, Giebelbrett
        if tuer: tor27(k, (tx, .02, d / 2 + .012), .3, min(.42, sh - .05), 0, BRU, HZ3, False) if sh > .42 else tor27(k, (tx, .06, z), .28, .46, 0, HZ3, HZ, False)
        if sfen and sh > .4: [fen(k, (x, sh * .42, d / 2 + .013), .13, .15, 0, BRU, False, False, True, False) for x in (-w * .33, w * .33) if abs(x - tx) > .3]
        y = sh + (h - sh) * .36; [fen(k, ((i - (nf - 1) / 2) * w / nf * .96, y, z), min(.17, w / nf - .32), min(.24, h - y - .08), 0, HZ3, True) for i in range(nf)]
        if lauben: laube(k, (0, sh + .0, z - .02), w + .12, .24, .17)
        if lauben > 1: laube(k, (0, h + .01, zw - .02), w * .66, .22, .15, None, True, True); fen(k, (0, h + .2, zw), .15, .17, 0, HZ3, rh > .55 and w > 1.7)
        elif rh > .3: fen(k, (0, h + rh * .24, zw), .14, min(.17, rh * .36), 0, HZ3, w > 1.4 and rh > .4, False, True, False)
        zier and rh > .5 and zeichen27(k, (0, h + rh * .7, zw), .07); [fen(k, (s * (w / 2 + .04), y, 0), .15, .2, s * PI / 2, HZ3, True) for s in (1, -1)]
def stadel(k, p, w, h, d, rh, ry=0, st=.34, S=SCHW, steine=2, over=.24, eo=.26):
    """Speicher auf Holzstelzen mit runden Steinplatten gegen Mäuse"""
    with k.at(p, ry):
        for x in (-1, 0, 1) if w > 1.5 else (-1, 1):
            for z in (-1, 1): q = (x * (w / 2 - .12), 0, z * (d / 2 - .12)); bx(k, BRU2, q, (.2, .08, .2)); lat(k, [(.05, .08), (.07, st - .07)], HZ3, 6, q, cap=False); lat(k, [(.05, st - .08), (.19, st - .07), (.2, st - .02)], [BRU2, BRU], 8, q, k.R(), BRU)
        bx(k, HZ2, (0, st - .02, 0), (w + .1, .07, d + .1), ohne=()); balken(k, (0, st + .04, 0), w, h - st - .04, d, 0, mix(HZ, HZ2, .35)); gab(k, (0, h, 0), d + .06, w + .1, rh * .97, HZ2, PI / 2); dach27(k, w, d, h, rh, S, over, eo, 2, None, .32, steine)
        tor27(k, (0, st + .06, d / 2 + .04), .3, min(.44, h - st - .1), 0, T, HZ3, False); k.beam(HZ3, (.0, .02, d / 2 + .5), (.0, st + .02, d / 2 + .08), .26, .04, 0); [bx(k, HZ2, (0, .06 + i * .09, d / 2 + .44 - i * .13), (.28, .03, .03)) for i in range(3)]
def tanne(k, p, s=1., schnee=False):
    x, y, z = p; k.cyl(0x5a4030, p, .05 * s, .25 * s, 5, .8); q = k.R(0, 6)
    for i, (r, a, h) in enumerate(((.32, .16, .42), (.26, .4, .38), (.18, .63, .36))): k.cone(mix(0x2f5f3d, 0x477a48, k.R()), (x, y + a * s, z), r * s, h * s, 7, ph=q + i)
def enzian(k, p, n=5, r=.16):
    """Büschel blauer Enziane und gelber Trollblumen"""
    for i in range(n): a = i * 2.4; q = r * math.sqrt((i + .5) / n); x, z = p[0] + math.sin(a) * q, p[2] + math.cos(a) * q; k.cone(0x5f8f3f, (x, .03, z), .035, .08, 4); lat(k, [(.012, .08), (.035, .14)], 0x2f55c8 if i % 4 else 0xf0c63a, 5, (x, 0, z), k.R())
def kuh(k, p, ry=0, s=1., c=0x8a6248, fleck=None, grast=False):
    """Kuh mit Hörnern und Glocke am Riemen in Spielerfarbe"""
    with k.at(p, ry, s):
        [k.rod(tint(c, .75), (x, 0, z), (x, .19, z), .026, 4, 1.3) for x in (.07, -.07) for z in (.15, -.16)]; k.blob(c, (0, .27, 0), (.115, .12, .25), 1, .02); k.blob(0xd9b8a2, (0, .165, -.09), (.05, .04, .06), 0, 0)
        if fleck: [k.blob(fleck, (x, y, z), (.05, .075, .08), 0, .1) for x, y, z in ((.082, .29, .06), (-.082, .3, -.08), (.075, .27, -.14))]
        h = (0, .13, .37) if grast else (0, .4, .32); k.rod(c, (0, .3, .18), h, .062, 5, .8); k.beam(c, (h[0], h[1] + .04, h[2] - .01), (h[0], h[1] - .1, h[2] + (.05 if grast else .11)), .09, .08, 0); k.beam(0xe0cdb8, (h[0], h[1] - .08, h[2] + (.04 if grast else .09)), (h[0], h[1] - .12, h[2] + (.06 if grast else .135)), .1, .07, 0)
        [(k.rod(0xefe6cc, (e * .035, h[1] + .04, h[2]), (e * .1, h[1] + .075, h[2] + .02), .014, 4, .7), k.rod(0xefe6cc, (e * .1, h[1] + .075, h[2] + .02), (e * .1, h[1] + .13, h[2] + .03), .01, 3, .2), k.cone(tint(c, .85), (e * .045, h[1] + .01, h[2] - .01), .025, .08, 3, (0, 0, -e * 1.75))) for e in (1, -1)]
        g = (0, .24 if not grast else .15, .24 if not grast else .29); lat(k, [(.075, 0), (.075, .035)], T, 7, (0, g[1] + .075, g[2]), cap=False, rx=.6); lat(k, [(.05, 0), (.04, .06), (.018, .08)], GOLD, 6, (0, g[1] - .035, g[2] + .055)); k.tube(tint(c, .7), [(0, .33, -.23), (0, .24, -.28), (0, .12, -.27)], .011, 3)
def kaese(k, p, r=.13, n=1, schnitt=False):
    """Käselaibe, gestapelt; schnitt = oberster angeschnitten"""
    x, y, z = p
    for i in range(n): lat(k, [(r * .94, 0), (r, .02), (r, .065), (r * .94, .085)], [0xd9a648, 0xd09a3c, 0xe2b356], 9, (x + k.R(-.01, .01), y + i * .087, z), k.R(), 0xe9c26c)
    if schnitt: k.add([(x, y + n * .087 + .002, z), (x + r * .9, y + n * .087 + .002, z + r * .3), (x + r * .6, y + n * .087 + .002, z + r * .75)], [(2, 1, 0)], 0xfbe9a8, jit=0)
def alphorn(k, p, ry=0, s=1., mann=True):
    """Bläser mit Alphorn, dessen Becher am Boden aufliegt"""
    with k.at(p, ry, s):
        if mann: lt27(k, (0, 0, 0), 0, T)
        k.tube(HZ3, [(0, .39, .06), (0, .22, .5), (0, .07, .92), (0, .06, 1.02), (0, .14, 1.12)], [.014, .022, .035, .045, .08], 6); lat(k, [(.036, 0), (.036, .03)], T, 6, (0, .2, .53), cap=False, rx=1.95)
def lt27(k, p, ry=0, c=T, s=1., hut=HZ2):
    """Zierfigur mit flachem Barett und Feder"""
    x, y, z = p
    with k.at(p, ry, s): lat(k, [(.07, 0), (.09, .2), (.06, .355)], [c, c], 6, m=mt(c)); k.ball(0xe6b590, (0, .4, 0), .055, 0)
    k.cyl(hut, (x, y + .43 * s, z), .075 * s, .03 * s, 7, .85, m=mt(hut)); k.cone(KREIDE, (x + .05 * s, y + .45 * s, z), .014 * s, .11 * s, 3, (-.5, 0, -.4))
def flagge27(k, p, h=1.6, w=.5, l=.46, ry=0, r=.026):
    """Quadratische Fahne in Spielerfarbe mit durchgehenden weißen Flammen aus der Mitte"""
    x, y, z = p; ry = PI if not ry and x > .95 else ry; k.rod(HZ3, p, (x, y + h, z), r, 6, .7); k.cone(STEEL, (x, y + h, z), .03, .11, 4)
    with k.at((x, y + h - l - .04, z), ry):
        X = [(0, 0), (w * .34, .03), (w * .67, -.02), (w, .035)]; f = lambda u: next(a[1] + (b[1] - a[1]) * (u - a[0]) / (b[0] - a[0]) for a, b in zip(X, X[1:]) if u <= b[0] + 1e-6)
        for a, b in zip(X, X[1:]): k.add([(a[0], 0, a[1]), (b[0], 0, b[1]), (b[0], l, b[1]), (a[0], l, a[1])], [(0, 1, 2, 3), (3, 2, 1, 0)], T, 't', jit=0)
        for (u0, v0), (u1, v1) in (((.0, .0), (.3, .0)), ((1., .0), (1., .3)), ((1., 1.), (.7, 1.)), ((.0, 1.), (.0, .7))):
            for q in (.007, -.007): P = [(u * w, v * l, f(u * w) + q) for u, v in ((u0, v0), (u1, v1), ((u1 + .5) / 2 + (v1 - v0) * .16, (v1 + .5) / 2 - (u1 - u0) * .16), (.5, .5), ((u0 + .5) / 2 + (v1 - v0) * .1, (v0 + .5) / 2 - (u1 - u0) * .1))]; k.add(P, [(0, 1, 2, 3, 4) if q > 0 else (4, 3, 2, 1, 0)], KREIDE, jit=0)
def behang27(k, p, w=.3, h=.7, ry=0):
    """Schmales Wandbanner, geflammt, mit zwei Zipfeln"""
    with k.at(p, ry): k.rod(HZ3, (-w / 2 - .05, .01, .02), (w / 2 + .05, .01, .02), .018, 4); k.add([(-w / 2, 0, .03), (-w / 2, -h, .035), (0, -h * .84, .04), (w / 2, -h, .035), (w / 2, 0, .03)], [(0, 1, 2, 3, 4)], T, 't', jit=0); [k.add([(e * w * .5, -h * a, .043), (e * w * .5, -h * (a + .12), .043), (0, -h * (a + .02), .046), (e * w * .06, -h * (a - .06), .046)], [(0, 1, 2, 3) if e < 0 else (3, 2, 1, 0)], KREIDE, jit=0) for e in (1, -1) for a in (.18, .5)]
def rauten(k, p, w, L, h, over=.1, eo=.0, ry=0, cols=14, rows=8, F=(0x9a4632, 0xe6c765, 0x4e7d58), q=6, tf=True, sides=(1, -1), dicke=.05, gleich=False):
    """Satteldach aus glasierten Biberschwänzen im Rautenmuster, First entlang x; F = Grund, Linie, Herz (Mitte in Spielerfarbe)"""
    with k.at(p, ry):
        W = w / 2 + eo; D = L / 2 + over; y0 = -h * over / (L / 2)
        for s in sides:
            n, m = (cols, rows) if s > 0 or gleich else (max(3, cols // 2), max(3, rows // 2)); P = lambda i, j, t=0.: (s * (-W + 2 * W * i / n), y0 + (h - y0) * j / m + .04 + t, s * (D * (1 - j / m)))
            for j in range(m):
                G = {}                                                    # gleiche Farbe nebeneinander = ein Feld
                for i in range(n):
                    a, b = (i + j) % q, (i - j) % q; c = F[1] if a == 0 or b == 0 else T if tf and a in (q // 2, q // 2 - 1) and b in (q // 2, q // 2 + 1) else F[2] if a == q // 2 or b == q // 2 else F[0]
                    if s < 0 and not gleich: c = F[0] if (i + j) % 3 else F[2]
                    k.add([P(i, j, dicke), P(i + 1, j, dicke), P(i + 1, j + 1, .012), P(i, j + 1, .012)], [(0, 1, 2, 3)], c, mt(c), jit=.07)
                k.add([P(0, j), P(n, j), P(n, j, dicke), P(0, j, dicke)], [(0, 1, 2, 3)], tint(F[0], .6), jit=0)
            k.add([P(0, 0), P(n, 0), P(n, m), P(0, m)], [(3, 2, 1, 0)], HZD, jit=0)
        bx(k, tint(F[0], .8), (0, h + .0, 0), (2 * W, .09, .12))
def treppen(k, p, w, h, n=5, t=.12, c=PUTZ, deck=None, knauf=True):
    """Treppengiebel: gestapelte Stufen mit Deckplatten, Blick ±z; p = Mitte auf Traufhöhe"""
    x, y, z = p; q = h / n
    for i in range(n): b = w * (1 - i / n) + .02; bx(k, c, (x, y + i * q, z), (b, q + (.0 if i < n - 1 else .06), t)); [bx(k, deck or SAND, (x + s * (b / 2 - w / n / 4), y + (i + 1) * q, z), (w / n / 2 + .05, .035, t + .05)) for s in (1, -1)] if i < n - 1 else bx(k, deck or SAND, (x, y + h + .06, z), (b + .06, .04, t + .05))
    knauf and k.ball(GOLD, (x, y + h + .15, z), .045, 0)
def erker(k, p, w=.42, h=.62, t=.2, ry=0, c=SAND, dach=ZGB, fenster=1, spitz=True):
    """Erker auf Konsole mit bemalter Brüstung und kleinem Helm; p = Mitte unten an der Wand"""
    with k.at(p, ry):
        k.add([(-w / 2, 0, 0), (w / 2, 0, 0), (w / 2, 0, t), (-w / 2, 0, t), (0, -.2, 0)], [(3, 2, 4), (2, 1, 4), (0, 3, 4)], tint(c, .85), jit=.02); bx(k, c, (0, 0, t / 2), (w, h, t), ohne=(0, 3)); bx(k, tint(c, .85), (0, h * .36, t / 2 + .01), (w + .05, .035, t + .02)); bx(k, tint(c, .85), (0, h - .03, t / 2 + .01), (w + .06, .05, t + .03))
        qd(k, T, (0, .03, t + .004), (w * .82, h * .3)); [k.add([(e * w * .41, .03, t + .008), (e * w * .08, h * .18, t + .008), (e * w * .41, .03 + h * .3, t + .008)], [(0, 2, 1) if e > 0 else (0, 1, 2)], KREIDE, jit=0) for e in (1, -1)]
        for i in range(fenster): x = (i - (fenster - 1) / 2) * w / fenster; qd(k, GLOW, (x, h * .46, t + .004), (w / fenster * .66, h * .4), 'g'); qd(k, c, (x, h * .46, t + .008), (.02, h * .4))
        [k.add([(e * (w / 2 + .003), h * .46, t * .25), (e * (w / 2 + .003), h * .46, t * .8), (e * (w / 2 + .003), h * .86, t * .8), (e * (w / 2 + .003), h * .86, t * .25)], [(3, 2, 1, 0) if e > 0 else (0, 1, 2, 3)], GLOW, 'g', jit=0) for e in (1, -1)]
        if spitz: q = w / 2 + .05; k.add([(-q, h + .02, 0), (-q, h + .02, t + .06), (q, h + .02, t + .06), (q, h + .02, 0), (0, h + .4, .02)], [(1, 2, 4), (0, 1, 4), (2, 3, 4)], dach[0], jit=.03); k.ball(GOLD, (0, h + .43, .03), .035, 0)
def uhr27(k, p, r=.2, ry=0, astro=False):
    """Zeitglocke: goldener Ring, helles Blatt mit zwölf Strichen, Zeiger; astro = Himmelsscheibe mit Sonne und Mond"""
    with k.at(p, ry):
        rng(k, GOLD, (0, 0, 0), r, .035, 14); disc(k, 0x27406b if astro else KREIDE, (0, 0, .038), r * .86, 14); [disc(k, GOLD if astro else HZD, (math.sin(a) * r * .72, math.cos(a) * r * .72, .042), r * .07, 4) for a in [i / 12 * TAU for i in range(12)]]
        if astro: disc(k, 0x4f7fb8, (0, 0, .041), r * .55, 12); disc(k, OCK, (r * .2, r * .22, .045), r * .17, 8); disc(k, KREIDE, (-r * .22, -r * .18, .045), r * .13, 7)
        for a, l in ((.9, .72), (-1.1, .48)): s, c = math.sin(a), math.cos(a); k.add([(-c * r * .05, s * r * .05, .05), (c * r * .05, -s * r * .05, .05), (s * r * l, c * r * l, .05)], [(0, 1, 2)], GOLD if astro else HZD, jit=0)
def bemalt(k, p, w, h, ry=0, art=0, c=KARM):
    """Gemalter Schmuck auf Putz: 0 = Rautenfries, 1 = Rankenfeld mit Zeichen, 2 = Eckquader"""
    with k.at(p, ry):
        if art == 0: n = max(3, round(w / .16)); qd(k, c, (0, 0, .004), (w, h)); [k.add([(x - w / n * .4, h / 2, .008), (x, h * .1, .008), (x + w / n * .4, h / 2, .008), (x, h * .9, .008)], [(0, 1, 2, 3)], OCK if i % 2 else PUTZ, jit=0) for i, x in enumerate([-w / 2 + w * (i + .5) / n for i in range(n)])]
        elif art == 1: qd(k, OCK, (0, 0, .004), (w, h)); qd(k, 0x4c6f9a, (0, h * .06, .007), (w * .88, h * .88)); [k.add([(e * w * .4, h * .08, .01), (e * w * .1, h * .3, .01), (e * w * .4, h * .7, .01)], [(0, 2, 1) if e > 0 else (0, 1, 2)], KREIDE, jit=0) for e in (1, -1)]; disc(k, OCK, (0, h * .68, .011), min(w, h) * .15, 8)
        else: [qd(k, c, (s * (w / 2 - (.05 if i % 2 else .07)), i * h / 6 + .01, .004), (.1 if i % 2 else .14, h / 6 * .72)) for s in (1, -1) for i in range(6)]
def stadthaus(k, p, w, h, d, rh, ry=0, c=PUTZ, stock=2, laube_=False, F=(0x9a4632, 0xe6c765, 0x4e7d58), muster=True, erk=None, tx=0, nf=2, fries=KARM, n=5, ecken=True, S=ZGB, hinten=True, cols=12, rows=8, knauf=True):
    """Verputztes Steinhaus, Treppengiebel zur Front, Fensterreihen mit geflammten Läden, Erker, gemalter Fries, Rautendach. erk = (x, y) Erkerplatz"""
    with k.at(p, ry):
        bx(k, BRU2, (0, 0, 0), (w + .08, .12, d + .08)); bx(k, c, (0, .12, 0), (w, h - .12, d)); z = d / 2 + .002
        rauten(k, (0, h, 0), d - .2, w, rh * .93, .1, 0, PI / 2, cols, rows, F, gleich=True) if muster else rf(k, S, (0, h, 0), d - .2, w, rh * .93, .1, PI / 2, 4, .26, None, None, .0)
        treppen(k, (0, h, d / 2 - .06), w, rh, n, .12, c, None, knauf); hinten and treppen(k, (0, h, -d / 2 + .06), w, rh, n, .12, c, None, False); bx(k, SAND, (0, h - .03, 0), (w + .07, .05, d + .07)); ecken and [bx(k, SAND, (x * w / 2, .12 + i * (h - .15) / 5, q * d / 2), (.1 if i % 2 else .16, (h - .15) / 5 * .6, .16 if i % 2 else .1)) for x in (1, -1) for q in (1, -1) for i in range(5)]
        e = (h - .1) / stock
        if laube_: arkade(k, (0, .1, z), w * .92, e - .08, max(2, round(w / .55)), 0, c, 0x4a3b30, .04)
        elif tx is not None: tor27(k, (tx, .02, z), .3, min(.44, e - .2)); [fen(k, (x, .26, z), .14, .2, 0, SAND, True) for x in ((-w * .3, w * .3) if w > 1.3 else (w * .28,)) if abs(x - tx) > .36]
        for s in range(1, stock):
            y = .1 + e * s; fries and bemalt(k, (0, y - .06, z), w * .84, .1, 0, 0, fries)
            for i in range(nf):
                x = (i - (nf - 1) / 2) * w / nf * .92
                if not (erk and abs(x - erk[0]) < .3 and abs(y - erk[1]) < .35): fen(k, (x, y + .16, z), .15, min(.26, e - .26), 0, SAND, True, s == 1)
        if erk: erker(k, (erk[0], erk[1], z - .002), .4, .56, .2)
        fen(k, (0, h + rh * .14, z), .14, rh * .24, 0, SAND, w > 1.05); zeichen27(k, (0, h + rh * .66, z), min(.1, w * .07))
        for s in (1, -1): [fen(k, (s * (w / 2 + .002), .1 + e * q + .16, x), .14, min(.24, e - .24), s * PI / 2, SAND, True) for q in range(stock) for x in ((-d * .22, d * .22) if d > 1.3 else (0,))]
def bannerbrunnen(k, p, s=1., ry=0):
    """Stadtbrunnen: achteckiger Trog, bunte Säule, darauf der Bannerträger"""
    with k.at(p, ry, s):
        lat(k, [(.56, 0), (.56, .07), (.46, .08), (.48, .34), (.51, .38), (.42, .38), (.41, .3)], [BRU2, BRU2, SAND, SAND2, SAND, SAND2], 8, ph=PI / 8, cap=0x57a5bd); lat(k, [(.12, .28), (.12, .5), (.075, .56), (.065, .95), (.12, 1.03), (.13, 1.1)], [SAND, SAND2, T, GOLD, SAND], 8, cap=SAND); [k.tube(IRON, [(math.sin(a) * .1, .5, math.cos(a) * .1), (math.sin(a) * .24, .52, math.cos(a) * .24), (math.sin(a) * .27, .32, math.cos(a) * .27)], .012, 3) for a in (0, TAU / 4, TAU / 2, TAU * .75)]
        with k.at((0, 1.1, 0)): [k.rod(c, (x, 0, 0), (x * .8, .17, 0), .03, 5, 1.2) for x, c in ((.04, T), (-.04, KREIDE))]; lat(k, [(.075, .15), (.06, .2), (.085, .32), (.04, .36)], STEEL, 7); k.ball(0xe6b590, (0, .4, 0), .047, 0); k.cyl(T, (0, .425, 0), .07, .028, 7, .8, m='t'); k.cone(KREIDE, (.03, .44, -.02), .016, .13, 3, (-.6, 0, 0)); k.rod(0xe6b590, (.08, .31, 0), (.15, .24, .06), .024, 4); k.rod(HZ3, (.15, 0, .07), (.15, .8, .07), .012, 4); flagge27(k, (.15, .34, .07), .46, .3, .28, .3, .01)
def trog(k, p, ry=0, s=1.):
    """Dorfbrunnen: ausgehöhlter Stamm, Holzstock mit Rohr, Geranien"""
    with k.at(p, ry, s): [bx(k, BRU2, (x, 0, 0), (.1, .1, .3)) for x in (-.3, .3)]; bx(k, HZ, (0, .08, 0), (.95, .22, .34)); bx(k, 0x5fb0c4, (0, .29, 0), (.84, .012, .24)); bx(k, HZ3, (-.36, 0, -.26), (.13, .72, .13)); k.cone(HZ2, (-.36, .72, -.26), .12, .1, 4, ph=PI / 4); k.rod(IRON, (-.36, .5, -.2), (-.32, .46, .02), .016, 4); k.rod(0xbfe3ec, (-.32, .46, .02), (-.31, .3, .04), .011, 3); blumen(k, (.18, .3, -.2), .4, 3)
def zaun27(k, a, b, h=.3):
    """Weidezaun: Pfosten mit zwei schrägen Latten"""
    n = max(1, round(math.dist(a, b) / .6)); P = [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n + 1)]
    for i, (x, z) in enumerate(P):
        k.rod(HZ3, (x, 0, z), (x, h + .06, z), .028, 5)
        if i < n: u, v = P[i + 1]; [k.beam(mix(HZ3, 0xa58a66, k.R()), (x, h * t, z), (u, h * t + .03, v), .025, .05, 0) for t in (.45, .85)]
def piken(k, p, ry=0, n=6, w=.9, h=1.5):
    """Gestell mit langen Piken und Halbarten"""
    with k.at(p, ry):
        [k.beam(HZ2, (q * w / 2, 0, e * .15), (q * w / 2, .7, 0), .05, .05, 0) for q in (1, -1) for e in (1, -1)]; bx(k, HZ3, (0, .64, 0), (w + .14, .06, .06))
        for i in range(n):
            x = -w / 2 + w * (i + .5) / n; a, b = (x, .02, .16), (x, h * (.72 if i % 3 == 1 else 1), -.12 * (.72 if i % 3 == 1 else 1)); k.rod(HZ3, a, b, .014, 4); k.cone(STEEL, (b[0], b[1] - .01, b[2]), .02, .13, 4)
            if i % 3 == 1: k.add([(x, b[1] - .16, b[2] + .03), (x + .11, b[1] - .18, b[2] + .03), (x + .1, b[1] + .0, b[2] + .01), (x, b[1] - .04, b[2] + .01)], [(0, 1, 2, 3), (3, 2, 1, 0)], STEEL, jit=.03); k.cone(STEEL, (x - .01, b[1] - .1, b[2] + .02), .018, .09, 3, (0, 0, PI / 2))
def bruch(k, p, w, h, d, ry=0, c=BRU, n=None, putz=0.):
    """Bruchsteinkörper mit hervorstehenden Steinen; putz = Anteil Kalkputz in der Farbe"""
    with k.at(p, ry):
        g = mix(c, PUTZ, putz); bx(k, g, (0, 0, 0), (w, h, d))
        for i in range(n if n is not None else int((w + d) * h * 7)): s = i % 4; L, D, r = ((w, d, 0), (d, w, PI / 2), (w, d, PI), (d, w, -PI / 2))[s]; q = k.R(.1, .2); u = (k.R(-.5, .5)) * (L - q); a = k.at((0, 0, 0), r); a.__enter__(); pl(k, mix(g, k.pick((BRU2, STEIN, 0x9b8f7a)), k.R(.35, .9)), (u, k.R(.02, max(.03, h - .1)), D / 2), (q, k.R(.06, .1), .018)); a.__exit__(None, None, None)
def spitzhelm(k, p, w, h, S=ZGB, over=.1, rows=4, band=None, fahne=True, n=4):
    """Steiler Helm über Quadrat (n = 4) oder Rund, Knauf und Wetterfahne"""
    x, y, z = p; r = (w / 2 + over) * (math.sqrt(2) if n == 4 else 1); cf(k, S, p, r, h, n, rows, band, PI / 4 if n == 4 else 0., None, max(2, round(w / .28)) if n == 4 else 1); k.ball(GOLD, (x, y + h + .02, z), .045, 0)
    if fahne: k.rod(IRON, (x, y + h, z), (x, y + h + .34, z), .012, 4); k.add([(x, y + h + .32, z), (x + .24, y + h + .29, z), (x + .15, y + h + .24, z), (x + .24, y + h + .18, z), (x, y + h + .17, z)], [(0, 1, 2, 3, 4), (4, 3, 2, 1, 0)], T, 't', jit=0)
# ====================================================================== Haupthallen
def hall_0_27(k):                                                       # Talgemeinde: großes Chalet, Stadel auf Steinplatten, Käsekessel, Kühe, Alphorn, Brunnentrog, Weidezaun
    bod(k, 5.85, 5.85, WIESE); pfl(k, (0, 0, .35), 1.5, 1.0, FELD, FELD2, .4); chalet(k, (.1, 0, -1.25), 2.75, 1.42, 1.75, .78, 0, .5, nf=4, lauben=2, tx=-.45, rows=4, band=RAND, steine=4)
    bx(k, PUTZ2, (1.0, 0, -1.7), (.34, 2.55, .34)); bx(k, BRU2, (1.0, 2.5, -1.7), (.42, .07, .42)); k.mark('smoke', (1.0, 2.75, -1.7)); stadel(k, (-1.95, 0, .85), .95, 1.12, .95, .36, PI / 2 - .1)
    with k.at((1.35, 0, .75)): lat(k, [(.3, 0), (.3, .08)], BRU2, 9, cap=0x3a2a20); [k.rod(HZ, (math.sin(a) * .34, 0, math.cos(a) * .34), (0, .98, 0), .022, 4) for a in (.3, 2.4, 4.5)]; k.rod(IRON, (0, .95, 0), (0, .55, 0), .01, 3); lat(k, [(.1, .2), (.22, .28), (.24, .46), (.21, .52)], [BRONZE, 0xb8743a, BRONZE], 9, cap=0xf6ecc8); k.mark('fire', (0, .12, 0)); k.mark('smoke', (0, .7, 0))
    kaese(k, (.88, 0, .95), .14, 3); kaese(k, (.95, 0, 1.28), .14, 2, True); trog(k, (2.15, 0, -.35), -PI / 2, 1.05); kuh(k, (-1.0, 0, 2.05), -1.9, 1.05); kuh(k, (2.0, 0, 1.55), 2.6, 1., 0xe9dfcf, 0x6a4632, True); alphorn(k, (-1.15, 0, 1.15), 1.35, 1.05)
    zaun27(k, (-2.4, 2.4), (-.75, 2.62)); zaun27(k, (.85, 2.62), (2.4, 2.35)); zaun27(k, (2.4, 2.35), (2.66, .7)); [tanne(k, (x, 0, z), s) for x, z, s in ((-2.35, -2.1, 1.7), (-2.0, -1.2, 1.2), (2.4, -2.2, 1.6), (2.5, -1.4, 1.1))]; [flagge27(k, (e * .82, 0, .62) if e < 0 else (2.45, 0, .15), 1.75) for e in (-1, 1)]
    [enzian(k, (x, 0, z)) for x, z in ((1.5, 2.2), (-2.4, 1.95), (.55, 1.6))]; hayb(k, (-2.45, 0, -.1), .4, 1.1); k.mark('spots', (0, 0, 2.15), PI)
def hall_1_27(k):                                                       # Marktflecken: gemauertes Erdgeschoss mit Lauben, breites Chalet darüber, Treppengiebelflügel mit Erker, Glockentürmchen, Brunnen
    bod(k, 5.85, 5.85, mix(WIESE, GASSE, .35)); pfl(k, (0, 0, 1.0), 3.6, 2.6, STEIN, FELD, .44)
    with k.at((.45, 0, -1.3)):
        bx(k, BRU2, (0, 0, 0), (3.3, .12, 2.0)); bx(k, PUTZ, (0, .12, 0), (3.2, .83, 1.9)); [bx(k, SAND, (x * 1.6, .12 + i * .2, z * .95), (.12 if i % 2 else .2, .13, .2 if i % 2 else .12)) for x in (1, -1) for z in (1, -1) for i in range(4)]; arkade(k, (-.75, .1, .952), 1.55, .74, 3, 0, PUTZ, 0x4a3b30); tor27(k, (.42, .02, .952), .4, .5); fen(k, (1.1, .36, .952), .18, .26, 0, SAND, True, True); [fen(k, (1.602, .38, z), .16, .24, PI / 2, SAND) for z in (-.45, .45)]
        with k.at((0, .95, 0)): balken(k, (0, 0, 0), 3.15, .78, 1.85); gab(k, (0, .78, 0), 1.95, 3.25, .9, HZ2, PI / 2); dach27(k, 3.15, 1.85, .78, .93, SCHW, .32, .36, 4, RAND, .34, 4); laube(k, (0, 0, .945), 3.2, .27, .18); [fen(k, (x, .26, .965), .17, .26, 0, HZ3) for x in (-1.2, -.6, 0, .6, 1.2)]; laube(k, (0, .8, .985), 1.9, .24, .16); [fen(k, (x, 1.03, .99), .15, .19, 0, HZ3) for x in (-.45, .45)]; zeichen27(k, (0, 1.5, .99), .09); [fen(k, (s * 1.615, .26, z), .16, .24, s * PI / 2, HZ3) for s in (1, -1) for z in (-.45, .45)]
        with k.at((.0, 2.56, -.35)): bx(k, HZ3, (0, 0, 0), (.42, .3, .42)); [bx(k, HZ2, (x * .17, .3, z * .17), (.06, .3, .06)) for x in (1, -1) for z in (1, -1)]; lat(k, [(.12, .34), (.09, .45), (.03, .5)], GOLD, 7); spitzhelm(k, (0, .6, 0), .42, .62, SCHW, .08, 3, None)
    stadthaus(k, (-1.95, 0, -.55), 1.35, 1.75, 1.75, .85, 0, PUTZ, 2, False, erk=(.0, .95), tx=-.05, nf=2)
    bannerbrunnen(k, (1.65, 0, 1.55), .95); kuh(k, (-1.75, 0, 1.75), 1.2, 1.); lt27(k, (-1.3, 0, 1.95), -1.9, KARM); karre(k, (2.3, 0, .55), -PI / 2, (0xe2b356, 0xd09a3c)); kaese(k, (2.05, 0, .1), .13, 3); [flagge27(k, (x, 0, z), 1.9) for x, z in ((-.85, .95), (2.62, 1.25))]; [tanne(k, (x, 0, z), s) for x, z, s in ((-2.45, -2.25, 1.5), (-1.7, -2.4, 1.15), (2.4, -2.4, 1.3))]
    [enzian(k, (x, 0, z), 6) for x, z in ((-2.5, 1.1), (2.4, 2.45), (-.95, 2.6))]; chim27(k, (1.45, 2.05, -1.85), .85); k.mark('spots', (0, 0, 2.75), PI)
def chim27(k, p, h=.6, w=.24):
    """Gekalkter Kamin mit Dächlein aus Ziegeln"""
    with k.at(p): bx(k, PUTZ2, (0, 0, 0), (w, h, w)); bx(k, BRU2, (0, h - .02, 0), (w + .07, .05, w + .07)); [bx(k, BRU2, (x * w * .35, h + .03, 0), (.05, .1, w)) for x in (1, -1)]; bx(k, 0x9a4632, (0, h + .13, 0), (w + .08, .04, w + .06)); k.mark('smoke', (0, h + .25, 0))
def hall_2_27(k):                                                       # Stadt: Zunfthaus aus Sandstein mit Rautendach und Lauben, Zeitglockenturm in der Mitte, zwei Giebelhäuser, Bannerträgerbrunnen
    bod(k, 5.9, 5.9, GASSE); pfl(k, (0, 0, 1.4), 4.5, 2.4, STEIN, FELD, .46)
    with k.at((0, 0, -1.35)):
        bx(k, BRU2, (0, 0, 0), (4.4, .13, 2.1)); bx(k, SAND, (0, .13, 0), (4.25, 1.72, 1.95)); [arkade(k, (e * 1.35, .1, .977), 1.45, .82, 3, 0, SAND, 0x4a3b30) for e in (1, -1)]; bx(k, SAND2, (0, .97, 0), (4.35, .07, 2.05)); bx(k, SAND2, (0, 1.8, 0), (4.4, .07, 2.1))
        [fen(k, (e * x, 1.18, .977), .18, .34, 0, PUTZ, True, True) for e in (1, -1) for x in (.84, 1.35, 1.86)]; [fen(k, (x, 1.2, -.977), .17, .3, PI, PUTZ) for x in (-1.7, -.6, .6, 1.7)]; [fen(k, (e * 2.127, y, z), .17, .28, e * PI / 2, PUTZ) for e in (1, -1) for z in (-.5, .5) for y in (.4, 1.22)]
        rauten(k, (0, 1.85, 0), 4.05, 1.95, 1.12, .12, 0, 0, 34, 10); [(k.at((e * 2.07, 1.85, 0), PI / 2).__enter__(), treppen(k, (0, 0, 0), 1.98, 1.22, 6, .14, SAND, SAND2), k.st.pop()) for e in (1, -1)]
    with k.at((0, 0, -.3)):                                             # Zeitglockenturm
        bruch(k, (0, 0, 0), 1.16, 1.0, 1.16, 0, SAND, 16); bx(k, SAND, (0, 1.0, 0), (1.08, 1.98, 1.08)); [bx(k, SAND2, (x * .54, 1.0 + i * .28, z * .54), (.1 if i % 2 else .18, .18, .18 if i % 2 else .1)) for x in (1, -1) for z in (1, -1) for i in range(7)]; bx(k, SAND2, (0, .97, 0), (1.24, .07, 1.24)); tor27(k, (0, .02, .58), .5, .56, 0, SAND2, HZ3)
        qd(k, 0x3f5f92, (0, 1.12, .544), (.86, 1.8)); [bemalt(k, (0, y, .546), .86, .09, 0, 0, KARM) for y in (1.12, 1.76, 2.83)]; uhr27(k, (0, 1.5, .55), .23, 0, True); uhr27(k, (0, 2.36, .55), .38); [disc(k, OCK, (e * .34, y, .549), .05, 6) for e in (1, -1) for y in (1.95, 2.74)]; [uhr27(k, (e * .545, 2.36, 0), .3, e * PI / 2) for e in (1, -1)]
        bx(k, SAND2, (0, 2.98, 0), (1.24, .09, 1.24)); spitzhelm(k, (0, 3.07, 0), 1.1, 1.5, ZGB, .16, 6, lambda i, j: j in (1, 3), False); [(bx(k, PUTZ, (0, 3.2, e * .52), (.26, .26, .3)), k.add([(-.17, 3.46, e * .7), (.17, 3.46, e * .7), (0, 3.7, e * .7), (0, 3.7, e * .25), (-.17, 3.46, e * .3), (.17, 3.46, e * .3)], [(0, 1, 2), (2, 1, 0), (0, 2, 3, 4), (4, 3, 2, 0), (1, 5, 3, 2), (2, 3, 5, 1)], ZGB[0], jit=.02), qd(k, HZD, (0, 3.25, .672), (.13, .16)) if e > 0 else None) for e in (1, -1)]
        with k.at((0, 4.42, 0)): bx(k, HZ3, (0, 0, 0), (.28, .05, .28)); [bx(k, HZ3, (x * .11, 0, z * .11), (.045, .3, .045)) for x in (1, -1) for z in (1, -1)]; lat(k, [(.09, .06), (.06, .16), (.02, .2)], GOLD, 7); spitzhelm(k, (0, .3, 0), .28, .5, ZGB, .06, 2, None)
    [stadthaus(k, (e * 2.12, 0, .72), 1.2, 1.5, 1.25, .78, 0, c, 2, False, F=f, erk=(0, .82), tx=-.1 * e, nf=2, fries=q, cols=9, rows=8) for e, c, q, f in ((1, 0xe9cf9a, 0x3f6f5a, (0x4e7d58, 0xe6c765, 0x9a4632)), (-1, 0xe7b9a0, KARM, (0x9a4632, 0xe6c765, 0x4e7d58)))]
    bannerbrunnen(k, (0, 0, 1.35), 1.05); [flagge27(k, (e * .95, 0, .75), 2.1, .52, .5, 0 if e > 0 else PI) for e in (1, -1)]; [lt27(k, (x, 0, z), r, c) for x, z, r, c in ((-.85, 1.95, .8, T), (-1.05, 2.15, 2.6, 0x3f6f5a), (1.1, 1.75, -1.2, KARM))]; kaese(k, (1.75, 0, 1.95), .13, 3); [lampost(k, (e * 1.3, 0, 2.5), .85, IRON, 1.15) for e in (1, -1)]; k.mark('spots', (0, 0, 2.9), PI)
# ====================================================================== Wohnhäuser
def holzbeige(k, p, w=.7, ry=0, r=3):
    """Aufgeschichtetes Scheitholz mit Brettchendach"""
    with k.at(p, ry): [k.cyl(k.pick((CUT, 0xc79a62, 0xb98a55)), (-w / 2 + .06 + i * .115 + (j % 2) * .03, .06 + j * .1, .13), .055, .26, 5, 1, (-PI / 2, 0, 0)) for j in range(r) for i in range(int(w / .115) - 1)]; [bx(k, HZ2, (s * w / 2, 0, 0), (.04, r * .1 + .12, .26)) for s in (1, -1)]; k.box(SCHW[0], (0, r * .1 + .1, .02), (w + .14, .03, .38), (.14, 0, 0), b=0)
def geiss(k, p, ry=0, s=.7): kuh(k, p, ry, s, 0xefe9dc)
def kanne(k, p, s=1.): lat(k, [(.06, 0), (.07, .1), (.04, .15), (.05, .19)], [HZ3, HZ3, T], 7, p, cap=KREIDE, s=s)
def fhome_27_0(k):                                                      # Berghof: kleines Chalet mit Laube, Holzbeige, Ziege, Tanne
    bod(k, 2.85, 2.85, WIESE); chalet(k, (-.1, 0, -.5), 1.65, 1.1, 1.2, .5, 0, .34, nf=2, tx=-.42, steine=3, band=RAND, lauben=1); chim27(k, (.35, 1.35, -.8), .45, .2); holzbeige(k, (-1.2, 0, -.5), .8, -PI / 2); tanne(k, (-1.12, 0, .5), 1.15); geiss(k, (.75, 0, .75), -1.1); enzian(k, (-.35, 0, 1.1)); zaun27(k, (.35, 1.22), (1.2, 1.12)); zaun27(k, (1.2, 1.12), (1.24, .3)); pfl(k, (-.5, 0, .45), .4, .7, FELD, FELD2, .3)
def fhome_27_0_b(k):                                                    # Alphütte: Trockenmauer, halb in den Hang gebaut, First quer, Käsebrett, Brunnentrog, Kuh
    bod(k, 2.85, 2.85, WIESE); k.rock(0x7a8c4c, (-.1, .05, -1.05), (1.15, .6, .3), 11, 0)
    with k.at((-.1, 0, -.35)):
        bruch(k, (0, 0, 0), 1.85, .62, 1.15, 0, BRU, 26); balken(k, (.42, .62, 0), 1.0, .34, 1.1); bx(k, HZ2, (-.5, .6, 0), (.85, .36, 1.06)); gab(k, (0, .95, 0), 1.86, 1.2, .5, HZ2); rf(k, SCHW, (0, .95, 0), 1.85, 1.15, .52, .3, 0, 4, .3, RAND, HZ2, .2)
        for f in (.35, .8): z = f * .87; y = .95 + .52 * (1 - z / .575) + .13; k.rod(HZ3, (-.98, y, z), (.98, y, z), .022, 4); [k.rock(BRU, (x + k.R(-.1, .1), y + .03, z + .02), (.08, .06, .07), 5) for x in (-.7, 0, .7)]
        tor27(k, (-.5, .02, .582), .3, .5, 0, HZ3, HZ, False); fen(k, (.4, .26, .582), .18, .2, 0, HZ3, True, True)
    chim27(k, (.55, 1.1, -.6), .45, .22); trog(k, (.75, 0, .95), .15, .85); kuh(k, (-.75, 0, .85), 1.9, .9, 0xe9dfcf, 0x6a4632); [bx(k, HZ3, (1.18, y, -.1), (.22, .035, .7)) for y in (.2, .46)]; [bx(k, HZ2, (1.18, 0, z), (.2, .62, .04)) for z in (-.45, .25)]; [kaese(k, (1.18, y + .035, z), .1) for y in (.2, .46) for z in (-.28, 0)]; kanne(k, (.35, 0, .45)); flagge27(k, (-1.22, 0, .35), 1.3, .4, .38); enzian(k, (.0, 0, 1.2), 4)
def fhome_27_0_c(k):                                                    # Weiler: Stadel auf Steinplatten und niedriges Wohnhaus, Heinzen mit Heu
    bod(k, 2.85, 2.85, WIESE); stadel(k, (-.68, 0, -.55), 1.05, 1.32, 1.1, .4, 0, .36); chalet(k, (.42, 0, -.35), .95, .82, 1.15, .4, 0, .24, nf=1, lauben=0, tx=0, steine=2, over=.12, eo=.22, rows=2, band=RAND, tuer=False); chim27(k, (.62, 1.0, -.6), .4, .18)
    [(k.rod(HZ3, (x, 0, z), (x, .75, z), .022, 4), k.cone(STRAW, (x, .16, z), .2, .52, 7)) for x, z in ((-1.1, .9), (-.62, 1.1))]; lt27(k, (-.1, 0, .85), .5, T); kuh(k, (.85, 0, .95), -1.7, .9); tanne(k, (1.2, 0, .1), .75); enzian(k, (.25, 0, 1.2), 4); kanne(k, (.05, 0, .45))
def ruendi(k, w, h, rh, z, over=.3, c=PUTZ, auf=.42):
    """Gewölbte Holzverschalung (Ründi) unter dem Giebeldach, bemalt"""
    X = w / 2 + over - .04; n = 12; P = []
    for i in range(n + 1): x = -X + 2 * X * i / n; r = h + rh * (1 - abs(x) / (w / 2)) + .0; P += [(x, r, z), (x, min(r - .03, h - rh * over / (w / 2) + (rh * (1 + over / (w / 2)) - auf) * math.sqrt(max(0, 1 - (x / X) ** 2))), z)]
    k.add(P, [f for i in range(n) for f in ((2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2), (2 * i + 2, 2 * i + 3, 2 * i + 1, 2 * i))], c, jit=.02)
def fhome_27_1(k):                                                      # Emmentaler Bauernhaus: hohes tief gezogenes Dach mit Ründi, Laubenreihe, Einfahrt, Miststock mit Hühnern, Garten
    bod(k, 2.9, 2.9, WIESE)
    with k.at((-.15, 0, -.42)):
        w, d, h, rh = 1.75, 1.45, .98, .98; bx(k, PUTZ2, (0, 0, 0), (w + .04, .3, d + .04)); balken(k, (0, .3, 0), w, h - .3, d, 0, HZ3); gab(k, (0, h, 0), d + .04, w + .06, rh * .97, HZ, PI / 2); rf(k, SCHW, (0, h, 0), d, w, rh, .36, PI / 2, 6, .28, BAND, HZ2, .26, HZ2); ruendi(k, w, h, rh, d / 2 + .2, .36); zeichen27(k, (0, h + rh * .72, d / 2 + .205), .075)
        [fen(k, (x, .5, d / 2 + .04), .16, .24, 0, PUTZ2, True, True) for x in (-.55, 0, .55)]; laube(k, (0, h - .02, d / 2 + .02), w * .8, .2, .16); [fen(k, (x, h + .2, d / 2 + .05), .15, .2, 0, PUTZ2, False) for x in (-.22, .22)]; tor27(k, (w / 2 + .04, .02, .1), .34, .5, PI / 2, HZ, HZ3, False); [fen(k, (-w / 2 - .04, .5, z), .15, .22, -PI / 2, PUTZ2) for z in (-.35, .3)]
    chim27(k, (.25, 1.55, -.8), .55, .22); beet(k, (-.85, 0, .95), .8, .5, 4, 0, (GEIST, 0x7fae4a, 0xf2b705, 0x9cc070), HZ3); trog(k, (.8, 0, .95), .1, .8); tanne(k, (1.22, 0, .35), .7); [k.blob(0xf2ece0, (x, .07, z), (.05, .055, .07), 0, .05) for x, z in ((.0, .8), (.2, .65))]; pfl(k, (0, 0, .5), .4, .4, FELD, FELD2, .3)
def fhome_27_1_b(k):                                                    # Oberländer Chalet: hoher weißer Sockel, zwei geschnitzte Lauben, Kuh mit Blumenkranz
    bod(k, 2.9, 2.9, WIESE); chalet(k, (-.17, 0, -.5), 1.9, 1.5, 1.35, .62, 0, .55, nf=3, lauben=2, tx=-.45, steine=3, band=RAND); chim27(k, (.33, 1.75, -.85), .5, .2); kuh(k, (.7, 0, .85), -1.3, .95, 0x7a5a44); kaese(k, (1.2, 0, .45), .11, 3); flagge27(k, (-1.25, 0, .6), 1.45, .42, .4); enzian(k, (-.1, 0, 1.2)); pfl(k, (-.62, 0, .55), .4, .7, FELD, FELD2, .3)
def fhome_27_1_c(k):                                                    # Engadiner Haus: dicke weiße Mauern, Kratzputz, Rundbogentor, Trichterfenster, Erker, Steinplattendach
    bod(k, 2.9, 2.9, mix(WIESE, GASSE, .3)); w, d, h, rh = 1.95, 1.5, 1.28, .55
    with k.at((-.12, 0, -.42)):
        bx(k, BRU2, (0, 0, 0), (w + .08, .1, d + .08)); bx(k, PUTZ, (0, .1, 0), (w, h - .1, d)); gab(k, (0, h, 0), d, w, rh * .97, PUTZ, PI / 2); rf(k, SCHW, (0, h, 0), d, w, rh, .18, PI / 2, 4, .3, RAND, HZ2, .16, BRU2); z = d / 2 + .002
        bemalt(k, (0, .72, z), w * .96, .1, 0, 0, 0x8a7a68); bemalt(k, (0, h - .02, z), w * .9, .08, 0, 0, 0x8a7a68); bemalt(k, (0, .1, z), w, h - .2, 0, 2, 0x9a8a76); tor27(k, (-.5, .02, z), .44, .42, 0, 0x8a7a68, HZ3)
        for x, y in ((.12, .3), (.62, .3), (-.62, .9), (-.15, .9)): k.add([(x - .17, y - .06, z + .004), (x + .17, y - .06, z + .004), (x + .15, y + .3, z + .004), (x - .15, y + .3, z + .004)], [(0, 1, 2, 3)], 0x9a8a76, jit=0); fen(k, (x, y, z + .004), .13, .18, 0, PUTZ2, False, y > .5); [k.add([(x + s * .075, y - .01, z + .034), (x + s * .15, y - .03, z + .034), (x + s * .15, y + .22, z + .034), (x + s * .075, y + .2, z + .034)], [(0, 1, 2, 3) if s > 0 else (3, 2, 1, 0)], T, 't', jit=0) for s in (1, -1)]
        erker(k, (.55, .84, z), .42, .46, .2, 0, PUTZ, (0x8f8778, 0, 0), 1); zeichen27(k, (0, h + rh * .52, z), .09); fen(k, (0, h + .06, z + .002), .13, .14, 0, 0x9a8a76, False, True); [fen(k, (s * (w / 2 + .002), .8, q), .14, .2, s * PI / 2, 0x9a8a76) for s in (1, -1) for q in (-.35, .35)]
    chim27(k, (.33, 1.5, -.8), .5, .24); bx(k, HZ3, (.55, .2, .55), (.8, .05, .2)); [bx(k, BRU2, (x, 0, .55), (.1, .2, .18)) for x in (.25, .85)]; trog(k, (-.75, 0, 1.0), 0, .8); geiss(k, (.65, 0, 1.0), 1.4, .7); lt27(k, (.1, 0, .95), .3, T); tanne(k, (-1.22, 0, .45), .9)
def fhome_27_2(k):                                                      # Bürgerhaus: drei Stockwerke, Treppengiebel, Erker, Rautendach, kleiner Anbau
    bod(k, 2.95, 2.95, GASSE); pfl(k, (0, 0, .95), 2.4, .8, STEIN, FELD, .38); stadthaus(k, (.2, 0, -.4), 1.6, 2.1, 1.6, .95, 0, 0xf0e2c0, 3, False, erk=(.0, .85), tx=-.4, nf=2, cols=12, rows=8, n=6); bx(k, PUTZ, (-.95, 0, -.6), (.8, .85, 1.1)); pf(k, ZGB, (-.93, .85, -.6), .72, 1.1, .4, .1, 0, 3, .26, RAND); fen(k, (-1.03, .36, -.048), .2, .26, 0, SAND, False, True); chim27(k, (.55, 2.4, -.85), .65, .2); flagge27(k, (1.2, 0, .5), 1.6, .42, .4); lt27(k, (.55, 0, .85), 2.6, KARM); fass(k, (-1.15, 0, .2), .8); beet(k, (-.9, 0, .75), .55, .3, 3, 0, (GEIST, 0xf2b705, 0xd86bb0, 0x7fae4a), SAND)
def fhome_27_2_b(k):                                                    # Eckhaus mit Lauben: First quer, runder Eckturm mit Spitzhelm, bemalte Fassade, Marktbänke
    bod(k, 2.95, 2.95, GASSE); pfl(k, (0, 0, .95), 2.4, .8, STEIN, FELD, .38)
    with k.at((-.03, 0, -.45)):
        w, d, h = 2.1, 1.45, 1.72; bx(k, BRU2, (0, 0, 0), (w + .08, .1, d + .08)); bx(k, 0xe6b98f, (0, .1, 0), (w, h - .1, d)); z = d / 2 + .002; arkade(k, (.2, .08, z), 1.6, .74, 3, 0, 0xe6b98f, 0x4a3b30, .04); bemalt(k, (.15, .84, z), 1.7, .1, 0, 0, 0x3f5f92); [fen(k, (x, 1.08, z), .17, .32, 0, PUTZ, True, True) for x in (-.35, .2, .75)]; bemalt(k, (.2, 1.52, z), 1.7, .1, 0, 0, KARM)
        rauten(k, (0, h, 0), w - .2, d, .88, .12, 0, 0, 18, 8, (0x4e7d58, 0xe6c765, 0x9a4632), gleich=True); [(k.at((e * (w / 2 - .06), h, 0), PI / 2).__enter__(), treppen(k, (0, 0, 0), d, .95, 5, .12, 0xe6b98f), k.st.pop()) for e in (1, -1)]; [fen(k, (w / 2 + .002, y, q), .16, .26, PI / 2, PUTZ) for y in (.35, 1.1) for q in (-.35, .3)]; bx(k, SAND, (0, h - .03, 0), (w + .06, .05, d + .06))
        with k.at((-w / 2, 0, d / 2)): lat(k, [(.3, 0), (.27, .1)], BRU2, 10); lat(k, [(.25, .1), (.25, .9), (.28, .93), (.28, 1.0), (.25, 1.02), (.25, 2.0), (.3, 2.05)], [0xe6b98f, SAND, T, SAND, 0xe6b98f, SAND], 10); spitzhelm(k, (0, 2.05, 0), .5, .95, ZGB, .1, 3, None, True, 10); [fen(k, (math.sin(a) * .245, 1.35, math.cos(a) * .245), .11, .28, a, PUTZ, False) for a in (0, 1.25, -1.25, -.62 * 4)]; tor27(k, (0, .02, .245), .22, .5)
    chim27(k, (.37, 2.15, -.75), .55, .2); awn(k, (.62, .8, .32), .9, .42, .16, 4); bx(k, HZ3, (.62, .26, .55), (.8, .05, .3)); [bx(k, HZ2, (.62 + x, 0, .55), (.05, .26, .26)) for x in (-.35, .35)]; [kaese(k, (.4 + i * .22, .31, .55), .09, 1 + i % 2) for i in range(3)]; lt27(k, (.72, 0, .95), PI, T); enzian(k, (-.75, 0, 1.15), 4)
def fhome_27_2_c(k):                                                    # Doppelhaus der Gasse: zwei schmale hohe Giebel, einer aus Sandstein, Durchgang und Hof mit Brunnen
    bod(k, 2.95, 2.95, GASSE); pfl(k, (0, 0, .95), 2.4, .8, STEIN, FELD, .38); stadthaus(k, (-.73, 0, -.45), 1.1, 2.3, 1.45, .8, 0, SAND, 3, False, erk=(0, .9), tx=.0, nf=2, cols=9, rows=8, fries=0x3f5f92, ecken=False); stadthaus(k, (.46, 0, -.55), 1.15, 1.75, 1.25, .8, 0, 0xcfa28e, 2, False, F=(0x4e7d58, 0xe6c765, 0x9a4632), tx=-.25, nf=2, cols=6, rows=8, ecken=False); chim27(k, (-.5, 2.6, -.9), .55, .18); behang27(k, (.46, 1.02, .1), .2, .45); trog(k, (.75, 0, .75), 0, .8); lt27(k, (-.35, 0, .95), .6, 0x3f6f5a); flagge27(k, (1.25, 0, .25), 1.5, .4, .38); [lat(k, [(.1, 0), (.13, .2)], TERRA, 7, (x, 0, .42), cap=GRUEN) or k.blob(GRUEN, (x, .3, .42), (.13, .16, .13), 1, .15) for x in (-1.2, -.05)]
# ====================================================================== Volksbau
def uniq_27(k):                                                         # Rathaus am Fluss: Treppengiebel, gedeckte Holzbrücke mit Bildtafeln, achteckiger Wasserturm im Bach
    bod(k, 4.45, 4.45, mix(WIESE, GASSE, .5)); wasser(k, (1.05, 0, 0), 1.45, 3.75, 0x4a9bb8, 0x86cbe0); [k.rock(mix(BRU, BRU2, k.R()), (1.05 + e * .76, .05, z), (.13, .1, .17), 6) for e in (1, -1) for z in (-1.8, -1.3, -.8, 0, 1.4, 1.8)]
    pfl(k, (-.95, 0, .95), 2.0, 1.5, STEIN, FELD, .4); stadthaus(k, (-1.05, 0, -1.05), 1.8, 1.75, 1.75, 1.0, 0, 0xf0dcb4, 2, True, erk=(0, .95), nf=2, n=6, cols=12, rows=8)
    with k.at((1.05, 0, .72)):                                          # Brücke
        [bx(k, BRU2, (x, 0, 0), (.16, .34, .62)) for x in (-.36, .36)]; bx(k, HZ, (0, .3, 0), (2.15, .08, .66)); [bx(k, HZ2, (x, .38, z), (.07, .6, .07)) for x in (-1.0, -.5, 0, .5, 1.0) for z in (-.28, .28)]; [bx(k, HZ3, (0, .4, z), (2.06, .2, .04)) for z in (-.29, .29)]; [bx(k, HZ2, (0, .92, z), (2.1, .06, .08)) for z in (-.28, .28)]
        rf(k, ZGB, (0, .97, 0), 2.1, .66, .34, .12, 0, 3, .24, RAND, HZ2, .06); [k.add([(x - .2, .93, .33), (x + .2, .93, .33), (x, .72, .33)], [(2, 1, 0)], c, mt(c), jit=0) for x, c in ((-.75, T), (-.25, OCK), (.25, T), (.75, OCK))]; [bx(k, STEIN, (e * 1.13, 0, 0), (.16, .24, .6)) for e in (1, -1)]
    with k.at((1.05, 0, -.45)):                                         # Wasserturm
        lat(k, [(.5, 0), (.44, .3), (.42, 1.75), (.5, 1.85), (.5, 2.1)], [BRU2, BRU, PUTZ2, BRU], 8, ph=PI / 8); lat(k, [(.435, 1.1), (.433, 1.18)], T, 8, ph=PI / 8, cap=False); spitzhelm(k, (0, 2.1, 0), 1.0, 1.05, ZGB, .1, 4, lambda i, j: j == 1, True, 8)
        for i in range(8):
            with k.at((0, 0, 0), i * TAU / 8): i % 2 == 0 and qd(k, HZD, (0, .75, .4), (.07, .22)); qd(k, HZD, (0, 1.9, .468), (.14, .12))
    bannerbrunnen(k, (-1.55, 0, .75), .75); [flagge27(k, (x, 0, z), 1.75, .44, .42, r) for x, z, r in ((-2.0, .05, .01), (-2.0, 1.5, .01))]; lt27(k, (-.5, 0, 1.25), -.5, T); lt27(k, (-.3, 0, 1.0), 2.4, KARM); tanne(k, (2.02, 0, -1.55), 1.0); enzian(k, (2.0, 0, 1.5), 4); k.mark('spots', (0, 0, 2.1), PI)
# ====================================================================== Höfe
def puppe27(k, p, ry=0): x, y, z = p; k.rod(HZ, p, (x, y + .5, z), .035, 5); k.ball(STRAW, (x, y + .36, z), (.1, .13, .08), 0); k.ball(STRAW2, (x, y + .57, z), .065, 0); k.rod(HZ, (x - .2, y + .42, z), (x + .2, y + .42, z), .022, 4); k.cyl(STEEL, (x, y + .61, z), .09, .03, 7, .6)
def n27_barracks_0(k):                                                  # Sammelplatz: Chalet, Piken im Gestell, Strohpuppen, Trommel
    bod(k, 4.45, 4.45, WIESE); chalet(k, (0, 0, -1.2), 2.2, 1.2, 1.4, .62, 0, .38, nf=3, tx=-.55, band=RAND); piken(k, (-1.6, 0, .35), PI / 2 - .3, 7, 1.1, 1.65); piken(k, (1.65, 0, .3), -PI / 2 + .3, 6, 1.0, 1.65); [puppe27(k, (x, 0, z)) for x, z in ((-1.05, 1.65), (1.05, 1.65))]; lat(k, [(.16, 0), (.17, .03), (.17, .23), (.16, .26)], [HZ3, T, HZ3], 9, (.6, 0, .35), cap=KREIDE); [flagge27(k, (x, 0, -.2), 1.9, .5, .46, r) for x, r in ((-2.0, .01), (2.0, PI))]
    tanne(k, (-1.85, 0, -1.7), 1.3); tanne(k, (1.8, 0, -1.75), 1.1); k.mark('spots', (0, 0, 1.4), PI)
def n27_barracks_1(k):                                                  # Zeughaus: Bruchstein, Treppengiebel, großes Tor, Kanone, Pikenwände
    bod(k, 4.45, 4.45, GASSE); pfl(k, (0, 0, .75), 3.6, 1.9, STEIN, FELD, .44); stadthaus(k, (-.6, 0, -1.05), 2.3, 1.6, 1.75, 1.05, 0, SAND, 2, False, tx=0, nf=3, n=6, cols=12, rows=8); stadthaus(k, (1.1, 0, -1.15), 1.05, 1.15, 1.35, .7, 0, 0xe7b9a0, 1, False, tx=0, nf=1, cols=6, rows=6, ecken=False)
    [behang27(k, (-.6 + x, 1.5, -.17), .24, .5) for x in (-.98, .98)]; piken(k, (-1.75, 0, .55), PI / 2 - .2, 7, 1.0, 1.7); kanone22(k, (1.4, 0, .75), -.4, 1.05); [k.ball(IRON, (1.85 + (i % 2) * .12, .06 + (i // 2) * .1, 1.1), .06, 0) for i in range(3)]; puppe27(k, (-1.3, 0, 1.7)); [flagge27(k, (x, 0, 1.45), 1.9, .5, .46, r) for x, r in ((-2.0, .01), (2.0, PI))]; lt27(k, (.75, 0, .4), 0, T); k.mark('spots', (0, 0, 1.4), PI)
def scheibe27(k, p, ry=0, s=1.):
    with k.at(p, ry, s): [bx(k, HZ, (x, 0, -.05), (.06, 1.0, .06)) for x in (-.33, .33)]; bx(k, HZ3, (0, .25, -.02), (.7, .7, .05)); [disc(k, c, (0, .6, .035 + i * .008), r, 11) for i, (c, r) in enumerate(((KREIDE, .3), (T, .22), (KREIDE, .13), (HZD, .06)))]; k.box(HZ2, (0, 1.0, .02), (.86, .04, .3), (.25, 0, 0), b=0)
def apfel27(k, p):
    """Pfosten mit Hut und Apfel, darin ein Bolzen"""
    x, y, z = p; k.rod(HZ, p, (x, y + .62, z), .045, 6); k.ball(0xc8302c, (x, y + .69, z), .06, 0); k.rod(HZ3, (x - .02, y + .7, z), (x + .04, y + .73, z + .26), .01, 3)
def n27_range_0(k):                                                     # Schießplatz: offener Stand, Scheiben, Apfel auf dem Pfosten
    bod(k, 4.45, 4.45, WIESE); scheune(k, (-1.0, 0, -1.25), 1.9, .95, 1.1, SCHW); fen(k, (-1.0, .4, -1.75), .2, .24, 0, HZ3); [scheibe27(k, (x, 0, -1.35), 0, 1.05) for x in (.75, 1.65)]; apfel27(k, (1.2, 0, -.6)); apfel27(k, (1.9, 0, .1)); zaun27(k, (.15, .55), (2.0, .55)); stand_(k, (-1.0, 0, -1.2), 0, 1.1, 'bow', 4, HZ); hayb(k, (-1.95, 0, .1), .3); hayb(k, (-1.75, 0, .45), -.2); lt27(k, (.8, 0, 1.1), PI, T); trog(k, (-1.5, 0, 1.45), .1, .95); [flagge27(k, (x, 0, z), 1.8, .48, .44, r) for x, z, r in ((-2.05, -.5, .01), (2.05, .9, PI))]; k.mark('spots', (0, 0, 1.95), PI)
def n27_range_1(k):                                                     # Schützenhaus: Steinbau mit Schießlaube im Obergeschoss, Scheibenstand
    bod(k, 4.45, 4.45, GASSE); pfl(k, (-.6, 0, .4), 2.6, 1.3, STEIN, FELD, .42)
    with k.at((-.85, 0, -1.1)):
        bx(k, BRU2, (0, 0, 0), (2.4, .12, 1.65)); bx(k, PUTZ, (0, .12, 0), (2.3, .82, 1.55)); arkade(k, (.35, .08, .777), 1.45, .78, 3, 0, PUTZ, 0x4a3b30, .04); tor27(k, (-.8, .02, .777), .34, .48); balken(k, (0, .94, 0), 2.25, .72, 1.5); laube(k, (0, .94, .77), 2.3, .26, .2); [fen(k, (x, 1.24, .79), .18, .26, 0, HZ3) for x in (-.75, 0, .75)]; gab(k, (0, 1.66, 0), 1.6, 2.35, .74, HZ2, PI / 2); dach27(k, 2.25, 1.5, 1.66, .76, ZGB, .26, .34, 5, BAND, .28, 0); zeichen27(k, (0, 1.95, .81), .14)
    [scheibe27(k, (x, 0, -1.5), 0, 1.) for x in (1.05, 1.8)]; apfel27(k, (1.42, 0, -.7)); bruch(k, (1.12, 0, -1.85), .95, 1.2, .2, 0, BRU, 16); stand_(k, (1.55, 0, .6), -.3, .9, 'bow', 4, HZ); [flagge27(k, (x, 0, z), 1.9, .5, .46, r) for x, z, r in ((-2.05, .45, .01), (2.05, 0, PI))]; lt27(k, (-.6, 0, .75), .4, T); bannerbrunnen(k, (-1.45, 0, 1.4), .75); k.mark('spots', (0, 0, 1.75), PI)
def n27_stable_0(k):                                                    # Stall: Blockbau mit Boxen, Weide, Kuh und Pferd, Heu
    bod(k, 4.45, 4.45, WIESE)
    with k.at((-.2, 0, -1.2)): bx(k, BRU, (0, 0, 0), (3.1, .16, 1.35)); balken(k, (0, .16, 0), 3.0, .84, 1.25); boxen(k, (0, .1, .67), 4, 2.9, .72, (0x8a5a34, None, 0x5a3c26, 0xd8cbb4), HZ3, HZ2, HZD); gab(k, (0, 1.0, 0), 3.05, 1.3, .55, HZ2); rf(k, SCHW, (0, 1.0, 0), 3.0, 1.25, .56, .32, 0, 4, .34, RAND, HZ2, .18); [k.rock(BRU, (x, 1.34, .42), (.09, .06, .08), 5) for x in (-1.2, -.5, .3, 1.1)]
    zaun27(k, (-2.0, .4), (-1.95, 1.7)); zaun27(k, (-1.95, 1.7), (-.7, 1.9)); kuh(k, (-1.3, 0, 1.0), .7, 1.05); nag(k, (1.35, 0, .75), -.9, 0x7a4e30, 1.05); trog(k, (1.6, 0, 1.55), .2, .95); hayb(k, (1.85, 0, -.2), .2); hayb(k, (1.75, 0, -.55), -.1); [flagge27(k, (x, 0, 0), 1.8, .48, .44, r) for x, r in ((2.05, PI),)]; k.mark('spots', (0, 0, 2.0), PI)
def n27_stable_1(k):                                                    # Marstall: Steinbau, Boxenreihe, Treppengiebel am Kopfende, Heulaube
    bod(k, 4.45, 4.45, GASSE); pfl(k, (-.2, 0, .2), 3.3, 1.1, STEIN, FELD, .44); stadthaus(k, (1.05, 0, -1.05), 1.2, 1.55, 1.7, .85, 0, 0xe9cf9a, 2, False, tx=0, nf=2, cols=9, rows=8, ecken=False)
    with k.at((-.85, 0, -1.2)): bx(k, BRU2, (0, 0, 0), (2.6, .12, 1.4)); bx(k, PUTZ, (0, .12, 0), (2.5, .98, 1.3)); boxen(k, (0, .06, .655), 4, 2.4, .74, (0x5a3c26, 0xd8cbb4, None, 0x8a5a34), HZ3, HZ2, HZD); gab(k, (0, 1.1, 0), 2.51, 1.3, .7, PUTZ); rf(k, ZGB, (0, 1.1, 0), 2.45, 1.3, .72, .22, 0, 5, .28, BAND, HZ2, .06)
    nag(k, (.9, 0, .8), -1., 0x3a2a20, 1.05); lt27(k, (.5, 0, .65), 1.2, T); trog(k, (-1.4, 0, .85), 0, 1.05); [hayb(k, (-1.85, y, z), .1) for y, z in ((0, 1.5), (0, 1.8), (.24, 1.65))]; [flagge27(k, (x, 0, z), 1.9, .5, .46, r) for x, z, r in ((-2.05, .15, .01), (2.05, .5, PI))]; k.mark('spots', (0, 0, 2.05), PI)
def stand27(k, p, ry=0, art='kaese', w=1.1):
    """Marktstand mit Streifendach"""
    with k.at(p, ry):
        [k.rod(HZ, (x * w / 2, 0, z), (x * w / 2, .95 if z < 0 else .74, z), .03, 5) for x in (1, -1) for z in (-.3, .3)]; awn(k, (0, .97, -.34), w + .16, .72, .24, 6); bx(k, HZ3, (0, .3, .05), (w - .06, .05, .46)); bx(k, HZ2, (0, 0, .05), (w - .16, .3, .36))
        for i in range(4):
            x = -w / 2 + w * (i + .5) / 4
            if art == 'kaese': kaese(k, (x, .35, .05), .1, 1 + i % 3)
            elif art == 'tuch': bx(k, (T, KARM, OCK, T)[i], (x, .35, .05), (.17, .1 + .06 * (i % 2), .3))
            else: [k.ball((0xc8302c, 0x8fb04a, OCK, 0xc8302c)[i], (x + q * .05, .39, .05 + r * .07), .05, 0) for q in (1, -1) for r in (1, -1)]
def n27_market_0(k):                                                    # Dorfmarkt: Käse-, Obst- und Tuchstand, Vieh, Brunnentrog
    bod(k, 4.45, 4.45, WIESE); pfl(k, (0, 0, .1), 2.4, 2.0, FELD, FELD2, .42); stadel(k, (1.25, 0, -1.35), 1.1, 1.2, 1.1, .42, 0, .34); stand27(k, (-1.3, 0, -1.2), .15, 'kaese'); stand27(k, (-1.55, 0, .45), PI / 2 - .2, 'obst'); stand27(k, (1.55, 0, .6), -PI / 2 + .2, 'tuch'); [kuh(k, (x, 0, z), r, .95, c, f) for x, z, r, c, f in ((-.85, 1.75, 1.8, 0x8a6248, None), (1.2, 1.7, -1.3, 0xe9dfcf, 0x4a3426))]; trog(k, (0, 0, -1.75), 0, .95); lt27(k, (-.9, 0, -.4), PI, T); lt27(k, (.6, 0, .6), 1.5, KARM); [flagge27(k, (x, 0, z), 1.8, .48, .44, r) for x, z, r in ((-2.0, -.45, .01), (2.05, -.4, PI))]; k.mark('spots', (0, 0, 1.75), PI)
def n27_market_1(k):                                                    # Kaufhaus mit umlaufenden Lauben, Stände, Bannerträgerbrunnen, Waage
    bod(k, 4.45, 4.45, GASSE); pfl(k, (0, 0, .75), 3.7, 2.0, STEIN, FELD, .44)
    with k.at((-.08, 0, -1.15)):
        bx(k, BRU2, (0, 0, 0), (3.4, .12, 1.6)); bx(k, 0xf0dcb4, (0, .12, 0), (3.3, 1.45, 1.5)); arkade(k, (0, .1, .752), 3.2, .78, 5, 0, 0xf0dcb4, 0x4a3b30, .04); bemalt(k, (0, .88, .753), 3.1, .1, 0, 0, KARM); [fen(k, (x, 1.1, .752), .18, .3, 0, SAND, True, True) for x in (-1.2, -.6, .6, 1.2)]; erker(k, (0, 1.06, .75), .46, .56, .2); [fen(k, (e * 1.652, 1.1, 0), .17, .28, e * PI / 2, SAND) for e in (1, -1)]
        rauten(k, (0, 1.57, 0), 3.1, 1.5, .9, .12, 0, 0, 24, 8); [(k.at((e * 1.6, 1.57, 0), PI / 2).__enter__(), treppen(k, (0, 0, 0), 1.52, .98, 5, .12, 0xf0dcb4), k.st.pop()) for e in (1, -1)]
    stand27(k, (-1.5, 0, .7), .35, 'kaese'); stand27(k, (1.5, 0, .7), -.35, 'tuch'); bannerbrunnen(k, (-1.35, 0, 1.65), .62); lt27(k, (.6, 0, .55), .5, T); lt27(k, (1.0, 0, 1.6), 2.4, 0x3f6f5a); [kaese(k, (1.6 + x, 0, 1.6), .13, n) for x, n in ((0, 3), (.26, 2))]; [flagge27(k, (x, 0, -.1), 2.0, .48, .46, r) for x, r in ((-2.05, .01), (2.05, PI))]; k.mark('spots', (0, 0, 1.75), PI)
def grab27(k, p): x, y, z = p; bx(k, HZ, p, (.05, .34, .05)); bx(k, HZ, (x, y + .2, z), (.2, .05, .05)); k.box(SCHW[0], (x - .07, y + .32, z), (.17, .025, .12), (0, 0, .6), b=0); k.box(SCHW[0], (x + .07, y + .32, z), (.17, .025, .12), (0, 0, -.6), b=0)
def n27_temple_0(k):                                                    # Bergkapelle: weiß gekalkt, Schindeldach, Dachreiter mit Glocke, Bergfriedhof
    bod(k, 4.45, 4.45, WIESE)
    with k.at((0, 0, -.75)):
        bruch(k, (0, 0, 0), 1.75, .16, 2.3, 0, BRU2, 10); bx(k, PUTZ, (0, .16, 0), (1.6, 1.1, 2.1)); gab(k, (0, 1.26, 0), 2.1, 1.6, 1.0, PUTZ, PI / 2); rf(k, SCHW, (0, 1.26, 0), 2.1, 1.6, 1.02, .2, PI / 2, 5, .3, RAND, HZ2, .16); tor27(k, (0, .04, 1.052), .42, .55); bemalt(k, (0, 1.0, 1.053), 1.3, .1, 0, 0, 0x3f5f92); rng(k, SAND, (0, 1.5, 1.05), .19, .03, 10); disc(k, GLOW, (0, 1.5, 1.085), .15, 10, 'g'); [(fen(k, (s * .802, .5, z), .15, .42, s * PI / 2, SAND, False)) for s in (1, -1) for z in (-.6, .1, .7)]; [behang27(k, (x, 1.0, 1.06), .2, .55) for x in (-.55, .55)]
        with k.at((0, 2.12, .55)): bx(k, HZ, (0, 0, 0), (.4, .5, .4)); qd(k, HZD, (0, .2, .204), (.18, .24)); lat(k, [(.06, .24), (.04, .33)], GOLD, 6, (0, 0, .2)); spitzhelm(k, (0, .5, 0), .4, .85, SCHW, .08, 3, None, False); kreuz(k, (0, 1.4, 0), .9)
    [grab27(k, (x, 0, z)) for x, z in ((-1.5, .1), (-1.8, .45), (-1.45, .7), (-1.75, -.4))]; zaun27(k, (-2.0, 1.1), (-.8, 1.35)); trog(k, (1.55, 0, .9), -.2, .9); tanne(k, (1.75, 0, -1.6), 1.5); tanne(k, (1.55, 0, -.6), 1.0); tanne(k, (-1.75, 0, -1.6), 1.2); enzian(k, (1.3, 0, 1.7), 6); flagge27(k, (2.0, 0, .2), 1.7, .44, .42, PI); k.mark('spots', (.2, 0, 1.85), PI)
def n27_temple_1(k):                                                    # Pfarrkirche: Langhaus mit Rautendach, Turm mit Satteldach (Käsbissen) und Uhr, Chor
    bod(k, 4.45, 4.45, mix(WIESE, GASSE, .5)); pfl(k, (0, 0, 1.4), 1.6, 1.2, STEIN, FELD, .4)
    with k.at((.35, 0, -.6)):
        bx(k, BRU2, (0, 0, 0), (1.95, .16, 2.75)); bx(k, PUTZ, (0, .16, 0), (1.8, 1.45, 2.6)); gab(k, (0, 1.6, 0), 2.6, 1.8, 1.15, PUTZ, PI / 2); rauten(k, (0, 1.6, 0), 2.75, 1.8, 1.18, .14, 0, PI / 2, 18, 8, gleich=True); [bx(k, SAND, (s * .95, 0, z), (.18, 1.2, .16)) for s in (1, -1) for z in (-1.2, -.4, .4, 1.2)]; [fen(k, (s * .902, .55, z), .17, .7, s * PI / 2, SAND, False) for s in (1, -1) for z in (-.8, 0, .8)]
        tor27(k, (0, .04, 1.302), .46, .6, 0, SAND, HZ3); rng(k, SAND, (0, 1.55, 1.3), .3, .04, 14); disc(k, GLOW, (0, 1.55, 1.345), .24, 14, 'g'); [k.beam(SAND, (math.cos(a) * -.24, 1.55 + math.sin(a) * -.24, 1.35), (math.cos(a) * .24, 1.55 + math.sin(a) * .24, 1.35), .025, .015, 0) for a in (0, PI / 3, 2 * PI / 3)]; zeichen27(k, (0, 2.2, 1.302), .14); [behang27(k, (x, 1.35, 1.31), .22, .6) for x in (-.6, .6)]
    with k.at((-1.15, 0, .0)):
        bruch(k, (0, 0, 0), 1.0, .5, 1.0, 0, BRU2, 14); bx(k, PUTZ, (0, .5, 0), (.92, 2.35, .92)); [bx(k, SAND, (x * .46, .5 + i * .33, z * .46), (.1 if i % 2 else .16, .2, .16 if i % 2 else .1)) for x in (1, -1) for z in (1, -1) for i in range(7)]; [uhr27(k, (math.sin(a) * .462, 2.1, math.cos(a) * .462), .27, a) for a in (0, -PI / 2, PI / 2)]; [(qd(k, HZD, (x, 2.45, .463), (.16, .3)), disc_half(k, HZD, (x, 2.75, .463), .08, 6)) for x in (-.18, .18)]; fen(k, (0, 1.2, .462), .12, .3, 0, SAND, False)
        bx(k, SAND, (0, 2.85, 0), (1.02, .06, 1.02)); gab(k, (0, 2.9, 0), .92, .92, .85, PUTZ); rf(k, ZGB, (0, 2.9, 0), .92, .92, .88, .1, 0, 5, .22, BAND, None, .04); [kreuz(k, (x, 3.85, 0), .8) for x in (-.42, .42)]
    [grab27(k, (x, 0, z)) for x, z in ((1.75, .4), (1.65, .85))]; tanne(k, (-1.75, 0, -1.55), 1.35); flagge27(k, (2.0, 0, 1.2), 1.8, .46, .44, PI); beet(k, (-1.5, 0, 1.35), .8, .45, 4, 0, (GEIST, 0xf2b705, 0xd86bb0, 0x7fae4a), SAND); k.mark('spots', (0, 0, 2.1), PI)
def n27_siege_0(k):                                                     # Geschützgießerei: Schmelzofen, offene Halle, Bronzekanone, Blide
    bod(k, 4.45, 4.45, GASSE); scheune(k, (-.8, 0, -1.3), 2.3, 1.05, 1.15, SCHW)
    with k.at((1.1, 0, -1.25)): bruch(k, (0, 0, 0), 1.0, .95, 1.0, 0, 0x9c6a54, 24); lat(k, [(.42, .95), (.2, 1.5), (.18, 2.2), (.23, 2.25), (.23, 2.35)], 0x9c6a54, 8, ph=PI / 8, cap=HZD); qd(k, 0x2b1f16, (0, .12, .505), (.4, .4)); qd(k, 0xff9a3c, (0, .14, .51), (.28, .26), 'g'); k.mark('smoke', (0, 2.45, 0)); k.mark('fire', (0, .2, .5))
    k.rod(BRONZE, (-1.5, .32, -1.2), (-.4, .32, -1.2), .12, 9, .75); [bx(k, HZ2, (x, 0, -1.2), (.14, .22, .4)) for x in (-1.3, -.6)]; kanone22(k, (.95, 0, .3), -.35, 1.25); onager(k, (-1.15, 0, .75), .25, .95); [k.ball(IRON, (1.7 + (i % 3) * .13 - (.13 if i > 2 else 0), .07 + (i // 3) * .1, 1.1), .065, 0) for i in range(5)]; brt(k, (1.55, 0, 1.6), 3, .4, .9, .1); lt27(k, (.35, 0, -.35), .6, T); [flagge27(k, (x, 0, -.25), 1.9, .5, .46, r) for x, r in ((-2.05, .01), (2.05, PI))]; k.mark('spots', (.1, 0, 1.5), PI)
# ====================================================================== kleine Bauten
def n27_tower_0(k):                                                     # Hochwacht: Blockturm auf Steinsockel, Schindeldach, Feuerkorb als Signal
    bod(k, 2.85, 2.85, WIESE); bruch(k, (0, 0, -.1), 1.25, .75, 1.25, 0, BRU, 22); [k.beam(HZ, (x * .52, .75, z * .52 - .1), (x * .46, 1.75, z * .46 - .1), .09, .09, 0) for x in (1, -1) for z in (1, -1)]; [k.beam(HZ3, (x * .5, .8, .42), (-x * .46, 1.7, .38), .05, .05, 0) for x in (1, -1)]; [k.beam(HZ3, (e * .52, .8, .4), (e * .48, 1.7, -.55), .05, .05, 0) for e in (1, -1)]
    bx(k, HZ2, (0, 1.72, -.1), (1.45, .08, 1.45)); [[pl(k, T if i % 3 == 1 else mix(HZ3, HZ, k.R()), (math.sin(a) * .7 + math.cos(a) * u, 1.78, -.1 + math.cos(a) * .7 - math.sin(a) * u), (.16, .3, .03), a) for i, u in enumerate((-.6, -.4, -.2, 0, .2, .4, .6))] for a in (0, PI / 2, PI, -PI / 2)]; [bx(k, HZ, (x * .62, 1.8, z * .62 - .1), (.08, .85, .08)) for x in (1, -1) for z in (1, -1)]
    ladder(k, (.45, 0, .95), (.3, 1.78, .66)); tor27(k, (-.25, .02, .53), .28, .45, 0, SAND, HZ3, False)
    with k.at((0, 0, -.1)): dach27(k, 1.35, 1.35, 2.62, .4, SCHW, .2, .2, 3, RAND, .3, 2)
    k.rod(IRON, (-1.0, 0, .75), (-1.0, .8, .75), .03, 5); lat(k, [(.06, .78), (.15, .98)], IRON, 7, (-1.0, 0, .75), cap=EMBER); k.mark('fire', (-1.0, 1.0, .75)); flagge27(k, (1.15, 0, .55), 1.7, .42, .4, PI); tanne(k, (1.1, 0, -1.05), .9); k.mark('spots', (0, 0, 1.25), PI)
def n27_tower_1(k):                                                     # Museggturm: hoher Bruchsteinturm mit Erkerkranz, Uhr und steilem Helm
    bod(k, 2.85, 2.85, mix(WIESE, GASSE, .5))
    with k.at((0, 0, -.1)):
        bruch(k, (0, 0, 0), 1.5, .4, 1.5, 0, BRU2, 14); bruch(k, (0, .4, 0), 1.36, 1.75, 1.36, 0, BRU, 34, .45); bx(k, SAND2, (0, 2.1, 0), (1.5, .08, 1.5)); [bx(k, SAND2, (x * .72, 1.96, z * .72), (.1, .16, .1)) for x in (-.8, 0, .8) for z in (1, -1)]; bruch(k, (0, 2.16, 0), 1.52, .45, 1.52, 0, BRU, 12, .45)
        for a in range(4):
            with k.at((0, 0, 0), a * PI / 2): [qd(k, HZD, (x, 2.28, .782), (.16, .2)) for x in (-.45, 0, .45)]; qd(k, HZD, (0, .85, .7), (.07, .26)); a != 2 and uhr27(k, (0, 1.6, .682), .28)
        spitzhelm(k, (0, 2.6, 0), 1.52, 1.35, ZGB, .1, 5, lambda i, j: j in (1, 3)); tor27(k, (0, .02, .755), .4, .55)
    [behang27(k, (x, 1.25, .6), .22, .55) for x in (-.45, .45)]; [flagge27(k, (x, 0, .85), 1.5, .4, .38, r) for x, r in ((-1.2, .01), (1.2, PI))]; k.mark('spots', (0, 0, 1.25), PI)
def n27_arms_0(k):                                                      # Harnischmacher: Esse, Amboss, Halbarten, Brustpanzer
    bod(k, 2.85, 2.85, GASSE); bruch(k, (-.35, 0, -.75), 1.5, 1.2, .9, 0, BRU, 20, .4); gab(k, (-.35, 1.2, -.75), 1.5, .9, .5, HZ2); rf(k, SCHW, (-.35, 1.2, -.75), 1.5, .9, .52, .22, 0, 4, .3, RAND, HZ2, .12); tor27(k, (-.7, .02, -.298), .32, .5, 0, SAND); fen(k, (0, .4, -.298), .2, .24, 0, SAND, True, True)
    with k.at((.95, 0, -.5)): bruch(k, (0, 0, 0), .6, .5, .6, 0, 0x9c6a54, 10); bx(k, 0x9c6a54, (0, .5, -.1), (.4, 1.55, .36)); qd(k, 0xff9a3c, (0, .32, .302), (.26, .14), 'g'); k.mark('smoke', (0, 2.15, -.1)); k.mark('fire', (0, .5, .15))
    anvil(k, (.55, 0, .15)); piken(k, (-1.05, 0, .55), .5, 5, .6, 1.2); lt27(k, (.85, 0, .4), -1.9, T); [(k.rod(HZ, (x, 0, .75), (x, .35, .75), .03, 5), lat(k, [(.09, .3), (.12, .45), (.07, .56)], STEEL, 7, (x, 0, .75)), k.cone(STEEL, (x, .58, .75), .09, .1, 7)) for x in (.9, 1.2)]; flagge27(k, (-1.22, 0, -.1), 1.5, .4, .38, .01); k.mark('spots', (-.2, 0, 1.2), PI)
def n27_know_0(k):                                                      # Hohe Schule und Druckerei: Erkerhaus, Himmelskugel, Bücherbank
    bod(k, 2.85, 2.85, GASSE); pfl(k, (0, 0, .85), 2.2, .7, STEIN, FELD, .36); stadthaus(k, (-.15, 0, -.45), 1.65, 1.7, 1.45, .95, 0, 0xe6d6b0, 2, False, erk=(.0, .9), tx=-.42, nf=2, n=6, cols=9, rows=8, ecken=False); uhr27(k, (.45, .62, .277), .13, 0, True); lat(k, [(.12, 0), (.06, .1), (.05, .4)], SAND, 7, (.95, 0, .6)); k.ball(0x27406b, (.95, .56, .6), .15, 1); k.tube(GOLD, [(.95 + math.cos(a) * .2, .56 + math.sin(a) * .1, .6 + math.sin(a) * .17) for a in [i / 9 * TAU for i in range(10)]], .014, 3); bx(k, HZ3, (-.95, .26, .65), (.5, .04, .3)); [bx(k, HZ2, (-.95 + x, 0, .65), (.05, .26, .26)) for x in (-.18, .18)]; [book(k, (-1.05 + i * .2, .3, .65), .8, .2 * i, .1, c) for i, c in enumerate((KARM, 0x3f5f92))]; lt27(k, (.4, 0, .75), 1.2, T); flagge27(k, (1.2, 0, 0), 1.6, .42, .4, PI); tanne(k, (-1.22, 0, -1.15), .7); k.mark('spots', (-.25, 0, 1.25), PI)
def wehrgang(k, a, b, h=1.1, d=.42, dach=True):
    """Ringmauer aus verputztem Bruchstein mit überdachtem hölzernem Wehrgang, von a nach b (x, z)"""
    L = math.dist(a, b); r = math.atan2(-(b[1] - a[1]), b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), r):
        bruch(k, (0, 0, 0), L, h, d, 0, BRU, int(L * 10), .5); n = max(2, round(L / .55)); bx(k, HZ2, (0, h, 0), (L, .06, d + .14)); [pl(k, HZ if i % 2 else HZ3, (-L / 2 + L * (i + .5) / (n * 2), h + .06, e * (d / 2 + .02)), (L / n / 2 * .92, .18, .03), 0 if e > 0 else PI) for i in range(n * 2) for e in (1, -1)]; [bx(k, HZ2, (-L / 2 + .04 + (L - .08) * i / n, h + .06, e * d / 2), (.05, .4, .05)) for i in range(n + 1) for e in (1, -1)]; dach and rf(k, ZGB, (0, h + .46, 0), L - .04, d + .08, .22, .08, 0, 2, .28, None, None, .0)
def n27_castle_0(k):                                                    # Schloss: Bergfried mit hölzernem Obergaden, Palas mit Treppengiebel, Wehrgang, Rundtürme mit Spitzhelm
    bod(k, 6.0, 6.0, mix(WIESE, GASSE, .4)); pfl(k, (0, 0, .4), 2.6, 2.6, STEIN, FELD, .5); [k.rock(BRU2, (x, .02, z), (.4, .3, .34), 9) for x, z in ((-2.65, -1.0), (2.65, -.8), (-1.2, -2.6), (1.3, -2.6), (2.62, .9))]
    wehrgang(k, (-2.15, 2.2), (-.75, 2.2)); wehrgang(k, (.75, 2.2), (2.15, 2.2)); wehrgang(k, (-2.35, -2.0), (-2.35, 1.95)); wehrgang(k, (2.35, 1.95), (2.35, -2.0)); wehrgang(k, (2.1, -2.22), (-2.1, -2.22))
    for x, z in ((-2.3, 2.15), (2.3, 2.15), (-2.1, -2.1), (2.1, -2.1)):
        with k.at((x, 0, z)): lat(k, [(.58, 0), (.5, .25), (.48, 1.85), (.56, 1.95), (.56, 2.2)], [BRU2, mix(BRU, PUTZ, .5), SAND, mix(BRU, PUTZ, .5)], 10); spitzhelm(k, (0, 2.2, 0), 1.1, 1.15, ZGB, .1, 4, lambda i, j: j == 1, z > 0, 10); [k.at((0, 0, 0), a).__enter__() and None or (qd(k, HZD, (0, 1.1, .49), (.07, .26)), qd(k, HZD, (0, 2.02, .57), (.13, .12)), k.st.pop()) for a in (0, PI / 2, PI, -PI / 2)]
    with k.at((0, 0, 2.2)): [bruch(k, (e * .62, 0, 0), .36, 1.25, .7, 0, BRU, 8, .5) for e in (1, -1)]; bruch(k, (0, 1.2, 0), 1.6, .75, .7, 0, BRU, 10, .5); [arch22(k, (0, 1.06, e * .36), .44, SAND) for e in (1, -1)]; zeichen27(k, (0, 1.62, .352), .19); qd(k, HZD, (0, .02, -.1), (.9, 1.2)); [k.rod(IRON, (x, .02, .22), (x, 1.2, .22), .018, 4) for x in (-.3, -.1, .1, .3)]; rf(k, ZGB, (0, 1.95, 0), 1.6, .72, .45, .12, 0, 3, .26, RAND, HZ2, .08)
    with k.at((-1.05, 0, -1.05)):                                       # Bergfried
        bruch(k, (0, 0, 0), 1.4, 3.05, 1.4, 0, BRU, 50, .25); [bx(k, SAND, (x * .7, i * .34, z * .7), (.12 if i % 2 else .22, .22, .22 if i % 2 else .12)) for x in (1, -1) for z in (1, -1) for i in range(9)]; [k.beam(HZ2, (math.sin(a) * .7 + math.cos(a) * u, 2.75, math.cos(a) * .7 - math.sin(a) * u), (math.sin(a) * .88 + math.cos(a) * u, 3.05, math.cos(a) * .88 - math.sin(a) * u), .07, .07, 0) for a in (0, PI / 2, PI, -PI / 2) for u in (-.5, 0, .5)]
        balken(k, (0, 3.05, 0), 1.72, .62, 1.72); [fen(k, (math.sin(a) * .905 + math.cos(a) * u, 3.25, math.cos(a) * .905 - math.sin(a) * u), .14, .22, a, HZ3) for a in (0, PI / 2, -PI / 2, PI) for u in (-.42, .42)]; spitzhelm(k, (0, 3.67, 0), 1.75, 1.2, ZGB, .2, 5, lambda i, j: j in (1, 3)); behang27(k, (0, 2.3, .72), .5, 1.1); [qd(k, HZD, (0, y, .71), (.08, .26)) for y in (.65,)]
    stadthaus(k, (.95, 0, -1.05), 1.75, 2.0, 1.75, 1.0, 0, 0xf0dcb4, 3, False, erk=(0, .8), tx=-.4, nf=2, n=6, cols=12, rows=8)
    bannerbrunnen(k, (-1.15, 0, .7), .8); kanone22(k, (1.35, 0, .75), .0, 1.05); piken(k, (1.75, 0, 1.55), -.2, 5, .7, 1.5); lt27(k, (.45, 0, 1.2), .3, T); lt27(k, (-.45, 0, 1.2), -.3, T); [flagge27(k, (e * .95, 0, 2.72), 1.9, .46, .44, 0.01 if e < 0 else PI) for e in (1, -1)]; k.mark('spots', (0, 0, 2.85), PI)
def n27_store_0(k):                                                     # Speicher: großer Stadel auf Steinplatten, Käsekarren, Säcke
    bod(k, 4.4, 2.9, WIESE); stadel(k, (-1.05, 0, -.45), 1.7, 1.5, 1.35, .58, 0, .4, steine=3); stadel(k, (.75, 0, -.6), 1.05, 1.2, 1.05, .42, 0, .36); karre(k, (1.32, 0, .82), .15, (0xe2b356, 0xd09a3c), s=1.1); [sck(k, p, 1.15) for p in ((-.05, 0, .55), (.2, 0, .45), (-1.9, 0, .7))]; [kaese(k, (.4 + x, 0, .75), .14, n) for x, n in ((0, 3), (.29, 2))]; [fass(k, (x, 0, z), .95) for x, z in ((1.75, -.4), (1.85, -.05))]; flagge27(k, (-2.0, 0, .35), 1.6, .44, .42, .01); lt27(k, (-.4, 0, .95), .5, T); k.mark('spots', (.1, 0, 1.15), PI)
def n27_wood_0(k):                                                      # Sägemühle mit Wasserrad, Stämme, Bretter
    bod(k, 4.4, 2.9, WIESE); wasser(k, (-1.75, 0, 0), .5, 2.1, 0x4a9bb8, 0x86cbe0); scheune(k, (-.45, 0, -.65), 1.75, .95, 1.1, SCHW)
    with k.at((-1.62, .5, -.6)): [k.beam(HZ3, (e * .1, math.cos(a) * .5, math.sin(a) * .5), (e * .1, math.cos(a + TAU / 8) * .5, math.sin(a + TAU / 8) * .5), .04, .07, 0) for a in [i / 8 * TAU for i in range(8)] for e in (1, -1)]; [k.beam(HZ2, (0, math.cos(a) * .4, math.sin(a) * .4), (0, math.cos(a) * .56, math.sin(a) * .56), .24, .03, 0) for a in [i / 8 * TAU for i in range(8)]]; [k.beam(HZ2, (0, math.cos(a) * .5, math.sin(a) * .5), (0, -math.cos(a) * .5, -math.sin(a) * .5), .05, .05, 0) for a in (0, PI / 2)]; k.rod(HZ, (-.16, 0, 0), (.4, 0, 0), .05, 6)
    lg(k, (-.45, .22, -.55), 1.2, .12, 0, HZ3); [bx(k, HZ2, (x, 0, -.55), (.12, .22, .3)) for x in (-.85, -.05)]; stp(k, (1.25, 0, -.65), 3, 4, 1.3, .12, 0, BARK, HZ3); brt(k, (1.35, 0, .55), 4, .5, 1.1, .1); axe(k, (.55, .0, .75), 0, .3, .5); lt27(k, (.35, 0, .5), 1.2, T); flagge27(k, (2.0, 0, .05), 1.6, .44, .42, PI); tanne(k, (.55, 0, -1.2), 1.0); k.mark('spots', (0, 0, .95), PI)
def n27_stone_0(k):                                                     # Steinbruch am Fels: Felswand, Quader, Kran
    bod(k, 4.4, 2.9, mix(WIESE, BRU, .5)); [k.rock(mix(BRU, BRU2, k.R()), (x, .05, z), d, 13) for x, z, d in ((-1.45, -.85, (.6, 1.1, .5)), (-.6, -1.0, (.7, .8, .42)), (.35, -1.05, (.55, .55, .36)), (-1.8, -.1, (.32, .5, .4)))]; [bx(k, mix(SAND, SAND2, k.R()), (x, y, z), (.36, .22, .26)) for x, y, z in ((1.2, 0, .5), (1.6, 0, .5), (1.4, .22, .5), (-1.1, 0, .55), (-.7, 0, .7))]
    k.beam(HZ2, (1.35, 0, -.7), (1.35, 1.5, -.7), .12, .12, 0); k.beam(HZ, (1.5, 1.2, -.75), (.55, 1.65, -.3), .09, .09, 0); k.beam(HZ, (1.35, .8, -.7), (.95, 1.42, -.5), .06, .06, 0); k.rod(ROPE, (.57, 1.62, -.3), (.57, .7, -.3), .013, 4); bx(k, SAND, (.57, .48, -.3), (.3, .22, .24)); karre(k, (-.15, 0, .1), .4, (SAND, SAND2)); lt27(k, (.1, 0, .75), -.8, T); flagge27(k, (2.0, 0, .1), 1.6, .44, .42, PI); tanne(k, (1.95, 0, -1.05), 1.0); enzian(k, (-1.75, 0, .95), 4); k.mark('spots', (.4, 0, .95), PI)
def kahn27(k, p, ry=0, s=1., segel=True):
    """Kleiner Nauen: flacher Kahn mit hohem Bug, geflammtes Rahsegel"""
    with k.at(p, ry, s):
        U = [(-.72, .15, .2), (-.45, .23, .12), (0, .25, .11), (.42, .2, .16), (.74, .1, .36)]; V = []
        for z, w, y in U: V += [(-w, y, z), (w, y, z), (-w * .8, -.12 + max(0, z - .4) * .75, z * .94), (w * .8, -.12 + max(0, z - .4) * .75, z * .94)]
        k.add(V, [f for i in range(4) for a in (i * 4,) for f in ((a, a + 2, a + 6, a + 4), (a + 1, a + 5, a + 7, a + 3), (a, a + 4, a + 5, a + 1))] + [(0, 1, 3, 2), (16, 18, 19, 17)], HZ3, jit=.05); [k.tube(T if e else HZ2, [(e * w, y + .01, z) for z, w, y in U], .022, 4, m='t') for e in (1, -1)]; [bx(k, c, (x, .11, z), (.16, .13, .18)) for x, z, c in ((-.08, -.2, 0xd2b98a), (.09, -.35, HZ))]
        if segel: k.rod(HZ, (0, .1, .08), (0, 1.05, .08), .022, 5); k.rod(HZ2, (-.32, .98, .1), (.32, .98, .1), .015, 4); k.add([(-.3, .97, .11), (.3, .97, .11), (.28, .42, .17), (-.28, .42, .17)], [(3, 2, 1, 0), (0, 1, 2, 3)], T, 't', jit=0); [k.add([(e * .29, y, .165 - (y - .42) * .09 + .012), (e * .02, y + .1, .165 - (y - .42) * .09 + .012), (e * .29, y + .13, .155 - (y - .42) * .09 + .012)], [(0, 1, 2), (2, 1, 0)], KREIDE, jit=0) for e in (1, -1) for y in (.5, .74)]
def n27_harbor_0(k):                                                    # Seehafen: Sust (Lagerhaus), Tretkran, zwei Stege, Nauen
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, mix(WIESE, GASSE, .5))
    see(k); bx(k, FELD, (0, -.45, -.25), (4.35, .65, 1.05)); pfl(k, (0, 0, -.25), 4.25, 1.0, STEIN, FELD, .4, .205); [steg(k, x, .7, .25, 2.7, (HZ3, 0xa58258), HZ) for x in (-1.45, .45)]; stu(k, (1.5, -.45, .55), .5, 5, .1, .13, STEIN)
    stadthaus(k, (-1.05, 0, -1.75), 1.7, 1.45, 1.35, .9, 0, 0xf0dcb4, 2, False, tx=0, nf=2, cols=9, rows=8, ecken=False)
    with k.at((1.1, 0, -1.7)): bruch(k, (0, 0, 0), 1.0, .7, .9, 0, BRU, 14, .3); balken(k, (0, .7, 0), 1.1, .65, .95); rf(k, SCHW, (0, 1.35, 0), .95, 1.1, .5, .16, PI / 2, 3, .26, RAND, HZ2, .16); gab(k, (0, 1.35, 0), 1.0, 1.15, .48, HZ2, PI / 2); k.beam(HZ, (0, 1.15, .4), (0, 1.55, 1.45), .1, .1, 0); k.beam(HZ, (0, .85, .5), (0, 1.35, .95), .07, .07, 0); k.rod(ROPE, (0, 1.52, 1.4), (0, .85, 1.4), .014, 4); bx(k, 0xd2b98a, (0, .62, 1.4), (.24, .24, .22)); fen(k, (-.32, .92, .52), .14, .2, 0, HZ3)
    kahn27(k, (-.5, -.3, 1.45), .05, 1.15); kahn27(k, (1.5, -.3, 1.95), -.06, .95); net(k, (-1.8, .2, -.45), .6, .5, .2, 0xc9b07a, T); [fass(k, (x, .2, z), .85) for x, z in ((-.75, -.5), (-.55, -.35))]; [kaese(k, (1.85, .2, z), .12, n) for z, n in ((-.3, 3), (-.02, 2))]; lt27(k, (.3, .2, -.1), 0, T); [flagge27(k, (x, .2, .1), 1.6, .46, .42, r) for x, r in ((-2.02, .01), (2.02, PI))]; k.mark('spots', (-.4, .2, .1), PI)
# ====================================================================== Mauern und Tor
def n27_walls_c(k):                                                     # Pfosten: verputzter Bruchsteinturm mit Zeltdach
    k.ao = .6; k.aos = .5; bruch(k, (0, 0, 0), .74, .16, .74, 0, BRU2, 4); bruch(k, (0, .16, 0), .66, .9, .66, 0, BRU, 14, .5); bx(k, SAND2, (0, 1.0, 0), (.74, .06, .74)); cf(k, ZGB, (0, 1.06, 0), .56, .5, 4, 3, lambda i, j: j == 0, PI / 4, None, 2); qd(k, HZD, (0, .55, .351), (.06, .22)); k.rod(IRON, (0, 1.52, 0), (0, 1.84, 0), .013, 4); k.add([(0, 1.83, 0), (.22, 1.78, 0), (0, 1.69, 0)], [(0, 1, 2), (2, 1, 0)], T, 't', jit=0)
def n27_walls_a(k):                                                     # Mauerstück: verputzter Bruchstein mit überdachtem Wehrgang
    k.ao = .6; k.aos = .35; c = mix(BRU, PUTZ, .5); bx(k, BRU2, (.375, 0, 0), (.75, .16, .5)); bx(k, c, (.375, .16, 0), (.75, .56, .38)); [pl(k, mix(c, BRU2, k.R(.4, .9)), (x, y, e * .19), (.15, .08, .014), 0 if e > 0 else PI) for x, y in ((.15, .25), (.5, .42), (.3, .56)) for e in (1, -1)]; bx(k, HZ2, (.375, .72, 0), (.75, .05, .46)); [bx(k, HZ, (.375, .77, e * .2), (.75, .12, .03)) for e in (1, -1)]; [bx(k, HZ2, (x, .77, e * .19), (.05, .26, .05), ohne=(0, 1)) for x in (.18, .56) for e in (1, -1)]
    k.add([(0, .98, .29), (.75, .98, .29), (.75, 1.17, 0), (0, 1.17, 0), (.75, .98, -.29), (0, .98, -.29)], [(0, 1, 2, 3), (3, 2, 4, 5), (3, 2, 1, 0), (5, 4, 2, 3)], ZGB[0], jit=.02); [k.add([(.3, .982, e * .295), (.45, .982, e * .295), (.45, 1.172, e * .004), (.3, 1.172, e * .004)], [(0, 1, 2, 3) if e > 0 else (3, 2, 1, 0)], T, 't', jit=0) for e in (1, -1)]
def n27_gates(k):                                                       # Tor: ein hoher Torturm mit Spitzhelm und Zeitglocke, seitlich Wehrgang
    bod(k, 4.4, 1.5, GASSE, 18); k.ao = .9; k.aos = .5
    for s in (1, -1): bx(k, BRU2, (s * 1.72, 0, 0), (1.06, .16, .5)); bruch(k, (s * 1.72, .16, 0), 1.06, .56, .38, 0, BRU, 10, .5); bx(k, HZ2, (s * 1.72, .72, 0), (1.06, .05, .46)); [bx(k, HZ, (s * 1.72, .77, e * .2), (1.06, .12, .03)) for e in (1, -1)]; [bx(k, HZ2, (s * x, .77, e * .19), (.05, .26, .05)) for x in (1.35, 1.75, 2.15) for e in (1, -1)]; rf(k, ZGB, (s * 1.72, .97, 0), 1.04, .5, .17, .05, 0, 2, .26, None, None, .0); bruch(k, (s * 1.03, 0, 0), .46, 1.3, 1.1, 0, BRU, 14, .4)
    bruch(k, (0, 1.28, 0), 2.52, 1.4, 1.1, 0, BRU, 34, .5); [arch22(k, (0, 1.16, e * .56), .84, SAND, 11) for e in (1, -1)]; [bx(k, SAND, (x * 1.26, .1 + i * .32, z * .55), (.12 if i % 2 else .2, .2, .2 if i % 2 else .12)) for x in (1, -1) for z in (1, -1) for i in range(8)]; bx(k, SAND2, (0, 2.62, 0), (2.66, .08, 1.24))
    for e in (0, PI):
        with k.at((0, 0, 0), e): zeichen27(k, (0, 2.12, .552), .22); [fen(k, (x, 2.18, .552), .16, .26, 0, SAND) for x in (-.8, .8)]; [behang27(k, (x, 2.06, .57), .28, .5) for x in (-.8, .8)]
    wf(k, ZGB, (0, 2.7, 0), 2.52, 1.1, .62, .14, 0, 3, .26, lambda u, j, i: j == 0, None, .75)
    bx(k, mix(BRU, PUTZ, .5), (0, 2.75, 0), (1.05, .95, .92)); [bx(k, SAND, (x * .52, 3.12 + i * .19, z * .46), (.1 if i % 2 else .16, .13, .16 if i % 2 else .1)) for x in (1, -1) for z in (1, -1) for i in range(3)]; [uhr27(k, (0, 3.42, e * .462), .2, 0 if e > 0 else PI) for e in (1, -1)]; bx(k, SAND2, (0, 3.68, 0), (1.14, .06, 1.02)); spitzhelm(k, (0, 3.74, 0), .98, 1.2, ZGB, .1, 5, lambda i, j: j in (1, 3))
    with k.part('door', (0, 0, 0)): [bx(k, mix(HZ, HZ3, k.R()), (-.66 + i * .19, .04, 0), (.18, 1.18, .07)) for i in range(8)]; [bx(k, IRON, (0, y, 0), (1.52, .05, .1)) for y in (.2, .6, 1.02)]
# ====================================================================== Verzeichnis
_G = dict(globals())
ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_27|fhome_27_\d(_[bc])?|uniq_27|n27_\w+)$', n)}
