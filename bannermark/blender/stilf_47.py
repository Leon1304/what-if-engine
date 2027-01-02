# Neuer Bildstil: Truppen des Schattenordens (Volk 47) aus stilkit.py: nachtviolette Stoffe, hohe spitze Kapuzen, Schleier vor Mund und Nase, schwarze Gesichter mit violetten Augen, Mondschilde, Sichelklingen, Rabenfedern; dazwischen offene Gesichter
#   Blender -b --factory-startup --python bannermark/blender/stilf_47.py [-- bild.png fern u_musk_v47 …]      danach: node bannermark/tools/pack.mjs st47 sh47
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
import stilkit as K
from stilextra_besondere import z_sichel
from stilextra_orient import fest
S.GOLD = 0xb9bdcc; S.GRENZE[False] = (1740, 2530)
NA, NA2, NA3, GRAUV, SILB, SILB2, AUG, TUCHH, PFL = 0x3b3550, 0x544c70, 0x2a2638, 0x8d84a4, 0xc9cdda, 0x8f93a6, 0xa050ff, 0xb9b1cb, 0x6b4470
def spitzkapuze(k, c=NA, hoch=.1, kragen=True, saum=None):
    """Weite Kapuze, deren Zipfel weich nach hinten in den Nacken fällt; hoch = Länge des Zipfels"""
    kapuze(k, c, kragen, 0)
    with im_kopf(k), wichtig(k):
        kugel(k, c, (0, .13, -.004), (.088, .05, .082), q(12, 8), mt(c)); rohr(k, c, [(0, .13, -.012, .085, .08), (0, .168, -.045, .062, .05), (0, .165, -.1, .042, .038), (0, .12 - hoch * .2, -.145, .026, .026), (0, .07 - hoch, -.155, .004, .004)], q(13, 8), q(2, 1), mt(c), (.85, 1.15)); saum and q(1, 0) and rohr(k, saum, [(-.088, .03, .05, .007, .007), (-.083, .1, .066, .007, .007), (-.05, .155, .078, .007, .007), (0, .176, .08, .007, .007), (.05, .155, .078, .007, .007), (.083, .1, .066, .007, .007), (.088, .03, .05, .007, .007)], 5, 3)
def schatten(k, c=AUG):
    """Gesicht im Dunkel der Kapuze, zwei violette Augen"""
    with im_kopf(k), wichtig(k): kugel(k, 0x17141f, (0, .075, .03), (.076, .083, .078), q(13, 8)); [platte(k, c, [(-.02, -.002), (.018, -.01), (.022, .011), (-.012, .008)][::1 if e > 0 else 1], .005, (e * .032, .1, .107), (0, e * .3, 0 if e > 0 else PI), m='g') for e in (1, -1)]
def halbmaske(k, c=SILB):
    """Silberne Halbmaske über Augen und Nase"""
    with im_kopf(k), wichtig(k): rohr(k, c, [(0, .068, .022, .074, .072), (0, .09, .02, .079, .0775), (0, .13, .014, .081, .079)], q(18, 10), 1, 'v', (.9, 1.15)); rohr(k, tint(c, 1.15), [(0, .118, .096, .009, .006), (0, .084, .112, .012, .012), (0, .068, .1, .004, .004)], 6, 1); [kugel(k, 0x17141f, (e * .034, .103, .09), (.016, .01, .008), 7) for e in (1, -1)]
def rabenhelm(k, c=SILB2, kamm=T):
    """Rabenhelm: glatter Stahl, Schnabel über der Nase, Federkamm"""
    with im_kopf(k), wichtig(k):
        dreh(k, [tint(c, .8), c, tint(c, 1.1), c], [(.092, .05), (.099, .1), (.09, .15), (.055, .188), (0, .2)], q(18, 9), defo=lambda a, R, y: (R, y + (.045 if y < .06 else 0) * max(0, math.cos(a)))); rohr(k, tint(c, 1.15), [(0, .15, .07, .05, .022), (0, .135, .115, .032, .024), (0, .1, .17, .014, .014), (0, .07, .185, .003, .003)], q(9, 6), q(2, 1)); [kugel(k, AUG, (e * .037, .108, .094), (.015, .008, .006), 6, 'g') for e in (1, -1)]
        for i in range(q(6, 5)): a = -1.1 + i * 2.2 / (q(6, 5) - 1); rohr(k, kamm if i % 2 == 0 else NA3, [(math.sin(a) * .05, .17, -.03, .008, .008), (math.sin(a) * .13, .2 + math.cos(a) * .075, -.06, .007, .022), (math.sin(a) * .18, .2 + math.cos(a) * .125, -.1, .003, .004)], 5, 1, mt(kamm if i % 2 == 0 else NA3), up=(0, 0, 1))
def federkragen(k, c=NA3, r=.17, y=.385):
    schulterkragen(k, c, r, y, 7); q(1, 0) and schulterkragen(k, tint(NA2, 1), r * .86, y + .045, 6)
def mondschild(k, H, r=.16, reiter=False, c=T, rand=SILB):
    """Runder Schild mit Sichel, oben halbmondförmig ausgeschnitten"""
    schild(k, (-.1, H[1], H[2]) if reiter else (-.045, H[1], H[2] + .05), 'mond', (r, r), -1.05 if reiter else -.4, -.1, c, rand, .03, None, lambda k: z_sichel(k, r * .56))
def klinge(L=.4, art='krumm'): return fest(lambda k, H: schwert(k, H, L, art, SILB, griff_=NA3))
def dolche(k, H): schwert(k, H, .38, 'krumm', SILB, griff_=NA3)
def fetzen(k, c=T, l=.34, w=.125, n=5):
    """Umhang, unten zerfetzt"""
    umhang(k, c, l, w=w, off=.006)
def violett(k, n=3, y=.235):
    for i in range(n): a = -.6 + i * 1.2 / max(1, n - 1); kugel(k, AUG, (math.sin(a) * .135, y, math.cos(a) * .118), .018, 7, 'g')
def leder47(k, c=NA2): lederpanzer(k, c, SILB2)
# ---------- Fußvolk ----------
def nachtspiess(k, stufe=0):
    hemdrock(k, T if not stufe else NA, GRAUV); stufe and schuppen(k, SILB2, NA2, n=q(5, 4)); not stufe and riemen(k, 1, NA3, .04); guertel(k, LED2); stiefelbeine(k, NA2, NA3); stufe and umhang(k, T, .34)
    kopf(k, HAUT, None, None, haare=False); (schleier(k, NA3) if not stufe else schatten(k)); spitzkapuze(k, NA if not stufe else T, .1, True, None if not stufe else SILB); arme(k, 'steht', fest(lambda k, H: stange(k, H, 'blatt' if not stufe else 'hellebarde' if False else 'fluegel', 1.0 if not stufe else 1.2, .3, SILB, 0x4a3a44)), lambda k, H: mondschild(k, H, .17), c=NA2 if not stufe else NA, auf=GRAUV, haut=HAUT, hand=NA3, schiene=NA3)
def klingenbruder(k, stufe=0):
    if stufe: robe(k, NA, GRAUV, .05, mitte=T, guertel_=LED2); kuerass(k, SILB2, SILB, False); umhang(k, T, .36)
    else: steppwams(k, NA2, T); schaerpe(k, T)
    stiefelbeine(k, NA3, LED2); kopf(k, HAUT2, None, None, haare=False); (halbmaske(k) if stufe else schleier(k, T)); spitzkapuze(k, NA, .09, True, SILB if stufe else None); arme(k, 'steht', klinge(.44 if not stufe else .54, 'krumm' if not stufe else 'saebel'), lambda k, H: mondschild(k, H, .155), c=T if not stufe else NA, auf=NA3, haut=HAUT2, hand=NA3, schiene=NA3 if not stufe else SILB2)
def rabenbogen(k, stufe=0):
    hemdrock(k, NA2, T); koecher(k); stufe and leder47(k); federkragen(k, T if not stufe else NA3); guertel(k, LED2); tasche(k, 1); stiefelbeine(k, NA, NA3); kopf(k, HAUT, None, None, haare=False); (haar(k, 'lang'), schleier(k, NA)) if not stufe else (schatten(k), spitzkapuze(k, T, .11, False))
    arme(k, 'bogen', pfeil, lambda k, H: bogen(k, H, .41), c=T, auf=NA3, haut=HAUT, hand=NA3, schiene=NA3)
def doppelarmbrust(k): hemdrock(k, NA, T); riemen(k, 1, LED2, .04); umhang(k, NA3, .26); koecher(k); guertel(k, LED2); stiefelbeine(k, NA2, NA3); kopf(k, HAUT, None, None, haare=False); schleier(k, NA3); spitzkapuze(k, T, .1); arme(k, 'armbrust', armbrust, None, c=NA, auf=T, haut=HAUT, hand=NA3, schiene=NA3)
def nachtschuetze(k): feldmantel(k, T, .04, SILB, NA, LED2); patronengurt(k, 1, LED2); umhang(k, NA3, .22); stiefelbeine(k, NA2, NA3); kopf(k, HAUT2, None, None, haare=False); schleier(k, NA); spitzkapuze(k, NA, .1, False, SILB); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', 0x4a3a44, SILB, bajonett=True), None, c=T, auf=NA3, haut=HAUT2, hand=NA3)
def rabenschuetze(k): hemdrock(k, T, NA3); federkragen(k); riemen(k, 1, LED2, .036); pulverhorn(k); tasche(k, 1); guertel(k, LED2); stiefelbeine(k, NA2, NA3); kopf(k, HAUT, None, None); halbmaske(k, NA3); schlapphut(k, NA, T, T, .165); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'buechse', 0x5b4a5a, SILB), None, c=T, auf=NA3, haut=HAUT, schiene=NA3)
def rauchwerfer(k):
    steppwams(k, NA2, T); riemen(k, 1, LED2, .05); violett(k); schaerpe(k, T); stiefelbeine(k, NA, NA3); kopf(k, HAUT2, None, None, haare=False); schleier(k, NA3); turban(k, T, NA); arme(k, 'wurf', rauchkugel, None, c=NA2, auf=T, haut=HAUT2, hand=NA3, schiene=NA3)
def rauchkugel(k, H):
    with wichtig(k): kugel(k, NA3, (H[0], H[1] + .05, H[2] + .02), .055, q(12, 8)); dreh(k, AUG, [(.0565, -.008), (.0565, .008)], q(14, 8), 'g', (H[0], H[1] + .05, H[2] + .02)); rohr(k, ROPE if False else TUCHH, [(H[0], H[1] + .1, H[2] + .02, .007, .007), (H[0] + .01, H[1] + .15, H[2] + .03, .005, .005)], 5, 1); kugel(k, AUG, (H[0] + .01, H[1] + .155, H[2] + .03), .013, 6, 'g')
def handrohr(k): hemdrock(k, NA2, GRAUV); umhang(k, T, .28); pulverhorn(k); guertel(k, LED2); stiefelbeine(k, NA, NA3); kopf(k, HAUT, None, 'voll', haare=False); spitzkapuze(k, NA, .09, True); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'donner', 0x5b4a5a, SILB), None, c=T, auf=NA3, haut=HAUT, hand=NA3)
def klingenwache(k): uniformrock(k, T, NA3, SILB, 'einzel', NA3, weste=NA2); kuerass(k, SILB2, SILB, False); umhang(k, NA, .36); stiefelbeine(k, NA2, NA3, SILB2); kopf(k, HAUT, None, None, haare=False); rabenhelm(k); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', 0x4a3a44, SILB, bajonett=True), None, c=T, auf=SILB2, haut=HAUT, hand=NA3, beide=lambda k, s: schulter(k, s, SILB2, SILB))
def schnellschuetze(k): hemdrock(k, NA, T); leder47(k, NA2); patronengurt(k, -1, LED2); schaerpe(k, T); stiefelbeine(k, NA2, NA3); kopf(k, HAUT2, None, None, haare=False); halbmaske(k); spitzkapuze(k, T, .08); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', 0x4a3a44, SILB), None, c=NA, auf=T, haut=HAUT2, hand=NA3)
def sprenger(k): hemdrock(k, T, NA3); schuerze(k, LED2, .09, .1, .215, .13); stiefelbeine(k, NA2, NA3); kopf(k, HAUT, None, 'schnurr', haare=False); turban(k, NA, T); halstuch(k, NA3); arme(k, 'fass', None, None, c=NA2, auf=T, haut=HAUT, hand=NA3); pulverfass(k, c=0x5f4840, band=T)
def diener(k, stufe=0):
    if stufe: robe(k, GRAUV, T, -.01, c2=T, mitte=NA2, guertel_=LED2); kopf(k, HAUT2, None, None, haare=False); im_haar = haar(k, 'lang'); halstuch(k, NA); tasche(k, 1); barfuss(k, HAUT2, None, None, NA3); arme(k, 'haengt', None, None, c=T, auf=GRAUV, haut=HAUT2, schiene=None)
    else: hemdrock(k, GRAUV, T); schuerze(k, NA2, .09, .15, .235, .128); guertel(k, LED2); tasche(k, 1); stiefelbeine(k, NA2, NA3); kopf(k, HAUT, None, 'voll', haare=False); spitzkapuze(k, T, .07); arme(k, 'haengt', None, None, c=GRAUV, auf=NA2, haut=HAUT, schiene=None)
def stirnmond(k):
    with k.at((0, .168, .07)): z_sichel(k, .038, SILB)
def mondheiler(k):
    robe(k, TUCHH, T, -.02, c2=T, mitte=NA2, guertel_=LED2); schulterkragen(k, NA, .16, .395, 0, SILB); barfuss(k, HAUT, None, None, NA3); kopf(k, HAUT, None, None, haare=False); haar(k, 'lang')
    with im_kopf(k), wichtig(k): (reifband(k, SILB, .128, .088, .014), stirnmond(k))
    heilertasche(k, LED2); arme(k, 'locker', lambda k, H: heilstab(k, H, art='krumm', holz=0x4a3a44, z=SILB), None, c=TUCHH, auf=T, haut=HAUT, schiene=None)
def bannertraeger(k): robe(k, NA, T, .02, guertel_=LED2); umhang(k, T, .3); barfuss(k, HAUT, None, None, NA3); kopf(k, HAUT, None, None, haare=False); schatten(k); spitzkapuze(k, T, .12, True, SILB); arme(k, 'steht', lambda k, H: banner(k, H, 'zungen', .5, .5, lambda k: z_sichel(k, .15), saum=SILB2), None, c=NA, auf=T, haut=HAUT, hand=NA3)
# ---------- Besondere ----------
def assassine(k):
    """Assassine: schwarzes Gesicht, hohe Kapuze, zerschlitzter Rock, zwei Sichelklingen"""
    steppwams(k, NA, T, .15); riemen(k, 1, LED2, .034); riemen(k, -1, LED2, .034); schaerpe(k, T); umhang(k, T, .38); stiefelbeine(k, NA3, NA2); kopf(k, HAUT, None, None, haare=False); schatten(k); spitzkapuze(k, NA3, .13, True, T); arme(k, 'locker', fest(dolche), fest(lambda k, H: schwert(k, H, .38, 'krumm', SILB, griff_=NA3, seite=-1)), c=NA, auf=T, haut=HAUT, hand=NA3, schiene=SILB2)
def dieb(k):
    """Dieb: Halbmaske, Kopftuch, praller Beutesack mit Flicken und Goldkelch, Wurfhaken"""
    hemdrock(k, T, NA3); riemen(k, -1, LED2, .032); guertel(k, LED2); tasche(k, 1); stiefelbeine(k, NA2, NA3); kopf(k, HAUT, None, 'schnurr', haare=False); halbmaske(k, NA3); turban(k, NA2, NA3)
    with wichtig(k):
        with k.at((.09, .05, .0), 0, 1.12, 0, -.22):
            J = 0xc8ab78; rohr(k, J, [(.02, .14, -.16, .03, .03), (.02, .18, -.19, .1, .085), (.025, .3, -.215, .135, .115), (.03, .42, -.205, .1, .09), (.035, .5, -.18, .045, .045), (.037, .525, -.175, .035, .035), (.04, .57, -.17, .07, .065)], q(13, 8), q(2, 1), 'v', (.8, 1.1)); rohr(k, LED2, [(.036, .505, -.178, .045, .045), (.037, .53, -.175, .042, .042)], q(10, 6), 1); platte(k, T, [(-.045, -.04), (.045, -.04), (.045, .04), (-.045, .04)], .01, (.02, .3, -.335), (.05, PI, 0))
            M = 0xe0b23c; [kugel(k, M, (.04 + x, .578, -.17 + z), .022, 6) for x, z in ((.03, .02), (-.03, .025), (.0, -.035))]; dreh(k, M, [(.03, .58), (.01, .6), (.01, .635), (.034, .66), (.036, .7), (.02, .69)], q(9, 6), p=(.05, 0, -.18))
        rohr(k, TUCHH, [(-.12, .26, .05, .03, .012), (-.13, .2, .05, .034, .012), (-.12, .15, .05, .03, .012)], 7, 1); rohr(k, SILB, [(-.13, .15, .06, .005, .005), (-.135, .08, .065, .005, .005), (-.11, .075, .085, .004, .004), (-.1, .1, .09, .002, .002)], 5, 1)
    arme(k, 'steht', klinge(.3, 'dolch'), None, c=NA2, auf=T, haut=HAUT, hand=NA3, schiene=NA3)
def mondstab(k, H):
    """Stab mit Mondsichel, die eine dunkle Kugel hält"""
    b = schaft(k, H, .74, .24, 0x3a2e3c, .0145, .42); x, y, z = b
    with k.at((x, y + .11, z + .01)), wichtig(k):
        n = q(10, 7); W = [PI * .5 + .6 + i / n * (TAU - 1.2) for i in range(n + 1)]; rohr(k, SILB, [(math.cos(a) * .1, math.sin(a) * .1, 0, .005 + .014 * math.sin(i / n * PI), .005 + .014 * math.sin(i / n * PI)) for i, a in enumerate(W)], 6, 1, up=(0, 0, 1)); kugel(k, 0x6a2ac0, (0, .0, 0), .052, q(12, 8), 'g')
def schattenmagier(k):
    robe(k, NA, T, -.03, w=.168, mitte=T, guertel_=LED2); umhang(k, NA3, .4); federkragen(k, PFL, .18, .375); barfuss(k, HAUT, None, None, NA3); kopf(k, HAUT, None, None, haare=False); schatten(k); spitzkapuze(k, NA, .17, False, SILB); violett(k, 3, .262); arme(k, 'locker', mondstab, rauchhand, c=NA, auf=T, haut=HAUT, hand=NA3, w=1.05, schiene=None)
def rauchhand(k, H):
    with wichtig(k): [kugel(k, c, (H[0] + a, H[1] + b, H[2] + d), r, q(8, 6)) for a, b, d, r, c in ((0, .05, .03, .042, 0x5a478a), (.02, .1, .035, .032, 0x7a5ab4), (-.01, .145, .03, .02, 0xa688e0))]
# ---------- Reiter ----------
def nachtreiter(k, stufe=0):
    pferd(k, 0x4a4558 if not stufe else 0x2e2a3a, 0x1d1a26); decke(k, T, SILB2, .22, 6 if stufe else 0); brustgurt(k, NA3, SILB); sattel(k, LED2); reitbeine(k, NA2, NA3); stufe and rossstirn(k, SILB2)
    with sitz(k): hemdrock(k, NA if stufe else NA2, T); (schuppen(k, SILB2, NA2, n=q(5, 4)) if stufe else leder47(k, NA)); umhang(k, T, .36); kopf(k, HAUT, None, None, haare=False); (schleier(k, T) if not stufe else schatten(k)); spitzkapuze(k, NA, .11 if not stufe else .14, True, None if not stufe else SILB)
    arme_reiter(k, 'reiter', fest(lambda k, H: stange(k, H, 'blatt' if not stufe else 'fluegel', 1.2 if not stufe else 1.35, .34, SILB, 0x4a3a44)), lambda k, H: mondschild(k, H, .14, True), c=NA2 if not stufe else NA, auf=T, haut=HAUT, hand=NA3, schiene=NA3)
def mondritter(k):
    pferd(k, 0xa9a4b8, 0x5a5468); schabracke(k, T, SILB); rossstirn(k, SILB); sattel(k, LED2); reitbeine(k, NA, NA3, SILB)
    with sitz(k): hemdrock(k, NA, T); kuerass(k, SILB2, SILB, False); umhang(k, NA, .34); kopf(k, HAUT, None, None, haare=False); rabenhelm(k, SILB, T)
    arme_reiter(k, 'reiter', fest(lambda k, H: (stange(k, H, 'lang', 1.42, .36, SILB, 0x4a3a44), wimpel(k, schaft(k, H, 1.28, .2, 0x4a3a44, .0125)))), lambda k, H: mondschild(k, H, .155, True), c=NA2, auf=SILB2, haut=HAUT, hand=SILB2, schiene=SILB2, beide=lambda k, s: schulter(k, s, SILB, SILB2))
def rabe3(k, p, ry=0):
    with k.at(p, ry), wichtig(k): kugel(k, NA3, (0, .05, 0), (.036, .038, .06), q(10, 7)); kugel(k, 0x343046, (0, .095, .04), .027, q(9, 6)); rohr(k, 0x8a8496, [(0, .095, .06, .011, .011), (0, .085, .095, .002, .002)], 5, 1); rohr(k, NA3, [(0, .05, -.04, .022, .012), (0, .03, -.11, .024, .006)], 6, 1); kugel(k, AUG, (.019, .1, .055), .006, 5, 'g')
def spaeher(k):
    pferd(k, 0x6a6478, 0x2a2638); decke(k, NA2, T, .16); satteltaschen(k, LED2, TUCHH); sattel(k, LED2); reitbeine(k, NA, NA3)
    with sitz(k): hemdrock(k, T, NA3); umhang(k, NA2, .34); federkragen(k, NA3, .165); kopf(k, HAUT2, None, None, haare=False); schleier(k, NA); spitzkapuze(k, NA2, .09, False); rabe3(k, (.125, .49, -.01), .3)
    arme_reiter(k, 'zuegel', lambda k, H: horn(k, H, SILB, s=1.1), None, c=T, auf=NA3, haut=HAUT2, schiene=NA3)
def nachtdragoner(k):
    pferd(k, 0x3a3546, 0x1d1a26); decke(k, T, SILB2, .18); holster(k); brustgurt(k, NA3, SILB); sattel(k, LED2); reitbeine(k, NA2, NA3)
    with sitz(k): uniformrock(k, NA2, T, SILB, 'einzel', T); umhang(k, T, .26); kopf(k, HAUT, None, None); schleier(k, NA3); schlapphut(k, NA3, T, PFL, .165)
    arme_reiter(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner', 0x4a3a44, SILB), None, c=NA2, auf=T, haut=HAUT, hand=NA3)
def schattenkuerassier(k):
    pferd(k, 0x252130, 0x15131c); decke(k, T, SILB, .28, 7, .12, -.25, AUG if False else SILB2); rossstirn(k, SILB2); brustgurt(k, NA3, SILB, PFL); sattel(k, LED2); reitbeine(k, NA, NA3, SILB2)
    with sitz(k): uniformrock(k, T, NA3, SILB, None); kuerass(k, 0x5d5870, SILB, True); umhang(k, NA3, .36); kopf(k, HAUT, None, None, haare=False); schatten(k); spitzkapuze(k, NA3, .15, False, SILB)
    arme_reiter(k, 'zuegel', fest(lambda k, H: schwert(k, H, .6, 'saebel', SILB, griff_=NA3)), None, c=T, auf=SILB2, haut=HAUT, hand=NA3, beide=lambda k, s: schulter(k, s, 0x5d5870, SILB))
FIG = volk((), u_f47=assassine, u_spear_f47=nachtspiess, u_spear_f47_1=lambda k: nachtspiess(k, 1), u_sword_f47=klingenbruder, u_sword_f47_1=lambda k: klingenbruder(k, 1), u_archer_f47=rabenbogen, u_archer_f47_1=lambda k: rabenbogen(k, 1), u_xbow_v47=doppelarmbrust, u_musk_v47=nachtschuetze, u_skirm_v47=rabenschuetze, u_gren_v47=rauchwerfer, u_gunner_f47=handrohr, u_guard_v47=klingenwache, u_rep_f47=schnellschuetze, u_keg_f47=sprenger, u_worker_f47=diener, u_worker_f47_1=lambda k: diener(k, 1),
    u_rider_f47=nachtreiter, u_rider_f47_1=lambda k: nachtreiter(k, 1), u_knight_f47=mondritter, u_scout_f47=spaeher, u_drag_f47=nachtdragoner, u_cuir_v47=schattenkuerassier, u_banner_f47=bannertraeger, u_healer_f47=mondheiler, u_sp47a_v47=dieb, u_sp47b_v47=schattenmagier)
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(47, FIG)
