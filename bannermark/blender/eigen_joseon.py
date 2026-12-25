# Eigene Truppen und Spezialeinheiten von Volk 21 Joseon (Gruppe v21), nach dem Muster von eigen.py und spezial.py:
# musk Tigerjäger mit langer Büchse · guard Palastwache mit Mondsichel auf dem Rücken · skirm Wurfpfeilschütze der Berge · gren Bombenwerfer · cuir schwerer Reiter im Nietenmantel
# u_sp21a Paengbae (Schildkämpfer mit bemaltem Rundschild) · u_sp21b Kriegermönch (Stab, leuchtende Laterne)
from eigen import *
from eigen import M as _M
import volk_joseon as J
from volk_joseon import T, WEI, CRE, SCH, FILZ, ROT, BLAU, GELB, GRUN, EIS, EIS2, LED, HOL, V21 as v
vor = set(_M)
def tigerfell(k): cape(k, 0xd08a3a, 'v', .24, .11); [k.box(0x2a1c14, (x, y, z), (.05, .014, .008), (.25, 0, q), b=0) for x, y, z, q in ((-.045, .36, -.106, .3), (.045, .34, -.112, -.3), (-.04, .28, -.135, .3), (.05, .26, -.142, -.3), (0, .22, -.158, 0))]
def ruecken_woldo(k): k.rod(ROT, (-.12, .1, -.13), (.11, .6, -.135), .013, 5); two(k, [(.09, .56, -.14), (.12, .62, -.14), (.2, .66, -.14), (.24, .78, -.14), (.17, .74, -.14), (.12, .68, -.14)], [(0, 1, 2, 3, 4, 5)], 0xdfe4e8)
neu(v, 'musk', 'musk', {'bein': 'archer_1'}, rumpf=lambda k: (J.weste(k, FILZ, 1.03, None, LED, WEI, False), k.cyl(T, (0, .2, 0), .118, .05, 8, 1, m='t', sq=.8), beutel(k, LED), horn_(k)), kopf=lambda k: J.gat(k, SCH, .15, .08, None), ruecken=tigerfell, gewehr=dict(L=.84, r=.014, lunte=True, stock=0x5a3a24))
neu(v, 'guard', 'musk', {'arm': 'sword_1', 'bein': 'sword_1'}, rumpf=lambda k: (J.nietenmantel(k, T, 1.07, ROT), strap(k, 1, WEI, .026, f=1.08)), kopf=J.g21, ruecken=ruecken_woldo, gewehr=dict(L=.72, r=.017, bay=True, stock=0x3a2a1e))
neu(v, 'skirm', 'skirm', {'bein': 'archer', 'arm': 'archer'}, rumpf=lambda k: (J.jacke(k, WEI, T, 1., LED, False, T), strap(k, 1, LED, .024), horn_(k)), kopf=lambda k: J.strohhut(k, 0xb99a58, .16), ruecken=lambda k: J.kocher(k, 3))
neu(v, 'gren', 'gren', {'arm': 'keg', 'bein': 'keg'}, bombe=lambda k, H: brandkrug(k, H, 0x3a3f45, GELB, 1.1), kopf=lambda k: J.filzhut(k, 0x5a2a24, .15, None, None, GELB), rumpf=lambda k: J.weste(k, T, 1.05, ROT, SCH, CRE, False), rumpf_plus=lambda k: ([k.ball(0x3a3f45, (q * .06, .17, .125), .034, 0) for q in (1, -1)], strap(k, -1, SCH, .03, f=1.05)))
neu(v, 'cuir', 'knight', {'*': 'knight'}, rumpf=lambda k: (J.nietenmantel(k, SCH, 1.09, T), J.schuppen(k, 1.08, EIS, SCH)), kopf=lambda k: J.helm21(k, SCH, EIS, T), schild=NIX, ruecken=NIX, ross=lambda k: (J.ross21(k, 0x3a2a22, 0x1c1512, True, sock=0xeee4d0), brust(k, EIS2, .28, .31, True), rossstirn(k, EIS, None))[0])
# ---------- Spezialeinheiten ----------
def schild_pb(k, p, ry): J.paengbae(k, (p[0], p[1] + .01, p[2] + .02), -.3, .2)
_M['u_sp21a_v21'] = U(figur(Neu(v, {'*': 'sword_1'}, schild=schild_pb, klinge=lambda k, H: J.saebel21(k, H, .42), arm=a_(ROT, None, 1.06, stulpe(SCH, 1.08, .25, .9)), bein=lambda k: hose(k, SCH, SCH, 1.05, ROT), ruecken=lambda k: two(k, [(-.02, .22, -.1), (.02, .22, -.1), (.035, .04, -.17), (-.035, .04, -.17)], [(0, 1, 2, 3)], 0xd08a3a),
    rumpf=lambda k: (torso(k, 0xd9963e, 'v', 0xd9963e, 'v', T, 1.07), [k.box(0x2a1c14, (x, y, .083), (.055, .014, .008), (0, 0, q), b=0) for x, y, q in ((-.045, .385, .35), (.045, .385, -.35), (-.045, .33, .35), (.045, .33, -.35))], lappen(k, SCH, 7, 1.06, .09, .004, .22), schulter(k, SCH, (.066, .04, .074), 1.04)),
    kopf=lambda k: (J.kopf21(k), glocke(k, [(.1, .545), (.104, .6), (.08, .66), (0, .685)], 0xd9963e, 8), nackentuch(k, 0xd9963e, .56, .13, .098, .12, .03, 4, 1.2), [k.cone(0xd9963e, (q * .06, .65, -.01), .03, .06, 4) for q in (1, -1)], [k.box(0x2a1c14, (x, y, z), (.05, .012, .01), (-.5, 0, q), b=0) for x, y, z, q in ((-.035, .625, .083, .3), (.035, .625, .083, -.3))], k.box(T, (0, .553, .1), (.15, .022, .02), b=0, m='t'))), 'sword'))
def ringstab(k, H, L=1.12):
    """Rasselstab der Mönche: langer Stab, Bronzekopf mit Ringen, darunter das Heilerlicht"""
    b, a = schaft(k, H, L, -.36, HOL, .0155); x, y, z = b; k.cyl(GELB, (x, y - .02, z), .024, .04, 6); k.tube(0xd9a93a, [(x, y, z), (x - .06, y + .05, z), (x - .055, y + .12, z), (x, y + .155, z), (x + .055, y + .12, z), (x + .06, y + .05, z), (x, y, z)], .0095, 4)
    [k.tube(0xe8c868, [(x + q * .056, y + .075, z), (x + q * .085, y + .05, z + .01), (x + q * .075, y + .015, z), (x + q * .05, y + .035, z - .01), (x + q * .056, y + .075, z)], .006, 3) for q in (1, -1)]; k.cone(GELB, (x, y + .15, z), .015, .05, 4); licht(k, (x, y + .075, z), .032); k.cyl(T, (x, y - .11, z - .01), .022, .06, 5, m='t')
def moench(k):
    head(k, J.H21, HA_, hairs=False); k.ball(0xb7a08c, (0, .555, -.012), (.0835, .062, .08), 1, 0, (0, 0, 0), jit=.02)
HA_ = 0x5a4a40
def huckehut(k): lat(k, [(.15, 0), (.05, .07), (0, .095)], [STRAW2, STRAW], 9, (0, .32, -.09), rx=-PI / 2 - .12)
_M['u_sp21b_v21'] = U(figur(Neu(v, {'*': 'spear'}, speer=ringstab, schild=NIX, arm=a_(0x8d9096, None, 1.04, stulpe(WEI, 1.05)), bein=lambda k: hose(k, 0x8d9096, STRAW2, 1.06, WEI), kopf=moench, ruecken=lambda k: huckehut(k),
    rumpf=lambda k: (torso(k, 0x8d9096, 'v', 0x8d9096, 'v', 0x5a4a40, 1.05, True), two(k, [(.085, .435, .02), (.05, .44, .055), (-.085, .24, .1), (-.105, .16, .11), (-.03, .15, .128), (.03, .27, .1), (.105, .4, .05)], [(0, 1, 2, 5, 6), (2, 3, 4, 5)], 0xb0402e), two(k, [(.1, .42, -.03), (.03, .43, -.07), (-.1, .22, -.095), (-.04, .16, -.125), (.1, .3, -.085)], [(0, 1, 2, 3, 4)], 0xb0402e), lat(k, [(.13, .185), (.13, .215)], T, 8, s=(1, 1, .82), cap=False), [k.ball(0x6a3a24, (math.sin(a) * .07, .385 - .06 * math.cos(a) ** 2 * (math.cos(a) > 0), .055 + .035 * math.cos(a)), .013, 0) for a in (-1.2, -.7, -.25, .25, .7, 1.2)])), 'spear'))
ALL = {n: _M[n] for n in _M if n not in vor}
