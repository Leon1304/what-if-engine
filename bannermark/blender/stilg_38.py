# Belagerungsgeräte der Makedonen (Volk 38) im neuen Bildstil: Helepolis auf Rädern als Ramme, große Torsionsbündel, 16-strahlige Sterne, Sarissenwald am Bug, Bronzerohre auf krapproten Lafetten
#   Blender -b --factory-startup --python bannermark/blender/stilg_38.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg38
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
from stilextra_antike import z_stern, flachzeichen
KRAPP, CREME = 0x8c2f38, 0xf0e4cc
A = Art(holz=0x9a6638, holz2=0xb07c46, holz3=0x6a4224, eisen=M_BRONZE, zier=M_GOLD, rad='speichen', speichen=6, radfarbe=KRAPP, schild='rund', rand=M_GOLD, zeichen=flachzeichen(z_stern), fahne='schwalbe')
def piken(k): [walze(k, A.holz2, (x, .02, .0), (x * 1.5, .3, .42), .014, n=5) or koerper(k, [(x * 1.5 - .022, .29, .41), (x * 1.5 + .022, .29, .41), (x * 1.5, .33, .41), (x * 1.72, .42, .57)], [(0, 1, 3), (1, 2, 3), (2, 0, 3), (0, 2, 1)], 0xaeb9c6) for x in (-.24, -.08, .08, .24)]
def bug(k): schild(k, A, (0, .02, .02), (.17, .17), 0, -.1); piken(k)
def wand_(k): [schild(k, A, (x, .18, .03), (.15, .15), 0, -.05) for x in (-.32, 0, .32)]
def turm_(k):      # zweites Stockwerk der Ramme: Helepolis mit Luken und Zinnen
    koerper(k, [(s * x, y, z * zz) for y, x, zz in ((1.0, .3, .32), (1.44, .24, .26)) for s, z in ((1, 1), (-1, 1), (-1, -1), (1, -1))], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)], [A.holz2, A.holz, A.holz2, A.holz, A.holz3]); balken(k, M_BRONZE, (-.34, 1.2, .3), (.34, 1.2, .3), .05); schild(k, A, (0, 1.24, .32), (.13, .13), 0, -.1); [balken(k, T, (sx * .27, 1.46, -.28), (sx * .27, 1.46, .28), .09, .06, 't') for sx in (1, -1)]; balken(k, T, (-.27, 1.46, .28), (.27, 1.46, .28), .09, .06, 't')
GER = dict(
    ram=lambda k: ramme(k, A, kopf_tier('widder', .17, M_BRONZE, M_GOLD), 'giebel', Deck('tuch', [0x9a5a34, 0x84492a], 'v', .5), B=.44, H=.36, seite='schilde', first=M_GOLD, giebel=KRAPP, zeichen=False, mast=(0, -.34), extra=turm_, ms=.9),
    cat=lambda k: katapult(k, A, 'saeulen', None, wand_, 'schale', polster=LEIN, geschoss='stein', bock_zier=bug),
    bal=lambda k: speerschleuder(k, A, 'doppel', 'bock', bogenfarbe=KRAPP, platte_=True, bug=lambda k: schild(k, A, (0, .02, .02), (.17, .17), 0, -.1)),
    treb=lambda k: blide(k, A, 'saeule', 'blei', 'schilde'),
    can=lambda k: kanone(k, A, 'saeule', M_BRONZE, lc=KRAPP, seite='schild'),
    bomb=lambda k: bombarde(k, A, 'glocke', M_BRONZE, bett='schlitten'),
    how=lambda k: haubitze(k, A, 'vase', M_BRONZE, lc=KRAPP),
    gat=lambda k: drehkanone(k, A, 6, M_BRONZE, schild_='rund', lc=KRAPP))
if __name__ == '__main__': los(38, GER)
