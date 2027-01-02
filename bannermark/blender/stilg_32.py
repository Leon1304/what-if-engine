# Belagerungsgeräte der Russen (Volk 32) im neuen Bildstil: Blockhausdach mit weißen Schnitzborten, Zwiebelhüte auf den Pfosten, Bärenkopf, Schlittenkufen, Zarenkanone mit Ranken und Löwenmaul, Schwalbenschwanz-Schilde
#   Blender -b --factory-startup --python bannermark/blender/stilg_32.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg32
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
HO, HO2, HO3, KIRSCH, WEISSB, GRD = 0x8c5a32, 0xa06a3c, 0x6e4626, 0xb0372f, 0xf2ece0, 0x3f8a5c
D_SCHI = D_HOLZ.neu(c=[0x8f745c, 0x7d6450, 0xa08468])
def sonne32(k, r): sternchen(k, (0, 0, .004), r, M_GOLD, 8, r * .12); dreh(k, [KIRSCH], [(r * .34, 0), (r * .26, r * .2), (0, r * .26)], 9, r=(PI / 2, 0, 0))
def zwieb(k, p=(0, 0, 0), r=.06, c=T):
    """Zwiebelhaube in Spielerfarbe mit goldener Spitze"""
    with k.at(p): dreh(k, [WEISSB, M_GOLD], [(r * .7, 0), (r * .7, r * .5), (r * .85, r * .55), (r * .7, r * .6)], 9); dreh(k, c, [(r * .75, r * .6), (r * 1.1, r * .95), (r * 1.05, r * 1.4), (r * .55, r * 1.95), (r * .16, r * 2.4), (0, r * 2.9)], 9, mt(c)); knauf(k, M_GOLD, (0, r * 3.0, 0), r * .24)
def zinnschirm(h=.44, w=.7):
    """Rote Wand mit Schwalbenschwanzzinnen und weißem Gesims"""
    def f(k):
        platte(k, KIRSCH, [(-w / 2, 0), (w / 2, 0), (w / 2, h - .12), (-w / 2, h - .12)], .05, (0, 0, 0)); balken(k, WEISSB, (-w / 2, h - .1, .0), (w / 2, h - .1, 0), .04, .08); n = 4; b = w / n
        for i in range(n): x = -w / 2 + b * (i + .5); platte(k, KIRSCH, [(-b * .34, 0), (b * .34, 0), (b * .34, .13), (0, .07), (-b * .34, .13)], .05, (x, h - .085, 0))
        with k.at((0, h * .36, .03)): platte(k, T, [(-.15, -.12), (.15, -.12), (.15, .12), (-.15, .12)], .01, m='t'); k.at; sonne_(k, .1)
    return f
def ranken(z0, z1, r, n=3):
    """Goldene Zierbänder der Zarenkanone"""
    def f(k):
        for i in range(n + 1): ring(k, M_GOLD, (0, 0, z0 + (z1 - z0) * i / n), (0, 0, 1), r, .03, r * .7)
    return f
A = Art(holz=HO, holz2=HO2, holz3=HO3, hell=0xc39258, eisen=0x7d8794, zier=M_GOLD, balken='rund', rad='speichen', speichen=8, radfarbe=KIRSCH, schild='drachen', zeichen=sonne32, fahne='schwalbe', spitze=lambda k: zwieb(k, (0, -.02, 0), .032, KIRSCH))
K_ = A.neu(balken='kant')
GER = dict(
    ram=lambda k: ramme(k, K_, kopf_tier('baer', .165, 0x6b4630), 'giebel', D_SCHI, L=1.12, B=.42, H=.52, seite='tafel', giebel=HO2, ort=WEISSB, ms=1.3, extra=lambda k: [zwieb(k, (0, 1.06, z), .075) for z in ()]),
    cat=lambda k: katapult(k, K_, 'bock', 'tafel', zinnschirm(), 'schale', polster=KIRSCH, geschoss='kugel', bock_zier=lambda k: [zwieb(k, (e * .2, .03, 0), .055) for e in (1, -1)]),
    bal=lambda k: speerschleuder(k, K_, 'stahl', 'karren', bug=lambda k: zwieb(k, (0, .03, 0), .05)),
    treb=lambda k: blide(k, K_, 'turm', 'kasten', 'streifen', 'stein', deck=D_SCHI),
    can=lambda k: kanone(k, A, 'feld', M_BRONZE, lc=GRD),
    bomb=lambda k: bombarde(k, A, 'feld' if 0 else 'saeule', M_BRONZE, seite='tafel', bett='balken', maul_='loewe', maulfarbe=M_GOLD) if 0 else bombarde(k, A, 'saeule', M_BRONZE, seite='tafel', bett='balken'),
    how=lambda k: haubitze(k, A, 'kammer', M_BRONZE, lc=GRD),
    gat=lambda k: drehkanone(k, A, 6, 0x7f8a98, schild_='zinnen', lc=GRD, trichter='trichter'))
if __name__ == '__main__': los(32, GER)
