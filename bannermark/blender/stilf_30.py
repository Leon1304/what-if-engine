# Neuer Bildstil: Truppen der Spanier (Volk 30) aus dem Baukasten stilkit.py
#   Blender -b --factory-startup --python bannermark/blender/stilf_30.py [-- bild.png fern u_musk_v30 …]      danach: node bannermark/tools/pack.mjs st30 sh30
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
from stilextra_seefahrer import wappenschild_, musketengabel, halskrause, schlitzhose, balkenf, haube_ as haube, reif_, feder_
from stilextra_antike import mager
S.GOLD = M_GOLD; GELB, WEIN, TINTE, KREUZ, LEINEN, KORN = 0xe9b43c, 0x8f2632, 0x2d2a35, 0xc22f26, 0xf4ecd8, 0xc99a5c; BLANK = 0xaab4c2
def burgund(k, r, z=.006, grund=None):
    """Burgunderkreuz mit Aststummeln"""
    with wichtig(k):
        grund is not None and scheibe(k, grund, (0, 0, z - .004), r * 1.25, .006)
        for e in (1, -1): platte(k, KREUZ, [(x * e * r, y * r) for x, y in balkenf((-.95, -.95), (.95, .95), .3)][::e], .008, (0, 0, z + .001 * e)); [platte(k, KREUZ, [(x * e * r, y * r) for x, y in balkenf((a * .45, a * .45), (a * .45 + .3, a * .45 - .28 * a * (1 if a > 0 else -1)), .2)][::e], .008, (0, 0, z + .001 * e)) for a in (1, -1)]
def santiago(k, r, z=.006, c=KREUZ):
    """Rotes Schwertkreuz der Jakobsritter"""
    with wichtig(k): platte(k, c, [(x * r, y * r) for x, y in ((0, -1.3), (.16, -.9), (.16, .2), (.75, .2), (.95, .05), (.95, .55), (.75, .42), (.2, .42), (.34, .85), (0, 1.1), (-.34, .85), (-.2, .42), (-.75, .42), (-.95, .55), (-.95, .05), (-.75, .2), (-.16, .2), (-.16, -.9))], .008, (0, 0, z))
def rodela(k, H, r=.165, c=BLANK, **kw): wappenschild_(k, H, lambda k, r, z: burgund(k, r, z), 'rund', (r, r), c, M_GOLD, **kw)
def adarga(k, H, reiter=True):
    """Herzförmiger Lederschild der Jinetes mit Quasten"""
    p = (-.1, H[1], H[2]) if reiter else (-.045, H[1], H[2] + .05); schild(k, p, 'acht', (.13, .165), -1.05 if reiter else -.4, -.1, T, GELB, .03, None); [kugel(k, KREUZ, (p[0] - .03, p[1] - .06 - .05 * i, p[2] + .03 + .02 * e), (.014, .03, .014), 7) for i, e in ((0, 1), (1, -1))]
def wams(k, c=T, auf=GELB, unten=.17):
    """Spanisches Wams mit Mittelnaht und Schoß"""
    hemd(k, c, 1.05, 1.07); schoss(k, c, .2, .134, .285, 8, .05, auf); [knopf(k, M_GOLD, (0, y, vorn_z(y) + .012), .0075) for y in (.34, .385, .43, .47)]
def pikenier(k, stufe=0):
    """Pikenier des Tercio: lange Pike, Morion; aufgewertet blanker Harnisch mit Beintaschen und Krause"""
    haut = HAUT_OLIV if stufe else HAUT; rumpf(k, WEIN, kragen=None, offen=False, rock=False, guertel=None); wams(k, T, GELB)
    if stufe: kuerass(k, BLANK, GOLD); halskrause(k, LEINEN, .095)
    else: lederpanzer(k, 0x9a6232); guertel(k, LED2)
    schlitzhose(k, WEIN if stufe else T, GELB, LEINEN if stufe else 0x8a3b30); kopf(k, haut, None, 'voll' if stufe else 'schnurr', haare=False); morion(k, BLANK, GOLD if stufe else None, T if stufe else None)
    arme(k, 'steht', lambda k, H: stange(k, H, 'lang', 1.5 if stufe else 1.32, .38, r=.012, band=T), (lambda k, H: None), c=T, auf=GELB, haut=haut, schiene=BLANK if stufe else None, beide=(lambda k, s: schulter(k, s, BLANK, GOLD)) if stufe else None); scheide(k, .3)
def almogavar(k, stufe=0):
    """Almogavar der Pyrenäen: Fell, Netzkappe, Hackmesser und zwei Wurfspeere; aufgewertet Kettenhemd und Wolfsfell"""
    haut = HAUT_BRAUN if not stufe else HAUT2; hemdrock(k, T, LED3)
    if stufe: kettenhemd(k, KETTE, .2, T); fellumhang(k, FELL_GRAU, .3); guertel(k, LED2, M_GOLD)
    else: fellweste(k, FELL_BRAUN); guertel(k, LED2); riemen(k, 1, LED3)
    beine(k, haut, FELL_HELL if not stufe else LED2, LED3); kopf(k, haut, None, 'voll', haare=False); eisenkappe(k) if stufe else haar(k, 'lang', band=T)
    arme(k, 'steht', lambda k, H: schwert(k, H, .36 if stufe else .32, 'hauer', BLANK, GOLD if stufe else None), lambda k, H: wappenschild_(k, H, lambda k, r, z: burgund(k, r, z), 'rund', (.15, .15), muster('ring', T, GELB), LED2) if stufe else wurfspeere(k, H, 2, .62), c=T if stufe else haut, auf=LED if stufe else None, haut=haut, schiene=LED)
def eisenkappe(k): haube(k, [LED2, BLANK, tint(BLANK, 1.1), BLANK], [(.092, .11), (.092, .135), (.075, .18), (.03, .225), (0, .25)], .03, .14); feder_(k, T, .235, .9); reif_(k, LED3, .118, .09, .016)
def granada(k, stufe=0):
    """Bogenschütze aus Granada: Turban, Burnus, Reflexbogen; aufgewertet Schuppen und Goldborte"""
    haut = HAUT_BRAUN if not stufe else HAUT_DUNKEL; robe(k, LEINEN if not stufe else T, GELB, .1, mitte=T if not stufe else LEINEN); stufe and schuppen(k, M_BRONZE, tint(M_BRONZE, 1.2), .3, .5, 4); schaerpe(k, T if not stufe else WEIN); koecher(k); pluderhose(k, LEINEN, 0xa8562c); kopf(k, haut, None, 'voll' if stufe else 'schnurr', haare=False); turban(k, LEINEN, T, GELB if stufe else None, KREUZ if stufe else None, M_BRONZE if stufe else None, LEINEN)
    arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .33, WEIN), c=LEINEN if not stufe else T, auf=T if not stufe else GELB, haut=haut, schiene=LED)
def ballestero(k):
    """Armbrustschütze der Schiffe: Barett, gestepptes Wams, Bolzentasche"""
    steppwams(k, 0xd9c79a, T, .18); schaerpe(k, T, False); riemen(k, 1, LED2); koecher(k, 0, 5); schlitzhose(k, T, GELB, 0x8a3b30); kopf(k, HAUT2, None, None, haare=False); haar(k, 'kurz'); barett(k, KREUZ, GELB); arme(k, 'armbrust', armbrust, None, c=0xd9c79a, auf=T, haut=HAUT2, schiene=LED)
def espingardero(k):
    """Hakenbüchsenschütze: Schlapphut, Wams in Spielerfarbe, Pulverfläschchen am Gurt"""
    rumpf(k, LEINEN, kragen=None, offen=False, rock=False, guertel=None); wams(k); apostel(k); schlitzhose(k, 0x6a4a34, GELB, LEINEN); kopf(k, HAUT, None, 'schnurr', haare=False); haar(k, 'kurz'); schlapphut(k, 0x6a4526, T, GELB); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HOLZ), None, c=T, auf=GELB, schiene=None)
def apostel(k, c=LED2): riemen(k, 1, c, .03, o=.016); [(rohr(k, HOLZ, [(x, y - .034, vorn_z(y) + .03, .011, .011), (x, y + .006, vorn_z(y) + .028, .012, .012)], 7, 1)) for x, y in [(.052 - .1 * i / 4, .44 - .13 * i / 4) for i in range(q(5, 3))]]; pulverhorn(k)
def mosquetero(k):
    """Musketier mit schwerer Muskete auf der Gabel: breiter Hut, Lederkoller, Krause"""
    rumpf(k, T, kragen=None, offen=False, rock=False, guertel=None); wams(k, T, KREUZ); hemd(k, 0xc9a05e, 1.13, 1.14, unten=.27, hals=False); schoss(k, 0xc9a05e, .21, .142, .285, 0, .05, GELB); halskrause(k, LEINEN, .1); apostel(k); schaerpe(k, KREUZ); schlitzhose(k, T, GELB, KREUZ); kopf(k, HAUT_OLIV, None, 'voll', haare=False); haar(k, 'kurz'); schlapphut(k, TINTE, KREUZ, GELB, .172); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ, L=.64), musketengabel, c=T, auf=KREUZ, haut=HAUT_OLIV, schiene=None)
def miquelet(k):
    """Freischütz aus Katalonien: rote Zipfelmütze, kurze Jacke, Pluderhose, Hanfschuhe, zwei Pistolen"""
    rumpf(k, LEINEN, kragen=None, offen=False, rock=False, guertel=None); hemd(k, T, 1.07, 1.08, unten=.32); streifen_rand(k); schaerpe(k, KREUZ); schlitzhose(k, 0x4a5a3a, None, LEINEN, LED3, .9); [rohr(k, HOLZ2, [(s * .05, .27, .115, .012, .012), (s * .075, .34, .12, .011, .013)], 7, 1) for s in (1, -1)]; rolle(k, 0, GELB); kopf(k, HAUT_BRAUN, None, None, haare=False); haar(k, 'lang'); zipfelmuetze(k, KREUZ); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail', HOLZ), None, c=T, auf=GELB, haut=HAUT_BRAUN, schiene=None)
def streifen_rand(k): [knopf(k, M_GOLD, (s * .035, y, vorn_z(y) + .012), .0075) for s in (1, -1) for y in (.35, .4, .45)]
def zipfelmuetze(k, c=KREUZ, rand=None):
    """Barretina: weiche Mütze, Zipfel fällt zur Seite"""
    with im_kopf(k): rohr(k, c, [(0, .1, -.01, .092, .094), (0, .15, -.012, .088, .09), (-.02, .195, -.012, .07, .068), (-.07, .212, -.005, .05, .046), (-.115, .185, .005, .034, .03), (-.128, .135, .01, .018, .016)], 16, 2, mt(c), (.8, 1.12), up=(0, 0, 1))
    haube(k, rand or tint(c, .6), [(.092, .098), (.097, .104), (.097, .122), (.092, .126)], .03, .12)
def granadero(k):
    """Grenadier: hohe Fellmütze mit Stoffzipfel, weiß-blauer Rock, Messingblech mit Kreuz"""
    uniformrock(k, LEINEN, T, riemen_='einzel', rc=LED3, weste=T); tasche(k, 1); stiefelbeine(k, LEINEN, gamasche=TINTE); kopf(k, HAUT, None, 'schnurr', haare=False); fellmuetze(k, 0x3a2a24, MESSING, T, .24); arme(k, 'wurf', granate, None, c=LEINEN, auf=T, schiene=None)
def minador(k):
    """Sprengmeister: Lederschurz, Kopftuch, hochgekrempelte Ärmel"""
    hemdrock(k, LEINEN, T); schuerze(k, 0x9a6232, .085, .13, .235, .122); guertel(k, LED2); riemen(k, -1, T, .036); beine(k, T, LED2, LED3); kopf(k, HAUT_BRAUN, None, 'voll', haare=False); haube(k, KREUZ, [(.094, .105), (.096, .13), (.08, .17), (0, .186)], .04, .14); arme(k, 'fass', None, None, c=LEINEN, auf=LEINEN, haut=HAUT_BRAUN, schiene=LED, hand=LED2); pulverfass(k)
def bauer(k, frau=0):
    """Bauer mit Strohhut und Weste; aufgewertet Bäuerin mit Kopftuch und weitem Rock"""
    if frau: rumpf(k, LEINEN, kragen=None, offen=False, rock=False, guertel=None); hemd(k, T, 1.05, 1.06, unten=.3, hals=False); robe_rock(k, KREUZ, GELB); schuerze(k, LEINEN, .06, .1, .2, .128); schulterkragen(k, GELB, .13, .44); stiefelbeine(k, LEINEN, LED2); kopf(k, HAUT_OLIV, None, None, haare=False); haar(k, 'lang'); haube(k, T, [(.092, .11), (.094, .135), (.08, .17), (0, .187)], .06, .15)
    else: rumpf(k, LEINEN, kragen=None, offen=False, rock=False, guertel=None); hemd(k, T, 1.07, 1.08, unten=.29, hals=False); schaerpe(k, KREUZ); schlitzhose(k, 0x7a5a3a, None, LEINEN, LED3, .85); kopf(k, HAUT2, None, 'schnurr', haare=False); haar(k, 'kurz'); schlapphut(k, 0xd9b45c, T, None, .165)
    h = HAUT_OLIV if frau else HAUT2; arme(k, 'haengt', None, None, c=LEINEN, auf=LEINEN, haut=h, schiene=None)
def robe_rock(k, c, saum): schoss(k, c, .03, .165, .29, 10, .06, saum, breit=.024)
def santiagoritter(k):
    """Ritter von Santiago: Schimmel mit weißer Decke, roter Schwertkreuz-Mantel, Lanze"""
    pferd(k, 0xe4dccd, 0xb9ad9c); decke(k, LEINEN, KREUZ, .26, 0, .12, -.26); brustgurt(k, KREUZ, GOLD); rossstirn(k, BLANK); sattel(k, KREUZ); reitbeine(k, BLANK, tint(BLANK, .7), BLANK)
    for s in (1, -1):
        with k.at((s * .142, .375, -.17), s * PI / 2): santiago(k, .062, .006)
    with sitz(k): kettenhemd(k, KETTE, .2, T); kuerass(k, BLANK, GOLD, False); umhang(k, T, .4); kopf(k, HAUT, None, 'voll', haare=False); eisenkappe_ritter(k)
    arme_reiter(k, 'reiter', lambda k, H: wimpel(k, stange(k, H, 'lang', 1.2, .34) or (H[0], H[1] + .86, H[2] + .09), T, .24, .12), lambda k, H: wappenschild_(k, H, lambda k, r, z: santiago(k, r, z), 'wappen', (.115, .15), LEINEN, KREUZ, True), c=BLANK, auf=BLANK, haut=BLANK, hand=BLANK, schiene=BLANK, beide=lambda k, s: schulter(k, s, BLANK, GOLD))
def eisenkappe_ritter(k):
    """Schaller mit Kamm und Federn"""
    haube(k, [tint(BLANK, .7), BLANK, tint(BLANK, 1.1), BLANK, BLANK], [(.1, .09), (.098, .12), (.09, .155), (.05, .195), (0, .204)], .05, .12); reif_(k, GOLD, .112, .1, .012); feder_(k, T, .2, 1.)
def stradiot(k, stufe=0):
    """Leichter Reiter: Brauner, hoher Filzhut, Säbel; aufgewertet Schimmel, Harnisch, Morion mit Feder"""
    haut = HAUT_BRAUN if not stufe else HAUT_OLIV; pferd(k, 0x8a5230 if not stufe else 0xcfc6b8, 0x2c1a12 if not stufe else 0x8a8078); decke(k, T, GELB, .2, 4 if stufe else 0); brustgurt(k, LED2, M_BRONZE, KREUZ if stufe else None); sattel(k, LED if not stufe else KREUZ); reitbeine(k, KREUZ if not stufe else LEINEN, LED2)
    with sitz(k):
        hemdrock(k, T, GELB); kuerass(k, BLANK, GOLD) if stufe else (steppwams(k, LEINEN, T, .2), schaerpe(k, KREUZ)); kopf(k, haut, None, 'voll' if not stufe else 'schnurr', haare=False)
        morion(k, BLANK, GOLD, T) if stufe else haube(k, [TINTE, TINTE, KREUZ, TINTE], [(.094, .1), (.13, .106), (.098, .118), (.092, .15), (.062, .235), (0, .25)], .02, .12)
    arme_reiter(k, 'reiter', lambda k, H: stange(k, H, 'blatt', 1.0, .3, band=T) if not stufe else stange(k, H, 'partisane', 1.22, .32, band=GELB), lambda k, H: wappenschild_(k, H, lambda k, r, z: burgund(k, r, z), 'wappen', (.11, .145), T, GELB, True), c=LEINEN if not stufe else T, auf=T if not stufe else GELB, haut=haut, schiene=LED if not stufe else BLANK, beide=(lambda k, s: schulter(k, s, BLANK, GOLD)) if stufe else None)
def kurier(k):
    """Kurier des Königs: roter Umhang, schwarzer Hut mit Feder, Horn"""
    pferd(k, 0x3a2c2a, 0x17110f); decke(k, T, GELB, .16); satteltaschen(k, LED3, KREUZ); sattel(k, LED); reitbeine(k, TINTE, LED2)
    with sitz(k): hemdrock(k, T, GELB); umhang(k, KREUZ, .38); halskrause(k, LEINEN, .09); kopf(k, HAUT, None, None, haare=False); haar(k, 'kurz'); hut(k, TINTE, KREUZ, .145, hoch=.09); feder_(k, GELB, .2, .7)
    arme_reiter(k, 'zuegel', lambda k, H: horn(k, H, M_GOLD, s=1.2), None, c=T, auf=GELB, schiene=LED)
def cuera(k):
    """Lederdragoner der Presidios: langer heller Lederrock aus Lagen, Karabiner, Adarga am Sattel"""
    pferd(k, 0xb9783e, 0x4a2c18); decke(k, T, GELB, .2); holster(k); sattel(k, LED); reitbeine(k, 0x9a6232, LED2)
    with k.at((.15, .46, -.13), 1.45): schild(k, (0, 0, 0), 'acht', (.1, .13), 0, 0, T, GELB, .02, None)
    with sitz(k): hemdrock(k, T, KREUZ); steppwams(k, 0xe0c48a, 0xb58a4e, .15); patronengurt(k, 1, LED2); halstuch(k, KREUZ); kopf(k, HAUT_ROTBRAUN, None, 'schnurr', haare=False); haar(k, 'kurz'); schlapphut(k, 0x2d2a28, T, KREUZ)
    arme_reiter(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner'), None, c=T, auf=KREUZ, haut=HAUT_ROTBRAUN, schiene=LED)
def coracero(k):
    """Kürassier: schwarzer Harnisch mit Goldrand, Helm mit Nackenschienen, rote Schärpe"""
    SW = 0x3a3f4a; pferd(k, 0x5a3626, 0x1f1411); decke(k, T, GOLD, .24, 0, .11, -.24); brustgurt(k, TINTE, GOLD); holster(k, KREUZ); sattel(k, KREUZ); reitbeine(k, SW, TINTE, SW)
    with sitz(k): hemdrock(k, T, GOLD); kuerass(k, SW, GOLD); schaerpe(k, KREUZ); halskrause(k, LEINEN, .088); kopf(k, HAUT, None, 'voll', haare=False); zischaegge(k, SW, GOLD, T)
    arme_reiter(k, 'zuegel', lambda k, H: schwert(k, H, .5, 'gerade', BLANK, GOLD, an=.55), None, c=SW, auf=GOLD, schiene=SW, hand=LED2, beide=lambda k, s: schulterband(k, s, SW, GOLD))
def wallone(k):
    """Wallonengardist: Zweispitz, Rock in Spielerfarbe, rote Aufschläge, weiße Borten, hohe Feder"""
    uniformrock(k, T, KREUZ, riemen_='kreuz', rc=LEINEN, weste=LEINEN); stiefelbeine(k, LEINEN, gamasche=LEINEN); tornister(k, 0x6a4526, KREUZ); scheide(k, .24); kopf(k, HAUT, None, None, haare=False); haar(k, 'zopf', LEINEN); zweispitz(k, TINTE, M_GOLD, KREUZ); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=T, auf=KREUZ, schiene=None, beide=lambda k, s: epaulette(k, s))
def cazador(k):
    """Jäger der Spätzeit: graublauer Feldmantel, flache Strohmütze (Ros), Patronengurt, Repetierbüchse"""
    feldmantel(k, 0x8a93a6, .07, M_GOLD, T, LED2); patronengurt(k, 1); patronengurt(k, -1); rolle(k, 0, T); tasche(k); stiefelbeine(k, KREUZ, TINTE); kopf(k, HAUT_OLIV, None, 'schnurr', haare=False); kappi(k, LEINEN, TINTE, .2, T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HOLZ), None, c=0x8a93a6, auf=T, haut=HAUT_OLIV, schiene=None)
def faehnrich(k):
    """Fähnrich des Tercio: wallendes Tuch mit Burgunderkreuz, Barett mit großer Feder, halber Harnisch"""
    rumpf(k, T, kragen=None, offen=False, rock=False, guertel=None); wams(k, T, GELB); kuerass(k, BLANK, GOLD, False); schaerpe(k, KREUZ); halskrause(k, LEINEN, .1); schlitzhose(k, GELB, KREUZ, LEINEN); kopf(k, HAUT_OLIV, None, 'voll', haare=False); barett(k, KREUZ, LEINEN); scheide(k, .32)
    arme(k, 'steht', lambda k, H: banner(k, H, 'gerade', .46, .46, lambda k: burgund(k, .15, .002, LEINEN), c=T), None, c=T, auf=GELB, haut=HAUT_OLIV, schiene=None, beide=lambda k, s: schulter(k, s, BLANK, GOLD))
def moench(k):
    """Mönch mit Kräuterkorb: braune Kutte mit weißem Skapulier, Tonsur"""
    robe(k, 0x7a5234, 0x5a3a24, .0, mitte=LEINEN, guertel_=ROPE_); schulterkragen(k, T, .165, .4, saum=GELB); stiefelbeine(k, 0x7a5234, LED2); heilertasche(k); kopf(k, HAUT, None, 'voll', haare=False); haar(k, 'glatze'); arme(k, 'locker', lambda k, H: heilstab(k, H, art='kreuz'), korb, c=0x7a5234, auf=T, schiene=None)
ROPE_ = 0xe4cf9e
def rodelero(k):
    """Schwert- und Schildmann: blanker Rundschild mit Kreuz, Harnisch, Morion mit hoher Feder, Degen"""
    rumpf(k, T, kragen=None, offen=False, rock=False, guertel=None); wams(k, T, GELB); kuerass(k, BLANK, GOLD); halskrause(k, LEINEN, .09); schlitzhose(k, T, GELB, KREUZ); umhang(k, KREUZ, .3); kopf(k, HAUT2, None, 'voll', haare=False); morion(k, M_GOLD, BLANK, T); arme(k, 'steht', lambda k, H: schwert(k, H, .48, 'degen', BLANK, GOLD), lambda k, H: rodela(k, H, .18), c=T, auf=GELB, haut=HAUT2, schiene=BLANK, beide=lambda k, s: schulterband(k, s, BLANK, GOLD))
def jinete(k):
    """Jinete: leichter Speerwerfer auf kleinem Falben, Herzschild aus Leder, Kapuze und Turban"""
    pferd(k, 0xd3a866, 0x3a2519); decke(k, T, KREUZ, .15, 5); brustgurt(k, KREUZ, M_GOLD, GELB); sattel(k, 0xa8562c); reitbeine(k, LEINEN, 0xa8562c)
    with sitz(k): hemdrock(k, LEINEN, T); hemd(k, KREUZ, 1.07, 1.08, unten=.3); [reif(k, GELB, y, y + .014) for y in (.3, .36)]; umhang(k, T, .3); kopf(k, HAUT_BRAUN, None, 'voll', haare=False); turban(k, LEINEN, KREUZ, None, None, BLANK)
    arme_reiter(k, 'reiter', lambda k, H: [stange(k, (H[0] + (i - 1) * .018, H[1] + .012 * i, H[2] + (i % 2) * .018), 'nadel', .66 - i * .05, .3, band=T if i == 1 else None, lehn=.1 + .04 * i) for i in range(3)], adarga, c=LEINEN, auf=KREUZ, haut=HAUT_BRAUN, schiene=LED)
def arkebusier(k):
    """Tercio-Arkebusier: gelb-rotes Schlitzwams, Morion, Bandelier, Luntenrohr"""
    rumpf(k, GELB, kragen=None, offen=False, rock=False, guertel=None); hemd(k, GELB, 1.05, 1.07); schoss(k, T, .2, .136, .285, 8, .05, KREUZ); [platte(k, KREUZ, [(-.007, -.05), (.007, -.05), (.007, .05), (-.007, .05)], .006, (x, .41, vorn_z(.41) * (1 - abs(x) * 2.2) + .016), (0, x * 5, 0)) for x in (-.06, .06)]; kuerass(k, BLANK, GOLD, False) if 0 else None; halskrause(k, LEINEN, .09); apostel(k, KREUZ); guertel(k, LED2); schlitzhose(k, T, GELB, LEINEN); kopf(k, HAUT, None, 'schnurr', haare=False); morion(k, BLANK, GOLD, KREUZ); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HOLZ2), None, c=T, auf=KREUZ, schiene=None, beide=lambda k, s: kugel(k, GELB, (s * .006, -.01, 0), (.062, .05, .062), 12))
FIG = {n: mager(f) for n, f in volk(u_spear_f30=pikenier, u_spear_f30_1=lambda k: pikenier(k, 1), u_sword_f30=almogavar, u_sword_f30_1=lambda k: almogavar(k, 1), u_archer_f30=granada, u_archer_f30_1=lambda k: granada(k, 1), u_xbow_v30=ballestero, u_gunner_f30=espingardero, u_musk_v30=mosquetero, u_skirm_v30=miquelet, u_gren_v30=granadero, u_keg_f30=minador, u_worker_f30=bauer, u_worker_f30_1=lambda k: bauer(k, 1),
    u_knight_f30=santiagoritter, u_rider_f30=stradiot, u_rider_f30_1=lambda k: stradiot(k, 1), u_scout_f30=kurier, u_drag_f30=cuera, u_cuir_v30=coracero, u_guard_v30=wallone, u_rep_f30=cazador, u_banner_f30=faehnrich, u_healer_f30=moench, u_f30=rodelero, u_sp30a_v30=jinete, u_sp30b_v30=arkebusier).items()}
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 9, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(30, FIG)
