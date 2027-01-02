# Belagerungsgeräte der Portugiesen (Volk 60) im neuen Bildstil: Karavellensegel als Dach, gedrehte Taue um Rohre und Pfosten, Rammkopf als bronzene Armillarsphäre, schlanke Hinterlader
#   Blender -b --factory-startup --python bannermark/blender/stilg_60.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg60
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
from stilextra_seefahrer import armillar, tau, zwei, kacheln
SAMT, WEIN, LIOZ_, TAUF = 0x2f6a4c, 0x8c2f3c, 0xefe9dc, 0xd9c48e
def sph_(k, r, c=M_GOLD):
    n = 10
    for f, d in ((1., .2), (.5, .18)): P = [(math.sin(i / n * TAU), math.cos(i / n * TAU)) for i in range(n)]; faces(k, [(x * r * f, y * r, .012) for x, y in P] + [(x * r * (f - d), y * r * (1 - d), .012) for x, y in P], [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], [rgb(c)] * n)
    balken(k, c, (-r, -.55 * r, .01), (r, .55 * r, .01), r * .16, .01)
def spitze60(k): armillar(k, (0, .05, 0), .055, M_GOLD, 7)
A = Art(holz=0x8a5a34, holz2=0xb07c48, holz3=0x5e3a22, eisen=EISEN, zier=M_GOLD, seil=TAUF, rad='speichen', speichen=8, radfarbe=SAMT, schild='rund', rand=M_GOLD, zeichen=sph_, fahne='spitz', spitze=spitze60)
def kopf_sphaere(k, A):
    """Bronzene Kugel in goldenen Reifen"""
    ring(k, A.eisen, (0, 0, 0), (0, 0, 1), .13, .12, .08, 10); dreh(k, [tint(M_BRONZE, .9), M_BRONZE, tint(M_BRONZE, 1.2), M_BRONZE], [(0, .04), (.13, .07), (.16, .17), (.13, .27), (0, .31)], 11, r=(PI / 2, 0, 0)); [ring(k, M_GOLD, (0, 0, .175), d, .178, .035, .155, 12) for d in ((1, 0, 0), (0, 1, 0), (.5, .35, 1))]; dreh(k, M_GOLD, [(.05, .3), (0, .4)], 6, r=(PI / 2, 0, 0))
def taue(Z, rx=0.):
    """Gedrehte Taue um ein Rohr (am beweglichen Teil); Z = (z, Radius) …, rx = Neigung des Rohrs"""
    def g(k):
        with k.at((0, 0, 0), 0, 1, rx): [balken(k, tint(TAUF, 1. if i % 2 else .84), (math.sin(a) * r, math.cos(a) * r, z - .02), (math.sin(a + TAU / 9) * r, math.cos(a + TAU / 9) * r, z + .025), .035, .035) for z, r in Z for i in range(9) for a in (i / 9 * TAU,)]
    return g
def segelschirm(k):
    """Gespanntes Segel zwischen zwei Spieren mit Sphäre"""
    [walze(k, A.holz2, (s * .33, -.04, 0), (s * .33, .5, 0), .022, n=5) for s in (1, -1)]; walze(k, A.holz2, (-.38, .46, 0), (.38, .46, 0), .02, n=5); tuch(k, [(-.32, .45, .02), (.32, .45, .02), (.3, .03, .05), (-.3, .03, .05)], T, None, 4); [tuch(k, [(x - .05, .45, .03), (x + .05, .45, .03), (x + .045, .03, .06), (x - .045, .03, .06)], LIOZ_, None, 1) for x in (-.2, .2)]
    with k.at((0, .25, .055)): scheibe_(k, .1, LIOZ_); k.st.append(k.st[-1] @ Matrix.Translation((0, 0, .024))); sph_(k, .075); k.st.pop()
def lateindach(k, S, s):
    """Spieren und Reffbänder auf dem Segeldach"""
    for x in (-.36, 0, .36): auflegen(k, S, x, .5, .03); walze(k, A.holz2, (0, -.27, 0), (0, .27, 0), .016, n=5); k.st.pop()
GER = dict(
    ram=lambda k: ramme(k, A, kopf_sphaere, 'zelt', D_TUCH_T, L=1.26, B=.46, H=.56, y=.46, seite='bretter', first=0xb07c48, giebel=False, auf=lateindach, mast=(0, -.3), extra=lambda k: [tau(k, (s * .31, .33, -.5), (s * .31, .33, .5), .05, TAUF) for s in (1, -1)]),
    cat=lambda k: katapult(k, A, 'joch', 'bretter', segelschirm, 'korb', polster=WEIN, geschoss='topf'),
    bal=lambda k: speerschleuder(k, A, 'rueck', 'karren', bogenfarbe=WEIN, platte_=True, bug=lambda k: armillar(k, (0, .1, 0), .09, M_GOLD, 8)),
    treb=lambda k: blide(k, A, 'dreibein', 'fass', 'streifen', extra=lambda k: [tau(k, (s * .33, .3, -.55), (s * .33, .3, .55), .05, TAUF) for s in (1, -1)]),
    can=lambda k: kanone(k, A, 'feld', M_BRONZE, lc=WEIN, rr=.088, am_rohr=taue(((-.1, .1), (.2, .09), (.4, .08)), -.06)),
    bomb=lambda k: bombarde(k, A, 'kammer', tint(M_BRONZE, .95), lc=SAMT, bett='balken', seite='bretter', am_rohr=taue(((-.02, .225), (.3, .22)), -.1)),
    how=lambda k: haubitze(k, A, 'vase', M_BRONZE, lc=SAMT, am_rohr=taue(((.2, .135),), -.62)),
    gat=lambda k: drehkanone(k, A, 7, M_BRONZE, schild_='rund', lc=WEIN))
if __name__ == '__main__': los(60, GER)
