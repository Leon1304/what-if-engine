# Belagerungsgeräte der Seldschuken (Volk 64) im neuen Bildstil: achteckiger Spitzhelm über der Ramme, türkise Sternkacheln, Hornbogen-Speerschleuder, Zugblide mit Rossschweif, Doppeladlerschilde, Wolfskopf
#   Blender -b --factory-startup --python bannermark/blender/stilg_64.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg64
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
from stilextra_orient import z_achtstern, z_adler2, flachzeichen
NUSS, AHORN, TK, WEIN, CREME = 0x5d4030, 0xb58a58, 0x2f9fa6, 0x8c3040, 0xece0cc
A = Art(holz=AHORN, holz2=NUSS, holz3=WEIN, eisen=0x7a828e, zier=M_GOLD, rad='sonne', radfarbe=NUSS, schild='rund', rand=TK, muster=[T, T], zeichen=flachzeichen(z_adler2), fahne='schweif')
def kacheln(k):
    """Brustwehr aus türkisen Sternkacheln mit spitzem Steinabschluss"""
    for i, x in enumerate((-.24, 0, .24)):
        m = 't' if i == 1 else 'v'; platte(k, CREME, [(-.115, 0), (.115, 0), (.115, .3), (0, .44), (-.115, .3)], .03, (x, 0, 0)); platte(k, T if i == 1 else TK, [(-.085, .03), (.085, .03), (.085, .285), (0, .385), (-.085, .285)], .02, (x, 0, .018), m=m)
        for a in (0, PI / 4): platte(k, M_GOLD if i == 1 else CREME, [(math.sin(a + b) * .065, math.cos(a + b) * .065) for b in (0, -PI / 2, -PI, -PI * 1.5)], .01, (x, .18, .034 + a * .004))
def schweif(k): [(k.beam(NUSS, (x, 0, 0), (x, .2, 0), .025, .025, 0), knauf(k, M_GOLD, (x, .21, 0), .025), dreh(k, [0x3a2c26, 0x4a3a30], [(.035, .18), (.04, .08), (0, -.02)], 7, p=(x, 0, 0))) for x in (-.14, .14)]
def bug(k): schild(k, A, (0, .02, .02), (.15, .15), 0, -.1)
GER = dict(
    ram=lambda k: ramme(k, A, kopf_tier('wolf', c=M_BRONZE), 'spitz', D_T, first=CREME, seite='fell', giebel=TK, zeichen=True, B=.4, raeder_=dict(art='speichen')),
    cat=lambda k: katapult(k, A, 'onager', 'tuch', kacheln, 'schlinge', geschoss='stein', bock_zier=schweif),
    bal=lambda k: speerschleuder(k, A, 'rueck', 'karren', bogenfarbe=WEIN, platte_=True, bug=bug),
    treb=lambda k: blide(k, A, 'turm', 'korb', 'schilde', haspel='speichen'),
    can=lambda k: kanone(k, A, 'glatt', 0x6f7884, lc=NUSS, maul_='wolf'),
    bomb=lambda k: bombarde(k, A, 'saeule', M_BRONZE, rr=.215, bett='stein'),
    how=lambda k: haubitze(k, A, 'kammer', 0x6f7884, lc=NUSS),
    gat=lambda k: drehkanone(k, A, 6, 0x6f7888, schild_='wappen', lc=NUSS, trichter='kasten'))
if __name__ == '__main__': los(64, GER)
