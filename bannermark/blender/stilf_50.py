# Neuer Bildstil: Truppen der Drachenreiter (Volk 50) aus stilkit.py: Schuppenmäntel, Hörnerhelme, Fliegerbrillen, Umhänge aus Flughaut mit Knochenfingern, Zahnketten, Krallenspeere; der Kriegsdrache mit Reiter und der Jungdrache sind hier von Grund auf gebaut
#   Blender -b --factory-startup --python bannermark/blender/stilf_50.py [-- bild.png fern u_musk_v50 …]      danach: node bannermark/tools/pack.mjs st50 sh50
import sys, os, contextlib; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
import stilkit as K
from stilextra_besondere import z_drachenkopf
from stilextra_orient import fest
from stilextra_antike import mager, grob
S.GOLD = M_BRONZE; S.GRENZE[False] = (1740, 2530)
SR, SR2, SR3, GL, KOH, BEIN, BAUCH, FEU = 0x9c3826, 0x5c211b, 0xb9553a, 0xe08a4a, 0x2b2729, 0xe9dcc0, 0xe2b27c, 0xd84a08
HOS, STI, FELLK, GLAS, HOLZD = 0x5a4232, 0x3b2720, 0xb08a5c, 0x6fa8c0, 0x5a3c26
# ---------- Tracht ----------
def horn_(k, c, P, r, n=7, sub=2): rohr(k, c, [(*p, r * (1 - .93 * i / (len(P) - 1)), r * (1 - .93 * i / (len(P) - 1))) for i, p in enumerate(P)], n, sub, 'v', (.8, 1.15))
def hornhelm(k, c=STAHL2, art='hoch', kamm=T, band=M_BRONZE):
    """Helm mit Drachenhörnern: hoch (aufwärts) | rueck (nach hinten) | kurz; kamm = gezackter Kamm"""
    with im_kopf(k), wichtig(k):
        haube(k, c, [(.092, .09), (.096, .115), (.088, .15), (.062, .18), (.024, .195), (0, .198)], .05); reifband(k, band, .098, .0945, .02)
        for e in (1, -1):
            P = dict(hoch=[(e * .08, .135, .01), (e * .15, .165, .005), (e * .175, .24, .0), (e * .14, .31, .01)], rueck=[(e * .07, .15, .01), (e * .115, .2, -.05), (e * .125, .235, -.14), (e * .1, .29, -.22)], kurz=[(e * .06, .15, .04), (e * .085, .2, .05), (e * .075, .24, .075)])[art]; horn_(k, BEIN, P, .03 if art != 'kurz' else .024)
        if kamm: [platte(k, kamm, [(-.03, 0), (.03, 0), (-.022, .062)], .012, (0, y, z), (rx, PI / 2, 0), m=mt(kamm)) for y, z, rx in ((.18, .045, 0), (.195, .0, 0), (.18, -.05, 0))]
def brille(k, auf=True, c=LED2):
    """Fliegerbrille: auf = über den Augen, sonst auf die Stirn geschoben"""
    with im_kopf(k), wichtig(k):
        y, z = (.1, .083) if auf else (.145, .077); reifband(k, c, y - .008, .085 if auf else .089, .016)
        for e in (1, -1): rohr(k, M_BRONZE, [(e * .034, y, z - .01, .029, .025), (e * .035, y, z + .015, .029, .025)], q(12, 7), 1, up=(0, 1, 0)); kugel(k, GLAS, (e * .035, y, z + .012), (.022, .019, .012), q(10, 6))
def fliegerhaube(k, c=LED2, fell=FELLK, ohren=True):
    """Lederhaube mit Fellrand und offenen Ohrenklappen"""
    with im_kopf(k), wichtig(k): haube(k, c, [(.086, .1), (.09, .13), (.08, .165), (.045, .186), (0, .19)], .07); fell and rohr_pelz(k, fell, .118, .088, .013); ohren and [platte(k, c, [(-.026, .04), (.026, .04), (.024, -.02), (.0, -.05), (-.02, -.03)], .014, (e * .082, .062, .005), (0, e * 1.35, 0), wolb=.004) for e in (1, -1)]
def zahnkette(k, n=5, y=.46):
    for i in range(n): a = -.75 + 1.5 * i / (n - 1); dreh(k, BEIN, [(.011, 0), (.009, -.018), (0, -.045)], 6, p=(math.sin(a) * .125, y - .012 - .018 * math.cos(a), math.cos(a) * .104 + .004), r=(.12, 0, 0))
    strang(k, LED2, [(math.sin(a) * .122, y + .0 - .018 * math.cos(a) + .005 * abs(a), math.cos(a) * .102 + .004) for a in (-1.2, -.7, 0, .7, 1.2)], .0055, 5)
def flugmantel(k, c=T, l=.36, knochen=BEIN):
    """Umhang aus Flughaut: gezackter Saum, Knochenfinger fächern vom Nacken herab"""
    n = 4; A = [(-.11 + .22 * i / n) for i in range(n + 1)]; cc = rgb(c); m = mt(c)
    top = [(x, .505 - .12 * abs(x), -.07 + 1.6 * x * x) for x in A]; B = [(x * 2.0, .505 - l - .02 * math.cos(x * 20), -.185 + 2.2 * (x * x)) for x in A]; M = [tuple((u + v) / 2 + (0, .0, -.03)[j] for j, (u, v) in enumerate(zip(a, b))) for a, b in zip(top, B)]; V, F, C = [], [], []
    for d in (0, 1):
        o = len(V); mid = [tuple((B[i][j] + B[i + 1][j]) / 2 + (0, .055, .012)[j] for j in range(3)) for i in range(n)]; V += [(x, y, z - d * .008) for x, y, z in top + M + B + mid]; N = n + 1
        for i in range(n):
            for f, g in (((i, i + 1, N + i + 1, N + i), 1.08), ((N + i, N + i + 1, 2 * N + i + 1, 3 * N + i, 2 * N + i), .92)): F.append(tuple(o + a for a in (f if d == 0 else f[::-1]))); C.append(tuple(x * g * (.6 if d == 0 else 1.) * (1 + .07 * (i % 2)) for x in cc))
    F2 = []; 
    for f in F: F2.append(f)
    faces(k, V, F2, C, m)
    with wichtig(k): [rohr(k, knochen, [(t[0], t[1], t[2] - .008, .009, .009), (m_[0], m_[1], m_[2] - .014, .0095, .0095), (b[0], b[1] - .01, b[2] - .014, .004, .004)], 5, 1) for t, m_, b in list(zip(top, M, B))[::q(1, 2)]]
def schuppenrock(k, c=SR, c2=SR2, y0=.27, n=5): schuppen(k, c, c2, y0, .5, q(n, 4))
def dschulter(k, s, c=SR):
    """Schulterstück: drei Schuppen und ein kurzer Dorn"""
    schulterband(k, s, c, M_BRONZE); horn_(k, BEIN, [(s * .05, .03, 0), (s * .085, .06, 0), (s * .1, .1, 0)], .017, 6, 1)
def drachenschild(k, H, r=.16, form='rund', reiter=False, c=T, rand=BEIN):
    schild(k, (-.1, H[1], H[2]) if reiter else (-.045, H[1], H[2] + .05), form, (r, r if form == 'rund' else r * 1.2), -1.05 if reiter else -.4, -.1, c, rand, .035, None, lambda k: z_drachenkopf(k, r * .62, BEIN))
def krallenspeer(L=1.08, art='blatt', lehn=.1, tief=.3):
    """Speer: unter der Stahlspitze zwei Krallen und ein Band"""
    def f(k, H):
        stange(k, H, art, L, tief, STAHL, HOLZD, lehn=lehn); b = schaft(k, H, L - .03, tief, HOLZD, .0125, lehn)
        with k.at(tuple(b), 0, 1, lehn), wichtig(k): [horn_(k, BEIN, [(e * .01, -.03, 0), (e * .06, -.02, 0), (e * .075, .045, 0)], .013, 6, 1) for e in (1, -1)]
    return fest(f)
def zahnklinge(L=.44, art='breit'): return fest(lambda k, H: schwert(k, H, L, art, STAHL, M_BRONZE, griff_=STI))
def beine50(k, h=HOS, st=STI): stiefelbeine(k, h, st, FELLK)
# ---------- Fußvolk ----------
def speertraeger(k, stufe=0):
    hemdrock(k, T, FELLK); (schuppenrock(k) if stufe else lederpanzer(k, LED, M_BRONZE)); guertel(k, STI); beine50(k); zahnkette(k); stufe and flugmantel(k)
    kopf(k, HAUT2, None, 'voll' if not stufe else 'schnurr', haare=False); hornhelm(k, STAHL2, 'hoch' if stufe else 'kurz', T)
    arme(k, 'steht', krallenspeer(1.05 if not stufe else 1.2, 'blatt' if not stufe else 'fluegel'), lambda k, H: drachenschild(k, H, .165), c=T if not stufe else HOS, auf=FELLK, haut=HAUT2, schiene=STI, **({} if not stufe else dict(beide=lambda k, s: dschulter(k, s))))
def schwertkrieger(k, stufe=0):
    hemdrock(k, HOS if not stufe else T, FELLK); schuppenrock(k, SR if not stufe else 0x4a4d54, SR2 if not stufe else 0x33363c, .27, 6); schaerpe(k, T); zahnkette(k, 5); beine50(k, SR2)
    stufe and flugmantel(k); kopf(k, HAUT if not stufe else HAUT_OLIV, None, None if not stufe else 'voll', haare=False)
    if stufe: hornhelm(k, STAHL2, 'rueck', T)
    else: haar(k, 'kamm'); brille(k, False)
    arme(k, 'steht', zahnklinge(.44 if not stufe else .52, 'gerade' if not stufe else 'saebel'), lambda k, H: drachenschild(k, H, .155, 'drachen'), c=T if not stufe else SR2, auf=FELLK, haut=HAUT, schiene=SR2, beide=(lambda k, s: dschulter(k, s, SR if not stufe else 0x4a4d54)))
def hornbogner(k, stufe=0):
    hemdrock(k, T, FELLK); (schuppenrock(k, SR3, SR) if stufe else fellweste(k, FELL_BRAUN)); riemen(k, 1, STI, .036); koecher(k); guertel(k, STI); tasche(k, 1); beine50(k); stufe and schulterkragen(k, SR2, .165, .395, 7)
    kopf(k, HAUT2, None, 'voll' if stufe else None, haare=False); (fliegerhaube(k, SR2), brille(k)) if stufe else (haar(k, 'zopf', band=T), brille(k, False))
    def hb(k, H):
        bogen(k, H, .4)
        with k.at(H, 0, 1, 0, .2), wichtig(k): [horn_(k, BEIN, [(0, e * .36, -.09), (0, e * .42, -.085), (0, e * .46, -.045)], .014, 6, 1) for e in (1, -1)] if False else None
    arme(k, 'bogen', pfeil, hb, c=T if not stufe else HOS, auf=FELLK, haut=HAUT2, schiene=STI)
def armbruster(k): hemdrock(k, HOS, FELLK); schuppenrock(k, SR, SR2); riemen(k, -1, STI, .036); koecher(k); guertel(k, STI); beine50(k); flugmantel(k, T, .28); kopf(k, HAUT, None, 'voll', haare=False); hornhelm(k, LED2, 'kurz', T); arme(k, 'armbrust', armbrust, None, c=T, auf=FELLK, haut=HAUT, schiene=STI)
def musketier(k): feldmantel(k, T, .04, M_BRONZE, FELLK, STI); patronengurt(k, 1, STI); zahnkette(k, 4); beine50(k); kopf(k, HAUT2, None, 'schnurr', haare=False); fliegerhaube(k, LED2); brille(k); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZD, bajonett=True), None, c=T, auf=FELLK, haut=HAUT2, hand=STI, schiene=None)
def plaenkler(k): hemdrock(k, SR2, FELLK); fellumhang(k, FELL_BRAUN, .26, False); riemen(k, 1, STI, .036); pulverhorn(k); tasche(k, 1); guertel(k, STI); beine50(k, 0x6e6a4a); kopf(k, HAUT_OLIV, None, None, haare=False); haar(k, 'lang'); reifband50(k); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'buechse', HOLZD), None, c=T, auf=FELLK, haut=HAUT_OLIV, schiene=STI)
def reifband50(k):
    """Stirnband mit drei Zähnen"""
    with im_kopf(k), wichtig(k): reifband(k, T, .122, .089, .026); [dreh(k, BEIN, [(.01, 0), (.008, .02), (0, .055)], 6, p=(x, .14, .086 - abs(x) * .4)) for x in (-.034, 0, .034)]
def feuerwerfer(k):
    """Wirft Brandeier"""
    hemdrock(k, T, FELLK); schuerze(k, SR2, .1, .1, .22, .13); riemen(k, 1, STI, .05); zahnkette(k, 4); beine50(k); kopf(k, HAUT, None, 'voll', haare=False); fliegerhaube(k, SR2, None); brille(k)
    def brandei(k, H):
        with wichtig(k): dreh(k, [SR2, SR, SR3, GL], [(0, -.05), (.042, -.025), (.05, .01), (.034, .055), (0, .078)], q(12, 8), p=(H[0], H[1] + .05, H[2] + .025)); dreh(k, FEU, [(.0515, -.006), (.0515, .012)], q(12, 8), 'g', (H[0], H[1] + .05, H[2] + .025)); kugel(k, FEU, (H[0], H[1] + .14, H[2] + .025), (.014, .024, .014), 6, 'g')
    arme(k, 'wurf', brandei, None, c=HOS, auf=FELLK, haut=HAUT, hand=STI, schiene=SR2)
def drachenbuechse(k): hemdrock(k, HOS, FELLK); schuppenrock(k, SR2, SR, .29, 4); pulverhorn(k); guertel(k, STI); beine50(k); kopf(k, HAUT2, None, 'voll', haare=False); hornhelm(k, M_BRONZE, 'rueck', None); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'donner', HOLZD), None, c=T, auf=FELLK, haut=HAUT2, schiene=STI)
def horstwache(k): uniformrock(k, T, SR2, M_BRONZE, 'einzel', STI, weste=HOS); schuppenrock(k, 0x4a4d54, 0x33363c, .3, 4); flugmantel(k, SR2, .38); beine50(k, KOH); kopf(k, HAUT, None, 'schnurr', haare=False); hornhelm(k, M_BRONZE, 'hoch', T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZD, bajonett=True), None, c=T, auf=SR2, haut=HAUT, hand=STI, schiene=None, beide=lambda k, s: dschulter(k, s, 0x4a4d54))
def schnelllader(k): feldmantel(k, SR2, .02, M_BRONZE, T, STI); patronengurt(k, 1, STI); patronengurt(k, -1, STI); schaerpe(k, T); beine50(k); kopf(k, HAUT_OLIV, None, None, haare=False); fliegerhaube(k, T, FELLK); brille(k); halstuch(k, T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HOLZD), None, c=SR2, auf=T, haut=HAUT_OLIV, hand=STI, schiene=None)
def sprengmeister(k): hemdrock(k, T, FELLK); schuerze(k, LED2, .1, .12, .22, .13); beine50(k); kopf(k, HAUT2, None, 'voll', haare=False); haar(k, 'glatze'); brille(k, False); arme(k, 'fass', None, None, c=HOS, auf=FELLK, haut=HAUT2, hand=STI); pulverfass(k, c=0x7a3a26, band=T)
def hirte(k, stufe=0):
    hemdrock(k, 0xbfae84 if not stufe else T, LED if not stufe else FELLK); (fellweste(k, FELL_HELL) if not stufe else schuerze(k, LED2, .09, .14, .235, .128)); guertel(k, STI); tasche(k, 1); beine50(k); kopf(k, HAUT if not stufe else HAUT2, None, None if not stufe else 'voll', haare=False); (haar(k, 'locken'), reifband(k, T, .12, .0, .0) if False else None) if not stufe else (fliegerhaube(k, LED2), brille(k, False)); not stufe and halstuch(k, T)
    arme(k, 'haengt', None, None, c=0xbfae84 if not stufe else T, auf=FELLK, haut=HAUT if not stufe else HAUT2, schiene=None if not stufe else STI)
def heilerin(k):
    robe(k, 0xe4d9bc, T, -.02, c2=T, mitte=SR, guertel_=STI); schulterkragen(k, T, .16, .395, 7, FELLK); barfuss(k, HAUT2, None, None, STI); kopf(k, HAUT2, None, None, haare=False); haar(k, 'lang'); reifband50(k); heilertasche(k, LED2)
    def stab(k, H):
        b = schaft(k, H, .72, .24, HOLZD, .0145, .3)
        with k.at(tuple(b), 0, 1, .2), wichtig(k): [horn_(k, BEIN, [(0, -.01, 0), (S_(a) * .07, .05, C_(a) * .07), (S_(a) * .05, .14, C_(a) * .05)], .015, 6, 1) for a in (0.3, 0.3 + TAU / 3, .3 - TAU / 3)]; dreh(k, [0x5f9a8c, 0x7ab8a6, 0xa6d8c6], [(0, .0), (.04, .03), (.038, .07), (0, .115)], q(10, 7))
    arme(k, 'locker', stab, None, c=0xe4d9bc, auf=T, haut=HAUT2, schiene=None)
S_, C_ = math.sin, math.cos
def bannertraeger(k):
    hemdrock(k, HOS, FELLK); schuppenrock(k); flugmantel(k, T, .34); guertel(k, STI); beine50(k); kopf(k, HAUT, None, 'voll', haare=False); hornhelm(k, STAHL2, 'hoch', T)
    def spitze(k):
        with wichtig(k): kugel(k, BEIN, (0, .05, 0), (.045, .04, .05), q(10, 7)); rohr(k, BEIN, [(0, .05, .02, .036, .028), (0, .035, .11, .022, .018), (0, .03, .13, .01, .01)], q(8, 6), 1, up=(0, 1, 0)); [horn_(k, BEIN, [(e * .03, .075, -.01), (e * .075, .13, -.03), (e * .08, .2, -.02)], .014, 6, 1) for e in (1, -1)]; [kugel(k, KOH, (e * .03, .058, .035), .011, 6) for e in (1, -1)]
    arme(k, 'steht', lambda k, H: banner(k, H, 'zungen', .52, .5, lambda k: z_drachenkopf(k, .15, BEIN), spitze, saum=M_BRONZE, holz=HOLZD), None, c=T, auf=FELLK, haut=HAUT, schiene=STI, beide=lambda k, s: dschulter(k, s))
def lanzer(k):
    """Drachentöter (Spezialtruppe): rote Schuppen von Kopf bis Fuß, Drachenkopfhelm, lange Krallenlanze"""
    hemdrock(k, SR2, FELLK); schuppenrock(k, SR, SR2, .262, 7); flugmantel(k, T, .4); guertel(k, STI, M_BRONZE); beine50(k, SR2, KOH); zahnkette(k, 5); kopf(k, HAUT_BRAUN, None, None, haare=False)
    with im_kopf(k), wichtig(k):
        haube(k, SR, [(.094, .07), (.099, .1), (.092, .15), (.06, .19), (0, .205)], .06); rohr(k, SR, [(0, .165, .03, .07, .04), (0, .158, .09, .058, .034), (0, .145, .15, .045, .026), (0, .138, .18, .02, .012)], q(12, 7), q(2, 1), up=(0, 1, 0)); [kugel(k, 0xffd84a, (e * .05, .178, .075), (.014, .013, .018), 7) for e in (1, -1)]; [horn_(k, BEIN, [(e * .05, .185, .0), (e * .09, .235, -.07), (e * .1, .25, -.16), (e * .08, .3, -.22)], .024) for e in (1, -1)]; [dreh(k, WEISS, [(.008, 0), (0, -.03)], 5, p=(e * .037, .13, z)) for e in (1, -1) for z in (.1, .145)]; [platte(k, T, [(-.03, 0), (.03, 0), (-.02, .06)], .012, (0, y, z), (0, PI / 2, 0), m='t') for y, z in ((.19, .03), (.2, -.03))]
    arme(k, 'steht', krallenspeer(1.3, 'lang', .1, .33), lambda k, H: drachenschild(k, H, .17, 'drachen'), c=SR, auf=SR2, haut=HAUT_BRAUN, hand=STI, schiene=SR2, beide=lambda k, s: dschulter(k, s))
# ---------- Reiter ----------
def ross(k, c, m, stufe=0, gurt=STI):
    """Pferd mit Hornstirn und Flughautdecke"""
    pferd(k, c, m); decke(k, T, M_BRONZE, .22, 5); brustgurt(k, gurt, BEIN); sattel(k, LED2)
    with wichtig(k): horn_(k, BEIN, [(0, .735, .385), (0, .8, .43), (0, .88, .44)], .02, 7, 1); stufe and [platte(k, SR, [(-.03, .03), (.03, .03), (.022, -.05), (0, -.075), (-.022, -.05)], .012, (0, y, z), (-.75, 0, 0)) for y, z in ((.735, .405), (.69, .445))]
def schuppenreiter(k, stufe=0):
    ross(k, 0x6a4630 if not stufe else 0x3a3230, 0x2a1c16, stufe); reitbeine(k, HOS, STI)
    with sitz(k): hemdrock(k, T, FELLK); schuppenrock(k, SR if not stufe else 0x4a4d54, SR2 if not stufe else 0x33363c); flugmantel(k, T, .34) if stufe else zahnkette(k, 5); kopf(k, HAUT2, None, 'voll' if not stufe else None, haare=False); hornhelm(k, STAHL2, 'kurz' if not stufe else 'hoch', T)
    arme_reiter(k, 'reiter', krallenspeer(1.2 if not stufe else 1.35, 'blatt' if not stufe else 'fluegel', .1, .34), lambda k, H: drachenschild(k, H, .14, 'rund', True), c=T if not stufe else HOS, auf=FELLK, haut=HAUT2, schiene=STI)
def drachenritter(k):
    pferd(k, 0x2e2726, 0x1a1414); panzerdecke(k, SR, SR2); rossstirn(k, M_BRONZE); sattel(k, LED2); reitbeine(k, SR2, KOH, M_BRONZE)
    with wichtig(k): [horn_(k, BEIN, [(e * .03, .76, .35), (e * .09, .82, .32), (e * .11, .9, .27)], .017, 6, 1) for e in (1, -1)]; rohr(k, T, [(0, .47, -.17, .168, .145), (0, .472, .06, .17, .15)], q(18, 9), 1, 't', (.75, 1.05), up=(0, 1, 0))
    with sitz(k): hemdrock(k, SR2, FELLK); schuppenrock(k, SR, SR2, .262, 7); flugmantel(k, T, .36); kopf(k, HAUT, None, 'voll', haare=False); hornhelm(k, M_BRONZE, 'hoch', T)
    arme_reiter(k, 'reiter', fest(lambda k, H: (krallenspeer(1.45, 'lang', .1, .36)(k, H), wimpel(k, schaft(k, H, 1.28, .2, HOLZD, .0125)))), lambda k, H: drachenschild(k, H, .15, 'drachen', True), c=SR, auf=SR2, haut=HAUT, hand=STI, schiene=SR2, beide=lambda k, s: dschulter(k, s, SR))
def spaeher(k):
    ross(k, 0xa9835a, 0x4a3220); satteltaschen(k, LED2, FELLK); reitbeine(k, HOS, STI)
    with sitz(k): feldmantel(k, T, .0, M_BRONZE, FELLK, STI); halstuch(k, SR3); kopf(k, HAUT_OLIV, None, None, haare=False); fliegerhaube(k, LED2); brille(k)
    arme_reiter(k, 'zuegel', lambda k, H: horn(k, H, BEIN, s=1.15), None, c=T, auf=FELLK, haut=HAUT_OLIV, schiene=STI)
def dragoner(k):
    ross(k, 0x54402f, 0x20160f); holster(k); reitbeine(k, HOS, STI)
    with sitz(k): uniformrock(k, T, SR2, M_BRONZE, 'einzel', STI); flugmantel(k, SR2, .28); kopf(k, HAUT2, None, 'schnurr', haare=False); fliegerhaube(k, SR2); brille(k)
    arme_reiter(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner', HOLZD), None, c=T, auf=FELLK, haut=HAUT2, hand=STI, schiene=None)
def kuerassier(k):
    ross(k, 0x3a2622, 0x17100e, 1, SR2); reitbeine(k, KOH, STI, M_BRONZE)
    with sitz(k): uniformrock(k, T, SR2, M_BRONZE, None); schuppenrock(k, M_BRONZE, M_KUPFER, .262, 6); flugmantel(k, SR2, .34); kopf(k, HAUT, None, 'voll', haare=False); hornhelm(k, M_BRONZE, 'rueck', T)
    arme_reiter(k, 'zuegel', fest(lambda k, H: schwert(k, H, .6, 'saebel', STAHL, griff_=STI)), None, c=T, auf=SR2, haut=HAUT, hand=STI, schiene=None, beide=lambda k, s: dschulter(k, s, M_BRONZE))
# ---------- Drachen ----------
@contextlib.contextmanager
def starr(k):
    """Darin sind Arme keine eigenen Teile (der alte Drache hat keine)"""
    k.part = lambda n, p: k.at(p)
    try: yield
    finally: del k.part
L3 = lambda a, b, t: tuple(p + (r - p) * t for p, r in zip(a, b))
def flaeche(k, s, P, c, m='v'):
    """Flughaut: Vieleck beidseitig, Oberseite hell; P für die linke Seite gegen den Uhrzeiger von oben"""
    n = len(P); P = [(s * x, y, z) for x, y, z in P]; a = sum(p[2] * r[0] - r[2] * p[0] for p, r in zip(P, P[1:] + P[:1])); I = tuple(range(n)) if a > 0 else tuple(reversed(range(n))); faces(k, P + [(x, y - .012, z) for x, y, z in P], [I, tuple(n + i for i in reversed(I))], [rgb(c), tuple(v * .7 for v in rgb(c))], m)
def schwinge(k, s):
    """Schwinge am Schultergelenk; Knochen und Haut teilen ihre Punkte, damit beim Schlag nichts abreißt"""
    w_ = lambda p: (s * p[0], p[1], p[2]); Sc, E, W = (0, 0, .1), (.56, .1, -.08), (1.06, .17, .42); F = [(2.44, 0, .16), (2.38, -.04, -.58), (1.8, -.05, -1.08), (1.08, -.05, -1.18)]; T1, T2 = .36, .7
    G = lambda i, t: (lambda p: (p[0], p[1] + .1 * math.sin(PI * t), p[2]))(L3(W, F[i], t)); C = [L3(L3(F[i], F[i + 1], .5), W, .2) for i in range(3)]; R1, R2, B = (.02, 0, -.34), (.02, 0, -.6), (.02, -.01, -.98); Cb = L3(L3(F[3], B, .5), W, .16); h1, h2 = 0x9c3826, 0xb9553a
    for i in range(3): flaeche(k, s, [W, G(i, T1), G(i + 1, T1)], tint(h1, 1 + .1 * (i % 2))); flaeche(k, s, [G(i, T1), G(i, T2), G(i + 1, T2), G(i + 1, T1)], tint(T, 1 - .07 * (i % 2)), 't'); flaeche(k, s, [G(i, T2), F[i], C[i], F[i + 1], G(i + 1, T2)], tint(h2, 1 + .08 * (i % 2)))
    flaeche(k, s, [W, G(3, T1), E], h1); flaeche(k, s, [E, G(3, T1), R1], tint(h1, 1.08)); flaeche(k, s, [E, R1, Sc], h1); flaeche(k, s, [G(3, T1), G(3, T2), R2, R1], T, 't'); flaeche(k, s, [G(3, T2), F[3], Cb, B, R2], h2); flaeche(k, s, [(0, .02, .3), W, E, Sc], tint(h1, 1.12))
    with wichtig(k):
        rohr(k, SR, [(*w_((-.08, -.01, .1)), .1, .1), (*w_(L3(Sc, E, .5)), .1, .1), (*w_(E), .068, .068)], q(14, 12), 1, 'v', (.95, 1.1)); rohr(k, SR, [(*w_(E), .075, .075), (*w_(L3(E, W, .45)), .07, .07), (*w_(W), .05, .05)], q(12, 12), 1, 'v', (1.1, .95))
        for i in range(4): P = [w_(p) for p in (W, G(i, T1), G(i, T2), L3(W, F[i], 1.02))]; rohr(k, SR2, [(*p, r, r) for p, r in zip(P, (.042, .033, .024, .005))], q(8, 5), 1, 'v', (1.2, .9))
        horn_(k, BEIN, [w_((W[0], W[1] + .02, W[2])), w_((W[0] + .02, W[1] + .07, W[2] + .1)), w_((W[0] + .0, W[1] + .06, W[2] + .2))], .032, 6, 1); q(1, 0) and [kugel(k, SR3, w_(L3(E, W, t)), (.05, .04, .05), 8) for t in (.15, .5, .85)]
def ruecken(k, P, c=GL, h=.13, l=.15):
    """Zacken entlang des Rückens: P = (y, z, Maß)"""
    for y, z, m in P: platte(k, c, [(-l * .5 * m, -.03), (l * .5 * m, -.03), (-l * .62 * m, h * m)][::-1], .022, (0, y, z), (0, -PI / 2, 0))
def drachenkopf(k, s=1., jung=False):
    """Kopf am Genick, Blick +z: Hirnkasten, Schnauze mit Nüstern, offener Kiefer, gelbe Augen unter Brauen, Hörner, Wangenfächer"""
    with k.at((0, 0, 0), 0, s), wichtig(k):
        rohr(k, SR, [(0, -.01, -.14, .1, .1), (0, .03, .03, .165, .15), (0, .03, .17, .155, .135), (0, .0, .32, .105, .09), (0, -.02, .48, .092, .072), (0, -.035, .59, .07, .052), (0, -.045, .625, .03, .025)], q(16, 19), q(2, 1), 'v', (.9, 1.12), up=(0, 1, 0))
        rohr(k, BAUCH, [(0, -.1, .02, .12, .05), (0, -.16, .22, .1, .036), (0, -.2, .42, .072, .028), (0, -.2, .56, .03, .015)], q(12, 11), 1, 'v', (.8, 1.0), up=(0, 1, 0)); rohr(k, FEU, [(0, -.1, .16, .075, .02), (0, -.14, .46, .05, .012)], 7, 1, 'g', up=(0, 1, 0))
        for e in (1, -1):
            kugel(k, 0xffd04a, (e * .125, .07, .2), (.032, .038, .05), q(10, 6)); kugel(k, 0x1a1012, (e * .15, .072, .215), (.012, .03, .018), q(8, 5)); rohr(k, SR2, [(e * .08, .15, .12, .03, .02), (e * .14, .125, .2, .03, .02), (e * .11, .09, .32, .014, .01)], q(7, 5), 1, up=(0, 1, 0))
            horn_(k, BEIN, [(e * .085, .12, .05), (e * .16, .24, -.08), (e * .2, .3, -.26), (e * .17, .41, -.42)], .05, q(9, 6), q(2, 1)); kugel(k, KOH, (e * .042, .012, .57), (.016, .013, .02), 6)
            flaeche(k, 1, [(e * .13, -.02, .02), (e * .3, .13, -.14), (e * .235, .045, -.1), (e * .33, 0, -.2)], SR3); flaeche(k, 1, [(e * .13, -.03, .02), (e * .33, -.01, -.2), (e * .235, -.055, -.1), (e * .28, -.14, -.16)], GL)
            [dreh(k, WEISS, [(.014, 0), (0, h)], 5, p=(e * x, y, z)) for z, y, x, h in q(((.57, -.07, .045, -.055), (.48, -.075, .072, -.045), (.39, -.07, .08, -.04), (.52, -.19, .035, .05), (.42, -.185, .058, .045)), ((.56, -.065, .048, -.07), (.44, -.07, .078, -.055)))]
        ruecken(k, ((.17, .1, .7), (.15, -.02, .8)))
def bein_(k, e, hue, knie, fus, r):
    """Drachenbein mit drei Krallen"""
    rohr(k, SR, [(hue[0] * .9, hue[1] + .1, hue[2], r * .7, r * .9), (*hue, r, r * 1.35), (*L3(hue, knie, .7), r * .72, r * .85), (*knie, r * .56, r * .6), (*L3(knie, fus, .6), r * .4, r * .42), (*fus, r * .42, r * .42)], q(12, 14), 1, 'v', (1.05, .8)); x, y, z = fus; rohr(k, SR2, [(x, y, z - .07, .05, .035), (x, y + .005, z + .02, .075, .045), (x, y - .01, z + .1, .065, .026)], q(10, 8), 1, up=(0, 1, 0))
    with wichtig(k): [dreh(k, BEIN, [(.022, 0), (.016, .05), (0, .12)], q(6, 5), p=(x + d, y - .005, z + .08), r=(PI / 2 + .25, d * 3, 0)) for d in (-.055, 0, .055)]
def kriegsdrache(k):
    """Kriegsdrache mit Reiter: Maul bei y 1.35, z 1.75; Schwingen, Hals, Schwanz und Krallen sind bewegliche Teile"""
    Z = [(.95, -1.0, .1, .1), (.91, -.8, .2, .21), (.87, -.45, .32, .34), (.83, -.05, .4, .41), (.86, .34, .4, .42), (.95, .64, .28, .32), (1.03, .82, .14, .16)]
    with wichtig(k): rohr(k, SR, [(0, y, z, a, b) for y, z, a, b in Z], q(22, 22), q(2, 1), 'v', (.95, 1.05), up=(0, 1, 0)); rohr(k, BAUCH, [(0, y - b * .2, z, a * .84, b * .88) for y, z, a, b in Z[1:-1]], q(18, 14), 1, 'v', (.9, 1.0), up=(0, 1, 0))
    for e in (1, -1):
        for a, z, g in q([(a, z, 1.25) for z in (-.68, -.46, .5) for a in (.45, 1.0)], ((.7, -.6, 1.5), (.6, .52, 1.4))):      # Schuppen an Flanke und Schulter
            i = max(j for j in range(6) if Z[j][1] <= z); t = (z - Z[i][1]) / (Z[i + 1][1] - Z[i][1]); y, _, ra, rb = [u + (v - u) * t for u, v in zip(Z[i], Z[i + 1])]; platte(k, (SR2, SR3, tint(SR, .85))[int(abs(z * 10 + a * 5)) % 3], [(-.07 * g, .08 * g), (.07 * g, .08 * g), (.06 * g, -.05 * g), (0, -.11 * g), (-.06 * g, -.05 * g)], .02, (e * S_(a) * ra * 1.0, y + C_(a) * rb * 1.0, z), (-PI / 2 + .0 if False else -.5, e * PI / 2, e * 0), wolb=.01)
    with wichtig(k): rohr(k, T, [(0, .875, -.42, .345, .352), (0, .85, -.05, .416, .427), (0, .875, .3, .414, .436)], q(26, 18), q(2, 1), 't', (.85, 1.05), up=(0, 1, 0), ends=(False, False)); [rohr(k, M_BRONZE, [(0, y, z, a, b), (0, y, z + .05, a, b)], q(26, 14), 1, up=(0, 1, 0), ends=(False, False)) for y, z, a, b in q(((.875, -.45, .35, .357), (.875, .28, .42, .442)), ((.875, .28, .422, .444),))]
    ruecken(k, q(((1.16, .72, 1), (1.27, .56, 1), (1.21, -.56, 1.1), (1.13, -.76, 1.1), (1.05, -.94, 1)), ((1.24, .6, 1.2), (1.16, -.7, 1.4))))
    with k.at((0, 1.275, .06)): rohr(k, LED2, [(0, .0, -.24, .17, .04), (0, .02, 0, .18, .045), (0, .0, .22, .15, .04)], q(12, 8), 1, up=(0, 1, 0)); rohr(k, M_BRONZE, [(0, .03, -.25, .15, .03), (0, .12, -.29, .12, .025)], q(10, 6), 1); q(1, 0) and rohr(k, LED2, [(0, .0, .2, .03, .03), (0, .12, .25, .025, .025), (0, .15, .31, .01, .01)], 7, 1)
    # Reiter: Beine vor den Schwingen nach vorn gezogen
    for e in (1, -1): rohr(k, HOS, [(e * .05, 1.34, .04, .055, .055), (e * .17, 1.35, .24, .056, .056), (e * .235, 1.33, .36, .045, .045)], q(12, 9), 1); rohr(k, STI, [(e * .235, 1.34, .37, .05, .05), (e * .28, 1.2, .4, .042, .046), (e * .31, 1.1, .4, .036, .04)], q(12, 9), 1, 'v', (1.1, .9)); rohr(k, STI, [(e * .31, 1.1, .36, .034, .03), (e * .315, 1.08, .44, .04, .03), (e * .32, 1.07, .53, .02, .014)], q(8, 6), 1, up=(0, 1, 0))
    with grob(k, 0, .05, False), k.at((0, 1.07, .03), 0, 1), starr(k):
        q(1, 0) and hemdrock(k, HOS, FELLK) if False else None; rumpf(k, HOS, 0, rock=False) if not q(1, 0) else (hemd(k, HOS)); schuppen(k, SR2, SR3, .27, .5, q(5, 3)); guertel(k, STI); flugmantel(k, T, .3); kopf(k, HAUT2, None, None, haare=False); fliegerhaube(k, LED2); brille(k)
        arme(k, 'zuegel' if 'zuegel' in K.HALTUNG else 'steht', krallenspeer(1.1, 'lang', .25, .3), None, c=T, auf=FELLK, haut=HAUT2, hand=STI, schiene=STI)
    q(1, 0) and [strang(k, STI, [(e * .05, 1.42, .2), (e * .13, 1.36, .45), (e * .15, 1.36, .68)], .009, 4) for e in (1, -1)]
    with k.part('neck', (0, 1.0, .66)):
        N = [(-.05, -.24, .2, .23), (.03, -.04, .225, .25), (.13, .1, .2, .225), (.27, .25, .165, .19), (.43, .37, .14, .16), (.52, .5, .13, .14)]
        with wichtig(k): rohr(k, SR, [(0, *a) for a in N], q(16, 18), q(2, 1), 'v', (.95, 1.1), up=(0, 1, 0)); rohr(k, BAUCH, [(0, y - .05, z + .02, a * .8, b * .88) for y, z, a, b in N[1:]], q(12, 11), 1, 'v', (.9, 1.05), up=(0, 1, 0)); rohr(k, T, [(0, .2, .175, .195, .215), (0, .3, .275, .178, .198)], q(20, 14), 1, 't', (.9, 1.1), up=(0, 1, 0)); rohr(k, M_BRONZE, [(0, .295, .27, .182, .202), (0, .325, .293, .176, .194)], q(20, 14), 1, up=(0, 1, 0))
        ruecken(k, ((.3, .02, 1), (.42, .16, .95), (.54, .28, .9))); 
        with k.at((0, .49, .5)): drachenkopf(k)
    with k.part('tail', (0, .92, -.86)):
        Q = [(.14, -1.62, .018, .018), (.02, -1.3, .045, .045), (-.05, -.95, .075, .075), (-.06, -.55, .11, .11), (-.02, -.15, .16, .17), (.0, .1, .17, .18)]
        with wichtig(k): rohr(k, SR, [(0, *a) for a in Q], q(18, 16), q(2, 1), 'v', (1.1, .95), up=(0, 1, 0)); q(1, 0) and rohr(k, BAUCH, [(0, y - .02, z, a * .8, b * .88) for y, z, a, b in Q[1:]], 12, 2, up=(0, 1, 0)); [flaeche(k, e, P, c) for e in (1, -1) for P, c in (([(0, .05, -1.28), (.2, .07, -1.36), (.13, .09, -1.46), (0, .11, -1.5)], GL), ([(0, .11, -1.5), (.13, .09, -1.46), (.17, .13, -1.6), (0, .15, -1.72)], SR3))]
        ruecken(k, q(((.15, -.1, .95), (.1, -.35, .85), (.05, -.6, .75), (.03, -.85, .62), (.03, -1.08, .5)), ((.13, -.2, 1.1), (.05, -.65, .9))))
    with k.part('claw', (0, .74, -.06)):
        for e in (1, -1): bein_(k, e, (e * .29, .03, .34), (e * .37, -.33, .27), (e * .36, -.68, .36), .115); bein_(k, e, (e * .28, -.11, -.33), (e * .4, -.34, -.2), (e * .37, -.68, -.38), .15)
    for s, n in ((1, 'flapL'), (-1, 'flapR')):
        with k.part(n, (s * .25, 1.06, .26)): schwinge(k, s)
def jungdrache(k):
    """Junger Bodendrache: großer Kopf mit runden Augen, Stummelflügel, Halstuch und Decke in Spielerfarbe; Maul bei y .85, z .95"""
    Z = [(.48, -.52, .1, .1), (.49, -.38, .2, .2), (.48, -.16, .28, .265), (.5, .08, .275, .265), (.56, .28, .21, .215), (.62, .42, .12, .13)]
    with wichtig(k): rohr(k, SR, [(0, *a) for a in Z], q(26, 27), q(3, 1), 'v', (.95, 1.05), up=(0, 1, 0)); rohr(k, BAUCH, [(0, y - b * .2, z, a * .84, b * .88) for y, z, a, b in Z[1:]], q(18, 17), q(2, 1), up=(0, 1, 0)); rohr(k, T, [(0, .52, -.26, .262, .25), (0, .51, -.1, .295, .278), (0, .53, .1, .29, .275)], q(26, 20), q(2, 1), 't', (.85, 1.05), up=(0, 1, 0), ends=(False, False)); [rohr(k, M_BRONZE, [(0, y, z, a, b), (0, y, z + .035, a, b)], q(26, 18), 1, up=(0, 1, 0), ends=(False, False)) for y, z, a, b in ((.52, -.28, .266, .254), (.53, .08, .294, .279))]
    q(1, 0) and [platte(k, (SR2, SR3)[(i + j) % 2], [(-.04, .045), (.04, .045), (.035, -.03), (0, -.06), (-.035, -.03)], .014, (e * S_(a) * .215, .55 + C_(a) * .215, z), (-.5, e * PI / 2, 0), wolb=.006) for e in (1, -1) for i, z in enumerate((.24, .33)) for j, a in enumerate((.5, .95, 1.4))]; ruecken(k, ((.77, .2, .7), (.73, -.36, .75)), GL)
    for e in (1, -1):      # Stummelflügel
        Ws, We, W = (e * .18, .68, .1), (e * .34, .9, -.0), (e * .5, .96, .04); Fi = [(e * .56, .74, -.1), (e * .5, .66, -.3), (e * .34, .62, -.38)]; B = (e * .2, .62, -.22)
        flaeche(k, 1, [W, Fi[0], Fi[1]], SR3); flaeche(k, 1, [W, Fi[1], Fi[2]], GL); flaeche(k, 1, [W, Fi[2], B, Ws, We], SR3)
        with wichtig(k): rohr(k, SR2, [(*Ws, .04, .04), (*We, .034, .034), (*W, .024, .024)], q(9, 9), 1); [rohr(k, SR2, [(*W, .018, .018), (*f, .006, .006)], 5, 1) for f in Fi]; horn_(k, BEIN, [W, (W[0] + e * .01, W[1] + .05, W[2] + .04)], .018, 6, 1)
    for i, (x, z, r) in enumerate(((.19, .2, .1), (-.19, .2, .1), (.2, -.28, .115), (-.2, -.28, .115))):
        with k.part(f'leg{i}', (x, .4, z)):
            k.gleich = 1; rohr(k, SR, halb([(-x * .25, .08, 0, r * .7, r * .8), (0, .0, 0, r, r * 1.15), (x * .1, -.12, .01, r * .85, r * .95), (x * .1, -.24, 0, r * .62, r * .66), (x * .1, -.32, .01, r * .7, r * .74)]), q(14, 10), 1, 'v', (1.05, .85)); rohr(k, SR2, [(x * .1, -.35, -.09, .05, .04), (x * .1, -.345, .03, .088, .055), (x * .1, -.365, .13, .07, .03)], q(12, 8), 1, up=(0, 1, 0)); k.gleich = 0
            [dreh(k, BEIN, [(.02, 0), (.014, .03), (0, .075)], 5, p=(x * .1 + d, -.37, .125), r=(PI / 2 + .15, d * 3, 0)) for d in (-.05, 0, .05)]
    with k.part('tail', (0, .55, -.46)):
        Q = [(.24, -.4, .025, .025), (.07, -.3, .055, .055), (-.03, -.15, .09, .09), (-.03, .08, .13, .13)]
        with wichtig(k): rohr(k, SR, [(0, *a) for a in Q], q(16, 16), q(3, 1), 'v', (1.1, .95), up=(0, 1, 0)); [flaeche(k, e, [(0, .2, -.35), (.11, .26, -.36), (0, .37, -.43)], GL) for e in (1, -1)]
        ruecken(k, ((.07, -.08, .6), (.06, -.2, .5)))
    with k.part('head', (0, .63, .34)):
        with wichtig(k):
            rohr(k, SR, [(0, -.05, -.12, .14, .15), (0, .08, .02, .13, .135), (0, .22, .1, .12, .12)], q(16, 16), 1, up=(0, 1, 0)); rohr(k, T, [(0, -.01, -.03, .165, .17), (0, .05, .02, .165, .17), (0, .12, .06, .14, .145)], q(18, 16), 1, 't', (.8, 1.1), up=(0, 1, 0)); platte(k, T, [(-.07, .05), (.07, .05), (.05, -.11), (0, -.07), (-.05, -.13)][::-1], .012, (0, -.06, .17), (-.25, 0, 0), m='t')
            with k.at((0, .31, .13)):
                rohr(k, SR, [(0, .02, -.18, .11, .1), (0, .06, -.05, .2, .185), (0, .055, .1, .2, .175), (0, -.0, .24, .15, .12), (0, -.02, .38, .125, .09), (0, -.03, .47, .08, .055), (0, -.03, .49, .03, .02)], q(20, 22), q(2, 1), 'v', (.95, 1.1), up=(0, 1, 0)); rohr(k, BAUCH, [(0, -.08, -.02, .14, .05), (0, -.12, .2, .115, .036), (0, -.14, .41, .06, .02)], q(12, 11), 1, up=(0, 1, 0))
                for e in (1, -1): kugel(k, 0xffe070, (e * .145, .1, .15), (.05, .07, .06), q(12, 9)); kugel(k, 0x1a1012, (e * .17, .1, .18), (.026, .045, .034), q(10, 7)); kugel(k, 0xffffff, (e * .188, .125, .195), .011, 5); horn_(k, BEIN, [(e * .09, .2, -.04), (e * .125, .285, -.1), (e * .115, .34, -.18)], .036, 7, 1); kugel(k, KOH, (e * .05, .025, .455), .015, 5); dreh(k, WEISS, [(.016, 0), (0, -.045)], 5, p=(e * .085, -.06, .37)); flaeche(k, 1, [(e * .17, .05, -.05), (e * .33, .16, -.17), (e * .26, .05, -.16), (e * .31, -.07, -.17)], GL)
                ruecken(k, ((.24, .03, .55), (.22, -.1, .55)))
FIG = {n: mager(f) for n, f in volk(('u_f50', 'u_sp50b_v50'), u_f50=kriegsdrache, u_sp50b_v50=jungdrache, u_sp50a_v50=lanzer, u_spear_f50=speertraeger, u_spear_f50_1=lambda k: speertraeger(k, 1), u_sword_f50=schwertkrieger, u_sword_f50_1=lambda k: schwertkrieger(k, 1), u_archer_f50=hornbogner, u_archer_f50_1=lambda k: hornbogner(k, 1), u_xbow_v50=armbruster, u_musk_v50=musketier, u_skirm_v50=plaenkler, u_gren_v50=feuerwerfer, u_gunner_f50=drachenbuechse, u_guard_v50=horstwache, u_rep_f50=schnelllader, u_keg_f50=sprengmeister, u_worker_f50=hirte, u_worker_f50_1=lambda k: hirte(k, 1),
    u_rider_f50=schuppenreiter, u_rider_f50_1=lambda k: schuppenreiter(k, 1), u_knight_f50=drachenritter, u_scout_f50=spaeher, u_drag_f50=dragoner, u_cuir_v50=kuerassier, u_banner_f50=bannertraeger, u_healer_f50=heilerin).items()}
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(50, FIG)
