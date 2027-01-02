# Belagerungsgeräte der Karthager (Volk 11) im neuen Bildstil: Elefantenkopf mit Stoßzähnen unter rotem Zeltdach, schwere Scheibenräder, Zedernholz, Steingewicht, Rohre mit Löwenmaul, Tanit auf weiß gerandeten Rundschilden
#   Blender -b --factory-startup --python bannermark/blender/stilg_11.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg11
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
from stilextra_antike import z_tanit, flachzeichen
PURPUR, CREME = 0x862f66, 0xf0e4cc
A = Art(holz=0x8e4f2c, holz2=0xa8683c, holz3=0x5d3220, eisen=M_BRONZE, zier=M_GOLD, rad='scheibe', radfarbe=0xa8683c, schild='rund', rand=CREME, zeichen=flachzeichen(z_tanit), fahne='schweif')
def bug(k): schild(k, A, (0, .02, .02), (.16, .16), 0, -.1)
def wand_(k): [schild(k, A, (x, .2, .03 - abs(x) * .1), (.19, .19), x * .5, -.05) for x in (-.26, .26)]; schild(k, A, (0, .26, .09), (.2, .2), 0, -.05)
GER = dict(
    ram=lambda k: ramme(k, A, kopf_tier('elefant', .17, 0x8c857f, 0xf2e6c8), 'zelt', D_TUCH_T, first=M_GOLD, seite='tuch', giebel=PURPUR, zeichen=True),
    cat=lambda k: katapult(k, A, 'onager', 'tuch', wand_, 'schlinge', geschoss='feuer', bock_zier=bug),
    bal=lambda k: speerschleuder(k, A, 'torsion', 'saeule', bogenfarbe=0xa8683c, platte_=True, bug=bug),
    treb=lambda k: blide(k, A, 'turm', 'block', 'tuch'),
    can=lambda k: kanone(k, A, 'stab', M_BRONZE, lc=PURPUR, seite='schild'),
    bomb=lambda k: bombarde(k, A, 'kammer', M_BRONZE, maul_='loewe', bett='balken'),
    how=lambda k: haubitze(k, A, 'saeule', M_BRONZE, lc=PURPUR),
    gat=lambda k: drehkanone(k, A, 6, M_BRONZE, schild_='rund', lc=PURPUR))
if __name__ == '__main__': los(11, GER)
