# Belagerungsgeräte von Joseon (Volk 21) im neuen Bildstil: Ramme als Schildkrötenschiff mit Eisenstacheln und Drachenkopf, Kasten voller Feuerpfeile am Katapult, Hornbogen, Ziegeldach auf der Blide, Bronzerohre mit Wülsten, Tigerfratzen auf runden Schilden
#   Blender -b --factory-startup --python bannermark/blender/stilg_21.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg21
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
from stilextra_ostasien import z_bluete, flachzeichen, ziegel
ROTL, GRUENB, DUNKEL, KREME = 0xa23c2c, 0x2f8a68, 0x4a3a34, 0xf3ead6
A = Art(holz=0x7a4a30, holz2=0x97603c, holz3=DUNKEL, eisen=0x6f7888, zier=M_GOLD, rad='speichen', speichen=8, radfarbe=ROTL, schild='rund', rand=ROTL, zeichen=flachzeichen(z_bluete), fahne='spitz')
D_PANZ = D_STEIN.neu(art='platte', c=[0x565c68, 0x4b515c, 0x626874], br=.34, la=.42, unter=0x2c3038); D_JG = ziegel([0x56585e, 0x4b4d53, 0x616369], .26, .4, unter=0x2c3038)
def pfeilkasten(k, x=0., y=.3, z=.0, w=.27, h=.17, n=7, r=4, rx=-.3):
    """Kasten mit Feuerpfeilen wie auf der Hwacha"""
    with k.at((x, y, z), 0, 1, rx):
        balken(k, DUNKEL, (0, 0, -.1), (0, 0, .07), 2 * w, 2 * h, up=(0, 1, 0)); [balken(k, ROTL, (s * (w + .012), 0, -.11), (s * (w + .012), 0, .09), .03, 2 * h + .05, up=(0, 1, 0)) for s in (1, -1)]; [balken(k, ROTL, (0, e * (h + .012), -.11), (0, e * (h + .012), .09), 2 * w + .05, .03, up=(0, 1, 0)) for e in (1, -1)]
        for j in range(r):
            for i in range(n): a, b = -w + 2 * w * (i + .5) / n, -h + 2 * h * (j + .5) / r; walze(k, KREME if (i + j) % 2 else ROTL, (a, b, .06), (a, b, .13), .018, .018, 5); walze(k, A.eisen, (a, b, .13), (a, b, .19), .016, .001, 4)
def tafelschild(k): [schild(k, A, (x, .22, .03 - abs(x) * .1), (.17, .17), x * .5, -.05) for x in (-.23, .23)]
def bug(k): schild(k, A, (0, .03, .02), (.15, .15), 0, -.1)
def stacheln(c=STAHLB): return auf_stacheln(c, 3, (.25, .6), .12)
GER = dict(
    ram=lambda k: ramme(k, A, kopf_tier('drache', .17, GRUENB, KREME, maehne=ROTL), 'panzer', D_PANZ, H=.46, B=.37, seite='tafel', first=ROTL, giebel=GRUENB, auf=stacheln(), ms=1.25, zeichen=False, stamm=ROTL),
    cat=lambda k: katapult(k, A, 'joch', 'tafel', lambda k: pfeilkasten(k, y=.14, z=.04), 'schale', polster=ROTL, geschoss='feuer', bock_zier=bug),
    bal=lambda k: speerschleuder(k, A, 'rueck', 'saeule', bogenfarbe=DUNKEL, schirm_=tafelschild, platte_=False),
    treb=lambda k: blide(k, A, 'turm', 'block', 'streifen', 'topf', deck=D_JG, haspel='speichen'),
    can=lambda k: kanone(k, A, 'kammer', M_BRONZE, maul_='tiger', maulfarbe=M_BRONZE, lc=ROTL, seite='schild'),
    bomb=lambda k: bombarde(k, A, 'saeule', M_BRONZE, bett='schlitten', lc=0x7a4a30, seite='schilde', maul_='drache', maulfarbe=M_BRONZE),
    how=lambda k: haubitze(k, A, 'vase', M_BRONZE, lafette_='schlitten', lc=GRUENB),
    gat=lambda k: drehkanone(k, A, 8, M_BRONZE, schild_='rund', lc=ROTL))
if __name__ == '__main__': los(21, GER)
