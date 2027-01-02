# Neuer Bildstil: Truppen der Gallier (Volk 34): karierte Hosen und Mäntel, Schnurrbärte, kalkweiß gestärktes Haar, lange Ovalschilde mit Spindel, Eberstandarte, Carnyx, Streitwagen
#   Blender -b --factory-startup --python bannermark/blender/stilf_34.py [-- bild.png fern u_musk_v34 …]      danach: node bannermark/tools/pack.mjs st34 sh34
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *; from stil import FEIN
from stilextra_antike import mager, karohose, torques, leute, grob, festbeine, wagenrad, gespann, z_eber, z_rad
S.GOLD = M_GOLD; OCKER, MOOS, WAID, CREME, TINTE, KALK, ROTBLOND, BLOND, BRAUN = 0xcf9440, 0x5f7a45, 0x46638a, 0xf0e6cc, 0x3a3330, 0xe9dcae, 0xb5602a, 0xd9a848, 0x6a4226
def lang(k, H, c=T, c2=CREME, art='pfahl', g=(.13, .235), reiter=False, zeichen=None):
    """Langer Ovalschild mit senkrechter Spindel und Eisenbuckel"""
    p = (-.1, H[1], H[2]) if reiter else (-.045, H[1] - .01, H[2] + .05); schild(k, p, 'oval', g, -1.05 if reiter else -.4, farben=muster(art, c, c2, OCKER), rand=LED2, buckel=None if zeichen else M_BRONZE, wolb=.03, zeichen=zeichen or (lambda k: with_(k, g)))
def with_(k, g):
    with wichtig(k): rohr(k, HOLZ, [(0, -g[1] * .8, .012, .006, .006), (0, -g[1] * .3, .03, .012, .012), (0, 0, .044, .024, .02), (0, g[1] * .3, .03, .012, .012), (0, g[1] * .8, .012, .006, .006)], 7, 2, up=(0, 0, 1)); kugel(k, STAHL, (0, 0, .05), (.036, .044, .026), 9)
def kelthelm(k, c=BRONZE, zier=None, zc=T, band=GOLD):
    """Gallischer Helm: runde Kappe mit Knopf, Nackenschirm, große Wangenklappen; zier = Federn 'federn', 'hoerner', 'eber', 'rad', 'busch'"""
    with im_kopf(k):
        haube(k, c, [(.086, .098), (.094, .105), (.091, .125), (.083, .158), (.06, .19), (.026, .206), (.016, .212)], .06); dreh(k, GOLD, [(.014, .208), (.02, .222), (.012, .236), (.018, .246), (0, .256)], 9); reifband(k, band, .116, .094, .013); wangen(k, tint(c, 1.08)); rohr(k, tint(c, .9), [(-.07, .09, -.07, .018, .005), (0, .075, -.118, .035, .006), (.07, .09, -.07, .018, .005)], 8, 2, up=(0, 1, 0))
        with wichtig(k):
            if zier == 'hoerner': [rohr(k, CREME, [(s * .075, .15, 0, .02, .02), (s * .125, .17, 0, .018, .018), (s * .15, .225, .005, .013, .013), (s * .14, .285, .01, .004, .004)], 8, 2) for s in (1, -1)]
            if zier == 'federn': federn(k, [(zc, s * .085, .15, -.01, .17) for s in (1, -1)])
            if zier == 'rad': dreh(k, M_GOLD, [(.04, -.008), (.06, -.008), (.06, .008), (.04, .008), (.04, -.008)], 14, p=(0, .3, 0), r=(PI / 2, 0, 0)); [rohr(k, M_GOLD, [(-math.cos(a) * .045, .3 - math.sin(a) * .045, 0, .005, .005), (math.cos(a) * .045, .3 + math.sin(a) * .045, 0, .005, .005)], 5, 1) for a in (0, PI / 2)]
            if zier == 'eber': rohr(k, M_GOLD, [(0, .262, -.085, .006, .01), (0, .27, -.06, .022, .026), (0, .272, 0, .026, .032), (0, .268, .05, .02, .024), (0, .258, .09, .009, .01)], 9, 2, up=(0, 1, 0)); [platte(k, zc, [(-.012, 0), (.012, 0), (0, .04)], .01, (0, .295, z), (0, PI / 2, 0)) for z in (-.05, -.02, .01, .04)]
            if zier == 'busch': rohr(k, zc, [(0, .245, 0, .012, .012), (0, .3, -.02, .026, .026), (0, .27, -.085, .028, .026), (0, .17, -.125, .022, .02), (0, .08, -.12, .005, .005)], 10, 3, mt(zc), (.8, 1.1))
def gaesate(k, stufe=0):
    """Gaisate: fast nackt, bemalt mit Waid, Kalkhaar, Halsring; aufgewertet Kettenhemd und Helm mit Rad"""
    if stufe: hemd(k, T); schoss(k, T, .15, .14, .29, 9, .05, OCKER); kettenhemd(k, KETTE, .23, GOLD); guertel(k, LED2); umhang(k, T, .3)
    else: nackt(k, HAUT); schaerpe(k, T, True); schoss(k, T, .2, .125, .285, 7, .05, CREME); [strang(k, WAID, [(s * .085, .47, .07), (s * .055, .44, .1), (s * .07, .4, .1), (s * .035, .385, .103)], .008) for s in (1, -1)]
    karohose(k, T, CREME) if stufe else barfuss(k, HAUT, hose=None, bemalt=WAID, schuh=LED2); kopf(k, HAUT, KALK if not stufe else ROTBLOND, 'schnurr', haare=False)
    kelthelm(k, BRONZE, 'rad') if stufe else haar(k, 'kamm', KALK); torques(k)
    arme(k, 'steht', lambda k, H: stange(k, H, 'fluegel' if stufe else 'breit', 1.1, .32, quaste=T), lambda k, H: lang(k, H, T, CREME if not stufe else OCKER, 'pfahl' if not stufe else 'viertel'), c=T if stufe else HAUT, auf=OCKER if stufe else None, haut=HAUT, schiene=M_GOLD if stufe else LED, w=1.03)
def langschwert_(k, stufe=0):
    """Langschwertkämpfer: kariertes Hemd, Bronzehelm; aufgewertet Hörnerhelm und Schuppen"""
    haut = HAUT2 if not stufe else HAUT; hemd(k, T); schoss(k, T, .14, .142, .29, 8, .06, CREME)
    if stufe: schuppen(k, BRONZE, tint(BRONZE, 1.2)); fellumhang(k, FELL_BRAUN, .3, False)
    else: lederpanzer(k, LED); karoband(k)
    guertel(k, LED2); scheide(k, .36); karohose(k, MOOS if not stufe else T, CREME); kopf(k, haut, ROTBLOND if not stufe else BLOND, 'schnurr' if not stufe else 'voll', haare=False); haar(k, 'zopf', ROTBLOND if not stufe else BLOND); kelthelm(k, BRONZE, 'hoerner' if stufe else None); torques(k)
    arme(k, 'steht', lambda k, H: schwert(k, H, .52, 'gerade', parier=M_BRONZE), lambda k, H: lang(k, H, T, OCKER if stufe else MOOS, 'quer' if not stufe else 'kreuz', (.125, .22)), c=T, auf=CREME, haut=haut, schiene=LED, beide=(lambda k, s: schulterfell(k, s, FELL_BRAUN)) if stufe else None)
def karoband(k, c=T, c2=CREME):
    """Karierter Schal quer über der Brust"""
    P = lambda u, v: (-.1 + .2 * u + .02 * (v - .5), .5 - .2 * u + .05 * (v - .5), vorn_z(.5 - .2 * u, 1.1) + .016); tuch(k, c, P, 8, 2, lambda u, v: c if (int(u * 8) + int(v * 2)) % 2 else c2)
def karomantel(k, c=T, c2=MOOS, l=.36):
    """Karierter Wollmantel (Sagum) über dem Rücken mit Fibel"""
    tuch(k, c, lambda u, v: ((u - .5) * (.2 + .16 * v), .525 - l * v, -.1 - .06 * v - .02 * math.cos((u - .5) * 9) * v + .06 * abs(u - .5) * 2 * (1 - v)), 10, 7, lambda u, v: c if (int(u * 10) // 2 + int(v * 7)) % 2 else c2); rohr(k, c, [(.05, .5, .078, .022, .018), (.105, .515, .03, .034, .026), (.09, .53, -.05, .036, .03), (0, .535, -.085, .036, .03), (-.09, .53, -.05, .036, .03), (-.105, .515, .03, .034, .026), (-.05, .5, .078, .022, .018)], 10, 2, mt(c), up=(0, 1, 0)); kugel(k, M_GOLD, (0, .49, .096), (.02, .02, .01), 9)
def rutene(k, stufe=0):
    """Bogner der Ruteni: Wolfsfell, Zopf; aufgewertet Bronzekappe und karierter Mantel"""
    haut = HAUT; hemd(k, MOOS if not stufe else T); schoss(k, MOOS if not stufe else T, .15, .14, .29, 8, .06, T if not stufe else OCKER); guertel(k, LED2); riemen(k, 1, LED2); koecher(k); karohose(k, T, CREME if not stufe else MOOS); kopf(k, haut, BRAUN if not stufe else ROTBLOND, 'schnurr' if stufe else None, haare=False)
    if stufe: karomantel(k); haar(k, 'zopf', ROTBLOND); kelthelm(k, BRONZE, 'federn', T)
    else: tierkopf(k, 'wolf'); schulterkragen(k, T, .15, .41, 7)
    arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .36, HOLZ2, 0xe6d8b4), c=MOOS if not stufe else T, auf=CREME, haut=haut, schiene=LED)
def jagdbogner(k):
    """Jagdbogner mit Armbrust: Kapuze mit Zacken, Felltasche"""
    hemd(k, OCKER); schoss(k, OCKER, .15, .14, .29, 8, .06, T); guertel(k, LED2); koecher(k); tasche(k, 1); karohose(k, MOOS, CREME); schulterkragen(k, T, .165, .38, 8, CREME); kopf(k, HAUT2, BRAUN, 'voll', haare=False); kapuze(k, T, False, spitz=.1); arme(k, 'armbrust', armbrust, None, c=OCKER, auf=T, haut=HAUT2, schiene=LED)
def bauer(k, frau=0):
    """Bauer mit Schnurrbart und Karohose; aufgewertet Bäuerin mit langen Zöpfen und kariertem Überwurf"""
    if frau: robe(k, MOOS, CREME, .04, w=.148, guertel_=M_GOLD); karorock_(k); stiefelbeine(k, CREME, LED2); karoband(k); torques(k); kopf(k, HAUT, ROTBLOND, None, haare=False); haar(k, 'zopf', ROTBLOND, band=T)
    else: nackt(k, HAUT2); fellweste(k, FELL_BRAUN); guertel(k, LED2); karohose(k, T, CREME); kopf(k, HAUT2, BLOND, 'schnurr', haare=False); haar(k, 'lang', BLOND, band=T)
    h = HAUT if frau else HAUT2; arme(k, 'haengt', None, None, c=T if frau else h, auf=CREME if frau else None, haut=h, schiene=M_GOLD if frau else LED)
def karorock_(k): karorock(k, T, MOOS, CREME, .1, .16, False)
def trimarkisia(k):
    """Trimarkisia-Reiter: Schimmel mit Karodecke, Kettenhemd, Helm mit Eber, Lanze und Langschild"""
    pferd(k, 0xe3d9c8, 0xcbb48c); decke(k, T, OCKER, .24, 5, .11, -.24, quasten=CREME); brustgurt(k, LED2, M_GOLD, T); rossstirn(k, BRONZE); sattel(k, LED3); reitbeine(k, MOOS, LED2)
    with sitz(k): hemdrock(k, T, CREME); kettenhemd(k, KETTE, .22, GOLD); guertel(k, LED2); umhang(k, T, .34); kopf(k, HAUT, BLOND, 'schnurr', haare=False); haar(k, 'lang', BLOND); kelthelm(k, M_GOLD, 'eber'); torques(k)
    arme_reiter(k, 'reiter', lambda k, H: stange(k, H, 'fluegel', 1.15, .34, quaste=T), lambda k, H: lang(k, H, T, CREME, 'viertel', (.11, .18), True), c=T, auf=CREME, schiene=M_GOLD, beide=lambda k, s: schulter(k, s, KETTE, GOLD))
def haeduer(k, stufe=0):
    """Reiter der Haeduer: kleines kräftiges Pferd, nackter Oberkörper und Mantel; aufgewertet Lederpanzer, Helm mit Busch"""
    haut = HAUT; pferd(k, 0xa8642f if not stufe else 0x5f4234, 0xe6cf9a if not stufe else 0x20150f); decke(k, T, CREME, .18, 4 if stufe else 0); brustgurt(k, LED2, BRONZE); sattel(k, LED); reitbeine(k, T if not stufe else MOOS, LED2)
    with sitz(k):
        if stufe: hemdrock(k, T, CREME); lederpanzer(k, LED3); umhang(k, OCKER, .3)
        else: nackt(k, haut); guertel(k, LED2); karomantel(k, T, MOOS, .34)
        kopf(k, haut, ROTBLOND if not stufe else BRAUN, 'schnurr' if not stufe else 'voll', haare=False); kelthelm(k, BRONZE, 'busch') if stufe else haar(k, 'kamm', KALK); torques(k)
    arme_reiter(k, 'reiter', lambda k, H: stange(k, H, 'breit', .98, .3), lambda k, H: lang(k, H, T, OCKER, 'pfahl', (.1, .165), True), c=T if stufe else haut, auf=CREME if stufe else None, haut=haut, schiene=M_GOLD)
def bote(k):
    """Späher: Kapuzenmantel, Jagdhorn, geschecktes Pferd"""
    pferd(k, 0x7a5236, 0xe8dcc0); decke(k, MOOS, T, .16); satteltaschen(k, LED3, T); sattel(k, LED); reitbeine(k, T, LED2)
    with sitz(k): hemdrock(k, CREME, MOOS); karomantel(k); kopf(k, HAUT2, ROTBLOND, 'voll', haare=False); kapuze(k, T, spitz=.12)
    arme_reiter(k, 'zuegel', lambda k, H: horn(k, H, ELFEN, M_BRONZE, 1.35), None, c=CREME, auf=MOOS, haut=HAUT2, schiene=LED)
def treverer(k):
    """Büchsenreiter der Treverer: Lederweste, Karoschal, Federhut"""
    pferd(k, 0x8f4f2c, 0x24160f); decke(k, T, OCKER, .2, 5); brustgurt(k, LED2, BRONZE, T); holster(k); sattel(k, LED3); reitbeine(k, MOOS, LED2)
    with sitz(k): hemdrock(k, T, CREME); fellweste(k, LED3, zottig=.0); patronengurt(k, 1); karoband(k); kopf(k, HAUT, BLOND, 'schnurr', haare=False); haar(k, 'lang', BLOND); schlapphut(k, 0x6a4a2c, T, CREME, .145)
    arme_reiter(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner'), None, c=T, auf=CREME, schiene=LED)
def kettenreiter(k):
    """Reiter im Kettenpanzer: Kürass über Ketten, Helm mit Flügelfedern, breiter Säbel"""
    pferd(k, 0x4a3b35, 0x1b1310); decke(k, T, CREME, .24, 0, .1, -.25); brustgurt(k, M_BRONZE, GOLD); rossstirn(k, STAHL); sattel(k, LED3); reitbeine(k, MOOS, TINTE, STAHL)
    with sitz(k): hemd(k, T); schoss(k, T, .2, .135, .285, 8, .05, OCKER); kettenhemd(k, KETTE, .24, GOLD); kuerass(k, STAHL2, GOLD, False); fellumhang(k, FELL_GRAU, .3, False); kopf(k, HAUT2, ROTBLOND, 'voll', haare=False); kelthelm(k, STAHL, 'federn', T); torques(k)
    arme_reiter(k, 'zuegel', lambda k, H: schwert(k, H, .52, 'breit', parier=M_BRONZE, an=.55), None, c=KETTE, auf=T, haut=HAUT2, schiene=STAHL, beide=lambda k, s: schulter(k, s, STAHL, GOLD))
def arverner(k):
    """Büchsenkrieger der Arverner: Rock in Spielerfarbe, Karohose, Helm mit Busch, Bajonett"""
    uniformrock(k, T, CREME, riemen_='kreuz', rc=LED, weste=OCKER); karohose(k, CREME, MOOS); tasche(k, 1); kopf(k, HAUT, BLOND, 'schnurr', haare=False); haar(k, 'zopf', BLOND); kelthelm(k, BRONZE, 'busch'); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=T, auf=CREME, schiene=LED)
def ardenner(k):
    """Waldläufer der Ardennen: Hirschgeweih an der Kapuze, Moosmantel, lange Büchse"""
    hemd(k, LED3); schoss(k, LED3, .14, .142, .29, 7, .06, T); fellumhang(k, MOOS, .34, False); guertel(k, LED2); patronengurt(k, 1, LED); pulverhorn(k); karohose(k, T, LED3); kopf(k, HAUT2, BRAUN, 'voll', haare=False); kapuze(k, MOOS, spitz=.05)
    with im_kopf(k), wichtig(k): [(rohr(k, 0xd9c49a, [(s * .05, .19, 0, .012, .012), (s * .1, .25, -.01, .011, .011), (s * .11, .33, .0, .004, .004)], 6, 2), rohr(k, 0xd9c49a, [(s * .085, .235, -.008, .009, .009), (s * .15, .27, .02, .003, .003)], 5, 1)) for s in (1, -1)]
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail', HOLZ), None, c=LED3, auf=T, haut=HAUT2, schiene=LED)
def handrohr(k):
    """Handrohrschütze: bloße Arme, Kettenkragen, schwere Lunte"""
    hemd(k, T); schoss(k, T, .15, .14, .29, 8, .06, CREME); lederpanzer(k, 0x7a5232); schulterkragen(k, KETTE, .15, .41); guertel(k, LED2); pulverhorn(k); karohose(k, OCKER, CREME); kopf(k, HAUT2, ROTBLOND, 'voll', haare=False); haar(k, 'kurz', ROTBLOND, band=T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HOLZ), None, c=HAUT2, haut=HAUT2, schiene=M_BRONZE)
def glutkorb(k):
    """Glutkorbwerfer: nackte Brust mit Waid, Flechtkorb voll Glut auf dem Rücken"""
    nackt(k, HAUT); guertel(k, LED2); riemen(k, 1, LED2); riemen(k, -1, LED2); schaerpe(k, T); karohose(k, T, CREME); strang(k, WAID, [(-.06, .47, .09), (0, .44, .106), (.06, .47, .09)], .008)
    dreh(k, [0xb08a52, 0x8a6638, 0xb08a52, 0x8a6638], [(.05, 0), (.066, .05), (.074, .1), (.08, .15), (.06, .15)], 11, p=(0, .33, -.16)); [kugel(k, GLUT, (x, .48, -.16 + z), .03, 7, 'g') for x, z in ((.03, .02), (-.03, 0), (0, -.03))]; kopf(k, HAUT, KALK, 'schnurr', haare=False); haar(k, 'kamm', KALK); torques(k); arme(k, 'wurf', lambda k, H: topf(k, H, 0x8a6638, T), None, c=HAUT, haut=HAUT, schiene=M_BRONZE, w=1.04)
def sprenger(k):
    """Bergmann mit Fass"""
    hemd(k, OCKER); schoss(k, OCKER, .16, .138, .29, 8, .06, T); schuerze(k, LED, .08, .125, .235, .122); guertel(k, LED2); riemen(k, 1, T, .036); karohose(k, T, CREME); kopf(k, HAUT2, BRAUN, 'voll', haare=False); haar(k, 'glatze', BRAUN, band=T); arme(k, 'fass', None, None, c=OCKER, auf=T, haut=HAUT2, schiene=LED, hand=LED2); pulverfass(k)
def eber_oben(k, s=1.):
    with wichtig(k), k.at((0, 0, 0), 0, s): rohr(k, M_GOLD, [(0, .08, -.13, .01, .014), (0, .09, -.1, .036, .042), (0, .1, 0, .042, .052), (0, .095, .075, .035, .042), (0, .075, .13, .016, .02), (0, .068, .145, .008, .01)], 9, 2, up=(0, 1, 0)); [platte(k, tint(M_GOLD, 1.2), [(-.018, 0), (.018, 0), (0, .06)], .012, (0, .135, z), (0, PI / 2, 0)) for z in (-.08, -.04, 0, .04)]; [rohr(k, M_GOLD, [(x, .07, z, .012, .012), (x, .0, z, .01, .01)], 5, 1) for x in (.022, -.022) for z in (-.07, .05)]; rohr(k, M_BRONZE, [(0, -.01, -.12, .012, .012), (0, -.01, .12, .012, .012)], 6, 1)
def traeger(k):
    """Eberstandarte: goldener Eber über dem Banner, Bärenfell"""
    hemdrock(k, T, OCKER); kettenhemd(k, KETTE, .22, GOLD); guertel(k, LED2); karohose(k, CREME, MOOS); kopf(k, HAUT, ROTBLOND, 'voll', haare=False); tierkopf(k, 'baer'); umhang(k, FELL_BRAUN, .3, kragen=False); torques(k); arme(k, 'steht', lambda k, H: banner(k, H, 'zungen', .44, .44, lambda k: z_eber(k, .17), eber_oben, c2=CREME), lambda k, H: lang(k, H, OCKER, T, 'pfahl', (.1, .18)), c=T, auf=OCKER, schiene=M_GOLD)
def druide(k):
    """Druide: weißes Gewand, Eichenkranz, langer Bart, goldene Sichel"""
    robe(k, WEISS, T, .0, w=.155, guertel_=M_GOLD); umhang(k, T, .36); stiefelbeine(k, WEISS, LED); heilertasche(k); kopf(k, HAUT, 0xe4dfd2, 'voll', haare=False); haar(k, 'lang', 0xe4dfd2); eichenlaub(k); rohr(k, 0xe4dfd2, [(0, .56, .085, .04, .02), (0, .5, .11, .045, .022), (0, .43, .12, .03, .016), (0, .38, .118, .006, .006)], 9, 2)
    def sichel(k, H): rohr(k, HOLZ, [(H[0], H[1] - .03, H[2] - .02, .01, .01), (H[0], H[1] + .05, H[2] + .02, .01, .01)], 6, 1); rohr(k, M_GOLD, [(H[0], H[1] + .05, H[2] + .02, .009, .004), (H[0] - .03, H[1] + .11, H[2] + .04, .012, .004), (H[0] - .01, H[1] + .16, H[2] + .07, .012, .004), (H[0] + .04, H[1] + .165, H[2] + .09, .003, .002)], 6, 2)
    arme(k, 'locker', lambda k, H: heilstab(k, H, art='ast'), sichel, c=WEISS, auf=T, schiene=None)
def bibracte(k):
    """Schildwache von Bibracte: goldener Helm mit Rad und Busch, Kettenrock, schwarzer Panzer, Bajonett"""
    hemdrock(k, T, GOLD); kettenhemd(k, KETTE, .2, GOLD); muskel(k, TINTE); guertel(k, M_GOLD); umhang(k, T, .42); karohose(k, T, OCKER); kopf(k, HAUT, BLOND, 'schnurr', haare=False); haar(k, 'lang', BLOND); kelthelm(k, M_GOLD, 'hoerner'); torques(k)
    with wichtig(k), k.at((0, .405, .088), 0, 1, -.06): z_rad(k, .055, M_GOLD)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=T, auf=GOLD, schiene=M_GOLD, w=1.04, beide=lambda k, s: schulter(k, s, TINTE, GOLD))
def vogesen(k):
    """Jäger der Vogesen: grüner Rock, Fellmütze, Repetierbüchse"""
    feldmantel(k, MOOS, .1, GOLD, T, LED2); patronengurt(k, 1); patronengurt(k, -1); karohose(k, T, CREME); kopf(k, HAUT2, ROTBLOND, 'voll', haare=False); pelzmuetze(k, T, FELL_BRAUN, .2, feder=CREME); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HOLZ), None, c=T, auf=MOOS, haut=HAUT2, schiene=None)
def carnyx(k, H):
    """Hohe Kriegstrompete mit Eberkopf, Mundstück unten"""
    with wichtig(k): rohr(k, M_BRONZE, [(H[0], H[1] - .06, H[2] + .05, .011, .011), (H[0] + .01, H[1] + .3, H[2] + .06, .013, .013), (H[0] + .01, H[1] + .78, H[2] + .05, .017, .017), (H[0] + .01, H[1] + .86, H[2] + .075, .024, .024), (H[0] + .01, H[1] + .88, H[2] + .12, .036, .04), (H[0] + .01, H[1] + .86, H[2] + .19, .034, .036), (H[0] + .01, H[1] + .84, H[2] + .25, .022, .022), (H[0] + .01, H[1] + .84, H[2] + .27, .026, .026)], 9, 2); [rohr(k, tint(M_BRONZE, 1.2), [(H[0] + .01 + s * .02, H[1] + .9, H[2] + .1, .012, .005), (H[0] + .01 + s * .06, H[1] + .95, H[2] + .07, .003, .002)], 5, 1) for s in (1, -1)]; [platte(k, T, [(-.02, 0), (.02, 0), (0, .06)], .012, (H[0] + .01, H[1] + .91 - .02 * i, H[2] + .11 - .05 * i), (-.5 * i, PI / 2, 0)) for i in range(3)]; [kugel(k, ROT, (H[0] + .01 + s * .032, H[1] + .885, H[2] + .15), .009, 6) for s in (1, -1)]
    tuch(k, T, lambda u, v: (H[0] + .02 + .2 * u, H[1] + .68 - .2 * v * (1 - .5 * u), H[2] + .05 + .02 * math.sin(u * 7)), 5, 3)
def carnyxblaeser(k):
    """Carnyxbläser: bloßer Oberkörper mit Waid, karierter Mantel, hoher Eberkopf"""
    nackt(k, HAUT); guertel(k, M_GOLD); karomantel(k, T, OCKER, .38); strang(k, WAID, [(-.05, .41, .1), (0, .38, .106), (.05, .41, .1)], .008); karohose(k, T, CREME); kopf(k, HAUT, KALK, 'schnurr', haare=False); haar(k, 'kamm', KALK); torques(k); arme(k, 'steht', carnyx, None, c=HAUT, haut=HAUT, schiene=M_GOLD, w=1.05)
def soldurier(k):
    """Soldurier: geschworener Gefolgsmann, schwerer Kettenpanzer, größter Schild mit Eber, breites Schwert"""
    hemdrock(k, T, GOLD); kettenhemd(k, KETTE, .18, GOLD); guertel(k, M_GOLD); fellumhang(k, 0x4a3a30, .36); scheide(k, .36); karohose(k, OCKER, T); kopf(k, HAUT2, ROTBLOND, 'voll', haare=False); kelthelm(k, STAHL, 'eber', T, M_GOLD); torques(k)
    arme(k, 'steht', lambda k, H: schwert(k, H, .54, 'breit', parier=M_GOLD), lambda k, H: schild(k, (-.045, H[1] - .0, H[2] + .05), 'oval', (.145, .255), farben=muster('ring', T, OCKER), rand=M_GOLD, buckel=None, wolb=.02, zeichen=lambda k: with_eber(k)), c=KETTE, auf=T, haut=HAUT2, schiene=M_GOLD, w=1.05, beide=lambda k, s: schulterfell(k, s, 0x4a3a30))
def with_eber(k):
    with wichtig(k): z_eber(k, .125, CREME)
# ---------- Streitwagen: Zweispänner mit Flechtbögen; Achse z −.52, Pferde bei z +.2 ----------
ZW = -.52
def wagen(k):
    def zier(k, x): decke(k, T, OCKER, .16, 4 if FEIN[0] else 0, .1, -.2); FEIN[0] and brustgurt(k, LED2, M_BRONZE)
    gespann(k, ((.17, 0xe2d6c0, 0xb89a6a), (-.17, 0x9a5f34, 0x2a1d16)), .2, zier, (ZW + .2, .27), HOLZ2)
    with k.at((0, 0, ZW)):
        k.box(HOLZ, (0, .235, .02), (.52, .04, .6), b=0); k.beam(HOLZ2, (-.33, .25, 0), (.33, .25, 0), .045, .045, 0)
        for s in (1, -1):
            for z, c in ((-.15, T), (.14, OCKER)):
                A = [(s * .255, .26 + math.sin(a) * .27, z + math.cos(a) * .15) for a in [j / 7 * PI for j in range(8)]]; rohr(k, HOLZ2, [(*p, .016, .016) for p in A], 6, 1, up=(1, 0, 0)); m = [(s * .252, .26, z)]; gitter(k, [[(s * .25, y, z - .13 + .065 * i) for i in range(5)] for y in (.27, .34, .41, .48)], lambda j, i, c=c: (c if (i + j) % 2 else CREME), False, (s, 0, 0), True)
        [(stange(k, (-.23 + i * .05, .5, -.24), 'blatt', .55, .25, lehn=-.12 + .06 * i)) for i in range(2)]
    [wagenrad(k, i, (s * .335, .25, ZW), .25, 6, HOLZ) for i, s in enumerate((1, -1))]
    for s in (1, -1): strang(k, LED2, [(s * .05, .58, ZW + .36), (s * .1, .62, -.1), (s * .17, .66, .5)], .006, 4)
def lenker(k): leute(k, (0, .27, ZW + .2), 0, lambda k: (hemd(k, OCKER), schoss(k, OCKER, .16, .13, .29, 7, .05, T), karoband(k), [rohr(k, MOOS, [(s * .05, .25, .02, .05, .05), (s * .08, .22, .13, .045, .045), (s * .08, .08, .17, .035, .036)], 8, 1) for s in (1, -1)], kopf(k, HAUT2, BRAUN, 'schnurr', haare=False), haar(k, 'lang', BRAUN, band=T)), 'zuegel', None, None, .88, .2, c=OCKER, auf=T, haut=HAUT2)
def kriegswagen(k):
    wagen(k); lenker(k)
    with k.at((0, .225, ZW - .12)):
        festbeine(k, MOOS); hemdrock(k, T, CREME); kettenhemd(k, KETTE, .22, GOLD); guertel(k, M_GOLD); umhang(k, T, .32); kopf(k, HAUT, BLOND, 'schnurr', haare=False); haar(k, 'lang', BLOND); kelthelm(k, M_GOLD, 'federn', T); torques(k)
        arme(k, 'steht', lambda k, H: stange(k, H, 'fluegel', 1.05, .3, quaste=T), lambda k, H: lang(k, H, T, CREME, 'viertel', (.12, .2)), c=T, auf=CREME, haut=HAUT, schiene=M_GOLD)
def wagen_leer(k):
    wagen(k)
    with k.at((0, .27 - .2 * .88, ZW + .2), 0, .88):
        hemd(k, OCKER); schoss(k, OCKER, .16, .13, .29, 7, .05, T); karoband(k); [rohr(k, MOOS, [(s * .05, .25, .02, .05, .05), (s * .08, .22, .13, .045, .045), (s * .08, .08, .17, .035, .036)], 8, 1) for s in (1, -1)]; kopf(k, HAUT2, BRAUN, 'schnurr', haare=False); haar(k, 'lang', BRAUN, band=T); arme(k, 'zuegel', None, None, c=OCKER, auf=T, haut=HAUT2)
FIG = volk(('u_f34', 'u_f34_1'), u_spear_f34=gaesate, u_spear_f34_1=lambda k: gaesate(k, 1), u_sword_f34=langschwert_, u_sword_f34_1=lambda k: langschwert_(k, 1), u_archer_f34=rutene, u_archer_f34_1=lambda k: rutene(k, 1), u_xbow_v34=jagdbogner, u_worker_f34=bauer, u_worker_f34_1=lambda k: bauer(k, 1), u_knight_f34=trimarkisia, u_rider_f34=haeduer, u_rider_f34_1=lambda k: haeduer(k, 1),
    u_scout_f34=bote, u_drag_f34=treverer, u_cuir_v34=kettenreiter, u_musk_v34=arverner, u_skirm_v34=ardenner, u_gunner_f34=handrohr, u_gren_v34=glutkorb, u_keg_f34=sprenger, u_banner_f34=traeger, u_healer_f34=druide, u_guard_v34=bibracte, u_rep_f34=vogesen, u_sp34a_v34=carnyxblaeser, u_sp34b_v34=soldurier, u_f34=kriegswagen, u_f34_1=wagen_leer)
FIG = {n: mager(f, .79, .9) for n, f in FIG.items()}
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(34, FIG)
