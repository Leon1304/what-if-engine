# Neuer Bildstil: Truppen der Portugiesen (Volk 60) aus dem Baukasten stilkit.py
#   Blender -b --factory-startup --python bannermark/blender/stilf_60.py [-- bild.png fern u_musk_v60 …]      danach: node bannermark/tools/pack.mjs st60 sh60
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
from stilextra_seefahrer import wappenschild_, musketengabel, halskrause, schlitzhose, cabacete, seemuetze, streifenhemd, feder_, reif_, kreis, zwei, haube_ as haube
from stilextra_antike import mager, leute, wagenrad
S.GOLD = M_GOLD; SAMT, WEIN, LEINEN, TINTE, GELB, ROTK = 0x2f6a4c, 0x8c2f3c, 0xf5eedd, 0x2b2e38, 0xe6b544, 0xb5382c; BLANK, KORK = 0xa9b4c3, 0xb0743e
def sphaere(k, r, z=.006, c=M_GOLD, grund=None):
    """Goldene Armillarsphäre"""
    with wichtig(k):
        grund is not None and scheibe(k, grund, (0, 0, z - .005), r * 1.3, .006); n = 12
        for f, d in ((1., .2), (.5, .17)): P = [(math.sin(i / n * TAU), math.cos(i / n * TAU)) for i in range(n)]; faces(k, [(x * r * f, y * r, z + .002) for x, y in P] + [(x * r * (f - d), y * r * (1 - d), z + .002) for x, y in P], [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], [rgb(c)] * n)
        platte(k, c, [(-r, -.5 * r), (-r * .9, -.66 * r), (r, .5 * r), (r * .9, .66 * r)], .005, (0, 0, z + .001)); platte(k, c, [(-r, -.07 * r), (r, -.07 * r), (r, .07 * r), (-r, .07 * r)], .005, (0, 0, z + .001))
def ordenskreuz(k, r, z=.006, c=ROTK, i_=LEINEN):
    """Rotes Kreuz mit weißem Kern und breiten Enden"""
    with wichtig(k): [platte(k, c, [(x * r, y * r) for x, y in ((-.17, -.6), (-.42, -1), (.42, -1), (.17, -.6), (.17, .6), (.42, 1), (-.42, 1), (-.17, .6))], .007, (0, 0, z + .001 * q), (0, 0, q * PI / 2)) for q in (0, 1)]; [platte(k, i_, [(-.07 * r, -.75 * r), (.07 * r, -.75 * r), (.07 * r, .75 * r), (-.07 * r, .75 * r)], .004, (0, 0, z + .007), (0, 0, q * PI / 2)) for q in (0, 1)]
def rundschild(k, H, r=.15, c=T, rand=M_GOLD, **kw): wappenschild_(k, H, lambda k, r, z: sphaere(k, r, z), 'rund', (r, r), c, rand, **kw)
def rock60(k, c=T, c2=GELB, l=.16, schlitz=True):
    """Wams mit breitem Querbesatz auf der Brust und kurzem Schoß"""
    hemd(k, c, 1.05, 1.07); schoss(k, c, l, .138, .285, 8, .05, c2); schlitz and [platte(k, c2, [(-.05 + .006 * i, -.006), (.05 - .006 * i, -.006), (.05 - .006 * i, .006), (-.05 + .006 * i, .006)], .005, (0, y, vorn_z(y) + .012)) for i, y in enumerate((.47, .43, .39, .35))]
def pikenier(k, stufe=0):
    """Pikenier aus dem Alentejo: Schaffellweste, Schlapphut; aufgewertet Cabacete, Harnisch"""
    haut = HAUT_BRAUN if not stufe else HAUT_OLIV
    if stufe: rumpf(k, T, kragen=None, offen=False, rock=False, guertel=None); rock60(k); kuerass(k, BLANK, GOLD, False); schaerpe(k, SAMT); schlitzhose(k, SAMT, GELB, LEINEN)
    else: hemdrock(k, LEINEN, T); fellweste(k, FELL_HELL); schaerpe(k, T); pluderhose(k, 0x6a5238, LED2, False, .85)
    kopf(k, haut, None, 'voll' if not stufe else 'schnurr', haare=False); cabacete(k, BLANK, GOLD, T) if stufe else hut(k, TINTE, T, .15, hoch=.1)
    arme(k, 'steht', lambda k, H: stange(k, H, 'partisane' if stufe else 'widerhaken', 1.36 if stufe else 1.24, .36, r=.013, band=T, quaste=ROTK if stufe else None), None, c=T if stufe else LEINEN, auf=GELB if stufe else T, haut=haut, schiene=BLANK if stufe else LED, beide=(lambda k, s: schulter(k, s, BLANK, GOLD)) if stufe else None)
def espadachim(k, stufe=0):
    """Schwertkämpfer mit kleinem Rundschild: kurzes Cape über der Schulter; aufgewertet Brustplatte und Federbarett"""
    haut = HAUT if not stufe else HAUT2; rumpf(k, T, kragen=None, offen=False, rock=False, guertel=None); rock60(k, T, LEINEN); stufe and kuerass(k, BLANK, GOLD); stufe or guertel(k, LED2, M_GOLD); umhang(k, SAMT if not stufe else WEIN, .24); schlitzhose(k, SAMT if not stufe else T, GELB, LEINEN if not stufe else WEIN); kopf(k, haut, None, 'schnurr' if not stufe else 'voll', haare=False)
    if stufe: barett(k, SAMT, LEINEN)
    else: haar(k, 'lang'); reif_(k, T, .112, .092, .018)
    arme(k, 'steht', lambda k, H: schwert(k, H, .44 + .04 * stufe, 'degen', BLANK, GOLD), lambda k, H: rundschild(k, H, .125 + .02 * stufe), c=T, auf=LEINEN, haut=haut, schiene=LED if not stufe else BLANK)
def besteiro(k, stufe=0):
    """Knappe der Schützen: kurzer Bogen, Gugel; aufgewertet gesteppter Waffenrock mit Sphäre"""
    haut = HAUT if not stufe else HAUT_OLIV
    if stufe: steppwams(k, LEINEN, T, .15); hemd(k, T, 1.09, 1.1, unten=.28); guertel(k, LED2)
    else: hemdrock(k, T, SAMT); guertel(k, LED2)
    if stufe:
        with k.at((0, .4, vorn_z(.4) + .016)): sphaere(k, .05, .004)
    koecher(k); beine(k, SAMT if not stufe else WEIN, LED2, LED3); kopf(k, haut, None, None if not stufe else 'schnurr', haare=False); kapuze(k, SAMT, spitz=.12) if not stufe else (haar(k, 'kurz'), cabacete(k, BLANK, GOLD)); arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .33, KORK), c=T if not stufe else LEINEN, auf=SAMT if not stufe else T, haut=haut, schiene=LED)
def conto(k):
    """Besteiro do Conto: schwere Armbrust, grün-weiß geteilter Rock der Stadt, Cabacete"""
    hemdrock(k, LEINEN, T); hemd(k, T, 1.06, 1.08, unten=.2, hals=False); [reif(k, SAMT, y, y + .02) for y in (.31, .37, .43)]; guertel(k, LED2); koecher(k, 0, 5); schulterkragen(k, SAMT, .135, .42, 7, GELB); beine(k, LEINEN, LED2, LED); kopf(k, HAUT2, None, 'voll', haare=False); cabacete(k, BLANK, GOLD); arme(k, 'armbrust', armbrust, None, c=LEINEN, auf=SAMT, haut=HAUT2, schiene=LED)
def espingardeiro(k):
    """Büchsenschütze: schlanke Lissabonner Luntenbüchse, Barett, Pulverhorn"""
    rumpf(k, T, kragen=None, offen=False, rock=False, guertel=None); rock60(k, T, LEINEN); riemen(k, 1, LED3); pulverhorn(k); tasche(k); schaerpe(k, WEIN, False); schlitzhose(k, WEIN, GELB, LEINEN); kopf(k, HAUT_OLIV, None, 'schnurr', haare=False); haar(k, 'kurz'); barett(k, SAMT, LEINEN); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HOLZ), None, c=T, auf=LEINEN, haut=HAUT_OLIV, schiene=None)
def mosqueteiro(k):
    """Musketier: heller Koller mit kurzem Umhang, hoher Hut mit Spielerband, Muskete auf der Gabel"""
    rumpf(k, LEINEN, kragen=None, offen=False, rock=False, guertel=None); rock60(k, LEINEN, T); riemen(k, 1, LED2); pulverhorn(k); schaerpe(k, T); halskrause(k, LEINEN, .095); umhang(k, T, .3); schlitzhose(k, SAMT, LEINEN, LEINEN); kopf(k, HAUT, None, 'voll', haare=False); haar(k, 'kurz'); hut(k, TINTE, T, .15, hoch=.13); feder_(k, ROTK, .2, .7); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ, L=.64), musketengabel, c=LEINEN, auf=T, schiene=None)
def cacador(k):
    """Caçador: braune Jacke, Tschako mit Kordel, kurze Büchse"""
    uniformrock(k, 0x7d5230, T, M_BRONZE, 'kreuz', TINTE, schoesse=False, weste=None); schoss(k, 0x7d5230, .2, .13, .285, 6, .03); schaerpe(k, T, False); tornister(k, LED2, LEIN); stiefelbeine(k, 0x7d5230, TINTE); kopf(k, HAUT2, None, None, haare=False); haar(k, 'kurz'); tschako(k, TINTE, M_BRONZE, SAMT, T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'buechse', HOLZ), None, c=0x7d5230, auf=T, haut=HAUT2, schiene=None, beide=lambda k, s: kugel(k, T, (s * .006, .022, 0), (.05, .018, .056), 10, 't'))
def granadeiro(k):
    """Werfer mit Feuertopf: Seemannsmütze, Lederschürze, Ringelhemd"""
    streifenhemd(k); schuerze(k, LED3, .08, .14, .24, .122); guertel(k, LED2); riemen(k, -1, LED2); tasche(k, 1); pluderhose(k, WEIN, LED2, False, .85); kopf(k, HAUT_BRAUN, None, 'voll', haare=False); seemuetze(k, ROTK, LEINEN); arme(k, 'wurf', topf, None, c=LEINEN, auf=T, haut=HAUT_BRAUN, schiene=LED)
def minador(k):
    """Pulverträger vom Schiff: nackter Oberkörper, Kopftuch, weite Segeltuchhose"""
    nackt(k, HAUT_DUNKEL); schaerpe(k, T); riemen(k, 1, LED); pluderhose(k, LEINEN, HAUT_DUNKEL, False, .95); kopf(k, HAUT_DUNKEL, None, None, haare=False); haube(k, T, [(.094, .104), (.097, .13), (.08, .17), (0, .188)], .05, .14); arme(k, 'fass', None, None, c=HAUT_DUNKEL, haut=HAUT_DUNKEL, schiene=LED2); pulverfass(k, band=ROTK)
def arbeiter(k, frau=0):
    """Winzer mit Zipfelmütze und Weste; aufgewertet Fischverkäuferin mit Korb auf dem Kopf"""
    if frau:
        rumpf(k, LEINEN, kragen=None, offen=False, rock=False, guertel=None); hemd(k, WEIN, 1.05, 1.06, unten=.3, hals=False); schoss(k, T, .05, .16, .29, 10, .06, GELB, breit=.024); schuerze(k, 0xe9dcc0, .06, .09, .21, .126); schulterkragen(k, GELB, .13, .44, 5, ROTK); stiefelbeine(k, HAUT_OLIV, LED2); kopf(k, HAUT_OLIV, None, None, haare=False); haar(k, 'lang'); haube(k, ROTK, [(.092, .11), (.094, .135), (.08, .17), (0, .187)], .06, .15)
        with im_kopf(k): dreh(k, [0xb98a4e, 0xcfa060, 0xb98a4e, 0x8f6636], [(.07, .18), (.12, .215), (.125, .235), (.105, .235), (0, .215)], 14); [kugel(k, 0xa9bcc8, (x, .24, z), (.02, .018, .05), 6) for x, z in ((-.05, .0), (.0, .03), (.05, -.01))]
    else:
        rumpf(k, LEINEN, kragen=None, offen=False, rock=False, guertel=None); hemd(k, T, 1.07, 1.08, unten=.3, hals=False); schaerpe(k, WEIN); pluderhose(k, 0x4f4438, LED3, False, .8); kopf(k, HAUT, None, 'schnurr', haare=False); haar(k, 'kurz'); haube(k, [ROTK, SAMT], [(.093, .102), (.097, .125), (.092, .15), (.05, .2), (0, .215)], .03, .14)
        with im_kopf(k): rohr(k, SAMT, [(0, .195, -.01, .05, .05), (.05, .215, -.02, .036, .032), (.1, .17, -.02, .024, .022), (.112, .11, -.015, .012, .012)], 10, 2, up=(0, 0, 1)); kugel(k, ROTK, (.112, .1, -.015), (.02, .02, .02), 7)
    arme(k, 'haengt', None, None, c=LEINEN, auf=LEINEN, haut=HAUT_OLIV if frau else HAUT, schiene=None)
def christusritter(k):
    """Ritter vom Christusorden: Apfelschimmel, weißer Mantel mit rotem Ordenskreuz, geschlossener Helm mit Straußenfeder"""
    pferd(k, 0xb7b1a8, 0xe4ded2); decke(k, T, LEINEN, .26, 0, .12, -.26); brustgurt(k, ROTK, GOLD); rossstirn(k, BLANK); sattel(k, WEIN); reitbeine(k, BLANK, tint(BLANK, .7), BLANK)
    for s in (1, -1):
        with k.at((s * .142, .375, -.17), s * PI / 2): scheibe(k, LEINEN, (0, 0, .003), .075, .006); ordenskreuz(k, .06, .008)
    with sitz(k): kettenhemd(k, KETTE, .2, LEINEN); hemd(k, LEINEN, 1.1, 1.12, unten=.24); umhang(k, LEINEN, .4); kopf(k, HAUT_OLIV, None, 'voll', haare=False); haube(k, [tint(BLANK, .7), BLANK, tint(BLANK, 1.1), BLANK], [(.1, .085), (.1, .12), (.088, .16), (.04, .205), (0, .212)], .05, .12); reif_(k, GOLD, .114, .102, .014); feder_(k, T, .2, 1.05)
    with sitz(k), k.at((0, .405, vorn_z(.405) + .02)): ordenskreuz(k, .06, .004)
    arme_reiter(k, 'reiter', lambda k, H: stange(k, H, 'breit', 1.34, .34, r=.014, band=T), lambda k, H: wappenschild_(k, H, lambda k, r, z: ordenskreuz(k, r, z), 'tartsche', (.115, .15), LEINEN, T, True), c=BLANK, auf=BLANK, haut=BLANK, hand=BLANK, schiene=BLANK, beide=lambda k, s: schulterband(k, s, BLANK, GOLD))
def ginete(k, stufe=0):
    """Ginete: Fuchs, kurzer Bügel, Lanze, Halbmondschild; aufgewertet Rappe, Schuppenweste und Cabacete"""
    haut = HAUT_BRAUN if stufe else HAUT; pferd(k, 0xa85a30 if not stufe else 0x3c302e, 0x6a3a22 if not stufe else 0x1a1413); decke(k, T, GELB if not stufe else LEINEN, .18, 5 if not stufe else 0); brustgurt(k, SAMT, M_BRONZE, GELB); sattel(k, 0x8a4a2c); reitbeine(k, LEINEN if not stufe else SAMT, LED2)
    with sitz(k):
        hemdrock(k, T, GELB); (schuppen(k, BLANK, tint(BLANK, 1.15), .29, .5, 4), schulterkragen(k, WEIN, .135, .42, 0, GOLD)) if stufe else (fellweste(k, SAMT, zottig=0), schaerpe(k, GELB)); kopf(k, haut, None, 'schnurr' if not stufe else 'voll', haare=False); cabacete(k, BLANK, GOLD, T) if stufe else (haar(k, 'kurz'), haube(k, [T, T, SAMT, SAMT], [(.095, .1), (.13, .112), (.13, .126), (.1, .145), (0, .17)], .02, .12))
    arme_reiter(k, 'reiter', lambda k, H: stange(k, H, 'blatt' if not stufe else 'fluegel', 1.05 + .12 * stufe, .32, band=T), lambda k, H: schild(k, (-.1, H[1], H[2]), 'mond' if not stufe else 'acht', (.14, .15), -1.05, -.1, T, M_GOLD, .03, None, lambda k: sphaere(k, .065, .026)), c=LEINEN if not stufe else T, auf=T if not stufe else GELB, haut=haut, schiene=LED if not stufe else BLANK)
def almocreve(k):
    """Bote mit breitem Hut, Wetterumhang aus Stroh und Signalhorn"""
    pferd(k, 0xcaa074, 0x6a4426); decke(k, T, SAMT, .15); satteltaschen(k, LED3, LEIN); sattel(k, LED); reitbeine(k, SAMT, LED2)
    with sitz(k): hemdrock(k, T, GELB); umhang(k, 0xcfa95c, .34); schulterkragen(k, 0xdcb868, .15, .4, 8); kopf(k, HAUT, None, None, haare=False); haar(k, 'lang'); schlapphut(k, SAMT, T, LEINEN, .165)
    arme_reiter(k, 'zuegel', lambda k, H: horn(k, H, ELFEN, M_GOLD, 1.2), None, c=T, auf=GELB, schiene=LED)
def dragao(k):
    """Dragão: blanker Raupenhelm mit Schweif, dunkler Rock, Karabiner"""
    pferd(k, 0x7a4a2c, 0x241510); decke(k, T, GOLD, .2); holster(k); sattel(k, LED); reitbeine(k, LEINEN, TINTE)
    with sitz(k): uniformrock(k, T, ROTK, riemen_='einzel', rc=LEINEN, schoesse=False); kopf(k, HAUT2, None, 'schnurr', haare=False); raupenhelm(k, BLANK, GOLD, TINTE, ROTK)
    arme_reiter(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner'), None, c=T, auf=ROTK, haut=HAUT2, schiene=None, beide=lambda k, s: epaulette(k, s, M_GOLD, False))
def couraceiro(k):
    """Couraceiro: blanker Harnisch mit Goldsphäre, geschlossener Helm, grüne Samtdecke"""
    pferd(k, 0x2f2826, 0x14100f); decke(k, SAMT, GOLD, .25, 0, .11, -.24); brustgurt(k, WEIN, GOLD); holster(k, WEIN); sattel(k, WEIN); reitbeine(k, BLANK, TINTE, BLANK)
    with sitz(k): hemdrock(k, T, GOLD); kuerass(k, BLANK, GOLD); schaerpe(k, T); kopf(k, HAUT, None, 'voll', haare=False); zischaegge(k, BLANK, GOLD, LEINEN)
    with sitz(k), k.at((0, .41, vorn_z(.41) + .024)): sphaere(k, .05, .004)
    arme_reiter(k, 'zuegel', lambda k, H: schwert(k, H, .5, 'gerade', BLANK, GOLD, an=.55), None, c=T, auf=GOLD, schiene=BLANK, hand=LED2, beide=lambda k, s: schulterband(k, s, BLANK, GOLD))
def archeiro(k):
    """Archeiro der Königswache: gestreifter Hofrock, Büchse mit Bajonett, flacher Hut mit weißem Federkranz"""
    rumpf(k, LEINEN, kragen=None, offen=False, rock=False, guertel=None); hemd(k, LEINEN, 1.05, 1.07); n = q(13, 8); rohr(k, T, [(0, .15, 0, .142, .122), (0, .22, 0, .128, .11), (0, .29, 0, .112, .095)], 16, 2, 't', fold=lambda t, h: 1 + .05 * math.cos(h * 8)); [platte(k, c, [(-.011, -.085), (.011, -.085), (.011, .085), (-.011, .085)], .006, (x, .4, vorn_z(.4) * (1 - abs(x) * 2.4) + .012), (0, x * 6, 0), m=mt(c)) for x, c in ((-.078, T), (-.042, WEIN), (.042, WEIN), (.078, T), (0, T))]; halskrause(k, LEINEN, .1); riemen(k, 1, M_GOLD, .022); schlitzhose(k, WEIN, LEINEN, LEINEN); kopf(k, HAUT, None, 'schnurr', haare=False); haar(k, 'kurz'); barett(k, TINTE, LEINEN); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=T, auf=LEINEN, schiene=None, beide=lambda k, s: kugel(k, T, (s * .006, -.012, 0), (.064, .055, .062), 12, 't'))
def tejo(k):
    """Schütze vom Tejo: sandfarbene Uniform, Strohhut, Gurt, Repetierbüchse"""
    feldmantel(k, 0xcdbb92, .1, M_BRONZE, T, LED2); patronengurt(k, 1, LED2); rolle(k, 0, SAMT); tasche(k); stiefelbeine(k, 0xb7a47c, LED2, gamasche=LEIN); kopf(k, HAUT_DUNKEL, None, 'voll', haare=False); hut(k, 0xe0c27c, T, .15, hoch=.1); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HOLZ), None, c=0xcdbb92, auf=T, haut=HAUT_DUNKEL, schiene=None)
def faehnrich(k):
    """Fähnrich: Flottenbanner mit goldener Sphäre, Samtbarett, weißer Umhang"""
    rumpf(k, T, kragen=None, offen=False, rock=False, guertel=None); rock60(k, T, GELB); umhang(k, LEINEN, .32); schaerpe(k, WEIN); schlitzhose(k, LEINEN, WEIN, WEIN); kopf(k, HAUT2, None, 'voll', haare=False); haar(k, 'lang'); barett(k, SAMT, ROTK); scheide(k, .3); arme(k, 'steht', lambda k, H: banner(k, H, 'zungen', .5, .44, lambda k: sphaere(k, .13, .004, M_GOLD, LEINEN), c=T, saum=M_GOLD), None, c=T, auf=GELB, haut=HAUT2, schiene=None)
def arzt(k):
    """Schiffsarzt: dunkler Gelehrtenrock, weißer Kragen, Brille, Arzttasche"""
    robe(k, WEIN, GELB, .03, mitte=LEINEN, guertel_=T); schulterkragen(k, T, .15, .42, saum=LEINEN); stiefelbeine(k, TINTE, LED2); heilertasche(k); kopf(k, HAUT, None, 'voll', haare=False); haar(k, 'kurz'); haube(k, TINTE, [(.09, .112), (.094, .13), (.085, .165), (0, .182)], .05, .15)
    with im_kopf(k): [rohr(k, M_GOLD, [(e * .032 + math.sin(a) * .019, .098 + math.cos(a) * .019, .088, .0035, .0035) for a in [i / 8 * TAU for i in range(9)]], 4, 1) for e in (1, -1)]
    arme(k, 'locker', lambda k, H: heilstab(k, H, art='schlange'), lambda k, H: buch(k, H, SAMT, M_GOLD), c=WEIN, auf=LEINEN, schiene=None)
def seesoldat(k):
    """Seesoldat der Armada: Ringelhemd unter der Brustplatte, kurze Büchse, Entermesser, Spielertuch am Kopf"""
    streifenhemd(k, LEINEN, T); kuerass(k, 0x8f9aab, M_BRONZE, False); schaerpe(k, T); scheide(k, .3, LED2, krumm=.2); riemen(k, 1, LED2); pluderhose(k, WEIN, LED2, False, .9); kopf(k, HAUT_OLIV, None, 'voll', haare=False); haube(k, T, [(.093, .102), (.097, .13), (.08, .17), (0, .187)], .05, .14)
    with im_kopf(k): [rohr(k, T, [(0, .11, -.09, .02, .016), (e * .03, .05, -.13, .026, .01), (e * .045, -.01, -.14, .006, .004)], 7, 1, 't') for e in (1, -1)]; kugel(k, M_GOLD, (.084, .062, .012), (.012, .014, .007), 7)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'donner', HOLZ), None, c=LEINEN, auf=T, haut=HAUT_OLIV, schiene=LED)
def karte(k, H):
    """Seekarte mit Windrose und Küste"""
    with k.at((H[0] - .03, H[1] + .01, H[2] + .055), -.3, 1, -.35): platte(k, 0xf3e2b4, [(-.15, -.12), (.15, -.12), (.15, .12), (-.15, .12)], .008); [rohr(k, 0xdcc48c, [(e * .15, -.14, 0, .017, .017), (e * .15, .14, 0, .017, .017)], 8, 1) for e in (1, -1)]; platte(k, 0x7fa27c, [(-.14, -.11), (-.06, -.11), (-.03, -.03), (-.07, .04), (-.05, .11), (-.14, .11)], .006, (0, 0, .004)); [platte(k, ROTK if i % 2 else T, [(-.011, 0), (.011, 0), (0, .055)], .006, (.06, .02, .007), (0, 0, i * PI / 2), m='v' if i % 2 else 't') for i in range(4)]
def zirkel(k, H):
    """Großer Messingzirkel mit Stahlspitzen, wie ein Dolch geführt"""
    with k.at(H, 0, 1, .55): kugel(k, M_GOLD, (0, .03, 0), (.026, .026, .026), 9); [(rohr(k, M_GOLD, [(0, .03, 0, .012, .012), (e * .05, .2, 0, .011, .011)], 7, 1), rohr(k, BLANK, [(e * .05, .2, 0, .01, .01), (e * .08, .36, 0, .002, .002)], 6, 1)) for e in (1, -1)]; rohr(k, M_GOLD, [(-.04, .165, 0, .005, .005), (0, .19, 0, .006, .006), (.04, .165, 0, .005, .005)], 6, 1)
def kartograf(k):
    """Kartograf: langer Mantel, Samtbarett, Karte in der Hand, Kartenrollen und Fernrohr auf dem Rücken"""
    mantelkleid(k, T, M_GOLD, .05, .15, LEINEN, WEIN); schulterkragen(k, SAMT, .14, .42, saum=M_GOLD); stiefelbeine(k, TINTE, LED2); rohr(k, LED2, [(-.04, .2, -.15, .055, .05), (-.04, .36, -.155, .06, .055)], 12, 1); [rohr(k, c, [(x, .3, -.155, .018, .018), (x * 1.5 - .02, .58 + d, -.16, .018, .018)], 8, 1) for x, d, c in ((-.07, 0, 0xf3e2b4), (-.03, .05, LEINEN), (-.005, -.03, 0xe0c68c))]; rohr(k, M_GOLD, [(.07, .28, -.14, .022, .022), (.1, .48, -.15, .018, .018), (.11, .56, -.15, .022, .022)], 9, 1); kopf(k, HAUT, None, 'voll', haare=False); haar(k, 'lang'); barett(k, WEIN, LEINEN); arme(k, 'steht', zirkel, karte, c=T, auf=M_GOLD, schiene=None)
def orgel(k):
    """Orgelgeschütz: zehn Bronzerohre auf Räderlafette, Schutzblende in Spielerfarbe, dahinter der Schütze mit Lunte"""
    hz, hz2 = 0x7a4a2a, 0x94602f; fein = FEIN[0] if 'FEIN' in globals() else S.FEIN[0]
    for s in (1, -1): k.beam(hz, (s * .24, .34, .3), (s * .19, .13, -.62), .065, .085, 0); k.beam(hz2, (s * .19, .17, -.55), (s * .2, .0, -.68), .05, .05, 0)
    k.beam(hz2, (-.25, .28, .22), (.25, .28, .22), .06, .07, 0); k.beam(hz2, (-.21, .2, -.45), (.21, .2, -.45), .06, .06, 0); rohr(k, EISEN, [(-.5, .27, .1, .024, .024), (.5, .27, .1, .024, .024)], 8, 1, up=(0, 1, 0)); k.box(hz, (0, .34, .06), (.92, .055, .5), b=0); k.box(T, (0, .36, -.18), (.93, .15, .07), b=0, m='t'); [k.box(M_GOLD, (0, .385, z), (.95, .14, .035), b=0) for z in (.1, .3)]
    with k.at((0, .375, .33)): platte(k, T, [(-.46, -.12), (.46, -.12), (.46, .02), (-.46, .02)], .02, (0, -.02, 0), m='t'); [sphaere_(k, x) for x in (-.3, 0, .3)]
    for i in range(10):
        x = -.405 + i * .09; c = tint(M_BRONZE, 1.1 if i % 2 else .95); P = [(x, .465, -.13, .036, .036), (x, .475, -.03, .032, .032), (x, .54, .6, .025, .025), (x, .543, .63, .033, .033), (x, .55, .7, .033, .033)]; rohr(k, M_BRONZE, P if fein else P[::2], 8 if fein else 6, 1, up=(0, 1, 0)); rohr(k, 0x1b1512, [(x, .5505, .702, .02, .02), (x, .551, .705, .001, .001)], 6, 1, up=(0, 1, 0))
    for i, s in enumerate((1, -1)): wagenrad(k, i, (s * .52, .27, .1), .27, 8, 0x9a3a2c, EISEN, .05, M_GOLD)
    def schuetze(k): streifenhemd(k, LEINEN, T); schaerpe(k, WEIN); pluder_fest(k); kopf(k, HAUT_DUNKEL, None, 'schnurr', haare=False); seemuetze(k, ROTK, LEINEN)
    leute(k, (0, .22 * .95, -.66), 0, schuetze, 'steht', lambda k, H: (rohr(k, HOLZ, [(H[0], H[1] - .1, H[2], .01, .01), (H[0], H[1] + .26, H[2] + .1, .009, .009)], 6, 1), flamme(k, (H[0], H[1] + .26, H[2] + .1), .8)), None, s=.95, c=LEINEN, auf=T, haut=HAUT_DUNKEL, schiene=None)
def sphaere_(k, x):
    with k.at((x, -.07, .012)): sphaere(k, .04, .004)
def pluder_fest(k):
    """Beine ohne bewegliche Teile"""
    for s in (1, -1): rohr(k, WEIN, [(s * .05, .27, 0, .05, .055), (s * .06, .17, .005, .062, .066), (s * .058, .09, 0, .04, .044)], 11, 1); rohr(k, LED2, [(s * .058, .1, 0, .036, .04), (s * .058, .03, 0, .036, .042)], 9, 1); rohr(k, LED2, [(s * .058, .025, -.045, .028, .022), (s * .06, .025, .03, .036, .028), (s * .062, .018, .095, .018, .014)], 9, 1, up=(0, 1, 0))
FIG = {n: mager(f) for n, f in volk(u_spear_f60=pikenier, u_spear_f60_1=lambda k: pikenier(k, 1), u_sword_f60=espadachim, u_sword_f60_1=lambda k: espadachim(k, 1), u_archer_f60=besteiro, u_archer_f60_1=lambda k: besteiro(k, 1), u_xbow_v60=conto, u_gunner_f60=espingardeiro, u_musk_v60=mosqueteiro, u_skirm_v60=cacador, u_gren_v60=granadeiro, u_keg_f60=minador, u_worker_f60=arbeiter, u_worker_f60_1=lambda k: arbeiter(k, 1),
    u_knight_f60=christusritter, u_rider_f60=ginete, u_rider_f60_1=lambda k: ginete(k, 1), u_scout_f60=almocreve, u_drag_f60=dragao, u_cuir_v60=couraceiro, u_guard_v60=archeiro, u_rep_f60=tejo, u_banner_f60=faehnrich, u_healer_f60=arzt, u_f60=seesoldat, u_sp60a_v60=kartograf, u_sp60b_v60=orgel).items()}
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 9, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(60, FIG)
