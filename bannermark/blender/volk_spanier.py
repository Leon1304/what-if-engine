# Trachten für Volk 30 Spanier (Kastilien, Aragón, Andalusien, 15.–17. Jahrhundert) aus dem Baukasten tracht.py, dazu die eigene Einheit Rodelero (u_f30) und die Truppen der späten Zeit (guard, rep, cuir).
# Morione mit hohem Kamm, Sturmhauben, breite Hüte mit Feder, weiße Halskrausen, geschlitzte Wämser mit Bauchspitze, kurze Pluderhosen mit Strümpfen, Schärpen, Adargas aus Leder, Rodelas aus Stahl, Mönche mit Strick.
from volk_imm import *
from neuvolk import spaete, sparsam
import tracht as TR
from volk_schweiz import wams, harnisch, puff, beide, dolch, zwei, federn, pike, zweihand, armbrust27, ausschnitt, koecher27, pfeile28, bombe27
import spanier as P
H30, HA30 = 0xe2b18a, 0x2b1f1a
WEIS, KREM, SCHW, BUR, GEL, OCK, KOB, OLI, EIS, EIS2, EIS3, LED, HOL, GRA, BRA = 0xfaf5e8, 0xe8d9b8, 0x2a2628, 0xb02632, 0xe9b93c, 0xd49a3e, 0x35588f, 0x6f7a45, 0xbfc7ce, 0x848d96, 0x4a5058, 0x7a4e2c, 0x8a5e38, 0x8e8678, 0x6b4a33
KL = 0xe4e9ee
# ---------- Kopf ----------
def kopf30(k, c=HA30, bart_=None): head(k, H30, c, hairs=False); k.ball(c, (0, .5, -.03), (.086, .062, .064), 0, 0, (0, 0, 0)); bart_ and (k.cone(c, (0, .47, .062), .024, -bart_, 4, (.2, 0, 0)), k.box(c, (0, .492, .082), (.06, .012, .012), b=0))
def krause(k, r=.105, y=.418, c=WEIS):
    """Halskrause: gefälteltes weißes Rad"""
    n = 10; V = [(0, y + .004, 0)] + [(math.sin(i / n * TAU) * r, y + (.012 if i % 2 else -.012), math.cos(i / n * TAU) * r * .92) for i in range(n)]; two(k, V, [(0, i + 1, (i + 1) % n + 1) for i in range(n)], c)
def morion(k, c=EIS, kamm_=None, F=None, rand=GEL, b=.05):
    """Morion: hoher Kamm, vorn und hinten spitz hochgezogene Krempe wie ein Boot"""
    kopf30(k, HA30, b); kamm_ = kamm_ or tint(c, .92); n = 10; A = [i / n * TAU for i in range(n)]; f = lambda a: .553 + .085 * abs(math.cos(a)) ** 4; q = lambda a: .118 + .068 * abs(math.cos(a)) ** 3; W = [(math.sin(a) * .098, .56, math.cos(a) * .1) for a in A] + [(math.sin(a) * q(a) * .92, f(a), math.cos(a) * q(a)) for a in A]; two(k, W, [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], c)
    glocke(k, [(.101, .553), (.1, .6), (.074, .665), (0, .692)], [rand, c, c], 8, cap=False); K = [(.104, .6), (.095, .675), (.04, .74), (-.04, .74), (-.1, .675), (-.112, .6)]; two(k, [(e * .008, y, z) for z, y in K for e in (0,)], [(0, 1, 2, 3, 4, 5)], kamm_, mt(kamm_)); F and federn(k, F, .6, .075, .16)
def sturmhaube(k, c=EIS, kamm_=T, F=None):
    """Sturmhaube: Kamm, Augenschirm, Backenstücke"""
    kopf30(k, HA30, .045); glocke(k, [(.1, .545), (.1, .6), (.072, .655), (0, .675)], c, 8, cap=False); two(k, [(-.075, .572, .066), (.075, .572, .066), (.05, .566, .14), (0, .568, .155), (-.05, .566, .14)], [(0, 1, 2, 3, 4)], tint(c, 1.06)); [k.box(c, (e * .08, .5, .02), (.018, .085, .065), (0, 0, e * .12), b=0) for e in (1, -1)]; two(k, [(-.08, .55, -.05), (.08, .55, -.05), (.1, .49, -.115), (-.1, .49, -.115)], [(0, 1, 2, 3)], c); two(k, [(0, .6, .1), (0, .69, .06), (0, .73, -.03), (0, .68, -.1), (0, .6, -.11)], [(0, 1, 2, 3, 4)], kamm_, mt(kamm_)); F and federn(k, F, .64, .03, .15)
def capacete(k, c=EIS2, band=T): kopf30(k, HA30, .04); krempe(k, .562, .138, c, band, .1, .096, None, 9, -.014); k.box(LED, (0, .455, .062), (.1, .014, .03), b=0)
def hut30(k, c=SCHW, band=T, F=(WEIS,), r=.165, b=.05): kopf30(k, HA30, b); krempe(k, .562, r, c, band, .085, .09, None, 10, .012); F and federn(k, F, .59, .085, .17)
def birrete(k, c=T, F=None): kopf30(k, HA30, .045); lat(k, [(.092, .55), (.112, .585), (.1, .61), (0, .628)], [tint(c, .8) if c != T else T, c, c], 9, m=mt(c)); F and federn(k, F, .59, .07, .13)
def montera(k, c=BRA): kopf30(k); lat(k, [(.1, .55), (.103, .578), (.07, .63), (.02, .66)], [tint(c, .75), c, c], 8, cap=c)
def kopftuch(k, c=T): kopf30(k, HA30, .03); glocke(k, [(.101, .549), (.097, .588), (.063, .626), (0, .636)], c, 8, cap=False, m=mt(c)); two(k, [(-.02, .57, -.09), (.02, .57, -.09), (.045, .46, -.13), (0, .48, -.125), (-.03, .44, -.13)], [(0, 1, 2, 3, 4)], c, mt(c))
def barretina(k, c=BUR):
    """Rote Zipfelmütze der Katalanen"""
    kopf30(k, HA30, .03); glocke(k, [(.098, .55), (.097, .578)], SCHW, 8, cap=False); glocke(k, [(.096, .575), (.088, .63), (.05, .665), (0, .67)], c, 8, cap=False, m=mt(c)); k.rod(c, (.03, .65, 0), (.105, .56, -.03), .038, 5, .6, m=mt(c))
def strohhut(k, band=T): kopf30(k); krempe(k, .562, .175, STRAW, band, .075, .09, None, 10, -.008)
def tonsur(k, kap=BRA):
    """Mönch: Haarkranz mit Tonsur, zurückgeschlagene Kapuze"""
    head(k, H30, HA30, hairs=False); lat(k, [(.093, .552), (.095, .575), (.07, .602)], HA30, 9, (0, 0, -.008), cap=H30); k.ball(HA30, (0, .515, -.034), (.084, .06, .058), 0, 0, (0, 0, 0)); k.cone(HA30, (0, .47, .055), .035, -.06, 5, (.2, 0, 0)); lat(k, [(.135, .385), (.12, .43), (.085, .455)], [kap, tint(kap, .85)], 8, (0, 0, -.022), cap=False)
# ---------- Rumpf ----------
def hemd(k, c=WEIS, schaerpe=T, w=1.): torso(k, c, mt(c), c, mt(c), schaerpe, w, True); ausschnitt(k)
def jubon(k, c=T, c2=WEIS, w=1.02, gurt=LED, kr=True, reihen=2, schoss=None):
    """Wams mit Bauchspitze, Schlitzen, kurzem Schoß und Halskrause"""
    wams(k, c, c2, schoss or c, w, gurt, None, 4, reihen); k.add([(-.034 * w, .24, .083 * w), (.034 * w, .24, .083 * w), (0, .195, .125 * w), (-.03 * w, .33, .083 * w), (.03 * w, .33, .083 * w)], [(3, 0, 2), (3, 2, 4), (4, 2, 1)], c, mt(c), jit=.01); k.box(GEL, (0, .27, .092 * w), (.008, .1, .006), b=0); kr and krause(k)
def schaerpe(k, c=T, w=1.): strap(k, 1, c, .038, .4, .235, .006, mt(c)); k.box(c, (-.1 * w, .185, .05), (.05, .1, .02), (0, 0, .15), b=0, m=mt(c))
def schaerpe30(k, c=T): lat(k, [(.105, .205), (.108, .235), (.102, .262)], c, 8, s=(1, 1, .82), cap=False, m=mt(c)); two(k, [(.07, .235, .07), (.105, .225, .05), (.115, .11, .075), (.075, .1, .1)], [(0, 1, 2, 3)], c, mt(c))
def coselete(k, c=EIS, w=1.06, zier=GEL, krg=True, schoss=True):
    """Halbharnisch: Brust mit Grat und Goldrändern, Bauchreifen, Schulterplatten"""
    harnisch(k, c, w, schoss, True, None); zier and (lat(k, [(.119 * w, .275), (.119 * w, .29)], zier, 8, ph=PI / 8, s=(1, 1, .88), cap=False), [k.add([(e * .056, .405, .084 * w), (e * .043, .405, .087 * w), (-e * .005, .29, .121 * w), (e * .006, .286, .121 * w)], [(0, 1, 2, 3) if e > 0 else (3, 2, 1, 0)], zier, jit=0) for e in (1, -1)]); krg and krause(k, .1)
def degen_seite(k, s=-1): k.rod(SCHW, (s * .14, .06, -.13), (s * .118, .235, .04), .011, 4); k.ball(GEL, (s * .117, .245, .05), (.022, .022, .022), 0); k.rod(BRA, (s * .117, .25, .055), (s * .115, .295, .08), .009, 4)
def apostel(k, n=6):
    """Bandelier mit hölzernen Pulverbüchsen, den Zwölf Aposteln"""
    strap(k, 1, LED, .022, .4, .235, .006)
    for i in range(n): u = (i + .5) / n; x = .075 - .155 * u; k.rod(HOL if i % 2 else 0xa5713f, (x, .372 - .14 * u, .098 + .012 * math.sin(u * PI)), (x - .004, .322 - .14 * u, .104 + .012 * math.sin(u * PI)), .0125, 5)
def habit(k, c=BRA):
    """Kutte mit weißem Strick"""
    torso(k, c, mt(c), c, mt(c), WEIS, 1.05, True); k.rod(WEIS, (.045, .23, .095), (.05, .07, .125), .008, 4); [k.ball(WEIS, (.047, y, .115 + .006 * i), .012, 0) for i, y in enumerate((.17, .12, .07))]; k.box(T, (-.02, .1, .117), (.055, .24, .012), (-.13, 0, 0), b=0, m='t')
def pluder(k, c=T, c2=WEIS, strumpf=WEIS, schuh=SCHW, w=1., knie=None):
    """Kurze geschlitzte Pluderhose, enger Strumpf, Schuh mit Band; beide Beine gleich gebaut"""
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * .052, HIP, 0)):
            lat(k, [(.034, -.085), (.058 * w, -.06), (.06 * w, -.02), (.045 * w, .02)], c, 6, cap=False, m=mt(c), jit=0); k.rod(strumpf, (0, -.17, 0), (0, -.07, 0), .031, 5, 1.12, m=mt(strumpf), jit=0); k.box(schuh, (0, -.19, .016), (.064, .04, .112), b=0, jit=0); c2 and [k.add([(x - .007, -.062, .056 * w), (x + .007, -.062, .056 * w), (x + .007, -.012, .054 * w), (x - .007, -.012, .054 * w)], [(0, 1, 2, 3)], c2, mt(c2), jit=0) for x in (-.018, .018)]; knie and k.cyl(knie, (0, -.095, 0), .039, .016, 5, 1, m=mt(knie), jit=0)
# ---------- Schilde und Waffen ----------
def ast(k, s, z=.03, c=BUR):
    """Geästetes Schrägkreuz um den Ursprung, Halbmaß s"""
    for e in (1, -1):
        with k.at((0, 0, z), 0, 1, 0, e * PI / 4): k.add([(-s * .13, -s, 0), (s * .13, -s, 0), (s * .13, s, 0), (-s * .13, s, 0)], [(0, 1, 2, 3)], c, mt(c), jit=0); [k.add([(q * s * .1, y - s * .13, .001), (q * s * .1, y + s * .13, .001), (q * s * .32, y + s * .26 * (1 if y > 0 else -1), .001)], [(0, 1, 2), (2, 1, 0)], c, mt(c), jit=0) for y in (-.5 * s, .5 * s) for q in (1, -1)]
def rodela(k, p, ry, r=.155, C=T, rand=GEL):
    """Großer Rundschild aus Stahl: Spielerfarbe, heller Ring, Schrägkreuz, Goldrand"""
    rund(k, p, ry, r, (C,), rand, None, 12, .01, 1.1)
    with k.at(p, ry): n = 12; g = lambda i, q: (math.sin(i / n * TAU) * r * q, math.cos(i / n * TAU) * r * q, .014); k.add([g(i, .66) for i in range(n)], [tuple(range(n))[::-1]], WEIS, jit=0); ast(k, r * .58, .018); k.cone(GEL, (0, 0, .016), r * .17, .03, 6, (PI / 2, 0, 0))
def adarga(k, p, ry, C=T, s=1., kr=True):
    """Adarga: herzförmiger Lederschild aus zwei Lappen mit Quasten"""
    O = [(x * s, y * s) for x, y in ((0, .1), (-.05, .148), (-.105, .13), (-.125, .06), (-.115, -.03), (-.07, -.12), (0, -.085), (.07, -.12), (.115, -.03), (.125, .06), (.105, .13), (.05, .148))]; form(k, p, ry, O, C, KREM, 1.09, .026, LED)
    with k.at(p, ry): kr and ast(k, .062 * s, .03, WEIS if C in (T, LED) else BUR); [k.cone(BUR if C == T else T, (e * .035 * s, -.03 * s, .024), .013, -.05, 4, m=mt(BUR if C == T else T)) for e in (1, -1)]
def broquel(k, p, ry, r=.09): rund(k, p, ry, r, (EIS,), T, GEL, 8, .03, 1.18)
def ropera(k, H, L=.36):
    """Schlanker Degen mit Korbgefäß"""
    swordw(k, H, L, .026, KL, GEL, .5); k.tube(GEL, [(H[0], H[1] - .045, H[2] + .0), (H[0] - .0, H[1] - .01, H[2] + .055), (H[0], H[1] + .025, H[2] + .045)], .008, 4)
def montante(k, H): zweihand(k, H, .62); k.cyl(T, (H[0], H[1] - .02, H[2]), .019, .05, 5, m='t')
def partisane(k, H, L=1.05, s=1.):
    b, a = schaft(k, H, L, -.26, HOL, .014, .1); klinge_(k, b, a, [(-.014, -.1), (.014, -.1), (.02, -.05), (.06 * s, -.03), (.03 * s, .0), (.028 * s, .05), (0, .2 * s), (-.028 * s, .05), (-.03 * s, .0), (-.06 * s, -.03), (-.02, -.05)], KL, .014); k.cone(T, (b[0], b[1] - .1, b[2] - .01), .035, -.09, 6, m='t')
def wurfspeer(k, H, L=.86): spearw(k, H, L, -.3, KL, .0105, HOL, .85); k.cyl(T, (H[0], H[1] + .3, H[2] + .03), .017, .05, 5, m='t')
def fahne30(k, H):
    """Fahne des Fähnrichs: Spielerfarbe, helles Feld, rotes Astkreuz"""
    x, y, z = mast_(k, H, 1.22, c=HOL, knauf=KL); h, w = .46, .5; f = lambda u: -.035 * math.sin(u * 5); U = (0, .17, .34, .5); y -= .05; two(k, [(x + u, y - q * h, z + f(u)) for u in U for q in (0, 1)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(3)], T, 't')
    with k.at((x, y - h, z)):
        W = (.07, .17, .34, .43)
        for s in (1, -1): [k.add([(a, h * .15, f(a) + s * .007), (b, h * .15, f(b) + s * .007), (b, h * .85, f(b) + s * .007), (a, h * .85, f(a) + s * .007)], [(0, 1, 2, 3) if s > 0 else (3, 2, 1, 0)], WEIS, jit=0) for a, b in zip(W, W[1:])]; P.bk(k, .36, h * .7, .014, BUR, s, f, o=(.07, h * .15))
def trompete(k, H): k.tube(GEL, [(H[0], H[1] - .01, H[2] - .03), (H[0] + .005, H[1] + .05, H[2] + .1), (H[0] + .01, H[1] + .12, H[2] + .25)], [.01, .011, .016], 5); k.cone(GEL, (H[0] + .011, H[1] + .16, H[2] + .31), .045, -.07, 7, (.95, 0, 0)); two(k, [(H[0] + .005, H[1] + .03, H[2] + .06), (H[0] + .009, H[1] + .1, H[2] + .2), (H[0] + .01, H[1] - .03, H[2] + .22), (H[0] + .005, H[1] - .09, H[2] + .09)], [(0, 1, 2, 3)], T, 't')
def stab30(k, H): x, y, z = stab_(k, H, .64, c=HOL); k.box(GEL, (x, y, z), (.022, .13, .022), b=0); k.box(GEL, (x, y + .07, z), (.1, .022, .022), b=0); licht(k, (x, y + .17, z)); k.cyl(T, (x, y - .06, z), .021, .045, 5, m='t')
def buch30(k, H): k.box(BUR, (H[0], H[1] - .01, H[2] + .035), (.085, .11, .035), (-.3, 0, 0), b=0); k.box(WEIS, (H[0] + .004, H[1] - .01, H[2] + .036), (.08, .1, .025), (-.3, 0, 0), b=0); k.box(GEL, (H[0], H[1] + .02, H[2] + .055), (.025, .04, .008), (-.3, 0, 0), b=0)
def korb30(k): lat(k, [(.075, .16), (.1, .25), (.098, .27)], 0xb98a4a, 8, (0, 0, -.15), cap=0x5a3a22); [k.ball(0xf58a1f, (x, .285 + .02 * (i % 2), -.15 + z), .036, 0) for i, (x, z) in enumerate(((-.05, .02), (.045, .03), (0, -.045), (.0, .03)))]
def krug30(k): lat(k, [(.05, .15), (.085, .25), (.07, .34), (.03, .39), (.04, .42)], [0xc87a4a, T, 0xc87a4a, 0xc87a4a], 8, (0, 0, -.15), cap=0x3a2418)
# ---------- Pferde: Andalusier mit voller Mähne ----------
def ross30(k, c=0xe8e2d8, mane=0xf6f1e8, lang=False, saum=GEL, **kw): pferd(k, c, mane, maehne='voll', dick=1.06, **kw); decke(k, LANG if lang else SATTEL, .24 if lang else .34, T, saum, None); zaum(k, LED, GEL); gurt(k, BUR if lang else LED, T if not lang else GEL); return SY
V30 = Volk(30, H30,
    bein={'*': lambda k: pluder(k), 'worker': lambda k: hose(k, KREM, LED, 1., H30), 'worker_1': lambda k: hose(k, KOB, LED, 1., WEIS), 'spear': lambda k: pluder(k, KREM, None, T, LED), 'spear_1': lambda k: pluder(k, T, WEIS, BUR, SCHW, 1.05), 'sword': lambda k: pluder(k, BUR, OCK, T, SCHW), 'sword_1': lambda k: pluder(k, T, GEL, BUR, SCHW, 1.08, GEL), 'archer': lambda k: hose(k, OLI, LED, 1., KREM), 'archer_1': lambda k: pluder(k, OLI, None, T, LED), 'xbow': lambda k: pluder(k, OCK, None, T, LED), 'healer': lambda k: barfuss(k, H30, LED), 'banner': lambda k: pluder(k, WEIS, None, T, SCHW, 1.08), 'gunner': lambda k: pluder(k, SCHW, BUR, T, SCHW, 1.04), 'musk': lambda k: pluder(k, T, None, WEIS, SCHW, 1.08, BUR), 'skirm': lambda k: hose(k, KREM, LED, 1.02, T), 'gren': lambda k: pluder(k, SCHW, T, KREM, LED, 1.05), 'keg': lambda k: hose(k, WEIS, LED, 1.04, H30)},
    arm={'*': a_(T, zier=puff(T)), 'worker': a_(WEIS), 'worker_1': a_(WEIS, zier=oberarm(T)), 'scout': a_(T, zier=stulpe(OCK)), 'spear': a_(KREM, zier=stulpe(T)), 'spear_1': a_(BUR, zier=beide(puff(T, WEIS), stulpe(EIS))), 'sword': a_(BUR, zier=puff(BUR, OCK)), 'sword_1': a_(T, None, 1.06, beide(puff(T, GEL, 1.12), stulpe(EIS, 1.08))), 'archer': a_(KREM, zier=stulpe(LED)), 'archer_1': a_(T, zier=stulpe(LED)), 'xbow': a_(OCK), 'healer': a_(BRA), 'banner': a_(T, None, 1.04, stulpe(WEIS)), 'knight': a_(EIS, zier=stulpe(GEL, 1.05)), 'rider': a_(WEIS, zier=stulpe(LED)), 'rider_1': a_(T, zier=stulpe(EIS)),
         'gunner': a_(BUR, zier=puff(BUR, WEIS)), 'musk': a_(T, None, 1.03, puff(T, WEIS, 1.1)), 'skirm': a_(WEIS, zier=oberarm(BUR)), 'gren': a_(SCHW, None, 1.05, stulpe(LED, 1.08)), 'keg': a_(H30, None, 1.06), 'drag': a_(T, zier=stulpe(LED))},
    rumpf={'*': lambda k: jubon(k), 'worker': lambda k: (wams(k, WEIS, None, KREM, 1.02, T), ausschnitt(k), schaerpe30(k), schuerze(k, T, .1, .12, .11, .108)), 'worker_1': lambda k: (wams(k, T, None, T, 1.03, BUR), ausschnitt(k)), 'scout': lambda k: (jubon(k, T, None, .98, LED), strap(k, 1, OCK, .024)),
           'spear': lambda k: (wams(k, T, None, KREM, 1.), dolch(k)), 'spear_1': lambda k: (jubon(k, BUR, None, 1.03, LED, False, 2, T), coselete(k, EIS, 1.04), degen_seite(k)), 'sword': lambda k: (jubon(k, T, OCK, 1.02, SCHW), dolch(k, 1)), 'sword_1': lambda k: (jubon(k, T, GEL, 1.05, LED, False), coselete(k, EIS3, 1.07, GEL), schaerpe(k, T, 1.05)),
           'archer': lambda k: (wams(k, OLI, None, OLI, .99), kragen(k, T, .135, .36, .445, 8), strap(k, -1, LED, .022)), 'archer_1': lambda k: (jubon(k, T, None, 1.0, LED), strap(k, -1, SCHW, .024)), 'xbow': lambda k: (wams(k, T, None, OCK, 1.02), harnisch(k, EIS2, 1.02, False, False, None), koecher27(k, 2)), 'healer': habit, 'banner': lambda k: (jubon(k, T, None, 1.05, GEL, True, 2, WEIS), strap(k, 1, BUR, .036)),
           'knight': lambda k: (wams(k, T, None, T, 1.05), coselete(k, EIS, 1.1, GEL, False)), 'rider': lambda k: (wams(k, T, None, T, 1.01, BUR), ausschnitt(k)), 'rider_1': lambda k: (wams(k, T, None, BUR, 1.03), coselete(k, EIS2, 1.05, GEL, True, False)),
           'gunner': lambda k: (jubon(k, BUR, WEIS, 1.03, SCHW, True, 1, T), tasche(k, SCHW, -1), strap(k, 1, T, .03)), 'musk': lambda k: (jubon(k, T, WEIS, 1.05, LED), apostel(k), tasche(k, LED, -1)), 'skirm': lambda k: (wams(k, T, None, OCK, 1.03, BUR), ausschnitt(k), strap(k, 1, LED, .024)), 'gren': lambda k: (wams(k, SCHW, T, SCHW, 1.05), schuerze(k, LED, .13, .16, .1, .12), tasche(k, LED, -1), krause(k, .09)), 'drag': lambda k: (jubon(k, T, OCK, 1.02, LED), strap(k, 1, LED, .03)), 'keg': lambda k: (wams(k, WEIS, None, T, 1.05, T), ausschnitt(k), schuerze(k, LED, .13, .16, .1, .13))},
    kopf={'*': lambda k: morion(k), 'worker': strohhut, 'worker_1': lambda k: montera(k, KOB), 'scout': lambda k: hut30(k, BRA, T, (WEIS,), .14, 0), 'spear': lambda k: capacete(k), 'spear_1': lambda k: morion(k, EIS), 'sword': lambda k: birrete(k, T, (WEIS,)), 'sword_1': lambda k: sturmhaube(k, EIS, T, (T, GEL)), 'archer': lambda k: montera(k, OLI), 'archer_1': lambda k: hut30(k, OLI, T, (WEIS,), .14), 'xbow': lambda k: capacete(k, EIS, T), 'healer': tonsur, 'banner': lambda k: hut30(k, SCHW, GEL, (T, WEIS), .15, 0),
          'knight': lambda k: sturmhaube(k, EIS, GEL, (T, WEIS, T)), 'rider': lambda k: kopftuch(k, T), 'rider_1': lambda k: morion(k, EIS2, T), 'gunner': lambda k: morion(k, EIS2, None, None, BUR), 'musk': lambda k: hut30(k, LED, T, (WEIS, BUR), .17, .06), 'skirm': barretina, 'gren': lambda k: sturmhaube(k, EIS2, T), 'drag': lambda k: sturmhaube(k, EIS2, T, (WEIS,)), 'keg': lambda k: kopftuch(k, T)},
    ruecken={'*': lambda k: None, 'worker': korb30, 'worker_1': krug30, 'scout': lambda k: cape(k, BUR, 'v', .2, .115, flare=1.5), 'archer': lambda k: pfeile28(k, 3), 'archer_1': lambda k: pfeile28(k, 4), 'knight': lambda k: cape(k, BUR, 'v', .26, .13, flare=1.5), 'musk': lambda k: cape(k, BRA, 'v', .2, .115, flare=1.35), 'skirm': lambda k: ruecklast(k, OCK, (.15, .08, .06), .29)},
    schild={'*': lambda k, p, ry: adarga(k, p, ry, T, .9), 'spear': lambda k, p, ry: adarga(k, p, -.35, T, 1.05), 'sword': lambda k, p, ry: broquel(k, p, -.3, .1), 'rider': lambda k, p, ry: adarga(k, p, ry, LED, .92), 'rider_1': lambda k, p, ry: adarga(k, p, ry, T, .95), 'knight': lambda k, p, ry: rodela(k, p, ry, .12)},
    speer={'*': lambda k, H: spearw(k, H, 1.0, -.24, KL, .012, HOL, 1.05), 'spear_1': lambda k, H: pike(k, H, 1.35), 'rider': lambda k, H: wurfspeer(k, H, .95), 'rider_1': lambda k, H: spearw(k, H, 1.25, -.28, KL, .013, HOL, 1.1, True)}, klinge={'*': ropera, 'sword_1': montante}, lanze=lambda k, H: spearw(k, H, 1.35, -.3, KL, .015, BUR, 1.2, True),
    bogen=dict(L=.31, wood=0x8a5a30, tip=T, rec=False), armbrust=armbrust27, signal=trompete, stab=stab30, linke={'healer': buch30, '*': lambda k, H: None}, fahne=fahne30, bombe=bombe27,
    gewehr={'gunner': dict(L=.56, r=.021, lunte=True, stock=HOL, metal=EIS3), 'musk': dict(L=.78, r=.0155, lunte=True, stock=LED), 'skirm': dict(L=.74, r=.013, stock=HOL), 'drag': dict(L=.44, r=.019, stock=HOL, metal=EIS2)},
    fass=lambda k: (lat(k, [(.06, 0), (.12, .03), (.128, .12), (.12, .2), (.07, .24)], [HOL, T, HOL, HOL], 9, cap=0x2a1c18), funke(k, LUNTE)),
    ross={'*': ross30, 'scout': lambda k: ross30(k, 0x9a6238, 0x2a1d16, sock=0xf0e8da), 'rider': lambda k: ross30(k, 0xb7aea2, 0x4a443e), 'rider_1': lambda k: ross30(k, 0x5a3a28, 0x1c1512, blesse=0xf0e8da), 'knight': lambda k: ross30(k, 0xefeae0, 0xfaf6ee, True), 'drag': lambda k: ross30(k, 0x3a302c, 0x171210)},
    sitz={'*': (WEIS, LED), 'scout': (KREM, LED), 'knight': (EIS, EIS2), 'rider_1': (BUR, LED), 'rider': (KREM, LED), 'drag': (BUR, SCHW)})
G30 = globals()
# ====================================================================== eigene Einheit: Rodelero
from eigen import Neu, NIX
def u_f30(k): sparsam(figur(Neu(V30, {'*': 'sword_1'}, schild=lambda k, p, ry: rodela(k, (p[0] - .015, p[1] + .015, p[2] + .015), -.3, .185), klinge=lambda k, H: ropera(k, H, .42), rumpf=lambda k: (jubon(k, T, GEL, 1.05, LED, False, 2, BUR), coselete(k, EIS, 1.07, GEL), schaerpe(k, BUR, 1.05)), kopf=lambda k: morion(k, EIS, None, (T, WEIS, T), GEL), arm=a_(BUR, None, 1.05, beide(puff(T, GEL, 1.14), stulpe(EIS, 1.08))), bein=lambda k: pluder(k, T, GEL, BUR, SCHW, 1.1, GEL)), 'sword'), G30)(k)
def g30(k): morion(k, GEL, T, (T, WEIS), T, 0)
def eine(r):
    if r in ('spear_1', 'sword_1'): return sparsam(zwei(V30, r, 'speer' if r == 'spear_1' else 'klinge', .0 if r == 'spear_1' else .03), G30)
    return sparsam(figur(V30, r), G30)
ALL = {n: U(eine(r)) for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f30{'_1' if r.endswith('_1') else ''}"]} | {'u_f30': U(u_f30)} | spaete(V30, g30, EIS, GEL, G30)
