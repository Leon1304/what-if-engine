# Trachten des Volkes 38 Makedonen (siehe tracht.py): kurze Chitone in Spielerfarbe, Leinenpanzer mit Schulterklappen und weißen Laschen, phrygische Helme mit nach vorn fallender Spitze,
# böotische Reiterhelme mit weiter Krempe, flache Kausia der Hirten und Offiziere, kleine Pelten mit Sternzeichen, Chlamys mit Purpurkante, Leopardenfell als Satteldecke.
# Dazu die eigene Einheit u_f38: Sarissenträger der Phalanx mit gut doppelt mannslanger Lanze.
from tracht import *
from neuvolk import spaete, sparsam
from schlank import schlauch
from eigen import Neu
import spaet as SP
H38, HA38 = 0xe2ad84, 0x5e3a22
WEIS, KREM, KRA, BLA, PURP, GEL, LED38, LED2, HOL38 = 0xf6efe0, 0xe0cfa8, 0xb5523f, 0x2c5cab, 0x6b2f78, 0xf0bb3a, 0x6a432a, 0x4a2e1e, 0xa8713f
BRO, BRO2, EIS, EIS2, FILZ = 0xd49a44, 0xa8742e, 0xc4ccd4, 0x8d969e, 0xdcc493
# ---------- Zeichen ----------
def stern8(k, r=.05, c=GEL, z=.006, zm=.012, n=8):
    """Stern um den Ursprung, Blick +z"""
    V = [(0, 0, zm)]
    for i in range(2 * n): q = r if i % 2 == 0 else r * .36; a = i * PI / n; V.append((math.sin(a) * q, math.cos(a) * q, z))
    k.add(V, [(0, 1 + (i + 1) % (2 * n), 1 + i) for i in range(2 * n)], c, mt(c), jit=.02)
# ---------- Rumpf ----------
def chiton(k, c=T, borte=WEIS, w=1., gurt=LED38, lang=False, unter=None):
    """Gegürteter Chiton mit heller Kante"""
    u = unter or c; torso(k, c, mt(c), u, mt(u), gurt, w, lang); y0, r = (.055, .151) if lang else (.118, .129)
    borte is not None and lat(k, [(r * w * 1.012, y0), (r * w * .985, y0 + .026)], borte, 8, s=(1, 1, .82), cap=False, m=mt(borte))
def leinen(k, c=T, rand=WEIS, w=1.03, lapp=WEIS, unter=T, gurt=GEL, schuppen=None, zeich=True, l=.075, n=8):
    """Leinenpanzer: steife Brust, vorn verknotete Schulterklappen, eine Reihe Laschen über dem Chiton; schuppen = Farbe der Metallschuppen um die Mitte"""
    torso(k, c, mt(c), unter, mt(unter), gurt, w); schuppen and lat(k, [(.105 * w, .262), (.105 * w, .33)], schuppen, 8, s=(1, 1, .79), cap=False); lappen(k, lapp, n, w, l, 0, .226)
    for e in (1, -1): two(k, [(e * .038 * w, .33, .084 * w), (e * .078 * w, .33, .074 * w), (e * .088 * w, .425, .046), (e * .045 * w, .433, .05)], [(0, 1, 2, 3)[::e]], rand, mt(rand))
    zeich and with_(k, (0, .3, .083 * w), lambda k: stern8(k, .032, GEL, .004, .01, 6))
def with_(k, p, f, ry=0):
    with k.at(p, ry): f(k)
def erz(k, c=BRO, w=1.05, lapp=WEIS, unter=T, rand=GEL):
    """Muskelpanzer aus Bronze über dem Chiton, Laschen und Gurtband in Spielerfarbe"""
    torso(k, T, 't', unter, mt(unter), rand, w); lat(k, [(.1 * w, .25), (.109 * w, .33), (.108 * w, .385), (.06, .425)], [c, tint(c, 1.06), c], 8, ph=PI / 8, s=(1, 1, .84), cap=False); lappen(k, lapp, 8, w, .08, 0, .232); two(k, [(-.012, .33, .094 * w), (.012, .33, .094 * w), (.012, .39, .091 * w), (-.012, .39, .091 * w)], [(0, 1, 2, 3)], tint(c, .72)); lat(k, [(.112 * w, .252), (.112 * w, .282)], T, 8, s=(1, 1, .82), cap=False, m='t')
def chlamys(k, c=T, b=PURP, l=.29, flare=1.5):
    """Reitermantel, auf der rechten Schulter geheftet, mit farbiger Kante"""
    cape(k, c, mt(c), l, .12, flare=flare); w, y, z = .12 * flare, .415 - l, -.055 - .085; b is not None and two(k, [(-w * 1.03, y - .03, z - .008), (0, y - .024, z - .034), (w * 1.03, y - .03, z - .008), (w, y + .002, z - .001), (0, y + .008, z - .026), (-w, y + .002, z - .001)], [(0, 1, 4, 5), (1, 2, 3, 4)], b, mt(b)); k.cyl(GEL, (.058, .405, .066), .02, .012, 6, 1, (PI / 2, 0, 0))
def himation(k, c=WEIS, saum=T):
    """Wolltuch, von der linken Schulter schräg über den Leib"""
    two(k, [(-.1, .41, .05), (-.035, .428, .07), (.104, .27, .068), (.112, .2, .086), (-.02, .19, .12), (-.112, .24, .088)], [(5, 4, 3, 2, 1, 0)], c, mt(c)); two(k, [(-.035, .43, .074), (.106, .272, .072), (.108, .245, .078), (-.06, .41, .076)], [(0, 3, 2, 1)], saum, mt(saum))
# ---------- Kopf ----------
def kopf38(k, haar=HA38, hairs=True, bart_=False): head(k, H38, haar, None, hairs=hairs); bart_ and bart(k, haar, .045, .05)
def helmbart(k, c): [two(k, [(q * .098, .55, .05), (q * .1, .55, -.03), (q * .088, .435, .015), (q * .07, .43, .06)], [(0, 1, 2, 3)], tint(c, .88)) for q in (1, -1)]
def phryg(k, c=BRO, band=T, busch_=None, federn=None, bart_=False, s=1.):
    """Phrygischer Helm: runde Glocke, hohe Spitze, die sich nach vorn neigt; busch_ = Haarkamm über den Rücken der Spitze, federn = zwei Seitenfedern"""
    kopf38(k, hairs=False, bart_=bart_); k.ball(HA38, (0, .5, -.03), (.082, .06, .062), 0, 0, (0, 0, 0)); glocke(k, [(.102, .532), (.103, .575)], band, 9, cap=False, m=mt(band)); glocke(k, [(.099, .573), (.096, .62), (.07, .67)], [c, tint(c, 1.06)], 9, cap=False)
    P = [(0, .655, -.006), (0, .725 * s + .655 * (1 - s), -.012), (0, .775 * s + .655 * (1 - s), .035), (0, .752 * s + .655 * (1 - s), .095)]; schlauch(k, tint(c, 1.1), P, [.071, .056, .038, .02], 7); k.ball(tint(c, 1.1), P[-1], .021, 0); helmbart(k, c); two(k, [(-.055, .572, .088), (.055, .572, .088), (0, .625, .092)], [(0, 1, 2)], GEL)
    if busch_ is not None:
        A = [(.735, .12), (.83, .06), (.835, -.03), (.76, -.1), (.64, -.145), (.5, -.16)]; I = [(.77, .07), (.785, .03), (.75, -.035), (.69, -.06), (.6, -.09), (.52, -.1)]; k.add([(e * .017, y, z) for q in (A, I) for y, z in q for e in (-1, 1)], [f for i in range(5) for f in ((2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2), (2 * i + 1, 13 + 2 * i, 15 + 2 * i, 2 * i + 3), (2 * i + 2, 14 + 2 * i, 12 + 2 * i, 2 * i))], busch_, mt(busch_), jit=.05)
    if federn is not None: [two(k, [(q * .098, .6, -.0), (q * .13, .7, -.02), (q * .125, .81, -.06), (q * .1, .7, -.05)], [(0, 1, 2, 3)], federn, mt(federn)) for q in (1, -1)]
def boiot(k, c=BRO, schweif=T, kranz=None, bart_=False):
    """Böotischer Reiterhelm: weite, gewellte Krempe, freies Gesicht, Rossschweif"""
    kopf38(k, hairs=False, bart_=bart_); k.ball(HA38, (0, .5, -.03), (.082, .06, .062), 0, 0, (0, 0, 0)); n = 10; R = []
    for r, y, w in ((.138, .53, .024), (.1, .575, 0), (.09, .63, 0), (.058, .675, 0)): R.append([(math.sin(i / n * TAU) * r, y + w * math.cos(2 * i / n * TAU), math.cos(i / n * TAU) * r * 1.08 - .008) for i in range(n)])
    for j in range(3): k.add(R[j] + R[j + 1], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], tint(c, 1 + .05 * j), jit=.03)
    k.add(R[0] + R[1], [((i + 1) % n, i, n + i, n + (i + 1) % n) for i in range(n)], tint(c, .7), jit=.03); k.add(R[3] + [(0, .692, -.008)], [(i, (i + 1) % n, n) for i in range(n)], tint(c, 1.12), jit=.03)
    if kranz: glocke(k, [(.114, .578), (.11, .608)], kranz, 9, -.008, cap=False)
    if schweif is not None: k.rod(GEL, (0, .67, -.01), (0, .74, -.02), .014, 4); schlauch(k, schweif, [(0, .73, .0), (0, .775, -.06), (0, .745, -.13), (0, .64, -.175), (0, .49, -.19)], [.026, .04, .046, .04, .01], 5, anfang=True)
def kausia(k, c=FILZ, band=T, bart_=False, federn=None):
    """Kausia: flache, breite Filzmütze mit Wulstrand, Band mit Enden im Nacken"""
    kopf38(k, bart_=bart_); glocke(k, [(.093, .562), (.099, .592)], band, 9, cap=False, m=mt(band)); glocke(k, [(.099, .59), (.134, .603), (.138, .632), (.095, .66), (0, .668)], [tint(c, .85) if c != T else T, c, c, c], 9, m=mt(c)); [two(k, [(q * .015, .58, -.1), (q * .045, .58, -.098), (q * .07, .43, -.15), (q * .035, .42, -.155)], [(0, 1, 2, 3)], band, mt(band)) for q in (1, -1)]; federn is not None and two(k, [(.1, .63, .04), (.13, .74, .02), (.12, .83, -.03), (.09, .73, -.0)], [(0, 1, 2, 3)], federn, mt(federn))
def pilos(k, c=BRO2, band=T, spitze_=None): kopf38(k, hairs=False); k.ball(HA38, (0, .5, -.03), (.082, .06, .062), 0, 0, (0, 0, 0)); glocke(k, [(.108, .53), (.103, .565)], band, 9, cap=False, m=mt(band)); glocke(k, [(.1, .563), (.085, .63), (.045, .705), (0, .74)], [c, tint(c, 1.06), tint(c, 1.12)], 9); spitze_ is not None and busch(k, (0, .725, -.0), .12, .05, spitze_)
def petasos(k, c=0xb98a58, band=T): kopf38(k); glocke(k, [(.146, .562), (.1, .59)], c, 9, cap=False); glocke(k, [(.1, .589), (.146, .56)], tint(c, .7), 9, cap=False); glocke(k, [(.098, .588), (.095, .615)], band, 9, cap=False, m=mt(band)); glocke(k, [(.095, .612), (.07, .66), (0, .675)], c, 9)
def stirnband(k, c=T): kopf38(k); glocke(k, [(.0935, .56), (.0915, .585)], c, 9, cap=False, m=mt(c))
def lorbeer(k, c=GEL, haar=HA38): kopf38(k, haar); [k.add([(math.sin(a) * .088, .565, math.cos(a) * .088 - .01), (math.sin(a + .25) * .105, .6, math.cos(a + .25) * .105 - .01), (math.sin(a + .42) * .09, .585, math.cos(a + .42) * .09 - .01)], [(0, 1, 2), (2, 1, 0)], c, mt(c), jit=.04) for i in range(5) for q in (1, -1) for a in [q * (.35 + i * .5) - (.42 if q < 0 else 0)]]
def tuch38(k, c=WEIS): head(k, H38, HA38, hairs=True); glocke(k, [(.096, .55), (.1, .6), (.07, .645), (0, .655)], c, 8, m=mt(c)); nackentuch(k, c, .59, .2, .1, .14, .045, 6, .8)
# ---------- Schilde und Waffen ----------
def pelte(k, p, ry, r=.13, C=(T,), rand=BRO, n8=8, s=None):
    """Kleiner gewölbter Rundschild mit Stern"""
    rund(k, p, ry, r, C, rand, None, 10, .035, 1.12)
    with k.at(p, ry): stern8(k, r * .8, s or GEL, .014, .044, n8)
def sarisse(k, H, L=2.6, low=-.255, lean=.11):
    """Sarisse: Lanze aus Kornelkirschholz mit Eisenspitze, Bronzehülse in der Mitte und Erdsporn; steht aufrecht auf dem Sporn und ragt im Stoß weit vor das Glied"""
    b, a = schaft(k, H, L, low, HOL38, .0135, lean); klinge_(k, b, a, [(-.012, -.04), (.012, -.04), (.028, .04), (0, .17), (-.028, .04)], EIS, .014); q = lambda y: (H[0], H[1] + y, H[2] + y * lean); k.rod(BRO, q(1.02), q(1.18), .019, 5); k.rod(T, q(L + low - .2), q(L + low - .06), .02, 5, m='t'); k.rod(BRO, q(low - .0), q(low + .14), .02, 4, .8)
def dory(k, H, L=.98, s=1., c=EIS, low=-.25):
    b, a = schaft(k, H, L, low, HOL38, .0125); klinge_(k, b, a, [(-.012, -.02), (.012, -.02), (.028 * s, .05 * s), (0, .17 * s), (-.028 * s, .05 * s)], c, .013); k.cyl(BRO, (H[0], H[1] + low, H[2] + low * .1), .019, .07, 4)
def xyston(k, H, L=1.55, low=-.5):
    """Reiterlanze mit Spitze an beiden Enden"""
    b, a = schaft(k, H, L, low, HOL38, .0135, .1); klinge_(k, b, a, [(-.012, -.03), (.012, -.03), (.032, .05), (0, .2), (-.032, .05)], EIS, .014); k.cone(BRO, (H[0], H[1] + low + .01, H[2] + low * .1), .024, -.12, 4); k.add([(b[0], b[1] - .06, b[2]), (b[0], b[1] - .19, b[2] - .013), (b[0] - .004, b[1] - .13, b[2] - .2)], [(0, 1, 2), (2, 1, 0)], T, 't', jit=0)
def kopis(k, H, s=1.):
    """Kopis: nach vorn gekrümmte Hiebklinge, Griff als Vogelkopf"""
    with k.at(H, .65, s, .5): plate(k, [(-.012, .02), (.016, .02), (.02, .15), (.055, .28), (.05, .36), (.0, .43), (-.018, .3), (-.02, .15)], .016, EIS); k.box(GEL, (.004, .0, 0), (.07, .024, .03), b=0); k.rod(LED2, (0, -.07, 0), (0, .01, 0), .014, 4); k.box(GEL, (.016, -.09, 0), (.05, .028, .026), b=0)
def xiphos(k, H, L=.36): swordw(k, H, L, .04, 0xdfe4e9, GEL, .5)
def gastra(k, H):
    """Bauchgewehr (Gastraphetes): Schaft mit Schieber, Hornbogen, gebogene Bauchstütze"""
    with k.at((H[0] - .02, H[1] + .03, H[2])): k.box(HOL38, (0, -.02, .06), (.04, .045, .42), b=0); k.box(BRO, (0, .025, .12), (.018, .014, .32), b=0); k.tube(LED2, [(-.25, .02, .1), (-.14, .02, .21), (0, .02, .25), (.14, .02, .21), (.25, .02, .1)], [.012, .02, .024, .02, .012], 4); [k.rod(WEIS, (s * .25, .02, .1), (0, .035, .0), .004, 3) for s in (1, -1)]; k.tube(HOL38, [(-.08, -.0, -.17), (0, 0, -.145), (.08, 0, -.17)], .017, 4); k.rod(T, (0, .0, .175), (0, .0, .2), .036, 5, m='t'); k.cone(EIS, (0, .042, .27), .016, .06, 4, (PI / 2, 0, 0))
def standarte(k, H):
    """Feldzeichen: goldener Stern über purpurnem Querholz, Tuch in Spielerfarbe mit Stern"""
    x, y, z = mast_(k, H, 1.14, c=HOL38, knauf=None); [with_(k, (x, y + .07, z), lambda k: stern8(k, .13, GEL, .008, .03, 8), r) for r in (0, PI)]; k.cyl(GEL, (x, y - .05, z), .026, .03, 5)
    tuch(k, x, y - .1, z, .36, .42, 'gerade', T, lambda k: stern8(k, .11, GEL, .004, .012, 8), PURP); [k.cone(GEL, (x + q * .18, y - .5, z + .05), .02, -.07, 4) for q in (1, 0, -1)]
def heilstab(k, H):
    x, y, z = stab_(k, H, .64, c=HOL38); [k.add([(x + q * .008, y - .02, z), (x + q * .07, y + .06, z), (x + q * .03, y + .1, z)], [(0, 1, 2), (2, 1, 0)], GEL) for q in (1, -1)]; licht(k, (x, y + .04, z + .02), .052); k.cyl(T, (x, y - .12, z), .021, .06, 5, m='t')
def schale(k, H): lat(k, [(.02, -.03), (.055, .0), (.062, .02)], BRO, 7, (H[0], H[1] + .02, H[2] + .02), cap=0x7fc4a8)
def feuertopf(k, H): lat(k, [(.025, -.07), (.056, -.02), (.03, .025), (.036, .045)], [0xb0532e, T, 0xb0532e], 7, (H[0], H[1], H[2] + .05), cap=0x2a1c18); k.ball(0xffb04a, (H[0], H[1] + .06, H[2] + .05), (.022, .034, .022), 0, m='g')
def koecher(k, n=3, c=LED38): k.box(c, (.02, .2, -.115), (.075, .24, .055), (-.05, 0, -.3), b=0); k.box(T, (.02 - math.sin(-.3) * .13, .2 + .13 * .955, -.115), (.08, .05, .06), (-.05, 0, -.3), b=0, m='t'); [k.box(0xf7f2e6, (.075 + i * .02, .43 + (i % 2) * .015, -.125), (.013, .06, .013), (0, 0, -.3), b=0) for i in range(n)]
def hut_ruecken(k, c=FILZ): lat(k, [(.12, 0), (.05, .03), (0, .035)], c, 8, (0, .37, -.105), rx=-PI / 2 - .25)
# ---------- Reittier ----------
def flecken(k, P, c=0x5a3a1c): [k.add([(x + a * .017, y + b, z + d * .02) for a, b, d in ((-1, 0, -.6), (.2, 0, -1), (1, 0, .3), (-.2, 0, 1))], [(0, 3, 2, 1), (0, 1, 2, 3)], c, jit=0) for x, y, z in P]
def ross38(k, c=0x7a4a2c, mane=0x1f1612, art='kurz', c2=WEIS, zm=KRA, **kw):
    """Pferd mit Stehmähne; art kurz: Decke in Spielerfarbe · lang: Decke über Kruppe und Widerrist · leo: lange Decke, darauf Leopardenfell"""
    pferd(k, c, mane, maehne='kurz', **kw)
    if art == 'kurz': decke(k, [(-.22, .118), (.0, .12), (.15, .125)], .33, T, c2, None)
    else:
        decke(k, LANG, .25, T, c2, None); two(k, [(-.147, .25, -.331), (.147, .25, -.331), (.134, .489, -.331), (.062, .604, -.331), (-.062, .604, -.331), (-.134, .489, -.331)], [(0, 1, 2, 3, 4, 5)], T, 't')
        if art == 'leo': decke(k, [(-.2, .147, .618), (.0, .142, .614), (.14, .143, .616)], .39, 0xe0a24a, None, 0xe0a24a); flecken(k, [(x, .621, z) for x, z in ((.045, -.16), (-.04, -.1), (.05, .02), (-.05, .08))])
    zaum(k, zm, GEL); gurt(k, zm, GEL, 3); return SY
V38 = Volk(38, H38,
    bein={'*': lambda k: barfuss(k, H38, LED38, LED38), 'worker': lambda k: barfuss(k, H38, LED38), 'spear': lambda k: barfuss(k, H38, LED38, LED38), 'spear_1': lambda k: barfuss(k, H38, LED38, BRO), 'sword': lambda k: barfuss(k, H38, LED38, WEIS), 'sword_1': lambda k: barfuss(k, BRO, LED38), 'archer_1': lambda k: barfuss(k, H38, LED38, KRA), 'musk': lambda k: barfuss(k, H38, LED2, BLA), 'gren': lambda k: hose(k, KREM, LED38, 1.03), 'skirm': lambda k: barfuss(k, H38, LED38, KREM), 'gunner': lambda k: hose(k, KREM, LED38), 'healer': lambda k: barfuss(k, H38, WEIS)},
    arm={'*': a_(H38, zier=oberarm(T)), 'worker': a_(H38), 'worker_1': a_(T, zier=stulpe(WEIS)), 'scout': a_(T, zier=stulpe(LED38)), 'spear': a_(H38, zier=oberarm(T)), 'spear_1': a_(T, zier=stulpe(LED38)), 'sword': a_(H38, zier=oberarm(T)), 'sword_1': a_(T, zier=stulpe(BRO)), 'archer': a_(H38, zier=stulpe(LED38)), 'archer_1': a_(T, zier=stulpe(LED38)), 'xbow': a_(T, zier=stulpe(LED38)), 'healer': a_(WEIS, zier=stulpe(T)), 'banner': a_(T, zier=stulpe(GEL)), 'knight': a_(T, zier=stulpe(BRO)), 'rider': a_(H38, zier=oberarm(T)), 'rider_1': a_(T, zier=stulpe(LED38)), 'gunner': a_(KREM, None, 1.05, stulpe(LED38, 1.08)), 'musk': a_(T, zier=stulpe(WEIS)), 'skirm': a_(H38, zier=oberarm(T)), 'gren': a_(H38, None, 1.06, stulpe(LED38, 1.08)), 'keg': a_(H38, None, 1.08, oberarm(T, 1.08)), 'drag': a_(T, zier=stulpe(LED38))},
    rumpf={'*': lambda k: chiton(k), 'worker': lambda k: chiton(k, T, KREM, 1., LED38), 'worker_1': lambda k: (chiton(k, T, WEIS, 1., GEL, True), himation(k, WEIS, KRA)), 'scout': lambda k: chiton(k, T, KRA, .99, LED38), 'spear': lambda k: (chiton(k, T, WEIS, 1., LED38), strap(k, 1, LED38, .026)), 'spear_1': lambda k: leinen(k, T, WEIS, 1.03, WEIS), 'sword': lambda k: (chiton(k, T, KRA, 1.02, GEL), strap(k, 1, KRA, .026)), 'sword_1': lambda k: leinen(k, T, GEL, 1.06, WEIS, T, GEL, BRO),
           'archer': lambda k: chiton(k, T, KREM, .99, LED38), 'archer_1': lambda k: leinen(k, T, KREM, 1.01, KREM, T, LED38, None, False), 'xbow': lambda k: (leinen(k, T, WEIS, 1.02, KREM, T, LED38, None, False), tasche(k, LED38, -1)), 'healer': lambda k: (chiton(k, WEIS, T, 1.03, T, True), himation(k, T, GEL)), 'banner': lambda k: leinen(k, T, GEL, 1.05, WEIS, T, GEL, GEL, False), 'knight': lambda k: leinen(k, T, GEL, 1.06, WEIS, T, GEL, BRO), 'rider': lambda k: chiton(k, T, WEIS, 1., LED38), 'rider_1': lambda k: leinen(k, T, WEIS, 1.03, WEIS),
           'gunner': lambda k: (chiton(k, T, LED38, 1.03, LED38), schuerze(k, LED38, .12, .16, .1, .108)), 'musk': lambda k: (leinen(k, T, WEIS, 1.03, BLA, T, GEL, None, False), strap(k, 1, WEIS, .028, f=1.06), tasche(k, LED38, -1)), 'skirm': lambda k: (chiton(k, T, KREM, 1., LED38), strap(k, 1, KREM, .03)), 'gren': lambda k: (chiton(k, T, KRA, 1.06, LED38), strap(k, -1, LED38, .03), tasche(k, LED38, -1)), 'drag': lambda k: (chiton(k, T, WEIS, 1.02, GEL), strap(k, 1, WEIS, .028)), 'keg': lambda k: (chiton(k, T, LED38, 1.06, LED38), schuerze(k, LED38, .13, .16, .1, .112))},
    kopf={'*': lambda k: phryg(k), 'worker': lambda k: kausia(k, FILZ, KRA), 'worker_1': lambda k: tuch38(k, WEIS), 'scout': lambda k: petasos(k), 'spear': lambda k: pilos(k, BRO2, T), 'spear_1': lambda k: phryg(k, BRO, BLA), 'sword': lambda k: phryg(k, BRO2, T, None, None, True, .85), 'sword_1': lambda k: phryg(k, BRO, GEL, T, WEIS, True), 'archer': lambda k: stirnband(k, WEIS), 'archer_1': lambda k: kausia(k, T, WEIS), 'xbow': lambda k: pilos(k, BRO, T, WEIS), 'healer': lambda k: lorbeer(k, 0x86b050, 0xd8d2c6), 'banner': lambda k: lorbeer(k, GEL), 'knight': lambda k: boiot(k, BRO, T, None, True), 'rider': lambda k: petasos(k, FILZ, KRA), 'rider_1': lambda k: boiot(k, BRO2, WEIS),
          'gunner': lambda k: stirnband(k, KRA), 'musk': lambda k: kausia(k, FILZ, T, True, T), 'skirm': lambda k: kausia(k, T, WEIS), 'gren': lambda k: pilos(k, LED38, KRA), 'drag': lambda k: boiot(k, BRO2, T, None), 'keg': lambda k: stirnband(k, WEIS)},
    ruecken={'*': lambda k: None, 'worker_1': lambda k: zopf(k, HA38), 'scout': lambda k: chlamys(k, T, KRA, .27), 'archer': lambda k: koecher(k, 3), 'archer_1': lambda k: koecher(k, 4, BLA), 'xbow': lambda k: koecher(k, 2), 'spear': lambda k: hut_ruecken(k), 'sword_1': lambda k: chlamys(k, T, WEIS), 'banner': lambda k: chlamys(k, PURP, GEL, .3), 'knight': lambda k: chlamys(k, T, PURP, .27), 'rider': lambda k: chlamys(k, T, WEIS, .25), 'skirm': lambda k: ruecklast(k, KREM, (.14, .13, .05), .25), 'gunner': lambda k: ruecklast(k, LED38, (.13, .1, .05), .26), 'gren': lambda k: ruecklast(k, LED38, (.14, .13, .05), .24)},
    schild={'*': lambda k, p, ry: pelte(k, p, ry, .12), 'spear': lambda k, p, ry: pelte(k, p, -.36, .125, (T,), LED38, 6, WEIS), 'spear_1': lambda k, p, ry: pelte(k, p, -.36, .15), 'sword': lambda k, p, ry: pelte(k, p, -.36, .13, (T,), BRO2), 'sword_1': lambda k, p, ry: pelte(k, p, -.36, .16, (T,), GEL), 'rider': lambda k, p, ry: None, 'rider_1': lambda k, p, ry: pelte(k, p, ry, .115), 'knight': lambda k, p, ry: pelte(k, p, ry, .12, (T,), GEL)},
    speer={'*': dory, 'spear_1': lambda k, H: dory(k, H, 1.28, 1.2), 'rider': lambda k, H: dory(k, H, .92, .9), 'rider_1': lambda k, H: dory(k, H, 1.25, 1.1, EIS, -.36)}, klinge={'*': kopis, 'sword_1': lambda k, H: kopis(k, H, 1.15)}, lanze=xyston,
    bogen=dict(L=.31, wood=0x6a3a20, rec=True, tip=BRO), armbrust=gastra, signal=horn, stab=heilstab, linke={'healer': schale, '*': lambda k, H: None}, fahne=standarte, bombe=feuertopf,
    gewehr={'gunner': dict(L=.54, r=.019, lunte=True, stock=HOL38, metal=BRO2), 'musk': dict(L=.72, r=.015, lunte=True, stock=0x6a4024), 'skirm': dict(L=.8, r=.012, stock=HOL38), 'drag': dict(L=.46, r=.015, stock=0x6a4024)},
    fass=lambda k: (lat(k, [(.06, 0), (.125, .07), (.125, .16), (.07, .23), (.085, .25)], [0xb0532e, T, 0xb0532e, 0x8a3f24], 9, cap=0x2a1c18), funke(k, LUNTE)),
    ross={'*': ross38, 'scout': lambda k: ross38(k, 0xb98a58, 0x3a2a20, zm=LED38), 'rider': lambda k: ross38(k, 0x9a6238, 0x2a1a12), 'rider_1': lambda k: ross38(k, 0x3f2c22, 0x15100d, sock=0xeee4d0), 'knight': lambda k: ross38(k, 0x5a3422, 0x1a120e, 'lang', GEL, blesse=0xf2eadc), 'drag': lambda k: ross38(k, 0xc9b79a, 0x5a4a3a)},
    sitz={'*': (H38, LED38), 'rider_1': (H38, LED2), 'knight': (H38, BRO), 'drag': (KREM, LED2)})
G38 = globals()
# ====================================================================== eigene Einheit: Sarissenträger der Phalanx
def u_f38(k): sparsam(figur(Neu(V38, {'*': 'spear_1'}, speer=sarisse, schild=lambda k, p, ry: pelte(k, (p[0] - .015, p[1] + .04, p[2] - .015), -.34, .125, (T,), BRO), rumpf=lambda k: leinen(k, T, WEIS, 1.05, WEIS, T, GEL, BRO), kopf=lambda k: phryg(k, BRO, BLA, T), bein=lambda k: barfuss(k, BRO, LED38), arm=a_(T, zier=stulpe(WEIS))), 'spear'), G38)(k)
def g38(k): phryg(k, GEL, T, WEIS, T, True, 1.25)
ALL = {n: U(sparsam(figur(V38, r), G38)) for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f38{'_1' if r.endswith('_1') else ''}"]} | {'u_f38': U(u_f38)} | spaete(V38, g38, BRO, WEIS, G38)
