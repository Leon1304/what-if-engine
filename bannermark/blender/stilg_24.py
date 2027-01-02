# Belagerungsgeräte der Chinesen zur Ming-Zeit (Volk 24) im neuen Bildstil: rot lackierte Gestelle mit Goldbeschlag, gelbes Glasurdach auf der Ramme, Dreifachbogen, Zugblide mit grünem Dächlein, Drachen- und Tigermäuler, Bombarde auf Steinbett
#   Blender -b --factory-startup --python bannermark/blender/stilg_24.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg24
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
from stilextra_ostasien import z_wolke, flachzeichen, ziegel
ROTL, ROTD, GELB, GRUENB, KREME = 0xa8352a, 0x7c2820, 0xdfa83a, 0x2f8a68, 0xf3ead6
A = Art(holz=ROTL, holz2=0xbf4a38, holz3=ROTD, eisen=0x6f7888, zier=M_GOLD, rad='speichen', speichen=10, radfarbe=0x7a4a2e, schild='wappen', rand=M_GOLD, zeichen=flachzeichen(z_wolke), fahne='spitz')
D_GELBG = ziegel([0xdca02c, 0xc99124, 0xe8b040], .24, .36, unter=0x6a4612); D_GRUENG = ziegel([0x3f8f6a, 0x35805d, 0x4b9d77], .24, .36, unter=0x1e4434)
def setzschild(k):
    """Breite Setzschilde mit Zinnen"""
    for x in (-.25, 0, .25): schild(k, A, (x, .2 + (.05 if x == 0 else 0), .03), (.118, .2), 0, -.1, 'eck')
def bug(k): schild(k, A, (0, .03, .02), (.14, .16), 0, -.1, 'rund')
def raketen(k):
    """Köcher mit Feuerpfeilen hinten am Wagen"""
    walze(k, 0x7a4a2e, (.27, .3, -.34), (.3, .62, -.4), .07, .085, 9); [(walze(k, KREME, (.29 + a, .6, -.39 + b), (.3 + a * 1.6, .8, -.42 + b * 1.6), .012, n=4), walze(k, A.eisen, (.3 + a * 1.6, .8, -.42 + b * 1.6), (.3 + a * 1.8, .88, -.43 + b * 1.8), .018, .001, 4)) for a, b in ((.03, .02), (-.03, .03), (0, -.04), (.04, -.02))]
GER = dict(
    ram=lambda k: ramme(k, A, kopf_tier('loewe', .17, M_GOLD, KREME, maehne=ROTL), 'asia', D_GELBG.neu(br=.32, la=.5), seite='tafel', first=0xb87f1c, ort=0xb87f1c, giebel=GRUENB, stamm=0x7a4a2e, ms=1.36),
    cat=lambda k: katapult(k, A, 'gabel', 'streifen', setzschild, 'korb', polster=M_GOLD, geschoss='feuer', arm=0xc4ad58, extra=raketen),
    bal=lambda k: speerschleuder(k, A, 'drei', 'karren', bogenfarbe=0x8a5a2e, platte_=False, schirm_='bretter', bug=None),
    treb=lambda k: blide(k, A, 'tor', 'steine', 'tuch', 'feuer', deck=D_GRUENG, arm=0xc4ad58),
    can=lambda k: kanone(k, A, 'kammer', M_BRONZE, maul_='drache', maulfarbe=M_GOLD, lc=ROTL, lafette_='geschnitzt', seite='schild'),
    bomb=lambda k: bombarde(k, A, 'feld', 0x59606e, zier=M_GOLD, bett='stein', seite='streifen', maul_='tiger', maulfarbe=M_GOLD),
    how=lambda k: haubitze(k, A, 'vase', M_BRONZE, lafette_='schlitten', lc=ROTL, seite='schild'),
    gat=lambda k: drehkanone(k, A, 10, M_BRONZE, schild_='zinnen', lc=ROTL, trichter='kasten'))
if __name__ == '__main__': los(24, GER)
