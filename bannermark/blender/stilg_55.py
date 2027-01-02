# Belagerungsgeräte der Äthiopier (Volk 55) im neuen Bildstil: Strohkegel mit Tonkrug über der Ramme, Löwenkopf, geflochtene Körbe mit Farbmustern, Lederschilde mit Silberbuckeln, Felsblock als Gewicht
#   Blender -b --factory-startup --python bannermark/blender/stilg_55.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg55
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
from stilextra_orient import z_sonne, flachzeichen
WACH, DUNKELH, GELB, GRUEN, ROT_, CREME, KORB_ = 0x8a5a38, 0x4f3626, 0xe8b93a, 0x3f7f4a, 0xb5382c, 0xf2ead8, 0xd2b070
A = Art(holz=WACH, holz2=DUNKELH, holz3=GRUEN, eisen=0x7a7f88, zier=M_GOLD, rad='speichen', radfarbe=DUNKELH, schild='rund', rand=0xb9bfc6, muster=[T, T], zeichen=flachzeichen(z_sonne), fahne='schweif')
def brustwehr(k):
    """Zwei große geflochtene Körbe mit Zickzack und Feld in Spielerfarbe"""
    for x in (-.19, .19):
        for i, (r, r2, y, h, c) in enumerate(((.16, .172, 0, .09, KORB_), (.172, .178, .09, .07, ROT_), (.178, .178, .16, .09, T), (.178, .17, .25, .07, GELB), (.17, .16, .32, .07, KORB_))): dreh(k, c, [(r, y), (r2, y + h)], 11, 't' if c == T else 'v', p=(x, 0, .02))
        dreh(k, [DUNKELH, 0x9a8a78], [(.165, .385), (.13, .41), (0, .45)], 11, p=(x, 0, .02))
def buckel(k): [dreh(k, [DUNKELH, M_GOLD, M_GOLD], [(.05, 0), (.04, .05), (.03, .12), (0, .17)], 9, p=(x, 0, 0)) for x in (-.14, .14)]
def bug(k): schild(k, A, (0, .02, .02), (.15, .15), 0, -.1)
GER = dict(
    ram=lambda k: ramme(k, A, kopf_tier('loewe', c=M_BRONZE, c2=M_GOLD), 'zelt', D_STROH, first=GELB, seite='flecht', giebel=CREME, zeichen=True, ms=.9, B=.39),
    cat=lambda k: katapult(k, A, 'joch', 'schilde', brustwehr, 'korb', geschoss='stein', bock_zier=buckel),
    bal=lambda k: speerschleuder(k, A, 'rueck', 'saeule', bogenfarbe=ROT_, platte_=True, bug=bug),
    treb=lambda k: blide(k, A, 'saeule', 'fels', 'schilde', haspel='speichen'),
    can=lambda k: kanone(k, A, 'feld', 0x6f7884, lc=GRUEN, maul_='loewe'),
    bomb=lambda k: bombarde(k, A, 'kammer', M_BRONZE, rr=.215, bett='stein'),
    how=lambda k: haubitze(k, A, 'kammer', 0x6f7884, lc=GRUEN),
    gat=lambda k: drehkanone(k, A, 6, 0x6f7888, schild_='wappen', lc=GRUEN, trichter='trichter'))
if __name__ == '__main__': los(55, GER)
