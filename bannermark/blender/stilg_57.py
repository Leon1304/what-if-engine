# Belagerungsgeräte der Hethiter (Volk 57) im neuen Bildstil: Steinlöwen als Wangen, Räder mit sechs breiten Speichen, Stierkopf und Rundzinnen, Achterschilde, basaltgraue Blöcke
#   Blender -b --factory-startup --python bannermark/blender/stilg_57.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg57
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
from stilextra_antike import z_hirsch, flachzeichen
ZIMT, KREIDE, BASALT = 0x94482c, 0xefe2c8, 0x8f8a84
A = Art(holz=0x84502c, holz2=0x9c643a, holz3=0x583420, eisen=M_BRONZE, zier=M_GOLD, rad='speichen', speichen=6, radfarbe=0x9c643a, schild='acht', rand=M_BRONZE, zeichen=flachzeichen(z_hirsch), fahne='spitz')
def bug(k): schild(k, A, (0, .03, .02), (.14, .2), 0, -.1)
def wand_(k): [schild(k, A, (x, .2, .03), (.13, .2), 0, -.05, muster=None if x else [KREIDE]) for x in (-.28, 0, .28)]
def zungen(k):      # Rundzinnen längs auf dem Dach wie auf den Mauern von Hattuscha
    for e in (1, -1):
        for i in range(5): z = -.44 + i * .22; koerper(k, [(e * .36 + x, y, z + w) for x in (-.03, .03) for w, y in ((-.085, .94), (.085, .94), (.085, 1.06), (.05, 1.14), (-.05, 1.14), (-.085, 1.06))], [(0, 1, 2, 3, 4, 5), (11, 10, 9, 8, 7, 6)] + [(j, (j + 1) % 6, (j + 1) % 6 + 6, j + 6) for j in range(6)], tint(ZIEGEL, .8 if i % 2 else .95), 't')
GER = dict(
    ram=lambda k: ramme(k, A, kopf_tier('stier', .18, M_BRONZE, KREIDE), 'flach', D_LEDER, H=.36, seite='schilde', first=M_BRONZE, giebel=ZIMT, zeichen=True, extra=zungen),
    cat=lambda k: katapult(k, A, 'gabel', 'fell', wand_, 'schale', polster=ZIMT, geschoss='stein', bock_zier=bug),
    bal=lambda k: speerschleuder(k, A, 'rueck', 'bock', bogenfarbe=ZIMT, platte_=True, bug=bug),
    treb=lambda k: blide(k, A, 'turm', 'fels', 'schilde'),
    can=lambda k: kanone(k, A, 'glatt', M_BRONZE, lc=ZIMT, maul_='loewe', maulfarbe=M_BRONZE, seite='schild'),
    bomb=lambda k: bombarde(k, A, 'stab', EISEN, maul_='loewe', maulfarbe=BASALT, bett='stein'),
    how=lambda k: haubitze(k, A, 'saeule', EISEN, lc=ZIMT),
    gat=lambda k: drehkanone(k, A, 6, EISEN, schild_='acht', lc=ZIMT))
if __name__ == '__main__': los(57, GER)
