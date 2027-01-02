# Belagerungsgeräte der Osmanen (Volk 12) im neuen Bildstil: rot gestrichene Lafetten mit Bronze, Bleitonne über der Ramme, zweiteilige Riesenbombarde, Rossschweife, Ringelschilde, Kielbögen an den Schirmen
#   Blender -b --factory-startup --python bannermark/blender/stilg_12.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg12
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
CREME, WEIN = 0xf0e6d2, 0x8f3a2c
A = Art(holz=WEIN, holz2=0xb9824a, holz3=0x5d3526, eisen=0x7a828e, zier=M_GOLD, rad='speichen', speichen=10, radfarbe=0xb9824a, schild='rund', rand=M_GOLD, muster=[T, T], zeichen=scheibe_, fahne='schweif')
def bogenschirm(k):      # drei Kielbogenfelder in Weiß und Spielerfarbe
    for i, x in enumerate((-.21, 0, .21)): platte(k, CREME, [(-.1, 0), (.1, 0), (.1, .26), (.05, .35), (0, .42), (-.05, .35), (-.1, .26)], .03, (x, 0, 0)); platte(k, T, [(-.07, .03), (.07, .03), (.07, .24), (.035, .31), (0, .36), (-.035, .31), (-.07, .24)], .02, (x, 0, .018), m='t'); knauf(k, M_GOLD, (x, .44, 0), .022)
def bug(k): schild(k, A, (0, .02, .02), (.15, .15), 0, -.1)
GER = dict(
    ram=lambda k: ramme(k, A, kopf_spitze, 'tonne', D_BLEI, first=M_GOLD, seite='schilde', giebel=CREME, zeichen=True, ms=.8),
    cat=lambda k: katapult(k, A, 'joch', 'tafel', bogenschirm, 'korb', geschoss='feuer', bock_zier=bug),
    bal=lambda k: speerschleuder(k, A, 'stahl', 'karren', bogenfarbe=0xa9b2bd, platte_=True, bug=bug),
    treb=lambda k: blide(k, A, 'dreibein', 'kasten', 'tafel', haspel='speichen'),
    can=lambda k: kanone(k, A, 'feld', M_BRONZE, lc=WEIN, seite='schild'),
    bomb=lambda k: bombarde(k, A, 'kammer', M_BRONZE, rr=.235, bett='balken'),
    how=lambda k: haubitze(k, A, 'glocke', M_BRONZE, lc=WEIN),
    gat=lambda k: drehkanone(k, A, 6, M_BRONZE, schild_='rund', lc=WEIN, trichter='trommel'))
if __name__ == '__main__': los(12, GER)
