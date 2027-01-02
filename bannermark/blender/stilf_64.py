# Neuer Bildstil: Truppen der Seldschuken (Volk 64) aus stilkit.py: Zöpfe der Oghusen, Pelzmützen, Spitzhelme mit Pelzrand, Lamellen mit Türkis, quer geschlossene Reitröcke, rote Stiefel, Hornbogen, Ross und Wolf
#   Blender -b --factory-startup --python bannermark/blender/stilf_64.py [-- bild.png fern u_musk_v64 …]      danach: node bannermark/tools/pack.mjs st64 sh64
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
from stilextra_orient import z_achtstern, zoepfe, wulst, mantelsack, fest, zeichenschild, z_adler2, kalkan
S.GOLD = M_GOLD; TUERK, WEIN, OCKER, FILZ, NACHTS, MOOS = 0x2f9a9c, 0x8c3040, 0xd9a24a, 0xe8dcc6, 0x39343e, 0x66794a; HS, HO = HAUT, HAUT_OLIV; ROTST = 0xa63a30
def wichtig_(k, f):
    with wichtig(k): f()
def adler(k, H, r=.15, c=T, ring=None, reiter=False): zeichenschild(k, H, lambda k, g: z_adler2(k, g, M_GOLD if c == T else T), r, c, M_GOLD, reiter, ring)
def sternsch(k, H, r=.15, c=T, ring=None, reiter=False): zeichenschild(k, H, lambda k, g: z_achtstern(k, g, TUERK if c != TUERK else T, WEISS), r, c, None, reiter, ring)
def steppenhelm(k, pelz=FELL_BRAUN, schweif=T, c=STAHL, h=.25): spitzkappe(k, c, M_GOLD, pelz, KETTE, schweif, h)
def kaftan(k, c, c2, l=.1, guertel_=LED2, w=.148):
    """Reitrock der Steppe: quer geschlossen, breite Borte von der Schulter zur Hüfte"""
    mantelkleid(k, c, c2, l, w, weste=None, guertel_=guertel_); wichtig_(k, lambda: rohr(k, c2, [(.075, .5, .055, .016, .008), (.03, .44, .097, .018, .008), (-.045, .36, .108, .018, .008), (-.085, .3, .095, .016, .008)], 7, 2, mt(c2)))
def filzhut(k, c=FILZ, rand=FELL_BRAUN, band=T, h=.2, feder=None):
    """Hoher Filzhut der Oghusen mit Pelzkrempe und Stirnband"""
    kegelhut(k, c, .098, h, rand, band); feder and federnk(k, feder)
def federnk(k, c):
    with im_kopf(k): federn(k, [(c, .05, .17, .07, 1.1)])
def konya(k, stufe=0):
    """Speerträger aus Konya: Filzhut, Zöpfe, Hakenspeer; aufgewertet Lamellenpanzer"""
    haut = HO if not stufe else HS
    if stufe: kaftan(k, WEIN, T); lamellen(k, STAHL, TUERK); schaerpe(k, T)
    else: kaftan(k, T, FILZ); schaerpe(k, WEIN)
    stiefelbeine(k, FILZ, ROTST); kopf(k, haut, None, 'schnurr', haare=False); zoepfe(k, 0x2a1c16, .2, T if stufe else TUERK); steppenhelm(k) if stufe else pelzmuetze(k, FILZ, FELL_BRAUN, .22)
    arme(k, 'steht', lambda k, H: stange(k, H, 'partisane' if stufe else 'blatt', 1.08, .32, quaste=WEIN if not stufe else T), lambda k, H: sternsch(k, H, .145 if not stufe else .16, T if stufe else FILZ, TUERK if stufe else T), c=T if not stufe else WEIN, auf=FILZ if not stufe else M_GOLD, haut=haut, schiene=LED if not stufe else STAHL)
def kilidsch(k, stufe=0):
    """Schwertkämpfer mit Krummschwert; aufgewertet Schuppenrock und Adlerschild"""
    haut = HS if not stufe else HO; kettenhemd(k, KETTE, .14, T)
    if stufe: schuppen(k, STAHL, TUERK) if q(1, 0) else kuerass(k, STAHL, TUERK, False); schulterkragen(k, T, .15, .42, 0, M_GOLD)
    else: fellweste(k, T, .27, .0)
    schaerpe(k, WEIN if not stufe else T); stiefelbeine(k, TUERK if not stufe else WEIN, LED2 if not stufe else ROTST); kopf(k, haut, None, 'voll' if stufe else 'schnurr', haare=False); zoepfe(k, 0x1e1612, .2, T); steppenhelm(k, FELL_BRAUN if not stufe else FELL_GRAU, None if not stufe else T, h=.22 if not stufe else .27)
    arme(k, 'steht', lambda k, H: schwert(k, H, .48, 'krumm' if stufe else 'saebel'), lambda k, H: adler(k, H, .17, T, TUERK if stufe else None), c=KETTE, auf=T, haut=haut, schiene=STAHL if stufe else LED2, beide=(lambda k, s: schulter(k, s, STAHL, M_GOLD)) if stufe else None)
def merw(k, stufe=0):
    """Bogner aus Merw: türkiser Rock, Fellmütze; aufgewertet Lamellen und Helm"""
    haut = HS if not stufe else HO
    if stufe: kaftan(k, NACHTS, TUERK, .12); lamellen(k, M_BRONZE, T); schaerpe(k, T)
    else: kaftan(k, TUERK, T, .12, guertel_=T)
    koecher(k); stiefelbeine(k, FILZ if stufe else WEIN, LED2); kopf(k, haut, None, None if not stufe else 'schnurr', haare=False); zoepfe(k, 0x3a2418, .22, T); steppenhelm(k, FELL_GRAU, None) if stufe else pelzmuetze(k, T, FELL_BRAUN, .2)
    arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .35, ROTST), c=TUERK if not stufe else NACHTS, auf=T, haut=haut, schiene=LED2)
def tscharch(k):
    """Armbruster: Steppweste, Filzkappe mit Ohrklappen"""
    hemdrock(k, OCKER, T); steppwams(k, WEIN, T, .2); schaerpe(k, T); koecher(k); stiefelbeine(k, T, LED2); kopf(k, HO, None, 'schnurr', haare=False); zoepfe(k, 0x2a1c16, .18, T); pelzmuetze(k, WEIN, FELL_GRAU, .2); arme(k, 'armbrust', armbrust, None, c=OCKER, auf=T, haut=HO, schiene=LED2)
def buechse(k):
    """Linienschütze: weinroter Reitrock, weißer Turban um den Helm, Muskete"""
    kaftan(k, WEIN, T, .09, T); patronengurt(k, 1, LED2); stiefelbeine(k, FILZ, LED2); kopf(k, HS, None, 'schnurr', haare=False); zoepfe(k, 0x2a1c16, .18, T); filzhut(k, T, FELL_BRAUN, M_GOLD, .17); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ), None, c=WEIN, auf=T, haut=HS)
def bergjaeger(k):
    """Bergjäger mit Wolfsfell über Kopf und Schultern, gezogene Büchse"""
    hemdrock(k, MOOS, T); fellumhang(k, 0x8a8680, .3); riemen(k, 1, LED2, .034, o=.02); schaerpe(k, T); q(1, 0) and pulverhorn(k); q(1, 0) and tasche(k, 1); stiefelbeine(k, 0x6a5138, LED2); kopf(k, HAUT_BRAUN, None, 'voll', haare=False); tierkopf(k, 'wolf'); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'buechse', HOLZ2), None, c=MOOS, auf=T, haut=HAUT_BRAUN, schiene=LED2)
def kugelwerfer(k):
    """Feuerkugelwerfer: Lederpanzer, türkises Kopftuch, glühende Kugel"""
    kaftan(k, OCKER, T, .12); lederpanzer(k, LED2, TUERK); schaerpe(k, T); q(1, 0) and tasche(k, 1); stiefelbeine(k, T, LED2); kopf(k, HO, None, 'voll', haare=False); turban(k, TUERK, T, h=.8, tuch_=TUERK); arme(k, 'wurf', lambda k, H: granate(k, H, .05), None, c=OCKER, auf=T, haut=HO, hand=LED, schiene=LED2)
def rohrschuetze(k):
    """Rohrschütze im Filzmantel, Eisenkappe mit Pelz"""
    kaftan(k, FILZ, T, .05, WEIN); schulterkragen(k, T, .15, .42, 0, TUERK); q(1, 0) and pulverhorn(k); patronengurt(k, 1, LED); stiefelbeine(k, NACHTS, LED2); kopf(k, HAUT2, None, 'voll', haare=False); spitzkappe(k, 0x7a7f88, None, FELL_BRAUN, None, None, .18); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HOLZ, M_BRONZE), None, c=FILZ, auf=T, haut=HAUT2)
def adlerwache(k):
    """Wache des Doppeladlers: goldene Lamellen, Adler auf der Brust, hoher Helm mit Schweif"""
    kaftan(k, T, M_GOLD, .04, M_GOLD, .156); lamellen(k, M_GOLD, TUERK, 5); wichtig_(k, lambda: wappenbrust(k)); umhang(k, WEIN, .36); stiefelbeine(k, FILZ, ROTST); kopf(k, HO, None, 'schnurr', haare=False); zoepfe(k, 0x1e1612, .2, M_GOLD); steppenhelm(k, FELL_GRAU, T, M_GOLD, .3); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail', HOLZ2, M_GOLD), None, c=T, auf=M_GOLD, haut=HO, schiene=M_GOLD, w=1.04, beide=lambda k, s: schulter(k, s, M_GOLD, TUERK))
def wappenbrust(k): platte(k, T, [(-.045, -.05), (.0, -.07), (.045, -.05), (.05, .035), (-.05, .035)], .012, (0, .41, .125), (-.08, 0, 0)); platte(k, WEISS, [(-.036, .01), (-.012, -.02), (0, -.04), (.012, -.02), (.036, .01), (.016, .005), (.01, .024), (0, .008), (-.01, .024), (-.016, .005)], .01, (0, .412, .134), (-.08, 0, 0))
def seide(k):
    """Wächter der Seidenstraße: kurzer Rock, Fellmütze, gekreuzte Gurte, Repetierbüchse"""
    uniformrock(k, TUERK, T, riemen_=None, schoesse=True); patronengurt(k, 1, LED2); patronengurt(k, -1, LED2); schaerpe(k, T, False); rolle(k, 0, WEIN); stiefelbeine(k, NACHTS, LED2); kopf(k, HS, None, 'schnurr', haare=False); pelzmuetze(k, T, 0x3a302c, .21); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier'), None, c=TUERK, auf=T, haut=HS)
def sprenger(k): kaftan(k, NACHTS, T, .13); schuerze(k, LED3, .08, .13, .225, .125); stiefelbeine(k, OCKER, LED2); kopf(k, HAUT_BRAUN, None, 'voll', haare=False); filzhut(k, FILZ, None, T, .14); arme(k, 'fass', None, None, c=NACHTS, auf=T, haut=HAUT_BRAUN, hand=LED2); pulverfass(k)
def arbeiter(k, frau=0):
    """Steinmetz mit Filzkappe; aufgewertet eine Oghusin mit Zöpfen und hoher Haube"""
    if frau: robe(k, T, M_GOLD, .03, c2=WEIN, mitte=TUERK, guertel_=M_GOLD); fellweste(k, TUERK, .28, .0); stiefelbeine(k, FILZ, ROTST); kopf(k, HS, None, None, haare=True); zoepfe(k, 0x3a2418, .3, M_GOLD); filzhut(k, WEIN, M_GOLD, WEISS, .16); arme(k, 'haengt', None, None, c=T, auf=M_GOLD, haut=HS, schiene=None)
    else: hemdrock(k, FILZ, T); fellweste(k, 0x9a6f48, .27, .02); schuerze(k, LED3, .07, .08, .215, .12); schaerpe(k, T, False); stiefelbeine(k, TUERK, LED2); kopf(k, HO, None, 'schnurr', haare=False); pelzmuetze(k, T, FILZ, .18); arme(k, 'haengt', None, None, c=FILZ, auf=T, haut=HO, schiene=LED2)
def oghuse(k, stufe=0):
    """Oghusischer Reiter: Fellmütze, Zöpfe, Lanze; aufgewertet Lamellen und Helm"""
    haut = HS if not stufe else HO; pferd(k, 0xc08a50 if not stufe else 0x5a3a2a, 0x2a1c14); decke(k, TUERK if not stufe else T, T if not stufe else M_GOLD, .2, 3, quasten=WEIN); q(1, 0) and mantelsack(k, WEIN, FILZ); sattel(k, LED2); reitbeine(k, FILZ, ROTST)
    with sitz(k):
        kaftan(k, T, FILZ if not stufe else M_GOLD, .2)
        if stufe: lamellen(k, STAHL, TUERK, 5); umhang(k, T, .3)
        kopf(k, haut, None, 'schnurr', haare=False); zoepfe(k, 0x2a1c16, .22, TUERK); steppenhelm(k) if stufe else pelzmuetze(k, T, FELL_BRAUN, .21)
    arme_reiter(k, 'reiter', lambda k, H: (stange(k, H, 'blatt', 1.12, .34), wimpel(k, schaft(k, H, 1.0, .2, HOLZ, .0125))), lambda k, H: sternsch(k, H, .13, T if stufe else FILZ, TUERK, True), c=T, auf=FILZ if not stufe else M_GOLD, haut=haut, schiene=LED2)
def iqta(k):
    """Lehnsreiter: Schimmel, Kettenhemd, weiter Mantel, Streitkolben"""
    pferd(k, 0xe4ddd0, 0x8a8076); decke(k, WEIN, M_GOLD, .26, 5, .12, -.25, TUERK); q(1, 0) and brustgurt(k, LED2, M_GOLD, T); rossstirn(k, STAHL); sattel(k, LED2); reitbeine(k, TUERK, ROTST, STAHL)
    with sitz(k): kettenhemd(k, KETTE, .18, M_GOLD); schuppen(k, STAHL, STAHL2) if q(1, 0) else kuerass(k, STAHL, None, False); schaerpe(k, T, False); umhang(k, T, .36); kopf(k, HO, None, 'voll', haare=False); steppenhelm(k, FELL_BRAUN, T, h=.28)
    arme_reiter(k, 'reiter', fest(lambda k, H: stange(k, H, 'lang', 1.15, .33, quaste=T)), lambda k, H: adler(k, H, .155, T, TUERK, True), c=KETTE, auf=M_GOLD, haut=HO, schiene=STAHL, beide=lambda k, s: schulter(k, s, STAHL, M_GOLD))
def spaeher(k):
    """Falkenbote der Steppe: Falbe, Filzmantel, Horn"""
    pferd(k, 0xd9bd8a, 0x4a3626); decke(k, T, FILZ, .17); satteltaschen(k, WEIN, TUERK); sattel(k, LED); reitbeine(k, NACHTS, LED2)
    with sitz(k): kaftan(k, FILZ, TUERK, .2); umhang(k, T, .3); kopf(k, HS, None, None, haare=False); zoepfe(k, 0x3a2418, .2, T); pelzmuetze(k, TUERK, FELL_GRAU, .2)
    arme_reiter(k, 'zuegel', lambda k, H: horn(k, H, s=1.2), None, c=FILZ, auf=T, haut=HS, schiene=LED2)
def buechsenreiter(k):
    pferd(k, 0x6a4230, 0x1e1410); decke(k, T, TUERK, .19, 4); holster(k); brustgurt(k, LED2, None, TUERK); sattel(k, LED2); reitbeine(k, OCKER, LED2)
    with sitz(k): kaftan(k, NACHTS, T, .2, T); patronengurt(k, 1, LED); kopf(k, HAUT_BRAUN, None, 'schnurr', haare=False); filzhut(k, T, 0x3a302c, M_GOLD, .17)
    arme_reiter(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner', HOLZ), None, c=NACHTS, auf=T, haut=HAUT_BRAUN)
def spiegel(k):
    """Spiegelpanzer: runde Scheibe auf der Brust, Ross in Lamellen, Maskenhelm mit Schweif"""
    pferd(k, 0x3a2c28, 0x181210); panzerdecke(k, STAHL, TUERK); rossstirn(k, STAHL); decke(k, T, M_GOLD, .19, 4); sattel(k, WEIN); reitbeine(k, KETTE, ROTST, STAHL)
    with sitz(k): kettenhemd(k, KETTE, .19, T); q(1, 0) and lamellen(k, STAHL2, TUERK, 5); wichtig_(k, lambda: (dreh(k, M_GOLD, [(.062, 0), (.058, .014), (0, .02)], 16, mt(M_GOLD), (0, .41, .125), (PI / 2, 0, 0)), dreh(k, STAHL, [(.047, .014), (.04, .026), (0, .03)], 16, mt(STAHL), (0, .41, .125), (PI / 2, 0, 0)))); kopf(k, HO, None, None, haare=False); schleier(k, KETTE); steppenhelm(k, FELL_GRAU, T, h=.28)
    arme_reiter(k, 'zuegel', fest(lambda k, H: schwert(k, H, .54, 'krumm', an=.55)), None, c=KETTE, auf=M_GOLD, haut=HO, schiene=STAHL, beide=lambda k, s: schulter(k, s, STAHL, TUERK))
def fahne(k):
    """Bannerträger: Doppeladler auf Spielerfarbe, Rossschweif an der Spitze"""
    kaftan(k, TUERK, M_GOLD, .05, M_GOLD); schulterkragen(k, T, .15, .42, 0, M_GOLD); stiefelbeine(k, FILZ, ROTST); kopf(k, HO, None, 'voll', haare=False); zoepfe(k, 0x2a1c16, .2, T); steppenhelm(k, FELL_BRAUN, None, M_GOLD, .22)
    def tugh(k): dreh(k, M_GOLD, [(.016, -.02), (.03, .0), (.016, .02), (.03, .06), (0, .1)], 10); rohr(k, NACHTS, [(0, -.01, -.02, .02, .02), (0, -.03, -.05, .036, .036), (0, -.14, -.06, .034, .034), (0, -.24, -.06, .008, .008)], 8, 2, 'v', (1.1, .7))
    arme(k, 'steht', lambda k, H: banner(k, H, 'spitz', .46, .5, lambda k: z_adler2(k, .15, M_GOLD), spitze=tugh), None, c=TUERK, auf=M_GOLD, haut=HO)
def derwisch(k):
    """Heiler: weißes Gewand, hoher brauner Filzhut, grauer Bart, Kräuterkorb"""
    robe(k, WEISS, T, .0, mitte=None, guertel_=T); umhang(k, NACHTS, .38); wichtig_(k, lambda: [rohr(k, T, [(s * .07, .5, .07, .012, .008), (s * .075, .38, .1, .012, .008), (s * .08, .25, .115, .012, .008)], 6, 1, mt(T)) for s in (1, -1)]); stiefelbeine(k, WEISS, LED); kopf(k, HAUT2, None, 'voll', haare=False)
    with im_kopf(k): rohr(k, 0xb08a5c, [(0, .11, 0, .086, .09), (0, .15, 0, .085, .088), (0, .24, 0, .076, .078), (0, .3, 0, .062, .064), (0, .315, 0, .03, .03), (0, .318, 0, .004, .004)], 16, 2, 'v', (.88, 1.1)); wulst(k, TUERK, .128, .089, .016, .005, 0)
    heilertasche(k); arme(k, 'locker', lambda k, H: heilstab(k, H, art='ast'), korb, c=WEISS, auf=T, haut=HAUT2, schiene=None)
def ghulam(k):
    """Ghulam zu Pferd: Lamellen, Säbel in der Faust, Bogen im verzierten Köcher an der Seite"""
    pferd(k, 0x4a3028, 0x181210); decke(k, T, M_GOLD, .25, 5, .12, -.25, TUERK); brustgurt(k, WEIN, M_GOLD, T); rossstirn(k, M_GOLD); sattel(k, WEIN); reitbeine(k, TUERK, ROTST, STAHL); bogenkoecher(k)
    with sitz(k): kaftan(k, WEIN, M_GOLD, .2); lamellen(k, STAHL, M_GOLD) if q(1, 0) else kuerass(k, STAHL, None, False); umhang(k, T, .32); kopf(k, HO, None, 'schnurr', haare=False); zoepfe(k, 0x1e1612, .22, M_GOLD); steppenhelm(k, FELL_GRAU, T, M_GOLD, .28)
    arme_reiter(k, 'reiter', lambda k, H: schwert(k, H, .5, 'saebel'), lambda k, H: adler(k, H, .14, T, TUERK, True), c=WEIN, auf=M_GOLD, haut=HO, schiene=STAHL, beide=lambda k, s: schulter(k, s, STAHL, M_GOLD))
def bogenkoecher(k):
    with wichtig(k): rohr(k, LED2, [(-.17, .36, -.14, .03, .02), (-.175, .5, -.17, .042, .024), (-.175, .62, -.2, .05, .026)], 9, 1); rohr(k, M_GOLD, [(-.175, .6, -.195, .052, .028), (-.175, .625, -.2, .052, .028)], 9, 1); rohr(k, ROTST, [(-.175, .6, -.2, .012, .012), (-.18, .74, -.24, .012, .012), (-.18, .8, -.21, .008, .008)], 6, 2)
def turkmene(k):
    """Turkmenischer Reiterbogner: Wolfsfell, hohe Mütze, gespannter Bogen im Ritt"""
    pferd(k, 0xe0c48c, 0xf0e2c4); decke(k, T, WEIN, .17, 4, quasten=TUERK if q(1, 0) else None); q(1, 0) and mantelsack(k, TUERK, FILZ); sattel(k, LED); reitbeine(k, WEIN, LED2)
    with k.at((0, 0, 0), -.7):      # dreht sich im Sattel zur Seite und zielt
        with sitz(k): kaftan(k, OCKER, T, .2, T); fellumhang(k, 0x8a8680, .22); koecher(k); kopf(k, HS, None, 'schnurr', haare=False); zoepfe(k, 0x2a1c16, .24, T); pelzmuetze(k, T, 0x3a302c, .24, feder=WEISS)
        arme_reiter(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .33, ROTST), c=OCKER, auf=T, haut=HS, schiene=LED2)
def naphtha(k):
    """Naphthaschleuderer: Filzkapuze, Ledermaske, Stabschleuder mit Feuertopf, Topfgurt"""
    kaftan(k, 0x7c7468, T, .08, T); schuerze(k, LED2, .08, .13, .225, .13); wichtig_(k, lambda: [dreh(k, [0xa5552c, 0xbf6a3a, NACHTS], [(.012, -.035), (.032, -.005), (.014, .03), (0, .034)], 9, 'v', (x, y, .125)) for x, y in ((-.06, .44), (.0, .39), (.06, .34))]); stiefelbeine(k, NACHTS, LED2); kopf(k, HAUT_BRAUN, None, None, haare=False); schleier(k, LED2); kapuze(k, T, True, .04, 1.05); arme(k, 'wurf', lambda k, H: topf(k, H, 0x4a4650, TUERK, .056), None, c=0x7c7468, auf=T, haut=HAUT_BRAUN, hand=LED2, schiene=LED2)
FIG = volk(('u_f64', 'u_sp64a_v64'), u_f64=ghulam, u_spear_f64=konya, u_spear_f64_1=lambda k: konya(k, 1), u_sword_f64=kilidsch, u_sword_f64_1=lambda k: kilidsch(k, 1), u_archer_f64=merw, u_archer_f64_1=lambda k: merw(k, 1), u_xbow_v64=tscharch, u_musk_v64=buechse, u_skirm_v64=bergjaeger, u_gren_v64=kugelwerfer, u_gunner_f64=rohrschuetze, u_guard_v64=adlerwache, u_rep_f64=seide, u_keg_f64=sprenger, u_worker_f64=arbeiter, u_worker_f64_1=lambda k: arbeiter(k, 1),
    u_rider_f64=oghuse, u_rider_f64_1=lambda k: oghuse(k, 1), u_knight_f64=iqta, u_scout_f64=spaeher, u_drag_f64=buechsenreiter, u_cuir_v64=spiegel, u_banner_f64=fahne, u_healer_f64=derwisch, u_sp64a_v64=turkmene, u_sp64b_v64=naphtha)
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(64, FIG)
