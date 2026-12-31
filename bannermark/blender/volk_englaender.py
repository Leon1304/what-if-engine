# Trachten für Volk 29 Engländer (15.–18. Jahrhundert) aus dem Baukasten tracht.py, dazu die eigene Einheit Langbogenschütze (u_f29) und die Truppen der späten Zeit (guard, rep, cuir).
# Gesteppte Jacken, Wappenröcke mit weißer Rose, Schaller und Kesselhüte, weiße Bundhauben, flache Tudorbarette, Faltenröcke, mannshohe Langbögen, Hippen, Faustschilde.
from volk_schweiz import *
import volk_schweiz as M27
H29, HA29 = 0xf0c4a0, 0x8a5226
from mathutils import Matrix
WE, CR, SW, RO, GO, GRN, STA, STA2, LE, EIB, GRAU, BRN, SEN = 0xf7f3ea, 0xe6dabd, 0x2b2624, 0xa8322c, 0xe0b340, 0x47683c, 0xb9c1c8, 0x858e97, 0x74492c, 0xc08a4a, 0x8d8a80, 0x6b4c34, 0xc99a45
# ---------- Kopf ----------
def kopf29(k, c=HA29, bart_=None): head(k, H29, c, hairs=False); k.ball(c, (0, .5, -.03), (.086, .062, .064), 0, 0, (0, 0, 0)); bart_ and bart(k, c, bart_, .048)
def haube29(k, c=WE, rand=None): kopf29(k); glocke(k, [(.101, .546), (.099, .588), (.07, .632), (0, .644)], [rand or c, c, c], 8, cap=False); [k.box(c, (s * .083, .505, .02), (.014, .07, .05), b=0, m=mt(c)) for s in (1, -1)]
def tudor(k, c=SW, band=T, feder=None, bart_=None, r=.128):
    """Flaches Tudorbarett: breiter weicher Teller über schmalem Band"""
    kopf29(k, HA29, bart_); lat(k, [(.096, .553), (.098, .58), (r, .592), (r * .94, .622), (0, .634)], [band, c, c, c], 9, (0, 0, -.006), cap=False, m=mt(c)) if c == T else (lat(k, [(.097, .553), (.099, .582)], band, 9, (0, 0, -.006), cap=False, m=mt(band)), lat(k, [(.098, .58), (r, .592), (r * .94, .622), (0, .634)], c, 9, (0, 0, -.006), cap=False)); feder and federn(k, (feder,), .6, .085, .11)
def kesselhut(k, c=STA, band=T, r=.15): kopf29(k); krempe(k, .558, r, c, band, .085, .098, None, 10, -.012); k.box(LE, (0, .455, .062), (.1, .014, .03), b=0)
def schaller29(k, c=STA, band=T, visier=False, busch=None):
    """Englische Schaller: runde Glocke mit Grat und kurzem Nackenschirm"""
    kopf29(k); glocke(k, [(.103, .53), (.104, .59), (.08, .645), (0, .672)], c, 8, cap=False); two(k, [(-.09, .54, -.045), (.09, .54, -.045), (.06, .5, -.125), (-.06, .5, -.125)], [(0, 1, 2, 3)], c); k.box(tint(c, 1.12), (0, .655, -.01), (.014, .035, .14), b=0); lat(k, [(.107, .572), (.106, .592)], band, 8, (0, 0, -.004), PI / 8, cap=False, m=mt(band)); visier and k.box(tint(c, .9), (0, .515, .075), (.13, .05, .05), b=0); busch and federn(k, busch, .64, .04, .17)
def gugel29(k, c=T, saum=None): kopf29(k); nackentuch(k, c, .6, .2, .088, .12, .02, 6, .62); lat(k, [(.098, .57), (.09, .615), (.05, .645), (0, .65)], c, 8, (0, 0, -.012), PI / 8, cap=False); kragen(k, c, .148, .345, .44, 8, saum)
def strohhut29(k, band=T): kopf29(k); krempe(k, .56, .17, STRAW, band, .055, .09, None, 9, -.006)
# ---------- Rumpf ----------
def rose_(k, y=.335, z=.086, r=.026, c=WE, m2=GO):
    """Rose als Abzeichen: Fünfeck mit Kerbblättern und goldener Mitte"""
    P = [(math.sin(i * PI / 5) * (r if i % 2 == 0 else r * .72), y + math.cos(i * PI / 5) * (r if i % 2 == 0 else r * .72), z) for i in range(10)]; k.add(P, [tuple(reversed(range(10)))], c, mt(c), jit=0); k.add([(-.007, y - .007, z + .004), (.007, y - .007, z + .004), (.007, y + .007, z + .004), (-.007, y + .007, z + .004)], [(0, 1, 2, 3)], m2, jit=0)
def jack(k, c=CR, w=1.03, rock=T, gurt=LE):
    """Gesteppte Jacke: senkrechte Nähte, kurzer Schoß"""
    wams(k, c, None, rock, w, gurt); [k.add([(x - .003, .262, (.083 - abs(x) * .2) * w + .002), (x + .003, .262, (.083 - abs(x) * .2) * w + .002), (x + .003, .4, (.066 - abs(x) * .2) * w + .006), (x - .003, .4, (.066 - abs(x) * .2) * w + .006)], [(0, 1, 2, 3)], tint(c, .72) if c != T else WE, jit=0) for x in (-.05, -.025, 0, .025, .05)]
def rock29(k, c=T, falten_=WE, w=1.04, gurt=SW, brust_=None):
    """Wappenrock mit knielangem Faltenschoß"""
    wams(k, c, None, c, w, gurt); lat(k, [(.142 * w, .085), (.128 * w, .16), (.1 * w, .235)], c, 8, s=(1, 1, .84), cap=False, m=mt(c))
    for i in range(8): a = (i + .5) / 8 * TAU; q = lambda d, r, y: (math.sin(a + d) * r * w, y, math.cos(a + d) * r * w * .84); k.add([q(-.1, .144, .086), q(.1, .144, .086), q(.1, .103, .232), q(-.1, .103, .232)], [(0, 1, 2, 3)], falten_, mt(falten_), jit=0)
    brust_ and rose_(k, .335, .088, .032, brust_)
def kettensaum(k, c=STA2, w=1.02): lat(k, [(.134 * w, .125), (.13 * w, .165)], c, 8, s=(1, 1, .83), cap=False)
def halskrause(k, r=.085): lat(k, [(.05, .435), (r, .447), (r, .46), (.05, .468)], WE, 9, s=(1, 1, .92), cap=False)
def pfeile29(k, n=4):
    """Pfeilbündel schräg im Gürtel, Befiederung nach hinten"""
    k.box(LE, (-.1, .235, -.06), (.05, .05, .05), (.6, 0, .2), b=0); [k.rod(CUT, (-.075 + i * .012, .12, .02), (-.13 + i * .012, .37, -.14), .006, 3) for i in range(n)]; k.box(WE, (-.108, .345, -.122), (.055, .06, .02), (.57, 0, .2), b=0)
def pfahl(k):
    """Angespitzter Pfahl quer über dem Rücken, gegen Reiter in den Boden zu schlagen"""
    k.rod(BRN, (.11, .08, -.115), (-.1, .6, -.135), .02, 5); k.cone(CUT, (-.1, .595, -.135), .021, .1, 5, (0, 0, .38)); k.box(ROPE, (.01, .33, -.122), (.055, .025, .05), (0, 0, .38), b=0)
def schwert29(k, s=-1): k.rod(SW, (s * .135, .05, -.1), (s * .118, .23, .02), .013, 4); k.box(GO, (s * .118, .232, .022), (.055, .012, .02), b=0); k.rod(LE, (s * .118, .235, .023), (s * .116, .285, .045), .01, 4)
# ---------- Waffen ----------
def hippe(k, H, L=1.0, s=1., low=-.26, lean=.1):
    """Hippe (bill): gebogene Hakenklinge nach vorn, Stoßspitze oben, Dorn hinten"""
    b, a = schaft(k, H, L, low, EIB, .0145, lean); klinge_(k, b, a, [(-.014, -.12), (.014, -.12), (.03, -.05), (.036, .02), (.06, .065), (.1, .075), (.125, .035), (.135, .09), (.105, .135), (.05, .135), (.022, .1), (.012, .25), (0, .29), (-.012, .1), (-.022, .02), (-.08, .0), (-.022, -.03)] if s == 1 else [(x * s, y * s) for x, y in ((-.014, -.12), (.014, -.12), (.03, -.05), (.036, .02), (.06, .065), (.1, .075), (.125, .035), (.135, .09), (.105, .135), (.05, .135), (.022, .1), (.012, .25), (0, .29), (-.012, .1), (-.022, .02), (-.08, .0), (-.022, -.03))], KL, .015); k.cyl(T, (b[0], b[1] - .17, b[2] - .17 * lean), .022, .06, 5, m='t')
def schwertk(k, H, L=.35): swordw(k, H, L, .034, KL, GO, .5)
def faustschild(k, p, ry, r=.09): rund(k, p, ry, r, (STA, T), WE, GO, 9, .03, 1.2)
def wappen29(k, p, ry, s=1., C=T):
    """Dreiecksschild mit weißer Rose"""
    form(k, p, ry, [(x * s, y * s) for x, y in ((-.095, .12), (-.09, -.03), (0, -.155), (.09, -.03), (.095, .12))], C, WE, 1.1, .025)
    with k.at(p, ry): rose_(k, .01, .032, .055 * s)
def fahne29(k, H):
    """Lange Standarte mit gespaltenem Ende: weißes Feld mit Rose am Mast, dahinter Spielerfarbe"""
    x, y, z = mast_(k, H, 1.24, c=EIB, knauf=GO); y -= .05; f = lambda u: -.04 * math.sin(u * 6); q = lambda u, v: (x + u, y - .02 - v, z + f(u)); two(k, [q(0, 0), q(.19, .02), q(.19, .34), q(0, .36)], [(0, 1, 2, 3)], WE); two(k, [q(.19, .02), q(.42, .05), q(.42, .31), q(.19, .34)], [(0, 1, 2, 3)], T, 't'); two(k, [q(.42, .05), q(.64, .08), q(.53, .18), q(.42, .18)], [(0, 1, 2, 3)], T, 't'); two(k, [q(.42, .18), q(.53, .18), q(.64, .28), q(.42, .31)], [(0, 1, 2, 3)], T, 't')
    for e in (0, PI):
        with k.at((x + .095, y - .2, z + f(.095)), e): rose_(k, 0, .018, .085, T)
def trompete(k, H):
    k.tube(GO, [(H[0], H[1], H[2] - .04), (H[0], H[1] + .06, H[2] + .12), (H[0], H[1] + .13, H[2] + .28)], [.01, .012, .036], 6); two(k, [(H[0], H[1] + .03, H[2] + .04), (H[0], H[1] + .09, H[2] + .19), (H[0], H[1] - .07, H[2] + .2), (H[0], H[1] - .13, H[2] + .05)], [(0, 1, 2, 3)], T, 't')
def stab29(k, H): x, y, z = stab_(k, H, .64, c=EIB); licht(k, (x, y + .05, z)); k.box(GO, (x, y + .02, z), (.1, .016, .016), b=0); k.cyl(T, (x, y - .07, z), .021, .045, 5, m='t')
def decke29(k):
    """Lange Schabracke, hinten höher und breiter als LANG, damit das Hinterteil nicht durchsticht"""
    k.st.append(k.st[-1] @ Matrix.Diagonal((1, 1.05, 1, 1))); decke(k, [(-.325, .115), (-.24, .14), (-.1, .135), (.0, .128), (.18, .135), (.305, .1)], .21, T, WE, None); k.st.pop()
def ross29(k, c=0x8a5a34, mane=0x2a1d16, lang=False, **kw): pferd(k, c, mane, maehne='kurz', dick=1.05, **kw); decke29(k) if lang else decke(k, SATTEL, .33, T, WE, None); zaum(k, LE, GO); return SY
def wolle(k): k.blob(WE, (0, .3, -.14), (.1, .09, .07), 0, .1); k.rod(LE, (-.1, .3, -.14), (.1, .3, -.14), .012, 4)
BOG = dict(L=.31, wood=EIB, tip=WE, rec=False)
bn = lambda c, s=LE, w=1., wd=None: lambda k: hose(k, c, s, w, wd)
V29 = Volk(29, H29,
    bein={'*': bn(WE), 'worker': bn(BRN, LE, 1., CR), 'worker_1': bn(GRN, SW, 1., WE), 'scout': bn(CR), 'spear': bn(T, LE), 'spear_1': bn(WE, SW, 1.03, T), 'sword': bn(T, SW), 'sword_1': bn(STA, STA2, 1.06, STA2), 'archer': bn(GRN), 'archer_1': bn(WE, LE, 1., T), 'xbow': bn(SW, LE, 1., T), 'healer': bn(GRAU), 'banner': bn(WE, SW, 1.04, GO), 'gunner': bn(BRN, SW, 1.03, WE), 'musk': bn(WE, LE, 1.04, T), 'skirm': bn(CR, LE, 1., GRN), 'gren': bn(SW, LE, 1., T), 'keg': bn(BRN, SW, 1.04)},
    arm={'*': a_(T, zier=stulpe(WE)), 'worker': a_(WE), 'worker_1': a_(CR, zier=stulpe(GRN)), 'scout': a_(T, zier=stulpe(LE)), 'spear': a_(CR, zier=stulpe(T)), 'spear_1': a_(STA2, zier=stulpe(T)), 'sword': a_(CR, zier=stulpe(STA)), 'sword_1': a_(STA, None, 1.04, stulpe(T, 1.06)), 'archer': a_(CR, zier=stulpe(LE)), 'archer_1': a_(T, zier=stulpe(LE)), 'xbow': a_(T, zier=stulpe(SW)), 'healer': a_(GRAU, zier=stulpe(WE)), 'banner': a_(T, None, 1.04, stulpe(GO, 1.1)), 'knight': a_(STA, None, 1.03, stulpe(STA2, 1.08)), 'rider': a_(CR, zier=stulpe(LE)), 'rider_1': a_(STA2, zier=stulpe(T)),
         'gunner': a_(WE, zier=stulpe(LE)), 'musk': a_(T, zier=stulpe(WE, 1.08)), 'skirm': a_(GRN, zier=stulpe(LE)), 'gren': a_(T, None, 1.05, stulpe(LE, 1.1)), 'keg': a_(WE, None, 1.05), 'drag': a_(SEN, zier=stulpe(T))},
    rumpf={'*': lambda k: rock29(k), 'worker': lambda k: (wams(k, T, None, BRN, 1., LE), schuerze(k, WE, .12, .16, .1, .115), kragen(k, WE, .115, .385, .445, 8)), 'worker_1': lambda k: (wams(k, T, None, GRN, 1.02), schuerze(k, LE, .13, .17, .095, .118), ausschnitt(k)), 'scout': lambda k: (rock29(k, T, GRN, .98, LE), schwert29(k)),
           'spear': lambda k: (jack(k, T, 1.02, CR), rose_(k, .34, .092, .036)), 'spear_1': lambda k: (rock29(k, T, WE, 1.03), harnisch(k, STA, 1.03, False, False, None), rose_(k, .33, .108, .03)), 'sword': lambda k: (jack(k, T, 1.03, T), kettensaum(k), schulter(k, STA2, (.055, .035, .06))), 'sword_1': lambda k: (kettensaum(k, STA2, 1.06), wams(k, T, None, T, 1.07), harnisch(k, STA, 1.07, False, True, None), rose_(k, .34, .112, .034, T)),
           'archer': lambda k: (kittel(k, T, .99, LE, GRN), strap(k, -1, LE, .022)), 'archer_1': lambda k: (jack(k, WE, 1.01, T), rose_(k, .34, .09, .034, T)), 'xbow': lambda k: (rock29(k, T, SW, 1.), koecher27(k, 2)), 'healer': lambda k: (kittel(k, GRAU, 1.04, WE, WE), k.box(T, (0, .1, .114), (.05, .26, .012), (-.12, 0, 0), b=0, m='t'), k.box(WE, (0, .3, .09), (.035, .035, .008), b=0)), 'banner': lambda k: (rock29(k, T, GO, 1.05, GO, WE), halskrause(k)),
           'knight': lambda k: (rock29(k, T, WE, 1.05), harnisch(k, STA, 1.09, False, True, None), rose_(k, .34, .114, .036)), 'rider': lambda k: (jack(k, T, 1., CR), schwert29(k)), 'rider_1': lambda k: (rock29(k, T, WE, 1.03), schulter(k, STA2), rose_(k, .335, .088, .034)),
           'gunner': lambda k: (wams(k, T, None, T, 1.03, SW), strap(k, 1, LE, .032), tasche(k, SW, -1)), 'musk': lambda k: (wams(k, T, None, T, 1.03, LE), kragen(k, WE, .11, .4, .45, 8), strap(k, 1, LE, .024, .4, .235, .006), [lat(k, [(.014, 0), (.014, .05)], EIB, 5, (x, .3 + x * .7, .1), cap=WE) for x in (-.04, .0, .04)]), 'skirm': lambda k: (kittel(k, T, 1., LE, CR), kragen(k, GRN, .135, .36, .445, 8)), 'gren': lambda k: (wams(k, T, None, T, 1.05), schuerze(k, LE, .13, .16, .1, .12), tasche(k, LE, -1), strap(k, 1, WE, .03)), 'drag': lambda k: (rock29(k, T, SEN, 1.02), harnisch(k, STA2, 1.03, False, False, None)), 'keg': lambda k: (kittel(k, T, 1.05, WE), schuerze(k, LE, .13, .18, .1, .13))},
    kopf={'*': lambda k: tudor(k), 'worker': lambda k: strohhut29(k), 'worker_1': lambda k: haube29(k, WE), 'scout': lambda k: tudor(k, GRN, T, WE), 'spear': lambda k: kesselhut(k, STA2), 'spear_1': lambda k: schaller29(k, STA, T), 'sword': lambda k: haube29(k, STA2, T), 'sword_1': lambda k: schaller29(k, STA, GO, True, (T, WE)), 'archer': lambda k: gugel29(k, GRN, T), 'archer_1': lambda k: haube29(k, STA, WE), 'xbow': lambda k: kesselhut(k, STA, T, .135), 'healer': lambda k: gugel29(k, T, WE), 'banner': lambda k: tudor(k, T, GO, WE, .06, .145),
          'knight': lambda k: schaller29(k, STA, GO, True, (T, WE, T)), 'rider': lambda k: haube29(k, LE, T), 'rider_1': lambda k: schaller29(k, STA2, T, False, (WE,)), 'gunner': lambda k: haube29(k, WE, T), 'musk': lambda k: tudor(k, SW, T, WE, .05, .14), 'skirm': lambda k: tudor(k, BRN, GRN, T), 'gren': lambda k: kesselhut(k, STA2, WE, .13), 'drag': lambda k: morion(k, STA2, T, None, STA), 'keg': lambda k: haube29(k, CR, T)},
    ruecken={'*': lambda k: None, 'worker': wolle, 'worker_1': lambda k: ruecklast(k, EIB, (.16, .15, .06), .24), 'archer': lambda k: pfeile29(k, 3), 'archer_1': lambda k: pfeile29(k, 4), 'knight': lambda k: cape(k, T, 't', .26, .13, flare=1.5), 'rider_1': lambda k: cape(k, WE, 'v', .22, .12), 'skirm': lambda k: deckenrolle29(k)},
    schild={'*': lambda k, p, ry: wappen29(k, p, ry, .9), 'spear': lambda k, p, ry: wappen29(k, p, -.35, 1.), 'sword': lambda k, p, ry: faustschild(k, p, -.3), 'knight': lambda k, p, ry: wappen29(k, p, ry, 1.05), 'rider': lambda k, p, ry: faustschild(k, p, ry, .085)},
    speer={'*': lambda k, H: spearw(k, H, 1.0, -.24, KL, .012, EIB, 1.05), 'spear_1': lambda k, H: hippe(k, H, .95, 1.3), 'rider_1': lambda k, H: spearw(k, H, 1.25, -.28, KL, .0125, EIB, 1.1)}, klinge={'*': schwertk, 'sword_1': lambda k, H: schwertk(k, H, .43)}, lanze=lambda k, H: spearw(k, H, 1.25, -.3, KL, .015, WE, 1.2),
    bogen=BOG, armbrust=armbrust27, signal=trompete, stab=stab29, linke={'healer': kraut27, '*': lambda k, H: None}, fahne=fahne29, bombe=bombe27,
    gewehr={'gunner': dict(L=.5, r=.026, lunte=True, stock=EIB, metal=0xa8803c), 'musk': dict(L=.76, r=.0145, lunte=True, stock=BRN), 'skirm': dict(L=.84, r=.012, stock=EIB), 'drag': dict(L=.42, r=.02, stock=EIB, metal=STA2)},
    fass=lambda k: (lat(k, [(.06, 0), (.12, .03), (.128, .12), (.12, .2), (.07, .24)], [EIB, T, EIB, EIB], 9, cap=0x2a1c18), funke(k, LUNTE)),
    ross={'*': ross29, 'scout': lambda k: ross29(k, 0xc8a878, 0xf0e6d0), 'rider': lambda k: ross29(k, 0x6e4a30), 'rider_1': lambda k: ross29(k, 0xd9d3c8, 0x8f8a84), 'knight': lambda k: ross29(k, 0x4a3226, 0x1c1512, True, sock=0xeee4d0), 'drag': lambda k: ross29(k, 0x8a5a34)},
    sitz={'*': (WE, SW), 'scout': (GRN, LE), 'knight': (STA, STA2), 'rider_1': (T, SW), 'rider': (BRN, LE), 'drag': (CR, LE)})
def deckenrolle29(k): k.rod(T, (-.1, .35, -.125), (.1, .33, -.125), .042, 6, m='t'); [k.cyl(LE, (q * .06, .34, -.125), .046, .016, 6, 1, (0, 0, PI / 2)) for q in (1, -1)]
G29 = globals()
# ====================================================================== eigene Einheit: Langbogenschütze
def u_f29(k): sparsam(figur(Neu(V29, {'*': 'archer_1'}, bogen=dict(L=.43, wood=EIB, tip=WE, rec=False), rumpf=lambda k: (jack(k, WE, 1.06, T, SW), kettensaum(k, STA2, 1.04), rose_(k, .34, .094, .042, T), schwert29(k, 1)), kopf=lambda k: schaller29(k, STA, T), arm=a_(T, None, 1.06, stulpe(LE, 1.15)), bein=bn(WE, LE, 1.05, T), ruecken=lambda k: (pfahl(k), pfeile29(k, 5))), 'archer'), G29)(k)
def g29(k): tudor(k, T, WE, WE, .06, .15); halskrause(k, .09)      # Leibgarde: breites Barett in Spielerfarbe und Halskrause
def eine29(r): return sparsam(zwei(V29, r), G29) if r == 'spear_1' else sparsam(figur(V29, r), G29)
ALL = {n: U(eine29(r)) for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f29{'_1' if r.endswith('_1') else ''}"]} | {'u_f29': U(u_f29)} | spaete(V29, g29, STA, WE, G29)
