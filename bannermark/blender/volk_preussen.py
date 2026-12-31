# Trachten für Volk 31 Preußen (Mark Brandenburg, 15.–18. Jahrhundert) aus dem Baukasten tracht.py, dazu die eigene Einheit Langer Kerl (u_f31) und die Truppen der späten Zeit (guard, rep, cuir).
# Früh Kittel, Kesselhüte und Schaller, später der Soldatenrock in Spielerfarbe mit roten oder preußischblauen Aufschlägen, weiße Westen und Kreuzriemen, Gamaschen, Zopf, Dreispitz, Grenadiermütze mit Blech.
from volk_schweiz import *
import volk_schweiz as M27
from mathutils import Matrix
from sea import tricorn, buttons, saber
H31, HA31 = 0xf0c6a4, 0xb08a52
WE, CR, SW, RO, GO, PB, JG, STA, STA2, LE, EI, GRAU, BRN, MES = 0xf7f3ea, 0xe6dabd, 0x2b2624, 0xb23a30, 0xe0b340, 0x2b4470, 0x47683c, 0xb9c1c8, 0x858e97, 0x74492c, 0x9a6c42, 0x8d8a80, 0x6b4c34, 0xf0cf6a
# ---------- Kopf ----------
def kopf31(k, c=HA31, bart_=None, zopf=False):
    head(k, H31, c, hairs=False); k.ball(c, (0, .5, -.03), (.086, .062, .064), 0, 0, (0, 0, 0)); bart_ and bart(k, c, bart_, .048)
    if zopf: k.rod(SW, (0, .5, -.085), (0, .37, -.11), .015, 4, .8); [k.ball(c, (s * .083, .505, .012), (.018, .026, .03), 0, 0, (0, 0, 0)) for s in (1, -1)]
def schnauz(k, c=HA31): two(k, [(-.05, .478, .078), (0, .496, .094), (.05, .478, .078), (.02, .478, .093), (-.02, .478, .093)], [(0, 4, 1), (4, 3, 1), (3, 2, 1)], tint(c, .72))
def dreispitz(k, trim=WE, kok=T, zopf=0xefe9dc, c=SW):
    """Dreispitz mit Borte und Kokarde in Spielerfarbe, weiß gepuderter Zopf"""
    kopf31(k, zopf, None, True); tricorn(k, .553, c, trim, .15); kok and k.ball(kok, (.085, .605, .06), .028, 0, m=mt(kok))
def adler_(k, y, z, s, c=GO):
    """Kleiner Adler: Rumpf und zwei Schwingen aus fünf Flächen"""
    P = [(0, 1), (-.22, .2), (0, -.8), (.22, .2), (-1, .75), (-.7, -.1), (1, .75), (.7, -.1)]; k.add([(x * s, y + v * s, z) for x, v in P], [(0, 1, 2, 3), (1, 4, 5), (3, 7, 6)], c, mt(c), jit=0)
def blech(k, h=.82, c=T, front=GO, puschel=WE, w=1., zeichen=T, haar=0xefe9dc):
    """Grenadiermütze: hoher spitzer Beutel, vorn das getriebene Messingblech mit Adler, unten der Aufschlag, oben der Puschel"""
    kopf31(k, haar, None, True); d = h - .55; f = lambda t: .55 + d * t; lat(k, [(.098 * w, .54), (.1 * w, f(.2)), (.066 * w, f(.62)), (.012, f(.97))], [RO, c, c], 7, (0, 0, -.014), cap=False)
    V = [(-.092 * w, .548, .07), (.092 * w, .548, .07), (.098 * w, f(.3), .078), (.062 * w, f(.72), .054), (0, f(1.), .024), (-.062 * w, f(.72), .054), (-.098 * w, f(.3), .078)]; two(k, V, [(0, 1, 2, 6), (6, 2, 3, 5), (5, 3, 4)], front); k.add([(x * .88, y + .01, z + .008) for x, y, z in V[:3] + V[6:]], [(0, 1, 2, 3)], RO, jit=0)
    adler_(k, f(.5), .076, .042 * w, zeichen); k.ball(puschel, (0, f(1.04), .0), .03 * w, 0, m=mt(puschel))
def kesselhut31(k, c=STA, band=T, r=.15): kopf31(k); krempe(k, .558, r, c, band, .08, .098, None, 10, -.016); k.box(LE, (0, .455, .062), (.1, .014, .03), b=0)
def schaller31(k, c=STA, band=T, visier=False, busch=None):
    kopf31(k); glocke(k, [(.103, .53), (.104, .59), (.078, .642), (0, .668)], c, 8, cap=False); two(k, [(-.092, .55, -.04), (.092, .55, -.04), (.06, .495, -.13), (0, .475, -.165), (-.06, .495, -.13)], [(0, 1, 2, 3, 4)], c); lat(k, [(.107, .572), (.106, .594)], band, 8, (0, 0, -.004), PI / 8, cap=False, m=mt(band)); visier and k.box(tint(c, .9), (0, .505, .073), (.13, .062, .05), b=0); busch and federn(k, busch, .64, .04, .17)
def muetze(k, c=T, rand=WE, haar=HA31, zipfel=False): kopf31(k, haar); glocke(k, [(.098, .552), (.1, .585), (.074, .628), (0, .642)], [rand, c, c], 8, cap=False); zipfel and two(k, [(-.03, .63, -.04), (.03, .63, -.04), (.06, .53, -.13), (.03, .5, -.12)], [(0, 1, 2, 3)], c, mt(c))
def filz31(k, c=BRN, band=T, r=.15, feder=None): kopf31(k); krempe(k, .56, r, c, band, .075, .09, None, 9, -.012); feder and federn(k, (feder,), .59, .08, .12)
def gugel31(k, c=T, saum=None): kopf31(k); nackentuch(k, c, .6, .2, .088, .12, .02, 6, .62); lat(k, [(.098, .57), (.09, .615), (.05, .645), (0, .65)], c, 8, (0, 0, -.012), PI / 8, cap=False); kragen(k, c, .148, .345, .44, 8, saum)
def tschapka(k):
    """Ulanenmütze: Kappe mit viereckigem Deckel in Spielerfarbe und Stutz"""
    kopf31(k); lat(k, [(.098, .545), (.096, .6), (.062, .625)], [SW, SW], 8, (0, 0, -.006), cap=False); k.add([(x * r, y, z * r - .006) for r, y in ((.056, .62), (.088, .685)) for x, z in ((1, 1), (1, -1), (-1, -1), (-1, 1))], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)], T, 't'); [k.rod(GO, (0, .687, -.006), (x * .088, .687, z * .088 - .006), .006, 3) for x, z in ((1, 1), (-1, 1))]; two(k, [(-.07, .555, .08), (.07, .555, .08), (.05, .545, .135), (-.05, .545, .135)], [(0, 1, 2, 3)], SW); k.ball(WE, (.05, .73, .07), (.022, .05, .022), 0, 0)
def pickel(k, c=SW):
    """Lederhelm mit Metallspitze, Adler und Schuppenketten"""
    kopf31(k, HA31, .045); glocke(k, [(.102, .54), (.103, .59), (.08, .645), (.0, .665)], c, 8, cap=False); two(k, [(-.075, .55, .075), (.075, .55, .075), (.05, .54, .135), (-.05, .54, .135)], [(0, 1, 2, 3)], c); two(k, [(-.07, .55, -.075), (.07, .55, -.075), (.045, .52, -.13), (-.045, .52, -.13)], [(0, 1, 2, 3)], c); k.cone(GO, (0, .655, -.004), .022, .1, 5); adler_(k, .6, .106, .034)
# ---------- Rumpf ----------
def weste(k, w, c=WE): k.add([(-.014 * w, .245, .087 * w), (.014 * w, .245, .087 * w), (.022 * w, .412, .078 * w), (-.022 * w, .412, .078 * w)], [(0, 1, 2, 3)], c, mt(c), jit=0)
def rock31(k, auf=RO, w=1.04, c=T, kn=GO, gurt=WE, wes=WE, lang=.07, rabatt=True):
    """Soldatenrock in Spielerfarbe: Rabatten, Kragen und umgeschlagene Schoßecken in der Regimentsfarbe, zwei Knopfreihen"""
    wams(k, c, None, c, w, gurt); lat(k, [(.152 * w, lang), (.13 * w, .16), (.1 * w, .24)], c, 8, s=(1, 1, .86), cap=False, m=mt(c)); weste(k, w, wes)
    for s in (1, -1):
        o = (lambda f: f if s > 0 else f[::-1]); rabatt and k.add([(s * .014 * w, .262, .088 * w), (s * .046 * w, .262, .082 * w), (s * .056 * w, .4, .07 * w), (s * .022 * w, .412, .08 * w)], [o((0, 1, 2, 3))], auf, mt(auf), jit=0); [k.add([(s * a * w, lang - .002, z * b * w), (s * .112 * w, lang - .002, z * .09 * w), (s * .06 * w, .17, z * .106 * w)], [o((0, 1, 2)) if z > 0 else o((2, 1, 0))], auf, mt(auf), jit=0) for z, a, b in ((1, .03, .131), (-1, .03, .131))]
        rabatt and [k.add([(s * (.034 + .004 * i) * w - .006, y, (.0905 - .003 * i) * w), (s * (.034 + .004 * i) * w + .006, y, (.0905 - .003 * i) * w), (s * (.034 + .004 * i) * w, y + .013, (.0905 - .003 * i) * w)], [(0, 1, 2)], kn, jit=0) for i, y in enumerate((.28, .322, .364))]
    lat(k, [(.08 * w, .402), (.06, .452)], auf, 8, s=(1, 1, .84), cap=False)
def kreuz31(k, w=1.): [strap(k, s, WE, .024, .405, .235, .004 + .09 * (w - 1), f=w) for s in (1, -1)]; k.box(GO, (0, .318, .1 * w), (.028, .028, .008), b=0)
def patrone(k, c=SW, s=-1): k.box(c, (s * .118, .15, -.03), (.05, .075, .1), b=0); k.box(GO, (s * .145, .155, -.03), (.006, .03, .04), b=0)
def waffenrock(k, c2=WE, w=1.04, gurt=LE, brust_=True):
    """Mittelalterlicher Waffenrock, unten geteilt gesäumt, mit Adler"""
    wams(k, T, None, T, w, gurt); lat(k, [(.142 * w, .085), (.128 * w, .16), (.1 * w, .235)], T, 8, s=(1, 1, .84), cap=False, m='t'); lat(k, [(.1445 * w, .082), (.1415 * w, .105)], c2, 8, s=(1, 1, .84), cap=False, m=mt(c2)); brust_ and adler_(k, .34, .086 * w, .042)
def dolman(k, c=T, w=1.0, schnur=WE):
    """Husarenjacke mit Verschnürung quer über der Brust"""
    wams(k, c, None, c, w, None or RO); [k.add([(-q * w, y, .078 * w), (0, y - .006, .092 * w), (q * w, y, .078 * w), (q * w, y + .012, .078 * w), (0, y + .006, .092 * w), (-q * w, y + .012, .078 * w)], [(0, 1, 4, 5), (1, 2, 3, 4)], schnur, mt(schnur), jit=0) for y, q in ((.268, .05), (.298, .054), (.328, .058), (.358, .056), (.386, .05))]
def umhang_pelz(k, c=PB, pelz=0x4a3a30):
    """Über die linke Schulter gehängter Pelz mit leerem Ärmel und Pelzrand"""
    P = [(-.045, .43, -.055), (-.14, .425, .015), (-.185, .3, .03), (-.19, .155, .01), (-.13, .15, -.12), (-.02, .19, -.13), (-.02, .4, -.09)]; two(k, P, [(0, 1, 2, 6), (6, 2, 4, 5), (2, 3, 4)], c, mt(c)); [k.rod(pelz, P[a], P[b], .02, 4) for a, b in ((3, 4), (4, 5), (0, 1), (2, 3))]; k.rod(c, (-.165, .39, .03), (-.205, .15, .06), .032, 5, 1.1, m=mt(c)); k.rod(pelz, (-.203, .165, .058), (-.207, .13, .062), .042, 5); [k.rod(WE, (-.05 - i * .035, .4 - i * .055, -.112 + i * .02), (-.12 - i * .02, .39 - i * .06, -.062 + i * .02), .006, 3) for i in range(3)]
# ---------- Waffen ----------
def pike31(k, H, L=1.75, low=-.26, lean=.14, s=1.): b, a = schaft(k, H, L, low, EI, .0125, lean); klinge_(k, b, a, [(-.011, -.03), (.011, -.03), (.024 * s, .03), (0, .13 * s), (-.024 * s, .03)], KL, .013); k.add([(b[0] + e * .003, b[1] - y, b[2] - z - y * lean) for e in (0,) for y, z in ((.07, 0), (.07, .16), (.16, .1), (.2, 0))], [(0, 1, 2, 3), (3, 2, 1, 0)], T, 't', jit=0)
def helmbarte31(k, H, L=1.0, s=1., low=-.26, lean=.1): halbarte(k, H, L, s, low, lean)
def degen31(k, H, L=.34): swordw(k, H, L, .03, KL, GO, .5)
def pallasch(k, H, L=.46): swordw(k, H, L, .034, KL, GO, .5)
def adlerschild(k, p, ry, s=1., C=T, c2=WE):
    """Reiterschild in Spielerfarbe mit Adler"""
    form(k, p, ry, [(x * s, y * s) for x, y in ((-.095, .12), (-.09, -.03), (0, -.155), (.09, -.03), (.095, .12))], C, c2, 1.1, .025)
    with k.at(p, ry): adler_(k, .0, .034, .066 * s)
def fahne31(k, H):
    """Regimentsfahne: Spielerfarbe mit weißen Eckkeilen und Adler"""
    x, y, z = mast_(k, H, 1.26, c=WE, knauf=GO); y -= .05; h, w = .44, .48; f = lambda u: -.035 * math.sin(u * 6); U = (0, .16, .32, w); V = [(x + u, y - q * h, z + f(u)) for u in U for q in (0, 1)]; two(k, V, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(3)], T, 't')
    for e in (.006, -.006):
        for a, b, c in (((0, 0), (.12, 0), (0, .12)), ((w, 0), (w, .12), (w - .12, 0)), ((w, h), (w - .12, h), (w, h - .12)), ((0, h), (0, h - .12), (.12, h))): m = (w / 2 + (a[0] - w / 2) * .4, h / 2 + (a[1] - h / 2) * .4); k.add([(x + u, y - v, z + f(u) + e) for u, v in (a, b, m, c)], [(0, 1, 2, 3), (3, 2, 1, 0)], WE, jit=0)
        with k.at((x + w / 2, y - h / 2, z + f(w / 2) + e * 1.5), 0 if e > 0 else PI): adler_(k, 0, 0, .085)
def querpfeife(k, H): k.rod(EI, (H[0] - .02, H[1] + .02, H[2] - .02), (H[0] + .2, H[1] + .05, H[2] + .06), .011, 5); k.rod(GO, (H[0] + .17, H[1] + .044, H[2] + .05), (H[0] + .2, H[1] + .05, H[2] + .06), .014, 5)
def stab31(k, H): x, y, z = stab_(k, H, .62, c=EI); licht(k, (x, y + .05, z)); k.box(GO, (x, y + .02, z), (.09, .016, .016), b=0); k.cyl(T, (x, y - .07, z), .021, .045, 5, m='t')
def trommel31(k): lat(k, [(.075, 0), (.075, .02), (.072, .1), (.075, .12)], [WE, T, WE], 8, (-.11, .1, .08), cap=KREM)
def tornister(k, c=0x8a6a4a): k.box(c, (0, .3, -.125), (.15, .13, .07), b=0); k.rod(CR, (-.09, .385, -.125), (.09, .385, -.125), .03, 6)
def kartoffelkiepe(k): lat(k, [(.06, .17), (.095, .3), (.1, .36)], EI, 7, (0, 0, -.15), cap=0x4a3626); [k.ball(0xd8b06a, (x, .375, -.15 + z), .036, 0) for x, z in ((-.045, .02), (.04, .03), (0, -.045), (.0, .0))]
# ---------- Pferd ----------
def decke31(k, adler=True, saum=RO):
    """Schabracke, hinten höher und breiter, damit Kruppe und Schweif nicht durchstechen; weiß gesäumt, hinten auf jeder Seite ein Adler"""
    k.st.append(k.st[-1] @ Matrix.Diagonal((1, 1.055, 1, 1))); decke(k, [(-.335, .118), (-.24, .145), (-.1, .138), (.0, .13), (.18, .137), (.305, .102)], .215, T, WE, None); k.st.pop()
    for s in (1, -1):
        with k.at((s * .182, .33, -.2), s * PI / 2, 1, 0, 0): adler_(k, 0, .004, .052)
def ross31(k, c=0x6a4630, mane=0x1f1712, lang=False, **kw): pferd(k, c, mane, maehne='kurz', dick=1.05, **kw); decke31(k) if lang else (decke(k, [(-.24, .135), (-.08, .115), (.12, .122)], .3, T, WE, None)); zaum(k, LE, GO); return SY
bn = lambda c, s=SW, w=1., wd=None: lambda k: hose(k, c, s, w, wd)
GAM = lambda w=1.03: bn(WE, SW, w, SW)                                  # weiße Kniehose, schwarze Gamaschen
V31 = Volk(31, H31,
    bein={'*': GAM(), 'worker': bn(BRN, SW, 1., WE), 'worker_1': bn(PB, SW, 1., CR), 'scout': bn(CR), 'spear': bn(CR, LE), 'spear_1': bn(WE, LE, 1.03, T), 'sword': bn(RO, LE, 1., WE), 'sword_1': bn(STA2, STA2, 1.05, STA), 'archer': bn(GRAU, LE), 'archer_1': bn(T, LE, 1., CR), 'xbow': bn(CR, LE, 1., T), 'healer': bn(SW), 'banner': GAM(1.05), 'gunner': bn(BRN, SW, 1.03, CR), 'musk': GAM(), 'skirm': bn(0xd8c9a0, SW, 1., SW), 'gren': GAM(1.06), 'keg': bn(GRAU, SW, 1.04)},
    arm={'*': a_(T, zier=stulpe(RO, 1.12)), 'worker': a_(WE), 'worker_1': a_(WE, zier=stulpe(PB)), 'scout': a_(T, zier=stulpe(WE)), 'spear': a_(T, zier=stulpe(CR)), 'spear_1': a_(STA2, zier=stulpe(T)), 'sword': a_(T, zier=stulpe(RO, 1.05)), 'sword_1': a_(STA, None, 1.04, stulpe(T, 1.06)), 'archer': a_(CR, zier=stulpe(LE)), 'archer_1': a_(T, zier=stulpe(LE)), 'xbow': a_(T, zier=stulpe(STA2)), 'healer': a_(SW, zier=stulpe(WE)), 'banner': a_(T, None, 1.04, stulpe(PB, 1.15)), 'knight': a_(STA, None, 1.03, stulpe(STA2, 1.08)), 'rider': a_(T, zier=stulpe(WE)), 'rider_1': a_(T, zier=stulpe(RO, 1.1)),
         'gunner': a_(T, zier=stulpe(LE)), 'skirm': a_(T, zier=stulpe(JG, 1.12)), 'gren': a_(T, None, 1.05, stulpe(RO, 1.15)), 'keg': a_(WE, None, 1.05), 'drag': a_(T, zier=stulpe(WE, 1.12))},
    rumpf={'*': lambda k: rock31(k), 'worker': lambda k: (wams(k, T, None, BRN, 1., LE), schuerze(k, CR, .12, .16, .1, .115), ausschnitt(k)), 'worker_1': lambda k: (wams(k, T, None, PB, 1.02), schuerze(k, WE, .13, .19, .095, .118), kragen(k, WE, .12, .375, .445, 8)), 'scout': lambda k: (rock31(k, WE, .98, gurt=LE, rabatt=False),),
           'spear': lambda k: (kittel(k, T, 1.01, LE, CR), dolch(k)), 'spear_1': lambda k: (waffenrock(k, WE, 1.03, LE, False), harnisch(k, STA2, 1.03, False, True, None), adler_(k, .33, .112, .04)), 'sword': lambda k: (waffenrock(k, RO, 1.02), dolch(k, 1)), 'sword_1': lambda k: (waffenrock(k, WE, 1.06, LE, False), harnisch(k, STA, 1.07, False, True, None), adler_(k, .335, .116, .046, T), katzbalger(k)),
           'archer': lambda k: (kittel(k, T, .99, LE, WE), strap(k, -1, LE, .022)), 'archer_1': lambda k: (waffenrock(k, WE, 1.01), strap(k, -1, SW, .022, o=.004)), 'xbow': lambda k: (wams(k, T, None, T, 1.02), kragen(k, STA2, .13, .36, .445, 8), koecher27(k, 2)), 'healer': lambda k: (kittel(k, T, 1.03, SW, WE), kragen(k, SW, .14, .34, .44, 8), two(k, [(-.03, .43, .075), (.03, .43, .075), (.04, .34, .1), (0, .35, .1), (-.04, .34, .1)], [(0, 4, 3, 2, 1)], WE)), 'banner': lambda k: (rock31(k, PB, 1.04, gurt=GO), strap(k, 1, GO, .03, o=.006)),
           'knight': lambda k: (waffenrock(k, WE, 1.05, LE, False), harnisch(k, STA, 1.08, False, True, None), adler_(k, .335, .116, .05, T)), 'rider': lambda k: (rock31(k, WE, 1., gurt=RO, lang=.12), strap(k, -1, WE, .02)), 'rider_1': lambda k: (rock31(k, RO, 1.03, gurt=GO, lang=.12), strap(k, -1, WE, .024)),
           'gunner': lambda k: (kittel(k, T, 1.02, LE, BRN), strap(k, 1, LE, .032), tasche(k, SW, -1)), 'musk': lambda k: (rock31(k, RO, 1.03), kreuz31(k, 1.03), patrone(k)), 'skirm': lambda k: (rock31(k, JG, 1., gurt=LE, wes=JG, rabatt=False), strap(k, 1, LE, .024)), 'gren': lambda k: (rock31(k, RO, 1.05, wes=CR), strap(k, 1, WE, .036, o=.006, f=1.05), patrone(k)), 'drag': lambda k: (rock31(k, WE, 1.02, wes=CR, lang=.12), strap(k, 1, WE, .03, o=.004)), 'keg': lambda k: (wams(k, T, None, T, 1.05, LE), schuerze(k, LE, .13, .2, .1, .13))},
    kopf={'*': lambda k: dreispitz(k), 'worker': lambda k: filz31(k, 0xc9b07a, T, .165), 'worker_1': lambda k: muetze(k, WE, T, HA31), 'scout': lambda k: dreispitz(k, GO, WE, HA31), 'spear': lambda k: kesselhut31(k, STA2), 'spear_1': lambda k: schaller31(k, STA2, T), 'sword': lambda k: kesselhut31(k, STA, RO, .14), 'sword_1': lambda k: schaller31(k, STA, GO, True, (T,)), 'archer': lambda k: filz31(k, STRAW, T, .165), 'archer_1': lambda k: gugel31(k, T, CR), 'xbow': lambda k: schaller31(k, STA2, WE), 'healer': lambda k: muetze(k, SW, T, GRAU), 'banner': lambda k: dreispitz(k, GO, WE),
          'knight': lambda k: schaller31(k, STA, T, True, (T, WE, T)), 'rider': tschapka, 'rider_1': lambda k: blech(k, .72, T, MES, T, .97, PB), 'gunner': lambda k: muetze(k, T, SW, HA31, True), 'musk': lambda k: dreispitz(k), 'skirm': lambda k: dreispitz(k, JG, T, HA31), 'gren': lambda k: blech(k, .8, T, GO, WE), 'drag': lambda k: (dreispitz(k, WE, None), k.ball(T, (.075, .67, .04), (.024, .065, .024), 0, 0, m='t')), 'keg': lambda k: muetze(k, T, LE, BRN)},
    ruecken={'*': lambda k: None, 'worker': kartoffelkiepe, 'worker_1': lambda k: ruecklast(k, EI, (.16, .13, .06), .24), 'archer': lambda k: pfeile28(k, 3), 'archer_1': lambda k: pfeile28(k, 4), 'knight': lambda k: cape(k, T, 't', .26, .13, flare=1.5), 'musk': tornister, 'gren': lambda k: k.box(SW, (0, .28, -.115), (.12, .1, .05), b=0), 'skirm': lambda k: ruecklast(k, BRN, (.13, .1, .05), .27)},
    schild={'*': lambda k, p, ry: adlerschild(k, p, ry, .9), 'spear': lambda k, p, ry: adlerschild(k, p, -.35, 1.05), 'sword': lambda k, p, ry: rund(k, p, -.3, .1, (T, WE), T, GO, 9, .03, 1.2), 'knight': lambda k, p, ry: adlerschild(k, p, ry, 1.05), 'rider': lambda k, p, ry: None, 'rider_1': lambda k, p, ry: None},
    speer={'*': lambda k, H: spearw(k, H, 1.12, -.24, KL, .012, EI, 1.05), 'spear_1': lambda k, H: pike31(k, H, 1.35), 'rider': lambda k, H: ulanenlanze(k, H, 1.15), 'rider_1': lambda k, H: ulanenlanze(k, H, 1.3)}, klinge={'*': lambda k, H: helmbarte31(k, H, .62, .85, -.2, .25), 'sword_1': lambda k, H: helmbarte31(k, H, .98, 1.15)}, lanze=lambda k, H: spearw(k, H, 1.25, -.3, KL, .015, T, 1.2),
    bogen=dict(L=.31, wood=EI, tip=T, rec=False), armbrust=armbrust27, signal=querpfeife, stab=stab31, linke={'healer': lambda k, H: (k.box(LE, (H[0], H[1] - .03, H[2] + .03), (.08, .1, .035), b=0), k.box(CR, (H[0], H[1] - .03, H[2] + .032), (.07, .085, .04), b=0)), '*': lambda k, H: None}, fahne=fahne31, bombe=bombe27,
    gewehr={'gunner': dict(L=.5, r=.026, lunte=True, stock=EI, metal=0xa8803c), 'musk': dict(L=.8, r=.0145, stock=BRN, bay=True), 'skirm': dict(L=.7, r=.016, stock=EI), 'drag': dict(L=.46, r=.016, stock=BRN, metal=STA2)},
    fass=lambda k: (lat(k, [(.06, 0), (.12, .03), (.128, .12), (.12, .2), (.07, .24)], [EI, T, EI, EI], 9, cap=0x2a1c18), funke(k, LUNTE)),
    ross={'*': ross31, 'scout': lambda k: ross31(k, 0xb98a56, 0x3a2a1e), 'rider': lambda k: ross31(k, 0x7a4e30), 'rider_1': lambda k: ross31(k, 0x4a3226, 0x1c1512, sock=0xeee4d0), 'knight': lambda k: ross31(k, 0x8f8a84, 0x4a4644, True), 'drag': lambda k: ross31(k, 0x9a6238)},
    sitz={'*': (WE, SW), 'scout': (CR, SW), 'knight': (STA, STA2), 'rider_1': (T, SW), 'rider': (GRAU, SW), 'drag': (CR, SW)})
def ulanenlanze(k, H, L):
    """Ulanenlanze mit zweifarbigem Fähnchen"""
    b, a = schaft(k, H, L, -.28, SW, .0125, .12); klinge_(k, b, a, [(-.01, -.03), (.01, -.03), (.02, .03), (0, .12), (-.02, .03)], KL, .012); q = lambda y, z: (b[0], b[1] - y, b[2] - z - y * .12); [k.add([q(*u) for u in P], [(0, 1, 2), (2, 1, 0)] if len(P) == 3 else [(0, 1, 2, 3), (3, 2, 1, 0)], c, mt(c), jit=0) for P, c in ((((.05, 0), (.07, .24), (.115, .16), (.115, 0)), T), (((.115, 0), (.115, .16), (.17, .25), (.18, 0)), WE))]
G31 = globals()
# ====================================================================== eigene Einheit: Langer Kerl
from eigen import Neu, NIX
def gross(k, sx, sy):
    """Streckt die fertige Figur samt Gelenkpunkten: ein Mann von Gardemaß"""
    for n, L in k.L.items(): L[0][:] = [type(v)((v[0] * sx, v[1] * sy, v[2] * sx)) for v in L[0]]
    for q in k.parts.values(): p = q['p']; q['p'] = type(p)((p[0] * sx, p[1] * sy, p[2] * sx))
def ruckgewehr(k, bay=True):
    """Muskete am Riemen schräg auf dem Rücken, Mündung über der linken Schulter"""
    A, B = V3((.1, .1, -.125)), V3((-.11, .74, -.15)); q = lambda t: tuple(A.lerp(B, t)); k.rod(BRN, q(-.1), q(.12), .032, 4, .6); k.rod(BRN, q(.1), q(.72), .019, 5, .8); k.rod(STA2, q(.5), q(1.), .012, 5); k.cone(KL, q(.99), .011, .17, 4, (0, 0, .3)); [k.cyl(GO, q(t), .021, .014, 5, 1, (0, 0, .3)) for t in (.4, .66)]
def u_f31(k):
    sparsam(figur(Neu(V31, {'*': 'gren'}, rumpf=lambda k: (rock31(k, RO, 1.07, wes=RO, gurt=WE, lang=.05), strap(k, 1, WE, .034, o=.006, f=1.07), strap(k, -1, WE, .026, o=.012, f=1.07), k.box(GO, (0, .245, .1), (.05, .04, .012), b=0), patrone(k), saber(k, (-.15, .17, -.04), .9), k.rod(GO, (.05, .335, .098), (.05, .37, .092), .011, 4)),
        kopf=lambda k: (blech(k, .95, RO, GO, T, 1.04, T), schnauz(k, 0x6a4a2c)), arm=a_(T, WE, 1.06, stulpe(RO, 1.28)), bein=lambda k: hose(k, WE, SW, 1.06, WE), ruecken=ruckgewehr), 'gren'), G31)(k); gross(k, 1.08, 1.17)
def g31(k): blech(k, .88, PB, STA, T, 1.02, T)                          # Grenadiergarde: silbernes Blech, blauer Beutel
def eine31(r): return sparsam(zwei(V31, r, 'speer' if r == 'spear_1' else 'klinge', .0 if r == 'spear_1' else .02), G31) if r in ('spear_1', 'sword_1') else sparsam(figur(V31, r), G31)
ALL = {n: U(eine31(r)) for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f31{'_1' if r.endswith('_1') else ''}"]} | {'u_f31': U(u_f31)} | spaete(V31, g31, STA, WE, G31)
