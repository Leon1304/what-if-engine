# Eigene Truppen und Spezialeinheiten von Volk 40 Venezianer (Gruppe v40), nach dem Muster von eigen_araber.py: xbow Bordschütze mit Stahlbogen · musk Schütze der Terraferma · guard Leibwache des Dogen ·
# skirm Jäger der Lagune · gren Feuertopfwerfer der Galeeren · cuir gepanzerter Reiter mit Korbschwert · u_sp40a Stradiot (hoher Filzhut, langer Mantel, leichte Lanze) · u_sp40b Fante da mar (Marinesoldat mit Muskete, Entermesser am Gurt)
from eigen import *
import volk_venezianer as P
from volk_venezianer import V40 as v, WE, KA, KAR, SAF, BLAU, OLI, SCH, GO, LED, LED2, HO, STA, STA2, KET, H40, HA40, BLO, G40, AR
from neuvolk import sparsam
from schlank import perle, stange
ALL = {}
def n40(einheit, rolle, von=None, **feld): ALL[f'u_{einheit}_v40'] = U(sparsam(figur(Neu(v, von, **feld), rolle), [G40, globals()]))
n40('xbow', 'xbow', None, armbrust=lambda k, H: P.balestra40(k, H, 1.), rumpf=lambda k: (P.wams40(k, T, GO, 1.03, KAR, schlitz=False), P.brust40(k, 1.04, STA2, GO, False)), kopf=lambda k: P.schaller40(k, STA, GO), arm=AR(T, KAR, LED), bein=lambda k: hose(k, WE, LED2, .94, KAR))
n40('musk', 'musk', None, rumpf=lambda k: (P.wams40(k, T, SAF, 1.04, KAR), strap(k, 1, LED2, .028), strap(k, -1, SAF, .02, o=.003), kragen(k, WE, .125, .37, .44, 8)), kopf=lambda k: P.hut40(k, T, SAF, WE, .175, True, .1), gewehr=dict(L=.92, r=.015, lunte=True, stock=0x6a3a24), arm=AR(T, SAF, WE, 1.03), ruecken=lambda k: deckenrolle(k, KAR))
n40('guard', 'musk', {'bein': 'banner'}, rumpf=lambda k: (P.wams40(k, T, GO, 1.05, KAR, True, schlitz=False), P.brust40(k, 1.06, GO, STA, False)), kopf=P.g40, gewehr=dict(L=.76, r=.016, bay=True, stock=0x4a2a1e), arm=AR(T, KAR, WE, 1.03), ruecken=lambda k: P.umhang40(k, KAR, .27))
n40('skirm', 'skirm', None, rumpf=lambda k: (P.wams40(k, T, OLI, 1.01, LED), strap(k, 1, LED, .026), beutel(k, LED)), kopf=lambda k: P.strohhut40(k, T, False, BLO), gewehr=dict(L=.86, r=.013, lunte=True, stock=HO), ruecken=lambda k: P.umhang40(k, OLI, .2))
n40('gren', 'gren', None, bombe=lambda k, H: P.pignatta40(k, H, 1.15), rumpf=lambda k: (P.wams40(k, T, GO, 1.06, LED2, schlitz=False), P.brust40(k, 1.07, STA2, KAR, False), schuerze(k, LED2, .13, .16, .1, .122)), kopf=lambda k: P.schaller40(k, SCH, SAF, None, True, True))
n40('cuir', 'knight', {'*': 'knight'}, rumpf=lambda k: (P.wams40(k, T, GO, 1.04, KAR, False, schlitz=False), P.brust40(k, 1.09, 0x5b6470, GO, True), schulter(k, 0x5b6470, (.07, .05, .078))), kopf=lambda k: P.barbuta40(k, 0x5b6470, GO, KAR), schild=NIX, arm=a_(0x5b6470, STA2, 1.05, oberarm(GO)), lanze=lambda k, H: P.schiavona40(k, H, .5, .35, 1.1), ruecken=lambda k: P.umhang40(k, KAR, .28, .13), ross=lambda k: (P.ross40(k, 0x2f2826, 0x151011, True), rossstirn(k, GO))[0], sitz=(0x5b6470, SCH))
# ---------- Spezialeinheiten ----------
def schnauz40(k, c=HA40): [two(k, [(q * .008, .497, .092), (q * .05, .5, .088), (q * .1, .53, .062), (q * .055, .478, .09)], [(0, 1, 2, 3)], c) for q in (1, -1)]
def stradiotenhut(k):
    """Hoher, leicht nach hinten geneigter Filzhut mit schmalem Rand"""
    P.haar40(k, HA40, False, True); schnauz40(k); lat(k, [(.128, .558), (.1, .57)], KAR, 9, (0, 0, -.004), cap=False); k.add([(x, y, z - .004) for x, y, z in P.bogen_(9, .128, .556)], [tuple(range(9))[::-1]], tint(KAR, .7)); lat(k, [(.101, .57), (.1, .61)], T, 9, (0, 0, -.004), cap=False, m='t')
    with k.at((0, .608, -.004), 0, 1, -.08): lat(k, [(.1, 0), (.094, .1), (.082, .2), (.05, .222)], KAR, 9, cap=KAR)
    P.feder40(k, (-.1, .59, .02), WE, .26); perle(k, GO, (-.098, .592, .03), .02)
def mantel40(k):
    """Langer, vorn offener Reitermantel mit Schnürbesatz und herabhängenden Zierärmeln"""
    P.wams40(k, WE, None, 1., KAR, schlitz=False); [two(k, [(q * .035, .42, .075), (q * .108, .4, .02), (q * .112, .25, .03), (q * .16, .06, .05), (q * .08, .05, .135), (q * .05, .25, .096)], [(0, 1, 2, 5), (5, 2, 3, 4)], T, 't') for q in (1, -1)]; two(k, [(-.108, .4, .02), (.108, .4, .02), (.112, .25, -.03), (.165, .06, -.06), (0, .03, -.2), (-.165, .06, -.06), (-.112, .25, -.03), (0, .4, -.09), (0, .25, -.105)], [(0, 6, 8, 7), (7, 8, 2, 1), (6, 5, 4, 8), (8, 4, 3, 2), (0, 7, 1)], T, 't')
    [two(k, [(q * .05, y, z), (q * .1, y + .006, z - .028), (q * .1, y - .012, z - .027), (q * .05, y - .018, z + .001)], [(0, 1, 2, 3)], GO) for q in (1, -1) for y, z in ((.385, .087), (.34, .093), (.295, .097))]; P.scheide40(k, SCH)
def albanerschild(k, p, ry): form(k, p, ry, [(-.1, .1), (-.085, -.12), (.085, -.1), (.1, .19)], T, GO, 1.12, .02, LED); k.st.append(k.st[-1] @ Matrix.Translation(p) @ Matrix.Rotation(ry, 4, 'Y')); two(k, [(-.03, .06, .024), (0, .02, .028), (.03, .06, .024), (.02, -.06, .02), (-.02, -.06, .02)], [(0, 1, 4), (1, 2, 3), (1, 3, 4)], SCH); k.st.pop()
def assagai(k, H): P.spiess40(k, H, 1.25, 1., False, T); k.cone(STA, (H[0], H[1] - .25, H[2] - .025), .024, -.12, 4)
n40('sp40a', 'rider', None, rumpf=mantel40, kopf=stradiotenhut, arm=a_(WE, None, 1., P.zi(P.puff40(T, 1.1), stulpe(KAR, 1.08, .55, .85))), speer=assagai, schild=albanerschild, ruecken=lambda k: [two(k, [(q * .1, .4, -.02), (q * .13, .39, -.05), (q * .17, .2, -.09), (q * .13, .19, -.08)], [(0, 1, 2, 3)], T, 't') for q in (1, -1)], ross=lambda k: P.ross40(k, 0xb98a58, 0x3a2418, False, True, sock=0x3a2418), sitz=(KAR, LED))
def seesack(k): k.box(LED2, (.0, .27, -.115), (.15, .13, .06), b=0); k.box(T, (0, .335, -.115), (.158, .03, .068), b=0, m='t')
def marine(k):
    P.wams40(k, T, WE, 1.05, KAR, schlitz=False); P.brust40(k, 1.07, STA, GO, False); strap(k, 1, LED2, .026, f=1.3); [k.box(HO, (x, y, z), (.017, .05, .017), b=0) for x, y, z in ((.05, .335, .118), (.0, .295, .122), (-.048, .255, .118))]
    k.tube(KAR, [(-.1, .235, .04), (0, .225, .1), (.1, .235, .04)], .02, 4); two(k, [(.05, .24, .1), (.09, .24, .085), (.12, .1, .11), (.07, .09, .13)], [(3, 2, 1, 0)], KAR)
    k.tube(SCH, [(-.125, .25, .05), (-.145, .15, -.06), (-.15, .11, -.17)], [.02, .021, .012], 4); k.rod(LED, (-.122, .255, .06), (-.112, .3, .11), .013, 4); k.tube(GO, [(-.13, .25, .065), (-.155, .28, .1), (-.115, .315, .125)], .009, 3)      # Entermesser in der Scheide
def seekappe(k):
    """Rote Wollmütze mit umgeschlagenem Rand über einem Kopftuch, Ohrring"""
    P.haar40(k, HA40, True, False); lat(k, [(.1, .545), (.114, .56), (.113, .592), (.1, .6)], T, 8, (0, 0, -.006), cap=False, m='t'); lat(k, [(.1, .598), (.094, .64), (.055, .675)], KAR, 8, (0, 0, -.006), cap=KAR); two(k, [(-.045, .66, -.02), (.045, .66, -.02), (.02, .6, -.15), (-.03, .56, -.17)], [(0, 1, 2, 3)], KAR); perle(k, GO, (.084, .475, .02), .016); two(k, [(-.03, .56, -.11), (.03, .56, -.11), (.04, .43, -.14), (-.05, .45, -.14)], [(0, 1, 2, 3)], T, 't')
def pluder(k):
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * .052, HIP, 0)): (k.rod(T, (0, -.09, 0), (0, .015, 0), .054, 6, .9, m='t'), k.rod(H40, (0, -.17, 0), (0, -.08, 0), .032, 5, 1.1), k.box(LED2, (0, -.19, .018), (.066, .042, .118), b=0))
n40('sp40b', 'musk', None, rumpf=marine, kopf=seekappe, bein=pluder, arm=a_(WE, None, 1.05, P.zi(P.puff40(T, 1.08), oberarm(KAR, 1., .55, .75), oberarm(KAR, 1., .15, .32))), gewehr=dict(L=.62, r=.018, lunte=True, stock=0x6a3a24, metal=0xb07f3a), ruecken=seesack)
