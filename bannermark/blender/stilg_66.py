# Belagerungsgeräte der Tibeter (Volk 66) im neuen Bildstil: weinrote Gestelle mit weißem Band, Yakkopf an der Ramme, Filzdach aus schwarzem Yakhaar, bunte Wimpelreihen, Steinkörbe, Bronzerohre mit Goldringen
#   Blender -b --factory-startup --python bannermark/blender/stilg_66.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg66
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
from stilextra_ostasien import z_berg, flachzeichen
WEIN, HOLZR, KALK, YAKF, OCK = 0x8a322c, 0x7c4632, 0xf0eadf, 0x3a322f, 0xe0a035; F5 = (0x3f78c8, 0xf4efe2, 0xc8402f, 0x4f9a4a, 0xe8bf3a)
A = Art(holz=HOLZR, holz2=WEIN, holz3=0x4a2c22, eisen=0x7a7f88, zier=M_GOLD, rad='scheibe', speichen=8, radfarbe=0x8a5a3c, schild='rund', rand=0x2f2622, zeichen=flachzeichen(z_berg), fahne='wimpel')
D_YAK = D_STROH.neu(c=[YAKF, 0x46403c, 0x332c2a], br=.32, la=.36)
def wimpelreihe(k, a, b, n=5, h=.1, w=.085, durch=.05):
    """Schnur mit kleinen Tüchern"""
    a, b = Vector(a), Vector(b); P = [a + (b - a) * (i / n) - Vector((0, 4 * durch * (i / n) * (1 - i / n), 0)) for i in range(n + 1)]; [leine(k, A.seil, p, q_, .008) for p, q_ in zip(P, P[1:])]; ry = math.atan2(-(b.z - a.z), b.x - a.x)
    for i in range(n): m = (P[i] + P[i + 1]) / 2; platte(k, T if i % 2 == 0 else F5[(i * 2 + 1) % 5], [(-w / 2, -h), (w / 2, -h), (w / 2, 0), (-w / 2, 0)], .008, tuple(m), (0, ry, 0), m='t' if i % 2 == 0 else 'v')
def wandschirm(k):
    """Schirm wie eine kleine Klostermauer: weiß, weinrotes Band, Schieferkante"""
    balken(k, KALK, (-.33, .15, 0), (.33, .15, 0), .32, .08, up=(0, 1, 0)); balken(k, WEIN, (-.32, .36, 0), (.32, .36, 0), .11, .1, up=(0, 1, 0)); balken(k, 0x6c6a72, (-.35, .435, 0), (.35, .435, 0), .05, .15, up=(0, 1, 0)); [scheibe_z(k, (x, .36, .055)) for x in (-.2, 0, .2)]; [schild(k, A, (x, .15, .06), (.11, .11), 0, 0, 'rund') for x in (-.17, .17)]
def scheibe_z(k, p):
    with k.at(p): scheibe_(k, .035)
def kopf_yak(k, A): kopf_tier('bueffel', .19, YAKF, 0xa39384, maehne=0x5a463a)(k, A)
GER = dict(
    ram=lambda k: ramme(k, A, kopf_yak, 'zelt', D_YAK, seite='schilde', first=M_GOLD, ort=WEIN, giebel=WEIN, stamm=0x8a5a3a, ms=1.1, B=.39),
    cat=lambda k: katapult(k, A, 'bock', 'tafel', wandschirm, 'korb', geschoss='stein', arm=0x9a6a44, extra=lambda k: wimpelreihe(k, (.27, .78, -.42), (.24, .74, .3))),
    bal=lambda k: speerschleuder(k, A, 'rueck', 'saeule', bogenfarbe=0x5a3a28, bug=lambda k: schild(k, A, (0, .03, .02), (.14, .14), 0, -.1, 'rund')),
    treb=lambda k: blide(k, A, 'turm', 'steine', 'tafel', 'stein', arm=0x9a6a44),
    can=lambda k: kanone(k, A, 'kammer', M_BRONZE, maul_='loewe', maulfarbe=M_GOLD, lc=WEIN, seite='schild'),
    bomb=lambda k: bombarde(k, A, 'kammer', EISEN, bett='balken', lc=HOLZR, seite='schilde'),
    how=lambda k: haubitze(k, A, 'glocke', M_BRONZE, lafette_='schlitten', lc=WEIN),
    gat=lambda k: drehkanone(k, A, 6, 0x6f7888, schild_='rund', lc=HOLZR, trichter='trichter'))
if __name__ == '__main__': los(66, GER)
