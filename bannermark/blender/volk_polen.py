# Trachten des Volkes 22 Polen-Litauen (siehe tracht.py): alle Rollen, dazu die eigene Einheit u_f22 (Flügelhusar), die Truppen der späten Zeit (Gardist, Repetierschütze, Kürassier),
# eigene Fassungen einzelner Truppen u_<einheit>_v22 (wie eigen.py) und die Spezialeinheiten u_sp22a_v22 (Haiduk) und u_sp22b_v22 (Lisowczyk, wie spezial.py).
# Frei nach der Geschichte (16.–17. Jahrhundert): Żupan mit Knopfreihe und breiter Schärpe, Pelzmütze mit Reiherfeder, Szyszak-Helm, Kettenhemd und Rundschild der Pancerni, aufrecht geschmiedete Sense,
# Säbel, Berdysch, Kürass mit Leopardenfell und hohe Bögen voller Federn am Rücken der Husaren.
from tracht import *
from schlank import schlank, perle
from late import repeater, BRASS
from eigen import Neu, NIX, beutel, horn_, guertelaxt, deckenrolle, brandkrug, flinte
import spaet as SP
H22, HA22 = 0xe8b890, 0x6a4526
WEI22, KRE22, PEL22, PEL22B, BRA22, BLA22, LED22, ROT22, GRU22, GRA22 = 0xf0e6d2, 0xd8c8a4, 0x5c4030, 0x8a6a4a, 0x9a7a54, 0x2f4672, 0x4a3222, 0x8e2430, 0x3f6f4f, 0x8f8a80
STA22, STA22B, HOL22 = 0xc2c8cf, 0x868d96, 0x8a5c34
# ---------- Rumpf ----------
def zupan(k, c=T, rock=None, w=1., schaerpe=GOLD, knopf=GOLD, saum=None, lang=True):
    """Langer Rock mit Knopfreihe, offener Vorderkante und breiter Schärpe mit hängendem Ende"""
    rock = rock or c; torso(k, c, mt(c), rock, mt(rock), schaerpe, w, lang); y0, r = (.055, .152) if lang else (.12, .13)
    knopf and buttons(k, 0, .275, 4, .0785 * w + .002, knopf, .036, .009, .008); two(k, [(-.012, .235, .098 * w), (.012, .235, .098 * w), (.022, y0, r * .83 * w), (-.022, y0, r * .83 * w)], [(0, 1, 2, 3)], saum or (tint(rock, .6) if rock != T else ROT22))
    two(k, [(-.07, .245, .086 * w), (-.035, .245, .092 * w), (-.04, .1, .124 * w), (-.085, .11, .114 * w)], [(0, 1, 2, 3)], schaerpe, mt(schaerpe))
def sukmana(k, c=KRE22, w=1., gurt=LED22, saum=T): torso(k, c, mt(c), c, mt(c), gurt, w, False, trim=saum if saum != T else None); saum == T and k.cyl(T, (0, .112, 0), .131 * w, .024, 8, .97, m='t', sq=.82); two(k, [(-.045, .41, .07 * w), (.045, .41, .07 * w), (0, .32, .082 * w)], [(0, 1, 2)], WEI22)
def kette22(k, w=1.05, c=GRA22): ringe(k, c, tint(c, .8), 3, w); lat(k, [(.112 * w, .2), (.132 * w, .125)], c, 8, s=(1, 1, .8), cap=False)
def kuerass(k, w=1.06, c=STA22):
    """Husarenkürass: Brustplatte mit Grat, Messingrand und Folgen am Bauch, Schulterstücke"""
    lat(k, [(.112 * w, .215), (.104 * w, .25), (.113 * w, .33), (.108 * w, .375), (.06, .418)], [tint(c, .85), c, c, tint(c, 1.06)], 8, ph=PI / 8, s=(1, 1, .84), cap=False); lat(k, [(.108 * w, .243), (.106 * w, .256)], GOLD, 8, ph=PI / 8, s=(1, 1, .84), cap=False)
    k.box(GOLD, (0, .335, .092 * w), (.03, .008, .008), b=0); k.box(GOLD, (0, .32, .092 * w), (.008, .038, .008), b=0); schulter(k, c, (.064, .046, .072), w); [k.cyl(GOLD, (s * SX * 1.05 * w, .385, 0), .062, .008, 6, 1, m='v') for s in (1, -1)]
def leopard(k, w=1., n=6):
    """Leopardenfell quer über Schulter und Rücken, vorn verknotet"""
    F, D = 0xd9a24a, 0x3a2618; V = [(.1, .43, .055), (.0, .4, .1), (-.09, .26, .105), (-.13, .2, .03), (.13, .43, -.03), (.12, .4, -.1), (.02, .33, -.135), (-.11, .22, -.12), (.09, .2, -.15), (-.05, .1, -.165)]; V = [(x * w, y, z * w) for x, y, z in V]
    two(k, V, [(0, 4, 5), (0, 5, 6, 1), (6, 5, 8), (7, 6, 8, 9)], F); two(k, [V[0], V[1], (V[1][0] - .02, V[1][1] - .055, V[1][2] + .004), (V[0][0] - .06, V[0][1] - .075, V[0][2] + .045)], [(0, 1, 2, 3)], F)
    for x, y, z in ((.09, .32, -.133), (.03, .28, -.15), (-.04, .22, -.152), (.05, .2, -.162), (-.03, .15, -.168), (.105, .39, -.105))[:n]: two(k, [(x - .012, y, z - .006), (x, y - .014, z - .006), (x + .012, y, z - .006), (x, y + .014, z - .006)], [(0, 1, 2, 3)], D)
    k.ball(GOLD, (.02, .375, .105), .018, 0)
def pelzkragen(k, c=PEL22, r=.145): kragen(k, c, r, .355, .44, 8)
# ---------- Kopf ----------
def kopf22(k, bart_=True, c=HA22):
    """Kopf mit hängendem Schnurrbart"""
    head(k, H22, c, hairs=False); k.ball(c, (0, .5, -.032), (.082, .058, .06), 0, 0, (0, 0, 0)); bart_ and two(k, [(-.052, .468, .076), (-.03, .492, .09), (0, .494, .093), (.03, .492, .09), (.052, .468, .076), (.022, .48, .092), (-.022, .48, .092)], [(0, 1, 6), (1, 2, 6), (2, 5, 6), (2, 3, 5), (3, 4, 5)], tint(c, .8))
def pelzmuetze(k, c=T, pelz=PEL22, h=.64, feder_=None, bart_=True, haar=HA22):
    """Kolpak: Pelzrand, weiche Haube, auf Wunsch Reiherfeder mit Agraffe"""
    kopf22(k, bart_, haar); glocke(k, [(.1, .545), (.115, .565), (.115, .6), (.1, .612)], pelz, 8, cap=False, jit=.09); glocke(k, [(.097, .605), (.084, h), (.03, h + .03), (0, h + .032)], c, 8); feder_ and (k.ball(GOLD, (.05, .6, .1), .018, 0), two(k, [(.05, .6, .1), (.075, .7, .07), (.085, .79, .0), (.05, .72, .06)], [(0, 1, 2, 3)], feder_, mt(feder_)))
def filzhut(k, c=BRA22, band=T): kopf22(k); krempe(k, .555, .145, c, band, .075, .09, None, 9, -.012)
def kopftuch(k, c=T): head(k, H22, 0xc98a4a, hairs=False); glocke(k, [(.094, .5), (.1, .56), (.08, .615), (0, .635)], c, 8); two(k, [(-.05, .52, -.09), (.05, .52, -.09), (0, .4, -.14)], [(0, 1, 2)], c, mt(c))
def szyszak(k, c=STA22, busch_=None, wangen=True, rand=GOLD):
    """Husarenhelm: gerippte Glocke, Nasenschiene, Wangenklappen, geschobener Nackenschirm"""
    kopf22(k); glocke(k, [(.102, .545), (.102, .59), (.08, .645), (.03, .685), (0, .69)], c, 8); lat(k, [(.104, .55), (.104, .566)], rand, 8, (0, 0, -.004), PI / 8, cap=False, m=mt(rand)); k.ball(GOLD, (0, .695, -.004), .018, 0); two(k, [(-.05, .562, .092), (.05, .562, .092), (.035, .556, .14), (-.035, .556, .14)], [(0, 1, 2, 3)], c); k.box(GOLD, (0, .485, .108), (.012, .1, .008), b=0)
    if wangen: [two(k, [(q * .098, .55, .035), (q * .1, .55, -.02), (q * .086, .455, .02), (q * .078, .455, .045)], [(0, 1, 2, 3)], c) for q in (1, -1)]
    two(k, [(-.085, .55, -.06), (.085, .55, -.06), (.1, .46, -.12), (-.1, .46, -.12)], [(0, 1, 2, 3)], tint(c, .9)); busch_ and busch(k, (0, .68, -.01), .15, .045, busch_)
def misiurka(k, c=GRA22, rand=T):
    """Kettenhaube der Pancerni: flache Eisenkappe, Ringgeflecht bis auf die Schultern"""
    kopf22(k); glocke(k, [(.099, .55), (.094, .6), (.06, .632), (0, .642)], STA22, 8); lat(k, [(.102, .55), (.102, .572)], rand, 8, (0, 0, -.004), PI / 8, cap=False, m=mt(rand)); nackentuch(k, c, .555, .15, .099, .135, .03, 6, .8); k.cone(STA22, (0, .635, -.004), .016, .06, 5)
def eisenhut(k, c=STA22B, band=T): kopf22(k); krempe(k, .55, .15, c, band, .075, .096, None, 10, -.014)
# ---------- Schilde und Waffen ----------
def rundschild22(k, p, ry, r=.13, C=(T, WEI22), kleid=ROT22): rund(k, p, ry, r, C, GOLD, STA22, 10, .03)
def bauernschild(k, p, ry): rund(k, p, ry, .115, (0x9a6a3c, 0x865731), STA22B, STA22B, 9, .015); k.st.append(k.st[-1] @ Matrix.Translation(p) @ Matrix.Rotation(ry, 4, 'Y')); two(k, [(-.03, -.1, .014), (.03, -.1, .014), (.03, .1, .014), (-.03, .1, .014)], [(0, 1, 2, 3)], T, 't'); k.st.pop()
def husarenschild(k, p, ry, C=(T,)): form(k, p, ry, [(-.1, .12), (-.1, -.08), (0, -.16), (.1, -.1), (.1, .2)], C[0], GOLD, 1.08, .03); k.st.append(k.st[-1] @ Matrix.Translation(p) @ Matrix.Rotation(ry, 4, 'Y')); zeichen(k, [(-.05, .0), (0, -.06), (.05, .02), (0, .07)], WEI22, .032); k.st.pop()
def kosa(k, H, L=.86, s=1.):
    """Kriegssense: Blatt aufrecht in Verlängerung des Schafts, Rücken gebogen"""
    b, a = schaft(k, H, L, -.25, HOL22, .0135); klinge_(k, b, a, [(-.012, -.05), (.018, -.05), (.036 * s, .06 * s), (.03 * s, .2 * s), (-.02 * s, .34 * s), (.0, .18 * s), (-.006, .05 * s)], 0xdce1e6, .013); k.cyl(STA22B, (b[0], b[1] - .05, b[2] - .005), .02, .05, 5); k.cyl(T, (b[0], b[1] - .11, b[2] - .011), .019, .045, 5, m='t')
def szabla(k, H, L=1.):
    """Säbel mit gebogener Klinge und Parierstange"""
    with k.at(H, 0, L, .5), k.at((0, 0, 0), -PI / 2 + .25): k.rod(0x2a1d16, (0, -.05, 0), (-.006, .04, 0), .0145, 4); k.box(GOLD, (0, .04, 0), (.1, .015, .02), b=0); k.rod(GOLD, (.045, .04, 0), (.012, -.05, 0), .006, 3); plate(k, [(-.022, .055), (.02, .055), (.032, .22), (.012, .36), (-.05, .48), (-.03, .34), (-.012, .2)], .013, 0xe3e8ec)
def berdysch(k, H, L=.62, low=-.3, s=1.):
    """Berdysch: langes Halbmondblatt, unten am Schaft verankert"""
    b, a = schaft(k, H, L, low, HOL22, .0145); klinge_(k, b, a, [(-.014, -.02), (.02, -.02), (.024, -.13 * s), (.0, -.2 * s), (.075 * s, -.16 * s), (.115 * s, -.03 * s), (.095 * s, .1 * s), (.035 * s, .22 * s), (.045 * s, .08 * s), (.02, .02), (-.014, .015)], 0xd9dee4, .016)
def lanze22(k, H, L=1.05, wimp=T): spearw(k, H, L, -.27, STL, .013, HOL22, 1.05); x, y, z = H[0], H[1] - .27 + L, H[2] + (L - .27) * .1; schwalbe(k, (x, y - .05, z), .26, .11, wimp)
def schwalbe(k, p, w, h, c=T, c2=None):
    """Zweizipfliger Wimpel, weht nach hinten (−z); c2 = untere Hälfte"""
    x, y, z = p; m = (x - .012, y - h * .5, z - w * .55); c2 = c2 or c
    two(k, [(x, y, z), (x, y - h * .5, z), m, (x - .03, y - h * .06, z - w)], [(0, 1, 2, 3)], c, mt(c)); two(k, [(x, y - h * .5, z), (x, y - h, z), (x - .03, y - h * .94, z - w), m], [(0, 1, 2, 3)], c2, mt(c2))
def kopia(k, H, L=1.72, low=-.42):
    """Husarenlanze (Kopia): sehr lang, hohl gearbeitet, Kugel als Handschutz, zweizipfliger Wimpel in Spielerfarbe und Weiß"""
    g = lambda t: (H[0], H[1] + low + L * t, H[2] + (low + L * t) * .1); k.rod(ROT22, g(0), g(.22), .015, 5); k.ball(GOLD, g(.27), .032, 0); k.rod(WEI22, g(.24), g(.55), .02, 5, .8); k.rod(ROT22, g(.55), g(1), .016, 5, .7); [k.rod(GOLD, g(t), g(t + .015), .0205, 5) for t in (.4, .55)]; b = g(1); k.cone(STL, b, .022, .13, 4, (.1, 0, 0)); schwalbe(k, (b[0], b[1] - .03, b[2] - .003), .46, .17, T, WEI22)
def fluegel(k, n=8, h=.86, s=1., C=(0xf6f1e4, 0xf6f1e4, T), spitze=True):
    """Zwei hohe Holzbögen am Rücken, oben nach vorn geneigt, dicht mit Federn besetzt"""
    for e in (1, -1):
        P = [(e * .062, .17, -.125), (e * .075, .4, -.165), (e * .088, .64, -.18), (e * .096, .82, -.135), (e * .098, .8 + .17 * s, -.03)]; P = [(x, .17 + (y - .17) * h / .86, z) for x, y, z in P]; k.tube(ROT22, P, [.013, .013, .012, .011, .008], 4); W = [V3(q) for q in P]
        for i in range(n):
            t = .55 + i / (n - 1) * 3.4; j = min(3, int(t)); a = W[j].lerp(W[j + 1], t - j); d = (W[j + 1] - W[j]).normalized(); q = V3((e * 1.05, 0, -1)); q = (q - d * q.dot(d)).normalized(); l = .155 * s * (1 - .25 * abs(i / (n - 1) - .55)); c = C[i % len(C)]; b = d * .043
            two(k, [tuple(a - b * .55), tuple(a + b * .55), tuple(a + q * l * .75 + b * .95 + d * .02), tuple(a + q * l + d * .015), tuple(a + q * l * .75 - b * .7)], [(0, 1, 2, 3, 4)], c, mt(c)); two(k, [tuple(a + q * l * .72 + b * .8 + V3((e * .002, 0, .002))), tuple(a + q * l + d * .015 + V3((e * .002, 0, .002))), tuple(a + q * l * .72 - b * .55 + V3((e * .002, 0, .002)))], [(0, 1, 2)], 0x3a2c24) if spitze and c != T else None
        k.box(LED22, (e * .055, .22, -.115), (.03, .05, .03), b=0)
def adler22(k, c=0xf7f2e6, s=1.):
    """Weißer Adler als flaches Fahnenbild"""
    for P in ([(-.02, .02), (-.035, -.05), (0, -.11), (.035, -.05), (.02, .02), (.012, .075), (-.02, .085), (-.03, .07), (-.01, .055)], [(.018, .03), (.045, .075), (.105, .09), (.1, .04), (.085, -.02), (.06, -.045), (.03, -.03)], [(-.018, .03), (-.03, -.03), (-.06, -.045), (-.085, -.02), (-.1, .04), (-.105, .09), (-.045, .075)]): zeichen(k, [(x * s, y * s) for x, y in P], c)
def fahne22(k, H): x, y, z = mast_(k, H, 1.18, c=HOL22); tuch(k, x, y - .06, z, .44, .42, 'schwalbe', T, lambda k: adler22(k, s=1.25), GOLD)
def stab22(k, H): x, y, z = stab_(k, H, .62, c=HOL22); licht(k, (x, y + .05, z)); k.cyl(GOLD, (x, y - .03, z), .03, .025, 6); [k.cyl(c, (x, y - .09 - i * .03, z), .02, .028, 5, m=mt(c)) for i, c in enumerate((T, WEI22))]
def flasche22(k, H): lat(k, [(.03, -.07), (.036, -.01), (.014, .02), (.018, .05)], [GRU22, GRU22, WEI22], 6, (H[0], H[1], H[2] + .04), cap=LED22)
def topf22(k, H): lat(k, [(.03, -.065), (.06, -.02), (.045, .03)], [0x5a5f66, T], 7, (H[0], H[1], H[2] + .05), cap=0x3a3f47); k.rod(ROPE, (H[0], H[1] + .03, H[2] + .05), (H[0] + .01, H[1] + .065, H[2] + .045), .008, 3); k.ball(0xffb04a, (H[0] + .012, H[1] + .072, H[2] + .045), .02, 0, m='g')
# ---------- Reittier ----------
def ross22(k, c=0x8a5a34, mane=0x2a1d16, lang=False, zier=GOLD, **kw):
    """Pferd mit breiter Schabracke, Zaumzeug mit Buntmetall und Brustriemen mit Quasten"""
    pferd(k, c, mane, maehne=kw.pop('maehne', 'lang'), **kw); decke(k, LANG if lang else [(-.22, .11), (.12, .12)], .24 if lang else .31, T, zier, None); zaum(k, ROT22, zier); gurt(k, ROT22, zier, 3 if not lang else 5); return SY
V22 = Volk(22, H22,
    bein={'*': lambda k: bootlegs(k, ROT22, LED22), 'worker': lambda k: hose(k, WEI22, LED22), 'worker_1': lambda k: hose(k, T, LED22), 'spear': lambda k: hose(k, WEI22, LED22), 'spear_1': lambda k: hose(k, WEI22, LED22), 'sword': lambda k: bootlegs(k, BLA22, LED22), 'sword_1': lambda k: bootlegs(k, ROT22, 0xc9a23a), 'archer': lambda k: hose(k, KRE22, LED22), 'xbow': lambda k: hose(k, BRA22, LED22),
          'healer': lambda k: hose(k, 0x4a4038, LED22), 'gunner': lambda k: hose(k, KRE22, LED22), 'musk': lambda k: bootlegs(k, WEI22, LED22), 'skirm': lambda k: hose(k, GRU22, LED22), 'gren': lambda k: bootlegs(k, BLA22, LED22), 'keg': lambda k: hose(k, BRA22, LED22)},
    arm={'*': a_(T), 'worker': a_(WEI22), 'worker_1': a_(WEI22, zier=stulpe(T)), 'scout': a_(GRU22), 'spear': a_(KRE22, zier=stulpe(T)), 'spear_1': a_(KRE22, zier=stulpe(STA22B)), 'sword': a_(T, zier=stulpe(GOLD)), 'sword_1': a_(T, STA22, 1.05, stulpe(STA22, 1.1, .3, .75)), 'archer': a_(KRE22, zier=stulpe(LED22)), 'archer_1': a_(T, zier=stulpe(LED22)), 'xbow': a_(BRA22),
         'healer': a_(0x4a4038, zier=stulpe(WEI22)), 'banner': a_(ROT22, zier=stulpe(GOLD)), 'knight': a_(GRA22, zier=stulpe(STA22, 1.1, .3, .75)), 'rider': a_(BLA22, zier=stulpe(GOLD)), 'rider_1': a_(T, zier=stulpe(GOLD)), 'gunner': a_(KRE22), 'musk': a_(T, zier=stulpe(WEI22)), 'skirm': a_(GRU22), 'gren': a_(T, None, 1.08, stulpe(LED22, 1.08)), 'keg': a_(BRA22, None, 1.08), 'drag': a_(T, zier=stulpe(WEI22))},
    rumpf={'*': lambda k: zupan(k), 'worker': lambda k: (sukmana(k, WEI22, 1., ROT22), two(k, [(-.07, .4, .076), (.07, .4, .076), (.075, .25, .084), (-.075, .25, .084)], [(0, 1, 2, 3)], T, 't')), 'worker_1': lambda k: (torso(k, WEI22, 'v', T, 't', ROT22, 1., True), k.cyl(ROT22, (0, .26, 0), .101, .09, 8, 1., sq=.78), schuerze(k, WEI22, .12, .16, .07, .13)),
           'scout': lambda k: (zupan(k, GRU22, T, 1., LED22, GOLD, None, False), strap(k, 1, LED22, .02)), 'spear': lambda k: sukmana(k, KRE22, 1.03), 'spear_1': lambda k: (sukmana(k, KRE22, 1.05), kette22(k, 1.04)), 'sword': lambda k: zupan(k, T, T, 1.04, GOLD, GOLD, None, False), 'sword_1': lambda k: (zupan(k, T, T, 1.05, GOLD, None, None, False), kuerass(k, 1.05)),
           'archer': lambda k: (sukmana(k, KRE22, 1.), strap(k, 1, LED22, .022)), 'archer_1': lambda k: (zupan(k, T, T, 1., WEI22, GOLD, None, False), strap(k, 1, LED22, .022)), 'xbow': lambda k: sukmana(k, BRA22, 1.02), 'healer': lambda k: (torso(k, 0x4a4038, 'v', 0x4a4038, 'v', ROPE, 1.03, True), kragen(k, 0x4a4038, .135, .36, .44, 8, T)), 'banner': lambda k: (zupan(k, ROT22, T, 1.04, GOLD), pelzkragen(k, PEL22)),
           'knight': lambda k: (zupan(k, T, T, 1.05, ROT22, None, None, False), kette22(k, 1.07)), 'rider': lambda k: zupan(k, BLA22, T, 1., ROT22, GOLD, None, False), 'rider_1': lambda k: (zupan(k, T, T, 1.03, ROT22, GOLD, None, False), pelzkragen(k, PEL22B)), 'gunner': lambda k: (sukmana(k, KRE22, 1.03), strap(k, 1, LED22, .03)), 'musk': lambda k: (zupan(k, T, T, 1.03, WEI22, WEI22, None, False), strap(k, 1, LED22, .03)),
           'skirm': lambda k: (zupan(k, GRU22, GRU22, 1., LED22, None, T, False), strap(k, 1, T, .034)), 'gren': lambda k: (zupan(k, T, T, 1.07, WEI22, GOLD, None, False), strap(k, -1, LED22, .03), tasche(k, LED22, -1)), 'drag': lambda k: (zupan(k, T, WEI22, 1.02, LED22, GOLD, None, False), strap(k, 1, WEI22, .03)), 'keg': lambda k: (sukmana(k, BRA22, 1.06), k.box(LED22, (0, .1, .1), (.13, .2, .014), (-.1, 0, 0), b=0))},
    kopf={'*': lambda k: pelzmuetze(k), 'worker': lambda k: filzhut(k, STRAW), 'worker_1': lambda k: kopftuch(k, T), 'scout': lambda k: pelzmuetze(k, GRU22, PEL22, .64, WEI22), 'spear': lambda k: pelzmuetze(k, T, 0xb9a88c, .64), 'spear_1': lambda k: eisenhut(k), 'sword': lambda k: pelzmuetze(k, T, PEL22, .64, WEI22), 'sword_1': lambda k: szyszak(k),
          'archer': lambda k: pelzmuetze(k, BRA22, PEL22B, .63), 'archer_1': lambda k: pelzmuetze(k, T, PEL22, .66, T), 'xbow': lambda k: eisenhut(k, STA22B, T), 'healer': lambda k: (head(k, H22, 0xb9b2a6, 0xb9b2a6), glocke(k, [(.097, .55), (.099, .59), (.06, .625), (0, .632)], [T, 0x4a4038, 0x4a4038], 8)),
          'banner': lambda k: pelzmuetze(k, T, PEL22, .66, WEI22), 'knight': lambda k: misiurka(k), 'rider': lambda k: pelzmuetze(k, T, PEL22, .7), 'rider_1': lambda k: szyszak(k, STA22, T, False), 'gunner': lambda k: filzhut(k, BRA22, T), 'musk': lambda k: pelzmuetze(k, T, 0x2f2620, .66), 'skirm': lambda k: pelzmuetze(k, T, PEL22, .625), 'gren': lambda k: eisenhut(k, STA22B, T), 'drag': lambda k: filzhut(k, 0x3a3430, WEI22), 'keg': lambda k: (kopf22(k, True, 0x2a1d16), glocke(k, [(.096, .55), (.095, .6), (.05, .63), (0, .634)], [LED22, T, T], 8))},
    ruecken={'*': lambda k: None, 'worker_1': lambda k: zopf(k, 0xc98a4a), 'scout': lambda k: cape(k, BRA22, 'v', .24, .115, flare=1.5), 'sword_1': lambda k: cape(k, ROT22, 'v', .3, .13), 'sword': lambda k: saber(k, s=.95), 'archer': lambda k: quiver(k, 4), 'archer_1': lambda k: quiver(k, 5), 'xbow': lambda k: quiver(k), 'healer': lambda k: beutel(k, LED22, 1), 'rider_1': lambda k: cape(k, T, 't', .24, .12, flare=1.5), 'banner': lambda k: cape(k, T, 't', .28, .13),
             'gunner': lambda k: horn_(k), 'musk': lambda k: saber(k, s=.9), 'skirm': lambda k: (horn_(k), ruecklast(k, PEL22B, (.15, .13, .06), .25)), 'drag': lambda k: saber(k, s=.95), 'gren': lambda k: cape(k, BLA22, 'v', .22, .11)},
    schild={'*': lambda k, p, ry: rundschild22(k, p, ry, .1), 'spear': bauernschild, 'spear_1': lambda k, p, ry: husarenschild(k, p, ry), 'sword': lambda k, p, ry: rundschild22(k, p, ry, .13), 'sword_1': lambda k, p, ry: husarenschild(k, p, ry), 'knight': lambda k, p, ry: rundschild22(k, p, ry, .118, (T, WEI22, T, ROT22))},
    speer={'*': lanze22, 'spear': kosa, 'spear_1': lambda k, H: kosa(k, H, .98, 1.15), 'rider_1': lambda k, H: lanze22(k, H, 1.15, T)}, klinge={'*': szabla, 'sword_1': lambda k, H: szabla(k, H, 1.12)}, lanze=lambda k, H: lanze22(k, H, 1.28, T),
    bogen=dict(L=.29, wood=0x6a3a24, rec=True, tip=GOLD), armbrust=xbow, signal=horn, stab=stab22, linke={'healer': flasche22, '*': lambda k, H: None}, fahne=fahne22, bombe=topf22,
    gewehr={'gunner': dict(L=.56, r=.018, lunte=True, stock=0x6a4a2c), 'musk': dict(L=.66, r=.016, stock=0x6a4024, bay=True), 'skirm': dict(L=.78, r=.013, stock=0x7a4a28), 'drag': dict(L=.46, r=.015, stock=0x6a4024)},
    fass=lambda k: (lat(k, [(.1, 0), (.125, .07), (.125, .16), (.1, .23)], [HOL22, T, HOL22], 9, cap=0x5a3c24), lat(k, [(.128, .07), (.128, .085)], IRON, 9, cap=False), funke(k, LUNTE)),
    ross={'scout': lambda k: ross22(k, 0xb98a58, 0x5a4030), 'rider': lambda k: ross22(k, 0x8f8a84, 0x4a4642), 'rider_1': lambda k: ross22(k, 0x4a3024, 0x1c1512, sock=0xeee4d0), 'knight': lambda k: (ross22(k, 0xd9cfbe, 0x8a7a6a, True), rossstirn(k, STA22, None))[0], 'drag': lambda k: ross22(k, 0x7a4a2c)},
    sitz={'*': (ROT22, LED22), 'rider': (KRE22, LED22), 'scout': (GRU22, LED22), 'drag': (WEI22, LED22)})
# ====================================================================== eigene Einheit: Flügelhusar
VU22 = Neu(V22, None, rumpf=lambda k: (zupan(k, T, T, 1.06, GOLD, None, None, False), kuerass(k, 1.08), leopard(k, 1.1)), kopf=lambda k: (szyszak(k, STA22, None, True), SP.feder3(k, (WEI22, T), .16, .66, -.02, 2, .05)), arm=a_(ROT22, STA22, 1.06, stulpe(STA22, 1.14, .25, .8)), ruecken=lambda k: fluegel(k, 11, .9, 1.12), schild=None, lanze=kopia, sitz=(ROT22, 0xc9a23a),
           ross=lambda k: (pferd(k, 0x9a5a30, 0x2a1a12, sock=0xeee4d0, maehne='voll', blesse=0xeee4d0), decke(k, LANG, .23, T, GOLD, GOLD), brust(k, T, .3, .31, False), zaum(k, ROT22, GOLD), gurt(k, GOLD, ROT22, 5), busch(k, (0, .76, .34), .15, .04, T))[0])
def duenn(v, r, **feld): return U(schlank(v, r, globals(), {}, **feld))      # sparsame Teile, damit die Figur unter der Dreiecksgrenze bleibt (tools/features.mjs)
ALL = alle(V22) | {'u_f22': duenn(VU22, 'knight')} | {f'u_{r}_f22': duenn(V22, r) for r in ('scout', 'knight', 'healer', 'banner')}
# ====================================================================== späte Zeit (wie spaet.py)
def g22(k): kopf22(k); glocke(k, [(.099, .545), (.103, .6), (.1, .7), (0, .702)], [LED22, T, T], 8); k.box(T, (0, .7, -.004), (.215, .028, .215), (0, PI / 4, 0), b=0, m='t'); k.cyl(WEI22, (0, .6, -.004), .105, .014, 8); SP.schildchen(k, GOLD, .635, .036, .055, .108); k.box(0x1d1a1c, (0, .548, .1), (.12, .012, .055), (.35, 0, 0), b=0); two(k, [(.07, .72, .06), (.06, .84, .05), (.09, .9, .02), (.1, .8, .04)], [(0, 1, 2, 3)], WEI22)      # viereckige Tschapka
class Spaet22(SP.Spaet):
    """Wie spaet.Spaet mit eigener Mütze, Panzerfarbe und Riemen"""
    def __call__(s, feld, r, k, *a):
        u, v, c = s.u, s.v, WEI22
        if u == 'guard':
            if feld == 'kopf': return g22(k)
            if feld == 'ruecken': k.box(LEA2, (0, .24, -.125), (.15, .14, .07), b=0); return k.rod(T, (-.1, .41, -.125), (.1, .41, -.125), .038, 6, m='t')
            if feld == 'gewehr': return dict(v('gewehr', 'musk', k) or {}, bay=True)
        if u == 'rep':
            if feld == 'gewehr': return {}
            if feld == 'ruecken': return k.rod(mix(c, LEA, .5), (-.105, .42, -.12), (.105, .42, -.12), .042, 6), [k.cyl(LEA2, (q * .07, .42, -.12), .046, .016, 6, 1, (0, 0, PI / 2)) for q in (1, -1)]
        if u == 'cuir':
            if feld == 'lanze': return szabla(k, a[0], 1.25)
            if feld in ('schild', 'ruecken'): return None
        q = v(feld, {'guard': {'*': 'musk', 'kopf': 'musk'}, 'rep': {'*': 'skirm', 'kopf': 'drag', 'rumpf': 'drag', 'arm': 'drag'}, 'cuir': {'*': 'knight', 'kopf': 'sword_1', 'arm': 'sword_1', 'rumpf': 'sword'}}[u].get(feld) or {'guard': 'musk', 'rep': 'skirm', 'cuir': 'knight'}[u], k, *a)
        if feld == 'rumpf':
            if u == 'guard': strap(k, -1, c, .034, f=1.08, o=.006); k.ball(GOLD, (0, .318, .1), .02, 0); schulter(k, GOLD, (.058, .028, .062), 1.06)
            if u == 'rep': strap(k, -1, LEA, .048, f=1.05, o=.006); [k.box(BRASS, (x, y, .094), (.018, .034, .016), (0, 0, -.75), b=0) for x, y in ((.062, .378), (.036, .346), (.01, .314), (-.016, .282), (-.042, .25))]; tasche(k, LEA2, 1, .15)
            if u == 'cuir': kuerass(k, 1.07)
        if feld == 'kopf' and u == 'cuir': SP.schweif(k, T, .66)
        return q
ALL |= {f'u_{u}_f22': U(figur(Spaet22(V22, u), SP.BASIS[u][0])) for u in SP.BASIS}
# ====================================================================== eigene Fassungen einzelner Truppen (v22.glb)
def neu(einheit, rolle, von=None, **feld): ALL[f'u_{einheit}_v22'] = (duenn if einheit == 'cuir' else lambda v, r: U(figur(v, r)))(Neu(V22, von, **feld), rolle)
neu('musk', 'musk', {'arm': 'musk'}, rumpf=lambda k: (zupan(k, BLA22, T, 1.03, WEI22, None, None, False), [k.box(WEI22, (0, .28 + i * .034, .081), (.075 - i * .006, .009, .006), b=0) for i in range(4)], strap(k, 1, LED22, .03)), arm=a_(BLA22, zier=stulpe(T)), kopf=lambda k: pelzmuetze(k, T, 0x2f2620, .67, WEI22), flinte=flinte(GOLD, None, True), gewehr=dict(L=.72, r=.016, stock=0x5a3420), ruecken=lambda k: guertelaxt(k), rumpf_plus=lambda k: (horn_(k), beutel(k, LED22)))      # Wybraniec im blauen Rock, Beil am Gürtel
neu('guard', 'musk', {'arm': 'sword', 'bein': 'sword_1'}, rumpf=lambda k: (zupan(k, WEI22, T, 1.05, T, None, None, False), two(k, [(-.05, .41, .085), (.05, .41, .085), (.028, .25, .095), (-.028, .25, .095)], [(0, 1, 2, 3)], T, 't'), [k.ball(GOLD, (q * .045, y, .094), .009, 0) for q in (1, -1) for y in (.38, .33, .28)]), kopf=g22, gewehr=dict(L=.72, r=.017, stock=0x3a2a1e, bay=True), ruecken=lambda k: cape(k, T, 't', .32, .14), rumpf_plus=lambda k: schulter(k, GOLD, (.06, .026, .064), 1.05))      # Kronengardist
neu('skirm', 'skirm', None, rumpf=lambda k: (sukmana(k, 0x7a6a4a, 1.02), strap(k, 1, LED22, .026), [k.box(WEI22, (x, .335, .083), (.008, .04, .006), b=0) for x in (-.03, -.012, .006)]), arm=a_(0x7a6a4a, zier=stulpe(PEL22B)), kopf=lambda k: (pelzmuetze(k, PEL22B, PEL22, .63), k.tube(PEL22, [(.05, .6, -.08), (.09, .5, -.12), (.07, .41, -.13)], [.02, .026, .008], 4)), gewehr=dict(L=.84, r=.013, stock=0x7a4a28), rumpf_plus=lambda k: beutel(k, PEL22B))      # Strzelec aus den Wäldern: Fuchsschwanz an der Mütze
neu('gren', 'gren', None, bombe=lambda k, H: (brandkrug(k, H, 0x5a5f66, T, 1.15)), kopf=lambda k: eisenhut(k, STA22, WEI22), rumpf=lambda k: (zupan(k, T, LED22, 1.08, LED22, None, None, False), strap(k, -1, LED22, .034), [lat(k, [(.022, 0), (.034, .03), (.02, .055)], 0x5a5f66, 6, (x, .17, z), cap=0xc9b07a) for x, z in ((-.07, .1), (.0, .118), (.07, .1))]))
neu('cuir', 'knight', {'*': 'knight'}, rumpf=lambda k: (zupan(k, WEI22, T, 1.06, GOLD, None, None, False), kuerass(k, 1.08, 0xd2d7dc), leopard(k, 1.1, 2)), kopf=lambda k: (szyszak(k, STA22, None, True), SP.schweif(k, T, .66)), arm=a_(T, STA22, 1.06, stulpe(STA22, 1.12, .28, .8)), ruecken=lambda k: fluegel(k, 5, .5, .95, (0xf6f1e4, T), False), schild=None, lanze=lambda k, H: szabla(k, H, 1.28), ross=lambda k: (pferd(k, 0x3a2a22, 0x1c1512, sock=0xeee4d0, maehne='voll'), decke(k, LANG, .24, T, GOLD), zaum(k, ROT22, GOLD), gurt(k, ROT22, GOLD, 1))[0], sitz=(ROT22, 0xc9a23a))      # Towarzysz: Säbel, Fell und kurze Flügel am Sattelbogen
# ====================================================================== Spezialeinheiten
def berdysch_ruecken(k):
    """Berdysch quer über dem Rücken, bis die Muskete leer ist"""
    a, b = V3((-.13, .1, -.13)), V3((.13, .68, -.125)); k.rod(HOL22, tuple(a), tuple(b), .0145, 5); k.cyl(T, (0, .385, -.1275), .022, .06, 5, m='t', rot_=(0, 0, -.42)); d = (b - a).normalized(); q = V3((d.y, -d.x, 0)); P = [(.36, .0), (.33, .06), (.44, .115), (.56, .12), (.68, .055), (.6, .045), (.52, .0)]
    two(k, [tuple(a + d * u + q * v + V3((0, 0, -.012))) for u, v in P], [(0, 1, 2, 5, 6), (2, 3, 4, 5)], 0xd9dee4)
HAIDUK = dict(rumpf=lambda k: (zupan(k, T, T, 1.06, WEI22, None, ROT22, False), [(k.box(GOLD, (0, .275 + i * .036, .083), (.085 - i * .006, .009, .006), b=0), [k.ball(GOLD, (q * (.045 - i * .003), .279 + i * .036, .084), .0075, 0) for q in (1, -1)]) for i in range(4)], strap(k, 1, LED22, .028), [k.cyl(HOL22, (-.055 + i * .03, .262 + i * .03, .092), .011, .045, 5) for i in range(4)]),
    kopf=lambda k: (kopf22(k, True, 0x2a1d16), glocke(k, [(.101, .545), (.108, .6), (.09, .7), (.05, .73), (0, .735)], [PEL22, T, T], 8), two(k, [(.06, .72, 0), (.13, .66, -.02), (.15, .54, -.03), (.09, .6, -.02)], [(0, 1, 2, 3)], T, 't'), k.ball(GOLD, (0, .62, .104), .018, 0), two(k, [(0, .62, .1), (-.03, .74, .08), (0, .82, .05), (.03, .74, .08)], [(0, 1, 2, 3)], WEI22)),
    bein=lambda k: bootlegs(k, BLA22, 0xc9a23a), arm=a_(T, None, 1.04, stulpe(GOLD, 1.06)), gewehr=dict(L=.68, r=.017, stock=0x5a3420, lunte=True))
def muskete_ruecken(k): k.rod(0x5a3420, (.12, .1, -.13), (.02, .4, -.135), .024, 5, .8); k.rod(0x5a6068, (.03, .37, -.14), (-.13, .8, -.135), .015, 6); [k.cyl(GOLD, (.03 - .16 * t, .37 + .43 * t, -.1395), .02, .025, 5, rot_=(0, 0, .36)) for t in (.25, .7)]
ALL['u_sp22a_v22'] = U(figur(Neu(V22, None, **HAIDUK, ruecken=lambda k: (berdysch_ruecken(k), saber(k, s=.95), horn_(k))), 'musk'))
ALL['u_sp22a_v22_1'] = U(figur(Neu(V22, None, **HAIDUK, ruecken=lambda k: (muskete_ruecken(k), saber(k, s=.95), horn_(k)), speer=lambda k, H: berdysch(k, H, .8, -.27, 1.15), schild=NIX), 'spear'))      # im Nahkampf: Muskete auf dem Rücken, Berdysch in der Hand (js/pose.js)

def u_sp22b_v22(k):                                                     # Lisowczyk: leichter Reiter mit Reflexbogen, Säbel, Beutesack und Pelzmütze auf schnellem Falben; Haltung wie u_f15 (Bogen im Galopp)
    pferd(k, 0xcaa06a, 0x3a2a1e, sock=0x3a2a1e, maehne='kurz', dick=.95); decke(k, [(-.24, .11), (.13, .12)], .32, T, GOLD, ROT22); zaum(k, T, GOLD); gurt(k, LED22, T, 3); k.blob(0xb99a68, (-.15, .5, -.21), (.06, .085, .08), 0, .08); k.cyl(ROPE, (-.15, .56, -.21), .025, .018, 5); lat(k, [(.03, 0), (.045, .05), (.02, .1)], GOLD, 6, (.17, .42, -.2), cap=0xf2d27a)      # Beute: Sack und Goldkrug
    with k.at((0, SY, SZ_)): zupan(k, T, T, 1.02, BLA22, GOLD, None, False); pelzkragen(k, PEL22B, .14); pelzmuetze(k, T, PEL22, .7, WEI22); quiver(k, 6); k.cyl(LED22, (-.13, .2, .02), .042, .2, 6, 1.1, (.2, 0, .3)); saber(k, (-.13, .17, -.05), 1.); rlegs(k, BLA22, 0xc9a23a)
    G = lambda k, s, E, H: stulpe(GOLD, 1.06)(k, s, E, H); arms(k, lambda k: (bowR(k, T, 't', H22), G(k, 1, (.055, -.075, -.015), (-.035, -.05, .085))), lambda k: (bowL(k, T, 't', H22, .3, 0x6a3a24, True, GOLD), G(k, -1, (-.03, -.05, .08), (-.005, -.04, .19))), SY, SZ_)
ALL['u_sp22b_v22'] = U(u_sp22b_v22)
