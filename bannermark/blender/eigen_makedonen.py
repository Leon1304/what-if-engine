# Eigene Truppen und Spezialeinheiten von Volk 38 Makedonen (Gruppe v38), nach dem Muster von eigen.py: xbow Bauchschütze (Gastraphetes) · musk Silberschild-Schütze · guard Leibwache des Königs ·
# skirm Agrianer · gren Brandwerfer · cuir Prodromos im Erzpanzer · u_sp38a Hypaspist (Kopis, großer Rundschild) · u_sp38b Gefährtenreiter (Xyston, Leopardenfell)
from eigen import *
import volk_makedonen as P
from volk_makedonen import V38 as v, WEIS, KREM, KRA, BLA, PURP, GEL, LED38, LED2, HOL38, BRO, BRO2, EIS, EIS2, FILZ, H38, HA38, G38
from neuvolk import sparsam
ALL = {}
def n38(einheit, rolle, von=None, **feld): ALL[f'u_{einheit}_v38'] = U(sparsam(figur(Neu(v, von, **feld), rolle), [G38, globals()]))
SIL = 0xdde3e8
n38('xbow', 'xbow', None, rumpf=lambda k: (P.leinen(k, T, WEIS, 1.04, WEIS, T, LED38, BRO2, False)), kopf=lambda k: P.pilos(k, SIL, T, T), arm=a_(T, zier=stulpe(BRO)), ruecken=lambda k: P.koecher(k, 3, KRA))
n38('musk', 'musk', None, rumpf=lambda k: (P.leinen(k, T, SIL, 1.04, WEIS, T, GEL, SIL, False), strap(k, 1, LED38, .028, f=1.08), beutel(k, LED38), horn_(k)), kopf=lambda k: P.phryg(k, SIL, T, None, WEIS, False, .85), arm=a_(BLA, zier=stulpe(SIL)), gewehr=dict(L=.84, r=.015, lunte=True, stock=0x5a3420), ruecken=lambda k: deckenrolle(k, KRA))
n38('guard', 'musk', {'arm': 'sword_1', 'bein': 'sword_1'}, rumpf=lambda k: (P.erz(k, GEL, 1.06, WEIS), strap(k, 1, WEIS, .024, f=1.1)), kopf=P.g38, ruecken=lambda k: P.chlamys(k, T, GEL, .31), gewehr=dict(L=.72, r=.017, bay=True, stock=0x3a2a1e))
n38('skirm', 'skirm', None, rumpf=lambda k: (P.chiton(k, T, KRA, 1., LED38), strap(k, 1, LED38, .024), horn_(k)), arm=a_(H38, zier=stulpe(LED38)), kopf=lambda k: P.petasos(k, 0x8a6240, T), gewehr=dict(L=.86, r=.012, stock=HOL38), ruecken=lambda k: cape(k, 0xe0a24a, 'v', .24, .11, flare=1.4))
n38('gren', 'gren', None, bombe=lambda k, H: brandkrug(k, H, 0xb0532e, GEL, 1.12), rumpf=lambda k: (P.chiton(k, T, KRA, 1.07, LED38), schuerze(k, LED38, .14, .2, .1, .12), [lat(k, [(.02, 0), (.034, .03), (.018, .06)], 0xb0532e, 6, (x, .19, .13), cap=0xffb04a) for x in (-.055, .055)]), kopf=lambda k: P.pilos(k, BRO2, KRA, T))
n38('cuir', 'knight', {'*': 'knight'}, rumpf=lambda k: P.erz(k, SIL, 1.07, WEIS), kopf=lambda k: P.boiot(k, SIL, WEIS), schild=NIX, lanze=lambda k, H: P.kopis(k, H, 1.35), ruecken=lambda k: P.chlamys(k, T, GEL, .28), ross=lambda k: (P.ross38(k, 0x2e211b, 0x120e0c, 'lang', WEIS), rossstirn(k, BRO, None))[0])
# ---------- Spezialeinheiten ----------
n38('sp38a', 'sword', {'*': 'sword_1'}, schild=lambda k, p, ry: P.pelte(k, (p[0] - .01, p[1] + .02, p[2] + .02), -.3, .205, (T,), SIL, 16), klinge=lambda k, H: P.kopis(k, H, 1.2), rumpf=lambda k: P.erz(k, BRO, 1.06, WEIS), kopf=lambda k: P.phryg(k, SIL, GEL, T, T), arm=a_(T, zier=stulpe(SIL)), ruecken=lambda k: P.chlamys(k, PURP, GEL, .29))
n38('sp38b', 'knight', {'*': 'knight'}, ross=lambda k: P.ross38(k, 0x1f1815, 0x0f0c0a, 'leo', GEL, KRA, blesse=0xf2eadc), schild=NIX, lanze=lambda k, H: P.xyston(k, H, 1.95, -.6), rumpf=lambda k: P.leinen(k, T, WEIS, 1.07, WEIS, T, GEL, GEL), kopf=lambda k: P.boiot(k, GEL, T, WEIS), ruecken=lambda k: P.chlamys(k, PURP, GEL, .3), arm=a_(PURP, zier=stulpe(GEL)), sitz=(H38, BRO))
