# Eigene Truppen und Spezialeinheiten von Volk 51 Himmelsflotte (Gruppe v51), nach dem Muster von eigen.py: xbow Gondelschütze · musk Himmelsmusketier · guard Garde des Admirals · skirm Wetterspäher · gren Sandsackwerfer ·
# cuir Reiter der Bodenwacht · u_sp51a Ballon mit großem Korb (Flieger) · u_sp51b Himmelsgrenadier zu Fuß, u_sp51b_v51_1 derselbe am offenen Fallschirm (Beine hängen, Fäuste an den Fangleinen, Füße auf y 0)
from eigen import *
import volk_himmelsflotte as P
from volk_himmelsflotte import V51 as v, G51, H51, HAAR, HBL, HRO, HGR, LED, LED2, LED3, LAMM, SEI, LEI, HIM, HIM2, MES, STA, STA2, GLAS, KUP, KUP2, HO, HO2, SEIL, ROT, SAND, BOM, AR, PL, RH, zi
from neuvolk import sparsam
from schlank import stange, kiste, schlauch, perle, rohr
ALL = {}
def n51(einheit, rolle, von=None, **feld): ALL[f'u_{einheit}_v51'] = U(sparsam(figur(Neu(v, von, **feld), rolle), [G51, globals()]))
def sandsack(k, p, s=1., c=SAND, band=T):
    """Zugebundener Sandsack"""
    x, y, z = p; lat(k, [(.03 * s, -.17 * s), (.062 * s, -.14 * s), (.058 * s, -.07 * s), (.018 * s, -.035 * s), (.035 * s, .0)], [c, c, c, c], 6, p, cap=False); k.add([(x + math.sin(i / 6 * TAU) * .03 * s, y - .17 * s, z + math.cos(i / 6 * TAU) * .03 * s) for i in range(6)], [tuple(range(6))[::-1]], c); band is not None and rohr(k, band, (x, y - .05 * s, z), .025 * s, .022 * s, 6, m=mt(band))
n51('xbow', 'xbow', None, rumpf=lambda k: (P.jacke(k, T, 1.03, None, saum=SEI), P.geschirr(k, LED2), P.schal51(k, HIM, 1, .104)), arm=AR(LED, LED2, None), kopf=lambda k: P.haube51(k, LED3, 'stirn', HRO, T, bart_=HRO), ruecken=lambda k: P.seilrolle(k))
n51('musk', 'musk', None, rumpf=lambda k: (P.mantel51(k, T, 1.05, MES, None, SEI, HIM), P.geschirr(k, SEI, 1.02), P.schal51(k, SEI, 2, .112)), kopf=lambda k: (P.dreispitz51(k, SEI, HBL, HBL), P.feder51(k, T, -1, .62)), gewehr=dict(L=.86, r=.0145, stock=HO, metal=STA2, bay=True), ruecken=lambda k: P.schirmpack(k, SEI, T, .92), arm=AR(T, SEI, HIM, 1.03))
n51('guard', 'musk', None, rumpf=lambda k: (P.mantel51(k, T, 1.07, MES, None, MES, SEI, MES), [k.ball(MES, (s * .118, .412, 0), (.062, .03, .06), 0, 0, (0, 0, 0)) for s in (1, -1)], strap(k, 1, SEI, .03, f=1.1), strap(k, -1, SEI, .03, f=1.1, o=.004), P.schal51(k, SEI, 0, .1)), arm=AR(T, SEI, MES, 1.05), kopf=P.admiralshut, gewehr=dict(L=.74, r=.017, stock=HO2, metal=MES, bay=True), ruecken=lambda k: cape(k, SEI, 'v', .33, .13, z=-.076), bein=RH(SEI, 0x3b3f48, 1.02, MES))
n51('skirm', 'skirm', None, rumpf=lambda k: (P.mantel51(k, LEI, 1., None, T, LED2, T), P.schal51(k, T, 1, .108), strap(k, 1, LED2, .024, f=1.06)), arm=AR(T, LED3, LEI), kopf=lambda k: P.haube51(k, LED2, 'stirn', HRO, LAMM, klapp=.6), gewehr=dict(L=.82, r=.013, stock=LED), ruecken=lambda k: wetterhahn(k))
def wetterhahn(k):
    """Rückengestell des Wetterspähers: Windrädchen und kleiner Windsack an einer Stange"""
    kiste(k, LED, (0, .2, -.13), (.13, .13, .06), ohne=(2,)); stange(k, HO2, (.03, .3, -.13), (.03, .86, -.15), .011, 4); P.windsack(k, (.02, .8, -.17), .24, .05, .025, (T, SEI, T), 5, (-.35, -.1, -1), None, True); [k.add([(.03 + a, .87 + b, -.135) for a, b in Q], [tuple(range(6))[::e] for e in (1, -1)], MES, jit=0) for Q in P.blatt(.075, .6, 4)]
n51('gren', 'gren', None, bombe=lambda k, H: sandsack(k, (H[0], H[1] + .02, H[2] + .01), 1.25), rumpf=lambda k: (P.jacke(k, T, 1.07, None, SEIL), P.geschirr(k, LED3, 1.05), P.schal51(k, SEI, 0, .1), [sandsack(k, (s * .125, .215, .03), .62, band=None) for s in (1, -1)]), arm=a_(SEI, LED2, 1.05), kopf=lambda k: P.strickmuetze(k, HIM2, HAAR, HAAR, True, None), ruecken=lambda k: [sandsack(k, (x, y, -.15), .85, c) for x, y, c in ((-.05, .4, SAND), (.055, .38, LEI))])
n51('cuir', 'knight', {'*': 'knight'}, rumpf=lambda k: (P.jacke(k, T, 1.05, None, saum=SEI), P.panzer51(k, MES, 1.08, STA, True), P.schal51(k, SEI, 2, .11, 1.2)), kopf=lambda k: P.helm51(k, MES, STA, T, True, HAAR, HAAR), schild=NIX, arm=a_(T, LED2, 1.04, oberarm(MES)), lanze=lambda k, H: P.saebel51(k, H, .52, 1.12), ruecken=NIX, ross=lambda k: P.ross51(k, 0x8a5a38, 0xf0e3c4, SEI, True, MES, sock=0xf2ead8), sitz=(SEI, LED2))
# ---------- Spezialeinheit A: Ballon ----------
def u_sp51a(k):
    """Ballon: Brenner fest, geräumiger Weidenkorb mit Ballonfahrer hinten und freiem Platz davor, Tropfenhülle in breiten Bahnen, um die Mitte versetzt"""
    k.cull = False; k.ao = .5; k.jit = .03; y0 = 1.75; W, D = .66, .54
    rohr(k, STA2, (0, 1.36, 0), .1, .16, 8, 1.35, unten=True); rohr(k, MES, (0, 1.5, 0), .14, .04, 8, 1.); lat(k, [(.1, 0), (.12, .09), (.05, .22), (0, .33)], [0xffb347, 0xffd98a, 0xfff0c0], 6, (0, 1.53, 0), m='g', cap=False); [stange(k, STA2, (math.sin(a) * .12, 1.4, math.cos(a) * .12), (math.sin(a) * .43, 1.77, math.cos(a) * .43), .017, 4) for a in (PI / 4, PI * .75, -PI / 4, -PI * .75)]; [k.ball(KUP, (s * .19, 1.38, 0), (.075, .12, .075), 0, 0, (0, 0, 0)) for s in (1, -1)]
    with k.part('basket', (0, y0, 0)), k.at((0, -y0, 0)):
        n = 8; e = lambda f, y: [(x * W * f, y, z * D * f) for x, z in ((.62, 1), (1, .62), (1, -.62), (.62, -1), (-.62, -1), (-1, -.62), (-1, .62), (-.62, 1))]; Y = [(.0, .84), (.16, .9), (.2, .92), (.4, .97), (.44, .98), (.56, 1.)]
        for j, ((a, f), (b, g)) in enumerate(zip(Y, Y[1:])):
            c, m = ((0xb98a52, 'v'), (T, 't'), (0xc79a62, 'v'), (T, 't'), (0xb98a52, 'v'))[j]; k.add(e(f, a) + e(g, b), [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], c, m, jit=.06)
        k.add(e(.84, 0), [tuple(range(n))[::-1]][:1], HO2); k.add(e(.84, 0), [tuple(range(n))], HO2); k.add(e(.93, .56) + e(.8, .06), [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], 0x9a7244, jit=.05); k.add(e(.82, .06), [tuple(range(n))], LED3)
        A = e(1.04, .56); I = e(.92, .565); k.add(A + I + e(1.04, .615) + e(.92, .615), [f for i in range(n) for b in [(i + 1) % n] for f in ((i, b, 2 * n + b, 2 * n + i), (2 * n + i, 2 * n + b, 3 * n + b, 3 * n + i), (3 * n + i, 3 * n + b, n + b, n + i), (n + i, n + b, b, i))], LED2)
        for i, (x, y, z) in enumerate(e(.98, .6)): a = math.atan2(x, z); stange(k, SEIL, (x, y, z), (math.sin(a) * .45, y0 + .02, math.cos(a) * .45), .014, 3)
        for x, z in ((.72, .22), (.72, -.22), (-.72, .22), (-.72, -.22)): sandsack(k, (x, .5, z), 1.25)
        P.flieger51(k, (0, .4, -.24), 0, T, LED, ((.09, .42, .12), (-.12, .2, .18)), 1.15, tief=.12); [stange(k, LEI, (x, .06, -.24), (x, .29, -.24), .05, 5) for x in (.05, -.05)]; kiste(k, LED3, (.36, .06, -.3), (.24, .2, .2)); kiste(k, HO2, (-.36, .06, -.3), (.2, .16, .18)); schlauch(k, MES, [(.32, .56, .42), (.34, .68, .5), (.35, .78, .62)], [.03, .036, .045], 5, anfang=True, ende=True)
        with k.at((0, .31, D * .966), 0, 1, .12): k.add([(math.sin(i / 8 * TAU) * .16, math.cos(i / 8 * TAU) * .16, 0) for i in range(8)], [tuple(range(8))[::-1]], HIM2, jit=0); P.zeichen51(k, .145, .006, SEI)
    with k.part('bag', (0, y0, 0)):
        R = [(.45, 0), (.6, .2), (.98, .62), (1.34, 1.12), (1.485, 1.62), (1.4, 2.12), (1.08, 2.54), (.58, 2.82), (.16, 2.9)]; n = 16; g = lambda j, i, f=1.: (math.sin(i / n * TAU) * R[j][0] * f, R[j][1], math.cos(i / n * TAU) * R[j][0] * f)
        for j in range(8):
            for i in range(n): t = (i % 4 < 2) != (j == 4); c = KUP if j == 7 else T if t else SEI; k.add([g(j, i), g(j, i + 1), g(j + 1, i + 1), g(j + 1, i)], [(0, 1, 2, 3)], c, mt(c), jit=.015); j < 2 and k.add([g(j, i, .985), g(j, i + 1, .985), g(j + 1, i + 1, .985), g(j + 1, i, .985)], [(3, 2, 1, 0)], tint(SEI, .85), jit=.02)
        k.add([g(2, i, .98) for i in range(n)], [tuple(range(n))[::-1]], tint(0xf2c98a, .9)); rohr(k, MES, (0, 2.86, 0), .17, .06, 8, .7, oben=True)
        for i in range(n): a, b = i / n * TAU, (i + 1) / n * TAU; two(k, [(math.sin(a) * .6, .19, math.cos(a) * .6), (math.sin(b) * .6, .19, math.cos(b) * .6), (math.sin((a + b) / 2) * .66, .03, math.cos((a + b) / 2) * .66)], [(0, 1, 2)], MES if i % 2 else T, 'v' if i % 2 else 't')
        for y, r in ((1.12, 1.35), (2.12, 1.41)): q = lambda i, h, o: (math.sin(i / n * TAU) * (r + o), y + h, math.cos(i / n * TAU) * (r + o)); [k.add([q(i, -.03, .012), q(i + 1, -.03, .012), q(i + 1, .03, .012), q(i, .03, .012)], [(0, 1, 2, 3)], MES, jit=0) for i in range(n)]
        rohr(k, HO2, (0, -.03, 0), .47, .06, 12)
    k.name = 'u_sp51a_v51'
ALL['u_sp51a_v51'] = u_sp51a
# ---------- Spezialeinheit B: Himmelsgrenadier ----------
def grenadierrumpf(k):
    """Kurze Lederjacke mit Schoß in Spielerfarbe, Gurtzeug, Bomben am Gürtel, langer Schal"""
    P.jacke(k, LED, 1.06, LAMM, LED2); lat(k, [(.142, .135), (.119, .222)], T, 8, ph=PI / 8, s=(1, 1, .84), cap=False, m='t'); P.geschirr(k, SEI, 1.06); [(perle(k, BOM, (s * .13, .19, .055), .036), perle(k, MES, (s * .13, .225, .055), .014)) for s in (1, -1)]
def grenadierkopf(k): P.haube51(k, LED, 'auge', HAAR, LAMM, schnurr=HAAR); two(k, [(0, .66, .05), (0, .705, -.02), (0, .67, -.1), (0, .6, -.115), (0, .64, -.02)], [(0, 1, 4), (1, 2, 4), (2, 3, 4)], T, 't')
FUSS = dict(rumpf=lambda k: (grenadierrumpf(k), P.schal51(k, T, 2, .114, 1.15)), kopf=grenadierkopf, arm=AR(T, LED2, LAMM, 1.05), bein=RH(LEI, LED2, 1.05))
n51('sp51b', 'gren', None, **FUSS, bombe=lambda k, H: P.bombe51(k, H, .068), ruecken=lambda k: (P.schirmpack(k, SEI, T, 1.18, .235), rohr(k, MES, (0, .385, -.165), .03, .03, 6, 1, oben=True)))
def fallschirm(k):
    """Offener Rundkappenschirm fest am Körper: zwölf Bahnen, Bogensaum, Scheitelöffnung, Fangleinen zu den Fäusten"""
    n = 12; R = [(.75, 1.66), (.7, 1.87), (.5, 2.07), (.24, 2.17), (.07, 2.19)]; g = lambda j, i, f=1., d=0.: (math.sin(i / n * TAU) * R[j][0] * f, R[j][1] - d, math.cos(i / n * TAU) * R[j][0] * f)
    for i in range(n):
        c = T if i % 2 == 0 else SEI; m = (i + .5) / n * TAU; b = (math.sin(m) * .69, 1.73, math.cos(m) * .69)
        for f, d, o in ((1., 0., 1), (.985, .01, -1)): q = c if o > 0 else (T if i % 2 == 0 else SEI); k.add([g(0, i, f, d), b, g(0, i + 1, f, d), g(1, i + 1, f, d), g(1, i, f, d)], [(0, 1, 4), (1, 2, 3), (1, 3, 4)] if o > 0 else [(4, 1, 0), (3, 2, 1), (4, 3, 1)], q, mt(q), jit=.01); [k.add([g(j, i, f, d), g(j, i + 1, f, d), g(j + 1, i + 1, f, d), g(j + 1, i, f, d)], [(0, 1, 2, 3)[::o]], q, mt(q), jit=.01) for j in (1, 2, 3)]
    k.add([g(4, i, .98) for i in range(n)], [tuple(range(n)), tuple(range(n))[::-1]], MES)
    for i in range(n): a = i / n * TAU; s = 1 if math.sin(a) > .01 or i == 0 else -1; stange(k, SEIL, (s * .125, .66, .0), g(0, i, .985), .0065, 3)
    for s in (1, -1): stange(k, LED3, (s * .09, .43, -.02), (s * .125, .67, .0), .011, 3); perle(k, MES, (s * .125, .665, 0), .02)
def _schirm(k):
    """Figur wie zu Fuß, beide Arme fast senkrecht an den Fangleinen"""
    import tracht as TR
    alt = TR.arm; E = lambda s: (s * .045, .105, .01); H = lambda s: (s * .02, .205, .0); z = zi(lambda k, s, _E, _H: stulpe(LAMM, 1.16, .02, .24)(k, s, E(s), H(s)))
    TR.arm = lambda k, s, *a, **kw: alt(k, s, *a, **{**kw, 'E': E(s), 'H': H(s)})
    try: figur(Neu(v, None, **{**FUSS, 'arm': a_(T, LED2, 1.05, z), 'rumpf': lambda k: (grenadierrumpf(k), P.schal51(k, T, 2, .114, 1.15), fallschirm(k)), 'bein': haengebeine}, bombe=NIX, linke=NIX, ruecken=lambda k: kiste(k, SEI, (0, .19, -.12), (.15, .12, .045), ohne=(2,))), 'gren')(k)
    finally: TR.arm = alt
def haengebeine(k):
    """Hängende Beine, Fußspitzen nach unten"""
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * .052, HIP, 0)): stange(k, LEI, (0, -.08, .012), (0, .012, 0), .052, 5, .85, anfang=True); stange(k, LED2, (0, -.15, -.012), (0, -.075, .01), .034, 5, 1.15); rohr(k, LED3, (0, -.09, .006), .041, .026, 5, 1.1); kiste(k, LED2, (0, -.185, .0), (.062, .042, .105), (.42, 0, 0), ohne=())
ALL['u_sp51b_v51_1'] = U(sparsam(_schirm, [G51, globals()]))
