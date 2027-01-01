# Eigene Truppen und Spezialeinheiten von Volk 59 Māori (Gruppe v59), nach dem Muster von eigen_araber.py: xbow Speerwerfer vom Wall · musk Schütze der Ngā Pū mit Uniformjacke und Umhang · guard Wächter des Pā ·
# skirm Buschläufer im Farngrün · gren Glutkörbchenwerferin · run Tūtei (Läufer) · elit Rangatira mit Federmantel und Grünsteinkeule · u_sp59a Kämpfer mit Patu, Umhang um den Arm · u_sp59b Haka-Führer im langen Federmantel
from eigen import *
import volk_maori as P
from volk_maori import V59 as v, G59, T, H59, HB59, HC59, HD59, HA59, HA2, GRAU, FL, FL2, FL3, SCH, ROT, ROT2, WEI, GST, GST2, KIW, KIW2, KER, HO, HO2, BEI, MAR, MAR2, EIS, LED, LED2, MES, bf, SO, NA, fl, ein
from neuvolk import sparsam
from schlank import schlauch, stange, kiste, perle, rohr
ALL = {}
def n59(einheit, rolle, von=None, **feld): ALL[f'u_{einheit}_v59'] = U(sparsam(figur(Neu(v, von, **feld), rolle), [G59, globals()]))
def farn(k, x, y, z, s=1., ry=0, c=0x4f8a46):
    """Farnwedel als Tarnung"""
    with k.at((x, y, z), ry, s, -.5): fl(k, [(-.006, 0, 0), (.006, 0, 0), (.036, .06, 0), (.03, .1, 0), (0, .19, 0), (-.03, .1, 0), (-.036, .06, 0)], c)
n59('xbow', 'gren', {'*': 'xbow'}, rumpf=lambda k: (P.weste(k, FL2, T, 1.05, T, (FL, SCH)), P.anhaenger(k, 1.1)), kopf=lambda k: P.haarknoten(k, HB59, HA59, 2, True, T), arm=NA(HB59, T, 1.06), bein=bf(HB59, T), bombe=lambda k, H: P.wurfspeer(k, H, 1.02, BEI, T, HO2), ruecken=lambda k: P.korowai(k, T, .19, .9, None, False, kragen_=False))
n59('musk', 'musk', None, rumpf=lambda k: (P.jacke(k, MAR, 1.03, T, MES, ROT, LED2), P.karo(k, 1.03, (WEI, ROT)), strap(k, 1, WEI, .026, f=1.07), kiste(k, LED2, (-.114, .16, .0), (.045, .065, .085), ohne=())), kopf=lambda k: P.muetze59(k, HB59, MAR2, T, HA59, 2), arm=SO(MAR, WEI, 1.02, HB59), bein=bf(HB59, T), gewehr=dict(L=.8, r=.0135, bay=False, stock=0x7a4a28, metal=0x7d868e), ruecken=lambda k: P.korowai(k, T, .29, 1., SCH, True, kragen_=True))
n59('guard', 'musk', None, rumpf=lambda k: (P.jacke(k, T, 1.05, SCH, MES, WEI, LED2, WEI), strap(k, 1, WEI, .026, f=1.09), P.anhaenger(k, 1.18)), kopf=lambda k: P.haarknoten(k, HC59, HA59, 3, True, ROT), arm=SO(T, WEI, 1.05, HC59), bein=bf(HC59, WEI), gewehr=dict(L=.68, r=.0145, bay=True, stock=0x6a4426), ruecken=lambda k: P.federn(k, (KIW, KIW2), .29, 1., saum=WEI, rein=3, kragen_=None))
n59('skirm', 'skirm', None, rumpf=lambda k: (P.jacke(k, 0x5c6a48, 1., T, HO, FL, SCH), P.patronen(k)), kopf=lambda k: (P.tuch59(k, HD59, T, HA59, 0, False), farn(k, .06, .59, -.03, .9, -.4), farn(k, -.05, .6, -.03, .8, .5, 0x6aa352)), arm=SO(0x5c6a48, FL2, 1., HD59), bein=bf(HD59, FL2), gewehr=dict(L=.86, r=.0125, stock=0x5a3822), ruecken=lambda k: (P.korowai(k, 0x6a7a44, .2, .92, FL2, False, kragen_=False), farn(k, .05, .3, -.13, 1.1, PI), farn(k, -.06, .28, -.13, 1., PI, 0x6aa352)))
n59('gren', 'gren', None, rumpf=lambda k: (P.pari(k, T, T, 1.03, True, (FL2, ROT2)), schuerze(k, LED, .12, .14, .1, .122)), kopf=lambda k: P.langhaar(k, HB59, HA59, ROT, 0, .1), arm=NA(HB59, T, 1.05), bein=bf(HB59, FL2, FL2), bombe=lambda k, H: P.glutkorb(k, H, 1.15), ruecken=lambda k: (lat(k, [(.065, 0), (.08, .13)], FL2, 7, (0, .23, -.145), cap=HO2), lat(k, [(.0725, .045), (.0765, .085)], T, 7, (0, .23, -.145), cap=False, m='t')))
RU = lambda f: P.neig(f, .12)
n59('run', 'sword', None, rumpf=RU(lambda k: (P.weste(k, FL2, T, .98, T, (FL, SCH)))), kopf=RU(lambda k: P.haarknoten(k, HD59, HA59, 2, False, WEI)), arm=NA(HD59, WEI), bein=bf(HD59, WEI), klinge=lambda k, H: P.patu(k, H, HO, .27), schild=NIX, ruecken=RU(lambda k: (P.korowai(k, T, .17, .88, None, False, kragen_=False), schlauch(k, [HO, 0xf0dcc0], [(.09, .18, -.1), (.1, .22, -.11), (.12, .29, -.12)], [.01, .02, .045], 6, ende=True))))
n59('elit', 'sword', None, rumpf=lambda k: (P.pari(k, T, SCH, 1.06, True, (WEI, ROT)), P.anhaenger(k, 1.12)), kopf=lambda k: P.haarknoten(k, H59, GRAU, 3, True, ROT), arm=SO(T, WEI, 1.05), bein=bf(H59, T), klinge=lambda k, H: P.patu(k, H, GST, .26, 1.08), schild=NIX, ruecken=lambda k: P.federn(k, (KIW, KER, KIW2), .325, 1.05, saum=T, rein=4, kragen_=T))
# ---------- Spezialeinheiten ----------
n59('sp59a', 'sword', None, rumpf=lambda k: (P.weste(k, SCH, T, 1.05, T, (FL, ROT)), P.anhaenger(k, 1.12)), kopf=lambda k: P.haarknoten(k, HB59, HA59, 2, True, T), arm=NA(HB59, T, 1.1), bein=bf(HB59, T), klinge=lambda k, H: P.patu(k, H, GST, .28, 1.12), schild=lambda k, p, ry: P.armwickel(k, p, -.3, T, True, .26, .2), ruecken=NIX)
def breit(haut=H59, band=T):
    """Breiter, tiefer Stand: Füße 0,3 auseinander, Drehpunkte an der Hüfte"""
    def f(k):
        for i, s in enumerate((1, -1)):
            with k.part(f'leg{i}', (s * .052, HIP, 0)): stange(k, haut, (0, .012, 0), (s * .066, -.075, .016), .046, 5, .86); stange(k, haut, (s * .066, -.07, .016), (s * .095, -.165, 0), .036, 5, .86); kiste(k, haut, (s * .098, -.19, .02), (.06, .036, .108), (0, s * .3, 0), ohne=(0,)); rohr(k, band, (s * .083, -.125, .006), .039, .03, 5, 1.05, m=mt(band))
    return f
def frei(k):                                                             # linker Arm frei, Hand offen nach vorn
    H = arm(k, -1, HC59, 'v', HC59, E=(-.075, -.05, .02), H=(-.12, .02, .105), w=1.08); oberarm(T, 1.05)(k, -1, (-.075, -.05, .02), H); kiste(k, HC59, (H[0] - .006, H[1] + .012, H[2] + .012), (.05, .06, .02), (.25, .2, .2), ohne=()); [stange(k, HC59, (H[0] - .02 + i * .018, H[1] + .06, H[2] + .026), (H[0] - .034 + i * .022, H[1] + .1, H[2] + .036), .0085, 3, .8) for i in range(3)]
def u_sp59b(k):
    """Haka-Führer: langer Federmantel in Spielerfarbe, breiter Stand, Taiaha in der Rechten, die Linke offen vor dem Volk"""
    breit(HC59, WEI)(k); P.pari(k, T, SCH, 1.07, True, (WEI, ROT)); P.anhaenger(k, 1.12); P.haarknoten(k, HC59, HA59, 3, True, ROT); P.federn(k, (T, T, KIW, T), .345, 1.14, A=1.35, saum=WEI, rein=5, kragen_=T)
    def R(k): H = arm(k, 1, HC59, 'v', HC59, w=1.08); oberarm(T, 1.05)(k, 1, (.03, -.095, 0), H); P.taiaha1(k, H, 1.2)
    arms(k, R, frei, w=1.07)
ALL['u_sp59b_v59'] = U(sparsam(u_sp59b, [G59, globals()]))
for s in ('', '_1'): ALL[f'u_archer_v59{s}'] = U(sparsam(P.WERFER['archer' + s], [G59, globals()]))      # Kōtaha-Werfer: beide Ausbaustufen mit der Wurfhaltung
