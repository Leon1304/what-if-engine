# Belagerungsgeräte von Aldermark (Volk 0) im neuen Bildstil: kräftige Eiche, Eisenbänder, Sternwappen, blaue Ziegeldächer und Schilde
#   Blender -b --factory-startup --python bannermark/blender/stilg_0.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg0
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
A = Art()
def bock_dach(k): daechlein(k, A, (0, -.02, .1), .78, .4, .2, D_T)      # Ziegeldach über dem Querbalken, der Arm schlägt dahinter an
def turmhelme(k): [spitzhut(k, A, (s * .25, 1.33, .1), .15, .3) for s in (1, -1)]
def pulverdach(k): daechlein(k, A, (0, .92, -.38), .74, .5, .22, D_T, posten=.5)
GER = dict(
    ram=lambda k: ramme(k, A, kopf_faust, 'giebel', D_T.neu(br=.4, la=.36)),
    cat=lambda k: katapult(k, A, 'bock', 'tafel', 'bretter', bock_zier=bock_dach),
    bal=lambda k: speerschleuder(k, A, 'stahl', 'karren', 'tor', bogenfarbe=STAHLB, platte_=False),
    treb=lambda k: blide(k, A, 'bock', 'kasten', 'schilde', mast=(.25, 1.55), extra=turmhelme),
    can=lambda k: kanone(k, A, 'feld', M_BRONZE, lc=T),
    bomb=lambda k: bombarde(k, A, 'kammer', EISEN, mast=(-.34, -.6), extra=pulverdach),
    how=lambda k: haubitze(k, A, 'glocke', EISEN, lc=T),
    gat=lambda k: drehkanone(k, A, 6, schild_='wappen', lc=T))
if __name__ == '__main__': los(0, GER)
