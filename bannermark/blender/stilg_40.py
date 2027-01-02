# Belagerungsgeräte der Venezianer (Volk 40) im neuen Bildstil: Galeerenbug mit Rammsporn, rot-goldene Streifentücher, Löwenkopf, Setzschilde, Bronzerohre mit Perlbändern
#   Blender -b --factory-startup --python bannermark/blender/stilg_40.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg40
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
from stilextra_seefahrer import LOEWE, FLUEGEL, dreiecke
WEINR, CREME, NACHT = 0x9a2c36, 0xf3ead8, 0x2a2830
def loewe_(k, r, c=M_GOLD):
    for U, f, z in ((LOEWE, c, .012), (FLUEGEL, 0xf6e2a0, .017)): D = dreiecke(U); faces(k, [(x * r, y * r, z) for x, y in U], D, [rgb(f)] * len(D))
def scheibl(k, r): scheibe_(k, r * 1.15, WEINR); k.st.append(k.st[-1] @ Matrix.Translation((0, 0, .022))); loewe_(k, r * .95); k.st.pop()
def spitzel(k): kugel(k, M_GOLD, (0, .03, 0), (.035, .035, .035), 7); k.cone(M_GOLD, (0, .05, 0), .022, .1, 5)
A = Art(holz=0x7a4630, holz2=0xa8633c, holz3=0x54301f, eisen=EISEN, zier=M_GOLD, rad='speichen', speichen=10, radfarbe=WEINR, schild='tartsche', rand=M_GOLD, zeichen=loewe_, fahne='vexillum', spitze=spitzel)
def perlen(Z, rx=0., c=None):
    """Perlbänder um ein Rohr"""
    def g(k):
        with k.at((0, 0, 0), 0, 1, rx): [(ring(k, c or tint(M_BRONZE, 1.2), (0, 0, z), (0, 0, 1), r + .012, .05, r - .03, 12), [kugel(k, 0xf3dc98, (math.sin(a) * (r + .012), math.cos(a) * (r + .012), z), (.018, .018, .018), 5) for a in [i / 8 * TAU for i in range(8)]]) for z, r in Z]
    return g
def setzwand(k):
    """Drei Setzschilde nebeneinander, in der Mitte der Löwe"""
    for i, x in enumerate((-.27, 0, .27)): platte(k, T if i != 1 else WEINR, [(x - .125, -.02), (x + .125, -.02), (x + .125, .46), (x, .52), (x - .125, .46)], .05, (0, 0, .02), m='t' if i != 1 else 'v'); platte(k, M_GOLD if i == 1 else CREME, [(x - .025, 0), (x + .025, 0), (x + .025, .47), (x - .025, .47)], .02, (0, 0, .05))
    with k.at((0, .27, .065)): scheibl(k, .1)
def sporn(k, A):
    """Galeerensporn: Bronzelöwe mit vergoldetem Dorn"""
    kopf_tier('loewe', r=.14, c=M_BRONZE)(k, A); k.cone(M_GOLD, (0, -.07, .3), .045, .16, 6, (PI / 2, 0, 0))
def bug(k, S, s):
    """Goldene Leisten auf dem Streifentuch"""
    for x in (-.52, .52): auflegen(k, S, x, .5, .03); walze(k, M_GOLD, (0, -.27, 0), (0, .27, 0), .018, n=5); k.st.pop()
D_ROT = D_TUCH.neu(c=[WEINR], m='v') if 'D_TUCH' in globals() else D_TUCH_T
GER = dict(
    ram=lambda k: ramme(k, A, sporn, 'tonne', D_TUCH, L=1.26, B=.4, H=.5, y=.46, seite='tuch', first=M_GOLD, giebel=False, auf=bug, mast=(0, -.3)),
    cat=lambda k: katapult(k, A, 'onager', 'schilde', setzwand, 'schlinge', polster=WEINR, geschoss='topf'),
    bal=lambda k: speerschleuder(k, A, 'stahl', 'bock', platte_=True, bug=lambda k: (setz(k))),
    treb=lambda k: blide(k, A, 'turm', 'kasten', 'streifen', extra=lambda k: [walze(k, M_GOLD, (s * .36, .3, -.5), (s * .36, .3, .5), .02, n=5) for s in (1, -1)]),
    can=lambda k: kanone(k, A, 'feld', M_BRONZE, lc=WEINR, rr=.09, am_rohr=perlen(((-.05, .1), (.42, .075)), -.06)),
    bomb=lambda k: bombarde(k, A, 'glatt', tint(M_BRONZE, .95), maul_='loewe', lc=NACHT, bett='schlitten', seite='bretter', am_rohr=perlen(((.0, .215),), -.1)),
    how=lambda k: haubitze(k, A, 'glocke', M_BRONZE, lc=WEINR, am_rohr=perlen(((.14, .14),), -.62)),
    gat=lambda k: drehkanone(k, A, 6, M_BRONZE, schild_='tartsche', lc=NACHT, maul_=None))
def setz(k): platte(k, T, [(-.11, -.1), (.11, -.1), (.11, .12), (0, .17), (-.11, .12)], .04, (0, .1, .02), m='t'); k.st.append(k.st[-1] @ Matrix.Translation((0, .11, .045))); loewe_(k, .08); k.st.pop()
if __name__ == '__main__': los(40, GER)
