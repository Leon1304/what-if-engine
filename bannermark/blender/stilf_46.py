# Neuer Bildstil: Truppen der Waldgeister (Volk 46) aus stilkit.py: Wesen aus Rinde, Moos und Laub mit glühenden Augen und Astnasen; Eichelhüte, Kastanienschalen, Zapfen, Pilzhüte, Weidenhaar; Hirsche und Elche als Reittiere, der Baumhirte als wandelnder alter Baum
#   Blender -b --factory-startup --python bannermark/blender/stilf_46.py [-- bild.png fern u_f46 …]      danach: node bannermark/tools/pack.mjs st46 sh46
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilkit import *
from stilextra_natur import wicht_, band_, blattkranz2, bluetenkranz
dreh_kit = dreh
def dreh(k, c, P, *a, **kw): dreh_kit(k, c + [c[-1]] * (len(P) - 1 - len(c)) if isinstance(c, list) else c, P, *a, **kw)      # Farbliste auf die Ringzahl auffüllen
S.GOLD = M_GOLD; S.GRENZE[False] = (1650, 2400); S.GRENZE[True] = (8300, 12300)
RA, RB, RC, RD, BIR = 0xa08a72, 0xc0ad94, 0x7d6a58, 0x93987a, 0xd3c6b2; RI2, KERN, DU = 0x5f4f42, 0xe2c79a, 0x2a1f18; MO, MO2, FARN, AMB, AMB2, ROS, ROS2, LILA, EICH, STIEL, GLI, GLB = 0x7f9a52, 0x62803e, 0x4f7f4a, 0xe0a64a, 0xf0c878, 0xb85a3a, 0xd98050, 0x8a6a9a, 0x8a6238, 0xf3ead6, 0xffc75a, 0x9fe8e6; HERBST, LAUB, BLUE = (AMB, ROS2, AMB2), (MO, FARN, 0x9ab466), (0xf3d5da, 0xe8b0bc, 0xfaf0ee)
FORMEN['laub'] = [(0, -1.15), (.45, -.75), (.95, -.35), (.72, -.1), (1.0, .3), (.62, .42), (.5, .85), (.2, .78), (0, 1.15), (-.2, .78), (-.5, .85), (-.62, .42), (-1.0, .3), (-.72, -.1), (-.95, -.35), (-.45, -.75)]
LB = lambda l, w=.3: [(0, l), (l * w, l * .45), (l * w * .7, l * .1), (0, 0), (-l * w * .7, l * .1), (-l * w, l * .45)]
# ---------- Kopf aus Holz ----------
def im_(k, f):
    with im_kopf(k): f()
def holzkopf(k, c, bart=None, bc=MO, augen=GLI, nase=1., brauen=None, rillen=.05):
    """Rindenkopf: Höhlen mit glühenden Augen, Astbrauen, lange Nase, Spaltmund; Bart aus Moos, Wurzeln oder Laub"""
    d = tint(c, .72); br = brauen or d
    with im_kopf(k):
        rohr(k, c, [(0, -.045, 0, .046, .044), (0, -.005, .006, .066, .063), (0, .05, .008, .079, .078), (0, .11, .0, .082, .081), (0, .16, -.004, .07, .07), (0, .19, -.005, .042, .042), (0, .196, -.005, .008, .008)], q(18, 11), 2, fold=lambda t, h: 1 + rillen * math.cos(6 * h + t * 2))
        with wichtig(k):
            for e in (1, -1): kugel(k, DU, (e * .035, .095, .068), (.022, .019, .014), 8); kugel(k, augen, (e * .035, .095, .078), (.014, .013, .009), 7, 'g'); rohr(k, br, [(e * .01, .112, .088, .007, .007), (e * .038, .126, .088, .011, .01), (e * .078, .124, .06, .004, .004)], 6, 1, up=(0, 1, 0))
            rohr(k, tint(c, 1.1), [(0, .115, .075, .012, .01), (.002, .08, .1, .015, .014), (-.002, .052, .1 + .03 * nase, .013, .012), (0, .04, .1 + .035 * nase, .003, .003)], 7, 2)
        q(1, 0) and strang(k, DU, [(-.03, .018, .076), (0, .012, .083), (.03, .018, .076)], .005, 4)
        if bart == 'moos':
            for i in range(q(9, 5)): a = (i / (q(9, 5) - 1) - .5) * 2.3; l = .11 - .05 * abs(a) / 1.2 + .015 * (i % 2); rohr(k, tint(bc, 1 + .15 * (i % 2)), [(math.sin(a) * .066, .022 + .03 * abs(a), math.cos(a) * .07, .016, .012), (math.sin(a) * .07, .02 - l * .6, math.cos(a) * .088, .014, .011), (math.sin(a) * .05, .02 - l, math.cos(a) * .095, .002, .002)], 5, 1)
        if bart == 'wurzel': [rohr(k, d, [(x, .01, .066, .012, .011), (x * 1.3, -.04, .095, .009, .009), (x * .9 + .012 * (-1) ** i, -.1 - .02 * (i % 2), .09, .002, .002)], 5, 1) for i, x in enumerate((-.045, -.022, 0, .022, .045))]
        if bart == 'laub': [platte(k, (bc, tint(bc, 1.2))[i % 2], [(x, -y) for x, y in LB(.1, .32)][::-1], .007, (math.sin(a) * .062, .03 + .02 * abs(a), math.cos(a) * .07), (-.25, a * .8, -a * .25)) for i, a in enumerate(q((-1.0, -.6, -.2, .2, .6, 1.0), (-.6, 0, .6)))]
def ohrblatt(k, c=MO, l=.085):
    with im_kopf(k), wichtig(k): [platte(k, c, LB(l, .3), .008, (e * .076, .09, -.005), (0, e * .5, -e * 1.15), c2=tint(c, 1.25), m=mt(c)) for e in (1, -1)]
# ---------- Kopfbedeckungen ----------
def eichelhut(k, c=EICH, band=T, stiel=True):
    """Eichelkappe mit Schuppenringen und Stiel"""
    with im_kopf(k): dreh(k, [tint(c, .8), c, tint(c, 1.12), c, tint(c, 1.12), c], [(.088, .118), (.112, .122), (.116, .142), (.104, .17), (.082, .196), (.048, .216), (0, .224)], q(20, 14), defo=lambda a, r, y: (r * (1 + .025 * math.cos(a * 10)), y)); reifband(k, band, .106, .09, .02); stiel and wicht_(k, lambda: rohr(k, RI2, [(0, .215, 0, .016, .016), (.01, .25, 0, .012, .012), (.035, .28, -.005, .013, .013)], 6, 1))
def zweige(k, c=RC, s=1., C=HERBST, blatt_=True):
    """Kleines Astgeweih am Kopf, mit Laub an den Spitzen"""
    with im_kopf(k), wichtig(k):
        for e in (1, -1): rohr(k, c, [(e * .045, .15, -.01, .015, .015), (e * .075 * s, .15 + .06 * s, -.015, .012, .012), (e * .07 * s, .15 + .135 * s, -.02, .004, .004)], 6, 1); rohr(k, c, [(e * .07 * s, .15 + .05 * s, -.015, .011, .011), (e * .125 * s, .15 + .1 * s, -.01, .004, .004)], 5, 1); blatt_ and [platte(k, C[i % len(C)], LB(.055 * s, .38), .007, (e * x * s, .15 + y * s, -.015), (-.2, .3 * e, -e * a)) for i, (x, y, a) in enumerate(((.07, .13, .1), (.12, .095, .9), (.085, .07, 1.4)))]
def baumstumpf(k, c=RA, spross=True):
    """Der Kopf endet als Stumpf: Rindenkranz, Jahresringe, junger Trieb"""
    with im_kopf(k): dreh(k, [tint(c, .8), c, tint(c, 1.1), c], [(.084, .11), (.096, .125), (.1, .19), (.094, .2), (.082, .196)], q(16, 11), defo=lambda a, r, y: (r * (1 + .05 * math.cos(a * 6)), y)); [dreh(k, KERN if i % 2 == 0 else tint(KERN, .75), [(r, .194 + i * .0015), (0, .195 + i * .0015)], 14) for i, r in enumerate(q((.09, .066, .044, .02), (.09, .05)))]; reifband(k, T, .135, .098, .02)
    spross and im_(k, lambda: wicht_(k, lambda: (strang(k, MO2, [(.03, .19, 0), (.04, .24, 0), (.035, .27, .01)], .007, 5), [platte(k, MO, LB(.07, .36), .007, (.036, .262, .01), (-.2, a, -e * 1.0), c2=tint(MO, 1.3)) for e, a in ((1, .3), (-1, -.3))])))
def weidenhaar(k, c=MO, band=T, n=15, l=.24):
    """Weidenhaar: lange hängende Ruten, vorn das Gesicht frei"""
    with im_kopf(k):
        dreh(k, c, [(.09, .135), (.085, .17), (.05, .2), (0, .208)], 16); n = q(n, 9)
        for i in range(n): a = .62 + i / (n - 1) * (TAU - 1.24); L = l * (1 - .18 * (i % 2)); rohr(k, tint(c, (1, 1.18, .85)[i % 3]), [(math.sin(a) * .06, .19, math.cos(a) * .06, .018, .014), (math.sin(a) * .1, .14, math.cos(a) * .1, .019, .014), (math.sin(a) * .115, .14 - L * .55, math.cos(a) * .115, .015, .011), (math.sin(a) * .105, .14 - L, math.cos(a) * .105, .002, .002)], 5, 1)
        reifband(k, band, .135, .098, .018)
def kastanie(k, c=0x9db35a, band=T):
    """Stachlige Kastanienschale, vorn aufgeplatzt"""
    with im_kopf(k): dreh(k, [STIEL, c, c], [(.088, .112), (.108, .12), (.112, .155), (.085, .2), (.045, .222), (0, .228)], q(18, 12)); reifband(k, band, .108, .094, .018); wicht_(k, lambda: [dreh(k, tint(c, 1.3), [(.011, 0), (0, .055)], 4, p=(math.sin(a) * r, y, math.cos(a) * r), r=(t * math.cos(a), 0, -t * math.sin(a))) for a, r, y, t in [(i / q(9, 6) * TAU, .108, .15, 1.35) for i in range(q(9, 6))] + [(i / 6 * TAU + .3, .078, .196, .8) for i in range(6)] + [(0, 0, .22, 0)]])
def hohlhut(k, c=RC, h=.2, band=T):
    """Hohler Aststumpf als hoher Hut mit Moosrand"""
    with im_kopf(k): dreh(k, [tint(c, .8), c, tint(c, 1.12), c, KERN, DU, DU], [(.13, .116), (.128, .13), (.096, .14), (.088, .14 + h * .5), (.098, .14 + h), (.078, .14 + h + .004), (.07, .14 + h - .03), (0, .14 + h - .03)], q(18, 12), defo=lambda a, r, y: (r * (1 + .05 * math.cos(a * 5 + y * 9)), y)); reifband(k, band, .15, .094, .026); wicht_(k, lambda: (rohr(k, c, [(.08, .22, 0, .02, .02), (.13, .25, 0, .017, .017), (.15, .285, 0, .018, .018)], 7, 1), platte(k, MO, LB(.06, .36), .007, (.15, .28, 0), (0, 0, -.7), c2=tint(MO, 1.3))))
def mooshaube(k, c=MO2, c2=MO, farn_=T):
    """Mooskappe mit Farnwedeln nach hinten"""
    with im_kopf(k): dreh(k, [c, c2, c], [(.098, .095), (.106, .125), (.096, .17), (.055, .206), (0, .214)], q(16, 11), defo=lambda a, r, y: (r * (1 + .06 * math.cos(a * 7)), y)); [kugel(k, tint(c2, 1.1), (math.sin(a) * .09, .12, math.cos(a) * .09), .026, 6) for a in q((.9, 1.7, 2.6, 3.7, 4.6, 5.4), ())]; wicht_(k, lambda: [platte(k, (farn_, c2)[i % 2], [(0, .2), (.02, .14), (.045, .12), (.025, .085), (.045, .06), (.012, .0), (-.012, .0), (-.045, .06), (-.025, .085), (-.045, .12), (-.02, .14)] if FEIN[0] else LB(.2, .22), .008, (x, .17, -.05), (-.75, 0, -x * 9), m=mt((farn_, c2)[i % 2])) for i, x in enumerate((0, .05, -.05))])
def zapfenhut(k, c=0x9a6a44, band=T):
    """Tannenzapfen mit offenen Schuppen"""
    im_(k, lambda: (dreh(k, tint(c, .7), [(.09, .11), (.094, .15), (.07, .24), (.02, .31), (0, .315)], 12), reifband(k, band, .106, .094, .02))); im_(k, lambda: [platte(k, tint(c, 1.15 if j % 2 else 1.), [(-.03, 0), (.03, 0), (.034, .03), (0, .055), (-.034, .03)], .01, (math.sin(a) * r, y, math.cos(a) * r), (.62, a, 0), c2=tint(c, 1.4)) for j, (y, r, n) in enumerate(q(((.13, .088, 9), (.165, .084, 9), (.2, .072, 8), (.235, .054, 6), (.268, .034, 5)), ((.13, .086, 6), (.18, .076, 6), (.23, .05, 5)))) for i in range(n) for a in [(i + .5 * (j % 2)) / n * TAU]])
def pilzhut(k, c=ROS, r=.17, h=.12, punkte=STIEL, n=8, y=.125):
    """Pilzhut mit Lamellen und Tupfen"""
    with im_kopf(k): dreh(k, [STIEL, c, c, tint(c, 1.1)], [(.07, y), (r * .98, y - .006), (r, y + .014), (r * .86, y + h * .5), (r * .48, y + h * .9), (0, y + h)], q(20, 14), mt(c)); dreh(k, tint(STIEL, .85), [(r * .97, y - .008), (.05, y + .004)], 14); punkte and wicht_(k, lambda: [kugel(k, punkte, (math.sin(a) * r * t, y + h * (1 - t ** 2.2) + .002, math.cos(a) * r * t), (r * .12, r * .05, r * .12), 7) for i in range(q(n, 5)) for a, t in [(i * 2.4 + .4, math.sqrt((i + .5) / q(n, 5)) * .82)]])
def laubkrone(k, C=HERBST, n=11, l=.16, band=T, w=.3, z=0., neig=.35):
    """Krone aus aufrechten Blättern"""
    im_(k, lambda: reifband(k, band, .122, .09, .02)); im_(k, lambda: wicht_(k, lambda: [platte(k, C[i % len(C)], LB(l * (1 if i % 2 else .78), w), .009, (math.sin(a) * .082, .13, math.cos(a) * .082 + z), (neig, a, 0), c2=tint(C[i % len(C)], 1.2), m=mt(C[i % len(C)])) for i in range(q(n, 7)) for a in [i / q(n, 7) * TAU]]))
def dornhelm(k, c=RC, band=T):
    """Rindenhelm mit Dornenkamm und Nasenschutz"""
    with im_kopf(k): dreh(k, [tint(c, .8), c, tint(c, 1.15), c], [(.1, .085), (.104, .13), (.09, .18), (.05, .212), (0, .22)], q(16, 12), defo=lambda a, r, y: (r * (1 + .05 * math.cos(a * 6)), y + (.05 * max(0, math.cos(a)) ** 3 if y < .1 else 0))); reifband(k, band, .134, .102, .02); wicht_(k, lambda: ([dreh(k, STIEL, [(.015, 0), (0, .075)], 5, p=(0, y, z), r=(t, 0, 0)) for y, z, t in ((.19, .075, .8), (.218, .025, .3), (.215, -.035, -.3), (.185, -.085, -.9))], [rohr(k, STIEL, [(e * .095, .15, 0, .015, .015), (e * .145, .175, .015, .01, .01), (e * .155, .225, .03, .002, .002)], 6, 1) for e in (1, -1)]))
def spechthaube(k, c=0x35322f, kamm=0xc8402e):
    """Spechtkopf: schwarzer Schopf, roter Kamm, langer Schnabel über der Stirn"""
    with im_kopf(k): dreh(k, [c, c, c], [(.1, .09), (.102, .13), (.088, .18), (.05, .21), (0, .218)], q(16, 11)); reifband(k, T, .104, .099, .018); wicht_(k, lambda: (rohr(k, KERN, [(0, .165, .08, .022, .018), (0, .162, .14, .014, .012), (0, .158, .2, .002, .002)], 7, 1, up=(0, 1, 0)), [kugel(k, 0xffffff, (e * .055, .175, .066), (.016, .016, .01), 7) for e in (1, -1)], platte(k, kamm, [(-.1, 0), (.07, 0), (.05, .05), (.0, .045), (-.02, .1), (-.05, .06), (-.1, .11), (-.1, .05), (-.15, .06)], .02, (0, .2, 0), (0, -PI / 2, 0), c2=tint(kamm, 1.25))))
def pusteblume(k, c=0xf2efe6):
    """Haar wie eine Pusteblume"""
    im_(k, lambda: (kugel(k, MO, (0, .17, -.01), (.05, .03, .05), 8), wicht_(k, lambda: [(rohr(k, c, [(d[0] * .04, .17 + d[1] * .04, d[2] * .04 - .01, .003, .003), (d[0] * .13, .17 + d[1] * .13, d[2] * .13 - .01, .003, .003)], 4, 1), kugel(k, c, (d[0] * .14, .17 + d[1] * .14, d[2] * .14 - .01), .016, 5)) for i in range(q(20, 9)) for t in [1 - .95 * (i + .5) / q(20, 9)] for a in [i * 2.4] for r in [math.sqrt(1 - t * t)] for d in [(math.sin(a) * r, t, math.cos(a) * r - .15)]])))
# ---------- Tracht ----------
def blattrock(k, C=(T, MO), y=.27, l=.14, n=13, r=.118):
    """Rock aus hängenden Blättern in zwei Lagen"""
    for j in range(q(2, 1)): [platte(k, cc, [(x, -yy) for x, yy in LB(l * (1 - .22 * j), .4)][::-1], .008, (math.sin(a) * r, y - .012 + .022 * j, math.cos(a) * r * .88), (-.24, a, 0), c2=tint(cc, 1.15), m=mt(cc)) for i in range(q(n, 9)) for a in [(i + .5 * j) / q(n, 9) * TAU] for cc in [C[(i + j) % len(C)]]]
def rumpf_(k, c, rock=T, saum=MO, moos=None, brust=True):
    """Rindenkörper mit Längsrissen, Lendenrock, Wurzelgurt"""
    hemd(k, c, 1.05, 1.07, fold=lambda t, h: 1 + .035 * math.cos(h * 7 + t * 3)); rock is not None and schoss(k, rock, .17, .14, .285, 9, .08, saum); guertel(k, RI2, None, .026)
    if brust: wicht_(k, lambda: [strang(k, tint(c, .65), [(x, .47, vorn_z(.47) + .002), (x * 1.3, .41, vorn_z(.41) + .004), (x * .7, .33, vorn_z(.33) + .003)], .006, 4) for x in q((-.05, .035), ())])
    moos and [kugel(k, tint(moos, 1 + .1 * (i % 2)), (math.sin(a) * .1, .5 + .006 * (i % 2), math.cos(a) * .075), (.036, .022, .034), 7) for i in range(q(9, 6)) for a in [i / q(9, 6) * TAU]]
def blattkragen(k, C=(T, MO), n=11, l=.12, r=.06, y=.525):
    """Kragen aus Blättern über den Schultern"""
    [platte(k, cc, [(x, -yy) for x, yy in LB(l, .42)][::-1], .009, (math.sin(a) * r, y, math.cos(a) * r * .8), (-.95, a, 0), c2=tint(cc, 1.18), m=mt(cc)) for i in range(q(n, 8)) for a in [i / q(n, 8) * TAU] for cc in [C[i % len(C)]]]
def rindenplatten(k, c=RC, n=3):
    """Brustpanzer aus überlappenden Rindenstücken"""
    [platte(k, tint(c, 1 + .12 * (i % 2)), [(-.085, -.03), (-.03, -.045), (.02, -.03), (.085, -.045), (.09, .03), (-.088, .03)], .018, (0, .325 + .062 * i, e * (vorn_z(.325 + .062 * i) + .0)), (0, 0 if e > 0 else PI, 0), wolb=.018) for i in range(n) for e in (1, -1)]
def schulter46(art, c=MO, C=HERBST):
    """Schulterstück: Moospolster, Pilzhut, Rinde mit Dorn oder Laub"""
    def f(k, s):
        if art == 'moos': kugel(k, c, (s * .008, .02, 0), (.07, .046, .072), 11); q(1, 0) and [kugel(k, tint(c, 1.15), (s * (.02 + .03 * i), .045 - .02 * i, .035 * (-1) ** i), .028, 6) for i in range(3)]
        elif art == 'pilz': dreh(k, [STIEL, c, tint(c, 1.1)], [(.03, .0), (.085, .006), (.07, .04), (0, .06)], 12, mt(c), p=(s * .012, .012, 0), r=(0, 0, -s * .35)); q(1, 0) and [kugel(k, STIEL, (s * (.02 + .03 * (i % 2)), .062 - .018 * (i % 2), (i - 1) * .035), (.011, .006, .011), 6) for i in range(3)]
        elif art == 'rinde': kugel(k, c, (s * .008, .016, 0), (.072, .048, .074), 10); wicht_(k, lambda: dreh(k, STIEL, [(.016, 0), (0, .07)], 5, p=(s * .03, .045, 0), r=(0, 0, -s * .6)))
        else: [platte(k, cc, [(x, -yy) for x, yy in LB(.13, .4)][::-1], .009, (s * .0, .035, (i - 1) * .036), (-.5, s * (PI / 2 - (i - 1) * .55), 0), c2=tint(cc, 1.2), m=mt(cc)) for i in range(3) for cc in [C[i % len(C)]]]
    return f
def wurzelfuss(k, c): barfuss(k, c)
AK = lambda c, auf=None, **kw: dict(c=c, haut=c, auf=auf if auf is not None else c, **kw)
# ---------- Waffen ----------
def dornlanze(k, H, L=.98, st=0, c=RI2):
    """Lanze aus lebendem Holz: Dornspitze, Ranke, Blüten"""
    b = schaft(k, H, L, .28, c, .013)
    with wichtig(k), k.at(tuple(b), 0, 1.15, .1): dreh(k, [STIEL, 0xfff8ea], [(.018, -.01), (.03, .04), (0, .17)], 6); [platte(k, (MO, tint(MO, 1.25))[i % 2], LB(.07, .36), .008, (0, -.02, 0), (.75, a, 0)) for i, a in enumerate((.4, 1.97, 3.54, 5.1))]; kugel(k, T, (.022, -.035, .012), .022, 7); kugel(k, T, (-.018, -.075, .012), .018, 7); st and [rohr(k, STIEL, [(e * .01, .0, 0, .012, .012), (e * .055, .03, 0, .009, .009), (e * .06, .09, 0, .002, .002)], 5, 1) for e in (1, -1)]
def dornklinge(k, H, L=.42, c=0xd8c6a4):
    """Schwert aus gehärtetem Kernholz mit Dornzähnen"""
    schwert(k, H, L, 'hauer', c, RI2, RI2, dick=.022)
def laubschild(k, H, g=(.15, .18), c=T, c2=STIEL, ross=False):
    """Großes Blatt als Schild mit hellen Adern"""
    def adern(k): W, h = g; platte(k, c2, [(-.008, -h * 1.05), (.008, -h * 1.05), (.006, h * .95), (-.006, h * .95)], .01, (0, 0, .003)); [platte(k, c2, [(0, -.006), (W * .62, h * .26), (W * .6, h * .33), (0, .012)][::e] if e > 0 else [(0, .012), (-W * .6, h * .33), (-W * .62, h * .26), (0, -.006)], .01, (0, h * y, .002)) for e in (1, -1) for y in q((-.6, -.15, .3), (-.15,))]
    schild(k, (-.045 if not ross else -.1, H[1], H[2] + (.05 if not ross else 0)), 'laub', g, -.4 if not ross else -1.05, -.08 if not ross else 0, c, tint(MO2, .9), .02, None, adern)
def scheibenschild(k, H, r=.155, c=T):
    """Baumscheibe mit Rinde, Jahresringen und bemaltem Feld"""
    def ringe(k): [dreh(k, cc, [(r * t, .0 + .002 * i), (0, .001 + .002 * i)], 16, mt(cc), r=(PI / 2, 0, 0)) for i, (t, cc) in enumerate(q(((.84, KERN), (.7, c), (.44, KERN), (.3, tint(KERN, .75)), (.16, KERN)), ((.84, KERN), (.7, c), (.36, KERN))))]
    schild(k, (-.045, H[1], H[2] + .05), 'rund', (r, r), -.4, -.08, KERN, RI2, .004, None, ringe, rb=.1)
def astbogen(k, H, L=.33, c=RC, c2=MO): rueckbogen(k, H, L, c, c2)
def astgewehr(k, H, art='muskete', holz=RC, z=MO2, lauf=0x6f6258, baj=False, s=1.):
    """Gewehr aus hohlem Ast, mit Moos und Trieb"""
    gewehr(k, H, art, holz, z, lauf, baj)
    with k.at(H), wichtig(k): platte(k, MO, LB(.06, .36), .007, (.0, .05, .2), (0, PI / 2, -.5), c2=tint(MO, 1.3)); platte(k, tint(MO, 1.2), LB(.045, .36), .007, (.0, .05, .23), (0, PI / 2, .6))
def zapfen(k, p, s=1., c=0x9a6a44): wicht_(k, lambda: (kugel(k, tint(c, .8), p, (.034 * s, .046 * s, .034 * s), 8), [platte(k, tint(c, 1.25), [(-.014 * s, 0), (.014 * s, 0), (0, .022 * s)], .006, (p[0] + math.sin(a) * .03 * s, p[1] + y * s, p[2] + math.cos(a) * .03 * s), (.6, a, 0)) for y in (-.03, -.005, .02) for a in q((0, 1.26, 2.5, 3.8, 5.0), (0, 2.1, 4.2))], flamme(k, (p[0], p[1] + .05 * s, p[2]), .5)))
def leuchtstab(k, H, L=.74):
    """Hirtenstab mit Laterne aus Glimmpilz"""
    x, y, z = H; b = schaft(k, H, L, .3, RI2, .0125); wicht_(k, lambda: (rohr(k, RI2, [(b[0], b[1] - .02, b[2], .0125, .0125), (b[0] - .02, b[1] + .06, b[2], .012, .012), (b[0] + .03, b[1] + .11, b[2] + .01, .011, .011), (b[0] + .085, b[1] + .08, b[2] + .02, .009, .009), (b[0] + .085, b[1] + .04, b[2] + .02, .006, .006)], 6, 2), kugel(k, GLI, (b[0] + .085, b[1] - .0, b[2] + .02), (.032, .038, .032), 8, 'g'), dreh(k, ROS, [(.046, 0), (.03, .022), (0, .03)], 9, p=(b[0] + .085, b[1] + .022, b[2] + .02)), platte(k, T, LB(.09, .36), .008, (b[0], b[1] + .02, b[2]), (-.3, 0, 1.0), m=mt(T))))
def baumzeichen(k, c=STIEL, s=1.): [platte(k, c, [(x * s, y * s) for x, y in O], .012, (0, 0, .004)) for O in ([(0, .17), (-.1, .08), (-.085, -.05), (-.02, -.07), (.02, -.07), (.085, -.05), (.1, .08)][::1], [(-.016, -.08), (-.05, -.18), (.05, -.18), (.016, -.08)])]
# ---------- Fußvolk ----------
def speer(k, st=0):
    c = RA if not st else RC; rumpf_(k, c, T, MO if not st else AMB); wurzelfuss(k, c); st and (rindenplatten(k, RB), umhang(k, T, .26)); blattkragen(k, (MO, T) if not st else HERBST); holzkopf(k, c, None if not st else 'moos', MO2); eichelhut(k, EICH if not st else 0x6f4a30, T); st and zweige(k, RI2, 1.15)
    arme(k, 'steht', lambda k, H: dornlanze(k, H, .96 + .04 * st, st), lambda k, H: laubschild(k, H, (.13, .155) if not st else (.15, .18)), beide=schulter46('rinde', RB) if st else None, **AK(c, T))
def klinge(k, st=0):
    c = RC if not st else RA; rumpf_(k, c, MO2 if not st else T, KERN, None if st else MO); rindenplatten(k, RA if not st else RI2); band_(k, 1, T); wurzelfuss(k, c); holzkopf(k, c, 'wurzel' if not st else 'laub', ROS, augen=GLI if not st else 0xff9a4a); baumstumpf(k, c) if not st else dornhelm(k, RI2, T)
    arme(k, 'steht', lambda k, H: dornklinge(k, H, .42 + .06 * st), lambda k, H: scheibenschild(k, H, .15 + .012 * st), beide=schulter46('moos') if not st else schulter46('rinde', RI2), w=1.04, **AK(c, T))
def bogner(k, st=0):
    c = RB if not st else BIR; rumpf_(k, c, MO if not st else T, MO2 if not st else AMB2); wurzelfuss(k, c); koecher(k); band_(k, 1, T); st and blattkragen(k, (T, AMB2)); holzkopf(k, c, None, nase=.5); weidenhaar(k, MO if not st else 0xc9b84f, T, l=.24 if not st else .3); st and im_(k, lambda: wicht_(k, lambda: [(kugel(k, BLUE[i % 3], (math.sin(a) * .1, .15, math.cos(a) * .1), .024, 7)) for i, a in enumerate((-.8, -.4, 0, .4, .8))])); arme(k, 'bogen', lambda k, H: pfeil(k, H, T), lambda k, H: astbogen(k, H, .31 + .03 * st, RC if not st else RI2, MO), **AK(c, T))
def kastanienschuetze(k): c = RC; rumpf_(k, c, T, 0x9db35a, None); tasche(k, -1); riemen(k, 1, RI2); wurzelfuss(k, c); holzkopf(k, c, 'moos', 0x9db35a); kastanie(k); arme(k, 'armbrust', armbrust, None, beide=schulter46('laub', C=(T, 0x9db35a)), **AK(c, T))
def hohlstamm(k): c = RA; rumpf_(k, c, T, MO, MO); riemen(k, 1, RI2); riemen(k, -1, RI2); tasche(k, 1); wurzelfuss(k, c); holzkopf(k, c, 'wurzel'); hohlhut(k); arme(k, 'gewehr', lambda k, H: astgewehr(k, H, baj=True), None, beide=schulter46('moos'), **AK(c, T))
def mooslaeufer(k): c = RD; rumpf_(k, c, MO2, MO); umhang(k, T, .3); riemen(k, 1, RI2); wurzelfuss(k, c); holzkopf(k, c, 'moos', MO2, GLB); mooshaube(k); arme(k, 'gewehr', lambda k, H: astgewehr(k, H, 'jezail', RI2), None, beide=schulter46('moos', MO2), **AK(c, T))
def zapfenwerfer(k): c = RA; rumpf_(k, c, T, 0x9a6a44); blattrock(k, (0x4f6f4a, 0x648a58), .27, .1); riemen(k, -1, RI2); tasche(k, 1); wurzelfuss(k, c); holzkopf(k, c, 'laub', 0x5f8a58); zapfenhut(k); arme(k, 'wurf', lambda k, H: zapfen(k, (H[0], H[1] + .05, H[2])), lambda k, H: zapfen(k, (H[0], H[1] + .03, H[2] + .03), .8), beide=schulter46('laub', C=(0x4f6f4a, 0x648a58)), **AK(c, T))
def sporenschuetze(k):
    c = 0xdccfb6; rumpf_(k, c, ROS, STIEL, None, False); schulterkragen(k, T, .15, .42, 9, STIEL); wurzelfuss(k, c); holzkopf(k, c, None, augen=GLB, brauen=ROS, rillen=.015, nase=.7); pilzhut(k, ROS, .185, .14, STIEL, 9)
    def bovist(k, H): astgewehr(k, H, 'donner', RC, ROS); x, y, z = H; wicht_(k, lambda: (rohr(k, 0xb98a5a, [(x, y + .02, z + .28, .03, .03), (x, y + .02, z + .33, .058, .058), (x, y + .02, z + .38, .05, .05), (x, y + .02, z + .41, .062, .062)], 10, 1, up=(0, 1, 0)), dreh(k, DU, [(.05, 0), (0, .004)], 9, p=(x, y + .02, z + .412), r=(PI / 2, 0, 0)), [kugel(k, ROS, (x + a * .05, y + .02 + b * .05, z + .345), .016, 5) for a, b in ((1, .3), (-1, .3), (0, 1))]))
    arme(k, 'gewehr', bovist, None, beide=schulter46('pilz', ROS), **AK(c, T))
def sprengmeister(k): c = RC; rumpf_(k, c, MO2, AMB, None); schuerze(k, LED3, .08, .09, .215, .125); band_(k, 1, T); wurzelfuss(k, c); holzkopf(k, c, 'wurzel', augen=0xff9a4a); pilzhut(k, T, .165, .11, STIEL, 7); arme(k, 'fass', None, None, beide=schulter46('pilz', AMB), **AK(c, T)); pulverfass(k, c=0xb5763f, reif_=MO2)
def hainwache(k): c = BIR; rumpf_(k, c, T, AMB, None); rindenplatten(k, 0xcfc4b4); umhang(k, T, .3); wurzelfuss(k, c); holzkopf(k, c, 'laub', AMB, brauen=0x4a433c); laubkrone(k, (T, AMB, T, AMB2), 12, .17); wicht_(k, lambda: [platte(k, 0x4a433c, [(-.02, -.003), (.02, -.005), (.018, .004), (-.016, .003)], .008, (x, y, vorn_z(y) + .018)) for x, y in ((.05, .44), (-.045, .4), (.03, .34))]); arme(k, 'gewehr', lambda k, H: astgewehr(k, H, 'muskete', 0xd8ccb8, AMB, 0x6f6258, True), None, beide=schulter46('laub', C=(AMB, AMB2, AMB)), **AK(c, T))
def specht(k): c = RD; rumpf_(k, c, 0x35322f, STIEL, None); patronengurt(k, 1, RI2, AMB); patronengurt(k, -1, RI2, AMB); wurzelfuss(k, c); blattkragen(k, (T, 0x35322f), 11, .1); holzkopf(k, c, None, augen=GLI); spechthaube(k); arme(k, 'gewehr', lambda k, H: astgewehr(k, H, 'repetier', RI2, 0xc8402e), None, **AK(c, T))
def arbeiter(k, frau=0):
    c = RB if not frau else BIR; rumpf_(k, c, None, brust=not frau); blattrock(k, (MO, T, 0x9ab466) if not frau else (T, AMB2), .28, .15, 13); tasche(k, 1); wurzelfuss(k, c); holzkopf(k, c, 'moos' if not frau else None, 0x9ab466, nase=1. if not frau else .4); ohrblatt(k, MO if not frau else AMB)
    if not frau: im_(k, lambda: (reifband(k, T, .118, .086, .02), [platte(k, LAUB[i % 3], LB(.15, .36), .009, (0, .2, 0), (PI / 2 + .28, a, 0), c2=tint(LAUB[i % 3], 1.15)) for i in range(q(9, 7)) for a in [i / q(9, 7) * TAU]], wicht_(k, lambda: strang(k, MO2, [(0, .2, 0), (.01, .24, 0), (.03, .265, 0)], .008, 5))))
    else: weidenhaar(k, AMB, T, 13, .18); bluetenkranz(k, (BLUE[0], T, BLUE[2]), 9)
    arme(k, 'haengt', None, None, **AK(c, T))
def banner_(k): c = BIR; rumpf_(k, c, T, AMB, None); umhang(k, T, .28); blattkragen(k, HERBST, 12, .13); wurzelfuss(k, c); holzkopf(k, c, 'moos', 0xd8d2c0, brauen=0x4a433c); laubkrone(k, HERBST, 13, .2, T); arme(k, 'steht', lambda k, H: banner(k, H, 'zungen', .46, .48, zeichen=baumzeichen, saum=AMB, holz=RI2, spitze=lambda k: wicht_(k, lambda: [platte(k, HERBST[i % 3], LB(.15, .36), .012, (0, 0, 0), (0, 0, a), c2=tint(HERBST[i % 3], 1.2)) for i, a in enumerate(q((-1.1, -.55, 0, .55, 1.1), (-.7, 0, .7)))])), lambda k, H: horn(k, H, RC), **AK(c, T))
def heilerin(k): c = BIR; robe(k, 0xd9dfc0, MO, .03, T, guertel_=None); blattkragen(k, (T, BLUE[1]), 12, .13); heilertasche(k); wurzelfuss(k, c); holzkopf(k, c, None, augen=GLB, nase=.4, brauen=0x8a7f70); weidenhaar(k, 0xe8b0bc, T, 15, .27); bluetenkranz(k, BLUE, 10); arme(k, 'locker', leuchtstab, lambda k, H: korb(k, H, RA, ((MO, 0), (ROS, 1), (GLB, 2), (BLUE[1], 3))), **AK(0xd9dfc0, T, hand=c))
# ---------- Baumhirte, Wurzelwicht, Irrlicht ----------
def baumhirte(k, wurzelt=0):
    """Wandelnder alter Baum: Stamm mit Gesicht, Astarme, Wurzelbeine, Herbstkrone; verwurzelt breiten sich die Beine als Wurzelteller aus"""
    c, d = 0x8f7a66, 0x6a5748; rillen = lambda t, h: 1 + .07 * math.cos(h * 6 + t * 3)
    rohr(k, c, [(0, .5, 0, .2, .18), (0, .62, 0, .29, .24), (0, .85, .0, .25, .21), (0, 1.1, 0, .25, .21), (0, 1.35, 0, .3, .23), (0, 1.5, -.01, .26, .2), (0, 1.66, -.02, .2, .17), (0, 1.75, -.02, .12, .11)], q(18, 11), q(3, 1), fold=rillen)
    with wichtig(k):
        for e in (1, -1): kugel(k, DU, (e * .09, 1.38, .2), (.06, .045, .04), 9); kugel(k, GLI, (e * .09, 1.38, .225), (.036, .03, .025), 9, 'g'); rohr(k, d, [(e * .02, 1.42, .25, .022, .022), (e * .1, 1.46, .25, .032, .03), (e * .22, 1.44, .18, .01, .01)], 7, 2, up=(0, 1, 0))
        rohr(k, tint(c, 1.15), [(0, 1.45, .2, .03, .03), (.005, 1.33, .26, .045, .042), (-.005, 1.24, .32, .038, .036), (0, 1.2, .32, .01, .01)], 8, 2); rohr(k, DU, [(-.1, 1.12, .195, .02, .012), (0, 1.1, .22, .03, .016), (.1, 1.12, .195, .02, .012)], 7, 1, up=(0, 1, 0))
        [rohr(k, tint((MO, MO2)[i % 2], 1.05), [(x, 1.16, .2, .05, .035), (x * 1.1, 1.0 - .05 * (1 - abs(x) * 5), .25, .045, .032), (x * .8, .82 + abs(x) * .9, .25, .006, .006)], 6, 1) for i, x in enumerate(q((-.14, -.07, 0, .07, .14), (-.1, 0, .1)))]
    rohr(k, T, [(0, .9, 0, .262, .225), (0, .93, 0, .28, .24), (0, .98, 0, .262, .225)], q(18, 11), 1, mt(T), fold=rillen); [platte(k, T, [(-.07, 0), (.07, 0), (.075, -.24), (0, -.33), (-.075, -.24)][::-1], .016, (math.sin(a) * .255, .94, math.cos(a) * .225), (-.1, a, 0), m=mt(T)) for a in (0, 2.3, -2.3)]; wicht_(k, lambda: with_zeichen(k))
    for i, (a, l) in enumerate(q(((.6, .26), (1.9, .3), (3.1, .24), (4.4, .3), (5.6, .26)), ((1.2, .28), (3.3, .28), (5.2, .28)))): rohr(k, d, [(math.sin(a) * .08, 1.66, math.cos(a) * .08, .06, .06), (math.sin(a) * l, 1.82, math.cos(a) * l * .8, .035, .035), (math.sin(a) * l * 1.3, 1.95, math.cos(a) * l, .01, .01)], 6, 1)
    C = (AMB, ROS2, AMB2, 0xcf8c3a); N = q(17, 9); [kugel(k, tint(C[i % 4], .92 + .16 * t), (math.sin(a) * r * .36, 1.86 + t * .17, math.cos(a) * r * .3), (q(.13, .17), .1, q(.13, .17)), q(7, 6)) for i in range(N) for t in [1 - 1.5 * (i + .3) / N] for r in [math.sqrt(max(0, 1 - t * t))] for a in [i * 2.4 + .5]]; kugel(k, C[3], (0, 1.86, 0), (.3, .16, .25), 9)
    for s, n in ((1, 'armR'), (-1, 'armL')):
        with k.part(n, (s * .29, 1.38, 0)):
            rohr(k, c, [(-s * .05, .03, 0, .09, .09), (s * .07, -.02, 0, .1, .095), (s * .13, -.25, .02, .07, .07), (s * .14, -.42, .06, .078, .074), (s * .11, -.62, .13, .07, .066), (s * .1, -.7, .15, .05, .05)], q(12, 8), 2, fold=rillen); [rohr(k, d, [(s * .1 + x, -.68, .15 + z, .026, .026), (s * .1 + x * 1.9, -.78, .18 + z * 1.6, .02, .02), (s * .1 + x * 1.5, -.87, .2 + z * 1.2, .004, .004)], 5, 1) for x, z in ((.035, .02), (0, .045), (-.035, .02), (0, -.03))]
            rohr(k, T, [(s * .134, -.3, .03, .082, .082), (s * .138, -.37, .046, .088, .086)], 10, 1, mt(T)); [kugel(k, (MO, tint(MO, 1.15), MO2)[i], (s * (.02 + .05 * i), .07 - .03 * i, .04 * (-1) ** i), (.09, .05, .085), 7) for i in range(q(3, 1))]; [dreh(k, [STIEL, ROS], [(.02, 0), (.055, .006), (0, .045)], 8, p=(s * .17, -.14 - .09 * i, .03), r=(0, 0, -s * .9)) for i in range(q(2, 0))]
    for i, e in enumerate((1, -1)):
        with k.part(f'leg{i}', (e * .17, .66, 0)):
            if not wurzelt: rohr(k, c, [(-e * .02, .08, 0, .12, .13), (0, -.15, .01, .12, .125), (e * .015, -.36, .02, .1, .105), (e * .02, -.56, .02, .125, .13), (e * .02, -.64, .03, .15, .16)], q(12, 8), 2, fold=rillen)
            else: rohr(k, c, [(-e * .02, .08, 0, .13, .14), (0, -.2, .0, .14, .15), (e * .02, -.45, .0, .17, .19), (e * .02, -.66, .0, .22, .25)], q(12, 8), 2, fold=rillen)
            for a in ((.0, .8, -.75, 2.6) if not wurzelt else (-.5, .15, .8, 1.5, 2.2, 2.9)):
                l = .2 if not wurzelt else .4; a *= e; rohr(k, d, [(e * .02 + math.sin(a) * .08, -.5, math.cos(a) * .08, .05, .05), (e * .02 + math.sin(a) * l * .7, -.57, math.cos(a) * l * .7, .045, .045), (e * .02 + math.sin(a) * l, -.655, math.cos(a) * l * 1.1, .012, .012)], 6, 1)
    wurzelt and [(platte(k, (MO, FARN)[i % 2], LB(.16, .3), .01, (math.sin(a) * .36, .02, math.cos(a) * .36), (.6, a, 0), c2=tint(MO, 1.3))) for i, a in enumerate(q((.3, .9, 2.4, 3.8, 4.5, 5.6), ()))]
def with_zeichen(k):
    with k.at((0, .79, .262), 0, 1, .1): baumzeichen(k, STIEL, .45)
def wurzelwicht(k):
    """Kleiner knorriger Wicht: dicker Kopf mit Laubschopf, Krallenhände aus Wurzeln"""
    c, d = 0x9a8068, 0x6a5444; rohr(k, c, [(0, .1, 0, .05, .045), (0, .15, 0, .085, .075), (0, .22, 0, .075, .066), (0, .3, 0, .06, .055), (0, .33, 0, .04, .04)], q(14, 9), 2, fold=lambda t, h: 1 + .05 * math.cos(h * 5)); [platte(k, cc, [(x, -y) for x, y in LB(.1, .42)][::-1], .008, (math.sin(a) * .075, .2, math.cos(a) * .066), (-.3, a, 0), c2=tint(cc, 1.15), m=mt(cc)) for i in range(q(10, 7)) for a in [i / q(10, 7) * TAU] for cc in [(T, MO)[i % 2]]]; rohr(k, T, [(0, .285, 0, .075, .068), (0, .31, 0, .086, .078), (0, .335, 0, .06, .056)], 12, 1, mt(T))
    rohr(k, c, [(0, .31, .01, .05, .05), (0, .36, .015, .098, .088), (0, .43, .01, .108, .1), (0, .49, 0, .085, .082), (0, .525, 0, .04, .04)], q(16, 10), 2, fold=lambda t, h: 1 + .05 * math.cos(h * 6))
    with wichtig(k):
        for e in (1, -1): kugel(k, DU, (e * .045, .42, .09), (.03, .028, .018), 8); kugel(k, GLI, (e * .045, .42, .102), (.02, .02, .012), 8, 'g'); rohr(k, d, [(e * .01, .445, .11, .008, .008), (e * .05, .465, .108, .012, .011), (e * .1, .455, .07, .004, .004)], 6, 1, up=(0, 1, 0))
        rohr(k, tint(c, 1.15), [(0, .435, .095, .014, .013), (0, .405, .135, .017, .016), (0, .39, .18, .004, .004)], 7, 1); strang(k, DU, [(-.045, .375, .1), (0, .36, .11), (.045, .375, .1)], .007, 5); [platte(k, cc, LB(.13 * (1 - .3 * (i % 2)), .32), .009, (math.sin(a) * .05, .5, math.cos(a) * .05), (.4, a, 0), c2=tint(cc, 1.2), m=mt(cc)) for i, a in enumerate((0, 1.05, 2.1, 3.14, 4.2, 5.24)) for cc in [(T, AMB, ROS2)[i % 3]]]
    for s, n in ((1, 'armR'), (-1, 'armL')):
        with k.part(n, (s * .08, .29, 0)): rohr(k, c, [(0, .01, 0, .03, .03), (s * .045, -.06, .01, .024, .024), (s * .045, -.15, .06, .03, .028), (s * .04, -.18, .08, .018, .018)], 8, 2); [rohr(k, d, [(s * .04 + x, -.17, .08 + z, .011, .011), (s * .04 + x * 2, -.215, .1 + z * 1.6, .009, .009), (s * .04 + x * 1.4, -.25, .125 + z, .002, .002)], 5, 1) for x, z in ((.02, .0), (0, .018), (-.02, 0))]
    for i, e in enumerate((1, -1)):
        with k.part(f'leg{i}', (e * .04, .14, 0)): rohr(k, c, [(0, .02, 0, .034, .034), (e * .012, -.06, .005, .028, .028), (e * .015, -.115, .01, .036, .038)], 8, 1); [rohr(k, d, [(e * .015, -.105, .01, .02, .02), (e * .015 + math.sin(a) * .05, -.12, .01 + math.cos(a) * .055, .014, .014), (e * .015 + math.sin(a) * .08, -.137, .01 + math.cos(a) * .09, .002, .002)], 5, 1) for a in (-.7, 0, .7)]
def irrlicht(k):
    """Schwebendes Licht: Glutkern in einer Blütenhülle, Blätterschweif, zwei Zweigärmchen"""
    kugel(k, GLI, (0, .68, .0), (.105, .115, .1), q(14, 9), 'g'); kugel(k, 0xfff3c8, (0, .69, .035), (.08, .085, .075), 10, 'g')
    with wichtig(k): [kugel(k, DU, (e * .038, .7, .106), (.014, .022, .008), 8) for e in (1, -1)]; strang(k, DU, [(-.02, .655, .104), (0, .647, .108), (.02, .655, .104)], .005, 4)
    [platte(k, cc, LB(l, .36), .01, (math.sin(a) * .07, y, math.cos(a) * .07 - .01), (t, a, 0), c2=tint(cc, 1.2), m=mt(cc)) for n, y, t, l, C in ((7, .58, .85, .2, (T, MO)), (6, .6, .35, .2, (STIEL, AMB2))) for i in range(n) for a in [(i + .5) / n * TAU] for cc in [C[i % 2]] if not (t < .5 and abs(math.sin(a / 2)) < .5)]; rohr(k, MO2, [(0, .6, 0, .05, .05), (0, .55, -.03, .035, .035), (.02, .48, -.13, .022, .022), (-.01, .43, -.26, .004, .004)], 7, 1); [platte(k, cc, [(x, -y) for x, y in LB(.13, .32)][::-1], .008, (.01 * i, .54 - .03 * i, -.05 - .05 * i), (1.0, 0, i * .4 - .4), m=mt(cc)) for i, cc in enumerate((T, AMB, T))]; [platte(k, cc, [(x, -y) for x, y in LB(.14, .3)][::-1], .008, (0, .56, 0), (-.35 - .1 * i, a, 0), m=mt(cc)) for i, (a, cc) in enumerate(((.5, T), (2.3, MO), (4.0, T), (5.5, MO)))]; wicht_(k, lambda: [(rohr(k, RC, [(e * .03, .78, -.01, .007, .007), (e * .05, .85, .0, .005, .005)], 4, 1), kugel(k, GLB, (e * .05, .865, 0), .018, 6, 'g')) for e in (1, -1)])
    for s, n in ((1, 'armR'), (-1, 'armL')):
        with k.part(n, (s * .14, .65, .03)): rohr(k, RC, [(-s * .03, 0, 0, .013, .013), (s * .05, -.03, .03, .012, .012), (s * .07, -.06, .09, .012, .012)], 6, 1); [rohr(k, RC, [(s * .07, -.06, .09, .009, .009), (s * .07 + x, -.07, .15, .002, .002)], 4, 1) for x in (-.03, 0, .03)]; kugel(k, GLB, (s * .07, -.05, .13), .022, 7, 'g')
# ---------- Berittene ----------
def geweih(k, c=ELFEN, s=1., p=(0, .775, .33), laub=None):
    """Hirschgeweih mit vier Enden je Seite"""
    with wichtig(k), k.at(p, 0, s):
        for e in (1, -1): P = [(.03, 0, 0), (.09, .09, -.05), (.15, .19, -.06), (.15, .32, -.01)]; rohr(k, c, [(e * x, y, z, r, r) for (x, y, z), r in zip(P, (.018, .016, .013, .003))], 6, 1); [rohr(k, c, [(e * a[0], a[1], a[2], .012, .012), (e * b[0], b[1], b[2], .003, .003)], 5, 1) for a, b in q((((.05, .03, -.02), (.06, .11, .09)), ((.1, .11, -.05), (.18, .17, .04)), ((.15, .2, -.055), (.23, .29, -.06))), (((.05, .03, -.02), (.06, .11, .09)), ((.13, .16, -.055), (.22, .25, -.03))))]; laub and [platte(k, laub[i % len(laub)], LB(.07, .38), .008, (e * x, y, z), (0, 0, -e * a), m=mt(laub[i % len(laub)])) for i, (x, y, z, a) in enumerate(((.15, .3, -.01, .1), (.17, .16, .03, 1.2), (.22, .28, -.06, .8)))]
def hirsch(k, c=0xa8744a, bauch=0xe6cfa8, geweih_=True, flecken=False, s=1., laub=None):
    """Reithirsch: heller Hals und Spiegel, Lauschohren, kurzer Wedel, Geweih"""
    pferd(k, c, tint(c, .8)); kugel(k, bauch, (0, .6, .28), (.07, .11, .07), q(10, 7)); kugel(k, bauch, (0, .5, -.31), (.075, .09, .05), q(10, 7)); wicht_(k, lambda: [platte(k, c, LB(.12, .34), .012, (e * .045, .76, .33), (0, e * .5, -e * 1.25), c2=bauch) for e in (1, -1)]); geweih_ and geweih(k, s=s, laub=laub)
    flecken and q(1, 0) and [kugel(k, 0xf6ead0, (e * (.118 - .012 * (i % 2)), .5 + .035 * (i % 3), -.22 + .07 * i), (.008, .016, .016), 5) for e in (1, -1) for i in range(7)]
def elch(k, c=0x7a5c46, s=1.):
    hirsch(k, c, 0xbfa48a, False); kugel(k, tint(c, .8), (0, .585, .13), (.075, .06, .1), q(12, 7)); rohr(k, tint(c, .8), [(0, .64, .42, .03, .03), (0, .565, .425, .022, .022), (0, .52, .42, .004, .004)], 7, 1); rohr(k, c, [(0, .69, .44, .04, .04), (0, .64, .5, .042, .036), (0, .62, .535, .03, .026)], 9, 1)
    with wichtig(k): [platte(k, ELFEN, [(0, 0), (e * .06, .03), (e * .13, .02), (e * .25, .05), (e * .29, .13), (e * .24, .115), (e * .25, .2), (e * .19, .14), (e * .18, .235), (e * .13, .15), (e * .1, .22), (e * .07, .11), (e * .01, .05)][::e], .02, (e * .035, .775, .33), (-.25, -e * .35, 0), c2=tint(ELFEN, 1.12)) for e in (1, -1)]
def blattdecke(k, c=T, saum=MO, l=.19, z=6): decke(k, c, saum, l, z, .11, -.23); brustgurt(k, MO2, AMB, None); sattel(k, RI2)
def reiter_(k, c, koerper_, kopf_, haltung, re, li=None, **kw):
    reitbeine(k, c, c)
    with sitz(k): koerper_(k); kopf_(k)
    arme_reiter(k, haltung, re, li, **{**AK(c, T), **kw})
def hirschreiter(k, st=0): c = RA if not st else RC; hirsch(k, 0xa8744a if not st else 0x8a5a3c, s=1. if not st else 1.1, laub=None if not st else (AMB, ROS2)); blattdecke(k, T, MO if not st else AMB, .18 + .04 * st); reiter_(k, c, lambda k: (rumpf_(k, c, None), blattkragen(k, (MO, T) if not st else HERBST), st and (rindenplatten(k, RB), q(1, 0) and umhang(k, T, .26))), lambda k: (holzkopf(k, c, None if not st else 'moos', MO2), laubkrone(k, (MO, T, 0x9ab466), 9, .14) if not st else (eichelhut(k, 0x6f4a30, T, False), zweige(k, RI2, 1.1))), 'reiter', lambda k, H: dornlanze(k, H, 1.02, st), lambda k, H: laubschild(k, H, (.12, .145) if not st else (.14, .16), ross=True), beide=schulter46('rinde', RB) if st else None)
def elchreiter(k): c = RD; elch(k); decke(k, T, AMB, .25, 5, .12, -.24); brustgurt(k, MO2, AMB, None); sattel(k, RI2); reiter_(k, c, lambda k: (rumpf_(k, c, None), rindenplatten(k, RC), q(1, 0) and umhang(k, T, .28)), lambda k: (holzkopf(k, c, 'laub', AMB), dornhelm(k, RC, T)), 'reiter', lambda k, H: dornlanze(k, H, 1.1, 1), lambda k, H: laubschild(k, H, (.15, .17), ross=True), beide=schulter46('moos'))
def rehreiter(k): c = RB; hirsch(k, 0xc08a58, 0xf0e0c2, False, True); blattdecke(k, MO2, AMB2, .17, 7); reiter_(k, c, lambda k: (rumpf_(k, c, None, moos=MO), band_(k, 1, T), riemen(k, -1, RI2)), lambda k: (holzkopf(k, c, 'wurzel'), pilzhut(k, AMB, .155, .1, STIEL, 6), im_(k, lambda: reifband(k, T, .105, .09, .02))), 'gewehr', lambda k, H: astgewehr(k, H, 'karabiner'), None)
def panzerhirsch(k): c = RC; hirsch(k, 0x6f5644, 0xb8a48c, True, s=1.05); (panzerdecke(k, RB, 0x9a8670) if FEIN[0] else decke(k, RB, RI2, .26, 0, .12, -.25)); decke(k, T, MO, .2, 5, .1, -.22); q(1, 0) and rossstirn(k, RB); sattel(k, RI2); reiter_(k, c, lambda k: (rumpf_(k, c, None), rindenplatten(k, RB), q(1, 0) and umhang(k, T, .28)), lambda k: (holzkopf(k, c, None, augen=0xff9a4a), dornhelm(k, RB, T)), 'reiter', lambda k, H: dornlanze(k, H, 1.15, 1), None, beide=schulter46('rinde', RB))
def spaeher(k): c = BIR; hirsch(k, 0xd8cdb8, 0xf3ead6, True, s=.75); blattdecke(k, 0xa8c07a, AMB2, .14, 7); satteltaschen(k, RI2, T); reiter_(k, c, lambda k: (rumpf_(k, c, None, brust=False), umhang(k, T, .36)), lambda k: (holzkopf(k, c, None, nase=.5, augen=GLB, brauen=0x8a7f70), pusteblume(k)), 'zuegel', lambda k, H: horn(k, H, RC), None)
FIG = volk(('u_f46', 'u_f46_1', 'u_sp46a_v46', 'u_sp46b_v46'), u_f46=baumhirte, u_f46_1=lambda k: baumhirte(k, 1), u_spear_f46=speer, u_spear_f46_1=lambda k: speer(k, 1), u_sword_f46=klinge, u_sword_f46_1=lambda k: klinge(k, 1), u_archer_f46=bogner, u_archer_f46_1=lambda k: bogner(k, 1), u_xbow_v46=kastanienschuetze, u_musk_v46=hohlstamm, u_skirm_v46=mooslaeufer, u_gren_v46=zapfenwerfer, u_gunner_f46=sporenschuetze, u_guard_v46=hainwache, u_rep_f46=specht, u_keg_f46=sprengmeister, u_worker_f46=arbeiter, u_worker_f46_1=lambda k: arbeiter(k, 1),
    u_banner_f46=banner_, u_healer_f46=heilerin, u_sp46a_v46=wurzelwicht, u_sp46b_v46=irrlicht, u_rider_f46=hirschreiter, u_rider_f46_1=lambda k: hirschreiter(k, 1), u_knight_f46=elchreiter, u_drag_f46=rehreiter, u_cuir_v46=panzerhirsch, u_scout_f46=spaeher)
if __name__ == '__main__': A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; schau(FIG, A[0], 'fern' not in A, 7, nur=[a for a in A[1:] if a != 'fern'] or None) if A else bauen(46, FIG)
