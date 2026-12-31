# Trachten des Volkes 48 Atlanter, siehe tracht.py: leicht bläuliche Haut, Flossenohren, Haare wie Seetang und Korallen. Helme aus Muscheln, Schneckenhäusern und Flossenkämmen, Schuppenröcke in Spielerfarbe,
# Brustplatten aus gerippten Muscheln, Schwimmhautfüße. Waffen: Dreizacke, Narwalstäbe, Sägefischklingen, Kristallklingen, Druckwasserbüchsen mit leuchtendem Kristall. Pferde mit Flossenmähne und Schuppen.
# Dazu die eigene Einheit u_f48 (Dreizackwächter) sowie p_strahl und p_welle (Gruppe v48).
from tracht import *
from neuvolk import spaete, sparsam
from schlank import kiste, perle, schlauch, stange, rohr
import spaet as SP
H48, H48B = 0xb4d5e0, 0x94bfd0                                          # Haut, etwas dunkler
KALK, KALK2, PERL, PERL2, ROSE = 0xf3e9d6, 0xd8c8ab, 0xf4eef2, 0xd9d3e6, 0xf0c4c8              # Muschelkalk hell und dunkel, Perlmutt hell und violett, Perlmutt rosig
KOR, KOR2, TANG, TANG2, TIEF = 0xf0735c, 0xf6a48c, 0x3f8f6c, 0x6fb884, 0x24566a                      # Koralle, helle Koralle, Seetang, heller Tang, Tiefseeblau
KRI, KRI2, MESS, MESS2, SAND48 = 0x4fe6de, 0xb4fbf2, 0xd9a94c, 0x9c7432, 0xe6d29a                   # Kristall, heller Schein, Goldbronze, dunkle Bronze, Sand
WASS, WASS2 = 0x56b9e0, 0xa9e4f4
P2 = lambda a, r, y=0.: (math.sin(a) * r, y, math.cos(a) * r)
# ---------- Grundformen ----------
def muschel(k, p, R, n=4, a=1.75, C=(T, PERL), ry=0., rx=0., rz=0., tief=.16, nabe=.2, zack=.1, ohren=True, seiten=2):
    """Kammmuschel: n Rippen fächern sich aus der Nabe auf, Rand gewellt. p = Nabe, wächst nach +y, gewölbt nach +z; C = Farben der Rippen reihum; seiten=2 beidseitig"""
    with k.at(p, ry, 1, rx, rz):
        m = 2 * n; f = lambda i, q: (lambda b, r, h: (math.sin(b) * R * r, math.cos(b) * R * r, tief * R * h))(-a + 2 * a * i / m, (1 - (zack if i % 2 == 0 else 0)) * q, (1.1 if q < .3 else .95 if q < .8 else 0) + (.32 if i % 2 else 0) * min(1, q * 1.6))
        for j in range(n):
            c = C[j % len(C)]; V = [f(2 * j + i, q) for q in (nabe * .5, .62, 1.) for i in range(3)]; F = [(3 * q + i, 3 * q + i + 1, 3 * q + 4 + i, 3 * q + 3 + i) for q in (0, 1) for i in (0, 1)]
            two(k, V, F, c, mt(c)) if seiten == 2 else k.add(V, F, c, mt(c), jit=.03)
        ohren and kiste(k, C[-1], (0, -.06 * R, 0), (R * .62, R * .2, R * .2), m=mt(C[-1]), ohne=())
def flosse(k, B, S, c=T, kerbe=.45, rippe=None):
    """Flosse: Grundlinie B, Stachelspitzen S (gleich viele); dazwischen eingebuchtete Haut"""
    B, S = [V3(b) for b in B], [V3(s) for s in S]; V, F = [], []
    for i in range(len(B) - 1): m = (S[i] + S[i + 1]) / 2 * (1 - kerbe) + (B[i] + B[i + 1]) / 2 * kerbe; V += [tuple(q) for q in (B[i], B[i + 1], S[i + 1], m, S[i])]; F.append(tuple(range(5 * i, 5 * i + 5)))
    two(k, V, F, c, mt(c)); rippe and [stange(k, rippe, tuple(b), tuple(s), .008, 3, .2) for b, s in zip(B, S)]
def stern(k, p, r, c=KOR, ry=0., rx=0., d=.25):
    """Seestern, Blick +z"""
    with k.at(p, ry, 1, rx): k.add([(math.sin(i * PI / 5) * r * (1 if i % 2 == 0 else .42), math.cos(i * PI / 5) * r * (1 if i % 2 == 0 else .42), 0) for i in range(10)] + [(0, 0, r * d)], [((i + 1) % 10, i, 10) for i in range(10)], c, mt(c), jit=.04)
def koralle(k, p, h=.3, c=KOR, r=.03, n=4, ry=0., s=1., zweige=3):
    """Korallenast mit kurzen, stumpfen Zweigen"""
    with k.at(p, ry, s):
        stange(k, c, (0, 0, 0), (h * .06, h * .62, 0), r, n, .8); stange(k, c, (h * .06, h * .58, 0), (h * .28, h, 0), r * .8, n, .75, ende=True); stange(k, c, (h * .03, h * .42, 0), (-h * .3, h * .82, h * .08), r * .75, n, .75, ende=True)
        zweige > 2 and stange(k, c, (h * .1, h * .68, 0), (-h * .02, h * 1.05, -h * .1), r * .65, n, .75, ende=True); zweige > 3 and stange(k, c, (0, h * .25, 0), (h * .32, h * .55, -h * .1), r * .7, n, .75, ende=True)
def kristall(k, p, r, h, c=KRI, n=5, rz=0., rx=0., fuss=.18, ry=0.):
    """Leuchtender Kristall: sechseckige Säule mit Spitze"""
    with k.at(p, ry, 1, rx, rz):
        R = ((r * .55, 0), (r, h * fuss), (r * .9, h * .68)); g = lambda i, j: (math.sin(i / n * TAU) * R[j][0], R[j][1], math.cos(i / n * TAU) * R[j][0])
        for i in range(n): f = (.8, 1.06, .92, .72, 1., .86)[i % 6]; k.add([g(i, 0), g(i + 1, 0), g(i + 1, 1), g(i, 1), g(i + 1, 2), g(i, 2)], [(0, 1, 2, 3), (3, 2, 4, 5)], tint(c, f), 'g', jit=.04); k.add([g(i, 2), g(i + 1, 2), (0, h, 0)], [(0, 1, 2)], tint(KRI2 if c == KRI else c, min(1.05, f + .1)), 'g', jit=.04)
def fischlein(k, p, ry=0., s=1., c=KOR2, rz=0., rx=0.):
    with k.at(p, ry, s, rx, rz): k.add([(0, 0, .09), (.028, 0, .02), (0, .035, .02), (-.028, 0, .02), (0, -.03, .02), (0, 0, -.06), (0, .035, -.11), (0, -.035, -.11)], [(0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 1), (5, 2, 1), (5, 3, 2), (5, 4, 3), (5, 1, 4), (5, 6, 7), (7, 6, 5)], c, mt(c), jit=.06)
def dreizack_zeichen(k, w=.3, z=0., c=PERL):
    """Zeichen des Volkes: Dreizack mit Wellenbogen, um den Ursprung, Blick +z"""
    for P in ([(-.045, -.5), (.045, -.5), (.045, .1), (-.045, .1)], [(-.36, .08), (.36, .08), (.36, .17), (-.36, .17)], [(-.36, .17), (-.27, .17), (-.29, .4), (-.36, .5)], [(.27, .17), (.36, .17), (.36, .5), (.29, .4)], [(-.05, .17), (.05, .17), (.07, .38), (0, .56), (-.07, .38)]): k.add([(x * w, y * w, z) for x, y in P], [tuple(range(len(P)))], c, mt(c), jit=0)
# ---------- Kopf ----------
def kopf48(k, haar=TANG, ohr=KOR2, art=None, w=1., haut=H48):
    """Bläuliches Gesicht mit Flossenohren; art = Frisur: welle | kamm | zopf | None (Helm)"""
    head(k, haut, haar, None, hairs=art is not None)
    for s in (1, -1): flosse(k, [(s * .074 * w, .56, .012), (s * .08 * w, .52, .0), (s * .072 * w, .475, .008)], [(s * .165 * w, .615, -.045), (s * .19 * w, .535, -.055), (s * .145 * w, .455, -.04)], ohr, .4)
    if art == 'welle': two(k, [(-.085, .57, -.03), (.085, .57, -.03), (.105, .43, -.095), (0, .39, -.125), (-.105, .43, -.095), (0, .55, -.1)], [(0, 5, 3, 4), (5, 1, 2, 3)], haar)
    elif art == 'kamm': flosse(k, [(0, .59, .065), (0, .615, .0), (0, .56, -.075), (0, .47, -.08)], [(0, .69, .06), (0, .73, -.05), (0, .66, -.17), (0, .49, -.17)], haar, .35)
    elif art == 'zopf': schlauch(k, haar, [(0, .58, -.07), (0, .5, -.13), (0, .36, -.14), (.02, .24, -.13)], [.035, .034, .026, .006], 5)
def flossenhelm(k, c=PERL, fin=T, rand=MESS, haar=TANG, hoch=1., ohr=KOR2, nacken=True):
    """Glatter Perlmutthelm mit stachliger Rückenflosse in Spielerfarbe"""
    kopf48(k, haar, ohr, None, 1.14); lat(k, [(.099, .552), (.101, .583), (.085, .625), (.045, .655), (0, .662)], [rand, c, tint(c, .97), c], 8, (0, 0, -.006), PI / 8, cap=False)
    flosse(k, [(0, .61, .082), (0, .655, .02), (0, .645, -.05), (0, .57, -.103), (0, .47, -.1)], [(0, .67, .11), (0, .655 + .14 * hoch, .035), (0, .645 + .15 * hoch, -.1), (0, .61, -.1 - .14 * hoch), (0, .46, -.1 - .1 * hoch)], fin, .38)
    nacken and two(k, [(-.099, .57, .0), (-.108, .46, -.02), (-.062, .43, -.1), (0, .425, -.12), (.062, .43, -.1), (.108, .46, -.02), (.099, .57, .0), (.06, .57, -.085), (-.06, .57, -.085)], [(0, 1, 2, 8), (8, 2, 3, 4, 7), (7, 4, 5, 6)], tint(c, .92))
def muschelhelm(k, c=PERL, C=(T, PERL), rand=MESS, R=.17, n=4, ohr=KOR2):
    """Helm, vor dem eine große Kammmuschel aufrecht steht"""
    kopf48(k, TANG, ohr, None, 1.14); lat(k, [(.1, .55), (.102, .585), (.08, .635), (0, .665)], [rand, c, c], 8, (0, 0, -.006), PI / 8, cap=False); two(k, [(-.099, .57, .0), (-.112, .44, -.03), (0, .42, -.13), (.112, .44, -.03), (.099, .57, .0), (0, .57, -.103)], [(0, 1, 2, 5), (5, 2, 3, 4)], tint(c, .92)); muschel(k, (0, .59, .055), R, n, 1.35, C, rx=-.12, tief=.2)
def schneckenhut(k, c=T, c2=PERL, ohr=KOR2, haar=TANG, h=1., schief=.18):
    """Schneckenhaus als spitzer Hut"""
    kopf48(k, haar, ohr, 'welle')
    with k.at((0, .555, -.004), 0, 1, -schief * .6, -schief): lat(k, [(.105, .0), (.122, .035 * h), (.092, .06 * h), (.1, .095 * h), (.068, .115 * h), (.074, .145 * h), (.042, .16 * h), (.045, .185 * h), (0, .26 * h)], [c, c, c2, c, c, c2, c, c], 7, jit=.02)
def haihaube(k, c=0x7d97a8, fin=T, bauch=KALK):
    """Haube in Haigestalt: Rückenflosse oben, Zahnreihe über der Stirn"""
    kopf48(k, TANG, KOR2, None, 1.2); lat(k, [(.112, .56), (.104, .61), (.06, .66), (0, .67)], c, 8, (0, .0, .004), PI / 8, cap=False); two(k, [(-.105, .565, .03), (-.118, .45, -.02), (-.075, .42, -.1), (0, .41, -.115), (.075, .42, -.1), (.118, .45, -.02), (.105, .565, .03), (.05, .57, -.1), (-.05, .57, -.1)], [(0, 1, 2, 8), (8, 2, 3, 4, 7), (7, 4, 5, 6)], c)
    two(k, [(0, .655, .03), (0, .62, -.08), (0, .74, -.105), (0, .8, -.12), (0, .73, -.02)], [(0, 1, 2, 3, 4)], fin, mt(fin)); two(k, [(-.1, .575, .055), (-.055, .59, .115), (0, .597, .135), (.055, .59, .115), (.1, .575, .055), (0, .64, .06)], [(0, 1, 2, 3, 4, 5)], tint(c, 1.1)); [two(k, [(x - .014, .588 - abs(x) * .1, z), (x + .014, .588 - abs(x) * .1, z), (x, .56 - abs(x) * .1, z)], [(0, 1, 2)], KALK) for x, z in ((-.06, .108), (-.022, .126), (.022, .126), (.06, .108))]
def krabbenhelm(k, c=KOR, band=T):
    """Krabbenpanzer als Helm, zwei Scheren hoch, Stielaugen"""
    kopf48(k, TANG, KOR2, None, 1.15); lat(k, [(.098, .552), (.14, .59), (.115, .635), (0, .66)], [band, c, tint(c, 1.12)], 8, (0, 0, -.006), PI / 8, cap=False, m=None)
    for s in (1, -1):
        schlauch(k, c, [(s * .12, .6, .0), (s * .175, .645, .02), (s * .15, .7, .035)], [.022, .02, .024], 4); [two(k, [(s * .15 + a * .034, .69, .035), (s * .15 + a * .05, .735, .035), (s * .15 + a * .008, .8 - .015 * a * s, .035), (s * .15 + a * .012, .74, .035)], [(0, 1, 2, 3)], tint(c, 1.1)) for a in (1, -1)]; stange(k, c, (s * .035, .625, .085), (s * .04, .68, .1), .009, 3); perle(k, 0x26323a, (s * .04, .69, .1), .016)
def seeigelhelm(k, c=TIEF, st=KOR2, band=T):
    """Seeigel: runde Schale voller Stacheln"""
    kopf48(k, TANG, KOR2, None, 1.15); lat(k, [(.1, .55), (.118, .59), (.095, .64), (0, .668)], [band, c, c], 8, (0, 0, -.006), PI / 8, cap=False); [rohr(k, st, (math.sin(a) * r, y, math.cos(a) * r - .006), .017, .11, 3, 0, (math.cos(a) * e, 0, -math.sin(a) * e)) for a, r, y, e in [(i / 7 * TAU + .45, .1, .6, 1.15) for i in range(7)] + [(i / 4 * TAU, .05, .645, .5) for i in range(4)]]
def quallenhaube(k):
    """Heilerin: durchscheinende Qualle als Haube, Tentakelbänder in Weiß und Spielerfarbe"""
    kopf48(k, KOR2, ROSE, 'welle'); lat(k, [(.1, .565), (.152, .575), (.15, .61), (.105, .665), (0, .69)], [ROSE, T, PERL, PERL], 8, (0, 0, -.012), cap=False)
    for i, a in enumerate((1.4, 2.25, PI + .05, -2.2, -1.35)): s = P2(a, .125, .58); e = P2(a, .165, .34 + .03 * (i % 2)); w = V3((math.cos(a), 0, -math.sin(a))) * .025; m = V3(P2(a + .12, .14, .46)); two(k, [tuple(V3(s) - w), tuple(V3(s) + w), tuple(m + w * .8), tuple(m - w * .8), e], [(0, 1, 2, 3), (3, 2, 4)], (PERL, T, ROSE)[i % 3], mt((PERL, T, ROSE)[i % 3]))
def seegrashut(k, c=0xc9c07a, band=T): kopf48(k, TANG, KOR2, 'welle'); krempe(k, .568, .175, c, band, .07, .092, None, 9, -.02); stern(k, (0, .605, .092), .04, KOR, 0, -.15)
def korallenkrone(k, c=MESS, st=KOR):
    kopf48(k, PERL2, KOR2, 'welle'); lat(k, [(.1, .575), (.106, .625)], c, 8, (0, 0, -.006), cap=False); [koralle(k, P2(a, .1, .615), .15 + .05 * (i % 2), (T, st)[i % 2], .017, 4, -a, 1., 2) for i, a in enumerate((.5, 2.6, -1.6))]
def narwalhelm(k, c=PERL, fin=T): flossenhelm(k, c, fin, MESS, TANG, .8); schlauch(k, [KALK, KALK2, KALK, KALK2], [(0, .61, .08), (0, .655, .15), (0, .7, .22), (0, .745, .29), (0, .79, .36)], [.026, .021, .016, .011, 0], 5)
def nautilushelm(k, c=T, c2=PERL):
    """Gardist: hohes Nautilusgehäuse, das sich nach vorn einrollt"""
    kopf48(k, TANG, KOR2, None, 1.15); lat(k, [(.1, .552), (.104, .59)], MESS, 8, (0, 0, -.006), PI / 8, cap=False); schlauch(k, [c, c2, c, c2, c, c2], [(0, .57, -.03), (0, .67, -.045), (0, .765, -.02), (0, .805, .05), (0, .77, .115), (0, .715, .115), (0, .705, .07)], [.105, .1, .088, .072, .055, .038, .012], 8, anfang=False)
# ---------- Rumpf ----------
def rock48(k, c=T, w=1., gurt_=MESS, unten=None, lang=False, oben=None):
    """Schuppenkleid: Rock mit einem Kranz spitzer Schuppen darüber"""
    o = oben or c; torso(k, o, mt(o), c, mt(c), gurt_, w, lang); u = unten or PERL2
    n = 8; V, F = [], []
    for i in range(n): a = (i + .5) / n * TAU; q = lambda b, r, y: (math.sin(a + b) * r * w, y, math.cos(a + b) * r * w * .84); j = len(V); V += [q(-.36, .108, .232), q(.36, .108, .232), q(.34, .137, .17), q(0, .152, .13), q(-.34, .137, .17)]; F.append((j, j + 4, j + 3, j + 2, j + 1))
    k.add(V, F, u, mt(u), jit=.05)
def brust48(k, c=PERL, w=1.06, rippe=None):
    """Harnisch aus einer gerippten Muschel"""
    lat(k, [(.1 * w, .235), (.115 * w, .31), (.11 * w, .375), (.062, .422)], [c, c, tint(c, .96)], 8, ph=PI / 8, s=(1, 1, .86), cap=False); r = rippe or T; n = 5
    for i in range(n): a = (i - (n - 1) / 2) * .34; b = .12; k.add([(math.sin(a) * .025, .25, .1 * w), (math.sin(a - b) * .145, .25 + math.cos(a) * .135, .1 * w - abs(a) * .02), (math.sin(a) * .155, .25 + math.cos(a) * .145, .107 * w - abs(a) * .02), (math.sin(a + b) * .145, .25 + math.cos(a) * .135, .1 * w - abs(a) * .02)], [(0, 3, 2, 1)], r, mt(r), jit=.02)
def schulter48(k, C=(PERL, PERL2), R=.085, w=1.): [muschel(k, (s * .075 * w, .425, 0), R, 3, 1.3, C, s * PI / 2, .95, 0, .3, ohren=False, seiten=2) for s in (1, -1)]
def kragen48(k, C=(T, PERL), R=.2, n=5): muschel(k, (0, .36, -.075), R, n, 1.45, C, 0, -.35, 0, .1, ohren=False)      # hoher Muschelfächer im Nacken
def tangschal(k, c=TANG, c2=TANG2): schal(k, c, .115); [two(k, [(x - .02, .4, .085), (x + .02, .4, .088), (x + .03, .3, .115), (x, .24, .122), (x - .012, .31, .115)], [(0, 1, 2, 3, 4)], q, mt(q)) for x, q in ((-.045, c), (-.015, c2))]
def flossenumhang(k, c=T, l=.3, w=.125, saum=None):
    """Umhang wie eine Schwanzflosse, unten in Spitzen"""
    y = .415; X = lambda q, f: q * w * f; A = [(X(q, .85), y + .012, -.082 - .024 * (1 - abs(q))) for q in (-1, -.33, .33, 1)]; B = [(X(q, 1.2), y - l * .55, -.112 - .03 * (1 - abs(q))) for q in (-1, -.33, .33, 1)]; two(k, A + B, [(i, i + 1, i + 5, i + 4) for i in range(3)], c, mt(c)); flosse(k, B, [(X(q, 1.6), y - l * (1.06 - .1 * abs(q)), -.155 - .02 * (1 - abs(q))) for q in (-1, -.33, .33, 1)], c, .3); saum and [perle(k, saum, (s * .075, .418, .055), .018) for s in (1, -1)]
def bein48(c=H48, w=1., band=T, fuss=None, flo=T):
    """Bein mit Schwimmhautfuß und kleiner Wadenflosse; c = Hose oder Haut"""
    def g(k):
        for i, s in enumerate((1, -1)):
            with k.part(f'leg{i}', (s * .052, HIP, 0)):
                f = fuss or H48; stange(k, c, (0, .012, 0), (0, -.1, 0), .046 * w, 5, .85); stange(k, band or c, (0, -.09, 0), (0, -.17, 0), .038 * w, 5, .85, m=mt(band or c)); flo and two(k, [(0, -.085, -.03), (0, -.15, -.028), (0, -.115, -.085)], [(0, 1, 2)], flo, mt(flo))
                V = [(-.026, -.19, -.035), (.026, -.19, -.035), (.055, -.19, .085), (0, -.19, .105), (-.055, -.19, .085)]; k.add(V + [(-.022, -.15, -.03), (.022, -.15, -.03), (.045, -.172, .075), (0, -.172, .09), (-.045, -.172, .075)], [(j, 5 + j, 5 + (j + 1) % 5, (j + 1) % 5) for j in range(5)] + [(9, 8, 7, 6, 5)], f, jit=.03)
    return g
def netz(k, c=0xb99a62, fische=(KOR2, 0xa9d6e0, SAND48)):
    """Tragekorb mit Fang"""
    lat(k, [(.05, .2), (.074, .33), (.08, .35)], c, 7, (0, 0, -.165), cap=0x6a5236); [fischlein(k, (x, .365, -.165 + z), a, 1., q, 0, -.9) for x, z, a, q in ((.03, .02, .6, fische[0]), (-.03, .0, 2.4, fische[1]), (.0, -.03, 4.2, fische[2]))]
def tank48(k, p=(0, .2, -.165), r=.072, h=.21, c=WASS):
    """Wassertank: Glaszylinder in Bronzefassung, Farbband, Ventil"""
    x, y, z = p; lat(k, [(r * .85, 0), (r * 1.08, .02), (r * 1.08, .045)], MESS, 8, p, cap=False); lat(k, [(r, .045), (r, h * .42)], c, 8, p, m='g', cap=False); lat(k, [(r * 1.07, h * .4), (r * 1.07, h * .55)], T, 8, p, cap=False, m='t'); lat(k, [(r, h * .55), (r, h * .86)], c, 8, p, m='g', cap=False); lat(k, [(r * 1.08, h * .84), (r * 1.05, h * .92), (r * .5, h * 1.05), (0, h * 1.07)], MESS, 8, p); lat(k, [(.018, h * 1.04), (.018, h * 1.22), (.032, h * 1.22), (0, h * 1.3)], [MESS2, KOR, KOR], 5, p)
# ---------- Schilde und Waffen ----------
def muschelschild(k, p, ry, R=.15, n=5, C=(T, PERL), zier=MESS):
    """Kammmuschel als Schild, Nabe unten, innen glatt in Spielerfarbe"""
    a, r, y0 = 1.62, R * 1.2, -R * .42; m = 2 * n
    with k.at(p, ry): muschel(k, (0, y0, 0), r, n, a, C, tief=.24, nabe=.24, seiten=1, ohren=False); O = [(math.sin(-a + 2 * a * i / m) * r * (.9 if i % 2 == 0 else 1), y0 + math.cos(-a + 2 * a * i / m) * r * (.9 if i % 2 == 0 else 1), -.004) for i in range(m + 1)]; k.add(O + [(0, y0 - R * .3, -.004)], [(i, i + 1, m + 1) for i in range(m)], T, 't', jit=.02); k.add([(-r * .9, y0 - r * .04, .0), (0, y0 - R * .32, .0), (r * .9, y0 - r * .04, .0), (0, y0 + R * .1, .05)], [(0, 1, 3), (1, 2, 3)], C[0], mt(C[0]), jit=.02); kiste(k, zier, (0, y0 - R * .3, .004), (R * .8, R * .26, .045), ohne=())
def rochenschild(k, p, ry, s=1.):
    """Hoher Schild in Rochenform mit Dreizackzeichen"""
    form(k, p, ry, [(-.06 * s, .19 * s), (-.125 * s, .05 * s), (-.09 * s, -.1 * s), (0, -.21 * s), (.09 * s, -.1 * s), (.125 * s, .05 * s), (.06 * s, .19 * s), (0, .16 * s)], T, PERL, 1.1, .03, TIEF)
    with k.at(p, ry): dreizack_zeichen(k, .2 * s, .034)
def panzerschild(k, p, ry, r=.125):
    """Rundschild aus Schildpatt"""
    rund(k, p, ry, r, (T, T, 0x5f9c86), KALK, MESS, 9, .035)
def zacke(k, b, a, s=1., c=MESS, m='v', glut=False):
    """Dreizackkopf an der Schaftspitze"""
    with k.at(b, 0, s, a):
        kiste(k, c, (0, -.012, 0), (.19, .028, .026), m=m, ohne=()); W = .022
        for x, h, r in ((0, .27, .024), (.083, .215, .02), (-.083, .215, .02)): k.add([(x - r * .55, .01, 0), (x, .01, W * .55), (x + r * .55, .01, 0), (x, .01, -W * .55), (x - r * 1.25, h * .62, 0), (x, h * .6, W * .7), (x + r * 1.25, h * .62, 0), (x, h * .6, -W * .7), (x, h, 0)], [f for i in range(4) for f in ((i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i), (4 + i, 4 + (i + 1) % 4, 8))], KRI if glut and x == 0 else c, 'g' if glut and x == 0 else m, jit=.03)
def dreizack48(k, H, L=1.0, s=1., c=MESS, schaft_=TIEF, low=-.24, glut=False, band=True):
    b, a = schaft(k, H, L, low, schaft_, .0135); zacke(k, b, a, s, c, glut=glut); band and rohr(k, T, (b[0], b[1] - .12, b[2] - .012), .022, .07, 5, m='t')
def harpune(k, H, L=.95, c=PERL):
    """Speer mit Korallenspitze und Widerhaken"""
    b, a = schaft(k, H, L, -.24, MESS2, .0125)
    with k.at(b, 0, 1, a): plate(k, [(0, -.03), (.014, .02), (.055, -.005), (.03, .07), (0, .2), (-.03, .07), (-.055, -.005), (-.014, .02)], .02, c)
    rohr(k, T, (b[0], b[1] - .11, b[2] - .01), .022, .07, 5, m='t')
def narwalspeer(k, H, L=1.1, s=1., wimpel=T):
    """Gedrehtes Narwalhorn als Lanze, Flossenwimpel"""
    b, a = schaft(k, H, L, -.26, TIEF, .0145); lat(k, [(.03 * s, -.03), (.027 * s, .07), (.021 * s, .15), (.014 * s, .23), (0, .33 * s)], [KALK, KALK2, KALK, KALK2], 5, b, rx=a, cap=False); wimpel and flosse(k, [(b[0], b[1] - .06, b[2] - .012), (b[0], b[1] - .15, b[2] - .02), (b[0], b[1] - .24, b[2] - .03)], [(b[0], b[1] - .03, b[2] - .24), (b[0], b[1] - .16, b[2] - .2), (b[0], b[1] - .27, b[2] - .14)], wimpel, .4)
def saegeklinge(k, H, L=.36, ang=.5, s=1.):
    """Sägefischklinge: flaches Blatt, beiderseits gezähnt"""
    with k.at(H, 0, s, ang):
        stange(k, TIEF, (0, -.06, 0), (0, .04, 0), .016, 5); kiste(k, MESS, (0, .03, 0), (.03, .02, .1), ohne=()); plate(k, [(-.024, .045), (.024, .045), (.021, L), (0, L + .06), (-.021, L)], .016, KALK); [k.add([(-.004, y - .02, e * .022), (.004, y - .02, e * .022), (.004, y + .02, e * .022), (-.004, y + .02, e * .022), (0, y + .006, e * .056)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)] if e > 0 else [(1, 0, 4), (2, 1, 4), (3, 2, 4), (0, 3, 4)], PERL2) for y in (.1, .18, .26, .34)[:int(L / .085)] for e in (1, -1)]
def kristallklinge(k, H, L=.44, ang=.5):
    """Schwert mit leuchtender Kristallklinge, Muschel als Stichblatt"""
    with k.at(H, 0, 1, ang): stange(k, TIEF, (0, -.07, 0), (0, .04, 0), .017, 5); perle(k, MESS, (0, -.08, 0), .026); kiste(k, MESS, (0, .03, 0), (.034, .026, .12), ohne=()); k.add([(-.013, .055, 0), (0, .055, .034), (.013, .055, 0), (0, .055, -.034), (-.012, L * .8, 0), (0, L * .72, .036), (.012, L * .8, 0), (0, L * .72, -.036), (0, L * 1.05, 0)], [f for i in range(4) for f in ((i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i), (4 + i, 4 + (i + 1) % 4, 8))], KRI, 'g', jit=.1)
def flinte48(k, p, L=.6, r=.016, holz=TIEF, metal=PERL2, bay=False, muendung=True, glas=True):
    """Druckwasserbüchse: Schaft, perlmuttfarbener Lauf, Glaskammer mit Wasser, Kristall als Schloss, Muschelmündung"""
    with k.at(p):
        f = L * .6; plate(k, [(-.17, .008), (-.05, .02), (f, .018), (f, -.008), (.05, -.014), (-.045, -.02), (-.165, -.062)], .034, holz); stange(k, metal, (0, .028, -.03), (0, .028, L), r, 6, .85); kiste(k, T, (0, -.012, f * .8), (.043, .058, .05), m='t', ohne=()); kiste(k, MESS, (0, -.064, -.17), (.038, .076, .014), ohne=())
        glas and stange(k, WASS2, (0, .03, .06), (0, .03, .15), r * 1.75, 6, 1., 'g', anfang=True, ende=True); rohr(k, KRI, (0, .035, .01), .018, .07, 4, 0, (-.35, 0, 0), m='g')
        muendung and rohr(k, MESS, (0, .028, L - .05), r * 1.0, .07, 7, 1.75, (PI / 2, 0, 0)); k.add([(math.sin(i / 6 * TAU) * r * 1.3, .028 + math.cos(i / 6 * TAU) * r * 1.3, L + .012) for i in range(6)], [tuple(range(6))[::-1]], WASS, 'g', jit=0)
        if bay: k.add([(0, .062, L), (.014, .045, L), (0, .032, L), (-.014, .045, L), (0, .045, L + .23)], [(0, 3, 4), (3, 2, 4), (2, 1, 4), (1, 0, 4)], KRI2, 'g')
def armbrust48(k, H):
    """Harpunenbogen: Flossen als Wurfarme, Bolzen mit Kristallspitze"""
    with k.at((H[0] - .02, H[1] + .03, H[2])):
        kiste(k, TIEF, (0, -.02, .05), (.036, .045, .38), ohne=()); kiste(k, T, (0, -.024, .05), (.043, .053, .07), m='t', ohne=()); schlauch(k, MESS, [(-.23, .02, .1), (-.12, .02, .2), (0, .02, .225), (.12, .02, .2), (.23, .02, .1)], [.01, .017, .02, .017, .01], 4)
        [two(k, [(s * .05, .02, .22), (s * .13, .02, .2), (s * .23, .02, .105), (s * .24, .02, .19), (s * .15, .02, .245), (s * .1, .02, .29)], [(0, 1, 4, 5), (1, 2, 3, 4)], T, 't') for s in (1, -1)]; [stange(k, KALK, (q * .23, .02, .1), (0, .032, .0), .0045, 3) for q in (1, -1)]; stange(k, KALK2, (0, .036, .0), (0, .036, .27), .009, 3); rohr(k, KRI, (0, .036, .26), .022, .09, 4, 0, (PI / 2, 0, 0), m='g')
def fernrohr48(k, H):
    """Späher: Messingfernrohr mit Perlmuttringen"""
    with k.at(H, 0, 1, .95): lat(k, [(.018, -.06), (.02, .06), (.026, .065), (.026, .16), (.035, .165), (.035, .21)], [MESS, PERL, T, PERL, MESS], 6, cap=WASS2)
def heilstab48(k, H):
    """Korallenstab, oben das Heilerlicht in einer offenen Muschel"""
    x, y, z = stab_(k, H, .62, c=KOR2, r=.0145); licht(k, (x, y + .055, z), .05); muschel(k, (x, y - .015, z - .02), .12, 2, 1.25, (PERL, T), rx=-.1, tief=.25, ohren=False); [stange(k, KOR, (x, y - .16 + i * .06, z), (x + s * .055, y - .09 + i * .06, z + .01), .009, 3, .7, ende=True) for i, s in enumerate((1,))]
def schale48(k, H): x, y, z = H; muschel(k, (x, y - .005, z - .045), .11, 2, 1.35, (PERL, ROSE), rx=PI / 2 - .12, tief=-.3, ohren=False); lat(k, [(.045, 0), (0, .006)], HEIL, 6, (x, y + .004, z + .03), m='g')
def fahne48(k, H):
    """Banner in Spielerfarbe mit Dreizack, unten Muschelbogen, Mastspitze mit Kammmuschel"""
    x, y, z = mast_(k, H, 1.2, c=TIEF, knauf=None); muschel(k, (x, y - .01, z), .1, 3, 1.4, (PERL, T, PERL), tief=.2); y -= .07; stange(k, MESS, (x - .5, y + .012, z + .03), (x + .06, y + .012, z + .03), .012, 4, anfang=True, ende=True); h = .52
    for a, b, za, zb in ((-.48, -.24, 0, .03), (-.24, 0, .03, 0)): two(k, [(x + a, y, z + .03), (x + b, y, z + .03), (x + b, y - h, z + .03 + zb), (x + a, y - h, z + .03 + za)], [(0, 1, 2, 3)], T, 't')
    for i in range(4): c = (PERL, T)[i % 2]; m = x - .42 + .12 * i; zz = z + .03 + (0, .02, .02, 0)[i]; two(k, [(m - .06, y - h, zz), (m + .06, y - h, zz), (m + .05, y - h - .06, zz + .01), (m, y - h - .09, zz + .012), (m - .05, y - h - .06, zz + .01)], [(0, 1, 2, 3, 4)], c, mt(c))
    for e in (1, -1):
        with k.at((x - .24, y - .27, z + .03 + e * .03 + (.012 if e > 0 else 0)), 0 if e > 0 else PI): dreizack_zeichen(k, .38)
def wasserbombe(k, H, r=.056, c=WASS):
    """Glaskugel voll Leuchtwasser im Netz"""
    x, y, z = H; stange(k, KALK2, (x, y, z), (x, y - .05, z + .012), .009, 3); k.ball(c, (x, y - .05 - r, z + .016), r, 1, 0, (0, 0, 0), m='g', jit=.03); lat(k, [(r * 1.03, -.012), (r * 1.03, .012)], T, 8, (x, y - .05 - r, z + .016), cap=False, m='t'); lat(k, [(r * .55, .0), (r * .4, .025)], MESS, 6, (x, y - .062, z + .016), cap=MESS)
def igelmine(k):
    """Seeigelmine statt Pulverfass: dunkle Kugel mit Stacheln, Farbband, Lunte"""
    lat(k, [(.05, .015), (.105, .06), (.122, .125), (.105, .19), (.05, .232), (0, .238)], [TIEF, 0x2e6d80, T, TIEF, MESS], 9, m=None); [rohr(k, KOR2, P2(a, .108, y), .017, .085, 3, 0, (math.cos(a) * e, 0, -math.sin(a) * e)) for a, y, e in [(i / 7 * TAU + .1, .06, 1.95) for i in range(7)] + [(i / 7 * TAU + .55, .192, 1.05) for i in range(7)]]; funke(k, LUNTE)
def koecher48(k, n=3): lat(k, [(.034, .22), (.048, .36), (.056, .4)], [KALK, PERL], 6, (.05, 0, -.125), rz=-.3, cap=TIEF); [kiste(k, (T, KALK)[i % 2], (.15 + i * .018, .4 + .02 * (i % 2), -.135 + .02 * (i % 2)), (.014, .06, .014), (0, 0, -.3), m=mt((T, KALK)[i % 2])) for i in range(n)]
# ---------- Reittiere ----------
def ross48(k, c=0xa9c9c4, fin=T, lang=False, stirn=None, saum=PERL, huf=TIEF, **kw):
    """Pferd mit Flossenmähne, Flossenschweif und Schuppensaum an der Decke"""
    pferd(k, c, tint(c, .72), huf=huf, maehne=None, **kw); flosse(k, [(0, .56, .13), (0, .655, .2), (0, .745, .275), (0, .8, .35)], [(0, .6, .0), (0, .75, .075), (0, .885, .19), (0, .915, .33)], fin, .4)
    flosse(k, [(0, .25, -.35), (0, .22, -.355), (0, .19, -.35)], [(0, .29, -.47), (0, .16, -.5), (0, .06, -.42)], fin, .3); [flosse(k, [(s * .05, .77, .335), (s * .058, .745, .33)], [(s * .11, .82, .29), (s * .13, .755, .28)], fin, .3) for s in (1, -1)]
    if lang: k.st.append(k.st[-1] @ Matrix.Diagonal((1, 1.05, 1, 1))); decke(k, [(-.33, .118), (-.24, .144), (-.04, .137), (.18, .138), (.305, .102)], .24, T, saum, saum); k.st.pop(); brust(k, T, .28, .33)
    else: decke(k, SATTEL, .3, T, saum, saum)
    if stirn: rossstirn(k, stirn, KALK if lang else None)
    else: [two(k, [(s * .098, y, z - .03), (s * .1, y - .045, z), (s * .098, y, z + .03)], [(0, 1, 2)], tint(c, .8)) for s in (1, -1) for y, z in ((.53, .23), (.6, .275))] if 0 else None
    zaum(k, MESS if lang else TIEF); lang or gurt(k, saum, MESS, 3); return SY
# ---------- Tracht ----------
AR = lambda c=T, f=None, st=None, w=1.: a_(c, f, w, stulpe(st, 1.14, .25, .8) if st else None)
PL = lambda c=PERL, w=1.04: a_(T, H48, w, stulpe(c, 1.16, .15, .85))
FH = flossenhelm; RK = rock48
V48 = Volk(48, H48,
    bein={'*': bein48(), 'worker': bein48(H48, 1., None, None, None), 'worker_1': bein48(KALK2, 1.02, None), 'spear_1': bein48(T, 1.02, PERL, None, PERL), 'sword': bein48(TIEF, 1., PERL2), 'sword_1': bein48(T, 1.05, PERL, None, PERL), 'archer': bein48(TANG, .98, None, None, TANG2), 'archer_1': bein48(TANG, 1., PERL, None, TANG2), 'healer': bein48(PERL, 1., T), 'gunner': bein48(TIEF, 1.04, MESS), 'musk': bein48(TIEF, 1.02, PERL2), 'skirm': bein48(0x7d97a8, 1., None), 'gren': bein48(TIEF, 1.05, KOR), 'keg': bein48(TIEF, 1.05, None), 'banner': bein48(PERL, 1.04, T)},
    arm={'*': AR(T, None, PERL), 'worker': a_(H48, None, .98, oberarm(T, 1.05, .1, .7)), 'worker_1': AR(KALK, None, T), 'scout': AR(T, None, KALK), 'spear': a_(H48, None, 1., lambda k, s, E, H: (stulpe(T, 1.14, .25, .8)(k, s, E, H), oberarm(PERL, 1.06, .0, .6)(k, s, E, H))), 'spear_1': PL(), 'sword': AR(TIEF, None, PERL), 'sword_1': PL(PERL, 1.06), 'archer': a_(H48, None, .98, stulpe(TANG2, 1.14, .2, .85)), 'archer_1': AR(T, None, PERL), 'xbow': AR(T, None, MESS), 'rider': AR(T, None, PERL), 'rider_1': PL(), 'knight': a_(PERL, H48, 1.06, stulpe(MESS, 1.14, .2, .85)), 'healer': AR(PERL, None, T, 1.04), 'banner': AR(PERL, None, MESS, 1.04), 'gunner': AR(T, None, MESS), 'musk': AR(T, None, PERL, 1.02), 'skirm': AR(0x7d97a8, None, T), 'gren': AR(T, None, KOR, 1.05), 'drag': AR(T, None, KOR), 'keg': a_(H48, None, 1.06, oberarm(T, 1.05, .1, .7))},
    rumpf={'*': lambda k: RK(k), 'worker': lambda k: (RK(k, T, .97, 0xb99a62, KALK2), strap(k, 1, 0xb99a62, .024)), 'worker_1': lambda k: (RK(k, T, 1.02, MESS, KALK, oben=KALK), schal(k, T, .115), schuerze(k, KALK2, .12, .13, .1, .118)),
           'scout': lambda k: (RK(k, T, .98, TIEF, KALK), tangschal(k)), 'spear': lambda k: (RK(k, T, 1., MESS, PERL2), schulter48(k, (PERL, PERL2), .08)), 'spear_1': lambda k: (RK(k, T, 1.03), brust48(k, PERL, 1.05), schulter48(k, (T, PERL), .095)),
           'sword': lambda k: (RK(k, T, 1.02, MESS, TIEF, oben=TIEF), brust48(k, PERL2, 1.03, KOR)), 'sword_1': lambda k: (RK(k, T, 1.06, MESS, PERL, True), brust48(k, PERL, 1.08, MESS), schulter48(k, (PERL, T), .105)), 'archer': lambda k: (RK(k, T, .97, TANG, TANG2), tangschal(k)), 'archer_1': lambda k: (RK(k, T, 1., TANG, PERL), brust48(k, TANG2, 1., PERL), schulter48(k, (TANG2, PERL), .08)),
           'xbow': lambda k: (RK(k, T, 1.02, MESS, TIEF), strap(k, 1, MESS2, .03), schal(k, KOR2, .115)), 'rider': lambda k: (RK(k, T, 1., MESS, PERL2), brust48(k, KALK, 1.01)), 'rider_1': lambda k: (RK(k, T, 1.03), brust48(k, PERL, 1.05), schulter48(k, (PERL, PERL2), .085)), 'knight': lambda k: (RK(k, T, 1.04), brust48(k, PERL, 1.09, MESS)),
           'healer': lambda k: (RK(k, PERL, 1.02, T, T, True), lat(k, [(.13, .345), (.112, .39), (.06, .44)], T, 8, s=(1, 1, .86), cap=False, m='t'), stern(k, (0, .36, .118), .035, KOR2, 0, -.4)), 'banner': lambda k: (RK(k, T, 1.05, MESS, PERL, True), stern(k, (0, .335, .092), .05, KOR, 0, -.12)), 'gunner': lambda k: (RK(k, T, 1.04, MESS2, MESS), schuerze(k, TIEF, .13, .16, .085, .12), schal(k, KALK, .115)),
           'musk': lambda k: (RK(k, T, 1.03, MESS, PERL), strap(k, 1, PERL, .028, f=1.02), strap(k, -1, PERL, .028, f=1.02, o=.003)), 'skirm': lambda k: (RK(k, T, .98, TIEF, 0x7d97a8), strap(k, 1, TIEF, .026)), 'gren': lambda k: (RK(k, T, 1.07, MESS, KOR), strap(k, 1, KOR, .034), [perle(k, WASS2, (x, y, .108), .022, 'g') for x, y in ((.045, .34), (0, .3), (-.045, .26))]), 'drag': lambda k: (RK(k, T, 1.02, MESS, KOR), strap(k, 1, KALK, .026)), 'keg': lambda k: (RK(k, T, 1.05, MESS2, TIEF), schal(k, KOR, .115))},
    kopf={'*': lambda k: FH(k), 'worker': lambda k: (kopf48(k, KOR, 0x6fc0c4, 'welle'), lat(k, [(.093, .575), (.092, .6)], T, 8, (0, 0, -.008), cap=False, m='t')), 'worker_1': seegrashut, 'scout': lambda k: (kopf48(k, T, KOR2, 'kamm')), 'spear': lambda k: FH(k, KALK, T, MESS, TANG, .7, nacken=False), 'spear_1': lambda k: FH(k, PERL, T, MESS, TANG, 1.15), 'sword': lambda k: krabbenhelm(k), 'sword_1': lambda k: muschelhelm(k),
          'archer': lambda k: (kopf48(k, TANG, KOR2, 'zopf'), lat(k, [(.094, .575), (.092, .602)], T, 8, (0, 0, -.008), cap=False, m='t'), [two(k, [(s * .03, .6, .075), (s * .07, .7, .05), (s * .02, .69, .04)], [(0, 1, 2)], q, mt(q)) for s, q in ((1, T), (-1, TANG2))]), 'archer_1': lambda k: FH(k, TANG2, T, PERL, TANG, .8), 'xbow': lambda k: seeigelhelm(k), 'rider': lambda k: (kopf48(k, T, KOR2, 'kamm'), lat(k, [(.093, .57), (.094, .6)], MESS, 8, (0, 0, -.008), cap=False)), 'rider_1': lambda k: FH(k, PERL, T, MESS, TANG, .9), 'knight': lambda k: narwalhelm(k),
          'healer': quallenhaube, 'banner': korallenkrone, 'gunner': lambda k: schneckenhut(k, MESS, T, h=.85), 'musk': lambda k: schneckenhut(k, T, PERL, h=1.25), 'skirm': lambda k: haihaube(k), 'gren': lambda k: krabbenhelm(k, 0x4f9fb0, KOR), 'drag': lambda k: schneckenhut(k, T, KOR2, h=.9), 'keg': lambda k: (kopf48(k, KOR, 0x6fc0c4, 'zopf'), lat(k, [(.093, .572), (.095, .61), (.07, .65), (0, .665)], T, 8, (0, 0, -.006), cap=False, m='t'))},
    ruecken={'*': lambda k: None, 'worker': netz, 'spear_1': lambda k: flossenumhang(k, T, .28), 'sword': lambda k: flossenumhang(k, T, .27), 'sword_1': lambda k: flossenumhang(k, T, .32, .13), 'archer': koecher48, 'archer_1': lambda k: (koecher48(k), flossenumhang(k, T, .22, .11)), 'xbow': lambda k: kiste(k, TIEF, (0, .22, -.12), (.13, .13, .06), ohne=()), 'rider': lambda k: flossenumhang(k, KALK, .24, .11), 'rider_1': lambda k: flossenumhang(k, T, .24), 'knight': lambda k: flossenumhang(k, PERL, .25, .13), 'banner': lambda k: (flossenumhang(k, T, .33, .13), kragen48(k, n=3)), 'musk': lambda k: tank48(k, (0, .23, -.125), .05, .15), 'gunner': lambda k: tank48(k, (0, .21, -.135), .058, .17), 'skirm': lambda k: flossenumhang(k, T, .24, .11), 'drag': lambda k: tank48(k, (0, .23, -.12), .045, .14)},
    schild={'*': lambda k, p, ry: muschelschild(k, p, ry, .12, 4), 'spear': lambda k, p, ry: panzerschild(k, p, ry), 'spear_1': lambda k, p, ry: rochenschild(k, p, -.35, 1.05), 'sword': lambda k, p, ry: muschelschild(k, p, -.35, .12, 4, (KOR, T)), 'sword_1': lambda k, p, ry: muschelschild(k, p, -.35, .155, 5), 'rider': lambda k, p, ry: panzerschild(k, p, ry, .12), 'knight': lambda k, p, ry: rochenschild(k, p, ry, .9)},
    speer={'*': lambda k, H: harpune(k, H), 'spear_1': lambda k, H: dreizack48(k, H, 1.0, .8, PERL2, MESS2), 'rider': lambda k, H: harpune(k, H, 1.12, KALK), 'rider_1': lambda k, H: dreizack48(k, H, 1.15, .85, MESS)}, klinge={'*': saegeklinge, 'sword_1': kristallklinge}, lanze=lambda k, H: narwalspeer(k, H, 1.25, 1.1),
    bogen=dict(L=.29, wood=KOR, rec=True, tip=KRI), armbrust=armbrust48, signal=fernrohr48, stab=heilstab48, linke={'healer': schale48, '*': lambda k, H: None}, fahne=fahne48, bombe=wasserbombe, flinte=flinte48,
    gewehr={'gunner': dict(L=.44, r=.027, metal=MESS), 'musk': dict(L=.78, r=.0155), 'skirm': dict(L=.7, r=.013, metal=0x7d97a8, muendung=False), 'drag': dict(L=.44, r=.019, metal=MESS)}, fass=igelmine,
    ross={'*': ross48, 'scout': lambda k: ross48(k, 0xd9e0d4, KOR2, sock=0x9fbdb8), 'rider': lambda k: ross48(k, 0x9cc4c2), 'rider_1': lambda k: ross48(k, 0x7fa9b8, stirn=PERL), 'knight': lambda k: ross48(k, 0x5f8ea6, T, True, PERL), 'drag': lambda k: ross48(k, 0xc9b9a0, KOR)},
    sitz={'*': (TIEF, H48), 'rider_1': (T, PERL), 'knight': (PERL, PERL2), 'drag': (KALK2, H48)})
G48 = globals()
# ====================================================================== eigene Einheit: Dreizackwächter
class Waechter:
    """u_f48: hoher Flossenhelm, Muschelharnisch, langer Schuppenrock, großer Muschelschild und der lange Dreizack mit Kristallzinke"""
    flinte = None; gewehrschuetzen = False; nr = 48; haut = H48
    def __call__(s, feld, r, k, *a): f = s.F.get(feld); return f(k, *a) if f else V48(feld, r, k, *a)
    F = dict(bein=bein48(TIEF, 1.06, PERL), arm=a_(T, H48, 1.08, lambda k, s, E, H: stulpe(MESS, 1.16, .15, .85)(k, s, E, H)), kopf=lambda k: flossenhelm(k, PERL, T, MESS, TANG, 1.55, KOR),
             rumpf=lambda k: (rock48(k, T, 1.08, MESS, PERL, True), brust48(k, PERL, 1.1, KOR), schulter48(k, (T, PERL), .115)), ruecken=lambda k: flossenumhang(k, T, .34, .14), schild=lambda k, p, ry: muschelschild(k, (p[0] - .01, p[1] + .0, p[2] + .01), -.35, .185, 6), speer=lambda k, H: dreizack48(k, H, 1.22, 1.08, MESS, TIEF, glut=True))
def p_strahl(k):
    """Wasserstrahl, .8 lang nach +z, .08 dick, Kristallspitze"""
    k.cull = False; k.st.append(k.st[-1] @ Matrix.Translation((0, 0, -.4)) @ Matrix.Rotation(PI / 2, 4, 'X')); lat(k, [(.0, 0), (.02, .1), (.03, .32), (.04, .6), (.03, .72), (0, .8)], [WASS, WASS, WASS2, WASS2, 0xe8fcff], 7, m='g'); k.st.pop(); [perle(k, WASS2, p, .012, 'g') for p in ((.035, .02, -.2), (-.03, .025, -.05), (.01, -.036, -.3))]
def p_welle(k):
    """Brechende Welle, .9 breit, .35 hoch, Kamm rollt nach +z"""
    k.cull = False; n = 6; X = lambda i: -.45 + .9 * i / n; e = lambda i: .55 + .45 * math.sin(PI * (i + .35) / (n + .7)); Q = [(-.3, 0), (-.17, .12), (-.04, .27), (.08, .335), (.2, .3), (.24, .21)]; I = [(.24, .21), (.15, .24), (.07, .16), (.06, .0)]
    for S, C in ((Q, (WASS, WASS, 0x3f9fce, WASS2, 0xf2fdff)), (I, (0xf2fdff, 0x3f9fce, 0x2f86b8))):
        for j, c in enumerate(C): two(k, [(X(i), y * e(i), z * (.75 + .25 * e(i))) for z, y in (S[j], S[j + 1]) for i in range(n + 1)], [(i, i + 1, n + 2 + i, n + 1 + i) for i in range(n)], c, 'g' if c in (WASS2, 0xf2fdff) else 'v')
    for i in range(n + 1): k.ball(0xf6ffff, (X(i) * .96, .325 * e(i), .2), .035 + .012 * (i % 2), 0, .1, m='g')
ALL = {n: U(sparsam(figur(V48, r), G48)) for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f48{'_1' if r.endswith('_1') else ''}"]} | {'u_f48': U(sparsam(figur(Waechter(), 'spear'), G48)), 'p_strahl': U(p_strahl), 'p_welle': U(p_welle)} | spaete(V48, nautilushelm, PERL, PERL, G48)
