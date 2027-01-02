# Neuer Bildstil: Truppen der Russen (Volk 32). Strelitzen in langen Röcken mit Bardiche, Bojaren im Schuppenpanzer mit hoher Pelzmütze, Druschina mit Mandelschild, Regimenter in grünen Röcken mit Dreispitz und Grenadiermütze, Bäuerin im Sarafan mit Kokoschnik, sibirischer Pelzjäger
#   Blender -b --factory-startup --python bannermark/blender/stilf_32.py      danach: node bannermark/tools/pack.mjs st32 sh32      Ansehen: … -- bild.png [fern] [musk …]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
from stilf_39 import rohr_kragen
from stilf_56 import schnuere, bz
import stilkit as _K
def _fest(alt):
    """Beim Kürzen der Fernfassung bleiben Unterarme stehen, sonst schwebt die Hand"""
    def f(k, *a, **kw):
        if getattr(k, '_grob', 0): return alt(k, *a, **kw)
        with wichtig(k): return alt(k, *a, **kw)
    return f
_K.arm = _fest(_K.arm)
stange = _K.stange = _fest(_K.stange); axt = _K.axt = _fest(_K.axt)      # Spitzen und Schneiden ebenso
def klinge(k, H, *a, **kw):
    """Schwert, dessen Griff auch in der Fernfassung stehen bleibt"""
    with wichtig(k): schwert(k, H, *a, **kw)
S.GOLD = M_GOLD; S.GRENZE[False] = (1420, 2120); S.GRENZE[True] = (7900, 11200)
KIRSCH, LEINEN, TANNE, GELBS, ARMJAK, STF, BLAUD, BAST, WEISSM = 0xb5332e, 0xf1e8d6, 0x3f6e4c, 0xe2aa38, 0x8f8272, 0x342c30, 0x38568c, 0xc9a566, 0xf3efe6
def bart(k, c=None, lang=.1):
    """Langer, breiter Vollbart bis auf die Brust"""
    with im_kopf(k), wichtig(k): rohr(k, c or HAAR[0], [(0, .07, .055, .062, .035), (0, .03, .07, .06, .036), (0, .07 - lang * .8, .085, .042, .026), (0, .06 - lang * 1.15, .085, .01, .008)], q(12, 7), q(2, 1), 'v', (1.08, .82), fold=lambda t, h: 1 + .07 * math.cos(h * 7 + t * 9))
def litzen(k, c=GOLD, n=5, w=.055):
    """Breite Querlitzen auf dem langen Rock der Strelitzen"""
    with wichtig(k):
        for i in range(q(n, max(3, n - 2))): y = .46 - i * (.165 / (q(n, max(3, n - 2)) - 1)); [strang(k, c, [(e * .01, y, bz(.01, y, 1.14, .01)), (e * w, y, bz(w, y, 1.14, .01))], q(.0095, .011), 4) for e in (1, -1)]
def kaftan(k, c=T, c2=GOLD, guert=KIRSCH, l=.055, futter=None, litze=GOLD, kragen=True):
    """Langer Rock bis zu den Stiefeln, Stehkragen, Litzen, Schärpe"""
    mantelkleid(k, c, c2, l, .15, futter, None); litze is not None and litzen(k, litze); kragen and rohr(k, c, [(0, .498, 0, .08, .07), (0, .54, -.006, .07, .066)], q(16, 9), 1, mt(c)); guert is not None and schaerpe(k, guert, False)
def strelmuetze(k, c=T, pelz=FELL_BRAUN, h=.25):
    """Weiche Tuchmütze mit Pelzrand, Spitze leicht geknickt"""
    with im_kopf(k), wichtig(k): rohr(k, pelz, [(0, .108, -.004, .092, .094), (0, .125, -.004, .106, .108), (0, .15, -.004, .104, .106), (0, .162, -.004, .088, .09)], q(20, 10), 1, mt(pelz), (.85, 1.25), fold=lambda t, a: 1 + .03 * math.cos(a * 10 + t * 8)); rohr(k, c, [(0, .15, -.004, .09, .092), (0, .2, -.008, .078, .078), (.01, h - .01, -.018, .046, .046), (.03, h + .015, -.035, .012, .012)], q(16, 9), q(2, 1), mt(c)); kugel(k, GOLD, (.035, h + .02, -.04), .015, 6)
def bojarenhut(k, pelz=FELL_BRAUN, c=T, h=.3):
    """Hohe, nach oben breitere Pelzmütze der Bojaren"""
    with im_kopf(k), wichtig(k): rohr(k, pelz, [(0, .11, -.004, .088, .09), (0, .13, -.004, .097, .099), (0, h - .02, -.012, .118, .116), (0, h, -.012, .108, .106)], q(22, 10), q(2, 1), mt(pelz), (.8, 1.3), fold=lambda t, a: 1 + .028 * math.cos(a * 12 + t * 11)); dreh(k, c, [(.107, h - .005), (.07, h + .012), (0, h + .016)], q(16, 9), mt(c), (0, 0, -.012)); platte(k, GOLD, [(-.016, -.03), (.016, -.03), (.02, .02), (0, .04), (-.02, .02)], .012, (0, .2, .108), (-.1, 0, 0))
def uschanka(k, c=T, pelz=FELL_GRAU):
    """Pelzmütze mit Ohrenklappen"""
    with im_kopf(k), wichtig(k): haube(k, c, [(.086, .12), (.088, .15), (.07, .185), (.03, .2), (0, .202)], 0); rohr_pelz(k, pelz, .132, .09, .028); [rohr(k, pelz, [(e * .085, .13, -.01, .022, .034), (e * .095, .08, -.005, .02, .036), (e * .088, .035, .0, .012, .022)], q(9, 6), q(2, 1), mt(pelz)) for e in (1, -1)]; platte(k, pelz, [(-.055, -.022), (.055, -.022), (.06, .022), (-.06, .022)], .02, (0, .162, .09), (-.35, 0, 0), m='v')
def kartus(k, c=STF, band=T):
    """Schirmmütze der Bauern"""
    with im_kopf(k), wichtig(k): rohr(k, c, [(0, .12, -.002, .087, .089), (0, .15, -.002, .09, .092), (.006, .185, -.006, .108, .105), (.01, .2, -.01, .08, .08), (.01, .204, -.01, .02, .02)], q(18, 9), q(2, 1), mt(c)); reifband(k, band, .134, .09, .022); schirm(k, 0x2c2528, .124, .034)
def kokoschnik_(k, c=T, c2=GOLD):
    """Hoher Kopfputz im Halbrund mit Perlenrand und langen Bändern"""
    with im_kopf(k), wichtig(k):
        n = q(9, 6); U = [(math.sin(a) * .135, max(-.03, math.cos(a) * .135)) for a in [-1.75 + 3.5 * i / n for i in range(n + 1)]]; platte(k, c, U, .024, (0, .125, .035), (-.12, 0, 0), m=mt(c)); platte(k, c2, [(x * .62, y * .62 + .012) for x, y in U], .014, (0, .135, .05), (-.12, 0, 0)); [kugel(k, WEISSM, (x * 1.02, .125 + y * 1.02, .047 - .12 * y), .011, 5) for x, y in U[q(0, 1)::q(1, 2)]]; kugel(k, KIRSCH, (0, .185, .062), (.02, .02, .01), 7)
        haube(k, LEINEN, [(.084, .1), (.088, .13), (.074, .165), (.03, .182), (0, .184)], .06); [tuch(k, a, lambda u, v, x=x: (x + (u - .5) * .032, .12 - .28 * v, -.088 - .05 * math.sin(v * 2)), 1, 3) for x, a in ((-.025, KIRSCH), (.025, c))]
def schultertuch(k, c=KIRSCH, blumen=(GELBS, LEINEN, 0x5f9a5a)):
    """Großes Tuch mit Blumen und Fransen"""
    schulterkragen(k, c, .165, .375, 7, GOLD)
    with wichtig(k): [kugel(k, blumen[i % 3], (math.sin(a) * .15, .43 - .01 * (i % 2), math.cos(a) * .128), (.018, .018, .012), 6) for i, a in enumerate((-2.2, -1.1, -.45, .45, 1.1, 2.2))]
def mandel(k, H, pf=False, g=(.125, .225), c2=LEINEN, art='sparren', zeichen=None, c3=None):
    """Mandelförmiger Schild der Druschina"""
    schild(k, ((-.045, H[1] - .02, H[2] + .05) if not pf else (-.1, H[1], H[2])), 'drachen', g, -.4 if not pf else -1.05, -.08, muster(art, T, c2, c3 or KIRSCH), GOLD, .02, None if zeichen else GOLD, zeichen=zeichen)
def sonne_z(k, s=.1): platte(k, GOLD, stern(s, 8), .012); kugel(k, KIRSCH, (0, 0, .01), (s * .3, s * .3, .012), 8)
def baer_z(k, s=1.):
    """Schreitender Bär"""
    platte(k, GOLD, [(x * s, y * s) for x, y in ((-.11, -.075), (-.075, -.075), (-.065, -.035), (.0, -.035), (.012, -.075), (.05, -.075), (.052, -.03), (.1, -.03), (.125, .0), (.1, .03), (.07, .05), (.04, .045), (-.02, .062), (-.08, .05), (-.11, .015))], .012, m='v')
def spitz(k, c=STAHL, busch=T, kette=True): nasenhelm(k, c, GOLD, False, kette, .26)
def bastschuhe(k, hose=0x8a94a8): sandalen(k, LEINEN, BAST, hose) if 0 else beine(k, hose, BAST, LEINEN)
AR = dict(c=T, auf=GOLD, haut=HAUT)
# ---------- Fußvolk ----------
def landwehr(k): kaftan(k, ARMJAK, T, T, .1, LEINEN, None); tasche(k); bastschuhe(k); kopf(k, HAUT, None, 'voll', haare=False); bart(k); uschanka(k, T, FELL_BRAUN); arme(k, 'steht', lambda k, H: stange(k, H, 'blatt', 1.06, band=T), lambda k, H: schild(k, (-.045, H[1], H[2] + .05), 'rund', (.12, .12), -.4, -.08, muster('sonne', T, LEINEN), LED2, .022, GOLD), c=ARMJAK, auf=T)
def rogatina(k): kaftan(k, KIRSCH, GOLD, None, .09, None, None, False); kettenhemd(k, KETTE, .2, T); spiegel(k); stiefelbeine(k, STF, LED); kopf(k, HAUT, None, 'voll', haare=False); spitz(k); arme(k, 'steht', lambda k, H: stange(k, H, 'breit', 1.12, band=T), lambda k, H: mandel(k, H, zeichen=lambda k: sonne_z(k, .075)), c=KIRSCH, auf=T, schiene=STAHL)
def spiegel(k):
    """Spiegelpanzer: runde Brustplatte mit Strahlen und vier Seitenplatten"""
    with wichtig(k): z = vorn_z(.4, 1.14) + .004; scheibe(k, STAHL, (0, .4, z), .062, .016, -.1); platte(k, GOLD, stern(.036, 8), .01, (0, .4, z + .016), (-.1, 0, 0)); [platte(k, tint(STAHL, .92), [(-.024, -.032), (.024, -.032), (.024, .032), (-.024, .032)], .012, (e * .074, .405, bz(e * .074, .405, 1.14, .002)), (0, e * .5, 0)) for e in (1, -1)]
def nowgorod(k): hemdkittel(k, T, KIRSCH); kettenhemd(k, KETTE, .24, None) if 0 else riemen(k, 1); guertel(k, LED2); stiefelbeine(k, 0x6c7488, LED); kopf(k, HAUT2, None, 'voll', haare=False); strelmuetze(k, KIRSCH, FELL_BRAUN, .2); arme(k, 'steht', lambda k, H: axt(k, H, .36, 'bart'), mandel, c=T, auf=KIRSCH, haut=HAUT2)
def hemdkittel(k, c=T, borte=KIRSCH, l=.15):
    """Russenhemd: seitlich geknöpft, bestickter Kragen und Saum"""
    hemd(k, c, 1.04, 1.06); schoss(k, c, l, .138, .285, 8, .045, borte); rohr(k, borte, [(0, .498, 0, .077, .067), (0, .53, -.003, .063, .057)], q(16, 9), 1, mt(borte))
    with wichtig(k): strang(k, borte, [(.032, .495, bz(.032, .495, 1.07, .008)), (.034, .38, bz(.034, .38, 1.07, .008))], .01, 4)
def nowgorod1(k): S.FEIN[0] and hemdkittel(k, KIRSCH, GOLD, .12); kettenhemd(k, KETTE, .19, None); S.FEIN[0] and schuppen(k, STAHL, STAHL2, .33, .5, q(3, 2), 1.08); umhang(k, T, .2); guertel(k, LED2); stiefelbeine(k, 0x4d566e, LED); kopf(k, HAUT, None, 'voll', haare=False); S.FEIN[0] and bart(k, None, .07); spitz(k); arme(k, 'steht', lambda k, H: klinge(k, H, .46, 'gerade'), lambda k, H: mandel(k, H, g=(.14, .25), zeichen=lambda k: baer_z(k, .85)), c=KETTE, auf=T, beide=lambda k, s: schulter(k, s, STAHL))
def kiew(k): hemdkittel(k, LEINEN, KIRSCH, .14); schaerpe(k, T); umhang(k, T, .26); koecher(k); beine(k, 0x7a6a54, LED2); kopf(k, HAUT, HAAR, 'schnurr'); haar(k, 'lang'); pelzmuetze(k, T, FELL_BRAUN, .19); arme(k, 'bogen', pfeil, rueckbogen, c=LEINEN, auf=KIRSCH, schiene=LED2)
def kiew1(k): kaftan(k, T, GOLD, None, .1, None, None); lamellen(k, STAHL, KIRSCH); koecher(k); guertel(k, LED2); stiefelbeine(k, KIRSCH, LED); kopf(k, HAUT, None, 'voll', haare=False); spitzkappe(k, STAHL, GOLD, FELL_BRAUN, KETTE, T); arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .4), c=T, auf=GOLD, schiene=STAHL)
def samostrel(k): steppwams(k, KIRSCH, GOLD, .1); rohr(k, KIRSCH, [(0, .49, -.01, .092, .08), (0, .56, -.025, .088, .078)], q(16, 9), 1); schaerpe(k, T); koecher(k); beine(k, 0x6a5f54, LED2); kopf(k, HAUT2, None, 'voll', haare=False); eisenhut(k); arme(k, 'armbrust', armbrust, None, c=KIRSCH, auf=T, haut=HAUT2)
def muschik(k): hemdkittel(k, T, KIRSCH, .16); strang(k, GOLD, [(-.07, .3, .07), (-.085, .24, .1), (-.08, .19, .115)], .007, 4); beine(k, 0x59627a, LED2); kopf(k, HAUT, None, 'voll', haare=False); bart(k, None, .08); haar(k, 'kurz') if 0 else None; kartus(k); arme(k, 'haengt', None, None, c=T, auf=KIRSCH)
def sarafan(k):
    robe(k, T, GOLD, .0, KIRSCH, KIRSCH, .168, None); hemd(k, LEINEN); barfuss(k, HAUT, schuh=KIRSCH)
    with wichtig(k): rohr(k, T, [(0, .27, 0, .112, .094), (0, .36, 0, .116, .1), (0, .43, .0, .112, .098)], q(20, 10), 1, 't'); [rohr(k, T, [(e * .06, .42, .1, .016, .008), (e * .065, .5, .05, .016, .008), (e * .06, .49, -.06, .016, .008)], 5, q(2, 1), 't') for e in (1, -1)]; rohr(k, GOLD, [(0, .425, .0, .117, .103), (0, .44, .0, .116, .102)], q(20, 10), 1, 'v'); [kugel(k, KIRSCH, (x, .485 - .02 * (1 - abs(x) / .045), bz(x, .47, 1.1, .01)), .011, 6) for x in q((-.04, -.02, 0, .02, .04), (-.03, 0, .03))]
    kopf(k, HAUT, HAAR, None); haar(k, 'zopf', band=KIRSCH); kokoschnik_(k); arme(k, 'haengt', None, None, c=LEINEN, auf=KIRSCH)
def feuervogel(k):
    """Feuervogel mit Federschweif"""
    platte(k, GOLD, [(-.02, -.02), (.03, -.045), (.07, .0), (.06, .045), (.085, .075), (.045, .08), (.02, .04), (-.02, .03)], .012); [platte(k, c, [(-.01, .0), (a, b), (a * .8, b - .035)], .01) for a, b, c in ((-.13, .07, GOLD), (-.15, .0, KIRSCH), (-.12, -.07, GOLD), (-.06, -.11, KIRSCH))]; platte(k, KIRSCH, [(-.02, .01), (.04, .0), (-.01, .1), (-.05, .09)], .016)
def bannertraeger(k): kaftan(k, KIRSCH, GOLD, T, .05); S.FEIN[0] and rohr_kragen(k, FELL_BRAUN); umhang(k, T, .2); stiefelbeine(k, STF, GELBS); kopf(k, HAUT, None, 'voll', haare=False); bart(k); bojarenhut(k); arme(k, 'steht', lambda k, H: banner(k, H, 'zungen', .44, .48, feuervogel, c2=None), None, c=KIRSCH, auf=GOLD)
def pischtschal(k): kaftan(k, 0x6f6658, T, T, .12, LEINEN, None); patronengurt(k, 1); pulverhorn(k); beine(k, KIRSCH, LED2); kopf(k, HAUT2, None, 'voll', haare=False); eisenkappe(k); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HOLZ), None, c=0x6f6658, auf=T, haut=HAUT2)
def eisenkappe(k):
    """Runde Eisenkappe der Stadtschützen mit Kettenbehang"""
    with im_kopf(k), wichtig(k): haube(k, STAHL2, [(.087, .112), (.09, .13), (.078, .165), (.045, .19), (0, .2)], .02); reifband(k, T, .118, .092, .02); nackenschutz(k, KETTE, .09, .5); kugel(k, GOLD, (0, .205, -.005), .014, 7)
def musketier(k): uniformrock(k, TANNE, T, weste=T, rc=LEINEN, riemen_='einzel'); tasche(k); stiefelbeine(k, T, STF, gamasche=STF); kopf(k, HAUT, None, None, haare=False); haar(k, 'zopf', band=STF); dreispitz(k, STF, WEISSM, T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', bajonett=True), None, c=TANNE, auf=T)
def pelzjaeger(k):
    """Sibirischer Jäger: Parka aus Ren, Pelzkapuze, Fäustlinge, Schneeschuhe auf dem Rücken"""
    hemd(k, 0xa4835e, 1.1, 1.12); schoss(k, 0xa4835e, .12, .148, .29, 7, .04, FELL_HELL); rohr(k, FELL_HELL, [(0, .115, 0, .152, .13), (0, .14, 0, .156, .134), (0, .165, 0, .146, .126)], q(20, 10), 1, 'v'); schaerpe(k, T)
    with wichtig(k):
        for e in (1, -1): dreh(k, HOLZ, [(.05, -.008), (.062, 0), (.05, .008), (.05, -.008)], q(12, 7), 'v', (e * .055, .4, -.155), (PI / 2 - .05, 0, e * .25), s=(1, 1, 2.1)); [strang(k, LEINEN, [(e * .055 - .05, .4 + y, -.155), (e * .055 + .05, .4 + y, -.155)], .005, 3) for y in q((-.05, 0, .05), (0,))]
        [strang(k, T, [(-.1, y, bz(-.1, y, 1.14, .008)), (0, y, bz(0, y, 1.14, .01)), (.1, y, bz(.1, y, 1.14, .008))], .009, 4) for y in (.36, .42)]
    pulverhorn(k); beine(k, 0x8a6a48, LED2, FELL_GRAU); kopf(k, HAUT2, None, 'voll', haare=False); kapuze(k, 0xa4835e, True)
    with im_kopf(k), wichtig(k): rohr(k, FELL_HELL, [(math.sin(a) * .085, .1 + math.cos(a) * .088, .045 + .012 * math.cos(a), .02, .02) for a in [-2.5 + 5. * i / q(12, 7) for i in range(q(12, 7) + 1)]], q(7, 5), 1, 'v'); reifband(k, T, .165, .088, .02)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'buechse', HOLZ), None, c=0xa4835e, auf=FELL_HELL, haut=HAUT2, hand=LED2)
def pawlowski(k): uniformrock(k, TANNE, T, weste=None, rc=LEINEN); guertel(k, LEINEN); tasche(k); stiefelbeine(k, LEINEN, STF, gamasche=STF); kopf(k, HAUT, None, 'schnurr', haare=False); grenadiermuetze(k, T, GOLD, KIRSCH, .33); arme(k, 'wurf', granate, None, c=TANNE, auf=T, beide=lambda k, s: epaulette(k, s, T))
def kraeuterfrau(k): robe(k, 0x6a4a72, GOLD, .0, None, None, .168, None); hemd(k, LEINEN); schuerze(k, T, .05, .13); heilertasche(k); barfuss(k, HAUT, schuh=LED2); kopf(k, HAUT, HAAR, None); kopftuch(k, T, None, .1, GOLD); schultertuch(k); arme(k, 'locker', lambda k, H: heilstab(k, H, art='krumm'), korb, c=LEINEN, auf=KIRSCH)
def sprenger(k): hemdkittel(k, LEINEN, T, .16); guertel(k, T); riemen(k, 1, T); beine(k, KIRSCH, LED2); kopf(k, HAUT2, None, 'voll', haare=False); uschanka(k, KIRSCH, FELL_GRAU); arme(k, 'fass', None, None, c=LEINEN, auf=T, haut=HAUT2); pulverfass(k)
def preobraschenze(k): uniformrock(k, T, KIRSCH, weste=KIRSCH, rc=GELBS, riemen_='einzel', l=.08); rohr(k, GOLD, [(-.045, .5, .062, .016, .01), (0, .47, .095, .02, .01), (.045, .5, .062, .016, .01)], 6, 2); schaerpe(k, GOLD); stiefelbeine(k, KIRSCH, STF, stulpe=STF) if 0 else stiefelbeine(k, KIRSCH, STF); umhang(k, TANNE, .16); kopf(k, HAUT, None, 'schnurr', haare=False); haar(k, 'zopf', band=STF); dreispitz(k, STF, GOLD, T, WEISSM, .168); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ2, GOLD, bajonett=True), None, c=T, auf=KIRSCH, beide=lambda k, s: epaulette(k, s, GOLD))
def berdan(k): hemdkittel(k, WEISSM, T, .15); rolle_mantel(k); guertel(k, LED2); [platte(k, LED2, [(-.022, -.02), (.022, -.02), (.022, .02), (-.022, .02)], .024, (e * .05, .28, .1), (0, e * .3, 0)) for e in (1, -1)]; stiefelbeine(k, 0x45604a, STF); kopf(k, HAUT, None, 'schnurr', haare=False); tellermuetze(k); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', bajonett=True), None, c=WEISSM, auf=T, beide=lambda k, s: schulterband(k, s, T))
def rolle_mantel(k, c=0x8a8272):
    """Gerollter Mantel über der Schulter"""
    with wichtig(k): n = q(12, 7); rohr(k, c, [(math.cos(a) * .125 * .8 + math.sin(a) * .02, .39 + math.cos(a) * .115, math.sin(a) * .128, .03, .03) for a in [i / n * TAU for i in range(n + 1)]], q(8, 5), 1, 'v', up=(.3, 0, 1)); [rohr(k, T, [(-.075, .29, .07, .033, .033), (-.07, .305, .078, .033, .033)], 7, 1, 't')]
def tellermuetze(k):
    with im_kopf(k), wichtig(k): rohr(k, WEISSM, [(0, .15, -.004, .09, .092), (0, .175, -.006, .112, .112), (0, .188, -.008, .108, .108), (0, .192, -.008, .03, .03)], q(20, 10), 1, 'v'); rohr(k, T, [(0, .116, -.003, .089, .091), (0, .153, -.004, .09, .092)], q(20, 10), 1, 't'); kugel(k, GOLD, (0, .14, .092), (.014, .018, .008), 7)
def druschinnik(k): S.FEIN[0] and hemdkittel(k, KIRSCH, GOLD, .12); kettenhemd(k, KETTE, .18, T); lamellen(k, STAHL, GOLD, q(6, 3)); S.FEIN[0] and umhang(k, T, .16); stiefelbeine(k, 0x4d566e, GELBS); kopf(k, HAUT, None, 'voll', haare=False); S.FEIN[0] and bart(k, None, .08); nasenhelm(k, STAHL, GOLD, True, True, .29); arme(k, 'steht', lambda k, H: klinge(k, H, .48, 'gerade', parier=GOLD), lambda k, H: mandel(k, H, g=(.145, .27), c2=GELBS, art='sonne', zeichen=lambda k: baer_z(k, .9)), c=KETTE, auf=GOLD, schiene=STAHL, beide=lambda k, s: schulter(k, s, GOLD))
# ---------- Strelitzen ----------
def strel(k): kaftan(k, T, GOLD, KIRSCH, .05, None, GOLD); patronengurt(k, -1); stiefelbeine(k, KIRSCH, GELBS); kopf(k, HAUT, None, 'voll', haare=False); bart(k); strelmuetze(k, KIRSCH, FELL_BRAUN, .25)
def ruecken_bardiche(k):
    with k.at((.02, .05, -.135), 0, 1, -.06, -.3), wichtig(k): rohr(k, HOLZ, [(0, 0, 0, .013, .013), (0, .82, 0, .013, .013)], 7, 1); platte(k, STAHL, [(-.01, .42), (.03, .42), (.085, .47), (.1, .6), (.075, .74), (.02, .86), (.03, .7), (.035, .56), (-.01, .52)], .014, (0, 0, .0)); platte(k, GOLD, [(-.014, .6), (.03, .6), (.03, .625), (-.014, .625)], .018)
def strelize(k): strel(k); ruecken_bardiche(k); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ), None, c=T, auf=GOLD)
def strelize1(k):
    strel(k); arme(k, 'steht', lambda k, H: stange(k, H, 'bardiche', .98, band=KIRSCH), None, c=T, auf=GOLD)
    with k.at((-.06, .2, -.135), 0, 1, -.06, -.42), wichtig(k): rohr(k, HOLZ, [(0, -.02, -.01, .022, .03), (0, .12, 0, .014, .02), (0, .36, .0, .013, .016)], q(8, 5), 1); rohr(k, LAUF, [(0, .1, -.014, .013, .013), (0, .6, -.014, .011, .011)], q(8, 5), 1)
# ---------- Reiter ----------
def ross(k, c, maehne, saum=GOLD, l=.2, za=0): pferd(k, c, maehne); decke(k, T, saum, l, za); brustgurt(k, KIRSCH, GOLD)
def reiter_(k, koerper_, kopf_, haltung='reiter', re=None, li=None, bart_='voll', haut=HAUT, hose=KIRSCH, stiefel=LED2, lang=0., hr=None, **kw):
    reitbeine(k, hose, stiefel)
    with sitz(k): koerper_(k); kopf(k, haut, None, bart_, haare=False); hr and haar(k, hr, band=STF); lang and bart(k, None, lang); kopf_(k)
    arme_reiter(k, haltung, re, li, **{**AR, 'haut': haut, **kw})
def rschild(k, H, r=.125): schild(k, (-.1, H[1] + .03, H[2]), 'rund', (r, r), -1.05, -.08, muster('ringe', T, GELBS, KIRSCH), LED2, .022, GOLD)
def steppenwacht(k): ross(k, 0x9a6a44, 0x33221a, LEINEN, .18, 4); reiter_(k, lambda k: (steppwams(k, 0xc9a878, KIRSCH, .2), schaerpe(k, T)), lambda k: pelzmuetze(k, T, FELL_GRAU, .2), 'reiter', lambda k, H: stange(k, H, 'blatt', 1.08, band=T), rschild, hose=0x5f6a80, c=0xc9a878, auf=T)
def steppenwacht1(k): ross(k, 0x4f3226, 0x1e1512, GOLD, .22, 4); reiter_(k, lambda k: (kettenhemd(k, KETTE, .2), spiegel(k), umhang(k, T, .26), guertel(k, KIRSCH)), lambda k: spitz(k), 'reiter', lambda k, H: stange(k, H, 'blatt', 1.16, band=T, quaste=KIRSCH), lambda k, H: rschild(k, H, .15), lang=.07, c=KETTE, auf=T, schiene=STAHL)
def bojar(k): pferd(k, 0xe2dbd0, 0xa59d92); schabracke(k, T, GOLD); S.FEIN[0] and rossstirn(k); S.FEIN[0] and brustgurt(k, KIRSCH, GOLD); reiter_(k, lambda k: (schuppen(k, STAHL, tint(M_GOLD, .9), .27, .5, 5, 1.06), S.FEIN[0] and schoss(k, KETTE, .2, .125, .285, 7), umhang(k, KIRSCH, .24), S.FEIN[0] and rohr_kragen(k, FELL_BRAUN)), lambda k: (nasenhelm(k, M_GOLD, STAHL, False, True, .3)), 'reiter', lambda k, H: stange(k, H, 'blatt', 1.2, band=T, quaste=KIRSCH if S.FEIN[0] else None), lambda k, H: mandel(k, H, True, (.12, .21), zeichen=(lambda k: sonne_z(k, .07)) if S.FEIN[0] else None), lang=.1, hose=STAHL2, c=STAHL2, auf=GOLD, beide=lambda k, s: schulter(k, s, STAHL))
def bote(k): ross(k, 0xbf9a6a, 0xe3d3ae, KIRSCH, .15, 4); reitbeine(k, 0x6a5a48, LED2); fell_boote(k); [None]
def fell_boote(k):
    with sitz(k): kaftan(k, 0x9a7a58, FELL_HELL, T, .2, None, None, False); rohr_kragen(k, FELL_HELL); kopf(k, HAUT, HAAR, None); uschanka(k, T, FELL_HELL); riemen(k, 1); tasche(k)
    arme_reiter(k, 'zuegel', None, None, c=0x9a7a58, auf=T, haut=HAUT)
def dragoner(k): ross(k, 0x5f4030, 0x1f1612, WEISSM, .2); reiter_(k, lambda k: (uniformrock(k, TANNE, T, weste=GELBS, rc=GELBS, riemen_='einzel', l=.22), tasche(k)), lambda k: dreispitz(k, STF, GOLD, T), 'gewehr', lambda k, H: gewehr(k, H, 'karabiner', HOLZ, GOLD), None, bart_='schnurr', hr='zopf', hose=LEINEN, stiefel=STF, c=TANNE, auf=T)
def adlerhelm(k):
    """Helm der Chevaliergarde mit goldenem Adler"""
    with im_kopf(k), wichtig(k): haube(k, M_GOLD, [(.088, .112), (.092, .13), (.086, .16), (.06, .195), (.025, .21), (0, .212)], .01); schirm(k, M_GOLD, .122, .034); nackenschutz(k, M_GOLD, .035, .6, r=.09); platte(k, STAHL, stern(.032, 8), .01, (0, .165, .092), (-.3, 0, 0)); rohr(k, STAHL, [(0, .21, -.02, .02, .024), (0, .25, -.005, .024, .026), (0, .285, .01, .014, .016)], q(9, 6), q(2, 1)); kugel(k, STAHL, (0, .3, .018), (.016, .016, .02), 7); [platte(k, STAHL, [(0, 0), (e * .05, .03), (e * .105, .085), (e * .085, .025), (e * .03, -.02)][::e], .012, (e * .012, .25, .0), (0, 0, 0)) for e in (1, -1)]; kugel(k, GOLD, (0, .295, .042), (.006, .006, .012), 5)
def chevalier(k): pferd(k, 0x2f2826, 0x171211); schabracke(k, T, GOLD) if 0 else decke(k, T, GOLD, .25); brustgurt(k, STF, GOLD); holster(k) if 0 else None; reiter_(k, lambda k: (uniformrock(k, WEISSM, T, riemen_=None, l=.22, revers=False), kuerass(k, M_GOLD, T, False), schaerpe(k, T)), adlerhelm, 'reiter', lambda k, H: klinge(k, H, .6, 'degen', parier=GOLD), None, bart_='schnurr', hose=WEISSM, stiefel=STF, c=WEISSM, auf=T, beide=lambda k, s: epaulette(k, s, GOLD))
def donkosak(k):
    """Freier Reiter vom Don: blauer Rock, rote Hosenstreifen, schräge Pelzmütze, Schaschka"""
    ross(k, 0x8f5230, 0x2a1810, KIRSCH, .17, 3); reiter_(k, lambda k: (mantelkleid(k, T, KIRSCH, .2, .14, KIRSCH, None), [[rohr(k, M_GOLD, [(e * (.035 + i * .018), .4, bz(e * (.035 + i * .018), .4, 1.08, .008), .007, .007), (e * (.035 + i * .018), .445, bz(e * (.035 + i * .018), .445, 1.08, .008), .007, .007)], 5, 1) for i in range(q(3, 2))] for e in (1, -1)], guertel(k, LED2)), papacha_, 'reiter', lambda k, H: klinge(k, H, .56, 'saebel', parier=None), None, bart_='schnurr', hr='kraus', hose=BLAUD, stiefel=STF, c=T, auf=KIRSCH, beide=lambda k, s: schulterband(k, s, KIRSCH))
def papacha_(k):
    with im_kopf(k), wichtig(k), k.at((.0, .0, 0), 0, 1, 0, -.14): rohr(k, 0x453b38, [(0, .118, -.004, .088, .09), (0, .135, -.004, .1, .1), (0, .225, -.01, .112, .11), (0, .238, -.01, .1, .1)], q(20, 10), q(2, 1), 'v', (.85, 1.3), fold=lambda t, a: 1 + .035 * math.cos(a * 11 + t * 10)); dreh(k, T, [(.1, .234), (.06, .25), (0, .254)], q(14, 8), 't', (0, 0, -.01))
FIG = volk(u_sword_f32=nowgorod, u_sword_f32_1=nowgorod1, u_spear_f32=landwehr, u_spear_f32_1=rogatina, u_archer_f32=kiew, u_archer_f32_1=kiew1, u_xbow_v32=samostrel, u_worker_f32=muschik, u_worker_f32_1=sarafan, u_banner_f32=bannertraeger, u_musk_v32=musketier, u_skirm_v32=pelzjaeger, u_gren_v32=pawlowski, u_gunner_f32=pischtschal, u_healer_f32=kraeuterfrau, u_keg_f32=sprenger, u_guard_v32=preobraschenze, u_rep_f32=berdan, u_sp32a_v32=druschinnik, u_f32=strelize, u_f32_1=strelize1,
    u_knight_f32=bojar, u_rider_f32=steppenwacht, u_rider_f32_1=steppenwacht1, u_scout_f32=bote, u_drag_f32=dragoner, u_cuir_v32=chevalier, u_sp32b_v32=donkosak, reiter=('u_sp32b_v32',))
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(32, FIG)
