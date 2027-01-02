# Belagerungsgeräte der Inka (Volk 16) im neuen Bildstil: Grasdach und Bruchsteinköpfe, Seilbündel, Trapezrahmen, Federkränze, Goldscheiben, gewebte Tücher, Steinräder
#   Blender -b --factory-startup --python bannermark/blender/stilg_16.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg16
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
from stilextra_seefahrer import kreis
H1, H2, H3, GRAN, GRAN2, KUPF, ROTI, GELBI, WOLL, SCHW, SEILG = 0x8a6440, 0xa88555, 0x6a4a30, 0xaaa296, 0x8f887d, 0xb5793a, 0xb5392c, 0xe3b13a, 0xf1e8d4, 0x322c30, 0xcdb37a
ICHU = Deck('stroh', [0xd6be84, 0xcdb37a, 0xe0ca94], br=.26, hell=(.97, 1.08), dick=.05)
def sonnez(k, r, c=M_GOLD):
    """Sonnenscheibe ohne Gesicht"""
    O = [(math.sin(i * PI / 10) * r * (1. if i % 2 == 0 else .66), math.cos(i * PI / 10) * r * (1. if i % 2 == 0 else .66)) for i in range(20)]; faces(k, [(x, y, .014) for x, y in O[::-1]], [tuple(range(20))], [rgb(c)]); faces(k, [(x * r * .5, y * r * .5, .022) for x, y in kreis(1, 12)[::-1]], [tuple(range(12))], [tint(c, 1.35)])
def federn_(k):
    """Federbusch auf der Mastspitze"""
    kugel(k, M_GOLD, (0, .02, 0), (.03, .03, .03), 7); [k.tube(c, [(0, .03, 0), (e * .05, .12, 0), (e * .1, .19, 0)], .016, 4, m='t' if c == T else 'v') for e, c in ((-1, WOLL), (0, T), (1, ROTI))]
A = Art(holz=H1, holz2=H2, holz3=H3, eisen=KUPF, zier=M_GOLD, seil=SEILG, rad='scheibe', radfarbe=H3, schild='eck', rand=H3, zeichen=sonnez, fahne='schwalbe', spitze=federn_, balken='rund')
B = Art(holz=H1, holz2=H2, holz3=H3, eisen=KUPF, zier=M_GOLD, seil=SEILG, rad='stein', radfarbe=GRAN, schild='eck', rand=H3, zeichen=sonnez, fahne='schwalbe', spitze=federn_, balken='rund')
def firsttuch(k, S=None, s=None):
    """Gewebtes Tuch über dem First mit hellen Zacken, dazu Haltestangen auf dem Gras"""
    for y in (.13,):
        auflegen(k, S, 0, y, .05); k.box(T, (0, -.07, 0), (1.14, .15, .02), b=0, m='t'); [faces(k, [(-.54 + .18 * i, -.07, .024), (-.36 + .18 * i, -.07, .024), (-.45 + .18 * i, .03, .024)], [(0, 1, 2)], [rgb(WOLL if i % 2 == 0 else ROTI)]) for i in range(6)]; k.st.pop()
def webschirm(k):
    """Schutzschirm: Tuch mit Stufenmuster zwischen zwei Stangen, goldene Sonne in der Mitte"""
    [walze(k, H3, (e * .44, 0, .02), (e * .4, .7, .02), .028, n=6) for e in (1, -1)]; walze(k, H3, (-.47, .64, .02), (.47, .64, .02), .024, n=6); k.box(T, (0, .05, .04), (.78, .56, .03), b=0, m='t'); [k.box(c, (0, y, .06), (.78, h, .012), b=0) for y, h, c in ((.05, .06, ROTI), (.11, .03, WOLL), (.55, .06, ROTI), (.52, .03, WOLL))]
    for e in (1, -1): [k.box(GELBI if i % 2 else WOLL, (e * (.17 + .07 * i), .17 + .07 * i, .06), (.07, .32 - .1 * i, .012), b=0) for i in range(3)]
    with k.at((0, .33, .06)): sonnez(k, .14)
def steinkorb(k, S=None, s=None):
    """Haufen behauener Ersatzsteine und Seilrolle hinten auf dem Rahmen"""
    [k.box(c, p, (.17, .13, .15), (0, r, 0), b=.02) for p, r, c in (((-.14, .2, -.62), .2, GRAN), ((.08, .2, -.6), -.3, GRAN2), ((-.02, .33, -.62), .5, 0xbab2a6))]
def seile(Z, rx=0., c=SEILG, c2=ROTI):
    def g(k):
        with k.at((0, 0, 0), 0, 1, rx): [ring(k, c2 if i == 1 else c, (0, 0, z + i * .034), (0, 0, 1), r + .016, .036, r - .03, 11) for z, r in Z for i in range(3)]
    return g
def sonnenkranz(r, z, rx=0.):
    """Goldener Strahlenkranz um die Mündung"""
    def g(k):
        with k.at((0, 0, 0), 0, 1, rx):
            n = 10
            for i in range(n): a = i / n * TAU; u, v = math.sin(a), math.cos(a); b = .05; P = [(u * r - v * b, v * r + u * b, z), (u * r + v * b, v * r - u * b, z), (u * (r + .09), v * (r + .09), z + .02)]; faces(k, P, [(0, 1, 2)], [rgb(M_GOLD)]); faces(k, [(x, y, q - .012) for x, y, q in P], [(2, 1, 0)], [tint(M_GOLD, .8)])
            ring(k, M_GOLD, (0, 0, z - .03), (0, 0, 1), r + .012, .05, r - .03, 12)
    return g
GER = dict(
    ram=lambda k: ramme(k, A, kopf_stein, 'giebel', ICHU, L=1.16, B=.42, H=.6, y=.46, seite='schilde', ort=H3, first=H3, giebel=0xd9a85c, auf=firsttuch, mast=(0, -.3)),
    cat=lambda k: katapult(k, A, 'bock', 'flecht', webschirm, 'schlinge', geschoss='stein', extra=steinkorb),
    bal=lambda k: speerschleuder(k, B, 'holz', 'karren', bogenfarbe=0x3a2a22, platte_=True),
    treb=lambda k: blide(k, A, 'bock', 'block', 'schilde'),
    can=lambda k: kanone(k, A, 'feld', KUPF, zier=M_GOLD, lc=H3, am_rohr=seile(((.1, .1),), -.06), raeder_=None),
    bomb=lambda k: bombarde(k, A, 'stab', GRAN2, zier=M_GOLD, lc=H1, bett='balken', seite='schilde', am_rohr=seile(((-.1, .215), (.2, .215)), -.1)),
    how=lambda k: haubitze(k, B, 'glocke', KUPF, zier=M_GOLD, lc=ROTI, am_rohr=sonnenkranz(.17, .36, -.62)),
    gat=lambda k: drehkanone(k, A, 6, KUPF, schild_='eck', lc=H3, trichter='trommel'))
if __name__ == '__main__': los(16, GER)
