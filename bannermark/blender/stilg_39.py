# Belagerungsgeräte der Hunnen (Volk 39) im neuen Bildstil: aus Wagen gebaut, grobes Rundholz, geflickte Häute und Felle, lange Bogen mit Knochenplatten, gekreuzte Stangen mit Goldspitzen, Rohre wie ihre Bronzekessel
#   Blender -b --factory-startup --python bannermark/blender/stilg_39.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg39
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
HT, HT2, HT3, BLUT, KNOCHEN, DKL = 0xb98a5c, 0x9c6e46, 0xcfa87a, 0x9c3229, 0xe9dcc0, 0x6b452c
def rad_gold(k, r): dreh(k, [M_GOLD, M_GOLD, BLUT], [(r * .85, 0), (r * .75, r * .16), (r * .35, r * .16), (0, r * .3)], 10, r=(PI / 2, 0, 0))
def kreuzstangen(k, s=.3):
    """Überkreuzte Stangen wie an der Zeltspitze"""
    [(balken(k, DKL, (-e * s * .35, -s * .5, .02 * e), (e * s * .55, s * .75, .02 * e), .045), knauf(k, M_GOLD, (e * s * .56, s * .8, .02 * e), .045)) for e in (1, -1)]
def pilzgriffe(k, r=.11, z=-.1):
    """Griffe des Kessels am Rohr"""
    for e in (1, -1): balken(k, M_BRONZE, (e * r * .6, r * .8, z), (e * r * .6, r * 1.7, z), .035); [knauf(k, M_BRONZE, (e * r * .6 + x, r * 1.75, z), .034) for x in (-.05, 0, .05)]
A = Art(holz=0x7d5535, holz2=0x8f6238, holz3=DKL, hell=0xb98a5a, eisen=0x7d8794, zier=M_GOLD, fell=0x6a4a33, balken='rund', rad='speichen', speichen=7, radfarbe=0x8a4a30, schild='rund', rand=DKL, zeichen=rad_gold, fahne='schweif', spitze=lambda k: kreuzstangen(k, .17))
D_H = D_LEDER.neu(c=[HT, HT2, HT3])
GER = dict(
    ram=lambda k: ramme(k, A, kopf_tier('wolf', .16, EISEN), 'spitz', D_H, L=1.16, B=.45, H=.6, seite='fell', giebel=HT2, ms=1.1),
    cat=lambda k: katapult(k, A, 'gabel', 'fell', 'streifen', 'korb', polster=BLUT, geschoss='feuer', bock_zier=lambda k: kreuzstangen(k, .34)),
    bal=lambda k: speerschleuder(k, A, 'rueck', 'bock', bogenfarbe=KNOCHEN, bug=lambda k: kreuzstangen(k, .22)),
    treb=lambda k: blide(k, A, 'bock', 'korb', 'streifen', 'feuer'),
    can=lambda k: kanone(k, A, 'stab', HT2, lc=0x7d5535),
    bomb=lambda k: bombarde(k, A, 'glocke', M_BRONZE, seite='streifen', bett='schlitten', am_rohr=lambda k: pilzgriffe(k, .2, -.2)),
    how=lambda k: haubitze(k, A, 'vase', M_BRONZE, lc=0x7d5535, am_rohr=lambda k: pilzgriffe(k, .14, -.05)),
    gat=lambda k: drehkanone(k, A, 5, 0x7f8a98, schild_='rund', lc=0x7d5535, trichter='trommel'))
if __name__ == '__main__': los(39, GER)
