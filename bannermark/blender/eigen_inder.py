# Eigene Truppen und Spezialeinheiten von Volk 37 Inder (Gruppe v37), nach dem Muster von eigen_araber.py: xbow Bogner der Leibwache mit Stahlbogen · musk Banduktschi mit langem Luntenrohr ·
# guard Palastwache im weißen Umhang · skirm Schütze der Berge · gren Feuertöpfer · cuir gepanzerter Sawar mit Tulwar · u_sp37a Radschput (Khanda, großer Dhal) · u_sp37b Raketenwerfer (Geschoss p_rakete in volk_inder.py)
from eigen import *
import volk_inder as P
from volk_inder import V37 as v, WE, KR, SAF, ROT, PIN, GRU, IND, GO, LED, HO, STA, STA2, KET, DUN, H37, HA37, G37, AR
from neuvolk import sparsam
from schlank import perle, stange
ALL = {}
def n37(einheit, rolle, von=None, **feld): ALL[f'u_{einheit}_v37'] = U(sparsam(figur(Neu(v, von, **feld), rolle), [G37, globals()]))
def weste37(k, c=ROT, w=1.05): [two(k, [(q * .105 * w, .415, .02), (q * .035, .42, .078 * w), (q * .045, .25, .092 * w), (q * .108 * w, .25, .035)], [(0, 1, 2, 3)], c, mt(c)) for q in (1, -1)]
n37('xbow', 'archer', {'*': 'archer_1'}, bogen=dict(L=.35, wood=STA2, rec=True, tip=GO), rumpf=lambda k: (P.jama37(k, T, GO, 1.04, ROT), P.spiegel37(k, 1.05, seiten=False)), kopf=lambda k: P.helm37(k, STA2, GO, T, .76), arm=a_(T, zier=stulpe(STA, 1.1, .3, .82)), ruecken=lambda k: P.koecher37(k, 4))
n37('musk', 'musk', None, rumpf=lambda k: (P.jama37(k, T, GO, 1.04, ROT), weste37(k, SAF), strap(k, 1, LED, .026), P.pulver37(k)), kopf=lambda k: P.pagri37(k, SAF, GO, T), gewehr=dict(L=.96, r=.0145, lunte=True, stock=0x8a2f28), ruecken=lambda k: deckenrolle(k, ROT))
n37('guard', 'musk', {'arm': 'spear_1', 'bein': 'spear_1'}, rumpf=lambda k: (P.jama37(k, T, GO, 1.05, WE), P.spiegel37(k, 1.06, kette=None, seiten=False, hinten=False)), kopf=P.g37, gewehr=dict(L=.8, r=.016, bay=True, stock=0x4a2a1e), ruecken=lambda k: P.umhang37(k, WE, .25))
n37('skirm', 'skirm', None, rumpf=lambda k: (P.jama37(k, T, WE, 1.01, GRU, False), strap(k, 1, LED, .026), P.katar37(k)), kopf=lambda k: P.pagri37(k, GRU, SAF, WE), gewehr=dict(L=1.0, r=.012, lunte=True, stock=HO), ruecken=lambda k: P.umhang37(k, T, .2))
n37('gren', 'gren', None, bombe=lambda k, H: P.handkrug(k, H, 1.18), rumpf=lambda k: (P.jama37(k, T, GO, 1.06, LED, False), schuerze(k, LED, .13, .18, .1, .12), [lat(k, [(.018, 0), (.034, .03), (.016, .062)], [ROT, GO], 6, (q * .04, .17, .125), cap=0xffb04a) for q in (1, -1)]), kopf=lambda k: P.kapuze37(k, 0xd9d0bc, T))
n37('cuir', 'knight', {'*': 'knight'}, rumpf=lambda k: (P.jama37(k, T, GO, 1.05, SAF, False), P.spiegel37(k, 1.08, GO, STA, seiten=False, hinten=False), schulter(k, STA)), kopf=lambda k: P.helm37(k, STA, GO, T, .86), schild=NIX, lanze=lambda k, H: P.talwar37(k, H, .5, .35), ruecken=lambda k: P.umhang37(k, SAF, .28, .13), ross=lambda k: (P.ross37(k, 0x35292a, 0x181214, True), rossstirn(k, GO))[0])
# ---------- Spezialeinheiten ----------
def kampfbart(k): two(k, [(-.075, .512, .068), (-.03, .5, .098), (.03, .5, .098), (.075, .512, .068), (.05, .452, .082), (0, .425, .09), (-.05, .452, .082)], [(0, 1, 6), (1, 2, 4, 5, 6), (2, 3, 4)], HA37); [k.tube(HA37, [(q * .015, .502, .102), (q * .055, .5, .092), (q * .085, .53, .066)], [.011, .01, .003], 4) for q in (1, -1)]
# Radschput: safranfarbener Turban über dem Kettenschutz, großer Dhal, gerades Schwert Khanda, Katar in der Schärpe
def turbanhelm(k): P.kopf37(k, False); kampfbart(k); nackentuch(k, KET, .555, .16, .1, .14, .03, 6, .68); lat(k, [(.102, .545), (.13, .57), (.124, .602), (.1, .626)], [SAF, 0xd97f1e, SAF], 8, (0, 0, -.006), cap=False); lat(k, [(.1, .62), (.074, .662), (.03, .682)], [0xd97f1e, SAF], 8, (0, 0, -.006), cap=False); k.cone(GO, (0, .675, -.006), .032, .1, 5); P.kalgi(k, (0, .612, .112), .2, T); [perle(k, GO, (q * .055, .592, .108), .015) for q in (1, -1)]; two(k, [(-.05, .575, -.13), (.0, .575, -.133), (.035, .34, -.2), (-.06, .36, -.195)], [(0, 1, 2, 3)], SAF)
n37('sp37a', 'sword', {'*': 'sword_1'}, klinge=lambda k, H: P.khanda37(k, H, .46), rumpf=lambda k: (P.jama37(k, T, GO, 1.08, SAF), P.spiegel37(k, 1.09, hinten=False), schulter(k, GO, (.066, .046, .074)), P.katar37(k)), kopf=turbanhelm, arm=a_(T, None, 1.06, stulpe(STA, 1.14, .25, .85)), bein=lambda k: hose(k, SAF, DUN, 1.08, STA2), schild=lambda k, p, ry: P.dhal37(k, p, -.35, .168, T, GO, SAF), ruecken=lambda k: P.umhang37(k, T, .3, .13))
# Raketenwerfer: Bündel Raketen im Traggestell, eine zündende Rakete in der Hand, glimmende Lunte in der Linken
def gestell(k):
    k.box(HO, (0, .16, -.125), (.21, .035, .07), b=0); k.box(HO, (0, .33, -.125), (.21, .035, .07), b=0); [strap(k, q, LED, .024, f=1.06) for q in (1, -1)]
    for i, x in enumerate((-.078, 0, .078)): P.rakete37(k, (x, .36 + .05 * (i == 1), -.135), .62, .027, -.08, True)
def luntenstab(k, H): stange(k, HO, (H[0], H[1] - .06, H[2] - .02), (H[0], H[1] + .12, H[2] + .09), .01, 4); k.ball(0xffb04a, (H[0], H[1] + .14, H[2] + .1), .024, 0, m='g')
n37('sp37b', 'gren', None, bombe=lambda k, H: P.rakete37(k, (H[0], H[1] + .13, H[2] + .06), .72, .034, .3, True, True), linke=luntenstab, rumpf=lambda k: (P.jama37(k, T, GO, 1.04, ROT), two(k, [(-.08, .4, .08), (.08, .4, .08), (.085, .27, .096), (-.085, .27, .096)], [(0, 1, 2, 3)], LED)), kopf=lambda k: P.pagri37(k, ROT, GO, T), arm=a_(T, None, 1.04, stulpe(LED, 1.14, .3, .85)), bein=lambda k: hose(k, KR, LED, 1.05, LED), ruecken=gestell)
