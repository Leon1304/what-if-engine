# Belagerungsgeräte der Māori (Volk 59) im neuen Bildstil: rot gestrichenes Hartholz mit weißen Spiralen, Palisadenpfähle und Flachsmatten als Schutz, Kanubug an Ramme und Schleuder, Federbüschel
#   Blender -b --factory-startup --python bannermark/blender/stilg_59.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg59
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
ROT_, ROT2, SCHW, WEI, PFAHL, FLACHS, GRUENST = 0xa3322a, 0x7f2620, 0x2b2523, 0xf3ead6, 0x8a6244, 0xe2d2ab, 0x3f9a7c
def koru(k, r, c=WEI, n=10, s=1):
    """Flache Spirale als Zeichen"""
    V = []
    for i in range(n + 1): t = i / n; a = s * (1.4 + t * TAU * 1.3); q = r * .9 * (1 - .78 * t); d = r * .15 * (1 - .4 * t); V += [(math.cos(a) * (q + d), math.sin(a) * (q + d), .008), (math.cos(a) * (q - d), math.sin(a) * (q - d), .008)]
    faces(k, V, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) if s > 0 else (2 * i + 1, 2 * i + 3, 2 * i + 2, 2 * i) for i in range(n)], [rgb(c)] * n)
A = Art(holz=ROT_, holz2=PFAHL, holz3=ROT2, eisen=0x6f7888, zier=WEI, balken='schnitz', rad='scheibe', radfarbe=PFAHL, schild='eck', rand=SCHW, muster=[T], zeichen=koru, fahne='vexillum', seil=0xcdb98a, hell=0xb07a50)
def federn_(k, p, c=T, h=.2, n=3): [k.cone((WEI, c, WEI)[i % 3], (p[0] + (i - (n - 1) / 2) * .035, p[1], p[2]), .018, h * (1.25 if i == n // 2 else 1), 4, rot_=(0, 0, -.28 * (i - (n - 1) / 2)), m='t' if (WEI, c, WEI)[i % 3] == T else 'v') for i in range(n)]
def pfahl_(k, x, y0, h, z=0., r=.035): walze(k, PFAHL, (x, y0, z), (x, y0 + h, z), r, r * .9, 6); dreh(k, [WEI, ROT_, ROT_, SCHW], [(r * 1.15, h - .02), (r * 1.4, h + .02), (r * 1.5, h + .07), (r * .8, h + .12), (0, h + .14)], 7, p=(x, y0, z))
def palisade(k):
    """Schirm aus Palisadenpfählen mit Flachsmatte"""
    [walze(k, tint(PFAHL, .88 + .12 * (i % 3)), (x, -.02, 0), (x, .33 + .04 * (i % 2), 0), .032, .024, 5) for i, x in enumerate((-.21, -.14, -.07, 0, .07, .14, .21))]; [pfahl_(k, x, -.03, .4) for x in (-.29, .29)]; [walze(k, SEIL, (-.3, y, .03), (.3, y, .03), .014, n=4) for y in (.1, .27)]; schild(k, A, (0, .19, .045), (.13, .12))
def kanubug(k, s=1.):
    """Hoher geschnitzter Bug eines Kriegskanus"""
    O = [(-.12, -.05), (.1, -.08), (.24, .04), (.27, .22), (.2, .34), (.1, .34), (.16, .24), (.12, .12), (-.12, .08)]; platte(k, ROT_, [(x * s, y * s) for x, y in O], .06 * s, (0, 0, 0), (0, -PI / 2, 0))
    for e in (1, -1):
        with k.at((e * .034 * s, .1 * s, .14 * s), e * PI / 2): koru(k, .075 * s, s=e)
def kopf_kanu(k, A):
    """Rammkopf: Hartholzkeil in Kanuform mit grünem Stein an der Schneide"""
    ring(k, SEIL, (0, 0, 0), (0, 0, 1), .125, .1, .08, 9); koerper(k, [(x, y, .04) for x in (-.13, .13) for y in (-.15, .15)] + [(0, -.13, .34), (0, .2, .34)], [(0, 1, 3, 2), (2, 3, 5, 4), (1, 0, 4, 5), (3, 1, 5), (0, 2, 4)], ROT_); platte(k, GRUENST, [(.3, -.14), (.41, -.05), (.42, .12), (.33, .24), (.3, .2)], .075, (0, 0, 0), (0, -PI / 2, 0))
    for e in (1, -1):
        with k.at((e * .1, .02, .15), e * 1.18): koru(k, .085, s=e)
def matte_(k, e, x=.34, y=.4): schild(k, A, (e * x, y, .0), (.3, .13), e * PI / 2, -.06, 'eck', [FLACHS], rand=ROT_)
def rohrkoru(k):
    for e in (1, -1):
        with k.at((e * .2, .02, .12), e * PI / 2): koru(k, .1, s=e)
def dachmatten(k, S, s):
    """Zwei gewebte Matten in Spielerfarbe auf jeder Dachseite"""
    for x in (-.28, .28): auflegen(k, S, x, .42, .1); schild(k, A, (0, 0, 0), (.17, .1)); k.st.pop()
GER = dict(
    ram=lambda k: (ramme(k, A, kopf_kanu, 'giebel', D_SCHILF.neu(c=[0xc8b38c, 0xb7a078, 0xd6c49c]), first=ROT2, ort=ROT_, seite=None, giebel=False, zeichen=False, ms=1.5, B=.39, auf=dachmatten), federn_(k, (0, 1.03, .62)), [pfahl_(k, e * .33, .24, .3, .55) for e in (1, -1)]),
    cat=lambda k: (katapult(k, A, 'gabel', 'matte', palisade, 'korb', geschoss='feuer'), [federn_(k, (e * .3, .82, .21)) for e in (1, -1)]),
    bal=lambda k: speerschleuder(k, A, 'holz', 'bock', bogenfarbe=PFAHL, platte_=True, bug=lambda k: kanubug(k, .8)),
    treb=lambda k: blide(k, A, 'dreibein', 'korb', 'schilde', haspel='speichen', extra=lambda k: [federn_(k, (e * .25, 1.44, .1)) for e in (1, -1)]),
    can=lambda k: kanone(k, A, 'feld', M_BRONZE, zier=ROT_, lc=ROT_, lafette_='geschnitzt', seite='schild'),
    bomb=lambda k: bombarde(k, A, 'kammer', 0x6f7884, zier=SCHW, bett='schlitten', seite='matte', extra=lambda k: [pfahl_(k, e * .31, .25, .34, z) for e in (1, -1) for z in (.47, -.47)]),
    how=lambda k: haubitze(k, A, 'glocke', 0x7d8796, zier=ROT_, lc=PFAHL),
    gat=lambda k: drehkanone(k, A, 6, 0x6f7888, M_GOLD, schild_=None, lc=ROT_, trichter='trichter', extra=lambda k: [pfahl_(k, x, .28, .34, .2, .028) for x in (-.3, .3)] + [schild(k, A, (e * .2, .44, .21), (.09, .13)) for e in (1, -1)]))
if __name__ == '__main__': los(59, GER)
