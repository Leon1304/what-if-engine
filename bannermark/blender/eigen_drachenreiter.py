# Eigene Truppen und Spezialeinheiten von Volk 50 Drachenreiter (Gruppe v50), nach dem Muster von eigen.py: xbow Klippenjäger · musk Glutbüchse · guard Hortwache · skirm Aschläufer · gren Feuerei-Werfer · cuir Panzerreiter in
# Schuppen · u_sp50a Drachenknappe (langer Schuppenmantel, Futterbeutel am Gürtel, Hornspeer) · u_sp50b Jungdrache: jung und tapsig, läuft als Tier am Boden
from eigen import *
import volk_drachenreiter as P
from volk_drachenreiter import V50 as v, auge, H50, HA50, HA2, HA3, SCHU, SCHU2, SCHU3, GLUT, FLAM, LED, LED2_, KOHLE, BAS, BEIN, STAHL, EISEN, BRO, HOL, HOL2, FELL, L3, G50, wurm, bh, zacke
from neuvolk import sparsam
from schlank import stange, kiste, schlauch, rohr, perle
ALL = {}
def n50(einheit, rolle, von=None, **feld): ALL[f'u_{einheit}_v50'] = U(sparsam(figur(Neu(v, von, **feld), rolle), [G50, globals()]))
def seil(k, c=0xc9b48a): schlauch(k, c, [(-.09, .2, -.12), (-.1, .33, -.125), (0, .38, -.13), (.1, .33, -.125), (.09, .2, -.12), (0, .155, -.125), (-.09, .2, -.12)], [.018] * 7, 4)
n50('xbow', 'xbow', None, rumpf=lambda k: (P.kittel(k, T, 1.02, LED2_), P.fellkragen(k)), kopf=lambda k: P.haube(k, LED, HA2, .75, BEIN, tuch_=T, bart_=HA2), ruecken=seil, arm=P.ae(FELL))
n50('musk', 'musk', None, rumpf=lambda k: (P.schuppenrock(k, T, SCHU, 1.04), P.riemen_(k, BEIN), horn_(k)), kopf=lambda k: P.flugkappe(k, SCHU2, HA50, T, FLAM), ruecken=lambda k: P.flughaut(k, SCHU2, .25, .115, rip=GLUT), arm=P.ae(SCHU), gewehr=dict(L=.8, r=.02, lunte=True, stock=HOL2, metal=BRO))
n50('guard', 'musk', {'bein': 'sword_1'}, rumpf=lambda k: (P.schuppenrock(k, STAHL, T, 1.06), P.dornen(k, T, 1.05), P.riemen_(k, LED2_)), kopf=lambda k: P.helm50(k, STAHL, HA50, 1.6, T, BRO), ruecken=lambda k: P.flughaut(k, T, .35, .14, rip=BRO, weit=1.7), arm=P.ae(STAHL, T, 1.03), gewehr=dict(L=.68, r=.017, bay=True, stock=0x3a2a1e))
n50('skirm', 'skirm', None, rumpf=lambda k: (P.kittel(k, T, 1., KOHLE), P.zahnkette(k, 5), P.riemen_(k, LED), beutel(k, LED)), kopf=lambda k: P.stirnband(k, HA3, T, None), ruecken=lambda k: P.flughaut(k, KOHLE, .3, .13, rip=GLUT, weit=1.35), arm=P.nackt(KOHLE), gewehr=dict(L=.92, r=.012, stock=HOL))
def eiergurt(k): [k.ball(GLUT if i % 2 else KOHLE, (x, y, .108), (.024, .031, .022), 0, 0, (0, 0, 0)) for i, (x, y) in enumerate(((-.055, .35), (-.01, .3), (.036, .25)))]
n50('gren', 'gren', None, bombe=lambda k, H: P.glutei(k, H, 1.2), rumpf=lambda k: (P.wams(k, T, LED, 1.08, 2, 2), P.riemen_(k, LED2_, -1, 1.07), eiergurt(k), P.dornen(k, SCHU, 1.05)), kopf=lambda k: P.haube(k, KOHLE, HA2, .6, FLAM, bart_=HA2), ruecken=lambda k: (rohr(k, HOL2, (0, .19, -.15), .075, .17, 7, 1.15), [k.ball(c, (x, .37, -.15 + z), (.036, .045, .036), 0, 0, (0, 0, 0)) for x, z, c in ((-.03, .02, KOHLE), (.035, .0, GLUT), (0, -.04, KOHLE))]))
n50('cuir', 'knight', {'*': 'knight'}, rumpf=lambda k: (P.schuppenrock(k, T, None, 1.05), SP.panzer(k, STAHL, 1.07), P.dornen(k, SCHU, 1.05)), kopf=lambda k: P.helm50(k, SCHU, HA50, 1.2, T, STAHL), schild=NIX, lanze=lambda k, H: P.zahnklinge(k, H, .55, STAHL, 1.15), ruecken=lambda k: P.flughaut(k, SCHU2, .3, .13, rip=T), ross=lambda k: P.bergpferd(k, 0x3a3234, 0x171415, BRO, True, leicht=True, stirn=SCHU), arm=P.ae(STAHL))
# ---------- Drachenknappe ----------
def knappenmantel(k):
    """Knielanger Mantel aus Drachenschuppen, vorn geschlossen, Kragen und breite Schärpe in Spielerfarbe"""
    lat(k, [(.158, .062), (.128, .15), (.104, .235)], tint(SCHU2, .9), 9, ph=PI / 9, s=(1, 1, .84), cap=False); lat(k, [(.104, .233), (.106, .33), (.1, .4), (.055, .443)], SCHU2, 8, ph=PI / 8, s=(1, 1, .8))
    for i, (y, r, c) in enumerate(((.13, .134, SCHU), (.175, .122, SCHU3), (.22, .11, SCHU), (.33, .104, SCHU3), (.375, .1, SCHU))): P.zipfel(k, y, r, .07, c, 9, 1.05, .024, PI / 9 * (i % 2))
    lat(k, [(.116, .205), (.112, .25)], T, 8, ph=PI / 8, s=(1, 1, .84), cap=False, m='t'); P.zipfel(k, .45, .075, .1, T, 8, 1.1, .075, PI / 8); two(k, [(.02, .235, .1), (.07, .235, .092), (.085, .1, .13), (.03, .085, .14)], [(0, 1, 2, 3)], T, 't')
def futterbeutel(k):
    """Prall gefüllter Futterbeutel, oben schauen Fische heraus"""
    k.ball(0xa9824e, (-.145, .17, .01), (.058, .07, .066), 1, 0, (0, 0, 0)); rohr(k, LED2_, (-.145, .222, .01), .04, .022, 6, 1.15); k.add([(-.195, .185, -.02), (-.2, .185, .035), (-.198, .14, .03), (-.196, .14, -.015)], [(0, 1, 2, 3)[::-1]], T, 't')
    for x, z, r in ((-.16, .02, .25), (-.13, -.005, -.3)): k.add([(x - .018, .235, z), (x + .018, .235, z), (x + .012 + r * .05, .3, z), (x + r * .06, .315, z), (x - .012 + r * .05, .3, z), (x + r * .06 + .02, .35, z), (x + r * .06 - .02, .35, z)], [(0, 1, 2, 3, 4), (4, 3, 2, 1, 0), (3, 5, 6), (3, 6, 5)], 0x9fb4c0)
def hornspeer(k, H):
    """Treiberspeer: Klinge aus einem Drachenzahn, dahinter ein Haken und lange Bänder"""
    b, a = schaft(k, H, 1.16, -.27, HOL, .0145); klinge_(k, b, a, [(-.02, -.05), (.02, -.05), (.044, .06), (.0, .25), (-.03, .08)], BEIN, .02); x, y, z = b; schlauch(k, KOHLE, [(x, y - .06, z), (x + .075, y - .05, z), (x + .095, y - .12, z + .01)], [.014, .013, 0], 4); k.cyl(BRO, (x, y - .09, z - .005), .023, .05, 5)
    for q, l in ((1, .24), (-1, .3)): two(k, [(x, y - .1, z), (x + q * .02, y - .12, z - .05), (x + q * .035, y - .1 - l, z - .08), (x + q * .005, y - .06 - l, z - .04)], [(0, 1, 2, 3)], T, 't')
def knappe(k):
    """Junges Gesicht unter zurückgeschlagener Haube, roter Schopf, Drachenbrille auf der Stirn"""
    head(k, H50, 0xb04a24, None, hairs=True); lat(k, [(.097, .553), (.096, .582)], T, 8, (0, 0, -.006), PI / 8, cap=False, m='t'); [stange(k, 0xb04a24, (x, .6, z), (x * 1.9, .68 + .02 * (i % 2), z * 1.7 - .03), .03, 4, 0) for i, (x, z) in enumerate(((-.04, .03), (.03, .04), (0, -.02), (-.035, -.06), (.04, -.055)))]
    for s in (1, -1): rohr(k, BRO, (s * .04, .582, .086), .028, .02, 6, 1, (PI / 2, 0, 0)); k.add([(s * .04 + math.sin(i / 6 * TAU) * .021, .582 + math.cos(i / 6 * TAU) * .021, .105) for i in range(6)], [tuple(range(6))[::-1]], FLAM, jit=0)
    k.ball(SCHU2, (0, .425, -.09), (.1, .05, .05), 0, 0, (0, 0, 0)); P.hoerner(k, .42, .55, KOHLE, .05, z=-.11)
n50('sp50a', 'spear', {'*': 'spear_1'}, rumpf=lambda k: (knappenmantel(k), futterbeutel(k), P.dornen(k, BRO)), kopf=knappe, schild=NIX, speer=hornspeer, ruecken=lambda k: (strap(k, 1, LED2_, .022, f=1.08, o=.012), rohr(k, FELL, (-.1, .33, -.14), .042, .2, 6, 1, (0, 0, -PI / 2), unten=True, oben=True)), arm=P.ae(LED2_, SCHU, 1.05))
# ---------- Jungdrache ----------
JR, JS, JB = 0xb84a2c, 0x7e2f22, 0xf0cd92
def pfote(k, i, p, r, hinten):
    """Kurzes, dickes Bein mit großer Tatze, Ursprung an der Hüfte"""
    x, y, z = p
    with k.part(f'leg{i}', p):
        k.ball(JR, (0, -.02, 0), (r, r * 1.35, r * 1.3), 1, 0, (0, 0, 0)); schlauch(k, [JR, JS], [(0, -.05, 0), (0, -y * .56, .03 if hinten else -.02), (0, -y + .045, 0)], [r * .8, r * .66, r * .55], 6)
        lat(k, [(r * .95, .0), (r * .9, .045), (r * .5, .075)], JS, 7, (0, -y, .035), s=(1, 1, 1.3), cap=True); [stange(k, BEIN, (d, -y + .025, .13), (d * 1.3, -y + .008, .2), .024, 4, 0) for d in (-.05, 0, .05)]
def stummel(k, s):
    """Flaumige Stummelschwinge, zum Fliegen noch viel zu klein"""
    q = lambda p: (s * p[0], p[1], p[2]); S, E, W = (.12, .68, .1), (.29, .95, .02), (.42, .87, .14); F = [(.56, .98, .0), (.52, .9, -.14), (.38, .84, -.22)]; B = (.14, .7, -.2)
    for i in range(2): m = L3(L3(F[i], F[i + 1], .5), W, .25); bh(k, [q(p) for p in (W, F[i], m, F[i + 1])], (0xe08a4a, 0xd0743c)[i], s=s)
    m = L3(L3(F[2], B, .5), E, .3); bh(k, [q(p) for p in (E, W, F[2], m, B)], 0xe08a4a, s=s); bh(k, [q(p) for p in (S, E, B)], 0xd0743c, s=s)
    schlauch(k, JR, [q(S), q(E), q(W)], [.06, .045, .035], 5, anfang=True, ende=True); [stange(k, JS, q(W), q(f), .02, 4, 0) for f in F]; stange(k, BEIN, q(W), q((.43, .96, .23)), .02, 4, 0)
def u_sp50b(k):
    """Jungdrache: großer Kopf mit runden Augen, runder Bauch, dicke Pfoten, kurzer Hals, Halstuch und Decke in Spielerfarbe. Maul bei y .85, z .95"""
    k.ao = .3
    co = P.fell_(8, JS, JR, JB); S = [(.48, -.5, .11, .11), (.49, -.38, .22, .21), (.48, -.16, .285, .265), (.5, .08, .28, .265), (.56, .28, .225, .215), (.62, .4, .13, .13)]; f = wurm(k, S, co, 8); at = lambda z: next(j + (z - S[j][1]) / (S[j + 1][1] - S[j][1]) for j in range(5) if S[j][1] <= z <= S[j + 1][1])
    for z in (-.34, -.46): zacke(k, f(PI / 2, at(z), -.015), .08, .11, GLUT, .018)
    A = [PI / 2 + a for a in (-1.2, -.6, .6, 1.2)]; Z = (-.26, -.18, .08, .17)
    for i in range(3):
        for j in range(3): k.add([f(A[j], at(Z[i]), .02), f(A[j + 1], at(Z[i]), .02), f(A[j + 1], at(Z[i + 1]), .02), f(A[j], at(Z[i + 1]), .02)], [(0, 1, 2, 3)], T if j == 1 else tint(T, .9), 't', jit=.02)
    for s in (0, 1):
        a, b = (A[0], A[0] - .3) if not s else (A[3], A[3] + .3)
        for i in range(3): z0, z1 = Z[0] + (Z[3] - Z[0]) * i / 3, Z[0] + (Z[3] - Z[0]) * (i + 1) / 3; q = [f(a, at(z0), .02), f(a, at(z1), .02), f(b, at((z0 + z1) / 2), .028)]; k.add(q, [(0, 1, 2)[::-1 if s else 1]], BRO)
    for i, (x, z, r) in enumerate(((.19, .2, .1), (-.19, .2, .1), (.2, -.28, .118), (-.2, -.28, .118))): pfote(k, i, (x, .4, z), r, i > 1)
    stummel(k, 1); stummel(k, -1)
    with k.part('tail', (0, .55, -.46)):
        Z = [(.24, -.4, .028, .028), (.07, -.3, .055, .055), (-.03, -.15, .09, .09), (-.03, .06, .13, .13)]; g = wurm(k, Z, co, 8, (True, True)); [zacke(k, g(PI / 2, u, -.012), .045 + .012 * u, .09, GLUT, .015) for u in (.7, 1.3, 1.9)]
        [bh(k, [(0, .18, -.34), (s * .11, .24, -.35), (0, .36, -.42)], 0xe08a4a, s=s) for s in (1, -1)]
    with k.part('head', (0, .63, .34)):
        wurm(k, [(-.04, -.1, .15, .16), (.08, .02, .13, .135), (.22, .1, .125, .125)], co, 8, (False, False))
        lat(k, [(.19, -.05), (.17, .03), (.135, .07)], T, 8, (0, .035, .01), rx=.75, cap=False, m='t'); two(k, [(-.1, .0, .14), (.1, .0, .14), (.02, -.17, .22), (-.03, -.15, .22)], [(0, 1, 2, 3)], T, 't')
        with k.at((0, .31, .13)):
            h = wurm(k, [(.03, -.17, .13, .12), (.07, -.05, .205, .19), (.06, .1, .205, .18), (-.005, .24, .15, .12), (-.02, .38, .125, .09), (-.03, .465, .08, .055)], co, 8); auge(k, h, .3, 2.12, .4, .5, (0xffd84a, 0x1a1012), JS, 8, .014, .5, 0xffffff)
            wurm(k, [(-.09, .0, .14, .05), (-.135, .2, .115, .04), (-.15, .41, .075, .025)], lambda j, i: JB, 8); k.add([(-.09, -.09, .16), (.09, -.09, .16), (.055, -.12, .41), (-.055, -.12, .41)], [(0, 3, 2, 1)], 0xd8604a); k.add([(-.03, -.105, .2), (.03, -.105, .2), (.022, -.115, .44), (-.022, -.115, .44)], [(0, 3, 2, 1)], 0xe88a7a)
            for s in (1, -1):
                schlauch(k, [KOHLE, BEIN], [(s * .09, .21, -.04), (s * .125, .285, -.1), (s * .115, .33, -.17)], [.04, .03, 0], 5); bh(k, [(s * .18, .05, -.05), (s * .34, .16, -.17), (s * .27, .05, -.16), (s * .31, -.07, -.17)], 0xe08a4a, s=s); perle(k, KOHLE, (s * .05, .04, .425), .017); stange(k, BEIN, (s * .075, -.06, .39), (s * .075, -.11, .395), .016, 3, 0)
            zacke(k, (0, .235, .02), .07, .09, GLUT, .018); zacke(k, (0, .235, -.09), .06, .08, GLUT, .018)
ALL['u_sp50b_v50'] = u_sp50b
