# Trachten des Volkes 45 Pestärzte, siehe tracht.py: jeder trägt die lange, gebogene Schnabelmaske aus Leder mit runden, grün schimmernden Messingbrillen, dazu breite schwarze Hüte, Kapuzen oder eiserne Schnabelhelme,
# lange Mäntel mit gezackter Schulterpelerine, Handschuhe, Phiolen am Gürtel. Dunkle Pferde mit Schnabelhaube. Heilerin mit weißer Flügelhaube (nicht zu verwechseln mit dem Arzt der Venezianer).
# Dazu die eigene Einheit u_f45 (Pestdoktor) und Zubehör p_phiole, p_ratten (Gruppe v45).
from tracht import *
from neuvolk import spaete, sparsam
from schlank import kiste, perle, schlauch, stange, rohr
import spaet as SP
SCHW, SCHW2, GRAU, LED, LED2, LED3 = 0x37343d, 0x4c4854, 0x8c9189, 0x9a6540, 0x5a3c2a, 0xc08a56      # Mantel, Mantel hell, Grau, Schnabelleder, dunkles und helles Leder
WE, KN, GELB, VIO, MOOS, MES = 0xf2eddc, 0xd9cda8, 0xe6c23c, 0x7c5a9c, 0x5f7a48, 0xc79a48              # Leinen, Knochenweiß, Seuchengelb, Lavendel, Moosgrün, Messing
EIS, EIS2, HO, HO2, RAT, ROSA = 0x8f979c, 0x676e75, 0x7a5a3c, 0x4d3829, 0x7b6a5e, 0xe0a79a
SUD, SUD2, LILA = 0x62cf46, 0xa6ec72, 0xa468e0                                                        # grüner Sud, heller Schein, violette Tinktur
H45 = 0xd9b89a
# ---------- Zeichen und kleine Dinge ----------
MASKE = [[(.42, .23), (.42, .18), (-.44, .18), (-.44, .23), (-.3, .27), (-.21, .27), (-.17, .54), (.13, .5), (.17, .27)], [(-.21, .15), (.22, .15), (.36, .02), (.52, -.2), (.55, -.44), (.36, -.27), (.12, -.2), (-.02, -.27), (-.16, -.2), (-.23, -.04)]]
def maske_zeichen(k, w=.3, z=0., c=WE, auge=SUD, sx=1):
    """Zeichen des Volkes: Hut und Schnabelmaske von der Seite, um den Ursprung, Blick +z"""
    f = lambda P: (lambda Q: Q if sx > 0 else Q[::-1])([(x * w * sx, y * w, z) for x, y in P[::-1]]); [k.add(f(P), [tuple(range(len(P)))], c, mt(c), jit=0) for P in MASKE]
    k.add([(x, y, q + .004) for x, y, q in f([(.02 + math.sin(i / 6 * TAU) * .1, .0 + math.cos(i / 6 * TAU) * .1) for i in range(6)])], [tuple(range(6))], auge, 'g' if auge == SUD else mt(auge), jit=0)
def phiole45(k, p, s=1., c=SUD, n=6, rx=0., kork=True):
    """Bauchige Flasche, p = Boden"""
    k.st.append(k.st[-1] @ Matrix.Translation(p) @ Matrix.Rotation(rx, 4, 'X')); lat(k, [(.022 * s, 0), (.05 * s, .035 * s), (.044 * s, .078 * s), (.015 * s, .105 * s), (.015 * s, .14 * s)], [c, SUD2 if c == SUD else tint(c, 1.15), c, c], n, cap=False, m='g', jit=.02); k.add([(math.sin(i / n * TAU) * .022 * s, 0, math.cos(i / n * TAU) * .022 * s) for i in range(n)], [tuple(range(n))[::-1]], c, 'g', jit=0); kork and lat(k, [(.02 * s, .132 * s), (.017 * s, .165 * s)], LED3, 5, cap=LED3); k.st.pop()
def flaeschchen(k, p, c=SUD, s=1.):
    """Kleine Phiole am Gürtel: Achtflach mit Korken"""
    perle(k, c, p, .021 * s, 'g'); kiste(k, LED3, (p[0], p[1] + .014 * s, p[2]), (.014 * s, .022 * s, .014 * s))
def ratte(k, p, ry=0., s=1., c=RAT, rx=0., lauf=0., kopf=True, augen=True):
    """Freundliche Ratte, läuft nach +z; Länge rund .3, Höhe .1"""
    with k.at(p, ry, s, rx):
        V = [(-.018, .03, -.1), (.018, .03, -.1), (0, .07, -.09), (-.04, .022, -.03), (.04, .022, -.03), (0, .1, -.03), (-.03, .03, .05), (.03, .03, .05), (0, .085, .05), (0, .035, .13)]; k.add(V, [(0, 2, 1), (0, 3, 5, 2), (1, 2, 5, 4), (3, 6, 8, 5), (4, 5, 8, 7), (6, 9, 8), (7, 8, 9), (0, 1, 4, 3), (3, 4, 7, 6), (6, 7, 9)], c, jit=.05)
        [k.add([(e * .014, .078, .055), (e * .042, .083, .045), (e * .034, .118, .04), (e * .012, .108, .045)], [(0, 1, 2, 3), (3, 2, 1, 0)], ROSA, jit=.02) for e in (1, -1)]; perle(k, ROSA, (0, .037, .131), .009); augen and [k.add([(e * .021, .058, .082), (e * .016, .068, .078), (e * .013, .058, .097)], [(0, 1, 2) if e < 0 else (2, 1, 0)], 0x1c1614, jit=0) for e in (1, -1)]
        k.tube(ROSA, [(0, .045, -.095), (.03 * (1 if lauf >= 0 else -1), .025, -.16), (-.015, .045, -.23)], [.01, .008, .004], 3); [two(k, [(e * .03, .035, z), (e * .036, .035, z + .025), (e * .04, .0, z + .02 + q * lauf)], [(0, 1, 2)], tint(c, .8)) for e, z, q in ((1, .015, 1), (-1, .015, -1), (1, -.06, -1), (-1, -.06, 1))]
def kraut(k, p, C=(MOOS, VIO), n=3, l=.09):
    """Kräuterbündel, hängt ab p nach unten"""
    kiste(k, LED3, (p[0], p[1] - .02, p[2]), (.016, .02, .016)); [k.cone(C[i % len(C)], (p[0] + (i - (n - 1) / 2) * .02, p[1] - .015, p[2]), .008, -l * (1 - .1 * (i % 2)), 3) for i in range(n)]; [perle(k, C[(i + 1) % len(C)], (p[0] + (i - (n - 1) / 2) * .026, p[1] - .015 - l * .85, p[2]), .017) for i in range(n)]
# ---------- Kopf ----------
def kopf45(k, c=SCHW, h=.61):
    """Haube unter der Maske: kein Haar, keine Haut zu sehen"""
    lat(k, [(.05, .405), (.076, .45), (.088, .52), (.078, h - .035), (.045, h)], c, 8, (0, 0, -.006), PI / 8, cap=c, m=mt(c))
def maske45(k, c=LED, l=.2, glas=SUD, rand=MES, tief=.075, w=1., naht=None):
    """Schnabelmaske: Gesichtsplatte, langer Schnabel mit nach unten gebogener Spitze, runde Messingbrille"""
    O = [(-.066, .55, .05), (-.072, .49, .046), (-.045, .448, .056), (.045, .448, .056), (.072, .49, .046), (.066, .55, .05), (0, .578, .066)]; n = 7; g = lambda q, y, z: [(x * q * w, .5 + (yy - .5) * q + y, z) for x, yy, _ in O]
    A, B, C = [(x * w, y, z) for x, y, z in O], g(.6, -.008, .105), g(.33, -.02, .075 + l * .55)
    for P, Q, f in ((A, B, 1.), (B, C, 1.07)): k.add(P + Q, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], tint(c, f), jit=.03)
    k.add(C + [(0, .5 - tief, .075 + l)], [(i, (i + 1) % n, n) for i in range(n)], naht or tint(c, .8), jit=.02)
    for s in (1, -1):
        q = lambda r, z: [(s * .04 * w + math.sin(i / 6 * TAU) * r + s * (z - .08) * .35, .53 + math.cos(i / 6 * TAU) * r, z) for i in range(6)]; k.add(q(.031, .068) + q(.026, .1), [((i + 1) % 6, i, 6 + i, 6 + (i + 1) % 6) for i in range(6)], rand, jit=.02); k.add(q(.027, .1), [tuple(range(6))[::-1]], rand, jit=0); k.add(q(.019, .1025), [tuple(range(6))[::-1]], glas, 'g', jit=0)
def hut45(k, c=SCHW, band=T, r=.19, h=.1, m=LED, l=.2, tip=-.012, feder=None, dz=-.004):
    """Breiter flacher Hut des Pestarztes über der Maske"""
    kopf45(k, SCHW, .6); maske45(k, m, l); k.st.append(k.st[-1] @ Matrix.Translation((0, .578, -.03)) @ Matrix.Rotation(-.17, 4, 'X') @ Matrix.Translation((0, -.572, .03)))      # nach hinten geschoben: die Brille bleibt zu sehen
    krempe(k, .572, r, c, band, h, .094, c if c == T else tint(c, 1.12), 10, tip, dz); feder and two(k, [(-.09, .59, .0), (-.13, .69, -.03), (-.12, .78, -.1), (-.08, .8, -.17), (-.07, .69, -.08)], [(0, 1, 2, 3, 4)], feder, mt(feder)); k.st.pop()
def kapuze45(k, c=T, m=LED, l=.17, zipfel=.1, saum=None):
    """Spitze Kapuze mit Zipfel nach hinten, vorn offen für den Schnabel"""
    kopf45(k, SCHW, .585); maske45(k, m, l); n = 7; a0 = .72; A = [a0 + i * (TAU - 2 * a0) / n for i in range(n + 1)]; R = [(.155, .35, 0), (.112, .43, 0), (.108, .53, 0), (.088, .6, -.006)]; V = [(math.sin(a) * r, y, math.cos(a) * r * (1 if r > .1 else .95) - .006 + dz) for r, y, dz in R for a in A] + [(0, .66, -.05 - zipfel)]; q = n + 1
    two(k, V, [(j * q + i, j * q + i + 1, (j + 1) * q + i + 1, (j + 1) * q + i) for j in range(3) for i in range(n)] + [(3 * q + i, 3 * q + i + 1, 4 * q) for i in range(n)] + [(4 * q - 1, 3 * q, 4 * q)], c, mt(c))
    if saum: two(k, [V[q], V[2 * q], V[3 * q], (V[3 * q][0] + .012, V[3 * q][1] + .004, V[3 * q][2] + .014), (V[2 * q][0] + .016, V[2 * q][1], V[2 * q][2] + .014), (V[q][0] + .016, V[q][1], V[q][2] + .014)], [(0, 1, 4, 5), (1, 2, 3, 4)], saum, mt(saum)); two(k, [V[2 * q - 1], V[3 * q - 1], V[4 * q - 1], (V[4 * q - 1][0] - .012, V[4 * q - 1][1] + .004, V[4 * q - 1][2] + .014), (V[3 * q - 1][0] - .016, V[3 * q - 1][1], V[3 * q - 1][2] + .014), (V[2 * q - 1][0] - .016, V[2 * q - 1][1], V[2 * q - 1][2] + .014)], [(0, 1, 4, 5), (1, 2, 3, 4)], saum, mt(saum))
def helm45(k, c=EIS, busch_=None, spitz=.7, kette=True, l=.17):
    """Schnabelhelm: Beckenhaube mit eisernem Schnabelvisier"""
    lat(k, [(.092, .425), (.102, .48), (.1, .56), (.078, .63), (.012, spitz)], [c, c, c, tint(c, 1.1)], 8, (0, 0, -.008), PI / 8, cap=False); maske45(k, tint(c, 1.12), l, naht=EIS2, w=1.12); kette and lat(k, [(.142, .36), (.108, .405), (.094, .45)], EIS2, 8, s=(1, 1, .9), cap=False)
    if busch_: two(k, [(0, spitz - .02, -.01), (-.03, spitz + .1, -.06), (0, spitz + .13, -.15), (.03, spitz + .06, -.22), (0, spitz - .1, -.16)], [(0, 1, 2, 3, 4)], busch_, mt(busch_)); two(k, [(0, spitz - .02, .0), (.04, spitz + .06, -.05), (.03, spitz + .05, -.17), (-.03, spitz - .06, -.17), (-.04, spitz + .05, -.06)], [(0, 1, 2, 3, 4)], busch_, mt(busch_))
def zylinder45(k, c=T, band=GELB, m=SCHW2):
    """Hoher, nach oben breiterer Hut der Leibwache, leicht geknickt"""
    kopf45(k); maske45(k, m, .22, naht=EIS); lat(k, [(.145, .562), (.096, .575)], SCHW, 10, (0, 0, -.004), cap=False); k.add([(math.sin(i / 10 * TAU) * .145, .561, math.cos(i / 10 * TAU) * .145 - .004) for i in range(10)], [tuple(range(10))[::-1]], SCHW)
    lat(k, [(.094, .572), (.096, .61)], band, 9, (0, 0, -.004), cap=False, m=mt(band)); lat(k, [(.095, .608), (.09, .7)], c, 9, (0, 0, -.004), cap=False, m=mt(c)); lat(k, [(.09, .7), (.108, .815), (.1, .825)], c, 9, (0, 0, -.012), cap=c, m=mt(c))
def fluegelhaube45(k):
    """Heilerin: weiße Haube mit zwei weit ausladenden Leinenflügeln über der Ledermaske"""
    lat(k, [(.05, .405), (.08, .45), (.097, .53), (.09, .59), (.05, .625)], WE, 8, (0, 0, -.01), PI / 8, cap=WE); maske45(k, LED3, .17, naht=LED2)
    for s in (1, -1): two(k, [(s * .02, .625, .06), (s * .12, .7, .045), (s * .27, .665, .0), (s * .245, .63, -.09), (s * .11, .66, -.1), (s * .02, .62, -.07), (s * .09, .57, .04), (s * .085, .56, -.075)], [(0, 1, 4, 5), (1, 2, 3, 4), (0, 6, 1), (1, 6, 2), (2, 6, 7, 3), (3, 7, 4), (4, 7, 5)], WE)
    lat(k, [(.102, .562), (.1, .59)], T, 8, (0, 0, -.01), PI / 8, cap=False, m='t'); two(k, [(-.075, .58, -.085), (.075, .58, -.085), (.1, .38, -.13), (-.1, .38, -.13)], [(0, 1, 2, 3)], T, 't')
# ---------- Rumpf ----------
def pel45(k, c=SCHW, r=.158, y0=.325, n=8, saum=None):
    """Schulterpelerine mit Zackensaum"""
    P = lambda i, q, y: (math.sin(i / n * TAU) * q, y, math.cos(i / n * TAU) * q * .88); k.add([P(i, r, y0 + (.0 if i % 2 else .03)) for i in range(n)] + [P(i, r * .9, y0 + .06) for i in range(n)] + [P(i, .056, .448) for i in range(n)], [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in (0, 1) for i in range(n)], c, mt(c), jit=.03)
    saum and [perle(k, saum, P(i, r, y0 + .004), .014) for i in range(1, n, 2)]
def mantel45(k, c=SCHW, vorn=T, w=1., gurt_=LED2, knopf=MES, lang=True):
    """Langer Arztmantel; vorn = Bahn unter dem offenen Mantel"""
    torso(k, c, mt(c), c, mt(c), gurt_, w, lang); y, z = (.052, .126) if lang else (.117, .108)
    if vorn: k.add([(-.062 * w, y, z * w), (.062 * w, y, z * w), (.03 * w, .235, .082 * w), (-.03 * w, .235, .082 * w)], [(0, 1, 2, 3)], vorn, mt(vorn), jit=.02); k.add([(-.03 * w, .24, .084 * w), (.03 * w, .24, .084 * w), (.022 * w, .42, .0785 * w), (-.022 * w, .42, .0785 * w)], [(0, 1, 2, 3)], vorn, mt(vorn), jit=.02)
    if knopf: buttons(k, .036 * w, .27, 3, .083 * w, knopf, .045)
def rock45(k, c=T, w=1., gurt_=LED2, schuerze_=None): torso(k, c, mt(c), c, mt(c), gurt_, w, False); schuerze_ and schuerze(k, schuerze_, .13, .2, .085, .112)
def harnisch45(k, c=EIS, w=1.05, rand=MES):
    lat(k, [(.1 * w, .235), (.114 * w, .31), (.11 * w, .375), (.062, .42)], [c, c, tint(c, 1.08)], 8, ph=PI / 8, s=(1, 1, .86), cap=False); lappen(k, tint(c, .9), 6, w, .07, .0, .238); k.add([(-.008, .25, .099 * w), (.008, .25, .099 * w), (.02, .385, .098 * w), (-.02, .385, .098 * w)], [(0, 1, 2, 3)], rand, jit=0)
def phiolengurt(k, C=(SUD, LILA, GELB), n=6, w=1., hinten=False):
    """Gürtel voller Phiolen rundum (vorn die Schnalle frei)"""
    A = [(.62 + i * (TAU - 1.24) / (n - 1)) if hinten else (.55 + (i // 2) * .52) * (1 if i % 2 else -1) for i in range(n)]; [flaeschchen(k, (math.sin(a) * .122 * w, .212, math.cos(a) * .102 * w), C[i % len(C)]) for i, a in enumerate(A)]
def umhang45(k, c=T, l=.3, w=.125): cape(k, c, mt(c), l, w, flare=1.4)
# ---------- Schilde und Waffen ----------
def schild45(k, p, ry, r=.13, rand=EIS2, zeichen_=True):
    """Runder Holzschild mit Maskenzeichen"""
    rund(k, p, ry, r, (T,), rand, None, 9, .02)
    if zeichen_:
        with k.at(p, ry): maske_zeichen(k, r * 1.25, .024)
def turm45(k, p, ry, s=1., rand=EIS):
    """Hoher Schild, oben gerundet, mit Sehschlitz und Maskenzeichen"""
    form(k, p, ry, [(-.1 * s, .12 * s), (-.105 * s, -.14 * s), (0, -.2 * s), (.105 * s, -.14 * s), (.1 * s, .12 * s), (.05 * s, .18 * s), (-.05 * s, .18 * s)], T, rand, 1.1, .03, LED2)
    with k.at(p, ry): maske_zeichen(k, .17 * s, .033)
def pike45(k, H, L=.95, s=1., wimpel=None, gabel=False):
    """Räucherspieß: Klinge mit kleinem Räucherkorb darunter; gabel = zweizinkige Heugabel der Seuchenwache"""
    b, a = schaft(k, H, L, -.26, HO2, .0125)
    if gabel: [klinge_(k, b, a, [(q * .008, -.02), (q * .05 * s, .03), (q * .04 * s, .17 * s), (q * .028 * s, .04), (0, .0)][::int(q)], EIS, .012) for q in (1, -1)]
    else: klinge_(k, b, a, [(-.012, -.03), (.012, -.03), (.04 * s, .05 * s), (0, .2 * s), (-.04 * s, .05 * s)], 0xc7ced2, .014)
    k.cone(T, (b[0], b[1] - .02, b[2] - .003), .032, -.09, 6, m='t')
    if wimpel: two(k, [(b[0], b[1] - .1, b[2] - .01), (b[0], b[1] - .26, b[2] - .025), (b[0] - .01, b[1] - .16, b[2] - .25)], [(0, 1, 2)], wimpel, mt(wimpel))
def stockdegen(k, H, L=.36, ang=.5, s=1.):
    """Stockdegen: schmale Klinge, Griff als Vogelkopf"""
    with k.at(H, 0, s, ang), k.at((0, 0, 0), .75):
        k.add([(-.007, .03, -.018), (.007, .03, -.018), (.007, .03, .018), (-.007, .03, .018), (0, L * 1.18, 0)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], 0xdfe5e8, jit=.02); kiste(k, MES, (0, .02, 0), (.026, .02, .1), ohne=()); stange(k, LED2, (0, -.05, 0), (0, .03, 0), .014, 4); perle(k, MES, (0, -.062, 0), .026); k.cone(MES, (0, -.06, .012), .014, .07, 4, (2.0, 0, 0))
def schwert45(k, H, L=.42, ang=.5): swordw(k, H, L, .05, 0xdfe5e8, MES, ang)
def glocke45(k, H):
    """Handglocke des Seuchenboten"""
    x, y, z = H; stange(k, HO2, (x, y - .05, z), (x, y + .07, z + .02), .015, 5); lat(k, [(.07, .0), (.05, .035), (.042, .09), (.015, .115)], MES, 8, (x, y - .165, z), cap=False); k.add([(x + math.sin(i / 8 * TAU) * .066, y - .163, z + math.cos(i / 8 * TAU) * .066) for i in range(8)], [tuple(range(8))[::-1]], 0x4a3820); perle(k, EIS2, (x, y - .175, z), .018); two(k, [(x, y + .07, z + .02), (x, y + .01, z), (x - .02, y - .05, z - .17), (x - .01, y + .05, z - .13)], [(0, 1, 2, 3)], T, 't')
def laterne45(k, H): x, y, z = H; k.rod(EIS2, (x, y, z), (x, y - .05, z + .01), .006, 3); kiste(k, SUD2, (x, y - .16, z + .01), (.05, .08, .05), m='g', ohne=()); k.cone(EIS2, (x, y - .085, z + .01), .045, .04, 4, ph=PI / 4); kiste(k, EIS2, (x, y - .17, z + .01), (.06, .014, .06), ohne=())
def heilstab(k, H):
    """Stab mit Kräuterstrauß, Schale und Heilerlicht"""
    x, y, z = stab_(k, H, .64, c=HO); licht(k, (x, y + .055, z), .05); lat(k, [(.012, -.03), (.05, .0), (.055, .025)], MES, 6, (x, y, z), cap=False); [two(k, [(x, y - .02, z), (x + math.sin(a) * .05, y - .05, z + math.cos(a) * .05), (x + math.sin(a) * .1, y - .02, z + math.cos(a) * .1), (x + math.sin(a) * .05, y + .005, z + math.cos(a) * .05)], [(0, 1, 2, 3)], c, mt(c)) for a, c in ((.5, MOOS), (2.6, MOOS), (4.7, T))]
def korb45(k, H): x, y, z = H; lat(k, [(.035, -.075), (.062, -.01), (.066, .005)], LED3, 7, (x, y - .02, z + .03), cap=0x4a5a34); [perle(k, c, (x + a, y + .0, z + .03 + b), .026) for a, b, c in ((.025, .02, VIO), (-.02, -.015, GELB))]
def fahne45(k, H):
    """Banner: Tuch in Spielerfarbe mit Maskenzeichen, gelber Saum mit Zacken, zwei Kräuterbündel an der Querstange"""
    x, y, z = mast_(k, H, 1.22, c=HO2, knauf=MES); y -= .06; stange(k, HO2, (x - .5, y + .012, z + .03), (x + .06, y + .012, z + .03), .012, 4, anfang=True, ende=True); C = [(-.48, 0), (-.24, .03), (.0, .0)]; h = .5
    for (a, za), (b, zb) in zip(C, C[1:]): two(k, [(x + a, y, z + .03), (x + b, y, z + .03), (x + b, y - h, z + .03 + zb), (x + a, y - h, z + .03 + za)], [(0, 1, 2, 3)], T, 't')
    for i in range(4): a = -.48 + .12 * i; two(k, [(x + a, y - h, z + .035), (x + a + .12, y - h, z + .035), (x + a + .06, y - h - .11, z + .045)], [(0, 1, 2)], GELB if i % 2 else T, mt(GELB if i % 2 else T))
    for e in (1, -1):
        with k.at((x - .24, y - .24, z + .035 + e * .03 + (.012 if e > 0 else 0)), 0 if e > 0 else PI): maske_zeichen(k, .34, 0, WE, SUD, 1 if e > 0 else -1)
def pustel(k, H): phiole45(k, (H[0], H[1] - .1, H[2] + .035), 1.05)
def raeuchertopf(k, H, s=1.):
    """Räuchertopf an drei Ketten: durchbrochene Messingkugel mit grüner Glut"""
    x, y, z = H; [k.rod(EIS2, (x, y - .02, z), (x + math.sin(a) * .045 * s, y - .1, z + .02 + math.cos(a) * .045 * s), .005, 3) for a in (0, 2.1, 4.2)]; lat(k, [(.024 * s, -.19), (.06 * s, -.145), (.062 * s, -.115), (.03 * s, -.075), (.01 * s, -.06)], [MES, SUD, T, MES], 7, (x, y, z + .02), cap=False, m=None); k.ball(SUD2, (x, y - .13, z + .02), .056 * s, 0, m='g')
def armbrust45(k, H, s=1.):
    """Armbrust, auf dem Bolzen sitzt eine kleine Phiole"""
    with k.at((H[0] - .02, H[1] + .03, H[2]), 0, s):
        kiste(k, HO2, (0, -.02, .05), (.036, .045, .38), ohne=()); kiste(k, T, (0, -.024, .06), (.043, .053, .06), m='t', ohne=()); k.tube(EIS2, [(-.23, .02, .1), (-.12, .02, .2), (0, .02, .225), (.12, .02, .2), (.23, .02, .1)], .017, 4); [k.rod(0xf2ede0, (q * .23, .02, .1), (0, .032, .0), .0045, 3) for q in (1, -1)]; k.rod(0xd9c08a, (0, .036, .0), (0, .036, .27), .008, 3); perle(k, SUD, (0, .038, .285), .028, 'g'); k.cone(EIS, (0, .038, .3), .012, .05, 4, (PI / 2, 0, 0))
def koecher45(k, n=4): kiste(k, LED2, (.115, .13, -.02), (.05, .13, .085), (.12, 0, 0), ohne=()); [perle(k, SUD if i % 2 else LILA, (.115, .275, -.045 + i * .024), .015, 'g') for i in range(n)]
# ---------- Reittiere ----------
def ross45(k, c=0x4a434a, mane=0x1f1b20, lang=False, haube=LED, saum=GELB, **kw):
    """Dunkles Pferd mit Decke in Spielerfarbe und lederner Schnabelhaube mit Brille"""
    pferd(k, c, mane, **kw)
    if lang: k.st.append(k.st[-1] @ Matrix.Diagonal((1, 1.05, 1, 1))); decke(k, [(-.33, .118), (-.24, .144), (-.04, .137), (.18, .138), (.305, .102)], .2, T, saum, T); k.st.pop(); brust(k, T, .26, .33)
    else: decke(k, SATTEL, .28, T, saum, T)
    if haube:
        k.rod(haube, (0, .742, .33), (0, .672, .49), .0705, 6, .74); k.cone(tint(haube, .85), (0, .678, .475), .05, .13, 6, (PI / 2 + .75, 0, 0))
        for s in (1, -1): q = lambda r, o: [(s * o, .735 + math.cos(i / 6 * TAU) * r, .378 + math.sin(i / 6 * TAU) * r) for i in range(6)]; F = tuple(range(6)); F = F[::-1] if s > 0 else F; k.add(q(.03, .069), [F], MES, jit=0); k.add(q(.021, .073), [F], SUD, 'g', jit=0)
    zaum(k, MES if lang else LED2); gurt(k, saum, MES if lang else None, 3); return SY
# ---------- Tracht ----------
bn = lambda c=SCHW, s=LED2, w=.92, wd=None: lambda k: hose(k, c, s, w, wd)
zi = lambda *f: lambda k, s, E, H: [g(k, s, E, H) for g in f]
AR = lambda c=T, f=LED, st=None, w=1.: a_(c, f, w, stulpe(st, 1.12, .3, .82) if st else None)
PL = lambda c=EIS: a_(T, EIS2, 1.04, zi(stulpe(c, 1.14, .15, .85), oberarm(c, 1.02, .55, .85)))
V45 = Volk(45, H45,
    bein={'*': bn(), 'worker': bn(GRAU, LED2, .9), 'spear_1': bn(SCHW, EIS2, .98, EIS), 'sword_1': bn(SCHW2, EIS2, 1., EIS), 'archer': bn(MOOS), 'healer': bn(WE, LED2), 'keg': bn(GRAU, LED2, 1.05), 'skirm': bn(MOOS), 'gunner': bn(SCHW, LED2, 1.05)},
    arm={'*': AR(), 'worker': AR(WE, LED), 'worker_1': AR(T, LED3, WE), 'scout': AR(T, LED, SCHW), 'spear': AR(SCHW, LED, T), 'spear_1': PL(), 'sword': AR(SCHW, LED, T), 'sword_1': PL(), 'archer': AR(T, LED, MOOS), 'archer_1': AR(SCHW, LED, T), 'xbow': AR(T, SCHW2, SCHW), 'rider': AR(T, LED), 'rider_1': PL(), 'knight': a_(EIS, EIS2, 1.06, oberarm(MES)), 'healer': AR(WE, LED3, T, 1.05), 'banner': AR(SCHW, WE, T, 1.04), 'gunner': AR(T, SCHW2, LED), 'musk': AR(SCHW, LED, T, 1.03), 'skirm': AR(MOOS, LED, T), 'gren': AR(T, LED, LED2, 1.05), 'drag': AR(T, LED, GELB), 'keg': AR(WE, LED, T, 1.05)},
    rumpf={'*': lambda k: (mantel45(k), pel45(k)),
           'worker': lambda k: (rock45(k, T, .99, ROPE, LED), pel45(k, T, .15, .335)), 'worker_1': lambda k: (rock45(k, T, 1.03, LED2, WE), pel45(k, SCHW, .15, .335), flaeschchen(k, (.108, .205, .07), SUD), flaeschchen(k, (-.108, .205, .07), LILA)),
           'scout': lambda k: (mantel45(k, T, SCHW, 1., knopf=None, lang=False), pel45(k, SCHW, .15)), 'spear': lambda k: (mantel45(k, T, None, 1., LED2, None), pel45(k, SCHW)), 'spear_1': lambda k: (mantel45(k, T, None, 1.02, LED2, None), harnisch45(k, EIS, 1.05), schulter(k, EIS, (.064, .046, .072))),
           'sword': lambda k: (mantel45(k, SCHW, T, 1.02), pel45(k, T, .155)), 'sword_1': lambda k: (mantel45(k, T, None, 1.04, LED2, None), harnisch45(k, EIS, 1.08), schulter(k, tint(EIS, 1.1), (.07, .05, .078))), 'archer': lambda k: (rock45(k, T, 1., LED2), lappen(k, MOOS, 6, 1., .08, .004, .235)), 'archer_1': lambda k: (mantel45(k, T, None, 1.02, LED2, None), pel45(k, SCHW, .152, .335), phiolengurt(k, (SUD, SUD, LILA), 3)),
           'xbow': lambda k: (mantel45(k, T, None, 1.02, LED2, None), pel45(k, SCHW, .152, .335)), 'rider': lambda k: (rock45(k, SCHW, 1.), pel45(k, T, .16, .315)), 'rider_1': lambda k: (rock45(k, T, 1.03), harnisch45(k, EIS, 1.05)), 'knight': lambda k: (rock45(k, T, 1.04), harnisch45(k, EIS, 1.09), schulter(k, tint(EIS, 1.1), (.072, .052, .08))),
           'healer': lambda k: (mantel45(k, WE, None, 1.03, T, None), k.add([(-.075, .055, .1285), (.075, .055, .1285), (.05, .235, .088), (-.05, .235, .088)], [(0, 1, 2, 3)], T, 't', jit=.02), pel45(k, T, .15, .335)), 'banner': lambda k: (mantel45(k, SCHW, T, 1.05), pel45(k, T, .165, .32, 8, GELB)),
           'gunner': lambda k: (mantel45(k, T, None, 1.04, LED2, None), schuerze(k, LED2, .13, .17, .075, .118), pel45(k, SCHW, .152, .335)), 'musk': lambda k: (mantel45(k, T, SCHW, 1.04, LED2), pel45(k, SCHW, .152, .335), strap(k, 1, GELB, .026, f=1.02)), 'skirm': lambda k: (rock45(k, T, 1., LED2), strap(k, 1, LED2, .024), flaeschchen(k, (.1, .205, .075), SUD)), 'gren': lambda k: (mantel45(k, T, None, 1.06, LED2, None), schuerze(k, LED, .14, .17, .075, .122), strap(k, 1, LED2, .036), [flaeschchen(k, (x, y, .108), c, 1.1) for x, y, c in ((.05, .345, SUD), (.0, .3, GELB), (-.05, .255, SUD))]),
           'drag': lambda k: (mantel45(k, T, SCHW, 1.02, lang=False), pel45(k, SCHW, .152, .335), strap(k, 1, GELB, .024, f=1.02)), 'keg': lambda k: (rock45(k, T, 1.05, LED2, LED), pel45(k, T, .15, .335))},
    kopf={'*': lambda k: hut45(k), 'worker': lambda k: kapuze45(k, T, LED3, .13), 'worker_1': lambda k: hut45(k, 0xcdb478, T, .175, .075, LED3, .14), 'scout': lambda k: hut45(k, SCHW, T, .18, .09, LED, .19, -.012, GELB), 'spear': lambda k: kapuze45(k, T, LED, .19, .08, GELB), 'spear_1': lambda k: helm45(k, EIS, None), 'sword': lambda k: hut45(k, SCHW, T, .165, .13, LED2, .19), 'sword_1': lambda k: helm45(k, EIS, T, .7),
          'archer': lambda k: kapuze45(k, MOOS, LED3, .15, .13, T), 'archer_1': lambda k: hut45(k, MOOS, T, .165, .1, KN, .17, -.02, T), 'xbow': lambda k: hut45(k, SCHW, T, .165, .07, LED, .17), 'rider': lambda k: hut45(k, SCHW, T, .17, .08, KN, .2, -.01, T), 'rider_1': lambda k: helm45(k, EIS, None), 'knight': lambda k: helm45(k, tint(EIS, 1.1), T, .72), 'healer': fluegelhaube45, 'banner': lambda k: hut45(k, SCHW, GELB, .19, .12, WE, .22, -.012, T),
          'gunner': lambda k: kapuze45(k, SCHW, EIS, .15, .05, T), 'musk': lambda k: hut45(k, SCHW, T, .19, .085, LED, .2), 'skirm': lambda k: kapuze45(k, MOOS, LED2, .17, .16, GELB), 'gren': lambda k: kapuze45(k, SCHW, LED, .16, .04, GELB), 'drag': lambda k: hut45(k, SCHW, GELB, .165, .08, LED2, .18), 'keg': lambda k: kapuze45(k, T, SCHW2, .13, .03)},
    ruecken={'*': lambda k: None, 'worker': lambda k: (lat(k, [(.05, .2), (.07, .34), (.074, .36)], LED3, 7, (0, 0, -.16), cap=0x5a7a3c), [perle(k, c, (x, .372, -.16 + z), .026) for x, z, c in ((.03, .02, VIO), (-.03, -.01, MOOS), (0, -.035, GELB))]), 'spear': lambda k: umhang45(k, T, .24, .11), 'spear_1': lambda k: umhang45(k, T, .28), 'sword': lambda k: umhang45(k, SCHW, .3), 'sword_1': lambda k: umhang45(k, T, .3, .13), 'archer': lambda k: quiver(k, 3), 'archer_1': lambda k: (quiver(k, 3), umhang45(k, T, .24, .11)), 'xbow': koecher45, 'rider': lambda k: umhang45(k, T, .24), 'rider_1': lambda k: umhang45(k, T, .22), 'knight': lambda k: umhang45(k, SCHW, .25, .13), 'banner': lambda k: umhang45(k, SCHW, .32, .13), 'musk': lambda k: umhang45(k, T, .24, .11), 'gunner': lambda k: tasche(k, LED), 'skirm': lambda k: umhang45(k, T, .26, .12), 'healer': lambda k: None},
    schild={'*': lambda k, p, ry: schild45(k, p, ry), 'spear_1': lambda k, p, ry: turm45(k, p, -.35, 1.05), 'sword': lambda k, p, ry: schild45(k, p, -.35, .115, MES), 'sword_1': lambda k, p, ry: turm45(k, p, -.35, .95, MES), 'rider': lambda k, p, ry: schild45(k, p, ry, .12, LED2, False), 'knight': lambda k, p, ry: form(k, p, ry, WAPPEN(.095, .14), T, MES, 1.1, .03, LED2)},
    speer={'*': lambda k, H: pike45(k, H, .92, 1., None, True), 'spear_1': lambda k, H: pike45(k, H, 1.03, 1.15, GELB), 'rider': lambda k, H: pike45(k, H, 1.1, 1., T), 'rider_1': lambda k, H: pike45(k, H, 1.2, 1.1, GELB)}, klinge={'*': stockdegen, 'sword_1': schwert45}, lanze=lambda k, H: pike45(k, H, 1.3, 1.25, T),
    bogen=dict(L=.29, wood=HO2, rec=True, tip=SUD), armbrust=armbrust45, signal=glocke45, stab=heilstab, linke={'healer': korb45, '*': lambda k, H: None}, fahne=fahne45, bombe=pustel,
    gewehr={'gunner': dict(L=.44, r=.028, stock=HO2, metal=MES), 'musk': dict(L=.8, r=.015, stock=HO2, metal=0x5f656c), 'skirm': dict(L=.68, r=.013, stock=HO), 'drag': dict(L=.44, r=.018, stock=HO2, metal=MES)},
    fass=lambda k: (k.st.append(k.st[-1] @ Matrix.Diagonal((.74, .74, .74, 1))), cask(k, (0, 0, 0), 1, HO, LED2, EIS2), lat(k, [(.149, .1), (.149, .16)], T, 8, cap=False, m='t'), lat(k, [(.05, .33), (.055, .345)], SUD, 6, cap=SUD, m='g'), k.st.pop(), funke(k, LUNTE)),
    ross={'*': ross45, 'scout': lambda k: ross45(k, 0x5a5058, 0x241f26, sock=0xb8b2ac, haube=None), 'rider': lambda k: ross45(k, 0x433c44, 0x1c181d), 'rider_1': lambda k: ross45(k, 0x3a363e, 0x18151a, haube=EIS), 'knight': lambda k: ross45(k, 0x302c34, 0x15121a, True, EIS), 'drag': lambda k: ross45(k, 0x5c4a42, 0x231b18, haube=LED2)},
    sitz={'*': (SCHW, LED2), 'rider_1': (EIS2, EIS2), 'knight': (EIS, EIS2), 'drag': (GRAU, LED2)})
G45 = globals()
# ====================================================================== eigene Einheit: Pestdoktor
class Doktor:
    """u_f45: breiter schwarzer Hut, langer schwarzer Mantel, Pelerine und Mantelbahn in Spielerfarbe, langer Schnabel, Gürtel voller Phiolen, die grüne Phiole in der Hand"""
    flinte = None; gewehrschuetzen = False; nr = 45; haut = H45
    def __call__(s, feld, r, k, *a): f = s.F.get(feld); return f(k, *a) if f else V45(feld, r, k, *a)
    F = dict(bein=bn(SCHW, SCHW2, 1.), arm=a_(SCHW, LED, 1.05, stulpe(T, 1.16, .3, .8)), kopf=lambda k: hut45(k, SCHW, T, .215, .105, LED, .25, -.018),
             rumpf=lambda k: (mantel45(k, SCHW, T, 1.07, LED2), pel45(k, T, .175, .315, 8, MES), phiolengurt(k, (SUD, LILA, SUD, GELB), 8, 1.08, True), strap(k, 1, LED2, .024, f=1.12, o=.004), [flaeschchen(k, (x, y, .112), c) for x, y, c in ((.03, .3, LILA), (-.035, .262, SUD))]),
             ruecken=lambda k: (umhang45(k, SCHW, .33, .13), kiste(k, LED, (0, .22, -.15), (.15, .12, .06), ohne=()), [kiste(k, LED2, (x, .216, -.15), (.018, .128, .068), ohne=()) for x in (-.045, .045)]),
             bombe=lambda k, H: phiole45(k, (H[0], H[1] - .105, H[2] + .045), 1.35), linke=lambda k, H: flaeschchen(k, (H[0] + .005, H[1] + .035, H[2] + .025), LILA, 1.5))
def p_phiole(k): k.cull = False; phiole45(k, (0, -.105, 0), 1.3, n=8)
def p_ratten(k): [ratte(k, p, ry, s, c, 0, l) for p, ry, s, c, l in (((0, 0, .26), .05, 1.12, RAT, .035), ((-.22, 0, .1), .22, 1., 0x5f5450, -.035), ((.23, 0, .06), -.18, 1.02, 0x94816e, -.035), ((.02, 0, -.1), -.1, 1.05, 0x6e6058, .035), ((-.2, 0, -.2), .12, .92, 0xa8988a, .035))]
ALL = {n: U(sparsam(figur(V45, r), G45)) for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f45{'_1' if r.endswith('_1') else ''}"]} | {'u_f45': U(sparsam(figur(Doktor(), 'gren'), G45)), 'p_phiole': U(p_phiole), 'p_ratten': U(p_ratten)} | spaete(V45, zylinder45, EIS, GELB, G45)
