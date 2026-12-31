# Eigene Truppen und Spezialeinheiten von Volk 52 Uhrwerker (Gruppe v52), nach dem Muster von eigen.py. Lauter Dinge aus dem Uhrmacher- und Spielzeugladen: xbow Metronom · musk Grammophon · guard Standuhr · skirm Kreisel ·
# gren Kaugummiautomat voller Kugeln · cuir Lokführer auf dem Dampfross · u_sp52a Federspringer (Beine aus Spiralfedern, Springteufel) · u_sp52b Mechanikus (Schraubenschlüssel, Ölkanne, Schürze, Werkzeugkiste)
from eigen import *
import volk_uhrwerker as P
from volk_uhrwerker import V52 as v, ME, ME2, ME3, KU, KU2, PAT, EI, EI2, HO, HO2, HO3, EM, SW, RO, GLAS, GLUT, bn, bau, koerper, ringel, rad_, auge, augen, schluessel, blatt, dose, haube_, schulterklappen, stange, kiste, perle, rohr, schlauch, zeigerschwert
from nations import disc, rng
ALL = {}
def n52(einheit, rolle, von=None, **feld): ALL[f'u_{einheit}_v52'] = U(bau(figur(Neu(v, von, **feld), rolle)))
# ---------- Metronom (Armbrust) ----------
def metronom(k):
    lat(k, [(.158, .15), (.152, .175), (.078, .41), (0, .42)], [HO2, T, HO], 4, (0, 0, 0), PI / 4, s=(1, 1, .84)); a = .325
    with k.at((0, .19, .092), 0, 1, -a * .72): k.add([(-.058, 0, .006), (.058, 0, .006), (.036, .18, .006), (-.036, .18, .006)], [(0, 1, 2, 3)], EM, jit=0); [k.add([(-.02, y, .008), (.02, y, .008), (.02, y + .008, .008), (-.02, y + .008, .008)], [(0, 1, 2, 3)], SW, jit=0) for y in (.05, .09, .13)]; stange(k, ME2, (.004, .0, .016), (-.05, .2, .016), .008, 3); kiste(k, KU, (-.03, .12, .018), (.04, .034, .018), (0, 0, .25))
def metrokopf(k): dose(k, HO3, .072, .44, .115, HO); lat(k, [(.09, .548), (.064, .62), (0, .635)], T, 4, (0, 0, 0), PI / 4); kiste(k, ME2, (0, .625, 0), (.03, .03, .03))
n52('xbow', 'xbow', None, rumpf=metronom, kopf=metrokopf, arm=a_(HO3, ME2), ruecken=lambda k: schluessel(k, (0, .27, -.085), loch=False), bein=bn(HO, HO2, HO2, .95, ME2, True))
# ---------- Grammophon (Muskete) ----------
def grammokasten(k): kiste(k, HO, (0, .165, 0), (.21, .17, .17), ohne=(0,)); [kiste(k, HO2, (0, y, 0), (.232, .024, .192), ohne=()) for y in (.155, .325)]; k.add([(-.08, .19, .0865), (.08, .19, .0865), (.08, .312, .0865), (-.08, .312, .0865)], [(0, 1, 2, 3)], T, 't'); two(k, [(q * .107, y, z) for q in (1,) for y, z in ((.19, -.06), (.19, .06), (.312, .06), (.312, -.06))], [(0, 1, 2, 3)], T, 't'); two(k, [(-.107, y, z) for y, z in ((.19, -.06), (.19, .06), (.312, .06), (.312, -.06))], [(0, 1, 2, 3)], T, 't'); rad_(k, ME2, (0, .25, .096), .042, 7, .016, nabe=KU); lat(k, [(.1, .349), (.1, .362), (0, .364)], SW, 9); koerper(k, [(.07, .36), (.04, .43)], ME, 7)
def grammohorn(k):
    """Schalltrichter ragt vom Rücken über den Kopf, Öffnung nach vorn oben, innen Spielerfarbe"""
    schlauch(k, ME3, [(0, .34, -.07), (0, .46, -.145), (0, .6, -.13)], [.018, .022, .034], 5, 'v'); n = 9
    with k.at((0, .6, -.13), 0, 1, .62): g = lambda r, y: [(math.sin(i / n * TAU) * r, y, math.cos(i / n * TAU) * r) for i in range(n)]; A = [(.034, 0), (.062, .07), (.155, .15)]; k.add(g(.05, .04), [tuple(range(n))], ME3); [(k.add(g(*a) + g(*b), [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], c), k.add(g(a[0] - .003, a[1] + .003) + g(b[0] - .003, b[1] + .004), [(n + i, n + (i + 1) % n, (i + 1) % n, i) for i in range(n)], T if q else ME3, 't' if q else 'v')) for q, (a, b, c) in enumerate(((A[0], A[1], ME), (A[1], A[2], ME2)))]
n52('musk', 'musk', None, rumpf=grammokasten, kopf=lambda k: (dose(k, ME, .078, .43, .11, KU), ringel(k, .515, .082, .018, T, sq=1.)), ruecken=lambda k: (grammohorn(k), schluessel(k, (0, .245, -.09), 1.05)), arm=a_(T, ME2), bein=bn(HO, HO2, HO2, 1., ME2, True), gewehr=dict(L=.72, r=.017, bay=True, stock=HO2, metal=ME))
# ---------- Standuhr (Garde) ----------
def uhrkasten(k):
    P.standuhr(k); schulterklappen(k, ME2)
def giebelkopf(k):
    """Gehäusekopf der Standuhr: das Gesicht ist das Zifferblatt, darüber der geschwungene Giebel"""
    rohr(k, HO2, (0, .4, 0), .045, .04, 5); kiste(k, HO2, (0, .432, 0), (.172, .15, .128), ohne=()); n = 10; k.add([(math.sin(i / n * TAU) * .076, .507 + math.cos(i / n * TAU) * .069, .0655) for i in range(n)], [tuple(range(n))[::-1]], EM, jit=0); augen(k, .522, .067, .032, .021, ME3, 0); k.add([(-.028, .474, .067), (.028, .474, .067), (0, .461, .067)], [(1, 0, 2)], SW, jit=0)
    kiste(k, ME, (0, .575, 0), (.2, .022, .15), ohne=()); Q = [(-.095, 0), (.095, 0), (.095, .035), (.05, .055), (.022, .11), (0, .125), (-.022, .11), (-.05, .055), (-.095, .035)]; k.add([(x, .597 + y, .045) for x, y in Q] + [(x, .597 + y, -.045) for x, y in Q], [tuple(range(9)), tuple(range(9, 18))[::-1]] + [(9 + i, 9 + (i + 1) % 9, (i + 1) % 9, i) for i in range(9)], T, 't'); [perle(k, ME2, (x, y, 0), .024) for x, y in ((-.085, .65), (.085, .65), (0, .74))]
n52('guard', 'musk', None, rumpf=uhrkasten, kopf=giebelkopf, bein=bn(EM, SW, SW, 1.05, ME2, True), arm=a_(T, ME2, 1.04), ruecken=lambda k: schluessel(k, (0, .28, -.078), 1.15), gewehr=dict(L=.68, r=.017, bay=True, stock=0x4a2f22, metal=EI))
# ---------- Kreisel (Plänkler) ----------
def kreisel(k): koerper(k, [(.03, .13), (.075, .17), (.148, .285), (.15, .315), (.085, .375), (.05, .425)], [ME3, EM, T, ME2, T], 10, .95); ringel(k, .225, .117, .022, RO, 10, .95, 1.11)
n52('skirm', 'skirm', None, rumpf=kreisel, kopf=lambda k: (dose(k, EM, .07, .44, .105, T, a=.03), perle(k, ME2, (0, .575, 0), .024), stange(k, ME, (0, .585, 0), (0, .66, 0), .012, 4), k.ball(RO, (0, .67, 0), .026, 0), ringel(k, .535, .077, .016, ME, sq=1.)), bein=bn(ME, EI, RO, .85), arm=a_(ME, EM, .92), ruecken=lambda k: schluessel(k, (0, .3, -.135)), gewehr=dict(L=.92, r=.012, stock=HO, metal=ME))
# ---------- Kaugummiautomat (Grenadier) ----------
def automat(k):
    koerper(k, [(.12, .14), (.128, .165), (.115, .19), (.105, .34), (.125, .39), (0, .4)], [ME, ME2, T, T, ME2], 8, .94); kiste(k, ME, (0, .2, .095), (.09, .1, .03)); stange(k, KU, (0, .265, .12), (0, .265, .145), .022, 6, ende=True); kiste(k, SW, (0, .208, .112), (.05, .026, .016)); [kiste(k, KU, (0, .259, .143), (.052, .012, .012), (0, 0, .6))]
def glaskugel(k):
    """Glaskugel voller bunter Bomben, davor die Augen, oben der Deckel mit Lunte"""
    lat(k, [(.06, .4), (.1, .445), (.112, .505), (.088, .575), (.05, .6)], 0xd7eef2, 9, (0, 0, 0), PI / 9, cap=False); [k.ball(c, (x, y, z), .031, 0) for x, y, z, c in ((.085, .47, .03, RO), (-.088, .468, .02, PAT), (.06, .47, -.075, T), (-.05, .475, -.08, RO), (.092, .53, -.03, KU), (-.092, .525, -.035, T), (.0, .535, -.094, ME2), (.0, .462, .09, KU), (.07, .462, .072, PAT), (-.068, .462, .075, ME2))]; augen(k, .527, .103, .036, .026, ME3, .3)
    lat(k, [(.082, .585), (.086, .61), (.035, .645), (0, .65)], [ME, T, ME2], 8, (0, 0, 0), PI / 8); schlauch(k, ROPE, [(0, .645, 0), (.0, .68, -.01), (.025, .7, -.02)], [.012] * 3, 4); k.ball(0xffb04a, (.03, .71, -.022), .022, 0, .1, m='g')
n52('gren', 'gren', None, rumpf=automat, kopf=glaskugel, bein=bn(ME, EI, KU2, 1.1), arm=a_(T, KU, 1.05), ruecken=lambda k: schluessel(k, (0, .27, -.105), 1.1), bombe=lambda k, H: P.kugelbombe(k, H, .058))
# ---------- Dampfross (Kürassier) ----------
def dampfross(k):
    r = P.ross52(k, EI2, KU, T, None, schl=False); P.decke(k, [(-.17, .112, .588), (.12, .116, .588)], .38, T, ME); [P.dampfrohr(k, (q * .06, .52, -.25), .13, .03, EI) for q in (1, -1)]; stange(k, KU2, (0, .47, .27), (0, .47, .325), .09, 7, .92, ende=True); auge(k, (0, .47, .326), .034, ME2, pup=False, c=0xffe08a, n=7); [k.add([(q * .0, .33, .37), (q * .115, .36, .25), (q * .1, .42, .27), (q * .0, .42, .335)], [(0, 1, 2, 3) if q > 0 else (3, 2, 1, 0)], RO) for q in (1, -1)]; schluessel(k, (-.115, .49, -.2), .8, ME2, .06, .5, PI / 2, loch=False); return r
def lokhut(k): dose(k, ME, .08, .435, .115, KU); lat(k, [(.098, .548), (.092, .57), (.07, .6), (.066, .68), (.092, .73), (.078, .745), (0, .735)], [ME2, T, EI2, EI2, ME2, SW], 8, (0, 0, 0), PI / 8)
n52('cuir', 'knight', None, rumpf=lambda k: (koerper(k, [(.12, .165), (.112, .22), (.116, .36), (.095, .4), (.04, .425)], [KU2, T, T, ME], 9, .92), ringel(k, .235, .118, .02, ME2, 9, .92), ringel(k, .335, .121, .02, ME2, 9, .92), blatt(k, (0, .3, .106), .042, marken=0, n=7), schulter(k, KU, (.066, .05, .074))), kopf=lokhut, schild=NIX, lanze=lambda k, H: zeigerschwert(k, H, .56, 0xe6e8ea, KU, 1.1, .35), arm=a_(KU, EI, 1.06), sitz=(EI, EI2), ross=dampfross, ruecken=lambda k: schluessel(k, (0, .355, -.1), 1.05, rx=.2))
# ---------- Federspringer ----------
def federbein(k):
    """Spiralfeder mit Messingteller an der Hüfte und breitem Plattfuß"""
    N = 22 if P.fein() else 15; W = 3.6
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * .058, HIP, 0)): rohr(k, ME, (0, -.03, 0), .043, .035, 6, .8); schlauch(k, EI, [(math.sin(j / N * W * TAU) * .036, -.022 - .138 * j / N, math.cos(j / N * W * TAU) * .036) for j in range(N + 1)], [.0105] * (N + 1), 3, 'v'); rohr(k, KU, (0, -.19, .02), .062, .03, 7, .72, oben=True); kiste(k, KU2, (0, -.19, .055), (.078, .02, .1))
def springrumpf(k): koerper(k, [(.05, .165), (.088, .19), (.074, .25), (.092, .36), (.075, .405), (0, .42)], [KU2, T, T, KU, ME], 8, .86); ringel(k, .238, .08, .026, ME2); schlauch(k, ME, [(math.sin(j * 1.26) * .036, .41 + j * .006, math.cos(j * 1.26) * .036) for j in range(9)], [.01] * 9, 3, 'v'); rad_(k, ME2, (0, .32, .076), .03, 6, .014, nabe=None)
def springkopf(k):
    """Kopf auf einer Feder, zweispitzige Kappe mit Schellen"""
    dose(k, ME, .078, .455, .115, KU, hals=False); [perle(k, RO, (s * .05, .492, .064), .013) for s in (1, -1)]
    for q in (1, -1): c = T if q > 0 else RO; schlauch(k, c, [(q * .02, .57, 0), (q * .075, .635, -.01), (q * .145, .635, -.015), (q * .18, .565, -.015)], [.062, .046, .026, .006], 5, mt(c)); perle(k, ME2, (q * .182, .552, -.015), .022)
    ringel(k, .556, .086, .022, ME2, sq=1.)
def flatterband(k): [two(k, [(x0, .4, -.07), (x0 + .05, .4, -.07), (x0 * 2.2 + .05, .3, -.2), (x0 * 2.2, .29, -.2)], [(0, 1, 2, 3)], T, 't') or two(k, [(x0 * 2.2, .29, -.2), (x0 * 2.2 + .05, .3, -.2), (x0 * 3 + .02, .27, -.32)], [(0, 1, 2)], T, 't') for x0 in (-.055, .02)]; schluessel(k, (0, .28, -.07), .95)
n52('sp52a', 'sword', None, bein=federbein, rumpf=springrumpf, kopf=springkopf, ruecken=flatterband, schild=NIX, arm=a_(T, ME2, .88), klinge=lambda k, H: zeigerschwert(k, H, .32, 0xe6e8ea, KU, 1.2, .6))
# ---------- Mechanikus ----------
def maulschluessel(k, H, L=.4, c=0xaab2ba):
    """Riesiger Maulschlüssel, hinten ein Ring"""
    with k.at(H, 0, 1, .42):
        k.beam(c, (0, -.12, 0), (0, L, 0), .03, .042, 0); kiste(k, HO2, (0, -.05, 0), (.038, .1, .05), ohne=()); plate(k, [(-.03, L - .02), (.03, L - .02), (.085, L + .045), (.092, L + .12), (.05, L + .165), (.034, L + .15), (.036, L + .085), (0, L + .06), (-.036, L + .085), (-.034, L + .15), (-.05, L + .165), (-.092, L + .12), (-.085, L + .045)][::1], .036, c); n = 7; g = lambda r, x: [(x, -.155 + math.cos(i / n * TAU) * r, math.sin(i / n * TAU) * r) for i in range(n)]
        for x, q in ((.016, 1), (-.016, 0)): k.add(g(.052, x) + g(.026, x), [f if q else f[::-1] for i in range(n) for f in [(i, (i + 1) % n, n + (i + 1) % n, n + i)]], c)
        k.add(g(.052, .016) + g(.052, -.016), [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], c); kiste(k, T, (0, L * .55, 0), (.036, .06, .048), m='t', ohne=(0, 1))
def mechrumpf(k):
    koerper(k, [(.115, .13), (.142, .18), (.146, .26), (.13, .34), (.09, .4), (0, .418)], [KU2, T, T, T, ME], 9, .92); LD = 0x7a4c2c; [k.add([(math.sin(a) * r * 1.03, y, math.cos(a) * r * .96 * .97) for a, r, y in ((-.62, r0, y0), (.62, r0, y0), (.62, r1, y1), (-.62, r1, y1))], [(0, 1, 2, 3)], LD, jit=.02) for (r0, y0), (r1, y1) in (((.158, .085), (.15, .18)), ((.15, .18), (.153, .26)), ((.153, .26), (.137, .34)))]
    two(k, [(-.088, .085, .124), (.088, .085, .124), (.083, .17, .12), (-.083, .17, .12)], [(0, 1, 2, 3)], LD); kiste(k, HO2, (.035, .19, .136), (.07, .05, .018)); [stange(k, c, (x, .215, .146), (x, .275, .146), .008, 3, ende=True) for x, c in ((.02, EI), (.045, ME2))]; ringel(k, .25, .153, .018, HO2, 9, .92); schulter(k, ME, (.066, .05, .074))
def mechkopf(k): dose(k, KU, .084, .435, .12, ME, a=.036); lat(k, [(.092, .548), (.09, .58), (.055, .615), (0, .62)], T, 8, (0, 0, 0), PI / 8); two(k, [(-.06, .556, .075), (.06, .556, .075), (.05, .548, .135), (-.05, .548, .135)], [(0, 1, 2, 3)], T, 't'); auge(k, (.03, .592, .082), .026, ME2, pup=False, c=0xbfe8d8, rx=-.3); [two(k, [(s * .0, .478, .082), (s * .055, .468, .076), (s * .06, .485, .074), (0, .492, .083)], [(0, 1, 2, 3)], EM) for s in (1, -1)]
def werkzeugkiste(k):
    kiste(k, HO, (0, .15, -.18), (.21, .13, .11), ohne=()); [kiste(k, ME3, (x, .146, -.18), (.02, .138, .118), ohne=()) for x in (-.07, .07)]; kiste(k, RO, (0, .28, -.18), (.216, .018, .116), ohne=()); stange(k, EI, (-.07, .28, -.21), (-.1, .42, -.225), .012, 4, ende=True); kiste(k, EI, (-.1, .405, -.225), (.055, .035, .035), (0, 0, .2), ohne=()); stange(k, ME2, (.075, .28, -.21), (.1, .4, -.23), .01, 4, ende=True); schluessel(k, (0, .36, -.09), 1.05, ME2, .115)
n52('sp52b', 'sword', None, bein=bn(ME, EI, KU2, 1.15), rumpf=mechrumpf, kopf=mechkopf, ruecken=werkzeugkiste, arm=a_(ME, KU, 1.1), klinge=maulschluessel, schild=lambda k, p, ry: P.oelkanne(k, (-.02, -.13, .125), 1.35, ME2))
