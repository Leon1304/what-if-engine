# Belagerungsgeräte der Inder/Moguln (Volk 37) im neuen Bildstil: Elefantenkopf mit Stirnschmuck am Rammbock, roter Sandstein mit weißen Blattzinnen, Tigermäuler aus Bronze, Buckelschilde, safrangelbe Quasten
#   Blender -b --factory-startup --python bannermark/blender/stilg_37.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg37
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
from stilextra_orient import z_sonne, flachzeichen
TEAK, PALIS, SAND, SAFRAN, MARMOR, WEINROT = 0x8a5232, 0x5e3424, 0xb5573f, 0xe8a02e, 0xf2ebe0, 0x8c3040
A = Art(holz=TEAK, holz2=PALIS, holz3=SAFRAN, eisen=0x7a828e, zier=M_GOLD, rad='sonne', radfarbe=WEINROT, schild='rund', rand=M_GOLD, muster=[T, T], zeichen=flachzeichen(z_sonne), fahne='schweif')
def brustwehr(k):
    """Rote Brustwehr mit weißem Band und drei Blattzinnen"""
    platte(k, SAND, [(-.36, 0), (.36, 0), (.36, .24), (-.36, .24)], .04, (0, 0, 0)); platte(k, MARMOR, [(-.37, .2), (.37, .2), (.37, .255), (-.37, .255)], .055, (0, 0, 0)); platte(k, T, [(-.33, .04), (.33, .04), (.33, .18), (-.33, .18)], .012, (0, 0, .025), m='t')
    for x in (-.24, 0, .24): platte(k, MARMOR, [(x - .09, .25), (x + .09, .25), (x + .095, .34), (x + .045, .4), (x, .45), (x - .045, .4), (x - .095, .34)], .04, (0, 0, 0))
def quasten(k): [(k.beam(PALIS, (x, 0, 0), (x, .14, 0), .03, .03, 0), dreh(k, M_GOLD, [(.03, .13), (.055, .18), (.045, .23), (.012, .28), (0, .33)], 9, p=(x, 0, 0)), dreh(k, [SAFRAN, 0xc8506e], [(.03, .1), (.035, .03), (0, -.04)], 7, p=(x, 0, .03))) for x in (-.14, .14)]
def bug(k): schild(k, A, (0, .02, .02), (.15, .15), 0, -.1)
GER = dict(
    ram=lambda k: ramme(k, A, kopf_tier('elefant', c=M_BRONZE, c2=M_GOLD), 'tonne', D_T, first=SAFRAN, seite='tuch', giebel=SAND, zeichen=True, ms=1.1, B=.4, raeder_=dict(art='speichen')),
    cat=lambda k: katapult(k, A, 'bock', 'rund', brustwehr, 'schale', geschoss='topf', bock_zier=quasten),
    bal=lambda k: speerschleuder(k, A, 'stahl', 'karren', bogenfarbe=0x7a828e, platte_=True, bug=bug),
    treb=lambda k: blide(k, A, 'bock', 'block', 'tuch', haspel='rad'),
    can=lambda k: kanone(k, A, 'feld', M_BRONZE, lc=WEINROT, maul_='tiger'),
    bomb=lambda k: bombarde(k, A.neu(rad='speichen'), 'stab', 0x6f7884, rr=.215, bett='balken', seite='tuch', maul_='tiger'),
    how=lambda k: haubitze(k, A, 'vase', M_BRONZE, lc=WEINROT),
    gat=lambda k: drehkanone(k, A, 6, M_BRONZE, schild_='rund', lc=WEINROT, trichter='trommel'))
if __name__ == '__main__': los(37, GER)
