# Eigene Truppen und Spezialeinheiten von Volk 67 Polynesier (Gruppe v67), nach dem Muster von eigen_araber.py: xbow Meister der Schleuder · musk Büchsenmann König Kamehamehas · guard Wache der Aliʻi · skirm Vogeljäger aus Tahiti ·
# gren Lavasteinwerfer · run Brandungsläufer · elit Krieger im Federhelm · u_sp67a Steinschleuderer · u_sp67b Navigator mit Steuerpaddel und Sternenkarte aus Stäben und Muscheln
from eigen import *
import volk_polynesier as P
from volk_polynesier import V67 as v, G67, T, H67, HB67, HC67, HD67, HA67, HA2, GRAU, TA, TA2, TA3, BAST, BAST2, GRUE, GRUE2, GRUE3, BLU, BLU2, GELB, HO, HO2, HO3, MU, STACH, LAV, LAV2, EIS, LED, LED2, MES, bf, bfb, SO, NA, NB, fl, ein
from neuvolk import sparsam
from schlank import schlauch, stange, kiste, perle, rohr
ALL = {}
def n67(einheit, rolle, von=None, **feld): ALL[f'u_{einheit}_v67'] = U(sparsam(figur(Neu(v, von, **feld), rolle), [G67, globals()]))
n67('xbow', 'gren', {'*': 'xbow'}, rumpf=lambda k: (P.tapa(k, T, TA3, 1.05, TA, False, (TA,)), P.schulterwurf(k, TA, -1, 1.05, TA2), P.steinbeutel(k)), kopf=P.kopf_(HB67, HA2, .1, bl=(GELB, BLU)), arm=NB(HB67, 1.06), bein=bf(HB67, GRUE2), bombe=lambda k, H: P.schleuder(k, H, 1.15, MU))
n67('musk', 'musk', None, rumpf=lambda k: (P.jacke(k, T, 1.04, TA, MES, GELB), [strap(k, s, 0xf6f4ee, .024, f=1.07) for s in (1, -1)], kiste(k, LED2, (-.114, .16, 0), (.045, .065, .085), ohne=())), kopf=lambda k: P.federhelm(k, HB67, HA67, T), arm=SO(T, GELB, 1.03, HB67), bein=lambda k: hose(k, TA, HB67, 1.02), gewehr=dict(L=.8, r=.0135, bay=False, stock=0x7a4a28, metal=0x7d868e), ruecken=NIX)
n67('guard', 'musk', None, rumpf=lambda k: (P.jacke(k, T, 1.05, TA, MES, GELB), strap(k, 1, 0xf6f4ee, .026, f=1.09)), kopf=lambda k: P.federhelm(k, HC67, HA67, T, GELB, 1.15), arm=SO(T, GELB, 1.05, HC67), bein=bf(HC67, GELB), gewehr=dict(L=.68, r=.0145, bay=True, stock=0x6a4426), ruecken=lambda k: (P.umhang(k, T, .29, 1., GELB, None, kragen_=False, mond=GELB, innen=TA), P.fkragen(k, 1.04)))
def federn_(k):                                                          # Beute des Vogeljägers: lange Schwanzfedern im Gürtel
    [fl(k, [(.1, .23, -.05 + i * .02), (.135 + i * .01, .15, -.07 + i * .03), (.15 + i * .012, .06, -.1 + i * .045), (.12 + i * .01, .14, -.08 + i * .03)], c) for i, c in enumerate((BLU2, GELB, BLU))]
n67('skirm', 'skirm', None, rumpf=lambda k: (P.tapa(k, T, TA3, 1., TA, False, (TA,)), P.patronen(k), federn_(k)), kopf=lambda k: (P.haare(k, HD67), P.kranz(k, C=(GRUE3, GRUE, GRUE2), l=.085, n=10, bl=(BLU2,))), arm=NB(HD67), bein=bfb(HD67), gewehr=dict(L=.86, r=.0125, stock=0x5a3822), ruecken=lambda k: P.umhang(k, GRUE3, .22, .92, GRUE2, None, fransen=True, kragen_=False))
n67('gren', 'gren', None, rumpf=lambda k: (P.tapa(k, TA, T, 1.1, LED, False, (TA,)), P.schulterwurf(k, T, -1, 1.1, TA2)), kopf=lambda k: P.stirnband(k, HB67, HA67, T, .1), arm=NA(HB67, T, 1.14), bein=bf(HB67, BAST), bombe=lambda k, H: P.lavastein(k, H, 1.15), ruecken=lambda k: (lat(k, [(.062, 0), (.082, .13)], BAST2, 7, (0, .23, -.145), cap=HO2), lat(k, [(.073, .045), (.0775, .085)], T, 7, (0, .23, -.145), cap=False, m='t'), [perle(k, LAV2, (x, .37, -.145), .042) for x in (.035, -.035)]))
RU = lambda f: P.neig(f, .12)
n67('run', 'sword', None, rumpf=RU(lambda k: (P.tapa(k, T, WAS := 0x3fb0ba, .98, TA, False, (TA,)), P.muschelkette(k))), kopf=RU(lambda k: P.stirnband(k, HD67, HA67, TA, .08, True, BLU)), arm=NA(HD67, TA), bein=bf(HD67, TA), klinge=lambda k, H: P.paddelkeule(k, H, .4, .95, .05, HO3), ruecken=RU(lambda k: P.umhang(k, T, .16, .86, TA, None, kragen_=False, fransen=True)))
n67('elit', 'sword', None, rumpf=lambda k: (P.tapa(k, TA, T, 1.07, GELB, False, (GELB,)), P.muschelkette(k, 1.1)), kopf=lambda k: P.federhelm(k, H67, HA67, T, GELB, 1.25), arm=NA(H67, GELB, 1.1), bein=bf(H67, GELB), klinge=lambda k, H: P.haikeule(k, H, .54, 1.08), ruecken=lambda k: (P.umhang(k, T, .33, 1.06, GELB, None, kragen_=False, mond=GELB, innen=TA), P.fkragen(k, 1.08)))
# ---------- Spezialeinheiten ----------
n67('sp67a', 'gren', {'*': 'xbow'}, rumpf=lambda k: (P.tapa(k, TA, T, 1.03, BAST, False, (TA,)), P.bastrock(k, T, BAST, 1.03, 10), P.schulterwurf(k, T, 1, 1.03, TA2), P.steinbeutel(k)), kopf=lambda k: P.stirnband(k, HC67, HA67, T, .14, True, MU), arm=NA(HC67, T, 1.06), bein=bfb(HC67), bombe=lambda k, H: P.schleuder(k, H, 1.25, MU), ruecken=lambda k: P.umhang(k, T, .17, .9, BAST, None, fransen=True, kragen_=False))
def u_sp67b(k):
    """Navigator: älterer Mann im langen Rindenbastumhang, Steuerpaddel aufrecht in der Rechten, in der Linken die Stabkarte mit Muscheln"""
    haut = HB67; bf(haut)(k); P.tapa(k, T, TA, 1.05, TA2, True, (TA2, TA3)); P.haare(k, haut, GRAU, .15); P.kranz(k, bl=(BLU2, GELB)); bart(k, GRAU, .05, .046); P.umhang(k, TA, .335, 1.1, T, TA, A=1.3, streif=T); P.muschelkette(k, 1.1)
    def R(k):
        H = arm(k, 1, haut, 'v', haut, E=(.05, -.09, .02), H=(.075, -.1, .12), w=1.04); oberarm(T, 1.05)(k, 1, (.05, -.09, .02), H); x, y, z = H; stange(k, HO3, (x, y - .27, z), (x, y + .42, z), .015, 5, anfang=True)
        with k.at((x, y + .38, z), .35): P.brett_(k, [(-.016, 0), (.016, 0), (.062, .1), (.066, .3), (0, .4), (-.066, .3), (-.062, .1)], .022, HO); [(ein(k, [(a * e, b, e * .0125) for a, b in ((-.05, .13), (.05, .13), (.052, .25), (-.052, .25))], T, 't'), ein(k, [(a * e, b, e * .017) for a, b in ((-.035, .14), (.035, .14), (0, .235))], TA)) for e in (1, -1)]
    def L(k):
        E, H = (-.05, -.09, .03), (-.03, -.055, .15); arm(k, -1, haut, 'v', haut, E=E, H=H, w=1.04); oberarm(T, 1.05)(k, -1, E, H)
        with k.at((H[0], H[1] - .03, H[2] + .035), -.12, 1, -.95):
            w, h = .125, .165; S = lambda a, b, r=.0065: stange(k, HO3, (*a, 0), (*b, 0), r, 3); [S(a, b) for a, b in (((-w, 0), (w, 0)), ((-w, h), (w, h)), ((-w, 0), (-w, h)), ((w, 0), (w, h)), ((-w, 0), (w, h)), ((-w, h), (w, 0)))]; schlauch(k, HO, [(-w, h * .3, .004), (0, h * .55, .004), (w, h * .3, .004)], [.006] * 3, 3); [perle(k, c, (x * w, y * h, .008), .0165) for x, y, c in ((-.6, .8, MU), (0, .52, GELB), (.55, .78, MU), (.62, .22, MU), (-.45, .2, MU))]
    arms(k, R, L, w=1.05)
ALL['u_sp67b_v67'] = U(sparsam(u_sp67b, [G67, globals()]))
for s in ('', '_1'): ALL[f'u_archer_v67{s}'] = U(sparsam(P.WERFER['archer' + s], [G67, globals()]))      # Speerwerfer von Hawaiʻi: beide Ausbaustufen mit der Wurfhaltung
