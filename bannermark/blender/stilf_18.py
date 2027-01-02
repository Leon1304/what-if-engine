# Neuer Bildstil: Truppen der Ägypter (Volk 18) aus dem Baukasten stilkit.py
#   Blender -b --factory-startup --python bannermark/blender/stilf_18.py [-- bild.png fern u_musk_v18 …]      danach: node bannermark/tools/pack.mjs st18 sh18
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilextra_altorient import z_lotos, z_sonne, wagenrad, gespann, leute, festbeine, dicht, _f
from stilkit import *
import stilkit as K
S.GOLD = M_GOLD; TUERKIS, LINNEN, HOLZA, DUNKELB = 0x3aa18c, 0xf6eedb, 0xa8703c, 0x2a3a5c
K.FORMEN['kuppe'] = [(-1, -1), (1, -1), (1, .45), (.82, .78), (.45, .97), (0, 1.04), (-.45, .97), (-.82, .78), (-1, .45)][::-1]      # ägyptischer Schild: unten gerade, oben rund
def kuppe(k, H, g=(.135, .2), fell=0xe9dcc4, flecken=0x7a4a2c, rand=T, reiter=False, zeichen=None):
    """Rinderhautschild mit runder Oberkante, Rand in Spielerfarbe und Bronzescheibe"""
    p = (-.1, H[1], H[2]) if reiter else (-.05, H[1] + .01, H[2] + .05); fleck = lambda k, *L: [_f(k, [(g[0] * (x + r * math.sin(a) * (1 + .18 * math.sin(a * 3 + x * 9))), g[1] * (y + r * .72 * math.cos(a) * (1 + .15 * math.cos(a * 2 + y * 7)))) for a in [i / q(10, 6) * TAU for i in range(q(10, 6))]], flecken, .0) for x, y, r in L]
    schild(k, p, 'kuppe', g, -1.05 if reiter else -.35, 0, fell, rand, .012, None, zeichen or (lambda k: (fleck(k, (-.5, .42, .36), (.55, -.5, .36), (.5, .55, .26), (-.55, -.62, .24)), dreh(k, M_BRONZE, [(.05, 0), (.045, .012), (0, .02)], 14, r=(PI / 2, 0, 0)), dreh(k, T, [(.022, .016), (0, .026)], 10, 't', r=(PI / 2, 0, 0)))), rb=.018)
def tschild(k, H, z=z_lotos, r=.155, reiter=False, c=T, rand=M_GOLD):
    p = (-.1, H[1], H[2]) if reiter else (-.045, H[1], H[2] + .05); schild(k, p, 'rund', (r, r), -1.05 if reiter else -.4, -.05, c, rand, .035, None, lambda k: dicht(z, .03)(k, r * .68, M_GOLD))
def oberkoerper(k, haut, rock=LINNEN, saum=T, kragen=True, l=.1): nackt(k, haut); wickelrock(k, rock, saum, l, .13); guertel(k, T if rock != T else M_GOLD); kragen and perlenkragen(k, (T, LINNEN, TUERKIS, M_GOLD)); platte(k, T if rock != T else LINNEN, [(-.03, -.15), (.03, -.15), (.024, .01), (-.024, .01)], .012, (0, .262, .128), (-.1, 0, 0), m=mt(T if rock != T else LINNEN))      # Schurz mit Mittelstück
def streifentuch(k, c=T, c2=LINNEN, gold=True):
    pharaonentuch(k, c, c2, gold)
def blaukrone(k):
    """Blaue Kriegskrone des Königs (Chepresch), hier in Spielerfarbe mit Goldpunkten"""
    with im_kopf(k): haube(k, T, [(.083, .098), (.09, .104), (.094, .15), (.104, .2), (.096, .245), (.06, .262), (0, .262)], .045); reifband(k, M_GOLD, .104, .091, .016); [kugel(k, M_GOLD, (math.sin(a) * .1, .15 + .045 * j, math.cos(a) * .1 * (1 if abs(a) < 1.6 else .95)), .0075, 5) for j in (0, 1) for a in (-.9 + .3 * j, -.35, .35, .9 - .3 * j)]; strang(k, M_GOLD, [(0, .115, .094), (0, .15, .112), (0, .165, .1)], .008, 5)
def hoernerhelm(k, c=M_BRONZE):
    """Helm der Schardana: Halbkugel, zwei Hörner, Kugel auf der Spitze"""
    with im_kopf(k): haube(k, c, [(.084, .096), (.092, .1), (.091, .112), (.08, .15), (.05, .182), (.016, .197), (0, .2)], .045); reifband(k, T, .1, .0925, .018); rohr(k, c, [(0, .19, 0, .007, .007), (0, .225, 0, .007, .007)], 6, 1); kugel(k, M_GOLD, (0, .235, 0), .02, 10); [rohr(k, ELFEN, [(s * .05, .165, .01, .017, .017), (s * .095, .19, .012, .016, .016), (s * .125, .235, .015, .012, .012), (s * .118, .285, .018, .003, .003)], 8, 2) for s in (1, -1)]
def sichelschwert(k, H, L=.4, c=M_BRONZE):
    """Chepesch: gerader Schaft, dann die Sichel nach vorn gewölbt"""
    with k.at(H, 0, 1, .62):
        griff(k, LED2, M_GOLD, .05)
        with fern_fest(k): rohr(k, c, [(0, .04, 0, .013, .016), (0, L * .42, 0, .011, .014)], 7, 1)
        with k.at((0, 0, 0), -PI / 2): platte(k, c, [(x * L, y * L) for x, y in ((-.03, .36), (.03, .36), (.09, .46), (.24, .58), (.32, .74), (.28, .92), (.16, 1.04), (.05, 1.08), (.03, 1.02), (.12, .94), (.17, .82), (.16, .68), (.08, .56), (-.03, .46))], .02, wolb=.003, c2=tint(c, 1.5))
def schurzbeine(k, haut, reif=M_GOLD): sandalen(k, haut, None) if reif is None else barfuss(k, haut, reif=reif)
# ---------- Fußvolk ----------
def speer_(k, stufe=0):
    """Speerträger des Nils: bloße Brust, Leinenschurz, großer Fellschild; aufgewertet mit Schuppenhemd und Goldtuch"""
    haut = HAUT_BRAUN if not stufe else HAUT_ROTBRAUN
    if stufe: hemdrock(k, LINNEN, T); schuppen(k, M_BRONZE, tint(M_BRONZE, .75)); wickelrock(k, LINNEN, T, .1, .132); guertel(k, T); perlenkragen(k, (T, LINNEN, TUERKIS, M_GOLD))
    else: oberkoerper(k, haut)
    sandalen(k, haut, M_BRONZE) if stufe else barfuss(k, haut, reif=M_KUPFER); kopf(k, haut, None, None, haare=False); streifentuch(k, T, M_GOLD if stufe else LINNEN, bool(stufe))
    arme(k, 'steht', lambda k, H: stange(k, H, 'lang' if stufe else 'blatt', 1.0, .3, c=M_BRONZE, holz=HOLZA), lambda k, H: kuppe(k, H, (.14, .215) if stufe else (.13, .195), rand=M_GOLD if stufe else T), c=haut, haut=haut, schiene=M_GOLD if stufe else LED3)
def chepesch(k, stufe=0):
    """Chepesch-Kämpfer: Sichelschwert, kurzgeschorenes Haar mit Band; aufgewertet Lederkreuz, Goldkragen, Königstuch"""
    haut = HAUT_OLIV if not stufe else HAUT_BRAUN; oberkoerper(k, haut, T, M_GOLD, True)
    if stufe: hemd(k, LINNEN, 1.04, 1.06, unten=.27); schuppen(k, M_KUPFER, M_BRONZE, .3, .47, 4); perlenkragen(k, (M_GOLD, T, M_GOLD, TUERKIS))
    else: riemen(k, 1, LED2, .034); riemen(k, -1, LED2, .034)
    sandalen(k, haut, None if not stufe else M_GOLD); kopf(k, haut, None, None, haare=False)
    if stufe: streifentuch(k, T, M_GOLD)
    else: haar(k, 'kurz', 0x241a17, band=T)
    arme(k, 'steht', lambda k, H: sichelschwert(k, H, .46 if stufe else .42), lambda k, H: kuppe(k, H, (.115, .165), 0xd9b48c if not stufe else 0xf0e4cc, 0x5a3422, M_GOLD if stufe else T), c=haut, haut=haut, schiene=M_GOLD if stufe else LED2)
def nubierbogen(k, stufe=0):
    """Nubischer Bogenschütze: dunkle Haut, krauses Haar mit Feder, Fellrock; aufgewertet Perlen und Leopardenfell"""
    nackt(k, HAUT_TIEF if not stufe else HAUT_DUNKEL); wickelrock(k, 0xb3472f if not stufe else T, M_GOLD if stufe else T, .13, .128); guertel(k, T if not stufe else M_GOLD); haut = HAUT_TIEF if not stufe else HAUT_DUNKEL; riemen(k, 1, T if not stufe else LED2, .038); koecher(k); barfuss(k, haut, reif=M_GOLD if stufe else ELFEN); stufe and (fellumhang(k, 0xd9a24a, .24, False), perlenkragen(k, (T, ELFEN, M_GOLD)))
    kopf(k, haut, None, None, haare=False); haar(k, 'kraus', 0x241a17, band=T); federn(k, [(LINNEN, .03, .17, -.02, .13)] + ([(T, -.03, .17, -.02, .12)] if stufe else []))
    arme(k, 'bogen', pfeil, lambda k, H: bogen(k, H, .4 if stufe else .37), c=haut, haut=haut, schiene=ELFEN if not stufe else M_GOLD)
def medjai(k):
    """Medjai-Bogner der Wüstenpolizei: Kopftuch, Lederharnisch, Doppelbogen"""
    nackt(k, HAUT_DUNKEL); wickelrock(k, LINNEN, T, .12, .13); lederpanzer(k, 0x9a5a34); guertel(k, T); schulterkragen(k, T, .15, .42, 0, M_GOLD); koecher(k); sandalen(k, HAUT_DUNKEL, LED3); kopf(k, HAUT_DUNKEL, None, 'schnurr', haare=False); kopftuch(k, T, M_GOLD, .17, LINNEN)
    arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .34, 0x8a3a24, M_GOLD), c=HAUT_DUNKEL, haut=HAUT_DUNKEL, schiene=LED2)
def fellache(k, stufe=0):
    """Fellache mit Strohhut aus dem Delta; aufgewertet eine Frau im Trägerkleid mit Perücke"""
    if stufe: haut = HAUT_BRAUN; nackt(k, haut, brust=False); robe(k, LINNEN, T, .0, w=.13, guertel_=T); [riemen(k, s, T, .03) for s in (1, -1)]; perlenkragen(k, (T, LINNEN, TUERKIS, M_GOLD)); barfuss(k, haut, reif=M_GOLD); kopf(k, haut, None, None, haare=False); haar(k, 'lang', 0x1d1512, band=T)
    else: haut = HAUT_ROTBRAUN; nackt(k, haut); wickelrock(k, LINNEN, T, .14, .125); guertel(k, T); tasche(k, 1); barfuss(k, haut); kopf(k, haut, None, None, haare=False); kegelhut(k, STROH, .16, .1, None, T)
    arme(k, 'haengt', None, None, c=haut, haut=haut, schiene=M_GOLD if stufe else None)
# ---------- Reiter und Wagen ----------
ZW = -.5
def wagen(k):
    """Streitwagen: leichter Korb, Räder mit vier Speichen, zwei Schimmel mit Federbusch, Lenker und Bogenschütze"""
    def zier(k, x): decke(k, T, M_GOLD if FEIN[0] else False, .17, 4 if FEIN[0] else 0, .1, -.2); FEIN[0] and brustgurt(k, LED2, M_GOLD); wichtig_busch(k)
    gespann(k, ((.17, 0xe9dfd0, 0xb0a08a), (-.17, 0x8f5632, 0x2a1a12)), .2, zier, (ZW + .22, .27), HOLZA)
    with k.at((0, 0, ZW)):
        k.box(HOLZA, (0, .235, -.04), (.54, .04, .5), b=0); k.beam(HOLZ2, (-.35, .24, 0), (.35, .24, 0), .045, .045, 0); O = [(-.27, -.26, .16), (-.28, .08, .28), (-.17, .23, .33), (.17, .23, .33), (.28, .08, .28), (.27, -.26, .16)]
        for (x0, z0, h0), (x1, z1, h1) in zip(O, O[1:]): gitter(k, [[(x0 + (x1 - x0) * u, .26 + (h0 + (h1 - h0) * u) * v, z0 + (z1 - z0) * u) for u in q((0, .5, 1), (0, 1))] for v in q((0, .5, 1), (0, 1))], lambda j, i: (T, 1.06 - .1 * j), False, (x0 + x1, 0, z0 + z1), True); rohr(k, M_GOLD, [(x0, .27 + h0, z0, .017, .017), (x1, .27 + h1, z1, .017, .017)], 6, 1, up=(0, 1, 0))
        with wichtig(k), k.at((0, .44, .24)): z_sonne(k, .1, M_GOLD)
        if FEIN[0]: [(rohr(k, 0xa8502e, [(s * .3, .3, -.16, .04, .04), (s * .31, .6, .06, .046, .046)], 7, 1), rohr(k, M_GOLD, [(s * .309, .57, .037, .048, .048), (s * .311, .605, .063, .05, .05)], 7, 1, ends=(False, False))) for s in (1, -1)]; FEIN[0] and [rohr(k, LINNEN, [(s * .31 + a, .59, .05 + b, .008, .008), (s * .31 + a, .7, .13 + b, .011, .011)], 4, 1) for s in (1, -1) for a, b in ((.015, .01), (-.016, 0))]
    [wagenrad(k, i, (s * .36, .245, ZW), .245, 4, HOLZA, M_BRONZE, .05) for i, s in enumerate((1, -1))]; [strang(k, LED2, [(s * .05, .6, ZW + .3), (s * .1, .63, -.1), (s * .17, .66, .5)], .006, 4) for s in (1, -1)]
    def lenker(k): festbeine(k, HAUT_BRAUN); nackt(k, HAUT_BRAUN); wickelrock(k, LINNEN, T, .14, .125); FEIN[0] and perlenkragen(k, (T, LINNEN, M_GOLD)); kopf(k, HAUT_BRAUN, None, None, haare=False); haar(k, 'kurz', 0x241a17, band=T)
    def herr(k): festbeine(k, HAUT_ROTBRAUN); hemdrock(k, M_GOLD, T); FEIN[0] and (schuppen(k, M_GOLD, M_BRONZE), perlenkragen(k, (T, LINNEN, TUERKIS, M_GOLD))); kopf(k, HAUT_ROTBRAUN, None, None, haare=False); blaukrone(k)
    leute(k, (-.15, .47, ZW + .05), 0, lenker, 'zuegel', None, None, .84, c=HAUT_BRAUN, haut=HAUT_BRAUN)
    leute(k, (.04, .48, ZW - .1), 0, herr, 'bogen', pfeil, lambda k, H: bogen(k, H, .36), .9, lebend='RL', c=LINNEN, auf=M_GOLD, haut=HAUT_ROTBRAUN, schiene=M_GOLD)
def wichtig_busch(k): rohr(k, T, [(0, .79, .33, .012, .012), (0, .87, .322, .03, .034), (0, .93, .3, .034, .036), (0, .965, .27, .008, .01)], 9 if FEIN[0] else 5, 2, 't', (.8, 1.1)); rohr(k, M_GOLD, [(0, .775, .335, .016, .016), (0, .8, .332, .02, .02)], 7 if FEIN[0] else 4, 1)
def wuestenreiter(k, stufe=0):
    """Reiter: Kopftuch und Chepesch auf dem Fuchs; aufgewertet Schuppen und Königstuch auf dem Schimmel"""
    haut = HAUT_BRAUN if not stufe else HAUT_OLIV; pferd(k, 0xe6ddd0 if stufe else 0xb06a38, 0x9a9088 if stufe else 0x3a2014); decke(k, T, M_GOLD if stufe else LINNEN, .2, 0 if not stufe else 4); brustgurt(k, LED2, M_GOLD, T if stufe else None); stufe and wichtig_busch(k); reitbeine(k, haut, LED3)
    with sitz(k):
        if stufe: hemdrock(k, LINNEN, T); schuppen(k, M_BRONZE, tint(M_BRONZE, .75)); perlenkragen(k, (T, LINNEN, TUERKIS, M_GOLD))
        else: nackt(k, haut); schoss(k, LINNEN, .18, .13, .285, 8, .05, T); guertel(k, T); riemen(k, 1, LED2)
        kopf(k, haut, None, None if stufe else 'schnurr', haare=False); streifentuch(k, T, M_GOLD) if stufe else kopftuch(k, LINNEN, T, .2, T)
    arme_reiter(k, 'reiter', lambda k, H: stange(k, H, 'blatt', .95, .28, c=M_BRONZE, holz=HOLZA), lambda k, H: kuppe(k, H, (.1, .15), reiter=True, rand=M_GOLD if stufe else T), c=LINNEN if stufe else haut, auf=T if stufe else None, haut=haut, schiene=M_GOLD if stufe else LED)
def koenigslanze(k):
    """Königlicher Lanzenreiter: Rappe mit Federbusch und Goldstirn, Blaue Krone, Flügelpanzer"""
    pferd(k, 0x4a3430, 0x1a1210); decke(k, T, M_GOLD, .25, 5, .11, -.24, LINNEN); brustgurt(k, M_GOLD, M_GOLD); rossstirn(k, M_GOLD); wichtig_busch(k); reitbeine(k, HAUT_ROTBRAUN, LED3, M_GOLD)
    with sitz(k): hemdrock(k, LINNEN, M_GOLD); schuppen(k, M_GOLD, T, .28, .49, 5); perlenkragen(k, (T, M_GOLD, TUERKIS, LINNEN)); umhang(k, LINNEN, .3, kragen=False); kopf(k, HAUT_ROTBRAUN, None, None, haare=False); blaukrone(k)
    arme_reiter(k, 'reiter', lambda k, H: stange(k, H, 'lang', 1.15, .34, c=M_BRONZE, holz=HOLZA, quaste=T), lambda k, H: tschild(k, H, z_sonne, .15, True), c=LINNEN, auf=M_GOLD, haut=HAUT_ROTBRAUN, schiene=M_GOLD)
def spaeher(k):
    """Späher: leichter Reiter ohne Panzer, Strohsonnenhut am Rücken, Muschelhorn"""
    pferd(k, 0xc99a62, 0x5a3a22); decke(k, T, LINNEN, .18); satteltaschen(k, LED3, T); reitbeine(k, HAUT_DUNKEL, LED3)
    with sitz(k): nackt(k, HAUT_DUNKEL); schoss(k, T, .18, .13, .285, 8, .05, LINNEN); schaerpe(k, T, False); guertel(k, LED2); umhang(k, T, .26); kopf(k, HAUT_DUNKEL, None, None, haare=False); haar(k, 'kraus', 0x241a17, band=T); federn(k, [(LINNEN, 0, .17, -.03, .14)])
    arme_reiter(k, 'zuegel', lambda k, H: horn(k, H, ELFEN, M_GOLD, 1.15), None, c=HAUT_DUNKEL, haut=HAUT_DUNKEL, schiene=LED)
def kamelbuechse(k):
    """Kamelbüchsenreiter: weißer Überwurf, Turban in Spielerfarbe, lange Büchse"""
    kamel(k, 0xd9b27a, 0x9a7040, T, LINNEN)
    with reiter(k, KAMEL):
        reitbeine(k, LINNEN, LED)
        with sitz(k): mantelkleid(k, LINNEN, T, .1, .14, weste=T, guertel_=0xb3472f); patronengurt(k, 1, LED); kopf(k, HAUT_BRAUN, None, 'voll', haare=False); turban(k, T, LINNEN)
        arme_reiter(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail', HOLZA), None, c=LINNEN, auf=T, haut=HAUT_BRAUN)
def mamluk(k):
    """Mamluk: bunter Kaftan, Kettenhemd, Spitzhelm mit Turban, Krummsäbel, Schabracke"""
    pferd(k, 0xefe6da, 0xc9bba6); schabracke(k, T, M_GOLD); brustgurt(k, 0xb3472f, M_GOLD, M_GOLD); rossstirn(k, M_GOLD); sattel(k, 0xb3472f); reitbeine(k, 0xb3472f, 0xd9a24a)
    with sitz(k): mantelkleid(k, T, M_GOLD, .1, .145, weste=0xb3472f, guertel_=LINNEN); kettenhemd(k, KETTE, .27); schaerpe(k, 0xb3472f, False); pistole(k, (.1, .27, .1), .9); kopf(k, HAUT_OLIV, None, 'voll', haare=False); turban(k, LINNEN, T, T, 0xb3472f, helm=STAHL)
    arme_reiter(k, 'zuegel', lambda k, H: schwert(k, H, .46, 'krumm', an=.55), lambda k, H: tschild(k, H, z_sonne, .13, True), c=T, auf=M_GOLD, haut=HAUT_OLIV, schiene=STAHL)
# ---------- Schützen und Sonderleute ----------
def nilschuetze(k):
    """Nilschütze mit Muskete: weißes Leinen, Nackentuch, gekreuzte Riemen, Lotosblech"""
    uniformrock(k, LINNEN, T, M_GOLD, 'kreuz', T, weste=None, kragen=T, l=.1, revers=False); wickelrock(k, LINNEN, T, .12, .134); guertel(k, T); tasche(k, 1); sandalen(k, HAUT_BRAUN, T); kopf(k, HAUT_BRAUN, None, None, haare=False); streifentuch(k, T, LINNEN)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZA, bajonett=True), None, c=LINNEN, auf=T, haut=HAUT_BRAUN)
def wuestenlaeufer(k):
    """Wüstenläufer: Kopftuch mit Schleier, leichter Umhang, lange Büchse"""
    hemdrock(k, 0xe0bd84, T); umhang(k, T, .3); schaerpe(k, T); pulverhorn(k); patronengurt(k, 1, LED); sandalen(k, HAUT_DUNKEL, LED3); kopf(k, HAUT_DUNKEL, None, None, haare=False); kopftuch(k, LINNEN, T, .2, T); schleier(k, LINNEN)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail', HOLZA), None, c=0xe0bd84, auf=T, haut=HAUT_DUNKEL, schiene=LED)
def midfa(k):
    """Midfa-Schütze: gestepptes Wams, kurzer Turban, dickes Handrohr mit Lunte"""
    steppwams(k, T, LINNEN, .15); riemen(k, 1, LED2, .034, o=.02); tasche(k, 1); pulverhorn(k); pluderhose(k, LINNEN, LED2); kopf(k, HAUT_OLIV, None, 'voll', haare=False); turban(k, LINNEN, T, h=.85)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HOLZA, M_BRONZE, M_BRONZE), None, c=T, auf=LINNEN, haut=HAUT_OLIV, schiene=LED)
def naffat(k):
    """Naffāt: Filzanzug gegen das Feuer, Kapuze, Naphthakrug mit brennendem Docht"""
    hemdrock(k, 0x8a5a34, T); steppwams(k, 0xb98a58, T, .17); schulterkragen(k, T, .155, .41); riemen(k, 1, LED2); tasche(k, 1); stiefelbeine(k, 0x8a5a34, LED2); kopf(k, HAUT_BRAUN, None, 'voll', haare=False); kapuze(k, T, False, .0, 1.02)
    arme(k, 'wurf', lambda k, H: (topf(k, H, TUERKIS, T, .05)), None, c=0xb98a58, auf=T, haut=HAUT_BRAUN, schiene=LED)
def fasstraeger(k):
    """Lastträger vom Hafen mit Pulverkrug, Glatze und Kopfband"""
    nackt(k, HAUT_ROTBRAUN); wickelrock(k, LINNEN, T, .15, .126); schuerze(k, LED, .075, .12, .235, .124); guertel(k, LED2); riemen(k, 1, T, .036); barfuss(k, HAUT_ROTBRAUN); kopf(k, HAUT_ROTBRAUN, None, None, haare=False); haar(k, 'glatze', band=T)
    arme(k, 'fass', None, None, c=HAUT_ROTBRAUN, haut=HAUT_ROTBRAUN, schiene=LED); amphore(k, (0, .315, .2), .088, .2, 0xc2703e, T)
def standarte(k):
    """Standartenträger: Sonnenscheibe zwischen Schwingen über dem Banner, Leopardenfell"""
    oberkoerper(k, HAUT_BRAUN, LINNEN, M_GOLD); fellumhang(k, 0xd9a24a, .3, False); perlenkragen(k, (T, M_GOLD, TUERKIS, LINNEN)); sandalen(k, HAUT_BRAUN, M_GOLD); kopf(k, HAUT_BRAUN, None, None, haare=False); streifentuch(k, T, M_GOLD)
    def spitze(k, b=None): kugel(k, M_GOLD, (0, .06, 0), (.06, .06, .02), 14); [platte(k, T, [(s * .05, .05), (s * .2, .1), (s * .19, .06), (s * .12, .01), (s * .05, .02)][::s], .012, m='t') for s in (1, -1)]
    arme(k, 'steht', lambda k, H: banner(k, H, 'quer', .42, .42, lambda k: dicht(z_lotos)(k, .15, M_GOLD)), None, c=HAUT_BRAUN, haut=HAUT_BRAUN, schiene=M_GOLD)
def priesterarzt(k):
    """Wab-Priester und Arzt: kahl, weißes Plisseekleid, Leopardenfell über der Schulter, Anch-Licht"""
    robe(k, LINNEN, T, .0, w=.145, guertel_=T, mitte=T); perlenkragen(k, (T, LINNEN, TUERKIS, M_GOLD)); schaerpe(k, 0xd9a24a, False); heilertasche(k); barfuss(k, HAUT_OLIV, LINNEN, schuh=LED3); kopf(k, HAUT_OLIV, None, None, haare=False); haar(k, 'glatze')
    arme(k, 'locker', lambda k, H: heilstab(k, H, art='licht', holz=HOLZA), korb, c=LINNEN, auf=T, haut=HAUT_OLIV)
def schardana(k):
    """Schardana-Leibwächter: Hörnerhelm, Streifenpanzer, Muskete mit Bajonett, Rundschild auf dem Rücken"""
    hemdrock(k, LINNEN, T); leinenpanzer(k, T, M_GOLD); streifen(k, LED3, M_GOLD); guertel(k, M_GOLD); umhang(k, T, .34); sandalen(k, HAUT2, M_GOLD); kopf(k, HAUT2, None, 'voll', haare=False); hoernerhelm(k)
    with wichtig(k), k.at((0, .4, .118), 0, 1, -.05): z_lotos(k, .05, M_GOLD)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZA, bajonett=True), None, c=LINNEN, auf=T, haut=HAUT2, schiene=M_GOLD, w=1.03, beide=lambda k, s: schulter(k, s, M_BRONZE, M_GOLD))
def repetierer(k):
    """Repetierschütze der Khediven: kurze Jacke, roter Fes, Patronengurte"""
    uniformrock(k, T, LINNEN, M_GOLD, None, weste=LINNEN, kragen=LINNEN, l=.08); patronengurt(k, 1); schaerpe(k, 0xb3472f); pluderhose(k, LINNEN, LED2, False, 1.1); kopf(k, HAUT_BRAUN, None, 'schnurr', haare=False)
    with im_kopf(k): haube(k, 0xb3302a, [(.083, .1), (.088, .104), (.084, .15), (.076, .2), (0, .204)], .04); strang(k, 0x2a2024, [(0, .206, 0), (.05, .205, -.03), (.082, .17, -.05), (.088, .12, -.055)], .007, 5)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HOLZA), None, c=T, auf=LINNEN, haut=HAUT_BRAUN)
def wurfholz(k):
    """Wurfholzjäger: Papyrusschurz, gefangene Gänse am Gürtel, gebogenes Wurfholz"""
    nackt(k, HAUT_BRAUN); wickelrock(k, 0x8fae4e, T, .13, .128); guertel(k, T); riemen(k, 1, LED2); barfuss(k, HAUT_BRAUN, reif=T); kopf(k, HAUT_BRAUN, None, None, haare=False); haar(k, 'lang', 0x1d1512, band=T); perlenkragen(k, (T, LINNEN)); [(kugel(k, c, (-.13, .2, z), (.028, .045, .034), 8), strang(k, c, [(-.13, .23, z), (-.125, .27, z + .01)], .009, 5)) for c, z in ((0xb9a68a, .03), (0xe8e0d0, -.04))]
    def holz(k, H):
        with k.at(H, 0, 1, .6): platte(k, HOLZA, [(-.016, -.08), (.016, -.08), (.024, .1), (.07, .22), (.15, .29), (.135, .33), (.04, .27), (-.012, .13)], .018, r=(0, -PI / 2, 0), wolb=.003, c2=0xc08a50); rohr(k, T, [(0, -.03, 0, .02, .02), (0, .04, 0, .021, .021)], 7, 1, 't')
    arme(k, 'steht', holz, lambda k, H: [platte(k, HOLZA, [(-.012, -.1), (.012, -.1), (.02, .06), (.07, .16), (.05, .18), (-.008, .08)], .014, (H[0] + i * .02, H[1], H[2] + .01 * i), (.3, -PI / 2, 0)) for i in range(2)], c=HAUT_BRAUN, haut=HAUT_BRAUN, schiene=LED3)
def tabardar(k):
    """Tabardar: Axtgarde des Sultans, gelber Kaftan, hoher Goldhelm, Halbmondaxt"""
    mantelkleid(k, 0xe0b04a, T, .08, .15, weste=T, guertel_=0xb3472f); lamellen(k, STAHL, T, 4, .3, .49, False); pluderhose(k, LINNEN, 0xb3472f); kopf(k, HAUT_OLIV, None, 'voll', haare=False); spitzkappe(k, M_GOLD, T, None, KETTE, T, .2)
    arme(k, 'steht', lambda k, H: axt(k, H, .5, 'breit', s=1.25, tief=.2, band=T), lambda k, H: tschild(k, H, z_sonne, .15), c=0xe0b04a, auf=T, haut=HAUT_OLIV, schiene=STAHL, beide=lambda k, s: schulter(k, s, STAHL, M_GOLD))
FIG = volk(reiter=('u_f18',), u_spear_f18=speer_, u_spear_f18_1=lambda k: speer_(k, 1), u_f18=wagen, u_sword_v18=chepesch, u_sword_f18_1=lambda k: chepesch(k, 1), u_archer_v18=nubierbogen, u_archer_f18_1=lambda k: nubierbogen(k, 1), u_xbow_v18=medjai, u_worker_f18=fellache, u_worker_f18_1=lambda k: fellache(k, 1),
    u_knight_f18=koenigslanze, u_rider_f18=wuestenreiter, u_rider_f18_1=lambda k: wuestenreiter(k, 1), u_scout_f18=spaeher, u_drag_v18=kamelbuechse, u_cuir_f18=mamluk, u_musk_v18=nilschuetze, u_skirm_f18=wuestenlaeufer, u_gunner_f18=midfa, u_gren_v18=naffat, u_keg_f18=fasstraeger, u_banner_f18=standarte, u_healer_f18=priesterarzt, u_guard_v18=schardana, u_rep_f18=repetierer, u_sp18a_v18=wurfholz, u_sp18b_v18=tabardar)
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(18, FIG)
