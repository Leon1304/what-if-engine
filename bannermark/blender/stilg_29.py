# Belagerungsgeräte der Engländer (Volk 29) im neuen Bildstil: schwarze Eiche mit weißem Putzgiebel und Ziegeldach wie ein Tudorhaus, goldener Löwenkopf, mannshoher Langbogen als Speerschleuder, Eichenschirm mit Schießscharten, Wappenschilde mit Georgskreuz; die große Blide heißt Warwolf; spät Lafetten in Dienstgrün
#   Blender -b --factory-startup --python bannermark/blender/stilg_29.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg29
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
from stilextra_nordwest import ROSEN
SCHW, EIBE, PUTZW, ROT29 = 0x33302f, 0xb9803f, 0xfbf5e6, 0xb03028; ZIEG29 = Deck('schindel', [0xa3623f, 0x8a4f35, 0xba7a52], br=.42, la=.42, hell=(.9, 1.1), dick=.06); OLIV = 0x5f6b48
def loewe_(k, r): [bild(k, r, P, M_GOLD if i == 2 else c, .012 + i * .006) for i, (P, c) in enumerate(ROSEN)]
def georg_(k, r): [balken(k, PUTZW, a, b, r * .36, r * .14) for a, b in (((-r, 0, 0), (r, 0, 0)), ((0, -r * 1.1, .002), (0, r * 1.1, .002)))]
A = Art(holz=0x6b4a30, holz2=SCHW, holz3=0x453830, hell=0xb98a54, eisen=0x7f8a9a, zier=M_GOLD, rad='speichen', speichen=8, balken='kant', schild='wappen', rand=0x8f99a8, zeichen=loewe_, fahne='vexillum')
def tudorgiebel(k):
    """Weiße Giebel mit schwarzen Ständern wie am Haus"""
    for z, s in ((.615, 1), (-.615, -1)): [balken(k, SCHW, (x, .6, z), (x, 1.02 - abs(x) * 1.15, z), .035, .03, fase=0) for x in (-.15, 0, .15)]; balken(k, SCHW, (-.3, .6, z), (.3, .6, z), .045, .04, fase=0)
def eichenschirm(k):
    """Bohlenwand mit Schießscharten und Löwenschild"""
    [balken(k, A.holz if i % 2 else 0x7a5638, (-.33 + i * .11, .28, .31), (-.33 + i * .11, .74 - .03 * (i % 2), .26), .105, .05) for i in range(7)]; [balken(k, SCHW, (-.4, y, .335 - (y - .28) * .11), (.4, y, .335 - (y - .28) * .11), .05, .03) for y in (.36, .66)]; [balken(k, 0x171312, (x, .44, .325), (x, .6, .31), .03, .03, fase=0) for x in (-.24, .24)]; schild(k, A, (0, .52, .36), (.11, .14), rx=-.1)
def kopf_loewe29(k, A): ring(k, A.eisen, (0, 0, .0), (0, 0, 1), .135, .1, .08, 10); tier(k, 'loewe', M_GOLD, .17, (0, 0, .11), 0xf2e6c8, maehne=0xc08a2c)
def georgsschild(k): schild(k, A, (0, .0, .1), (.15, .18), zeichen=georg_)
GER = dict(
    ram=lambda k: ramme(k, A.neu(zeichen=georg_), kopf_loewe29, 'giebel', ZIEG29, L=1.12, B=.385, H=.56, y=.5, ort=SCHW, first=0x8a4f35, ms=1.25, giebel=PUTZW, zeichen=False, seite='bretter', extra=tudorgiebel),
    cat=lambda k: katapult(k, A, 'onager', 'bretter', eichenschirm, 'loeffel', polster=ROT29),
    bal=lambda k: speerschleuder(k, A, 'holz', 'karren', platte_=georgsschild, bogenfarbe=EIBE, w=.6),
    treb=lambda k: blide(k, A.neu(zeichen=georg_), 'turm', 'block', 'schilde', am_arm=None, haspel='rad'),
    can=lambda k: kanone(k, A, 'feld', 0x3f444e, zier=M_GOLD, lc=0x8a5030, lafette_='wangen', seite='schild'),
    bomb=lambda k: bombarde(k, A, 'kammer', 0x59606d, zier=M_GOLD, maul_=None, bett='schlitten', seite='tafel'),
    how=lambda k: haubitze(k, A, 'glatt', 0x59606d, zier=M_GOLD, lc=OLIV, lafette_='kasten', seite='schild'),
    gat=lambda k: drehkanone(k, A, 8, 0x7f8896, schild_='wappen', lc=OLIV, lafette_='kasten', zeichen=True, trichter='kasten'))
if __name__ == '__main__': los(29, GER)
