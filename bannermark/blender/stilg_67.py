# Belagerungsgeräte der Polynesier (Volk 67) im neuen Bildstil: Auslegerboot als Fahrgestell, gebundene Stangen mit Kokosseil statt Beschlägen, Palmblattdach, Haifischzähne, Krebsscherensegel als Banner
#   Blender -b --factory-startup --python bannermark/blender/stilg_67.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg67
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
STANGE, DUNK, BOOT, BOOT2, TAPA, ROT_, GELB, ZAHN, KOKOS, BAS, PAL = 0xb98a52, 0x6e4828, 0x8a4a34, 0x6a3626, 0xe6d3ad, 0xc23a34, 0xf2c33c, 0xf6efdf, 0xcdb27c, 0x4a4e56, [0x9a9562, 0xaea06a, 0x858a58]
def sonne(k, r): [platte(k, GELB if i % 2 else TAPA, [(math.cos(a - .2) * r * .35, math.sin(a - .2) * r * .35), (math.cos(a + .2) * r * .35, math.sin(a + .2) * r * .35), (math.cos(a) * r, math.sin(a) * r)], .006) for i, a in enumerate([j / 8 * TAU for j in range(8)])]
A = Art(holz=STANGE, holz2=BOOT, holz3=DUNK, eisen=0x6f7888, zier=GELB, balken='bambus', rad='scheibe', radfarbe=BOOT, schild='rund', rand=TAPA, muster=[T], zeichen=sonne, fahne='zunge', seil=KOKOS, hell=0xcfa066)
def rumpf_(k, e, x=.4, l=1.3):
    """Schwimmer: schlankes Kanu außen am Fahrgestell, hoch über den Rädern festgebunden"""
    y = .42; rohr(k, BOOT2, [(e * x, y + .1, -l / 2, .012, .015), (e * x, y, -l * .36, .045, .05), (e * x, y - .02, 0, .055, .06), (e * x, y, l * .36, .045, .05), (e * x, y + .14, l / 2, .012, .015)], 7, 1, up=(0, 1, 0)); [walze(k, STANGE, (e * .18, .4, z), (e * (x + .05), y + .05, z), .02, n=5) for z in (-.3, .3)]
def zaehne(k, a, b, n=6, d=(0, 0, 1), s=.04):
    """Reihe Haifischzähne entlang einer Kante"""
    for i in range(n): t = (i + .5) / n; p = tuple(a[j] + (b[j] - a[j]) * t for j in range(3)); k.cone(ZAHN, p, s * .6, s * 1.7, 3, (PI / 2 if d[2] > 0 else 0, 0, -PI / 2 * d[0]))
def kopf_hai(k, A): ring(k, KOKOS, (0, 0, 0), (0, 0, 1), .125, .1, .08, 9); tier(k, 'hai', 0x7d8a96, .165, (0, 0, .1), 0xe9edf0)
def blattschirm(k):
    """Schirm aus Flechtmatte zwischen zwei Masten, oben Zähne"""
    [walze(k, DUNK, (e * .31, -.03, 0), (e * .31, .46, 0), .028, .022, 6) for e in (1, -1)]; tuch(k, [(-.31, .42, .0), (.31, .42, .0), (.31, .04, .02), (-.31, .04, .02)], TAPA, 0xc9a262, 5); walze(k, STANGE, (-.35, .42, 0), (.35, .42, 0), .02, n=5); schild(k, A, (0, .24, .04), (.13, .13)); zaehne(k, (-.28, .44, 0), (.28, .44, 0), 7, (0, 1, 0))
def federn_(k, p, h=.17): [platte(k, c, [(0, 0), (.025, h * .5), (0, h), (-.025, h * .5)], .01, p, (0, 0, a), m='t' if c == T else 'v') for c, a in ((ROT_, .5), (T, 0), (GELB, -.5))]
def segelbanner(k, p, h=.62):
    """Kleines Krebsscherensegel in Spielerfarbe"""
    x, y, z = p; walze(k, DUNK, p, (x, y + h, z), .016, n=5); O = [(0, .12), (.2, .62), (.1, .45), (.0, .42), (-.12, .5), (-.24, .66)]
    for e in (1, -1): faces(k, [(x + a * .9, y + b * h * 1.5, z + e * .008 - .0) for a, b in O], [((0, i, i + 1) if e > 0 else (0, i + 1, i)) for i in range(1, 5)], [rgb(tint(T, .95 if i % 2 else 1.05)) for i in range(4)], 't')
    walze(k, STANGE, (x, y + .18 * h, z), (x + .185, y + .94 * h, z), .012, n=4); walze(k, STANGE, (x, y + .18 * h, z), (x - .22, y + 1.0 * h, z), .012, n=4)
def steinnetz(k, A): kopf_stein(k, A, BAS)
GER = dict(
    ram=lambda k: (ramme(k, A, kopf_hai, 'zelt', D_SCHILF.neu(c=PAL), first=DUNK, seite=None, giebel=False, zeichen=False, ms=1.9, B=.335, mast=None), segelbanner(k, (0, .9, -.5), .5), federn_(k, (0, 1.0, .6))),
    cat=lambda k: (katapult(k, A, 'gabel', 'flecht', blattschirm, 'korb', geschoss='feuer'), [federn_(k, (e * .33, .82, .21)) for e in (1, -1)]),
    bal=lambda k: speerschleuder(k, A, 'holz', 'bock', bogenfarbe=BOOT, platte_=True, bug=lambda k: zaehne(k, (-.06, 0, .0), (.06, 0, .0), 3, (0, 0, 1), .05)),
    treb=lambda k: blide(k, A, 'dreibein', 'korb', 'matte', haspel='rad'),
    can=lambda k: kanone(k, A, 'glatt', M_BRONZE, zier=ROT_, lc=BOOT, lafette_='geschnitzt', maul_='hai', maulfarbe=0x7d8a96, seite='schild'),
    bomb=lambda k: bombarde(k, A, 'kammer', 0x6f7884, zier=GELB, bett='schlitten', seite=None, lc=STANGE, extra=lambda k: [(rumpf_(k, e), zaehne(k, (e * .4, .455, -.25), (e * .4, .455, .25), 4, (0, 1, 0))) for e in (1, -1)]),
    how=lambda k: haubitze(k, A, 'vase', M_BRONZE, zier=ROT_, lc=BOOT),
    gat=lambda k: drehkanone(k, A, 6, 0x6f7888, M_GOLD, schild_='rund', lc=BOOT, trichter='trichter'))
if __name__ == '__main__': los(67, GER)
