# Neuer Bildstil: Truppen von Mali (Volk 19) aus stilkit.py: weite Gewänder mit gestickter Brust (Boubou), Bogolan-Stoffe, runde Kappen, gewickelte Gesichtstücher, gesteppte Reiterpanzer, Lederschilde, Goldschmuck
#   Blender -b --factory-startup --python bannermark/blender/stilf_19.py [-- bild.png fern u_musk_v19 …]      danach: node bannermark/tools/pack.mjs st19 sh19
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
from stilextra_orient import z_scheibe, pagri, dhal, steppdecke, kora, fest, zeichenschild, mantelsack
S.GOLD = M_GOLD; S.GRENZE[False] = (1740, 2530); INDIGO, OCKER, ROTE, BOGO, CREME, KOLA, GRASG = 0x35518c, 0xe2ab33, 0xa8402c, 0x5a3a28, 0xf0e4cb, 0x8a4a2c, 0x6f8a4a; HD, HB, HT = HAUT_DUNKEL, HAUT_BRAUN, HAUT_TIEF
def knauf(k, c, p, r, m=None): kugel(k, c, p, (r, r, r), 7, m or mt(c))
def wichtig_(k, f):
    with wichtig(k): f()
def hut(k, C, P, n=16, dy=.055):
    """Kopfbedeckung aus Ringen; jede Farbe bekommt ihren eigenen Stoff (Spielerfarbe und Metall gemischt)"""
    for i, c in enumerate(C): dreh(k, c, [(r, y + dy) for r, y in P[i:i + 2]], n, mt(c))
def boubou(k, c, c2, l=.05, w=.175, stick=M_GOLD, off=True):
    """Weites Überkleid mit offenen Ärmelbahnen und Stickerei auf der Brust"""
    robe(k, c, c2, l, w=w, guertel_=None); hemd(k, c, 1.12, 1.14, unten=.26)
    for s in (1, -1): rohr(k, c, [(s * .1, .5, .0, .05, .06), (s * .17, .4, .0, .035, .11), (s * .185, .27, .0, .025, .125), (s * .175, .17, .0, .015, .12)], 9, 2, mt(c)); q(1, 0) and rohr(k, c2, [(s * .177, .19, .0, .02, .123), (s * .175, .165, .0, .017, .121)], 9, 1, mt(c2))
    wichtig_(k, lambda: (platte(k, stick, [(-.045, .07), (.045, .07), (.05, -.02), (.025, -.085), (0, -.1), (-.025, -.085), (-.05, -.02)], .012, (0, .42, .125), (-.12, 0, 0)), platte(k, c2, [(-.024, .05), (.024, .05), (.026, -.015), (0, -.06), (-.026, -.015)], .01, (0, .42, .134), (-.12, 0, 0))))
def kittel(k, c, c2=T, art='zick'):
    """Kriegerhemd aus Streifenstoff, seitlich offen, mit Muster am Saum"""
    hemdrock(k, c, c2); wichtig_(k, lambda: [rohr(k, c2, [(x, .5, .085, .012, .006), (x, .4, .12, .012, .006), (x, .3, .118, .012, .006)], 6, 2, mt(c2)) for x in ((-.06, 0, .06) if q(1, 0) else (0,))])
def kappe(k, c=T, c2=M_GOLD, h=.1):
    """Runde bestickte Kappe (Kufi)"""
    with im_kopf(k): hut(k, [c2, c2, c, c], [(.13, .03), (.134, .065), (.131, .066), (.118, .066 + h * .6), (0, .066 + h)]); q(1, 0) and [knauf(k, c2, (math.sin(a) * .126, .15, math.cos(a) * .126), .013) for a in [i / 8 * TAU for i in range(8)]]
def phryg(k, c, c2=T):
    """Jägermütze der Donso: zwei Zipfel, Amulette"""
    with im_kopf(k):
        hut(k, [c2, c2, c, c], [(.128, .015), (.132, .055), (.13, .056), (.07, .15), (0, .18)], 14); [rohr(k, c, [(s * .07, .15, 0, .05, .045), (s * .13, .18, -.01, .032, .03), (s * .175, .17, -.01, .006, .006)], 7, 2, mt(c)) for s in (1, -1)]
        with wichtig(k): [dreh(k, LED2 if i % 2 else CREME, [(.017, 0), (.017, .01), (0, .013)], 7, 'v', (math.sin(a) * .131, .09, math.cos(a) * .131), (PI / 2, 0, -a)) for i, a in enumerate((-.8, -.3, .3, .8))]
def tuchhelm(k, c=CREME, c2=T, spitz=True):
    """Wattierter Helm mit Nackenschutz und Federbusch"""
    with im_kopf(k): hut(k, [c2, c, c2, c, M_GOLD], [(.131, .02), (.134, .055), (.124, .1), (.088, .15), (.03, .19), (.008, .24)], 16, .05); rohr(k, c, [(0, .07, -.07, .11, .05), (0, -.06, -.085, .115, .04), (0, -.14, -.085, .12, .03)], 10, 2, mt(c)); spitz and federn_(k)
def federn_(k): [rohr(k, c, [(x * .3, .2, 0, .018, .018), (x, .265, -.02, .032, .018), (x * 2.2, .28, -.05, .006, .006)], 6, 2, mt(c)) for x, c in ((.045, T), (-.045, T), (0, WEISS))]
def gesichtstuch(k, c, c2=None):
    """Gewickeltes Tuch der Wüstenreiter: Mund und Nase verhüllt"""
    schleier(k, c2 or c); pagri(k, c, c2 or c, ende=True)
def amulette(k, n=3):
    wichtig_(k, lambda: [platte(k, KOLA if i % 2 else M_GOLD, [(-.018, -.018), (.018, -.018), (.018, .018), (-.018, .018)], .012, (x, .4 - .03 * (1 - abs(i - 1)), .128), (-.1, 0, PI / 4)) for i, x in enumerate((-.055, 0, .055))]); strang(k, LED2, [(-.08, .5, .06), (-.055, .41, .12), (0, .375, .13), (.055, .41, .12), (.08, .5, .06)], .007, 5)
def lederschild(k, H, r=.17, c=FELL_BRAUN, c2=T, reiter=False, hoch=False):
    """Großer Lederschild mit Farbfeld und Buckel"""
    dhal(k, H, r, c2, LED2, reiter=reiter, ring=CREME, rand=c if c != FELL_BRAUN else KOLA)
def tamba(k, stufe=0):
    """Speerträger: nackte Schulter und Wickelrock; aufgewertet Steppwams und Tuchhelm"""
    haut = HD if not stufe else HB
    if stufe: steppwams(k, CREME, T, .15); schaerpe(k, T); pluderhose(k, ROTE, LED, False, .9)
    else: nackt(k, haut); wickelrock(k, T, CREME, .14); riemen(k, 1, LED2, .034); amulette(k); barfuss(k, haut, None, M_GOLD, LED)
    kopf(k, haut, None, None if not stufe else 'schnurr', haare=not stufe); tuchhelm(k, CREME, T) if stufe else haar(k, 'kurz', band=OCKER)
    arme(k, 'steht', lambda k, H: stange(k, H, 'blatt' if not stufe else 'partisane', 1.1, .34, quaste=ROTE), lambda k, H: lederschild(k, H, .18), c=haut if not stufe else CREME, auf=T if stufe else None, haut=haut, schiene=M_GOLD)
def sofa(k, stufe=0):
    """Schwertkämpfer: gelber Kittel, gerades Langschwert; aufgewertet Kettenhemd unter dem Überwurf"""
    haut = HT if not stufe else HD
    if stufe: kettenhemd(k, KETTE, .15, T); hemd(k, T, 1.15, 1.18, unten=.27); guertel(k, LED2); pluderhose(k, OCKER, LED, False, 1.)
    else: kittel(k, OCKER, T); guertel(k, LED2); pluderhose(k, BOGO, LED, False, .9)
    amulette(k); kopf(k, haut, None, 'voll' if not stufe else None, haare=False); (nasenhelm(k, STAHL, M_GOLD) if stufe else kappe(k, T))
    arme(k, 'steht', lambda k, H: schwert(k, H, .5, 'gerade' if not stufe else 'breit'), lambda k, H: lederschild(k, H, .165), c=OCKER if not stufe else KETTE, auf=T, haut=haut, schiene=LED2 if not stufe else STAHL)
def donso(k, stufe=0):
    """Jägerbogner: Bogolan-Hemd, Zipfelmütze mit Amuletten; aufgewertet Leopardenfell"""
    haut = HD if not stufe else HT; kittel(k, BOGO, CREME) if not stufe else kittel(k, T, CREME); stufe and fellumhang(k, 0xdca650, .28); stufe and wichtig_(k, lambda: [knauf(k, 0x4a2c1c, (x, y, z), .016, mt(0x4a2c1c)) for x, y, z in ((.07, .44, -.12), (-.06, .42, -.125), (0, .35, -.13), (.08, .31, -.125), (-.08, .3, -.125), (0, .46, -.12))]); guertel(k, LED2); koecher(k); amulette(k); beine(k, 0x8a6a44, LED); schaerpe(k, T, False) if not stufe else None
    kopf(k, haut, None, 'voll' if stufe else None, haare=False); phryg(k, BOGO if not stufe else OCKER, T); arme(k, 'bogen', pfeil, lambda k, H: bogen(k, H, .4) if not stufe else bogen(k, H, .41), c=BOGO if not stufe else T, auf=T if not stufe else CREME, haut=haut, schiene=LED)
def schwerbogner(k): steppwams(k, ROTE, M_GOLD, .17); lederpanzer(k, LED2, M_GOLD); koecher(k); schaerpe(k, T); pluderhose(k, CREME, LED, False, .9); kopf(k, HD, None, 'schnurr', haare=False); tuchhelm(k, T, CREME); arme(k, 'bogen', pfeil, lambda k, H: bogen(k, H, .4), c=ROTE, auf=T, haut=HD, schiene=STAHL, w=1.04)
def marfa(k):
    """Liniensoldat mit Marfa: cremefarbener Boubou, Patronengurt, Kappe"""
    boubou(k, CREME, T, .1, .16); schaerpe(k, T); patronengurt(k, 1, LED2); q(1, 0) and pulverhorn(k); pluderhose(k, CREME, LED, False, .7); kopf(k, HB, None, 'schnurr', haare=False); kappe(k, T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ), None, c=CREME, auf=T, haut=HB)
def donso_b(k):
    """Büchsenjäger: Hyänenfell, grünes Bogolan, Hörnerhut"""
    kittel(k, GRASG, CREME); fellumhang(k, FELL_GRAU, .24); guertel(k, LED2); tasche(k, 1); amulette(k); schaerpe(k, T, False); beine(k, BOGO, LED); kopf(k, HT, None, 'voll', haare=False); phryg(k, KOLA, T); wichtig_(k, lambda: hoernchen(k)); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'buechse', HOLZ2), None, c=GRASG, auf=T, haut=HT, schiene=LED2)
def hoernchen(k):
    with im_kopf(k): [rohr(k, 0x3a2c26, [(s * .04, .2, .03, .016, .016), (s * .07, .28, .0, .013, .013), (s * .06, .36, .03, .004, .004)], 6, 2) for s in (1, -1)]
def kalebasse(k): hemdrock(k, INDIGO, CREME); schuerze(k, LED2, .08, .13, .225, .125); riemen(k, 1, LED, .036); tasche(k, 1); schaerpe(k, T, False); pluderhose(k, BOGO, LED, False, .8); kopf(k, HD, None, None, haare=False); gesichtstuch(k, T, INDIGO); arme(k, 'wurf', lambda k, H: topf(k, H, 0xc98a3c, BOGO, .058), None, c=INDIGO, auf=T, haut=HD, hand=LED2, schiene=LED2)
def marfaschuetze(k): boubou(k, OCKER, ROTE, .12, .155, M_GOLD); guertel(k, LED2); q(1, 0) and pulverhorn(k); patronengurt(k, -1, LED2); pluderhose(k, T, LED, False, .8); kopf(k, HT, None, 'voll', haare=False); pagri(k, T, OCKER); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', 0x7a3a24), None, c=OCKER, auf=T, haut=HT)
def garde(k):
    """Garde des Mansa: Boubou in Spielerfarbe, Goldpektoral, Federkrone"""
    boubou(k, T, M_GOLD, .04, .175, M_GOLD); perlenkragen(k, (M_GOLD, ROTE, M_GOLD)) ; schaerpe(k, M_GOLD); wichtig_(k, lambda: dreh(k, [M_GOLD, 0xf7d774], [(.05, 0), (.048, .012), (0, .02)], 16, mt(M_GOLD), (0, .39, .135), (PI / 2, 0, 0))); pluderhose(k, CREME, LED, False, .8); kopf(k, HD, None, None, haare=False); kappe(k, M_GOLD, T, .12); wichtig_(k, lambda: krone_(k)); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ2, M_GOLD), None, c=T, auf=M_GOLD, haut=HD, schiene=M_GOLD, w=1.04)
def krone_(k):
    with im_kopf(k): [rohr(k, c, [(math.sin(a) * .09, .15, math.cos(a) * .09 - .02, .014, .014), (math.sin(a) * .15, .28, math.cos(a) * .05 - .04, .026, .012), (math.sin(a) * .2, .35, -.06, .005, .005)], 6, 2, mt(c)) for a, c in ((-1.1, T), (-.4, WEISS), (.4, WEISS), (1.1, T))]
def repet(k): uniformrock(k, T, CREME, riemen_=LED2, schoesse=True); patronengurt(k, 1, LED2); patronengurt(k, -1, LED2); tornister(k, LED, CREME); stiefelbeine(k, CREME, LED2); kopf(k, HD, None, 'schnurr', haare=False); kappe(k, ROTE, M_GOLD, .14); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier'), None, c=T, auf=CREME, haut=HD)
def sprenger(k): nackt(k, HT); wickelrock(k, ROTE, T, .15); schuerze(k, LED2, .07, .08, .215, .126); riemen(k, -1, LED, .036); schaerpe(k, T, False); barfuss(k, HT, None, None, LED); kopf(k, HT, None, 'voll', haare=False); pagri(k, CREME, T); arme(k, 'fass', None, None, c=HT, haut=HT, hand=LED2); pulverfass(k)
def arbeiter(k, frau=0):
    """Goldwäscher mit weitem Strohhut; aufgewertet eine Händlerin mit gebundenem Kopftuch und Goldohrringen"""
    if frau: robe(k, OCKER, ROTE, .03, guertel_=T); schulterkragen(k, T, .15, .44); perlenkragen(k, (M_GOLD, ROTE, M_GOLD), .11); barfuss(k, HD, None, M_GOLD, LED); kopf(k, HD, None, None, haare=False); kopfwickel(k, T, OCKER); arme(k, 'haengt', None, None, c=HD, haut=HD, schiene=M_GOLD)
    else: kittel(k, CREME, T); schaerpe(k, T); tasche(k, 1); barfuss(k, HB, BOGO, None, LED); kopf(k, HB, None, 'voll', haare=False); kegelhut(k, STROH, .15, .115, ROTE); arme(k, 'haengt', None, None, c=CREME, auf=T, haut=HB, schiene=None)
def kopfwickel(k, c, c2):
    with im_kopf(k): hut(k, [c2, c, c, c], [(.126, .02), (.132, .05), (.14, .1), (.095, .17), (0, .185)], 14); [rohr(k, c, [(s * .01, .17, .11, .02, .02), (s * .075, .2, .11, .04, .02), (s * .12, .165, .1, .01, .01)], 7, 2, mt(c)) for s in (1, -1)]; wichtig_(k, lambda: [dreh(k, M_GOLD, [(.01, -.02), (.025, 0), (.01, .02)], 9, mt(M_GOLD), (s * .135, -.09, .01), (0, 0, PI / 2)) for s in (1, -1)])
def savanne(k, stufe=0):
    """Savannenreiter: Lanze, Lederschild, wehender Boubou; aufgewertet Farari mit Helm und Kette"""
    haut = HD if not stufe else HT; pferd(k, 0xb07a44 if not stufe else 0x3a2a24, 0x2a1810); decke(k, ROTE if not stufe else T, T if not stufe else M_GOLD, .2, 5, quasten=OCKER); brustgurt(k, ROTE, M_GOLD, T); sattel(k, LED2); reitbeine(k, CREME, LED)
    with sitz(k):
        if stufe: kettenhemd(k, KETTE, .18, T); hemd(k, T, 1.15, 1.18, unten=.27); umhang(k, OCKER, .32)
        else: hemdrock(k, CREME, T); umhang(k, T, .3); amulette(k)
        schaerpe(k, T, False); kopf(k, haut, None, None if not stufe else 'voll', haare=False); tuchhelm(k, T, M_GOLD) if stufe else gesichtstuch(k, T, CREME)
    arme_reiter(k, 'reiter', lambda k, H: stange(k, H, 'blatt', 1.12, .34, quaste=ROTE), lambda k, H: lederschild(k, H, .135, reiter=True), c=CREME if not stufe else KETTE, auf=T, haut=haut, schiene=LED2)
def farari(k):
    """Schwerer Reiter des Mansa: Schimmel mit Steppdecke, Goldhelm"""
    pferd(k, 0xe9e1d4, 0xb8b0a4); steppdecke(k, ROTE, CREME, M_GOLD); decke(k, T, M_GOLD, .2, 5); rossstirn(k, M_GOLD); sattel(k, LED2); reitbeine(k, KETTE, LED, STAHL)
    with sitz(k): kuerass(k, M_GOLD, None, False); schaerpe(k, T, False); umhang(k, T, .34); kopf(k, HD, None, 'schnurr', haare=False); nasenhelm(k, M_GOLD, T); wichtig_(k, lambda: federn_2(k))
    arme_reiter(k, 'reiter', fest(lambda k, H: stange(k, H, 'partisane', 1.12, .33, quaste=T)), lambda k, H: lederschild(k, H, .145, reiter=True), c=KETTE, auf=M_GOLD, haut=HD, schiene=M_GOLD, beide=lambda k, s: schulter(k, s, M_GOLD, T))
def federn_2(k):
    with im_kopf(k): federn_(k)
def bote(k):
    """Kundschafter auf schnellem Wüstenpferd, blaues Gesichtstuch, Horn"""
    pferd(k, 0xd9b27c, 0xf0e4cc); decke(k, CREME, T, .17); satteltaschen(k, KOLA, OCKER); sattel(k, LED); reitbeine(k, INDIGO, LED)
    with sitz(k): hemdrock(k, INDIGO, T); umhang(k, T, .28); guertel(k, LED2); kopf(k, HB, None, None, haare=False); gesichtstuch(k, INDIGO, T)
    arme_reiter(k, 'zuegel', lambda k, H: horn(k, H, s=1.25), None, c=INDIGO, auf=T, haut=HB, schiene=None)
def marfareiter(k):
    pferd(k, 0x8a5230, 0x2a1810); decke(k, T, OCKER, .19, 4); brustgurt(k, LED2, None, OCKER); holster(k); sattel(k, LED2); reitbeine(k, BOGO, LED2)
    with sitz(k): kittel(k, OCKER, T); patronengurt(k, 1, LED2); guertel(k, LED2); kopf(k, HT, None, 'voll', haare=False); pagri(k, T, CREME)
    arme_reiter(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner', HOLZ), None, c=OCKER, auf=T, haut=HT)
def lifidi(k):
    """Lifidi: Ross und Reiter in bunt gestepptem Panzer"""
    pferd(k, 0x3a2c28, 0x181214); steppdecke(k, T, OCKER, CREME); rossstirn(k, M_GOLD); sattel(k, LED2); reitbeine(k, CREME, LED, STAHL)
    with sitz(k): steppwams(k, CREME, T, .2); hemd(k, OCKER, 1.14, 1.16, unten=.34); schaerpe(k, T, False); kopf(k, HD, None, None, haare=False); tuchhelm(k, T, OCKER)
    arme_reiter(k, 'reiter', fest(lambda k, H: stange(k, H, 'blatt', 1.12, .34, quaste=T)), None, c=CREME, auf=T, haut=HD, schiene=M_GOLD, beide=lambda k, s: schulter(k, s, CREME, T))
def panzerlanzer(k):
    """Panzerlanzer: lange Stoßlanze, Kettenhemd, Rautensteppdecke"""
    pferd(k, 0xa8693a, 0x2a1810); steppdecke(k, OCKER, T, ROTE); rossstirn(k, STAHL); sattel(k, LED2); reitbeine(k, KETTE, LED, STAHL)
    with sitz(k): kettenhemd(k, KETTE, .18, T); hemd(k, T, 1.15, 1.18, unten=.27); q(1, 0) and amulette(k); umhang(k, ROTE, .3); kopf(k, HT, None, 'voll', haare=False); nasenhelm(k, STAHL, M_GOLD); wichtig_(k, lambda: federn_2(k))
    arme_reiter(k, 'reiter', lambda k, H: (stange(k, H, 'lang', 1.28, .34), wimpel(k, schaft(k, H, 1.12, .2, HOLZ, .0125))), lambda k, H: lederschild(k, H, .135, reiter=True), c=KETTE, auf=T, haut=HT, schiene=STAHL, beide=lambda k, s: schulter(k, s, STAHL, M_GOLD))
def bannertraeger(k): boubou(k, CREME, M_GOLD, .05, .17); schaerpe(k, T); pluderhose(k, CREME, LED, False, .8); kopf(k, HD, None, None, haare=False); kappe(k, T, M_GOLD, .12); arme(k, 'steht', lambda k, H: banner(k, H, 'zungen', .5, .42, lambda k: z_scheibe(k, .14, M_GOLD)), None, c=CREME, auf=T, haut=HD)
def heiler(k): boubou(k, 0xe9dcc2, T, .02, .165, T); amulette(k); barfuss(k, HT, None, None, LED); kopf(k, HT, None, 'voll', haare=False); pagri(k, CREME, T); heilertasche(k); arme(k, 'locker', lambda k, H: heilstab(k, H, art='ast'), korb, c=0xe9dcc2, auf=T, haut=HT, schiene=None)
def jeli(k):
    """Jeli: Sänger und Geschichtenbewahrer mit Kora, großer Boubou"""
    boubou(k, T, M_GOLD, .02, .18); schaerpe(k, OCKER); pluderhose(k, CREME, LED, False, .7); kopf(k, HD, None, 'schnurr', haare=False); kappe(k, M_GOLD, ROTE, .13); kora(k); arme(k, 'locker', None, None, c=T, auf=M_GOLD, haut=HD, schiene=None)
def feuerpfeil(k):
    """Feuerpfeilbogner: rußgeschwärzter Schurz, brennender Pfeil"""
    nackt(k, HT); wickelrock(k, T, ROTE, .13); lederpanzer(k, LED2, M_GOLD); koecher(k); riemen(k, -1, LED, .034); barfuss(k, HT, None, M_GOLD, LED); kopf(k, HT, None, None, haare=False); pagri(k, ROTE, T)
    arme(k, 'bogen', lambda k, H: (pfeil(k, H), flamme_(k, H)), lambda k, H: bogen(k, H, .4), c=HT, haut=HT, schiene=M_GOLD)
def flamme_(k, H):
    with wichtig(k): flamme(k, (H[0] - .2, H[1] + .005, H[2] + .28), .85)
FIG = volk(('u_f19',), u_f19=panzerlanzer, u_spear_f19=tamba, u_spear_f19_1=lambda k: tamba(k, 1), u_sword_f19=sofa, u_sword_f19_1=lambda k: sofa(k, 1), u_archer_f19=donso, u_archer_f19_1=lambda k: donso(k, 1), u_xbow_f19=schwerbogner, u_musk_v19=marfa, u_skirm_v19=donso_b, u_gren_v19=kalebasse, u_gunner_f19=marfaschuetze, u_guard_v19=garde, u_rep_f19=repet, u_keg_f19=sprenger, u_worker_f19=arbeiter, u_worker_f19_1=lambda k: arbeiter(k, 1),
    u_rider_f19=savanne, u_rider_f19_1=lambda k: savanne(k, 1), u_knight_f19=farari, u_scout_f19=bote, u_drag_f19=marfareiter, u_cuir_v19=lifidi, u_banner_f19=bannertraeger, u_healer_f19=heiler, u_sp19a_v19=jeli, u_sp19b_v19=feuerpfeil)
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(19, FIG)
