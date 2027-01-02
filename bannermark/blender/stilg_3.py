# Belagerungsgeräte von Glutmoor (Volk 3) im neuen Bildstil: schwarzes knorriges Moorholz mit Kupferbeschlägen, Stachelblech, Glutkörbe als Geschoss, Kupferrohre als Drachenmaul
#   Blender -b --factory-startup --python bannermark/blender/stilg_3.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg3
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
def flammen_(k, r, c=M_KUPFER): bild(k, r, [(0, -.85), (.5, -.6), (.6, -.1), (.3, .0), (.05, .95), (-.3, .2), (-.6, -.1), (-.5, -.6)], c)
def schlotkopf(k, s=1.):
    """Kleiner Kupferschlot mit Glut"""
    dreh(k, [0x3c3634, M_KUPFER, M_KUPFER, 0x3c3634], [(.07 * s, -.03), (.06 * s, .06 * s), (.045 * s, .18 * s), (.065 * s, .2 * s), (.06 * s, .24 * s)], 9); knauf(k, 0xffa03a, (0, .24 * s, 0), .05 * s, 'g')
A = Art(holz=0x54402e, holz2=0x664c36, holz3=0x38291e, hell=0x80603f, eisen=M_KUPFER, zier=M_KUPFER, balken='knorrig', rad='kreuz', radfarbe=0x46342a, schild='wappen', rand=M_KUPFER, zeichen=flammen_, fahne='schwalbe', spitze=lambda k: schlotkopf(k, .5))
GER = dict(
    ram=lambda k: ramme(k, A.neu(spitze=None), kopf_tier('drache', .17, M_KUPFER, 0x3c3634), 'panzer', D_KUPFER.neu(c=[M_KUPFER, 0x9c5230]), L=1.2, B=.44, H=.54, y=.46, ort=False, seite='bretter', zeichen=False, auf=auf_stacheln(0x6a7482, 2), mast=(0, -.3), ms=1.),
    cat=lambda k: katapult(k, A, 'gabel', 'tafel', 'schilde', 'schale', polster=0x3c3634, geschoss='feuer', bock_zier=lambda k: schlotkopf(k, .8)),
    bal=lambda k: speerschleuder(k, A, 'stahl', 'bock', bogenfarbe=M_KUPFER),
    treb=lambda k: blide(k, A, 'saeule', 'fass', 'schilde', geschoss='feuer'),
    can=lambda k: kanone(k, A, 'kammer', M_KUPFER, maul_='drache', maulfarbe=0xff8a2a, lc=0x54402e),
    bomb=lambda k: bombarde(k, A, 'stab', 0x5a5f6a, seite='bretter', z1=.45, maul_='drache', maulfarbe=0xff8a2a),
    how=lambda k: haubitze(k, A, 'vase', M_KUPFER, lc=0x54402e),
    gat=lambda k: drehkanone(k, A, 8, M_KUPFER, schild_='wappen', trichter='trommel', lc=0x54402e))
if __name__ == '__main__': los(3, GER)
