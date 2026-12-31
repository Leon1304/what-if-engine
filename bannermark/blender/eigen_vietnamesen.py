# Eigene Truppen und Spezialeinheiten von Volk 44 Vietnamesen (Đại Việt), Gruppe v44, nach dem Muster von eigen_ming.py: xbow Palastarmbruster · musk Giao-Chỉ-Büchsner · guard Cấm quân (Palastwache) ·
# skirm Mường-Jäger · gren Feuertopfwerfer · cuir Panzerreiter der Lê · u_sp44a Fallensteller · u_sp44b Hỏa-Hổ-Träger; dazu die Fallgrube p_grube_0 (getarnt) und p_grube_1 (aufgebrochen).
from eigen import *
import volk_vietnamesen as M44
from volk_vietnamesen import V44 as v, H44, BRA, BRA2, CHAM, KRE, WEI, SCH, LACK, LACK2, GOLD4, GRU, BRON, MESS, EIS, EIS2, LED, BAM, BAM2, STRO, STR2, EHOLZ, ZINN, KL, G44, aoba, khoa, tupanzer, lackschulter, helm44, nondau, nonla, khan, dutt
from neuvolk import sparsam
Vector = __import__('mathutils').Vector
ALL = {}
def n44(einheit, rolle, von=None, **feld): ALL[f'u_{einheit}_v44'] = U(sparsam(figur(Neu(v, von, **feld), rolle), [G44, globals()]))
n44('xbow', 'xbow', {'*': 'xbow'}, rumpf=lambda k: (torso(k, T, 't', T, 't', GOLD4, 1.02, False), [k.cyl(c, (0, .27 + i * .062, 0), .11, .058, 7, .95, sq=.78) for i, c in enumerate((SCH, LACK))]), arm=a_(T), kopf=lambda k: (M44.kopf44(k), glocke(k, [(.106, .545), (.1, .61), (.03, .682)], [GOLD4, LACK], 7, cap=GOLD4), k.cone(T, (0, .675, -.004), .04, .11, 4, m='t'), M44.nackentuch(k, T, .562, .15, .1, .137, .035, 4, .95)), bein=lambda k: hose(k, LACK2, SCH), ruecken=lambda k: M44.koecher(k, 2, LACK), armbrust=M44.no44)
n44('musk', 'musk', None, rumpf=lambda k: (aoba(k, T, T, 1.03, LACK, GOLD4, True, WEI), [lat(k, [(.016, 0), (.016, .06)], BAM2, 5, (x, .27 - abs(x) * .6, .088), cap=ZINN) for x in (-.05, 0, .05)], horn_(k)), arm=a_(LACK, zier=stulpe(GOLD4)), kopf=lambda k: nondau(k, SCH, .15, MESS, T, ZINN), gewehr=dict(L=.92, r=.0125, lunte=True, stock=0x7a3a24, metal=0x8a9198), ruecken=lambda k: deckenrolle(k, KRE))
n44('guard', 'musk', {'arm': 'sword_1'}, rumpf=lambda k: (tupanzer(k, T, GOLD4, 1.05, T, GOLD4, True, LACK), lackschulter(k, LACK)), kopf=M44.g44, bein=lambda k: hose(k, LACK, SCH), gewehr=dict(L=.72, r=.016, bay=True, stock=EHOLZ), ruecken=lambda k: M44.cape(k, T, 't', .24, .11))
n44('skirm', 'skirm', None, rumpf=lambda k: (aoba(k, 0x2b3a55, T, .98, LACK, T, False, H44), strap(k, 1, LED, .024), horn_(k), beutel(k, LED)), arm=a_(0x2b3a55, zier=stulpe(T)), kopf=lambda k: khan(k, 0x2b3a55, LACK), bein=lambda k: barfuss(k, H44, STR2, T), gewehr=dict(L=.9, r=.012, stock=BAM2), ruecken=lambda k: M44.korb_(k, (0, .16, -.145), .07, .15))
n44('gren', 'gren', None, bombe=lambda k, H: brandkrug(k, (H[0], H[1] + .02, H[2] + .03), BRA, T, 1.08), rumpf=lambda k: (aoba(k, T, T, 1.06, LACK, GOLD4), schuerze(k, LED, .12, .14, .1, .128), [(k.ball(BRA, (x, .2, .135), .034, 0), k.cyl(ZINN, (x, .23, .135), .013, .018, 5)) for x in (-.055, .055)]), arm=a_(T, None, 1.06, stulpe(LED, 1.1)), kopf=lambda k: helm44(k, LACK2, MESS, T, False, T))
n44('cuir', 'knight', {'*': 'knight'}, rumpf=lambda k: (tupanzer(k, EIS, GOLD4, 1.06, T, GOLD4), lackschulter(k, EIS)), arm=a_(T, zier=stulpe(EIS, 1.08)), kopf=lambda k: helm44(k, EIS, GOLD4, T, True, ZINN), schild=NIX, lanze=lambda k, H: M44.dao44(k, H, .58, SCH), ruecken=lambda k: M44.cape(k, T, 't', .27, .13, flare=1.5), ross=lambda k: (M44.ross44(k, 0x33261f, 0x17110e, True), brust(k, LACK, .28, .315, True), rossstirn(k, GOLD4, ZINN))[0])
# ---------- Spezialeinheiten ----------
def spiessbund(k):
    """Bündel angespitzter Bambusstäbe quer auf dem Rücken, dazu Hanfseil und Grabhaue"""
    for i in range(6): x = -.055 + (i % 3) * .05; y = .012 * (i % 2); z = -.135 - .036 * (i // 3); a, b = Vector((x - .05, .1 + y, z)), Vector((x + .09, .52 + y * 3, z)); k.rod(BAM if i % 2 else BAM2, tuple(a), tuple(b), .02, 5); d = (b - a).normalized(); k.rod(KRE, tuple(b), tuple(b + d * .075), .02, 5, .05)
    [k.rod(ROPE, (-.09 + q * .085, .2 + q * .2, -.115), (.075 + q * .06, .2 + q * .2 - .05, -.115 - .001), .012, 3) for q in (0, 1)]; k.box(T, (0, .3, -.155), (.17, .05, .085), (0, 0, -.3), b=0, m='t')
def kurzspiess(k, H): b, a = schaft(k, H, .74, -.2, BAM, .0145); klinge_(k, b, a, [(-.012, -.03), (.012, -.03), (.034, .05), (0, .18), (-.034, .05)], KL, .013); M44.quast(k, b, T)
n44('sp44a', 'spear', {'*': 'spear'}, speer=kurzspiess, schild=NIX, rumpf=lambda k: (aoba(k, GRU, T, 1.02, T, None, False, H44), strap(k, 1, LED, .03), k.tube(ROPE, [(.1, .23, .08), (.14, .17, .06), (.13, .12, .02), (.11, .17, .07)], .014, 4)), arm=a_(H44, None, 1.03, oberarm(T, 1.04)), bein=lambda k: barfuss(k, H44, STR2, BRA), ruecken=spiessbund,
    kopf=lambda k: (khan(k, T), [k.cone(c, (x, .632, z), .026, .1, 3, (rx, 0, rz)) for x, z, rx, rz, c in ((-.05, .045, .5, .5, 0x6f9a48), (.03, .06, .6, -.3, 0x8fb45a), (.06, -.02, 0, -.8, 0x6f9a48), (-.06, -.03, -.3, .8, 0x8fb45a), (0, -.06, -.7, 0, 0x5d8a44))]))      # Blätter im Kopftuch: Tarnung
def feuertiger(k, H):
    """Hỏa hổ: dickes Bambusrohr voll Pulver am Speer, Mündung glüht, Funken davor"""
    b, a = schaft(k, H, 1.02, -.26, EHOLZ, .015); klinge_(k, b, a, [(-.012, -.02), (.012, -.02), (.03, .05), (0, .17), (-.03, .05)], KL, .012); d = Vector((0, math.cos(a), math.sin(a))); e = Vector((0, -math.sin(a), math.cos(a))) * .05; B = Vector(b) + e; r = lambda c, u, w, q, m='v', t=1.: k.rod(c, tuple(B - d * u), tuple(B - d * w), q, 7, t, m=m)
    r(BAM, .46, .02, .038); [r(tint(BAM, .72), u, u - .016, .041) for u in (.36, .22)]; r(T, .33, .25, .0415, 't'); r(ZINN, .1, .02, .043); r(SCH, .02, .008, .036); k.ball(0xffb04a, tuple(B + d * .012), .034, 0, m='g'); [k.ball(c, tuple(B + d * u + Vector((x, 0, z))), q, 0, m='g') for c, u, x, z, q in ((0xff7a2a, .07, .02, .01, .022), (0xffd070, .12, -.018, .0, .016), (0xff7a2a, .16, .008, .02, .011))]
n44('sp44b', 'spear', {'*': 'spear_1'}, speer=feuertiger, schild=NIX, rumpf=lambda k: (aoba(k, T, T, 1.04, LACK, GOLD4), schuerze(k, LED, .085, .13, .1, .124), strap(k, 1, LED, .03), [k.rod(BAM2, (x, .13, -.115), (x, .36, -.115), .026, 6) for x in (-.055, .0, .055)], k.box(LACK, (0, .25, -.115), (.17, .035, .062), b=0)), kopf=lambda k: khan(k, LACK, GOLD4), arm=a_(T, None, 1.05, stulpe(LED, 1.14)), bein=lambda k: hose(k, SCH, LED, 1.04))
# ====================================================================== Fallgrube
def grubenrand(k, n=12, hoch=.05, c=0xa07650):
    """Aufgeworfene Erde rund um die Grube, Ø 1,2"""
    k.add([(math.sin(i / n * TAU) * (.6 + k.R(-.02, .0)), 0, math.cos(i / n * TAU) * (.6 + k.R(-.02, .0))) for i in range(n)] + [(math.sin(i / n * TAU) * .53, hoch * k.R(.6, 1.), math.cos(i / n * TAU) * .53) for i in range(n)] + [(math.sin(i / n * TAU) * .46, .008, math.cos(i / n * TAU) * .46) for i in range(n)], [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in (0, 1) for i in range(n)], c, jit=.08)
def matte(k, x0, x1, y, rot, C, w=.075, luecke=lambda x: None):
    """Flache Streifen aus Palmblatt nebeneinander, an die runde Grube angepasst"""
    c, s = math.cos(rot), math.sin(rot); n = round((x1 - x0) / w)
    for i in range(n):
        u = x0 + w * (i + .5); l = math.sqrt(max(.0, .5 ** 2 - u * u)); g = luecke(u)
        for a, b in ([(-l, l)] if g is None else [(-l, g[0]), (g[1], l)]):
            if b - a < .05: continue
            h = y + .004 * (i % 2); P = [(u - w * .47, a), (u, a - .02), (u + w * .47, a), (u + w * .47, b), (u, b + .02), (u - w * .47, b)]; k.add([(p * c + q * s, h, -p * s + q * c) for p, q in P], [(0, 5, 4, 3, 2, 1)], k.pick(C), jit=.06)
LAUB = (0x7f9a4e, 0x93a657, 0x6b8a45, 0xa89a58)
def blatt44(k, x, z, a, l, c, y=.034): s, q = math.sin(a), math.cos(a); k.add([(x, y, z), (x + s * l * .5 + q * l * .2, y + .014, z + q * l * .5 - s * l * .2), (x + s * l, y + .002, z + q * l), (x + s * l * .5 - q * l * .2, y + .014, z + q * l * .5 + s * l * .2)], [(3, 2, 1, 0)], c, jit=.08)
def p_grube_0(k):
    """Getarnte Fallgrube: Matte aus Palmblatt, Zweige und Laub fast bodengleich; nur beim Hinsehen zu erkennen"""
    k.ao = .3; k.aos = .3; grubenrand(k, 12, .02, 0x94904f); k.add([(math.sin(i / 12 * TAU) * .5, .012, math.cos(i / 12 * TAU) * .5) for i in range(12)], [tuple(range(12))], 0x8f7a4c); matte(k, -.45, .45, .018, .5, (0x8c9150, 0x808848, 0x999a58)); [k.rod(BRA, (math.sin(a) * .54, .024, math.cos(a) * .54), (-math.sin(a + b) * .52, .03, -math.cos(a + b) * .52), .0085, 3) for a, b in ((.4, .2), (1.4, -.2), (2.5, .3))]
    [blatt44(k, math.sin(i * 2.4) * .47 * math.sqrt((i + .5) / 24), math.cos(i * 2.4) * .47 * math.sqrt((i + .5) / 24), i * 1.7, k.R(.12, .19), k.pick(LAUB)) for i in range(24)]; [blatt44(k, math.sin(i * .7) * .5, math.cos(i * .7) * .5, i * .7 + .4, .15, k.pick(LAUB), .022) for i in range(9)]; [k.cone(0x7f9a4e, (math.sin(a) * .55, .008, math.cos(a) * .55), .016, .05, 3) for a in (.9, 2.2, 3.6, 5.1)]
def p_grube_1(k):
    """Aufgebrochene Fallgrube: dunkler Grund, Bambusspieße, zerrissene Matte und geknickte Zweige am Rand"""
    k.ao = .3; k.aos = .3; grubenrand(k, 14, .055); k.add([(math.sin(i / 14 * TAU) * .47, .008, math.cos(i / 14 * TAU) * .47) for i in range(14)], [tuple(range(14))], 0x2b1c14); k.add([(math.sin(i / 14 * TAU + .1) * .33, .012, math.cos(i / 14 * TAU + .1) * .33) for i in range(14)], [tuple(range(14))], 0x17100c)
    for i in range(11):
        r = 0 if i == 0 else .17 if i < 5 else .33; a = i * TAU / (4 if i < 5 else 6) + .4 * (i > 4); x, z = math.sin(a) * r, math.cos(a) * r; h = k.R(.17, .22); dx, dz = k.R(-.03, .03), k.R(-.03, .03); k.rod(BAM if i % 2 else BAM2, (x, 0, z), (x + dx, h, z + dz), .021, 5); k.rod(KRE, (x + dx, h, z + dz), (x + dx * 1.35, h + .075, z + dz * 1.35), .021, 5, .05)
    matte(k, -.45, .45, .03, .5, (0xb5a262, 0xa89858, 0xc0ad6c), .075, lambda u: (-.33 + .1 * math.sin(u * 23), .3 + .1 * math.cos(u * 19)) if abs(u) < .4 else (0, 0)); [k.rod(BRA, (math.sin(a) * .56, .03, math.cos(a) * .56), (math.sin(a) * .56 - math.sin(a + b) * .26, h, math.cos(a) * .56 - math.cos(a + b) * .26), .01, 3) for a, b, h in ((.5, .2, .1), (2.2, -.4, .03), (3.7, .3, .12), (5.2, 0, .05))]
    [blatt44(k, math.sin(i * 1.15) * .53, math.cos(i * 1.15) * .53, i * 2.1, .13, k.pick(LAUB), .05) for i in range(9)]
ALL |= {'p_grube_0': p_grube_0, 'p_grube_1': p_grube_1}
