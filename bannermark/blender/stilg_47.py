# Neuer Bildstil: Belagerungsgeräte des Schattenordens (Volk 47) aus stilgkit.py: schwarzviolettes Holz, blanker Silberstahl, zerfetzte Kapuzentücher, Mondsicheln, Rabenkopf, violett glühende Linien
#   Blender -b --factory-startup --python bannermark/blender/stilg_47.py [-- bild.png ram …]      danach: node bannermark/tools/pack.mjs sg47
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
from stilextra_besondere import z_sichel
from stilextra_ostasien import flachzeichen
NH, NH2, NH3, SI, SI2, GLU, TU, STA = 0x5b4a5a, 0x443743, 0x2e2733, 0xb9b1cb, 0x8f8aa4, 0x7a30d0, 0x4a4264, 0x6d6a7a
A = Art(holz=NH, holz2=NH2, holz3=NH3, eisen=STA, zier=SI, rad='speichen', speichen=6, radfarbe=NH2, schild='mond', rand=SI, zeichen=flachzeichen(z_sichel), fahne='zungen')
D_NACHT = D_LEDER.neu(c=[TU, 0x3d3557, 0x574d74])
def mond(k, p, r, c=SI, d=.16, rz=0):
    """Mondsichel, Spitzen nach oben"""
    n = 9; W = [PI * .5 + .55 + rz + i / n * (TAU - 1.1) for i in range(n + 1)]; rohr(k, c, [(p[0] + math.cos(a) * r, p[1] + math.sin(a) * r, p[2], r * d * (.15 + .85 * math.sin(i / n * PI)), r * d * (.15 + .85 * math.sin(i / n * PI))) for i, a in enumerate(W)], 6, 1, up=(0, 0, 1))
def kopf_rabe(k, A):
    """Rabenkopf aus dunklem Stahl, silberner Schnabel, violette Augen"""
    ring(k, SI2, (0, 0, -.02), (0, 0, 1), .19, .1, .1, 12); k.ball(0x3a3548, (0, .03, .09), (.17, .17, .16)); rohr(k, SI, [(0, .05, .17, .12, .09), (0, .03, .28, .075, .07), (0, -.04, .38, .03, .035), (0, -.1, .42, .005, .006)], 9, 2); [k.ball(GLU, (e * .115, .09, .18), (.03, .034, .03), m='g') for e in (1, -1)]
    for i in range(5): a = -.9 + i * .45; platte(k, NH3 if i % 2 else 0x4f4570, [(-.035, 0), (.035, 0), (0, .2)], .02, (math.sin(a) * .11, .1 + math.cos(a) * .07, .03), (-.5, 0, -a))
def fetzen(k, w, h, p, n=5, c=T):
    """Zerschlissener Behang"""
    with k.at(p): [platte(k, c if i % 2 == 0 or c != T else c, [(-w / n / 2, 0), (w / n / 2, 0), (w / n / 2, -h * (.6 + .12 * math.sin(i * 2))), (0, -h * (.9 + .1 * math.cos(i * 3))), (-w / n / 2, -h * (.62 + .1 * math.cos(i * 2)))][::-1], .012, (-w / 2 + w * (i + .5) / n, 0, .006 * (i % 2)), (0, 0, 0), m='t' if c == T else 'v') for i in range(n)]
def mondschirm(k):
    """Schutzschirm: großer Halbmond auf Pfosten mit zerschlissenem Tuch"""
    balken(k, NH2, (-.36, .04, 0), (.36, .04, 0), .05); [balken(k, NH2, (e * .33, .02, 0), (e * .33, .36, 0), .05) for e in (1, -1)]; balken(k, SI2, (-.36, .36, 0), (.36, .36, 0), .05); fetzen(k, .64, .34, (0, .34, .035)); mond(k, (0, .44, .03), .15)
def bug(k): mond(k, (0, .1, .06), .13); k.ball(GLU, (0, .1, .06), .035, m='g')
def leuchte(k, p): k.ball(GLU, p, .03, m='g')
def dach_zier(k): mond(k, (0, 1.2, .42), .13); fetzen(k, .62, .22, (0, .68, .655))
GER = dict(
    ram=lambda k: ramme(k, A, kopf_rabe, 'spitz', D_T, seite='tuch', first=SI2, ort=SI, giebel=NH3, stamm=NH, ms=.8, B=.38),
    cat=lambda k: katapult(k, A, 'joch', 'tuch', mondschirm, 'schale', geschoss='kugel', arm=0x6a5668),
    bal=lambda k: speerschleuder(k, A, 'doppel', 'saeule', bogenfarbe=SI, bug=bug),
    treb=lambda k: blide(k, A, 'dreibein', 'fels', 'tuch', 'feuer', arm=0x6a5668, haspel='speichen', extra=lambda k: [mond(k, (e * .2, 1.52, 0), .1) for e in (1, -1)]),
    can=lambda k: kanone(k, A, 'glatt', 0x4f4a62, SI, maul_='wolf', maulfarbe=SI2, lafette_='geschnitzt', lc=NH2, seite='schild'),
    bomb=lambda k: bombarde(k, A, 'kammer', 0x4f4a62, SI, bett='schlitten', lc=NH2, seite='tuch', am_rohr=None),
    how=lambda k: haubitze(k, A, 'vase', 0x4f4a62, SI, lafette_='geschnitzt', lc=NH2, seite='schild'),
    gat=lambda k: drehkanone(k, A, 5, SI2, schild_='fluegel', lc=NH2, trichter='trichter'))
if __name__ == '__main__': los(47, GER)
