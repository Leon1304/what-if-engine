# Trachten des Volkes 51 Himmelsflotte (siehe tracht.py): Abenteurer der frühen Luftfahrt. Hellbraune Fliegerhauben mit abstehenden Ohrenklappen und Lammfell, himmelblaue Brillen, lange wehende Seidenschals, Fliegerjacken mit Fellkragen,
# Reithosen in hohen Stiefeln, gepackte Fallschirme auf dem Rücken, Schirmmützen der Offiziere. Schilde mit Luftschraube oder wie ein Fallschirm geschnitten, Bootshaken mit Ankerspitze, Feldzeichen ist ein Windsack.
# Helle Farben und Messing: nichts Dunkles, keine Schuppen und Hörner (das sind die Drachenreiter). Dazu die eigene Einheit u_f51, das Luftschiff.
from tracht import *
from neuvolk import spaete, sparsam
from schlank import kiste, perle, schlauch, stange, rohr
import spaet as SP
H51, HAAR, HBL, HRO, HGR = 0xe9b991, 0x6a4326, 0xc9954a, 0xa4552c, 0xb9b2a6
LED, LED2, LED3 = 0xa8703f, 0x6e4426, 0xd0a068                                                       # Leder hell, dunkel, Rohleder
LAMM, SEI, LEI, HIM, HIM2 = 0xf4ead4, 0xfaf6ea, 0xe8dcc0, 0x9cc7e0, 0x5f9bc4                        # Lammfell, Seide, Leinen, Himmelblau, Volksfarbe
MES, STA, STA2, GLAS, KUP, KUP2 = 0xd8aa48, 0xc3ccd3, 0x79848e, 0x9fe2f4, 0x7596a8, 0x55788c         # Messing, Stahl, Glas, blaugraues Kupfer
HO, HO2, SEIL, ROT, SAND, BOM = 0xa87a4a, 0x6f4a2c, 0xdcc491, 0xc85640, 0xd6bd8a, 0x4b515c
# ---------- Zeichen ----------
def blatt(r, b=.32, n=3):
    """Luftschraubenblätter als Umrisse um den Ursprung"""
    return [[(math.sin(a + d) * q, math.cos(a + d) * q) for d, q in ((0, r * .1), (-b * .55, r * .5), (-b * .5, r * .92), (0, r), (b * .3, r * .9), (b * .2, r * .45))] for i in range(n) for a in [i / n * TAU]]
def zeichen51(k, r=.1, z=0., c=SEI, n=3, nabe=MES):
    """Zeichen des Volkes: helle Luftschraube mit Messingnabe, Blick +z"""
    [k.add([(x, y, z) for x, y in P], [tuple(range(6))[::-1]], c, mt(c), jit=0) for P in blatt(r, .55, n)]; k.add([(math.sin(i / 6 * TAU) * r * .2, math.cos(i / 6 * TAU) * r * .2, z + .004) for i in range(6)], [tuple(range(6))[::-1]], nabe, jit=0)
def fluegel51(k, w=.1, z=0., c=MES):
    """Kleines Abzeichen: zwei Schwingen"""
    for q in (1, -1): k.add([(q * x * w, y * w, z) for x, y in ((0, -.18), (.55, -.02), (1, .32), (.45, .34), (0, .16))], [(0, 1, 2, 3, 4)[::q]], c, mt(c), jit=0)
# ---------- Kopf ----------
def brille(k, y=.592, z=.094, glas=GLAS, rand=MES, r=.034, band=LED2, rb=.105):
    """Fliegerbrille mit himmelblauen Gläsern; y .533 = vor den Augen, .592 = auf der Stirn"""
    for s in (1, -1): rohr(k, rand, (s * .04, y, z - .012), r, .026, 6, .92, (PI / 2, 0, s * .0)); k.add([(s * .04 + math.sin(i / 6 * TAU) * r * .8, y + math.cos(i / 6 * TAU) * r * .8, z + .0135) for i in range(6)], [tuple(range(6))[::-1]], glas, jit=0)
    band and lat(k, [(rb, y - .012), (rb, y + .012)], band, 8, (0, 0, -.006), PI / 8, cap=False)
def kopf51(k, haar=HAAR, bart_=None, hairs=False, schnurr=None):
    head(k, H51, haar, None, hairs=hairs); not hairs and haar and k.ball(haar, (0, .5, -.034), (.082, .058, .06), 0, 0, (0, 0, 0)); bart_ and k.cone(bart_, (0, .474, .05), .04, -.05, 4, (.3, 0, 0))
    schnurr and [k.add([(0, .508, .09), (s * .02, .515, .092), (s * .062, .512, .078), (s * .025, .496, .089)], [(0, 3, 2, 1)[::s]], schnurr, jit=0) for s in (1, -1)]
def haube51(k, c=LED, br='stirn', haar=HAAR, lamm=LAMM, bart_=None, schnurr=None, glas=GLAS, klapp=1.):
    """Fliegerhaube: Lederkappe mit Naht, Fellrand und seitlich abstehenden Ohrenklappen"""
    kopf51(k, haar, bart_, schnurr=schnurr); glocke(k, [(.1, .555), (.105, .595), (.078, .647), (0, .668)], c, 8, cap=False, m=mt(c)); lat(k, [(.108, .545), (.11, .57)], lamm, 8, (0, 0, -.005), PI / 8, cap=False, m=mt(lamm))
    for s in (1, -1):
        P = [(s * .099, .558, .045), (s * .099, .558, -.05), (s * (.105 + .05 * klapp), .45, -.035), (s * (.105 + .045 * klapp), .438, .02)]; k.add(P, [(0, 1, 2, 3)[::-s]], c, mt(c), jit=.02); k.add(P, [(0, 1, 2, 3)[::s]], lamm, mt(lamm), jit=.02)
    if br: brille(k, *((.533, .092) if br == 'auge' else (.6, .096)), glas=glas)
def muetze51(k, c=SEI, band=T, haar=HAAR, bart_=None, schnurr=None, br=False, w=1., schild=0x3b3f48, zier=True):
    """Schirmmütze der Offiziere: breiter heller Teller, Band, Schirm"""
    kopf51(k, haar, bart_, schnurr=schnurr); lat(k, [(.1, .56), (.102, .603)], band, 8, (0, 0, -.004), PI / 8, cap=False, m=mt(band)); lat(k, [(.102, .6), (.137 * w, .646), (.115 * w, .672), (0, .68)], c, 8, (0, 0, -.006), PI / 8, cap=False, m=mt(c), rx=-.1)
    two(k, [(-.085, .563, .06), (.085, .563, .06), (.055, .548, .135), (-.055, .548, .135)], [(0, 1, 2, 3)], schild)
    if zier: k.st.append(k.st[-1] @ Matrix.Translation((0, .612, .105))); fluegel51(k, .055, .012); k.st.pop()
    br and brille(k, .583, .1, rb=.107)
def strickmuetze(k, c=T, haar=HBL, bart_=None, br=False, bommel=SEI):
    """Gestrickte Mütze der Decksleute mit Umschlag"""
    kopf51(k, haar, bart_); lat(k, [(.106, .55), (.108, .6)], SEI if c == T else T, 8, (0, 0, -.004), PI / 8, cap=False, m=mt(SEI if c == T else T)); glocke(k, [(.102, .595), (.085, .65), (.03, .69)], c, 8, m=mt(c)); bommel and perle(k, bommel, (0, .705, -.004), .033); br and brille(k, .625, .1, band=None)
def ballonmuetze(k, c=T, haar=HRO, bart_=None):
    """Weiche Schiebermütze der Arbeiter"""
    kopf51(k, haar, bart_, hairs=False); lat(k, [(.1, .558), (.13, .602), (.1, .642), (0, .655)], c, 8, (0, 0, -.012), PI / 8, cap=False, m=mt(c)); two(k, [(-.07, .565, .07), (.07, .565, .07), (.045, .556, .138), (-.045, .556, .138)], [(0, 1, 2, 3)], LED2); perle(k, MES, (0, .658, -.012), .016)
def helm51(k, c=STA, rand=MES, finne=T, br=True, haar=HAAR, schnurr=None):
    """Rundhelm mit Nieten und zwei kleinen Messingschwingen, stehender Finne wie ein Leitwerk"""
    kopf51(k, haar, schnurr=schnurr); glocke(k, [(.108, .535), (.108, .6), (.08, .66), (0, .685)], c, 8, cap=False); lat(k, [(.126, .53), (.11, .552)], rand, 8, (0, 0, -.004), PI / 8, cap=False)
    finne and two(k, [(0, .66, .05), (0, .685, .0), (0, .79, -.12), (0, .74, -.15), (0, .6, -.115)], [(0, 1, 2, 3, 4)], finne, mt(finne)); [two(k, [(s * .108, .575, .03), (s * .108, .61, -.03), (s * .175, .7, -.1), (s * .16, .625, -.11)], [(0, 1, 2, 3)], rand) for s in (1, -1)]; br and brille(k, .6, .104, band=None)
def feder51(k, c=T, s=1, y=.6): two(k, [(s * .1, y, .01), (s * .15, y + .09, -.03), (s * .135, y + .19, -.1), (s * .1, y + .1, -.07)], [(0, 1, 2, 3)], c, mt(c))
def dreispitz51(k, c=LED, haar=HAAR, schnurr=None):
    """Musketier: breiter Hut, eine Krempe hochgeschlagen, Fliegerbrille am Hutband, Feder"""
    kopf51(k, haar, schnurr=schnurr); n = 9; P = [(math.sin(i / n * TAU) * .185, .572 + (.1 if 1 <= i <= 3 else .012), math.cos(i / n * TAU) * .185 - .004) for i in range(n)]; P[1:4] = [(x * .68, y, z * .75) for x, y, z in P[1:4]]; I = [(math.sin(i / n * TAU) * .092, .57, math.cos(i / n * TAU) * .092 - .004) for i in range(n)]
    two(k, P + I, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], c); lat(k, [(.097, .57), (.096, .605), (.082, .675), (0, .69)], [T, c, c], 8, (0, 0, -.004)); brille(k, .592, .1, band=None); feder51(k, SEI, 1, .62)
# ---------- Rumpf ----------
def schal51(k, c=SEI, weht=2, r=.112, l=1.):
    """Seidenschal, die Enden wehen lang nach hinten"""
    rohr(k, c, (0, .392, 0), r, .05, 8, .6, m=mt(c), sq=.88)
    for i in range(weht): s = 1 - 2 * i; two(k, [(s * .02, .435, -.07), (s * .065, .4, -.068), (s * .1, .425, -.19 * l), (s * .045, .475, -.2 * l), (s * .15, .36, -.33 * l - .02 * i), (s * .085, .415, -.36 * l - .02 * i)], [(0, 1, 2, 3), (3, 2, 4, 5)], c, mt(c))
def jacke(k, c=T, w=1., kragen_=LAMM, gurt_=LED2, vorn=None, schoss=.05, saum=None):
    """Fliegerjacke: bauschig über dem Bund, kurzer Schoß, breiter Fellkragen"""
    lat(k, [(.128 * w, .19 - schoss), (.104 * w, .235)], c, 8, ph=PI / 8, s=(1, 1, .84), cap=False, m=mt(c)); lat(k, [(.102 * w, .232), (.119 * w, .275), (.108 * w, .385), (.05, .44)], c, 8, ph=PI / 8, s=(1, 1, .8), cap=False, m=mt(c)); lat(k, [(.113 * w, .214), (.111 * w, .243)], gurt_, 8, ph=PI / 8, s=(1, 1, .84), cap=False)
    kragen_ and lat(k, [(.122, .375), (.118, .408), (.07, .442)], kragen_, 8, ph=PI / 8, s=(1, 1, .84), cap=False, m=mt(kragen_)); saum and lat(k, [(.131 * w, .186 - schoss), (.126 * w, .204 - schoss)], saum, 8, ph=PI / 8, s=(1, 1, .84), cap=False, m=mt(saum))
    if vorn: k.add([(-.02, .25, .1 * w), (.02, .25, .1 * w), (.032, .39, .0935 * w), (-.032, .39, .0935 * w)], [(0, 1, 2, 3)], vorn, mt(vorn), jit=0)
def mantel51(k, c=T, w=1.03, knopf=MES, kragen_=LAMM, gurt_=LED2, vorn=None, saum=None):
    """Langer Flugmantel, weit schwingend, doppelte Knopfreihe"""
    lat(k, [(.16 * w, .07), (.128 * w, .15), (.102 * w, .235)], c, 8, ph=PI / 8, s=(1, 1, .86), cap=False, m=mt(c)); lat(k, [(.102 * w, .233), (.108 * w, .33), (.1 * w, .4), (.05, .443)], c, 8, ph=PI / 8, s=(1, 1, .8), cap=False, m=mt(c)); lat(k, [(.112 * w, .212), (.11 * w, .243)], gurt_, 8, ph=PI / 8, s=(1, 1, .84), cap=False)
    kragen_ and lat(k, [(.12, .378), (.114, .41), (.07, .445)], kragen_, 8, ph=PI / 8, s=(1, 1, .84), cap=False, m=mt(kragen_)); saum and lat(k, [(.163 * w, .066), (.154 * w, .092)], saum, 8, ph=PI / 8, s=(1, 1, .86), cap=False, m=mt(saum)); knopf and buttons(k, .036 * w, .27, 3, .098 * w, knopf, .042)
    if vorn: k.add([(-.055 * w, .068, .141 * w), (.055 * w, .068, .141 * w), (.03 * w, .212, .1 * w), (-.03 * w, .212, .1 * w)], [(0, 1, 2, 3)], vorn, mt(vorn), jit=0)
def ringelhemd(k, a=SEI, b=HIM2, w=1.):
    """Geringeltes Matrosenhemd unter kurzer Weste"""
    lat(k, [(.12 * w, .15), (.1 * w, .235)], T, 8, ph=PI / 8, s=(1, 1, .84), cap=False, m='t'); lat(k, [(.101 * w, .232), (.105 * w, .27), (.108 * w, .31), (.106 * w, .35), (.1 * w, .4), (.05, .44)], [a, b, a, b, a], 8, ph=PI / 8, s=(1, 1, .8), cap=False); lat(k, [(.112 * w, .212), (.11 * w, .243)], LED2, 8, ph=PI / 8, s=(1, 1, .84), cap=False)
    for s in (1, -1): two(k, [(s * .042, .41, .084 * w), (s * .1 * w, .4, .03), (s * .117 * w, .25, .03), (s * .05, .25, .1 * w)], [(0, 1, 2, 3)], T, 't')
    two(k, [(-.1 * w, .405, -.05), (.1 * w, .405, -.05), (.116 * w, .25, -.058), (-.116 * w, .25, -.058), (0, .405, -.088), (0, .25, -.098)], [(0, 4, 5, 3), (4, 1, 2, 5)], T, 't')
def panzer51(k, c=STA, w=1.07, rand=MES, zeichen_=True):
    """Brustplatte aus genieteten Blechen mit Luftschraube"""
    lat(k, [(.102 * w, .24), (.119 * w, .31), (.11 * w, .38), (.06, .425)], [tint(c, .92), c, tint(c, 1.05)], 8, ph=PI / 8, s=(1, 1, .84), cap=False); rand and lat(k, [(.107 * w, .236), (.111 * w, .256)], rand, 8, ph=PI / 8, s=(1, 1, .85), cap=False)
    if zeichen_: k.st.append(k.st[-1] @ Matrix.Translation((0, .322, .0985 * w)) @ Matrix.Rotation(-.12, 4, 'X')); zeichen51(k, .052, .0, T); k.st.pop()
def geschirr(k, c=LED3, w=1.):
    """Gurtzeug des Fallschirms: zwei Riemen über die Schultern"""
    for s in (1, -1): two(k, [(s * .036, .425, .072 * w), (s * .062, .42, .066 * w), (s * .068, .245, .099 * w), (s * .042, .245, .103 * w)], [(0, 1, 2, 3)][:1], c)
    k.add([(-.045, .315, .1015 * w), (.045, .315, .1015 * w), (.045, .336, .1 * w), (-.045, .336, .1 * w)], [(0, 1, 2, 3)], c, jit=0); perle(k, MES, (0, .326, .102 * w), .015)
def schirmpack(k, c=LEI, klappe=T, s=1., y=.24):
    """Gepackter Fallschirm auf dem Rücken: dickes Bündel mit Klappe in Spielerfarbe und zwei Gurten"""
    kiste(k, c, (0, y, -.135 * s), (.17 * s, .15 * s, .08 * s), ohne=(2,)); kiste(k, klappe, (0, y + .09 * s, -.138 * s), (.182 * s, .07 * s, .092 * s), m=mt(klappe), ohne=(0, 2)); [kiste(k, LED2, (x * s, y - .004, -.14 * s), (.018, .13 * s, .084 * s), ohne=(0, 1, 2)) for x in (-.05, .05)]
def seilrolle(k, c=SEIL, x=0., y=.28, r=.08): schlauch(k, c, [(x + math.sin(a) * r, y + math.cos(a) * r, -.125) for a in [i / 6 * TAU for i in range(7)]], [.02] * 7, 4)
def werkzeug(k, w=1.): kiste(k, LED2, (.112 * w, .15, .0), (.04, .07, .075)); stange(k, HO, (.118 * w, .2, .015), (.118 * w, .265, .02), .009, 4); kiste(k, STA2, (.118 * w, .255, .02), (.02, .022, .06), ohne=()); stange(k, STA, (.118 * w, .2, -.02), (.118 * w, .25, -.02), .01, 4, ende=True)
# ---------- Beine ----------
def reithose(k, c=LEI, boot=LED2, w=1., stulp=LED3):
    """Weite Reithose, die über dem Knie bauscht, hohe Stiefel mit Stulpe"""
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * .052, HIP, 0)): stange(k, c, (0, -.085, 0), (0, .012, 0), .054 * w, 5, .8, m=mt(c), anfang=True); stange(k, boot, (0, -.17, 0), (0, -.08, 0), .033, 5, 1.15); rohr(k, stulp or boot, (0, -.1, 0), .041, .028, 5, 1.1); kiste(k, boot, (0, -.19, .018), (.064, .044, .118))
# ---------- Schilde und Waffen ----------
def schraubenschild(k, p, ry, r=.135, rand=MES, c=T, zeichen_=SEI):
    """Runder Schild mit heller Luftschraube"""
    rund(k, p, ry, r, (c,), rand, None, 10, .012)
    if zeichen_ is not None:
        with k.at(p, ry): zeichen51(k, r * .86, .0145, zeichen_)
def schirmschild(k, p, ry, s=1., C=(T, SEI), rand=MES):
    """Schild, geschnitten wie ein offener Fallschirm: oben rund, unten drei Bögen, Bahnen in zwei Farben"""
    with k.at((p[0], p[1] - .02, p[2]), ry, s):
        n = 6; O = [(-math.cos(i / n * PI) * .15, .03 + math.sin(i / n * PI) * .16) for i in range(n + 1)]; Ub = [(-.15 + .05 * i, -.17 + (.035 if i % 2 == 0 else 0) - (.02 if 1 < i < 5 else 0)) for i in range(n + 1)]; z = lambda x: .035 * (1 - (x / .15) ** 2)
        for i in range(n):
            c = C[i % 2]; k.add([(*O[i], z(O[i][0])), (*Ub[i], z(Ub[i][0])), (*Ub[i + 1], z(Ub[i + 1][0])), (*O[i + 1], z(O[i + 1][0])), (0, .1, .05)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], c, mt(c), jit=.01)
        R = O[::-1] + Ub; m = len(R); k.add([(x, y, z(x) + .001) for x, y in R] + [(x * 1.09, y * 1.07, -.016) for x, y in R], [(i, m + i, m + (i + 1) % m, (i + 1) % m) for i in range(m)], rand); k.add([(x * 1.09, y * 1.07, -.016) for x, y in R], [tuple(range(m))[::-1]], T, 't')
def ankerspeer(k, H, L=.96, s=1., wimpel=None, c=STA):
    """Bootshaken: Klinge zwischen zwei Ankerflunken, langer Seidenwimpel"""
    b, a = schaft(k, H, L, -.26, HO, .0135); klinge_(k, b, a, [(-.013, -.03), (.013, -.03), (.032 * s, .06 * s), (0, .19 * s), (-.032 * s, .06 * s)], c, .013); x, y, z = b
    for q in (1, -1): schlauch(k, MES, [(x, y - .045, z), (x + q * .065 * s, y - .03, z), (x + q * .09 * s, y + .045 * s, z + .005)], [.013, .015, 0], 4)
    if wimpel is not None: two(k, [(x, y - .07, z - .006), (x, y - .16, z - .016), (x - .03, y - .17, z - .16), (x - .015, y - .11, z - .17), (x - .05, y - .13, z - .33)], [(0, 1, 2, 3), (3, 2, 4)], wimpel, mt(wimpel))
def saebel51(k, H, L=.36, s=1., korb=MES):
    """Entermesser mit Messingkorb"""
    with k.at(H, 0, s, .48): k.rod(LED2, (0, -.06, 0), (0, .035, 0), .015, 5); plate(k, [(-.02, .05), (.024, .05), (.038, L * .5), (.03, L * .85), (-.006, L * 1.08), (-.012, L * .8), (-.012, L * .45)], .015, 0xdfe6ea); kiste(k, korb, (0, .03, .005), (.045, .018, .1), ohne=()); schlauch(k, korb, [(0, .035, .05), (0, -.02, .062), (0, -.065, .012)], [.012, .012, .01], 4)

def armbrust51(k, H, s=1.):
    """Armbrust mit stählernem Bogen, der wie ein Paar Tragflächen aussieht, Zielfernrohr aus Messing"""
    with k.at((H[0] - .02, H[1] + .03, H[2]), 0, s):
        kiste(k, HO, (0, -.02, .05), (.036, .045, .4), ohne=())
        for q in (1, -1): two(k, [(0, .015, .25), (q * .13, .02, .235), (q * .24, .02, .15), (q * .13, .02, .195), (0, .015, .2)], [(0, 1, 3, 4), (1, 2, 3)], T, 't'); k.rod(SEI, (q * .235, .02, .15), (0, .034, .03), .004, 3)
        rohr(k, MES, (0, .05, .04), .014, .13, 5, 1.15, (PI / 2, 0, 0), unten=True, oben=True); k.rod(HO2, (0, .032, .06), (0, .03, .31), .008, 3)
def fernrohr(k, H):
    """Ausgezogenes Messingfernrohr, zeigt nach vorn oben"""
    x, y, z = H; a = (x, y + .01, z - .05); q = lambda t: (x, y + .01 + t * .3, z - .05 + t * .95); stange(k, LED, a, q(.14), .02, 6, 1., anfang=True, ende=True); stange(k, MES, q(.14), q(.25), .024, 6, 1., anfang=True, ende=True); stange(k, T, q(.25), q(.33), .029, 6, 1.12, 't', anfang=True); k.add([], [], GLAS) if 0 else None; stange(k, GLAS, q(.329), q(.334), .03, 6, .9, ende=True)
def heilstab51(k, H):
    """Stab der Bordärztin: Heilerlicht in einem Messingring, daran Seidenbänder"""
    x, y, z = stab_(k, H, .62, c=HO); schlauch(k, MES, [(x + math.sin(a) * .075, y + .065 + math.cos(a) * .075, z) for a in [i / 6 * TAU + PI for i in range(7)]], [.01] * 7, 3); licht(k, (x, y + .065, z), .046); two(k, [(x, y - .01, z), (x, y - .05, z), (x + .03, y - .13, z - .16), (x + .01, y - .06, z - .17)], [(0, 1, 2, 3)], T, 't')
def koffer(k, H): x, y, z = H; kiste(k, LED3, (x, y - .12, z + .01), (.05, .085, .125), ohne=()); kiste(k, T, (x, y - .085, z + .01), (.054, .02, .129), m='t', ohne=())
def windsack(k, p, l=.55, r=.12, r2=.065, C=(T, SEI, T, SEI, T), n=7, d=(-1, -.12, -.12), ring=MES, innen=True):
    """Windsack ab Ring p, weht in Richtung d; die Öffnung zeigt nach +x bzw. gegen d"""
    P = Vector(p); D = Vector(d).normalized(); u = D.orthogonal().normalized(); v = D.cross(u); m = len(C); q = lambda j, i, e=0: tuple(P + D * (l * j / m) + Vector((0, -.16 * l * (j / m) ** 2, 0)) + (u * math.cos(i / n * TAU) + v * math.sin(i / n * TAU)) * (r + (r2 - r) * j / m + e))
    for j, c in enumerate(C): V = [q(a, i) for a in (j, j + 1) for i in range(n)]; F = [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]; k.add(V, F + ([f[::-1] for f in F] if innen else []), c, mt(c), jit=.02)
    if ring: V = [q(-.02, i, e) for e in (.012, -.004) for i in range(n)] + [q(.18, i, .012) for i in range(n)]; k.add(V, [f for i in range(n) for b in [(i + 1) % n] for f in ((i, b, n + b, n + i)[::-1], (i, b, 2 * n + b, 2 * n + i))], ring, jit=0)
def feldzeichen(k, H):
    """Feldzeichen: großer Windsack an einer Stange, oben eine Luftschraube"""
    x, y, z = mast_(k, H, 1.14, c=HO, knauf=None); perle(k, MES, (x, y + .01, z), .035); [k.add([(x + a, y + .01 + b, z + .03) for a, b in P], [tuple(range(6))[::e] for e in (1, -1)], MES, jit=0) for P in blatt(.11, .55, 3)]
    stange(k, HO2, (x + .02, y - .16, z), (x - .17, y - .16, z), .012, 4, ende=True); windsack(k, (x - .035, y - .17, z), .6, .14, .07)
def bombe51(k, H, r=.056):
    """Fallbombe: runder Körper, Leitwerk oben, glimmende Lunte"""
    x, y, z = H; lat(k, [(0, -.165), (r, -.12), (r * 1.05, -.075), (r * .4, -.02)], [BOM, T, BOM], 7, (x, y - .01, z + .03), cap=False, m=None); [two(k, [(x, y - .035, z + .03), (x + math.sin(a) * .055, y + .015, z + .03 + math.cos(a) * .055), (x + math.sin(a) * .055, y - .035, z + .03 + math.cos(a) * .055), (x + math.sin(a) * .03, y - .07, z + .03 + math.cos(a) * .03)], [(0, 1, 2, 3)], MES) for a in (PI / 2, -PI / 2, 0)]; perle(k, 0xffb04a, (x + .0, y + .022, z + .03), .018, 'g')
def schuerze51(k, c=LED): schuerze(k, c, .13, .17, .075, .115)
# ---------- Reittiere ----------
def ross51(k, c=0xd8cbb8, mane=0xf0e6d2, saum=SEI, lang=False, stirn=None, leicht=True, **kw):
    """Leichtes Pferd im Seilgeschirr: helle Taue um Brust, Hals und Kruppe, kleine Satteldecke mit Seidensaum"""
    pferd(k, c, mane, **kw); decke(k, LANG if lang else [(-.2, .108), (.13, .125)], .24 if lang else .29, T, saum); lang and brust(k, T, .27, .335)
    gurt(k, SEIL); zaum(k, SEIL)
    if not lang: two(k, [(-.127, .5, -.2), (-.127, .47, -.2), (-.09, .45, -.31), (-.09, .48, -.315)], [(0, 1, 2, 3)], SEIL); two(k, [(.127, .5, -.2), (.127, .47, -.2), (.09, .45, -.31), (.09, .48, -.315)], [(0, 1, 2, 3)], SEIL); two(k, [(-.09, .48, -.316), (-.09, .45, -.311), (.09, .45, -.311), (.09, .48, -.316)], [(0, 1, 2, 3)], SEIL)
    stirn and rossstirn(k, stirn); return SY
# ---------- Tracht ----------
zi = lambda *f: lambda k, s, E, H: [g(k, s, E, H) for g in f]
AR = lambda c=T, f=LED, st=LAMM, w=1.: a_(c, f, w, stulpe(st, 1.16, .02, .24) if st else None)
PL = lambda c=STA: a_(T, LED2, 1.03, zi(stulpe(c, 1.12, .15, .8), oberarm(c, 1.02, .5, .85)))
RH = lambda c=LEI, b=LED2, w=1., s=LED3: lambda k: reithose(k, c, b, w, s)
V51 = Volk(51, H51,
    bein={'*': RH(), 'worker': RH(HIM2, LED2, .95, None), 'worker_1': RH(LEI, LED2, 1.), 'spear_1': RH(LEI, STA2, 1., STA), 'sword': RH(HIM2, LED2, 1.), 'sword_1': RH(LEI, STA2, 1.02, STA), 'archer': RH(LED3, LED2), 'xbow': RH(LEI, LED2, 1., None), 'healer': RH(SEI, LED, 1., None), 'banner': RH(SEI, 0x3b3f48, 1.02, MES), 'musk': RH(SEI, LED2, 1.02), 'gunner': RH(HIM2, LED2, 1.03), 'keg': RH(HIM2, LED2, 1.05), 'skirm': RH(LED3, LED2)},
    arm={'*': AR(), 'worker': a_(SEI, H51, .96), 'worker_1': AR(T, LED3, None), 'scout': AR(LED, LED3), 'spear': AR(T, LED), 'spear_1': PL(), 'sword': a_(SEI, H51, 1., zi(oberarm(HIM2, .94, .5, .8))), 'sword_1': PL(), 'archer': AR(LED, LED3, SEI), 'archer_1': AR(T, LED3, SEI), 'xbow': AR(T, LED, None), 'rider': AR(T, LED), 'rider_1': PL(), 'knight': a_(STA, LED2, 1.05, oberarm(MES)), 'healer': AR(SEI, LED3, None), 'banner': AR(T, SEI, None, 1.04), 'gunner': AR(SEI, LED2, None), 'musk': AR(T, LED3, SEI, 1.03), 'skirm': AR(LEI, LED3, T), 'gren': AR(LED, LED2, LAMM, 1.04), 'drag': AR(T, LED3), 'keg': AR(HIM, LED2, None, 1.04)},
    rumpf={'*': lambda k: (jacke(k), schal51(k)),
           'worker': lambda k: (jacke(k, T, .97, None, SEIL), schuerze51(k, LED), schal51(k, SEI, 0, .1)), 'worker_1': lambda k: (jacke(k, T, 1., None, LED2), schal51(k, SEI, 1, .105), werkzeug(k)),
           'scout': lambda k: (jacke(k, T, 1., LAMM), schal51(k, SEI, 2, .108, 1.15)), 'spear': lambda k: (jacke(k, T, 1., LAMM), schal51(k, HIM, 1)), 'spear_1': lambda k: (mantel51(k, T, 1.02, None, None), panzer51(k, STA, 1.05), schal51(k, SEI, 1)),
           'sword': lambda k: (ringelhemd(k), schal51(k, ROT, 0, .1)), 'sword_1': lambda k: (mantel51(k, T, 1.03, None, None, saum=SEI), panzer51(k, STA, 1.07, MES, True), schulter(k, STA, (.066, .046, .074))),
           'archer': lambda k: (jacke(k, T, 1., None, vorn=LED), schal51(k, SEI, 1)), 'archer_1': lambda k: (mantel51(k, T, 1.02, None, LAMM), schal51(k, SEI, 2, .108)), 'xbow': lambda k: (jacke(k, T, 1.02, LAMM), schal51(k, SEI, 1, .1)),
           'rider': lambda k: (jacke(k, T, 1., LAMM), schal51(k, SEI, 1, .108)), 'rider_1': lambda k: (jacke(k, T, 1.02, None), panzer51(k, STA, 1.04, MES, False), schal51(k, SEI, 1)), 'knight': lambda k: (jacke(k, T, 1.03, None, saum=MES), panzer51(k, STA, 1.07), schulter(k, STA, (.07, .05, .078))),
           'healer': lambda k: (mantel51(k, SEI, 1.01, None, None, T, T), schal51(k, T, 1, .108)), 'banner': lambda k: (mantel51(k, T, 1.05, MES, None, MES, SEI), schal51(k, SEI, 0, .1)), 'gunner': lambda k: (jacke(k, T, 1.03, None), schuerze51(k, LED2), schal51(k, HIM, 1)),
           'musk': lambda k: (mantel51(k, T, 1.04, MES, LAMM, LED2, SEI), strap(k, 1, LED3, .026, f=1.08)), 'skirm': lambda k: (mantel51(k, T, 1., None, LAMM), strap(k, 1, LED2, .024, f=1.06)), 'gren': lambda k: (jacke(k, LED, 1.05, LAMM), k.add([(-.06, .09, .132), (.06, .09, .132), (.045, .22, .101), (-.045, .22, .101)], [(0, 1, 2, 3)], T, 't'), schal51(k, T, 2)),
           'drag': lambda k: (jacke(k, T, 1.02, LAMM), schal51(k, HIM, 2, .108)), 'keg': lambda k: (jacke(k, T, 1.05, None, SEIL), schal51(k, SEI, 0, .1))},
    kopf={'*': lambda k: haube51(k), 'worker': lambda k: ballonmuetze(k, T, HRO), 'worker_1': lambda k: haube51(k, LED, 'stirn', HBL, LAMM), 'scout': lambda k: haube51(k, LED2, 'auge', HAAR, LAMM), 'spear': lambda k: haube51(k, LED, 'stirn', HAAR, LAMM, schnurr=HAAR), 'spear_1': lambda k: helm51(k, STA, MES, T),
          'sword': lambda k: strickmuetze(k, T, HBL, HBL), 'sword_1': lambda k: helm51(k, tint(STA, 1.06), MES, T, schnurr=HAAR), 'archer': lambda k: haube51(k, T, 'stirn', HRO, SEI), 'archer_1': lambda k: (haube51(k, LED3, 'stirn', HBL, LAMM), feder51(k, T, -1)), 'xbow': lambda k: haube51(k, LED, 'auge', HAAR, T),
          'rider': lambda k: haube51(k, LED, 'stirn', HBL), 'rider_1': lambda k: helm51(k, STA, MES, T), 'knight': lambda k: (helm51(k, tint(STA, 1.08), MES, None), busch(k, (0, .66, -.02), .19, .05)), 'healer': lambda k: (muetze51(k, SEI, T, HRO, zier=False)), 'banner': lambda k: muetze51(k, SEI, T, HGR, HGR, zier=False),
          'gunner': lambda k: haube51(k, LED2, 'auge', HAAR, T), 'musk': lambda k: dreispitz51(k, LED, HAAR, HAAR), 'skirm': lambda k: strickmuetze(k, T, HRO, None, True, None), 'gren': lambda k: haube51(k, T, 'stirn', HBL, LAMM, schnurr=HBL), 'drag': lambda k: haube51(k, LED3, 'auge', HAAR, LAMM), 'keg': lambda k: strickmuetze(k, SEI, HRO, HRO, False, T)},
    ruecken={'*': lambda k: None, 'worker_1': lambda k: seilrolle(k), 'spear': lambda k: seilrolle(k), 'spear_1': lambda k: schirmpack(k), 'sword': lambda k: seilrolle(k, SEIL, 0, .3, .07), 'sword_1': lambda k: cape(k, T, 't', .27, .12), 'archer': lambda k: quiver(k, 3), 'archer_1': lambda k: quiver(k, 4), 'rider': lambda k: schirmpack(k, LEI, T, .85, .26), 'knight': lambda k: schirmpack(k, LEI, T, .95, .27), 'banner': lambda k: cape(k, SEI, 'v', .3, .12), 'musk': lambda k: schirmpack(k, LED3, T, .85), 'skirm': lambda k: deckrolle(k), 'gren': lambda k: schirmpack(k, LEI, T, .9), 'drag': lambda k: None},
    schild={'*': lambda k, p, ry: schraubenschild(k, p, ry), 'spear_1': lambda k, p, ry: schirmschild(k, p, ry, 1.05), 'sword_1': lambda k, p, ry: schirmschild(k, p, ry, 1., (T, STA)), 'sword': lambda k, p, ry: schraubenschild(k, p, ry, .12, HO2), 'rider': lambda k, p, ry: schraubenschild(k, p, ry, .115, SEIL), 'knight': lambda k, p, ry: schirmschild(k, p, ry, .9)},
    speer={'*': lambda k, H: ankerspeer(k, H), 'spear_1': lambda k, H: ankerspeer(k, H, 1.04, 1.12, T), 'rider': lambda k, H: ankerspeer(k, H, 1.1, 1., SEI), 'rider_1': lambda k, H: ankerspeer(k, H, 1.18, 1.1, T)}, klinge={'*': saebel51, 'sword_1': lambda k, H: saebel51(k, H, .4, 1.1)}, lanze=lambda k, H: ankerspeer(k, H, 1.28, 1.2, T),
    bogen={'*': dict(L=.29, wood=HO, rec=True, tip=SEI), 'archer_1': dict(L=.31, wood=LED2, rec=True, tip=MES)}, armbrust=armbrust51, signal=fernrohr, stab=heilstab51, linke={'healer': koffer, '*': lambda k, H: None}, fahne=feldzeichen, bombe=bombe51,
    gewehr={'gunner': dict(L=.44, r=.028, stock=HO, metal=MES), 'musk': dict(L=.8, r=.015, stock=HO, metal=STA2), 'skirm': dict(L=.72, r=.013, stock=LED), 'drag': dict(L=.46, r=.017, stock=HO, metal=MES)},
    fass=lambda k: (k.st.append(k.st[-1] @ Matrix.Diagonal((.74, .74, .74, 1))), cask(k, (0, 0, 0), 1, HO, LED2, MES), lat(k, [(.149, .1), (.149, .16)], T, 8, cap=False, m='t'), k.st.pop(), funke(k, LUNTE)),
    ross={'*': ross51, 'scout': lambda k: ross51(k, 0xe6dccb, 0xc9b591), 'rider': lambda k: ross51(k, 0xb98654, 0xf0e3c4, sock=0xf2ead8), 'rider_1': lambda k: ross51(k, 0xc9bfae, 0x8d8578, stirn=STA), 'knight': lambda k: ross51(k, 0xece5d8, 0xd2c6ad, MES, True, STA), 'drag': lambda k: ross51(k, 0xa9744a, 0x5a3a22, sock=0xf2ead8)},
    sitz={'*': (LEI, LED2), 'rider_1': (LEI, STA2), 'knight': (STA, STA2)})
def deckrolle(k, c=LEI): rohr(k, c, (-.1, .33, -.125), .042, .2, 6, 1, (0, 0, -PI / 2), unten=True, oben=True); [rohr(k, LED2, (x, .33, -.125), .045, .018, 6, 1, (0, 0, -PI / 2)) for x in (-.06, .045)]
def admiralshut(k):
    """Garde des Admirals: hoher heller Zweispitz, quer getragen, mit Luftschraube und Federbusch in Spielerfarbe"""
    kopf51(k, HGR, schnurr=HGR); lat(k, [(.099, .55), (.1, .6)], MES, 8, (0, 0, -.004), PI / 8, cap=False)
    O = [(-.21, .59), (-.1, .572), (.1, .572), (.21, .59), (.15, .73), (.06, .81), (-.06, .81), (-.15, .73)]; [k.add([(x, y, z + (.045 if abs(x) < .12 and y < .6 else 0) * e) for x, y in O], [tuple(range(8))[::e]], T, 't') for z, e in ((.055, 1), (-.055, -1))]
    n = 8; k.add([(x, y, z + (.045 if abs(x) < .12 and y < .6 else 0) * (1 if z > 0 else -1)) for z in (.056, -.056) for x, y in O], [(i, n + i, n + (i + 1) % n, (i + 1) % n)[::1] for i in range(3, 8)] + [(i, n + i, n + i + 1, i + 1) for i in (0, 2)], MES)
    k.st.append(k.st[-1] @ Matrix.Translation((0, .69, .062))); zeichen51(k, .085, .004, SEI); k.st.pop(); busch(k, (0, .8, 0), .17, .045, SEI)
G51 = globals()
# ====================================================================== eigene Einheit: das Luftschiff
def ringe51(k, Z, cy, col, n=16, sx=1., kappen=(False, False)):
    """Hülle um die Längsachse z: Z = [(z, r), …] von hinten nach vorn, col(j, i) → (Farbe, Material); i = 0 beginnt oben bei a = 0 nach +x"""
    g = lambda j, i: (math.sin((i - .5) / n * TAU) * Z[j][1] * sx, cy + math.cos((i - .5) / n * TAU) * Z[j][1], Z[j][0])
    for j in range(len(Z) - 1):
        for i in range(n):
            c, m = col(j, i); V = [g(j, i), g(j, i + 1), g(j + 1, i + 1), g(j + 1, i)]
            if Z[j][1] < 1e-4: V = V[1:]
            elif Z[j + 1][1] < 1e-4: V = V[:3]
            k.add(V, [tuple(range(len(V)))[::-1]], c, m, jit=.015)
def schraube51(k, r, n=3, c=HO, nabe=MES, spitze=T, b=.34):
    """Luftschraube um den Ursprung in der Ebene xy, Blätter leicht verwunden, Haube nach hinten (−z); die Nabe liegt genau im Drehpunkt"""
    for i in range(n):
        a = i / n * TAU; q = lambda d, e, z: (math.sin(a) * e * r + math.cos(a) * d * r, math.cos(a) * e * r - math.sin(a) * d * r, z)
        for u, w, F, m in ((.06, .78, c, 'v'), (.78, 1., spitze, mt(spitze))):
            f = lambda e: (.05 + .13 * min(1, e * 2.2)) * (1 if e < .95 else .6); V = [q(-f(u), u, -.03 * (1.2 - u)), q(f(u), u, .03 * (1.2 - u)), q(f(w), w, .03 * (1.2 - w)), q(-f(w), w, -.03 * (1.2 - w))]; k.add(V, [(0, 1, 2, 3), (3, 2, 1, 0)], F, m, jit=0)
    lat(k, [(r * .13, -.05), (r * .13, .05)], nabe, 6, cap=nabe, rx=PI / 2); k.cone(nabe, (0, 0, -.045), r * .13, .12, 6, (-PI / 2, 0, 0))
def flieger51(k, p, ry=0., c=T, kappe=LED, arme=((.13, .2, .17), (-.13, .2, .17)), s=1.05, schal_=SEI, br=True, tief=.18):
    """Besatzung, sichtbar ab der Hüfte: Jacke in Spielerfarbe, Lederhaube, Brille, wehender Schal; arme = Fäuste rechts und links"""
    with k.at(p, ry, s):
        rohr(k, c, (0, -tief, 0), .105, .25 + tief, 6, .8, m=mt(c), sq=.8, oben=True); k.ball(H51, (0, .335, .006), (.074, .08, .074), 0, 0, (0, 0, 0)); lat(k, [(.09, .345), (.075, .4), (0, .425)], kappe, 6, (0, 0, -.006), cap=False); rohr(k, LAMM, (0, .225, 0), .1, .05, 6, .65); br and kiste(k, GLAS, (0, .345, .068), (.1, .035, .025), ohne=(0, 3))
        for q, (x, y, z) in zip((1, -1), arme): stange(k, c, (q * .085, .215, 0), (x, y, z), .034, 4, .8, mt(c)); perle(k, LED2, (x, y, z), .03)
        schal_ and two(k, [(.03, .26, -.07), (.05, .22, -.07), (.1, .25, -.22), (.07, .3, -.23), (.07, .19, -.34)], [(0, 1, 2, 3), (3, 2, 4)], schal_)
def bullauge(k, p, s, r=.075, n=6, glas=0xffe39a, rand=MES):
    """Bullauge an der Bordwand; s = Seite (±1 → ±x), sonst Winkel"""
    ry = (PI / 2 if s > 0 else -PI / 2) if abs(s) == 1 else s
    with k.at(p, ry): V = [(math.sin(i / n * TAU) * q, math.cos(i / n * TAU) * q, z) for q, z in ((r * 1.25, -.01), (r * 1.1, .02), (r * .8, .02)) for i in range(n)]; k.add(V, [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for j in (0, 1) for i in range(n)], rand, jit=0); k.add([(math.sin(i / n * TAU) * r * .82, math.cos(i / n * TAU) * r * .82, .014) for i in range(n)], [tuple(range(n))[::-1]], glas, 'g', jit=0)
CY, PB = 3.42, 1.92                                                                                      # Mitte der Hülle, Aufhängung der Gondel
def gondel51(k):
    """Bauchige Holzgondel wie ein kleines Schiff: Bordwand mit Planken und Bullaugen, Kajüte mit Kupferdach, Steuerrad, offener Bombenschacht unten"""
    S = [(-1.02, .25, .42, .92), (-.86, .37, .25, .88), (-.3, .43, .17, .82), (.4, .42, .17, .82), (.86, .28, .24, .88), (1.2, .035, .46, 1.02)]                                                     # z, halbe Breite, Kiel, Reling
    def q(j, t, s): z, w, a, b = S[j]; r = (.42, .9, 1.)[t]; return (s * w * r, a + (b - a) * (0, .45, 1)[t], z)
    for s in (1, -1):
        for j in range(5):
            for t in (0, 1): V = [q(j, t, s), q(j + 1, t, s), q(j + 1, t + 1, s), q(j, t + 1, s)]; k.add(V, [(0, 1, 2, 3)[::-s]], (HO, 0xc4935a)[t], jit=.07)
            a, b = q(j, 2, s), q(j + 1, 2, s); k.beam(T, a, b, .05, .07, 0, 't')
        [bullauge(k, (s * .432, .57, z), s) for z in (-.52, -.05, .42)]
        for j in range(5): k.add([q(j, 2, s), q(j + 1, 2, s), (q(j + 1, 2, s)[0] * .97, .56, S[j + 1][0]), (q(j, 2, s)[0] * .97, .56, S[j][0])], [(0, 1, 2, 3)[::s]], HO2, jit=.05)
    for j in (0, 1, 3, 4): V = [q(j, 0, -1), q(j + 1, 0, -1), q(j + 1, 0, 1), q(j, 0, 1)]; k.add(V, [(0, 1, 2, 3)[::-1]], HO2)
    V = [q(0, t, s) for t in range(3) for s in (-1, 1)]; k.add(V, [(0, 2, 3, 1), (2, 4, 5, 3)], HO); bullauge(k, (0, .68, -1.022), PI, .1)
    k.add([(s * S[j][1] * .97, .56, S[j][0]) for j in range(6) for s in (-1, 1)], [(2 * j, 2 * j + 2, 2 * j + 3, 2 * j + 1) for j in range(5)], LED3)
    # Bombenschacht: dunkler Schacht im Boden, zwei offene Klappen, drei Bomben mit Leitwerk
    X, Z0, Z1 = .175, -.3, .4; V = [(x, y, z) for y in (.172, .4) for x, z in ((-X, Z0), (X, Z0), (X, Z1), (-X, Z1))]; k.add(V, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)], 0x3a3230, jit=.02); [two(k, [(s * X, .172, Z0), (s * X, .172, Z1), (s * .3, .0, Z1 - .03), (s * .3, .0, Z0 + .03)], [(0, 1, 2, 3)], T, 't') for s in (1, -1)]
    for z in (-.16, .06, .28): lat(k, [(0, .035), (.066, .09), (.066, .17), (.03, .25)], [MES, BOM, BOM], 6, (0, .03, z), cap=False)
    # Kajüte am Heck
    kiste(k, LEI, (0, .56, -.72), (.5, .56, .42), ohne=(0, 1)); D = [(-.33, 1.09), (-.17, 1.2), (.17, 1.2), (.33, 1.09)]; k.add([(x, y, z) for z in (-.98, -.46) for x, y in D], [(i, 4 + i, 5 + i, i + 1) for i in range(3)] + [(4, 7, 6, 5), (0, 1, 2, 3), (0, 3, 7, 4)], KUP); kiste(k, KUP2, (0, 1.192, -.72), (.04, .03, .54))
    for s in (1, -1): k.add([(s * .253, .9, -.86), (s * .253, .9, -.58), (s * .253, 1.05, -.58), (s * .253, 1.05, -.86)], [(0, 1, 2, 3)[::-s]], 0xffe39a, 'g', jit=0)
    k.add([(-.16, .9, -.508), (-.02, .9, -.508), (-.02, 1.05, -.508), (-.16, 1.05, -.508)], [(0, 1, 2, 3)], 0xffe39a, 'g', jit=0); kiste(k, LED2, (.11, .56, -.505), (.14, .48, .012), ohne=(0, 3))
    # Steuerrad, Besatzung, Sandsäcke, Anker, Laterne
    stange(k, HO2, (0, .56, .66), (0, .86, .7), .03, 4); schlauch(k, MES, [(math.sin(a) * .13, .92 + math.cos(a) * .13, .7) for a in [i / 6 * TAU for i in range(7)]], [.018] * 7, 3); [stange(k, HO, (math.sin(a) * -.17, .92 - math.cos(a) * .17, .7), (math.sin(a) * .17, .92 + math.cos(a) * .17, .7), .012, 3, 1) for a in (.5, 2.07)]
    flieger51(k, (0, .74, .5), 0, T, LED, ((.12, .21, .19), (-.12, .21, .19)), 1.12); flieger51(k, (.24, .72, .02), PI / 2, HIM, LED2, ((.09, .16, .15), (-.09, .13, .17)), 1.05, T); flieger51(k, (-.24, .72, -.12), -PI / 2, T, LED3, ((.1, .16, .15), (-.09, .15, .16)), 1.05)
    [k.ball(SAND, (s * x, .68, z), (.07, .1, .075), 0, 0, (0, 0, 0)) for s, x, z in ((1, .47, .19), (-1, .47, .19))]; stange(k, MES, (0, 1.0, 1.17), (0, 1.14, 1.2), .016, 4); perle(k, 0xffd98a, (0, 1.17, 1.2), .05, 'g')
    for s in (1, -1): [stange(k, SEIL, (s * x, y, z), (s * .1, PB + .01, z2), .014, 3) for x, y, z, z2 in ((.41, .84, .4, -.08), (.3, .88, .82, -.06), (.42, .84, -.3, -.16), (.35, .9, -.9, -.18))]; stange(k, MES, (-.15, PB, -.12), (.15, PB, -.12), .045, 6, anfang=True, ende=True)
def u_f51(k):
    """Luftschiff: Bug +z, Kielbalken fest, Gondel pendelt darunter, Hülle sitzt auf dem Sattel und neigt sich leicht. Alle Teile sind auch von unten und hinten ausgearbeitet"""
    k.cull = False; k.ao = .35; k.jit = .03
    # fest: Kielträger mit Spanten, Heckausleger, Motorgondeln an Auslegern
    [k.beam(HO2, (s * .13, 2.06, -1.55), (s * .13, 2.06, 1.3), .05, .07, 0) for s in (1, -1)]; [kiste(k, HO, (0, 2.02, z), (.34, .05, .06), ohne=()) for z in (-1.35, .45, 1.2)]; kiste(k, MES, (0, 1.88, 0), (.16, .2, .1), ohne=(1,)); k.beam(HO2, (0, 2.08, -1.4), (0, 2.12, -2.05), .06, .07, 0); [k.beam(HO2, (s * .13, 2.06, 1.28), (0, 2.12, 1.6), .05, .06, 0) for s in (1, -1)]; [stange(k, HO2, (0, 2.1, -1.92), (0, y, -1.92), .022, 4, ende=True) for y in (2.72, 1.5)]
    for s in (1, -1):
        x = .78; stange(k, HO2, (s * .13, 2.05, -.42), (s * x, 1.76, -.48), .032, 4); stange(k, HO2, (s * .13, 2.05, -.8), (s * x, 1.78, -.56), .026, 4); lat(k, [(.05, -.02), (.115, .1), (.115, .3), (.06, .42)], [MES, KUP, T], 7, (s * x, 1.74, -.74), rx=PI / 2, cap=MES, m=None); rohr(k, STA2, (s * x, 1.84, -.5), .025, .12, 5, 1.2, (0, 0, 0), oben=True)
    lat(k, [(.05, -.02), (.13, .1), (.13, .3), (.07, .42)], [MES, KUP, T], 7, (0, 1.62, -1.52), rx=PI / 2, cap=MES, m=None); [stange(k, HO2, (s * .13, 2.05, -1.3), (s * .05, 1.72, -1.28), .028, 4) for s in (1, -1)]
    with k.part('prop', (0, 1.62, -1.6)): schraube51(k, .42, 3)
    for n, s in (('prop1', 1), ('prop2', -1)):
        with k.part(n, (s * .78, 1.74, -.82)): schraube51(k, .4, 3)
    # Seitenruder hinter dem Ruderpfosten, unter dem Heck der Hülle
    with k.part('rudder', (0, 2.1, -1.92)):
        O = [(-.025, .56), (-.025, -.54), (-.3, -.46), (-.56, -.1), (-.6, .3), (-.42, .56)]; two(k, [(0, y, z) for z, y in O], [(0, 1, 2, 3, 4, 5)], T, 't'); [k.beam(HO, (0, y, -.02), (0, y2, -z), .03, .03, 0) for y, y2, z in ((.4, .42, .5), (-.36, -.36, .36))]; [k.add([(e * .012, y, z) for z, y in ((-.14, .3), (-.14, .08), (-.46, .1), (-.44, .3))], [(0, 1, 2, 3)[::e]], SEI) for e in (1, -1)]
    with k.part('basket', (0, PB, 0)), k.at((0, -PB, .12)): gondel51(k)
    # Hülle: breite Längsbahnen in Spielerfarbe und Seide, Spanten als Ringe, Kupfernase, Leitwerk
    with k.part('bag', (0, 2.2, 0)), k.at((0, -2.2, 0)):
        R = [(-2.42, 0), (-2.32, .16), (-1.95, .46), (-1.4, .84), (-.7, 1.11), (0, 1.19), (.7, 1.15), (1.4, .97), (1.95, .68), (2.3, .36), (2.44, 0)]; Z, A = [], []; rip = {3: 1, 4: 1, 5: 1, 6: 1, 7: 1}
        for j, (z, r) in enumerate(R):
            if j in rip: Z += [(z - .045, r - .002), (z - .035, r + .03), (z + .035, r + .03), (z + .045, r - .002)]; A += [1, 1, 1, 0]
            else: Z.append((z, r)); A.append(0)
        def col(j, i):
            if A[j]: return HO, 'v'
            if Z[j][0] >= 1.9 or Z[j + 1][0] <= -2.3: return KUP, 'v'
            return (T, 't') if i % 4 in (0, 3) else (SEI, 'v')
        ringe51(k, Z, CY, col, 16); stange(k, MES, (0, CY, 2.4), (0, CY, 2.58), .035, 5, 0)
        for a in (PI / 2, -PI / 2, 0):
            d = lambda e, z: (math.sin(a) * e, CY + math.cos(a) * e, z); two(k, [d(.6, -1.45), d(.98, -1.85), d(1.04 if a else .98, -2.3), d(.5, -2.38), d(.2, -2.1)], [(0, 1, 2, 3, 4)], T, 't'); k.beam(HO, d(.55, -1.42), d(1.0, -1.86), .035, .05, 0); k.beam(HO, d(.3, -1.9), d(1.0, -2.1), .03, .03, 0)
        for s in (1, -1):                                                                                 # Zeichen auf beiden Flanken, Halteseile zum Sattel
            with k.at((s * 1.215, CY + .02, .35), s * PI / 2): k.add([(math.sin(i / 10 * TAU) * .44, math.cos(i / 10 * TAU) * .44, -.0) for i in range(10)], [tuple(range(10))[::-1]], HIM2, jit=0); zeichen51(k, .4, .008, SEI)
            [stange(k, SEIL, (s * (r + .02) * .9, CY - (r + .02) * .42, z), (s * .13, 2.1, z * .55), .013, 3) for z, r in ((-.7, 1.13), (0, 1.21), (.7, 1.17))]
        kiste(k, LED2, (0, 2.1, -.25), (.3, .2, .8), ohne=(1,))
    k.name = 'u_f51'
ALL = {n: U(sparsam(figur(V51, r), G51)) for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f51{'_1' if r.endswith('_1') else ''}"]} | {'u_f51': u_f51} | spaete(V51, admiralshut, STA, SEI, G51)
