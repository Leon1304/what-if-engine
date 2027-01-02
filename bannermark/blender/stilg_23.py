# Belagerungsgeräte der Perser (Volk 23) im neuen Bildstil: Fliesenfriese in Türkis, goldene Stierhörner, Löwenrohre, Teppiche über der Ramme, Räder mit fünf Speichen
#   Blender -b --factory-startup --python bannermark/blender/stilg_23.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg23
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
from stilb_23 import z_fluegel
from stilextra_altorient import _f, dicht
TU, TU2, GE, WS, RO, LEIN_, SAF = 0x2b8a84, 0x1f6a68, 0xe8b244, 0xf6efe0, 0xa8442e, 0xf6efe0, 0xe8b244
def spitze23(k): dreh(k, [M_GOLD] * 3, [(.02, .0), (.05, .07), (.04, .1), (0, .16)], 8); [rohr(k, M_GOLD, [(s * .03, .04, 0, .016, .016), (s * .1, .07, 0, .014, .014), (s * .1, .15, 0, .004, .004)], 5, 1) for s in (1, -1)]
A = Art(holz=0x8f5836, holz2=0xa86c42, holz3=0x5f3924, eisen=0x6c7688, zier=M_GOLD, balken='kant', rad='speichen', speichen=5, radfarbe=0x2b8a84, schild='rund', rand=M_GOLD, zeichen=lambda k, r: dicht(z_fluegel)(k, r * .85, M_GOLD), fahne='schwalbe', spitze=spitze23)
def rauten(k, w, h, y, z, c=TU, n=6):
    """Fliesenfries nach vorn: Grund, zwei Goldleisten, Rauten"""
    _f(k, [(-w / 2, y), (w / 2, y), (w / 2, y + h), (-w / 2, y + h)], c, z); [_f(k, [(-w / 2, yy), (w / 2, yy), (w / 2, yy + .018), (-w / 2, yy + .018)], GE, z + .004) for yy in (y, y + h - .018)]; [_f(k, [(-w / 2 + w * (i + .5) / n + a * h * .2, y + h / 2 + b * h * .3) for a, b in ((0, 1), (1, 0), (0, -1), (-1, 0))], (WS, GE)[i % 2], z + .005) for i in range(n)]
def iwandach(k, y=.56, w=.86, d=1.24):
    """Fahrbares Torhaus: vorn ein Iwanbogen mit Fliesenrahmen, dahinter ein Kielbogendach aus Teppichbahnen"""
    P = [(-w / 2, y - .1), (-w / 2, y + .14), (-w * .4, y + .32), (-w * .2, y + .44), (0, y + .54), (w * .2, y + .44), (w * .4, y + .32), (w / 2, y + .14), (w / 2, y - .1)]; Z = [d / 2 - .16, d / 2 - .46, d / 2 - .74, -d / 2]; m = 8; N = 9
    for j in range(3): c = (0xc99a62, T, 0xc99a62)[j]; V = [(x * f, .6 + (yy - .6) * f, z) for f in (1, .95) for z in (Z[j], Z[j + 1]) for x, yy in P]; SK.faces(k, V, [(i + 1, N + i + 1, N + i, i) for i in range(m)] + [(2 * N + i, 3 * N + i, 3 * N + i + 1, 2 * N + i + 1) for i in range(m)], [tint(c, .94 + .1 * (i % 2)) for i in range(m)] + [tint(c, .6)] * m, mt(c))
    for z in Z: rohr(k, SAF, [(x * 1.02, yy + .004, z, .022, .022) for x, yy in P], 5, 1)
    [k.box(A.holz2, (s * (w / 2 - .05), y - .14, d / 2 - .08), (.14, .58, .14), b=.01) for s in (1, -1)]; k.box(A.holz2, (0, y + .4, d / 2 - .08), (w + .04, .2, .14), b=.01); [_f(k, [(s * (w / 2 - .12), y + .4), (s * (w / 2 - .12), y + .22), (s * .2, y + .4)][::int(s)], A.holz2, d / 2 - .04) for s in (1, -1)]
    with k.at((0, 0, d / 2)): rauten(k, w, .16, y + .42, .0, TU, 7); [_f(k, [(s * (w / 2 - .05) + a * .05, y - .1 + b * .46) for a, b in ((-1, 0), (1, 0), (1, 1), (-1, 1))], T, .0, 't') for s in (1, -1)]
    [k.box(WS, (x, y + .6, d / 2 - .08), (.11, .07, .1), b=0) for x in (-.37, -.185, 0, .185, .37)]; [rohr(k, M_GOLD, [(s * .1, y + .62, d / 2 - .06, .03, .03), (s * .2, y + .7, d / 2 - .04, .026, .026), (s * .18, y + .86, d / 2, .006, .006)], 6, 1) for s in (1, -1)]
def fliesenschirm(k):
    """Brustwehr vor dem Katapult: Fliesenfries, Stufenzinnen, Flügelsonne"""
    k.box(A.holz2, (0, .04, 0), (.68, .32, .06), b=.01); rauten(k, .66, .13, .05, .036, TU, 6); platte(k, T, [(-.32, .2), (.32, .2), (.32, .33), (-.32, .33)], .01, (0, 0, .036), m='t'); [(k.box(WS, (x, .36, 0), (.13, .06, .06), b=0), k.box(WS, (x, .42, 0), (.07, .05, .06), b=0)) for x in (-.25, 0, .25)]
    with k.at((0, .26, .046)): z_fluegel(k, .1, M_GOLD)
def stierjoch(k, y=1.5):
    """Doppelstier über der Achse der Blide wie auf den Säulen der großen Halle"""
    balken(k, A.holz2, (-.3, y - .01, .1), (.3, y - .01, .1), .13, .1); k.box(T, (0, y + .05, .1), (.42, .05, .11), b=0, m='t')
    for s in (1, -1): rohr(k, WS, [(s * .28, y - .02, .1, .07, .065), (s * .36, y + .06, .1, .055, .055), (s * .45, y + .03, .1, .032, .034)], 7, 1, up=(0, 0, 1)); [rohr(k, M_GOLD, [(s * .33, y + .1, .1 + f * .04, .014, .014), (s * .36, y + .16, .1 + f * .1, .012, .012), (s * .38, y + .23, .1 + f * .08, .003, .003)], 5, 1) for f in (1, -1)]
def fliesenband(r, z, h=.12):
    """Türkiser Ring mit weißen und goldenen Rauten zwischen Goldreifen"""
    def mal(k):
        ring(k, TU, (0, 0, z), (0, 0, 1), r * 1.06, h, r * .85, 14); [ring(k, M_GOLD, (0, 0, z + s * h / 2), (0, 0, 1), r * 1.11, .03, r * .85, 14, mt(M_GOLD)) for s in (1, -1)]
        for i in range(8): a = i / 8 * TAU; R = r * 1.085; P = [(math.sin(a + math.cos(b) * .22) * R, math.cos(a + math.cos(b) * .22) * R, z + math.sin(b) * h * .36) for b in [j / 4 * TAU for j in range(4)]]; SK.faces(k, P, [tuple(range(4)), tuple(range(4))[::-1]], [rgb(WS if i % 2 else GE)] * 2)
    return mal
GER = dict(
    ram=lambda k: ramme(k, A, kopf_tier('stier', .17, M_GOLD, LEIN_), None, seite=None, y=.56, mast=(0, -.5), extra=iwandach),
    cat=lambda k: katapult(k, A, 'bock', 'tafel', fliesenschirm, 'schale', polster=RO, geschoss='feuer'),
    bal=lambda k: speerschleuder(k, A, 'rueck', 'karren', bogenfarbe=TU, platte_=lambda k: schild(k, A, (0, .0, .09), (.15, .15))),
    treb=lambda k: blide(k, A, 'turm', 'block', 'zacken', extra=stierjoch, mast=(.3, .3)),
    can=lambda k: kanone(k, A, 'glatt', M_BRONZE, lc=RO, am_rohr=fliesenband(.11, .2, .16), maul_='loewe'),
    bomb=lambda k: bombarde(k, A, 'glatt', M_BRONZE, seite='schilde', rr=.205, am_rohr=fliesenband(.205, .2, .16), bett='balken'),
    how=lambda k: haubitze(k, A, 'glocke', M_BRONZE, lc=TU2),
    gat=lambda k: drehkanone(k, A, 6, M_BRONZE, schild_='fluegel', lc=RO, trichter='kasten'))
if __name__ == '__main__': los(23, GER)
