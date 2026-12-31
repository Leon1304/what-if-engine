# Trachten für Volk 28 Franzosen (Königreich Frankreich, 14.–18. Jahrhundert) aus dem Baukasten tracht.py, dazu die eigene Einheit Gendarm (u_f28) und die Truppen der späten Zeit (guard, rep, cuir).
# Waffenröcke mit goldenen Lilien, Beckenhauben mit Hundsgugel, Chaperons, Flügelhauben der Schwestern, Federhüte und Casaques der Musketiere, Pferde in Lilienschabracken und Plattenharnisch.
from volk_schweiz import *
from franzosen import lilie, KBL, KBL2, WEIN
from sea import widehat, tricorn, bootlegs
from schlank import stange, kiste, perle
H28, HA28 = 0xeec2a0, 0x5c3d26
LEI, GRAU, STI, POL = 0xd9c7a0, 0x8b8f94, 0x4a3222, 0xd0d6dc
# ---------- Schmuck ----------
def lil(k, p, s=.09, ry=0, c=GEL): lilie(k, p, s, ry, c)
# ---------- Kopf ----------
def kopf28(k, c=HA28, bart_=None): head(k, H28, c, hairs=False); k.ball(c, (0, .5, -.03), (.086, .062, .064), 0, 0, (0, 0, 0)); bart_ and bart(k, c, bart_, .046)
def locken(k, c=HA28): k.ball(c, (0, .5, -.045), (.1, .085, .06), 0, 0, (0, 0, 0)); [k.ball(c, (q * .075, .455, -.015), (.036, .06, .042), 0, 0, (0, 0, 0)) for q in (1, -1)]
def schnauz(k, c=HA28): k.box(c, (0, .494, .083), (.075, .016, .016), b=0); k.cone(c, (0, .474, .072), .016, -.04, 4)
def federhut(k, c=0x3a2c24, F=(WEIS, T), band=GEL, r=.175, haar=HA28, schn=True):
    """Breiter Hut der Musketiere mit wehenden Straußenfedern, lange Locken, Schnurrbart"""
    kopf28(k, haar); locken(k, haar); schn and schnauz(k, haar); widehat(k, .568, c, r, band)
    for i, q in enumerate(F): x = -.09 - i * .012; y = .605 + i * .03; k.tube(q, [(x + .02, y, .06), (x - .03, y + .06, .0), (x - .035, y + .062, -.09), (x - .01, y + .01, -.19)], [.018, .036, .036, .01], 4, mt(q))
def chaperon(k, c=T, c2=None, lang=True):
    """Gewickelter Wulst mit seitlich fallendem Tuch"""
    c2 = c2 or c; kopf28(k); lat(k, [(.088, .548), (.122, .565), (.12, .597), (.08, .612)], c, 9, (0, 0, -.006), m=mt(c)); glocke(k, [(.08, .608), (.05, .635), (0, .64)], c2, 7, cap=False, m=mt(c2)); two(k, [(-.1, .59, .03), (-.1, .585, -.05), (-.14, .43 if lang else .5, -.06), (-.145, .41 if lang else .49, .0)], [(0, 1, 2, 3)], c2, mt(c2)); two(k, [(.02, .63, .03), (.1, .66, .0), (.12, .61, -.05), (.03, .62, -.05)], [(0, 1, 2, 3)], c2, mt(c2))
def bundhaube(k, c=WEIS, hut=None, band=T): kopf28(k); glocke(k, [(.101, .548), (.099, .585), (.07, .625), (0, .638)], c, 8, cap=False, m=mt(c)); hut and krempe(k, .578, .15, hut, band, .06, .088, None, 9, -.01)
def fluegelhaube(k):
    """Weiße Flügelhaube der Barmherzigen Schwestern"""
    kopf28(k); glocke(k, [(.101, .55), (.1, .59), (.07, .628), (0, .64)], WEIS, 8, cap=False)
    for q in (1, -1): two(k, [(0, .628, .08), (0, .632, -.08), (q * .13, .66, -.1), (q * .235, .735, -.03), (q * .19, .64, .075), (q * .09, .59, .09)], [(0, 1, 2, 5), (2, 3, 4, 5)], WEIS)
    lat(k, [(.13, .4), (.075, .47)], WEIS, 8, cap=False)
def bruenne(k, c=EIS2, saum=GEL): lat(k, [(.15, .36), (.13, .41), (.1, .47), (.098, .55)], [c, tint(c, .85), c], 8, (0, 0, -.004), PI / 8, cap=False, jit=.1); saum and lat(k, [(.153, .355), (.147, .372)], saum, 8, (0, 0, -.004), PI / 8, cap=False)
def beckenhaube(k, c=EIS, visier=True, F=None, band=T, offen=False):
    """Spitze Beckenhaube mit Kettenbrünne, auf Wunsch mit Hundsgugel"""
    kopf28(k); bruenne(k) if visier else (lat(k, [(.15, .36), (.13, .41), (.09, .462)], [EIS2, tint(EIS2, .85)], 8, (0, 0, -.004), PI / 8, cap=False, jit=.1), lat(k, [(.153, .355), (.147, .372)], GEL, 8, (0, 0, -.004), PI / 8, cap=False), nackentuch(k, EIS2, .575, .15, .101, .115, .01, 6, .72)); glocke(k, [(.103, .55), (.102, .59), (.075, .65), (.03, .7), (0, .72)], c, 8, cap=False); lat(k, [(.106, .575), (.105, .594)], band, 8, (0, 0, -.004), PI / 8, cap=False, m=mt(band))
    if visier: k.cone(tint(c, 1.1), (0, .522, .05), .078, .13, 7, (PI / 2 + .12, 0, 0)); [k.box(SCHW, (q * .03, .562, .098), (.036, .01, .02), b=0) for q in (1, -1)]
    F and busch(k, (0, .7, -.01), .2, .05, F, 6)
def topfhelm(k, c=EIS, zier=True):
    """Topfhelm des Ritters mit Helmwulst und goldener Lilie als Zier"""
    lat(k, [(.15, .36), (.13, .41), (.1, .47)], [EIS2, tint(EIS2, .85)], 8, (0, 0, -.004), PI / 8, cap=False, jit=.1); glocke(k, [(.095, .455), (.112, .49), (.112, .585), (.1, .63), (0, .645)], c, 8, cap=False); kiste(k, SCHW, (0, .555, .1), (.15, .013, .03), ohne=(0, 1, 3)); kiste(k, GEL, (0, .54, .11), (.018, .15, .012), ohne=(0, 1, 3)); [kiste(k, SCHW, (q * .035, .5, .1), (.012, .03, .014), ohne=(0, 1, 3)) for q in (1, -1)]; lat(k, [(.105, .61), (.125, .628), (.1, .65)], [T, WEIS], 8, (0, 0, -.004), PI / 8, m=None)
    if zier: lil(k, (0, .64, .0), .2); lil(k, (0, .64, -.012), .2, PI)
def armet(k, c=POL, F=(T, WEIS, T)):
    """Geschlossener Visierhelm des Gendarmen: runde Glocke, Grat, spitzes Visier, großer Federbusch"""
    kopf28(k); lat(k, [(.135, .4), (.1, .455), (.105, .5)], [EIS2, c], 8, (0, 0, -.002), PI / 8, cap=False); glocke(k, [(.105, .495), (.113, .55), (.098, .62), (.055, .665), (0, .675)], c, 9, cap=False); two(k, [(0, .6, .1), (0, .69, .04), (0, .7, -.04), (0, .64, -.105)], [(0, 1, 2, 3)], GEL); k.cone(tint(c, 1.08), (0, .53, .045), .085, .115, 6, (PI / 2 + .1, 0, 0)); k.box(SCHW, (0, .575, .088), (.14, .013, .035), b=0); lat(k, [(.117, .487), (.117, .503)], GEL, 9, (0, 0, -.003), cap=False)
    for i, q in enumerate(F): x = (i - (len(F) - 1) / 2) * .055; k.tube(q, [(x * .4, .64, -.06), (x * .8, .78, -.09), (x * 1.3, .8, -.19), (x * 1.5, .66, -.3)], [.02, .044, .046, .012], 5, mt(q))
def baerenmuetze(k, F=T, schild_=GEL):
    """Bärenfellmütze der Grenadiere mit Messingschild und Federstutz"""
    kopf28(k); schnauz(k); glocke(k, [(.108, .545), (.122, .63), (.115, .72), (.07, .765), (0, .775)], 0x2c241f, 8, cap=False, jit=.12); zeichen(k, [(-.055, .56), (.055, .56), (.045, .64), (0, .675), (-.045, .64)], schild_, .119); lil(k, (0, .57, .125), .075, 0, KBL); k.tube(F, [(-.115, .6, .02), (-.13, .74, .01), (-.12, .84, .0)], [.014, .03, .014], 5, mt(F)); k.box(SCHW, (0, .458, .07), (.09, .012, .02), b=0)
def dreispitz(k, c=0x2a2826, trim=GEL, kok=T, haar=0xe4ded2, z=True): kopf28(k, haar); schnauz(k, HA28) if z else None; k.rod(haar, (0, .5, -.09), (0, .36, -.115), .022, 5, .5); k.box(SCHW, (0, .47, -.114), (.056, .024, .034), b=0); tricorn(k, .56, c, trim, .15); k.ball(kok, (-.075, .615, .07), .026, 0, m=mt(kok))
def zipfel(k, c=T, rand=WEIS): kopf28(k); schnauz(k); glocke(k, [(.1, .55), (.102, .582)], rand, 8, cap=False, m=mt(rand)); glocke(k, [(.097, .58), (.075, .635), (.03, .66)], c, 7, m=mt(c)); k.tube(c, [(0, .64, -.02), (-.07, .63, -.09), (-.1, .53, -.12)], [.05, .035, .012], 5, mt(c)); k.ball(GEL, (-.1, .515, -.12), .02, 0)
def tschako(k, c=0x2c2a2c, F=T): kopf28(k); schnauz(k); lat(k, [(.1, .555), (.098, .6), (.112, .7)], [T, c], 8, (0, 0, -.004), PI / 8, cap=tint(c, .8)); two(k, [(-.075, .56, .06), (.075, .56, .06), (.05, .545, .135), (-.05, .545, .135)], [(0, 1, 2, 3)], SCHW); lil(k, (0, .6, .102), .085); k.tube(F, [(0, .69, .085), (0, .77, .085), (0, .86, .075)], [.014, .032, .014], 5, mt(F))
# ---------- Rumpf ----------
def rock28(k, c=T, w=1.03, gurt=LED27, saum=GEL, n=1, brust_=GEL):
    """Waffenrock mit Saum und goldenen Lilien"""
    torso(k, c, mt(c), c, mt(c), gurt, w, True); saum and lat(k, [(.154 * w, .05), (.149 * w, .078)], saum, 8, s=(1, 1, .82), cap=False, m=mt(saum))
    brust_ and lil(k, (0, .275, .0905 * w), .125, 0, brust_); n and [lil(k, (x, .1, .121 * w), .075, 0, brust_ or GEL) for x in ((-.045, .045) if n == 2 else (0,))]
def gambeson(k, c=LEI, w=1.03, gurt=LED27, naht=None): torso(k, c, mt(c), c, mt(c), gurt, w, True); [k.box(naht or tint(c, .75), (x, .33, .083 - abs(x) * .2), (.006, .13, .006), (-.0, 0, 0), b=0) for x in (-.05, -.018, .018, .05)]
def brigantine(k, c=T, w=1.05, niet=GEL):
    """Brigantine: Stoff in Spielerfarbe mit Nietenreihen"""
    wams(k, c, None, c, w); [k.box(niet, (x * w, y, (.082 - abs(x) * .17) * w), (.011, .011, .008), b=0) for y in (.275, .32, .365) for x in (-.06, -.022, .022, .06)]; lappen(k, tint(c, .85) if c != T else T, 6, w, .055, -.004, .235)
def casaque(k, c=T, kreuz_=WEIS, w=1.):
    """Casaque der königlichen Musketiere: ärmelloser Überwurf mit weißem Lilienkreuz"""
    lat(k, [(.178 * w, .145), (.15 * w, .33), (.1 * w, .41), (.056, .45)], c, 8, ph=PI / 8, s=(1, 1, .8), cap=False, m=mt(c)); lat(k, [(.181 * w, .14), (.177 * w, .162)], GEL, 8, ph=PI / 8, s=(1, 1, .8), cap=False)
    Z = lambda y: (.178 - (y - .145) / .185 * .028) * .8 * math.cos(PI / 8) * w + .004
    for r in (0, PI):
        with k.at((0, 0, 0), r): two(k, [(-.012, .18, Z(.18)), (.012, .18, Z(.18)), (.012, .355, Z(.33)), (-.012, .355, Z(.33))], [(0, 1, 2, 3)], kreuz_); two(k, [(-.05, .262, Z(.262)), (.05, .262, Z(.262)), (.05, .286, Z(.286)), (-.05, .286, Z(.286))], [(0, 1, 2, 3)], kreuz_); lil(k, (0, .247, Z(.262) + .003), .055)
def spitzen(k): lat(k, [(.105, .398), (.062, .45)], WEIS, 8, ph=PI / 8, s=(1, 1, .9), cap=False)
def justaucorps(k, c=T, auf=GEL, w=1.03, weste=WEIS, schaerpe=None):
    """Langer Uniformrock, vorn offen über der Weste, Litzen"""
    torso(k, c, mt(c), c, mt(c), LED27, w, True); k.box(weste, (0, .255, .079 * w), (.045, .15, .012), b=0, m=mt(weste)); two(k, [(-.02, .2, .108 * w), (.02, .2, .108 * w), (.035, .06, .128 * w), (-.035, .06, .128 * w)], [(0, 1, 2, 3)], weste, mt(weste)); [k.box(auf, (q * .045, y, .078 * w), (.03, .01, .01), b=0, m=mt(auf)) for q in (1, -1) for y in (.28, .32, .36)]; schaerpe and lat(k, [(.112 * w, .208), (.108 * w, .245)], schaerpe, 8, s=(1, 1, .8), cap=False, m=mt(schaerpe))
def platte(k, w=1.08, zier=True):
    """Voller Plattenharnisch: Brust mit Grat, Bauchreifen, große Schultern"""
    lat(k, [(.13 * w, .15), (.12 * w, .2), (.1 * w, .235)], [EIS2, POL], 8, ph=PI / 8, s=(1, 1, .86), cap=False); lat(k, [(.1 * w, .225), (.12 * w, .29), (.114 * w, .365), (.06, .425)], [POL, POL, tint(POL, 1.05)], 8, ph=PI / 8, s=(1, 1, .9), cap=False); schulter(k, POL, (.07, .05, .078), w); lat(k, [(.104 * w, .222), (.104 * w, .245)], T, 8, ph=PI / 8, s=(1, 1, .88), cap=False); zier and lil(k, (0, .275, .108 * w), .11)
def degenscheide(k, s=-1): k.rod(SCHW, (s * .15, .06, -.15), (s * .125, .23, .02), .012, 4); k.box(GEL, (s * .123, .235, .025), (.055, .012, .055), b=0); k.rod(GEL, (s * .123, .235, .025), (s * .118, .3, .055), .009, 4)
def hotte(k):
    """Kiepe der Weinleserin voller blauer Trauben"""
    lat(k, [(.05, .15), (.09, .37)], 0xb98a52, 7, (0, 0, -.165)); lat(k, [(.093, .345), (.093, .375)], T, 7, (0, 0, -.165), cap=False); [k.ball(WEIN if i % 2 else 0x4a3a86, (x, .39, -.165 + z), .038, 0) for i, (x, z) in enumerate(((-.04, .03), (.04, .02), (0, -.04), (0, .015)))]
# ---------- Beine ----------
def stiefel(k, c=WEIN, boot=STI, stulp=None): bootlegs(k, c, boot, stulp or tint(boot, 1.35))
def beinzeug(k): hose(k, POL, EIS2, 1.03, EIS)
def gamasche(k, c=WEIS, g=WEIS): hose(k, c, SCHW, .98, g)
# ---------- Schilde und Waffen ----------
def dreieck(k, p, ry, s=1., c=T, n=1, rand=GEL):
    """Dreieckschild mit goldenen Lilien"""
    form(k, p, ry, [(x * s, y * s) for x, y in ((-.1, .125), (-.1, -.01), (-.06, -.1), (0, -.16), (.06, -.1), (.1, -.01), (.1, .125))], c, rand, 1.12, .022)
    with k.at(p, ry): [lil(k, (x * s, y * s, .026), h * s) for x, y, h in (((0, -.075, .16),) if n == 1 else ((-.045, .02, .085), (.045, .02, .085), (0, -.09, .085)))]
def lanze28(k, H, L=1.45, d=1., lean=.13, fahne_=True):
    """Schwere Turnierlanze, schraubig in Spielerfarbe und Weiß, Brechscheibe und Fähnlein"""
    P = lambda t: (H[0], H[1] + t, H[2] + t * lean); stange(k, HOL27, P(-.26), P(.07), .019 * d, 5, anfang=True); stange(k, EIS, P(.05), P(.12), .062 * d, 6, .35, anfang=True); n = 5; a, b = .1, L - .3; [stange(k, T if i % 2 == 0 else WEIS, P(a + (b - a) * i / n), P(a + (b - a) * (i + 1) / n), (.027 - .0026 * i) * d, 5, .92, m=mt(T if i % 2 == 0 else WEIS)) for i in range(n)]; klinge_(k, P(b), math.atan(lean), [(-.02, 0), (.02, 0), (.026, .05), (0, .15), (-.026, .05)], KL, .02)
    if fahne_: u, v = P(b - .04), P(b - .22); two(k, [u, v, (v[0] - .24, v[1] + .0, v[2] - .06), (u[0] - .17, (u[1] + v[1]) / 2, u[2] - .06), (u[0] - .26, u[1] - .01, u[2] - .06)], [(0, 1, 2, 3), (0, 3, 4)], T, 't'); [lil(k, (u[0] - .075, v[1] + .045, u[2] - .035 + e * .012), .095, 0 if e > 0 else PI) for e in (1, -1)]
def voulge(k, H, L=1.12, s=1.15, low=-.26, lean=.13):
    """Voulge: breites Hackmesser am Schaft, Rückendorn, Spitze"""
    b, a = schaft(k, H, L, low, HOL27, .0155, lean); klinge_(k, b, a, [(x * s, y * s) for x, y in ((-.014, -.2), (.02, -.2), (.07, -.15), (.1, -.04), (.1, .08), (.06, .2), (.0, .3), (-.012, .1))], KL, .017); klinge_(k, b, a, [(-.012 * s, -.09 * s), (-.012 * s, -.02 * s), (-.09 * s, -.045 * s)], KL, .015); [k.cyl(GEL, (b[0], b[1] + y * s, b[2] + y * s * lean), .024, .022, 5) for y in (-.19, -.02)]; k.cyl(T, (b[0], b[1] - .32, b[2] - .32 * lean), .023, .09, 5, m='t')
def schwert28(k, H, L=.38, w=.042): swordw(k, H, L, w, KL, GEL, .5)
def rapier(k, H): swordw(k, H, .4, .024, KL, GEL, .5); k.tube(GEL, [(H[0] - .02, H[1] - .04, H[2] + .0), (H[0], H[1] - .01, H[2] + .06), (H[0], H[1] + .035, H[2] + .03)], .008, 3)
def fahne28f(k, H):
    """Königsbanner: Spielerfarbe mit drei goldenen Lilien, weißer Saum, langer weißer Wimpel"""
    x, y, z = mast_(k, H, 1.24, c=KBL, knauf=None); lil(k, (x, y - .02, z), .17); lil(k, (x, y - .02, z - .004), .17, PI); y -= .06; h = .44; f = lambda u: -.035 * math.sin(u * 5); U = (0, .06, .26, .47); V = [(x + u, y - q * h, z + f(u)) for u in U for q in (0, 1)]
    for i in range(3): c = KBL if i == 0 else T; two(k, V[2 * i:2 * i + 4], [(0, 1, 3, 2)], c, mt(c))
    for e in (1, -1): [lil(k, (x + u, y - v, z + f(u) + e * .014), .15, 0 if e > 0 else PI) for u, v in ((.17, .2), (.36, .2), (.265, .4))]
    two(k, [(x, y + .035, z), (x, y - .0, z), (x - .3, y - .08, z - .06), (x - .18, y + .0, z - .04)], [(0, 1, 2, 3)], WEIS)
def olifant(k, H): k.tube(0xf0e6cc, [(H[0], H[1], H[2] - .02), (H[0] + .005, H[1] + .015, H[2] + .08), (H[0] + .01, H[1] + .08, H[2] + .17), (H[0] + .015, H[1] + .17, H[2] + .2)], [.012, .024, .038, .056], 6); k.cyl(GEL, (H[0] + .015, H[1] + .155, H[2] + .197), .061, .02, 6); two(k, [(H[0] + .005, H[1] - .0, H[2] + .06), (H[0] + .01, H[1] + .055, H[2] + .15), (H[0] + .01, H[1] - .12, H[2] + .12)], [(0, 1, 2)], T, 't')
def stab28(k, H): x, y, z = stab_(k, H, .62, c=HOL27); licht(k, (x, y + .05, z)); lil(k, (x, y + .06, z + .03), .14); lil(k, (x, y + .06, z - .03), .14, PI); k.cyl(T, (x, y - .07, z), .021, .045, 5, m='t')
def granate(k, H): k.ball(0x33373c, (H[0], H[1] - .03, H[2] + .045), .054, 1); k.cyl(GEL, (H[0], H[1] + .012, H[2] + .045), .022, .025, 6); k.rod(ROPE, (H[0], H[1] + .03, H[2] + .045), (H[0] + .015, H[1] + .07, H[2] + .05), .009, 3); k.ball(0xffb04a, (H[0] + .015, H[1] + .075, H[2] + .05), .02, 0, m='g')
# ---------- Pferde ----------
def ross28(k, c=0x7a4e30, mane=0x2a1d16, sock=None, dk=T): pferd(k, c, mane, sock, maehne='kurz', dick=1.04); decke(k, SATTEL, .32, dk, GEL, None); [lil(k, (q * .158, .35, -.025), .11, q * PI / 2) for q in (1, -1)]; zaum(k, LED27, GEL); return SY
def schabracke(k, c=0xe6dfd2, mane=0xb8b0a4):
    """Ritterpferd ganz in der Lilienschabracke"""
    pferd(k, c, mane, maehne=None, dick=1.02); decke(k, LANG, .2, T, GEL, None); brust(k, T, .24, .318, True); k.rod(T, (0, .5, .2), (0, .72, .37), .1, 6, .74, m='t'); k.rod(T, (0, .742, .33), (0, .668, .5), .071, 6, .7, m='t'); [perle(k, SCHW, (q * .058, .735, .39), .016) for q in (1, -1)]; busch(k, (0, .78, .35), .12, .034, WEIS, 4)
    [lil(k, (q * x, y, z), .11, q * PI / 2) for q in (1, -1) for x, y, z in ((.169, .27, -.12), (.17, .27, .12))]; lil(k, (0, .36, .323), .13); return SY
V28 = Volk(28, H28,
    bein={'*': lambda k: geteilt(k, T, WEIS, LED27), 'worker': lambda k: hose(k, LEI, HOL27, 1., WEIS), 'worker_1': lambda k: hose(k, BRA, SCHW, 1., WEIS), 'spear': lambda k: geteilt(k, KBL, LEI, LED27), 'spear_1': lambda k: hose(k, EIS2, SCHW, 1., EIS), 'sword': lambda k: geteilt(k, WEIN, T, LED27), 'sword_1': beinzeug, 'archer': lambda k: hose(k, LEI, LED27, 1., BRA), 'archer_1': lambda k: geteilt(k, T, KBL, LED27), 'xbow': lambda k: geteilt(k, KBL, T, LED27), 'healer': lambda k: hose(k, GRAU, SCHW), 'banner': lambda k: geteilt(k, WEIS, T, SCHW, 1.05, None, GEL),
          'gunner': lambda k: geteilt(k, WEIN, WEIS, SCHW), 'musk': lambda k: stiefel(k, WEIN), 'skirm': lambda k: gamasche(k, WEIS, SCHW), 'gren': lambda k: gamasche(k, WEIS, WEIS), 'keg': lambda k: hose(k, BRA, SCHW, 1.04)},
    arm={'*': a_(T), 'worker': a_(T, zier=stulpe(WEIS)), 'worker_1': a_(WEIS), 'scout': a_(KBL, zier=stulpe(WEIS)), 'spear': a_(LEI, zier=stulpe(LED27)), 'spear_1': a_(EIS2, zier=stulpe(LED27)), 'sword': a_(WEIN, zier=stulpe(LED27)), 'sword_1': a_(POL, EIS2, 1.05, stulpe(EIS2, 1.1)), 'archer': a_(LEI, zier=stulpe(LED27)), 'archer_1': a_(KBL, zier=stulpe(LED27)), 'xbow': a_(KBL, zier=stulpe(LED27)), 'healer': a_(GRAU, zier=stulpe(WEIS)), 'banner': a_(KBL, zier=stulpe(GEL)), 'knight': a_(EIS, EIS2, 1.04, stulpe(EIS2, 1.08)), 'rider': a_(LEI, zier=stulpe(LED27)), 'rider_1': a_(EIS2, zier=stulpe(LED27)),
         'gunner': a_(WEIN, zier=puff(T, WEIS)), 'musk': a_(WEIN, None, 1.03, stulpe(WEIS, 1.05)), 'skirm': a_(T, zier=stulpe(GEL)), 'gren': a_(KBL, None, 1.05, stulpe(T, 1.06)), 'keg': a_(LEI, None, 1.05), 'drag': a_(T, zier=stulpe(GEL))},
    rumpf={'*': lambda k: rock28(k), 'worker': lambda k: (kittel(k, T, 1.02, LED27, None),), 'worker_1': lambda k: (wams(k, WEIN, None, WEIN, 1.02), schuerze(k, T, .13, .17, .095, .118), ausschnitt(k)), 'scout': lambda k: (rock28(k, KBL, .98, LED27, T), tasche(k, LED27), strap(k, 1, LED27, .024)), 'spear': lambda k: gambeson(k), 'spear_1': lambda k: (rock28(k, T, 1.04, LED27, GEL, 2)), 'sword': lambda k: (brigantine(k), dolch(k, 1)), 'sword_1': lambda k: (platte(k, 1.06, False), lat(k, [(.142, .07), (.112, .215)], T, 8, s=(1, 1, .84), cap=False, m='t'), lil(k, (0, .09, .118), .11)),
           'archer': lambda k: (gambeson(k, BRA, .99), strap(k, -1, LED27, .022)), 'archer_1': lambda k: (brigantine(k, T, 1.02), strap(k, -1, SCHW, .022)), 'xbow': lambda k: (wams(k, T, None, KBL, 1.02), koecher27(k, 2), lil(k, (0, .28, .084), .12)), 'healer': lambda k: (kittel(k, GRAU, 1.04, WEIS), k.box(T, (0, .06, .118), (.1, .28, .012), (-.12, 0, 0), b=0, m='t'), k.box(GEL, (0, .28, .095), (.014, .06, .01), b=0), k.box(GEL, (0, .3, .095), (.042, .014, .01), b=0)), 'banner': lambda k: (rock28(k, T, 1.05, GEL, GEL, 2), kragen(k, WEIS, .125, .385, .445, 8)),
           'knight': lambda k: (rock28(k, T, 1.05, GEL, GEL, 0), schulter(k, EIS, (.066, .046, .072), 1.05)), 'rider': lambda k: (gambeson(k, LEI, 1.0), strap(k, 1, T, .036)), 'rider_1': lambda k: (rock28(k, KBL, 1.02, LED27, T, 0), schulter(k, EIS2, (.06, .042, .066))), 'gunner': lambda k: (wams(k, T, WEIS, WEIN, 1.03, SCHW), strap(k, 1, SCHW, .028), tasche(k, SCHW, -1)), 'musk': lambda k: (wams(k, WEIN, None, WEIN, 1.0), casaque(k), spitzen(k), degenscheide(k)), 'skirm': lambda k: (wams(k, T, None, T, 1.0, SCHW), [strap(k, q, WEIS, .024, .4, .235, .002) for q in (1, -1)], tasche(k, SCHW, -1)),
           'gren': lambda k: (justaucorps(k, KBL, T, 1.05, WEIS, T), strap(k, 1, WEIS, .032), tasche(k, LED27, -1)), 'drag': lambda k: (justaucorps(k, T, WEIS, 1.02, LEI, GEL), strap(k, 1, LED27, .026)), 'keg': lambda k: (wams(k, KBL, None, KBL, 1.05), schuerze(k, LEI, .15, .2, .085, .125), schuerze(k, LEI, .1, .13, .26, .094), strap(k, 1, T, .03))},
    kopf={'*': lambda k: chaperon(k), 'worker': lambda k: strohhut(k), 'worker_1': lambda k: bundhaube(k, WEIS), 'scout': lambda k: (kopf28(k), krempe(k, .56, .135, KBL, GEL, .08, .09, None, 9, .02), federn(k, (T, WEIS), .6, .08, .14)), 'spear': lambda k: eisenhut27(k, EIS, T, .15), 'spear_1': lambda k: beckenhaube(k, EIS, False), 'sword': lambda k: schaller(k, EIS2, T), 'sword_1': lambda k: beckenhaube(k, POL, True, T, GEL), 'archer': lambda k: gugel(k, T, True), 'archer_1': lambda k: schaller(k, EIS, KBL), 'xbow': lambda k: chaperon(k, T, KBL), 'healer': fluegelhaube, 'banner': lambda k: (barett(k, KBL, (T, WEIS, T), .15, GEL, HA28)),
          'knight': lambda k: topfhelm(k), 'rider': lambda k: chaperon(k, WEIN, T, False), 'rider_1': lambda k: beckenhaube(k, EIS2, False, None, KBL), 'gunner': lambda k: barett(k, T, (WEIS,), .14, WEIN, HA28, .05), 'musk': lambda k: federhut(k), 'skirm': lambda k: tschako(k), 'gren': lambda k: baerenmuetze(k), 'drag': lambda k: zipfel(k), 'keg': lambda k: (kopf28(k, HA28, .1), krempe(k, .56, .13, 0x2a2826, T, .08, .09, None, 8, .01))},
    ruecken={'*': lambda k: None, 'worker': hotte, 'worker_1': lambda k: ruecklast(k, HOL27, (.15, .14, .06), .24), 'archer': lambda k: pfeile27(k, 3), 'archer_1': lambda k: pfeile27(k, 4), 'skirm': lambda k: ruecklast(k, LED27, (.14, .12, .06), .26), 'musk': lambda k: None, 'scout': lambda k: cape(k, T, 't', .22, .11), 'gren': lambda k: ruecklast(k, LED27, (.14, .11, .06), .27)},
    schild={'*': lambda k, p, ry: dreieck(k, p, ry, .85), 'spear': lambda k, p, ry: dreieck(k, p, -.35, 1.), 'spear_1': lambda k, p, ry: dreieck(k, p, -.35, 1.15, T, 3), 'sword': lambda k, p, ry: buckler(k, p, -.3), 'sword_1': lambda k, p, ry: dreieck(k, p, -.3, 1.08, KBL, 1, POL), 'rider': lambda k, p, ry: buckler(k, p, ry, .085), 'rider_1': lambda k, p, ry: dreieck(k, p, ry, .95), 'knight': lambda k, p, ry: dreieck(k, p, ry, 1.05, T, 3)},
    speer={'*': lambda k, H: spearw(k, H, 1.0, -.24, KL, .012, HOL27, 1.05), 'spear_1': lambda k, H: spearw(k, H, 1.12, -.26, KL, .013, KBL, 1.25), 'rider_1': lambda k, H: spearw(k, H, 1.25, -.28, KL, .013, HOL27, 1.15, True)}, klinge={'*': lambda k, H: schwert28(k, H, .32, .038), 'sword_1': lambda k, H: schwert28(k, H, .42, .046)}, lanze=lambda k, H: lanze28(k, H, 1.35, .9),
    bogen=dict(L=.31, wood=0x9a6a3a, tip=T, rec=False), armbrust=armbrust27, signal=olifant, stab=stab28, linke={'healer': kraut27, '*': lambda k, H: None}, fahne=fahne28f, bombe=granate,
    gewehr={'gunner': dict(L=.5, r=.026, lunte=True, stock=HOL27, metal=0xb88a48), 'musk': dict(L=.76, r=.015, lunte=True, stock=LED27), 'skirm': dict(L=.7, r=.0135, stock=HOL27, bay=True), 'drag': dict(L=.44, r=.018, stock=HOL27, metal=EIS2)},
    fass=lambda k: (lat(k, [(.06, 0), (.12, .03), (.128, .12), (.12, .2), (.07, .24)], [HOL27, T, HOL27, HOL27], 9, cap=0x2a1c18), lil(k, (0, .06, .132), .1), funke(k, LUNTE)),
    ross={'*': ross28, 'scout': lambda k: ross28(k, 0xb98a56, 0xe8d8b8), 'rider': lambda k: ross28(k, 0x6a4430), 'rider_1': lambda k: ross28(k, 0x3a2a22, 0x1c1512, 0xeee4d0), 'knight': schabracke, 'drag': lambda k: ross28(k, 0x8a8a8c, 0x4a4a4c, None, KBL)},
    sitz={'*': (WEIS, STI), 'scout': (WEIN, STI), 'knight': (EIS, EIS2), 'rider_1': (EIS2, SCHW), 'rider': (BRA, LED27), 'drag': (LEI, STI)})
G28 = globals()
# ====================================================================== eigene Einheit: Gendarm der Ordonnanzkompanie
def panzer28(k):
    """Schlachtross im Plattenharnisch: Rossstirn mit Dorn, Kanz aus Schienen, Fürbug, Krupp- und Flankenpanzer, darunter Lilienbehang"""
    pferd(k, 0x3a2a22, 0x1c1512, None, None, None, None, None, 1.06); n = 12; X = [(math.sin((i + .5) / n * TAU), math.cos((i + .5) / n * TAU)) for i in range(n)]
    R = [(.108, .315, .612), (.164, .365, .51), (.174, .368, .4), (.19, .385, .32), (.198, .395, .19)]; g = lambda j, i, q=1.: (X[i % n][0] * R[j][0] * q, R[j][2] - (.05 if j == 4 and i % 2 else 0), X[i % n][1] * R[j][1] * q + .005)
    for j in range(4):
        c = (POL, EIS, POL, T)[j]; V = [g(j, i, .99 if j else 1.) for i in range(n)] + [g(j + 1, i, 1.035) for i in range(n)]; k.add(V, [(n + i, n + (i + 1) % n, (i + 1) % n, i) for i in range(n)], c, mt(c), jit=.04)
    lat(k, [(.2, .318), (.198, .338)], GEL, n, (0, 0, .005), PI / n, cap=False, s=(1.0, 1, 2.03)); k.add([g(0, i) for i in range(n)], [tuple(range(n))], POL, jit=.02); k.add([g(4, i, .97) for i in range(n)], [tuple(range(n))[::-1]], SCHW, jit=0); [lil(k, (q * .203, .205, z), .1, q * PI / 2) for q in (1, -1) for z in (-.09, .1)]; lil(k, (0, .205, .415), .1); lil(k, (0, .42, .383), .12)
    k.box(LED27, (0, .6, -.03), (.17, .03, .26), b=0); k.box(POL, (0, .64, .12), (.19, .1, .025), (-.2, 0, 0), b=0); k.box(POL, (0, .64, -.17), (.19, .09, .025), (.2, 0, 0), b=0)
    [k.rod(c, (0, .5 + .052 * i, .2 + .04 * i), (0, .56 + .052 * i, .246 + .04 * i), .12 - .009 * i, 7, .88) for i, c in enumerate((POL, EIS, POL, EIS))]; k.rod(POL, (0, .752, .325), (0, .668, .51), .076, 6, .7); k.box(GEL, (0, .737, .43), (.02, .014, .18), (.45, 0, 0), b=0); k.cone(KL, (0, .752, .42), .022, .15, 5, (.75, 0, 0)); [k.ball(SCHW, (q * .064, .738, .385), .018, 0) for q in (1, -1)]; busch(k, (0, .79, .33), .15, .042, T, 6); return SY + .02
def u_f28(k): sparsam(figur(Neu(V28, {'*': 'knight'}, rumpf=lambda k: (platte(k, 1.12),), kopf=armet, arm=a_(POL, EIS2, 1.12, stulpe(EIS2, 1.2)), ruecken=NIX, schild=NIX, lanze=lambda k, H: lanze28(k, H, 1.6, 1.3, .13), ross=panzer28, sitz=(POL, EIS2)), 'knight'), [G27, G28])(k)
def g28(k): baerenmuetze(k, WEIS)
def eine(r): return sparsam(figur(V28, r), [G27, G28])
ALL = {n: U(eine(r)) for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f28{'_1' if r.endswith('_1') else ''}"]} | {'u_f28': U(u_f28)} | spaete(V28, g28, POL, WEIS, [G27, G28])
def gardist():
    """Der Gardist trägt Uniformrock und Gamaschen statt des Plattenharnischs"""
    v = Volk(28, H28, **{n: q for n, q in V28.__dict__.items() if n not in ('nr', 'haut')}); v.rumpf = V28.rumpf | {'sword_1': lambda k: (justaucorps(k, KBL, T, 1.05, WEIS), [strap(k, q, WEIS, .028, .4, .235, .004) for q in (1, -1)], [k.cone(T, (q * .125, .4, 0), .05, .05, 7, m='t') for q in (1, -1)])}; v.bein = V28.bein | {'sword_1': gamasche}; v.arm = V28.arm | {'sword_1': a_(KBL, None, 1.04, stulpe(T, 1.06))}
    return spaete(v, g28, POL, WEIS, [G27, G28])['u_guard_f28']
ALL['u_guard_f28'] = gardist()
