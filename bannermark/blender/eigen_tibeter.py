# Eigene Truppen und Spezialeinheiten von Volk 66 Tibeter (Gruppe v66): xbow Hornbogner aus Ladakh · musk Büchsenmann von Gyantse · guard Wache des Kaisers mit hohem Turban und Bajonett · skirm Jäger vom Changtang ·
# gren Steinlawinenwerfer · cuir Reiter mit Spiegelbrust · u_sp66a Yakreiter (zwei Mann: vorn Lenker mit Speer, hinten Bogenschütze) · u_sp66b Langhornbläser
from eigen import *
import volk_tibeter as P
from volk_tibeter import V66 as v, HT, HA66, GRAU, WO, WO2, FUX, FUX2, YAK, YAK2, LAM, KOR, TUE, SAF, DU, DU2, LED, LED2, HO, GO, EI, EI2, EI3, WEI, BUNT, G66, AR, LA, bn, bs, zi
from neuvolk import sparsam
from schlank import stange, schlauch, kiste, perle, arm_s, rlegs_s
ALL = {}
def n66(einheit, rolle, von=None, **feld): ALL[f'u_{einheit}_v66'] = U(sparsam(figur(Neu(v, von, **feld), rolle), [G66, globals()]))
n66('xbow', 'archer', {'*': 'xbow'}, rumpf=lambda k: (P.chuba(k, T, 1.04, True, LAM, KOR, TUE), P.kette(k, 1.03)), kopf=lambda k: (P.kopf66(k, 'd', HA66), P.lat(k, [(.1, .545), (.108, .58), (.112, .7), (.1, .72), (0, .7)], [LAM, T, T, SAF], 8, (0, 0, -.006), PI / 8, m=None), [k.add([(e * .1, .56, .03), (e * .13, .68, .05), (e * .14, .67, -.04), (e * .108, .56, -.05)], [(0, 1, 2, 3), (3, 2, 1, 0)], LAM) for e in (1, -1)]), arm=AR(TUE, 'd', 1.03, T, LAM), bein=bs(DU2, WO2, TUE), bogen=dict(L=.292, wood=0x2f2826, rec=True, tip=LAM), ruecken=lambda k: P.koecher(k, 5, LED2))
n66('musk', 'musk', None, rumpf=lambda k: (P.chuba(k, T, 1.05, True, FUX, SAF, WO), P.bandelier(k, 4)), kopf=lambda k: P.pelzmuetze(k, 'c', FUX, T, HA66, 1.04), arm=AR(WO, 'c', 1.04, T, FUX), bein=bs(DU, LED2, KOR), gewehr=dict(L=.84, r=.014), ruecken=lambda k: k.box(LED2, (0, .2, -.13), (.13, .1, .05), b=0))
n66('guard', 'musk', None, rumpf=lambda k: (P.lamellen(k, 1.06, T, GO, EI2, True, 1, KOR), schulter(k, T, w=1.04)), kopf=lambda k: P.turban66(k, 'a', T, SAF, .26), arm=LA(T, 'a', 1.05, GO), bein=bs(DU, LED2, SAF), gewehr=dict(L=.7, r=.016, bay=True, gabel=False, lunte=False), ruecken=lambda k: P.wimpel66(k, 2, .42, (T, SAF)))
n66('skirm', 'skirm', None, rumpf=lambda k: (P.chuba(k, LAM, 1.05, False, YAK2, T, KOR), P.bandelier(k, 4)), kopf=lambda k: P.filzhut(k, 'd', YAK2, T, GRAU, .165, True), arm=AR(T, 'd', 1.02, LAM, YAK2), bein=bn(YAK2, 'd', LED, 1.02, WO2), gewehr=dict(L=.94, r=.0135, lunte=False), ruecken=lambda k: ruecklast(k, T, (.15, .09, .06), .26))
n66('gren', 'gren', None, bombe=lambda k, H: P.steintopf(k, H, 1.2), rumpf=lambda k: (P.lamellen(k, 1.07, T, EI2, LED, reihen=1, gurt=SAF), schuerze(k, LED, .12, .16, .09, .135), strap(k, 1, LED2, .03, f=1.1, o=.012)), kopf=lambda k: P.helm66(k, 'b', EI2, GO, T, .13, bart=HA66), arm=AR(SAF, 'b', 1.06, None), bein=bs(DU2, LED2, SAF), ruecken=lambda k: (k.box(LED, (0, .2, -.135), (.19, .17, .08), b=0), [k.ball(c, (x, .39, -.14 + z), .045, 0, .15) for x, z, c in ((-.045, 0, 0x9a958c), (.045, .005, 0x7f7a72), (0, -.02, 0xaaa59a))]))
def spiegel(k, r=.062, y=.32, z=.108):
    """Polierte runde Eisenplatte auf der Brust, vier Riemen"""
    lat(k, [(r * 1.2, 0), (r * 1.15, .012), (r * .8, .016), (r * .5, .024), (0, .028)], [GO, GO, EI3, 0xe6ecf0], 10, (0, y, z), rx=PI / 2, cap=False)
n66('cuir', 'knight', {'*': 'knight'}, rumpf=lambda k: (P.lamellen(k, 1.09, T, EI3, EI2, reihen=1, gurt=KOR), schulter(k, GO, w=1.05), [strap(k, e, LED2, .024, f=1.1, o=.01, back=False) for e in (1, -1)], spiegel(k)), kopf=lambda k: P.helm66(k, 'c', EI3, GO, LAM, .22), arm=LA(T, 'c', 1.07, EI3), schild=lambda k, p, ry: P.flechtschild(k, p, ry, .14, (GO, T, SAF, T)), lanze=lambda k, H: P.schwert66(k, H, 1.3), ruecken=lambda k: P.wimpel66(k, 3, .46, (T, WO, T), 1.1), ross=lambda k: (P.pony66(k, 0xe0d4c0, 0x8a7a68, decke_=False), P.decke(k, P.LANG, .23, T, GO, None), P.brust(k, T, .23, .315), P.rosskopf(k, T, T, LAM))[0], sitz=(EI2, LED2))
# ---------- Yakreiter ----------
def yakleib(k, c=0x4a3730, c2=0x6e5548, c3=0x33261f):
    """Zottiger Yak: Buckel über den Schultern, Fell ringsum fast bis zum Boden, buschiger Schweif; Teile leg0–leg3, head"""
    for i, (x, z) in enumerate(((.12, .24), (-.12, .24), (.12, -.36), (-.12, -.36))):
        with k.part(f'leg{i}', (x, .34, z)): stange(k, c, (0, .04, 0), (0, -.18, 0), .075, 5, .75); stange(k, c2, (0, -.17, 0), (0, -.28, 0), .058, 5, 1.25); P.lat(k, [(.066, -.34), (.054, -.27)], 0x1c1614, 5, cap=True)
    loft(k, c, [(0, .53, -.6, .1, .13), (0, .52, -.5, .19, .2), (0, .52, -.18, .215, .21), (0, .57, .12, .21, .27), (0, .58, .26, .17, .26), (0, .54, .4, .09, .15)], 8, jit=.07)
    n = 18; A = [i / n * TAU for i in range(n)]; f = lambda a, r, y, rz, zz=0.: (math.sin(a) * r, y, -.09 + zz + math.cos(a) * rz)
    R = [[f(a, .2, .53, .47) for a in A], [f(a, .268, .33, .53) for a in A], [f(a, .25 + .045 * (i % 2), .05 + .13 * (i % 2), .505 + .045 * (i % 2)) for i, a in enumerate(A)]]
    for j in (0, 1):
        for i in range(n): q = (i + 1) % n; two(k, [R[j][i], R[j][q], R[j + 1][q], R[j + 1][i]], [(3, 2, 1, 0)], ((c2, c3) if i % 4 < 2 else (c, c3))[i % 2] if j else (c, c2, tint(c, 1.15))[i % 3])
    schlauch(k, [c, c2, 0xd8cbb8], [(0, .66, -.62), (0, .58, -.74), (0, .34, -.78), (0, .15, -.74)], [.035, .06, .085, .03], 5, ende=True)
    with k.part('head', (0, .58, .34)):
        stange(k, c, (0, .0, -.06), (0, -.05, .16), .165, 7, .8); loft(k, c2, [(0, -.0, .1, .11, .13), (0, -.05, .22, .095, .105), (0, -.15, .36, .062, .066)], 7); k.ball(0xb9a898, (0, -.165, .375), (.058, .045, .035), 0, 0, (0, 0, 0)); [k.ball(0x120d0c, (e * .088, -.01, .235), (.012, .016, .018), 0) for e in (1, -1)]; [k.ball(0x2a1c1a, (e * .025, -.16, .405), (.009, .009, .006), 0) for e in (1, -1)]
        for e in (1, -1): schlauch(k, [0x8f7f6c, 0xe2d6bc, 0xf0e8d4, 0x3a302a], [(e * .06, .08, .15), (e * .2, .1, .17), (e * .32, .19, .19), (e * .33, .33, .15), (e * .27, .43, .1)], [.042, .038, .03, .02, .004], 5); two(k, [(e * .1, .04, .13), (e * .22, .0, .1), (e * .19, -.06, .11), (e * .1, -.03, .13)], [(0, 1, 2, 3)], c)
        [k.cone(q, (x, .11, z), r, -l, 4, (rx, 0, 0)) for q, x, z, r, l, rx in ((c3, 0, .215, .06, .15, -.5), (c, .045, .2, .04, .12, -.45), (c, -.045, .2, .04, .12, -.45))]; [k.cone((c, c3)[i % 2], (x, -.12, z), .06, -h, 4) for i, (x, z, h) in enumerate(((0, .2, .2), (.06, .1, .26), (-.06, .1, .26)))]
        P.lat(k, [(.083, 0), (.081, .028)], T, 7, (0, -.085, .275), rx=PI / 2 + .55, cap=False, m='t'); k.cone(KOR, (0, -.2, .1), .05, -.17, 5); perle(k, GO, (0, -.19, .11), .03)
def u_sp66a(k):
    yakleib(k); sy = .515
    P.decke(k, [(-.53, .19, .755), (-.2, .215, .755), (.1, .215, .85)], .4, T, SAF, KOR); P.decke(k, [(-.5, .165, .775), (-.22, .17, .775)], .56, WO, T)
    def sitz(z, leg, boot, dy=0.):
        with k.at((0, sy + dy, z), 0, (1.65, 1, 1)): rlegs_s(k, leg, boot)
    # vorn der Lenker mit Speer und Zügel, fest im Rumpf
    zv, dv = .06, .06; sitz(zv, DU2, WO2, dv)
    with k.at((0, sy + dv, zv)):
        P.chuba(k, T, 1.03, False, FUX, KOR, WO, False); P.pelzmuetze(k, 'b', FUX, T, HA66)
        with k.at((SX, SHO, 0)): H = arm_s(k, 1, T, 't', HT['b']); P.speer66(k, H, 1.1, 1.15, T)
        with k.at((-SX, SHO, 0)): H = arm_s(k, -1, T, 't', HT['b'])
    [k.beam(LED2, (e * .02 - .08, sy + dv + .255, zv + .11), (e * .1, .52, .56), .016, .012, 0) for e in (1, -1)]
    # hinten der Schütze
    zh, dh = -.37, .07; sitz(zh, DU, LED2, dh)
    with k.at((0, sy + dh, zh)): P.lamellen(k, 1.05, T, EI, EI2, reihen=1, gurt=SAF); P.helm66(k, 'c', EI, GO, T, .17); P.wimpel66(k, 3, .42, (T, SAF, T)); P.koecher(k, 3)
    def Li(k): H = arm_s(k, -1, T, 't', HT['c'], E=(-.03, -.05, .08), H=(-.005, -.04, .19)); bow(k, H, .32, 0x6a4030, True, GO)
    arms(k, lambda k: bowR(k, T, 't', HT['c']), Li, sy + dh, zh)
def _yak(k): k.ao = .22; u_sp66a(k)
ALL['u_sp66a_v66'] = U(sparsam(_yak, [G66, globals()]))
# ---------- Langhornbläser ----------
def u_sp66b(k):
    h, w = 'b', 1.1; bs(DU, WO2, KOR)(k); P.chuba(k, T, w, True, LAM, SAF, KOR); lat(k, [(.158 * w, .088), (.154 * w, .108)], SAF, 8, s=(1, 1, .82), cap=False); P.ohrenmuetze(k, h, LAM, T); [k.ball(tint(HT[h], 1.06), (e * .045, .487, .07), (.026, .024, .02), 0, 0, (0, 0, 0)) for e in (1, -1)]
    M_ = Vector((0, .483, .1)); Z = Vector((0, .165, 1.555)); q = lambda t: M_ + (Z - M_) * t; O = Vector((SX * w, SHO, 0)); K_ = 0xb8763a
    def horn(k):
        """Langhorn aus drei Kupferrohren mit Messingringen, 1,5 lang, Trichter kurz über dem Boden"""
        g = lambda t: tuple(q(t) - O); R = [(0, .022), (.02, .014), (.34, .024), (.36, .03), (.68, .042), (.7, .05), (.9, .07), (1., .115)]
        for i, c in enumerate((GO, K_, GO, K_, GO, K_, GO)): stange(k, c, g(R[i][0]), g(R[i + 1][0]), R[i][1], 7, R[i + 1][1] / R[i][1], jit=.02)
        stange(k, 0x3a2016, g(1.006), g(.93), .112, 7, .5, ende=True)
        two(k, [g(.4), g(.62), tuple(q(.6) - O + Vector((0, -.17, 0))), tuple(q(.51) - O + Vector((0, -.12, 0))), tuple(q(.42) - O + Vector((0, -.17, 0)))], [(0, 1, 2, 3, 4)], T, 't')
    a = q(.17) + Vector((.016, -.02, 0)); b = q(.3) + Vector((-.016, -.024, 0))
    def R(k): E, H = (.035, -.075, .06), tuple(a - O); arm(k, 1, SAF, 'v', HT[h], w=w, E=E, H=H); horn(k)
    def L(k): E, H = (-.02, -.06, .13), tuple(b - Vector((-SX * w, SHO, 0))); arm(k, -1, T, 't', HT[h], w=w, E=E, H=H); P.mantelarm(T, LAM, w)(k, -1, E, H)
    arms(k, R, L, w=w)
Vector = __import__('mathutils').Vector
ALL['u_sp66b_v66'] = U(sparsam(u_sp66b, [G66, globals()]))
