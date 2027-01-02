# Neuer Bildstil: Truppen der Pestärzte (Volk 45) aus stilkit.py: gewachste Mäntel, breite schwarze Hüte, Schnabelmasken aus Knochen, Leder und Stahl, Phiolen am Gürtel, Räucherkugeln; dazwischen offene Gesichter (Gärtner, Nonne, Bannerträger)
#   Blender -b --factory-startup --python bannermark/blender/stilf_45.py [-- bild.png fern u_musk_v45 …]      danach: node bannermark/tools/pack.mjs st45 sh45
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
import stilkit as K
from stilextra_besondere import z_maske, z_kolben
from stilextra_orient import fest
from stilextra_altorient import wagenrad
S.GOLD = M_GOLD; S.GRENZE[False] = (1740, 2530)
SCHW, SCHW2, GRUENM, BRAUNM, AUB, LEINB, GELB, VIO, KN, LEDM, SUD = 0x34323b, 0x48454f, 0x4a5e4e, 0x6a5038, 0x5d4768, 0xe6dcc2, 0xe6c23c, 0x8a68b0, 0xe9dfc6, 0x9a6540, 0x35a026
K.HALTUNG['karre'] = (((.035, -.1, .03), (.02, -.14, .125)), ((-.035, -.1, .03), (-.02, -.14, .125)))
def schnabel(k, c=KN, l=.17, tief=.06, glas=0x24503a, naht=LED2, kappe=True):
    """Schnabelmaske: Gesichtsteil, gebogener Schnabel mit Naht, zwei runde Gläser in Messing"""
    with im_kopf(k), wichtig(k):
        kugel(k, c, (0, .07, .03), (.08, .078, .066), q(14, 8)); rohr(k, c, [(0, .084, .07, .046, .046), (0, .076, .075 + l * .38, .035, .036), (0, .052, .075 + l * .75, .02, .023), (0, .07 - tief, .075 + l * 1.1, .005, .007)], q(12, 6), q(2, 1), 'v', (1.08, .86)); q(1, 0) and rohr(k, naht, [(0, .128, .085, .005, .004), (0, .113, .075 + l * .4, .005, .004), (0, .076, .075 + l * .75, .004, .004)], 5, 2)
        for e in (1, -1): dreh(k, [M_GOLD, M_GOLD, glas], [(.029, -.014), (.03, .01), (.021, .013), (0, .012)], q(14, 7), 'v', (e * .038, .108, .083), (PI / 2, e * .34, 0))
        q(1, 0) and reifband(k, naht, .1, .0855, .014)
def gugel(k, c, kragen=True, spitz=0.):
    """Kapuze mit geschlossener Stirn"""
    kapuze(k, c, kragen, spitz)
    with im_kopf(k), wichtig(k): kugel(k, c, (0, .128, -.006), (.086, .048, .08), q(12, 8), mt(c))
def arzthut(k, c=SCHW, band=T, r=.185, h=.215, schmal=.064, feder=None, welle=.012):
    """Breiter flacher Doktorhut mit hoher Krone"""
    with im_kopf(k):
        with wichtig(k): dreh(k, [tint(c, .6), tint(c, .6), tint(c, 1.3), c, c], [(.07, .118), (r * .8, .113), (r, .118), (r, .127), (r * .75, .127), (.074, .131)], q(28, 12), mt(c), (0, 0, -.012), defo=lambda a, R, y: (R, y + (welle * math.cos(2 * a) if R > .1 else 0))); dreh(k, c, [(.083, .123), (.078, .16), (schmal + .006, h - .012), (schmal - .006, h), (0, h - .002)], q(20, 10), mt(c), (0, 0, -.012), g=(.9, 1.2)); reifband(k, band, .129, .0845, .026)
        feder and rohr(k, feder, [(.078, .15, -.01, .006, .006), (.09, .22, -.04, .012, .024), (.075, .28, -.11, .014, .034), (.05, .27, -.18, .008, .018), (.04, .25, -.2, .003, .004)], 7, 2, mt(feder), (.85, 1.12), up=(1, 0, 0))
def spitzhut(k, c, band, r=.17, h=.34, biegt=.07):
    """Hoher spitzer Hut mit geknickter Spitze"""
    with im_kopf(k), wichtig(k): dreh(k, [tint(c, .6), tint(c, 1.25), c], [(.07, .118), (r, .118), (r, .127), (.074, .131)], q(24, 11), mt(c), (0, 0, -.012)); rohr(k, c, [(0, .124, -.012, .084, .084), (0, .2, -.012, .056, .056), (biegt * .3, .26, -.035, .034, .034), (biegt, h - .03, -.08, .017, .017), (biegt * 1.9, h - .05, -.13, .003, .003)], q(14, 8), q(2, 1), mt(c), (.9, 1.15)); reifband(k, band, .13, .084, .026)
def phiole(k, p, s=1., c=SUD):
    """Kleine Glasphiole mit Korken"""
    with wichtig(k): dreh(k, [0x7fdc58 if c == SUD else c, 0x7fdc58 if c == SUD else c, 0xcfe4b8, 0xcfe4b8, LEDM], [(0, -.03 * s), (.024 * s, -.022 * s), (.028 * s, .0), (.01 * s, .024 * s), (.011 * s, .04 * s), (0, .05 * s)], q(9, 6), 'v', p)
def phiolen(k, n=3, y=.235):
    for i, c in zip(range(n), (SUD, VIO, 0xe08a20, SUD)): a = -.75 + i * 1.5 / max(1, n - 1); phiole(k, (math.sin(a) * .145, y, math.cos(a) * .125), .95, c)
def wurfphiole(k, H): phiole(k, (H[0], H[1] + .05, H[2] + .03), 1.75)
def cape(k, c=SCHW, saum=None, r=.17, y=.37): schulterkragen(k, c, r, y, 0, saum)
def mantel(k, c=SCHW, kragen=T, l=.03, guert=LED2, cape_=None): feldmantel(k, c, l, M_GOLD, kragen, guert, cape_)
def heft(k, H, L=.44, art='degen'): schwert(k, H, L, art, griff_=LED2)
def maskenschild(k, H, r=.16, c=T, reiter=False, rand=STAHL2, form='rund', g=None): schild(k, (-.1, H[1], H[2]) if reiter else (-.045, H[1], H[2] + .05), form, g or (r, r), -1.05 if reiter else -.4, -.1, c, rand, .03, None, lambda k: z_maske(k, r * .74))
def raeucher(k, H):
    """Räucherkugel an der Kette"""
    with wichtig(k): rohr(k, M_GOLD, [(H[0], H[1], H[2], .005, .005), (H[0] + .01, H[1] - .12, H[2] + .03, .005, .005)], 4, 1); dreh(k, [M_GOLD, M_KUPFER, M_GOLD, M_GOLD], [(0, -.07), (.03, -.055), (.04, -.025), (.028, .005), (0, .03)], q(10, 7), 'v', (H[0] + .01, H[1] - .14, H[2] + .03)); kugel(k, 0xff8a2a, (H[0] + .01, H[1] - .16, H[2] + .068), .012, 6, 'g')
# ---------- Fußvolk ----------
def seuchenspiess(k, stufe=0):
    """Stadtwächter mit Seuchengabel, Kapuze in Spielerfarbe; aufgewertet Hut, Brustleder und Stahlmaske"""
    mantel(k, BRAUNM if not stufe else SCHW, T, .06); stiefelbeine(k, SCHW2, LED2)
    if stufe: lederpanzer(k, LED, M_GOLD); cape(k, T, M_GOLD)
    else: cape(k, SCHW)
    kopf(k, HAUT, None, None, haare=False); schnabel(k, LEDM if not stufe else STAHL); (gugel(k, T, False, .1) if not stufe else arzthut(k, SCHW, T, .18, .24, feder=T))
    arme(k, 'steht', fest(lambda k, H: stange(k, H, 'gabel' if not stufe else 'partisane', 1.0 if not stufe else 1.16, .3)), lambda k, H: maskenschild(k, H, .165), c=BRAUNM if not stufe else SCHW, auf=T, haut=HAUT, hand=LED2, schiene=LED2)
def skalpell(k, stufe=0):
    """Wundarzt mit langem Messer: Lederschürze; aufgewertet Kettenhemd, Degen und hoher Hut"""
    if stufe: hemdrock(k, T, M_GOLD); kettenhemd(k, KETTE, .2, None) if q(1, 0) else kuerass(k, KETTE, None, False); cape(k, SCHW, M_GOLD)
    else: hemdrock(k, T, LEINB); schuerze(k, LED, .09, .2, .235, .128); cape(k, SCHW)
    guertel(k, LED2); phiolen(k, 2); stiefelbeine(k, SCHW2, LED2); kopf(k, HAUT2, None, None, haare=False); schnabel(k, LEDM if stufe else KN, .15); arzthut(k, SCHW, T if stufe else GELB, .175, .2 if not stufe else .26)
    arme(k, 'steht', fest(lambda k, H: heft(k, H, .4 if not stufe else .52, 'dolch' if not stufe else 'degen')), lambda k, H: maskenschild(k, H, .155, T, rand=LED2 if not stufe else M_GOLD), c=T, auf=SCHW, haut=HAUT, hand=LED2, schiene=LED2)
def kraeuterschuetze(k, stufe=0):
    """Kräutersammler mit Bogen: grüne Zipfelkapuze und offenes Gesicht; aufgewertet Maske und Umhang"""
    hemdrock(k, GRUENM, T); koecher(k); stufe and umhang(k, T, .3); riemen(k, 1, LED, .034); guertel(k, LED2); tasche(k, 1); phiolen(k, 2); stiefelbeine(k, BRAUNM, LED2); kopf(k, HAUT if stufe else HAUT2, None, None if stufe else 'voll', haare=False); stufe and schnabel(k, LEDM, .14); gugel(k, GRUENM if not stufe else T, True, .2); arme(k, 'bogen', pfeil, lambda k, H: bogen(k, H, .42), c=T if not stufe else GRUENM, auf=LEINB, haut=HAUT, schiene=LED2)
def armbrustarzt(k): mantel(k, AUB, T, .05, LED2, SCHW); koecher(k); phiolen(k, 2); stiefelbeine(k, SCHW2, LED2); kopf(k, HAUT, None, None, haare=False); schnabel(k, KN, .16); arzthut(k, SCHW, 0x6fae4a, .18, .2); arme(k, 'armbrust', armbrust, None, c=T, auf=SCHW, haut=HAUT, hand=LED2)
def musketier(k): mantel(k, SCHW, T, .02, LED2, T); patronengurt(k, 1, LED); phiolen(k, 3); stiefelbeine(k, SCHW2, LED2); kopf(k, HAUT, None, None, haare=False); schnabel(k, KN, .17); arzthut(k, SCHW, T, .165, .3, .075); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ, bajonett=True), None, c=SCHW, auf=T, haut=HAUT, hand=LEINB)
def waldgaenger(k): hemdrock(k, GRUENM, LEINB); umhang(k, T, .24); riemen(k, 1, LED2, .036); pulverhorn(k); tasche(k, 1); guertel(k, LED2); stiefelbeine(k, BRAUNM, LED2, LED); kopf(k, HAUT2, None, 'voll', haare=False); schlapphut(k, GRUENM, T, T, .17); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'buechse', HOLZ2), None, c=T, auf=LEINB, haut=HAUT2, schiene=LED2)
def glutwerfer(k): mantel(k, BRAUNM, GELB, .05); schuerze(k, LED2, .09, .17, .235, .128); riemen(k, 1, T, .05); cape(k, T); stiefelbeine(k, SCHW2, LED2); kopf(k, HAUT, None, None, haare=False); schnabel(k, LEDM, .14, glas=0x8a4a1a); gugel(k, T, False, .02); arme(k, 'wurf', lambda k, H: topf(k, H, 0x6a4a3a, GELB, .054), None, c=BRAUNM, auf=T, haut=HAUT, hand=LED2, schiene=LED2)
def handbuechse(k): mantel(k, SCHW, T, .06); cape(k, SCHW2, T); pulverhorn(k); stiefelbeine(k, BRAUNM, LED2); kopf(k, HAUT2, None, 'schnurr', haare=False); gugel(k, SCHW, False, .06); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'donner', HOLZ2), None, c=T, auf=LEINB, haut=HAUT2, hand=LED2)
def leibgarde(k):
    """Garde des Oberarztes: Uniform in Spielerfarbe, weiße Halsbinde, Goldschnabel, Federhut"""
    uniformrock(k, T, LEINB, riemen_='kreuz', rc=LED2, weste=LEINB); umhang(k, SCHW, .34); guertel(k, LED2, M_GOLD); stiefelbeine(k, LEINB, LED2, LED); kopf(k, HAUT, None, None, haare=False); schnabel(k, tint(M_GOLD, .9), .15, naht=LED2); arzthut(k, SCHW, M_GOLD, .185, .2, .066, GELB); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ2, M_GOLD), None, c=T, auf=LEINB, haut=HAUT, hand=LEINB, beide=lambda k, s: epaulette(k, s, M_GOLD))
def repetierer(k): mantel(k, SCHW2, T, .06); cape(k, T); patronengurt(k, 1, LED); patronengurt(k, -1, LED); stiefelbeine(k, SCHW, LED2); kopf(k, HAUT, None, None, haare=False); schnabel(k, LEDM, .12); arzthut(k, LED2, T, .16, .19, .07); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier'), None, c=SCHW2, auf=T, haut=HAUT, hand=LED2)
def sprengarzt(k): mantel(k, BRAUNM, T, .07); schuerze(k, LED2, .09, .1, .215, .13); stiefelbeine(k, SCHW2, LED2); kopf(k, HAUT2, None, None, haare=False); schnabel(k, LEDM, .11); gugel(k, T, True, .08); arme(k, 'fass', None, None, c=LEINB, auf=LED2, haut=HAUT, hand=LED2); pulverfass(k)
def gaertner(k, stufe=0):
    """Gärtner mit Strohhut und Bart; aufgewertet Beginenschwester mit weißer Haube und Kräutertasche"""
    if stufe: robe(k, AUB, LEINB, -.01, mitte=LEINB, guertel_=LED2); cape(k, LEINB, None, .13, .41); kopf(k, HAUT, None, None, haare=False); haubentuch(k); tasche(k, 1); phiolen(k, 2); barfuss(k, HAUT, None, None, LED2); arme(k, 'haengt', None, None, c=T, auf=LEINB, haut=HAUT, schiene=None)
    else: hemdrock(k, LEINB, T); schuerze(k, GRUENM, .09, .14, .235, .13); guertel(k, LED2); tasche(k, 1); stiefelbeine(k, BRAUNM, LED2); kopf(k, HAUT2, None, 'voll', haare=True); halstuch(k, T); kegelhut(k, STROH, .18, .09, None, T); arme(k, 'haengt', None, None, c=LEINB, auf=T, haut=HAUT2, schiene=None)
def haubentuch(k, breit=False):
    """Weiße Haube; breit = Flügelhaube der Heilerin"""
    with im_kopf(k), wichtig(k):
        haube(k, WEISS, [(.088, .122), (.094, .14), (.085, .168), (.05, .188), (0, .194)], .1, .17, q(20, 10)); rohr(k, T, [(-.09, .11, .03, .006, .01), (-.062, .132, .072, .006, .01), (0, .14, .094, .006, .01), (.062, .132, .072, .006, .01), (.09, .11, .03, .006, .01)], 6, 2, 't')
        if breit:
            for e in (1, -1): haut_(k, WEISS, [[(e * .03, .15, .07), (e * .04, .185, -.02), (e * .03, .15, -.11)], [(e * .13, .2, .1), (e * .15, .235, -.02), (e * .13, .19, -.13)], [(e * .24, .165, .11), (e * .27, .19, -.02), (e * .22, .15, -.12)], [(e * .29, .1, .08), (e * .3, .11, -.02), (e * .26, .09, -.09)]], e)
def haut_(k, c, R, e):
    R = R if e > 0 else [r[::-1] for r in R]; gitter(k, R, lambda a, b: tint(c, 1 - .05 * (a % 2)), False, (0, 1, 0), True, .75)
def heilerin(k):
    """Heilerin: Flügelhaube, offenes Gesicht, grünes Licht, Kräuterkorb"""
    robe(k, WEISS, T, -.02, c2=T, mitte=GRUENM, guertel_=LED2); cape(k, T, M_GOLD, .15, .39); barfuss(k, HAUT, None, None, LED2); kopf(k, HAUT, None, None, haare=False); haubentuch(k, True); heilertasche(k); arme(k, 'locker', lambda k, H: heilstab(k, H, art='ast'), korb, c=WEISS, auf=T, haut=HAUT, schiene=None)
def bannertraeger(k): mantel(k, SCHW, T, .02); cape(k, T, M_GOLD); stiefelbeine(k, SCHW2, LED2); kopf(k, HAUT, None, 'schnurr'); arzthut(k, SCHW, GELB, .19, .2, feder=GELB); arme(k, 'steht', lambda k, H: banner(k, H, 'quer', .52, .48, lambda k: z_maske(k, .17)), raeucher, c=SCHW, auf=T, haut=HAUT, hand=LED2)
# ---------- Besondere ----------
def pestdoktor(k):
    """Pestdoktor: bodenlanger schwarzer Mantel, Kragen in Spielerfarbe, Knochenschnabel, leuchtende Phiole, Phiolengurt"""
    robe(k, SCHW, T, -.03, w=.165, guertel_=LED2); umhang(k, SCHW2, .4); cape(k, T, M_GOLD, .18, .365); riemen(k, 1, LED, .04); phiolen(k, 4, .24); barfuss(k, HAUT, None, None, LED2); kopf(k, HAUT, None, None, haare=False); schnabel(k, KN, .21, .09, SUD); arzthut(k, SCHW, T, .215, .235); arme(k, 'wurf', wurfphiole, None, c=SCHW, auf=T, haut=HAUT, hand=LEINB, w=1.04)
def ratte(k, p, ry, s=1., c=0x8a7868):
    with k.at(p, ry, s), wichtig(k): rohr(k, c, [(0, .035, -.07, .012, .012), (0, .045, -.04, .034, .034), (0, .042, .02, .03, .03), (0, .04, .06, .018, .018), (0, .035, .095, .005, .005)], q(8, 5), 1); rohr(k, 0xd6a08a, [(0, .03, -.07, .007, .007), (.02, .014, -.13, .006, .006), (-.01, .012, -.19, .002, .002)], 4, 1); [kugel(k, 0xd6a08a, (e * .018, .068, .045), (.012, .014, .005), 5) for e in (1, -1)]
def floete(k, H):
    a = Vector((H[0], H[1] - .06, H[2] - .02)); b = Vector((H[0], H[1] + .36, H[2] + .26)); rohr(k, 0xb98a50, [(*a, .012, .012), (*b, .016, .016)], 7, 1); [rohr(k, c, [(*(a.lerp(b, t)), .019, .019), (*(a.lerp(b, t + .05)), .019, .019)], 7, 1, mt(c)) for t, c in ((.3, T), (.93, M_GOLD))]; q(1, 0) and [kugel(k, 0x2a1c14, a.lerp(b, t) + Vector((0, .009, -.011)), .006, 5) for t in (.45, .55, .65, .75)]
def rattenfaenger(k):
    """Rattenfänger: bunter Flickenrock, spitzer Federhut in Spielerfarbe, Flöte, zwei Ratten am Saum"""
    hemdrock(k, T, GELB); zackenrock(k); cape(k, GELB, VIO, .16, .385); schaerpe(k, VIO); stiefelbeine(k, VIO, LED2); kopf(k, HAUT, None, 'schnurr', haare=False); haar(k, 'lang'); spitzhut(k, T, GELB, .165, .36)
    with im_kopf(k), wichtig(k): [rohr(k, c, [(-.08, .14, -.01, .005, .005), (-.12, .25, -.05 - i * .03, .01, .022), (-.11, .33, -.13 - i * .03, .008, .018), (-.09, .35, -.19 - i * .03, .002, .003)], 6, 1, up=(1, 0, 0)) for i, c in enumerate((WEISS, 0x4f9a8a))]
    arme(k, 'locker', fest(floete), None, c=T, auf=GELB, haut=HAUT, schiene=VIO); ratte(k, (.15, -.05, .16), .5, 1.15); ratte(k, (-.17, -.05, .1), -.4, 1.05, 0x6a5a50)
def zackenrock(k):
    with wichtig(k): [tuch(k, c, lambda u, v, a=a: (math.sin(a + (u - .5) * .62 * (1 - .75 * v)) * (.118 + .045 * v), .275 - .15 * v, math.cos(a + (u - .5) * .62 * (1 - .75 * v)) * (.1 + .05 * v)), 2, 2) for a, c in [(i / 8 * TAU, (GELB, VIO, T, 0x4f9a8a)[i % 4]) for i in range(8)]]
def totengraeber(k):
    """Totengräber: schwarzer Umhang, Hut, Handkarren mit Decke, Laterne und Setzlingen"""
    mantel(k, SCHW, T, .03); umhang(k, T, .36); cape(k, SCHW2); stiefelbeine(k, BRAUNM, LED2); kopf(k, HAUT2, None, None, haare=False); schnabel(k, KN, .15); arzthut(k, SCHW, T, .2, .17, .07)
    arme(k, 'karre', None, None, c=SCHW, auf=T, haut=HAUT, hand=LED2); HO_, HO2 = 0x8a6540, 0x5a4230
    with wichtig(k):
        [rohr(k, HO2, [(e * .14, .36, .06, .012, .012), (e * .125, .27, .42, .012, .012), (e * .115, .2, .82, .012, .012)], 6, 1) for e in (1, -1)]; gitter(k, [[(-x, y, a), (x, y, a), (x, y, b), (-x, y, b)] for y, x, a, b in ((.2, .12, .38, .78), (.36, .17, .33, .84))], lambda a, b: tint(HO_, (1, .88)[b % 2]), True); platte(k, HO2, [(-.12, -.2), (.12, -.2), (.12, .2), (-.12, .2)], .014, (0, .215, .58), (-PI / 2, 0, 0)); [rohr(k, T, [(e * .172, .36, .33, .012, .016), (e * .172, .36, .84, .012, .016)], 6, 1, 't') for e in (1, -1)]; [rohr(k, T, [(-.172, .36, z, .012, .016), (.172, .36, z, .012, .016)], 6, 1, 't') for z in (.33, .84)]
        rohr(k, T, [(-.13, .37, .45, .05, .085), (.13, .37, .45, .05, .085)], q(12, 8), 1, 't', up=(0, 0, 1)); rohr(k, GELB, [(-.02, .37, .45, .053, .089), (.02, .37, .45, .053, .089)], q(12, 6), 1); kugel(k, 0x4a3828, (0, .33, .69), (.13, .06, .12), q(8, 6))
        for x, z, c in ((-.07, .64, VIO), (.06, .66, WEISS), (-.01, .76, GELB))[:q(3, 2)]: rohr(k, 0x6f9a58, [(x, .36, z, .006, .006), (x, .45, z, .005, .005)], 4, 1); kugel(k, c, (x, .46, z), .02, q(6, 5))
        rohr(k, EISEN, [(-.15, .34, .8, .009, .009), (-.15, .6, .81, .009, .009), (-.14, .63, .86, .008, .008), (-.13, .6, .89, .006, .006)], 5, 1); dreh(k, [EISEN, 0xffc25a, EISEN, EISEN], [(.03, .47), (.026, .485), (.032, .55), (.036, .556), (0, .59)], q(6, 5), "v", (-.13, 0, .89)); kugel(k, 0xff9a2a, (-.13, .515, .89), (.03, .032, .03), 6, 'g')
        rohr(k, HOLZ, [(.15, .4, .36, .01, .01), (.15, .43, .86, .01, .01)], 6, 1); platte(k, STAHL, [(-.05, 0), (.05, 0), (.055, .1), (0, .16), (-.055, .1)], .012, (.15, .43, .85), (PI / 2 - .1, 0, 0)); rohr(k, EISEN, [(-.2, .13, .6, .012, .012), (.2, .13, .6, .012, .012)], 6, 1); [rohr(k, HO2, [(e * .11, .2, .6, .016, .016), (e * .11, .13, .6, .016, .016)], 5, 1) for e in (1, -1)]
    for i, e in enumerate((1, -1)): wagenrad(k, i, (e * .185, .13, .6), .13, q(6, 4), HO2, EISEN, .03)
# ---------- Reiter ----------
def rossmaske(k, c=LEDM):
    """Schnabelhaube für das Pferd"""
    rossstirn(k, c)
def spiessreiter(k, stufe=0):
    pferd(k, 0x5a4034 if not stufe else 0x3a3236, 0x2a2024); decke(k, T, GELB if not stufe else M_GOLD, .2, 5, quasten=VIO if stufe else None); brustgurt(k, LED2, M_GOLD); sattel(k, LED2); reitbeine(k, SCHW2, LED2)
    with sitz(k): hemdrock(k, SCHW if stufe else BRAUNM, T); (lederpanzer(k, LED, M_GOLD) if not stufe else kuerass(k, STAHL, M_GOLD, False)); umhang(k, T, .34); cape(k, SCHW); kopf(k, HAUT, None, None, haare=False); schnabel(k, KN if not stufe else LEDM, .16); arzthut(k, SCHW, T, .18, .2 if not stufe else .25, feder=T if stufe else None)
    arme_reiter(k, 'reiter', lambda k, H: (stange(k, H, 'blatt', 1.15 if not stufe else 1.3, .34), stufe and wimpel(k, schaft(k, H, 1.14, .2, HOLZ, .0125))), lambda k, H: maskenschild(k, H, .135, T, True), c=SCHW if stufe else BRAUNM, auf=T, haut=HAUT, hand=LED2)
def stahlschnabel(k):
    """Schwerer Ritter: Schimmel mit Schabracke, Topfhelm mit Stahlschnabel"""
    pferd(k, 0xd9d2c6, 0xa8a098); schabracke(k, T, M_GOLD); rossstirn(k, STAHL); sattel(k, LED2); reitbeine(k, SCHW2, LED2, STAHL)
    with sitz(k): hemdrock(k, SCHW, T); kuerass(k, STAHL, M_GOLD, False); umhang(k, SCHW, .32); kopf(k, HAUT, None, None, haare=False); helm45(k, STAHL)
    arme_reiter(k, 'reiter', fest(lambda k, H: (stange(k, H, 'lang', 1.42, .36), wimpel(k, schaft(k, H, 1.28, .2, HOLZ, .0125)))), lambda k, H: maskenschild(k, H, .14, T, True, M_GOLD, 'wappen', (.13, .17)), c=KETTE, auf=STAHL2, haut=HAUT, hand=STAHL2, schiene=STAHL, beide=lambda k, s: schulter(k, s, STAHL, M_GOLD))
def helm45(k, c=STAHL, feder=T):
    haube(k, c, [(.096, .03), (.1, .09), (.092, .14), (.064, .185), (.02, .205), (0, .207)], .04, .1, q(20, 10)) if False else None
    with im_kopf(k), wichtig(k): dreh(k, [tint(c, .85), c, tint(c, 1.1), c], [(.092, .02), (.099, .08), (.094, .14), (.06, .19), (0, .21)], q(18, 9)); rohr(k, feder, [(0, .2, -.02, .01, .01), (0, .27, -.03, .024, .03), (0, .3, -.1, .02, .034), (0, .25, -.18, .006, .01)], 8, 2, mt(feder), up=(1, 0, 0))
    schnabel(k, tint(c, 1.12), .17, .07, 0x24503a, M_GOLD)
def eilbote(k):
    pferd(k, 0x8a6a4a, 0x3a2a20); decke(k, GELB, T, .16); satteltaschen(k, LED, LEINB); sattel(k, LED); reitbeine(k, BRAUNM, LED2)
    with sitz(k): hemdrock(k, GRUENM, LEINB); umhang(k, T, .32); riemen(k, 1, LED, .036); kopf(k, HAUT, None, None); arzthut(k, GRUENM, GELB, .165, .18, .07, WEISS)
    arme_reiter(k, 'zuegel', lambda k, H: horn(k, H, M_KUPFER, s=1.15), None, c=T, auf=LEINB, haut=HAUT)
def dragoner(k):
    pferd(k, 0x4a3a34, 0x221a1c); decke(k, T, GELB, .18); holster(k); brustgurt(k, LED2, M_GOLD); sattel(k, LED2); reitbeine(k, LEINB, LED2)
    with sitz(k): uniformrock(k, SCHW2, T, riemen_='einzel', rc=LEINB); cape(k, T); kopf(k, HAUT2, None, None, haare=False); schnabel(k, LEDM, .13); arzthut(k, SCHW, GELB, .17, .19, .07)
    arme_reiter(k, 'gewehr', lambda k, H: gewehr(k, H, 'karabiner', HOLZ), None, c=SCHW2, auf=T, haut=HAUT, hand=GELB)
def kuerassier(k):
    """Kürassier: schwarzer Panzer, Helm mit Messingschnabel, Degen"""
    pferd(k, 0x33292c, 0x1f1a1c); decke(k, T, M_GOLD, .27, 6, .12, -.25, M_GOLD); rossstirn(k, M_GOLD); brustgurt(k, LED2, M_GOLD, VIO); sattel(k, LED2); reitbeine(k, LEINB, LED2, STAHL2)
    with sitz(k): uniformrock(k, T, GELB, riemen_=None); kuerass(k, 0x5d5f68, M_GOLD, True); umhang(k, AUB, .32); kopf(k, HAUT, None, None, haare=False); helm45(k, 0x5d5f68, GELB)
    arme_reiter(k, 'zuegel', fest(lambda k, H: schwert(k, H, .56, 'degen', parier=M_GOLD)), None, c=T, auf=M_GOLD, haut=HAUT, hand=LED2, beide=lambda k, s: schulter(k, s, 0x5d5f68, M_GOLD))
FIG = volk((), u_f45=pestdoktor, u_spear_f45=seuchenspiess, u_spear_f45_1=lambda k: seuchenspiess(k, 1), u_sword_f45=skalpell, u_sword_f45_1=lambda k: skalpell(k, 1), u_archer_f45=kraeuterschuetze, u_archer_f45_1=lambda k: kraeuterschuetze(k, 1), u_xbow_v45=armbrustarzt, u_musk_v45=musketier, u_skirm_v45=waldgaenger, u_gren_v45=glutwerfer, u_gunner_f45=handbuechse, u_guard_v45=leibgarde, u_rep_f45=repetierer, u_keg_f45=sprengarzt, u_worker_f45=gaertner, u_worker_f45_1=lambda k: gaertner(k, 1),
    u_rider_f45=spiessreiter, u_rider_f45_1=lambda k: spiessreiter(k, 1), u_knight_f45=stahlschnabel, u_scout_f45=eilbote, u_drag_f45=dragoner, u_cuir_v45=kuerassier, u_banner_f45=bannertraeger, u_healer_f45=heilerin, u_sp45a_v45=rattenfaenger, u_sp45b_v45=totengraeber)
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(45, FIG)
