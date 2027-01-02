# Belagerungsgeräte der Zulu (Volk 13) im neuen Bildstil: ungeschältes Rundholz und Lederriemen, runde Grasdächer, mannshohe Rindslederschilde als Schutzwand, Büffelkopf mit weiten Hörnern, weiße Rinderschwänze
#   Blender -b --factory-startup --python bannermark/blender/stilg_13.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg13
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
RINDE, KERN, HAUT_, KN, WEIS, ROTE, ELF, GRAS = 0x7a5232, 0x5c3c26, 0xe9dcc4, 0x2e2622, 0xf3ead6, 0xa8402c, 0xefe4cc, 0xdcb970
def z_schlitz(k, r): [platte(k, WEIS, [(x * r - r * .14, -r * .9), (x * r + r * .14, -r * .9), (x * r + r * .14, r * .9), (x * r - r * .14, r * .9)], .006) for x in (-.3, .3)]
A = Art(holz=RINDE, holz2=KERN, holz3=0x8f6a44, eisen=0x6f7888, zier=ELF, balken='rund', rad='scheibe', radfarbe=KERN, schild='zulu', rand=None, muster=[T], zeichen=z_schlitz, fahne='vexillum', seil=0xb08a5a)
def hoch(k, x, y=.26, g=(.115, .27), c=None, ry=0, z=0., rx=-.1):
    """Hoher Ovalschild mit Mittelstab und Fellbüschel"""
    c = T if c is None else c; schild(k, A, (x, y, z), g, ry, rx, 'zulu', [c], zeichen=True); walze(k, KERN, (x, y - g[1] * 1.15, z + .03), (x, y + g[1] * 1.2, z + .03 - .0), .009, n=4); k.ball(WEIS, (x, y + g[1] * 1.28, z + .03), (.022, .04, .022), 1)
def schildwand(k):
    """Drei mannshohe Schilde an einer Querstange"""
    walze(k, RINDE, (-.34, .2, -.03), (.34, .2, -.03), .022, n=6); [hoch(k, x, .24, (.11, .25), c, 0, .01 * (i % 2)) for i, (x, c) in enumerate(((-.23, HAUT_), (0, T), (.23, HAUT_)))]
def schwaenze(k, L): [k.cone(WEIS, (x, y - .12, z), .03, .13, 6) for x, y, z in L]
def hoernerpaar(k, p, s=1., c=ELF): [walze(k, c, tuple(p[i] + s * a[i] * (e if i == 0 else 1) for i in range(3)), tuple(p[i] + s * b[i] * (e if i == 0 else 1) for i in range(3)), r1 * s, r2 * s, n=4) for e in (1, -1) for a, b, r1, r2 in (((0, 0, 0), (.13, .02, 0), .03, .028), ((.13, .02, 0), (.2, .1, 0), .028, .022), ((.2, .1, 0), (.17, .22, .01), .022, .005))]
def bugschild(k): hoch(k, 0, .0, (.13, .24), T)
GER = dict(
    ram=lambda k: (ramme(k, A, kopf_tier('bueffel', .16, 0x4a342a, ELF), 'tonne', D_LEDER.neu(c=[0xe3c48a, 0xd3b072, 0xefdcb4]), first=KERN, seite=None, giebel=False, zeichen=False, ms=1.4, B=.38, auf=auf_schilde(A, 3, (.5,), (.17, .25), form='zulu')), hoernerpaar(k, (0, 1.05, .6), .9)),
    cat=lambda k: (katapult(k, A, 'gabel', 'fell', schildwand, 'korb', geschoss='stein'), ),
    bal=lambda k: speerschleuder(k, A, 'holz', 'bock', bogenfarbe=0x8f6a44, platte_=True, bug=bugschild),
    treb=lambda k: blide(k, A, 'dreibein', 'steine', 'schilde', haspel='rad'),
    can=lambda k: kanone(k, A, 'glatt', M_BRONZE, zier=ROTE, lc=KERN, seite='schild'),
    bomb=lambda k: bombarde(k, A, 'stab', 0x6f7884, bett='schlitten', seite='schilde', schirm_=None, maul_=None),
    how=lambda k: haubitze(k, A, 'vase', M_BRONZE, zier=KN, lc=RINDE),
    gat=lambda k: drehkanone(k, A, 6, 0x6f7888, M_GOLD, schild_=None, lc=ROTE, trichter='trichter', extra=lambda k: [hoch(k, e * .2, .5, (.1, .25), T, 0, .2) for e in (1, -1)]))
if __name__ == '__main__': los(13, GER)
