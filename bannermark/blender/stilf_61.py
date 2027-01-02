# Neuer Bildstil, Truppen der Österreicher (Volk 61): weiße Waffenröcke mit Aufschlägen in Spielerfarbe, Bärenfellmützen, schwarze Kürasse; frühe Älpler mit Lodenhut, Lederhose und Morgenstern; Grenzer in braunem Rock mit Faschinenmesser, Grenadier zu Pferd, Windbüchsenschütze mit Luftflasche
#   Ansehen: Blender -b --factory-startup --python bannermark/blender/stilf_61.py -- bild.png [fern] [musk …]
#   Bauen:   Blender -b --factory-startup --python bannermark/blender/stilf_61.py      danach: node bannermark/tools/pack.mjs st61 sh61
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
from stilf_33 import zpl, wichtig_, brust, ruecken, reiter_, ross, schild_, lanze
from stilf_31 import zopf, krause, schnuere, pelz, brille
S.GOLD = M_GOLD
WEISSR, TINTE, LODEN, LODEN2, LEINW, HELL, KRAPP, BRAUNR, SCHW, LEDH = 0xf4efe2, 0x2b282c, 0x5f6b46, 0x7b7566, 0xe8dcc2, 0xf0d0b0, 0xb23a30, 0x6e4a34, 0x34363d, 0x8a5c34
DA = [(.16, -.95), (.24, -.5), (.5, -.62), (.55, -.3), (.86, -.3), (.84, .0), (1., .2), (.9, .42), (.98, .78), (.66, .62), (.46, .8), (.42, .5), (.36, .72), (.5, .86), (.3, 1.0), (.14, .84), (.12, .45)]
DOPPEL = DA + [(-x, y) for x, y in reversed(DA)]; DFERN = [(.2, -.9), (.85, -.3), (1, .7), (.45, .55), (.4, .95), (.12, .8), (0, .4), (-.12, .8), (-.4, .95), (-.45, .55), (-1, .7), (-.85, -.3), (-.2, -.9)]
def doppel(c=GOLD, s=.1): return lambda k: wichtig_(k, lambda: zpl(k, DOPPEL if S.FEIN[0] else DFERN, c, s))
def rock(k, c=WEISSR, auf=T, weste=WEISSR, **kw): uniformrock(k, c, auf, GOLD, kw.pop('riemen_', 'einzel'), WEISSR, weste=weste, l=kw.pop('l', .1), **kw)
def hosen(k, hose=WEISSR, g=TINTE): stiefelbeine(k, hose, TINTE, gamasche=g)
def traeger(k, c=T):
    """Hosenträger mit Quersteg"""
    if q(1, 0): [rohr(k, c, [(s * .06, .47, vorn_z(.47) - .006, .012, .006), (s * .065, .31, vorn_z(.31) + .004, .012, .006)], 5, 1, mt(c)) for s in (1, -1)]; rohr(k, c, [(-.065, .4, vorn_z(.4) + .004, .012, .006), (.065, .4, vorn_z(.4) + .004, .012, .006)], 5, 1, mt(c))
def lederhose(k): beine(k, LEDH, LED2, WEISSR)
def baerenmuetze(k, h=.3):
    with wichtig(k): fellmuetze(k, 0x3a2c28, MESSING, T, h, WEISSR)
def worker0(k):
    """Senner: weißes Hemd, Lederhose mit Trägern, Lodenhut mit Gamsbart"""
    hemd(k, WEISSR); guertel(k, T); traeger(k); lederhose(k); halstuch(k, T); kopf(k, HELL, None, 'schnurr', haare=False); haar(k, 'kurz'); hut(k, LODEN, T, feder=[(0, 1, WEISSR)]); arme(k, 'haengt', None, None, c=WEISSR, auf=T, haut=HELL, schiene=None)
def worker1(k):
    """Bäuerin im Dirndl mit Kopftuch"""
    robe(k, 0x4f7a55, T, .03, LEINW, guertel_=None); hemd(k, WEISSR); schuerze(k, T, .065, .12); mieder(k); stiefelbeine(k, LEINW, LED2); kopf(k, HELL, None, None, haare=False); haar(k, 'dutt')
    with im_kopf(k): haube(k, [T, T, T, T], [(.09, .09), (.098, .12), (.085, .165), (.05, .19), (0, .2)], .07, 't') if False else haube(k, [KRAPP, KRAPP, KRAPP], [(.09, .09), (.098, .12), (.085, .165), (0, .2)], .07)
    arme(k, 'haengt', None, None, c=WEISSR, auf=T, haut=HELL, schiene=None)
def mieder(k, c=0x7a3a34): rohr(k, c, [(0, .29, 0, .112, .088), (0, .36, .002, .122, .098), (0, .42, .004, .128, .104)], q(18, 9), 2)
def spear0(k):
    """Landsturmmann: Lodenjanker, Spieß"""
    hemdrock(k, LODEN2, T); guertel(k, LED2); riemen(k, 1, T); lederhose(k); kopf(k, HAUT, None, 'voll', haare=False); hut(k, LODEN, T, feder=[(0, 1, T)]); arme(k, 'steht', lambda k, H: stange(k, H, 'blatt', 1.06, quaste=T), None, c=LODEN2, auf=T, schiene=None)
def spear1(k): hemdrock(k, T, WEISSR); kuerass(k, STAHL, GOLD, True); krause(k); schaerpe(k, WEISSR); pluderhose(k, T, LED2, False, .95); kopf(k, HAUT, None, 'kinn', haare=False); morion(k, STAHL, GOLD, T); arme(k, 'steht', lambda k, H: stange(k, H, 'hellebarde', 1.3, quaste=T) if False else stange(k, H, 'partisane', 1.3, quaste=T), None, c=T, auf=WEISSR, schiene=None, beide=lambda k, s: schulterband(k, s, STAHL))
def sword0(k): steppwams(k, WEISSR, T, .17); schulterkragen(k, LODEN, .15, .42); guertel(k, LED2); beine(k, LODEN2, LED2, LED); kopf(k, HELL, None, None, haare=False); haar(k, 'lang'); eisenhut(k); arme(k, 'steht', lambda k, H: schwert(k, H, .42, 'hauer'), lambda k, H: schild_(k, H, 'tartsche', (.12, .155), (T, WEISSR, T), None, rand=STAHL2), c=WEISSR, auf=T, haut=HELL, schiene=LED) if False else arme(k, 'steht', lambda k, H: schwert(k, H, .42, 'hauer'), lambda k, H: schild_(k, H, 'tartsche', (.12, .155), T, bindenschild, rand=STAHL2), c=WEISSR, auf=T, haut=HELL, schiene=LED)
def sternchen(k, p, r, c, n=8): dreh(k, c, [(r, -.004), (r * .55, .008), (0, .014)], n, p=p, r=(PI / 2, 0, 0))
def bindenschild(k): wichtig_(k, lambda: zpl(k, [(-1, -.3), (1, -.3), (1, .3), (-1, .3)], WEISSR, .1))
def sword1(k): hemdrock(k, WEISSR, T); kuerass(k, SCHW, GOLD, True); schaerpe(k, T); beine(k, KRAPP, TINTE, TINTE, STAHL); kopf(k, HAUT, None, 'schnurr', haare=False); zischaegge(k, SCHW, GOLD, T); arme(k, 'steht', lambda k, H: schwert(k, H, .46, 'breit', parier=GOLD), lambda k, H: schild_(k, H, 'wappen', (.135, .175), T, doppel(GOLD, .1), rand=GOLD), c=WEISSR, auf=T, schiene=SCHW, beide=lambda k, s: schulterband(k, s, SCHW))
def archer0(k): hemd(k, WEISSR); lederpanzer(k, LODEN, LED2); guertel(k, T); koecher(k); lederhose(k); kopf(k, HELL, None, None, haare=False); haar(k, 'kurz'); hut(k, 0x4a5638, T, feder=[(0, 1, T), (.02, .8, WEISSR)]); arme(k, 'bogen', pfeil, lambda k, H: bogen(k, H, .38), c=WEISSR, auf=T, haut=HELL, schiene=LED)
def archer1(k): steppwams(k, T, WEISSR, .17); schulterkragen(k, LODEN, .15, .42); guertel(k, LED2); koecher(k); beine(k, LODEN2, LED2, LED); kopf(k, HAUT, None, 'schnurr', haare=False); eisenhut(k); arme(k, 'bogen', pfeil, lambda k, H: bogen(k, H, .42), c=T, auf=WEISSR, schiene=LED2)
def xbow(k): hemdrock(k, LODEN2, T); fellweste(k, FELL_GRAU); tasche(k, 1); guertel(k, T); lederhose(k); kopf(k, HAUT2, None, 'voll', haare=False); barett(k, T, WEISSR); arme(k, 'armbrust', armbrust, None, c=LODEN2, auf=T, schiene=LED)
def scout(k):
    """Reitender Jäger: hechtgrauer Rock, Kaskett, Fernrohr am Riemen"""
    ross(k, 0xc98a4a, 0xf0e2bd, T, WEISSR, .16, 0, None); satteltaschen(k, LED3, T); reiter_(k, 'zuegel', lambda k, H: horn(k, H, s=1.4), None, lambda k: (uniformrock(k, 0x8fa0b0, T, GOLD, None, weste=T, schoesse=False), umhang(k, T, .24)), lambda k: (kopf(k, HELL, None, None, haare=False), haar(k, 'kurz'), schlapphut(k, TINTE, T, LODEN)), WEISSR, TINTE, c=0x8fa0b0, auf=T, haut=HELL, schiene=None)
def rider0(k): ross(k, 0x7a5236, 0x241812, T, WEISSR, .2); reiter_(k, 'reiter', lambda k, H: schwert(k, H, .48, 'breit'), None, lambda k: (hemd(k, WEISSR), lederpanzer(k, 0xcaa468, LED2), schaerpe(k, T)), lambda k: (kopf(k, HAUT, None, 'voll', haare=False), eisenhut(k)), LODEN2, LED2, c=WEISSR, auf=T, schiene=LED)
def rider1(k):
    """Ulan: Tschapka, Lanze mit Fähnlein"""
    ross(k, 0x3f2f28, 0x15100d, T, GOLD, .24); reiter_(k, 'reiter', lambda k, H: lanze(k, H, 'blatt', 1.28, .3, T, .3, .15), None, lambda k: (uniformrock(k, 0x4f6a3e, T, GOLD, 'kreuz', WEISSR, schoesse=False), schaerpe(k, T)), lambda k: (kopf(k, HELL, None, 'schnurr', haare=False), tschapka(k)), 0x4f6a3e, TINTE, c=0x4f6a3e, auf=T, haut=HELL, schiene=None, beide=lambda k, s: epaulette(k, s, GOLD, False))
def tschapka(k):
    with im_kopf(k), wichtig(k): haube(k, [TINTE] * 3, [(.088, .098), (.09, .13), (.075, .17)], .03); dreh(k, [T, T, T], [(.07, .165), (.125, .24), (0, .25)], 4, 't', r=(0, PI / 4, 0)); schirm(k, TINTE, .115, .034); sternchen(k, (0, .135, .095), .024, M_GOLD, 8); rohr(k, WEISSR, [(.0, .24, .07, .018, .018), (.0, .3, .07, .026, .026), (0, .35, .07, .004, .004)], q(7, 5), 1)
def knight(k):
    """Alpenritter: blanker Harnisch, Bindenschild, lange Decke"""
    pferd(k, 0x6a5142, 0x2a1d16); decke(k, T, WEISSR, .32, 4, .13, -.26, WEISSR); brustgurt(k, LED2, GOLD, T); q(1, 0) and rossstirn(k, STAHL); sattel(k); reiter_(k, 'reiter', lambda k, H: lanze(k, H, 'breit', 1.34, .3, T, .26, .13), lambda k, H: schild_(k, H, 'tartsche', (.13, .17), T, bindenschild, True, GOLD), lambda k: (kettenhemd(k, KETTE, .2, GOLD), kuerass(k, STAHL, GOLD, True), schaerpe(k, T), umhang(k, T, .3)), lambda k: (kopf(k, HAUT, None, None, haare=False), schaller(k)), STAHL2, c=STAHL2, auf=T, schiene=STAHL, beide=lambda k, s: schulter(k, s, STAHL, GOLD))
def schaller(k):
    """Schaller: glatte Glocke mit langem Nackenschirm, Sehschlitz und Federbusch"""
    with im_kopf(k), wichtig(k): haube(k, [STAHL] * 5, [(.104, .07), (.107, .11), (.1, .155), (.066, .195), (0, .21)], .03); rohr(k, STAHL, [(0, .085, -.07, .088, .025), (0, .06, -.14, .07, .018), (0, .045, -.19, .03, .01)], q(9, 5), 1, up=(0, 1, 0)); balken_(k, DUNKEL if 'DUNKEL' in globals() else TINTE, .118, .098); federn(k, [(T, 0, .2, -.02, 1.3), (WEISSR, .02, .2, -.03, 1.)])
def balken_(k, c, z, y): rohr(k, c, [(-.07, y, z - .03, .008, .008), (0, y, z - .004, .009, .009), (.07, y, z - .03, .008, .008)], 5, 1)
def healer(k):
    """Kräuterkundiger Bader: grüner Mantel, Schürze, flacher Hut"""
    feldmantel(k, 0x4f6a4c, .03, GOLD, T, None); schuerze(k, WEISSR, .075, .14); schulterkragen(k, T, .14, .43); brust(k, lambda k: zpl(k, [(-.012, .035), (.012, .035), (.012, .012), (.035, .012), (.035, -.012), (.012, -.012), (.012, -.035), (-.012, -.035), (-.012, -.012), (-.035, -.012), (-.035, .012), (-.012, .012)], LICHT), .36, z=.03); guertel(k, T); heilertasche(k); stiefelbeine(k, WEISSR, TINTE); kopf(k, HAUT, 0xb9b2a6, 'voll', haare=False); hut(k, 0x6e4a34, T, feder=[(0, 1, WEISSR)]); arme(k, 'locker', lambda k, H: heilstab(k, H, .62, 'licht'), lambda k, H: korb(k, H), c=0x4f6a4c, auf=T, schiene=None)
def bannerm(k): rock(k); hosen(k); schaerpe(k, GOLD); kopf(k, HELL, None, None, haare=False); zopf(k); dreispitz(k, TINTE, GOLD, T, T); arme(k, 'steht', lambda k, H: banner(k, H, 'fahne', .5, .42, doppel(M_GOLD, .17), None, saum=GOLD), None, c=WEISSR, auf=T, haut=HELL, hand=WEISSR, schiene=None)
def gunner(k): hemd(k, T); schoss(k, T, .15, .14, .29, 8, .05, WEISSR); lederpanzer(k, LODEN, LED2); patronengurt(k, 1, LED2); pulverhorn(k); pluderhose(k, KRAPP, LED2, False, .9); kopf(k, HAUT, None, 'kinn', haare=False); barett(k, T, WEISSR); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HOLZ), None, c=T, auf=WEISSR, schiene=None)
def musk(k): rock(k); hosen(k); tasche(k, 1); kopf(k, HELL, None, 'schnurr', haare=False); zopf(k); dreispitz(k, TINTE, WEISSR, T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=WEISSR, auf=T, haut=HELL, schiene=None)
def skirm(k):
    """Tiroler Scharfschütze: Lodenjanker, breiter Hut, Stutzen"""
    hemdrock(k, LODEN, T); traeger(k, WEISSR); patronengurt(k, 1, LED); pulverhorn(k); guertel(k, T); lederhose(k); kopf(k, HAUT, None, 'voll', haare=False); schlapphut(k, 0x3a4a30, T, WEISSR, .165); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'buechse', HOLZ), None, c=LODEN, auf=T, schiene=None)
def gren(k): rock(k); hosen(k); tasche(k, 1); kopf(k, HAUT, None, 'schnurr', haare=False); zopf(k); baerenmuetze(k, .28); arme(k, 'wurf', granate, None, c=WEISSR, auf=T, schiene=None)
def drag(k): ross(k, 0x5a3c2a, 0x1f1612, T, GOLD, .2, 0, None); holster(k); reiter_(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner'), None, lambda k: (uniformrock(k, 0x4a6a48, T, GOLD, 'einzel', WEISSR, schoesse=False), schaerpe(k, T)), lambda k: (kopf(k, HELL, None, 'schnurr', haare=False), zopf(k), raupenhelm(k)), WEISSR, TINTE, c=0x4a6a48, auf=T, haut=HELL, schiene=None)
def keg(k): hemd(k, WEISSR); traeger(k); schuerze(k, LED, .07, .1); guertel(k, LED2); lederhose(k); kopf(k, HAUT2, None, 'schnurr', haare=False); haar(k, 'kurz'); hut(k, 0x5a4636, T); arme(k, 'fass', None, None, c=WEISSR, auf=T, haut=HAUT2, schiene=None); pulverfass(k)
def guard(k):
    """Ungarische Garde: Dolman mit Schnüren, Pelz und Tigerfarben-Fellmütze"""
    hemd(k, KRAPP); schnuere(k); schoss(k, KRAPP, .13, .135, .29, 8, .04, GOLD); schaerpe(k, T); umhang(k, T, .24); stiefelbeine(k, T, TINTE); tasche(k, 1); scheide(k); kopf(k, HAUT, None, 'schnurr', haare=False); haar(k, 'zopf'); pelzmuetze(k, T, FELL_BRAUN, .24, True, WEISSR); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=KRAPP, auf=T, hand=WEISSR, schiene=None)
def rep(k): feldmantel(k, 0x8796a6, .06, GOLD, T, TINTE); patronengurt(k, 1); stiefelbeine(k, 0x8796a6, TINTE); tornister(k, 0x8a6a4a, T); schaerpe(k, T, False); kopf(k, HELL, None, 'schnurr', haare=False); kappi(k, 0x8796a6, TINTE, .18, T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HOLZ), None, c=0x8796a6, auf=T, haut=HELL, schiene=None)
def cuir(k): pferd(k, 0x2f2522, 0x15100d); decke(k, T, GOLD, .24, 0, .11, -.24); brustgurt(k, LED2, GOLD); holster(k); sattel(k); reiter_(k, 'zuegel', lambda k, H: schwert(k, H, .52, 'degen', an=.55, parier=GOLD), None, lambda k: (uniformrock(k, WEISSR, T, GOLD, None, schoesse=False, revers=False), kuerass(k, SCHW, GOLD, False), brust(k, doppel(M_GOLD, .05), .42, z=.022), schaerpe(k, GOLD)), lambda k: (kopf(k, HELL, None, 'schnurr', haare=False), zopf(k), zweispitz(k, TINTE, GOLD, T)), WEISSR, TINTE, c=WEISSR, auf=T, haut=HELL, hand=WEISSR, schiene=None, beide=lambda k, s: epaulette(k, s, GOLD, False))
def grenreiter(k):
    """Sondertruppe: Grenadier zu Pferd mit hoher Bärenfellmütze und Pallasch"""
    pferd(k, 0xd8d0c2, 0xa9a294); decke(k, T, GOLD, .25, 0, .12, -.25); brustgurt(k, LED2, GOLD, T); holster(k); sattel(k); reiter_(k, 'reiter', lambda k, H: schwert(k, H, .52, 'degen', parier=GOLD), None, lambda k: (uniformrock(k, KRAPP, T, GOLD, 'kreuz', WEISSR, schoesse=False), schaerpe(k, GOLD)), lambda k: (kopf(k, HAUT, None, 'schnurr', haare=False), zopf(k), baerenmuetze(k, .33)), WEISSR, TINTE, c=KRAPP, auf=T, hand=WEISSR, schiene=None, beide=lambda k, s: epaulette(k, s, GOLD))
def grenzer(k):
    """Sondertruppe: Grenzer in braunem Rock, blauen engen Hosen, rotem Mantel, Klobuk und krummem Faschinenmesser"""
    hemdrock(k, BRAUNR, T); schnuere(k, WEISSR); schaerpe(k, T); umhang(k, KRAPP, .3); beine(k, 0x4a6690, LED2, LED); krummmesser(k); kopf(k, HAUT2, None, 'schnurr', haare=False); haar(k, 'zopf'); klobuk(k); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ), None, c=BRAUNR, auf=T, haut=HAUT2, schiene=None)
def klobuk(k):
    with im_kopf(k), wichtig(k): haube(k, [TINTE, TINTE, TINTE, KRAPP, KRAPP], [(.09, .1), (.094, .13), (.1, .24), (.1, .262), (0, .262)], .03); reifband(k, T, .15, .096, .014, .03); sternchen(k, (0, .2, .1), .028, M_GOLD, 8); federn(k, T) if False else rohr(k, WEISSR, [(.05, .22, .07, .012, .01), (.06, .3, .06, .018, .012), (.07, .37, .04, .003, .003)], 6, 1)
def krummmesser(k):
    with wichtig(k): platte(k, STAHLB if 'STAHLB' in globals() else STAHL, [(-.015, 0), (.02, 0), (.03, -.12), (.07, -.22), (.02, -.2), (-.01, -.1)], .014, (-.13, .28, .05), (-.3, -PI / 2, 0)); rohr(k, LED2, [(-.13, .27, .05, .014, .014), (-.13, .35, .07, .016, .016)], 6, 1)
def wind(k):
    """Sondertruppe: Windbüchsenschütze, hechtgrauer Rock, Kugelflasche unter der Büchse, Ersatzflaschen am Gurt"""
    uniformrock(k, 0x8fa0b0, 0x4f7a55, GOLD, None, weste=T, l=.08); patronengurt(k, 1, LED2); [q(1, 1) and kugel(k, 0xb5803a, (-.12 + .0 * i, .26 + .0 * i, .06 - .12 * i), .045, q(8, 6)) for i in range(2)]; schaerpe(k, T); hosen(k, 0x8fa0b0); tornister(k, LED3, T); kopf(k, HAUT, None, None, haare=False); haar(k, 'kurz'); korsenhut(k); arme(k, 'gewehr', windbuechse, None, c=0x8fa0b0, auf=T, schiene=None)
def korsenhut(k):
    """Jägerhut: Zylinder mit links aufgeschlagener Krempe und Federbusch"""
    with im_kopf(k), wichtig(k): haube(k, [TINTE, TINTE, TINTE, TINTE], [(.089, .1), (.087, .14), (.08, .225), (0, .23)], .03); dreh(k, TINTE, [(.085, .112), (.15, .106), (.15, .116), (.085, .122)], q(14, 8)); reifband(k, T, .135, .09, .014, .03); rohr(k, 0x4f7a3a, [(-.085, .15, .02, .014, .012), (-.095, .26, .01, .022, .016), (-.09, .33, -.01, .004, .004)], 7, 2)
def windbuechse(k, H): gewehr(k, H, 'buechse', HOLZ); kugel(k, 0xc08f48, (H[0], H[1] - .045, H[2] + .1), .05, q(9, 6))
FIG = volk(u_worker_f61=worker0, u_worker_f61_1=worker1, u_spear_f61=spear0, u_spear_f61_1=spear1, u_sword_f61=sword0, u_sword_f61_1=sword1, u_archer_f61=archer0, u_archer_f61_1=archer1, u_xbow_v61=xbow, u_scout_f61=scout, u_rider_f61=rider0, u_rider_f61_1=rider1, u_knight_f61=knight, u_healer_f61=healer, u_banner_f61=bannerm, u_gunner_f61=gunner, u_musk_v61=musk, u_skirm_v61=skirm, u_gren_v61=gren, u_drag_f61=drag, u_keg_f61=keg, u_guard_v61=guard, u_rep_f61=rep, u_cuir_v61=cuir, u_f61=grenreiter, u_sp61a_v61=grenzer, u_sp61b_v61=wind, reiter=('u_f61',))
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(61, FIG)
