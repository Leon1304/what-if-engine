# Volk 38 Makedonen (Reich Philipps und Alexanders), frei nach der Geschichte: bemalte Fassaden wie an den Königsgräbern von Aigai: heller Stuck, Sockelzone in Krapprosa, tiefblauer Fries
# mit weißen Stegen, goldene Palmetten, sechzehnstrahliger Stern; Dächer aus blassen Marmorziegeln mit blauem First; Tonnengewölbe unter Grabhügeln, Rundbau mit Säulenkranz,
# Säulenhöfe mit Kieselmosaik, zweistöckige Wandelhallen, Quadertürme mit Fensterläden. In der Frühzeit Feldstein, Rundholz und Schindeln des Hochlands.
# Haupthallen, Wohnhäuser (je Stufe drei Fassungen: fhome_38_<stufe>, …_b, …_c), Volksbau Palast von Pella, alle Bauten, Mauern, Tor.
from imm import *
from nations import qz, roskopf
from empires import zd, zw, zp, gie, mb, zb, zyp, oliv, pin, rebe, amph, heck
from schlank import kiste
def bx(k, c, p, d, r=(0, 0, 0), m=None, ohne=(0,)): kiste(k, c, p, d, r, m or mt(c), None, ohne if not (r[0] or r[2]) else ())
MA, MA2, MA3 = 0xf6f0e4, 0xdccfba, 0xa89c8a
PZ, PZ2 = 0xf2e2c4, 0xe6cfa6
KRA, BL, BL2, PUR = 0xc98579, 0x2c5cab, 0x1f3f80, 0x6b3a7c
QU, QU2, QU3 = 0xcfc2a4, 0xb8a988, 0x968768
FE, FE2 = 0x9d9484, 0x7f786c
HO, HO2, HOD = 0x9c6a3f, 0x75492c, 0x4a3020
BRO, BRO2 = 0xc48a3c, 0xdca658
DU, HAUT, GND = 0x2a2026, 0xd9a47c, 0x8f9a58
SDA = (0xe4dccb, 0xd3c8b3, 0xf1ebde, .14)                                                                # Marmorziegel: Farbe, zweite, seltene, deren Anteil
SCHI = (0x8d7a62, 0x776650, 0xa3907a, .15, .05, .03)                                                    # Schindeln des Hochlands
# ====================================================================== Zeichen und Zier
def stern(k, p, r=.2, ry=0, c=GOLD, n=16, rx=0):
    """Sechzehnstrahliger Stern mit Rosette, Blick +z"""
    with k.at(p, ry, 1, rx):
        V = [(0, 0, .02 + r * .06)]
        for i in range(2 * n): a = i * PI / n; q = (r if i % 4 == 0 else r * .74) if i % 2 == 0 else r * .3; V.append((math.sin(a) * q, math.cos(a) * q, .012))
        k.add(V, [(0, 1 + (i + 1) % (2 * n), 1 + i) for i in range(2 * n)], c, mt(c), jit=.02); r > .11 and (disc(k, 0xfff3c8, (0, 0, .026 + r * .06), r * .24, 8), disc(k, c, (0, 0, .031 + r * .06), r * .12, 6))
def tafel(k, p, r=.24, ry=0, c=T, rx=0, n=16, rand=GOLD):
    """Runde Tafel (Schild) mit Stern"""
    with k.at(p, ry, 1, rx): rng(k, rand, (0, 0, 0), r * 1.12, .035, 14); disc(k, c, (0, 0, .039), r, 14); stern(k, (0, 0, .034), r * .82, 0, GOLD if c != GOLD else BL, n)
def palmette(k, p, s=.2, ry=0, c=GOLD, n=5):
    """Goldene Palmette als Firstzier"""
    with k.at(p, ry, s):
        for i in range(n):
            a = (i - (n - 1) / 2) * 1.9 / (n - 1); l = 1.15 - abs(a) * .42; u, v = math.sin(a), math.cos(a); k.add([(0, .05, 0), (u * l * .62 - v * .13, .05 + v * l * .62 + u * .13, .03), (u * l, .05 + v * l, 0), (u * l * .62 + v * .13, .05 + v * l * .62 - u * .13, .03)], [(0, 3, 2, 1), (0, 1, 2, 3)], c, jit=.03)
        bx(k, c, (0, -.06, 0), (.5, .16, .16))
def lt(k, p, ry=0, c=T, s=1., art='hut'):
    """Zierfigur: Bürger mit flacher Kausia, Krieger mit Helm und Speer oder bloß"""
    with k.at(p, ry, s):
        leute(k, (0, 0, 0), 0, c, HAUT); k.cyl(GOLD if c != GOLD else BL, (0, .19, 0), .083, .02, 6)
        if art == 'hut': k.cyl(0xd9c49a, (0, .425, 0), .085, .035, 8, .9); k.cyl(0xc4ac80, (0, .458, 0), .05, .025, 7, .8)
        elif art == 'helm': lat(k, [(.062, .405), (.06, .455), (.03, .5)], BRO2, 7, cap=False); k.cone(BRO, (0, .475, .0), .034, .09, 5, (.5, 0, 0)); spr(k, (.11, 0, .03), (.11, 1.0, .0), HO); tafel(k, (-.09, .2, .05), .085, -.35, T, 0, 8)
        else: k.cyl(0x6a4426, (0, .415, -.006), .057, .04, 7, .7)
def pelte(k, p, r=.17, ry=0, c=T, rx=-.12): tafel(k, p, r, ry, c, rx, 8, BRO2)
def sarissen(k, p, ry=0, n=5, h=1.75, w=.7):
    """Gestell mit langen Lanzen"""
    with k.at(p, ry):
        [k.beam(HO2, (e * w / 2, 0, q * .14), (e * w / 2, .62, 0), .05, .05, 0) for e in (1, -1) for q in (1, -1)]; bx(k, HO, (0, .56, 0), (w + .14, .06, .07))
        for i in range(n): x = -w / 2 + w * (i + .5) / n; k.rod(0xa8713f, (x, .02, .17), (x + .02, h, -.1), .015, 4); k.cone(STEEL, (x + .02, h - .01, -.1), .028, .15, 4); k.cone(BRO, (x, .12, .155), .026, .1, 4, (PI, 0, 0))
def helm(k, p, s=1., ry=0, c=BRO2):
    """Phrygischer Helm mit nach vorn fallender Spitze auf Ständer"""
    with k.at(p, ry, s): lat(k, [(.075, 0), (.078, .06), (.06, .13), (.03, .16)], c, 7, cap=False); k.tube(c, [(0, .13, -.02), (0, .2, -.01), (0, .19, .07)], [.04, .03, .012], 5); [bx(k, tint(c, .85), (e * .055, -.07, .03), (.02, .08, .05)) for e in (1, -1)]
def feuer(k, p, s=1.):
    """Bronzebecken auf Löwenfüßen"""
    with k.at(p, 0, s): [k.rod(BRO, (math.cos(a) * .15, 0, math.sin(a) * .15), (math.cos(a) * .07, .46, math.sin(a) * .07), .02, 4) for a in (.5, 2.6, 4.7)]; lat(k, [(.05, .4), (.18, .5), (.19, .56)], BRO2, 9, cap=False); k.ball(EMBER, (0, .54, 0), (.15, .05, .15), 0, .1, m='g'); k.cone(GLOW, (0, .56, 0), .085, .24, 6, m='g'); k.mark('fire', (0, .64, 0))
def reiter(k, p, ry=0, s=1., c=0xb58a3e):
    """Reiterstandbild: steigendes Ross mit Lanzenreiter auf hohem Sockel"""
    with k.at(p, ry, s):
        bx(k, MA3, (0, 0, 0), (.62, .1, 1.0)); bx(k, MA, (0, .1, 0), (.5, .42, .84)); bx(k, BL, (0, .4, 0), (.52, .07, .86)); bx(k, MA, (0, .52, 0), (.6, .06, .96)); [stern(k, (e * .251, .25, 0), .13, e * PI / 2, GOLD, 8) for e in (1, -1)]; stern(k, (0, .25, .42), .13, 0, GOLD, 8)
        with k.at((0, .52, -.02), 0, 1.25, -.42):                          # steigend um die Hinterbeine
            y = .1; k.blob(c, (0, y + .36, .02), (.115, .125, .27), 1, .02); k.rod(c, (0, y + .4, .17), (0, y + .6, .3), .085, 5, .7); k.blob(c, (0, y + .61, .39), (.05, .058, .115), 0, 0); k.add([(-.02, y + .67, .33), (.02, y + .67, .33), (.03, y + .46, .1), (-.03, y + .46, .1), (0, y + .72, .28), (0, y + .55, .08)], [(0, 1, 4), (1, 2, 5, 4), (3, 0, 4, 5)], tint(c, .75))
            for e in (1, -1): k.tube(c, [(e * .075, y + .32, .18), (e * .08, y + .18, .33), (e * .08, y + .06, .24)], [.045, .034, .026], 4); k.tube(c, [(e * .075, y + .32, -.16), (e * .08, y + .1, -.2), (e * .08, -.02, -.1)], [.06, .04, .034], 4)
            k.tube(tint(c, .75), [(0, y + .42, -.22), (0, y + .36, -.38), (0, y + .14, -.42)], [.04, .045, .012], 4)
        with k.at((0, 1.08, -.1), 0, 1.15): lat(k, [(.1, 0), (.075, .16), (.095, .27), (.04, .32)], c, 7); k.ball(tint(c, 1.1), (0, .38, .0), .062, 0); k.cone(tint(c, 1.2), (0, .41, -.01), .062, .1, 6); two_(k, [(-.08, .29, -.06), (.08, .29, -.06), (.15, .1, -.36), (-.12, .06, -.38)]); [k.tube(c, [(e * .07, .05, .02), (e * .14, -.04, .12), (e * .13, -.2, .06)], [.045, .04, .03], 4) for e in (1, -1)]; k.tube(c, [(.09, .25, 0), (.18, .2, .08), (.16, .26, .2)], .03, 4); k.rod(tint(c, .7), (.17, .34, -.35), (.15, .16, .75), .014, 4); k.cone(tint(c, 1.3), (.15, .165, .74), .03, .15, 4, (PI / 2 + .16, 0, 0)); k.tube(c, [(-.09, .25, 0), (-.12, .13, .1), (-.03, .12, .2)], .028, 4)
def two_(k, V, c=T): k.add(V, [(0, 1, 2, 3)[:len(V)], (3, 2, 1, 0)[-len(V):]], c, mt(c), jit=0)
def fahne(k, p, h=1.6): mast(k, p, h, .6, .42)
def mosaik(k, p, w, d, ry=0, stern_=True, y=.058):
    """Kieselmosaik: dunkler Grund, heller Rahmen, Wellenband, Stern oder Löwe"""
    with k.at((p[0], p[1], p[2]), ry):
        for i, (q, c) in enumerate(((0, MA), (.07, 0x3a3844), (.15, MA), (.19, 0x4a4650))): qz(k, c, (0, y + i * .005, 0), (w - 2 * q, d - 2 * q))
        n = max(3, round((w - .2) / .16)); [k.add([(-w / 2 + .1 + (w - .2) * (i + a) / n, y + .008, e * (d / 2 - b)) for a, b in ((.1, .14), (.9, .14), (.5, .08))], [(0, 1, 2) if e > 0 else (2, 1, 0)], MA, jit=0) for i in range(n) for e in (1, -1)]
        if stern_:
            with k.at((0, y + .008, 0), 0, 1, -PI / 2): stern(k, (0, 0, 0), min(w, d) * .3, 0, 0xe9c45a)
def loewenjagd(k, p, s=.5, ry=0, c=MA, m=0xc98a3a, flach_=False):
    """Schreitender Löwe als Bild (Mosaik oder Relief)"""
    O = [(-.46, 0), (-.35, 0), (-.29, .2), (-.2, 0), (-.1, 0), (-.15, .25), (.12, .25), (.16, 0), (.27, 0), (.27, .2), (.42, .12), (.5, .16), (.36, .32), (.42, .34), (.58, .32), (.6, .42), (.48, .56), (.44, .66), (.36, .6), (.26, .58), (.14, .5), (-.3, .46), (-.42, .36), (-.55, .6), (-.6, .56), (-.48, .26)]
    M_ = [(.18, .26), (.3, .3), (.34, .42), (.3, .57), (.18, .55), (.09, .44)]
    with k.at(p, ry, s, -PI / 2 if flach_ else 0): [k.add([(x, y, z) for x, y in P], [tuple(range(len(P)))], q, mt(q), jit=0) for P, z, q in ((O, .012, c), (M_, .024, m))]
# ====================================================================== Säulen, Fries, Dächer
def saule(k, p, h, r=.075, c=MA, n=7, kap=GOLD):
    """Ionische Säule: Basis, Schaft, blauer Hals, Voluten"""
    with k.at(p): lat(k, [(r * 1.45, 0), (r * 1.3, .06), (r, .08), (r * .84, h - .1)], [tint(c, .92), c, c], n, jit=.02, cap=False); bx(k, BL, (0, h - .13, 0), (r * 1.72, .035, r * 1.72)); bx(k, tint(c, .98), (0, h - .095, 0), (r * 3.4, .06, r * 1.9)); [disc(k, kap, (e * r * 1.4, h - .078, r * .96), r * .5, 6) for e in (1, -1)]; bx(k, c, (0, h - .04, 0), (r * 2.8, .04, r * 2.4))
def fries(k, w, d, y, h=.14, c=BL, seiten='vhlr', p=(0, 0, 0), abst=.24, band=T):
    """Blauer Fries mit weißen Stegen rund um einen Bau w × d, darunter Leiste in Spielerfarbe, darüber helles Gesims"""
    with k.at(p):
        bx(k, c, (0, y, 0), (w + .03, h, d + .03), ohne=(0, 1)); band is not None and bx(k, band, (0, y - .045, 0), (w + .06, .05, d + .06)); bx(k, MA, (0, y + h - .005, 0), (w + .14, .055, d + .14), ohne=())
        for q, L, o, r in (('v', w, d / 2, 0), ('h', w, d / 2, PI), ('r', d, w / 2, PI / 2), ('l', d, w / 2, -PI / 2)):
            if q in seiten:
                n = max(2, round(L / (abst if q == 'v' else abst * 1.5)))
                with k.at((0, y, 0), r): [qd(k, MA, (-L / 2 + L * (i + .5) / n, .012, o + .021), (.075, h - .024)) for i in range(n)]
def firstzier(k, w, d, h, over, eo, s=.2):
    """Palmetten auf den Firstenden und Trauf­ecken eines Satteldachs (First entlang x, Mitte Traufhöhe)"""
    [palmette(k, (e * (w / 2 + eo - .03), h + .1, 0), s, e * PI / 2) for e in (1, -1)]
def dach(k, p, w, d, h, over=.13, ry=0, rows=3, tw=.3, band=mb(), S=SDA, zier=.2, eo=None, sides=(1, -1)):
    """Marmorziegeldach mit blauem First und goldenen Palmetten"""
    eo = over if eo is None else eo; zd(k, p, w, d, h, over, ry, rows, tw, band, S, eo, None, MA, sides)
    with k.at(p, ry): k.rod(BL, (-w / 2 - eo - .03, h + .085, 0), (w / 2 + eo + .03, h + .085, 0), .05, 5); zier and firstzier(k, w, d, h, over, eo, zier)
def walm(k, p, w, d, h, over=.13, ry=0, rows=3, tw=.3, band=None, S=SDA, zier=True, e=None):
    """Walm- oder Zeltdach aus Marmorziegeln"""
    zw(k, p, w, d, h, over, ry, rows, tw, band, S, e)
    if zier and abs(w - d) < .02:
        with k.at(p, ry): lat(k, [(.05, h + .02), (.09, h + .1), (.035, h + .17), (.06, h + .23), (0, h + .36)], GOLD, 6, cap=False)
def giebelfeld(k, p, w, h, ry=0, r=None, c=BL, t=.1, stern_=True):
    """Giebeldreieck in Blau mit goldenem Stern"""
    gie(k, p, w, h, ry, c, t); 
    with k.at(p, ry): stern_ and stern(k, (0, h * .37, .004), r or min(.27, h * .33)); [k.beam(MA, (e * (w / 2 - .02), .02, .015), (0, h - .02, .015), .05, .05, 0) for e in (1, -1)]
def tuer(k, p, w=.34, h=.62, ry=0, c=HO2, gie_=False, rahm=MA):
    """Makedonische Tür: nach oben schmaler, zwei Flügel mit Bronzenägeln"""
    with k.at(p, ry):
        O = lambda a, b, y: [(-a / 2, 0), (a / 2, 0), (b / 2, y), (-b / 2, y)]; q = w * .88
        k.add([(x, y, .05) for x, y in O(w + .16, q + .14, h + .07)], [(0, 1, 2, 3)], rahm, jit=0); [k.add([(e * (w / 2 + .08), 0, .05), (e * (q / 2 + .07), h + .07, .05), (e * (q / 2 + .07), h + .07, -.02), (e * (w / 2 + .08), 0, -.02)], [(0, 1, 2, 3) if e < 0 else (3, 2, 1, 0)], tint(rahm, .9), jit=0) for e in (1, -1)]; bx(k, rahm, (0, h + .07, .02), (w + .26, .06, .12)); bx(k, T, (0, h + .025, .04), (w + .1, .04, .045))
        k.add([(x, y, .056) for x, y in O(w, q, h)], [(0, 1, 2, 3)], c, jit=0); qd(k, tint(c, .5), (0, 0, .06), (.016, h)); [qd(k, BRO, (0, h * y, .062), (w * .93, .035)) for y in (.14, .5, .84)]; [disc(k, BRO2, (e * w * .22, h * y, .064), .024, 6) for e in (1, -1) for y in (.33, .69)]; bx(k, MA2, (0, 0, .1), (w + .2, .05, .2))
        if gie_: gie(k, (0, h + .13, .03), w + .26, .15, 0, BL, .08); stern(k, (0, h + .185, .072), .05, 0, GOLD, 6)
def fenster(k, p, w=.17, h=.26, ry=0, laden=True, licht=True, c=T):
    """Hochfenster mit Rahmen und offenen Läden"""
    with k.at(p, ry): qd(k, MA, (0, -.03, .012), (w + .07, h + .07)); qd(k, GLOW if licht else DU, (0, 0, .017), (w, h), 'g' if licht else 'v'); qd(k, HOD, (0, 0, .022), (.018, h)); bx(k, MA2, (0, -.055, .015), (w + .12, .035, .06)); laden and [bx(k, c, (e * (w / 2 + .075), -.01, .012), (.085, h + .02, .03)) for e in (1, -1)]
# ====================================================================== Häuser
def haus(k, p, w, h, d, ry=0, c=PZ, tx=0., fen=(), first='x', dh=.42, band=mb(), t=(.34, .6), tor=True, zone=KRA, zier=.17, rows=3, tw=.3, fr=True, hint=True, seit=True, over=.13, st=True, gz=False):
    """Stuckhaus: Quadersockel, farbige Sockelzone, Eckpfeiler, blauer Fries, Marmorziegeldach. first: x Traufe vorn · z Giebel vorn · w Walm · - ohne Dach"""
    with k.at(p, ry):
        bx(k, c, (0, 0, 0), (w, h, d)); bx(k, MA3, (0, 0, 0), (w + .09, .09, d + .09)); zone and (bx(k, zone, (0, .09, 0), (w + .025, .17, d + .025)), bx(k, MA, (0, .255, 0), (w + .05, .03, d + .05)))
        [bx(k, MA, (x * (w / 2 - .035), .09, z * (d / 2 - .035)), (.12, h - .28, .12)) for x in (1, -1) for z in (1, -1)]
        if fr: fries(k, w, d, h - .19, .14)
        else: bx(k, T, (0, h - .12, 0), (w + .05, .06, d + .05)); bx(k, MA, (0, h - .05, 0), (w + .1, .05, d + .1))
        tor and tuer(k, (tx, 0, d / 2 + .0), t[0], min(t[1], h - .36), 0, HO2, gz); y0 = min(.36, h - .48) if h < 1.1 else h * .4; fh = min(.26, h - .24 - y0 - .05)
        [fenster(k, (x, y0, d / 2), .16, fh) for x in fen]; m = max(1, round(w / .85)); hint and [fenster(k, (-w / 2 + w * (i + .5) / m, y0, -d / 2), .15, fh, PI) for i in range(m)]; seit and d > .7 and [fenster(k, (e * w / 2, y0, 0), .15, fh, e * PI / 2, d > 1.) for e in (1, -1)]
        if first == 'x': dach(k, (0, h, 0), w, d, dh, over, 0, rows, tw, band, zier=zier); [giebelfeld(k, (e * (w / 2 - .06), h, 0), d, dh, e * PI / 2, None, BL, .1, st) for e in (1, -1)]
        elif first == 'z': dach(k, (0, h, 0), d, w, dh, over, PI / 2, rows, tw, band, zier=zier); [giebelfeld(k, (0, h, e * (d / 2 - .05)), w, dh, 0 if e > 0 else PI, None, BL, .1, st) for e in (1, -1)]
        elif first == 'w': walm(k, (0, h, 0), w, d, dh, over, 0, rows, tw, band and (lambda u, i, s: s in (0, 2) and band(u, i)))
def stein(k, p, w, h, d, ry=0, n=10, c=FE):
    """Bruchsteinmauer mit Holzankern"""
    with k.at(p, ry):
        bx(k, c, (0, 0, 0), (w, h, d))
        for i in range(n):
            s = (0, PI / 2, 0, -PI / 2, PI)[i % 5]; L, q = (w, d / 2) if s in (0, PI) else (d, w / 2)
            with k.at((0, 0, 0), s): bx(k, mix(c, k.pick([FE2, MA3, 0xb5a78c]), k.R(.3, 1)), (k.R(-.42, .42) * (L - .1), k.R(.06, .82) * h, q), (k.R(.14, .24), .09, .04))
        [bx(k, HO2, (0, h * y, 0), (w + .03, .05, d + .03)) for y in (.38, .92)]
def hochland(k, p, w, h, d, ry=0, tx=0., fen=(), dh=.6, band=mb(.13), stock=0., first='x', over=.2):
    """Hochlandhaus: Feldstein unten, bei stock > 0 ein Holzgeschoss darüber, Schindeldach mit gekreuzten Firsthölzern"""
    with k.at(p, ry):
        stein(k, (0, 0, 0), w, h, d, n=max(8, int(w * 6))); y = h; W, D = w, d
        qd(k, HOD, (tx, 0, d / 2 + .018), (.42, .62)); bx(k, HO, (tx, .6, d / 2 + .02), (.54, .07, .08)); [bx(k, HO, (tx + e * .22, 0, d / 2 + .02), (.07, .6, .07)) for e in (1, -1)]; qd(k, HO2, (tx - .02, 0, d / 2 + .026), (.3, .57)); [qd(k, BRO, (tx - .02, v, d / 2 + .03), (.28, .03)) for v in (.12, .42)]
        [(qd(k, GLOW, (x, h * .45, d / 2 + .018), (.15, .17), 'g'), bx(k, HO2, (x, h * .45 + .17, d / 2 + .01), (.25, .05, .06)), bx(k, T, (x + .13, h * .45, d / 2 + .01), (.08, .17, .03))) for x in fen]; [(qd_(k, GLOW, (x * w, h * .22, -d / 2 - .02), .15, .16), bx(k, HO2, (x * w, h * .22 + .16, -d / 2 - .01), (.24, .05, .06))) for x in (-.25, .25)]
        if stock:
            W, D = w + .16, d + .16; bx(k, HO, (0, h, 0), (W, stock, D)); m = max(3, round(W / .3)); [bx(k, mix(HO, HO2, .6), (0, h + stock * i / 3 - .015, 0), (W + .02, .03, D + .02)) for i in (1, 2)]; [bx(k, HO2, (-W / 2 + W * i / m, h, e * D / 2), (.055, stock, .05)) for i in range(m + 1) for e in (1, -1)]; [(qd(k, GLOW, (x, h + stock * .3, D / 2 + .016), (.17, .2), 'g'), [bx(k, T, (x + e * .14, h + stock * .3 - .01, D / 2 + .01), (.09, .22, .03)) for e in (1, -1)]) for x in (-W * .33, 0, W * .33)]; bx(k, T, (0, h - .015, 0), (W + .03, .06, D + .03)); y = h + stock
            [qd_(k, GLOW, (x * W, h + stock * .3, -D / 2 - .03), .16, .18) for x in (-.25, .25)]
        a, b, r = (W, D, 0) if first == 'x' else (D, W, PI / 2)
        with k.at((0, y, 0), r): [gie(k, (e * (a / 2 - .06), 0, 0), b, dh, e * PI / 2, HO, .1) for e in (1, -1)]; [stern(k, (e * (a / 2 - .005), dh * .36, 0), min(.15, dh * .28), e * PI / 2, GOLD, 8) for e in (1, -1)]; rf(k, SCHI, (0, 0, 0), a, b, dh, over, 0, 4, .24, band, HO2); [k.beam(HO2, (x, dh - .03, s * .16), (x, dh + .26, -s * .14), .05, .05, 0) for x in (-a / 2 - over, a / 2 + over) for s in (1, -1)]
def qd_(k, c, p, w, h):
    """Leuchtendes Fenster nach hinten"""
    x, y, z = p; k.add([(x - w / 2, y, z), (x + w / 2, y, z), (x + w / 2, y + h, z), (x - w / 2, y + h, z)], [(3, 2, 1, 0)], c, 'g')
def front(k, p, w, h, n=4, d=.6, ped=.42, st=2, ry=0, r=.075, band=mb(.18), rows=2, zier=.2, r_st=None):
    """Säulenvorhalle mit blauem Giebel und Stern; p = Mitte am Wandfuß. Oberkante Gebälk = h + .09·st + .2"""
    with k.at(p, ry):
        y = .09 * st; [bx(k, tint(MA2, .94 + .05 * i), (0, .09 * i, d / 2 + (st - 1 - i) * .07), (w + .36 - .1 * i, .09, d + .06 + (st - 1 - i) * .14)) for i in range(st)]; [saule(k, (-w / 2 + w * i / (n - 1), y, d - .1), h, r) for i in range(n)]
        bx(k, MA, (0, y + h, d / 2 - .02), (w + .2, .05, d + .06), ohne=()); fries(k, w + .14, d, y + h + .05, .13, BL, 'vlr', (0, 0, d / 2 - .02), .22, None); bx(k, T, (0, y + h + .01, d + .02), (w + .22, .035, .03)); Y = y + h + .215
        giebelfeld(k, (0, Y, d - .06), w + .18, ped, 0, r_st); dach(k, (0, Y, d / 2 - .05), d + .06, w + .12, ped, .12, PI / 2, rows, .3, band, zier=0, eo=.07); palmette(k, (0, Y + ped + .1, d + .02), zier); [palmette(k, (e * (w / 2 + .14), Y + .04, d), zier * .7, 0, GOLD, 3) for e in (1, -1)]
def tonne(k, p, w, d, h=None, ry=0, n=8, rows=5, S=SDA, own=(1, 3), wand=None, ringe_=True):
    """Tonnengewölbe entlang z: p = Mitte auf Kämpferhöhe; own = Reihen in Spielerfarbe"""
    r = w / 2 + .07; h = h or w / 2; A = [(-math.cos(i / n * PI) * r, math.sin(i / n * PI) * (h + .05)) for i in range(n + 1)]; D = d + .14
    with k.at(p, ry):
        for j in range(rows):
            z0, z1 = D / 2 - D * j / rows, D / 2 - D * (j + 1) / rows; t = j in own
            for i in range(n): (x0, y0), (x1, y1) = A[i], A[i + 1]; k.add([(x0, y0, z0), (x1, y1, z0), (x1, y1, z1), (x0, y0, z1)], [(0, 1, 2, 3)], T if t else mix(S[0], S[1], k.R()), 't' if t else 'v', jit=.02 if t else .06)
        for z in ((D / 2 - D * j / rows) for j in range(rows + 1)) if ringe_ else (D / 2, -D / 2):
            q = 1.045; B = [(x * q, y * q + .012) for x, y in A]; e = .035
            for i in range(n): (a, b), (c_, d_), (f, g), (u, v) = A[i], A[i + 1], B[i], B[i + 1]; k.add([(f, g, z + e), (u, v, z + e), (u, v, z - e), (f, g, z - e), (a, b, z + e), (c_, d_, z + e), (a, b, z - e), (c_, d_, z - e)], [(0, 1, 2, 3), (4, 5, 1, 0), (3, 2, 7, 6)], BL if abs(abs(z) - D / 2) < .01 else MA, jit=.03)
        for e in (1, -1): V = [(x * .97, y * .97, e * d / 2) for x, y in A]; k.add(V, [tuple(range(n + 1))[::-1] if e > 0 else tuple(range(n + 1))], wand or PZ)
def grabfront(k, p, w, h, ry=0, tor=True, att=.34, n=4):
    """Bemalte Schaufassade wie an den Königsgräbern: Halbsäulen, blauer Fries, Attika mit Stern"""
    with k.at(p, ry):
        bx(k, PZ, (0, 0, 0), (w, h, .16)); bx(k, MA3, (0, 0, .0), (w + .1, .1, .24)); X = [-w / 2 + .07 + (w - .14) * i / (n - 1) for i in range(n)]
        [(lat(k, [(.075, .1), (.06, .16), (.055, h - .26)], [MA2, MA], 6, (x, 0, .09), cap=False), bx(k, MA, (x, h - .27, .09), (.17, .05, .12)), bx(k, GOLD, (x, h - .3, .09), (.13, .03, .13))) for x in X]
        [tafel(k, (e * (X[1] + X[0]) / 2 * -1, h * .52, .08), min(.13, w * .1), 0, T if e else T, 0, 8) for e in (1, -1)] if w > 1.1 else None
        fries(k, w, .16, h - .2, .16, BL, 'vlr', abst=.2); y = h - .0; bx(k, PZ2, (0, y, 0), (w * .96, att, .15)); bx(k, MA, (0, y + att, 0), (w + .06, .05, .22), ohne=()); tor and tuer(k, (0, 0, .08), .32, min(.62, h - .42)); stern(k, (0, y + att * .5, .08), att * .42); [loewenjagd(k, (e * w * .29, y + att * .2, .076), att * .85, 0, KRA, GOLD) for e in (1, -1)]; [palmette(k, (x * (w / 2 - .02), y + att + .06, 0), .17) for x in (-1, 0, 1)]
def huegel(k, p, r, h, c=0x7f9a4c, n=14, krepis=True, sz=1.):
    """Grabhügel: Rasenkuppe über Steinring"""
    with k.at(p, 0, (1, 1, sz)): krepis and lat(k, [(r * 1.03, 0), (r * 1.03, .16), (r * .95, .18)], [QU, MA2], n, cap=False); lat(k, [(r * .97, .1), (r * .86, h * .45), (r * .58, h * .82), (r * .25, h * .98), (0, h)], [c, tint(c, 1.08), tint(c, 1.14), tint(c, 1.2)], n, cap=False, jit=.08); [tuft(k, (math.cos(a) * r * .7, h * .66, math.sin(a) * r * .7), .8) for a in (.6, 2.2, 3.9, 5.3)]
def tholos(k, p, r=.85, h=1.0, n=10, st=2, dh=.62, band=None, cella=True):
    """Rundbau (Philippeion): Stufen, Säulenkranz, blauer Ringfries, Kegeldach mit Bronzekapsel"""
    with k.at(p):
        y = 0
        for i in range(st): lat(k, [(r + .2 - i * .09, y), (r + .2 - i * .09, y + .09)], tint(MA2, .95 + i * .05), 18, cap=tint(MA2, 1. + i * .05)); y += .09
        if cella: lat(k, [(r * .66, y), (r * .66, y + .26), (r * .64, y + .28), (r * .64, y + h)], [KRA, MA, PZ], 16, cap=False); tuer(k, (0, y, r * .63), .3, .6); [fenster(k, (math.sin(a) * r * .635, y + .42, math.cos(a) * r * .635), .13, .26, a, False) for a in (1.25, -1.25, 2.5, -2.5)]
        for i in range(n): a = (i + .5) / n * TAU; k.st.append(k.st[-1] @ rot_y(a)); saule(k, (0, y, r - .04), h, .062, n=6); k.st.pop()
        y += h; lat(k, [(r - .13, y), (r + .05, y), (r + .05, y + .05), (r + .03, y + .05), (r + .03, y + .18), (r + .12, y + .18), (r + .12, y + .235), (r * .9, y + .24)], [MA, T, MA, BL, MA, MA, MA], 20, cap=False)
        for i in range(20): a = (i + .5) / 20 * TAU; k.st.append(k.st[-1] @ rot_y(a)); qd(k, MA, (0, y + .065, (r + .03) * math.cos(PI / 20) + .004), (.06, .105)); k.st.pop()
        m = 20; R = [(r + .15, y + .2), (r * .78, y + .24 + dh * .3), (r * .4, y + .24 + dh * .68), (.09, y + .24 + dh)]
        for j in range(3):
            for i in range(m): a, b = i / m * TAU, (i + 1) / m * TAU; t = i % 5 == 2 if band is None else band(i, j); (q, u), (s, v) = R[j], R[j + 1]; k.add([(math.sin(a) * q, u + .03, math.cos(a) * q), (math.sin(b) * q, u + .03, math.cos(b) * q), (math.sin(b) * s, v, math.cos(b) * s), (math.sin(a) * s, v, math.cos(a) * s), (math.sin(a) * q, u - .01, math.cos(a) * q), (math.sin(b) * q, u - .01, math.cos(b) * q)], [(0, 1, 2, 3), (4, 5, 1, 0)], T if t else mix(SDA[0], SDA[1], k.R()), 't' if t else 'v', jit=.02 if t else .05)
        Y = y + .22 + dh; lat(k, [(.13, Y - .02), (.13, Y + .04), (.06, Y + .08), (.12, Y + .16), (.11, Y + .24), (.03, Y + .32), (0, Y + .4)], [BL, BRO, BRO2, BRO2, BRO, GOLD], 8, cap=False)
def rot_y(a): from mathutils import Matrix; return Matrix.Rotation(a, 4, 'Y')
def stoa(k, p, w, d, h=.85, n=6, ry=0, etg=1, band=zb(.3, .09), rueck=PZ, dh=.32, laeden=None, sockel=1, zier=.15, tw=.32):
    """Wandelhalle: Rückwand, offene Säulenreihe vorn, ein oder zwei Geschosse, Satteldach"""
    with k.at(p, ry):
        s = .08 * sockel; bx(k, MA2, (0, 0, 0), (w + .12, s, d + .14)); y = s; q = d * .42
        for e in range(etg):
            H = h if e == 0 else h * .78; bx(k, rueck if e == 0 else PZ2, (0, y, -d / 2 + q / 2), (w, H, q)); bx(k, KRA, (0, y, -d / 2 + q / 2), (w + .02, .2, q + .02)); bx(k, MA, (0, y + .2, -d / 2 + q / 2), (w + .035, .025, q + .035)); m = max(2, round(w / .75)); [fenster(k, (-w / 2 + w * (i + .5) / m, y + .34, -d / 2), .15, .24, PI) for i in range(m)]; z = -d / 2 + q
            for i in range(m):
                x = -w / 2 + w * (i + .5) / m
                if e == 0: laeden and laeden[i % len(laeden)] and (qd(k, DU, (x, y, z + .012), (w / m * .66, H * .68)), bx(k, laeden[i % len(laeden)], (x, y + H * .68, z + .02), (w / m * .74, .05, .06))) or tuer(k, (x, y, z), .24, .5)
                else: fenster(k, (x, y + .28, z), .16, .24, 0, False)
            [saule(k, (-w / 2 + .08 + (w - .16) * i / (n - 1), y, d / 2 - .08), H, .06 if e == 0 else .05, n=6) for i in range(n)]
            if e < etg - 1: bx(k, MA, (0, y + H, 0), (w + .06, .05, d + .06), ohne=()); bx(k, T, (0, y + H + .012, d / 2 + .02), (w + .08, .06, .04)); y += H + .07; [bx(k, BL, (0, y + v, d / 2 - .08), (w - .16, .025, .03)) for v in (.09, .19)]; [k.beam(BL2, (-w / 2 + .08 + (w - .16) * (i + a) / (n - 1), y, d / 2 - .08), (-w / 2 + .08 + (w - .16) * (i + 1 - a) / (n - 1), y + .2, d / 2 - .08), .02, .02, 0) for i in range(n - 1) for a in (0.06, .94)]
            else: y += H
        fries(k, w, d, y, .13, BL, 'vhlr', (0, 0, 0), .24); y += .17; dach(k, (0, y, 0), w, d, dh, .12, 0, 2 if d < 1.1 else 3, tw, band, zier=zier); [giebelfeld(k, (e * (w / 2 - .06), y, 0), d, dh, e * PI / 2, None, BL, .1, d > .8) for e in (1, -1)]
# ====================================================================== Wehrbau
def quader(k, p, w, h, d, ry=0, c=QU, n=None):
    """Quadermauerwerk mit Lagerfugen"""
    with k.at(p, ry):
        bx(k, c, (0, 0, 0), (w, h, d)); bx(k, QU3, (0, 0, 0), (w + .08, .12, d + .08)); m = max(2, round(h / .3)); [bx(k, tint(c, .82), (0, h * i / m, 0), (w + .012, .022, d + .012), ohne=(0, 1)) for i in range(1, m)]
        for i in range(n if n is not None else int((w + d) * h * 2.2)):
            s = (0, PI / 2, PI, -PI / 2)[i % 4]; L, q = (w, d / 2) if s in (0, PI) else (d, w / 2); j = k.r.randrange(m)
            with k.at((0, 0, 0), s): bx(k, mix(c, k.pick([QU2, MA2, QU3]), k.R(.3, .9)), (k.R(-.38, .38) * L, h * (j + .12) / m, q), (min(.3, L * .3), h / m * .78, .03))
def turm(k, p, w, h, d=None, ry=0, dach_='zelt', schild=True, dh=.5, luken=2, sims=True):
    """Wehrturm aus Quadern: Obergeschoss mit Fensterläden, Ziegeldach (zelt), Zinnen oder ohne"""
    d = d or w
    with k.at(p, ry):
        quader(k, (0, 0, 0), w, h, d); u = h - .5; bx(k, T, (0, u - .09, 0), (w + .05, .07, d + .05)); bx(k, MA, (0, u - .02, 0), (w + .09, .04, d + .09), ohne=()); bx(k, PZ, (0, u + .02, 0), (w + .03, .48, d + .03))
        for L, o, r in ((w, d / 2, 0), (w, d / 2, PI), (d, w / 2, PI / 2), (d, w / 2, -PI / 2)): n = max(1, min(luken, round(L / .4))); [_an(k, r, o + .015, (i - (n - 1) / 2) * L / n, u + .1, L / n > .34) for i in range(n)]
        schild and tafel(k, (0, h * .42, d / 2 + .01), min(.24, w * .27)); bx(k, MA, (0, h, 0), (w + .14, .06, d + .14), ohne=())
        if dach_ == 'zelt': walm(k, (0, h + .06, 0), w, d, dh, .13, 0, 3, .27, lambda q, i, s: abs(q - .5) < .16)
        elif dach_ == 'zinne': zinnen(k, w + .1, d + .1, h + .06)
def _an(k, r, o, x, y, l):
    with k.at((0, 0, 0), r): fenster(k, (x, y, o), .13, .22, 0, l, False)
def zinne(k, p, s=.24, t=.13, ry=0, c=QU, kap=T):
    """Zinne mit giebelförmigem Deckstein"""
    with k.at(p, ry): bx(k, c, (0, 0, 0), (s, s * .72, t)); w, d, y = s * .56, t * .64, s * .72; k.add([(-w, y, d), (w, y, d), (w, y, -d), (-w, y, -d), (0, y + s * .34, d), (0, y + s * .34, -d)], [(0, 1, 4), (2, 3, 5), (1, 2, 5, 4), (3, 0, 4, 5), (3, 2, 1, 0)], kap, mt(kap), jit=.02)
def zinnen(k, w, d, y, s=.24, seiten='vhlr', c=QU, kap=(T, MA)):
    t = .13
    for q, L, o, r in (('v', w, d / 2, 0), ('h', w, d / 2, PI), ('r', d - t * 2, w / 2, PI / 2), ('l', d - t * 2, w / 2, -PI / 2)):
        if q in seiten:
            n = max(1, round(L / (s * 1.6)))
            with k.at((0, y, 0), r): [zinne(k, (-L / 2 + L * (i + .5) / n, 0, o - t / 2), s, t, 0, c, kap[i % len(kap)]) for i in range(n)]
def mauer(k, a, b, h=.6, d=.26, z=True):
    """Quadermauer, Schauseite rechts der Laufrichtung a → b"""
    L = math.dist(a, b); r = -math.atan2(b[1] - a[1], b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), r): quader(k, (0, 0, 0), L, h, d, n=int(L * h * 5)); bx(k, T, (0, h - .1, 0), (L, .06, d + .035)); bx(k, MA2, (0, h, 0), (L, .05, d + .07), ohne=()); z and zinnen(k, L, d, h + .05, .22, 'v')
def terrasse(k, p, w, d, h, c=MA2):
    with k.at(p): bx(k, c, (0, 0, 0), (w, h, d)); bx(k, MA3, (0, 0, 0), (w + .1, .08, d + .1)); bx(k, 0xe9dfcc, (0, h - .05, 0), (w + .08, .055, d + .08)); [bx(k, tint(c, .85), (0, h * y, 0), (w + .01, .018, d + .01), ohne=(0, 1)) for y in ((.45,) if h < .5 else (.35, .62))]
# ====================================================================== Hausrat
def pithos(k, p, s=1.): lat(k, [(.12, 0), (.22, .18), (.23, .32), (.13, .46), (.17, .5)], [TERRA, T, TERRA, tint(TERRA, .9)], 9, p, 0, 0x2a1d16, s=s)
def krater(k, p, s=1., c=BRO2):
    """Bronzener Volutenkrater"""
    with k.at(p, 0, s): lat(k, [(.1, 0), (.04, .07), (.12, .16), (.14, .28), (.09, .34), (.13, .42)], [BRO, c, c, T, c], 9, cap=0x5a1f3a); [k.tube(c, [(e * .12, .26, 0), (e * .2, .36, 0), (e * .13, .45, 0)], .014, 3) for e in (1, -1)]
def segel(k, p, w=1., d=.7, h=.82, ry=0, c2=MA):
    """Sonnensegel auf vier Stangen, in Streifen"""
    with k.at(p, ry): [k.rod(HO2, (x * w / 2, 0, z * d / 2), (x * w / 2, h + (.14 if z < 0 else 0), z * d / 2), .024, 4) for x in (1, -1) for z in (1, -1)]; awn(k, (0, h + .16, -d / 2 - .04), w + .12, d + .14, .18, 6, T, c2)
def stand(k, p, art=0, ry=0):
    """Marktstand: Wein, Stoffe, Früchte, Bronze, Münzen"""
    with k.at(p, ry):
        segel(k, (0, 0, 0), .95, .62, .84); bx(k, HO2, (0, 0, .12), (.88, .28, .3)); bx(k, HO, (0, .28, .12), (.94, .04, .36)); tuch(k, (0, .28, .295), .88, .19, 0, T, GOLD, 7)
        if art == 0: [amph(k, (x, .32, .12), .62, TERRA, 0) for x in (-.33, -.17, 0)]; krater(k, (.26, .32, .12), .55)
        elif art == 1: [k.rod(c, (x, .365, -.02), (x, .365, .27), .045, 7, m=mt(c)) for x, c in ((-.3, PUR), (-.18, T), (-.06, BL), (.06, 0xe8c04a), (.18, T))]; [k.rod(c, (x, .445, -.02), (x, .445, .27), .045, 7, m=mt(c)) for x, c in ((-.24, MA), (-.12, PUR), (0, KRA))]
        elif art == 2: [korb(k, (x, .32, .13), .95, c) for x, c in ((-.3, 0x6a2f58), (0, 0x8a9a3a), (.3, 0xe0a030))]
        elif art == 3: [helm(k, (x, .39, .12), .95) for x in (-.3, .02)]; pelte(k, (.3, .47, .08), .12)
        else: [k.cyl(GOLD, (x, .32, z), .05, .03 + .02 * i, 7) for i, (x, z) in enumerate(((-.3, .1), (-.18, .16), (-.2, .05), (-.05, .12)))]; k.rod(BRO, (.25, .32, .1), (.25, .66, .1), .014, 4); k.rod(BRO, (.1, .64, .1), (.4, .64, .1), .01, 4); [lat(k, [(.0, .45), (.06, .48)], BRO2, 6, (x, 0, .1), cap=False) for x in (.1, .4)]
        lt(k, (.05, 0, -.13), 0, (PUR, 0x3f6f5a, 0x8a3a3a, 0x35557a, BL)[art], .98)
def ziege(k, p, ry=0, c=0xe2d8c8, s=.6): nag(k, p, ry, c, s, False, 0x8a7a64, 'pony')
def pferch(k, P, h=.34):
    """Koppelzaun durch die Punkte P (x, z)"""
    for (a, b), (c, d) in zip(P, P[1:]):
        n = max(1, round(math.dist((a, b), (c, d)) / .5)); [k.rod(HO2, (a + (c - a) * i / n, 0, b + (d - b) * i / n), (a + (c - a) * i / n, h + .06, b + (d - b) * i / n), .032, 5) for i in range(n + 1)]; [k.rod(HO, (a, y, b), (c, y, d), .022, 4) for y in (h * .5, h)]
def puppe(k, p, ry=0):
    with k.at(p, ry): k.rod(HO2, (0, 0, 0), (0, .42, 0), .035, 5); lat(k, [(.08, .3), (.13, .42), (.1, .56), (.05, .6)], [0xd2ae58, 0xc09c48, 0xd2ae58], 7); k.ball(0xd2ae58, (0, .68, 0), .07, 0); helm(k, (0, .67, 0), .95); pelte(k, (-.02, .43, .12), .13, 0, T, 0)
def ziel(k, p, ry=0, s=1.):
    with k.at(p, ry, s): [k.beam(HO2, (e * .16, 0, .06), (0, .72, -.02), .05, .05, 0) for e in (1, -1)]; k.beam(HO2, (0, 0, -.3), (0, .7, -.04), .05, .05, 0); rng(k, 0xd2ae58, (0, .5, .03), .24, .06, 12); [disc(k, c, (0, .5, .094 + i * .006), .24 * q, 12) for i, (c, q) in enumerate(((T, .86), (MA, .58), (GOLD, .28)))]; arrows_(k)
def arrows_(k): [k.rod(HO, (x, y, .1), (x * 1.2, y + .07, .34), .012, 3) for x, y in ((.05, .55), (-.08, .46))]
def ross(k, p, ry=0, c=0x7a4a2c, s=1.):
    nag(k, p, ry, c, s, True)
def katapult(k, p, ry=0, s=1.):
    """Torsionsgeschütz: Spannrahmen mit Sehnenbündeln, Pfeillade auf Dreibock"""
    with k.at(p, ry, s):
        [k.beam(HO2, a, (0, .42, .02), .06, .06, 0) for a in ((.3, 0, .22), (-.3, 0, .22), (0, 0, -.42))]; k.beam(HO, (0, .42, -.55), (0, .56, .5), .1, .08, 0); bx(k, BRO, (0, .545, .1), (.05, .02, .9), (-.13, 0, 0))
        with k.at((0, .4, .42)): [bx(k, HO2, (0, y, 0), (.66, .06, .14)) for y in (0, .3)]; [bx(k, HO2, (x, .05, 0), (.05, .26, .1)) for x in (-.31, -.1, .1, .31)]; [k.rod(0xd8c49a, (e * .2, .03, 0), (e * .2, .35, 0), .05, 7) for e in (1, -1)]; [k.cyl(BRO2, (e * .2, y, 0), .062, .03, 8) for e in (1, -1) for y in (.35, -.02)]; [k.rod(HO, (e * .2, .19, 0), (e * .55, .2, -.2), .025, 5, .7) for e in (1, -1)]; bx(k, T, (0, .1, .075), (.17, .17, .015))
        [k.rod(MA, (e * .55, .6, .22), (0, .52, -.35), .007, 3) for e in (1, -1)]; k.rod(HO, (0, .54, -.35), (0, .66, .55), .014, 4); k.cone(STEEL, (0, .655, .53), .028, .12, 4, (PI / 2 - .13, 0, 0))
def helepolis(k, p, s=1., ry=0, fertig=True):
    """Städtebezwinger: rollender Turm auf vier Rädern, schmal zulaufend, Läden und Zinnen"""
    with k.at(p, ry, s):
        [rad(k, (e * .5, .2, z), .2, 0, 0, HOD, .08, HO) for e in (1, -1) for z in (.33, -.33)]; bx(k, HO2, (0, .2, 0), (.92, .08, .96)); y = .28; E = ((.8, .56), (.68, .5), (.57, .46)); m = 3 if fertig else 2
        for i, (w, h) in enumerate(E[:m]): stumpf(k, HO if i % 2 == 0 else 0xa8794a, (0, y, 0), w, w, w * .93, w * .93, h); [bx(k, T if q % 2 else BRO, (0, y + h * (.08 + q * .3), w * .48), (w * .8, .1, .03)) for q in range(2)]; [bx(k, HO2, (x * w * .47, y, z * w * .47), (.07, h, .07)) for x in (1, -1) for z in (1, -1)]; bx(k, HO2, (0, y + h - .02, 0), (w * 1.02, .05, w * 1.02)); [qd(k, DU, (x * w * .2, y + h * .66, w * .476), (.12, .12)) for x in (1, -1)]; [_dunkel(k, e, w * .478, y + h * .55) for e in (1, 2, 3)]; y += h
        if fertig: zinnen(k, .56, .56, y + .02, .15, c=HO, kap=(T, BRO))
        else: [k.beam(HO, (x * .3, y, z * .3), (x * .27, y + .55, z * .27), .06, .06, 0) for x in (1, -1) for z in (1, -1)]; [bx(k, HO2, (0, y + .5, z * .27), (.6, .05, .06)) for z in (1, -1)]; [bx(k, HO2, (x * .27, y + .5, 0), (.06, .05, .5)) for x in (1, -1)]
def _dunkel(k, e, o, y):
    with k.at((0, 0, 0), e * PI / 2): qd(k, DU, (0, y, o), (.13, .13)); bx(k, T, (0, y + .15, o), (.2, .07, .03))
def rolle(k, p, l=.3, ry=0, c=0xf0e2bc): 
    with k.at(p, ry): k.rod(c, (-l / 2, .03, 0), (l / 2, .03, 0), .03, 6); k.rod(T, (-.03, .03, 0), (.03, .03, 0), .033, 6, m='t')
# ====================================================================== Haupthallen (4 × 4)
def hall_0_38(k):                                                       # Lager: Königshof im Hochland: Feldsteinhalle mit Säulenvorbau aus Rundholz, Ziegenpferch, Pfahlwall, Ahnenhügel
    bod(k, 5.85, 5.85, GND); hochland(k, (-.4, 0, -1.45), 3.1, .85, 1.7, 0, 0, (-1.05, 1.05), .85, mb(.12), .55)
    with k.at((-.4, 0, -.45)): [k.rod(HO, (x, .06, .42), (x, 1.02, .42), .07, 6, .85) for x in (-.8, -.28, .28, .8)]; bx(k, HO2, (0, 1.02, .42), (1.95, .1, .12)); rf(k, SCHI, (0, 1.12, .12), .95, 1.8, .55, .12, PI / 2, 3, .24, mb(.2), HO2, .1); gie(k, (0, 1.12, .48), 1.75, .52, 0, BL, .1); stern(k, (0, 1.3, .484), .19); bx(k, FE2, (0, 0, .25), (2.1, .06, .6)); palmette(k, (0, 1.78, .72), .2)
    hochland(k, (-2.1, 0, .75), 1.35, .62, 1.0, PI / 2, 0, (), .5, mb(.16)); huegel(k, (2.0, 0, -1.65), .82, .72)
    with k.at((2.0, 0, -.92)): bx(k, QU, (0, 0, 0), (.62, .56, .2)); bx(k, MA, (0, .56, 0), (.7, .06, .26)); qd(k, HOD, (0, 0, .105), (.28, .42)); gie(k, (0, .62, .06), .66, .2, 0, BL, .12); stern(k, (0, .69, .064), .065, 0, GOLD, 8)
    pferch(k, ((1.25, .1), (2.6, .1), (2.6, 1.35), (1.25, 1.35), (1.25, .75))); ziege(k, (1.75, 0, .55), .6); ziege(k, (2.2, 0, .9), -1.8, 0xb09878); ziege(k, (1.7, 0, 1.05), 2.4, 0x6a5444, .5)
    for a, b in (((-2.75, 2.6), (-.9, 2.6)), ((.9, 2.6), (2.75, 2.6))):
        n = 7; [k.rod(mix(HO, HO2, k.R()), (a[0] + (b[0] - a[0]) * i / n, 0, 2.6), (a[0] + (b[0] - a[0]) * i / n, .56 + k.R(0, .08), 2.6), .065, 5, .7) for i in range(n + 1)]; bx(k, HO2, ((a[0] + b[0]) / 2, .36, 2.66), (abs(b[0] - a[0]), .05, .05)); [pelte(k, ((a[0] + b[0]) / 2 + e * .5, .32, 2.7), .17, 0, T, 0) for e in (1, -1)]
    for e in (1, -1): stein(k, (e * .72, 0, 2.58), .4, .85, .4, n=6); bx(k, HO2, (e * .72, .85, 2.58), (.5, .06, .5)); feuer(k, (e * .72, .9, 2.58), .6)
    [pin(k, (x, 0, z), s) for x, z, s in ((-2.5, -2.3, 1.1), (1.1, -2.45, .95), (-2.55, 2.1, .8))]; sarissen(k, (1.35, 0, -.45), -.5, 5, 1.55); [amph(k, (x, 0, z), 1.) for x, z in ((-1.5, .1), (-1.68, -.02))]; feuerstelle(k, (-.35, 0, 1.15)); lt(k, (-.75, 0, 1.35), 1.2, 0x7a5a3a); lt(k, (.05, 0, 1.45), -1.8); lt(k, (.45, 0, .55), 0, T, 1., 'helm'); [fahne(k, (x, 0, .2), 1.9) for x in (-1.6, .8)]; k.mark('spots', (0, 0, 2.2), PI)
def hall_1_38(k):                                                       # Dorf: Palast von Aigai: Terrasse, Säulenvorhalle, zweistöckiger Mitteltrakt, Rundsaal, Wandelhalle
    bod(k, 5.85, 5.85, GND); terrasse(k, (0, 0, -1.2), 5.2, 2.6, .36); stu(k, (0, 0, .1), 1.7, 4, .15, .09, MA)
    with k.at((0, .36, -1.2)):
        haus(k, (0, 0, -.3), 2.5, 1.5, 1.5, 0, PZ, 0, (), 'x', .62, zb(.3, .09), tor=False, tw=.32, seit=False, hint=False); [fenster(k, (x, .98, .45), .19, .28) for x in (-.95, .95)]; [fenster(k, (x, y, -1.05), .18, .28, PI) for x in (-.8, 0, .8) for y in (.42, .98)]; front(k, (0, 0, .45), 1.75, .88, 4, .72, .46, 1); tuer(k, (0, .09, .45), .46, .72); tholos(k, (-1.75, 0, -.2), .62, .8, 8, 1, .5); stoa(k, (1.92, 0, -.25), 1.2, 1.25, .84, 4, 0, 1, mb(.2))
    pfl(k, (0, 0, 1.7), 1.5, 1.9, MA2, MA3, .34); [reiter(k, (1.55, 0, 1.35), -.35, .95)]; mosaik(k, (-1.55, 0, 1.45), 1.35, 1.1); [feuer(k, (e * 1.02, 0, .95), .95) for e in (1, -1)]; [zyp(k, (x, 0, z), s) for x, z, s in ((-2.6, .55, 1.15), (2.6, .55, 1.1), (2.55, 2.3, .95))]; [oliv(k, (x, 0, z), s) for x, z, s in ((-2.45, 2.3, .85),)]; lt(k, (-.45, 0, 1.75), .3, PUR); lt(k, (.4, 0, 2.05), -.5); [lt(k, (e * .62, .36, .0), 0, T, 1., 'helm') for e in (1, -1)]; [fahne(k, (e * 2.4, .36, .0), 1.75) for e in (1, -1)]; heck(k, (-2.35, .8), (-.95, .8)); k.mark('spots', (0, 0, 2.55), PI)
def hall_2_38(k):                                                       # Stadt: Königsburg: Thronsaal mit großem Sterngiebel, Rundbau, zweistöckige Wandelhallen, Mosaikhof, Reiterstandbild
    bod(k, 5.9, 5.9, GND); terrasse(k, (0, 0, -.85), 5.6, 3.7, .4); stu(k, (0, 0, 1.0), 1.5, 4, .15, .1, MA); pfl(k, (0, 0, 2.2), 2.9, 1.1, MA2, MA3, .4)
    with k.at((0, .4, -.85)):
        haus(k, (0, 0, -.72), 2.3, 1.62, 1.95, 0, PZ, 0, (), 'z', .74, zb(.28, .1), tor=False, zier=.27, tw=.34, seit=False, hint=False, st=True, rows=3); [fenster(k, (x, y, -1.7), .19, .3, PI) for x in (-.7, 0, .7) for y in (.42, 1.02)]; front(k, (0, 0, .25), 2.2, 1.2, 6, .62, .66, 1, 0, .078, zb(.28, .1), 2, .3, .27); tuer(k, (0, .09, .25), .5, .82, 0, HO2, True); [tafel(k, (e * .72, .62, .26), .17) for e in (1, -1)]
        for e in (1, -1): stoa(k, (e * 1.98, 0, -.49), 2.1, 1.15, .74, 6, -e * PI / 2, 2, mb(.13), zier=.17, sockel=1, tw=.36)
        for e in (1, -1): turm(k, (e * 2.25, 0, 1.18), .82, 1.55, None, 0, 'zelt', True, .5)
        for e in (1, -1): mauer(k, *(((-1.84, 1.62), (-.8, 1.62)) if e < 0 else ((.8, 1.62), (1.84, 1.62))), .32, .18, False); [palmette(k, (e * x, .4, 1.62), .15) for x in (.95, 1.35, 1.72)]
        mosaik(k, (0, 0, 1.14), 1.35, .6, y=.012)
    reiter(k, (0, 0, 2.3), 0, .92); [feuer(k, (e * .95, 0, 1.55), 1.) for e in (1, -1)]; [zyp(k, (e * x, 0, z), s) for e in (1, -1) for x, z, s in ((2.68, 2.62, .95), (1.98, 1.3, .8))]; [krater(k, (e * 1.45, 0, 1.4), .95) for e in (1, -1)]; [lt(k, (e * .62, 0, 2.45), -e * .3, c, 1., a) for e, c, a in ((1, PUR, 'hut'), (-1, BL, 'haar'))]; [lt(k, (e * 1.6, 0, 2.05), 0, T, 1., 'helm') for e in (1, -1)]; [fahne(k, (e * 2.45, 0, 2.15), 1.9) for e in (1, -1)]; k.mark('spots', (.75, 0, 2.75), PI)
# ====================================================================== Wohnhäuser (2 × 2)
def ofen(k, p, s=1.):
    with k.at(p, 0, s): lat(k, [(.24, 0), (.24, .16), (.16, .34), (.08, .4)], [FE2, 0xb98a62, 0xc99a70], 9, cap=DU); k.ball(EMBER, (0, .09, .2), .07, 0, m='g'); k.mark('smoke', (0, .45, 0))
def fhome_38_0(k):                                                      # a: Hirtenhaus: Feldstein, Schindeldach, Ziegen
    bod(k, 2.85, 2.85, GND); hochland(k, (-.2, 0, -.55), 1.75, .74, 1.15, 0, .2, (-.45,), .58); pferch(k, ((.3, .95), (1.25, .95), (1.25, .2))); ziege(k, (.85, 0, .55), .5); ziege(k, (.4, 0, .72), 2.2, 0x9a8468, .5); ofen(k, (-.95, 0, .65)); [amph(k, (x, 0, z), .9) for x, z in ((-.55, .4), (-.42, .3))]; fahne(k, (-1.2, 0, .2), 1.3)
def fhome_38_0_b(k):                                                    # b: Holzhaus auf Steinsockel, Vordach, Brennholz
    bod(k, 2.85, 2.85, GND); hochland(k, (.15, 0, -.5), 1.45, .5, 1.05, 0, -.3, (), .55, mb(.15), .46); stp(k, (-.95, 0, -.55), 3, 4, .85, .08, PI / 2, 0x8a6a4a, HO); [k.rod(HO2, (x, 0, .95), (x, .62, .95), .035, 5) for x in (.25, 1.05)]; pf(k, SCHI, (.65, .62, .62), .85, .62, .16, .06, 0, 2, .22, None, HO2); bx(k, HO2, (.65, 0, .6), (.6, .26, .3)); [korb(k, (x, .26, .6), .8, c) for x, c in ((.5, 0x8a9a3a), (.8, 0xc8482e))]; lt(k, (-.35, 0, .75), .4, 0x7a5a3a); fahne(k, (-1.15, 0, .85), 1.3)
def fhome_38_0_c(k):                                                    # c: Winzerhof: niedriges Steinhaus, Weinlaube
    bod(k, 2.85, 2.85, GND); hochland(k, (.35, 0, -.6), 1.5, .7, 1.0, 0, .25, (-.4,), .52); rebe(k, (-.6, 0, .6), 1.05, .75, .72); [amph(k, (x, 0, .55), 1.) for x in (-.85, -.68)]; lat(k, [(.2, 0), (.22, .22), (.17, .22), (.16, .16)], [HO, HO2, HO2], 9, (.75, 0, .7), cap=0x5a1f3a); lt(k, (.3, 0, .75), .9); fahne(k, (1.2, 0, .1), 1.3)
def fhome_38_1(k):                                                      # a: Stuckhaus mit Pfeilervorhalle (Prostas) und Hofmauer
    bod(k, 2.9, 2.9, GND); haus(k, (-.1, 0, -.55), 2.1, .98, 1.15, 0, PZ, 0, (-.72, .72), 'x', .46); [saule(k, (-.1 + e * .42, .05, .42), .72, .055, n=6) for e in (1, -1)]; bx(k, MA2, (-.1, 0, .3), (1.15, .05, .45)); bx(k, MA, (-.1, .77, .27), (1.1, .07, .5), ohne=()); bx(k, T, (-.1, .79, .53), (1.12, .05, .03)); stein(k, (-1.2, 0, .85), .16, .34, .9, 0, 5); amph(k, (.75, 0, .35), 1.); oliv(k, (1.0, 0, .95), .72); mosaik(k, (-.1, 0, .92), .85, .55, 0, False); fahne(k, (-1.2, 0, .2), 1.4)
def fhome_38_1_b(k):                                                    # b: Haus der Weberin: Giebel vorn, Tuchleine, Purpurkübel
    bod(k, 2.9, 2.9, GND); haus(k, (-.4, 0, -.45), 1.4, 1.05, 1.5, 0, PZ2, 0, (), 'z', .5, zone=BL); haus(k, (.75, 0, -.65), .95, .7, .95, 0, PZ, .0, (), 'x', .34, zier=0, seit=False, t=(.28, .5)); [k.rod(HO2, (x, 0, .55), (x, .82, .55), .025, 4) for x in (.5, 1.25)]; k.rod(HO, (.45, .8, .55), (1.3, .8, .55), .017, 4); [tuch(k, (x, .79, .53), .34, .56, 0, c, c2, 4) for x, c, c2 in ((.68, T, MA), (1.06, PUR, GOLD))]; [lat(k, [(.13, 0), (.16, .2)], TERRA, 8, (x, 0, .98), cap=c) for x, c in ((.15, PUR), (.52, BL))]; lt(k, (-.25, 0, .85), .8, KRA, 1., 'haar'); fahne(k, (-1.2, 0, .85), 1.4)
def fhome_38_1_c(k):                                                    # c: Haus des Veteranen: Obergeschoss über Eck, Pelte an der Wand
    bod(k, 2.9, 2.9, GND); haus(k, (.2, 0, -.6), 1.9, .85, 1.05, 0, PZ, -.3, (.45,), 'x', .4); haus(k, (-.85, 0, -.25), .85, 1.45, 1.1, 0, PZ2, 0, (), 'z', .34, zone=PUR, tor=False, zier=.14); pelte(k, (-.85, .78, .31), .19, 0, T, 0); sarissen(k, (.85, 0, .35), 0, 4, 1.35, .5); lt(k, (.1, 0, .7), .2, 0x7a5a3a); heck(k, (-1.25, .85), (-.35, .85)); amph(k, (1.2, 0, .8), 1.); fahne(k, (1.2, 0, 1.0), 1.4)
def fhome_38_2(k):                                                      # a: Stadthaus: zwei Geschosse, Vorhalle mit Sterngiebel
    bod(k, 2.95, 2.95, GND); haus(k, (0, 0, -.6), 2.15, 1.42, 1.25, 0, PZ, 0, (), 'x', .5, zb(.3, .09), tor=False, hint=False, seit=False); [fenster(k, (x, y, .025), .17, .26) for x in (-.8, .8) for y in (.38, .88)]; [fenster(k, (x, y, -1.225), .17, .26, PI) for x in (-.6, .6) for y in (.38, .88)]; [_an(k, e * PI / 2, 1.075, .0, .85, True) for e in (1, -1)]; bx(k, T, (0, .74, -.6), (2.19, .06, 1.29)); front(k, (0, 0, .02), .95, .72, 3 - 1, .5, .32, 1, 0, .065, mb(.2), 2, .15); tuer(k, (0, .09, .02), .32, .56); mosaik(k, (0, 0, .98), 1.0, .5, 0, False); [zyp(k, (e * 1.15, 0, .75), .72) for e in (1, -1)]; fahne(k, (-.8, 0, 1.2), 1.4)
def fhome_38_2_b(k):                                                    # b: Haus mit Säulenhof (Peristyl): vier Flügel um ein Mosaik
    bod(k, 2.95, 2.95, GND); haus(k, (0, 0, -.85), 2.4, 1.3, .8, 0, PZ, 0, (-.75, 0, .75), 'x', .36, zb(.3, .09), tor=False, tw=.32); haus(k, (0, 0, .95), 2.4, .82, .5, 0, PZ2, 0, (-.75, .75), 'x', .26, mb(.16), hint=False, seit=False, zier=.12, rows=2, tw=.32, over=.08, st=False, gz=True)
    for e in (1, -1): bx(k, PZ, (e * 1.1, 0, .1), (.2, .7, 1.25)); zp(k, (e * .98, .78, .1), 1.2, .45, .12, .05, -e * PI / 2, 1, .3, mb(.2), SDA, None); [saule(k, (e * .74, .04, z), .7, .045, n=6) for z in (-.3, .12, .54)]
    mosaik(k, (0, 0, .12), 1.2, 1.0, y=.056); krater(k, (.0, .06, -.32), .5); fahne(k, (1.25, 0, 1.3), 1.4)
def fhome_38_2_c(k):                                                    # c: Haus des Gefährten: Eckturm, Halle, Ross im Hof
    bod(k, 2.95, 2.95, GND); haus(k, (.3, 0, -.65), 1.95, 1.05, 1.1, 0, PZ, .1, (-.45, .65), 'x', .46); turm(k, (-.95, 0, -.5), .8, 1.72, None, 0, 'zelt', True, .42, 1); ross(k, (.55, 0, .75), 1.1, 0x4a3024, .85); lt(k, (.05, 0, .75), .8, 0x35557a); pferch(k, ((.0, 1.25), (1.25, 1.25), (1.25, .35))); [pithos(k, (x, 0, z), .75) for x, z in ((-1.2, .25), (-.85, .25))]; zyp(k, (-1.15, 0, .85), .75); fahne(k, (-.55, 0, 1.2), 1.4)
# ====================================================================== Volksbau: Palast von Pella
def uniq_38(k):                                                         # Säulenhof mit Löwenmosaik, Torbau mit großem Sterngiebel, zweistöckiger Königstrakt
    bod(k, 4.45, 4.45, GND, 22); terrasse(k, (0, 0, -.25), 4.2, 3.7, .24); Y = .24
    with k.at((0, Y, -.25)):
        haus(k, (0, 0, -1.4), 4.05, 1.52, .8, 0, PZ, 0, (), 'x', .42, zb(.33, .07), tor=False, tw=.34, seit=False, hint=False, zier=.22); [fenster(k, (x, .98, -1.0), .17, .28) for x in (-1.6, -.95, -.32, .32, .95, 1.6)]; [fenster(k, (x, y, -1.8), .17, .28, PI) for x in (-1.5, -.5, .5, 1.5) for y in (.4, .96)]; bx(k, T, (0, .8, -1.4), (4.09, .06, .84)); tuer(k, (0, 0, -1.0), .4, .66)
        for e in (1, -1):                                               # Seitenflügel mit Pultdach zum Hof
            bx(k, PZ, (e * 1.82, 0, .12), (.42, .92, 2.3)); bx(k, KRA, (e * 1.82, 0, .12), (.445, .24, 2.32)); bx(k, MA, (e * 1.82, .235, .12), (.465, .03, 2.34)); [_an(k, e * PI / 2, 2.03, -e * z, .4, True) for z in (-.7, .1, .9)]; bx(k, BL, (e * 1.82, .92, .12), (.45, .12, 2.33)); zp(k, (e * 1.6, 1.0, .12), 2.24, .86, .2, .05, -e * PI / 2, 2, .32, mb(.12), SDA, None); [saule(k, (e * 1.2, .02, z), .93, .055, n=6) for z in (-.72, -.24, .24, .72)]
        bx(k, MA, (0, .94, -.86), (2.5, .07, .12), ohne=()); [saule(k, (x, .02, -.86), .93, .055, n=6) for x in (-.72, -.24, .24, .72)]; bx(k, T, (0, .95, -.79), (2.5, .05, .03)); zp(k, (0, 1.0, -.9), 2.45, .22, .12, .05, 0, 1, .32, None, SDA, None)
        with k.at((0, 0, -.02)):                                        # Mosaik der Löwenjagd
            for i, (q, c) in enumerate(((0, MA), (.06, 0x3a3844), (.13, KRA), (.18, 0x46424e))): qz(k, c, (0, .012 + i * .005, 0), (2.1 - 2 * q, 1.4 - 2 * q))
            loewenjagd(k, (-.3, .03, .28), 1.05, 0, MA, 0xd9a040, True)
            with k.at((.62, .03, .3), 0, .8, -PI / 2): k.add([(x, y, .012) for x, y in ((-.12, .0), (-.02, 0), (.02, .3), (.1, 0), (.2, 0), (.1, .42), (.12, .62), (.3, .76), (.27, .82), (.06, .72), (-.0, .84), (-.08, .72), (-.3, .62), (-.28, .56), (-.07, .58), (-.06, .4))], [tuple(range(16))], MA, jit=0); k.add([(-.55, .62, .02), (.42, .78, .02), (.42, .81, .02), (-.55, .65, .02)], [(0, 1, 2, 3)], GOLD, jit=0)
        with k.at((0, 0, 1.55)):                                        # Vorderflügel und Torbau
            for e in (1, -1): haus(k, (e * 1.42, 0, 0), 1.25, .98, .62, 0, PZ, 0, (-.3, .3), 'x', .3, mb(.2), tor=False, seit=False, hint=False, zier=.0, rows=2, tw=.32, over=.09, st=False); [fenster(k, (e * 1.42 + x, .4, -.31), .15, .24, PI) for x in (-.3, .3)]
            haus(k, (0, 0, -.02), 1.5, 1.12, .7, 0, PZ, 0, (), 'z', .46, zb(.28, .1), tor=False, zier=.24, seit=False, hint=False, tw=.32); tuer(k, (0, 0, -.37), .5, .72, PI); front(k, (0, 0, .32), 1.42, .82, 4, .4, .44, 1, 0, .075, zb(.28, .1), 1, .24, .21); tuer(k, (0, .09, .32), .5, .64, 0, HO2)
    stu(k, (0, 0, 1.62), 1.7, 2, .15, .1, MA); [feuer(k, (e * 1.1, 0, 2.0), .8) for e in (1, -1)]; [zyp(k, (e * 1.95, 0, 1.95), .8) for e in (1, -1)]; [lt(k, (e * .62, 0, 2.05), 0, T, 1., 'helm') for e in (1, -1)]; [fahne(k, (e * 1.55, 0, 2.05), 1.8) for e in (1, -1)]; k.mark('spots', (0, 0, 2.1), PI)
# ====================================================================== Höfe (3 × 3)
def n38_barracks_0(k):                                                  # Aufgebot der Hirten: Langhaus im Hochland, Lanzengestelle, Übungsplatz
    bod(k, 4.45, 4.45, GND); hochland(k, (-.35, 0, -1.4), 3.2, .85, 1.2, 0, 0, (-1.1, -.6, .6, 1.1), .62, zb(.3, .08)); hochland(k, (1.6, 0, -.55), 1.35, .58, .9, -PI / 2, 0, (), .42, mb(.17)); sand(k, (-.3, 0, .75), 2.6, 1.6); sarissen(k, (-1.75, 0, .35), PI / 2, 6, 1.75, .85); sarissen(k, (-1.75, 0, 1.4), PI / 2, 5, 1.75, .7); [puppe(k, (x, 0, .4), r) for x, r in ((-.75, .2), (.35, -.2))]; [lt(k, (x, 0, 1.15), PI, T, 1., 'helm') for x in (-.75, .35)]; [pelte(k, (x, .22, -.68), .17) for x in (-1.6, -1.2, .75)]; pin(k, (1.8, 0, 1.6), .85); [fahne(k, (e * 1.85 - .0, 0, 1.95 if e < 0 else .55), 1.6) for e in (1, -1)]; k.mark('spots', (0, 0, 1.75), PI)
def n38_barracks_1(k):                                                  # Quartier der Phalanx: Torbau mit Sterngiebel, Wandelhallen im Hufeisen, Übungshof
    bod(k, 4.45, 4.45, GND); haus(k, (0, 0, -1.45), 1.7, 1.45, 1.25, 0, PZ, 0, (), 'z', .6, zb(.28, .1), tor=False, zier=.25, hint=False); [fenster(k, (x, y, -2.075), .17, .26, PI) for x in (-.45, .45) for y in (.4, .9)]; front(k, (0, 0, -.83), 1.6, .95, 4, .45, .5, 1, 0, .07, zb(.28, .1), 1, .22); tuer(k, (0, .09, -.83), .46, .7)
    for e in (1, -1): turm(k, (e * 1.36, 0, -1.5), .92, 1.75, None, 0, 'zelt', True, .5); stoa(k, (e * 1.72, 0, -.1), 1.6, .85, .72, 5, -e * PI / 2, 1, mb(.17), zier=.13, tw=.34)
    sand(k, (0, 0, .85), 2.2, 1.7); [puppe(k, (x, 0, .55), 0) for x in (-.6, 0, .6)]; [lt(k, (x, 0, 1.4), PI, T, 1., 'helm') for x in (-.6, 0, .6)]; [sarissen(k, (e * 1.65, 0, 1.3), PI / 2, 6, 1.8, .8) for e in (1, -1)]; [fahne(k, (e * 1.65, 0, 1.95), 1.8) for e in (1, -1)]; k.mark('spots', (0, 0, 1.95), PI)
def n38_range_0(k):                                                     # Schießbahn der Agrianer: Scheiben vor dem Strohwall, Hütte, Wurfspeere
    bod(k, 4.45, 4.45, GND); hochland(k, (-1.3, 0, -1.4), 1.55, .72, 1.1, 0, 0, (-.45,), .55, mb(.15)); [bx(k, mix(STRAW, STRAW2, k.R()), (-.05 + i * .42, 0, -1.7), (.4, .5, .36)) for i in range(5)]; [bx(k, mix(STRAW, STRAW2, k.R()), (.16 + i * .42, .5, -1.7), (.4, .4, .32)) for i in range(4)]; [ziel(k, (x, 0, -1.15), 0, 1.05) for x in (0, .75, 1.5)]
    segel(k, (-1.35, 0, .35), 1.25, .85, .85); bx(k, HO, (-1.35, .0, .2), (1.0, .3, .3)); [k.rod(HO2, (-1.75 + i * .12, .33, .1), (-1.7 + i * .12, .33, .45), .014, 4) for i in range(6)]; stand_(k, (-1.9, 0, 1.3), PI / 2, .8, 'bow', 4, HO2); stand_(k, (1.85, 0, .7), -PI / 2, .8, 'spear', 5, HO2); [lt(k, (x, 0, .9), PI, c) for x, c in ((0, T), (.75, 0x7a5a3a), (1.45, T))]; pin(k, (1.9, 0, 1.65), .8); [fahne(k, (e * 1.9, 0, 1.95 if e < 0 else -.2), 1.6) for e in (1, -1)]; k.mark('spots', (.3, 0, 1.6), PI)
def n38_range_1(k):                                                     # Schule der Schützen: lange zweistöckige Halle, Tonnenbau für das Rüstzeug, Bahnen
    bod(k, 4.45, 4.45, GND); stoa(k, (-.55, 0, -1.45), 3.0, 1.1, .78, 7, 0, 2, zb(.3, .08), tw=.34); haus(k, (1.6, 0, -1.4), 1.1, .85, 1.35, 0, PZ2, 0, (), '-', hint=False, zone=BL, seit=False); tonne(k, (1.6, .86, -1.4), 1.1, 1.35, .5, own=(1, 3)); stern(k, (1.6, 1.1, -.72), .17); fenster(k, (1.6, .35, -2.075), .16, .24, PI); [ziel(k, (x, 0, -.35), 0, 1.) for x in (-1.6, -.8, 0, .8)]; pfl(k, (0, 0, 1.2), 3.6, .3, MA2, MA3, .36); [stand_(k, (e * 1.95, 0, .75), PI / 2, .8, a, 5, HO2) for e, a in ((1, 'bow'), (-1, 'spear'))]; [lt(k, (x, 0, 1.2), PI, c) for x, c in ((-1.2, T), (-.4, PUR), (.4, T))]; katapult(k, (1.35, 0, .55), PI, .85); [zyp(k, (e * 1.95, 0, 1.65), .75) for e in (1, -1)]; [fahne(k, (e * 1.6, 0, 1.95), 1.7) for e in (1, -1)]; k.mark('spots', (0, 0, 1.75), PI)
def n38_stable_0(k):                                                    # Koppel: offener Steinstall mit Schindeldach, thessalische Rosse
    bod(k, 4.45, 4.45, GND); stein(k, (-.45, 0, -1.55), 3.2, 1.0, .95, n=16); boxen(k, (-.45, 0, -1.075), 4, 3.0, .78, (0x7a4a2c, None, 0xc9b9a0, 0x3f2c24), HO2, HO); rf(k, SCHI, (-.45, 1.0, -1.45), 3.2, 1.25, .55, .16, 0, 4, .24, zb(.3, .08), HO2); [gie(k, (-.45 + e * 1.54, 1.0, -1.45), 1.2, .52, e * PI / 2, HO, .1) for e in (1, -1)]; [k.rod(HO2, (x, 0, -.72), (x, .97, -.72), .045, 5) for x in (-2.0, -1.22, -.45, .32, 1.1)]; [(qd_(k, GLOW, (x, .5, -2.04), .16, .17), bx(k, HO2, (x, .67, -2.03), (.26, .05, .06))) for x in (-1.3, -.45, .4)]
    pferch(k, ((-2.0, -.1), (-2.0, 1.75), (.9, 1.75), (.9, .8))); pferch(k, ((.9, .1), (.9, -.1), (.35, -.1))); ross(k, (-1.2, 0, .6), .9, 0x3f2c24, 1.05); ross(k, (.1, 0, .95), -1.2, 0xe4dccd, 1.05); haystack(k, (1.75, 0, -1.2), .8); trough(k, (-1.0, 0, 1.45), 0, .9, HO2); lt(k, (.55, 0, .3), -.8, 0x7a5a3a); lt(k, (1.4, 0, 1.2), .3); pin(k, (1.8, 0, .5), .85); [fahne(k, (1.75, 0, 1.85), 1.6), fahne(k, (1.55, 0, -.35), 1.6)]; k.mark('spots', (1.3, 0, 1.7), PI)
def n38_stable_1(k):                                                    # Marstall der Gefährten: Sterngiebel, Boxenflügel, Reiterstandbild
    bod(k, 4.45, 4.45, GND); haus(k, (0, 0, -1.4), 1.6, 1.55, 1.3, 0, PZ, 0, (), 'z', .6, zb(.28, .1), tor=False, zier=.25, hint=False); [fenster(k, (x, y, -2.05), .17, .26, PI) for x in (-.42, .42) for y in (.4, .95)]; tuer(k, (0, 0, -.75), .62, .85, 0, HO2, True); [roskopf(k, (e * .62, .98, -.68), GOLD, .9) for e in (1, -1)]
    for e in (1, -1):
        haus(k, (e * 1.5, 0, -1.4), 1.35, .95, 1.1, 0, PZ2, 0, (), 'x', .42, mb(.2), tor=False, seit=False, zier=.15); boxen(k, (e * 1.5, 0, -.85), 2, 1.25, .66, (0x3f2c24, 0xc9b9a0) if e > 0 else (0x8a5a34, 0x4a3024), HO2, HO)
        with k.at((e * 1.75, 0, .15), -e * PI / 2): haus(k, (0, 0, 0), 1.5, .85, .75, 0, PZ, 0, (), 'x', .34, mb(.18), tor=False, seit=False, zier=.13); boxen(k, (0, 0, .375), 2, 1.4, .6, (0xb58a5a, 0x2f2420), HO2, HO)
    sand(k, (0, 0, .6), 1.9, 2.0); reiter(k, (0, 0, .1), 0, .9); ross(k, (-.65, 0, 1.25), .7, 0x8a5a34, 1.05); ross(k, (.75, 0, 1.2), -.9, 0x2f2420, 1.05); lt(k, (-.2, 0, 1.45), -.6, 0x35557a); trough(k, (-1.6, 0, 1.45), PI / 2, .8, MA2); [fahne(k, (e * 1.85, 0, 1.85), 1.7) for e in (1, -1)]; k.mark('spots', (0, 0, 1.95), PI)
def n38_market_0(k):                                                    # Dorfmarkt: Stände, Brunnen, Weinkarren
    bod(k, 4.45, 4.45, GND); hochland(k, (-.1, 0, -1.55), 2.3, .74, .95, 0, 0, (-.7, .7), .5, zb(.3, .09)); [stand(k, p, a, r) for p, a, r in (((-1.4, 0, -.15), 2, .35), ((1.45, 0, -.2), 1, -.35), ((-1.35, 0, 1.2), 0, .5))]; lat(k, [(.36, 0), (.36, .26), (.27, .26), (.27, .14)], [MA2, MA, MA3], 10, (.25, 0, .3), cap=0x4f9fb4); [k.rod(HO2, (.25 + e * .32, .2, .3), (.25 + e * .32, .85, .3), .035, 5) for e in (1, -1)]; k.rod(HO, (-.12, .83, .3), (.62, .83, .3), .03, 5); k.rod(ROPE, (.25, .83, .3), (.25, .35, .3), .01, 3); karre(k, (1.35, 0, 1.3), .5, 'tuch', HO); ziege(k, (.55, 0, 1.4), 1.9); [amph(k, (x, 0, z), 1.) for x, z in ((1.85, .75), (1.95, .95))]; lt(k, (-.55, 0, .8), .8); lt(k, (.8, 0, .75), -.9, PUR); oliv(k, (1.85, 0, -1.6), .9); [fahne(k, (e * 1.9, 0, 1.9), 1.6) for e in (1, -1)]; k.mark('spots', (.1, 0, 1.7), PI)
def n38_market_1(k):                                                    # Agora von Pella: zweistöckige Halle über Eck, Rundbrunnen, Wechsler, Steintafeln
    bod(k, 4.45, 4.45, GND); stoa(k, (-.2, 0, -1.5), 3.9, 1.05, .8, 9, 0, 2, zb(.3, .07), laeden=(T, PUR, T, BL, T), tw=.36); stoa(k, (-1.68, 0, .3), 2.2, .85, .74, 6, PI / 2, 1, mb(.14), laeden=(T, KRA), tw=.36); pfl(k, (.35, 0, .55), 2.6, 2.4, MA2, tint(MA2, .9), .44); lat(k, [(.5, 0), (.5, .2), (.4, .2), (.4, .1)], [MA2, MA, MA3], 14, (.45, 0, .35), cap=0x4f9fb4); saule(k, (.45, .1, .35), .85, .07); lat(k, [(.05, .95), (.2, 1.02), (.21, 1.06)], BRO2, 9, (.45, 0, .35), cap=0x7cc4d8); [k.rod(0x9fd8e4, (.45 + math.cos(a) * .19, 1.03, .35 + math.sin(a) * .19), (.45 + math.cos(a) * .27, .16, .35 + math.sin(a) * .27), .012, 3) for a in (.5, 2.1, 3.7, 5.3)]
    stand(k, (1.75, 0, -.35), 4, -.5); stand(k, (1.7, 0, 1.0), 1, -.6); stand(k, (-.45, 0, 1.35), 3, .15); [ballen(k, (x, 0, z), 1.) for x, z in ((.45, 1.45), (.7, 1.3))]; amph(k, (.95, 0, 1.5), 1.); [lt(k, p, r, c) for p, r, c in (((-.35, 0, .35), .9, PUR), ((1.15, 0, .55), -.7, T), ((.35, 0, 1.0), .2, BL))]; [fahne(k, (e * 1.95, 0, 1.9), 1.7) for e in (1, -1)]; k.mark('spots', (.6, 0, 1.9), PI)
def n38_temple_0(k):                                                    # Haus der Heiler: Hügelbau mit bemalter Fassade, Kräuterbeete, Quellbecken
    bod(k, 4.45, 4.45, GND); huegel(k, (0, 0, -1.0), 1.35, 1.25, sz=.82); bx(k, QU, (0, 0, -.1), (1.6, .95, .7)); tonne(k, (0, .92, -.25), 1.5, .8, .42, own=(0,), rows=2); grabfront(k, (0, 0, .28), 1.65, 1.05, att=.36); [beet(k, (e * 1.45, 0, .9), .95, .5, 4, e * .2) for e in (1, -1)]; wasser(k, (0, 0, 1.55), 1.1, .5, rand=MA2); [krater(k, (e * .95, 0, .55), .85) for e in (1, -1)]; [oliv(k, (x, 0, z), .8) for x, z in ((1.75, -.6), (-1.75, -.55))]; kessel(k, (-1.4, 0, 1.7), .85); lt(k, (-.95, 0, 1.55), 1.2, MA, 1., 'haar'); lt(k, (.55, 0, 1.05), -.4); tafelheil(k, (1.15, 0, .35)); [fahne(k, (e * 1.9, 0, 1.85), 1.6) for e in (1, -1)]; k.mark('spots', (.2, 0, 1.95), PI)
def tafelheil(k, p, ry=0):
    """Schild des Heilerhauses am Pfosten"""
    with k.at(p, ry): k.rod(HO2, (0, 0, 0), (0, .95, 0), .035, 5); heil(k, (0, .95, .02), .17)
def n38_temple_1(k):                                                    # Heilstätte: Philippeion mit goldener Kapsel, Liegehalle, Wasserbecken
    bod(k, 4.45, 4.45, GND); tholos(k, (.35, 0, -.55), 1.12, 1.25, 12, 3, .8); stoa(k, (-1.62, 0, -.55), 2.7, .85, .78, 7, PI / 2, 1, zb(.3, .08), tw=.36); wasser(k, (.35, 0, 1.45), 1.5, .5, rand=MA); [beet(k, (x, 0, z), .85, .42, 4, r) for x, z, r in ((-1.45, 1.35, 0), (1.75, .95, PI / 2))]; tafelheil(k, (1.35, 0, .85)); [krater(k, (.35 + e * .62, 0, .95), .85) for e in (1, -1)]; lt(k, (-.45, 0, 1.1), .6, MA, 1., 'haar'); lt(k, (.35, 0, 1.0), .1, T, 1., 'haar'); [zyp(k, (x, 0, z), s) for x, z, s in ((1.95, -1.6, 1.1), (-.95, -1.95, 1.), (1.95, .1, .8))]; [fahne(k, (e * 1.9, 0, 1.9), 1.7) for e in (1, -1)]; k.mark('spots', (-.4, 0, 1.95), PI)
def n38_siege_0(k):                                                     # Belagerungshof: Tonnenhalle, Städtebezwinger im Bau, Torsionsgeschütze
    bod(k, 4.45, 4.45, GND); haus(k, (-1.0, 0, -1.4), 2.1, .85, 1.25, 0, PZ2, 0, (), '-', tor=False, zone=0, seit=False); tonne(k, (-1.0, .86, -1.4), 2.1, 1.25, .72, own=(1, 3), rows=5, n=10); stern(k, (-1.0, 1.2, -.765), .25)
    with k.at((-1.0, 0, -.775)): bx(k, MA, (0, 0, 0), (1.5, .68, .05)); qd(k, DU, (0, 0, .03), (1.32, .6)); bx(k, HO2, (0, .6, .02), (1.6, .07, .07)); [bx(k, HO2, (x, 0, .03), (.06, .6, .05)) for x in (-.66, 0, .66)]
    helepolis(k, (1.25, 0, -1.0), 1.22, 0, True); ladder(k, (.45, 0, -.35), (.72, 1.25, -.75)); katapult(k, (-1.15, 0, .45), .15, 1.15); katapult(k, (.35, 0, 1.0), -.25, 1.); [k.beam(HO, (-1.9 + i * .14, .06, 1.0), (-1.85 + i * .14, .06, 2.0), .09, .09, 0) for i in range(4)]; bx(k, HO2, (1.6, 0, .75), (.9, .32, .42)); [k.rod(HO, (1.25 + i * .1, .35, .6), (1.3 + i * .1, .35, .95), .014, 4) for i in range(5)]; rolle(k, (1.78, .32, .75), .24, .4); lt(k, (1.5, 0, 1.25), PI, PUR); lt(k, (-.55, 0, .95), -1.3); lt(k, (.75, 0, .2), 1., 0x7a5a3a); [fahne(k, (e * 1.9, 0, 1.9), 1.6) for e in (1, -1)]; k.mark('spots', (-.3, 0, 1.85), PI)
# ====================================================================== kleine Bauten
def n38_tower_0(k):                                                     # Ausguck: Feldsteinsockel, Holzstock, Schindeldach
    bod(k, 2.85, 2.85, GND); stein(k, (0, 0, -.2), 1.05, 1.0, 1.05, n=12); [k.rod(HO, (e * .42, 1.0, -.2 + z * .42), (e * .42, 1.95, -.2 + z * .42), .055, 5) for e in (1, -1) for z in (1, -1)]; bx(k, HO2, (0, 1.0, -.2), (1.3, .08, 1.3), ohne=()); [bx(k, HO, (0, 1.08, -.2 + e * .6), (1.28, .26, .05)) for e in (1, -1)]; [bx(k, HO, (e * .6, 1.08, -.2), (.05, .26, 1.16)) for e in (1, -1)]; pelte(k, (0, 1.2, .44), .17, 0, T, 0); [pelte(k, (e * .645, 1.2, -.2), .14, e * PI / 2, T, 0) for e in (1, -1)]; wf(k, SCHI, (0, 1.95, -.2), 1.0, 1.0, .6, .22, 0, 4, .22, lambda u, i, s: abs(u - .5) < .17, HO2); k.cone(GOLD, (0, 2.55, -.2), .05, .2, 6); ladder(k, (.35, 0, .85), (.35, 1.1, .5)); qd(k, HOD, (-.18, 0, .345), (.34, .56)); bx(k, HO, (-.18, .56, .35), (.46, .06, .06)); lt(k, (-.0, 1.08, -.2), 0, T, 1., 'helm'); pin(k, (-1.05, 0, -.85), .75); feuerstelle(k, (-.8, 0, .85), .9); fahne(k, (1.1, 0, .75), 1.5); k.mark('spots', (.2, 0, 1.25), PI)
def n38_tower_1(k):                                                     # Festungsturm: drei Geschosse, Fensterläden, Zeltdach, Signalbecken
    bod(k, 2.85, 2.85, GND); quader(k, (0, 0, -.15), 1.45, .7, 1.45); bx(k, MA, (0, .7, -.15), (1.55, .06, 1.55)); turm(k, (0, .72, -.15), 1.2, 2.0, None, 0, 'zelt', False, .7, 3); tuer(k, (0, 0, .575), .36, .55, 0, HO2); tafel(k, (0, 1.55, .455), .33);
    with k.at((0, 0, -.15)): [_an(k, r, .602, x, 1.35, False) for r, X in ((PI, (-.3, .3)), (PI / 2, (0,)), (-PI / 2, (0,))) for x in X]; [_an(k, r, .727, 0, .32, False) for r in (PI, PI / 2, -PI / 2)]
    [feuer(k, (e * .85, 0, .95), .85) for e in (1, -1)]; [fahne(k, (e * 1.15, 0, .55), 1.7) for e in (1, -1)]; zyp(k, (-1.15, 0, -.9), .85); [lt(k, (e * .42, 0, .95), 0, T, 1., 'helm') for e in (1, -1)]; k.mark('spots', (0, 0, 1.25), PI)
def n38_arms_0(k):                                                      # Waffenschmiede: Tonnenbau mit Esse, Lanzenspitzen, phrygische Helme, Schilde
    bod(k, 2.85, 2.85, GND); haus(k, (-.35, 0, -.65), 1.7, .85, 1.15, 0, PZ2, -.35, (), '-', hint=True, zone=BL, seit=False, t=(.36, .5)); tonne(k, (-.35, .86, -.65), 1.7, 1.15, .6, own=(1, 3)); stern(k, (-.35, 1.13, -.065), .2)
    with k.at((.95, 0, -.6)): quader(k, (0, 0, 0), .62, .7, .7, n=6); stumpf(k, QU2, (0, .7, 0), .5, .55, .28, .3, .95); bx(k, T, (0, 1.6, 0), (.36, .07, .38)); qd(k, EMBER, (0, .22, .356), (.34, .3), 'g'); bx(k, QU3, (0, .52, .34), (.5, .07, .1)); k.mark('fire', (0, .3, .42)); k.mark('smoke', (0, 1.7, 0))
    bx(k, HO2, (.45, 0, .5), (.2, .22, .2)); bx(k, IRON, (.45, .22, .5), (.3, .1, .13)); k.cone(IRON, (.6, .27, .5), .05, .14, 5, (0, 0, -PI / 2)); bx(k, HO, (-.75, 0, .45), (.85, .32, .3)); [helm(k, (x, .4, .45), .95) for x in (-1.02, -.75, -.48)]; pelte(k, (.18, .5, -.05), .19, 0, T, 0); sarissen(k, (-.75, 0, 1.05), 0, 6, 1.45, .8); lt(k, (.55, 0, .85), PI, 0x7a5a3a, 1., 'haar'); barrel(k, (1.15, 0, .3), .9); fahne(k, (1.15, 0, .95), 1.5); k.mark('spots', (.2, 0, 1.2), PI)
def n38_know_0(k):                                                      # Schule von Mieza: Felsgrotte der Nymphen, Säulenhalle, Lehrer unter der Platane, Schriftrollen
    bod(k, 2.85, 2.85, GND); [k.rock(mix(FE, QU2, k.R(.1, .8)), (x, 0, z), (w, h, d), 13) for x, z, w, h, d in ((-.95, -.95, .42, 1.15, .4), (-.35, -1.05, .5, 1.45, .36), (.35, -1.05, .48, 1.3, .36), (.98, -.9, .4, 1.0, .42))]; [k.blob(mix(LEAF, 0x8aa84a, k.R()), (x, y, z), (.2, .1, .16), 0, .15) for x, y, z in ((-.4, 1.42, -.95), (.4, 1.26, -.95), (-.95, 1.12, -.85), (.95, .98, -.8))]
    front(k, (0, 0, -.62), 1.45, .72, 4, .45, .4, 1, 0, .058, mb(.2), 2, .18); bx(k, PZ, (0, .09, -.64), (1.45, .82, .1)); [(qd(k, DU, (x, .09, -.585), (.26, .5)), bx(k, BL, (x, .59, -.575), (.32, .05, .03))) for x in (-.42, .42)]; [bx(k, HO2, (0, .12 + i * .16, -.57), (.36, .03, .1)) for i in range(3)]; [k.rod((0xf0e2bc, T, PUR)[(i + j) % 3], (-.13 + i * .066, .18 + j * .16, -.6), (-.13 + i * .066, .18 + j * .16, -.52), .028, 6, m='t' if (i + j) % 3 == 1 else 'v') for i in range(5) for j in range(2)]
    [bx(k, MA2, (x, 0, z), (.55, .16, .16), (0, r, 0)) for x, z, r in ((-.6, .75, .5), (.1, .95, 0), (.75, .7, -.6))]; lt(k, (.05, 0, .35), .1, PUR, 1.05, 'haar'); lt(k, (-.55, 0, .95), PI - .6, T, .9, 'haar'); lt(k, (.7, 0, .95), PI + .6, BL, .9, 'haar'); k.ball(BRO2, (.5, .5, .25), .13, 1); k.rod(HO2, (.5, 0, .25), (.5, .4, .25), .025, 5); k.tube(GOLD, [(.5 + math.cos(i / 8 * TAU) * .19, .5 + math.sin(i / 8 * TAU) * .19, .25) for i in range(9)], .011, 3); rolle(k, (-.6, .16, .75), .24, .5)
    with k.at((-1.05, 0, .2)): k.tube(0x9a8a72, [(0, 0, 0), (.05, .5, .02), (0, .95, 0)], [.1, .075, .05], 6); [k.ball(mix(0x6f9a44, 0x92b45a, k.R()), (math.cos(a) * q, y, math.sin(a) * q), (.32, .23, .32), 0, .13) for a, q, y in ((0, 0, 1.35), (.5, .27, 1.1), (2.6, .25, 1.12), (4.6, .26, 1.08))]
    fahne(k, (1.15, 0, 1.05), 1.5); k.mark('spots', (.0, 0, 1.25), PI)
def n38_castle_0(k):                                                    # Festung: Quadermauern, vier Ecktürme mit Zeltdach, Torhaus mit Säulengalerie, Burghof mit Hauptturm
    bod(k, 6.0, 6.0, GND, 24); W = 2.5
    for a, b in (((W, -W), (-W, -W)), ((-W, -W), (-W, W)), ((W, W), (W, -W)), ((-W, W), (-1.3, W)), ((1.3, W), (W, W))): mauer(k, a, b, 1.05, .4)
    [turm(k, (x, 0, z), .92, 2.0, None, 0, 'zelt', z > 0, .55) for x in (-W, W) for z in (-W, W)]
    with k.at((0, 0, W - .05)):                                          # Torhaus
        for e in (1, -1): turm(k, (e * 1.02, 0, 0), .78, 1.75, .8, 0, 'zinne', True)
        torbau(k, 1.3, .5, 1.5)
    haus(k, (-.55, 0, -1.15), 2.5, 1.25, 1.3, 0, PZ, 0, (-.95, .95), 'x', .5, zb(.3, .09), tor=False, tw=.36); front(k, (-.55, 0, -.5), 1.2, .82, 4, .42, .42, 1, 0, .062, mb(.2), 1, .2); tuer(k, (-.55, .09, -.5), .38, .62); turm(k, (1.35, 0, -1.15), 1.12, 2.65, None, 0, 'zelt', True, .65, 2)
    pfl(k, (0, 0, .95), 1.4, 2.4, MA2, MA3, .42); katapult(k, (-1.55, 0, .75), .2, 1.05); sarissen(k, (1.75, 0, .65), PI / 2, 7, 1.7, .95); pelte(k, (-1.95, .22, -.3), .18, PI / 2); [lt(k, (e * .45, 0, 1.7), 0, T, 1., 'helm') for e in (1, -1)]; feuer(k, (.8, 0, .3), .9); zyp(k, (-1.85, 0, 1.65), .8); fahne(k, (1.35, 3.25, -1.15), .9); k.mark('spots', (0, 0, 2.85), PI)
def torbau(k, w, d, h):
    """Tordurchgang mit Sturz, darüber Säulengalerie unter Sterngiebel"""
    for e in (1, -1): bx(k, QU, (e * (w / 2 - .1), 0, 0), (.2, h - .35, d)); bx(k, MA2, (e * (w / 2 - .22), h - .52, 0), (.12, .17, d))
    bx(k, QU, (0, h - .35, 0), (w, .35, d), ohne=()); bx(k, T, (0, h - .3, 0), (w - .02, .07, d + .04)); [tafel(k, (0, h - .1 - .06, e * (d / 2 + .005)), .13, 0 if e > 0 else PI, BL) for e in (1, -1)]; bx(k, MA, (0, h, 0), (w + .06, .06, d + .12), ohne=()); [saule(k, (x * (w / 2 - .1), h + .06, z * (d / 2 - .06)), .5, .045, n=6) for x in (-1, -.34, .34, 1) for z in (1, -1)]; bx(k, PZ, (0, h + .06, 0), (w - .3, .44, .08)); Y = h + .56; bx(k, MA, (0, Y, 0), (w + .06, .04, d + .04), ohne=()); bx(k, BL, (0, Y + .04, 0), (w, .1, d)); bx(k, MA, (0, Y + .14, 0), (w + .1, .04, d + .1), ohne=()); Y += .17; dach(k, (0, Y, 0), d, w, .38, .1, PI / 2, 2, .3, mb(.2), zier=.18, eo=.06); [giebelfeld(k, (0, Y, e * (d / 2 - .05)), w, .38, 0 if e > 0 else PI) for e in (1, -1)]
def n38_store_0(k):                                                     # Königlicher Speicher: zwei Tonnenhäuser, Pithoi, Kornkarren
    bod(k, 4.4, 2.9, GND)
    for x, w in ((-1.25, 1.55), (.45, 1.35)): haus(k, (x, 0, -.65), w, .82, 1.35, 0, PZ if x < 0 else PZ2, 0, (), '-', zone=KRA if x < 0 else BL, seit=False, t=(.42, .5)); tonne(k, (x, .83, -.65), w, 1.35, w * .4, own=(1, 3)); stern(k, (x, .83 + w * .18, .03), .16)
    [pithos(k, (x, 0, z), 1.05) for x, z in ((1.5, -.9), (1.95, -.85), (1.55, -.45), (1.95, -.4))]; [sck(k, (x, 0, z), 1.05) for x, z in ((-1.85, .4), (-1.65, .55), (-1.9, .7))]; karre(k, (1.3, 0, .6), .2, (0xd9b04a, 0xe3bf5c), HO); [amph(k, (x, 0, z), 1.) for x, z in ((-.4, .3), (-.25, .4), (-.45, .5))]; lt(k, (-.85, 0, .7), .3); lt(k, (.55, 0, .7), .9, 0x7a5a3a); fahne(k, (2.0, 0, .95), 1.6); k.mark('spots', (-.1, 0, 1.15), PI)
def n38_wood_0(k):                                                      # Holzplatz: makedonische Kiefer für Schiffe und Lanzen, Schindelschuppen, Sägebock
    bod(k, 4.4, 2.9, GND); [k.rod(HO2, (-1.15 + x * .85, 0, -.75 + z * .42), (-1.15 + x * .85, .85, -.75 + z * .42), .05, 5) for x in (1, 0, -1) for z in (1, -1)]; rf(k, SCHI, (-1.15, .85, -.75), 1.8, 1.0, .5, .16, 0, 4, .24, mb(.16), HO2); [gie(k, (-1.15 + e * .85, .85, -.75), .95, .47, e * PI / 2, HO, .08) for e in (1, -1)]; brt(k, (-1.55, 0, -.75), 5, .5, .75, PI / 2, CUT, HO); [k.rod(0xa8713f, (-1.0 + i * .09, .04 + .06 * (i % 2), -1.1), (-1.0 + i * .09, .04 + .06 * (i % 2), .15), .022, 5) for i in range(8)]; stp(k, (.95, 0, -.8), 3, 5, 1.5, .115, 0, 0x9a6040, CUT); [pin(k, (x, 0, z), s) for x, z, s in ((1.95, -.95, 1.15), (1.9, .55, .9), (-2.0, .85, .85))]
    with k.at((-.3, 0, .65)): [k.beam(HO2, (x + s * .14, 0, 0), (x - s * .12, .48, 0), .05, .05, 0) for x in (-.3, .3) for s in (1, -1)]; lg(k, (0, .32, 0), 1.0, .085, 0, 0x9a6040)
    axe(k, (.6, .1, .75), .4, .3, .55); k.cyl(0x9a6040, (.6, 0, .75), .13, .16, 8); lt(k, (-.3, 0, .28), 0); lt(k, (.95, 0, .4), .6, 0x7a5a3a); fahne(k, (-1.05, 0, 1.15), 1.5); k.mark('spots', (.3, 0, 1.15), PI)
def n38_stone_0(k):                                                     # Bergwerk am Pangaion: Stollen im Fels, Golderz, Haspel, Prägestock
    bod(k, 4.4, 2.9, GND); [k.rock(mix(FE, QU2, k.R(.1, .7)), (x, 0, z), (w, h, d), 13) for x, z, w, h, d in ((-1.75, -.95, .5, .95, .45), (-1.35, -1.12, .55, 1.4, .36), (-.15, -1.12, .55, 1.3, .36), (.45, -1.05, .45, .85, .4), (-.75, -1.2, .6, 1.65, .3))]; [k.ball(GOLD, p, .05, 0, .2) for p in ((-1.65, .75, -.55), (-.05, .95, -.78), (-.2, .55, -.72), (.4, .5, -.68), (-1.35, 1.1, -.8))]
    with k.at((-.75, 0, -.72)): bx(k, 0x5a5046, (0, 0, -.12), (.75, .95, .3)); qd(k, DU, (0, 0, .036), (.5, .68)); [bx(k, HO, (e * .3, 0, .06), (.1, .74, .1)) for e in (1, -1)]; bx(k, HO, (0, .72, .06), (.82, .11, .12)); tafel(k, (0, .95, .05), .14); [bx(k, HO2, (0, .045, .2 + i * .2), (.42, .03, .06)) for i in range(5)]; [bx(k, HO, (e * .13, .06, .55), (.04, .04, 1.1)) for e in (1, -1)]
    with k.at((-.75, .1, .35)): stumpf(k, HO, (0, .08, 0), .3, .4, .4, .5, .24); k.ball(0xd8a83a, (0, .33, 0), (.17, .08, .21), 0, .2); [rad(k, (e * .17, .08, z), .08, 0, 0, HOD, .04, HO) for e in (1, -1) for z in (.14, -.14)]
    haus(k, (1.4, 0, -.65), 1.2, .78, .95, 0, PZ2, 0, (), 'x', .36, mb(.2), zier=.13, seit=False, t=(.32, .44)); [k.rock(c, (x, 0, z), .14, 7) for x, z, c in ((.05, .55, 0xd0a040), (.2, .75, FE), (-.0, .8, 0xe0b04a))]; bx(k, HO2, (1.2, 0, .45), (.7, .3, .32)); [k.cyl(GOLD, (1.0 + i * .13, .3, .42), .05, .03 + .02 * (i % 3), 7) for i in range(4)]; lt(k, (1.2, 0, .12), 0, PUR); lt(k, (-.3, 0, .55), -1.2, 0x7a5a3a, 1., 'haar'); [bx(k, mix(MA, MA2, k.R()), (x, 0, z), (.32, .22, .24), (0, k.R(-.2, .2), 0)) for x, z in ((-1.65, .25), (-1.35, .35), (-1.55, .6))]; fahne(k, (2.0, 0, .9), 1.6); k.mark('spots', (.2, 0, 1.2), PI)
def boot(k, p, ry=0, s=1.):
    """Fischerboot mit blauem Bord und Spielerfarbe"""
    with k.at(p, ry, s):
        U = [(-.68, .05, .32), (-.4, .2, .17), (0, .24, .13), (.4, .18, .17), (.7, .04, .3)]; V = []
        for z, w, y in U: V += [(-w, y, z), (w, y, z), (-w * .55, -.14, z * .85), (w * .55, -.14, z * .85)]
        k.add(V, [f for i in range(4) for a in (i * 4,) for f in ((a, a + 2, a + 6, a + 4), (a + 1, a + 5, a + 7, a + 3), (a, a + 4, a + 5, a + 1), (a + 2, a + 3, a + 7, a + 6))] + [(0, 1, 3, 2), (16, 18, 19, 17)], HO, jit=.05); [k.tube(c, [(e * w * 1.01, y + o, z) for z, w, y in U], .022, 4, m=mt(c)) for e in (1, -1) for c, o in ((T, .01), (BL, -.045))]; [disc_(k, e, .13, .1, .52) for e in (1, -1)]; bx(k, HO2, (0, .14, -.12), (.4, .03, .1)); k.rod(HO, (-.3, .16, .1), (.45, .2, -.2), .016, 4)
def disc_(k, e, x, y, z):
    with k.at((e * x, y + .06, z), e * PI / 2 - e * .45): disc(k, MA, (0, 0, .01), .045, 7); disc(k, DU, (0, 0, .015), .02, 6)
def n38_harbor_0(k):                                                    # Kriegshafen: zwei Schiffshäuser mit Trierenbug auf der Helling, Leuchtturm, Kai
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, GND)
    see(k); bx(k, QU2, (0, -.45, -.25), (4.35, .65, 1.05)); bx(k, QU3, (0, -.45, -.25), (4.39, .3, 1.09)); pfl(k, (0, 0, -.25), 4.25, 1.0, MA2, MA3, .4, .205); [steg(k, x, .7, .25, 2.7, (HO, HO2), HOD) for x in (-1.45, .45)]; stu(k, (1.45, -.45, .55), .5, 5, .1, .13, MA2)
    for x in (-1.45, -.15):                                              # Schiffshäuser
        [saule(k, (x + e * .56, .0, -.86), .95, .06, n=6) for e in (1, -1)]; bx(k, PZ, (x, 0, -2.6), (1.24, .98, .12)); [bx(k, PZ, (x + e * .58, 0, -1.85), (.1, .98, 1.55)) for e in (1, -1)]; [bx(k, KRA, (x + e * .58, 0, -1.85), (.12, .22, 1.56)) for e in (1, -1)]; fenster(k, (x, .4, -2.66), .18, .26, PI); bx(k, MA, (x, .95, -1.75), (1.3, .06, 1.85)); bx(k, BL, (x, 1.01, -.84), (1.28, .1, .06)); dach(k, (x, 1.1, -1.75), 1.75, 1.15, .42, .1, PI / 2, 2, .32, mb(.17), zier=.18, eo=.06); [giebelfeld(k, (x, 1.1, z), 1.15, .42, r) for z, r in ((-.92, 0), (-2.58, PI))]
        with k.at((x, .1, -1.2)):                                       # Trierenbug auf der Helling
            [bx(k, HO2, (e * .2, -.06, .1), (.07, .1, 1.5)) for e in (1, -1)]; k.add([(-.26, .5, -.7), (.26, .5, -.7), (.12, .06, -.7), (-.12, .06, -.7), (-.2, .52, .25), (.2, .52, .25), (.06, .08, .3), (-.06, .08, .3), (0, .62, .72), (0, .16, .72)], [(0, 1, 5, 4), (1, 2, 6, 5), (0, 4, 7, 3), (5, 6, 9, 8), (4, 8, 9, 7), (4, 5, 8), (7, 9, 6)], HO); [k.beam(T, (e * .25, .45, -.7), (e * .195, .47, .25), .04, .07, 0, 't') for e in (1, -1)]; [k.beam(T, (e * .195, .47, .25), (0, .57, .74), .04, .07, 0, 't') for e in (1, -1)]; k.cone(BRO2, (0, .12, .68), .07, .32, 5, (PI / 2, 0, 0)); k.tube(HO, [(0, .56, .7), (0, .82, .8), (0, .92, .7)], [.04, .035, .02], 5)
    with k.at((1.45, 0, -1.75)): quader(k, (0, 0, 0), .95, .75, .95); bx(k, MA, (0, .75, 0), (1.03, .06, 1.03)); quader(k, (0, .8, 0), .7, .62, .7, n=5); bx(k, T, (0, 1.35, 0), (.74, .07, .74)); bx(k, MA, (0, 1.42, 0), (.84, .05, .84), ohne=()); [saule(k, (math.cos(a) * .27, 1.47, math.sin(a) * .27), .42, .04, n=5) for a in (.79, 2.36, 3.93, 5.5)]; k.ball(GLOW, (0, 1.63, 0), .13, 1, m='g'); walm(k, (0, 1.9, 0), .6, .6, .3, .1, 0, 2, .25, lambda u, i, s: abs(u - .5) < .2); tuer(k, (0, 0, .475), .28, .46); k.mark('fire', (0, 1.68, 0)); fenster(k, (0, .3, -.475), .15, .22, PI)
    boot(k, (-.5, -.12, 1.4), .05, 1.05); boot(k, (1.32, -.12, 1.95), -.05, .95); [amph(k, (x, .2, z), .95) for x, z in ((.75, -.35), (.9, -.2), (1.0, -.4))]; net(k, (1.85, .2, -.4), .55, .5, 0, 0xc9b07a, T); [ballen(k, (x, .2, z), .9) for x, z in ((-.8, -.2), (-.78, .02))]; [mast(k, (x, .2, .1), 1.6, .62, .42) for x in (-2.0, 2.0)]; lt(k, (.45, .22, .3), 0); lt(k, (-.35, .2, -.05), .5, PUR); k.mark('spots', (.1, .2, .1), PI)
# ====================================================================== Mauern und Tor
def n38_walls_c(k):                                                     # Pfosten: Quaderturm mit Schild und Zeltdach
    k.ao = .6; k.aos = .5; bx(k, QU3, (0, 0, 0), (.76, .13, .76)); bx(k, QU, (0, .13, 0), (.66, .85, .66)); [bx(k, tint(QU, .82), (0, y, 0), (.672, .02, .672), ohne=(0, 1)) for y in (.38, .62)]; bx(k, T, (0, .82, 0), (.7, .07, .7)); bx(k, MA, (0, .98, 0), (.76, .05, .76), ohne=()); [tafel(k, (math.sin(r) * .33, .56, math.cos(r) * .33), .15, r, T, 0, 8) for r in (0, PI / 2, PI, -PI / 2)]; zw(k, (0, 1.04, 0), .62, .62, .3, .1, 0, 2, .24, lambda u, i, s: abs(u - .5) < .2, SDA); k.cone(GOLD, (0, 1.36, 0), .05, .15, 6)
def n38_walls_a(k):                                                     # Mauerstück: Quaderlagen, blauer Fries, Zinnen mit Giebelsteinen
    k.ao = .6; k.aos = .35; bx(k, QU3, (.375, 0, 0), (.75, .13, .48), ohne=(0, 4, 5)); bx(k, QU, (.375, .13, 0), (.75, .75, .36), ohne=(0, 1, 4, 5)); [bx(k, tint(QU, .82), (.375, y, 0), (.75, .02, .372), ohne=(0, 1, 4, 5)) for y in (.31, .5)]; bx(k, BL, (.375, .7, 0), (.75, .13, .385), ohne=(4, 5)); bx(k, MA, (.375, .83, 0), (.75, .06, .46), ohne=(4, 5))
    for e in (1, -1): [bx(k, MA, (x, .705, e * .188), (.05, .12, .02)) for x in (.09, .28, .47, .66)]; [bx(k, mix(QU, q, .7), (x, y, e * .183), (w, .15, .02)) for x, y, w, q in ((.18, .155, .24, QU2), (.56, .34, .28, MA2), (.2, .53, .22, QU3), (.6, .53, .18, QU2))]
    [zinne(k, (x, .89, .1), .25, .14, 0, QU, MA) for x in (.19, .56)]
def n38_gates(k):                                                       # Stadttor: zwei Quadertürme, Tordurchgang mit Säulengalerie und Sterngiebel
    bod(k, 4.4, 1.5, GND, 18); k.ao = .9; k.aos = .5
    for s in (1, -1): bx(k, QU3, (s * 1.95, 0, 0), (.6, .13, .48)); bx(k, QU, (s * 1.95, .13, 0), (.6, .75, .36)); bx(k, BL, (s * 1.95, .7, 0), (.6, .13, .385)); bx(k, MA, (s * 1.95, .83, 0), (.6, .06, .46)); turm(k, (s * 1.22, 0, 0), .84, 1.85, .84, 0, 'zelt', False, .55); [tafel(k, (s * 1.22, .85, e * .43), .23, 0 if e > 0 else PI) for e in (1, -1)]
    torbau(k, 1.62, .62, 1.6)
    with k.part('door', (0, 0, 0)): [bx(k, mix(HO, HO2, k.R()), (-.56 + i * .16, .04, 0), (.15, 1.16, .08)) for i in range(8)]; [bx(k, BRO, (0, y, 0), (1.26, .06, .11)) for y in (.22, .62, 1.02)]; [k.ball(GOLD, (x, y, e * .06), .024, 0) for x in (-.45, -.15, .15, .45) for y in (.25, .65, 1.05) for e in (1, -1)]; [tafel(k, (0, .84, e * .05), .13, 0 if e > 0 else PI, T, 0, 8) for e in (1, -1)]
# ====================================================================== Verzeichnis
_G = dict(globals())
ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_38|fhome_38_\d(_[bc])?|uniq_38|n38_\w+)$', n)}
