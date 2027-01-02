# Belagerungsgeräte der Araber/Abbasiden (Volk 36) im neuen Bildstil: dunkles Zedernholz mit Messing, Gitterwerk statt Bretter, türkise Kuppel über der Ramme, Zugblide mit drei Beinen, Naphthatöpfe, Achtsterne, schwarze Banner
#   Blender -b --factory-startup --python bannermark/blender/stilg_36.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg36
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
from stilextra_orient import z_achtstern, flachzeichen
ZEDER, SANDH, TK, NACHTS, CREME = 0x6a4530, 0xc09a68, 0x2fa39a, 0x2f2b36, 0xefe0c0
A = Art(holz=ZEDER, holz2=SANDH, holz3=0x4a3226, eisen=0x7a828e, zier=M_GOLD, rad='speichen', speichen=8, radfarbe=ZEDER, schild='rund', rand=M_GOLD, muster=[T, T], zeichen=flachzeichen(lambda k, r: z_achtstern(k, r, M_GOLD, CREME)), fahne='vexillum')
def gitter_(k, w=.66, h=.34):
    """Gitterwand (Maschrabiyya) mit Stufenzinnen und Achtstern in der Mitte"""
    k.box(NACHTS, (0, .02, -.006), (w, h, .012), b=0); [k.beam(SANDH, (-w / 2 + w * i / 6, .0, .012), (-w / 2 + w * i / 6, h + .03, .012), .022, .02, 0) for i in range(7)]; [k.beam(SANDH, (-w / 2, h * q_ + .01, .016), (w / 2, h * q_ + .01, .016), .022, .02, 0) for q_ in (0, .33, .66, 1)]; [(k.box(ZEDER, (-w / 2 + w * (i + .5) / 4, h + .02, .005), (.12, .05, .03), b=0), k.box(ZEDER, (-w / 2 + w * (i + .5) / 4, h + .07, .005), (.055, .04, .03), b=0)) for i in range(4)]; platte(k, T, [(math.sin(a) * .13, math.cos(a) * .13) for a in [-i / 8 * TAU for i in range(8)]], .02, (0, h * .52, .035), m='t')
    for a in (0, PI / 4): platte(k, GOLD, [(math.sin(a + b) * .1, math.cos(a + b) * .1) for b in (0, -PI / 2, -PI, -PI * 1.5)], .012, (0, h * .52, .05 + a * .004))
def naphtha(k):
    for x in (-.13, 0, .13): dreh(k, [0xa5552c, 0xbf6a3a, TK, 0xa5552c, 0x3a2a22], [(.02, 0), (.05, .04), (.052, .075), (.024, .11), (.03, .13)], 9, p=(x, .0, .02))
def bug(k): schild(k, A, (0, .02, .02), (.15, .15), 0, -.1)
GER = dict(
    ram=lambda k: ramme(k, A, lambda k, A: kopf_keil(k, A, M_BRONZE), 'zelt', D_TUCH_T.neu(c=[0x54443a, 0x43362f, 0x5e4d42], m='v'), first=M_GOLD, seite='streifen', giebel=T, zeichen=True),
    cat=lambda k: katapult(k, A, 'gabel', 'streifen', gitter_, 'schale', geschoss='topf', bock_zier=naphtha),
    bal=lambda k: speerschleuder(k, A, 'holz', 'bock', bogenfarbe=NACHTS, platte_=True, bug=bug),
    treb=lambda k: blide(k, A, 'saeule', 'steine', 'tuch', haspel='rad'),
    can=lambda k: kanone(k, A, 'glatt', M_BRONZE, lc=ZEDER, seite='tuch'),
    bomb=lambda k: bombarde(k, A, 'stab', 0x6f7884, rr=.21, bett='schlitten'),
    how=lambda k: haubitze(k, A, 'vase', M_BRONZE, lc=ZEDER),
    gat=lambda k: drehkanone(k, A, 6, M_BRONZE, schild_='zinnen', lc=ZEDER, trichter='kasten'))
if __name__ == '__main__': los(36, GER)
