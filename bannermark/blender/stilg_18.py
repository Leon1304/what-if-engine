# Belagerungsgeräte der Ägypter (Volk 18) im neuen Bildstil: gestreifte Leinendächer auf Papyrussäulen, goldener Widder, Räder mit vier Speichen, Lotos und Sonnenscheibe, Steinblock als Gewicht; Rohre als Säulen
#   Blender -b --factory-startup --python bannermark/blender/stilg_18.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg18
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
from stilextra_altorient import z_lotos, z_sonne, dicht, _f
LINNEN, GRUENT, ROTB, OCKER, KALK = 0xf6eedb, 0x3a9478, 0xb4442e, 0xdca43c, 0xefe2c4
A = Art(holz=0xa8683a, holz2=0xb87a44, holz3=0x7a4426, eisen=M_BRONZE, zier=M_GOLD, rad='speichen', speichen=4, radfarbe=0xb0542e, schild='rund', rand=M_GOLD, zeichen=lambda k, r: dicht(z_lotos)(k, r * .9, M_GOLD), fahne='vexillum', spitze=lambda k: scheibe18(k, (0, .05, 0), .075))
def scheibe18(k, p, r=.1, schwingen=0.):
    """Sonnenscheibe, wahlweise zwischen ausgebreiteten Schwingen"""
    with k.at(p, 0, 1, -.65 if schwingen else 0):
        dreh(k, [M_GOLD, tint(M_GOLD, 1.2), M_GOLD], [(0, -.02), (r, -.012), (r, .012), (0, .02)], 12, r=(PI / 2, 0, 0))
        for s in (1, -1):
            if schwingen: [platte(k, c, [(s * a * schwingen, b * schwingen) for a, b in P][::s], .018, (0, 0, z), m=mt(c)) for c, z, P in ((T, 0, ((.2, .1), (1.0, .24), (.94, .02), (.5, -.16), (.2, -.14))), (GRUENT, .012, ((.2, .1), (1.0, .24), (.97, .12), (.2, -.02))))]
def papyrus_(k, p, h, r=.045):
    """Bemalte Papyrussäule als Pfosten"""
    dreh(k, [GRUENT, LINNEN, LINNEN, ROTB, LINNEN, M_GOLD, GRUENT, tint(GRUENT, 1.15), OCKER], [(r * 1.5, 0), (r * 1.15, .03), (r, .06), (r * .95, h * .5), (r * .95, h * .56), (r * .85, h - .1), (r * .95, h - .085), (r * 1.9, h - .015), (r * 1.9, h)], 9, p=p)
def sonnenzelt(k, y, w, d, z=0, posten=None):
    """Gestreiftes Leinendach auf vier Papyrussäulen über dem Gerät"""
    [papyrus_(k, (s * w * .46, posten or .28, z + e * d * .42), y - (posten or .28)) for s in (1, -1) for e in (1, -1)]
    n = 6; X = [-w / 2 + w * i / n for i in range(n + 1)]; H = lambda x: y + .07 * (1 - (2 * x / w) ** 2)
    for i in range(n): c = T if i % 2 == 0 else LINNEN; V = [(x, H(x) + o, z + e * d / 2) for o in (0, -.02) for e in (1, -1) for x in X[i:i + 2]]; koerper(k, V, [(0, 1, 3, 2), (4, 5, 7, 6), (0, 1, 5, 4), (2, 3, 7, 6)], c, mt(c)); [_zacke(k, X[i], X[i + 1], H(X[i]), H(X[i + 1]), z + e * d / 2, e, c) for e in (1, -1)]
def _zacke(k, a, b, ya, yb, z, e, c): P = [(a, ya, z), (b, yb, z), (b, yb - .07, z + e * .01), ((a + b) / 2, (ya + yb) / 2 - .11, z + e * .015), (a, ya - .07, z + e * .01)]; K_ = [rgb(c)] * 2; SK.faces(k, P, [(0, 1, 2, 3, 4), (4, 3, 2, 1, 0)], K_, mt(c))
def fellschirm(k):
    """Rinderhautschilde mit runder Oberkante nebeneinander"""
    for i in (-1, 0, 1): O = [(-.12, 0), (.12, 0), (.12, .26), (.09, .34), (.04, .385), (-.04, .385), (-.09, .34), (-.12, .26)]; c = T if i == 0 else LINNEN; platte(k, c, O, .03, (i * .225, .0, .02 * (i == 0)), m=mt(c)); platte(k, M_GOLD if i == 0 else T, [(x * 1.1, y * 1.05 - .01) for x, y in O], .02, (i * .225, .0, .02 * (i == 0) - .014), m=mt(M_GOLD if i == 0 else T)); [platte(k, 0x7a4a2c, [(x + math.sin(a) * r, y + math.cos(a) * r * .8) for a in [j / 6 * TAU for j in range(6)]][::-1], .012, (i * .225, 0, .018)) for x, y, r in ((-.05, .28, .035), (.05, .12, .04))] if i else None
    with k.at((0, .2, .05)): z_sonne(k, .085, M_GOLD)
def band(r, *Z):
    """Bunte Ringe am Rohr"""
    return lambda k: [ring(k, c, (0, 0, z), (0, 0, 1), r * f, .05, r * f * .8, 12, mt(c)) for z, f, c in Z]
GER = dict(
    ram=lambda k: ramme(k, A, kopf_tier('widder', .19, M_GOLD, LINNEN), None, seite='tafel', y=.58, mast=(0, -.42), extra=lambda k: (sonnenzelt(k, 1.0, .86, 1.2), scheibe18(k, (0, 1.14, .6), .085, .32))),
    cat=lambda k: katapult(k, A, 'saeulen', 'tafel', fellschirm, 'schale', polster=LINNEN, bock_zier=lambda k: scheibe18(k, (0, .1, 0), .1, .36)),
    bal=lambda k: speerschleuder(k, A, 'holz', 'karren', bogenfarbe=0xa8502e, w=.58, platte_=lambda k: schild(k, A, (0, -.02, .09), (.13, .14))),
    treb=lambda k: blide(k, A, 'saeule', 'block', 'tafel', extra=lambda k: ([papyrus_(k, (s * .31, 1.28, .1), .3, .05) for s in (1, -1)], balken(k, KALK, (-.4, 1.6, .1), (.4, 1.6, .1), .1, .07), scheibe18(k, (0, 1.72, .1), .1, .42)), mast=(.3, .3)),
    can=lambda k: kanone(k, A, 'saeule', M_BRONZE, maul_='loewe', maulfarbe=M_GOLD, lc=0xb4502e, am_rohr=band(.108, (-.2, 1.12, T), (.15, 1.06, GRUENT))),
    bomb=lambda k: bombarde(k, A, 'kammer', M_BRONZE, bett='stein', maul_='krokodil', maulfarbe=GRUENT, seite='tafel', am_rohr=band(.215, (.1, 1.06, T)), rr=.19, z1=.4),
    how=lambda k: haubitze(k, A, 'vase', M_BRONZE, lc=0xb4502e),
    gat=lambda k: drehkanone(k, A, 6, M_BRONZE, schild_='rund', lc=0xb4502e, extra=lambda k: scheibe18(k, (0, .9, .2), .07, .3)))
if __name__ == '__main__': los(18, GER)
