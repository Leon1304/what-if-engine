# Neuer Bildstil: Truppen der Perser (Volk 23) aus dem Baukasten stilkit.py: gemusterte Röcke und Hosen, weiche Filztiaren mit Kinntuch, mannshohe Flechtschilde, Sichelschilde, Goldschmuck; dazu Sichelwagen und Kamelreiter
#   Blender -b --factory-startup --python bannermark/blender/stilf_23.py [-- bild.png fern u_musk_v23 …]      danach: node bannermark/tools/pack.mjs st23 sh23
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilextra_altorient import beidseitig, _f, dicht, leute, festbeine, wagenrad, gespann, grob
from stilb_23 import z_fluegel
from stilb_35 import z_stern
from stilf_35 import wichtig_, lockenbart, rossschmuck
from stilkit import *
import stilkit as K
S.GOLD = M_GOLD; TU, LEIN_, SAF, ROT_, PUR, CREM, SCHW, BR, HO = 0x2b8a84, 0xf6efe0, 0xe8b244, 0xa8392e, 0x6c3a6e, 0xe9d3a4, 0x2a1e1a, 0x5a3a28, 0x8a5230
H1, H2, H3 = HAUT_OLIV, HAUT, HAUT_BRAUN
def tiara(k, c=CREM, band=T, h=.235, kinn=True, vor=.03):
    """Weiche Filztiara: runde Kuppe, die nach vorn kippt, Stirnband, Nackentuch und Wangenlaschen"""
    with im_kopf(k):
        haube(k, c, [(.091, .108), (.094, .13), (.09, .17), (.07, h - .025), (.035, h), (0, h + .002)], .05); rohr(k, c, [(0, h - .04, -.02, .055, .05), (0, h - .005, .03 + vor, .05, .045), (0, h - .035, .066 + vor, .032, .03), (0, h - .065, .078 + vor, .012, .012)], q(10, 6), q(2, 1), mt(c), (.85, 1.1), up=(0, 1, 0)); reifband(k, band, .112, .0945, .02)
        rohr(k, c, [(0, .125, -.06, .072, .04), (0, .05, -.082, .078, .036), (0, -.04, -.098, .082, .026)], q(10, 6), 1, mt(c), (.75, 1.05)); kinn and wichtig_(k, lambda: [rohr(k, c, [(s * .086, .11, .02, .016, .034), (s * .084, .04, .034, .016, .034), (s * .06, -.03, .05, .012, .024)], 6, 1, mt(c), up=(0, 0, 1)) for s in (1, -1)])
def kinntuch(k, c=CREM): 
    with wichtig(k), im_kopf(k): rohr(k, c, [(-.08, .03, .02, .028, .03), (-.045, .0, .07, .034, .03), (0, -.008, .086, .036, .03), (.045, .0, .07, .034, .03), (.08, .03, .02, .028, .03)], q(7, 5), 1, mt(c), up=(0, 1, 0))
def kulah(k, c=LEIN_, band=T, h=.28):
    """Hohe gerade Filzkrone der Hofleute, oben breiter, mit Goldreif"""
    with im_kopf(k): haube(k, c, [(.09, .11), (.093, .135), (.097, h - .03), (.1, h), (.09, h + .006), (0, h + .002)], .05); reifband(k, band, .112, .0945, .024); reifband(k, M_GOLD, h - .03, .1, .012); wichtig_(k, lambda: [k.beam(tint(c, .8), (math.sin(a) * .0955, .15, math.cos(a) * .098), (math.sin(a) * .0995, h - .035, math.cos(a) * .102), .012, .006, 0, mt(c)) for a in [i / 9 * TAU for i in range(q(9, 0))]])
def rockmuster(k, C=(SAF, T), y=(.15, .2), w=.145):
    """Rosettenpunkte und Borte auf dem Rock"""
    with wichtig(k): [kugel(k, C[(i + j) % 2], (math.sin(a) * (w + .012 - .1 * (yy - .12)), yy, math.cos(a) * (w + .012 - .1 * (yy - .12)) * .87), .014, 5, mt(C[(i + j) % 2])) for j, yy in enumerate(y[:q(2, 0)]) for i, a in enumerate((-1.15, -.58, 0, .58, 1.15))]
def perserrock(k, c, c2=SAF, bahn=None, guertel_=SAF, l=.09, punkte=True): robe(k, c, c2, l, w=.145, guertel_=guertel_, mitte=bahn); punkte and rockmuster(k, (c2, LEIN_ if c2 != LEIN_ else SAF))
def spara_(k, H, h=.285, w=.14):
    """Mannshoher Flechtschild aus Ruten und Leder mit Rauten in Spielerfarbe"""
    with wichtig(k), k.at((H[0], -.2, H[2] + .07), -.3, 1, -.05):
        nx, ny = 4, q(8, 5); V, F, C = [], [], []
        for j in range(ny + 1): [V.append((-w + 2 * w * i / nx, h * 2 * j / ny, .035 * (1 - (i / nx * 2 - 1) ** 2))) for i in range(nx + 1)]
        N = nx + 1; A = [(i, j) for j in range(ny) for i in range(nx)]; G = lambda i, j: (i + j) % 2 == 0
        for cc in (T, STROH): L = [(i, j) for i, j in A if (cc == T) == G(i, j)]; F = [(j * N + i, j * N + i + 1, (j + 1) * N + i + 1, (j + 1) * N + i) for i, j in L]; K.faces(k, V, F, [tint(cc, 1.02 - .1 * (j % 2)) for i, j in L], mt(cc))
        K.faces(k, [(x, y, z - .012) for x, y, z in V], [(j * N + i, (j + 1) * N + i, (j + 1) * N + i + 1, j * N + i + 1) for i, j in A], [tint(STROH, .55)] * len(A)); [rohr(k, LED2, [(s * w, 0, 0, .014, .014), (s * w, h * 2, 0, .014, .014)], 5, 1) for s in (1, -1)]; [rohr(k, LED2, [(-w, y, .0, .013, .013), (0, y, .037, .013, .013), (w, y, 0, .013, .013)], 5, 1, up=(0, 1, 0)) for y in (0, h * 2)]
def taka(k, H, r=.15, reiter=False): pelta(k, (-.045, H[1], H[2] + .05) if not reiter else (-.1, H[1], H[2]), r, -.4 if not reiter else -1.05, T, SAF)
def achtschild(k, H, g=(.125, .19), c=T, reiter=False):
    """Böotischer Schild der Unsterblichen: oval mit runden Ausschnitten links und rechts"""
    schild(k, (-.045, H[1], H[2] + .05) if not reiter else (-.1, H[1], H[2]), 'acht', g, -.4 if not reiter else -1.05, 0, muster('mitte', c, LEIN_), M_GOLD, .035, M_GOLD, None)
def rund23(k, H, r=.14, c=T, c2=SAF, reiter=True): schild(k, (-.1, H[1], H[2]) if reiter else (-.045, H[1], H[2] + .05), 'rund', (r, r), -1.05 if reiter else -.4, -.05, muster('ring', c, c2), M_GOLD, .035, M_GOLD)
def goryt(k): koecher(k); FEIN[0] and wichtig_(k, lambda: rohr(k, T, [(-.15, .2, -.02, .014, .03), (-.155, .3, -.04, .016, .045), (-.14, .4, -.05, .012, .03)], 6, 1, 't'))
def apfel(k, H, c=M_GOLD): wichtig_(k, lambda: kugel(k, c, (H[0], .0, H[2] - .03), .026, 7))
# ---------- Fußvolk ----------
def sparabara(k, stufe=0):
    """Sparabara: Filztiara, gemusterter Rock, Hosen, mannshoher Flechtschild; aufgewertet Schuppenpanzer"""
    if stufe: hemdrock(k, ROT_, SAF); schuppen(k, M_BRONZE, tint(M_BRONZE, .76)); FEIN[0] and guertel(k, SAF)
    else: perserrock(k, TU, SAF, None, ROT_, .11)
    pluderhose(k, CREM if not stufe else T, LED2, True, .86); kopf(k, H1, None, 'voll', haare=False); tiara(k, CREM if not stufe else SAF, T)
    arme(k, 'steht', lambda k, H: stange(k, H, 'blatt', 1.05, .3, c=STAHL2 if not stufe else STAHL, holz=HO), lambda k, H: spara_(k, H), c=TU if not stufe else ROT_, auf=SAF, haut=H1, schiene=M_BRONZE if stufe else None)
def takabara(k, stufe=0):
    """Takabara: kurze Axt, Sichelschild, Tiara mit Laschen; aufgewertet Leinenpanzer und Streitaxt"""
    if stufe: hemdrock(k, TU, SAF); leinenpanzer(k, LEIN_, T); FEIN[0] and schaerpe(k, ROT_)
    else: perserrock(k, ROT_, SAF, None, T, .12); riemen(k, 1, LED2, .034)
    pluderhose(k, SAF if not stufe else ROT_, LED2, False, .8); kopf(k, H3, None, 'schnurr' if not stufe else 'voll', haare=False); tiara(k, T, SAF if not stufe else M_GOLD, .22)
    arme(k, 'steht', lambda k, H: axt(k, H, .36 if not stufe else .44, 'bart' if not stufe else 'breit', c=STAHL, stiel=HO, band=T, s=1.1), lambda k, H: taka(k, H, .15 if not stufe else .165), c=ROT_ if not stufe else TU, auf=SAF, haut=H3, schiene=M_BRONZE if stufe else None)
def meder(k, stufe=0):
    """Medischer Bogner: langer Plisseerock, Stirnband; aufgewertet hohe Filzkrone und Goryt"""
    perserrock(k, SAF if not stufe else PUR, T if not stufe else M_GOLD, None, T, .06, stufe); FEIN[0] and schaerpe(k, T, False); goryt(k); pluderhose(k, CREM, LED2, False, .76); kopf(k, H1, None, 'voll' if stufe else None, haare=False)
    if stufe: kulah(k, LEIN_, T)
    else: haar(k, 'lang', SCHW, band=T)
    arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .36 if not stufe else .39, ROT_, M_GOLD), c=SAF if not stufe else PUR, auf=T, haut=H1, schiene=LED if not stufe else M_GOLD)
def belagerungsbogner(k):
    """Belagerungsbogner: Schuppenrock, Kinntuch, starker Hornbogen"""
    hemdrock(k, TU, SAF); schuppen(k, STAHL2, tint(STAHL2, 1.25), .24, .5, q(6, 4)); guertel(k, ROT_); FEIN[0] and riemen(k, 1, T, .042, o=.02); FEIN[0] and schaerpe(k, T); goryt(k); pluderhose(k, ROT_, LED2, True, .86); kopf(k, H2, None, None, haare=False); kinntuch(k, SAF); tiara(k, SAF, T)
    arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .41, T, M_GOLD), c=TU, auf=SAF, haut=H2, schiene=STAHL2, beide=lambda k, s: schulterband(k, s, STAHL2))
def unsterblich(k, stufe=0):
    """Unsterblicher: goldgelbes Prunkgewand mit Rosetten, gedrehtes Stirnband, Achtschild auf dem Rücken, Bogen, Speer mit Goldapfel"""
    c = SAF if not stufe else PUR; perserrock(k, c, T if not stufe else M_GOLD, T, M_GOLD, .07); stufe and schuppen(k, M_GOLD, tint(M_GOLD, .78), .3, .5, 4); FEIN[0] and perlenkragen(k, (M_GOLD, T, M_GOLD)); goryt(k); barfuss(k, H3, schuh=SAF, hose=CREM); kopf(k, H3, None, None, haare=False); lockenbart(k, SCHW, .1, .054)
    with wichtig(k), im_kopf(k): haube(k, SCHW, [(.088, .1), (.092, .13), (.085, .16), (.058, .186), (0, .197)], .05); [rohr(k, T if s > 0 else M_GOLD, [(math.sin(a) * .094, .125 + .008 * s * (-1) ** i, math.cos(a) * .096, .015, .015) for i, a in enumerate([j / q(12, 6) * TAU for j in range(q(13, 7))])], 5, 1, mt(T if s > 0 else M_GOLD)) for s in (1, -1)]; rohr(k, SCHW, [(0, .1, -.06, .078, .04), (0, .02, -.075, .084, .045), (0, -.01, -.075, .07, .035)], q(9, 6), 1, 'v')
    with wichtig(k): rohr(k, HO, [(.13, .0, -.16, .011, .011), (-.06, 1.02, -.17, .011, .011)], 6, 1); k.cone(M_GOLD, (-.066, 1.05, -.17), .03, .13, 5); kugel(k, M_GOLD, (.134, -.01, -.16), .026, 7)
    arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .38, HO, M_GOLD), c=c, auf=T if not stufe else M_GOLD, haut=H3, schiene=M_GOLD)
def bauer23(k, stufe=0):
    """Granatapfelbauer mit Filzkappe; aufgewertet Weberin mit Schleiertuch"""
    if stufe: robe(k, TU, SAF, .0, w=.148, guertel_=ROT_, mitte=T); perlenkragen(k, (M_GOLD, ROT_, M_GOLD)); barfuss(k, H1, schuh=LED2); kopf(k, H1, None, None, haare=False); haar(k, 'zopf', SCHW); kopftuch(k, LEIN_, T, .15, T)
    else: hemdrock(k, CREM, T); schaerpe(k, T); tasche(k, 1); pluderhose(k, BR, LED2, True, .8); kopf(k, H1, None, 'schnurr', haare=False); tiara(k, ROT_, T, .2, False, .0)
    arme(k, 'haengt', None, None, c=TU if stufe else CREM, auf=T, haut=H1)
# ---------- Reiter und Wagen ----------
def parther(k, stufe=0):
    """Parther: Wickeljacke, weite Hosen, Speer und Sichelschild; aufgewertet Lamellen und Ross mit Federkrone"""
    pferd(k, 0xb98050 if not stufe else 0xe6dccb, 0x3a2418 if not stufe else 0x8a7a6a); decke(k, TU if not stufe else T, SAF, .2, 5); FEIN[0] and brustgurt(k, LED2, M_GOLD, T); stufe and FEIN[0] and rossschmuck(k); reitbeine(k, SAF if not stufe else ROT_, LED)
    with sitz(k): mantelkleid(k, T if not stufe else ROT_, SAF, .11, .142, guertel_=ROT_ if not stufe else SAF, schraeg=True); stufe and lamellen(k, M_BRONZE, T, q(5, 3), .29, .49, False); kopf(k, H1, None, 'voll' if stufe else 'schnurr', haare=False); haar(k, 'locken', SCHW, band=T) if not stufe else spitzkappe(k, STAHL, M_GOLD, None, KETTE, T)
    arme_reiter(k, 'reiter', lambda k, H: stange(k, H, 'blatt', 1.05, .3, c=STAHL, holz=HO), lambda k, H: taka(k, H, .135, True) if not stufe else rund23(k, H, .135), c=T if not stufe else ROT_, auf=SAF, haut=H1, schiene=M_BRONZE if stufe else None)
def aswaran(k):
    """Aswaran: Panzerreiter mit Kettenschleier, geflügeltem Helm und langer Lanze"""
    pferd(k, 0x3a2c28, 0x171110); schabracke(k, T, M_GOLD); rossstirn(k, M_GOLD); FEIN[0] and rossschmuck(k, SAF); reitbeine(k, KETTE, LED2)
    with sitz(k):
        kettenhemd(k, KETTE, .2, SAF); kuerass(k, STAHL, M_GOLD, False); FEIN[0] and schaerpe(k, T); FEIN[0] and umhang(k, T, .34); kopf(k, H1, None, None, haare=False); spitzkappe(k, STAHL, M_GOLD, None, KETTE, None, .22)
        with wichtig(k), im_kopf(k): reifband(k, T, .112, .0955, .022); FEIN[0] and nackenschutz(k, KETTE, .1, .9); [rohr(k, M_GOLD, [(s * .088, .15, .02, .012, .02), (s * .125, .2, .0, .012, .034), (s * .15, .27, -.02, .008, .026), (s * .15, .31, -.03, .003, .006)], 6, 1, mt(M_GOLD), up=(0, 0, 1)) for s in (1, -1)]; rohr(k, KETTE, [(0, .065, .066, .066, .03), (0, .0, .078, .058, .022), (0, -.03, .08, .04, .012)], q(9, 5), 1, mt(KETTE))
    arme_reiter(k, 'reiter', lambda k, H: stange(k, H, 'breit', 1.2, .36, c=STAHL, holz=HO, quaste=T), lambda k, H: rund23(k, H, .13, TU, M_GOLD), c=KETTE, auf=M_GOLD, haut=H1, hand=STAHL2, schiene=STAHL, beide=lambda k, s: FEIN[0] and schulter(k, s, STAHL, M_GOLD))
def spaeher23(k):
    """Späher: Bote der Königsstraße mit Kinntuch und Horn"""
    pferd(k, 0xe8dccb, 0x9a8a78); decke(k, ROT_, T, .17); FEIN[0] and satteltaschen(k, LED3, SAF); reitbeine(k, TU, LED)
    with sitz(k): mantelkleid(k, CREM, T, .12, .14, guertel_=T); FEIN[0] and umhang(k, T, .28); kopf(k, H1, None, None, haare=False); kinntuch(k, CREM); tiara(k, CREM, T)
    arme_reiter(k, 'zuegel', lambda k, H: horn(k, H, 0xcdb48c, M_GOLD, 1.25), None, c=CREM, auf=T, haut=H1)
def qurchi(k):
    """Qurchi: hoher Turban mit rotem Stab, Kaftan, kurze Büchse"""
    pferd(k, 0x7a4a30, 0x241814); decke(k, TU, SAF, .2, 6); FEIN[0] and holster(k); reitbeine(k, ROT_, LED2)
    with sitz(k): mantelkleid(k, T, SAF, .1, .142, weste=LEIN_, guertel_=ROT_); FEIN[0] and patronengurt(k, 1, LED); kopf(k, H2, None, 'schnurr', haare=False); turban(k, LEIN_, LEIN_, SAF); taj(k)
    arme_reiter(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner', HO), None, c=T, auf=SAF, haut=H2)
def taj(k, c=ROT_):
    with wichtig(k), im_kopf(k): rohr(k, c, [(0, .19, -.01, .04, .04), (0, .235, -.012, .03, .03), (0, .245, -.012, .018, .018), (0, .258, -.02, .014, .014), (0, .264, -.02, .004, .004)], q(8, 5), 1, mt(c))
def zhayedan(k):
    """Zhayedan-Reiter: Ross im Ringpanzer, Maskenhelm mit Federn, Streitkolben"""
    pferd(k, 0x8a7a6a, 0x3a302a); panzerdecke(k, STAHL2, T); rossstirn(k, M_GOLD); FEIN[0] and rossschmuck(k, T); reitbeine(k, STAHL2, LED2)
    with sitz(k):
        hemdrock(k, TU, M_GOLD); schuppen(k, STAHL2, tint(STAHL2, 1.28), .25, .5, q(6, 3)); guertel(k, M_GOLD); FEIN[0] and riemen(k, 1, T, .04, o=.02); kopf(k, H1, None, None, haare=False); spitzkappe(k, M_GOLD, M_GOLD, None, KETTE, T, .22)
        with wichtig(k), im_kopf(k): reifband(k, T, .112, .0955, .02); rohr(k, M_GOLD, [(0, .088, .07, .056, .034), (0, .02, .084, .054, .026), (0, -.02, .078, .036, .016)], q(9, 5), 1, mt(M_GOLD)); [k.box(0x2a1e1a, (s * .03, .078, .1), (.022, .012, .012), b=0) for s in (1, -1)]
    arme_reiter(k, 'reiter', lambda k, H: keule(k, H, .44, 'kolben', c=M_GOLD, stiel=HO), lambda k, H: rund23(k, H, .135, T, LEIN_), c=TU, auf=M_GOLD, haut=H1, hand=STAHL2, schiene=STAHL2, beide=lambda k, s: FEIN[0] and schulter(k, s, STAHL2, M_GOLD))
ZW = -.5
def sichelwagen(k):
    """Sichelwagen: hoher Kasten mit Flechtbrüstung, lange Klingen an den Naben, zwei Rosse im Joch, Lenker im Schuppenpanzer mit Peitschenspeer"""
    def zier(k, x): decke(k, T, M_GOLD if FEIN[0] else False, .17, 4 if FEIN[0] else 0, .1, -.2); FEIN[0] and brustgurt(k, LED2, M_GOLD); FEIN[0] and rossschmuck(k, SAF)
    gespann(k, ((.17, 0x4a342c, 0x1a1210), (-.17, 0x8a5838, 0x241610)), .18, zier, (ZW + .24, .28), HO)
    with k.at((0, 0, ZW)):
        k.box(HO, (0, .24, 0), (.5, .045, .46), b=0); k.beam(0x6f7888, (-.34, .25, 0), (.34, .25, 0), .045, .045, 0)
        for (x0, z0, h0), (x1, z1, h1) in zip(*(lambda O: (O, O[1:]))([(-.25, -.22, .24), (-.26, .12, .34), (-.15, .24, .4), (.15, .24, .4), (.26, .12, .34), (.25, -.22, .24)])): gitter(k, [[(x0 + (x1 - x0) * u, .28 + (h0 + (h1 - h0) * u) * v, z0 + (z1 - z0) * u) for u in q((0, .5, 1), (0, 1))] for v in q((0, .5, 1), (0, 1))], lambda j, i: (T, 1.06 - .1 * j), False, (x0 + x1, 0, z0 + z1), True); rohr(k, M_GOLD, [(x0, .28 + h0, z0, .017, .017), (x1, .28 + h1, z1, .017, .017)], 5, 1, up=(0, 1, 0))
        with wichtig(k), k.at((0, .47, .255)): z_fluegel(k, .1, M_GOLD)
    [wagenrad(k, i, (s * .34, .25, ZW), .25, 8 if FEIN[0] else 4, HO, 0x6f7888, .05) for i, s in enumerate((1, -1))]
    with wichtig(k): [beidseitig(k, [(s * .38, .255, ZW + .03), (s * .38, .255, ZW - .03), (s * .58, .25, ZW - .035), (s * .66, .235, ZW + .03), (s * .58, .25, ZW + .01)], [(0, 1, 2, 3, 4), (4, 3, 2, 1, 0)], [rgb(STAHL)] * 2, mt(STAHL)) for s in (1, -1)]
    [strang(k, LED2, [(s * .05, .68, ZW + .3), (s * .1, .66, -.1), (s * .17, .66, .46)], .006, 4) for s in (1, -1)]
    def lenker(k): festbeine(k, CREM); hemdrock(k, ROT_, SAF); schuppen(k, M_BRONZE, tint(M_BRONZE, .78), .28, .5, q(4, 3)); guertel(k, T); kopf(k, H1, None, 'voll', haare=False); tiara(k, SAF, T)
    leute(k, (0, .45, ZW - .06), 0, lenker, 'reiter', lambda k, H: stange(k, H, 'blatt', .9, .24, c=STAHL, holz=HO), None, .9, lebend='RL', c=ROT_, auf=SAF, haut=H1, schiene=M_BRONZE)
def kamelspeer(k):
    """Kamelspeerreiter: Dromedar mit Troddeldecke, Burnus mit Kinntuch, lange Lanze, Flechtschild"""
    kamel(k, 0xcfa468, 0x8f6a3c, T, SAF)
    with reiter(k, KAMEL - .03):
        reitbeine(k, CREM, LED)
        with sitz(k): mantelkleid(k, CREM, ROT_, .1, .145, guertel_=ROT_); riemen(k, 1, LED2, .034); kopf(k, H3, None, 'voll', haare=False); tiara(k, LEIN_, T)
        arme_reiter(k, 'reiter', lambda k, H: stange(k, H, 'blatt', 1.16, .34, c=M_BRONZE, holz=HO), lambda k, H: flechtschild(k, (-.1, H[1], H[2]), (.11, .15), -1.05, STROH, T), c=CREM, auf=ROT_, haut=H3)
# ---------- Schützen und Sonderleute ----------
def jazayerchi(k):
    """Jazayerchi: hohe Filzmütze, langer Rock, schwere Büchse mit Gabel"""
    mantelkleid(k, TU, SAF, .1, .145, guertel_=ROT_); patronengurt(k, 1, LED); FEIN[0] and schaerpe(k, T); FEIN[0] and tasche(k, 1); pluderhose(k, LEIN_, LED2, True, .84); kopf(k, H1, None, 'schnurr', haare=False); pelzmuetze(k, T, BR, .28)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail', HO, bajonett=False), None, c=TU, auf=T, haut=H1)
def bachtiar(k):
    """Bachtiaren-Jäger: schwarze Filzkappe, gestreifter Wollmantel, weite Hosen"""
    robe(k, LEIN_, SCHW, .12, w=.145, guertel_=T); wichtig_(k, lambda: [platte(k, SCHW, [(-.01, -.07), (.01, -.07), (.01, .07), (-.01, .07)], .006, (x, .4, vorn_z(.4) + .016 - abs(x) * .25), (-.05, x * 4, 0)) for x in (-.07, .07)]); schaerpe(k, T); FEIN[0] and pulverhorn(k); pluderhose(k, 0x3a3440, LED2, False, 1.05); kopf(k, H1, None, 'voll', haare=False)
    with im_kopf(k): haube(k, 0x332a2c, [(.091, .11), (.094, .13), (.092, .18), (.078, .205), (0, .212)], .05); reifband(k, T, .112, .0945, .022)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HO), None, c=LEIN_, auf=T, haut=H1)
def naft(k):
    """Naft-Andaz: Filzmantel gegen das Feuer, Kinntuch, brennender Naphthakrug"""
    feldmantel(k, 0x7a5a42, .06, M_BRONZE, T, T); FEIN[0] and riemen(k, 1, LED2, .04, o=.02); beine(k, BR, LED2); kopf(k, H3, None, None, haare=False); kinntuch(k, T); tiara(k, 0x9a7654, T, .21)
    arme(k, 'wurf', lambda k, H: topf(k, H, 0x4aa39a, SAF, .054), None, c=0x7a5a42, auf=T, haut=H3, hand=LED)
def tofangchi(k):
    """Tofangchi: Rock in Spielerfarbe, Turban mit Tadsch, Luntenrohr"""
    mantelkleid(k, T, SAF, .11, .143, guertel_=SAF); schulterkragen(k, ROT_, .15, .42, 0, SAF); FEIN[0] and tasche(k, 1); FEIN[0] and pulverhorn(k); pluderhose(k, CREM, LED2, True, .84); kopf(k, H2, None, 'schnurr', haare=False); turban(k, LEIN_, LEIN_); taj(k)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HO, M_BRONZE, M_BRONZE), None, c=T, auf=SAF, haut=H2)
def sprengm(k):
    """Sprengmeister: Lastgurt, Filzkappe, kurze Weste"""
    hemd(k, CREM); schoss(k, CREM, saum=T); fellweste(k, ROT_, .28, .01); FEIN[0] and schaerpe(k, T); pluderhose(k, TU, LED2, True, .84); kopf(k, H1, None, 'voll', haare=False); tiara(k, T, SAF, .2, False, .0)
    arme(k, 'fass', None, None, c=CREM, auf=T, haut=H1, schiene=LED); pulverfass(k, c=0x8a4a34)
def derafsch(k):
    """Bannerträger mit der Flügelsonne, Schuppen in Gold, hohe Filzkrone"""
    perserrock(k, T, M_GOLD, None, ROT_, .09); schuppen(k, M_GOLD, tint(M_GOLD, .78), .29, .49, q(4, 3)); FEIN[0] and umhang(k, PUR, .34); pluderhose(k, LEIN_, LED2, True, .84); kopf(k, H1, None, None, haare=False); lockenbart(k, SCHW, .11, .054); kulah(k, LEIN_, T)
    arme(k, 'steht', lambda k, H: banner(k, H, 'quer', .44, .42, lambda k: dicht(z_fluegel)(k, .15, M_GOLD)), None, c=T, auf=M_GOLD, haut=H1, schiene=M_GOLD)
def hakim(k):
    """Hakim: weißer Kaftan, Turban, Buch und Lichtstab"""
    mantelkleid(k, LEIN_, T, .02, .152, weste=TU, guertel_=T); FEIN[0] and heilertasche(k); barfuss(k, H2, schuh=LED2); kopf(k, H2, None, None, haare=False); lockenbart(k, 0xcfc8be, .1, .05); turban(k, LEIN_, T, None, M_GOLD)
    arme(k, 'locker', lambda k, H: heilstab(k, H, art='licht', holz=HO), lambda k, H: buch(k, H, TU, M_GOLD), c=LEIN_, auf=T, haut=H2)
def sarbaz(k):
    """Sarbaz der Garde: Waffenrock mit Goldborten, schwarze Lammfellmütze mit Feder, Bajonett"""
    uniformrock(k, T, ROT_, M_GOLD, 'kreuz', weste=None, kragen=ROT_, l=.11); FEIN[0] and schaerpe(k, SAF); pluderhose(k, LEIN_, LED2, False, .9); kopf(k, H1, None, 'schnurr', haare=False); pelzmuetze(k, ROT_, 0x332a2c, .28, feder=LEIN_)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HO, M_GOLD, bajonett=True), None, c=T, auf=ROT_, haut=H1, beide=lambda k, s: epaulette(k, s, M_GOLD))
def schahjaeger(k):
    """Schah-Jäger: Jagdrock, Patronengurte, Falkenfeder, Repetierbüchse"""
    uniformrock(k, TU, SAF, M_GOLD, None, weste=LEIN_, kragen=T, l=.1); patronengurt(k, 1); FEIN[0] and patronengurt(k, -1); schaerpe(k, T); pluderhose(k, CREM, LED2, False, .95); kopf(k, H2, None, None, haare=False); pelzmuetze(k, T, 0x332a2c, .165)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HO), None, c=TU, auf=T, haut=H2)
_1 = lambda f: lambda k: f(k, 1)
FIG = volk(reiter=('u_sp23a_v23', 'u_sp23b_v23'), u_spear_f23=sparabara, u_spear_f23_1=_1(sparabara), u_sword_f23=takabara, u_sword_f23_1=_1(takabara), u_archer_f23=meder, u_archer_f23_1=_1(meder), u_xbow_v23=belagerungsbogner, u_f23=unsterblich, u_f23_1=_1(unsterblich), u_worker_f23=bauer23, u_worker_f23_1=_1(bauer23), u_rider_f23=parther, u_rider_f23_1=_1(parther), u_knight_f23=aswaran, u_scout_f23=spaeher23, u_drag_f23=qurchi, u_cuir_v23=zhayedan, u_sp23a_v23=sichelwagen, u_sp23b_v23=kamelspeer, u_musk_v23=jazayerchi, u_skirm_v23=bachtiar, u_gren_v23=naft, u_gunner_f23=tofangchi, u_keg_f23=sprengm, u_banner_f23=derafsch, u_healer_f23=hakim, u_guard_v23=sarbaz, u_rep_f23=schahjaeger)
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(23, FIG)
