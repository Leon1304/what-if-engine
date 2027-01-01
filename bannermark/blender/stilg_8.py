# Belagerungsgeräte der Römer (Volk 8) im neuen Bildstil: Widder unter dem Schildkrötendach (testudo arietaria), Onager, Scorpio, bronzene Beschläge, Scuta und Adler; die Pulverwaffen in derselben Formensprache
#   Blender -b --factory-startup --python bannermark/blender/stilg_8.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg8
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
from stilb_8 import adler_frei
PURPUR, MARMOR_ = 0x9a3b2c, 0xe9dcc0
A = Art(holz=0x7d4a2c, holz2=0x93602f, holz3=0x5a3320, eisen=M_BRONZE, zier=M_GOLD, rad='speichen', speichen=8, radfarbe=PURPUR, schild='eck', rand=M_BRONZE, zeichen=adler_, fahne='vexillum', spitze=lambda k: adler_frei(k, (0, -.02, 0), .14, c=M_GOLD))
def adlerbug(k): adler_frei(k, (0, -.02, 0), .26, c=M_GOLD)
GER = dict(
    ram=lambda k: ramme(k, A, kopf_tier('widder', .19, tint(M_BRONZE, .8), tint(M_GOLD, 1.3)), 'panzer', Deck('tuch', [0x8a4a2e, 0x7a4028], 'v', .5), L=1.16, B=.42, H=.56, y=.44, auf=auf_schilde(A, 4, (.34, .7), (.138, .15)), ort=False, first=M_BRONZE, giebel=PURPUR, zeichen=False, seite=None, raeder_=dict(art='scheibe'), mast=(0, -.28)),
    cat=lambda k: katapult(k, A, 'onager', None, 'schilde', 'schlinge', polster=LEIN, bock_zier=adlerbug),
    bal=lambda k: speerschleuder(k, A, 'torsion', 'saeule', bogenfarbe=PURPUR),
    treb=lambda k: blide(k, A, 'turm', 'blei', 'schilde'),
    can=lambda k: kanone(k, A, 'saeule', M_BRONZE, maul_='loewe', lc=PURPUR),
    bomb=lambda k: bombarde(k, A, 'kammer', M_BRONZE, am_rohr=None, bett='stein'),
    how=lambda k: haubitze(k, A, 'glocke', M_BRONZE, lc=PURPUR),
    gat=lambda k: drehkanone(k, A, 6, M_BRONZE, schild_='eck', lc=PURPUR))
if __name__ == '__main__': los(8, GER)
