# Neuer Bildstil: Truppen der Vietnamesen (Volk 44, Đại Việt): flache Kegelhüte, kleine Spitzhüte mit Messingknauf, gewickelte Turbane, nackte Füße, braunes Leinen und roter Lack, Bambus, Doppelbolzen-Armbrust, Feuerrohr
#   Blender -b --factory-startup --python bannermark/blender/stilf_44.py [-- bild.png fern u_musk_v44 …]      danach: node bannermark/tools/pack.mjs st44 sh44
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
from stilextra_antike import mager
from stilextra_ostasien import dreh, schwarzhaar, spitzbart, dutt, langbogen, hornbogen, rundhut, topfhelm, nietenrock, HAAR_OST
schwarzhaar(); S.GOLD = M_GOLD; BRAUN, ROTL, LACK, GELB, KREME, INDIGO, BAMB, GRUEN, HANF = 0x7d4a36, 0xa82f22, 0x33241f, 0xe2b13c, 0xf2e8d2, 0x3a4058, 0xbfae5c, 0x4f8a5c, 0xcdb98e; HO, HB = HAUT_OLIV, HAUT_BRAUN
def W(f):
    """Waffe schützen: aus der Ferne darf kein Schaft wegfallen"""
    def g(k, H):
        with wichtig(k): f(k, H)
    return g
def lotos44(k, r=.06, c=KREME): [platte(k, c, [(0, 0), (r * .34, r * .7), (0, r * 1.5), (-r * .34, r * .7)], .01, (math.sin(a) * r * .1, -r * .5, .002 * i), (0, 0, -a)) for i, a in enumerate((-1.15, 1.15, -.6, .6, 0))]
def nonla(k, r=.19, h=.13, c=STROH, rand=0xa88a4a, band=T): kegelhut(k, c, r, h, rand, band)
def nondau(k, c=ROTL, rand=M_GOLD, busch=None, r=.125):
    """Kleiner Soldatenhut: flacher Kegel mit Messingknauf und Kinnband"""
    with im_kopf(k): dreh(k, [rand, c, tint(c, 1.1), c, c], [(r, .112), (r + .004, .122), (r * .62, .16), (r * .2, .198), (0, .204)], 26, s=(1, 1, 1.03)); rohr(k, rand, [(0, .19, 0, .03, .03), (0, .215, 0, .022, .022), (0, .25, 0, .003, .003)], 10, 2); busch and [rohr(k, busch, [(0, .215, 0, .01, .01), (s * .03, .29, -.01, .022, .014), (s * .05, .35, -.03, .003, .003)], 8, 3, mt(busch)) for s in (-1, 1)]; [rohr(k, T, [(s * .085, .12, .01, .006, .006), (s * .06, .03, .06, .006, .006)], 5, 1, 't') for s in (1, -1)]
def khan(k, c=INDIGO, h=.8): turban(k, c, T, h=h)
def nackt44(k, c=T, h=HB, bemalt=True): nackt(k, h, None); schoss(k, c, .15, .14, .285, 8, .05, KREME); schaerpe(k, ROTL); bemalt and [strang(k, 0x5a4a58, [(s * .03, .46, .112), (s * .07, .42, .118), (s * .05, .37, .122), (s * .085, .34, .112)], .006) for s in (1, -1)]
def fuesse(k, h=HB, hose=None, schuh=None): barfuss(k, h, hose, schuh=schuh)
def lackpanzer(k, c=ROTL, c2=GELB): lamellen(k, c, c2, schurz=True); schulterkragen(k, T, .152, .42, saum=c2)
def rund(a=ROTL, b=T, r=.155): return lambda k, H: schild(k, (-.045, H[1] - .01, H[2] + .055), 'rund', (r, r), farben=muster('ringe', a, b, GELB), rand=LACK, wolb=.045, buckel=M_GOLD)
def lang44(k, H): schild(k, (-.045, H[1] + .0, H[2] + .055), 'eck', (.125, .215), farben=muster('mitte', T, KREME), rand=M_GOLD, wolb=.03, buckel=None, zeichen=lambda k: lotos44(k, .075, M_GOLD))
def bambusspeer(k, H, L=1.06):
    b = schaft(k, H, L, .33, BAMB, .016); [rohr(k, 0x8f8442, [(b.x, y, b.z - (b.y - y) * .1, .019, .019), (b.x, y + .012, b.z - (b.y - y) * .1, .019, .019)], 8, 1) for y in [b.y - .18 - i * .22 for i in range(5)]]; platte(k, 0xe0d49a, [(-.016, 0), (.016, 0), (0, .17)], .014, tuple(b), (0, .6, 0))
# ---------- Fußvolk ----------
def giao(k, stufe=0):
    """Giáo-Speerträger: braune Jacke, flacher Kegelhut, hoher Lackschild; aufgewertet roter Lackpanzer und Messinghut"""
    kimono(k, BRAUN if not stufe else T, T if not stufe else GELB, None, LED2, .1)
    if stufe: lackpanzer(k)
    fuesse(k, HO, T if not stufe else ROTL, STROH if stufe else None); kopf(k, HO, None, None if not stufe else 'schnurr', haare=False); nondau(k, ROTL, busch=T) if stufe else nonla(k, .18, .12); arme(k, 'steht', W(lambda k, H: stange(k, H, 'blatt', 1.2, .33, holz=BAMB, quaste=ROTL, s=1.05)), lang44, c=BRAUN if not stufe else T, auf=T if not stufe else GELB, haut=HO, schiene=LED2 if stufe else None)
def dao_(k):
    """Đao-Kämpfer: nackter, tätowierter Oberkörper, Haarknoten, breites Hiebschwert, runder Rattanschild"""
    nackt44(k); riemen(k, 1, LED2, .034); fuesse(k, HB, T); kopf(k, HB, None, 'schnurr', haare=False); dutt(k, ROTL); arme(k, 'steht', W(lambda k, H: schwert(k, H, .5, 'breit', parier=M_GOLD, griff_=ROTL, an=.6)), rund(), c=HB, haut=HB, schiene=ROTL, w=1.04)
def flussbogner(k, stufe=0):
    """Bogner vom Roten Fluss: Indigo-Turban, freie Schulter, langer Bambusbogen; aufgewertet Messinghut und Brustschutz"""
    nackt(k, HB, None); schoss(k, T, .13, .145, .285, 8, .05, KREME); schaerpe(k, ROTL); riemen(k, 1, T, .07); koecher(k, n=8)
    if stufe: lamellen(k, 0x8a5a3a, T, schurz=False); schulterkragen(k, ROTL, .15, .42, saum=GELB)
    fuesse(k, HB, None if not stufe else INDIGO); kopf(k, HB, None, None, haare=False); nondau(k, LACK, busch=None) if stufe else khan(k); arme(k, 'bogen', pfeil, lambda k, H: langbogen(k, H, L=.38) if not stufe else hornbogen(k, H), c=HB if not stufe else T, haut=HB, schiene=LED2)
def coloa(k):
    """Armbrustschütze von Cổ Loa: Federhaube, grüner Umhang, Lederpanzer"""
    kimono(k, T, GELB, None, ROTL, .12); lederpanzer(k, 0x8a5a3a, LED2); koecher(k, n=7); fuesse(k, HO, BRAUN); kopf(k, HO, None, 'schnurr', haare=False); haar(k, 'kurz', HAAR_OST)
    with im_kopf(k): reifband(k, M_GOLD, .116, .089, .022); federn(k, [(c, .05 * (i - 2), .125, .07, .2 - .02 * abs(i - 2)) for i, c in enumerate((KREME, T, KREME, T, KREME))], 7)
    arme(k, 'armbrust', armbrust, None, c=T, auf=BRAUN, haut=HO, schiene=LED2)
def siedler(k, frau=0):
    """Reisbauer in Braun mit Kegelhut; aufgewertet Händlerin im langen geschlitzten Kleid"""
    if frau: mantelkleid(k, T, KREME, .0, .15, 0xf0c8a0, ROTL, schraeg=True); stiefelbeine(k, KREME, KREME); kopf(k, HO, None, None, haare=False); haar(k, 'zopf', HAAR_OST); nonla(k, .19, .125, 0xf0dca8, ROTL, ROTL)
    else: kimono(k, BRAUN, T, None, T, .15); fuesse(k, HB, LACK); kopf(k, HB, None, None, haare=False); nonla(k, .205, .135)
    arme(k, 'haengt', None, None, c=BRAUN if not frau else T, auf=T if not frau else KREME, haut=HB if not frau else HO)
def arkebusier(k):
    """Giao-Chỉ-Arkebusier: schwarzer Lackhut mit Messingspitze, rote Jacke, schlanke Büchse mit Messing"""
    mantelkleid(k, ROTL, GELB, .1, .146, KREME, LED2, schraeg=True); hemd(k, T, 1.1, 1.11, unten=.3); patronengurt(k, 1, LED2, 0xe6cf9a); pulverhorn(k); fuesse(k, HO, KREME); kopf(k, HO, None, 'schnurr', haare=False); nondau(k, LACK, M_GOLD, T, .145); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', 0x6a3426, M_GOLD), None, c=ROTL, auf=T, haut=HO)
def lamson(k):
    """Lam-Sơn-Jäger: Blätterumhang, Indigokleid, Turban, lange Büchse"""
    kimono(k, INDIGO, T, None, ROTL, .15)
    for j in range(2): n = 12 if FEIN[0] else 7; [platte(k, (0x6f8f3c, 0x86a44a, 0x5c7a34)[(i + j) % 3], [(-.035, .05), (.035, .05), (.028, -.04), (0, -.1), (-.028, -.04)], .008, (math.sin(a) * (.165 - .03 * j), .41 + .055 * j, math.cos(a) * (.14 - .025 * j)), (-.5, a, 0)) for i in range(n) for a in [(i + .5 * j) / n * TAU]]
    pulverhorn(k); tasche(k, 1); fuesse(k, HB, None, LACK); kopf(k, HB, None, 'voll', haare=False); khan(k, T, .85); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail', HOLZ), None, c=INDIGO, auf=T, haut=HB)
def zuendtopf(k):
    """Zündtopfwerfer: nackter Oberkörper, Lederschürze, glasierter Tontopf mit Flamme"""
    nackt44(k, T, HO, False); schuerze(k, 0x6a4030, .08, .12, .24, .125); riemen(k, -1, ROTL, .05); [dreh(k, 0xb5653f, [(0, -.045), (.034, -.03), (.036, .0), (.018, .022), (.022, .03), (0, .032)], 9, p=(s * .125, .25, .06)) for s in (1, -1)]; fuesse(k, HO, BRAUN); kopf(k, HO, None, 'voll', haare=False); dutt(k, T); arme(k, 'wurf', lambda k, H: topf(k, H, 0xb5653f, T, .056), None, c=HO, haut=HO, schiene=LED2, w=1.05)
def sunglenh(k):
    """Súng-Lệnh-Schütze: Signalmörser aus Bronze am Bambusschaft"""
    def rohr_(k, H):
        gewehr(k, H, 'buechse', BAMB, M_GOLD)
        with k.at((H[0] + .01, H[1] + .03, H[2]), .02, 1, -.02): rohr(k, M_BRONZE, [(0, 0, .06, .03, .03), (0, 0, .12, .05, .05), (0, 0, .26, .044, .044), (0, 0, .36, .05, .05), (0, 0, .4, .068, .068), (0, 0, .402, .046, .046)], 12, 1, up=(0, 1, 0)); scheibe(k, 0x1d1815, (0, 0, .402), .046, .002); [rohr(k, tint(M_BRONZE, 1.2), [(0, 0, z, .054, .054), (0, 0, z + .02, .054, .054)], 12, 1, up=(0, 1, 0)) for z in (.14, .24)]
    nackt(k, HB, None); schoss(k, T, .13, .145, .285, 8, .05, GELB); fellweste(k, BRAUN, .29, .0); schaerpe(k, ROTL); fuesse(k, HB, LACK); kopf(k, HB, None, 'schnurr', haare=False); khan(k, KREME, .8); arme(k, 'gewehr', rohr_, None, c=HB, auf=T, haut=HB, schiene=LED2, w=1.03)
def sprenger(k):
    """Sprengmeister: Schilfmantel, Stirntuch, Bambusfass"""
    nackt44(k, BRAUN, HB, False); hemd(k, T, 1.05, 1.06, unten=.3); riemen(k, 1, LED2, .034); fuesse(k, HB, T); kopf(k, HB, None, None, haare=False); dutt(k, ROTL); arme(k, 'fass', None, None, c=HB, auf=T, haut=HB, hand=LED2, schiene=LED2); pulverfass(k, c=BAMB, reif_=LACK)
def traeger(k):
    """Fahnenträger: goldgelbes Kleid, Fünffarbenfahne mit gezacktem Flammenrand"""
    def f44(k, H):
        b = schaft(k, H, 1.35, .24, ROTL, .014); dreh(k, M_GOLD, [(.012, 0), (.03, .04), (.004, .14)], 9, p=tuple(b)); x, y, z = b; w, h = .46, .46; w_ = lambda u: z + .03 * math.sin(u * 5); q_ = lambda a0, a1, o, c: tuch(k, c, lambda u, v: (x - .02 - w * (a0 + (a1 - a0) * u), y - .03 - h * (a0 + (a1 - a0) * v), w_(a0 + (a1 - a0) * u) + o), 6, 4)
        q_(0, 1, 0, T); [(q_(.16, .84, s * .009, GELB), q_(.27, .73, s * .015, T), q_(.4, .6, s * .021, ROTL)) for s in (1, -1)]
        for i in range(5): t = (i + .5) / 5; c = T if i % 2 else ROTL; platte(k, c, [(-.046, 0), (.046, 0), (0, -.08)], .01, (x - .02 - w * t, y - .03 - h, w_(t)), m=mt(c)); platte(k, c, [(-.046, 0), (0, .08), (.046, 0)], .01, (x - .02 - w * t, y - .03, w_(t)), m=mt(c)); platte(k, c, [(0, -.046), (0, .046), (-.085, 0)], .01, (x - .02 - w, y - .03 - h * t, w_(1)), m=mt(c))
    mantelkleid(k, GELB, ROTL, .03, .155, T, T, schraeg=True); schulterkragen(k, T, .155, .415, 7, ROTL); stiefelbeine(k, KREME, LACK); kopf(k, HO, None, None, haare=False); spitzbart(k, .08); khan(k, LACK, .9); arme(k, 'steht', W(f44), None, c=GELB, auf=T, haut=HO)
def heiler(k):
    """Kräuterfrau: weißes langes Kleid, breiter heller Kegelhut, Lotosstab"""
    def stab(k, H): b = schaft(k, H, .72, .24, BAMB, .013); [platte(k, c, [(0, 0), (.03, .05), (0, .12), (-.03, .05)], .012, tuple(b), (-.5, a, 0)) for a, c in [(i * TAU / 6, 0xf0a8b8 if i % 2 else 0xf8d0d8) for i in range(6)]]; kugel(k, LICHT, (b.x, b.y + .05, b.z), .03, 9)
    mantelkleid(k, WEISS, T, .02, .15, KREME, T, schraeg=True); stiefelbeine(k, KREME, KREME); kopf(k, HO, None, None, haare=False); haar(k, 'lang', HAAR_OST); nonla(k, .21, .13, 0xf6ecd0, T, T); arme(k, 'locker', stab, korb, c=WEISS, auf=T, haut=HO)
def palastwache(k):
    """Palastwache von Thăng Long: Goldlack, roter Hut mit zwei Schweifen, geschnitzte Büchse"""
    mantelkleid(k, ROTL, M_GOLD, .07, .155, KREME, None); lamellen(k, M_GOLD, ROTL, schurz=True); schulterkragen(k, T, .158, .41, 9, M_GOLD); schaerpe(k, T); scheide(k, .34, ROTL, True, .02); stiefelbeine(k, T, LACK); kopf(k, HO, None, 'schnurr', haare=False); nondau(k, ROTL, M_GOLD, T, .15); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', ROTL, M_GOLD), None, c=ROTL, auf=M_GOLD, haut=HO, schiene=M_GOLD, beide=lambda k, s: schulterband(k, s, M_GOLD, T))
def tayson(k):
    """Tây-Sơn-Schütze: rotes Kopftuch, offene blaue Jacke, Gurt, Steinschlossgewehr mit Bajonett"""
    nackt(k, HB, None); fellweste(k, T, .27, .0); schoss(k, T, .16, .14, .285, 8, .04, KREME); patronengurt(k, 1, LED2); patronengurt(k, -1, LED2); schaerpe(k, ROTL); fuesse(k, HB, BRAUN, STROH); kopf(k, HB, None, None, haare=False); khan(k, ROTL, .75); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HOLZ, bajonett=True), None, c=T, auf=ROTL, haut=HB)
def noschuetze(k):
    """Nỏ-Schütze: große Armbrust mit zwei Bolzen, Hut mit Hahnenfedern, Köcher mit vielen Bolzen"""
    def no(k, H):
        armbrust(k, H)
        with k.at((H[0] - .03, H[1] + .035, H[2] - .02), .1): rohr(k, BAMB, [(-.27, .012, .06, .008, .008), (-.16, .012, .17, .016, .013), (0, .012, .23, .022, .018), (.16, .012, .17, .016, .013), (.27, .012, .06, .008, .008)], 9, 3, 'v', up=(0, 1, 0)); [(rohr(k, ROTL, [(s * .016, .034, .0, .007, .007), (s * .016, .034, .32, .007, .007)], 6, 1), platte(k, STAHL, [(0, .06), (-.02, 0), (.02, 0)], .01, (s * .016, .034, .32), (PI / 2, 0, 0)), platte(k, T, [(-.018, 0), (.018, 0), (.018, .05), (-.018, .05)], .006, (s * .016, .04, .0), (PI / 2, 0, 0), m='t')) for s in (1, -1)]
    kimono(k, BRAUN, T, None, ROTL, .12); schuppen(k, 0x9a6a3c, GELB, .29, .48, 4); schulterkragen(k, T, .15, .42, 7, GELB); koecher(k, n=10); fuesse(k, HO, INDIGO, STROH); kopf(k, HO, None, 'schnurr', haare=False); nonla(k, .17, .12, 0x6a4030, M_GOLD)
    with im_kopf(k): federn(k, [(T, -.03, .2, -.04, .2), (ROTL, .03, .2, -.04, .17)], 7)
    arme(k, 'armbrust', W(no), None, c=BRAUN, auf=T, haut=HO, schiene=LED2)
def fallensteller(k):
    """Fallensteller: Bündel angespitzter Bambuspfähle auf dem Rücken, Blattkranz, Bambusspeer"""
    nackt44(k, T, HB); [(lambda x, l: (rohr(k, BAMB if i % 2 else 0xa39a4c, [(x - .1, .2, -.15 - .02 * (i % 2), .018, .018), (x + .12, .62 + l, -.16 - .02 * (i % 2), .018, .018)], 7, 1), rohr(k, 0xe8dca0, [(x + .12, .62 + l, -.16 - .02 * (i % 2), .018, .018), (x + .145, .71 + l, -.162 - .02 * (i % 2), .002, .002)], 7, 1)))(-.07 + .04 * i, .03 * (i % 3)) for i in range(5)]; riemen(k, 1, LED, .034); tasche(k, 1); fuesse(k, HB, None, LACK); kopf(k, HB, None, 'voll', haare=False); haar(k, 'kurz', HAAR_OST)
    with im_kopf(k): reifband(k, T, .112, .09, .02); [platte(k, (0x6f8f3c, 0x86a44a)[i % 2], [(0, 0), (.022, .04), (0, .1), (-.022, .04)], .007, (math.sin(a) * .09, .13, math.cos(a) * .09), (-.35, a, .2 * (-1) ** i)) for i in range(9) for a in [i / 9 * TAU]]
    arme(k, 'steht', W(bambusspeer), None, c=HB, haut=HB, schiene=LED2, w=1.03)
def feuerrohr(k):
    """Hỏa-Hổ-Träger, der Feuertiger: dickes Bambusrohr mit Tigerstreifen speit Flammen"""
    def tiger(k, H):
        b = schaft(k, H, 1.0, .3, LACK, .015); x, y, z = b; L = lambda t: (x, y - .36 + t, z - .036 + t * .1); r0, r1 = L(0), L(.44); rohr(k, GELB, [(*r0, .036, .036), (*L(.2), .04, .04), (*r1, .05, .05)], 12, 2); [rohr(k, c, [(*L(t), w, w), (*L(t + .035), w, w)], 12, 1, mt(c)) for t, c, w in ((.0, T, .044), (.09, LACK, .042), (.17, T, .045), (.25, LACK, .045), (.33, ROTL, .049), (.41, T, .056))]; flamme(k, L(.43), 1.9); [flamme(k, (L(.42)[0] + s * .03, L(.42)[1], L(.42)[2]), 1.2) for s in (1, -1)]
    kimono(k, T, GELB, None, ROTL, .1); lederpanzer(k, 0x6a4030, LACK); schulterkragen(k, ROTL, .15, .42); fuesse(k, HO, LACK, LACK); kopf(k, HO, None, 'voll', haare=False); tierkopf(k, 'tiger') if False else kapuze(k, ROTL, True, 0, 1.03)
    with im_kopf(k): reifband(k, GELB, .118, .1, .026)
    arme(k, 'steht', W(tiger), None, c=T, auf=ROTL, haut=HO, hand=LED2, schiene=LED2)
# ---------- Reiter ----------
def ross(k, c, m, dec=T, saum=GELB, stirn=False): pferd(k, c, m); decke(k, dec, saum, .18, 3 if saum == GELB else 0, .1, -.22); brustgurt(k, ROTL, M_GOLD, T if dec != T else ROTL); stirn and rossstirn(k, M_GOLD); sattel(k, LED2)
def thanhhoa(k, stufe=0):
    """Reiter aus Thanh Hóa: Kegelhut und braune Jacke; aufgewertet Lackpanzer"""
    ross(k, 0x8a5636 if not stufe else 0xc08a52, 0x1f1612 if not stufe else 0x3a2418, T, KREME if not stufe else GELB); reitbeine(k, BRAUN if not stufe else ROTL, HB if not stufe else LACK)
    with sitz(k): kimono(k, BRAUN if not stufe else T, T if not stufe else GELB, None, LED2, .19); stufe and lackpanzer(k); kopf(k, HO, None, None if not stufe else 'schnurr', haare=False); nondau(k, LACK, busch=T) if stufe else nonla(k, .185, .12); None
    arme_reiter(k, 'reiter', W(lambda k, H: stange(k, H, 'blatt', 1.15, .34, holz=BAMB, quaste=ROTL)), lambda k, H: schild(k, (-.045, H[1] - .01, H[2] + .055), 'rund', (.135, .135), farben=muster('ringe', T, KREME, GELB), rand=LACK, wolb=.04, buckel=M_GOLD), c=BRAUN if not stufe else T, auf=T if not stufe else GELB, haut=HO, schiene=LED2)
def thientu(k):
    """Thiên Tử Quân, Leibreiter: Schimmel, rotgoldener Lackpanzer, Goldhelm, Hellebarde"""
    ross(k, 0xeae2d4, 0xc8bba8, T, M_GOLD, True); reitbeine(k, ROTL, LACK, M_GOLD)
    with sitz(k): kimono(k, ROTL, M_GOLD, None, None or LED2, .18); lamellen(k, ROTL, M_GOLD, schurz=False); schulterkragen(k, T, .155, .42, 7, M_GOLD); umhang(k, T, .3); kopf(k, HO, None, 'voll', haare=False); topfhelm(k, M_GOLD, ROTL, T, ROTL, True, .15, 0)
    arme_reiter(k, 'reiter', W(lambda k, H: stange(k, H, 'glefe', 1.25, .36, holz=ROTL, quaste=ROTL, s=1.1)), None, c=ROTL, auf=M_GOLD, haut=HO, schiene=M_GOLD, beide=lambda k, s: schulterband(k, s, ROTL, M_GOLD))
def spaeher(k):
    """Kundschafter: nackter Oberkörper, Turban, Büffelhorn"""
    pferd(k, 0xd8b98a, 0x4a3020); decke(k, T, KREME, .15); satteltaschen(k); sattel(k, LED2); reitbeine(k, INDIGO, HB)
    with sitz(k): nackt(k, HB, None); schoss(k, INDIGO, .2, .135, .285, 6, .03); riemen(k, 1, T, .07); schaerpe(k, ROTL); kopf(k, HB, None, None, haare=False); khan(k, T, .8)
    arme_reiter(k, 'zuegel', lambda k, H: horn(k, H, LACK, M_GOLD, 1.3), None, c=HB, haut=HB, schiene=ROTL)
def trinh(k):
    """Trịnh-Karabinier: schwarzer Lackhut, rote Jacke, kurze Büchse"""
    ross(k, 0x4a3228, 0x1a1210, T, KREME); holster(k); reitbeine(k, KREME, LACK)
    with sitz(k): mantelkleid(k, ROTL, T, .19, .146, KREME, LED2, schraeg=True); schulterkragen(k, T, .15, .42); patronengurt(k); kopf(k, HO, None, 'schnurr', haare=False); nondau(k, LACK, M_GOLD, None, .165)
    arme_reiter(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner', HOLZ2, M_GOLD), None, c=ROTL, auf=T, haut=HO)
def lackreiter(k):
    """Lackpanzerreiter: schwarzes Ross in rotem Lack, schwarzer Panzer, Säbel"""
    pferd(k, 0x3a2c28, 0x120d0c); panzerdecke(k, ROTL, 0xc4523a); decke(k, T, M_GOLD, .16, 4, .1, -.2, quasten=ROTL); rossstirn(k, M_GOLD); sattel(k, LED2); reitbeine(k, T, LACK, M_GOLD)
    with sitz(k): kimono(k, T, M_GOLD, None, LED2, .18); lamellen(k, LACK, M_GOLD, schurz=False); schulterkragen(k, T, .152, .43, 7, M_GOLD); kopf(k, HO, None, 'voll', haare=False); topfhelm(k, LACK, M_GOLD, T, T, True, .14, 0)
    arme_reiter(k, 'reiter', W(lambda k, H: schwert(k, H, .58, 'breit', parier=M_GOLD, griff_=ROTL, an=.4)), None, c=T, auf=M_GOLD, haut=HO, schiene=LACK, beide=lambda k, s: schulterband(k, s, LACK, M_GOLD))
FIG = volk((), u_spear_f44=giao, u_spear_f44_1=lambda k: giao(k, 1), u_sword_f44=dao_, u_archer_f44=flussbogner, u_archer_f44_1=lambda k: flussbogner(k, 1), u_xbow_v44=coloa, u_worker_f44=siedler, u_worker_f44_1=lambda k: siedler(k, 1), u_knight_f44=thientu, u_rider_f44=thanhhoa, u_rider_f44_1=lambda k: thanhhoa(k, 1), u_scout_f44=spaeher, u_drag_f44=trinh, u_cuir_v44=lackreiter,
    u_musk_v44=arkebusier, u_skirm_v44=lamson, u_gunner_f44=sunglenh, u_gren_v44=zuendtopf, u_keg_f44=sprenger, u_banner_f44=traeger, u_healer_f44=heiler, u_guard_v44=palastwache, u_rep_f44=tayson, u_f44=noschuetze, u_sp44a_v44=fallensteller, u_sp44b_v44=feuerrohr)
FIG = {n: mager(f) for n, f in FIG.items()}
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(44, FIG)
