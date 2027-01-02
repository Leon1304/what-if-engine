# Belagerungsgeräte von Grünstrom (Volk 5) im neuen Bildstil: Bambus und Wurzelholz, Blätterdächer, Kaimankopf und Kaimanmaul, geflochtene Körbe voller Dornkugeln, Scheibenräder aus Baumscheiben
#   Blender -b --factory-startup --python bannermark/blender/stilg_5.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg5
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
GR, GR2, BAM, BAST, PINK, GELB = 0x5f9a3a, 0x7fb848, 0xb9b45e, 0xe0c48e, 0xe8608a, 0xf4c84a
def blattz(k, r, c=GR2): bild(k, r, [(0, -.95), (.45, -.5), (.6, .05), (.35, .6), (0, .98), (-.35, .6), (-.6, .05), (-.45, -.5)], c); balken(k, 0x3f7434, (0, -r * .8, .01), (0, r * .8, .01), r * .1, r * .08)
def bluete(k, s=1.):
    """Blüte als Spitze und Zier"""
    for i in range(6): a = i / 6 * TAU; rohr(k, PINK if i % 2 else 0xf08aa8, [(0, 0, 0, .012 * s, .008 * s), (math.sin(a) * .05 * s, .05 * s, math.cos(a) * .05 * s, .03 * s, .008 * s), (math.sin(a) * .1 * s, .07 * s, math.cos(a) * .1 * s, .004 * s, .004 * s)], 5, 1)
    knauf(k, GELB, (0, .04 * s, 0), .03 * s)
A = Art(holz=0xa8a050, holz2=BAM, holz3=0x7a5c40, hell=BAST, eisen=M_BRONZE, zier=M_BRONZE, balken='rund', rad='scheibe', radfarbe=0x94693e, schild='rund', rand=0x3f7434, zeichen=blattz, fahne='schwalbe', spitze=lambda k: bluete(k, 1.))
GER = dict(
    ram=lambda k: ramme(k, A.neu(spitze=None), kopf_tier('krokodil', .175, 0x6f8f4a, BAST), 'giebel', Deck('gras', [GR, GR2, 0x3f7434], br=.3, la=.26, hell=(.88, 1.1), dick=.06), L=1.2, B=.42, H=.56, seite='flecht', giebel=BAST, zeichen=False, ms=.8),
    cat=lambda k: katapult(k, A, 'joch', 'tuch', 'flecht', 'korb', polster=GR, geschoss='dorn', bock_zier=lambda k: bluete(k, 1.6)),
    bal=lambda k: speerschleuder(k, A, 'holz', 'saeule', bogenfarbe=0x7a5c40, bug=lambda k: bluete(k, 1.3)),
    treb=lambda k: blide(k, A, 'dreibein', 'korb', 'flecht', geschoss='topf'),
    can=lambda k: kanone(k, A, 'stab', M_BRONZE, maul_='krokodil', maulfarbe=0x6f8f4a, lc=0x7a5c40),
    bomb=lambda k: bombarde(k, A, 'vase', M_BRONZE, seite='flecht'),
    how=lambda k: haubitze(k, A, 'kammer', M_BRONZE, lc=0x7a5c40),
    gat=lambda k: drehkanone(k, A, 6, 0x7f8a98, schild_='rund', lc=0x7a5c40))
if __name__ == '__main__': los(5, GER)
