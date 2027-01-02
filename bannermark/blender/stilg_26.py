# Belagerungsgeräte der Byzantiner (Volk 26) im neuen Bildstil: Bleidach-Tonnen mit Goldbändern, Feuertöpfe, Tropfenschilde mit Doppeladler, Rohre als Löwenmäuler und Siphone
#   Blender -b --factory-startup --python bannermark/blender/stilg_26.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg26
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
from stilextra_antike import z_adler2, flachzeichen
PORPH, CREME, PETROL = 0x7d2b45, 0xf0e4cc, 0x2f6a68
A = Art(holz=0x8a5636, holz2=0xa26c42, holz3=0x5c3724, eisen=M_BRONZE, zier=M_GOLD, rad='speichen', speichen=8, radfarbe=PORPH, schild='drachen', rand=M_GOLD, zeichen=flachzeichen(z_adler2), fahne='vexillum')
def bug(k): schild(k, A, (0, .03, .02), (.14, .19), 0, -.1)
def wand_(k): [schild(k, A, (x, .2, .03), (.13, .19), 0, -.05, muster=None if x == 0 else [PORPH]) for x in (-.28, 0, .28)]
def siphonkessel(k): ring_ = [balken(k, M_GOLD, (-.2, y, -.42), (.2, y, -.42), .03) for y in (.62,)]; walze(k, M_BRONZE, (0, .5, -.42), (0, .78, -.42), .13, .12, 10); walze(k, M_BRONZE, (0, .7, -.34), (0, .66, -.1), .03, n=6)
GER = dict(
    ram=lambda k: ramme(k, A, kopf_tier('loewe', .17, M_BRONZE, M_GOLD, maehne=M_GOLD), 'tonne', D_BLEI, H=.5, seite='streifen', first=M_GOLD, giebel=PORPH, zeichen=True, ms=.72),
    cat=lambda k: katapult(k, A, 'onager', 'streifen', wand_, 'schale', polster=PORPH, geschoss='topf', bock_zier=bug),
    bal=lambda k: speerschleuder(k, A, 'rueck', 'karren', bogenfarbe=PORPH, platte_=True, bug=bug),
    treb=lambda k: blide(k, A, 'tor', 'kasten', 'streifen', 'feuer'),
    can=lambda k: kanone(k, A, 'kammer', M_BRONZE, maul_='loewe', maulfarbe=M_GOLD, lc=PORPH, seite='schild'),
    bomb=lambda k: bombarde(k, A, 'kammer', M_BRONZE, maul_='drache', maulfarbe=M_GOLD, bett='stein', extra=None),
    how=lambda k: haubitze(k, A, 'kammer', M_BRONZE, lc=PORPH),
    gat=lambda k: drehkanone(k, A, 6, M_BRONZE, schild_='zinnen', lc=PORPH))
if __name__ == '__main__': los(26, GER)
