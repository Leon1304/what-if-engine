# Neuer Bildstil: Truppen der Assyrer (Volk 35) aus dem Baukasten stilkit.py: hohe Spitzhelme, lange gelockte Bärte in Reihen, Fransenröcke, Schuppenpanzer, Flechtschilde mannshoch, geschnürte Stiefel; dazu der Belagerungsturm
#   Blender -b --factory-startup --python bannermark/blender/stilf_35.py [-- bild.png fern u_musk_f35 …]      danach: node bannermark/tools/pack.mjs st35 sh35
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilextra_altorient import beidseitig, _f, dicht, leute, wagenrad
from stilb_35 import z_stern
from stilkit import *
import stilkit as K
S.GOLD = M_GOLD; WEIN, OCK, LEIN_, BLEI, SCHW, ZED = 0x96382b, 0xd9a03c, 0xf4ead6, 0x7c8797, 0x2c201c, 0x7a4a2c
H1, H2, H3 = HAUT_OLIV, HAUT_BRAUN, HAUT
def wichtig_(k, f):
    with wichtig(k): f()
def lockenbart(k, c=SCHW, l=.135, w=.056):
    """Langer, unten gerade geschnittener Bart in gewellten Reihen, dazu Schnurrbart"""
    with wichtig(k), im_kopf(k):
        R = q(5, 3); [rohr(k, tint(c, 1.5 if i % 2 else .95), [(0, .052 - l * i / R, .062 + .03 * min(1, i * .5), w * (1 - .05 * i), .03), (0, .052 - l * (i + 1.02) / R, .066 + .03 * min(1, (i + 1) * .5) - .012 * (i == R - 1), w * (1 - .05 * i) * .93, .03)], q(12, 6), 1, 'v', (.8, 1.1), fold=lambda a, h: 1 + .05 * math.cos(h * 10)) for i in range(R)]; [rohr(k, c, [(s * .078, .1, .01, .016, .024), (s * .07, .045, .035, .02, .028), (s * .045, .02, .06, .02, .024)], 6, 1, 'v') for s in (1, -1)]; rohr(k, c, [(-.036, .05, .084, .005, .005), (0, .06, .096, .01, .01), (.036, .05, .084, .005, .005)], 6, 1, 'v', up=(0, 0, 1))
def nackenhaar(k, c=SCHW, band=T):
    """Schulterlanges gelocktes Haar mit Stirnband und Rosette"""
    with wichtig(k), im_kopf(k): haube(k, c, [(.088, .118), (.091, .13), (.083, .158), (.055, .182), (0, .192)], .05); [rohr(k, tint(c, 1 + .2 * (i % 2)), [(0, .08 - .045 * i, -.052 - .006 * i, .082 - .002 * i, .046), (0, .03 - .045 * i, -.058 - .006 * i, .084, .046)], q(10, 6), 1, 'v', fold=lambda a, h: 1 + .05 * math.cos(h * 9)) for i in range(q(3, 2))]; band is not None and (reifband(k, band, .117, .091, .02), kugel(k, M_GOLD, (0, .124, .096), .014, 7))
def spitz(k, c=STAHL, ring_=T, h=.31, kette=True, busch=None, ohr=True):
    """Assyrischer Kegelhelm: hoch und spitz, Reif in Spielerfarbe, Ohrenklappen, Kettenbehang"""
    with im_kopf(k):
        haube(k, c, [(.09, .096), (.092, .125), (.086, .165), (.068, .21), (.045, .25), (.02, .285), (.007, h), (0, h + .004)], .05); reifband(k, ring_, .11, .0925, .024); reifband(k, M_GOLD, .137, .0915, .007)
        kette and nackenschutz(k, KETTE, .12, .8); ohr and wichtig_(k, lambda: [platte(k, c, [(-.022, -.05), (.018, -.056), (.026, .02), (-.026, .02)], .01, (s * .09, .088, .022), (0, s * PI / 2, 0), m=mt(c)) for s in (1, -1)])
    if busch: rohr_busch(k, busch)
def rohr_busch(k, c=T):
    """Nach vorn gebogener Helmkamm der Plänkler"""
    with wichtig(k), im_kopf(k): rohr(k, M_BRONZE, [(0, .2, -.02, .012, .012), (0, .225, -.02, .012, .012), (0, .25, .02, .012, .012)], 6, 1); rohr(k, c, [(0, .215, .125, .004, .006), (0, .262, .08, .02, .026), (0, .276, .01, .024, .03), (0, .25, -.07, .022, .03), (0, .18, -.115, .006, .01)], q(9, 6), q(3, 1), mt(c), (.8, 1.1), up=(1, 0, 0))
def fransen(k, c=T, c2=M_GOLD, y=.1, w=.15, unter=LEIN_):
    """Langer Wickelrock mit schräg laufender Fransenkante"""
    wickelrock(k, unter if c is None else c, c2, y, w * .9); wichtig_(k, lambda: [rohr(k, c2 if j else T if c != T else LEIN_, [(math.sin(a) * (w * .93), yy, math.cos(a) * w * .83, .012, .012) for a, yy in ((-1.1, .27 - .05 * j), (-.5, .235 - .05 * j), (.1, .19 - .05 * j), (.7, .145 - .045 * j))], 5, q(2, 1), mt(c2 if j else T if c != T else LEIN_)) for j in range(q(2, 1))])
def stiefel_a(k, hose=LEIN_, c=LED): stiefelbeine(k, hose, c, None, None, None)
def rund35(k, H, r=.16, c=T, c2=None, rand=M_BRONZE, reiter=False, zeichen=True, buckel=None):
    """Gewölbter Rundschild mit Metallreifen und Stern"""
    p = (-.1, H[1], H[2]) if reiter else (-.045, H[1], H[2] + .05); schild(k, p, 'rund', (r, r), -1.05 if reiter else -.4, -.05, muster('ring', c, c2) if c2 else c, rand, .045, buckel, (lambda k: dicht(z_stern, .03)(k, r * .62, M_GOLD)) if zeichen else None)
def setz(k, H, h=.34, w=.15, c=STROH):
    """Mannshoher Flechtschild, Oberkante nach hinten gebogen, zwei Lederbänder in Spielerfarbe"""
    x, y, z = H[0] + .0, .02, H[2] + .06
    with wichtig(k), k.at((x, y, z), -.35):
        P = [(0, 0), (.0, h * .7), (.0, h * 1.35), (-.03, h * 1.75), (-.1, h * 2.0)]; n = q(6, 3)
        for j in range(4):
            (z0, y0), (z1, y1) = P[j], P[j + 1]; V = []; F = []; C = []
            for yy, zz in ((y0, z0), (y1, z1)):
                for i in range(n + 1): u = -1 + 2 * i / n; V.append((u * w, yy, zz + .03 * (1 - u * u)))
            F = [(i, i + 1, n + 2 + i, n + 1 + i) for i in range(n)]; C = [tint(c, .84 + .24 * ((i + j) % 2)) for i in range(n)]; K.faces(k, V, F, C); K.faces(k, V, [f[::-1] for f in F], [tint(c, .6)] * n)
        for f, cc in ((.2, T), (1.0, T), (1.36, WEIN)): rohr(k, cc, [(u * w * 1.02, h * f, .03 * (1 - u * u) + .006, .009, .022) for u in (-1, -.5, 0, .5, 1)], 5, 1, mt(cc), up=(0, 1, 0))
        [rohr(k, LED2, [(s * w, y_, z_, .012, .012) for z_, y_ in P], 5, 1, up=(1, 0, 0)) for s in (1, -1)]; kugel(k, M_BRONZE, (0, h * .62, .035), (.034, .034, .02), 9)
# ---------- Fußvolk ----------
def sabscharri(k, stufe=0):
    """Sab-scharri-Speerträger: Kammhelm, gekreuzte Riemen mit Bronzescheibe; aufgewertet Schuppenpanzer und Spitzhelm"""
    if stufe: hemdrock(k, WEIN, M_GOLD); schuppen(k, M_BRONZE, tint(M_BRONZE, .75), .24, .5, 6); guertel(k, M_GOLD); schaerpe(k, T)
    else: hemdrock(k, T, LEIN_); riemen(k, 1, LEIN_, .034); riemen(k, -1, LEIN_, .034); wichtig_(k, lambda: kugel(k, M_BRONZE, (0, .385, vorn_z(.385) + .03), (.036, .036, .014), 10)); guertel(k, LED2)
    stiefel_a(k, H1 if not stufe else LEIN_, LED); kopf(k, H1, None, None if stufe else 'schnurr', haare=False); stufe and lockenbart(k); spitz(k, STAHL if stufe else M_BRONZE, T) if stufe else helm_niedrig(k)
    arme(k, 'steht', lambda k, H: stange(k, H, 'blatt', 1.05, .3, c=STAHL, holz=ZED), lambda k, H: rund35(k, H, .165, T, None if not stufe else WEIN, M_BRONZE), c=WEIN if stufe else T, auf=M_GOLD if stufe else LEIN_, haut=H1, schiene=M_BRONZE if stufe else LED2)
def helm_niedrig(k, c=M_BRONZE, kamm=T):
    with im_kopf(k): haube(k, c, [(.09, .096), (.092, .125), (.085, .165), (.06, .2), (.025, .22), (0, .225)], .05); reifband(k, OCK, .11, .0925, .016)
    rohr_busch(k, kamm)
def rundschild_(k, stufe=0):
    """Schwertträger mit Rundschild: Fransenrock, gerades Schwert; aufgewertet Schuppen und hoher Helm"""
    hemdrock(k, LEIN_ if not stufe else T, T if not stufe else M_GOLD); stufe and schuppen(k, BLEI, tint(BLEI, 1.2), .27, .5, 5); fransen(k, WEIN if not stufe else T, M_GOLD if stufe else LEIN_, .09); guertel(k, M_BRONZE); riemen(k, 1, LED, .036); stiefel_a(k, LEIN_, LED2); kopf(k, H2, None, None, haare=False); lockenbart(k, SCHW if stufe else 0x3a2218, .11 if not stufe else .15)
    spitz(k, BLEI if stufe else M_BRONZE, T, .3 if stufe else .26, stufe)
    arme(k, 'steht', lambda k, H: schwert(k, H, .42, 'blatt' if stufe else 'gerade', STAHL, M_GOLD), lambda k, H: rund35(k, H, .15, M_BRONZE if not stufe else T, T if not stufe else None, M_GOLD if stufe else LED2), c=LEIN_ if not stufe else T, auf=T if not stufe else M_GOLD, haut=H2, schiene=M_BRONZE, beide=(lambda k, s: schulterband(k, s, BLEI, M_GOLD)) if stufe else None)
def ituaeer(k, stufe=0):
    """Ituäer, Bogner vom Tigris: bloße Brust, kurzer Rock, Haar mit Stirnband; aufgewertet Lederpanzer und Helm"""
    haut = H2; nackt(k, haut) if not stufe else hemdrock(k, LEIN_, T); stufe and lederpanzer(k, 0x8a4f30); wickelrock(k, OCK if not stufe else T, T if not stufe else M_GOLD, .13, .13); schaerpe(k, T); riemen(k, 1, LED2, .036); koecher(k); sandalen(k, haut, None if not stufe else LED2); kopf(k, haut, None, 'voll' if not stufe else None, haare=False)
    if stufe: lockenbart(k, 0x2e1c14, .11); spitz(k, M_BRONZE, T, .27, False)
    else: nackenhaar(k, SCHW, T)
    arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .34 if not stufe else .37, WEIN, M_GOLD), c=haut if not stufe else LEIN_, haut=haut, schiene=LED if not stufe else M_BRONZE)
def panzerbogner(k):
    """Panzerbogner: knöchellanger Schuppenmantel, Spitzhelm mit Kettenschleier, starker Bogen"""
    robe(k, BLEI, M_GOLD, .1, w=.14, guertel_=T); schuppen(k, BLEI, tint(BLEI, 1.25), .1 + .17, .5, 6); schuppenrock(k); schaerpe(k, T); riemen(k, 1, T, .04, o=.02); koecher(k); stiefel_a(k, LED, LED2); kopf(k, H1, None, None, haare=False); lockenbart(k); spitz(k, BLEI, T, .33)
    arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .4, T, M_GOLD), c=T, auf=M_GOLD, haut=H1, schiene=M_BRONZE, beide=lambda k, s: schulterband(k, s, BLEI, M_GOLD))
def schuppenrock(k):
    for j in range(q(3, 2)): y = .25 - .05 * j; rohr(k, tint(BLEI, 1.15 if j % 2 else .95), [(0, y, 0, .136 + .006 * j, .116 + .006 * j), (0, y - .054, 0, .146 + .006 * j, .126 + .006 * j)], q(26, 10), 1, mt(BLEI), (.8, 1.15), fold=lambda a, h: 1 + a * .03 * math.cos(h * 13))
def bauer35(k, stufe=0):
    """Gerstenbauer mit Kopftuch; aufgewertet Frau im Fransengewand mit Schleier"""
    if stufe: robe(k, WEIN, T, .0, w=.145, guertel_=OCK, mitte=None); fransenschal(k, T); barfuss(k, H1, schuh=LED2); kopf(k, H1, None, None, haare=False); nackenhaar(k, 0x2e1c14, M_GOLD)
    else: hemdrock(k, 0xe2c696, T); guertel(k, LED2); tasche(k, 1); schaerpe(k, T, False); barfuss(k, H2, schuh=LED2); kopf(k, H2, None, 'voll', haare=False); filzkappe(k, T)
    arme(k, 'haengt', None, None, c=WEIN if stufe else 0xe2c696, auf=T, haut=H1 if stufe else H2)
def filzkappe(k, c=T, h=.2):
    with im_kopf(k): haube(k, c, [(.088, .1), (.092, .12), (.082, .16), (.055, h), (.02, h + .018), (0, h + .02)], .05); reifband(k, LEIN_, .104, .0915, .018)
def fransenschal(k, c=T):
    """Schräg umgelegtes Schultertuch mit Fransen"""
    rohr(k, c, [(-.11, .5, .0, .05, .06), (-.05, .46, .085, .045, .03), (.06, .36, .11, .045, .024), (.135, .27, .05, .04, .024)], q(10, 6), q(2, 1), mt(c), (.78, 1.1), up=(0, 1, 0)); wichtig_(k, lambda: [k.beam(M_GOLD, (.0 + .034 * i, .385 - .033 * i, .135 - .008 * i), (-.01 + .034 * i, .34 - .033 * i, .138 - .008 * i), .012, .008, 0) for i in range(q(4, 2))])
# ---------- Reiter ----------
def rossschmuck(k, c=T, c2=M_GOLD):
    """Federkrone auf dem Pferdekopf und Troddel unter dem Hals"""
    rohr(k, c, [(0, .78, .335, .012, .012), (0, .84, .33, .034, .03), (0, .9, .315, .036, .03), (0, .935, .295, .01, .01)], q(9, 5), q(2, 1), mt(c), (.8, 1.1)); rohr(k, c2, [(0, .765, .335, .02, .018), (0, .79, .334, .022, .02)], q(8, 5), 1, mt(c2)); FEIN[0] and wichtig_(k, lambda: [k.beam(c, (s * .05, .53, .315), (s * .054, .43, .32), .024, .02, 0, mt(c)) for s in (1, -1)])
def ninive(k, stufe=0):
    """Speerreiter von Ninive: Fransendecke, Speer; aufgewertet Schuppenpanzer, Ross mit Federkrone"""
    pferd(k, 0x8a5434 if not stufe else 0x4a3028, 0x241814); decke(k, T, LEIN_ if not stufe else M_GOLD, .2, 6); brustgurt(k, LED2, M_BRONZE, WEIN if stufe else None); stufe and rossschmuck(k); reitbeine(k, LEIN_, LED)
    with sitz(k): hemdrock(k, T if not stufe else WEIN, LEIN_ if not stufe else M_GOLD); (schuppen(k, M_BRONZE, tint(M_BRONZE, .75)) if stufe else (riemen(k, 1, LEIN_, .034), riemen(k, -1, LEIN_, .034))); guertel(k, LED2); kopf(k, H1, None, 'schnurr' if not stufe else None, haare=False); stufe and lockenbart(k); helm_niedrig(k) if not stufe else spitz(k, STAHL, T)
    arme_reiter(k, 'reiter', lambda k, H: stange(k, H, 'blatt', 1.05, .3, c=STAHL, holz=ZED), lambda k, H: rund35(k, H, .135, T if not stufe else WEIN, None, M_BRONZE, True), c=T if not stufe else WEIN, auf=LEIN_ if not stufe else M_GOLD, haut=H1, schiene=M_BRONZE)
def leibreiter(k):
    """Reiter der Leibwache: Schimmel mit Prunkdecke, goldener Spitzhelm, lange Lanze mit Quaste"""
    pferd(k, 0xeae2d4, 0x6a5a4c); schabracke(k, T, M_GOLD); FEIN[0] and (brustgurt(k, M_GOLD, M_GOLD, WEIN), rossstirn(k, M_GOLD)); rossschmuck(k, WEIN); reitbeine(k, BLEI, LED2)
    with sitz(k): hemdrock(k, T, M_GOLD); schuppen(k, M_GOLD, T, .27, .5, 5); umhang(k, WEIN, .34); guertel(k, WEIN); kopf(k, H1, None, None, haare=False); lockenbart(k); spitz(k, M_GOLD, T, .34)
    arme_reiter(k, 'reiter', lambda k, H: stange(k, H, 'breit', 1.18, .34, c=STAHL, holz=ZED, quaste=WEIN), lambda k, H: rund35(k, H, .145, T, WEIN, M_GOLD, True), c=T, auf=M_GOLD, haut=H1, schiene=M_GOLD, beide=lambda k, s: schulterband(k, s, M_GOLD))
def spaeher35(k):
    """Späher: Kopftuch mit Band, kurzer Umhang, Horn"""
    pferd(k, 0xc69a68, 0x4a3020); decke(k, OCK, T, .17); satteltaschen(k, LED3, LEIN_); reitbeine(k, LEIN_, LED)
    with sitz(k): hemdrock(k, LEIN_, T); umhang(k, T, .3); schaerpe(k, T, False); riemen(k, 1, LED2, .034); kopf(k, H2, None, None, haare=False); nackenhaar(k, 0x2e1c14, T)
    arme_reiter(k, 'zuegel', lambda k, H: horn(k, H, 0xcdb48c, M_BRONZE, 1.25), None, c=LEIN_, auf=T, haut=H2)
def feuerreiter(k):
    """Berittener Feuerschütze: Steppjacke, Helm mit Nackentuch, kurze Büchse"""
    pferd(k, 0x5a3a2c, 0x1e1410); decke(k, T, OCK, .19, 5); holster(k); reitbeine(k, LEIN_, LED2)
    with sitz(k): steppwams(k, OCK, T, .17); schulterkragen(k, T, .15, .42, 0, WEIN); patronengurt(k, 1, LED); guertel(k, LED2); kopf(k, H1, None, None, haare=False); lockenbart(k, 0x3a2218, .1); spitz(k, M_BRONZE, T, .27, True, None, False)
    arme_reiter(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner', ZED), None, c=OCK, auf=T, haut=H1)
def assurpanzer(k):
    """Schuppenreiter von Assur: Ross und Mann im Schuppenpanzer, Keule"""
    pferd(k, 0x6a4632, 0x1e1410); panzerdecke(k, BLEI, T); rossstirn(k, BLEI); rossschmuck(k, T); reitbeine(k, BLEI, LED2)
    with sitz(k): hemdrock(k, WEIN, M_GOLD); schuppen(k, BLEI, tint(BLEI, 1.25), .25, .5, 6); guertel(k, T); schaerpe(k, T); kopf(k, H2, None, None, haare=False); lockenbart(k); spitz(k, BLEI, T, .33)
    arme_reiter(k, 'reiter', lambda k, H: keule(k, H, .42, 'stachel', c=M_BRONZE, stiel=ZED), lambda k, H: rund35(k, H, .135, T, WEIN, BLEI, True), c=WEIN, auf=M_GOLD, haut=H2, schiene=BLEI, beide=lambda k, s: schulter(k, s, BLEI, M_GOLD))
# ---------- Schützen und Sonderleute ----------
def palasttor(k):
    """Schütze der Palasttore: langer Rock mit Fransen, Brustscheibe, Muskete mit Bajonett"""
    hemdrock(k, T, M_GOLD); fransen(k, T, LEIN_, .07); riemen(k, 1, LEIN_, .034); riemen(k, -1, LEIN_, .034); wichtig_(k, lambda: kugel(k, M_GOLD, (0, .385, vorn_z(.385) + .03), (.036, .036, .014), 10)); guertel(k, WEIN); tasche(k, 1); stiefel_a(k, LEIN_, LED2); kopf(k, H1, None, None, haare=False); lockenbart(k, SCHW, .13); spitz(k, STAHL, T, .3, False)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', ZED, bajonett=True), None, c=T, auf=LEIN_, haut=H1)
def urartu(k):
    """Bergläufer aus Urartu: Kammhelm, Fellumhang, hohe Filzstiefel, lange Büchse"""
    hemdrock(k, 0xc9a878, T); fellumhang(k, FELL_HELL, .26, False); schaerpe(k, T); pulverhorn(k); guertel(k, LED2); stiefelbeine(k, 0x7a5a48, LED3, T); kopf(k, H3, None, 'voll', haare=False); helm_niedrig(k, STAHL, WEIN)
    with im_kopf(k): reifband(k, T, .106, .0945, .022)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail', ZED), None, c=0xc9a878, auf=T, haut=H3)
def erdpech(k):
    """Erdpechwerfer: Lederhaube und Schürze, Tontopf mit brennendem Erdpech"""
    hemdrock(k, WEIN, T); schuerze(k, LED, .08, .14, .3, .126); riemen(k, 1, T, .046); guertel(k, LED2); beine(k, LED3, LED2); kopf(k, H2, None, 'voll', haare=False); kapuze(k, LED, True)
    with im_kopf(k): reifband(k, T, .125, .1, .022)
    arme(k, 'wurf', lambda k, H: topf(k, H, 0x4a4048, T, .052), None, c=WEIN, auf=T, haut=H2, hand=LED)
def bronzerohr(k):
    """Schütze mit Bronzerohr: Schuppenkragen, Rundhelm mit Busch, Handrohr"""
    steppwams(k, LEIN_, T, .15); schulterkragen(k, M_BRONZE, .155, .41, 9, WEIN); schaerpe(k, T); tasche(k, 1); pulverhorn(k); stiefel_a(k, WEIN, LED2); kopf(k, H2, None, None, haare=False); lockenbart(k, 0x4a4240, .11); helm_niedrig(k, M_BRONZE, T)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', ZED, M_BRONZE, M_BRONZE), None, c=LEIN_, auf=T, haut=H2, schiene=LED2)
def spreng(k):
    """Sprengmeister der Belagerer: bloße Arme, Lederpanzer, Werkzeug am Gurt"""
    hemdrock(k, OCK, T); lederpanzer(k, LED); riemen(k, 1, T, .04, o=.02); guertel(k, LED2); beine(k, H1, LED2); kopf(k, H1, None, 'schnurr', haare=False); filzkappe(k, T, .19)
    arme(k, 'fass', None, None, c=H1, haut=H1, schiene=LED); pulverfass(k, c=0x9a5a34)
def standarte35(k):
    """Standartenträger: Sternscheibe über dem Fransenbanner, Federhelm"""
    hemdrock(k, LEIN_, T); schuppen(k, M_BRONZE, tint(M_BRONZE, .75)); fransen(k, T, M_GOLD, .08); guertel(k, WEIN); umhang(k, WEIN, .34); stiefel_a(k, LEIN_, LED2); kopf(k, H1, None, None, haare=False); lockenbart(k); spitz(k, M_GOLD, T, .31, False)
    arme(k, 'steht', lambda k, H: banner(k, H, 'quer', .42, .44, lambda k: dicht(z_stern)(k, .13, M_GOLD), c2=None), None, c=LEIN_, auf=T, haut=H1, schiene=M_GOLD)
def asu(k):
    """Asu, der Arzt: langes weißes Gewand, Fischhaut-Schultertuch, Tontafel und Kräuter, grauer Bart"""
    robe(k, LEIN_, T, .0, w=.15, guertel_=WEIN, mitte=T); schulterkragen(k, T, .155, .4, 9, M_GOLD); heilertasche(k); barfuss(k, H1, schuh=LED2); kopf(k, H1, None, None, haare=False); lockenbart(k, 0x8d8682, .15); filzkappe(k, LEIN_, .24)
    with im_kopf(k): reifband(k, T, .106, .093, .022)
    arme(k, 'locker', lambda k, H: heilstab(k, H, art='licht', holz=ZED), korb, c=LEIN_, auf=T, haut=H1, schiene=M_GOLD)
def qurbuti(k):
    """Qurbuti der Palastgarde: goldener Spitzhelm, Schuppen bis zum Knie, roter Umhang, Büchse"""
    hemdrock(k, WEIN, M_GOLD); schuppen(k, M_GOLD, tint(M_GOLD, .78), .26, .5, 5); fransen(k, T, M_GOLD, .07); schaerpe(k, T); umhang(k, T, .38); stiefel_a(k, LEIN_, LED2); kopf(k, H1, None, None, haare=False); lockenbart(k, SCHW, .16); spitz(k, M_GOLD, WEIN, .35)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', ZED, M_GOLD, bajonett=True), None, c=WEIN, auf=M_GOLD, haut=H1, schiene=M_GOLD, beide=lambda k, s: schulter(k, s, M_GOLD, T))
def ischtarrep(k):
    """Wächter der Ischtar: Waffenrock mit Sternbrust, Kammhelm, Repetierbüchse"""
    uniformrock(k, T, WEIN, M_GOLD, None, weste=LEIN_, kragen=WEIN, l=.1); patronengurt(k, 1); guertel(k, LED2); beine(k, 0xd8b680, LED2); kopf(k, H1, None, 'schnurr', haare=False); helm_niedrig(k, M_BRONZE, LEIN_)
    with im_kopf(k): reifband(k, T, .106, .0945, .022)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', ZED), None, c=T, auf=WEIN, haut=H1)
def setztraeger(k):
    """Setzschildträger: mannshoher Flechtschild, Speer, schwerer Lederpanzer"""
    hemdrock(k, WEIN, T); lederpanzer(k, LED); riemen(k, 1, T, .04, o=.02); guertel(k, M_BRONZE); schaerpe(k, T); stiefel_a(k, LEIN_, LED2); kopf(k, H2, None, None, haare=False); lockenbart(k, 0x3a2218, .14); spitz(k, STAHL, T, .3)
    arme(k, 'steht', lambda k, H: stange(k, H, 'breit', .98, .3, c=STAHL, holz=ZED), setz, c=WEIN, auf=T, haut=H2, schiene=LED)
def bogenreiter(k):
    """Königlicher Bogenreiter: Spitzhelm, Schuppenweste, Reflexbogen im Anschlag, Schwert an der Seite"""
    pferd(k, 0x3a2a26, 0x171010); decke(k, T, M_GOLD, .22, 7); brustgurt(k, WEIN, M_GOLD, T); rossschmuck(k, T); reitbeine(k, LEIN_, LED)
    with sitz(k): hemdrock(k, WEIN, M_GOLD); schuppen(k, M_BRONZE, tint(M_BRONZE, .78)); riemen(k, 1, T, .036, o=.02); koecher(k); guertel(k, M_GOLD); scheide(k, .26); kopf(k, H1, None, None, haare=False); lockenbart(k); spitz(k, STAHL, T, .32)
    arme_reiter(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .31, WEIN, M_GOLD), c=WEIN, auf=M_GOLD, haut=H1, schiene=M_BRONZE)
# ---------- Belagerungsturm ----------
def belagerungsturm(k):
    """Rollturm mit Rammbock: Kasten aus Bohlen, mit Häuten in Schindelreihen bespannt, Turmkopf mit Zinnen und Rundschilden, zwei Bogenschützen hinter der Brüstung"""
    for i, (x, z) in enumerate(((.46, .36), (-.46, .36), (.46, -.36), (-.46, -.36))): wagenrad(k, i, (x, .18, z), .18, q(8, 4), ZED, w=.07)
    for z in (.36, -.36): k.beam(ZED, (-.42, .18, z), (.42, .18, z), .05, .05, 0)
    def block(c, w0, d0, y0, w1, d1, y1, z0=0., z1=0., m=None): V = [(a * w / 2, y, zz + b * d / 2) for w, d, y, zz in ((w0, d0, y0, z0), (w1, d1, y1, z1)) for a, b in ((-1, 1), (1, 1), (1, -1), (-1, -1))]; K.faces(k, V, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7), (3, 2, 1, 0)], [rgb(tint(c, f)) for f in (1.05, .95, .85, .95, 1.1, .6)], m or mt(c))
    L = ((.74, .98, .2, .72, .96, .36), (.75, .99, .33, .72, .96, .5), (.75, .98, .47, .7, .92, .64), (.73, .94, .61, .69, .88, .82), (.72, .9, .79, .66, .8, 1.0)); H_ = (0x9a5a38, 0xc08a58, 0x8a4e34, 0xb57c4e, 0x9a5a38)
    for j, a in enumerate(L): block(H_[j], a[0], a[1], a[2], a[3], a[4], a[5])
    for j, (w, d, y) in enumerate(((.755, .995, .33), (.755, .985, .47), (.735, .945, .61)) if FEIN[0] else ()):      # Zipfelkante der Häute und Nagelreihen
        n = q(6, 4)
        for s in (1, -1): [beidseitig(k, [(s * w / 2 + s * .004, y + .02, -d / 2 + d * i / n), (s * w / 2 + s * .004, y + .02, -d / 2 + d * (i + 1) / n), (s * w / 2 + s * .012, y - .045, -d / 2 + d * (i + .5) / n)], [(0, 1, 2), (2, 1, 0)], [rgb(tint(H_[j + 1], .9))] * 2) for i in range(n)]
        [beidseitig(k, [(-w / 2 + w * i / n, y + .02, d / 2 + .004), (-w / 2 + w * (i + 1) / n, y + .02, d / 2 + .004), (-w / 2 + w * (i + .5) / n, y - .045, d / 2 + .012)], [(0, 1, 2), (2, 1, 0)], [rgb(tint(H_[j + 1], .9))] * 2) for i in range(n)]
    with k.at((0, .2, 0)):
        block(ZED, .72, .6, .78, .78, .66, .9, .13, .13); block(T, .785, .665, .86, .785, .665, .915, .13, .13); block(0xb57c4e, .76, .64, .9, .78, .66, 1.1, .13, .13); k.box(tint(ZED, .8), (0, 1.1, .13), (.6, .02, .48), b=0)
        for s in (1, -1): k.box(0xcf9a64, (s * .36, 1.09, .13), (.07, .1, .66), b=0); k.box(0xcf9a64, (0, 1.09, .13 + s * .3), (.72, .1, .07), b=0); [k.box(0xcf9a64, (s * .36, 1.17, .13 + z), (.07, .08, .12), b=0) for z in (-.26, 0, .26)]
        [k.box(0xcf9a64, (x, 1.17, .43), (.12, .08, .07), b=0) for x in (-.3, 0, .3)]
        with wichtig(k): [schild(k, (x, .99, .475), 'rund', (.1, .1), 0, 0, T if x else M_BRONZE, M_GOLD, .03, None, None) for x in (-.24, 0, .24)]; [schild(k, (s * .405, .99, z), 'rund', (.1, .1), s * PI / 2, 0, T if z < 0 else M_BRONZE, M_GOLD, .03, None, None) for s in (1, -1) for z in q((.02, .27), ())]
    k.box(0x241812, (0, .4, .485), (.22, .26, .02), b=0); k.box(ZED, (0, .66, .49), (.3, .05, .05), b=0); rohr(k, tint(ZED, 1.15), [(0, .5, .2, .055, .055), (0, .52, .76, .055, .055)], q(10, 6), 1); rohr(k, M_BRONZE, [(0, .519, .7, .066, .066), (0, .521, .78, .066, .066)], q(10, 6), 1); k.beam(BLEI, (0, .52, .76), (0, .53, .93), .09, .035, 0); FEIN[0] and [rohr(k, LED2, [(0, .52 + 0, .6, .062, .062), (0, .52, .63, .062, .062)], q(8, 5), 1)]
    def mann(c, bart): return lambda k: (hemdrock(k, c, LEIN_), FEIN[0] and schuppen(k, M_BRONZE, tint(M_BRONZE, .75)), kopf(k, H1, None, None, haare=False), lockenbart(k, bart, .11), spitz(k, STAHL, T, .28, False))
    for x, z, ry, c, b in ((-.16, .2, .15, T, SCHW), (.17, .02, -.1, WEIN, 0x4a4240)): leute(k, (x, 1.32, z), ry, mann(c, b), 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .28, WEIN, M_GOLD), s=.62, hoch=.14, c=c, auf=LEIN_, haut=H1, schiene=M_BRONZE)
    k.beam(ZED, (-.33, 1.3, -.16), (-.33, 2.0, -.16), .03, .03, 0); beidseitig(k, [(-.33, 1.98, -.18), (-.33, 1.78, -.18), (-.33, 1.8, -.46), (-.33, 1.88, -.38), (-.33, 1.96, -.46)], [(0, 1, 2, 3, 4), (4, 3, 2, 1, 0)], [rgb(T)] * 2, 't')
    for j in range(q(5, 3)): k.beam(ZED, (-.14, .3 + .15 * j, -.52 + .035 * j), (.14, .3 + .15 * j, -.52 + .035 * j), .03, .03, 0)
    [k.beam(ZED, (s * .14, .2, -.54), (s * .14, 1.0, -.34), .035, .035, 0) for s in (1, -1)]
_1 = lambda f: lambda k: f(k, 1)
FIG = volk(reiter=('u_sp35b_v35', 'u_f35'), u_spear_f35=sabscharri, u_spear_f35_1=_1(sabscharri), u_sword_f35=rundschild_, u_sword_f35_1=_1(rundschild_), u_archer_f35=ituaeer, u_archer_f35_1=_1(ituaeer), u_xbow_v35=panzerbogner, u_f35=belagerungsturm, u_worker_f35=bauer35, u_worker_f35_1=_1(bauer35), u_rider_f35=ninive, u_rider_f35_1=_1(ninive), u_knight_f35=leibreiter, u_scout_f35=spaeher35, u_drag_f35=feuerreiter, u_cuir_v35=assurpanzer, u_musk_v35=palasttor, u_skirm_v35=urartu, u_gren_v35=erdpech, u_gunner_f35=bronzerohr, u_keg_f35=spreng, u_banner_f35=standarte35, u_healer_f35=asu, u_guard_v35=qurbuti, u_rep_f35=ischtarrep, u_sp35a_v35=setztraeger, u_sp35b_v35=bogenreiter)
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(35, FIG)
