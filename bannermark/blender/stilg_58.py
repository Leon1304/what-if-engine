# Belagerungsgeräte der Angelsachsen (Volk 58) im neuen Bildstil: Eber mit vergoldeten Borsten wie auf dem Helm als Rammkopf, goldene Strohdächer mit Webborten, helle Bretterwände mit Kerbschnitt, Rundschilde mit Eisenbuckel als Schildwall
#   Blender -b --factory-startup --python bannermark/blender/stilg_58.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg58
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
LEIN_, KRAPP_ = 0xf0e6cc, 0xa63a30; STROH58 = Deck('stroh', [0xe2b452, 0xd4a546, 0xecc468], br=.34, la=.36, hell=(.96, 1.08), dick=.07); KREUZ4, RING4 = [T, LEIN_, T, LEIN_], [T]
EBER = [(-1., .0), (-.86, .4), (-.4, .6), (.13, .66), (.46, .46), (.66, .5), (.7, .26), (1.06, .0), (1., -.2), (.6, -.2), (.4, -.33), (.4, -.66), (.2, -.66), (.13, -.33), (-.4, -.26), (-.46, -.66), (-.66, -.66), (-.66, -.2)]
def eber_(k, r): bild(k, r * .95, EBER)
A = Art(holz=0xa9743c, holz2=0x8a5a2c, holz3=0x6b4420, hell=0xd0a060, eisen=0x8f99a8, zier=M_GOLD, rad='scheibe', balken='kant', schild='rund', rand=0x8f99a8, zeichen=eber_, fahne='schwalbe')
def kerben(k, a, b, n=5, c=0xe2bc7c, seite=(0, 0, 1)):
    """Kerbschnitt: Reihe kleiner Rauten auf einem Balken von a nach b"""
    for i in range(n):
        t = (i + .5) / n; p = [a[j] + (b[j] - a[j]) * t + seite[j] * .004 for j in range(3)]
        with k.at(p, math.atan2(seite[0], seite[2])): platte(k, c, [(-.028, 0), (0, -.028), (.028, 0), (0, .028)], .008)
def schildwall(y=.5, z=.36, n=3, b=.27, r=(.15, .16), rx=-.2):
    def f(k): [schild(k, A, ((i - (n - 1) / 2) * b, y + .012 * (i % 2), z + .02 * (i % 2)), r, rx=rx, muster=KREUZ4 if i % 2 == 0 else RING4, zeichen=False, wolb=.05) for i in range(n)]
    return f
def borte_auf(k, S, s):
    """Tuchstreifen quer über das Dach, mit hellem Rand"""
    for w, o, c in ((.36, .1, LEIN_), (.26, .114, T)):
        P = [(S(0, f)[1], S(0, f)[2]) for f in (.0, .35, .7, 1.)]
        for (y0, z0), (y1, z1) in zip(P, P[1:]): koerper(k, [(x, y + o + h, z) for h in (0, .01) for y, z in ((y0, z0), (y1, z1)) for x in (-w / 2, w / 2)], [(4, 6, 7, 5), (2, 3, 7, 6), (0, 1, 5, 4)], c, 't' if c == T else 'v')
def giebelkoepfe(k, z, y, s=1.):
    """Gekreuzte Giebelbretter mit Pferdeköpfen"""
    for e in (1, -1): balken(k, A.holz2, (-e * .05 * s, y - .05, z), (e * .15 * s, y + .22 * s, z), .04, .07, up=(0, 0, 1)); balken(k, A.holz2, (e * .14 * s, y + .2 * s, z), (e * .28 * s, y + .15 * s, z), .04, .075, up=(0, 0, 1)); knauf(k, M_GOLD, (e * .17 * s, y + .23 * s, z), .022)
def kopf_eber(k, A):
    ring(k, M_GOLD, (0, 0, .0), (0, 0, 1), .13, .1, .08, 10); tier(k, 'eber', 0x8f99a8, .165, (0, 0, .1), 0xf2e6c8)
    [platte(k, M_GOLD, [(-.02, 0), (.02, 0), (0, .09 + .02 * math.sin(i * 1.6))], .016, (0, .14 - .012 * i, .06 + .05 * i), (.5, 0, 0)) for i in range(4)]
def eberzier(y, z, r=.1):
    """Kleiner goldener Eber als Aufsatz, Blick nach vorn"""
    def f(k):
        with k.at((0, y, z), -PI / 2): eber_(k, r)
    return f
GER = dict(
    ram=lambda k: ramme(k, A, kopf_eber, 'giebel', STROH58, L=1.12, B=.385, H=.58, y=.5, auf=borte_auf, ort=0x8a5a2c, first=0x8a5a2c, ms=1.2, giebel=0xeed9a8, zeichen=False, seite='schilde', extra=lambda k: giebelkoepfe(k, .59, 1.06, 1.)),
    cat=lambda k: katapult(k, A, 'bock', 'bretter', lambda k: schildwall(.5, .3)(k), 'korb', polster=LEIN_, bock_zier=lambda k: eber_(k, .1)),
    bal=lambda k: speerschleuder(k, A, 'holz', 'karren', platte_=lambda k: schild(k, A, (0, .0, .1), (.17, .17), muster=KREUZ4, zeichen=False, wolb=.05), bug=lambda k: tier(k, 'eber', M_GOLD, .07, (0, 0, .02)), w=.56),
    treb=lambda k: blide(k, A, 'turm', 'korb', 'schilde'),
    can=lambda k: kanone(k, A, 'glatt', M_BRONZE, lc=0xb98548, lafette_='wangen', seite='schild', am_rohr=eberzier(.19, .05, .085)),
    bomb=lambda k: bombarde(k, A, 'stab', 0x8a94a4, zier=M_GOLD, bett='balken', seite='schilde', am_rohr=eberzier(.3, .1, .11)),
    how=lambda k: haubitze(k, A, 'glocke', M_BRONZE, lc=0xb98548, lafette_='kasten', seite='schild', am_rohr=eberzier(.25, .0, .09)),
    gat=lambda k: drehkanone(k, A, 6, 0x7f8896, schild_='rund', lc=0xb98548, lafette_='kasten', muster=KREUZ4, zeichen=False))
if __name__ == '__main__': los(58, GER)
