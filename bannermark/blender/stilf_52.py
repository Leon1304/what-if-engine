# Neuer Bildstil: Truppen der Uhrwerker (Volk 52) aus stilkit.py: Blechsoldaten mit Aufziehschlüssel im Rücken; jeder Leib ist ein anderes Gerät (Kessel, Standuhr, Metronom, Ofen, Fass, Nussknacker, Laterne), Waffen aus Uhrzeigern, Zahnradschilde, Blechpferde, Koloss mit offenem Räderwerk
#   Blender -b --factory-startup --python bannermark/blender/stilf_52.py [-- bild.png fern u_musk_v52 …]      danach: node bannermark/tools/pack.mjs st52 sh52
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
import stilkit as K
from stilextra_besondere import z_zahnrad
from stilextra_orient import fest
from stilextra_antike import mager
S.GOLD = M_GOLD; S.GRENZE[False] = (1740, 2530)
ME, ME2, ME3, KU, KU2, KU3, PA, GR, DU = 0xd09c40, 0xa8752e, 0xecc872, 0xbe6a3c, 0x93492c, 0xd98a58, 0x6ba894, 0x5d646e, 0x3a4048; HO, HO2, HO3, WE, SW, RO = 0x87593a, 0x6e4630, 0x5c3a28, 0xf6edd6, 0x2a2522, 0xbe3f34; GLU = 0xe07a08
S_, C_ = math.sin, math.cos
# ---------- Bauteile ----------
def zrad(k, p, r=.05, c=ME, n=8, d=.014, rot=0., r_=(0, 0, 0), nabe=SW):
    """Zahnrad, Fläche nach +z (r_ dreht es)"""
    n = q(n, max(6, n - 2)); O = [(-S_((i + a) / n * TAU + rot) * r * g, C_((i + a) / n * TAU + rot) * r * g) for i in range(n) for a, g in ((-.28, .78), (-.15, 1), (.15, 1), (.28, .78))]
    if not q(1, 0):      # fern: nur die Vorderseite und ein dunkler Kern
        with k.at(p, r_[1], 1, r_[0]), wichtig(k): w = [(-S_(i * TAU / 4) * r * .4, C_(i * TAU / 4) * r * .4, d * .7) for i in range(4)]; faces(k, [(x, y, d / 2) for x, y in O], [tuple(range(len(O)))], [rgb(c)]); nabe is not None and faces(k, w, [(0, 1, 2, 3)], [rgb(nabe)])
        return
    with k.at(p, 0, 1), wichtig(k): platte(k, c, O, d, (0, 0, 0), r_); nabe is not None and dreh(k, [nabe, tint(c, 1.15), tint(c, 1.2)], [(r * .5, d * .5), (r * .48, d * .62), (r * .22, d * .7), (0, d * .9)], q(10, 6), r=(r_[0] + PI / 2, r_[1], r_[2]))
def ring_(k, c, p, r, t, u=(1, 0, 0), v=(0, 0, 1), n=None): n = n or q(14, 6); rohr(k, c, [(*(p[j] + u[j] * C_(i / n * TAU) * r + v[j] * S_(i / n * TAU) * r for j in range(3)), t, t) for i in range(n + 1)], q(7, 3), 1, mt(c), ends=(False, False), up=(.3, 1, .2))
def schluessel(k, y=.38, s=1., c=ME, z=-.1, x=0.):
    """Aufziehschlüssel im Rücken, leicht nach hinten geneigt, damit man ihn von oben sieht"""
    with wichtig(k): rohr(k, ME2, [(x, y, z + .03, .02 * s, .02 * s), (x, y + .03 * s, z - .09 * s, .016 * s, .016 * s)], q(9, 6), 1); [ring_(k, c, (x + e * .05 * s, y + .06 * s, z - .115 * s), .042 * s, .015 * s, (1, 0, 0), (0, .8, -.6)) for e in (1, -1)]
def leib(k, c, art='kessel', band=T, c2=ME, tief=.86):
    """Blechrumpf von der Hüfte bis zum Hals"""
    P = dict(kessel=[(.07, .17), (.115, .19), (.142, .25), (.148, .33), (.135, .42), (.1, .475), (.05, .5)], schlank=[(.07, .17), (.1, .19), (.105, .27), (.125, .36), (.128, .44), (.09, .485), (.045, .5)], fass=[(.09, .17), (.115, .175), (.145, .26), (.15, .32), (.142, .4), (.115, .475), (.05, .48)], glocke=[(.15, .16), (.155, .175), (.13, .24), (.115, .34), (.12, .42), (.09, .48), (.045, .5)], kugel=[(.06, .165), (.13, .21), (.165, .29), (.168, .34), (.14, .42), (.09, .475), (.045, .5)])[art]
    R = lambda y: next(a[0] + (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1]) for a, b in zip(P, P[1:]) if a[1] <= y <= b[1]); k.R_ = lambda y: R(y) * tief
    dreh(k, c, P, q(22, 11), mt(c), s=(1, 1, tief), g=(.82, 1.12))
    with wichtig(k): [dreh(k, b, [(R(y0) * 1.01, y0), (R(y0) * 1.05, y0 + .004), (R(y1) * 1.05, y1 - .004), (R(y1) * 1.01, y1)], q(22, 11), mt(b), s=(1, 1, tief)) for b, y0, y1 in ((band, .225, .27), (c2, .43, .448)) if b is not None]
    q(1, 0) and [kugel(k, ME3, (S_(a) * R(.44) * 1.05, .439, C_(a) * R(.44) * 1.05 * tief), (.009, .009, .009), 6) for a in [i * TAU / 10 for i in range(10)]]
def kasten(k, c, w=.24, d=.19, y0=.165, y1=.5, rand=ME, c2=None):
    """Holzgehäuse mit Messingkanten"""
    k.R_ = lambda y: d / 2; k.beam(c, (0, y0, 0), (0, y1, 0), w, d, .012, *(['t'] if c == T else []))
    with wichtig(k): [k.beam(rand, (-w / 2 - .008, y, 0), (w / 2 + .008, y, 0), .022, d + .018, .004) for y in (y0 + .012, y1 - .012)]
def zifferblatt(k, p, r=.06, rx=0., c=ME):
    with k.at(p, 0, 1, rx), wichtig(k):
        dreh(k, [c, c, WE], [(r * 1.18, -.01), (r * 1.18, .01), (r * .95, .012), (0, .013)], q(18, 10), r=(PI / 2, 0, 0)); [platte(k, SW, [(-.0035, 0), (.0035, 0), (.0035, .012), (-.0035, .012)], .003, (-S_(a) * r * .66, C_(a) * r * .66, .014), (0, 0, a)) for a in [i * TAU / q(8, 4) for i in range(q(8, 4))]]; platte(k, SW, [(-.006, -.01), (.006, -.01), (.002, r * .8), (-.002, r * .8)], .004, (0, 0, .018), (0, 0, .15)); platte(k, SW, [(-.007, -.01), (.007, -.01), (.002, r * .55), (-.002, r * .55)], .004, (0, 0, .02), (0, 0, -1.35)); kugel(k, RO, (0, 0, .021), (.007, .007, .006), 6)
def feuertuer(k, y=.33, w=.05):
    """Ofentür mit glühendem Spalt"""
    z = k.R_(y)
    with k.at((0, y, z * .98), 0, 1, -.06), wichtig(k): platte(k, DU, [(-w, -.04), (w, -.04), (w, .03), (w * .6, .05), (-w * .6, .05), (-w, .03)], .02); [platte(k, GLU, [(-w * .66, 0), (w * .66, 0), (w * .66, .011), (-w * .66, .011)], .006, (0, yy, .012), m='g') for yy in (-.025, -.004, .017)]; kugel(k, ME3, (w * .8, -.0, .016), .008, 6)
def blechkopf(k, c=ME, form='topf', auge='email', mund='gitter', reif=ME2):
    """Kopf aus Blech: form topf | kugel | kasten | kessel, auge email | glut | brille, mund gitter | knacker | schnurr | trichter"""
    with im_kopf(k), wichtig(k):
        if form == 'kugel': kugel(k, c, (0, .085, 0), (.09, .086, .086), q(18, 10), mt(c)); zf = .082
        elif form == 'kasten': k.beam(c, (0, .0, 0), (0, .16, 0), .158, .145, .014); zf = .074
        else: dreh(k, c, [(.05, -.012), (.076, .0), (.083, .02), (.083, .125), (.07, .155), (0, .168)] if form == 'topf' else [(.05, -.012), (.074, .01), (.09, .05), (.088, .09), (.078, .13), (.05, .16), (0, .17)], q(18, 10), mt(c)); zf = .082 if form == 'topf' else .086
        reif is not None and form != 'kasten' and dreh(k, reif, [(zf + .002, .015), (zf + .008, .018), (zf + .008, .03), (zf + .002, .033)], q(18, 10))
        for e in (1, -1):
            p = (e * .034, .097, zf - .012)
            if auge == 'glut': dreh(k, [ME3, ME3, GLU], [(.026, 0), (.027, .016), (.018, .017), (0, .02)], q(12, 7), p=p, r=(PI / 2, e * .25, 0)); kugel(k, GLU, (p[0] * 1.03, p[1], p[2] + .014), (.015, .015, .008), 7, 'g')
            else: dreh(k, [ME3 if auge == 'email' else HO3, ME3, WE], [(.027, 0), (.029, .016), (.021, .018), (0, .021)], q(12, 7), p=p, r=(PI / 2, e * .25, 0)); kugel(k, SW, (p[0] * 1.04, p[1] - .002, p[2] + .021), (.0095, .011, .006), 7)
            kugel(k, tint(c, .9), (e * (zf + .002), .08, -.005), (.012, .024, .022), 8)
        if mund == 'gitter': platte(k, SW, [(-.034, .022), (.034, .022), (.034, .05), (-.034, .05)], .008, (0, 0, zf)); [platte(k, ME3, [(-.003, .022), (.003, .022), (.003, .05), (-.003, .05)], .006, (x, 0, zf + .006)) for x in q((-.02, 0, .02), (-.014, .014))]
        elif mund == 'knacker': platte(k, WE, [(-.036, .026), (.036, .026), (.036, .052), (-.036, .052)], .01, (0, 0, zf)); platte(k, tint(c, .85), [(-.044, -.014), (.044, -.014), (.044, .024), (-.044, .024)], .018, (0, 0, zf - .002)); [platte(k, SW, [(-.002, .026), (.002, .026), (.002, .052), (-.002, .052)], .004, (x, 0, zf + .007)) for x in q((-.018, 0, .018), (0,))]; [rohr(k, SW, [(0, .066, zf + .008, .009, .007), (e * .03, .067, zf + .004, .01, .007), (e * .056, .08, zf - .016, .003, .003)], 6, q(2, 1)) for e in (1, -1)]
        elif mund == 'schnurr': [rohr(k, KU2, [(0, .062, zf + .006, .011, .008), (e * .032, .055, zf + .002, .013, .008), (e * .06, .07, zf - .02, .003, .003)], 7, q(2, 1)) for e in (1, -1)]; platte(k, SW, [(-.018, .03), (.018, .03), (.018, .037), (-.018, .037)], .006, (0, 0, zf))
        else: dreh(k, [ME2, ME, SW], [(.014, 0), (.016, .02), (.034, .045), (0, .03)], q(12, 7), p=(0, .038, zf - .008), r=(PI / 2, 0, 0))
        kugel(k, tint(c, 1.1) if c != KU else KU3, (0, .074, zf + .005), (.011, .013, .014), 8)
def kegelhut(k, c=T, h=.14, spitz=ME, krempe=ME):
    with im_kopf(k), wichtig(k): dreh(k, c, [(.098, .125), (.088, .145), (.05, .145 + h * .55), (.014, .14 + h), (0, .145 + h)], q(18, 10), mt(c)); dreh(k, krempe, [(.096, .118), (.108, .122), (.106, .134), (.094, .138)], q(18, 10)); spitz and kugel(k, spitz, (0, .15 + h, 0), .016, 8)
def deckel(k, c=T, knauf_=ME3, h=.05, flamme=False):
    """Runder Blechdeckel mit Knauf"""
    with im_kopf(k), wichtig(k): dreh(k, c, [(.09, .125), (.096, .13), (.09, .15), (.06, .155 + h * .6), (0, .16 + h)], q(18, 10), mt(c)); dreh(k, ME2, [(.09, .116), (.1, .12), (.1, .13), (.09, .134)], q(18, 10)); rohr(k, knauf_, [(0, .155 + h, 0, .009, .009), (0, .175 + h, 0, .02, .02), (0, .195 + h, 0, .006, .006)], q(9, 6), 1)
def hoherhut(k, c=T, h=.17, c2=ME, busch=None):
    """Steife Paradehaube des Nussknackers mit Schirm und Messingrand"""
    with im_kopf(k), wichtig(k): dreh(k, c, [(.084, .12), (.088, .13), (.096, .12 + h), (.085, .125 + h), (0, .13 + h)], q(18, 10), mt(c)); [dreh(k, c2, [(r, y), (r + .006, y + .003), (r + .006, y + .016), (r, y + .019)], q(18, 10)) for r, y in ((.086, .12), (.094, .1 + h))]; rohr(k, SW, [(-.07, .122, .05, .006, .005), (0, .11, .115, .03, .006), (.07, .122, .05, .006, .005)], 6, q(2, 1), up=(0, 1, 0)); zrad(k, (0, .13 + h * .5, .094), .03, ME3, 8, .01, 0, (-.06, 0, 0)); busch and rohr(k, busch, [(0, .11 + h, .07, .012, .012), (0, .17 + h, .065, .024, .022), (0, .21 + h, .05, .004, .004)], q(9, 6), q(2, 1), mt(busch))
def trichterhut(k, c=ME, c2=T):
    with im_kopf(k), wichtig(k): dreh(k, [c, tint(c, .85), c, c, c2, SW], [(.1, .12), (.085, .135), (.04, .185), (.036, .23), (.06, .262), (.05, .262), (0, .24)], q(16, 9), mt(c2) if False else 'v'); dreh(k, c2, [(.088, .134), (.093, .138), (.082, .152), (.076, .15)], q(16, 9), mt(c2))
def kamin(k, p=(.07, .46, -.07), h=.15, r=.022):
    with wichtig(k): x, y, z = p; rohr(k, GR, [(x, y - .06, z, r, r), (x, y + h * .8, z, r, r)], q(9, 6), 1); rohr(k, ME, [(x, y + h * .75, z, r * 1.3, r * 1.3), (x, y + h, z, r * 1.55, r * 1.55)], q(9, 6), 1); kugel(k, SW, (x, y + h, z), (r * 1.1, .004, r * 1.1), 6)
def kolbenbeine(k, c=GR, fuss=DU, knie=ME, stulpe=None):
    """Beine aus Kolben: Zylinder, blanke Stange, Kugelknie, breiter Blechfuß"""
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * .055, HIP, 0)), wichtig(k):
            f = HIP; rohr(k, stulpe or c, [(0, .03, 0, .046, .048), (0, -f * .36, .003, .042, .044)], q(12, 7), 1, mt(stulpe or c)); rohr(k, ME3, [(0, -f * .34, .003, .024, .024), (0, -f * .72, 0, .024, .024)], q(9, 6), 1); kugel(k, knie, (0, -f * .4, .012), (.04, .03, .04), q(10, 7)); rohr(k, c, [(0, -f * .6, 0, .036, .038), (0, -f * .85, .002, .044, .05)], q(10, 7), 1); rohr(k, fuss, [(0, -f + .024, -.055, .034, .02), (0, -f + .03, -.02, .044, .03), (0, -f + .028, .05, .05, .028), (0, -f + .02, .1, .03, .016)], q(10, 7), q(2, 1), up=(0, 1, 0))
def kugelschulter(c=ME, c2=ME3): return lambda k, s: wichtig_(k, lambda: (kugel(k, c, (s * .006, .012, 0), (.064, .058, .062), q(12, 8), mt(c)), q(1, 0) and [kugel(k, c2, (s * .05, .03, z), .009, 6) for z in (-.03, 0, .03)]))
def wichtig_(k, f):
    with wichtig(k): f()
def zeigerspiess(L=1.15, tief=.3, c=ME3, band=T):
    """Spieß mit dem großen Zeiger einer Turmuhr als Blatt, darunter ein Zahnrad"""
    def f(k, H):
        b = schaft(k, H, L - .2, tief, HO3, .0135)
        with k.at(tuple(b), 0, 1, .1), wichtig(k): platte(k, c, [(-.012, -.03), (.012, -.03), (.014, .03), (.055, .085), (.016, .13), (.014, .17), (0, .29), (-.014, .17), (-.016, .13), (-.055, .085), (-.014, .03)], .016); zrad(k, (0, -.03, 0), .045, ME2, 8, .024); band and [tuch(k, band, lambda u, v: (-.012 - v * .15, -.06 - u * .11 - .03 * v, -.01 - .03 * S_(v * 5)), 2, q(5, 2))]
    return fest(f)
def zeigersaebel(L=.42, c=0xdfe3e6, w=1.):
    """Klinge in Form eines Uhrzeigers, Zahnrad als Parierscheibe"""
    def f(k, H):
        with k.at(H, 0, 1, .6), k.at((0, 0, 0), PI / 2), wichtig(k): platte(k, c, [(-.024 * w, .03), (.024 * w, .03), (.027 * w, L * .62), (.05 * w, L * .7), (.026 * w, L * .84), (0, L * 1.18), (-.026 * w, L * .84), (-.05 * w, L * .7), (-.027 * w, L * .62)], .018, c2=0xf2f5f8); zrad(k, (0, .02, 0), .046, ME, 8, .016, 0, (PI / 2, 0, 0), None); rohr(k, HO3, [(0, -.06, 0, .014, .014), (0, .03, 0, .014, .014)], 7, 1); kugel(k, ME3, (0, -.07, 0), .02, 8)
    return fest(f)
def radschild(k, H, r=.16, reiter=False, c=T, rand=ME):
    """Zahnradschild: Feld in Spielerfarbe, zwei Zeiger"""
    def z(k): zrad(k, (0, 0, -.022), r * 1.24, rand, 12, .018, 0, (0, 0, 0), None); dreh(k, [ME3, ME3, c, c], [(r, -.02), (r * 1.01, .0), (r * .92, .004), (r * .5, .008), (0, .01)], q(20, 10), mt(c), r=(PI / 2, 0, 0)); platte(k, WE, [(-.012, -.03), (.012, -.03), (.004, r * .72), (-.004, r * .72)], .008, (0, 0, .016), (0, 0, .2)); platte(k, WE, [(-.014, -.03), (.014, -.03), (.004, r * .5), (-.004, r * .5)], .008, (0, 0, .02), (0, 0, -1.2)); kugel(k, ME3, (0, 0, .024), (.022, .022, .014), 8)
    schild(k, (-.1, H[1], H[2]) if reiter else (-.045, H[1], H[2] + .05), 'rund', (r, r), -1.05 if reiter else -.4, -.1, c, ME3, .03, None, z)
def AK(c=ME, c2=KU, h=ME3, auf=ME2, sch=None): return dict(c=c, auf=auf, haut=c2, hand=h, schiene=sch)
# ---------- Fußvolk ----------
def nussknacker(k, stufe=0):
    """Speerträger: Nussknacker im Waffenrock"""
    if not stufe: leib(k, T, 'schlank', WE, ME); [wichtig_(k, lambda y=y: kugel(k, ME3, (0, y, k.R_(y) + .004), .012, 7)) for y in (.3, .345, .39)]; kolbenbeine(k, WE, SW); blechkopf(k, 0xd98a58, 'topf', 'email', 'knacker'); hoherhut(k, T, .15)
    else: leib(k, ME, 'schlank', T, KU); wichtig_(k, lambda: zrad(k, (0, .36, k.R_(.36)), .055, KU, 9, .016, 0, (-.05, 0, 0))); kolbenbeine(k, GR, DU); blechkopf(k, KU, 'topf', 'email', 'knacker'); hoherhut(k, T, .2, ME3, RO)
    schluessel(k); arme(k, 'steht', zeigerspiess(1.12 if not stufe else 1.28), lambda k, H: radschild(k, H, .135), **AK(T if not stufe else ME, WE if not stufe else KU, ME3), beide=lambda k, s: epaulette(k, s, M_GOLD) if not stufe else kugelschulter(ME)(k, s))
def kesselmann(k, stufe=0):
    """Schwertträger: runder Dampfkessel auf Beinen"""
    leib(k, KU if not stufe else GR, 'kessel', T, ME); feuertuer(k, .34) if stufe else wichtig_(k, lambda: zifferblatt(k, (0, .355, k.R_(.35) + .002), .05, -.05)); kolbenbeine(k, GR if not stufe else ME2, HO3 if not stufe else DU); blechkopf(k, ME if not stufe else GR, 'kugel', 'email' if not stufe else 'glut', 'gitter'); deckel(k, T, ME3, .05 if not stufe else .08); schluessel(k, .36, 1.05); stufe and kamin(k)
    arme(k, 'steht', zeigersaebel(.4 if not stufe else .47), lambda k, H: radschild(k, H, .135 if not stufe else .15), **AK(ME if not stufe else GR, KU if not stufe else ME, ME3), beide=kugelschulter(T if stufe else ME))
def fassschuetze(k, stufe=0):
    """Bogenschütze: Holzfass mit Messingreifen"""
    leib(k, HO if not stufe else HO2, 'fass', T, ME); q(1, 0) and [rohr(k, HO3, [(S_(a) * .151, .29, C_(a) * .13, .003, .003), (S_(a) * .145, .42, C_(a) * .125, .003, .003)], 4, 1) for a in [i * TAU / 9 for i in range(9)]]; koecher(k); kolbenbeine(k, HO2, HO3); blechkopf(k, HO if not stufe else ME, 'topf', 'email', 'schnurr' if not stufe else 'gitter'); kegelhut(k, T, .13 if not stufe else .17); stufe and wichtig_(k, lambda: zrad(k, (0, .35, k.R_(.35)), .05, ME, 9, .016, 0, (-.05, 0, 0))); schluessel(k, .34, .85 if not stufe else 1., ME, -.1, -.03); arme(k, 'bogen', pfeil, lambda k, H: bogen(k, H, .38), **AK(T if not stufe else ME, ME, ME3))
def metronom(k):
    """Armbrustschütze: Metronom mit schlagendem Zeiger"""
    with wichtig(k): rohr(k, HO2, [(0, .165, 0, .185, .15), (0, .18, 0, .19, .155), (0, .47, 0, .1, .095), (0, .5, 0, .07, .07)], 4, 1); k.R_ = lambda y: .105 - (y - .18) * .16; platte(k, WE, [(-.062, .22), (.062, .22), (.042, .45), (-.042, .45)], .008, (0, 0, .098 - .0), (-.145, 0, 0)) if False else None
    with k.at((0, .2, .115), 0, 1, -.16), wichtig(k): platte(k, WE, [(-.066, 0), (.066, 0), (.046, .22), (-.046, .22)], .008); [platte(k, SW, [(-.02, 0), (.02, 0), (.02, .006), (-.02, .006)], .004, (0, y, .006)) for y in q((.04, .075, .11, .145, .18), (.06, .12, .18))]; rohr(k, ME, [(0, .0, .012, .006, .006), (.045, .2, .012, .006, .006)], 6, 1); k.beam(T, (.024, .105, .014), (.033, .145, .014), .04, .02, .003, 't')
    with wichtig(k): rohr(k, T, [(0, .165, 0, .2, .165), (0, .2, 0, .196, .16)], 4, 1, 't')
    koecher(k); kolbenbeine(k, GR, HO3); blechkopf(k, ME, 'kasten', 'email', 'gitter'); kegelhut(k, T, .1); schluessel(k, .36, .95); arme(k, 'armbrust', armbrust, None, **AK(ME, KU, ME3))
def standuhr(k):
    """Musketier: Standuhr, Pendel hinter der Tür, Zifferblatt als Gesicht"""
    kasten(k, HO2, .23, .18)
    with k.at((0, 0, .092)), wichtig(k): platte(k, T, [(-.075, .2), (.075, .2), (.075, .44), (-.075, .44)], .01, m='t'); platte(k, SW, [(-.05, .22), (.05, .22), (.05, .42), (-.05, .42)], .014); rohr(k, ME, [(0, .42, .012, .005, .005), (.022, .28, .012, .005, .005)], 5, 1); dreh(k, ME3, [(.026, 0), (.024, .008), (0, .01)], q(10, 7), p=(.024, .27, .01), r=(PI / 2, 0, 0))
    kolbenbeine(k, GR, HO3); blechkopf(k, HO, 'topf', 'email', 'knacker'); deckel(k, T, ME3, .09); schluessel(k); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HO2, M_GOLD, bajonett=True), None, **AK(ME, KU, ME3), beide=kugelschulter(T))
def kreisel(k):
    """Plänkler: Kreisel aus Blech, kippt nie um"""
    with wichtig(k): dreh(k, [ME2, WE, T, T, ME, KU, ME], [(.05, .15), (.085, .18), (.16, .28), (.172, .31), (.165, .33), (.1, .4), (.06, .46), (.045, .5)], q(24, 12), 'v', s=(1, 1, .9)); dreh(k, T, [(.118, .222), (.166, .285), (.177, .31), (.17, .326)], q(24, 12), 't', s=(1, 1, .9)); dreh(k, RO, [(.172, .302), (.182, .306), (.182, .316), (.172, .32)], q(24, 12), s=(1, 1, .9)); k.R_ = lambda y: .12
    pulverhorn(k); kolbenbeine(k, ME2, RO); blechkopf(k, 0x6ba894, 'kugel', 'email', 'schnurr')
    with im_kopf(k), wichtig(k): dreh(k, T, [(.094, .11), (.09, .135), (.06, .165), (0, .178)], q(18, 10), 't'); rohr(k, ME, [(0, .17, 0, .009, .009), (0, .235, 0, .009, .009)], 6, 1); kugel(k, RO, (0, .245, 0), .024, 8)
    schluessel(k, .42, .9); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'buechse', HO2, M_GOLD), None, **AK(ME, KU, ME3))
def rundbombe(k, H, r=.055):
    with wichtig(k): x, y, z = H[0], H[1] + .04, H[2] + .03; kugel(k, DU, (x, y, z), r, q(12, 8)); zrad(k, (x, y, z + r * .85), r * .6, ME, 7, .012); rohr(k, ME, [(x, y + r * .85, z, .02, .02), (x, y + r * 1.25, z, .02, .02)], 7, 1); rohr(k, WE, [(x, y + r * 1.2, z, .007, .007), (x + .02, y + r * 1.7, z, .005, .005)], 5, 1); kugel(k, 0xff8a2a, (x + .022, y + r * 1.8, z), .016, 6, 'g')
def ofenmann(k):
    """Grenadier: gusseiserner Ofen, zündet die Lunten am eigenen Rost"""
    leib(k, DU, 'glocke', T, ME); feuertuer(k, .33, .06); kolbenbeine(k, GR, HO3); blechkopf(k, GR, 'topf', 'glut', 'gitter', ME); trichterhut(k, ME); schluessel(k, .35); kamin(k, (-.07, .45, -.07), .2, .024); arme(k, 'wurf', rundbombe, None, **AK(T, ME, KU), beide=kugelschulter(ME))
def zylindermann(k):
    """Kanonier mit Donnerbüchse: Kolbenzylinder mit Rohren am Leib"""
    leib(k, ME, 'schlank', T, KU)
    with wichtig(k): [rohr(k, KU, [(e * .06, .2, .1, .014, .014), (e * .075, .3, .115, .014, .014), (e * .05, .4, .115, .014, .014), (e * .02, .43, .1, .014, .014)], q(8, 5), q(2, 1)) for e in (1, -1)]; zifferblatt(k, (0, .33, k.R_(.33) + .004), .036, -.05)
    patronengurt(k, 1, HO3); kolbenbeine(k, GR, DU); blechkopf(k, KU, 'kessel', 'brille', 'schnurr'); trichterhut(k, GR); schluessel(k); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'donner', HO2, M_GOLD), None, **AK(T, KU, ME3))
def palastwache(k):
    """Garde: hoher Nussknacker mit weißem Rock und Bärenmütze aus Messinglamellen"""
    leib(k, WE, 'schlank', T, ME); [wichtig_(k, lambda y=y, e=e: kugel(k, ME3, (e * .035, y, k.R_(y) + .002), .011, 7)) for y in (.3, .345, .39) for e in (1, -1)]; kolbenbeine(k, T, SW, ME, T); blechkopf(k, 0xd98a58, 'topf', 'email', 'knacker'); hoherhut(k, SW, .22, ME3, T); schluessel(k, .38, 1.05, ME3); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HO3, M_GOLD, bajonett=True), None, **AK(WE, ME, ME3, T), beide=lambda k, s: epaulette(k, s, M_GOLD))
def trommelmann(k):
    """Schnellfeuerschütze: Patronentrommel als Leib"""
    leib(k, GR, 'fass', T, ME); wichtig_(k, lambda: [rohr(k, ME3, [(S_(a) * .152, .3, C_(a) * .132, .013, .013), (S_(a) * .148, .4, C_(a) * .127, .013, .013), (S_(a) * .14, .425, C_(a) * .12, .003, .003)], q(7, 5), 1) for a in [i * TAU / q(11, 7) for i in range(q(11, 7))]]); kolbenbeine(k, ME2, DU); blechkopf(k, ME, 'topf', 'glut', 'gitter'); deckel(k, T, KU, .03); schluessel(k, .4); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HO2, M_GOLD), None, **AK(ME, GR, ME3), beide=kugelschulter(T))
def pulverheizer(k): leib(k, KU2, 'kugel', T, ME); kolbenbeine(k, GR, HO3); blechkopf(k, KU, 'kugel', 'glut', 'gitter'); deckel(k, GR, RO, .03); schluessel(k, .4, 1.05); arme(k, 'fass', None, None, **AK(GR, ME, KU3)); pulverfass(k, c=HO2, band=T)
def geselle(k, stufe=0):
    """Arbeiter: schlichter Blechgeselle mit Schürze und Ölkanne, später mit Grubenlampe"""
    leib(k, ME2 if not stufe else ME, 'schlank', T, KU); schuerze(k, HO3, .085, .1, .22, .13); kolbenbeine(k, GR, HO3); blechkopf(k, KU if not stufe else ME, 'topf' if stufe else 'kessel', 'email', 'schnurr' if stufe else 'gitter'); deckel(k, T, None or ME3, .02) if not stufe else (deckel(k, T, ME3, .04), lampe(k)); schluessel(k, .38, .9); arme(k, 'haengt', None, None, **AK(ME, KU, ME3), beide=kugelschulter(T if stufe else ME))
def lampe(k):
    with im_kopf(k), wichtig(k): dreh(k, [ME, ME3, GLU], [(.024, 0), (.026, .025), (.019, .026), (0, .03)], q(10, 7), p=(0, .15, .078), r=(PI / 2 - .2, 0, 0)); kugel(k, 0xf0a020, (0, .145, .104), (.016, .016, .006), 7, 'g')
def teekanne(k):
    """Heiler: bauchige Ölkanne mit Tülle und Henkel"""
    leib(k, WE, 'kugel', T, ME)
    with wichtig(k): platte(k, T, [(-.014, -.045), (.014, -.045), (.014, -.014), (.045, -.014), (.045, .014), (.014, .014), (.014, .045), (-.014, .045), (-.014, .014), (-.045, .014), (-.045, -.014), (-.014, -.014)], .012, (0, .35, k.R_(.35)), (-.1, 0, 0), m='t')
    kolbenbeine(k, ME2, HO3); blechkopf(k, WE, 'kugel', 'email', 'schnurr', ME); deckel(k, T, ME3, .05); schluessel(k, .4, .95)
    def stab(k, H):
        b = schaft(k, H, .74, .24, HO3, .0145, .3)
        with k.at(tuple(b), 0, 1, .2), wichtig(k): ring_(k, ME, (0, .07, 0), .068, .012, (1, 0, 0), (0, 1, 0)); zrad(k, (0, .07, -.008), .046, PA, 8, .016); rohr(k, ME, [(0, -.02, 0, .02, .02), (0, .01, 0, .014, .014)], 7, 1)
    def kanne(k, H):
        with wichtig(k): x, y, z = H; dreh(k, [ME, ME, ME2, ME], [(.05, -.11), (.052, -.05), (.016, -.02), (.013, .005)], q(12, 7), p=(x, y, z + .02)); rohr(k, ME3, [(x, y - .05, z + .05, .009, .009), (x, y + .02, z + .14, .004, .004)], 6, 1)
    arme(k, 'locker', stab, kanne, **AK(WE, ME, KU, T))
def uhrkopf(k):
    """Fahnenträger: eine ganze Taschenuhr als Kopf"""
    leib(k, T, 'schlank', ME, ME); wichtig_(k, lambda: zrad(k, (0, .35, k.R_(.35)), .05, ME3, 9, .016, 0, (-.05, 0, 0))); kolbenbeine(k, WE, SW); schluessel(k, .36)
    with im_kopf(k): zifferblatt(k, (0, .1, .035), .098); wichtig_(k, lambda: (dreh(k, ME, [(.112, -.04), (.118, -.03), (.118, .03), (.112, .04)], q(20, 11), p=(0, .1, 0), r=(PI / 2, 0, 0)), dreh(k, ME2, [(0, 0), (.1, .005), (.114, .025)][::-1], q(20, 11), p=(0, .1, -.032), r=(-PI / 2, 0, 0)), rohr(k, ME, [(0, .21, 0, .018, .018), (0, .24, 0, .026, .026)], 8, 1), ring_(k, ME3, (0, .27, 0), .028, .008, (1, 0, 0), (0, 1, 0))))
    arme(k, 'steht', lambda k, H: banner(k, H, 'quer', .46, .44, lambda k: z_zahnrad(k, .15, WE), lambda k: zrad(k, (0, .05, -.006), .05, ME, 8, .016), T, ME), None, **AK(T, WE, ME3), beide=lambda k, s: epaulette(k, s, M_GOLD))
def federspringer(k):
    """Federspringer: Beine und Hals sind Spiralfedern, Narrenkappe mit Schellen"""
    leib(k, T, 'schlank', RO, ME); N, W = q(20, 12), 3
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * .058, HIP, 0)), wichtig(k): rohr(k, ME, [(0, .03, 0, .046, .046), (0, -.02, 0, .046, .046)], q(10, 7), 1); rohr(k, GR, [(S_(j / N * W * TAU) * .034, -.02 - (HIP - .06) * j / N, C_(j / N * W * TAU) * .034, .0105, .0105) for j in range(N + 1)], q(5, 4), 1); rohr(k, KU, [(0, -HIP + .045, 0, .045, .045), (0, -HIP + .025, 0, .05, .05)], q(10, 7), 1); rohr(k, RO, [(0, -HIP + .02, -.05, .034, .018), (0, -HIP + .024, .04, .046, .024), (0, -HIP + .03, .11, .024, .016), (0, -HIP + .07, .14, .01, .01)], q(9, 6), q(2, 1), 'v', up=(0, 1, 0))
    blechkopf(k, ME, 'topf', 'email', 'knacker')
    with im_kopf(k), wichtig(k):
        for e, c in ((1, T), (-1, RO)): rohr(k, c, [(e * .015, .12, 0, .088, .09), (e * .07, .2, -.01, .06, .055), (e * .15, .225, -.015, .038, .035), (e * .205, .15, -.015, .012, .012)], q(10, 7), q(3, 1), mt(c), up=(0, 0, 1)); kugel(k, ME3, (e * .208, .13, -.015), .022, 8)
        dreh(k, ME, [(.084, .115), (.094, .118), (.094, .132), (.084, .136)], q(18, 10))
    schluessel(k, .36, 1.); [wichtig_(k, lambda e=e, c=c: tuch(k, c, lambda u, v: (e * (.03 + .05 * u + .05 * v), .46 - .16 * v, -.11 - .16 * v + .02 * S_(v * 6)), 2, q(5, 2))) for e, c in ((1, RO), (-1, T))]; arme(k, 'steht', zeigersaebel(.36, 0xe6e8ea, 1.1), None, **AK(T, RO, ME3), beide=kugelschulter(ME))
def mechanikus(k):
    """Mechanikus: schwerer Werkstattmeister mit Lupenbrille, Maulschlüssel, Werkzeugkasten auf dem Rücken"""
    leib(k, ME, 'kugel', T, KU); schuerze(k, HO3, .1, .09, .235, .15); wichtig_(k, lambda: zrad(k, (.06, .4, k.R_(.4) * .96), .032, GR, 7, .014)); kolbenbeine(k, GR, HO3); blechkopf(k, KU, 'kessel', 'brille', 'schnurr'); deckel(k, T, ME3, .03); lampe(k)
    with wichtig(k): k.beam(HO2, (0, .28, -.2), (0, .41, -.2), .21, .12, .006); [k.beam(ME, (x, .275, -.2), (x, .415, -.2), .022, .128, .002) for x in (-.07, .07)]; k.beam(RO, (-.11, .42, -.2), (.11, .42, -.2), .024, .126, .004); rohr(k, GR, [(-.07, .42, -.22, .011, .011), (-.1, .56, -.235, .011, .011)], 6, 1); k.beam(GR, (-.135, .565, -.235), (-.065, .575, -.235), .04, .04, .003); [ring_(k, ME, (.07 + e * .032, .5, -.235), .028, .01, (1, 0, 0), (0, 1, 0), q(10, 7)) for e in (1, -1)]; rohr(k, ME2, [(.07, .42, -.22, .01, .01), (.07, .49, -.235, .01, .01)], 6, 1)
    def schraub(k, H):
        L = .36
        with k.at(H, 0, 1, .42), wichtig(k): k.beam(0xaab2ba, (0, -.12, 0), (0, L, 0), .032, .04, .004); platte(k, 0xaab2ba, [(-.03, L - .02), (.03, L - .02), (.085, L + .045), (.092, L + .12), (.05, L + .165), (.034, L + .15), (.036, L + .085), (0, L + .06), (-.036, L + .085), (-.034, L + .15), (-.05, L + .165), (-.092, L + .12), (-.085, L + .045)], .034); k.beam(T, (0, L * .45, 0), (0, L * .68, 0), .04, .048, .004, 't'); ring_(k, 0xaab2ba, (0, -.15, 0), .036, .013, (1, 0, 0), (0, 1, 0), q(10, 7))
    arme(k, 'steht', fest(schraub), lambda k, H: wichtig_(k, lambda: (dreh(k, [T, T, ME, ME], [(.05, -.13), (.052, -.07), (.016, -.03), (.013, 0)], q(12, 7), 't', p=(H[0], H[1], H[2] + .03)), rohr(k, ME3, [(H[0], H[1] - .06, H[2] + .06, .01, .01), (H[0], H[1] + .02, H[2] + .16, .004, .004)], 6, 1))), **AK(ME, KU, ME3), beide=kugelschulter(T, ME3))
# ---------- Reiter ----------
def blechross(k, c=ME, c2=KU, m=HO3, d=T, sch=True):
    """Blechpferd: Räder an Bug und Kruppe, Nieten, Schlüssel an der Flanke"""
    pferd(k, c, m); decke(k, d, ME3, .2); brustgurt(k, HO3, M_GOLD); sattel(k, HO3)
    with wichtig(k):
        for e in (1, -1): zrad(k, (e * .125, .47, -.235), .075, c2, 9, .02, 0, (0, e * PI / 2, 0)); zrad(k, (e * .12, .46, .235), .058, GR, 8, .02, .2, (0, e * PI / 2, 0))
        sch and [ring_(k, ME3, (e * .038, .69, -.34), .034, .012, (1, 0, 0), (0, .8, -.6), q(10, 7)) for e in (1, -1)] and rohr(k, ME2, [(0, .6, -.28, .016, .016), (0, .66, -.325, .014, .014)], 6, 1)
def reiter(k, stufe=0):
    blechross(k, 0xc08c3e if not stufe else GR, KU if not stufe else ME, HO3 if not stufe else ME2); reitbeine(k, GR, DU, GR); stufe and rossstirn(k, M_GOLD)
    with sitz(k): leib(k, T if not stufe else KU, 'schlank', ME if not stufe else T, ME); wichtig_(k, lambda: zrad(k, (0, .36, k.R_(.36)), .045, ME3, 8, .016, 0, (-.05, 0, 0))); schluessel(k); blechkopf(k, KU if not stufe else ME, 'topf', 'email', 'knacker' if not stufe else 'gitter'); hoherhut(k, T, .13, ME) if not stufe else kegelhut(k, T, .2)
    arme_reiter(k, 'reiter', zeigerspiess(1.25 if not stufe else 1.4, .34), lambda k, H: radschild(k, H, .125, True), **AK(ME, KU if not stufe else GR, ME3), beide=kugelschulter(T if stufe else ME))
def dampfritter(k):
    """Ritter: Ross und Reiter in vollem Messing, Schornsteine im Rücken"""
    pferd(k, ME, KU2, True); schabracke(k, T, ME3); rossstirn(k, M_KUPFER); sattel(k, HO3); reitbeine(k, ME, ME2, ME); wichtig_(k, lambda: [zrad(k, (e * .165, .5, -.24), .07, KU, 9, .02, 0, (0, e * PI / 2, 0)) for e in (1, -1)])
    with sitz(k): leib(k, ME, 'kessel', T, KU); feuertuer(k, .35, .045); blechkopf(k, ME, 'kugel', 'glut', 'gitter', KU); deckel(k, ME, T if False else KU, .05); wichtig_(k, lambda: busch_(k)); [kamin(k, (e * .07, .47, -.08), .14, .02) for e in (1, -1)]
    arme_reiter(k, 'reiter', fest(lambda k, H: (stange(k, H, 'lang', 1.42, .36, ME3, HO3), wimpel(k, schaft(k, H, 1.28, .2, HO3)), wichtig_(k, lambda: zrad(k, (H[0], H[1] + .1, H[2] + .01), .055, KU, 8, .02, 0, (PI / 2, 0, 0), None)))), lambda k, H: radschild(k, H, .14, True), **AK(ME, GR, ME3, KU), beide=kugelschulter(T, ME3))
def busch_(k):
    with im_kopf(k): rohr(k, T, [(0, .18, .06, .012, .012), (0, .25, .02, .024, .028), (0, .25, -.06, .024, .028), (0, .18, -.12, .01, .012)], q(9, 6), q(3, 1), 't', up=(0, 1, 0))
def signalreiter(k):
    """Kundschafter: Laternenkopf, Fernrohr"""
    blechross(k, KU, ME, HO3, WE); satteltaschen(k, HO3, T); reitbeine(k, ME2, HO3, ME2)
    with sitz(k):
        leib(k, T, 'schlank', ME, ME); schluessel(k)
        with im_kopf(k), wichtig(k): dreh(k, [ME2, ME, GLU, GLU, ME, ME], [(.05, -.01), (.085, .0), (.08, .02), (.082, .07), (.08, .125), (.09, .135), (.07, .15)], q(8, 8), 'v'); dreh(k, 0xe88a10, [(.083, .024), (.085, .07), (.083, .122)], 8, 'g'); [rohr(k, ME2, [(S_(a) * .088, .01, C_(a) * .088, .007, .007), (S_(a) * .088, .13, C_(a) * .088, .007, .007)], 4, 1) for a in [i * TAU / 8 for i in range(8)]]; [kugel(k, SW, (e * .032, .08, .083), (.013, .017, .008), 8) for e in (1, -1)]; dreh(k, T, [(.11, .13), (.1, .145), (.04, .195), (0, .205)], q(16, 9), 't'); ring_(k, ME3, (0, .225, 0), .022, .007, (1, 0, 0), (0, 1, 0), q(10, 7))
    def glas(k, H):
        with wichtig(k): rohr(k, KU, [(H[0], H[1] - .03, H[2] - .04, .018, .018), (H[0], H[1] + .03, H[2] + .07, .018, .018)], 8, 1); rohr(k, ME3, [(H[0], H[1] + .03, H[2] + .07, .025, .025), (H[0], H[1] + .09, H[2] + .18, .03, .03)], 9, 1)
    arme_reiter(k, 'zuegel', glas, None, **AK(ME, KU, ME3))
def dragoner(k):
    blechross(k, ME2, PA, SW); holster(k); reitbeine(k, WE, SW, None)
    with sitz(k): leib(k, T, 'schlank', WE, ME); wichtig_(k, lambda: [kugel(k, ME3, (e * .04, y, k.R_(y) + .002), .011, 7) for y in (.32, .38) for e in (1, -1)]); schluessel(k); blechkopf(k, ME, 'kessel', 'email', 'schnurr'); schlapphut(k, 0x3a4048, ME, T)
    arme_reiter(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner', HO2, M_GOLD), None, **AK(T, WE, ME3), beide=lambda k, s: epaulette(k, s, M_GOLD, False))
def dampfkuerassier(k):
    """Kürassier auf dem Dampfross: Kesselross in Stahl mit zwei Schloten"""
    blechross(k, GR, ME, RO, T, False); rossstirn(k, M_KUPFER); reitbeine(k, DU, SW, DU); [kamin(k, (e * .055, .62, -.3), .13, .024) for e in (1, -1)]
    with sitz(k): leib(k, GR, 'kessel', T, ME); wichtig_(k, lambda: zifferblatt(k, (0, .36, k.R_(.36) + .002), .042, -.05)); schluessel(k, .38, 1.05); blechkopf(k, GR, 'topf', 'glut', 'knacker', ME); hoherhut(k, SW, .17, ME, T)
    arme_reiter(k, 'zuegel', zeigersaebel(.5, 0xe2e4e6, 1.1), None, **AK(T, GR, ME3, ME), beide=kugelschulter(ME))
# ---------- Koloss ----------
def koloss(k):
    """Koloss: Kesselleib mit offener Brust voller Zahnräder, Schlote im Nacken, Fäuste wie Ambosse"""
    nah = bool(q(1, 0)); N = q(28, 14)
    with wichtig(k):
        P = [(.16, .74), (.3, .78), (.37, .92), (.43, 1.14), (.44, 1.34), (.4, 1.52), (.27, 1.66), (.17, 1.7)]; dreh(k, [KU, KU, ME, ME, ME, KU, ME2], P, N, s=(1, 1, .8), g=(.82, 1.12)); [dreh(k, c, [(r, y), (r + .018, y + .008), (r + .018, y + .05), (r, y + .058)], N, mt(c), s=(1, 1, .8)) for r, y, c in ((.345, .85, T), (.395, 1.52, ME3))]
        nah and [kugel(k, ME3, (S_(a) * .415, 1.549, C_(a) * .415 * .8), .018, 6) for a in [i * TAU / 16 for i in range(16)]]
        with k.at((0, 1.24, .33), 0, 1, -.04):
            dreh(k, [ME2, ME3, ME, SW], [(.235, -.04), (.245, .03), (.2, .05), (.19, .02), (0, .012)], q(24, 14), r=(PI / 2, 0, 0)); zrad(k, (-.065, .045, .02), .105, ME3, 11, .03); zrad(k, (.085, -.015, .035), .085, KU3, 9, .03, .2); zrad(k, (-.04, -.1, .035), .07, 0xaab2ba, 8, .03); nah and zrad(k, (.06, .12, .02), .05, GR, 7, .03)
        platte(k, T, [(-.1, 0), (.1, 0), (.12, -.34), (0, -.42), (-.12, -.34)][::-1], .02, (0, .86, .29), (-.08, 0, 0), m='t')
        with k.at((0, .66, .33), 0, 1, -.08): z_zahnrad(k, .085, WE)
        rohr(k, ME2, [(0, 1.68, 0, .15, .14), (0, 1.76, .01, .14, .13)], q(16, 9), 1)
        with k.at((0, 1.76, .02), 0, 1, -.2):
            dreh(k, [KU, ME, ME, ME, ME], [(.13, -.03), (.165, .0), (.172, .08), (.16, .17), (.1, .24), (0, .262)], q(22, 12)); dreh(k, KU, [(.17, .135), (.184, .14), (.184, .165), (.168, .17)], q(22, 12))
            for e in (1, -1): dreh(k, [ME3, ME3, GLU], [(.05, 0), (.052, .03), (.036, .032), (0, .036)], q(14, 9), p=(e * .067, .105, .145), r=(PI / 2, e * .25, 0)); kugel(k, GLU, (e * .072, .105, .174), (.03, .03, .012), 9, 'g')
            platte(k, SW, [(-.07, .0), (.07, .0), (.07, .05), (-.07, .05)], .02, (0, 0, .165)); [platte(k, ME3, [(-.006, 0), (.006, 0), (.006, .05), (-.006, .05)], .012, (x, 0, .176)) for x in q((-.045, -.015, .015, .045), (-.025, .025))]; rohr(k, T, [(0, .24, .1, .02, .02), (0, .33, .03, .035, .045), (0, .32, -.08, .035, .045), (0, .2, -.17, .015, .02)], q(10, 7), q(3, 1), 't', up=(0, 1, 0))
        for e in (1, -1): rohr(k, GR, [(e * .2, 1.5, -.24, .055, .055), (e * .2, 1.94, -.27, .05, .05)], q(12, 7), 1); rohr(k, ME, [(e * .2, 1.92, -.27, .066, .066), (e * .2, 2.0, -.275, .082, .082)], q(12, 7), 1); kugel(k, SW, (e * .2, 2.0, -.275), (.06, .008, .06), 7); rohr(k, KU, [(e * .2, 1.3, -.32, .035, .035), (e * .34, 1.2, -.24, .035, .035), (e * .36, 1.0, -.1, .035, .035)], q(8, 5), q(2, 1))
        rohr(k, ME2, [(0, 1.25, -.3, .05, .05), (0, 1.29, -.58, .042, .042)], q(10, 7), 1); [ring_(k, ME, (e * .1, 1.34, -.64), .085, .032, (1, 0, 0), (0, .8, -.6)) for e in (1, -1)]
    k.mark('smoke', (.2, 2.04, -.275))
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * .2, .78, 0)), wichtig(k): kugel(k, ME2, (0, 0, 0), (.12, .11, .12), q(14, 9)); rohr(k, KU, [(0, .0, 0, .1, .1), (s * .01, -.28, .01, .11, .11)], q(14, 8), 1); rohr(k, ME3, [(s * .01, -.26, .01, .06, .06), (s * .01, -.48, 0, .06, .06)], q(10, 7), 1); kugel(k, ME, (s * .01, -.33, .05), (.085, .08, .08), q(12, 8)); rohr(k, KU, [(s * .01, -.42, 0, .1, .1), (s * .015, -.64, 0, .135, .15)], q(14, 8), 1); rohr(k, T, [(s * .012, -.46, 0, .112, .116), (s * .012, -.51, 0, .12, .126)], q(14, 8), 1, 't'); rohr(k, GR, [(s * .015, -.71, -.14, .11, .05), (s * .015, -.7, .0, .135, .08), (s * .02, -.72, .17, .14, .06), (s * .02, -.74, .25, .1, .035)], q(12, 8), q(2, 1), up=(0, 1, 0)); nah and [kugel(k, ME3, (s * .02 + x, -.69, .2), .018, 6) for x in (-.07, 0, .07)]
    for s, n in ((1, 'armR'), (-1, 'armL')):
        with k.part(n, (s * .5, 1.46, 0)), wichtig(k):
            kugel(k, T, (0, .03, 0), (.17, .15, .17), q(18, 10), 't'); dreh(k, ME, [(.155, -.02), (.178, -.015), (.178, .015), (.155, .02)], q(18, 10)); rohr(k, ME2, [(0, -.06, 0, .085, .085), (s * .03, -.3, .02, .08, .08)], q(12, 7), 1); kugel(k, ME, (s * .03, -.33, .02), (.1, .1, .1), q(12, 8)); rohr(k, KU, [(s * .03, -.38, .03, .1, .1), (s * .02, -.68, .1, .135, .135)], q(14, 8), 1); rohr(k, ME3, [(s * .02, -.66, .095, .145, .145), (s * .018, -.7, .105, .145, .145)], q(14, 8), 1); zrad(k, (s * .135, -.52, .065), .07, ME3, 8, .024, 0, (0, s * PI / 2, 0)); rohr(k, GR, [(s * .015, -.69, .11, .1, .1), (s * .013, -.74, .12, .135, .125), (s * .01, -.9, .15, .13, .12), (s * .01, -.94, .155, .09, .09)], q(12, 6), 1); [rohr(k, ME, [(s * .01 + x, -.82, .245, .024, .03), (s * .01 + x, -.95, .225, .024, .03)], q(7, 4), 1) for x in q((-.075, -.025, .025, .075), (-.06, 0, .06))]; rohr(k, ME, [(-s * .1, -.76, .18, .035, .035), (-s * .09, -.88, .22, .03, .03)], q(8, 6), 1)
FIG = {n: mager(f) for n, f in volk(('u_f52',), u_f52=koloss, u_sp52a_v52=federspringer, u_sp52b_v52=mechanikus, u_spear_f52=nussknacker, u_spear_f52_1=lambda k: nussknacker(k, 1), u_sword_f52=kesselmann, u_sword_f52_1=lambda k: kesselmann(k, 1), u_archer_f52=fassschuetze, u_archer_f52_1=lambda k: fassschuetze(k, 1), u_xbow_v52=metronom, u_musk_v52=standuhr, u_skirm_v52=kreisel, u_gren_v52=ofenmann, u_gunner_f52=zylindermann, u_guard_v52=palastwache, u_rep_f52=trommelmann, u_keg_f52=pulverheizer, u_worker_f52=geselle, u_worker_f52_1=lambda k: geselle(k, 1),
    u_rider_f52=reiter, u_rider_f52_1=lambda k: reiter(k, 1), u_knight_f52=dampfritter, u_scout_f52=signalreiter, u_drag_f52=dragoner, u_cuir_v52=dampfkuerassier, u_banner_f52=uhrkopf, u_healer_f52=teekanne).items()}
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(52, FIG)
