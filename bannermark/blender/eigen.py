# Eigene Truppen je Volk (js/nation.js): u_<einheit>_v<volk>, liegen in assets/v<volk>.glb und gehen den allgemeinen Trachten u_<einheit>_f<volk> vor.
# Grundlage sind die Trachten aus volk_*.py; hier wechseln Waffe, Haltung (Rolle), Kopfputz und Beiwerk. Neu(v, 'rolle', feld=…): fehlt ein Feld, gilt das der Rolle, `von` holt es aus einer anderen.
from tracht import *
import spaet as SP, volk_a as A, volk_b as B, volk_c as O, volk_d as D, volk_imm as I
from merc import sling
class Neu:
    """Tracht v mit ausgetauschten Feldern. feld_plus = zusätzlich zum Grundfeld, von = {feld: rolle}"""
    flinte = None; gewehrschuetzen = False
    def __init__(s, v, von=None, **feld): s.v, s.von, s.feld, s.nr, s.haut = v, von or {}, feld, v.nr, v.haut; s.flinte = feld.pop('flinte', None) or getattr(v, 'flinte', None)
    def __call__(s, feld, r, k, *a):
        if feld in s.feld: f = s.feld[feld]; q = f(k, *a) if callable(f) else f
        else: q = s.v(feld, s.von.get(feld, s.von.get('*', r)), k, *a)
        p = s.feld.get(feld + '_plus'); p and p(k, *a); return q
M = {}
def neu(v, einheit, rolle, von=None, **feld): M[f'u_{einheit}_v{v.nr}'] = U(figur(Neu(v, von, **feld), rolle))
NIX = lambda k, *a: None
HOLZ, DUNKEL, BRONZE, OBS, BEIN = 0x7a5232, 0x3a2a1e, 0xc98a3a, 0x24262e, 0xeee4d0
# ---------- Waffen und Beiwerk ----------
def hellebarde(k, H, L=1.0, c=0xd3d8de):
    b, a = schaft(k, H, L, -.26, WOOD2, .0145); klinge_(k, b, a, [(-.012, -.2), (.03, -.2), (.13, -.23), (.15, -.12), (.12, -.03), (.03, -.07), (.018, 0), (0, .2), (-.018, 0), (-.02, -.09), (-.1, -.12), (-.02, -.15)], c, .016); k.cyl(T, (b[0], b[1] - .26, b[2] - .026), .022, .06, 5, m='t')
def hammer(k, H, L=.62, kopf=IRN, glut=True):
    b, a = schaft(k, H, L, -.2, DUNKEL, .017)
    with k.at(b, PI / 4): k.box(kopf, (0, 0, 0), (.2, .1, .1), b=.012); k.box(tint(kopf, 1.3), (.1, 0, 0), (.025, .115, .115), b=0); glut and k.box(0xff8a3a, (-.095, 0, 0), (.03, .085, .085), b=0, m='g')
    k.cyl(T, (b[0], b[1] - .1, b[2] - .01), .024, .06, 5, m='t')
def langaxt(k, H, L=.82, c=0xd3d8de, s=1.25, low=-.24):
    b, a = schaft(k, H, L, low, WOOD2, .015); klinge_(k, b, a, [(-.02, -.1), (.02, -.09), (.1 * s, -.2 * s), (.15 * s, -.1 * s), (.14 * s, .02), (.09 * s, .05), (.02, -.01), (-.02, 0)], c, .02); k.cyl(T, (b[0], b[1] - .2, b[2] - .02), .021, .06, 5, m='t')
def bartaxt(k, H):
    axt(k, H, .34, 0xd3d8de, WOOD2, .5, 1.12)
    with k.at(H, 0, 1, .5): plate(k, [(.09, .22), (.145, .12), (.15, .24), (.13, .3)], .02, 0xd3d8de)
def pfeilhand(k, H, spitze=OBS, L=.6, brett=True, c=HOLZ):
    """Wurfspeer in der hängenden Hand, Spitze unten vorn; brett = Wurfbrett an der Faust"""
    x, y, z = H; u = (x, y - .13, z + .035); o = (x, y - .13 + L, z - .06); k.rod(c, u, o, .011, 4); k.cone(spitze, u, .024, -.09, 4, (.16, 0, 0))
    for q in (1, -1): two(k, [(o[0], o[1] - .02, o[2]), (o[0] + q * .03, o[1] - .05, o[2]), (o[0] + q * .028, o[1] - .12, o[2] + .01), (o[0], o[1] - .11, o[2] + .012)], [(0, 1, 2, 3)], T, 't')
    brett and (k.beam(0xa8763e, (x + .024, y - .03, z + .03), (x + .026, y + .22, z - .02), .03, .014, 0), k.ball(BEIN, (x + .026, y + .22, z - .02), .017, 0))
def speerbuendel(k, H, n=2, spitze=OBS, c=HOLZ, L=.62):
    for i in range(n): x = H[0] + (i - .5) * .03; k.rod(c, (x, H[1] - .22, H[2]), (x - .01, H[1] - .22 + L, H[2] - .05), .009, 4); k.cone(spitze, (x - .01, H[1] - .22 + L, H[2] - .05), .02, .09, 4)
def isijula(k, H): pfeilhand(k, H, 0xc9ced4, .78, False, 0x6a4a2c)
def stein(k, H): k.ball(STONE2, (H[0] + .004, H[1] + .024, H[2] + .016), .024, 0)
def glutstein(k, H):
    sling(k, H); x, y, z = H; k.ball(0xffa040, (x + .012, y - .19, z + .055), .03, 0, .1, m='g')
def brandkrug(k, H, c=0xb0603a, band=T, r=1.):
    """Krug am Henkelseil mit brennendem Docht"""
    x, y, z = H; k.rod(ROPE, (x, y, z), (x, y - .06, z + .01), .008, 3); lat(k, [(.03 * r, -.175), (.062 * r, -.14), (.06 * r, -.1), (.028 * r, -.07), (.036 * r, -.055)], [c, band, c, tint(c, .8)], 7, (x, y, z + .01), cap=0x2a1c18); k.ball(0xffb04a, (x, y - .045, z + .01), .026, 0, .1, m='g')
def keule(k, H, L=.3, r=.055, c=0x5a3a24, zacken=None):
    x, y, z = H; t = (x, y + L, z + L * .28); k.rod(c, (x, y - .11, z - .03), t, .016, 5, 1.2); k.ball(c, t, r, 1); k.cyl(T, (x, y + .06, z + .017), .023, .05, 5, m='t')
    zacken and [k.cone(zacken, t, .016, r + .045, 4, w) for w in ((PI / 2, 0, 0), (-PI / 2, 0, 0), (0, 0, PI / 2), (0, 0, -PI / 2), (0, 0, 0))]
def krummklinge(k, H, L=.4, c=0xd9a24a):
    with k.at(H, 0, 1, .4): k.rod(HOLZ, (0, -.06, 0), (0, .06, 0), .016, 5); plate(k, [(-.018, .05), (.018, .05), (.022, L * .45), (.085, L * .68), (.09, L * .9), (.035, L * 1.08), (.055, L * .86), (.03, L * .7), (-.022, L * .52)], .016, c)
def horn_(k, s=1): k.tube(BEIN, [(s * .1, .24, .07), (s * .135, .17, .06), (s * .13, .11, .02)], [.012, .024, .032], 5); k.rod(LEA2, (-s * .06, .4, .075), (s * .1, .245, .075), .008, 3)      # Pulverhorn am Riemen
def beutel(k, c=LEA, s=-1): k.box(c, (s * .108, .175, .05), (.05, .07, .05), b=.008); k.box(T, (s * .108, .2, .078), (.05, .022, .008), b=0, m='t')
def guertelaxt(k, s=-1, c=0xd3d8de): k.rod(WOOD2, (s * .12, .1, -.04), (s * .115, .3, -.01), .011, 4); plate_ = [(s * .115, .28, -.01), (s * .13, .32, -.01), (s * .125, .31, .06), (s * .12, .25, .06)]; two(k, plate_, [(0, 1, 2, 3)], c)
def guertelkeule(k, s=-1, c=0x5a3a24): k.rod(c, (s * .12, .08, -.03), (s * .118, .27, .01), .012, 4); k.ball(c, (s * .118, .29, .014), .034, 0)
def deckenrolle(k, c=T): k.rod(c, (-.1, .36, -.125), (.1, .33, -.125), .042, 6, m=mt(c)); [k.cyl(LEA2, (q * .06, .345, -.125), .046, .016, 6, 1, (0, 0, PI / 2)) for q in (1, -1)]
def flinte(wickel=T, feder=None, naegel=False, kolben=None):
    """Eingetauschte Muskete: ohne Bajonett, Lauf und Schaft umwickelt, dazu Federn oder Messingnägel"""
    def f(k, p, **kw):
        kw = {**dict(L=.62, r=.015, stock=0x6a4a2c), **kw, 'bay': False}; musket(k, p, **kw); x, y, z = p; L = kw['L']
        for q in (.22, .4): k.box(wickel, (x, y + .006, z + L * q), (.046, .054, .045), b=0, m=mt(wickel))
        if feder:
            for i, c in enumerate(feder): two(k, [(x + .02, y - .01, z + L * (.24 + i * .06)), (x + .045, y - .07, z + L * (.22 + i * .06)), (x + .04, y - .15, z + L * (.2 + i * .06)), (x + .02, y - .08, z + L * (.2 + i * .06))], [(0, 1, 2, 3)], c, mt(c))
        if naegel: [k.box(GOLD, (x + e * .0185, y - .012, z - .13 + i * .03), (.004, .012, .012), b=0) for i in range(3) for e in (1, -1)]
    return f
def spitzbart(k, c=0x2a1d16): bart(k, c, .06, .04)
def fell_ruecken(k, c=0x8a8d92, l=.3):
    """Tierfell über Schultern und Rücken mit Pfoten vorn"""
    cape(k, c, 'v', l, .13, flare=1.35); [k.rod(c, (q * .1, .42, .02), (q * .055, .3, .098), .024, 4, .6) for q in (1, -1)]
def wolfskopf(k, c=0x8a8d92, haut=SK, haar=0xb5773a, bart_=True):
    head(k, haut, haar, hairs=False); bart_ and bart(k, haar, .07, .056); k.ball(c, (0, .56, -.02), (.108, .08, .105), 1, .05, (0, 0, 0)); k.rod(c, (0, .6, .05), (0, .575, .165), .05, 5, .6); k.box(0x2a2422, (0, .585, .172), (.03, .022, .016), b=0); [k.cone(c, (q * .06, .62, -.02), .03, .07, 4) for q in (1, -1)]; [k.box(0xf0c040, (q * .032, .605, .1), (.014, .012, .01), b=0) for q in (1, -1)]; [k.cone(BEIN, (q * .028, .555, .14), .009, -.03, 3) for q in (1, -1)]
def straussen(k, C=(0x2c2a30, 0xf7f2e6), h=.17): busch(k, (0, .575, -.01), h, .085, C[0], 6); SP.feder3(k, (C[1], T, C[1]), .2, .64, -.03, 3, .05, .024)
def hohlkreuz(k, c, c2=GOLD): strap(k, 1, c, .034, f=1.06, o=.005); k.ball(c2, (0, .318, .1), .018, 0)
def goldohr(k): [k.cyl(GOLD, (q * .095, .5, .0), .034, .012, 8, 1, (0, 0, PI / 2)) for q in (1, -1)]
def rundschild_ruecken(k, C=(T,), r=.13): rund(k, (0, .3, -.13), PI, r, C, GOLD, GOLD, 9)
# ====================================================================== 0 Aldermark
v = A.V0
neu(v, 'archer', 'archer', {'*': 'archer_1'}, bogen=dict(L=.345, wood=0x9a6a3c, tip=BONE), kopf=lambda k: (head(k, SK2, 0x6b4226, 0x6b4226, hairs=False), krempe(k, .56, .15, 0x6d7f4c, T, .07, tip=-.02)), rumpf_plus=lambda k: (strap(k, 1, LEA2, .03), beutel(k)))
neu(v, 'sword', 'spear', {'*': 'sword', 'kopf': 'xbow'}, speer=hellebarde, schild=NIX, rumpf_plus=lambda k: (schuerze(k, 0x7a5232, .12, .13, .12, .11), schulter(k, IRN)))
neu(v, 'musk', 'musk', {'rumpf': 'archer', 'bein': 'worker_1', 'arm': 'archer', 'ruecken': 'worker'}, kopf=lambda k: (head(k, SK, 0x6b4226, 0x6b4226, hairs=False), krempe(k, .56, .17, 0x7a6546, T, .08, tip=-.02), A.zweig(k, (.07, .6, .05), 1.)), ruecken=lambda k: deckenrolle(k, 0xb5a582), rumpf_plus=lambda k: (horn_(k), beutel(k)))
neu(v, 'skirm', 'skirm', {'kopf': 'archer_1'}, ruecken=lambda k: (cape(k, 0x4a6a34, 'v', .32, .13), B.blattumhang(k, .165, .33, 0x5a8a3c, 0x7aa84c, 9)), rumpf_plus=lambda k: horn_(k))
# ====================================================================== 1 Sonnharen
v = A.V1
def kamelsitz(k, c=0xcfa56a, saum=GOLD): h = kamel(k, c); decke(k, [(-.17, .1), (.12, .11)], .36, T, saum, saum); [k.box(LEA, (q * .16, .47, -.16), (.05, .13, .12), b=.01) for q in (1, -1)]; k.box(T, (0, .72, -.02), (.2, .035, .22), b=.01, m='t'); return .5
neu(v, 'drag', 'drag', {'kopf': 'rider', 'rumpf': 'rider'}, ross=kamelsitz, gewehr=dict(L=.62, r=.013, stock=0x5a3a24), flinte=flinte(T, None, True))
neu(v, 'musk', 'musk', {'kopf': 'archer', 'rumpf': 'archer', 'bein': 'archer', 'arm': 'archer'}, gewehr=dict(L=.86, r=.012, lunte=True, stock=0x5a3a24), flinte=flinte(GOLD, None, True), ruecken=lambda k: cape(k, 0xf6eedc, 'v', .3, .12), rumpf_plus=lambda k: (horn_(k), hohlkreuz(k, 0x2fa7a0)))
neu(v, 'guard', 'musk', {'rumpf': 'knight', 'arm': 'knight', 'bein': 'musk'}, kopf=SP.g1, gewehr=dict(L=.7, r=.016, stock=0x5a3a24), flinte=flinte(GOLD, (T, 0xf6eedc)), ruecken=lambda k: cape(k, T, 't', .32, .14))
neu(v, 'gren', 'gren', {'kopf': 'worker'}, bombe=lambda k, H: brandkrug(k, H, 0x2fa7a0, GOLD), kopf=lambda k: A.kopftuch(k, 0xe8d3a4, T), rumpf_plus=lambda k: schurz_(k, 0x6a4a30))
def schurz_(k, c): schuerze(k, c, .15, .22, .15, .108)
# ====================================================================== 2 Frostgard
v = A.V2
neu(v, 'sword', 'sword', {'*': 'sword_1'}, klinge=bartaxt, schild=lambda k, p, ry: A.bohlen(k, p, -.4, .125))
neu(v, 'skirm', 'skirm', None, kopf=lambda k: wolfskopf(k, 0x9a8a72, SK, 0xc98a3a), ruecken=lambda k: (fell_ruecken(k, 0x9a8a72), [k.tube(0xd8c49a, [(.03 + i * .04, .27, -.14), (.05 + i * .04, .2, -.16), (.03 + i * .04, .13, -.14)], .012, 4) for i in range(2)]), rumpf_plus=lambda k: (horn_(k), guertelaxt(k)))
neu(v, 'gren', 'gren', None, bombe=lambda k, H: brandkrug(k, H, 0x3a3430, T), rumpf_plus=lambda k: A.pelzkragen(k))
neu(v, 'guard', 'musk', {'rumpf': 'sword_1', 'arm': 'sword_1', 'bein': 'sword_1'}, kopf=lambda k: (SP.kopfhaar(k, SK, 0xc98a3a), bart(k, 0xc98a3a, .09, .06), k.ball(0xf0f3f5, (0, .575, -.015), (.12, .1, .12), 1, .04, (0, 0, 0)), k.rod(0xf0f3f5, (0, .6, .06), (0, .575, .17), .052, 5, .7), k.box(0x2a2422, (0, .59, .178), (.036, .026, .016), b=0), [k.ball(0xf0f3f5, (q * .078, .655, -.02), .032, 0) for q in (1, -1)]), ruecken=lambda k: fell_ruecken(k, 0xeef1f3, .36), rumpf_plus=lambda k: guertelaxt(k))
# ====================================================================== 3 Glutmoor
v = A.V3_
neu(v, 'sword', 'spear', {'*': 'sword_1', 'ruecken': 'worker'}, speer=hammer, schild=NIX, rumpf_plus=lambda k: schurz_(k, 0x6a3a24))
neu(v, 'gunner', 'gunner', {'rumpf': 'spear_1'}, gewehr=dict(L=.6, r=.03, lunte=True, stock=0x3a2a1e, metal=0x4a4650), kopf=lambda k: A.schirmhelm(k), ruecken=lambda k: (cask(k, (0, .28, -.15), .8), None)[1])
neu(v, 'gren', 'gren', {'kopf': 'xbow'}, bombe=lambda k, H: (k.rod(ROPE, H, (H[0], H[1] - .06, H[2]), .01, 3), k.ball(0x3a3640, (H[0], H[1] - .12, H[2] + .01), .075, 1), k.cyl(0xd07a3c, (H[0], H[1] - .12, H[2] + .01), .078, .025, 8), k.ball(0xffb04a, (H[0], H[1] - .04, H[2] + .01), .024, 0, m='g')), rumpf_plus=lambda k: schurz_(k, 0x4a3426), ruecken=lambda k: [k.ball(0x3a3640, (q * .06, .27, -.14), .055, 0) for q in (1, -1)])
neu(v, 'guard', 'musk', {'rumpf': 'knight', 'arm': 'knight', 'bein': 'sword_1'}, kopf=SP.g3, gewehr=dict(L=.62, r=.02, bay=True, stock=0x3a2a1e), rumpf_plus=lambda k: SP.panzer(k, 0x4a4650, 1.07))
# ====================================================================== 4 Weitgras
v = B.V4; FED4 = (0xf5f0e2, 0x3a2a22)
gurt4 = lambda k: (horn_(k), beutel(k, 0x8a6a44), fringe(k, .2, .125, 10, .05, 0xc9a06a))
neu(v, 'xbow', 'archer', {'*': 'archer_1'}, bogen=dict(L=.31, wood=0xd8c7a4, rec=True, tip=T), kopf=lambda k: B.kopf4(k, 3), rumpf_plus=lambda k: B.knochenpanzer(k), ruecken=lambda k: (fell_ruecken(k, 0x5a3f2c, .26), quiver(k, 6)))
neu(v, 'musk', 'musk', {'rumpf': 'spear_1', 'bein': 'spear', 'arm': 'spear', 'ruecken': 'worker'}, kopf=lambda k: B.kopf4(k, 2), gewehr=dict(L=.66, r=.014, stock=0x7a4a2a), flinte=flinte(T, FED4, True), ruecken=lambda k: deckenrolle(k, T), rumpf_plus=lambda k: (gurt4(k), guertelaxt(k)))
neu(v, 'guard', 'musk', {'rumpf': 'spear_1', 'bein': 'sword', 'arm': 'sword_1', 'ruecken': 'worker'}, kopf=lambda k: (B.kopf4(k, 1), crown(k, .575, (0xf5f0e2, 0xf5f0e2, T), 11, .16, .092, T, 't', .35)), gewehr=dict(L=.68, r=.015, stock=0x7a4a2a), flinte=flinte(T, FED4, True), rumpf_plus=lambda k: (B.knochenpanzer(k), gurt4(k)), ruecken=lambda k: cape(k, 0x6b4a34, 'v', .32, .14))
neu(v, 'drag', 'drag', {'rumpf': 'spear', 'arm': 'spear'}, kopf=lambda k: B.kopf4(k, 2), ross=lambda k: B.schecke(k), gewehr=dict(L=.5, r=.014, stock=0x7a4a2a), flinte=flinte(T, FED4, True), rumpf_plus=lambda k: beutel(k, 0x8a6a44))
neu(v, 'cuir', 'rider', {'*': 'rider_1', 'rumpf': 'knight', 'sitz': 'knight'}, kopf=lambda k: (B.kopf4(k, 1), crown(k, .57, (0xf5f0e2, T), 9, .13, .09, 0x8a6a4a, 'v', .4), two(k, [(-.03, .6, -.1), (.03, .6, -.1), (.05, .3, -.2), (-.05, .3, -.2)], [(0, 1, 2, 3)], T, 't')), rumpf_plus=lambda k: B.knochenpanzer(k, 1.08), speer=lambda k, H: B.lanze4(k, H, 1.2, 1.3))
# ====================================================================== 5 Grünstrom
v = B.V5; GRN5 = (0x2f8f5a, 0xe0b83a)
neu(v, 'xbow', 'archer', {'*': 'archer_1'}, bogen=dict(L=.345, wood=0x3a2418, tip=T), kopf=lambda k: B.kopf5(k, None, 7, .1), rumpf_plus=lambda k: beutel(k, 0x5f9a3e))
neu(v, 'musk', 'musk', {'rumpf': 'archer', 'bein': 'archer', 'arm': 'archer', 'ruecken': 'worker'}, kopf=lambda k: B.kopf5(k, ((T, 't'), (0xe0b83a, 'v')), 7, .13), gewehr=dict(L=.64, r=.014, stock=0x5a3a24), flinte=flinte(T, GRN5), rumpf_plus=lambda k: (horn_(k), beutel(k, 0x5f9a3e), guertelkeule(k)), ruecken=lambda k: B.blattumhang(k))
neu(v, 'guard', 'musk', {'rumpf': 'sword_1', 'bein': 'sword', 'arm': 'sword_1', 'ruecken': 'worker'}, kopf=SP.g5, gewehr=dict(L=.66, r=.015, stock=0x5a3a24), flinte=flinte(GOLD, GRN5, True), rumpf_plus=lambda k: horn_(k), ruecken=lambda k: fan(k, (0, .4, -.12), .03, .24, 7, 1.1, [(T, 't'), (0x2f8f5a, 'v'), (0xe0b83a, 'v')], -.1, .036))
neu(v, 'gren', 'gren', None, bombe=lambda k, H: (brandkrug(k, H, 0x9a4a2c, 0x5f9a3e), [k.ball(0xd8402e, (H[0] + math.sin(i * 2.1) * .055, H[1] - .12, H[2] + math.cos(i * 2.1) * .055), .02, 0) for i in range(3)]), rumpf_plus=lambda k: B.girlande(k) if False else beutel(k, 0xd8402e))
neu(v, 'run', 'sword', {'rumpf': 'spear', 'bein': 'spear', 'arm': 'spear', 'ruecken': 'worker'}, kopf=lambda k: B.kopf5(k, None, 5, .09), klinge=lambda k, H: keule(k, H, .3, .045, 0x4a2c1c), schild=lambda k, p, ry: rund(k, p, ry, .09, (T, 0xe0b83a), 0x7a5232, None, 8), ruecken=NIX)
neu(v, 'elit', 'sword', {'*': 'sword_1'}, rumpf=lambda k: B.kaimanpanzer(k, 1.08), kopf=lambda k: B.kaimanhelm(k, 5), klinge=lambda k, H: keule(k, H, .34, .06, 0x4a2c1c, BEIN), schild=lambda k, p, ry: B.panzerschild(k, p, -.35), ruecken=lambda k: cape(k, 0x4f7040, 'v', .3, .13))
# ====================================================================== 6 Jadehöh
v = B.V6; GRN6 = (JADE, T)
neu(v, 'xbow', 'gren', {'*': 'archer_1', 'ruecken': 'worker'}, bombe=pfeilhand, linke=lambda k, H: speerbuendel(k, H), kopf=lambda k: B.stufenhelm(k, 2, T, GOLD, 5), ruecken=NIX)
neu(v, 'musk', 'musk', {'rumpf': 'spear_1', 'bein': 'spear_1', 'arm': 'spear_1', 'ruecken': 'worker'}, kopf=lambda k: B.wickel6(k, T, CREAM, 2), gewehr=dict(L=.62, r=.015, stock=0x5a3a24), flinte=flinte(JADE, GRN6), rumpf_plus=lambda k: (horn_(k), guertelkeule(k)), ruecken=NIX)
neu(v, 'guard', 'musk', {'rumpf': 'knight', 'bein': 'sword_1', 'arm': 'sword_1', 'ruecken': 'worker'}, kopf=SP.g6, gewehr=dict(L=.66, r=.016, stock=0x3a2a1e), flinte=flinte(JADE, GRN6, True), rumpf_plus=lambda k: kragen(k, JADE, .155, .335, .43), ruecken=lambda k: cape(k, T, 't', .3, .13))
neu(v, 'gren', 'gren', None, bombe=lambda k, H: brandkrug(k, H, JADE, GOLD), kopf=lambda k: B.wickel6(k, CREAM, T, 3))
neu(v, 'run', 'sword', {'rumpf': 'worker', 'bein': 'spear', 'arm': 'spear', 'ruecken': 'worker'}, kopf=lambda k: B.wickel6(k, T, JADE, 2), klinge=lambda k, H: keule(k, H, .28, .04, 0x5a3a24, OBS), schild=lambda k, p, ry: B.stufenschild(k, p, ry, .09), ruecken=lambda k: (k.box(CREAM, (.02, .3, -.12), (.13, .11, .05), b=.01), k.box(T, (.02, .3, -.147), (.05, .11, .006), b=0, m='t')))
neu(v, 'elit', 'sword', {'*': 'sword_1'}, kopf=lambda k: B.jaguarhaube(k, 7), klinge=lambda k, H: I.macua(k, H, .48, .08), rumpf_plus=lambda k: kragen(k, JADE, .16, .335, .43), ruecken=lambda k: cape(k, 0xd9a24a, 'v', .3, .14))
# ====================================================================== 7 Sturmküste
v = A.V7
neu(v, 'sword', 'sword', {'*': 'sword', 'kopf': 'worker'}, kopf=lambda k: A.kopftuch7(k, T, 0x2f2018, 0x2f2018, True), klinge=lambda k, H: A.entersaebel(k, H, .4, .066), rumpf=lambda k: A.ringel(k), schild=lambda k, p, ry: rund(k, p, ry, .085, (IRN,), GOLD, GOLD, 8), rumpf_plus=lambda k: hohlkreuz(k, LEA2))
neu(v, 'musk', 'musk', None, kopf=lambda k: A.muetze7(k, T), rumpf=lambda k: A.ringel(k, NV_ := 0x2f4566, 1.), ruecken=lambda k: k.tube(ROPE, [(-.12, .3, -.12), (0, .4, -.13), (.12, .3, -.12), (0, .2, -.13), (-.12, .3, -.12)], .02, 5), rumpf_plus=lambda k: (hohlkreuz(k, CREAM), saber(k)))
neu(v, 'guard', 'musk', {'rumpf': 'knight', 'arm': 'knight', 'bein': 'musk'}, kopf=lambda k: A.zweispitz(k, T), gewehr=dict(L=.66, r=.016, bay=True, stock=0x5a3a24), rumpf_plus=lambda k: (schulter(k, GOLD, (.066, .03, .07)), saber(k)), ruecken=lambda k: cape(k, 0x2f4566, 'v', .32, .13))
neu(v, 'gren', 'gren', None, kopf=lambda k: A.kopftuch7(k, 0xc23a3a, 0x2f2018, None, False), rumpf_plus=lambda k: ([k.ball(0x3a3f47, (x, y, .1), .032, 0) for x, y in ((-.05, .36), (0, .31), (.05, .26))], saber(k)))
# ====================================================================== 8 Römer
v = B.V8
neu(v, 'spear', 'spear', {'*': 'spear_1', 'rumpf': 'sword_1'}, rumpf=lambda k: B.kette8(k, IRN, 1.06), kopf=lambda k: (B.kopf8(k, B.BRZ2, GOLD, busch=None), SP.feder3(k, (T, 0x2a2422, T), .24, .66, -.0, 3, .06, .022)), speer=lambda k, H: B.hasta8(k, H, 1.2, 1.35))
neu(v, 'musk', 'musk', {'rumpf': 'sword', 'arm': 'sword', 'bein': 'sword'}, rumpf=lambda k: B.segment(k, 1.03), kopf=lambda k: B.kopf8(k, STL, GOLD, busch=T), gewehr=dict(L=.62, r=.016, bay=True, stock=0x6a3a24), ruecken=lambda k: form(k, (0, .3, -.13), PI, [(-.11, .16), (-.11, -.16), (.11, -.16), (.11, .16)], T, GOLD, 1.06, .035, 0x6a4a2c), rumpf_plus=lambda k: tasche(k, LEA2, 1))
neu(v, 'guard', 'musk', {'arm': 'knight', 'bein': 'sword_1'}, rumpf=lambda k: B.muskelpanzer(k, 0x3a3640, 1.06), kopf=SP.g8, gewehr=dict(L=.66, r=.017, bay=True, stock=0x3a2a1e), ruecken=lambda k: cape(k, 0x6a2f6a, 'v', .34, .15), rumpf_plus=lambda k: schulter(k, GOLD, (.066, .04, .07)))
neu(v, 'skirm', 'skirm', {'rumpf': 'archer', 'bein': 'archer', 'arm': 'archer'}, kopf=lambda k: wolfskopf(k, 0x8f8a82, HAUT8, 0x3a2418, False), ruecken=lambda k: fell_ruecken(k, 0x8f8a82, .28), rumpf_plus=lambda k: beutel(k))
neu(v, 'xbow', 'xbow', None, kopf=lambda k: B.kopf8(k, IRN, None, busch=None) if False else B.kopf8(k, IRN, GOLD, busch=None), rumpf_plus=lambda k: (strap(k, 1, LEA2, .034), beutel(k)), ruecken=lambda k: (cape(k, T, 't', .28, .12), quiver(k)))
HAUT8 = B.V8.haut
# ====================================================================== 9 Spartaner
v = B.V9; ROT9 = 0x9a2a24
lam = [(-.03, -.045), (0, .05), (.03, -.045)]
neu(v, 'xbow', 'xbow', {'rumpf': 'sword'}, kopf=lambda k: B.filzhut9(k), armbrust=lambda k, H: (xbow(k, H), k.tube(HOLZ, [(H[0] - .06, H[1] - .01, H[2] - .13), (H[0], H[1] - .02, H[2] - .16), (H[0] + .06, H[1] - .01, H[2] - .13)], .016, 5), k.rod(HOLZ, (H[0], H[1] - .02, H[2] - .16), (H[0], H[1] + .01, H[2] + .05), .02, 5)), ruecken=lambda k: quiver(k))
neu(v, 'musk', 'musk', {'rumpf': 'spear_1', 'arm': 'spear_1', 'bein': 'spear_1'}, kopf=lambda k: B.boeotier(k), gewehr=dict(L=.62, r=.016, stock=0x5a3a24), flinte=lambda k, p, **kw: (musket(k, p, bay=True, **kw), k.cone(0xe2e6ea, (p[0], p[1] + .034, p[2] + .62), .02, .36, 4, (PI / 2, 0, 0))), ruecken=lambda k: (rund(k, (0, .29, -.135), PI, .15, (T,), B.BRZ2, None, 10), two(k, [(x * 1.7, .29 + y * 1.7, -.162) for x, y in lam], [(0, 1, 2)], CREAM)))
neu(v, 'guard', 'musk', {'arm': 'sword_1', 'bein': 'sword_1'}, rumpf=lambda k: B.glocke9(k, B.BRZ2, 1.08), kopf=SP.g9, gewehr=dict(L=.66, r=.017, bay=True, stock=0x3a2a1e), ruecken=lambda k: cape(k, ROT9, 'v', .36, .16))
neu(v, 'skirm', 'skirm', {'rumpf': 'archer', 'bein': 'archer', 'arm': 'archer'}, kopf=lambda k: B.phryger(k), ruecken=lambda k: (fell_ruecken(k, 0xa8865c, .27)), rumpf_plus=lambda k: (horn_(k), beutel(k)))
# ====================================================================== 10 Samurai
v = O.V10
neu(v, 'sword', 'spear', {'*': 'sword_1'}, speer=lambda k, H: O.naginata(k, H, 1.05), schild=NIX, kopf=lambda k: O.stirn10(k), rumpf=lambda k: O.lackpanzer(k, 1.04, 0x34323c))
neu(v, 'gunner', 'gunner', {'rumpf': 'spear', 'arm': 'spear', 'bein': 'spear'}, kopf=lambda k: O.lackhut(k), gewehr=dict(L=.62, r=.019, lunte=True, stock=0x7a3a22), rumpf_plus=lambda k: (k.box(0x2a2422, (-.1, .19, .075), (.05, .05, .04), b=0), k.box(GOLD, (-.1, .19, .097), (.02, .02, .004), b=0)))
neu(v, 'musk', 'musk', {'rumpf': 'spear_1', 'arm': 'spear_1', 'bein': 'spear_1'}, kopf=lambda k: O.lackhut(k, 0x8a2f28), gewehr=dict(L=.74, r=.016, lunte=True, stock=0x7a3a22), flinte=flinte(GOLD), rumpf_plus=lambda k: (k.box(0x2a2422, (-.1, .19, .075), (.06, .06, .05), b=0), k.box(T, (-.1, .222, .075), (.066, .012, .056), b=0, m='t'), strap(k, 1, T, .024, m='t')), ruecken=lambda k: O.sashimono(k, 1.0))
neu(v, 'guard', 'musk', {'rumpf': 'knight', 'arm': 'knight', 'bein': 'sword_1'}, kopf=lambda k: O.kabuto(k), gewehr=dict(L=.7, r=.018, lunte=True, stock=0x3a2a1e), flinte=flinte(T, None, True), ruecken=lambda k: O.horo(k), rumpf_plus=lambda k: saber(k, c=0x2a2422))
neu(v, 'gren', 'gren', {'kopf': 'worker_1'}, kopf=lambda k: O.stirn10(k, T), bombe=lambda k, H: (k.rod(ROPE, H, (H[0], H[1] - .09, H[2] + .01), .009, 4), k.ball(0x4a4038, (H[0], H[1] - .15, H[2] + .012), .066, 1), k.cyl(T, (H[0], H[1] - .15, H[2] + .012), .069, .022, 8, m='t'), k.ball(0xffb04a, (H[0], H[1] - .08, H[2] + .012), .022, 0, m='g')))
# ====================================================================== 11 Karthager
v = O.V11; PUR = 0x8f3f7a
neu(v, 'archer', 'gren', {'*': 'archer', 'ruecken': 'worker'}, bombe=sling, linke=stein, kopf=lambda k: (O.kopf11(k), SP.kopfhaar(k, O.K11), k.tube(ROPE, [(math.sin(i / 8 * TAU) * .097, .558, math.cos(i / 8 * TAU) * .097) for i in range(9)], .013, 4)), ruecken=lambda k: fell_ruecken(k, 0xc9b08a, .24), rumpf_plus=lambda k: beutel(k))
neu(v, 'sword', 'sword', {'*': 'sword'}, klinge=lambda k, H: O.falcata(k, H, 1.4), rumpf=lambda k: O.tunika11(k, 0xf2ead6, 0xf2ead6, False, PUR, KP_ := 0x8a4a2a), kopf=lambda k: (O.kopf11(k), k.ball(0x4a3226, (0, .56, -.01), (.1, .07, .1), 0, 0, (0, 0, 0)), SP.kamm(k, T, .6, .13, w=.035, r=.11)), rumpf_plus=lambda k: (rhomb(k, (0, .33, .1), .07, .07, BRONZE), strap(k, 1, LEA2, .02)))
neu(v, 'rider', 'rider', {'*': 'rider'}, kopf=lambda k: (O.kopf11(k, haut=0x7a4a30), [zopf(k, 0x1c1512, (math.sin(a) * .085, .54, math.cos(a) * .085 - .01), .12, .018) for a in (1.6, 2.4, 3.2, 4., 4.7)], k.cyl(T, (0, .565, -.004), .096, .022, 8, m='t')), ruecken=lambda k: fell_ruecken(k, 0xd9a24a, .24), speer=lambda k, H: (O.speer11(k, H, .85), speerbuendel(k, (H[0] - .02, H[1], H[2] - .02), 2, IRN)))
neu(v, 'guard', 'musk', {'rumpf': 'knight', 'arm': 'knight', 'bein': 'sword_1'}, kopf=SP.g11, gewehr=dict(L=.66, r=.017, bay=True, stock=0x3a2a1e), ruecken=lambda k: cape(k, 0xf2ead6, 'v', .35, .15), rumpf_plus=lambda k: (k.cyl(GOLD, (0, .31, .098), .035, .014, 8, 1, (PI / 2, 0, 0)), schulter(k, GOLD, (.066, .04, .07))))
neu(v, 'musk', 'musk', {'rumpf': 'spear', 'arm': 'spear', 'bein': 'spear'}, kopf=lambda k: O.wickel11(k), gewehr=dict(L=.64, r=.015, bay=True, stock=0x6a4a2c), rumpf_plus=lambda k: (horn_(k), hohlkreuz(k, PUR)), ruecken=lambda k: cape(k, 0xf2ead6, 'v', .26, .12))
neu(v, 'gren', 'gren', None, bombe=lambda k, H: brandkrug(k, H, 0xb0603a, PUR), kopf=lambda k: O.wickel11(k, 0xf2ead6, PUR), rumpf_plus=lambda k: schurz_(k, 0x6a4a30))
# ====================================================================== 12 Osmanen
v = O.V12
neu(v, 'spear', 'spear', {'*': 'spear'}, kopf=lambda k: O.kalpak(k, 0xb5482f, 0xb5482f), rumpf=lambda k: O.weste12(k, 0xe9dfc8), schild=lambda k, p, ry: rund(k, p, ry, .1, (T, GOLD), 0x8a5a34, GOLD, 9))
neu(v, 'archer', 'archer', {'*': 'archer_1'}, bogen=dict(L=.26, wood=0x8a2f28, rec=True, tip=GOLD), kopf=lambda k: O.turban12(k, 0xf4ecdc, T, 1.05, True, .16), rumpf_plus=lambda k: hohlkreuz(k, GOLD))
neu(v, 'musk', 'musk', {'rumpf': 'archer', 'arm': 'archer', 'bein': 'archer'}, kopf=lambda k: O.filzhaube(k, 0xb5482f, GOLD, False), gewehr=dict(L=.78, r=.015, stock=0x5a3a24), flinte=flinte(GOLD, None, True), rumpf_plus=lambda k: (horn_(k), beutel(k), saber(k)))
neu(v, 'guard', 'musk', {'rumpf': 'knight', 'arm': 'knight', 'bein': 'sword_1'}, kopf=SP.g12, rumpf=lambda k: O.kaftan(k, T, None, True, GOLD), gewehr=dict(L=.76, r=.016, stock=0x3a2a1e), flinte=flinte(GOLD, None, True), rumpf_plus=lambda k: saber(k), ruecken=lambda k: cape(k, 0xf4ecdc, 'v', .34, .14))
neu(v, 'gren', 'gren', None, kopf=lambda k: O.spitzhelm(k), rumpf_plus=lambda k: (schurz_(k, 0x5a3a28), hohlkreuz(k, LEA2)), bombe=lambda k, H: (k.rod(ROPE, H, (H[0], H[1] - .05, H[2]), .01, 3), k.ball(0x2f3238, (H[0], H[1] - .12, H[2] + .01), .08, 1), k.cone(GOLD, (H[0], H[1] - .05, H[2] + .01), .024, .04, 5), k.ball(0xffb04a, (H[0], H[1] - .02, H[2] + .012), .022, 0, m='g')))
neu(v, 'skirm', 'skirm', None, kopf=lambda k: O.turban12(k, T, 0xb5482f, .95, True), rumpf_plus=lambda k: (horn_(k), O.spiegelpanzer(k, 1.) if False else beutel(k)), ruecken=lambda k: deckenrolle(k, 0x8a5a34))
# ====================================================================== 13 Zulu
v = O.V13; KRN = (0x2c3a56, 0xf7f2e6)
neu(v, 'archer', 'gren', {'*': 'archer', 'ruecken': 'worker'}, bombe=isijula, linke=lambda k, H: (O.fellschild(k, (H[0] - .03, H[1] + .02, H[2] + .05), -.35, .085), speerbuendel(k, (H[0], H[1], H[2] - .02), 2, 0xc9ced4)), ruecken=NIX)
neu(v, 'sword', 'sword', {'*': 'sword'}, klinge=lambda k, H: keule(k, H, .34, .062, 0x4a2c1c), kopf=lambda k: (O.kopf13_(k), O.fellband(k)))
neu(v, 'musk', 'musk', {'rumpf': 'spear', 'arm': 'spear', 'bein': 'spear', 'ruecken': 'worker'}, kopf=lambda k: (O.kopf13_(k, None), O.fellband(k), O.federn13(k, 2)), gewehr=dict(L=.68, r=.015, stock=0x5a3a24), flinte=flinte(T, None, True), rumpf_plus=lambda k: (horn_(k), beutel(k, 0x8a6a44), guertelkeule(k)), ruecken=NIX)
neu(v, 'guard', 'musk', {'rumpf': 'spear_1', 'arm': 'spear_1', 'bein': 'spear_1', 'ruecken': 'worker'}, kopf=lambda k: (O.kopf13_(k, None, ring=True), SP.feder3(k, KRN, .22, .62, -.05, 1, 0, .028)), gewehr=dict(L=.7, r=.016, stock=0x3a2a1e), flinte=flinte(T, KRN, True), rumpf_plus=lambda k: (O.perlkragen(k), horn_(k)), ruecken=lambda k: O.fellschild(k, (0, .28, -.13), PI, .13))
neu(v, 'run', 'spear', {'*': 'spear', 'ruecken': 'worker'}, kopf=lambda k: (O.kopf13_(k), O.federn13(k, 1, .17)), speer=lambda k, H: O.iklwa(k, H, .6, 1.05), schild=lambda k, p, ry: O.fellschild(k, p, -.3, .1, 1), ruecken=NIX)
neu(v, 'elit', 'spear', {'*': 'spear_1'}, kopf=lambda k: (O.kopf13_(k, None), O.fellband(k, 0xb98a52), straussen(k)), speer=lambda k, H: O.iklwa(k, H, .72, 1.3), schild=lambda k, p, ry: O.fellschild(k, p, -.3, .15, 1), rumpf_plus=lambda k: O.perlkragen(k))
# ====================================================================== 14 Nordmänner
v = D.V14
neu(v, 'sword', 'sword', {'*': 'sword_1'}, kopf=lambda k: D.nasal(k, STL, T, 0), rumpf=lambda k: D.kette14(k, 1.05), klinge=lambda k, H: swordw(k, H, .44, .052))
neu(v, 'musk', 'musk', {'rumpf': 'sword', 'arm': 'sword', 'bein': 'sword'}, kopf=lambda k: D.nasal(k, IRN, T, 1), gewehr=dict(L=.6, r=.017, stock=0x5a3a24), flinte=flinte(LEA2), rumpf_plus=lambda k: (horn_(k), guertelaxt(k)), ruecken=lambda k: D.rund14(k, (0, .29, -.13), PI, .13))
neu(v, 'elit', 'spear', {'rumpf': 'spear', 'arm': 'spear', 'bein': 'sword', 'ruecken': 'worker'}, kopf=lambda k: wolfskopf(k), speer=langaxt, schild=NIX, ruecken=lambda k: fell_ruecken(k, 0x8a8d92, .34), rumpf_plus=lambda k: (k.cyl(0x8a8d92, (0, .215, 0), .125, .05, 8, 1.05, sq=.84), schulter(k, 0x9a9da2, (.075, .05, .08))))
neu(v, 'gren', 'gren', None, bombe=lambda k, H: brandkrug(k, H, 0x2f2a28, 0x8a5a34), rumpf_plus=lambda k: schurz_(k, 0x4a3426))
neu(v, 'guard', 'musk', {'arm': 'knight', 'bein': 'sword_1'}, rumpf=lambda k: D.kette14(k, 1.08, T, True), kopf=lambda k: D.nasal(k, STL, GOLD, 1, T), gewehr=dict(L=.62, r=.019, stock=0x3a2a1e), flinte=flinte(GOLD, None, True), ruecken=lambda k: (cape(k, T, 't', .36, .15), langaxt_ruecken(k)), rumpf_plus=lambda k: A.pelzkragen(k, 0x6a5a4a))
def langaxt_ruecken(k): k.rod(WOOD2, (-.12, .12, -.19), (.13, .62, -.17), .014, 5); two(k, [(.1, .56, -.175), (.13, .63, -.175), (.24, .62, -.175), (.25, .5, -.175), (.19, .47, -.175)], [(0, 1, 2, 3, 4)], 0xd3d8de)
# ====================================================================== 15 Mongolen
v = D.V15
neu(v, 'archer', 'archer', {'*': 'archer_1'}, bogen=dict(L=.29, wood=0x3a2418, rec=True, tip=BEIN), kopf=lambda k: D.pelzhut(k))
neu(v, 'musk', 'musk', {'rumpf': 'archer', 'arm': 'archer', 'bein': 'archer'}, kopf=lambda k: D.pelzhut(k, T, 0x5a3f2c), gewehr=dict(L=.78, r=.015, lunte=True, stock=0x5a3a24), flinte=lambda k, p, **kw: (flinte(T)(k, p, **kw), [k.rod(HOLZ, (p[0], p[1] - .01, p[2] + .5), (p[0] + q * .06, p[1] - .16, p[2] + .44), .008, 3) for q in (1, -1)]), rumpf_plus=lambda k: (horn_(k), beutel(k), saber(k)))
neu(v, 'guard', 'musk', {'rumpf': 'knight', 'arm': 'knight', 'bein': 'sword_1'}, kopf=lambda k: D.helm15(k), gewehr=dict(L=.72, r=.017, stock=0x3a2a1e), flinte=flinte(GOLD, None, True), ruecken=lambda k: cape(k, 0x2f4a7a, 'v', .34, .14), rumpf_plus=lambda k: saber(k))
neu(v, 'drag', 'drag', {'rumpf': 'rider', 'arm': 'rider', 'kopf': 'rider'}, kopf=lambda k: D.pelzhut(k, T), gewehr=dict(L=.52, r=.015, stock=0x5a3a24), flinte=flinte(T), rumpf_plus=lambda k: beutel(k), ruecken=lambda k: k.cyl(LEA, (.06, .26, -.12), .04, .24, 6, 1.1, (0, 0, -.4)))
neu(v, 'cuir', 'knight', {'*': 'knight'}, lanze=lambda k, H: D.speer15(k, H, 1.35, 1.3, True), kopf=lambda k: (D.helm15(k, IRN, None), k.rod(IRN, (0, .66, 0), (0, .8, 0), .01, 4), busch(k, (0, .74, -.01), .13, .045, T)), rumpf=lambda k: D.lamellen15(k, 0x8a2f28, 1.07))
# ====================================================================== 16 Inka
v = I.V16; FED16 = (I.ROT16, I.WEI16)
chuspa_ = lambda k: (strap(k, 1, I.GEL16, .018), k.box(T, (-.112, .17, .05), (.05, .07, .035), b=0, m='t'), k.box(I.GEL16, (-.112, .155, .07), (.05, .014, .004), b=0))
neu(v, 'archer', 'gren', {'*': 'archer_1', 'ruecken': 'worker'}, bombe=sling, linke=stein, ruecken=NIX, rumpf_plus=chuspa_, kopf=lambda k: I.muetze16(k, T))
neu(v, 'xbow', 'archer', {'*': 'archer'}, bogen=dict(L=.345, wood=0x2a1c14, tip=T), rumpf=lambda k: (I.unku(k, T, 0xc98a4a, False), k.cyl(0xc98a4a, (0, .27, 0), .103, .1, 8, .98, sq=.78)), kopf=lambda k: (I.kopf16(k, 0x3f8f5a), crown(k, .572, ((0x3f8f5a, 'v'), (I.GEL16, 'v')), 9, .11, .09, 0x3f8f5a, 'v', .3)))
neu(v, 'gren', 'gren', None, bombe=glutstein, linke=lambda k, H: k.ball(0xe9dfc8, (H[0], H[1] + .02, H[2] + .015), .036, 0), rumpf_plus=lambda k: schurz_(k, 0x6a4a2c))
neu(v, 'musk', 'musk', {'bein': 'spear', 'arm': 'spear', 'rumpf': 'archer_1', 'ruecken': 'worker'}, rumpf=lambda k: I.unku(k, T, I.ROT16, True), kopf=lambda k: (I.kopf16(k, I.ROT16), SP.feder3(k, FED16, .15, .59, -.02, 2, .06, .024)), gewehr=dict(L=.64, r=.014, stock=0x6a4a2c), flinte=flinte(I.ROT16, FED16), rumpf_plus=lambda k: (chuspa_(k), horn_(k), guertelkeule(k, -1, BRONZE)), ruecken=lambda k: deckenrolle(k, I.WOL16))
neu(v, 'guard', 'musk', {'rumpf': 'knight', 'bein': 'sword_1', 'arm': 'sword_1', 'ruecken': 'worker'}, kopf=lambda k: (I.helm16(k, GOLD, T, GOLD), goldohr(k)), gewehr=dict(L=.68, r=.015, stock=0x3a2a1e), flinte=flinte(GOLD, FED16, True), rumpf_plus=lambda k: I.tocapu16(k, .3, 1.06), ruecken=lambda k: cape(k, T, 't', .33, .14))
neu(v, 'run', 'sword', {'rumpf': 'worker_1', 'bein': 'archer', 'arm': 'archer', 'ruecken': 'worker'}, rumpf=lambda k: I.unku(k, T, None, True, .97), kopf=lambda k: (I.kopf16(k, I.WEI16), SP.feder3(k, (I.WEI16,), .2, .58, -.03, 3, .045, .024)), klinge=lambda k, H: I.keule16(k, H, .9), schild=lambda k, p, ry: I.schild16(k, p, ry, .07, .08, False), ruecken=lambda k: [k.tube(c, [(q, .4, -.115), (q * 1.1, .28, -.15), (q * .9, .16, -.13)], .009, 3) for q, c in ((-.05, I.ROT16), (-.02, I.GEL16), (.01, T), (.04, I.WEI16))])
neu(v, 'elit', 'sword', {'*': 'sword_1'}, kopf=lambda k: (I.helm16(k, I.ROT16, I.WEI16, GOLD), goldohr(k)), klinge=lambda k, H: axt(k, H, .4, I.BRZ16, 0x6a4a2c, .45, 1.2, True), rumpf_plus=lambda k: k.cyl(GOLD, (0, .33, .096), .045, .014, 9, 1, (PI / 2, 0, 0)))
# ====================================================================== 17 Mexica
v = I.V17; FED17 = (I.TUR17, T)
neu(v, 'xbow', 'gren', {'*': 'archer_1', 'ruecken': 'worker'}, bombe=pfeilhand, linke=lambda k, H: speerbuendel(k, H), ruecken=NIX, kopf=lambda k: (I.kopf17(k), SP.feder3(k, (I.TUR17, T, I.WEI17), .16, .58, -.04, 3)))
neu(v, 'sword', 'sword', {'*': 'sword'}, klinge=lambda k, H: keule(k, H, .33, .065, 0x6a4226), rumpf=lambda k: I.ichca(k, I.WEI17, 1.05, T), kopf=lambda k: I.spitzmuetze(k))
neu(v, 'gren', 'gren', None, bombe=lambda k, H: brandkrug(k, H, 0xb0603a, I.TUR17), kopf=lambda k: I.kopf17(k, True, T))
neu(v, 'musk', 'musk', {'bein': 'spear', 'arm': 'spear', 'ruecken': 'worker'}, rumpf=lambda k: I.ichca(k, I.WEI17, 1.03, T), kopf=lambda k: (I.kopf17(k, True, T), SP.feder3(k, FED17, .17, .58, -.03, 2, .05)), gewehr=dict(L=.64, r=.014, stock=0x6a4a2c), flinte=flinte(I.TUR17, FED17), rumpf_plus=lambda k: (horn_(k), guertelkeule(k)), ruecken=NIX)
neu(v, 'guard', 'musk', {'bein': 'sword_1', 'arm': 'sword_1', 'ruecken': 'worker'}, rumpf=lambda k: I.anzug(k, 0x3f8f5a, 1.05), kopf=lambda k: (I.kopf17(k, True, I.ROT17), crown(k, .575, ((0x3f8f5a, 'v'), (T, 't')), 10, .2, .09, GOLD, 'v', .15)), gewehr=dict(L=.68, r=.015, stock=0x3a2a1e), flinte=flinte(GOLD, FED17, True), ruecken=lambda k: fan(k, (0, .44, -.12), .03, .26, 9, 1.2, [(I.WEI17, 'v'), (0x3f8f5a, 'v'), (T, 't')], -.08, .034))
neu(I.VU17, 'run', 'sword', None, klinge=lambda k, H: I.macua(k, H, .36, .06), schild=lambda k, p, ry: I.chimalli(k, p, ry, .1, (I.WEI17, T)), ruecken=NIX)
neu(v, 'elit', 'sword', {'*': 'sword_1'}, rumpf=lambda k: I.anzug(k, 0xd9a24a, 1.07, 0x3a2a1e), arm=a_(0xd9a24a), bein=lambda k: hose(k, 0xd9a24a, 0xc9b08a), kopf=lambda k: I.jaguarhelm(k), klinge=lambda k, H: I.macua(k, H, .52, .085), schild=lambda k, p, ry: I.chimalli(k, p, -.35, .14, (T, I.GEL17)), ruecken=lambda k: SP.feder3(k, (T, I.TUR17, T), .3, .42, -.13, 3, .07, .04))
# ====================================================================== 18 Ägypter
v = D.V18
neu(v, 'sword', 'sword', {'*': 'sword_1'}, klinge=krummklinge)
neu(v, 'archer', 'archer', {'*': 'archer'}, bogen=dict(L=.32, wood=0x5a3a24, tip=T), arm=lambda k: dict(c=0x4a2f20, faust=None, w=1., zier=oberarm(GOLD, 1.08, .3, .5), haut=0x4a2f20), kopf=lambda k: (head(k, 0x4a2f20, 0x1a1210, hairs=False), k.ball(0x1a1210, (0, .55, -.015), (.1, .075, .098), 1, .04, (0, 0, 0)), k.cyl(T, (0, .56, -.004), .1, .024, 8, m='t'), SP.feder3(k, (0xf7f2e6,), .17, .6, -.03, 1, 0, .026)), bein=lambda k: barfuss(k, 0x4a2f20, 0x8a6440))
neu(v, 'xbow', 'archer', {'*': 'archer_1'}, bogen=dict(L=.29, wood=0xd8a23a, rec=True, tip=OBS), kopf=lambda k: D.nemes(k, 0x3a4a6a, GOLD, False), ruecken=lambda k: (quiver(k, 6), form(k, (0, .27, -.15), PI, WAPPEN(.08, .12), 0xeee4d0, 0x8a5a34)))
neu(v, 'gren', 'gren', None, bombe=lambda k, H: brandkrug(k, H, 0x2a4aa0, GOLD), kopf=lambda k: A.kopftuch(k, 0xe9dfc8, T), rumpf_plus=lambda k: schurz_(k, 0x7a5a3a))
neu(v, 'musk', 'musk', {'rumpf': 'spear_1', 'arm': 'spear_1', 'bein': 'spear_1'}, kopf=lambda k: D.nemes(k, T, 0xf4ecdc, False), gewehr=dict(L=.66, r=.015, stock=0x5a3a24), flinte=flinte(GOLD), rumpf_plus=lambda k: (horn_(k), beutel(k)))
neu(v, 'guard', 'musk', {'arm': 'sword_1', 'bein': 'sword_1'}, rumpf=lambda k: D.schuppe18(k, BRONZE, 1.07), kopf=lambda k: (head(k, D.V18.haut, 0x2a1d16, 0x2a1d16, hairs=False), glocke(k, [(.104, .54), (.1, .6), (.06, .665), (0, .68)], [GOLD, BRONZE, BRONZE], 8), [k.tube(BEIN, [(q * .08, .61, 0), (q * .15, .65, 0), (q * .15, .74, .01)], [.024, .018, .006], 5) for q in (1, -1)], k.ball(GOLD, (0, .72, 0), .034, 0)), gewehr=dict(L=.66, r=.017, stock=0x3a2a1e), flinte=flinte(GOLD, None, True), ruecken=lambda k: rund(k, (0, .29, -.13), PI, .13, (T,), BRONZE, BRONZE, 10))
neu(v, 'drag', 'drag', {'rumpf': 'archer', 'kopf': 'worker'}, ross=lambda k: kamelsitz(k, 0xe0c08a, GOLD), kopf=lambda k: A.kopftuch(k, T, GOLD), gewehr=dict(L=.62, r=.013, stock=0x5a3a24), flinte=flinte(GOLD, None, True))
# ====================================================================== 19 Mali
v = I.V19
neu(v, 'musk', 'musk', {'bein': 'archer', 'arm': 'spear', 'ruecken': 'worker'}, rumpf=lambda k: I.boubou(k, T, I.IND19, 1.02, I.GEL19), kopf=lambda k: I.turban(k, I.WEI19), gewehr=dict(L=.8, r=.014, stock=0x5a3a24), flinte=flinte(I.ROT19, None, True), rumpf_plus=lambda k: (horn_(k), beutel(k, I.LED19)), ruecken=NIX)
neu(v, 'guard', 'musk', {'arm': 'sword_1', 'bein': 'sword_1'}, rumpf=lambda k: (I.boubou(k, I.WEI19, T, 1.05, I.GEL19), I.kette(k, 1.07)), kopf=I.g19, gewehr=dict(L=.74, r=.017, stock=0x3a2a1e), flinte=flinte(GOLD, None, True), ruecken=lambda k: cape(k, T, 't', .34, .15), rumpf_plus=lambda k: k.cyl(GOLD, (0, .31, .108), .036, .014, 9, 1, (PI / 2, 0, 0)))
neu(v, 'skirm', 'skirm', {'rumpf': 'archer', 'bein': 'archer', 'arm': 'archer'}, kopf=lambda k: (I.kopf19(k), glocke(k, [(.1, .545), (.1, .6), (.05, .69), (0, .7)], [0x8a5a34, 0xa86a3a, 0xa86a3a], 8), [k.box(BEIN, (math.sin(a) * .1, .575, math.cos(a) * .1), (.016, .04, .012), (0, a, 0), b=0) for a in (-.8, -.3, .3, .8)]), rumpf_plus=lambda k: ([k.box(c, (x, y, .1), (.026, .026, .012), b=0) for x, y, c in ((-.045, .34, LEA), (.0, .3, BEIN), (.045, .34, LEA), (-.03, .26, BEIN), (.035, .26, LEA))], horn_(k)))
neu(v, 'gren', 'gren', None, bombe=lambda k, H: brandkrug(k, H, 0xd9a24a, T, 1.15))
neu(v, 'cuir', 'knight', {'*': 'knight'}, rumpf=lambda k: (I.boubou(k, I.WEI19, T, 1.1, I.GEL19, None, False), [k.box(T if (i + j) % 2 else 0xd2c4a6, (-.05 + i * .05, .27 + j * .05, .108), (.045, .045, .014), b=0, m='t' if (i + j) % 2 else 'v') for i in range(3) for j in range(3)]), kopf=lambda k: I.helm19(k), ross=I.VU19.ross['*'], sitz=(I.IND19, I.LED19))
ALL = M
