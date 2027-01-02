# Neuer Bildstil: Belagerungsgeräte der Uhrwerker (Volk 52) aus stilgkit.py: Bohrkopf-Ramme unter genieteter Blechtonne, Zahnräder als Räder, Federwerk und Aufziehschlüssel, Uhrengewicht an der Blide, Messingkessel an den Geschützen
#   Blender -b --factory-startup --python bannermark/blender/stilg_52.py [-- bild.png ram …]      danach: node bannermark/tools/pack.mjs sg52
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilgkit import *
from stilextra_besondere import z_zahnrad, reifen
from stilextra_ostasien import flachzeichen
HO, HO2, HO3, ME, ME2, ME3, KU, KU2, GR, DU, WE, SW, RO = 0x87593a, 0x6e4630, 0x5c3a28, 0xd09c40, 0xa8752e, 0xecc872, 0xbe6a3c, 0x93492c, 0x5d646e, 0x3a4048, 0xf6edd6, 0x2a2522, 0xbe3f34
A = Art(holz=HO2, holz2=HO3, holz3=0x4a2f20, eisen=GR, zier=ME, rad='zahn', speichen=6, radfarbe=ME2, schild='rund', rand=ME, zeichen=flachzeichen(z_zahnrad), fahne='gerade')
S_, C_ = math.sin, math.cos
import stilgkit as _G
def _rad(k, A, i, p, r=None, w=.06, *a, **kw):
    """Gusseisernes Zahnrad als Wagenrad (Teil wheel<i>), steht mit den Zähnen auf dem Boden"""
    with k.part(f'wheel{i}', p): zrad(k, (0, 0, 0), (r or p[1]) * .995, PI / 2, 12, GR, w, 0., PI / 12); walze(k, ME2, (-w * .9, 0, 0), (w * .9, 0, 0), p[1] * .16, n=7)
_G.rad = _rad
def prisma(k, c, O, d, hinten=True):
    n = len(O); faces(k, [(x, y, d / 2) for x, y in O] + [(x, y, -d / 2) for x, y in O], [tuple(range(n))] + ([tuple(reversed(range(n, 2 * n)))] if hinten else []) + [(n + i, n + (i + 1) % n, (i + 1) % n, i) for i in range(n)], [rgb(c)] + [tint(c, .8)] * hinten + [tint(c, .75)] * n)
def zrad(k, p, r=.2, ry=0, n=10, c=ME, d=.05, rx=0., rot=0., beide=True):
    """Zahnrad mit dunklen Fenstern und Nabe, Achse nach ry"""
    O = [(-S_((i + a) / n * TAU + rot) * r * g, C_((i + a) / n * TAU + rot) * r * g) for i in range(n) for a, g in ((-.28, .8), (-.16, 1), (.16, 1), (.28, .8))]
    with k.at(p, ry, 1, rx):
        prisma(k, c, O, d, beide)
        for s in ((1, -1) if beide else (1,)):
            with k.at((0, 0, 0), 0 if s > 0 else PI):
                z = d * .5 + .004; K_ = lambda q, z, n_: [(S_(-i / n_ * TAU) * r * q, C_(i / n_ * TAU) * r * q, z) for i in range(n_)]; faces(k, K_(.62, z, 10) + K_(.24, z + .02, 7), [tuple(range(10)), tuple(range(10, 17))], [rgb(SW), tint(c, 1.25)])
                for a in (rot, rot + PI / 2): u, v = (S_(a), C_(a)), (C_(a), -S_(a)); faces(k, [(u[0] * r * .66 * e + v[0] * r * .08 * f, u[1] * r * .66 * e + v[1] * r * .08 * f, z + .008) for e, f in ((-1, 1), (1, 1), (1, -1), (-1, -1))], [(0, 1, 2, 3)], [tint(c, 1.1)])
def uhr(k, p, r=.14, ry=0, rx=0.):
    with k.at(p, ry, 1, rx):
        dreh(k, [ME, ME3, WE], [(r * 1.15, -.02), (r * 1.15, .025), (r * .95, .03), (0, .032)], 16, r=(PI / 2, 0, 0)); [k.beam(SW, (S_(a) * r * .68, C_(a) * r * .68, .034), (S_(a) * r * .86, C_(a) * r * .86, .034), r * .09, .008, 0) for a in [i * TAU / 8 for i in range(8)]]; k.beam(SW, (0, -r * .1, .038), (r * .1, r * .7, .038), r * .09, .008, 0); k.beam(SW, (0, 0, .042), (r * .45, -r * .15, .042), r * .11, .008, 0); k.ball(RO, (0, 0, .045), r * .09, 0)
def schluessel(k, p, s=1., ry=0):
    with k.at(p, ry, s): k.rod(ME2, (0, 0, 0), (0, 0, .2), .035, 7); [reifen(k, ME, (0, e * .11, .26), .08, .03, PI / 2, 10, .05) for e in (1, -1)]; k.box(ME, (0, -.04, .2), (.05, .08, .08), b=0)
def schluessel_oben(k, p, s=.8):
    with k.at(p, 0, s, -PI / 2): schluessel(k, (0, 0, 0))
def kesselchen(k, p, h=.3, r=.1):
    """Kleiner Dampfkessel mit Kuppel, Reifen und Pfeife"""
    with k.at(p): dreh(k, [KU, KU, tint(KU, 1.12), tint(KU, 1.2)], [(r, 0), (r, h * .72), (r * .78, h * .9), (r * .3, h), (0, h)], 11); [k.cyl(ME, (0, h * f, 0), r * 1.07, .03, 11) for f in (.12, .62)]; k.cyl(ME2, (0, h * .97, 0), .018, .1, 6); k.ball(ME3, (0, h * .97 + .11, 0), .026, 0)
def kopf_bohr(k, A):
    """Rammkopf: gestufter Messingbohrer mit umlaufender Schneide hinter einem Zahnkranz"""
    zrad(k, (0, 0, .02), .25, 0, 12, KU, .07, 0., 0., False); dreh(k, [GR, ME2, ME, ME2, ME, ME3], [(.17, .04), (.18, .12), (.15, .2), (.155, .22), (.1, .3), (.105, .32), (0, .45)], 14, r=(PI / 2, 0, 0)); Z_ = [(.19, .1), (.165, .2), (.112, .31), (.02, .45)]; rr = lambda z: next(a + (b - a) * (z - u) / (v - u) for (a, u), (b, v) in zip(Z_, Z_[1:]) if u - 1e-6 <= z <= v + 1e-6); n = 11; P = [(S_(i / n * 2 * TAU) * rr(.1 + .33 * i / n), C_(i / n * 2 * TAU) * rr(.1 + .33 * i / n), .1 + .33 * i / n) for i in range(n + 1)]; [k.beam(0xaab2ba, a, b, .04, .03, 0) for a, b in zip(P, P[1:])]
def tonne(k, y=.5, L=1.24, r=.41, H=.6):
    """Blechtonne über der Ramme: Tafeln in Spielerfarbe, Messingrippen, Nieten, vorn eine Uhr, obenauf Schlot und Schlüssel"""
    n, m = 8, 3; P = lambda z, a, o=0.: ((r + o) * C_(a), y + (H + o) * max(0, S_(a)) ** .85, z); V, F, C = [], [], []
    for j in range(m):
        z0, z1 = -L / 2 + L * j / m + .03, -L / 2 + L * (j + 1) / m - .03
        for i in range(n):
            a, b = PI * i / n, PI * (i + 1) / n
            for o_, s in ((0, 1), (-.02, -1)): o = len(V); V += [P(z0, a, o_), P(z0, b, o_), P(z1, b, o_), P(z1, a, o_)]; F.append((o, o + 1, o + 2, o + 3)[::-s]); C.append(tint(T, .94 + .1 * ((i + j) % 2)) if s > 0 else tint(T, .55))
    faces(k, V, F, C, 't')
    for j in range(m + 1): rohr(k, ME, [(*P(-L / 2 + L * j / m, PI * i / n, .004), .034, .022) for i in range(n + 1)], 4, 1, up=(0, 0, 1))
    for e in (1, -1): balken(k, HO3, (e * r * .99, y, -L / 2), (e * r * .99, y, L / 2), .07); [balken(k, HO3, (e * r * .9, .2, z), (e * r * .97, y, z), .07) for z in (-.45, .45)]; zrad(k, (e * (r + .02), y - .08, .0), .15, e * PI / 2, 9, ME, .04, 0., 0., False); zrad(k, (e * (r + .02), y - .02, -.22), .1, e * PI / 2, 8, KU, .04, 0., .2, False)
    uhr(k, (0, y + H * .62, L / 2 + .02), .15); k.beam(HO2, (-r * .9, y + H * .32, L / 2), (r * .9, y + H * .32, L / 2), .07, .06, 0); k.cyl(GR, (.13, y + H * .9, -.3), .05, .25, 9); k.cyl(ME, (.13, y + H * .9 + .2, -.3), .07, .06, 9); schluessel_oben(k, (0, y + H - .02, .2))
def federwerk(k):
    """Schirm des Katapults: Messingplatte mit Uhr und kämmenden Rädern"""
    balken(k, HO3, (-.34, .05, 0), (.34, .05, 0), .05); platte(k, T, [(-.32, .06), (.32, .06), (.32, .34), (.2, .48), (-.2, .48), (-.32, .34)], .03, m='t'); [balken(k, ME, a, b, .035) for a, b in (((-.32, .06, .01), (-.32, .34, .01)), ((.32, .06, .01), (.32, .34, .01)), ((-.32, .34, .01), (-.2, .48, .01)), ((.32, .34, .01), (.2, .48, .01)), ((-.2, .48, .01), (.2, .48, .01)))]; zrad(k, (-.08, .28, .03), .14, 0, 10, ME, .035, 0., 0., False); zrad(k, (.13, .2, .035), .09, 0, 8, KU, .035, 0., .2, False); zrad(k, (.1, .37, .035), .065, 0, 7, GR, .035, 0., 0., False)
def antrieb(k): [zrad(k, (e * .3, .42, -.2), .13, e * PI / 2, 9, KU, .05) for e in (1, -1)]; schluessel(k, (.0, .42, -.62), .85, PI)
def bug(k): zrad(k, (0, .08, .07), .15, 0, 10, ME, .05); uhr(k, (0, .08, .105), .075)
def uhrwerk(k):
    """Blide: Uhr zwischen den Säulen, große Räder an der Achse"""
    [zrad(k, (e * .37, 1.0, 0), .2, e * PI / 2, 12, ME, .06) for e in (1, -1)]; [zrad(k, (e * .37, .74, .12), .12, e * PI / 2, 9, KU, .06, 0., .2) for e in (1, -1)]; kesselchen(k, (.27, .32, -.5), .3, .1)
def dampf(k): kesselchen(k, (-.13, .3, -.42), .3, .095); k.rod(KU2, (-.13, .5, -.33), (-.02, .5, -.16), .022, 6)
GER = dict(
    ram=lambda k: (ramme(k, A, kopf_bohr, None, seite='tafel', H=.5, stamm=HO2, ms=.8, B=.38), tonne(k)),
    cat=lambda k: katapult(k, A, 'bock', 'tafel', federwerk, 'loeffel', geschoss='kugel', arm=HO, extra=antrieb),
    bal=lambda k: speerschleuder(k, A, 'doppel', 'karren', bogenfarbe=0xaab2ba, bug=bug),
    treb=lambda k: blide(k, A, 'turm', 'blei', 'tafel', 'kugel', arm=HO, haspel='rad', extra=uhrwerk),
    can=lambda k: kanone(k, A, 'kammer', ME, KU, lafette_='kasten', lc=HO2, seite='schild', extra=dampf),
    bomb=lambda k: bombarde(k, A, 'saeule', KU, ME, bett='balken', lc=HO2, seite='tafel', am_rohr=None),
    how=lambda k: haubitze(k, A, 'glatt', GR, ME, lafette_='wangen', lc=HO2, seite='schild'),
    gat=lambda k: drehkanone(k, A, 8, ME, schild_='zinnen', lc=HO2, trichter='trommel'))
if __name__ == '__main__': los(52, GER)
