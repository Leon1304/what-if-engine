# Belagerungsgeräte der Franzosen (Volk 28) im neuen Bildstil: blau gestrichene Lafetten in Spielerfarbe mit schlanken Bronzerohren, steile Schieferdächer und Spitzhüte wie am Schloss, Lilien in Gold, Setzschilde der Armbrustschützen als Schirm
#   Blender -b --factory-startup --python bannermark/blender/stilg_28.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg28
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
_h = [(0, 1), (.2, .7), (.27, .4), (.15, .06), (.36, .26), (.62, .42), (.86, .3), (.9, .02), (.72, -.18), (.66, .05), (.5, .07), (.33, -.12), (.44, -.16), (.44, -.32), (.17, -.32), (.25, -.7), (0, -.95)]
LILIE = _h + [(-x, y) for x, y in _h[-2:0:-1]]; LEIN_, WEIN = 0xf3ead6, 0x8c4248; SCHI28 = Deck('schindel', [0x5d6c82, 0x4d5b70, 0x6f7f96], br=.42, la=.42, hell=(.9, 1.1), dick=.06)
def lilie_(k, r): bild(k, r * .95, LILIE)
A = Art(holz=0x9a6b42, holz2=0x7a5232, holz3=0x5c3e28, hell=0xd0a468, eisen=0x7f8a9a, zier=M_GOLD, rad='speichen', speichen=8, balken='kant', schild='wappen', rand=M_GOLD, zeichen=lilie_, fahne='schwalbe')
def spitzen(z, y, h=.24, c=0x5d6c82):
    """Kleine Spitzhüte mit goldenem Knauf an den Dachenden"""
    def f(k): [(dreh(k, [LEIN_, c, c], [(.07, y - .08), (.1, y), (.05, y + h * .5), (0, y + h)], 7, p=(0, 0, e * z)), knauf(k, M_GOLD, (0, y + h, e * z), .025)) for e in (1, -1)]
    return f
def setzschilde(k):
    """Drei hohe Pavesen mit Mittelgrat nebeneinander"""
    for i in range(3):
        x = (i - 1) * .27; koerper(k, [(x - .12, .24, .34), (x - .03, .24, .38), (x + .03, .24, .38), (x + .12, .24, .34), (x - .12, .72, .31), (x - .03, .78, .35), (x + .03, .78, .35), (x + .12, .72, .31)], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6)], T if i != 1 else T, 't'); koerper(k, [(x - .025, .26, .382), (x + .025, .26, .382), (x + .025, .77, .352), (x - .025, .77, .352), (x - .025, .26, .39), (x + .025, .26, .39), (x + .025, .77, .36), (x - .025, .77, .36)], [(4, 5, 6, 7)], LEIN_ if i != 1 else M_GOLD); [balken(k, M_GOLD, a, b, .02, .02, fase=0) for a, b in (((x - .12, .72, .315), (x, .785, .355)), ((x, .785, .355), (x + .12, .72, .315)))]
    balken(k, A.holz2, (-.4, .5, .31), (.4, .5, .31), .05); [k.st.append(k.st[-1] @ Matrix.Translation((x, .5, .405)) @ Matrix.Rotation(-.12, 4, 'X')) or lilie_(k, .07) or k.st.pop() for x in (-.27, .27)]
def kopf_speer28(k, A):
    """Bronzener Dorn mit Lilienkranz"""
    ring(k, M_BRONZE, (0, 0, .0), (0, 0, 1), .14, .1, .08, 10); dreh(k, [M_BRONZE, tint(M_BRONZE, 1.15), M_BRONZE, M_GOLD], [(.15, .05), (.17, .1), (.12, .17), (.07, .22), (0, .36)], 8, r=(PI / 2, 0, 0))
    for i in range(4):
        with k.at((math.sin(i * PI / 2 + PI / 4) * .12, math.cos(i * PI / 2 + PI / 4) * .12, .17)): knauf(k, M_GOLD, (0, 0, 0), .03)
def huete(k): [(dreh(k, [LEIN_, 0x5d6c82, 0x5d6c82], [(.05, 1.38), (.085, 1.4), (.0, 1.66)], 7, p=(e * .3, 0, 0)), knauf(k, M_GOLD, (e * .3, 1.67, 0), .022)) for e in (1, -1)]
GER = dict(
    ram=lambda k: ramme(k, A, kopf_speer28, 'spitz', SCHI28, L=1.12, B=.385, H=.62, y=.5, ort=LEIN_, first=0x3b485a, ms=.95, giebel=LEIN_, zeichen=True, seite='tafel', extra=spitzen(.5, 1.1, .2)),
    cat=lambda k: katapult(k, A, 'bock', 'tafel', setzschilde, 'loeffel', polster=WEIN),
    bal=lambda k: speerschleuder(k, A, 'stahl', 'saeule', platte_=True, w=.54),
    treb=lambda k: blide(k, A, 'bock', 'kasten', 'schilde', extra=huete),
    can=lambda k: kanone(k, A, 'feld', M_BRONZE, zier=M_GOLD, lc=T, lafette_='wangen', seite=None),
    bomb=lambda k: bombarde(k, A, 'kammer', 0x6a7484, zier=M_GOLD, bett='balken', seite='tafel', rr=.215),
    how=lambda k: haubitze(k, A, 'feld', M_BRONZE, zier=M_GOLD, lc=T, lafette_='wangen', seite=None, band=False),
    gat=lambda k: drehkanone(k, A, 10, M_BRONZE, schild_='rund', lc=0x7d8ea0, lafette_='kasten', trichter='trommel'))
if __name__ == '__main__': los(28, GER)
