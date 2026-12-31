# Eigene Truppen und Spezialeinheiten von Volk 55 Äthiopier (Gruppe v55): xbow Armbrustschütze im Turban · musk Schütze aus Tigray · guard Mähnengarde mit Bajonett · skirm Bergschütze mit langer Flinte ·
# gren Feuertöpfe · cuir Reiter mit Sichelschwert und Festumhang · u_sp55a Kebero-Trommler (große Kegeltrommel quer vor dem Bauch, beide Hände schlagen) · u_sp55b Oromo-Lanzenreiter (lange Lanze, runder Schild, wehende Schamma)
from eigen import *
import volk_aethiopier as P
from volk_aethiopier import V55 as v, HT, HA55, GRAU, WE, WE2, ROT, ROT2, GE, GRU, SW, LED, LED2, HO, FELL, GO, STA, ME, TON, G55, AR, bn, bf
from neuvolk import sparsam
ALL = {}
def n55(einheit, rolle, von=None, **feld): ALL[f'u_{einheit}_v55'] = U(sparsam(figur(Neu(v, von, **feld), rolle), [G55, globals()]))
n55('xbow', 'xbow', None, rumpf=lambda k: (P.schamma(k, WE, T, 1.03, False, LED, unter=T, ende=False), P.guertel(k, 4)), kopf=lambda k: P.turban(k, 'd', T, WE, .02, HA55), arm=AR(WE, 'd', 1.02, LED), bein=bn(WE, 'd', LED2), ruecken=lambda k: (cape(k, WE, 'v', .22, .115), k.box(LED, (.115, .12, -.05), (.035, .14, .07), b=0)))
n55('musk', 'musk', None, rumpf=lambda k: (P.tunika(k, T, WE, 1.04, LED, True, st=WE), P.bandelier(k, 5)), kopf=lambda k: P.zoepfe(k, 'b', GO, HA55), arm=AR(WE, 'b', 1.04, ME, T), bein=bn(WE, 'b', None, 1.05), ruecken=lambda k: cape(k, WE, 'v', .26, .12, flare=1.45), gewehr=dict(L=.8, r=.014))
n55('guard', 'musk', {'bein': 'sword_1'}, rumpf=lambda k: (P.tunika(k, T, GE, 1.06, LED, True), P.guertel(k, 6, 1.08), P.loewe(k, 1.08)), kopf=P.g55, arm=AR(T, 'b', 1.06, GO), gewehr=dict(L=.7, r=.016, bay=True, ringe=2), ruecken=lambda k: P.kaba(k, SW, GO, .27, .13))
n55('skirm', 'skirm', None, rumpf=lambda k: (P.schamma(k, WE, T, 1.02, False, LED, unter=T, s=-1), P.guertel(k, 5)), kopf=lambda k: P.binde(k, 'c', None, GRAU, ROT), arm=AR(HT['c'], 'c', 1.02, ME), bein=bf('c', None, T), gewehr=dict(L=.94, r=.0135, ringe=4), ruecken=NIX)
n55('gren', 'gren', None, bombe=lambda k, H: P.tontopf(k, H, 1.2), rumpf=lambda k: (P.schamma(k, WE, T, 1.06, False, LED, unter=T), schuerze(k, LED, .14, .19, .1, .127)), kopf=lambda k: P.turban(k, 'a', WE, T, .03, HA55), arm=AR(WE, 'a', 1.06, LED), bein=bn(WE, 'a', LED2, 1.05))
n55('cuir', 'knight', {'*': 'knight'}, rumpf=lambda k: (P.tunika(k, T, GE, 1.05, ROT), P.panzerhemd(k, STA, 1.08), P.loewe(k, 1.12)), kopf=lambda k: P.maehnenhaube(k, 'd', None, T, 1.7), arm=AR(ROT2, 'd', 1.07, GO), schild=lambda k, p, ry: P.fellschild(k, p, ry, .15, T, WE2), lanze=lambda k, H: P.shotel(k, H, 1.3, .3, .4), ruecken=lambda k: P.kaba(k, ROT2, GO, .3, .14), ross=lambda k: (P.ross55(k, 0xe4dacb, 0x8a7c70, True), rossstirn(k, ROT))[0])
# ---------- Spezialeinheiten ----------
def kebero(k, p=(0, .265, .225), L=.42, r=.135):
    """Große kegelförmige Trommel quer vor dem Bauch: Holzkörper in Spielerfarbe, Felle an beiden Enden, Zickzack-Schnürung, Schulterriemen"""
    x, y, z = p; n = 10; a, b = r, r * .68; q = lambda t: a + (b - a) * t; kw = dict(rz=PI / 2)
    lat(k, [(q(0) * .9, 0), (q(0) * 1.06, .012), (q(.09) * 1.05, L * .09), (q(.09), L * .1), (q(.9), L * .9), (q(.92) * 1.05, L * .91), (q(1) * 1.06, L - .012), (q(1) * .9, L)], [WE2, 0xc9a37e, FELL, T, FELL, 0xc9a37e, WE2], n, (x + L / 2, y, z), cap=WE, m=None, **kw); k.add([(x + L / 2 + .006, y + math.cos(i / n * TAU) * a * .92, z + math.sin(i / n * TAU) * a * .92) for i in range(n)], [tuple(range(n))], WE)
    X = lambda t: x + L / 2 - L * t
    for i in range(n):
        A, B = (i + .5) / n * TAU, (i + 1) / n * TAU; [k.rod(GE, (X(s), y + math.cos(u) * (q(s) + .008), z + math.sin(u) * (q(s) + .008)), (X(e), y + math.cos(w) * (q(e) + .008), z + math.sin(w) * (q(e) + .008)), .006, 3) for s, u, e, w in ((.1, A, .9, B),)]
    [k.tube(ROT, [(e * L * .42, y + .1, z - .03), (e * .11, .4, .07), (e * .03, .438, -.02), (0, .42, -.085)], .013, 4) for e in (1, -1)]
def u_sp55a(k):
    h = 'd'; bn(WE, h, LED2, 1.03)(k); P.schamma(k, WE, T, 1.03, True, ROT, ende=False); P.loewe(k, .9); P.turban(k, h, WE, T, .05, GRAU, GO); cape(k, T, 't', .27, .122, flare=1.5); kebero(k)
    def ar(s):
        def g(k): H = arm(k, s, WE, 'v', skin=HT[h], w=1.04, E=(s * .085, -.07, .06), H=(s * .115, -.03, .19) if s > 0 else (s * .105, -.055, .2)); stulpe(GO, 1.02, .5, .7)(k, s, (s * .085, -.07, .06), H); oberarm(T, 1.03, .5, .9)(k, s, (s * .085, -.07, .06), H)
        return g
    arms(k, ar(1), ar(-1))
ALL['u_sp55a_v55'] = U(sparsam(u_sp55a, [G55, globals()]))
def wehschamma(k):
    """Schamma im Galopp: weiße Bahnen mit breitem Farbstreifen wehen nach hinten"""
    P0 = [(-.12, .41, -.04), (-.045, .425, -.075), (.045, .425, -.075), (.12, .41, -.04)]; P1 = [(-.17, .33, -.18), (-.06, .37, -.24), (.06, .35, -.235), (.17, .32, -.19)]; P2 = [(-.2, .25, -.33), (-.07, .32, -.4), (.07, .27, -.405), (.2, .27, -.33)]; P3 = [(-.22, .2, -.45), (-.075, .28, -.52), (.075, .22, -.53), (.22, .23, -.45)]
    for A, B, c in ((P0, P1, WE), (P1, P2, T), (P2, P3, WE)): two(k, A + B, [(i, i + 1, i + 5, i + 4) for i in range(3)], c, mt(c))
n55('sp55b', 'rider', None, rumpf=lambda k: (P.schamma(k, WE, T, 1.04, False, ROT, breit=.1, ende=False), P.loewe(k, .86)), kopf=lambda k: P.binde(k, 'a', ROT, HA55), arm=AR(WE, 'a', 1.06, GO, T), speer=lambda k, H: P.lanze55(k, H, 1.5, 1.2, T), schild=lambda k, p, ry: P.fellschild(k, p, ry, .165, T, FELL, 10, 5), ruecken=wehschamma, ross=lambda k: (P.ross55(k, 0x8f5a3a, 0x211714, sock=0xeee4d0, blesse=0xeee4d0), brust(k, T, .33, .327, False), [k.cone(ROT, (x, .335, .33), .02, -.07, 4) for x in (-.09, -.03, .03, .09)])[0], sitz=(WE, HT['a']))
