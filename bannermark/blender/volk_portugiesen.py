# Trachten des Volkes 60 Portugiesen (Küste, Handelshäuser und Flotte, um 1500), siehe tracht.py: Seeleute mit langer Strickmütze und Ringelhemd, Morione mit hohem farbigem Kamm, senkrecht gestreifte Pluderhosen,
# flache Barette, breite dunkle Hüte, Heilerin mit weißem Schleier. Waffen: breites Entermesser, Partisane, kurze Büchse, Armbrust; Rundschilde mit Welle oder Armillarsphäre, Schild in Form der Zinnen von Belém mit Schiff.
# Iberische Pferde mit dichter Mähne. Bewusst anders als Spanier (Halskrause, Adarga, geschlitzte Wämser) und Venezianer. Keine Kreuze; die Menschen haben verschiedene Hautfarben, Haare und Bärte.
from tracht import *
import tracht as TR, copy
from neuvolk import spaete, sparsam
from schlank import schlauch, stange, kiste, perle, rohr
from volk_schweiz import harnisch, federn, wams, beide
H60, H60b, H60c, H60d = 0xe2ab7e, 0xc48a5c, 0xefc49e, 0x8a5a3a                # Hauttöne
SW_, BR_, DB, GRAU_ = 0x2c211c, 0x5a3824, 0x8a5a34, 0xb9b2a6                 # Haare
LEI, KOB, KOB2, GRU, DUN, OCK, SAN = 0xf5efe0, T, 0x5f93d6, 0x2f6a55, 0x3a3d46, 0xc9943e, 0xdcc79c      # KOB: zweites Tuch, ebenfalls Spielerfarbe, damit kein Trupp in Rot zur Hälfte blau aussieht
STA, STA2, MES, HO, HO2, LED, LED2 = 0xd3dae2, 0x9da7b3, 0xdca83e, 0x8a5c36, 0x5f4029, 0x7a4c2e, 0x4a3224
def fl(k, P, c, m=None): k.add(P, [tuple(range(len(P)))], c, m or mt(c), jit=.02)
# ---------- Kopf ----------
def kopf60(k, h=H60, haar=SW_, b=0, tief=.0):
    """b: 0 glatt, 1 kurzer Vollbart, 2 Schnurrbart, 3 langer Vollbart"""
    head(k, h, haar, hairs=False); k.ball(haar, (0, .505 - tief, -.03), (.086, .062, .062), 0, 0, (0, 0, 0)); b in (1, 3) and bart(k, haar, .055 if b == 1 else .1, .05); b == 2 and kiste(k, haar, (0, .484, .078), (.07, .02, .016))
def morion60(k, c=STA, kamm=T, F=None, band=MES, h=H60, haar=SW_, b=0):
    """Morion: vorn und hinten hochgezogene Krempe, Kugelhaube, hoher sichelförmiger Kamm in Spielerfarbe, Tauband"""
    kopf60(k, h, haar, b); n = 10; R = lambda i, q, u: (math.sin(i / n * TAU) * q * .9, .556 + u * (.05 * math.cos(i / n * TAU) ** 2 - .012), math.cos(i / n * TAU) * q * (1.16 if u else 1.)); V = [R(i, .088, 0) for i in range(n)] + [R(i, .142, 1) for i in range(n)]; k.add(V, [(n + i, n + (i + 1) % n, (i + 1) % n, i) for i in range(n)], c); k.add(V, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], tint(c, .72))
    glocke(k, [(.098, .553), (.098, .582), (.086, .63), (.045, .672), (0, .682)], [band, c, c, c], 8, cap=False, m='v'); two(k, [(0, .6, .098), (0, .68, .088), (0, .745, .03), (0, .752, -.035), (0, .7, -.095), (0, .605, -.104)], [(0, 1, 2, 3, 4, 5)], kamm, mt(kamm)); F and federn(k, F, .59, .075, .16)
def barett60(k, c=T, F=None, h=H60, haar=SW_, b=0, r=.15, band=LEI):
    """Flaches breites Barett, schräg aufgesetzt"""
    kopf60(k, h, haar, b)
    with k.at((0, .566, -.004), 0, 1, -.08, -.14): lat(k, [(.09, 0), (r, .022), (r * .92, .052), (.0, .068)], [tint(band, .95), c, c], 9, m=None if c != T else None) if c != T else (lat(k, [(.09, 0), (r, .022)], band, 9, cap=False), lat(k, [(r, .022), (r * .92, .052), (0, .068)], T, 9, cap=False, m='t'))
    F and federn(k, F, .6, .08, .17)
def strickmuetze(k, c=T, saum=LEI, h=H60, haar=SW_, b=0, lang=1., s=1):
    """Lange Strickmütze der Fischer, Zipfel fällt mit Quaste auf die Schulter"""
    kopf60(k, h, haar, b); glocke(k, [(.099, .55), (.101, .585)], saum, 8, cap=False, m=mt(saum)); glocke(k, [(.099, .583), (.09, .63), (.05, .668), (0, .678)], c, 8, cap=False, m=mt(c)); schlauch(k, c, [(0, .645, 0), (s * .075, .675, -.02), (s * .135, .6, -.035), (s * .145, .6 - .13 * lang, -.04)], [.062, .05, .036, .018], 5); perle(k, saum, (s * .145, .58 - .13 * lang, -.04), .032, mt(saum))
def hut60(k, c=DUN, band=T, h=H60, haar=SW_, b=0, r=.175, F=None, seite=True):
    """Breiter dunkler Seemannshut, eine Seite hochgeschlagen"""
    kopf60(k, h, haar, b); krempe(k, .565, r, c, band, .08, .092, None, 9, -.004); seite and two(k, [(.1, .565, .06), (.1, .565, -.07), (.14, .67, -.05), (.145, .67, .04)], [(0, 1, 2, 3)], c, mt(c)); F and federn(k, F, .59, .085, .17)
def kopftuch60(k, c=T, h=H60, haar=SW_, b=0):
    kopf60(k, h, haar, b); glocke(k, [(.101, .549), (.097, .59), (.062, .628), (0, .637)], c, 8, cap=False, m=mt(c)); two(k, [(-.02, .57, -.09), (.03, .57, -.09), (.05, .45, -.13), (-.03, .44, -.13)], [(0, 1, 2, 3)], c, mt(c))
def schleier(k, c=T, h=H60c):
    """Heilerin: langes Kopftuch in Spielerfarbe mit hellem Stirnband"""
    head(k, h, BR_, hairs=False); glocke(k, [(.1, .55), (.1, .6), (.07, .64), (0, .652)], [LEI, c, c], 8, cap=False, m=None); nackentuch(k, c, .59, .2, .1, .15, .05, 6, .8)
def eisenhut60(k, c=STA, F=None, h=H60, haar=SW_, b=0, band=T): kopf60(k, h, haar, b); lat(k, [(.155, .535), (.1, .575)], c, 9, (0, 0, -.004), cap=False); lat(k, [(.1, .574), (.15, .534)], tint(c, .7), 9, (0, 0, -.004), cap=False); glocke(k, [(.098, .57), (.095, .598), (.07, .645), (0, .672)], [band, c, c], 8, cap=False, m=None); F and federn(k, F, .6, .08, .15)
def visier(k, c=STA, F=(T, LEI, T), band=MES):
    """Geschlossener Helm mit spitzem Visier und Federbusch"""
    stange(k, c, (0, .4, 0), (0, .47, 0), .055, 7, 1.1); glocke(k, [(.085, .455), (.1, .53), (.098, .58), (.065, .65), (0, .672)], [c, c, tint(c, 1.05), c], 9, cap=False); k.add([(-.085, .56, .05), (.085, .56, .05), (.075, .48, .06), (-.075, .48, .06), (0, .555, .135), (0, .49, .13)], [(0, 3, 5, 4), (4, 5, 2, 1), (0, 4, 1), (3, 2, 5)], tint(c, 1.05)); kiste(k, 0x1b1e24, (0, .548, .072), (.13, .015, .05), ohne=(0, 3)); perle(k, band, (0, .69, -.02), .03); F and federn(k, F, .65, .04, .2)
# ---------- Rumpf und Beine ----------
def streifen(k, P, c, c2, n=8, ph=0., s=(1, 1, .82), p=(0, 0, 0)):
    """Drehkörper mit senkrechten Streifen im Wechsel"""
    with k.at(p):
        for i in range(n): f = c if i % 2 == 0 else c2; V = [(math.sin((i + q) / n * TAU + ph) * r * s[0], y, math.cos((i + q) / n * TAU + ph) * r * s[2]) for r, y in P for q in (0, 1)]; k.add(V, [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(len(P) - 1)], f, mt(f), jit=0)
def pluder60(k, c=T, c2=LEI, strumpf=LEI, schuh=LED2, w=1., n=6):
    """Kurze Pluderhose mit senkrechten Streifen, Strumpf, Schuh; beide Beine gleich gebaut"""
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * .052, HIP, 0)): streifen(k, [(.034, -.092), (.061 * w, -.06), (.062 * w, -.018), (.045 * w, .02)], c, c2, n, .5, (1, 1, 1)); stange(k, strumpf, (0, -.17, 0), (0, -.07, 0), .031, 5, 1.12, m=mt(strumpf), jit=0); kiste(k, schuh, (0, -.19, .016), (.064, .042, .112), jit=0)
def weithose(k, c=LEI, schuh=LED2, haut=None, saum=T, w=1.):
    """Weite Seemannshose bis unters Knie, bloße Waden"""
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * .052, HIP, 0)): stange(k, c, (0, -.105, 0), (0, .015, 0), .058 * w, 6, .82, m=mt(c), jit=0); stange(k, saum, (0, -.113, 0), (0, -.088, 0), .0615 * w, 6, .97, m=mt(saum), jit=0); stange(k, haut or H60, (0, -.17, 0), (0, -.09, 0), .029, 5, 1.1, jit=0); kiste(k, schuh, (0, -.19, .016), (.062, .04, .11), jit=0)
def ringel(k, c=T, c2=LEI, rock=None, gurt=LED, w=1., n=4):
    """Ringelhemd der Seeleute"""
    rock = rock or c; lat(k, [(.128 * w, .15), (.1 * w, .235)], rock, 8, s=(1, 1, .82), cap=False, m=mt(rock)); lat(k, [(.103 * w, .222), (.103 * w, .254)], gurt, 8, s=(1, 1, .8), cap=False, m=mt(gurt)); Y = [.25 + i * .165 / n for i in range(n + 1)]
    for i in range(n): f = (c, c2)[i % 2]; lat(k, [((.097 + .003 * min(i, 2)) * w, Y[i]), ((.097 + .003 * min(i + 1, 2)) * w, Y[i + 1])], f, 8, s=(1, 1, .77), cap=False, m=mt(f))
    lat(k, [(.1 * w, .414), (.048 * w, .442)], c, 8, s=(1, 1, .76), m=mt(c)); two(k, [(-.03, .444, .045), (.03, .444, .045), (0, .355, .083)], [(0, 1, 2)], LEI)
def rock60(k, c=T, borte=LEI, w=1.02, gurt=LED, lang=.12, schoss=None, knoepfe=True):
    """Knielanger Rock mit heller Mittelborte und Stehkragen"""
    schoss = schoss or c; lat(k, [(.148 * w, lang), (.1 * w, .235)], schoss, 8, s=(1, 1, .84), cap=False, m=mt(schoss)); lat(k, [(.103 * w, .222), (.103 * w, .254)], gurt, 8, s=(1, 1, .8), cap=False, m=mt(gurt)); lat(k, [(.098 * w, .25), (.103 * w, .33), (.101 * w, .414), (.05 * w, .442)], c, 8, s=(1, 1, .77), m=mt(c)); borte and (two(k, [(-.017, .25, .083 * w), (.017, .25, .083 * w), (.017, .414, .081 * w), (-.017, .414, .081 * w)], [(0, 1, 2, 3)], borte, mt(borte)), two(k, [(-.02, lang + .004, .1275 * w), (.02, lang + .004, .1275 * w), (.017, .222, .089 * w), (-.017, .222, .089 * w)], [(0, 1, 2, 3)], borte, mt(borte))); lat(k, [(.062, .425), (.066, .462)], borte or c, 7, cap=False, m=mt(borte or c))
def kueras(k, c=STA, w=1.05, tau_=MES, schult=True, feld=T, schosse=True):
    """Brustharnisch mit Tauleiste am Hals und farbigem Mittelfeld"""
    harnisch(k, c, w, schosse, schult, None); lat(k, [(.1155 * w, .272), (.121 * w, .284), (.1165 * w, .296)], tau_, 8, ph=PI / 8, s=(1, 1, .88), cap=False); feld and two(k, [(-.028, .305, .108 * w), (.028, .305, .108 * w), (.03, .385, .096 * w), (-.03, .385, .096 * w)], [(0, 1, 2, 3)], feld, mt(feld))
def schaerpe60(k, c=T, s=1): lat(k, [(.106, .212), (.109, .235), (.104, .262)], c, 8, s=(1, 1, .82), cap=False, m=mt(c)); two(k, [(s * .06, .235, .078), (s * .1, .225, .056), (s * .118, .1, .08), (s * .075, .09, .104)], [(0, 1, 2, 3)], c, mt(c))
def strap_(k, s, c=LED, w=.026): strap(k, s, c, w, .4, .235, .008, mt(c))
SPH = lambda r, n=8: [(math.sin(i / n * TAU) * r, math.cos(i / n * TAU) * r) for i in range(n)]
def sphaere60(k, r=.08, c=LEI, b=MES, z=.03):
    """Armillarsphäre auf Schild oder Brust: Reif, Meridian, gewölbter Gleicher"""
    A, B = SPH(r), SPH(r * .8); n = len(A); f = lambda P, q, o=0.: fl(k, [(x, y, z + o) for x, y in P], q)
    for i in range(n): j = (i + 1) % n; f([A[j], A[i], B[i], B[j]], c); f([(A[j][0] * .44, A[j][1] * .9), (A[i][0] * .44, A[i][1] * .9), (B[i][0] * .38, B[i][1] * .9), (B[j][0] * .38, B[j][1] * .9)], c, .001)
    B = [(r * x, r * (.2 * x - .3 * (1 - x * x))) for x in (-.93, -.35, .3, .93)]; [f([(p[0], p[1] - r * .1), (q[0], q[1] - r * .1), (q[0], q[1] + r * .1), (p[0], p[1] + r * .1)], b, .003) for p, q in zip(B, B[1:])]
def schiff60(k, s=.07, z=.034, c=LEI, segel=LEI): f = lambda P, q: fl(k, [(x * s, y * s, z) for x, y in P], q); f([(-.9, -.1), (-.6, -.6), (.6, -.6), (1., .0), (.5, -.2), (-.4, -.2)], c); f([(-.7, .05), (.12, -.05), (-.1, .95)], segel); f([(.2, -.03), (.75, .02), (.42, .75)], segel)
# ---------- Schilde und Waffen ----------
def wellenschild(k, p, ry, r=.145, C=T):
    """Runder Holzschild mit heller Welle"""
    rund(k, p, ry, r, (C,), LEI if C == T else T, MES, 10, .014)
    with k.at(p, ry): n = 5; X = [(-.8 + 1.6 * i / n) * r for i in range(n + 1)]; [fl(k, [(X[i], y + (.02 if i % 2 else -.02) - .018, .022), (X[i + 1], y + (.02 if (i + 1) % 2 else -.02) - .018, .022), (X[i + 1], y + (.02 if (i + 1) % 2 else -.02) + .018, .022), (X[i], y + (.02 if i % 2 else -.02) + .018, .022)], LEI) for i in range(n) for y in (-.045,)]
def sphaerenschild(k, p, ry, r=.165, C=T, rand=MES):
    rund(k, p, ry, r, (C,), rand, None, 12, .012, 1.1)
    with k.at(p, ry): sphaere60(k, r * .68, LEI, MES, .022)
def zinnenschild(k, p, ry, s=1., C=T):
    """Schild in Form der Schildzinnen von Belém mit weißem Schiff"""
    form(k, p, ry, [(x * s, y * s) for x, y in ((-.12, .16), (-.13, -.02), (-.08, -.13), (0, -.18), (.08, -.13), (.13, -.02), (.12, .16))], C, LEI, 1.09, .024, LED)
    with k.at(p, ry): schiff60(k, .085 * s, .033)
def entermesser(k, H, L=.3, s=1., korb_=MES):
    """Breites Entermesser: gekrümmte Klinge, die zur Spitze breiter wird, Muschelkorb"""
    with k.at(H, 0, 1, .5): stange(k, LED2, (0, -.06, 0), (0, .05, 0), .015, 5, anfang=True); plate(k, [(-.019 * s, .05), (.02 * s, .05), (.036 * s, L * .55), (.052 * s, L * .82), (.03 * s, L * 1.05), (-.012 * s, L * 1.16), (-.012 * s, L * .8), (-.018 * s, L * .45)], .014, 0xe0e6ec); k.ball(korb_, (0, .035, .012), (.045, .022, .045), 0, 0); schlauch(k, korb_, [(0, .035, .045), (0, -.02, .055), (0, -.062, .012)], [.009, .01, .008], 3)
def messer_seite(k, s=-1, L=1.):
    """Entermesser in breiter Scheide am Gürtel"""
    P = [(.02, .03), (-.055, .02), (-.17 * L, -.06), (-.2 * L, -.12), (-.13 * L, -.115), (-.02, -.04)]; x = s * .128; two(k, [(x, .235 + y, z) for z, y in P], [(0, 1, 2, 3, 4, 5)], LED2); two(k, [(x + s * .008, .235 + y, z) for z, y in ((-.05, .01), (-.075, .002), (-.055, -.055), (-.03, -.045))], [(0, 1, 2, 3)], MES); k.ball(MES, (x, .25, .035), (.03, .04, .022), 0, 0); stange(k, LED2, (x, .25, .04), (x, .29, .1), .013, 4, ende=True)
def partisane60(k, H, L=1.1, s=1.):
    b, a = schaft(k, H, L, -.26, HO, .014, .1); b = (b[0], b[1] + .055, b[2] + .0055); klinge_(k, b, a, [(-.014, -.08), (.014, -.08), (.075 * s, -.02), (.04 * s, .02), (.032 * s, .08), (0, .23 * s), (-.032 * s, .08), (-.04 * s, .02), (-.075 * s, -.02)], 0xe0e6ec, .014); k.cone(T, (b[0], b[1] - .08, b[2] - .01), .036, -.1, 6, m='t')
def enterpike(k, H, L=1.2): b, a = schaft(k, H, L, -.28, HO, .0135, .1); b = (b[0], b[1] + .04, b[2] + .004); klinge_(k, b, a, [(-.012, -.05), (.016, -.06), (.075, -.02), (.085, .05), (.05, .015), (.022, .02), (0, .17), (-.02, .02)], 0xe0e6ec, .014); k.cyl(T, (b[0], b[1] - .12, b[2] - .012), .02, .06, 5, m='t')
def armbrust60(k, H): xbow(k, H)
def fahne60(k, H):
    """Fahne des Fähnrichs: Spielerfarbe, helle Armillarsphäre auf beiden Seiten"""
    x, y, z = mast_(k, H, 1.22, c=HO, knauf=None); k.ball(MES, (x, y + .03, z), .04, 0, 0); h, w = .46, .54; f = lambda u: -.03 * math.sin(u * 5); U = (0, .18, .36, .54); y -= .05; two(k, [(x + u, y - q * h - .02 * u, z + f(u)) for u in U for q in (0, 1)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(3)], T, 't')
    for e in (0, PI):
        with k.at((x + w * .5, y - h * .52, z + f(w * .5)), e): sphaere60(k, .15, LEI, MES, .016)
def signal60(k, H): schlauch(k, MES, [(H[0], H[1] - .01, H[2] - .03), (H[0], H[1] + .05, H[2] + .1), (H[0], H[1] + .12, H[2] + .25)], [.01, .012, .017], 5); k.cone(MES, (H[0], H[1] + .16, H[2] + .31), .05, -.08, 7, (.95, 0, 0)); two(k, [(H[0], H[1] + .03, H[2] + .06), (H[0], H[1] + .1, H[2] + .2), (H[0], H[1] - .04, H[2] + .22), (H[0], H[1] - .1, H[2] + .09)], [(0, 1, 2, 3)], T, 't')
def stab60(k, H):
    """Heilerstab: Laterne im Sphärenreif"""
    x, y, z = stab_(k, H, .7, c=HO); licht(k, (x, y + .07, z)); n = 8
    for a in (0, PI / 2): P = [(x + math.sin(i / n * TAU) * .085 * math.cos(a), y + .07 + math.cos(i / n * TAU) * .085, z + math.sin(i / n * TAU) * .085 * math.sin(a)) for i in range(n + 1)]; o = .012; two(k, [(p[0] + e * o * math.sin(a), p[1], p[2] + e * o * math.cos(a)) for p in P for e in (1, -1)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n)], MES)
    k.cyl(T, (x, y - .08, z), .022, .06, 5, m='t')
def tasche60(k, H): kiste(k, SAN, (H[0], H[1] - .15, H[2] + .02), (.13, .12, .08), ohne=()); two(k, [(H[0] - .067, H[1] - .025, H[2] + .063), (H[0] + .067, H[1] - .025, H[2] + .063), (H[0] + .06, H[1] - .09, H[2] + .067), (H[0] - .06, H[1] - .09, H[2] + .067)], [(0, 1, 2, 3)], T, 't'); two(k, [(H[0] - .06, H[1] - .03, H[2]), (H[0] - .05, H[1] - .03, H[2]), (H[0] + .01, H[1] + .03, H[2]), (H[0] - .01, H[1] + .03, H[2])], [(0, 1, 2, 3)], LED)
def fischkorb(k): lat(k, [(.075, .16), (.105, .26), (.1, .28)], 0xb98a4a, 8, (0, 0, -.155), cap=0x5a3a22); [two(k, [(x - .02, .27, -.15 + z), (x + .02, .27, -.15 + z), (x + .03, .33, -.15 + z), (x + .035 * q, .385, -.16 + z), (x - .025, .33, -.15 + z)], [(0, 1, 2, 3, 4)], c) for x, z, q, c in ((-.045, .02, -1, 0x8fa9c0), (.04, .03, 1, 0xa9bfd2), (.0, -.04, 1, 0x7e98b0))]
def seilrolle(k): lat(k, [(.05, 0), (.1, .0), (.1, .05), (.05, .05), (.05, 0)], [0xcdb27c, 0xb89a62, 0xcdb27c, 0x8a7044], 8, (.0, .3, -.12), rx=-PI / 2, cap=False)
def gewuerzsack(k): lat(k, [(.05, .15), (.095, .2), (.09, .32), (.05, .37), (.07, .4)], [SAN, T, SAN, SAN], 7, (0, 0, -.15), cap=0xe0a92c)
def bolzen(k, n=4, p=(.04, .16, -.125)): x, y, z = p; kiste(k, LED2, p, (.1, .17, .06), (0, 0, -.2)); kiste(k, T, (x + .032, y + .15, z), (.108, .03, .068), (0, 0, -.2), m='t'); [kiste(k, LEI, (x + .008 + i * .022, y + .175, z), (.012, .055, .012), (0, 0, -.2)) for i in range(n)]
def pfeilkoecher(k, n=4): kiste(k, LED, (.045, .2, -.115), (.085, .2, .05), (0, 0, -.3)); kiste(k, T, (.073, .285, -.115), (.092, .03, .058), (0, 0, -.3), m='t'); [kiste(k, LEI, (.08 + i * .02, .372, -.115), (.011, .09, .012), (0, 0, -.3)) for i in range(n)]
def mantel(k, c=T, l=.26, w=.13, z=-.072): cape(k, c, mt(c), l, w, flare=1.4, z=z)
def bombe60(k, H): k.ball(0x3a3f45, (H[0], H[1] - .03, H[2] + .045), .056, 1); lat(k, [(.0585, -.052), (.06, -.04), (.0585, -.028)], T, 8, (H[0], H[1], H[2] + .045), cap=False, m='t'); k.rod(ROPE, (H[0], H[1] + .02, H[2] + .045), (H[0] + .015, H[1] + .065, H[2] + .05), .009, 3); k.ball(0xffb04a, (H[0] + .015, H[1] + .07, H[2] + .05), .02, 0, m='g')
def fass60(k): lat(k, [(.075, 0), (.12, .06), (.125, .12), (.12, .18), (.075, .24)], [HO, T, T, HO], 9, cap=0x2a1c18, m=None); [lat(k, [(.112, y), (.116, y + .02)], MES, 9, cap=False) for y in (.03, .185)]; funke(k, LUNTE)
# ---------- Pferde: iberische Rasse mit dichter Mähne ----------
def ross60(k, c=0xe9e3d8, mane=0xfaf6ee, lang=False, saum=LEI, zeug=LED2, **kw): pferd(k, c, mane, maehne='voll', dick=1.05, **kw); decke(k, LANG if lang else SATTEL, .24 if lang else .33, T, saum, None); zaum(k, zeug, MES); gurt(k, KOB if lang else zeug, MES if lang else T); return SY
P6 = pluder60
V60 = Volk(60, H60,
    bein={'*': lambda k: P6(k), 'worker': lambda k: weithose(k, LEI, LED, H60, T), 'worker_1': lambda k: weithose(k, KOB, LED2, H60b, LEI, 1.05), 'spear': lambda k: weithose(k, SAN, LED2, H60d, T), 'spear_1': lambda k: P6(k, T, LEI, LEI, LED2, 1.03), 'sword': lambda k: weithose(k, LEI, LED2, H60b, T, 1.05), 'sword_1': lambda k: P6(k, T, MES, KOB, LED2, 1.06), 'archer': lambda k: hose(k, GRU, LED, 1., LEI), 'archer_1': lambda k: P6(k, GRU, LEI, T, LED2, 1.), 'xbow': lambda k: P6(k, KOB, LEI, LEI, LED2, .98), 'healer': lambda k: barfuss(k, H60c, LED), 'banner': lambda k: P6(k, LEI, T, T, LED2, 1.05), 'gunner': lambda k: P6(k, DUN, T, LEI, LED2, 1.03), 'musk': lambda k: P6(k, KOB, LEI, T, LED2, 1.06), 'skirm': lambda k: weithose(k, SAN, LED, H60d, T), 'gren': lambda k: P6(k, T, DUN, LEI, LED2, 1.04), 'keg': lambda k: weithose(k, KOB, LED, H60, LEI, 1.05)},
    arm={'*': a_(T, zier=stulpe(LEI)), 'worker': a_(LEI), 'worker_1': a_(T, None, 1.03, oberarm(LEI), H60b), 'scout': a_(T, zier=stulpe(LED2)), 'spear': a_(T, None, 1., oberarm(LEI), H60d), 'spear_1': a_(T, zier=beide(oberarm(LEI, 1.02), stulpe(STA2))), 'sword': a_(LEI, None, 1.05, oberarm(T), H60b), 'sword_1': a_(KOB, None, 1.05, beide(oberarm(T, 1.05), stulpe(STA, 1.05))), 'archer': a_(GRU, zier=stulpe(LED)), 'archer_1': a_(T, None, 1., stulpe(LED), H60c), 'xbow': a_(KOB, None, 1., stulpe(LEI), H60b), 'healer': a_(LEI, zier=stulpe(T)), 'banner': a_(T, None, 1.05, stulpe(LEI)), 'knight': a_(STA, zier=stulpe(MES, 1.05)), 'rider': a_(LEI, zier=stulpe(LED2)), 'rider_1': a_(T, None, 1.02, stulpe(STA2), H60d),
         'gunner': a_(T, None, 1.02, oberarm(LEI), H60b), 'musk': a_(T, None, 1.03, stulpe(LEI)), 'skirm': a_(LEI, None, 1., oberarm(T), H60d), 'gren': a_(DUN, None, 1.06, stulpe(LED, 1.08), H60), 'keg': a_(H60, None, 1.08), 'drag': a_(T, zier=stulpe(LED))},
    rumpf={'*': lambda k: rock60(k), 'worker': lambda k: ringel(k, T, LEI, T, LED, 1.), 'worker_1': lambda k: (ringel(k, T, LEI, T, MES, 1.03), schuerze(k, LED, .12, .14, .1, .112)), 'scout': lambda k: (rock60(k, T, LEI, 1., LED2, .13), strap_(k, 1)), 'spear': lambda k: (ringel(k, T, LEI, SAN, LED2, 1.02), messer_seite(k, -1, .8)), 'spear_1': lambda k: (wams(k, T, None, LEI, 1.03, LED2), kueras(k, STA, 1.03), messer_seite(k)),
           'sword': lambda k: (ringel(k, LEI, T, LEI, LED2, 1.03), schaerpe60(k, T), strap_(k, 1)), 'sword_1': lambda k: (wams(k, KOB, None, T, 1.05, LED2), kueras(k, STA, 1.07, MES), schaerpe60(k, T, 1)), 'archer': lambda k: (rock60(k, GRU, None, .99, LED, .14, T), schal(k, T)), 'archer_1': lambda k: (rock60(k, T, GRU, 1.02, LED2, .14), strap_(k, -1, LED2)), 'xbow': lambda k: (wams(k, KOB, None, T, 1.02, LED2), harnisch(k, STA2, 1.02, False, False, T)), 'healer': lambda k: (torso(k, LEI, 'v', LEI, 'v', T, 1.04, True), kiste(k, T, (0, .07, .112), (.12, .17, .012), (-.14, 0, 0), m='t')),
           'banner': lambda k: (rock60(k, T, MES, 1.05, LEI, .13), schaerpe60(k, LEI)), 'knight': lambda k: (wams(k, T, None, T, 1.05), kueras(k, STA, 1.09, MES, True, T, False)), 'rider': lambda k: (ringel(k, T, LEI, T, LED2, 1.01), strap_(k, 1)), 'rider_1': lambda k: (wams(k, T, None, KOB, 1.03, LED2), kueras(k, STA2, 1.05, MES, False)), 'gunner': lambda k: (rock60(k, T, LEI, 1.03, LED2, .15), tasche(k, LED2, -1), strap_(k, 1)), 'musk': lambda k: (rock60(k, T, MES, 1.05, LED2, .12, KOB), strap_(k, 1, LEI), tasche(k, LED2, -1)),
           'skirm': lambda k: (ringel(k, LEI, KOB, T, LED, 1.02), strap_(k, 1, T), tasche(k, LED, -1)), 'gren': lambda k: (wams(k, DUN, None, T, 1.06, LED2), harnisch(k, STA2, 1.05, False, True, T), schuerze(k, LED, .13, .15, .1, .122)), 'drag': lambda k: (rock60(k, T, LEI, 1.02, LED2, .15), strap_(k, 1)), 'keg': lambda k: (ringel(k, T, LEI, T, LED2, 1.05), schuerze(k, LED, .13, .16, .1, .12))},
    kopf={'*': lambda k: morion60(k), 'worker': lambda k: strickmuetze(k, T), 'worker_1': lambda k: strickmuetze(k, KOB, T, H60b, SW_, 1), 'scout': lambda k: hut60(k, DUN, T, H60b, SW_, 2, .16, (LEI,)), 'spear': lambda k: kopftuch60(k, T, H60d, SW_), 'spear_1': lambda k: morion60(k, STA, T, None, MES, H60, BR_, 1), 'sword': lambda k: kopftuch60(k, T, H60b, SW_, 1), 'sword_1': lambda k: morion60(k, STA, T, (T, LEI), MES, H60c, DB, 1), 'archer': lambda k: barett60(k, GRU, (LEI,), H60, BR_, 0, .14, T), 'archer_1': lambda k: barett60(k, T, (LEI, GRU), H60c, DB, 2), 'xbow': lambda k: eisenhut60(k, STA2, None, H60b, SW_, 1),
          'healer': schleier, 'banner': lambda k: barett60(k, T, (LEI, MES, LEI), H60, SW_, 1, .165), 'knight': visier, 'rider': lambda k: strickmuetze(k, T, LEI, H60, BR_, 2, .8), 'rider_1': lambda k: morion60(k, STA2, T, None, MES, H60d, SW_, 1), 'gunner': lambda k: barett60(k, LEI, None, H60b, SW_, 1, .15, T), 'musk': lambda k: hut60(k, DUN, T, H60, SW_, 1, .18, (T, LEI)), 'skirm': lambda k: hut60(k, 0xd9bd78, T, H60d, SW_, 0, .19, None, False), 'gren': lambda k: eisenhut60(k, STA, (T,), H60, DB, 2), 'drag': lambda k: hut60(k, KOB, LEI, H60c, DB, 2, .15, (T,)), 'keg': lambda k: kopftuch60(k, LEI, H60, SW_, 3)},
    ruecken={'*': lambda k: None, 'worker': fischkorb, 'worker_1': gewuerzsack, 'scout': lambda k: mantel(k, T, .22, .115), 'spear': seilrolle, 'spear_1': lambda k: None, 'archer': lambda k: pfeilkoecher(k, 3), 'archer_1': lambda k: pfeilkoecher(k, 4), 'xbow': lambda k: bolzen(k, 3), 'banner': lambda k: mantel(k, KOB, .25, .125), 'knight': lambda k: mantel(k, T, .26, .135, -.098), 'skirm': seilrolle, 'musk': lambda k: mantel(k, KOB, .2, .115)},
    schild={'*': lambda k, p, ry: wellenschild(k, p, ry), 'spear': lambda k, p, ry: wellenschild(k, p, ry, .15), 'spear_1': lambda k, p, ry: zinnenschild(k, p, ry, 1.05), 'sword': lambda k, p, ry: wellenschild(k, p, ry, .125, KOB), 'sword_1': lambda k, p, ry: sphaerenschild(k, p, ry, .165), 'rider': lambda k, p, ry: wellenschild(k, p, ry, .13), 'rider_1': lambda k, p, ry: zinnenschild(k, p, ry, .9), 'knight': lambda k, p, ry: sphaerenschild(k, p, ry, .135)},
    speer={'*': lambda k, H: enterpike(k, H, 1.05), 'spear_1': lambda k, H: partisane60(k, H, 1.15), 'rider': lambda k, H: enterpike(k, H, 1.15), 'rider_1': lambda k, H: partisane60(k, H, 1.2, .9)}, klinge={'*': lambda k, H: entermesser(k, H, .3), 'sword_1': lambda k, H: entermesser(k, H, .38, 1.15)}, lanze=lambda k, H: spearw(k, H, 1.4, -.32, 0xe0e6ec, .015, KOB, 1.25, True),
    bogen=dict(L=.31, wood=0x8a5a30, tip=T, rec=False), armbrust=armbrust60, signal=signal60, stab=stab60, linke={'healer': tasche60, '*': lambda k, H: None}, fahne=fahne60, bombe=bombe60,
    gewehr={'gunner': dict(L=.54, r=.022, lunte=True, stock=HO, metal=STA2), 'musk': dict(L=.8, r=.0155, lunte=True, stock=HO2, metal=STA2), 'skirm': dict(L=.7, r=.013, stock=HO), 'drag': dict(L=.44, r=.019, stock=HO, metal=STA2)},
    fass=fass60,
    ross={'*': ross60, 'scout': lambda k: ross60(k, 0xb87a45, 0xe8d8b4), 'rider': lambda k: ross60(k, 0x8f8a86, 0x4a4643), 'rider_1': lambda k: ross60(k, 0x5e3a26, 0x1c1512, blesse=0xf0e8da), 'knight': lambda k: ross60(k, 0xefeae0, 0xfaf6ee, True, MES), 'drag': lambda k: ross60(k, 0x8a4f2c, 0x241812, sock=0xf0e8da)},
    sitz={'*': (LEI, LED2), 'scout': (SAN, LED2), 'knight': (STA, STA2), 'rider_1': (KOB, LED2), 'rider': (LEI, LED), 'drag': (KOB, LED2)})
G60 = globals()
# ====================================================================== eigene Einheit: Seesoldat
from eigen import Neu, NIX
def u_f60(k):
    """Seesoldat: Morion mit hohem Kamm und Federn, blanker Harnisch, gestreifte Pluderhosen, kurze Büchse, großes Entermesser am Gürtel"""
    sparsam(figur(Neu(V60, None, gewehr=dict(L=.5, r=.025, lunte=True, stock=0x7a4a28, metal=STA2), kopf=lambda k: morion60(k, STA, T, (LEI, T), MES, H60b, SW_, 1), rumpf=lambda k: (wams(k, T, None, T, 1.05, LED2), kueras(k, STA, 1.08, MES), messer_seite(k, -1, 1.25), strap_(k, 1, LED2)), arm=a_(T, None, 1.07, beide(oberarm(LEI, 1.05), stulpe(STA, 1.05)), H60b), bein=lambda k: pluder60(k, T, LEI, LEI, LED2, 1.16, 8), ruecken=NIX), 'gunner'), G60)(k)
def g60(k):
    """Leibwache: vergoldeter Morion, drei Federn"""
    morion60(k, MES, T, (T, LEI, T), KOB, H60, SW_, 2)
SPAET = copy.copy(V60); SPAET.rumpf = {**V60.rumpf, 'knight': lambda k: wams(k, T, None, T, 1.03, LED2)}; SPAET.sitz = {**V60.sitz, 'knight': (LEI, LED2)}      # der Kürassier bekommt den Panzer aus spaet.py
ALL = {n: U(sparsam(figur(V60, r), G60)) for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f60{'_1' if r.endswith('_1') else ''}"]} | {'u_f60': U(sparsam(u_f60, G60))} | spaete(SPAET, g60, STA, LEI, G60)
