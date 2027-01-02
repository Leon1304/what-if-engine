# Neuer Bildstil, Truppen der Angelsachsen (Volk 58): Kittel mit gewebten Borten, lange Schnurrbärte, Umhänge mit Scheibenfibel, kegelige Spangenhelme, vergoldete Maskenhelme, gewölbte Rundschilde mit Eberzeichen, Dänenaxt; spät Milizröcke mit Strohhut und Gardisten mit Maskenhelm
#   Ansehen: Blender -b --factory-startup --python bannermark/blender/stilf_58.py -- bild.png [fern] [musk …]
#   Bauen:   Blender -b --factory-startup --python bannermark/blender/stilf_58.py      danach: node bannermark/tools/pack.mjs st58 sh58
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
from stilf_14 import zpl, rund, reiter_, kittel, wickel
S.GOLD = M_GOLD
LEINW, WAID, KRAPP, MOOS, HELL, OCKER, STROHH = 0xeadfc0, 0x3f5f86, 0xa63a30, 0x6c7a3e, 0xf0d0b0, 0xd2963c, 0xe0c070
EBER = [(-.15, .0), (-.13, .06), (-.06, .09), (.02, .1), (.07, .07), (.1, .075), (.105, .04), (.16, .0), (.15, -.03), (.09, -.03), (.06, -.05), (.06, -.1), (.03, -.1), (.02, -.05), (-.06, -.04), (-.07, -.1), (-.1, -.1), (-.1, -.03)]
eber = lambda c=GOLD, s=1.: lambda k: zpl(k, EBER, c, s)
def fibel(k, s=1, c=GOLD): q(1, 0) and (scheibe(k, c, (s * .075, .455, .1), .026, .014, -.1), scheibe(k, KRAPP, (s * .075, .455, .113), .012, .006, -.1))
def mantel(k, c=T, l=.33): umhang(k, c, l, kragen=False, off=.01); rohr(k, c, [(0, .455, -.005, .142, .115), (0, .485, 0, .125, .1), (0, .505, 0, .09, .078)], q(18, 9), 1, mt(c), (.75, 1.1)); fibel(k)
def maskenhelm(k, c=STAHL, z=None, kamm=T):
    """Helm von Sutton Hoo: Haube mit Kamm, Maske mit vergoldeten Brauen, Nase und Schnurrbart"""
    z = z or GOLD
    with im_kopf(k), wichtig(k):
        haube(k, [z, c, c, c, c], [(.088, .104), (.091, .12), (.086, .15), (.06, .18), (.025, .194), (0, .196)], .03); rohr(k, c, [(0, .0, .03, .038, .04), (0, .03, .026, .064, .064), (0, .07, .022, .075, .073), (0, .112, .014, .079, .079)], q(16, 9), q(2, 1), 'v', (.85, 1.1)); nackenschutz(k, c, .13, .55)
        [platte(k, 0x1a1210, [(-.016, 0), (0, -.008), (.016, 0), (0, .007)], .008, (s * .03, .092, .0925), (0, s * .32, 0)) for s in (1, -1)]; [rohr(k, z, [(0, .104, .098, .006, .007), (s * .03, .12, .095, .006, .008), (s * .062, .108, .076, .005, .006)], 6, q(2, 1), up=(0, 1, 0)) for s in (1, -1)]; rohr(k, z, [(0, .105, .1, .007, .006), (0, .075, .106, .011, .01), (0, .066, .1, .009, .006)], 6, 1, up=(1, 0, 0)); [rohr(k, z, [(0, .058, .1, .006, .007), (s * .025, .052, .096, .006, .008), (s * .045, .04, .086, .003, .004)], 6, q(2, 1), up=(0, 1, 0)) for s in (1, -1)]; platte(k, 0x1a1210, [(-.016, 0), (0, -.004), (.016, 0), (0, .004)], .008, (0, .034, .092))
        rohr(k, kamm, [(0, .125, .09, .007, .012), (0, .18, .065, .008, .02), (0, .212, .0, .008, .024), (0, .18, -.066, .008, .02), (0, .12, -.094, .006, .01)], 7, q(3, 2), mt(kamm), up=(1, 0, 0))
def spange(k, z=GOLD, kamm=True):
    """Kegeliger Spangenhelm mit Nasensteg, Wangen und kleinem Eber auf dem Scheitel"""
    nasenhelm(k, STAHL, z, True, True, .2)
    if kamm:
        with im_kopf(k), wichtig(k): zpl_ = [(x * .32, y * .32) for x, y in EBER]; platte(k, M_GOLD, zpl_, .014, (0, .235, .0), (0, -PI / 2, 0), m='v')
def strohhut(k, c=STROHH, band=T): schlapphut(k, c, band, None, .165)
def worker0(k): kittel(k, LEINW, T, T, T); schuerze(k, LED3, .055, .08); wickel(k, WAID); kopf(k, HELL, None, 'schnurr', haare=False); strohhut(k); arme(k, 'haengt', None, None, c=LEINW, auf=T, haut=HELL, schiene=None)
def worker1(k):
    """Frau: Überkleid mit zwei Fibeln, weißer Schleier, Schlüssel am Gürtel"""
    robe(k, OCKER, T, .03, LEINW, guertel_=None); schoss(k, T, .2, .135, .3, 8, .03, LEINW); [scheibe(k, GOLD, (s * .06, .445, .102), .022, .014, -.1) for s in (1, -1)]; guertel(k, LED2); q(1, 0) and strang(k, GOLD, [(.07, .29, .125), (.08, .22, .14), (.085, .18, .142)], .006); stiefelbeine(k, LEINW, LED2); kopf(k, HELL, None, None, haare=False); haar(k, 'zopf', band=T); kopftuch(k, LEINW, T, .17, T); arme(k, 'haengt', None, None, c=LEINW, auf=T, haut=HELL, schiene=None)
def spear0(k): kittel(k, T, LEINW); schulterkragen(k, MOOS, .155, .41, 0, LEINW); wickel(k); kopf(k, HELL, None, 'schnurr', haare=False); haar(k, 'lang'); arme(k, 'steht', lambda k, H: stange(k, H, 'blatt', 1.02), lambda k, H: rund(k, H, .155, 'kreuz', LEINW), c=T, auf=LEINW, haut=HELL)
def spear1(k): kettenhemd(k, KETTE, .16, T); guertel(k, LED2); mantel(k, T, .3); wickel(k, KRAPP); kopf(k, HAUT, None, 'schnurr', haare=False); spange(k, M_KUPFER, False); arme(k, 'steht', lambda k, H: stange(k, H, 'fluegel', 1.14, quaste=T), lambda k, H: rund(k, H, .178, 'glatt', zeichen=eber(GOLD, .8)), c=LEINW, auf=T, schiene=LED)
def sword0(k): kittel(k, KRAPP, T, T); lederpanzer(k, LED, M_KUPFER); riemen(k, 1, T); wickel(k, LEINW); kopf(k, HELL, None, 'schnurr', haare=False); nasenhelm(k, STAHL2, M_KUPFER, True, False, .18); arme(k, 'steht', lambda k, H: schwert(k, H, .4, 'gerade'), lambda k, H: rund(k, H, .16, 'wirbel', LEINW), c=KRAPP, auf=T, haut=HELL)
def sword1(k): kettenhemd(k, KETTE, .13, GOLD); guertel(k, LED2); schaerpe(k, T, False); mantel(k, T, .34); scheide(k); wickel(k, WAID); kopf(k, HELL, None, 'schnurr', haare=False); maskenhelm(k); arme(k, 'steht', lambda k, H: schwert(k, H, .44, 'breit'), lambda k, H: rund(k, H, .175, 'glatt', zeichen=eber(WEISS, .8), rand=GOLD), c=T, auf=GOLD, schiene=STAHL)
def archer0(k): kittel(k, MOOS, LEINW, T, T); riemen(k, 1); koecher(k); wickel(k, LED3); schulterkragen(k, T, .15, .42); kopf(k, HELL, None, 'schnurr', haare=False); haar(k, 'kurz', band=T); arme(k, 'bogen', pfeil, lambda k, H: bogen(k, H, .38), c=MOOS, auf=T, haut=HELL, schiene=LED)
def archer1(k): kittel(k, T, LEINW); steppwams(k, LEINW, T, .19); koecher(k); wickel(k, MOOS); kapuze(k, T, True, .1); kopf(k, HAUT2, None, 'voll', haare=False); arme(k, 'bogen', pfeil, lambda k, H: bogen(k, H, .42), c=T, auf=LEINW, schiene=LED2)
def xbow(k): kittel(k, LEINW, T, T, T); kettenhemd(k, KETTE, .24, T); tasche(k, 1); wickel(k, WAID); kopf(k, HELL, None, 'schnurr', haare=False); spange(k, M_KUPFER, False); arme(k, 'armbrust', armbrust, None, c=LEINW, auf=T, haut=HELL)
def ross(k, c=0x8a5a34, m=0x2a1d16, saum=LEINW, l=.17, zack=3): pferd(k, c, m); decke(k, T, saum, l, zack); brustgurt(k, LED2, GOLD); sattel(k)
def scout(k): pferd(k, 0xb98a5c, 0x5a3c26); decke(k, MOOS, T, .15); satteltaschen(k, LED3, T); sattel(k); reiter_(k, 'zuegel', lambda k, H: horn(k, H, s=1.4), None, lambda k: (kittel(k, LEINW, T, T, T), mantel(k, T, .26)), lambda k: (kopf(k, HELL, None, None, haare=False), haar(k, 'lang', band=T)), WAID, c=LEINW, auf=T, haut=HELL)
def rider0(k): ross(k); reiter_(k, 'reiter', lambda k, H: stange(k, H, 'blatt', 1.0), lambda k, H: rund(k, H, .145, 'kreuz', LEINW, reiten=True), lambda k: (kittel(k, LEINW, T, T, T), lederpanzer(k, LED)), lambda k: (kopf(k, HELL, None, 'schnurr', haare=False), nasenhelm(k, STAHL2, M_KUPFER, True, False, .18)), WAID, c=LEINW, auf=T, haut=HELL)
def rider1(k): ross(k, 0x5a3a26, 0x1c130e, GOLD, .22, 4); reiter_(k, 'reiter', lambda k, H: stange(k, H, 'fluegel', 1.12, quaste=T), lambda k, H: rund(k, H, .16, 'glatt', zeichen=eber(GOLD, .72), reiten=True), lambda k: (kettenhemd(k, KETTE, .2, T), mantel(k, T, .28)), lambda k: (kopf(k, HAUT, None, 'schnurr', haare=False), spange(k)), KRAPP, c=KETTE, auf=T)
def knight(k):
    pferd(k, 0xe6dfd0, 0xcdbfa4); decke(k, T, GOLD, .28, 5, .12, -.25); brustgurt(k, LED2, GOLD, T); rossstirn(k, GOLD); sattel(k)
    reiter_(k, 'reiter', lambda k, H: stange(k, H, 'breit', 1.26, .3, quaste=T), lambda k, H: rund(k, H, .165, 'ring', LEINW, zeichen=eber(GOLD, .62), reiten=True, rand=GOLD), lambda k: (kettenhemd(k, KETTE, .2, GOLD), schuppen(k, STAHL, STAHL2, .27, .48, q(4, 2)), mantel(k, KRAPP, .3)), lambda k: (kopf(k, HAUT, None, None, haare=False), maskenhelm(k, STAHL, GOLD)), KETTE, c=KETTE, auf=GOLD, schiene=STAHL)
def healer(k):
    """Mönch: heller Habit, Tonsur, Skapulier in Spielerfarbe, Stab mit Kreuz, Buch"""
    robe(k, 0xd8cba8, T, .0, T, guertel_=None); schulterkragen(k, 0xd8cba8, .15, .42, 0, T); guertel(k, 0xf0e6cc); heilertasche(k); stiefelbeine(k, 0xd8cba8, LED2); kopf(k, HELL, None, 'voll', haare=False)
    with im_kopf(k): rohr(k, HAAR[0], [(0, .09, -.006, .08, .08), (0, .125, -.006, .084, .084), (0, .15, -.008, .066, .066)], q(18, 9), 1, 'v', (.8, 1.1)) if 0 else haube(k, HAAR[0], [(.073, .108), (.082, .122), (.076, .148), (.052, .164)], .085, ab=.15)
    arme(k, 'locker', lambda k, H: heilstab(k, H, .68, 'licht'), lambda k, H: buch(k, H, T), c=0xd8cba8, auf=T, haut=HELL, schiene=None)
def bannerm(k): kettenhemd(k, KETTE, .15, GOLD); guertel(k, LED2); mantel(k, T, .34); wickel(k, WAID); kopf(k, HELL, None, 'schnurr', haare=False); spange(k); arme(k, 'steht', lambda k, H: banner(k, H, 'fahne', .46, .3, eber(M_GOLD, 1.15), saum=GOLD), horn, c=LEINW, auf=T, schiene=LED, haut=HELL)
def gunner(k): kittel(k, OCKER, T, T, T); steppwams(k, LEINW, LED3, .2); riemen(k, 1, T); pulverhorn(k); wickel(k, WAID); kopf(k, HAUT, None, 'schnurr', haare=False); huegel(k); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HOLZ), None, c=OCKER, auf=T)
def huegel(k): eisenhut(k)
def musk(k): uniformrock(k, T, LEINW, GOLD, 'kreuz', LED, weste=LEINW, l=.1); stiefelbeine(k, LEINW, gamasche=LED3); tasche(k, 1); kopf(k, HELL, None, 'schnurr', haare=False); haar(k, 'lang'); strohhut(k, 0x3a3230, LEINW); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=T, auf=LEINW, haut=HELL, schiene=None)
def skirm(k): kittel(k, MOOS, LED3, MOOS, LED2); fellweste(k, LED3); patronengurt(k, 1, LED); pulverhorn(k); wickel(k, LED3); kapuze(k, T, True, .12); kopf(k, HAUT, None, 'voll', haare=False); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail', HOLZ), None, c=MOOS, auf=T, schiene=LED)
def gren(k): uniformrock(k, WAID, T, GOLD, 'kreuz', WEISS, l=.11); stiefelbeine(k, LEINW, LED2, T); tasche(k, 1); schaerpe(k, T); kopf(k, HELL, None, 'schnurr', haare=False); spange(k, GOLD); arme(k, 'wurf', granate, None, c=WAID, auf=T, haut=HELL, schiene=None, beide=lambda k, s: schulterband(k, s, STAHL))
def drag(k): pferd(k, 0x6e4a30, 0x1f1612); decke(k, T, LEINW, .2); holster(k); sattel(k); reiter_(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner'), None, lambda k: (uniformrock(k, T, LEINW, GOLD, None, schoesse=False), lederpanzer(k, OCKER), schaerpe(k, LEINW)), lambda k: (kopf(k, HELL, None, 'schnurr', haare=False), haar(k, 'lang'), strohhut(k, 0x3a3230, T)), LEINW, LED2, c=T, auf=LEINW, haut=HELL)
def keg(k): hemd(k, LEINW); schoss(k, T, .15, .138, .29, 8, .05, LEINW); guertel(k, LED2); riemen(k, 1, LED2); wickel(k, WAID); kopf(k, HELL, None, 'voll', haare=False); haar(k, 'locken'); arme(k, 'fass', None, None, c=LEINW, auf=T, haut=HELL, schiene=None); pulverfass(k)
def guard(k): uniformrock(k, 0x33405a, T, GOLD, 'kreuz', WEISS, kragen=T, l=.13); mantel(k, T, .3); stiefelbeine(k, LEINW, SCHWARZ, T); tasche(k, 1); kopf(k, HELL, None, None, haare=False); maskenhelm(k, STAHL, GOLD); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=0x33405a, auf=T, haut=HELL, hand=WEISS, schiene=None)
def rep(k): feldmantel(k, 0x8a8a58, .1, GOLD, T, LED2, cape=T); patronengurt(k, 1); stiefelbeine(k, 0x6a6844, LED2, LED); tornister(k, LED2, LEINW); kopf(k, HELL, None, 'schnurr', haare=False); eisenhut(k); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HOLZ), None, c=0x8a8a58, auf=T, haut=HELL, schiene=None)
def cuir(k): pferd(k, 0x3f2c22, 0x15100d); decke(k, T, GOLD, .23, 0, .11, -.24); brustgurt(k, LED2, GOLD); holster(k); sattel(k); reiter_(k, 'zuegel', lambda k, H: schwert(k, H, .5, 'breit', an=.55), None, lambda k: (uniformrock(k, KRAPP, T, GOLD, None, schoesse=False, revers=False), kuerass(k, STAHL, GOLD, False), schaerpe(k, T)), lambda k: (kopf(k, HELL, None, None, haare=False), maskenhelm(k, STAHL, GOLD, T)), LEINW, SCHWARZ, c=KRAPP, auf=T, haut=HELL, hand=WEISS, schiene=None, beide=lambda k, s: schulterband(k, s, STAHL))
def daenenaxt(k, H):
    with k.at(H, 1.25): axt(k, (0, 0, 0), .6, 'breit', an=.85, s=1.35, tief=.3)
def huscarl(k):
    """Lange Brünne, Dänenaxt mit beiden Händen, Schild auf dem Rücken, goldene Armreife"""
    kettenhemd(k, KETTE, .11, T); guertel(k, LED2); schaerpe(k, T); riemen(k, 1, LED2); wickel(k, KRAPP); schild(k, (0, .37, -.155), 'rund', (.16, .16), PI, 0, muster('viertel', T, LEINW), LED, .035, STAHL); kopf(k, HELL, None, 'schnurr', haare=False); haar(k, 'lang'); spange(k, GOLD); arme(k, 'steht', daenenaxt, None, c=KETTE, auf=GOLD, schiene=GOLD, beide=lambda k, s: schulterfell(k, s, FELL_BRAUN))
def fyrd(k):
    """Bauer im Aufgebot: Strohhut, Wams, langer Speer, bunter Schild"""
    hemd(k, OCKER); schoss(k, LEINW, .16, .14, .29, 8, .05, T); guertel(k, LED2); halstuch(k, T); tasche(k, -1); wickel(k, LED3); kopf(k, HELL, None, 'voll', haare=False); strohhut(k, STROHH, T); arme(k, 'steht', lambda k, H: stange(k, H, 'blatt', 1.1), lambda k, H: rund(k, H, .165, 'halb', LEINW), c=OCKER, auf=LEINW, haut=HELL, schiene=None)
def thegn(k):
    """Königsthegn: Goldhelm mit Maske, Schuppen über der Brünne, schwerer Umhang, Schwert mit Namen"""
    kettenhemd(k, KETTE, .1, GOLD); schuppen(k, M_GOLD, M_BRONZE, .27, .49, q(5, 2)); guertel(k, LED2); mantel(k, T, .37); scheide(k, .34, KRAPP); beine(k, KETTE, LED2, STAHL, STAHL); kopf(k, HAUT, None, None, haare=False); maskenhelm(k, M_GOLD, WEISS, T); arme(k, 'steht', lambda k, H: schwert(k, H, .48, 'breit', parier=GOLD), lambda k, H: rund(k, H, .18, 'sonne', LEINW, zeichen=eber(M_GOLD, .85), rand=GOLD), c=KETTE, auf=GOLD, schiene=STAHL, beide=lambda k, s: schulterband(k, s, M_GOLD))
FIG = volk(u_worker_f58=worker0, u_worker_f58_1=worker1, u_spear_f58=spear0, u_spear_f58_1=spear1, u_sword_f58=sword0, u_sword_f58_1=sword1, u_archer_f58=archer0, u_archer_f58_1=archer1, u_xbow_v58=xbow, u_scout_f58=scout, u_rider_f58=rider0, u_rider_f58_1=rider1, u_knight_f58=knight, u_healer_f58=healer, u_banner_f58=bannerm, u_gunner_f58=gunner, u_musk_v58=musk, u_skirm_v58=skirm, u_gren_v58=gren, u_drag_f58=drag, u_keg_f58=keg, u_guard_v58=guard, u_rep_f58=rep, u_cuir_v58=cuir, u_sp58a_v58=fyrd, u_sp58b_v58=thegn, u_f58=huscarl)
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(58, FIG)
