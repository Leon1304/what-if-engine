# Belagerungsgeräte der Preußen (Volk 31) im neuen Bildstil: preußischblau gestrichenes Holz mit Messing, schwarz-weiße Schlagbäume als Stamm und Wurfarm, Mansarddach, Schilderhausdächer, Messingrohre, Adler
#   Blender -b --factory-startup --python bannermark/blender/stilg_31.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg31
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
BLAU, BLAU2, BLAU3, WEISS_, SCHWARZ, MESS = 0x3d6196, 0x4b72aa, 0x2c4568, 0xf0ece0, 0x26252b, 0xc79a3e
ADL = [(-.34, .8), (-.1, .98), (.1, .9), (.24, .52), (.34, .74), (.95, .95), (.95, .2), (.5, -.1), (.3, -.95), (-.3, -.95), (-.5, -.1), (-.95, .2), (-.95, .95), (-.34, .74), (-.24, .52)]
def adl(k, r, c=M_GOLD): platte(k, c, [(x * r * 1.15, y * r * 1.1) for x, y in ADL], r * .14, fase=0)
A = Art(holz=BLAU, holz2=BLAU2, holz3=BLAU3, hell=0xd9c9a4, zier=M_GOLD, rad='speichen', speichen=8, radfarbe=BLAU2, schild='wappen', rand=M_GOLD, zeichen=adl, fahne='gerade', spitze=lambda k: k.cone(M_GOLD, (0, -.01, 0), .028, .1, 4))
def streifen(k, d, a, b, r0, r1, n=7, up=None):
    """Schwarz-weißer Schlagbaum: Ringe von a bis b entlang d"""
    d = Vector(d).normalized(); [walze(k, SCHWARZ if i % 2 else WEISS_, d * (a + (b - a) * i / n), d * (a + (b - a) * (i + 1) / n), r0 + (r1 - r0) * i / n, r0 + (r1 - r0) * (i + 1) / n, 8, ende=1) for i in range(n)]
def kopf_kanone(k, A):
    """Gusseiserner Keil mit Messingkragen und Adler"""
    ring(k, M_GOLD, (0, 0, -.01), (0, 0, 1), .14, .08, .08, 8); balken(k, EISEN, (0, 0, .03), (0, 0, .26), .3, .3, fase=.3, ende=1.1, up=(0, 1, 0)); balken(k, M_GOLD, (0, 0, .1), (0, 0, .135), .325, .325, fase=.3, up=(0, 1, 0))
    with k.at((0, 0, .262)): adl(k, .11)
def schilderhut(k, p, r=.14, h=.24): k.at(p).__enter__(); [balken(k, SCHWARZ if i % 2 else WEISS_, (0, -.2 + .05 * i, 0), (0, -.15 + .05 * i, 0), r * 1.15, r * 1.15, fase=0) for i in range(4)]; dreh(k, T, [(r * 1.25, 0), (r * .75, h * .5), (0, h)], 6, m='t'); kugel(k, M_GOLD, (0, h + .02, 0), .03, 6); k.st.pop()
def brustwehr(w=.66, h=.42):
    """Glatter blauer Schirm mit Messingrahmen, Adlerschild und schwarz-weißem Balken"""
    def f(k):
        platte(k, M_GOLD, [(-w / 2, 0), (w / 2, 0), (w / 2, h * .82), (w * .28, h), (-w * .28, h), (-w / 2, h * .82)], .04, (0, 0, 0)); platte(k, T, [(a * .92, h * .5 + (b - h * .5) * .88) for a, b in ((-w / 2, 0), (w / 2, 0), (w / 2, h * .82), (w * .28, h), (-w * .28, h), (-w / 2, h * .82))], .03, (0, 0, .02), m='t')
        with k.at((0, h * .54, .04)): adl(k, .14)
        [balken(k, SCHWARZ if i % 2 else WEISS_, (-w / 2 + w / 8 * i, .03, .045), (-w / 2 + w / 8 * (i + 1), .03, .045), .055, .03, fase=0, up=(0, 1, 0)) for i in range(8)]
    return f
def adlerband(r, z, n=1):
    def f(k):
        with k.at((0, r, z), 0, 1, -PI / 2): adl(k, .07)
    return f
DT_ = D_T.neu(br=.36, la=.34)
GER = dict(
    ram=lambda k: ramme(k, A, kopf_kanone, 'giebel', DT_, H=.44, seite='bretter', ort=M_GOLD if False else WEISS_, first=SCHWARZ, giebel=BLAU, zeichen=lambda k: adl(k, .14), am_stamm=lambda k: streifen(k, (0, 0, 1), -.64, .6, .101, .104, 9)),
    cat=lambda k: katapult(k, A, 'saeulen', 'tafel', brustwehr(), 'schale', geschoss='kugel', am_arm=lambda k: streifen(k, (0, .22, -.975), .1, .6, .062, .05, 6)),
    bal=lambda k: speerschleuder(k, A, 'stahl', 'karren', brustwehr(.6, .32), bogenfarbe=STAHLB, platte_=False),
    treb=lambda k: blide(k, A, 'bock', 'blei', 'tafel', 'kugel', extra=lambda k: [schilderhut(k, (s * .25, 1.52, .1)) for s in (1, -1)], am_arm=lambda k: streifen(k, (0, -.66, -.75), .45, 1.25, .072, .045, 9), mast=(0, 1.3)),
    can=lambda k: kanone(k, A, 'feld', M_BRONZE, lc=BLAU, am_rohr=adlerband(.1, .0)),
    bomb=lambda k: bombarde(k, A, 'glatt', M_BRONZE, bett='schlitten', seite='tafel', lc=BLAU, rr=.21, am_rohr=lambda k: [ring(k, M_GOLD, (0, -.5 * math.sin(-.1) * 0 + z * math.sin(.1), z), (0, math.sin(.1), 1), .24, .04, .18, 14) for z in (-.1, .2)]),
    how=lambda k: haubitze(k, A, 'feld', M_BRONZE, lc=BLAU, rr=.15, z1=.5, seite='schild', extra=lambda k: [platte(k, c, O, .02, (0, .3, .24 + d), (-.2, 0, 0), m=mt(c)) for c, d, O in ()]),
    gat=lambda k: drehkanone(k, A, 6, schild_='eck', lc=BLAU, trichter='kasten'))
if __name__ == '__main__': los(31, GER)
