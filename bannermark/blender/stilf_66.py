# Neuer Bildstil: Truppen der Tibeter (Volk 66): dicke Mäntel (Chuba) mit Fellsaum und hängendem Ärmel, Fuchsfellmützen, Lamellenpanzer, Wimpel am Rücken, Rohrschilde mit Buckeln, Gabelbüchsen, Yakreiter und Langhorn
#   Blender -b --factory-startup --python bannermark/blender/stilf_66.py [-- bild.png fern u_f66 …]      danach: node bannermark/tools/pack.mjs st66 sh66
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
from stilextra_antike import mager, leute
from stilextra_ostasien import dreh, schwarzhaar, spitzbart, hornbogen, langbogen, HAAR_OST
schwarzhaar(); S.GOLD = M_GOLD; WEIN, OCK, LACK, KREME, FUCHS, LAMM, YAKF, TUERK, WOLLE = 0x8a2f2b, 0xe0a035, 0x2f2622, 0xf2e8d2, 0xc4713a, 0xefe6d4, 0x3a302b, 0x3f9a94, 0x7a5a48; HO, HB = HAUT_ROTBRAUN, HAUT_BRAUN; F5 = (0xf4efe2, 0xc8402f, 0x4f9a4a, 0xe8bf3a, 0x3f78c8)
def W(f):
    """Waffe schützen: aus der Ferne darf kein Schaft wegfallen"""
    def g(k, H):
        with wichtig(k): f(k, H)
    return g
def chuba(k, c=T, fell=LAMM, l=.07, guert=WEIN, hemd_=KREME, aermel=True, kragen=True):
    """Dicker Mantel mit Fellsaum; ein Ärmel hängt leer von der Hüfte"""
    mantelkleid(k, c, fell, l, .16, hemd_, guert, schraeg=True); rohr(k, fell, [(0, l - .012, 0, .15, .13), (0, l, 0, .172, .15), (0, l + .03, 0, .168, .146), (0, l + .042, 0, .15, .13)], 20, 2, mt(fell), (.9, 1.1), fold=lambda t, h: 1 + .035 * math.cos(h * 11))
    if kragen: rohr(k, fell, [(.0, .44, .115, .018, .014), (.07, .475, .085, .03, .024), (.1, .51, .01, .036, .03), (.07, .53, -.06, .038, .034), (-.07, .53, -.06, .038, .034), (-.1, .51, .01, .036, .03), (-.06, .5, .07, .026, .022)], 9, 3, mt(fell), up=(0, 1, 0))
    if aermel: rohr(k, c, [(-.1, .3, -.06, .03, .03), (-.15, .25, -.08, .042, .036), (-.17, .14, -.085, .044, .034), (-.165, .06, -.08, .046, .034)], 9, 2, mt(c)); rohr(k, fell, [(-.165, .07, -.08, .05, .038), (-.163, .035, -.08, .05, .038)], 9, 1, mt(fell))
def dolch(k): rohr(k, M_GOLD, [(.08, .262, .1, .014, .012), (-.05, .245, .12, .012, .01)], 7, 1, up=(0, 1, 0)); kugel(k, 0xc8402f, (.0, .254, .125), (.012, .012, .008), 6); rohr(k, ELFEN, [(.085, .264, .1, .012, .012), (.125, .272, .09, .016, .014)], 7, 1, up=(0, 1, 0))
def fuchs(k, c=T, fell=FUCHS, zier=True):
    """Fuchsfellmütze: breiter Pelzring, hoher Deckel aus Brokat"""
    with im_kopf(k): dreh(k, [c, tint(c, 1.12) if c != T else T, M_GOLD], [(.09, .13), (.082, .2), (.03, .235), (0, .24)], 16); n = q(18, 9); rohr(k, fell, [(math.sin(i / n * TAU) * .112, .128 + .035 * max(0, -math.cos(i / n * TAU)), math.cos(i / n * TAU) * .112, (.046 if i % 2 else .039), (.046 if i % 2 else .039)) for i in range(n + 1)], 9, 1, mt(fell), up=(0, 1, 0), ends=(False, False)); zier and kugel(k, M_GOLD, (0, .245, 0), .02, 8); [rohr(k, fell, [(s * .1, .11, -.02, .03, .024), (s * .115, .05, -.02, .032, .024), (s * .11, .0, -.01, .01, .01)], 7, 2, mt(fell)) for s in (1, -1)]
def lammhut(k, c=T):
    """Spitze Winterkappe mit Ohrenklappen aus Lammfell"""
    with im_kopf(k): dreh(k, [c, c, OCK], [(.098, .11), (.085, .16), (.03, .225), (0, .25)], 16); rohr_pelz(k, LAMM, .118, .096, .026); [rohr(k, LAMM, [(s * .1, .11, -.01, .026, .03), (s * .108, .05, -.0, .026, .034), (s * .1, .005, .005, .012, .016)], 7, 2, mt(LAMM)) for s in (1, -1)]; kugel(k, WEIN, (0, .255, 0), .022, 8)
def filzhut(k, c=WOLLE, band=T, r=.165):
    with im_kopf(k): dreh(k, [tint(c, .8), c, tint(c, 1.15), c, tint(c, 1.1)], [(.06, .12), (r, .125), (r, .136), (.088, .142), (.078, .21), (0, .225)], 20); dreh(k, band, [(.092, .142), (.09, .165)], 18, mt(band))
def zopfkranz(k, c=WEIN):
    """Um den Kopf gelegter Zopf mit roter Quaste (Kham)"""
    haar(k, 'kurz', HAAR_OST)
    with im_kopf(k): n = q(14, 8); rohr(k, HAAR_OST, [(math.sin(i / n * TAU) * .09, .135, math.cos(i / n * TAU) * .092, .024 if i % 2 else .019, .024 if i % 2 else .019) for i in range(n + 1)], 7, 1, up=(0, 1, 0), ends=(False, False)); rohr(k, c, [(.09, .14, .03, .03, .03), (.115, .08, .03, .028, .024), (.125, .0, .02, .032, .022)], 8, 2, mt(c)); [rohr(k, c, [(math.sin(a) * .09, .12, math.cos(a) * .092, .026, .014), (math.sin(a) * .09, .15, math.cos(a) * .092, .026, .014)], 6, 1, mt(c)) for a in (-.9, 0, .9)]
def helm66(k, c=STAHL2, busch=T, behang=None, pelz=None):
    """Plattenhelm aus Tsang: hohe Glocke aus Lamellen, Federröhrchen, Nackenschutz"""
    with im_kopf(k): n = q(16, 8); haube(k, [tint(c, .85), c, tint(c, 1.15), M_GOLD, M_GOLD], [(.092, .108), (.094, .14), (.074, .19), (.032, .222), (.016, .25), (0, .255)], .02); [rohr(k, M_GOLD, [(math.sin(a) * .096, .11, math.cos(a) * .098, .006, .005), (math.sin(a) * .09, .15, math.cos(a) * .092, .006, .005), (math.sin(a) * .05, .212, math.cos(a) * .05, .005, .005)], 5, 2) for a in [i / 6 * TAU for i in range(6)]]; nackenschutz(k, behang or c, .15, .4, weit=.02); (rohr_pelz(k, pelz) if pelz else reifband(k, M_GOLD, .108, .093, .018)); rohr(k, busch, [(0, .25, 0, .012, .012), (0, .3, 0, .034, .034), (0, .36, -.01, .03, .03), (0, .4, -.02, .004, .004)], 9, 3, mt(busch), fold=lambda t, h: 1 + .1 * math.cos(h * 5))
def wimpel66(k, C=(T, KREME, T), h=.72, y0=.3):
    """Drei Wimpel am Rücken, Zeichen der Panzerreiter"""
    with wichtig(k):
        for x, c, l in zip((-.09, 0, .09), C, (0, .1, 0)):
            a = x * 1.3; X, Y = x + math.sin(a) * (h + l), y0 + h + l; rohr(k, WEIN, [(x, y0, -.13, .009, .009), (X, Y, -.17, .007, .007)], 6, 1); kugel(k, M_GOLD, (X, Y + .01, -.17), .016, 6); [platte(k, c, [(0, 0), (0, -.15), (.19, -.06)], .008, (X, Y - .02, -.17 + q_ * .004), (0, 0 if q_ > 0 else 0, 0), m=mt(c)) for q_ in (1,)]
def rohrschild(r=.15, a=T, b=KREME): return lambda k, H: (schild(k, (-.045, H[1] - .01, H[2] + .055), 'rund', (r, r), farben=muster('ringe', a, b, WEIN), rand=LACK, wolb=.05, buckel=M_GOLD), None)
def fest66(k): stiefelbeine(k, WEIN, LACK, TUERK)
def gabel66(k, H, art='lunte', holz=HOLZ, z=None):
    """Gabelbüchse: lange Büchse mit zwei Antilopenhörnern als Stütze"""
    gewehr(k, H, art, holz, z or M_GOLD)
    with k.at(H), wichtig(k): rohr(k, LED2, [(0, -.005, .27, .022, .03), (0, -.005, .31, .022, .03)], 7, 1, up=(0, 1, 0)); [rohr(k, 0x2a2422, [(s * .012, -.01, .29, .013, .013), (s * .045, -.05, .37, .012, .012), (s * .06, -.06, .5, .008, .008), (s * .05, -.03, .6, .003, .003)], 6, 3) for s in (1, -1)]; rohr(k, WEIN, [(0, -.03, .29, .016, .016), (0, -.1, .285, .024, .018), (0, -.13, .285, .005, .005)], 7, 2)
# ---------- Fußvolk ----------
def lhasa(k, stufe=0):
    """Speerträger aus Lhasa: Chuba mit Lammfell, Rohrschild; aufgewertet Lamellenpanzer und Helm"""
    chuba(k, T if not stufe else WEIN, LAMM if not stufe else FUCHS, aermel=not stufe)
    if stufe: lamellen(k, STAHL2, T, schurz=True)
    dolch(k); fest66(k); kopf(k, HO, None, None if not stufe else 'schnurr', haare=False); helm66(k) if stufe else fuchs(k); arme(k, 'steht', W(lambda k, H: stange(k, H, 'lang', 1.2, .33, holz=0x8a4a30, quaste=WEIN)), rohrschild(), c=T if not stufe else WEIN, auf=LAMM if not stufe else FUCHS, haut=HO, w=1.06)
def kham(k):
    """Kham-Schwertkämpfer: roter Zopfkranz, freie Schulter, breites gerades Schwert, Türkise"""
    nackt(k, HB, None); chuba(k, WEIN, FUCHS, guert=T, kragen=False, hemd_=None) if 0 else None; schoss(k, WEIN, .07, .16, .29, 8, .05, FUCHS); rohr(k, FUCHS, [(0, .06, 0, .15, .13), (0, .07, 0, .172, .15), (0, .1, 0, .165, .144)], 18, 1, fold=lambda t, h: 1 + .035 * math.cos(h * 11)); hemd(k, T, 1.06, 1.08, unten=.28); fellumhang(k, FUCHS, .3, False); schaerpe(k, OCK); riemen(k, 1, LED2, .04); [kugel(k, TUERK if i % 2 else 0xc8402f, (math.sin(a) * .07, .485 - .05 * math.cos(a), .075 + .03 * math.cos(a)), .015, 7) for i, a in enumerate((-.9, -.45, 0, .45, .9))]; dolch(k); fest66(k); kopf(k, HB, None, 'schnurr', haare=False); zopfkranz(k); arme(k, 'steht', W(lambda k, H: schwert(k, H, .54, 'gerade', parier=M_GOLD, griff_=WEIN, an=.55)), rohrschild(.13, WEIN, OCK), c=HB, haut=HB, schiene=LED2, w=1.06)
def kongpo(k, stufe=0):
    """Kongpo-Bogner: ärmelloser Fellüberwurf, gekrempelter Hut, langer Bogen; aufgewertet Schuppenweste und Fuchsmütze"""
    kimono(k, KREME, WEIN, None, LED2, .12); fellweste(k, YAKF if not stufe else FUCHS, .2, .05); rohr(k, T, [(0, .262, 0, .125, .11), (0, .3, 0, .125, .11)], 18, 1, 't'); [rohr(k, c, [(0, y, 0, .132, .118), (0, y + .02, 0, .132, .118)], 18, 1, mt(c)) for y, c in ((.215, T), (.4, T))]
    if stufe: schuppen(k, STAHL2, T, .31, .48, 4)
    koecher(k, n=8); fest66(k); kopf(k, HO, None, None, haare=False); fuchs(k, T, LAMM) if stufe else filzhut(k, WOLLE, T, .15); arme(k, 'bogen', pfeil, lambda k, H: langbogen(k, H, L=.4, c=0x5a3a28, band=T), c=KREME if not stufe else T, auf=WEIN, haut=HO, schiene=LED2)
def ladakh(k):
    """Ladakh-Bogner: hoher Zylinderhut mit Ohrklappen, langer Wollmantel, Hornbogen"""
    chuba(k, T, KREME, .03, OCK, WEIN, False, False); umhang(k, LAMM, .3, kragen=False); koecher(k, n=7); fest66(k); kopf(k, HO, None, 'schnurr', haare=False)
    with im_kopf(k): dreh(k, [WEIN, T, T, OCK, OCK], [(.092, .11), (.094, .135), (.1, .25), (.106, .262), (.09, .275), (0, .27)], 16); [platte(k, LAMM, [(-.03, 0), (.03, 0), (.045, .09), (0, .12), (-.03, .08)], .014, (s * .1, .1, .0), (0, s * 1.2, -s * .35)) for s in (1, -1)]
    arme(k, 'bogen', pfeil, W(lambda k, H: hornbogen(k, H, .36)), c=T, auf=KREME, haut=HO)
def siedler(k, frau=0):
    """Hirte mit Filzhut und Trage; aufgewertet Bäuerin mit gestreifter Schürze und Türkisschmuck"""
    if frau:
        chuba(k, 0x4a3038, WEIN, .0, None, T, False, False); guertel(k, M_GOLD); n = 7; [platte(k, c, [(-.011, -.11), (.011, -.11), (.0095, .11), (-.0095, .11)], .01, (-.066 + .022 * i, .165, .147 - .5 * abs(i - 3) ** 2 * .0022), (-.2, (i - 3) * .09, 0), m=mt(c)) for i, c in enumerate((T, KREME, WEIN, OCK, TUERK, KREME, T))]; [kugel(k, TUERK if i % 2 else 0xc8402f, (math.sin(a) * .065, .47 - .05 * math.cos(a), .085 + .025 * math.cos(a)), .016, 7) for i, a in enumerate((-.9, -.45, 0, .45, .9))]; fest66(k); kopf(k, HAUT_OLIV, None, None, haare=False); haar(k, 'zopf', HAAR_OST)
        with im_kopf(k): reifband(k, WEIN, .118, .086, .024); [kugel(k, TUERK if i % 2 == 0 else OCK, (math.sin(a) * .094, .132, math.cos(a) * .096), .014, 6) for i, a in enumerate((-1.2, -.6, 0, .6, 1.2))]
        arme(k, 'haengt', None, None, c=T, auf=KREME, haut=HAUT_OLIV)
    else: chuba(k, WOLLE, LAMM, .1, T, KREME); riemen(k, 1, T, .05); rohr(k, 0xb98a4a, [(0, .24, -.19, .07, .055), (0, .44, -.2, .1, .08), (0, .45, -.2, .085, .065)], 11, 1); [kugel(k, 0x6a4a34, (x, .455, -.2 + z), .032, 6) for x, z in ((.04, .02), (-.04, 0), (0, -.03))]; fest66(k); kopf(k, HB, None, None, haare=False); filzhut(k, 0x94755a, T, .175); arme(k, 'haengt', None, None, c=KREME, auf=WOLLE, haut=HB)
def gyantse(k):
    """Gabelbüchsenschütze aus Gyantse: blauer Mantel, Fuchsmütze, Büchse mit Hornstütze"""
    chuba(k, T, FUCHS, .07, OCK, WEIN); patronengurt(k, 1, LED2, 0xe6cf9a); pulverhorn(k); fest66(k); kopf(k, HO, None, 'schnurr', haare=False); fuchs(k, WEIN, FUCHS); arme(k, 'gewehr', lambda k, H: gabel66(k, H), None, c=T, auf=FUCHS, haut=HO)
def changtang(k):
    """Jäger der Changtang-Steppe: zottiger Yakfellmantel, breiter Filzhut, lange Gabelbüchse"""
    kimono(k, KREME, WEIN, None, T, .14); fellweste(k, YAKF, .16, .1); fellumhang(k, 0x5a463a, .36, True); pulverhorn(k); tasche(k, 1); fest66(k); kopf(k, HB, None, 'voll', haare=False); filzhut(k, YAKF, T, .17); arme(k, 'gewehr', lambda k, H: gabel66(k, H, 'jezail'), None, c=YAKF, auf=T, haut=HB, w=1.06)
def steinwerfer(k):
    """Steinlawinenwerfer: Zopfkranz, Lederschurz, Korb voller Steine, Feuertopf"""
    kimono(k, KREME, T, None, WEIN, .12); hemd(k, T, 1.1, 1.12, unten=.3); schuerze(k, 0x6a4030, .08, .12, .24, .132); riemen(k, 1, LED2, .04); rohr(k, 0x9a7444, [(0, .24, -.18, .08, .06), (0, .43, -.19, .105, .08), (0, .44, -.19, .09, .066)], 11, 1); [kugel(k, 0x8f8b88 if i % 2 else 0xa8a29a, (x, .45 + .01 * i, -.19 + z), .038, 6) for i, (x, z) in enumerate(((.045, .02), (-.045, 0), (0, -.03), (0, .03)))]; fest66(k); kopf(k, HB, None, 'voll', haare=False); zopfkranz(k, T); arme(k, 'wurf', lambda k, H: topf(k, H, 0x8a5a3a, T, .058), None, c=KREME, auf=LED2, haut=HB, schiene=LED2, w=1.06)
def handkanone(k):
    """Schütze mit schwerer Handkanone: Bronzelauf mit Hörnerstütze, Lammfellkappe"""
    def rohr_(k, H):
        gabel66(k, H, 'buechse', HOLZ2)
        with k.at((H[0] + .005, H[1] + .03, H[2])): rohr(k, M_BRONZE, [(0, 0, .05, .038, .038), (0, 0, .2, .042, .042), (0, 0, .34, .05, .05), (0, 0, .39, .066, .066), (0, 0, .41, .066, .066), (0, 0, .412, .044, .044)], 12, 1, up=(0, 1, 0)); scheibe(k, 0x1d1815, (0, 0, .412), .043, .002); [rohr(k, c, [(0, 0, z, .05, .05), (0, 0, z + .025, .05, .05)], 12, 1, mt(c), up=(0, 1, 0)) for z, c in ((.1, T), (.24, M_GOLD))]
    chuba(k, WEIN, LAMM, .08, T, KREME); patronengurt(k, -1, LED2, M_BRONZE); fest66(k); kopf(k, HO, None, 'voll', haare=False); lammhut(k, T); arme(k, 'gewehr', W(rohr_), None, c=WEIN, auf=LAMM, haut=HO, w=1.06)
def sprenger(k):
    """Sprengmeister: kurze Felljacke, Filzhut, Pulverfass mit Yakhautbezug"""
    kimono(k, WOLLE, KREME, None, WEIN, .14); fellweste(k, 0x8a6a4c, .25, .08); riemen(k, 1, T, .06); fest66(k); kopf(k, HB, None, 'schnurr', haare=False); lammhut(k, WEIN); arme(k, 'fass', None, None, c=WOLLE, auf=T, haut=HB, hand=LED2); pulverfass(k, c=0x6a4634, reif_=M_BRONZE)
def traeger(k):
    """Bannerträger: große Fahne mit Schneeberg, Yakschweif an der Spitze, bunte Zungen"""
    def f66(k, H):
        b = schaft(k, H, 1.38, .24, WEIN, .015); x, y, z = b; w, h = .5, .42; zz = lambda u: z + .03 * math.sin(u * 5); rohr(k, YAKF, [(x, y + .02, z, .02, .02), (x, y - .01, z, .055, .055), (x, y - .1, z, .06, .06), (x, y - .17, z, .015, .015)], 11, 3, fold=lambda t, a: 1 + .12 * math.cos(a * 5)); dreh(k, M_GOLD, [(.014, 0), (.035, .05), (.004, .17)], 9, p=(x, y + .01, z)); Y = y - .2
        tuch(k, T, lambda u, v: (x - .01 - w * u, Y - h * v, zz(u)), 7, 5); [tuch(k, KREME, lambda u, v: (x - .01 - w * u, Y - h * (a0 + (a1 - a0) * v), zz(u) + o * .006), 7, 1) for a0, a1 in ((0, .09), (.91, 1)) for o in (1, -1)]
        for i, c in enumerate(F5[:4]): tuch(k, c, lambda u, v: (x - .01 - w * (i + u) / 4 - .02 * v, Y - h - .12 * v, zz((i + u) / 4) + .01 * v), 2, 2)
        for q_ in (1, -1):
            with k.at((x - .01 - w / 2, Y - h * .55, zz(.5) + q_ * .016), 0 if q_ > 0 else PI): [platte(k, c, P, .008, (0, 0, .004 * i)) for i, (c, P) in enumerate(((OCK, [(math.sin(a) * .055, .05 + math.cos(a) * .055) for a in [-i / 9 * TAU for i in range(9)]]), (WEISS, [(-.17, -.1), (.17, -.1), (.03, .09), (-.01, .05), (-.05, .1)]), (0xcfd6e0, [(.0, -.1), (.17, -.1), (.03, .09)])))]
    chuba(k, OCK, FUCHS, .05, WEIN, WEIN, False); lamellen(k, M_GOLD, WEIN, schurz=False); fest66(k); kopf(k, HO, None, None, haare=False); spitzbart(k, .07); fuchs(k, T, FUCHS); arme(k, 'steht', W(f66), None, c=OCK, auf=FUCHS, haut=HO)
def heiler(k):
    """Heilkundiger: weißer Mantel mit weinrotem Saum, Kräuterstab, Bücherrolle am Gürtel"""
    def stab(k, H): b = schaft(k, H, .74, .24, HOLZ, .013); dreh(k, [M_GOLD, M_GOLD], [(.02, -.02), (.035, .01), (.02, .03)], 10, p=tuple(b)); kugel(k, LICHT, (b.x, b.y + .07, b.z), .042, 9); [rohr(k, 0x5f8f4a, [(b.x, b.y - .02, b.z, .006, .006), (b.x + math.sin(a) * .05, b.y + .03, b.z + math.cos(a) * .05, .014, .005), (b.x + math.sin(a) * .07, b.y + .09, b.z + math.cos(a) * .07, .002, .002)], 5, 2) for a in (0, 2.1, 4.2)]
    chuba(k, WEISS, WEIN, .0, T, WEIN, False, False); riemen(k, 1, T, .08); rohr(k, OCK, [(.1, .2, .06, .03, .03), (.13, .3, .05, .03, .03)], 8, 1); fest66(k); kopf(k, HO, None, None, haare=False); spitzbart(k, .1, 0xe8e4da); lammhut(k, WEIN); arme(k, 'locker', stab, korb, c=WEISS, auf=T, haut=HO)
def songtsen(k):
    """Leibwache Songtsen Gampos: goldene Lamellen, hoher Brokathut, Wimpel am Rücken"""
    chuba(k, WEIN, M_GOLD, .06, None, KREME, False, False); lamellen(k, M_GOLD, T, schurz=True); schulterkragen(k, FUCHS, .15, .42, 9); guertel(k, LACK); wimpel66(k, (T, OCK, T), .6); fest66(k); kopf(k, HO, None, 'schnurr', haare=False)
    with im_kopf(k): dreh(k, [T, T, M_GOLD, WEIN, M_GOLD], [(.095, .11), (.1, .2), (.106, .215), (.092, .23), (.03, .28), (0, .33)], 16); rohr_pelz(k, FUCHS, .122, .096, .026); scheibe(k, M_GOLD, (0, .17, .1), .028, .01)
    arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', WEIN, M_GOLD), None, c=WEIN, auf=FUCHS, haut=HO, schiene=M_GOLD, beide=lambda k, s: schulterband(k, s, M_GOLD, T))
def passwacht(k):
    """Schütze am Pass: grauer Wollmantel, Filzhut, zwei Patronengurte, Repetierbüchse"""
    chuba(k, 0x8a8078, LAMM, .1, T, KREME, False); patronengurt(k, 1, LED2); patronengurt(k, -1, LED2); rolle(k, 0, T); fest66(k); kopf(k, HO, None, 'schnurr', haare=False); filzhut(k, WOLLE, T, .165); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier', HOLZ), None, c=0x8a8078, auf=LAMM, haut=HO)
def langhorn(k):
    """Langhornbläser: meterlanges Kupferhorn mit goldenen Ringen auf einem kleinen Gestell"""
    chuba(k, WEIN, LAMM, .04, T, OCK, False); umhang(k, T, .34); fest66(k); kopf(k, HO, None, None, haare=False); lammhut(k, OCK)
    for n, s in (('armR', 1), ('armL', -1)):
        with k.part(n, (s * SX, SHO, 0)): arm(k, s, (s * .035, -.1, .08), (-s * .1, -.05 - .03 * s, .2 + .06 * s), c=WEIN, auf=LAMM, haut=HO)
    with wichtig(k):
        P = [(.0, .565, .125, .02), (0, .55, .17, .013), (0, .4, .6, .03), (0, .27, 1.0, .046), (0, .16, 1.32, .068), (0, .1, 1.5, .11), (0, .095, 1.515, .11), (0, .1, 1.5, .088)]; L = lambda x, y, z: (x, y, z); rohr(k, 0xb8663a, [(*L(x, y, z), r, r) for x, y, z, r in P], 14, 2, 'v', up=(0, 1, 0)); scheibe(k, 0x1d1512, L(0, .112, 1.47), .08, .004, -.3)
        for t, w in ((.17, .02), (.45, .03), (.78, .042), (1.12, .058), (1.36, .08)): y = .55 - .34 * (t - .17); rohr(k, M_GOLD, [(*L(0, y + .003, t - .016), w, w), (*L(0, y - .003, t + .016), w, w)], 12, 1, up=(0, 1, 0))
        [rohr(k, WEIN, [(*L(s * .1, -.04, 1.3), .014, .014), (*L(-s * .03, .16, 1.27), .012, .012)], 6, 1) for s in (1, -1)]
    with wichtig(k), k.at((-.087, .36, .27)): tuch(k, T, lambda u, v: (.087 - .1 + .2 * u, .14 - .24 * v + .03 * math.sin(u * 3), .27 + .012 * math.sin(v * 5)), 4, 4); [platte(k, KREME, [(-.1, 0), (.1, 0), (.1, .03), (-.1, .03)], .01, (.087, -.1, .27))]; rohr(k, M_GOLD, [(-.02, .15, .27, .008, .008), (.19, .15, .27, .008, .008)], 5, 1)
# ---------- Reiter ----------
def ross(k, c, m, dec=T, saum=KREME, stirn=False): pferd(k, c, m); decke(k, WEIN, OCK, .21, 0, .12, -.24); decke(k, dec, saum, .15, 0, .09, -.2); brustgurt(k, WEIN, M_GOLD, WEIN); stirn and rossstirn(k, M_GOLD); sattel(k, LED2)
def amdo(k, stufe=0):
    """Amdo-Reiter: Chuba und Fuchsmütze, Speer, Rohrschild; aufgewertet Lamellenpanzer und Helm"""
    ross(k, 0x8a5636 if not stufe else 0x5a4034, 0x2a1e18, T, KREME if not stufe else M_GOLD); reitbeine(k, WEIN, LACK, TUERK)
    with sitz(k): chuba(k, T if not stufe else WEIN, LAMM if not stufe else FUCHS, .19, WEIN, KREME, False); stufe and lamellen(k, STAHL2, T, schurz=False); kopf(k, HO, None, None if not stufe else 'schnurr', haare=False); helm66(k, STAHL2, T) if stufe else fuchs(k, T, FUCHS)
    arme_reiter(k, 'reiter', W(lambda k, H: stange(k, H, 'lang', 1.15, .34, holz=0x8a4a30, quaste=WEIN)), rohrschild(.135), c=T if not stufe else WEIN, auf=LAMM if not stufe else FUCHS, haut=HO)
def tsang(k):
    """Panzerreiter aus Tsang: Lamellen von Kopf bis Knie, drei Wimpel am Rücken, lange Lanze"""
    ross(k, 0xded5c8, 0x9a9086, T, M_GOLD, True); reitbeine(k, WEIN, LACK, STAHL2)
    with sitz(k): chuba(k, WEIN, FUCHS, .19, None, KREME, False, False); lamellen(k, STAHL2, WEIN, schurz=False); schulterkragen(k, T, .152, .43, 0, M_GOLD); scheibe(k, M_GOLD, (0, .4, .122), .045, .012); wimpel66(k); kopf(k, HO, None, 'voll', haare=False); helm66(k, STAHL2, T, STAHL2)
    arme_reiter(k, 'reiter', W(lambda k, H: stange(k, H, 'lang', 1.3, .36, holz=WEIN, quaste=T, s=1.1)), rohrschild(.13, T, M_GOLD), c=WEIN, auf=STAHL2, haut=HO, schiene=STAHL2, beide=lambda k, s: schulterband(k, s, STAHL2, WEIN))
def spaeher(k):
    """Kundschafter: helles Pony, Lammfellkappe, Muschelhorn"""
    pferd(k, 0xd8bd94, 0x5a4030); decke(k, T, KREME, .15); satteltaschen(k); sattel(k, LED2); reitbeine(k, WOLLE, LACK)
    with sitz(k): chuba(k, 0x8a6a4c, LAMM, .2, T, KREME, False); kopf(k, HB, None, None, haare=False); lammhut(k, T)
    arme_reiter(k, 'zuegel', lambda k, H: horn(k, H, 0xf2e8d8, M_GOLD, 1.25), None, c=0x8a6a4c, auf=LAMM, haut=HB)
def pony(k):
    """Ponyreiter mit kurzer Gabelbüchse: breiter Filzhut, roter Mantel"""
    ross(k, 0x6a4632, 0x1f1612, T, OCK); holster(k); reitbeine(k, WOLLE, LACK, TUERK)
    with sitz(k): chuba(k, WEIN, LAMM, .19, T, KREME, False); patronengurt(k); kopf(k, HO, None, 'schnurr', haare=False); filzhut(k, WOLLE, T, .165)
    arme_reiter(k, 'gewehr', lambda k, H: gabel66(k, H, 'karabiner', HOLZ2), None, c=WEIN, auf=LAMM, haut=HO)
def spiegel(k):
    """Spiegelbrust-Reiter: vier polierte Stahlspiegel über dem Kettenhemd, weißer Helmbusch, Breitschwert"""
    pferd(k, 0x3a302c, 0x15100e); panzerdecke(k, 0x9aa3b2, 0x77808f); decke(k, T, M_GOLD, .16, 0, .1, -.2, quasten=WEIN); rossstirn(k, STAHL2); sattel(k, LED2); reitbeine(k, T, LACK, STAHL2)
    with sitz(k):
        hemd(k, T); schoss(k, T, .19, .145, .285, 6, .03, FUCHS); kettenhemd(k, KETTE, .24); schulterkragen(k, T, .15, .44, 0, M_GOLD); riemen(k, 1, WEIN, .03); riemen(k, -1, WEIN, .03); dreh(k, [M_GOLD, 0xdfe5ee, 0xf4f7fb], [(.078, 0), (.076, .012), (.062, .016), (0, .026)], 16, p=(0, .385, .112), r=(PI / 2, 0, 0)); [dreh(k, [M_GOLD, 0xdfe5ee], [(.045, 0), (.04, .012), (0, .018)], 12, p=(s * .1, .37, .07), r=(PI / 2, 0, s * .0)) for s in (1, -1)]; kopf(k, HO, None, 'voll', haare=False); helm66(k, 0xb9c2cf, WEISS, KETTE)
    arme_reiter(k, 'reiter', W(lambda k, H: schwert(k, H, .58, 'gerade', parier=M_GOLD, griff_=WEIN, an=.4)), rohrschild(.13, T, KREME), c=T, auf=KETTE, haut=HO, schiene=STAHL2, beide=lambda k, s: schulterband(k, s, STAHL2, T))
def lamellenreiter(k):
    """Lamellenreiter: Ross und Mann ganz in Lamellen, Banner in Spielerfarbe, Lanze mit Yakquaste"""
    pferd(k, 0xe3dcd0, 0xb8ada0); panzerdecke(k, STAHL2, 0x6c7585); decke(k, T, M_GOLD, .17, 0, .1, -.22, quasten=WEIN); rossstirn(k, M_GOLD); brustgurt(k, WEIN, M_GOLD, WEIN); sattel(k, LED2); reitbeine(k, STAHL2, LACK, STAHL2)
    with sitz(k): hemd(k, WEIN); schoss(k, STAHL2, .18, .15, .285, 0, .0, WEIN); lamellen(k, 0x8f99a8, WEIN, schurz=False); schulterkragen(k, FUCHS, .152, .43, 9); scheibe(k, M_GOLD, (0, .39, .122), .05, .014); wimpel66(k, (T, T, T), .8); kopf(k, HO, None, 'voll', haare=False); helm66(k, 0x8f99a8, WEIN, 0x6c7585, FUCHS)
    arme_reiter(k, 'reiter', W(lambda k, H: stange(k, H, 'breit', 1.3, .36, holz=LACK, quaste=YAKF, s=1.1)), None, c=WEIN, auf=STAHL2, haut=HO, schiene=STAHL2, beide=lambda k, s: schulterband(k, s, 0x8f99a8, WEIN))
def yakreiter(k):
    """Yakreiter: zwei Mann auf einem zottigen Yak, vorn der Lenker, hinten der Bogenschütze"""
    z_ = lambda t, h: 1 + .07 * math.cos(h * 9 + t * 7); rohr(k, YAKF, [(0, .5, -.56, .05, .07), (0, .5, -.5, .17, .2), (0, .49, -.3, .22, .25), (0, .5, -.05, .23, .26), (0, .55, .16, .23, .29), (0, .56, .32, .17, .22), (0, .55, .42, .09, .13)], 20, 3, 'v', (.9, 1.12), up=(0, 1, 0), fold=z_)
    n = q(26, 12); R = lambda j, i: (lambda a, t: (math.sin(a) * (.235 + .02 * t), .46 - .33 * t - .03 * (i % 2) * t, -.06 + math.cos(a) * (.46 + .01 * t)))(i / n * TAU, j / 2); gitter(k, [[R(j, i) for i in range(n)] for j in range(3)], lambda j, i: (YAKF, .8 + .25 * ((i + j) % 2)), beide=True)      # Fellvorhang
    rohr(k, YAKF, [(0, .56, -.52, .03, .03), (0, .5, -.64, .05, .05), (0, .34, -.69, .07, .07), (0, .2, -.68, .06, .06), (0, .12, -.66, .01, .01)], 10, 3, 'v', fold=lambda t, h: 1 + .12 * math.cos(h * 5))
    for i, (s, z) in enumerate(((1, .247), (-1, .247), (1, -.353), (-1, -.353))):
        with k.part(f'leg{i}', (s * .12, .25, z)), k.at((0, -.06, 0)): k.gleich = 1; rohr(k, YAKF, halb([(0, .1, 0, .08, .09), (0, 0, 0, .07, .08), (0, -.08, 0, .055, .06), (0, -.13, 0, .05, .055)]), 10, 2, 'v', (1, .8)); rohr(k, 0x1a1412, halb([(0, -.12, 0, .05, .055), (0, -.16, .006, .055, .062), (0, -.19, .01, .058, .066)]), 10, 1, 'v'); k.gleich = 0
    with k.part('head', (0, .57, .36)), k.at((0, .036, .138)):
        rohr(k, YAKF, [(0, .02, -.1, .13, .16), (0, .04, .0, .13, .15), (0, -.02, .1, .1, .12), (0, -.12, .19, .07, .08), (0, -.19, .25, .06, .06), (0, -.21, .28, .03, .03)], 16, 3, 'v', (1, 1.1), up=(0, 1, 0)); rohr(k, 0xa39384, [(0, -.17, .235, .064, .062), (0, -.2, .27, .055, .05), (0, -.215, .29, .02, .02)], 12, 1, up=(0, 1, 0)); rohr(k, tint(YAKF, 1.25), [(0, .15, .04, .09, .05), (0, .1, .12, .075, .035), (0, .0, .165, .03, .012)], 12, 2, fold=lambda t, h: 1 + .12 * math.cos(h * 6))
        for s in (1, -1):
            with wichtig(k): rohr(k, 0xd8cdb8, [(s * .08, .12, .03, .038, .038), (s * .2, .13, .07, .034, .034), (s * .3, .2, .1, .026, .026), (s * .32, .32, .07, .016, .016), (s * .29, .41, .03, .003, .003)], 9, 3, 'v', (1.05, .8))
            kugel(k, 0x120c08, (s * .088, .02, .11), (.014, .016, .016), 7); rohr(k, YAKF, [(s * .11, .06, .0, .02, .03), (s * .19, .03, -.02, .035, .016), (s * .24, .0, -.02, .006, .006)], 7, 2)
        rohr(k, WEIN, [(0, -.09, .165, .082, .09), (0, -.075, .15, .086, .094)], 14, 1, up=(0, 1, 0)); scheibe(k, M_GOLD, (0, .06, .155), .03, .012, -.7); kugel(k, M_GOLD, (0, -.19, .05), (.035, .04, .035), 9)
    P = lambda u, t, o=0.: (lambda a: (math.sin(a) * (.245 + o), .52 + math.cos(a) * (.27 + o) - max(0, abs(a) - 1.5) * .12, -.4 + .62 * t))((u - .5) * 3.9); m = q(18, 8); gitter(k, [[P(i / m, j / 4) for i in range(m + 1)] for j in range(5)], lambda j, i: (T, 1.05 - .3 * abs(i / m - .5)), False, (0, 1, 0), True); [gitter(k, [[P(i / m, v, .008) for i in range(m + 1)] for v in V], lambda j, i: OCK, False, (0, 1, 0), True) for V in ((0, .09), (.91, 1))]; [gitter(k, [[P(u, j / 4, .008) for u in U] for j in range(5)], lambda j, i: OCK, False, (1 if U[0] > .5 else -1, 0, 0), True) for U in ((0, .05), (.95, 1))]
    for s in (1, -1):
        for z, c in ((.1, WEIN), (-.34, WOLLE)): rohr(k, c, [(s * .05, .8, z, .06, .06), (s * .18, .77, z + .07, .055, .055), (s * .26, .62, z + .1, .044, .046)], 9, 2, mt(c)); rohr(k, LACK, [(s * .26, .64, z + .1, .044, .046), (s * .275, .47, z + .08, .036, .04), (s * .28, .43, z + .1, .036, .03), (s * .28, .415, z + .17, .016, .012)], 8, 1)
        rohr(k, 0xa97a48, [(s * .2, .5, -.5, .05, .07), (s * .23, .59, -.5, .055, .08), (s * .19, .68, -.5, .05, .07)], 9, 1)
    leute(k, (0, .53 + .22, .1), 0, lambda k: (chuba(k, WEIN, LAMM, .22, T, KREME, False), kopf(k, HO, None, 'voll', haare=False), fuchs(k, T, FUCHS)), 'zuegel', lambda k, H: stange(k, H, 'blatt', .9, .25, holz=0x8a4a30, quaste=WEIN), None, .94, c=WEIN, auf=LAMM, haut=HO)
    leute(k, (-.01, .52 + .22, -.36), .2, lambda k: (chuba(k, T, FUCHS, .22, OCK, WEIN, False), lamellen(k, STAHL2, WEIN, schurz=False), koecher(k, n=7), kopf(k, HB, None, 'schnurr', haare=False), helm66(k, STAHL2, T)), 'bogen', pfeil, W(lambda k, H: hornbogen(k, H, .36)), .94, lebend='RL', c=T, auf=FUCHS, haut=HB)
FIG = volk((), u_spear_f66=lhasa, u_spear_f66_1=lambda k: lhasa(k, 1), u_sword_f66=kham, u_archer_f66=kongpo, u_archer_f66_1=lambda k: kongpo(k, 1), u_xbow_v66=ladakh, u_worker_f66=siedler, u_worker_f66_1=lambda k: siedler(k, 1), u_knight_f66=tsang, u_rider_f66=amdo, u_rider_f66_1=lambda k: amdo(k, 1), u_scout_f66=spaeher, u_drag_f66=pony, u_cuir_v66=spiegel,
    u_musk_v66=gyantse, u_skirm_v66=changtang, u_gunner_f66=handkanone, u_gren_v66=steinwerfer, u_keg_f66=sprenger, u_banner_f66=traeger, u_healer_f66=heiler, u_guard_v66=songtsen, u_rep_f66=passwacht, u_f66=lamellenreiter, u_sp66a_v66=yakreiter, u_sp66b_v66=langhorn)
FIG = {n: mager(f) for n, f in FIG.items()}
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(66, FIG)
