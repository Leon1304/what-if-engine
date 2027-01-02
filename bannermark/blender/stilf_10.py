# Neuer Bildstil: Truppen der Samurai (Volk 10): schwarz und rot lackierte Panzer mit Schnüren in Spielerfarbe, Helme mit Hörnern und Mond, Rückenfahnen, flache Lackhüte, Strohmäntel, Langbogen
#   Blender -b --factory-startup --python bannermark/blender/stilf_10.py [-- bild.png fern u_musk_v10 …]      danach: node bannermark/tools/pack.mjs st10 sh10
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
from stilextra_antike import mager
from stilextra_ostasien import schwarzhaar, spitzbart, dutt, rueckenfahne, langbogen, HAAR_OST
schwarzhaar(); S.GOLD = M_GOLD; LACK, LACKROT, INDIGO, STROH_, KREME, GRAUB = 0x2f2b33, 0xa33226, 0x39405e, 0xd9bb7c, 0xf3ead6, 0x6f6a66; HO = HAUT_OLIV
def W(f):
    """Waffe schützen: aus der Ferne darf kein Schaft wegfallen"""
    def g(k, H):
        with wichtig(k): f(k, H)
    return g
def raute(k, r=.05, c=WEISS, d=.006): platte(k, c, [(0, r), (r * .8, 0), (0, -r), (-r * .8, 0)], d, m=mt(c)); platte(k, T, [(0, r * .5), (r * .4, 0), (0, -r * .5), (-r * .4, 0)], d * 1.6, m='t')
def jingasa(k, c=LACK, rand=GOLD, r=.168):
    """Flacher lackierter Kriegerhut mit Raute"""
    kegelhut(k, c, r, .075, rand, None)
    with im_kopf(k), wichtig(k), k.at((0, .158, .085), 0, 1, -.95): raute(k, .03, GOLD)
def strohmantel(k, c=STROH_, l=.3):
    """Mino: Regenmantel aus Reisstroh in Lagen"""
    for i, (y, r) in enumerate(((.47, .15), (.39, .17))): rohr(k, tint(c, 1 - .08 * i), [(0, y + .045, -.004, .08 + .03 * i, .072 + .025 * i), (0, y, -.006, r * .86, r * .74), (0, y - l * .42, -.01, r * 1.08, r * .96)], 20, 2, 'v', (.72, 1.08), fold=lambda t, h: 1 + (.03 + .07 * t) * math.cos(h * 12 + t * 2))
def fuesse(k, c=0x3a3540, band=KREME): pluderhose(k, c, band, False, .9)
def panzer(k, c=LACK, schnur=T, rock=T): hemdrock(k, rock, None); do_ruestung(k, c, schnur, M_GOLD)
def so(c=LACK, schnur=T): return lambda k, s: sode(k, s, c, schnur)
def katana_(k, H, L=.46, an=.72): schwert(k, H, L, 'katana', parier=GOLD, griff_=0x3a2f4a, an=an)
def zweischwerter(k): scheide(k, .3, LACK, True, .03); scheide(k, .19, LACKROT, True, .02)
def hoerner(k, c=GOLD, s=1.):
    """Große geschwungene Helmzier"""
    with im_kopf(k), wichtig(k): [rohr(k, c, [(q_ * .01, .13, .108, .02, .007), (q_ * .06 * s, .165, .118, .024, .007), (q_ * .115 * s, .24, .108, .018, .006), (q_ * .125 * s, .34 * s ** .5, .085, .004, .003)], 7, 3) for q_ in (1, -1)]
# ---------- Fußvolk ----------
def yari(k, stufe=0):
    """Yari-Ashigaru: Lackhut, leichter Brustpanzer, sehr langer Spieß, Rückenfahne; aufgewertet roter Panzer und Helm mit Mond"""
    if stufe: panzer(k, LACKROT, T, KREME); fuesse(k, INDIGO); kopf(k, HO, None, 'schnurr', haare=False); kabuto(k, LACKROT, GOLD, 'mond', T)
    else: kimono(k, T, KREME, None, LED2, .15); rohr(k, LACK, [(0, .27, 0, .105, .093), (0, .34, .003, .112, .098), (0, .43, .006, .128, .106), (0, .475, 0, .112, .084)], 20, 2); [platte(k, LACK, [(-.045, -.045), (.045, -.045), (.04, .04), (-.04, .04)], .012, (math.sin(a) * .122, .225, math.cos(a) * .108), (-.15, a, 0)) for a in (-.5, .5, PI)]; fuesse(k, GRAUB); kopf(k, HO, None, None, haare=False); jingasa(k)
    rueckenfahne(k, T, lambda k: raute(k, .05)); arme(k, 'steht', W(lambda k, H: stange(k, H, 'lang', 1.3, .34, holz=LACK if not stufe else LACKROT, quaste=None if not stufe else WEISS)), None, c=T if not stufe else KREME, auf=KREME if not stufe else T, haut=HO, schiene=LACK, beide=so(LACKROT) if stufe else None)
def naginata(k):
    """Naginata-Kämpfer: weiße Mönchskapuze, weite weiße Hose, schwarzer Panzer, Schwertlanze"""
    kimono(k, KREME, T, 0xf0e6d2, T, .04); do_ruestung(k, LACK, T, M_GOLD); pluderhose(k, KREME, 0x4a3b30, False, 1.1); kopf(k, HAUT, None, 'voll', haare=False); kapuze(k, WEISS, True, 0, 1.06); zweischwerter(k); arme(k, 'steht', W(lambda k, H: stange(k, H, 'naginata', 1.12, .34, holz=LACKROT, band=T, s=1.25, quaste=None)), None, c=KREME, auf=T, schiene=LACK, w=1.03)
def yumi(k, stufe=0):
    """Yumi-Schütze: Langbogen, hohe schwarze Kappe, ein Ärmel in Spielerfarbe; aufgewertet Helm mit Sonne und Rückenköcher"""
    kimono(k, KREME if not stufe else T, T if not stufe else KREME, INDIGO if not stufe else LACKROT, T if not stufe else GOLD, .05); koecher(k, n=8); fuesse(k, INDIGO)
    if stufe: do_ruestung(k, LACK, T, M_GOLD); kopf(k, HO, None, 'schnurr', haare=False); kabuto(k, LACK, GOLD, 'sonne', T)
    else:
        riemen(k, 1, T, .032); kopf(k, HO, None, None, haare=False); haar(k, 'kurz', HAAR_OST)
        with im_kopf(k): reifband(k, T, .112, .084, .022); rohr(k, LACK, [(0, .145, -.01, .066, .068), (0, .2, -.015, .056, .058), (0, .255, -.035, .04, .04), (0, .262, -.07, .024, .018), (0, .24, -.09, .008, .008)], 14, 2)
    arme(k, 'bogen', pfeil, lambda k, H: langbogen(k, H, .46, LACK if not stufe else LACKROT, GOLD), c=T, auf=KREME, haut=HO, schiene=LACK if stufe else LED, beide=so() if stufe else None)
def ashigaru_gewehr(k):
    """Teppō-Ashigaru der frühen Zeit: runder Strohhut, blaue Jacke, kurze dicke Luntenbüchse"""
    kimono(k, T, KREME, None, LACKROT, .16); rohr(k, 0x6a4a34, [(0, .27, 0, .106, .094), (0, .36, .004, .116, .1), (0, .45, .004, .124, .1), (0, .475, 0, .112, .084)], 20, 2); pulverhorn(k, LACK); tasche(k, 1); fuesse(k, KREME, 0x6a5a4a); kopf(k, HAUT, None, 'schnurr', haare=False); kegelhut(k, STROH_, .172, .1, LACKROT, T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'buechse', 0x5a3424, GOLD), None, c=T, auf=KREME, schiene=0x6a4a34)
def siedler(k, frau=0):
    """Bauer: Kopftuch mit Knoten, kurze Jacke, Strohsandalen; aufgewertet Händlerin im langen Kimono mit Haarknoten"""
    if frau: kimono(k, 0xe9c9b8, T, None, T, .03); tuch(k, T, lambda u, v: ((u - .5) * .1, .32 - .09 * v, -.115 - .03 * math.sin(v * 3)), 2, 3); stiefelbeine(k, KREME, 0x6a4a34); kopf(k, HAUT, None, None, haare=False); haar(k, 'dutt', HAAR_OST, T)
    else:
        kimono(k, INDIGO, KREME, None, T, .17); riemen(k, 1, T, .03); fuesse(k, 0x8a7a5e, STROH_); kopf(k, HO, None, None, haare=False); haar(k, 'kurz', HAAR_OST)
        with im_kopf(k): reifband(k, T, .104, .0835, .034); rohr(k, T, [(0, .12, .088, .016, .01), (-.03, .145, .095, .008, .006), (-.045, .16, .09, .003, .003)], 6, 1, 't'); rohr(k, T, [(0, .12, .088, .016, .01), (.03, .145, .095, .008, .006), (.045, .16, .09, .003, .003)], 6, 1, 't')
    arme(k, 'haengt', None, None, c=T if frau else INDIGO, auf=KREME, haut=HAUT if frau else HO, schiene=None)
def teppo(k):
    """Teppō-Schütze: Lackhut mit Nackentuch, schwarzer Brustpanzer, lange Lunte, Pulverröhrchen auf dem Riemen, Rückenfahne"""
    kimono(k, T, KREME, None, LED2, .15); rohr(k, LACK, [(0, .27, 0, .105, .093), (0, .34, .003, .112, .098), (0, .43, .006, .128, .106), (0, .475, 0, .112, .084)], 20, 2); [platte(k, LACK, [(-.045, -.045), (.045, -.045), (.04, .04), (-.04, .04)], .012, (math.sin(a) * .122, .225, math.cos(a) * .108), (-.15, a, 0)) for a in (-.5, .5, PI)]; patronengurt(k, 1, LACKROT, 0xe6cf9a); fuesse(k, GRAUB); kopf(k, HO, None, 'schnurr', haare=False); jingasa(k, LACKROT); rueckenfahne(k, T, lambda k: raute(k, .05), .36, .15, .78); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', 0x6a3426, GOLD), None, c=T, auf=KREME, haut=HO, schiene=LACK)
def matagi(k):
    """Matagi-Jäger aus dem Nordwald: Strohmantel, Fellweste, Schneehut, lange Büchse"""
    kimono(k, INDIGO, T, None, LED2, .14); fellweste(k, 0x6a4f3a, zottig=.07); strohmantel(k); fuesse(k, T, 0x8a7a5e); kopf(k, HO, None, 'voll', haare=False); kegelhut(k, STROH_, .15, .15, None, T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail', HOLZ2), None, c=INDIGO, auf=T, haut=HO, schiene=0x6a4f3a)
def horoku(k):
    """Hōroku-Werfer: nackte Schulter, Stirntuch, Tonkugel mit Lunte am Seil"""
    def kugel_(k, H): strang(k, ROPE_, [(H[0], H[1], H[2]), (H[0] + .01, H[1] - .08, H[2] + .03)], .007); kugel(k, 0x6a4434, (H[0] + .012, H[1] - .135, H[2] + .035), (.055, .055, .055), 12); rohr(k, KREME, [(H[0] + .012, H[1] - .15, H[2] + .035, .057, .057), (H[0] + .012, H[1] - .12, H[2] + .035, .057, .057)], 12, 1); flamme(k, (H[0] + .03, H[1] - .09, H[2] + .075), .9)
    nackt(k, HO); wickelrock(k, T, KREME, .15, .135); rohr(k, LACK, [(0, .27, 0, .105, .093), (0, .33, .003, .111, .097), (0, .37, .004, .116, .1)], 20, 1); riemen(k, 1, LACKROT, .03); [kugel(k, 0x6a4434, (s * .11, .24, .08), (.035, .035, .035), 9) for s in (1, -1)]; schulterfell_ = rohr(k, T, [(-.09, .5, -.05, .03, .014), (-.1, .515, .01, .03, .014), (-.07, .45, .095, .028, .012), (-.02, .37, .11, .024, .012)], 8, 2, 't'); fuesse(k, INDIGO); kopf(k, HO, None, 'schnurr', haare=False); dutt(k, T); arme(k, 'wurf', kugel_, None, c=HO, haut=HO, schiene=LACK, w=1.02)
ROPE_ = 0xcdb684
def sprenger(k):
    """Sprengmeister: Lederhaube, feuerfeste Steppjacke, Fass mit Strohseil"""
    steppwams(k, INDIGO, T, .14); schuerze(k, 0x6a4a34, .08, .12, .235, .125); fuesse(k, 0x4a4040); kopf(k, HAUT, None, None, haare=False); kapuze(k, INDIGO, True, 0, 1.05)
    with im_kopf(k): reifband(k, T, .118, .098, .02)
    arme(k, 'fass', None, None, c=INDIGO, auf=T, schiene=LED, hand=LED2); pulverfass(k, c=0x9a6a3c, reif_=ROPE_)
def traeger(k):
    """Fahnenträger: hohe schmale Nobori, Helm mit großem Mond, Kampfmantel in Spielerfarbe"""
    panzer(k, LACK, T, KREME); fuesse(k, LACKROT); umhang(k, T, .36); kopf(k, HO, None, None, haare=False); kabuto(k, LACK, GOLD, 'mond', T); arme(k, 'steht', lambda k, H: banner(k, H, 'nobori', zeichen=lambda k: raute(k, .075, WEISS, .008)), None, c=KREME, auf=T, haut=HO, schiene=LACK, beide=so())
def heiler(k):
    """Arzt: langes weißes Obergewand, graue Hakama, Kinnbart, Knoten, Arzneikasten"""
    kimono(k, WEISS, T, 0x7c8a86, T, .03); heilertasche(k, 0x6a3426); stiefelbeine(k, KREME, STROH_); kopf(k, HO, None, None, haare=False); spitzbart(k, .09, 0xb9b4ac); haar(k, 'dutt', 0xb9b4ac, T); arme(k, 'locker', lambda k, H: heilstab(k, H, art='ast'), korb, c=WEISS, auf=T, haut=HO, schiene=None)
def hatamoto(k):
    """Hatamoto, Leibwache: prächtiger Panzer in Rot und Gold, große Goldhörner, Halbmaske, zwei Schwerter, Büchse"""
    panzer(k, LACKROT, GOLD, T); zweischwerter(k); umhang(k, T, .4); fuesse(k, INDIGO); kopf(k, HO, None, None, haare=False); kabuto(k, LACKROT, GOLD, None, T, True); hoerner(k, GOLD, .9); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', LACK, GOLD), None, c=T, auf=GOLD, haut=HO, schiene=GOLD, w=1.03, beide=so(LACKROT, GOLD))
def shotai(k):
    """Shōtai-Schütze der letzten Jahre: kurze dunkle Jacke, weißes Stirnband, Hakama, Hinterlader, Schwert im Gürtel"""
    uniformrock(k, INDIGO, T, riemen_='kreuz', rc=WEISS, schoesse=False, l=.2, revers=False); schoss(k, 0xa9a294, .03, .15, .28, 7, .08); schaerpe(k, T); scheide(k, .3, LACK, True, .03); stiefelbeine(k, 0xa9a294, 0x3a2f2a); kopf(k, HAUT, None, None, haare=False); haar(k, 'dutt', HAAR_OST, None)
    with im_kopf(k): reifband(k, WEISS, .108, .083, .024); rohr(k, WEISS, [(.02, .115, -.085, .014, .008), (.05, .05, -.12, .014, .006), (.055, -.02, -.125, .01, .005)], 6, 2)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HOLZ), None, c=INDIGO, auf=T, schiene=None)
def samurai(k):
    """Samurai: schwarzer Panzer, hohe Goldhörner, rote Halbmaske, Langschwert und Rückenfahnen"""
    panzer(k, LACK, T, KREME); scheide(k, .32, LACKROT, False, .03); fuesse(k, 0x4a4650); kopf(k, HO, None, 'schnurr', haare=False); kabuto(k, LACK, GOLD, None, T); hoerner(k); rueckenfahne(k, T, lambda k: raute(k, .05), .36, .17, .72); arme(k, 'steht', W(lambda k, H: katana_(k, H, .62, .5)), None, c=T, auf=KREME, haut=HO, schiene=LACK, w=1.03, beide=so())
def kanabo(k):
    """Kanabō-Kämpfer: sehr breit, rot lackierte Platten, Dämonenmaske am Helm, schwere Eisenkeule"""
    panzer(k, LACKROT, LACK, T); guertel(k, GOLD); strang(k, ROPE_, [(math.sin(a) * .135, .3, math.cos(a) * .122) for a in [i / 12 * TAU for i in range(13)]], .016); fuesse(k, LACK, LACKROT); kopf(k, HAUT, None, 'voll', haare=False); kabuto(k, LACK, GOLD, None, LACKROT)
    with im_kopf(k), wichtig(k): [rohr(k, ELFEN, [(s * .05, .16, .08, .018, .018), (s * .095, .2, .085, .014, .014), (s * .1, .265, .07, .003, .003)], 8, 2) for s in (1, -1)]
    arme(k, 'steht', lambda k, H: keule(k, H, .48, 'kanabo', STAHL2, LACK, .5), None, 1.05, c=T, auf=LACK, schiene=LACKROT, dick=1.06, beide=so(LACKROT, LACK))
def ozutsu(k):
    """Ō-zutsu-Schütze: schultert ein Bronzerohr so dick wie ein Oberschenkel"""
    def rohr_(k, H):
        gewehr(k, H, 'buechse', HOLZ2, GOLD)
        with k.at((H[0] + .01, H[1] + .03, H[2]), .02, 1, -.02): rohr(k, M_BRONZE, [(0, 0, -.08, .04, .04), (0, 0, .02, .045, .045), (0, 0, .2, .04, .04), (0, 0, .34, .038, .038), (0, 0, .35, .05, .05), (0, 0, .39, .05, .05), (0, 0, .392, .03, .03)], 14, 1, up=(0, 1, 0)); [rohr(k, GOLD, [(0, 0, z, .048, .048), (0, 0, z + .025, .048, .048)], 14, 1, up=(0, 1, 0)) for z in (.05, .2)]; scheibe(k, 0x1d1815, (0, 0, .392), .03, .003)
    kimono(k, KREME, T, INDIGO, T, .05); do_ruestung(k, LACK, T, M_GOLD); schulterkragen(k, LED3, .15, .43); fuesse(k, INDIGO); kopf(k, HO, None, 'voll', haare=False); dutt(k, T); arme(k, 'gewehr', rohr_, None, 1.03, c=KREME, auf=T, haut=HO, schiene=LACK, dick=1.04)
# ---------- Reiter ----------
def ross(k, c, m, dec=T, saum=GOLD, stirn=False): pferd(k, c, m); decke(k, dec, saum, .19, 0, .1, -.22); brustgurt(k, LACKROT, GOLD, T if dec != T else LACKROT); stirn and rossstirn(k, M_GOLD); sattel(k, LACK)
def yabusame(k, stufe=0):
    """Yabusame-Reiter: breiter Jagdhut, geflecktes Fell über den Beinen, Langbogen; aufgewertet Helm und Panzer"""
    ross(k, 0xa8662f if not stufe else 0x4a3a34, 0x2a1a12 if not stufe else 0x17100e, T, KREME); reitbeine(k, 0xd9a85a if not stufe else INDIGO, LACK)
    with sitz(k):
        kimono(k, KREME if not stufe else T, T if not stufe else KREME, None, LACKROT, .18); koecher(k, n=7); stufe and rueckenfahne(k, T, lambda k: raute(k, .05), h=.4, w=.16, y=.78)
        if stufe: do_ruestung(k, LACK, T, M_GOLD); kopf(k, HO, None, 'schnurr', haare=False); kabuto(k, LACK, GOLD, 'mond', T)
        else: kopf(k, HO, None, None, haare=False); kegelhut(k, 0x6a4430, .165, .09, T, T)
    arme_reiter(k, 'bogen', pfeil, lambda k, H: langbogen(k, H, .44, LACKROT, GOLD), c=T, auf=KREME, haut=HO, schiene=LACK, beide=so() if stufe else None)
def kiba(k):
    """Kiba-Musha: Rappe mit goldener Stirn, roter Panzer, goldene Hörner, lange Lanze, Rückenfahne"""
    ross(k, 0x3f3431, 0x15100f, T, GOLD, True); reitbeine(k, INDIGO, LACK, LACKROT)
    with sitz(k): panzer(k, LACK, T, KREME); kopf(k, HO, None, 'schnurr', haare=False); kabuto(k, LACK, GOLD, 'gabel', T); rueckenfahne(k, T, lambda k: raute(k, .05), .4, .17, .76)
    arme_reiter(k, 'reiter', W(lambda k, H: stange(k, H, 'lang', 1.25, .36, holz=LACKROT, quaste=WEISS)), None, c=KREME, auf=T, haut=HO, schiene=LACK, beide=so())
def spaeher(k):
    """Später: Strohmantel, Lackhut, Muschelhorn"""
    pferd(k, 0xc9a070, 0x5a3a22); decke(k, INDIGO, T, .15); satteltaschen(k, 0x6a4a34, T); sattel(k, LACK); reitbeine(k, INDIGO, KREME)
    with sitz(k): kimono(k, T, KREME, None, LACKROT, .18); strohmantel(k, STROH_, .26); kopf(k, HAUT, None, None, haare=False); jingasa(k, LACK, T, .155)
    arme_reiter(k, 'zuegel', lambda k, H: horn(k, H, 0xf0dcc0, LACKROT, 1.25), None, c=T, auf=KREME, schiene=LACK)
def kibateppo(k):
    """Kiba-Teppō: Fuchs, offener Panzer, Stirntuch, kurze Büchse"""
    ross(k, 0x8f4a28, 0x3a1c10, INDIGO, T); holster(k, LACK); reitbeine(k, KREME, LACK)
    with sitz(k): kimono(k, T, KREME, None, LACKROT, .18); rohr(k, LACK, [(0, .27, 0, .105, .093), (0, .34, .003, .112, .098), (0, .43, .006, .128, .106), (0, .475, 0, .112, .084)], 20, 2); patronengurt(k, 1, LACKROT, 0xe6cf9a); kopf(k, HO, None, 'schnurr', haare=False); jingasa(k, LACK, LACKROT, .158)
    arme_reiter(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner', 0x6a3426, GOLD), None, c=T, auf=KREME, haut=HO, schiene=LACK)
def roter_reiter(k):
    """Roter Lanzenreiter: alles rot lackiert, riesige Goldhörner, rotes Pferdezeug, Kreuzlanze"""
    pferd(k, 0xe3d9cc, 0xb9aea0); decke(k, LACKROT, GOLD, .24, 4, .11, -.24, quasten=T); brustgurt(k, LACKROT, GOLD, T); rossstirn(k, LACKROT); sattel(k, T); reitbeine(k, LACKROT, LACK, GOLD)
    with sitz(k): panzer(k, LACKROT, GOLD, T); umhang(k, T, .3); kopf(k, HO, None, None, haare=False); kabuto(k, LACKROT, GOLD, None, T, True); hoerner(k, GOLD, 1.25)
    arme_reiter(k, 'reiter', W(lambda k, H: stange(k, H, 'partisane', 1.2, .36, holz=LACKROT, quaste=T)), None, c=T, auf=GOLD, haut=HO, schiene=LACKROT, beide=so(LACKROT, GOLD))
FIG = volk((), u_spear_f10=yari, u_spear_f10_1=lambda k: yari(k, 1), u_sword_v10=naginata, u_archer_f10=yumi, u_archer_f10_1=lambda k: yumi(k, 1), u_xbow_f10=ashigaru_gewehr, u_worker_f10=siedler, u_worker_f10_1=lambda k: siedler(k, 1), u_knight_f10=kiba, u_rider_f10=yabusame, u_rider_f10_1=lambda k: yabusame(k, 1), u_scout_f10=spaeher, u_drag_f10=kibateppo, u_cuir_f10=roter_reiter,
    u_musk_v10=teppo, u_skirm_f10=matagi, u_gunner_v10=ashigaru_gewehr, u_gren_v10=horoku, u_keg_f10=sprenger, u_banner_f10=traeger, u_healer_f10=heiler, u_guard_v10=hatamoto, u_rep_f10=shotai, u_f10=samurai, u_sp10a_v10=kanabo, u_sp10b_v10=ozutsu)
FIG = {n: mager(f) for n, f in FIG.items()}
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(10, FIG)
