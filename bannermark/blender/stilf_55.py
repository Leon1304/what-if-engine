# Neuer Bildstil: Truppen der Äthiopier (Volk 55) aus stilkit.py: weiße Umhänge (Schamma) mit Borte, Löwenmähnen-Kopfputz, Lederschilde mit Silberbuckeln, Sichelschwert (Shotel), dichtes Haar mit Stirnband, Kebero-Trommel
#   Blender -b --factory-startup --python bannermark/blender/stilf_55.py [-- bild.png fern u_musk_v55 …]      danach: node bannermark/tools/pack.mjs st55 sh55
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
from stilextra_orient import z_kreuz, z_sonne, pagri, dhal, maehne, schamma, schlegel, fest, mantelsack
S.GOLD = M_GOLD; S.GRENZE[False] = (1740, 2530); M_SILBER = 0xc9d0d8; WEISSB, GELB, GRUEN, ROT_, KHAKI, NACHTB, SAND = 0xf6efe2, 0xe8b93a, 0x4c8a4a, 0xb9372c, 0xb89a68, 0x2f3c5c, 0xd9c096; HB, HD, HO = HAUT_BRAUN, HAUT_DUNKEL, HAUT_ROTBRAUN
def knauf(k, c, p, r, m=None): kugel(k, c, p, (r, r, r), 7, m or mt(c))
def wichtig_(k, f):
    with wichtig(k): f()
def gascha(k, H, r=.16, c=T, reiter=False, ring=M_SILBER):
    """Runder Lederschild mit hohem Buckel und Silberbeschlägen"""
    dhal(k, H, r, c, M_SILBER, reiter=reiter, ring=ring, rand=LED2, wolb=.07)
def hose(k, c=WEISSB, haut=HB): barfuss(k, haut, c, None, LED)
def rockhemd(k, c=WEISSB, saum=T, lang=False): robe(k, c, saum, .1, w=.145, guertel_=T) if lang else hemdrock(k, c, saum)
def afro(k, band=T): haar(k, 'kurz', c=0x1f1714, band=band); wolle(k)
def wolle(k):
    """Dichter Haarkranz"""
    with im_kopf(k): wichtig_(k, lambda: kugel(k, 0x2a1e19, (0, .135, -.035), (.142, .105, .118), 14) if q(1, 0) else [kugel(k, c, p, r, 7) for c, p, r in ((0x2a1e19, (0, .16, -.03), (.115, .085, .1)), (0x32241e, (.095, .125, .0), (.065, .07, .07)), (0x32241e, (-.095, .125, .0), (.065, .07, .07)), (0x2e211c, (.07, .1, -.095), (.075, .08, .065)), (0x2e211c, (-.07, .1, -.095), (.075, .08, .065)), (0x35261f, (.0, .175, .05), (.07, .055, .05)))]); q(1, 0) and [kugel(k, 0x32241e, (math.sin(a) * .1, .125 + .05 * (i % 2), math.cos(a) * .085 - .035), (.05, .05, .05), 7) for i, a in enumerate([.7 + j / 11 * 4.9 for j in range(12)])]
def silberhelm(k, c=STAHL, feder=True):
    """Helm des Negus-Reiters mit Kreuzband und Mähnenrand"""
    spitzkappe(k, c, M_GOLD, LED2, None, None, .2); feder and wichtig_(k, lambda: busch(k))
def busch(k):
    with im_kopf(k): [rohr(k, c, [(x * .3, .2, 0, .02, .02), (x, .3, -.02, .032, .02), (x * 2., .34, -.05, .006, .006)], 6, 2, mt(c)) for x, c in ((.045, GRUEN), (0, GELB), (-.045, ROT_))]
def halsband(k): perlenkragen(k, (M_SILBER, T, M_GOLD), .125)
def zwei_speere(k, H): stange(k, H, 'blatt', 1.1, .34); wichtig_(k, lambda: rohr(k, HOLZ2, [(H[0] + .035, H[1] - .3, H[2] - .02, .01, .01), (H[0] + .06, H[1] + .66, H[2] - .02, .009, .009)], 6, 1)); wichtig_(k, lambda: platte(k, STAHL, [(-.018, 0), (.018, 0), (.014, .07), (0, .14), (-.014, .07)], .01, (H[0] + .06, H[1] + .65, H[2] - .02)))
def aksum(k, stufe=0):
    """Speerträger aus Aksum: weißer Schurz, zwei Speere, Lederschild; aufgewertet Lederpanzer und Löwenmähne"""
    haut = HD if not stufe else HB
    if stufe: hemdrock(k, WEISSB, T); lederpanzer(k, LED, M_SILBER); schaerpe(k, T)
    else: nackt(k, haut); wickelrock(k, WEISSB, T, .13); schamma(k, WEISSB, T)
    barfuss(k, haut, WEISSB if stufe else None, None, LED); kopf(k, haut, None, None if not stufe else 'voll', haare=False); maehne(k) if stufe else (afro(k))
    arme(k, 'steht', zwei_speere, lambda k, H: gascha(k, H, .165, T if stufe else LED2, ring=M_SILBER if stufe else T), c=haut if not stufe else WEISSB, auf=T if stufe else None, haut=haut, schiene=M_SILBER)
def gurade(k, stufe=0):
    """Schwertkämpfer mit Gurade: weißes Hemd, Umhang; aufgewertet Schuppen und Samtkragen"""
    haut = HB if not stufe else HD; hemdrock(k, WEISSB, T)
    if stufe: schuppen(k, STAHL, M_GOLD) if q(1, 0) else kuerass(k, STAHL, None, False); schulterkragen(k, ROT_, .16, .41, 7, M_GOLD)
    else: schamma(k, T, GELB)
    guertel(k, LED2); hose(k, WEISSB, haut); kopf(k, haut, None, 'voll' if not stufe else 'schnurr', haare=False); (pagri(k, WEISSB, T) if not stufe else silberhelm(k))
    arme(k, 'steht', lambda k, H: schwert(k, H, .48, 'saebel'), lambda k, H: gascha(k, H, .16, T, ring=GELB if not stufe else M_SILBER), c=WEISSB, auf=T, haut=haut, schiene=LED2 if not stufe else M_SILBER)
def damot(k, stufe=0):
    """Bogner aus Damot: kurzer Lederschurz, Haarkranz; aufgewertet Leopardenumhang"""
    haut = HD if not stufe else HB
    if stufe: hemdrock(k, T, WEISSB); fellumhang(k, 0xd9a548, .28); wichtig_(k, lambda: [knauf(k, 0x4a2c1c, p, .016) for p in ((.07, .44, -.12), (-.06, .42, -.125), (0, .35, -.13), (.08, .31, -.125), (-.08, .3, -.125))])
    else: nackt(k, haut); wickelrock(k, LED, T, .15); fellweste(k, T, .28, .0)
    koecher(k); guertel(k, LED2); barfuss(k, haut, None if not stufe else WEISSB, M_SILBER, LED); kopf(k, haut, None, None, haare=False); afro(k, GELB if not stufe else T); stufe and wichtig_(k, lambda: feder1(k))
    arme(k, 'bogen', pfeil, lambda k, H: bogen(k, H, .42), c=haut if not stufe else T, auf=None if not stufe else WEISSB, haut=haut, schiene=LED2)
def feder1(k):
    with im_kopf(k): federn(k, [(WEISS, .06, .17, .08, 1.), (T, -.05, .17, .07, .9)])
def gondar(k): hemdrock(k, GRUEN, GELB); steppwams(k, T, GELB, .2); lederpanzer(k, LED2, M_GOLD); koecher(k); hose(k, WEISSB); kopf(k, HB, None, 'voll', haare=False); pagri(k, GRUEN, T); arme(k, 'bogen', pfeil, lambda k, H: bogen(k, H, .45), c=GRUEN, auf=GELB, haut=HB, schiene=M_SILBER, w=1.04)
def neftenya(k):
    """Musketenschütze: weißes Gewand, Schamma mit breiter Borte, Patronengurt um die Hüfte"""
    rockhemd(k, WEISSB, T, True); schamma(k, WEISSB, T); patronengurt(k, 1, LED2); schaerpe(k, T, False); hose(k); kopf(k, HB, None, 'schnurr', haare=False); pagri(k, T, WEISSB); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ), None, c=WEISSB, auf=T, haut=HB)
def bergschuetze(k): hemdrock(k, 0x6f7a4c, T); fellumhang(k, 0x3a322e, .24); patronengurt(k, 1, LED2); tasche(k, 1); schaerpe(k, T); hose(k, SAND, HD); kopf(k, HD, None, 'voll', haare=False); afro(k, T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'buechse', HOLZ2), None, c=0x6f7a4c, auf=T, haut=HD, schiene=LED2)
def schwefel(k): hemdrock(k, GELB, T); schuerze(k, LED2, .08, .13, .225, .125); riemen(k, 1, LED, .036); tasche(k, 1); schaerpe(k, T, False); hose(k, SAND, HD); kopf(k, HD, None, None, haare=False); schleier(k, WEISSB); pagri(k, WEISSB, GELB); arme(k, 'wurf', lambda k, H: topf(k, H, 0x3a2a26, GELB, .056), None, c=GELB, auf=T, haut=HD, hand=LED2, schiene=LED2)
def lunte(k): hemdrock(k, ROT_, GELB); schamma(k, T, WEISSB); q(1, 0) and pulverhorn(k); guertel(k, LED2); hose(k, WEISSB, HO); kopf(k, HO, None, 'voll', haare=False); afro(k, WEISSB); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', 0x7a3a24), None, c=ROT_, auf=GELB, haut=HO)
def kebur(k):
    """Kebur Zabagna, kaiserliche Garde: Uniform in Spielerfarbe, Löwenmähne, Goldtressen"""
    uniformrock(k, T, M_GOLD, riemen_=WEISSB, schoesse=True); umhang(k, NACHTB, .34); guertel(k, LED2, M_GOLD); stiefelbeine(k, WEISSB, LED2); kopf(k, HB, None, 'schnurr', haare=False); maehne(k, 0xc07a30, 0x8a4a24, M_GOLD); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ2, M_GOLD), None, c=T, auf=M_GOLD, haut=HB, w=1.04, beide=lambda k, s: epaulette(k, s, M_GOLD))
def adwa(k): uniformrock(k, KHAKI, T, riemen_=None, schoesse=True); schamma(k, WEISSB, T); patronengurt(k, 1, LED2); guertel(k, LED2); barfuss(k, HD, KHAKI, None, LED); kopf(k, HD, None, 'voll', haare=False); afro(k, T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier'), None, c=KHAKI, auf=T, haut=HD)
def sprenger(k): nackt(k, HD); wickelrock(k, SAND, T, .15); schuerze(k, LED2, .07, .08, .215, .126); riemen(k, -1, T, .045); schaerpe(k, T, False); barfuss(k, HD, None, None, LED); kopf(k, HD, None, 'schnurr', haare=False); pagri(k, GRUEN, T); arme(k, 'fass', None, None, c=HD, haut=HD, hand=LED2); pulverfass(k)
def arbeiter(k, frau=0):
    """Bauer im weißen Umhang mit Strohhut; aufgewertet eine Frau im Festkleid mit Borte und Zöpfen"""
    if frau: robe(k, WEISSB, T, .02, guertel_=T); schamma(k, WEISSB, GRUEN); halsband(k); barfuss(k, HB, None, M_SILBER, LED); kopf(k, HB, None, None, haare=False); haar(k, 'lang', c=0x1f1714, band=T); arme(k, 'haengt', None, None, c=WEISSB, auf=T, haut=HB, schiene=None)
    else: hemdrock(k, SAND, T); schaerpe(k, T); tasche(k, 1); hose(k, WEISSB, HD); kopf(k, HD, None, 'voll', haare=False); kegelhut(k, STROH, .19, .12, T); arme(k, 'haengt', None, None, c=SAND, auf=T, haut=HD, schiene=None)
def shewa(k, stufe=0):
    """Reiter aus Shewa: weißer Umhang, Lanze, Buckelschild; aufgewertet Reiter des Negus mit Silberhelm"""
    haut = HD if not stufe else HB; pferd(k, 0x8a5230 if not stufe else 0xe6ded0, 0x2a1810 if not stufe else 0xb8b0a4); decke(k, ROT_ if not stufe else T, GELB if not stufe else M_GOLD, .2, 5, quasten=GRUEN); brustgurt(k, GELB, M_SILBER, T); sattel(k, LED2); reitbeine(k, WEISSB, LED)
    with sitz(k):
        hemdrock(k, WEISSB, T); (kuerass(k, STAHL, M_GOLD, False), umhang(k, T, .32)) if stufe else (schamma(k, T, WEISSB))
        schaerpe(k, T, False); kopf(k, haut, None, None if not stufe else 'voll', haare=False); silberhelm(k) if stufe else afro(k, GELB)
    arme_reiter(k, 'reiter', lambda k, H: (stange(k, H, 'blatt', 1.34 if stufe else 1.12, .34), stufe and wimpel(k, schaft(k, H, 1.18, .2, HOLZ, .0125))), lambda k, H: gascha(k, H, .135, T, True, GELB if not stufe else M_SILBER), c=WEISSB, auf=T, haut=haut, schiene=LED2)
def negus(k):
    """Schwerer Reiter des Negus: Schimmel in Rot und Gold, Löwenmähne, Stahlpanzer"""
    pferd(k, 0xe9e1d4, 0xb8b0a4); decke(k, T, M_GOLD, .27, 6, .12, -.25, GELB); q(1, 0) and brustgurt(k, M_GOLD, M_SILBER, T); rossstirn(k, M_GOLD); sattel(k, LED2); reitbeine(k, ROT_, LED, STAHL)
    with sitz(k): schuppen(k, STAHL, M_GOLD) if q(1, 0) else kuerass(k, STAHL, None, False); schaerpe(k, T, False); umhang(k, T, .34); kopf(k, HD, None, 'voll', haare=False); maehne(k, 0xc07a30, 0x8a4a24, M_GOLD)
    arme_reiter(k, 'reiter', fest(lambda k, H: stange(k, H, 'partisane', 1.12, .33, quaste=ROT_)), lambda k, H: gascha(k, H, .145, T, True, M_GOLD), c=WEISSB, auf=M_GOLD, haut=HD, schiene=M_GOLD, beide=lambda k, s: schulter(k, s, STAHL, M_GOLD))
def bote(k):
    pferd(k, 0xc98a50, 0xf0e4cc); decke(k, GRUEN, GELB, .17); satteltaschen(k, LED, M_SILBER); sattel(k, LED); reitbeine(k, WEISSB, LED)
    with sitz(k): hemdrock(k, WEISSB, GRUEN); umhang(k, T, .3); schaerpe(k, T, False); kopf(k, HO, None, None, haare=False); afro(k, T)
    arme_reiter(k, 'zuegel', lambda k, H: horn(k, H, s=1.25), None, c=WEISSB, auf=T, haut=HO, schiene=None)
def wollo(k):
    pferd(k, 0x4a342a, 0x1a1210); decke(k, T, GELB, .19, 4); brustgurt(k, LED2, None, GELB); holster(k); sattel(k, LED2); reitbeine(k, SAND, LED2)
    with sitz(k): hemdrock(k, GRUEN, GELB); patronengurt(k, 1, LED2); schaerpe(k, T, False); kopf(k, HB, None, 'voll', haare=False); pagri(k, WEISSB, T)
    arme_reiter(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner', HOLZ), None, c=GRUEN, auf=GELB, haut=HB)
def loewenreiter(k):
    """Garde zu Pferd mit Löwenmähne und Löwenfell, Säbel"""
    pferd(k, 0x2e2628, 0x181214); decke(k, T, M_GOLD, .28, 6, .12, -.25, M_GOLD); brustgurt(k, M_GOLD, M_SILBER, GELB); rossstirn(k, M_GOLD); sattel(k, LED2); reitbeine(k, WEISSB, LED2, M_GOLD)
    with sitz(k): uniformrock(k, ROT_, M_GOLD, riemen_=None); kuerass(k, STAHL, M_GOLD, False); fellumhang(k, 0xc98f45, .3); schaerpe(k, T, False); kopf(k, HB, None, 'schnurr', haare=False); maehne(k, 0xb8702c, 0x6a3a1e, M_GOLD)
    arme_reiter(k, 'zuegel', fest(lambda k, H: schwert(k, H, .5, 'saebel')), None, c=ROT_, auf=M_GOLD, haut=HB, schiene=LED2, beide=lambda k, s: epaulette(k, s, M_GOLD))
def bannertraeger(k): robe(k, WEISSB, M_GOLD, .05, guertel_=T); schamma(k, T, M_GOLD); hose(k); kopf(k, HD, None, 'voll', haare=False); maehne(k); arme(k, 'steht', lambda k, H: banner(k, H, 'zungen', .5, .42, lambda k: z_sonne(k, .15, M_GOLD)), None, c=WEISSB, auf=T, haut=HD)
def heiler(k):
    """Heilkundiger mit Turban, Schamma und Handkreuzstab"""
    robe(k, WEISSB, GELB, -.01, guertel_=T); schamma(k, GELB, T); barfuss(k, HB, None, None, LED); kopf(k, HB, None, 'voll', haare=False); pagri(k, WEISSB, WEISSB, hoch=1.3); heilertasche(k); arme(k, 'locker', lambda k, H: heilstab(k, H, art='kreuz'), korb, c=WEISSB, auf=T, haut=HB, schiene=None)
def shotel(k):
    """Shotel-Krieger: weit gebogenes Sichelschwert, das um den Schild herumgreift"""
    hemdrock(k, WEISSB, ROT_); kettenhemd(k, KETTE, .22, T) if q(1, 0) else kuerass(k, KETTE, None, False); schamma(k, T, GELB); guertel(k, LED2); hose(k, WEISSB, HD); kopf(k, HD, None, 'schnurr', haare=False); afro(k, ROT_); wichtig_(k, lambda: feder1(k)); arme(k, 'steht', lambda k, H: sichelschwert(k, H), lambda k, H: gascha(k, H, .175, T, ring=M_GOLD), c=WEISSB, auf=T, haut=HD, schiene=M_SILBER)
def sichelschwert(k, H, r=.22):
    with k.at(H, 0, 1, .5), wichtig(k):
        rohr(k, LED2, [(0, -.07, 0, .015, .015), (0, .06, 0, .015, .015)], 8, 1); knauf(k, M_GOLD, (0, -.08, 0), .022); rohr(k, M_GOLD, [(0, .06, -.04, .012, .012), (0, .06, .04, .012, .012)], 6, 1)
        n = q(10, 7); A = [.1 + 2.75 * i / n for i in range(n + 1)]; P = [(r - r * math.cos(a), .06 + r * 1.05 * math.sin(a) + .1 * min(1, a)) for a in A]; w = lambda i: .024 * (1 - (i / n) ** 3) + .002
        N = [(-math.cos(a), math.sin(a)) for a in A]; V = [(s_, y + ny * w(i) * e, z + nz * w(i) * e) for s_ in (.006, -.006) for e in (1, -1) for i, ((z, y), (nz, ny)) in enumerate(zip(P, N))]; m = n + 1
        F = [(i, i + 1, m + i + 1, m + i) for i in range(n)] + [(2 * m + i + 1, 2 * m + i, 3 * m + i, 3 * m + i + 1) for i in range(n)] + [(i + 1, i, 2 * m + i, 2 * m + i + 1) for i in range(n)] + [(m + i, m + i + 1, 3 * m + i + 1, 3 * m + i) for i in range(n)]; faces(k, V, F + [f[::-1] for f in F], [rgb(tint(STAHL, 1.15))] * (2 * len(F)), 'v')
def kebero(k):
    """Kebero-Trommler: große Kegeltrommel am Gurt, weißes Festgewand"""
    robe(k, WEISSB, T, .02, guertel_=T); schamma(k, WEISSB, GRUEN); barfuss(k, HB, None, None, LED); kopf(k, HB, None, 'voll', haare=False); pagri(k, WEISSB, T); riemen(k, 1, LED2, .034)
    wichtig_(k, lambda: (dreh(k, [0xe9dcc2, 0xe9dcc2, T, T, ROT_, GELB, 0xe9dcc2, 0xe9dcc2], [(0, -.2), (.085, -.2), (.095, -.17), (.125, -.03), (.13, .03), (.125, .13), (.115, .17), (0, .172)], 16, 'v', (0, .26, .25), (0, 0, PI / 2)), dreh(k, T, [(.098, -.165), (.128, -.03), (.133, .03)], 16, 't', (0, .26, .25), (0, 0, PI / 2))))
    arme(k, 'locker', lambda k, H: schlegel(k, H), None, c=WEISSB, auf=T, haut=HB, schiene=None)
def oromo(k):
    """Oromo-Lanzenreiter: Löwenmähne, Fellumhang, sehr lange Lanze, runder Schild"""
    pferd(k, 0xa8693a, 0xf0e4cc); decke(k, GELB, T, .19, 5, quasten=ROT_); brustgurt(k, ROT_, M_SILBER, T); sattel(k, LED); reitbeine(k, SAND, LED)
    with sitz(k): nackt(k, HD); schamma(k, T, GELB); fellumhang(k, 0xc98f45, .24); schaerpe(k, T, False); kopf(k, HD, None, None, haare=False); maehne(k, 0x8a4a24, 0x4a2c1c, T)
    arme_reiter(k, 'reiter', lambda k, H: (stange(k, H, 'lang', 1.28, .34), wimpel(k, schaft(k, H, 1.12, .2, HOLZ, .0125))), lambda k, H: gascha(k, H, .145, T, True, M_SILBER), c=HD, haut=HD, schiene=M_SILBER)
FIG = volk(('u_sp55b_v55',), u_f55=shotel, u_spear_f55=aksum, u_spear_f55_1=lambda k: aksum(k, 1), u_sword_f55=gurade, u_sword_f55_1=lambda k: gurade(k, 1), u_archer_f55=damot, u_archer_f55_1=lambda k: damot(k, 1), u_xbow_v55=gondar, u_musk_v55=neftenya, u_skirm_v55=bergschuetze, u_gren_v55=schwefel, u_gunner_f55=lunte, u_guard_v55=kebur, u_rep_f55=adwa, u_keg_f55=sprenger, u_worker_f55=arbeiter, u_worker_f55_1=lambda k: arbeiter(k, 1),
    u_rider_f55=shewa, u_rider_f55_1=lambda k: shewa(k, 1), u_knight_f55=negus, u_scout_f55=bote, u_drag_f55=wollo, u_cuir_v55=loewenreiter, u_banner_f55=bannertraeger, u_healer_f55=heiler, u_sp55a_v55=kebero, u_sp55b_v55=oromo)
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(55, FIG)
