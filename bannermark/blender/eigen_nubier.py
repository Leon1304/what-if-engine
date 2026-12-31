# Eigene Truppen und Spezialeinheiten von Volk 65 Nubier (Gruppe v65): xbow Armbrustschützin · musk Schütze der Karawanen · guard Königswache mit zwei Federn und Bajonett · skirm Wüstenschütze mit langer Flinte ·
# gren Feuertöpfe · cuir Reiter im Leopardenfell mit Streitaxt · u_sp65a Garde der Kandake (Kriegerin: Speer, hoher Fellschild, goldene Kappe, breiter Kragen) · u_sp65b Eisengießer (schwerer Hammer beidhändig, Schürze mit Brandlöchern)
from eigen import *
import volk_nubier as P
from volk_nubier import V65 as v, HT, HA65, GRAU, WE, WE2, ROT, ROT2, OCK, TUE, SW, LED, LED2, LED3, HO, GO, EI, EI2, FED, G65, AR, bn, bf, zi
from neuvolk import sparsam
from schlank import stange
ALL = {}
def n65(einheit, rolle, von=None, **feld): ALL[f'u_{einheit}_v65'] = U(sparsam(figur(Neu(v, von, **feld), rolle), [G65, globals()]))
n65('xbow', 'xbow', None, rumpf=lambda k: (P.leder(k, LED3, T, 1.03, WE), P.goldkragen(k, .99)), kopf=lambda k: P.kappe(k, 'd', T, GO, 0), arm=AR(WE, 'd', 1.02, GO, None), bein=bn(WE, 'd'), ruecken=lambda k: (cape(k, WE, 'v', .22, .115), k.box(LED, (.115, .12, -.05), (.035, .14, .07), b=0)))
n65('musk', 'musk', None, rumpf=lambda k: (P.gewand(k, WE, T, 1.04, True, LED2, OCK, oben=T), P.bandelier(k, 5)), kopf=lambda k: P.tuchkopf(k, 'b', T, OCK, HA65), arm=AR(WE, 'b', 1.04), bein=bn(WE, 'b', LED2, 1.05), ruecken=lambda k: cape(k, WE, 'v', .26, .12, flare=1.45), gewehr=dict(L=.8, r=.014))
n65('guard', 'musk', {'bein': 'sword_1'}, rumpf=lambda k: (P.leder(k, LED, T, 1.05, GO, lang=True), P.goldkragen(k, 1.05, ROT)), kopf=lambda k: (P.kappe(k, 'a', GO, T, 0), [P.strauss(k, (0, .655 - i * .02, .02 - i * .045), .22 - .03 * i, (FED, T)[i], 1.) for i in (0, 1)]), arm=AR(T, 'a', 1.05), gewehr=dict(L=.68, r=.016, bay=True, ringe=1), ruecken=lambda k: P.fell(k, .28, .125))
n65('skirm', 'skirm', None, rumpf=lambda k: (P.gewand(k, WE, T, 1.02, False, LED2, ROT, oben=T), P.bandelier(k, 4)), kopf=lambda k: P.tuchkopf(k, 'c', WE, T, GRAU), arm=AR('h', 'c', 1.02), bein=bf('c'), gewehr=dict(L=.94, r=.0135, ringe=3), ruecken=NIX)
n65('gren', 'gren', None, bombe=lambda k, H: P.feuertopf(k, H, 1.2), rumpf=lambda k: (P.leder(k, LED2, T, 1.06, OCK), schuerze(k, LED3, .13, .18, .1, .13)), kopf=lambda k: P.lederhelm(k, 'a', T, HA65), arm=AR(WE, 'a', 1.06, LED, None), bein=bn(WE, 'a', LED2, 1.05))
n65('cuir', 'knight', {'*': 'knight'}, rumpf=lambda k: (P.leder(k, EI, T, 1.08, GO), P.goldkragen(k, 1.08, ROT)), kopf=lambda k: P.kappe(k, 'd', GO, T, 1), arm=AR(ROT2, 'd', 1.07), schild=lambda k, p, ry: P.hochschild(k, p, ry, .88, T, WE, GO), lanze=lambda k, H: P.rundaxt(k, H, 1.25), ruecken=lambda k: P.fell(k, .3, .135), ross=lambda k: (P.ross65(k, 0xe4dacb, 0x8a7c70, True), rossstirn(k, ROT))[0])
# ---------- Spezialeinheiten ----------
def kandake(k):
    """Kriegerin: Lederpanzer mit Goldstreifen, knielanges Gewand mit breiter Bahn in Spielerfarbe, breiter Kragen"""
    torso(k, LED, 'v', WE, 'v', GO, 1.0, True); [k.cyl(c, (0, y, 0), .1 + d, .052, 8, .95, sq=.79) for y, c, d in ((.25, LED2, .0), (.3, LED, .002), (.348, LED2, .003))]; lat(k, [(.152, .048), (.146, .088)], ROT, 8, s=(1, 1, .82), cap=False); lat(k, [(.1455, .09), (.143, .108)], GO, 8, s=(1, 1, .82), cap=False); P.bahn(k, T, 1.02, True, .062, GO); lat(k, [(.112, .205), (.112, .245)], T, 8, s=(1, 1, .82), cap=False, m='t'); P.goldkragen(k, 1.12, TUE)
def kandakekopf(k):
    P.kappe(k, 'd', GO, T, 0); [k.rod(HA65, (math.sin(a) * .085, .545, math.cos(a) * .078 - .012), (math.sin(a) * .115, .44, math.cos(a) * .1 - .012), .019, 4, .75) for a in (1.5, 2.1, 4.18, 4.78)]; [k.ball(GO, (e * .092, .487, .012), (.016, .028, .016), 0) for e in (1, -1)]; P.strauss(k, (0, .655, -.02), .24, FED, 1.05)
n65('sp65a', 'spear', None, bein=bf('d', LED2, GO), rumpf=kandake, kopf=kandakekopf, arm=a_(HT['d'], None, 1., zi(stulpe(GO, 1.08, .35, .82), oberarm(GO, 1.08, .45, .85)), HT['d']), speer=lambda k, H: P.speer65(k, H, 1.08, 1.25), schild=lambda k, p, ry: (P.hochschild(k, (p[0] - .015, p[1] + .042, p[2]), -.35, 1.14, T, WE, GO)), ruecken=lambda k: cape(k, T, 't', .3, .12, flare=1.45))
def giesserhammer(k, H):
    """Schwerer Eisenhammer: langer Stiel, klobiger Kopf mit glühender Bahn"""
    b, a = schaft(k, H, .72, -.24, HO, .018)
    with k.at(b, .5, 1, a): k.box(EI2, (0, -.07, 0), (.27, .14, .14), b=.016); [k.box(tint(EI2, 1.35), (e * .125, -.08, 0), (.035, .16, .16), b=0) for e in (1, -1)]; k.box(0xff8a3a, (.147, -.045, 0), (.012, .09, .09), b=0, m='g'); k.box(GO, (0, -.076, 0), (.05, .152, .152), b=0)
    k.cyl(T, (H[0], H[1] + .17, H[2] + .017), .025, .09, 5, m='t')
def u_sp65b(k):
    h, w = 'a', 1.16; bn(ROT2, h, LED2, 1.08)(k); torso(k, T, 't', T, 't', LED2, 1.12); k.box(LED3, (0, .06, .117), (.19, .19, .016), (-.09, 0, 0), b=0); k.box(LED3, (0, .245, .096), (.15, .1, .016), (-.06, 0, 0), b=0); strap(k, 1, LED2, .026, y0=.4, f=1.14, o=.004); strap(k, -1, LED2, .026, y0=.4, f=1.14, o=.006)
    [k.add([(x + math.cos(i * TAU / 6) * r, y + math.sin(i * TAU / 6) * r, z) for i in range(6)], [tuple(range(6))], c) for x, y, z, r, c in ((-.05, .13, .1325, .016, SW), (.045, .09, .136, .02, SW), (.02, .185, .1285, .013, SW), (-.035, .3, .109, .012, SW))]; k.ball(0xffa04a, (.045, .09, .137), (.009, .009, .003), 0, m='g')
    P.tuchkopf(k, h, WE, T, HA65); P.goldkragen(k, 1.08, ROT); tasche(k, LED2, 1, .13); k.rod(EI2, (-.13, .1, .0), (-.135, .26, .02), .012, 4); k.rod(EI2, (-.13, .1, .03), (-.135, .26, .02), .012, 4)
    def ar(s, E, H):
        def g(k): q = arm(k, s, HT[h], 'v', HT[h], fist=None, w=w, E=E, H=H); stulpe(LED2, w * 1.02, .3, .8)(k, s, E, q); oberarm(GO, w * 1.03, .5, .8)(k, s, E, q); return q
        return g
    arms(k, lambda k: giesserhammer(k, ar(1, (.03, -.1, .01), (.02, -.13, .108))(k)), ar(-1, (-.045, -.095, .03), (.195, -.015, .125)), w=1.1)
ALL['u_sp65b_v65'] = U(sparsam(u_sp65b, [G65, globals()]))
