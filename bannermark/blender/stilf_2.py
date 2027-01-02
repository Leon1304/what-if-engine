# Neuer Bildstil: Truppen von Frostgard (Volk 2). Dicke Parkas mit weißem Pelzsaum, Kapuzen mit Pelzkranz ums Gesicht, Tierköpfe, Mammuthauer und Schaufelgeweihe an den Helmen; Elche statt Pferde in der schweren Reiterei
#   Blender -b --factory-startup --python bannermark/blender/stilf_2.py      danach: node bannermark/tools/pack.mjs st2 sh2      Ansehen: … -- bild.png [fern] [musk …]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
S.GOLD = M_GOLD; S.GRENZE[False] = (1680, 2420); S.GRENZE[True] = (8500, 12300)
PELZ, PELZ2, GRAU, ROBBE, EISBL, FROSTST, TEER = 0xf1ede4, 0xd8cdb8, 0x8b8f96, 0x6f7f8c, 0xa9c4d6, 0xaebfcc, 0x3f3128
def zottel(k, c, P, n=11, sub=2, m='v', up=(0, 1, 0), g=(.88, 1.1)): rohr(k, c, P, n, sub, m, g, up=up, fold=lambda t, h: 1 + .14 * math.cos(h * 4 + t * 37))
def pelzkragen(k, c=PELZ, r=.108, y=.507, d=.042):
    """Dicker Pelzwulst um den Hals"""
    n = q(12, 7); zottel(k, c, [(math.sin(a) * r, y - .02 * math.cos(a), math.cos(a) * r * .82 - .004, d, d * .86) for a in [i / n * TAU for i in range(n + 1)]], q(10, 6), q(2, 1))
def pelzsaum(k, y=.14, r=.145, c=PELZ, d=.02, tief=.87):
    n = q(16, 8); zottel(k, c, [(math.sin(a) * r, y, math.cos(a) * r * tief, d, d) for a in [i / n * TAU for i in range(n + 1)]], q(8, 5), 1)
def gesichtspelz(k, c=PELZ, d=.022):
    """Pelzkranz der Kapuze ums Gesicht"""
    with im_kopf(k), wichtig(k): n = q(14, 8); zottel(k, c, [(math.sin(a) * .088, .083 + math.cos(a) * .104, .052 - .018 * abs(math.sin(a)), d, d * 1.15) for a in [i / n * TAU for i in range(n + 1)]], q(9, 5), q(2, 1), up=(0, 0, 1))
def parka(k, c=T, l=.15, pelz=PELZ, guertel_=LED2, w=.142):
    """Knielanger Parka mit Pelz an Saum und Kragen"""
    hemd(k, c, 1.08, 1.1); schoss(k, c, l, w, .29, 7, .045, None); pelzsaum(k, l, w * 1.03, pelz); guertel_ is not None and guertel(k, guertel_)
def kapuzen(k, c=T, pelz=PELZ): kapuze(k, c, False, 0., 1.05); gesichtspelz(k, pelz); pelzkragen(k, pelz)
def schaufel(k, s=1., c=ELFEN, p=(0, 0, 0), an=.35):
    """Ein Paar Elchschaufeln (Ursprung am Schädel)"""
    with k.at(p), wichtig(k):
        for e in (1, -1):
            rohr(k, c, [(e * .02, 0, 0, .016 * s, .016 * s), (e * .075 * s, .02 * s, -.005, .014 * s, .014 * s), (e * .12 * s, .05 * s, -.01, .016 * s, .012 * s)], 7, 1)
            O = [(.1, .02), (.17, .0), (.235, .04), (.2, .065), (.262, .1), (.215, .112), (.255, .165), (.2, .16), (.205, .215), (.155, .175), (.11, .1)]; O = [(e * x * s, y * s) for x, y in O]; platte(k, c, O if e > 0 else O[::-1], .016 * s, (0, 0, -.012), (-.15, 0, 0), wolb=.004)
def hauer(k, c=ELFEN, s=1.):
    """Mammuthauer, die beidseits des Helms nach vorn schwingen"""
    with im_kopf(k), wichtig(k): [rohr(k, c, [(e * .078, .12, -.015, .02 * s, .02 * s), (e * (.078 + .05 * s), .1, .0, .018 * s, .018 * s), (e * (.078 + .075 * s), .1, .05 * s, .015 * s, .015 * s), (e * (.078 + .062 * s), .13 + .01 * s, .11 * s, .01 * s, .01 * s), (e * (.078 + .035 * s), .17 + .02 * s, .135 * s, .002, .002)], 8, q(3, 1)) for e in (1, -1)]
def frosthelm(k, c=FROSTST, z=M_GOLD, pelz=PELZ, nase=True):
    """Runder Helm mit Mittelrippe, Nasenblech und Pelzrand"""
    with im_kopf(k): haube(k, c, [(.088, .112), (.088, .135), (.077, .165), (.05, .19), (.018, .203), (0, .205)], .05); rohr(k, z, [(0, .12, .092, .01, .006), (0, .165, .07, .01, .007), (0, .202, .01, .01, .008), (0, .18, -.06, .01, .007), (0, .12, -.092, .01, .006)], 6, q(2, 1), up=(1, 0, 0)); nase and platte(k, z, [(-.011, .055), (.011, .055), (.013, .12), (-.013, .12)], .007, (0, 0, .094)); pelz is not None and zottel(k, pelz, [(math.sin(a) * .09, .117, math.cos(a) * .094, .02, .018) for a in [.55 + (TAU - 1.1) * i / q(13, 7) for i in range(q(13, 7) + 1)]], q(8, 5), 1)
def elch(k, c=0x6a4a34, c2=0x4a3324, s=1.):
    """Reitelch: Pferdekörper mit Schulterbuckel, Kinnbart und Schaufeln"""
    pferd(k, c, c2); kugel(k, c2, (0, .585, .13), (.075, .06, .1), q(12, 8), mt(c2)); rohr(k, c2, [(0, .64, .42, .03, .03), (0, .565, .425, .022, .022), (0, .52, .42, .004, .004)], 7, 1); rohr(k, c, [(0, .69, .44, .04, .04), (0, .64, .5, .042, .036), (0, .62, .535, .03, .026)], 9, 1); schaufel(k, 1.15 * s, ELFEN, (0, .775, .335))
def stiefel_(k, hose=LED3): beine(k, hose, PELZ2, GRAU)
def eisrand(c=T): return muster('zacken', c, PELZ)
SF = dict(c=T, auf=PELZ)
def rund(k, H, g=(.15, .15), m=None, zu_ross=False, z=None): schild(k, (-.045 if not zu_ross else -.1, H[1], H[2] + (.05 if not zu_ross else 0)), 'rund', g, -.4 if not zu_ross else -1.05, -.1 if not zu_ross else 0, m or muster('wirbel', T, PELZ), 0x59636e, .03, FROSTST, z)
# ---------- Fußvolk ----------
def brecher(k):      # Schildbrecher mit Bartaxt
    parka(k, T, .16); kettenhemd(k, KETTE, .2); pelzkragen(k); stiefel_(k); kopf(k, HAUT, 0xc97a35, 'voll'); haar(k, 'zopf', 0xc97a35); frosthelm(k); hauer(k); arme(k, 'steht', lambda k, H: axt(k, H, .42, 'bart', s=1.25), lambda k, H: rund(k, H, (.165, .165)), **SF)
def speer0(k): parka(k, LED3, .15, PELZ2); riemen(k, 1); stiefel_(k, T); pelzkragen(k, PELZ2); kopf(k, HAUT2, 0x5a3a22, None); haar(k, 'lang', 0x5a3a22); pelzmuetze(k, T, PELZ, .19); arme(k, 'steht', lambda k, H: stange(k, H, 'widerhaken', 1.0, c=ELFEN, band=T), lambda k, H: rund(k, H, (.135, .135)), c=LED3, auf=PELZ)
def speer1(k): parka(k, T, .15); lederpanzer(k, LED2, LED, True); pelzkragen(k); stiefel_(k); kopf(k, HAUT2, 0x5a3a22, 'schnurr', haare=False); frosthelm(k); arme(k, 'steht', lambda k, H: stange(k, H, 'fluegel', 1.08, band=T), lambda k, H: rund(k, H, (.16, .16)), beide=lambda k, s: schulterfell(k, s, PELZ), **SF)
def bogen0(k): parka(k, T, .15); koecher(k); stiefel_(k); kopf(k, HAUT, 0xe0b45a, None, haare=False); kapuzen(k, T); arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .31, ELFEN, TEER), **SF)
def bogen1(k): parka(k, T, .15); fellweste(k, GRAU); riemen(k, 1); koecher(k); stiefel_(k); kopf(k, HAUT, 0xe0b45a, 'voll', haare=False); tierkopf(k, 'wolf', GRAU); umhang(k, GRAU, .3, kragen=False, off=.02); arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .35, ELFEN, T), **SF)
def eisjaeger(k): parka(k, EISBL, .13); schulterkragen(k, T, .155, .41, 7, PELZ); tasche(k, 1); stiefel_(k, T); kopf(k, HAUT, 0xd9a552, 'voll'); haar(k, 'lang', 0xd9a552); pelzmuetze(k, PELZ, PELZ2, .23); arme(k, 'armbrust', armbrust, None, c=EISBL, auf=PELZ)
def axtschwinger(k):      # f2: breiter Kerl mit riesiger Doppelaxt, Mammuthauer am Helm
    nackt(k, HAUT, None); schoss(k, T, .15, .145, .29, 8, .06); pelzsaum(k, .15, .15); riemen(k, 1, LED2, .034); riemen(k, -1, LED2, .034); guertel(k, LED2, 'auto', .04); fellumhang(k, PELZ, .36); stiefel_(k); kopf(k, HAUT, 0xb5562a, 'voll'); haar(k, 'lang', 0xb5562a); frosthelm(k, FROSTST, M_GOLD, None); hauer(k, ELFEN, 1.35)
    arme(k, 'steht', lambda k, H: axt(k, H, .58, 'breit', s=1.55, doppel=True, tief=.16), None, c=HAUT, haut=HAUT, w=1.12, schiene=LED2, beide=lambda k, s: schulterfell(k, s, PELZ))
def arbeiter(k): parka(k, LED3, .15, PELZ2, T); beine(k, T, LED2, GRAU); kopf(k, HAUT2, 0xc97a35, 'voll'); pelzmuetze(k, T, PELZ, .2); arme(k, 'haengt', None, None, c=LED3, auf=PELZ)
def arbeiterin(k): robe(k, LED3, T, .05, None, T, .148); pelzsaum(k, .06, .152); guertel(k, LED2); pelzkragen(k); barfuss(k, HAUT, schuh=PELZ2); kopf(k, HAUT, 0xe0b45a, None); haar(k, 'zopf', 0xe0b45a, T); pelzmuetze(k, T, PELZ, .17); arme(k, 'haengt', None, None, c=LED3, auf=PELZ)
def kopfgeweih(k):
    with im_kopf(k): schaufel(k, .9, ELFEN, (0, .17, -.01))
def banner_(k):
    parka(k, T, .15); S.FEIN[0] and kettenhemd(k, KETTE, .22); fellumhang(k, PELZ, .36); stiefel_(k); kopf(k, HAUT, 0xd9a552, 'voll'); frosthelm(k)
    S.FEIN[0] and kopfgeweih(k)
    def spitze(k): schaufel(k, 1.1, ELFEN, (0, .02, 0))
    def zei(k): schaufel(k, .62, PELZ, (0, -.06, .0))
    arme(k, 'steht', lambda k, H: banner(k, H, 'zungen', .44, .48, zei, spitze, c2=None, saum=PELZ), lambda k, H: horn(k, H), **SF)
def fellschuetze(k): parka(k, T, .1, PELZ); fellweste(k, 0x8a6446); patronengurt(k, 1); tasche(k, -1); stiefel_(k); kopf(k, HAUT, 0xc97a35, 'voll', haare=False); tierkopf(k, 'baer', 0x7a5638); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ2, bajonett=True), None, **SF)
def fallensteller(k):
    parka(k, 0x8a6a48, .13, PELZ2); riemen(k, 1); pulverhorn(k); stiefel_(k, T); kopf(k, HAUT2, 0x5a3a22, 'voll', haare=False); kapuzen(k, T, PELZ2); rolle(k, 0, GRAU)
    [(rohr(k, 0x59636e, [(-.1 + math.sin(a) * .05, .34 + math.cos(a) * .05, -.125, .008, .008) for a in [i / 8 * TAU for i in range(9)]], 5, 1, up=(0, 0, 1)), [rohr(k, 0x59636e, [(-.1 + math.sin(a) * .05, .34 + math.cos(a) * .05, -.125, .007, .007), (-.1 + math.sin(a) * .025, .34 + math.cos(a) * .025, -.135, .001, .001)], 4, 1) for a in [i / 6 * TAU for i in range(6)]])]      # Tellereisen am Rücken
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'buechse', HOLZ), None, c=0x8a6a48, auf=PELZ2)
def pechwerfer(k):
    parka(k, T, .14, GRAU); schuerze(k, TEER, .075, .12, .24, .125); riemen(k, 1); tasche(k, 1); tasche(k, -1); stiefel_(k); pelzkragen(k, GRAU); kopf(k, HAUT, 0xb5562a, 'voll'); haar(k, 'kamm', 0xb5562a)
    def t(k, H): topf(k, H, 0x3a332e, T, .058); flamme(k, (H[0], H[1] + .07, H[2]), 1.)
    arme(k, 'wurf', t, None, c=T, auf=GRAU, schiene=LED2)
def handrohr(k): parka(k, 0x5f7486, .14, PELZ); schaerpe(k, T); riemen(k, -1); stiefel_(k); kopf(k, HAUT, 0x8a5a34, 'schnurr'); pelzmuetze(k, T, GRAU, .22); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HOLZ), None, c=0x5f7486, auf=PELZ)
def heiler(k): robe(k, PELZ2, T, .0, None, T, .158); pelzsaum(k, .03, .16); stiefelbeine(k, LED3, LED2); heilertasche(k); kopf(k, HAUT, 0xf0ece2, 'voll', haare=False); kapuzen(k, T); im(k); arme(k, 'locker', heilstab, korb, c=PELZ2, auf=PELZ)
def im(k):
    with im_kopf(k): schaufel(k, .62, ELFEN, (0, .175, -.0))
def fass_(k): parka(k, 0x8a6a48, .14, PELZ2); riemen(k, 1, LED2); riemen(k, -1, LED2); stiefel_(k, T); kopf(k, HAUT2, 0x3a2a20, 'voll'); pelzmuetze(k, T, PELZ, .19); arme(k, 'fass', None, None, c=T, auf=PELZ, hand=LED2); pulverfass(k)
def baerengardist(k): parka(k, T, .1, PELZ); kuerass(k, FROSTST, M_GOLD, False); umhang(k, PELZ, .38, kragen=False, off=.025); pelzkragen(k, PELZ, .118, .505, .048); stiefel_(k); kopf(k, HAUT, 0xd9a552, 'voll', haare=False); tierkopf(k, 'baer', PELZ); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ2, M_GOLD, bajonett=True), None, beide=lambda k, s: schulterfell(k, s, PELZ), **SF)
def repetier(k): feldmantel(k, 0x5f7486, .05, MESSING, PELZ, LED2); pelzsaum(k, .06, .155); pelzkragen(k); patronengurt(k, 1); stiefelbeine(k, LED3, LED2); kopf(k, HAUT, 0x8a5a34, 'voll'); pelzmuetze(k, T, PELZ, .21); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HOLZ), None, c=0x5f7486, auf=T)
def wolfshund(k, x, z, c, ry=0., s=1.):
    """Großer Wolfshund neben dem Führer"""
    with k.at((x, 0, z), ry, s), wichtig(k):
        zottel(k, c, [(0, .2, -.15, .05, .06), (0, .215, -.04, .058, .07), (0, .225, .07, .066, .08), (0, .27, .13, .055, .06)], 11, q(2, 1)); zottel(k, tint(c, 1.1), [(0, .28, .12, .05, .06), (0, .315, .17, .05, .05), (0, .31, .225, .03, .028), (0, .305, .265, .014, .014)], 11, q(2, 1)); rohr(k, c, [(0, .225, -.17, .02, .02), (0, .28, -.235, .03, .03), (0, .35, -.24, .005, .005)], 7, 1); kugel(k, 0x1c1512, (0, .313, .278), (.012, .01, .009), 7)
        for e in (1, -1): rohr(k, c, [(e * .03, .34, .15, .016, .01), (e * .037, .4, .14, .002, .002)], 5, 1); kugel(k, 0xf0c040, (e * .024, .33, .212), (.008, .008, .007), 6); rohr(k, c, [(e * .034, .235, .09, .028, .034), (e * .035, .17, .088, .022, .026)], 7, 1); rohr(k, c, [(e * .034, .24, -.12, .03, .044), (e * .035, .17, -.13, .024, .03)], 7, 1)
        rohr(k, T, [(math.sin(a) * .058, .27 + .02 * math.cos(a), .135 + math.cos(a) * .05, .012, .012) for a in [i / 8 * TAU for i in range(9)]], 6, 1, 't')
def fuehrer_(k): parka(k, T, .14, GRAU); riemen(k, 1); pelzkragen(k, GRAU); stiefel_(k); kopf(k, HAUT2, 0x5a3a22, 'voll', haare=False); tierkopf(k, 'wolf', 0x6a6e76); umhang(k, 0x6a6e76, .28, kragen=False, off=.02); arme(k, 'steht', lambda k, H: stange(k, H, 'blatt', .98, band=T), None, c=T, auf=GRAU)
MEUTE = ((.29, .06, GRAU), (-.3, .1, 0x5a4a40))
def hundefuehrer(k):      # Mann etwas kleiner gesetzt (die Hunde laufen auf leg2 und leg3, darum zählt das Spiel ihn wie einen Reiter mit niedrigen Gelenken)
    with k.at((0, 0, 0), 0, .86): fuss(fuehrer_)(k)
    for x, z, c in MEUTE: wolfshund(k, x, z, c)
    for n, dz, zz, r in (('leg2', .1, .09, .026), ('leg3', -.17, -.13, .03)):
        with k.part(n, (0, .32, dz)), wichtig(k):
            for x, z, c in MEUTE: [rohr(k, c, [(x + e * .035, -.1, z + zz - dz, r, r + .006), (x + e * .037, -.21, z + zz - dz - .008, .016, .017), (x + e * .037, -.315, z + zz - dz + .012, .02, .024)], 7, 1) for e in (1, -1)]
def lurenblaeser(k):
    parka(k, T, .14); fellumhang(k, PELZ, .34); riemen(k, 1); stiefel_(k); kopf(k, HAUT, 0xe0b45a, 'voll'); haar(k, 'lang', 0xe0b45a); reif_(k)
    def lure(k, H):      # lange geschwungene Bronzelure, Schallscheibe über dem Kopf
        with wichtig(k): x, y, z = H; P = [(0, .635, .1), (x * .5, .6, .17), (x * 1.02, y + .02, z), (x * 1.5, y + .16, z - .04), (x * 1.75, .6, .0), (x * 1.74, .68, .0), (x * 1.62, .725, .05)]; rohr(k, M_BRONZE, [(a, b, c_, .01 + .004 * i, .01 + .004 * i) for i, (a, b, c_) in enumerate(P)], 8, q(4, 2)); [kugel(k, M_GOLD, P[i], .022, 8) for i in (2, 4)]; dreh(k, [M_GOLD, M_BRONZE, M_GOLD, 0x3a2a1a], [(.03, -.03), (.088, 0), (.088, .012), (.045, .014), (0, .004)], q(18, 10), p=P[-1], r=(PI / 2 - .25, 0, 0)); rohr(k, T, [(x * 1.5, y + .15, z - .04, .03, .01), (x * 1.62, y - .02, z - .05, .05, .01), (x * 1.55, y - .16, z - .03, .03, .006)], 8, 1, 't')
    arme(k, 'steht', lure, None, **SF)
def reif_(k):
    with im_kopf(k): reifband(k, M_GOLD, .13, .086, .018)
    hauer(k, ELFEN, 1.)
# ---------- Reiter ----------
def reiter_(k, haut, hf, waffe, links, kopf_, koerper_, haltung='reiter', bart='voll', hose=LED3, **kw):
    reitbeine(k, hose, GRAU)
    with sitz(k): koerper_(k); kopf(k, haut, hf, bart, haare=False); kopf_(k)
    arme_reiter(k, haltung, waffe, links, haut=haut, **{**SF, **kw})
def zausel(k, c, c2): pferd(k, c, c2); [zottel(k, tint(c2, 1.1), [(0, .46, .2, .1, .1), (0, .4, .25, .07, .05), (0, .34, .25, .02, .02)], 8, 1)]
def elchreiter(k):
    elch(k); decke(k, T, PELZ, .25, 4, .1, -.24); brustgurt(k, LED2, M_GOLD); sattel(k)
    def kk(k): hemd(k, T); schuppen(k, FROSTST, M_GOLD, .27, .5, 5); pelzkragen(k); umhang(k, PELZ, .32, kragen=False, off=.02)
    def kf(k): frosthelm(k); hauer(k, ELFEN, 1.1)
    reiter_(k, HAUT, 0xd9a552, lambda k, H: stange(k, H, 'fluegel', 1.12, .3, band=T), lambda k, H: rund(k, H, (.14, .14), None, True), kf, kk, beide=lambda k, s: schulterfell(k, s, PELZ))
def reiter0(k): zausel(k, 0xb5a07c, 0x6a5038); decke(k, T, PELZ, .18, 0); sattel(k); reiter_(k, HAUT2, 0x5a3a22, lambda k, H: stange(k, H, 'blatt', .98, band=T), lambda k, H: rund(k, H, (.12, .12), None, True), lambda k: pelzmuetze(k, T, PELZ, .2), lambda k: (hemd(k, LED3), pelzkragen(k, PELZ2)), c=LED3)
def reiter1(k): zausel(k, 0x8f8d8a, 0x45403c); decke(k, T, PELZ, .22, 4); brustgurt(k, LED2, M_GOLD); sattel(k); reiter_(k, HAUT2, 0x5a3a22, lambda k, H: stange(k, H, 'fluegel', 1.04, band=T), lambda k, H: rund(k, H, (.135, .135), None, True), lambda k: frosthelm(k), lambda k: (hemd(k, T), lederpanzer(k, LED2, LED, True), pelzkragen(k)))
def spaeher(k): zausel(k, 0x8a5a38, 0x3a2418); decke(k, PELZ2, T, .16); sattel(k); satteltaschen(k); reiter_(k, HAUT, 0xe0b45a, lambda k, H: horn(k, H, s=1.2), None, lambda k: kapuzen(k, T), lambda k: (hemd(k, T), umhang(k, T, .4, kragen=False, off=.03), rohr(k, PELZ2, [(-.24, .3, -.13, .04, .04), (.24, .3, -.13, .04, .04)], 9, 1, up=(0, 0, 1))), 'zuegel', None)
def bueffler(k): zausel(k, 0x6a4a38, 0x2c1c14); decke(k, T, PELZ, .2, 3); satteltaschen(k); sattel(k); reiter_(k, HAUT, 0xc97a35, lambda k, H: gewehr(k, H, 'karabiner', HOLZ2), None, lambda k: pelzmuetze(k, GRAU, PELZ, .2), lambda k: (hemd(k, T), patronengurt(k, 1), pelzkragen(k)), 'gewehr', 'schnurr')
def frostreiter(k): zausel(k, 0xd9d6d0, 0xb0aaa0); decke(k, T, PELZ, .25, 4, .11, -.24); brustgurt(k, LED2, M_GOLD); holster(k); sattel(k); reiter_(k, HAUT, 0xd9a552, lambda k, H: schwert(k, H, .48, 'breit', an=.5), None, lambda k: (frosthelm(k, FROSTST, M_GOLD, None), hauer(k, ELFEN, 1.)), lambda k: (hemd(k, T), kuerass(k, FROSTST, M_GOLD, False), pelzkragen(k), umhang(k, GRAU, .3, kragen=False, off=.02)), 'zuegel')
FIG = volk(u_sword_v2=brecher, u_spear_f2=speer0, u_spear_f2_1=speer1, u_archer_f2=bogen0, u_archer_f2_1=bogen1, u_xbow_f2=eisjaeger, u_f2=axtschwinger, u_worker_f2=arbeiter, u_worker_f2_1=arbeiterin, u_banner_f2=banner_, u_musk_f2=fellschuetze, u_skirm_v2=fallensteller, u_gren_v2=pechwerfer, u_gunner_f2=handrohr, u_healer_f2=heiler, u_keg_f2=fass_, u_guard_v2=baerengardist, u_rep_f2=repetier, u_sp2a_v2=hundefuehrer, u_sp2b_v2=lurenblaeser,
    u_knight_f2=elchreiter, u_rider_f2=reiter0, u_rider_f2_1=reiter1, u_scout_f2=spaeher, u_drag_f2=bueffler, u_cuir_f2=frostreiter, reiter=('u_sp2a_v2',))
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 4, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(2, FIG)
