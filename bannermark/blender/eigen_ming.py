# Eigene Truppen und Spezialeinheiten von Volk 24 Chinesen (Ming), Gruppe v24, nach dem Muster von eigen_perser.py: xbow Shenbi-Schütze · musk Vogelbüchsner · guard Jinyiwei (Brokatgarde) · skirm Guangxi-Jäger ·
# gren Donnerbombenwerfer · drag Dreirohrreiter · cuir Reiter der Fünf Lager · u_sp24a Feuerlanzenträger · u_sp24b Wolfsbürstenträger
from eigen import *
import volk_ming as M24
from volk_ming import V24 as v, WEIS, KREM, SCHW, ROT24, GEL, BLA, JAD, EIS, EIS2, LED24, HOL24, KL, G24, mantel, hanfu, bergpanzer, helm24, quastenhut, netz, kegelhut
from neuvolk import sparsam
ALL = {}
def n24(einheit, rolle, von=None, **feld): ALL[f'u_{einheit}_v24'] = U(sparsam(figur(Neu(v, von, **feld), rolle), [G24, globals()]))
n24('xbow', 'xbow', {'*': 'archer_1'}, armbrust=lambda k, H: (M24.xbow(k, H), k.box(GEL, (H[0] - .02, H[1] + .015, H[2] + .23), (.05, .06, .02), b=0)), rumpf=lambda k: mantel(k, BLA, 1.04, T, GEL, T, False), arm=a_(BLA, zier=stulpe(EIS)), kopf=lambda k: helm24(k, EIS, GEL, T, .06), ruecken=lambda k: M24.kocher(k, 2))
n24('musk', 'musk', None, rumpf=lambda k: (mantel(k, T, 1.03, ROT24, GEL, SCHW), [lat(k, [(.016, 0), (.016, .06)], LED24, 5, (x, .27 - abs(x) * .6, .092), cap=KREM) for x in (-.06, .06)], horn_(k)), arm=a_(ROT24, zier=stulpe(SCHW)), kopf=lambda k: quastenhut(k, T, ROT24, .165), gewehr=dict(L=.86, r=.013, lunte=True, stock=0x8a4a2a), ruecken=lambda k: deckenrolle(k, WEIS))
def brokat(k): mantel(k, GEL, 1.05, T, ROT24, ROT24, False); [two(k, [(q * .02, .24, .088), (q * .07, .3, .082), (q * .03, .34, .09), (q * .075, .4, .076), (q * .05, .39, .08), (q * .012, .33, .092)], [(0, 1, 2, 3, 4, 5)], T, 't') for q in (1, -1)]; lat(k, [(.15, .14), (.146, .175)], T, 8, s=(1, 1, .82), cap=False, m='t')
n24('guard', 'musk', {'arm': 'sword_1'}, rumpf=lambda k: (brokat(k), strap(k, 1, SCHW, .024, f=1.08)), kopf=M24.g24, arm=a_(GEL, None, 1.05, stulpe(T, 1.08)), bein=lambda k: hose(k, ROT24, SCHW), gewehr=dict(L=.7, r=.017, bay=True, stock=0x3a2a1e), ruecken=lambda k: k.beam(0x3a2a22, (-.12, .12, -.12), (.12, .52, -.12), .03, .03, 0))
n24('skirm', 'skirm', None, rumpf=lambda k: (hanfu(k, 0x3d5a72, SCHW, 1., ROT24, False, T), strap(k, 1, LED24, .024), horn_(k), beutel(k, LED24)), arm=a_(0x3d5a72, zier=stulpe(T)), kopf=lambda k: (netz(k, T, 0x2c3d50), k.cyl(0x2c3d50, (0, .6, -.004), .115, .05, 8, 1.06)), bein=lambda k: hose(k, 0x3d5a72, STRAW2), gewehr=dict(L=.86, r=.012, stock=HOL24), ruecken=lambda k: ruecklast(k, STRAW2, (.13, .1, .05), .27))
n24('gren', 'gren', None, bombe=lambda k, H: (M24.bombe24(k, H), k.cyl(T, (H[0], H[1] - .045, H[2] + .045), .064, .025, 8, m='t')), rumpf=lambda k: (mantel(k, SCHW, 1.06, T, GEL, LED24), schuerze(k, LED24, .13, .17, .1, .13), [k.ball(0x3a3f45, (x, .2, .13), .032, 0) for x in (-.06, .06)]), kopf=lambda k: helm24(k, EIS2, GEL, T, .05, ROT24))
def dreirohr(k, p, **kw):
    """Sanyanchong: drei Eisenläufe um einen Holzschaft"""
    M24.musket(k, p, L=.4, r=.02, stock=HOL24, metal=EIS2); x, y, z = p; [k.rod(EIS2, (x + a, y + b, z + .08), (x + a, y + b, z + .46), .018, 5) for a, b in ((.022, .035), (-.022, .035))]; [k.cyl(GEL, (x, y + .022, z + u), .046, .02, 7, 1, (PI / 2, 0, 0)) for u in (.14, .4)]
n24('drag', 'drag', None, flinte=dreirohr, gewehr=None, rumpf=lambda k: (mantel(k, T, 1.03, SCHW, GEL, LED24), schulter(k, EIS2), strap(k, 1, ROT24, .026)), kopf=lambda k: helm24(k, EIS2, GEL, BLA, .07), ross=lambda k: M24.ross24(k, 0x9a6a40, sock=0xeee4d0))
n24('cuir', 'knight', {'*': 'knight'}, rumpf=lambda k: (mantel(k, WEIS, 1.05, T, GEL, ROT24, False), bergpanzer(k, 1.08, 0xd2d7dc, EIS)), kopf=lambda k: helm24(k, 0xd2d7dc, GEL, T, .18), schild=NIX, lanze=lambda k, H: M24.dadao(k, H, .56), ruecken=lambda k: M24.cape(k, T, 't', .28, .13, flare=1.5), ross=lambda k: (M24.ross24(k, 0x3a2a22, 0x1c1512, True), brust(k, EIS, .28, .315, True), rossstirn(k, EIS, ROT24))[0])
# ---------- Spezialeinheiten ----------
def feuerlanze(k, H):
    """Huoqiang: Speer, unter der Klinge zwei Papprohre mit Pulver, eines glimmt"""
    b, a = schaft(k, H, 1.06, -.24, HOL24, .014); klinge_(k, b, a, [(-.012, -.02), (.012, -.02), (.036, .05), (0, .2), (-.036, .05)], KL, .012); M24.quast(k, b); d = (Vector((0, math.cos(a), math.sin(a)))); e = Vector((.034, 0, 0)); B = Vector(b)
    for q in (1, -1): k.rod(0xd9b070, B - d * .34 + e * q, B - d * .03 + e * q, .026, 6); k.rod(T, B - d * .27 + e * q, B - d * .2 + e * q, .0285, 6, m='t'); k.rod(ROT24, B - d * .09 + e * q, B - d * .05 + e * q, .0285, 6)
    k.ball(0xffb04a, tuple(B - d * .015 + e), .024, 0, m='g'); k.ball(0xff7a2a, tuple(B + d * .02 + e), .015, 0, m='g')
Vector = __import__('mathutils').Vector
n24('sp24a', 'spear', {'*': 'spear'}, speer=feuerlanze, schild=NIX, rumpf=lambda k: (hanfu(k, ROT24, T, 1.03, SCHW, False, GEL), schuerze(k, LED24, .13, .18, .1, .118), strap(k, 1, LED24, .03), [lat(k, [(.02, 0), (.02, .09)], 0xd9b070, 5, (x, .15, -.115), cap=ROT24) for x in (-.05, 0, .05)]), kopf=lambda k: (netz(k, T, T), k.box(LED24, (0, .515, .09), (.17, .02, .03), b=0)), arm=a_(ROT24, None, 1.05, stulpe(LED24, 1.12)), bein=lambda k: hose(k, SCHW, LED24, 1.04))
def wolfsbuerste(k, H):
    """Langxian: Bambusstange mit allen Ästen, Eisenspitze, Dornen und Tuchfetzen"""
    b, a = schaft(k, H, 1.3, -.34, 0x9aa04e, .019); klinge_(k, b, a, [(-.014, -.02), (.014, -.02), (.036, .05), (0, .2), (-.036, .05)], KL, .014); d = Vector((0, math.cos(a), math.sin(a))); B = Vector(b); s = Vector((0, -math.sin(a), math.cos(a)))
    for i in range(16):
        t = .04 + i * .042; w = i * 2.4; l = .13 + .012 * i; q = Vector((1, 0, 0)) * math.sin(w) + s * math.cos(w); p0 = B - d * t; p1 = p0 + q * l + d * l * .75; k.rod(0x8f9f4a if i % 2 else 0xb8ab5a, tuple(p0), tuple(p1), .009, 3, .5); e = q.cross(d) * .022; m = p0 + (p1 - p0) * .6
        two(k, [tuple(m - e), tuple(m + e), tuple(p1 + d * .05)], [(0, 1, 2)], T if i % 5 == 2 else 0x7fa04a, 't' if i % 5 == 2 else 'v'); i % 3 == 0 and k.cone(KL, tuple(p1), .014, .05, 3)
n24('sp24b', 'spear', {'*': 'spear_1'}, speer=wolfsbuerste, schild=NIX, rumpf=lambda k: (mantel(k, T, 1.08, GEL, GEL, ROT24, False), bergpanzer(k, 1.09)), kopf=lambda k: helm24(k, EIS, GEL, ROT24, .1), arm=a_(T, None, 1.08, stulpe(EIS, 1.12)), ruecken=lambda k: M24.cape(k, BLA, 'v', .24, .12))
