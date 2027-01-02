# Neuer Bildstil: Belagerungsgeräte des Terrakotta-Heers (Volk 49) aus stilgkit.py: gebrannter Ton, rotes Holz, Bronze mit Grünspan, Scheibenräder, Tonpferdekopf am Rammbock, Dreibogen-Armbrust, Brennofen-Mörser, Ziegeldach und Wagenschirm
#   Blender -b --factory-startup --python bannermark/blender/stilg_49.py [-- bild.png ram …]      danach: node bannermark/tools/pack.mjs sg49
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
from stilextra_besondere import z_tonkopf
from stilextra_ostasien import flachzeichen
RO, RO2, HO, TN, TN2, TN3, GZ, KNO = 0xa63426, 0x842a20, 0x6b4632, 0xbd7650, 0x9d5c40, 0xd09a72, 0x4d5357, 0xeadfc8
A = Art(holz=RO2, holz2=HO, holz3=0x4b3227, eisen=M_BRONZE, zier=M_BRONZE, rad='speichen', speichen=10, radfarbe=HO, schild='acht', rand=M_BRONZE, zeichen=flachzeichen(z_tonkopf), fahne='schwalbe')
def kopf_ross(k, A):
    """Gewaltiger Pferdekopf aus gebranntem Ton mit Bronzereif"""
    ring(k, M_BRONZE, (0, 0, -.02), (0, 0, 1), .19, .1, .1, 12); rohr(k, TN, [(0, .05, .0, .16, .19), (0, .08, .14, .15, .17), (0, .02, .28, .11, .12), (0, -.07, .4, .085, .085), (0, -.1, .45, .05, .05)], 9, 2); k.beam(0x7f4934, (0, .2, -.06), (0, .3, .14), .06, .12, 0); [k.cone(TN3, (e * .09, .22, .1), .045, .15, 4) for e in (1, -1)]; [k.ball(0x33292a, (e * .135, .1, .2), (.025, .03, .035)) for e in (1, -1)]; [k.ball(0x7f4934, (e * .05, -.05, .44), (.02, .02, .02)) for e in (1, -1)]; rohr(k, T, [(0, .3, .1, .02, .02), (0, .4, .1, .05, .05), (0, .48, .07, .01, .01)], 6, 1, 't')
def tonmann(k, p, s=.62):
    """Kleiner Tonkrieger als Wächter am Gerät"""
    with k.at(p, 0, s): dreh(k, [TN, 0x7f4934, TN2], [(.13, 0), (.1, .28), (.13, .3), (.115, .52)], 7); dreh(k, T, [(.125, .5), (.06, .6)], 7, 't'); k.ball(TN3, (0, .68, 0), (.08, .09, .08)); k.ball(0x33292a, (.02, .78, -.02), (.05, .05, .05))
def ziegelschirm(k):
    """Schutzwand mit kleinem Ziegeldach und zwei Tonwächtern"""
    k.box(RO2, (0, .02, 0), (.7, .05, .07), b=0); k.box(T, (0, .07, 0), (.62, .28, .04), b=0, m='t'); [k.box(RO, (e * .33, 0, 0), (.07, .42, .08), b=0) for e in (1, -1)]; [k.beam(GZ, (-.38, .42 + y, z), (.38, .42 + y, z), .12, .05, 0) for z, y in ((.06, 0), (-.06, 0), (0, .05))]; k.st.append(k.st[-1] @ Matrix.Translation((0, .21, .022))); z_tonkopf(k, .1, KNO); k.st.pop()
def schirm_dach(k, p, r=.4):
    """Wagenschirm aus Bronze und Tuch"""
    x, y, z = p; k.rod(M_BRONZE, (x, y - .8, z), (x, y + .1, z), .02, 6); dreh(k, [T, tint(T, .92)], [(r, y), (r * .5, y + .1), (0, y + .15)], 12, 't', p=(x, 0, z)); dreh(k, tint(T, .65), [(0, y + .11), (r, y - .01)], 12, 't', p=(x, 0, z)); k.ball(M_BRONZE, (x, y + .17, z), .035)
D_Z49 = D_T.neu(c=[0xb86a44, 0xa35a3a, 0xc77e56], m='v')
def bug(k): k.ball(TN, (0, .1, .06), (.09, .11, .09)); k.ball(0x33292a, (0, .2, .04), (.05, .05, .05)); [k.ball(0x33292a, (e * .035, .12, .14), (.014, .012, .012)) for e in (1, -1)]
GER = dict(
    ram=lambda k: ramme(k, A, kopf_ross, 'walm', D_Z49, seite='tafel', first=GZ, ort=GZ, giebel=RO2, stamm=HO, ms=.8, B=.38),
    cat=lambda k: katapult(k, A, 'bock', 'tafel', ziegelschirm, 'schale', geschoss='topf', arm=RO),
    bal=lambda k: speerschleuder(k, A, 'drei', 'karren', bogenfarbe=M_BRONZE, bug=bug),
    treb=lambda k: blide(k, A, 'bock', 'korb', 'tafel', 'topf', arm=RO),
    can=lambda k: kanone(k, A, 'stab', M_BRONZE, TN2, maul_='tiger', maulfarbe=M_BRONZE, lafette_='kasten', lc=RO2, seite='schild'),
    bomb=lambda k: bombarde(k, A, 'vase', TN2, M_BRONZE, bett='stein', lc=HO, seite='tafel'),
    how=lambda k: haubitze(k, A, 'glocke', TN, M_BRONZE, lafette_='kasten', lc=RO2, seite='schild'),
    gat=lambda k: (drehkanone(k, A, 6, M_BRONZE, schild_='wappen', lc=RO2, trichter='kasten'), schirm_dach(k, (0, .87, -.55), .28)))
if __name__ == '__main__': los(49, GER)
