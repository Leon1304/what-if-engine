# Belagerungsgeräte der Babylonier (Volk 63) im neuen Bildstil: Schilfgewölbe über der Drachenramme, glasierte Ziegelschirme mit goldenen Löwen, Asphaltfeuer, Stufenzinnen, Ziegelgewichte, Rohre mit Lapisringen
#   Blender -b --factory-startup --python bannermark/blender/stilg_63.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg63
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
from stilb_63 import z_drache
from stilb_35 import loewe_r
from stilextra_altorient import _f, dicht
LA, GE, WS, ZI, ZIEG, LEIN_, SCHI, SCHI2 = 0x233f8f, 0xf0bf4a, 0xf6efe0, 0xe09a70, 0xb8603c, 0xf6efe0, 0xe2bf66, 0xc49a48
def spitze63(k): k.cone(M_GOLD, (0, .1, 0), .05, .16, 6); [k.cone(M_GOLD, (s * .06, .07, 0), .022, .13, 4, (0, 0, -s * .7)) for s in (1, -1)]
A = Art(holz=0x9a6038, holz2=0xb07444, holz3=0x6a4026, eisen=0x6c7688, zier=M_GOLD, balken='rund', rad='speichen', speichen=8, radfarbe=0xa8683c, schild='rund', rand=M_GOLD, zeichen=lambda k, r: dicht(z_drache)(k, r * .8, M_GOLD), fahne='gerade', spitze=spitze63)
def schilfdach(k, y=.98, w=.84, d=1.22, m=8):
    """Gewölbe aus Schilfmatten auf Bogenbündeln wie in den Marschen, mittlere Bahn in Spielerfarbe"""
    P = [(-math.cos(a) * w / 2, y - .2 + math.sin(a) * .42) for a in [-.2 + i / m * (PI + .4) for i in range(m + 1)]]; Z = [d / 2, d / 6, -d / 6, -d / 2]; N = m + 1
    for z in (d / 2 - .06, .06 - d / 2): [balken(k, A.holz3, (s * w * .47, .3, z), (s * w * .47, y - .2, z), .05) for s in (1, -1)]
    for j in range(3): c = T if j == 1 else SCHI; V = [(x * f, .6 + (yy - .6) * f, z) for f in (1, .95) for z in (Z[j], Z[j + 1]) for x, yy in P]; SK.faces(k, V, [(i + 1, N + i + 1, N + i, i) for i in range(m)] + [(2 * N + i, 3 * N + i, 3 * N + i + 1, 2 * N + i + 1) for i in range(m)], [tint(c, .92 + .14 * (i % 2)) for i in range(m)] + [tint(c, .6)] * m, mt(c))
    for z in (d / 2, d / 6, -d / 6, -d / 2): rohr(k, SCHI2, [(x * 1.02, yy + .006, z, .036, .036) for x, yy in P], 6, 1)
    balken(k, SCHI2, (0, y + .25, -d / 2 - .05), (0, y + .25, d / 2 + .05), .06); [k.cone(M_GOLD, (s * .2, y + .2, d / 2 + .02), .035, .22, 5, (0, 0, -s * .5)) for s in (1, -1)]
def stufe_(k, x, y, z, w=.13, t=.06, c=LA): k.box(c, (x, y, z), (w, .07, t), b=0); k.box(c, (x, y + .07, z), (w * .5, .06, t), b=0)
def glasurschirm(k):
    """Schirm aus glasierten Ziegeln: zwei goldene Löwen, Stufenzinnen"""
    k.box(LA, (0, .04, 0), (.68, .32, .06), b=.01); [_f(k, [(-.33, y), (.33, y), (.33, y + .025), (-.33, y + .025)], GE, .036) for y in (.06, .31)]; [loewe_r(k, s * .16, .09, .24, -s, GE if s > 0 else WS, .036) for s in (1, -1)]; [stufe_(k, x, .36, 0) for x in (-.26, 0, .26)]; platte(k, T, [(-.03, .1), (.03, .1), (.03, .29), (-.03, .29)], .01, (0, 0, .04), m='t')
def krone(k, y=1.5):
    """Glasierter Querbalken mit Zinnen über der Achse der Blide"""
    balken(k, LA, (-.38, y, .1), (.38, y, .1), .15, .1); [stufe_(k, x, y + .07, .1, .14, .09) for x in (-.3, 0, .3)]; [_f(k, [(x + math.sin(a) * .04, y + math.cos(a) * .04) for a in [i / 6 * TAU for i in range(6)]], WS if i_ % 2 else GE, .156) for i_, x in enumerate((-.27, -.09, .09, .27))]
def lapisband(r, z, h=.12):
    """Lapisring mit weißen Rosetten zwischen Goldreifen"""
    def mal(k):
        ring(k, LA, (0, 0, z), (0, 0, 1), r * 1.06, h, r * .85, 14); [ring(k, M_GOLD, (0, 0, z + s * h / 2), (0, 0, 1), r * 1.11, .03, r * .85, 14, mt(M_GOLD)) for s in (1, -1)]
        for i in range(8): a = i / 8 * TAU; R = r * 1.085; P = [(math.sin(a + math.cos(b) * .2) * R, math.cos(a + math.cos(b) * .2) * R, z + math.sin(b) * h * .3) for b in [j / 6 * TAU for j in range(6)]]; SK.faces(k, P, [tuple(range(6)), tuple(range(6))[::-1]], [rgb(WS if i % 2 else GE)] * 2)
    return mal
GER = dict(
    ram=lambda k: ramme(k, A, kopf_tier('drache', .17, M_GOLD, LEIN_), None, seite='matte', y=.56, mast=(0, -.5), extra=schilfdach),
    cat=lambda k: katapult(k, A, 'saeulen', 'tafel', glasurschirm, 'schale', polster=ZIEG, geschoss='feuer'),
    bal=lambda k: speerschleuder(k, A, 'doppel', 'karren', bogenfarbe=ZIEG, platte_=lambda k: schild(k, A, (0, .0, .09), (.15, .15))),
    treb=lambda k: blide(k, A, 'bock', 'block', 'flecht', extra=krone, mast=(.3, .3)),
    can=lambda k: kanone(k, A, 'glatt', M_KUPFER, lc=ZIEG, am_rohr=lapisband(.11, .2, .16), maul_='drache'),
    bomb=lambda k: bombarde(k, A, 'stab', 0x8a7f86, seite='schilde', rr=.205, am_rohr=lapisband(.205, .2, .16), bett='schlitten'),
    how=lambda k: haubitze(k, A, 'glocke', M_KUPFER, lc=ZIEG),
    gat=lambda k: drehkanone(k, A, 6, M_KUPFER, schild_='zinnen', lc=ZIEG, trichter='trommel'))
if __name__ == '__main__': los(63, GER)
