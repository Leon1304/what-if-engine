# Neuer Bildstil, Truppen der Preußen (Volk 31): Röcke in Spielerfarbe mit krapproten Aufschlägen, strohgelbe Westen, gepuderte Zöpfe, hohe Blechmützen der Grenadiere, Dreispitze mit weißer Borte; frühe Märker mit Morion, Halskrause und Pluderhose; Zietenhusar, Brandenburger Pikenier, Langer Kerl
#   Ansehen: Blender -b --factory-startup --python bannermark/blender/stilf_31.py -- bild.png [fern] [musk …]
#   Bauen:   Blender -b --factory-startup --python bannermark/blender/stilf_31.py      danach: node bannermark/tools/pack.mjs st31 sh31
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
from stilf_33 import zpl, wichtig_, brust, ruecken, reiter_, ross, schild_, lanze
S.GOLD = M_GOLD
KRAPP, STROHG, TINTE, W31, PUDER, GRAU, MARK, LEINW, HELL, PBL = 0xb23a30, 0xe9d09a, 0x2b282c, 0xf4efe2, 0xe6e2da, 0x8f8a80, 0x8a7a52, 0xe2d6bb, 0xf0d0b0, 0x34568a
ADL = [(.1, .6), (.24, .52), (.34, .74), (.62, .98), (.72, .72), (.92, .74), (.88, .46), (1.0, .36), (.84, .14), (.9, -.06), (.62, -.1), (.5, -.26), (.22, -.3), (.34, -.7), (.16, -.66), (0, -.95)]
ADLER = [(-.34, .8), (-.1, .98), (.1, .9)] + ADL + [(-x, y) for x, y in reversed(ADL[:-1])]
def adler(c=GOLD, s=.1): return lambda k: wichtig_(k, lambda: zpl(k, ADLER if S.FEIN[0] else [(0, .95), (.3, .5), (1, .8), (.85, .0), (.3, -.25), (.25, -.8), (-.25, -.8), (-.3, -.25), (-.85, 0), (-1, .8), (-.3, .5)], c, s))
def krause(k, c=W31): rohr(k, c, [(0, .5, .0, .085, .078), (0, .512, .002, .118, .108), (0, .527, .002, .118, .108), (0, .54, 0, .08, .072)], q(26, 12), 1, mt(c), (.75, 1.1), fold=lambda t, h: 1 + .07 * math.cos(h * 11))      # gefältelte Halskrause
def zopf(k):
    """Gepuderte Perücke: Seitenrollen und Zopf mit schwarzer Schleife"""
    with im_kopf(k):
        haube(k, [PUDER] * 4, [(.083, .07), (.089, .1), (.084, .14), (.05, .165)], .07); [rohr(k, PUDER, [(s * .082, .06, .03, .018, .018), (s * .088, .06, -.02, .019, .019)], q(9, 5), 1) for s in (1, -1)]; rohr(k, PUDER, [(0, .07, -.085, .02, .02), (0, .0, -.12, .022, .022), (0, -.1, -.13, .013, .013)], q(8, 5), 2); q(1, 0) and [platte(k, TINTE, [(0, -.008), (s * .035, -.02), (s * .035, .02), (0, .008)], .01, (0, .01, -.145), (0, PI, 0)) for s in (1, -1)]
def rock(k, c=T, auf=KRAPP, weste=STROHG, **kw): uniformrock(k, c, auf, GOLD, kw.pop('riemen_', 'einzel'), W31, weste=weste, l=kw.pop('l', .1), **kw); q(1, 0) and [rohr(k, W31, [(s * .085, .45, .07, .006, .01), (s * .085, .36, .085, .006, .01)], 5, 1) for s in ()]
def hosen(k, hose=STROHG, g=TINTE): stiefelbeine(k, hose, TINTE, gamasche=g)
def blechmuetze(k, schild_=MESSING, h=.34, rand=KRAPP):
    with wichtig(k): grenadiermuetze(k, T, schild_, rand, h)
def worker0(k):
    """Kossät: Leinenkittel, Strohhut, blaue Schürze"""
    hemd(k, LEINW); schoss(k, T, .16, .135, .29, 8, .05, LEINW); schuerze(k, PBL, .055, .08); guertel(k, LED2); halstuch(k, T); stiefelbeine(k, MARK, LED2); kopf(k, HELL, None, None, haare=False); haar(k, 'kurz'); schlapphut(k, STROH, T, None, .155); arme(k, 'haengt', None, None, c=LEINW, auf=T, haut=HELL, schiene=None)
def worker1(k):
    """Bäuerin: rotes Mieder, blauer Rock, weiße Haube"""
    robe(k, T, W31, .03, LEINW, guertel_=None); hemd(k, KRAPP, 1.05, 1.07, unten=.3, hals=False); schuerze(k, W31, .065, .12); schulterkragen(k, W31, .135, .43); stiefelbeine(k, LEINW, LED2); kopf(k, HELL, None, None, haare=False); haar(k, 'dutt')
    with im_kopf(k): haube(k, [W31, W31, W31, T], [(.088, .1), (.1, .12), (.09, .17), (.06, .19), (0, .2)], .07)
    arme(k, 'haengt', None, None, c=LEINW, auf=T, haut=HELL, schiene=None)
def spear0(k): hemdrock(k, T, KRAPP); krause(k); guertel(k, LED2); pluderhose(k, GRAU, LED2, False); kopf(k, HELL, None, 'schnurr', haare=False); huegelhut(k); arme(k, 'steht', lambda k, H: stange(k, H, 'hellebarde', 1.06, quaste=T), None, c=T, auf=W31, haut=HELL, schiene=None)
def huegelhut(k): eisenhut(k)
def spear1(k): hemdrock(k, T, GOLD); kuerass(k, STAHL, GOLD, True); krause(k); schaerpe(k, W31); pluderhose(k, KRAPP, LED2, False, .95); kopf(k, HAUT, None, 'voll', haare=False); morion(k, STAHL, GOLD, T); arme(k, 'steht', lambda k, H: stange(k, H, 'partisane', 1.24, quaste=T), None, c=T, auf=W31, schiene=None, beide=lambda k, s: schulterband(k, s, STAHL))
def sword0(k): steppwams(k, W31, T, .17); riemen(k, 1, LED); guertel(k, LED2); beine(k, T, LED2, LED); kopf(k, HAUT, None, None, haare=False); haar(k, 'lang'); barett(k, KRAPP, W31, T); arme(k, 'steht', lambda k, H: schwert(k, H, .42, 'hauer'), lambda k, H: schild_(k, H, 'tartsche', (.12, .155), muster('quer', T, W31), adler(TINTE, .06), rand=STAHL2), c=W31, auf=T, schiene=LED)
def sword1(k): hemdrock(k, T, GOLD); kuerass(k, STAHL, GOLD, True); schaerpe(k, W31); beine(k, GRAU, LED2, STAHL, STAHL); kopf(k, HELL, None, 'schnurr', haare=False); zischaegge(k, STAHL, GOLD, T); arme(k, 'steht', lambda k, H: schwert(k, H, .74, 'breit', an=.16, parier=GOLD, dick=.02), lambda k, H: schild_(k, H, 'wappen', (.135, .175), T, adler(GOLD, .1), rand=GOLD), c=T, auf=W31, haut=HELL, schiene=STAHL, beide=lambda k, s: schulterband(k, s, STAHL))
def archer0(k): hemd(k, MARK); schoss(k, T, .16, .138, .29, 8, .05, W31); guertel(k, LED2); koecher(k); beine(k, KRAPP, LED2, LED); schulterkragen(k, T, .15, .42); kopf(k, HELL, None, None, haare=False); haar(k, 'lang'); hut(k, 0x5d6b3c, T, feder=[(0, 1, W31)]); arme(k, 'bogen', pfeil, lambda k, H: bogen(k, H, .38), c=MARK, auf=T, haut=HELL, schiene=LED)
def archer1(k): steppwams(k, T, W31, .17); lederpanzer(k, LED, LED2); guertel(k, LED2); koecher(k); beine(k, GRAU, LED2, LED); kopf(k, HAUT, None, 'schnurr', haare=False); morion(k, STAHL2, None, T); arme(k, 'bogen', pfeil, lambda k, H: bogen(k, H, .42), c=T, auf=W31, schiene=LED2)
def xbow(k): hemdrock(k, T, W31); lederpanzer(k, 0xb98a5c, LED2); krause(k); tasche(k, 1); pluderhose(k, MARK, LED2, False, .9); kopf(k, HAUT2, None, 'voll', haare=False); barett(k, TINTE, T); arme(k, 'armbrust', armbrust, None, c=T, auf=W31, schiene=LED)
def scout(k):
    """Feldjäger zu Pferd: grüner Rock, Horn"""
    ross(k, 0x8a5a34, 0x2a1d16, T, GOLD, .16, 0, None); satteltaschen(k, LED3, T); reiter_(k, 'zuegel', lambda k, H: horn(k, H, s=1.4), None, lambda k: (uniformrock(k, 0x4f6a3e, T, GOLD, None, weste=STROHG, schoesse=False), umhang(k, T, .24)), lambda k: (kopf(k, HELL, None, None, haare=False), zopf(k), dreispitz(k, TINTE, W31, T)), STROHG, TINTE, c=0x4f6a3e, auf=T, haut=HELL, schiene=None)
def rider0(k): ross(k, 0x6e4a30, 0x1f1612, T, W31, .2); reiter_(k, 'reiter', lambda k, H: lanze(k, H, 'blatt', 1.1), None, lambda k: (hemd(k, T), lederpanzer(k, 0xcaa468, LED2), krause(k), schaerpe(k, W31)), lambda k: (kopf(k, HAUT, None, 'schnurr', haare=False), zischaegge(k, STAHL2, None)), GRAU, LED2, c=T, auf=W31, schiene=LED)
def rider1(k): ross(k, 0x3f2f28, 0x15100d, T, GOLD, .24); holster(k); reiter_(k, 'reiter', lambda k, H: lanze(k, H, 'blatt', 1.28, .3, T, .3, .15), None, lambda k: (uniformrock(k, W31, T, GOLD, None, schoesse=False, revers=False), kuerass(k, STAHL2, GOLD, False), schaerpe(k, T)), lambda k: (kopf(k, HELL, None, 'schnurr', haare=False), zopf(k), dreispitz(k, TINTE, GOLD, T, W31)), STROHG, TINTE, c=W31, auf=T, haut=HELL, hand=STROHG, schiene=None)
def knight(k):
    """Märkischer Ritter: Plattenharnisch, Adlerschild, lange Decke"""
    pferd(k, 0xd8d0c2, 0xa9a294); decke(k, T, W31, .32, 4, .13, -.26, KRAPP); brustgurt(k, LED2, GOLD, T); q(1, 0) and rossstirn(k, STAHL); sattel(k); reiter_(k, 'reiter', lambda k, H: lanze(k, H, 'breit', 1.3, .3, T, .26, .13), lambda k, H: schild_(k, H, 'tartsche', (.13, .17), T, adler(GOLD, .1), True, GOLD), lambda k: (kettenhemd(k, KETTE, .2, GOLD), kuerass(k, STAHL, GOLD, True), schaerpe(k, W31), umhang(k, KRAPP, .3)), lambda k: (kopf(k, HAUT, None, None, haare=False), zischaegge(k, STAHL, GOLD, T)), STAHL2, c=STAHL2, auf=T, schiene=STAHL, beide=lambda k, s: schulter(k, s, STAHL, GOLD))
def healer(k):
    """Feldscher: dunkler Rock, weiße Schürze, Brille, Arzneikasten"""
    feldmantel(k, 0x4a5568, .03, GOLD, T, None); schuerze(k, W31, .075, .14); brust(k, lambda k: zpl(k, [(-.012, .035), (.012, .035), (.012, .012), (.035, .012), (.035, -.012), (.012, -.012), (.012, -.035), (-.012, -.035), (-.012, -.012), (-.035, -.012), (-.035, .012), (-.012, .012)], LICHT), .42, z=.02); schulterkragen(k, T, .14, .43); guertel(k, T); heilertasche(k); stiefelbeine(k, W31, TINTE); kopf(k, HELL, None, None, haare=False); zopf(k); hut(k, TINTE, T); q(1, 0) and brille(k); arme(k, 'locker', lambda k, H: heilstab(k, H, .62, 'licht'), lambda k, H: korb(k, H), c=0x4a5568, auf=T, haut=HELL, schiene=None)
def brille(k):
    with im_kopf(k): [dreh(k, TINTE, [(.014, 0), (.019, .002), (.019, .006), (.014, .008)], 9, p=(s * .028, .095, .09), r=(PI / 2, 0, 0)) for s in (1, -1)]
def bannerm(k): rock(k); hosen(k); schaerpe(k, W31); kopf(k, HELL, None, 'schnurr', haare=False); zopf(k); dreispitz(k, TINTE, GOLD, T, W31); arme(k, 'steht', lambda k, H: banner(k, H, 'fahne', .5, .42, adler(M_GOLD, .17), None, saum=GOLD), None, c=T, auf=KRAPP, haut=HELL, hand=W31, schiene=None)
def gunner(k): hemd(k, T); schoss(k, T, .15, .14, .29, 8, .05, KRAPP); lederpanzer(k, 0xcaa468, LED2); krause(k); patronengurt(k, 1, LED2); pulverhorn(k); pluderhose(k, STROHG, LED2, False, .9); kopf(k, HAUT2, None, 'voll', haare=False); schlapphut(k, 0x4a3a30, T, W31); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HOLZ), None, c=T, auf=W31)
def musk(k): rock(k); hosen(k); tasche(k, 1); kopf(k, HELL, None, 'schnurr', haare=False); zopf(k); dreispitz(k, TINTE, W31, T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=T, auf=KRAPP, haut=HELL, schiene=None)
def skirm(k):
    """Freikorpsjäger: grüner Rock, Büchse, Kaskett"""
    rock(k, 0x4f6a3e, T, W31, riemen_=None); patronengurt(k, 1, LED); pulverhorn(k); hosen(k, STROHG, LED2); kopf(k, HAUT, None, None, haare=False); zopf(k); kappi(k, TINTE, TINTE, .2, T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'buechse', HOLZ), None, c=0x4f6a3e, auf=T, schiene=None)
def gren(k): rock(k, T, KRAPP, W31); hosen(k, W31, W31); tasche(k, 1); kopf(k, HAUT, None, 'schnurr', haare=False); zopf(k); blechmuetze(k, STAHL, .32); arme(k, 'wurf', granate, None, c=T, auf=KRAPP, schiene=None)
def drag(k): ross(k, 0x7a5236, 0x241812, T, W31, .2, 0, None); holster(k); reiter_(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner'), None, lambda k: (uniformrock(k, 0x9cb8d8, T, GOLD, 'einzel', W31, schoesse=False), schaerpe(k, T)), lambda k: (kopf(k, HELL, None, 'schnurr', haare=False), zopf(k), dreispitz(k, TINTE, None or W31, T, T)), STROHG, TINTE, c=0x9cb8d8, auf=T, haut=HELL, schiene=None)
def keg(k): hemd(k, LEINW); schoss(k, T, .15, .138, .29, 8, .05, W31); schuerze(k, LED, .07, .1); guertel(k, LED2); riemen(k, 1, LED2); stiefelbeine(k, GRAU, TINTE); kopf(k, HAUT2, None, 'schnurr', haare=False); haar(k, 'kurz'); kappi(k, T, TINTE, .17, KRAPP); arme(k, 'fass', None, None, c=LEINW, auf=T, haut=HAUT2, schiene=None); pulverfass(k)
def guard(k):
    """Gardegrenadier: silberne Schnüre, übergroße Messingmütze"""
    rock(k, T, W31, KRAPP, riemen_='kreuz', kragen=KRAPP, l=.08); brust(k, adler(M_GOLD, .035), .39, z=.03); hosen(k, W31, W31); tasche(k, 1); kopf(k, HELL, None, 'schnurr', haare=False); zopf(k); blechmuetze(k, LICHT if False else 0xc9ced6, .4, T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=T, auf=W31, haut=HELL, hand=W31, schiene=None, beide=lambda k, s: epaulette(k, s, GOLD))
def rep(k): feldmantel(k, 0x59647a, .06, GOLD, KRAPP, TINTE); patronengurt(k, 1); stiefelbeine(k, 0x59647a, TINTE); tornister(k, 0x8a6a4a, T); schaerpe(k, T, False); kopf(k, HELL, None, 'schnurr', haare=False); pickel(k); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HOLZ), None, c=0x59647a, auf=T, haut=HELL, schiene=None)
def pickel(k):
    """Lederhelm mit Spitze (um 1860)"""
    with im_kopf(k), wichtig(k): haube(k, [TINTE, TINTE, TINTE, TINTE], [(.09, .098), (.095, .11), (.09, .15), (.06, .188), (0, .2)], .04); schirm(k, TINTE, .118, .036); rohr(k, M_GOLD, [(0, .196, 0, .03, .03), (0, .21, 0, .012, .012), (0, .275, 0, .002, .002)], q(8, 5), 1); reifband(k, T, .112, .094, .014, .03); platte(k, M_GOLD, [(-.028, -.02), (.028, -.02), (.034, .02), (0, .035), (-.034, .02)], .01, (0, .15, .094), (-.25, 0, 0))
def cuir(k): pferd(k, 0x2f2522, 0x15100d); decke(k, T, GOLD, .24, 0, .11, -.24); brustgurt(k, LED2, GOLD); holster(k); sattel(k); reiter_(k, 'zuegel', lambda k, H: schwert(k, H, .52, 'degen', an=.55, parier=GOLD), None, lambda k: (uniformrock(k, W31, KRAPP, GOLD, None, schoesse=False, revers=False), kuerass(k, 0x3b404a, GOLD, False), brust(k, adler(M_GOLD, .05), .42, z=.022), schaerpe(k, T)), lambda k: (kopf(k, HELL, None, 'schnurr', haare=False), zopf(k), dreispitz(k, TINTE, W31, T, T, .165)), STROHG, TINTE, c=W31, auf=T, haut=HELL, hand=STROHG, schiene=None, beide=lambda k, s: epaulette(k, s, GOLD, False))
def langer(k):
    """Sondertruppe: Langer Kerl der Potsdamer Riesengarde, ein Kopf größer, wirft Granaten"""
    with k.at((0, 0, 0), 0, 1.0): rock(k, T, KRAPP, KRAPP, riemen_='kreuz', l=.07); brust(k, adler(M_GOLD, .04), .39, z=.03); hosen(k, W31, W31); tasche(k, 1); scheide(k); kopf(k, HELL, None, 'schnurr', haare=False); zopf(k); blechmuetze(k, MESSING, .44); arme(k, 'wurf', granate, None, c=T, auf=KRAPP, haut=HELL, hand=W31, schiene=None, beide=lambda k, s: epaulette(k, s, GOLD))
def pikenier(k):
    """Sondertruppe: Brandenburger Pikenier mit sehr langer Pike, Kürass und Schlapphut"""
    hemdrock(k, T, W31); kuerass(k, STAHL, GOLD, True); krause(k); schaerpe(k, KRAPP); pluderhose(k, T, LED2, False, .95); kopf(k, HAUT, None, 'schnurr', haare=False); haar(k, 'lang'); schlapphut(k, TINTE, T, W31, .165); scheide(k); arme(k, 'steht', lambda k, H: stange(k, H, 'nadel', 2.1, .3, r=.015, quaste=T), None, c=T, auf=W31, schiene=None, beide=lambda k, s: schulterband(k, s, STAHL))
def zieten(k):
    """Sondertruppe: Zietenhusar mit rotem Dolman, Pelz über der Schulter, hoher Pelzmütze und Säbel"""
    pferd(k, 0xa8a097, 0x5a544e); decke(k, T, W31, .24, 5, .11, -.25); brustgurt(k, LED2, GOLD); holster(k); sattel(k); reiter_(k, 'reiter', lambda k, H: schwert(k, H, .5, 'krumm', parier=GOLD), None, lambda k: (hemd(k, KRAPP), schnuere(k), schaerpe(k, T), pelz(k)), lambda k: (kopf(k, HAUT, None, 'schnurr', haare=False), haar(k, 'zopf'), pelzmuetze(k, T, FELL_BRAUN, .24, True, W31)), 0xe9e0cc, LED, c=KRAPP, auf=T, schiene=None)
def schnuere(k, c=GOLD): n = q(5, 3); [rohr(k, c, [(-.07, .46 - .036 * i, vorn_z(.46 - .036 * i) - .012, .006, .006), (0, .455 - .036 * i, vorn_z(.455 - .036 * i) + .008, .006, .006), (.07, .46 - .036 * i, vorn_z(.46 - .036 * i) - .012, .006, .006)], 5, 1) for i in range(n)]
def pelz(k, c=T):
    """Pelzjacke, lose über der linken Schulter"""
    with k.at((-.15, .4, -.05), .25, 1, 0, -.12): rohr(k, c, [(0, -.14, 0, .07, .1), (0, -.02, 0, .075, .1), (0, .08, 0, .055, .08)], q(14, 7), 2, mt(c)); [rohr(k, FELL_BRAUN, [(0, y - .018, 0, .078, .108), (0, y + .018, 0, .078, .106)], q(14, 7), 1) for y in (-.14, .085)]
FIG = volk(u_worker_f31=worker0, u_worker_f31_1=worker1, u_spear_f31=spear0, u_spear_f31_1=spear1, u_sword_f31=sword0, u_sword_f31_1=sword1, u_archer_f31=archer0, u_archer_f31_1=archer1, u_xbow_v31=xbow, u_scout_f31=scout, u_rider_f31=rider0, u_rider_f31_1=rider1, u_knight_f31=knight, u_healer_f31=healer, u_banner_f31=bannerm, u_gunner_f31=gunner, u_musk_v31=musk, u_skirm_v31=skirm, u_gren_v31=gren, u_drag_f31=drag, u_keg_f31=keg, u_guard_v31=guard, u_rep_f31=rep, u_cuir_v31=cuir, u_f31=langer, u_sp31a_v31=pikenier, u_sp31b_v31=zieten, reiter=('u_sp31b_v31',))
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(31, FIG)
