# Belagerungsgeräte der Spartaner (Volk 9) im neuen Bildstil: Schilddach aus Bronzeaspiden mit Lambda, Rammkopf mit korinthischem Helm und Rossbusch, schmucklose Böcke, karmesinrote Lafetten
#   Blender -b --factory-startup --python bannermark/blender/stilg_9.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg9
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
from stilextra_antike import z_lambda, flachzeichen, helmkopf
KARMIN = 0x96302a
A = Art(holz=0x6f4a2e, holz2=0x86603c, holz3=0x4f3320, eisen=M_BRONZE, zier=M_GOLD, rad='scheibe', radfarbe=0x86603c, schild='rund', rand=M_BRONZE, zeichen=flachzeichen(z_lambda), fahne='gerade')
def aspisbug(k): schild(k, A, (0, .02, .02), (.17, .17), 0, -.1)
def aspiswand(k): [schild(k, A, (x, .2, .03 - abs(x) * .1), (.2, .2), x * .5, -.05) for x in (-.27, .27)]; schild(k, A, (0, .27, .09), (.21, .21), 0, -.05)
GER = dict(
    ram=lambda k: ramme(k, A, helmkopf(), 'tonne', Deck('tuch', [0x8a4a2e, 0x74402a], 'v', 1.2), L=1.2, B=.44, H=.52, auf=lambda k, S, s: (auf_schilde(A, 3, (.64,), (.18, .18))(k, S, s), auf_schilde(A, 2, (.24,), (.18, .18))(k, S, s)), ort=False, first=M_BRONZE, giebel=KARMIN, zeichen=False, seite=None, mast=(0, -.3)),
    cat=lambda k: katapult(k, A, 'gabel', None, aspiswand, 'schale', polster=LEIN, geschoss='stein', bock_zier=aspisbug),
    bal=lambda k: speerschleuder(k, A, 'torsion', 'bock', bogenfarbe=0x86603c, platte_=True, bug=aspisbug),
    treb=lambda k: blide(k, A, 'saeule', 'steine', 'schilde'),
    can=lambda k: kanone(k, A, 'vase', M_BRONZE, lc=KARMIN, seite='schild'),
    bomb=lambda k: bombarde(k, A, 'kammer', M_BRONZE, maul_='loewe', bett='schlitten'),
    how=lambda k: haubitze(k, A, 'glocke', M_BRONZE, lc=KARMIN),
    gat=lambda k: drehkanone(k, A, 6, M_BRONZE, schild_='rund', lc=KARMIN))
if __name__ == '__main__': los(9, GER)
