# Neuer Bildstil, Truppen der Schweizer (Volk 27): Sennen mit Käppli und bestickter Jacke, Wämser mit weißem Kreuz, Reisläufer in geschlitzter Kleidung mit Straußenfedern, Hellebarden und lange Spieße, Armbrustschützen, Harsthorn, Hospizmönch mit Fässchen, Schweizergarde in gestreiftem Wams mit Halskrause, zuletzt Feldgrau mit Käppi
#   Ansehen: Blender -b --factory-startup --python bannermark/blender/stilf_27.py -- bild.png [fern] [musk …]
#   Bauen:   Blender -b --factory-startup --python bannermark/blender/stilf_27.py      danach: node bannermark/tools/pack.mjs st27 sh27
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
from stilf_14 import zpl, reiter_
S.GOLD = M_GOLD
LEIN, SENF, TANN, BRAUN, KOLLER, WBLAU, ROTS, FELDG, WOLL = 0xf3ead6, 0xd8a840, 0x47604a, 0x74543a, 0xc99a62, 0x3a4a68, 0xa83a30, 0x7f8c88, 0xcdbfa4
KREUZ = [(-.3, -1), (.3, -1), (.3, -.3), (1, -.3), (1, .3), (.3, .3), (.3, 1), (-.3, 1), (-.3, .3), (-1, .3), (-1, -.3), (-.3, -.3)]
def kreuzz(s=.09, c=WEISS): return lambda k: zpl(k, KREUZ, c, s)
def brustkreuz(k, s=.058, y=.39, z=.118, c=WEISS):
    with wichtig(k), k.at((0, y, z), 0, 1, -.12): zpl(k, KREUZ, c, s, .008)
def wams(k, saum=LEIN): hemdrock(k, T, saum); guertel(k, LED2); brustkreuz(k)
def schlitze(k, c=LEIN, ys=(.42, .33), z=.122):
    """Helle Schlitze im Wams: zwei Reihen kurzer schräger Streifen"""
    with wichtig(k): [platte(k, c, [(-.011, -.033), (.011, -.033), (.011, .033), (-.011, .033)], .008, (x, y, z - abs(x) * .22), (-.1, x * 2.4, x * 4), m='v') for y in ys for x in (-.075, -.027, .027, .075)]
def puffen(c=LEIN):
    """Gepuffte Schulter mit hellen Schlitzen"""
    def f(k, s): kugel(k, T, (0, -.015, 0), (.068, .064, .07), q(14, 8), 't'); [rohr(k, c, [(math.sin(a) * .03, .046, math.cos(a) * .03, .008, .005), (math.sin(a) * .07, -.012, math.cos(a) * .072, .012, .005), (math.sin(a) * .045, -.066, math.cos(a) * .05, .007, .005)], 5, 1, mt(c)) for a in (-.9, 0, .9)]
    return f
def reis(k, c=T, hose=SENF, auf=True): hemd(k, c); schoss(k, c, .16, .15, .29, 10, .05, LEIN); auf and schlitze(k); guertel(k, LED2); pluderhose(k, hose, LED2, False)
def wappen_(k, H, g=(.14, .18), m=None, c=LED, reiten=False, s=.095): schild(k, (-.1, H[1], H[2]) if reiten else (-.05, H[1], H[2] + .05), 'wappen', g, -1.05 if reiten else -.4, -.1, m or muster('glatt', T), c, .032, None, kreuzz(s))
def worker0(k):
    """Senn: weißes Hemd, rote Weste, rundes Käppli, gelbe Kniehose"""
    hemd(k, LEIN); schoss(k, T, .2, .135, .29, 7, .04, SENF); lederpanzer(k, T, SENF, False) if 0 else hemdrock(k, T, SENF); riemen(k, 1, LED2); riemen(k, -1, LED2); guertel(k, LED2); beine(k, SENF, LED2, LEIN); kopf(k, HAUT, None, 'voll', haare=False); haar(k, 'kurz')
    with im_kopf(k): dreh(k, 0x2c2a30, [(.088, .128), (.09, .165), (.07, .182), (0, .186)], q(20, 10), mt(0x2c2a30), g=(.95, 1.3)); dreh(k, SENF, [(.0905, .128), (.0935, .13), (.0935, .142), (.0905, .144)], q(20, 10), mt(SENF))
    arme(k, 'haengt', None, None, c=LEIN, schiene=None)
def worker1(k):
    """Bäuerin in Tracht: dunkles Mieder, weiße Ärmel, Schürze in Spielerfarbe, flacher Strohhut"""
    robe(k, WBLAU, LEIN, .02, 0x3a2c30); schuerze(k, T, .05, .115); guertel(k, LEIN); halstuch(k, LEIN); stiefelbeine(k, LEIN, LED2); kopf(k, 0xf0c8a4, None, None, haare=False); haar(k, 'lang', 0xb07a3c)
    with im_kopf(k): dreh(k, 0xe0b85a, [(.138, .118), (.143, .124), (.085, .132), (.08, .165), (0, .17)], q(24, 11), mt(0xe0b85a)); dreh(k, T, [(.087, .131), (.09, .133), (.086, .15), (.083, .151)], q(20, 10), 't')
    arme(k, 'haengt', None, None, c=LEIN, haut=0xf0c8a4, schiene=None)
def spear0(k):
    """Hirtenkrieger der Talschaft: Wollkittel mit Kapuze, Kreuz auf der Brust, Spieß"""
    steppwams(k, WOLL, LED3, .15); wams(k); beine(k, BRAUN, LED2, FELL_BRAUN); kopf(k, HAUT, None, 'voll', haare=False); eisenhut(k); arme(k, 'steht', lambda k, H: stange(k, H, 'blatt', 1.0), lambda k, H: wappen_(k, H), c=WOLL)
def spear1(k): reis(k, T, ROTS, False); kuerass(k, STAHL, GOLD, False); kopf(k, HAUT2, None, 'voll', haare=False); barett(k, ROTS, WEISS, T); arme(k, 'steht', lambda k, H: stange(k, H, 'lang', 1.28, .3, quaste=T), lambda k, H: wappen_(k, H, (.13, .17), None, M_GOLD), c=LEIN, auf=T, schiene=STAHL)
def sword0(k): kettenhemd(k, KETTE, .16, None); wams(k); beine(k, BRAUN, LED2); kopf(k, HAUT, None, 'schnurr', haare=False); huegelhelm(k, STAHL, STAHL2, None); arme(k, 'steht', lambda k, H: schwert(k, H, .42, 'gerade', parier=STAHL2), lambda k, H: wappen_(k, H, (.145, .185)), c=KETTE)
def sword1(k):
    """Reisläufer: geschlitztes Wams, Kragen aus Kettengeflecht, großes Federbarett, Rundschild"""
    reis(k, T, SENF); schulterkragen(k, STAHL, .135, .43); kopf(k, HAUT, None, 'schnurr', haare=False); haar(k, 'lang', 0xa8742e); barett(k, T, WEISS, SENF); arme(k, 'steht', lambda k, H: schwert(k, H, .46, 'breit', parier=GOLD), lambda k, H: schild(k, (-.05, H[1], H[2] + .05), 'rund', (.15, .15), -.4, -.1, muster('viertel', T, SENF), M_GOLD, .045, None, kreuzz(.09)), c=LEIN, auf=T, schiene=STAHL, beide=puffen())
def archer0(k): hemd(k, TANN); schoss(k, TANN, .16, .13, .29, 7, .04, T); guertel(k, LED2); koecher(k); beine(k, BRAUN, LED2); kapuze(k, T, True, .08); kopf(k, HAUT, None, None, haare=False); arme(k, 'bogen', pfeil, lambda k, H: bogen(k, H, .36), c=TANN, schiene=LED)
def archer1(k): steppwams(k, WOLL, LED3, .18); wams(k); koecher(k); beine(k, TANN, LED2, STAHL); kopf(k, HAUT2, None, 'voll', haare=False); eisenhut(k); arme(k, 'bogen', pfeil, lambda k, H: bogen(k, H, .4), c=WOLL, auf=T, schiene=LED)
def xbow(k): steppwams(k, T, LEIN, .17); brustkreuz(k, .058, .385, .128); guertel(k, LED2); tasche(k, 1); beine(k, WEISS, LED2); schulterkragen(k, KETTE, .14, .43); kopf(k, HAUT, None, 'voll', haare=False); huegelhelm(k, STAHL, STAHL2, None); arme(k, 'armbrust', armbrust, None, c=T, auf=LEIN)
def ross(k, c=0x7a5234, m=0x2c1e16, saum=LEIN, l=.2, z=0): pferd(k, c, m); decke(k, T, saum, l, z); brustgurt(k, LED2, M_GOLD); sattel(k)
def scout(k):
    """Meldereiter mit dem großen Harsthorn"""
    pferd(k, 0xd8b888, 0xf0e4cc); decke(k, T, LEIN, .15); satteltaschen(k, LED3, T); sattel(k); reiter_(k, 'zuegel', lambda k, H: horn(k, H, s=1.55), None, lambda k: (hemd(k, WOLL), hemdrock(k, TANN, T), umhang(k, T, .28)), lambda k: (kopf(k, HAUT, None, 'voll', haare=False), schlapphut(k, TANN, T, WEISS, .15)), BRAUN, c=WOLL, auf=T)
def rider0(k): ross(k); reiter_(k, 'reiter', lambda k, H: stange(k, H, 'blatt', 1.04, quaste=T), lambda k, H: wappen_(k, H, (.12, .155), None, LED, True, .08), lambda k: (kettenhemd(k, KETTE, .2, T), wams(k)), lambda k: (kopf(k, HAUT, None, 'schnurr', haare=False), eisenhut(k)), BRAUN, c=KETTE)
def rider1(k): ross(k, 0xe8e0d2, 0xb8ac98, M_GOLD, .22); rossstirn(k, STAHL); reiter_(k, 'reiter', lambda k, H: stange(k, H, 'lang', 1.2, quaste=T), lambda k, H: wappen_(k, H, (.13, .165), None, M_GOLD, True, .088), lambda k: (kettenhemd(k, KETTE, .2, GOLD), hemdrock(k, T, GOLD), kuerass(k, STAHL, GOLD, False)), lambda k: (kopf(k, HAUT, None, 'voll', haare=False), huegelhelm(k, STAHL, GOLD, T)), STAHL2, c=STAHL2, auf=T, schiene=STAHL)
def knight(k):
    """Ritter der Eidgenossen: Panzer, offener Helm mit weißen Federn, Ross mit breiter Kreuzdecke"""
    pferd(k, 0x3a2c28, 0x181210); decke(k, T, WEISS, .3, 0, .14, -.28); brustgurt(k, T, GOLD, GOLD); rossstirn(k, STAHL); sattel(k)
    with wichtig(k): [zpl_an(k, (e * .168, .27, -.13), e) for e in (1, -1)]
    def busch(k):
        with im_kopf(k): busch_(k, WEISS, .2)
    reiter_(k, 'reiter', lambda k, H: stange(k, H, 'breit', 1.26, .3, quaste=WEISS), lambda k, H: wappen_(k, H, (.135, .17), None, M_GOLD, True, .095), lambda k: (kettenhemd(k, KETTE, .2, GOLD), hemdrock(k, T, GOLD), kuerass(k, STAHL, GOLD), umhang(k, LEIN, .28)), lambda k: (kopf(k, HAUT, None, None, haare=False), topfhelm(k), busch(k)), STAHL, c=STAHL, schiene=GOLD)
def zpl_an(k, p, e):
    with k.at(p, e * PI / 2, 1, 0): zpl(k, KREUZ, WEISS, .055, .01)
def healer(k):
    """Hospizmönch: dunkle Kutte, weißer Strick, Fässchen am Riemen, Laternenstab"""
    robe(k, 0x4a4248, None, .0, guertel_=None, mitte=T); guertel(k, LEIN); stiefelbeine(k, 0x4a4248, LED2); schulterkragen(k, 0x4a4248, .15, .42); kopf(k, HAUT2, 0xd8d2c8, 'voll', haare=False); haar(k, 'kurz', 0xd8d2c8)
    with im_kopf(k): dreh(k, 0x4a4248, [(.09, .125), (.088, .16), (.05, .182), (0, .185)], q(18, 9), mt(0x4a4248))
    def faesschen(k, H): dreh(k, [HOLZ, LED2, HOLZ2 if 'HOLZ2' in globals() else HOLZ, LED2, HOLZ], [(.03, -.055), (.042, -.03), (.046, 0), (.042, .03), (.03, .055)], q(12, 8), 'v', (H[0], H[1] - .06, H[2] + .02), r=(0, 0, PI / 2))
    arme(k, 'locker', lambda k, H: heilstab(k, H, .68, 'krumm'), faesschen, c=0x4a4248, auf=T, schiene=None)
def bannerm(k): reis(k, T, SENF); schulterkragen(k, STAHL, .135, .43); umhang(k, ROTS, .22); kopf(k, HAUT, None, 'voll', haare=False); barett(k, ROTS, WEISS, SENF); arme(k, 'steht', lambda k, H: banner(k, H, 'quer', .48, .5, kreuzz(.2)), horn, c=LEIN, auf=T, schiene=None, beide=puffen())
def gunner(k): reis(k, T, ROTS); lederpanzer(k, KOLLER); pulverhorn(k); kopf(k, HAUT, None, 'schnurr', haare=False); huegelhelm(k, STAHL, STAHL2, None); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HOLZ), None, c=LEIN, auf=T)
def rock_(k, c, riemen_='kreuz', hose=LEIN, gam=None, **kw): uniformrock(k, c, T, GOLD, riemen_, WEISS, **kw); stiefelbeine(k, hose, SCHWARZ, None, None, gam)
def musk(k): rock_(k, WBLAU, 'einzel', LEIN, 0x2c2a2c, weste=SENF); tasche(k, 1); kopf(k, HAUT, None, 'schnurr', haare=False); haar(k, 'zopf', None, T); dreispitz(k, 0x2a2528, WEISS, T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=WBLAU, auf=T, schiene=None)
def skirm(k):
    """Scharfschütze: grüner Rock, breiter Hut mit Feder, Stutzen"""
    uniformrock(k, TANN, T, GOLD, 'einzel', LED2, schoesse=False); pulverhorn(k); tasche(k, 1); stiefelbeine(k, BRAUN, SCHWARZ, None, None, WOLL); kopf(k, HAUT2, None, 'voll', haare=False); schlapphut(k, 0x3a3230, T, T, .15); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail', HOLZ), None, c=TANN, auf=T, schiene=None)
def gren(k): rock_(k, ROTS, 'einzel', LEIN, LEIN); schaerpe(k, T); kopf(k, HAUT, None, 'schnurr', haare=False); fellmuetze(k, 0x2c2426, STAHL, T, .28); arme(k, 'wurf', granate, None, c=ROTS, auf=T, schiene=None, beide=lambda k, s: epaulette(k, s, WEISS))
def drag(k): ross(k, 0x8a5a34, 0x2c1e16, GOLD, .2); holster(k); reiter_(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner'), None, lambda k: (uniformrock(k, TANN, T, STAHL, 'einzel', WEISS, schoesse=False), schaerpe(k, T)), lambda k: (kopf(k, HAUT, None, 'schnurr', haare=False), tschako(k, 0x2a2528, STAHL, T, T)), LEIN, SCHWARZ, c=TANN, auf=T, schiene=None)
def keg(k): hemd(k, LEIN); schoss(k, BRAUN, .17, .13, .29, 7, .04, T); guertel(k, LED2); schuerze(k, LED3, .1, .09); riemen(k, 1); beine(k, SENF, LED2, LEIN); halstuch(k, T); kopf(k, HAUT2, None, 'voll', haare=False); schlapphut(k, TANN, T, None, .14); arme(k, 'fass', None, None, c=LEIN, auf=T); pulverfass(k)
def guard(k):
    """Schweizergarde: gestreiftes Wams in Spielerfarbe und Gelb, weiße Halskrause, Morion mit roter Feder"""
    hemd(k, T); schoss(k, T, .13, .155, .29, 9, .05, SENF); guertel(k, LED2); pluderhose(k, SENF, LED2, False)
    with wichtig(k): [platte(k, SENF, [(-.013, -.085), (.013, -.085), (.013, .085), (-.013, .085)], .008, (x, .375, .121 - abs(x) * .2), (-.1, x * 2.6, 0), m='v') for x in (-.08, 0, .08)]; [rohr(k, T, [(s * .098, .13, .035, .012, .006), (s * .108, .07, .035, .013, .006), (s * .085, .0, .03, .011, .006)], 5, 1, 't') for s in (1, -1)]
    dreh(k, WEISS, [(.07, .475), (.108, .47), (.112, .485), (.108, .5), (.07, .5)], q(22, 11), mt(WEISS)); kopf(k, HAUT, None, 'schnurr', haare=False); morion(k, STAHL, GOLD, ROTS); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=T, auf=WEISS, schiene=None, beide=puffen(SENF))
def rep(k): feldmantel(k, FELDG, .1, GOLD, T, LED2); patronengurt(k, 1, LED2); tornister(k, LED3, T); stiefelbeine(k, FELDG, LED2, None, None, 0x6a6058); kopf(k, HAUT, None, 'schnurr', haare=False); tschako(k, 0x3a4244, STAHL, None, T, .2); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier'), None, c=FELDG, auf=T, schiene=None)
def cuir(k): pferd(k, 0xcfc8bc, 0x8a8478); decke(k, T, WEISS, .25, 0, .11, -.25); brustgurt(k, LED2, GOLD); holster(k); sattel(k); reiter_(k, 'zuegel', lambda k, H: schwert(k, H, .54, 'gerade', parier=GOLD, an=.55), None, lambda k: (uniformrock(k, ROTS, T, GOLD, None, schoesse=False, revers=False), kuerass(k, STAHL, GOLD, False), schaerpe(k, T)), lambda k: (kopf(k, HAUT, None, 'schnurr', haare=False), raupenhelm(k, STAHL, GOLD, 0x1d1512, T)), LEIN, SCHWARZ, c=ROTS, auf=T, hand=WEISS, schiene=None, beide=lambda k, s: epaulette(k, s, GOLD))
HALM = [(.02, -.1), (.1, -.13), (.17, -.1), (.145, 0), (.17, .1), (.1, .085), (.02, .07), (-.02, .06), (-.13, .035), (-.06, -.015), (-.02, -.05)]
def halm(k, H):
    """Schweizer Halmbarte: breites Beil, Haken, Stoßklinge"""
    stange(k, H, 'nadel', .9, .28, quaste=T)
    with wichtig(k): platte(k, STAHL, HALM, .018, (H[0], H[1] + .56, H[2] + .01), (0, -.35, 0), m=mt(STAHL))
def halbard(k): reis(k, T, SENF, False); kuerass(k, STAHL, GOLD, False); brustkreuz(k, .055, .4, .138); kopf(k, HAUT, None, 'voll', haare=False); eisenhut(k); arme(k, 'steht', halm, None, c=LEIN, auf=T, schiene=STAHL, beide=puffen())
def meister(k):
    """Meisterschütze im Hirtenhemd: Kapuze, Bart, zwei Bolzen im Gürtel, schwere Armbrust"""
    hemd(k, WOLL); schoss(k, WOLL, .15, .14, .29, 8, .05, T); hemdrock(k, TANN, T) if 0 else None; riemen(k, 1); guertel(k, LED2); koecher(k); beine(k, BRAUN, LED2, FELL_BRAUN); schulterkragen(k, T, .155, .42, 9); kopf(k, HAUT2, None, 'voll', haare=False); haar(k, 'lang', 0x6a4426); schlapphut(k, TANN, T, WEISS, .135); arme(k, 'armbrust', armbrust, None, c=WOLL, auf=T, schiene=LED)
def gewalthaufen(k):
    """Pikenier des Gewalthaufens: geschlitztes Wams, Brustpanzer, Federbarett und der überlange Spieß"""
    reis(k, T, ROTS, False); kuerass(k, STAHL, None, True, False); schaerpe(k, SENF); kopf(k, HAUT, None, 'schnurr', haare=False); haar(k, 'kurz'); barett(k, T, WEISS, SENF); arme(k, 'steht', lambda k, H: stange(k, H, 'nadel', 1.62, .34, quaste=T), None, c=SENF, auf=T, schiene=None, beide=puffen())
FIG = volk(u_worker_f27=worker0, u_worker_f27_1=worker1, u_spear_f27=spear0, u_spear_f27_1=spear1, u_sword_f27=sword0, u_sword_f27_1=sword1, u_archer_f27=archer0, u_archer_f27_1=archer1, u_xbow_v27=xbow, u_scout_f27=scout, u_rider_f27=rider0, u_rider_f27_1=rider1, u_knight_f27=knight, u_healer_f27=healer, u_banner_f27=bannerm, u_gunner_f27=gunner, u_musk_v27=musk, u_skirm_v27=skirm, u_gren_v27=gren, u_drag_f27=drag, u_keg_f27=keg, u_guard_v27=guard, u_rep_f27=rep, u_cuir_v27=cuir, u_sp27a_v27=halbard, u_sp27b_v27=meister, u_f27=gewalthaufen)
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(27, FIG)
