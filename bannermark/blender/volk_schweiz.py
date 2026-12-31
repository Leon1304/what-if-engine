# Trachten für Volk 27 Schweizer (Eidgenossen, 14.–16. Jahrhundert) aus dem Baukasten tracht.py, dazu die eigene Einheit Gewalthaufen-Pikenier (u_f27) und die Truppen der späten Zeit (guard, rep, cuir).
# Geteilte Beinlinge (mi-parti), geschlitzte Wämser mit hellem Futter, Puffärmel, Barette mit Federn, Eisenhüte und Morione, Halbarten, lange Piken, Zweihänder und Dolche, Gugeln und Kittel der Sennen.
from volk_imm import *
from sea import cannon
from neuvolk import spaete, sparsam
import tracht as TR
H27, HA27 = 0xecbd97, 0x7a5230
WEIS, KREM, SCHW, ROT27, GEL, BLA, GRU, EIS, EIS2, LED27, HOL27, GRA, BRA = 0xf5f0e4, 0xe0d2b4, 0x2a2523, 0xb5362e, 0xe8b93a, 0x35558f, 0x4b7a48, 0xb4bcc4, 0x7d868f, 0x6f4a2e, 0x8a5c36, 0x8a8478, 0x6a4a34
KL = 0xe0e5ea
# ---------- Kopf ----------
def kopf27(k, c=HA27, bart_=None): head(k, H27, c, hairs=False); k.ball(c, (0, .5, -.03), (.086, .062, .064), 0, 0, (0, 0, 0)); bart_ and bart(k, c, bart_, .048)
def federn(k, C, y=.6, x=.07, l=.15):
    """Straußenfedern, die am Barett nach hinten wehen"""
    for i, c in enumerate(C): a = x - i * .045; two(k, [(a, y, .045), (a + .035, y + l * .75, -.0), (a + .03, y + l * .95, -l * .55), (a + .005, y + l * .45, -l * .95), (a - .01, y + l * .4, -.02)], [(0, 1, 2, 3, 4)], c, mt(c))
def barett(k, c=T, F=(WEIS,), r=.135, schlitz=WEIS, haar=HA27, bart_=None):
    """Flaches geschlitztes Barett, schräg aufgesetzt, mit Federn"""
    kopf27(k, haar, bart_)
    with k.at((0, .575, 0), 0, 1, -.1, -.14): lat(k, [(.093, -.03), (r, .0), (r * .98, .022), (r * .7, .045), (0, .05)], [tint(c, .8) if c != T else T, c, c, c], 9, m=mt(c)); schlitz and [k.add([(math.sin(a - .13) * r * 1.012, .001, math.cos(a - .13) * r * 1.012), (math.sin(a + .13) * r * 1.012, .001, math.cos(a + .13) * r * 1.012), (math.sin(a) * r * .74, .046, math.cos(a) * r * .74)], [(0, 1, 2)], schlitz, mt(schlitz), jit=0) for a in (-1.1, -.35, .4, 1.15)]
    F and federn(k, F)
def gugel(k, c=T, zipfel=True, saum=None, schulter_=True):
    """Kapuze mit Schulterkragen und langem Zipfel"""
    kopf27(k); nackentuch(k, c, .6, .2, .088, .12, .02, 6, .62); lat(k, [(.098, .57), (.09, .615), (.05, .645), (0, .65)], c, 8, (0, 0, -.012), PI / 8, cap=False); schulter_ and kragen(k, c, .148, .345, .44, 8, saum); zipfel and two(k, [(-.03, .63, -.05), (.03, .63, -.05), (.018, .5, -.17), (-.01, .42, -.16)], [(0, 1, 2, 3)], c, mt(c))
def kaeppi(k, c=SCHW, rand=T): kopf27(k); glocke(k, [(.094, .558), (.093, .59), (.07, .622), (0, .63)], [rand, c, c], 8, cap=False)
def strohhut(k, band=T, r=.165): kopf27(k); krempe(k, .562, r, STRAW, band, .06, .09, None, 9, -.012)
def filz(k, c=GRU, band=T, feder=None, r=.14): kopf27(k); krempe(k, .56, r, c, band, .08, .09, None, 9, .014); feder and federn(k, (feder,), .59, .08, .12)
def eisenhut27(k, c=EIS, band=T, r=.145): kopf27(k); krempe(k, .562, r, c, band, .075, .096, None, 9, -.022); k.box(LED27, (0, .455, .062), (.1, .014, .03), b=0)
def schaller(k, c=EIS, band=T, F=None):
    """Schaller: glatte Glocke, spitzer Nackenschirm, Sehschlitz"""
    kopf27(k); glocke(k, [(.102, .54), (.102, .59), (.075, .645), (0, .665)], c, 8, cap=False); two(k, [(-.095, .56, -.03), (.095, .56, -.03), (.07, .5, -.13), (0, .47, -.175), (-.07, .5, -.13)], [(0, 1, 2, 3, 4)], c); k.box(tint(c, .45), (0, .552, .098), (.13, .008, .01), b=0); lat(k, [(.105, .58), (.104, .597)], band, 8, (0, 0, -.004), PI / 8, cap=False, m=mt(band)); F and federn(k, F, .64, .035, .15)
def morion(k, c=EIS, kamm_=T, F=None, rand=GEL):
    """Morion: hoher Kamm, vorn und hinten hochgezogene Krempe"""
    kopf27(k, HA27, .05); n = 10; A = [i / n * TAU for i in range(n)]; f = lambda a: .565 + .055 * abs(math.cos(a)) ** 3; q = lambda a: .115 + .055 * abs(math.cos(a)) ** 3; P = [(math.sin(a) * .097, .56, math.cos(a) * .097) for a in A] + [(math.sin(a) * q(a) * .95, f(a), math.cos(a) * q(a)) for a in A]; two(k, P, [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], c)
    glocke(k, [(.099, .555), (.097, .6), (.07, .66), (0, .685)], [rand, c, c], 8, cap=False); K = [(.1, .6), (.085, .67), (.03, .725), (-.04, .725), (-.095, .67), (-.11, .6)]; two(k, [(0, y, z) for z, y in K], [(0, 1, 2, 3, 4, 5)], kamm_, mt(kamm_)); F and SP.feder3(k, F, .2, .62, -.1, len(F), .05, .026)
# ---------- Rumpf ----------
def schlitze(k, c2=WEIS, w=1., reihen=2, n=4):
    """Aufgeschlitztes Wams: helle Futterstreifen auf Brust und Schoß"""
    for j in range(reihen):
        for i in range(n): x = (i - (n - 1) / 2) * .04 * w; y = .262 + j * .068; z = (.079 - abs(x) * .16) * w + .003; k.add([(x - .007, y, z), (x + .009, y + .008, z), (x + .007, y + .05, z), (x - .009, y + .042, z)], [(0, 1, 2, 3)], c2, mt(c2), jit=0)
def wams(k, c=T, c2=WEIS, rock=None, w=1., gurt=LED27, halb=None, n=4, reihen=2):
    """Kurzes geschlitztes Wams; halb = zweite Farbe der linken Körperhälfte"""
    rock = rock or c; lat(k, [(.126 * w, .158), (.098 * w, .23)], rock, 8, s=(1, 1, .82), cap=False, m=mt(rock)); k.box(rock, (0, .13, 0), (.075 * w, .06, .085), b=0, m=mt(rock)); lat(k, [(.101 * w, .222), (.101 * w, .254)], gurt, 8, s=(1, 1, .8), cap=False, m=mt(gurt)); lat(k, [(.096 * w, .25), (.1 * w, .33), (.099 * w, .414), (.05 * w, .442)], c, 8, s=(1, 1, .76), m=mt(c))
    if halb: P = [(0, y, z * w) for y, z in ((.405, .064), (.3, .0845), (.238, .083))] + [(-.05 * w, y, z * w) for y, z in ((.405, .058), (.3, .0745), (.238, .072))] + [(-.093 * w, y, z * w) for y, z in ((.4, .022), (.3, .026), (.238, .026))]; k.add(P, [(0, 3, 4, 1), (1, 4, 5, 2), (3, 6, 7, 4), (4, 7, 8, 5)], halb, mt(halb), jit=.02)
    c2 and schlitze(k, c2, w, reihen, n)
def kittel(k, c=KREM, w=1.02, gurt=LED27, saum=None): torso(k, c, mt(c), c, mt(c), gurt, w, True); saum and lat(k, [(.154 * w, .05), (.15 * w, .08)], saum, 8, s=(1, 1, .82), cap=False, m=mt(saum)); ausschnitt(k)
def ausschnitt(k): k.add([(-.022, .443, .046), (.022, .443, .046), (.036, .414, .083), (-.036, .414, .083), (0, .32, .083)], [(3, 2, 1, 0), (3, 4, 2)], WEIS, jit=0)
def harnisch(k, c=EIS, w=1.05, schoss=True, schult=True, zier=T):
    """Brustharnisch mit Gansbauch, Bauchreifen und Schulterstücken"""
    lat(k, [(.1 * w, .225), (.117 * w, .28), (.112 * w, .36), (.06, .42)], [c, c, tint(c, 1.08)], 8, ph=PI / 8, s=(1, 1, .88), cap=False); schoss and lappen(k, tint(c, .88), 6, w * .98, .06, -.004, .235); schult and schulter(k, c, (.06, .042, .066), w); zier and k.add([(-.045, .335, .105 * w), (-.03, .305, .11 * w), (.052, .375, .095 * w), (.04, .4, .088 * w)], [(0, 1, 2, 3)], zier, mt(zier), jit=0)
def zeichen_(k, y=.33, z=.088, s=1.): zeichen(k, [(-.04 * s, y - .025 * s), (.04 * s, y - .025 * s), (.02 * s, y + .015 * s), (.006 * s, y - .002 * s), (-.012 * s, y + .035 * s)], WEIS, z)
def dolch(k, s=-1, c=GEL): k.rod(BRA, (s * .115, .13, .05), (s * .108, .225, .06), .014, 4, 1.2); k.box(c, (s * .107, .228, .061), (.045, .012, .02), b=0); k.rod(SCHW, (s * .107, .235, .061), (s * .106, .275, .064), .009, 3)
def katzbalger(k, s=-1): k.rod(BRA, (s * .13, .06, -.09), (s * .118, .23, .03), .014, 4); k.box(GEL, (s * .118, .232, .032), (.06, .014, .03), b=0); k.rod(SCHW, (s * .118, .235, .033), (s * .116, .29, .055), .011, 4)
# ---------- Arme und Beine ----------
def puff(c=T, c2=WEIS, w=1.):
    """Geschlitzter Puffärmel am Oberarm, enge Manschette"""
    return lambda k, s, E, H: (lambda q: (k.ball(c, (q.x * .45, q.y * .45, q.z * .45), (.052 * w, .05 * w, .052 * w), 0, 0, (0, 0, 0), m=mt(c)), k.add([(q.x * .45 + x, q.y * .45 + y, q.z * .45 + z) for x, y, z in ((s * .044 * w, -.026, -.012), (s * .044 * w, -.026, .012), (s * .046 * w, .022, .014), (s * .046 * w, .022, -.014))], [(0, 1, 2, 3), (3, 2, 1, 0)], c2, mt(c2), jit=0)))(V3(E))
def beide(*Z): return lambda k, s, E, H: [z(k, s, E, H) for z in Z]
def geteilt(k, c1=T, c2=WEIS, schuh=SCHW, w=1., streif=None, band=None):
    """Enge zweifarbige Beinlinge (Schenkel c1 mit Schlitz, Wade c2), Kuhmaulschuhe; beide Beine gleich gebaut, weil das Spiel eine Form für beide benutzt"""
    u = streif or c2
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * .052, HIP, 0)):
            k.rod(c1, (0, -.095, 0), (0, .015, 0), .049 * w, 5, .95, m=mt(c1), jit=0); k.rod(u, (0, -.17, 0), (0, -.085, 0), .034, 5, 1.12, m=mt(u), jit=0); k.box(schuh, (0, -.19, .018), (.072, .04, .11), b=0, jit=0); k.add([(-.012, -.09, .05 * w), (.012, -.09, .05 * w), (.013, .0, .049 * w), (-.013, .0, .049 * w)], [(0, 1, 2, 3)], c2, mt(c2), jit=0)
            band and k.cyl(band, (0, -.1, 0), .042, .018, 5, 1, m=mt(band), jit=0)
# ---------- Waffen ----------
def pike(k, H, L=1.75, low=-.24, lean=.15, s=1.): b, a = schaft(k, H, L, low, HOL27, .0125, lean); klinge_(k, b, a, [(-.011, -.03), (.011, -.03), (.026 * s, .03), (0, .14 * s), (-.026 * s, .03)], KL, .013); k.cyl(T, (b[0], b[1] - .1, b[2] - .1 * lean), .018, .05, 5, m='t')
def halbarte(k, H, L=1.0, s=1., low=-.26, lean=.1):
    """Halbarte: Beil vorn, Haken hinten, Spitze oben"""
    b, a = schaft(k, H, L, low, HOL27, .0145, lean); klinge_(k, b, a, [(-.014, -.12), (.016, -.12), (.02, -.075 * s), (.075 * s, -.105 * s), (.1 * s, -.03 * s), (.095 * s, .055 * s), (.03 * s, .02), (.014, .05), (0, .2 * s), (-.014, .05), (-.02, .01), (-.075 * s, -.045 * s), (-.018, -.035)], KL, .015); k.cyl(T, (b[0], b[1] - .17, b[2] - .17 * lean), .021, .05, 5, m='t')
def zweihand(k, H, L=.62, flamme=False):
    """Zweihänder, aufrecht vor dem Körper: langes Heft, breite Parierstange, Parierhaken"""
    with k.at(H, .5, 1, .22, .05):
        k.rod(BRA, (0, -.09, 0), (0, .12, 0), .0145, 5); k.ball(GEL, (0, -.1, 0), .022, 0); k.box(GEL, (0, .12, 0), (.022, .02, .19), b=0); w = .024; P = [(-w, .135), (w, .135), (w * .9, .2), (w * 2., .215), (w * .9, .245)] + ([(w * (1.25 if i % 2 else .8), .245 + (L - .1) * i / 5) for i in range(1, 5)] if flamme else []) + [(w * .8, L + .1), (0, L + .19), (-w * .8, L + .1)] + ([(-w * (1.25 if i % 2 else .8), .245 + (L - .1) * i / 5) for i in range(4, 0, -1)] if flamme else []) + [(-w * .9, .245), (-w * 2., .215), (-w * .9, .2)]; plate(k, P, .012, KL)
def degen(k, H, L=.33): swordw(k, H, L, .036, KL, GEL, .55)
def armbrust27(k, H): xbow(k, H)
def buckler(k, p, ry, r=.09): rund(k, p, ry, r, (EIS,), T, GEL, 8, .03, 1.2)
def tartsche(k, p, ry, C=T, s=1.):
    """Tartsche mit weißem Berg"""
    form(k, p, ry, [(x * s, y * s) for x, y in ((-.095, .13), (-.1, -.06), (0, -.15), (.1, -.06), (.095, .13), (.03, .11))], C, GEL, 1.1, .025)
    with k.at(p, ry): zeichen(k, [(-.06 * s, -.04 * s), (.06 * s, -.04 * s), (.03 * s, .02 * s), (.008 * s, -.005 * s), (-.018 * s, .055 * s)], WEIS, .032)
def fahne27(k, H):
    """Quadratisches Banner mit durchgehenden Flammen und Bergzeichen"""
    x, y, z = mast_(k, H, 1.22, c=HOL27, knauf=KL); y -= .05; h = .44; f = lambda u: -.035 * math.sin(u * 5); U = (0, .16, .32, .46); V = [(x + u, y - q * h, z + f(u)) for u in U for q in (0, 1)]; two(k, V, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(3)], T, 't')
    for e in (.006, -.006):
        for (a, b), (c, d) in (((0, 0), (.13, 0)), ((.46, .0), (.46, .13)), ((.46, h), (.33, h)), ((0, h), (0, h - .13))): P = [(x + u, y - v, z + f(u) + e) for u, v in ((a, b), (c, d), (.23, .22))]; k.add(P, [(0, 1, 2), (2, 1, 0)], WEIS, jit=0)
def alphorn_(k, H):
    """Harsthorn: gebogenes Stierhorn mit Silberbeschlag"""
    k.tube(0xe9dcc0, [(H[0], H[1] - .02, H[2] - .02), (H[0] + .005, H[1] + .0, H[2] + .08), (H[0] + .01, H[1] + .07, H[2] + .17), (H[0] + .015, H[1] + .17, H[2] + .2)], [.012, .024, .038, .058], 6); k.cyl(GEL, (H[0] + .015, H[1] + .16, H[2] + .197), .062, .02, 6); two(k, [(H[0] + .005, H[1] - .01, H[2] + .06), (H[0] + .01, H[1] + .05, H[2] + .15), (H[0] + .01, H[1] - .1, H[2] + .13)], [(0, 1, 2)], T, 't')
def stab27(k, H): x, y, z = stab_(k, H, .62, c=HOL27); licht(k, (x, y + .05, z)); k.tube(HOL27, [(x, y - .02, z), (x - .05, y + .05, z), (x - .03, y + .12, z)], .011, 4); k.cyl(T, (x, y - .07, z), .021, .045, 5, m='t')
def kraut27(k, H): k.box(LED27, (H[0], H[1] - .05, H[2] + .03), (.08, .07, .05), b=0); [k.rod(c, (H[0] + q * .02, H[1] - .01, H[2] + .03), (H[0] + q * .035, H[1] + .07, H[2] + .045), .011, 3) for q, c in ((-1, 0x2f55c8), (0, 0x5f9a4a), (1, WEIS))]
def bombe27(k, H): k.ball(0x3a3f45, (H[0], H[1] - .03, H[2] + .045), .056, 1); k.cyl(T, (H[0], H[1] - .042, H[2] + .045), .06, .02, 7, m='t'); k.rod(ROPE, (H[0], H[1] + .02, H[2] + .045), (H[0] + .015, H[1] + .065, H[2] + .05), .009, 3); k.ball(0xffb04a, (H[0] + .015, H[1] + .07, H[2] + .05), .02, 0, m='g')
def koecher27(k, n=3, c=LED27): k.box(c, (-.105, .12, -.055), (.06, .15, .05), (.15, 0, 0), b=0); k.box(T, (-.105, .25, -.037), (.066, .024, .056), (.15, 0, 0), b=0, m='t'); [k.box(WEIS, (-.12 + i * .016, .272, -.035), (.01, .04, .01), (.15, 0, 0), b=0) for i in range(n)]
def pfeile27(k, n=3): k.box(LED27, (.045, .2, -.115), (.09, .2, .05), (0, 0, -.3), b=0); k.box(T, (.052, .29, -.115), (.098, .03, .058), (0, 0, -.3), b=0, m='t'); [k.box(WEIS, (.085 + i * .024, .425, -.115), (.013, .055, .012), (0, 0, -.3), b=0) for i in range(n)]
def pfeile28(k, n=3): k.box(LED27, (.045, .2, -.115), (.09, .2, .05), (0, 0, -.3), b=0); k.box(T, (.073, .285, -.115), (.098, .03, .058), (0, 0, -.3), b=0, m='t'); [k.box(WEIS, (.08 + i * .022, .372, -.115), (.013, .095, .012), (0, 0, -.3), b=0) for i in range(n)]      # wie pfeile27, Pfeile stecken im Köcher (Völker 28, 30, 31)
def ross27(k, c=0x8a5a34, mane=0x2a1d16, lang=False, **kw): pferd(k, c, mane, maehne='kurz', dick=1.05, **kw); decke(k, LANG if lang else SATTEL, .22 if lang else .33, T, WEIS, None); zaum(k, LED27, GEL); return SY
def kaesebrett(k): k.rod(HOL27, (-.09, .16, -.12), (-.09, .46, -.12), .011, 4); k.rod(HOL27, (.09, .16, -.12), (.09, .46, -.12), .011, 4); k.cyl(0xe2b356, (0, .33, -.15), .1, .06, 8, 1, (PI / 2, 0, 0)); k.cyl(0xe2b356, (0, .2, -.15), .08, .06, 7, 1, (PI / 2, 0, 0))
V27 = Volk(27, H27,
    bein={'*': lambda k: geteilt(k), 'worker': lambda k: hose(k, BRA, LED27, 1., WEIS), 'worker_1': lambda k: hose(k, GRU, SCHW, 1., KREM), 'spear': lambda k: geteilt(k, T, KREM, LED27), 'spear_1': lambda k: geteilt(k, T, WEIS, SCHW, 1.03, None, ROT27), 'sword': lambda k: geteilt(k, ROT27, T), 'sword_1': lambda k: geteilt(k, T, GEL, SCHW, 1.06), 'archer': lambda k: geteilt(k, GRU, KREM, LED27), 'archer_1': lambda k: geteilt(k, GRU, T, LED27), 'xbow': lambda k: geteilt(k, T, SCHW), 'healer': lambda k: hose(k, GRA, LED27), 'banner': lambda k: geteilt(k, T, WEIS, SCHW, 1.06, None, GEL), 'gunner': lambda k: hose(k, SCHW, LED27, 1.03, ROT27), 'musk': lambda k: geteilt(k, WEIS, T, SCHW, 1.04), 'skirm': lambda k: hose(k, KREM, LED27, 1., GRU), 'gren': lambda k: geteilt(k, SCHW, T, LED27), 'keg': lambda k: hose(k, BRA, SCHW, 1.04)},
    arm={'*': a_(T, zier=puff(T)), 'worker': a_(WEIS), 'worker_1': a_(WEIS, zier=stulpe(GRU)), 'scout': a_(WEIS, zier=puff(T, ROT27)), 'spear': a_(KREM, zier=stulpe(T)), 'spear_1': a_(WEIS, zier=puff(T, WEIS)), 'sword': a_(T, zier=puff(ROT27, WEIS)), 'sword_1': a_(GEL, None, 1.04, puff(T, GEL, 1.08)), 'archer': a_(GRU, zier=stulpe(LED27)), 'archer_1': a_(T, zier=stulpe(LED27)), 'xbow': a_(SCHW, zier=puff(T)), 'healer': a_(GRA), 'banner': a_(WEIS, None, 1.03, puff(T, WEIS, 1.1)), 'knight': a_(T, zier=stulpe(EIS, 1.05)), 'rider': a_(KREM, zier=stulpe(LED27)), 'rider_1': a_(T, zier=stulpe(EIS)),
         'gunner': a_(ROT27, zier=stulpe(SCHW)), 'musk': a_(WEIS, zier=puff(T)), 'skirm': a_(KREM, zier=stulpe(GRU)), 'gren': a_(SCHW, None, 1.05, stulpe(LED27, 1.08)), 'keg': a_(KREM, None, 1.05), 'drag': a_(T, zier=stulpe(GEL))},
    rumpf={'*': lambda k: wams(k), 'worker': lambda k: (wams(k, WEIS, None, BRA, 1., LED27), schuerze(k, T, .12, .14, .1, .115), [k.tube(LED27, [(q * .045, .41, .06), (q * .05, .24, .083)], .009, 3) for q in (1, -1)]), 'worker_1': lambda k: (wams(k, GRU, None, T, 1.02), schuerze(k, KREM, .13, .16, .095, .118), ausschnitt(k)), 'scout': lambda k: (wams(k, T, WEIS, ROT27, .98, SCHW, WEIS), dolch(k)),
           'spear': lambda k: (wams(k, T, None, KREM, 1.), zeichen_(k, .33, .082), dolch(k)), 'spear_1': lambda k: (wams(k, T, WEIS, WEIS, 1.03), harnisch(k, EIS, 1.03, False), katzbalger(k)), 'sword': lambda k: (wams(k, T, WEIS, ROT27, 1.02, SCHW, ROT27), dolch(k, 1)), 'sword_1': lambda k: (wams(k, T, GEL, GEL, 1.06, LED27, None, 5), harnisch(k, EIS, 1.06, True, False), dolch(k)),
           'archer': lambda k: (wams(k, GRU, None, T, .98), strap(k, -1, LED27, .022)), 'archer_1': lambda k: (kittel(k, T, 1., LED27, GRU), strap(k, -1, SCHW, .024)), 'xbow': lambda k: (wams(k, T, None, SCHW, 1.01), koecher27(k, 2)), 'healer': lambda k: (kittel(k, GRA, 1.04, WEIS), k.box(T, (0, .06, .116), (.06, .32, .012), (-.12, 0, 0), b=0, m='t'), k.box(WEIS, (0, .29, .09), (.035, .035, .008), b=0)), 'banner': lambda k: (wams(k, T, WEIS, WEIS, 1.05, GEL, WEIS, 5), k.tube(GEL, [(-.07, .42, .05), (0, .3, .097), (.07, .42, .05)], .01, 4), katzbalger(k)),
           'knight': lambda k: (wams(k, T, None, T, 1.05), harnisch(k, EIS, 1.09, True, True, None), zeichen_(k, .33, .11)), 'rider': lambda k: (wams(k, KREM, None, T, 1.0, LED27), strap(k, 1, T, .036)), 'rider_1': lambda k: (wams(k, T, None, WEIS, 1.03), harnisch(k, EIS2, 1.04, False)),
           'gunner': lambda k: (wams(k, ROT27, WEIS, T, 1.03, SCHW), strap(k, 1, T, .032), tasche(k, SCHW, -1)), 'musk': lambda k: (wams(k, T, WEIS, WEIS, 1.03, LED27), strap(k, 1, LED27, .024, .4, .235, .006), [lat(k, [(.014, 0), (.014, .05)], HOL27, 5, (x, .3 + x * .7, .1), cap=KREM) for x in (-.04, .0, .04)]), 'skirm': lambda k: (wams(k, GRU, None, KREM, 1., T), kragen(k, T, .14, .35, .44, 8), strap(k, 1, LED27, .024)), 'gren': lambda k: (wams(k, SCHW, T, SCHW, 1.05), schuerze(k, LED27, .13, .16, .1, .12), tasche(k, LED27, -1)), 'drag': lambda k: (wams(k, T, WEIS, SCHW, 1.02), harnisch(k, EIS2, 1.03, False, False, None)), 'keg': lambda k: (kittel(k, KREM, 1.05, T), schuerze(k, LED27, .13, .16, .1, .13))},
    kopf={'*': lambda k: barett(k), 'worker': lambda k: strohhut(k), 'worker_1': lambda k: kaeppi(k, GRU, T), 'scout': lambda k: barett(k, T, (ROT27, WEIS), .125), 'spear': lambda k: gugel(k, T, True), 'spear_1': lambda k: eisenhut27(k), 'sword': lambda k: barett(k, ROT27, (T,), .13, T), 'sword_1': lambda k: barett(k, T, (GEL, WEIS, GEL), .155, GEL, HA27, .07), 'archer': lambda k: gugel(k, GRU, True, T), 'archer_1': lambda k: filz(k, GRU, T, WEIS), 'xbow': lambda k: schaller(k, EIS2), 'healer': lambda k: gugel(k, WEIS, False, T), 'banner': lambda k: barett(k, T, (WEIS, T, WEIS), .15, WEIS, 0xb5773a, .06),
          'knight': lambda k: schaller(k, EIS, T, (T, WEIS)), 'rider': lambda k: filz(k, BRA, T, None, .135), 'rider_1': lambda k: schaller(k, EIS2, WEIS), 'gunner': lambda k: kaeppi(k, SCHW, ROT27), 'musk': lambda k: barett(k, T, (WEIS,), .14, ROT27, SCHW, .05), 'skirm': lambda k: filz(k, GRA, GRU, T, .13), 'gren': lambda k: eisenhut27(k, EIS2, T, .13), 'drag': lambda k: morion(k, EIS2, T, None, EIS2), 'keg': lambda k: gugel(k, BRA, False)},
    ruecken={'*': lambda k: None, 'worker': lambda k: ruecklast(k, HOL27, (.16, .15, .06), .24), 'worker_1': kaesebrett, 'archer': lambda k: pfeile27(k, 3), 'archer_1': lambda k: pfeile27(k, 4), 'knight': lambda k: cape(k, T, 't', .26, .13, flare=1.5), 'rider': lambda k: cape(k, LED27, 'v', .24, .12), 'skirm': lambda k: ruecklast(k, LED27, (.13, .1, .05), .27)},
    schild={'*': lambda k, p, ry: tartsche(k, p, ry, T, .85), 'spear': lambda k, p, ry: tartsche(k, p, -.35, T, 1.), 'sword': lambda k, p, ry: buckler(k, p, -.3), 'rider_1': lambda k, p, ry: tartsche(k, p, ry, T, .95), 'knight': lambda k, p, ry: tartsche(k, p, ry, T, 1.05), 'rider': lambda k, p, ry: buckler(k, p, ry, .085)},
    speer={'*': lambda k, H: spearw(k, H, 1.0, -.24, KL, .012, HOL27, 1.05), 'spear_1': lambda k, H: pike(k, H, 1.32), 'rider_1': lambda k, H: spearw(k, H, 1.2, -.28, KL, .0125, HOL27, 1.1)}, klinge={'*': degen, 'sword_1': lambda k, H: zweihand(k, H, .56)}, lanze=lambda k, H: halbarte(k, H, .92, .95),
    bogen=dict(L=.31, wood=0x8a5a30, tip=T, rec=False), armbrust=armbrust27, signal=alphorn_, stab=stab27, linke={'healer': kraut27, '*': lambda k, H: None}, fahne=fahne27, bombe=bombe27,
    gewehr={'gunner': dict(L=.5, r=.026, lunte=True, stock=HOL27, metal=0xa8803c), 'musk': dict(L=.74, r=.0145, lunte=True, stock=LED27), 'skirm': dict(L=.84, r=.012, stock=HOL27), 'drag': dict(L=.42, r=.02, stock=HOL27, metal=EIS2)},
    fass=lambda k: (lat(k, [(.06, 0), (.12, .03), (.128, .12), (.12, .2), (.07, .24)], [HOL27, T, HOL27, HOL27], 9, cap=0x2a1c18), funke(k, LUNTE)),
    ross={'*': ross27, 'scout': lambda k: ross27(k, 0xb98a56, 0xe8d8b8), 'rider': lambda k: ross27(k, 0x7a4e30), 'rider_1': lambda k: ross27(k, 0x4a3226, 0x1c1512, sock=0xeee4d0), 'knight': lambda k: ross27(k, 0x8f8a84, 0x4a4644, True), 'drag': lambda k: ross27(k, 0x9a6238)},
    sitz={'*': (WEIS, SCHW), 'scout': (ROT27, SCHW), 'knight': (EIS, EIS2), 'rider_1': (GEL, SCHW), 'rider': (BRA, LED27), 'drag': (KREM, LED27)})
G27 = globals()
# ====================================================================== beidhändig geführte Stangenwaffen und Zweihänder
def zwei(v, r, feld='speer', oben=.0):
    """Fußfigur, die ihre Waffe mit beiden Händen vor dem Körper hält: rechte Hand unten, linke greift herüber; oben = Griffhöhe der linken Hand"""
    def f(k):
        A = v('arm', r, k) or a_()(k); c, w, z = A['c'], A['w'], A['zier']; kw = dict(skin=A['haut'] or v.haut, fist=A['faust'], w=w); [v(t, r, k) for t in ('bein', 'rumpf', 'kopf', 'ruecken')]
        def R(k): E = (.04, -.09, .02); h = TR.arm(k, 1, c, mt(c), E=E, H=(.0, -.13, .13), **kw); z and z(k, 1, E, h); v(feld, r, k, h)
        def L(k): E = (.0, -.085, .075); h = TR.arm(k, -1, c, mt(c), E=E, H=(.2, -.075 + oben, .145), **kw); z and z(k, -1, E, h)
        TR.arms(k, R, L, 0, 0, w)
    return f
# ====================================================================== eigene Einheit: Gewalthaufen-Pikenier
from eigen import Neu, NIX
def u_f27(k): sparsam(zwei(Neu(V27, {'*': 'spear_1'}, speer=lambda k, H: pike(k, H, 1.9, -.26, .15, 1.15), rumpf=lambda k: (wams(k, T, None, T, 1.05, LED27), harnisch(k, EIS, 1.07, True, True), katzbalger(k)), kopf=lambda k: barett(k, T, (WEIS, T), .15, WEIS, 0x5a3a22, .055), arm=a_(WEIS, None, 1.05, beide(puff(T, WEIS, 1.12), stulpe(T, 1.05))), bein=lambda k: geteilt(k, T, WEIS, SCHW, 1.08, None, T)), 'spear'), G27)(k)
def g27(k): morion(k, GEL, T, (T, WEIS, T), T)
def eine(r):
    if r in ('spear_1', 'sword_1'): return sparsam(zwei(V27, r, 'speer' if r == 'spear_1' else 'klinge', .0 if r == 'spear_1' else .03), G27)
    return sparsam(figur(V27, r), G27)
ALL = {n: U(eine(r)) for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f27{'_1' if r.endswith('_1') else ''}"]} | {'u_f27': U(u_f27)} | spaete(V27, g27, EIS, GEL, G27)
