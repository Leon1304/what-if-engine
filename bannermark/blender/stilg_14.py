# Belagerungsgeräte der Nordmänner (Volk 14) im neuen Bildstil: Drachensteven als Rammkopf, Dach aus bemalten Rundschilden wie an der Bordwand, geschnitzte Balken, Segelstreifen, Rabe; die Pulverwaffen auf Schiffslafetten mit Drachenhals
#   Blender -b --factory-startup --python bannermark/blender/stilg_14.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg14
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
LEIN_ = 0xf0e6cc; TEER = 0x7a4c2c; V4 = [T, LEIN_, T, LEIN_]
RABE = [(-1.0, .2), (-.65, .47), (-.37, .37), (-.28, .2), (-.18, .8), (.2, 1.1), (.22, .78), (.53, .84), (.47, .53), (.69, .44), (.44, .12), (1.0, -.28), (.8, -.47), (.37, -.3), (.0, -.47), (-.3, -.28), (-.56, .12)]
def rabe_(k, r): bild(k, r, RABE, 0x2c2830)
A = Art(holz=0x8a5832, holz2=TEER, holz3=0x5c3822, hell=0xc08a50, eisen=0x8f99a8, zier=M_GOLD, rad='scheibe', balken='schnitz', schild='rund', rand=0x8f99a8, zeichen=rabe_, fahne='schwalbe')
def drachenhals(k, s=1., hoch=.42, c=0xa0683a, zunge=True):
    """Geschnitzter Drachenhals mit Kopf nach +z, Ursprung = Ansatz"""
    with k.at((0, 0, 0), 0, s):
        rohr(k, c, [(0, 0, -.02, .1, .1), (0, hoch * .35, .08, .085, .1), (0, hoch * .8, .08, .075, .09), (0, hoch, .14, .085, .1), (0, hoch * .98, .28, .07, .065), (0, hoch * .94, .4, .045, .035)], 6, 1, up=(0, 0, 1)); rohr(k, tint(c, .8), [(0, hoch * .8, .16, .04, .03), (0, hoch * .76, .34, .03, .02)], 4, 1); [knauf(k, M_GOLD, (e * .075, hoch * 1.1, .2), .032) for e in (1, -1)]
        [balken(k, tint(c, 1.2), (e * .05, hoch * 1.1, .12), (e * .08, hoch * 1.38, -.02), .035) for e in (1, -1)]; [platte(k, M_GOLD, [(0, -.06), (.11, .04), (0, .05)], .025, (0, hoch * q, z), (0, PI / 2, 0)) for q, z in ((1.0, .05), (.72, -.0), (.42, -.02))]; zunge and platte(k, ROT, [(-.018, 0), (.018, 0), (.025, .13), (0, .09), (-.025, .13)], .012, (0, hoch * .84, .3), (1.35, 0, 0))
def kopf_drache(k, A): ring(k, M_GOLD, (0, 0, .0), (0, 0, 1), .125, .1, .08, 10); ring(k, M_GOLD, (0, 0, .1), (0, 0, 1), .115, .04, .08, 10); k.st.append(k.st[-1] @ Matrix.Translation((0, -.03, .04))); drachenhals(k, 1.0, .2); k.st.pop()
def schilddach(k, S, s):
    """Zwei Reihen Rundschilde übereinander, abwechselnd bemalt"""
    for j, f in enumerate((.27, .73)):
        for i in range(3): auflegen(k, S, (i - 1) * .345 + (.07 if j else -.07) * s, f, .03 + .012 * (i % 2)); schild(k, A, (0, 0, 0), (.16, .165), muster=V4 if (i + j) % 2 else [T], zeichen=False, wolb=.05); k.st.pop()
def planken(k, s, x=.5, y0=.24, n=3, L=.5, z=0):
    """Klinkerplanken wie eine Bordwand, Seite s"""
    [balken(k, (0x9a6438, TEER, 0xa87044)[i % 3], (s * (x + .018 * i), y0 + i * .09, z - L), (s * (x + .018 * i), y0 + i * .09, z + L), .03, .105, up=(0, 1, 0)) for i in range(n)]
def segelschirm(k): [balken(k, A.holz2, (e * .37, .22, .34), (e * .37, .78, .3), .05) for e in (1, -1)]; [tuch(k, [(-.36 + .144 * i, .74, .31), (-.36 + .144 * (i + 1), .74, .31), (-.36 + .144 * (i + 1), .3, .4), (-.36 + .144 * i, .3, .4)], T if i % 2 == 0 else LEIN_) for i in range(5)]; balken(k, A.holz3, (-.42, .75, .31), (.42, .75, .31), .05)
def vorn_drache(y, z, s=.8, h=.36):
    def f(k):
        with k.at((0, y, z)): drachenhals(k, s, h)
    return f
GER = dict(
    ram=lambda k: ramme(k, A.neu(balken='kant'), kopf_drache, 'giebel', Deck('tuch', [TEER, 0x8a5832], 'v', .5), L=1.14, B=.43, H=.52, y=.5, auf=schilddach, ort=0x6a4026, first=0x6a4026, ms=1., giebel=TEER, zeichen=False, seite='tuch', extra=lambda k: [(k.st.append(k.st[-1] @ Matrix.Translation((0, 1.0, e * .55)) @ Matrix.Rotation(0 if e > 0 else PI, 4, 'Y')), drachenhals(k, .6, .26, zunge=False), k.st.pop()) for e in (1,)]),
    cat=lambda k: katapult(k, A, 'gabel', 'schilde', lambda k: segelschirm(k), 'loeffel', polster=LEIN_),
    bal=lambda k: speerschleuder(k, A, 'holz', 'karren', mast=None, extra=lambda k: fahne(k, A, (-.07, .4, -.5), .34, .3, .17), platte_=lambda k: schild(k, A, (0, .0, .1), (.16, .16), muster=V4, zeichen=False), bug=lambda k: drachenhals(k, .5, .2), w=.58),
    treb=lambda k: blide(k, A.neu(balken='kant'), 'bock', 'steine', 'schilde', extra=lambda k: [(k.st.append(k.st[-1] @ Matrix.Translation((e * .31, .26, .74))), drachenhals(k, .62, .34, zunge=False), k.st.pop()) for e in (1, -1)]),
    can=lambda k: kanone(k, A, 'vase', M_BRONZE, maul_='drache', lc=TEER, seite=None),
    bomb=lambda k: bombarde(k, A, 'stab', 0x8f99a8, zier=M_GOLD, bett='schlitten', seite='schilde'),
    how=lambda k: haubitze(k, A, 'kammer', M_BRONZE, lc=T, lafette_='geschnitzt', seite='schild'),
    gat=lambda k: drehkanone(k, A, 6, 0x7f8896, schild_='rund', lc=TEER, lafette_='geschnitzt', muster=V4, zeichen=False))
if __name__ == '__main__': los(14, GER)
