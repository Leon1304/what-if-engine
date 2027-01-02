# Belagerungsgeräte von Frostgard (Volk 2) im neuen Bildstil: geteerte Rundstämme, Felldach, eiserner Bärenkopf, Mammutzähne an Pfosten und Bug, Eisbrocken als Geschoss
#   Blender -b --factory-startup --python bannermark/blender/stilg_2.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg2
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
ELF, FROST_, PELZ = 0xf0e6cf, 0x8fa3b2, 0xf1ede4
def geweih(k, r, c=PELZ):
    """Schaufelgeweih als Schildzeichen"""
    for e in (1, -1): [balken(k, c, (e * a * r, b * r, 0), (e * x * r, y * r, 0), r * w, r * .12) for a, b, x, y, w in ((0, -.5, .0, -.05, .2), (0, -.1, .5, .0, .2), (.45, -.05, .85, .45, .26), (.4, .0, .42, .55, .16), (.7, .25, .68, .75, .15))]
def zahnpaar(k, s=.3, c=ELF):
    """Zwei aufwärts schwingende Mammutzähne"""
    for e in (1, -1): rohr(k, c, [(e * s * .22, 0, 0, s * .13, s * .13), (e * s * .62, s * .18, 0, s * .12, s * .12), (e * s * .82, s * .6, 0, s * .085, s * .085), (e * s * .62, s * 1.05, 0, s * .01, s * .01)], 7, 2, up=(0, 0, 1))
A = Art(holz=0x6b4a30, holz2=0x7a5638, holz3=0x46301f, hell=0xa47c50, eisen=0x59636e, zier=M_BRONZE, fell=PELZ, balken='rund', rad='scheibe', schild='rund', rand=0x59636e, zeichen=geweih, fahne='schwalbe', spitze=lambda k: zahnpaar(k, .16))
GER = dict(
    ram=lambda k: ramme(k, A.neu(spitze=None), kopf_tier('baer', .19, FROST_, ELF), 'spitz', D_LEDER.neu(c=[PELZ, 0xdcd3c2, 0xcfc5b2], br=.42, la=.4), L=1.2, B=.46, H=.62, seite='schilde', giebel=0x46301f, ms=.8, am_stamm=None),
    cat=lambda k: katapult(k, A, 'onager', 'fell', 'schilde', 'loeffel', polster=PELZ, geschoss='eis', bock_zier=lambda k: zahnpaar(k, .34)),
    bal=lambda k: speerschleuder(k, A, 'rueck', 'karren', bogenfarbe=ELF, bug=lambda k: zahnpaar(k, .24)),
    treb=lambda k: blide(k, A, 'dreibein', 'steine', 'fell', geschoss='eis'),
    can=lambda k: kanone(k, A, 'feld', 0x6f7f8c, maul_='wolf', lc=0x6b4a30),
    bomb=lambda k: bombarde(k, A, 'stab', 0x59636e, seite='fell', bett='schlitten'),
    how=lambda k: haubitze(k, A, 'glocke', 0x6f7f8c, maul_='wolf', lc=0x6b4a30),
    gat=lambda k: drehkanone(k, A, 6, 0x6f7f8c, schild_='rund', lc=0x6b4a30))
if __name__ == '__main__': los(2, GER)
