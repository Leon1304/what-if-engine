# Neuer Bildstil: Truppen der Mexica (Volk 17) aus dem Baukasten stilkit.py: Steppwämser, Federanzüge, Adler- und Jaguarhelme, Federschilde mit Stufenmäander, Obsidianschwerter, geknotete Mäntel
#   Blender -b --factory-startup --python bannermark/blender/stilf_17.py [-- bild.png fern u_run_v17 …]      danach: node bannermark/tools/pack.mjs st17 sh17
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
from stilextra_seefahrer import kreis, feder_, reif_, zwei, haube_ as haube
from stilextra_antike import mager
S.GOLD = M_GOLD; ROTI, GELBI, WOLL, SCHW, ERD, ERD2, QUETZ, QUETZ2, TUERK, JAG, OBS, SEILG = 0xbf3527, 0xe3b13a, 0xf3ead8, 0x2e282c, 0x8a5a3c, 0x6a4430, 0x3f8f4e, 0x66ad58, 0x3fa39a, 0xd9a144, 0x2b2b35, 0xcdb37a
def feder(k, c, P, b=.02, d=.006, up=(0, 0, 1)):
    """Eine Feder durch drei Punkte; in der Fernfassung nur ein flaches Blatt"""
    a, m, e = P
    if not FEIN[0]:
        A, M, E_ = Vector(a), Vector(m), Vector(e); q_ = (E_ - A).cross(Vector(up)); q_ = q_.normalized() * b if q_.length > 1e-5 else Vector((b, 0, 0)); return zwei(k, [tuple(A), tuple(M + q_), tuple(E_), tuple(M - q_)], [(0, 1, 2, 3)], c, mt(c))
    rohr(k, c, [(*a, b * .4, d), (*m, b, d), (*e, b * .25, d * .6)], 6, 1, mt(c), (.8, 1.1), up=up)
def fleck(k, c, p, s, n):
    """Fellfleck, in der Fernfassung nur eine Raute auf der Fläche; n = Richtung nach außen"""
    if FEIN[0]: return kugel(k, c, p, s, 7)
    P, N = Vector(p), Vector(n).normalized(); A = N.cross(Vector((0, 1, 0))); A = A.normalized() if A.length > .1 else Vector((1, 0, 0)); B = A.cross(N); P = P + N * .012; r_ = max(s[0], s[2]) * 1.25; faces(k, [tuple(P + B * r_), tuple(P - A * r_), tuple(P - B * r_), tuple(P + A * r_)], [(3, 2, 1, 0)], [rgb(c)])
def maxtlatl(k, c=WOLL, saum=T):
    """Lendentuch mit langen Enden vorn und hinten"""
    rohr(k, c, [(0, .262, 0, .106, .09), (0, .292, 0, .106, .092)], 20, 1, mt(c)); schoss(k, c, .2, .118, .285, 5, .03)
    with wichtig(k): [(platte(k, c, [(-.04, -.075), (.04, -.075), (.034, .07), (-.034, .07)], .012, (0, .215, s * .112), (-.1 * s, 0 if s > 0 else PI, 0), m=mt(c)), platte(k, saum, [(-.044, -.022), (.044, -.022), (.042, .012), (-.042, .012)], .016, (0, .155, s * .12), (-.1 * s, 0 if s > 0 else PI, 0), m=mt(saum))) for s in (1, -1)]
def stepp(k, c=WOLL, saum=T, l=.2):
    """Ichcahuipilli: dicker gesteppter Baumwollpanzer"""
    steppwams(k, c, saum, l); [reif(k, saum, y, y + .012, 1.1, 1.13, m=mt(saum)) for y in (.335, .425)]
def anzug(k, c, c2=None, flecken=None):
    """Federanzug des Kriegers aus einem Stück, an Leib und Beinen gleich; flecken = Farbe der Jaguarflecken"""
    hemd(k, c, 1.1, 1.12, unten=.26, hals=True); schoss(k, c, .2, .125, .285, 0, 0); stiefelbeine(k, c, c)
    with wichtig(k): flecken and [fleck(k, flecken, (x, y, vorn_z(y) * s * math.sqrt(max(.1, 1 - (x / .125) ** 2)) * 1.02), (.017, .014, .008), (x * 2.2, 0, .1 * s)) for s in (1, -1) for x, y in ((-.06, .46), (.055, .44), (0, .4), (-.07, .36), (.07, .35), (.01, .32))]
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * HX, HIP, 0)), wichtig(k): flecken and [fleck(k, flecken, (s * x, y, z), (.011, .014, .013), (s * x, 0, z)) for x, y, z in ((.045, -.05, .025), (.02, -.1, .046), (.045, -.15, .01))]
def tilma(k, c=T, saum=WOLL, l=.36):
    """Mantel, auf der Schulter geknotet"""
    umhang(k, c, l, kragen=False); riemen(k, 1, c, .05)
    with wichtig(k): kugel(k, c, (-.085, .515, .05), (.032, .026, .03), 8, mt(c)); [feder(k, c, ((-.085, .5, .07), (-.085 + e * .03, .45, .1), (-.085 + e * .045, .41, .1)), .02) for e in (1, -1)]
def huipil(k, c=WOLL, saum=T):
    """Langes Frauengewand mit besticktem Ausschnitt"""
    rumpf(k, c, kragen=None, offen=False, rock=False, guertel=None); schoss(k, c, .03, .16, .29, 7, .04, saum, breit=.04); hemd(k, c, 1.12, 1.16, unten=.25, hals=False); reif(k, saum, .25, .275, 1.14, 1.18, m=mt(saum))
    with wichtig(k): platte(k, saum, [(-.045, .05), (.045, .05), (.032, -.05), (-.032, -.05)], .01, (0, .42, vorn_z(.42) + .016), (-.1, 0, 0), m=mt(saum)); platte(k, GELBI, [(-.02, .02), (.02, .02), (.02, -.02), (-.02, -.02)], .01, (0, .42, vorn_z(.42) + .024), (-.1, 0, 0))
def quetzal(k, C=(QUETZ, QUETZ2, T), n=9, l=.17, band=ROTI, art='krone'): federschmuck(k, C, n, art, l, band)
def stirn(k, c=ROTI, F=(), s=.16):
    """Stirnband, Federn stecken hinten im Haar"""
    with im_kopf(k): reifband(k, c, .114, .083, .02); [feder(k, f, ((-.02 + .03 * i, .13, -.06), (-.04 + .06 * i, .13 + s * .6, -.085), (-.05 + .08 * i, .13 + s, -.1)), .02, .006) for i, f in enumerate(F)]
def ohrp(k, c=TUERK):
    with im_kopf(k), wichtig(k): [scheibe(k, c, (s * .08, .07, .012), .021, .014, 0, s * 1.2) for s in (1, -1)]
def knoten(k, c=None):
    """Hoher Haarknoten der erfahrenen Krieger (Temillotl)"""
    c = c or HAAR[0]; haar(k, 'kurz')
    with im_kopf(k), wichtig(k): rohr(k, c, [(0, .17, -.015, .032, .032), (0, .21, -.018, .024, .024), (0, .25, -.02, .036, .034), (0, .268, -.02, .01, .01)], 9, 1); rohr(k, ROTI, [(0, .2, -.018, .03, .03), (0, .216, -.018, .03, .03)], 9, 1)
def adlerhelm(k, c=0x6d4a38, c2=WOLL):
    """Adlerkopf als Helm: das Gesicht sieht aus dem offenen Schnabel"""
    with im_kopf(k), wichtig(k):
        rohr(k, c2, [(0, .0, -.085, .07, .045), (0, .09, -.06, .096, .08), (0, .152, -.01, .096, .074), (0, .18, .045, .07, .05), (0, .18, .075, .05, .036)], 14, 2, 'v', (.85, 1.1), up=(0, 1, .4)); rohr(k, GELBI, [(0, .182, .07, .048, .036), (0, .18, .12, .034, .03), (0, .155, .16, .018, .02), (0, .118, .17, .003, .004)], 9, 2, 'v', (.85, 1.1), up=(0, 1, .4)); rohr(k, GELBI, [(-.07, .02, .03, .011, .012), (-.04, -.002, .085, .013, .012), (0, -.008, .108, .012, .01), (.04, -.002, .085, .013, .012), (.07, .02, .03, .011, .012)], 7, 1, up=(0, 1, 0))
        for s in (1, -1): kugel(k, GELBI, (s * .062, .175, .05), (.018, .019, .019), 8); kugel(k, 0x150e0a, (s * .071, .177, .058), (.011, .012, .012), 7); rohr(k, c, [(s * .05, .2, .075, .006, .006), (s * .078, .197, .03, .01, .01), (s * .08, .17, -.02, .004, .004)], 6, 1)
        [feder(k, f, ((x, .2, -.03), (x * 1.5, .255, -.07), (x * 1.9, .285 - abs(x) * .5, -.12)), .024, .007, (1, 0, 0) if 0 else (0, 0, 1)) for x, f in ((-.06, T), (-.03, c), (0, T), (.03, c), (.06, T))]
    n = q(9, 6); [feder(k, (c, c2)[i % 2], ((math.sin(a) * .09, .515, math.cos(a) * .07 - .01), (math.sin(a) * .14, .465, math.cos(a) * .11 - .01), (math.sin(a) * .155, .415, math.cos(a) * .125 - .01)), .034, .008, (math.sin(a), 0, math.cos(a))) for i, a in enumerate([.85 + (TAU - 1.7) * j / (n - 1) for j in range(n)])]
def fluegel(c=0x6d4a38, c2=WOLL):
    """Federreihe unter dem Oberarm"""
    def g(k, s):
        with wichtig(k): kugel(k, c, (s * .006, .01, 0), (.07, .05, .07), 9); [feder(k, (c, c2, c)[i % 3], ((s * .03, -.02 - .03 * i, -.035), (s * (.07 + .008 * i), -.09 - .035 * i, -.07), (s * (.08 + .012 * i), -.16 - .035 * i, -.085)), .032, .008, (s, 0, -.6)) for i in range(4)]
    return g
def jaguarhelm(k): tierkopf(k, 'jaguar', JAG)
def stufen(k, r, c=GELBI, c2=ROTI):
    """Stufenmäander (Xicalcoliuhqui) als Schildzeichen"""
    for e, f in ((1, c), (-1, c2)): faces(k, [(x * e * r, y * e * r, .008) for x, y in ((-.9, -.55), (.05, -.55), (.05, -.28), (-.25, -.28), (-.25, 0), (-.5, 0), (-.5, .28), (-.72, .28), (-.72, .6), (-.9, .6))][::1], [tuple(range(10))], [rgb(f)], mt(f))
def schildf(k, H, art='stufe', r=.135, c=T, c2=WOLL, F=(QUETZ, WOLL)):
    """Rundschild aus Federn mit hängendem Federsaum"""
    fm = dict(stufe=c, ringe=muster('ringe', c, c2, GELBI), zacken=muster('zacken', c, c2), halb=muster('halb', c, c2), sonne=muster('sonne', c, c2), mitte=muster('mitte', c, c2))[art]
    def m(k):
        with wichtig(k): art == 'stufe' and stufen(k, r * .74); [feder(k, F[i % len(F)], ((x * .9, -math.sqrt(max(0, r * r - x * x)) * .9, .0), (x * 1.05, -math.sqrt(max(0, r * r - x * x)) - r * .32, .006), (x * 1.1, -math.sqrt(max(0, r * r - x * x)) - r * .6, .01)), r * .17, .005) for i, x in enumerate([-r * .78 + r * 1.56 * j / 6 for j in range(7)])]
    schild(k, (-.045, H[1] + .01, H[2] + .05), 'rund', (r, r), farben=fm, rand=GELBI, wolb=.022, buckel=None, zeichen=m)
def obsz(k, L=.16, b=.045, c=HOLZ2, n=4):
    """Hölzernes Blatt, rundum mit Obsidian besetzt"""
    with wichtig(k): platte(k, c, [(0, L), (-b, L * .55), (-b * .8, .02), (b * .8, .02), (b, L * .55)], .02); [platte(k, OBS, [(-.008, -.016), (.02, -.013), (.02, .013), (-.008, .016)], .01, (s * b * .95, .03 + (L * .6) * i / (n - 1), 0), (0, 0, 0) if s > 0 else (0, PI, 0)) for s in (1, -1) for i in range(n)]; platte(k, OBS, [(-.02, -.012), (.02, -.012), (0, .045)], .012, (0, L, 0))
def tepoz(k, H, L=1.12, gross=1.):
    """Tepoztopilli: Speer mit breitem Holzblatt und Obsidianschneiden"""
    b = schaft(k, H, L, .32, HOLZ, .0145)
    with k.at(tuple(b), 0, gross, .1): obsz(k, .2, .05); dreh(k, T, [(.017, -.11), (.024, -.105), (.024, -.04), (.017, -.035)], 9, 't'); [feder(k, c, ((0, -.04, 0), (e * .035, -.09, 0), (e * .045, -.15, 0)), .016) for e, c in ((1, ROTI), (-1, QUETZ))]
def macua(k, H, L=.32, an=.55, c=HOLZ2): keule(k, H, L, 'macuahuitl', stiel=c, an=an)
def kugelkeule(k, H, L=.3):
    """Quauhololli: Keule mit runder Holzkugel"""
    with k.at(H, 0, 1, .5), wichtig(k): rohr(k, HOLZ, [(0, -.08, 0, .013, .013), (0, L, 0, .015, .015)], 8, 1, 'v', (.8, 1.1)); kugel(k, HOLZ2, (0, L + .035, 0), (.054, .054, .054), 10); rohr(k, T, [(0, L * .45, 0, .019, .019), (0, L * .45 + .07, 0, .019, .019)], 8, 1, 't')
def dornkeule(k, H, L=.34):
    """Huitzauhqui: Keule, die Kugel mit Obsidiandornen"""
    kugelkeule(k, H, L)
    with k.at(H, 0, 1, .5), wichtig(k): [dreh(k, OBS, [(.014, .045), (0, .082)], 4, p=(0, L + .035, 0), r=(a, b, 0)) for a, b in ((0, 0), (1.57, 0), (1.57, 1.57), (1.57, 3.14), (1.57, 4.71), (.8, .8), (.8, 3.9))]
def atlatl(k, H):
    """Speerschleuder mit aufgelegtem Pfeil"""
    x, y, z = H
    with wichtig(k): rohr(k, HOLZ2, [(x, y + .06, z + .0, .013, .016), (x, y - .1, z - .02, .012, .018), (x, y - .24, z - .045, .01, .014), (x, y - .25, z - .01, .004, .004)], 7, 1); rohr(k, HOLZ, [(x + .018, y - .24, z - .02, .007, .007), (x + .018, y + .36, z + .07, .007, .007)], 6, 1); platte(k, OBS, [(-.02, 0), (.02, 0), (0, .075)], .01, (x + .018, y + .355, z + .07), (.15, 0, 0)); [feder(k, c, ((x + .018, y - .2, z - .01), (x + .018 + e * .025, y - .16, z - .005), (x + .018 + e * .02, y - .1, z + .0)), .014, .004, (0, 0, 1)) for e, c in ((1, T), (-1, WOLL))]
def pfeilbund(k, H):
    """Ersatzpfeile in der linken Hand"""
    x, y, z = H
    with wichtig(k): [(rohr(k, HOLZ, [(x + e * .014, y - .2, z + .01 * e, .006, .006), (x + e * .035, y + .27, z + .02 + .01 * e, .006, .006)], 5, 1), platte(k, OBS, [(-.014, 0), (.014, 0), (0, .05)], .009, (x + e * .035, y + .27, z + .02 + .01 * e))) for e in (-1, 0, 1)]
def glutkorb(k, H):
    """Brennende Harzkugel in der Schlinge"""
    x, y, z = H
    with wichtig(k): kugel(k, 0x6b4a2c, (x, y + .02, z + .005), (.045, .042, .045), 9); [strang(k, SEILG, [(x - .046, y + .02, z + .005), (x, y + .02 + e * .03, z + .05), (x + .046, y + .02, z + .005)], .006) for e in (1, -1)]; flamme(k, (x, y + .05, z + .005), 1.)
def nackte(h, **kw): return dict(dict(c=h, haut=h, schiene=ROTI), **kw)
def im_anzug(h, c, **kw): return dict(dict(c=c, auf=c, haut=c, hand=h, schiene=None), **kw)
def bema(k, c=SCHW, y=.07, b=.036):
    """Streifen Gesichtsbemalung"""
    with im_kopf(k), wichtig(k): [platte(k, c, [(-b * .6, -.006), (b * .6, -.006), (b * .6, .006), (-b * .6, .006)], .004, (s * .044, y, .069), (0, s * .55, 0)) for s in (1, -1)]
def beine_m(k, h, reif=ROTI): barfuss(k, h, None, reif, 0xa97a4a)
def rueckfahne(k, x, c, c2, neig=.12, h=.34, y=.52):
    """Papierfahne auf dem Rücken, oben ein Federbusch"""
    with k.at((x, y - .18, -.13), 0, 1, -.06), wichtig(k):
        X = lambda t: x * neig * 5 * t; rohr(k, HOLZ2, [(0, 0, 0, .01, .01), (X(h + .2), h + .2, 0, .009, .009)], 6, 1)
        for i in range(4): a, b = .17 + h * i / 4, .17 + h * (i + 1) / 4; zwei(k, [(X(a) - .055, a, .012), (X(a) + .055, a, .012), (X(b) + .055, b, .012), (X(b) - .055, b, .012)], [(0, 1, 2, 3)], (c, c2)[i % 2], mt((c, c2)[i % 2]))
        [feder(k, f, ((X(h + .18), h + .18, 0), (X(h + .2) + e * .04, h + .24, 0), (X(h + .2) + e * .075, h + .27 - abs(e) * .02, 0)), .018) for e, f in ((-1, QUETZ), (0, GELBI), (1, QUETZ))]
# ---------- Fußvolk ----------
def speer_(k, stufe=0):
    """Tepoztopilli-Träger: bloße Brust und Lendentuch; aufgewertet Steppwams, Haarknoten, Mäanderschild"""
    h = HAUT_BRAUN if not stufe else HAUT_ROTBRAUN; nackt(k, h)
    if stufe: stepp(k, WOLL, T); quast(k)
    else: maxtlatl(k, WOLL, T); perlenkragen(k, (TUERK, GELBI, ROTI)); riemen(k, 1, T, .05)
    beine_m(k, h, ROTI if not stufe else GELBI); kopf(k, h, None, None, haare=False); (haar(k, 'lang'), stirn(k, ROTI, (WOLL,))) if not stufe else (knoten(k), stirn(k, T, (QUETZ, ROTI)), ohrp(k)); arme(k, 'steht', lambda k, H: tepoz(k, H, 1.1 if not stufe else 1.16, 1. if not stufe else 1.15), lambda k, H: schildf(k, H, 'mitte' if not stufe else 'stufe', .12 if not stufe else .14), **nackte(h, schiene=ROTI if not stufe else WOLL))
def quast(k):
    with wichtig(k): [feder(k, c, ((x, .44, .1), (x * 1.1, .4, .118), (x * 1.2, .365, .12)), .016) for x, c in ((-.04, ROTI), (0, GELBI), (.04, ROTI))]
def keuler(k, stufe=0):
    """Keulenkämpfer: gesteppter Rock, kegelige Huaxteken-Mütze; aufgewertet gesternter Nachtanzug und Dornkeule"""
    h = HAUT_ROTBRAUN if not stufe else HAUT_BRAUN; nackt(k, h)
    if not stufe: stepp(k, 0xd9c08c, ROTI, .19); beine_m(k, h)
    else: anzug(k, 0x3a3550, None, WOLL); maxtlatl(k, WOLL, ROTI); perlenkragen(k, (ROTI, WOLL, T))
    kopf(k, h, None, None, haare=False); haube(k, [T, WOLL, T, WOLL, T, T], [(.086, .1), (.086, .13), (.074, .17), (.055, .21), (.034, .25), (0, .29)], .05, .12) if not stufe else haube(k, [0x3a3550, WOLL, 0x3a3550, 0x3a3550, 0x3a3550], [(.088, .1), (.09, .125), (.086, .14), (.05, .24), (0, .3)], .06, .12); reif_(k, ROTI, .108, .09, .018); ohrp(k, GELBI)
    with im_kopf(k): kugel(k, ROTI if not stufe else WOLL, (0, .298, -.005), (.022, .022, .022), 7)
    arme(k, 'steht', (lambda k, H: kugelkeule(k, H)) if not stufe else dornkeule, lambda k, H: schildf(k, H, 'halb' if not stufe else 'mitte', .125 if not stufe else .135), **(nackte(h, c=0xd9c08c, auf=ROTI) if not stufe else im_anzug(h, 0x3a3550)))
def bogner(k, stufe=0):
    """Tlahuitolli-Bogenschütze aus dem Norden: Hirschleder, Köcher, Federn; aufgewertet Steppwams und Kranz"""
    h = HAUT_ROTBRAUN if not stufe else HAUT_BRAUN; nackt(k, h)
    if not stufe: maxtlatl(k, T, WOLL); schulterkragen(k, 0xb98a56, .15, .43, 9, ERD2); [reif(k, x, y, y + .012, 1.03, 1.04, m=mt(x)) for x, y in ((ROTI, .345), (ROTI, .375))]
    else: stepp(k, WOLL, T, .19); schulterkragen(k, T, .15, .43, 9, GELBI)
    koecher(k); beine_m(k, h, GELBI); kopf(k, h, None, None, haare=False); haar(k, 'lang'); (stirn(k, ROTI, (WOLL, T)) if not stufe else quetzal(k, (T, WOLL, ROTI), 7, .12)); bema(k, ROTI); arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .37, 0x6a3f28, GELBI), **nackte(h, schiene=T))
def schleuderer(k):
    """Atlatl-Werfer: schwarz bemalter Leib, türkisfarbener Rücken, Bund Obsidianpfeile"""
    h = HAUT_BRAUN; nackt(k, h); maxtlatl(k, T, GELBI); perlenkragen(k, (TUERK, GELBI, TUERK)); [reif(k, SCHW, y, y + .014, 1.03, 1.04) for y in (.33, .365, .4)]
    with wichtig(k): scheibe(k, TUERK, (0, .33, -.118), .06, .014, 0, PI); scheibe(k, GELBI, (0, .33, -.132), .03, .01, 0, PI)
    beine_m(k, h, TUERK); kopf(k, h, None, None, haare=False); haar(k, 'lang'); quetzal(k, (TUERK, GELBI, T), 7, .13, GELBI); bema(k, SCHW); ohrp(k); arme(k, 'wurf', atlatl, pfeilbund, **nackte(h, schiene=TUERK))
def donnerrohr(k):
    """Tlequiquiztli-Schütze: Steppwams mit Ledergurten, Luntenbüchse, roter Kegelhut mit Papierrosette"""
    h = HAUT_BRAUN; nackt(k, h); stepp(k, T, WOLL, .18); pulverhorn(k); tasche(k, 1); riemen(k, 1, ERD2, .03); beine_m(k, h); kopf(k, h, None, None, haare=False); haar(k, 'kurz'); haube(k, [ROTI, WOLL, ROTI, ROTI, ROTI], [(.088, .1), (.09, .122), (.082, .142), (.05, .2), (0, .24)], .04, .12)
    with im_kopf(k), wichtig(k): scheibe(k, WOLL, (0, .145, .08), .034, .012, -.3); scheibe(k, GELBI, (0, .148, .09), .016, .01, -.3)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HOLZ2, M_GOLD), None, **nackte(h, c=T, auf=WOLL))
def musketier(k):
    """Musketenschütze der Chinampas: weißer Mantel über blauem Hemd, Strohhut mit Federn"""
    h = HAUT_OLIV; rumpf(k, WOLL, kragen=None, offen=False, rock=False, guertel=None); schoss(k, WOLL, .17, .135, .285, 6, .05, T); tilma(k, T, WOLL, .3); schaerpe(k, ROTI); barfuss(k, h, None, None, 0xa97a4a); kopf(k, h, None, 'schnurr', haare=False); haar(k, 'kurz'); hut(k, 0xe0c68a, T, .145, hoch=.12); feder_(k, QUETZ, .17, .8); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ2, M_GOLD, bajonett=True), None, c=WOLL, auf=T, haut=h, schiene=None)
def jaeger_(k):
    """Amini, Jäger der Steppe: Fellkappe eines Hirsches, Rehfell, kurze Büchse, Wachtel am Gurt"""
    h = HAUT_ROTBRAUN; nackt(k, h); maxtlatl(k, T, ROTI); fellumhang(k, 0xb5824e, .24, False); riemen(k, 1, ERD2, .026); tasche(k); barfuss(k, h, None, ERD, 0x8f6c42); kopf(k, h, None, None, haare=False); haar(k, 'lang'); haube(k, [0xa97848, 0xb98a56, 0xb98a56, 0xa97848], [(.088, .104), (.09, .13), (.07, .17), (0, .188)], .07, .15)
    with im_kopf(k), wichtig(k): [(kugel(k, 0xb98a56, (s * .09, .165, -.01), (.026, .014, .016), 7), rohr(k, 0xe6d2ac, [(s * .035, .17, .0, .008, .008), (s * .06, .225, -.02, .007, .007), (s * .05, .27, .0, .003, .003)], 5, 1), rohr(k, 0xe6d2ac, [(s * .055, .215, -.018, .006, .006), (s * .085, .245, -.02, .003, .003)], 5, 1)) for s in (1, -1)]
    bema(k, T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'buechse', HOLZ), None, **nackte(h, schiene=ERD))
def feuerwerfer(k):
    """Feuerkorbwerfer: schwarze Priesterhaut, Lederschurz, Glutkorb auf dem Rücken"""
    h = HAUT_DUNKEL; nackt(k, h); wickelrock(k, ROTI, GELBI, .17, .13); schuerze(k, 0xb98a56, .08, .12, .25, .125); [riemen(k, s, ERD2, .024) for s in (1, -1)]; rohr(k, 0xb07a44, [(0, .26, -.14, .058, .045), (0, .37, -.148, .085, .058), (0, .44, -.148, .08, .055), (0, .455, -.145, .088, .058)], 11, 1); rohr(k, T, [(0, .34, -.146, .083, .058), (0, .37, -.148, .088, .061)], 11, 1, 't')
    with wichtig(k): [kugel(k, 0xff7a2a, (x, .46, -.142 + z * .6), (.032, .028, .032), 7, 'g') for x, z in ((-.035, .01), (.03, .025), (.005, -.03))]
    barfuss(k, h, None, T, ERD2); kopf(k, h, None, 'voll', haare=False); haar(k, 'lang'); stirn(k, T, (SCHW, ROTI)); bema(k, ROTI); arme(k, 'wurf', glutkorb, None, **nackte(h, schiene=ERD2))
def sprengkrug(k):
    """Sprengmeister mit bemaltem Pulverkrug vor dem Bauch"""
    h = HAUT_BRAUN; nackt(k, h); maxtlatl(k, WOLL, ROTI); hemd(k, ERD, 1.08, 1.1, unten=.27, hals=False); [reif(k, GELBI, y, y + .01, 1.1, 1.12) for y in (.3, .44)]; barfuss(k, h, None, ROTI, 0xa97a4a); kopf(k, h, None, None, haare=False); haar(k, 'kurz'); reif_(k, T, .1, .088, .034)
    with im_kopf(k), wichtig(k): kugel(k, T, (.03, .12, -.095), (.03, .024, .02), 7, 't'); [feder(k, T, ((.03, .115, -.1), (.03 + e * .03, .07, -.12), (.03 + e * .04, .02, -.12)), .018) for e in (1, -1)]
    arme(k, 'fass', None, None, **nackte(h)); amphore(k, c=0xb9592f)
    with wichtig(k): [rohr(k, c, [(0, y, .2, r, r), (0, y + .014, .2, r - .002, r - .002)], 14, 1, mt(c)) for y, r, c in ((.28, .0925, WOLL), (.255, .088, SCHW))]
def arbeiter(k, frau=0):
    """Chinampa-Bauer mit Mantel; aufgewertet Händlerin im bestickten Huipil mit geflochtenem Haarkranz"""
    if frau:
        h = HAUT_OLIV; huipil(k, WOLL, T); barfuss(k, h, None, None, 0xa97a4a); kopf(k, h, None, None, haare=False); haar(k, 'zopf', band=ROTI)
        with im_kopf(k), wichtig(k): [rohr(k, HAAR[0], [(s * .03, .165, -.03, .02, .02), (s * .065, .185, .0, .024, .022), (s * .055, .2, .045, .012, .012)], 7, 1) for s in (1, -1)]; reifband(k, T, .118, .083, .016)
        perlenkragen(k, (TUERK, GELBI, ROTI), .11); ohrp(k, GELBI); arme(k, 'haengt', None, None, c=WOLL, auf=T, haut=h, schiene=None)
    else: h = HAUT_BRAUN; nackt(k, h); maxtlatl(k, WOLL, ROTI); tilma(k, T, WOLL, .3); beine_m(k, h, None); kopf(k, h, None, None, haare=False); haar(k, 'kurz'); stirn(k, WOLL); arme(k, 'haengt', None, None, **nackte(h, schiene=None))
def otontin(k):
    """Otontin, Garde des Tlatoani: grüner Federanzug, großer Quetzalkranz, Goldschmuck, Muskete"""
    h = HAUT_ROTBRAUN; c = 0x4f9a50; nackt(k, h); anzug(k, c); maxtlatl(k, WOLL, T); schulterkragen(k, T, .155, .42, 9, GELBI); umhang(k, T, .3, kragen=False)
    with wichtig(k): scheibe(k, M_GOLD, (0, .385, vorn_z(.385) + .012), .036, .012)
    kopf(k, h, None, None, haare=False); haar(k, 'lang'); quetzal(k, (QUETZ, T, QUETZ2, ROTI), 11, .18, M_GOLD, 'kranz'); ohrp(k, M_GOLD); bema(k, T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ2, M_GOLD, bajonett=True), None, **im_anzug(h, c, auf=M_GOLD))
def volkswehr(k):
    """Schütze der letzten Zeit: weißer Anzug, Patronengurte, breiter Strohhut, Repetierbüchse"""
    h = HAUT_BRAUN; hemdrock(k, WOLL, T); patronengurt(k, 1, LED2); patronengurt(k, -1, LED2); halstuch(k, T); schaerpe(k, ROTI); stiefelbeine(k, WOLL, 0xa97a4a); kopf(k, h, None, 'schnurr', haare=False); haar(k, 'kurz'); hut(k, 0xd8bd80, T, .175, hoch=.13); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HOLZ), None, c=WOLL, auf=T, haut=h, schiene=None)
def standarte(k):
    """Träger der Federstandarte: runder Federfächer über dem Banner mit Stufenmäander"""
    def faecher(k):
        with k.at((0, .1, 0)), wichtig(k):
            n = 11; [feder(k, c, ((math.sin(a) * .05, math.cos(a) * .05, 0), (math.sin(a) * .13, math.cos(a) * .13, 0), (math.sin(a) * .2, math.cos(a) * .2, 0)), .03, .008, (0, 0, 1)) for a, c in [(-2.1 + 4.2 * i / (n - 1), (QUETZ, ROTI, GELBI)[i % 3]) for i in range(n)]]; [scheibe(k, c, (0, 0, s * z), r, .012, 0, 0 if s > 0 else PI) for s in (1, -1) for r, c, z in ((.075, T, .006), (.035, M_GOLD, .018))]
    h = HAUT_OLIV; nackt(k, h); stepp(k, WOLL, T, .19); umhang(k, ROTI, .34, kragen=False); schulterkragen(k, GELBI, .15, .43, 9, ROTI); beine_m(k, h, GELBI); kopf(k, h, None, None, haare=False); knoten(k); stirn(k, T, (QUETZ, QUETZ)); ohrp(k); arme(k, 'steht', lambda k, H: banner(k, H, 'gerade', .36, .34, lambda k: stufen(k, .13, WOLL, GELBI), faecher, c=T, saum=GELBI, L=1.22), None, **nackte(h, schiene=M_GOLD))
def heilerin(k):
    """Ticitl, Heilerin: langer Huipil, grüner Umhang, Kräuterkorb, Blütenkranz im weißen Tuch"""
    h = HAUT_BRAUN; huipil(k, WOLL, QUETZ); tilma(k, T, WOLL, .3); heilertasche(k, QUETZ); barfuss(k, h, None, None, 0xa97a4a); kopf(k, h, None, None, haare=False); haar(k, 'lang')
    with im_kopf(k), wichtig(k): reifband(k, QUETZ, .114, .085, .018); [kugel(k, c, (math.sin(a) * .09, .127, math.cos(a) * .092), .016, 6) for a, c in [(-1.3 + .52 * i, (WOLL, 0xe78aa8, GELBI)[i % 3]) for i in range(6)]]
    arme(k, 'locker', lambda k, H: heilstab(k, H, art='licht', holz=HOLZ2, z=M_GOLD), korb, c=WOLL, auf=QUETZ, haut=h, schiene=None)
def adler(k):
    """Adlerkrieger: Helm mit offenem Schnabel, Federarme, gefiederter Anzug, Obsidianschwert"""
    h, c = HAUT_BRAUN, 0x6d4a38; nackt(k, h); anzug(k, c); [schoss(k, x, y, w, .3, 11, .05) for x, y, w in ((WOLL, .175, .135),)]; maxtlatl(k, WOLL, T); n = q(9, 6)
    with wichtig(k): [feder(k, (WOLL, c)[(i + j) % 2], ((x, y + .03, vorn_z(y) + .004), (x * 1.05, y - .015, vorn_z(y) + .016), (x * 1.05, y - .05, vorn_z(y - .03) + .014)), .024, .006) for j, y in enumerate((.43, .375, .325)) for i, x in enumerate((-.06, -.02, .02, .06))]; [rohr(k, GELBI, [(s * .05, .05, .09, .012, .012), (s * .05, .04, .12, .004, .004)], 5, 1) for s in ()]
    kopf(k, h, None, None, haare=False); adlerhelm(k); arme(k, 'steht', lambda k, H: macua(k, H, .3), lambda k, H: schildf(k, H, 'mitte', .125, T, WOLL, (WOLL, 0x6d4a38)), **im_anzug(h, c, auf=GELBI), beide=fluegel())
def jaguar(k):
    """Jaguarkrieger: gefleckter Anzug, Raubtierhelm, Rückenfächer, großes Obsidianschwert"""
    h = HAUT_ROTBRAUN; nackt(k, h); anzug(k, JAG, None, 0x3a2416); maxtlatl(k, WOLL, T); perlenkragen(k, (TUERK, GELBI, ROTI)); kopf(k, h, None, None, haare=False); jaguarhelm(k); bema(k, SCHW)
    with k.at((0, .44, -.13), 0, 1, -.25), wichtig(k): [feder(k, c, ((math.sin(a) * .03, math.cos(a) * .03, 0), (math.sin(a) * .15, math.cos(a) * .15, -.01), (math.sin(a) * .25, math.cos(a) * .25, -.02)), .034, .008) for a, c in [(-1.25 + 2.5 * i / 8, (T, QUETZ, ROTI)[i % 3]) for i in range(9)]]
    def fl(k, s):
        with wichtig(k): [fleck(k, 0x3a2416, (s * .053, y, z), (.012, .015, .014), (s, .2, .5)) for y, z in ((0, .02), (-.05, .035), (-.08, -.01))]
    arme(k, 'steht', lambda k, H: macua(k, H, .38, .48), lambda k, H: schildf(k, H, 'stufe', .145), **im_anzug(h, JAG), beide=fl)
def obsidian(k):
    """Obsidiankrieger: Steppwams unter rotem Federrock, schwarz bemaltes Gesicht, zwei Obsidianschwerter"""
    h = HAUT_BRAUN; nackt(k, h); stepp(k, WOLL, T, .22); schoss(k, ROTI, .15, .145, .285, 11, .07, GELBI); guertel(k, ERD2, M_GOLD); schulterkragen(k, SCHW, .15, .44, 0, ROTI); beine_m(k, h, M_GOLD); kopf(k, h, None, None, haare=False); knoten(k); stirn(k, T, (ROTI, WOLL, ROTI)); bema(k, SCHW, .07, .05); bema(k, SCHW, .052, .04)
    with k.at((0, .4, -.14)), wichtig(k): k.st.append(k.st[-1] @ rz_(.7)); platte(k, HOLZ2, [(-.02, -.22), (.02, -.22), (.022, -.08), (.05, -.05), (.052, .2), (-.052, .2), (-.05, -.05), (-.022, -.08)], .026); [platte(k, OBS, [(-.008, -.02), (.02, -.018), (.02, .018), (-.008, .02)], .01, (s * .052, -.02 + .055 * i, 0), (0, 0, 0) if s > 0 else (0, PI, 0)) for s in (1, -1) for i in range(q(4, 2))]; k.st.pop()
    arme(k, 'steht', lambda k, H: macua(k, H, .36, .5), lambda k, H: schildf(k, H, 'mitte', .135, T, GELBI, (ROTI, GELBI)), **nackte(h, schiene=M_GOLD))
def rz_(a):
    from mathutils import Matrix; return Matrix.Rotation(a, 4, 'Z')
def haendler(k):
    """Pochteca-Krieger: Mantel, Traggestell mit Ballen am Stirnriemen, Bernsteinstab am Lippenpflock, Keule"""
    h = HAUT_OLIV; nackt(k, h); maxtlatl(k, WOLL, ROTI); hemd(k, 0x2f7f86, 1.1, 1.13, unten=.27, hals=True); schoss(k, 0x2f7f86, .18, .13, .285, 6, .04, GELBI); [riemen(k, s, ERD2, .026) for s in (1, -1)]; beine_m(k, h, TUERK)
    with wichtig(k): platte(k, HOLZ2, [(-.09, -.15), (.09, -.15), (.09, .2), (-.09, .2)], .03, (0, .4, -.13)); [rohr(k, c, [(-.1, y, -.2, r * .7, r * .7), (-.085, y, -.2, r, r), (.085, y, -.2, r, r), (.1, y, -.2, r * .7, r * .7)], 9, 1, mt(c), up=(0, 1, 0)) for y, r, c in ((.32, .06, WOLL), (.43, .055, T), (.53, .045, ROTI))]; [feder(k, QUETZ, ((x, .57, -.18), (x * 1.3, .65, -.2), (x * 1.5, .71, -.22)), .018) for x in (-.06, 0, .06)]
    kopf(k, h, None, None, haare=False); haar(k, 'lang'); stirn(k, SEILG); ohrp(k, GELBI); arme(k, 'steht', lambda k, H: kugelkeule(k, H, .27), lambda k, H: schildf(k, H, 'mitte', .12, GELBI, T), **nackte(h, c=0x2f7f86, auf=GELBI, schiene=None))
def cuachic(k):
    """Cuachic, der Geschorene: gelber Anzug, halb rot, halb blau bemalter Kopf, zwei Papierfahnen auf dem Rücken"""
    h = HAUT_ROTBRAUN; nackt(k, h); anzug(k, 0xe0b84a); maxtlatl(k, WOLL, ROTI); [riemen(k, s, ROTI, .024) for s in (1, -1)]; rueckfahne(k, .075, T, WOLL); rueckfahne(k, -.075, T, WOLL); kopf(k, h, None, None, haare=False); haar(k, 'kamm')
    with im_kopf(k), wichtig(k): [platte(k, c, [(-.02, -.03), (.02, -.026), (.022, .012), (-.02, .012)], .004, (s * .047, .066, .066), (0, s * .6, 0), m=mt(c)) for s, c in ((1, ROTI), (-1, TUERK))]; reifband(k, ROTI, .114, .08, .014)
    arme(k, 'steht', lambda k, H: macua(k, H, .34, .5), lambda k, H: schildf(k, H, 'halb', .14, T, WOLL, (ROTI, WOLL)), **im_anzug(h, 0xe0b84a, auf=ROTI))
def bote(k):
    """Berittener Späher: scheckiges Beutepferd mit Federbehang, Mantel, Muschelhorn"""
    h = HAUT_BRAUN; pferd(k, 0x8a5636, 0x2c201c); decke(k, T, GELBI, .17, 4, .11, -.22, ROTI); brustgurt(k, ROTI, None, QUETZ); satteltaschen(k, 0xb98a56, WOLL); reitbeine(k, h, 0xa97a4a)
    with sitz(k): nackt(k, h); maxtlatl_reiter(k); tilma(k, T, WOLL, .26); kopf(k, h, None, None, haare=False); haar(k, 'lang'); quetzal(k, (WOLL, T, QUETZ), 7, .13)
    arme_reiter(k, 'zuegel', lambda k, H: horn(k, H, 0xf3dcc0, ROTI, 1.15), None, **nackte(h, schiene=WOLL))
def maxtlatl_reiter(k): schoss(k, WOLL, .215, .13, .285, 5, .03, ROTI); perlenkragen(k, (TUERK, GELBI, ROTI))
def dunkles_haar(FIG):
    """Haar und Brauen schwarz bis dunkelbraun (statt der Kennfarbe, mit der das Spiel auch blond und rot auslost)"""
    def w(f, c):
        def g(k):
            alt = HAAR[0]; HAAR[0] = c
            try: f(k)
            finally: HAAR[0] = alt
        return g
    return {n: w(f, (0x2c1b13, 0x38241a, 0x22150f)[i % 3]) for i, (n, f) in enumerate(FIG.items())}
FIG = dunkles_haar({n: mager(f) for n, f in volk(u_spear_f17=speer_, u_spear_f17_1=lambda k: speer_(k, 1), u_sword_v17=keuler, u_sword_f17_1=lambda k: keuler(k, 1), u_archer_f17=bogner, u_archer_f17_1=lambda k: bogner(k, 1), u_xbow_v17=schleuderer, u_gunner_f17=donnerrohr, u_musk_v17=musketier, u_skirm_f17=jaeger_, u_gren_v17=feuerwerfer, u_keg_f17=sprengkrug, u_worker_f17=arbeiter, u_worker_f17_1=lambda k: arbeiter(k, 1),
    u_guard_v17=otontin, u_rep_f17=volkswehr, u_banner_f17=standarte, u_healer_f17=heilerin, u_scout_f17=bote, u_run_v17=adler, u_elit_v17=jaguar, u_f17=obsidian, u_sp17a_v17=haendler, u_sp17b_v17=cuachic).items()})
if __name__ == '__main__': A_ = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A_[0], 'fern' not in A_, 8, nur=[a for a in A_[1:] if a != 'fern'] or None) if A_ else bauen(17, FIG)
