# Belagerungsgeräte der Sonnharen (Volk 1) im neuen Bildstil: Sonnensegel statt Dächer, goldene Sonnenräder, Löwenkopf, Messingrohre mit Sonnenscheibe
#   Blender -b --factory-startup --python bannermark/blender/stilg_1.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg1
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
CREME, OCKER, TUERKIS = 0xf3e6c8, 0xb9803f, 0x2f9a92
def strahlen(k, r=.16, S=(0, PI)):
    """Aufrechte Sonne als Aufsatz, von beiden Seiten zu sehen"""
    for s in S:
        with k.at((0, r * .8, 0), s): sonne_(k, r)
A = Art(holz=0xa8713f, holz2=0xc08b52, holz3=0x7d5130, hell=0xd9ab6c, eisen=M_BRONZE, zier=M_GOLD, rad='sonne', radfarbe=0xb9803f, schild='rund', rand=M_GOLD, zeichen=sonne_, fahne='schwalbe', spitze=lambda k: strahlen(k, .085))
GER = dict(
    ram=lambda k: ramme(k, A.neu(spitze=None, speichen=5), kopf_tier('loewe', .18, M_GOLD, M_BRONZE), 'zelt', D_TUCH.neu(br=.7, la=.7), L=1.2, B=.42, H=.54, ms=1.2, seite=None, giebel=CREME, auf=None),
    cat=lambda k: katapult(k, A, 'joch', 'tuch', 'tuch', 'korb', polster=T, geschoss='topf', bock_zier=lambda k: strahlen(k, .15, (0,))),
    bal=lambda k: speerschleuder(k, A, 'rueck', 'karren', bogenfarbe=CREME, bug=lambda k: strahlen(k, .1)),
    treb=lambda k: blide(k, A, 'dreibein', 'korb', 'tuch', am_arm=None),
    can=lambda k: kanone(k, A, 'vase', M_BRONZE, maul_='loewe', lc=OCKER),
    bomb=lambda k: bombarde(k, A, 'glocke', M_BRONZE, bett='schlitten'),
    how=lambda k: haubitze(k, A, 'vase', M_GOLD, lc=OCKER),
    gat=lambda k: drehkanone(k, A, 7, M_BRONZE, schild_='rund', muster=[T, CREME], lc=OCKER))
if __name__ == '__main__': los(1, GER)
