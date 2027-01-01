# Trachten des Volkes 62 Waräger der Rus, siehe tracht.py: lange Mäntel mit Pelzsaum und waagrechten Tressen über der Brust (wie aus den Gräbern an den Flusswegen), weite Pluderhosen in hohen Stiefeln, Pelzmützen mit Stoffspitze,
# Kegelhelme mit hoher Spitze und Kettenvorhang rings um Gesicht und Nacken, Lamellen über Kettenhemden, Mandelschilde mit weißem Bären, Rundschilde mit hellem Ring, bärtige Äxte, Streitkolben, Seilrollen, zottige Waldpferde.
# Schmuck in Bernstein. Bewusst anders als Nordmänner, Frostgard, Russen, Kosaken (keine Haarlocke, keine Fellmützen mit Zipfel) und Angelsachsen (Spangenhelme). Zeichen: Bär; keine Runen, keine Sonnenräder.
from tracht import *
import tracht as TR, copy
from neuvolk import spaete, sparsam
from schlank import ringe_s as ringe, schlauch, stange, kiste, perle, rohr
import spaet as SP
H62, HB62, HC62, HD62 = 0xe8b890, 0xcf9a6a, 0xf2cbaa, 0x8f5e3e                # Hauttöne
BLO, ROT, BRA, GRAU, SCHW = 0xd6ab5c, 0xa85a2c, 0x5e4028, 0xb4aea4, 0x2e231c
WS, BE, BE2, RT, RT2 = 0xf7f0e0, 0xeba02e, 0xf8c766, 0x8c2f2c, 0x661f20
PE, PE2, PE3, PE4 = 0x6b4730, 0xefe8dc, 0xb8622e, 0x3a2a22                    # Zobel, Hermelin, Fuchs, Marder
LN, WD, MO, GB, BL = 0xd9ccb0, 0x46605a, 0x647a44, 0xb98f44, 0x4a5f7a        # Leinen, Waldgrün, Moos, Birkengelb, Rauchblau
LED, LED2, HO, EIS, EIS2, STA, BRO, SEIL, SEIL2, HEL = 0x84583a, 0x40302a, 0x9c7850, 0x8f99a2, 0x6a747d, 0xdbe2e8, 0xb8803c, 0xdcc592, 0xb89c66, 0xb4bfc8
def fl(k, P, c, m=None): two(k, P, [tuple(range(len(P)))], c, m or mt(c))
BAER = [(1.02, .02), (.98, .16), (.84, .24), (.74, .4), (.7, .52), (.58, .52), (.55, .43), (.3, .52), (-.3, .5), (-.66, .42), (-.88, .2), (-.94, -.1), (-.9, -.6), (-.6, -.6), (-.6, -.46), (-.46, -.14), (-.3, -.3), (-.38, -.6), (-.1, -.6), (-.06, -.2), (.22, -.18), (.28, -.6), (.54, -.6), (.54, -.46), (.5, -.12), (.66, -.3), (.62, -.6), (.88, -.6), (.88, -.44), (.8, -.1), (.86, -.02)]
def baer62(k, s=.1, c=WS, z=.006, beid=False): P = [(x * s, y * s, z) for x, y in BAER]; f = tuple(range(len(P))); k.add(P, [f, f[::-1]] if beid else [f], c, mt(c), jit=.02)
# ---------- Rumpf ----------
def mantel(k, c=T, pelz=PE, w=1., gurt=LED2, lang=True, tr=WS, n=3, unter=None):
    """Langer Mantel, vorn überschlagen: Pelzsaum, Pelzstreifen an der Vorderkante, waagrechte Tressen mit Bernsteinknöpfen"""
    torso(k, c, mt(c), unter or c, mt(unter or c), gurt, w, lang); y0, r = (.05, .15) if lang else (.115, .128)
    pelz and lat(k, [(r * w * 1.08, y0 - .006), (r * w * 1.05, y0 + .036)], pelz, 8, s=(1, 1, .82), cap=False, m=mt(pelz), jit=.08)
    pelz and k.add([(.012, y0 + .03, r * w * .8), (.05, y0 + .03, r * w * .775), (.034, .215, .083 * w), (.004, .215, .086 * w)], [(0, 1, 2, 3)], pelz, mt(pelz), jit=.05)
    for i in range(n): y = .285 + i * .044; b = .05 + i * .006; z = .0835 * w - i * .003; fl(k, [(-b, y, z - .004), (0, y - .006, z + .004), (b, y, z - .004), (b, y + .018, z - .005), (0, y + .012, z + .003), (-b, y + .018, z - .005)], tr); i % 2 == 0 and perle(k, BE, (0, y + .004, z + .01), .012)
    kiste(k, BE, (0, .222, .078 * w), (.034, .034, .014), ohne=(0, 3))
def pelzkragen(k, c=PE, r=.128): lat(k, [(r, .372), (r * .98, .415), (.066, .45)], c, 8, s=(1, 1, .86), cap=False, m=mt(c), jit=.12)
def kettenh(k, w=1.05, lamellen=0xc9d2d9, rock=T, saum=RT, lang=True, kette=EIS):
    """Lamellenpanzer über Kettenhemd über langem Mantel in Spielerfarbe"""
    torso(k, kette, 'v', rock, mt(rock), LED2, w, lang); y0, r = (.05, .15) if lang else (.115, .128)
    lat(k, [(r * w * 1.05, y0 - .004), (r * w * 1.01, y0 + .028)], saum, 8, s=(1, 1, .82), cap=False, m=mt(saum), jit=.03); a = .115 if lang else .14; lat(k, [(.128 * w if lang else .127 * w, a), (.107 * w, .225)], tint(kette, .84), 8, s=(1, 1, .84), cap=False, jit=.08)
    if lamellen: [lat(k, [((.112 + .001 * i) * w, .236 + i * .05), ((.105 + .001 * i) * w, .288 + i * .05)], (lamellen, tint(lamellen, .86))[i % 2], 10, s=(1, 1, .84), cap=False, jit=.1) for i in range(3)]; [kiste(k, LED2, (q * .055, .39, .0), (.03, .03, .17), ohne=()) for q in (1, -1)]
    kiste(k, BE, (0, .222, .084 * w), (.04, .036, .014), ohne=(0, 3))
def umhang(k, c=T, l=.3, w=.13, pelz=PE, z=-.066, saum=None):
    """Mantelumhang mit schwerem Pelzkragen"""
    P = [(x * w * b, .415 - l * q, z - .012 - o - .02 * (1 - abs(x))) for q, b, o in ((0, .95, 0), (.42, 1.1, .035), (.88, 1.26, .075), (1, 1.32, .086)) for x in (-1, -.5, 0, .5, 1)]; F = [(i * 5 + j, i * 5 + j + 1, i * 5 + j + 6, i * 5 + j + 5) for i in range(3) for j in range(4)]; two(k, P, F[:8], c, mt(c)); two(k, P, F[8:], saum or pelz or c, mt(saum or pelz or c)); pelz and pelzkragen(k, pelz, w * .98)
def koecher(k, n=4, c=LED): kiste(k, c, (.05, .16, -.13), (.085, .22, .055), (0, 0, -.3)); kiste(k, PE, (.098, .325, -.13), (.098, .035, .066), (0, 0, -.3)); [kiste(k, WS, (.082 + i * .021, .385, -.13), (.012, .055, .012), (0, 0, -.3)) for i in range(n)]
def pelzpack(k, C=(PE3, PE2, PE4)): [kiste(k, c, (0, .22 + i * .055, -.14), (.18 - i * .012, .052, .085)) for i, c in enumerate(C)]; [kiste(k, SEIL, (q * .05, .215, -.14), (.014, .172, .094)) for q in (1, -1)]
def honigfass(k): lat(k, [(.07, 0), (.084, .08), (.07, .16)], HO, 8, (0, .2, -.16), cap=BE); [lat(k, [(.082, y), (.082, y + .014)], LED2, 8, (0, .2, -.16), cap=False) for y in (.035, .11)]
def rolle(k, c=LN): stange(k, c, (-.105, .34, -.125), (.105, .34, -.125), .042, 6, m=mt(c), anfang=True, ende=True); [stange(k, LED2, (q * .055 - .008, .34, -.125), (q * .055 + .008, .34, -.125), .046, 6) for q in (1, -1)]
def wurfspeere(k): [(stange(k, HO, (.09 + i * .035, .1, -.115), (-.05 + i * .045, .6, -.12), .0095, 4), k.cone(STA, (-.05 + i * .045, .6, -.12), .02, .075, 4)) for i in range(3)]; kiste(k, T, (.045, .27, -.118), (.11, .05, .035), (0, 0, .28), 't')
def handbeil(k, s=-1): stange(k, HO, (s * .13, .1, -.04), (s * .125, .3, -.01), .011, 4, ende=True); fl(k, [(s * .126, .285, -.02), (s * .128, .3, -.01), (s * .134, .305, .05), (s * .137, .22, .065), (s * .133, .27, .03)], STA, 'v')
# ---------- Kopf ----------
def kopf62(k, haut=H62, haar=BLO, bart_=2, haare=True):
    """bart_: 0 glatt, 1 Schnurrbart, 2 Vollbart, 3 langer geflochtener Bart"""
    head(k, haut, haar, haar if bart_ >= 2 else None, hairs=False)
    if haare: k.ball(haar, (0, .512, -.03), (.09, .074, .068), 0, 0, (0, 0, 0))
    if bart_ == 1: fl(k, [(-.05, .46, .076), (-.026, .488, .088), (0, .496, .092), (.026, .488, .088), (.05, .46, .076), (0, .482, .091)], haar)
    if bart_ == 3: k.cone(haar, (0, .455, .062), .042, -.13, 5, (.2, 0, 0)); rohr(k, BE, (0, .355, .083), .019, .018, 5)
def pelzm(k, c=T, pelz=PE, haut=H62, haar=BRA, bart_=2, h=.68, haare=True):
    """Mütze: dicker Pelzrand, darüber Stoffspitze"""
    kopf62(k, haut, haar, bart_, haare); lat(k, [(.092, .535), (.112, .555), (.108, .595), (.088, .606)], pelz, 8, (0, 0, -.006), PI / 8, cap=False, m=mt(pelz), jit=.14); lat(k, [(.09, .6), (.066, .64), (0, h)], c, 8, (0, 0, -.008), PI / 8, m=mt(c)); perle(k, BE, (0, h, -.008), .014)
def kapuze(k, c=T, haut=HD62, haar=SCHW, bart_=2, pelz=None):
    """Gugel mit Schulterkragen"""
    kopf62(k, haut, haar, bart_, False); lat(k, [(.1, .56), (.088, .61), (.05, .645), (0, .655)], c, 8, (0, 0, -.012), PI / 8, m=mt(c)); nackentuch(k, c, .565, .17, .1, .135, .02, 6, .7); lat(k, [(.138, .345), (.075, .435)], c, 8, s=(1, 1, .88), cap=False, m=mt(c)); pelz and [fl(k, [(q * .05, .578, .09), (q * .086, .575, .066), (q * .112, .44, .078), (q * .084, .44, .104)], pelz) for q in (1, -1)]
def helm62(k, c=HEL, band=BE, haut=H62, haar=BLO, bart_=2, h=.78, vorhang=1, busch_=None, brille=False, kette=EIS2):
    """Hoher Kegelhelm. vorhang 0 ohne, 1 Kettengeflecht im Nacken, 2 Kettenvorhang rings um Gesicht und Nacken (nur die Augen frei)"""
    kopf62(k, haut, haar, 0 if vorhang == 2 else bart_, vorhang == 0); lat(k, [(.101, .548), (.094, .605), (.052, .672), (.017, .72), (0, h)], [c, tint(c, 1.1), c, band], 8, (0, 0, -.004), PI / 8); lat(k, [(.107, .54), (.105, .568)], band, 8, (0, 0, -.004), PI / 8, cap=False, m=mt(band)); fl(k, [(-.03, .568, .098), (.03, .568, .098), (0, .635, .078)], band)
    kiste(k, band if brille else c, (0, .492, .096), (.016, .062, .012), ohne=(3,))
    if brille: [fl(k, [(e * .006, .552, .1), (e * .072, .552, .074), (e * .078, .53, .066), (e * .05, .537, .087), (e * .012, .53, .1)], band) for e in (1, -1)]
    if vorhang == 1: nackentuch(k, kette, .548, .145, .1, .125, .012, 6, .95)
    if vorhang == 2:
        nackentuch(k, kette, .548, .16, .1, .134, .01, 6, .82); A = [-.95, -.48, 0, .48, .95]; R = lambda r, y, dz=0.: [(math.sin(a) * r, y, math.cos(a) * r + dz) for a in A]; two(k, R(.1, .508) + R(.112, .45, .004) + R(.128, .4 - .012, -.006), [(i, i + 1, i + 6, i + 5) for i in (0, 1, 2, 3, 5, 6, 7, 8)], kette); two(k, R(.1035, .513) + R(.1045, .5), [(i, i + 1, i + 6, i + 5) for i in range(4)], band)
    if busch_: k.cone(busch_, (0, h - .015, -.004), .012, .05, 4); two(k, [(0, h + .02, -.004), (0, h - .02, -.004), (0, h - .045, -.13), (0, h - .0, -.15), (0, h + .015, -.08)], [(0, 1, 2, 3, 4)], busch_, mt(busch_))
def tuchfrau(k, c=WS, haut=HC62, haar=BLO, band=T):
    """Kopftuch der Frauen mit Stirnband, Zopf und Schläfenringen aus Bernstein"""
    head(k, haut, haar, hairs=False); fl(k, [(-.07, .55, .07), (0, .57, .084), (.07, .55, .07), (.06, .597, .052), (0, .61, .06), (-.06, .597, .052)], haar); lat(k, [(.102, .55), (.08, .612), (0, .632)], c, 8, (0, 0, -.014), PI / 8, m=mt(c)); lat(k, [(.105, .568), (.1, .594)], band, 8, (0, 0, -.012), PI / 8, cap=False, m=mt(band)); nackentuch(k, c, .55, .16, .1, .118, .03, 5, 1.15); [perle(k, BE, (q * .094, y, .035), .018) for q in (1, -1) for y in (.51, .475)]; schlauch(k, haar, [(.07, .47, .05), (.075, .38, .088), (.06, .27, .108)], [.024, .024, .012], 5, ende=True)
def stirnband(k, haut=HB62, haar=BLO, bart_=1, c=T):
    """Bloßer Kopf mit Stirnband, Haar im Nacken gebunden"""
    kopf62(k, haut, haar, bart_, False); k.ball(haar, (0, .56, -.014), (.092, .062, .088), 1, 0, (0, 0, 0)); lat(k, [(.096, .552), (.096, .58)], c, 8, (0, 0, -.004), PI / 8, cap=False, m=mt(c)); stange(k, haar, (0, .53, -.085), (0, .4, -.115), .028, 5, .4, ende=True); [fl(k, [(q * .008, .57, -.095), (q * .05, .5, -.125), (q * .026, .47, -.122)], c) for q in (1, -1)]
# ---------- Schilde und Waffen ----------
def vor(p, ry, d=.03): return (p[0] + math.sin(ry) * d, p[1], p[2] + math.cos(ry) * d)      # Schild der Reiter etwas vor die Faust
def rs62(k, p, ry, r=.135, c=T, c2=WS, rand=LED2, s=1., n=10):
    """Rundschild: Spielerfarbe, helles Mittelfeld, Eisenbuckel"""
    g = lambda q, z: [(-math.sin(i / n * TAU) * r * q, math.cos(i / n * TAU) * r * q, z) for i in range(n)]
    with k.at(p, ry): k.add(g(1.08, -.014) + g(1, .002) + g(.56, .014), [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], rand, mt(rand), jit=.03); k.add(g(1, .002) + g(.56, .014), [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], c, mt(c), jit=.02); k.add(g(.56, .014), [tuple(range(n))], c2, mt(c2), jit=.02); k.add(g(1.08, -.014), [tuple(range(n))[::-1]], T, 't', jit=.02); k.cone(EIS, (0, 0, .012), r * .3, .034, 6, (PI / 2, 0, 0))
MAND = [(-.5, .86), (-.86, .6), (-1, .2), (-.9, -.35), (-.5, -1.05), (0, -1.6), (.5, -1.05), (.9, -.35), (1, .2), (.86, .6), (.5, .86), (0, .96)]
def mandel(k, p, ry, w=.115, rand=WS, bild=True):
    """Mandelschild mit weißem Bären"""
    form(k, p, ry, [(x * w, y * w * 1.1) for x, y in MAND], T, rand, 1.09, .024, T)
    with k.at(p, ry): baer62(k, w * .62, WS, .031) if bild else perle(k, BE2, (0, 0, .02), .03)
def speer62(k, H, L=1.02, s=1., fell=None):
    """Speer mit langem, schmalem Blatt; fell = Pelzquaste unter der Spitze"""
    b, a = schaft(k, H, L, -.26, HO, .0135); klinge_(k, b, a, [(-.012, -.05), (-.03 * s, .05 * s), (-.018 * s, .16 * s), (0, .25 * s), (.018 * s, .16 * s), (.03 * s, .05 * s), (.012, -.05)], STA, .014); stange(k, fell or T, (b[0], b[1] - .12, b[2] - .012), (b[0], b[1] - .05, b[2] - .005), .028 if fell else .021, 5, .6, m=mt(fell or T))
def schwert62(k, H, L=.38, g=BE): swordw(k, H, L, .042, STA, g, .5)
BART_ = [(-.022, -.026), (.05, -.03), (.085, -.075), (.09, -.15), (.135, -.13), (.158, -.06), (.158, .015), (.14, .075), (.09, .05), (.045, .032), (-.022, .03)]      # Blatt mit nach unten gezogenem Bart, (nach vorn, hoch)
def blatt(k, s=1., gold=True, w=.02):
    """Bärtiges Axtblatt um den Stiel, Schneide nach +z"""
    plate(k, [(p * s, q * s) for p, q in BART_], w, STA); gold and [fl(k, [(e * (w / 2 + .002), q * s, p * s) for p, q in ((.05, -.012), (.1, -.06), (.125, -.04), (.122, .03), (.09, .024))], BE) for e in (1, -1)]; stange(k, EIS2, (0, -.04 * s, 0), (0, .045 * s, 0), .021, 6, anfang=True, ende=True)
def bartaxt(k, a, b, L=.86, unten=.12, s=1.3):
    """Bartaxt an halblangem Stiel durch beide Fäuste a (oben) und b (unten)"""
    A, B = V3(a), V3(b); d = (A - B).normalized(); u = B - d * unten; o = u + d * L; stange(k, HO, u, o, .016, 6, anfang=True, ende=True); x = V3((0, 0, 1)); y = d; z = x.cross(y).normalized(); x = y.cross(z).normalized(); M = Matrix((z, y, x)).transposed().to_4x4(); k.st.append(k.st[-1] @ Matrix.Translation(o - d * .05) @ M); blatt(k, s); k.st.pop(); q = u + d * (L * .6); stange(k, T, q, q + d * .07, .022, 6, m='t', anfang=True, ende=True)
def handaxt(k, H, L=.3, s=.95, ang=.45):
    with k.at(H, 0, 1, ang): stange(k, HO, (0, -.12, 0), (0, L + .03, 0), .014, 5, anfang=True, ende=True); stange(k, T, (0, .03, 0), (0, .08, 0), .019, 5, m='t'); k.st.append(k.st[-1] @ Matrix.Translation((0, L, 0))); blatt(k, s); k.st.pop()
def kolben(k, H, L=.42, r=.062):
    """Streitkolben: Eisenkopf mit sechs Schlagblättern, Bernsteinknauf"""
    with k.at(H, 0, 1, .42):
        stange(k, HO, (0, -.12, 0), (0, L, 0), .0165, 6, anfang=True); stange(k, T, (0, .05, 0), (0, .12, 0), .022, 6, m='t', anfang=True, ende=True); lat(k, [(.02, L - .05), (r * .72, L), (r * .72, L + .06), (.02, L + .11)], [BE, EIS, BE], 6, cap=BE)
        for i in range(6): a = i / 6 * TAU; n_ = (math.sin(a), math.cos(a)); fl(k, [(n_[0] * q, y, n_[1] * q) for q, y in ((.03, L - .035), (r * 1.45, L + .012), (r * 1.45, L + .05), (.03, L + .1))], STA, 'v')
def horn62(k, H): schlauch(k, [BE, WS, WS, BE], [(H[0], H[1], H[2] - .02), (H[0] - .01, H[1] + .03, H[2] + .05), (H[0] - .015, H[1] + .07, H[2] + .12), (H[0] - .01, H[1] + .16, H[2] + .16), (H[0] - .005, H[1] + .2, H[2] + .155)], [.012, .018, .03, .044, .048], 6, ende=True)
def lanze62(k, H, L=1.15, low=-.3, wimpel=T, s=1.):
    b, a = schaft(k, H, L, low, HO, .013); klinge_(k, b, a, [(-.012, -.05), (-.028 * s, .06 * s), (0, .22 * s), (.028 * s, .06 * s), (.012, -.05)], STA, .013); x, y, z = b; wimpel and (fl(k, [(x, y - .05, z - .005), (x, y - .2, z - .02), (x - .03, y - .15, z - .25)], T, 't'))
def stab62(k, H):
    """Heilerstab: Birkenstab mit Kräuterbund und Licht"""
    x, y, z = stab_(k, H, .66, c=0xe8e2d4); [stange(k, LED2, (x, y - .2 - i * .12, z), (x, y - .185 - i * .12, z), .0165, 5) for i in range(3)]; lat(k, [(.02, 0), (.045, .03), (.02, .06)], BE, 6, (x, y - .02, z), cap=False); licht(k, (x, y + .07, z), .054); [fl(k, [(x + q * .012, y - .05, z + .012), (x + q * .04, y - .05, z + .012), (x + q * .062, y - .21, z + .0), (x + q * .02, y - .2, z + .0)], c, mt(c)) for q, c in ((1, MO), (-1, 0x8e6bd8))]
def honigtopf(k, H): lat(k, [(.036, -.1), (.056, -.06), (.05, -.015), (.036, .0)], [0xc07a34, BE, WS], 7, (H[0], H[1] - .01, H[2] + .03), cap=BE2)
def banner62(k, H):
    """Bärenbanner: weißer Bär auf Spielerfarbe, Pelzquasten, Rabe auf der Stange"""
    x, y, z = mast_(k, H, 1.2, c=HO, knauf=None); k.st.append(k.st[-1] @ Matrix.Translation((x, y + .04, z)) @ Matrix.Rotation(.35, 4, 'Y')); R = [(1.0, .32), (.62, .56), (.3, .46), (.2, .18), (-1.05, .6), (-.8, -.1), (-.2, -.26), (.4, -.1), (.66, .28)]; plate(k, [(a * .11, b * .11) for a, b in R], .02, 0x2b2320); k.st.pop()
    stange(k, HO, (x - .2, y - .08, z + .02), (x + .2, y - .08, z + .02), .012, 4, anfang=True, ende=True); tuch(k, x, y - .08, z, .37, .4, 'spitz', T, lambda k: baer62(k, .125, WS, -.004), WS)
def pech(k, H, s=1.): lat(k, [(.022 * s, -.08), (.056 * s, -.03), (.05 * s, .012), (.036 * s, .026)], [0xe8e2d4, T, 0xe8e2d4], 7, (H[0], H[1], H[2] + .05), cap=0x2a201a); k.ball(0xffb04a, (H[0], H[1] + .062 * s, H[2] + .05), (.022, .036, .022), 0, m='g')
# ---------- Waldpferde ----------
def waldpferd(k, c=0x7a5236, mane=0x3a281e, saum=WS, zeug=LED2, lang=False, zott=None, pelz=PE, dick=1.1, **kw):
    """Zottiges Waldpferd: Behang, volle Mähne, Stirnschopf, Pelz unter dem Sattel, Bernstein am Brustriemen"""
    pferd(k, c, mane, **{**dict(maehne='voll', dick=dick, zottel=zott or tint(c, .8)), **kw}); k.cone(mane, (0, .79, .36), .035, -.1, 4, (-.95, 0, 0)); two(k, [(-.075, .7, .24), (-.02, .8, .32), (-.02, .6, .2), (-.088, .56, .2)], [(0, 1, 2, 3)], mane)
    if lang: decke(k, LANG, .27, T, saum); brust(k, T, .27)
    else: decke(k, [(-.215, .124), (.155, .134)], .33, T, saum, pelz)
    zaum(k, zeug, BE); lang or gurt(k, zeug); lang or [perle(k, BE, p, .019) for p in ((0, .415, .333), (-.1, .425, .275), (.1, .425, .275))]; return SY
def bn(c, s=LED2, w=1.12, wd=None): return lambda k: hose(k, c, s, w, wd or s)              # Pluderhose in hohen Stiefeln
st = lambda c, s=LED2, cuff=None: lambda k: bootlegs(k, c, s, cuff)
AS = lambda c=T, z=PE, w=1.02, f=None, haut=None: a_(c, f, w, z and stulpe(z, 1.14, .68, .86), haut)
KA = lambda w=1.05, haut=None, z=BE: a_(EIS, None, w, lambda k, s, E, H: (stulpe(T, 1.14, .05, .5)(k, s, E, H), stulpe(z, 1.12, .55, .8)(k, s, E, H)), haut)
V62 = Volk(62, H62,
    bein={'*': bn(LN), 'worker': bn(LN, LED), 'worker_1': bn(RT, LED, 1., WS), 'spear': bn(BL), 'spear_1': bn(RT), 'sword': bn(GB), 'sword_1': bn(RT, LED2), 'archer': bn(MO, LED), 'archer_1': bn(LN, LED), 'xbow': bn(RT), 'healer': lambda k: hose(k, WS, LED), 'banner': bn(GB, RT2), 'gunner': bn(BL), 'musk': bn(LN), 'skirm': bn(WD, LED), 'gren': bn(LED, LED2, 1.12), 'keg': bn(LN, LED, 1.15)},
    arm={'*': AS(), 'worker': a_(LN, None, 1.04, stulpe(T, 1.14, .3, .5)), 'worker_1': a_(WS, None, 1.04, stulpe(RT, 1.14, .6, .8), HC62), 'spear': AS(T, WS, 1.02, None, HB62), 'spear_1': KA(1.03), 'sword': AS(T, RT, 1.03), 'sword_1': KA(1.05, HB62), 'archer': AS(T, LED, 1., None, HD62), 'archer_1': AS(T, PE3), 'xbow': AS(T, LED, 1.03, None, HB62), 'healer': a_(WS, None, 1.08, stulpe(T, 1.12, .55, .78), HC62), 'banner': AS(T, PE4, 1.04), 'knight': KA(1.05), 'rider': AS(T, PE, 1.02, None, HD62), 'rider_1': KA(1.03),
         'gunner': AS(T, LED, 1.03, None, HB62), 'musk': AS(T, WS), 'skirm': AS(T, PE3, 1., None, HD62), 'gren': a_(T, None, 1.08, stulpe(LED2, 1.14, .3, .75), HB62), 'keg': a_(LN, None, 1.08, stulpe(LED, 1.12, .3, .7)), 'drag': AS(T, PE)},
    rumpf={'*': lambda k: mantel(k), 'worker': lambda k: (mantel(k, T, WS, 1., LED2, False, WS, 2), schuerze(k, LED, .11, .1, .1, .115)), 'worker_1': lambda k: (torso(k, T, 't', T, 't', RT, .98, True), lat(k, [(.158, .046), (.15, .09)], WS, 8, s=(1, 1, .82), cap=False), schuerze(k, RT, .1, .15, .06, .128), [perle(k, c, (q * .035, .395 - abs(q) * .0, .082), .017) for q, c in ((-1.5, BE), (-.5, BE2), (.5, BE), (1.5, BE2))]), 'scout': lambda k: mantel(k, T, PE3, .97, LED, False), 'spear': lambda k: mantel(k, T, WS, 1.02, LED2, False), 'spear_1': lambda k: kettenh(k, 1.02), 'sword': lambda k: mantel(k, T, PE, 1.03, RT2, True, BE2), 'sword_1': lambda k: kettenh(k, 1.05, 0xc9d2d9, T, WS),
           'archer': lambda k: mantel(k, T, PE3, .98, LED, False), 'archer_1': lambda k: mantel(k, T, PE3, 1.01, RT2, True, BE2), 'xbow': lambda k: (mantel(k, T, None, 1.02, LED2, False, WS, 0), lat(k, [(.112, .236), (.114, .31), (.106, .39)], [LED, tint(LED, 1.14)], 8, ph=PI / 8, s=(1, 1, .86), cap=False), [kiste(k, BE, (0, y, .097), (.05, .014, .012), ohne=(0, 3)) for y in (.27, .34)]), 'healer': lambda k: (torso(k, WS, 'v', WS, 'v', T, 1., True), lat(k, [(.157, .046), (.149, .085)], T, 8, s=(1, 1, .82), cap=False, m='t'), kiste(k, T, (0, .075, .118), (.075, .13, .012), (-.2, 0, 0), 't')), 'banner': lambda k: mantel(k, T, PE, 1.04, RT2, True, BE2), 'knight': lambda k: kettenh(k, 1.05, 0xc9d2d9, T, WS, False), 'rider': lambda k: mantel(k, T, PE, 1., LED2, False), 'rider_1': lambda k: kettenh(k, 1.03, 0xc9d2d9, T, RT, False),
           'gunner': lambda k: (mantel(k, T, WS, 1.03, LED2, False, WS, 2), strap(k, 1, LED, .028, f=1.08), tasche(k, LED, -1)), 'musk': lambda k: (mantel(k, T, PE4, 1.02, RT2, True, WS, 2), strap(k, 1, RT, .024, f=1.08), kiste(k, LED2, (.1, .15, -.05), (.06, .07, .08))), 'skirm': lambda k: (mantel(k, T, PE3, 1., LED, False, WS, 2), strap(k, -1, LED, .026, f=1.08)), 'gren': lambda k: (mantel(k, T, None, 1.06, LED2, False, WS, 0), schuerze(k, LED, .15, .27, .09, .118), strap(k, 1, LED2, .024, f=1.12)), 'drag': lambda k: (mantel(k, T, PE, 1.02, RT2, False, WS, 2), strap(k, 1, WS, .024, f=1.08)), 'keg': lambda k: (mantel(k, T, PE, 1.06, LED2, False, WS, 0), schuerze(k, LED, .14, .14, .1, .125))},
    kopf={'*': lambda k: pelzm(k), 'worker': lambda k: pelzm(k, GB, PE, HB62, BLO, 2, .665), 'worker_1': lambda k: tuchfrau(k), 'scout': lambda k: kapuze(k, T, HC62, ROT, 0, PE3), 'spear': lambda k: pelzm(k, T, PE4, HB62, BLO, 2), 'spear_1': lambda k: helm62(k, HEL, BE, H62, ROT, 2, .77, 1), 'sword': lambda k: helm62(k, EIS, LED, H62, ROT, 3, .74, 0), 'sword_1': lambda k: helm62(k, HEL, BE, HB62, BLO, 2, .8, 2), 'archer': lambda k: kapuze(k, T, HD62, SCHW, 2), 'archer_1': lambda k: pelzm(k, T, PE3, H62, ROT, 1, .7), 'xbow': lambda k: helm62(k, EIS, LED, HB62, BRA, 1, .73, 1),
          'healer': lambda k: tuchfrau(k, T, HC62, ROT, WS), 'banner': lambda k: pelzm(k, GB, PE4, H62, BLO, 3, .7), 'knight': lambda k: helm62(k, HEL, BE, H62, BLO, 2, .8, 2, T), 'rider': lambda k: pelzm(k, T, PE, HD62, SCHW, 1, .7), 'rider_1': lambda k: helm62(k, HEL, BE, H62, ROT, 2, .78, 1, T),
          'gunner': lambda k: pelzm(k, BL, PE, HB62, SCHW, 2, .67), 'musk': lambda k: pelzm(k, T, PE4, H62, BLO, 1, .72), 'skirm': lambda k: pelzm(k, WD, PE3, HD62, SCHW, 2, .64), 'gren': lambda k: helm62(k, EIS2, LED, HB62, ROT, 2, .7, 0), 'drag': lambda k: pelzm(k, RT, PE, H62, BRA, 1, .69), 'keg': lambda k: stirnband(k, HB62, BRA, 2, LED)},
    ruecken={'*': lambda k: None, 'worker': lambda k: pelzpack(k), 'spear': lambda k: wurfspeere(k), 'spear_1': lambda k: umhang(k, T, .27, .12, None), 'sword': lambda k: (umhang(k, T, .29, .125, PE)), 'sword_1': lambda k: handbeil(k), 'archer': lambda k: koecher(k, 3), 'archer_1': lambda k: koecher(k, 4), 'banner': lambda k: umhang(k, T, .3, .13, PE4), 'rider': lambda k: umhang(k, T, .215, .115, PE3), 'rider_1': lambda k: umhang(k, T, .215, .115, None), 'musk': lambda k: rolle(k, RT), 'skirm': lambda k: rolle(k, T), 'gunner': lambda k: handbeil(k), 'xbow': lambda k: koecher(k, 3, LED2)},
    schild={'*': lambda k, p, ry: rs62(k, p, ry), 'spear': lambda k, p, ry: rs62(k, p, -.35, .135, T, WS), 'spear_1': lambda k, p, ry: rs62(k, p, -.35, .148, T, BE, EIS), 'sword': lambda k, p, ry: rs62(k, p, -.35, .138, T, RT, WS), 'sword_1': lambda k, p, ry: mandel(k, (p[0], p[1] + .02, p[2] + .01), -.35, .13), 'rider': lambda k, p, ry: rs62(k, vor(p, ry), ry, .125, T, WS), 'rider_1': lambda k, p, ry: rs62(k, vor(p, ry), ry, .132, T, BE, EIS), 'knight': lambda k, p, ry: mandel(k, vor(p, ry), ry, .12, WS, False)},
    speer={'*': speer62, 'spear_1': lambda k, H: speer62(k, H, 1.12, 1.15, PE), 'rider': lambda k, H: lanze62(k, H, 1.1), 'rider_1': lambda k, H: lanze62(k, H, 1.28, -.38, T, 1.15)}, klinge={'*': lambda k, H: handaxt(k, H, .27, .9), 'sword_1': lambda k, H: schwert62(k, H, .42)}, lanze=lambda k, H: lanze62(k, H, 1.45, -.48, T, 1.3),
    bogen={'*': dict(L=.31, wood=0x8a5a34), 'archer_1': dict(L=.35, wood=0x9a6438, tip=BE2)}, armbrust=xbow, signal=horn62, stab=stab62, linke={'healer': honigtopf, '*': lambda k, H: None}, fahne=banner62, bombe=pech,
    gewehr={'gunner': dict(L=.52, r=.021, lunte=True, stock=HO, metal=0x6a6e70), 'musk': dict(L=.72, r=.015, lunte=True, stock=0x6e4a2c), 'skirm': dict(L=.84, r=.0125, stock=0x5e4028), 'drag': dict(L=.44, r=.016, stock=0x6e4a2c)},
    fass=lambda k: (lat(k, [(.092, 0), (.112, .06), (.112, .16), (.092, .22)], [0xe8e2d4, T, 0xe8e2d4], 9, cap=0x2a201a), [lat(k, [(.115, y), (.115, y + .016)], LED2, 9, cap=False) for y in (.055, .15)], funke(k, LUNTE)),
    ross={'*': waldpferd, 'scout': lambda k: waldpferd(k, 0xb89468, 0xe8dcc0, WS, LED), 'rider': lambda k: waldpferd(k, 0x7a5236, 0x2e2019, WS), 'rider_1': lambda k: waldpferd(k, 0x8c8278, 0x4a4038, BE, RT2), 'knight': lambda k: waldpferd(k, 0x4a3428, 0x211712, WS, RT2, True), 'drag': lambda k: waldpferd(k, 0x9a6a42, 0xd8c49a, WS, LED2, sock=0xe8dcc8)},
    sitz={'*': (LN, LED2), 'scout': (MO, LED), 'rider': (BL, LED2), 'rider_1': (RT, LED2), 'knight': (EIS2, LED2), 'drag': (GB, LED2)})
G62 = globals()
# ====================================================================== eigene Einheit: Warägergarde
def u_f62(k):
    """Warägergardist: Lamellen über Kettenhemd, langer Mantel, hoher Kegelhelm mit Kettenvorhang rings um das Gesicht, Bartaxt am halblangen Stiel in beiden Händen"""
    bn(RT, LED2, 1.14)(k); kettenh(k, 1.08, 0xc9d2d9, T, BE); helm62(k, HEL, BE, H62, BLO, 0, .815, 2, None, True); umhang(k, T, .27, .125, None); [k.ball(STA, (s * SX * 1.06, .412, 0), (.064, .046, .07), 0, 0, (0, 0, 0)) for s in (1, -1)]
    a, b = (.012, -.075, .13), (.1, -.225, .118)
    def aermel(k, s, E, H): arm(k, s, T, 't', H62, E=E, H=H, w=1.1); stulpe(BE, 1.14, .55, .8)(k, s, E, H)
    def R(k): aermel(k, 1, (.045, -.095, .03), a); B = (b[0] - 2 * SX * 1.08, b[1], b[2]); bartaxt(k, a, B)
    arms(k, R, lambda k: aermel(k, -1, (-.02, -.125, .04), b), w=1.08)
def g62(k):
    """Leibgardist: hoher Bernsteinhelm mit Kettenvorhang und Rosshaar in Spielerfarbe"""
    helm62(k, BRO, WS, HC62, BLO, 0, .8, 2, T)
SPAET = copy.copy(V62); SPAET.rumpf = {**V62.rumpf, 'knight': lambda k: mantel(k, T, PE, 1.03, LED2, False, WS, 2), 'sword_1': lambda k: kettenh(k, 1.05, None, T, WS)}
ALL = {n: U(sparsam(figur(V62, r), G62)) for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f62{'_1' if r.endswith('_1') else ''}"]} | {'u_f62': U(sparsam(u_f62, G62))} | spaete(SPAET, g62, EIS, LED2, G62)
