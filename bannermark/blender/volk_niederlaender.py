# Trachten für Volk 42 Niederländer (Republik der Vereinigten Niederlande, 16./17. Jahrhundert) aus dem Baukasten tracht.py, dazu die eigene Einheit Musketier im Drill (u_f42) und die Truppen der späten Zeit.
# Breitkrempige Filzhüte mit Straußenfedern, weiße Fallkragen, Wams und Schöße in Spielerfarbe, orange Schärpe der Staatischen Armee, weite Kniehosen mit weißen Strümpfen, Holzschuhe, Morion und Birnhelm.
from volk_preussen import *
import volk_preussen as M31
from volk_preussen import adler_, G31
H42, HA42 = 0xf0c6a4, 0xa8743a
WE, CR, SW, GO, STA, STA2, SWA, SWA2, LE, EI, BRN, OR, HOZ, FI, FI2 = 0xf8f5ec, 0xe9ddc2, 0x28252b, 0xe0b340, 0xb9c1c8, 0x858e97, 0x3d4149, 0x2c2f36, 0x7a4e2e, 0x9a6c42, 0x64452f, 0xe27a24, 0xdcb070, 0x2e2a30, 0x5a4636      # OR Schärpe, HOZ Holzschuh, FI Filz
# ---------- Kopf ----------
def kopf42(k, c=HA42, b=None, lang=False): kopf31(k, c, b); lang and [k.ball(c, (s * .078, .455, -.03), (.03, .06, .045), 0, 0, (0, 0, 0)) for s in (1, -1)]
def hut42(k, c=FI, band=T, F=(), r=.17, h=.095, haar=HA42, b=None, lang=True, n=10):
    """Breitkrempiger Filzhut mit hohem Kopf, Band und Straußenfedern"""
    kopf42(k, haar, b, lang)
    with k.at((0, .565, -.004), 0, 1, -.05, .07): lat(k, [(r, .012), (.09, 0)], c, n); k.add([(math.sin(i / n * TAU) * r, .009, math.cos(i / n * TAU) * r) for i in range(n)], [tuple(range(n))[::-1]], tint(c, .72), jit=0); lat(k, [(.091, 0), (.089, .032), (.074, h), (0, h * 1.04)], [band, c, c], 8, m=None)
    F and federn(k, F, .6, .075, .19)
def muetze42(k, c=T, rand=WE, haar=HA42, b=None): kopf42(k, haar, b); glocke(k, [(.1, .54), (.103, .572), (.088, .625), (.03, .655), (0, .66)], [rand, c, c], 8, cap=False)
def morion42(k, c=STA, kamm_=T, F=None, rand=GO): morion(k, c, kamm_, F, rand)
def birnhelm(k, c=STA, band=T):
    """Cabasset: hoher birnenförmiger Helm mit schmaler Krempe"""
    kopf42(k, HA42, .05); krempe(k, .555, .142, c, band, .03, .097, c, 9, -.008); glocke(k, [(.096, .575), (.082, .65), (.03, .71), (0, .715)], c, 8, cap=False)
def sturmhelm42(k, c=STA, F=(T,), visier=True, band=T):
    """Geschlossener Reiterhelm: Glocke mit Kamm, Schirm, Wangenklappen, geschobener Nackenschutz"""
    kopf42(k, HA42, .05); glocke(k, [(.104, .53), (.106, .59), (.08, .65), (0, .672)], [band, c, c], 8, cap=False); k.box(c, (0, .66, -.01), (.016, .045, .17), b=0); two(k, [(-.08, .56, .075), (.08, .56, .075), (.055, .55, .14), (-.055, .55, .14)], [(0, 1, 2, 3)], c); [two(k, [(s * .1, .555, .045), (s * .1, .55, -.04), (s * .084, .45, -.005), (s * .07, .445, .05)], [(0, 1, 2, 3)], tint(c, .88)) for s in (1, -1)]; two(k, [(-.08, .545, -.075), (.08, .545, -.075), (.075, .46, -.145), (-.075, .46, -.145)], [(0, 1, 2, 3)], tint(c, .85)); visier and [k.rod(c, (x, .55, .118), (x * .8, .47, .092), .006, 3) for x in (-.03, .03)]; F and federn(k, F, .65, .03 if len(F) == 1 else .06, .17)
# ---------- Rumpf ----------
def kragen42(k, r=.128, y=.366): lat(k, [(r, y + .008), (r * .95, y + .036), (.07, .456)], WE, 8, s=(1, 1, .84), cap=False)
def muehlstein(k, r=.128): lat(k, [(.06, .418), (r, .428), (r, .452), (.06, .462)], [CR, WE, WE], 11, cap=False, s=(1, 1, .95))
def schoesse(k, c=T, w=1.03, lang=.1, saum=None): lat(k, [(.148 * w, lang), (.13 * w, .17), (.1 * w, .24)], c, 8, s=(1, 1, .86), cap=False, m=mt(c)); saum and lat(k, [(.1505 * w, lang - .002), (.1455 * w, lang + .02)], saum, 8, s=(1, 1, .86), cap=False, m=mt(saum))
def knoepfe(k, w=1., c=GO): k.add([(-.007, .262, .0885 * w), (.007, .262, .0885 * w), (.007, .372, .082 * w), (-.007, .372, .082 * w)], [(0, 1, 2, 3)], c, mt(c), jit=0)
def schlitzaermel(c2=WE, w=1.): return lambda k, s, E, H: (lambda q: k.add([(q.x * .5 + x, q.y * .5 + y, q.z * .5 + z) for x, y, z in ((s * .045 * w, -.034, -.011), (s * .045 * w, -.034, .011), (s * .046 * w, .03, .012), (s * .046 * w, .03, -.012))], [(0, 1, 2, 3), (3, 2, 1, 0)], c2, mt(c2), jit=0))(V3(E))
def schaerpe(k, c=OR, s=1, w=1.03, b=.046, o=.004):
    """Schärpe quer über die Brust, an der Hüfte geknotet, mit hängendem Ende"""
    strap(k, s, c, b, .405, .235, o, f=w, m=mt(c)); k.ball(c, (-s * .108 * w, .225, .03), (.028, .024, .028), 0, 0, (0, 0, 0), m=mt(c)); two(k, [(-s * .118 * w, .225, .045), (-s * .122 * w, .22, .0), (-s * .165 * w, .105, .0), (-s * .158 * w, .1, .055)], [(0, 1, 2, 3)], c, mt(c))
def doublet(k, c=T, w=1.03, lang=.1, gurt=LE, kn=GO, krag=True, saum=None): wams(k, c, None, c, w, gurt); schoesse(k, c, w, lang, saum); kn and knoepfe(k, w, kn); krag and kragen42(k)
def bandelier(k, s=-1, w=1.03, n=4, c=LE, fl=EI):
    """Bandelier mit den hölzernen Pulverflaschen, unten der Kugelbeutel"""
    strap(k, s, c, .022, .405, .235, .012, f=w); [k.box(fl, (s * (.062 - .115 * t) * w, .372 - .118 * t, (.088 + .012 * t) * w), (.02, .042, .02), (0, 0, s * .15), b=0) for t in [(i + .5) / n for i in range(n)]]; k.ball(LE, (-s * .115 * w, .2, .02), (.032, .034, .032), 0, 0, (0, 0, 0))
def rapier(k, s=-1): k.rod(SW, (s * .15, .06, -.13), (s * .12, .24, .02), .012, 4); k.box(GO, (s * .119, .243, .024), (.055, .014, .04), b=0); k.rod(SW, (s * .119, .245, .026), (s * .112, .295, .062), .01, 4)
def pfeil_(k, y=0., z=0., s=1., c=GO):
    """Pfeilbündel, klein: drei gespreizte Pfeile mit Band"""
    for a in (-.42, 0, .42): S, C_ = math.sin(a), math.cos(a); q = lambda u, v: ((u * C_ + v * S) * s, y + (v * C_ - u * S) * s, z); k.add([q(-.09, -.8), q(.09, -.8), q(.2, .55), q(0, 1.05), q(-.2, .55)], [(0, 1, 2, 3, 4)], c, mt(c), jit=0)
    k.add([(x * s, y + v * s, z + .002) for x, v in ((-.32, -.22), (.32, -.22), (.32, .02), (-.32, .02))], [(0, 1, 2, 3)], WE, jit=0)
# ---------- Waffen und Gerät ----------
def pike42(k, H, L=1.75, low=-.26, lean=.14, s=1.): b, a = schaft(k, H, L, low, EI, .0125, lean); klinge_(k, b, a, [(-.011, -.03), (.011, -.03), (.024 * s, .03), (0, .13 * s), (-.024 * s, .03)], KL, .013); k.cyl(T, (b[0], b[1] - .09, b[2] - .09 * lean), .022, .06, 5, .7, m='t')
def helmbarte42(k, H, L=.98, s=1.15): halbarte(k, H, L, s, -.24, .12)
def stossdegen(k, H, L=.4): swordw(k, H, L, .026, KL, GO, .5)
def rondache(k, p, ry, r=.125, C=(T, WE), rand=STA): rund(k, p, ry, r, C, rand, GO, 10, .028, 1.12)
def fernrohr(k, H): a, b = V3((H[0] - .01, H[1] + .0, H[2] - .05)), V3((H[0] + .03, H[1] + .07, H[2] + .17)); q = lambda t: tuple(a.lerp(b, t)); k.rod(GO, q(0), q(.5), .018, 6); k.rod(LE, q(.45), q(.98), .024, 6); k.rod(GO, q(.95), q(1.04), .028, 6)
def arztstab(k, H): x, y, z = stab_(k, H, .62, c=EI); licht(k, (x, y + .05, z)); k.cyl(GO, (x, y + .0, z), .035, .02, 6); k.cyl(T, (x, y - .07, z), .021, .045, 5, m='t')
def buch42(k, H): k.box(LE, (H[0], H[1] - .03, H[2] + .03), (.085, .11, .035), b=0); k.box(CR, (H[0], H[1] - .03, H[2] + .032), (.075, .095, .04), b=0)
def fahne42(k, H, h=.46, w=.5):
    """Fähnlein der Kompanie: Spielerfarbe mit weißem Mittelstreifen, goldenes Pfeilbündel im Schild"""
    x, y, z = mast_(k, H, 1.26, c=WE, knauf=GO); y -= .05; f = lambda u: -.035 * math.sin(u * 6); U = (0, .25, w)
    for a, b, c in ((0, .36, T), (.36, .64, WE), (.64, 1, T)): V = [(x + u, y - q * h, z + f(u)) for u in U for q in (a, b)]; two(k, V, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(2)], c, mt(c))
    for e in (1, -1):
        with k.at((x + w / 2, y - h / 2, z + f(w / 2) + e * .012), 0 if e > 0 else PI): k.add([(a * .1, b * .13, 0) for a, b in ((-1, 1), (-1, -.4), (0, -1), (1, -.4), (1, 1))], [(0, 1, 2, 3, 4)], T, 't', jit=0); pfeil_(k, .01, .004, .085)
def gabelmuskete(k, p, gabel=True, **kw):
    """Schwere Luntenmuskete; der Gabelstock stützt den Lauf"""
    musket(k, p, **kw)
    if gabel: x, y, z = p; zz = z + kw.get('L', .8) * .52; yy = y + .03; k.rod(EI, (x, yy, zz), (x + .015, yy - .3, zz + .06), .011, 4); k.add([(x + e * .008 + a, yy + b, zz) for e in (1,) for a, b in ((-.03, .045), (-.02, .045), (0, .01), (.02, .045), (.03, .045), (0, -.015))], [(0, 1, 2, 5)[::-1], (5, 2, 3, 4)[::-1], (0, 1, 2, 5), (5, 2, 3, 4)], STA2, jit=0)
def torfkiepe(k): lat(k, [(.06, .17), (.095, .3), (.1, .37)], EI, 7, (0, 0, -.15), cap=0x4a3626); [k.box(c, (x, .395, -.15 + z), (.05, .05, .11), (0, a, 0), b=0) for x, z, a, c in ((-.045, .0, .2, 0x4a3527), (.03, .01, -.15, 0x5a4230))]
def tulpenkiepe(k):
    lat(k, [(.06, .17), (.095, .3), (.1, .36)], EI, 7, (0, 0, -.15), cap=0x5f8f4a)
    for x, z, c in ((-.055, .03, 0xe0372f), (.05, .035, 0xf4c22c), (0, -.02, T), (-.045, -.055, 0xf4c22c), (.05, -.05, 0xe0372f)): k.rod(0x5f8f4a, (x, .36, -.15 + z), (x * 1.3, .45, -.15 + z * 1.3), .008, 3); k.cone(c, (x * 1.3, .52, -.15 + z * 1.3), .032, -.08, 4, m=mt(c))
# ---------- Pferd ----------
def decke42(k, saum=WE):
    """Schabracke in Spielerfarbe, über der Kruppe höher und breiter, damit das Hinterteil nicht durchsticht; hinten auf jeder Seite ein Pfeilbündel"""
    k.st.append(k.st[-1] @ Matrix.Diagonal((1, 1.055, 1, 1))); decke(k, [(-.335, .118), (-.24, .145), (-.1, .138), (.0, .13), (.18, .137), (.305, .102)], .215, T, saum, None); k.st.pop()
    for s in (1, -1):
        with k.at((s * .182, .335, -.2), s * PI / 2): pfeil_(k, 0, .004, .06)
def ross42_(k, c=0x6a4630, mane=0x1f1712, lang=False, **kw): pferd(k, c, mane, maehne='kurz', dick=1.05, **kw); decke42(k) if lang else decke(k, [(-.24, .135), (-.08, .115), (.12, .122)], .3, T, WE, None); zaum(k, LE, GO); return SY
PL = lambda c=T, st=WE, w=1.2, sch=SW: bn(c, sch, w, st)                  # weite Kniehose, Strümpfe
V42 = Volk(42, H42,
    bein={'*': PL(CR), 'worker': bn(BRN, HOZ, 1.12, WE), 'worker_1': bn(0x54606e, HOZ, 1.12, WE), 'scout': bn(CR), 'spear': PL(BRN, CR, 1.12, LE), 'spear_1': PL(T, WE, 1.18), 'sword': PL(CR, 0x54606e, 1.15), 'sword_1': PL(T, WE, 1.2), 'archer': PL(0x54606e, CR, 1.1, LE), 'archer_1': PL(T, CR, 1.12, LE), 'xbow': PL(BRN, WE, 1.12), 'healer': bn(SW), 'banner': PL(T, WE, 1.22), 'gunner': PL(BRN, CR, 1.12), 'musk': PL(CR, WE, 1.18), 'skirm': PL(0x5a6a44, CR, 1.1, LE), 'gren': PL(BRN, WE, 1.18), 'keg': PL(0x54606e, LE, 1.1)},
    arm={'*': a_(T, zier=schlitzaermel()), 'worker': a_(WE), 'worker_1': a_(T, zier=stulpe(WE)), 'scout': a_(T, zier=stulpe(LE, 1.1)), 'spear': a_(T, zier=stulpe(CR)), 'spear_1': a_(T, None, 1.02, stulpe(WE, 1.08)), 'sword': a_(T, zier=stulpe(WE)), 'sword_1': a_(T, None, 1.05, beide(schlitzaermel(WE, 1.05), stulpe(WE, 1.1))), 'archer': a_(T, zier=stulpe(LE)), 'archer_1': a_(T, zier=stulpe(WE)), 'xbow': a_(T, zier=stulpe(STA2)), 'healer': a_(SW, zier=stulpe(WE, 1.1)), 'banner': a_(T, None, 1.04, beide(schlitzaermel(OR, 1.04), stulpe(WE, 1.12))), 'knight': a_(STA, None, 1.03, stulpe(LE, 1.12)), 'rider': a_(T, zier=stulpe(LE, 1.08)), 'rider_1': a_(T, None, 1.03, stulpe(LE, 1.15)),
         'gunner': a_(T, zier=stulpe(CR)), 'musk': a_(T, None, 1.02, stulpe(WE, 1.1)), 'skirm': a_(T, zier=stulpe(LE)), 'gren': a_(T, None, 1.05, stulpe(LE, 1.15)), 'keg': a_(WE, None, 1.05), 'drag': a_(T, zier=stulpe(LE, 1.15))},
    rumpf={'*': lambda k: doublet(k), 'worker': lambda k: (wams(k, T, None, BRN, 1., LE), schuerze(k, CR, .12, .15, .1, .115), ausschnitt(k)), 'worker_1': lambda k: (wams(k, T, None, T, 1.02), schuerze(k, WE, .13, .17, .1, .118), kragen42(k, .115, .378)), 'scout': lambda k: (doublet(k, T, .99, .12, LE), strap(k, -1, OR, .034, m='v')),
           'spear': lambda k: (kittel(k, T, 1.01, LE, None), strap(k, -1, LE, .024)), 'spear_1': lambda k: (doublet(k, T, 1.03, .09, LE, None, False), harnisch(k, STA, 1.05, False, False, None), kragen42(k, .12, .378)), 'sword': lambda k: (doublet(k, T, 1.02, .09, LE, WE), rapier(k, 1)), 'sword_1': lambda k: (doublet(k, T, 1.06, .08), schaerpe(k, OR, 1, 1.06), rapier(k)),
           'archer': lambda k: (kittel(k, T, .99, LE, None), strap(k, -1, LE, .022)), 'archer_1': lambda k: (doublet(k, T, 1.01, .08, LE, WE), strap(k, -1, SW, .022, o=.006)), 'xbow': lambda k: (doublet(k, T, 1.02, .09, LE, None), koecher27(k, 2)), 'healer': lambda k: (kittel(k, T, 1.05, SW, None), muehlstein(k), two(k, [(-.026, .4, .078), (.026, .4, .078), (.05, .06, .13), (-.05, .06, .13)], [(0, 1, 2, 3)], SW)), 'banner': lambda k: (doublet(k, T, 1.05, .08), schaerpe(k, OR, 1, 1.05, .056), rapier(k)),
           'knight': lambda k: (schoesse(k, T, 1.08, .1, WE), wams(k, T, None, T, 1.04, LE), harnisch(k, STA, 1.09, False, True, None), schaerpe(k, OR, 1, 1.05, .05, .024)), 'rider': lambda k: (doublet(k, T, 1., .12, LE, None), strap(k, -1, LE, .024)), 'rider_1': lambda k: (doublet(k, T, 1.03, .12, LE, None, False), harnisch(k, STA2, 1.05, False, False, None), kragen42(k, .12, .378), schaerpe(k, OR, 1, 1.03, .046, .02)),
           'gunner': lambda k: (doublet(k, T, 1.01, .09, LE, None), bandelier(k, -1, 1.01, 3)), 'musk': lambda k: (doublet(k, T, 1.03, .085), bandelier(k)), 'skirm': lambda k: (doublet(k, T, 1., .1, LE, None), strap(k, 1, LE, .024, o=.006), k.ball(0xb98a5a, (-.115, .16, .03), (.028, .06, .028), 0)), 'gren': lambda k: (doublet(k, T, 1.05, .09, LE), strap(k, 1, LE, .036, o=.006, f=1.05), tasche(k, LE, -1)), 'drag': lambda k: (doublet(k, T, 1.02, .12, LE, None), schaerpe(k, OR, 1, 1.02, .04)), 'keg': lambda k: (wams(k, T, None, T, 1.05, LE), schuerze(k, LE, .13, .2, .1, .13), kragen42(k, .115, .378))},
    kopf={'*': lambda k: hut42(k), 'worker': lambda k: muetze42(k, 0xb5503a, WE), 'worker_1': lambda k: hut42(k, 0xcaa862, T, (), .165, .07), 'scout': lambda k: hut42(k, FI2, T, (WE,), .155), 'spear': lambda k: kesselhut31(k, STA2, T), 'spear_1': lambda k: morion42(k, STA, T, None, GO), 'sword': lambda k: birnhelm(k, STA), 'sword_1': lambda k: hut42(k, FI, GO, (T, WE), .17, .09, HA42, .05), 'archer': lambda k: muetze42(k, T, CR, 0x7a5230), 'archer_1': lambda k: hut42(k, 0x5a6a44, T, (WE,), .145, .075), 'xbow': lambda k: birnhelm(k, STA2, WE), 'healer': lambda k: (kopf42(k, GRAU, .06), glocke(k, [(.1, .553), (.102, .58), (.07, .615), (0, .62)], SW, 8, cap=False)), 'banner': lambda k: hut42(k, FI, OR, (T, WE, T), .175, .1, HA42, .045),
          'knight': lambda k: sturmhelm42(k, STA, (T, WE)), 'rider': lambda k: sturmhelm42(k, STA2, None, False), 'rider_1': lambda k: hut42(k, FI, WE, (T,), .16, .09, 0x6a4228, .045), 'gunner': lambda k: birnhelm(k, 0x6f767e, T), 'musk': lambda k: hut42(k, FI, T, (WE,), .17, .09), 'skirm': lambda k: hut42(k, 0x5a4636, 0x8fae58, (0x8fae58,), .15, .075, 0x6a4228), 'gren': lambda k: (muetze42(k, T, SW, 0x6a4228, .04), k.ball(OR, (0, .675, 0), .026, 0)), 'drag': lambda k: hut42(k, FI2, WE, (T,), .16, .08), 'keg': lambda k: kesselhut31(k, 0x6f767e, T, .165)},
    ruecken={'*': lambda k: None, 'worker': torfkiepe, 'worker_1': tulpenkiepe, 'archer': lambda k: pfeile28(k, 3), 'archer_1': lambda k: pfeile28(k, 4), 'knight': lambda k: cape(k, T, 't', .26, .13, flare=1.5), 'gren': lambda k: ruecklast(k, LE, (.13, .12, .06), .25), 'skirm': lambda k: ruecklast(k, BRN, (.13, .1, .05), .27), 'musk': lambda k: None},
    schild={'*': lambda k, p, ry: rondache(k, p, ry), 'spear': lambda k, p, ry: tartsche42(k, p, -.35), 'sword': lambda k, p, ry: rondache(k, p, -.3, .125), 'knight': lambda k, p, ry: None, 'rider': lambda k, p, ry: None, 'rider_1': lambda k, p, ry: None},
    speer={'*': lambda k, H: spearw(k, H, 1.12, -.24, KL, .012, EI, 1.05), 'spear_1': lambda k, H: pike42(k, H, 1.5), 'rider': lambda k, H: ulanenlanze(k, H, 1.2), 'rider_1': lambda k, H: pallasch(k, H, .48)}, klinge={'*': stossdegen, 'sword_1': helmbarte42}, lanze=lambda k, H: spearw(k, H, 1.25, -.3, KL, .015, T, 1.2),
    bogen=dict(L=.31, wood=EI, tip=T, rec=False), armbrust=armbrust27, signal=fernrohr, stab=arztstab, linke={'healer': buch42, '*': lambda k, H: None}, fahne=fahne42, bombe=bombe27, flinte=None,
    gewehr={'gunner': dict(L=.56, r=.02, lunte=True, stock=EI, metal=STA2), 'musk': dict(L=.8, r=.017, stock=BRN, lunte=True), 'skirm': dict(L=.68, r=.016, stock=EI), 'drag': dict(L=.42, r=.017, stock=BRN, metal=STA2)},
    fass=lambda k: (lat(k, [(.06, 0), (.12, .03), (.128, .12), (.12, .2), (.07, .24)], [EI, T, EI, EI], 9, cap=0x2a1c18), funke(k, LUNTE)),
    ross={'*': ross42_, 'scout': lambda k: ross42_(k, 0xb98a56, 0x3a2a1e), 'rider': lambda k: ross42_(k, 0x7a4e30), 'rider_1': lambda k: ross42_(k, 0x2f2826, 0x17120f, sock=0xeee4d0), 'knight': lambda k: ross42_(k, 0x5a5a60, 0x26242a, True), 'drag': lambda k: ross42_(k, 0x9a6238)},
    sitz={'*': (WE, SW), 'scout': (CR, LE), 'knight': (STA, LE), 'rider_1': (T, LE), 'rider': (CR, LE), 'drag': (CR, LE)})
def tartsche42(k, p, ry, s=1.05):
    """Setzschild der Stadtwache: hohes Rechteck in Spielerfarbe mit weißem Balken und Pfeilbündel"""
    form(k, p, ry, [(x * s, y * s) for x, y in ((-.095, .14), (-.095, -.12), (0, -.15), (.095, -.12), (.095, .14), (0, .16))], T, WE, 1.1, .025)
    with k.at(p, ry): pfeil_(k, .0, .034, .07 * s)
G42 = globals()
# ====================================================================== eigene Einheit: Musketier im Drill (Gegenmarsch)
from eigen import Neu, NIX
def u_f42(k):
    sparsam(figur(Neu(V42, {'*': 'musk'}, rumpf=lambda k: (doublet(k, T, 1.07, .075, LE, GO, False, WE), schaerpe(k, OR, 1, 1.07, .054), bandelier(k, -1, 1.09, 5, LE, WE), kragen42(k, .138, .362), rapier(k)),
        kopf=lambda k: (hut42(k, FI, GO, (T, WE, T), .19, .105, HA42, .05, True, 12), schnauz(k, HA42)), arm=a_(T, LE, 1.07, beide(schlitzaermel(WE, 1.07), stulpe(WE, 1.2))), bein=PL(T, WE, 1.28), ruecken=NIX, gewehr=dict(L=.88, r=.018, stock=BRN, lunte=True, metal=STA2), flinte=gabelmuskete), 'musk'), [G42, G31])(k)
def g42(k): hut42(k, FI, GO, (T, WE, T), .165, .1, HA42, .04)            # Leibgarde: Federhut mit goldenem Band
def eine42(r): return sparsam(zwei(V42, r, 'speer' if r == 'spear_1' else 'klinge', .0 if r == 'spear_1' else .02), [G42, G31]) if r in ('spear_1', 'sword_1') else sparsam(figur(V42, r), [G42, G31])
ALL = {n: U(eine42(r)) for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f42{'_1' if r.endswith('_1') else ''}"]} | {'u_f42': U(u_f42)} | spaete(V42, g42, STA, WE, [G42, G31])
