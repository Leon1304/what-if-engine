# Belagerungsgeräte der Niederländer (Volk 42) im neuen Bildstil: grün gestrichene Gestelle aus Deichholz mit weißem Zierrand, Windmühlenflügel als Antrieb der Blide, Schiffsbug mit Löwenkopf als Ramme, orange gestreifte Planen, Schanzkörbe, kurze Mörser in einer Reihe
#   Blender -b --factory-startup --python bannermark/blender/stilg_42.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg42
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
G1, G2, G3, WSS, ORA, DEI, DEI2 = 0x4d7a5c, 0x42694f, 0x5f8e6c, 0xf5f0e4, 0xe8842a, 0x9a7c5c, 0x7d6248
LOEW = [(-.2, -.9), (.05, -.9), (.0, -.5), (.35, -.25), (.75, -.3), (.8, -.1), (.35, .05), (.8, .35), (.7, .5), (.3, .4), (.45, .7), (.2, .95), (-.15, .85), (-.3, .5), (-.6, .7), (-.85, .4), (-.7, .0), (-.55, .35), (-.4, .1), (-.35, -.35)]
def loe(k, r, c=ORA): platte(k, c, [(x * r * 1.1, y * r * 1.1) for x, y in LOEW], r * .14, fase=0)
A = Art(holz=G1, holz2=G2, holz3=G3, hell=DEI, zier=WSS, rad='speichen', speichen=8, radfarbe=DEI, schild='rund', rand=WSS, zeichen=loe, fahne='gerade')
B = A.neu(zier=M_GOLD)
def plane(k, p, w, d, h, n=5, posten=0.):
    """Gewölbte Plane mit orangen, weißen und farbigen Streifen auf Bügeln"""
    with k.at(p):
        C = (ORA, WSS, T); m = 8
        for i in range(n):
            x0, x1 = -d / 2 + d * i / n, -d / 2 + d * (i + 1) / n; c = C[i % 3]; P = [(math.cos(PI * j / m) * w / 2, math.sin(PI * j / m) * h) for j in range(m + 1)]
            for o, u in ((1., 0), (.94, 1)): V = [(x * o, y * o, z) for z in (x0, x1) for x, y in P]; F = [(j, j + 1, m + 2 + j, m + 1 + j) for j in range(m)]; faces(k, V, [f if not u else f[::-1] for f in F] if True else F, [tint(ZIEGEL if c == T else c, (.9 if c == T else 1.) * (1.0 - .25 * u))] * m, 't' if c == T else 'v')
        posten and [balken(k, WSS, (e * w / 2 * .96, -posten, z), (e * w / 2 * .96, .03, z), .045, .045, fase=0) for e in (1, -1) for z in (-d * .42, d * .42)]
def brustwehr(w=.66, h=.36):
    """Zwei Schanzkörbe mit Löwentafel dazwischen"""
    def f(k): [dreh(k, [0xb08a52, 0xc49c60, 0xb08a52, 0xc49c60, 0x6a5038], [(.11, 0), (.125, h * .28), (.11, h * .5), (.125, h * .76), (.11, h), (0, h * .96)], 8, p=(e * (w / 2 - .06), 0, 0)) for e in (1, -1)]; platte(k, T, [(-w * .26, .02), (w * .26, .02), (w * .26, h * .8), (0, h * 1.05), (-w * .26, h * .8)], .04, (0, 0, .03), m='t'); k.at((0, h * .46, .06)).__enter__(); loe(k, .12); k.st.pop()
    return f
def fluegelkreuz(k, l=.36):
    """Vier kleine Mühlenflügel in der x/y-Ebene"""
    for i in range(4):
        with k.at((0, 0, 0), 0, 1, 0, i * PI / 2 + .4): balken(k, DEI2, (0, 0, 0), (0, l, 0), .035, .03, fase=0); c = T if i % 2 else ORA; platte(k, c, [(.015, l * .28), (.11, l * .28), (.11, l * .97), (.015, l * .97)], .014, m='t' if c == T else 'v', fase=0)
def antrieb(k):
    for e in (1, -1):
        with k.at((e * .41, .52, -.1), e * PI / 2): fluegelkreuz(k); kugel(k, M_GOLD, (0, 0, .03), .035, 6)
def bug(k, A):
    """Rammkopf: gekrümmter Schiffsbug mit Eisensteven und goldenem Löwenkopf"""
    kopf_tier('loewe', .15, M_GOLD, ORA)(k, A)
def moerserreihe(k):
    """Kurze Coehoorn-Mörser auf Holzklötzen vor dem großen Rohr"""
    for e in (1, -1):
        with k.at((e * .29, .3, .43)): balken(k, DEI, (0, 0, -.1), (0, 0, .1), .13, .07, fase=0); dreh(k, [M_BRONZE, M_BRONZE, M_BRONZE, 0x1c1814], [(.03, -.06), (.05, -.03), (.045, .1), (.03, .1)], 7, p=(0, .08, 0), r=(.6, 0, 0))
GER = dict(
    ram=lambda k: (ramme(k, A.neu(speichen=5), bug, 'tonne', D_HOLZ.neu(c=[0x8a7460, 0x796452, 0x9a846e], br=.3, la=.3), H=.42, B=.4, ms=.85, seite='streifen', ort=WSS, first=False, giebel=G2, zeichen=lambda k: loe(k, .13)),),
    cat=lambda k: katapult(k, A, 'gabel', 'tafel', brustwehr(), 'korb', geschoss='topf', bock_zier=None),
    bal=lambda k: speerschleuder(k, A, 'stahl', 'bock', brustwehr(.6, .3), bogenfarbe=ORA, platte_=False),
    treb=lambda k: blide(k, A, 'dreibein', 'korb', 'tafel', extra=antrieb, mast=(0, 1.3)),
    can=lambda k: kanone(k, B, 'stab', M_BRONZE, lc=G1, lafette_='wangen'),
    bomb=lambda k: bombarde(k, B, 'vase', M_BRONZE, seite='tafel', lc=G1, mast=(-.34, -.62), extra=lambda k: (plane(k, (0, .86, -.36), .76, .5, .22, posten=.42), moerserreihe(k))),
    how=lambda k: haubitze(k, B, 'kammer', M_BRONZE, lc=G1),
    gat=lambda k: drehkanone(k, B, 7, schild_='rund', lc=G1, trichter='trichter'))
if __name__ == '__main__': los(42, GER)
