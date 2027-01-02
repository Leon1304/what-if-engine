# Neuer Bildstil: Truppen der Berber (Volk 43) aus dem Baukasten stilkit.py: gewickelte Turbane mit Gesichtsschleier, Burnusse mit Spitzkapuze, gestreifte Wollmäntel, große Antilopenschilde, Silberschmuck, Webmuster; Reiter ohne Sattel, Reiter mit silberbeschlagener Büchse, weiße Mehari
#   Blender -b --factory-startup --python bannermark/blender/stilf_43.py [-- bild.png fern u_musk_v43 …]      danach: node bannermark/tools/pack.mjs st43 sh43
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilextra_altorient import _f, dicht, festbeine
from stilb_43 import z_raute
from stilf_35 import wichtig_, rossschmuck
from stilkit import *
import stilkit as K
S.GOLD = M_GOLD; IND, LEIN_, SAF, ROT_, SCHW, BR, HO, SAND, SI, WOLLE = 0x3a4a78, 0xf6efe0, 0xe8b244, 0xa8392e, 0x2a1e1a, 0x5a3a28, 0x8a5230, 0xe2bd88, 0xd4dbe4, 0xb98a5e
H1, H2, H3, H4 = HAUT_OLIV, HAUT, HAUT_BRAUN, HAUT_DUNKEL
def tagelmust(k, c=T, band=SI, schl=True, c2=None, hoch=1.):
    """Gewickeltes Langtuch der Wüste: hoher Turban aus schrägen Lagen, Schleier bis unter die Augen, Ende im Nacken, Silberanhänger"""
    c2 = c2 or c
    with im_kopf(k):
        haube(k, c, [(.088, .1), (.09, .15), (.08, .2 * hoch), (.05, .222 * hoch), (0, .228 * hoch)], .05)
        for j, (y, r, an) in enumerate(((.128, .1, .16), (.158, .096, -.2), (.186, .078, .14))): cc = c2 if j == 1 else c; rohr(k, tint(cc, (1, 1.1, .94)[j]), [(math.sin(a) * r, y * (1 if j == 0 else hoch) + math.sin(a + 1.2) * an * .07, math.cos(a) * r * 1.03 - .004, .027, .03) for a in [i / q(12, 7) * TAU for i in range(q(13, 8))]], q(6, 4), 1, mt(cc), up=(0, 1, 0))
        rohr(k, c, [(0, .12, -.07, .07, .035), (0, .02, -.095, .07, .032), (0, -.1, -.11, .06, .02)], q(8, 5), 1, mt(c), (.75, 1.05)); wichtig_(k, lambda: kugel(k, band, (0, .158, .124), (.022, .026, .012), 7, mt(band)))
    if schl:
        with wichtig(k), im_kopf(k): rohr(k, c, [(-.084, .05, .0, .05, .022), (-.062, .035, .066, .052, .024), (0, .03, .096, .055, .026), (.062, .035, .066, .052, .024), (.084, .05, .0, .05, .022)], q(8, 5), 1, mt(c), up=(0, 1, 0)); rohr(k, tint(c, .9) if c != T else T, [(0, .0, .085, .07, .02), (0, -.05, .09, .055, .016), (0, -.09, .085, .02, .008)], q(8, 5), 1, mt(c))
def burnus(k, c=LEIN_, futter=T, auf=True, l=.44):
    """Weiter Mantel mit Kapuze: aufgesetzt oder auf dem Rücken liegend"""
    umhang(k, c, l); schulterkragen(k, c, .158, .4, 0, futter)
    if auf: kapuze(k, c, False, .06)
    else: wichtig_(k, lambda: rohr(k, c, [(0, .5, -.1, .09, .035), (0, .42, -.15, .07, .04), (0, .32, -.17, .02, .02)], q(8, 5), 1, mt(c)))
def streifenmantel(k, c=WOLLE, c2=LEIN_, saum=T, l=.05):
    """Wollener Kapuzenmantel mit senkrechten Streifen"""
    robe(k, c, saum, l, w=.15, guertel_=None); wichtig_(k, lambda: [rohr(k, c2, [(math.sin(a) * .094, .43, math.cos(a) * .088, .008, .004), (math.sin(a) * .118, .3, math.cos(a) * .108, .009, .004), (math.sin(a) * (.158 - l * .1), .1 + l * .6, math.cos(a) * (.14 - l * .1), .011, .004)], 4, 1, mt(c2), up=(math.cos(a), 0, -math.sin(a))) for a in (-1.15, -.55, .55, 1.15)])
def fibeln(k, c=SI):
    """Zwei Silberfibeln mit Kette auf der Brust"""
    wichtig_(k, lambda: ([K.faces(k, [(s * .062 + a * .026, .425 + b * .03, vorn_z(.425) + .016) for a, b in ((0, 1), (1, .3), (0, -1.2), (-1, .3))], [(0, 1, 2, 3)[::-1]], [rgb(c)], mt(c)) for s in (1, -1)], rohr(k, c, [(-.062, .41, .1, .006, .006), (0, .375, .118, .006, .006), (.062, .41, .1, .006, .006)], 5, 1, mt(c))))
def lamt(k, H, g=(.125, .2), reiter=False, c=T):
    """Großer Antilopenschild: helles Leder, Mittelfeld in Spielerfarbe, Raute und Quasten"""
    schild(k, (-.045, H[1] - .02, H[2] + .05) if not reiter else (-.1, H[1] - .02, H[2]), 'oval', g, -.4 if not reiter else -1.05, 0, muster('ring', c, 0xf0dcb8), 0xd9b98a, .03, None, lambda k: dicht(z_raute)(k, .075, LEIN_), LED2)
def adarga(k, H, r=.135, reiter=False, c=T): schild(k, (-.045, H[1], H[2] + .05) if not reiter else (-.1, H[1], H[2]), 'rund', (r, r), -.4 if not reiter else -1.05, 0, muster('ring', c, LEIN_), SI, .035, SI)
def takuba(k, H, L=.44): schwert(k, H, L, 'gerade', SI, SI, LED2, dick=.02)
def dolch(k): wichtig_(k, lambda: (rohr(k, SI, [(.075, .31, .11, .012, .012), (.07, .25, .12, .02, .014), (.085, .2, .118, .012, .01), (.11, .185, .11, .004, .004)], 6, 1, mt(SI)), kugel(k, SI, (.076, .32, .11), (.018, .01, .012), 6, mt(SI))))
# ---------- Fußvolk ----------
def zenata(k, stufe=0):
    """Speerträger der Zenata: kurzer Wollrock, lose Kopfbinde, Lederschild; aufgewertet Burnus, Lederpanzer und Antilopenschild"""
    if stufe: hemdrock(k, LEIN_, T); lederpanzer(k, LED, LED2); schaerpe(k, T); burnus(k, IND, T, False, .36)
    else: hemdrock(k, LEIN_, T); riemen(k, 1, LED2, .036); guertel(k, LED2); fibeln(k)
    sandalen(k, H3, LED3); kopf(k, H3, None, 'voll' if stufe else None, haare=False)
    if stufe: tagelmust(k, LEIN_, SI, False, T)
    else: haar(k, 'locken', SCHW, band=T)
    arme(k, 'steht', lambda k, H: stange(k, H, 'blatt', 1.06, .3, c=STAHL, holz=HO), lambda k, H: adarga(k, H, .145) if not stufe else lamt(k, H), c=H3 if not stufe else LEIN_, auf=None if not stufe else T, haut=H3, schiene=LED if not stufe else SI)
def takubakaempfer(k, stufe=0):
    """Takuba-Kämpfer: langes Indigohemd, Langtuch mit Schleier, gerades Breitschwert; aufgewertet Kettenhemd und weißes Tuch"""
    robe(k, T if not stufe else LEIN_, SI if not stufe else T, .05, w=.148, guertel_=ROT_); stufe and (kettenhemd(k, KETTE, .25, T), schaerpe(k, T)); riemen(k, 1, ROT_, .03); sandalen(k, H4, LED3); kopf(k, H4, None, None, haare=False); tagelmust(k, IND if not stufe else T, SI)
    arme(k, 'steht', lambda k, H: takuba(k, H, .42 if not stufe else .46), lambda k, H: adarga(k, H, .14) if not stufe else lamt(k, H, (.12, .18)), c=T if not stufe else LEIN_, auf=SI if not stufe else T, haut=H4, schiene=SI if stufe else None)
def draa(k, stufe=0):
    """Bogner aus dem Draa: gestreifter Umhang über bloßer Schulter; aufgewertet Burnus mit Kapuze"""
    hemdrock(k, SAND, ROT_); schaerpe(k, T); koecher(k); sandalen(k, H4, LED3); kopf(k, H4, None, None if not stufe else 'voll', haare=False)
    if stufe: streifenmantel(k, IND, SAF, T, .1); guertel(k, LED2); kapuze(k, IND, False, .08)
    else: haar(k, 'kurz', SCHW, band=T); riemen(k, 1, T, .05, o=.02)
    arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .36 if not stufe else .39, HO, SI), c=H4 if not stufe else IND, auf=None if not stufe else SAF, haut=H4, schiene=LED if not stufe else SI)
def lakkat(k):
    """Lakkatschütze: schwere Armbrust, gestreifter Wollmantel, rote Filzkappe mit Turbanband"""
    streifenmantel(k, 0xcfa070, LEIN_, T, .1); guertel(k, LED2); koecher(k); pluderhose(k, IND, LED2, True, .84); kopf(k, H1, None, 'schnurr', haare=False); fes(k, T, LEIN_)
    arme(k, 'armbrust', lambda k, H: armbrust(k, H), None, c=0xcfa070, auf=LEIN_, haut=H1)
def fes(k, c=ROT_, wickel=LEIN_, h=.215):
    with im_kopf(k):
        haube(k, c, [(.088, .11), (.088, .14), (.08, h - .005), (.072, h), (0, h)], .05); wickel is not None and rohr(k, wickel, [(math.sin(a) * .094, .128 + .01 * math.sin(a * 2), math.cos(a) * .096, .022, .024) for a in [i / q(12, 7) * TAU for i in range(q(13, 8))]], q(6, 4), 1, mt(wickel), up=(0, 1, 0)); wichtig_(k, lambda: rohr(k, SCHW, [(0, h, 0, .006, .006), (.05, h + .012, -.03, .006, .006), (.095, h - .03, -.045, .01, .01), (.098, h - .09, -.046, .014, .014)], 5, 1))
def bauer43(k, stufe=0):
    """Dattelbauer mit Strohhut; aufgewertet Weberin mit Silberschmuck und Stirnband"""
    if stufe: robe(k, IND, SAF, .0, w=.15, guertel_=T, mitte=None); schulterkragen(k, LEIN_, .15, .4, 0, T); fibeln(k); perlenkragen(k, (SI, ROT_, SI)); barfuss(k, H1, schuh=LED2); kopf(k, H1, None, None, haare=False); haar(k, 'zopf', SCHW); kopftuch(k, ROT_, SI, .15, T)
    else: streifenmantel(k, 0xd9b98a, 0x8a5a3a, T, .1); guertel(k, T); tasche(k, 1); barfuss(k, H3, schuh=SAF); kopf(k, H3, None, 'voll', haare=False); kegelhut(k, STROH, .18, .11, None, T)
    arme(k, 'haengt', None, None, c=IND if stufe else 0xd9b98a, auf=T, haut=H1 if stufe else H3)
def agzal(k):
    """Agzal-Werfer: kurzer Fellumhang, bemalte Arme, Wurfspeere und kleiner Lederschild"""
    hemdrock(k, ROT_, SAF); fellumhang(k, 0xd9a860, .28, False); riemen(k, -1, LED2, .034); schaerpe(k, T); sandalen(k, H3, T); kopf(k, H3, None, None, haare=False); haar(k, 'lang', SCHW, band=T)
    arme(k, 'steht', lambda k, H: wurfspeere(k, H, 3, .74), lambda k, H: adarga(k, H, .145), c=H3, haut=H3, schiene=SAF)
# ---------- Reiter ----------
def numider(k, stufe=0):
    """Masinissas Reiter: ohne Sattel und Zaum auf kleinem flinkem Pferd, nur ein Halsstrick, Wurfspeere; aufgewertet Löwenfell und Silberreif"""
    pferd(k, 0xb07a48 if not stufe else 0xd9d0c4, 0x2c1c14 if not stufe else 0x5a4a40); wichtig_(k, lambda: strang(k, LED2, [(-.07, .62, .3), (0, .55, .33), (.07, .62, .3)], .012, 5)); reitbeine(k, H4, LED3)
    with sitz(k): hemdrock(k, LEIN_ if not stufe else T, T if not stufe else SI); riemen(k, 1, T, .05, o=.02) if not stufe else fellumhang(k, 0xd9a860, .3); guertel(k, LED2); kopf(k, H4, None, None if not stufe else 'voll', haare=False); haar(k, 'locken', SCHW, band=T if not stufe else SI)
    arme_reiter(k, 'reiter', lambda k, H: wurfspeere(k, H, 3, 1.0 if not stufe else 1.2), lambda k, H: adarga(k, H, .13 if not stufe else .145, True), c=H4, haut=H4, schiene=LED if not stufe else SI)
def lamtuna(k):
    """Lamtuna-Reiter: verschleiert, weißer Mantel über Ketten, Lanze, riesiger Antilopenschild"""
    pferd(k, 0x3a2a22, 0x15100e); schabracke(k, T, SI); brustgurt(k, ROT_, SI, T); rossschmuck(k, LEIN_); reitbeine(k, LEIN_, LED)
    with sitz(k): kettenhemd(k, KETTE, .2, T); schaerpe(k, ROT_); umhang(k, LEIN_, .4); kopf(k, H4, None, None, haare=False); tagelmust(k, T, SI, True, None, 1.08)
    arme_reiter(k, 'reiter', lambda k, H: stange(k, H, 'blatt', 1.4, .36, c=STAHL, holz=HO, quaste=T), lambda k, H: lamt(k, H, (.125, .2), True), c=LEIN_, auf=T, haut=H4, schiene=SI)
def spaeher43(k):
    """Späher: Burnus mit Kapuze auf schnellem Schimmel"""
    pferd(k, 0xe8dccb, 0x9a8a78); decke(k, IND, SAF, .17, 5); satteltaschen(k, LED3, ROT_); reitbeine(k, SAND, LED)
    with sitz(k): hemdrock(k, SAND, T); guertel(k, ROT_); umhang(k, T, .4); kopf(k, H1, None, None, haare=False); kapuze(k, T, True, .08)
    arme_reiter(k, 'zuegel', lambda k, H: horn(k, H, 0xcdb48c, SI, 1.25), None, c=SAND, auf=T, haut=H1)
def schawi(k):
    """Büchsenreiter der Schawi: schwarzer Burnus, hoher Turban, kurze Büchse, rote Reitstiefel"""
    pferd(k, 0x8a5838, 0x241610); decke(k, T, SI, .2, 6); brustgurt(k, LED2, SI); holster(k); reitbeine(k, LEIN_, ROT_)
    with sitz(k): hemdrock(k, LEIN_, T); fellweste(k, T, .29, .008); patronengurt(k, 1, LED); guertel(k, LED2); umhang(k, 0x3a2e2c, .36); kopf(k, H2, None, 'schnurr', haare=False); tagelmust(k, LEIN_, SI, False, None, 1.12)
    arme_reiter(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner', HO, SI), None, c=LEIN_, auf=T, haut=H2)
def almohade(k):
    """Panzerreiter der Almohaden: Schuppenpanzer, Spitzhelm mit Turban und Kettenschutz, gepanzertes Ross, Säbel"""
    pferd(k, 0x9a8a78, 0x4a3e36); panzerdecke(k, STAHL2, T); rossstirn(k, SI); FEIN[0] and rossschmuck(k, T); reitbeine(k, ROT_, LED2)
    with sitz(k): hemdrock(k, LEIN_, SI); schuppen(k, 0xb9c2cf, 0x8c96a6, .27, .5, q(5, 3)); guertel(k, ROT_); riemen(k, 1, T, .04, o=.02);  kopf(k, H3, None, 'voll', haare=False); turban(k, LEIN_, T, None, None, 0xb9c2cf)
    arme_reiter(k, 'reiter', lambda k, H: schwert(k, H, .46, 'saebel', STAHL, SI), lambda k, H: adarga(k, H, .14, True), c=LEIN_, auf=T, haut=H3, hand=STAHL2, schiene=STAHL2, beide=lambda k, s: schulter(k, s, 0xb9c2cf, SI))
def gum(k):
    """Gum-Reiter: lange silberbeschlagene Steinschlossbüchse hoch in der Hand, weißer Burnus, Schimmel mit hohem Sattel"""
    pferd(k, 0xefe6da, 0xb8aa9a); schabracke(k, T, SAF); brustgurt(k, ROT_, SI, SAF); rossschmuck(k, T, SAF); reitbeine(k, LEIN_, ROT_)
    with sitz(k): hemdrock(k, ROT_, SI); patronengurt(k, 1, LED); dolch(k); guertel(k, LED2); umhang(k, LEIN_, .42); kopf(k, H1, None, 'voll', haare=False); tagelmust(k, LEIN_, SI, False, T, 1.1)
    arme_reiter(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail', 0x6a3a22, SI), None, c=LEIN_, auf=T, haut=H1)
def mehari(k):
    """Kamelspeerreiter: weißes Mehari mit Troddeldecke, verschleierter Reiter in Indigo, lange Lanze, Lederschild"""
    kamel(k, 0xf2e6d0, 0xcbb898, T, SAF)
    with reiter(k, KAMEL - .03):
        reitbeine(k, IND, LED3)
        with sitz(k): mantelkleid(k, IND, SI, .1, .146, guertel_=ROT_); riemen(k, 1, ROT_, .03); fibeln(k); kopf(k, H4, None, None, haare=False); tagelmust(k, T, SI, True, None, 1.1)
        arme_reiter(k, 'reiter', lambda k, H: stange(k, H, 'blatt', 1.3, .34, c=STAHL, holz=HO), lambda k, H: lamt(k, H, (.11, .17), True), c=IND, auf=SI, haut=H4, schiene=SI)
# ---------- Schützen und Sonderleute ----------
def mukahla(k):
    """Mukahla-Schütze: lange silberbeschlagene Büchse, weißer Rock, Turban"""
    mantelkleid(k, LEIN_, T, .08, .148, guertel_=ROT_); patronengurt(k, 1, LED); dolch(k); pulverhorn(k); pluderhose(k, T, LED2, True, .86); kopf(k, H1, None, 'voll', haare=False); tagelmust(k, ROT_, SI, False, LEIN_)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail', 0x6a3a22, SI), None, c=LEIN_, auf=T, haut=H1)
def rif(k):
    """Bergschütze aus dem Rif: kurzer brauner Kapuzenmantel mit Wollbommeln, rasierter Kopf mit Zopf"""
    streifenmantel(k, 0x8f6244, SAF, T, .14); wichtig_(k, lambda: [kugel(k, (T, SAF, ROT_)[i % 3], (math.sin(a) * .14, .175, math.cos(a) * .128), .016, 5, mt((T, SAF, ROT_)[i % 3])) for i, a in enumerate([-1.2 + .48 * j for j in range(6)])]); patronengurt(k, 1, LED); guertel(k, LED2); beine(k, H2, LED3); kopf(k, H2, None, None, haare=False); kapuze(k, 0x8f6244, True, .07)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail', HO, SI), None, c=0x8f6244, auf=T, haut=H2)
def naphta43(k):
    """Naphthawerfer von Fès: gelber Lederrock, Mundtuch, bemalter Krug mit Feuer"""
    hemdrock(k, SAF, T); lederpanzer(k, 0xd9973c, LED2, False); schuerze(k, LED, .08, .14, .3, .126); riemen(k, 1, T, .046); guertel(k, LED2); beine(k, LED3, LED2); kopf(k, H3, None, None, haare=False); tagelmust(k, T, SI, True, LEIN_)
    arme(k, 'wurf', lambda k, H: topf(k, H, 0x3a5a9a, LEIN_, .054), None, c=SAF, auf=T, haut=H3, hand=LED)
def midfaa(k):
    """Midfaa-Schütze: Handrohr, kurze Jacke mit Borten, weite Hose, rote Kappe mit Quaste"""
    hemd(k, LEIN_); schoss(k, T, .19, .135); fellweste(k, T, .275, .008); wichtig_(k, lambda: [rohr(k, SAF, [(s * .03, .44, .092, .007, .006), (s * .045, .36, .117, .007, .006), (s * .06, .28, .122, .007, .006)], 5, 1) for s in (1, -1)]); schaerpe(k, ROT_); pulverhorn(k); tasche(k, 1); pluderhose(k, LEIN_, ROT_, True, .98); kopf(k, H2, None, 'schnurr', haare=False); fes(k, ROT_, None, .225)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HO, M_BRONZE, M_BRONZE), None, c=LEIN_, auf=T, haut=H2)
def sprengm(k):
    """Sprengmeister: Wollmantel mit hochgebundenen Ärmeln, Kopftuch"""
    streifenmantel(k, SAND, ROT_, T, .13); schuerze(k, LED, .075, .12, .27, .128); guertel(k, LED2); beine(k, H3, LED2); kopf(k, H3, None, 'voll', haare=False); tagelmust(k, T, SI, False, None, .96)
    arme(k, 'fass', None, None, c=H3, haut=H3, schiene=LED); pulverfass(k, c=0x8a4a34)
def fahne43(k):
    """Bannerträger: weißer Burnus über Kettenhemd, Banner mit Webraute"""
    hemdrock(k, T, SI); FEIN[0] and kettenhemd(k, KETTE, .24, SI); schaerpe(k, ROT_); burnus(k, LEIN_, T, False, .42); pluderhose(k, IND, LED2, True, .84); kopf(k, H1, None, 'voll', haare=False); tagelmust(k, LEIN_, SI, False, T, 1.1)
    arme(k, 'steht', lambda k, H: banner(k, H, 'quer', .44, .44, lambda k: dicht(z_raute)(k, .15, SAF)), None, c=LEIN_, auf=T, haut=H1, schiene=SI)
def heilerin(k):
    """Heilerin: weißes Tuch mit Silberstirnband, Arganöl und Kräuterkorb"""
    robe(k, LEIN_, T, .0, w=.155, guertel_=T, mitte=T); schulterkragen(k, ROT_, .15, .4, 0, SI); fibeln(k); heilertasche(k); barfuss(k, H1, schuh=LED2); kopf(k, H1, None, None, haare=False); haar(k, 'lang', 0x4a2a1c); kopftuch(k, LEIN_, SI, .18, T)
    arme(k, 'locker', lambda k, H: heilstab(k, H, art='licht', holz=HO), korb, c=LEIN_, auf=T, haut=H1, schiene=SI)
def garde43(k):
    """Schwarze Garde von Meknes: roter Kaftan mit weißem Kreuzgurt, hohe weiße Turbanmütze, Bajonett"""
    mantelkleid(k, T, SAF, .06, .15, weste=LEIN_, guertel_=LEIN_); riemen(k, 1, LEIN_, .034); riemen(k, -1, LEIN_, .034); wichtig_(k, lambda: kugel(k, SI, (0, .385, vorn_z(.385) + .03), (.03, .03, .014), 9, mt(SI))); tasche(k, 1); pluderhose(k, LEIN_, SAF, True, .92); kopf(k, H4, None, None, haare=False); fes(k, ROT_, LEIN_, .28)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HO, SI, bajonett=True), None, c=T, auf=SAF, haut=H4, beide=lambda k, s: schulterband(k, s, LEIN_, SAF))
def karawanserei(k):
    """Schütze der Karawanserei: staubgrauer Mantel, Schleiertuch, Patronengurte, Repetierbüchse"""
    feldmantel(k, 0xb39a7c, .06, SI, T, LED2); patronengurt(k, 1); patronengurt(k, -1); schaerpe(k, T); pluderhose(k, IND, LED2, False, .95); kopf(k, H3, None, None, haare=False); tagelmust(k, IND, SI, True, T)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HO), None, c=0xb39a7c, auf=T, haut=H3)
_1 = lambda f: lambda k: f(k, 1)
FIG = volk(reiter=('u_f43', 'u_sp43b_v43'), u_spear_f43=zenata, u_spear_f43_1=_1(zenata), u_sword_f43=takubakaempfer, u_sword_f43_1=_1(takubakaempfer), u_archer_f43=draa, u_archer_f43_1=_1(draa), u_xbow_v43=lakkat, u_f43=mehari, u_worker_f43=bauer43, u_worker_f43_1=_1(bauer43), u_rider_f43=numider, u_rider_f43_1=_1(numider), u_knight_f43=lamtuna, u_scout_f43=spaeher43, u_drag_f43=schawi, u_cuir_v43=almohade, u_sp43a_v43=agzal, u_sp43b_v43=gum, u_musk_v43=mukahla, u_skirm_v43=rif, u_gren_v43=naphta43, u_gunner_f43=midfaa, u_keg_f43=sprengm, u_banner_f43=fahne43, u_healer_f43=heilerin, u_guard_v43=garde43, u_rep_f43=karawanserei)
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(43, FIG)
