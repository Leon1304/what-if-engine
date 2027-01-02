# Belagerungsgeräte der Schotten (Volk 25) im neuen Bildstil: Grassodendach, riesiger Steinhammer statt Rammkopf, Karotücher als Schirme, genagelte Rundschilde, dunkles Kiefernholz mit grauem Eisen; die Bombarde aus Eisenstäben wie Mons Meg
#   Blender -b --factory-startup --python bannermark/blender/stilg_25.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg25
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
LEIN_, TAR, GRANIT, GRANIT2 = 0xf0e6cc, 0x26323c, 0xa39c92, 0xb7b0a5; SODE = Deck('gras', [0x748448, 0x66763c, 0x868f54], br=.34, la=.38, hell=(.88, 1.1), dick=.08)
def andreas_(k, r): [balken(k, LEIN_, (-x * r * .75, -r * .75, 0), (x * r * .75, r * .75, 0), r * .32, r * .14) for x in (1, -1)]
A = Art(holz=0x6e4c30, holz2=0x5a3c26, holz3=0x46301f, hell=0xa67c4c, eisen=0x7c8698, zier=M_GOLD, rad='speichen', speichen=8, balken='rund', schild='rund', rand=0x6b4426, zeichen=andreas_, fahne='schwalbe')
def karotuch(k, P0, P1, P2, P3, n=5, m=3):
    """Karotuch zwischen vier Ecken (oben links, oben rechts, unten rechts, unten links), mit hellen Fäden"""
    V = lambda a, b, t: tuple(a[i] + (b[i] - a[i]) * t for i in range(3)); Q = lambda u, v: V(V(P0, P1, u), V(P3, P2, u), v)
    for i in range(n):
        for j in range(m): c = T if (i + j) % 2 == 0 else TAR if i % 2 else tint(T, .62); faces(k, [Q(i / n, j / m), Q((i + 1) / n, j / m), Q((i + 1) / n, (j + 1) / m), Q(i / n, (j + 1) / m)], [(3, 2, 1, 0), (0, 1, 2, 3)], [rgb(c)] * 2, 't' if c != TAR else 'v')
    nz = (0, .004, .012); [leine(k, LEIN_, tuple(Q(u, 0)[q] + nz[q] for q in range(3)), tuple(Q(u, 1)[q] + nz[q] for q in range(3)), .007) for u in (1 / n, 1 - 1 / n)]; leine(k, LEIN_, tuple(Q(0, .5)[q] + nz[q] for q in range(3)), tuple(Q(1, .5)[q] + nz[q] for q in range(3)), .007)
def karoschirm(k): [balken(k, A.holz2, (e * .37, .22, .33), (e * .37, .8, .29), .05) for e in (1, -1)]; karotuch(k, (-.36, .76, .31), (.36, .76, .31), (.36, .32, .38), (-.36, .32, .38)); balken(k, A.holz3, (-.42, .77, .3), (.42, .77, .3), .05)
def kopf_steinhammer(k, A):
    """Mächtiger Steinblock in Eisenbändern, vorn stumpf zugehauen"""
    ring(k, A.eisen, (0, 0, .0), (0, 0, 1), .13, .1, .08, 10); balken(k, GRANIT, (0, 0, .04), (0, 0, .34), .34, .32, fase=.16, ende=1.1, up=(0, 1, 0)); balken(k, GRANIT2, (0, 0, .34), (0, 0, .39), .24, .22, fase=.2, ende=1.1, up=(0, 1, 0)); [balken(k, A.eisen, (0, 0, z), (0, 0, z + .045), .365, .345, fase=.16, up=(0, 1, 0)) for z in (.09, .24)]
def karo_auf(k, S, s):
    """Karobahn quer über das Grasdach"""
    P = [(S(0, f)[1] + .125, S(0, f)[2]) for f in (.0, .33, .67, 1.)]; x0, x1 = -.17, .17
    for j, ((y0, z0), (y1, z1)) in enumerate(zip(P, P[1:])):
        for i in range(3): a, b = x0 + (x1 - x0) * i / 3, x0 + (x1 - x0) * (i + 1) / 3; c = T if (i + j) % 2 == 0 else TAR; koerper(k, [(x, y + h, z) for h in (0, .012) for y, z in ((y0, z0), (y1, z1)) for x in (a, b)], [(4, 6, 7, 5)], c, 't' if c == T else 'v')
def targen(x, y, z, n=2, b=.34):
    def f(k): [schild(k, A, (e * x, y, z - b / 2 + b * i), (.13, .13), ry=e * PI / 2, muster=[T], zeichen=False, wolb=.05) for e in (1, -1) for i in range(n)]
    return f
GER = dict(
    ram=lambda k: ramme(k, A, kopf_steinhammer, 'giebel', SODE, L=1.1, B=.385, H=.46, y=.52, auf=karo_auf, ort=0x5a3c26, first=0x66763c, ms=.9, giebel=0x6e4c30, zeichen=False, seite='flecht'),
    cat=lambda k: katapult(k, A, 'joch', 'schilde', karoschirm, 'korb', polster=0x8a6a48),
    bal=lambda k: speerschleuder(k, A, 'holz', 'bock', platte_=lambda k: schild(k, A, (0, .0, .1), (.17, .17), muster=[T], zeichen=True, wolb=.05), w=.56),
    treb=lambda k: blide(k, A, 'dreibein', 'fels', 'schilde', extra=lambda k: karotuch(k, (-.26, .74, .52), (.26, .74, .52), (.3, .4, .62), (-.3, .4, .62))),
    can=lambda k: kanone(k, A, 'glatt', M_BRONZE, lc=0x6e4c30, lafette_='wangen', seite='schild'),
    bomb=lambda k: bombarde(k, A, 'stab', 0x6b7486, zier=0x8f99a8, bett='schlitten', seite='schilde', rr=.235),
    how=lambda k: haubitze(k, A, 'kammer', 0x6b7486, zier=M_GOLD, lc=0x6e4c30, lafette_='wangen', seite='schild'),
    gat=lambda k: drehkanone(k, A, 6, 0x7f8896, schild_='rund', lc=0x6e4c30, lafette_='wangen'))
if __name__ == '__main__': los(25, GER)
