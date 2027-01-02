# Neuer Bildstil: Truppen der Makedonen (Volk 38): phrygische Helme mit vorgebogener Kuppe, die flache Kausia der Hirten, 16-strahliger Stern auf kleinen Schilden, meterlange Sarissen, Hetairen im weißen Leinenpanzer
#   Blender -b --factory-startup --python bannermark/blender/stilf_38.py [-- bild.png fern u_musk_v38 …]      danach: node bannermark/tools/pack.mjs st38 sh38
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
from stilextra_antike import mager, exomis, himation, zeichenschild, z_stern
S.GOLD = M_GOLD; KRAPP, KRAPP2, SAFRAN, CREME, TINTE, SILBER = 0x93303c, 0x5f2029, 0xdf9a36, 0xf3e9d4, 0x33303c, 0xc3ccd6      # Krapprot und Safran nur als Zweitfarben
def st(k, H, r=.14, reiter=False, **kw): zeichenschild(k, H, z_stern, r, reiter=reiter, zr=.8, **kw)
def kausia(k, c=CREME, band=T, r=.135):
    """Kausia: flache breite Filzmütze der Makedonen, wie ein Pilz"""
    with im_kopf(k): haube(k, [tint(c, .7), c, c, tint(c, 1.06), tint(c, 1.06)], [(.088, .112), (r, .126), (r * 1.03, .15), (r * .8, .184), (0, .198)], .0, .0); reifband(k, band, .112, .0905, .024)
    with im_kopf(k): strang(k, band, [(.03, .11, -.09), (.05, .03, -.12), (.045, -.05, -.125)], .01, 5, mt(band)); strang(k, band, [(-.03, .11, -.09), (-.045, .04, -.12), (-.06, -.02, -.125)], .01, 5, mt(band))
def phryger(k, c=BRONZE, kamm=None, seiten=None, band=GOLD):
    """Hoher phrygischer Helm: Kuppe rollt nach vorn, Stirnkrempe, Kamm längs oder Federn an den Seiten"""
    with im_kopf(k):
        haube(k, c, [(.085, .098), (.0935, .105), (.09, .125), (.083, .155), (.07, .185)], .06); rohr(k, c, [(0, .175, -.004, .071, .073), (0, .215, -.014, .058, .066), (0, .255, -.004, .043, .052), (0, .28, .028, .034, .036), (0, .272, .066, .025, .025), (0, .25, .08, .012, .012)], 14, 3, mt(c), (.92, 1.14)); rohr(k, tint(c, 1.2), [(-.092, .112, .012, .005, .011), (-.055, .122, .08, .006, .013), (0, .13, .102, .007, .016), (.055, .122, .08, .006, .013), (.092, .112, .012, .005, .011)], 8, 2, up=(0, 1, 0)); wangen(k, tint(c, 1.06)); reifband(k, band, .128, .0925, .009)
        if kamm is not None: rohr(k, kamm, [(0, .285, .06, .012, .012), (0, .325, .03, .017, .026), (0, .32, -.04, .02, .034), (0, .255, -.1, .02, .034), (0, .15, -.13, .018, .028), (0, .05, -.125, .006, .008)], 10, 3, mt(kamm), (.8, 1.12))
    if seiten is not None:
        with im_kopf(k), wichtig(k): federn(k, [(seiten, s * .085, .17, -.01, .15) for s in (1, -1)])
def boeoter(k, c=BRONZE, kranz=True):
    """Böotischer Reiterhelm: gewellte breite Krempe, goldener Kranz"""
    with im_kopf(k):
        n = 24; P = lambda r, y, o: [(math.sin(a) * r, y + o * math.cos(2 * a) + .012 * math.cos(a), math.cos(a) * r * 1.06) for a in [i / n * TAU for i in range(n)]]; A, B = P(.084, .118, 0), P(.142, .088, -.026); F = [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)]; faces(k, A + B, F, [rgb(tint(c, 1.1 if i % 2 else 1.0)) for i in range(n)]); faces(k, A + B, [f[::-1] for f in F], [rgb(tint(c, .6))] * n)
        haube(k, c, [(.087, .108), (.089, .14), (.07, .182), (.036, .206), (0, .212)], .02)
    kranz and lorbeer(k, M_GOLD)
def axios(k, stufe=0):
    """Speerträger vom Axios: Safranrock und Leinenpanzer, kleiner Sternschild; aufgewertet Bronzepanzer und Kamm"""
    haut = HAUT_OLIV if stufe else HAUT2; hemdrock(k, T, SAFRAN)
    if stufe: muskel(k, BRONZE); streifen(k, WEISS, GOLD); umhang(k, KRAPP, .3)
    else: leinenpanzer(k, CREME, T)
    sandalen(k, haut, BRONZE if stufe else None); kopf(k, haut, None, None if stufe else 'voll', haare=False); phryger(k, BRONZE, T if stufe else None)
    arme(k, 'steht', lambda k, H: stange(k, H, 'breit' if stufe else 'blatt', 1.18 if stufe else 1.02, .32, quaste=T if stufe else None), lambda k, H: st(k, H, .15 if stufe else .14, ring=CREME if stufe else None), c=T, auf=SAFRAN if not stufe else GOLD, haut=haut, schiene=BRONZE if stufe else LED, beide=(lambda k, s: schulter(k, s, BRONZE, GOLD)) if stufe else None)
def silberschild(k, stufe=0):
    """Silberschild (Argyraspide): blanker Silberschild mit Stern, graue Veteranenbärte, Kopis"""
    haut = HAUT; hemdrock(k, T, CREME)
    if stufe: schuppen(k, SILBER, tint(SILBER, 1.15)); streifen(k, KRAPP, GOLD); umhang(k, T, .3)
    else: leinenpanzer(k, KRAPP, SILBER)
    sandalen(k, haut, STAHL); kopf(k, haut, 0x9b958c, 'voll', haare=False); phryger(k, STAHL, WEISS if stufe else None, None if stufe else T)
    arme(k, 'steht', lambda k, H: schwert(k, H, .38 + .03 * stufe, 'krumm', parier=GOLD), lambda k, H: zeichenschild(k, H, lambda k, r: z_stern(k, r, KRAPP), .165, c=SILBER, rand=STAHL, ring=T, zr=.8), c=T, auf=WEISS, haut=haut, schiene=STAHL, beide=(lambda k, s: schulter(k, s, STAHL, GOLD)) if stufe else None)
def agrianer(k, stufe=0):
    """Bogner aus Agrianien: Fuchsfellmütze und bunter Thrakermantel; aufgewertet Kausia und Schuppen"""
    haut = HAUT if not stufe else HAUT2
    if stufe: hemdrock(k, T, GOLD); schuppen(k, BRONZE, tint(BRONZE, 1.2), .3, .5, 4)
    else: hemdrock(k, CREME, T); schulterkragen(k, T, .158, .37, 7, SAFRAN); guertel(k, LED2)
    riemen(k, 1, LED2); koecher(k); stiefelbeine(k, CREME if not stufe else KRAPP, LED3, FELL_HELL); kopf(k, haut, None, 'voll' if not stufe else 'schnurr', haare=False)
    if stufe: kausia(k, CREME, T)
    else: tierkopf(k, 'wolf', 0xb0703a)
    arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .33, HOLZ2), c=T if stufe else CREME, auf=SAFRAN, haut=haut, schiene=LED)
def gastraphet(k):
    """Gastraphetes-Schütze: Kausia, Lederschurz eines Mechanikers, Bolzenköcher"""
    hemdrock(k, T, CREME); lederpanzer(k, 0x8a5230); schuerze(k, LED2, .07, .11, .235, .122); koecher(k); tasche(k, 1); sandalen(k, HAUT_OLIV, hose=CREME); kopf(k, HAUT_OLIV, None, None, haare=False); haar(k, 'kurz'); kausia(k, 0xc89a62, T, .125); arme(k, 'armbrust', armbrust, None, c=T, auf=CREME, haut=HAUT_OLIV, schiene=LED)
def bauer(k, frau=0):
    """Hirte mit Kausia und Schaffell; aufgewertet Weberin im Peplos mit hellem Haar"""
    if frau: robe(k, T, CREME, .05, c2=CREME, w=.142, guertel_=SAFRAN); stiefelbeine(k, CREME, LED); schulterkragen(k, T, .13, .43, 0, SAFRAN); kopf(k, HAUT, None, None, haare=False); haar(k, 'dutt', 0xc98f4a, band=SAFRAN)
    else: hemdrock(k, T, CREME); fellweste(k, FELL_HELL); guertel(k, LED2); tasche(k, 1); sandalen(k, HAUT2, LED3); kopf(k, HAUT2, None, 'schnurr', haare=False); haar(k, 'kurz'); kausia(k, CREME, T, .125)
    h = HAUT if frau else HAUT2; arme(k, 'haengt', None, None, c=CREME if frau else T, auf=SAFRAN if frau else CREME, haut=h, schiene=GOLD if frau else LED)
def thessaler(k):
    """Thessalischer Reiter: Schimmel, Muskelpanzer, böotischer Helm mit Goldkranz, purpurner Zipfelmantel, lange Lanze"""
    pferd(k, 0xd9cdbb, 0x9a8a78); decke(k, 0xd9a24a, 0x7a4a22, .2, 5, .11, -.24); brustgurt(k, KRAPP, GOLD); rossstirn(k, M_GOLD); sattel(k, T); reitbeine(k, HAUT_OLIV, LED2, BRONZE)
    with sitz(k): hemdrock(k, T, GOLD); muskel(k, M_GOLD); streifen(k, WEISS, GOLD); umhang(k, T, .38); kopf(k, HAUT_OLIV, None, 'voll', haare=False); boeoter(k, BRONZE)
    arme_reiter(k, 'reiter', lambda k, H: stange(k, H, 'lang', 1.25, .36, quaste=T), None, c=T, auf=GOLD, haut=HAUT_OLIV, schiene=BRONZE, beide=lambda k, s: schulter(k, s, M_GOLD, WEISS))
def prodromos(k, stufe=0):
    """Prodromos: leichter Lanzenreiter; aufgewertet Helm und Leopardendecke"""
    haut = HAUT2 if stufe else HAUT; pferd(k, 0xb5703a if not stufe else 0x6e4a38, 0x3a2418); decke(k, T if not stufe else 0xd9a24a, SAFRAN if not stufe else 0x7a4a22, .18, 0 if not stufe else 5); brustgurt(k, LED2, BRONZE); sattel(k, LED if not stufe else T); reitbeine(k, haut, LED2, BRONZE if stufe else None)
    with sitz(k):
        hemdrock(k, T if stufe else SAFRAN, CREME); leinenpanzer(k, CREME, KRAPP) if stufe else lederpanzer(k, 0x9a5a34); umhang(k, T, .3); kopf(k, haut, None, None if not stufe else 'voll', haare=False)
        if stufe: phryger(k, BRONZE, None, T)
        else: haar(k, 'kurz'); kausia(k, CREME, T)
    arme_reiter(k, 'reiter', lambda k, H: stange(k, H, 'blatt', 1.1, .32), None, c=T if stufe else SAFRAN, auf=CREME, haut=haut, schiene=LED)
def kundschafter(k):
    """Kundschafter: Petasos auf dem Rücken, Kausia, Reisemantel, Horn"""
    pferd(k, 0xc79a62, 0xefe2c8); decke(k, T, CREME, .16); satteltaschen(k, LED3, SAFRAN); sattel(k, LED); reitbeine(k, KRAPP, LED2)
    with sitz(k): hemdrock(k, CREME, T); umhang(k, T, .36); riemen(k, 1, LED); kopf(k, HAUT, None, 'schnurr', haare=False); haar(k, 'lang'); kausia(k, 0xb9824a, T, .13)
    arme_reiter(k, 'zuegel', lambda k, H: horn(k, H, BRONZE, s=1.25), None, c=CREME, auf=T, haut=HAUT, schiene=LED)
def feuerreiter(k):
    """Feuerschütze zu Pferd: Lederpanzer, Helm mit Federn, Karabiner"""
    pferd(k, 0x8f5a36, 0x2c1a12); decke(k, T, GOLD, .2, 4); brustgurt(k, LED2, GOLD, T); holster(k); sattel(k, KRAPP); reitbeine(k, CREME, LED2)
    with sitz(k): hemdrock(k, T, GOLD); lederpanzer(k, 0x7a4526); streifen(k, LED, GOLD); schaerpe(k, SAFRAN, False); kopf(k, HAUT2, None, 'schnurr', haare=False); phryger(k, BRONZE, None, WEISS)
    arme_reiter(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner'), None, c=T, auf=GOLD, haut=HAUT2, schiene=LED)
def ile(k):
    """Reiter der königlichen Ile: Kürass mit Stern, hoher Kamm, Säbel, Rappe"""
    pferd(k, 0x45332d, 0x1c1310); decke(k, KRAPP, GOLD, .24, 0, .1, -.25); brustgurt(k, GOLD, GOLD); rossstirn(k, M_GOLD); sattel(k, T); reitbeine(k, CREME, TINTE, BRONZE)
    with sitz(k):
        hemd(k, T); schoss(k, T, .2, .135, .285, 8, .05, GOLD); kuerass(k, M_BRONZE, GOLD); umhang(k, T, .34)
        with wichtig(k), k.at((0, .405, .088), 0, 1, -.06): z_stern(k, .06, CREME)
        kopf(k, HAUT, None, None, haare=False); phryger(k, M_GOLD, WEISS)
    arme_reiter(k, 'zuegel', lambda k, H: schwert(k, H, .48, 'krumm', parier=GOLD, an=.55), None, c=T, auf=GOLD, schiene=BRONZE, beide=lambda k, s: schulter(k, s, M_GOLD, CREME))
def asthetairos(k):
    """Schütze der Asthetairoi: weißer Leinenpanzer, Rock in Spielerfarbe, phrygischer Helm, Bajonett"""
    hemdrock(k, T, SAFRAN); leinenpanzer(k, WEISS, KRAPP); rolle(k, 0, SAFRAN); tasche(k, 1); scheide(k, .22); sandalen(k, HAUT2, BRONZE, T); kopf(k, HAUT2, None, None, haare=False); phryger(k, BRONZE, None, T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=T, auf=SAFRAN, haut=HAUT2, schiene=LED)
def paionier(k):
    """Bergjäger aus Paionien: Bärenfell über der Schulter, Kausia, lange Büchse, roter Bart"""
    hemdrock(k, CREME, KRAPP); fellumhang(k, FELL_BRAUN, .32, False); guertel(k, LED2); patronengurt(k, 1, LED); pulverhorn(k); stiefelbeine(k, T, LED3, FELL_HELL); kopf(k, HAUT, 0xa85a2c, 'voll', haare=False); kausia(k, 0x8a5a34, T, .13); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail', HOLZ), None, c=T, auf=CREME, haut=HAUT, schiene=LED)
def bronzerohr(k):
    """Bronzerohrschütze: Krapprock, Halbpanzer, schwere Lunte aus Bronze"""
    hemdrock(k, KRAPP, GOLD); muskel(k, BRONZE); schaerpe(k, T); pulverhorn(k); riemen(k, 1, LED2, .03, o=.025); sandalen(k, HAUT_BRAUN, hose=T); kopf(k, HAUT_BRAUN, None, 'voll', haare=False); haar(k, 'locken', band=T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HOLZ, lauf=M_BRONZE), None, c=KRAPP, auf=T, haut=HAUT_BRAUN, schiene=LED)
def olynther(k):
    """Werfer aus Olynth: Lederschurz, Tuchhaube, Töpfe am Gürtel"""
    exomis(k, T, HAUT_OLIV, SAFRAN); schuerze(k, LED, .075, .12, .235, .122); guertel(k, LED2); [dreh(k, [0xb5623a, 0xb5623a, SAFRAN, 0xb5623a], [(0, 0), (.032, .025), (.03, .045), (.014, .066)], 9, p=(s * .1, .2, .08)) for s in (1, -1)]; sandalen(k, HAUT_OLIV, LED3); kopf(k, HAUT_OLIV, None, 'schnurr', haare=False); haar(k, 'glatze', band=SAFRAN); arme(k, 'wurf', topf, None, c=HAUT_OLIV, haut=HAUT_OLIV, schiene=BRONZE, beide=lambda k, s: s < 0 and schulter(k, s, BRONZE, GOLD))
def sprenger(k):
    """Belagerungsbauer mit Pulverfass und Spitzhacke"""
    hemdrock(k, CREME, T); schuerze(k, LED, .08, .125, .235, .122); guertel(k, LED2); riemen(k, 1, T, .036); stiefelbeine(k, KRAPP, LED2); kopf(k, HAUT, None, 'voll', haare=False); kausia(k, 0xa9743f, T, .12); arme(k, 'fass', None, None, c=CREME, auf=T, haut=HAUT, schiene=LED, hand=LED2); pulverfass(k)
def traeger(k):
    """Träger mit quadratischem Tuch, großer goldener Stern darauf und darüber"""
    def spitze(k): dreh(k, M_GOLD, [(0, -.01), (.07, -.01), (.07, .01), (0, .01)], 16, p=(0, .1, 0), r=(PI / 2, 0, 0)); [dreh(k, M_GOLD, [(.014, .05), (0, .125)], 4, p=(0, .1, 0), r=(0, 0, a)) for a in [i / 8 * TAU for i in range(8)]]
    hemdrock(k, T, GOLD); leinenpanzer(k, WEISS, KRAPP); umhang(k, KRAPP, .36); sandalen(k, HAUT, M_GOLD); kopf(k, HAUT, None, None, haare=False); phryger(k, M_GOLD, None, WEISS); arme(k, 'steht', lambda k, H: banner(k, H, 'gerade', .44, .42, lambda k: z_stern(k, .17), spitze, saum=GOLD), lambda k, H: st(k, H, .12), c=T, auf=GOLD, schiene=BRONZE)
def heiler(k):
    """Arzt aus der Schule von Pella: langer Mantel, Lorbeer, grauer Bart"""
    robe(k, CREME, KRAPP, .0, w=.15, guertel_=SAFRAN); himation(k, T, GOLD); stiefelbeine(k, CREME, LED); heilertasche(k); kopf(k, HAUT2, 0xb8b2a8, 'voll', haare=False); haar(k, 'kurz', 0xb8b2a8); lorbeer(k); arme(k, 'locker', lambda k, H: heilstab(k, H, art='schlange'), lambda k, H: buch(k, H, KRAPP), c=CREME, auf=KRAPP, haut=HAUT2, schiene=None)
def somatophylax(k):
    """Somatophylax: Leibwächter des Königs, Panzer in Weiß und Gold, Löwenkopf über dem Helm, langer Mantel"""
    hemdrock(k, T, GOLD); muskel(k, TINTE); streifen(k, KRAPP, GOLD); guertel(k, M_GOLD); umhang(k, T, .42); sandalen(k, HAUT, M_GOLD); kopf(k, HAUT, None, None, haare=False); tierkopf(k, 'loewe')
    with wichtig(k), k.at((0, .405, .09), 0, 1, -.06): z_stern(k, .062, M_GOLD)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=T, auf=GOLD, schiene=M_GOLD, w=1.03, beide=lambda k, s: schulter(k, s, M_GOLD, WEISS))
def amphipolis(k):
    """Schütze aus Amphipolis: Feldrock, Kausia in Spielerfarbe, Repetierbüchse"""
    uniformrock(k, T, CREME, riemen_='einzel', rc=LED, weste=CREME); stiefelbeine(k, CREME, LED2); patronengurt(k, -1); kopf(k, HAUT_OLIV, None, 'schnurr', haare=False); haar(k, 'kurz'); kausia(k, T, SAFRAN, .13); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HOLZ), None, c=T, auf=CREME, haut=HAUT_OLIV, schiene=None)
def pezhetairos(k):
    """Pezhetairos: überlange Sarissa, Sternschild am Arm, Linothorax in Spielerfarbe, hoher Helm"""
    hemdrock(k, KRAPP, GOLD); leinenpanzer(k, T, WEISS); umhang(k, KRAPP, .3); sandalen(k, HAUT2, M_BRONZE); kopf(k, HAUT2, None, 'voll', haare=False); phryger(k, M_BRONZE, None, WEISS)
    def sar(k, H): stange(k, H, 'lang', 2.06, .34, r=.0155, holz=0xa8703c, lehn=.06, quaste=SAFRAN); rohr(k, M_BRONZE, [(H[0], H[1] + .78, H[2] + .045, .02, .02), (H[0], H[1] + .92, H[2] + .053, .02, .02)], 8, 1)
    arme(k, 'steht', sar, lambda k, H: st(k, H, .165, ring=WEISS, rand=M_GOLD), c=KRAPP, auf=WEISS, haut=HAUT2, schiene=M_BRONZE, w=1.03, beide=lambda k, s: schulter(k, s, WEISS, GOLD))
def hypaspist(k):
    """Hypaspist: großer Hoplitenschild, kurzer Speer, Busch quer, leichter Lederpanzer"""
    hemdrock(k, T, WEISS); lederpanzer(k, KRAPP, GOLD); streifen(k, WEISS, GOLD); umhang(k, SAFRAN, .28); sandalen(k, HAUT_OLIV, M_BRONZE); kopf(k, HAUT_OLIV, None, None, haare=False); phryger(k, M_BRONZE, T); arme(k, 'steht', lambda k, H: schwert(k, H, .4, 'blatt', parier=GOLD), lambda k, H: st(k, H, .2, ring=SAFRAN, rand=M_GOLD), c=T, auf=GOLD, haut=HAUT_OLIV, schiene=M_BRONZE)
def hetaire(k):
    """Hetairenreiter: Fuchs mit Leopardendecke, weißer Leinenpanzer, böotischer Helm, zweiendiger Xyston"""
    pferd(k, 0x9c4f2a, 0xe8d8bc); decke(k, T, GOLD, .22, 4, .11, -.24); brustgurt(k, GOLD, GOLD, T); rossstirn(k, M_GOLD); sattel(k, 0xd9a24a); reitbeine(k, HAUT, LED2, M_GOLD)
    with sitz(k): hemdrock(k, KRAPP, GOLD); leinenpanzer(k, WEISS, T); umhang(k, SAFRAN, .36); kopf(k, HAUT, 0xc98f4a, None, haare=False); haar(k, 'locken', 0xc98f4a); boeoter(k, M_GOLD, False)
    arme_reiter(k, 'reiter', lambda k, H: stange(k, H, 'breit', 1.5, .42, lehn=.14, quaste=T), None, c=KRAPP, auf=GOLD, schiene=M_GOLD, beide=lambda k, s: schulter(k, s, WEISS, GOLD))
FIG = volk(u_spear_f38=axios, u_spear_f38_1=lambda k: axios(k, 1), u_f38=pezhetairos, u_sword_f38=silberschild, u_sword_f38_1=lambda k: silberschild(k, 1), u_archer_f38=agrianer, u_archer_f38_1=lambda k: agrianer(k, 1), u_xbow_v38=gastraphet, u_worker_f38=bauer, u_worker_f38_1=lambda k: bauer(k, 1), u_knight_f38=thessaler, u_rider_f38=prodromos, u_rider_f38_1=lambda k: prodromos(k, 1),
    u_scout_f38=kundschafter, u_drag_f38=feuerreiter, u_cuir_v38=ile, u_musk_v38=asthetairos, u_skirm_v38=paionier, u_gunner_f38=bronzerohr, u_gren_v38=olynther, u_keg_f38=sprenger, u_banner_f38=traeger, u_healer_f38=heiler, u_guard_v38=somatophylax, u_rep_f38=amphipolis, u_sp38a_v38=hypaspist, u_sp38b_v38=hetaire)
FIG = {n: mager(f) for n, f in FIG.items()}
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(38, FIG)
