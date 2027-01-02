# Neuer Bildstil, Truppen der Schotten (Volk 25): Kilt und Plaid im Karo der Spielerfarbe, blaue und rote Haare wild, Bonnets mit Feder, nackte Knie, genagelte Rundschilde, Breitschwert, Claymore und Lochaber-Axt, sehr lange Schiltron-Speere, Dudelsack; spät Hochlandregimenter mit Bärenfellmütze
#   Ansehen: Blender -b --factory-startup --python bannermark/blender/stilf_25.py -- bild.png [fern] [musk …]
#   Bauen:   Blender -b --factory-startup --python bannermark/blender/stilf_25.py      danach: node bannermark/tools/pack.mjs st25 sh25
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
from stilf_14 import zpl, reiter_
S.GOLD = M_GOLD
LEINW, SAFRAN, MOOS, HEIDE, HELL, GRAUW, DUNK, TAR = 0xefe6cd, 0xdca648, 0x66764a, 0x7d5c84, 0xf3cfb0, 0x8a8f98, 0x38424e, 0x26323c
DISTEL = [(-.03, -.12), (.03, -.12), (.03, -.05), (.09, -.07), (.06, .0), (.075, .03), (.05, .055), (.09, .13), (.03, .1), (0, .15), (-.03, .1), (-.09, .13), (-.05, .055), (-.075, .03), (-.06, .0), (-.09, -.07), (-.03, -.05)]
def andreas_(k, r=.1, c=WEISS, d=.012): [platte(k, c, [(-r * .2, -r), (r * .2, -r), (r * .2, r), (-r * .2, r)], d, (0, 0, 0), (0, 0, s * .8), m='v') for s in (1, -1)]
def targe(k, H, r=.155, art='ringe', c2=LED, reiten=False):
    """Genagelter Rundschild mit Dorn"""
    schild(k, (-.1, H[1], H[2]) if reiten else (-.045, H[1], H[2] + .05), 'rund', (r, r), -1.05 if reiten else -.4, -.1, muster(art, T, c2, T), LED, .035, M_GOLD, lambda k: (dreh(k, STAHL, [(.014, .02), (0, .09)], 7, r=(PI / 2, 0, 0)), q(1, 0) and [kugel(k, M_GOLD, (math.sin(a) * r * .62, math.cos(a) * r * .62, -.012), .01, 4) for a in [i / 6 * TAU for i in range(6)]]))
def kilt(k, c3=WEISS, y=.13): karorock(k, T, TAR, c3, y)
def plaid(k, s=1, l=.28):
    """Plaid: breite Karobahn über Brust und Schulter, hinten lang herab, mit Nadel"""
    riemen(k, s, T, .05, o=.014); riemen(k, s, TAR, .014, o=.021); tuch(k, T, lambda u, v: (s * (-.02 - .12 * u), .47 - l * v, -.125 - .03 * v - .012 * math.sin(u * 7)), q(3, 2), q(2, 1)); q(1, 0) and tuch(k, TAR, lambda u, v: (s * (-.07 - .02 * u), .47 - l * v, -.131 - .03 * v - .005), 1, 1); kugel(k, M_GOLD, (-s * .062, .455, .11), .017, 5)
def waden(k, haut=HELL, strumpf=LEINW): beine(k, haut, LED2, strumpf)
def bonnet(k, feder=None, band=ROT, c=DUNK):
    """Flaches blaues Barett mit rotem Bommel, Kokarde in Spielerfarbe"""
    barett(k, c, feder, band)
    with im_kopf(k): kugel(k, T, (.0, .19, 0), .024, 8, mt(T)); scheibe(k, T, (-.06, .135, .075), .024, .012, 0, -.6)
def grund_(k, c=SAFRAN, y=.13): hemd(k, c); kilt(k, y=y); guertel(k, LED2); waden(k)
def worker0(k): hemd(k, LEINW); kilt(k); guertel(k, LED2); waden(k); kopf(k, HELL, None, 'voll', haare=False); bonnet(k, None); arme(k, 'haengt', None, None, c=LEINW, haut=HELL, schiene=None)
def worker1(k):
    """Frau mit Arisaid: helles Überwurftuch mit Karorand, Haube"""
    robe(k, 0x8a4a42, T, .03, LEINW, guertel_=None); schoss(k, 0x8a4a42, .1, .15, .3, 8, .03, T); schuerze(k, LEINW, .055, .1); guertel(k, LED2); plaid(k, 1, .3); stiefelbeine(k, LEINW, LED2); kopf(k, HELL, None, None, haare=False); haar(k, 'zopf', band=T); kopftuch(k, LEINW, T, .08); arme(k, 'haengt', None, None, c=LEINW, auf=T, haut=HELL, schiene=None)
def spear0(k): grund_(k); plaid(k); kopf(k, HELL, None, 'voll', haare=False); haar(k, 'lang'); arme(k, 'steht', lambda k, H: stange(k, H, 'blatt', 1.04), lambda k, H: targe(k, H, .145), c=SAFRAN, haut=HELL)
def spear1(k): hemd(k, SAFRAN); kilt(k); steppwams(k, LEINW, LED3, .2); guertel(k, LED2); plaid(k); waden(k); kopf(k, HAUT, None, 'voll', haare=False); eisenhut(k); arme(k, 'steht', lambda k, H: stange(k, H, 'breit', 1.18, quaste=T), lambda k, H: targe(k, H, .165, 'sonne'), c=LEINW, auf=T, schiene=LED)
def sword0(k): hemd(k, LEINW); kilt(k); guertel(k, LED2); plaid(k); waden(k, HELL, ROT); kopf(k, HELL, None, 'schnurr', haare=False); bonnet(k, None); arme(k, 'steht', lambda k, H: schwert(k, H, .38, 'gerade', parier=M_GOLD), lambda k, H: targe(k, H, .15), c=LEINW, haut=HELL)
def sword1(k):
    """Claymore: Zweihänder mit schrägen Parierstangen, Kettenhemd über dem Kilt"""
    hemd(k, KETTE); kilt(k); kettenhemd(k, KETTE, .24, T); guertel(k, LED2); plaid(k); waden(k, HELL, T); kopf(k, HELL, None, 'voll', haare=False); nasenhelm(k, STAHL, GOLD, True, False, .2)
    def claymore(k, H): zweihaender(k, H, .68); [rohr(k, M_GOLD, [(H[0] + s * .01, H[1] + .05, H[2] + .035, .01, .01), (H[0] + s * .075, H[1] + .1, H[2] + .06, .012, .012)], 6, 1) for s in (1, -1)]
    arme(k, 'steht', claymore, None, c=KETTE, haut=HELL, schiene=LED, beide=lambda k, s: schulterfell(k, s, FELL_BRAUN))
def archer0(k): grund_(k, MOOS); koecher(k); riemen(k, 1); kopf(k, HELL, None, 'schnurr', haare=False); bonnet(k, None); arme(k, 'bogen', pfeil, lambda k, H: bogen(k, H, .36), c=MOOS, haut=HELL, schiene=LED)
def archer1(k): grund_(k, LEINW); lederpanzer(k, LED); plaid(k); koecher(k); kopf(k, HAUT2, None, 'voll', haare=False); bonnet(k, FELL_HELL); arme(k, 'bogen', pfeil, lambda k, H: bogen(k, H, .41), c=LEINW, auf=T, schiene=LED2)
def xbow(k): hemd(k, LEINW); kilt(k); steppwams(k, SAFRAN, T, .21); guertel(k, LED2); tasche(k, 1); waden(k, HELL, ROT); kopf(k, HELL, None, 'voll', haare=False); eisenhut(k); arme(k, 'armbrust', armbrust, None, c=SAFRAN, auf=T, haut=HELL)
def ross(k, c=0x8a8078, m=0x3a3430, l=.17): pferd(k, c, m); decke(k, T, WEISS, l, 0); q(1, 0) and decke(k, TAR, None, l * .35, 0, .06, -.14); brustgurt(k, LED2, GOLD); sattel(k)
def scout(k): pferd(k, 0x9a8672, 0x4a3c30); decke(k, MOOS, T, .15); satteltaschen(k, LED3, T); sattel(k); reiter_(k, 'zuegel', lambda k, H: horn(k, H, s=1.3), None, lambda k: (hemd(k, LEINW), kilt(k, y=.2), plaid(k, 1, .24)), lambda k: (kopf(k, HELL, None, None, haare=False), bonnet(k, WEISS)), MOOS, c=LEINW, haut=HELL)
def rider0(k): ross(k); reiter_(k, 'reiter', lambda k, H: stange(k, H, 'blatt', 1.0), lambda k, H: targe(k, H, .14, reiten=True), lambda k: (hemd(k, SAFRAN), lederpanzer(k, LED), plaid(k, 1, .24)), lambda k: (kopf(k, HELL, None, 'voll', haare=False), bonnet(k, None)), GRAUW, c=SAFRAN, auf=T, haut=HELL)
def rider1(k):
    """Border Reiver: Eisenhut, Brustpanzer über Lederwams, Lanze"""
    ross(k, 0x5c4c40, 0x241c18, .2); reiter_(k, 'reiter', lambda k, H: stange(k, H, 'lang', 1.1, quaste=T), lambda k, H: targe(k, H, .15, 'sonne', reiten=True), lambda k: (steppwams(k, LED3, LED2, .2), kuerass(k, STAHL, T, False), plaid(k, 1, .24)), lambda k: (kopf(k, HAUT, None, 'voll', haare=False), morion(k, STAHL, GOLD, T)), LED3, c=LED3, auf=T)
def knight(k):
    pferd(k, 0xc9c4ba, 0x8a857c); decke(k, T, GOLD, .28, 4, .12, -.25); brustgurt(k, LED2, GOLD, T); rossstirn(k, STAHL); sattel(k)
    reiter_(k, 'reiter', lambda k, H: stange(k, H, 'breit', 1.26, .3, quaste=T), lambda k, H: schild(k, (-.1, H[1], H[2]), 'wappen', (.13, .16), -1.05, -.1, muster('glatt', T), M_GOLD, .03, None, lambda k: andreas_(k, .095)), lambda k: (kettenhemd(k, KETTE, .2, GOLD), hemdrock(k, T, WEISS), umhang(k, LEINW, .3)), lambda k: (kopf(k, HAUT, None, None, haare=False), topfhelm(k)), KETTE, c=KETTE, auf=GOLD, schiene=STAHL)
def healer(k):
    """Culdeer-Mönch: helle Kutte, grauer Bart, Distelstab, Glocke"""
    robe(k, LEINW, T, .0, MOOS, guertel_=None); plaid(k, 1, .34); guertel(k, LED2); heilertasche(k); stiefelbeine(k, LEINW, LED2); kapuze(k, 0xd8cdb0, True, .06); kopf(k, HELL, None, 'voll', haare=False); arme(k, 'locker', lambda k, H: heilstab(k, H, .68, 'ast'), korb, c=LEINW, auf=T, haut=HELL, schiene=None)
def bannerm(k): hemd(k, LEINW); kilt(k); kettenhemd(k, KETTE, .24, T); guertel(k, LED2); plaid(k); waden(k, HELL, ROT); kopf(k, HELL, None, 'voll', haare=False); bonnet(k, WEISS, GOLD); arme(k, 'steht', lambda k, H: banner(k, H, 'fahne', .46, .32, lambda k: andreas_(k, .17, WEISS, .01)), horn, c=KETTE, auf=T, schiene=LED, haut=HELL)
def gunner(k): hemd(k, SAFRAN); kilt(k); lederpanzer(k, LED); riemen(k, 1, T); pulverhorn(k); waden(k); kopf(k, HAUT, None, 'voll', haare=False); bonnet(k, None); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HOLZ), None, c=SAFRAN, auf=T)
HROCK = 0xa8342c
def regiment(k, rock, auf=T, riemen_='kreuz', **kw): uniformrock(k, rock, auf, GOLD, riemen_, WEISS, schoesse=False, l=.05, **kw); kilt(k); waden(k, HELL, WEISS)
def musk(k): regiment(k, DUNK, T); tasche(k, 1); plaid(k, 1, .24); kopf(k, HELL, None, 'schnurr', haare=False); bonnet(k, None, T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=DUNK, auf=T, haut=HELL, schiene=None)
def skirm(k): hemd(k, MOOS); kilt(k); fellweste(k, FELL_BRAUN); patronengurt(k, 1, LED); pulverhorn(k); waden(k, HELL, MOOS); kopf(k, HAUT, None, 'voll', haare=False); bonnet(k, FELL_HELL, T, MOOS); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail', HOLZ), None, c=MOOS, auf=T, schiene=LED)
def gren(k): regiment(k, HROCK); tasche(k, 1); kopf(k, HELL, None, 'schnurr', haare=False); grenadiermuetze(k, T, GOLD, WEISS, .27); arme(k, 'wurf', granate, None, c=HROCK, auf=T, haut=HELL, schiene=None, beide=lambda k, s: epaulette(k, s, WEISS))
def drag(k): pferd(k, 0xb5b0a6, 0xe6e0d4); decke(k, T, WEISS, .2); holster(k); sattel(k); reiter_(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner'), None, lambda k: (uniformrock(k, GRAUW, T, GOLD, 'einzel', WEISS, schoesse=False), schaerpe(k, T)), lambda k: (kopf(k, HELL, None, 'schnurr', haare=False), schlapphut(k, DUNK, T, T)), LEINW, LED2, c=GRAUW, auf=T, haut=HELL)
def keg(k): nackt(k, HELL, None); kilt(k); guertel(k, LED2); riemen(k, 1, LED2); waden(k); kopf(k, HELL, None, 'voll', haare=False); haar(k, 'lang', band=T); arme(k, 'fass', None, None, c=HELL, haut=HELL, schiene=LED); pulverfass(k)
def guard(k):
    """Hochlandgarde: hohe Bärenfellmütze mit Federbusch, roter Rock, Kilt, Plaid"""
    regiment(k, HROCK); plaid(k, 1, .34); tasche(k, 1); kopf(k, HELL, None, 'schnurr', haare=False); fellmuetze(k, 0x2c2528, M_GOLD, T, .26); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=HROCK, auf=T, haut=HELL, hand=WEISS, schiene=None, beide=lambda k, s: epaulette(k, s, GOLD))
def rep(k): C = 0x8c8a62; hemd(k, C); kilt(k); feldmantel(k, C, .0, GOLD, T, LED2); patronengurt(k, 1); waden(k, HELL, C); tornister(k, LED2, T); kopf(k, HELL, None, 'schnurr', haare=False); bonnet(k, None, T, C); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HOLZ), None, c=C, auf=T, haut=HELL, schiene=None)
def cuir(k):
    """Scots Greys: Schimmel, roter Rock, hohe Bärenfellmütze, gerader Pallasch"""
    pferd(k, 0xd2d2d0, 0xf4f2ec); decke(k, T, GOLD, .23, 0, .11, -.24); brustgurt(k, LED2, GOLD); holster(k); sattel(k); reiter_(k, 'zuegel', lambda k, H: schwert(k, H, .5, 'gerade', an=.55), None, lambda k: (uniformrock(k, HROCK, T, GOLD, 'kreuz', WEISS, schoesse=False), schaerpe(k, T)), lambda k: (kopf(k, HELL, None, 'schnurr', haare=False), fellmuetze(k, 0x2c2528, M_GOLD, T, .24)), WEISS, SCHWARZ, c=HROCK, auf=T, haut=HELL, hand=WEISS, schiene=None, beide=lambda k, s: epaulette(k, s, GOLD))
def highland(k):
    """Hochlandkrieger im Ansturm: wilder Schopf, nackte Brust unter dem Plaid, blaue Streifen im Gesicht, Breitschwert mit Korb"""
    nackt(k, HELL, None); kilt(k); guertel(k, LED2); plaid(k, 1, .34); waden(k, HELL, LED); kopf(k, HELL, None, 'voll', haare=False); haar(k, 'lang')
    with im_kopf(k), wichtig(k): [platte(k, T, [(-.008, -.03), (.008, -.03), (.008, .03), (-.008, .03)], .006, (s * .046, .07, .076), (0, s * .55, 0), m=mt(T)) for s in (1, -1)]
    def korbschwert(k, H): schwert(k, H, .46, 'breit', parier=M_GOLD); kugel(k, M_GOLD, (H[0], H[1], H[2] + .012), (.036, .034, .036), q(10, 6))
    arme(k, 'steht', korbschwert, lambda k, H: targe(k, H, .165, 'sonne'), c=HELL, haut=HELL, schiene=LED, beide=lambda k, s: s < 0 and schulterfell(k, s, FELL_HELL))
def schiltron(k):
    """Stemmt den überlangen Speer schräg gegen Reiter"""
    hemd(k, SAFRAN); kilt(k); steppwams(k, LEINW, T, .22); guertel(k, LED2); plaid(k, 1, .24); waden(k, HELL, ROT); kopf(k, HELL, None, 'voll', haare=False); eisenhut(k); arme(k, 'steht', lambda k, H: stange(k, H, 'lang', 1.42, .3, r=.015, quaste=T, lehn=.72), None, c=LEINW, auf=T, haut=HELL)
def piper(k):
    """Dudelsackspieler: Sack unter dem linken Arm, drei Bordunpfeifen über der Schulter, Federmütze"""
    regiment(k, DUNK, T, None); plaid(k, 1, .36); kopf(k, HELL, None, 'schnurr', haare=False); fellmuetze(k, 0x2c2528, M_GOLD, T, .22)
    with wichtig(k):
        rohr(k, T, [(-.03, .33, .17, .02, .02), (-.09, .33, .13, .055, .05), (-.16, .33, .05, .075, .062), (-.2, .34, -.04, .05, .045), (-.21, .35, -.08, .01, .01)], q(12, 7), q(2, 1), 't', (.75, 1.12)); rohr(k, 0x2c211c, [(-.03, .33, .17, .009, .009), (.03, .24, .22, .009, .009), (.05, .2, .23, .016, .016)], 7, 1); rohr(k, 0x2c211c, [(-.07, .37, .14, .008, .008), (-.03, .5, .15, .007, .007), (0, .575, .125, .006, .006)], 6, 1)
        for i, (x, l) in enumerate(((-.19, .5), (-.235, .36), (-.27, .34))): rohr(k, 0x2c211c, [(x * .85, .36, -.02, .011, .011), (x - .01, .36 + l * .5, -.07, .012, .012), (x - .03, .36 + l, -.12, .014, .014)], 7, 1); [dreh(k, ELFEN, [(.014, -.01), (.019, 0), (.014, .01)], 7, p=(x * (.85 + .15 * 2 * t) - .03 * t, .36 + l * t, -.02 - .1 * t)) for t in (.45, .98)]
        tuch(k, T, lambda u, v: (-.2 - .09 * u, .74 - .07 * v, -.08 - .03 * u - .02 * math.sin(u * 5)), 3, 1)
    arme(k, 'locker', None, None, c=DUNK, auf=T, haut=HELL, schiene=None)
FIG = volk(u_worker_f25=worker0, u_worker_f25_1=worker1, u_spear_f25=spear0, u_spear_f25_1=spear1, u_sword_f25=sword0, u_sword_f25_1=sword1, u_archer_f25=archer0, u_archer_f25_1=archer1, u_xbow_v25=xbow, u_scout_f25=scout, u_rider_f25=rider0, u_rider_f25_1=rider1, u_knight_f25=knight, u_healer_f25=healer, u_banner_f25=bannerm, u_gunner_f25=gunner, u_musk_v25=musk, u_skirm_v25=skirm, u_gren_v25=gren, u_drag_f25=drag, u_keg_f25=keg, u_guard_v25=guard, u_rep_f25=rep, u_cuir_v25=cuir, u_sp25a_v25=schiltron, u_sp25b_v25=piper, u_f25=highland)
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(25, FIG)
