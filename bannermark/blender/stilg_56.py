# Belagerungsgeräte der Ungarn (Volk 56) im neuen Bildstil: geschnitztes Holz mit bunten Rosetten, rote Ziegeldächer, goldener Greifvogel, rot-weiße Streifen, Husarenschilde, schwere Bombarde wie die des Gießers Orbán
#   Blender -b --factory-startup --python bannermark/blender/stilg_56.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg56
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
PAPR, GRUENW, LEINEN, DKL = 0xa8352a, 0x3f7048, 0xf0e6cf, 0x5f3d28
def tulpe(k, r): [dreh(k, c, [(r * a, z), (r * b, z + .012), (0, z + .016)], n, r=(PI / 2, w, 0)) for c, a, b, z, n, w in ((M_GOLD, .85, .75, 0, 6, 0), (PAPR, .6, .5, .012, 6, .5), (M_GOLD, .2, .15, .026, 6, 0))]
def federspitze(k): knauf(k, M_GOLD, (0, 0, 0), .035); [rohr(k, c, [(x, .0, 0, .006, .006), (x * 2.2, .11, -.02, .02, .006), (x * 3.4, .2, -.05, .004, .003)], 5, 2, mt(c)) for x, c in ((-.016, LEINEN), (.016, T))]
def adler_(k): tier(k, 'adler', M_GOLD, .1, (0, .05, .05), 0xd9a040)
A = Art(holz=0x8a5a36, holz2=0x9c6a40, holz3=DKL, hell=0xbf9160, eisen=0x7d8794, zier=M_GOLD, balken='schnitz', rad='speichen', speichen=8, radfarbe=PAPR, schild='tartsche', zeichen=tulpe, fahne='zungen' if 0 else 'schwalbe', spitze=federspitze)
D_ROT = D_TON.neu(c=[0xc25a3c, 0xb8523a, 0xcf6c4a])
GER = dict(
    ram=lambda k: ramme(k, A.neu(speichen=6, balken='kant'), kopf_tier('adler', .17, M_GOLD, 0xb8742c), 'giebel', D_ROT, L=1.14, B=.42, H=.52, seite='tafel', giebel=LEINEN, ms=1.3),
    cat=lambda k: katapult(k, A, 'joch', 'tafel', 'streifen', 'schale', polster=PAPR, geschoss='kugel'),
    bal=lambda k: speerschleuder(k, A, 'stahl', 'saeule', bug=adler_),
    treb=lambda k: blide(k, A.neu(balken='kant'), 'turm', 'kasten', 'tafel', 'stein', deck=D_ROT.neu(br=.16, la=.16)),
    can=lambda k: kanone(k, A, 'feld', M_BRONZE, lc=PAPR),
    bomb=lambda k: bombarde(k, A, 'kammer', M_BRONZE, seite='streifen'),
    how=lambda k: haubitze(k, A, 'glocke', M_BRONZE, lc=PAPR),
    gat=lambda k: drehkanone(k, A, 6, 0x7f8a98, schild_='wappen', lc=PAPR))
if __name__ == '__main__': los(56, GER)
