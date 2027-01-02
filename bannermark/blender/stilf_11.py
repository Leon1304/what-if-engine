# Neuer Bildstil: Truppen der Karthager (Volk 11): Söldnerheer aus aller Welt. Libyer in Leinen, Iberer mit Falcata und Sehnenkappe, balearische Schleuderer, Numider ohne Sattel, Edelreiter in Weiß und Purpur, Kriegselefanten mit Lenker und Turm
#   Blender -b --factory-startup --python bannermark/blender/stilf_11.py [-- bild.png fern u_musk_v11 …]      danach: node bannermark/tools/pack.mjs st11 sh11
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
from stilextra_antike import mager, leute, ohren_fest, grob, exomis, himation, zeichenschild, z_tanit, pilos
S.GOLD = M_GOLD; PURPUR, PURPUR2, CREME, TON, TINTE = 0x862f66, 0x5d1f47, 0xf3e8d2, 0xb5623a, 0x33293a      # Purpur nur als Zweitfarbe
def ts(k, H, r=.17, reiter=False, **kw): zeichenschild(k, H, z_tanit, r, reiter=reiter, **kw)
def punierhelm(k, c=BRONZE, kamm=None, seiten=None):
    """Hoher Kegelhelm mit eingerollter Spitze, breitem Stirnrand, Wangenklappen; seiten = Federn links und rechts"""
    with im_kopf(k):
        haube(k, c, [(.086, .098), (.0925, .104), (.09, .12), (.08, .15), (.06, .185), (.036, .215), (.02, .232)], .05); rohr(k, tint(c, 1.1), [(0, .222, -.002, .024, .026), (0, .252, .004, .019, .021), (0, .268, .026, .015, .016), (0, .256, .044, .007, .008)], 10, 3, 'v'); rohr(k, GOLD, [(-.094, .112, .008, .006, .012), (-.066, .12, .07, .006, .013), (0, .124, .101, .006, .015), (.066, .12, .07, .006, .013), (.094, .112, .008, .006, .012)], 8, 2, up=(0, 1, 0)); wangen(k, tint(c, 1.05))
        if kamm is not None: rohr(k, kamm, [(0, .2, .065, .014, .014), (0, .262, .05, .02, .03), (0, .285, -.02, .022, .036), (0, .235, -.095, .022, .034), (0, .13, -.125, .018, .026), (0, .06, -.12, .006, .008)], 10, 3, mt(kamm), (.8, 1.1))
    if seiten is not None:
        with im_kopf(k), wichtig(k): federn(k, [(seiten, s * .078, .15, -.005, .15) for s in (1, -1)])
def falcata(k, H, L=.34): schwert(k, H, L, 'krumm', parier=GOLD, griff_=ELFEN, an=.3)
def libyer(k, stufe=0):
    """Libyscher Speerträger: weißer Leinenpanzer, Kegelhelm, Tanit-Schild; aufgewertet erbeutetes Kettenhemd"""
    haut = HAUT_BRAUN if stufe else HAUT_ROTBRAUN; hemdrock(k, T, PURPUR)
    if stufe: kettenhemd(k, KETTE, .2, GOLD); guertel(k, PURPUR2); umhang(k, CREME, .3)
    else: leinenpanzer(k, WEISS, PURPUR)
    sandalen(k, haut, BRONZE if stufe else None); kopf(k, haut, None, 'voll', haare=False); punierhelm(k, BRONZE, T if stufe else None)
    arme(k, 'steht', lambda k, H: stange(k, H, 'breit' if stufe else 'blatt', 1.0, .3, quaste=PURPUR if stufe else None), lambda k, H: ts(k, H, .18 if stufe else .17, ring=CREME if not stufe else None, rand=M_BRONZE if stufe else LED2), c=T, auf=CREME, haut=haut, schiene=BRONZE if stufe else LED, beide=(lambda k, s: schulter(k, s, KETTE, GOLD)) if stufe else None)
def iberer(k):
    """Iberer: weiße Tunika mit Purpursaum, Sehnenkappe mit Kamm, langer ovaler Schild, Falcata"""
    rumpf(k, WEISS, kragen=None, offen=False, rock=False, guertel=None); hemd(k, WEISS, 1.04, 1.06); schoss(k, WEISS, .13, .142, .29, 9, .07, PURPUR, breit=.03); scheibe(k, M_BRONZE, (0, .4, vorn_z(.4)), .052, .012); [strang(k, LED2, [(s * .03, .44, vorn_z(.44)), (s * .09, .5, .05)], .008) for s in (1, -1)]; guertel(k, LED2); schaerpe(k, T, True); scheide(k, .16, krumm=.02); beine(k, HAUT_OLIV, LED3); kopf(k, HAUT_OLIV, None, None, haare=False)
    with im_kopf(k): haube(k, T, [(.084, .098), (.089, .104), (.084, .145), (.062, .178), (.03, .195), (0, .199)], .075); rohr(k, 0x2b211f, [(0, .17, .075, .01, .012), (0, .222, .055, .012, .03), (0, .24, -.01, .012, .034), (0, .2, -.08, .012, .03), (0, .12, -.11, .008, .012)], 9, 2, 'v'); reifband(k, CREME, .114, .0895, .012)
    arme(k, 'steht', falcata, lambda k, H: schild(k, (-.045, H[1] + .0, H[2] + .05), 'oval', (.125, .225), farben=muster('streifen', T, CREME), rand=LED2, buckel=M_BRONZE, wolb=.03), c=WEISS, auf=PURPUR, haut=HAUT_OLIV, schiene=LED, w=1.02)
def schleuder(k, H):
    rohr(k, LED3, [(H[0], H[1] + .0, H[2] + .01, .006, .006), (H[0] + .01, H[1] - .12, H[2] + .02, .006, .006), (H[0] + .012, H[1] - .2, H[2] + .025, .016, .03), (H[0] + .02, H[1] - .225, H[2] + .03, .022, .034), (H[0] + .026, H[1] - .2, H[2] + .035, .016, .03), (H[0] + .018, H[1] - .1, H[2] + .03, .006, .006), (H[0], H[1] + .01, H[2] + .02, .006, .006)], 6, 2, 'v'); kugel(k, 0x8d9299, (H[0] + .02, H[1] - .2, H[2] + .03), (.024, .02, .032), 8)
def balearer(k):
    """Balearischer Schleuderer: Ziegenfell, drei Schleudern (Hand, Kopf, Gürtel), Beutel voller Bleikugeln"""
    nackt(k, HAUT_BRAUN); wickelrock(k, T, CREME, .13, .135); fellumhang(k, FELL_HELL, .24, False); guertel(k, LED2); riemen(k, 1, LED2); tasche(k, 1); barfuss(k, HAUT_BRAUN, schuh=LED3); kopf(k, HAUT_BRAUN, None, 'voll', haare=False); haar(k, 'locken', band=T); strang(k, 0xcdb684, [(-.1, .3, .07), (-.125, .22, .07), (-.12, .15, .06), (-.1, .22, .075), (-.09, .3, .08)], .007)
    arme(k, 'wurf', schleuder, None, c=HAUT_BRAUN, haut=HAUT_BRAUN, schiene=LED)
def skorpion(k):
    """Skorpionschütze: Lederwams, Bronzekappe, Köcher"""
    hemdrock(k, CREME, PURPUR); lederpanzer(k, 0x8a4f30); schaerpe(k, T); schulterkragen(k, T, .15, .41, 0, CREME); koecher(k); sandalen(k, HAUT_OLIV, hose=T); kopf(k, HAUT_OLIV, None, 'schnurr', haare=False); pilos(k, M_BRONZE, PURPUR, h=.7); arme(k, 'armbrust', armbrust, None, c=CREME, auf=T, haut=HAUT_OLIV, schiene=LED)
def siedler(k, frau=0):
    """Hafenarbeiter mit Zipfelmütze; aufgewertet Färberin in langem Purpurkleid mit Kopftuch"""
    if frau: robe(k, CREME, PURPUR, .05, c2=T, mitte=T, w=.142, guertel_=GOLD); stiefelbeine(k, CREME, LED); kopf(k, HAUT_OLIV, None, None, haare=False); haar(k, 'zopf', band=GOLD); schulterkragen(k, PURPUR, .125, .44, 0, GOLD)
    else:
        nackt(k, HAUT_ROTBRAUN); wickelrock(k, CREME, PURPUR, .1, .134); schaerpe(k, T); riemen(k, 1, T, .034); tasche(k, 1); sandalen(k, HAUT_ROTBRAUN); kopf(k, HAUT_ROTBRAUN, None, 'voll', haare=False)
        with im_kopf(k): haube(k, T, [(.084, .1), (.09, .106), (.084, .145), (.064, .185)], .05); rohr(k, T, [(0, .175, 0, .065, .067), (0, .22, -.01, .045, .05), (0, .25, -.045, .03, .032), (0, .235, -.085, .018, .018), (0, .215, -.1, .008, .008)], 12, 3, 't', (.85, 1.1)); reifband(k, CREME, .112, .0905, .018)
    h = HAUT_OLIV if frau else HAUT_ROTBRAUN; arme(k, 'haengt', None, None, c=T if frau else h, auf=GOLD if frau else None, haut=h, schiene=GOLD if frau else LED)
def edelreiter(k):
    """Punischer Edelreiter: Schimmel mit Purpurdecke, weißer Muskelpanzer, goldener Helm mit Kamm, lange Lanze"""
    pferd(k, 0xe6ddcd, 0xb7a68c); decke(k, T, GOLD, .24, 4, .11, -.24, quasten=PURPUR); brustgurt(k, PURPUR2, GOLD, T); rossstirn(k, M_GOLD); sattel(k, PURPUR); reitbeine(k, HAUT_OLIV, LED2, BRONZE)
    with sitz(k): hemdrock(k, T, GOLD); muskel(k, CREME); streifen(k, PURPUR, GOLD); umhang(k, PURPUR, .36); kopf(k, HAUT_OLIV, None, 'voll', haare=False); punierhelm(k, M_GOLD, T)
    arme_reiter(k, 'reiter', lambda k, H: stange(k, H, 'lang', 1.15, .34, quaste=T), lambda k, H: ts(k, H, .15, True, ring=CREME, rand=M_GOLD), c=T, auf=GOLD, haut=HAUT_OLIV, schiene=BRONZE, beide=lambda k, s: schulter(k, s, M_GOLD, CREME))
def numider(k, stufe=0):
    """Numider: kleines flinkes Pferd ohne Sattel und Zaum, geflochtenes Haar, runder Lederschild, Wurfspeere; aufgewertet Leopardenfell"""
    haut = HAUT_DUNKEL if not stufe else HAUT_BRAUN; pferd(k, 0xb5793f if not stufe else 0x5b4034, 0x3a2418 if not stufe else 0x1f1511); rohr(k, 0xcdb684, [(.066, .6, .27, .008, .012), (0, .68, .235, .008, .012), (-.066, .6, .27, .008, .012), (-.06, .5, .33, .008, .012), (0, .47, .35, .008, .012), (.06, .5, .33, .008, .012), (.066, .6, .27, .008, .012)], 6, 1); stufe and decke(k, 0xd9a24a, 0x8a5a26, .15, 5); reitbeine(k, haut, haut if not stufe else LED3)
    with sitz(k): exomis(k, CREME if not stufe else T, haut, T if not stufe else GOLD); guertel(k, LED2); umhang(k, T, .26) if not stufe else fellumhang(k, 0xd9a24a, .32, False); kopf(k, haut, None, None if not stufe else 'voll', haare=False); haar(k, 'zopf' if not stufe else 'kraus', band=T); stufe and federn_(k)
    arme_reiter(k, 'reiter', lambda k, H: wurfspeere(k, H, 2 + stufe, .76), lambda k, H: schild(k, (-.1, H[1], H[2]), 'rund', (.135, .135), -1.05, farben=muster('mitte', T, CREME) if not stufe else muster('ring', T, CREME), rand=LED2, buckel=LED if not stufe else M_BRONZE), c=haut, haut=haut, schiene=LED if not stufe else GOLD)
def federn_(k):
    with im_kopf(k), wichtig(k): federn(k, [(c, x, .15, -.05, .16) for c, x in ((WEISS, .02), (T, -.03))])
def spaeher(k):
    """Später der Wüste: Falbe, Kapuzenmantel, Horn"""
    pferd(k, 0xcaa06a, 0x6a4a2a); decke(k, CREME, T, .17); satteltaschen(k, LED3, PURPUR); sattel(k, LED); reitbeine(k, CREME, LED2)
    with sitz(k): hemdrock(k, CREME, PURPUR); umhang(k, T, .36); riemen(k, 1, LED); kopf(k, HAUT_ROTBRAUN, None, 'voll', haare=False); kapuze(k, T, spitz=.08)
    arme_reiter(k, 'zuegel', lambda k, H: horn(k, H, ELFEN, s=1.3), None, c=CREME, auf=T, haut=HAUT_ROTBRAUN, schiene=LED)
def buechsenreiter(k):
    """Numidischer Büchsenreiter: Rappe, weißes Kopftuch mit wehendem Ende, gekreuzte Gurte"""
    pferd(k, 0x4d3a33, 0x1c1210); decke(k, T, CREME, .2, 5); brustgurt(k, LED2, GOLD, PURPUR); holster(k); sattel(k, PURPUR); reitbeine(k, CREME, LED2)
    with sitz(k): hemdrock(k, CREME, T); patronengurt(k, 1); schaerpe(k, PURPUR); umhang(k, T, .3); kopf(k, HAUT_DUNKEL, None, None, haare=False); turban(k, CREME, T, tuch_=CREME)
    arme_reiter(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner'), None, c=CREME, auf=T, haut=HAUT_DUNKEL, schiene=LED)
def panzerreiter(k):
    """Später Panzerreiter: Brustpanzer mit Purpurstreifen, punischer Helm mit hohem Kamm, Säbel"""
    pferd(k, 0x7a4a2e, 0x2a1812); decke(k, PURPUR, GOLD, .24, 0, .1, -.25); brustgurt(k, GOLD, GOLD); rossstirn(k, STAHL); sattel(k, T); reitbeine(k, CREME, TINTE, STAHL)
    with sitz(k): hemd(k, T); schoss(k, T, .2, .135, .285, 8, .05, GOLD); kuerass(k, STAHL, GOLD); umhang(k, T, .3); kopf(k, HAUT, None, 'schnurr', haare=False); punierhelm(k, STAHL, PURPUR)
    arme_reiter(k, 'zuegel', lambda k, H: schwert(k, H, .48, 'krumm', parier=GOLD, an=.55), None, c=T, auf=GOLD, schiene=STAHL, beide=lambda k, s: schulter(k, s, STAHL, GOLD))
def libyer_muskete(k):
    """Musketier: weißer Leinenpanzer über Rock in Spielerfarbe, Kegelhelm, Bajonett"""
    hemdrock(k, T, CREME); leinenpanzer(k, WEISS, PURPUR); rolle(k, 0, T); tasche(k, 1); sandalen(k, HAUT_ROTBRAUN, LED3, PURPUR); kopf(k, HAUT_ROTBRAUN, None, 'voll', haare=False); punierhelm(k, M_BRONZE)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=T, auf=CREME, haut=HAUT_ROTBRAUN, schiene=LED)
def maure(k):
    """Maurischer Plänkler: Kapuzenburnus, lange geschwungene Büchse"""
    robe(k, CREME, T, .1, mitte=T, w=.14, guertel_=PURPUR); umhang(k, CREME, .34); pulverhorn(k); tasche(k, 1); pluderhose(k, T, LED3); kopf(k, HAUT_BRAUN, None, 'voll', haare=False); kapuze(k, CREME, spitz=.16); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail', HOLZ), None, c=CREME, auf=T, haut=HAUT_BRAUN, schiene=None)
def hafenbuechsner(k):
    """Hafenwache: Hemd in Spielerfarbe, Ruderweste aus Leder, rotes Tuch, schwere Lunte"""
    hemdrock(k, T, CREME); fellweste(k, LED3, zottig=.0); schaerpe(k, PURPUR); pulverhorn(k); riemen(k, 1, LED2, .03, o=.025); pluderhose(k, CREME, LED2, False, .9); kopf(k, HAUT_OLIV, None, 'schnurr', haare=False); haar(k, 'kurz', band=PURPUR); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HOLZ), None, c=T, auf=CREME, haut=HAUT_OLIV, schiene=LED)
def feuerkrug(k):
    """Werfer mit Feuerkrug: Lederschurz, Purpurtuch um den Kopf, weitere Krüge am Gürtel"""
    nackt(k, HAUT_BRAUN); wickelrock(k, T, GOLD, .14, .134); schuerze(k, LED, .07, .12, .235, .122); guertel(k, LED2); riemen(k, -1, PURPUR, .034); [dreh(k, [TON, TON, CREME, TON], [(.0, 0), (.032, .025), (.03, .045), (.014, .066)], 9, p=(s * .1, .2, .08)) for s in (1, -1)]; sandalen(k, HAUT_BRAUN, LED3); kopf(k, HAUT_BRAUN, None, 'voll', haare=False); turban(k, T, PURPUR, h=.7); arme(k, 'wurf', topf, None, c=HAUT_BRAUN, haut=HAUT_BRAUN, schiene=BRONZE, w=1.03)
def sprenger(k):
    """Sprengmeister: großer Brandkrug statt Fass"""
    exomis(k, CREME, HAUT_ROTBRAUN, T); schuerze(k, LED, .08, .125, .235, .122); guertel(k, PURPUR2); riemen(k, 1, T, .036); sandalen(k, HAUT_ROTBRAUN, LED3); kopf(k, HAUT_ROTBRAUN, None, None, haare=False); haar(k, 'glatze', band=T); arme(k, 'fass', None, None, c=HAUT_ROTBRAUN, haut=HAUT_ROTBRAUN, schiene=LED, hand=LED2); amphore(k, c=TON, band=T)
def traeger(k):
    """Feldzeichen: Scheibe und Mondsichel auf der Stange, Tuch mit Tanit-Zeichen"""
    def spitze(k): dreh(k, M_GOLD, [(0, -.008), (.055, -.008), (.055, .008), (0, .008)], 16, p=(0, .16, 0), r=(PI / 2, 0, 0)); rohr(k, M_GOLD, [(math.sin(a) * .1, .15 - math.cos(a) * .1, 0, .006 + .014 * math.cos(a * .55), .01) for a in [-1.6 + 3.2 * i / 8 for i in range(9)]], 6, 1)
    hemdrock(k, T, GOLD); leinenpanzer(k, WEISS, PURPUR); umhang(k, PURPUR, .34); sandalen(k, HAUT_OLIV, M_GOLD); kopf(k, HAUT_OLIV, None, 'voll', haare=False); punierhelm(k, M_GOLD, None, WEISS); arme(k, 'steht', lambda k, H: banner(k, H, 'zungen', .42, .5, lambda k: z_tanit(k, .15), spitze), lambda k, H: ts(k, H, .13), c=T, auf=GOLD, haut=HAUT_OLIV, schiene=BRONZE)
def heiler(k):
    """Priester der Tanit: langes durchsichtig weißes Gewand, hohe Kappe, Schleierband"""
    robe(k, WEISS, PURPUR, .0, w=.15, guertel_=GOLD, mitte=T); himation(k, T); stiefelbeine(k, WEISS, LED); heilertasche(k); kopf(k, HAUT_OLIV, None, 'voll', haare=False)
    with im_kopf(k): haube(k, WEISS, [(.084, .1), (.088, .106), (.084, .16), (.078, .225), (.074, .235), (0, .24)], .05); reifband(k, T, .118, .089, .022); reifband(k, GOLD, .2, .083, .01)
    arme(k, 'locker', lambda k, H: heilstab(k, H, art='krumm'), korb, c=WEISS, auf=PURPUR, haut=HAUT_OLIV, schiene=None)
def garde(k):
    """Heilige Schar der späten Zeit: weißer Panzer mit Gold, Purpurmantel, Helm mit weißem Kamm, Bajonett"""
    hemdrock(k, T, GOLD); muskel(k, WEISS); streifen(k, PURPUR, GOLD); guertel(k, M_GOLD); umhang(k, T, .42); sandalen(k, HAUT, M_GOLD); kopf(k, HAUT, None, None, haare=False); punierhelm(k, M_GOLD, WEISS)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=T, auf=GOLD, schiene=M_GOLD, w=1.03, beide=lambda k, s: schulter(k, s, M_GOLD, WEISS))
def repetierer(k):
    """Repetierschütze: kurzer Kaftan in Spielerfarbe, Kegelkappe mit Nackentuch, zwei Gurte"""
    mantelkleid(k, T, GOLD, .12, .14, CREME, PURPUR); patronengurt(k, 1); patronengurt(k, -1); stiefelbeine(k, CREME, LED2); kopf(k, HAUT_ROTBRAUN, None, 'schnurr', haare=False); pilos(k, PURPUR, GOLD, h=.75); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HOLZ), None, c=T, auf=CREME, haut=HAUT_ROTBRAUN, schiene=None)
def begleiter(k):
    """Elefantenbegleiter: bloßer Oberkörper, Leopardenfell, sehr großer Schild, Speer mit Widerhaken"""
    nackt(k, HAUT_DUNKEL); wickelrock(k, T, CREME, .12, .136); guertel(k, GOLD); fellumhang(k, 0xd9a24a, .32, False); barfuss(k, HAUT_DUNKEL, reif=GOLD); kopf(k, HAUT_DUNKEL, None, None, haare=False); haar(k, 'kraus', band=T); federn_(k); arme(k, 'steht', lambda k, H: stange(k, H, 'widerhaken', 1.02, .3, quaste=T), lambda k, H: schild(k, (-.045, H[1] + .01, H[2] + .05), 'oval', (.14, .2), farben=muster('pfahl', T, CREME, PURPUR), rand=LED2, buckel=M_BRONZE), c=HAUT_DUNKEL, haut=HAUT_DUNKEL, schiene=GOLD, w=1.03)
# ---------- Elefanten: der Lenker sitzt fest, die Ohren hängen am Kopf, armR und armL sind die Arme des vorderen Kriegers im Turm (Turmelefant: Arm des vorderen Schützen und das Banner) ----------
def lenker(k, haut=HAUT_DUNKEL, band=T):
    """Mahut im Nacken: sitzt rittlings, Treibhaken in der Hand"""
    with k.at((0, 1.3, .44)):
        for s in (1, -1): rohr(k, CREME, [(s * .05, .25, 0, .055, .055), (s * .17, .22, .09, .052, .052), (s * .235, .1, .14, .04, .042)], 9, 2, 'v'); rohr(k, haut, [(s * .232, .12, .14, .036, .036), (s * .245, -.05, .12, .028, .03), (s * .25, -.1, .16, .03, .022), (s * .25, -.11, .2, .012, .012)], 8, 1, 'v')
    leute(k, (0, 1.53, .44), 0, lambda k: (hemd(k, T), schoss(k, T, .2, .13, .29, 7, .05, GOLD), guertel(k, PURPUR2), kopf(k, haut, None, None, haare=False), turban(k, CREME, band)), 'locker', haken, None, .92, c=T, auf=CREME, haut=haut)
def haken(k, H): rohr(k, HOLZ2, [(H[0], H[1] - .08, H[2] - .01, .01, .01), (H[0], H[1] + .3, H[2] + .08, .009, .009)], 6, 1); rohr(k, STAHL, [(H[0], H[1] + .28, H[2] + .075, .011, .011), (H[0], H[1] + .35, H[2] + .1, .01, .01), (H[0], H[1] + .36, H[2] + .15, .008, .008), (H[0], H[1] + .32, H[2] + .17, .003, .003)], 6, 2)
def speermann(k): hemd(k, T); leinenpanzer(k, WEISS, PURPUR, streifen_=False); kopf(k, HAUT_ROTBRAUN, None, 'voll', haare=False); punierhelm(k, M_BRONZE)
def bogner(k): hemd(k, CREME); guertel(k, PURPUR2); koecher(k); kopf(k, HAUT_BRAUN, None, None, haare=False); haar(k, 'kurz', band=T)
def stirnplatte(k):      # goldene Stirnscheibe und Brustketten, bewegt sich mit dem Kopf: nur am Körper anbringen, was hinter dem Hals liegt
    for s in (1, -1): strang(k, GOLD, [(s * .36, 1.25, .36), (s * .3, .98, .56), (0, .84, .66)], .014, 6); scheibe(k, M_GOLD, (s * .31, .99, .57), .05, .012, 0, s * .6)
def kriegselefant(k):
    """Kriegselefant: bunte Decke, offener Turm mit zwei Speerwerfern, Lenker, vergoldete Stoßzahnringe"""
    elefant(k, 0x8a837e, T, GOLD, stirn=M_GOLD); ohren_fest(k); stirnplatte(k); turm(k, 0x9a6238, T, 1.47, .27, .34, .26); lenker(k)
    leute(k, (0, 1.56, .06), 0, speermann, 'steht', lambda k, H: stange(k, H, 'blatt', .85, .2), lambda k, H: ts(k, H, .13), .9, lebend='RL', c=T, auf=CREME, haut=HAUT_ROTBRAUN); leute(k, (0, 1.56, -.3), PI, speermann, 'steht', lambda k, H: stange(k, H, 'blatt', .85, .2), None, .9, c=T, auf=CREME, haut=HAUT_ROTBRAUN)
def turmelefant(k):
    """Turmelefant: gepanzert, hoher zweistufiger Turm mit Zinnen, drei Bogenschützen, Banner"""
    elefant(k, 0x77716e, PURPUR, GOLD, stirn=M_BRONZE); ohren_fest(k); stirnplatte(k); gitter(k, [[(x * 1.02, y, z) for z in (-.42, -.24, -.06, .12, .28)] for x, y in ((.445, 1.1), (.455, .86), (.47, .64))], lambda j, i: (M_BRONZE, 1.1 - .2 * j), False, (1, 0, 0), True); gitter(k, [[(-x * 1.02, y, z) for z in (-.42, -.24, -.06, .12, .28)] for x, y in ((.445, 1.1), (.455, .86), (.47, .64))], lambda j, i: (M_BRONZE, 1.1 - .2 * j), False, (-1, 0, 0), True)
    with wichtig(k): turm(k, 0x8e4f2c, T, 1.47, .33, .4, .52)
    with k.at((0, 1.99, -.12)):
        for x in (-.28, 0, .28): [platte(k, CREME, [(-.07, 0), (.07, 0), (.07, .1), (.035, .15), (-.035, .15), (-.07, .1)], .03, (x, 0, z)) for z in (.4, -.4)]
        for z in (-.2, .2): [platte(k, CREME, [(-.07, 0), (.07, 0), (.07, .1), (.035, .15), (-.035, .15), (-.07, .1)], .03, (x, 0, z), (0, PI / 2, 0)) for x in (.33, -.33)]
    lenker(k, HAUT_BRAUN)
    for (x, y, z), r, leb in (((.1, 1.72, .25), .15, 'R'), ((-.17, 1.86, .0), -1.0, ''), ((.05, 1.86, -.32), 2.9, '')): leute(k, (x, y, z), r, bogner, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .3, HOLZ2), .88, lebend=leb, c=CREME, auf=T, haut=HAUT_BRAUN)
    rohr(k, HOLZ2, [(-.33, 1.95, -.5, .014, .014), (-.33, 2.98, -.52, .012, .012)], 7, 1)
    with wichtig(k), k.part('armL', (-.34, 2.62, -.56)): tuch(k, T, lambda u, v: (.02 + .02 * math.sin(u * 7), .33 - .36 * v - .05 * u, .03 - .5 * u * (1 - .25 * abs(v - .5))), 6, 3)
FIG = volk(('u_f11', 'u_sp11b_v11'), u_spear_f11=libyer, u_spear_f11_1=lambda k: libyer(k, 1), u_sword_v11=iberer, u_archer_v11=balearer, u_xbow_f11=skorpion, u_worker_f11=siedler, u_worker_f11_1=lambda k: siedler(k, 1), u_knight_f11=edelreiter, u_rider_v11=numider, u_scout_f11=spaeher, u_drag_f11=buechsenreiter, u_cuir_f11=panzerreiter,
    u_musk_v11=libyer_muskete, u_skirm_f11=maure, u_gunner_f11=hafenbuechsner, u_gren_v11=feuerkrug, u_keg_f11=sprenger, u_banner_f11=traeger, u_healer_f11=heiler, u_guard_v11=garde, u_rep_f11=repetierer, u_f11=kriegselefant, u_sp11a_v11=begleiter, u_sp11b_v11=turmelefant)
FIG = {n: mager(f) for n, f in FIG.items()}
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(11, FIG)
