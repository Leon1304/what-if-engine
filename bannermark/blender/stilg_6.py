# Belagerungsgeräte von Jadehöh (Volk 6) im neuen Bildstil: dunkles Kantholz mit Jadekappen, geschweifte grüne Dächer, Jaguarkopf aus Jade, Steinblock als Gewicht, Scheibenräder wie Jaderinge, dreifacher Bogen
#   Blender -b --factory-startup --python bannermark/blender/stilg_6.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg6
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
JA, JA2, JA3, OBS, CREM = 0x3fae92, 0x2a8a74, 0x86d8be, 0x34343e, 0xf2ecdc
def stufen(k, r, c=JA3): [balken(k, c, (-r * w, r * y, 0), (r * w, r * y, 0), r * .34, r * .14) for w, y in ((.9, 0), (.58, .36), (.27, .72), (.58, -.36), (.27, -.72))]
def jadering(k, r=.1, c=JA, t=.03):
    n = 12; rohr(k, c, [(math.sin(i / n * TAU) * r * .7, r + math.cos(i / n * TAU) * r * .7, 0, r * .3, t) for i in range(n + 1)], 6, 1, up=(0, 0, 1), ends=(False, False))
A = Art(holz=0x5a4a44, holz2=0x6e5c52, holz3=OBS, hell=CREM, eisen=JA2, zier=JA, balken='kant', rad='scheibe', radfarbe=JA2, schild='eck', rand=JA, zeichen=stufen, fahne='schwalbe', spitze=lambda k: jadering(k, .07))
DJ = Deck('schindel', [0x3fa088, 0x348c78, 0x58b49a], br=.3, la=.26, hell=(.88, 1.1), unter=0x1f5a50)
GER = dict(
    ram=lambda k: ramme(k, A.neu(spitze=None), kopf_tier('tiger', .18, JA, OBS), 'asia', DJ, L=1.2, B=.46, H=.5, seite='tafel', zeichen=False, ms=.8),
    cat=lambda k: katapult(k, A, 'saeulen', 'tafel', 'schilde', 'schale', polster=JA2, bock_zier=lambda k: jadering(k, .12, JA, .035)),
    bal=lambda k: speerschleuder(k, A, 'drei', 'saeule', bogenfarbe=JA2, bug=lambda k: jadering(k, .08)),
    treb=lambda k: blide(k, A, 'turm', 'block', 'tafel'),
    can=lambda k: kanone(k, A, 'kammer', M_BRONZE, maul_='tiger', maulfarbe=JA, lc=OBS),
    bomb=lambda k: bombarde(k, A, 'vase', M_BRONZE, maul_='tiger', maulfarbe=JA),
    how=lambda k: haubitze(k, A, 'saeule', M_BRONZE, lc=OBS),
    gat=lambda k: drehkanone(k, A, 6, 0x7f8a98, schild_='eck', lc=OBS))
if __name__ == '__main__': los(6, GER)
