# Neuer Bildstil: Truppen der Waräger der Rus (Volk 62). Kettenhemden bis zum Knie, Spitz- und Brillenhelme, lange Dänenäxte, bemalte Rundschilde, geflochtene Bärte, pumpige Hosen mit Wadenbinden, Zobel und Bärenfell; der Bogatyr im Schuppenpanzer mit Streitkolben
#   Blender -b --factory-startup --python bannermark/blender/stilf_62.py      danach: node bannermark/tools/pack.mjs st62 sh62      Ansehen: … -- bild.png [fern] [musk …]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
from stilf_56 import bz
import stilkit as _K
def _fest(alt):
    """Beim Kürzen der Fernfassung bleiben Unterarme stehen, sonst schwebt die Hand"""
    def f(k, *a, **kw):
        if getattr(k, '_grob', 0): return alt(k, *a, **kw)
        with wichtig(k): return alt(k, *a, **kw)
    return f
_K.arm = _fest(_K.arm)
stange = _K.stange = _fest(_K.stange); axt = _K.axt = _fest(_K.axt)      # Spitzen und Schneiden ebenso
def klinge(k, H, *a, **kw):
    """Schwert, dessen Griff auch in der Fernfassung stehen bleibt"""
    with wichtig(k): schwert(k, H, *a, **kw)
S.GOLD = M_GOLD; S.GRENZE[False] = (1440, 2130); S.GRENZE[True] = (7900, 11200)
KRAPP, LEINEN, MOOS, OCKER, GRAUB, WAID, STF, ZOBEL, LODEN = 0xa5402f, 0xe9dcc0, 0x66784a, 0xcf9a3c, 0x8b7b66, 0x4f6c88, 0x3a3230, 0x5f4434, 0x77705e
def zopfbart(k, c=None, n=1, lang=.13):
    """Langer Bart, unten zu einem oder zwei Zöpfen geflochten, mit Silberring"""
    c = c or HAAR[0]
    with im_kopf(k), wichtig(k):
        rohr(k, c, [(0, .07, .055, .062, .035), (0, .03, .07, .056, .034), (0, .0, .078, .034, .024)], q(12, 7), 1, 'v', (1.08, .85), fold=lambda t, h: 1 + .06 * math.cos(h * 7 + t * 9))
        for e in ((0,) if n == 1 else (1, -1)): x = e * .022; rohr(k, c, [(x, .01, .08, .02, .018), (x * 1.3, -.02, .086, .013, .012), (x * 1.3, -.045, .088, .018, .016), (x * 1.4, .05 - lang, .088, .008, .008)], q(8, 5), 1); rohr(k, M_SILB, [(x * 1.35, -.056, .088, .018, .017), (x * 1.35, -.07, .088, .018, .017)], q(8, 5), 1)
M_SILB = STAHL
def waden(k, hose=LODEN, binde=OCKER, schuh=LED2): beine(k, hose, schuh, binde)
def pumphose(k, c=WAID, stiefel=LED2): pluderhose(k, c, stiefel, False, 1.05)
def kittel(k, c=T, borte=OCKER, l=.13, guert=LED2):
    """Wolltunika mit breiter Brettchenborte an Hals, Brust und Saum"""
    hemd(k, c, 1.04, 1.06); schoss(k, c, l, .14, .285, 8, .045, borte); rohr(k, borte, [(0, .485, 0, .095, .08), (0, .525, -.002, .068, .061)], q(16, 9), 1, mt(borte)); guertel(k, guert)
    with wichtig(k): platte(k, borte, [(-.016, -.05), (.016, -.05), (.018, .05), (-.018, .05)], .008, (0, .44, bz(0, .44, 1.07, .006)), (-.12, 0, 0), m=mt(borte))
def brosche(k, e=1):
    """Ringfibel, die den Mantel auf der Schulter hält"""
    with wichtig(k): dreh(k, M_GOLD, [(.014, 0), (.027, .004), (.014, .01)], q(10, 6), 'v', (e * .078, .475, bz(e * .078, .475, 1.16, .006)), (PI / 2 - .1, 0, 0)); rohr(k, STAHL, [(e * .078 - .03, .46, bz(e * .05, .46, 1.18, .014), .004, .004), (e * .078 + .03, .492, bz(e * .1, .49, 1.18, .012), .004, .004)], 4, 1)
def spitz(k, c=STAHL, band=M_GOLD, busch=None, h=.27, kette=True):
    """Spitzhelm der Rus: hohe geschwungene Glocke, Stirnreif, Nasenstab, Kettenbehang"""
    with im_kopf(k), wichtig(k):
        haube(k, c, [(.09, .112), (.092, .135), (.08, .17), (.05, .205), (.022, h - .03), (.008, h), (0, h + .002)], .01); reifband(k, band, .114, .091, .024); platte(k, band, [(-.01, -.03), (.01, -.03), (.013, .03), (-.013, .03)], .012, (0, .112, .1)); kette and nackenschutz(k, KETTE, .12, .5)
        if busch: rohr(k, busch, [(0, h - .005, 0, .01, .01), (-.02, h + .045, -.03, .026, .022), (-.05, h + .03, -.08, .022, .018), (-.07, h - .03, -.1, .004, .004)], q(8, 5), q(2, 1), mt(busch))
def brille(k, c=STAHL2, kamm=M_GOLD):
    """Brillenhelm: runde Glocke mit Kamm und Augenspangen"""
    with im_kopf(k), wichtig(k):
        haube(k, c, [(.09, .112), (.093, .135), (.084, .17), (.055, .2), (0, .212)], .01); reifband(k, kamm, .114, .091, .02); rohr(k, kamm, [(0, .135, .096, .01, .007), (0, .19, .068, .01, .01), (0, .216, 0, .011, .012), (0, .19, -.068, .01, .01), (0, .135, -.094, .01, .007)], q(6, 4), q(2, 1))
        [strang(k, kamm, [(e * .006, .118, .102), (e * .018, .078, .098), (e * .045, .07, .09), (e * .068, .088, .072), (e * .07, .116, .068)], .0075, 4) for e in (1, -1)]; nackenschutz(k, KETTE, .11, .5)
def zobelhut(k, c=T, h=.2): pelzmuetze(k, c, ZOBEL, h)
def knotenmuetze(k, c=T, rand=OCKER):
    """Spitze Wollmütze, nach hinten gekippt"""
    with im_kopf(k), wichtig(k): rohr(k, c, [(0, .115, -.004, .09, .092), (0, .15, -.008, .086, .088), (0, .195, -.03, .058, .058), (0, .225, -.065, .03, .03), (0, .222, -.095, .01, .01)], q(16, 9), q(2, 1), mt(c)); reifband(k, rand, .113, .091, .024)
def stirnband(k, c=T): reif_(k, c)
def reif_(k, c):
    with im_kopf(k), wichtig(k): reifband(k, c, .122, .088, .022)
def rabe(k, s=1., c=LEINEN):
    """Falke der Rurikiden im Sturzflug"""
    platte(k, c, [(x * s * .1, -y * s * .1) for x, y in ((0, -.95), (.2, -.35), (.42, .1), (.72, .8), (.2, .35), (0, .65), (-.2, .35), (-.72, .8), (-.42, .1), (-.2, -.35))], .012, m=mt(c))
def rund(k, H, r=.155, art='wirbel', c2=LEINEN, c3=KRAPP, z=None, pf=False):
    """Großer bemalter Rundschild mit Eisenbuckel"""
    schild(k, (-.1, H[1] + .02, H[2]) if pf else (-.045, H[1], H[2] + .05), 'rund', (r, r), -1.05 if pf else -.4, -.08, muster(art, T, c2, c3), LED2, .024, STAHL2, zeichen=z)
def daenenaxt(k, H, L=.6):
    """Lange Axt mit breiter Schneide, nach rechts außen geneigt: die Haltung der Garde dreht sie vor die Brust"""
    with k.at(H, 0, 1, .3, -.62): axt(k, (0, 0, 0), L, 'breit', STAHL, HOLZ, 0., False, 1.5, .24, M_GOLD)
AR = dict(c=T, auf=OCKER, haut=HAUT)
# ---------- Fußvolk ----------
def ladoga(k): kittel(k, LODEN, T, .15); riemen(k, 1); pumphose(k, GRAUB); kopf(k, HAUT, None, 'voll', haare=False); haar(k, 'lang'); knotenmuetze(k); arme(k, 'steht', lambda k, H: stange(k, H, 'blatt', 1.04, band=T), lambda k, H: rund(k, H, .15, 'viertel'), c=LODEN, auf=T)
def ladoga1(k): S.FEIN[0] and kittel(k, T, OCKER, .1); kettenhemd(k, KETTE, .18, OCKER); umhang(k, ZOBEL, .2); brosche(k); pumphose(k, KRAPP); kopf(k, HAUT2, None, 'voll', haare=False); zopfbart(k); spitz(k, busch=T); arme(k, 'steht', lambda k, H: stange(k, H, 'fluegel', 1.14, band=T), lambda k, H: rund(k, H, .165, 'sonne'), c=KETTE, auf=T, haut=HAUT2)
def holmgard(k): kittel(k, T, KRAPP, .14); scheide(k); umhang(k, GRAUB, .24); brosche(k); pumphose(k, OCKER, LED); kopf(k, HAUT, HAAR, 'voll'); haar(k, 'lang'); reif_(k, KRAPP); arme(k, 'steht', lambda k, H: klinge(k, H, .42, 'breit'), lambda k, H: rund(k, H, .15, 'wirbel'), c=T, auf=KRAPP)
def holmgard1(k): kettenhemd(k, KETTE, .13, T); schulterkragen(k, FELL_GRAU, .15, .41, 9); guertel(k, KRAPP); scheide(k); pumphose(k, T, LED); kopf(k, HAUT, None, 'voll', haare=False); zopfbart(k, None, 2); brille(k); arme(k, 'steht', lambda k, H: klinge(k, H, .47, 'breit', parier=M_GOLD), lambda k, H: rund(k, H, .17, 'ringe', OCKER, KRAPP, lambda k: rabe(k, .75)), c=KETTE, auf=T, schiene=STAHL2)
def kriwitsch(k): hemdrock(k, MOOS, T); fell_kragen(k); koecher(k); guertel(k, LED2); waden(k, 0x7d6a50); kopf(k, HAUT, HAAR, None); kapuze(k, T, True, .04); arme(k, 'bogen', pfeil, lambda k, H: bogen(k, H, .36), c=MOOS, auf=T, schiene=LED2)
def fell_kragen(k, c=FELL_BRAUN): rohr(k, c, [(0, .455, 0, .136, .106), (0, .49, -.002, .13, .102), (0, .53, -.006, .08, .07)], q(18, 9), 1, mt(c), (.85, 1.2), fold=lambda t, h: 1 + .05 * math.cos(h * 9))
def kriwitsch1(k): kittel(k, T, LEINEN, .12); lederpanzer(k, LED, LED2); fellumhang(k, FELL_GRAU, .3); koecher(k); waden(k, MOOS); kopf(k, HAUT2, HAAR, 'voll'); tierkopf(k, 'wolf'); arme(k, 'bogen', pfeil, lambda k, H: bogen(k, H, .41), c=T, auf=LEINEN, schiene=LED2, haut=HAUT2)
def smolensk(k): steppwams(k, OCKER, KRAPP, .12); guertel(k, T); koecher(k); riemen(k, 1, T); pumphose(k, KRAPP); kopf(k, HAUT, None, 'schnurr', haare=False); kettenhaube(k); huegelhelm(k, STAHL, None, None); arme(k, 'armbrust', armbrust, None, c=OCKER, auf=T)
def flussmann(k): hemdrock(k, LEINEN, T, guertel_=LED2); strang(k, 0xcdb88a, [(-.1, .47, .09), (0, .38, .125), (.11, .29, .09)], .016, 5); waden(k, T); kopf(k, HAUT, HAAR, 'voll'); reif_(k, T); arme(k, 'haengt', None, None, c=LEINEN, auf=T)
def flussfrau(k):
    """Frau im Trägerrock mit Schalenfibeln und Perlenschnüren"""
    robe(k, T, KRAPP, .0, None, None, .166, None); hemd(k, LEINEN); barfuss(k, HAUT, schuh=LED2)
    with wichtig(k):
        rohr(k, T, [(0, .27, 0, .112, .094), (0, .36, 0, .117, .1), (0, .43, .0, .112, .098)], q(20, 10), 1, 't'); rohr(k, KRAPP, [(0, .42, .0, .117, .103), (0, .438, .0, .116, .102)], q(20, 10), 1, 'v'); [rohr(k, T, [(e * .06, .42, .1, .016, .008), (e * .065, .5, .05, .016, .008), (e * .06, .49, -.06, .016, .008)], 5, q(2, 1), 't') for e in (1, -1)]
        [kugel(k, M_GOLD, (e * .062, .435, .112), (.02, .026, .012), q(9, 6)) for e in (1, -1)]; [strang(k, c, [(-.055, .43, .118), (0, .43 - d, .128), (.055, .43, .118)], .007, q(6, 4)) for c, d in ((OCKER, .03), (KRAPP, .055))]
    kopf(k, HAUT, HAAR, None); haar(k, 'zopf', band=KRAPP); kopftuch(k, LEINEN, None, .05, T); arme(k, 'haengt', None, None, c=LEINEN, auf=KRAPP)
def bannertraeger(k): kettenhemd(k, KETTE, .13, OCKER); fellumhang(k, FELL_BRAUN, .32); guertel(k, KRAPP); pumphose(k, T); kopf(k, HAUT, HAAR, 'voll'); zopfbart(k); tierkopf(k, 'baer'); arme(k, 'steht', lambda k, H: banner(k, H, 'zungen', .46, .44, lambda k: rabe(k, 1.3), saum=KRAPP), None, c=KETTE, auf=OCKER)
def dnepr(k): kittel(k, T, LEINEN, .12); umhang(k, KRAPP, .2); brosche(k); patronengurt(k, 1); pulverhorn(k); pumphose(k, LODEN); kopf(k, HAUT, None, 'voll', haare=False); spitz(k, h=.24); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ), None, c=T, auf=LEINEN)
def pelztier(k): hemdrock(k, 0x9a7a58, T); fellweste_(k); riemen(k, -1, T); pulverhorn(k); waden(k, MOOS); kopf(k, HAUT2, None, 'voll', haare=False); zobelschweif(k); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'buechse', HOLZ), None, c=0x9a7a58, auf=T, haut=HAUT2, hand=LED2)
def fellweste_(k):
    """Felle am Gürtel: erlegte Zobel und ein Fuchs"""
    with wichtig(k): [rohr(k, c, [(x, .285, z, .018, .014), (x * 1.15, .22, z * 1.15, .026, .018), (x * 1.2, .15, z * 1.2, .016, .012), (x * 1.22, .1, z * 1.22, .004, .004)], q(8, 5), q(2, 1), mt(c)) for x, z, c in ((-.115, .06, 0xb4652f), (.125, .03, ZOBEL), (.1, -.085, FELL_HELL))]; guertel(k, LED2)
def zobelschweif(k): zobelhut(k, T, .19); k_schweif(k)
def k_schweif(k):
    with im_kopf(k), wichtig(k): rohr(k, 0xb4652f, [(.05, .12, -.085, .016, .016), (.065, .06, -.12, .028, .026), (.07, -.02, -.13, .022, .02), (.07, -.07, -.125, .005, .005)], q(8, 5), q(2, 1))
def birkenpech(k): kittel(k, GRAUB, T, .14); schuerze(k, LED2); riemen(k, 1, T); pumphose(k, KRAPP); kopf(k, HAUT, None, 'schnurr', haare=False); haar(k, 'kamm'); reif_(k, T); arme(k, 'wurf', pechtopf, None, c=GRAUB, auf=T, hand=LED2)
def pechtopf(k, H): topf(k, H, 0x4a3a34, T, .05)
def rohrschuetze(k): steppwams(k, WAID, LEINEN, .12); schulterkragen(k, T, .15, .41, 7, OCKER); guertel(k, LED2); pulverhorn(k); pumphose(k, GRAUB); kopf(k, HAUT2, None, 'voll', haare=False); huegelhelm(k, STAHL2, None, T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HOLZ), None, c=WAID, auf=T, haut=HAUT2)
def seherin(k): robe(k, WAID, OCKER, .0, None, None, .168, LED2); umhang(k, T, .36); brosche(k); brosche(k, -1); perlenkragen(k, (OCKER, KRAPP, LEINEN), .125); heilertasche(k); barfuss(k, HAUT, schuh=LED2); kopf(k, HAUT, HAAR, None); haar(k, 'lang'); reif_(k, M_GOLD); kapuze_fell(k); arme(k, 'locker', lambda k, H: heilstab(k, H, art='ast'), korb, c=WAID, auf=OCKER)
def kapuze_fell(k):
    with im_kopf(k), wichtig(k): rohr_pelz(k, FELL_HELL, .15, .086, .024); haube(k, T, [(.084, .15), (.07, .185), (.03, .203), (0, .206)], 0)
def sprenger(k): nackt_(k); riemen(k, 1, T, .04); guertel(k, T); pumphose(k, MOOS); kopf(k, HAUT2, HAAR, 'voll'); haar(k, 'kamm'); zopfbart(k); arme(k, 'fass', None, None, c=HAUT2, haut=HAUT2, schiene=T); pulverfass(k)
def nackt_(k): nackt(k, HAUT2)
def garde_kiew(k): kittel(k, T, M_GOLD, .1); lamellen(k, M_BRONZE, KRAPP); umhang(k, KRAPP, .32); brosche(k); brosche(k, -1); pumphose(k, LEINEN, KRAPP); kopf(k, HAUT, None, 'schnurr', haare=False); spitz(k, M_GOLD, STAHL, T, .29); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ2, M_GOLD, bajonett=True), None, c=T, auf=M_GOLD, beide=lambda k, s: schulter(k, s, M_BRONZE))
def stromschnelle(k): kittel(k, LEINEN, T, .12); riemen(k, 1, LED2); riemen(k, -1, LED2); tasche(k); pumphose(k, T, LED); kopf(k, HAUT, None, None, haare=False); haar(k, 'zopf', band=KRAPP); knotenmuetze(k, KRAPP, T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier'), None, c=LEINEN, auf=T)
def flusskrieger(k): hemd(k, LEINEN, 1.04, 1.06); schoss(k, LEINEN, .17, .135, .285, 7, .045, T); guertel(k, T); riemen(k, 1, T, .035); waden(k, T, OCKER, LED); kopf(k, HAUT, HAAR, 'voll'); haar(k, 'kraus') if 0 else haar(k, 'zopf', band=T); reif_(k, KRAPP); arme(k, 'steht', lambda k, H: axt(k, H, .34, 'bart'), lambda k, H: rund(k, H, .16, 'pfahl', KRAPP, LEINEN), c=LEINEN, auf=T, schiene=LED2)
def garde(k):
    """Warägergarde: Kettenhemd bis zum Knie, Bärenfell, Dänenaxt"""
    kettenhemd(k, KETTE, .1, M_GOLD); S.FEIN[0] and lamellen(k, STAHL2, T, 4, .3, .46, False); umhang(k, T, .34); schulterkragen(k, FELL_HELL, .165, .4, 9); guertel(k, KRAPP); brosche(k); stiefelbeine(k, KRAPP, LED2); kopf(k, HAUT, None, 'voll', haare=False); zopfbart(k, None, 2, .15); brille(k, STAHL, M_GOLD); arme(k, 'steht', daenenaxt, None, c=KETTE, auf=M_GOLD, schiene=STAHL2)
# ---------- Reiter ----------
def reiter_(k, koerper_, kopf_, haltung='reiter', re=None, li=None, bart_='voll', haut=HAUT, hose=KRAPP, stiefel=LED2, zopf=0, hr=None, **kw):
    reitbeine(k, hose, stiefel)
    with sitz(k): koerper_(k); kopf(k, haut, None, bart_, haare=False); hr and haar(k, hr, band=KRAPP); zopf and zopfbart(k, None, zopf); kopf_(k)
    arme_reiter(k, haltung, re, li, **{**AR, 'haut': haut, **kw})
def ross(k, c, maehne, saum=OCKER, l=.19, za=0): pferd(k, c, maehne); decke(k, T, saum, l, za); brustgurt(k, LED2, M_GOLD)
def wolchow(k): ross(k, 0xb48a5c, 0xe6d6b4, LEINEN, .17, 3); reiter_(k, lambda k: (kittel(k, MOOS, T, .2), fell_kragen(k)), lambda k: zobelhut(k, T), 'reiter', lambda k, H: stange(k, H, 'blatt', 1.08, band=T), lambda k, H: rund(k, H, .125, 'viertel', pf=True), hose=GRAUB, c=MOOS, auf=T)
def wolchow1(k): ross(k, 0x6a4430, 0x2a1b14, OCKER, .22, 3); reiter_(k, lambda k: (kettenhemd(k, KETTE, .2, OCKER), umhang(k, T, .26), brosche(k), guertel(k, KRAPP)), lambda k: spitz(k, busch=T), 'reiter', lambda k, H: stange(k, H, 'fluegel', 1.16, band=T), lambda k, H: rund(k, H, .145, 'sonne', pf=True), zopf=1, c=KETTE, auf=T)
def knjas(k): pferd(k, 0x8a5a3a, 0x33221a); schabracke(k, T, M_GOLD); S.FEIN[0] and rossstirn(k); S.FEIN[0] and brustgurt(k, KRAPP, M_GOLD); reiter_(k, lambda k: (S.FEIN[0] and kettenhemd(k, KETTE, .2, M_GOLD), lamellen(k, STAHL, KRAPP, q(6, 2)), umhang(k, KRAPP, .26), S.FEIN[0] and fell_kragen(k, ZOBEL)), lambda k: brille(k, M_GOLD, STAHL), 'reiter', lambda k, H: stange(k, H, 'breit', 1.2, band=T, quaste=KRAPP if S.FEIN[0] else None), lambda k, H: schild(k, (-.1, H[1], H[2]), 'drachen', (.12, .21), -1.05, -.08, muster('sparren', T, LEINEN, KRAPP), M_GOLD, .02, None, zeichen=(lambda k: rabe(k, .7, M_GOLD)) if S.FEIN[0] else None), zopf=q(2, 1), c=KETTE, auf=M_GOLD, beide=lambda k, s: schulter(k, s, STAHL) if S.FEIN[0] else kugel(k, STAHL, (s * .006, .018, 0), (.076, .05, .08), 9))
def boteR(k): ross(k, 0xd9cbb4, 0x8a7d6c, KRAPP, .15, 3); reiter_(k, lambda k: (kittel(k, WAID, OCKER, .2), umhang(k, T, .24), brosche(k), tasche(k)), lambda k: knotenmuetze(k, KRAPP, T), 'zuegel', None, None, bart_=None, hr='lang', hose=LODEN, c=WAID, auf=OCKER)
def buechsenreiter(k): ross(k, 0x4f3a30, 0x1f1714, LEINEN, .2); reiter_(k, lambda k: (steppwams(k, KRAPP, OCKER, .22), schulterkragen(k, T, .15, .41, 7, OCKER), pulverhorn(k), guertel(k, LED2)), lambda k: spitz(k, STAHL2, OCKER, None, .24), 'gewehr', lambda k, H: gewehr(k, H, 'karabiner', HOLZ), None, bart_='schnurr', hose=LODEN, c=KRAPP, auf=T)
def schuppenreiter(k): pferd(k, 0xb9b2a8, 0x6c655e); schabracke(k, T, OCKER); brustgurt(k, LED2, STAHL); reiter_(k, lambda k: (schuppen(k, STAHL, STAHL2, .27, .5, 5, 1.06), schoss(k, KETTE, .2, .125, .285, 7), guertel(k, T), S.FEIN[0] and umhang(k, FELL_GRAU, .2)), lambda k: brille(k, STAHL, OCKER), 'reiter', lambda k, H: klinge(k, H, .56, 'breit', parier=M_GOLD), lambda k, H: rund(k, H, .135, 'wirbel', pf=True), zopf=1, hose=STAHL2, c=KETTE, auf=T, beide=lambda k, s: schulter(k, s, STAHL))
def bogatyr(k):
    """Recke auf schwerem Falben: Schuppenpanzer, hoher Spitzhelm mit Busch, gewaltiger Streitkolben, Mandelschild"""
    pferd(k, 0xc9a56c, 0xf0e4c8); panzerdecke(k, T, M_GOLD) if 0 else schabracke(k, T, M_GOLD); rossstirn(k); S.FEIN[0] and brustgurt(k, KRAPP, M_GOLD)
    reiter_(k, lambda k: (schuppen(k, M_GOLD, M_BRONZE, .27, .5, 5, 1.1), S.FEIN[0] and schoss(k, KETTE, .2, .13, .285, 7), umhang(k, T, .3), S.FEIN[0] and fell_kragen(k, FELL_BRAUN), guertel(k, KRAPP)), lambda k: spitz(k, STAHL, M_GOLD, T, .31), 'reiter', lambda k, H: keule(k, H, .42, 'stachel', STAHL2), lambda k, H: schild(k, (-.1, H[1], H[2]), 'drachen', (.14, .25), -1.05, -.08, muster('sonne', T, LEINEN, KRAPP), M_GOLD, .024, M_GOLD), zopf=q(2, 1), hose=KRAPP, c=KETTE, auf=M_GOLD, beide=lambda k, s: schulter(k, s, M_GOLD))
FIG = volk(u_sword_f62=holmgard, u_sword_f62_1=holmgard1, u_spear_f62=ladoga, u_spear_f62_1=ladoga1, u_archer_f62=kriwitsch, u_archer_f62_1=kriwitsch1, u_xbow_v62=smolensk, u_worker_f62=flussmann, u_worker_f62_1=flussfrau, u_banner_f62=bannertraeger, u_musk_v62=dnepr, u_skirm_v62=pelztier, u_gren_v62=birkenpech, u_gunner_f62=rohrschuetze, u_healer_f62=seherin, u_keg_f62=sprenger, u_guard_v62=garde_kiew, u_rep_f62=stromschnelle, u_sp62a_v62=flusskrieger, u_f62=garde,
    u_knight_f62=knjas, u_rider_f62=wolchow, u_rider_f62_1=wolchow1, u_scout_f62=boteR, u_drag_f62=buechsenreiter, u_cuir_v62=schuppenreiter, u_sp62b_v62=bogatyr, reiter=('u_sp62b_v62',))
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(62, FIG)
