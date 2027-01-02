# Neuer Bildstil: Truppen der Polynesier (Volk 67) aus stilkit.py: Tapa-Röcke mit Rautenmuster, Blätterröcke, Blütenkränze, halbmondförmige Federhelme (Mahiole) und Federumhänge, Haifischzahnkeulen, Paddelkeulen, Schleudern, Auslegerpaddel
#   Blender -b --factory-startup --python bannermark/blender/stilf_67.py [-- bild.png fern u_f67 …]      danach: node bannermark/tools/pack.mjs st67 sh67
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
from stilextra_natur import dunkelhaar, alterkopf, wicht_, feder2, puschel_, federkragen, blattkranz2, bluetenkranz, lei, band_
dunkelhaar(); S.GOLD = M_GOLD; S.GRENZE[False] = (1740, 2530); WEISS = 0xf3ead6
SCH, ROT_, GELB, ROSA, TAPA, TAPB, BL1, BL2, HOLZA, HOLZB, ZAHN = 0x2a2422, 0xc23a34, 0xf2c33c, 0xe8607a, 0xe6d3ad, 0x8a5a38, 0x5f9a3e, 0x86b04c, 0x8a5230, 0x5e3420, 0xf6efdf; HA, HB_, HC = HAUT_BRAUN, tint(HAUT_BRAUN, 1.14), HAUT_ROTBRAUN
def ak(c, **kw): return dict(c=c, haut=c, **kw)
def tapa(k, y=.13, c=TAPA, c2=T, c3=TAPB, n=12):
    """Wickelrock aus Rindenbast: Rautenband zwischen zwei Streifen, Schärpe in Spielerfarbe"""
    R = lambda t: .116 + .036 * (1 - t); Y = lambda t: y + (.285 - y) * t; P = lambda t, d=0.: (0, Y(t), .003, R(t) + d, (R(t) + d) * .88); F = lambda t, h: 1 + .03 * math.cos(h * 6)
    for a, z, f in ((0, .12, c3), (.12, .6, c), (.6, .7, c3), (.7, 1, c)): rohr(k, f, [P(a), P(z)], 24 if FEIN[0] else 14, 1, mt(f), (.9, 1.08), fold=F)
    q(1, 0) and [platte(k, (c2, c3)[i % 2], [(0, .024), (.019, 0), (0, -.024), (-.019, 0)], .006, (math.sin(a) * (R(.36) + .003), Y(.36), .003 + math.cos(a) * (R(.36) + .003) * .88), (0, a, 0), m=mt((c2, c3)[i % 2])) for i in range(n) for a in [i / n * TAU]]; schaerpe(k, c2, False, .285)
def blattrock(k, y=.15, c=BL1, c2=BL2, bund=T):
    """Rock aus Tī-Blättern in zwei Lagen"""
    for l, (r, a, b, f) in enumerate(((.155, y, .27, c), (.14, y + .05, .285, c2))): rohr(k, f, [(0, a, .003, r, r * .9), (0, (a + b) / 2, .003, r * .9, r * .8), (0, b, .002, .112, .096)], 30 if FEIN[0] else 16, 1, mt(f), (.75, 1.15), fold=lambda t, h: 1 + (1 - t) * .13 * math.cos(h * 15))
    schaerpe(k, bund, False, .285)
def blaetter(c=BL1): return lambda k, s: rohr(k, c, [(s * .028, -.115, .0, .06, .062), (s * .022, -.07, 0, .048, .05)], 12, 1, mt(c), (.8, 1.15), fold=lambda t, h: 1 + (1 - t) * .16 * math.cos(h * 7))
def wadenblatt(k, c=BL1):
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * HX, HIP, 0)), k.at((0, 0, 0), 0, (.94, (HIP + UP) / HIP, 1)): rohr(k, c, [(s * .004, -.19, .002, .062, .066), (s * .004, -.14, .004, .05, .054), (s * .004, -.125, .006, .045, .048)], 12, 1, mt(c), (.8, 1.1), fold=lambda t, h: 1 + (1 - t) * .15 * math.cos(h * 8))
def mahiole(k, c=ROT_, c2=GELB, h=.07):
    """Federhelm mit hohem Halbmondkamm von der Stirn bis in den Nacken"""
    haube(k, c, [(.095, .098), (.099, .125), (.086, .165), (.05, .192), (0, .2)], .07, .13)
    with im_kopf(k):
        n = q(11, 6); P = [(math.cos(a) * 1., math.sin(a) * 1.) for a in [(.02 + i / (n - 1) * 1.02) * PI for i in range(n)]]; r0, r1 = .09, .09 + h; cy = .1
        O = [(x * r1, cy + y * r1 * 1.12) for x, y in P] + [(x * r0, cy + y * r0 * 1.0) for x, y in P[::-1]]; platte(k, c2, O, .034, (0, 0, 0), (0, -PI / 2, 0), m=mt(c2)); reifband(k, c2, .098, .0925, .014, .03)
def federcape(k, c=T, c2=GELB, l=.24, w=.19, offen=.36):
    """ʻAhu ʻula: Federumhang mit großen Rauten am Saum"""
    NR, NC = q(6, 4), q(16, 10)
    def P(u, v): a = PI + (u - .5) * TAU * (1 - offen * (.35 + .65 * v)); r = .1 + (w - .1) * min(1, v * 2.1) ** .6 + .018 * v; return (math.sin(a) * r, .512 - (.512 - l) * v, math.cos(a) * r * .86 - .004)
    def f(u, v): x = (u * 4) % 1; d = abs(x - .5) * 2; return c2 if v > .87 or v < .14 or d * .5 + abs(v - .55) * 1.35 < .33 else c
    tuch(k, c, P, NC, NR, f)
def mann(k, h, rock='tapa', y=.13, c=TAPA, c2=T, reif=None): nackt(k, h); (tapa if rock == 'tapa' else blattrock)(k, *((y, c, c2) if rock == 'tapa' else (y, BL1, BL2, c2))); barfuss(k, h, None, reif)
def zahnkeule(k, H, L=.36, an=.62, s=1.):
    """Breite Holzkeule, ringsum mit Haifischzähnen besetzt"""
    with wichtig(k), k.at(H, 0, 1, an):
        griff(k, LED2, None, .05, .0125); O = [(-.014, .03), (.014, .03), (.022, L * .4), (.058 * s, L * .62), (.064 * s, L * .82), (.03 * s, L), (-.03 * s, L), (-.064 * s, L * .82), (-.058 * s, L * .62), (-.022, L * .4)]
        with k.at((0, 0, 0), .9): platte(k, HOLZA, O, .024, m='v'); [platte(k, ZAHN, [(0, -.018), (.034, 0), (0, .018)], .012, (e * x * s, L * y, 0), (0, 0 if e > 0 else PI, 0)) for e in (1, -1) for x, y in ((.038, .5), (.056, .62), (.062, .74), (.056, .87))]; platte(k, ZAHN, [(-.018, 0), (.018, 0), (0, .036)], .012, (0, L * .99, 0)); rohr(k, ROT_, [(0, L * .36, 0, .026, .018), (0, L * .42, 0, .03, .019)], 8, 1)
def paddel(k, H, L=.95, c=HOLZA, tief=.3, lehn=.1):
    """Paddelkeule: langer Stiel, breites spitzes Blatt oben"""
    b = schaft(k, H, L * .64, tief, c, .0135, lehn)
    with wichtig(k), k.at(tuple(b), .5, 1, lehn): platte(k, c, [(-.014, -.03), (.014, -.03), (.055, .06), (.062, .16), (.03, .27), (0, .3), (-.03, .27), (-.062, .16), (-.055, .06)], .02, wolb=.006); platte(k, TAPA, [(0, .2), (.03, .13), (0, .06), (-.03, .13)], .026, (0, 0, 0)); rohr(k, T, [(0, -.07, 0, .018, .018), (0, -.02, 0, .02, .02)], 7, 1, mt(T))
def rochenspeer(k, H, L=1.1, tief=.32):
    """Speer mit sägezahniger Rochenstachelspitze"""
    b = schaft(k, H, L, tief, HOLZB, .0125)
    with wichtig(k), k.at(tuple(b), .4, 1, .1): platte(k, ZAHN, [(0, .25), (-.012, .2), (-.03, .17), (-.014, .15), (-.034, .11), (-.016, .09), (-.036, .05), (-.012, 0), (.012, 0), (.036, .05), (.016, .09), (.034, .11), (.014, .15), (.03, .17), (.012, .2)], .014); puschel_(k, T, (0, -.03, 0), .027)
def schleuder(k, H):
    """Schleuder aus Kokosfaser mit Stein, hängt aus der Faust"""
    x, y, z = H; wicht_(k, lambda: (strang(k, TAPB, [(x, y, z), (x + .045, y - .1, z + .05), (x + .05, y - .2, z + .1)], .007, 5), strang(k, TAPB, [(x, y, z), (x + .01, y - .1, z + .08), (x + .05, y - .2, z + .1)], .007, 5), kugel(k, 0x8d9299, (x + .05, y - .215, z + .1), (.036, .032, .034), 8)))
def steintasche(k, s=-1): rohr(k, TAPB, [(s * .13, .18, .05, .045, .04), (s * .135, .24, .05, .05, .045), (s * .13, .275, .045, .04, .035)], 9, 2); [kugel(k, 0x8d9299, (s * .13 + a, .285, .045 + b), .02, 6) for a, b in ((.015, .012), (-.015, .0), (.0, -.016))]
def rundschild(k, H): schild(k, (H[0] - .03, H[1], H[2] + .05), 'rund', (.13, .13), -.4, -.05, muster('geflecht', TAPA, 0xc9a262), T, .03, ZAHN, None)
def muster_(k, art=1):
    """Hautzeichnung: schlichtes Band über Schulter und Brust"""
    q(1, 0) and wicht_(k, lambda: [platte(k, 0x3a3a40, [(0, .014), (.012, 0), (0, -.014), (-.012, 0)], .005, (x, y, vorn_z(y) * (1 - 1.6 * abs(x) ** 1.3 * 1.6) - .002), (0, x * 5, 0)) for x, y in ((.045, .465), (.07, .445), (.09, .42))])
def speer(k, stufe=0):
    h = HA if not stufe else HC; mann(k, h, 'tapa'); muster_(k); band_(k, 1, T) if not stufe else federcape(k, T, GELB, .28); kopf(k, h, None, None if not stufe else 'voll', haare=False)
    if stufe: mahiole(k, T, GELB)
    else: haar(k, 'lang', SCH, T); wicht_(k, lambda: bluetenkranz(k, (T, WEISS, GELB), 9))
    arme(k, 'steht', rochenspeer, None if not stufe else rundschild, schiene=TAPA if not stufe else GELB, beide=blaetter(T) if not stufe else None, **ak(h))
def keiler(k, stufe=0):
    h = HC if not stufe else HA; mann(k, h, 'blatt' if not stufe else 'tapa', .15 if not stufe else .12, TAPA); stufe and federkragen(k, (GELB, T, ROT_), .175); stufe or lei(k, (T, WEISS)); kopf(k, h, None, 'voll' if not stufe else None, haare=False); haar(k, 'dutt' if not stufe else 'lang', SCH, T if stufe else ROT_); stufe and wicht_(k, lambda: blattkranz2(k, (GELB, ROT_), 11, .075)); wadenblatt(k, BL1 if not stufe else T); arme(k, 'steht', paddel, None, schiene=ROT_, beide=blaetter(BL1 if not stufe else T), **ak(h))
def wurf(k, stufe=0):
    [k.rod(c, (-.24, .4 + d, -.125), (.24, .66 + d, -.14), .011, 5) for c, d in ((HOLZB, 0), (HOLZA, .035))]; h = HB_ if not stufe else HA; mann(k, h, 'tapa', .15, 0xf0e4c8, T if not stufe else ROT_); band_(k, 1, ROT_ if not stufe else T); stufe and federkragen(k, (T, GELB), .15, .43); kopf(k, h, None, 'schnurr' if stufe else None, haare=False); haar(k, 'kurz' if not stufe else 'schopf', SCH, T); stufe or wicht_(k, lambda: blattkranz2(k, (BL1, BL2), 11)); arme(k, 'steht', lambda k, H: stange(k, H, 'nadel', .78, .3, c=HOLZB, holz=HOLZA, band=T, lehn=.25), lambda k, H: [stange(k, (H[0] + .02 * i, H[1], H[2] + .015 * i), 'nadel', .62, .25, c=HOLZB, holz=HOLZA, band=None, lehn=.25 + .07 * i) for i in range(3)], schiene=TAPA, beide=blaetter() if not stufe else None, **ak(h))
def meister(k): h = HC; mann(k, h, 'tapa', .14); steintasche(k); riemen(k, -1, TAPB, .034); lei(k, (WEISS, T)); alterkopf(k, h); haar(k, 'lang', 0xcfc8bc, T); arme(k, 'steht', schleuder, lambda k, H: kugel(k, 0x8d9299, (H[0], H[1] + .035, H[2] + .01), .032, 8), schiene=T, beide=blaetter(T), **ak(h))
def werferin(k): h = HB_; nackt(k, h, None, False); robe(k, TAPA, T, .14, T, guertel_=None); steintasche(k, 1); schaerpe(k, T, False); wadenblatt(k); barfuss(k, h); lei(k, (ROSA, WEISS, GELB)); kopf(k, h, None, None, haare=False); haar(k, 'lang', SCH, None); wicht_(k, lambda: bluetenkranz(k, (ROSA, WEISS, GELB, WEISS), 10)); arme(k, 'steht', schleuder, None, schiene=ROSA, beide=blaetter(), **ak(h))
def buechse(k): h = HA; hemd_(k, h, T); federcape(k, ROT_, GELB, .34, .17, .44); patronengurt(k, 1, LED2); kopf(k, h, None, None, haare=False); mahiole(k, ROT_, GELB, .05); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete'), None, schiene=T, **ak(h))
def hemd_(k, h, c2=T, y=.13): nackt(k, h); tapa(k, y, TAPA, c2); barfuss(k, h)
def vogel(k): h = HC; nackt(k, h); blattrock(k, .17, 0x4f7a38, 0x6f9a48, T); barfuss(k, h); umhang(k, 0x4a6a38, .28); riemen(k, 1, LED2, .034); tasche(k, -1); kopf(k, h, None, None, haare=False); haar(k, 'lang', SCH, T); wicht_(k, lambda: blattkranz2(k, (0x4f7a38, BL2), 13, .085)); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail', HOLZA), None, schiene=LED2, beide=blaetter(0x5f8a3e), **ak(h))
def lava(k): h = HA; mann(k, h, 'tapa', .14, 0xd8b98a, ROT_); band_(k, -1, T); kopf(k, h, None, 'voll', haare=False); haar(k, 'kurz', SCH, T); arme(k, 'wurf', lambda k, H: lavastein(k, H), lambda k, H: korb_(k, H), schiene=LED2, **ak(h))
def lavastein(k, H): x, y, z = H; wicht_(k, lambda: (kugel(k, 0x3a3434, (x, y + .035, z), (.05, .046, .048), 9), [kugel(k, GLUT, (x + a, y + .035 + b, z + c), .017, 6, 'g') for a, b, c in ((.03, .025, .025), (-.03, .01, .03), (.0, .04, .01), (.035, -.01, -.02))])); flamme(k, (x, y + .07, z), .7)
def korb_(k, H): x, y, z = H; rohr(k, TAPB, [(x, y - .11, z + .02, .04, .04), (x, y - .05, z + .02, .055, .055), (x, y - .03, z + .02, .05, .05)], 10, 1); rohr(k, TAPB, [(x - .05, y - .04, z + .02, .007, .007), (x, y + .01, z + .02, .007, .007), (x + .05, y - .04, z + .02, .007, .007)], 5, 2); [kugel(k, 0x3a3434, (x + a, y - .03, z + .02 + b), .022, 6) for a, b in ((.018, .012), (-.018, .005), (.0, -.02))]
def schiff(k): h = HB_; mann(k, h, 'tapa', .14); weste_(k); guertel(k, LED2); patronengurt(k, 1, LED2); kopf(k, h, None, 'schnurr', haare=False); haar(k, 'kurz', SCH); kopftuch_(k); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', HOLZA, M_GOLD), None, schiene=T, **ak(h))
def weste_(k): hemd(k, 0x2f5f86, 1.07, 1.09, unten=.28); [rohr(k, WEISS, [(x, .48, .1, .006, .005), (x, .3, .122, .006, .005)], 5, 2) for x in (-.014, .014)]
def kopftuch_(k):
    with im_kopf(k): rohr(k, T, [(0, .1, -.002, .09, .092), (0, .13, -.002, .099, .102), (0, .17, -.004, .084, .087), (0, .198, -.006, .02, .02)], 16, 1, mt(T)); rohr(k, T, [(0, .1, -.09, .014, .012), (.03, .05, -.115, .024, .008), (.04, .0, -.125, .006, .004)], 6, 1, mt(T))
def alii(k): h = HA; nackt(k, h); tapa(k, .12, 0xf0e4c8, T); barfuss(k, h, None, GELB); hemd(k, WEISS, 1.05, 1.07, unten=.28); federcape(k, T, GELB, .2, .2, .4); patronengurt(k, 1, LED2); kopf(k, h, None, 'voll', haare=False); mahiole(k, GELB, T, .075); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ2, M_GOLD), None, c=WEISS, auf=GELB, haut=h, w=1.03)
def lagune(k): h = HC; hemd_(k, h, T, .16); hemd(k, 0xe9dcc0, 1.06, 1.08, unten=.27); patronengurt(k, 1, LED2); patronengurt(k, -1, LED2); guertel(k, LED2); lei(k, (T, WEISS, T, GELB)); kopf(k, h, None, None, haare=False); haar(k, 'kurz', SCH); kegelhut(k, TAPA, .15, .105, T); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier'), None, c=0xe9dcc0, auf=T, haut=h)
def laeufer(k): h = HB_; mann(k, h, 'blatt', .18, c2=T); band_(k, 1, T); wadenblatt(k, BL2); kopf(k, h, None, None, haare=False); haar(k, 'dutt', SCH, T); wicht_(k, lambda: bluetenkranz(k, (ROT_, GELB), 9)); arme(k, 'steht', lambda k, H: zahnkeule(k, H, .22, .7, .7), None, schiene=ROT_, beide=blaetter(T), **ak(h))
def elite(k): h = HC; mann(k, h, 'tapa', .11, 0xf0e4c8, T, GELB); federcape(k, ROT_, GELB, .1, .215, .36); lei(k, (GELB, ROT_), .11, 12, .016); kopf(k, h, None, 'voll', haare=False); mahiole(k, ROT_, GELB, .06); wadenblatt(k, T); arme(k, 'steht', lambda k, H: zahnkeule(k, H, .34, .55, 1.1), lambda k, H: rochenspeer(k, H, .76, .3), schiene=GELB, w=1.06, **ak(h))
def haizahn(k): h = HA; mann(k, h, 'tapa', .13, TAPA, T); muster_(k); zahnkette(k); band_(k, 1, T); federschulter(k); kopf(k, h, None, None, haare=False); haar(k, 'dutt', SCH, T); wicht_(k, lambda: blattkranz2(k, (T, GELB), 13, .08)); wadenblatt(k, T); arme(k, 'steht', lambda k, H: zahnkeule(k, H, .4, .6, 1.15), lambda k, H: rundschild(k, H), schiene=ROT_, beide=blaetter(T), w=1.05, **ak(h))
def zahnkette(k): wicht_(k, lambda: [platte(k, ZAHN, [(-.013, .012), (.013, .012), (0, -.03)], .008, (math.sin(a) * .105, .455 - .045 * math.cos(a) ** 2, math.cos(a) * .1 + .022), (-.1, a, 0)) for a in (-1.0, -.6, -.2, .2, .6, 1.0)]); strang(k, TAPB, [(math.sin(a) * .105, .468 - .045 * math.cos(a) ** 2, math.cos(a) * .1 + .018) for a in (-1.2, -.7, -.25, .25, .7, 1.2)], .006, 4)
def federschulter(k): federkragen(k, (GELB, T), .15, .45)
def sterne(k): h = HC; nackt(k, h); robe(k, 0x2f4f7a, T, .04, GELB, guertel_=None); [sternchen_(k, x, y) for x, y in ((-.06, .12), (.07, .16), (-.02, .08), (.1, .09), (-.1, .18))]; federkragen(k, (WEISS, T), .16, .42); alterkopf(k, h); haar(k, 'lang', 0xd8d2c6, GELB); wicht_(k, lambda: bluetenkranz(k, (WEISS, GELB), 9)); barfuss(k, h); arme(k, 'locker', lambda k, H: sternstab(k, H), lambda k, H: stabkarte(k, H), c=0x2f4f7a, auf=T, haut=h)
def sternchen_(k, x, y): q(1, 0) and platte(k, GELB, [(math.cos(a) * r, math.sin(a) * r) for i in range(8) for a, r in [(i / 8 * TAU, .016 if i % 2 == 0 else .006)]], .006, (x, y, .135 * math.sqrt(max(.1, 1 - (x / .16) ** 2)) + .012), (-.12, x * 5, 0))
def sternstab(k, H):
    b = schaft(k, H, .82, .3, HOLZA, .0125); wicht_(k, lambda: (platte(k, M_GOLD, [(math.cos(a) * r, math.sin(a) * r) for i in range(16) for a, r in [(i / 16 * TAU, .085 if i % 2 == 0 else .04)]], .016, (b[0], b[1] + .06, b[2])), kugel(k, T, (b[0], b[1] + .06, b[2]), (.032, .032, .018), 9, mt(T))))
def stabkarte(k, H):
    """Stabkarte der Seefahrer: gebogene Stäbe für Dünungen, Muscheln für Inseln"""
    x, y, z = H
    with wichtig(k), k.at((x, y + .03, z + .03), 0, 1, -.35):
        for s in (1, -1): strang(k, TAPA, [(s * .08, -.08, 0), (s * .085, .0, .01), (s * .08, .1, 0)], .007, 4); strang(k, TAPA, [(s * .08, -.06, 0), (0, s * .03, .012), (s * -.08, .08, 0)], .006, 4)
        [strang(k, TAPA, [(-.085, v, 0), (0, v + .02, .008), (.085, v, 0)], .007, 4) for v in (-.075, .09)]; [kugel(k, WEISS, (a, b, .012), .014, 6) for a, b in ((.03, .03), (-.04, .0), (.01, -.05), (-.02, .07))]
def spreng(k): h = HA; mann(k, h, 'tapa', .15, 0xd8b98a, ROT_); schuerze(k, LED2, .07, .08, .215, .13); band_(k, 1, T); kopf(k, h, None, 'voll', haare=False); haar(k, 'kurz', SCH, ROT_); arme(k, 'fass', None, None, hand=LED2, **ak(h)); pulverfass(k)
def arbeiter(k, frau=0):
    h = HB_ if frau else HC
    if frau: robe(k, T, WEISS, .05, WEISS, guertel_=None); lei(k, (WEISS, GELB, ROSA)); wadenblatt(k, BL1); barfuss(k, h); kopf(k, h, None, None, haare=False); haar(k, 'lang', SCH, None); wicht_(k, lambda: bluetenkranz(k, (ROSA, WEISS, GELB), 9)); arme(k, 'haengt', None, None, schiene=BL1, **ak(h))
    else: mann(k, h, 'tapa', .16); band_(k, 1, T); tasche(k, 1); kopf(k, h, None, None, haare=False); haar(k, 'kurz', SCH); hut_(k); arme(k, 'haengt', None, None, schiene=TAPA, **ak(h))
def hut_(k):
    """Geflochtener Palmblatthut mit gezacktem Rand"""
    with im_kopf(k): rohr(k, 0xb9bf62, [(0, .115, 0, .16, .165), (0, .13, 0, .1, .104), (0, .19, 0, .08, .084), (0, .2, 0, .03, .03)], 20, 1, 'v', (.85, 1.1), fold=lambda t, h: 1 + (1 - min(1, t * 3)) * .09 * math.cos(h * 10)); reifband(k, T, .132, .098, .022)
def spaeher(k): h = HB_; mann(k, h, 'blatt', .18, c2=T); umhang(k, T, .24); riemen(k, 1, LED2, .034); kopf(k, h, None, None, haare=False); haar(k, 'zopf', SCH, ROT_); wicht_(k, lambda: blattkranz2(k, (BL1, BL2), 11)); arme(k, 'steht', lambda k, H: paddel(k, H, .8, HOLZA, .3, .2), muschel, schiene=TAPA, **ak(h))
def muschel(k, H):
    """Muschelhorn"""
    x, y, z = H; wicht_(k, lambda: rohr(k, 0xf4dcc4, [(x, y - .01, z - .05, .008, .008), (x, y + .005, z - .01, .028, .026), (x, y + .01, z + .03, .044, .038), (x, y + .02, z + .07, .034, .04), (x + .01, y + .03, z + .085, .03, .036)], 9, 1, 'v', (.9, 1.1)))
def sonnenzeichen(k): [platte(k, GELB if i % 2 else WEISS, [(-.022, .06), (.022, .06), (0, .16 if i % 2 == 0 else .13)], .01, (0, 0, .004), (0, 0, i / 12 * TAU)) for i in range(12)]; platte(k, ROT_, [(math.cos(i / 12 * TAU) * .05, math.sin(i / 12 * TAU) * .05) for i in range(12)], .016, (0, 0, .006))
def banner_(k): h = HA; mann(k, h, 'tapa', .12, 0xf0e4c8, T, GELB); federcape(k, GELB, T, .22, .195, .38); kopf(k, h, None, 'voll', haare=False); mahiole(k, T, GELB, .075); arme(k, 'steht', lambda k, H: banner(k, H, 'quer', zeichen=sonnenzeichen, saum=GELB, holz=HOLZA, spitze=lambda k: [rohr(k, c, [(x, 0, 0, .012, .006), (x * 2, .08, 0, .02, .007), (x * 3.2, .15, 0, .003, .003)], 5, 2, mt(c)) for x, c in ((-.035, GELB), (0, ROT_), (.035, GELB))]), muschel, schiene=GELB, **ak(h))
def heilerin(k): h = HB_; robe(k, WEISS, BL1, .03, T, guertel_=None); schaerpe(k, T, False); lei(k, (BL1, WEISS, BL2)); heilertasche(k); umhang(k, T, .3); barfuss(k, h); kopf(k, h, None, None, haare=False); haar(k, 'lang', SCH, None); wicht_(k, lambda: bluetenkranz(k, (WEISS, WEISS, GELB), 10)); arme(k, 'locker', lambda k, H: heilstab(k, H, art='ast', holz=HOLZA), korb, schiene=BL1, beide=blaetter(), **ak(h))
FIG = volk(u_f67=haizahn, u_run_v67=laeufer, u_elit_v67=elite, u_spear_f67=speer, u_spear_f67_1=lambda k: speer(k, 1), u_sword_f67=keiler, u_sword_f67_1=lambda k: keiler(k, 1), u_archer_v67=wurf, u_archer_v67_1=lambda k: wurf(k, 1), u_xbow_v67=meister, u_musk_v67=buechse, u_skirm_v67=vogel, u_gren_v67=lava, u_gunner_f67=schiff, u_guard_v67=alii, u_rep_f67=lagune, u_keg_f67=spreng, u_worker_f67=arbeiter, u_worker_f67_1=lambda k: arbeiter(k, 1),
    u_scout_f67=spaeher, u_banner_f67=banner_, u_healer_f67=heilerin, u_sp67a_v67=werferin, u_sp67b_v67=sterne)
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(67, FIG)
