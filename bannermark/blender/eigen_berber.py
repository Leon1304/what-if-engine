# Eigene Truppen und Spezialeinheiten von Volk 43 Berber (Gruppe v43): xbow Belagerungsschütze in gestreiftem Kittel · musk Rifschütze · guard Schwarze Garde der roten Stadt · skirm Bergschütze mit Kapuze ·
# gren Brandtöpfe am Tragseil · cuir Kettenreiter mit Breitschwert · u_sp43a Agzal-Werfer (Wurfspeere, weißer Lederschild) · u_sp43b Gum-Reiter (lange Steinschlossflinte, wehender Burnus)
from eigen import *
import volk_berber as P
from volk_berber import V43 as v, KA, KR, IND, IND2, ROT, GE, GO, LED, LED2, HO, SI, STA, STA2, KET, SCH, BRA, SW, H43, HA43, G43, AR
from neuvolk import sparsam
ALL = {}
def n43(einheit, rolle, von=None, **feld): ALL[f'u_{einheit}_v43'] = U(sparsam(figur(Neu(v, von, **feld), rolle), [G43, globals()]))
def weste(k, c=IND, w=1.05): [two(k, [(q * .105 * w, .415, .02), (q * .034, .42, .07 * w), (q * .045, .25, .088 * w), (q * .108 * w, .25, .03)], [(0, 1, 2, 3)], c, mt(c)) for q in (1, -1)]
n43('xbow', 'xbow', None, rumpf=lambda k: P.dschellaba(k, T, KA, 1.02, ROT), kopf=lambda k: P.kappe(k, ROT, KA, True, .69), arm=a_(T), ruecken=NIX)
n43('musk', 'musk', None, rumpf=lambda k: (P.dschellaba(k, T, KA, 1.03, ROT), P.bandelier(k, 4), horn_(k)), arm=a_(T, None, 1.04), kopf=lambda k: P.tagelmust(k, KA, KA, .0, True, False, ROT), gewehr=dict(L=.94, r=.013, ringe=3))
n43('guard', 'musk', {'bein': 'spear_1'}, rumpf=lambda k: (P.gewand(k, T, GE, 1.05, GE, stick=False), weste(k, KA), strap(k, 1, ROT, .028, f=1.07)), arm=AR(T, KA, 1.03, LED), kopf=P.g43, gewehr=dict(L=.74, r=.016, bay=True, ringe=2), ruecken=lambda k: cape(k, T, 't', .24, .12))
n43('skirm', 'skirm', None, rumpf=lambda k: (P.gewand(k, T, ROT, 1., LED, False), P.bandelier(k, 3)), arm=AR(BRA, T), kopf=lambda k: P.spitzkapuze(k, BRA, T), gewehr=dict(L=.98, ringe=2), ruecken=lambda k: cape(k, BRA, 'v', .24, .12))
n43('gren', 'gren', None, bombe=lambda k, H: brandkrug(k, H, 0xb86a3e, KA, 1.12), rumpf=lambda k: (P.gewand(k, T, KA, 1.06, LED, False), schuerze(k, LED, .14, .2, .1, .12), strap(k, 1, LED, .03)), arm=a_(ROT, None, 1.05, stulpe(LED, 1.1)), kopf=lambda k: P.tagelmust(k, ROT, None, .0, False, False))
n43('cuir', 'knight', {'*': 'knight'}, rumpf=lambda k: (P.gewand(k, T, KA, 1.05, ROT, False), P.kette(k, 1.08, STA, STA2), schulter(k, LED)), kopf=lambda k: P.tagelmust(k, IND, T, .03, .315, True, GO), schild=lambda k, p, ry: P.adarga(k, p, ry, .135, KA, T), lanze=lambda k, H: P.breitschwert(k, H, .54, .35), ruecken=lambda k: cape(k, T, 't', .28, .13), ross=lambda k: (P.ross43(k, 0x33292a, 0x181214, True), rossstirn(k, LED))[0])
# ---------- Spezialeinheiten ----------
def agzal(k, H):
    """Eiserner Wurfspeer in der hängenden Hand, Spitze unten vorn, Lederwicklung in Spielerfarbe"""
    x, y, z = H; u, o = V3((x, y - .08, z + .034)), V3((x, y + .55, z - .075)); d = (o - u).normalized(); k.rod(STA2, u, o, .0105, 4); k.rod(T, V3(H) - d * .05, V3(H) + d * .07, .017, 5, m='t'); two(k, [tuple(u - d * .13), tuple(u + V3((.026, -.03, 0))), tuple(u + d * .02), tuple(u + V3((-.026, -.03, 0)))], [(0, 1, 2, 3)], STA); k.rod(GO, u + d * .3, u + d * .33, .017, 5)
def koecher(k): [k.rod(STA2, (q * .03 + .03, .2, -.11), (q * .045 + .085, .72, -.15), .009, 4) for q in (-1, 0, 1)]; [k.cone(STA, (q * .045 + .085, .715, -.15), .02, .1, 4) for q in (-1, 0, 1)]; k.rod(ROT, (.03, .2, -.112), (.06, .42, -.128), .045, 6, 1.1); k.rod(KA, (.052, .37, -.125), (.057, .4, -.127), .051, 6)
n43('sp43a', 'gren', {'bein': 'spear', 'ruecken': 'worker'}, bombe=agzal, linke=lambda k, H: P.lederschild(k, (H[0] - .035, H[1] + .03, H[2] + .055), -.35, .4), rumpf=lambda k: (P.gewand(k, T, KA, 1.02, ROT, False), P.kreuz(k, KA, 1.02)), arm=AR(T, KA, 1.02, LED), kopf=lambda k: P.tagelmust(k, IND, None, .015, True, True), ruecken=koecher)
def flatterburnus(k):
    """Burnus im Galopp: drei Bahnen wehen nach hinten"""
    lat(k, [(.148, .352), (.115, .405), (.062, .447)], KA, 8, ph=PI / 8, s=(1, 1, .86), cap=False); P0 = [(-.12, .41, -.04), (-.045, .425, -.075), (.045, .425, -.075), (.12, .41, -.04)]; P1 = [(-.17, .3, -.17), (-.06, .335, -.23), (.06, .32, -.225), (.17, .29, -.18)]; P2 = [(-.21, .2, -.33), (-.075, .26, -.4), (.07, .21, -.41), (.21, .22, -.32)]
    two(k, P0 + P1, [(i, i + 1, i + 5, i + 4) for i in range(3)], KA); two(k, P1 + P2, [(i, i + 1, i + 5, i + 4) for i in range(3)], KA); two(k, P2 + [(x * 1.02, y - .03, z - .035) for x, y, z in P2], [(i, i + 1, i + 5, i + 4) for i in range(3)], T, 't')
n43('sp43b', 'drag', None, rumpf=lambda k: (P.gewand(k, T, KA, 1.04, ROT, False), P.bandelier(k, 4)), kopf=lambda k: P.tagelmust(k, KA, KA, .03, False, False, ROT), arm=AR(T, KA, 1.05), gewehr=dict(L=.8, r=.0145, ringe=3), ruecken=flatterburnus, ross=lambda k: (P.ross43(k, 0xe9e4da, 0x8a8078), brust(k, T, .33, .327, False), [k.cone(ROT, (x, .335, .33), .02, -.07, 4) for x in (-.09, -.03, .03, .09)])[0], sitz=(T, ROT))
