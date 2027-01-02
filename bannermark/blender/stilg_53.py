# Belagerungsgeräte der Zwerge (Volk 53) im neuen Bildstil: Eisen und Stein statt Holz, kurze breite Bauart, Runenbänder, Hammerkopf-Ramme, Steinsäulen-Katapult, schwere Rohre mit eckigen Kupferringen, gusseiserne Räder
#   Blender -b --factory-startup --python bannermark/blender/stilg_53.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg53
import sys, os, copy; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
ST, ST2, ST3, EI, EI2, KU, BZ, HO, HO2, RUN, DU = 0x8c96a4, 0x6f7987, 0xb4bcc6, 0x6b7684, 0x4d5663, 0xb0703f, GOLD, 0x7a5236, 0x5c3d28, 0xffa63a, 0x1d1a1c
def amb(k, r): [platte(k, 0xf3e6c4, [(x * r, y * r) for x, y in O], .01) for O in ([(-.13, -.9), (.13, -.9), (.13, .4), (-.13, .4)], [(-.7, .2), (.7, .2), (.58, .85), (-.58, .85)])]
A = Art(holz=HO, holz2=ST, holz3=HO2, eisen=EI, zier=BZ, balken='kant', rad='guss', radfarbe=EI, schild='eck', rand=BZ, muster=[T], zeichen=amb, fahne='schwalbe', seil=0x8a7a62, hell=ST3)
A2 = copy.copy(A); A2.rad = 'scheibe'; A2.radfarbe = EI
def runen(k, p, w, h=.07, ry=0., n=4):
    """Dunkle Eisenschiene mit glühenden Runen"""
    with k.at(p, ry):
        platte(k, EI2, [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)], .02)
        for i in range(n): x = -w / 2 + w * (i + .5) / n; platte(k, RUN, [(x - .006, -h * .34), (x + .006, -h * .34), (x + .006, h * .34), (x - .006, h * .34)], .008, (0, 0, .012), m='g'); platte(k, RUN, [(x, h * (.34 if i % 2 else -.1)), (x + .022, h * (.1 if i % 2 else .14)), (x + .022, h * (-.02 if i % 2 else .02)), (x, h * (.2 if i % 2 else -.24))][::-1], .008, (0, 0, .012), m='g')
def rringe(k, Z, r, y=.0, c=KU): [ring(k, c, (0, y, z), (0, 0, 1), r, r * .8, .05, 4) for z in Z]
def kopf_schmiedehammer(k, A):
    """Gewaltiger eckiger Hammerkopf mit Goldbändern und Rune auf der Schlagfläche"""
    ring(k, KU, (0, 0, 0), (0, 0, 1), .14, .1, .08, 8); platte(k, ST2, [(-.13, -.13), (.13, -.13), (.13, .13), (-.13, .13)], .16, (0, 0, .1)); platte(k, ST, [(-.17, -.15), (.17, -.15), (.19, 0), (.17, .15), (-.17, .15), (-.19, 0)], .18, (0, 0, .28), c2=ST3); platte(k, BZ, [(-.185, -.165), (.185, -.165), (.205, 0), (.185, .165), (-.185, .165), (-.205, 0)], .045, (0, 0, .25))
    [platte(k, RUN, O, .01, (0, 0, .376), m='g') for O in ([(-.014, -.1), (.014, -.1), (.014, .1), (-.014, .1)], [(0, .1), (0, .065), (.07, .01), (.07, .045)][::-1], [(0, .02), (0, -.015), (.07, -.07), (.07, -.035)][::-1])]
def schutz53(k):
    """Brustwehr: Eisenplatte mit Banner und Runenband"""
    platte(k, EI, [(-.38, 0), (.38, 0), (.34, .42), (.22, .5), (-.22, .5), (-.34, .42)], .05, (0, 0, .02), (-.1, 0, 0), c2=ST); platte(k, T, [(-.14, .38), (-.14, .08), (0, .0), (.14, .08), (.14, .38)], .02, (0, .02, .055), (-.1, 0, 0), m='t')
    with k.at((0, .25, .062), 0, 1, -.1): amb(k, .12)
    [kugel(k, BZ, (x, y, .05 - y * .1), .022, 5) for x in (-.29, .29) for y in (.07, .36)]
def spitze53(k): dreh(k, [BZ, ST3, ST3], [(.05, 0), (.045, .05), (.035, .06), (0, .22)], 6, r=(PI / 2, 0, 0))
GER = dict(
    ram=lambda k: (ramme(k, A2, kopf_schmiedehammer, 'giebel', D_SCHIEFER, first=KU, seite=None, giebel=False, zeichen=False, ms=1.9, L=1.12, B=.36, mast=(0, -.5)), runen(k, (0, .74, .6), .56, .09, n=5)),
    cat=lambda k: (katapult(k, A, 'saeulen', None, schutz53, 'schale', geschoss='feuer'), [runen(k, (e * .37, .24, 0), .5, .07, e * PI / 2) for e in (1, -1)]),
    bal=lambda k: speerschleuder(k, A, 'stahl', 'karren', bogenfarbe=EI, platte_=True, bug=spitze53),
    treb=lambda k: (blide(k, A2, 'saeule', 'block', 'tafel', haspel='rad', geschoss='stein'),),
    can=lambda k: (kanone(k, A, 'kammer', EI, zier=KU, lc=HO, lafette_='kasten', seite='schild'), runen(k, (0, .2, .3), .24, .07, n=3)),
    bomb=lambda k: bombarde(k, A, 'kammer', EI, zier=KU, bett='stein', seite='tafel', lc=ST),
    how=lambda k: (haubitze(k, A, 'glocke', KU, zier=BZ, lc=EI2)),
    gat=lambda k: drehkanone(k, A, 6, EI, KU, schild_='eck', lc=EI2, trichter='trichter'))
if __name__ == '__main__': los(53, GER)
