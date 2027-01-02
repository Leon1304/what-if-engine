# Belagerungsgeräte der Mongolen (Volk 15) im neuen Bildstil: weiße Filzdecken wie eine Jurte mit Sternhaube, hohe orange Karrenräder, Rossschweif-Feldzeichen, Hornbogen, Blide mit Zugseilen
#   Blender -b --factory-startup --python bannermark/blender/stilg_15.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg15
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
ORANGE, LACK, FILZ, BLAU, ROSS = 0xc4602c, 0x96352a, 0xf2ecdd, 0x2f62ac, 0x2f2723
def mondsonne(k, r): bild(k, r, [(-.85, .1), (-.5, -.5), (0, -.72), (.5, -.5), (.85, .1), (.45, -.18), (0, -.32), (-.45, -.18)]) if 0 else None; dreh(k, M_GOLD, [(r * .62, 0), (r * .5, r * .16), (0, r * .22)], 10, r=(PI / 2, 0, 0)); [knauf(k, M_GOLD, (math.sin(a) * r * .85, math.cos(a) * r * .85, r * .06), r * .16) for a in [i / 6 * TAU for i in range(6)]]
def tug(k, s=.15):
    """Rossschweif auf der Stangenspitze"""
    dreh(k, M_GOLD, [(.02, -.01), (s * .42, .0), (s * .42, .02), (.02, .03), (.0, s * .75)], 7); [balken(k, ROSS if i % 2 else FILZ, (math.sin(a) * s * .34, .0, math.cos(a) * s * .34), (math.sin(a) * s * .5, -s * 1.3, math.cos(a) * s * .5), s * .22, s * .18) for i, a in enumerate([j / 6 * TAU for j in range(6)])]
def zugseile(k):
    """Lange Seile der Schlepperblide am Gegenende"""
A = Art(holz=LACK, holz2=ORANGE, holz3=0x7a4a2c, hell=0xc99a62, eisen=0x7d8794, zier=M_GOLD, fell=FELL_BRAUN, balken='kant', rad='speichen', speichen=10, radfarbe=ORANGE, schild='rund', rand=0x6b3f28, zeichen=mondsonne, fahne='schweif', spitze=tug)
D_F = D_TUCH.neu(c=[FILZ, tint(FILZ, .93)])
GER = dict(
    ram=lambda k: ramme(k, A.neu(speichen=5), kopf_tier('widder', .16, M_BRONZE, M_GOLD), 'tonne', D_F, L=1.18, B=.45, H=.56, seite=None, giebel=BLAU, ms=1.6),
    cat=lambda k: katapult(k, A, 'joch', 'tuch', 'fell', 'korb', polster=BLAU, geschoss='feuer'),
    bal=lambda k: speerschleuder(k, A, 'rueck', 'karren', bogenfarbe=0xe9d9b2),
    treb=lambda k: blide(k, A, 'dreibein', 'steine', 'tuch', am_arm=None),
    can=lambda k: kanone(k, A, 'vase', M_BRONZE, lc=ORANGE),
    bomb=lambda k: bombarde(k, A, 'glocke', M_BRONZE, seite='schilde'),
    how=lambda k: haubitze(k, A, 'kammer', 0x75808f, lc=ORANGE),
    gat=lambda k: drehkanone(k, A, 6, 0x7f8a98, schild_='rund', lc=ORANGE))
if __name__ == '__main__': los(15, GER)
