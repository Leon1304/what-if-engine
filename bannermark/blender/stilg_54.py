# Belagerungsgeräte der Khmer (Volk 54) im neuen Bildstil: rotbraune Gestelle mit Goldbändern, Elefantenkopf an der Ramme, Nagahauben am Bug, Doppelbogen, Sandsteinstufen als Gewicht, Bronzerohre
#   Blender -b --factory-startup --python bannermark/blender/stilg_54.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg54
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
from stilextra_ostasien import z_lotos, flachzeichen
ROTB, BRAUN, SAND, SAFRAN, KREME, PALM = 0x8e3326, 0x7c4a2e, 0xc8ad80, 0xe0a035, 0xf2e8d2, 0xb59a58
A = Art(holz=BRAUN, holz2=ROTB, holz3=0x4a2f24, eisen=0x7a7f88, zier=M_GOLD, rad='scheibe', speichen=8, radfarbe=0x8e5a34, schild='rund', rand=M_GOLD, zeichen=flachzeichen(z_lotos), fahne='wimpel')
D_PL = D_STROH.neu(c=[PALM, 0xa58a4c, 0xc4aa68], br=.3, la=.34)
def nagahaube(k, c=M_GOLD, s=1.):
    """Fächer aus fünf Schlangenköpfen, mit offener Haube"""
    for i, a in enumerate((-1.0, -.52, 0, .52, 1.0)):
        h = (.24 - .05 * abs(a)) * s; x, y = math.sin(a) * h, math.cos(a) * h; walze(k, c, (x * .15, y * .15, -.01), (x, y, .0), .04 * s, .032 * s, 6); koerper_ = platte(k, c, [(-.045 * s, -.05 * s), (.045 * s, -.05 * s), (.05 * s, .01 * s), (0, .07 * s), (-.05 * s, .01 * s)], .035 * s, (x, y, .012), (0, 0, -a)); [kugel_(k, (x + e * .02 * s, y, .035 * s), .01 * s) for e in (1, -1)]
def kugel_(k, p, r): k.ball(ROTB, p, (r, r, r), 0)
def prasat_(k):
    """Schirm als kleiner Stufenbau mit Nagahaube"""
    for i, (w, y) in enumerate(((.34, 0), (.27, .13), (.2, .25))): balken(k, SAND if i % 2 == 0 else tint(SAND, .88), (-w, y + .06, 0), (w, y + .06, 0), .13, .1, up=(0, 1, 0)); balken(k, M_GOLD if i == 2 else ROTB, (-w, y + .125, .01), (w, y + .125, .01), .03, .12, up=(0, 1, 0))
    with k.at((0, .36, .03)): nagahaube(k, s=.9)
    [schild(k, A, (x, .12, .07), (.1, .1), 0, 0, 'rund') for x in (-.2, .2)]
def bug(k):
    with k.at((0, -.02, .04)): nagahaube(k, s=.95)
def kopf_elefant(k, A): kopf_tier('elefant', .19, 0x857c78, KREME)(k, A)
GER = dict(
    ram=lambda k: ramme(k, A, kopf_elefant, 'asia', D_PL, seite='schilde', first=M_GOLD, ort=ROTB, giebel=ROTB, stamm=0x8a5a3a, ms=1.0),
    cat=lambda k: katapult(k, A, 'joch', 'tafel', prasat_, 'korb', geschoss='topf', arm=0x9a6a40),
    bal=lambda k: speerschleuder(k, A, 'doppel', 'karren', bogenfarbe=0xbfae5c, bug=bug),
    treb=lambda k: blide(k, A, 'saeule', 'block', 'tafel', 'stein', arm=0x9a6a40),
    can=lambda k: kanone(k, A, 'kammer', M_BRONZE, maul_='krokodil', maulfarbe=M_BRONZE, lc=ROTB, seite='schild'),
    bomb=lambda k: bombarde(k, A, 'saeule', M_BRONZE, bett='stein', lc=SAND, seite='schilde'),
    how=lambda k: haubitze(k, A, 'vase', M_BRONZE, lafette_='kasten', lc=ROTB),
    gat=lambda k: drehkanone(k, A, 6, M_BRONZE, schild_='rund', lc=BRAUN, trichter='trommel'))
if __name__ == '__main__': los(54, GER)
