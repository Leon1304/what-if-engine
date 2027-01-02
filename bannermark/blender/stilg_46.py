# Belagerungsgeräte der Waldgeister (Volk 46) im neuen Bildstil: lebendes knorriges Holz mit Laub, Moos und Pilzen, Hirschkopf-Ramme, Farnbogen, Wurzelballen als Gegengewicht, Geschützrohre aus hohlen Stämmen
#   Blender -b --factory-startup --python bannermark/blender/stilg_46.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg46
import sys, os, copy; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
RI, RI2, RI3, KERN, MO, MO2, AMB, AMB2, ROS, STIEL, GLI, GLB, MOOSG = 0x8a7868, 0x66574a, 0xa89684, 0xd8b98a, 0x7f9a52, 0x62803e, 0xd9a24a, 0xe8c070, 0xa8604a, 0xf0e6d2, 0xffc75a, 0x8fe6ea, 0x6f8a5a
def baum(k, r):
    platte(k, STIEL, [(x * r, y * r) for x, y in ((0, .95), (-.6, .45), (-.5, -.25), (-.12, -.35), (-.12, -.85), (.12, -.85), (.12, -.35), (.5, -.25), (.6, .45))], .008)
A = Art(holz=RI, holz2=RI3, holz3=RI2, eisen=RI2, zier=AMB, balken='knorrig', rad='scheibe', radfarbe=KERN, schild='rund', rand=RI2, muster=[T], zeichen=baum, fahne='zunge', seil=0x8a9a5a, hell=KERN)
LB = lambda l, w=.34: [(0, l), (-l * w, l * .45), (-l * w * .7, l * .1), (0, 0), (l * w * .7, l * .1), (l * w, l * .45)]
def laub(k, p, C=(AMB, ROS, AMB2), n=5, l=.15, rx=.9, ry=0.): [platte(k, C[i % len(C)], LB(l)[::-1], .012, p, (rx, ry + i / n * TAU, 0), m='t' if C[i % len(C)] == T else 'v') for i in range(n)]
def busch(k, p, r=.12, C=(MO, MO2, AMB)): [kugel(k, C[i % 3], (p[0] + x * r, p[1] + y * r, p[2] + z * r), (r * .75, r * .6, r * .75), 6) for i, (x, y, z) in enumerate(((0, 0, 0), (.7, -.1, .2), (-.6, -.05, -.3)))]
def pilzchen(k, p, s=.1, c=ROS, ry=0.): rohr(k, STIEL, [(p[0], p[1] - s * .2, p[2], s * .22, s * .22), (p[0], p[1] + s * .7, p[2], s * .18, s * .18)], 5, 1); dreh(k, [STIEL, c, c], [(s * .2, s * .6), (s * .75, s * .6), (s * .5, s * 1.05), (0, s * 1.2)], 8, p=p)
def kopf_hirsch(k, A):
    """Hirschkopf aus Holz mit breitem Geweih"""
    ring(k, RI2, (0, 0, 0), (0, 0, 1), .14, .11, .08, 8); rohr(k, RI3, [(0, 0, -.02, .12, .12), (0, .02, .12, .15, .15), (0, -.01, .26, .1, .1), (0, -.04, .38, .085, .075), (0, -.05, .42, .03, .03)], 9, 1, up=(0, 1, 0)); kugel(k, RI2, (0, -.03, .42), (.05, .04, .035), 6)
    for e in (1, -1): kugel(k, GLI, (e * .11, .06, .2), .026, 6, 'g'); rohr(k, STIEL, [(e * .07, .12, .1, .035, .035), (e * .2, .28, .08, .03, .03), (e * .24, .46, .16, .008, .008)], 5, 1); [rohr(k, STIEL, [(e * a[0], a[1], a[2], .024, .024), (e * b[0], b[1], b[2], .005, .005)], 4, 1) for a, b in (((.13, .19, .09), (.16, .26, .27)), ((.2, .28, .08), (.34, .36, .06)))]
def frontlaub(k):
    """Brustwehr aus einem Riesenblatt und Farn"""
    platte(k, T, [(x * .4, y * .36) for x, y in ((0, -.8), (.5, -.55), (1, -.2), (.75, .1), (.95, .5), (.5, .6), (0, 1.1), (-.5, .6), (-.95, .5), (-.75, .1), (-1, -.2), (-.5, -.55))], .03, (0, .2, .04), (-.1, 0, 0), m='t'); platte(k, STIEL, [(-.014, -.26), (.014, -.26), (.01, .34), (-.01, .34)], .014, (0, .2, .068), (-.1, 0, 0)); [platte(k, STIEL, [(0, -.012), (e * .22, .1), (e * .21, .13), (0, .016)][::e], .012, (0, .1 + y, .07), (-.1, 0, 0)) for e in (1, -1) for y in (0, .16)]
def wurzelbug(k): dreh(k, [STIEL, STIEL], [(.03, 0), (.04, .05), (0, .2)], 6, r=(PI / 2, 0, 0)); [rohr(k, RI3, [(e * .02, 0, .02, .018, .018), (e * .08, .02, .08, .012, .012), (e * .07, .03, .15, .004, .004)], 4, 1) for e in (1, -1)]
def blatt_seite(k, y=.42, z=0., s=.2):
    for e in (1, -1):
        with k.at((e * .36, y, z), e * PI / 2): platte(k, T, [(a * s, b * s) for a, b in ((0, -1.1), (.75, -.4), (.95, .2), (.4, .7), (0, 1.2), (-.4, .7), (-.95, .2), (-.75, -.4))], .025, m='t'); baum(k, s * .62)
GER = dict(
    ram=lambda k: (ramme(k, A, kopf_hirsch, 'tonne', D_KUPFER.neu(c=[MOOSG, MO2]), first=RI2, seite=None, giebel=False, zeichen=False, ms=1.9, B=.4, mast=(0, -.5)), [pilzchen(k, (x, .97, z), .13, c) for x, z, c in ((.1, .2, ROS), (-.08, -.15, AMB))], frontblatt_(k)),
    cat=lambda k: (katapult(k, A, 'gabel', None, frontlaub, 'korb', geschoss='dorn'), [laub(k, (e * .3, .5, -.5), n=4) for e in (1, -1)], pilzchen(k, (.33, .36, .2), .11)),
    bal=lambda k: (speerschleuder(k, A, 'rueck', 'saeule', bogenfarbe=RI3, platte_=True, bug=wurzelbug), [laub(k, (e * .5, .62, .28), (MO, AMB), 3, .12) for e in (1, -1)]),
    treb=lambda k: (blide(k, A, 'dreibein', 'fels', 'tafel', haspel='rad', geschoss='stein'), [busch(k, (e * .27, 1.44, 0), .11, (AMB, ROS, AMB2)) for e in (1, -1)]),
    can=lambda k: (kanone(k, A, 'stab', RI, zier=MO2, lc=RI2, lafette_='geschnitzt', seite='schild'), [laub(k, (e * .2, .3, -.3), (MO, AMB), 3, .11) for e in (1, -1)]),
    bomb=lambda k: (bombarde(k, A, 'vase', RI, zier=MO, bett='wiege', seite=None, lc=RI3), blatt_seite(k), [pilzchen(k, (e * .24, .3, -.5), .13, c) for e, c in ((1, ROS), (-1, AMB))]),
    how=lambda k: (haubitze(k, A, 'glocke', RI3, zier=AMB, lc=RI2), [laub(k, (e * .27, .42, -.25), (MO, AMB), 3, .13) for e in (1, -1)]),
    gat=lambda k: drehkanone(k, A, 6, RI, AMB, schild_='rund', lc=RI2, trichter='trichter'))
def frontblatt_(k): laub(k, (0, .84, .66), (T, AMB, T, ROS, T), 5, .2, .25)
if __name__ == '__main__': los(46, GER)
