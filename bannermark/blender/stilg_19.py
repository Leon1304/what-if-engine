# Belagerungsgeräte von Mali (Volk 19) im neuen Bildstil: Strohdach über der Ramme, lehmrote Brustwehr mit herausragenden Balken und Kegeln, Lederschilde, Goldbeschläge, Kalebasse und Trommel
#   Blender -b --factory-startup --python bannermark/blender/stilg_19.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg19
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
from stilextra_orient import z_scheibe, flachzeichen
MAHAG, DUNKELH, LEHMR, OCKER, CREME, ROTE = 0x9a5f38, 0x5a3c26, 0xc98a56, 0xe2ab33, 0xf0e4cb, 0xa8402c
A = Art(holz=MAHAG, holz2=DUNKELH, holz3=ROTE, eisen=0x7a7f88, zier=M_GOLD, balken='rund', rad='scheibe', radfarbe=DUNKELH, schild='rund', rand=CREME, muster=[T, T], zeichen=flachzeichen(z_scheibe), fahne='schweif')
def brustwehr(k):
    """Lehmrote Brustwehr mit Sprossen, drei Kegeln und einem Streifen in Spielerfarbe"""
    platte(k, LEHMR, [(-.37, 0), (.37, 0), (.35, .28), (-.35, .28)], .07, (0, 0, 0)); platte(k, T, [(-.34, .09), (.34, .09), (.335, .19), (-.335, .19)], .012, (0, 0, .04), m='t')
    for x in (-.26, 0, .26): dreh(k, [LEHMR, tint(LEHMR, 1.06)], [(.075, .26), (.06, .36), (.03, .44), (.01, .48)], 7, p=(x, 0, 0)); knauf(k, 0xf6efe0, (x, .495, 0), .026)
    for x in (-.28, -.14, 0, .14, .28): walze(k, DUNKELH, (x, .235, 0), (x, .235, .12), .018, n=5)
def trommeln(k): [dreh(k, [DUNKELH, ROTE, T, CREME, CREME], [(.045, 0), (.03, .06), (.065, .13), (.07, .17), (0, .172)], 9, p=(x, 0, 0)) for x in (-.14, .14)]
def bug(k): schild(k, A, (0, .02, .02), (.15, .15), 0, -.1)
GER = dict(
    ram=lambda k: ramme(k, A, kopf_tier('widder', c=M_BRONZE, c2=M_GOLD), 'walm', D_STROH, first=ROTE, seite='schilde', giebel=CREME, zeichen=True, ms=.9, B=.385),
    cat=lambda k: katapult(k, A, 'gabel', 'rund', brustwehr, 'korb', geschoss='topf', bock_zier=trommeln),
    bal=lambda k: speerschleuder(k, A, 'holz', 'bock', bogenfarbe=DUNKELH, platte_=True, bug=bug),
    treb=lambda k: blide(k, A, 'dreibein', 'korb', 'streifen', haspel='rad'),
    can=lambda k: kanone(k, A, 'glatt', M_BRONZE, lc=ROTE, maul_='loewe'),
    bomb=lambda k: bombarde(k, A, 'kammer', 0x6f7884, rr=.215, z1=.38, bett='schlitten', maul_='krokodil'),
    how=lambda k: haubitze(k, A, 'glocke', M_BRONZE, lc=ROTE),
    gat=lambda k: drehkanone(k, A, 6, 0x6f7888, schild_='rund', lc=ROTE, trichter='trommel'))
if __name__ == '__main__': los(19, GER)
