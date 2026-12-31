# Trachten des Volkes 36 Araber (Abbasiden), siehe tracht.py: lange übereinandergeschlagene Röcke mit breiter Schärpe und Zierbinden am Oberarm, gewickelte Turbane mit losem Ende,
# Kopftuch mit Kordel, Spitzhelm mit Kettenschutz bis auf die Schultern, Ketten- und Schuppenpanzer, runde Rohrschilde mit Stern, gerade und gebogene Säbel, Wimpelspeere.
# Dazu die eigene Einheit u_f36 (Mamluk: Kamelreiter mit Wurfsäbel) und das Geschoss p_sabel (Gruppe v36).
from tracht import *
from neuvolk import spaete, sparsam
from schlank import ringe_s as ringe
import spaet as SP
H36, HA36 = 0xb8825a, 0x1d1411
WE, KR, SW, TK, TK2, KOB, ROT, GE, GO, LED, HO = 0xf6f1e6, 0xe4d3b0, 0x2e2826, 0x2fa89c, 0x1b7f7b, 0x235066, 0xa63f33, 0xe2a93c, 0xd9b04a, 0x5e3b26, 0x74452a
STA, STA2, KET, SCH = 0xd3d8dd, 0xa9b0b8, 0x7d858e, 0xd8bd78
# ---------- Rumpf ----------
def rock36(k, c=T, borte=GE, w=1., gurt=WE, lang=True, unter=None):
    """Übereinandergeschlagener Rock: schräge Borte vorn, breite Schärpe mit Knoten, Saumstreifen"""
    u = unter or c; torso(k, c, mt(c), u, mt(u), gurt, w, lang); y0, r = (.05, .15) if lang else (.115, .128)
    two(k, [(-.05, .418, .062 * w), (-.02, .422, .066 * w), (.052, .24, .083 * w), (.02, .236, .088 * w)], [(0, 1, 2, 3)], borte, mt(borte)); two(k, [(.03, .22, .096 * w), (.052, .22, .088 * w), (.075, y0 + .01, r * .77 * w), (.045, y0 + .01, r * .835 * w)], [(0, 1, 2, 3)], borte, mt(borte))
    lat(k, [(r * w * 1.006, y0 - .002), (r * w * .985, y0 + .026)], borte, 8, s=(1, 1, .82), cap=False); lat(k, [(.104 * w, .222), (.107 * w, .262)], gurt, 8, s=(1, 1, .8), cap=False, m=mt(gurt)); two(k, [(-.05, .24, .088 * w), (-.025, .24, .09 * w), (-.02, .12, .112 * w), (-.055, .125, .108 * w)], [(0, 1, 2, 3)], gurt, mt(gurt))
def kette36(k, w=1.04, c=KET, c2=STA2, saum=True): ringe(k, c, c2, 3, w); saum and lappen(k, c, 7, w, .07, .003, .225)
def schuppen36(k, w=1.05, c=GO, c2=STA): ringe(k, c, c2, 3, w); lappen(k, c2, 7, w, .085, .004, .225)
def umhang36(k, c=WE, l=.27, w=.12): cape(k, c, mt(c), l, w, flare=1.5)
def scheide(k, c=SW):
    """Säbelscheide links an der Hüfte"""
    k.rod(c, (-.125, .235, .03), (-.135, .06, -.13), .014, 4); k.rod(GO, (-.133, .085, -.105), (-.136, .05, -.14), .017, 4)
# ---------- Kopf ----------
def kopf36(k, bart_=True): head(k, H36, HA36, HA36 if bart_ else None, hairs=True)
def turban36(k, c=WE, c2=None, ende=True, hoch=0., spitze=None, bart_=True):
    """Gewickelter Turban, loses Ende im Nacken; spitze = Farbe der Kappe, die oben herausschaut"""
    kopf36(k, bart_); c2 = c2 or c; h = hoch; lat(k, [(.095, .528), (.124, .558), (.128, .592 + h * .4), (.104, .635 + h), (.05, .66 + h)], [c, c2, c, c], 8, (0, 0, -.006), cap=spitze or c, m=None)
    spitze and lat(k, [(.052, .655 + h), (.036, .7 + h), (0, .735 + h)], spitze, 6, (0, 0, -.006), m=mt(spitze))
    if ende: two(k, [(.02, .56, -.12), (.07, .56, -.11), (.09, .41, -.135), (.035, .4, -.145)], [(0, 1, 2, 3)], c2, mt(c2))
    R = [(-.055, .56, .124), (-.01, .592 + h * .4, .128), (.045, .636 + h, .104)]; two(k, [(x + q, y, math.sqrt(r * r - (x + q) ** 2) + .005) for x, y, r in R for q in (-.02, .02)], [(0, 1, 3, 2), (2, 3, 5, 4)], tint(c, .86) if c != T else WE)
def kufija(k, c=WE, kordel=SW, bart_=True):
    """Kopftuch mit doppelter Kordel, fällt bis auf die Schultern"""
    kopf36(k, bart_); glocke(k, [(.098, .55), (.1, .6), (.068, .64), (0, .652)], c, 8); nackentuch(k, c, .59, .2, .1, .145, .04, 6, .75); lat(k, [(.104, .578), (.108, .602)], kordel, 8, (0, 0, -.004), cap=False, m=mt(kordel))
def spitzhelm(k, c=STA, band=T, ring=GO, h=.8, feder_=None, dicht=.62, wickel=True):
    """Hoher Spitzhelm mit Nasenschutz, Kettenschutz bis auf die Schultern, umwickelt mit einer Binde"""
    kopf36(k); lat(k, [(.102, .535), (.101, .58), (.078, .655), (.03, h - .06), (0, h)], [c, c, tint(c, .9), c], 8, (0, 0, -.004), PI / 8); k.box(ring, (0, .51, .094), (.02, .075, .014), b=0); nackentuch(k, KET, .555, .175, .1, .14, .03, 6, dicht)
    if wickel: lat(k, [(.105, .545), (.124, .566), (.108, .594)], band, 8, (0, 0, -.004), PI / 8, cap=False, m=mt(band))
    else: lat(k, [(.105, .54), (.105, .565)], ring, 8, (0, 0, -.004), PI / 8, cap=False)
    feder_ and busch(k, (0, h - .035, -.004), .12, .034, feder_)
def schleier36(k, c=WE, band=T): head(k, H36, HA36, None, hairs=True); glocke(k, [(.098, .55), (.1, .6), (.07, .642), (0, .655)], c, 8, m=mt(c)); nackentuch(k, c, .59, .25, .1, .15, .045, 6, .72); lat(k, [(.102, .585), (.104, .605)], band, 8, (0, 0, -.004), cap=False, m=mt(band))
def brandhaube(k, c=0xd9d0bc, band=T):
    """Haube aus getränktem Filz, nur ein Sehschlitz bleibt frei"""
    glocke(k, [(.1, .43), (.108, .5), (.104, .58), (.07, .64), (0, .665)], c, 8, m=mt(c)); lat(k, [(.15, .355), (.1, .44)], c, 8, s=(1, 1, .86), cap=False, m=mt(c)); lat(k, [(.111, .578), (.108, .6)], band, 8, (0, 0, -.004), PI / 8, cap=False, m=mt(band)); k.box(H36, (0, .518, .096), (.11, .034, .012), b=0); [k.box(0x22160f, (q * .03, .523, .102), (.022, .02, .01), b=0) for q in (1, -1)]
# ---------- Schilde und Waffen ----------
def stern36(k, p, ry, r, c=WE, z=.012):
    with k.at(p, ry): [zeichen(k, [(math.sin(a + e) * r, math.cos(a + e) * r) for a in (0, -PI / 2, -PI, -3 * PI / 2)], c, z + .001 * i) for i, e in enumerate((0, PI / 4))]
def rohrschild(k, p, ry, r=.135, c=T, c2=None, rand=GO): rund(k, p, ry, r, (c, c2 or c), rand, None, 10, .012); stern36(k, p, ry, r * .55, WE, .016); k.st.append(k.st[-1] @ Matrix.Translation(p) @ Matrix.Rotation(ry, 4, 'Y')); k.cone(rand, (0, 0, .018), r * .2, .026, 6, (PI / 2, 0, 0)); k.st.pop()
def saebel(k, H, L=.36, ang=.5): swordw(k, H, L, .034, STA, GO, ang, True)
def saif(k, H, L=.36, ang=.5): swordw(k, H, L, .036, STA, GO, ang)
def speer36(k, H, L=1.0, s=1., wimpel=None):
    """Rohrspeer mit schlanker Spitze, Quaste und Wimpel"""
    b, a = schaft(k, H, L, -.26, SCH, .0125); klinge_(k, b, a, [(-.011, -.03), (.011, -.03), (.03 * s, .06 * s), (0, .22 * s), (-.03 * s, .06 * s)], STA, .013); k.cyl(T, (b[0], b[1] - .07, b[2] - .007), .022, .05, 5, 1.25, m='t')
    wimpel and two(k, [(b[0], b[1] - .08, b[2] - .01), (b[0], b[1] - .2, b[2] - .02), (b[0] - .01, b[1] - .17, b[2] - .24), (b[0] - .005, b[1] - .13, b[2] - .14), (b[0] - .01, b[1] - .07, b[2] - .25)], [(0, 1, 2, 3), (0, 3, 4)], wimpel, mt(wimpel))
def fahne36(k, H):
    """Langes Banner mit zwei Zungen, dunkler Saum, großer achtzackiger Stern"""
    x, y, z = mast_(k, H, 1.2, c=HO, knauf=GO); y -= .05; F = lambda u: z - .03 * math.sin(u * 7); q = lambda u, v: (x - u, y - v, F(u)); P = lambda a, b, c, m: two(k, a, [tuple(range(len(a)))], c, m)
    P([q(0, 0), q(.2, 0), q(.2, .42), q(0, .42)], 0, T, 't'); P([q(.2, 0), q(.4, .01), q(.4, .41), q(.2, .42)], 0, T, 't'); P([q(.4, .01), q(.66, .06), q(.5, .2), q(.4, .21)], 0, T, 't'); P([q(.4, .21), q(.5, .22), q(.66, .36), q(.4, .41)], 0, T, 't'); P([q(0, -.012), q(.4, -.004), q(.4, .03), q(0, .03)], 0, SW, 'v'); P([q(0, .39), q(.4, .385), q(.4, .425), q(0, .435)], 0, SW, 'v')
    for e in (0, PI): stern36(k, (x - .2, y - .21, F(.2)), e, .115, WE, .012); stern36(k, (x - .2, y - .21, F(.2)), e, .06, GO, .016)
def horn36(k, H): k.tube(GO, [(H[0], H[1], H[2] - .05), (H[0], H[1] + .06, H[2] + .1), (H[0], H[1] + .15, H[2] + .24)], [.011, .014, .04], 6); two(k, [(H[0], H[1] + .03, H[2] + .04), (H[0], H[1] + .1, H[2] + .17), (H[0], H[1] - .04, H[2] + .17), (H[0], H[1] - .1, H[2] + .05)], [(0, 1, 2, 3)], T, 't')
def stab36(k, H): x, y, z = stab_(k, H, .64, c=HO); [k.box(GO, (x, y - .005, z), (.1, .014, .014), (0, r, 0), b=0) for r in (0, PI / 2)]; licht(k, (x, y + .052, z), .05); k.cyl(T, (x, y - .09, z), .021, .05, 5, m='t')
def glaskolben(k, H): lat(k, [(.02, -.06), (.05, -.02), (.016, .03), (.022, .055)], [TK, 0x8ae0d8, TK], 6, (H[0], H[1], H[2] + .04), cap=GO)
def brandtopf(k, H, s=1.): lat(k, [(.02 * s, -.08), (.058 * s, -.025), (.05 * s, .02), (.026 * s, .035), (.03 * s, .055)], [0x9a4f30, T, 0x9a4f30, GE], 7, (H[0], H[1], H[2] + .05), cap=0x2a1c18); k.ball(0xffb04a, (H[0], H[1] + .07 * s, H[2] + .05), (.022, .036, .022), 0, m='g')
def bogen36(k, n=4):
    """Köcher an der rechten Hüfte und Bogenfutteral"""
    k.box(LED, (.118, .09, -.04), (.04, .2, .08), (.4, 0, 0), b=0); k.box(T, (.123, .22, -.09), (.046, .04, .09), (.4, 0, 0), b=0, m='t'); [k.box(WE, (.118, .27, -.125 + i * .02), (.012, .055, .012), (.4, 0, 0), b=0) for i in range(n)]
# ---------- Reittiere ----------
def decke36(k, saum=GE):
    """Lange Schabracke, hinten breiter und höher als LANG, damit das Hinterteil nicht durchsticht"""
    k.st.append(k.st[-1] @ Matrix.Diagonal((1, 1.05, 1, 1))); decke(k, [(-.33, .115), (-.24, .142), (-.04, .135), (.18, .136), (.305, .1)], .2, T, saum, WE); k.st.pop()
def ross36(k, c=0xe9e2d4, mane=0x6a5a4c, lang=False, **kw):
    """Araber: kurzer Kopf, hoch getragener Schweif, Quasten am Brustriemen"""
    pferd(k, c, mane, dick=.98, **kw); decke36(k) if lang else decke(k, SATTEL, .32, T, GE, ROT); zaum(k, ROT, GO); gurt(k, LED, T, 3); return SY
bn = lambda c, s=LED, w=1.04, wd=None: lambda k: hose(k, c, s, w, wd)
zi = lambda *f: lambda k, s, E, H: [g(k, s, E, H) for g in f]
AR = lambda c, b=GE, w=1., st=None: a_(c, None, w, zi(oberarm(b, 1.02, .3, .55), stulpe(st)) if st else oberarm(b, 1.02, .3, .55))
V36 = Volk(36, H36,
    bein={'*': bn(WE), 'worker': bn(KR), 'worker_1': bn(WE), 'scout': bn(KR), 'spear': bn(KR), 'spear_1': bn(WE, SW, 1.05), 'sword': bn(TK2), 'sword_1': bn(KOB, SW, 1.06, KET), 'archer': bn(KR), 'archer_1': bn(ROT, LED, 1.04), 'xbow': bn(KOB), 'gunner': bn(KR), 'musk': bn(TK2, LED, 1.05), 'skirm': bn(KR), 'gren': bn(SW, LED, 1.05), 'keg': bn(KR)},
    arm={'*': AR(T), 'worker': a_(KR), 'worker_1': AR(WE, T), 'scout': AR(WE, T), 'spear': a_(WE, zier=stulpe(T)), 'spear_1': AR(T, GE, 1.02, LED), 'sword': AR(T, WE), 'sword_1': a_(KET, None, 1.04, stulpe(GO, 1.08)), 'archer': AR(WE, T, 1., LED), 'archer_1': AR(T, GE, 1., LED), 'xbow': a_(TK2), 'healer': a_(WE), 'banner': a_(T, zier=oberarm(GE)), 'knight': a_(KET, None, 1.04, stulpe(STA, 1.1)), 'rider': AR(WE, T), 'rider_1': AR(KOB, GE, 1.02, STA), 'gunner': a_(WE, zier=stulpe(LED)), 'musk': AR(T, GE, 1.02, WE), 'skirm': a_(KR, zier=stulpe(T)), 'gren': a_(KOB, None, 1.05, stulpe(LED, 1.1)), 'keg': a_(KR, None, 1.05), 'drag': AR(T, WE)},
    rumpf={'*': lambda k: rock36(k), 'worker': lambda k: rock36(k, T, KR, 1., KR, False), 'worker_1': lambda k: (rock36(k, WE, T, 1.02, T, True), schuerze(k, T, .11, .15, .075, .128)), 'scout': lambda k: rock36(k, T, WE, .99, LED), 'spear': lambda k: rock36(k, T, WE, 1., ROT), 'spear_1': lambda k: (rock36(k, T, GE, 1.03, ROT), kette36(k, 1.05, saum=False)), 'sword': lambda k: (rock36(k, T, GE, 1.02, KOB), scheide(k)), 'sword_1': lambda k: (rock36(k, T, GE, 1.04, SW), schuppen36(k, 1.06), schulter(k, GO)),
           'archer': lambda k: rock36(k, T, WE, .99, LED, False), 'archer_1': lambda k: (rock36(k, T, GE, 1.02, ROT), lappen(k, STA2, 6, 1.03, .06, .0, .3)), 'xbow': lambda k: rock36(k, T, TK2, 1., LED, False), 'healer': lambda k: rock36(k, WE, T, 1.04, T), 'banner': lambda k: (rock36(k, T, GE, 1.04, WE), kragen(k, GO, .13, .365, .445, 8)), 'knight': lambda k: (rock36(k, T, GE, 1.04, SW, False), schuppen36(k, 1.07, STA, STA2)), 'rider': lambda k: (rock36(k, T, WE, 1., ROT, False), scheide(k)), 'rider_1': lambda k: (rock36(k, T, GE, 1.03, ROT, False), kette36(k, 1.05)),
           'gunner': lambda k: (rock36(k, T, WE, 1.03, LED, False), strap(k, 1, LED, .03), tasche(k, LED, -1)), 'musk': lambda k: (rock36(k, T, WE, 1.03, GE), strap(k, 1, LED, .026), tasche(k, LED, -1)), 'skirm': lambda k: (rock36(k, T, KR, 1., KR, False), strap(k, 1, LED, .026)), 'gren': lambda k: (rock36(k, T, SW, 1.05, LED, False), schuerze(k, LED, .13, .18, .1, .12)), 'drag': lambda k: (rock36(k, T, WE, 1.02, KOB, False), strap(k, 1, WE, .028)), 'keg': lambda k: (rock36(k, T, KR, 1.05, LED, False), schuerze(k, LED, .13, .16, .1, .12))},
    kopf={'*': lambda k: turban36(k), 'worker': lambda k: kufija(k, KR), 'worker_1': lambda k: schleier36(k, T, WE), 'scout': lambda k: kufija(k, WE, T), 'spear': lambda k: turban36(k, WE, T), 'spear_1': lambda k: spitzhelm(k, STA2, T, GO, .76), 'sword': lambda k: turban36(k, WE, KOB, spitze=T), 'sword_1': lambda k: spitzhelm(k, STA, WE, GO, .82, T), 'archer': lambda k: turban36(k, T, WE), 'archer_1': lambda k: turban36(k, WE, T, True, .02, ROT), 'xbow': lambda k: turban36(k, TK2, None, False), 'healer': lambda k: turban36(k, WE, None, True, .02), 'banner': lambda k: turban36(k, SW, None, True, .025, GO), 'knight': lambda k: spitzhelm(k, STA, T, GO, .86), 'rider': lambda k: kufija(k, WE, SW), 'rider_1': lambda k: spitzhelm(k, STA2, WE, GO, .78),
          'gunner': lambda k: turban36(k, KR, ROT), 'musk': lambda k: turban36(k, WE, T, True, .02, ROT), 'skirm': lambda k: kufija(k, KR, ROT), 'gren': lambda k: turban36(k, ROT, None, False), 'drag': lambda k: turban36(k, WE, KOB, True, .0, T), 'keg': lambda k: kufija(k, WE, LED)},
    ruecken={'*': lambda k: None, 'worker': lambda k: ruecklast(k, SCH, (.15, .14, .06), .25), 'archer': lambda k: quiver(k, 3), 'archer_1': lambda k: bogen36(k, 4), 'xbow': lambda k: k.box(LED, (.115, .12, -.05), (.035, .14, .07), b=0), 'sword_1': lambda k: umhang36(k, SW, .28), 'banner': lambda k: umhang36(k, WE, .3), 'knight': lambda k: umhang36(k, T, .26, .13), 'rider': lambda k: umhang36(k, T, .24), 'spear_1': lambda k: umhang36(k, T, .24), 'scout': lambda k: umhang36(k, T, .22), 'healer': lambda k: umhang36(k, T, .26, .11), 'skirm': lambda k: ruecklast(k, ROT, (.16, .07, .06), .3)},
    schild={'*': lambda k, p, ry: rohrschild(k, p, ry, .12), 'spear': lambda k, p, ry: rohrschild(k, p, -.35, .135, T, WE, SCH), 'spear_1': lambda k, p, ry: rohrschild(k, p, -.35, .15), 'sword': lambda k, p, ry: rohrschild(k, p, -.35, .135, T, KOB), 'sword_1': lambda k, p, ry: rohrschild(k, p, -.35, .15, T, None, GO), 'knight': lambda k, p, ry: rohrschild(k, p, ry, .13)},
    speer={'*': speer36, 'spear_1': lambda k, H: speer36(k, H, 1.1, 1.15, WE), 'rider': lambda k, H: speer36(k, H, 1.1, 1.05), 'rider_1': lambda k, H: speer36(k, H, 1.2, 1.1, T)}, klinge={'*': saif, 'sword_1': lambda k, H: saebel(k, H, .42)}, lanze=lambda k, H: speer36(k, H, 1.3, 1.25, T),
    bogen=dict(L=.29, wood=0x7a3424, rec=True, tip=GO), armbrust=xbow, signal=horn36, stab=stab36, linke={'healer': glaskolben, '*': lambda k, H: None}, fahne=fahne36, bombe=brandtopf,
    gewehr={'gunner': dict(L=.52, r=.02, lunte=True, stock=HO, metal=0xa8803c), 'musk': dict(L=.76, r=.0145, lunte=True, stock=0x5a3420), 'skirm': dict(L=.86, r=.012, stock=HO), 'drag': dict(L=.44, r=.016, stock=0x5a3420)},
    fass=lambda k: (lat(k, [(.05, 0), (.125, .07), (.12, .15), (.05, .22), (.07, .245)], [0x9a4f30, T, 0x9a4f30, GE], 9, cap=0x2a1c18), funke(k, LUNTE)),
    ross={'*': ross36, 'scout': lambda k: ross36(k, 0xb07a4c, 0x2a1d16), 'rider': lambda k: ross36(k, 0x7a4a30, 0x1f1512), 'rider_1': lambda k: ross36(k, 0x40302a, 0x1c1512, sock=0xeee4d0), 'knight': lambda k: (ross36(k, 0xece6da, 0x8a7a6a, True), rossstirn(k, STA2))[0], 'drag': lambda k: ross36(k, 0x9a6238, 0x2a1d16)},
    sitz={'*': (WE, LED), 'scout': (KR, LED), 'rider': (KR, LED), 'rider_1': (T, SW), 'knight': (KET, STA2), 'drag': (KOB, LED)})
G36 = globals()
# ====================================================================== eigene Einheit: Mamluk (Kamelreiter, wirft Säbel; Haltung wie u_camel)
def wurfsaebel(k, L=.5):
    """Wurfsäbel liegend, Spitze nach +z, Mitte im Ursprung"""
    z0, z1 = -L * .27, L * .5; P = [(-.017, z0), (.017, z0), (.034, z0 + L * .3), (.024, z0 + L * .52), (-.032, z1), (-.02, z0 + L * .55), (-.004, z0 + L * .3)]; n = len(P); V = [(x, y, z) for y in (.007, -.007) for x, z in P]
    k.add(V, [tuple(reversed(range(n))), tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], 0xe2e7ec, jit=.01); k.box(GO, (0, -.012, z0 - .004), (.1, .024, .02), b=0); k.rod(T, (0, 0, z0), (0, 0, -L * .47), .013, 5, m='t'); k.ball(GO, (0, 0, -L * .48), .02, 0)
def p_sabel(k): k.cull = False; wurfsaebel(k)      # sonst entfernt kit.py die Unterseite (Bodenflächen), die man im Flug sieht
def kamelross(k):
    """Rennkamel mit langer Decke, Satteltaschen, Quasten und zwei Wurfsäbeln in Scheiden"""
    h = kamel(k, 0xd3a970); decke(k, [(-.25, .108), (-.05, .118), (.17, .112)], .34, T, GE, WE); [k.box(c, (q * .16, .42, -.2), (.045, .13, .13), b=0) for q, c in ((1, ROT), (-1, KOB))]; k.box(ROT, (0, .715, -.03), (.18, .035, .2), b=0); k.cyl(GO, (0, .71, .09), .016, .1, 5); k.cyl(GO, (0, .71, -.13), .016, .08, 5)
    for i, x in enumerate((.15, .165)): k.rod(SW, (x, .62 - i * .04, .16), (x + .01, .47 - i * .04, -.1), .014, 4); k.rod(GO, (x, .625 - i * .04, .17), (x - .002, .655 - i * .04, .22), .012, 4)
    two(k, [(-.056, .845, .5), (.056, .845, .5), (.05, .78, .56), (-.05, .78, .56)], [(0, 1, 2, 3)], T, 't'); two(k, [(-.057, .62, .41), (.057, .62, .41), (.06, .58, .4), (-.06, .58, .4)], [(0, 1, 2, 3)], ROT); [k.cone(T, (q * .05, .59, .43), .02, -.08, 4, m='t') for q in (1, 0, -1)]; return h
from eigen import Neu
def u_f36(k): sparsam(figur(Neu(V36, {'*': 'knight'}, ross=kamelross, rumpf=lambda k: (rock36(k, T, GE, 1.04, ROT, False), kette36(k, 1.06), schulter(k, STA2, (.055, .038, .062))), kopf=lambda k: spitzhelm(k, STA, T, GO, .86, None), arm=a_(KET, None, 1.03, zi(oberarm(GO, 1.03, .3, .5), stulpe(LED, 1.1))), speer=lambda k, H: saebel(k, H, .46, .35), schild=lambda k, p, ry: rohrschild(k, p, ry, .12), ruecken=lambda k: umhang36(k, T, .24, .12), sitz=(WE, SW)), 'rider'), G36)(k)
def g36(k): turban36(k, WE, T, True, .035, T); SP.schildchen(k, GO, .62, .035, .05, .135); SP.feder3(k, (WE, T, WE), .16, .7, -.02, 3, .05)
ALL = {n: U(sparsam(figur(V36, r), G36)) for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f36{'_1' if r.endswith('_1') else ''}"]} | {'u_f36': U(u_f36), 'p_sabel': U(p_sabel)} | spaete(V36, g36, STA, WE, G36)
