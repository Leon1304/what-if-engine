# Neuer Bildstil: Belagerungsgeräte der Pestärzte (Volk 45) aus stilgkit.py: schwarz geteertes Holz, Kupfer und Messing, gewachste Tuchdächer, Schnabelmasken, Destillierkolben und grüne Laternen
#   Blender -b --factory-startup --python bannermark/blender/stilg_45.py [-- bild.png ram …]      danach: node bannermark/tools/pack.mjs sg45
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
from stilextra_besondere import z_maske
from stilextra_ostasien import flachzeichen
TEER, TEER2, TEER3, KUPF, WACHS, WACHS2, KNO, LEDB, GRUEN, GLASG = 0x57494c, 0x3d333a, 0x2f282e, 0x9a5a38, 0x4a474f, 0x35333b, 0xe9dfc6, 0x8a5a3c, 0x35a026, 0x9ac878
A = Art(holz=TEER, holz2=TEER2, holz3=TEER3, eisen=0x6d747e, zier=M_GOLD, rad='speichen', speichen=7, radfarbe=0x6a5750, schild='rund', rand=M_GOLD, zeichen=flachzeichen(z_maske), fahne='schwalbe')
D_WACHS = D_LEDER.neu(c=[WACHS, WACHS2, 0x5a5660])
def schnabel_(k, c=KNO, s=1., naht=LEDB, l=1.):
    """Schnabelmaske nach vorn: Kopf, gebogener Schnabel, Gläser in Messing"""
    k.ball(c, (0, .02 * s, .02 * s), (.15 * s, .15 * s, .13 * s)); R = [(0, .03, .08, .1, .09), (0, .02, .08 + .14 * l, .07, .07), (0, -.03, .08 + .28 * l, .04, .045), (0, -.11, .08 + .39 * l, .008, .01)]; rohr(k, c, [(x, y * s, z * s, a * s, b * s) for x, y, z, a, b in R], 9, 1); rohr(k, naht, [(0, (y + b) * s, z * s, .008 * s, .006 * s) for x, y, z, a, b in R[:3]], 4, 1)
    for e in (1, -1): walze(k, M_GOLD, (e * .075 * s, .08 * s, .09 * s), (e * .1 * s, .095 * s, .15 * s), .05 * s, .05 * s, 9); walze(k, 0x24503a, (e * .098 * s, .093 * s, .145 * s), (e * .104 * s, .097 * s, .16 * s), .036 * s, .034 * s, 8)
def hut_(k, r=.24, c=WACHS2, band=T):
    """Breiter Doktorhut"""
    dreh(k, [c, tint(c, 1.25), c, c], [(0, 0), (r, .0), (r, .02), (r * .5, .03), (r * .42, .16), (0, .17)], 14); dreh(k, band, [(r * .505, .03), (r * .5, .065)], 14, 't' if band == T else 'v')
def kopf_schnabel(k, A):
    ring(k, M_KUPFER, (0, 0, -.02), (0, 0, 1), .19, .1, .1, 12)
    with k.at((0, 0, .04)): schnabel_(k, STAHLB, 1.05, M_GOLD, .78)
def laterne(k, p, s=1., arm=None):
    """Grüne Laterne am Haken; arm = Punkt am Gestell, von dem der Ausleger kommt"""
    arm and balken(k, TEER3, arm, (p[0], p[1] + .09, p[2]), .035)
    with k.at(p, 0, s): walze(k, EISEN2, (0, 0, 0), (0, .09, 0), .008, .008, 5); dreh(k, [EISEN2, EISEN2], [(.02, .02), (.055, -.01), (.045, -.015)], 6); k.ball(GRUEN, (0, -.055, 0), (.034, .042, .034), m='g'); [walze(k, EISEN2, (math.cos(a) * .04, -.1, math.sin(a) * .04), (math.cos(a) * .04, -.01, math.sin(a) * .04), .006, .006, 4) for a in (.8, 2.35, 3.9, 5.5)]; dreh(k, EISEN2, [(0, -.115), (.05, -.11), (.045, -.095)], 6)
def destille_(k, p, s=1.):
    """Kupferkolben mit Schwanenhals"""
    with k.at(p, 0, s): dreh(k, [M_KUPFER, M_KUPFER, M_GOLD, M_KUPFER], [(0, 0), (.09, .02), (.11, .09), (.07, .17), (.03, .22), (.03, .27)], 11); rohr(k, M_KUPFER, [(0, .26, 0, .03, .03), (0, .32, .03, .028, .028), (0, .3, .1, .02, .02), (0, .2, .16, .012, .012)], 7, 2, up=(1, 0, 0))
def maske_schirm(k):
    """Schutzschirm als breite Maske mit Hut"""
    tuch(k, [(-.33, .35, .01), (.33, .35, .01), (.33, .03, .03), (-.33, .03, .03)], T, WACHS2, 5); balken(k, TEER2, (-.36, .36, 0), (.36, .36, 0), .06); balken(k, TEER2, (-.36, .03, 0), (.36, .03, 0), .05)
    with k.at((0, .21, .07)): schnabel_(k, KNO, .72, LEDB, .72)
    with k.at((0, .31, .05)): hut_(k, .19)
def bug(k):
    with k.at((0, .0, .03)): schnabel_(k, KNO, .72)
    with k.at((0, .1, .02)): hut_(k, .15)
def ram_extra(k): [laterne(k, (e * .2, .66, .66), 1.05) for e in (1, -1)]
GER = dict(
    ram=lambda k: ramme(k, A, kopf_schnabel, 'zelt', D_WACHS, seite='tafel', first=T, ort=KUPF, giebel=TEER2, stamm=0x7a5a44, ms=.9, extra=ram_extra),
    cat=lambda k: katapult(k, A, 'gabel', 'bretter', maske_schirm, 'korb', geschoss='topf', arm=0x8a6a50, extra=lambda k: laterne(k, (.42, .5, .3), arm=(.24, .6, .22))),
    bal=lambda k: speerschleuder(k, A, 'stahl', 'bock', bug=bug),
    treb=lambda k: blide(k, A, 'turm', 'fass', 'tuch', 'topf', arm=0x8a6a50, extra=lambda k: [laterne(k, (e * .42, .84, .26), 1.1, (e * .2, .94, .24)) for e in (1, -1)]),
    can=lambda k: kanone(k, A, 'feld', M_KUPFER, M_GOLD, lc=TEER, seite='schild'),
    bomb=lambda k: bombarde(k, A, 'vase', M_KUPFER, M_GOLD, bett='wiege', lc=TEER, seite='tafel'),
    how=lambda k: haubitze(k, A, 'glocke', M_KUPFER, M_GOLD, lafette_='wangen', lc=TEER, seite='schild'),
    gat=lambda k: drehkanone(k, A, 7, M_BRONZE, schild_='wappen', lc=TEER, trichter='trommel'))
if __name__ == '__main__': los(45, GER)
