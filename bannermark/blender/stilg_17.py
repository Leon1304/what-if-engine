# Belagerungsgeräte der Mexica (Volk 17) im neuen Bildstil: Jaguarkopf-Ramme unter Palmdach, Federschilde, Stufenmäander, Obsidianklingen, Steinräder, Schlangenmaul und Federkränze an den Rohren
#   Blender -b --factory-startup --python bannermark/blender/stilg_17.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg17
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
from stilextra_seefahrer import kreis
H1, H2, H3, GRAN, GRAN2, KUPF, ROTI, GELBI, WOLL, SCHW, SEILG, TUERK, QUETZ, JAG = 0x8a6440, 0xa88555, 0x64422e, 0xa39b94, 0x8a827c, 0xb5793a, 0xc23a2c, 0xe3b13a, 0xf3ead8, 0x2c2a34, 0xcdb37a, 0x3f9fc0, 0x4f9a50, 0xdba544
PALME = Deck('stroh', [0xd2c48e, 0xc8b87e, 0xdccf9e], br=.24, hell=(.95, 1.1), dick=.05)
def stufenz(k, r, c=M_GOLD):
    """Stufenmäander, hell und gold"""
    for e, f in ((1, WOLL), (-1, c)): faces(k, [(x * e * r, y * e * r, .016) for x, y in ((-.9, -.55), (.05, -.55), (.05, -.28), (-.25, -.28), (-.25, 0), (-.5, 0), (-.5, .28), (-.72, .28), (-.72, .6), (-.9, .6))], [tuple(range(10))], [rgb(f)])
def federn_(k):
    """Federstandarte auf der Mastspitze"""
    kugel(k, M_GOLD, (0, .03, 0), (.035, .035, .035), 7); [k.beam(c, (e * .02, .03, 0), (e * .17, .2 - abs(e) * .07, 0), .05, .016, 0, m='t' if c == T else 'v') for e, c in ((-1, QUETZ), (-.5, ROTI), (0, T), (.5, ROTI), (1, QUETZ))]
A = Art(holz=H1, holz2=H2, holz3=H3, eisen=KUPF, zier=M_GOLD, seil=SEILG, rad='scheibe', radfarbe=H3, schild='rund', rand=GELBI, zeichen=stufenz, fahne='schwalbe', spitze=federn_, balken='rund')
B = Art(holz=H1, holz2=H2, holz3=H3, eisen=KUPF, zier=M_GOLD, seil=SEILG, rad='stein', radfarbe=GRAN, schild='rund', rand=GELBI, zeichen=stufenz, fahne='schwalbe', spitze=federn_, balken='rund')
def federreihe(k, n, w, y, z=.03, l=.13, C=(QUETZ, WOLL, ROTI)): [faces(k, [(x - .03, y, z), (x - .034, y - l * .7, z + .006), (x, y - l, z + .008), (x + .034, y - l * .7, z + .006), (x + .03, y, z)], [(0, 1, 2, 3, 4)], [rgb(C[i % len(C)])]) for i, x in enumerate([-w / 2 + w * (j + .5) / n for j in range(n)])]
def firsttuch(k, S=None, s=None):
    """Federborte über dem First: Tuch in Spielerfarbe, daran hängende Federn"""
    auflegen(k, S, 0, .13, .05); k.box(T, (0, -.04, 0), (1.12, .13, .02), b=0, m='t'); k.box(M_GOLD, (0, -.05, .004), (1.12, .025, .024), b=0); federreihe(k, 13, 1.1, -.04, .018, .11); k.st.pop()
def jaguarkopf(k, *a, **kw):
    """Widderkopf als Jaguar: aufgerissenes Maul mit Obsidianzähnen"""
    k.box(JAG, (0, -.15, .02), (.3, .28, .26), b=.05); k.box(JAG, (0, -.02, .2), (.24, .13, .2), b=.035); k.box(ROTI, (0, -.07, .2), (.19, .06, .16), b=0); k.box(JAG, (0, -.15, .17), (.2, .07, .2), b=.02); k.box(SCHW, (0, .06, .305), (.1, .05, .03), b=.01)
    for e in (1, -1): kugel(k, WOLL, (e * .1, .1, .15), (.038, .038, .03), 7); kugel(k, SCHW, (e * .105, .1, .175), (.02, .026, .016), 6); k.box(JAG, (e * .12, .11, .0), (.08, .1, .05), b=.015); k.box(ROTI, (e * .12, .125, .027), (.04, .055, .01), b=0); [k.cone(WOLL, (e * .08, -.02, .28), .02, .08, 4, (PI, 0, 0)), k.cone(WOLL, (e * .075, -.085, .25), .018, .06, 4)]; [k.box(SCHW, (e * .152, y, z), (.012, .05, .05), b=0) for y, z in ((.04, .06), (-.06, .0))]
    [k.box(SCHW, (x, .125, z), (.045, .014, .045), b=0) for x, z in ((0, .0), (.05, .07), (-.05, .07))]; [k.beam(c, (e * .1, .05, -.1), (e * .3, .2 - abs(e - .0) * .02, -.14), .05, .016, 0, m='t' if c == T else 'v') for e, c in ((1, T), (-1, T), (.5, QUETZ), (-.5, QUETZ))]
def webschirm(k):
    """Schutzschirm: großer Federschild mit Stufenmäander zwischen zwei Stangen"""
    [walze(k, H3, (e * .42, 0, .02), (e * .4, .68, .02), .028, n=6) for e in (1, -1)]; walze(k, H3, (-.46, .6, .02), (.46, .6, .02), .024, n=6); walze(k, H3, (-.46, .08, .02), (.46, .08, .02), .024, n=6)
    with k.at((0, .36, .04)):
        n = 14; [faces(k, [(math.sin(a - .17) * .25, math.cos(a - .17) * .25, .0), (math.sin(a + .17) * .25, math.cos(a + .17) * .25, .0), (math.sin(a + .1) * .36, math.cos(a + .1) * .33, .004), (math.sin(a - .1) * .36, math.cos(a - .1) * .33, .004)], [(0, 1, 2, 3)], [rgb((QUETZ, WOLL, ROTI)[i % 3] if i < n - 1 else WOLL)]) for i, a in enumerate([j / n * TAU for j in range(n)])]; k.cyl(M_GOLD, (0, 0, -.02), .27, .05, 14, 1, (PI / 2, 0, 0)); k.cyl(T, (0, 0, -.01), .235, .05, 14, 1, (PI / 2, 0, 0), m='t')
        with k.at((0, 0, .03)): stufenz(k, .19)
def steinkorb(k, S=None, s=None):
    """Runde Basaltkugeln und ein Krug hinten auf dem Rahmen"""
    [kugel(k, c, p, (.085, .085, .085), 8) for p, c in (((-.14, .28, -.62), GRAN), ((.06, .28, -.62), GRAN2), ((-.04, .41, -.62), 0xb5ada5))]
def baender(Z, rx=0., C=(ROTI, WOLL, TUERK)):
    def g(k):
        with k.at((0, 0, 0), 0, 1, rx): [ring(k, C[i], (0, 0, z + i * .036), (0, 0, 1), r + .014, .037, r - .03, 11) for z, r in Z for i in range(3)]
    return g
def federkranz(r, z, rx=0., n=12, l=.13):
    """Federkranz um die Mündung, von beiden Seiten zu sehen"""
    def g(k):
        with k.at((0, 0, 0), 0, 1, rx):
            for i in range(n): a = i / n * TAU; u, v = math.sin(a), math.cos(a); b = .04; c = (QUETZ, ROTI, GELBI)[i % 3]; P = [(u * r - v * b, v * r + u * b, z), (u * r + v * b, v * r - u * b, z), (u * (r + l * .75) + v * b, v * (r + l * .75) - u * b, z - .02), (u * (r + l), v * (r + l), z - .03), (u * (r + l * .75) - v * b, v * (r + l * .75) + u * b, z - .02)]; faces(k, P[::-1], [(0, 1, 2, 3, 4)], [rgb(c)]); faces(k, [(x, y, q - .012) for x, y, q in P], [(0, 1, 2, 3, 4)], [tint(c, .75)])
            ring(k, M_GOLD, (0, 0, z - .03), (0, 0, 1), r + .012, .05, r - .03, 12)
    return g
def schlangenmaul(r, z, rx=0.):
    """Gefiederte Schlange: Augen und Zähne am Rohrende, dahinter Federn"""
    f = federkranz(r, z - .16, rx, 12, .12)
    def g(k):
        f(k)
        with k.at((0, 0, 0), 0, 1, rx): ring(k, TUERK, (0, 0, z - .1), (0, 0, 1), r + .03, .12, r - .03, 12); [(kugel(k, WOLL, (e * r * .62, r * .95, z - .05), (.045, .045, .045), 7), kugel(k, SCHW, (e * r * .66, r * 1.02, z - .015), (.024, .026, .02), 6)) for e in (1, -1)]; [k.cone(WOLL, (math.sin(a) * (r + .01), math.cos(a) * (r + .01), z), .026, .07, 4, (PI / 2, 0, 0)) for a in (-2.6, -2.0, 2.0, 2.6, -1.2, 1.2)]
    return g
GER = dict(
    ram=lambda k: ramme(k, A, jaguarkopf, 'giebel', PALME, L=1.16, B=.42, H=.6, y=.46, seite='schilde', ort=H3, first=H3, giebel=ROTI, auf=firsttuch, mast=(0, -.3)),
    cat=lambda k: katapult(k, A, 'bock', 'glatt', webschirm, 'schlinge', geschoss='stein', extra=steinkorb),
    bal=lambda k: speerschleuder(k, B, 'holz', 'karren', bogenfarbe=0x6a3f28, platte_=True),
    treb=lambda k: blide(k, A, 'bock', 'block', 'schilde'),
    can=lambda k: kanone(k, A, 'glatt', KUPF, zier=M_GOLD, lc=ROTI, am_rohr=baender(((.1, .1),), -.06), raeder_=None),
    bomb=lambda k: bombarde(k, A, 'saeule', GRAN2, zier=M_GOLD, lc=H1, bett='balken', seite='schilde', am_rohr=lambda k: (baender(((-.1, .215),), -.1)(k), schlangenmaul(.2, .52, -.1)(k))),
    how=lambda k: haubitze(k, B, 'kammer', KUPF, zier=M_GOLD, lc=TUERK, am_rohr=federkranz(.16, .3, -.62)),
    gat=lambda k: drehkanone(k, A, 6, KUPF, schild_='rund', lc=H3, trichter='trommel'))
if __name__ == '__main__': los(17, GER)
