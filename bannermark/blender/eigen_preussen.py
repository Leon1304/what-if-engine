# Eigene Truppen und Spezialeinheiten von Volk 31 Preußen, Gruppe v31, nach dem Muster von eigen_schweiz.py: xbow Berliner Armbruster · musk Füsilier der Linie mit niedriger Blechmütze · guard Grenadiergardist ·
# skirm Feldjäger mit Büchse · gren Grenadier mit Blechmütze · cuir Seydlitz-Kürassier · u_sp31a Brandenburger Pikenier · u_sp31b Zietenhusar
from eigen import *
import volk_preussen as M31
from volk_preussen import *
from volk_preussen import V31 as v, G31, adler_, umhang_pelz
ALL = {}
def n31(einheit, rolle, von=None, bau=figur, **feld): ALL[f'u_{einheit}_v31'] = U(sparsam(bau(Neu(v, von, **feld), rolle), [G31, globals()]))
n31('xbow', 'xbow', None, rumpf=lambda k: (waffenrock(k, WE, 1.03, LE, False), harnisch(k, STA2, 1.02, False, False, None), koecher27(k, 3)), kopf=lambda k: kesselhut31(k, STA, T, .145), arm=a_(T, zier=stulpe(WE)), bein=bn(RO, LE, 1.02, CR))
n31('musk', 'musk', None, rumpf=lambda k: (rock31(k, PB, 1.05, kn=WE), kreuz31(k, 1.05), patrone(k)), kopf=lambda k: blech(k, .72, T, STA, STA, 1., PB), arm=a_(T, None, 1.03, stulpe(PB, 1.2)), bein=GAM(1.06), gewehr=dict(L=.86, r=.0145, stock=BRN, bay=True))
n31('guard', 'musk', None, rumpf=lambda k: (rock31(k, RO, 1.07, kn=STA, wes=CR), kreuz31(k, 1.07), patrone(k), k.box(STA, (0, .245, .098), (.045, .036, .012), b=0)), arm=a_(T, WE, 1.06, stulpe(RO, 1.25)), kopf=lambda k: g31(k), bein=lambda k: hose(k, WE, SW, 1.1, WE), gewehr=dict(L=.82, r=.0145, stock=0x5a2f1e, bay=True), ruecken=NIX)
n31('skirm', 'skirm', None, rumpf=lambda k: (rock31(k, JG, 1.01, gurt=LE, wes=JG, lang=.1), horn_(k)), arm=a_(T, zier=stulpe(JG, 1.2)), kopf=lambda k: (kopf31(k, HA31, .05), krempe(k, .56, .15, JG, T, .08, .09, None, 9, .02), federn(k, (T, JG), .59, .08, .14)), bein=bn(JG, SW, 1., SW), ruecken=lambda k: (deckenrolle(k, CR), k.ball(0xb98a5a, (-.115, .16, -.08), (.03, .07, .03), 0)), gewehr=dict(L=.66, r=.018, stock=EI))
n31('gren', 'gren', None, rumpf=lambda k: (rock31(k, PB, 1.07, kn=WE, wes=WE), strap(k, 1, WE, .036, o=.006, f=1.07), patrone(k, LE), saber(k, (-.15, .17, -.04), .85)), kopf=lambda k: (blech(k, .84, PB, GO, T, 1.03, T), schnauz(k, SW)), arm=a_(T, WE, 1.06, stulpe(PB, 1.22)), bein=GAM(1.08), ruecken=lambda k: tornister(k, SW))
def kuerasshelm(k): dreispitz(k, WE, None, 0xefe9dc); k.ball(T, (.075, .68, .045), (.028, .075, .028), 0, 0, m='t'); k.ball(WE, (.075, .625, .05), .026, 0)
n31('cuir', 'knight', {'*': 'knight'}, rumpf=lambda k: (rock31(k, RO, 1.04, gurt=T, lang=.12), harnisch(k, 0x3a4048, 1.1, False, False, None), strap(k, 1, WE, .03, o=.032), adler_(k, .32, .126, .03)), kopf=kuerasshelm, arm=a_(T, WE, 1.05, stulpe(RO, 1.25)), schild=NIX, lanze=lambda k, H: pallasch(k, H, .5), ruecken=NIX, ross=lambda k: ross31(k, 0x5a3a26, 0x15100e, True), sitz=(CR, SW))
# ---------- Spezialeinheiten ----------
def sturmhaube(k):
    """Pikenierhelm: hoher Kamm, breite Krempe, Wangenklappen, Federbusch"""
    kopf31(k, HA31, .055); krempe(k, .558, .165, STA, GO, .085, .1, None, 10, -.02); k.box(STA, (0, .655, -.006), (.018, .06, .17), b=0); [two(k, [(s * .098, .55, .04), (s * .1, .55, -.03), (s * .084, .46, .0), (s * .078, .46, .03)], [(0, 1, 2, 3)], STA2) for s in (1, -1)]; federn(k, (T, WE, T), .63, .045, .19)
n31('sp31a', 'spear', {'*': 'spear_1'}, zwei, speer=lambda k, H: pike31(k, H, 1.95, -.26, .14, 1.2), rumpf=lambda k: (rock31(k, RO, 1.05, gurt=LE, wes=CR, rabatt=False), harnisch(k, STA, 1.09, True, True, None), strap(k, -1, T, .05, o=.034, f=1.05), adler_(k, .3, .128, .034), katzbalger(k)), kopf=sturmhaube, arm=a_(T, None, 1.07, stulpe(STA, 1.15)), bein=bn(T, LE, 1.1, RO))
def pelzkappe(k, c=0x4a3a30):
    """Hohe Pelzmütze mit Beutel in Spielerfarbe, Schnur und Reiherstutz"""
    kopf31(k, 0x4a2f1e); schnauz(k, 0x4a2f1e); glocke(k, [(.1, .54), (.118, .57), (.122, .68), (.1, .72), (0, .725)], c, 8, cap=False, jit=.12); two(k, [(.045, .722, -.05), (.085, .722, .02), (.15, .62, -.02), (.165, .54, -.03), (.12, .6, -.07)], [(0, 1, 2, 4), (2, 3, 4)], T, 't'); k.ball(GO, (.165, .53, -.03), .02, 0); k.tube(WE, [(-.11, .68, .06), (0, .6, .125), (.11, .66, .06)], .009, 3); two(k, [(-.02, .7, .09), (.02, .7, .09), (.03, .86, .06), (0, .9, .05), (-.03, .86, .06)], [(0, 1, 2, 3, 4)], WE)
def saebeltasche(k): k.box(T, (-.17, .06, -.1), (.02, .13, .1), (.1, 0, 0), b=0, m='t'); k.box(WE, (-.17, -.005, -.106), (.024, .016, .104), (.1, 0, 0), b=0); saber(k, (-.13, .17, -.05), 1.05)
def krummsaebel(k, H): swordw(k, H, .47, .034, KL, GO, .5, curve=True)
n31('sp31b', 'rider', None, rumpf=lambda k: (dolman(k, T, 1.03, WE), saebeltasche(k), kragen(k, RO, .085, .405, .455, 8)), kopf=pelzkappe, ruecken=umhang_pelz, arm=a_(T, None, 1.03, stulpe(WE, 1.08)), speer=krummsaebel, schild=NIX, ross=lambda k: ross31(k, 0xd8d2c6, 0x8f8a84, True), sitz=(RO, SW))
