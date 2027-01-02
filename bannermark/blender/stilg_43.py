# Belagerungsgeräte der Berber (Volk 43) im neuen Bildstil: schwarzes Ziegenhaarzelt über der Ramme mit Widderkopf, Lehmzinnen mit Zickzack, Rautenteppiche, Palmholz, Silberbeschlag, Salzblöcke am Gegengewicht
#   Blender -b --factory-startup --python bannermark/blender/stilg_43.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg43
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
from stilb_43 import z_raute
from stilextra_altorient import _f, dicht
RA, RA2, RD, KA, IND, SAF, ZT, ZT2, SI = 0xf2bf9a, 0xe29a76, 0x9e4a32, 0xf6ecd8, 0x3a4a78, 0xe8b04a, 0x3a2c26, 0x6e5444, 0xc8d0da
def spitze43(k): k.cone(M_GOLD, (0, .1, 0), .035, .16, 5); [k.ball(M_GOLD, (s * .06, .03, 0), .024, 0) for s in (1, -1)]
A = Art(holz=0x8a5a38, holz2=0xa8714a, holz3=0x5a3826, eisen=0x6c7688, zier=M_BRONZE, balken='rund', rad='speichen', speichen=6, radfarbe=0xa8714a, schild='oval', rand=0xe0c49a, zeichen=lambda k, r: dicht(z_raute)(k, r * .85, KA), fahne='wimpel', spitze=spitze43)
def zick(k, w, h, y, z, n=5, c=KA, m='v'):
    s = w / n; t = h * .4
    for i in range(n): x = -w / 2 + s * i; _f(k, [(x, y + t), (x + s / 2, y + h), (x + s / 2, y + h - t), (x, y)][::-1], c, z, m); _f(k, [(x + s / 2, y + h), (x + s, y + t), (x + s, y), (x + s / 2, y + h - t)][::-1], c, z, m)
def zeltdach(k, y=.56, w=.96, d=1.28):
    """Ziegenhaarzelt auf vier Stangen: zwei Spitzen, Querstreifen, Fransen in Spielerfarbe"""
    nx, nz = 6, 8; Z = [d / 2 - d * j / nz for j in range(nz + 1)]; top = lambda z: y + .34 + .16 * max(0, 1 - abs(abs(z) - d * .27) / (d * .22)); V = []
    for z in Z: V += [(w / 2 * u, (top(z) - (top(z) - y + .04) * abs(u) ** 1.15 - .05 * math.sin(abs(u) * PI)), z) for u in [i / nx * 2 - 1 for i in range(nx + 1)]]
    N = nx + 1; C = (T, ZT, ZT2, KA, T, ZT, ZT2, T)
    for cc in (T, ZT, ZT2, KA): F = [(j * N + i, (j + 1) * N + i, (j + 1) * N + i + 1, j * N + i + 1)[::-1] for j in range(nz) if C[j] == cc for i in range(nx)]; SK.faces(k, V, F, [tint(cc, 1.06 - .06 * (q % 2)) for q in range(len(F))], mt(cc))
    SK.faces(k, [(a, b - .025, c) for a, b, c in V], [(j * N + i, (j + 1) * N + i, (j + 1) * N + i + 1, j * N + i + 1) for j in range(nz) for i in range(nx)], [tint(ZT, .7)] * (nx * nz))
    for s in (1, -1):
        for j in range(nz): a, b = V[j * N + (nx if s > 0 else 0)], V[(j + 1) * N + (nx if s > 0 else 0)]; m = ((a[0] + b[0]) / 2 + s * .01, a[1] - .1, (a[2] + b[2]) / 2); SK.faces(k, [a, b, m], [(0, 1, 2), (2, 1, 0)], [rgb(SAF if j % 2 else RD)] * 2)
        [balken(k, A.holz3, (s * w * .44, .3, z), (s * w * .46, y + .02, z), .045) for z in (d / 2 - .08, .08 - d / 2)]
    for z in (d * .27, -d * .27): balken(k, A.holz2, (0, .92, z), (0, top(z) + .1, z), .05); k.ball(M_GOLD, (0, top(z) + .12, z), .035, 0)
def horn_(k, x, y, z, s=.1): k.box(RA, (x, y, z), (s, s * .7, .07), b=0); k.box(KA, (x, y + s * .7, z), (s * .5, s * .6, .05), b=0)
def lehmschirm(k):
    """Schirm aus Stampflehm und Brettern: Zickzackband, Eckhörner, Rautenteppich"""
    k.box(RA2, (0, .04, 0), (.68, .3, .07), b=.01); _f(k, [(-.33, .19), (.33, .19), (.33, .32), (-.33, .32)], RD, .038); zick(k, .64, .1, .205, .043, 5); [horn_(k, x, .34, 0) for x in (-.28, 0, .28)]; platte(k, T, [(-.15, .05), (.15, .05), (.15, .2), (-.15, .2)], .01, (0, 0, .045), m='t'); [_f(k, [(x + a * .045, .125 + b * .06) for a, b in ((0, 1), (1, 0), (0, -1), (-1, 0))], KA, .058) for x in (-.08, .08)]
def teppichjoch(k, y=1.5):
    """Querbalken der Blide mit Hörnern und herabhängendem Rautenteppich"""
    balken(k, A.holz2, (-.38, y, .1), (.38, y, .1), .11, .09); [horn_(k, x, y + .04, .1, .12) for x in (-.31, .31)]; k.ball(M_GOLD, (0, y + .08, .1), .045, 0)
    for s in (1, -1): [_f(k, [(x + a * .09, y - .1 + b * .13) for a, b in ((-1, 1), (1, 1), (1, -1), (-1, -1))], c, .165, 't' if c == T else 'v') for x, c in ((s * .2, T),)]; _f(k, [(s * .2 + a * .06, y - .1 + b * .1) for a, b in ((0, 1), (1, 0), (0, -1), (-1, 0))], KA, .17)
def rautenband(r, z, h=.12, c=RD):
    """Ring mit Rauten zwischen Silberreifen"""
    def mal(k):
        ring(k, c, (0, 0, z), (0, 0, 1), r * 1.06, h, r * .85, 14); [ring(k, SI, (0, 0, z + s * h / 2), (0, 0, 1), r * 1.11, .03, r * .85, 14) for s in (1, -1)]
        for i in range(8): a = i / 8 * TAU; R = r * 1.085; P = [(math.sin(a + math.cos(b) * .24) * R, math.cos(a + math.cos(b) * .24) * R, z + math.sin(b) * h * .38) for b in [j / 4 * TAU for j in range(4)]]; SK.faces(k, P, [tuple(range(4)), tuple(range(4))[::-1]], [rgb(KA if i % 2 else SAF)] * 2)
    return mal
GER = dict(
    ram=lambda k: ramme(k, A, kopf_tier('widder', .17, M_BRONZE, 0xf0dcb8), None, seite='matte', y=.56, mast=(0, -.5), extra=zeltdach),
    cat=lambda k: katapult(k, A, 'gabel', 'flecht', lehmschirm, 'korb', polster=RD, geschoss='topf'),
    bal=lambda k: speerschleuder(k, A, 'holz', 'karren', bogenfarbe=IND, platte_=lambda k: schild(k, A, (0, .0, .09), (.13, .17))),
    treb=lambda k: blide(k, A, 'dreibein', 'block', 'flecht', extra=teppichjoch, mast=(.3, .3)),
    can=lambda k: kanone(k, A, 'feld', M_BRONZE, lc=0x8a5a38, am_rohr=rautenband(.11, .2, .15), zier=SI),
    bomb=lambda k: bombarde(k, A, 'stab', 0x788294, seite='matte', rr=.205, am_rohr=rautenband(.205, .2, .16, IND), bett='schlitten'),
    how=lambda k: haubitze(k, A, 'vase', M_KUPFER, lc=IND),
    gat=lambda k: drehkanone(k, A, 6, M_BRONZE, schild_='zulu', lc=0x8a5a38, trichter='trommel'))
if __name__ == '__main__': los(43, GER)
