# Neuer Bildstil: Truppen von Weitgras (Volk 4). Umhänge aus goldenem Steppengras, Hornhauben vom Bison, Rippenpanzer aus Knochen, lange wehende Windbänder in Spielerfarbe, Farbstreifen im Gesicht; halbwilde gescheckte Pferde
#   Blender -b --factory-startup --python bannermark/blender/stilf_4.py      danach: node bannermark/tools/pack.mjs st4 sh4      Ansehen: … -- bild.png [fern] [musk …]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
S.GOLD = M_BRONZE; S.GRENZE[False] = (1680, 2420)
GRAS, GRAS2, WILD, WILD2, BISON, OCK, ZIEGR, SANDH = 0xdfbd68, 0xc79f4c, 0xc08a55, 0x8f5f38, 0x5a3c2a, 0xd08a34, 0xb5522c, 0xe6d3a8
def bunt(k, cs, P, *a, **kw):
    """rohr mit eigener Farbe je Abschnitt (gleiche Nachbarn in einem Stück)"""
    i = 0; L = len(P) - 1; C = [cs[min(j, len(cs) - 1)] for j in range(L)]
    while i < L:
        j = i + 1
        while j < L and C[j] == C[i]: j += 1
        rohr(k, C[i], P[i:j + 1], *a, **kw); i = j
def grasumhang(k, l=.3, c=GRAS, lagen=2, w=.15):
    """Umhang aus Grasbündeln in Lagen, hinten und über den Schultern"""
    for j in range(lagen):
        y0 = .535 - j * .09; L = l * (.62 + .38 * j / max(1, lagen - 1)) if lagen > 1 else l; n = q(22, 11); cc = (c, GRAS2)[j % 2]
        def P(a, v, i): zack = .03 * (i % 2) * v; r = (.085 + .05 * min(1, v * 2.2) + (w - .135) * v) * (1 + .03 * (i % 2)); return math.sin(a) * r * 1.08, y0 - L * v ** 1.15 + zack, math.cos(a) * r * (.9 if math.cos(a) > 0 else 1.08) - .012
        A_ = [.75 + (TAU - 1.5) * i / n for i in range(n + 1)]; gitter(k, [[P(a, v, i) for i, a in enumerate(A_)] for v in ((0, .5, 1) if j == lagen - 1 else (0, .6, 1))], lambda r_, i, cc=cc: (cc, .86 + .22 * (i % 2)), False, (0, 1, -.4), True)
    n = q(10, 6); rohr(k, GRAS2, [(math.sin(a) * .09, .525, math.cos(a) * .08 - .005, .024, .022) for a in [i / n * TAU for i in range(n + 1)]], 7, 1, fold=lambda t, h: 1 + .1 * math.cos(h * 5 + t * 40))
def hornhaube(k, c=BISON, s=1., band=T):
    """Zottige Bisonhaube mit geschwungenen Hörnern"""
    with im_kopf(k), wichtig(k):
        rohr(k, c, [(0, .09, -.03, .098, .078), (0, .14, -.012, .1, .1), (0, .185, -.005, .078, .08), (0, .212, .0, .03, .03)], q(18, 10), q(2, 1), 'v', (.82, 1.15), up=(0, 0, 1), fold=lambda t, h: 1 + .07 * math.cos(h * 9 + t * 14)); rohr(k, band, [(math.sin(a) * .098, .128, math.cos(a) * .101 - .006, .011, .016) for a in [i / q(16, 9) * TAU for i in range(q(16, 9) + 1)]], 6, 1, mt(band), up=(0, 1, 0), ends=(False, False))
        for e in (1, -1): bunt(k, [ELFEN, ELFEN, ELFEN, 0x6a5a48], [(e * .08, .155, 0, .026, .026), (e * (.08 + .07 * s), .16, 0, .022, .022), (e * (.08 + .105 * s), .16 + .055 * s, .004, .015, .015), (e * (.08 + .09 * s), .16 + .125 * s, .01, .003, .003)], q(9, 6), q(2, 1), up=(0, 0, 1))
def windbaender(k, c2=OCK, l=.3, p=(0, .13, -.088)):
    """Zwei lange Bänder, die vom Hinterkopf wegwehen"""
    with im_kopf(k): [tuch(k, c, lambda u, v, e=e: (p[0] + e * (.014 + .07 * v) + (u - .5) * .03, p[1] - .09 * v + .025 * math.sin(v * 6 + e), p[2] - l * v - .01), 1, 4) for e, c in ((1, T), (-1, c2))]; kugel(k, M_BRONZE, (p[0], p[1], p[2] - .004), (.018, .016, .012), 8)
def bemalt(k, c=T):
    """Farbstreifen auf den Wangen"""
    with im_kopf(k), wichtig(k): [platte(k, c, [(-.018, -.007), (.018, -.009), (.018, .009), (-.018, .007)], .004, (s * .054, .071, .0715), (-.1, s * .62, -s * .1), m=mt(c)) for s in (1, -1)]
def grashut(k, c=GRAS, band=T, h=.1, r=.15):
    """Geflochtener Grashut mit Fransenrand"""
    with im_kopf(k), wichtig(k): haube(k, [GRAS2, c, tint(c, 1.06), c, c], [(r, .1), (r * .8, .125), (.096, .145), (.06, .145 + h * .7), (.016, .145 + h), (0, .15 + h)], .0, defo=lambda a, R, y: (R * (1 + (.05 if y < .11 else 0) * math.cos(a * 13)), y)); dreh(k, band, [(.1, .142), (.094, .16), (.084, .168)], q(18, 10), mt(band))
def rippen(k, c=ELFEN, n=4, latz=OCK):
    """Brustpanzer aus Knochenrippen auf Leder"""
    hemd(k, WILD2, 1.13, 1.15, (.8, 1.1), .285, False)
    for j in range(n): y = .47 - j * .048; [rohr(k, c, [(s * .012, y - .006, vorn_z(y, 1.18) + .006, .012, .012), (s * .07, y + .004, vorn_z(y, 1.18) - .016, .013, .012), (s * .125, y + .016, .03, .009, .009)], q(7, 5), q(2, 1)) for s in (1, -1)]
    platte(k, latz, [(-.014, -.1), (.014, -.1), (.014, .1), (-.014, .1)], .008, (0, .4, vorn_z(.4, 1.18) + .012), (-.06, 0, 0), m=mt(latz))
def fransenhemd(k, c=WILD, l=.14, saum=T):
    """Lederhemd mit Fransensaum"""
    hemd(k, c, 1.06, 1.08); schoss(k, c, l, .142, .29, 9, .04, None); n = q(18, 9); [platte(k, tint(c, .85 + .15 * (i % 2)), [(-.012, 0), (.012, 0), (.002, -.045)], .004, (math.sin(a) * .139, l + .006, math.cos(a) * .121), (0, a, 0)) for i, a in enumerate([j / n * TAU for j in range(n)])]; n = q(18, 9); rohr(k, saum, [(math.sin(a) * .139, l + .022, math.cos(a) * .121, .006, .012) for a in [j / n * TAU for j in range(n + 1)]], 5, 1, mt(saum), up=(0, 1, 0), ends=(False, False))
def mok(k, hose=WILD2, c=WILD): beine(k, hose, c, T)
def hornschild(k, H, g=(.15, .15), reiten=False, quasten=True):
    """Runder Hautschild mit aufgemaltem Hörnerpaar und hängenden Bändern"""
    def z(k): [rohr(k, ZIEGR, [(e * .01, -.01, .006, .012, .006), (e * .05, -.012, .004, .012, .006), (e * .078, .02, .0, .01, .005), (e * .074, .06, -.002, .003, .003)], 6, 1, up=(0, 0, 1)) for e in (1, -1)]
    p = (-.045 if not reiten else -.1, H[1], H[2] + (.05 if not reiten else 0)); ry = -.4 if not reiten else -1.05; schild(k, p, 'rund', g, ry, -.1 if not reiten else 0, muster('ring', T, SANDH), WILD2, .03, None, z)
    if quasten:
        with k.at(p, ry): [tuch(k, c, lambda u, v, x=x: (x + (u - .5) * .026 + .01 * math.sin(v * 5), -g[1] * .85 - .12 * v, .02 + .01 * v), 1, 3) for x, c in ((-.06, T), (0, OCK), (.06, T))]
GW = dict(c=WILD, auf=T)
def lanze(k, H, art='blatt', L=1.02, c=STAHL): stange(k, H, art, L, c=c, band=T, quaste=GRAS)
# ---------- Fußvolk ----------
def speer0(k): fransenhemd(k); schaerpe(k, T); mok(k); kopf(k, HAUT_ROTBRAUN, HAAR, None); haar(k, 'zopf', 0x1f1916); grashut(k); bemalt(k); arme(k, 'steht', lambda k, H: lanze(k, H, 'blatt', 1.0, ELFEN), lambda k, H: hornschild(k, H, (.13, .13)), haut=HAUT_ROTBRAUN, **GW)
def speer1(k): fransenhemd(k, WILD, .14); rippen(k); mok(k); grasumhang(k, .22); kopf(k, HAUT_ROTBRAUN, HAAR, None); haar(k, 'lang', 0x1f1916); hornhaube(k, BISON, .8); windbaender(k); bemalt(k); arme(k, 'steht', lambda k, H: lanze(k, H, 'widerhaken', 1.0), lambda k, H: hornschild(k, H, (.14, .14)), haut=HAUT_ROTBRAUN, **GW)
def axt0(k): nackt(k, HAUT_BRAUN); schoss(k, T, .15, .138, .29, 8, .06, OCK); guertel(k, WILD2); riemen(k, 1); mok(k); kopf(k, HAUT_BRAUN, HAAR, None); haar(k, 'kamm', ZIEGR); windbaender(k); bemalt(k); arme(k, 'steht', lambda k, H: axt(k, H, .38, 'tomahawk', s=1.35), lambda k, H: hornschild(k, H, (.13, .13)), c=HAUT_BRAUN, haut=HAUT_BRAUN)
def axt1(k): fransenhemd(k, T, .15, OCK); rippen(k); mok(k); grasumhang(k, .3); kopf(k, HAUT_BRAUN, HAAR, None); haar(k, 'lang', 0x1f1916); hornhaube(k, BISON, 1.); windbaender(k); bemalt(k); arme(k, 'steht', lambda k, H: axt(k, H, .42, 'bart', s=1.3), lambda k, H: hornschild(k, H, (.16, .16)), c=T, auf=WILD, haut=HAUT_BRAUN, schiene=ELFEN)
def bogen0(k): fransenhemd(k, WILD, .15); koecher(k); mok(k); kopf(k, HAUT_BRAUN, HAAR, None); haar(k, 'zopf', 0x1f1916, T); reif_(k); windbaender(k); bemalt(k); arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .3, WILD2, ELFEN), haut=HAUT_BRAUN, **GW)
def reif_(k, c=T):
    with im_kopf(k): reifband(k, c, .13, .0875, .014)
def bogen1(k): fransenhemd(k, T, .15, OCK); koecher(k); mok(k); grasumhang(k, .24, GRAS, 1); kopf(k, HAUT_BRAUN, HAAR, None); haar(k, 'lang', 0x1f1916); grashut(k, GRAS, T, .13, .16); windbaender(k); bemalt(k); arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .34, T, ELFEN), c=T, auf=WILD, haut=HAUT_BRAUN)
def bisonjaeger(k): fransenhemd(k, WILD2, .14, OCK); fellweste(k, BISON); koecher(k); mok(k, T); kopf(k, HAUT_ROTBRAUN, HAAR, None); haar(k, 'lang', 0x1f1916); hornhaube(k, BISON, .9); bemalt(k); arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .38, ELFEN, 0x5a4a3a), c=WILD2, auf=T, haut=HAUT_ROTBRAUN, w=1.06)
def arbeiter(k): fransenhemd(k, SANDH, .14, T); schaerpe(k, T); mok(k); kopf(k, HAUT_ROTBRAUN, HAAR, None); haar(k, 'zopf', 0x1f1916); grashut(k, GRAS, T, .08, .165); arme(k, 'haengt', None, None, c=SANDH, auf=T, haut=HAUT_ROTBRAUN)
def arbeiterin(k): robe(k, WILD, T, .05, None, OCK, .148); schulterkragen(k, T, .145, .43, 9, GRAS); barfuss(k, HAUT_BRAUN, schuh=WILD2); kopf(k, HAUT_BRAUN, HAAR, None); haar(k, 'zopf', 0x1f1916, T); reif_(k, OCK); arme(k, 'haengt', None, None, c=WILD, auf=T, haut=HAUT_BRAUN)
def banner_(k):
    fransenhemd(k, T, .14, OCK); rippen(k); mok(k); grasumhang(k, .34, GRAS, 3); kopf(k, HAUT_ROTBRAUN, HAAR, None); haar(k, 'lang', 0x1f1916); hornhaube(k, WEISS, 1.2); bemalt(k)
    def hoer(k, s=1., c=ELFEN): [rohr(k, c, [(e * .01, 0, 0, .02 * s, .016), (e * .07 * s, .0, 0, .018 * s, .014), (e * .115 * s, .05 * s, 0, .013 * s, .012), (e * .1 * s, .12 * s, 0, .003, .003)], q(8, 5), q(2, 1), up=(0, 0, 1)) for e in (1, -1)]
    def spitze(k): hoer(k, 1.1); [tuch(k, c, lambda u, v, e=e: (-.02 - .3 * v, .0 - .06 * v + .02 * math.sin(v * 6 + e) + (u - .5) * .04, e * .03 * v), 1, 4) for e, c in ((1, T), (-1, OCK))]
    arme(k, 'steht', lambda k, H: banner(k, H, 'zungen', .42, .48, lambda k: hoer(k, 1.15, SANDH), spitze, c2=OCK), lambda k, H: horn(k, H, ELFEN), c=T, auf=WILD, haut=HAUT_ROTBRAUN)
def praerieschuetze(k): fransenhemd(k, SANDH, .13, T); schaerpe(k, T); patronengurt(k, 1); mok(k); grasumhang(k, .22, GRAS, 1); kopf(k, HAUT_BRAUN, HAAR, None); haar(k, 'zopf', 0x1f1916); schlapphut(k, WILD2, T, None); windbaender(k, OCK, .24); bemalt(k); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ), None, c=SANDH, auf=T, haut=HAUT_BRAUN)
def faehrtenleser(k): fransenhemd(k, 0xa08a58, .13, T); riemen(k, 1); pulverhorn(k); mok(k); umhang(k, FELL_GRAU, .3, kragen=False, off=.02); kopf(k, HAUT_ROTBRAUN, HAAR, None, haare=False); tierkopf(k, 'wolf', 0xa58a68); bemalt(k); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'buechse', HOLZ), None, c=0xa08a58, auf=T, haut=HAUT_ROTBRAUN)
def tauschbuechse(k): poncho(k, T, OCK, SANDH, .22, .16); mok(k); pulverhorn(k); kopf(k, HAUT_BRAUN, HAAR, None); haar(k, 'lang', 0x1f1916); reif_(k, OCK); windbaender(k); bemalt(k, ZIEGR); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HOLZ2, M_BRONZE), None, c=WILD, auf=OCK, haut=HAUT_BRAUN)
def heiler(k): robe(k, SANDH, T, .0, None, T, .156); grasumhang(k, .3, GRAS, 2); stiefelbeine(k, WILD2, WILD); heilertasche(k); kopf(k, HAUT_ROTBRAUN, 0xdedad0, None); haar(k, 'zopf', 0xdedad0); hornhaube(k, WEISS, .7); arme(k, 'locker', lambda k, H: heilstab(k, H, art='ast'), korb, c=SANDH, auf=T, haut=HAUT_ROTBRAUN)
def fass_(k): fransenhemd(k, WILD, .14, T); riemen(k, 1); riemen(k, -1); mok(k, T); kopf(k, HAUT_BRAUN, HAAR, None); haar(k, 'kurz', 0x1f1916); reif_(k); windbaender(k); arme(k, 'fass', None, None, c=WILD, auf=T, haut=HAUT_BRAUN, hand=WILD2); pulverfass(k)
def bewaehrter(k): fransenhemd(k, T, .1, OCK); rippen(k, ELFEN, 4, T); mok(k); grasumhang(k, .34, GRAS, 3); kopf(k, HAUT_ROTBRAUN, HAAR, None); haar(k, 'lang', 0x1f1916); hornhaube(k, WEISS, 1.35); windbaender(k, OCK, .38); bemalt(k); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ2, M_BRONZE), None, c=T, auf=WILD, haut=HAUT_ROTBRAUN, schiene=ELFEN)
def repetier(k): feldmantel(k, WILD, .05, MESSING, T, WILD2); patronengurt(k, 1); patronengurt(k, -1); stiefelbeine(k, WILD2, LED2); kopf(k, HAUT_BRAUN, HAAR, None); haar(k, 'zopf', 0x1f1916); schlapphut(k, GRAS2, T, None); windbaender(k); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HOLZ), None, c=WILD, auf=T, haut=HAUT_BRAUN)
def schaerpentraeger(k):
    fransenhemd(k, WILD, .15, OCK); rippen(k); mok(k); kopf(k, HAUT_ROTBRAUN, HAAR, None); haar(k, 'kamm', T); bemalt(k); reif_(k, OCK); riemen(k, 1, T, .05)
    with wichtig(k): gitter(k, [[(x + .1, y, z) for x in (-.04, 0, .04)] for y, z in ((.5, -.1), (.36, -.15), (.2, -.18), (.07, -.24), (.02, -.34), (.02, -.46))], lambda j, i: (OCK if j % 2 else T, 1 - .06 * i), False, (0, .3, -1), True); stange(k, (.1, .07, -.43), 'nadel', .16, .07, band=None, lehn=-.25)
    arme(k, 'steht', lambda k, H: lanze(k, H, 'breit', 1.12), lambda k, H: hornschild(k, H), haut=HAUT_ROTBRAUN, **GW)
# ---------- Reiter ----------
def schecke(k, c, maehne, fl=None, l=.2, za=4, saum=OCK):
    pferd(k, c, maehne)
    if fl: [kugel(k, fl, p, d, q(10, 6), mt(fl)) for p, d in (((.088, .43, -.18), (.045, .07, .09)), ((-.088, .44, .1), (.045, .065, .07)), ((-.085, .42, -.22), (.045, .06, .06)), ((.07, .5, .2), (.04, .06, .05)))]
    decke(k, T, saum, l, za); brustgurt(k, WILD2, None, GRAS); [tuch(k, cc, lambda u, v, e=e: (e * (.01 + .03 * v) + (u - .5) * .03, .6 - .12 * v, .2 - .12 * v), 1, 3) for e, cc in ((1, T), (-1, OCK))]
def reiter_(k, haut, waffe, links, kopf_, koerper_, haltung='reiter', hose=WILD2, hr='lang', **kw):
    reitbeine(k, hose, WILD)
    with sitz(k): koerper_(k); kopf(k, haut, HAAR, None); hr and haar(k, hr, 0x1f1916); kopf_(k)
    arme_reiter(k, haltung, waffe, links, haut=haut, **{**GW, **kw})
def leder(k): hemd(k, WILD); schaerpe(k, T)
def grasreiter(k): schecke(k, 0xe3cfa6, 0x6a4a30, 0xa8683c); koecher_(k); reiter_(k, HAUT_BRAUN, pfeil, lambda k, H: rueckbogen(k, H, .3, T, ELFEN), lambda k: (grashut(k, GRAS, T, .12, .15), windbaender(k), bemalt(k)), lambda k: (leder(k), grasumhang(k, .26)), 'bogen')
def koecher_(k): rohr(k, WILD2, [(-.16, .34, -.12, .035, .035), (-.165, .56, -.17, .045, .045)], q(9, 6), 1); [rohr(k, WEISS if i % 2 else T, [(-.165 + x, .56, -.17 + z, .008, .008), (-.168 + x, .66, -.185 + z, .014, .004)], 5, 1, 'v' if i % 2 else 't') for i, (x, z) in enumerate(((-.018, 0), (.018, .01), (0, -.02), (.0, .022)))]
def lanzenfuehrer(k): schecke(k, 0x3a2c26, 0xd8c8a8, 0xe6dccb, .25, 5); reiter_(k, HAUT_ROTBRAUN, lambda k, H: lanze(k, H, 'breit', 1.14), lambda k, H: hornschild(k, H, (.14, .14), True), lambda k: (hornhaube(k, WEISS, 1.3), windbaender(k, OCK, .36), bemalt(k)), lambda k: (hemd(k, T), rippen(k), grasumhang(k, .32, GRAS, 3)), c=T, auf=WILD, schiene=ELFEN)
def reiter0(k): schecke(k, 0xb07a48, 0x3a2418); reiter_(k, HAUT_BRAUN, lambda k, H: lanze(k, H, 'blatt', .98), lambda k, H: hornschild(k, H, (.12, .12), True), lambda k: (reif_(k), windbaender(k), bemalt(k)), leder, hr='zopf')
def reiter1(k): schecke(k, 0xd9c6a2, 0x4a3020, 0x7a4a2c, .23, 5); reiter_(k, HAUT_BRAUN, lambda k, H: lanze(k, H, 'widerhaken', 1.04), lambda k, H: hornschild(k, H, (.135, .135), True), lambda k: (hornhaube(k, BISON, .9), windbaender(k), bemalt(k)), lambda k: (leder(k), rippen(k)))
def spaeher(k): schecke(k, 0x8a5a38, 0x2c1c14, None, .15, 0); reiter_(k, HAUT_ROTBRAUN, lambda k, H: horn(k, H, ELFEN, s=1.2), None, lambda k: (tierkopf(k, 'wolf', 0xa58a68), bemalt(k)), lambda k: (leder(k), umhang(k, 0xa58a68, .3, kragen=False, off=.02), windfahne(k, .86, .7)), 'zuegel', hr=None)
def buechsenreiter(k): schecke(k, 0xcaa472, 0xf0e4cc, 0xf0e4cc, .2, 4); satteltaschen(k, WILD); reiter_(k, HAUT_BRAUN, lambda k, H: gewehr(k, H, 'karabiner', HOLZ), None, lambda k: (schlapphut(k, WILD2, T, None), windbaender(k), bemalt(k)), lambda k: (hemd(k, SANDH), patronengurt(k, 1)), 'gewehr', c=SANDH, hr='zopf')
def windfahne(k, h=.95, s=1.):
    """Knochenstange am Rücken mit wehenden Bändern: macht Reiter ohne Lanze von weitem kenntlich"""
    with wichtig(k): rohr(k, ELFEN, [(.05, .32, -.11, .011, .011), (.07, h, -.17, .007, .007)], 6, 1); [tuch(k, c, lambda u, v, e=e: (.07 + e * .03 + .02 * math.sin(v * 5 + e), h - .03 - .05 * e - (u - .5) * .07 - .05 * v, -.17 - .3 * s * v), 1, 4) for e, c in ((0, T), (1, OCK))]; kugel(k, BISON, (.07, h, -.17), (.02, .03, .02), 7)
def knochenreiter(k): schecke(k, 0x5a3c2a, 0x1f1512, 0xd9c6a2, .25, 5); reiter_(k, HAUT_ROTBRAUN, lambda k, H: schwert(k, H, .46, 'hauer', an=.55), None, lambda k: (hornhaube(k, BISON, 1.2), bemalt(k), windbaender(k)), lambda k: (hemd(k, T), rippen(k, ELFEN, 5, T), windfahne(k, 1.14)), 'zuegel', c=T, auf=ELFEN, schiene=ELFEN, beide=lambda k, s: schulterfell(k, s, BISON))
def spiegelreiter(k):
    schecke(k, 0xf0e6d4, 0xc9a878, 0x9a6038, .22, 5); rohr(k, HOLZ, [(.15, .4, -.2, .011, .011), (.16, 1.18, -.27, .009, .009)], 6, 1)
    with k.at((.16, 1.25, -.27), .15), wichtig(k): dreh(k, [M_BRONZE, M_BRONZE, 0xdff2fb], [(.085, -.012), (.088, .012), (.07, .016), (0, .024)], q(18, 10), r=(PI / 2, 0, 0)); dreh(k, [M_BRONZE], [(.08, .012), (0, .02)], q(18, 10), r=(-PI / 2, 0, 0)); [tuch(k, c, lambda u, v, e=e: (e * .05 + (u - .5) * .025, -.08 - .16 * v, -.03 * v), 1, 3) for e, c in ((1, T), (-1, OCK))]
    reiter_(k, HAUT_BRAUN, lambda k, H: gewehr(k, H, 'buechse', HOLZ, M_BRONZE, L=.48), None, lambda k: (grashut(k, GRAS, T, .13, .15), windbaender(k), bemalt(k)), lambda k: (leder(k), grasumhang(k, .24, GRAS, 2)), 'gewehr')
FIG = volk(u_sword_f4=axt0, u_sword_f4_1=axt1, u_spear_f4=speer0, u_spear_f4_1=speer1, u_archer_f4=bogen0, u_archer_f4_1=bogen1, u_xbow_v4=bisonjaeger, u_worker_f4=arbeiter, u_worker_f4_1=arbeiterin, u_banner_f4=banner_, u_musk_v4=praerieschuetze, u_skirm_f4=faehrtenleser, u_gunner_f4=tauschbuechse, u_healer_f4=heiler, u_keg_f4=fass_, u_guard_v4=bewaehrter, u_rep_f4=repetier, u_sp4a_v4=schaerpentraeger,
    u_f4=grasreiter, u_knight_f4=lanzenfuehrer, u_rider_f4=reiter0, u_rider_f4_1=reiter1, u_scout_f4=spaeher, u_drag_v4=buechsenreiter, u_cuir_v4=knochenreiter, u_sp4b_v4=spiegelreiter, reiter=('u_f4', 'u_sp4b_v4'))
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 4, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(4, FIG)
