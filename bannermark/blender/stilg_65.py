# Belagerungsgeräte der Nubier (Volk 65) im neuen Bildstil: Dach aus Rinderhäuten, goldener Widder, riesiger Bogen, Stroh und Zackenbänder, steile Pyramide als Gegengewicht, Ofenrohre aus Lehm und Eisen
#   Blender -b --factory-startup --python bannermark/blender/stilg_65.py [-- bild.png ram cat]      danach: node bannermark/tools/pack.mjs sg65
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
from stilb_65 import z_bogen
from stilextra_altorient import beidseitig, _f, dicht
WEIN, OCK, LEIN_, LEHM_, FELLE = 0xa63a2c, 0xdca23e, 0xf6eedb, 0xe9b98c, (0xefe2ca, 0xb06a40, 0x4a302a, 0xdcc4a0)
A = Art(holz=0x8a5030, holz2=0x9c6038, holz3=0x5e3522, eisen=0x6f7888, zier=M_GOLD, balken='knorrig', rad='scheibe', radfarbe=0xa8683a, schild='oval', rand=M_GOLD, zeichen=lambda k, r: dicht(z_bogen)(k, r * .85, M_GOLD), fahne='spitz', spitze=lambda k: federbusch(k, (0, 0, 0)))
def federbusch(k, p, s=1.):
    """Drei Straußenfedern als Spitze der Stange"""
    with k.at(p, 0, s): [rohr(k, c, [(x * .2, 0, 0, .01, .01), (x * .6, .09, 0, .035, .02), (x, .17, 0, .03, .018), (x * 1.5, .19, 0, .006, .006)], 6, 1, mt(c)) for c, x in ((LEIN_, .1), (LEIN_, -.1), (T, .0))]
def haut_(k, p, w, h, c, fleck, ry=0, rx=0., rz=0.):
    """Eine aufgespannte Rinderhaut mit gezipfeltem Umriss und Flecken"""
    with k.at(p, ry, 1, rx, rz): O = [(-.5, .36), (-.34, .5), (0, .44), (.34, .5), (.5, .36), (.42, .0), (.52, -.38), (.3, -.5), (0, -.42), (-.3, -.5), (-.52, -.38), (-.42, 0)]; platte(k, c, [(x * w, y * h) for x, y in O][::-1], .02, m=mt(c)); [_f(k, [(x * w + math.sin(a) * r * w, y * h + math.cos(a) * r * h * .8) for a in [i / 6 * TAU for i in range(6)]], fleck, .016, mt(fleck)) for x, y, r in ((-.2, .2, .14), (.2, -.1, .17), (-.12, -.26, .1))]
def hautdach(k, y=.98, w=.86, d=1.2, m=7):
    """Gewölbtes Dach aus zusammengenähten Rinderhäuten über gebogenen Stangen"""
    P = [(-math.cos(a) * w / 2, y - .24 + math.sin(a) * .4) for a in [-.25 + i / m * (PI + .5) for i in range(m + 1)]]
    for z in (d / 2 - .06, .06 - d / 2): [balken(k, A.holz3, (s * w * .47, .3, z), (s * w * .47, y - .22, z), .05) for s in (1, -1)]
    Z = [d / 2, d / 6, -d / 6, -d / 2]
    for j in range(3):
        for t, u in ((0, 3), (3, 4), (4, 7)):      # Hälfte, First, Hälfte
            c = T if (j == 1) != (t == 3) else FELLE[(0, 1, 3)[j] if t else (1, 0, 3)[j]]; V = [(x * f, yy * f + (1 - f) * .6, zz) for f in ((1.02, .97) if t == 3 else (1, .96)) for zz in (Z[j] + .012, Z[j + 1] - .012) for x, yy in P[t:u + 1]]; n = u - t + 1; F = [(i + 1, n + i + 1, n + i, i) for i in range(n - 1)] + [(2 * n + i, 3 * n + i, 3 * n + i + 1, 2 * n + i + 1) for i in range(n - 1)]; SK.faces(k, V, F, [tint(c, .96 + .06 * (i % 2)) for i in range(n - 1)] + [tint(c, .6)] * (n - 1), mt(c))
            if c != T and t != 3:
                i = t + 1; (x0, y0), (x1, y1) = P[i], P[i + 1]; nx, ny = -(y1 - y0), x1 - x0; L = math.hypot(nx, ny); nx, ny = nx / L * .012, ny / L * .012
                for s0, z0, r in ((.35, .1, .07), (.6, -.08, .09)): q = [(s0 + math.sin(a) * r * 2.6, z0 + math.cos(a) * r) for a in [g / 7 * TAU for g in range(7)]]; zm = (Z[j] + Z[j + 1]) / 2; beidseitig(k, [(x0 + (x1 - x0) * u_ + nx, y0 + (y1 - y0) * u_ + ny, zm + v_) for u_, v_ in q], [tuple(range(7)), tuple(range(7))[::-1]], [rgb(FELLE[2] if c != FELLE[2] else FELLE[0])] * 2)
    for z in (d / 2, -d / 2): rohr(k, A.holz3, [(x * 1.01, yy * 1.01, z, .024, .024) for x, yy in P], 5, 1)
    balken(k, OCK, (0, y + .18, -d / 2 - .04), (0, y + .18, d / 2 + .04), .045); federbusch(k, (0, y + .19, d / 2), 1.1)
def schilde_(k):
    """Drei große Mandelschilde nebeneinander"""
    O = [(0, -.5), (.25, -.34), (.46, -.1), (.46, .12), (.25, .36), (0, .5), (-.25, .36), (-.46, .12), (-.46, -.1), (-.25, -.34)]
    for i in (-1, 0, 1): c = T if i == 0 else FELLE[0]; platte(k, c, [(x * .25, y * .46) for x, y in O], .03, (i * .23, .2, .02 * (i == 0)), m=mt(c)); platte(k, M_GOLD if i == 0 else T, [(x * .275, y * .5) for x, y in O], .02, (i * .23, .2, .02 * (i == 0) - .014), m=mt(M_GOLD if i == 0 else T)); [_f(k, [(i * .23 + x + math.sin(a) * r, .2 + y + math.cos(a) * r * .8) for a in [j / 6 * TAU for j in range(6)]], FELLE[2], .018) for x, y, r in ((-.04, .09, .035), (.04, -.06, .04))] if i else None
    with k.at((0, .2, .04)): z_bogen(k, .085, M_GOLD)
def pyramide_(k, y=1.52):
    """Steile Pyramide als Zier über der Achse der Blide"""
    balken(k, LEHM_, (-.36, y, .1), (.36, y, .1), .16, .09)
    for x, h, b in ((0, .36, .2), (.23, .24, .14), (-.23, .24, .14)): koerper(k, [(x + e * b / 2, y + .04, .1 + f * b / 2) for e, f in ((-1, 1), (1, 1), (1, -1), (-1, -1))] + [(x + e * b * .1, y + .04 + h * .8, .1 + f * b * .1) for e, f in ((-1, 1), (1, 1), (1, -1), (-1, -1))], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)], LEHM_); k.cone(M_GOLD, (x, y + .04 + h * .88, .1), b * .16, h * .24, 4, (0, PI / 4, 0)); _f_band(k, x, y + .04 + h * .3, .1 + b / 2 * .72, b * .7)
def _f_band(k, x, y, z, w): platte(k, T, [(-w / 2, -.02), (w / 2, -.02), (w / 2, .02), (-w / 2, .02)], .01, (x, y, z), m='t')
def zacken(r, z, h=.1, c=LEIN_, c2=T):
    """Zackenband um das Rohr"""
    def mal(k):
        ring(k, c, (0, 0, z), (0, 0, 1), r * 1.06, h, r * .85, 14, mt(c)); n = 9
        for i in range(n): a = i / n * TAU; w = TAU / n * .46; R = r * 1.085; P = [(math.sin(a - w) * R, math.cos(a - w) * R, z - h / 2), (math.sin(a + w) * R, math.cos(a + w) * R, z - h / 2), (math.sin(a) * R, math.cos(a) * R, z + h / 2)]; beidseitig(k, P, [(0, 1, 2), (2, 1, 0)], [rgb(c2)] * 2, mt(c2))
    return mal
beide = lambda *F: lambda k: [f(k) for f in F]
GER = dict(
    ram=lambda k: ramme(k, A, kopf_tier('widder', .19, M_GOLD, LEIN_), None, seite='fell', y=.58, mast=(0, -.5), extra=hautdach),
    cat=lambda k: katapult(k, A, 'gabel', 'streifen', schilde_, 'korb', polster=WEIN),
    bal=lambda k: speerschleuder(k, A, 'holz', 'bock', bogenfarbe=0x9a4a28, w=.63, platte_=lambda k: schild(k, A, (0, -.02, .09), (.13, .15))),
    treb=lambda k: blide(k, A, 'bock', 'fels', 'tuch', extra=pyramide_, mast=(.3, .3)),
    can=lambda k: kanone(k, A, 'vase', 0x8f97a6, lc=WEIN, am_rohr=zacken(.108, .24, .11)),
    bomb=lambda k: bombarde(k, A, 'stab', 0x7f8796, seite='schilde', rr=.205, am_rohr=zacken(.205, .2, .12), bett='schlitten'),
    how=lambda k: haubitze(k, A, 'glocke', 0x8f97a6, lc=WEIN, am_rohr=lambda k: None),
    gat=lambda k: drehkanone(k, A, 6, 0x8f97a6, schild_='oval', lc=WEIN, trichter='trommel', extra=lambda k: federbusch(k, (0, .8, .2), .9)))
if __name__ == '__main__': los(65, GER)
