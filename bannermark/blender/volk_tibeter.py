# Trachten des Volkes 66 Tibeter, siehe tracht.py: dicker Mantel (Chuba) mit Fellsaum in Spielerfarbe, ein Ärmel hängt leer am Rücken, breite Fuchsfellmützen, lange Zöpfe, gestreifte Webschürzen, Türkis und Koralle,
# Lamellenpanzer aus schmalen Eisenreihen, hohe Helme mit Federbusch, dreieckige Wimpel am Rücken, runde geflochtene Schilde, gerade Schwerter quer im Gürtel, Gabelbüchsen mit Antilopenhörnern.
# Reittiere: zottige Hochlandponys mit Fell an den Fesseln. Dazu die eigene Einheit u_f66 (Lamellenreiter). Frauen und Männer, vier Hauttöne; Wimpel und Tücher einfarbig, ohne Schrift und Zeichen.
from tracht import *
from neuvolk import spaete, sparsam
from schlank import ringe_s as ringe, stange, schlauch, kiste, perle, rohr
HT = dict(a=0xc08a5e, b=0xa87048, c=0xd3a077, d=0x966040)
H66, HA66, GRAU = HT['a'], 0x1d1614, 0xb9b2a8
WO, WO2, FUX, FUX2, YAK, YAK2, LAM = 0xeee4cc, 0xcdbd9c, 0xc87f3e, 0x8f5528, 0x35272a, 0x57443e, 0xf4eee0
KOR, TUE, SAF, DU, DU2 = 0xc8492f, 0x2f9c98, 0xe6ab38, 0x56323a, 0x3f434f
LED, LED2, HO, GO, EI, EI2, EI3 = 0x8a5e3c, 0x553726, 0x7a5236, 0xe0b048, 0xa3acb4, 0x6c757e, 0xcfd6db
WEI = 0xc9a468                                                            # Weidengeflecht
BUNT = (0x3f78c0, 0xf4eee0, 0xc8492f, 0x4c9a5c, 0xe8b93c)                 # einfarbige Tücher
# ---------- Rumpf ----------
def saumring(k, c, w, lang, h=.036): y0, r = (.05, .15) if lang else (.115, .128); lat(k, [(r * w * 1.05, y0 - .002), (r * w * 1.06, y0 + h * .5), (r * w * .97, y0 + h)], c, 8, s=(1, 1, .82), cap=False, m=mt(c))
def leerarm(k, c=T, fell=FUX):
    """Der freie Ärmel: hängt leer von der rechten Schulter über den Rücken"""
    stange(k, c, (.085, .4, -.055), (.105, .235, -.125), .05, 5, 1., m=mt(c)); stange(k, c, (.105, .24, -.125), (.115, .1, -.13), .05, 5, 1.12, m=mt(c)); lat(k, [(.062, -.03), (.066, .012)], fell, 5, (.115, .1, -.13), cap=False)
def chuba(k, c=T, w=1.04, lang=True, fell=FUX, gurt=SAF, hemd=WO, frei=True):
    """Mantel aus dickem Filz: Fellsaum, schräger Fellkragen über der Brust, breite Schärpe; rechte Schulter im Hemd"""
    torso(k, c, mt(c), c, mt(c), gurt, w, lang); saumring(k, fell, w, lang); lat(k, [(.108 * w, .212), (.112 * w, .232), (.104 * w, .252)], gurt, 8, s=(1, 1, .82), cap=False, m=mt(gurt))
    if frei: two(k, [(.107 * w, .3, .02), (.03 * w, .27, .081 * w), (-.045 * w, .405, .066 * w), (.04, .43, .05), (.102, .425, .0)], [(0, 1, 2, 3, 4)], hemd); leerarm(k, c, fell)
    strap(k, -1, fell, .034, y0=.4, y1=.25, f=w * 1.02, o=.006, back=False); lat(k, [(.098 * w, .398), (.072, .438)], fell, 8, s=(1, 1, .9), cap=False)
def lamellen(k, w=1.05, rock=T, c1=EI, c2=EI2, lang=False, reihen=2, gurt=KOR):
    """Lamellenpanzer: waagrechte Reihen schmaler Eisenplatten, darunter ein oder zwei Reihen Schoßplatten, Mantelsaum in Spielerfarbe"""
    torso(k, c1, 'v', rock, mt(rock), gurt, w, lang, kern=False); ringe(k, c1, c2, 3, w); lappen(k, c1, 6, w * 1.02, .085, .012 if lang else .004, .235); reihen > 1 and lappen(k, c2, 7, w * 1.12, .07, .016 if lang else .0, .165)
def gurtschwert(k, w=1.05):
    """Schwert quer im Gürtel, Griff rechts"""
    z = .092 * w; stange(k, LED2, (-.14, .2, z), (.05, .235, z + .012), .017, 4, 1., ende=True); stange(k, GO, (.05, .235, z + .012), (.075, .24, z + .013), .021, 4, 1., ende=True); stange(k, KOR, (.075, .24, z + .013), (.13, .25, z + .01), .013, 4, 1., ende=True)
def webschuerze(k, w=1.):
    """Gestreifte Webschürze der Frauen"""
    n = 5; y0, y1, z0, z1 = .07, .235, .142 * w, .09 * w
    for i in range(n): a, b = y1 + (y0 - y1) * i / n, y1 + (y0 - y1) * (i + 1) / n; za, zb = z1 + (z0 - z1) * i / n + .012, z1 + (z0 - z1) * (i + 1) / n + .012; k.add([(-.05 - .014 * (i + 1) / n, b, zb), (.05 + .014 * (i + 1) / n, b, zb), (.05 + .014 * i / n, a, za), (-.05 - .014 * i / n, a, za)], [(0, 1, 2, 3)], (KOR, SAF, TUE, WO, KOR)[i], jit=.02)
def kette(k, w=1.): [perle(k, c, (x * w, y, z), .015) for x, y, z, c in ((-.045, .375, .084, KOR), (-.022, .352, .092, TUE), (.004, .343, .094, KOR), (.03, .352, .092, TUE), (.05, .375, .084, KOR))]
def wimpel66(k, n=3, h=.4, C=(T, SAF, T), s=1., gold=False):
    """Kleine dreieckige Wimpel an Stangen, strahlenförmig am Rücken"""
    for i in range(n):
        u = i - (n - 1) / 2; a = (u * .035, .27, -.105); b = (u * .16, .33 + h - abs(u) * .045, -.15); stange(k, HO, a, b, .009, 3); c = C[i % len(C)]; two(k, [b, (b[0] * .82 + a[0] * .18, b[1] * .66 + a[1] * .34, b[2] * .66 + a[2] * .34), (b[0] * .92 + a[0] * .08, b[1] * .85 + a[1] * .15 - .015, b[2] - .17 * s)], [(0, 1, 2)], c, mt(c)); gold and perle(k, GO, b, .015)
# ---------- Kopf ----------
def bart_(k, c): c and k.add([(.044, .47, .056), (-.044, .47, .056), (0, .487, .083), (0, .41, .06), (0, .46, .086)], [(0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4)], c)
def kopf66(k, h='a', bart=None, haar=HA66, zopf_=False): head(k, HT[h], haar, None, hairs=False); k.ball(haar, (0, .525, -.034), (.088, .066, .066), 0, 0, (0, 0, 0)); bart_(k, bart); zopf_ and stange(k, haar, (0, .5, -.085), (.02, .27, -.125), .026, 4, .55)
def fellrand(k, c, s=1., n=12):
    """Hochgeschlagener Fellrand mit zottiger Kante"""
    A = [i / n * TAU for i in range(n)]; R = [[(math.sin(a) * r * s * (1 + .05 * (i % 2)), y + (.026 * (i % 2) if r == .15 else 0), math.cos(a) * r * s * (1 + .05 * (i % 2)) - .006) for i, a in enumerate(A)] for r, y in ((.094, .542), (.142, .562), (.15, .642), (.09, .648))]
    for j in range(3): [k.add([R[j][i], R[j][(i + 1) % n], R[j + 1][(i + 1) % n], R[j + 1][i]], [(0, 1, 2, 3)], tint(c, (.8, (1.12, .96)[i % 2], 1.02)[j])) for i in range(n)]
def pelzmuetze(k, h='a', c=FUX, krone=T, bart=None, s=1., zopf_=False, knopf=KOR):
    """Breite Fuchsfellmütze: dicker Fellwulst rundum, hohe Tuchkrone in Spielerfarbe"""
    kopf66(k, h, bart, zopf_=zopf_); fellrand(k, c, s); lat(k, [(.1, .64), (.092, .7), (.056, .738), (0, .746)], [krone, krone, krone], 8, (0, 0, -.006), PI / 8, m=mt(krone)); knopf and perle(k, knopf, (0, .757, -.006), .02)
def ohrenmuetze(k, h='b', c=LAM, krone=T, bart=None, knopf=True):
    """Pelzmütze mit breiten Ohrenklappen und hochgeschlagenem Stirnfell"""
    kopf66(k, h, bart); lat(k, [(.099, .55), (.112, .6), (.095, .66), (.05, .695), (0, .7)], [c, krone, krone, krone], 8, (0, 0, -.006), PI / 8, m=None); two(k, [(-.085, .565, .078), (.085, .565, .078), (.095, .655, .098), (-.095, .655, .098)], [(0, 1, 2, 3)], c); k.box(c, (0, .565, .085), (.17, .085, .035), (-.15, 0, 0), b=0)
    [k.box(c, (e * .102, .44, -.005), (.034, .14, .1), (0, 0, e * .16), b=0) for e in (1, -1)]; knopf and perle(k, KOR, (0, .708, -.006), .022)
def filzhut(k, h='a', c=0x6b5444, band=T, bart=None, r=.17, zopf_=False): kopf66(k, h, bart, zopf_=zopf_); krempe(k, .556, r, c, band, .085, .094, tint(c, 1.12), 10, .014)
def quastenzopf(k, h='b', quaste=KOR, bart=None):
    """Haar der Männer aus Kham: dicker Zopf um den Kopf gelegt, roter Seidenstrang, Quaste an der Schläfe"""
    kopf66(k, h, bart); lat(k, [(.092, .556), (.098, .6), (.07, .645), (0, .66)], HA66, 8, (0, 0, -.008), PI / 8); lat(k, [(.098, .57), (.118, .585), (.114, .612), (.09, .622)], [HA66, quaste, HA66], 9, (0, 0, -.006), cap=False); lat(k, [(.012, .605), (.034, .57), (.03, .47), (.036, .43)], [SAF, quaste, quaste], 5, (.118, 0, -.012), cap=quaste)
def schmuckhaar(k, h='c', steine=(KOR, TUE)):
    """Frauen: viele dünne Zöpfe, Band mit Korallen und Türkisen über dem Scheitel"""
    kopf66(k, h); k.ball(HA66, (0, .565, -.014), (.096, .066, .09), 0, 0, (0, 0, 0)); [stange(k, HA66, (math.sin(a) * .08, .55, math.cos(a) * .074 - .012), (math.sin(a) * .118, .33 - .05 * (abs(a - 3.14) < 1), math.cos(a) * .1 - .02), .02, 4, .7) for a in (1.4, 2.1, 2.8, 3.48, 4.18, 4.88)]
    lat(k, [(.1, .57), (.104, .598)], T, 8, (0, 0, -.004), PI / 8, cap=False, m='t'); [perle(k, steine[i % 2], (math.sin(a) * .1, .588, math.cos(a) * .1 - .004), .02) for i, a in enumerate((-.9, -.45, 0, .45, .9))]
def helm66(k, h='a', c=EI, zier=GO, federn=T, H=.17, nacken=True, bart=None, nk=EI2, steg=True):
    """Hoher Helm aus Eisenplatten mit Brauenreif, langer Tülle, Federbusch und Lamellennacken"""
    kopf66(k, h, bart); lat(k, [(.1, .54), (.108, .562), (.1, .606), (.066, .672), (.024, .72), (.02, .755)], [zier, c, tint(c, .9), c, zier], 8, (0, 0, -.004), PI / 8, cap=False); nacken and nackentuch(k, nk, .562, .15, .1, .138, .03, 5, .8)
    steg and k.box(zier, (0, .553, .098), (.1, .014, .035), (.3, 0, 0), b=0)
    if federn: lat(k, [(.018, .75), (.05, .75 + H * .4), (.042, .75 + H * .78), (0, .75 + H)], [tint(federn, .85) if federn != T else T, federn, federn], 5, (0, 0, -.006), jit=.1, m=mt(federn))
def turban66(k, h='a', c=T, c2=WO, H=.2):
    """Hoher zylindrischer Turban der Kaiserzeit: gewickelte Lagen, Goldband, Tuchknoten vorn"""
    kopf66(k, h, HA66); lat(k, [(.105, .54), (.116, .565), (.112, .54 + H * .5), (.106, .54 + H), (.07, .55 + H)], [GO, c, c2, c], 8, (0, 0, -.006), PI / 8, cap=c, m=None); k.ball(c, (0, .545 + H, .055), (.05, .035, .03), 0, m=mt(c)); perle(k, TUE, (0, .58, .108), .022)
def tuchkopf(k, h='d', c=KOR, bart=None): kopf66(k, h, bart); lat(k, [(.098, .54), (.106, .58), (.09, .63), (.05, .66), (0, .666)], c, 8, (0, 0, -.006), PI / 8, m=mt(c)); lat(k, [(.106, .552), (.11, .59)], T, 8, (0, 0, -.006), PI / 8, cap=False, m='t'); two(k, [(.02, .57, -.108), (.07, .56, -.1), (.1, .42, -.14), (.05, .41, -.15)], [(0, 1, 2, 3)], T, 't')
# ---------- Schilde und Waffen ----------
def flechtschild(k, p, ry, r=.15, C=(WEI, T, WO, T), n=10, quaste=KOR):
    """Runder Schild aus gewundenem Rohr: Ringe in Spielerfarbe, Eisenbuckel, Haarquaste"""
    with k.at(p, ry): lat(k, [(r * 1.1, -.014), (r * 1.08, .004), (r * .82, .018), (r * .66, .024), (r * .3, .036), (r * .16, .062), (0, .066)], [C[0], C[1], C[2], C[3], GO, GO], n, rx=PI / 2, cap=False, m=None); k.add([(math.sin(i / n * TAU) * r * 1.1, math.cos(i / n * TAU) * r * 1.1, -.014) for i in range(n)], [tuple(range(n))], LED); quaste and k.cone(quaste, (0, -r * .1, .06), .022, -.1, 4)
def speer66(k, H, L=.95, s=1., wimpel=None, quaste=KOR):
    """Langer Speer: schmales Blatt, Quaste aus Yakhaar, wahlweise Wimpel in Spielerfarbe"""
    b, a = schaft(k, H, L, -.24, HO, .0125); klinge_(k, b, a, [(-.012, -.05), (.012, -.05), (.026 * s, .04 * s), (.02 * s, .15 * s), (0, .23 * s), (-.02 * s, .15 * s), (-.026 * s, .04 * s)], EI3, .022); lat(k, [(.04 * s, -.11 * s), (.034, -.05), (.014, -.02)], quaste, 5, b, cap=False)
    wimpel and two(k, [(b[0], b[1] - .1, b[2] - .012), (b[0], b[1] - .29, b[2] - .03), (b[0] - .03, b[1] - .2, b[2] - .36)], [(0, 1, 2)], wimpel, mt(wimpel))
def schwert66(k, H, s=1., ang=.5):
    """Gerades einschneidiges Schwert mit schräger Spitze"""
    with k.at(H, 0, s, ang), k.at((0, 0, 0), .75): plate(k, [(-.02, .03), (.022, .03), (.022, .38), (-.02, .46)], .015, EI3); k.box(GO, (0, .016, 0), (.034, .024, .07), b=0); k.rod(LED2, (0, -.06, 0), (0, .03, 0), .015, 4); k.box(GO, (0, -.085, 0), (.03, .028, .05), b=0); k.cone(T, (0, -.08, 0), .02, -.09, 4, m='t')
def berg(k, s=.15, c=LAM, c2=0xb9c6d6, z=0., c3=GO):
    """Zeichen des Volkes: drei Schneegipfel über einem goldenen Strich, Blick +z"""
    import berber as BE
    for x, w, h, d in ((-.56, .5, .72, 0), (.58, .46, .62, 0), (0, .66, 1.2, .005)): BE.pol(k, c, [((x - w) * s, -.5 * s), (x * s, -.5 * s), (x * s, (h - .5) * s)], z + d); BE.pol(k, c2, [(x * s, -.5 * s), ((x + w) * s, -.5 * s), (x * s, (h - .5) * s)], z + d)
    BE.pol(k, c3, [(-1.05 * s, -.72 * s), (1.05 * s, -.72 * s), (1.05 * s, -.58 * s), (-1.05 * s, -.58 * s)], z)
def fahne66(k, H):
    """Hohes Banner in Spielerfarbe mit Schneegipfeln, unten bunte Tuchstreifen, oben Yakschweif"""
    x, y, z = mast_(k, H, 1.2, c=HO, knauf=GO); lat(k, [(.02, .02), (.055, -.04), (.05, -.13), (.03, -.18)], YAK, 6, (x, y, z), cap=False); y -= .1; k.rod(HO, (x - .23, y, z + .02), (x + .23, y, z + .02), .012, 4); w, h = .21, .54; q = lambda u, v: (x + u * w, y - v * h, z + .035 + .02 * math.sin(v * 5))
    for a, b, c in ((0, .1, WO), (.1, .5, T), (.5, .9, T)): two(k, [q(-1, a), q(1, a), q(1, b), q(-1, b)], [(0, 1, 2, 3)], c, mt(c))
    [two(k, [q(-1 + i * .4, .9), q(-.62 + i * .4, .9), q(-.62 + i * .4, 1.12 + .05 * (i % 2)), q(-1 + i * .4, 1.12 + .05 * (i % 2))], [(0, 1, 2, 3)], c) for i, c in enumerate(BUNT)]
    for e in (1, -1):
        with k.at((x, y - h * .5, z + .047), 0 if e > 0 else PI), k.at((0, 0, .012 if e > 0 else .022)): berg(k, .13)
def yakhorn(k, H): schlauch(k, [LED2, YAK2, WO2], [(H[0], H[1], H[2] - .06), (H[0], H[1] + .04, H[2] + .09), (H[0], H[1] + .13, H[2] + .19), (H[0], H[1] + .27, H[2] + .22)], [.012, .022, .036, .052], 5, ende=True); k.cyl(T, (H[0], H[1] + .05, H[2] + .1), .034, .05, 6, 1.1, (.8, 0, 0), m='t'); k.cyl(GO, (H[0], H[1] + .25, H[2] + .216), .054, .024, 6)
def stab66(k, H): x, y, z = stab_(k, H, .6, c=HO); lat(k, [(.018, -.06), (.05, -.01), (.03, .02)], GO, 6, (x, y, z)); licht(k, (x, y + .07, z), .054); [two(k, [(x + e * .012, y - .05, z), (x + e * .06, y - .06, z), (x + e * .075, y - .2, z + .01), (x + e * .03, y - .19, z + .01)], [(0, 1, 2, 3)], c, mt(c)) for e, c in ((1, T), (-1, WO))]
def kraeuter(k, H): lat(k, [(.03, -.02), (.055, .02), (.06, .05)], HO, 6, (H[0], H[1], H[2] + .03), cap=HEIL); [k.cone(c, (H[0] + a, H[1] + .05, H[2] + .03 + b), .018, .07, 3) for a, b, c in ((.02, 0, 0x6f9a4c), (-.02, .012, 0x9a72c0))]
def gabelbuechse(k, p, L=.74, r=.0145, gabel=True, **kw):
    """Luntenbüchse mit zwei gegabelten Antilopenhörnern vorn als Stütze, Schaft mit Türkisband und Tuch in Spielerfarbe"""
    musket(k, p, L=L, r=r, stock=kw.get('stock', 0x6a4028), metal=kw.get('metal', 0x5d666f), brass=GO, bay=kw.get('bay', False), lunte=kw.get('lunte', True)); x, y, z = p; k.box(T, (x, y - .004, z + L * .3), (.044, .06, .09), b=0, m='t'); k.box(TUE, (x, y + .0, z + L * .44), (.042, .052, .022), b=0)
    gabel and [schlauch(k, 0x3a2c26, [(x + e * .012, y - .01, z + L * .52), (x + e * .035, y - .03, z + L * .72), (x + e * .05, y - .015, z + L * .92), (x + e * .045, y + .03, z + L * 1.1)], [.015, .013, .01, .003], 4) for e in (1, -1)]
def steintopf(k, H, s=1.): lat(k, [(.03 * s, -.085), (.066 * s, -.02), (.062 * s, .03), (.036 * s, .055), (.046 * s, .07)], [LED, T, LED, GO], 7, (H[0], H[1], H[2] + .05), cap=0x1a1210); k.ball(0xffb04a, (H[0], H[1] + .084 * s, H[2] + .05), (.022, .034, .022), 0, m='g')
def bandelier(k, n=4, s=-1): strap(k, s, LED2, .032, f=1.09, o=.011); [k.box(HO, (-s * (.05 - i * .032), .36 - i * .034, .105), (.016, .036, .016), (0, 0, s * .75), b=0) for i in range(n)]
def koecher(k, n=4, c=LED): k.cyl(c, (.05, .2, -.122), .042, .24, 6, 1.12, (-.1, 0, -.35)); k.cyl(T, (.077, .275, -.128), .049, .05, 6, 1., (-.1, 0, -.35), m='t'); [k.box(LAM, (.125 + i * .02, .44 + (i % 2) * .018, -.142 + (i % 2) * .022), (.015, .055, .015), (0, 0, -.35), b=0) for i in range(n)]
# ---------- Reittiere ----------
def pony66(k, c=0x7a5638, mane=0x2a1e1a, zottel=None, decke_=True, saum=SAF, dick=1.1, sattel=True, quaste=True, **kw):
    """Hochlandpony: gedrungen, volle Mähne, Fell an den Fesseln, Teppichsattel, rote Quaste an der Kehle"""
    pferd(k, c, mane, dick=dick, maehne='voll', zottel=zottel or tint(c, 1.25), **kw); zaum(k, LED2, GO); quaste and k.cone(KOR, (0, .57, .37), .038, -.13, 5)
    if decke_: decke(k, [(-.25, .126), (-.1, .128), (.14, .128)], .3, T, saum); sattel and decke(k, [(-.15, .136, .592), (.09, .136, .592)], .42, WO)
    return SY
PLAT = [(-.345, .115, .608), (-.24, .142, .612), (-.04, .136, .606), (.18, .14, .61), (.31, .104, .606)]
def rosspanzer(k, low=.2, C=(EI, EI2, EI, EI2), saum=T, oben=T, Z=PLAT, breit=.05, brust_=True):
    """Lamellendecke fürs Pferd bis zu den Knien: Reihen von Eisenplatten, breiter Tuchsaum und Rückenteil in Spielerfarbe"""
    n = len(C); hs = .485; L = [low, low + breit] + [low + breit + (hs - low - breit) * (i + 1) / n for i in range(n)]; X = lambda w, y: w + .022 + .02 * (hs - y) / (hs - low); m = len(Z)
    for s in (1, -1):
        for i in range(n + 1):
            for j in range(m - 1): c = saum if i == 0 else tint(C[i - 1], .93 if j % 2 else 1.05); a, b = Z[j], Z[j + 1]; f = 0 if i else .006; k.add([(s * (X(a[1], L[i]) + .005 + f), L[i], a[0]), (s * (X(b[1], L[i]) + .005 + f), L[i], b[0]), (s * (X(b[1], L[i + 1]) + f), L[i + 1], b[0]), (s * (X(a[1], L[i + 1]) + f), L[i + 1], a[0])], [(3, 2, 1, 0) if s > 0 else (0, 1, 2, 3)], c, mt(saum) if i == 0 else 'v', jit=.02)
        for j in range(m - 1): a, b = Z[j], Z[j + 1]; k.add([(s * X(a[1], low), low, a[0]), (s * X(b[1], low), low, b[0]), (s * X(b[1], hs), hs, b[0]), (s * X(a[1], hs), hs, a[0])], [(0, 1, 2, 3) if s > 0 else (3, 2, 1, 0)], LED2)
    for j in range(m - 1): a, b = Z[j], Z[j + 1]; k.add([(-X(a[1], hs), hs, a[0]), (-a[1] * .55, a[2], a[0]), (a[1] * .55, a[2], a[0]), (X(a[1], hs), hs, a[0]), (-X(b[1], hs), hs, b[0]), (-b[1] * .55, b[2], b[0]), (b[1] * .55, b[2], b[0]), (X(b[1], hs), hs, b[0])], [(0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3)], oben, mt(oben), jit=.02)
    if brust_:
        for z, w, y1 in ((Z[-1][0], Z[-1][1], Z[-1][2]), (Z[0][0], Z[0][1], Z[0][2])):
            e = 1 if z > 0 else -1
            for i in range(n + 1): c = saum if i == 0 else C[i - 1]; a, b = L[i], L[i + 1]; two(k, [(-X(w, a), a, z + e * .012), (X(w, a), a, z + e * .012), (X(w, b), b, z + e * .004), (-X(w, b), b, z + e * .004)], [(0, 1, 2, 3)], c, mt(c))
            two(k, [(-X(w, hs), hs, z + e * .004), (X(w, hs), hs, z + e * .004), (w * .55, y1, z), (-w * .55, y1, z)], [(0, 1, 2, 3)], C[0])
def rosskopf(k, c=EI, c2=EI2, busch_=T):
    """Stirnplatte und Halslamellen, Federbusch"""
    k.rod(c, (0, .745, .325), (0, .668, .5), .07, 6, .7); [stange(k, (c, c2)[i % 2], (0, .5 + .072 * i, .21 + .053 * i), (0, .5 + .072 * (i + 1.08), .21 + .053 * (i + 1.08)), .101 - .009 * i, 6, .94, ende=i == 2) for i in range(3)]; busch_ and lat(k, [(.012, 0), (.045, .07), (.035, .14), (0, .18)], busch_, 5, (0, .785, .37), m=mt(busch_))
# ---------- Tracht ----------
def bn(c=WO, h='a', schuh=LED2, w=1., wade=None): return lambda k: hose(k, c, schuh, w, wade)
def bs(c=DU2, schuh=WO2, band=KOR): return lambda k: bootlegs(k, c, schuh, band)      # Filzstiefel mit buntem Schaftband
zi = lambda *f: lambda k, s, E, H: [g(k, s, E, H) for g in f]
def mantelarm(c=T, fell=FUX, w=1., beide=False):
    """Linker Arm im weiten Mantelärmel mit Fellstulpe, rechter Arm bleibt im Hemd"""
    def f(k, s, E, H):
        if s > 0 and not beide: return
        e, h = V3(E), V3(H); stange(k, c, (0, .016, 0), E, .054 * w, 5, 1., m=mt(c), anfang=True); q = e + (h - e) * .42; stange(k, c, E, tuple(q), .052 * w, 5, 1.08, m=mt(c)); stange(k, fell, tuple(q), tuple(e + (h - e) * .7), .06 * w, 5, .95, ende=True)
    return f
def AR(c=WO, h='a', w=1., mantel=T, fell=FUX, beide=False): return a_(c, None, w, mantelarm(mantel, fell, w, beide) if mantel else None, HT[h])
def LA(c=T, h='a', w=1.04, e=EI): return a_(c, None, w, zi(oberarm(e, w * 1.1, .05, .8), stulpe(e, w * 1.05, .2, .8)), HT[h])      # Lamellenärmel über Tuch
NIE = lambda k, *a: None
V66 = Volk(66, H66, flinte=gabelbuechse,
    bein={'*': bs(), 'worker': bn(DU2, 'b', LED2), 'spear': bs(DU2, LED, SAF), 'spear_1': bs(DU, WO2, KOR), 'sword': bs(DU, LED2, KOR), 'sword_1': bs(DU2, LED2, SAF), 'archer': bn(WO, 'b', LED2), 'archer_1': bs(DU2, LED, TUE), 'healer': bs(WO, WO2, TUE), 'banner': bs(DU, LED, SAF), 'gunner': bn(DU2, 'd', LED), 'gren': bs(DU2, LED2, None), 'keg': bn(DU, 'b', LED2), 'skirm': bn(YAK2, 'd', LED, 1., WO2)},
    arm={'*': AR(), 'worker': AR(WO, 'b', 1., None), 'worker_1': AR(T, 'c', 1.02, None), 'scout': AR(T, 'b', 1.04, None), 'spear': AR(SAF, 'a', 1.02), 'spear_1': LA(T, 'c'), 'sword': AR(KOR, 'b', 1.05, T, LAM), 'sword_1': LA(T, 'a', 1.08), 'archer': AR(WO, 'b', 1.), 'archer_1': AR(T, 'c', 1.03, None), 'xbow': AR(TUE, 'c', 1.02), 'healer': AR(WO, 'a', 1.08, None), 'banner': LA(T, 'b', 1.06, GO), 'knight': a_(T, None, 1.07, oberarm(EI2, 1.16, .055, .8), HT['b']), 'rider': AR(WO, 'd', 1.02, T, YAK2), 'rider_1': LA(T, 'c', 1.02, LED), 'gunner': AR(WO, 'd', 1., T, YAK2), 'musk': AR(SAF, 'a', 1.03, T, LAM), 'skirm': AR(DU2, 'd', 1.02, LAM, YAK2, True), 'gren': AR(T, 'a', 1.05, None), 'drag': AR(TUE, 'c', 1.), 'keg': AR(WO, 'b', 1.08, None)},
    rumpf={'*': lambda k: chuba(k), 'worker': lambda k: (torso(k, T, 't', T, 't', SAF, 1.), saumring(k, YAK2, 1., False), schuerze(k, LED, .11, .12, .1, .116)), 'worker_1': lambda k: (torso(k, DU, 'v', DU, 'v', T, 1.02, True), saumring(k, T, 1., True), webschuerze(k, 1.02), schal(k, T, .118), kette(k)), 'scout': lambda k: chuba(k, T, 1., False, LAM, frei=False),
           'spear': lambda k: chuba(k, T, 1.03, False, FUX, KOR, SAF), 'spear_1': lambda k: lamellen(k, 1.05, T, lang=True), 'sword': lambda k: (chuba(k, T, 1.06, True, LAM, SAF, KOR), gurtschwert(k, 1.1)), 'sword_1': lambda k: (lamellen(k, 1.09, T, EI2, EI, reihen=2, gurt=SAF), schulter(k, EI, (.066, .04, .075), 1.05)),
           'archer': lambda k: chuba(k, T, 1., False, YAK2, SAF), 'archer_1': lambda k: (lamellen(k, 1.03, T, LED, LED2, reihen=1, gurt=SAF), schal(k, T, .118)), 'xbow': lambda k: chuba(k, T, 1.03, True, FUX, KOR, TUE), 'healer': lambda k: (chuba(k, WO, 1.05, True, T, T, SAF, False), schal(k, T, .125)), 'banner': lambda k: (lamellen(k, 1.07, T, GO, LED2, True, 1, KOR), schulter(k, T, w=1.03)),
           'knight': lambda k: lamellen(k, 1.07, T, EI, EI2, reihen=1, gurt=SAF), 'rider': lambda k: chuba(k, T, 1.03, False, YAK2, KOR), 'rider_1': lambda k: lamellen(k, 1.03, T, LED, LED2, reihen=1),
           'gunner': lambda k: (chuba(k, T, 1.02, False, YAK2, KOR), bandelier(k)), 'musk': lambda k: (chuba(k, T, 1.05, True, LAM, TUE, SAF), bandelier(k, 3)), 'skirm': lambda k: (chuba(k, LAM, 1.03, False, YAK2, T, frei=False), bandelier(k, 3)), 'gren': lambda k: (lamellen(k, 1.05, T, LED2, LED, reihen=1, gurt=SAF), schuerze(k, LED, .12, .16, .09, .13)), 'drag': lambda k: (chuba(k, T, 1.02, False, FUX, SAF, TUE), bandelier(k, 3)), 'keg': lambda k: (torso(k, T, 't', T, 't', LED2, 1.07), saumring(k, YAK2, 1.07, False), schuerze(k, LED2, .13, .16, .1, .125))},
    kopf={'*': lambda k: pelzmuetze(k), 'worker': lambda k: filzhut(k, 'b', 0x8a6e54, T, HA66), 'worker_1': lambda k: schmuckhaar(k, 'c'), 'scout': lambda k: pelzmuetze(k, 'b', LAM, T, knopf=None), 'spear': lambda k: pelzmuetze(k, 'a', FUX, T, HA66), 'spear_1': lambda k: helm66(k, 'c', EI), 'sword': lambda k: quastenzopf(k, 'b'), 'sword_1': lambda k: helm66(k, 'a', EI2, GO, T, .2, bart=HA66),
          'archer': lambda k: filzhut(k, 'b', 0x4c3c36, T, None, .165, True), 'archer_1': lambda k: (kopf66(k, 'c', zopf_=True), lat(k, [(.1, .545), (.108, .58), (.09, .64), (.03, .69), (0, .695)], [KOR, LED, LED, GO], 8, (0, 0, -.006), PI / 8), busch(k, (0, .68, -.006), .15, .04, T)), 'xbow': lambda k: pelzmuetze(k, 'c', YAK2, T, zopf_=True), 'healer': lambda k: ohrenmuetze(k, 'a', LAM, T, GRAU, False), 'banner': lambda k: helm66(k, 'b', GO, EI3, T, .2, nk=LED2, steg=False),
          'knight': lambda k: helm66(k, 'b', EI, GO, T, .2, steg=False), 'rider': lambda k: pelzmuetze(k, 'd', FUX, T, s=1.05, zopf_=True), 'rider_1': lambda k: helm66(k, 'c', LED, GO, T, .15, nk=LED2), 'gunner': lambda k: filzhut(k, 'd', 0x6b4a3a, T, HA66, .16), 'musk': lambda k: pelzmuetze(k, 'a', LAM, T, HA66), 'skirm': lambda k: ohrenmuetze(k, 'd', YAK2, T), 'gren': lambda k: tuchkopf(k, 'a', DU, HA66), 'drag': lambda k: pelzmuetze(k, 'c', FUX, T, zopf_=True), 'keg': lambda k: quastenzopf(k, 'b', KOR, GRAU)},
    ruecken={'*': NIE, 'worker': lambda k: tragkorb(k), 'spear_1': lambda k: wimpel66(k), 'sword_1': lambda k: wimpel66(k, 3, .42, (T, WO, T)), 'archer': lambda k: koecher(k, 3), 'archer_1': lambda k: (koecher(k, 5), wimpel66(k, 1, .5, (T,))), 'xbow': lambda k: koecher(k, 3), 'banner': lambda k: cape(k, FUX, 'v', .3, .125, flare=1.35), 'knight': lambda k: wimpel66(k, 2, .45, (T, SAF), 1.15), 'rider_1': lambda k: wimpel66(k, 2, .4, (T, WO)), 'skirm': lambda k: ruecklast(k, T, (.15, .1, .06), .25), 'gren': lambda k: k.box(LED, (-.12, .15, -.03), (.05, .1, .1), b=0)},
    schild={'*': lambda k, p, ry: flechtschild(k, p, ry, .135), 'spear': lambda k, p, ry: flechtschild(k, p, ry, .15), 'spear_1': lambda k, p, ry: flechtschild(k, p, ry, .165, (GO, T, SAF, T)), 'sword': lambda k, p, ry: flechtschild(k, p, ry, .14, (WEI, T, WEI, T)), 'sword_1': lambda k, p, ry: flechtschild(k, p, ry, .16, (EI, T, EI, T))},
    speer={'*': speer66, 'spear_1': lambda k, H: speer66(k, H, 1.08, 1.15, T), 'rider': lambda k, H: speer66(k, H, 1.05, 1.), 'rider_1': lambda k, H: speer66(k, H, 1.15, 1.05, T)}, klinge={'*': schwert66, 'sword_1': lambda k, H: schwert66(k, H, 1.15)}, lanze=lambda k, H: speer66(k, H, 1.3, 1.15, T),
    bogen={'*': dict(L=.32, wood=0x6a4030, rec=True, tip=GO), 'archer': dict(L=.3, wood=0x8a5a34, rec=True, tip=KOR), 'xbow': dict(L=.29, wood=0x2f2826, rec=True, tip=LAM)}, signal=yakhorn, stab=stab66, linke={'healer': kraeuter, '*': NIE}, fahne=fahne66, bombe=steintopf,
    gewehr={'gunner': dict(L=.66, r=.018, metal=0x6e6a66), 'musk': dict(L=.78), 'skirm': dict(L=.88, lunte=False), 'drag': dict(L=.58, r=.015)},
    fass=lambda k: (lat(k, [(.08, 0), (.13, .06), (.135, .15), (.1, .22), (.06, .25)], [LED, T, LED, LED2], 9, cap=0x1a1210), funke(k, LUNTE)),
    ross={'*': pony66, 'scout': lambda k: pony66(k, 0xc9a878, 0x4a3628, sattel=False), 'rider': lambda k: pony66(k, 0x6a4632, 0x211815), 'rider_1': lambda k: pony66(k, 0xa99a8a, 0x4a423e), 'knight': lambda k: (pony66(k, 0x4a342a, 0x1a1412, decke_=False, quaste=False), decke(k, LANG, .23, T, SAF), brust(k, EI, .26, .315, False), rosskopf(k, EI, EI2, None))[0], 'drag': lambda k: pony66(k, 0x9a6238, 0xe4d4b4)},
    sitz={'*': (DU2, WO2), 'rider': (DU, LED2), 'rider_1': (T, LED2), 'knight': (EI2, LED2), 'drag': (WO, LED2)})
def tragkorb(k):
    """Hoher Tragkorb mit Dung- oder Gerstenlast"""
    lat(k, [(.06, .14), (.09, .34), (.094, .355)], [WEI, tint(WEI, 1.15)], 7, (0, 0, -.155), cap=0x8a6a3a); [k.ball(c, (x, .37, -.155 + z), (.04, .035, .04), 0) for x, z, c in ((.035, .02, 0xd8bc6c), (-.04, .01, 0xc4a452), (.0, -.035, 0xd8bc6c))]; strap(k, 1, LED2, .02, f=1.04, back=False)
G66 = globals()
# ====================================================================== eigene Einheit: Lamellenreiter
def f66kopf(k):
    """Geschlossener Helm: nur die Augen frei"""
    helm66(k, 'a', EI, GO, T, .24, False); lat(k, [(.1, .425), (.106, .47), (.1, .505)], [EI2, EI], 8, (0, 0, -.004), PI / 8, cap=False); nackentuch(k, EI2, .56, .165, .102, .15, .03, 6, .55)
def f66rumpf(k): lamellen(k, 1.1, T, EI3, EI2, gurt=GO); schulter(k, EI, (.075, .042, .08), 1.06); lat(k, [(.134, .118), (.15, .1), (.14, .15)], T, 8, s=(1, 1, .82), cap=False, m='t')
def f66ross(k): pony66(k, 0x3f2d26, 0x1a1412, decke_=False, dick=1.02); rosspanzer(k, .155, (EI, EI2, EI, EI2)); rosskopf(k, EI, EI2, T); decke(k, [(-.17, .142, .625), (.1, .142, .625)], .4, T, GO); return SY
from eigen import Neu
u_f66 = figur(Neu(V66, {'*': 'knight'}, rumpf=f66rumpf, kopf=f66kopf, arm=LA(T, 'a', 1.1, EI3), ross=f66ross, schild=lambda k, p, ry: None, sitz=(EI, EI2), ruecken=lambda k: wimpel66(k, 4, .52, (T, SAF, T, WO), 1.15), lanze=lambda k, H: speer66(k, H, 1.45, 1.35, T)), 'knight')
def g66(k): turban66(k, 'b', T, WO, .24)
def fig(r): return figur(V66, 'archer' if r == 'xbow' else r) if r != 'xbow' else figur(Neu(V66, {'*': 'xbow'}), 'archer')      # Hornbogner statt Armbrust: Haltung archer (js/voelker_w3b.js BX)
ALL = {n: U(sparsam(fig(r), G66)) for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f66{'_1' if r.endswith('_1') else ''}"]} | {'u_f66': U(sparsam(u_f66, G66))} | spaete(V66, g66, GO, LED2, G66)
