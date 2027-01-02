# Neuer Bildstil, Truppen der Engländer (Volk 29): Langbögen so hoch wie ein Mann, Waffenröcke in Spielerfarbe mit weißem Kreuz, Eisenhüte und blanke Helme, Hippen; später breite Hüte, rote Röcke mit weißen Kreuzriemen, grüne Jäger, Garde mit Bärenfellmütze, Khaki und Tellerhelm
#   Ansehen: Blender -b --factory-startup --python bannermark/blender/stilf_29.py -- bild.png [fern] [musk …]
#   Bauen:   Blender -b --factory-startup --python bannermark/blender/stilf_29.py      danach: node bannermark/tools/pack.mjs st29 sh29
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
from stilf_14 import zpl, reiter_
from stilextra_nordwest import ROSEN
S.GOLD = M_GOLD
RED, BUFF, GRUEN, KHAKI, LEIN, BRAUN, DUNKEL, EIBE = 0xb03028, 0xcaa468, 0x3f5a3c, 0xa8966a, 0xefe6cf, 0x7a5638, 0x33373f, 0xa8703a
def loewe(s=.1): return lambda k: [zpl(k, P, M_GOLD if i == 2 else c, s * .95, .008 + i * .006) for i, (P, c) in enumerate(ROSEN)]
def kreuz_(k, y=.385, z=.117, s=1., c=WEISS, d=.008):
    """Georgskreuz auf der Brust"""
    with wichtig(k): platte(k, c, [(-.018, -.085), (.018, -.085), (.018, .085), (-.018, .085)], d, (0, y, z), (-.1, 0, 0), m=mt(c)); platte(k, c, [(-.07, -.017), (.07, -.017), (.07, .017), (-.07, .017)], d, (0, y + .02, z + .001), (-.1, 0, 0), m=mt(c))
def livree(k, c2=WEISS, saum=.17):
    """Waffenrock in Spielerfarbe mit weißem Kreuz und Saum"""
    hemdrock(k, T, c2); guertel(k, LED2); kreuz_(k)
def langbogen(k, H, L=.5): bogen(k, H, L)
def pfeile(k, n=5):
    """Pfeilbündel im Gürtel, Federn nach oben"""
    with wichtig(k): [(strang(k, EIBE, [(.1 + i * .008, .16, .07 - i * .012), (.125 + i * .012, .37, .05 - i * .018)], .005, 4), kugel(k, WEISS, (.125 + i * .012, .375, .05 - i * .018), (.01, .025, .01), 5)) for i in range(n)]
def bundhaube(k, c=LEIN): kopftuch(k, c, None, .01) if 0 else kappi(k, c, None, .165, c)
def worker0(k): hemd(k, BRAUN); schoss(k, BRAUN, .17, .13, .29, 7, .04, T); guertel(k, LED2); beine(k, LEIN, LED2, LED); halstuch(k, T); kopf(k, HAUT, None, 'voll', haare=False); schlapphut(k, 0xd9b76a, T, None, .15); arme(k, 'haengt', None, None, c=LEIN, schiene=None)
def worker1(k):
    """Frau in Tudortracht: Mieder, Schürze, weiße Haube"""
    robe(k, 0x7d4a3c, T, .02, LEIN); schoss(k, 0x7d4a3c, .07, .15, .3, 8, .03, T); schuerze(k, LEIN, .05, .1); guertel(k, T); halstuch(k, LEIN); stiefelbeine(k, LEIN, LED2); kopf(k, 0xf0c8a4, None, None, haare=False); kopftuch(k, LEIN, T, .03); arme(k, 'haengt', None, None, c=LEIN, auf=T, haut=0xf0c8a4, schiene=None)
def spear0(k): livree(k); beine(k, BRAUN, LED2); kopf(k, HAUT, None, 'schnurr', haare=False); eisenhut(k); arme(k, 'steht', lambda k, H: stange(k, H, 'blatt', .96), lambda k, H: schild(k, (-.05, H[1], H[2] + .05), 'wappen', (.14, .17), -.4, -.1, muster('kreuz', T, WEISS), LED, .03, None), c=LEIN)
def spear1(k): steppwams(k, LEIN, LED3, .15); livree(k); kettenhemd(k, KETTE, .2, None) if 0 else schulterkragen(k, KETTE, .15, .42); beine(k, DUNKEL, LED2, STAHL); kopf(k, HAUT2, None, 'voll', haare=False); nasenhelm(k, STAHL, GOLD, False, True, .18); arme(k, 'steht', lambda k, H: stange(k, H, 'fluegel', 1.1, quaste=T), lambda k, H: schild(k, (-.05, H[1], H[2] + .05), 'wappen', (.155, .2), -.4, -.1, muster('glatt', T), M_GOLD, .035, None, loewe(.1)), c=KETTE, auf=T, schiene=STAHL)
def sword0(k): hemd(k, LEIN); kettenhemd(k, KETTE, .17, T); guertel(k, LED2); riemen(k, 1); beine(k, BRAUN, LED2); kopf(k, HAUT, None, 'voll', haare=False); nasenhelm(k, STAHL, GOLD, True, True); arme(k, 'steht', lambda k, H: schwert(k, H, .4, 'gerade', parier=GOLD), lambda k, H: schild(k, (-.05, H[1] - .02, H[2] + .05), 'tropfen' if 'tropfen' in FORMEN else 'wappen', (.13, .21), -.4, -.1, muster('andreas' if 0 else 'kreuz', T, WEISS), LED, .035), c=KETTE)
def sword1(k):
    """Ritter zu Fuß: Plattenharnisch, Waffenrock mit Löwen, geschlossener Helm"""
    kettenhemd(k, KETTE, .15, None); hemdrock(k, T, GOLD); guertel(k, LED2); beine(k, STAHL, STAHL, GOLD, True); kopf(k, HAUT, None, None, haare=False); topfhelm(k); arme(k, 'steht', lambda k, H: schwert(k, H, .48, 'breit', parier=GOLD), lambda k, H: schild(k, (-.05, H[1], H[2] + .05), 'wappen', (.15, .19), -.4, -.1, muster('viertel', T, RED), M_GOLD, .035, None, loewe(.1)), c=STAHL, schiene=GOLD, hand=STAHL)
def archer0(k): hemd(k, GRUEN); schoss(k, GRUEN, .17, .13, .29, 7, .04, T); guertel(k, LED2); koecher(k); riemen(k, 1); beine(k, BRAUN, LED2); kapuze(k, T, True, .08); kopf(k, HAUT, None, 'voll', haare=False); arme(k, 'bogen', pfeil, lambda k, H: bogen(k, H, .38), c=GRUEN, schiene=LED)
def archer1(k): steppwams(k, LEIN, LED3, .18); livree(k); koecher(k); beine(k, DUNKEL, LED2); kopf(k, HAUT2, None, 'schnurr', haare=False); huegelhelm(k, STAHL, STAHL2, None); arme(k, 'bogen', pfeil, lambda k, H: bogen(k, H, .4), c=LEIN, auf=T, schiene=LED)
def xbow(k): steppwams(k, BUFF, T, .17); guertel(k, LED2); tasche(k, 1); beine(k, BRAUN, LED2); schulterkragen(k, T, .155, .42, 9); kopf(k, HAUT, None, 'voll', haare=False); eisenhut(k); arme(k, 'armbrust', armbrust, None, c=BUFF, auf=T)
def ross(k, c=0x6e4a30, m=0x2a1c16, saum=WEISS, l=.18, z=0): pferd(k, c, m); decke(k, T, saum, l, z); brustgurt(k, LED2, GOLD); sattel(k)
def scout(k): pferd(k, 0xb07a48, 0x3a281c); decke(k, T, LEIN, .14); satteltaschen(k, LED3, T); sattel(k); reiter_(k, 'zuegel', lambda k, H: horn(k, H, s=1.3), None, lambda k: (hemd(k, GRUEN), lederpanzer(k, LED), umhang(k, T, .3)), lambda k: (kopf(k, HAUT, None, 'schnurr', haare=False), barett(k, GRUEN, WEISS, T)), BRAUN, c=GRUEN)
def rider0(k): ross(k); reiter_(k, 'reiter', lambda k, H: stange(k, H, 'blatt', 1.02), lambda k, H: schild(k, (-.1, H[1], H[2]), 'wappen', (.12, .15), -1.05, -.1, muster('kreuz', T, WEISS), LED, .03, None), lambda k: (kettenhemd(k, KETTE, .2, T), riemen(k, 1)), lambda k: (kopf(k, HAUT, None, 'voll', haare=False), nasenhelm(k, STAHL, GOLD, True, True)), BRAUN, c=KETTE)
def rider1(k): ross(k, 0x4a3226, 0x1f1612, GOLD, .22); reiter_(k, 'reiter', lambda k, H: stange(k, H, 'lang', 1.16, quaste=T), lambda k, H: schild(k, (-.1, H[1], H[2]), 'wappen', (.13, .16), -1.05, -.1, muster('glatt', T), M_GOLD, .03, None, loewe(.085)), lambda k: (kettenhemd(k, KETTE, .2, GOLD), kuerass(k, STAHL, T)), lambda k: (kopf(k, HAUT, None, None, haare=False), huegelhelm(k, STAHL, GOLD, T)), STAHL2, c=STAHL2, auf=T, schiene=STAHL)
def knight(k):
    """Ritter mit langer Rossdecke in Spielerfarbe, Löwenschild und Kranz auf dem Helm"""
    pferd(k, 0xe4dfd6, 0xb8b0a4); decke(k, T, GOLD, .3, 5, .13, -.27); brustgurt(k, T, GOLD, WEISS); rossstirn(k, STAHL); sattel(k)
    reiter_(k, 'reiter', lambda k, H: stange(k, H, 'nadel', 1.28, .3, quaste=T), lambda k, H: schild(k, (-.1, H[1], H[2]), 'wappen', (.135, .17), -1.05, -.1, muster('viertel', T, RED), M_GOLD, .03, None, loewe(.09)), lambda k: (kettenhemd(k, KETTE, .2, GOLD), hemdrock(k, T, GOLD), umhang(k, RED, .28)), lambda k: (kopf(k, HAUT, None, None, haare=False), topfhelm(k), im_busch(k)), STAHL, c=STAHL, schiene=GOLD)
def im_busch(k):
    with im_kopf(k): busch_(k, T, .2)
def healer(k):
    """Mönch: dunkle Kutte, Skapulier in Spielerfarbe, Haarkranz"""
    robe(k, 0x5a4438, None, .0, guertel_=None, mitte=T); guertel(k, LEIN); heilertasche(k); stiefelbeine(k, 0x5a4438, LED2); schulterkragen(k, 0x5a4438, .15, .41); kopf(k, HAUT, None, None, haare=False); haar(k, 'glatze'); arme(k, 'locker', lambda k, H: heilstab(k, H, .68, 'kreuz'), korb, c=0x5a4438, schiene=None)
def bannerm(k): kettenhemd(k, KETTE, .2, GOLD); hemdrock(k, T, GOLD); guertel(k, LED2); beine(k, STAHL2, LED2, STAHL); umhang(k, RED, .24); kopf(k, HAUT, None, 'voll', haare=False); nasenhelm(k, STAHL, GOLD, False, True, .18); arme(k, 'steht', lambda k, H: banner(k, H, 'quer', .46, .5, loewe(.17)), horn, c=KETTE, auf=T, schiene=STAHL)
def gunner(k): hemd(k, LEIN); steppwams(k, T, LEIN, .17); lederpanzer(k, LED); patronengurt(k, 1); pluderhose(k, BRAUN, LED2, False); kopf(k, HAUT, None, 'voll', haare=False); morion(k, STAHL, GOLD, T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HOLZ), None, c=T)
def musk(k):
    """Musketier der Bürgerkriege: Lederkoller, Spitzenkragen, breiter Hut"""
    uniformrock(k, BUFF, T, GOLD, None, schoesse=True, revers=False); patronengurt(k, 1); schaerpe(k, T); pluderhose(k, 0x6a5240, LED2, False); schulterkragen(k, WEISS, .12, .45, 9); kopf(k, HAUT, None, 'schnurr', haare=False); haar(k, 'lang'); schlapphut(k, 0x3a302a, T, T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete'), None, c=BUFF, auf=T)
def skirm(k):
    """Jäger in Dunkelgrün mit schwarzem Lederzeug und Tschako"""
    uniformrock(k, GRUEN, T, STAHL, 'einzel', DUNKEL, schoesse=False); pulverhorn(k); tasche(k, 1); stiefelbeine(k, GRUEN, SCHWARZ); kopf(k, HAUT, None, 'schnurr', haare=False); tschako(k, DUNKEL, STAHL, None, T, .2); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail', HOLZ), None, c=GRUEN, auf=T, schiene=None)
def rotrock(k, riemen_='kreuz', hose=0xe6dfce, gam=0x2c2a2c, **kw): uniformrock(k, RED, T, GOLD, riemen_, WEISS, **kw); stiefelbeine(k, hose, SCHWARZ, None, None, gam)
def gren(k): rotrock(k, 'einzel'); schaerpe(k, T); tasche(k, 1); kopf(k, HAUT2, None, 'schnurr', haare=False); grenadiermuetze(k, T, GOLD, RED, .29); arme(k, 'wurf', granate, None, c=RED, auf=T, schiene=None, beide=lambda k, s: epaulette(k, s, WEISS))
def drag(k): ross(k, 0x4a3226, 0x1f1612, WEISS, .2); holster(k); reiter_(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner'), None, lambda k: (uniformrock(k, 0x2f3f5c if 0 else RED, T, GOLD, 'einzel', WEISS, schoesse=False), schaerpe(k, T)), lambda k: (kopf(k, HAUT, None, 'schnurr', haare=False), raupenhelm(k, 0x2c2a2c, GOLD, None or 0x1d1512, T)), 0xe6dfce, SCHWARZ, c=RED, auf=T, schiene=None)
def keg(k): hemd(k, LEIN); lederpanzer(k, LED2); guertel(k, LED2); schuerze(k, LED3, .1, .09); beine(k, BRAUN, LED2); halstuch(k, T); kopf(k, HAUT, None, 'voll', haare=False); kopftuch(k, T, None, .05); arme(k, 'fass', None, None, c=LEIN, auf=T); pulverfass(k)
def guard(k):
    """Fußgarde: hohe Bärenfellmütze, roter Rock, Schärpe in Spielerfarbe, dunkle Hose mit Biese"""
    uniformrock(k, RED, T, GOLD, 'kreuz', WEISS, schoesse=True); schaerpe(k, T); stiefelbeine(k, 0x2a303c, SCHWARZ, None, RED); kopf(k, HAUT, None, 'schnurr', haare=False); fellmuetze(k, 0x1f1c20, GOLD, None, .34, GOLD); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=RED, auf=T, hand=WEISS, schiene=None, beide=lambda k, s: epaulette(k, s, T))
def tellerhelm(k, c=0x8a8054):
    with im_kopf(k): dreh(k, c, [(.15, .112), (.155, .118), (.1, .135), (.085, .165), (.045, .185), (0, .19)], q(20, 10), mt(c), g=(.8, 1.1)); reifband(k, T, .104, .128, .012)
def rep(k): feldmantel(k, KHAKI, .1, GOLD, T, LED2); patronengurt(k, 1, LED); tornister(k, LED3, T); stiefelbeine(k, KHAKI, LED2, None, None, 0xc2b083); kopf(k, HAUT, None, 'schnurr', haare=False); tellerhelm(k); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier'), None, c=KHAKI, auf=T, schiene=None)
def cuir(k):
    """Leibgarde zu Pferd: Rappe, blanker Kürass über rotem Rock, Helm mit Federbusch"""
    pferd(k, 0x2e2826, 0x161213); decke(k, T, GOLD, .25, 0, .11, -.25); brustgurt(k, WEISS, GOLD); holster(k); sattel(k); reiter_(k, 'zuegel', lambda k, H: schwert(k, H, .52, 'gerade', parier=GOLD, an=.55), None, lambda k: (uniformrock(k, RED, T, GOLD, None, schoesse=False, revers=False), kuerass(k, STAHL, GOLD, False), schaerpe(k, T)), lambda k: (kopf(k, HAUT, None, 'schnurr', haare=False), zischaegge(k, STAHL, GOLD), im_busch(k)), WEISS, SCHWARZ, c=RED, auf=T, hand=WEISS, schiene=None, beide=lambda k, s: epaulette(k, s, GOLD))
def langbogner(k):
    """Langbogenschütze von Azincourt: Bogen so hoch wie er selbst, Pfeile im Gürtel, Waffenrock halb weiß, halb Spielerfarbe"""
    steppwams(k, LEIN, LED3, .16); livree(k); pfeile(k); beine(k, RED, LED2); schulterkragen(k, KETTE, .15, .42); kopf(k, HAUT, None, 'schnurr', haare=False); huegelhelm(k, STAHL, STAHL2, None); arme(k, 'bogen', pfeil, langbogen, c=LEIN, auf=T, schiene=LED2); scheide(k, M_GOLD) if 0 else None
HIPPE = [(-.018, -.06), (.02, -.06), (.03, .02), (.05, .07), (.1, .07), (.125, .03), (.12, .12), (.07, .14), (.045, .15), (.03, .21), (.012, .34), (-.004, .2), (-.016, .15), (-.075, .135), (-.022, .1)]
def hippe(k, H):
    """Englische Hippe: breite Klinge mit Haken vorn, Dorn hinten und Spitze oben"""
    stange(k, H, 'nadel', .98, .28, quaste=T)
    with wichtig(k): platte(k, STAHL, [(x * 1.25, y * 1.1) for x, y in HIPPE], .016, (H[0], H[1] + .6, H[2] + .01), (0, -.35, 0), m=mt(STAHL))
def hippner(k): steppwams(k, LEIN, LED3, .15); livree(k); kuerass(k, STAHL, T, False); kreuz_(k, .39, .135); beine(k, RED, LED2, STAHL); kopf(k, HAUT, None, 'voll', haare=False); eisenhut(k); arme(k, 'steht', hippe, None, c=LEIN, auf=T, schiene=STAHL)
def redcoat(k): rotrock(k); tornister(k, LED3, T); kopf(k, HAUT, None, None, haare=False); haar(k, 'zopf', 0xe6e0d4, T); dreispitz(k, 0x221e20, WEISS, T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=RED, auf=T, schiene=None)
FIG = volk(u_worker_f29=worker0, u_worker_f29_1=worker1, u_spear_f29=spear0, u_spear_f29_1=spear1, u_sword_f29=sword0, u_sword_f29_1=sword1, u_archer_f29=archer0, u_archer_f29_1=archer1, u_xbow_v29=xbow, u_scout_f29=scout, u_rider_f29=rider0, u_rider_f29_1=rider1, u_knight_f29=knight, u_healer_f29=healer, u_banner_f29=bannerm, u_gunner_f29=gunner, u_musk_v29=musk, u_skirm_v29=skirm, u_gren_v29=gren, u_drag_f29=drag, u_keg_f29=keg, u_guard_v29=guard, u_rep_f29=rep, u_cuir_v29=cuir, u_sp29a_v29=hippner, u_sp29b_v29=redcoat, u_f29=langbogner)
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(29, FIG)
