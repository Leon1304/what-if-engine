# Neuer Bildstil, Truppen der Niederländer (Volk 42): breitkrempige schwarze und graue Hüte mit Feder, weiße Kragen, orange Schärpen, weite Pumphosen, Holzschuhe; Pikeniere mit langer Pike, Schützengilde, Wassergeusen mit Halbmond am Hut, Schwarze Reiter in dunklem Dreiviertelharnisch
#   Ansehen: Blender -b --factory-startup --python bannermark/blender/stilf_42.py -- bild.png [fern] [musk …]
#   Bauen:   Blender -b --factory-startup --python bannermark/blender/stilf_42.py      danach: node bannermark/tools/pack.mjs st42 sh42
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
from stilf_33 import zpl, wichtig_, brust, ruecken, reiter_, ross, schild_, lanze
from stilf_31 import krause
S.GOLD = M_GOLD; GRENZE_[0] = (1700, 2480)
WSS, TINTE, ORA, GRU, TEER, GRAU, BRN, LED_, LEIN, HELL, HOLZS, NAVY = 0xf5f0e4, 0x2b282c, 0xe8842a, 0x4f7358, 0x4a4240, 0x8a8478, 0x7a5a40, 0xc49a62, 0xe6dac0, 0xf0d0b0, 0xd9b070, 0x3c4a63
SCHWP = 0x3a3d46
LOEW = [(-.2, -.9), (.05, -.9), (.0, -.5), (.35, -.25), (.75, -.3), (.8, -.1), (.35, .05), (.8, .35), (.7, .5), (.3, .4), (.45, .7), (.2, .95), (-.15, .85), (-.3, .5), (-.6, .7), (-.85, .4), (-.7, .0), (-.55, .35), (-.4, .1), (-.35, -.35)]
def loewe(c=ORA, s=.1): return lambda k: wichtig_(k, lambda: zpl(k, LOEW, c, s))
def kragen(k, c=WSS):
    """Breiter weißer Fallkragen"""
    schulterkragen(k, c, .142, .432)
def wams(k, c=T, schaerpe_=ORA, l=.1, kn=GOLD): hemdrock(k, c, WSS) if False else (hemd(k, c), schoss(k, c, l, .145, .29, 7, .04, WSS)); kragen(k); schaerpe_ and schaerpe(k, schaerpe_)
def pumphose(k, c=NAVY, s=TINTE): pluderhose(k, c, s, False, 1.05)
def klompen(k, hose=NAVY): beine(k, hose, HOLZS, WSS)
def geusenhut(k, c=TINTE, band=T, feder=ORA, r=.172): schlapphut(k, c, band, feder, r)
def spitzhut_(k, c=TINTE, band=T):
    """Hoher Filzhut mit gerader Krone und Schnalle"""
    with im_kopf(k), wichtig(k): haube(k, [c, c, c, c], [(.092, .1), (.088, .14), (.072, .25), (0, .255)], .03); dreh(k, c, [(.088, .11), (.158, .104), (.158, .114), (.088, .12)], q(16, 9)); reifband(k, band, .135, .092, .014, .034); platte(k, M_GOLD, [(-.02, -.018), (.02, -.018), (.02, .018), (-.02, .018)], .012, (0, .135, .098), fase=0)
def worker0(k):
    """Bauer: Pumphose, Holzschuhe, kurze Jacke, flache Kappe"""
    hemd(k, LEIN); fellweste(k, 0x000000) if False else rohr(k, GRU, [(0, .3, 0, .118, .094), (0, .36, .002, .126, .101), (0, .44, .004, .13, .105)], q(18, 9), 2); halstuch(k, T); guertel(k, LED2); pumphose(k, NAVY, HOLZS); [rohr(k, HOLZS, [(e * .062, -.035, -.03, .03, .025), (e * .066, -.03, .04, .036, .032), (e * .07, -.02, .1, .022, .02), (e * .07, .0, .125, .006, .006)], q(8, 5), 1, up=(0, 1, 0)) for e in ()]; kopf(k, HELL, None, 'kinn', haare=False); haar(k, 'kurz', 0xc89a52); kappi_flach(k, TINTE); arme(k, 'haengt', None, None, c=LEIN, auf=T, haut=HELL, schiene=None)
def kappi_flach(k, c=TINTE):
    with im_kopf(k), wichtig(k): haube(k, [c, c, c, c], [(.092, .1), (.1, .13), (.106, .165), (.07, .198), (0, .204)], .02); schirm(k, c, .11, .03)
def worker1(k):
    """Bäuerin: weiße Flügelhaube, gestreifte Schürze, blauer Rock"""
    robe(k, NAVY, T, .03, WSS, guertel_=None); hemd(k, 0x7a3c44); schuerze(k, T, .07, .15); kragen(k); stiefelbeine(k, WSS, HOLZS); kopf(k, HELL, None, None, haare=False)
    with im_kopf(k), wichtig(k): haube(k, [WSS, WSS, WSS, WSS], [(.096, .095), (.102, .125), (.08, .18), (0, .215)], .07); [platte(k, WSS, [(0, 0), (.06, .02), (.11, .1), (.05, .12), (0, .08)] if e > 0 else [(0, .08), (-.05, .12), (-.11, .1), (-.06, .02), (0, 0)], .012, (e * .085, .06, .01), (0, -e * .5, 0), fase=0) for e in (1, -1)]
    arme(k, 'haengt', None, None, c=0x7a3c44, auf=WSS, haut=HELL, schiene=None)
def spear0(k): hemdrock(k, 0x8a7a62, T); guertel(k, LED2); beine(k, 0x6a6252, LED2, LED); kopf(k, HAUT, None, 'voll', haare=False); eisenhut(k); arme(k, 'steht', lambda k, H: stange(k, H, 'blatt', 1.12, quaste=T), lambda k, H: schild_(k, H, 'rund', (.13, .13), lambda r, a, x, y: WSS if .45 < r < .7 else T, lambda k: kugel(k, M_GOLD, (0, 0, .02), .03, 7), rand=LED2), c=0x8a7a62, auf=T, schiene=None)
def spear1(k):
    """Pikenier: Harnisch mit Schößen, Morion, sehr lange Pike, orange Schärpe"""
    hemd(k, T); kuerass(k, STAHL, GOLD, True); krause(k); schaerpe(k, ORA); pumphose(k, T, LED2); kopf(k, HAUT, None, 'kinn', haare=False); morion(k, STAHL, GOLD, T); arme(k, 'steht', lambda k, H: stange(k, H, 'nadel', 1.62, quaste=T), None, c=T, auf=WSS, schiene=None, beide=lambda k, s: schulterband(k, s, STAHL))
def sword0(k): steppwams(k, LEIN, T, .17); lederpanzer(k, BRN, LED2); guertel(k, LED2); beine(k, 0x6a6252, LED2, LED); kopf(k, HELL, None, None, haare=False); haar(k, 'lang', 0xc89a52); eisenhut(k); arme(k, 'steht', lambda k, H: schwert(k, H, .44, 'breit'), lambda k, H: schild_(k, H, 'wappen', (.12, .155), T, loewe(ORA, .1), rand=STAHL2), c=LEIN, auf=T, haut=HELL, schiene=LED)
def sword1(k): hemd(k, TINTE); kuerass(k, STAHL, GOLD, True); kragen(k); schaerpe(k, ORA); pumphose(k, T, TINTE); kopf(k, HAUT, None, 'kinn', haare=False); haar(k, 'lang'); geusenhut(k, TINTE, T, ORA); arme(k, 'steht', lambda k, H: schwert(k, H, .76, 'breit', an=.14, parier=GOLD), lambda k, H: schild_(k, H, 'rund', (.14, .14), lambda r, a, x, y: STAHL if r > .75 else T, loewe(ORA, .1), rand=GOLD), c=TINTE, auf=WSS, schiene=None, beide=lambda k, s: schulterband(k, s, STAHL))
def archer0(k): hemd(k, LEIN); lederpanzer(k, GRU, LED2); guertel(k, T); koecher(k); pumphose(k, 0x6a6252, LED2); kopf(k, HELL, None, None, haare=False); haar(k, 'kurz', 0xc89a52); barett(k, T, WSS); arme(k, 'bogen', pfeil, lambda k, H: bogen(k, H, .38), c=LEIN, auf=T, haut=HELL, schiene=LED)
def archer1(k): steppwams(k, T, WSS, .17); schulterkragen(k, GRU, .15, .42); guertel(k, LED2); koecher(k); beine(k, 0x6a6252, LED2, LED); kopf(k, HAUT, None, 'schnurr', haare=False); geusenhut(k, GRU, T, WSS, .15); arme(k, 'bogen', pfeil, lambda k, H: bogen(k, H, .42), c=T, auf=WSS, schiene=LED2)
def xbow(k): wams(k, BRN, T); tasche(k, 1); pumphose(k, 0x6a6252, LED2); kopf(k, HAUT2, None, 'voll', haare=False); barett(k, TINTE, ORA); arme(k, 'armbrust', armbrust, None, c=BRN, auf=T, schiene=LED)
def scout(k):
    """Meldereiter: graues Wams, breiter Hut, Horn"""
    ross(k, 0x3a302c, 0x1c1614, T, ORA, .15, 0, None); satteltaschen(k, LED3, T); reiter_(k, 'zuegel', lambda k, H: horn(k, H, s=1.4), None, lambda k: (hemd(k, GRAU), kragen(k), schaerpe(k, ORA), umhang(k, T, .24)), lambda k: (kopf(k, HELL, None, None, haare=False), haar(k, 'lang', 0xc89a52), geusenhut(k, GRAU, T, WSS)), NAVY, LED2, c=GRAU, auf=WSS, haut=HELL, schiene=None)
def rider0(k): ross(k, 0x7a5236, 0x241812, T, WSS, .2); reiter_(k, 'reiter', lambda k, H: lanze(k, H, 'blatt', 1.2, .3, T, .24, .12), None, lambda k: (hemd(k, LEIN), lederpanzer(k, LED_, LED2), schaerpe(k, T)), lambda k: (kopf(k, HAUT, None, 'voll', haare=False), eisenhut(k)), 0x6a6252, LED2, c=LEIN, auf=T, schiene=LED)
def rider1(k):
    """Leichter Reiter: Lederkoller, Hut, blanker Degen"""
    ross(k, 0x4a362a, 0x1a1210, T, ORA, .22); holster(k); reiter_(k, 'reiter', lambda k, H: schwert(k, H, .52, 'degen', parier=GOLD), None, lambda k: (hemd(k, LED_), kuerass(k, STAHL, GOLD), kragen(k), schaerpe(k, ORA)), lambda k: (kopf(k, HELL, None, 'kinn', haare=False), haar(k, 'lang', 0x9a6a3a), geusenhut(k, TINTE, T, WSS)), T, LED2, c=LED_, auf=WSS, haut=HELL, schiene=None)
def knight(k):
    """Ritter der burgundischen Zeit: Harnisch, Barbuta, Löwenschild, gestreifte Decke"""
    pferd(k, 0x8a8076, 0x4a443e); decke(k, T, ORA, .32, 0, .13, -.26, WSS); brustgurt(k, LED2, GOLD, T); q(1, 0) and rossstirn(k, STAHL); sattel(k); reiter_(k, 'reiter', lambda k, H: lanze(k, H, 'breit', 1.34, .3, T, .26, .13), lambda k, H: schild_(k, H, 'tartsche', (.13, .17), T, loewe(ORA, .11), True, GOLD), lambda k: (kettenhemd(k, KETTE, .2, GOLD), kuerass(k, STAHL, GOLD, True), schaerpe(k, ORA), umhang(k, T, .3)), lambda k: (kopf(k, HAUT, None, None, haare=False), barbuta(k)), STAHL2, c=STAHL2, auf=T, schiene=STAHL, beide=lambda k, s: schulter(k, s, STAHL, GOLD))
def barbuta(k):
    with im_kopf(k), wichtig(k): haube(k, [STAHL] * 5, [(.103, .03), (.106, .1), (.1, .15), (.066, .2), (0, .222)], .0); rohr(k, TINTE, [(-.055, .098, .088, .007, .009), (0, .098, .108, .008, .01), (.055, .098, .088, .007, .009)], 5, 1); rohr(k, TINTE, [(0, .03, .107, .008, .008), (0, .098, .108, .008, .008)], 5, 1); rohr(k, M_GOLD, [(0, .12, .1, .006, .01), (0, .205, .06, .006, .014), (0, .225, 0, .006, .014), (0, .16, -.1, .006, .01)], 5, 1, up=(0, 0, 1)); federn(k, [(T, 0, .2, -.03, 1.4), (ORA, .025, .2, -.04, 1.1)])
def healer(k):
    """Gelehrter Arzt: schwarzer Talar, Mühlsteinkragen, hoher Hut"""
    feldmantel(k, TINTE, .03, GOLD, T, None); schaerpe(k, T); krause(k); brust(k, lambda k: zpl(k, [(-.012, .035), (.012, .035), (.012, .012), (.035, .012), (.035, -.012), (.012, -.012), (.012, -.035), (-.012, -.035), (-.012, -.012), (-.035, -.012), (-.035, .012), (-.012, .012)], LICHT), .36, z=.03); heilertasche(k); stiefelbeine(k, TINTE, TINTE); kopf(k, HAUT, 0xb9b2a6, 'kinn', haare=False); spitzhut_(k, TINTE, T); arme(k, 'locker', lambda k, H: heilstab(k, H, .62, 'licht'), lambda k, H: korb(k, H), c=TINTE, auf=WSS, schiene=None)
def bannerm(k): wams(k, T, ORA); scheide(k); pumphose(k, WSS, TINTE); kopf(k, HELL, None, 'kinn', haare=False); haar(k, 'lang', 0xc89a52); geusenhut(k, TINTE, ORA, WSS); arme(k, 'steht', lambda k, H: banner(k, H, 'fahne', .5, .42, loewe(ORA, .18), None, saum=WSS), None, c=T, auf=WSS, haut=HELL, schiene=None)
def gunner(k): wams(k, LED_, T); patronengurt(k, 1, LED2); pulverhorn(k); pumphose(k, 0x8a3c3a, LED2); kopf(k, HAUT, None, 'voll', haare=False); barett(k, T, WSS); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HOLZ), None, c=LED_, auf=WSS, schiene=None)
def musk(k): wams(k, T, ORA); patronengurt(k, 1, LED2); pulverhorn(k); pumphose(k, GRAU, TINTE); kopf(k, HELL, None, 'kinn', haare=False); haar(k, 'lang', 0x9a6a3a); geusenhut(k, GRAU, T, WSS); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ), None, c=T, auf=WSS, haut=HELL, schiene=None)
def skirm(k): hemdrock(k, GRU, T); kragen(k); patronengurt(k, 1, LED); schaerpe(k, T); pumphose(k, BRN, LED2); kopf(k, HAUT, None, 'voll', haare=False); geusenhut(k, GRU, ORA, WSS, .158); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'buechse', HOLZ), None, c=GRU, auf=T, schiene=None)
def gren(k): uniformrock(k, NAVY, ORA, GOLD, 'einzel', LED2, weste=T, l=.1); schaerpe(k, T); stiefelbeine(k, WSS, TINTE, gamasche=TINTE); tasche(k, 1); kopf(k, HAUT, None, 'schnurr', haare=False); kappi_flach(k, T); arme(k, 'wurf', granate, None, c=NAVY, auf=ORA, schiene=None)
def drag(k): ross(k, 0x5a3c2a, 0x1f1612, T, ORA, .2, 0, None); holster(k); reiter_(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner'), None, lambda k: (uniformrock(k, NAVY, ORA, GOLD, 'einzel', LED2, weste=T, schoesse=False), schaerpe(k, T)), lambda k: (kopf(k, HELL, None, 'schnurr', haare=False), haar(k, 'lang'), dreispitz(k, TINTE, ORA, T)), WSS, TINTE, c=NAVY, auf=ORA, haut=HELL, schiene=None)
def keg(k): hemd(k, LEIN); schuerze(k, LED, .07, .1); guertel(k, T); pumphose(k, NAVY, HOLZS); kopf(k, HAUT2, None, 'voll', haare=False); pelzmuetze(k, T, 0x8a7a62, .15, True); arme(k, 'fass', None, None, c=LEIN, auf=T, haut=HAUT2, schiene=None); pulverfass(k)
def guard(k):
    """Blaue Garde: Rock in Spielerfarbe, orange Aufschläge, Dreispitz"""
    uniformrock(k, T, ORA, GOLD, 'kreuz', WSS, weste=ORA, l=.1); schaerpe(k, ORA); stiefelbeine(k, WSS, TINTE, gamasche=TINTE); tasche(k, 1); kopf(k, HAUT, None, 'schnurr', haare=False); haar(k, 'lang'); dreispitz(k, TINTE, ORA, T, ORA); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=T, auf=ORA, hand=WSS, schiene=None)
def rep(k): feldmantel(k, 0x6f8078, .06, GOLD, T, TINTE); patronengurt(k, 1); stiefelbeine(k, 0x6f8078, TINTE); tornister(k, 0x8a6a4a, T); schaerpe(k, T, False); kopf(k, HELL, None, 'schnurr', haare=False); kappi(k, 0x6f8078, TINTE, .2, ORA); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HOLZ), None, c=0x6f8078, auf=T, haut=HELL, schiene=None)
def cuir(k): pferd(k, 0x3a2c24, 0x15100d); decke(k, T, ORA, .24, 0, .11, -.24); brustgurt(k, LED2, GOLD); holster(k); sattel(k); reiter_(k, 'zuegel', lambda k, H: schwert(k, H, .52, 'degen', an=.55, parier=GOLD), None, lambda k: (hemd(k, LED_), kuerass(k, STAHL, GOLD, True), kragen(k), schaerpe(k, ORA), umhang(k, T, .28)), lambda k: (kopf(k, HELL, None, 'kinn', haare=False), haar(k, 'lang', 0xc89a52), zischaegge(k, STAHL, GOLD, T)), LED_, TINTE, c=LED_, auf=T, haut=HELL, schiene=STAHL, beide=lambda k, s: schulterband(k, s, STAHL))
def staatmusk(k):
    """Sondertruppe: Musketier der Generalstaaten, breiter Hut, Bandelier mit Pulverhölzern, Gabel, orange Schärpe"""
    wams(k, TINTE, ORA); patronengurt(k, 1, LED2)
    if q(1, 1): [kugel(k, T, (.085 - .034 * i, .44 - .038 * i, vorn_z(.44 - .038 * i) + .02), .017, 5) for i in range(5)]
    umhang(k, T, .3); scheide(k); pumphose(k, T, LED2); kopf(k, HELL, None, 'kinn', haare=False); haar(k, 'lang', 0x9a6a3a); geusenhut(k, TINTE, ORA, WSS, .182); arme(k, 'gewehr', lambda k, H: (gewehr(k, H, 'muskete', HOLZ), gabel(k, H)), None, c=TINTE, auf=WSS, haut=HELL, schiene=None)
def gabel(k, H): x, y, z = H; wichtig_(k, lambda: (rohr(k, HOLZ2, [(x + .0, -.045, z + .2, .01, .01), (x, y - .07, z + .2, .01, .01)], 6, 1), [rohr(k, STAHL, [(x, y - .07, z + .2, .008, .008), (x + e * .035, y - .03, z + .2, .008, .008), (x + e * .035, y + .02, z + .2, .004, .004)], 5, 1) for e in (1, -1)]))
def geuse(k):
    """Sondertruppe: Wassergeuse mit Enterbeil, Halbmond am Hut, Pluderhose und Ohrring"""
    hemd(k, LEIN); rohr(k, NAVY, [(0, .3, 0, .118, .094), (0, .36, .002, .126, .101), (0, .44, .004, .13, .105)], q(18, 9), 2); halstuch(k, T); schaerpe(k, ORA, False); pluderhose(k, T, LED2, False, 1.12); kopf(k, HAUT2, None, 'voll', haare=False); geusenhut(k, TEER, T, None, .165) if False else spitzhut_(k, TEER, T)
    with im_kopf(k), wichtig(k): platte(k, M_GOLD, [(math.sin(a) * .036, math.cos(a) * .036) for a in [.6 + 5.1 * i / 8 for i in range(9)]] + [(math.sin(a) * .024 + .01, math.cos(a) * .026) for a in [5.3 - 4.3 * i / 6 for i in range(7)]], .012, (0, .19, .088), (-.15, 0, 0), fase=0)
    arme(k, 'steht', enterbeil, lambda k, H: schild_(k, H, 'rund', (.13, .13), lambda r, a, x, y: WSS if math.sin(a * 3) > 0 else T, lambda k: kugel(k, M_GOLD, (0, 0, .02), .035, 7), rand=LED2), c=LEIN, auf=T, haut=HAUT2, schiene=None)
def enterbeil(k, H):
    with k.at(H, 0, 1, .5), wichtig(k): rohr(k, HOLZ2, [(0, -.12, 0, .013, .013), (0, .36, 0, .012, .012)], 7, 1); platte(k, STAHL, [(-.03, 0), (.03, 0), (.07, .09), (.0, .13), (-.07, .09)], .016, (0, .3, .01), (PI / 2, 0, 0)); rohr(k, STAHL2, [(0, .31, -.0, .018, .018), (0, .32, -.07, .012, .012), (0, .3, -.12, .003, .003)], 6, 1)
def schwreiter(k):
    """Sondertruppe: Schwarzer Reiter in geschwärztem Dreiviertelharnisch mit Radschlosspistole"""
    pferd(k, 0x28222a, 0x120e10); decke(k, T, ORA, .22, 0, .11, -.24); brustgurt(k, LED2, GOLD); holster(k); sattel(k); reiter_(k, 'reiter', pistole, None, lambda k: (hemd(k, SCHWP), kuerass(k, SCHWP, GOLD, True), krause(k), schaerpe(k, ORA), umhang(k, T, .26)), lambda k: (kopf(k, HAUT, None, 'kinn', haare=False), zischaegge(k, SCHWP, GOLD, T)), SCHWP, TINTE, c=SCHWP, auf=T, schiene=SCHWP, beide=lambda k, s: schulter(k, s, SCHWP, GOLD))
def pistole(k, H):
    with k.at(H, 0, 1, -.5), wichtig(k): rohr(k, HOLZ2, [(0, -.07, -.02, .016, .02), (0, .0, .0, .014, .018), (0, .03, .1, .013, .014)], 7, 1); rohr(k, STAHL2, [(0, .035, .02, .012, .012), (0, .05, .3, .01, .01), (0, .05, .305, .015, .015), (0, .05, .32, .015, .015)], 8, 1); kugel(k, M_GOLD, (0, -.08, -.025), .024, 6); dreh(k, M_GOLD, [(.022, 0), (.016, .01), (0, .012)], 8, p=(.014, .03, .05), r=(0, 0, -PI / 2))
FIG = volk(u_worker_f42=worker0, u_worker_f42_1=worker1, u_spear_f42=spear0, u_spear_f42_1=spear1, u_sword_f42=sword0, u_sword_f42_1=sword1, u_archer_f42=archer0, u_archer_f42_1=archer1, u_xbow_v42=xbow, u_scout_f42=scout, u_rider_f42=rider0, u_rider_f42_1=rider1, u_knight_f42=knight, u_healer_f42=healer, u_banner_f42=bannerm, u_gunner_f42=gunner, u_musk_v42=musk, u_skirm_v42=skirm, u_gren_v42=gren, u_drag_f42=drag, u_keg_f42=keg, u_guard_v42=guard, u_rep_f42=rep, u_cuir_v42=cuir, u_f42=staatmusk, u_sp42a_v42=geuse, u_sp42b_v42=schwreiter, reiter=('u_sp42b_v42',))
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(42, FIG)
