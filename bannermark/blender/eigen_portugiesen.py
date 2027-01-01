# Eigene Truppen und Spezialeinheiten von Volk 60 Portugiesen (Gruppe v60), nach dem Muster von eigen_araber.py: xbow Schiffsarmbruster mit Setzschild am Rücken · musk Büchsenschütze der Festungen mit Gabelstock ·
# guard Leibwache im gestreiften Rock · skirm Entermann mit Enterhaken und Seil · gren Werfer mit Feuertopf · cuir Reiter im schwarzen Harnisch · u_sp60a Kartograf · u_sp60b Orgelgeschütz mit zehn Läufen
from eigen import *
import volk_portugiesen as P
from volk_portugiesen import V60 as v, G60, T, H60, H60b, H60c, H60d, SW_, BR_, DB, GRAU_, LEI, KOB, KOB2, GRU, DUN, OCK, SAN, STA, STA2, MES, HO, HO2, LED, LED2, wams, harnisch, beide, federn, fl
from neuvolk import sparsam
from schlank import schlauch, stange, kiste, perle
ALL = {}; SCHWZ = 0x43474f
def n60(einheit, rolle, von=None, **feld): ALL[f'u_{einheit}_v60'] = U(sparsam(figur(Neu(v, von, **feld), rolle), [G60, globals()]))
n60('xbow', 'xbow', None, rumpf=lambda k: P.rock60(k, T, LEI, 1.03, LED2, .13), kopf=lambda k: P.morion60(k, STA2, T, None, MES, H60, BR_), arm=a_(T, None, 1.02, stulpe(LED2)), bein=lambda k: P.weithose(k, KOB, LED2, H60, LEI), ruecken=lambda k: (kiste(k, KOB, (0, .14, -.135), (.2, .3, .025), ohne=(), m='t'), fl(k, [(.07, .29, -.149), (0, .19, -.149), (-.07, .29, -.149), (0, .39, -.149)], LEI)))
def gabel60(k): stange(k, HO, (-.12, .04, -.12), (-.085, .52, -.15), .011, 4); schlauch(k, STA2, [(-.125, .58, -.15), (-.085, .51, -.15), (-.045, .58, -.15)], [.008] * 3, 3)
n60('musk', 'musk', None, rumpf=lambda k: (wams(k, T, None, KOB, 1.05, LED2), harnisch(k, STA2, 1.04, False, False, T), P.strap_(k, 1, LEI)), kopf=lambda k: P.eisenhut60(k, STA, (T, LEI), H60d, SW_, 1), arm=a_(T, None, 1.04, oberarm(LEI, 1.04), H60d), bein=lambda k: P.pluder60(k, T, KOB, LEI, LED2, 1.08), ruecken=gabel60, gewehr=dict(L=.88, r=.0165, lunte=True, stock=HO, metal=STA2))
def streifrock(k):
    P.streifen(k, [(.152, .115), (.106, .235)], T, MES, 8, .39, (1, 1, .84)); lat(k, [(.108, .222), (.108, .256)], KOB, 8, s=(1, 1, .8), cap=False); P.streifen(k, [(.1, .252), (.107, .33), (.105, .414), (.05, .444)], T, MES, 8, .39, (1, 1, .78)); lat(k, [(.062, .425), (.068, .465)], LEI, 7, cap=False)
n60('guard', 'musk', None, kopf=P.g60, rumpf=lambda k: (streifrock(k), P.messer_seite(k)), arm=a_(T, None, 1.05, beide(oberarm(MES, 1.05), stulpe(LEI))), bein=lambda k: P.pluder60(k, T, MES, LEI, LED2, 1.05), ruecken=lambda k: P.mantel(k, KOB, .2, .11), gewehr=dict(L=.72, r=.015, bay=True, stock=0x5a3420))
def enterhaken(k): P.seilrolle(k); stange(k, STA2, (0, .3, -.15), (.0, .5, -.16), .011, 4); [schlauch(k, STA2, [(0, .5, -.16), (q * .05, .55, -.16), (q * .085, .5, -.16)], [.011, .011, .002], 3) for q in (1, -1)]
n60('skirm', 'skirm', None, kopf=lambda k: P.strickmuetze(k, T, LEI, H60b, SW_, 1, 1.1), rumpf=lambda k: (P.ringel(k, KOB, LEI, T, LED2, 1.02), P.messer_seite(k)), arm=a_(H60b, None, 1.06, oberarm(T, 1.05), H60b), bein=lambda k: P.weithose(k, LEI, LED, H60b, T, 1.08), ruecken=enterhaken, gewehr=dict(L=.6, r=.014, stock=HO))
n60('gren', 'gren', None, bombe=lambda k, H: brandkrug(k, H, 0xe6dcc6, KOB, 1.15), kopf=lambda k: P.morion60(k, SCHWZ, T, None, MES, H60, SW_, 3), rumpf=lambda k: (wams(k, T, None, T, 1.06, LED2), harnisch(k, SCHWZ, 1.06, False, True, MES), schuerze(k, LED, .13, .16, .1, .126)), arm=a_(T, None, 1.08, stulpe(LED, 1.12, .3, .8)), bein=lambda k: P.pluder60(k, KOB, T, LEI, LED2, 1.08), ruecken=lambda k: (kiste(k, HO, (0, .17, -.15), (.19, .14, .09)), kiste(k, T, (0, .22, -.15), (.196, .03, .096), m='t'), [perle(k, 0xe6dcc6, (q * .05, .325, -.15), .036) for q in (1, -1)]))
n60('cuir', 'knight', None, rumpf=lambda k: (wams(k, T, None, T, 1.05, LED2), harnisch(k, SCHWZ, 1.1, True, True, T)), kopf=lambda k: P.visier(k, SCHWZ, (T, LEI, T, KOB)), arm=a_(SCHWZ, None, 1.05, stulpe(MES)), schild=NIX, lanze=lambda k, H: P.entermesser(k, H, .48, 1.05), ruecken=lambda k: P.mantel(k, T, .28, .135, -.1), ross=lambda k: (P.ross60(k, 0x3a2c26, 0x17110e, True, LEI), rossstirn(k, SCHWZ, None))[0], sitz=(SCHWZ, SCHWZ))
# ---------- Spezialeinheiten ----------
def karte60(k, H):
    """Große entrollte Seekarte: gewelltes Pergament mit gerollten Enden, Küsten, Windrose, Kurslinien"""
    x, y, z = H
    with k.at((x - .015, y + .1, z + .05), -.42, 1, -.1):
        n = 4; X = [-.17 + i * .085 for i in range(n + 1)]; Z = lambda u: -.9 * u * u + .012; h0, h1 = -.2, .18; V = [(a, b, Z(a)) for a in X for b in (h0, h1)]; k.add(V, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)], 0xf0dfb2, jit=0); k.add([(a, b, c - .006) for a, b, c in V], [(2 * i + 1, 2 * i + 3, 2 * i + 2, 2 * i) for i in range(n)], 0xd9c391, jit=0)
        [stange(k, 0xe4d09c, (-.185, b, Z(.17)), (.185, b, Z(.17)), .02, 5, anfang=True, ende=True) if 0 else stange(k, 0xe4d09c, (e * .18, h0 - .02, Z(.17) + .004), (e * .18, h1 + .02, Z(.17) + .004), .024, 6, anfang=True, ende=True) for e, b in ((1, 0), (-1, 0))]; [perle(k, T, (e * .18, b, Z(.17) + .004), .026, 't') for e in (1, -1) for b in (h0 - .03, h1 + .03)]
        g = lambda C, Q, o=.006: fl(k, [(a, b, Z(a) + o) for a, b in Q], C); g(KOB2, [(-.14, -.17), (-.04, -.17), (-.03, -.02), (-.07, .08), (-.045, .15), (-.14, .15)], .007); g(0x7f9c52, [(-.14, -.17), (-.09, -.17), (-.08, -.05), (-.105, .05), (-.09, .15), (-.14, .15)], .011); g(0x7f9c52, [(.09, -.17), (.145, -.17), (.145, .15), (.12, .15), (.085, .03), (.11, -.06)], .009)
        for i in range(4): a = i * PI / 2; g(T if i % 2 == 0 else 0xa8382c, [(.03 + math.sin(a) * .065, .03 + math.cos(a) * .065), (.03 + math.sin(a - .8) * .018, .03 + math.cos(a - .8) * .018), (.03, .03), (.03 + math.sin(a + .8) * .018, .03 + math.cos(a + .8) * .018)], .008)
        g(0xa8382c, [(-.06, -.13), (.07, -.09), (.07, -.08), (-.06, -.12)], .009)
def zirkel60(k, H):
    """Messingzirkel, groß in der rechten Hand"""
    with k.at(H, .5, 1.15, .35): k.ball(MES, (0, .02, 0), .03, 0, 0); [(stange(k, MES, (0, .02, 0), (q * .055, .17, 0), .014, 4, .8), stange(k, STA, (q * .055, .17, 0), (q * .095, .29, 0), .0105, 4, .1)) for q in (1, -1)]; schlauch(k, MES, [(-.05, .15, 0), (0, .175, 0), (.05, .15, 0)], [.007] * 3, 3)
def mantel60(k):
    """Langer Gelehrtenmantel mit hellem Besatz, vorn offen über dem Kobaltrock"""
    lat(k, [(.165, .03), (.112, .235), (.107, .33), (.106, .414), (.055, .446)], T, 9, s=(1, 1, .84), m='t'); two(k, [(-.045, .035, .1375), (.045, .035, .1375), (.03, .235, .0965), (.03, .41, .0915), (-.03, .41, .0915), (-.03, .235, .0965)], [(0, 1, 2, 5), (5, 2, 3, 4)], KOB); [two(k, [(q * .07, .035, .136), (q * .042, .035, .1415), (q * .028, .235, .1), (q * .05, .235, .096)], [(0, 1, 2, 3)], LEI) for q in (1, -1)]; [two(k, [(q * .05, .235, .096), (q * .028, .235, .1), (q * .028, .415, .094), (q * .065, .43, .07)], [(0, 1, 2, 3)], LEI) for q in (1, -1)]; lat(k, [(.113, .222), (.113, .25)], LED2, 9, s=(1, 1, .84), cap=False); kragen(k, LEI, .125, .385, .45, 8)
def rollen60(k):
    """Köcher mit Kartenrollen und Messingfernrohr quer auf dem Rücken"""
    lat(k, [(.05, .14), (.062, .17), (.062, .3)], [LED2, LED], 7, (-.055, 0, -.155), cap=0x3a281c); [stange(k, c, (-.055 + x, .2, -.155 + z), (-.055 + x * 2.4, h, -.16 + z), .021, 5, ende=True) for x, z, h, c in ((-.025, .0, .56, 0xf0dfb2), (.022, .015, .51, LEI), (.0, -.025, .6, 0xe4d09c))]; stange(k, HO2, (.04, .17, -.15), (.095, .36, -.15), .034, 6, anfang=True); stange(k, MES, (.095, .36, -.15), (.13, .48, -.15), .027, 6); stange(k, MES, (.13, .48, -.15), (.137, .505, -.15), .033, 6, ende=True)
n60('sp60a', 'sword', None, bein=lambda k: hose(k, KOB, LED2, 1.02, LEI), rumpf=mantel60, kopf=lambda k: P.barett60(k, T, (LEI,), H60, GRAU_, 3, .185, MES), arm=a_(T, None, 1.08, stulpe(LEI, 1.15, .5, .85)), schild=lambda k, p, ry: karte60(k, p), klinge=zirkel60, ruecken=rollen60)
def orgel(k):
    """Orgelgeschütz: zehn Läufe nebeneinander auf Räderlafette, dahinter ein Schütze mit Lunte"""
    k.ao = .32
    for s in (1, -1): k.beam(HO, (s * .24, .34, .3), (s * .19, .15, -.62), .06, .075, 0); k.beam(HO2, (s * .19, .17, -.55), (s * .2, .0, -.66), .05, .05, 0)
    [kiste(k, HO2, (0, y, z), (.5, .05, .07), ohne=()) for y, z in ((.27, .22), (.18, -.45))]; stange(k, STA2, (-.47, .27, .1), (.47, .27, .1), .024, 6); kiste(k, 0x7a4a28, (0, .36, .06), (.92, .055, .5), ohne=()); kiste(k, T, (0, .415, -.17), (.92, .13, .08), ohne=(), m='t'); [kiste(k, LEI, (x, .44, -.128), (.05, .075, .006), ohne=(0, 3)) for x in (-.3, 0, .3)]; [kiste(k, MES, (0, .415, z), (.94, .115, .035), ohne=()) for z in (.12, .29)]
    for i in range(10): x = -.405 + i * .09; c = (0xd9a648, 0xc08a34)[i % 2]; stange(k, c, (x, .465, -.13), (x, .55, .72), .031, 6, .82); lat(k, [(.034, 0), (.034, .04), (.018, .042)], MES, 6, (x, .546, .7), rx=PI / 2 - .1, cap=0x1b1512)
    with k.at((0, .37, .315), 0, 1, 0): two(k, [(-.44, 0, .0), (.44, 0, .0), (.44, -.12, .012), (-.44, -.12, .012)], [(3, 2, 1, 0)], T, 't'); [fl(k, [(x - .035, -.06, .013), (x, -.095, .013), (x + .035, -.06, .013), (x, -.025, .013)], LEI) for x in (-.3, 0, .3)]
    for i, s in enumerate((1, -1)):
        with k.part(f'wheel{i}', (s * .52, .27, .1)):
            n = 12; R = lambda q, x: [(x, math.cos(j / n * TAU) * q, math.sin(j / n * TAU) * q) for j in range(n)]; A, B, C, D = R(.27, .03), R(.27, -.03), R(.215, .03), R(.215, -.03); F = []
            for j in range(n): h = (j + 1) % n; F += [(j, h, n + h, n + j), (2 * n + j, 2 * n + h, h, j), (n + j, n + h, 3 * n + h, 3 * n + j), (3 * n + j, 3 * n + h, 2 * n + h, 2 * n + j)]
            k.add(A + B + C + D, F, HO2, jit=.03); [k.beam(HO, (0, -math.cos(a) * .22, -math.sin(a) * .22), (0, math.cos(a) * .22, math.sin(a) * .22), .035, .035, 0) for a in (0, PI / 3, 2 * PI / 3)]; stange(k, MES, (-.05, 0, 0), (.05, 0, 0), .045, 6, anfang=True, ende=True)
    with k.at((.0, 0, -.62)):                                            # Schütze, fest hinter der Lafette
        for s in (1, -1):
            with k.at((s * .055, HIP, .02 * s)): P.streifen(k, [(.034, -.092), (.06, -.05), (.045, .02)], T, LEI, 6, .5, (1, 1, 1)); stange(k, LEI, (0, -.17, 0), (0, -.07, 0), .031, 5, 1.12); kiste(k, LED2, (0, -.19, .016), (.064, .042, .112))
        P.ringel(k, T, LEI, T, LED2, 1.02, 3); P.barett60(k, T, None, H60d, SW_, 1, .15)
        for s, E, H in ((1, (.16, .3, .1), (.17, .33, .22)), (-1, (-.15, .29, .08), (-.17, .31, .2))): stange(k, T, (s * .105, .4, 0), E, .042, 5, .9, m='t', anfang=True); stange(k, H60d, E, H, .031, 5, .92, ende=True); k.ball(H60d, H, .035, 0)
        stange(k, HO, (.17, .24, .19), (.17, .53, .27), .011, 4); k.ball(0xffb04a, (.17, .54, .273), .024, 0, m='g')
ALL['u_sp60b_v60'] = U(sparsam(orgel, [G60, globals()]))
