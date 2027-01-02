# Belagerungsgeräte der Atlanter (Volk 48) im neuen Bildstil: Perlmutt und Grünspan statt Holz und Eisen, Muschelfächer als Deckung, Haikopf und Schneckenbohrer, gedrehte Narwalstangen, Korallen, Kristallgeschosse
#   Blender -b --factory-startup --python bannermark/blender/stilg_48.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg48
import sys, os, copy; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
PERL, ROSA, KOR, KU, KU2, KU3, BR, TIEF, HAI, KRI, TREIB = 0xf3e9e0, 0xefb0a4, 0xe8604a, 0x6fae9e, 0x4f8678, 0x9ad0c0, 0xb8693a, 0x2c5a66, 0x7d93a2, 0x6fe6e4, 0xc2b8a6
def dreizack(k, r): [flach_(k, x, y, w, h, r) for x, y, w, h in ((0, -.05, .09, .75), (0, -.18, .55, .09), (.25, .12, .09, .32), (-.25, .12, .09, .32))]
def flach_(k, x, y, w, h, r): platte(k, PERL, [((x + a * w) * r, (y + b * h) * r) for a, b in ((-.5, -.5), (.5, -.5), (.5, .5), (-.5, .5))], .008)
A = Art(holz=TREIB, holz2=KU, holz3=TIEF, eisen=KU2, zier=PERL, balken='rund', rad='sonne', radfarbe=KU, schild='rund', rand=KU, muster=[T], zeichen=dreizack, fahne='schwalbe', seil=0xe6dcc0, hell=0xdcd2c0)
A2 = copy.copy(A); A2.rad = 'scheibe'      # schlichte Räder für die großen Geräte
def faecher(k, p, r=.3, rx=0., c=T, c2=PERL, n=9, w=1.2, ry=0, d=.018):
    """Jakobsmuschel aus Rippenplatten, Scharnier unten bei p, Blick nach +z"""
    with k.at(p, ry, 1, rx):
        for i in range(n): a0, a1 = -w + 2 * w * i / n, -w + 2 * w * (i + 1) / n; am = (a0 + a1) / 2; cc = (c, c2)[i % 2]; platte(k, cc, [(math.sin(a) * q * r, math.cos(a) * q * r) for a, q in ((a1, .12), (a1, .96), (am, 1.05), (a0, .96), (a0, .12))], d, (0, 0, .05 * r * math.cos(am * 1.3)), (0, am * .25, 0), m='t' if cc == T else 'v')
        walze(k, KU, (-r * .2, .02, 0), (r * .2, .02, 0), r * .09, n=6)
def kristall(k, p, h, r, rx=0., rz=0.):
    with k.at(p, 0, 1, rx, rz): dreh(k, [tint(KRI, .85), KRI, tint(KRI, 1.15)], [(0, -h * .15), (r, h * .2), (r * .9, h * .65), (0, h)], 6, 'g')
def koralle(k, p, s=.2, c=KOR):
    x, y, z = p; rohr(k, c, [(x, y, z, .02, .02), (x, y + s * .6, z, .016, .016), (x + s * .1, y + s, z, .004, .004)], 5, 1); [rohr(k, c, [(x, y + s * t, z, .013, .013), (x + e * s * .35, y + s * (t + .25), z + e * .02, .012, .012), (x + e * s * .4, y + s * (t + .6), z, .003, .003)], 5, 1) for e, t in ((1, .2), (-1, .4))]
def kopf_hai(k, A): ring(k, KU, (0, 0, 0), (0, 0, 1), .13, .1, .08, 9); tier(k, 'hai', HAI, .18, (0, 0, .1), 0xe9edf0)
def fronttuch(k):
    """Muschelfächer als Brustwehr"""
    faecher(k, (0, -.02, .02), .47, -.08, T, PERL, 7)
def rumpfmuschel(k, e):
    with k.at((e * .33, .36, -.02), e * PI / 2): faecher(k, (0, -.06, .01), .26, -.1, PERL, ROSA, 7)
GER = dict(
    ram=lambda k: (ramme(k, A2, kopf_hai, 'tonne', D_KUPFER.neu(c=[PERL, ROSA]), first=KU, seite=None, giebel=False, zeichen=False, ms=1.9, B=.42, mast=(0, -.5)), faecher(k, (0, .86, .66), .3, .1, T, PERL, 5)),
    cat=lambda k: (katapult(k, A, 'onager', None, fronttuch, 'schale', geschoss='kugel'), [koralle(k, (e * .33, .42, -.55), .2, ROSA) for e in (1, -1)]),
    bal=lambda k: speerschleuder(k, A, 'rueck', 'saeule', bogenfarbe=PERL, platte_=True, bug=lambda k: kristall(k, (0, 0, 0), .16, .04, PI / 2)),
    treb=lambda k: (blide(k, A2, 'saeule', 'fels', 'tafel', haspel='rad', geschoss='stein'), [faecher(k, (e * .31, 1.42, 0), .15, 0, KU, PERL, 3) for e in (1, -1)]),
    can=lambda k: kanone(k, A, 'saeule', KU, zier=BR, lc=TIEF, lafette_='wangen', maul_='hai', maulfarbe=HAI, seite='schild'),
    bomb=lambda k: bombarde(k, A, 'vase', KU, zier=BR, bett='wiege', seite=None, lc=PERL, extra=lambda k: [rumpfmuschel(k, e) for e in (1, -1)]),
    how=lambda k: haubitze(k, A, 'glocke', BR, zier=KU, lc=TIEF),
    gat=lambda k: drehkanone(k, A, 6, KU2, BR, schild_='rund', lc=TIEF, trichter='trichter'))
if __name__ == '__main__': los(48, GER)
