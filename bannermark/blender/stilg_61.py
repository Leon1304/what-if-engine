# Belagerungsgeräte der Österreicher (Volk 61) im neuen Bildstil: weißgrau gestrichenes Holz mit gelbem Messing, grüne Kupferdächer, Zwiebelhauben wie Kirchtürme auf der Blide, Gamskopf als Ramme, lange Haubitze, Doppeladler als Umriss
#   Blender -b --factory-startup --python bannermark/blender/stilg_61.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg61
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
W1, W2, W3, KU, GELB, LAERCHE, DUNK = 0xe6dcc6, 0xf0e8d6, 0xc9bda4, 0x5fa98c, 0xe0a83a, 0x8a5a38, 0x54331f
DA_ = [(.16, -.95), (.28, -.45), (.72, -.6), (.68, -.12), (1., -.05), (1., .8), (.6, .38), (.32, .32), (.32, .58), (.62, .66), (.5, .95), (.14, .9), (.1, .5)]; DA = DA_ + [(0, .42)] + [(-x, y) for x, y in reversed(DA_)]
def dop(k, r, c=M_GOLD): platte(k, c, [(x * r * 1.15, y * r * 1.1) for x, y in DA], r * .14, fase=0)
A = Art(holz=W1, holz2=W2, holz3=W3, hell=0xb98a52, zier=M_GOLD, rad='speichen', speichen=8, radfarbe=GELB if False else 0xd8a23c, schild='wappen', rand=M_GOLD, zeichen=dop, fahne='schwalbe')
def zwiebel(k, p, r=.13, h=.34, c=KU, sockel=True):
    """Zwiebelhaube in Kupfer mit weißem Gesims und goldener Kugel"""
    with k.at(p): sockel and balken(k, W2, (0, -.06, 0), (0, .0, 0), r * 2.1, r * 2.1, fase=.1); dreh(k, [tint(c, q) for q in (1, .94, 1.06, 1, 1.08, 1)], [(r * .95, 0), (r * 1.22, h * .22), (r * 1.1, h * .42), (r * .55, h * .62), (r * .22, h * .8), (.008, h)], 8); k.rod(M_GOLD, (0, h - .01, 0), (0, h + .1, 0), .01, 4); kugel(k, M_GOLD, (0, h + .02, 0), .03, 6)
def kopf_gams(k, A): kopf_tier('ziege', .17, M_GOLD, 0x3a2c28)(k, A); ring(k, T, (0, 0, .02), (0, 0, 1), .13, .07, .08, 9, 't')
def brustwehr(w=.66, h=.42):
    """Gelb-weißer Schirm mit geschweifter Oberkante wie ein Barockgiebel, Tuch in Spielerfarbe"""
    def f(k):
        O = [(-w / 2, 0), (w / 2, 0), (w / 2, h * .62), (w * .4, h * .68), (w * .34, h * .86), (w * .16, h), (-w * .16, h), (-w * .34, h * .86), (-w * .4, h * .68), (-w / 2, h * .62)]; platte(k, W2, O, .045, (0, 0, 0)); platte(k, T, [(a * .86, h * .48 + (b - h * .48) * .82) for a, b in O], .03, (0, 0, .022), m='t')
        with k.at((0, h * .5, .042)): dop(k, .14)
        [balken(k, M_GOLD, (s * (w / 2 - .0), -.01, .01), (s * (w / 2 - .0), h * .64, .01), .035, .06, fase=0) for s in (1, -1)]
    return f
def baldachin(k): daechlein(k, A, (0, .95, -.36), .74, .5, .2, D_KUPFER, 'tonne', posten=.52, first=False, ort=W2); zwiebel(k, (0, 1.17, -.36), .07, .2, sockel=False)
GER = dict(
    ram=lambda k: ramme(k, A.neu(speichen=6), kopf_gams, 'tonne', D_KUPFER, H=.44, ms=1., seite='streifen', ort=W2, first=False, giebel=W2, zeichen=lambda k: dop(k, .13), mast=(0, -.5), extra=lambda k: zwiebel(k, (0, .96, .1), .085, .24, sockel=False)),
    cat=lambda k: katapult(k, A, 'joch', 'tafel', brustwehr(), 'schale', geschoss='kugel', bock_zier=None),
    bal=lambda k: speerschleuder(k, A, 'rueck', 'saeule', brustwehr(.6, .34), bogenfarbe=LAERCHE, platte_=False),
    treb=lambda k: blide(k, A, 'turm', 'fass', 'tafel', extra=lambda k: [zwiebel(k, (s * .25, 1.46, .1), .125, .36) for s in (1, -1)], mast=(0, 1.3)),
    can=lambda k: kanone(k, A, 'feld', M_BRONZE, lc=W1, lafette_='geschnitzt', zier=M_GOLD),
    bomb=lambda k: bombarde(k, A, 'kammer', M_BRONZE, seite='tafel', lc=W1, mast=(-.34, -.62), extra=baldachin),
    how=lambda k: haubitze(k, A, 'feld', M_BRONZE, lc=W1, rr=.14, z1=.6, lafette_='geschnitzt'),
    gat=lambda k: drehkanone(k, A, 6, schild_='wappen', lc=W1, trichter='trommel'))
if __name__ == '__main__': los(61, GER)
