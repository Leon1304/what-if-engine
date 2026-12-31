# Eigene Truppen und Spezialeinheiten von Volk 49 Terrakotta-Heer (Gruppe v49), nach dem Muster von eigen_ming.py: xbow Wallarmbruster · musk Feuerrohrschütze · guard Leibwache des Ersten Kaisers ·
# skirm Späher mit Bronzerohr · gren Scherbenwerfer · cuir Panzerreiter aus Ton · u_sp49a kniender Armbrustschütze · u_sp49b Bronzewagen mit vier Pferden und Schirm; dazu p_scherben (Tonscherben).
from eigen import *
import volk_terrakotta as M49
from volk_terrakotta import V49 as v, H49, TON, TON2, TON3, TON4, RISS, BRUCH, RITZ, HAAR, GRT, GRT2, GSP, PUR, KNO, ROTF, SCHW, BRZ, BRZ2, HOL, HOL2, ZIEGEL, OCKER, GRAUB, SCHWG, AT, G49, mantel, panzer49, platten, weste, helm49, krone49, kappe49, muetze49, zopf49, dutt49, kopf49, knoten, riss, rest, strap, wickel, koecher49, ge, jian, gebrannt, ton_, maske49, scharte, abplatz, schaerpe
from neuvolk import sparsam
from schlank import rohr, stange, kiste, torso_s, head_s, arm_s
ALL = {}
def n49(einheit, rolle, ton, von=None, **feld): ALL[f'u_{einheit}_v49'] = ton_(U(sparsam(figur(Neu(v, von, **feld), rolle), [G49, globals()])), ton)
n49('xbow', 'xbow', ZIEGEL, {'*': 'xbow'}, rumpf=lambda k: (torso(k, TON, 'v', TON, 'v', SCHW, 1.02), [k.cyl(c, (0, .255 + i * .072, 0), .108, .068, 8, .95, m='t', sq=.78) for i, c in enumerate((T, T))], platten(k, T, None, 1., None), abplatz(k, 1.)), arm=AT(), kopf=lambda k: muetze49(k, TON2, T), bein=lambda k: wickel(k), ruecken=lambda k: koecher49(k, 2))
n49('musk', 'musk', GRAUB, None, rumpf=lambda k: (mantel(k, TON, None, T, 1.04, True), weste(k, 1.04), strap(k, 1, TON2, .024), horn_(k)), arm=AT(T), kopf=lambda k: dutt49(k, T), gewehr=dict(L=.92, r=.0135, lunte=True, stock=HOL2, metal=BRZ), ruecken=lambda k: deckenrolle(k, T))
n49('guard', 'musk', SCHWG, None, rumpf=lambda k: panzer49(k, T, None, 1.07), arm=AT(T, 1.04), kopf=M49.g49, bein=lambda k: wickel(k, TON2, TON3, w=1.04), gewehr=dict(L=.72, r=.016, bay=True, stock=HOL2, metal=BRZ), ruecken=lambda k: M49.cape(k, T, 't', .25, .12, y=.4))
n49('skirm', 'skirm', OCKER, None, rumpf=lambda k: (mantel(k, w=.98), strap(k, 1, T, .05), beutel(k, TON2)), arm=AT(T), kopf=lambda k: zopf49(k, T, True), bein=lambda k: wickel(k), gewehr=dict(L=.92, r=.012, stock=HOL, metal=BRZ), ruecken=lambda k: deckenrolle(k, T))
n49('gren', 'gren', ZIEGEL, None, bombe=lambda k, H: brandkrug(k, (H[0], H[1] + .02, H[2] + .03), TON2, T, 1.12), rumpf=lambda k: (panzer49(k, T, None, 1.07, niet=None, latz=None), schuerze(k, TON2, .13, .15, .1, .128), [(k.ball(TON3, (x, .19, .145), .034, 0), k.cyl(KNO, (x, .22, .145), .013, .018, 5)) for x in (-.055, .055)]), arm=AT(TON2, 1.06), kopf=lambda k: helm49(k, TON2, TON3, TON3, T))
n49('cuir', 'knight', GRAUB, {'*': 'knight'}, rumpf=lambda k: panzer49(k, T, None, 1.07, latz=TON2), arm=AT(T, 1.08), kopf=lambda k: helm49(k, TON2, TON3, TON3, T, T), schild=NIX, lanze=lambda k, H: jian(k, H, .6, HOL2), ruecken=lambda k: M49.cape(k, T, 't', .27, .13, flare=1.5), ross=lambda k: (M49.ross49(k, TON2, TON4, True), brust(k, T, .28, .315, True), rossstirn(k, TON3, None), k.cone(T, (0, .77, .36), .034, .13, 5, m='t'))[0])
# ---------- Spezialeinheiten ----------
def kniepanzer(k):
    """Panzer des knienden Schützen: bemalte Schuppenreihen, breite Schulterlagen, Halstuch und Rock aus Ton mit abgeplatzten Ecken"""
    w = 1.05; torso(k, TON, 'v', TON, 'v', SCHW, w * .98); M49.ringe(k, T, T, 3, w); M49.nieten(k, w, KNO, 3); platten(k, T, None, 1.03); schal(k, TON3, .098, .392); M49.lappen(k, T, 7, w, .085, .004, .232); scharte(k, w); abplatz(k, w)
    riss(k, [(2.7, .39), (2.9, .345), (2.75, .3), (3.05, .255)], .12, .094)
def grossarmbrust(k, H): M49.armbrust49(k, H, .46); k.box(BRZ, (H[0] - .02, H[1] + .062, H[2] + .02), (.012, .05, .012), b=0); k.box(KNO, (H[0] - .02, H[1] + .035, H[2] + .19), (.052, .012, .02), b=0)
n49('sp49a', 'xbow', GRAUB, {'*': 'xbow'}, rumpf=kniepanzer, kopf=lambda k: dutt49(k), arm=AT(T, 1.04), bein=lambda k: wickel(k, TON3, T, w=1.05), armbrust=grossarmbrust,
    ruecken=lambda k: (koecher49(k, 5), k.rod(BRZ2, (-.1, .12, -.1), (-.075, .33, -.125), .015, 4), k.rod(T, (-.075, .33, -.125), (-.067, .4, -.133), .013, 4, m='t')))
def zugpferd(k, x, c, m, innen):
    """Tonpferd vor dem Wagen ohne Beine: Leib, Hals, gestutzte Mähne, Kopfputz und Brustband in Spielerfarbe, Bronzejoch auf dem Nacken"""
    with k.at((x, 0, 0)):
        loft(k, c, [(0, .47, -.3, .05, .07), (0, .455, -.2, .108, .115), (0, .46, .18, .106, .125), (0, .5, .29, .045, .06)], 6, caps=(True, False)); stange(k, c, (0, .5, .2), (0, .72, .37), .082, 5, .72); stange(k, c, (0, .745, .32), (0, .655, .52), .062, 4, .62, anfang=True, ende=True)
        two(k, [(0, .56, .13), (0, .67, .19), (0, .82, .31), (0, .81, .37), (0, .72, .32)], [(0, 1, 2, 3, 4)], m); two(k, [(-.028, .54, -.3), (.028, .54, -.3), (.03, .4, -.38), (0, .2, -.37), (-.03, .4, -.38)], [(0, 1, 2, 3, 4)], m); k.add([(-.03, .78, .33), (.03, .78, .33), (0, .78, .385), (0, .9, .33)], [(1, 0, 3), (2, 1, 3), (0, 2, 3)], T, 't'); [k.add([(q * .02, .765, .3), (q * .055, .765, .315), (q * .045, .84, .3)], [(0, 1, 2), (2, 1, 0)], c) for q in (1, -1)]
        P = [(-.113, .5, .1), (-.09, .42, .24), (0, .385, .315), (.09, .42, .24), (.113, .5, .1)]; [fq(k, [a, b, (b[0], b[1] + .05, b[2]), (a[0], a[1] + .05, a[2])], ((a[0] + b[0]) / 2, 0, .2), T, 't') for a, b in zip(P, P[1:])]
        [fq(k, [(q * .055, .59, -.1), (q * .055, .59, .08), (q * .118, .49, .08), (q * .118, .49, -.1)], (q, 1, 0), T, 't') for q in (1, -1)]; fq(k, [(-.055, .59, -.1), (.055, .59, -.1), (.055, .59, .08), (-.055, .59, .08)], (0, 1, 0), T, 't')
        fq(k, [(.112, .5, -.205), (.112, .5, -.185), (.11, .43, -.22), (.11, .43, -.235)], (1, 0, 0), M49.tonwert(RISS, c), jit=0)
def rad49(k, i, p, r=.25, n=10):
    """Speichenrad aus Bronze: flacher Reif, fünf Speichen, Nabe mit Kappe"""
    s = 1 if p[0] > 0 else -1
    with k.part(f'wheel{i}', p):
        g = lambda a, q, x: (x, math.sin(a / n * TAU) * q, math.cos(a / n * TAU) * q); b = .02
        for a in range(n): k.add([g(a, r, -b), g(a + 1, r, -b), g(a + 1, r, b), g(a, r, b), g(a, r - .042, -b), g(a + 1, r - .042, -b), g(a + 1, r - .042, b), g(a, r - .042, b)], [(0, 1, 2, 3), (3, 2, 6, 7), (1, 0, 4, 5)], BRZ if a % 2 else BRZ2, jit=.03)
        for j in range(5): a = j * 2; two(k, [g(a - .16, .03, 0), g(a + .16, .03, 0), g(a + .13, r - .035, 0), g(a - .13, r - .035, 0)], [(0, 1, 2, 3)], HOL)
        k.cone(BRZ, (s * -.03, 0, 0), .046, .11, 6, (0, 0, -s * PI / 2))
def kopf_(k): rohr(k, TON, (0, .43, 0), .058, .05, 6, 1.4); rohr(k, TON, (0, .48, 0), .081, .1, 6, 1.02); [k.add([(s * .03 - .011, .52, .0725), (s * .03 + .011, .52, .0725), (s * .03 + .011, .545, .074), (s * .03 - .011, .545, .074)], [(0, 1, 2, 3)], 0x22160f, jit=0) for s in (1, -1)]; k.add([(-.026, .494, .0725), (.026, .494, .0725), (.02, .507, .0732), (-.02, .507, .0732)], [(0, 1, 2, 3)], HAAR, jit=0)      # sparsamer Kopf mit Augen und Schnurrbart
def mann(k, p, rock, panzer_, kopf, c=TON3):
    """Stehender Tonkrieger im Wagen; die Brüstung verdeckt die Beine"""
    with k.at(p), gebrannt(k, c): rohr(k, rock, (0, .02, 0), (.128), .2, 6, .74, m=M49.mt(rock), sq=.82); rohr(k, panzer_, (0, .22, 0), .104, .2, 6, .92, m=M49.mt(panzer_), sq=.8); rohr(k, T, (0, .4, 0), .096, .045, 6, .55, m='t', sq=.8); kopf_(k); kopf(k)
def bein3(k, c, m, x):
    """Pferdebein aus zwei Abschnitten ohne Fuge, unten dunkler Huf"""
    R = [[(x + a * r, y, z + b * r) for a, b in ((-1, .8), (1, .8), (0, -1.15))] for y, z, r in ((.04, 0, .046), (-.2, .006, .027), (-.36, 0, .036))]; [k.add(R[j] + R[j + 1], [(i, i + 3, (i + 1) % 3 + 3, (i + 1) % 3) for i in range(3)], q) for j, q in ((0, c), (1, m))]
def arm4(k, s, ton=SCHWG):
    """Arm des Schützen, sparsam; Faust als kleiner Quader"""
    E, H = Vector((s * .03, -.095, 0)), Vector((s * .02, -.125, .105)); stange(k, M49.tonwert(TON, ton), (0, .012, 0), E, .042, 4, .88, anfang=True); stange(k, M49.tonwert(TON3, ton), E, H, .034, 4, .95, anfang=True); kiste(k, M49.tonwert(TON, ton), (H.x, H.y - .03, H.z), (.055, .055, .055)); return H
def bogen4(k, H):
    """Armbrust auf dem Wagen: Schaft, breiter Bogen, Sehne, Bronzeschloss, Bolzen"""
    with k.at((H[0] - .02, H[1] + .03, H[2])):
        kiste(k, HOL, (0, -.004, .03), (.044, .04, .42), ohne=()); kiste(k, T, (0, -.002, .13), (.052, .05, .07), m='t'); kiste(k, BRZ, (0, .034, -.06), (.026, .05, .024)); B = ((-.24, .1), (-.14, .2), (.14, .2), (.24, .1)); w = (.008, .02, .02, .008)
        [(k.add([(x0, .012 - a, z0), (x1, .012 - b, z1), (x1, .012 + b, z1), (x0, .012 + a, z0)], [(0, 1, 2, 3), (3, 2, 1, 0)], HOL2), k.add([(x0, .02, z0 - a), (x1, .02, z1 - b), (x1, .02, z1 + b), (x0, .02, z0 + a)], [(3, 2, 1, 0)], HOL2)) for (x0, z0), (x1, z1), a, b in zip(B, B[1:], w, w[1:])]
        [two(k, [(s * .238, .014, .104), (s * .238, .022, .104), (0, .034, -.045)], [(0, 1, 2)], KNO) for s in (1, -1)]; k.add([(-.009, .04, -.04), (.009, .04, -.04), (0, .04, .3)], [(1, 0, 2)], KNO)
def u_sp49b_v49(k):                                                     # Bronzewagen: vier Pferde nebeneinander, Kasten mit Schirm, Lenker, Hellebardier und Armbruster; Teile leg0–leg3, wheel0/1, armR, armL
    X, Zw = (.16, .485), -.5; C = ((TON2, TON4), (GRT, 0x5c4e45), (TON3, TON2), (TON, TON4))      # je Pferd Leib und Mähne, von rechts
    XX = (X[1], X[0], -X[0], -X[1])
    for i, (x, z) in enumerate(((.07, .19), (-.07, .19), (.07, -.19), (-.07, -.19))):      # leg0/2 rechtes Paar, leg1/3 linkes Paar: je zwei Pferde mit einem Bein
        with k.part(f'leg{i}', (0, .36, z + .2)):
            for dx, (c, m) in zip(XX, C):
                xx = dx + x; bein3(k, c, m, xx)
    with k.at((0, 0, .2)): [zugpferd(k, dx, c, m, abs(dx) < .3) for dx, (c, m) in zip(XX, C)]
    stange(k, HOL2, (0, .3, Zw + .2), (0, .6, .5), .022, 4); k.box(BRZ, (0, .595, .47), (1.12, .035, .045), b=0)      # Deichsel und Joch
    with k.at((0, 0, Zw)):
        k.box(HOL2, (0, .25, 0), (.62, .04, .48), b=0); f = lambda P, o, c=T, m='t': (fq(k, P, o, c, m), fq(k, [(x - o[0] * .025, y, z - o[2] * .025) for x, y, z in P], tuple(-q for q in o), HOL))
        f([(-.31, .29, .24), (.31, .29, .24), (.31, .53, .24), (-.31, .53, .24)], (0, 0, 1)); [f([(s * .31, .29, -.24), (s * .31, .29, .24), (s * .31, .53, .24), (s * .31, .45, -.24)], (s, 0, 0)) for s in (1, -1)]
        k.box(BRZ, (0, .52, .235), (.66, .035, .04), b=0); [k.beam(BRZ, (s * .315, .46, -.24), (s * .315, .54, .24), .035, .03, 0) for s in (1, -1)]
        with k.at((0, .405, .243)): maske49(k, .85)
        # Schirm: Bronzestange, flacher Kegel in Spielerfarbe mit hellem Saum
        stange(k, BRZ, (0, .27, -.02), (0, 1.13, -.02), .016, 5); lat(k, [(.44, 1.04), (.42, 1.075), (0, 1.17)], [KNO, T], 10, (0, 0, -.02)); k.add([(math.sin(i / 10 * TAU) * .44, 1.04, math.cos(i / 10 * TAU) * .44 - .02) for i in range(10)], [tuple(range(10))[::-1]], TON2); k.cone(BRZ, (0, 1.15, -.02), .03, .06, 5)
        mann(k, (.17, .27, .11), TON, T, lambda k: (rohr(k, HAAR, (0, .572, -.004), .086, .03, 6, .85, oben=True), kiste(k, TON2, (0, .6, .0), (.08, .022, .15), (.18, 0, 0))), OCKER); [stange(k, M49.tonwert(TON, OCKER), (.17 + s * .1, .65, .11), (.17 + s * .03, .56, .25), .032, 4, .8) for s in (1, -1)]; [two(k, [(.17 + s * .03, .565, .25), (.17 + s * .03, .553, .25), (dx, .655, .97)], [(0, 1, 2)], SCHW) for s, dx in ((1, .3), (-1, -.3))]
        mann(k, (-.17, .27, .09), TON, T, lambda k: (rohr(k, HAAR, (0, .575, -.01), .084, .035, 6, .75, oben=True), k.ball(HAAR, (.042, .635, -.015), .036, 0)), ZIEGEL); [stange(k, M49.tonwert(TON, ZIEGEL), (-.17 + s * .1, .65, .09), (-.29, .56 + s * .05, .16), .032, 4, .8) for s in (1, -1)]
        stange(k, HOL2, (-.3, .3, .17), (-.5, 1.28, .2), .014, 4); X_ = lambda y: -.3 - (y - .3) * .204; two(k, [(X_(y), y, z) for y, z in ((1.1, .205), (1.1, .175), (1.24, .175), (1.44, .2), (1.26, .225), (1.23, .4), (1.18, .42), (1.19, .25))], [(0, 1, 2, 3, 4), (0, 4, 5, 6, 7)], BRZ); k.cone(T, (X_(1.02), 1.02, .19), .032, .07, 4, m='t')
        with k.at((0, .27, -.13)), gebrannt(k, SCHWG): rohr(k, TON, (0, .02, 0), .128, .2, 7, .74, sq=.82); [rohr(k, c, (0, .22 + i * .1, 0), .107, .1, 7, .94, m=M49.mt(c), sq=.8, oben=i == 1) for i, c in enumerate((T, T))]; platten(k, T, None, 1., None); rohr(k, KNO, (0, .418, 0), .098, .035, 7, .6, sq=.8, oben=True); kopf_(k); rohr(k, HAAR, (0, .57, -.012), .087, .045, 6, .7, oben=True); k.ball(HAAR, (.035, .65, -.015), .034, 0)
    rad49(k, 0, (.38, .25, Zw)); rad49(k, 1, (-.38, .25, Zw)); stange(k, HOL2, (-.38, .25, Zw), (.38, .25, Zw), .02, 4)
    arms(k, lambda k: bogen4(k, arm4(k, 1)), lambda k: arm4(k, -1), .27, Zw - .13)
ALL['u_sp49b_v49'] = U(sparsam(u_sp49b_v49, [G49, globals()]))
def p_scherben(k):
    """Häufchen Tonscherben eines zerbrochenen Kriegers: Helmstück, Schulterplatte, gebogene Scherben, etwas rote Erde; Ø um .6, höchstens .18 hoch"""
    k.ao = .35; k.aos = .3; k.add([(math.sin(i / 9 * TAU) * k.R(.25, .29), .006, math.cos(i / 9 * TAU) * k.R(.25, .29)) for i in range(9)] + [(0, .045, 0)], [(i, (i + 1) % 9, 9) for i in range(9)], TON2, jit=.08)
    with k.at((-.06, .035, .03), .6, 1, .5, .35): V = lambda r, a, y: (math.sin(a) * r, y, math.cos(a) * r); A = [i / 6 * TAU * .8 for i in range(6)]; [two(k, [V(.1, a, 0), V(.1, b, 0), V(.075, b, .07), V(.075, a, .07)], [(0, 1, 2, 3)], T, 't') for a, b in zip(A, A[1:])]; [two(k, [V(.075, a, .07), V(.075, b, .07), (0, .105, 0)], [(0, 1, 2)], TON2) for a, b in zip(A, A[1:])]; k.ball(TON3, (0, .11, 0), .018, 0)
    def scherbe(p, ry, rx, w, h, c, b=.02):
        with k.at(p, ry, 1, rx): P = [(-w, 0, 0), (0, -h * .1, b), (w, h * .15, 0), (w * .75, h, 0), (.1 * w, h * .8, b), (-w * .6, h * 1.1, 0)]; k.add(P + [(x, y, z - .014) for x, y, z in P], [(0, 1, 4, 5), (1, 2, 3, 4), (11, 10, 7, 6), (10, 9, 8, 7)] + [((i + 1) % 6, i, i + 6, (i + 1) % 6 + 6) for i in range(6)], c, M49.mt(c), jit=.05)
    for i, (x, z, ry, rx, w, h, c) in enumerate(((.12, .1, .4, -1.1, .075, .1, T), (.17, -.06, 1.7, -1.2, .06, .09, TON3), (.02, -.15, 3.0, -1.0, .08, .09, TON2), (-.18, -.09, 4.2, -1.25, .06, .08, T), (.06, .21, -.3, -1.35, .05, .07, TON3), (-.19, .13, 5.4, -1.2, .05, .075, GRT), (.03, .0, 2.2, -.7, .06, .1, TON))): scherbe((x, .04, z), ry, rx, w, h, c)
    [k.box(c, (x, .012, z), (.035, .02, .028), (0, a, 0), b=0) for x, z, a, c in ((.24, .06, .3, TON3), (-.1, .24, 1.1, TON), (-.25, .02, .7, TON2), (.12, -.2, 2., GRT), (.21, .17, 1.5, KNO))]
ALL['p_scherben'] = p_scherben
