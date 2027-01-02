# Neuer Bildstil: Truppen der Nubier (Volk 65) aus dem Baukasten stilkit.py: große Bögen, Straußenfedern, Goldkragen, Leopardenfell, Mandelschilde aus Rinderhaut, Kappenkrone der Könige von Kusch
#   Blender -b --factory-startup --python bannermark/blender/stilf_65.py [-- bild.png fern u_musk_v65 …]      danach: node bannermark/tools/pack.mjs st65 sh65
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilextra_altorient import _f, dicht
from stilb_65 import z_bogen
from stilkit import *
import stilkit as K
S.GOLD = M_GOLD; WEIN, OCK, LEIN_, HOLZN, SCHWARZH, LEO = 0xa63a2c, 0xdca23e, 0xf6eedb, 0x8a4f2c, 0x241a17, 0xdba64c
K.FORMEN['mandel'] = [(0, -1.05), (.5, -.72), (.88, -.3), (1, .1), (.84, .52), (.46, .86), (0, 1.05), (-.46, .86), (-.84, .52), (-1, .1), (-.88, -.3), (-.5, -.72)]
H1, H2, H3 = HAUT_TIEF, HAUT_DUNKEL, HAUT_ROTBRAUN
def strauss(k, L):
    """Straußenfedern im Haar: (Farbe, x, z, Länge, Neigung zur Seite)"""
    with wichtig(k), im_kopf(k):
        for c, x, z, l, n in L: rohr(k, c, [(x, .15, z, .006, .006), (x + n * .3 * l, .15 + l * .35, z - .01, .03, .016), (x + n * .7 * l, .15 + l * .75, z - .03, .036, .018), (x + n * 1.1 * l, .15 + l, z - .075, .03, .016), (x + n * 1.3 * l, .15 + l * .96, z - .11, .006, .006)], q(8, 5), q(2, 1), mt(c), (.78, 1.15))
def mandel(k, H, g=(.125, .21), fell=0xefe2ca, fleck=0x5a3424, rand=T, reiter=False, rund=False):
    """Schild aus Rinderhaut, oben und unten spitz; Flecken, Rand und Buckel"""
    p = (-.1, H[1], H[2]) if reiter else (-.05, H[1] + .01, H[2] + .05)
    def zeichen(k): n = q(10, 6); [_f(k, [(g[0] * (x + r * math.sin(a) * (1 + .2 * math.sin(a * 3 + y * 9))), g[1] * (y + r * .6 * math.cos(a))) for a in [i / n * TAU for i in range(n)]], fleck, .0) for x, y, r in ((-.3, .45, .36), (.36, -.1, .34), (-.28, -.5, .28))]; dreh(k, T if rand != T else M_GOLD, [(.042, 0), (.036, .016), (0, .026)], q(14, 8), mt(T if rand != T else M_GOLD), r=(PI / 2, 0, 0))
    schild(k, p, 'rund' if rund else 'mandel', g, -1.05 if reiter else -.38, 0, fell, rand, .025, None, zeichen, rb=.018)
def goldkragen(k, *C): perlenkragen(k, C or (M_GOLD, T, M_GOLD, WEIN))
def brust(k, haut, rock=LEIN_, saum=T, l=.12, kragen=True, bahn=T):
    """Bloße Brust, Wickelrock mit Mittelbahn, Goldkragen"""
    nackt(k, haut); wickelrock(k, rock, saum, l, .13); guertel(k, M_GOLD if rock == T else T); kragen and goldkragen(k); bahn is not None and platte(k, bahn, [(-.034, -.16), (.034, -.16), (.026, .01), (-.026, .01)], .012, (0, .262, .13), (-.1, 0, 0), m=mt(bahn))
def kappe(k, c=T, band=M_GOLD, schlangen=True):
    """Kappenkrone von Kusch: eng anliegend, breiter Goldreif, zwei kleine Goldschlangen, Bänder im Nacken"""
    with im_kopf(k): haube(k, c, [(.083, .104), (.088, .11), (.084, .145), (.062, .18), (.03, .196), (0, .2)], .05); reifband(k, band, .106, .0875, .024); [rohr(k, c, [(s * .03, .1, -.085, .012, .005), (s * .038, .0, -.11, .016, .005), (s * .042, -.09, -.115, .018, .005)], 5, 1, mt(c), up=(1, 0, 0)) for s in (1, -1)]; schlangen and [strang(k, M_GOLD, [(s * .016, .116, .09), (s * .018, .15, .106), (s * .016, .164, .094)], .008, 5) for s in (1, -1)]
def kraus(k, band=T): haar(k, 'kraus', SCHWARZH, band=band)
def reife(k, haut, c=M_GOLD): barfuss(k, haut, reif=c)
def rossfeder(k, c=T): rohr(k, c, [(0, .79, .33, .012, .012), (0, .88, .325, .032, .03), (0, .96, .29, .036, .034), (0, .99, .24, .01, .01)], q(9, 5), q(2, 1), mt(c), (.8, 1.1)); rohr(k, M_GOLD, [(0, .775, .335, .016, .016), (0, .8, .332, .02, .02)], q(7, 4), 1)
# ---------- Fußvolk ----------
def speer65(k, stufe=0):
    """Speerträger aus Kerma: Fellschurz, großer Mandelschild, Feder; aufgewertet Lederpanzer mit Goldkragen"""
    haut = H1 if not stufe else H2
    if stufe: brust(k, haut, T, M_GOLD, .1, False, LEIN_); lederpanzer(k, 0x9a5530); goldkragen(k, M_GOLD, WEIN, M_GOLD, LEIN_)
    else: brust(k, haut, 0xefe2ca, WEIN, .12, False); riemen(k, 1, T, .036); halstuch(k, WEIN) if 0 else perlenkragen(k, (T, LEIN_, WEIN))
    reife(k, haut, M_GOLD if stufe else ELFEN); kopf(k, haut, None, None, haare=False); kraus(k); strauss(k, [(LEIN_, .02, -.01, .17, .25)] + ([(T, -.03, -.01, .17, -.25)] if stufe else []))
    arme(k, 'steht', lambda k, H: stange(k, H, 'breit' if stufe else 'blatt', 1.02, .3, c=M_BRONZE if stufe else STAHL2, holz=HOLZN), lambda k, H: mandel(k, H, (.14, .235) if stufe else (.125, .21), 0xefe2ca if stufe else 0xc98a58, 0x3a2620 if stufe else 0xf2e6d0, M_GOLD if stufe else T), c=haut, haut=haut, schiene=M_GOLD if stufe else LED2)
def axt65(k, stufe=0):
    """Axtkämpfer aus Napata: gekreuzte Wehrgehänge, breite Axt, kleiner Rundschild; aufgewertet Schuppenhemd und Löwenfell"""
    haut = H2 if not stufe else H1
    if stufe: hemdrock(k, LEIN_, T); schuppen(k, M_BRONZE, tint(M_BRONZE, .72)); wickelrock(k, T, M_GOLD, .1, .132); guertel(k, M_GOLD); fellumhang(k, LEO, .3, True); goldkragen(k)
    else: brust(k, haut, WEIN, T, .1, True, LEIN_); riemen(k, 1, LED, .034); riemen(k, -1, LED, .034)
    sandalen(k, haut, M_GOLD if stufe else LED2); kopf(k, haut, None, 'voll' if stufe else None, haare=False)
    if stufe: kappe(k, T)
    else: haar(k, 'kurz', SCHWARZH, band=T)
    arme(k, 'steht', lambda k, H: axt(k, H, .46 if stufe else .4, 'breit', s=1.15 if stufe else 1., c=M_BRONZE if not stufe else STAHL, stiel=HOLZN, band=T), lambda k, H: mandel(k, H, (.14, .14), 0xb87a4c if not stufe else 0x4a3a34, 0xf2e6d0 if not stufe else LEO, M_GOLD if stufe else T, rund=True), c=haut, haut=haut, schiene=M_GOLD if stufe else LED3)
def medja(k, stufe=0):
    """Pfeilschütze der Medja: schulterhoher Bogen, Köcher, Feder; aufgewertet Leopardenfell und Goldreifen"""
    haut = H1; brust(k, haut, T if stufe else OCK, M_GOLD if stufe else T, .12, True, LEIN_ if stufe else T); koecher(k); riemen(k, 1, T if not stufe else LED2, .036); stufe and fellumhang(k, LEO, .24, False); reife(k, haut, M_GOLD if stufe else ELFEN); kopf(k, haut, None, None, haare=False); kraus(k, T if stufe else WEIN); strauss(k, [(LEIN_, .03, -.02, .2, .2)] + ([(T, -.02, -.03, .19, -.15)] if stufe else []))
    arme(k, 'bogen', pfeil, lambda k, H: bogen(k, H, .47 if stufe else .43), c=haut, haut=haut, schiene=M_GOLD if stufe else ELFEN)
def grossbogen(k):
    """Großbogner aus Meroe: weißer Überwurf, Lederharnisch, übermannshoher Bogen mit Goldwicklung"""
    haut = H2; hemdrock(k, LEIN_, T); lederpanzer(k, 0x7a4630); wickelrock(k, LEIN_, T, .09, .135); schaerpe(k, T); schulterkragen(k, T, .15, .42, 0, M_GOLD); koecher(k); sandalen(k, haut, LED2); kopf(k, haut, None, 'schnurr', haare=False); kopftuch(k, LEIN_, T, .12, T)
    def b(k, H): bogen(k, H, .42); wichtig_(k, lambda: [rohr(k, M_GOLD, [(H[0], H[1] + s * .1, H[2] + .004, .018, .018), (H[0], H[1] + s * .15, H[2] + .002, .018, .018)], 7, 1) for s in (1, -1)])
    arme(k, 'bogen', pfeil, b, c=LEIN_, auf=T, haut=haut, schiene=M_GOLD)
def wichtig_(k, f):
    with wichtig(k): f()
def taseti(k):
    """Ta-Seti-Schütze: Leibwache des Bogenlandes, Goldkappe, hohe Doppelfeder, Schärpen gekreuzt, Prunkbogen"""
    haut = H1; brust(k, haut, LEIN_, M_GOLD, .1, False, T); schaerpe(k, T); riemen(k, 1, T, .05); riemen(k, -1, LEO, .04); goldkragen(k, M_GOLD, LEIN_, M_GOLD, T); koecher(k); umhang(k, LEO, .26, kragen=False); reife(k, haut); kopf(k, haut, None, None, haare=False); kappe(k, M_GOLD, T, False); strauss(k, [(LEIN_, .025, -.01, .25, .2), (T, -.025, -.01, .25, -.2)])
    arme(k, 'bogen', pfeil, lambda k, H: bogen(k, H, .5), c=haut, haut=haut, schiene=M_GOLD, beide=lambda k, s: schulterband(k, s, M_GOLD))
def bauer65(k, stufe=0):
    """Hirsebauer mit Schurz und Strohhut; aufgewertet eine Frau im gewebten Kleid mit Goldkragen"""
    haut = H2 if not stufe else H1
    if stufe: nackt(k, haut, brust=False); robe(k, OCK, T, .0, w=.135, guertel_=WEIN, mitte=T); goldkragen(k, M_GOLD, T, WEIN, M_GOLD); reife(k, haut); kopf(k, haut, None, None, haare=False); haar(k, 'locken', SCHWARZH, band=T)
    else: nackt(k, haut); wickelrock(k, LEIN_, T, .14, .126); guertel(k, WEIN); tasche(k, 1); riemen(k, 1, T, .034); barfuss(k, haut); kopf(k, haut, None, 'voll', haare=False); kegelhut(k, STROH, .15, .13, None, T)
    arme(k, 'haengt', None, None, c=haut, haut=haut, schiene=M_GOLD if stufe else None)
# ---------- Reiter ----------
def butana(k, stufe=0):
    """Reiter aus der Butana: ohne Sattel, Speer und Mandelschild; aufgewertet Schuppen und Federbusch"""
    haut = H1 if not stufe else H2; pferd(k, 0x7a4a30 if not stufe else 0xe9dfd0, 0x241814 if not stufe else 0x8a7a6a); decke(k, T, M_GOLD if stufe else OCK, .19, 5 if stufe else 0); brustgurt(k, LED2, M_GOLD, T if stufe else None); stufe and rossfeder(k); reitbeine(k, haut, LED3 if stufe else haut)
    with sitz(k):
        if stufe: hemdrock(k, LEIN_, T); schuppen(k, M_BRONZE, tint(M_BRONZE, .72)); goldkragen(k)
        else: nackt(k, haut); schoss(k, LEO, .18, .13, .285, 8, .05, T); guertel(k, T); riemen(k, 1, T, .036); perlenkragen(k, (T, LEIN_, WEIN))
        kopf(k, haut, None, None, haare=False); kappe(k, T) if stufe else haar(k, 'kurz', SCHWARZH, band=T); strauss(k, [(LEIN_, .0, -.03, .17, .2)])
    arme_reiter(k, 'reiter', lambda k, H: stange(k, H, 'blatt', .98, .28, c=M_BRONZE, holz=HOLZN), lambda k, H: mandel(k, H, (.1, .165), 0xefe2ca if stufe else 0xc98a58, 0x3a2620 if stufe else 0xf2e6d0, M_GOLD if stufe else T, True), c=LEIN_ if stufe else haut, auf=T if stufe else None, haut=haut, schiene=M_GOLD if stufe else LED2)
def pije(k):
    """Reiter des Königs Pije: Prunkross mit Federn, Leopardenfell, Kappenkrone, lange Lanze"""
    haut = H1; pferd(k, 0x3c2c2a, 0x181210); schabracke(k, T, M_GOLD); FEIN[0] and (brustgurt(k, M_GOLD, M_GOLD, WEIN), rossstirn(k, M_GOLD)); rossfeder(k, LEIN_); reitbeine(k, LEIN_, LED3)
    with sitz(k): hemdrock(k, LEIN_, M_GOLD); schuppen(k, M_GOLD, T, .28, .49, q(5, 4)); fellumhang(k, LEO, .3, FEIN[0]); goldkragen(k, M_GOLD, WEIN, M_GOLD, T); kopf(k, haut, None, 'voll', haare=False); kappe(k, T); strauss(k, [(LEIN_, .03, -.02, .2, .3), (T, -.03, -.02, .2, -.3)])
    arme_reiter(k, 'reiter', lambda k, H: stange(k, H, 'breit', 1.15, .34, c=M_GOLD, holz=HOLZN, quaste=T if FEIN[0] else None), lambda k, H: mandel(k, H, (.14, .14), T, LEIN_, M_GOLD, True, True), c=LEIN_, auf=M_GOLD, haut=haut, schiene=M_GOLD)
def spaeher65(k):
    """Späher: leichter Reiter mit Kudu-Horn und wehendem Tuch"""
    haut = H3; pferd(k, 0xd9b888, 0x6a4a30); decke(k, T, LEIN_, .17); satteltaschen(k, LED3, OCK); reitbeine(k, haut, LED3)
    with sitz(k): nackt(k, haut); schoss(k, OCK, .18, .13, .285, 8, .05, T); guertel(k, LED2); schaerpe(k, T, False); umhang(k, T, .28); kopf(k, haut, None, None, haare=False); haar(k, 'lang', SCHWARZH, band=LEIN_); strauss(k, [(LEIN_, 0, -.03, .2, .1)])
    arme_reiter(k, 'zuegel', lambda k, H: horn(k, H, 0xcdb48c, M_GOLD, 1.25), None, c=haut, haut=haut, schiene=ELFEN)
def kamel65(k):
    """Kamelreiter mit Büchse: weißes Gewand, hoher Turban, Troddeldecke"""
    kamel(k, 0xe2c490, 0xa87c48, T, OCK)
    with reiter(k, KAMEL - .03):
        reitbeine(k, LEIN_, LED)
        with sitz(k): robe_kurz(k); patronengurt(k, 1, LED); schaerpe(k, T, False); kopf(k, H2, None, 'voll', haare=False); turban(k, LEIN_, T, h=1.1)
        arme_reiter(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZN), None, c=LEIN_, auf=T, haut=H2)
def robe_kurz(k): mantelkleid(k, LEIN_, T, .1, .145, weste=None, guertel_=WEIN)
def stepp65(k):
    """Reiter mit Steppwams: Ross und Reiter in rautenförmig gesteppter Polsterrüstung, Zischhelm mit Feder"""
    haut = H2; pferd(k, 0x8a5a38, 0x2a1c16); panzerdecke(k, OCK, T); rossstirn(k, T); reitbeine(k, LEIN_, LED2)
    with sitz(k): steppwams(k, OCK, T, .17); schulterkragen(k, T, .155, .42, 8, LEIN_); guertel(k, LED2); riemen(k, 1, LED2); kopf(k, haut, None, 'voll', haare=False); spitzkappe(k, STAHL, M_GOLD, None, KETTE, T, .19)
    arme_reiter(k, 'reiter', lambda k, H: schwert(k, H, .46, 'breit', an=.55), lambda k, H: mandel(k, H, (.13, .13), LEO, WEIN, T, True, True), c=OCK, auf=T, haut=haut, schiene=STAHL)
# ---------- Schützen und Sonderleute ----------
def dongola(k):
    """Büchsenmann aus Dongola: knielanges Hemd mit aufgenähten Flicken in Spielerfarbe, Turban, lange Muskete"""
    robe(k, LEIN_, T, .1, w=.145, guertel_=LED2); platten65(k); patronengurt(k, 1, LED); tasche(k, 1); stiefelbeine(k, LEIN_, LED2); kopf(k, H2, None, 'voll', haare=False); turban(k, LEIN_, T)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZN, bajonett=True), None, c=LEIN_, auf=T, haut=H2)
def platten65(k):
    with wichtig(k): [platte(k, c, [(-w, -h), (w, -h), (w, h), (-w, h)], .008, (x, y, vorn_z(max(y, .3)) + d), (rx, 0, 0), m=mt(c)) for c, x, y, w, h, d, rx in ((T, -.05, .41, .026, .034, .02, -.1), (WEIN, .055, .4, .022, .026, .02, -.1), (T, .05, .2, .03, .036, .034, -.16), (WEIN, -.055, .19, .026, .03, .034, -.16))]
def elefantenjaeger(k):
    """Elefantenjäger: Lederschurz, Zahnkette, breiter Lederhut, Donnerbüchse"""
    haut = H1; brust(k, haut, LED3, T, .1, False, None); fellweste(k, 0x9a7048, .28, .02); schaerpe(k, T); pulverhorn(k); patronengurt(k, 1, LED); wichtig_(k, lambda: [k.cone(ELFEN, (math.sin(a) * .1, .455 - .02 * math.cos(a), .03 + math.cos(a) * .085), .012, -.045, 5) for a in (-.9, -.45, 0, .45, .9)]); sandalen(k, haut, LED2); kopf(k, haut, None, 'schnurr', haare=False); schlapphut(k, 0x8a5a34, T, LEIN_, .15)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail', HOLZN), None, c=haut, haut=haut, schiene=LED2)
def schlacke(k):
    """Schlackentopfwerfer: Lederschürze der Eisenschmelzer, Kopfband, glühender Tiegel"""
    haut = H2; nackt(k, haut); wickelrock(k, WEIN, T, .14, .128); schuerze(k, LED, .078, .14, .3, .126); riemen(k, 1, T, .036); riemen(k, -1, LED2, .03); guertel(k, LED2); barfuss(k, haut, schuh=LED2); kopf(k, haut, None, 'voll', haare=False); haar(k, 'glatze', band=T)
    arme(k, 'wurf', lambda k, H: topf(k, H, 0x4a4048, T, .052), None, c=haut, haut=haut, hand=LED, schiene=LED2)
def rohr65(k):
    """Rohrschütze: gestepptes Wams, Federkappe, Handrohr mit Lunte"""
    steppwams(k, WEIN, T, .15); schulterkragen(k, T, .15, .42, 0, OCK); riemen(k, 1, LED2, .034, o=.02); tasche(k, 1); pulverhorn(k); beine(k, LEIN_, LED2); kopf(k, H3, None, 'schnurr', haare=False); turban(k, T, OCK, h=.75); strauss(k, [(LEIN_, .04, 0, .14, .5)])
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HOLZN, M_BRONZE, M_BRONZE), None, c=WEIN, auf=T, haut=H3, schiene=LED2)
def fass65(k):
    """Sprengmeister: Lastgurt, Lendentuch, rotes Pulverfass"""
    haut = H1; nackt(k, haut); wickelrock(k, OCK, T, .15, .126); guertel(k, LED2); riemen(k, 1, T, .04); barfuss(k, haut, reif=M_KUPFER); kopf(k, haut, None, None, haare=False); kopftuch(k, T, LEIN_, .1)
    arme(k, 'fass', None, None, c=haut, haut=haut, schiene=LED); pulverfass(k, c=0x9a4a30)
def banner65(k):
    """Bannerträger: Leopardenfell, Bogenzeichen, Straußenfedern an der Stange"""
    haut = H2; brust(k, haut, T, M_GOLD, .1, False, LEIN_); fellumhang(k, LEO, .32, True); goldkragen(k); sandalen(k, haut, M_GOLD); kopf(k, haut, None, None, haare=False); kappe(k, M_GOLD, T, False); strauss(k, [(LEIN_, 0, -.02, .22, .15)])
    arme(k, 'steht', lambda k, H: banner(k, H, 'zungen', .4, .46, lambda k: dicht(z_bogen)(k, .14, M_GOLD)), None, c=haut, haut=haut, schiene=M_GOLD)
def heiler65(k):
    """Heilerin aus Meroe: weißes Wickelkleid, kurzes Kraushaar, Kräuterkorb"""
    haut = H1; nackt(k, haut, brust=False); robe(k, LEIN_, T, .0, w=.14, guertel_=T, mitte=OCK); schaerpe(k, T, False); goldkragen(k, M_GOLD, LEIN_, T, M_GOLD); heilertasche(k); reife(k, haut); kopf(k, haut, None, None, haare=False); kraus(k, M_GOLD)
    arme(k, 'locker', lambda k, H: heilstab(k, H, art='licht', holz=HOLZN), korb, c=haut, haut=haut, schiene=M_GOLD)
def garde65(k):
    """Pfeilgarde der Amanirenas: Goldkappe mit drei Federn, Schuppenpanzer, Büchse"""
    haut = H1; hemdrock(k, T, M_GOLD); schuppen(k, M_GOLD, LEIN_, .28, .49, 5); guertel(k, WEIN); umhang(k, LEO, .34, kragen=False); goldkragen(k, M_GOLD, WEIN, M_GOLD, T); sandalen(k, haut, M_GOLD); kopf(k, haut, None, None, haare=False); kappe(k, LEIN_, M_GOLD); strauss(k, [(T, 0, -.01, .26, 0), (LEIN_, .035, -.01, .22, .35), (LEIN_, -.035, -.01, .22, -.35)])
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZN, bajonett=True), None, c=T, auf=M_GOLD, haut=haut, schiene=M_GOLD, beide=lambda k, s: schulter(k, s, M_GOLD, T))
def nilrep(k):
    """Schütze vom Blauen Nil: offene Jacke, Kopftuch, Repetierbüchse"""
    uniformrock(k, T, LEIN_, M_GOLD, None, weste=LEIN_, kragen=LEIN_, l=.1); patronengurt(k, 1); patronengurt(k, -1); guertel(k, LED2); pluderhose(k, 0xd8b680, LED2, False, .95); kopf(k, H1, None, None, haare=False); turban(k, LEIN_, LEIN_, h=.7); strauss(k, [(T, .05, -.01, .13, .4)])
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HOLZN), None, c=T, auf=LEIN_, haut=H1)
def kandake(k):
    """Garde der Kandake: Kriegerin mit Goldharnisch, Speer und großem Mandelschild"""
    haut = H1; nackt(k, haut, brust=False); hemd(k, T, 1.05, 1.07, unten=.27); schoss(k, LEIN_, .16, .14, .285, 9, .05, M_GOLD); schuppen(k, M_GOLD, tint(M_GOLD, .8), .29, .46, 4); guertel(k, WEIN); goldkragen(k, M_GOLD, T, M_GOLD, WEIN); umhang(k, LEO, .3, kragen=False); reife(k, haut); kopf(k, haut, None, None, haare=False); haar(k, 'dutt', SCHWARZH, band=M_GOLD); strauss(k, [(T, .03, -.02, .2, .25), (LEIN_, -.03, -.02, .2, -.25)])
    arme(k, 'steht', lambda k, H: stange(k, H, 'lang', 1.06, .3, c=M_GOLD, holz=HOLZN, quaste=T), lambda k, H: mandel(k, H, (.145, .25), T, LEIN_, M_GOLD), c=haut, haut=haut, schiene=M_GOLD, beide=lambda k, s: schulterband(k, s, M_GOLD))
def eisengiesser(k):
    """Eisengießer: breiter Lederpanzer, Armschutz, großer Schmiedehammer"""
    haut = H2; nackt(k, haut); lederpanzer(k, 0x5e3a28); schuerze(k, LED3, .085, .17, .29, .135); guertel(k, M_BRONZE); schaerpe(k, T); riemen(k, 1, T, .046, o=.02); beine(k, T, LED2); kopf(k, haut, None, 'voll', haare=False); haar(k, 'glatze', band=T); wichtig_(k, lambda: im(k))
    arme(k, 'steht', lambda k, H: keule(k, H, .5, 'hammer', c=0x6f7888, stiel=HOLZN, tief=.18), None, c=haut, haut=haut, hand=LED, schiene=M_BRONZE, w=1.06, beide=lambda k, s: schulter(k, s, T, M_BRONZE))
def im(k):
    with im_kopf(k): reifband(k, M_BRONZE, .135, .086, .012)
_1 = lambda f: lambda k: f(k, 1)
FIG = volk(u_spear_f65=speer65, u_spear_f65_1=_1(speer65), u_sword_f65=axt65, u_sword_f65_1=_1(axt65), u_archer_f65=medja, u_archer_f65_1=_1(medja), u_xbow_v65=grossbogen, u_f65=taseti, u_worker_f65=bauer65, u_worker_f65_1=_1(bauer65), u_rider_f65=butana, u_rider_f65_1=_1(butana), u_knight_f65=pije, u_scout_f65=spaeher65, u_drag_f65=kamel65, u_cuir_v65=stepp65, u_musk_v65=dongola, u_skirm_v65=elefantenjaeger, u_gren_v65=schlacke, u_gunner_f65=rohr65, u_keg_f65=fass65, u_banner_f65=banner65, u_healer_f65=heiler65, u_guard_v65=garde65, u_rep_f65=nilrep, u_sp65a_v65=kandake, u_sp65b_v65=eisengiesser)
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(65, FIG)
