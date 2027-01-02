# Belagerungsgeräte der Saporoger Kosaken (Volk 41) im neuen Bildstil: Bohlenwände der Wagenburg mit Zinnen und Luken, Strohdächer, Stierkopf, Rossschweife, gekreuzte Säbel; schwere Wagenräder, kurze Geschütze auf Karren und Bootsschlitten
#   Blender -b --factory-startup --python bannermark/blender/stilg_41.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg41
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
HO, HO2, HO3, KARM, KALK, KUPF = 0x8f6a42, 0xa8804f, 0x65462c, 0xa83038, 0xf0e6d0, 0xb07a3c
D_HALM = D_STROH.neu(c=[0xd2b272, 0xc2a262, 0xdcc084])
def mondstern(k, r):
    """Liegender Halbmond mit Stern"""
    bild(k, r, [(-.8, .1), (-.55, -.45), (0, -.7), (.55, -.45), (.8, .1), (.5, -.12), (0, -.28), (-.5, -.12)]); sternchen(k, (0, r * .42, .004), r * .42, M_GOLD, 6, r * .15)
def luken(h=.5, w=.72, n=5, t=True):
    """Bohlenwand der Wagenburg: Zinnen, Schießluken, Streifen in Spielerfarbe"""
    def f(k):
        b = w / n
        for i in range(n): x = -w / 2 + b * (i + .5); y = h if i % 2 == 0 else h - .11; platte(k, (HO2, HO, tint(HO2, .88))[i % 3], [(-b / 2 + .003, 0), (b / 2 - .003, 0), (b / 2 - .003, y - .025), (0, y + (.02 if i % 2 == 0 else 0)), (-b / 2 + .003, y - .025)], .045, (x, 0, 0)); i % 2 and platte(k, 0x1f1713, [(-.04, -.018), (.04, -.018), (.04, .018), (-.04, .018)], .01, (x, h - .18, .024))
        t and platte(k, T, [(-w / 2, -.045), (w / 2, -.045), (w / 2, .045), (-w / 2, .045)], .012, (0, h * .38, .028), m='t'); balken(k, HO3, (-w / 2, .05, .035), (w / 2, .05, .035), .05, .03)
        with k.at((0, h * .38, .036)): mondstern(k, .075)
    return f
def saebelkreuz(k, s=.2):
    """Gekreuzte Säbel"""
    for e in (1, -1):
        P = [(e * (-.5 + 1.05 * t) * s, (-.5 + 1.1 * t) * s - .2 * s * math.sin(t * PI), .012 * e) for t in (0, .3, .6, 1)]; [balken(k, 0x9aa5b4, a, b, .032, .012) for a, b in zip(P, P[1:])]; knauf(k, M_GOLD, P[0], .026)
def reifen(z0, n, d, r, c=M_GOLD): return lambda k: [ring(k, c, (0, 0, z0 + i * d), (0, 0, 1), r, .035, r * .7) for i in range(n)]
A = Art(holz=HO, holz2=HO2, holz3=HO3, hell=0xc09a64, eisen=0x7d8794, zier=M_GOLD, balken='kant', rad='speichen', speichen=6, radfarbe=HO2, schild='rund', rand=M_GOLD, zeichen=mondstern, fahne='schweif')
GER = dict(
    ram=lambda k: ramme(k, A, kopf_tier('stier', .16, 0x7d8794, KALK), 'giebel', D_HALM, L=1.12, B=.36, H=.5, seite='tafel', giebel=HO2, ms=1.5),
    cat=lambda k: katapult(k, A, 'onager', 'bretter', luken(.44, .66), 'korb', polster=KARM, geschoss='feuer', bock_zier=lambda k: saebelkreuz(k, .3)),
    bal=lambda k: speerschleuder(k, A, 'rueck', 'karren', bogenfarbe=0x8a4a30, schirm_='tuch' if 0 else None, bug=lambda k: saebelkreuz(k, .2)),
    treb=lambda k: blide(k, A.neu(balken='rund'), 'dreibein', 'fass', 'streifen', 'stein'),
    can=lambda k: kanone(k, A, 'feld', KUPF and M_BRONZE, lc=HO2),
    bomb=lambda k: bombarde(k, A, 'stab', 0x7a8492, seite='tafel', bett='schlitten'),
    how=lambda k: haubitze(k, A, 'glatt', M_KUPFER, lc=KARM),
    gat=lambda k: drehkanone(k, A, 7, M_BRONZE, schild_='zinnen', lc=HO2, trichter='kasten'))
if __name__ == '__main__': los(41, GER)
