# Neuer Bildstil, Truppen der Nordmänner (Volk 14): Wolle, Fell und Kettenhemd, Brillen- und Nasenhelme (nie Hörner), bemalte Rundschilde, Dänenäxte, Rabenbanner, falbe Fjordponys, Langschiff; später Karoliner, Gardist mit Federhut, Skijäger
#   Ansehen: Blender -b --factory-startup --python bannermark/blender/stilf_14.py -- bild.png [fern] [musk …]
#   Bauen:   Blender -b --factory-startup --python bannermark/blender/stilf_14.py      danach: node bannermark/tools/pack.mjs st14 sh14
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
S.GOLD = M_GOLD
WOLLE, WOLLE2, GRAUW, KRAPP, WALD, HELL, TAN = 0xe2d2ac, 0xb08a5c, 0x8c8f94, 0xb23a2c, 0x5c7a42, 0xf0d2b2, 0x8a5f3a
RABE = [(-.16, .03), (-.105, .075), (-.06, .06), (-.045, .03), (-.03, .13), (.03, .18), (.035, .125), (.085, .135), (.075, .085), (.11, .07), (.07, .02), (.16, -.045), (.13, -.075), (.06, -.05), (.0, -.075), (-.05, -.045), (-.09, .02)]
KNOTEN = [(-.1, -.1), (-.06, -.1), (0, -.04), (.06, -.1), (.1, -.1), (.1, -.06), (.04, 0), (.1, .06), (.1, .1), (.06, .1), (0, .04), (-.06, .1), (-.1, .1), (-.1, .06), (-.04, 0), (-.1, -.06)]
def zpl(k, O, c=GOLD, s=1., d=.01): platte(k, c, [(x * s, y * s) for x, y in O], d, m=mt(c))
def rabe(c=0x2a2528, s=1.): return lambda k: zpl(k, RABE, c, s)
def rund(k, H, r=.155, art='viertel', c2=WEISS, zeichen=None, reiten=False, rand=LED, c3=ROT): schild(k, (-.1, H[1], H[2]) if reiten else (-.045, H[1], H[2] + .05), 'rund', (r, r), -1.05 if reiten else -.4, -.1, muster(art, T, c2, c3), rand, .04, None if zeichen else STAHL, zeichen)
def kittel(k, c=T, saum=WOLLE, rock=None, borte=GOLD):
    """Wollkittel mit gewebter Borte am Saum"""
    hemd(k, c); schoss(k, rock or c, .13, .142, .29, 9, .05, saum); guertel(k, LED2); q(1, 0) and platte(k, borte, [(-.022, -.05), (.022, -.05), (.03, .03), (-.03, .03)], .008, (0, .44, .112), (-.1, 0, 0), m=mt(borte))
def wickel(k, hose=WOLLE2): beine(k, hose, LED2, WOLLE)
def pony(k, c=0xd9b47a, saum=WOLLE, l=.17, maehne=0x3a2a1e):
    """Fjordpony: falb, dunkler Aalstrich, aufrechte helle Mähne"""
    pferd(k, c, maehne); decke(k, T, saum, l, 3); brustgurt(k, LED2, GOLD); sattel(k)
def reiter_(k, haltung, rechts_, links_, koerper_, kopf_, hose=WOLLE2, stiefel=LED2, **kw):
    reitbeine(k, hose, stiefel)
    with sitz(k): koerper_(k); kopf_(k)
    arme_reiter(k, haltung, rechts_, links_, **kw)
def worker0(k): hemd(k, WOLLE); schoss(k, T, .15, .135, .29, 8, .05, WOLLE); schuerze(k, LED3, .06, .09); guertel(k, LED2); wickel(k); kopf(k, HELL, None, 'voll', haare=False); haar(k, 'kurz'); arme(k, 'haengt', None, None, c=WOLLE, auf=T, haut=HELL, schiene=LED)
def worker1(k):
    """Frau im Trägerkleid mit Fibeln und Kopftuch"""
    robe(k, T, WOLLE, .03, WEISS, guertel_=None); [scheibe(k, GOLD, (s * .055, .435, .105), .022, .014, -.1) for s in (1, -1)]; q(1, 0) and strang(k, GOLD, [(-.055, .425, .118), (0, .395, .128), (.055, .425, .118)], .007); guertel(k, LED2); beine(k, WOLLE2, LED2, LED); kopf(k, HELL, None, None, haare=False); haar(k, 'zopf'); kopftuch(k, WEISS, T, .12); arme(k, 'haengt', None, None, c=WOLLE, auf=T, haut=HELL, schiene=None)
def spear0(k): kittel(k, T, WOLLE); fellweste(k, FELL_BRAUN); riemen(k, 1); wickel(k); kopf(k, HELL, None, 'voll', haare=False); spitzkappe(k, LED, M_KUPFER, FELL_HELL, None, None, .2); arme(k, 'steht', lambda k, H: stange(k, H, 'blatt', 1.0), lambda k, H: rund(k, H, .15, 'halb'), c=WOLLE, auf=T, haut=HELL)
def spear1(k): kettenhemd(k, KETTE, .15, T); guertel(k, LED2); umhang(k, T, .32); wickel(k, GRAUW); kopf(k, HAUT, None, 'voll', haare=False); huegelhelm(k, STAHL, GOLD); arme(k, 'steht', lambda k, H: stange(k, H, 'fluegel', 1.12, quaste=T), lambda k, H: rund(k, H, .175, 'viertel'), c=KETTE, auf=LED, schiene=LED, beide=lambda k, s: schulterfell(k, s, FELL_BRAUN))
def huskarl(k):
    """Schwertkämpfer: lange Brünne, Brillenhelm mit Gold, Rabenschild"""
    kettenhemd(k, KETTE, .12, GOLD); guertel(k, LED2); fellumhang(k, FELL_GRAU, .33); wickel(k, KRAPP); kopf(k, HELL, None, 'voll', haare=False); huegelhelm(k, STAHL, GOLD); arme(k, 'steht', lambda k, H: schwert(k, H, .42, 'gerade'), lambda k, H: rund(k, H, .17, 'glatt', zeichen=rabe(WEISS, 1.05)), c=T, auf=GOLD, schiene=LED)
def archer0(k): kittel(k, WOLLE, T, T, T); riemen(k, 1); koecher(k); wickel(k); kopf(k, HELL, None, 'schnurr', haare=False); haar(k, 'lang', band=T); arme(k, 'bogen', pfeil, lambda k, H: bogen(k, H, .36), c=WOLLE, auf=T, haut=HELL, schiene=LED)
def archer1(k): kittel(k, WALD, WOLLE); lederpanzer(k, LED); koecher(k); umhang(k, T, .3, kragen=False); wickel(k); kapuze(k, T, True, .06); kopf(k, HAUT2, None, 'voll', haare=False); arme(k, 'bogen', pfeil, lambda k, H: bogen(k, H, .4), c=WOLLE, auf=T, schiene=LED2)
def xbow(k): kittel(k, T, GOLD); steppwams(k, WOLLE, T, .18); tasche(k, 1); wickel(k, GRAUW); kopf(k, HELL, None, None, haare=False); haar(k, 'kurz'); eisenhut(k); arme(k, 'armbrust', armbrust, None, c=T, auf=WOLLE, haut=HELL)
def scout(k):
    pferd(k, 0xe3cfa2, 0x4a382a); decke(k, FELL_GRAU, None, .15); satteltaschen(k, LED3, T); sattel(k)
    def koerper_(k): kittel(k, T, WOLLE); fellumhang(k, FELL_BRAUN, .28)
    def kopf_(k): kapuze(k, T, True, .05); kopf(k, HELL, None, 'voll', haare=False)
    reiter_(k, 'zuegel', lambda k, H: horn(k, H, s=1.3), None, koerper_, kopf_, c=WOLLE, auf=T, haut=HELL)
def rider0(k): pony(k); reiter_(k, 'reiter', lambda k, H: stange(k, H, 'blatt', .98), lambda k, H: rund(k, H, .145, 'halb', reiten=True), lambda k: (kittel(k, T, WOLLE), lederpanzer(k, LED), umhang(k, WOLLE2, .26, kragen=False)), lambda k: (kopf(k, HELL, None, 'voll', haare=False), nasenhelm(k, STAHL, M_KUPFER, True, False, .18)), c=T, auf=WOLLE, haut=HELL)
def rider1(k): pony(k, 0xa8713e, WEISS, .21, 0x2c1c14); reiter_(k, 'reiter', lambda k, H: stange(k, H, 'fluegel', 1.1, quaste=T), lambda k, H: rund(k, H, .16, 'viertel', reiten=True), lambda k: (kettenhemd(k, KETTE, .2, T), umhang(k, T, .3)), lambda k: (kopf(k, HAUT, None, 'voll', haare=False), huegelhelm(k)), GRAUW, c=KETTE, auf=LED, beide=lambda k, s: schulterfell(k, s, FELL_BRAUN))
def knight(k):
    pferd(k, 0xe9e2d2, 0xb9a98c); decke(k, T, GOLD, .27, 5, .12, -.25); brustgurt(k, LED2, GOLD, T); rossstirn(k, STAHL); sattel(k)
    reiter_(k, 'reiter', lambda k, H: stange(k, H, 'breit', 1.26, .3, quaste=T), lambda k, H: rund(k, H, .165, 'glatt', zeichen=rabe(GOLD, 1.), reiten=True, rand=GOLD), lambda k: (kettenhemd(k, KETTE, .2, GOLD), lamellen(k, STAHL2, GOLD, schurz=False), fellumhang(k, FELL_HELL, .3)), lambda k: (kopf(k, HAUT, None, 'voll', haare=False), huegelhelm(k, STAHL, GOLD)), KETTE, c=KETTE, auf=GOLD, schiene=STAHL)
def healer(k):
    """Völva: weißer Mantel, Kapuze mit Fell, Stab, Kräuterkorb"""
    robe(k, WEISS, T, .0, T, guertel_=None); schulterkragen(k, T, .155, .41, 0, GOLD); guertel(k, LED2); heilertasche(k); stiefelbeine(k, WEISS, LED2); kopf(k, HELL, None, None, haare=False); haar(k, 'zopf'); kopftuch(k, T, GOLD, .16); umhang(k, FELL_HELL, .3, kragen=False, off=.02); arme(k, 'locker', lambda k, H: heilstab(k, H, .66, 'ast'), korb, c=WEISS, auf=T, haut=HELL, schiene=None)
def bannerm(k): kettenhemd(k, KETTE, .15, T); guertel(k, LED2); fellumhang(k, FELL_BRAUN, .34); wickel(k, KRAPP); kopf(k, HELL, None, 'voll', haare=False); huegelhelm(k, M_GOLD, WEISS); arme(k, 'steht', lambda k, H: banner(k, H, 'zungen', .52, .42, rabe(0x241f22, 1.15), c2=WEISS), horn, c=KETTE, auf=GOLD, schiene=LED, haut=HELL)
def gunner(k): kittel(k, WOLLE, T, T, T); fellweste(k, FELL_GRAU); riemen(k, 1, T); pulverhorn(k); pluderhose(k, GRAUW, LED2, False, .95); kopf(k, HAUT, None, 'voll', haare=False); pelzmuetze(k, T, FELL_BRAUN, .2); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HOLZ), None, c=WOLLE, auf=T)
def karoliner(k):
    """Musketier des Nordens: langer Rock mit gelben Aufschlägen, Dreispitz, Bajonett"""
    uniformrock(k, T, 0xe2b840, GOLD, 'einzel', LED, weste=0xe2b840, l=.07); schoss(k, T, .12, .15, .29, 8, .05, 0xe2b840); stiefelbeine(k, 0xe2b840, LED2, LED); tasche(k, 1); halstuch(k, 0x2e2a2e); kopf(k, HELL, None, 'schnurr', haare=False); haar(k, 'zopf'); dreispitz(k, 0x2c2a30, WEISS, T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=T, auf=0xe2b840, haut=HELL, schiene=None)
def skirm(k): hemd(k, WALD); schoss(k, WALD, .15, .138, .29, 8, .05, LED3); fellumhang(k, FELL_GRAU, .28); guertel(k, LED2); patronengurt(k, 1, LED); pulverhorn(k); wickel(k); kopf(k, HAUT, None, 'voll', haare=False); tierkopf(k, 'wolf'); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail', HOLZ), None, c=T, auf=FELL_GRAU, schiene=LED)
def grenadier_(k): uniformrock(k, KRAPP, T, GOLD, 'kreuz', WEISS, l=.11); stiefelbeine(k, WEISS, gamasche=0x2c2830); tasche(k, 1); schaerpe(k, T); kopf(k, HELL, None, 'voll', haare=False); pelzmuetze(k, T, FELL_BRAUN, .26); arme(k, 'wurf', granate, None, c=KRAPP, auf=T, haut=HELL, schiene=None, beide=lambda k, s: epaulette(k, s, GOLD))
def drag(k):
    pferd(k, 0xc79a62, 0x3a281c); decke(k, T, 0xe2b840, .2); holster(k); sattel(k)
    reiter_(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner'), None, lambda k: (uniformrock(k, T, 0xe2b840, GOLD, None, schoesse=False), lederpanzer(k, 0xc99a58), schaerpe(k, WEISS)), lambda k: (kopf(k, HELL, None, 'schnurr', haare=False), dreispitz(k, 0x2c2a30, GOLD, T, WEISS)), 0xe2b840, LED2, c=T, auf=0xe2b840, haut=HELL)
def keg(k): nackt(k, HELL, LED3); fellweste(k, FELL_BRAUN); guertel(k, LED2); schaerpe(k, T); wickel(k); kopf(k, HELL, None, 'voll', haare=False); haar(k, 'kamm'); arme(k, 'fass', None, None, c=HELL, haut=HELL, schiene=T); pulverfass(k)
def guard(k):
    """Königsgarde: schwarzer Rock, runder Hut mit großem Federbusch in Spielerfarbe, weiße Riemen"""
    D = 0x343a4e; uniformrock(k, D, T, GOLD, 'kreuz', WEISS, kragen=T, l=.13); schaerpe(k, T, False); stiefelbeine(k, 0x46506a, streifen_=WEISS); tornister(k, LED2, T); tasche(k, 1); kopf(k, HELL, None, 'schnurr', haare=False)
    with im_kopf(k): dreh(k, [0x2c2a30] * 6, [(.085, .118), (.128, .122), (.13, .13), (.09, .136), (.084, .17), (.04, .2), (0, .203)][:7], q(20, 10)); dreh(k, T, [(.092, .136), (.09, .152)], q(20, 10), 't')
    with im_kopf(k), wichtig(k): rohr(k, T, [(.0, .215, .03, .02, .02), (-.05, .215, .03, .035, .035), (-.1, .17, .02, .035, .038), (-.115, .09, .005, .02, .022), (-.112, .05, .0, .003, .003)], q(11, 6), 2, 't', (1.15, .75), fold=lambda t, h: 1 + .1 * math.cos(h * 6 + t * 9)); scheibe(k, GOLD, (0, .16, .083), .016)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=D, auf=T, haut=HELL, hand=WEISS, schiene=None, beide=lambda k, s: epaulette(k, s, T))
def rep(k):
    """Skijäger: weißer Anorak, Norwegermütze, Ski auf dem Rücken, Repetierbüchse"""
    W = 0xe6e9ec; feldmantel(k, W, .1, GOLD, T, LED2); patronengurt(k, 1); stiefelbeine(k, 0x6c7a86, LED2, T); halstuch(k, T); kopf(k, HELL, None, 'voll', haare=False)
    for s in (1, -1): rohr(k, 0xc08a4a, [(s * .07, .1, -.15, .024, .008), (s * .0, .5, -.16, .024, .008), (-s * .06, .76, -.15, .022, .008), (-s * .075, .83, -.1, .006, .006)], 6, 2, up=(0, 0, 1))
    with im_kopf(k): haube(k, [T, T, WEISS, T, T], [(.088, .1), (.093, .112), (.091, .135), (.084, .155), (.05, .19), (0, .2)], .05); kugel(k, WEISS, (0, .212, 0), .026, 9)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HOLZ), None, c=W, auf=T, haut=HELL, hand=LED, schiene=None)
def cuir(k):
    pferd(k, 0xdcc49a, 0xf0e4cc); decke(k, T, GOLD, .23, 0, .11, -.24); brustgurt(k, LED2, GOLD); holster(k); sattel(k)
    reiter_(k, 'zuegel', lambda k, H: schwert(k, H, .48, 'gerade', an=.55), None, lambda k: (uniformrock(k, KRAPP, T, GOLD, None, schoesse=False, revers=False), kuerass(k, STAHL, GOLD, False), schaerpe(k, T)), lambda k: (kopf(k, HELL, None, 'voll', haare=False), nasenhelm(k, STAHL, GOLD, False, False, .2), busch_(k, T, .2, 1.)), WEISS, 0x2c2830, c=KRAPP, auf=T, haut=HELL, hand=WEISS, schiene=None, beide=lambda k, s: epaulette(k, s, GOLD))
def elit(k): kettenhemd(k, KETTE, .1, T); lamellen(k, STAHL, GOLD); umhang(k, T, .36); beine(k, KETTE, LED2, STAHL, STAHL); kopf(k, HAUT, None, 'voll', haare=False); huegelhelm(k, STAHL, GOLD); arme(k, 'steht', lambda k, H: axt(k, H, .48, 'breit', an=.5), lambda k, H: rund(k, H, .175, 'wirbel', zeichen=lambda k: zpl(k, KNOTEN, GOLD, .7), rand=GOLD), c=KETTE, auf=GOLD, schiene=STAHL, beide=lambda k, s: schulterfell(k, s, FELL_GRAU))
def stafnbui(k):
    """Steht am Steven: nackte Arme, Brust mit Fell, in jeder Hand ein Wurfspeer"""
    kittel(k, T, GOLD); lederpanzer(k, LED, M_KUPFER); riemen(k, 1, WEISS); pluderhose(k, WOLLE, LED2, False, .95); kopf(k, HELL, None, 'voll', haare=False); haar(k, 'zopf', band=T); [stange(k, (-.06 + i * .03, .42, -.15), 'nadel', .42, .24, band=T, lehn=-.1 + .05 * i) for i in range(2)]; w = lambda k, H: stange(k, H, 'widerhaken', .62, .3, band=T, lehn=.95); arme(k, 'steht', w, w, c=HELL, haut=HELL, schiene=GOLD, beide=lambda k, s: schulterfell(k, s, FELL_BRAUN))
def waraeger(k):
    """Zurück aus Miklagard: goldene Schuppen, Seidenumhang, Dänenaxt, Spangenhelm mit Rossschweif"""
    hemdrock(k, KRAPP, GOLD); schuppen(k, M_GOLD, M_BRONZE, .262, .5, q(5, 3)); streifen(k, LED, GOLD); schulterkragen(k, T, .15, .42, 0, GOLD); umhang(k, T, .37, kragen=False, off=.02); pluderhose(k, 0x3f5a86, M_GOLD, False, 1.); kopf(k, HAUT, None, 'voll', haare=False); spitzkappe(k, STAHL, GOLD, None, KETTE, T, .26); schild(k, (0, .36, -.17), 'rund', (.15, .15), PI, 0, muster('kreuz', T, WEISS), STAHL2, .03); arme(k, 'steht', lambda k, H: axt(k, H, .62, 'breit', an=.38, s=1.25, tief=.22), None, c=KETTE, auf=GOLD, schiene=GOLD, beide=lambda k, s: schulterband(k, s, M_GOLD))
def langschiff(k):
    """Drachenschiff: Klinkerrumpf, hohe Steven mit Drachenkopf und Schweif, Schildreihe, gestreiftes Rahsegel mit Rabe"""
    N, L, H3 = q(16, 8), 2.05, 0x8a5530; B = lambda u: .47 * (1 - .97 * abs(u) ** 2.7); O = lambda u: .4 + .52 * abs(u) ** 4.2; U = lambda u: -.33 + .3 * abs(u) ** 3; M = 4
    def ring(u, a=0.): return [(s * (B(u) - a) * (.16 + .84 * (j / M) ** .55) if j else 0, U(u) + a + (O(u) - U(u) - a) * (j / M), u * L) for s, J in ((-1, range(M, 0, -1)), (1, range(0, M + 1))) for j in J]
    R = [ring(-1 + 2 * i / N) for i in range(N + 1)]; n = len(R[0]); F, C = [], []
    for i in range(N):
        for j in range(n - 1): a = i * n + j; lage = M - 1 - min(j, n - 2 - j); F.append((a, a + n, a + n + 1, a + 1)); C.append(tint((0xa86a3c, 0x8a5530, 0x9a6036, 0x7a4828)[lage], 1 + .08 * (i % 2)))
    faces(k, [p for r in R for p in r], F, C); I = [ring(-1 + 2 * i / N, .035) for i in range(N + 1)]; faces(k, [p for r in I for p in r], [f[::-1] for f in F], [tint(0x9a6a42, .8)] * len(F))
    for s in (1, -1): rohr(k, 0x6a4026, [(s * B(u) * 1.01, O(u) + .005, u * L, .03, .03) for u in [-1 + 2 * i / q(12, 8) for i in range(q(12, 8) + 1)]], q(7, 4), 1, up=(0, 1, 0)); gitter(k, [[(s * (B(u) + .012), O(u) - y, u * L) for u in [-.86 + 1.72 * i / 10 for i in range(11)]] for y in (.04, .13)], lambda j, i: (T, 1.), False, (s, 0, 0))
    faces(k, [(x * w, .06, z) for z, w in ((-1.5, .24), (-.8, .4), (0, .43), (.8, .4), (1.5, .24)) for x in (-1, 1)], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(4)], [rgb(0xc08a4c), rgb(0xb07c42)] * 2); [platte(k, 0x7a4828, [(-.42, -.035), (.42, -.035), (.42, .035), (-.42, .035)], .03, (0, .2, z), (-PI / 2, 0, 0)) for z in (-1.1, -.65, .55, 1.0)]
    with wichtig(k):      # Steven, Drachenkopf, Schweif
        rohr(k, H3, [(0, -.05, 1.9, .05, .07), (0, .5, 2.06, .05, .075), (0, .95, 2.1, .045, .07), (0, 1.25, 2.08, .05, .075), (0, 1.38, 2.14, .06, .08), (0, 1.36, 2.28, .05, .055), (0, 1.33, 2.4, .035, .035)], q(10, 6), q(3, 1), up=(0, 0, 1)); rohr(k, H3, [(0, 1.29, 2.16, .03, .03), (0, 1.25, 2.34, .022, .018)], 6, 1); [kugel(k, M_GOLD, (s * .052, 1.41, 2.18), .022, 8) for s in (1, -1)]; [rohr(k, M_GOLD, [(s * .03, 1.44, 2.1, .016, .016), (s * .05, 1.54, 1.98, .004, .004)], 5, 1) for s in (1, -1)]; platte(k, ROT, [(-.015, 0), (.015, 0), (.02, .1), (0, .07), (-.02, .1)], .008, (0, 1.29, 2.3), (1.3, 0, 0))
        [platte(k, M_GOLD, [(0, -.05), (.1, .03), (0, .05)], .02, (0, y, z), (0, PI / 2, 0)) for y, z in ((1.28, 2.02), (1.1, 2.03), (.92, 2.03))]; rohr(k, H3, [(0, -.05, -1.9, .05, .07), (0, .5, -2.05, .045, .07), (0, .95, -2.16, .04, .06), (0, 1.15, -2.1, .035, .045), (0, 1.16, -1.98, .03, .03), (0, 1.07, -1.95, .01, .01)], q(9, 5), q(3, 1), up=(0, 0, 1)); [dreh(k, M_GOLD, [(.06, -.012), (.068, 0), (.06, .012)], q(10, 6), p=(0, y, z), s=(1, 1, 1.35)) for y, z in ((.62, 2.07), (.62, -2.08), (.84, 2.09))]
    for s in (1, -1):
        for i in range(q(8, 6)):
            z = -1.28 + 2.56 * i / q(7, 5); u = z / L
            with k.at((s * (B(u) + .045), .37, z), s * PI / 2, 1, -.1), wichtig(k):
                r = .155; m = q(16, 8); A = [(math.sin(j / m * TAU) * r, math.cos(j / m * TAU) * r) for j in range(m)]; art = (i + (s > 0)) % 2
                for c in (T, WEISS):
                    f = [(m, (j + 1) % m, j) for j in range(m) if (c == WEISS) == bool(art and (j * 4 // m) % 2)]; f and gitterlos(k, A, f, c)
                q(1, 0) and dreh(k, STAHL2, [(r * .94, .0), (r * 1.05, .006), (r * .94, .022)], m, r=(PI / 2, 0, 0)); dreh(k, STAHL, [(.05, .025), (0, .07)] if not q(1, 0) else [(.045, .03), (.036, .055), (0, .07)], q(10, 5), r=(PI / 2, 0, 0))
    with k.part('mast', (0, .27, .1)):
        rohr(k, 0xb07a42, [(0, .0, .1, .05, .05), (0, 1.3, .1, .042, .042), (0, 2.42, .1, .026, .026)], q(9, 6), 1); dreh(k, GOLD, [(.03, 2.4), (.05, 2.43), (.02, 2.48), (0, 2.55)], 8, p=(0, 0, .1)); rohr(k, 0x9a6636, [(-1.12, 2.02, .14, .022, .022), (0, 2.04, .14, .034, .034), (1.12, 2.02, .14, .022, .022)], 7, 1, up=(0, 1, 0)); nu, nv = q(18, 9), q(8, 4); P = lambda u, v, o=0.: ((u - .5) * 2.1 * (1 - .04 * v), 2.0 - 1.22 * v, .17 + o + .24 * math.sin(v * PI * .85) * (1 - (2 * u - 1) ** 2 * .45))
        for o, d in ((0., 1), (-.012, -1)): gitter(k, [[P(i / nu, j / nv, o) for i in range(nu + 1)] for j in range(nv + 1)], lambda j, i: (T if (i * 9 // nu) % 2 == 0 else WEISS, 1.06 - .1 * j / nv), False, (0, 0, d))
        for s, ry in ((1, 0), (-1, PI)):
            with k.at((0, 1.45, .17 + .25 + s * .02), ry), wichtig(k): platte(k, 0x2a2528, [(x * 3. * s, y * 3.) for x, y in RABE][::s], .012)
        [strang(k, 0xcdb684, [(0, 2.3, .1), (s * .42, .42, z)], .008, 4) for s in (1, -1) for z in q((-.75, .0), (-.4,))]; strang(k, 0xcdb684, [(0, 2.35, .1), (0, .95, 2.05)], .008, 4); strang(k, 0xcdb684, [(0, 2.35, .1), (0, .98, -2.1)], .008, 4); q(1, 0) and [strang(k, 0xcdb684, [(s * 1.0, .8, .2), (s * .4, .45, -.9)], .007, 4) for s in (1, -1)]; tuch(k, T, lambda u, v: (-.02 - .34 * u, 2.47 - .12 * v * (1 - .7 * u) - .03 * u, .1 - .04 * math.sin(u * 7) * u), 6, 2)
    for s, n_ in ((1, 'oarL'), (-1, 'oarR')):
        with k.part(n_, (s * .44, .3, 0)): [(rohr(k, 0xc08a4c, [(-s * .08, .2, z, .016, .016), (s * 1.12, -.16, z, .014, .014)], q(5, 3), 1), platte(k, 0xc08a4c, [(-.045, -.13), (.045, -.13), (.035, .1), (-.035, .1)], .014, (s * 1.14, -.2, z), (0, 0, s * 1.0))) for z in (-1.0, -.5, 0., .5, 1.0)]
    rohr(k, 0x9a6636, [(.4, .62, -1.72, .02, .02), (.5, .1, -1.72, .03, .02), (.52, -.3, -1.72, .07, .016)], 6, 1, up=(0, 0, 1)); q(1, 0) and [(kugel(k, LED, (x, .14, z), (.1, .09, .1), 9), ) for x, z in ((-.2, -1.35), (.15, -1.4), (.18, 1.3))]
def gitterlos(k, A, f, c): c == T and faces(k, [(x, y, .0) for x, y in A], [tuple(range(len(A)))], [rgb(HOLZ2)]); faces(k, [(x, y, .01) for x, y in A] + [(0, 0, .035)], f, [rgb(tint(c, 1. if j % 2 else .94)) for j in range(len(f))], mt(c))
FIG = volk(u_worker_f14=worker0, u_worker_f14_1=worker1, u_spear_f14=spear0, u_spear_f14_1=spear1, u_sword_v14=huskarl, u_archer_f14=archer0, u_archer_f14_1=archer1, u_xbow_f14=xbow, u_scout_f14=scout, u_rider_f14=rider0, u_rider_f14_1=rider1, u_knight_f14=knight, u_healer_f14=healer, u_banner_f14=bannerm, u_gunner_f14=gunner, u_musk_v14=karoliner, u_skirm_f14=skirm, u_gren_v14=grenadier_, u_drag_f14=drag, u_keg_f14=keg, u_guard_v14=guard, u_rep_f14=rep, u_cuir_f14=cuir, u_elit_v14=elit, u_sp14a_v14=stafnbui, u_sp14b_v14=waraeger, u_f14=langschiff)
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 6, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(14, FIG)
