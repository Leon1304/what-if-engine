# Neuer Bildstil: Truppen der Zulu (Volk 13) aus stilkit.py: Fellschurze, weiße Rinderschwanz-Büschel an Arm und Bein, mannshohe Ovalschilde aus Rindsleder, Stirnbänder aus Otterfell mit Federn, Kopfringe der Veteranen, Perlenschmuck
#   Blender -b --factory-startup --python bannermark/blender/stilf_13.py [-- bild.png fern u_f13 …]      danach: node bannermark/tools/pack.mjs st13 sh13
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
from stilextra_ostasien import schwarzhaar
schwarzhaar(0x241a17); S.GOLD = M_GOLD; S.GRENZE[False] = (1740, 2530); HD, HT, HB = HAUT_DUNKEL, HAUT_TIEF, (.5, .5 * .62 * .62, 0.)
WEIS, KN, ROTE, OCKER, LEO, OTTER, RIND, BRAUNF = 0xf3ead6, 0x2c2420, 0xb5392c, 0xe2ab33, 0xc99f62, 0x5a3c28, 0xe9dcc4, 0x7a4a2c
def wicht(k, f):
    with wichtig(k): f()
def graubart(k, haut):
    """Kopf eines alten Kriegers mit grauem Bart"""
    alt = list(S.HAAR); schwarzhaar(0xa9a29a); kopf(k, haut, None, 'voll', haare=False); S.HAAR[:] = alt
def ringe(k, C, P, n=16, dy=.055):
    """Kopfbedeckung aus Ringen, jede Farbe mit eigenem Stoff"""
    for i, c in enumerate(C): dreh(k, c, [(r, y + dy) for r, y in P[i:i + 2]], n, mt(c))
def bein(k, i, f):
    """Zeichnet f(k, s) in das Bein i, Maß wie in barfuss()"""
    s = (1, -1)[i]
    with k.part(f'leg{i}', (s * HX, HIP, 0)), k.at((0, 0, 0), 0, (.94, (HIP + UP) / HIP, 1)): f(k, s)
def zottel(k, c=WEIS, y=-.125, r=.045, l=.085, n=14):
    """Büschel aus Rinderschwänzen unter dem Knie"""
    for i in (0, 1): bein(k, i, lambda k, s: rohr(k, c, [(s * .004, y - l, .002, r * 1.45, r * 1.5), (s * .004, y - l * .55, .004, r * 1.35, r * 1.4), (s * .004, y, .006, r * 1.0, r * 1.05), (s * .004, y + .012, .006, r * .96, r)], n, 2, mt(c), (1.1, .8), fold=lambda t, h: 1 + (1 - t) * .13 * math.cos(h * 9)))
def armzottel(c=WEIS): return lambda k, s: rohr(k, c, [(s * .03, -.115, .0, .056, .058), (s * .024, -.075, 0, .058, .06), (s * .02, -.045, 0, .046, .048)], 12, 2, mt(c), (1.1, .8), fold=lambda t, h: 1 + (1 - t) * .14 * math.cos(h * 8))
def schurz(k, c=OTTER, c2=WEIS, vorn=None, y=.15):
    """Hüftschurz aus Fellschwänzen, hinten eine Rinderhaut"""
    schoss(k, c, y, .138, .285, 13, .13, None); rohr(k, c2, [(0, y + .022, .004, .135, .118), (0, y + .05, .003, .128, .112)], 26, 1, mt(c2), fold=lambda t, h: 1 + .12 * math.cos(h * 13 + .6)); rohr(k, c2, [(0, .272, 0, .106, .092), (0, .29, 0, .106, .092)], 20, 1, mt(c2)); vorn and wicht(k, lambda: platte(k, vorn, [(-.045, .06), (.045, .06), (.052, -.055), (0, -.085), (-.052, -.055)], .014, (0, .215, .122), (-.16, 0, 0), m=mt(vorn)))
def perlen(k, C=(T, WEIS, ROTE), r=.118, kreuz=False): perlenkragen(k, C, r); kreuz and [strang(k, c, [(-s * .085, .505, .05), (-s * .05, .43, .115), (s * .03, .35, .108), (s * .095, .29, .05)], .011, 6, mt(c)) for s, c in ((1, C[0]), (-1, WEIS))]
def stirn(k, c=OTTER, feder=None, ohr=True, h=.045):
    """Dickes Stirnband aus Otterfell, dazu Ohrklappen und Federn: feder = Liste (Farbe, Winkel, Länge, Neigung)"""
    with im_kopf(k):
        rohr(k, c, [(0, .1, -.002, .09, .092), (0, .122, -.001, .099, .101), (0, .122 + h, 0, .094, .096), (0, .13 + h, 0, .084, .086)], 18, 1, mt(c), (.85, 1.15), fold=lambda t, h_: 1 + .03 * math.cos(h_ * 11)); ohr and [platte(k, RIND if c != RIND else OTTER, [(-.026, .03), (.026, .03), (.032, -.05), (0, -.075), (-.032, -.05)], .012, (s * .096, .09, .012), (0, s * 1.5, 0)) for s in (1, -1)]
        for f, a, l, n in feder or (): federblatt(k, f, a, l, n)
def federblatt(k, c, a, l=.2, n=.35, y=.14, r=.085, b=.02):
    """Aufrechte Feder am Stirnband: a = Winkel ab vorn, n = Neigung nach außen"""
    s, z = math.sin(a), math.cos(a); rohr(k, c, [(s * (r + n * l * t), y + l * (t - .18 * n * t * t), z * (r + n * l * t), b * w, .007) for t, w in ((0, .35), (.35, .95), (.7, 1.1), (.92, .7), (1, .1))], 6, 2, mt(c), (.85, 1.15), up=(z, 0, -s))
def puschel(k, c=T, p=(0, .2, .05), r=.045): kugel(k, c, p, (r, r * .9, r), 9, mt(c))
def kopfring(k, c=KN, h=0.):
    """Isicoco: glatter dunkler Ring der verheirateten Männer"""
    with im_kopf(k): n = q(16, 9); rohr(k, c, [(math.sin(i / n * TAU) * .056, .176 + h, math.cos(i / n * TAU) * .058 - .004, .0155, .0155) for i in range(n + 1)], 7, 1, mt(c), up=(0, 1, 0)); rohr(k, tint(c, 1.6), [(0, .17, -.004, .05, .05), (0, .182, -.004, .03, .03)], 10, 1)
def fellschild(k, H, c=RIND, c2=T, g=(.135, .285), dy=.0, reiter=False):
    """Isihlangu: großer Schild mit Mittelstab, Schlitzreihen und Fellflecken"""
    p = (H[0] - .035, H[1] + dy, H[2] + .055); W, h = g
    schild(k, p, 'zulu', g, -.38, -.04, c, None, .032, None, (lambda k: None))
    with k.at(p, -.38, 1, -.04), wichtig(k):
        [platte(k, c2, [(x * W - .012, -h * .68), (x * W + .012, -h * .68), (x * W + .012, h * .68), (x * W - .012, h * .68)], .008, (0, 0, .026), m=mt(c2)) for x in (-.17, .17)]
        if q(1, 0): [platte(k, KN if c != KN else RIND, [(x * W + a * .03, y * h + b * .045) for a, b in ((-1, .4), (-.2, 1), (.9, .6), (1, -.5), (.1, -1), (-.8, -.7))], .008, (0, 0, .018)) for x, y in ((-.55, .28), (.56, .05), (-.52, -.34), (.45, -.52), (.4, .55))]
        rohr(k, HOLZ2, [(0, -h * 1.2, .032, .008, .008), (0, h * 1.22, .032, .008, .008)], 5, 1); kugel(k, WEIS, (0, h * 1.28, .032), (.02, .03, .02), 7)
def iklwa(k, H, L=.62): stange(k, H, 'breit', L, .2, band=None, s=1.15)
def isijula(k, H, n=1, L=.95): stange(k, H, 'lang', L, .3, band=T, quaste=WEIS); n > 1 and [stange(k, (H[0] + .02 * i, H[1] + .01, H[2] - .02 * i), 'lang', L * .94, .3, band=None, lehn=.02 + .1 * i) for i in range(1, n)]
def iwisa(k, H, L=.3): keule(k, H, L, 'knauf', 0x5a3320, 0x7a4a2a, .12)
def koerper_(k, haut, c=OTTER, c2=WEIS, vorn=None, perl=(T, WEIS, ROTE), kreuz=False, zot=WEIS): nackt(k, haut); schurz(k, c, c2, vorn); barfuss(k, haut); zot and zottel(k, zot); perlen(k, perl, kreuz=kreuz)
def leopard(k, l=.24, c=LEO):
    """Leopardenfell über den Schultern, Rang der Anführer"""
    fellumhang(k, c, l); q(1, 0) and wicht(k, lambda: [kugel(k, KN, p, (.014, .012, .007), 6) for p in ((.07, .44, -.128), (-.06, .42, -.13), (0, .36, -.137), (.08, .33, -.133), (-.085, .32, -.133), (.02, .47, -.125), (.118, .505, .06), (-.118, .505, .06), (-.036, .42, .122), (.036, .41, .122))])
def ak(c, **kw): return dict(c=c, haut=c, **kw)
def umkhonto(k, stufe=0):
    """Speerträger; aufgewertet mit Kreuzgurten, hoher Federkrone und Schild in Spielerfarbe"""
    haut = HD if not stufe else HT; koerper_(k, haut, OTTER if not stufe else LEO, WEIS, T, kreuz=bool(stufe)); kopf(k, haut, None, None if not stufe else 'voll', haare=False); haar(k, 'kraus', KN)
    stirn(k, OTTER if not stufe else LEO, [(WEIS, -.3, .17, .25), (T, .0, .2, .2), (WEIS, .3, .17, .25)] if not stufe else [(T, -1.1, .2, .5), (WEIS, -.55, .25, .4), (T, 0, .29, .2), (WEIS, .55, .25, .4), (T, 1.1, .2, .5)]); arme(k, 'steht', lambda k, H: stange(k, H, 'blatt' if not stufe else 'breit', 1.05, .32, quaste=WEIS), lambda k, H: fellschild(k, H, RIND if not stufe else T, T if not stufe else WEIS), beide=armzottel(), schiene=OCKER if stufe else ROTE, **ak(haut))
def iwisak(k, stufe=0):
    """Keulenkämpfer mit dunklem Schild; aufgewertet Leopardenfell und breite Stoßklinge"""
    haut = HT if not stufe else HD; koerper_(k, haut, BRAUNF, WEIS, ROTE if not stufe else T, (WEIS, T, WEIS)); stufe and leopard(k); kopf(k, haut, None, 'voll' if not stufe else None, haare=False); haar(k, 'kraus', KN) if not stufe else None
    stirn(k, RIND if not stufe else LEO, [(T, 2.6, .2, .5), (T, 3.14, .24, .5), (T, 3.7, .2, .5)] if not stufe else [(WEIS, -.5, .2, .3), (T, 0, .32, .15), (WEIS, .5, .2, .3)]); arme(k, 'steht', iwisa if not stufe else lambda k, H: schwert(k, H, .42, 'breit', STAHL, None, 0x7a4a2a), lambda k, H: fellschild(k, H, KN if not stufe else T, T if not stufe else WEIS, (.125, .25)), beide=armzottel(), schiene=OCKER, **ak(haut))
def werfer(k, stufe=0):
    haut = HB if not stufe else HD; koerper_(k, haut, RIND, T, None, (ROTE, WEIS, T)); riemen(k, 1, LED2, .034); kopf(k, haut, None, None, haare=False); haar(k, 'kraus', KN); stirn(k, T, [(WEIS, .9, .2, .5)] if not stufe else [(WEIS, -.9, .2, .5), (WEIS, .9, .2, .5), (KN, 0, .24, .2)], ohr=bool(stufe)); stufe and leopard(k, .2)
    koecher_(k); arme(k, 'steht', lambda k, H: isijula(k, H, 1, .7), lambda k, H: [stange(k, (H[0] + .025 * i, H[1], H[2] + .015 * i), 'lang', .58, .24, band=None, lehn=.03 + .07 * i) for i in range(2)], beide=armzottel(T if stufe else WEIS), schiene=ROTE, **ak(haut))
def koecher_(k):
    """Köcher aus Rindsleder mit drei Wurfspeeren auf dem Rücken"""
    rohr(k, BRAUNF, [(.06, .24, -.135, .03, .03), (-.03, .44, -.145, .04, .036), (-.05, .485, -.145, .042, .038)], 9, 2); [stange_(k, (-.05 + (i - 1) * .022, .47, -.145), (-.12 + (i - 1) * .05, .74, -.16)) for i in range(3)]
def stange_(k, a, b, c=STAHL): rohr(k, HOLZ, [(*a, .006, .006), (*b, .006, .006)], 5, 1); rohr(k, c, [(*b, .004, .004), (b[0] - .008, b[1] + .03, b[2], .015, .005), (b[0] - .022, b[1] + .09, b[2] - .004, .002, .002)], 5, 1)
def flinte(k):
    """Schütze mit Tauschmuskete: Schildchen auf dem Rücken, Patronentasche, Baumwollhemd offen"""
    koerper_(k, HD, OTTER, WEIS, T, zot=WEIS); fellweste(k, BRAUNF); patronengurt(k, 1, LED2); q(1, 0) and pulverhorn(k); tasche(k, 1); kopf(k, HD, None, None, haare=False); haar(k, 'kraus', KN); stirn(k, T, [(WEIS, -.35, .18, .25), (WEIS, .35, .18, .25)]); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete'), None, beide=armzottel(), schiene=ROTE, **ak(HD))
def jaeger_(k): koerper_(k, HT, LEO, KN, T, (OCKER, WEIS, T)); riemen(k, 1, LED2, .034); tasche(k, -1); rolle(k, 0, RIND); fellumhang(k, 0xb98a52, .2); kopf(k, HT, None, 'voll', haare=False); haar(k, 'kraus', KN); stirn(k, KN, [(0x6f8a4a, -.6, .2, .6), (OCKER, .0, .17, .5), (0x6f8a4a, .6, .2, .6)], False); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'buechse', HOLZ), None, beide=armzottel(OTTER), schiene=LED2, **ak(HT))
def vorderlader(k): koerper_(k, HT, OTTER, T, None, (T, WEIS, T)); uniformrock_(k, 0x9a3a2c); patronengurt(k, -1, LED2); q(1, 0) and pulverhorn(k); kopf(k, HT, None, 'voll', haare=False); stirn(k, OTTER, [(WEIS, 2.5, .2, .5), (T, 3.14, .24, .5), (WEIS, 3.8, .2, .5)], False); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', 0x7a3a24, M_GOLD), None, c=0x9a3a2c, auf=T, haut=HT)
def uniformrock_(k, c): hemd(k, c, 1.06, 1.08, unten=.285); [rohr(k, WEIS, [(x, .47, .09, .011, .006), (x, .39, .118, .011, .006), (x, .3, .112, .011, .006)], 5, 2) for x in (-.02, .02)]; guertel(k, LED2)
def isicoco(k):
    """Veteran mit Kopfring, Leopardenfell, weißem Schild auf dem Rücken, Büchse"""
    koerper_(k, HD, LEO, WEIS, T, (T, OCKER, T)); leopard(k, .2); patronengurt(k, 1, LED2); guertel(k, LED2); graubart(k, HD); haar(k, 'kurz', KN); kopfring(k); wicht(k, lambda: federb(k, [(T, 2.5, .26, .3), (T, 3.8, .26, .3)])); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ2, M_GOLD), None, beide=armzottel(), schiene=M_GOLD, w=1.04, **ak(HD))
def federb(k, L):
    with im_kopf(k): [federblatt(k, *a) for a in L]
def repetier(k): koerper_(k, HB, RIND, T, None, (WEIS, T, WEIS)); hemd(k, 0xd8c49a, 1.06, 1.08, unten=.28); patronengurt(k, 1, LED2); patronengurt(k, -1, LED2); guertel(k, LED2); kopf(k, HB, None, 'schnurr', haare=False); schlapphut(k, 0x8a6a44, T, WEIS, .15); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier'), None, c=0xd8c49a, auf=T, haut=HB)
def sprenger(k): koerper_(k, HT, KN, ROTE, T, (ROTE, OCKER, ROTE)); schuerze(k, LED2, .07, .08, .215, .126); kopf(k, HT, None, 'voll', haare=False); stirn(k, ROTE, [(T, -.5, .1, .5), (T, .5, .1, .5)], False); arme(k, 'fass', None, None, hand=LED2, **ak(HT)); pulverfass(k)
def isicholo(k, c=ROTE, c2=T):
    """Ausladender Hut der verheirateten Frauen"""
    with im_kopf(k): ringe(k, [c2, WEIS, c, c, tint(c, .8)], [(.088, .045), (.095, .066), (.1, .08), (.13, .14), (.15, .185), (.0, .19)], 18, .055)
def arbeiter(k, frau=0):
    """Hirte mit Fellschurz und Grashut; aufgewertet eine Frau mit Isicholo-Hut, Perlenschmuck und Umschlagtuch"""
    if frau: robe(k, 0x3a2f2c, WEIS, .06, T, guertel_=None); schaerpe(k, WEIS, False); perlenkragen(k, (T, WEIS, ROTE, OCKER), .15); barfuss(k, HD, None, M_GOLD); kopf(k, HD, None, None, haare=False); isicholo(k); arme(k, 'haengt', None, None, schiene=OCKER, **ak(HD))
    else: nackt(k, HB); schurz(k, BRAUNF, RIND, T); perlen(k, (T, WEIS), .1); riemen(k, 1, LED, .034); tasche(k, 1); barfuss(k, HB); kopf(k, HB, None, None, haare=False); kegelhut(k, STROH, .145, .1, LED2); arme(k, 'haengt', None, None, schiene=ROTE, **ak(HB))
def ross(k, c, m, d=T, saum=WEIS, fell=None): pferd(k, c, m); decke(k, d, saum, .2, 6, quasten=ROTE); brustgurt(k, LED2, None, WEIS); fell and wicht(k, lambda: [kugel(k, KN, (s * x, y, z), (.008, .016, .018), 5) for s in (1, -1) for x, y, z in ((.155, .4, -.12), (.158, .36, -.06), (.152, .42, .02))])
def reiter_(k, haut, rock=OTTER, perl=(T, WEIS, ROTE), oben=None): nackt(k, haut); schurz(k, rock, WEIS, None, .2); perlen(k, perl); oben and oben(k)
def spaeher(k):
    pferd(k, 0xd9c09a, 0x3a2a20); decke(k, BRAUNF, None, .13, 0); reitbeine(k, HB, OTTER)
    with sitz(k): reiter_(k, HB, RIND, (WEIS, T, WEIS)); riemen(k, 1, LED2, .034); tasche(k, -1); umhang(k, T, .22); kopf(k, HB, None, None, haare=False); haar(k, 'kraus', KN); stirn(k, T, [(WEIS, .5, .26, .5)], False)
    arme_reiter(k, 'reiter', lambda k, H: stange(k, H, 'lang', .85, .3, band=WEIS), None, beide=armzottel(), **ak(HB))
def bannertraeger(k): koerper_(k, HD, LEO, WEIS, T, (T, WEIS, ROTE)); leopard(k); kopf(k, HD, None, 'voll', haare=False); haar(k, 'kraus', KN); stirn(k, LEO, [(T, -.5, .24, .4), (WEIS, 0, .27, .2), (T, .5, .24, .4)], False); arme(k, 'steht', lambda k, H: banner(k, H, 'quer', zeichen=perlraute, spitze=hoerner_, saum=WEIS), horn, beide=armzottel(), schiene=M_GOLD, **ak(HD))
def perlraute(k): [platte(k, c, [(0, r), (r * .8, 0), (0, -r), (-r * .8, 0)], .012, (0, 0, z), m=mt(c)) for c, r, z in ((WEIS, .13, .002), (ROTE, .09, .009), (OCKER, .045, .016))]
def hoerner_(k): [rohr(k, ELFEN, [(0, .02, 0, .014, .014), (s * .07, .035, 0, .015, .015), (s * .12, .09, 0, .011, .011), (s * .1, .16, 0, .002, .002)], 7, 2) for s in (1, -1)]
def sangoma(k):
    """Heilerin: rotes Perlenhaar, weißes Tuch, Kräuterkorb"""
    robe(k, WEIS, T, .03, ROTE, guertel_=None); schaerpe(k, T, False); perlenkragen(k, (WEIS, ROTE, WEIS, T), .14); umhang(k, WEIS, .3); barfuss(k, HD, None, WEIS); zottel(k, WEIS); kopf(k, HD, None, None, haare=False); haar(k, 'lang', 0x8a2f22, None); wicht(k, lambda: perlhaar(k)); heilertasche(k); arme(k, 'locker', lambda k, H: heilstab(k, H, art='ast'), korb, schiene=WEIS, **ak(HD))
def perlhaar(k):
    with im_kopf(k): reifband(k, WEIS, .122, .092, .018); reifband(k, T, .142, .088, .012); [kugel(k, WEIS, (math.sin(a) * .1, .02, math.cos(a) * .1 - .01), (.011, .014, .011), 6) for a in (-1.3, -1.7, 1.3, 1.7)]
def impi(k):
    """Impi-Krieger: großer Schild in Spielerfarbe, breiter Stoßspeer, volle Festtracht"""
    koerper_(k, HD, OTTER, WEIS, T, (T, WEIS, T), True); schulterzotteln(k); kopf(k, HD, None, None, haare=False); haar(k, 'kraus', KN); stirn(k, LEO, [(KN, -.75, .16, .5), (WEIS, 0, .22, .12), (KN, .75, .16, .5)]); with_puschel(k); arme(k, 'steht', lambda k, H: iklwa(k, H, .6), lambda k, H: fellschild(k, H, T, WEIS, (.155, .32)), beide=armzottel(), schiene=M_GOLD, w=1.05, **ak(HD))
def with_puschel(k):
    with im_kopf(k): puschel(k, T, (0, .2, .07), .04)
def schulterzotteln(k): rohr(k, WEIS, [(0, .405, .004, .168, .135), (0, .45, .003, .158, .126), (0, .495, 0, .118, .096), (0, .508, 0, .1, .084)], 22, 2, mt(WEIS), (1.1, .85), fold=lambda t, h: 1 + (1 - t) * .11 * math.cos(h * 15))
def izembe(k):
    """Izembe-Kämpfer: schlanke Axt mit Mondklinge"""
    koerper_(k, HT, KN, WEIS, T, (OCKER, KN, OCKER)); riemen(k, 1, LED2, .034); kopf(k, HT, None, 'voll', haare=False); haar(k, 'kamm', KN); stirn(k, OCKER, [(T, 2.7, .22, .5), (T, 3.6, .22, .5)], False); arme(k, 'steht', lambda k, H: mondaxt(k, H), lambda k, H: fellschild(k, H, OCKER, KN, (.11, .21)), beide=armzottel(KN), schiene=M_GOLD, **ak(HT))
def mondaxt(k, H):
    b = schaft(k, H, .44, .12, 0x7a4a2a, .012)
    with wichtig(k): O = [(0, .022), (.1, .03)] + [(.1 + math.cos(a) * .055 + .03, math.sin(a) * .1 + .0) for a in (1.5, .8, 0, -.8, -1.5)] + [(.1, -.03), (0, -.022)]; platte(k, STAHL, O, .014, (b[0], b[1] - .06, b[2] - .01), (0, -.9, 0)); kugel(k, 0x5a3320, tuple(b), (.022, .026, .022), 8)
def induna(k):
    """Induna: Blaukranich-Federn, Leopardenmantel, Kommandostab"""
    koerper_(k, HT, LEO, WEIS, T, (M_GOLD, T, M_GOLD)); leopard(k, .36); wicht(k, lambda: kette(k)); graubart(k, HT); stirn(k, LEO, [(0x7fa3c0, -.8, .36, .5), (T, -.35, .4, .35), (0x9fbdd4, .0, .43, .2), (T, .35, .4, .35), (0x7fa3c0, .8, .36, .5)]); arme(k, 'locker', lambda k, H: keule(k, H, .46, 'knauf', M_GOLD, 0x5a3320, .25), None, beide=armzottel(), schiene=M_GOLD, w=1.04, **ak(HT))
def kette(k): [rohr(k, ELFEN, [(x, .425 - .03 * (1 - abs(x) / .07), .12, .009, .009), (x * 1.05, .385 - .03 * (1 - abs(x) / .07), .13, .002, .002)], 5, 1) for x in (-.07, -.035, 0, .035, .07)]
def izimpondo(k):
    """Läufer aus den „Hörnern“: jung, leicht, kleiner Schild, zwei Keulen"""
    haut = HB; nackt(k, haut); schurz(k, RIND, T, None, .19); barfuss(k, haut, None, ROTE); zottel(k, T, l=.06); perlen(k, (ROTE, WEIS), .1); riemen(k, 1, T, .03); kopf(k, haut, None, None, haare=False); haar(k, 'kraus', KN); wicht(k, lambda: laufband(k)); arme(k, 'steht', lambda k, H: keule(k, H, .2, 'knauf', 0x5a3320, 0x7a4a2a, .0), lambda k, H: fellschild(k, H, T, KN, (.095, .17), .02), beide=armzottel(T), schiene=ROTE, **ak(haut))
def laufband(k):
    with im_kopf(k): reifband(k, T, .135, .088, .026); [federblatt(k, c, a, .2, .3, .13) for c, a in ((WEIS, 2.5), (ROTE, 3.14), (WEIS, 3.8))]
def isifuba(k):
    """Krieger der „Brust“: volle Büscheltracht, mannshoher Schild, breiter Stoßspeer"""
    koerper_(k, HT, LEO, WEIS, ROTE, (ROTE, T, ROTE), True); schulterzotteln(k); riemen(k, -1, LED2, .04); scheide(k, .26, BRAUNF); kopf(k, HT, None, 'voll', haare=False); stirn(k, LEO, [(KN, -1.1, .24, .5), (T, -.6, .3, .35), (WEIS, 0, .42, .1), (T, .6, .3, .35), (KN, 1.1, .24, .5)]); with_puschel(k); arme(k, 'steht', lambda k, H: iklwa(k, H, .8), lambda k, H: fellschild(k, H, WEIS, T, (.17, .34)), beide=armzottel(), schiene=M_GOLD, w=1.08, **ak(HT))
FIG = volk(u_f13=impi, u_run_v13=izimpondo, u_elit_v13=isifuba, u_spear_f13=umkhonto, u_spear_f13_1=lambda k: umkhonto(k, 1), u_sword_f13_1=lambda k: iwisak(k, 1), u_sword_v13=iwisak, u_archer_f13_1=lambda k: werfer(k, 1), u_archer_v13=werfer, u_musk_v13=flinte, u_skirm_f13=jaeger_, u_gunner_f13=vorderlader, u_guard_v13=isicoco, u_rep_f13=repetier, u_keg_f13=sprenger, u_worker_f13=arbeiter, u_worker_f13_1=lambda k: arbeiter(k, 1),
    u_scout_f13=spaeher, u_banner_f13=bannertraeger, u_healer_f13=sangoma, u_sp13a_v13=izembe, u_sp13b_v13=induna)
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(13, FIG)
