# Eigene Truppen und Spezialeinheiten von Volk 35 Assyrer (Gruppe v35), nach dem Muster von eigen.py: xbow Belagerungsschütze · musk Schütze des Königs · guard Palastwache · skirm Bergjäger ·
# gren Feuerwerfer · cuir Schuppenreiter · u_sp35a Setzschildträger (Speer und mannshoher Rohrschild) · u_sp35b Königlicher Bogenreiter
from eigen import *
import volk_assyrer as P
from volk_assyrer import V35 as v, WEIS, KREM, SAF, BLA, ROT35, PURP, GEL, LED35, HOL35, BRO, BRO2, EIS, EIS2, H35, HA35, ROHR, G35
from neuvolk import sparsam
ALL = {}
def n35(einheit, rolle, von=None, bau=figur, **feld): ALL[f'u_{einheit}_v35'] = U(sparsam(bau(Neu(v, von, **feld), rolle), [G35, globals()]))
n35('xbow', 'archer', {'*': 'archer_1'}, bogen=dict(L=.37, wood=0x4a2a18, rec=True, tip=BRO), rumpf=lambda k: (P.harnisch(k, BRO2, BRO, 1.04, WEIS, True), strap(k, 1, LED35, .026)), arm=a_(T, zier=stulpe(BRO)), kopf=lambda k: P.spitzhelm(k, BRO2, WEIS, .78), ruecken=lambda k: P.koecher35(k, 5))
n35('musk', 'musk', None, rumpf=lambda k: (P.gewand(k, T, GEL, 1.03, ROT35, True, None), strap(k, 1, LED35, .028), beutel(k, LED35), horn_(k)), kopf=lambda k: P.kappe35(k, T, GEL, .71, GEL), arm=a_(BLA, zier=stulpe(GEL)), gewehr=dict(L=.84, r=.015, lunte=True, stock=0x5a3420), ruecken=lambda k: deckenrolle(k, ROT35))
n35('guard', 'musk', {'arm': 'sword_1', 'bein': 'sword_1'}, rumpf=lambda k: (P.harnisch(k, EIS, GEL, 1.06, GEL), strap(k, 1, WEIS, .026, f=1.08)), kopf=P.g35, ruecken=lambda k: P.umhang35(k, T, .3), gewehr=dict(L=.72, r=.017, bay=True, stock=0x3a2a1e))
n35('skirm', 'skirm', None, rumpf=lambda k: (P.gewand(k, T, KREM, 1., LED35, False, None), strap(k, 1, LED35, .024), horn_(k)), arm=a_(H35, zier=stulpe(LED35)), kopf=lambda k: P.stirnband(k, ROT35), gewehr=dict(L=.86, r=.012, stock=HOL35), ruecken=lambda k: (cape(k, 0xb08a5a, 'v', .22, .1, flare=1.4)))
n35('gren', 'gren', None, bombe=lambda k, H: brandkrug(k, H, 0x9a4a2e, GEL, 1.12), rumpf=lambda k: (P.gewand(k, T, ROT35, 1.07, LED35, False, None), schuerze(k, LED35, .14, .2, .1, .12), [lat(k, [(.02, 0), (.034, .03), (.018, .06)], 0x9a4a2e, 6, (x, .19, .13), cap=0xffb04a) for x in (-.055, .055)]), kopf=lambda k: P.spitzhelm(k, BRO2, ROT35, .74))
n35('cuir', 'knight', {'*': 'knight'}, rumpf=lambda k: P.harnisch(k, 0xd2d7dc, BRO, 1.08, GEL), kopf=lambda k: P.spitzhelm(k, 0xd2d7dc, T, .84, WEIS), schild=NIX, lanze=lambda k, H: swordw(k, H, .54, .046, 0xdfe4e9, GEL, .35), ruecken=lambda k: P.umhang35(k, T, .28), ross=lambda k: (P.ross35(k, 0x33241c, 0x15100d, True), brust(k, BRO, .28, .322, False), rossstirn(k, BRO, None))[0])
# ---------- Spezialeinheiten ----------
n35('sp35a', 'spear', {'*': 'spear'}, schild=lambda k, p, ry: P.setzschild(k, (p[0] - .02, p[1], p[2] + .06), -.12), speer=lambda k, H: P.speer35(k, H, 1.0, 1.25), rumpf=lambda k: P.harnisch(k, BRO, BRO2, 1.03, WEIS, True), kopf=lambda k: P.spitzhelm(k, BRO, WEIS, .78), arm=a_(T, zier=stulpe(BRO)))
def bogenreiter(v_, r):
    """Berittener Bogenschütze: Reiter der Tracht mit den Bogenarmen aus tracht.figur"""
    def f(k):
        ross = v_('ross', r, k)
        with k.at((0, SY, SZ_)): v_('rumpf', r, k); v_('kopf', r, k); v_('ruecken', r, k); rlegs(k, *v_('sitz', r, k))
        z = stulpe(GEL)
        arms(k, lambda k: (bowR(k, EIS2, 'v', H35), z(k, 1, (.055, -.075, -.015), (-.035, -.05, .085))), lambda k: (bowL(k, EIS2, 'v', H35, .3, 0x6a3a20, True, GEL), z(k, -1, (-.03, -.05, .08), (-.005, -.04, .19))), SY, SZ_)
    return f
n35('sp35b', 'rider', {'*': 'rider'}, bogenreiter, ross=lambda k: P.ross35(k, 0xe8e0d0, 0x4a3a30, True, ROT35), rumpf=lambda k: P.harnisch(k, EIS2, EIS, 1.03, GEL), kopf=lambda k: P.kappe35(k, T, GEL, .7, GEL), ruecken=lambda k: P.koecher35(k, 5), sitz=(BLA, LED35))
