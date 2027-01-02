# Belagerungsgeräte der Schweizer (Volk 27) im neuen Bildstil: Zimmermannsarbeit aus hellem Lärchenholz, flache Schindeldächer mit Steinen beschwert, Stier von Uri mit Nasenring als Rammkopf, Bündel langer Spieße an den Seiten, weißes Kreuz, Kuhglocken, Bronzerohre
#   Blender -b --factory-startup --python bannermark/blender/stilg_27.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg27
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
SCHN27 = Deck('schindel', [0x8d7558, 0x7c654a, 0x9d8567], br=.42, la=.4, hell=(.9, 1.1), dick=.06); ST1, ST2, WEISS_ = 0x9c9a92, 0x85837c, 0xf3ede0
def kreuz27_(k, r): kreuz_(k, r * .95, WEISS_)
A = Art(holz=0xa9713e, holz2=0x8a5a32, holz3=0x5f3c24, hell=0xd2a468, eisen=0x7f8a9a, zier=M_GOLD, rad='speichen', speichen=6, balken='kant', schild='wappen', rand=0x8f99a8, zeichen=kreuz27_, fahne='vexillum')
def kopf_uri(k, A):
    """Stier von Uri: schwarzer Stierkopf mit rotem Maul und goldenem Nasenring"""
    ring(k, A.eisen, (0, 0, .0), (0, 0, 1), .14, .1, .08, 10); tier(k, 'stier', 0x3a3034, .17, (0, 0, .11), WEISS_); ring(k, M_GOLD, (0, -.06, .262), (0, .25, 1), .046, .012, .016, 8)
def dachsteine_(k, S, s):
    """Schwerlatten mit Steinen auf dem Schindeldach"""
    for f in (.34, .74):
        p = S(0, f); y, z = p[1] + .085, p[2]; balken(k, A.holz3, (-.5, y, z), (.5, y, z), .035, .035, fase=0); [kugel(k, (ST1, ST2)[i % 2], (x, y + .05, z), (.07, .05, .06), 5) for i, x in enumerate((-.34, .0, .34) if f < .5 else (-.2, .2))]
def spiesse(x, y, z, n=3, L=1.15):
    """Bündel langer Spieße an der Bordwand"""
    def f(k):
        for e in (1, -1):
            for i in range(n): a = (e * x, y + i * .05, z - L / 2 + i * .05); b = (e * x, y + .03 + i * .05, z + L / 2 + i * .05); balken(k, A.hell, a, b, .024, .024, fase=0); dreh(k, 0xb8c2d0, [(.022, 0), (.0, .13)], 4, p=b, r=(PI / 2, 0, 0))
            [balken(k, A.holz3, (e * (x + .008), y - .03, zz), (e * (x + .008), y + .15, zz), .05, .05, fase=0) for zz in (z - .28, z + .28)]
    return f
def glocke(k, p, r=.06): dreh(k, [M_GOLD, tint(M_GOLD, .85), M_GOLD], [(0, 0), (r * .6, -.01), (r * .75, -r * 1.1), (r, -r * 1.5)], 8, p=p); balken(k, A.holz3, (p[0], p[1] + .05, p[2]), p, .02, .02, fase=0)
def holzwand(k):
    """Bretterschirm wie eine Laubenbrüstung mit weißem Kreuz"""
    [balken(k, A.holz2, (e * .37, .22, .33), (e * .37, .82, .29), .05) for e in (1, -1)]; [balken(k, (A.hell, A.holz)[i % 2], (x, .3, .345), (x, .74 + .05 * (i % 2), .31), .085, .025, fase=0) for i, x in enumerate([-.31 + j * .103 for j in range(7)])]; balken(k, A.holz3, (-.4, .42, .36), (.4, .42, .36), .045, .03, fase=0); schild(k, A, (0, .56, .37), (.15, .18), rx=-.06)
GER = dict(
    ram=lambda k: ramme(k, A, kopf_uri, 'giebel', SCHN27, L=1.12, B=.385, H=.42, y=.54, auf=dachsteine_, ort=0xd2a468, first=0x5f3c24, ms=1.1, giebel=0x9a6236, zeichen=True, seite=None, extra=spiesse(.43, .42, -.02)),
    cat=lambda k: katapult(k, A, 'bock', 'tafel', holzwand, 'kasten' if 0 else 'loeffel', polster=0xc99a62),
    bal=lambda k: speerschleuder(k, A, 'stahl', 'karren', platte_=True, w=.55, extra=spiesse(.24, .3, -.1, 2, .8)),
    treb=lambda k: blide(k, A, 'bock', 'kasten', 'schilde', extra=lambda k: [glocke(k, (e * .3, 1.2, .0), .07) for e in (1, -1)]),
    can=lambda k: kanone(k, A, 'feld', M_BRONZE, lc=0xa9713e, lafette_='wangen', seite='schild'),
    bomb=lambda k: bombarde(k, A, 'stab', 0x6a7484, zier=M_GOLD, bett='balken', seite='tafel', rr=.225),
    how=lambda k: haubitze(k, A, 'feld', 0x6a7484, zier=M_GOLD, lc=0x8a5a32, lafette_='wangen', seite='schild', band=True),
    gat=lambda k: drehkanone(k, A, 8, 0x6e7a88, schild_='rund', lc=0x7f8c88, lafette_='kasten'))
if __name__ == '__main__': los(27, GER)
