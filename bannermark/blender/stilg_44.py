# Belagerungsgeräte der Vietnamesen (Volk 44) im neuen Bildstil: Gestelle aus dunklem Holz und Bambus, Schilfdach und Elefantenkopf an der Ramme, Bambusdornen am Schirm, Doppelbogen, Bronzerohre mit Drachen- und Krokodilmaul
#   Blender -b --factory-startup --python bannermark/blender/stilg_44.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg44
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
from stilextra_ostasien import z_lotos, flachzeichen, g_bambus
DUNK, BAMB, BAMB2, ROTL, GELB, KREME = 0x6b4430, 0xc4ae62, 0xa39448, 0xa82f22, 0xe2b13c, 0xf2e8d2
A = Art(holz=DUNK, holz2=0x8a5a3a, holz3=0x4a2f24, eisen=0x7a7f88, zier=M_GOLD, rad='scheibe', speichen=8, radfarbe=0x9a6a40, schild='rund', rand=ROTL, zeichen=flachzeichen(z_lotos), fahne='wimpel')
AB = A.neu(holz=BAMB, holz2=BAMB2, hell=BAMB)
D_BL = D_STROH.neu(c=[0xa8935a, 0x97834c, 0xb9a468], br=.3, la=.34)
def dornen(k):
    """Schirm aus Bambusstangen mit schrägen Spitzen, zwei Schilde davor"""
    n = 9
    for i in range(n): x = -.34 + .68 * i / (n - 1); h = .4 + .06 * (i % 2); walze(k, BAMB if i % 2 else BAMB2, (x, -.02, 0), (x, h, .06), .034, n=6); walze(k, 0xe8dca0, (x, h, .06), (x, h + .15, .1), .034, .002, 6)
    [walze(k, ROTL, (-.36, y, .03 + y * .15), (.36, y, .03 + y * .15), .03, n=6) for y in (.1, .3)]; [schild(k, A, (x, .2, .09), (.115, .115), 0, -.15, 'rund') for x in (-.17, .17)]
def kopf_elefant(k, A): kopf_tier('elefant', .19, 0x8f8a86, KREME)(k, A)
GER = dict(
    ram=lambda k: ramme(k, A, kopf_elefant, 'giebel', D_BL, seite='streifen', first=BAMB2, ort=BAMB, giebel=BAMB, stamm=0x8a5a3a, ms=.95, B=.42),
    cat=lambda k: katapult(k, AB, 'gabel', 'schilde', dornen, 'korb', geschoss='topf', arm=BAMB),
    bal=lambda k: speerschleuder(k, A, 'doppel', 'bock', bogenfarbe=BAMB2, platte_=False, bug=lambda k: schild(k, A, (0, .03, .02), (.14, .14), 0, -.1, 'rund')),
    treb=lambda k: blide(k, AB, 'dreibein', 'korb', 'streifen', 'stein', arm=BAMB2),
    can=lambda k: kanone(k, A, 'kammer', M_BRONZE, maul_='drache', maulfarbe=M_BRONZE, lc=ROTL, seite='schild'),
    bomb=lambda k: bombarde(k, A, 'saeule', M_BRONZE, bett='wiege', lc=0x6b4430, seite='schilde', maul_='krokodil', maulfarbe=0x5f8a5a, z1=.42),
    how=lambda k: haubitze(k, A, 'kammer', M_BRONZE, lafette_='schlitten', lc=DUNK),
    gat=lambda k: drehkanone(k, A, 6, M_BRONZE, schild_='rund', lc=DUNK, trichter='trommel'))
if __name__ == '__main__': los(44, GER)
