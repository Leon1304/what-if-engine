# Trachten des Volkes 41 Saporoger Kosaken (siehe tracht.py): kurzer Schupan in Spielerfarbe über weiten Pluderhosen, breite Schärpe mit hängenden Enden, Lammfellmütze mit langem Tuchbeutel,
# kahl geschorener Kopf mit Haarschopf (Osseledez) und langem Schnurrbart, weiße Leinenhemden mit roter Stickerei, Säbel, Pike und kleiner runder Kalkan. Frauen mit Blumenkranz und Bändern.
# Dazu die eigene Einheit u_f41: Kampfwagen mit Zweispänner, Kutscher und zwei Schützen, und u_f41_1: derselbe Wagen als Wagenburg – quer gestellt, die Plankenwand mit Schießscharten nach vorn geklappt.
from tracht import *
from neuvolk import spaete, sparsam
from schlank import schlauch, stange, rohr, kiste, perle
from eigen import Neu, NIX, horn_, beutel, deckenrolle, brandkrug
from volk_polen import szabla
import spaet as SP
H41, HA41 = 0xe6b48a, 0x2e2018
LEI, ROT, GELB, BLAU, GRU, LED, LED2_, HOL, HOL2 = 0xf6eedc, 0xb8342c, 0xecb63a, 0x34558c, 0x5c7a3a, 0x6e4628, 0x3e281a, 0xa9774a, 0x7c5434
SCHW, GRAU, FELLW, STAHL, EISEN, KUPF = 0x2c2724, 0x8d8880, 0xe9e0ce, 0xc6cdd4, 0x5b626a, 0xc27a42
# ---------- Rumpf ----------
def schaerpe(k, c=ROT, w=1., enden=1, c2=GELB):
    """Breite, mehrfach gewickelte Stoffschärpe; enden = Zahl der hängenden Enden an der linken Hüfte"""
    lat(k, [(.112 * w, .2), (.114 * w, .228), (.107 * w, .256)], c, 8, ph=PI / 8, s=(1, 1, .84), cap=False, m=mt(c))
    for i in range(enden): x = -.062 + i * .036; two(k, [(x - .017, .235, .092 * w), (x + .017, .235, .098 * w), (x + .02, .1 + .02 * i, .122 * w), (x - .022, .1 + .02 * i, .118 * w)], [(0, 1, 2, 3)], c, mt(c)); two(k, [(x - .022, .1 + .02 * i, .118 * w), (x + .02, .1 + .02 * i, .122 * w), (x + .021, .078 + .02 * i, .13 * w), (x - .023, .078 + .02 * i, .126 * w)], [(0, 1, 2, 3)], c2, mt(c2))
def leib(k, c=T, rock=T, w=1.):
    """Rumpf mit kurzen Schößen: endet über den Hüften, damit die Pluderhose zu sehen ist"""
    lat(k, [(.127 * w, .152), (.112 * w, .19), (.1 * w, .24)], rock, 8, ph=PI / 8, s=(1, 1, .84), cap=False, m=mt(rock)); lat(k, [(.1 * w, .235), (.103 * w, .33), (.1 * w, .4), (.055, .443)], c, 8, ph=PI / 8, s=(1, 1, .8), m=mt(c))
def schupan(k, c=T, rand=GELB, sch=ROT, w=1., lang=False, hemd=LEI, enden=1, schnur=3):
    """Taillierter Rock, am Hals offen über dem Hemd, Schnurverschlüsse, Rockschöße vorn auseinander"""
    leib(k, c, c, w); y0, r = .152, .127
    two(k, [(-.03, .434, .06), (.03, .434, .06), (.03, .4, .088 * w), (0, .32, .09 * w), (-.03, .4, .088 * w)], [(0, 4, 3, 2, 1)], hemd)
    if rand is not None:
        lat(k, [(r * w * 1.02, y0 - .003), (r * w * .975, y0 + .02)], rand, 8, ph=PI / 8, s=(1, 1, .84), cap=False, m=mt(rand))
        for i in range(schnur): two(k, [(-.036, .325 - .03 * i, .09 * w), (.036, .325 - .03 * i, .09 * w), (.036, .312 - .03 * i, .09 * w), (-.036, .312 - .03 * i, .09 * w)], [(0, 1, 2, 3)], rand, mt(rand))
    schaerpe(k, sch, w, enden)
def weste(k, w=1., sch=ROT, rock=None, bestick=ROT):
    """Ärmellose Weste in Spielerfarbe über dem Leinenhemd, gesticktes Brustband, Hemdsaum über der Hose"""
    leib(k, T, rock or T, w); [two(k, [(-b, .434, .058 + o), (b, .434, .058 + o), (b, .4, (.088 + o) * w), (b * .8, .258, (.089 + o) * w), (-b * .8, .258, (.089 + o) * w), (-b, .4, (.088 + o) * w)], [(0, 5, 2, 1), (5, 4, 3, 2)], c) for b, c, o in ((.03, LEI, 0), (.01, bestick, .003))]; schaerpe(k, sch, w, 1)
def ueberrock(k, c=T, futter=ROT, w=1.05, l=.29):
    """Kuntusch: offene Ärmel hängen hinter den Armen herab, dazu ein breiter Kragen"""
    lat(k, [(.133 * w, .352), (.12 * w, .395), (.06, .438)], c, 8, ph=PI / 8, s=(1, 1, .84), cap=False, m=mt(c))
    for e in (1, -1): two(k, [(e * .1, .4, -.062), (e * .155, .385, -.045), (e * .172, .4 - l, -.092), (e * .118, .4 - l, -.112)], [(0, 1, 2, 3)], c, mt(c)); two(k, [(e * .118, .4 - l, -.112), (e * .172, .4 - l, -.092), (e * .174, .372 - l, -.096), (e * .119, .372 - l, -.116)], [(0, 1, 2, 3)], futter, mt(futter))
def burka(k, c=SCHW, saum=ROT):
    """Filzmantel der Reiter, vorn offen"""
    P = []; [P.extend([(-.155 * f, .428 - l, .03 - b), (-.115 * f, .43 - l, -.07 - b * .8), (0, .435 - l, -.1 - b), (.115 * f, .43 - l, -.07 - b * .8), (.155 * f, .428 - l, .03 - b)]) for l, f, b in ((0, .7, 0), (.05, 1.05, .01), (.27, 1.35, .05))]; two(k, P, [(i + 5 * j, i + 1 + 5 * j, i + 6 + 5 * j, i + 5 + 5 * j) for j in range(2) for i in range(4)], c, mt(c)); lat(k, [(.085, .415), (.06, .442)], saum, 8, cap=False, m=mt(saum))
def patronen(k, n=4, w=1.): [kiste(k, KUPF, (x, .335 - abs(x) * .1, .09 * w), (.016, .045, .016), ohne=(0, 3)) for x in [(-1.5 + i) * .03 for i in range(n)]]
# ---------- Beine ----------
def pluder(k, c, schuh=LED2_, w=1.):
    """Pluderhose: weite Ballonbeine, unten in weiche Stiefel gestopft"""
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * .052, HIP, 0)): x = s * .015; lat(k, [(.034, -.142), (.068 * w, -.114), (.071 * w, -.062), (.05, .0)], [tint(c, .86), c, tint(c, 1.08)] if c != T else c, 6, (x, 0, 0), cap=False, m=mt(c)); stange(k, schuh, (x, -.17, 0), (x, -.11, 0), .034, 5, 1.05); kiste(k, schuh, (x, -.19, .02), (.06, .042, .118))
# ---------- Kopf ----------
def schnauz(k, c=HA41, l=1.): two(k, [(-.05, .478 - .05 * l, .07), (-.034, .492, .088), (0, .497, .094), (.034, .492, .088), (.05, .478 - .05 * l, .07), (.018, .481, .094), (-.018, .481, .094)], [(0, 1, 6), (1, 2, 6), (2, 5, 6), (2, 3, 5), (3, 4, 5)], c)
def kopf41(k, haar=HA41, bart_=True, l=1.): head(k, H41, haar, None, hairs=False); k.ball(haar, (0, .5, -.032), (.084, .056, .06), 0, 0, (0, 0, 0)); bart_ and schnauz(k, haar, l)
def schopf(k, haar=HA41, ring=True):
    """Kahl geschorener Kopf mit langem Haarschopf vom Scheitel zur Seite, Ohrring"""
    head(k, H41, haar, None, hairs=False); schnauz(k, haar, 1.15); k.ball(tint(H41, .93), (0, .55, -.012), (.081, .055, .079), 0, 0, (0, .4, 0)); schlauch(k, haar, [(0, .6, -.0), (.045, .628, .02), (.092, .585, .032), (.104, .51, .03)], [.03, .027, .021, .004], 5, anfang=True); ring and perle(k, GELB, (-.09, .487, .012), .015)
def fellmuetze(k, c=GRAU, sack=T, h=.66, r=1., haar=HA41, bart_=True, quaste=GELB, l=1.):
    """Lammfellrand, darüber ein langer Tuchbeutel (Schlyk), der zur linken Schulter fällt"""
    kopf41(k, haar, bart_, l); glocke(k, [(.102, .54), (.119 * r, .56), (.121 * r, .6), (.1 * r, .625)], c, 8, cap=False, jit=.12)
    P = [(0, .61, -.004), (-.012, h + .015, -.006), (-.085, h - .005, -.012), (-.138, .59, -.022), (-.15, .5, -.028)]; schlauch(k, sack, P, [.1 * r, .075, .052, .035, .01], 6, m=mt(sack)); quaste is not None and k.cone(quaste, (-.151, .515, -.028), .02, -.055, 5, m=mt(quaste))
def hochmuetze(k, c=SCHW, deckel=T, h=.72, haar=HA41, feder=None, bart_=True):
    """Hohe, gerade Lammfellmütze (Kutschma), Deckel in Spielerfarbe, auf Wunsch Kranichfeder"""
    kopf41(k, haar, bart_); glocke(k, [(.101, .54), (.113, .56), (.107, h - .02), (.094, h)], c, 8, cap=False, jit=.12); glocke(k, [(.095, h - .002), (.07, h + .022), (0, h + .032)], deckel, 8, cap=False, m=mt(deckel))
    if feder is not None: perle(k, GELB, (.055, .62, .1), .019); two(k, [(.05, .62, .1), (.085, .74, .07), (.075, .86, .0), (.045, .75, .06)], [(0, 1, 2, 3)], feder, mt(feder))
def strohhut(k, band=T): kopf41(k); krempe(k, .562, .155, 0xe6c468, band, .075, .094, None, 10, -.018)
def kranz41(k, haar=0x8a5a2c):
    """Blumenkranz mit bunten Bändern im Rücken, langer Zopf"""
    head(k, H41, haar, None, hairs=True); lat(k, [(.092, .568), (.084, .592)], GRU, 9, (0, 0, -.016), cap=False); n = 9
    for i in range(n): a = (i + .5) / n * TAU; k.ball((ROT, GELB, LEI, T, ROT, BLAU, GELB, LEI, T)[i], (math.sin(a) * .083, .59 + .008 * (i % 2), math.cos(a) * .078 - .016), .025, 0, m=mt((ROT, GELB, LEI, T, ROT, BLAU, GELB, LEI, T)[i]))
    [two(k, [(x - .012, .58, -.092), (x + .012, .58, -.092), (x * 1.5 + .016, .33, -.15), (x * 1.5 - .016, .33, -.15)], [(0, 1, 2, 3)], c, mt(c)) for x, c in ((-.05, ROT), (-.017, GELB), (.017, T), (.05, BLAU))]
def namitka(k, c=LEI, saum=ROT):
    """Gewickeltes Kopftuch der verheirateten Frau"""
    head(k, H41, 0x8a5a2c, None, hairs=True); glocke(k, [(.095, .552), (.104, .59), (.088, .64), (0, .658)], [saum, c, c], 8); nackentuch(k, c, .59, .19, .1, .14, .045, 6, .78)
def pickelhaube(k, c=STAHL, rand=GELB, busch_=T):
    """Runder Reiterhelm mit Wangenklappen, Nasenschiene und Haarbusch"""
    kopf41(k); glocke(k, [(.103, .545), (.103, .59), (.075, .65), (.02, .685)], c, 8, cap=False); lat(k, [(.106, .548), (.106, .57)], rand, 8, (0, 0, -.004), PI / 8, cap=False, m=mt(rand)); kiste(k, c, (0, .515, .1), (.012, .06, .01), ohne=(0, 3)); [two(k, [(q * .098, .55, .04), (q * .1, .55, -.03), (q * .086, .455, .0), (q * .078, .455, .035)], [(0, 1, 2, 3)], c) for q in (1, -1)]; nackentuch(k, EISEN, .555, .13, .099, .13, .03, 5, 1.2); busch_ is not None and busch(k, (0, .675, -.004), .15, .042, busch_)
# ---------- Schild und Waffen ----------
def kalkan(k, p, ry, r=.125, C=(T,), ring_=ROT):
    """Kalkan: kleiner gewölbter Flechtschild, farbig umwickelt, Kupferbuckel"""
    rund(k, p, ry, r, C, LED, None, 10, .035, 1.1)
    with k.at(p, ry): n = 10; g = lambda i, q, z: (math.sin(i / n * TAU) * r * q, math.cos(i / n * TAU) * r * q, z); [k.add([g(i, .62, .0165), g(i + 1, .62, .0165), g(i + 1, .78, .011), g(i, .78, .011)], [(0, 1, 2, 3)], ring_, mt(ring_)) for i in range(n)]; k.cone(KUPF, (0, 0, .022), r * .3, .035, 6, (PI / 2, 0, 0))
def pike(k, H, L=1.02, low=-.26, wimp=None, s=1.):
    """Pike mit schmaler Spitze, Quaste in Spielerfarbe, auf Wunsch zweizipfliger Wimpel"""
    b, a = schaft(k, H, L, low, HOL, .0125); klinge_(k, b, a, [(-.01, -.03), (.01, -.03), (.022 * s, .04), (0, .17 * s), (-.022 * s, .04)], STAHL, .013); k.cone(T, (b[0], b[1] - .015, b[2] - .001), .027, -.07, 5, m='t')
    if wimp is not None: x, y, z = b; two(k, [(x, y - .07, z - .007), (x, y - .2, z - .02), (x - .02, y - .235, z - .25), (x - .012, y - .14, z - .16), (x - .02, y - .085, z - .25)], [(0, 1, 2, 3), (0, 3, 4)], wimp, mt(wimp))
def spanner(k, H):
    """Einfache Jagdarmbrust mit Hornbogen und Fußbügel"""
    with k.at((H[0] - .02, H[1] + .03, H[2])): kiste(k, HOL2, (0, -.018, .06), (.036, .04, .42), ohne=()); schlauch(k, FELLW, [(-.2, .02, .16), (-.1, .02, .235), (0, .02, .25), (.1, .02, .235), (.2, .02, .16)], [.01, .017, .021, .017, .01], 4); [k.rod(LEI, (s * .2, .02, .16), (0, .032, .05), .004, 3) for s in (1, -1)]; k.tube(EISEN, [(-.03, 0, .27), (-.03, 0, .33), (.03, 0, .33), (.03, 0, .27)], .008, 3); k.rod(T, (0, 0, .175), (0, 0, .205), .033, 5, m='t')
def zeichen41(k, s=1., c=GELB):
    """Kosakenkreuz über liegender Mondsichel, Blick +z"""
    b = lambda P: k.add([(x * s, y * s, .005) for x, y in P], [tuple(range(len(P)))], c, mt(c), jit=0)
    b([(-.014, -.01), (.014, -.01), (.014, .1), (-.014, .1)]); b([(-.045, .038), (.045, .038), (.045, .066), (-.045, .066)]); [b([(math.sin(a) * .062, -.035 - math.cos(a) * .052), (math.sin(a + .5) * .062, -.035 - math.cos(a + .5) * .052), (math.sin(a + .5) * .04 if j < 5 else .062 * math.sin(a + .5), -.022 - math.cos(a + .5) * (.028 if j < 5 else .0)), (math.sin(a) * .04 if j else math.sin(a) * .062, -.022 - math.cos(a) * (.028 if j else .0))]) for j in range(6) for a in [-1.5 + j * .5]]
def banner41(k, H):
    """Regimentsfahne in Spielerfarbe mit Kreuz und Mondsichel, darüber der Buntschuk (Rossschweif unter goldener Kugel)"""
    x, y, z = mast_(k, H, 1.2, c=HOL2, knauf=None); k.ball(GELB, (x, y + .02, z), .036, 0); [schlauch(k, c, [(x + math.sin(a) * .015, y - .01, z + math.cos(a) * .015), (x + math.sin(a) * .06, y - .06, z + math.cos(a) * .06), (x + math.sin(a) * .055, y - .2, z + math.cos(a) * .055)], [.02, .026, .004], 4) for a, c in ((.6, FELLW), (2.7, ROT), (4.8, FELLW))]
    tuch(k, x, y - .2, z + .01, .37, .42, 'schwalbe', T, lambda k: zeichen41(k, 1.25), GELB); k.rod(HOL2, (x - .2, y - .2, z + .045), (x + .2, y - .2, z + .045), .011, 4)
def heilstab(k, H): x, y, z = stab_(k, H, .66, c=HOL2); k.tube(HOL2, [(x, y - .01, z), (x + .035, y + .05, z), (x, y + .1, z), (x - .035, y + .05, z), (x, y - .01, z)], .009, 4); licht(k, (x, y + .045, z), .045); [two(k, [(x, y - .06, z + .01), (x + q * .05, y - .1, z + .03), (x + q * .045, y - .17, z + .03)], [(0, 1, 2)], c, mt(c)) for q, c in ((1, T), (-1, ROT))]
def kraeuter(k, H): lat(k, [(.03, -.03), (.06, .005), (.052, .03)], HOL, 7, (H[0], H[1] + .01, H[2] + .02), cap=GRU); [k.ball(c, (H[0] + a, H[1] + .045, H[2] + .02 + b), .018, 0) for a, b, c in ((.02, .01, ROT), (-.022, .0, GELB), (.0, -.022, LEI))]
def bombe41(k, H): k.ball(EISEN, (H[0], H[1] - .015, H[2] + .045), .05, 1); k.rod(ROPE, (H[0], H[1] + .025, H[2] + .045), (H[0] + .015, H[1] + .065, H[2] + .05), .008, 3); k.ball(0xffb04a, (H[0] + .016, H[1] + .072, H[2] + .05), .02, 0, m='g')
def pistole(k, p, L=.17, r=(0, 0, 0)):
    """Radschlosspistole, Lauf nach +z, p = Griff"""
    with k.at(p, r[1], 1, r[0], r[2]): plate(k, [(-.02, .02), (L * .8, .016), (L * .8, -.004), (.03, -.01), (-.012, -.03), (-.045, -.08), (-.07, -.074), (-.045, -.015)], .026, HOL2); k.rod(EISEN, (0, .024, -.01), (0, .024, L), .012, 5); perle(k, GELB, (0, -.078, -.058), .019)
def guertelpistole(k, w=1.): pistole(k, (.04, .235, .098 * w), .13, (1.35, 0, -.5))
def koecher41(k, n=4):
    """Tatarischer Köcher an der Hüfte, Pfeile nach hinten oben"""
    with k.at((.115, .16, -.045), 0, 1, -.45, -.12): kiste(k, LED, (0, -.07, 0), (.035, .19, .085), ohne=()); kiste(k, T, (0, .02, 0), (.04, .035, .09), m='t'); [kiste(k, LEI, (0, .11, -.03 + i * .02), (.012, .06 + .015 * (i % 2), .014)) for i in range(n)]
# ---------- Reittier ----------
def ross41(k, c=0x8a5a34, mane=0x2a1d16, saum=GELB, lang=False, zeug=ROT, **kw):
    """Steppenpferd mit voller Mähne, Satteldecke in Spielerfarbe, hoher Sattel, Quasten am Brustriemen"""
    pferd(k, c, mane, maehne=kw.pop('maehne', 'voll'), **kw)
    if lang:
        k.st.append(k.st[-1] @ Matrix.Diagonal((1, 1.055, 1, 1))); decke(k, [(-.33, .118), (-.24, .143), (-.1, .138), (.0, .131), (.16, .137)], .27, T, saum, None); k.st.pop()
    else: decke(k, [(-.23, .12), (-.02, .122), (.13, .124)], .32, T, saum, None)
    zaum(k, zeug, GELB); gurt(k, zeug, GELB, 5); return SY
bn = lambda c, s=LED2_, w=1.: lambda k: pluder(k, c, s, w)
sw_ = lambda s, c=T, w=1., g=1.06: a_(c, None, w, stulpe(s, g))
hm = lambda w=1.: a_(LEI, None, w * 1.06, stulpe(ROT, 1.1, .5, .66))       # weites Hemd, gesticktes Bündchen
V41 = Volk(41, H41,
    bein={'*': bn(ROT), 'worker': bn(LEI, LED), 'worker_1': bn(BLAU, ROT), 'scout': bn(BLAU), 'spear': bn(LEI, LED), 'spear_1': bn(BLAU, LED2_, 1.04), 'sword': bn(ROT), 'sword_1': bn(ROT, GELB, 1.06), 'archer': bn(LEI, LED), 'archer_1': bn(BLAU, ROT), 'xbow': bn(ROT, LED), 'healer': lambda k: hose(k, LEI, ROT), 'banner': bn(BLAU, ROT, 1.05), 'gunner': bn(ROT, LED), 'musk': bn(BLAU), 'skirm': bn(GRU, LED), 'gren': bn(ROT, LED2_, 1.06), 'keg': bn(LEI, LED, 1.05)},
    arm={'*': hm(), 'worker_1': hm(), 'scout': sw_(GELB), 'spear': hm(), 'spear_1': sw_(GRAU), 'sword': hm(), 'sword_1': sw_(GELB), 'archer': hm(), 'archer_1': sw_(LED), 'xbow': sw_(LEI), 'healer': hm(), 'banner': sw_(GELB), 'knight': sw_(STAHL), 'rider': hm(), 'rider_1': sw_(ROT), 'gunner': hm(), 'musk': sw_(ROT), 'skirm': sw_(LED), 'gren': a_(H41, None, 1.06, oberarm(LEI, 1.12)), 'keg': a_(H41, None, 1.08, oberarm(LEI, 1.14)), 'drag': sw_(GELB)},
    rumpf={'*': lambda k: schupan(k), 'worker': lambda k: weste(k, 1.), 'worker_1': lambda k: (weste(k, .97, GELB, T), schuerze(k, ROT, .1, .13, .1, .112)), 'scout': lambda k: schupan(k, T, GELB, ROT, .98), 'spear': lambda k: weste(k, 1.), 'spear_1': lambda k: schupan(k, T, GRAU, ROT, 1.03), 'sword': lambda k: (weste(k, 1.02, GELB), strap(k, 1, LED, .024)), 'sword_1': lambda k: (schupan(k, T, GELB, ROT, 1.05, enden=2), ueberrock(k, T, GELB)),
           'archer': lambda k: weste(k, .98), 'archer_1': lambda k: schupan(k, T, FELLW, ROT, 1.), 'xbow': lambda k: (schupan(k, T, None, LED, 1.02), strap(k, 1, LED, .028), beutel(k, LED)), 'healer': lambda k: (torso(k, LEI, 'v', T, 't', ROT, 1., True), lat(k, [(.153, .055), (.149, .085)], ROT, 8, s=(1, 1, .82), cap=False), kragen(k, T, .14, .32, .44, 8, ROT), schaerpe(k, ROT, 1., 1)), 'banner': lambda k: (schupan(k, T, GELB, GELB, 1.04, enden=2)),
           'knight': lambda k: (schupan(k, T, GELB, ROT, 1.05), ringe(k, EISEN, STAHL, 3, 1.03), schaerpe(k, ROT, 1.07, 1)), 'rider': lambda k: weste(k, 1.), 'rider_1': lambda k: schupan(k, T, GELB, ROT, 1.03),
           'gunner': lambda k: (weste(k, 1.02), strap(k, 1, LED, .026, f=1.04), horn_(k)), 'musk': lambda k: (schupan(k, T, GELB, ROT, 1.03, schnur=0), strap(k, 1, LEI, .028, f=1.04), patronen(k, 4, 1.04)), 'skirm': lambda k: (schupan(k, T, None, LED, 1.), horn_(k), beutel(k, LED)), 'gren': lambda k: (weste(k, 1.07, ROT), strap(k, -1, LED, .03, f=1.08), tasche(k, LED, -1)), 'drag': lambda k: (schupan(k, T, GELB, ROT, 1.03), strap(k, 1, LEI, .028, f=1.04)), 'keg': lambda k: (weste(k, 1.06, LED), schuerze(k, LED, .13, .15, .1, .114))},
    kopf={'*': lambda k: fellmuetze(k), 'worker': strohhut, 'worker_1': kranz41, 'scout': lambda k: fellmuetze(k, SCHW, T), 'spear': lambda k: schopf(k), 'spear_1': lambda k: fellmuetze(k, GRAU, T), 'sword': lambda k: schopf(k, 0x4a2c1a), 'sword_1': lambda k: hochmuetze(k, SCHW, T, .73, feder=FELLW), 'archer': lambda k: schopf(k), 'archer_1': lambda k: fellmuetze(k, 0x5a3f2c, T, .67), 'xbow': lambda k: fellmuetze(k, 0x7a5638, T, .65), 'healer': namitka, 'banner': lambda k: hochmuetze(k, FELLW, ROT, .73, feder=T), 'knight': lambda k: pickelhaube(k), 'rider': lambda k: schopf(k, 0x1c1512), 'rider_1': lambda k: fellmuetze(k, SCHW, ROT, .68),
          'gunner': lambda k: strohhut(k, ROT), 'musk': lambda k: hochmuetze(k, GRAU, T, .69), 'skirm': lambda k: fellmuetze(k, 0x7a5638, GRU, .65), 'gren': lambda k: schopf(k, 0x6a4024), 'drag': lambda k: hochmuetze(k, SCHW, ROT, .7), 'keg': lambda k: schopf(k)},
    ruecken={'*': lambda k: None, 'scout': lambda k: burka(k, SCHW, T), 'archer': lambda k: koecher41(k, 3), 'archer_1': lambda k: koecher41(k, 4), 'xbow': lambda k: ruecklast(k, LED, (.13, .13, .05), .24), 'spear': lambda k: ruecklast(k, LEI, (.12, .11, .05), .26), 'banner': lambda k: ueberrock(k, ROT, GELB, 1.06), 'knight': lambda k: burka(k, T, GELB), 'rider_1': lambda k: burka(k, SCHW, ROT), 'skirm': lambda k: ruecklast(k, LED, (.14, .12, .05), .25), 'gunner': lambda k: deckenrolle(k, GRAU), 'gren': lambda k: ruecklast(k, LED, (.14, .13, .05), .24), 'worker_1': lambda k: zopf(k, 0x8a5a2c, (0, .5, -.088), .2, .024)},
    schild={'*': lambda k, p, ry: kalkan(k, p, ry), 'spear': lambda k, p, ry: kalkan(k, p, -.36, .12, (T,), LEI), 'spear_1': lambda k, p, ry: kalkan(k, p, -.36, .14), 'sword': lambda k, p, ry: kalkan(k, p, -.36, .12, (T,), GELB), 'sword_1': lambda k, p, ry: kalkan(k, p, -.36, .145, (T,), GELB), 'rider': lambda k, p, ry: None, 'rider_1': lambda k, p, ry: kalkan(k, p, ry, .115), 'knight': lambda k, p, ry: kalkan(k, p, ry, .125, (T,), GELB)},
    speer={'*': pike, 'spear_1': lambda k, H: pike(k, H, 1.24, -.27, ROT, 1.15), 'rider': lambda k, H: pike(k, H, 1.1, -.36), 'rider_1': lambda k, H: pike(k, H, 1.32, -.42, T, 1.1)}, klinge={'*': szabla, 'sword_1': lambda k, H: szabla(k, H, 1.12)}, lanze=lambda k, H: pike(k, H, 1.5, -.5, T, 1.25),
    bogen=dict(L=.28, wood=0x7a4022, rec=True, tip=FELLW), armbrust=spanner, signal=horn, stab=heilstab, linke={'healer': kraeuter, '*': lambda k, H: None}, fahne=banner41, bombe=bombe41,
    gewehr={'gunner': dict(L=.58, r=.018, lunte=True, stock=HOL, metal=EISEN), 'musk': dict(L=.76, r=.015, lunte=True, stock=0x6a4024), 'skirm': dict(L=.86, r=.012, stock=HOL2), 'drag': dict(L=.48, r=.015, stock=0x6a4024)},
    fass=lambda k: (lat(k, [(.085, 0), (.118, .06), (.12, .15), (.088, .22)], [HOL, T, HOL], 9, cap=0x6a4526), [k.cyl(EISEN, (0, y, 0), r, .018, 9) for y, r in ((.03, .108), (.175, .111))], funke(k, LUNTE)),
    ross={'*': ross41, 'scout': lambda k: ross41(k, 0xb08a5a, 0x3a2a20, LEI, zeug=LED), 'rider': lambda k: ross41(k, 0x9a6238, 0x2a1a12, LEI), 'rider_1': lambda k: ross41(k, 0x2f2622, 0x15100d, sock=0xeee4d0), 'knight': lambda k: ross41(k, 0xd9d2c6, 0x8d8880, GELB, True), 'drag': lambda k: ross41(k, 0x6a4028, 0x1c1410, ROT)},
    sitz={'*': (ROT, LED2_), 'scout': (BLAU, LED2_), 'rider': (LEI, LED), 'rider_1': (BLAU, LED2_), 'knight': (ROT, GELB), 'drag': (BLAU, LED2_)})
G41 = globals()
# ====================================================================== eigene Einheit: Kampfwagen und Wagenburg
RR, LZ = .23, .62                                                        # Radhalbmesser, halbe Länge des Kastens
def rad41(k):
    """Speichenrad um die x-Achse, Mitte im Ursprung"""
    n = 12; r0, r1, w = RR * .8, RR, .028; C = [(math.sin(i / n * TAU), math.cos(i / n * TAU)) for i in range(n)]
    for i in range(n):
        (a, b), (c, d) = C[i], C[(i + 1) % n]; V = [(s * w, b * r, a * r) for r in (r0, r1) for s in (1, -1)] + [(s * w, d * r, c * r) for r in (r0, r1) for s in (1, -1)]; k.add(V, [(2, 3, 7, 6), (1, 0, 4, 5)], EISEN); k.add(V, [(0, 2, 6, 4), (3, 1, 5, 7)], HOL2)
    for i in range(3): a = i * PI / 3 + .2; k.beam(HOL, (0, math.cos(a) * r0 * 1.03, math.sin(a) * r0 * 1.03), (0, -math.cos(a) * r0 * 1.03, -math.sin(a) * r0 * 1.03), .03, .026, 0)
    rohr(k, HOL2, (-.055, 0, 0), .046, .11, 6, 1, (0, 0, -PI / 2), unten=True, oben=True)
def planke(k, c, a, b, d, th=.03):
    """Brett von a nach b (untere Kante), d = Vektor zur Oberkante, th = Dicke quer dazu"""
    a, b, d = V3(a), V3(b), V3(d); n = (b - a).cross(d).normalized() * th; P = [a, b, b + d, a + d]; k.add([tuple(p) for p in P] + [tuple(p + n) for p in P], [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (2, 3, 7, 6), (1, 2, 6, 5), (3, 0, 4, 7)], c, mt(c), jit=.05)
def kasten41(k, wand=True):
    """Langer Wagenkasten, Achse z: Boden, schräge Bohlenwände mit Rungen, Bordkante in Spielerfarbe, Fässer und Heu; wand = seitliche Kampfbretter mit Schießscharten (in Fahrt hochgestellt)"""
    kiste(k, HOL2, (0, .27, 0), (.44, .04, LZ * 2), ohne=()); k.rod(HOL2, (0, .25, -LZ - .02), (0, .25, LZ), .025, 4)
    for q in (1, -1):
        for i in range(2): x = q * (.215 + .035 * i); a, b = (x, .3 + i * .105, LZ * q), (x, .3 + i * .105, -LZ * q); planke(k, (HOL, tint(HOL, .86))[i], a, b, (q * .033, .098, 0), .02)
        planke(k, T, (q * .287, .508, LZ * q), (q * .287, .508, -LZ * q), (q * .018, .055, 0), .028)
        for z in (-LZ + .06, -.2, .2, LZ - .06): k.beam(HOL2, (q * .236, .25, z), (q * .318, .6 if not wand else .78, z), .03, .035, 0)
        if wand:
            planke(k, tint(HOL, 1.12), (q * .31, .575, (LZ - .02) * q), (q * .31, .575, -(LZ - .02) * q), (q * .03, .15, 0), .016)
            for z in (-.4, 0, .4): two(k, [(q * .3375, .62, z - .05), (q * .3375, .62, z + .05), (q * .3485, .67, z + .05), (q * .3485, .67, z - .05)], [(0, 1, 2, 3)], 0x1d1613)
    for z, y in ((-LZ, .3), (LZ, .3)): k.add([(-.215, y, z), (.215, y, z), (.27, .5, z), (-.27, .5, z)], [(0, 1, 2, 3), (3, 2, 1, 0)], tint(HOL, .92), jit=.03)
    for z in (-LZ + .22, LZ - .22): k.rod(EISEN, (-.33, RR, z), (.33, RR, z), .02, 5); kiste(k, HOL2, (0, RR, z), (.36, .05, .07))
def ladung41(k, z=-.45):
    """Pulverfass, Wasserkanne, Heu und gerollte Decke hinten im Wagen"""
    lat(k, [(.062, 0), (.078, .07), (.062, .15)], [HOL, KUPF], 7, (.1, .31, z), cap=0x4a3020); kiste(k, 0xd8b65a, (-.1, .31, z + .0), (.2, .13, .22), (0, .2, 0)); k.rod(T, (-.2, .485, z + .02), (.02, .485, z + .02), .04, 6, m='t')
def fahrer(k, zuegel=True):
    """Kutscher auf dem Bock, Zügel in den Händen"""
    schupan(k, LEI, ROT, ROT, .97); strohhut(k, T); lat(k, [(.128, .352), (.115, .395), (.06, .435)], T, 8, ph=PI / 8, s=(1, 1, .84), cap=False, m='t')
    for q in (1, -1): stange(k, ROT, (q * .055, .16, .02), (q * .085, .185, .17), .052, 5, .95, anfang=True, ende=True); stange(k, LED2_, (q * .085, .195, .165), (q * .08, .05, .22), .036, 5, .95); kiste(k, LED2_, (q * .08, .025, .24), (.055, .04, .11)); stange(k, LEI, (q * SX, SHO, 0), (q * .125, .285, .05), .04, 5, .9, anfang=True); stange(k, H41, (q * .125, .285, .05), (q * .055, .315, .19), .029, 5, anfang=True); k.ball(H41, (q * .055, .315, .19), .033, 0)
def schuetze(k, p, ry, kopf, rumpf, c=T, L=.6, bein=ROT):
    """Fest stehender Schütze im Anschlag (keine beweglichen Teile)"""
    with k.at(p, ry):
        for q in (1, -1): rohr(k, bein, (q * .056, .03, 0), .05, .15, 6, 1.2); 
        rumpf(k); kopf(k)
        with k.at((SX, SHO, 0)): gunR(k, lambda k, p: musket(k, p, L=L, r=.016, stock=0x6a4024, lunte=True), c, mt(c), skin=H41)
        with k.at((-SX, SHO, 0)): gunL(k, c, mt(c), skin=H41)
def kaltblut(k, c, m, x):
    """Zugpferd ohne Beine, Decke in Spielerfarbe, Kummet"""
    with k.at((x, 0, 0)):
        loft(k, c, [(0, .47, -.3, .05, .07), (0, .45, -.2, .112, .12), (0, .46, .18, .11, .128), (0, .5, .29, .05, .07)], 6); stange(k, c, (0, .5, .2), (0, .7, .36), .085, 5, .7, ende=True); k.rod(c, (0, .735, .33), (0, .655, .52), .062, 5, .66); two(k, [(0, .52, .12), (0, .66, .18), (0, .81, .3), (0, .8, .37), (0, .7, .32)], [(0, 1, 2, 3, 4)], m); two(k, [(.02, .8, .32), (.078, .7, .24), (.088, .58, .2), (.02, .6, .2)], [(0, 1, 2, 3)], m); two(k, [(-.03, .53, -.29), (.03, .53, -.29), (.02, .2, -.35), (-.02, .2, -.35)], [(0, 1, 2, 3)], m); [k.cone(c, (q * .035, .765, .33), .022, .06, 3) for q in (1, -1)]
        with k.at((0, .03, 0)): decke(k, [(-.25, .115), (-.03, .132), (.13, .134)], .3, T, GELB, None)
        zaum(k, ROT, GELB); k.tube(LED2_, [(-.1, .42, .27), (-.095, .6, .2), (0, .7, .17), (.095, .6, .2), (.1, .42, .27), (0, .36, .31), (-.1, .42, .27)], .022, 4)
XP, ZP, ZM = .17, .68, -.64                                              # Pferde seitlich, Pferde vorn, Wagenmitte
def u_f41(k):
    """Kampfwagen in Fahrt: Zweispänner, Kutscher auf dem Bock, zwei Schützen im Kasten"""
    for i, (x, z) in enumerate(((.075, .19), (-.075, .19), (.075, -.19), (-.075, -.19))):
        with k.part(f'leg{i}', (XP + x, .36, z + ZP)): [(stange(k, c, (dx, .03, 0), (dx, -.17, 0), .048, 5, .66, anfang=True), stange(k, d, (dx, -.16, 0), (dx, -.33, 0), .034, 4, .9), rohr(k, 0x2a1d16, (dx, -.36, .004), .044, .05, 4, .8, ph=PI / 4, oben=True)) for dx, c, d in ((0, 0x7a4a2c, 0xe8dcc6), (-2 * XP, 0xb9ada0, 0x6f665e))]
    with k.at((0, 0, ZP)): kaltblut(k, 0x7a4a2c, 0x221813, XP); kaltblut(k, 0xb9ada0, 0x4a433e, -XP)
    k.rod(HOL2, (0, .25, ZM + LZ - .05), (0, .47, ZP + .3), .022, 4); kiste(k, HOL2, (0, .46, ZP + .28), (.42, .035, .04), ohne=()); k.rod(HOL2, (-.24, .3, .13), (.24, .3, .13), .018, 4); [k.rod(LED2_, (q * x, .32, .13), (q * (x + .0), .45, ZP + .18), .009, 3) for q in (1, -1) for x in (.06, .285)]
    with k.at((0, 0, ZM)):
        kasten41(k); ladung41(k); kiste(k, HOL, (0, .44, LZ - .16), (.5, .035, .18), ohne=())
        with k.at((0, .285, LZ - .17)): fahrer(k)
        schuetze(k, (.105, .31, .1), .2, lambda k: fellmuetze(k, SCHW, T), lambda k: schupan(k, T, GELB, ROT, 1.)); schuetze(k, (-.1, .31, -.2), -.3, lambda k: hochmuetze(k, GRAU, T, .69), lambda k: weste(k, 1.), LEI)
        k.rod(HOL2, (-.22, .3, -LZ + .03), (-.22, 1.38, -LZ - .02), .014, 4); perle(k, GELB, (-.22, 1.4, -LZ - .02), .03); two(k, [(-.22, 1.35, -LZ - .02), (-.22, 1.08, -LZ - .01), (-.2, 1.09, -LZ - .3), (-.21, 1.2, -LZ - .2), (-.2, 1.31, -LZ - .3)], [(0, 1, 2, 3), (0, 3, 4)], T, 't'); two(k, [(-.232, 1.25, -LZ - .06), (-.23, 1.18, -LZ - .06), (-.225, 1.185, -LZ - .13), (-.226, 1.245, -LZ - .13)], [(0, 1, 2, 3)], GELB)
    [k.tube(LED2_, [(q * .055, .6, ZM + LZ + .02), (q * .12, .66, .2), (q * XP, .7, ZP + .42)], .006, 3) for q in (1, -1)]
    for i, (q, z) in enumerate(((1, LZ - .22), (-1, LZ - .22), (1, -LZ + .22), (-1, -LZ + .22))):
        with k.part(f'wheel{i}', (q * .325, RR, ZM + z)): rad41(k)
def wall41(k, B=.875):
    """Kampfwand der Wagenburg: Bohlen bis knapp über den Boden, Zinnen, vier Scharten. Endet genau bei ±B, ganz leicht verdreht, damit sich überlappende Wände nicht flimmern"""
    with k.at((0, 0, .33), .012):
        n = 7; b = 2 * B / n
        for i in range(n): x0, x1 = -B + i * b, -B + (i + 1) * b; h = .64 if i % 2 == 0 else .76; y0 = .05 + .015 * (i % 3); k.add([(x, y, z) for z in (.0, .04) for x, y in ((x0, y0), (x1, y0), (x1, h), (x0, h))], [(3, 2, 1, 0), (4, 5, 6, 7), (3, 7, 6, 2)] + ([(1, 2, 6, 5), (0, 4, 7, 3)] if h > .7 else []) + ([(0, 4, 7, 3)] if i == 0 else [(1, 2, 6, 5)] if i == n - 1 else []), (HOL, tint(HOL, .84), tint(HOL, 1.1), tint(HOL, .92))[i * 3 % 4], jit=.04)
        for y, c, m in ((.13, HOL2, 'v'), (.5, T, 't')): h = .045 if m == 'v' else .09; k.add([(x, yy, .058) for x, yy in ((-B, y), (B, y), (B, y + h), (-B, y + h))] + [(-B, y + h, .04), (B, y + h, .04), (-B, y, .04), (B, y, .04)], [(0, 1, 2, 3), (3, 2, 5, 4), (1, 0, 6, 7)], c, m, jit=0)
        for i in (1, 3, 5): x = -B + (i + .5) * b; two(k, [(x - .055, .625, .0425), (x + .055, .625, .0425), (x + .055, .675, .0425), (x - .055, .675, .0425)], [(0, 1, 2, 3)], 0x1d1613)
        for x in (-.5, .5): k.rod(HOL2, (x, .06, .075), (x, .44, .05), .02, 4)
        for i in (0, 2, 4, 6): x = -B + (i + .5) * b; k.add([(x, .505, .062), (x + .03, .545, .062), (x, .585, .062), (x - .03, .545, .062)], [(0, 1, 2, 3)], GELB, jit=0)
        for q in (1, -1): k.cyl(EISEN, (q * .7, .39, .06), .03, .02, 6, 1, (PI / 2, 0, 0)); P = [(q * (.7 + .175 * t), .39 - .1 * t * (2 - t), .068) for t in (0, .33, .66, 1)]; [k.beam(EISEN, P[i], P[i + 1], .034 if i % 2 else .02, .02 if i % 2 else .034, 0) for i in range(3)]
def u_f41_1(k):
    """Wagenburg: Wagen quer (lange Seite x), Pferde ausgespannt, Wand nach +z, Ketten an beiden Enden, zwei Schützen über der Brüstung"""
    with k.at((0, 0, -.06), PI / 2):
        kasten41(k, False); ladung41(k, -.42); [((k.st.append(k.st[-1] @ Matrix.Translation((q * .325, RR, z)))), rad41(k), k.st.pop()) for q, z in ((1, .4), (-1, .4), (1, -.4), (-1, -.4))]
    wall41(k); [k.beam(HOL2, (x, .46, .24), (x, .46, .34), .03, .03, 0) for x in (-.45, .45)]
    schuetze(k, (-.3, .31, -.06), .12, lambda k: hochmuetze(k, GRAU, T, .69), lambda k: weste(k, 1.), LEI, .5); schuetze(k, (.27, .31, -.06), -.1, lambda k: fellmuetze(k, SCHW, T), lambda k: schupan(k, T, GELB, ROT, 1.), T, .5)
    k.rod(HOL2, (.58, .3, -.27), (.58, 1.4, -.28), .014, 4); perle(k, GELB, (.58, 1.42, -.28), .03); two(k, [(.58, 1.37, -.28), (.58, 1.1, -.28), (.33, 1.11, -.3), (.41, 1.22, -.3), (.33, 1.33, -.3)], [(0, 1, 2, 3), (0, 3, 4)], T, 't')
    # Kanal 7 dreht diese Teile um die x-Achse und bleibt beim Anhalten auf irgendeinem Winkel stehen. Die quer stehenden Wagenräder sind deshalb fest gebaut, beweglich sind vier runde Pulverfässchen mit Achse x am hinteren Bord.
    for i, x in enumerate((-.42, -.14, .14, .42)):
        with k.part(f'wheel{i}', (x, .5, -.41)): lat(k, [(.034, -.075), (.052, -.03), (.052, .03), (.034, .075)], [HOL, KUPF, HOL], 8, rz=PI / 2, cap=0x4a3020); lat(k, [(.034, -.075), (0, -.0751)], 0x4a3020, 8, rz=PI / 2, cap=False)
    kiste(k, HOL2, (0, .43, -.4), (1.04, .02, .09), ohne=()); [k.beam(HOL2, (x, .42, -.38), (x, .32, -.3), .025, .025, 0) for x in (-.45, 0, .45)]
def g41(k): hochmuetze(k, FELLW, T, .8, feder=ROT); schildchen_(k)
def schildchen_(k): k.add([(0, .6, .124), (.03, .64, .122), (0, .69, .12), (-.03, .64, .122)], [(0, 1, 2, 3)], GELB, jit=0)
ALL = {n: U(sparsam(figur(V41, r), G41)) for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f41{'_1' if r.endswith('_1') else ''}"]} | {'u_f41': U(sparsam(u_f41, G41)), 'u_f41_1': U(sparsam(u_f41_1, G41))} | spaete(V41, g41, STAHL, LEI, G41)
