# Neuer Bildstil: Belagerungsgeräte der Drachenreiter (Volk 50) aus stilgkit.py: Flughautdach über Knochenrippen, Drachenschädel, Hörner, Krallenfüße, Drachenmäuler
#   Blender -b --factory-startup --python bannermark/blender/stilg_50.py [-- bild.png ram …]      danach: node bannermark/tools/pack.mjs sg50
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
from stilextra_besondere import z_drachenkopf
from stilextra_ostasien import flachzeichen
HO, HO2, HO3, BE, BE2, RO, RO2, GE, EI, BRO, KO = 0x8a5f3a, 0x67442a, 0x40291c, 0xe9dcc0, 0xcdbd9c, 0x9c3826, 0x5c211b, 0xe08a4a, 0x5a5f68, 0xc68c3c, 0x2b2729
A = Art(holz=HO, holz2=HO2, holz3=HO3, eisen=EI, zier=BRO, rad='scheibe', speichen=6, radfarbe=HO2, schild='drachen', rand=BE, zeichen=flachzeichen(z_drachenkopf), fahne='zungen')
def horn(k, P, r, c=BE, n=7): rohr(k, c, [(*p, r * (1 - .92 * i / (len(P) - 1)), r * (1 - .92 * i / (len(P) - 1))) for i, p in enumerate(P)], n, 2)
def schaedel(k, p, s=1., kiefer=True):
    """Drachenschädel, Blick +z"""
    with k.at(p, 0, s):
        rohr(k, BE, [(0, .02, -.14, .1, .09), (0, .04, 0, .15, .13), (0, .02, .14, .12, .09), (0, -.01, .28, .085, .06), (0, -.02, .38, .05, .035)], 11, 2, up=(0, 1, 0)); kiefer and rohr(k, BE2, [(0, -.1, 0, .1, .03), (0, -.15, .18, .07, .025), (0, -.14, .32, .03, .015)], 8, 1, up=(0, 1, 0))
        for e in (1, -1): k.ball(KO, (e * .1, .07, .1), (.045, .045, .06)); k.ball(KO, (e * .035, .01, .345), (.014, .014, .02)); horn(k, [(e * .09, .12, -.03), (e * .2, .24, -.1), (e * .27, .38, -.12), (e * .24, .5, -.05)], .045); [k.cone(0xffffff, (e * x, -.03, z), .017, -.07, 4) for x, z in ((.075, .2), (.062, .28))]
def kopf_schaedel(k, A):
    """Rammkopf: Drachenschädel auf Eisenring, die Hörner nach vorn gezogen"""
    ring(k, EI, (0, 0, -.02), (0, 0, 1), .17, .1, .1, 12); schaedel(k, (0, .0, .12), .95)
def rippen(k, z0, z1, n, b, y0, y1):
    """Knochenrippen quer über dem Dach"""
    for i in range(n): z = z0 + (z1 - z0) * i / (n - 1); [horn(k, [(e * b, y0, z), (e * (b + .0), y0 + (y1 - y0) * .35, z), (e * b * .5, y0 + (y1 - y0) * .85, z), (-e * .06, y1 + .1, z)], .03, BE, 6) for e in (1, -1)]
def dach_zier(k): schaedel(k, (0, 1.06, .5), .5, False)
def hautschirm(k):
    """Schutzschirm: gespreizte Flughaut zwischen Knochenfingern"""
    n = 4; F = [(-.42, .3), (-.24, .5), (0, .58), (.24, .5), (.42, .3)]; balken(k, HO2, (-.34, .05, 0), (.34, .05, 0), .05)
    for i in range(n):
        a, b = F[i], F[i + 1]; m = ((a[0] + b[0]) * .42, (a[1] + b[1]) * .42 + .02); platte(k, tint(T, 1 - .08 * (i % 2)), [(i * .1 - .2, .06), a, m, b, ((i + 1) * .1 - .2, .06)][::-1], .012, (0, 0, .0), (-.05, 0, 0), m='t')
    for i, f in enumerate(F): horn(k, [(i * .1 - .2, .05, .015), (f[0] * .6, f[1] * .62, .02), (f[0] * 1.02, f[1] * 1.03, .0)], .022, BE, 6)
def bug(k): schaedel(k, (0, .06, -.02), .55, False)
def hoernerarm(k): [horn(k, [(e * .2, 1.42, 0), (e * .3, 1.5, 0), (e * .33, 1.6, .02)], .035) for e in (1, -1)]
GER = dict(
    ram=lambda k: ramme(k, A, kopf_schaedel, 'zelt', D_TUCH_T if 'D_TUCH_T' in globals() else D_T, seite='fell', first=BE, ort=BE, giebel=HO3, stamm=HO, ms=.8, B=.38, dach_extra=None) if False else (ramme(k, A, kopf_schaedel, 'spitz', D_T, seite='fell', first=BE2, ort=BE, giebel=HO3, stamm=HO, ms=.8, B=.38), dach_zier(k)),
    cat=lambda k: katapult(k, A, 'joch', 'fell', hautschirm, 'korb', geschoss='feuer', arm=0xa97748),
    bal=lambda k: speerschleuder(k, A, 'rueck', 'karren', bogenfarbe=BE, bug=bug),
    treb=lambda k: blide(k, A, 'turm', 'fels', 'tuch', 'feuer', arm=0xa97748, haspel='speichen', extra=hoernerarm),
    can=lambda k: kanone(k, A, 'glatt', 0x6e4a2c, BRO, maul_='drache', maulfarbe=BRO, lafette_='wangen', lc=HO2, seite='schild'),
    bomb=lambda k: bombarde(k, A, 'vase', 0x4a4d54, BRO, maul_='drache', maulfarbe=RO, bett='schlitten', lc=HO2, seite='tuch', am_rohr=None),
    how=lambda k: haubitze(k, A, 'kammer', 0x6e4a2c, BRO, maul_='krokodil', maulfarbe=RO, lafette_='wangen', lc=HO2, seite='schild'),
    gat=lambda k: drehkanone(k, A, 5, BRO, schild_='fluegel', lc=HO2, trichter='trichter'))
if __name__ == '__main__': los(50, GER)
