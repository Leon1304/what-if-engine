# Neuer Bildstil, Truppen der Franzosen (Volk 28): Lilien auf Waffenröcken und Schilden, Ritter mit gepanzertem Ross, Armbrustschützen mit Setzschild auf dem Rücken, Musketiere mit Kreuzüberwurf und Federhut, helle Röcke der Linie, Alte Garde mit Bärenfellmütze, Kürassiere, zuletzt Graublau und Helm mit Kamm
#   Ansehen: Blender -b --factory-startup --python bannermark/blender/stilf_28.py -- bild.png [fern] [musk …]
#   Bauen:   Blender -b --factory-startup --python bannermark/blender/stilf_28.py      danach: node bannermark/tools/pack.mjs st28 sh28
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
from stilf_14 import zpl, reiter_
S.GOLD = M_GOLD
LEIN, GRAUW, NAVY, WEIN, OCKER, GRUEN, HORIZ, BRAUN, KOLLER = 0xf3ead6, 0xdcd6c8, 0x2f3a56, 0x843f46, 0xc79a52, 0x4f6a48, 0x93a5b4, 0x74543a, 0xd0aa72
_h = [(0, 1), (.2, .7), (.27, .4), (.15, .06), (.36, .26), (.62, .42), (.86, .3), (.9, .02), (.72, -.18), (.66, .05), (.5, .07), (.33, -.12), (.44, -.16), (.44, -.32), (.17, -.32), (.25, -.7), (0, -.95)]
LILIE = _h + [(-x, y) for x, y in _h[-2:0:-1]]
def lilie(s=.1, c=M_GOLD): return lambda k: zpl(k, LILIE, c, s)
def brustlilie(k, s=.062, y=.4, z=.118, c=M_GOLD):
    with wichtig(k), k.at((0, y, z), 0, 1, -.12): zpl(k, LILIE, c, s, .008)
def lrock(k, saum=GOLD): hemdrock(k, T, saum); guertel(k, LED2); brustlilie(k)
def wappen_(k, H, g=(.14, .18), m=None, c=M_GOLD, reiten=False, s=.1): schild(k, (-.1, H[1], H[2]) if reiten else (-.05, H[1], H[2] + .05), 'wappen', g, -1.05 if reiten else -.4, -.1, m or muster('glatt', T), c, .032, None, lilie(s))
def worker0(k): hemd(k, LEIN); schoss(k, T, .15, .135, .29, 8, .05, LEIN); hemdrock(k, T, None); guertel(k, LED2); beine(k, BRAUN, LED2, LEIN); halstuch(k, WEIN); kopf(k, HAUT, None, 'schnurr', haare=False); barett(k, BRAUN, None, WEIN); arme(k, 'haengt', None, None, c=LEIN, schiene=None)
def worker1(k):
    """Bäuerin: weiße Flügelhaube, Mieder, Schürze"""
    robe(k, WEIN, T, .02, LEIN); schuerze(k, LEIN, .06, .11); guertel(k, T); halstuch(k, LEIN); stiefelbeine(k, LEIN, LED2); kopf(k, 0xf0c8a4, None, None, haare=False); haar(k, 'kurz'); kopftuch(k, LEIN, None, .1); arme(k, 'haengt', None, None, c=LEIN, auf=T, haut=0xf0c8a4, schiene=None)
def spear0(k): steppwams(k, LEIN, WEIN, .16); lrock(k, LEIN); beine(k, WEIN, LED2); schulterkragen(k, KETTE, .145, .42); kopf(k, HAUT, None, None, haare=False); spitzhelm(k, STAHL, GOLD); arme(k, 'steht', lambda k, H: stange(k, H, 'blatt', 1.0), lambda k, H: wappen_(k, H), c=LEIN)
def spear1(k): steppwams(k, WEIN, GOLD, .16); kuerass(k, STAHL, T); schaerpe(k, T); pluderhose(k, WEIN, LED2, False); kopf(k, HAUT, None, 'schnurr', haare=False); morion(k, STAHL, GOLD, T); arme(k, 'steht', lambda k, H: stange(k, H, 'lang', 1.3, .3, quaste=T), lambda k, H: wappen_(k, H, (.13, .17)), c=WEIN, auf=T, schiene=STAHL)
def sword0(k): kettenhemd(k, KETTE, .16, None); lrock(k); beine(k, KETTE, LED2); kopf(k, HAUT, None, 'voll', haare=False); nasenhelm(k, STAHL, GOLD, True, True); arme(k, 'steht', lambda k, H: schwert(k, H, .42, 'gerade', parier=GOLD), lambda k, H: wappen_(k, H), c=KETTE)
def sword1(k):
    """Ritter zu Fuß mit Lilienrock, Topfhelm und weißem Mantel"""
    kettenhemd(k, KETTE, .15, None); hemdrock(k, T, GOLD, l=0) if 0 else hemdrock(k, T, GOLD); umhang(k, LEIN, .26); guertel(k, WEIN); brustlilie(k, .075); beine(k, STAHL, STAHL, GOLD, True); kopf(k, HAUT, None, None, haare=False); topfhelm(k); hbusch(k); arme(k, 'steht', lambda k, H: schwert(k, H, .5, 'breit', parier=GOLD), lambda k, H: wappen_(k, H, (.155, .2), None, M_GOLD, False, .115), c=STAHL, schiene=GOLD, hand=STAHL)
def hbusch(k, c=T):
    with im_kopf(k): busch_(k, c, .2)
def archer0(k): hemd(k, OCKER); schoss(k, OCKER, .16, .13, .29, 7, .04, T); guertel(k, LED2); koecher(k); beine(k, WEIN, LED2); schulterkragen(k, T, .15, .41, 9); kopf(k, HAUT, None, None, haare=False); haar(k, 'kurz'); spitzkappe(k, WEIN) if 0 else barett(k, WEIN, LEIN, T); arme(k, 'bogen', pfeil, lambda k, H: bogen(k, H, .36), c=OCKER, schiene=LED)
def archer1(k): steppwams(k, WEIN, GOLD, .18); lrock(k); koecher(k); beine(k, LEIN, LED2, STAHL); kopf(k, HAUT2, None, 'voll', haare=False); spitzhelm(k, STAHL, GOLD); arme(k, 'bogen', pfeil, lambda k, H: bogen(k, H, .42), c=WEIN, auf=T, schiene=LED)
def xbow(k):
    """Armbrustschütze, der große Setzschild hängt auf dem Rücken"""
    steppwams(k, LEIN, WEIN, .17); lrock(k, LEIN); riemen(k, 1); beine(k, WEIN, LED2); kopf(k, HAUT, None, 'voll', haare=False); eisenhut(k)
    with k.at((0, .36, -.15), PI): schild(k, (0, 0, 0), 'wappen', (.15, .2), 0, 0, muster('pfahl', T, LEIN), LED, .03, None)
    arme(k, 'armbrust', armbrust, None, c=LEIN, auf=T)
def ross(k, c=0x8a8a8c, m=0x4a4a4e, saum=GOLD, l=.2, z=0): pferd(k, c, m); decke(k, T, saum, l, z); brustgurt(k, LED2, GOLD); sattel(k)
def scout(k): pferd(k, 0xa8703c, 0x3a281c); decke(k, T, LEIN, .15); satteltaschen(k, LED3, T); sattel(k); reiter_(k, 'zuegel', lambda k, H: horn(k, H, s=1.3), None, lambda k: (hemd(k, WEIN), lederpanzer(k, KOLLER), umhang(k, T, .28)), lambda k: (kopf(k, HAUT, None, None, haare=False), haar(k, 'lang'), barett(k, WEIN, LEIN, T)), LEIN, c=WEIN, auf=T)
def rider0(k): ross(k); reiter_(k, 'reiter', lambda k, H: stange(k, H, 'blatt', 1.04, quaste=T), lambda k, H: wappen_(k, H, (.12, .155), None, LED, True, .085), lambda k: (kettenhemd(k, KETTE, .2, T), hemdrock(k, LEIN, T)), lambda k: (kopf(k, HAUT, None, 'schnurr', haare=False), nasenhelm(k, STAHL, GOLD, True, True)), WEIN, c=KETTE)
def rider1(k): ross(k, 0x3a2c26, 0x1c1412, GOLD, .24, 4); rossstirn(k, STAHL); reiter_(k, 'reiter', lambda k, H: stange(k, H, 'lang', 1.2, quaste=T), lambda k, H: wappen_(k, H, (.13, .165), None, M_GOLD, True, .09), lambda k: (kettenhemd(k, KETTE, .2, GOLD), hemdrock(k, T, GOLD), brustlilie(k), umhang(k, LEIN, .28)), lambda k: (kopf(k, HAUT, None, None, haare=False), spitzhelm(k, STAHL, GOLD), hbusch(k, WEIN)), STAHL2, c=STAHL2, auf=T, schiene=STAHL)
def knight(k):
    """Ritter mit Lilienschild, Ross in langer Decke mit goldenen Zacken"""
    pferd(k, 0xf0ece4, 0xd8d0c0); decke(k, T, GOLD, .31, 6, .14, -.28); brustgurt(k, T, GOLD, GOLD); rossstirn(k, M_GOLD); sattel(k)
    reiter_(k, 'reiter', lambda k, H: stange(k, H, 'breit', 1.26, .3, quaste=WEIN), lambda k, H: wappen_(k, H, (.135, .17), None, M_GOLD, True, .1), lambda k: (kettenhemd(k, KETTE, .2, GOLD), hemdrock(k, T, GOLD), brustlilie(k, .075), umhang(k, WEIN, .28)), lambda k: (kopf(k, HAUT, None, None, haare=False), topfhelm(k), hbusch(k, WEISS)), STAHL, c=STAHL, schiene=GOLD)
def gendarm(k):
    """Gendarm der Ordonnanzkompanie: Mann und Pferd in blankem Stahl, schwere Lanze mit Wimpel"""
    pferd(k, 0x4a3830, 0x221814); decke(k, STAHL, T, .24, 0, .15, -.27); brustgurt(k, STAHL, GOLD, T); rossstirn(k, STAHL); hals_(k); sattel(k)
    def lanze(k, H): stange(k, H, 'nadel', 1.34, .32, r=.019, quaste=T, holz=LEIN); dreh(k, M_GOLD, [(.05, H[1] + .07), (.02, H[1] + .15)], q(12, 7), mt(M_GOLD), (H[0], 0, H[2]))
    reiter_(k, 'reiter', lanze, None, lambda k: (kuerass(k, STAHL, GOLD), schoss(k, T, .24, .13, .29, 8, .05, GOLD), brustlilie(k, .05, .4, .135)), lambda k: (kopf(k, HAUT, None, None, haare=False), topfhelm(k), hbusch(k)), STAHL, STAHL, c=STAHL, schiene=GOLD, hand=STAHL, beide=lambda k, s: kugel(k, STAHL, (0, -.02, 0), (.075, .06, .075), q(14, 8), mt(STAHL)))
def hals_(k): pass
def healer(k):
    """Hospitalschwester: weißer Schleier, graue Tracht, Skapulier in Spielerfarbe"""
    robe(k, 0x8a8894, None, .0, guertel_=None, mitte=T); guertel(k, LEIN); heilertasche(k); stiefelbeine(k, 0x8a8894, LED2); schulterkragen(k, LEIN, .145, .42); kopf(k, 0xf0c8a4, None, None, haare=False); kopftuch(k, LEIN, None, .2); arme(k, 'locker', lambda k, H: heilstab(k, H, .68, 'krumm'), korb, c=0x8a8894, auf=LEIN, haut=0xf0c8a4, schiene=None)
def bannerm(k): kettenhemd(k, KETTE, .18, None); lrock(k); umhang(k, LEIN, .24); beine(k, STAHL2, LED2, STAHL); kopf(k, HAUT, None, 'schnurr', haare=False); spitzhelm(k, STAHL, GOLD); arme(k, 'steht', lambda k, H: banner(k, H, 'zungen', .46, .5, lilie(.17)), horn, c=KETTE, auf=T, schiene=STAHL)
def gunner(k): hemd(k, WEIN); steppwams(k, WEIN, GOLD, .18); lederpanzer(k, KOLLER); schaerpe(k, T); patronengurt(k, 1); pluderhose(k, T, LED2, False); kopf(k, HAUT, None, 'voll', haare=False); eisenhut(k); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HOLZ), None, c=WEIN, auf=T)
def rock_(k, c, riemen_='kreuz', hose=LEIN, gam=None, **kw): uniformrock(k, c, T, GOLD, riemen_, WEISS, **kw); stiefelbeine(k, hose, SCHWARZ, None, None, gam)
def musk(k):
    """Linieninfanterist des Königs: heller Rock, Aufschläge in Spielerfarbe, Dreispitz"""
    rock_(k, GRAUW, 'kreuz', T, LEIN); tasche(k, 1); kopf(k, HAUT, None, 'schnurr', haare=False); haar(k, 'zopf', None, T); dreispitz(k, 0x2a2528, GOLD, WEISS); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=GRAUW, auf=T, schiene=None)
def skirm(k): rock_(k, GRUEN, 'einzel', GRUEN, 0x2a2528, schoesse=False); pulverhorn(k); tasche(k, 1); kopf(k, HAUT2, None, 'voll', haare=False); tschako(k, 0x2a2528, GOLD, OCKER, T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail', HOLZ), None, c=GRUEN, auf=T, schiene=None, beide=lambda k, s: epaulette(k, s, OCKER))
def gren(k): rock_(k, NAVY, 'einzel', LEIN, 0x2a2528); schaerpe(k, T); kopf(k, HAUT, None, 'voll', haare=False); fellmuetze(k, 0x3a2c24, M_GOLD, T, .28); arme(k, 'wurf', granate, None, c=NAVY, auf=T, schiene=None, beide=lambda k, s: epaulette(k, s, WEIN))
def drag(k): ross(k, 0xa8683a, 0x3a281c, GOLD, .2); holster(k); reiter_(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner'), None, lambda k: (uniformrock(k, GRUEN, T, GOLD, 'einzel', WEISS, schoesse=False), schaerpe(k, T)), lambda k: (kopf(k, HAUT, None, 'schnurr', haare=False), raupenhelm(k, M_GOLD, GOLD, 0x1d1512, T)), LEIN, SCHWARZ, c=GRUEN, auf=T, schiene=None)
def keg(k): hemd(k, LEIN); hemdrock(k, WEIN, None) if 0 else schoss(k, WEIN, .17, .13, .29, 7, .04, T); guertel(k, LED2); schuerze(k, LED3, .1, .09); riemen(k, 1); beine(k, BRAUN, LED2); halstuch(k, T); kopf(k, HAUT, None, 'schnurr', haare=False); haar(k, 'kurz'); kappi(k, T, LED2, .18); arme(k, 'fass', None, None, c=LEIN, auf=T); pulverfass(k)
def guard(k):
    """Alte Garde: Bärenfellmütze mit rotem Stutz, dunkelblauer Rock, weiße Weste, rote Epauletten, Ohrring und grauer Bart"""
    rock_(k, NAVY, 'kreuz', WEISS, WEISS, weste=WEISS); schaerpe(k, T); tornister(k, LED3, T); kopf(k, HAUT, None, 'schnurr', haare=False); haar(k, 'zopf', 0xd8d4cc, T); fellmuetze(k, 0x241e20, M_GOLD, 0xb8342c, .32); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=NAVY, auf=T, hand=WEISS, schiene=None, beide=lambda k, s: epaulette(k, s, 0xb8342c))
def rep(k):
    """Graublauer Mantel mit hochgeknöpften Schößen, Helm mit Kamm"""
    feldmantel(k, HORIZ, .09, GOLD, T, LED2); patronengurt(k, 1, LED2); tornister(k, LED2, T); stiefelbeine(k, HORIZ, LED2, None, None, 0x7d8ea0); kopf(k, HAUT, None, 'voll', haare=False)
    with im_kopf(k): dreh(k, 0x7f93a6, [(.118, .104), (.12, .112), (.092, .124), (.088, .15), (.06, .182), (0, .194)], q(22, 10), mt(0x7f93a6), g=(.75, 1.15)); rohr(k, 0x7f93a6, [(0, .15, .084, .009, .009), (0, .196, .04, .011, .012), (0, .204, -.02, .011, .012), (0, .16, -.085, .009, .009)], q(8, 5), q(3, 1), up=(1, 0, 0)); scheibe(k, T, (0, .145, .09), .022, .012, -.2)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier'), None, c=HORIZ, auf=T, schiene=None)
def cuir(k):
    """Kürassier: blanker Panzer über dunkelblauem Rock, Helm mit Rosshaarschweif"""
    pferd(k, 0x3a2822, 0x181012); decke(k, T, GOLD, .25, 0, .11, -.25); brustgurt(k, LED2, GOLD); holster(k); sattel(k); reiter_(k, 'zuegel', lambda k, H: schwert(k, H, .54, 'gerade', parier=GOLD, an=.55), None, lambda k: (uniformrock(k, NAVY, T, GOLD, None, schoesse=False, revers=False), kuerass(k, STAHL, GOLD, False), schaerpe(k, T)), lambda k: (kopf(k, HAUT, None, 'schnurr', haare=False), raupenhelm(k, STAHL, GOLD, 0x1d1512, T)), WEISS, SCHWARZ, c=NAVY, auf=T, hand=WEISS, schiene=None, beide=lambda k, s: epaulette(k, s, 0xb8342c))
VOULGE = [(-.02, -.12), (.03, -.12), (.07, -.06), (.085, .08), (.07, .22), (.01, .36), (-.018, .2)]
def voulge(k, H):
    stange(k, H, 'nadel', .84, .28, quaste=T)
    with wichtig(k): platte(k, STAHL, [(x * 1.35, y) for x, y in VOULGE], .018, (H[0] + .005, H[1] + .52, H[2] + .01), (0, -.35, 0), m=mt(STAHL)); [reif_(k, H, y) for y in (.43, .56)]
def reif_(k, H, y): dreh(k, STAHL2, [(.02, H[1] + y), (.02, H[1] + y + .03)], 7, mt(STAHL2), (H[0], 0, H[2]))
def voulgier(k): steppwams(k, WEIN, GOLD, .17); lrock(k); kuerass(k, STAHL, GOLD, False); brustlilie(k, .055, .4, .135); beine(k, LEIN, LED2, STAHL); kopf(k, HAUT, None, 'schnurr', haare=False); huegelhelm(k, STAHL, GOLD, None); arme(k, 'steht', voulge, None, c=WEIN, auf=T, schiene=STAHL)
def musketier(k):
    """Gardemusketier: Überwurf in Spielerfarbe mit weißem Lilienkreuz, Federhut, Stulpenstiefel, Spitzenkragen"""
    schoss(k, T, .12, .155, .29, 6, .05, GOLD); rumpf(k, T, offen=False, saum=GOLD) if 0 else hemdrock(k, T, GOLD); guertel(k, KOLLER); patronengurt(k, 1, KOLLER); stiefelbeine(k, WEIN, LED2, KOLLER); schulterkragen(k, LEIN, .115, .455, 9)
    with wichtig(k), k.at((0, .375, .12), 0, 1, -.1): platte(k, WEISS, [(-.016, -.085), (.016, -.085), (.016, .075), (-.016, .075)], .008, (0, 0, 0), m='v'); platte(k, WEISS, [(-.066, -.016), (.066, -.016), (.066, .016), (-.066, .016)], .009, (0, .005, 0), m='v'); [kugel(k, WEISS, p, .018, 5) for p in ((.07, .005, 0), (-.07, .005, 0), (0, -.09, 0))]
    kopf(k, HAUT, None, 'schnurr', haare=False); haar(k, 'lang'); schlapphut(k, 0x5a3a2a, T, WEISS, .165); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete'), None, c=LEIN, auf=T, hand=KOLLER, schiene=None)
FIG = volk(u_worker_f28=worker0, u_worker_f28_1=worker1, u_spear_f28=spear0, u_spear_f28_1=spear1, u_sword_f28=sword0, u_sword_f28_1=sword1, u_archer_f28=archer0, u_archer_f28_1=archer1, u_xbow_v28=xbow, u_scout_f28=scout, u_rider_f28=rider0, u_rider_f28_1=rider1, u_knight_f28=knight, u_healer_f28=healer, u_banner_f28=bannerm, u_gunner_f28=gunner, u_musk_v28=musk, u_skirm_v28=skirm, u_gren_v28=gren, u_drag_f28=drag, u_keg_f28=keg, u_guard_v28=guard, u_rep_f28=rep, u_cuir_v28=cuir, u_sp28a_v28=voulgier, u_sp28b_v28=musketier, u_f28=gendarm)
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(28, FIG)
