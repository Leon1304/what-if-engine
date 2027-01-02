# Belagerungsgeräte der Spanier (Volk 30) im neuen Bildstil: rotes Mönch-Nonne-Dach und Stierkopf, Aspenkreuze an den Streben, Burgunderkreuz auf den Schilden, Eisenstabbombarde auf dem Schlitten
#   Blender -b --factory-startup --python bannermark/blender/stilg_30.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg30
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
from stilextra_seefahrer import balkenf, u_barock
ROT, GELB, PUTZ_ = 0xb8342a, 0xe3a93a, 0xf1e8d6
def burg_(k, r, c=ROT):
    """Burgunderkreuz: zwei rote Aststummelbalken"""
    for e in (1, -1): platte(k, c, [(x * e * r, y * r) for x, y in balkenf((-.95, -.95), (.95, .95), .32)][::e], .012, (0, 0, .004 + .002 * e)); [platte(k, c, [(x * e * r, y * r) for x, y in balkenf((a * .5, a * .5), (a * .5 + .3, a * .5 - .3), .2)][::e], .01, (0, 0, .004 + .002 * e)) for a in (1, -1)]
def spitze30(k): knauf(k, M_GOLD, (0, .02, 0), .034); [balken(k, M_GOLD, (-a * .05, .07, 0), (a * .05, .15, 0), .018) for a in (1, -1)]
A = Art(holz=0x5e3520, holz2=0x86512c, holz3=0x40261a, eisen=EISEN, zier=M_GOLD, rad='speichen', speichen=10, radfarbe=0x8c3a24, schild='oval', muster=[GELB], rand=ROT, zeichen=burg_, fahne='schwalbe', spitze=spitze30)
AT = A.neu(muster=None, rand=M_GOLD, zeichen=lambda k, r: burg_(k, r, GELB))
def aspen(k, x, y0, y1, z0, z1, c=None):
    """Aspenkreuz als Strebe an beiden Seiten"""
    for s in (1, -1): [balken(k, c or A.holz2, (s * x, a, z0), (s * x, b, z1), .05, .04) for a, b in ((y0, y1), (y1, y0))]; [knauf(k, M_GOLD, (s * (x + .03), (y0 + y1) / 2, (z0 + z1) / 2), .03)]
def zinnenschirm(k):
    """Weiße Schanzwand mit Ziegelkrone und Spielerfarbe"""
    balken(k, PUTZ_, (-.31, .17, 0), (.31, .17, 0), .34, .05, up=(0, 0, 1)); [balken(k, 0xb04a30, ((i - 2) * .125, .36, -.045), ((i - 2) * .125, .33, .06), .11, .05) for i in range(5)]; balken(k, ROT, (-.31, .03, .004), (.31, .03, .004), .06, .055); schild(k, AT, (0, .19, .035), (.12, .14))
GER = dict(
    ram=lambda k: ramme(k, AT, kopf_tier('stier', .19, 0x3a3034, 0xf0e2c0), 'giebel', D_MOENCH, L=1.2, B=.44, H=.5, y=.46, seite='tuch', ms=1.35, first=0xb95a34, giebel=PUTZ_, mast=(0, -.3), extra=lambda k: aspen(k, .31, .27, .5, -.42, .42)),
    cat=lambda k: katapult(k, AT, 'bock', 'streifen', zinnenschirm, 'loeffel', bock_zier=lambda k: [burg_(k, .11, M_GOLD)]),
    bal=lambda k: speerschleuder(k, AT, 'stahl', 'karren', bogenfarbe=STAHLB, bug=lambda k: tier(k, 'stier', 0x8c3a24, .1, (0, 0, 0), 0xf0e2c0)),
    treb=lambda k: blide(k, AT, 'turm', 'kasten', 'schilde', deck=D_MOENCH),
    can=lambda k: kanone(k, AT, 'feld', M_BRONZE, lc=0x8c3a24, seite='schild'),
    bomb=lambda k: bombarde(k, AT, 'stab', EISEN, ROT, bett='schlitten', seite='schilde', lc=0x7a4a2c),
    how=lambda k: haubitze(k, AT, 'glocke', M_BRONZE, lafette_='schlitten', lc=0x8c3a24),
    gat=lambda k: drehkanone(k, A.neu(muster=None, rand=M_GOLD, zeichen=lambda k, r: burg_(k, r, GELB)), 8, M_BRONZE, schild_='wappen', lc=0x8c3a24))
if __name__ == '__main__': los(30, GER)
