# Belagerungsgeräte der Waräger der Rus (Volk 62) im neuen Bildstil: kieloben gelegtes Langschiff als Dach der Ramme, breite Dänenaxt als Rammkopf, Drachensteven, Schildreihen, Felle und Kettenbehang; geschmiedete Rohre mit Drachenmaul
#   Blender -b --factory-startup --python bannermark/blender/stilg_62.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg62
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
HO, HO2, HO3, HELL_, KRAPP, KNOCH, OCK = 0x6f5038, 0x8a6444, 0x50382a, 0xb58350, 0xa8382c, 0xe9dcc0, 0xd09a3c
D_TEER = D_HOLZ.neu(c=[0x6f5440, 0x604735, 0x80634c])
def falke(k, r): bild(k, r, [(0, -.95), (.2, -.35), (.42, .1), (.72, .8), (.2, .35), (0, .65), (-.2, .35), (-.72, .8), (-.42, .1), (-.2, -.35)], KNOCH)
def steven(k, p, s=.16, vorn=1, c=HELL_):
    """Drachensteven: geschwungener Hals, Kopf mit offenem Maul und Kamm; vorn = 1 schaut nach +z"""
    with k.at(p, 0 if vorn > 0 else PI, s):
        rohr(k, c, [(0, -.3, -.5, .2, .2), (0, .35, -.2, .2, .2), (0, .95, -.1, .17, .18), (0, 1.35, .1, .18, .18)], 7, 1); koerper(k, [(x * w, y, z) for y, z, w in ((1.25, .1, .2), (1.66, .05, .17), (1.3, .95, .09), (1.52, .9, .09)) for x in (1, -1)], [(0, 2, 6, 4), (3, 1, 5, 7), (2, 3, 7, 6), (1, 0, 4, 5), (4, 6, 7, 5), (0, 1, 3, 2)], tint(c, 1.1)); koerper(k, [(x * w, y, z) for y, z, w in ((1.16, .1, .14), (1.27, .1, .14), (1.02, .8, .06), (1.12, .8, .06)) for x in (1, -1)], [(0, 2, 6, 4), (3, 1, 5, 7), (2, 3, 7, 6), (1, 0, 4, 5), (4, 6, 7, 5), (0, 1, 3, 2)], KRAPP)
        [knauf(k, M_GOLD, (e * .17, 1.53, .3), .07) for e in (1, -1)]; [koerper(k, [(e * .05, y, z - .1) for e in (1, -1)] + [(e * .05, y - .18, z + .06) for e in (1, -1)] + [(0, y + .16, z - .2)], [(0, 1, 3, 2), (0, 2, 4), (3, 1, 4), (1, 0, 4), (2, 3, 4)], KRAPP) for y, z in ((1.72, .0), (1.38, -.18), (.95, -.32))]; ring(k, M_GOLD, (0, .6, -.15), (0, 1, .15), .24, .1, .15, 8)
def axtkopf(k, A):
    """Rammkopf: breite Dänenaxt, Schneide senkrecht nach vorn"""
    ring(k, A.eisen, (0, 0, 0), (0, 0, 1), .13, .12, .08, 10); ring(k, M_GOLD, (0, 0, .08), (0, 0, 1), .11, .04, .06, 9); O = [(-.045, .06), (.045, .06), (.055, .15), (.13, .25), (.21, .29), (.14, .345), (0, .37), (-.14, .345), (-.21, .29), (-.13, .25), (-.055, .15)]
    with k.at((0, 0, 0), -PI / 2): platte(k, 0x8fa0b2, [(z, y) for y, z in O], .07, wolb=.01, c2=0xdbe6f0); [platte(k, M_GOLD, [(.12, -.04), (.2, -.07), (.2, .07), (.12, .04)], .006, (0, 0, s * .042)) for s in (1, -1)]
def langbord(h=.42, w=.72, n=3):
    """Schutzwand aus Klinkerplanken eines Schiffs mit Rundschilden auf dem Dollbord"""
    def f(k):
        for i in range(4): balken(k, (HO2, HO, HO2, HO3)[i], (-w / 2, .06 + i * h / 4, .012 * (i % 2)), (w / 2, .06 + i * h / 4, .012 * (i % 2)), h / 4 + .012, .05, fase=0)
        for i in range(n): x = (-.5 + (i + .5) / n) * w; schild(k, A, (x, h * .78, .05), (.125, .125), muster=None if i % 2 == 0 else [T, KNOCH], zeichen=i % 2 == 0)
        [steven(k, (e * (w / 2 - .01), h * .66, .0), .15) for e in (1, -1)]
    return f
def borde(k): [schild(k, A, (e * .262, .48, z), (.105, .105), e * PI / 2, muster=m, zeichen=False) for e in (1, -1) for z, m in ((-.3, [T, KNOCH]), (0, None), (.3, [T, KRAPP]))]
def ketten(z=.56, n=6):
    """Kettenbehang vor der Luke"""
    def f(k): [balken(k, 0x8c98a6, (-.17 + .34 * i / (n - 1), .84, z), (-.17 + .34 * i / (n - 1), .7 - .03 * (i % 2), z), .03, .018, fase=0) for i in range(n)]
    return f
A = Art(holz=HO, holz2=HO2, holz3=HO3, hell=HELL_, eisen=0x7d8794, zier=M_GOLD, balken='rund', rad='scheibe', radfarbe=HO2, schild='rund', rand=0x7d8794, zeichen=falke, fahne='vexillum')
K_ = A.neu(balken='kant')
GER = dict(
    ram=lambda k: ramme(k, K_, axtkopf, 'tonne', D_TEER, L=1.06, B=.37, H=.46, seite='schilde', giebel=HO2, ort=KRAPP, ms=1.6, auf=auf_fellen(n=1), extra=lambda k: (steven(k, (0, .9, .5), .25))),
    cat=lambda k: katapult(k, A, 'joch', 'schilde', langbord(), 'schlinge', polster=KRAPP, geschoss='topf'),
    bal=lambda k: speerschleuder(k, K_, 'holz', 'karren', bogenfarbe=HELL_, bug=lambda k: steven(k, (0, .03, .03), .14)),
    treb=lambda k: blide(k, A, 'bock', 'steine', 'schilde', 'stein', extra=lambda k: [steven(k, (e * .26, .36, .56), .2) for e in (1, -1)]),
    can=lambda k: kanone(k, A, 'stab', 0x77828f, maul_='drache', maulfarbe=M_BRONZE, lc=HO2),
    bomb=lambda k: bombarde(k, A, 'stab', 0x6f7b88, seite='schilde', bett='schlitten'),
    how=lambda k: haubitze(k, A, 'kammer', 0x77828f, lc=HO2),
    gat=lambda k: drehkanone(k, A, 6, 0x77828f, schild_='rund', lc=HO2, trichter='trommel'))
if __name__ == '__main__': los(62, GER)
