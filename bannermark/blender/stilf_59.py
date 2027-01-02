# Neuer Bildstil: Truppen der Māori (Volk 59) aus stilkit.py: Flachsröcke mit schwarzen Bändern, Federmäntel, Haarknoten mit Huia-Federn, Anhänger aus Grünstein, Taiaha, Tewhatewha, Patu und frühe Musketen; Gesichtslinien schlicht
#   Blender -b --factory-startup --python bannermark/blender/stilf_59.py [-- bild.png fern u_f59 …]      danach: node bannermark/tools/pack.mjs st59 sh59
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
from stilextra_natur import dunkelhaar, alterkopf, wicht_, feder2, puschel_, federkragen, blattkranz2, band_
dunkelhaar(); S.GOLD = M_GOLD; S.GRENZE[False] = (1740, 2530); WEISS = 0xf3ead6
SCH, ROTO, FLACHS, GRUENSTEIN, TAIA, TAIB = 0x2a2422, 0xa3322a, 0xe2d2ab, 0x3f9a7c, 0x7a3f26, 0x5b2f20; HA, HB_, HC = HAUT_BRAUN, HAUT_ROTBRAUN, tint(HAUT_BRAUN, 1.12)
def huia(k, L, y=.125):
    """Huia-Federn im Haarknoten: schwarz mit weißer Spitze. L = Liste (Winkel, Länge, Neigung) oder (…, Farbe)"""
    with im_kopf(k):
        for a, l, n, *c in L: feder2(k, c[0] if c else SCH, WEISS, a, l, n, y, .076)
def taniko(k, y=.262, h=.032, r=.133, C=(T, WEISS, ROTO)):
    """Gewebter Bund mit Dreiecken"""
    rohr(k, C[0], [(0, y, .003, r, r * .87), (0, y + h, .003, r * .97, r * .84)], 24, 1, mt(C[0])); q(1, 0) and [platte(k, C[1 + i % 2], [(-.014, -h * .4), (.014, -h * .4), (0, h * .4)], .006, (math.sin(a) * r * 1.02, y + h / 2, .003 + math.cos(a) * r * .9), (0, a, 0)) for i in range(14) for a in [i / 14 * TAU]]
def piupiu(k, y=.13, c=FLACHS, b=SCH, n=17, bund=T):
    """Rock aus Flachsröllchen: hell mit zwei schwarzen Bändern"""
    F = lambda t, h: 1 + (1 - t) * .09 * math.cos(h * n); R = lambda t: .126 + .04 * (1 - t); Y = lambda t: y + (.275 - y) * t; P = lambda t, d=0.: (0, Y(t), .003, R(t) + d, (R(t) + d) * .88)
    for a, z, f in ((0, .22, c), (.22, .36, b), (.36, .58, c), (.58, .7, b), (.7, 1, c)): rohr(k, f, [P(a), P(z)], n * 2 if FEIN[0] else 16, 1, mt(f), (.86, 1.1), fold=lambda t, h, a=a, z=z: F(a + (z - a) * t, h))
    taniko(k, C=(bund, WEISS, ROTO if bund != ROTO else SCH))
def federmantel(k, l=.2, c=T, c2=WEISS, c3=SCH, offen=.34, w=.2, rand=ROTO):
    """Kahu huruhuru: Mantel aus Federreihen, vorn offen, oben mit gewebter Borte"""
    NR, NC = q(7, 4), q(18, 10)
    def P(u, v): a = PI + (u - .5) * TAU * (1 - offen * (.35 + .65 * v)); t = v; r = .098 + (w - .098) * min(1, t * 2.2) ** .6 + .02 * t; return (math.sin(a) * r, .512 - (.512 - l) * t, math.cos(a) * r * .86 - .004)
    f = lambda u, v: rand if v < .1 else (c3 if v > .86 else (c2 if (int(v * NR) % 3 == 1 and int(u * NC) % 2) else c)); tuch(k, c, P, NC, NR, f)
    with_rand(k, P, c3, c)
def with_rand(k, P, c, c2): q(1, 0) and [platte(k, (c, WEISS)[i % 2], [(-.017, .012), (.017, .012), (.006, -.04), (-.006, -.04)], .006, P((i + .5) / 17, 1.), (0, PI + ((i + .5) / 17 - .5) * TAU * .66, 0)) for i in range(17)]
def maoriband(k, c=T): schaerpe(k, c, False)
def tiki_(k, y=.43): strang(k, SCH, [(-.06, .51, .07), (0, y + .025, .118), (.06, .51, .07)], .004, 4); platte(k, GRUENSTEIN, [(-.013, .02), (.013, .02), (.018, -.008), (0, -.028), (-.018, -.008)], .012, (0, y, .124), (-.1, 0, 0))
def linien(k, art=1):
    """Gesichtszeichnung: wenige ruhige Linien an Kinn und Wangen"""
    with im_kopf(k): [strang(k, 0x3a3532, P, .0032, 4) for P in ([[(s * .03, .05, .079), (s * .052, .066, .068), (s * .06, .09, .058)] for s in (1, -1)] if art else []) + [[(x, .03, .078), (x * .8, .008, .07)] for x in (-.014, 0, .014)]]
def mann(k, haut, rock=None, bund=T, y=.13): nackt(k, haut); piupiu(k, y, bund=bund); barfuss(k, haut, None, WEISS)
def knoten(k, L=((-.25, .2, .15), (.25, .2, .15)), band=ROTO, art='dutt'): haar(k, art, SCH, band); wicht_(k, lambda: huia(k, L))
def taiaha(k, H, L=1.0, tief=.3, c=TAIA, fed=ROTO):
    """Langer Hartholzstab: Kragen aus weißem Hundehaar, rote Federn, geschnitzte Zungenspitze"""
    b = schaft(k, H, L, tief, c, .0125); u = (Vector(b) - Vector(H)).normalized()
    with wichtig(k): p = lambda d: tuple(Vector(b) + u * d); rohr(k, WEISS, [(*p(-.15), .016, .016), (*p(-.13), .036, .036), (*p(-.09), .02, .02)], 9, 1, fold=lambda t, h: 1 + .14 * math.cos(h * 7)); rohr(k, fed, [(*p(-.1), .019, .019), (*p(-.06), .027, .027), (*p(-.03), .016, .016)], 8, 1, mt(fed)); rohr(k, c, [(*p(-.03), .014, .014), (*p(.01), .026, .018), (*p(.05), .024, .012), (*p(.12), .016, .007), (*p(.17), .003, .003)], 7, 2); rohr(k, GRUENSTEIN, [(*p(.02), .027, .012), (*p(.035), .027, .012)], 7, 1)
def huata(k, H): b = schaft(k, H, 1.22, .34, TAIA, .0125); u = (Vector(b) - Vector(H)).normalized(); wicht_(k, lambda: (rohr(k, WEISS, [(*(b - u * .1), .015, .015), (*(b - u * .08), .034, .034), (*(b - u * .03), .016, .016)], 9, 1, fold=lambda t, h: 1 + .14 * math.cos(h * 7)), rohr(k, TAIB, [(*(b - u * .03), .014, .014), (*(b + u * .05), .024, .014), (*(b + u * .18), .002, .002)], 7, 2)))
def tewhatewha(k, H, L=.56):
    """Stab mit breitem Schlagblatt auf einer Seite und Federbündel darunter"""
    b = schaft(k, H, L, .2, TAIA, .0125)
    with wichtig(k): platte(k, TAIB, [(-.018, -.05), (-.018, .09), (.03, .1), (.1, .05), (.115, -.01), (.05, -.05)], .02, (b[0], b[1] - .03, b[2]), (0, -.9, 0), m='v'); puschel_(k, T, (b[0], b[1] - .105, b[2] + .012), .03)
def patu(k, H, c=GRUENSTEIN, L=.25, an=.75):
    """Kurze flache Schlagkeule"""
    with wichtig(k), k.at(H, 0, 1, an): griff(k, TAIB, None, .035, .011); platte(k, c, [(-.014, .02), (.014, .02), (.04, L * .55), (.046, L * .78), (.026, L * .97), (0, L), (-.026, L * .97), (-.046, L * .78), (-.04, L * .55)], .022, (0, 0, 0), (0, .5, 0), m=mt(c)); kugel(k, c, (0, -.045, 0), (.02, .016, .014), 7)
def kotaha(k, H): b = schaft(k, H, .42, .1, TAIA, .0105); wicht_(k, lambda: (strang(k, FLACHS, [tuple(b), (b[0] + .05, b[1] + .01, b[2] - .05), (b[0] + .07, b[1] - .12, b[2] - .09), (b[0] + .03, b[1] - .24, b[2] - .08)], .006, 4), puschel_(k, T, tuple(b), .024)))
def ak(c, **kw): return dict(c=c, haut=c, **kw)
def armband(c=WEISS): return lambda k, s: rohr(k, c, [(s * .022, -.085, 0, .05, .052), (s * .018, -.06, 0, .05, .052)], 12, 1, mt(c))
def wurfspiesse(k, H): [stange(k, (H[0] + .02 * i, H[1], H[2] + .015 * i), 'nadel', .66, .26, c=TAIB, holz=TAIA, band=T if i == 1 else None, lehn=.3 + .07 * i) for i in range(3)]
def speer(k, stufe=0):
    h = HA if not stufe else HB_; mann(k, h, bund=T); stufe and federmantel(k, .25, T, WEISS); stufe or (maoriband(k, T), band_(k, 1, T)); tiki_(k); kopf(k, h, None, None if not stufe else 'voll', haare=False); knoten(k, ((0, .2, .1),) if not stufe else ((-.5, .22, .3), (0, .26, .1), (.5, .22, .3)), T); linien(k, stufe); arme(k, 'steht', huata, None, beide=armband(), schiene=ROTO, **ak(h))
def keiler(k, stufe=0):
    h = HB_ if not stufe else HA; mann(k, h, bund=ROTO if not stufe else T); stufe and federmantel(k, .3, SCH, T, ROTO, .4); stufe or kreuzbrust(k); kopf(k, h, None, 'voll' if not stufe else None, haare=False); knoten(k, ((-.4, .18, .3), (.4, .18, .3)) if not stufe else ((-.3, .28, .2), (.3, .28, .2)), ROTO if not stufe else T); linien(k); arme(k, 'steht', tewhatewha, None, beide=armband(T), schiene=WEISS, **ak(h))
def kreuzbrust(k): band_(k, 1, T); band_(k, -1, T)
def werfer(k, stufe=0):
    h = HC if not stufe else HA; mann(k, h, bund=T); stufe and flachsumhang(k, FLACHS, T); stufe or riemen(k, 1, ROTO, .036); koecherbund(k); kopf(k, h, None, None, haare=False); knoten(k, ((.4, .16, .4),) if not stufe else ((-.4, .2, .3), (.4, .2, .3)), WEISS if not stufe else T, 'lang' if not stufe else 'dutt'); linien(k, 0); arme(k, 'steht', kotaha, wurfspiesse, beide=armband(T if stufe else WEISS), schiene=ROTO, **ak(h))
def koecherbund(k): [rohr(k, TAIA, [(.06 - i * .02, .24, -.135, .006, .006), (-.06 - i * .03, .66, -.15, .006, .006)], 5, 1) for i in range(3)]; rohr(k, T, [(.02, .33, -.14, .03, .022), (.0, .39, -.145, .032, .024)], 8, 1, mt(T))
def flachsumhang(k, c=FLACHS, c2=SCH, l=.3): rohr(k, c, [(0, l, .0, .178, .15), (0, l + .1, 0, .165, .138), (0, .47, 0, .128, .104), (0, .505, 0, .1, .084)], 26, 2, mt(c), (.8, 1.12), fold=lambda t, h: 1 + (1 - t) * .1 * math.cos(h * 14)); rohr(k, c2, [(0, .485, 0, .124, .102), (0, .512, 0, .104, .088)], 20, 1, mt(c2)); q(1, 0) and [strang(k, SCH, [(math.sin(a) * .13, .46, math.cos(a) * .108), (math.sin(a) * .175, l + .05, math.cos(a) * .148)], .006, 4) for a in [i / 9 * TAU + .3 for i in range(9)]]
def wall(k): mann(k, HB_, bund=T); flachsumhang(k, 0x8a6a42, T, .34); kopf(k, HB_, None, 'kinn', haare=False); knoten(k, ((0, .24, .2),), ROTO); linien(k); arme(k, 'steht', lambda k, H: stange(k, H, 'nadel', .85, .3, c=TAIB, holz=TAIA, band=T, quaste=WEISS, lehn=.3), wurfspiesse, beide=armband(ROTO), schiene=WEISS, **ak(HB_))
def pu(k): mann(k, HA, bund=T); weste_(k, 0x7c2c2a); patronengurt(k, 1, LED2); q(1, 0) and pulverhorn(k); kopf(k, HA, None, None, haare=False); knoten(k, ((-.3, .2, .2), (.3, .2, .2)), T); linien(k); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete'), None, beide=armband(), schiene=T, **ak(HA))
def weste_(k, c): hemd(k, c, 1.07, 1.09, unten=.28); rohr(k, WEISS, [(-.012, .48, .1, .008, .006), (-.012, .3, .122, .008, .006)], 5, 2)
def busch(k): hemdrock(k, 0x5f6b44, 0x3f4a30, guertel_=LED2); beine(k, 0x4a4238, HA); umhang(k, 0x3f5230, .3); patronengurt(k, 1, LED2); tasche(k, 1); kopf(k, HA, None, 'voll', haare=False); haar(k, 'lang', SCH, T); wicht_(k, lambda: blattkranz2(k)); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'jezail', TAIA), None, c=0x5f6b44, auf=T, haut=HA)
def glut(k): mann(k, HB_, bund=ROTO); schuerze(k, LED2, .07, .09, .215, .14); flachsumhang(k, FLACHS, ROTO, .36); kopf(k, HB_, None, None, haare=False); knoten(k, ((0, .11, .2),), T, 'kurz'); arme(k, 'wurf', lambda k, H: topf(k, H, 0xb58a52, T, .05), None, beide=armband(ROTO), schiene=LED2, **ak(HB_))
def tausch(k): mann(k, HC, bund=T); uniform_(k); kopf(k, HC, None, 'voll', haare=False); knoten(k, ((2.7, .2, .4), (3.6, .2, .4)), ROTO); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'lunte', TAIA, M_GOLD), None, c=0x3a4a6a, auf=T, haut=HC)
def uniform_(k): hemd(k, 0x3a4a6a, 1.07, 1.09, unten=.27); [knopf(k, M_GOLD, (s * .035, y, vorn_z(y, 1.13)), .01) for s in (1, -1) for y in (.44, .38, .32)]; patronengurt(k, 1, LED2); guertel(k, LED2)
def waechter(k): piupiu(k, .14); barfuss(k, HA, 0x3a3532); hemd(k, WEISS, 1.06, 1.08, unten=.27); federmantel(k, .24, T, SCH, ROTO, .42); patronengurt(k, 1, LED2); alterkopf(k, HA); knoten(k, ((-.35, .26, .25), (.35, .26, .25)), ROTO); linien(k); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'muskete', HOLZ2, M_GOLD), None, c=WEISS, auf=T, haut=HA, w=1.03)
def graben(k): hemdrock(k, 0xb9a888, T, guertel_=LED2); beine(k, 0x5a4a3a, LED2); patronengurt(k, 1, LED2); patronengurt(k, -1, LED2); spaten(k); kopf(k, HB_, None, 'schnurr', haare=False); schlapphut(k, 0x4a3a30, T, WEISS, .145); arme(k, 'gewehr', lambda k, H: gewehr(k, H, 'repetier'), None, c=0xb9a888, auf=T, haut=HB_)
def laeufer(k): h = HC; nackt(k, h); piupiu(k, .17, T, SCH, bund=ROTO); barfuss(k, h, None, ROTO); band_(k, 1, T); kopf(k, h, None, None, haare=False); knoten(k, ((3.14, .22, .6),), T, 'schopf'); arme(k, 'steht', lambda k, H: patu(k, H, 0x8a8f92, .2), lambda k, H: stange(k, H, 'nadel', .55, .2, c=TAIB, holz=TAIA, band=T), beide=armband(T), schiene=ROTO, **ak(h))
def rangatira(k): h = HA; mann(k, h, bund=ROTO); federmantel(k, .1, 0x7a2a22, T, WEISS, .36, .215, T); tiki_(k); alterkopf(k, h, False); knoten(k, ((-.7, .24, .4), (-.25, .3, .2), (.25, .3, .2), (.7, .24, .4)), M_GOLD); linien(k); arme(k, 'steht', lambda k, H: patu(k, H, GRUENSTEIN, .28), lambda k, H: taiaha(k, H, .78, .26), beide=armband(), schiene=ROTO, w=1.05, **ak(h))
def toa(k): h = HB_; mann(k, h, bund=T); maoriband(k, T); kreuzbrust(k); federkragen(k, (T, WEISS, SCH)); tiki_(k, .41); kopf(k, h, None, None, haare=False); knoten(k, ((-.5, .24, .3), (0, .3, .1), (.5, .24, .3)), ROTO); linien(k); arme(k, 'steht', taiaha, None, beide=armband(T), schiene=WEISS, w=1.04, **ak(h))
def patukrieger(k): h = HA; mann(k, h, bund=ROTO); flachsumhang(k, SCH, T, .33); kopf(k, h, None, 'voll', haare=False); knoten(k, ((.35, .22, .35),), T); linien(k); arme(k, 'steht', lambda k, H: patu(k, H, 0x4a4f54, .28), lambda k, H: matte_(k, H), beide=armband(ROTO), schiene=T, **ak(h))
def matte_(k, H): schild(k, (H[0] - .02, H[1], H[2] + .05), 'eck', (.085, .16), -.4, -.05, muster('geflecht', FLACHS, 0x8a6a42), T, .01, None, biegung=.03)
def haka(k): h = HB_; mann(k, h, bund=T, y=.1); federkragen(k, (WEISS, T, ROTO), .19); tiki_(k, .4); kopf(k, h, None, 'voll', haare=False); knoten(k, ((-1.0, .24, .55), (-.5, .3, .35), (0, .34, .15), (.5, .3, .35), (1.0, .24, .55)), T); linien(k); arme(k, 'locker', lambda k, H: taiaha(k, H, .95, .28, TAIB, T), None, beide=armband(), schiene=ROTO, w=1.05, **ak(h))
def spreng(k): h = HC; mann(k, h, bund=ROTO); schuerze(k, LED2, .075, .1, .215, .14); band_(k, 1, T); kopf(k, h, None, 'schnurr', haare=False); knoten(k, ((0, .14, .2),), T, 'kurz'); arme(k, 'fass', None, None, hand=LED2, **ak(h)); pulverfass(k)
def arbeiter(k, frau=0):
    if frau: robe(k, FLACHS, T, .05, T, guertel_=None); taniko(k, .28, .04, .135); flachsumhang(k, T, ROTO, .36); barfuss(k, HC); kopf(k, HC, None, None, haare=False); haar(k, 'lang', SCH, ROTO); wicht_(k, lambda: huia(k, ((1.9, .13, .35),))); wicht_(k, lambda: linien(k, 0)); arme(k, 'haengt', None, None, schiene=WEISS, **ak(HC))
    else: nackt(k, HA); piupiu(k, .16, bund=T); band_(k, 1, T); tasche(k, 1); barfuss(k, HA); kopf(k, HA, None, None, haare=False); kegelhut(k, FLACHS, .14, .075, T); arme(k, 'haengt', None, None, schiene=ROTO, **ak(HA))
def spaeher(k): h = HB_; nackt(k, h); piupiu(k, .17, 0x8a6a42, SCH, bund=T); barfuss(k, h); umhang(k, T, .26); riemen(k, 1, LED2, .034); tasche(k, -1); kopf(k, h, None, None, haare=False); knoten(k, ((.6, .2, .4),), ROTO, 'zopf'); arme(k, 'steht', lambda k, H: stange(k, H, 'nadel', .8, .26, c=TAIB, holz=TAIA, band=WEISS), horn, beide=armband(ROTO), schiene=T, **ak(h))
def koru(k):
    O = []; n = 12
    for i in range(n + 1): t = i / n; a = 1.6 + t * TAU * 1.35; r = .125 * (1 - .78 * t); O.append((math.cos(a) * r, math.sin(a) * r, .012))
    strang(k, WEISS, O, .02, 6); platte(k, ROTO, [(-.24, -.2), (.24, -.2), (.24, -.165), (-.24, -.165)], .012, (0, 0, .002))
def banner_(k): h = HA; mann(k, h, bund=T); federmantel(k, .2, WEISS, T, ROTO, .36); alterkopf(k, h); knoten(k, ((-.3, .26, .2), (.3, .26, .2)), ROTO); linien(k); arme(k, 'steht', lambda k, H: banner(k, H, 'quer', zeichen=koru, saum=SCH, holz=TAIA, spitze=lambda k: [rohr(k, c, [(x, 0, 0, .012, .006), (x * 2, .09, 0, .016, .006), (x * 3, .17, 0, .002, .002)], 5, 2, mt(c)) for x, c in ((-.03, SCH), (0, ROTO), (.03, SCH))]), horn, beide=armband(), schiene=ROTO, **ak(h))
def heiler(k): h = HC; robe(k, FLACHS, T, .03, ROTO, guertel_=None); federmantel(k, .24, WEISS, 0x8fb0a0, T, .42, rand=T); heilertasche(k); barfuss(k, h); alterkopf(k, h); haar(k, 'lang', 0xcfc8bc, T); wicht_(k, lambda: blattkranz2(k)); arme(k, 'locker', lambda k, H: heilstab(k, H, art='krumm', holz=TAIA), korb, c=FLACHS, auf=T, haut=h)
FIG = volk(u_f59=toa, u_run_v59=laeufer, u_elit_v59=rangatira, u_spear_f59=speer, u_spear_f59_1=lambda k: speer(k, 1), u_sword_f59=keiler, u_sword_f59_1=lambda k: keiler(k, 1), u_archer_v59=werfer, u_archer_v59_1=lambda k: werfer(k, 1), u_xbow_v59=wall, u_musk_v59=pu, u_skirm_v59=busch, u_gren_v59=glut, u_gunner_f59=tausch, u_guard_v59=waechter, u_rep_f59=graben, u_keg_f59=spreng, u_worker_f59=arbeiter, u_worker_f59_1=lambda k: arbeiter(k, 1),
    u_scout_f59=spaeher, u_banner_f59=banner_, u_healer_f59=heiler, u_sp59a_v59=patukrieger, u_sp59b_v59=haka)
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(59, FIG)
