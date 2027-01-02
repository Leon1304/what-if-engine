# Neuer Bildstil: Truppen der Sonnharen (Volk 1). Helle, luftige Tücher, Schleier im Nacken, goldene Stirnsonne; die Elite trägt einen Strahlenkranz hinter dem Helm. Reiter auf hellen Pferden und Kamelen
#   Blender -b --factory-startup --python bannermark/blender/stilf_1.py      danach: node bannermark/tools/pack.mjs st1 sh1      Ansehen: … -- bild.png [fern] [musk …]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
S.GOLD = M_GOLD; S.GRENZE[False] = (1630, 2330); S.GRENZE[True] = (8300, 12200)      # 27 Figuren: etwas strenger, damit st1 unter 0,9 MB bleibt
SAND, CREME, OCKER, TUERKIS, KUPFERROT = 0xdfc08a, 0xf6ecd4, 0xc98a3a, 0x2f9a92, 0xb5522c
def sonne(k, r=.07, c=M_GOLD, n=10, d=.012): platte(k, c, stern(r, q(n, 7), .6)[::-1], d, wolb=q(.006, 0)); dreh(k, tint(c, 1.15), [(r * .5, d * .4), (r * .42, d * 1.3), (0, d * 1.7)][q(0, 1):], q(12, 6), r=(PI / 2, 0, 0))
def stirnsonne(k, y=.14, z=.094, r=.027):
    with im_kopf(k), wichtig(k), k.at((0, y, z), 0, 1, -.12): sonne(k, r, d=.009)
def sonnenkappe(k, c=T, c2=CREME, lang=.2, hoch=.2):
    """Runde Tuchkappe mit hellem Wulst, langem Nackenschleier und goldener Stirnsonne"""
    with im_kopf(k): haube(k, c, [(.084, .116), (.09, .135), (.082, .165), (.05, hoch - .004), (.014, hoch + .012), (0, hoch + .014)], .03); nackenschutz(k, c, lang, .5, q(12, 8), .125, .034, mt(c), .088); rohr(k, c2, [(math.sin(a) * .09, .127 - .012 * max(0, -math.cos(a)), math.cos(a) * .093, .016, .014) for a in [i / q(16, 8) * TAU for i in range(q(16, 8) + 1)]], q(7, 4), 1, mt(c2), up=(0, 1, 0), ends=(False, False), fold=lambda t, h: 1 + .08 * math.cos(h * 3 + t * 30))
    stirnsonne(k)
def strahlenkranz(k, n=9, r=.17, c=M_GOLD, a=1.35, y=.13, z=-.055):
    """Fächer aus goldenen Strahlen hinter dem Kopf"""
    n = q(n, 7)
    with im_kopf(k), wichtig(k):
        for i in range(n): w = -a + 2 * a * i / (n - 1); L = r * (1 if i % 2 == 0 else .76); platte(k, c if i % 2 == 0 else tint(c, .88), [(-.016, .07), (.016, .07), (.021, L * .72), (0, L), (-.021, L * .72)], .01, (0, y, z), (0, 0, w), wolb=q(.003, 0))
        rohr(k, c, [(math.sin(w) * .083, y + math.cos(w) * .083, z, .012, .009) for w in [-a - .1 + (2 * a + .2) * i / q(12, 6) for i in range(q(13, 7))]], q(7, 4), 1, up=(0, 0, 1))
def goldhelm(k, c=M_GOLD, kranz=True, schleier_=T, n=9):
    """Goldhelm mit Nackenschleier, auf Wunsch mit Strahlenkranz"""
    with im_kopf(k): haube(k, [c, c, c, tint(c, 1.1), c], [(.088, .11), (.088, .135), (.075, .17), (.04, .2), (.016, .215), (0, .24)], .04); reifband(k, tint(c, .8), .11, .0885, .016); schleier_ is not None and nackenschutz(k, schleier_, .19, .52, q(12, 8), .12, .03, mt(schleier_), .09); [platte(k, c, [(-.02, -.035), (.016, -.045), (.02, .03), (-.02, .03)], .01, (s * .08, .085, .035), (0, s * 1.1, 0)) for s in (1, -1)]
    kranz and strahlenkranz(k, n)
def schattenhut(k, c=STROH, band=T, r=.165):
    """Flacher breiter Strohhut mit Tuch darunter"""
    with im_kopf(k): nackenschutz(k, band, .13, .45, q(12, 8), .12, .024, mt(band), .086); haube(k, c, [(r, .116), (r * .97, .126), (.095, .142), (.08, .172), (.05, .19), (0, .194)], .0, defo=lambda h, R, y: (R * (1 + .02 * math.cos(h * 6)), y)); dreh(k, band, [(.101, .138), (.097, .16), (.088, .164)], 20, mt(band))
def brustsonne(k, y=.41, r=.05, d=1.1):
    with k.at((0, y, vorn_z(y, d) + .004), 0, 1, -.1), wichtig(k): sonne(k, r, n=q(10, 6))
def sonnenschild(k, H, r=.16, c=T, c2=CREME, reiten=False):
    """Rundschild mit gemalten Strahlen und goldener Sonne als Buckel"""
    schild(k, (-.045 if not reiten else -.1, H[1], H[2] + (.05 if not reiten else 0)), 'rund', (r, r), -.4 if not reiten else -1.05, -.1, muster('sonne', c, c2), M_GOLD, .035, None, lambda k: sonne(k, r * .44))
def tunika(k, c=CREME, saum=T, guertel_=T, w=.145, y=.13): hemd(k, c, 1.05, 1.07); schoss(k, c, y, w, .29, 10, .07, saum); guertel_ is not None and schaerpe(k, guertel_)
def fluegel(k, s, c=T, rand=M_GOLD): kugel(k, c, (s * .006, .012, 0), (.06, .04, .062), q(12, 8), mt(c)); q(1, 0) and rohr(k, rand, [(s * .02, -.016, 0, .066, .068), (s * .024, -.028, 0, .067, .069)], q(16, 8), 1, mt(rand))
GW = dict(c=CREME, auf=T)
# ---------- Fußvolk ----------
def schwert0(k):
    tunika(k, T, M_GOLD, CREME); riemen(k, 1, OCKER, .03); pluderhose(k, CREME, LED2, False, .95); brustsonne(k); kopf(k, HAUT_BRAUN, None, 'voll', haare=False); sonnenkappe(k, CREME, T); arme(k, 'steht', lambda k, H: schwert(k, H, .4, 'blatt', M_BRONZE), lambda k, H: sonnenschild(k, H), c=CREME, auf=T, haut=HAUT_BRAUN)
def schwert1(k):
    tunika(k, T, M_GOLD, CREME); schuppen(k, M_BRONZE, M_GOLD, .3, .5, q(4, 3)); brustsonne(k, .4, .058, 1.14); umhang(k, CREME, .33, kragen=False, off=.02); pluderhose(k, CREME, M_BRONZE, False, .95); kopf(k, HAUT_BRAUN, None, 'voll', haare=False); goldhelm(k); arme(k, 'steht', lambda k, H: schwert(k, H, .44, 'blatt', STAHL), lambda k, H: sonnenschild(k, H, .175), c=CREME, auf=M_GOLD, haut=HAUT_BRAUN, beide=lambda k, s: fluegel(k, s))
def speer0(k):
    tunika(k, CREME, T, T); schulterkragen(k, T, .15, .42, 7, SAND); sandalen(k, HAUT_DUNKEL, hose=SAND); kopf(k, HAUT_DUNKEL, None, None, haare=False); sonnenkappe(k, T, CREME, .24); arme(k, 'steht', lambda k, H: stange(k, H, 'blatt', 1.0, c=M_BRONZE, quaste=T), lambda k, H: schild(k, (-.045, H[1] + .01, H[2] + .05), 'oval', (.115, .2), -.4, 0, muster('sonne', CREME, T), OCKER, .03, M_BRONZE), haut=HAUT_DUNKEL, **GW)
def speer1(k):
    tunika(k, CREME, M_GOLD, T); leinenpanzer(k, T, M_GOLD, None, False); brustsonne(k, .41, .05, 1.16); schulterkragen(k, CREME, .14, .44, 7, M_GOLD); sandalen(k, HAUT_DUNKEL, M_BRONZE, SAND); kopf(k, HAUT_DUNKEL, None, 'voll', haare=False); goldhelm(k, M_BRONZE, False); arme(k, 'steht', lambda k, H: stange(k, H, 'breit', 1.08, c=STAHL, quaste=T), lambda k, H: schild(k, (-.045, H[1] + .01, H[2] + .05), 'oval', (.125, .215), -.4, 0, muster('sonne', T, CREME), M_GOLD, .03, None, lambda k: sonne(k, .065)), haut=HAUT_DUNKEL, schiene=M_BRONZE, **GW)
def bogen0(k):
    tunika(k, T, CREME, OCKER, .135, .15); riemen(k, 1); beine(k, CREME, LED3, OCKER); koecher(k); kopf(k, HAUT2, None, 'voll', haare=False); sonnenkappe(k, CREME, T, .24); arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .3, OCKER, M_GOLD), c=CREME, auf=T, haut=HAUT2)
def bogen1(k):
    tunika(k, T, M_GOLD, CREME, .135, .15); schuppen(k, M_BRONZE, M_GOLD, .32, .5, 3); beine(k, CREME, LED3, M_BRONZE); koecher(k); umhang(k, CREME, .26, kragen=False, off=.02); kopf(k, HAUT2, None, 'voll', haare=False); goldhelm(k, M_GOLD, True, CREME, 7); arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .34, T, M_GOLD), c=CREME, auf=M_GOLD, haut=HAUT2)
def armbruster(k): robe(k, CREME, T, .05, guertel_=LED); schulterkragen(k, T, .155, .41, 9, M_GOLD); tasche(k, 1); beine(k, SAND, LED2, LED3); kopf(k, HAUT_BRAUN, None, 'schnurr', haare=False); schattenhut(k); arme(k, 'armbrust', armbrust, None, c=CREME, auf=T, haut=HAUT_BRAUN)
def arbeiter(k): hemd(k, CREME); schoss(k, T, .15, .13, .29, 8, .05, CREME); schaerpe(k, OCKER); barfuss(k, HAUT_BRAUN, SAND, schuh=LED3); kopf(k, HAUT_BRAUN, None, 'voll', haare=False); schattenhut(k); arme(k, 'haengt', None, None, c=CREME, auf=T, haut=HAUT_BRAUN)
def arbeiterin(k):
    robe(k, CREME, T, .04, T, guertel_=None); schaerpe(k, OCKER); schulterkragen(k, T, .14, .43, 0, M_GOLD); barfuss(k, HAUT_OLIV, schuh=LED3); kopf(k, HAUT_OLIV, None, None, haare=False); haar(k, 'lang')
    with im_kopf(k): haube(k, T, [(.084, .125), (.088, .14), (.07, .17), (.03, .187), (0, .188)], .02); nackenschutz(k, T, .2, .9, q(11, 7), .125, .02, 't', .086)
    stirnsonne(k, .142, .09, .02); arme(k, 'haengt', None, None, c=CREME, auf=M_GOLD, haut=HAUT_OLIV)
def banner_(k):
    robe(k, T, M_GOLD, .06, CREME); brustsonne(k, .42, .055); schulterkragen(k, CREME, .155, .41, 9, M_GOLD); pluderhose(k, CREME, LED2); kopf(k, HAUT_BRAUN, None, 'voll', haare=False); goldhelm(k, M_GOLD, True)
    def spitze(k):
        with k.at((0, .11, 0)): sonne(k, .12, n=12, d=.02)
        with k.at((0, .11, 0), PI): sonne(k, .12, n=12, d=.02)
    arme(k, 'steht', lambda k, H: banner(k, H, 'zungen', .44, .46, lambda k: sonne(k, .11), spitze, c2=CREME), lambda k, H: horn(k, H), c=CREME, auf=M_GOLD, haut=HAUT_BRAUN)
def karawane(k):      # Karawanenschütze mit langer Luntenflinte
    mantelkleid(k, SAND, T, .05, weste=CREME, guertel_=T); patronengurt(k, 1, LED); pulverhorn(k); pluderhose(k, CREME, LED2); kopf(k, HAUT_BRAUN, None, 'voll', haare=False); sonnenkappe(k, T, CREME, .24); rolle(k, 0, KUPFERROT); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail', HOLZ), None, c=SAND, auf=T, haut=HAUT_BRAUN)
def plaenkler(k):
    robe(k, 0xc9a26a, T, .08, guertel_=LED2); schulterkragen(k, 0xb58a52, .16, .4, 9, T); patronengurt(k, 1); beine(k, CREME, LED2, LED3); kopf(k, HAUT_DUNKEL, None, None, haare=False); kapuze(k, T, False); stirnsonne(k, .15, .088, .02); schleier(k, CREME); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail', HOLZ2), None, c=0xc9a26a, auf=T, haut=HAUT_DUNKEL)
def naphtha(k):
    tunika(k, CREME, T, None); schuerze(k, KUPFERROT, .075, .12, .24, .12); riemen(k, 1, LED2); tasche(k, 1); tasche(k, -1); pluderhose(k, T, LED2, False); kopf(k, HAUT_OLIV, None, 'voll', haare=False); sonnenkappe(k, KUPFERROT, CREME, .18)
    def krug(k, H): topf(k, H, KUPFERROT, T, .056); flamme(k, (H[0], H[1] + .07, H[2]), .9)
    arme(k, 'wurf', krug, None, c=CREME, auf=T, haut=HAUT_OLIV, schiene=LED)
def buechse(k):
    tunika(k, T, CREME, CREME, .138, .15); patronengurt(k, -1, LED2); beine(k, CREME, LED2, LED3); kopf(k, HAUT_BRAUN, None, 'schnurr', haare=False); schattenhut(k, CREME, T, .15); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HOLZ), None, c=CREME, auf=OCKER, haut=HAUT_BRAUN)
def heiler(k):
    robe(k, CREME, T, .0, None, T, .158); schulterkragen(k, T, .15, .41, 0, M_GOLD); stiefelbeine(k, CREME, LED3); heilertasche(k); kopf(k, HAUT_BRAUN, None, 'voll'); sonnenkappe(k, CREME, T, .26); arme(k, 'locker', heilstab, korb, c=CREME, auf=T, haut=HAUT_BRAUN)
def fass_(k):
    tunika(k, SAND, T, None); riemen(k, 1, LED2); riemen(k, -1, LED2); pluderhose(k, T, LED2, False); kopf(k, HAUT2, None, 'voll', haare=False); sonnenkappe(k, T, CREME, .16); arme(k, 'fass', None, None, c=SAND, auf=T, haut=HAUT2, hand=LED2); amphore(k)
def palast(k):
    mantelkleid(k, T, M_GOLD, .06, weste=CREME, guertel_=CREME); brustsonne(k, .42, .045, 1.16); pluderhose(k, CREME, LED2); tasche(k, 1); umhang(k, CREME, .3, kragen=False, off=.02); kopf(k, HAUT_BRAUN, None, 'schnurr', haare=False); goldhelm(k, M_GOLD, True, CREME, 11); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ2), None, c=T, auf=M_GOLD, haut=HAUT_BRAUN, beide=lambda k, s: fluegel(k, s, CREME))
def repetier(k):
    feldmantel(k, SAND, .05, M_GOLD, T, LED2); patronengurt(k, 1); patronengurt(k, -1); stiefelbeine(k, CREME, LED2); kopf(k, HAUT_OLIV, None, 'voll', haare=False); sonnenkappe(k, T, CREME, .2); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HOLZ), None, c=SAND, auf=T, haut=HAUT_OLIV)
# ---------- Reiter ----------
def reiter_(k, haut, waffe, links, kopf_, koerper_, hose=CREME, haltung='reiter', stiefel=LED, **kw):
    reitbeine(k, hose, stiefel)
    with sitz(k): koerper_(k); kopf(k, haut, None, kw.pop('bart', 'voll'), haare=False); kopf_(k)
    arme_reiter(k, haltung, waffe, links, haut=haut, **{**GW, **kw})
def lanzer(k, c, stufe=0):
    pferd(k, c, 0xf0e4cc); decke(k, T, M_GOLD, .26, 4, .12, -.24, CREME); brustgurt(k, CREME, M_GOLD, T); sattel(k)
    def koerper_(k): tunika(k, T, None, None); schuppen(k, M_GOLD, M_BRONZE, .262, .5, 5); brustsonne(k, .42, .055, 1.14); umhang(k, CREME, .3, kragen=False, off=.02)
    reiter_(k, HAUT_BRAUN, lambda k, H: (stange(k, H, 'blatt', 1.12, .3, quaste=T), None), lambda k, H: sonnenschild(k, H, .135, reiten=True), lambda k: goldhelm(k, n=11), koerper_, beide=lambda k, s: fluegel(k, s), auf=M_GOLD)
def sonnenreiter(k): lanzer(k, 0xe8d3a8)
def ritter(k):      # schwere Reiterei: Pferd in goldenen Schuppen
    pferd(k, 0xcaa06a, 0x6a4020); panzerdecke(k, M_BRONZE, M_GOLD); rossstirn(k, M_GOLD); sattel(k, T)
    def koerper_(k): tunika(k, CREME, None, None); lamellen(k, M_GOLD, T, schurz=False); q(1, 0) and brustsonne(k, .41, .06, 1.16); umhang(k, T, .34, kragen=False, off=.02)
    reiter_(k, HAUT_BRAUN, lambda k, H: stange(k, H, 'breit', 1.24, .3, c=STAHL, quaste=T), lambda k, H: sonnenschild(k, H, .15, CREME, T, reiten=True), lambda k: goldhelm(k, n=9), koerper_, beide=lambda k, s: fluegel(k, s, M_GOLD, T), auf=M_GOLD, schiene=M_GOLD)
def kamelmann(k, fell, haut, waffe, links, kopf_, koerper_, haltung='reiter', saum=CREME, gross=1., sitzh=KAMEL, **kw):
    with k.at((0, 0, 0), 0, gross): kamel(k, fell, tint(fell, .72), T, saum)
    with reiter(k, sitzh): reiter_(k, haut, waffe, links, kopf_, koerper_, haltung=haltung, **kw)
KL = dict(gross=.86, sitzh=.1)      # Reitkamel etwas kleiner: Sattelhöhe wie beim alten Modell
def duenen0(k): kamelmann(k, 0xd3a765, HAUT_DUNKEL, lambda k, H: stange(k, H, 'blatt', 1.0, quaste=T), lambda k, H: sonnenschild(k, H, .125, reiten=True), lambda k: sonnenkappe(k, CREME, T, .24), lambda k: (tunika(k, CREME, None, T), schulterkragen(k, T, .15, .41, 7, M_GOLD)), **KL)
def duenen1(k): kamelmann(k, 0xe6cb9a, HAUT_DUNKEL, lambda k, H: stange(k, H, 'breit', 1.06, quaste=T), lambda k, H: sonnenschild(k, H, .14, reiten=True), lambda k: goldhelm(k, n=7), lambda k: (tunika(k, T, None, None), schuppen(k, M_BRONZE, M_GOLD, .28, .5, 4), umhang(k, CREME, .28, kragen=False, off=.02)), saum=M_GOLD, auf=M_GOLD, gross=.82, sitzh=.07)
def spaeher(k): kamelmann(k, 0xb98a52, HAUT2, lambda k, H: horn(k, H, s=1.2), None, lambda k: (kapuze(k, T, False), stirnsonne(k, .15, .088, .02)), lambda k: (robe(k, CREME, None, .22, guertel_=LED2), umhang(k, T, .34, kragen=False, off=.02), schulterkragen(k, CREME, .15, .42, 7, T)), 'zuegel', **KL)
def kamelschuetze(k): kamelmann(k, 0xcfa56a, HAUT_BRAUN, lambda k, H: gewehr(k, H, 'karabiner', HOLZ), None, lambda k: sonnenkappe(k, T, CREME, .22), lambda k: (tunika(k, SAND, None, T), patronengurt(k, 1), patronengurt(k, -1)), 'gewehr', c=SAND)
def dscherid(k):
    pferd(k, 0xefe6d6, 0xd9c8a8); decke(k, T, CREME, .2, 5); brustgurt(k, KUPFERROT, M_GOLD, T); sattel(k); rohr(k, LED2, [(-.17, .38, -.17, .04, .04), (-.175, .6, -.2, .05, .05)], 10, 1); [stange(k, (-.175 + x, .62, -.2 + z), 'nadel', .32, .2, band=T if x else None, lehn=-.08) for x, z in ((-.018, 0), (.018, .01), (0, -.02))]
    reiter_(k, HAUT_OLIV, lambda k, H: stange(k, H, 'widerhaken', .62, .34, band=T), None, lambda k: sonnenkappe(k, CREME, T, .2), lambda k: (tunika(k, T, None, OCKER), riemen(k, 1)), haltung='zuegel', bart=None)
def zamburak(k):
    kamel(k, 0xc08f55, 0x8a6236, T, M_GOLD)
    with reiter(k, KAMEL):
        rohr(k, HOLZ2, [(0, .56, .15, .035, .035), (0, .7, .17, .022, .022)], 9, 1); [rohr(k, M_BRONZE, [(s * .05, .7, .17, .008, .012), (s * .05, .76, .17, .008, .012)], 7, 1) for s in (1, -1)]
        reiter_(k, HAUT_BRAUN, lambda k, H: gewehr(k, (H[0], H[1], H[2]), 'donner', HOLZ2, M_BRONZE, M_BRONZE, L=.6), None, lambda k: sonnenkappe(k, CREME, T, .18), lambda k: (tunika(k, T, None, CREME), schuppen(k, M_BRONZE, M_GOLD, .3, .5, 4)), haltung='gewehr', auf=M_GOLD)
def schuppenreiter(k):
    pferd(k, 0x7a4a2a, 0x2a1810); decke(k, T, M_GOLD, .24, 4, .11, -.24, CREME); brustgurt(k, LED2, M_GOLD); holster(k); sattel(k)
    reiter_(k, HAUT_OLIV, lambda k, H: schwert(k, H, .46, 'saebel', an=.55), None, lambda k: goldhelm(k, STAHL, False, CREME), lambda k: (tunika(k, CREME, None, T), schuppen(k, STAHL, M_GOLD, .28, .5, 5), brustsonne(k, .42, .045, 1.14)), haltung='zuegel', bart='schnurr', beide=lambda k, s: fluegel(k, s, M_GOLD, T))
FIG = volk(u_sword_f1=schwert0, u_sword_f1_1=schwert1, u_spear_f1=speer0, u_spear_f1_1=speer1, u_archer_f1=bogen0, u_archer_f1_1=bogen1, u_xbow_f1=armbruster, u_worker_f1=arbeiter, u_worker_f1_1=arbeiterin, u_banner_f1=banner_, u_musk_v1=karawane, u_skirm_f1=plaenkler, u_gren_v1=naphtha, u_gunner_f1=buechse, u_healer_f1=heiler, u_keg_f1=fass_, u_guard_v1=palast, u_rep_f1=repetier,
    u_f1=sonnenreiter, u_knight_f1=ritter, u_rider_f1=duenen0, u_rider_f1_1=duenen1, u_scout_f1=spaeher, u_drag_v1=kamelschuetze, u_sp1a_v1=dscherid, u_sp1b_v1=zamburak, u_cuir_f1=schuppenreiter, reiter=('u_f1', 'u_sp1a_v1', 'u_sp1b_v1'))
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 4, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(1, FIG)
