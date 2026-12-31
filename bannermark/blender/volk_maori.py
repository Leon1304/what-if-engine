# Trachten des Volkes 59 Māori, siehe tracht.py: Umhänge aus Flachs mit gewebter Tāniko-Kante und schwarzen Schnüren, Federmäntel, Röcke aus gerollten Flachsstreifen (Piupiu), gewebte Oberteile,
# Haarknoten mit schwarz-weißen Schwanzfedern und Beinkamm, Schmuck aus Grünstein. Waffen: Taiaha, Huata, Tewhatewha, Patu aus Grünstein, Wurfpfeil mit Schnurstock (Kōtaha); statt eines Schildes ein um den Arm
# gewickelter dicker Umhang. Später Musketen, Seemanns- und Uniformjacken mit Umhang und Wickelrock. Keine Pferde: der Späher läuft.
# Mit Respekt: keine Gesichtszeichnungen (Moko gehört den Trägern), keine Ahnen- oder Tiki-Figuren, keine Zungen; Muster nur als schlichte Dreiecke, Kerben und Spiralen, frei erfunden.
from tracht import *
import tracht as TR, copy
from neuvolk import spaete, sparsam
from schlank import schlauch, stange, kiste, perle, rohr
import spaet as SP
from eigen import Neu, NIX
H59, HB59, HC59, HD59 = 0xa87148, 0x8c5a38, 0xc08a5e, 0x74492e            # Hauttöne
HA59, HA2, GRAU = 0x1d1613, 0x33221a, 0xb9b2a8                            # Haare
FL, FL2, FL3, SCH, ROT, ROT2, WEI = 0xe6d6ab, 0xc9b27c, 0x9c8450, 0x231d1b, 0xb03826, 0x7e2219, 0xf6f0e2     # Flachs hell, golden, dunkel; Schwarz, Ocker-Rot, Weiß
GST, GST2, KIW, KIW2, KER, HO, HO2, BEI = 0x2f8a66, 0x57b48c, 0x6e4a30, 0x8a6240, 0x3c7a72, 0x6a3f24, 0x472a1a, 0xefe6cc     # Grünstein, Kiwifedern, Taubenfedern, Hartholz, Walbein
MAR, MAR2, EIS, LED, LED2, MES = 0x2c3c5c, 0x1f2a42, 0x7d868e, 0x7a5030, 0x4a3020, 0xd8a63c      # Marinejacke, Eisen, Leder, Messing
def fl(k, P, c, m=None): two(k, P, [tuple(range(len(P)))], c, m or mt(c))
def ein(k, P, c, m=None): k.add(P, [tuple(range(len(P)))], c, m or mt(c), jit=.02)      # eine Seite, gegen den Uhrzeigersinn
# ---------- Muster ----------
def taniko(k, y, r, h=.034, C=(ROT, WEI), grund=SCH, sq=.82, n=8, dz=0., r2=None):
    """Tāniko-Band: schwarzer Grund, abwechselnd rote und weiße Dreiecke rundum"""
    r2 = r2 or r; g = lambda a, t, o=0.: (math.sin(a) * ((r + (r2 - r) * t) + o), y + h * t, math.cos(a) * ((r + (r2 - r) * t) + o) * sq + dz)
    for i in range(n):
        a, b = (i - .5) / n * TAU, (i + .5) / n * TAU; ein(k, [g(a, 0), g(b, 0), g(b, 1), g(a, 1)], grund); ein(k, [g(a, .06, .002), g(b, .06, .002), g((a + b) / 2, .94, .002 - r * (1 - math.cos(PI / n)))], C[i % len(C)])
def zacken(k, A, B, h, C=(ROT, WEI, FL), n=5, o=(0, 0, .003)):
    """Dreiecksreihe auf einer flachen Kante von A nach B, Spitzen nach oben"""
    A, B, o = V3(A), V3(B), V3(o)
    for i in range(n): p, q = A.lerp(B, i / n) + o, A.lerp(B, (i + 1) / n) + o; ein(k, [tuple(p), tuple(q), tuple((p + q) / 2 + V3((0, h, 0)))], C[i % len(C)])
def koru(k, s=.06, c=WEI, z=0., d=1, b=.15, n=11, um=1.55, beid=False):
    """Schlichte Farnspirale als flaches Band: Stiel von unten, nach innen eingerollt, Knospe in der Mitte"""
    P = [(d * s * .62, -s * 1.15)] + [(d * math.cos(i / n * TAU * um - .5) * (1 - i / n * .8) * s, math.sin(i / n * TAU * um - .5) * (1 - i / n * .8) * s) for i in range(n + 1)]; m = len(P); L, R = [], []
    for i, (x, y) in enumerate(P):
        (x0, y0), (x1, y1) = P[max(0, i - 1)], P[min(m - 1, i + 1)]; l = math.hypot(x1 - x0, y1 - y0); w = b * s * (1.1 - .45 * i / m); nx, ny = -(y1 - y0) / l * w, (x1 - x0) / l * w; L.append((x + nx, y + ny, z)); R.append((x - nx, y - ny, z))
    F = [(i, i + m, i + 1 + m, i + 1) for i in range(m - 1)]; F = F if d < 0 else F
    k.add(L + R, F + ([f[::-1] for f in F] if beid else []), c, mt(c), jit=0)
# ---------- Kopf ----------
def haarknoten(k, haut=H59, haar=HA59, fed=2, kamm=True, band=None, dutt=True, ohr=GST):
    """Haarknoten auf dem Scheitel mit Federn (schwarz, weiße Spitze) und Kamm aus Walbein"""
    head(k, haut, haar, hairs=False); k.ball(haar, (0, .552, -.014), (.0915, .07, .0835), 0, 0, (0, 0, 0))
    if band: lat(k, [(.0925, .553), (.091, .583)], band, 8, (0, 0, -.004), PI / 8, cap=False, m=mt(band), s=(.95, 1, 1)); [ein(k, [(x - .017, .555, .0845), (x + .017, .555, .0845), (x, .58, .0835)], WEI if band != WEI else ROT) for x in (-.018, .018)]
    if dutt: rohr(k, ROT if band is None else (band if band != WEI else ROT), (0, .603, -.028), .036, .022, 6, .9, m=mt(ROT if band is None else (band if band != WEI else ROT))); k.ball(haar, (0, .645, -.028), (.044, .036, .042), 0, 0, (0, 0, 0))
    y = .635 if dutt else .575
    for i in range(fed): a = (i - (fed - 1) / 2); huia(k, (a * .034, y, -.055), .17, (-.24, 0, -a * .42))
    kamm and (kiste(k, BEI, (.036, y - .012, -.012), (.012, .062, .046), (0, 0, -.35), ohne=(0,)))
    ohr and [stange(k, ohr, (q * .078, .502, .008), (q * .083, .452, .01), .011, 4, .5, ende=True) for q in (1, -1)]
def huia(k, p, l=.17, r=(0, 0, 0), w=.021, c=SCH, tip=WEI):
    """Schwanzfeder, von beiden Seiten: dunkel mit weißem Ende"""
    with k.at(p, r[1], 1, r[0], r[2]): fl(k, [(-.006, 0, 0), (.006, 0, 0), (w, l * .7, 0), (-w, l * .7, 0)], c); fl(k, [(-w, l * .7, 0), (w, l * .7, 0), (w * .5, l, 0), (-w * .5, l, 0)], tip)
def langhaar(k, haut=HC59, haar=HA59, band=T, fed=1, l=.17, bluete=None):
    """Offenes Haar bis über die Schultern, gewebtes Stirnband"""
    head(k, haut, haar, hairs=False); k.ball(haar, (0, .55, -.018), (.094, .074, .086), 0, 0, (0, 0, 0)); A = [-1.15, -.4, .4, 1.15]; P = [(math.sin(a) * r, y, -.012 - math.cos(a) * z) for y, r, z in ((.57, .09, .074), (.44, .1, .092), (.555 - l * 1.35, .085, .125)) for a in A]; two(k, P, [(j * 4 + i, j * 4 + i + 1, j * 4 + i + 5, j * 4 + i + 4) for j in range(2) for i in range(3)], haar)
    if band: lat(k, [(.093, .553), (.0915, .583)], band, 8, (0, 0, -.004), PI / 8, cap=False, m=mt(band), s=(.95, 1, 1)); [ein(k, [(x - .017, .555, .085), (x + .017, .555, .085), (x, .58, .084)], WEI if band != WEI else ROT) for x in (-.018, .018)]
    [huia(k, (.05 + i * .025, .575, -.06), .15, (-.25, 0, -.35 - i * .4)) for i in range(fed)]; bluete and [perle(k, bluete, (.085, .575, .02 - i * .03), .02) for i in range(2)]; [stange(k, GST, (q * .078, .502, .008), (q * .083, .455, .01), .011, 4, .5, ende=True) for q in (1, -1)]
def potae(k, haut=HB59, haar=HA59, r=.17, c=FL2, band=T, fed=0):
    """Aus Flachs geflochtener Hut mit flacher Krone"""
    head(k, haut, haar, hairs=False); k.ball(haar, (0, .52, -.03), (.088, .06, .066), 0, 0, (0, 0, 0)); lat(k, [(r, .553), (.093, .562)], [c], 10); k.add([(math.sin(i / 10 * TAU) * r, .55, math.cos(i / 10 * TAU) * r) for i in range(10)], [tuple(range(10))[::-1]], tint(c, .7)); lat(k, [(.094, .56), (.092, .592), (.084, .638)], [band, tint(c, 1.08)], 8, cap=tint(c, 1.12)); [huia(k, (.075, .58, -.05), .16, (-.2, 0, -.3 - i * .4)) for i in range(fed)]
def tuch59(k, haut=H59, c=T, haar=HA59, fed=0, enden=True):
    """Kopftuch der Musketenzeit, hinten geknotet"""
    head(k, haut, haar, hairs=False); glocke(k, [(.099, .543), (.101, .575), (.07, .625), (0, .64)], [ROT if c == T else WEI, c, tint(c, .94)], 8, m=None); enden and [fl(k, [(0, .56, -.095), (q * .035, .565, -.09), (q * .06, .47, -.13), (q * .03, .455, -.135)], c) for q in (1, -1)]; [huia(k, (q * .05, .6, -.05), .16, (-.25, 0, -q * .4)) for q in ((1, -1)[:fed])]
def muetze59(k, haut=H59, c=MAR, band=T, haar=HA59, fed=1, schirm=LED2):
    """Schirmmütze der Uniformzeit mit Feder"""
    head(k, haut, haar, hairs=False); k.ball(haar, (0, .515, -.03), (.088, .06, .066), 0, 0, (0, 0, 0)); lat(k, [(.098, .55), (.098, .583), (.112, .612), (.098, .64)], [band, c, c], 8, (0, 0, -.004), PI / 8, cap=tint(c, 1.15)); fl(k, [(-.07, .555, .068), (.07, .555, .068), (.05, .54, .135), (-.05, .54, .135)], schirm); kiste(k, MES, (0, .56, .094), (.028, .03, .01), ohne=(0, 3)); [huia(k, (.07, .6, -.02), .16, (-.2, .3, -.25 - i * .35)) for i in range(fed)]
# ---------- Umhänge ----------
def korowai(k, c=T, l=.3, w=1., schnur=SCH, borte=True, A=1.28, C=(ROT, WEI), innen=FL3, kragen_=True, y0=.435):
    """Umhang aus Flachs: um Rücken und Seiten gelegt, unten Tāniko-Borte, außen hängende schwarze Schnüre"""
    n = 6; Q = ((0, .1, .076), (.45, .148, .115), (.88, .184, .152), (1, .192, .16)); p = lambda a, j, o=0.: (math.sin(a) * (Q[j][1] * w + o), y0 - l * Q[j][0], -.006 - math.cos(a) * (Q[j][2] * w + o)); W = [-A + 2 * A * i / n for i in range(n + 1)]
    for j in range(3):
        f = (SCH if borte else c) if j == 2 else c
        for i in range(n): V = [p(W[i], j), p(W[i], j + 1), p(W[i + 1], j + 1), p(W[i + 1], j)]; ein(k, V[::-1], f); ein(k, V, innen)
    if borte:
        for i in range(n): a, b = p(W[i], 3, .003), p(W[i + 1], 3, .003); t = p((W[i] + W[i + 1]) / 2, 2, -.004); ein(k, [b, a, t], C[i % len(C)])
    if schnur:
        for i in range(n):
            for j, u in ((0, .5), (1, .5)): a = (W[i] + W[i + 1]) / 2 + (.12 if j else -.1); q0, q1 = p(a, j, .004), p(a, j + 1, .004); s = V3(q0).lerp(V3(q1), .3 + .1 * (i % 2)); e = V3(q0).lerp(V3(q1), .86); d = V3((math.cos(a), 0, math.sin(a))) * .008; ein(k, [tuple(s - d), tuple(s + d), tuple(e)], schnur)
    if kragen_: lat(k, [(.146 * w, .352), (.132 * w, .4), (.06, .447)], c, 8, ph=PI / 8, s=(1, 1, .84), cap=False, m=mt(c))
def federn(k, c=(KIW, KIW2, KIW), l=.31, w=1., A=1.28, saum=T, rein=4, kragen_=T, y0=.437):
    """Federmantel: Reihen dachziegelartig gelegter Federn"""
    n = 6; g = lambda a, t, o=0.: (math.sin(a) * ((.1 + (.196 - .1) * t ** .8) * w + o), y0 - l * t, -.006 - math.cos(a) * ((.077 + (.165 - .077) * t ** .8) * w + o)); W = [-A + 2 * A * i / n for i in range(n + 1)]
    for i in range(n): ein(k, [g(W[i], 0), g(W[i], .97), g(W[i + 1], .97), g(W[i + 1], 0)], FL3)
    for j in range(rein):
        t0, t1 = j / rein, (j + 1) / rein; f = saum if saum and j == rein - 1 else c[j % len(c)]
        for i in range(n):
            a, b = W[i], W[i + 1]; ein(k, [g(b, t0, .001), g(b, t1 - .06, .016), g(a, t1 - .06, .016), g(a, t0, .001)], f if (i + j) % 3 else tint(f, 1.14) if f != T else T); ein(k, [g(b, t1 - .06, .016), g((a + b) / 2, t1 + .05, .018), g(a, t1 - .06, .016)], f)
    if kragen_: lat(k, [(.164 * w, .338), (.146 * w, .398), (.06, .452)], [kragen_, kragen_], 8, ph=PI / 8, s=(1, 1, .92), cap=False, m=mt(kragen_))
# ---------- Rumpf ----------
def piupiu(k, w=1., C=(FL, SCH), n=9, y0=.234, y1=.108, unter=T, z=0., breit=.66):
    """Rock aus gerollten Flachsstreifen: helle Stränge mit schwarz gefärbten Feldern, dazwischen der Unterrock"""
    for i in range(n):
        a = (i + .5) / n * TAU; b = PI / n * breit; g = lambda e, t, o=.004: (math.sin(a + e * b) * ((.1 + .036 * t) * w + o + z), y0 - (y0 - y1) * t, math.cos(a + e * b) * ((.1 + .036 * t) * w + o + z) * .82)
        ein(k, [g(-1, .5), g(1, .5), g(1, 0), g(-1, 0)], C[0]); ein(k, [g(-1, 1.04), g(1, 1.04), g(1, .5), g(-1, .5)], C[1] if i % 2 else C[0])
def bund(k, c=T, w=1.): lat(k, [(.105 * w, .222), (.103 * w, .256)], SCH, 8, ph=PI / 8, s=(1, 1, .8), cap=False); [ein(k, [(x - .019, .224, .0825 * w), (x + .019, .224, .0825 * w), (x, .254, .0815 * w)], q, mt(q)) for x, q in ((-.022, c), (.022, c))]
def pari(k, c=T, rock=T, w=1., piu=True, C=(FL, SCH), lang=False, brust=True):
    """Gewebtes Oberteil mit Tāniko-Feld und Piupiu"""
    torso(k, c, mt(c), rock, mt(rock), SCH, w, lang); piu and not lang and piupiu(k, w, C); bund(k, WEI if c == T else T, w)
    if brust: ein(k, [(-.05, .315, .079 * w), (.05, .315, .079 * w), (.046, .372, .0775 * w), (-.046, .372, .0775 * w)], SCH); zacken(k, (-.048, .318, .0795 * w), (.048, .318, .0795 * w), .05, (ROT, WEI, ROT), 3, (0, 0, .002))
def weste(k, c=FL, rock=T, w=1., band=T, C=(FL, SCH)):
    """Dichtes Flachsgewebe als Kampfweste, schräg gebunden"""
    torso(k, c, mt(c), rock, mt(rock), SCH, w); piupiu(k, w, C); bund(k, T, w); strap(k, 1, band, .036, f=w * 1.01, m=mt(band))
def jacke(k, c=MAR, w=1.02, rock=T, knopf=MES, kragen_=ROT, gurt=LED2, saum=None, offen=None):
    """Uniform- oder Seemannsjacke, darunter der Wickelrock"""
    torso(k, c, mt(c), rock, mt(rock), gurt, w); rohr(k, c, (0, .165, 0), .124 * w, .062, 8, .84, m=mt(c), sq=.82); [ein(k, [(x - .007, y, .086 * w), (x + .007, y, .086 * w), (x + .007, y + .013, .086 * w), (x - .007, y + .013, .086 * w)], knopf) for x in (-.024, .024) for y in (.275, .32, .365)]; lat(k, [(.072, .418), (.064, .455)], kragen_, 7, s=(1, 1, .9), cap=False, m=mt(kragen_)); saum and lat(k, [(.1345 * w, .112), (.1305 * w, .136)], saum, 8, s=(1, 1, .82), cap=False, m=mt(saum))
def karo(k, w=1., C=(ROT, WEI)): [lat(k, [((.1345 - .035 * (y - .112)) * w, y), ((.1335 - .035 * (y - .1)) * w, y + .016)], c, 8, s=(1, 1, .82), cap=False) for y, c in ((.118, C[0]), (.152, C[1]))]      # Streifen des Deckenrocks
def anhaenger(k, w=1.): stange(k, GST, (0, .352, .084 * w), (0, .298, .087 * w), .0125, 4, .55, anfang=True, ende=True); fl(k, [(-.05, .428, .064), (-.043, .43, .064), (.003, .35, .0835 * w), (-.003, .35, .0835 * w)], SCH); fl(k, [(.043, .43, .064), (.05, .428, .064), (.003, .35, .0835 * w), (-.003, .35, .0835 * w)], SCH)
# ---------- Armwickel statt Schild ----------
def armwickel(k, p, ry, c=T, borte=True, l=.2, w=.15):
    """Dicker Umhang, um den Unterarm gewickelt: fängt Hiebe ab. Der Rest hängt als breites Tuch herab"""
    with k.at((p[0] + .012, p[1] - .005, p[2] - .035), ry):
        lat(k, [(.036, -.012), (.056, .0), (.06, .06), (.044, .085)], [tint(c, .92) if c != T else T, c, c], 6, cap=c, m=mt(c)); two(k, [(-w * .46, .062, .04), (0, .07, .062), (w * .46, .062, .04), (w * .56, -l * .82, .045), (0, -l * .82, .078), (-w * .56, -l * .82, .045)], [(0, 1, 4, 5), (1, 2, 3, 4)], c, mt(c))
        borte and (two(k, [(-w * .56, -l * .82, .045), (0, -l * .82, .078), (w * .56, -l * .82, .045), (w * .58, -l, .047), (0, -l, .081), (-w * .58, -l, .047)], [(0, 1, 4, 5), (1, 2, 3, 4)], SCH), zacken(k, (-w * .57, -l * .985, .047), (0, -l * .985, .08), l * .16, (ROT, WEI), 2), zacken(k, (0, -l * .985, .08), (w * .57, -l * .985, .047), l * .16, (ROT, WEI), 2), [ein(k, [(q * w * .26 - .007, .035, .054), (q * w * .28, -l * .55, .0645), (q * w * .26 + .007, .035, .054)], SCH) for q in (1, -1)])
# ---------- Waffen ----------
def quer(k, o, d):
    """Achsen für eine Stangenwaffe: y entlang d, z nach vorn"""
    y = V3(d).normalized(); x = y.cross(V3((0, 0, 1))).normalized(); z = x.cross(y).normalized(); k.st.append(k.st[-1] @ Matrix.Translation(V3(o)) @ Matrix((x, y, z)).transposed().to_4x4())
def taiaha(k, a, b, L=1.36, unten=.12, s=1., kranz=ROT):
    """Taiaha durch die Fäuste a (oben) und b (unten): unten das flache Schlagblatt, oben die beschnitzte Spitze mit Federkranz; nur Kerben und eine schlichte Spirale"""
    A, B = V3(a), V3(b); d = (A - B).normalized(); u = B - d * unten; o = u + d * L; stange(k, HO, u + d * L * .3, o - d * .15, .015 * s, 6); quer(k, u, d)
    P = [(-.012, 0), (.012, 0), (.03, .1), (.027, .28), (.014, L * .32), (-.014, L * .32), (-.027, .28), (-.03, .1)]; V = [(x * s, y, e * .009) for e in (1, -1) for x, y in P]; n = len(P); k.add(V, [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], HO, jit=.03); k.st.pop()
    quer(k, o - d * .18, d); lat(k, [(.018 * s, -.055), (.05 * s, -.02), (.03 * s, .02)], [kranz, WEI], 7, cap=False, m=None); P = [(-.018, 0), (.018, 0), (.034, .055), (.026, .1), (.0, .2), (-.026, .1), (-.034, .055)]; n = 7; V = [(x * s, y, e * .013) for e in (1, -1) for x, y in P]; k.add(V, [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], HO2, jit=.03)
    [ein(k, [(x * s, y, e * .0145) for x, y in ((-.016, .055), (0, .035), (.016, .055), (0, .085))][::e], BEI) for e in (1, -1)]; k.st.pop(); q = B.lerp(A, .5); stange(k, T, q - d * .035, q + d * .035, .02, 6, m='t')
def taiaha1(k, H, L=1.12, low=-.24, lean=.12, s=1.): a = V3((H[0], H[1] + .02, H[2])); taiaha(k, a, a - V3((0, 1, lean)) * .05, L, -low - .03, s)      # einhändig, aufrecht
def huata(k, H, L=1.3, c=HO, s=1., quaste=T):
    """Sehr langer Stoßspeer aus einem Stück, Spitze im Feuer gehärtet, Federbund darunter"""
    b, a = schaft(k, H, L, -.26, c, .0125); d = V3((0, math.cos(a), math.sin(a))); b = V3(b); stange(k, HO2, b - d * .02, b + d * .17 * s, .021 * s, 5, .02); q = b - d * .1; quer(k, q, d); lat(k, [(.012, -.045), (.04 * s, -.01), (.018, .05)], [WEI if quaste == T else SCH, quaste], 6, cap=False, m=None); k.st.pop()
def tewha(k, H, L=.56, s=1., c=HO, fed=(WEI, ROT)):
    """Tewhatewha: langer Stiel, oben ein Viertelkreis wie ein Axtblatt, darunter ein Federbüschel; geschlagen wird mit dem geraden Rücken"""
    with k.at(H, 0, s, .42):
        stange(k, c, (0, -.17, 0), (0, L, 0), .0145, 5, anfang=True, ende=True); k.cone(c, (0, -.17, 0), .0145, -.07, 5); plate(k, [(.014, L + .055), (-.012, L + .055), (-.075, L + .03), (-.115, L - .03), (-.125, L - .1), (-.02, L - .075), (.014, L - .1)], .022, c)
        ein(k, [(.0125, L + .035, -.02), (.0125, L - .05, -.03), (.0125, L - .07, -.1), (.0125, L + .0, -.08)], ROT); ein(k, [(-.0125, L + .035, -.02), (-.0125, L + .0, -.08), (-.0125, L - .07, -.1), (-.0125, L - .05, -.03)], ROT)
        [fl(k, [(0, L - .09, -.045 - i * .035), (.012 * (1 - 2 * (i % 2)), L - .24, -.065 - i * .035), (0, L - .27, -.04 - i * .035)], f) for i, f in enumerate((*fed, fed[0]))]; stange(k, T, (0, .06, 0), (0, .115, 0), .0195, 5, m='t')
def patu(k, H, c=GST, L=.25, s=1., ang=1.2):
    """Patu: kurze flache Keule in Tropfenform, Griffknauf und Handschlaufe. Flach nach vorn gehalten, damit das Gesicht frei bleibt"""
    with k.at(H, .0, s, ang):
        P = [(-.016, -.05), (.016, -.05), (.015, .03), (.045, L * .55), (.056, L * .8), (.036, L), (0, L * 1.06), (-.036, L), (-.056, L * .8), (-.045, L * .55), (-.015, .03)]; plate(k, P, .024, c); plate(k, [(x * .72, L * .8 + (y - L * .8) * .6) for x, y in P[3:10]], .031, tint(c, 1.25)); kiste(k, tint(c, .8), (0, -.068, 0), (.036, .022, .042), ohne=()); fl(k, [(0, -.05, .012), (0, -.13, .035), (0, -.13, .05), (0, -.045, .02)], T, 't')
def wurfspeer(k, H, L=.82, spitze=HO2, quaste=T, c=HO):
    """Wurfspeer in der hängenden Hand: Spitze vorn unten, Federn hinten"""
    x, y, z = H; d = V3((0, -.52, .85)).normalized(); m = V3((x, y, z)); a, b = m - d * L * .5, m + d * L * .42; stange(k, c, a, b, .0115, 5, anfang=True); stange(k, spitze, b, b + d * .13, .019, 5, .02); quaste and [fl(k, [tuple(a + V3((q * .004, 0, 0))), tuple(a + d * .13), tuple(a + d * .05 + V3((q * .04, .0, 0))), tuple(a - d * .04 + V3((q * .035, 0, 0)))], quaste) for q in (1, -1)]
def kotaha(k, H):
    """Schnurstock in der linken Hand, die Schnur hängt in einer Schlaufe"""
    x, y, z = H; stange(k, HO, (x + .05, y - .14, z - .01), (x - .07, y + .19, z + .02), .012, 5, anfang=True, ende=True); perle(k, BEI, (x - .072, y + .195, z + .02), .019); schlauch(k, FL, [(x - .07, y + .185, z + .025), (x - .1, y + .02, z + .05), (x - .04, y - .12, z + .06), (x + .03, y - .09, z + .01)], [.0065] * 4, 3)
def buendel(k, H, n=3, L=.86):
    x, y, z = H
    for i in range(n): q = (i - (n - 1) / 2) * .032; a, b = V3((x + .1 + q * .7, y - .22, z + .012 * i)), V3((x - .2 - q * 1.5, y - .22 + L * .8, z - .02)); e = b + (b - a) * .2; stange(k, HO if i % 2 else HO2, a, b, .0105, 4); stange(k, FL2, b, e, .018, 4, .02)
    stange(k, T, (x - .025, y + .075, z - .004), (x - .04, y + .115, z - .006), .042, 6, m='t')
def muschelhorn(k, H):
    """Pūtātara: Schneckenhorn mit Mundstück aus Holz und Federn, an den Mund gehoben"""
    x, y, z = H; a, b, c, d = V3((x - .06, y + .15, z + .0)), V3((x - .035, y + .11, z + .05)), V3((x + .0, y + .06, z + .1)), V3((x + .025, y + .055, z + .17)); schlauch(k, [HO, 0xf0dcc0, 0xe8b48a], [a, b, c, d], [.011, .018, .05, .036], 6, ende=True); [perle(k, 0xf6ead4, tuple(c + V3((q * .036, .032, -.012 + i * .03))), .017) for i in range(2) for q in (1, -1)]; [fl(k, [tuple(b), tuple(b + V3((q * .012, -.1, .02))), tuple(b + V3((q * .03, -.09, .0)))], f) for q, f in ((1, WEI), (-1, SCH))]
def stab59(k, H):
    """Gehstock mit Farnspirale, darüber das Licht"""
    x, y, z = stab_(k, H, .6, c=HO); schlauch(k, HO, [(x, y - .02, z), (x + .045, y + .04, z), (x + .035, y + .1, z), (x - .02, y + .11, z), (x - .03, y + .065, z)], [.016, .017, .015, .013, .009], 5, ende=True); licht(k, (x + .006, y + .17, z), .052); [fl(k, [(x, y - .06, z + .012), (x + q * .045, y - .1, z + .015), (x + q * .035, y - .19, z + .01), (x + q * .005, y - .13, z + .014)], 0x5f9a4c) for q in (1, -1)]
def kete(k, H, c=FL2, voll=0x5f9a4c): x, y, z = H; lat(k, [(.05, -.13), (.062, -.03)], c, 6, (x, y - .01, z + .02), cap=voll, s=(1.1, 1, .7)); ein(k, [(x - .045, y - .115, z + .061), (x + .045, y - .115, z + .061), (x, y - .055, z + .064)], SCH); voll and [k.cone(voll, (x + a, y - .05, z + .02), .026, .075, 4) for a in (-.03, .03)]
def fahne59(k, H):
    """Fahne: Spielerfarbe, Rand aus Dreiecken, schlichte weiße Farnspirale; am Mast Federn"""
    x, y, z = mast_(k, H, 1.2, c=HO, knauf=None); k.st.append(k.st[-1] @ Matrix.Translation((x, y, z))); lat(k, [(.018, -.06), (.055, -.02), (.02, .03)], [ROT, WEI], 7, cap=False, m=None); k.cone(BEI, (0, .0, 0), .024, .13, 5); k.st.pop(); y -= .08; w, h = .46, .4; f = lambda u: (x - w * u, z - .03 * u + .012 * math.sin(u * 4.2)); X = [f(0), f(.33), f(.66), f(.84), f(1)]
    for i in range(4): (a, b), (c, d) = X[i], X[i + 1]; g = T if i < 3 else SCH; fl(k, [(a, y, b), (a, y - h, b), (c, y - h, d), (c, y, d)], g)
    n = 4; (a, b), (c, d) = X[3], X[4]; [fl(k, [(a - .002, y - h * i / n, b + e * .004), (a - .002, y - h * (i + 1) / n, b + e * .004), (c + .006, y - h * (i + .5) / n, d + e * .004)], ROT if i % 2 else WEI) for i in range(n) for e in (1, -1)]
    for e in (1, -1):
        with k.at((x - w * .42, y - h * .5, f(.42)[1] + e * .016), 0 if e > 0 else PI, 1, 0, -e * PI / 2): koru(k, .115, WEI, 0, -e, .15, 9)
def glutkorb(k, H, s=1.):
    """Körbchen mit glühenden Holzstücken an einer Schnur"""
    x, y, z = H; y -= .02; lat(k, [(.03 * s, -.11 * s), (.062 * s, -.075 * s), (.058 * s, -.02 * s)], [HO2, 0x8a6a3e], 7, (x, y, z + .035), cap=0x2a1a14); [stange(k, FL2, (x + q * .05 * s, y - .025 * s, z + .035), (x, y + .035, z + .01), .006, 3) for q in (1, -1)]; k.ball(0xffa040, (x, y - .018 * s, z + .035), (.042 * s, .022, .042 * s), 0, .1, m='g'); perle(k, EMBER, (x + .02, y + .02, z + .045), .012, 'g')
def rueckenkorb(k, voll=(0xc87a4a, 0xa85a3a, 0xe0b070)): lat(k, [(.07, 0), (.085, .13)], FL2, 7, (0, .23, -.15), cap=FL3); lat(k, [(.0785, .05), (.081, .08)], T, 7, (0, .23, -.15), cap=False, m='t'); [perle(k, c, (x, .37, -.15 + z), .034) for (x, z), c in zip(((.035, .02), (-.04, .0), (0, -.035)), voll)]
def pulverhorn(k, s=-1): schlauch(k, [BEI, BEI], [(s * .1, .27, .05), (s * .14, .2, .035), (s * .135, .14, -.03)], [.012, .022, .028], 5, ende=True)
def patronen(k, s=1): strap(k, s, LED2, .034, f=1.04); [kiste(k, MES, (s * x, y, .088), (.014, .03, .014), (0, 0, s * -.75), ohne=(0, 3)) for x, y in ((.05, .36), (.02, .322), (-.01, .286))]
bf = lambda haut=H59, band=None, schuh=None: lambda k: barfuss(k, haut, schuh, band)
SO = lambda c=T, z=None, w=1., haut=None: a_(c, None, w, z and stulpe(z, 1.1, .6, .8), haut)
NA = lambda haut=H59, z=T, w=1.: a_(haut, None, w, oberarm(z), haut)       # nackter Arm mit gewebtem Armband
V59 = Volk(59, H59,
    bein={'*': bf(), 'worker': bf(HB59), 'worker_1': bf(HC59), 'scout': bf(HB59, WEI), 'spear': bf(HB59), 'spear_1': bf(H59, ROT), 'sword': bf(HC59, SCH), 'sword_1': bf(HB59, T), 'archer': bf(HD59), 'archer_1': bf(HC59, FL2), 'xbow': bf(H59, SCH), 'healer': bf(HC59, None, FL2), 'banner': bf(H59, WEI), 'gunner': bf(HB59, T), 'musk': lambda k: hose(k, FL3, HB59, 1.), 'skirm': bf(HD59, FL2), 'gren': bf(HB59, FL2, FL2), 'keg': lambda k: hose(k, MAR2, HC59, 1.02)},
    arm={'*': NA(), 'worker': NA(HB59), 'worker_1': SO(T, WEI, 1., HC59), 'scout': NA(HB59, WEI), 'spear': NA(HB59), 'spear_1': SO(T, SCH, 1.02), 'sword': NA(HC59, SCH), 'sword_1': NA(HB59, T, 1.05), 'archer': NA(HD59), 'archer_1': SO(T, FL2, 1., HC59), 'xbow': NA(H59, T, 1.04), 'healer': SO(FL, T, 1.06, HC59), 'banner': SO(T, WEI, 1.02), 'gunner': NA(HB59, T, 1.03), 'musk': SO(MAR, T), 'skirm': SO(0x8a7a5a, T, 1., HD59), 'gren': NA(HB59, FL2, 1.05), 'keg': SO(WEI, T, 1.04, HC59)},
    rumpf={'*': lambda k: pari(k), 'worker': lambda k: (pari(k, FL2, T, 1.02, True, (FL, FL3), False, False), strap(k, 1, T, .04, f=1.03, m='t')), 'worker_1': lambda k: (pari(k, T, SCH, .98, True, (FL, T)), lat(k, [(.142, .345), (.128, .395), (.06, .44)], [ROT, WEI], 8, ph=PI / 8, s=(1, 1, .84), cap=False)), 'scout': lambda k: pari(k, T, ROT, .97), 'spear': lambda k: weste(k, FL2, T, 1.02), 'spear_1': lambda k: pari(k, T, T, 1.03, True, (WEI, SCH)), 'sword': lambda k: weste(k, SCH, T, 1.02, WEI), 'sword_1': lambda k: (pari(k, FL, T, 1.05, True, (WEI, SCH), False, False), anhaenger(k, 1.05)),
           'archer': lambda k: weste(k, FL3, T, .98), 'archer_1': lambda k: pari(k, T, SCH, 1., True, (FL2, ROT)), 'xbow': lambda k: weste(k, 0xb79a5c, T, 1.04, T, (FL, ROT2)), 'healer': lambda k: (torso(k, FL, 'v', FL, 'v', T, 1.02, True), taniko(k, .05, .157, .045, (T, WEI), n=8, r2=.145)), 'banner': lambda k: pari(k, T, ROT, 1.04, True, (WEI, SCH), False, False), 'gunner': lambda k: (weste(k, FL2, T, 1.03, LED), pulverhorn(k)), 'musk': lambda k: (jacke(k, MAR, 1.02, T, saum=WEI), strap(k, 1, WEI, .024, f=1.06), kiste(k, LED2, (-.112, .16, .0), (.045, .06, .08), ohne=())),
           'skirm': lambda k: (jacke(k, 0x8a7a5a, 1., T, HO, FL, SCH), karo(k, 1.), patronen(k)), 'gren': lambda k: (pari(k, T, FL3, 1.06, True, (FL2, ROT2), False, False), schuerze(k, LED, .12, .14, .1, .125)), 'keg': lambda k: (torso(k, WEI, 'v', T, 't', ROT, 1.05), karo(k, 1.05), schuerze(k, LED, .13, .13, .1, .125))},
    kopf={'*': lambda k: haarknoten(k), 'worker': lambda k: haarknoten(k, HB59, HA2, 0, False, T, ohr=None), 'worker_1': lambda k: langhaar(k, HC59, HA2, T, 0, .17, 0xe8d060), 'scout': lambda k: haarknoten(k, HB59, HA59, 1, False, WEI), 'spear': lambda k: haarknoten(k, HB59, HA2, 1, False), 'spear_1': lambda k: haarknoten(k, H59, HA59, 2, True, T), 'sword': lambda k: haarknoten(k, HC59, HA59, 2, False, ROT), 'sword_1': lambda k: haarknoten(k, HB59, HA59, 3, True, T), 'archer': lambda k: langhaar(k, HD59, HA59, T, 1, .1), 'archer_1': lambda k: langhaar(k, HC59, HA2, WEI, 2, .15), 'xbow': lambda k: haarknoten(k, H59, HA59, 1, True, T),
          'healer': lambda k: langhaar(k, HC59, GRAU, T, 1, .16, None), 'banner': lambda k: haarknoten(k, H59, HA59, 2, False, WEI, ohr=None), 'gunner': lambda k: haarknoten(k, HB59, HA2, 1, False, T), 'musk': lambda k: muetze59(k, H59, MAR, T, HA59, 1), 'skirm': lambda k: tuch59(k, HD59, T, HA59, 1), 'gren': lambda k: haarknoten(k, HB59, HA59, 0, False, ROT), 'keg': lambda k: potae(k, HC59, HA2, .15, FL2, T)},
    ruecken={'*': NIX, 'worker': rueckenkorb, 'worker_1': NIX, 'spear': lambda k: korowai(k, T, .24, .92, SCH, False), 'spear_1': lambda k: korowai(k, T, .28, .98), 'sword': NIX, 'sword_1': lambda k: federn(k, (KIW, KIW2), .29, .98, saum=T, kragen_=T, rein=3), 'archer': NIX, 'archer_1': lambda k: korowai(k, T, .2, .9, None, True, kragen_=False), 'xbow': NIX, 'healer': lambda k: korowai(k, T, .3, 1.02, None, True, C=(WEI, FL), A=1.2), 'banner': lambda k: korowai(k, WEI, .31, 1.02, None, True, C=(T, WEI)), 'gunner': lambda k: korowai(k, T, .2, .9, None, False, kragen_=False), 'musk': lambda k: korowai(k, T, .27, .96, SCH, True, kragen_=False), 'skirm': lambda k: (stange(k, FL2, (-.1, .33, -.115), (.1, .33, -.115), .04, 6, anfang=True, ende=True), stange(k, T, (-.03, .33, -.115), (.03, .33, -.115), .044, 6, m='t')), 'gren': lambda k: lat(k, [(.06, 0), (.075, .13)], FL3, 7, (0, .23, -.14), cap=HO2)},
    schild={'*': armwickel, 'spear': lambda k, p, ry: armwickel(k, p, -.3, FL2), 'spear_1': lambda k, p, ry: armwickel(k, p, -.3, T, True, .22, .16), 'sword': lambda k, p, ry: armwickel(k, p, -.3, T, True, .22, .17), 'sword_1': lambda k, p, ry: armwickel(k, p, -.3, T, True, .2, .15)},
    speer={'*': huata, 'spear_1': lambda k, H: huata(k, H, 1.46, HO, 1.15)}, klinge={'*': tewha, 'sword_1': lambda k, H: tewha(k, H, .62, 1.08, HO2, (WEI, SCH))}, signal=muschelhorn, stab={'*': stab59, 'scout': muschelhorn}, linke={'healer': kete, 'archer': kotaha, 'xbow': buendel, '*': NIX}, fahne=fahne59, bombe={'*': glutkorb, 'archer': wurfspeer, 'archer_1': lambda k, H: wurfspeer(k, H, .86, BEI), 'xbow': lambda k, H: wurfspeer(k, H, .98, HO2, ROT, HO)},
    gewehr={'gunner': dict(L=.62, r=.0145, stock=0x6a4426, metal=0x8a9096), 'musk': dict(L=.74, r=.0135, stock=0x7a4a28, metal=0x7d868e), 'skirm': dict(L=.84, r=.0125, stock=0x5a3822)},
    fass=lambda k: (lat(k, [(.088, 0), (.12, .07), (.12, .15), (.088, .225)], [HO, T, HO], 9, cap=LED2), [lat(k, [(.123, y), (.123, y + .016)], EIS, 9, cap=False) for y in (.055, .15)], funke(k, LUNTE)))
G59 = globals()
# ====================================================================== zu Fuß statt zu Pferd, Werfer statt Bogner
def neig(f, a=.1):
    """Oberkörper leicht nach vorn geneigt"""
    def g(k):
        with k.at((0, .19, 0), 0, 1, a), k.at((0, -.19, 0)): f(k)
    return g
WERFER = {r: figur(Neu(V59, {'*': r}), 'gren') for r in ('archer', 'archer_1', 'xbow')}
SPAEHER = figur(Neu(V59, {'*': 'scout'}, rumpf=neig(lambda k: V59('rumpf', 'scout', k)), kopf=neig(lambda k: V59('kopf', 'scout', k)), ruecken=neig(lambda k: korowai(k, T, .19, .9, None, True, kragen_=False))), 'healer')
# ====================================================================== eigene Einheit: Toa mit Taiaha
def u_f59(k, haut=H59, L=1.36):
    """Meister der Taiaha: der lange Stab schräg vor dem Körper in beiden Händen, Piupiu, kurzer Federkragen, Haarknoten mit drei Federn"""
    bf(haut, T)(k); pari(k, T, T, 1.06, True, (WEI, SCH)); haarknoten(k, haut, HA59, 3, True, T); anhaenger(k, 1.1); federn(k, (KIW, KIW2), .24, .98, saum=T, rein=3)
    a, b = (-.045, -.04, .135), (.088, -.255, .125)                        # Fäuste, jeweils ab der eigenen Schulter
    def aermel(k, s, E, H): arm(k, s, haut, 'v', haut, E=E, H=H, w=1.12); oberarm(T, 1.17, -.24, .7)(k, s, E, H); stulpe(WEI, 1.12, .62, .78)(k, s, E, H)
    arms(k, lambda k: (aermel(k, 1, (.045, -.085, .045), a), taiaha(k, a, (b[0] - 2 * SX * 1.06, b[1], b[2]), L)), lambda k: aermel(k, -1, (-.03, -.13, .03), b), w=1.06)
def g59(k):
    """Wache: hoher Haarknoten im roten Band, drei Federn, weiße Feder quer"""
    haarknoten(k, HC59, HA59, 3, True, ROT)
SPAET = copy.copy(V59); SPAET.rumpf = {**V59.rumpf, 'sword_1': lambda k: jacke(k, T, 1.04, SCH, MES, WEI, LED2, WEI)}; SPAET.arm = {**V59.arm, 'sword_1': SO(T, WEI, 1.04, HC59)}; SPAET.bein = {**V59.bein, 'sword_1': bf(HC59, WEI)}; SPAET.kopf = {**V59.kopf, 'gunner': lambda k: muetze59(k, HB59, T, WEI, HA59, 1)}
ALL = {n: U(sparsam(WERFER.get(r) or (SPAEHER if r == 'scout' else figur(V59, r)), [G59])) for r in ROLLEN if r.replace('_1', '') not in ('rider', 'knight', 'drag') for n in [f"u_{r.replace('_1', '')}_f59{'_1' if r.endswith('_1') else ''}"]} | {'u_f59': U(sparsam(u_f59, [G59]))} | {n: f for n, f in spaete(SPAET, g59, EIS, WEI, G59).items() if 'cuir' not in n}
