# Neuer Bildstil: Truppen der Hethiter (Volk 57): hohe Spitzmützen mit Hörnchen und Quaste, langer Nackenzopf, glattrasierte Gesichter, lange Fransenröcke, Schuppenpanzer, Achterschilde aus Rinderhaut, Sichelschwerter, Streitwagen mit drei Mann
#   Blender -b --factory-startup --python bannermark/blender/stilf_57.py [-- bild.png fern u_musk_v57 …]      danach: node bannermark/tools/pack.mjs st57 sh57
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *; from stil import FEIN
from stilextra_antike import mager, leute, grob, festbeine, wagenrad, gespann, z_hirsch, z_loewe
S.GOLD = M_GOLD; ZIMT, KREIDE, OCK, LAPIS, TINTE, SCHOPF = 0x9c4a2c, 0xf0e3ca, 0xd39a3e, 0x3a5588, 0x302a30, 0x2c1d17
def hethut(k, c=T, band=GOLD, horn=ELFEN, quaste=T, h=.33, rollen=True):
    """Hohe gerippte Spitzmütze, leicht nach hinten geneigt, Stirnreif mit Hörnchen, langes Band im Nacken; darunter der Zopf"""
    with im_kopf(k):
        rohr(k, c, [(0, .1, 0, .09, .094), (0, .125, 0, .0925, .096), (0, .17, -.004, .082, .086), (0, .22, -.012, .062, .066), (0, .27, -.022, .04, .043), (0, h - .01, -.032, .018, .02), (0, h + .005, -.034, .007, .008)], 16, 3, mt(c), (.84, 1.14)); reifband(k, band, .116, .0945, .024)
        rollen and [rohr(k, tint(c if c != T else T, 1) if c != T else band, [(math.sin(a) * r * 1.02, y, math.cos(a) * r * 1.05 + z, .0045, .0045) for r, y, z in ((.088, .14, -.001), (.066, .215, -.011), (.03, .29, -.026))], 4, 1) for a in (0, .9, -.9)]; kugel(k, band, (0, h + .012, -.036), (.014, .014, .014), 8)
        if horn is not None:
            with wichtig(k): [rohr(k, horn, [(s * .03, .12, .094, .012, .012), (s * .06, .135, .105, .011, .011), (s * .072, .17, .1, .008, .008), (s * .062, .195, .094, .003, .003)], 6, 2) for s in (1, -1)]
        if quaste is not None: [strang(k, quaste, [(s * .02, .1, -.098), (s * .03, .02, -.13), (s * .04, -.1, -.14), (s * .045, -.2, -.135)], .011, 5, mt(quaste)) for s in (1, -1)]
    zopf57(k)
def zopf57(k, c=SCHOPF):
    """Langer dicker Zopf bis zwischen die Schulterblätter"""
    with im_kopf(k): rohr(k, c, [(0, .06, -.085, .04, .03), (0, -.02, -.115, .03, .026), (0, -.1, -.13, .026, .022), (0, -.19, -.128, .018, .016), (0, -.24, -.12, .004, .004)], 9, 3, fold=lambda t, a: 1 + .14 * math.cos(t * 26)); [rohr(k, c, [(s * .085, .08, .012, .012, .02), (s * .088, .02, .008, .01, .016), (s * .084, -.03, .0, .004, .006)], 6, 1) for s in (1, -1)]
def fransenrock(k, c=T, c2=KREIDE, y=.08, rand=OCK):
    """Kurzärmlige Tunika mit langem Wickelrock, schräger Fransensaum"""
    rumpf(k, c, kragen=None, offen=False, rock=False, guertel=None); hemd(k, c, 1.04, 1.06); schoss(k, c, y, .142, .29, 6, .035, rand, breit=.03); P = [(-.07, .29 - .04 * i, .1 + .008 * i) for i in range(5)]; tuch(k, c2, lambda u, v: (-.08 + .19 * v + .012 * math.sin(u * 20), .285 - (.285 - y) * v - .0, .098 + .034 * v + .004 + u * .012), 3, 5); rohr(k, rand, [(-.05, .505, .062, .013, .006), (-.01, .45, .1, .014, .006), (.045, .38, .1, .013, .006), (.085, .31, .07, .012, .006)], 6, 2, mt(rand))
def acht(k, H, art='flecken', g=(.13, .215), reiter=False, c=T, c2=KREIDE, c3=ZIMT, zeichen=None):
    """Achterschild, Rinderhaut mit Flecken oder glatt mit Hirsch"""
    schild(k, (-.1, H[1], H[2]) if reiter else (-.045, H[1] - .01, H[2] + .05), 'acht', g, -1.05 if reiter else -.4, farben=muster(art, c, c2, c3), rand=M_BRONZE, buckel=None if zeichen else M_BRONZE, wolb=.03, zeichen=zeichen)
def hirsch(r=.1, f=z_hirsch, c=KREIDE):
    def g(k):
        with wichtig(k): f(k, r, c)
    return g
def sichel(k, H, L=.4): schwert(k, H, L, 'sichel', c=M_BRONZE, parier=None, griff_=LED2)
def speermann(k, stufe=0):
    """Speermann von Hattuscha: Fransenrock, Spitzmütze, Achterschild; aufgewertet Bronzeschuppen"""
    haut = HAUT_OLIV if not stufe else HAUT_BRAUN; fransenrock(k)
    if stufe: schuppen(k, M_BRONZE, tint(M_BRONZE, 1.25)); guertel(k, M_GOLD)
    else: guertel(k, LED2); riemen(k, 1, LED2, .03)
    sandalen(k, haut, M_BRONZE if stufe else None); kopf(k, haut, None, None, haare=False); hethut(k, T if not stufe else M_BRONZE, GOLD, ELFEN, KREIDE if not stufe else T)
    arme(k, 'steht', lambda k, H: stange(k, H, 'breit' if stufe else 'blatt', 1.06, .3, c=M_BRONZE, quaste=T if stufe else None), lambda k, H: acht(k, H, 'flecken' if not stufe else 'ring', g=(.125, .205) if not stufe else (.14, .225)), c=T, auf=OCK, haut=haut, schiene=M_BRONZE if stufe else LED, beide=(lambda k, s: schulter(k, s, M_BRONZE, GOLD)) if stufe else None)
def sichler(k, stufe=0):
    """Sichelschwertkämpfer: bloßer Oberkörper mit Brustriemen; aufgewertet Lamellen und Löwenschild"""
    haut = HAUT_ROTBRAUN if not stufe else HAUT_OLIV
    if stufe: fransenrock(k, T, ZIMT, .1); lamellen(k, M_BRONZE, KREIDE)
    else: nackt(k, haut); schoss(k, T, .09, .14, .288, 6, .04, OCK, breit=.03); riemen(k, 1, LED2); riemen(k, -1, LED2); scheibe(k, M_BRONZE, (0, .395, vorn_z(.395) + .012), .032, .012)
    guertel(k, M_BRONZE, None); sandalen(k, haut, M_BRONZE if stufe else None); kopf(k, haut, None, None, haare=False); hethut(k, ZIMT if not stufe else M_BRONZE, GOLD, ELFEN if stufe else None, T)
    arme(k, 'steht', lambda k, H: sichel(k, H, .4 + .04 * stufe), lambda k, H: schild(k, (-.045, H[1], H[2] + .05), 'rund', (.155, .155), farben=muster('ring' if not stufe else 'sonne', T, KREIDE, OCK), rand=M_BRONZE, buckel=M_BRONZE, wolb=.04), c=T if stufe else haut, auf=OCK if stufe else None, haut=haut, schiene=M_BRONZE, beide=(lambda k, s: schulter(k, s, M_BRONZE, KREIDE)) if stufe else None)
def kizzu(k, stufe=0):
    """Bogner aus Kizzuwatna: gestreifter Kittel, Stirnband und Zopf; aufgewertet Schuppenkragen und Spitzhelm"""
    haut = HAUT_BRAUN if not stufe else HAUT_ROTBRAUN; fransenrock(k, KREIDE if not stufe else T, T if not stufe else KREIDE, .13, ZIMT); schaerpe(k, T if not stufe else ZIMT); riemen(k, 1, LED2); koecher(k); sandalen(k, haut, LED3); kopf(k, haut, None, 'voll' if not stufe else None, haare=False)
    if stufe: schulterkragen(k, M_BRONZE, .152, .41, 9); hethut(k, M_BRONZE, GOLD, None, T, .3)
    else: haar(k, 'kurz', SCHOPF, band=T); zopf57(k)
    arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .33, ZIMT, ELFEN), c=KREIDE if not stufe else T, auf=T if not stufe else OCK, haut=haut, schiene=LED)
def burgbogner(k):
    """Bogner der Königsburg: großer Kompositbogen, langer Schuppenrock, hoher Helm mit Rossschweif"""
    fransenrock(k, T, KREIDE, .06); schuppen(k, M_BRONZE, M_GOLD, .2, .5, 7, 1.08); guertel(k, M_GOLD); koecher(k); sandalen(k, HAUT_OLIV, M_BRONZE); kopf(k, HAUT_OLIV, None, None, haare=False); hethut(k, M_BRONZE, GOLD, ELFEN, T, .35); arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .41, 0x5a2f20, M_GOLD), c=T, auf=OCK, haut=HAUT_OLIV, schiene=M_BRONZE)
def bauer(k, frau=0):
    """Bauer mit runder Kappe; aufgewertet Hethiterin mit langem Schleier über hoher Kappe"""
    if frau:
        robe(k, T, OCK, .02, w=.144, guertel_=OCK); stiefelbeine(k, KREIDE, LED); kopf(k, HAUT_OLIV, None, None, haare=False); haar(k, 'lang', SCHOPF)
        with im_kopf(k): haube(k, KREIDE, [(.085, .105), (.09, .112), (.086, .175), (.083, .2), (0, .21)], .02); reifband(k, OCK, .12, .0905, .018)
        tuch(k, KREIDE, lambda u, v: ((u - .5) * (.17 + .1 * v), .8 - .5 * v, -.085 - .05 * v + .06 * abs(u - .5) * 2 * (1 - v)), 6, 6)
    else: nackt(k, HAUT_ROTBRAUN); schoss(k, KREIDE, .12, .138, .288, 7, .045, T, breit=.03); schaerpe(k, T); riemen(k, 1, T, .032); tasche(k, 1); sandalen(k, HAUT_ROTBRAUN); kopf(k, HAUT_ROTBRAUN, None, 'voll', haare=False); pilz(k)
    h = HAUT_OLIV if frau else HAUT_ROTBRAUN; arme(k, 'haengt', None, None, c=T if frau else h, auf=OCK if frau else None, haut=h, schiene=GOLD if frau else LED)
def pilz(k, c=T, band=KREIDE):
    with im_kopf(k): haube(k, c, [(.084, .1), (.0905, .106), (.088, .14), (.068, .175), (.03, .19), (0, .192)], .06); reifband(k, band, .112, .091, .018)
def marijannu(k):
    """Marijannu: adliger Reiter in Goldschuppen, Ross mit Schuppenstirn und Federbusch"""
    pferd(k, 0x6a4230, 0x1f1410); decke(k, T, OCK, .24, 6, .11, -.24, quasten=KREIDE); brustgurt(k, ZIMT, GOLD, T); rossstirn(k, M_GOLD); sattel(k, ZIMT); reitbeine(k, KREIDE, LED2, M_BRONZE)
    with sitz(k): hemdrock(k, T, OCK); schuppen(k, M_GOLD, tint(M_GOLD, 1.2)); guertel(k, LAPIS); umhang(k, LAPIS, .34); kopf(k, HAUT_OLIV, None, None, haare=False); hethut(k, M_GOLD, T, ELFEN, T, .36)
    arme_reiter(k, 'reiter', lambda k, H: stange(k, H, 'lang', 1.18, .34, c=M_BRONZE, quaste=T), lambda k, H: acht(k, H, 'quer', (.11, .17), True), c=T, auf=OCK, haut=HAUT_OLIV, schiene=M_GOLD, beide=lambda k, s: schulter(k, s, M_GOLD, LAPIS))
def bote(k, stufe=0):
    """Bote der tausend Götter: leichter Reiter mit Wurfspeer; aufgewertet Lamellen"""
    haut = HAUT_BRAUN; pferd(k, 0xc99a5c if not stufe else 0xd8ccba, 0x4a2f1c if not stufe else 0x94877a); decke(k, KREIDE if not stufe else T, T if not stufe else OCK, .18, 5); brustgurt(k, LED2, M_BRONZE); sattel(k, LED); reitbeine(k, haut, LED2, M_BRONZE if stufe else None)
    with sitz(k): hemdrock(k, T, KREIDE); stufe and lamellen(k, M_BRONZE, ZIMT, schurz=False); schaerpe(k, ZIMT, False); umhang(k, T, .28); kopf(k, haut, None, None if stufe else 'voll', haare=False); hethut(k, M_BRONZE, GOLD, ELFEN, T, .41) if stufe else (pilz(k, T, OCK), zopf57(k))
    arme_reiter(k, 'reiter', lambda k, H: stange(k, H, 'blatt', 1.1, .3, c=M_BRONZE), lambda k, H: schild(k, (-.1, H[1], H[2]), 'rund', (.13, .13), -1.05, farben=muster('ring', T, KREIDE), rand=M_BRONZE, buckel=M_BRONZE), c=T, auf=KREIDE, haut=haut, schiene=LED)
def spaeher(k):
    """Späher: Kopftuch gegen Staub, Falbe, Widderhorn"""
    pferd(k, 0x8c5a38, 0xe5d6b8); decke(k, ZIMT, KREIDE, .16); satteltaschen(k, LED3, T); sattel(k, LED); reitbeine(k, KREIDE, LED2)
    with sitz(k): hemdrock(k, KREIDE, T); umhang(k, T, .36); riemen(k, 1, LED); kopf(k, HAUT_ROTBRAUN, None, 'schnurr', haare=False); kopftuch(k, T, KREIDE, .2, OCK)
    arme_reiter(k, 'zuegel', lambda k, H: horn(k, H, ELFEN, M_BRONZE, 1.35), None, c=KREIDE, auf=T, haut=HAUT_ROTBRAUN, schiene=LED)
def feuerreiter(k):
    """Feuerreiter aus Karkemisch: Bronzehelm, Lederweste mit Scheiben, Karabiner"""
    pferd(k, 0xa35a30, 0x28170f); decke(k, T, OCK, .2, 6); brustgurt(k, LED2, GOLD, KREIDE); holster(k); sattel(k, ZIMT); reitbeine(k, LAPIS, LED2)
    with sitz(k): hemdrock(k, T, OCK); lederpanzer(k, 0x7a4526); [scheibe(k, M_BRONZE, (x, y, vorn_z(y) + .018), .024, .01) for x, y in ((-.04, .44), (.04, .44), (0, .38))]; patronengurt(k, -1); kopf(k, HAUT_OLIV, None, 'voll', haare=False); hethut(k, ZIMT, GOLD, None, T, .29)
    arme_reiter(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner'), None, c=T, auf=OCK, haut=HAUT_OLIV, schiene=LED)
def eisenreiter(k):
    """Eisenreiter: geschmiedeter Kürass, hoher Eisenhelm, Säbel"""
    pferd(k, 0x46342e, 0x1a110e); decke(k, LAPIS, OCK, .24, 0, .1, -.25); brustgurt(k, GOLD, GOLD); rossstirn(k, STAHL); sattel(k, T); reitbeine(k, KREIDE, TINTE, STAHL)
    with sitz(k): hemd(k, T); schoss(k, T, .2, .135, .285, 8, .05, OCK); kuerass(k, 0x59606e, M_BRONZE); schaerpe(k, ZIMT, False); umhang(k, T, .32); kopf(k, HAUT_BRAUN, None, None, haare=False); hethut(k, STAHL, GOLD, ELFEN, T, .36, False)
    arme_reiter(k, 'zuegel', lambda k, H: schwert(k, H, .5, 'sichel', an=.55), None, c=T, auf=OCK, haut=HAUT_BRAUN, schiene=STAHL, beide=lambda k, s: schulter(k, s, STAHL, M_BRONZE))
def tabarna(k):
    """Büchsenmann des Tabarna: langer Mantelrock mit Fransen, Spitzmütze, Bajonett"""
    mantelkleid(k, T, OCK, .07, .148, KREIDE, ZIMT); riemen(k, 1, LED2, .03, o=.03); tasche(k, 1); stiefelbeine(k, KREIDE, LED2); kopf(k, HAUT_OLIV, None, None, haare=False); hethut(k, T, OCK, ELFEN, KREIDE, .31); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=T, auf=OCK, haut=HAUT_OLIV, schiene=None)
def arzawa(k):
    """Späher aus Arzawa: Löwenfell, Lederkappe, lange Büchse"""
    hemdrock(k, ZIMT, KREIDE); fellumhang(k, 0xc8974e, .34); guertel(k, LED2); patronengurt(k, 1, LED); pulverhorn(k); pluderhose(k, T, LED2); kopf(k, HAUT_BRAUN, None, 'voll', haare=False); pilz(k, T, OCK); zopf57(k); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail', HOLZ), None, c=ZIMT, auf=T, haut=HAUT_BRAUN, schiene=LED)
def eisenrohr(k):
    """Eisenrohrschütze: Halbpanzer aus Eisen, Lederschurz, Lunte"""
    fransenrock(k, KREIDE, T, .11, T); kuerass(k, 0x59606e, M_BRONZE, False); schaerpe(k, T); pulverhorn(k); sandalen(k, HAUT_ROTBRAUN, LED3, T); kopf(k, HAUT_ROTBRAUN, None, 'schnurr', haare=False); hethut(k, 0x59606e, GOLD, None, T, .27, False); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HOLZ), None, c=KREIDE, auf=T, haut=HAUT_ROTBRAUN, schiene=LED)
def pech(k):
    """Pechkugelwerfer: bloßer Oberkörper voller Ruß, Lederschurz, Kugeln im Netz"""
    nackt(k, HAUT_BRAUN); schoss(k, T, .14, .134, .288, 6, .05, OCK); schuerze(k, LED2, .08, .125, .235, .122); guertel(k, LED2); [kugel(k, TINTE, (.1 + .02 * i, .21 - .045 * (i % 2), .07 - .03 * i), (.03, .03, .03), 7) for i in range(3)]; sandalen(k, HAUT_BRAUN, LED3); kopf(k, HAUT_BRAUN, None, None, haare=False); haar(k, 'glatze', band=T); zopf57(k); arme(k, 'wurf', lambda k, H: topf(k, H, TINTE, ZIMT, .05), None, c=HAUT_BRAUN, haut=HAUT_BRAUN, schiene=LED, hand=LED2, w=1.03)
def sprenger(k):
    """Mineur mit Pulverfass"""
    fransenrock(k, ZIMT, KREIDE, .15, T); schuerze(k, LED, .08, .125, .235, .122); guertel(k, LED2); riemen(k, 1, T, .036); sandalen(k, HAUT_OLIV, LED3); kopf(k, HAUT_OLIV, None, 'voll', haare=False); pilz(k, T, ZIMT); arme(k, 'fass', None, None, c=ZIMT, auf=T, haut=HAUT_OLIV, schiene=LED, hand=LED2); pulverfass(k)
def traeger(k):
    """Sonnenstandarte von Alaca Höyük über langem Tuch mit Hirsch"""
    def spitze(k):
        rohr(k, M_GOLD, [(math.sin(a) * .1, .12 + math.cos(a) * .1, 0, .011, .011) for a in [i / 14 * TAU for i in range(15)]], 6, 1); dreh(k, M_GOLD, [(0, -.01), (.05, -.01), (.05, .01), (0, .018)], 14, p=(0, .12, 0), r=(PI / 2, 0, 0)); [rohr(k, M_GOLD, [(math.sin(a) * .04, .12 + math.cos(a) * .04, 0, .006, .006), (math.sin(a) * .14, .12 + math.cos(a) * .14, 0, .005, .005)], 5, 1) for a in [i / 8 * TAU for i in range(8)]]
    fransenrock(k, T, KREIDE, .05); schuppen(k, M_BRONZE, M_GOLD); guertel(k, M_GOLD); umhang(k, ZIMT, .34); sandalen(k, HAUT_BRAUN, M_BRONZE); kopf(k, HAUT_BRAUN, None, None, haare=False); hethut(k, M_GOLD, T, ELFEN, T, .34); arme(k, 'steht', lambda k, H: banner(k, H, 'spitz', .4, .54, lambda k: z_hirsch(k, .16), spitze, saum=OCK), lambda k, H: acht(k, H, 'ring', (.09, .15)), c=T, auf=OCK, haut=HAUT_BRAUN, schiene=M_GOLD)
def alte_frau(k):
    """„Alte Frau“, die Heilerin der Hethiter: dunkles Gewand, weißer Schleier, Kräuterkorb"""
    robe(k, LAPIS, OCK, .0, w=.15, guertel_=OCK, mitte=T); schulterkragen(k, T, .15, .4, 0, OCK); stiefelbeine(k, KREIDE, LED); heilertasche(k); kopf(k, HAUT2, 0xcfc8bc, None, haare=False); haar(k, 'lang', 0xcfc8bc)
    with im_kopf(k): haube(k, KREIDE, [(.085, .1), (.091, .108), (.084, .15), (.06, .185), (0, .198)], .05); reifband(k, T, .114, .0915, .02)
    tuch(k, KREIDE, lambda u, v: ((u - .5) * (.17 + .08 * v), .79 - .42 * v, -.085 - .045 * v + .06 * abs(u - .5) * 2 * (1 - v)), 6, 5); arme(k, 'locker', lambda k, H: heilstab(k, H, art='ast'), korb, c=LAPIS, auf=T, haut=HAUT2, schiene=None)
def meschedi(k):
    """Meschedi: königliche Leibwache, ganz in Gold, langer Mantel, Gewehr mit langem goldenem Bajonett"""
    fransenrock(k, T, KREIDE, .05); schuppen(k, M_GOLD, tint(M_GOLD, 1.25), .24, .5, 6); guertel(k, LAPIS); umhang(k, T, .44); sandalen(k, HAUT_OLIV, M_GOLD); kopf(k, HAUT_OLIV, None, None, haare=False); hethut(k, M_GOLD, LAPIS, ELFEN, T, .38); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True, lauf=M_GOLD), None, c=T, auf=GOLD, haut=HAUT_OLIV, schiene=M_GOLD, w=1.04, beide=lambda k, s: schulter(k, s, M_GOLD, KREIDE))
def loewenschuetze(k):
    """Schütze vom Löwentor: Löwenkopf über Feldrock, Repetierbüchse"""
    feldmantel(k, ZIMT, .1, GOLD, T, LED2); patronengurt(k, 1); stiefelbeine(k, KREIDE, LED2); kopf(k, HAUT_BRAUN, None, None, haare=False); hethut(k, T, OCK, None, OCK, .27); schulterkragen(k, T, .15, .41, 8, OCK); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HOLZ), None, c=ZIMT, auf=T, haut=HAUT_BRAUN, schiene=None)
def eisenspeer(k):
    """Eisenspeerträger: dunkle Eisenschuppen, mannshoher Turmschild mit Löwe, schwerer Speer"""
    fransenrock(k, T, ZIMT, .07); schuppen(k, 0x59606e, 0x7d8796, .22, .5, 6, 1.08); guertel(k, M_BRONZE); sandalen(k, HAUT_ROTBRAUN, 0x59606e); kopf(k, HAUT_ROTBRAUN, None, 'voll', haare=False); hethut(k, 0x59606e, M_BRONZE, ELFEN, T, .33, False)
    arme(k, 'steht', lambda k, H: stange(k, H, 'breit', 1.18, .34, c=0x59606e, r=.016, quaste=T), lambda k, H: schild(k, (-.045, H[1] - .01, H[2] + .05), 'acht', (.165, .27), farben=muster('glatt', T), rand=M_BRONZE, buckel=None, wolb=.02, zeichen=hirsch(.11, z_loewe, KREIDE)), c=0x59606e, auf=T, haut=HAUT_ROTBRAUN, schiene=0x59606e, w=1.04, beide=lambda k, s: schulter(k, s, 0x59606e, M_BRONZE))
def bergbogner(k):
    """Bergbogner der Kaschka-Berge: Ziegenfell, Kapuze mit Hörnern, großer Bogen"""
    hemdrock(k, LAPIS, T); fellumhang(k, FELL_BRAUN, .34, False); guertel(k, LED2); riemen(k, 1, LED2); koecher(k); stiefelbeine(k, ZIMT, LED3, FELL_HELL); kopf(k, HAUT2, None, 'voll', haare=False); kapuze(k, T, True, spitz=.04)
    with im_kopf(k), wichtig(k): [rohr(k, 0x8a7458, [(s * .055, .18, .02, .018, .018), (s * .085, .24, -.0, .016, .016), (s * .105, .28, -.05, .012, .012), (s * .115, .27, -.1, .004, .004)], 7, 2) for s in (1, -1)]
    arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .4, HOLZ2, ELFEN), c=LAPIS, auf=T, haut=HAUT2, schiene=LED)
# ---------- Schwerer Streitwagen: drei Mann, Achse in der Mitte bei z −.6, Pferde bei z +.44 ----------
ZW = -.6
def speer_wagen(k, H):
    with wichtig(k): stange(k, H, 'lang', 1.2, .3, c=M_BRONZE, quaste=T)
def streitwagen_(k):
    def zier(k, x): decke(k, T, KREIDE, .17, 5 if FEIN[0] else 0, .1, -.2); FEIN[0] and (brustgurt(k, ZIMT, M_BRONZE), rossstirn(k, M_BRONZE))
    gespann(k, ((.2, 0x7d5334, 0x2a1c14), (-.2, 0xb0926e, 0x4a3626)), .44, zier, (ZW + .25, .3), HOLZ2, mitte=True)
    with k.at((0, 0, ZW)):
        k.box(HOLZ, (0, .26, 0), (.76, .045, .58), b=0); k.beam(HOLZ2, (-.46, .27, 0), (.46, .27, 0), .05, .05, 0); O = [(-.38, -.29, .24), (-.38, .12, .3), (-.25, .29, .36), (.25, .29, .36), (.38, .12, .3), (.38, -.29, .24)]
        for (x0, z0, h0), (x1, z1, h1) in zip(O, O[1:]): gitter(k, [[(x0 + (x1 - x0) * u, .3 + (h0 + (h1 - h0) * u) * v, z0 + (z1 - z0) * u) for u in (0, .5, 1)] for v in (0, .5, 1)], lambda j, i: (T, 1.05 - .1 * j), False, (x0 + x1, 0, z0 + z1), True); rohr(k, HOLZ2, [(x0, .3 + h0, z0, .018, .018), (x1, .3 + h1, z1, .018, .018)], 6, 1, up=(0, 1, 0))
        [k.beam(HOLZ2, (x, .27, z), (x, .32 + h, z), .03, .03, 0) for x, z, h in O]
        with wichtig(k), k.at((0, .48, .3)): z_loewe(k, .15, M_GOLD)
        [rohr(k, ZIMT, [(s * .41, .34, -.2, .04, .04), (s * .41, .62, .04, .046, .046)], 7, 1) for s in (1,)]; [rohr(k, KREIDE, [(.41 + a, .6, .02 + b, .007, .007), (.41 + a, .72, .12 + b, .009, .009)], 4, 1) for a, b in ((.015, .01), (-.018, 0))]
    [wagenrad(k, i, (s * .475, .27, ZW), .27, 6, HOLZ, M_BRONZE, .055) for i, s in enumerate((1, -1))]; [strang(k, LED2, [(.2 + s * .05, .62, ZW + .32), (s * .14, .66, .1), (s * .2, .66, .72)], .006, 4) for s in (1, -1)]
    leute(k, (.2, .3, ZW + .1), 0, lambda k: (festbeine(k, KREIDE), hemd(k, KREIDE), schoss(k, KREIDE, .16, .13, .29, 6, .05, T), guertel(k, LED2), kopf(k, HAUT_OLIV, None, None, haare=False), pilz(k, T, OCK)), 'zuegel', None, None, .9, 0, c=KREIDE, auf=T, haut=HAUT_OLIV)
    leute(k, (-.2, .3, ZW + .1), 0, lambda k: (festbeine(k, KREIDE), hemd(k, T), schoss(k, T, .16, .13, .29, 6, .05, OCK), schuppen(k, M_BRONZE, tint(M_BRONZE, 1.2), n=4), kopf(k, HAUT_BRAUN, None, None, haare=False), hethut(k, M_BRONZE, GOLD, None, None, .28, False)), 'steht', None, lambda k, H: acht(k, H, 'flecken', (.125, .2)), .9, 0, c=T, auf=OCK, haut=HAUT_BRAUN)
    with k.at((0, .25, ZW - .15)):
        festbeine(k, KREIDE); hemdrock(k, T, OCK); schuppen(k, M_GOLD, tint(M_GOLD, 1.2)); guertel(k, LAPIS); umhang(k, T, .28); kopf(k, HAUT_OLIV, None, None, haare=False); hethut(k, M_GOLD, T, ELFEN, T, .36)
        arme(k, 'steht', speer_wagen, None, c=T, auf=OCK, haut=HAUT_OLIV, schiene=M_GOLD, beide=lambda k, s: schulter(k, s, M_GOLD, LAPIS))
FIG = volk(('u_f57',), u_spear_f57=speermann, u_spear_f57_1=lambda k: speermann(k, 1), u_sword_f57=sichler, u_sword_f57_1=lambda k: sichler(k, 1), u_archer_f57=kizzu, u_archer_f57_1=lambda k: kizzu(k, 1), u_xbow_v57=burgbogner, u_worker_f57=bauer, u_worker_f57_1=lambda k: bauer(k, 1), u_knight_f57=marijannu, u_rider_f57=bote, u_rider_f57_1=lambda k: bote(k, 1),
    u_scout_f57=spaeher, u_drag_f57=feuerreiter, u_cuir_v57=eisenreiter, u_musk_v57=tabarna, u_skirm_v57=arzawa, u_gunner_f57=eisenrohr, u_gren_v57=pech, u_keg_f57=sprenger, u_banner_f57=traeger, u_healer_f57=alte_frau, u_guard_v57=meschedi, u_rep_f57=loewenschuetze, u_sp57a_v57=eisenspeer, u_sp57b_v57=bergbogner, u_f57=streitwagen_)
FIG = {n: mager(f) for n, f in FIG.items()}
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(57, FIG)
