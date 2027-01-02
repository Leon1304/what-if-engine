# Belagerungsgeräte der Sturmküste (Volk 7) im neuen Bildstil: Kielhaus als Rammdach, Haikopf, Anker als Gegengewicht, Segeltuch, Schiffslafetten mit kleinen Vollrädern, Fischbein und Tauwerk
#   Blender -b --factory-startup --python bannermark/blender/stilg_7.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg7
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
from stilextra_seefahrer import balkenf, kreis
TEER, TEER2, KALK, BEIN, MESS, ROST, GRAU, GUSS = 0x5c452f, 0x4b3826, 0xeae2cc, 0xefe7d2, M_GOLD, 0x8a5444, 0xa08c68, 0x4a515e
def zank(k, r, c=0xf4ecd8):
    """Anker als flaches Zeichen"""
    O = [(math.sin(a) * .78, -.1 - math.cos(a) * .72) for a in [-1.2 + 2.4 * i / 4 for i in range(5)]]
    for i, P in enumerate([balkenf((0, -.8), (0, .5), .25), balkenf((-.52, .36), (.52, .36), .21), kreis(.25, 8, 0, .72)] + [balkenf(a, b, .26) for a, b in zip(O, O[1:])] + [[(e * 1.0, -.3), (e * .48, -.22), (e * .8, .18)] for e in (1, -1)]):
        A_ = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(P, P[1:] + P[:1])); faces(k, [(x * r, y * r, .012 + i * .001) for x, y in P], [tuple(range(len(P)))[::1 if A_ > 0 else -1]], [rgb(c)])
def spitz7(k): k.rod(MESS, (0, 0, 0), (0, .1, 0), .014, 5); kugel(k, MESS, (0, .12, 0), (.028, .028, .028), 7)
A = Art(holz=TEER, holz2=GRAU, holz3=TEER2, eisen=GUSS, zier=MESS, rad='scheibe', radfarbe=ROST, schild='rund', rand=BEIN, zeichen=zank, fahne='schwalbe', spitze=spitz7)
B = Art(holz=TEER, holz2=GRAU, holz3=TEER2, eisen=GUSS, zier=MESS, rad='speichen', speichen=8, radfarbe=GRAU, schild='rund', rand=BEIN, zeichen=zank, fahne='schwalbe', spitze=spitz7)
def kiel(k, S=None, s=None):
    """Kielbalken, Ruderblatt und Spanten aus Walknochen auf dem runden Dach"""
    for x in (-.5, 0, .5): auflegen(k, S, x, .5, .035); walze(k, BEIN, (0, -.22, 0), (0, .22, 0), .024, n=5); k.st.pop()
    for y in (.16, .2): auflegen(k, S, 0, y, .03); k.box(T, (0, -.05, 0), (1.3, .11, .025), b=0, m='t'); k.st.pop(); break
def segelschirm(k):
    """Schutzschirm aus einem Rahsegel"""
    G = [[((j / 6 - .5) * .84, .62 - .56 * i / 3, .03 + .09 * math.sin(i / 3 * PI)) for j in range(7)] for i in range(4)]; walze(k, GRAU, (-.47, .63, .03), (.47, .63, .03), .024, n=6)
    for i in range(3):
        for j in range(6): P = [G[i][j], G[i + 1][j], G[i + 1][j + 1], G[i][j + 1]]; c = T if j % 2 == 0 else KALK; faces(k, P, [(0, 1, 2, 3)], [rgb(c)], 't' if c == T else 'v'); faces(k, [(x, y, z - .012) for x, y, z in P], [(3, 2, 1, 0)], [rgb(c)], 't' if c == T else 'v')
    k.st.append(k.st[-1] @ Matrix.Translation((0, .33, .125))); scheibe_(k, .15, KALK); k.st.append(k.st[-1] @ Matrix.Translation((0, 0, .02))); zank(k, .12, GUSS); k.st.pop(); k.st.pop()
def ankerlast(k, S=None, s=None):
    """Großer Anker vor dem Gegengewicht, auf dem Rahmen festgelascht"""
    with k.at((0, .16, .7), 0, .6, -.25): k.beam(GUSS, (0, .04, 0), (0, .8, 0), .08, .08, 0); k.beam(GRAU, (-.28, .68, 0), (.28, .68, 0), .08, .08, 0); k.tube(GUSS, [(-.34, .32, 0), (-.24, .1, 0), (0, .02, 0), (.24, .1, 0), (.34, .32, 0)], .045, 5); [k.cone(GUSS, (e * .34, .28, 0), .09, .18, 4) for e in (1, -1)]
def taue(Z, rx=0., c=0xcbb07c):
    def g(k):
        with k.at((0, 0, 0), 0, 1, rx): [ring(k, c if i % 2 else tint(c, .85), (0, 0, z + i * .032), (0, 0, 1), r + .016, .034, r - .03, 11) for z, r in Z for i in range(3)]
    return g
RUMPF = Deck('bohle', [TEER, TEER2, 0x6d5339], br=.2, hell=(.9, 1.1), dick=.04)
GER = dict(
    ram=lambda k: ramme(k, A, kopf_tier('hai', r=.15, c=0x7d8a96), 'tonne', RUMPF, L=1.26, B=.38, H=.52, y=.44, seite='bretter', first=GRAU, giebel=True, auf=kiel, mast=(0, -.3)),
    cat=lambda k: katapult(k, B, 'gabel', 'bretter', segelschirm, 'korb', geschoss='topf'),
    bal=lambda k: speerschleuder(k, B, 'holz', 'karren', bogenfarbe=BEIN, platte_=True),
    treb=lambda k: blide(k, B, 'dreibein', 'fass', 'bretter', extra=ankerlast),
    can=lambda k: kanone(k, A, 'feld', GUSS, zier=MESS, lc=ROST, am_rohr=taue(((.02, .1),), -.06), raeder_=None),
    bomb=lambda k: bombarde(k, A, 'kammer', GUSS, zier=MESS, lc=TEER, bett='schlitten', seite='bretter', maul_=None, am_rohr=taue(((.0, .215), (.3, .215)), -.1)),
    how=lambda k: haubitze(k, A, 'vase', M_BRONZE, maul_='hai', maulfarbe=0x7d8a96, lc=T, am_rohr=taue(((-.05, .15),), -.62)),
    gat=lambda k: drehkanone(k, B, 6, GUSS, schild_='wappen', lc=ROST, trichter='trommel'))
if __name__ == '__main__': los(7, GER)
