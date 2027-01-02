# Belagerungsgeräte von Weitgras (Volk 4) im neuen Bildstil: helles Rundholz, hohe leichte Räder, Grasdach, Bisonkopf mit weiten Hörnern, Hörnerpaare auf allen Böcken, wehende Bänder
#   Blender -b --factory-startup --python bannermark/blender/stilg_4.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg4
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
ELF, GRAS, OCK, LEDER_ = 0xf0e6cf, 0xdfbd68, 0xd08a34, 0xc79a68
def bunt(k, cs, P, *a, **kw):
    """rohr mit eigener Farbe je Abschnitt (gleiche Nachbarn in einem Stück)"""
    i = 0; L = len(P) - 1; C = [cs[min(j, len(cs) - 1)] for j in range(L)]
    while i < L:
        j = i + 1
        while j < L and C[j] == C[i]: j += 1
        rohr(k, C[i], P[i:j + 1], *a, **kw); i = j
def hoernerpaar(k, s=.3, c=ELF):
    for e in (1, -1): bunt(k, [c, c, c, 0x6a5a48], [(0, 0, 0, s * .15, s * .15), (e * s * .5, s * .02, 0, s * .13, s * .13), (e * s * .85, s * .35, 0, s * .09, s * .09), (e * s * .75, s * .85, 0, s * .01, s * .01)], 7, 2, up=(0, 0, 1))
def hornzeichen(k, r, c=0xb5522c): [balken(k, c, (e * a * r, b * r, 0), (e * x * r, y * r, 0), r * .24, r * .12) for e in (1, -1) for a, b, x, y in ((0, -.25, .6, -.2), (.55, -.25, .8, .3), (.8, .25, .65, .75))]
A = Art(holz=0xa87a48, holz2=0xb98a56, holz3=0x8a5f38, hell=0xd8b380, eisen=M_BRONZE, zier=M_BRONZE, fell=0x6a4630, balken='rund', rad='speichen', speichen=10, radfarbe=0xa87a48, schild='rund', rand=0x8a5f38, zeichen=hornzeichen, fahne='schweif', spitze=lambda k: hoernerpaar(k, .13))
GER = dict(
    ram=lambda k: ramme(k, A.neu(spitze=None), kopf_tier('bueffel', .16, 0x6a4630, ELF), 'tonne', D_STROH, L=1.2, B=.38, H=.54, seite='tuch', giebel=0x8a5f38, zeichen=False, ms=.8),
    cat=lambda k: katapult(k, A, 'joch', 'tuch', 'fell', 'korb', polster=LEDER_, geschoss='dorn', bock_zier=lambda k: hoernerpaar(k, .34)),
    bal=lambda k: speerschleuder(k, A, 'rueck', 'karren', bogenfarbe=ELF, bug=lambda k: hoernerpaar(k, .24)),
    treb=lambda k: blide(k, A, 'dreibein', 'korb', 'tuch'),
    can=lambda k: kanone(k, A, 'feld', M_BRONZE, lc=0xa87a48),
    bomb=lambda k: bombarde(k, A, 'kammer', M_BRONZE, seite='tuch'),
    how=lambda k: haubitze(k, A, 'glocke', M_BRONZE, lc=0xa87a48),
    gat=lambda k: drehkanone(k, A, 6, 0x7f8a98, schild_='rund', lc=0xa87a48))
if __name__ == '__main__': los(4, GER)
