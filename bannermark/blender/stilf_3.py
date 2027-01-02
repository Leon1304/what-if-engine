# Neuer Bildstil: Truppen von Glutmoor (Volk 3). Schmiede und Feuerwerker: krumme Spitzhüte wie ihre Dächer, Kupferbrillen mit glühenden Gläsern, lange Schürzen, genietete Kupferplatten, Glutkiepen auf dem Rücken
#   Blender -b --factory-startup --python bannermark/blender/stilf_3.py      danach: node bannermark/tools/pack.mjs st3 sh3      Ansehen: … -- bild.png [fern] [musk …]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
S.GOLD = M_KUPFER; S.GRENZE[False] = (1680, 2420)
RUSS, RUSS2, MOOS, ASCHE, LEDER_, BLAUST = 0x3c3634, 0x57504c, 0x6f7a44, 0x9a928a, 0x7a4f30, 0x6a7482
def krummhut(k, c=T, band=M_KUPFER, h=1., krempe=.128, ri=-1):
    """Krummer Spitzhut mit schmaler Krempe, Zipfel nach hinten, Kupferband"""
    m = mt(c)
    with im_kopf(k), wichtig(k):
        haube(k, c, [(krempe, .112), (krempe * .97, .124), (.092, .134), (.086, .15)], .02); rohr(k, c, [(0, .135, 0, .089, .091), (0, .18, -.002, .074, .076), (0, .18 + .055 * h, -.014, .054, .055), (0, .18 + .11 * h, -.045, .034, .034), (0, .18 + .125 * h, -.09, .018, .018), (0, .18 + .09 * h, -.13, .004, .004)], q(14, 8), q(3, 1), m, (.84, 1.12), up=(0, 0, 1)); rohr(k, band, [(math.sin(a) * .089, .146, math.cos(a) * .092, .01, .007) for a in [i / q(16, 8) * TAU for i in range(q(16, 8) + 1)]], 6, 1, up=(0, 1, 0), ends=(False, False))
        kugel(k, GLUT, (0, .18 + .065 * h, -.132), (.018, .02, .018), q(9, 6), 'g')
def brille(k, hoch=False, c=M_KUPFER):
    """Schutzbrille mit glühenden Gläsern, auf der Nase oder in die Stirn geschoben"""
    y = .137 if hoch else .098
    with im_kopf(k), wichtig(k):
        for s in (1, -1): dreh(k, [c, tint(c, .7)], [(.03, -.014), (.033, .012), (.024, .016)], q(14, 8), p=(s * .035, y, .083), r=(PI / 2 - (.25 if hoch else 0), 0, 0), s=(1, 1, 1)); dreh(k, GLUT, [(.024, .012), (0, .019)], q(12, 7), 'g', p=(s * .035, y, .083), r=(PI / 2 - (.25 if hoch else 0), 0, 0))
        reifband(k, LED2, y, .0855, .012)
def schmiedeschuerze(k, c=LEDER_, l=.1, lang=True):
    """Lange Lederschürze mit Latz und Kupfernieten"""
    tuch(k, c, lambda u, v: ((u - .5) * (.13 + .1 * min(1, v * 1.6)), .475 - (.475 - l) * v, vorn_z(max(.262, .475 - (.475 - l) * v), 1.15) * (1 - .28 * abs(u - .5) ** 2 * 4) + .012 + .04 * max(0, v - .55)), 6, 7); [strang(k, LED2, [(s * .06, .47, .085), (s * .075, .525, .03), (s * .05, .52, -.07)], .009) for s in (1, -1)]; [knopf(k, M_KUPFER, (s * .052, .455, vorn_z(.455, 1.15) + .014), .011) for s in (1, -1)]
def kesselpanzer(k, c=M_KUPFER, naht=RUSS, latz=T):
    """Brustpanzer aus genieteten Kupferplatten"""
    kuerass(k, c, naht, True); [[knopf(k, tint(c, 1.25), (x, y, vorn_z(y, 1.17) + .002 - abs(x) * .2), .008) for x in (-.07, -.035, .035, .07)] for y in q((.33, .46), (.46,))]; latz is not None and tuch(k, latz, lambda u, v: ((u - .5) * .1, .275 - .14 * v, .132 + .01 * v), 2, 3)
def kesselhelm(k, c=M_KUPFER, schlot=True, kamm=None):
    """Geschlossener Kupferhelm mit glühendem Sehschlitz und kleinem Schlot"""
    with im_kopf(k), wichtig(k):
        haube(k, [c, c, tint(c, .8), c, tint(c, 1.1), c], [(.098, -.01), (.101, .06), (.103, .075), (.1, .13), (.082, .175), (.045, .2), (0, .206)], .02, ab=0., s=(1, 1, 1.06)); platte(k, RUSS, [(-.07, -.019), (.07, -.019), (.064, .021), (-.064, .021)], .012, (0, .097, .098), wolb=.0); platte(k, GLUT, [(-.052, -.009), (.052, -.009), (.048, .009), (-.048, .009)], .006, (0, .098, .109), m='g'); [platte(k, RUSS, [(-.006, -.025), (.006, -.025), (.006, .025), (-.006, .025)], .006, (x, .03, .103)) for x in (-.03, 0, .03)]
        if schlot: dreh(k, [RUSS2, c, RUSS, RUSS], [(.024, .18), (.022, .262), (.03, .268), (.03, .282), (.012, .282)], q(10, 6), p=(.04, 0, -.045)); kugel(k, GLUT, (.04, .283, -.045), (.016, .012, .016), 7, 'g')
        if kamm is not None: rohr(k, kamm, [(0, .15, .09, .012, .012), (0, .215, .04, .014, .03), (0, .235, -.03, .014, .036), (0, .18, -.1, .014, .03), (0, .1, -.125, .01, .01)], 8, q(3, 1), mt(kamm), up=(1, 0, 0))
def glutkiepe(k, c=LEDER_):
    """Kupferkorb mit glühenden Kohlen auf dem Rücken"""
    with k.at((0, .31, -.165)), wichtig(k): dreh(k, [RUSS, M_KUPFER, M_KUPFER, RUSS], [(.05, 0), (.06, .03), (.078, .15), (.083, .165), (.07, .165)], q(12, 7), p=(0, 0, 0)); [kugel(k, GLUT if i % 2 else 0xff7a2a, (math.sin(i * 1.7) * .038, .168, math.cos(i * 1.7) * .038), (.03, .026, .03), q(8, 5), 'g') for i in range(4)]
def zange(k):
    """Schmiedezange am Gürtel"""
    [strang(k, BLAUST, [(-.125, .3, .05 + s * .012), (-.135, .22, .055 - s * .012), (-.13, .15, .055 + s * .016)], .007) for s in (1, -1)]
def hammer(k, H, L=.5, s=1.3, c=BLAUST, kopf_c=None):
    """Großer Schmiedehammer mit glühender Bahn"""
    with wichtig(k): keule(k, H, L, 'hammer', c, HOLZ, .5, .16)
def stiefel_(k, hose=RUSS2): beine(k, hose, LED2, M_KUPFER)
def essenschild(k, H, g=(.14, .17), reiten=False): schild(k, (-.045 if not reiten else -.1, H[1], H[2] + (.05 if not reiten else 0)), 'wappen', g, -.4 if not reiten else -1.05, -.1 if not reiten else 0, muster('sparren', T, ASCHE), M_KUPFER, .035, M_KUPFER)
SF = dict(c=RUSS2, auf=T)
def kittel(k, c=T, saum=RUSS, l=.13): hemd(k, c, 1.07, 1.09); schoss(k, c, l, .143, .29, 8, .05, saum); guertel(k, LED2)
# ---------- Fußvolk ----------
def hammerschmied(k): kittel(k, T, RUSS); schmiedeschuerze(k); stiefel_(k); zange(k); kopf(k, HAUT2, 0x3a2a20, 'voll'); haar(k, 'glatze', 0x3a2a20); brille(k, True); arme(k, 'steht', lambda k, H: hammer(k, H, .5), None, c=HAUT2, haut=HAUT2, hand=LED2, schiene=M_KUPFER, w=1.12, beide=lambda k, s: schulter(k, s, M_KUPFER, RUSS))
def speer0(k): kittel(k, RUSS2, T); riemen(k, 1); stiefel_(k, MOOS); schulterkragen(k, T, .15, .42, 6, M_KUPFER); kopf(k, HAUT, 0xb5562a, 'voll'); krummhut(k); arme(k, 'steht', lambda k, H: stange(k, H, 'gabel', 1.0, band=T), lambda k, H: essenschild(k, H, (.12, .15)), **SF)
def speer1(k): kittel(k, T, RUSS); kesselpanzer(k); stiefel_(k); kopf(k, HAUT, 0xb5562a, 'voll', haare=False); kesselhelm(k, M_KUPFER, True); arme(k, 'steht', lambda k, H: stange(k, H, 'partisane', 1.08, band=T), lambda k, H: essenschild(k, H), beide=lambda k, s: schulter(k, s, M_KUPFER, RUSS), **SF)
def bogen0(k): kittel(k, MOOS, T, .15); riemen(k, 1); koecher(k); stiefel_(k); kopf(k, HAUT_OLIV, 0x2c2422, None); haar(k, 'zopf', 0x2c2422); krummhut(k); arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .31, RUSS, M_KUPFER), c=MOOS, auf=T, haut=HAUT_OLIV)
def bogen1(k): kittel(k, T, RUSS, .15); lederpanzer(k, RUSS2, M_KUPFER, True); koecher(k); stiefel_(k); kopf(k, HAUT_OLIV, 0x2c2422, 'schnurr'); krummhut(k, T, M_KUPFER, 1.2); brille(k); arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .35, T, M_KUPFER), c=RUSS2, auf=M_KUPFER, haut=HAUT_OLIV)
def stahlbogner(k): robe(k, RUSS2, T, .06, guertel_=LED2); schulterkragen(k, T, .155, .41, 6, M_KUPFER); tasche(k, 1); zange(k); stiefel_(k); kopf(k, HAUT, 0xd9a552, 'schnurr', haare=False); eisenhut(k, 0, BLAUST); brille(k); arme(k, 'armbrust', armbrust, None, **SF)
def glutwerfer(k):      # f3: wirft Glutkrüge, trägt den Kohlenkorb
    kittel(k, T, RUSS, .1); schmiedeschuerze(k, RUSS2, .1); glutkiepe(k); riemen(k, 1, LED2); riemen(k, -1, LED2); stiefel_(k); kopf(k, HAUT2, 0x3a2a20, 'voll'); krummhut(k, T, M_KUPFER, 1.0, .135); brille(k)
    def t(k, H): topf(k, H, RUSS, GLUT, .062); flamme(k, (H[0], H[1] + .07, H[2]), 1.25)
    arme(k, 'wurf', t, None, c=T, auf=RUSS, hand=LED2, schiene=M_KUPFER)
def arbeiter(k): kittel(k, RUSS2, T); schmiedeschuerze(k, T, .13); barfuss(k, HAUT2, RUSS2, schuh=LED2); kopf(k, HAUT2, 0x3a2a20, 'voll'); krummhut(k, MOOS, T, .58); arme(k, 'haengt', None, None, c=RUSS2, auf=T, haut=HAUT2)
def arbeiterin(k): robe(k, MOOS, T, .04, None, None, .15); schmiedeschuerze(k, T, .12); stiefelbeine(k, RUSS2, LED2); kopf(k, HAUT, 0xb5562a, None); haar(k, 'zopf', 0xb5562a, T); brille(k, True); arme(k, 'haengt', None, None, c=MOOS, auf=T)
def banner_(k):
    kittel(k, T, RUSS, .1); kesselpanzer(k); umhang(k, T, .34, kragen=False, off=.02); stiefel_(k); kopf(k, HAUT, 0x3a2a20, 'voll', haare=False); kesselhelm(k, M_KUPFER, False, T)
    def spitze(k): dreh(k, [RUSS, M_KUPFER, M_KUPFER], [(.02, -.02), (.05, .03), (.075, .09), (.06, .09)], q(12, 7)); flamme(k, (0, .1, 0), 1.7)
    def zei(k): flamme(k, (0, -.09, .012), 2.1)
    arme(k, 'steht', lambda k, H: banner(k, H, 'zungen', .44, .48, zei, spitze, c2=RUSS), lambda k, H: horn(k, H, M_KUPFER), **SF)
def glutschuetze(k): mantelkleid(k, T, M_KUPFER, .05, weste=RUSS2, guertel_=LED2); patronengurt(k, 1); tasche(k, -1); stiefel_(k); kopf(k, HAUT, 0xb5562a, 'voll'); krummhut(k, RUSS, T, 1.1); brille(k); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ2, M_KUPFER, bajonett=True), None, c=T, auf=RUSS)
def plaenkler(k): robe(k, MOOS, T, .08, guertel_=LED2); patronengurt(k, -1); pulverhorn(k); stiefel_(k); kopf(k, HAUT_OLIV, 0x2c2422, None, haare=False); kapuze(k, T, True); brille(k); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'buechse', HOLZ), None, c=MOOS, auf=T, haut=HAUT_OLIV)
def sprengmeister(k): kittel(k, T, RUSS, .13); schmiedeschuerze(k, LEDER_, .14); riemen(k, 1); tasche(k, 1); stiefel_(k); [rohr(k, 0xb5412c, [(-.115, .24, .03 + i * .026, .012, .012), (-.115, .33, .03 + i * .026, .012, .012)], 7, 1) for i in range(3)]; kopf(k, HAUT, 0xe0b45a, 'schnurr'); haar(k, 'kraus', 0xe0b45a); brille(k, True); arme(k, 'wurf', lambda k, H: (granate(k, H, .042, RUSS), flamme(k, (H[0], H[1] + .06, H[2]), .5)), None, c=T, auf=RUSS, hand=LED2)
def hakenbuechse(k): kittel(k, RUSS2, T, .14); lederpanzer(k, LEDER_, LED2, True); riemen(k, -1); stiefel_(k, MOOS); kopf(k, HAUT2, 0x3a2a20, 'voll', haare=False); eisenhut(k, 0, M_KUPFER); schaerpe(k, T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'donner', HOLZ2, M_KUPFER), None, c=T, auf=RUSS, haut=HAUT2)
def heiler(k): robe(k, ASCHE, T, .0, None, T, .158); schulterkragen(k, T, .15, .41, 6, M_KUPFER); stiefelbeine(k, RUSS2, LED2); heilertasche(k); kopf(k, HAUT, 0xf0ece2, 'voll'); krummhut(k, T, M_KUPFER, 1.35, .14); arme(k, 'locker', heilstab, korb, c=ASCHE, auf=T)
def fass_(k): kittel(k, RUSS2, T); schmiedeschuerze(k, LEDER_, .14); stiefel_(k); kopf(k, HAUT2, 0x3a2a20, 'voll'); haar(k, 'glatze', 0x3a2a20); brille(k); arme(k, 'fass', None, None, c=T, auf=RUSS, haut=HAUT2, hand=LED2); pulverfass(k, c=0x6a4a34, reif_=M_KUPFER)
def essenwaechter(k): kittel(k, T, RUSS, .1); kesselpanzer(k); stiefel_(k); glutkiepe(k); kopf(k, HAUT, 0x3a2a20, None, haare=False); kesselhelm(k, M_KUPFER, True, T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ2, M_KUPFER, bajonett=True), None, c=T, auf=M_KUPFER, hand=LED2, schiene=M_KUPFER, beide=lambda k, s: schulter(k, s, M_KUPFER, T))
def repetier(k): feldmantel(k, RUSS2, .05, M_KUPFER, T, LED2); patronengurt(k, 1); patronengurt(k, -1); stiefelbeine(k, RUSS, LED2); kopf(k, HAUT_OLIV, 0x2c2422, 'schnurr'); krummhut(k, T, M_KUPFER, .9); brille(k, False); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HOLZ), None, **SF)
def feldschmied(k):
    kittel(k, T, RUSS); schmiedeschuerze(k, LEDER_, .1); stiefel_(k); glutkiepe(k); kopf(k, HAUT2, 0xb5562a, 'voll'); haar(k, 'kamm', 0xb5562a); brille(k, True)
    with k.at((.33, 0, .1), .25), wichtig(k): dreh(k, [HOLZ2, HOLZ], [(.085, 0), (.08, .13), (0, .13)], q(10, 6)); rohr(k, BLAUST, [(0, .13, 0, .06, .05), (0, .165, 0, .035, .03), (0, .2, 0, .05, .045), (0, .225, 0, .052, .05)], q(9, 6), 1, up=(0, 0, 1)); rohr(k, BLAUST, [(0, .215, -.09, .035, .022), (0, .215, .05, .035, .022), (0, .222, .15, .006, .006)], 8, 1); platte(k, GLUT, [(-.014, -.05), (.014, -.05), (.014, .06), (-.014, .06)], .014, (.01, .243, .0), (-PI / 2, 0, 0), m='g')
    def za(k, H):
        with wichtig(k): [strang(k, BLAUST, [(H[0] + s * .012, H[1] - .05, H[2] - .03), (H[0] - s * .006, H[1] + .03, H[2] + .05), (H[0] + s * .014, H[1] + .06, H[2] + .14), (H[0], H[1] + .07, H[2] + .18)], .009) for s in (1, -1)]; kugel(k, GLUT, (H[0], H[1] + .075, H[2] + .19), (.022, .018, .035), 7, 'g')
    arme(k, 'steht', lambda k, H: hammer(k, H, .34), za, c=HAUT2, haut=HAUT2, hand=LED2, schiene=M_KUPFER, w=1.1)
def glutlanzer(k):
    kittel(k, T, RUSS, .1); kesselpanzer(k, M_KUPFER, RUSS, None); glutkiepe(k); stiefel_(k); kopf(k, HAUT, 0x3a2a20, 'voll', haare=False); eisenhut(k, 0, M_KUPFER); brille(k)
    def lanze(k, H):
        stange(k, H, 'nadel', 1.1, .3, band=None)
        with k.at(H, 0, 1, .1), wichtig(k): rohr(k, M_KUPFER, [(0, .4, .022, .03, .03), (0, .66, .022, .034, .034), (0, .7, .022, .045, .045), (0, .715, .022, .03, .03)], q(10, 6), 1, up=(0, 0, 1)); [rohr(k, RUSS, [(0, y, .012, .04, .04), (0, y + .02, .012, .04, .04)], 8, 1, up=(0, 0, 1)) for y in (.45, .58)]; flamme(k, (0, .74, .022), 1.5)
    arme(k, 'steht', lanze, None, c=T, auf=RUSS, hand=LED2, schiene=M_KUPFER)
# ---------- Reiter ----------
def ross(k, c, c2=0x1c1614, panzer=False, saum=M_KUPFER, l=.22, za=4):
    pferd(k, c, c2); (panzerdecke(k, M_KUPFER, RUSS), rossstirn(k, M_KUPFER)) if panzer else decke(k, T, saum, l, za); brustgurt(k, LED2, M_KUPFER); sattel(k)
def reiter_(k, haut, hf, waffe, links, kopf_, koerper_, haltung='reiter', bart='voll', hose=RUSS2, **kw):
    reitbeine(k, hose, LED2)
    with sitz(k): koerper_(k); kopf(k, haut, hf, bart, haare=False); kopf_(k)
    arme_reiter(k, haltung, waffe, links, haut=haut, **{**SF, **kw})
def ritter(k): ross(k, 0x2e2826, panzer=True); reiter_(k, HAUT, 0x3a2a20, lambda k, H: stange(k, H, 'partisane', 1.12, .3, band=T), lambda k, H: essenschild(k, H, (.12, .15), True), lambda k: kesselhelm(k, M_KUPFER, True, T), lambda k: (hemd(k, T), kesselpanzer(k, M_KUPFER, RUSS, None), umhang(k, T, .32, kragen=False, off=.02)), beide=lambda k, s: schulter(k, s, M_KUPFER, RUSS), schiene=M_KUPFER)
def reiter0(k): ross(k, 0x6a4a34); reiter_(k, HAUT, 0xb5562a, lambda k, H: stange(k, H, 'gabel', .98, band=T), lambda k, H: essenschild(k, H, (.1, .13), True), lambda k: krummhut(k), lambda k: (hemd(k, RUSS2), riemen(k, 1), schaerpe(k, T)))
def reiter1(k): ross(k, 0x3a302c, l=.25); reiter_(k, HAUT, 0xb5562a, lambda k, H: stange(k, H, 'partisane', 1.04, band=T), lambda k, H: essenschild(k, H, (.115, .145), True), lambda k: (krummhut(k, T, M_KUPFER, 1.2), brille(k)), lambda k: (hemd(k, T), lederpanzer(k, RUSS2, M_KUPFER, True)))
def spaeher(k): ross(k, 0x8a6a4c, 0x3a2a20, l=.16, za=0); satteltaschen(k); reiter_(k, HAUT_OLIV, 0x2c2422, lambda k, H: horn(k, H, M_KUPFER, s=1.2), None, lambda k: (kapuze(k, T, False), brille(k)), lambda k: (hemd(k, MOOS), umhang(k, T, .32, kragen=False, off=.02)), 'zuegel', None, c=MOOS)
def dragoner3(k): ross(k, 0x4a3a32, l=.2, za=3); satteltaschen(k); reiter_(k, HAUT2, 0x3a2a20, lambda k, H: gewehr(k, H, 'donner', HOLZ2, M_KUPFER, L=.5), None, lambda k: (krummhut(k, RUSS, T), brille(k)), lambda k: (hemd(k, T), patronengurt(k, 1)), 'gewehr', 'schnurr', c=T, auf=RUSS)
def kupferreiter(k): ross(k, 0x7a5038, 0x2c1c14, l=.25); holster(k); reiter_(k, HAUT, 0xe0b45a, lambda k, H: schwert(k, H, .48, 'hauer', an=.5), None, lambda k: kesselhelm(k, M_KUPFER, False, T), lambda k: (hemd(k, T), kesselpanzer(k, M_KUPFER, RUSS, None)), 'zuegel', 'schnurr', beide=lambda k, s: schulter(k, s, M_KUPFER, RUSS), schiene=M_KUPFER)
FIG = volk(u_sword_v3=hammerschmied, u_spear_f3=speer0, u_spear_f3_1=speer1, u_archer_f3=bogen0, u_archer_f3_1=bogen1, u_xbow_f3=stahlbogner, u_f3=glutwerfer, u_worker_f3=arbeiter, u_worker_f3_1=arbeiterin, u_banner_f3=banner_, u_musk_f3=glutschuetze, u_skirm_f3=plaenkler, u_gren_v3=sprengmeister, u_gunner_v3=hakenbuechse, u_healer_f3=heiler, u_keg_f3=fass_, u_guard_v3=essenwaechter, u_rep_f3=repetier, u_sp3a_v3=feldschmied, u_sp3b_v3=glutlanzer,
    u_knight_f3=ritter, u_rider_f3=reiter0, u_rider_f3_1=reiter1, u_scout_f3=spaeher, u_drag_f3=dragoner3, u_cuir_f3=kupferreiter)
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 4, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(3, FIG)
