# Neuer Bildstil: Söldner, Helden, neutrale Figuren, Kinder und Gespanne aus stilkit.py, dazu die letzten Truppen der Völker, die noch im alten Stil erschienen
#   Vorschau:  Blender -b --factory-startup --python bannermark/blender/stilu_figuren.py -- bild.png [fern] [netz …] [volk=21]
#   Bauen:     Blender -b --factory-startup --python bannermark/blender/stilu_figuren.py -- bauen [netz …] [volk=21]      schreibt assets/raw/um/figuren_fern.glb und figuren_nah.glb
#   Einsetzen: node bannermark/tools/einsetzen.mjs assets/raw/um/figuren_fern.glb; node bannermark/tools/einsetzen.mjs assets/raw/um/figuren_nah.glb --datei=hiheld      (volk=21: --datei=n21)
# Nahfassungen heißen hi_<name>; js/figs.js nimmt sie von selbst, sobald man nah genug ist
import sys, os, contextlib; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
S.GOLD = M_GOLD
OLIV, OLIV2, FILZ, STAUB, KITTEL, TABAK, DUNKEL, INDIGO, TON = 0x7d7a48, 0x5e5c38, 0x6b665c, 0xc9a66c, 0xf0e6cf, 0x8a5b34, 0x4a4450, 0x3d4f94, 0xbf6a3a
FAL, FAL2, FAL3, GELB, GLAS = 0x8d6040, 0x5b3d2b, 0xf2e6cc, 0xf0bf3e, 0x6fc4ea
@contextlib.contextmanager
def bart(c):
    """Haar und Bart in fester Farbe (alter Mann)"""
    a = list(S.HAAR); S.HAAR[:] = [rgb(c)] * 4; yield; S.HAAR[:] = a
def _fest(k, f):
    with wichtig(k): f()
def _mit(k, f, dy):
    with k.at((0, dy, -.004)): f()
def kreuz(k, c, p, g=.04, w=.014, r=(0, 0, 0), d=.01): platte(k, c, [(-w, -g), (w, -g), (w, g), (-w, g)], d, p, r, m=mt(c)); platte(k, c, [(-g, -w), (g, -w), (g, w), (-g, w)], d, p, r, m=mt(c))
def brille(k, glas=GLAS, rand=M_GOLD, r=.028, band=None):
    """Runde Brille oder Schutzbrille vor den Augen"""
    with im_kopf(k), wichtig(k):
        for s in (1, -1): dreh(k, [rand, rand, glas, glas], [(r * .5, 0), (r, .004), (r * .96, .016), (r * .72, .014), (0, .017)], 14, 'v', (s * .035, .098, .07), (PI / 2, s * .35, 0))
        band and reifband(k, band, .09, .081, .016)
def mundtuch(k, c=T):
    """Tuch über Mund und Nase mit Zipfel nach vorn"""
    with im_kopf(k): rohr(k, c, [(0, -.03, .01, .05, .052), (0, .02, .014, .068, .074), (0, .052, .014, .0755, .082), (0, .07, .008, .0755, .079)], 18, 2, mt(c), (.8, 1.1))
    platte(k, c, [(-.07, .03), (.07, .03), (0, -.075)], .014, (0, .5, .098), (-.25, 0, 0), m=mt(c))
def krempe(k, c, r, h=.085, band=T, defo=None, kniff=True):
    """Breiter Filzhut mit gekniffter Krone"""
    with im_kopf(k):
        dreh(k, [tint(c, .6), tint(c, .6), tint(c, 1.2), c, c], [(.07, .118), (r * .8, .114), (r, .12), (r, .129), (r * .74, .127), (.074, .131)], 30, mt(c), (0, 0, -.006), defo=defo or (lambda h_, R, y: (R, y + max(0, R - .08) * (.38 * math.sin(h_) ** 2 - .12))))
        dreh(k, c, [(.082, .122), (.08, .12 + h * .6), (.066, .12 + h), (.03, .114 + h), (0, .104 + h if kniff else .125 + h)], 22, mt(c), (0, 0, -.006), g=(.88, 1.14)); reifband(k, band, .128, .0815, .024)
def dynamit(k, p, n=3, r=(0, 0, 0), L=.13, s=1.):
    """Bündel roter Sprengstangen mit Lunten"""
    with k.at(p, r[1], s, r[0], r[2]), wichtig(k):
        for i in range(n):
            x, z = ((i - (n - 1) / 2) * .034, 0) if n <= 3 else (((i % 3) - 1) * .034, (i // 3) * .032); rohr(k, 0xc8362a, [(x, -L / 2, z, .018, .018), (x, L / 2, z, .018, .018)], 8, 1); rohr(k, 0xe9d3a4, [(x, L / 2 - .002, z, .0135, .0135), (x, L / 2 + .007, z, .0135, .0135)], 7, 1); strang(k, 0xd9c79a, [(x, L / 2, z), (x + .008, L / 2 + .03, z + .006)], .0045, 4)
        platte(k, LED2, [(-.055, -.012), (.055, -.012), (.055, .012), (-.055, .012)], .046 if n <= 3 else .075, (0, 0, 0 if n <= 3 else .016))
# ====================================================================== Söldner
def shwall(k):
    """Veteran der Schildwall: Kettenhemd bis ans Knie, Wolfsfell, Brillenhelm mit Goldspange, grauer Bart, mannshoher Turmschild, Spieß"""
    kettenhemd(k, KETTE, .12, T); guertel(k, LED2); beine(k, 0x6b5a48, LED2, LED); fellumhang(k, FELL_GRAU, .36, False)
    with bart(0xc9c3b8): kopf(k, HAUT, None, 'voll', haare=False)
    nasenhelm(k, STAHL, M_GOLD, True, True, .215)
    def turm_(k, H): schild(k, (-.06, H[1] - .005, H[2] + .055), 'eck', (.155, .27), -.32, -.02, muster('pfahl', WEISS, T), 0xe8b23c, .035, STAHL, None, biegung=.055, rb=.055)
    arme(k, 'steht', lambda k, H: stange(k, H, 'blatt', 1.08, .3, holz=HOLZ2, s=1.15, band=T), turm_, c=KETTE, auf=T, schiene=LED2, beide=lambda k, s: schulterfell(k, s, FELL_GRAU), w=1.06)
def falke(k, flug=False):
    """Falke, Ursprung im Körper, Schnabel nach +z. flug = Schwingen ausgebreitet (Teile wingL, wingR), sonst aufrecht auf der Faust"""
    if flug:
        rohr(k, FAL, [(0, .0, -.1, .012, .012), (0, .002, -.05, .032, .029), (0, .006, .02, .04, .037), (0, .014, .065, .03, .03), (0, .018, .08, .016, .016)], 12, 2, 'v', (.75, 1.15), up=(0, 1, 0)); rohr(k, FAL3, [(0, -.012, -.045, .016, .014), (0, -.014, .02, .03, .024), (0, -.006, .062, .02, .02)], 10, 2, up=(0, 1, 0)); kugel(k, FAL2, (0, .024, .088), (.027, .026, .029), 12); rohr(k, GELB, [(0, .02, .108, .011, .012), (0, .012, .122, .007, .009), (0, -.002, .126, .002, .002)], 7, 1); [kugel(k, 0x1a120c, (s * .021, .03, .1), .0065, 6) for s in (1, -1)]
        platte(k, FAL2, [(-.014, .05), (.014, .05), (.052, -.06), (.022, -.075), (0, -.068), (-.022, -.075), (-.052, -.06)], .01, (0, .0, -.13), (PI / 2, 0, 0)); platte(k, FAL3, [(-.05, -.008), (.05, -.008), (.053, .008), (-.053, .008)], .012, (0, .0, -.178), (PI / 2, 0, 0))
        for n, q_ in (('wingL', 1), ('wingR', -1)):
            with k.part(n, (q_ * .02, .012, .02)):
                platte(k, FAL, [(q_ * x, y) for x, y in ((0, .035), (.07, .058), (.13, .056), (.15, -.02), (.11, -.056), (0, -.058))][::q_], .014, (0, .004, 0), (PI / 2, 0, 0)); platte(k, FAL2, [(q_ * x, y) for x, y in ((.12, .058), (.2, .03), (.27, -.02), (.315, -.085), (.262, -.07), (.245, -.1), (.212, -.072), (.19, -.096), (.165, -.062), (.13, -.06))][::q_], .01, (0, .006, 0), (PI / 2, 0, 0)); platte(k, FAL3, [(q_ * x, y) for x, y in ((.015, -.02), (.14, -.012), (.14, -.034), (.015, -.042))][::q_], .018, (0, .004, 0), (PI / 2, 0, 0))
        return
    with wichtig(k):
        rohr(k, FAL, [(0, -.055, -.02, .016, .016), (0, -.02, -.006, .036, .034), (0, .025, .004, .042, .04), (0, .06, .008, .03, .03)], 12, 2, 'v', (.85, 1.1)); rohr(k, FAL3, [(0, -.03, .01, .02, .018), (0, .015, .02, .032, .028), (0, .052, .02, .022, .018)], 9, 1); kugel(k, FAL2, (0, .088, .014), (.034, .032, .036), 12); rohr(k, GELB, [(0, .086, .042, .013, .014), (0, .074, .06, .008, .009), (0, .06, .062, .002, .002)], 7, 1); [kugel(k, 0x1a120c, (s * .025, .096, .034), .0075, 6) for s in (1, -1)]
        [rohr(k, FAL2, [(s * .03, .055, .0, .012, .024), (s * .042, .01, -.006, .012, .03), (s * .03, -.07, -.034, .008, .016), (s * .016, -.105, -.045, .003, .006)], 8, 2, up=(0, 0, 1)) for s in (1, -1)]; platte(k, FAL2, [(-.016, .05), (.016, .05), (.026, -.05), (-.026, -.05)], .01, (0, -.1, -.045), (.35, 0, 0))
def falc(k):
    """Falkner: langer Reisemantel in Spielerfarbe mit Pelzsaum, Pelzkappe mit Feder, hoher Lederhandschuh mit dem Falken, Beutetasche"""
    feldmantel(k, T, .05, M_GOLD, FELL_BRAUN, LED2); rohr(k, FELL_BRAUN, [(0, .035, 0, .155, .134), (0, .055, 0, .17, .148), (0, .085, 0, .156, .135)], 20, 1, fold=lambda t, h: 1 + .05 * math.cos(h * 11)); rohr(k, FELL_BRAUN, [(0, .47, .004, .11, .092), (0, .505, .004, .122, .104), (0, .54, .0, .08, .074)], 18, 1, fold=lambda t, h: 1 + .07 * math.cos(h * 9)); stiefelbeine(k, LED2, LED, LED3); tasche(k); riemen(k, 1, LED2, .034)
    kopf(k, HAUT, None, 'schnurr', haare=False); haar(k, 'kurz'); _mit(k, lambda: pelzmuetze(k, T, FELL_BRAUN, .2, feder=FAL3), .016)
    def hand(k, H):
        H = Vector(H); rohr(k, LED3, [(H.x + .003, H.y + .005, H.z - .1, .05, .05), (H.x, H.y + .005, H.z - .05, .043, .043), (H.x, H.y + .002, H.z - .01, .038, .038)], 12, 1); 
        with k.at((H.x + .004, H.y + .105, H.z + .0), 0, 1.5): falke(k)
    arme(k, 'steht', hand, None, c=T, auf=FELL_BRAUN, hand=LED3, beide=None)
def netzk(k):
    """Netzkämpfer: nackter Oberkörper, Bronzehelm mit Kamm, hoher Schulterschirm und Armschiene links, Dreizack und Wurfnetz"""
    nackt(k, HAUT_OLIV); schoss(k, T, .13, .15, .29, 9, .05, WEISS); guertel(k, LED2, 'auto', .05); riemen(k, 1, LED, .036); sandalen(k, HAUT_OLIV, M_BRONZE); kopf(k, HAUT_OLIV, None, None, haare=False); gladiatorhelm(k, M_BRONZE, (T, WEISS))
    def schirm_(k, s):
        if s < 0:
            with wichtig(k): platte(k, M_BRONZE, [(-.07, -.06), (.055, -.06), (.07, .06), (.045, .125), (-.02, .14), (-.08, .08)], .018, (-.055, .045, .0), (0, -1.1, .12), wolb=.02); rohr(k, LED2, [(-.01, -.05, 0, .062, .066), (-.01, -.03, 0, .062, .066)], 14, 1)
            manica(k, s, *HALTUNG['steht'][1])
    arme(k, 'steht', lambda k, H: stange(k, H, 'dreizack', .96, .3, holz=HOLZ2, s=1.2, band=T), lambda k, H: netz(k, H, 0xe2cc94), c=HAUT_OLIV, haut=HAUT_OLIV, beide=schirm_, schiene=LED, w=1.1)
def medic(k):
    """Feldarzt: heller Kittel, weiße Schürze mit Kreuz, Schulterkragen und Kappe in Spielerfarbe, Brille, Arzttasche, Verbandrolle und Arzneiflasche"""
    robe(k, KITTEL, T, .03, None, LED2, .15); platte(k, WEISS, [(-.062, -.13), (.062, -.13), (.055, .13), (-.055, .13)], .012, (0, .215, .122), (-.17, 0, 0)); platte(k, WEISS, [(-.05, -.05), (.05, -.05), (.046, .05), (-.046, .05)], .012, (0, .385, .104), (-.02, 0, 0))
    with wichtig(k): kreuz(k, T, (0, .2, .138), .046, .016, (-.17, 0, 0))
    schulterkragen(k, T, .152, .425, saum=WEISS); stiefelbeine(k, LED2, LED2); heilertasche(k, LED3, T); riemen(k, 1, LED, .03)
    kopf(k, HAUT, None, 'schnurr', haare=False); haar(k, 'kurz'); brille(k, 0x6fc4ea, M_GOLD, .027)
    with im_kopf(k): haube(k, T, [(.083, .122), (.088, .14), (.082, .172), (.05, .186), (0, .188)], .03); reifband(k, WEISS, .12, .085, .022)
    with im_kopf(k), wichtig(k): kreuz(k, WEISS, (0, .158, .088), .018, .0065, (-.12, 0, 0), .008)
    def binde(k, H):
        x, y, z = H
        with wichtig(k): rohr(k, WEISS, [(x - .035, y + .025, z + .035, .03, .03), (x + .035, y + .025, z + .035, .03, .03)], 12, 1, up=(0, 1, 0)); [scheibe(k, tint(LEIN, .9), (x + s * .036, y + .025, z + .035), .017, .004, 0, s * PI / 2) for s in (1, -1)]; tuch(k, WEISS, lambda u, v: (x - .03 + .06 * u, y + .02 - .15 * v, z + .064 + .02 * math.sin(v * 5)), 2, 4)
    def flasche(k, H):
        x, y, z = H
        with wichtig(k): dreh(k, [0x4fae6a, 0x4fae6a, 0x6cc886, 0x6cc886, 0x4fae6a, 0xc9965c, 0xc9965c], [(0, -.03), (.034, -.03), (.037, .025), (.03, .045), (.013, .058), (.013, .078), (.017, .082), (.0, .1)], 12, 'v', (x, y + .01, z + .03)); rohr(k, WEISS, [(x, y + .0, z + .03, .038, .038), (x, y + .026, z + .03, .038, .038)], 12, 1)
    arme(k, 'locker', binde, flasche, c=KITTEL, auf=T, haut=HAUT)
def houndm(k):
    """Hundeführer: Kapuze mit Wolfspelz, gezackter Kragen in Spielerfarbe, Jagdhorn an der Seite, Saufeder, Leinen und Stachelhalsband"""
    hemdrock(k, LED3, FELL_BRAUN); lederpanzer(k, 0x8f5f38, LED2); schulterkragen(k, T, .165, .4, 9, M_GOLD); beine(k, 0x5f6a40, LED2, FELL_BRAUN); riemen(k, 1, LED2, .034); guertel(k); kapuze(k, T, False); kopf(k, HAUT2, None, 'voll', haare=False)
    with im_kopf(k): rohr(k, FELL_GRAU, [(-.07, .0, .06, .02, .02), (-.092, .07, .05, .021, .021), (-.07, .14, .066, .021, .021), (0, .166, .08, .022, .022), (.07, .14, .066, .021, .021), (.092, .07, .05, .021, .021), (.07, .0, .06, .02, .02)], 9, 2, 'v', (1, 1.1), up=(0, .2, 1), fold=lambda t, h: 1 + .14 * math.cos(t * 50))
    with wichtig(k): horn(k, (-.13, .25, .06), s=1.1)
    def leine(k, H):
        x, y, z = H
        with wichtig(k): [rohr(k, c, [(x + math.sin(a) * r * .5, y - .065 + math.cos(a) * r, z + .02 + o + math.sin(a) * .012, .0085, .0085) for a in [i / q(10, 6) * TAU for i in range(q(10, 6) + 1)]], 6, 1, mt(c), up=(1, 0, 0), ends=(False, False)) for c, r, o in ((LED, .07, 0), (LED3, .058, .018))]; rohr(k, ROT, [(x + math.sin(a) * .034 - .03, y - .17 + math.cos(a) * .04, z + .03, .011, .008) for a in [i / 10 * TAU for i in range(11)]], 6, 1, up=(0, 0, 1), ends=(False, False)); [kugel(k, M_GOLD, (x + math.sin(a) * .047 - .03, y - .17 + math.cos(a) * .053, z + .03), .0095, 5) for a in [i / q(6, 3) * TAU for i in range(q(6, 3))]]
    def saufeder(k, H): stange(k, H, 'blatt', .98, .3, holz=HOLZ2, s=1.35, band=FELL_BRAUN); b = (H[0], H[1] + .57, H[2] + .062); rohr(k, STAHL2, [(b[0] - .05, b[1], b[2], .007, .007), (b[0] + .05, b[1], b[2], .007, .007)], 6, 1, up=(0, 1, 0))
    arme(k, 'steht', saufeder, leine, c=0x8f5f38, auf=FELL_BRAUN, haut=HAUT2, schiene=LED2, beide=lambda k, s: schulterfell(k, s, FELL_GRAU))
def hound(k):
    """Kampfhund: kräftige Brust, schmale Lenden, Stachelhalsband, Decke in Spielerfarbe, Schlappohren. Teile head, leg0…3"""
    F1, F2, F3 = 0x8a6748, 0x5a4032, 0xdfc39a
    rohr(k, F1, [(0, .31, -.235, .028, .03), (0, .315, -.205, .058, .062), (0, .31, -.12, .064, .067), (0, .305, -.02, .068, .078), (0, .3, .09, .082, .098), (0, .315, .175, .07, .084), (0, .335, .21, .035, .045)], 16, 3, 'v', (.95, 1.06), up=(0, 1, 0)); rohr(k, F3, [(0, .245, -.02, .03, .02), (0, .225, .08, .046, .034), (0, .262, .18, .046, .052), (0, .31, .222, .024, .03)], 10, 2, up=(0, 1, 0)); rohr(k, F1, [(0, .33, .15, .052, .06), (0, .375, .2, .05, .055), (0, .4, .23, .04, .042)], 12, 1)
    rohr(k, F1, [(0, .335, -.22, .02, .02), (0, .36, -.28, .018, .018), (0, .41, -.325, .014, .014), (0, .46, -.335, .005, .005)], 8, 2)
    rohr(k, T, [(0, .313, -.12, .07, .074), (0, .308, -.02, .075, .085), (0, .305, .05, .083, .096)], 16, 2, 't', (.85, 1.1), up=(0, 1, 0)); [rohr(k, M_GOLD, [(0, y, z, a, b), (0, y, z + .014, a, b)], 16, 1, up=(0, 1, 0)) for y, z, a, b in ((.313, -.125, .072, .076), (.305, .048, .086, .099))]
    with wichtig(k): rohr(k, ROT, [(0, .352, .172, .06, .064), (0, .372, .196, .06, .063)], 14, 1); [rohr(k, STAHL, [(math.sin(a) * .058, .362 + .012 * math.cos(a), .184 + math.cos(a) * .058 * .8, .009, .009), (math.sin(a) * .088, .362 + .016 * math.cos(a), .184 + math.cos(a) * .088 * .8, .001, .001)], 5, 1, up=(0, 1, 0)) for a in (-2, -1.2, -.4, .4, 1.2, 2)]
    for i, (x, z) in enumerate(((.05, .15), (-.05, .15), (.048, -.16), (-.048, -.16))):
        with k.part(f'leg{i}', (x, .24, z)):      # alle vier gleich, das verlangt pack.mjs
            rohr(k, F1, [(0, .05, .0, .039, .052), (0, -.035, .002, .033, .04), (0, -.12, -.008, .021, .023), (0, -.2, .0, .019, .02)], 10, 2, 'v', (1.05, .85))
            rohr(k, F3, [(0, -.19, .0, .02, .021), (0, -.222, .006, .025, .03), (0, -.24, .012, .026, .036)], 9, 1)
    with k.part('head', (0, .35, .225)):
        rohr(k, F1, [(0, .03, -.03, .04, .04), (0, .05, .01, .062, .058), (0, .052, .05, .058, .054), (0, .035, .085, .036, .036), (0, .025, .13, .032, .03), (0, .024, .155, .022, .02)], 14, 3, 'v', (1.05, .95), up=(0, 1, 0)); rohr(k, F2, [(0, .012, .085, .03, .018), (0, .006, .125, .028, .017), (0, .01, .15, .018, .012)], 9, 1, up=(0, 1, 0)); kugel(k, 0x1c1512, (0, .04, .156), (.015, .012, .011), 8)
        for s in (1, -1): rohr(k, F2, [(s * .045, .088, .01, .02, .012), (s * .07, .078, .014, .024, .012), (s * .082, .035, .024, .022, .01), (s * .08, .004, .03, .006, .005)], 8, 2); kugel(k, WEISS, (s * .034, .067, .077), (.012, .012, .009), 7); kugel(k, 0x1c1512, (s * .035, .067, .083), (.008, .009, .006), 6); q(1, 0) and rohr(k, WEISS, [(s * .018, .008, .14, .004, .004), (s * .018, .026, .142, .001, .001)], 4, 1)
def sabot(k):
    """Saboteur: dunkle Flickenjacke, Schiebermütze, Tuch in Spielerfarbe vor dem Mund, rote Sprengstangen quer über der Brust, Pulverfass auf dem Rücken, Brechstange"""
    hemd(k, DUNKEL, 1.08, 1.1); schoss(k, DUNKEL, .17, .142, .29, 6, .04); schaerpe(k, T); beine(k, 0x6a5a4c, 0x3a2c26, LED); platte(k, 0x8a7a5a, [(-.026, -.024), (.024, -.028), (.028, .026), (-.022, .026)], .008, (-.06, .24, .122), (-.1, -.4, .1)); riemen(k, 1, LED2, .05); riemen(k, -1, LED2, .034)
    with wichtig(k): [dynamit(k, (x, y, vorn_z(y) + .035), 2, (-.08, 0, -.65), .1, .95) for x, y in ((-.045, .445), (.03, .36))]
    with wichtig(k): pulverfass(k, (0, .37, -.185), .095, .21, 0x9a6236, STAHL2, T, False, 0, PI / 2)
    kopf(k, HAUT, None, None, haare=False); haar(k, 'kurz'); mundtuch(k, T)
    with im_kopf(k):
        c = 0x7a6250; haube(k, c, [(.083, .126), (.096, .142), (.1, .16), (.07, .184), (0, .19)], .02, defo=lambda h, R, y: (R * (1 + .08 * math.cos(h)), y - .006 * math.cos(h) * (R > .03))); schirm(k, tint(c, .7), .13, .045); kugel(k, c, (0, .188, 0), (.014, .008, .014), 8)
    def brechstange(k, H):
        b = schaft(k, H, .44, .1, 0xc9402f, .0135, .45); rohr(k, STAHL2, [(*b, .015, .015), (b.x, b.y + .03, b.z + .02, .015, .015), (b.x, b.y + .045, b.z + .055, .015, .013), (b.x, b.y + .02, b.z + .085, .019, .007)], 8, 2, up=(1, 0, 0))
    def ladung(k, H):
        x, y, z = H; dynamit(k, (x, y + .03, z + .03), 3, (.25, 0, .2), .15, 1.1)
        with wichtig(k): strang(k, 0xe9d3a4, [(x, y + .11, z + .05), (x + .02, y + .15, z + .07), (x + .05, y + .155, z + .065)], .006, 5); kugel(k, GLUT, (x + .055, y + .16, z + .065), .017, 7, 'g')
    arme(k, 'steht', brechstange, ladung, c=DUNKEL, auf=T, hand=LED2)
def rauch(k):
    """Rauchgrenadier: langer Wachsmantel, hohe Filzmütze mit Band und Schild, Schutzbrille, Tuch vor dem Mund, Tontöpfe an der Brust, Pistole und glimmender Topf"""
    feldmantel(k, OLIV, .06, M_GOLD, T, LED2); stiefelbeine(k, OLIV2, 0x3a2c22, LED); riemen(k, 1, LED2, .046); tornister(k, LED, T)
    with wichtig(k): [tontopf(k, (x, y, vorn_z(y) + .03), .78) for x, y in ((-.055, .45), (.0, .385), (.055, .315))]
    kopf(k, HAUT, None, None, haare=False); mundtuch(k, T); brille(k, GLAS, LED2, .031, LED2)
    with im_kopf(k): haube(k, FILZ, [(.085, .12), (.088, .15), (.094, .2), (.1, .25), (.096, .262), (0, .262)], 0); reifband(k, T, .128, .0885, .05); schirm(k, 0x3a2c22, .124, .045, 1.06); reifband(k, M_GOLD, .245, .098, .014)
    with im_kopf(k), wichtig(k): platte(k, M_GOLD, [(0, -.034), (.028, -.012), (.028, .022), (0, .034), (-.028, .022), (-.028, -.012)], .012, (0, .19, .1), (.05, 0, 0))
    def glimm(k, H):
        x, y, z = H; tontopf(k, (x, y + .02, z + .045), 1.25, True)
    HALTUNG['topf'] = (((.05, -.085, .05), (.02, -.03, .19)), ((-.055, -.1, .05), (-.03, -.085, .18)))
    arme(k, 'topf', lambda k, H: pistole(k, (H[0], H[1] + .03, H[2] + .03), 0, .24, HOLZ2), lambda k, H: glimm(k, H), c=OLIV, auf=T, hand=LED2, beide=lambda k, s: epaulette(k, s, M_GOLD))
def tontopf(k, p, s=1., glut=False):
    """Rauchtopf: bauchiger Tontopf mit Wachstuch, Schnur und Lunte"""
    with k.at(p, 0, s), wichtig(k):
        dreh(k, [tint(TON, .8), TON, TON, tint(TON, 1.1), TON], [(0, -.046), (.03, -.044), (.05, -.008), (.046, .018), (.028, .034), (.03, .042)], 12, 'v', g=(.8, 1.1)); dreh(k, KITTEL, [(.036, .03), (.034, .044), (.02, .056), (0, .058)], 10); rohr(k, LED2, [(0, .034, 0, .033, .033), (0, .041, 0, .033, .033)], 10, 1)
        if glut: strang(k, 0xe9d3a4, [(0, .055, 0), (.008, .078, .004), (.022, .088, .008)], .006, 5); kugel(k, GLUT, (.026, .093, .008), .015, 7, 'g')
def bounty(k):
    """Kopfgeldjäger: langer Staubmantel, breiter Hut, Halstuch und Weste in Spielerfarbe, gekreuzte Patronengurte, Steckbriefe am Gürtel, Repetiergewehr"""
    hemd(k, STAUB, 1.08, 1.1); schoss(k, STAUB, .05, .158, .29, 6, .05, tint(STAUB, .75)); platte(k, T, [(-.05, -.1), (.05, -.1), (.062, .1), (-.062, .1)], .014, (0, .39, .101), (-.04, 0, 0), m='t'); [kugel(k, M_GOLD, (0, y, .111), .008, 6) for y in (.44, .395, .35)]; [rohr(k, tint(STAUB, 1.12), [(s * .05, .52, .05, .016, .01), (s * .068, .46, .1, .026, .01), (s * .066, .36, .108, .02, .009), (s * .07, .29, .1, .01, .006)], 7, 2) for s in (1, -1)]
    stiefelbeine(k, LED2, LED2, LED); guertel(k, LED2, 'auto', .036); patronengurt(k, 1); patronengurt(k, -1)
    with wichtig(k): [(platte(k, 0xf4e3b6, [(-.034, -.055), (.034, -.055), (.034, .045), (-.034, .045)], .008, (x, .2, z), (-.16, ry, .06)), platte(k, 0x7a3a24, [(-.016, -.016), (.016, -.016), (.016, .02), (-.016, .02)], .006, (x + .006 * (1 if ry > 0 else -1), .202, z + .0045), (-.16, ry, .06))) for x, z, ry in ((-.1, .112, -.62), (.06, .138, .25))]
    kopf(k, HAUT2, None, 'voll', haare=False); haar(k, 'lang'); halstuch(k, T); platte(k, T, [(-.06, .03), (.06, .03), (0, -.06)], .014, (0, .5, .1), (-.25, 0, 0), m='t'); krempe(k, TABAK, .165, .09, T, lambda h_, R, y: (R, y + .012 + max(0, R - .08) * (.45 * math.sin(h_) ** 2 + .3 * max(0, math.cos(h_)) - .1)))
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HOLZ), None, c=STAUB, auf=tint(STAUB, .8), hand=LED2)
SOLD = dict(u_shwall=shwall, u_falc=falc, u_netz=netzk, u_medic=medic, u_houndm=houndm, u_sabot=sabot, u_rauch=rauch, u_bounty=bounty)
# ---------- Zubehör der Söldner ----------
def p_falcon(k): falke(k, True)
def p_pot(k): tontopf(k, (0, 0, 0), 1.5, True)
def x_net(k):
    """Ausgeworfenes Netz über flachen Beulen, Radius 1, Bleikugeln am Rand"""
    SEIL = 0xe2cc94; h = lambda r, a: .1 + .17 * max(0, 1 - r * r) + .035 * math.sin(a * 3 + r * 5); P = lambda r, a: (math.cos(a) * r, h(r, a) if r < .97 else .035, math.sin(a) * r); ro = lambda Q, r, c, n=4: k_strang(k, c, Q, r, n)
    for i in range(12): a = i / 12 * TAU; ro([P(r, a) for r in (.05, .36, .7, 1)], .0165, SEIL if i % 2 else tint(SEIL, .85)); kugel(k, STAHL2, (math.cos(a), .035, math.sin(a)), .042, 8)
    for r in (.2, .42, .64, .84): ro([P(r, i / 12 * TAU) for i in range(13)], .0145, SEIL)
    ro([P(1, i / 12 * TAU) for i in range(13)], .022, tint(SEIL, .7))
def k_strang(k, c, Q, r, n=4):
    """Seil mit festem, einfachem Querschnitt (für Dinge mit wenig Dreiecken)"""
    V, F, C = [], [], []; m = len(Q)
    for i, p in enumerate(Q):
        d = (Vector(Q[min(m - 1, i + 1)]) - Vector(Q[max(0, i - 1)])).normalized(); s = d.cross(Vector((0, 1, 0))); s = s.normalized() if s.length > .01 else Vector((1, 0, 0)); u = s.cross(d); V += [tuple(Vector(p) + (s * math.cos(a) + u * math.sin(a)) * r) for a in [j / n * TAU for j in range(n)]]
    for i in range(m - 1):
        for j in range(n): F.append((i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j)); C.append(tuple(x * (1.05 if j < n / 2 else .8) for x in rgb(c)))
    A, B, D = (Vector(V[F[0][i]]) for i in (0, 1, 2)); M = (A + Vector(V[F[0][2]])) / 2 - Vector(Q[0]); F = [f[::-1] for f in F] if (B - A).cross(D - A).dot(M) < 0 else F; faces(k, V, F, C)
def x_bomb(k):
    """Sprengladung am Gebäude: zwei Fässer, Bündel Sprengstangen, Lunte zur Seite"""
    pulverfass(k, (0, .15, 0), .125, .3, 0x9a6236, STAHL2, T, False); pulverfass(k, (.235, .12, .04), .1, .24, 0xb0743e, STAHL2, T, False); dynamit(k, (-.17, .1, .08), 6, (0, .2, 0), .2, 1.05)
    platte(k, 0xf4e3b6, [(-.045, -.04), (.045, -.04), (.045, .04), (-.045, .04)], .01, (0, .15, .134)); platte(k, 0xc8362a, [(-.022, -.022), (.022, -.022), (0, .024)], .008, (0, .148, .14)); k_strang(k, 0xe9d3a4, [(0, .3, 0), (.05, .36, .06), (.12, .34, .12), (.17, .2, .18), (.2, .05, .24), (.14, .014, .36), (.0, .014, .4)], .0125, 5)
def x_poster(k):
    """Steckbrief über dem Gesuchten: Pergament mit Kopfbild, Zeilen und Siegel, von beiden Seiten lesbar"""
    platte(k, 0xf6e6bc, [(-.15, -.19), (-.05, -.2), (.06, -.192), (.15, -.2), (.155, .0), (.148, .19), (.02, .198), (-.15, .2), (-.144, .02)], .018, (0, 0, .006)); [rohr(k, 0xe0c68c, [(-.156, y, .006, .017, .017), (.156, y, .006, .017, .017)], 8, 1, up=(0, 1, 0)) for y in (.195, -.195)]
    for s in (1, -1):
        with k.at((0, 0, .006), 0 if s > 0 else PI):
            B = lambda c, x0, y0, x1, y1, z=.012, d=.006: platte(k, c, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], d, (0, 0, z)); B(0xa83222, -.115, .12, .115, .16); B(0xd9b27c, -.078, -.06, .078, .1); dreh(k, 0x4a3324, [(.04, 0), (.036, .012), (0, .016)], 10, 'v', (0, .035, .014), (PI / 2, 0, 0)); B(0x4a3324, -.058, -.058, .058, -.014, .016); B(0x3a271c, -.066, .062, .066, .074, .024, .006); B(0x3a271c, -.036, .07, .036, .096, .022, .006); [B(0x7a5c3c, -.11, y, x, y + .018) for y, x in ((-.1, .1), (-.135, .05))]; dreh(k, 0xc8362a, [(.03, 0), (.028, .012), (.0, .014)], 10, 'v', (.088, -.15, .01), (PI / 2, 0, 0))
ZUB = dict(p_falcon=p_falcon, p_pot=p_pot, x_net=x_net, x_bomb=x_bomb, x_poster=x_poster)
# ====================================================================== Gesetzlose, Hilfstruppen, Kundschafter
def bandit(k):
    """Räuber: Kapuze in Spielerfarbe, Flickenweste, Augenmaske, Beil und Rundschild aus Brettern"""
    hemdrock(k, 0xb79a72, LED2); fellweste(k, FELL_BRAUN, .29); riemen(k, 1, LED2); beine(k, 0x5d5346, LED2, LED); guertel(k); kapuze(k, T, True, .1); kopf(k, HAUT2, None, 'voll', haare=False); maskeband(k)
    arme(k, 'steht', lambda k, H: axt(k, H, .36, 'bart', STAHL, HOLZ2), lambda k, H: schild(k, (-.045, H[1], H[2] + .05), 'rund', (.14, .14), farben=muster('streifen', HOLZ, 0xa9713c), rand=STAHL2), c=0xb79a72, auf=LED2, haut=HAUT2)
def maskeband(k, c=0x2c262a):
    with im_kopf(k): rohr(k, c, [(0, .083, .006, .0745, .078), (0, .108, .003, .076, .0785)], 18, 1); [kugel(k, WEISS, (s * .03, .096, .078), (.014, .009, .006), 7) for s in (1, -1)]; [kugel(k, 0x1a120e, (s * .03, .096, .083), (.006, .007, .005), 6) for s in (1, -1)]
def bandbow(k):
    """Wegelagerer mit Bogen: Hut mit Feder, Umhang in Spielerfarbe"""
    hemdrock(k, 0x7a7346, LED2); umhang(k, T, .28); koecher(k); beine(k, 0x6a563f, LED2, LED); riemen(k, 1, LED2); kopf(k, HAUT, None, 'schnurr', haare=False); haar(k, 'lang'); hut(k, 0x5f4a34, T, .14, [(0, 1.3, WEISS)]); halstuch(k, T); arme(k, 'bogen', pfeil, lambda k, H: rueckbogen(k, H, .33, HOLZ2, LED3), c=0x7a7346, auf=LED, schiene=LED2)
def chief(k, koenig=False):
    """Räuberhauptmann: Bärenfell, Augenklappe, Narbe, Goldkette, großes Beil mit zwei Händen; als Räuberkönig mit Krone und Königsmantel"""
    if 1:
        hemdrock(k, 0x9c3b34 if koenig else 0xa88860, M_GOLD if koenig else LED2); lederpanzer(k, LED, LED2); beine(k, 0x54463c, LED2, FELL_BRAUN); schaerpe(k, T); fellumhang(k, FELL_BRAUN, .4 if koenig else .32, True); riemen(k, 1, LED2, .045)
        if koenig: umhang(k, T, .42, kragen=False, w=.15, off=.045); [kugel(k, M_GOLD, (math.sin(a) * .08, .475 - .07 * math.cos(a), .105 + .016 * math.cos(a)), (.017, .017, .012), 8) for a in (-1.1, -.66, -.22, .22, .66, 1.1)]; dreh(k, [M_GOLD, ROT], [(.032, 0), (.024, .014), (0, .018)], 12, 'v', (0, .392, .124), (PI / 2, 0, 0))
        kopf(k, HAUT2, None, 'voll', haare=False); haar(k, 'lang')
        with im_kopf(k): kugel(k, 0x241c1a, (-.034, .097, .077), (.022, .02, .01), 9); reifband(k, 0x241c1a, .104, .0815, .01, .0)
        if koenig:
            with wichtig(k): krone(k, M_GOLD, 7, ROT, .062)
        else: tierkopf(k, 'baer')
    arme(k, 'steht', lambda k, H: axt(k, H, .6, 'breit', STAHL, HOLZ2, .5, True, 1.15, .2), None, c=0x9c3b34 if koenig else HAUT2, auf=FELL_BRAUN, haut=HAUT2, schiene=M_GOLD if koenig else LED2, beide=lambda k, s: schulterfell(k, s, FELL_BRAUN), w=1.14)
def bking(k): chief(k, True)
def sling(k):
    """Schleuderer: kurze Tunika, Strickgürtel, Steinbeutel, Stirnband, Schleuder in der Rechten"""
    hemdrock(k, T, WEISS, LEIN, LED); riemen(k, 1, LED, .03); tasche(k); sandalen(k, HAUT_OLIV, LED); kopf(k, HAUT_OLIV, None, None, haare=False); haar(k, 'locken'); 
    with im_kopf(k): reifband(k, WEISS, .122, .084, .024)
    with wichtig(k): [kugel(k, 0xb5aea2, p, .024, 8) for p in ((-.135, .275, .05), (-.118, .283, .078), (-.15, .27, .015))]
    def schleuder(k, H):
        x, y, z = H
        with wichtig(k): strang(k, LED, [(x, y + .02, z), (x + .03, y - .05, z + .05), (x + .02, y - .19, z + .07)], .007, 5); strang(k, LED, [(x, y + .02, z), (x - .02, y - .06, z + .05), (x + .01, y - .19, z + .08)], .007, 5); rohr(k, LED2, [(x + .015, y - .17, z + .075, .03, .028), (x + .015, y - .205, z + .075, .038, .034), (x + .015, y - .225, z + .075, .014, .012)], 9, 1); kugel(k, 0xc8c1b4, (x + .015, y - .175, z + .08), .031, 9)
    arme(k, 'steht', schleuder, lambda k, H: kugel(k, 0xb5aea2, (H[0], H[1] + .03, H[2] + .025), .03, 9), c=T, auf=WEISS, haut=HAUT_OLIV, schiene=LED)
def camel(k):
    """Kamelreiter: Turban und Gesichtstuch in Indigo, Krummsäbel, kleiner Lederschild, Decke in Spielerfarbe"""
    kamel(k, saum=M_GOLD)
    with reiter(k, KAMEL):
        reitbeine(k, WEISS, LED)
        with sitz(k): robe(k, WEISS, T, .09, None, T, .145); riemen(k, 1, LED); umhang(k, INDIGO, .28, off=.01); kopf(k, HAUT_BRAUN, None, None, haare=False); _mit(k, lambda: turban(k, INDIGO, T, None, M_GOLD, h=.75), .026); mundtuch(k, INDIGO)
        arme_reiter(k, 'reiter', lambda k, H: schwert(k, H, .46, 'saebel', parier=M_GOLD, an=.6), lambda k, H: schild(k, (-.1, H[1], H[2]), 'rund', (.13, .13), -1.05, farben=muster('ring', T, LED3), rand=0xe8b23c, buckel=M_GOLD), c=WEISS, auf=T, haut=HAUT_BRAUN)
def lands(k):
    """Landsknecht: geschlitztes Streifenwams, Pluderhose, Barett mit Federn, Zweihänder über der Schulter, Katzbalger"""
    steppwams(k, T, WEISS); schoss(k, T, .2, .135, .29, 8, .06, GELB); kuerass(k, STAHL, M_GOLD, False); pluderhose(k, GELB, LED2, False, 1.1); schaerpe(k, ROT); scheide(k, .24, LED2); kopf(k, HAUT, None, 'voll', haare=False); haar(k, 'kurz'); barett(k, T, WEISS, GELB)
    with im_kopf(k): [rohr(k, c, [(x, .17, -.02, .008, .008), (x * 1.4, .235, -.06, .016, .03), (x * 1.7, .25, -.14, .015, .034), (x * 1.8, .19, -.2, .005, .01)], 8, 2, mt(c), fold=lambda t, h: 1 + .1 * math.cos(t * 30)) for c, x in ((ROT, .05), (WEISS, -.02))]
    def puff(k, s): kugel(k, WEISS, (s * .01, -.005, 0), (.074, .062, .076), 14); [rohr(k, T, [(s * .01 + math.cos(a) * .05, .05, math.sin(a) * .05, .014, .014), (s * .012 + math.cos(a) * .082, -.005, math.sin(a) * .082, .018, .018), (s * .012 + math.cos(a) * .056, -.055, math.sin(a) * .058, .012, .012)], 6, 1, 't') for a in [i / 6 * TAU for i in range(6)]]
    arme(k, 'steht', lambda k, H: schwert(k, H, .82, 'gerade', STAHL, M_GOLD, LED2, .35, .018), None, c=T, auf=GELB, beide=puff)
def pavis(k):
    """Pavesier: gesteppter Rock, Eisenhut, schwere Armbrust, mannshoher Setzschild mit Kreuz auf dem Rücken"""
    steppwams(k, T, WEISS, .13); kettenhaube(k); guertel(k); beine(k, 0x7a6248, LED2, LED); kopf(k, HAUT, None, 'schnurr', haare=False); eisenhut(k); tasche(k, 1)
    with wichtig(k): schild(k, (0, .36, -.165), 'eck', (.16, .27), PI, .06, muster('kreuz', T, WEISS), 0xe8b23c, .03, None, None, biegung=.04)
    arme(k, 'armbrust', armbrust, None, c=T, auf=WEISS, schiene=LED)
def corsair(k):
    """Korsar: langer Rock, rote Schärpe, Dreispitz über dem Kopftuch, Pistole, Entermesser am Gürtel"""
    uniformrock(k, T, M_GOLD, M_GOLD, None, None, True, WEISS, None, .09); schaerpe(k, ROT); riemen(k, 1, LED2, .04); scheide(k, .28, LED2, True, .08); stiefelbeine(k, WEISS, LED2, LED); kopf(k, HAUT2, None, 'voll', haare=False); haar(k, 'lang')
    with im_kopf(k): haube(k, ROT, [(.083, .108), (.086, .13), (.07, .165), (0, .178)], .03)
    dreispitz(k, 0x3a3038, M_GOLD, None, WEISS, .165); 
    with wichtig(k): [pistole(k, (x, .33, .135), -.5, .1, HOLZ) for x in (.055,)]; rohr(k, M_GOLD, [(.082, .58, .03, .012, .004), (.086, .565, .03, .012, .004)], 7, 1)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'donner', HOLZ2), None, c=T, auf=M_GOLD, haut=HAUT2)
def sniper(k):
    """Scharfschütze: Jägerjacke, Hut mit Feder, Blätterumhang, langes Gewehr mit Fernrohr, Pulverhorn"""
    hemdrock(k, OLIV, T, LEIN, LED2); umhang(k, 0x5f7a3c, .3, off=.01); schulterkragen(k, T, .15, .42, 7); pulverhorn(k); riemen(k, 1, LED2); beine(k, 0x8a7350, LED2, LED); kopf(k, HAUT, None, 'voll', haare=False); haar(k, 'kurz'); schlapphut(k, 0x5d6a3a, T, WEISS, .15)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'fernrohr', HOLZ), None, c=OLIV, auf=T, hand=LED2)
def held(k, zu_pferd=False):
    """Kundschafter, der Held: langer Reisemantel in Spielerfarbe, Schulterkragen mit Goldborte, großer Hut mit Prachtfeder, rotes Halstuch, Patronengurt, Fernrohr am Gürtel"""
    feldmantel(k, T, .09 if zu_pferd else .045, M_GOLD, M_GOLD, LED2); platte(k, 0xe8d6ae, [(-.03, -.09), (.03, -.09), (.045, .1), (-.045, .1)], .012, (0, .395, .1), (-.04, 0, 0)); schulterkragen(k, T, .166, .395, 0, M_GOLD); halstuch(k, ROT); platte(k, ROT, [(-.05, .03), (.05, .03), (0, -.07)], .014, (0, .49, .104), (-.25, 0, 0)); patronengurt(k, 1)
    with wichtig(k): rohr(k, M_GOLD, [(-.135, .24, -.05, .016, .016), (-.14, .255, .02, .016, .016), (-.14, .256, .022, .02, .02), (-.145, .275, .1, .022, .022)], 9, 1, up=(0, 1, 0)); kugel(k, GLAS, (-.1455, .277, .103), (.017, .017, .005), 8); rohr(k, LED2, [(-.14, .25, .0, .0195, .0195), (-.142, .262, .05, .0225, .0225)], 9, 1, up=(0, 1, 0))
    kopf(k, HAUT, None, 'schnurr', haare=False); haar(k, 'lang'); _mit(k, lambda: schlapphut(k, 0x7a4d2c, T, None, .17), .016)
    with k.at((0, .016, -.004)), im_kopf(k), wichtig(k): [rohr(k, c, [(.075, .145, .0, .007, .007), (.1, .215, -.04 + o, .018, .034), (.085, .262, -.12 + o, .02, .05), (.03, .25, -.215 + o, .018, .044), (-.02, .185, -.27 + o, .005, .01)], 10, 3, mt(c), (.85, 1.12), up=(1, 0, 0), fold=lambda t, h: 1 + .1 * math.cos(t * 34)) for c, o in ((WEISS, 0),)]; rohr(k, ROT, [(.08, .145, .02, .006, .006), (.11, .2, .015, .012, .022), (.12, .245, -.02, .01, .018), (.115, .265, -.06, .003, .004)], 8, 2); dreh(k, M_GOLD, [(.017, 0), (.014, .01), (0, .012)], 10, 'v', (.083, .143, .01), (0, 0, -PI / 2))
def hgewehr(k, H): gewehr(k, H, 'muskete', 0x8f4f28, M_GOLD, bajonett=True)
def pathf(k):
    held(k); stiefelbeine(k, 0xd9c39a, LED2, LED); tornister(k, LED, LEIN); dreh(k, [OLIV, OLIV, tint(OLIV, 1.15), tint(OLIV, 1.15)], [(0, 0), (.04, 0), (.044, .016), (.034, .03), (0, .032)], 12, 'v', (.125, .2, -.03), (0, 0, -PI / 2)); arme(k, 'gewehr', hgewehr, None, c=T, auf=M_GOLD, hand=LED3)
def pathf_1(k):
    pferd(k, 0x8a4e2c, 0x2c1d16); decke(k, T, M_GOLD); brustgurt(k, LED2, M_GOLD); satteltaschen(k, LED3, LEIN); sattel(k); reitbeine(k, 0xd9c39a, LED2)
    with sitz(k): held(k, True)
    arme_reiter(k, 'gewehr', hgewehr, None, c=T, auf=M_GOLD, hand=LED3)
EXTRA = dict(u_bandit=bandit, u_bandbow=bandbow, u_chief=chief, u_bking=bking, u_sling=sling, u_camel=camel, u_lands=lands, u_pavis=pavis, u_corsair=corsair, u_sniper=sniper, u_pathf=pathf, u_pathf_1=pathf_1)
# ====================================================================== Gespanne: Esel, Planwagen, Bauwagen
def esel(k, z0=0., y=.25, hoch=0.):
    """Zugesel mit Geschirr in Spielerfarbe; Beine leg0…3 wie beim alten Gespann"""
    c, h = 0xa39788, 0xe6dccb
    for i, (x, z) in enumerate(((.06, .62), (-.06, .62), (.06, .34), (-.06, .34))):
        with k.part(f'leg{i}', (x, y, z + z0)): rohr(k, c, [(0, .07, 0, .04, .05), (0, -.03, 0, .034, .04), (0, -.11, .002, .023, .025), (0, -.18, 0, .022, .023)], 10, 2, 'v', (1.05, .85)); rohr(k, 0x3a2c26, [(0, -.17, 0, .024, .026), (0, -.215, .006, .031, .036), (0, -y, .008, .032, .04)], 9, 1)
    with k.at((0, hoch, z0)):
        rohr(k, c, [(0, .36, .235, .03, .035), (0, .365, .265, .085, .088), (0, .35, .4, .1, .1), (0, .345, .52, .1, .1), (0, .365, .64, .088, .098), (0, .38, .7, .04, .05)], 16, 3, 'v', (.95, 1.05), up=(0, 1, 0)); rohr(k, h, [(0, .268, .36, .03, .012), (0, .256, .46, .05, .016), (0, .268, .58, .03, .014)], 8, 1, up=(0, 1, 0))
        rohr(k, c, [(0, .38, .6, .07, .09), (0, .47, .69, .055, .068), (0, .545, .745, .045, .05)], 14, 2, 'v', (.95, 1.06)); rohr(k, c, [(0, .6, .7, .03, .032), (0, .598, .735, .056, .058), (0, .565, .79, .05, .05), (0, .52, .845, .038, .038)], 14, 2, 'v', (1.06, .95), up=(0, 1, 0)); rohr(k, h, [(0, .535, .83, .041, .041), (0, .508, .865, .041, .038), (0, .492, .885, .022, .02)], 12, 1, up=(0, 1, 0))
        rohr(k, 0x4a3a32, [(0, .63, .7, .012, .016), (0, .585, .655, .014, .024), (0, .5, .605, .013, .024), (0, .44, .57, .008, .012)], 8, 2)
        for s in (1, -1): rohr(k, c, [(s * .03, .64, .715, .014, .01), (s * .047, .7, .705, .022, .011), (s * .058, .76, .7, .016, .009), (s * .062, .79, .7, .003, .003)], 8, 2); kugel(k, 0x1a120e, (s * .047, .583, .785), (.008, .013, .013), 7); q(1, 0) and kugel(k, 0x2a1e1a, (s * .018, .512, .885), (.007, .006, .005), 5)
        rohr(k, c, [(0, .39, .24, .014, .014), (0, .33, .2, .012, .012), (0, .25, .195, .011, .011)], 7, 1); rohr(k, 0x4a3a32, [(0, .26, .195, .012, .012), (0, .215, .195, .02, .02), (0, .17, .2, .004, .004)], 7, 1)
        rohr(k, LED2, [(0, .375, .585, .104, .116), (0, .4, .62, .108, .122), (0, .41, .655, .1, .114)], 18, 1, 'v', up=(0, 1, .4)); rohr(k, T, [(0, .35, .36, .104, .104), (0, .346, .44, .106, .106), (0, .346, .54, .105, .105)], 16, 1, 't', (.85, 1.1), up=(0, 1, 0)); [rohr(k, M_GOLD, [(0, .348, z, .108, .108), (0, .348, z + .014, .108, .108)], 16, 1, up=(0, 1, 0)) for z in (.355, .53)]
        rohr(k, ROT, [(0, .555, .8, .053, .053), (0, .545, .815, .052, .052)], 12, 1, up=(0, 1, 0)); [strang(k, ROT, [(s * .05, .555, .805), (s * .075, .5, .68), (s * .1, .42, .5)], .006, 5) for s in (1, -1)]; kugel(k, M_GOLD, (0, .325, .735), (.018, .018, .014), 8)
def rad(k, i, p, r, b, n=8, c=HOLZ):
    """Speichenrad: Felge mit Eisenreif, Nabe in Spielerfarbe"""
    with k.part(f'wheel{i}', p), k.at((0, 0, 0), 0, 1, 0, PI / 2), wichtig(k):
        R = [(r * .8, -b / 2), (r * .955, -b / 2), (r * .955, -b * .42), (r, -b * .4), (r, b * .4), (r * .955, b * .42), (r * .955, b / 2), (r * .8, b / 2), (r * .8, -b / 2)]; dreh(k, [c, STAHL2, STAHL2, STAHL2, STAHL2, STAHL2, c, tint(c, .7)], R, q(24, 16) if FEIN_() else 36); dreh(k, T, [(r * .2, -b * .8), (r * .25, 0), (r * .2, b * .8)], 14, 't'); [dreh(k, M_GOLD, [(r * .205, e * b * .76), (r * .13, e * b * 1.1), (0, e * b * 1.15)][::e], 14, 'v') for e in (1, -1)]
        for j in range(n): a = j / n * TAU; rohr(k, tint(c, 1.15), [(math.cos(a) * r * .15, 0, math.sin(a) * r * .15, .019, .019), (math.cos(a) * r * .84, 0, math.sin(a) * r * .84, .014, .014)], 6, 1, up=(0, 1, 0))
def FEIN_(): return S.FEIN[0]
def brett(k, c, p, g, r=(0, 0, 0), m='v'): w, h, d = g; platte(k, c, [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)], d, p, r, m=m)
def trader(k):
    """Händler: Esel vor dem Planwagen, Plane in Spielerfarbe mit hellen Streifen, Stoffballen, Krüge, Obst und eine Truhe"""
    esel(k); [rohr(k, HOLZ, [(s * .125, .29, .66, .014, .014), (s * .14, .27, .2, .015, .015), (s * .15, .26, -.1, .016, .016)], 7, 1, up=(0, 1, 0)) for s in (1, -1)]
    brett(k, HOLZ2, (0, .25, -.36), (.4, .05, .64)); [brett(k, tint(HOLZ, 1.05 + .1 * j), (s * .205, .305 + j * .058, -.36), (.028, .05, .64)) for s in (1, -1) for j in range(2)]; brett(k, HOLZ, (0, .32, -.67), (.4, .11, .028)); [brett(k, M_GOLD, (s * .222, .335, z), (.012, .13, .03)) for s in (1, -1) for z in (-.1, -.6)]
    n = q(12, 7)
    def P(u, v): a = u * PI; b = .018 * math.sin(v * PI * 3) ** 2; return (math.cos(a) * (.232 + b), .385 + math.sin(a) ** .8 * (.285 + b), -.69 + .5 * v)
    plane(k, P, n)
    with wichtig(k): [rohr(k, M_GOLD, [(math.cos(a) * .238, .385 + math.sin(a) ** .8 * .292, z, .009, .009) for a in [i / q(12, 7) * PI for i in range(q(12, 7) + 1)]], 6, 1, up=(0, 0, 1)) for z in (-.19, -.69)]
    rohr(k, ROT, [(-.15, .345, -.12, .045, .045), (.03, .345, -.12, .045, .045)], 12, 1, up=(0, 1, 0)); rohr(k, GELB, [(-.15, .42, -.14, .036, .036), (.0, .42, -.14, .036, .036)], 12, 1, up=(0, 1, 0)); dreh(k, [TON, TON, tint(TON, 1.1), TON, TON], [(0, 0), (.035, 0), (.055, .05), (.03, .1), (.034, .12), (0, .118)], 12, 'v', (.12, .275, -.12)); [kugel(k, c, p, .032, 8) for c, p in ((0xe8622e, (.06, .3, -.07)), (0xd6382e, (.1, .305, -.055)), (GELB, (-.17, .3, -.07)))]
    brett(k, LED, (0, .33, -.72), (.17, .1, .08)); rohr(k, LED3, [(-.085, .375, -.72, .042, .03), (.085, .375, -.72, .042, .03)], 10, 1, up=(0, 0, 1)); brett(k, M_GOLD, (0, .35, -.765), (.03, .045, .012))
    with wichtig(k): rohr(k, STAHL2, [(.21, .5, -.16, .004, .004), (.235, .47, -.15, .004, .004)], 4, 1); kugel(k, LICHT, (.24, .435, -.145), (.022, .028, .022), 9, 'g'); [dreh(k, M_GOLD, [(.026, 0), (.02, .012), (0, .018)], 8, 'v', (.24, y, -.145)) for y in (.458,)]
    [rad(k, i, (s * .262, .17, -.42), .17, .045, 8) for i, s in enumerate((1, -1))]
def plane(k, P, n, streifen=5):
    """Wagenplane aus Bahnen, abwechselnd Spielerfarbe und hell; jede Farbe im eigenen Stoff"""
    for j in range(streifen):
        c = (T, WEISS)[j % 2]; m = q(3, 1); gitter(k, [[P(i / n, (j + e / m) / streifen) for i in range(n + 1)] for e in range(m + 1)], lambda jj, i: (c, 1.), False, (0, 1, 0), True, .7)
    tuch(k, tint(WEISS, .92), lambda u, v: (P(u, 0)[0] * (1 - v), .385 + (P(u, 0)[1] - .385) * (1 - v), -.682), n, 2)
def wagon(k):
    """Bauwagen: Esel vor dem schweren Karren mit Balken, Brettern, gerollter Zeltbahn, Werkzeug, Fässern und Wimpel"""
    esel(k, .06, .26, .01); B = .32
    [rohr(k, HOLZ, [(s * .13, .3, .72, .015, .015), (s * .15, .3, .2, .016, .016), (s * .165, .3, -.16, .018, .018)], 7, 1, up=(0, 1, 0)) for s in (1, -1)]; brett(k, HOLZ2, (0, .285, -.56), (.5, .055, .84)); rohr(k, STAHL2, [(-.29, .22, -.54, .016, .016), (.29, .22, -.54, .016, .016)], 7, 1, up=(0, 1, 0)); brett(k, HOLZ2, (0, .245, -.54), (.3, .04, .08))
    for s in (1, -1): [brett(k, tint(HOLZ2, 1.1), (s * .255, .385, z), (.034, .2, .034)) for z in (-.17, -.95)]; [brett(k, tint(HOLZ, 1. + .12 * j), (s * .245, .345 + j * .062, -.56), (.024, .052, .82)) for j in range(2)]
    brett(k, HOLZ, (0, .37, -.965), (.47, .1, .026)); brett(k, HOLZ, (0, .36, -.155), (.47, .09, .026)); [brett(k, (0xe2b878, 0xd0a060)[i], (.01, B + .018 + i * .036, -.62 + .02 * i), (.13, .033, .94 - .05 * i)) for i in range(2)]
    for x, y in ((-.175, 0), (-.175, .078), (-.098, .0)): rohr(k, BRAUN_, [(x, B + .038 + y, -1.14, .038, .038), (x, B + .038 + y, -.2, .038, .038)], 9, 1, up=(0, 1, 0)); scheibe(k, 0xe8c48a, (x, B + .038 + y, -1.14), .034, .008, 0, PI)
    rohr(k, T, [(-.16, .505, -.42, .08, .08), (.16, .505, -.42, .08, .08)], 16, 1, 't', up=(0, 1, 0)); [scheibe(k, WEISS, (s * .158, .505, -.42), .055, .008, 0, s * PI / 2) for s in (1, -1)]; [rohr(k, LEIN, [(x, .505, -.42, .085, .085), (x + .02, .505, -.42, .085, .085)], 16, 1, up=(0, 1, 0)) for x in (-.1, .08)]
    [pulverfass(k, p, r, h, c, STAHL2, None, False) for p, r, h, c in (((.155, B + .105, -.82), .078, .2, 0x9a6236), ((.17, B + .09, -.64), .064, .17, 0xb0743e))]; brett(k, HOLZ2, (.14, B + .07, -.26), (.17, .13, .13)); brett(k, STAHL2, (.14, B + .09, -.192), (.17, .02, .008))
    with k.at((.13, B + .155, -.26), .4): rohr(k, HOLZ, [(-.08, .0, 0, .011, .011), (.07, 0, 0, .011, .011)], 7, 1, up=(0, 1, 0)); brett(k, STAHL, (.075, 0, 0), (.045, .045, .09))
    rohr(k, HOLZ, [(.215, .4, -.12, .0115, .0115), (.185, .64, -.2, .0115, .0115)], 7, 1); platte(k, STAHL, [(-.045, .05), (.045, .05), (.04, -.04), (0, -.07), (-.04, -.04)], .014, (.222, .36, -.108), (-.25, 0, 0)); dreh(k, [0xd9c79a] * 4, [(.03, 0), (.07, 0), (.075, .02), (.07, .042), (.03, .042)], 14, 'v', (-.14, B + .155, -.86))
    rohr(k, HOLZ2, [(-.245, .4, -.17, .012, .012), (-.245, 1.0, -.17, .01, .01)], 7, 1); kugel(k, M_GOLD, (-.245, 1.01, -.17), .02, 8)
    with wichtig(k): tuch(k, T, lambda u, v: (-.245 + .018 * math.sin(u * 6) * u, .97 - .17 * v - .03 * u + (.0 if v < .5 else .0), -.18 - .27 * u + (.09 * (1 - abs(2 * v - 1)) if u > .99 else 0)), 5, 2)
    [rad(k, i, (s * .305, .22, -.54), .22, .052, 8, HOLZ) for i, s in enumerate((1, -1))]
BRAUN_ = 0x8a5a36
WAGEN = dict(u_trader=trader, u_wagon=wagon)
# ====================================================================== Kinder: eigene, kleinere Maße (Hüfte .12, Schulter .235 wie in js/life.js), großer Kopf
KX, KY = .066, .235; ROTWANGE = (0xee9a80, 0xd88a5e, 0x8a4a38)
def kind(i):
    t, m = i // 2, i % 2; haut = (HAUT, HAUT_OLIV, HAUT_DUNKEL)[t]; c, c2 = ((0xe9d8ae, 0x7a5a3c), (0xd98a4a, 0x5d6a3a), (0xf0e2c0, 0xb5522c))[t]; haarc = ((0xc98a42, 0x8a4e28), (0x4a2f22, 0x3a2620), (0x2c221e, 0x2c221e))[t][m]
    def f(k):
        rohr(k, c, [(0, .1, 0, .058, .05), (0, .14, 0, .066, .056), (0, .19, .0, .068, .056), (0, .235, 0, .056, .046), (0, .255, 0, .03, .028)], 14, 2, 'v', (.85, 1.08))
        if m: rohr(k, T, [(0, .05, 0, .1, .088), (0, .08, 0, .09, .078), (0, .15, 0, .064, .055)], 18, 1, 't', (.75, 1.1), fold=lambda t_, h: 1 + .05 * math.cos(h * 8)); rohr(k, WEISS, [(0, .046, 0, .1, .088), (0, .06, 0, .1, .088)], 18, 1); platte(k, WEISS, [(-.032, -.05), (.032, -.05), (.026, .05), (-.026, .05)], .008, (0, .11, .078), (-.28, 0, 0))
        else: rohr(k, c, [(0, .07, 0, .078, .067), (0, .1, 0, .072, .062), (0, .14, 0, .062, .054)], 14, 1, 'v', (.8, 1)); rohr(k, LED2, [(0, .125, 0, .07, .06), (0, .143, 0, .07, .06)], 14, 1); rohr(k, T, [(0, .222, 0, .066, .056), (0, .24, 0, .07, .06), (0, .262, 0, .044, .042)], 14, 1, 't')
        for j, s in enumerate((1, -1)):
            with k.part(f'leg{j}', (s * .035, .12, 0)): b = haut if m else c2; rohr(k, b, [(0, .015, 0, .03, .032), (0, -.04, .002, .027, .029), (0, -.095, 0, .022, .023)], 9, 1, 'v', (.85, 1.05)); rohr(k, LED, [(0, -.07, 0, .028, .03), (0, -.1, .006, .03, .036), (0, -.12, .012, .03, .044)], 9, 1)
        with k.at((0, .256 - .525 * 1.02, .004), 0, 1.02):
            a = list(S.HAAR); S.HAAR[:] = [rgb(haarc)] * 4; kopf(k, haut, None, None, haare=False); haar(k, 'kraus' if t == 2 else 'kurz'); S.HAAR[:] = a
            with im_kopf(k), wichtig(k):      # große Kinderaugen, runde Backen, Lächeln
                rohr(k, haut, [(-.06, .118, .05, .012, .012), (-.03, .121, .071, .013, .012), (.03, .121, .071, .013, .012), (.06, .118, .05, .012, .012)], 8, 1, up=(0, 1, 0))
                for s in (1, -1): kugel(k, WEISS, (s * .03, .096, .071), (.0165, .018, .011), 10); kugel(k, 0x2a1a14, (s * .029, .095, .079), (.0095, .0125, .006), 8); kugel(k, ROTWANGE[t], (s * .046, .066, .062), (.015, .012, .01), 8)
                q(1, 0) and rohr(k, 0x9a4034, [(-.02, .052, .0755, .002, .003), (-.01, .046, .079, .004, .004), (.01, .046, .079, .004, .004), (.02, .052, .0755, .002, .003)], 6, 1, up=(0, 1, 0))
            with im_kopf(k):
                if m and t < 2: [(rohr(k, haarc, [(s * .07, .1, -.02, .022, .022), (s * .1, .06, -.02, .024, .024), (s * .105, .0, -.01, .02, .02), (s * .1, -.05, .0, .006, .006)], 8, 2, fold=lambda t_, h: 1 + .12 * math.cos(t_ * 30)), kugel(k, T, (s * .088, .088, -.02), (.018, .018, .018), 8, 't')) for s in (1, -1)]
                elif m: [(kugel(k, haarc, (s * .07, .16, -.03), .036, 10), kugel(k, T, (s * .052, .14, -.022), .02, 8, 't')) for s in (1, -1)]
                elif t < 2: haube(k, T, [(.081, .13), (.092, .144), (.095, .16), (.062, .188), (0, .194)], .02); schirm(k, tint(LED, .9), .136, .03); kugel(k, T, (0, .195, 0), .012, 7, 't')
                else: reifband(k, T, .12, .088, .024)
        for s, n in ((1, 'armR'), (-1, 'armL')):
            with k.part(n, (s * KX, KY, 0)): rohr(k, c if not m else c, [(-s * .004, .012, 0, .022, .026), (s * .008, -.015, 0, .028, .03), (s * .014, -.05, .0, .026, .027)], 9, 1, 'v', (1.05, .85)); rohr(k, haut, [(s * .013, -.045, 0, .019, .02), (s * .01, -.085, .004, .016, .017)], 8, 1); kugel(k, haut, (s * .008, -.102, .006), (.02, .021, .022), 9)
    return f
KIDS = {f'u_kid_{i}': kind(i) for i in range(6)}
HOCH = ('u_hound', 'u_camel', 'u_pathf_1', 'u_trader', 'u_wagon', *KIDS)      # stehen schon auf eigenen Beinen
FIG = {n: f if n in HOCH else fuss(f) for n, f in {**SOLD, 'u_hound': hound, **EXTRA, **WAGEN, **KIDS}.items()}; GROSS = {'u_chief': 1.15, 'u_bking': 1.15}; EIG = {**FIG, **ZUB}
def mal(f, s):
    """Größerer Mann: alles samt Gelenken um s vergrößert (nach dem Bauen am Netz, die Teile kennen keinen Maßstab)"""
    def g(k):
        f(k)
        for nm, (V, *_) in k.L.items(): V[:] = [tuple(x * s for x in v) for v in V]
        for p in k.parts.values(): p['p'] = [round(x * s, 4) for x in p['p']]
    return g
for n_, s_ in GROSS.items(): EIG[n_] = mal(EIG[n_], s_)
def volk_(f):
    """Die letzten Figuren der Völker, die noch im alten Stil erschienen: aufgewertete Schwertkämpfer und die berittenen Boten der Regenwald- und Jadeleute"""
    M = __import__(f'stilf_{f}'); W = getattr(M, 'W', None)
    def hwando(k):      # Joseon: Nietenrock, Helm mit Busch, große Ringschild, Schulterplatten
        M.nietenrock(k, M.WEIN, M_GOLD, T, .07); schulterkragen(k, T, .155, .42, saum=M_GOLD if FEIN_() else None); M.beine21(k); kopf(k, M.HO, None, 'voll', haare=False); _fest(k, lambda: M.helm(k, M.GRAU, T)); umhang(k, T, .3, kragen=False, off=.015)
        arme(k, 'steht', W(lambda k, H: schwert(k, H, .5, 'saebel', parier=M_GOLD, griff_=M.LACK, an=.6)), W(M.rundsch(WEISS, T, .175)), c=M.WEIN, auf=T, haut=M.HO, schiene=M.GRAU, beide=lambda k, s: schulter(k, s, M.GRAU, M_GOLD))
    def dadao(k):       # Ming: Panzermantel, Helm, breites Hiebmesser, größerer Rattanschild
        M.steppen(k); M.lang(k); schaerpe(k, M.ROTM); kopf(k, M.HO, None, 'voll', haare=False); _fest(k, lambda: M.helm(k))
        def klinge(k, H):
            schwert(k, H, .58, 'hauer', parier=M_GOLD, griff_=M.ROTM, an=.55)
            with k.at(H, 0, 1, .55): tuch(k, M.ROTM, lambda u, v: (.01 + .05 * u, -.06 - .13 * v, -.02 * v), 2, 3)
        arme(k, 'steht', W(klinge), W(M.rattan(.19)), c=T, auf=GELB, haut=M.HO, schiene=M.GRAU, w=1.05, beide=lambda k, s: schulter(k, s, M.GRAU, M_GOLD))
    def dao(k):         # Dai Viet: roter Lackpanzer, Messinghut, Rückentuch
        kimono(k, T, GELB, None, LED2, .1); M.lackpanzer(k); M.fuesse(k, M.HB, M.ROTL, STROH); umhang(k, T, .3, kragen=False, off=.015); kopf(k, M.HB, None, 'voll', haare=False); M.nondau(k, M.ROTL, busch=T)
        arme(k, 'steht', W(lambda k, H: schwert(k, H, .55, 'breit', parier=M_GOLD, griff_=M.ROTL, an=.6)), W(M.rund(M.ROTL, T, .175)), c=T, auf=GELB, haut=M.HB, schiene=M_BRONZE, w=1.05)
    def khmer(k):       # Khmer: zum Langschildkämpfer kommen Kragen, Rückentuch und hoher Stufenhelm
        M.langschild(k); M.kragen54(k, T, M_GOLD); umhang(k, T, .32, kragen=False, off=.02); M.stufenhelm(k, M_BRONZE, 2, T, nacken=T, st=.036, sp=.04)
    def kham(k):        # Kham: Lamellenpanzer über dem Fuchspelz, Glockenhelm mit Busch
        M.chuba(k, M.WEIN, M.FUCHS, aermel=False); lamellen(k, STAHL2, T, schurz=True); M.fest66(k); M.dolch(k); kopf(k, M.HB, None, 'schnurr', haare=False); _fest(k, lambda: M.helm66(k))
        arme(k, 'steht', W(lambda k, H: schwert(k, H, .58, 'gerade', parier=M_GOLD, griff_=M.WEIN, an=.55)), W(M.rohrschild(.17, T, M.OCK)), c=M.WEIN, auf=M.FUCHS, haut=M.HB, schiene=STAHL2, w=1.06, beide=lambda k, s: schulterfell(k, s, M.FUCHS))
    def waldbote(k):    # Regenwald: Falbe mit Blattdecke, Blattkrone, Keule
        h = M.H3; pferd(k, 0xb98a58, 0x3c2a20); decke(k, T, M.GR2, .18, 4, .11, -.22, M.GR1); brustgurt(k, M.BAST, None, M.GR2); reitbeine(k, h, M.RINDE)
        with sitz(k): nackt(k, h); schoss(k, M.GR1, .2, .13, .285, 7, .04, T); M.blattkragen(k, (T, M.GR2), 11, .13); M.blattumhang(k, .28, (M.GR1, T, M.GR2), 2); M.hm(k, h, 'zopf'); M.blattkrone(k, (T, M.GR2, T), 7, .17, 1.9, .4); M.bemalt(k)
        arme_reiter(k, 'zuegel', lambda k, H: M.drillspeer(k, H, .86), None, c=h, haut=h, schiene=T)
    def jadebote(k):    # Jadeleute: Rappe mit Stufendecke, Jadekragen, Muschelhorn
        h = M.H3; pferd(k, 0x6e4c38, 0x241a16); decke(k, T, M.JA, .18, 4, .11, -.22, M.CREM); brustgurt(k, M.JA2, M_GOLD, M.JA); satteltaschen(k, M.CREM, T); reitbeine(k, h, M.JA2)
        with sitz(k): nackt(k, h); schoss(k, M.CREM, .2, .13, .285, 6, .03, T); M.stufenplatte(k, (M.JA, T)); umhang(k, T, .26, kragen=False, off=.01); M.hm(k, h, 'zopf'); M.stufenkrone(k, (M.JA, T, M.CREM), .09, .042)
        arme_reiter(k, 'zuegel', lambda k, H: horn(k, H, 0xf3dcc0, M.JA2, 1.15), None, c=h, haut=h, schiene=M.JA)
    return {21: dict(u_sword_f21_1=fuss(hwando)), 24: dict(u_sword_f24_1=fuss(dadao)), 44: dict(u_sword_f44_1=fuss(dao)), 54: dict(u_sword_f54_1=fuss(khmer)), 66: dict(u_sword_f66_1=fuss(kham)), 5: dict(u_scout_f5=waldbote), 6: dict(u_scout_f6=jadebote)}[f]
def setzen(ALLE, nah_ohne=()):
    RAW = os.path.join(HERE, '..', 'assets', 'raw', 'um'); os.makedirs(RAW, exist_ok=True); import bpy; bpy.ops.wm.read_factory_settings(use_empty=True); S.SPAR[0] = True
    for datei, fein in (('figuren_fern', False), ('figuren_nah', True)):
        S.FEIN[0] = fein; coll = bpy.data.collections.new(datei); bpy.context.scene.collection.children.link(coll)
        for n, b in ALLE.items():
            if fein and n in ZUB: continue
            k = Kit(1); k.ao = .0 if n in ZUB else .16; k.aos = .78; k.jit = 0; k.cull = False; b(k); g = S.GRENZE[fein]['leg2' in k.L]; a, t = S.kuerzen(k, g); print(datei, n, t, 'Dreiecke', '' if a == t else f'(gekürzt von {a})', 'ÜBER DER GRENZE' if t > g else '', flush=True)
            alt = set(coll.objects); o = k.build(('hi_' if fein else '') + n, coll); S.malen([p for p in coll.objects if p not in alt]); [setattr(p, 'parent', o) for p in coll.objects if p.get('part') and p.parent is None and p.get('m') == o['m']]; o['stoff'] = 'glatt'
        len(coll.objects) and S.export(os.path.join(RAW, datei + '.glb'), coll); [bpy.data.objects.remove(o) for o in list(coll.objects)]
if __name__ == '__main__':
    A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else ['bauen']; v = [a[5:] for a in A if a.startswith('volk=')]; W = [a for a in A[1:] if a != 'fern' and not a.startswith('volk=')]; ALLE = {n: b for f in v for n, b in volk_(int(f)).items()} if v else EIG
    if A[0] == 'bauen': setzen({n: b for n, b in ALLE.items() if not W or any(w in n for w in W)})
    else: schau(ALLE, A[0], 'fern' not in A, 5, nur=W or None)
