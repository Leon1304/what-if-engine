# Trachten des Volkes 58 Angelsachsen, siehe tracht.py: knielange Wollkittel mit Brettchenborte und Wadenwickeln, Umhang mit runder Scheibenfibel an der rechten Schulter, lange Schnurrbärte, Strohhut, Filzkappe, Schleiertuch;
# Kettenhemden bis zum Knie, Spangenhelme mit Augenbrille und Goldbändern, Rundschilde in Vierteln mit spitzem Buckel, Tropfenschilde mit weißem Drachen, Flügelspeere, Schwerter mit breitem Knauf, Sax am Gürtel, Ponys.
# Metall in Gold und Granatrot. Bewusst anders als Nordmänner (Felle, Drachenköpfe), Frostgard, Engländer (Waffenröcke) und Waräger. Zeichen: weißer Drache, Eber; keine Runen, keine Räder und Wirbel.
from tracht import *
import tracht as TR, copy
from neuvolk import spaete, sparsam
from schlank import ringe_s as ringe, schlauch, stange, kiste, perle, rohr
import spaet as SP
H58, HB58, HC58, HD58 = 0xe6b48a, 0xc9935f, 0xf0c8a4, 0x9a6642              # Hauttöne
BLO, ROT, BRA, GRAU, SCHW = 0xd9aa52, 0xb0602a, 0x6a4426, 0xb8b0a4, 0x33251c  # Haare
CR, GRA, GRA2, GO, GO2 = 0xf5eedc, 0xa62238, 0x741626, 0xe2ab38, 0xf4cf6c
WAID, WAU, NAT, MOO, KRA = 0x3f6488, 0xc9a842, 0xd8c8a4, 0x5f7a42, 0xb05038  # Färberwaid, Wau, naturfarben, Moosgrün, Krapp
LED, LED2, HO, EIS, EIS2, STA, STR, STR2 = 0x8a5a36, 0x4a3224, 0x9a7044, 0x9aa3ab, 0x78828b, 0xdde3e8, 0xe6b84c, 0xf0cc6a
def fl(k, P, c, m=None): two(k, P, [tuple(range(len(P)))], c, m or mt(c))
# ---------- Zeichen ----------
DRK = [(1.02, .5), (.74, .68), (.5, .92), (.5, .6), (.32, .3), (.14, .2), (.2, 1.02), (-.1, .64), (-.42, .94), (-.4, .5), (-.74, .6), (-.36, .02), (-.7, -.08), (-.86, .26), (-1.1, -.1), (-.86, -.3), (-.32, -.34), (-.26, -.5), (-.36, -.88), (-.06, -.88), (.02, -.42), (.3, -.36), (.46, -.64), (.62, -.52), (.5, -.1), (.6, .28), (.78, .38)]
def drache58(k, s=.1, c=CR, z=.006, d=1, beid=True):
    P = [(x * s * d, y * s, z) for x, y in DRK]; f = tuple(range(len(P))); k.add(P, [f, f[::-1]] if beid else [f if d > 0 else f[::-1]], c, mt(c), jit=.02)
def eberkamm(k, y, s=1., c=GO2):
    """Eber als Helmzier: steht längs auf dem Scheitel, vier Beine, gesenkter Rüssel mit Hauern, Borstenkamm in Granatrot"""
    P = [(.135, .012), (.142, .036), (.1, .07), (.06, .088), (-.03, .085), (-.085, .07), (-.095, .04), (-.06, .024), (.05, .02), (.09, .014)]; plate(k, [(z * s, y + h * s) for z, h in P], .046 * s, c)
    plate(k, [(z * s, y + h * s) for z, h in ((.05, .03), (.055, -.03), (.03, -.03), (.02, .03))], .04 * s, c); plate(k, [(z * s, y + h * s) for z, h in ((-.055, .03), (-.06, -.04), (-.085, -.04), (-.092, .05))], .04 * s, c)
    two(k, [(0, y + h * s, z * s) for z, h in ((.06, .08), (.04, .118), (.02, .08), (0, .122), (-.02, .08), (-.045, .112), (-.075, .068))], [(0, 1, 2), (2, 3, 4), (4, 5, 6)], GRA); two(k, [(q * x * s, y + h * s, z * s) for q in (1, -1) for x, h, z in ((.024, .03, .112), (.034, .062, .126), (.024, .036, .095))], [(0, 1, 2), (3, 4, 5)], CR); two(k, [(q * x * s, y + h * s, z * s) for q in (1, -1) for x, h, z in ((.01, .08, .07), (.026, .07, .062), (.042, .112, .05))], [(0, 1, 2), (3, 4, 5)], GRA); kiste(k, GRA2, (0, y + .025 * s, .14 * s), (.03 * s, .022 * s, .01), ohne=(3,))
# ---------- Rumpf ----------
def kittel(k, c=T, borte=GO, w=1., gurt=LED2, lang=False, rock=None, hals=True, schnalle=True, stich=GRA):
    """Wollkittel bis übers Knie, Brettchenborte an Saum und Halsschlitz, Gürtel mit Goldschnalle"""
    u = rock or c; torso(k, c, mt(c), u, mt(u), gurt, w, lang); y0, r = (.05, .15) if lang else (.115, .128)
    if borte: lat(k, [(r * w * 1.045, y0 - .004), (r * w * .99, y0 + .03)], borte, 8, s=(1, 1, .82), cap=False, m=mt(borte), jit=.03)
    if hals and borte: fl(k, [(-.034, .428, .066), (.034, .428, .066), (.018, .33, .083 * w), (-.018, .33, .083 * w)], borte); stich and fl(k, [(-.012, .42, .0725), (.012, .42, .0725), (.006, .345, .087 * w), (-.006, .345, .087 * w)], stich)
    schnalle and kiste(k, GO2, (0, .222, .078 * w), (.04, .036, .014), ohne=(0, 3))
def kette(k, w=1.04, c=EIS, c2=EIS2, rock=T, borte=GO, lang=True, gurt=LED2):
    """Kettenhemd bis zum Knie mit gezacktem Saum, darunter der Kittel in Spielerfarbe"""
    torso(k, c, 'v', rock, mt(rock), gurt, w, lang); y0 = .055 if lang else .115; r = .146 if lang else .13
    lat(k, [(r * w * 1.02, y0 + .045), (.128 * w, y0 + .1), (.1 * w, .225)], [c2, c], 8, s=(1, 1, .82), cap=False, jit=.05); lat(k, [(r * w * 1.045, y0 - .004), (r * w, y0 + .022)], borte, 8, s=(1, 1, .82), cap=False, jit=.03); ringe(k, c2, c, 3, w)
    kiste(k, GO2, (0, .222, .08 * w), (.046, .038, .014), ohne=(0, 3)); perle(k, GRA, (0, .241, .096 * w), .013)
def umhang(k, c=T, l=.31, w=.13, saum=GO, fibel=True, pelz=None, z=-.066):
    """Rechteckiger Umhang, an der rechten Schulter mit runder Goldfibel gesteckt"""
    P = [(x * w * b, .415 - l * q, z - .012 - o - .02 * (1 - abs(x))) for q, b, o in ((0, .95, 0), (.4, 1.1, .035), (.9, 1.28, .078), (1, 1.33, .088)) for x in (-1, -.5, 0, .5, 1)]; F = [(i * 5 + j, i * 5 + j + 1, i * 5 + j + 6, i * 5 + j + 5) for i in range(3) for j in range(4)]; two(k, P, F[:8], c, mt(c)); two(k, P, F[8:], saum or c, mt(saum or c))
    fl(k, [(-.125, .425, -.05), (.03, .435, -.07), (.1, .425, .035), (.085, .39, .07), (-.02, .405, .085), (-.115, .395, .03)], c) if fibel else None
    if fibel: fl(k, [(.085, .395, .072), (.02, .4, .086), (.05, .28, .1), (.115, .3, .068)], c); rohr(k, GO, (.066, .396, .076), .031, .016, 7, .9, (1.35, 0, 0), oben=True); perle(k, GRA, (.068, .4, .095), .014)
    if pelz: lat(k, [(.125, .4), (.118, .435), (.07, .45)], pelz, 8, s=(1, 1, .86), cap=False, jit=.12)
def sax(k, s=-1): stange(k, LED2, (s * .125, .235, .045), (s * .13, .19, -.11), .017, 4, .7, ende=True); stange(k, GO, (s * .125, .237, .05), (s * .123, .25, .095), .012, 4, ende=True); kiste(k, GRA, (s * .127, .205, -.03), (.028, .03, .03))
def koecher(k, n=4, c=LED): kiste(k, c, (.05, .16, -.13), (.085, .22, .055), (0, 0, -.3)); kiste(k, T, (.098, .325, -.13), (.092, .03, .06), (0, 0, -.3), 't'); [kiste(k, CR, (.082 + i * .021, .385, -.13), (.012, .055, .012), (0, 0, -.3)) for i in range(n)]
def rolle(k, c=NAT): stange(k, c, (-.105, .34, -.125), (.105, .34, -.125), .042, 6, m=mt(c), anfang=True, ende=True); [stange(k, LED2, (q * .055 - .008, .34, -.125), (q * .055 + .008, .34, -.125), .046, 6) for q in (1, -1)]
def korblast(k): lat(k, [(.075, 0), (.098, .13)], 0xc79a58, 7, (0, .23, -.16), cap=STR2); [perle(k, c, (x, .37, -.16 + z), .032) for x, z, c in ((.035, .02, 0xc8402e), (-.04, .0, 0xc8402e), (.0, -.035, 0x9ab83e))]
# ---------- Kopf ----------
def kopf58(k, haut=H58, haar=BLO, bart_=1, haare=True, zoepfe=False):
    """bart_: 0 glatt, 1 langer Schnurrbart, 2 Vollbart; Haare bis in den Nacken"""
    head(k, haut, haar, haar if bart_ == 2 else None, hairs=False)
    if haare: k.ball(haar, (0, .512, -.03), (.09, .074, .068), 0, 0, (0, 0, 0))
    if bart_ == 1: fl(k, [(-.07, .455, .07), (-.03, .49, .088), (0, .497, .092), (.03, .49, .088), (.07, .455, .07), (0, .478, .091)], haar)
    zoepfe and [stange(k, haar, (q * .075, .5, .03), (q * .085, .33, .075), .02, 4, .6, ende=True) for q in (1, -1)]
def strohhut(k, haut=HB58, haar=BLO, bart_=1, r=.175, c=STR, band=T):
    kopf58(k, haut, haar, bart_); krempe(k, .552, r, c, band, .075, n=10, tip=-.018, k2=STR2)
def filzkappe(k, c=T, haut=H58, haar=BRA, bart_=1, rand=None, h=.655, knick=True, zoepfe=False):
    """Weiche Filzkappe, Spitze nach vorn gekippt"""
    kopf58(k, haut, haar, bart_, True, zoepfe); lat(k, [(.097, .545), (.09, .6), (.05, h - .012), (0, h)], c, 8, (0, 0, -.006), PI / 8, m=mt(c)); lat(k, [(.102, .535), (.099, .568)], rand or tint(LED, .9), 8, (0, 0, -.006), PI / 8, cap=False, m=mt(rand) if rand else 'v'); knick and k.ball(c, (0, h - .008, .035), (.036, .026, .042), 0, 0, (0, 0, 0), m=mt(c))
def schleier(k, c=CR, haut=HC58, haar=BLO, reif=GO):
    """Schleiertuch der Frauen, fällt auf die Schultern, schmaler Goldreif"""
    head(k, haut, haar, hairs=False); lat(k, [(.103, .55), (.08, .613), (0, .632)], c, 8, (0, 0, -.012), PI / 8, m=mt(c)); lat(k, [(.105, .415), (.074, .462)], c, 8, (0, 0, -.004), PI / 8, cap=False, m=mt(c)); nackentuch(k, c, .53, .16, .096, .13, .03, 5, .75); fl(k, [(-.07, .56, .07), (0, .58, .082), (.07, .56, .07), (.06, .597, .052), (0, .61, .06), (-.06, .597, .052)], haar); reif and lat(k, [(.103, .572), (.1, .592)], reif, 8, (0, 0, -.014), PI / 8, cap=False, m=mt(reif))
def spangen(k, c=EIS, band=GO, haut=H58, haar=BLO, bart_=1, h=.7, brille=True, kette_=True, busch_=None):
    """Spangenhelm: kegelige Haube, vier Bänder, Stirnreif, Augenbrille mit Nase, Kettengeflecht im Nacken"""
    kopf58(k, haut, haar, bart_, False); lat(k, [(.101, .55), (.092, .61), (.05, .67), (.0, h)], [c, tint(c, 1.12), c], 8, (0, 0, -.004), PI / 8); lat(k, [(.107, .54), (.106, .568)], band, 8, (0, 0, -.004), PI / 8, cap=False, m=mt(band))
    for a in (0, PI / 2, PI, -PI / 2): g = lambda r, y, w: [(math.sin(a) * r + math.cos(a) * e * w, y, math.cos(a) * r - math.sin(a) * e * w - .004) for e in (1, -1)]; A, B, C = g(.097, .566, .013), g(.089, .612, .012), g(.05, .674, .009); k.add([A[1], A[0], B[0], B[1], C[0], C[1], (0, h + .008, -.004)], [(0, 1, 2, 3), (3, 2, 4, 5), (5, 4, 6)], band, mt(band), jit=.02)
    k.ball(band, (0, h + .01, -.004), .018, 0, m=mt(band))
    if brille:
        for q in (1, -1): R = [(q * (.035 + math.cos(t) * r_ * 1.05), .53 + math.sin(t) * r_ * .8, .0945 - (.012 if math.cos(t) > .3 else 0)) for r_ in (.036, .022) for t in [i * TAU / 6 for i in range(6)]]; k.add(R, [f for i in range(6) for f in [((i, (i + 1) % 6, 6 + (i + 1) % 6, 6 + i))[::q]]], band, mt(band), jit=.02)
    kiste(k, band, (0, .482, .094), (.016, .075, .012), m=mt(band), ohne=(3,)); kette_ and nackentuch(k, EIS2, .548, .13, .1, .118, .01, 6, .95)
    if busch_: schlauch(k, busch_, [(0, h + .015, -.004), (0, h + .07, -.05), (0, h + .01, -.13), (0, h - .1, -.16)], [.016, .036, .032, .003], 5, mt(busch_))
def maske(k, haut=H58, c=GO, c2=GO2):
    """Prunkhelm nach Art von Sutton Hoo: vergoldete Glocke, Gesichtsmaske mit Augenlöchern, Brauen in Granatrot, Bart aus Goldblech, Wangen- und Nackenschutz, Eber auf dem Kamm"""
    head(k, haut, BRA, hairs=False); lat(k, [(.104, .54), (.105, .59), (.075, .645), (0, .672)], [c, tint(c, 1.1), c], 8, (0, 0, -.004), PI / 8); lat(k, [(.11, .548), (.109, .572)], GRA, 8, (0, 0, -.004), PI / 8, cap=False)
    X = [(-.082, .054), (-.05, .09), (0, .106), (.05, .09), (.082, .054)]; q = lambda i, y, d=0: (X[i][0], y, X[i][1] + d); k.add([q(i, .55) for i in range(5)] + [q(i, .527) for i in range(5)] + [q(i, .497) for i in range(5)] + [(-.062, .43, .05), (-.034, .422, .082), (0, .418, .096), (.034, .422, .082), (.062, .43, .05)], [f for i in range(4) for f in ((5 + i, 6 + i, 1 + i, i), (15 + i, 16 + i, 11 + i, 10 + i))], c2, jit=.03)
    fl(k, [(-.016, .5, .108), (.016, .5, .108), (.013, .53, .11), (-.013, .53, .11)], c2); [k.add([(e * .02, .502, .1025), (e * .075, .502, .0655), (e * .075, .525, .0655), (e * .02, .525, .1025)], [(0, 1, 2, 3)[::e]], 0x1c1410, jit=0) for e in (1, -1)]
    [fl(k, [(e * .008, .54, .1125), (e * .05, .558, .0965), (e * .09, .543, .056), (e * .05, .537, .0965)], GRA) for e in (1, -1)]; fl(k, [(-.068, .444, .0705), (-.03, .481, .1), (0, .484, .1115), (.03, .481, .1), (.068, .444, .0705), (.03, .468, .1), (0, .474, .1115), (-.03, .468, .1)], 0xa8701c); kiste(k, GO2, (0, .478, .106), (.018, .064, .014), ohne=(0, 3)); perle(k, GRA, (0, .548, .117), .013)
    [fl(k, [(e * .104, .545, .035), (e * .106, .545, -.045), (e * .09, .43, -.01), (e * .078, .44, .045)], c) for e in (1, -1)]; A = [-1.0, -.35, .35, 1.0]; two(k, [(math.sin(a) * .1, .55, -.004 - math.cos(a) * .1) for a in A] + [(math.sin(a) * .125, .455, -.03 - math.cos(a) * .112) for a in A], [(j, j + 1, j + 5, j + 4) for j in range(3)], tint(c, .92)); plate(k, [(.105, .59), (.075, .655), (0, .685), (-.075, .655), (-.105, .59), (-.07, .6), (0, .65), (.07, .6)], .026, c2); eberkamm(k, .672, 1.12)
# ---------- Schilde und Waffen ----------
def rs(k, p, ry, r=.13, C=(T, T, T, CR, CR, CR), rand=GO, n=12, spitz=True, s=1.):
    """Rundschild in Vierteln mit hohem Spitzbuckel"""
    rund(k, p, ry, r, C, rand, None, n, .022, 1.09)
    with k.at(p, ry): rohr(k, EIS2, (0, 0, .012), r * .34, .02, 6, .8, (PI / 2, 0, 0)); k.cone(GO2 if rand == GO else EIS, (0, 0, .03), r * .28, .034, 6, (PI / 2, 0, 0))
KITE = [(-.62, .78), (-1, .42), (-.94, -.05), (-.5, -.95), (0, -1.55), (.5, -.95), (.94, -.05), (1, .42), (.62, .78), (0, .92)]
def tropfen(k, p, ry, w=.115, bild='drache', rand=GO):
    """Tropfenschild mit weißem Drachen"""
    form(k, p, ry, [(x * w, y * w * 1.12) for x, y in KITE], T, rand, 1.09, .024, HO)
    with k.at(p, ry), k.at((0, -.0, .0245)): drache58(k, w * .66, CR, .006, 1, False) if bild == 'drache' else perle(k, GO2, (0, 0, .01), .03)
def speer58(k, H, L=1.0, s=1., band=T, fluegel=True):
    """Speer mit breitem Blatt und Flügeln an der Tülle"""
    b, a = schaft(k, H, L, -.26, HO, .0135); klinge_(k, b, a, ([(-.012, -.07), (-.05, -.045), (-.05, -.028), (-.014, -.02)] if fluegel else [(-.012, -.05)]) + [(-.036 * s, .06 * s), (0, .21 * s), (.036 * s, .06 * s)] + ([(.014, -.02), (.05, -.028), (.05, -.045), (.012, -.07)] if fluegel else [(.012, -.05)]), STA, .014); band and stange(k, band, (b[0], b[1] - .17, b[2] - .017), (b[0], b[1] - .1, b[2] - .01), .021, 5, m=mt(band))
def schwert58(k, H, L=.4, g=GO):
    """Schwert: breite Klinge mit Hohlkehle, kurze Parierstange, dicker Knauf mit Granat"""
    swordw(k, H, L, .042, STA, g, .5)
    with k.at(H, 0, 1, .5), k.at((0, 0, 0), .75): kiste(k, g, (0, -.075, 0), (.032, .035, .07), ohne=()); perle(k, GRA, (.0, -.045, 0), .02)
def daenenaxt(k, a, b, L=1.12, unten=.14, s=1.):
    """Lange Axt durch beide Fäuste a (oben) und b (unten): Eschenstiel, breite dünne Schneide nach vorn und 40° nach außen (sonst sieht man von vorn nur die Kante), goldenes Flechtmuster auf dem Blatt"""
    A, B = V3(a), V3(b); d = (A - B).normalized(); u = B - d * unten; o = u + d * L; stange(k, HO, u, o, .0155, 6, anfang=True, ende=True); x = V3((.64, 0, .77)); y = d; z = x.cross(y).normalized(); x = y.cross(z).normalized(); M = Matrix((z, y, x)).transposed().to_4x4(); k.st.append(k.st[-1] @ Matrix.Translation(o - d * .06) @ M)
    P = [(-.025, -.032), (.045, -.03), (.12, -.1), (.175, -.145), (.2, -.07), (.207, .0), (.2, .07), (.175, .14), (.11, .075), (.045, .03), (-.025, .032)]; plate(k, [(p * s, q * s) for p, q in P], .02, STA); [fl(k, [(e * .012, q * s, p * s) for p, q in ((.05, -.02), (.1, -.055), (.13, 0), (.1, .055), (.05, .02))], GO2) for e in (1, -1)]; [fl(k, [(e * .014, q * s, p * s) for p, q in ((.075, 0), (.092, -.022), (.11, 0), (.092, .022))], GRA) for e in (1, -1)]; stange(k, GO, (0, -.045, 0), (0, .05, 0), .023, 6, anfang=True, ende=True); k.st.pop(); q = u + d * (L * .62); stange(k, T, q, q + d * .07, .022, 6, m='t', anfang=True, ende=True)
def horn58(k, H): schlauch(k, [GO, CR, CR, GO], [(H[0], H[1], H[2] - .02), (H[0] - .01, H[1] + .03, H[2] + .05), (H[0] - .015, H[1] + .07, H[2] + .12), (H[0] - .01, H[1] + .16, H[2] + .16), (H[0] - .005, H[1] + .2, H[2] + .155)], [.012, .018, .03, .044, .048], 6, ende=True)
def lanze58(k, H, L=1.15, low=-.3, wimpel=T, s=1.):
    b, a = schaft(k, H, L, low, HO, .013); klinge_(k, b, a, [(-.012, -.05), (-.032 * s, .06 * s), (0, .19 * s), (.032 * s, .06 * s), (.012, -.05)], STA, .013); x, y, z = b
    wimpel and (fl(k, [(x, y - .06, z - .006), (x, y - .19, z - .02), (x - .02, y - .17, z - .16), (x + .01, y - .125, z - .13), (x - .02, y - .08, z - .16)], T, 't'))
def stab58(k, H):
    """Heilerstab: Haselstock mit Kräuterbund, Licht"""
    x, y, z = stab_(k, H, .66, c=HO); lat(k, [(.02, 0), (.045, .03), (.02, .06)], GO, 6, (x, y - .02, z), cap=False); licht(k, (x, y + .07, z), .054); [stange(k, GO2, (x + q * .035, y + .01, z), (x + q * .058, y + .1, z), .009, 3) for q in (1, -1)]; [fl(k, [(x + q * .012, y - .05, z + .012), (x + q * .04, y - .05, z + .012), (x + q * .062, y - .21, z + .0), (x + q * .02, y - .2, z + .0)], c, mt(c)) for q, c in ((1, MOO), (-1, 0x8e6bd8))]
def heilkorb(k, H): lat(k, [(.045, -.09), (.066, -.02)], 0xc79a58, 7, (H[0], H[1] - .02, H[2] + .03), cap=MOO); [perle(k, c, (H[0] + a, H[1] - .02, H[2] + .03 + b), .022) for a, b, c in ((.02, .02, 0x8e6bd8), (-.025, .0, GO2), (.01, -.03, CR))]
def banner58(k, H):
    """Drachenbanner: weißer Drache auf Spielerfarbe, Goldsaum, vergoldeter Eber auf der Stange"""
    x, y, z = mast_(k, H, 1.2, c=HO, knauf=None); k.st.append(k.st[-1] @ Matrix.Translation((x, y - .68, z)) ); eberkamm(k, .68, 1.0); k.st.pop(); stange(k, HO, (x - .19, y - .07, z + .02), (x + .19, y - .07, z + .02), .012, 4, anfang=True, ende=True); tuch(k, x, y - .07, z, .36, .4, 'schwalbe', T, lambda k: drache58(k, .15, z=.0), GO)
def feuer58(k, H, s=1.): lat(k, [(.02 * s, -.08), (.058 * s, -.03), (.05 * s, .015), (.028 * s, .03), (.034 * s, .05)], [0x9a5a34, T, 0x9a5a34, 0x7a4028], 7, (H[0], H[1], H[2] + .05), cap=LED2); k.ball(0xffb04a, (H[0], H[1] + .066 * s, H[2] + .05), (.022, .036, .022), 0, m='g')
# ---------- Ponys ----------
def pony(k, c=0x8a5a36, mane=0xe0cfa4, saum=GO, zeug=LED2, lang=False, zott=None, scheiben=3, **kw):
    """Stämmiges Pony mit voller Mähne und Behang, kurze Satteldecke mit Goldborte, Scheiben am Brustriemen"""
    pferd(k, c, mane, **{**dict(maehne='voll', dick=1.09, zottel=zott), **kw})
    if lang: decke(k, LANG, .27, T, saum); brust(k, T, .27)
    else: decke(k, [(-.2, .124), (.14, .134)], .3, T, saum)
    zaum(k, zeug, GO2); lang or gurt(k, zeug); lang or [perle(k, GO2, p, .019) for p in ((0, .415, .333), (-.1, .425, .275), (.1, .425, .275))[:scheiben]]; return SY
bn = lambda c, s=LED2, w=1., wd=CR: lambda k: hose(k, c, s, w, wd)              # Hose mit Wadenwickeln
st = lambda c, s=LED2, cuff=None: lambda k: bootlegs(k, c, s, cuff)
AS = lambda c=T, z=GO, w=1., f=None, haut=None: a_(c, f, w, z and stulpe(z, 1.1, .62, .8), haut)
KA = lambda w=1.05, haut=None: a_(EIS, None, w, lambda k, s, E, H: stulpe(T, 1.14, .05, .7)(k, s, E, H), haut)      # Kettenärmel bis zum Ellbogen
V58 = Volk(58, H58,
    bein={'*': bn(NAT), 'worker': bn(NAT, LED, 1.02, NAT), 'worker_1': bn(KRA, LED, 1., CR), 'spear': bn(MOO), 'spear_1': bn(WAID), 'sword': bn(KRA), 'sword_1': st(EIS2, LED2, GO), 'archer': bn(MOO, LED, 1., NAT), 'archer_1': bn(NAT, LED2, 1., KRA), 'xbow': bn(LED), 'healer': lambda k: hose(k, CR, LED), 'banner': bn(CR, LED2, 1., GRA), 'gunner': bn(WAID), 'musk': bn(NAT, LED2, 1., GRA), 'skirm': bn(MOO, LED, 1., NAT), 'gren': bn(LED2, LED2, 1.05, LED), 'keg': bn(NAT, LED, 1.05, LED)},
    arm={'*': AS(), 'worker': a_(NAT, None, 1.02, stulpe(T, 1.12, .3, .45)), 'worker_1': a_(T, None, 1., stulpe(CR, 1.1, .5, .7), HC58), 'spear': AS(haut=HB58), 'spear_1': KA(1.02), 'sword': AS(T, GRA), 'sword_1': KA(1.05, HB58), 'archer': AS(T, CR, 1., None, HD58), 'archer_1': AS(T, GO), 'xbow': AS(T, LED, 1.03), 'healer': a_(CR, None, 1.1, stulpe(T, 1.12, .55, .75), HC58), 'banner': AS(T, GO, 1.02, None, HB58), 'knight': KA(1.05), 'rider': AS(T, GO, 1., None, HD58), 'rider_1': KA(1.03),
         'gunner': AS(T, LED, 1.02), 'musk': AS(T, GRA), 'skirm': AS(MOO, CR, 1., None, HD58), 'gren': a_(T, None, 1.08, stulpe(LED2, 1.1, .3, .7), HB58), 'keg': a_(HB58, None, 1.08, stulpe(LED, 1.1), HB58), 'drag': AS(T, GO)},
    rumpf={'*': lambda k: kittel(k), 'worker': lambda k: (kittel(k, T, NAT, 1., LED2, False, None, True, False, LED), schuerze(k, LED, .11, .14, .1, .11)), 'worker_1': lambda k: (torso(k, T, 't', KRA, 'v', GO, .98, True), schuerze(k, CR, .12, .16, .07, .135), [perle(k, GO2, (q * .055, .385, .068), .021) for q in (1, -1)], fl(k, [(-.055, .375, .088), (0, .345, .096), (.055, .375, .088), (0, .357, .096)], WAU)), 'scout': lambda k: kittel(k, T, CR, .97, LED), 'spear': lambda k: kittel(k, T, CR, 1.02), 'spear_1': lambda k: kette(k, 1.02, lang=False), 'sword': lambda k: kittel(k, T, GO, 1.02, GRA2), 'sword_1': lambda k: kette(k, 1.05),
           'archer': lambda k: kittel(k, T, NAT, .98, LED), 'archer_1': lambda k: kittel(k, T, GO, 1.01, GRA2, True), 'xbow': lambda k: (kittel(k, T, None, 1.03, LED2), lat(k, [(.108, .235), (.112, .31), (.108, .38), (.06, .42)], [LED, tint(LED, 1.12), LED], 8, ph=PI / 8, s=(1, 1, .86), cap=False), kiste(k, GO, (0, .3, .096), (.03, .03, .012), ohne=(0, 3))), 'healer': lambda k: (torso(k, CR, 'v', CR, 'v', T, 1., True), lat(k, [(.157, .046), (.149, .08)], T, 8, s=(1, 1, .82), cap=False, m='t'), kiste(k, T, (0, .075, .118), (.07, .13, .012), (-.2, 0, 0), 't')), 'banner': lambda k: kittel(k, T, GO, 1.04, GRA2, True), 'knight': lambda k: kette(k, 1.05, lang=False), 'rider': lambda k: kittel(k, T, GO, 1., GRA2), 'rider_1': lambda k: kette(k, 1.03, lang=False),
           'gunner': lambda k: (kittel(k, T, GO, 1.03, LED2), strap(k, 1, LED, .028, f=1.06), tasche(k, LED, -1)), 'musk': lambda k: (kittel(k, T, GO, 1.02, GRA2), strap(k, 1, CR, .024, f=1.06), kiste(k, LED2, (.1, .15, -.05), (.06, .07, .08))), 'skirm': lambda k: (kittel(k, T, NAT, 1., LED), strap(k, -1, LED, .026, f=1.05)), 'gren': lambda k: (kittel(k, T, GO, 1.06, LED2, False, None, False), schuerze(k, LED, .15, .29, .09, .115), strap(k, 1, LED2, .024, f=1.1)), 'drag': lambda k: (kittel(k, T, GO, 1.02, GRA2), strap(k, 1, CR, .024, f=1.06)), 'keg': lambda k: (kittel(k, T, NAT, 1.06, LED2, False, None, False), schuerze(k, LED, .14, .16, .1, .12))},
    kopf={'*': lambda k: filzkappe(k), 'worker': lambda k: strohhut(k), 'worker_1': lambda k: schleier(k), 'scout': lambda k: filzkappe(k, WAID, HC58, ROT, 0, T), 'spear': lambda k: filzkappe(k, T, HB58, BRA, 1), 'spear_1': lambda k: spangen(k, EIS, GO, H58, BLO, 1, brille=False), 'sword': lambda k: spangen(k, EIS2, GO, H58, ROT, 1, .69, False, False), 'sword_1': lambda k: spangen(k, EIS, GO, HB58, BRA, 1), 'archer': lambda k: filzkappe(k, MOO, HD58, SCHW, 1, T), 'archer_1': lambda k: filzkappe(k, T, H58, ROT, 1, GO, .67), 'xbow': lambda k: spangen(k, LED, EIS, H58, BRA, 2, .67, False, False),
          'healer': lambda k: schleier(k, T, HC58, BLO), 'banner': lambda k: (kopf58(k, HB58, BLO, 1), lat(k, [(.103, .565), (.103, .59)], GO, 8, (0, 0, -.008), PI / 8, cap=False), perle(k, GRA, (0, .578, .1), .018), k.ball(BLO, (0, .57, -.012), (.094, .066, .09), 1, 0, (0, 0, 0))), 'knight': lambda k: spangen(k, STA, GO, H58, BLO, 1, .71, True, True, T), 'rider': lambda k: spangen(k, EIS2, GO, HD58, SCHW, 1, .69, False, False), 'rider_1': lambda k: spangen(k, EIS, GO, H58, ROT, 1, .7, True),
          'gunner': lambda k: filzkappe(k, KRA, HB58, SCHW, 2, T), 'musk': lambda k: filzkappe(k, T, H58, BLO, 1, GO, .665), 'skirm': lambda k: strohhut(k, HD58, SCHW, 1, .15, 0x8a7a4a, T), 'gren': lambda k: spangen(k, EIS2, LED, HB58, ROT, 2, .67, False, False), 'drag': lambda k: filzkappe(k, WAID, H58, BRA, 1, T), 'keg': lambda k: filzkappe(k, LED, HB58, GRAU, 2, T, .64, False)},
    ruecken={'*': lambda k: None, 'worker': lambda k: korblast(k), 'spear': lambda k: None, 'spear_1': lambda k: umhang(k, T, .27, .12, None, False), 'sword': lambda k: (umhang(k, T, .29, .125, CR), sax(k)), 'sword_1': lambda k: sax(k), 'archer': lambda k: koecher(k, 3), 'archer_1': lambda k: koecher(k, 4), 'banner': lambda k: umhang(k, GRA, .3, .13, GO), 'knight': lambda k: umhang(k, T, .215, .115, GO, False), 'rider': lambda k: umhang(k, T, .215, .115, GO, False), 'rider_1': lambda k: umhang(k, T, .215, .115, GO, False), 'scout': lambda k: umhang(k, T, .215, .112, CR), 'healer': lambda k: None, 'musk': lambda k: rolle(k, GRA), 'skirm': lambda k: rolle(k, T), 'gunner': lambda k: sax(k, 1), 'xbow': lambda k: koecher(k, 3, LED2)},
    schild={'*': lambda k, p, ry: rs(k, p, ry), 'spear': lambda k, p, ry: rs(k, p, -.35, .135, (T, T, T, CR, CR, CR), HO), 'spear_1': lambda k, p, ry: rs(k, p, -.35, .145, (T,) * 3 + (GO2,) * 3), 'sword': lambda k, p, ry: rs(k, p, -.35, .135, (T,) * 3 + (GRA,) * 3), 'sword_1': lambda k, p, ry: tropfen(k, (p[0], p[1] + .02, p[2] + .01), -.35, .13), 'rider': lambda k, p, ry: rs(k, p, ry, .125, (T,) * 3 + (CR,) * 3, HO), 'rider_1': lambda k, p, ry: rs(k, p, ry, .13, (T,) * 3 + (GRA,) * 3), 'knight': lambda k, p, ry: tropfen(k, p, ry, .12)},
    speer={'*': speer58, 'spear_1': lambda k, H: speer58(k, H, 1.12, 1.2), 'rider': lambda k, H: lanze58(k, H, 1.1), 'rider_1': lambda k, H: lanze58(k, H, 1.28, -.38, T, 1.15)}, klinge={'*': lambda k, H: schwert58(k, H, .36), 'sword_1': lambda k, H: schwert58(k, H, .44)}, lanze=lambda k, H: lanze58(k, H, 1.45, -.48, T, 1.3),
    bogen={'*': dict(L=.31, wood=0xa8743c), 'archer_1': dict(L=.37, wood=0xb8803c, tip=GO2)}, armbrust=xbow, signal=horn58, stab=stab58, linke={'healer': heilkorb, '*': lambda k, H: None}, fahne=banner58, bombe=feuer58,
    gewehr={'gunner': dict(L=.52, r=.021, lunte=True, stock=HO, metal=0x8a7a58), 'musk': dict(L=.72, r=.015, lunte=True, stock=0x7a4a28), 'skirm': dict(L=.84, r=.0125, stock=0x6a4426), 'drag': dict(L=.44, r=.016, stock=0x7a4a28)},
    fass=lambda k: (lat(k, [(.088, 0), (.122, .07), (.122, .15), (.088, .225)], [HO, T, HO], 9, cap=LED2), [lat(k, [(.125, y), (.125, y + .016)], EIS2, 9, cap=False) for y in (.055, .15)], funke(k, LUNTE)),
    ross={'*': pony, 'scout': lambda k: pony(k, 0xc8985c, 0xf0e4c8, CR, LED, blesse=CR), 'rider': lambda k: pony(k, 0x8a5a36, 0xe0cfa4, GO, zott=0xe0cfa4), 'rider_1': lambda k: pony(k, 0xcfc6b8, 0x8a8074, GO, GRA2), 'knight': lambda k: pony(k, 0x4a342a, 0xc8a468, GO, GRA2, True), 'drag': lambda k: pony(k, 0x6e4a34, 0x2a1d16, CR, LED2, sock=CR)},
    sitz={'*': (NAT, LED2), 'scout': (MOO, LED), 'rider': (KRA, LED2), 'rider_1': (WAID, LED2), 'knight': (EIS2, LED2), 'drag': (WAID, LED2)})
G58 = globals()
# ====================================================================== eigene Einheit: Huscarl
def u_f58(k):
    """Huscarl zu Fuß: Kettenhemd bis zum Knie, Brillenhelm, kurzer Umhang, lange Dänenaxt in beiden Händen, kein Schild"""
    bn(KRA, LED2, 1.06, CR)(k); kette(k, 1.08); spangen(k, STA, GO, H58, BLO, 1, .715); umhang(k, T, .25, .125, GO, True); sax(k); [k.ball(EIS, (s * SX * 1.06, .41, 0), (.062, .046, .068), 0, 0, (0, 0, 0)) for s in (1, -1)]
    a, b = (.012, -.075, .13), (.1, -.235, .118)                          # Fäuste, jeweils ab der eigenen Schulter
    def aermel(k, s, E, H): arm(k, s, T, 't', H58, E=E, H=H, w=1.1); stulpe(GO, 1.14, .55, .7)(k, s, E, H)
    def R(k): aermel(k, 1, (.045, -.095, .03), a); B = (b[0] - 2 * SX * 1.08, b[1], b[2]); daenenaxt(k, a, B)
    arms(k, R, lambda k: aermel(k, -1, (-.02, -.125, .04), b), w=1.08)
def g58(k):
    """Leibgardist: Spangenhelm in Gold mit Eberkamm und Rosshaar in Spielerfarbe"""
    spangen(k, GO, GRA, HC58, BLO, 1, .69, True, False); eberkamm(k, .685, 1.05); schlauch(k, T, [(0, .69, -.075), (0, .69, -.13), (0, .55, -.17), (0, .4, -.15)], [.02, .036, .036, .006], 5, 't')
SPAET = copy.copy(V58); SPAET.rumpf = {**V58.rumpf, 'knight': lambda k: kittel(k, T, GO, 1.03, LED2), 'sword_1': lambda k: kette(k, 1.05)}
ALL = {n: U(sparsam(figur(V58, r), G58)) for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f58{'_1' if r.endswith('_1') else ''}"]} | {'u_f58': U(sparsam(u_f58, G58))} | spaete(SPAET, g58, EIS, LED2, G58)
