# Trachten des Volkes 52 Uhrwerker, siehe tracht.py: keine Menschen, sondern Maschinen aus Messing, Kupfer und Holz wie altes Blechspielzeug. Runde Glasaugen, Kugelgelenke, Kolbenbeine und bei jedem ein Aufziehschlüssel im Rücken.
# Jede Truppe hat eine eigene Bauform (Blechtonne, Laterne, Nussknacker, Kessel, Glocke, Spieluhr, Kuckucksuhr, Teekanne, Taschenuhr, Ofen, Zinnsoldat …), damit man sie aus der Höhe unterscheidet. Pferde aus Holzdauben und Messing, Schlüssel an der Flanke.
# Dazu die eigene Einheit u_f52 (Koloss) und das Zubehör p_schrott (Gruppe v52).
from tracht import *
from schlank import kiste, perle, schlauch, stange, rohr
from sea import bow, GRIP
from nations import rng, disc
from late import repeater
import tracht as TR
ME, ME2, ME3, KU, KU2, PAT = 0xc8963c, 0xe8c268, 0x8f6628, 0xc0703e, 0x8a482a, 0x62a08c          # Messing, hell und dunkel; Kupfer, hell und dunkel; Grünspan
EI, EI2, HO, HO2, HO3 = 0x6a717c, 0x3b4048, 0x9a6236, 0x63402a, 0xc49058                          # Eisen, Schwarzblech; Holz, dunkel, hell
EM, SW, RO, GLAS, GLUT = 0xf6edd6, 0x2a2522, 0xc64034, 0xd4f2ff, 0xffa23c                         # Emaille, Schwarz, Lackrot, Augenglas, Ofenglut
def fein(): return stange.__name__ != 'stange'                                                   # Nahmodell (fein.py tauscht die Teile aus)
# ---------- Maschinenteile ----------
def rad_(k, c, p, r, n=8, t=.02, rx=0., ry=0., rz=0., nabe=ME3, hinten=False, m='v', tief=.78):
    """Zahnrad, Blick nach +z (vor der Drehung); hinten = auch von hinten zu sehen"""
    P = [(math.sin((i + o) / n * TAU) * r * q, math.cos((i + o) / n * TAU) * r * q) for i in range(n) for o, q in ((-.3, tief), (-.17, 1), (.17, 1), (.3, tief))]; e = len(P)
    with k.at(p, ry, 1, rx, rz):
        k.add([(x, y, t / 2) for x, y in P] + [(x, y, -t / 2) for x, y in P], [tuple(range(e))[::-1]] + [(i, (i + 1) % e, e + (i + 1) % e, e + i) for i in range(e)] + ([tuple(range(e, 2 * e))] if hinten else []), c, m, jit=.03)
        if nabe: g = lambda z, q: [(math.sin(i / 6 * TAU) * r * q, math.cos(i / 6 * TAU) * r * q, z) for i in range(6)]; k.add(g(t / 2 + .001, .34) + g(t / 2 + .012, .24), [(i, 6 + i, 6 + (i + 1) % 6, (i + 1) % 6) for i in range(6)] + [tuple(range(6, 12))[::-1]], nabe); hinten and k.add(g(-t / 2 - .002, .34), [tuple(range(6))], nabe)
def auge(k, p, r=.024, rand=ME3, ry=0., n=6, pup=True, rx=0., c=GLAS):
    """Rundes Glasauge im Messingring, Blick +z"""
    n = n * 2 if fein() else n; g = lambda q, z: [(math.sin(i / n * TAU) * q, math.cos(i / n * TAU) * q, z) for i in range(n)]
    with k.at(p, ry, 1, rx):
        k.add(g(r * 1.42, -.012) + g(r * 1.05, .014), [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], rand); k.add(g(r * 1.06, .012), [tuple(range(n))[::-1]], c, 'g', jit=0)
        pup and k.add(g(r * .5, .0145), [tuple(range(n))[::-1]], SW, jit=0)
def augen(k, y, z, a=.034, r=.024, rand=ME3, ry=.18, **kw): [auge(k, (s * a, y, z), r, rand, s * ry, **kw) for s in (1, -1)]
def schluessel(k, p=(0, .31, -.1), s=1., c=ME2, l=.075, rz=.45, ry=0., rx=0., loch=True):
    """Aufziehschlüssel: Schaft nach −z, zwei runde Griffe, schräg gestellt, damit man sie von oben und von hinten sieht"""
    with k.at(p, ry, s, rx, rz):
        stange(k, ME3, (0, 0, .03), (0, 0, -l), .015, 4); n = 10 if fein() else 6
        for q in (1, -1):
            g = lambda w: [(q * .064 + math.cos(i / n * TAU + .5) * w * 1.12, 0, -l - .012 + math.sin(i / n * TAU + .5) * w) for i in range(n)]
            if loch: k.add(g(.058) + g(.025), [f for i in range(n) for a in [(i, (i + 1) % n, n + (i + 1) % n, n + i)] for f in (a, a[::-1])], c, jit=.03)
            else: two(k, g(.056), [tuple(range(n))], c)
            if fein(): h = lambda y: [(x, y, z) for x, _, z in g(.058)]; k.add(h(.009) + h(-.009), [f for i in range(n) for a in [(i, (i + 1) % n, n + (i + 1) % n, n + i)] for f in (a, a[::-1])], tint(c, .9))
def blatt(k, p, r, c=EM, rand=ME, n=10, ry=0., rx=0., h=.4, m_=-.1, tiefe=.014, marken=4, sw=SW):
    """Zifferblatt mit zwei Zeigern (h, m = Winkel), Blick +z"""
    n = n * 2 if fein() else n; g = lambda q, z: [(math.sin(i / n * TAU) * q, math.cos(i / n * TAU) * q, z) for i in range(n)]
    with k.at(p, ry, 1, rx):
        k.add(g(r * 1.16, 0) + g(r, tiefe), [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], rand, mt(rand)); k.add(g(r * 1.01, tiefe * .95), [tuple(range(n))[::-1]], c, mt(c), jit=0)
        z = tiefe + .002
        for a in range(marken): u = a / marken * TAU; x, y = math.sin(u), math.cos(u); k.add([(x * r * q + y * e * r * .05, y * r * q - x * e * r * .05, z) for q, e in ((.72, -1), (.72, 1), (.92, 1), (.92, -1))], [(0, 1, 2, 3)], sw, jit=0)
        for a, l, w in ((h, .5, .09), (m_, .8, .06)): x, y = math.sin(a), math.cos(a); k.add([(-x * r * .12, -y * r * .12, z + .002), (y * r * w - 0, -x * r * w, z + .002), (x * r * l, y * r * l, z + .002), (-y * r * w, x * r * w, z + .002)], [(0, 1, 2, 3)], sw, jit=0)
def koerper(k, P, C, n=8, sq=.86, **kw): lat(k, P, C, n, (0, 0, 0), PI / n, s=(1, 1, sq), cap=False, **kw)
def nieten(k, y, r, n=6, c=ME2, sq=.86, R=.011, vorn=False): [perle(k, c, (math.sin(a) * r, y, math.cos(a) * r * sq), R) for i in range(n) for a in [(i + .5) / n * TAU if not vorn else -1.1 + 2.2 * i / (n - 1)]]
# ---------- Glieder ----------
def marm(k, s, c=T, m='t', skin=ME, bend=True, fist=None, w=1., E=None, H=None):
    """Arm aus zwei Rohren mit Kugelgelenken; gleiche Gelenkpunkte wie units.arm"""
    E = E or ((s * .03, -.095, .0) if bend else (s * .022, -.085, .006)); H = H or ((s * .02, -.125, .105) if bend else (0, -.165, .026)); f = fist or ME
    k.ball(ME2, (0, .004, 0), .045 * w, 0, 0, (0, 0, 0)); (k.ball if fein() else lambda c_, p, r_, *a: perle(k, c_, p, r_ * 1.12))(f, E, .034 * w, 0)
    stange(k, c, (0, 0, 0), E, .037 * w, 5, .86, m=m); stange(k, tint(f, .92), E, H, .026 * w, 5, 1.1); k.ball(f, H, .036 * w, 0); return H
def gunR(k, gun, c=T, m='t', skin=ME, fist=None, w=1.): marm(k, 1, c, m, skin, fist=fist, w=w, E=(.05, -.07, .025), H=(GRIP[0], GRIP[1] - .02, GRIP[2] - .01)); gun(k, GRIP)
def gunL(k, c=T, m='t', skin=ME, fist=None, w=1., z=.25): marm(k, -1, c, m, skin, fist=fist, w=w, E=(.01, -.05, .115), H=(.165, .015, z))
def bowR(k, c, m, skin, fist=None): H = marm(k, 1, c, m, skin, fist=fist, E=(.055, -.075, -.015), H=(-.035, -.05, .085)); stange(k, HO3, (H[0] + .01, H[1], H[2] - .03), (H[0] - .175, H[1] + .012, H[2] + .26), .008, 3); k.cone(ME2, (H[0] - .172, H[1] + .012, H[2] + .255), .018, .05, 4, (PI / 2, -.59, 0)); two(k, [(H[0] + .01, H[1] + .02, H[2] - .05), (H[0] - .02, H[1] + .022, H[2]), (H[0] - .02, H[1] - .018, H[2]), (H[0] + .01, H[1] - .02, H[2] - .05)], [(0, 1, 2, 3)], RO)
def bowL(k, c, m, skin, L=.27, wood=ME, rec=False, tip=None, fist=None): bow(k, marm(k, -1, c, m, skin, fist=fist, E=(-.03, -.05, .08), H=(-.005, -.04, .19)), L, wood, rec=rec, tip=tip)
def rbein(k, c=EI, schuh=HO2):
    for s in (1, -1): stange(k, c, (s * .06, .21, .02), (s * .155, .14, .09), .036, 5, .9); perle(k, ME2, (s * .155, .14, .09), .04); stange(k, tint(c, .9), (s * .155, .14, .09), (s * .16, -.01, .05), .027, 5, 1.1); kiste(k, schuh, (s * .16, -.045, .07), (.056, .045, .115))
def bn(c=ME, u=EI, fuss=HO2, w=1., knie=ME2, holz=False):
    """Kolbenbeine: Oberrohr, Kniekugel, Kolbenstange, breiter Fuß; holz = gedrechselt"""
    def f(k):
        for i, s in enumerate((1, -1)):
            with k.part(f'leg{i}', (s * .055, HIP, 0)):
                stange(k, c, (0, .012, 0), (0, -.075, 0), .042 * w, 5, .92, m=mt(c)); perle(k, knie, (0, -.08, .004), .04 * w); stange(k, u, (0, -.17, 0), (0, -.08, 0), (.036 if holz else .025) * w, 5, 1.05, m=mt(u)); kiste(k, fuss, (0, -.19, .016), (.074 * w, .042, .122), m=mt(fuss))
    return f
def bau(f):
    """Baut die Figur mit den Gliedern der Uhrwerker statt mit Menschenarmen"""
    def g(k):
        neu = dict(arm=marm, gunR=gunR, gunL=gunL, bowR=bowR, bowL=bowL, rlegs=rbein); alt = {n: TR.__dict__[n] for n in neu}
        try: TR.__dict__.update(neu); return f(k)
        finally: TR.__dict__.update(alt)
    return g
# ---------- Köpfe: Mitte um y .52, Hals verdeckt ab .42 ----------
def dose(k, c=ME, r=.082, y=.44, h=.135, deckel=None, n=8, a=.034, ry=.18, rund=.55, hals=True, mund=True, m=None):
    """Blechkopf mit gewölbtem Deckel"""
    hals and rohr(k, ME3, (0, .4, 0), .034, .05, 5); d = deckel or tint(c, 1.12); lat(k, [(r * .8, y - .006), (r, y + .012), (r, y + h - .02), (r * rund, y + h + .012), (0, y + h + .022)], [tint(c, .8), c, d, d], n, (0, 0, .002), PI / n); augen(k, y + h * .6, r * .93, a, .025, ry=ry)
    z = r * (1.02 if fein() else .945); mund and k.add([(-.026, y + .026, z * .96), (0, y + .022, z), (.026, y + .026, z * .96), (.026, y + .038, z * .96), (0, y + .034, z), (-.026, y + .038, z * .96)], [(0, 1, 4, 5), (1, 2, 3, 4)], SW, jit=0)
    if fein(): [k.ball(ME2, (s * r * 1.0, y + h * .55, 0), (.012, .022, .022), 0) for s in (1, -1)]
def trichter(k, c=KU, y=.585, r=.088, h=.1): lat(k, [(r, y), (r * .24, y + h * .62), (r * .2, y + h)], c, 8, ph=PI / 8, cap=ME3)
def ringel(k, y, r, h, c=T, n=8, sq=.86, f=1.): lat(k, [(r, y), (r * f, y + h)], c, n, ph=PI / n, s=(1, 1, sq), cap=False); fein() and [k.ball(tint(c, 1.12) if c != T else ME2, (math.sin(a) * (r * (1 + f) / 2 + .002), y + h / 2, math.cos(a) * (r * (1 + f) / 2 + .002) * sq), .0075, 0) for i in range(12) for a in [(i + .5) / 12 * TAU]]
# ---------- Bauformen ----------
def tonne(k, c=T, w=1., lat_=HO):                                                                # Blechtonne: Mittelteil Spielerfarbe, Holzdauben unten, Messingreifen
    koerper(k, [(.098 * w, .165), (.118 * w, .185), (.12 * w, .255), (.118 * w, .35), (.09 * w, .405), (0, .42)], [ME3, lat_, c, c, ME], 8); ringel(k, .245, .126 * w, .024, ME); ringel(k, .33, .123 * w, .02, ME2)
def kessel(k, c=T, w=1., b=.144, uhr=True):                                                                 # Dampfkessel mit dickem Bauch und Druckmesser
    koerper(k, [(.07 * w, .13), (b * .92 * w, .19), (b * w, .26), (b * .88 * w, .335), (.075 * w, .405), (0, .42)], [KU2, KU, c, c, ME], 9, .9); ringel(k, .252, b * 1.03 * w, .02, ME2, 9, .9); uhr and blatt(k, (0, .3, b * .84 * w), .036, rx=-.35, marken=0, n=7)
def glocke_(k, c=T, w=1.):                                                                        # Glocke: weit ausschwingender Rand
    koerper(k, [(.166 * w, .125), (.15 * w, .15), (.118 * w, .22), (.108 * w, .33), (.08 * w, .4), (0, .42)], [ME2, c, c, ME, ME], 9, .9); koerper(k, [(.12 * w, .14), (.166 * w, .125)], ME3, 9, .9); ringel(k, .222, .122 * w, .026, ME2, 9, .9)
def spieluhr(k, c=T, holz=HO, scheibe=False):                                                     # Spieluhr: Holzkasten, vorn die Stiftwalze, Deckel in Spielerfarbe
    kiste(k, holz, (0, .165, 0), (.2, .16, .165), ohne=(0, 1)); kiste(k, HO2, (0, .155, 0), (.222, .028, .186), ohne=()); kiste(k, c, (0, .325, 0), (.225, .034, .19), m=mt(c), ohne=()); koerper(k, [(.085, .358), (.055, .42)], c, 6)
    if scheibe: rad_(k, ME2, (0, .247, .092), .068, 9, .014, nabe=KU)
    else: k.add([(-.076, .185, .0845), (.076, .185, .0845), (.076, .312, .0845), (-.076, .312, .0845)], [(0, 1, 2, 3)], HO2, jit=0); rohr(k, ME2, (-.072, .248, .088), .04, .144, 7, 1, (0, 0, -PI / 2)); [perle(k, ME3, (x, y, z), .012) for x, y, z in ((-.05, .262, .125), (-.015, .238, .128), (.02, .268, .122), (.052, .24, .127))]
def haus_(k, c=T, dach=T):                                                                       # Kuckucksuhr: Gehäuse mit Zifferblatt, darunter zwei Zapfen
    kiste(k, c, (0, .17, 0), (.19, .21, .15), m=mt(c), ohne=(0, 1)); [stange(k, HO2, (q * .092, .17, .073), (q * .092, .38, .073), .013, 3) for q in (1, -1)]; kiste(k, HO2, (0, .158, 0), (.21, .024, .17), ohne=()); blatt(k, (0, .28, .076), .055, n=8, marken=0); [lat(k, [(.0, .08), (.02, .1), (.016, .155)], ME3, 5, (x, 0, .06), cap=False) for x in (-.03, .035)]; koerper(k, [(.115, .378), (.05, .425)], c, 4)
def rock_(k, c=T, w=1., knoepfe=3, guert=ME, saum=ME2, kragen_=ME, breit=.135):                     # Zinnsoldat: schlanker Blechrock
    koerper(k, [(breit * w, .125), (.1 * w, .225), (.108 * w, .33), (.098 * w, .392), (.04, .425)], [c, c, c, kragen_], 8, .82); ringel(k, .213, .108 * w, .026, guert, sq=.82); saum and ringel(k, .121, breit * 1.02 * w, .02, saum, sq=.82, f=.97); [perle(k, ME2, (0, y, .083 * w), .012) for y in (.265, .31, .355)[:knoepfe]]
def kugel_(k, c=T, r=.142, y=.275, c2=ME):                                                          # Kugelleib mit Bauchring
    koerper(k, [(r * .5, y - r * .86), (r * .87, y - r * .5), (r, y), (r * .87, y + r * .5), (r * .5, y + r * .86), (0, y + r)], [c2, c2, c, c, c2], 9, .94); ringel(k, y - .012, r * 1.03, .024, ME2, 9, .94)
def fassl(k, c=T, holz=HO):                                                                        # Fassleib mit Zapfhahn
    koerper(k, [(.105, .15), (.138, .215), (.142, .28), (.125, .35), (.098, .405), (0, .408)], [holz, c, c, holz, HO2], 9, .92); [ringel(k, y, r, .022, EI2, 9, .92, f) for y, r, f in ((.182, .131, 1.05), (.34, .133, .95))]; stange(k, ME2, (0, .2, .11), (0, .2, .165), .014, 4, ende=True); kiste(k, ME2, (0, .2, .155), (.012, .035, .012))
# ---------- Kopfputz ----------
def flamme(k, y, s=1., c=T): busch(k, (0, y, 0), .13 * s, .042 * s, c)
def tschako(k, c=T, y=.555, h=.12, blech=ME2, schirm=SW, puschel=RO, r=.09):
    lat(k, [(r * .96, y), (r * .94, y + h * .8), (r * 1.1, y + h), (0, y + h + .012)], [c, c, tint(c, .85) if c != T else ME3], 8, ph=PI / 8); ringel(k, y - .004, r * 1.02, .022, blech, sq=1.); two(k, [(-.06, y + .004, r * .8), (.06, y + .004, r * .8), (.045, y - .008, r * 1.32), (-.045, y - .008, r * 1.32)], [(0, 1, 2, 3)], schirm)
    k.add([(-.032, y + .062, r + .001), (0, y + .03, r + .004), (.032, y + .062, r + .001), (0, y + .1, r + .006)], [(0, 1, 2, 3)], blech, jit=0); puschel and lat(k, [(.012, 0), (.03, .03), (.026, .075), (0, .09)], puschel, 5, (0, y + h, r * .8), cap=False)
def dampfrohr(k, p, h=.14, r=.026, c=EI2): x, y, z = p; rohr(k, c, p, r, h, 6); rohr(k, ME, (x, y + h - .004, z), r * 1.35, .026, 6, oben=True)
def nussknacker(k, hut=T, hoch=.14, bart_=EM, blech=False):
    """Kantiger Holzkopf mit großem Kiefer, weißem Bart und hoher Mütze"""
    rohr(k, HO2, (0, .4, 0), .04, .04, 5); kiste(k, HO3, (0, .455, 0), (.142, .105, .135), ohne=(0, 1)); kiste(k, HO3, (0, .425, .008), (.1, .032, .138)); kiste(k, bart_, (0, .44, -.06), (.152, .09, .03), ohne=(0, 1, 2)); k.add([(-.045, .456, .0685), (.045, .456, .0685), (.045, .482, .0685), (-.045, .482, .0685)], [(0, 1, 2, 3)], EM, jit=0)
    two(k, [(-.052, .44, .078), (.052, .44, .078), (.03, .36, .092), (0, .335, .094), (-.03, .36, .092)], [(0, 1, 2, 3, 4)], bart_); two(k, [(-.06, .494, .073), (0, .502, .078), (.06, .494, .073), (.036, .476, .08), (-.036, .476, .08)], [(0, 1, 2, 3, 4)], SW); augen(k, .53, .068, .034, .022, ry=.0); perle(k, RO, (0, .508, .078), .016)
    lat(k, [(.092, .556), (.094, .58), (.09, .582), (.1, .56 + hoch), (0, .575 + hoch)], [ME, ME, hut, ME2], 8, ph=PI / 8); blech and k.add([(-.045, .6, .094), (.045, .6, .094), (.04, .67, .099), (0, .7, .101), (-.04, .67, .099)], [(0, 1, 2, 3, 4)], ME2)
def haube_(k, c=T, y=.56, h=.075, r=.09, spitz=ME2): lat(k, [(r, y), (r * .9, y + h * .5), (r * .5, y + h * .95), (0, y + h * 1.1)], c, 8, ph=PI / 8); ringel(k, y - .006, r * 1.05, .02, ME, sq=1.); spitz and k.cone(spitz, (0, y + h, 0), .02, .07, 5)
def laternenkopf(k):
    """Scout: gläserne Laterne mit Dach, darin die Augen vor dem Licht"""
    rohr(k, ME3, (0, .4, 0), .034, .045, 5); rohr(k, ME, (0, .44, 0), .085, .022, 6, oben=True); rohr(k, 0xffd98a, (0, .462, 0), .068, .1, 6, m='g'); [stange(k, ME3, (math.sin(a) * .078, .455, math.cos(a) * .078), (math.sin(a) * .078, .57, math.cos(a) * .078), .009, 3) for i in range(6) for a in [(i + .5) / 6 * TAU]]
    augen(k, .51, .076, .032, .024, ry=.0); lat(k, [(.112, .558), (.062, .615), (.03, .63), (0, .65)], [T, ME, ME2], 6, ph=0); k.add([(math.sin(i / 6 * TAU) * .112, .558, math.cos(i / 6 * TAU) * .112) for i in range(6)], [tuple(range(6))[::-1]], ME3); perle(k, ME2, (0, .665, 0), .024)
def dachkopf(k, dach=T):
    """Kuckucksuhr: Kopf unter spitzem Giebeldach, im Türchen darüber der Kuckuck"""
    rohr(k, HO2, (0, .4, 0), .036, .05, 5); kiste(k, HO3, (0, .445, 0), (.14, .1, .12), ohne=(1,)); augen(k, .5, .062, .034, .025, ry=0); k.add([(-.07, .545, .06), (.07, .545, .06), (0, .63, .06)], [(0, 1, 2)], HO3); k.add([(-.07, .545, -.06), (.07, .545, -.06), (0, .63, -.06)], [(2, 1, 0)], HO3)
    for q in (1, -1): k.add([(q * .108, .515, -.09), (q * .108, .515, .09), (0, .648, .09), (0, .648, -.09), (q * .098, .5, -.09), (q * .098, .5, .09), (0, .628, .09), (0, .628, -.09)], [f if q > 0 else f[::-1] for f in ((0, 3, 2, 1), (4, 5, 6, 7), (1, 2, 6, 5), (3, 0, 4, 7), (0, 1, 5, 4))], dach, mt(dach), jit=.02)
    perle(k, RO, (0, .578, .075), .02); k.cone(GLUT, (0, .578, .085), .009, .03, 3, (PI / 2, 0, 0))
def uhrkopf(k): dose(k, ME, .068, .455, .105, a=.029); stange(k, ME2, (0, .575, 0), (0, .6, 0), .018, 5); [k.add([(x * r, .625 + y * r, z) for r in (.045, .026) for x, y in P], [f for i in range(7) for a in [(i, (i + 1) % 7, 7 + (i + 1) % 7, 7 + i)] for f in (a, a[::-1])], ME2) for z in (0,) for P in [[(math.sin(i / 7 * TAU), math.cos(i / 7 * TAU)) for i in range(7)]]]
def uhrleib(k):
    """Fahnenträger: große Taschenuhr; Gehäuse in Spielerfarbe, vorn das Zifferblatt"""
    with k.at((0, .275, -.05), 0, 1, PI / 2): lat(k, [(.105, -.012), (.152, .012), (.158, .05), (.148, .088)], [T, T, ME], 11, cap=False); k.add([(math.sin(i / 11 * TAU) * .105, -.012, math.cos(i / 11 * TAU) * .105) for i in range(11)], [tuple(range(11))[::-1]], T, 't')
    blatt(k, (0, .275, .036), .125, n=11, h=.9, m_=-.35, rand=ME2, marken=6)
def kannenleib(k):
    """Heilerin: bauchige Teekanne mit Tülle, Emaille und Spielerfarbe"""
    koerper(k, [(.085, .13), (.142, .19), (.152, .25), (.125, .33), (.07, .385), (.045, .42)], [ME, T, T, EM, ME], 9, .92); schlauch(k, ME, [(-.06, .24, .11), (-.075, .27, .175), (-.085, .335, .195)], [.032, .02, .016], 5); two(k, [(-.012, .33, .118), (.012, .33, .118), (.012, .35, .108), (-.012, .35, .108)], [(0, 1, 2, 3)], RO)
def kannenkopf(k): dose(k, EM, .078, .44, .1, ME, rund=.8, a=.032); lat(k, [(.088, .545), (.07, .585), (.02, .605)], T, 8, ph=PI / 8, cap=False); perle(k, ME2, (0, .62, 0), .03)
def ofen(k):
    """Schütze mit schwerer Büchse: eiserner Kanonenofen, hinter der Klappe Glut"""
    koerper(k, [(.12, .15), (.132, .17), (.13, .35), (.09, .4), (0, .42)], [ME3, EI, T, ME], 8, .9); ringel(k, .255, .136, .1, T, sq=.9, f=.985); ringel(k, .345, .137, .022, ME2, sq=.9); k.add([(-.05, .18, .115), (.05, .18, .115), (.05, .243, .115), (-.05, .243, .115)], [(0, 1, 2, 3)], GLUT, 'g', jit=0); [kiste(k, EI2, (x, .175, .116), (.01, .074, .01)) for x in (-.05, -.017, .017, .05)]
def rohrkopf(k): dose(k, EI, .08, .44, .12, ME3, rund=.7); lat(k, [(.092, .555), (.098, .572), (.05, .61)], [ME, T], 8, ph=PI / 8, cap=False); dampfrohr(k, (0, .59, -.01), .11, .036)
def kreuzgurt(k, c=EM, f=1.06): [strap(k, e, c, .03, f=f, o=.006 + .002 * e) for e in (1, -1)]
def schulterklappen(k, c=ME2): [rohr(k, c, (s * .108, .425, 0), .052, .018, 6, .55, oben=True) for s in (1, -1)]
# ---------- Waffen ----------
def zeigerblatt(s=1.): return [(-.012, -.04), (.012, -.04), (.014, .03 * s), (.05 * s, .085 * s), (.014, .12 * s), (.012, .16 * s), (0, .27 * s), (-.012, .16 * s), (-.014, .12 * s), (-.05 * s, .085 * s), (-.014, .03 * s)]
def zeigerspiess(k, H, L=.8, s=1., c=ME2, band=None, st=HO2, rad=None):
    """Spieß, dessen Blatt ein großer Uhrzeiger ist"""
    b, a = schaft(k, H, L, -.2, st, .0135); klinge_(k, b, a, zeigerblatt(s), c, .014); band and two(k, [(b[0], b[1] - .06, b[2] - .005), (b[0], b[1] - .2, b[2] - .02), (b[0] - .03, b[1] - .19, b[2] - .2), (b[0] - .03, b[1] - .09, b[2] - .17)], [(0, 1, 2, 3)], band, mt(band)); rad and rad_(k, ME, (b[0], b[1] - .09, b[2] - .008), .042, 7, .02, hinten=True, nabe=None)
def zeigerschwert(k, H, L=.4, c=0xe2e4e6, g=ME, s=1., ang=.5):
    """Klinge wie ein Uhrzeiger, Parierstange ein halbes Zahnrad"""
    with k.at(H, 0, 1, ang), k.at((0, 0, 0), .75): plate(k, [(-.02 * s, .03), (.02 * s, .03), (.024 * s, L * .42), (.052 * s, L * .56), (.022 * s, L * .7), (0, L * 1.06), (-.022 * s, L * .7), (-.052 * s, L * .56), (-.024 * s, L * .42)], .016, c); kiste(k, g, (0, .018, 0), (.032, .024, .12), ohne=()); stange(k, HO2, (0, -.055, 0), (0, .03, 0), .013, 4); perle(k, g, (0, -.064, 0), .024)
def radschild(k, p, ry, r=.135, n=8, c=T, rand=ME, zeichen_=True):
    """Schild aus einem Zahnrad, das Feld in Spielerfarbe, darauf zwei Zeiger"""
    O = [(-math.sin((i + o) / n * TAU) * r * q, math.cos((i + o) / n * TAU) * r * q) for i in range(n) for o, q in ((-.25, 1.), (.25, 1.), (.32, .86), (.68, .86))][:]; O = [(-math.sin((i + o) / n * TAU) * r * q, math.cos((i + o) / n * TAU) * r * q) for i in range(n) for o, q in ((-.2, 1.12), (.2, 1.12), (.5, .9))]
    with k.at(p, ry):
        e = len(O); k.add([(x, y, 0) for x, y in O] + [(x, y, -.02) for x, y in O], [tuple(range(e)), tuple(range(e, 2 * e))[::-1]] + [(e + i, e + (i + 1) % e, (i + 1) % e, i) for i in range(e)], rand, jit=.03); rng(k, c, (0, 0, 0), r * .8, .016, 9); k.add([(x * .8, y * .8, -.021) for x, y in O[::3]], [tuple(range(n))[::-1]], c, mt(c))
        if zeichen_: k.add([(-.012, -.012, .018), (.012, -.012, .018), (0, r * .66, .018)], [(0, 1, 2)], ME2, jit=0); k.add([(-.012, .01, .019), (0, -.014, .019), (r * .5, r * .12, .019)], [(0, 1, 2)], ME2, jit=0); perle(k, ME2, (0, 0, .016), .02)
def uhrschild(k, p, ry, w=.1, h=.17):
    """Hoher Schild: Gehäusetür einer Standuhr mit Zifferblatt oben"""
    with k.at(p, ry): O = [(-w, -h), (w, -h), (w, h * .6), (w * .6, h), (-w * .6, h), (-w, h * .6)]; k.add([(x, y, 0) for x, y in O] + [(x * 1.12, y * 1.07, -.014) for x, y in O] , [tuple(range(6))] + [(6 + i, 6 + (i + 1) % 6, (i + 1) % 6, i) for i in range(6)], T, 't'); k.add([(x * 1.12, y * 1.07, -.016) for x, y in O], [tuple(range(6))[::-1]], ME); [k.beam(ME, (x0 * 1.03, y0 * 1.02, .0), (x1 * 1.03, y1 * 1.02, .0), .02, .02, 0) for (x0, y0), (x1, y1) in zip(O, O[1:] + O[:1])]; blatt(k, (0, h * .5, .004), w * .6, n=8, marken=0); stange(k, ME2, (0, h * .1, .01), (0, -h * .5, .01), .008, 3); disc(k, ME2, (0, -h * .55, .014), .03, 7)
def armbrust52(k, H, s=1.):
    """Armbrust mit Blattfeder und Zahnradspanner"""
    x, y, z = H; kiste(k, HO2, (x - .02, y - .012, z + .06), (.034, .044, .36), ohne=()); zz = z + .22; P = [(x - .17, y + .018, zz - .07), (x - .1, y + .02, zz - .012), (x + .06, y + .02, zz - .012), (x + .13, y + .018, zz - .07)]
    for a, b in zip(P, P[1:]): k.beam(ME2, a, b, .032, .014, 0)
    [stange(k, EM, p, (x - .02, y + .034, z + .05), .005, 3) for p in (P[0], P[-1])]; rad_(k, KU, (x + .008, y + .012, z + .0), .042, 7, .016, ry=PI / 2, nabe=None, hinten=True); stange(k, HO3, (x - .02, y + .042, z + .03), (x - .02, y + .042, z + .27), .009, 3); k.cone(ME2, (x - .02, y + .042, z + .26), .016, .05, 4, (PI / 2, 0, 0))
def dampfpfeife(k, H):                                                                            # Signal des Spähers: Dampfpfeife am Stiel
    x, y, z = H; stange(k, HO2, (x, y - .05, z), (x, y + .08, z + .01), .014, 4); rohr(k, ME, (x, y + .07, z + .01), .026, .11, 6, oben=True); rohr(k, KU, (x, y + .1, z + .01), .032, .02, 6, oben=True)
def oelstab(k, H):
    """Heilstab: Lampe mit Heilerlicht in einem Messingring"""
    x, y, z = stab_(k, H, .62, -.24, HO3, .013); n = 8; g = lambda r: [(x + math.sin(i / n * TAU) * r, y + .075 + math.cos(i / n * TAU) * r, z) for i in range(n)]; k.add(g(.092) + g(.07), [f for i in range(n) for a in [(i, (i + 1) % n, n + (i + 1) % n, n + i)] for f in (a, a[::-1])], ME2); licht(k, (x, y + .075, z), .052)
def oelkanne(k, H, s=1., c=ME):
    x, y, z = H; lat(k, [(.05 * s, -.085 * s), (.052 * s, -.03 * s), (.014 * s, 0), (.012 * s, .02 * s)], [c, c, ME3], 6, (x, y - .01, z + .01), cap=False); stange(k, ME3, (x, y - .02, z + .02), (x + .01, y + .045 * s, z + .11 * s), .009, 3, .5)
def zahn_zeichen(k, r=.085, c=ME2, n=7):                                                           # flaches Zahnrad als Wappen
    P = [(math.sin((i + o) / n * TAU) * r * q, math.cos((i + o) / n * TAU) * r * q, .004) for i in range(n) for o, q in ((-.26, .74), (-.2, 1), (.2, 1), (.26, .74))]; k.add(P, [tuple(range(len(P)))[::-1]], c, jit=0); disc(k, T, (0, 0, .006), r * .3, 6)
def fahne52(k, H):
    m = mast_(k, H, 1.24, -.27, HO2, .016, ME2); x, y, z = m; k.beam(ME, (x - .16, y - .07, z + .012), (x + .16, y - .07, z + .012), .02, .02, 0); tuch(k, x, y - .08, z, .3, .4, 'schwalbe', T, zahn_zeichen, ME); lat(k, [(.0, .01), (.04, .05), (0, .09)], ME2, 5, (x, y, z), cap=False)
def kugelbombe(k, H, r=.056):
    x, y, z = H; k.ball(EI2, (x, y - .05, z + .03), r, 1); rohr(k, ME, (x, y - .05 + r * .8, z + .03), r * .4, r * .4, 5, oben=True); stange(k, ME2, (x, y - .05, z + .03), (x + r * 1.5, y - .05, z + .03), .01, 3); k.add([(x + r * 1.35, y - .05 + a, z + .03 + b) for a, b in ((-.03, 0), (0, .02), (.03, 0), (0, -.02))], [(0, 1, 2, 3), (3, 2, 1, 0)], ME2); k.ball(0xffb04a, (x, y + r * .75 - .02, z + .035), .02, 0, .1, m='g')
# ---------- Ross ----------
def ross52(k, c=HO, c2=ME, mane=RO, decke_=T, panz=False, leicht=False, schl=True, lang=None):
    """Spielzeugpferd: Leib aus Holzdauben mit Messingreifen, Kolbenbeine, Glasaugen, Schlüssel an der Flanke"""
    for i, (x, z) in enumerate(((.075, .19), (-.075, .19), (.075, -.19), (-.075, -.19))):
        with k.part(f'leg{i}', (x, .36, z)): stange(k, c2, (0, .035, 0), (0, -.15, 0), .05, 5, .7); perle(k, ME2, (0, -.155, 0), .042); stange(k, EI, (0, -.15, 0), (0, -.325, 0), .023, 4, 1.1); rohr(k, HO2, (0, -.36, .004), .05, .055, 5, .72, oben=True)
    loft(k, c, [(0, .465, -.31, .055, .06), (0, .46, -.24, .115, .115), (0, .455, .0, .122, .12), (0, .46, .19, .112, .118), (0, .48, .29, .055, .065)], 7)
    for z, r in ((-.2, .123), (.14, .122)):
        n = 7; g = lambda q, zz: [(math.cos(i / n * TAU) * q, .458 + math.sin(i / n * TAU) * q, zz) for i in range(n)]; k.add(g(r + .003, z - .016) + g(r + .003, z + .016), [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], ME2)
    stange(k, c2, (0, .48, .19), (0, .71, .345), .078, 6, .66); perle(k, ME3, (0, .725, .35), .066); stange(k, c, (0, .745, .31), (0, .665, .5), .062, 6, .72, anfang=True); stange(k, c2, (0, .672, .49), (0, .66, .53), .05, 6, .9, ende=True); [rohr(k, ME2, (q * .035, .775, .32), .02, .06, 3, 1e-5) for q in (1, -1)]; [auge(k, (q * .048, .735, .385), .02, ME3, q * PI / 2, 6) for q in (1, -1)]
    two(k, [(0, .55, .15), (0, .68, .215), (0, .83, .3), (0, .82, .36), (0, .72, .3), (0, .58, .2)], [(0, 1, 2, 3, 4, 5)], mane, mt(mane)); schlauch(k, mane, [(0, .5, -.29), (0, .5, -.37), (0, .28, -.4)], [.02, .036, .012], 4)
    if decke_: decke(k, lang or [(-.17, .112, .588), (.12, .116, .588)], .4 if not lang else .33, decke_, ME)
    if panz: stange(k, ME, (0, .752, .315), (0, .682, .488), .07, 6, .72); k.cone(ME2, (0, .77, .4), .018, .1, 4, (.6, 0, 0)); stange(k, ME, (0, .52, .215), (0, .69, .33), .085, 6, .74)
    schl and schluessel(k, (-.115, .49, -.235), .8, ME2, .06, .5, PI / 2, loch=not leicht); return SY
# ---------- Tracht ----------
V52 = Volk(52, ME,
    bein={'*': bn(), 'worker': bn(HO, ME3, HO2), 'worker_1': bn(ME, EI, KU2), 'spear': bn(EM, SW, SW, 1., SW, True), 'spear_1': bn(EM, SW, SW, 1.04, SW, True), 'sword': bn(KU, EI, ME3, 1.08), 'sword_1': bn(ME, EI, KU2, 1.12), 'archer': bn(HO3, HO2, HO2, .95, ME2, True), 'archer_1': bn(HO, HO2, ME3, 1., ME2, True), 'xbow': bn(HO, HO2, HO2, 1., ME2, True), 'healer': bn(EM, ME, ME3), 'banner': bn(ME, EI, ME3, .95), 'gunner': bn(EI, EI2, EI2, 1.1), 'musk': bn(EM, SW, SW, .95, SW, True), 'skirm': bn(KU, EI, HO2, .95), 'gren': bn(EI2, EI, ME3, 1.12), 'keg': bn(HO, EI, HO2, 1.05)},
    arm={'*': a_(T, ME), 'worker': a_(ME, HO3), 'spear': a_(T, EM), 'spear_1': a_(T, EM, 1.05), 'sword': a_(KU, ME), 'sword_1': a_(ME, KU, 1.08), 'archer': a_(HO3, ME), 'xbow': a_(HO, ME2), 'gunner': a_(EI, ME, 1.05), 'musk': a_(T, EM), 'gren': a_(T, EI, 1.08), 'keg': a_(EI, ME, 1.05), 'healer': a_(EM, ME), 'knight': a_(ME, KU, 1.08), 'banner': a_(ME, KU), 'scout': a_(T, ME)},
    rumpf={'worker': lambda k: (tonne(k), k.add([(-.06, .17, .108), (.06, .17, .108), (.05, .25, .114), (-.05, .25, .114)], [(0, 1, 2, 3)], KU2)), 'worker_1': lambda k: (tonne(k, T, 1.05, KU), rad_(k, ME2, (0, .295, .11), .048, 7, .016, nabe=KU), dampfrohr(k, (.085, .37, -.07), .13, .02, KU2)), 'scout': lambda k: rock_(k, T, .96, 0),
           'spear': lambda k: (rock_(k, T, 1.03, 3, EM), schulterklappen(k)), 'spear_1': lambda k: (rock_(k, T, 1.1, 0, ME, ME2, ME), kreuzgurt(k, EM, 1.12), rad_(k, ME2, (0, .32, .1), .036, 6, .014, nabe=KU), schulterklappen(k)), 'sword': kessel, 'sword_1': lambda k: (glocke_(k, T, 1.03), nieten(k, .31, .114, 6), rad_(k, ME2, (0, .3, .1), .045, 7, .018, rx=-.15, nabe=KU)),
           'archer': lambda k: spieluhr(k), 'archer_1': lambda k: spieluhr(k, T, KU, True), 'xbow': lambda k: haus_(k), 'rider': lambda k: (tonne(k, T, .96, KU), ringel(k, .28, .121, .02, ME2)), 'rider_1': lambda k: glocke_(k, T, .92), 'knight': lambda k: (kessel(k, T, .98, uhr=False), schulter(k, ME, (.07, .052, .078))),
           'healer': kannenleib, 'banner': uhrleib, 'gunner': ofen, 'musk': lambda k: (rock_(k, T, 1., 0, EM, EM), kreuzgurt(k, EM, 1.03), schulterklappen(k)), 'skirm': lambda k: kugel_(k), 'gren': lambda k: (kugel_(k, T, .15, .272, EI2), strap(k, 1, ME2, .034, f=1.35)), 'drag': lambda k: (rock_(k, T, 1.02, 0, HO2, ME2, EI), rad_(k, ME2, (0, .31, .09), .042, 7, .016, nabe=KU), schulterklappen(k, EI)), 'keg': fassl},
    kopf={'worker': lambda k: (dose(k, ME), trichter(k)), 'worker_1': lambda k: (dose(k, KU, deckel=ME), haube_(k, T, .565, .05, .088, None), auge(k, (0, .6, .082), .022, ME2, pup=False, c=0xffe08a)), 'scout': laternenkopf, 'spear': lambda k: nussknacker(k), 'spear_1': lambda k: (nussknacker(k, T, .19, EM, True), lat(k, [(.012, .745), (.036, .78), (0, .84)], RO, 5, cap=False)),
          'sword': lambda k: (dose(k, KU, .08, .435, .12, ME, rund=.6), haube_(k, T, .545, .055, .086, ME2)), 'sword_1': lambda k: (dose(k, ME, .084, .435, .125, ME2), haube_(k, ME, .55, .07, .09, None), kamm_(k)), 'archer': lambda k: (dose(k, HO3, .076, .44, .12, HO), lat(k, [(.088, .55), (.03, .64), (0, .7)], [T, T], 8, ph=PI / 8), ringel(k, .546, .092, .018, ME2, sq=1.), perle(k, ME2, (0, .705, 0), .024)), 'archer_1': lambda k: (dose(k, KU, .078, .44, .12), tschako(k, T, .566, .075, ME2, SW, None), schalltrichter(k)),
          'xbow': dachkopf, 'rider': lambda k: (dose(k, ME, .08), haube_(k, KU, .56, .06, .09, None), flamme(k, .6, 1.25)), 'rider_1': lambda k: (dose(k, KU, .082, deckel=ME), haube_(k, ME, .555, .075, .092, None), kamm_(k, T, .62)), 'knight': lambda k: (topf(k), flamme(k, .625, 1.3)), 'healer': kannenkopf, 'banner': uhrkopf, 'gunner': rohrkopf, 'musk': lambda k: (dose(k, HO3, .078, .44, .12), [perle(k, 0xe88a78, (s * .05, .475, .062), .014) for s in (1, -1)], tschako(k, T, .566, .14)),
          'skirm': lambda k: (rohr(k, ME3, (0, .4, 0), .05, .04, 6), lat(k, [(.08, .435), (.088, .47), (.07, .54), (0, .575)], [ME, T, T], 8, ph=PI / 8), auge(k, (0, .492, .08), .036, ME2, n=8), stange(k, ME3, (.045, .54, 0), (.045, .64, 0), .011, 4), stange(k, ME, (.045, .64, -.02), (.045, .64, .05), .02, 5, ende=True, anfang=True)), 'gren': lambda k: (dose(k, EI2, .085, .435, .11, EI2, rund=.7, mund=False), lat(k, [(.034, .555), (.03, .59)], ME, 6, cap=ME3), schlauch(k, ROPE, [(0, .59, 0), (0, .635, -.01), (.03, .665, -.02)], [.013] * 3, 4), k.ball(0xffb04a, (.036, .675, -.022), .024, 0, .1, m='g')),
          'drag': lambda k: (dose(k, ME, .08, .44, .12, KU), krempe(k, .56, .135, EI2, T, .07, .085, n=8), auge(k, (.034, .515, .09), .03, ME2, .18)), 'keg': lambda k: (dose(k, EI, .08, .435, .115, EI2, rund=.8), haube_(k, HO, .55, .045, .086, None), ringel(k, .575, .082, .02, T, sq=1.))},
    ruecken={'*': lambda k: schluessel(k), 'worker': lambda k: schluessel(k, (0, .3, -.105)), 'worker_1': lambda k: schluessel(k, (0, .27, -.11)), 'sword': lambda k: schluessel(k, (0, .29, -.125), 1.15), 'sword_1': lambda k: schluessel(k, (0, .31, -.1), 1.2, KU), 'archer': lambda k: (schluessel(k, (-.03, .25, -.085)), koecher(k)), 'archer_1': lambda k: (schluessel(k, (-.03, .25, -.085), 1., KU), koecher(k, T)), 'xbow': lambda k: schluessel(k, (0, .28, -.078), loch=False), 'healer': lambda k: schluessel(k, (0, .28, -.13), loch=False), 'banner': lambda k: schluessel(k, (0, .275, -.062), 1.15), 'gunner': lambda k: schluessel(k, (0, .3, -.118), 1.1), 'skirm': lambda k: schluessel(k, (0, .28, -.135)), 'gren': lambda k: schluessel(k, (0, .28, -.142), 1.1), 'keg': lambda k: schluessel(k, (0, .29, -.13), 1.1), 'knight': lambda k: schluessel(k, (0, .3, -.12), 1.05, loch=False), 'rider': lambda k: schluessel(k, (0, .31, -.1)), 'rider_1': lambda k: schluessel(k, loch=False), 'scout': lambda k: schluessel(k, loch=False), 'drag': lambda k: schluessel(k, (0, .33, -.09))},
    schild={'*': lambda k, p, ry: radschild(k, p, ry), 'spear_1': lambda k, p, ry: uhrschild(k, p, ry), 'sword_1': lambda k, p, ry: radschild(k, p, ry, .152, 9, T, KU), 'rider': lambda k, p, ry: radschild(k, p, ry, .11, 7, T, ME, False), 'knight': lambda k, p, ry: radschild(k, p, ry, .13, 7, T, KU, False)},
    speer={'*': lambda k, H: zeigerspiess(k, H, .8), 'spear_1': lambda k, H: zeigerspiess(k, H, .9, 1.25, ME2, T), 'rider': lambda k, H: zeigerspiess(k, H, .95, 1., ME2, T), 'rider_1': lambda k, H: zeigerspiess(k, H, 1.05, 1.15, 0xe2e4e6, T)}, klinge={'*': lambda k, H: zeigerschwert(k, H, .38), 'sword_1': lambda k, H: zeigerschwert(k, H, .46, ME2, KU, 1.25)}, lanze=lambda k, H: zeigerspiess(k, H, 1.2, 1.2, 0xe2e4e6, T, KU2),
    bogen=dict(L=.28, wood=ME2, rec=True, tip=KU), armbrust=armbrust52, signal=dampfpfeife, stab=oelstab, linke={'healer': lambda k, H: oelkanne(k, H), '*': lambda k, H: None}, fahne=fahne52, bombe=kugelbombe,
    gewehr={'gunner': dict(L=.46, r=.03, stock=HO2, metal=KU), 'musk': dict(L=.7, r=.016, stock=HO, metal=ME, bay=True), 'skirm': dict(L=.74, r=.013, stock=HO2, metal=ME), 'drag': dict(L=.44, r=.018, stock=HO2, metal=ME)},
    fass=lambda k: (k.st.append(k.st[-1] @ Matrix.Diagonal((.74, .74, .74, 1))), cask(k, (0, 0, 0), 1, HO, HO2, ME), lat(k, [(.149, .13), (.149, .24)], T, 8, cap=False, m='t'), k.st.pop(), funke(k, LUNTE)),
    ross={'*': ross52, 'scout': lambda k: ross52(k, HO3, ME, T, T, leicht=True), 'rider': lambda k: ross52(k, HO, ME, RO, T), 'rider_1': lambda k: ross52(k, HO2, KU, T, T, True), 'knight': lambda k: ross52(k, HO2, ME, RO, T, True, True, True, [(-.25, .126, .592), (.19, .126, .592)]), 'drag': lambda k: ross52(k, KU, ME, EM, T)},
    sitz={'*': (EI, HO2), 'knight': (ME, KU2), 'rider_1': (ME, EI2), 'scout': (ME, HO2)})
def kamm_(k, c=T, y=.6): plume(k, y, c, mt(c), 1.05)
def schalltrichter(k): schlauch(k, ME, [(.05, .5, -.07), (.075, .56, -.1), (.1, .65, -.09), (.13, .72, -.05)], [.014, .018, .03, .075], 6)
def koecher(k, c=HO): rohr(k, c, (.06, .24, -.1), .034, .17, 6, 1.12, (-.1, 0, -.3), m=mt(c), oben=True); [kiste(k, RO, (.118 + i * .02, .4 + (i % 2) * .015, -.12 + (i % 2) * .02), (.014, .05, .014), (0, 0, -.3)) for i in range(3)]
def topf(k):
    """Ritter: Kesselhelm mit einem Sehschlitz aus zwei Gläsern"""
    rohr(k, ME3, (0, .4, 0), .045, .04, 5); lat(k, [(.082, .43), (.094, .46), (.09, .555), (.05, .62), (0, .63)], [KU, ME, ME, ME2], 8, ph=PI / 8); ringel(k, .54, .096, .022, KU, sq=1.); augen(k, .505, .086, .036, .024, KU2)
G52 = globals()
# ---------- späte Truppen: Gardist = Standuhr, Repetierschütze = Litfaßsäule mit Patronenband, Kürassier = Dampfross ----------
def standuhr(k, c=T, holz=HO2):
    kiste(k, c, (0, .15, 0), (.19, .25, .15), m=mt(c), ohne=(0, 1)); kiste(k, holz, (0, .135, 0), (.22, .04, .18), ohne=()); kiste(k, holz, (0, .385, 0), (.21, .026, .17), ohne=()); k.add([(-.045, .185, .0765), (.045, .185, .0765), (.045, .35, .0765), (-.045, .35, .0765)], [(0, 1, 2, 3)], SW, jit=0); stange(k, ME2, (0, .35, .083), (0, .24, .083), .006, 3); disc(k, ME2, (0, .23, .087), .028, 8); [stange(k, ME, (q * .1, .17, .08), (q * .1, .385, .08), .013, 4) for q in (1, -1)]
def spaet52(rolle, **f):
    from eigen import Neu
    return U(bau(figur(Neu(V52, f.pop('von', None), **f), rolle)))
SPAET = {'u_guard_f52': lambda: spaet52('musk', rumpf=lambda k: (glocke_(k, T, .98), kreuzgurt(k, EM, 1.2), rad_(k, ME2, (0, .315, .108), .034, 6, .014, nabe=KU), schulterklappen(k)), kopf=lambda k: (dose(k, KU, .078, .435, .115), tschako(k, EI2, .562, .17, ME2, SW, T, .092)), bein=bn(EM, SW, SW, 1.05, ME2, True), arm=a_(T, ME2, 1.04), ruecken=lambda k: schluessel(k, (0, .28, -.1), 1.15), gewehr=dict(L=.7, r=.016, stock=HO2, metal=EI, bay=True)),
         'u_rep_f52': lambda: spaet52('skirm', rumpf=lambda k: (tonne(k, T, 1., ME), strap(k, -1, HO2, .044, f=1.24, o=.004), [kiste(k, ME2, (x, y, .108), (.016, .032, .014), (0, 0, -.75)) for x, y in ((.05, .345), (.015, .3), (-.02, .257))]), kopf=lambda k: (dose(k, ME, .08, .44, .12, KU), krempe(k, .565, .13, KU, T, .05, .082, n=8)), bein=bn(ME, EI, HO2), arm=a_(T, KU), gewehr={}, flinte=repeater, ruecken=lambda k: schluessel(k, (0, .3, -.105))),
         'u_cuir_f52': lambda: spaet52('knight', rumpf=lambda k: (rock_(k, T, 1.04, 0, HO2, ME2), lat(k, [(.104, .235), (.118, .3), (.114, .37), (.06, .418)], [EI, tint(EI, 1.25), tint(EI, 1.35)], 8, ph=PI / 8, s=(1, 1, .86), cap=False), schulter(k, tint(EI, 1.3), (.066, .048, .074)), rad_(k, ME2, (0, .315, .103), .04, 7, .014, nabe=KU)), kopf=lambda k: (dose(k, KU, .08, .44, .115, ME), haube_(k, tint(EI, 1.3), .55, .08, .092, None), SP.schweif(k, T, .61)), schild=lambda *a: None, lanze=lambda k, H: zeigerschwert(k, H, .56, 0xe6e8ea, ME, 1.1, .35), arm=a_(tint(EI, 1.2), ME, 1.05), sitz=(EI, EI2), ross=lambda k: ross52(k, KU2, EI, T, T, True), ruecken=lambda k: schluessel(k, (0, .31, -.1), 1.05))}
import spaet as SP
from mathutils import Vector
# ====================================================================== eigene Einheit: Koloss
def kern(k):
    """Nur im Nahmodell: k.box lässt bei gefasten Kästen die Schräge an der Unterkante offen, bei der geneigten Faust sieht man das von hinten. Hier kommt genau diese Schräge dazu"""
    if type(k).box.__module__ != 'fein': return
    for c, p, d in [(ME, (0, -.13, 0), (.25, .24, .22)), (KU, (-.14, -.1, .05), (.06, .1, .17))] + [(ME2, (-.094 + i * .063, -.15, .1), (.056, .13, .075)) for i in range(4)]:
        b = min(d) * .22; w, t = d[0] / 2, d[2] / 2; V = [(x + p[0], y + p[1], z + p[2]) for sx, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1)) for x, y, z in ((sx * (w - b), 0, sz * (t - b)), (sx * w, b, sz * (t - b)), (sx * (w - b), b, sz * t))]; F = []
        for a in range(4): n = (a + 1) % 4; q = 2 if a % 2 == 0 else 1; F += [(a * 3, n * 3, n * 3 + q, a * 3 + q), (a * 3, a * 3 + q, a * 3 + 3 - q)]
        def aussen(f):
            A, B, C = (Vector(V[i]) for i in f[:3]); return f if (B - A).cross(C - A).dot(A - Vector((p[0], p[1] + d[1] / 2, p[2]))) > 0 else f[::-1]
        k.add(V, [aussen(f) for f in F], c, jit=0)
def koloss(k):
    """u_f52: Riese aus Messing, 2,1 hoch. Runder Kesselleib mit offenem Räderwerk in der Brust, Schärpe in Spielerfarbe, übergroße Faust rechts, Aufziehschlüssel im Rücken, zwei Schlote auf den Schultern"""
    n = 10
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * .2, .78, 0)):
            k.ball(ME2, (0, 0, 0), .13, 0); stange(k, ME, (0, .02, 0), (0, -.36, 0), .125, 7, .82); k.ball(KU, (0, -.36, .015), .13, 1); stange(k, EI, (0, -.36, 0), (0, -.62, 0), .07, 6, 1.1); lat(k, [(.13, -.68), (.15, -.63), (.1, -.42)], [KU2, KU], 7, cap=False); kiste(k, ME3, (0, -.78, .06), (.27, .1, .42), ohne=()); kiste(k, ME, (0, -.68, .03), (.21, .07, .28)); [kiste(k, EI2, (q * .085, -.775, .285), (.07, .07, .06)) for q in (1, -1)]
    lat(k, [(.2, .74), (.3, .82), (.29, .92)], [EI, ME3], n, ph=PI / n, s=(1, 1, .84), cap=False)                                        # Becken
    lat(k, [(.29, .9), (.37, .99), (.42, 1.15), (.43, 1.36), (.37, 1.53), (.2, 1.63), (0, 1.66)], [KU, ME, ME, ME, ME2, ME2], n, ph=PI / n, s=(1, 1, .8)); lat(k, [(.315, .885), (.33, .93)], ME2, n, ph=PI / n, s=(1, 1, .82), cap=False)
    # Brust: dunkler Ausschnitt mit Messingrahmen, darin drei Zahnräder
    m = 12; Z = .342; g = lambda r, z: [(math.sin(i / m * TAU) * r, 1.29 + math.cos(i / m * TAU) * r, z) for i in range(m)]; k.add(g(.255, Z - .06) + g(.235, Z + .025) + g(.2, Z + .025) + g(.195, Z - .01), [(j * m + i, j * m + m + i, j * m + m + (i + 1) % m, j * m + (i + 1) % m) for j in range(3) for i in range(m)], ME2); k.add(g(.198, Z - .008), [tuple(range(m))[::-1]], 0x3a2a22, jit=0)
    rad_(k, ME, (-.06, 1.34, Z + .012), .115, 9, .03, nabe=KU); rad_(k, KU, (.085, 1.235, Z + .014), .085, 8, .03, nabe=ME2); rad_(k, ME2, (-.075, 1.175, Z + .012), .058, 7, .03, nabe=KU2)
    # Schärpe von der rechten Schulter zur linken Hüfte, vorn und hinten, und Gurt
    PR = [(.9, .29), (.99, .37), (1.15, .42), (1.36, .43), (1.53, .37), (1.63, .2)]; rr = lambda y: next((r0 + (r1 - r0) * (y - y0) / (y1 - y0) for (y0, r0), (y1, r1) in zip(PR, PR[1:]) if y <= y1), .2) + .026
    for q in (1, -1):
        N = 13; e = lambda t, o: (lambda a, y: (math.sin(a) * rr(y), y, q * math.cos(a) * rr(y) * .8))(.98 - 2.1 * t / N, 1.58 - .64 * t / N + o)
        for t in range(N):
            m0 = 1.58 - .64 * (t + .5) / N; x0 = e(t + .5, 0)[0]
            if q > 0 and math.hypot(x0, m0 - 1.29) < .222: continue
            [fq(k, [e(t, a), e(t + 1, a), e(t + 1, b), e(t, b)], (x0, 0, q * .5), T, 't', jit=.02) for a, b in ((-.07, 0), (0, .07))]
    lat(k, [(.33, .84), (.345, .92)], T, n, ph=PI / n, s=(1, 1, .84), cap=False, m='t'); [two(k, [(x - .09, .86, .29), (x + .09, .86, .29), (x + .07, .56, .33), (x, .5, .335), (x - .07, .56, .33)], [(0, 1, 2, 3, 4)], T, 't') for x in (0,)]; two(k, [(-.1, .86, -.285), (.1, .86, -.285), (.08, .56, -.33), (-.08, .56, -.33)], [(0, 1, 2, 3)], T, 't'); rad_(k, ME2, (0, .88, .31), .075, 8, .03, nabe=KU)
    # Kopf: runder Kessel, große Glasaugen, Kiefer mit Rost, Helmkamm in Spielerfarbe
    rohr(k, EI, (0, 1.6, .02), .14, .09, 8); lat(k, [(.13, 1.655), (.185, 1.69), (.2, 1.79), (.17, 1.91), (.09, 1.975), (0, 1.99)], [KU, ME, ME, ME2, ME2], 9, (0, 0, .03), PI / 9); lat(k, [(.207, 1.865), (.19, 1.9)], KU, 9, (0, 0, .03), PI / 9, cap=False)
    [auge(k, (q * .08, 1.81, .205), .056, KU2, q * .3, 8) for q in (1, -1)]; k.add([(-.08, 1.68, .218), (.08, 1.68, .218), (.075, 1.735, .222), (-.075, 1.735, .222)], [(0, 1, 2, 3)], GLUT, 'g', jit=0); [kiste(k, KU2, (x, 1.675, .222), (.014, .066, .014)) for x in (-.08, -.027, .027, .08)]
    with k.at((0, 1.95, .03), 0, 1.75): plume(k, 0, T, 't', 1.)
    for q in (1, -1): dampfrohr(k, (q * .25, 1.52, -.17), .34, .055, KU2)
    [perle(k, KU, (math.sin(a) * .4, 1.44, math.cos(a) * .4 * .815), .026) for i in range(10) for a in [(i + .5) / 10 * TAU + .3142] if not (math.cos(a) > .93 or math.cos(a) < -.5 and math.sin(a) > 0)]
    schluessel(k, (0, 1.27, -.33), 3.1, ME2, .085, .4); rohr(k, KU, (0, 1.27, -.32), .1, .06, 8, .8, (-PI / 2, 0, 0), oben=True); k.mark('smoke', (.25, 1.86, -.17))
    [k.ball(KU, (q * .47, 1.49, 0), (.125, .115, .145), 1, 0, (0, 0, 0)) for q in (1, -1)]
    with k.part('armR', (.5, 1.46, 0)):
        stange(k, ME, (0, .02, 0), (.045, -.3, .03), .1, 7, .95); k.ball(ME2, (.045, -.31, .03), .128, 1); stange(k, KU, (.045, -.31, .03), (.03, -.5, .15), .1, 7, 1.35); lat(k, [(.15, 0), (.155, .05)], T, 7, (.032, -.47, .13), 0, True, 't', rx=.0)
        with k.at((.03, -.62, .23), 0, 1.3, .55): kern(k); kiste(k, ME, (0, -.13, 0), (.25, .24, .22), ohne=()); [kiste(k, ME2, (-.094 + i * .063, -.15, .1), (.056, .13, .075), ohne=()) for i in range(4)]; kiste(k, KU, (-.14, -.1, .05), (.06, .1, .17), ohne=()); [perle(k, KU2, (-.094 + i * .063, .055, .112), .022) for i in range(4)]
    with k.part('armL', (-.5, 1.46, 0)):
        stange(k, ME, (0, .02, 0), (-.04, -.29, .02), .09, 7, .95); k.ball(ME2, (-.04, -.3, .02), .115, 1); stange(k, KU, (-.04, -.3, .02), (-.02, -.54, .13), .08, 7, 1.1); lat(k, [(.1, 0), (.1, .045)], T, 7, (-.025, -.47, .1), 0, True, 't'); k.ball(ME, (-.018, -.6, .155), (.085, .085, .09), 0, 0, (0, 0, 0))
        [stange(k, ME2, (-.018 + x, -.63, .18), (-.018 + x * 1.3, -.7, .21), .026, 4, .7, ende=True) for x in (-.05, 0, .05)]
def p_schrott(k):
    """Häufchen aus Zahnrädern, Feder und Blech"""
    k.cull = False
    rad_(k, ME, (-.1, .04, .07), .15, 9, .035, rx=-1.42, ry=.3); rad_(k, KU, (.12, .07, -.05), .12, 8, .032, rx=-1.12, ry=-.35, nabe=ME2); rad_(k, ME2, (-.02, .11, -.06), .085, 7, .028, rx=-1.2, ry=.5, nabe=KU2); rad_(k, EI, (.05, .06, .09), .06, 6, .025, rx=-1.3, ry=.2, nabe=None)
    N = 12; schlauch(k, ME3, [(.02 + .27 * i / N - .0, .1 + math.sin(i * 1.35) * .045, .17 + math.cos(i * 1.35) * .045 - i * .006) for i in range(N + 1)], [.012] * (N + 1), 3, 'v')
    for p, d, r, c in (((-.18, .02, -.12), (.17, .012, .13), (.3, .5, .15), KU), ((.2, .015, .13), (.12, .012, .1), (-.2, 1.1, -.2), ME), ((-.02, .0, -.2), (.2, .012, .12), (-.35, -.3, .0), T), ((-.25, .0, .1), (.09, .05, .06), (0, .7, 0), HO)): k.box(c, p, d, r, b=0, m=mt(c))
    [perle(k, c, p, .02) for p, c in (((-.05, .02, .25), ME2), ((.24, .02, .0), KU), ((-.27, .02, -.05), EI2))]; auge(k, (.07, .125, -.0), .032, ME3, .3, rx=-.8)
ALL = {n: U(bau(figur(V52, r))) for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f52{'_1' if r.endswith('_1') else ''}"]} | {n: f() for n, f in SPAET.items()} | {'u_f52': U(koloss), 'p_schrott': U(p_schrott)}
