# Trachten des Volkes 65 Nubier (Reich von Kusch), siehe tracht.py: gewebte Gewänder mit breiter Mittelbahn in Spielerfarbe, breite Goldkragen, Armreife an Ober- und Unterarm, Lederpanzer aus Streifen und Schuppen,
# Straußenfedern im kurzen Haar, goldene Kappen, hohe schmale Fellschilde, Speere mit breitem Eisenblatt, sehr lange einfache Bogen. Frauen und Männer, vier Hauttöne, alle gut bekleidet.
# Pferde tragen eine Straußenfeder, der Dragoner reitet ein Kamel. Dazu die eigene Einheit u_f65 (Bogenschütze von Ta-Seti).
from tracht import *
from neuvolk import spaete, sparsam
from schlank import ringe_s as ringe, stange, schlauch, kiste
import spaet as SP
HT = dict(a=0x5e3b29, b=0x77503a, c=0x4b3023, d=0x8d6248)
H65, HA65, GRAU = HT['a'], 0x17100e, 0xb4aca4
WE, WE2, ROT, ROT2, OCK, TUE, SW = 0xf6ecd6, 0xdcc9a6, 0xb03a2c, 0x7e2a22, 0xe2a23a, 0x2c7a74, 0x2e2420
LED, LED2, LED3, HO, GO, EI, EI2, FED = 0x9a5f38, 0x5f3a24, 0xbb7f4c, 0x7a4c2c, 0xecb63e, 0xccd3da, 0x6a717a, 0xfaf4e6
# ---------- Rumpf ----------
def bahn(k, c=T, w=1., lang=True, breit=.05, C2=OCK, hinten=True):
    """Breite gewebte Mittelbahn vorn und hinten, unten mit Raute und Borte"""
    r = .15 if lang else .128; y0 = .055 if lang else .118; z0 = r * w * .82 + .006; z1 = .087 * w
    for s in (1, -1) if hinten else (1,):
        with k.at((0, 0, 0), 0 if s > 0 else PI):
            k.add([(-breit * 1.25, y0, z0), (breit * 1.25, y0, z0), (breit, .235, z1), (-breit, .235, z1)], [(0, 1, 2, 3)], c, mt(c), jit=.01); ym = (y0 + .235) / 2; zm = (z0 + z1) / 2 + .004; d = .034; k.add([(0, ym - d, zm + .008), (breit * .7, ym, zm), (0, ym + d, zm - .008), (-breit * .7, ym, zm)], [(0, 1, 2, 3)], C2, jit=.01)
def gewand(k, c=WE, st=T, w=1., lang=True, gurt=ROT, saum=ROT, oben=None, breit=.05):
    """Gewebtes Gewand: Farbbahn über Rock und Rücken, bunte Saumborte"""
    o = oben or c; torso(k, o, mt(o), c, mt(c), gurt, w, lang); y0, r = (.05, .15) if lang else (.115, .128); lat(k, [(r * w * 1.012, y0 - .002), (r * w * .965, y0 + .034)], saum, 8, s=(1, 1, .82), cap=False, m=mt(saum)); bahn(k, st, w, lang, breit, OCK if st == T else T)
def leder(k, c=LED, rock=T, w=1.05, saum=WE, gurt=GO, lang=False):
    """Lederpanzer aus Streifen über einem Rock in Spielerfarbe mit Webborte"""
    torso(k, c, mt(c), rock, mt(rock), gurt, w, lang); ringe(k, c, LED2, 3, w); y0, r = (.05, .15) if lang else (.115, .128); lat(k, [(r * w * 1.014, y0 - .002), (r * w * .96, y0 + .034)], saum, 8, s=(1, 1, .82), cap=False, m=mt(saum))
def goldkragen(k, w=1., mitte=TUE, r=.148, schmal=False):
    """Breiter Halskragen: Gold, Farbring, Gold"""
    if schmal: return lat(k, [(r * w, .356), (r * .8 * w, .405), (.058, .45)], [GO, mitte], 8, ph=PI / 8, s=(1, 1, .86), cap=False, m=None)
    lat(k, [(r * w, .356), (r * .87 * w, .392), (r * .68 * w, .425), (.058, .45)], [GO, mitte, GO], 8, ph=PI / 8, s=(1, 1, .86), cap=False, m=None)
def riemen(k, s=1, c=LED2, w=1.05): strap(k, s, c, .03, y0=.36, f=w, o=.006)
def fell(k, l=.3, w=.13, c=0xdba650):
    """Leopardenfell über dem Rücken"""
    cape(k, c, 'v', l, w, flare=1.4); [two(k, [(x - .016, y - .013, z - d), (x + .016, y - .013, z - d), (x + .013, y + .015, z), (x - .013, y + .015, z)], [(0, 1, 2, 3)], 0x4a2f1c) for x, y, z, d in ((-.05, .345, -.112, .01), (.05, .31, -.125, .01), (-.075, .245, -.134, .012), (.02, .235, -.15, .012), (.09, .19, -.146, .014), (-.03, .165, -.165, .014))]
# ---------- Kopf ----------
def strauss(k, p, h=.2, c=FED, s=1., neig=0.):
    """Straußenfeder: dichter Busch, Spitze nach hinten gebogen"""
    x, y, z = p; schlauch(k, c, [(x, y, z), (x + neig * .4, y + h * .45, z + .004), (x + neig * .8, y + h * .85, z - .02 * s), (x + neig, y + h, z - .075 * s), (x + neig * 1.05, y + h * .84, z - .115 * s)], [.009, .034 * s, .042 * s, .034 * s, .008], 4)
def bart_(k, c): c and k.ball(c, (0, .456, .05), (.044, .038, .032), 0, 0, (0, 0, 0))
def kopf(k, h='a', feder=None, band=GO, bart=None, haar=HA65, lang=.0):
    """Kurzes dichtes Haar, Stirnband, Straußenfeder"""
    head(k, HT[h], haar, None, hairs=False); bart_(k, bart); lat(k, [(.091, .546), (.1, .59), (.082, .637), (.045, .66), (0, .665)], haar, 8, (0, 0, -.008), PI / 8); k.ball(haar, (0, .515, -.036), (.084, .06, .06), 0, 0, (0, 0, 0)); band and lat(k, [(.099, .546), (.103, .574)], band, 8, (0, 0, -.006), PI / 8, cap=False, m=mt(band)); feder and strauss(k, (.03, .605, -.02), .2, feder)
def zoepfe(k, h='d', band=GO, feder=None, perlen=GO):
    """Viele dünne Zöpfe bis zur Schulter mit Goldperlen, Stirnreif"""
    head(k, HT[h], HA65, None, hairs=False); k.ball(HA65, (0, .56, -.016), (.096, .068, .09), 0, 0, (0, 0, 0))
    for a in (1.35, 2.05, 2.75, 3.53, 4.23, 4.93): x, z = math.sin(a), math.cos(a); k.rod(HA65, (x * .08, .555, z * .076 - .012), (x * .118, .43, z * .104 - .014), .02, 4, .75); abs(a - 3.14) > .7 and k.ball(perlen, (x * .119, .424, z * .105 - .014), .015, 0)
    lat(k, [(.092, .562), (.094, .588)], band, 8, (0, 0, .0), cap=False, m=mt(band)); feder and strauss(k, (.0, .61, -.03), .19, feder)
def tuchkopf(k, h='a', c=WE, band=T, bart=None, zipfel=True):
    """Kopftuch: eng gewickelt, breites Band, hinten geknotet mit zwei Enden"""
    head(k, HT[h], HA65, None, hairs=False); bart_(k, bart); lat(k, [(.098, .535), (.104, .575), (.092, .63), (.05, .665), (0, .672)], c, 8, (0, 0, -.006), PI / 8, m=mt(c)); lat(k, [(.105, .55), (.108, .588)], band, 8, (0, 0, -.006), PI / 8, cap=False, m=mt(band)); zipfel and [two(k, [(e * .008, .575, -.108), (e * .05, .565, -.105), (e * .07, .43, -.15), (e * .02, .42, -.155)], [(0, 1, 2, 3)], band, mt(band)) for e in (1, -1)]
def schleier(k, h='d', c=WE, st=T):
    """Feines Tuch der Frauen: fällt vom Goldreif auf die Schultern"""
    head(k, HT[h], HA65, None, hairs=True); lat(k, [(.099, .55), (.102, .6), (.07, .65), (0, .662)], c, 8, (0, 0, -.004), PI / 8, m=mt(c)); nackentuch(k, c, .592, .2, .1, .142, .045, 6, .75); lat(k, [(.105, .552), (.107, .58)], GO, 8, (0, 0, -.004), PI / 8, cap=False); lat(k, [(.105, .606), (.088, .632)], st, 8, (0, 0, -.004), PI / 8, cap=False, m=mt(st))
def kappe(k, h='a', c=GO, band=T, federn=0, bart=None, streifen=True):
    """Eng anliegende Metallkappe von Kusch: Stirnband in Spielerfarbe, zwei Bänder im Nacken, bis zu zwei hohe Straußenfedern"""
    head(k, HT[h], HA65, None, hairs=False); bart_(k, bart); lat(k, [(.097, .535), (.102, .57), (.09, .632), (.05, .66), (0, .666)], c, 8, (0, 0, -.006), PI / 8, m=mt(c)); lat(k, [(.104, .548), (.106, .578)], band, 8, (0, 0, -.006), PI / 8, cap=False, m=mt(band)); streifen and [two(k, [(e * .012, .56, -.108), (e * .042, .56, -.105), (e * .055, .4, -.135), (e * .022, .4, -.14)], [(0, 1, 2, 3)], band, mt(band)) for e in (1, -1)]
    for i in range(federn): strauss(k, ((i - (federn - 1) / 2) * .055, .65, -.015), .22, FED)
def lederhelm(k, h='a', kamm=T, bart=None):
    """Lederhelm mit Eisenreif, Wangenklappen und Federkamm in Spielerfarbe"""
    head(k, HT[h], HA65, None, hairs=False); bart_(k, bart); lat(k, [(.1, .53), (.108, .56), (.092, .63), (.04, .67), (0, .675)], [EI, LED, LED, LED2], 8, (0, 0, -.006), PI / 8); [two(k, [(e * .088, .545, .035), (e * .096, .545, -.03), (e * .09, .455, -.012), (e * .082, .47, .03)], [(0, 1, 2, 3)], LED2) for e in (1, -1)]
    V = [(.0, y, z) for y, z in ((.62, .1), (.72, .07), (.76, -.02), (.72, -.11), (.6, -.14), (.56, -.1), (.665, -.01))]; k.add([(-.018, y, z) for _, y, z in V] + [(.018, y, z) for _, y, z in V], [(0, 6, 1), (1, 6, 2), (2, 6, 3), (3, 6, 5, 4), (7, 8, 13), (8, 9, 13), (9, 10, 13), (10, 11, 12, 13), (0, 1, 8, 7), (1, 2, 9, 8), (2, 3, 10, 9), (3, 4, 11, 10)], kamm, mt(kamm), jit=.05)
def strohhut(k, h='a', bart=None):
    head(k, HT[h], HA65, None, hairs=True); bart_(k, bart); lat(k, [(.18, .545), (.1, .592), (.07, .64), (0, .66)], [0xe8cf90, 0xd6b56a, 0xb48f4c], 10, (0, 0, -.006)); lat(k, [(.112, .588), (.086, .618)], T, 10, (0, 0, -.006), cap=False, m='t'); k.add([(math.sin(i / 10 * TAU) * .18, .543, math.cos(i / 10 * TAU) * .18 - .006) for i in range(10)], [tuple(range(10))[::-1]], 0x95743c)
# ---------- Schilde und Waffen ----------
def hochschild(k, p, ry, s=1., c=T, fleck=WE, rand=LED2, zier=True):
    """Hoher schmaler Fellschild: oben zugespitzt, unten gerade, Mittelgrat, aufgesetzte Fellflecken, Goldbuckel"""
    w, h = .082 * s, .235 * s; O = [(-w * .92, -h), (w * .92, -h), (w * 1.05, 0), (w * .95, h * .62), (0, h), (-w * .95, h * .62), (-w * 1.05, 0)]; form(k, p, ry, O, c, rand, 1.09, .03, LED, 0.)
    if zier:
        with k.at(p, ry): [k.add([(x - a, y, z), (x, y - b, z), (x + a, y, z), (x, y + b, z)], [(0, 1, 2, 3)], q, jit=.02) for x, y, z, a, b, q in ((0, -h * .52, .023, w * .42, h * .2, fleck), (0, h * .5, .022, w * .4, h * .18, fleck))]; k.cone(GO, (0, 0, .022), .034 * s, .032, 6, (PI / 2, 0, 0))
def speer65(k, H, L=.92, s=1., wimpel=None):
    """Speer mit breitem, blattförmigem Eisen; Wicklung in Spielerfarbe, zwei kleine Federn"""
    b, a = schaft(k, H, L, -.26, HO, .0125); klinge_(k, b, a, [(-.011, -.05), (.011, -.05), (.045 * s, .05 * s), (.034 * s, .14 * s), (0, .25 * s), (-.034 * s, .14 * s), (-.045 * s, .05 * s)], EI, .027); k.cyl(T, (b[0], b[1] - .15, b[2] - .015), .021, .09, 5, 1.1, m='t')
    [two(k, [(b[0], b[1] - .08, b[2] - .01), (b[0] + e * .055, b[1] - .15, b[2] - .02), (b[0] + e * .035, b[1] - .21, b[2] - .025)], [(0, 1, 2)], FED) for e in (1, -1)]
    wimpel and two(k, [(b[0], b[1] - .12, b[2] - .014), (b[0], b[1] - .3, b[2] - .03), (b[0] - .02, b[1] - .24, b[2] - .22), (b[0] - .025, b[1] - .15, b[2] - .36)], [(0, 1, 2, 3)], wimpel, mt(wimpel))
def blattschwert(k, H, s=1., ang=.5):
    """Kurzes Eisenschwert mit blattförmiger Klinge und Goldgriff"""
    with k.at(H, 0, s, ang), k.at((0, 0, 0), .75): plate(k, [(-.02, .03), (.02, .03), (.026, .12), (.04, .25), (.026, .35), (0, .43), (-.026, .35), (-.04, .25), (-.026, .12)], .016, EI); k.box(GO, (0, .018, 0), (.032, .024, .1), b=0); k.rod(LED2, (0, -.05, 0), (0, .03, 0), .014, 5); k.ball(GO, (0, -.062, 0), .024, 0)
def rundaxt(k, H, s=1.):
    """Streitaxt mit halbrunder Klinge"""
    with k.at(H, 0, s, .5): k.rod(HO, (0, -.14, 0), (0, .4, 0), .0145, 5); E = [(0, .2)] + [(.035 + math.cos(a) * .1, .29 + math.sin(a) * .15) for a in [-1.35 + 2.7 * i / 6 for i in range(7)]] + [(0, .38)]; plate(k, E, .02, EI); k.cyl(GO, (0, .24, 0), .021, .1, 5); k.cyl(T, (0, .06, 0), .02, .06, 5, m='t')
def bogen65(k, H, L=1.0, c=0x7a4a2c):
    """Langer einfacher Bogen, unter der Mitte gefasst und schräg gehalten, damit er den Boden nicht berührt; L = ganze Länge"""
    u = .36; o = L - u
    with k.at(H, 0, 1, .12, .3): P = [(0, -u, -.1), (0, -u * .62, -.03), (0, 0, .03), (0, o * .32, .05), (0, o * .7, .0), (0, o, -.13)]; schlauch(k, c, P, [.011, .018, .022, .021, .017, .009], 5); k.rod(0xf6f0e2, P[0], P[-1], .005, 3); [k.cyl(q, (0, y, .025 + e), .027, d, 6, 1, m=mt(q)) for y, e, d, q in ((-.045, .002, .09, T), (o * .3, .022, .03, GO))]; [k.ball(GO, q, .019, 0) for q in (P[0], P[-1])]
def koecher(k, n=4, c=LED): k.cyl(c, (.05, .2, -.115), .042, .24, 6, 1.12, (-.1, 0, -.35)); k.cyl(T, (.077, .275, -.121), .049, .05, 6, 1., (-.1, 0, -.35), m='t'); [k.box(FED, (.125 + i * .02, .44 + (i % 2) * .018, -.135 + (i % 2) * .022), (.015, .055, .015), (0, 0, -.35), b=0) for i in range(n)]
def fahne65(k, H):
    """Hohes Banner in Spielerfarbe mit goldenem Bogen, weiß gesäumt, Straußenfedern an der Spitze"""
    x, y, z = mast_(k, H, 1.2, c=HO, knauf=GO); [strauss(k, (x + e * .02, y - .03, z), .2, FED, .9, e * .06) for e in (1, -1)]; k.rod(HO, (x - .24, y - .06, z + .02), (x + .24, y - .06, z + .02), .012, 4); y -= .06; w, h = .22, .5; q = lambda u, v: (x + u * w, y - v * h, z + .035 + .02 * math.sin(v * 5))
    for a, b, c in ((0, .1, WE), (.1, .5, T), (.5, .86, T), (.86, .95, GO)): two(k, [q(-1, a), q(1, a), q(1, b), q(-1, b)], [(0, 1, 2, 3)], c, mt(c))
    [two(k, [q(-1 + i * .5, .95), q(-.5 + i * .5, .95), q(-.75 + i * .5, 1.14)], [(0, 1, 2)], T, 't') for i in range(4)]
    import nubier as N
    for e in (1, -1):
        with k.at((x, y - h * .5, z + .035 + .012), 0 if e > 0 else PI), k.at((0, 0, .012 if e > 0 else .02)): N.bogenbild(k, .155)
def horn65(k, H): schlauch(k, 0xf0e2c4, [(H[0], H[1], H[2] - .06), (H[0], H[1] + .05, H[2] + .1), (H[0], H[1] + .14, H[2] + .22), (H[0], H[1] + .28, H[2] + .27)], [.01, .018, .03, .046], 5, ende=True); k.cyl(T, (H[0], H[1] + .05, H[2] + .1), .03, .05, 6, 1.1, (.8, 0, 0), m='t'); k.cyl(GO, (H[0], H[1] + .27, H[2] + .268), .05, .022, 6)
def stab65(k, H): x, y, z = stab_(k, H, .62, c=HO); lat(k, [(.02, -.05), (.05, .0), (.03, .03)], GO, 6, (x, y, z)); licht(k, (x, y + .075, z), .05); k.cyl(T, (x, y - .15, z), .021, .08, 5, m='t')
def salbtopf(k, H): lat(k, [(.03, 0), (.06, .04), (.05, .09), (.062, .11)], [0xb04a30, 0xb04a30, SW], 7, (H[0], H[1] - .01, H[2] + .035), cap=HEIL)
def flinte65(k, p, L=.7, r=.0145, ringe=2, **kw):
    """Lange Flinte mit Goldringen und Kolbenband in Spielerfarbe"""
    musket(k, p, L=L, r=r, stock=kw.get('stock', 0x6b4228), metal=kw.get('metal', 0x59626b), brass=GO, bay=kw.get('bay', False), lunte=kw.get('lunte', False)); x, y, z = p; [k.box(GO, (x, y + .009, z + L * (.26 + .2 * i)), (.04, .05, .02), b=0) for i in range(ringe)]; k.box(T, (x, y - .022, z - .115), (.04, .05, .035), b=0, m='t')
def feuertopf(k, H, s=1.): lat(k, [(.03 * s, -.08), (.064 * s, -.02), (.06 * s, .03), (.04 * s, .05), (.05 * s, .066)], [0xb04a30, T, SW, SW], 7, (H[0], H[1], H[2] + .05), cap=0x1a1210); k.ball(0xffb04a, (H[0], H[1] + .08 * s, H[2] + .05), (.022, .036, .022), 0, m='g')
def bandelier(k, n=4, s=-1): strap(k, s, LED2, .034, f=1.07, o=.009); [k.box(GO, (-s * (.052 - i * .034), .366 - i * .034, .1), (.013, .032, .014), (0, 0, s * .75), b=0) for i in range(n)]
# ---------- Reittiere ----------
def decke65(k):
    """Lange Festdecke in Spielerfarbe mit Ockerborte und roten Spitzen"""
    k.st.append(k.st[-1] @ Matrix.Diagonal((1, 1.05, 1, 1))); decke(k, [(-.33, .115), (-.24, .142), (-.04, .135), (.18, .136), (.305, .1)], .21, T, OCK, ROT); k.st.pop()
def ross65(k, c=0x6a4030, mane=0x1c1412, lang=False, saum=OCK, feder=FED, quasten=3, **kw):
    """Schlankes Pferd aus Dongola: Straußenfeder am Kopf, goldenes Zaumzeug, gewebte Decke"""
    pferd(k, c, mane, dick=.92, maehne='kurz', **kw); decke65(k) if lang else decke(k, [(-.24, .108), (-.1, .112), (.14, .115)], .3, T, saum, None);
    zaum(k, ROT, GO); gurt(k, ROT, None if lang or not quasten else GO, quasten); strauss(k, (0, .795, .345), .2, feder, 1.05); return SY
def kamel65(k, c=0xd2a868):
    """Reitkamel mit Satteldecke, Quasten und Feder"""
    y = kamel(k, c); decke(k, [(-.2, .115, .735), (-.04, .125, .765), (.13, .115, .735)], .4, T, OCK, ROT); k.cyl(ROT, (0, .855, .53), .055, .02, 6, 1, (1.35, 0, 0)); strauss(k, (0, .9, .45), .17, FED); return y
# ---------- Tracht ----------
def bn(c=WE, h='a', schuh=LED2, w=1.): return lambda k: hose(k, c, schuh or HT[h], w, HT[h])
def bf(h='a', schuh=LED2, band=GO): return lambda k: barfuss(k, HT[h], schuh, band)
zi = lambda *f: lambda k, s, E, H: [g(k, s, E, H) for g in f]
def AR(c=WE, h='a', w=1., reif=GO, ob=GO):
    """Arm in Ärmel oder Hautton, breite Goldreife an Unter- und Oberarm"""
    f = ([stulpe(reif, 1.04, .45, .78)] if reif else []) + ([oberarm(ob, 1.04, .5, .82)] if ob else []); return a_(c if c != 'h' else HT[h], None, w, zi(*f) if f else None, HT[h])
TON_ = {'worker': 'b', 'worker_1': 'd', 'scout': 'd', 'spear': 'a', 'spear_1': 'c', 'sword': 'b', 'sword_1': 'a', 'archer': 'c', 'archer_1': 'd', 'xbow': 'a', 'rider': 'd', 'rider_1': 'b', 'knight': 'a', 'healer': 'd', 'banner': 'b', 'gunner': 'c', 'musk': 'a', 'skirm': 'd', 'gren': 'b', 'drag': 'c', 'keg': 'a'}
V65 = Volk(65, H65, flinte=flinte65,
    bein={'*': bf('a'), **{r: bf(h) for r, h in TON_.items()}, 'worker': bf('b', None, None), 'worker_1': bn(OCK, 'd'), 'spear_1': bn(WE, 'c'), 'sword_1': bn(WE, 'a', LED2, 1.05), 'archer_1': bn(WE, 'd'), 'gunner': bn(WE, 'c'), 'musk': bn(WE, 'a', LED2, 1.05), 'gren': bn(ROT2, 'b'), 'banner': bn(WE, 'b'), 'healer': bn(WE, 'd')},
    arm={'*': AR('h'), **{r: AR('h', h, 1.02) for r, h in TON_.items()}, 'worker': AR(WE, 'b', 1., None, None), 'worker_1': AR(OCK, 'd', 1., GO, None), 'scout': AR('h', 'd', 1., GO, None), 'spear_1': AR(WE, 'c', 1.05), 'sword_1': AR(LED, 'a', 1.07), 'archer_1': AR(WE, 'd', 1.02), 'xbow': AR(T, 'a', 1., GO, None), 'banner': AR(WE, 'b', 1.05), 'knight': AR(LED, 'a', 1.07, GO, None), 'rider_1': AR(WE, 'b', 1.03), 'gunner': AR(T, 'c', 1.02, GO, None), 'musk': AR(WE, 'a', 1.03), 'healer': AR(WE, 'd', 1.05, GO, None), 'gren': AR(T, 'b', 1.05, GO, None), 'drag': AR(WE, 'c', 1.02), 'keg': AR('h', 'a', 1.08)},
    rumpf={'*': lambda k: gewand(k), 'worker': lambda k: (gewand(k, WE, T, 1., False, LED2, oben=T), schuerze(k, LED3, .11, .12, .1, .116)), 'worker_1': lambda k: (gewand(k, OCK, T, 1.02, True, ROT), goldkragen(k, .84, ROT)), 'scout': lambda k: (gewand(k, WE, T, .98, False, ROT, oben=T), goldkragen(k, .9, schmal=True)),
           'spear': lambda k: (leder(k, LED3, T, 1.02), goldkragen(k, .92, ROT)), 'spear_1': lambda k: (leder(k, LED, T, 1.05, OCK, lang=True), goldkragen(k, 1.)), 'sword': lambda k: (gewand(k, WE, T, 1.03, False, LED2, oben=T), riemen(k, 1), goldkragen(k, .92)), 'sword_1': lambda k: (leder(k, LED, T, 1.07, WE), lappen(k, LED2, 7, 1.05, .07, .004, .225), goldkragen(k, 1.05, ROT)),
           'archer': lambda k: (gewand(k, WE, T, .98, False, LED2, oben=T), riemen(k, -1, LED2, 1.0), goldkragen(k, .86, ROT)), 'archer_1': lambda k: (leder(k, LED3, T, 1.03, WE), goldkragen(k, .98)), 'xbow': lambda k: (gewand(k, WE, T, 1.02, False, LED2, oben=T), goldkragen(k, .85, ROT)), 'healer': lambda k: (gewand(k, WE, T, 1.04, True, T, saum=OCK), goldkragen(k, .9)), 'banner': lambda k: (gewand(k, WE, T, 1.05, True, ROT, breit=.06), goldkragen(k, 1.08)),
           'knight': lambda k: (leder(k, LED, T, 1.07, GO), goldkragen(k, 1.08, schmal=True)), 'rider': lambda k: (leder(k, LED3, T, 1.0, WE), goldkragen(k, .88, ROT)), 'rider_1': lambda k: (gewand(k, T, WE, 1.03, False, LED2, OCK), riemen(k, 1), goldkragen(k, .98)),
           'gunner': lambda k: (gewand(k, WE, T, 1.03, False, LED2, oben=T), bandelier(k), goldkragen(k, .84, ROT)), 'musk': lambda k: (gewand(k, T, WE, 1.03, True, LED2, OCK), bandelier(k, 3), goldkragen(k, .92, WE)), 'skirm': lambda k: (gewand(k, OCK, T, 1., False, LED2, oben=T), bandelier(k, 3)), 'gren': lambda k: (gewand(k, WE, T, 1.05, False, LED2, oben=T), schuerze(k, LED2, .13, .18, .1, .125), goldkragen(k, .85, ROT)), 'drag': lambda k: (gewand(k, T, WE, 1.02, False, LED2, OCK), bandelier(k, 4)), 'keg': lambda k: (gewand(k, WE, T, 1.06, False, LED2, oben=T), schuerze(k, LED2, .13, .16, .1, .125))},
    kopf={'*': lambda k: kopf(k), 'worker': lambda k: strohhut(k, 'b', HA65), 'worker_1': lambda k: schleier(k, 'd', WE, T), 'scout': lambda k: kopf(k, 'd', FED, T), 'spear': lambda k: kopf(k, 'a', FED, GO), 'spear_1': lambda k: kappe(k, 'c', EI, T, 0, HA65), 'sword': lambda k: tuchkopf(k, 'b', WE, T, HA65), 'sword_1': lambda k: lederhelm(k, 'a'), 'archer': lambda k: kopf(k, 'c', FED, ROT), 'archer_1': lambda k: zoepfe(k, 'd', T, FED), 'xbow': lambda k: tuchkopf(k, 'a', T, WE), 'healer': lambda k: schleier(k, 'd', WE, T), 'banner': lambda k: kappe(k, 'b', GO, T, 0, GRAU), 'knight': lambda k: kappe(k, 'a', GO, T, 1, HA65),
          'rider': lambda k: zoepfe(k, 'd', T, FED), 'rider_1': lambda k: lederhelm(k, 'b', T, HA65), 'gunner': lambda k: tuchkopf(k, 'c', T, OCK), 'musk': lambda k: tuchkopf(k, 'a', WE, T, HA65), 'skirm': lambda k: kopf(k, 'd', FED, T), 'gren': lambda k: tuchkopf(k, 'b', ROT, T), 'drag': lambda k: tuchkopf(k, 'c', WE, T, HA65), 'keg': lambda k: kopf(k, 'a', None, T, GRAU, GRAU)},
    ruecken={'*': lambda k: None, 'worker': lambda k: hirsekorb(k), 'spear_1': lambda k: cape(k, T, 't', .27, .122, flare=1.5), 'sword_1': lambda k: fell(k, .27, .12), 'archer': lambda k: koecher(k, 3), 'archer_1': lambda k: koecher(k, 5), 'xbow': lambda k: k.box(LED, (.115, .12, -.05), (.035, .14, .07), b=0), 'banner': lambda k: fell(k, .32, .13), 'knight': lambda k: fell(k, .3, .135), 'rider_1': lambda k: cape(k, WE, 'v', .28, .13, flare=1.6),
             'skirm': lambda k: ruecklast(k, LED, (.12, .1, .06), .24), 'drag': lambda k: cape(k, WE, 'v', .24, .12, flare=1.5), 'gren': lambda k: k.box(LED, (-.12, .15, -.03), (.05, .1, .1), b=0)},
    schild={'*': lambda k, p, ry: hochschild(k, p, ry, .86), 'spear': lambda k, p, ry: hochschild(k, (p[0] - .01, p[1] - .06, p[2]), -.35, 1.05), 'spear_1': lambda k, p, ry: hochschild(k, (p[0] - .01, p[1] - .05, p[2]), -.35, 1.18, T, OCK), 'sword': lambda k, p, ry: hochschild(k, (p[0] - .01, p[1] - .05, p[2]), -.35, 1., T, ROT), 'sword_1': lambda k, p, ry: hochschild(k, (p[0] - .01, p[1] - .05, p[2]), -.35, 1.12, T, WE, GO)},
    speer={'*': speer65, 'spear_1': lambda k, H: speer65(k, H, 1.05, 1.15), 'rider': lambda k, H: speer65(k, H, 1.1, 1.), 'rider_1': lambda k, H: speer65(k, H, 1.2, 1.1, T)}, klinge={'*': blattschwert, 'sword_1': lambda k, H: rundaxt(k, H, 1.05)}, lanze=lambda k, H: speer65(k, H, 1.3, 1.25, T),
    bogen=dict(L=.35, wood=0x7a4a2c, rec=False, tip=GO), armbrust=xbow, signal=horn65, stab=stab65, linke={'healer': salbtopf, '*': lambda k, H: None}, fahne=fahne65, bombe=feuertopf,
    gewehr={'gunner': dict(L=.54, r=.02, lunte=True, metal=0xa8803c, ringe=1), 'musk': dict(L=.76), 'skirm': dict(L=.86, ringe=3), 'drag': dict(L=.54, r=.015, ringe=1)},
    fass=lambda k: (lat(k, [(.06, 0), (.13, .07), (.13, .15), (.08, .22), (.1, .25)], [0xb04a30, T, SW, SW], 9, cap=0x1a1210), funke(k, LUNTE)),
    ross={'*': ross65, 'scout': lambda k: ross65(k, 0x9a6a44, 0x2a1d16, quasten=0), 'rider': lambda k: ross65(k, 0x6a4030, 0x1c1412, sock=0xeee4d0), 'rider_1': lambda k: ross65(k, 0xcbbca8, 0x5a4a42), 'knight': lambda k: (ross65(k, 0x33231e, 0x140e0c, True), rossstirn(k, GO))[0], 'drag': kamel65},
    sitz={'*': (HT['a'], LED2), 'scout': (WE, HT['d']), 'rider': (HT['d'], LED2), 'rider_1': (WE, LED2), 'knight': (LED, LED2), 'drag': (WE, LED2)})
def hirsekorb(k):
    """Tragkorb mit Hirserispen"""
    lat(k, [(.05, .16), (.085, .3), (.088, .315)], [0xb48f4c, 0xe8cf90], 7, (0, 0, -.145), cap=0x8a6a3a); [k.ball(0xb0582e, (x, .34, -.145 + z), (.026, .05, .026), 0) for x, z in ((.035, .02), (-.04, .01), (.0, -.035))]; strap(k, 1, LED2, .022, f=1.02, back=False)
G65 = globals()
# ====================================================================== Bogenschützen: eigener linker Arm mit dem langen Bogen
from eigen import Neu
def schuetze(v, r, L, c=0x7a4a2c):
    def f(k):
        A = v('arm', r, k); q, w, z, haut = A['c'], A['w'], A['zier'], A['haut'] or v.haut; [v(x, r, k) for x in ('bein', 'rumpf', 'kopf', 'ruecken')]
        def R(k): bowR(k, q, mt(q), haut); z and z(k, 1, (.055, -.075, -.015), (-.035, -.05, .085))
        def Li(k): H = arm(k, -1, q, mt(q), haut, w=w, E=(-.03, -.05, .08), H=(-.005, -.04, .19)); z and z(k, -1, (-.03, -.05, .08), H); bogen65(k, H, L, c)
        arms(k, R, Li, w=w)
    return f
# eigene Einheit: Bogenschütze von Ta-Seti
def taseti(k): torso(k, WE, 'v', LED, 'v', GO, 1.04); lat(k, [(.128 * 1.04 * 1.014, .113), (.128 * 1.0, .15)], OCK, 8, s=(1, 1, .82), cap=False); bahn(k, T, 1.05, False, .062, GO); lappen(k, LED2, 6, 1.03, .075, .004, .222); strap(k, 1, T, .07, y0=.36, f=1.05, o=.004, m='t'); strap(k, -1, LED2, .026, y0=.36, f=1.05, o=.009); goldkragen(k, 1.05)
def tasetikopf(k): kopf(k, 'c', None, T, None); strauss(k, (.035, .6, -.015), .3, FED, 1.2)
def u_f65(k): schuetze(Neu(V65, None, bein=bf('c', LED2, GO), arm=a_(HT['c'], None, 1.08, zi(stulpe(GO, 1.12, .3, .82), oberarm(GO, 1.12, .42, .88)), HT['c']), rumpf=taseti, kopf=tasetikopf, ruecken=lambda k: koecher(k, 6, LED)), 'archer', 1.25, 0x6a3c24)(k)
def g65(k):
    """Garde: hohe weiße Kappe mit Goldreifen und zwei Straußenfedern"""
    head(k, HT['b'], HA65, None, hairs=False); lat(k, [(.1, .54), (.106, .57), (.108, .6), (.09, .72), (.05, .8), (0, .82)], [GO, T, WE, WE, GO], 8, (0, 0, -.006), PI / 8, m=None); [strauss(k, (e * .025, .77 - .03 * abs(e), -.02 - .02 * abs(e)), .22 - .05 * abs(e), T if e == 0 else FED, 1., e * .1) for e in (-1, 0, 1)]
def fig(r): return schuetze(V65, r, 1.05 if r == 'archer_1' else .92) if r in ('archer', 'archer_1') else figur(V65, r)
ALL = {n: U(sparsam(fig(r), G65)) for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f65{'_1' if r.endswith('_1') else ''}"]} | {'u_f65': U(sparsam(u_f65, G65))} | spaete(V65, g65, GO, LED2, G65)
