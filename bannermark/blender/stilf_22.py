# Neuer Bildstil, Truppen von Polen-Litauen (Volk 22): bodenlange Żupane mit Schnurverschluss und breiter Schärpe, Lammfell- und Pelzmützen, Säbel; Flügelhusar mit zwei hohen Federbögen, Leopardenfell und langer Kopia, Haiduken, Lisowczyk als Bogenreiter
#   Ansehen: Blender -b --factory-startup --python bannermark/blender/stilf_22.py -- bild.png [fern] [musk …]
#   Bauen:   Blender -b --factory-startup --python bannermark/blender/stilf_22.py      danach: node bannermark/tools/pack.mjs st22 sh22
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
from stilf_33 import zpl, wichtig_, brust, ruecken, reiter_, ross, schild_, lanze
from stilf_31 import schnuere
S.GOLD = M_GOLD; GRENZE_[0] = (1660, 2380)      # etwas unter dem Erlaubten, damit die Datei mit 28 Figuren ins Maß passt
WSS, TINTE, KARM, SAFF, GRUEN, LEIN, HELL, BLAU, GELBST, LAMM, LAMMD, BRN = 0xf4efe4, 0x2b282c, 0xa83438, 0xe0a244, 0x5c7550, 0xe6d8bc, 0xf0d0b0, 0x46688f, 0xd9a13c, 0xc9bca8, 0x4a4440, 0x8a5f3e
ADL = [(.1, -.95), (.3, -.6), (.16, -.35), (.6, -.5), (.62, -.15), (1., -.1), (.98, .7), (.62, .3), (.34, .3), (.3, .62), (.12, .9)]
ADLER = ADL + [(-x, y) for x, y in reversed(ADL)]
def adler22(c=WSS, s=.1): return lambda k: wichtig_(k, lambda: zpl(k, ADLER, c, s))
def zupan(k, c=T, saum=GOLD, guert=KARM, l=.2, schnur=GOLD):
    """Langer Leibrock mit Schnurverschluss, Stehkragen und breiter Schärpe"""
    hemd(k, c); schoss(k, c, l, .165, .29, 6, .03, saum); schnur and schnuere(k, schnur); schaerpe(k, guert)
def kontusz(k, c=T, innen=SAFF, l=.24): zupan(k, innen, GOLD, KARM, l - .05); umhang(k, c, l + .04)
def stiefel(k, hose=KARM, c=GELBST): stiefelbeine(k, hose, c)
def lammfell(k, c=LAMMD, h=.2, feder=True):
    """Hohe Lammfellmütze mit Einschnitt vorn und Feder"""
    with im_kopf(k), wichtig(k): rohr(k, c, [(0, .1, 0, .088, .09), (0, .125, 0, .105, .107), (0, h - .02, 0, .1, .102), (0, h + .01, 0, .07, .07), (0, h + .015, 0, .01, .01)], q(20, 9), 2, 'v', (.85, 1.12), fold=lambda t, a: 1 + .05 * math.cos(a * 11 + math.sin(t * 9) * 2)); dreh(k, M_GOLD, [(.02, -.004), (.012, .01), (0, .016)], 8, p=(0, .165, .1), r=(PI / 2, 0, 0)); feder and federn(k, [(T, .02, .18, .07, 1.2), (WSS, -.015, .18, .07, 1.)])
def konfed(k, c=T, rand=LAMMD, feder=WSS):
    """Konfederatka: viereckiger Deckel über Lammfellrand"""
    with im_kopf(k), wichtig(k): rohr(k, rand, [(0, .1, 0, .088, .09), (0, .118, 0, .106, .107), (0, .14, 0, .1, .102), (0, .15, 0, .08, .08)], q(18, 8), 2, 'v', (.85, 1.12)); dreh(k, [c, c, c], [(.1, .135), (.14, .215), (0, .228)], 4, mt(c), r=(0, PI / 4, 0)); feder and federn(k, [(feder, .05, .15, .08, 1.25)])
def worker0(k):
    """Bauer: Leinenhemd über der Hose, bunter Gürtel, Strohhut"""
    hemd(k, LEIN); schoss(k, LEIN, .12, .145, .29, 6, .03, T); schaerpe(k, T, False); halstuch(k, T); beine(k, 0xc8b898, LED2, LEIN); kopf(k, HELL, None, 'schnurr', haare=False); haar(k, 'kurz'); hut(k, 0xe2c27a, T); arme(k, 'haengt', None, None, c=LEIN, auf=T, haut=HELL, schiene=None)
def worker1(k):
    """Krakauerin: gestreifter Rock, geschnürtes Mieder, Blumenkranz, Zopf"""
    robe(k, KARM, T, .03, WSS, guertel_=None); hemd(k, WSS); rohr(k, T, [(0, .29, 0, .112, .088), (0, .36, .002, .122, .098), (0, .42, .004, .128, .104)], q(18, 9), 2, 't'); schuerze(k, WSS, .065, .13); stiefelbeine(k, WSS, KARM); kopf(k, HELL, None, None, haare=False); haar(k, 'zopf', 0xb98a4a)
    with im_kopf(k): [kugel(k, (KARM, T, WSS, SAFF, 0x6a9a4a)[i % 5], (math.sin(a) * .088, .142 - .016 * math.cos(a), math.cos(a) * .09), .021, 5) for i, a in enumerate([j * TAU / q(11, 7) for j in range(q(11, 7))])]
    arme(k, 'haengt', None, None, c=WSS, auf=T, haut=HELL, schiene=None)
def spear0(k): hemdrock(k, LEIN, T); fellweste(k, LAMM); guertel(k, T); beine(k, 0xb8a888, LED2, LEIN); kopf(k, HAUT, None, 'voll', haare=False); lammfell(k, LAMMD, .18, False); arme(k, 'steht', lambda k, H: stange(k, H, 'blatt', 1.06, quaste=T), lambda k, H: schild_(k, H, 'rund', (.13, .13), T, lambda k: kugel(k, M_GOLD, (0, 0, .02), .03, 7), rand=LED2), c=LEIN, auf=T, schiene=None)
def spear1(k): zupan(k, KARM, T, T, .18); kuerass(k, STAHL, GOLD); stiefel(k, BLAU); kopf(k, HAUT, None, 'schnurr', haare=False); zischaegge(k, STAHL, GOLD, T); arme(k, 'steht', lambda k, H: stange(k, H, 'partisane', 1.28, quaste=T), None, c=KARM, auf=T, schiene=STAHL, beide=lambda k, s: schulterband(k, s, STAHL))
def sword0(k): steppwams(k, LEIN, T, .17); lederpanzer(k, BRN, LED2); guertel(k, LED2); beine(k, 0x8a7a62, LED2, LED); kopf(k, HELL, None, 'voll', haare=False); eisenhut(k); arme(k, 'steht', lambda k, H: schwert(k, H, .42, 'breit'), lambda k, H: schild_(k, H, 'wappen', (.115, .17), T, adler22(WSS, .085), rand=STAHL2), c=LEIN, auf=T, haut=HELL, schiene=LED)
def sword1(k): zupan(k, T, GOLD, KARM, .2); stiefel(k, KARM); scheide(k); kopf(k, HAUT, None, 'schnurr', haare=False); lammfell(k, LAMMD, .2); arme(k, 'steht', lambda k, H: schwert(k, H, .48, 'saebel', parier=GOLD), lambda k, H: schild_(k, H, 'tartsche', (.125, .16), KARM, adler22(WSS, .1), rand=GOLD), c=T, auf=GOLD, schiene=None, beide=lambda k, s: schulterband(k, s, STAHL))
def archer0(k): hemd(k, LEIN); schoss(k, LEIN, .12, .145, .29, 6, .03, T); lederpanzer(k, GRUEN, LED2); guertel(k, T); koecher(k); beine(k, 0x8a7a62, LED2, LEIN); kopf(k, HELL, None, None, haare=False); haar(k, 'lang'); pelzmuetze(k, T, FELL_BRAUN, .17); arme(k, 'bogen', pfeil, lambda k, H: bogen(k, H, .38), c=LEIN, auf=T, haut=HELL, schiene=LED)
def archer1(k): zupan(k, GRUEN, T, T, .17); schulterkragen(k, LAMMD, .15, .42); koecher(k); stiefel(k, 0x8a7a62, LED2); kopf(k, HAUT, None, 'schnurr', haare=False); zischaegge(k, STAHL, GOLD, T); arme(k, 'bogen', pfeil, lambda k, H: bogen(k, H, .42), c=GRUEN, auf=T, schiene=LED2)
def xbow(k): steppwams(k, BRN, T, .18); schulterkragen(k, T, .15, .42); guertel(k, LED2); tasche(k, 1); beine(k, 0x8a7a62, LED2, LED); kopf(k, HAUT2, None, 'voll', haare=False); eisenhut(k); arme(k, 'armbrust', armbrust, None, c=BRN, auf=T, schiene=LED)
def scout(k):
    """Tatarischer Lipka-Reiter: Steppmantel, spitze Fellmütze, kleines Steppenpferd"""
    ross(k, 0xc99a58, 0x3a2a1c, GRUEN, T, .16, 5, None); satteltaschen(k, LED3, T); reiter_(k, 'zuegel', lambda k, H: horn(k, H, s=1.4), None, lambda k: (hemdrock(k, SAFF, T), schaerpe(k, T), umhang(k, T, .24), koecher(k)), lambda k: (kopf(k, HAUT2, None, 'schnurr', haare=False), pelzmuetze(k, T, FELL_BRAUN, .24)), GRUEN, LED2, c=SAFF, auf=T, haut=HAUT2, schiene=None)
def rider0(k): ross(k, 0x8a5a34, 0x2a1a12, T, WSS, .2); reiter_(k, 'reiter', lambda k, H: lanze(k, H, 'blatt', 1.16, .3, T, .24, .12), None, lambda k: (hemd(k, LEIN), fellweste(k, LAMM), schaerpe(k, T)), lambda k: (kopf(k, HAUT, None, 'voll', haare=False), lammfell(k, LAMMD, .17, False)), 0x8a7a62, LED2, c=LEIN, auf=T, schiene=None)
def rider1(k):
    """Panzerreiter (Pancerny): Kettenhemd, runder Flechtschild, Kettenhaube, Spieß"""
    ross(k, 0x5a3e2c, 0x1a1210, T, GOLD, .24, 5); reiter_(k, 'reiter', lambda k, H: lanze(k, H, 'blatt', 1.28, .3, T, .26, .13), lambda k, H: schild_(k, H, 'rund', (.15, .15), lambda r, a, x, y: KARM if r > .6 else T, lambda k: kugel(k, M_GOLD, (0, 0, .02), .045, 9), True, GOLD), lambda k: (zupan(k, KARM, GOLD, T, .01, None), kettenhemd(k, KETTE, .1, GOLD), schaerpe(k, T)), lambda k: (kopf(k, HAUT, None, 'schnurr', haare=False), misiurka(k)), KARM, GELBST, c=KETTE, auf=KARM, schiene=STAHL)
def misiurka(k):
    with im_kopf(k), wichtig(k): haube(k, [KETTE, STAHL, STAHL, STAHL], [(.1, .085), (.1, .12), (.075, .17), (0, .188)], .02); rohr(k, KETTE, [(0, .12, -.03, .1, .078), (0, .06, -.045, .112, .07), (0, -.0, -.05, .13, .07)], q(16, 8), 2); federn(k, [(T, 0, .18, 0, 1.3)])
def leopard(k):
    """Leopardenfell über Schulter und Rücken"""
    umhang(k, 0xdca758, .3); schulterkragen(k, 0xe3b468, .158, .385, 5)
    if q(1, 0):
        n = 9
        for i in range(n): a = -1.9 + 3.8 * i / (n - 1); kugel(k, 0x4a2f20, (math.sin(a) * .15, .425 + .02 * (i % 2), math.cos(a) * .122), .0125, 5)
        for i in range(8): ruecken(k, lambda k: dreh(k, 0x4a2f20, [(.02, 0), (0, .006)], 7, p=(-.07 + .047 * (i % 4), .1 - .13 * (i // 4) - .03 * (i % 2), .012), r=(PI / 2, 0, 0)))
def fluegel(k, hoch=1., n=9):
    """Zwei gebogene Holzrahmen mit Federn, am Rückenpanzer befestigt; schlagen nach oben und vorn über die Schultern"""
    n = q(n, 5)
    for e in (1, -1):
        P = [(e * .07, .2, -.17), (e * .105, .45, -.215), (e * .14, .68, -.225), (e * .16, .88 * hoch, -.18), (e * .15, 1.03 * hoch, -.07), (e * .13, 1.08 * hoch, .05)]; f = lambda t: (lambda i, u: tuple(a + (b - a) * u for a, b in zip(P[i], P[i + 1])))(min(4, int(t * 5)), t * 5 - min(4, int(t * 5)))
        with wichtig(k): rohr(k, KARM, [(*p, .015, .015) for p in (P if q(1, 0) else P[::2] + P[-1:])], q(6, 4), q(2, 1)); kugel(k, M_GOLD, P[-1], .022, 6)
        for i in range(n):
            t = .16 + .84 * i / (n - 1); x, y, z = f(t); w = (-PI / 2 + .2 + 1.0 * t) * e; c = T if i % 3 == 2 else WSS
            with k.at((x, y, z), 0, 1, -.25 - .1 * t, w): platte(k, c, [(-.022, 0), (.022, 0), (.042, .1), (.032, .19), (0, .235), (-.032, .19), (-.042, .1)] if q(1, 0) else [(-.02, 0), (.02, 0), (.05, .15), (0, .235), (-.05, .15)], .01, (0, 0, 0), m='t' if c == T else 'v', fase=0)
def husar(k, farbe=0xe6ddd0, maehne=0xb0a594, L=1.5, gr=1.):
    pferd(k, farbe, maehne); decke(k, T, GOLD, .28, 0, .13, -.26); brustgurt(k, KARM, GOLD, T); q(1, 0) and rossstirn(k, STAHL); sattel(k); reiter_(k, 'reiter', lambda k, H: (stange(k, H, 'blatt', L, .32, holz=KARM, band=None), lanze(k, H, 'blatt', L, .3, T, .42, .15) if False else kopiefahne(k, H, L)), None, lambda k: (zupan(k, KARM, GOLD, T, .01, None), kuerass(k, STAHL, GOLD, True), leopard(k), fluegel(k, gr), q(1, 0) and brust(k, lambda k: wichtig_(k, lambda: zpl(k, [(-.02, .04), (.02, .04), (.02, .02), (.04, .02), (.04, -.02), (.02, -.02), (.02, -.05), (-.02, -.05), (-.02, -.02), (-.04, -.02), (-.04, .02), (-.02, .02)], M_GOLD)), .37, z=.02)), lambda k: (kopf(k, HAUT, None, 'schnurr', haare=False), szyszak(k)), KARM, GELBST, c=STAHL2, auf=T, schiene=STAHL, beide=lambda k, s: schulter(k, s, STAHL, GOLD))
def kopiefahne(k, H, L):
    """Langes, zweigeteiltes Fähnlein der Kopia und goldene Kugel am Griff"""
    b = (H[0], H[1] - .32 + L - .04, H[2]); [platte(k, c, [(0, 0), (.36, -.06 * 0 + y1), (.0, y2)], .006, (b[0], b[1], b[2] + .002 * i), (0, .5, 0), m='t' if c == T else 'v', fase=0) for i, (c, y1, y2) in enumerate(((WSS, -.035, -.08), (T, -.125, -.16)))] if False else None
    faces_(k, WSS, [b, (b[0] - .34, b[1] - .03, b[2] - .12), (b[0], b[1] - .08, b[2])]); faces_(k, T, [(b[0], b[1] - .08, b[2]), (b[0] - .34, b[1] - .125, b[2] - .12), (b[0], b[1] - .16, b[2])]); kugel(k, M_GOLD, (H[0], H[1] - .1, H[2]), .034, q(9, 6))
def faces_(k, c, P):
    """Dreieck als dünnes, beidseitig sichtbares Tuch"""
    with wichtig(k): platte_frei(k, c, P)
def platte_frei(k, c, P): a, b, d = P; rohr(k, c, [(a[0], (a[1] + d[1]) / 2, a[2], .004, abs(a[1] - d[1]) / 2), ((a[0] + b[0]) / 2, (a[1] + b[1] + d[1]) / 3 + .01, (a[2] + b[2]) / 2 + .015, .004, abs(a[1] - d[1]) / 3.4), (*b, .002, .002)], 4, 2, mt(c), up=(0, 0, 1) if False else (0, 1, 0))
def szyszak(k):
    """Husarenhelm: gerippte Glocke mit Kamm, Herzen in den Wangenklappen, Naseneisen, Nackenschienen"""
    zischaegge(k, STAHL, GOLD)
    with im_kopf(k), wichtig(k): rohr(k, M_GOLD, [(0, .12, .1, .005, .012), (0, .2, .07, .006, .024), (0, .235, 0, .006, .028), (0, .2, -.075, .006, .022), (0, .12, -.105, .004, .01)], 6, 2, up=(0, 0, 1)); federn(k, [(T, .03, .2, -.05, 1.25), (WSS, -.03, .2, -.05, 1.1)])
def f22(k): husar(k, 0xe8e0d4, 0xbcb2a2, 1.56, 1.06)
def knight(k):
    """Ritter des Kronheeres: voller Harnisch, Tartsche mit Adler, Schaller"""
    pferd(k, 0x5a3a2a, 0x1a1210); decke(k, T, WSS, .32, 5, .13, -.26, WSS); brustgurt(k, LED2, GOLD, T); q(1, 0) and rossstirn(k, STAHL); sattel(k); reiter_(k, 'reiter', lambda k, H: lanze(k, H, 'breit', 1.34, .3, T, .26, .13), lambda k, H: schild_(k, H, 'tartsche', (.13, .17), KARM, adler22(WSS, .11), True, GOLD), lambda k: (kettenhemd(k, KETTE, .2, GOLD), kuerass(k, STAHL, GOLD, True), schaerpe(k, T), umhang(k, T, .3)), lambda k: (kopf(k, HAUT, None, 'schnurr', haare=False), zischaegge(k, STAHL, GOLD, T)), STAHL2, c=STAHL2, auf=T, schiene=STAHL, beide=lambda k, s: schulter(k, s, STAHL, GOLD))
def healer(k):
    """Kräuterfrau: langer Rock, weißes Kopftuch, Wollumhang, Korb"""
    robe(k, 0x6a8a72, T, .03, WSS, guertel_=None); hemd(k, WSS); umhang(k, T, .28); schulterkragen(k, T, .15, .42); schuerze(k, WSS, .075, .16); brust(k, lambda k: zpl(k, [(-.012, .035), (.012, .035), (.012, .012), (.035, .012), (.035, -.012), (.012, -.012), (.012, -.035), (-.012, -.035), (-.012, -.012), (-.035, -.012), (-.035, .012), (-.012, .012)], LICHT), .36, z=.03); heilertasche(k); stiefelbeine(k, WSS, LED2); kopf(k, HELL, None, None, haare=False)
    with im_kopf(k): haube(k, [WSS, T, WSS, WSS], [(.096, .095), (.1, .118), (.088, .16), (0, .186)], .07)
    arme(k, 'locker', lambda k, H: heilstab(k, H, .62, 'licht'), lambda k, H: korb(k, H), c=WSS, auf=T, haut=HELL, schiene=None)
def bannerm(k): zupan(k, KARM, GOLD, T, .2); stiefel(k, T); scheide(k); umhang(k, T, .3); kopf(k, HAUT, None, 'schnurr', haare=False); konfed(k); arme(k, 'steht', lambda k, H: banner(k, H, 'zungen', .44, .5, adler22(WSS, .17), None, saum=GOLD), None, c=KARM, auf=GOLD, schiene=None)
def gunner(k): zupan(k, T, GOLD, SAFF, .15); patronengurt(k, 1, LED2); pulverhorn(k); stiefel(k, KARM, LED2); kopf(k, HAUT, None, 'voll', haare=False); barett(k, KARM, WSS); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HOLZ), None, c=T, auf=GOLD, schiene=None)
def musk(k):
    """Infanterist des fremden Autoraments: blauer Rock, Dreispitz"""
    uniformrock(k, WSS, T, GOLD, 'kreuz', LED2, weste=T, l=.1); stiefelbeine(k, WSS, TINTE, gamasche=TINTE); tasche(k, 1); kopf(k, HELL, None, 'schnurr', haare=False); haar(k, 'kurz'); konfed(k, KARM, LAMMD, WSS); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=WSS, auf=T, haut=HELL, schiene=None)
def skirm(k): hemdrock(k, GRUEN, T); fellweste(k, FELL_BRAUN); patronengurt(k, 1, LED); pulverhorn(k); schaerpe(k, T, False); beine(k, 0x8a7a62, LED2, LED); kopf(k, HAUT, None, 'voll', haare=False); pelzmuetze(k, T, FELL_GRAU, .18, True); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'buechse', HOLZ), None, c=GRUEN, auf=T, schiene=None)
def gren(k): uniformrock(k, T, KARM, GOLD, 'einzel', LED2, weste=WSS, l=.1); stiefelbeine(k, WSS, TINTE, gamasche=TINTE); tasche(k, 1); kopf(k, HAUT, None, 'schnurr', haare=False); lammfell(k, 0x2f2a2a, .17, False); arme(k, 'wurf', granate, None, c=T, auf=KARM, schiene=None)
def drag(k): ross(k, 0x6b4630, 0x1f1612, T, GOLD, .2, 0, None); holster(k); reiter_(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner'), None, lambda k: (hemdrock(k, BLAU, T), schnuere(k, WSS), schaerpe(k, T)), lambda k: (kopf(k, HELL, None, 'schnurr', haare=False), konfed(k)), KARM, LED2, c=BLAU, auf=T, haut=HELL, schiene=None)
def keg(k): hemd(k, LEIN); schoss(k, LEIN, .1, .14, .29, 6, .03, T); schuerze(k, LED, .07, .1); guertel(k, T); beine(k, 0x8a7a62, LED2, LEIN); kopf(k, HAUT2, None, 'voll', haare=False); lammfell(k, LAMM, .15, False); arme(k, 'fass', None, None, c=LEIN, auf=T, haut=HAUT2, schiene=None); pulverfass(k)
def guard(k):
    """Trabant der Krongarde: weißer Rock, Karmesin, hohe Lammfellmütze mit Federbusch"""
    uniformrock(k, KARM, T, GOLD, 'kreuz', WSS, weste=WSS, l=.1); schaerpe(k, T); umhang(k, T, .26); stiefelbeine(k, WSS, TINTE, gamasche=TINTE); tasche(k, 1); kopf(k, HAUT, None, 'schnurr', haare=False); lammfell(k, 0x2f2a2a, .22); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=KARM, auf=T, hand=WSS, schiene=None, beide=lambda k, s: epaulette(k, s, GOLD))
def rep(k): feldmantel(k, 0x6a737c, .06, GOLD, T, TINTE); patronengurt(k, 1); stiefelbeine(k, 0x6a737c, TINTE); tornister(k, 0x8a6a4a, T); schaerpe(k, T, False); kopf(k, HELL, None, 'schnurr', haare=False); konfed(k, 0x6a737c, T, None); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HOLZ), None, c=0x6a737c, auf=T, haut=HELL, schiene=None)
def cuir(k): pferd(k, 0x2f2522, 0x15100d); decke(k, KARM, GOLD, .24, 0, .11, -.24); brustgurt(k, LED2, GOLD); holster(k); sattel(k); reiter_(k, 'zuegel', lambda k, H: schwert(k, H, .52, 'saebel', an=.5, parier=GOLD), None, lambda k: (uniformrock(k, WSS, T, GOLD, None, schoesse=False, revers=False), kuerass(k, STAHL, GOLD, True), schaerpe(k, T), umhang(k, T, .28), brust(k, adler22(M_GOLD, .05), .42, z=.022)), lambda k: (kopf(k, HELL, None, 'schnurr', haare=False), szyszak(k)), WSS, TINTE, c=WSS, auf=T, haut=HELL, hand=WSS, schiene=None, beide=lambda k, s: epaulette(k, s, GOLD))
def haiduk(k):
    """Sondertruppe: Haiduk in Żupan mit Querschnüren und Filzmütze, Muskete und Säbel"""
    zupan(k, BLAU, T, T, .15, WSS); patronengurt(k, 1, LED2); scheide(k); stiefel(k, KARM, LED2); kopf(k, HAUT2, None, 'schnurr', haare=False); pelzmuetze(k, T, FELL_BRAUN, .2, True); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ), None, c=BLAU, auf=T, haut=HAUT2, schiene=None)
def haiduk1(k): zupan(k, BLAU, T, T, .15, WSS); kuerass(k, STAHL, GOLD); schaerpe(k, T); scheide(k); umhang(k, T, .24); stiefel(k, KARM, LED2); kopf(k, HAUT2, None, 'schnurr', haare=False); lammfell(k, LAMMD, .19); arme(k, 'steht', berdysch, None, c=BLAU, auf=T, haut=HAUT2, schiene=LED2)
def berdysch(k, H):
    """Langer Halbmond als Klinge, mit dem unteren Ende am Schaft befestigt"""
    L = .92; rohr(k, HOLZ2, [(H[0], H[1] - .3, H[2], .014, .014), (H[0], H[1] - .3 + L, H[2], .013, .013)], 7, 1); y = H[1] - .3 + L
    with k.at((H[0], y - .2, H[2]), .35), wichtig(k): platte(k, STAHL, [(.0, .1), (.0, -.13), (.05, -.16), (.095, -.06), (.105, .08), (.08, .22), (.02, .34), (.045, .2), (.045, .1)], .014, (0, 0, 0)); rohr(k, LED2, [(0, -.14, 0, .018, .018), (0, -.1, 0, .018, .018)], 6, 1); rohr(k, LED2, [(0, .07, 0, .018, .018), (0, .11, 0, .018, .018)], 6, 1)
    dreh(k, T, [(.02, 0), (.03, -.05), (.01, -.1)], 7, 't', p=(H[0], y - .4, H[2]))
def lisow(k):
    """Sondertruppe: Lisowczyk, leichter Bogenreiter in rotem Żupan mit Fellmütze, Köcher und Säbel"""
    ross(k, 0xd9b27a, 0xf0e4c8, T, GOLD, .18, 6, GOLD); reiter_(k, 'bogen', pfeil, lambda k, H: bogen(k, H, .42), lambda k: (zupan(k, KARM, GOLD, T, .01), koecher(k), umhang(k, T, .26)), lambda k: (kopf(k, HAUT, None, 'schnurr', haare=False), pelzmuetze(k, KARM, FELL_BRAUN, .2), im_kopf(k).__enter__(), federn(k, [(T, .04, .15, .08, 1.5)]), k.st.pop()), BLAU, GELBST, c=KARM, auf=T, schiene=LED2)
FIG = volk(u_worker_f22=worker0, u_worker_f22_1=worker1, u_spear_f22=spear0, u_spear_f22_1=spear1, u_sword_f22=sword0, u_sword_f22_1=sword1, u_archer_f22=archer0, u_archer_f22_1=archer1, u_xbow_f22=xbow, u_scout_f22=scout, u_rider_f22=rider0, u_rider_f22_1=rider1, u_knight_f22=knight, u_healer_f22=healer, u_banner_f22=bannerm, u_gunner_f22=gunner, u_musk_v22=musk, u_skirm_v22=skirm, u_gren_v22=gren, u_drag_f22=drag, u_keg_f22=keg, u_guard_v22=guard, u_rep_f22=rep, u_cuir_v22=cuir, u_f22=f22, u_sp22a_v22=haiduk, u_sp22a_v22_1=haiduk1, u_sp22b_v22=lisow, reiter=('u_f22', 'u_sp22b_v22'))
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(22, FIG)
