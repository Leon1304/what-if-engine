# Belagerungsgeräte von Polen-Litauen (Volk 22) im neuen Bildstil: helles Holz mit karminroten Rädern und Beschlägen, Husarenflügel an den Pfosten, Schindeldach, Widderkopf, weißer Adler auf dem Schild, schlanke Bronzerohre mit Delphinhenkeln
#   Blender -b --factory-startup --python bannermark/blender/stilg_22.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg22
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
H1, H2, H3, KARM, WSS, DUN = 0xb9854e, 0xa87240, 0xc99a62, 0xa83438, 0xf4efe4, 0x6a4428
ADL = [(.1, -.95), (.3, -.6), (.16, -.35), (.6, -.5), (.62, -.15), (1., -.1), (.98, .7), (.62, .3), (.34, .3), (.3, .62), (.12, .9)]; ADLER = ADL + [(-x, y) for x, y in reversed(ADL)]
def adl(k, r, c=WSS): platte(k, c, [(x * r * 1.2, y * r * 1.1) for x, y in ADLER], r * .14, fase=0)
A = Art(holz=H1, holz2=H2, holz3=H3, hell=H3, zier=M_GOLD, rad='speichen', speichen=8, radfarbe=KARM, schild='wappen', rand=M_GOLD, zeichen=adl, fahne='schwalbe')
def fluegel(k, p, s=.75, ry=0, n=4):
    """Husarenflügel: gebogener roter Rahmen mit Federn"""
    with k.at(p, ry, s):
        P = [(0, 0, 0), (0, .4, -.03), (0, .74, .01), (0, .95, .14), (0, 1.03, .3)]; [balken(k, KARM, a, b, .045, .045, fase=0) for a, b in zip(P, P[1:])]; kugel(k, M_GOLD, P[-1], .035, 5)
        for i in range(n):
            t = i / (n - 1); y, z, w = .3 + .68 * min(1, t * 1.02), (-.03, -.02, .0, .07, .2)[round(t * 4)], -PI / 2 - .1 + 1.15 * t; c = T if i % 2 else WSS
            with k.at((0, y, z), PI / 2, 1, 0, w): platte(k, c, [(-.035, 0), (.035, 0), (.07, .2), (0, .36), (-.07, .2)], .014, m='t' if c == T else 'v', fase=0)
def brustwehr(w=.64, h=.36):
    """Flechtwerk-Schirm mit geschweiften Zacken wie eine Attika, Tuch mit weißem Adler"""
    def f(k):
        O = [(-w / 2, 0), (w / 2, 0), (w / 2, h * .8)]; n = 3; s = w / n
        for i in range(n): x = w / 2 - s * (i + .5); O += [(x + s * .2, h * .84), (x, h * 1.16), (x - s * .2, h * .84), (x - s * .5, h * .72)]
        O[-1] = (-w / 2, h * .8); platte(k, KARM, O, .045); balken(k, H3, (-w / 2 - .02, .03, .02), (w / 2 + .02, .03, .02), .05, .05, fase=0); platte(k, T, [(-w * .4, h * .12), (w * .4, h * .12), (w * .4, h * .72), (-w * .4, h * .72)], .02, (0, 0, .026), m='t')
        with k.at((0, h * .42, .042)): adl(k, .12)
    return f
def zwei(x, y, z, s=.7): return lambda k: [fluegel(k, (e * x, y, z), s, 0) for e in (1, -1)]
def baldachin(k): daechlein(k, A, (0, .96, -.36), .78, .5, .2, D_HOLZ, 'giebel', posten=.52, first=DUN, ort=DUN)
GER = dict(
    ram=lambda k: ramme(k, A.neu(speichen=6), kopf_tier('widder', .17, 0xd8cdb8, M_GOLD), 'walm', D_HOLZ, H=.44, B=.43, ms=.96, seite='streifen', ort=DUN, first=DUN, giebel=H2),
    cat=lambda k: katapult(k, A, 'bock', 'tafel', brustwehr(), 'loeffel', geschoss='stein', bock_zier=None, extra=zwei(.33, .42, -.05, .56)),
    bal=lambda k: speerschleuder(k, A, 'holz', 'bock', brustwehr(.6, .3), bogenfarbe=KARM, platte_=False),
    treb=lambda k: blide(k, A.neu(speichen=5), 'bock', 'kasten', 'tafel', extra=zwei(.33, 1.12, .0, .85), mast=(0, 1.3)),
    can=lambda k: kanone(k, A, 'glatt', M_BRONZE, lc=KARM, lafette_='wangen', zier=M_GOLD),
    bomb=lambda k: bombarde(k, A, 'glocke', M_BRONZE, seite='tafel', lc=KARM, mast=(-.34, -.62), extra=baldachin),
    how=lambda k: haubitze(k, A, 'vase', M_BRONZE, lc=KARM),
    gat=lambda k: drehkanone(k, A, 5, schild_='fluegel', lc=KARM, trichter='kasten'))
if __name__ == '__main__': los(22, GER)
