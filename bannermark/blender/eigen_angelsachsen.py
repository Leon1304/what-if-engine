# Eigene Truppen und Spezialeinheiten von Volk 58 Angelsachsen (Gruppe v58), nach dem Muster von eigen_araber.py: xbow Armbruster der Burh mit Setzschild auf dem Rücken · musk Schütze der Königshalle · guard Leibwache mit Goldhelm ·
# skirm Waldläufer mit Strohhut · gren Feuertopfwerfer der Torwache · cuir Thegn zu Pferd mit Schwert · u_sp58a Fyrdmann (Bauer mit Speer, Heugabel auf dem Rücken) · u_sp58b Königsthegn mit Maskenhelm
from eigen import *
import volk_angelsachsen as P
from volk_angelsachsen import V58 as v, G58, T, H58, HB58, HC58, HD58, BLO, ROT, BRA, GRAU, SCHW, CR, GRA, GRA2, GO, GO2, WAID, WAU, NAT, MOO, KRA, LED, LED2, HO, EIS, EIS2, STA, STR, STR2, bn, st, AS, KA, fl
from neuvolk import sparsam
from schlank import schlauch, stange, kiste, perle
ALL = {}
def n58(einheit, rolle, von=None, **feld): ALL[f'u_{einheit}_v58'] = U(sparsam(figur(Neu(v, von, **feld), rolle), [G58, globals()]))
n58('xbow', 'xbow', None, kopf=lambda k: P.spangen(k, EIS, LED, HB58, ROT, 1, .68, False, False), rumpf=lambda k: P.kittel(k, T, GO, 1.03, GRA2), bein=bn(WAID), ruecken=lambda k: P.rs(k, (0, .29, -.13), PI, .135, (T,) * 3 + (CR,) * 3, HO))
n58('musk', 'musk', None, gewehr=dict(L=.86, r=.0145, lunte=True, stock=0x7a4a28, metal=0x7d858d), kopf=lambda k: P.spangen(k, EIS2, GO, H58, BLO, 1, .68, False, False), rumpf=lambda k: (P.kittel(k, T, GO, 1.02, GRA2, True), beutel(k, LED)), arm=AS(T, GRA), bein=bn(CR, LED2, 1., GRA), ruecken=lambda k: P.umhang(k, T, .3, .13, CR, False))
n58('guard', 'musk', None, kopf=P.g58, rumpf=lambda k: P.kette(k, 1.05, lang=False), arm=KA(1.04, HC58), bein=bn(GRA, LED2, 1.02, CR), gewehr=dict(L=.66, r=.016, bay=True, stock=0x6a4426), ruecken=lambda k: P.umhang(k, T, .29, .13, GO, False))
n58('skirm', 'skirm', None, kopf=lambda k: P.strohhut(k, HD58, SCHW, 1, .185, STR, T), rumpf=lambda k: (P.kittel(k, T, CR, 1., LED), horn_(k)), arm=AS(T, MOO, 1., None, HD58), bein=bn(MOO, LED, 1., NAT), gewehr=dict(L=.92, r=.012, stock=0x6a4426), ruecken=lambda k: (P.umhang(k, MOO, .26, .12, None, False), guertelaxt(k)))
n58('gren', 'gren', None, bombe=lambda k, H: brandkrug(k, H, 0x9a5a34, GO, 1.15), kopf=lambda k: P.spangen(k, EIS, GO, HB58, ROT, 2, .68, True, False), rumpf=lambda k: (P.kette(k, 1.06, lang=False), schuerze(k, LED, .12, .13, .1, .125)), arm=a_(LED, None, 1.08, stulpe(EIS2, 1.12, .3, .8), HB58), ruecken=lambda k: (kiste(k, HO, (0, .18, -.14), (.18, .13, .08)), kiste(k, T, (0, .22, -.14), (.186, .03, .086), m='t'), [perle(k, 0x9a5a34, (q * .05, .33, -.14), .034) for q in (1, -1)]))
n58('cuir', 'knight', None, rumpf=lambda k: P.kette(k, 1.05, lang=False), kopf=lambda k: P.spangen(k, GO, GRA, H58, BRA, 1, .7, True, True), schild=lambda k, p, ry: P.rs(k, p, ry, .13, (T,) * 3 + (GO2,) * 3), lanze=lambda k, H: P.schwert58(k, H, .5), ruecken=lambda k: P.umhang(k, T, .22, .12, GO, False), ross=lambda k: P.pony(k, 0xd9d0c4, 0xf2ead8, GO, GRA2, True), sitz=(EIS2, LED2))
# ---------- Spezialeinheiten ----------
def heugabel(k):
    """Heugabel quer über dem Rücken, drei Zinken über der linken Schulter"""
    a, b = V3((.13, .08, -.115)), V3((-.15, .62, -.135)); d = (b - a).normalized(); q = V3((d.y, -d.x, 0)); stange(k, HO, a, b, .013, 5, anfang=True, ende=True); stange(k, HO, b - q * .06, b + q * .06, .012, 4, anfang=True, ende=True)
    for e in (1, 0, -1): p = b + q * .058 * e; schlauch(k, 0xc8a06a, [p, p + d * .09 + V3((0, 0, -.012)), p + d * .19 + V3((0, 0, .012))], [.011, .0095, .003], 4, ende=True)
def flicken(k): fl(k, [(.035, .15, .1115), (.08, .15, .0935), (.074, .2, .087), (.033, .2, .1025)], WAU); fl(k, [(-.08, .3, .071), (-.045, .3, .0835), (-.045, .34, .0835), (-.08, .34, .071)], KRA)
n58('sp58a', 'spear', None, kopf=lambda k: P.strohhut(k, HB58, ROT, 1, .19), rumpf=lambda k: (P.kittel(k, T, NAT, 1.05, LED, False, None, True, False, LED), flicken(k), kiste(k, LED, (.115, .14, .03), (.05, .075, .07))), arm=a_(NAT, None, 1.08, stulpe(T, 1.14, .02, .5), HB58), bein=bn(NAT, LED, 1.06, KRA), ruecken=heugabel, speer=lambda k, H: P.speer58(k, H, .98, .95, None, False), schild=lambda k, p, ry: P.rs(k, p, -.35, .13, (0xb8895a, 0xa87848), LED2))
n58('sp58b', 'sword', None, kopf=P.maske, rumpf=lambda k: (P.kette(k, 1.06, 0xa8b0b8), [k.ball(GO, (s * SX * 1.05, .412, 0), (.06, .042, .066), 0, 0, (0, 0, 0)) for s in (1, -1)]), arm=KA(1.06), bein=bn(GRA, LED2, 1.04, CR), klinge=lambda k, H: P.schwert58(k, H, .46), schild=lambda k, p, ry: (P.rs(k, p, -.35, .145, (T,) * 3 + (GRA,) * 3), gold(k, p, -.35, .145)), ruecken=lambda k: P.umhang(k, T, .33, .14, GO, True))
def gold(k, p, ry, r):
    """Vergoldete Beschläge auf dem Schildfeld: zwei Drachenleiber"""
    with k.at(p, ry): [two(k, [(q * .3 * r, .72 * r, .016), (q * .62 * r, .55 * r, .014), (q * .7 * r, .1 * r, .013), (q * .5 * r, .3 * r, .018)], [(0, 1, 3), (1, 2, 3)], GO2) for q in (1, -1)]
