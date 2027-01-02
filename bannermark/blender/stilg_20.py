# Belagerungsgeräte der Wehrmacht (Volk 20) im neuen Bildstil: feldgraue Stahlgestelle mit Nieten, Gummireifen auf Stahlfelgen, geknickte Schutzschilde mit Sehschlitz, Wellblech, Betongewicht, Mündungsbremse; keinerlei Abzeichen, Spielerfarbe als glatte Fläche auf Schild, Blechtafeln und Fahne
#   Blender -b --factory-startup --python bannermark/blender/stilg_20.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg20
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stilgkit; from stilgkit import *
F1, F2, F3, F4, GUM, ROHR, NIET, BETON, SACK, SACK2, MUN = 0x5d686f, 0x4d575e, 0x3c454c, 0x75828a, 0x2a2a2c, 0x454f57, 0x98a4ae, 0x8d8b84, 0xa8946a, 0x96835c, 0x5b6142
def gummirad(k, A, i, p, r=None, w=.06, art=None, n=None):
    """Luftreifen auf gelochter Stahlfelge, gleiche Achse und Größe wie rad()"""
    r = r or p[1]; w = max(w, .07) * 1.15
    with k.part(f'wheel{i}', p), k.at((0, 0, 0), 0, 1, 0, -PI / 2):
        dreh(k, [GUM, tint(GUM, 1.3), GUM, GUM, tint(GUM, 1.3), GUM], [(r * .62, -w / 2), (r * .88, -w * .52), (r, -w * .3), (r, w * .3), (r * .88, w * .52), (r * .62, w / 2)], 13)
        dreh(k, [F4, F1, F1, F1, F4], [(0, -w * .3), (r * .5, -w * .3), (r * .64, -w * .52), (r * .64, w * .52), (r * .5, w * .3), (0, w * .3)], 10)
        for y in (1, -1): [kugel(k, F3, (math.sin(a) * r * .4, y * w * .31, math.cos(a) * r * .4), (r * .07, .006, r * .07), 5) for a in [j / 5 * TAU for j in range(5)] if y * (1 if i % 2 == 0 else -1) > 0]; dreh(k, [NIET, NIET], [(r * .2, 0), (r * .16, w * .3), (0, w * .34)] if y > 0 else [(0, -w * .34), (r * .16, -w * .3), (r * .2, 0)], 7, p=(0, y * w * .28, 0))
stilgkit.rad = gummirad
A = Art(holz=F1, holz2=F2, holz3=F3, hell=F4, eisen=0x4a545e, zier=NIET, seil=0x8b8f96, rad='guss', schild='eck', rand=F2, zeichen=lambda k, r: None, fahne='gerade')
def panzerschild(w=.66, h=.44, kerbe=0., stuetz=True):
    """Dreiteiliger Stahlschild mit abgewinkelten Flügeln, Sehschlitz, Nieten und breitem Streifen in Spielerfarbe; kerbe = Breite der Rohröffnung"""
    def f(k):
        b = w * .29; m = .012
        if kerbe: [platte(k, F1, [(e * kerbe, 0), (e * b, 0), (e * b, h), (e * kerbe, h)][::e], .028, (0, 0, 0)) for e in (1, -1)]; platte(k, F1, [(-kerbe, h * .8), (kerbe, h * .8), (kerbe, h), (-kerbe, h)], .028)
        else: platte(k, F1, [(-b, 0), (b, 0), (b, h), (-b, h)], .028); platte(k, T, [(-b * .9, h * .34), (b * .9, h * .34), (b * .9, h * .62), (-b * .9, h * .62)], .01, (0, 0, .022), fase=0, m='t')
        balken(k, DUNKEL, (-b * .55, h * .86, .017), (b * .55, h * .86, .017), .035, .012, fase=0)
        for e in (1, -1):
            with k.at((e * b, 0, 0), e * .5): O = [(0, 0), (e * w * .24, h * .06), (e * w * .24, h * .8), (0, h)][::e]; platte(k, F2, O, .028); platte(k, T, [(e * .02, h * .34), (e * w * .225, h * .34), (e * w * .225, h * .62), (e * .02, h * .62)][::e], .01, (0, 0, .022), fase=0, m='t'); [kugel(k, NIET, (e * x, y * h, .018), .011, 5) for x, y in ((w * .05, .14), (w * .19, .16), (w * .05, .86), (w * .19, .72))]
        stuetz and [balken(k, F3, (e * b * .8, h * .7, -.02), (e * b * .8, -.02, -.16), .03) for e in (1, -1)]
    return f
def tafel_(k, p, w, h, ry=0, rx=0):
    with k.at(p, ry, 1, rx): platte(k, F2, [(-w / 2, 0), (w / 2, 0), (w / 2, h), (-w / 2, h)], .025); platte(k, T, [(-w * .44, h * .12), (w * .44, h * .12), (w * .44, h * .88), (-w * .44, h * .88)], .012, (0, 0, .02), fase=0, m='t')
def kiste(k, p, ry=0):
    """Munitionskiste aus Blech mit Griffen"""
    with k.at(p, ry): balken(k, MUN, (0, 0, -.1), (0, 0, .1), .13, .1, fase=.1, up=(0, 1, 0)); balken(k, T, (0, .0, -.03), (0, .0, .03), .135, .105, fase=0, up=(0, 1, 0), m='t')
def granate_(k, p, r=.03, l=.16): dreh(k, [0xc79a4a, 0xc79a4a, F3, F2], [(r, 0), (r, l * .55), (r * .95, l * .6), (0, l)], 7, p=p)
def stossdorn(k, A):
    """Rammkopf: stählerner Kegel mit drei Schneiden und Flansch"""
    ring(k, F3, (0, 0, .0), (0, 0, 1), .15, .06, .08, 12); dreh(k, [F2, F1, F4, NIET], [(.13, .02), (.14, .1), (.1, .2), (0, .32)], 10, r=(PI / 2, 0, 0)); [kugel(k, NIET, (math.sin(a) * .125, math.cos(a) * .125, .035), .016, 5) for a in [i / 6 * TAU for i in range(6)]]
def muendung(r, z, rx=0.):
    """Zweikammer-Mündungsbremse und Rohrwiege"""
    def f(k):
        with k.at((0, 0, 0), 0, 1, rx): [ring(k, F3, (0, 0, z - d), (0, 0, 1), r, .05, r * .7, 10) for d in (.03, .11)]; walze(k, F2, (0, -.085, -.16), (0, -.085, .3), .04, n=8); ring(k, T, (0, 0, .36), (0, 0, 1), r * 1.0, .05, r * .6, 10, m='t')
    return f
def spaten_(k):
    """Spornbleche am Lafettenende und Zurrgriffe"""
    for e in (1, -1): platte(k, F3, [(-.05, -.02), (.05, -.02), (.06, .12), (-.06, .12)], .025, (e * .1, .05, -.64), (.35, 0, 0))
GLATT = dict(zier=F3)
GER = dict(
    ram=lambda k: ramme(k, A, stossdorn, 'tonne', D_BLEI.neu(c=[0x5d686f, 0x556068, 0x66727a]), H=.42, B=.42, ms=.9, seite='tafel', ort=False, first=F2, giebel=F2, zeichen=lambda k: (balken(k, DUNKEL, (-.1, 0, 0), (.1, 0, 0), .03, .012, fase=0), balken(k, T, (-.17, -.09, .0), (.17, -.09, .0), .05, .014, fase=0, m='t'))),
    cat=lambda k: katapult(k, A, 'bock', 'tafel', panzerschild(.66, .42), 'schale', geschoss='kugel', extra=lambda k: [kiste(k, (.0, .34, -.3))]),
    bal=lambda k: speerschleuder(k, A, 'stahl', 'karren', None, platte_=lambda k: (k.at((0, -.16, 0)).__enter__(), panzerschild(.56, .36, .06, False)(k), k.st.pop()), bogenfarbe=F4, extra=spaten_),
    treb=lambda k: blide(k, A, 'turm', 'kasten', 'tafel', geschoss='stein', haspel='rad'),
    can=lambda k: kanone(k, A, 'glatt', ROHR, lc=F1, lafette_='wangen', seite=None, rr=.085, am_rohr=muendung(.085, .64, -.06), extra=lambda k: (k.at((0, .3, .26), 0, 1, -.16).__enter__(), panzerschild(.62, .46, .09, False)(k), k.st.pop(), spaten_(k)), **GLATT),
    bomb=lambda k: bombarde(k, A, 'glatt', ROHR, bett='schlitten', seite='tafel', lc=F1, extra=lambda k: (kiste(k, (.0, .36, -.56), PI / 2), [granate_(k, (x, .36, .42), .035, .2) for x in (-.27, .27)]), **GLATT),
    how=lambda k: haubitze(k, A, 'glatt', ROHR, lc=F1, seite=None, extra=lambda k: (k.at((0, .3, .24), 0, 1, -.2).__enter__(), panzerschild(.6, .4, .15, False)(k), k.st.pop(), spaten_(k)), **GLATT),
    gat=lambda k: drehkanone(k, A, 4, ROHR, schild_=None, lc=F1, trichter='kasten', extra=lambda k: (k.at((0, .32, .12), 0, 1, -.06).__enter__(), panzerschild(.58, .44, .11, False)(k), k.st.pop(), kiste(k, (.0, .42, -.5))), **GLATT))
if __name__ == '__main__': los(20, GER)
