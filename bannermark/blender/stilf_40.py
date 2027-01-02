# Neuer Bildstil: Truppen der Venezianer (Volk 40) aus dem Baukasten stilkit.py
#   Blender -b --factory-startup --python bannermark/blender/stilf_40.py [-- bild.png fern u_musk_v40 …]      danach: node bannermark/tools/pack.mjs st40 sh40
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
from stilextra_seefahrer import teile, kreis, LOEWE, wappenschild_, musketengabel, halskrause, schlitzhose, beinkleid, seemuetze, streifenhemd, feder_, reif_, haube_ as haube
from stilextra_antike import mager
S.GOLD = M_GOLD; WEINR, CREME, TANN, NACHT, ROSE, SAND_ = 0x9a2c36, 0xf6eee0, 0x2e5a4a, 0x26242c, 0xe2a090, 0xd6bf94; BLANK, ZOBEL = 0xa9b4c3, 0x5a3f2c
def loewe(k, r, z=.006, c=M_GOLD):
    """Goldener geflügelter Löwe, schreitend"""
    with wichtig(k):
        from stilextra_seefahrer import dreiecke
        for U, f, h in ((LOEWE, c, .0), ([(-.3, .1), (.16, .16), (-.06, .5), (-.5, .92), (-.34, .5), (-.72, .7), (-.46, .36), (-.78, .36)], 0xf6e2a0, .004)): faces(k, [(x * r, y * r, z + h) for x, y in U], dreiecke(U), [rgb(f)] * len(dreiecke(U)))
def muetze(k, c=WEINR, h=.185, rand=None):
    """Zylindrische Samtmütze der venezianischen Herren"""
    haube(k, [c, c, tint(c, 1.15)], [(.094, .1), (.098, .12), (.101, h - .01), (.085, h + .004), (0, h)], .03, .14); rand is not None and reif_(k, rand, .112, .1, .016)
def barbuta(k, c=BLANK, z=M_GOLD, feder=None):
    """Helm mit T-förmigem Gesichtsschlitz: Wangen bis zum Kinn, Kamm über dem Scheitel"""
    haube(k, [tint(c, .85), c, c, tint(c, 1.1), c], [(.1, .1), (.1, .125), (.088, .165), (.045, .2), (0, .207)], .04, .12)
    with im_kopf(k), wichtig(k):
        for s in (1, -1): rohr(k, c, [(s * .088, .12, .02, .02, .06), (s * .088, .07, .03, .019, .062), (s * .08, .02, .035, .02, .056), (s * .066, -.012, .04, .016, .044)], 9, 2); platte(k, z, [(-.005, -.055), (.005, -.055), (.005, .05), (-.005, .05)], .006, (s * .052, .058, .1), (0, s * .5, 0))
        rohr(k, c, [(0, -.03, -.05, .098, .06), (0, .05, -.05, .096, .065), (0, .12, -.035, .095, .075)], 14, 1); rohr(k, z, [(0, .13, .096, .005, .006), (0, .19, .05, .006, .008), (0, .212, -.01, .006, .009), (0, .17, -.085, .005, .006)], 6, 2)
    feder is not None and feder_(k, feder, .2, .8)
def schaller(k, c=BLANK, feder=None):
    """Glatter Helm mit langem Nackenschirm"""
    haube(k, [tint(c, .8), c, c, tint(c, 1.1), c], [(.104, .102), (.101, .12), (.09, .16), (.045, .195), (0, .2)], .03, .13)
    with im_kopf(k): rohr(k, tint(c, .9), [(0, .115, -.06, .09, .05), (0, .08, -.115, .085, .03), (0, .055, -.165, .03, .012)], 12, 2)
    feder is not None and feder_(k, feder, .195, .8)
def halbmaske(k, c=CREME):
    """Weiße Karnevalsmaske über den Augen"""
    with im_kopf(k), wichtig(k): platte(k, c, [(-.07, -.028), (-.03, -.04), (0, -.02), (.03, -.04), (.07, -.028), (.075, .03), (0, .024), (-.075, .03)], .012, (0, .088, .088), (-.1, 0, 0)); [platte(k, NACHT, [(-.014, -.009), (.014, -.009), (.014, .009), (-.014, .009)], .004, (e * .034, .09, .1), (-.1, 0, 0)) for e in (1, -1)]
def wams(k, c=T, schnur=M_GOLD, l=.19, saum=None, aermel=False):
    """Kurzes, gestepptes Wams mit Goldschnüren"""
    hemd(k, c, 1.05, 1.07); schoss(k, c, l, .132, .285, 9, .05, saum); schnur is not None and [platte(k, schnur, [(-.034, -.005), (.034, -.005), (.034, .005), (-.034, .005)], .005, (0, y, vorn_z(y) + .011)) for y in (.47, .435, .4, .365, .33)]
def halbrock(k, c=T, c2=CREME, l=.18):
    """Zur Hälfte geteilter Waffenrock: links Spielerfarbe, rechts hell"""
    hemd(k, c, 1.08, 1.09); schoss(k, c, l, .138, .285, 8, .05); [platte(k, c2, [(0, -h), (.07, -h), (.066, h), (0, h)], .008, (0, y, zz + .012), (rx, 0, 0), m=mt(c2)) for y, h, zz, rx in ((.41, .085, vorn_z(.41), -.04), (.235, .06, .118, -.18))]
def zimarra(k, c=WEINR, innen=CREME, pelz=ZOBEL, l=.03):
    """Langer offener Amtsmantel mit Pelzkragen"""
    robe(k, c, pelz, l, mitte=innen, guertel_=None); schulterkragen(k, pelz, .145, .42)
def pikenier(k, stufe=0):
    """Pikenier von Terraferma: geteilter Rock und zweifarbige Strumpfhose; aufgewertet Barbuta und Brustplatte"""
    haut = HAUT if not stufe else HAUT_OLIV; rumpf(k, CREME, kragen=None, offen=False, rock=False, guertel=None); halbrock(k); guertel(k, LED2); beinkleid(k, (WEINR, CREME) if not stufe else (CREME, WEINR)); stufe and (kuerass(k, BLANK, M_GOLD, False), kettenkragen(k)); kopf(k, haut, None, None if not stufe else 'voll', haare=False); barbuta(k, BLANK, M_GOLD, T) if stufe else (haar(k, 'lang'), muetze(k, WEINR)); arme(k, 'steht', lambda k, H: stange(k, H, 'glefe' if stufe else 'lang', 1.3 if stufe else 1.24, .36, r=.013, band=T, quaste=WEINR), None, c=CREME if not stufe else T, auf=T if not stufe else CREME, haut=haut, schiene=LED if not stufe else BLANK, beide=(lambda k, s: schulter(k, s, BLANK, M_GOLD)) if stufe else None)
def kettenkragen(k): rohr(k, 0x7d8794, [(0, .44, .0, .13, .11), (0, .48, 0, .11, .096), (0, .515, 0, .088, .08)], 18, 1)
def schiavone(k, stufe=0):
    """Dalmatiner mit Korbschwert: kurze rote Jacke, Fellmütze; aufgewertet Brustplatte und Löwenschild"""
    haut = HAUT2 if not stufe else HAUT_BRAUN; hemdrock(k, CREME, T); hemd(k, T if not stufe else WEINR, 1.08, 1.1, unten=.3, hals=False); schaerpe(k, WEINR if not stufe else T); pluderhose(k, NACHT if not stufe else T, LED2, False, .85); kopf(k, haut, None, 'schnurr' if not stufe else 'voll', haare=False)
    if stufe: kuerass(k, BLANK, M_GOLD, False); schaller(k, BLANK, WEINR)
    else: haar(k, 'lang'); pelzmuetze(k, WEINR, ZOBEL, .18)
    def korb(k, H):
        schwert(k, H, .46, 'breit', BLANK, M_GOLD)
        with wichtig(k), k.at(H): [rohr(k, M_GOLD, [(0, -.045, .03), (e * .04, -.01, .06), (e * .03, .04, .065), (0, .06, .04)] if 0 else [(0, -.045, .03, .005, .005), (e * .045, -.01, .055, .006, .006), (e * .035, .035, .06, .006, .006), (0, .055, .035, .005, .005)], 5, 2) for e in (1, 0, -1)]
    arme(k, 'steht', korb, lambda k, H: wappenschild_(k, H, lambda k, r, z: loewe(k, r, z), 'rund' if not stufe else 'tartsche', (.135, .135) if not stufe else (.13, .17), T, M_GOLD), c=CREME, auf=T, haut=haut, schiene=LED if not stufe else BLANK)
def galeotto(k, stufe=0):
    """Bogner der Galeeren: Ringelhemd, rote Mütze; aufgewertet Schuppenjacke"""
    haut = HAUT_OLIV if not stufe else HAUT; (streifenhemd(k, CREME, T), schoss(k, T, .2, .13, .285, 8, .05, CREME)) if not stufe else (hemdrock(k, T, M_GOLD), schuppen(k, 0xb5844a, 0xcf9f62, .29, .5, 4)); schaerpe(k, WEINR); koecher(k); pluderhose(k, SAND_ if not stufe else WEINR, LED2, False, .8); kopf(k, haut, None, 'voll' if not stufe else 'schnurr', haare=False); seemuetze(k, WEINR, CREME) if not stufe else (haar(k, 'kurz'), schaller(k, BLANK, T)); arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .34, 0x8a4a2c), c=CREME if not stufe else T, auf=T if not stufe else M_GOLD, haut=haut, schiene=LED)
def balestriere(k):
    """Armbruster: Brigantine mit Goldnieten, Schaller, zweifarbige Beine"""
    hemdrock(k, T, CREME); steppwams(k, WEINR, M_GOLD, .26); koecher(k, 0, 5); guertel(k, LED2); beinkleid(k, (CREME, TANN)); kopf(k, HAUT2, None, None, haare=False); schaller(k, BLANK, T); arme(k, 'armbrust', armbrust, None, c=T, auf=CREME, haut=HAUT2, schiene=BLANK)
def schioppettiere(k):
    """Büchsenschütze mit halber Maske und schwarzem Umhang"""
    rumpf(k, CREME, kragen=None, offen=False, rock=False, guertel=None); wams(k, T, M_GOLD, .19, CREME); umhang(k, NACHT, .3); riemen(k, 1, LED2); pulverhorn(k); beinkleid(k, (WEINR, WEINR)); kopf(k, HAUT, None, None, haare=False); halbmaske(k); dreispitz(k, NACHT, M_GOLD, WEINR); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HOLZ), None, c=T, auf=CREME, schiene=None)
def moschettiere(k):
    """Musketier: Lederkoller, breiter Spielerhut mit weißer Feder, Patronengurt, Gabel"""
    rumpf(k, T, kragen=None, offen=False, rock=False, guertel=None); hemd(k, SAND_, 1.07, 1.09, hals=False); schoss(k, SAND_, .15, .14, .285, 7, .04); patronengurt(k, 1, LED2); schaerpe(k, WEINR); halskrause(k, CREME, .09); schlitzhose(k, WEINR, M_GOLD, CREME); kopf(k, HAUT_OLIV, None, 'schnurr', haare=False); haar(k, 'lang'); schlapphut(k, T, M_GOLD, CREME, .165); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ, L=.64), musketengabel, c=T, auf=CREME, haut=HAUT_OLIV, schiene=None)
def cernide(k):
    """Bauernmiliz: Strohhut, offene Weste, Jagdbüchse, Rollendecke"""
    hemdrock(k, CREME, CREME); hemd(k, 0x8a6a42, 1.06, 1.08, unten=.28, hals=False); halstuch(k, T); schaerpe(k, T); riemen(k, -1, LED2); rolle(k, 0, T); beine(k, 0x6e5a40, LED3, LEIN); kopf(k, HAUT_BRAUN, None, 'voll', haare=False); hut(k, 0xe0c27c, T, .165, hoch=.1); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'buechse', HOLZ), None, c=CREME, auf=CREME, haut=HAUT_BRAUN, schiene=None)
def granatiere(k):
    """Werfer aus Murano: Lederschürze, Glasbombe, hohe Mütze mit Löwenblech"""
    rumpf(k, T, kragen=None, offen=False, rock=False, guertel=None); wams(k, T, None, .18, M_GOLD); schuerze(k, LED3, .082, .15, .25, .125); riemen(k, 1, LED2); tasche(k); beinkleid(k, (WEINR, CREME)); kopf(k, HAUT2, None, 'voll', haare=False); haar(k, 'kurz'); haube(k, [WEINR, WEINR], [(.096, .1), (.098, .13), (.075, .2), (.03, .235), (0, .24)], .02, .13)
    with im_kopf(k): platte(k, M_GOLD, [(-.05, -.04), (.05, -.04), (.046, .03), (0, .075), (-.046, .03)], .012, (0, .165, .096), (-.28, 0, 0)); loewe(k, .0001)
    arme(k, 'wurf', topf, None, c=T, auf=CREME, haut=HAUT2, schiene=LED)
def petardier(k):
    """Pulverträger der Galeere: Kopftuch, offenes Hemd, Fass"""
    nackt(k, HAUT_BRAUN); hemd(k, CREME, 1.07, 1.06, unten=.3, hals=False); schaerpe(k, T); pluderhose(k, WEINR, HAUT_BRAUN, False, .9); kopf(k, HAUT_BRAUN, None, None, haare=False); haube(k, CREME, [(.093, .102), (.097, .13), (.08, .17), (0, .187)], .05, .14); arme(k, 'fass', None, None, c=CREME, haut=HAUT_BRAUN, schiene=LED2); pulverfass(k, band=M_GOLD)
def arbeiter(k, frau=0):
    """Gondoliere mit Ringelhemd und Strohhut; aufgewertet Spitzenhändlerin mit Schultertuch und Korb"""
    if frau:
        rumpf(k, CREME, kragen=None, offen=False, rock=False, guertel=None); hemd(k, NACHT, 1.05, 1.06, unten=.3, hals=False); schoss(k, WEINR, .05, .16, .29, 10, .06, CREME, breit=.02); schuerze(k, CREME, .07, .09, .21, .126); schulterkragen(k, T, .15, .44, 6, CREME); stiefelbeine(k, HAUT, LED2); kopf(k, HAUT, None, None, haare=False); haar(k, 'dutt', band=T); arme(k, 'haengt', None, None, c=CREME, auf=CREME, haut=HAUT, schiene=None)
    else:
        streifenhemd(k, CREME, T); schaerpe(k, WEINR); beine(k, NACHT, NACHT, NACHT); halstuch(k, WEINR); kopf(k, HAUT_OLIV, None, 'schnurr', haare=False); hut(k, 0xe8cc88, T, .15, hoch=.09); arme(k, 'haengt', None, None, c=CREME, auf=T, haut=HAUT_OLIV, schiene=None)
def gendarm(k):
    """Gendarm des Condottiere: voller Harnisch, Rossharnisch, hoher Federbusch, gestreifte Lanze"""
    pferd(k, 0xe6e0d6, 0xb8b0a4); decke(k, T, M_GOLD, .3, 6, .12, -.28); brustgurt(k, WEINR, M_GOLD); rossstirn(k, M_GOLD); sattel(k, WEINR); reitbeine(k, BLANK, tint(BLANK, .7), BLANK)
    for s in (1, -1):
        with k.at((s * .145, .37, -.17), s * PI / 2): loewe(k, .09, .006)
    with sitz(k): kettenhemd(k, KETTE, .2, M_GOLD); kuerass(k, BLANK, M_GOLD); kopf(k, HAUT, None, None, haare=False); haube(k, [tint(BLANK, .8), BLANK, BLANK, tint(BLANK, 1.1)], [(.103, .06), (.106, .1), (.1, .15), (.05, .2), (0, .206)], .03, .1); feder_(k, WEINR, .2, 1.2)
    with sitz(k), im_kopf(k), wichtig(k): rohr(k, BLANK, [(0, -.03, .01, .09, .085), (0, .03, .016, .097, .098), (0, .075, .014, .1, .102)], 18, 1); rohr(k, tint(BLANK, .9), [(0, .02, .1, .03, .012), (0, .05, .135, .006, .006)], 8, 1, up=(0, 1, 0)); platte(k, NACHT, [(-.062, -.006), (.062, -.006), (.062, .006), (-.062, .006)], .006, (0, .09, .106)); platte(k, M_GOLD, [(-.066, -.004), (.066, -.004), (.066, .004), (-.066, .004)], .008, (0, .106, .104))
    def lanze(k, H):
        stange(k, H, 'breit', 1.34, .34, r=.015, band=WEINR)
        with k.at(H, 0, 1, .1): [rohr(k, c, [(0, y, 0, .019, .019), (0, y + .09, 0, .018, .018)], 8, 1, mt(c)) for y, c in ((.16, CREME), (.34, CREME), (.52, CREME))]; zweit(k, T)
    arme_reiter(k, 'reiter', lanze, lambda k, H: wappenschild_(k, H, lambda k, r, z: loewe(k, r, z), 'tartsche', (.115, .15), WEINR, M_GOLD, True), c=BLANK, auf=BLANK, haut=BLANK, hand=BLANK, schiene=BLANK, beide=lambda k, s: schulterband(k, s, BLANK, M_GOLD))
def zweit(k, c): [platte(k, c, [(0, 0), (.17, .03), (.1, .06), (.17, .1), (0, .12)], .006, (.012, .62, 0), m=mt(c))]
def croato(k, stufe=0):
    """Kroatischer Reiter: Fellmütze, rotes Halstuch, Pelz um die Schulter; aufgewertet Flügelhelm und Panzer"""
    haut = HAUT2 if not stufe else HAUT; pferd(k, 0x6a4028 if not stufe else 0xc8b49a, 0x241510 if not stufe else 0x7a6a58); decke(k, T, CREME if not stufe else M_GOLD, .18, 5 if not stufe else 0); brustgurt(k, WEINR, M_BRONZE, WEINR); sattel(k, LED); reitbeine(k, NACHT if not stufe else WEINR, LED2)
    with sitz(k): hemdrock(k, WEINR if not stufe else T, M_GOLD); schaerpe(k, T if not stufe else WEINR); (fellumhang(k, ZOBEL, .24, False) if not stufe else kuerass(k, BLANK, M_GOLD)); halstuch(k, CREME if not stufe else WEINR); kopf(k, haut, None, 'schnurr', haare=False); (haar(k, 'lang'), pelzmuetze(k, T, ZOBEL, .2, True)) if not stufe else zischaegge(k, BLANK, M_GOLD, WEINR)
    arme_reiter(k, 'reiter', lambda k, H: stange(k, H, 'blatt' if not stufe else 'fluegel', 1.05 + .14 * stufe, .32, band=T), lambda k, H: wappenschild_(k, H, lambda k, r, z: loewe(k, r, z), 'oval', (.11, .145), T if not stufe else WEINR, M_GOLD, True), c=WEINR if not stufe else T, auf=M_GOLD, haut=haut, schiene=LED if not stufe else BLANK)
def corriere(k):
    """Kurier der Republik: rote Mütze, kurzer Umhang, Posthorn, Satteltaschen"""
    pferd(k, 0xd9b78c, 0xf0e2c4); decke(k, T, M_GOLD, .15); satteltaschen(k, LED3, WEINR); sattel(k, LED); reitbeine(k, CREME, LED2)
    with sitz(k): hemdrock(k, T, CREME); umhang(k, CREME, .26); kopf(k, HAUT_OLIV, None, None, haare=False); haar(k, 'lang'); muetze(k, WEINR, .18, M_GOLD); feder_(k, CREME, .17, .9)
    arme_reiter(k, 'zuegel', lambda k, H: horn(k, H, M_GOLD, M_GOLD, 1.15), None, c=T, auf=CREME, haut=HAUT_OLIV, schiene=LED)
def dragone(k):
    """Dragone: dunkler Mantel, Dreispitz mit Goldborte, Karabiner"""
    pferd(k, 0x8a5230, 0x2a1810); decke(k, T, M_GOLD, .2); holster(k); sattel(k, LED); reitbeine(k, CREME, NACHT)
    with sitz(k): uniformrock(k, WEINR, T, riemen_='einzel', rc=CREME, schoesse=False); kopf(k, HAUT, None, 'schnurr', haare=False); haar(k, 'zopf'); dreispitz(k, NACHT, M_GOLD, T, T)
    arme_reiter(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner'), None, c=WEINR, auf=T, schiene=None)
def corazziere(k):
    """Corazziere: geschwärzter Harnisch mit Goldkanten, Barbuta, gerader Degen"""
    SW = 0x5e6876; pferd(k, 0x3a2a22, 0x15100e); decke(k, T, M_GOLD, .26, 0, .11, -.24); brustgurt(k, WEINR, M_GOLD); rossstirn(k, SW); holster(k, WEINR); sattel(k, WEINR); reitbeine(k, SW, NACHT, SW)
    with sitz(k): hemdrock(k, WEINR, M_GOLD); kuerass(k, SW, M_GOLD); schaerpe(k, T); kopf(k, HAUT_OLIV, None, 'voll', haare=False); barbuta(k, SW, M_GOLD, T)
    with sitz(k), k.at((0, .41, vorn_z(.41) + .024)): loewe(k, .055, .004)
    arme_reiter(k, 'zuegel', lambda k, H: schwert(k, H, .5, 'gerade', BLANK, M_GOLD, an=.55), None, c=WEINR, auf=M_GOLD, haut=HAUT_OLIV, schiene=SW, hand=LED2, beide=lambda k, s: schulterband(k, s, SW, M_GOLD))
def dogengarde(k):
    """Garde des Dogen: lange Samtrobe mit Hermelin, Goldbrustplatte, Büchse mit Bajonett, Hornmütze"""
    robe(k, T, CREME, .07, mitte=WEINR, guertel_=M_GOLD); kuerass(k, M_GOLD, tint(M_GOLD, .8) if isinstance(M_GOLD, tuple) else 0xb5842c, False); schulterkragen(k, CREME, .14, .44); [platte(k, NACHT, [(-.005, -.012), (.005, -.012), (0, .012)], .004, (math.sin(a) * .125, .44, math.cos(a) * .115), (0, a, 0)) for a in (-.9, -.4, .4, .9)]; stiefelbeine(k, WEINR, LED2); kopf(k, HAUT, None, 'voll', haare=False)
    haube(k, [M_GOLD, WEINR, WEINR, WEINR], [(.098, .098), (.1, .122), (.098, .15), (.07, .19), (0, .205)], .0, .14)
    with im_kopf(k): rohr(k, WEINR, [(0, .165, -.03, .062, .05), (0, .215, -.055, .04, .034), (0, .25, -.058, .02, .018), (0, .262, -.05, .004, .004)], 10, 2)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=T, auf=CREME, schiene=None, beide=lambda k, s: kugel(k, T, (s * .006, -.012, 0), (.062, .055, .062), 12, 't'))
def arsenalotto(k):
    """Schiffbauer: Lederschurz, Zimmermannsbleistift und Beil am Gurt, Repetierbüchse"""
    hemdrock(k, CREME, CREME); schuerze(k, LED3, .085, .16, .27, .118); hemd(k, T, 1.07, 1.08, unten=.33, hals=False); guertel(k, LED2); beine(k, 0x5c5348, LED2, LED); kopf(k, HAUT_BRAUN, None, 'voll', haare=False); haar(k, 'kurz'); seemuetze(k, T, M_GOLD); platte(k, BLANK, [(-.04, -.03), (.03, -.03), (.03, .03), (-.05, .04)], .014, (-.14, .24, .02), (0, -1.3, 0)); rohr(k, HOLZ, [(-.14, .1, .02, .01, .01), (-.14, .27, .02, .01, .01)], 6, 1); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HOLZ), None, c=CREME, auf=CREME, haut=HAUT_BRAUN, schiene=LED2)
def bannerherr(k):
    """Bannerherr: roter Amtsmantel, Löwenbanner mit Zungen"""
    zimarra(k, WEINR, T, CREME, .05); stiefelbeine(k, NACHT, LED2); kopf(k, HAUT, None, 'voll', haare=False); muetze(k, T, .19, M_GOLD); arme(k, 'steht', lambda k, H: banner(k, H, 'zungen', .52, .44, lambda k: (scheibe(k, WEINR, (0, 0, .002), .155, .005), loewe(k, .14, .013)), c=T, saum=M_GOLD), None, c=WEINR, auf=CREME, schiene=None)
def pestarzt(k):
    """Pestarzt: schwarzer Mantel, breitkrempiger Hut, lange Schnabelmaske"""
    robe(k, NACHT, None, .02, mitte=T, guertel_=LED2); schulterkragen(k, NACHT, .155, .42, saum=T); stiefelbeine(k, NACHT, LED2); heilertasche(k); kopf(k, HAUT, None, None, haare=False)
    with im_kopf(k), wichtig(k): rohr(k, CREME, [(0, .07, .07, .066, .058), (0, .062, .105, .046, .04), (0, .035, .16, .026, .022), (0, -.005, .215, .009, .008)], 12, 2, up=(0, 1, 0)); [(kugel(k, 0xb86a2c, (e * .036, .095, .1), (.02, .02, .012), 9), kugel(k, NACHT, (e * .036, .095, .11), (.011, .011, .006), 7)) for e in (1, -1)]
    hut(k, NACHT, T, .17, hoch=.08); arme(k, 'locker', lambda k, H: heilstab(k, H, art='schlange'), lambda k, H: topf_(k, H), c=NACHT, auf=T, hand=LED2, schiene=None)
def topf_(k, H): rohr(k, TANN, [(H[0], H[1] - .01, H[2] + .03, .026, .026), (H[0], H[1] + .05, H[2] + .03, .034, .034), (H[0], H[1] + .09, H[2] + .03, .015, .015), (H[0], H[1] + .115, H[2] + .03, .018, .018)], 9, 1)
def pavese(k, p, ry=0, s=1., rx=-.1, g=M_GOLD):
    """Mannshoher Setzschild: Spielerfarbe, heller Mittelgrat, goldener Löwe"""
    with k.at(p, ry, s, rx), wichtig(k):
        n = 6; U = lambda b, t, z0: [(math.sin(a) * b, y, math.cos(a) * .12 + z0) for y in (-t, t) for a in [-.95 + 1.9 * i / n for i in range(n + 1)]]; m = n + 1; V = U(.235, .36, -.05); F = [(i, i + 1, m + i + 1, m + i) for i in range(n)]; faces(k, V, F, [rgb(T)] * n, 't'); faces(k, [(x, y, z - .014) for x, y, z in V], [tuple(reversed(f)) for f in F], [rgb(HOLZ2)] * n); [rohr(k, g, [(x, y, z, .01, .012) for x, y, z in V[j * m:(j + 1) * m]], 5, 1, up=(0, 1, 0)) for j in (0, 1)]; [rohr(k, g, [(*V[i], .01, .012), (*V[m + i], .01, .012)], 5, 1) for i in (0, n)]
        platte(k, CREME, [(-.035, -.35), (.035, -.35), (.035, .35), (-.035, .35)], .012, (0, 0, .074)); scheibe(k, WEINR, (0, .1, .084), .12, .008)
        with k.at((0, .1, .09)): loewe(k, .11, .009, g)
def pavesiere(k, stufe=0):
    """Pavesen-Armbrustschütze: Schild auf dem Rücken; steht er, steht der Schild vor ihm am Boden"""
    hemdrock(k, CREME, WEINR); hemd(k, WEINR, 1.07, 1.08, unten=.24, hals=False); schuppen(k, BLANK, tint(BLANK, 1.15), .32, .5, 3); guertel(k, LED2); beinkleid(k, (CREME, WEINR)); kopf(k, HAUT_OLIV, None, 'voll', haare=False); barbuta(k, BLANK, M_GOLD, T); pavese(k, (0, .37, -.2), PI, .88, 0) if not stufe else None; arme(k, 'armbrust', armbrust, None, c=CREME, auf=WEINR, haut=HAUT_OLIV, schiene=BLANK)
def stradiot(k):
    """Stradiot: hoher Hut, langer Kaftan, leichte Lanze, kleiner geschweifter Schild"""
    pferd(k, 0x4a3a34, 0x1c1412); decke(k, 0xa8742c, T, .16, 7); brustgurt(k, T, M_GOLD, T); sattel(k, WEINR); reitbeine(k, WEINR, 0xb5803c)
    with sitz(k): mantelkleid(k, T, M_GOLD, .14, .15, CREME, WEINR); kopf(k, HAUT_BRAUN, None, 'voll', haare=False); haar(k, 'lang'); haube(k, [NACHT, M_GOLD, NACHT, NACHT, NACHT], [(.14, .1), (.1, .115), (.092, .14), (.078, .26), (.06, .275), (0, .278)], .0, .13); feder_(k, T, .25, .8)
    arme_reiter(k, 'reiter', lambda k, H: stange(k, H, 'nadel', 1.28, .34, r=.011, band=T, quaste=WEINR), lambda k, H: wappenschild_(k, H, lambda k, r, z: loewe(k, r, z), 'acht', (.1, .145), WEINR, M_GOLD, True), c=T, auf=M_GOLD, haut=HAUT_BRAUN, schiene=LED)
def fante(k):
    """Seesoldat: Ringelärmel, roter Kollerrock, kurze Donnerbüchse, Entermesser"""
    streifenhemd(k, CREME, T); hemd(k, WEINR, 1.08, 1.1, unten=.26, hals=False); [platte(k, M_GOLD, [(-.045, -.005), (.045, -.005), (.045, .005), (-.045, .005)], .005, (0, y, vorn_z(y) + .018)) for y in (.45, .41, .37, .33)]; schaerpe(k, T); scheide(k, .3, LED2, krumm=.2); riemen(k, 1, LED2); pluderhose(k, CREME, LED2, False, .85); kopf(k, HAUT2, None, 'schnurr', haare=False); haar(k, 'zopf'); muetze(k, T, .195, CREME); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'donner', HOLZ), None, c=CREME, auf=T, haut=HAUT2, schiene=LED)
def pavese_steht(k):
    """Der am Boden aufgestellte Schild: das Spiel setzt ihn vor den Schützen"""
    pavese(k, (0, .37, 0), 0, 1., -.12, 0xe6b040); rohr(k, HOLZ2, [(0, .5, -.02, .013, .013), (0, .01, -.2, .013, .013)], 6, 1)
FIG = {n: mager(f) for n, f in volk(u_spear_f40=pikenier, u_spear_f40_1=lambda k: pikenier(k, 1), u_sword_f40=schiavone, u_sword_f40_1=lambda k: schiavone(k, 1), u_archer_f40=galeotto, u_archer_f40_1=lambda k: galeotto(k, 1), u_xbow_v40=balestriere, u_gunner_f40=schioppettiere, u_musk_v40=moschettiere, u_skirm_v40=cernide, u_gren_v40=granatiere, u_keg_f40=petardier, u_worker_f40=arbeiter, u_worker_f40_1=lambda k: arbeiter(k, 1),
    u_knight_f40=gendarm, u_rider_f40=croato, u_rider_f40_1=lambda k: croato(k, 1), u_scout_f40=corriere, u_drag_f40=dragone, u_cuir_v40=corazziere, u_guard_v40=dogengarde, u_rep_f40=arsenalotto, u_banner_f40=bannerherr, u_healer_f40=pestarzt, u_f40=pavesiere, u_f40_1=lambda k: pavesiere(k, 1), u_sp40a_v40=stradiot, u_sp40b_v40=fante).items()}; FIG['p_pavese'] = pavese_steht
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 9, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(40, FIG)
