# Belagerungsgeräte der Samurai (Volk 10) im neuen Bildstil: schwarzes Lackdach mit goldenem Fisch, Bambusarme und Bambusblide, hölzerne Tate-Schildwände mit Raute, rot-schwarzer Lack, hohe Standfahnen
#   Blender -b --factory-startup --python bannermark/blender/stilg_10.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg10
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from functools import partial
from stilgkit import *
from stilextra_ostasien import z_raute, flachzeichen, ziegel, g_nobori, g_bambus
LACK, LACKROT, BAMBUS, BAMBUS2, KREME = 0x38303a, 0xb5382a, 0xc4ad58, 0xa8924a, 0xf3ead6
A = Art(holz=0x6b432a, holz2=0x8a5a38, holz3=LACK, eisen=0x6f7888, zier=M_GOLD, rad='scheibe', radfarbe=LACK, schild='eck', rand=LACK, zeichen=flachzeichen(z_raute), fahne='lang')
nobori, bambus = partial(g_nobori, zeichen=z_raute), g_bambus
def tate(k, x=(-.24, 0, .24), y=.2, z=.05):
    """Schildwand aus Brettern mit Querband"""
    for i, v in enumerate(x): schild(k, A, (v, y + .02 * (i % 2), z), (.115, .21), 0, -.1, 'eck')
def dachfisch(k):
    """Goldene Fische an beiden Firstenden"""
    for e in (1, -1): rohr(k, M_GOLD, [(0, 1.0, e * .6, .035, .03), (0, 1.07, e * .64, .04, .035), (0, 1.15, e * .6, .022, .03), (0, 1.22, e * .55, .004, .05)], 7, 2, up=(1, 0, 0))
D_LACK = ziegel([0x4a5266, 0x424a5e, 0x545c70], .3, .5, unter=0x2a2c36)
def stabrohr(k): [bambus(k, (s * .2, .52, -.5), (s * .2, .52, .42), .03) for s in (1, -1)]
GER = dict(
    ram=lambda k: ramme(k, A, kopf_hammer, 'asia', D_LACK, seite='schilde', first=LACKROT, ort=LACKROT, giebel=KREME, stamm=BAMBUS, mast=None, ms=.9, extra=lambda k: (dachfisch(k), nobori(k, (.28, .5, -.5), .85))),
    cat=lambda k: katapult(k, A, 'bock', 'streifen', tate, 'korb', geschoss='topf', mast=None, arm=BAMBUS, extra=lambda k: nobori(k, (.27, .28, -.46), .85)),
    bal=lambda k: speerschleuder(k, A, 'holz', 'bock', bogenfarbe=LACKROT, platte_=False, schirm_=lambda k: tate(k, (-.17, .17), .22, .0), mast=None, extra=lambda k: nobori(k, (-.2, .28, -.5), .8)),
    treb=lambda k: blide(k, A.neu(balken='bambus', holz=BAMBUS, holz2=BAMBUS2, hell=BAMBUS), 'dreibein', 'steine', 'tuch', mast=None, extra=lambda k: nobori(k, (.27, 1.36, .1), .55, .16, .42, zeichen=None)),
    can=lambda k: kanone(k, A, 'feld', M_BRONZE, lc=LACKROT, seite='schild', mast=None, extra=lambda k: nobori(k, (.085, .17, -.5), .76)),
    bomb=lambda k: bombarde(k, A, 'stab', 0x8a5a38, LACK, bett='balken', seite='schilde', mast=None, extra=lambda k: nobori(k, (-.24, .3, -.5), .8)),
    how=lambda k: haubitze(k, A, 'glocke', M_BRONZE, lafette_='kasten', lc=LACK, mast=None, extra=lambda k: nobori(k, (.12, .14, -.56), .9)),
    gat=lambda k: drehkanone(k, A, 6, 0x6f7888, schild_='eck', lc=LACKROT, mast=None, extra=lambda k: nobori(k, (.08, .13, -.6), .85)))
if __name__ == '__main__': los(10, GER)
