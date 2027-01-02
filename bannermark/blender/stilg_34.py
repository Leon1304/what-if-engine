# Belagerungsgeräte der Gallier (Volk 34) im neuen Bildstil: rohe Rundhölzer, Flechtwände, Fell- und Strohdächer, Eberkopf mit Borsten, lange Ovalschilde mit Wirbel, Bronzerohre mit Carnyx-Maul
#   Blender -b --factory-startup --python bannermark/blender/stilg_34.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg34
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
from stilextra_antike import z_rad, z_eber, flachzeichen
OCKER, CREME, MOOS = 0xc98a3a, 0xf0e4cc, 0x4f6a3c
A = Art(holz=0x7a5030, holz2=0x96683e, holz3=0x54351f, balken='rund', eisen=0x6f7888, zier=M_BRONZE, rad='scheibe', radfarbe=0x96683e, schild='oval', rand=M_BRONZE, zeichen=flachzeichen(z_rad), fahne='schweif')
def bug(k): schild(k, A, (0, .04, .02), (.13, .2), 0, -.1)
def wand_(k): [schild(k, A, (x, .19, .03), (.12, .2), 0, -.05, muster=None if x else [OCKER]) for x in (-.27, 0, .27)]
def hoerner(k): [balken(k, 0x5f3c24, (s * -.1, .92, z), (s * .2, 1.22, z), .07) for s in (1, -1) for z in (.6,)]
GER = dict(
    ram=lambda k: ramme(k, A, kopf_tier('eber', .18, 0x6a4a34, 0xf2e6c8, maehne=0x3a2418), 'giebel', D_STROH, H=.48, seite='flecht', giebel=CREME, zeichen=True, extra=hoerner, ms=.62),
    cat=lambda k: katapult(k, A, 'joch', 'flecht', wand_, 'korb', polster=FELL_BRAUN, geschoss='feuer'),
    bal=lambda k: speerschleuder(k, A, 'holz', 'bock', bogenfarbe=0x6b4428, platte_=True, bug=bug),
    treb=lambda k: blide(k, A, 'dreibein', 'steine', 'schilde'),
    can=lambda k: kanone(k, A, 'vase', M_BRONZE, maul_='wolf', maulfarbe=M_BRONZE, lc=MOOS, seite='schild'),
    bomb=lambda k: bombarde(k, A, 'stab', 0x8a5a34, bett='balken', schirm_='flecht'),
    how=lambda k: haubitze(k, A, 'glocke', M_BRONZE, lc=MOOS),
    gat=lambda k: drehkanone(k, A, 6, M_BRONZE, schild_='oval', lc=MOOS))
if __name__ == '__main__': los(34, GER)
