# Trachten des Volkes 37 Inder (Mogulreich), siehe tracht.py: Jama (weit schwingender Rock mit seitlicher Bindung und langer Schärpe), flache, nach hinten gewölbte Turbane mit Reiherfeder,
# Kugelhelm mit zwei Federhülsen und Kettenschutz, Vierspiegelpanzer (Char-Aina), kleiner Rundschild mit vier Buckeln (Dhal), Tulwar mit Scheibenknauf, Luntengewehr mit langem Lauf.
# Dazu die eigene Einheit u_f37 (Kriegselefant mit Mahut und zwei Schützen in der Haudah) und das Geschoss p_rakete (Gruppe v37).
from tracht import *
from neuvolk import spaete, sparsam
from schlank import ringe_s as ringe, kiste, perle, schlauch, stange
import spaet as SP
import south as S
H37, HA37 = 0x9a6840, 0x17100d
WE, KR, SAF, ROT, PIN, GRU, IND, GO, LED, HO = 0xf7f1e4, 0xe6d3ac, 0xf09a2c, 0xa8332c, 0xc9467a, 0x2f8a66, 0x37458a, 0xe2ae3c, 0x5c3823, 0x7a4627
STA, STA2, KET, DUN = 0xd2d8de, 0xa7afb7, 0x79828b, 0x2b2422
# ---------- Rumpf ----------
def jama37(k, c=T, borte=GO, w=1., patka=SAF, lang=True, unter=None):
    """Jama: Rock mit Falten und breiter Saumborte, Bindung unter dem Arm, Schärpe mit zwei langen Enden"""
    u = unter or c; nah = torso.__name__ not in ('torso', 'torso_s'); torso(k, c, mt(c), u, mt(u), patka, w, lang, **(dict(trim=borte) if nah else {})); y0, r = (.05, .15) if lang else (.115, .128)
    nah or lat(k, [(r * w * 1.008, y0 - .003), (r * w * .982, y0 + .034)], borte, 8, s=(1, 1, .82), cap=False, m=mt(borte))      # Nahmodell: der Saum folgt den Falten (fein.torso_f)
    lat(k, [(.103 * w, .216), (.109 * w, .238), (.104 * w, .262)], patka, 8, s=(1, 1, .8), cap=False, m=mt(patka))
    for x, b, l in ((-.012, .038, .15), (.03, .03, .115)): q = y0 + .19 - l; two(k, [(x - b / 2, .24, .09 * w), (x + b / 2, .24, .09 * w), (x + b * .62, .225 - l, .098 * w + l * .27), (x - b * .62, .225 - l, .098 * w + l * .27)], [(0, 1, 2, 3)], patka, mt(patka)); two(k, [(x - b * .62, .225 - l, .099 * w + l * .27), (x + b * .62, .225 - l, .099 * w + l * .27), (x + b * .62, .205 - l, .101 * w + l * .29), (x - b * .62, .205 - l, .101 * w + l * .29)], [(0, 1, 2, 3)], borte if borte != patka else WE)
    two(k, [(.02, .416, .081 * w), (.044, .416, .081 * w), (-.024, .272, .087 * w), (-.046, .272, .086 * w)], [(0, 1, 2, 3)], borte, mt(borte))
def spiegel37(k, w=1.05, c=STA, rand=GO, kette=KET, seiten=True, hinten=True):
    """Vierspiegelpanzer: Kettenhemd, darüber vier blanke Platten mit Goldrand"""
    kette is not None and ringe(k, kette, tint(kette, 1.12), 3, w); lappen(k, kette or KET, 7, w, .06, .0, .225)
    for a, b, z in [(0, .062, .087)] + [(PI, .062, .087)] * hinten + [(PI / 2, .04, .112), (-PI / 2, .04, .112)] * seiten:
        with k.at((0, .32, 0), a): two(k, [(x * b * 1.18, y * .07, z * w) for x, y in ((-1, -1), (1, -1), (1, .75), (.6, 1), (-.6, 1), (-1, .75))], [tuple(range(6))], rand); k.add([(x * b, y * .055, z * w + .006) for x, y in ((-1, -1), (1, -1), (1, .75), (.6, 1), (-.6, 1), (-1, .75))], [tuple(range(6))], c, jit=.02); perle(k, rand, (0, 0, z * w + .008), .014)
def scheide37(k, c=ROT): k.rod(c, (-.122, .235, .04), (-.138, .06, -.14), .014, 4); k.rod(GO, (-.135, .085, -.11), (-.139, .045, -.155), .017, 4)
def katar37(k):
    """Stoßdolch in der Schärpe"""
    k.rod(ROT, (.05, .25, .1), (.09, .13, .125), .016, 4, .5); k.rod(GO, (.035, .285, .095), (.075, .285, .095), .009, 3)
def umhang37(k, c=T, l=.27, w=.12): cape(k, c, mt(c), l, w, flare=1.45)
# ---------- Kopf ----------
def kopf37(k, bart_=True): head(k, H37, HA37, None, hairs=True); bart_ and two(k, [(-.05, .497, .082), (-.012, .5, .096), (0, .492, .098), (.012, .5, .096), (.05, .497, .082), (.062, .512, .072), (.02, .478, .094), (-.02, .478, .094), (-.062, .512, .072)], [(8, 0, 1, 7), (1, 2, 3, 6, 7), (3, 4, 5, 6)], HA37)
def kalgi(k, p, h=.15, c=WE, perl=GO): x, y, z = p; two(k, [(x, y, z), (x - .028, y + h * .55, z - .015), (x - .005, y + h, z - .07), (x + .026, y + h * .6, z - .02)], [(0, 1, 2, 3)], c, mt(c)); perle(k, perl, (x, y + .008, z + .008), .021)
def pagri37(k, c=WE, band=GO, feder=None, bart_=True, h=1., zipfel=True):
    """Flacher Mogulturban: straffer Stirnwulst, nach hinten gewölbter Ballen, Querband, Reiherfeder"""
    kopf37(k, bart_); lat(k, [(.1, .546), (.121, .566), (.118, .594), (.082, .618)], [c, tint(c, .93) if c != T else c, c], 8, (0, 0, -.006), cap=False, m=mt(c)); 
    with k.at((0, .588, -.024), 0, 1, -.27): lat(k, [(.1, .0), (.112, .035 * h), (.092, .078 * h), (.045, .102 * h)], [c, tint(c, 1.04) if c != T else c, c], 8, cap=c, m=mt(c)); lat(k, [(.114, .022 * h), (.114, .046 * h)], band, 8, cap=False, m=mt(band))
    zipfel and two(k, [(-.03, .56, -.13), (.03, .56, -.13), (.045, .4, -.14), (-.04, .42, -.14)], [(0, 1, 2, 3)], band if band != GO else c, mt(band if band != GO else c)); feder and kalgi(k, (.035, .61, .1), .15, feder)
def bauernturban37(k, c=WE, band=T):
    """Lose gewickelter Turban des Landvolks"""
    kopf37(k); lat(k, [(.1, .546), (.13, .566), (.13, .598), (.092, .63)], [c, band, c], 7, (0, 0, -.006), cap=False); lat(k, [(.092, .629), (.072, .656), (.02, .674)], [band, c], 7, (0, 0, -.006), cap=c)
def helm37(k, c=STA, ring=GO, federn=T, h=.76, dicht=.62, wickel=None):
    """Kugelhelm: Halbkugel mit Vierkantspitze, Nasenschutz, zwei Federhülsen, Kettenschutz bis auf die Schultern"""
    kopf37(k); lat(k, [(.106, .535), (.108, .575), (.092, .622), (.055, .652), (.018, .664)], [c, c, tint(c, 1.06), c], 8, (0, 0, -.004), PI / 8, cap=False); k.cone(ring, (0, .655, -.004), .018, h - .655, 4); lat(k, [(.111, .54), (.112, .566)], ring, 8, (0, 0, -.004), PI / 8, cap=False); k.box(ring, (0, .505, .102), (.018, .1, .012), b=0); nackentuch(k, KET, .555, .175, .1, .142, .03, 6, dicht)
    if wickel: lat(k, [(.112, .56), (.128, .582), (.108, .608)], wickel, 8, (0, 0, -.004), PI / 8, cap=False, m=mt(wickel))
    if federn:
        for q in (1, -1): k.rod(ring, (q * .066, .575, .082), (q * .072, .635, .086), .011, 4); two(k, [(q * .072, .63, .086), (q * .045, .7, .075), (q * .085, .79, .04), (q * .1, .7, .072)], [(0, 1, 2, 3)], federn, mt(federn))
def dupatta37(k, c=T, band=GO):
    """Schleier, fällt über Kopf und Schultern"""
    head(k, H37, HA37, None, hairs=True); glocke(k, [(.099, .55), (.101, .6), (.07, .642), (0, .655)], c, 8, m=mt(c)); nackentuch(k, c, .595, .28, .1, .166, .07, 6, .7); lat(k, [(.103, .588), (.102, .604)], band, 8, (0, 0, -.004), cap=False); perle(k, GO, (0, .575, .1), .014)
def kapuze37(k, c=ROT, band=T): kopf37(k); glocke(k, [(.101, .54), (.106, .6), (.085, .64), (.0, .68)], c, 7, m=mt(c)); nackentuch(k, c, .55, .1, .112, .13, .02, 5, .85); lat(k, [(.11, .548), (.111, .578)], band, 7, (0, 0, -.004), PI / 7, cap=False, m=mt(band))
# ---------- Schilde und Waffen ----------
def dhal37(k, p, ry, r=.125, c=T, rand=GO, stern=SAF):
    """Rundschild mit vier Buckeln und Lotosblüte"""
    rund(k, p, ry, r, (c,), rand, None, 10, .028)
    with k.at(p, ry):
        [perle(k, GO, (x * r * .5, y * r * .5, .02), r * .12) for x in (1, -1) for y in (1, -1)]; n = 6; k.add([(0, 0, .035)] + [(math.sin(i / 12 * TAU) * r * (.36 if i % 2 == 0 else .2), math.cos(i / 12 * TAU) * r * (.36 if i % 2 == 0 else .2), .024) for i in range(12)], [(0, 1 + (i + 1) % 12, 1 + i) for i in range(12)], stern, mt(stern), jit=.02)
def talwar37(k, H, L=.35, ang=.5):
    """Tulwar: breite, stark gebogene Klinge, Scheibenknauf"""
    with k.at(H, 0, 1, ang), k.at((0, 0, 0), .75):
        L *= 1.18; P = [(-.02, .025), (.022, .025), (.03, L * .45), (.012, L * .72), (-.04, L), (-.018, L * .72), (-.012, L * .45)]; V = [(q, y, x) for q in (-.006, .006) for x, y in P]; n = len(P); k.add(V, [(0, 1, 2, 6), (6, 2, 3, 5), (5, 3, 4)] + [(n + 6, n + 2, n + 1, n), (n + 5, n + 3, n + 2, n + 6), (n + 4, n + 3, n + 5)] + [(i, (i + 1) % n, n + (i + 1) % n, n + i)[::-1] for i in range(n)], STA, jit=.02)
        k.box(GO, (0, .018, 0), (.024, .022, .12), b=0); k.rod(ROT, (0, -.045, 0), (0, .02, 0), .013, 4); k.cyl(GO, (0, -.06, 0), .036, .014, 7)
def khanda37(k, H, L=.4, ang=.5, s=1.):
    """Khanda: gerade, zur Spitze breiter werdende Klinge, Korbgriff mit Dorn"""
    with k.at(H, 0, s, ang), k.at((0, 0, 0), .75):
        plate_ = [(-.022, .03), (.022, .03), (.026, L * .5), (.042, L * .9), (.022, L), (-.022, L), (-.042, L * .9), (-.026, L * .5)]; V = [(q, y, x) for q in (-.007, .007) for x, y in plate_]; n = 8; F = [(0, 1, 2, 7), (7, 2, 3, 6), (6, 3, 4, 5)]; k.add(V, F + [tuple(n + i for i in f[::-1]) for f in F] + [(i, (i + 1) % n, n + (i + 1) % n, n + i)[::-1] for i in range(n)], STA, jit=.02); [k.add([(q, .05, -.008), (q, .05, .008), (q, L * .8, .006), (q, L * .8, -.006)], [(0, 1, 2, 3) if q < 0 else (3, 2, 1, 0)], GO, jit=0) for q in (-.009, .009)]
        k.box(GO, (0, .018, 0), (.034, .024, .14), b=0); k.rod(ROT, (0, -.05, 0), (0, .02, 0), .014, 4); k.cyl(GO, (0, -.062, 0), .034, .014, 6); k.cone(GO, (0, -.062, 0), .014, -.06, 4); k.tube(GO, [(0, .02, .066), (0, -.02, .075), (0, -.055, .03)], .007, 3)
def neza37(k, H, L=1.0, s=1., wimpel=None):
    """Speer mit Kugelzwinge, Rautenspitze und Rossschweif in Spielerfarbe"""
    b, a = schaft(k, H, L, -.26, HO, .0125); klinge_(k, b, a, [(-.01, -.03), (.01, -.03), (.034 * s, .07 * s), (0, .19 * s), (-.034 * s, .07 * s)], STA, .013); perle(k, GO, (b[0], b[1] - .03, b[2] - .003), .026); k.cone(T, (b[0], b[1] - .045, b[2] - .005), .03, -.1, 5, m='t')
    if wimpel: two(k, [(b[0], b[1] - .09, b[2] - .01), (b[0], b[1] - .24, b[2] - .025), (b[0] - .01, b[1] - .16, b[2] - .29)], [(0, 1, 2)], wimpel, mt(wimpel))
def sonne37(k, r=.1, c=GO, n=10):
    P = [(math.sin(i / (2 * n) * TAU) * r * (1 if i % 2 == 0 else .62), math.cos(i / (2 * n) * TAU) * r * (1 if i % 2 == 0 else .62)) for i in range(2 * n)]; zeichen(k, P[::-1], c, .006); zeichen(k, [(math.sin(-i / 8 * TAU) * r * .42, math.cos(i / 8 * TAU) * r * .42) for i in range(8)], WE, .01)
def fahne37(k, H):
    """Reichsbanner: hohes, spitz zulaufendes Tuch mit Zackenrand und goldener Sonne"""
    x, y, z = mast_(k, H, 1.22, c=HO, knauf=GO); y -= .05; F = lambda u: z - .035 * math.sin(u * 6.5); q = lambda u, v, o=0: (x - u, y - v, F(u) + o); C = [0, .16, .32, .48]; HH = [(0, .44), (.012, .43), (.035, .405), (.075, .365)]
    for i in range(3): (a0, b0), (a1, b1) = HH[i], HH[i + 1]; two(k, [q(C[i], a0), q(C[i + 1], a1), q(C[i + 1], b1), q(C[i], b0)], [(0, 1, 2, 3)], T, 't'); [two(k, [q(C[i], e0), q(C[i + 1], e1), q((C[i] + C[i + 1]) / 2, (e0 + e1) / 2 + s * .05)], [(0, 1, 2)], SAF) for s, e0, e1 in ((-1, a0, a1), (1, b0, b1))]
    two(k, [q(.48, .075), q(.72, .22), q(.48, .365)], [(0, 1, 2)], T, 't')
    for e in (0, PI):
        with k.at((x - .22, y - .22, F(.22) + (.008 if e == 0 else -.008)), e): sonne37(k, .125)
def karna37(k, H): schlauch(k, GO, [(H[0], H[1], H[2] - .05), (H[0], H[1] + .08, H[2] + .1), (H[0], H[1] + .2, H[2] + .18), (H[0] , H[1] + .33, H[2] + .18)], [.011, .013, .018, .045], 6); two(k, [(H[0], H[1] + .06, H[2] + .07), (H[0], H[1] + .17, H[2] + .165), (H[0], H[1] + .02, H[2] + .23), (H[0], H[1] - .08, H[2] + .12)], [(0, 1, 2, 3)], T, 't')
def stab37(k, H):
    x, y, z = stab_(k, H, .62, c=HO); lat(k, [(.012, 0), (.05, .03)], GO, 6, (x, y - .02, z), cap=False); licht(k, (x, y + .05, z), .05); k.cyl(T, (x, y - .09, z), .021, .05, 5, m='t')
def schale37(k, H): lat(k, [(.02, -.02), (.045, .0), (.055, .035)], GO, 7, (H[0], H[1] + .01, H[2] + .045), cap=0x6fae4c)
def handkrug(k, H, s=1.): lat(k, [(.02 * s, -.075), (.058 * s, -.025), (.05 * s, .02), (.022 * s, .038), (.03 * s, .056)], [ROT, T, ROT, GO], 7, (H[0], H[1], H[2] + .05), cap=0x2a1c18); k.ball(0xffb04a, (H[0], H[1] + .07 * s, H[2] + .05), (.022, .036, .022), 0, m='g')
def rakete37(k, p, L=.5, r=.03, rx=0., stab=True, glut=False):
    """Rakete: Eisenrohr mit Messingringen, Spitze nach +y, langer Bambusstab seitlich angebunden"""
    with k.at(p, 0, 1, rx):
        a = L * .42; stange(k, 0x8f969e, (0, L * .5 - a, 0), (0, L * .5 - .07, 0), r, 6); k.cone(STA, (0, L * .5 - .07, 0), r * 1.05, .08, 6); [lat(k, [(r * 1.1, y), (r * 1.1, y + .022)], c, 6, cap=False, m=mt(c)) for y, c in ((L * .5 - a + .01, GO), (L * .5 - a * .62, T))]; stab and stange(k, 0xcfa95c, (r * 1.25, -L * .5, 0), (r * 1.25, L * .5 - .1, 0), .01, 4, anfang=True); glut and k.ball(0xffb04a, (0, L * .5 - a - .01, 0), (r * .8, r * 1.6, r * .8), 0, m='g')
def koecher37(k, n=4): k.box(ROT, (.118, .09, -.04), (.042, .2, .08), (.4, 0, 0), b=0); k.box(GO, (.121, .21, -.088), (.047, .035, .086), (.4, 0, 0), b=0); [k.box(T, (.118, .265, -.125 + i * .02), (.012, .055, .012), (.4, 0, 0), b=0, m='t') for i in range(n)]
def pulver37(k): k.tube(0xe6d3ac, [(.1, .2, .06), (.135, .17, .07), (.13, .125, .05)], [.012, .024, .008], 5)
# ---------- Reittiere ----------
def decke37(k, saum=GO):
    k.st.append(k.st[-1] @ Matrix.Diagonal((1, 1.05, 1, 1))); decke(k, [(-.33, .115), (-.24, .142), (-.04, .135), (.18, .136), (.305, .1)], .2, T, saum, SAF); k.st.pop()
def ross37(k, c=0xe9e2d4, mane=0x5a4a3e, lang=False, **kw):
    """Marwari-Pferd: einwärts gebogene Ohren, Federbusch, Satteldecke"""
    pferd(k, c, mane, dick=1., **kw); decke37(k) if lang else decke(k, SATTEL, .3, T, GO, SAF); zaum(k, ROT, GO); two(k, [(0, .79, .37), (-.02, .87, .38), (0, .95, .34), (.02, .87, .36)], [(0, 1, 2, 3)], T, 't'); gurt(k, ROT); return SY
bn = lambda c, s=LED, w=1.04, wd=None: lambda k: hose(k, c, s, w, wd)
zi = lambda *f: lambda k, s, E, H: [g(k, s, E, H) for g in f]
AR = lambda c, b=GO, w=1., st=None: a_(c, None, w, zi(stulpe(b, 1., .72, .86), stulpe(st)) if st else stulpe(b, 1.02, .66, .84))
PZ_ = lambda w=1.03: a_(T, None, w, stulpe(STA, 1.12, .3, .82))          # Ärmel in Spielerfarbe, Stahlschiene am Unterarm
def g37(k): pagri37(k, T, GO, None, True, 1.15); SP.schildchen(k, GO, .625, .032, .06, .13); SP.feder3(k, (WE, SAF, WE), .19, .68, -.02, 3, .05)
V37 = Volk(37, H37,
    bein={'*': bn(WE), 'worker': lambda k: barfuss(k, H37, LED, WE), 'worker_1': bn(SAF), 'scout': bn(KR), 'spear': bn(KR), 'spear_1': bn(GRU, LED, 1.05), 'sword': bn(PIN), 'sword_1': bn(ROT, DUN, 1.06, KET), 'archer': bn(GRU), 'archer_1': bn(PIN, LED, 1.04), 'xbow': bn(SAF), 'gunner': bn(KR), 'musk': bn(ROT, LED, 1.05), 'skirm': lambda k: barfuss(k, H37, LED, T), 'gren': bn(DUN, LED, 1.05), 'keg': lambda k: barfuss(k, H37, LED, KR)},
    arm={'*': AR(T), 'worker': a_(H37, zier=oberarm(GO)), 'worker_1': AR(T, SAF, .96), 'scout': AR(WE, T), 'spear': AR(T, WE), 'spear_1': PZ_(), 'sword': AR(T, SAF), 'sword_1': PZ_(1.04), 'archer': AR(WE, T, 1., LED), 'archer_1': AR(T, GO, 1., LED), 'xbow': AR(T, WE), 'healer': AR(WE, GRU), 'banner': AR(T, GO), 'knight': a_(KET, None, 1.04, stulpe(STA, 1.12, .3, .82)), 'rider': AR(T, WE), 'rider_1': PZ_(), 'gunner': AR(WE, T), 'musk': AR(T, SAF, 1.02), 'skirm': a_(H37, zier=oberarm(T)), 'gren': a_(ROT, None, 1.05, stulpe(LED, 1.1)), 'keg': a_(H37, None, 1.05, oberarm(GO)), 'drag': AR(T, WE)},
    rumpf={'*': lambda k: jama37(k), 'worker': lambda k: (torso(k, T, 't', WE, 'v', SAF, 1.), two(k, [(-.03, .23, .084), (.03, .23, .084), (.045, .1, .118), (-.04, .1, .118)], [(0, 1, 2, 3)], T, 't')), 'worker_1': lambda k: (jama37(k, T, SAF, 1.02, WE), schuerze(k, WE, .1, .13, .085, .125)), 'scout': lambda k: jama37(k, T, WE, .99, SAF), 'spear': lambda k: jama37(k, T, WE, 1., SAF), 'spear_1': lambda k: (jama37(k, T, GO, 1.03, ROT), spiegel37(k, 1.05, hinten=False)), 'sword': lambda k: (jama37(k, T, GO, 1.02, PIN), katar37(k)), 'sword_1': lambda k: (jama37(k, T, GO, 1.05, ROT), spiegel37(k, 1.07, hinten=False), schulter(k, STA)),
           'archer': lambda k: jama37(k, T, WE, .99, GRU, False), 'archer_1': lambda k: (jama37(k, T, GO, 1.03, PIN), lappen(k, STA2, 6, 1.03, .06, .0, .3)), 'xbow': lambda k: jama37(k, T, SAF, 1., SAF, False), 'healer': lambda k: (jama37(k, WE, T, 1.04, T), two(k, [(-.085, .41, .055), (-.045, .42, .066), (.085, .24, .085), (.05, .24, .092)], [(0, 1, 2, 3)], T, 't')), 'banner': lambda k: (jama37(k, T, GO, 1.05, WE), kragen(k, SAF, .13, .365, .445, 7)), 'knight': lambda k: (jama37(k, T, GO, 1.04, ROT, False), spiegel37(k, 1.08, kette=None, seiten=False, hinten=False)), 'rider': lambda k: (jama37(k, T, WE, 1., SAF, False), scheide37(k)), 'rider_1': lambda k: (jama37(k, T, GO, 1.03, ROT, False), spiegel37(k, 1.05, kette=None)),
           'gunner': lambda k: (jama37(k, T, WE, 1.03, GRU, False), strap(k, 1, LED, .03), pulver37(k)), 'musk': lambda k: (jama37(k, T, GO, 1.03, SAF), strap(k, 1, LED, .026), pulver37(k)), 'skirm': lambda k: (jama37(k, T, KR, 1., SAF, False), strap(k, 1, LED, .026)), 'gren': lambda k: (jama37(k, T, DUN, 1.05, LED, False), schuerze(k, LED, .13, .18, .1, .12)), 'drag': lambda k: (jama37(k, T, SAF, 1.02, WE, False), strap(k, 1, WE, .028), pulver37(k)), 'keg': lambda k: (torso(k, T, 't', KR, 'v', ROT, 1.06), schuerze(k, T, .13, .15, .1, .12))},
    kopf={'*': lambda k: pagri37(k), 'worker': lambda k: bauernturban37(k, WE, SAF), 'worker_1': lambda k: dupatta37(k, T), 'scout': lambda k: pagri37(k, SAF, T, WE), 'spear': lambda k: pagri37(k, WE, T), 'spear_1': lambda k: helm37(k, STA2, GO, None, .75, .62, T), 'sword': lambda k: pagri37(k, PIN, GO, WE), 'sword_1': lambda k: helm37(k, STA, GO, T, .8), 'archer': lambda k: pagri37(k, GRU, WE), 'archer_1': lambda k: pagri37(k, WE, GO, T), 'xbow': lambda k: pagri37(k, SAF, T, None, True, 1., False), 'healer': lambda k: pagri37(k, WE, GRU, None, False), 'banner': lambda k: pagri37(k, SAF, GO, WE, True, 1.15), 'knight': lambda k: helm37(k, STA, GO, None, .84), 'rider': lambda k: pagri37(k, WE, T, T), 'rider_1': lambda k: helm37(k, STA2, GO, T, .78),
          'gunner': lambda k: bauernturban37(k, KR, GRU), 'musk': lambda k: pagri37(k, ROT, GO, WE), 'skirm': lambda k: bauernturban37(k, T, WE), 'gren': lambda k: kapuze37(k, ROT, T), 'drag': lambda k: pagri37(k, SAF, WE, T), 'keg': lambda k: bauernturban37(k, WE, ROT)},
    ruecken={'*': lambda k: None, 'worker': lambda k: ruecklast(k, 0xcfa95c, (.15, .14, .06), .25), 'archer': lambda k: quiver(k, 3), 'archer_1': lambda k: koecher37(k, 4), 'xbow': lambda k: k.box(LED, (.115, .12, -.05), (.035, .14, .07), b=0), 'sword_1': lambda k: umhang37(k, T, .28), 'banner': lambda k: umhang37(k, WE, .3), 'knight': lambda k: umhang37(k, T, .26, .13), 'rider': lambda k: umhang37(k, T, .22), 'spear_1': lambda k: umhang37(k, T, .22), 'scout': lambda k: umhang37(k, T, .2), 'healer': lambda k: umhang37(k, GRU, .26, .11), 'skirm': lambda k: ruecklast(k, ROT, (.16, .07, .06), .3)},
    schild={'*': lambda k, p, ry: dhal37(k, p, ry, .12), 'spear': lambda k, p, ry: dhal37(k, p, -.35, .135, T, LED), 'spear_1': lambda k, p, ry: dhal37(k, p, -.35, .145), 'sword': lambda k, p, ry: dhal37(k, p, -.35, .13, T, GO, WE), 'sword_1': lambda k, p, ry: dhal37(k, p, -.35, .145, T, STA), 'knight': lambda k, p, ry: rund(k, p, ry, .13, (T,), GO, GO, 10, .028)},
    speer={'*': neza37, 'spear_1': lambda k, H: neza37(k, H, 1.1, 1.15, SAF), 'rider': lambda k, H: neza37(k, H, 1.1, 1.05), 'rider_1': lambda k, H: neza37(k, H, 1.2, 1.1, T)}, klinge={'*': talwar37, 'sword_1': lambda k, H: talwar37(k, H, .41)}, lanze=lambda k, H: neza37(k, H, 1.3, 1.25, T),
    bogen=dict(L=.29, wood=0x8a2f28, rec=True, tip=GO), armbrust=xbow, signal=karna37, stab=stab37, linke={'healer': schale37, '*': lambda k, H: None}, fahne=fahne37, bombe=handkrug,
    gewehr={'gunner': dict(L=.54, r=.02, lunte=True, stock=HO, metal=0xa8803c), 'musk': dict(L=.84, r=.0145, lunte=True, stock=0x7a3420), 'skirm': dict(L=.9, r=.012, lunte=True, stock=HO), 'drag': dict(L=.46, r=.016, lunte=True, stock=0x7a3420)},
    fass=lambda k: (lat(k, [(.05, 0), (.125, .07), (.12, .15), (.05, .22), (.07, .245)], [ROT, T, ROT, GO], 9, cap=0x2a1c18), funke(k, LUNTE)),
    ross={'*': ross37, 'scout': lambda k: ross37(k, 0xc08a58, 0x3a241a), 'rider': lambda k: ross37(k, 0x8a5434, 0x1f1512, sock=0xeee4d0), 'rider_1': lambda k: ross37(k, 0x3c2f2b, 0x1c1512), 'knight': lambda k: (ross37(k, 0xf0eadc, 0x9a7a5a, True), rossstirn(k, STA2))[0], 'drag': lambda k: ross37(k, 0xa86c40, 0x2a1d16)},
    sitz={'*': (WE, LED), 'scout': (KR, LED), 'rider': (SAF, LED), 'rider_1': (ROT, DUN), 'knight': (KET, STA2), 'drag': (GRU, LED)})
G37 = globals()
# ====================================================================== eigene Einheit: Kriegselefant
EL, EL2, ROSA, IVO = 0x8d8580, 0x716862, 0xc29a90, 0xf6eedb
def schuetze37(k, p, ry, art, s=.9):
    """Schütze in der Haudah: Oberkörper mit Spiegelpanzer, art = bogen | flinte"""
    with k.at(p, ry, s):
        lat(k, [(.12, -.12), (.098, .04), (.108, .19), (.05, .235)], T, 7, s=(1, 1, .8), cap=False, m='t'); k.box(GO, (0, .06, .078), (.13, .12, .012), b=0); k.box(STA, (0, .073, .084), (.1, .094, .012), b=0); lat(k, [(.108, .0), (.106, .04)], SAF, 7, s=(1, 1, .8), cap=False); hd(k, WE if art == 'bogen' else SAF, art == 'bogen')
        if art == 'bogen':
            A = (((.1, .18, 0), (.16, .17, -.1), (.05, .22, .05)), ((-.1, .18, 0), (-.05, .22, .3)))
            for q in A: schlauch(k, [T] * (len(q) - 1), list(q), [.036] + [.03] * (len(q) - 1), 5, 't')
            [k.ball(H37, q[-1], .034, 0) for q in A]; schlauch(k, 0x8a2f28, [(-.05, -.06, .2), (-.05, .02, .3), (-.05, .12, .34), (-.05, .22, .3), (-.05, .32, .34), (-.05, .42, .3), (-.05, .5, .2)], [.007, .014, .015, .017, .015, .014, .007], 4); [k.rod(0xf0e8d4, (-.05, y, .2), (.045, .22, .06), .004, 3) for y in (-.06, .5)]; k.rod(0xd8c08a, (.045, .222, .05), (-.05, .232, .42), .007, 3); k.cone(STA, (-.05, .232, .41), .016, .06, 4, (PI / 2, 0, 0))
        else:
            for q in (((.1, .18, 0), (.15, .1, .05), (.06, .17, .12)), ((-.1, .18, 0), (-.08, .12, .16), (.02, .19, .3))): schlauch(k, [T] * 2, list(q), [.036, .033, .028], 5, 't'); k.ball(H37, q[-1], .033, 0)
            k.rod(HO, (.075, .17, -.05), (.03, .22, .34), .022, 5); k.rod(0x5a6068, (.06, .225, .05), (.0, .275, .74), .013, 5); [k.rod(GO, (.06 - .06 * t, .225 + .05 * t, .05 + .69 * t), (.06 - .06 * (t + .04), .225 + .05 * (t + .04), .05 + .69 * (t + .04)), .018, 5) for t in (.35, .65, .96)]; k.ball(0xffb04a, (.085, .27, .06), .02, 0, m='g')
def hd(k, c, feder=True):
    """Kopf der Elefantenreiter mit Turban"""
    k.ball(H37, (0, .3, .012), (.08, .088, .08), 1, 0); lat(k, [(.082, .32), (.108, .338), (.106, .366), (.08, .398), (.03, .41)], [c, T if c != T else GO, c, c], 7, (0, 0, -.008), cap=c); [k.box(DUN, (g * .03, .3, .083), (.018, .024, .012), b=0) for g in (1, -1)]; k.box(HA37, (0, .262, .084), (.06, .016, .012), b=0)
    feder and two(k, [(0, .36, .1), (-.026, .43, .085), (0, .53, .03), (.026, .43, .08)], [(0, 1, 2, 3)], T, 't')
def haudah37(k, y, z):
    """Haudah: goldener Kasten mit Lotosgeländer, Behang in Spielerfarbe, gepolsterter Rand, Ehrenschirm und Standarte am Heck"""
    W, DD, H = .33, .42, .32
    with k.at((0, y, z)):
        kiste(k, ROT, (0, -.07, 0), (.78, .07, .96), ohne=()); kiste(k, GO, (0, .0, 0), (2 * W + .04, .05, 2 * DD + .04), ohne=(0,)); kiste(k, HO, (0, .04, 0), (2 * W - .02, .02, 2 * DD - .02), ohne=(0,))
        for r, b, t in ((0, W, DD), (PI, W, DD), (PI / 2, DD, W), (-PI / 2, DD, W)):
            with k.at((0, .05, 0), r):
                kiste(k, T, (0, 0, t - .02), (2 * b, H - .08, .035), m='t', ohne=(0,)); kiste(k, GO, (0, H - .08, t - .02), (2 * b + .05, .045, .07), ohne=()); n = 3 if b < .4 else 4; q = 2 * b / n
                for i in range(n):                                       # Bogenfelder mit Lotos
                    x = -b + q * (i + .5); k.add([(x + dx * q, dy, t + .001) for dx, dy in ((-.36, .03), (.36, .03), (.36, .13), (.2, .175), (0, .205), (-.2, .175), (-.36, .13))], [tuple(range(7))], GO, jit=.02); k.add([(x + dx * q, dy, t + .005) for dx, dy in ((-.27, .045), (.27, .045), (.27, .125), (0, .178), (-.27, .125))], [tuple(range(5))], WE if i % 2 else SAF, jit=.02)
        for x in (1, -1):
            for zz in (1, -1): stange(k, GO, (x * W, .0, zz * DD), (x * W, .44, zz * DD), .032, 5, .9); k.cone(GO, (x * W, .43, zz * DD), .04, .1, 5)
        k.rod(GO, (0, .1, -DD - .02), (0, 1.22, -DD - .1), .02, 5); R = .34; c0 = (0, 1.2, -DD - .1); n = 10     # Ehrenschirm
        for i in range(n): a, b = i / n * TAU, (i + 1) / n * TAU; e = lambda q, r, yy: (c0[0] + math.sin(q) * r, c0[1] + yy, c0[2] + math.cos(q) * r); two(k, [e(a, R, -.02), e(b, R, -.02), e(b, R * .5, .1), e(a, R * .5, .1), (c0[0], c0[1] + .15, c0[2])], [(0, 1, 2, 3), (3, 2, 4)], T if i % 2 == 0 else WE, 't' if i % 2 == 0 else 'v'); two(k, [e(a, R, -.02), e(b, R, -.02), e((a + b) / 2, R * 1.02, -.11)], [(0, 1, 2)], GO if i % 2 == 0 else ROT)
        k.cone(GO, (c0[0], c0[1] + .13, c0[2]), .035, .14, 5)
        for g in (1, -1): [two(k, [(g * .39, -.02, zz - .05), (g * .39, -.02, zz + .05), (g * .435, -.33, zz * .86 + .035), (g * .435, -.33, zz * .86 - .035)], [(0, 1, 2, 3)], ROT) for zz in (.34, -.34)]
def kriegselefant37(k):
    """Schulterhöhe 1,5; Teile leg0–leg3, head, trunk, armR, armL (Ohren). Schuppenpanzer über der Decke in Spielerfarbe, vergoldete Stirnplatte, Klingen an den Stoßzähnen"""
    for i, (x, z) in enumerate(((.24, .4), (-.24, .4), (.24, -.42), (-.24, -.42))):
        with k.part(f'leg{i}', (x, .78, z)): stange(k, EL, (0, .06, 0), (0, -.42, 0), .17, 7, .76, jit=0); stange(k, tint(EL, .92), (0, -.4, 0), (0, -.78, 0), .125, 7, 1.12, jit=0); lat(k, [(.143, -.62), (.138, -.52)], GO, 7, ph=PI / 14 * 0, cap=False); lat(k, [(.142, -.5), (.15, -.3)], STA2, 7, cap=False); [k.add([(math.sin(a - .24) * .144, -.78, math.cos(a - .24) * .144), (math.sin(a + .24) * .144, -.78, math.cos(a + .24) * .144), (math.sin(a) * .141, -.7, math.cos(a) * .141)], [(0, 1, 2)], 0xe0d4be, jit=0) for a in (-.6, 0, .6)]
    SS = [(1.04, -.74, .14, .2), (1.05, -.62, .3, .36), (1.05, -.3, .4, .43), (1.06, .05, .41, .44), (1.1, .38, .36, .42), (1.17, .6, .24, .31)]; f = S.body_(k, SS, lambda j, i: EL2 if i in (6, 7, 8) else EL, 10); k.rod(EL2, (0, 1.18, -.72), (0, .68, -.86), .035, 4, .6); k.cone(0x2a2421, (0, .72, -.85), .04, -.17, 4)
    A = [(i - .5) * TAU / 10 for i in range(7)]; U_ = (.3, 1.06, 2., 3., 4., 4.5); P = lambda a, u, o: f(a, u, o)
    for i in range(6):
        for j in range(5): k.add([P(A[i], U_[j], .024), P(A[i + 1], U_[j], .024), P(A[i + 1], U_[j + 1], .024), P(A[i], U_[j + 1], .024)], [(0, 1, 2, 3)], T, 't', jit=.015)
        [k.add([P(A[i], u, .034), P(A[i + 1], u, .034), P(A[i + 1], u + .12, .034), P(A[i], u + .12, .034)], [(0, 1, 2, 3)], GO, jit=0) for u in (.3, 4.38)]
    for g in (1, -1):                                                     # Schuppenplatten an den Flanken: drei versetzte Reihen, darunter Goldsaum und Quasten
        breit = lambda z: max(.372, next((a[2] + (b[2] - a[2]) * (z - a[1]) / (b[1] - a[1]) for a, b in zip(SS, SS[1:]) if a[1] <= z <= b[1]), .3)); X = lambda z, y, o=0: (g * (breit(z) + (1.3 - y) * .16 + o), y, z)
        for r in range(3):
            y = 1.2 - r * .15; n = 6; z0, z1 = -.6, .34; dz = (z1 - z0) / n
            for i in range(n - (r % 2)): z = z0 + dz * (i + .5 * (r % 2)); V = [X(z + .008, y, .012), X(z + dz - .008, y, .012), X(z + dz - .008, y - .12, .036), X(z + dz * .5, y - .185, .042), X(z + .008, y - .12, .036)]; two(k, V, [(0, 1, 2, 3, 4)], (STA if (i + r) % 2 else STA2) if r != 1 else (GO if i % 2 else STA))
        two(k, [X(-.6, 1.24, .02), X(-.09, 1.24, .02), X(.34, 1.24, .02), X(.34, 1.18, .034), X(-.09, 1.18, .034), X(-.6, 1.18, .034)], [(0, 1, 4, 5), (1, 2, 3, 4)], GO)
        V = [X(-.6, .92, .0), X(-.09, .92, .0), X(.34, .92, .0), X(.33, .62, .02), X(-.09, .58, .02), X(-.58, .62, .02)]; two(k, V, [(0, 1, 4, 5), (1, 2, 3, 4)], T, 't'); W_ = [X(.33, .62, .024), X(-.09, .58, .024), X(-.58, .62, .024), X(-.58, .67, .022), X(-.09, .63, .022), X(.33, .67, .022)]; two(k, W_, [(0, 1, 4, 5), (1, 2, 3, 4)], GO); [k.cone(SAF, X(z, .6 - .02 * (abs(z + .09) < .3), .02), .028, -.09, 4) for z in (-.5, -.3, -.09, .1, .27)]
    two(k, [(-.27, 1.2, .64), (.27, 1.2, .64), (.24, .86, .66), (0, .74, .68), (-.24, .86, .66)], [(0, 1, 2, 3, 4)], STA2); two(k, [(-.2, 1.1, .675), (.2, 1.1, .675), (.17, .9, .69), (0, .81, .7), (-.17, .9, .69)], [(0, 1, 2, 3, 4)], T, 't')
    with k.part('head', (0, 1.24, .6)):
        S.body_(k, [(.0, -.06, .2, .27), (.05, .12, .24, .3), (.03, .28, .205, .25), (-.06, .41, .13, .17)], lambda j, i: EL2 if i == 6 else EL, 8)
        for g in (1, -1):                                                # Stoßzähne: Goldringe, aufgesteckte Klingen
            schlauch(k, IVO, [(g * .12, -.17, .34), (g * .18, -.34, .53), (g * .18, -.33, .74), (g * .15, -.24, .9)], [.05, .042, .03, .018], 6); [k.rod(GO, a, b, r, 6) for a, b, r in (((g * .165, -.295, .48), (g * .18, -.34, .53), .053), ((g * .18, -.331, .72), (g * .172, -.3, .785), .037))]; two(k, [(g * .175, -.36, .76), (g * .165, -.26, .8), (g * .12, -.1, 1.08), (g * .135, -.22, 1.02)], [(0, 1, 2, 3)], STA)
            S.fq(k, [(g * (.215 + o), .05 + y, .235 + z) for y, z, o in ((-.034, 0, 0), (0, .038, -.006), (.038, 0, 0), (0, -.038, .006))], (g, .1, .4), 0x17100c, jit=0); S.fq(k, [(g * (.219 + o), .055 + y, .238 + z) for y, z, o in ((-.012, 0, 0), (0, .014, -.002), (.014, 0, 0), (0, -.014, .002))], (g, .1, .4), 0xf0a83c, jit=0)
        F = [[(-.19, .37, .06), (.19, .37, .06), (.2, .285, .32), (-.2, .285, .32)], [(-.2, .285, .32), (.2, .285, .32), (.14, .06, .49), (-.14, .06, .49)]]; [k.add(q, [(3, 2, 1, 0)], STA, jit=.03) for q in F]; g_ = lambda x, t, o: (x, .285 - .225 * t + o * .8, .32 + .17 * t + o * .7)     # Stirnplatte
        k.add([g_(-.17, .0, .008), g_(.17, .0, .008), g_(.125, .72, .008), g_(0, .98, .008), g_(-.125, .72, .008)], [(4, 3, 2, 1, 0)], GO, jit=0); k.add([g_(-.13, .05, .016), g_(.13, .05, .016), g_(.095, .66, .016), g_(0, .88, .016), g_(-.095, .66, .016)], [(4, 3, 2, 1, 0)], T, 't', jit=0); n = 12; k.add([g_(0, .4, .034)] + [g_(math.sin(i / n * TAU) * .075 * (1 if i % 2 == 0 else .58), .4 - math.cos(i / n * TAU) * .3 * (1 if i % 2 == 0 else .58), .022) for i in range(n)], [(0, 1 + (i + 1) % n, 1 + i) for i in range(n)], SAF, jit=0)
        two(k, [(-.19, .375, .055), (0, .4, .05), (.19, .375, .055), (.205, .29, .325), (0, .31, .34), (-.205, .29, .325)], [(0, 1, 4, 5), (1, 2, 3, 4)], STA2); [k.cone(GO, (x, .385, .16), .025, .09, 4) for x in (-.12, .12)]
        k.rod(GO, (0, .37, .16), (0, .47, .15), .03, 5, .8); [two(k, [(x * .3, .45, .15), (x - .05, .62, .12), (x * 1.6, .8 - abs(x) * .8, .04), (x + .05, .62, .12)], [(0, 1, 2, 3)], T if i % 2 == 0 else WE, 't' if i % 2 == 0 else 'v') for i, x in enumerate((-.12, -.06, 0, .06, .12))]
    with k.part('trunk', (0, 1.17, 1.0)): schlauch(k, [EL] * 5, [(0, .02, -.08), (0, -.16, .03), (0, -.42, .06), (0, -.66, .05), (0, -.8, .13), (0, -.78, .25)], [.15, .13, .1, .078, .062, .05], 7, ende=True); [k.add([(x * w, y, z + (.03 if abs(x) < .5 else -.03)) for y, z, w in ((y0, z0, w0), (y0 - .13, z1, w1)) for x in (-1, 0, 1)], [(3, 4, 1, 0), (4, 5, 2, 1)], c, mt(c), jit=.03) for y0, z0, z1, w0, w1, c in ((.02, .11, .165, .13, .125, STA), (-.12, .165, .175, .125, .11, GO), (-.26, .175, .18, .112, .1, STA), (-.4, .18, .165, .1, .085, T))]
    for g, n in ((1, 'armR'), (-1, 'armL')):                             # Ohren: rosa gesprenkelter Rand, Goldring
        with k.part(n, (g * .19, 1.3, .65)):
            E = [(0, .18, .03), (g * .2, .29, -.07), (g * .43, .18, -.19), (g * .46, -.1, -.23), (g * .33, -.37, -.17), (g * .14, -.44, -.06), (g * .02, -.2, .03)]; M = (g * .22, -.04, -.03); V = E + [M]; Fk = [(i, (i + 1) % 7, 7) for i in range(7)]; Fk = Fk if g < 0 else [q[::-1] for q in Fk]; [k.add([V[a] for a in q], [(0, 1, 2)], mix(EL, ROSA, .75 if i in (2, 3, 4) else .35), jit=.04) for i, q in enumerate(Fk)]; k.add([(x, y, z - .014) for x, y, z in V], [q[::-1] for q in Fk], EL2, jit=.04); lat(k, [(.05, -.012), (.05, .012)], GO, 6, (g * .3, -.36, -.13), cap=False); k.cone(T, (g * .3, -.37, -.12), .03, -.1, 4, m='t')
    haudah37(k, 1.55, -.14)
    schuetze37(k, (.02, 1.77, .1), .35, 'bogen', .95); schuetze37(k, (-.02, 1.77, -.32), PI + .75, 'flinte', .95)
    with k.at((0, 1.49, .5)):                                            # Mahut mit Ankus
        lat(k, [(.115, -.02), (.1, .06), (.105, .2), (.045, .235)], WE, 7, s=(1, 1, .8), cap=False); lat(k, [(.112, .03), (.112, .07)], T, 7, s=(1, 1, .82), cap=False, m='t'); hd(k, T, False); [schlauch(k, H37, [(g * .1, .18, 0), (g * .13, .08, .07), (g * .07, .08, .17)], [.032, .028, .026], 5, ende=True) for g in (1, -1)]; [schlauch(k, WE, [(g * .06, .02, .02), (g * .2, .0, .1), (g * .27, -.2, .1)], [.05, .045, .034], 5, ende=True) for g in (1, -1)]; [k.ball(H37, (g * .275, -.22, .12), (.03, .03, .05), 0) for g in (1, -1)]
        k.rod(HO, (.07, .02, .16), (.08, .36, .24), .012, 4); k.cone(STA, (.08, .36, .24), .018, .08, 4); schlauch(k, STA, [(.08, .33, .235), (.08, .35, .3), (.08, .3, .32)], [.012, .011, .004], 4)
def u_f37(k): k.ao = .28; kriegselefant37(k)
# ====================================================================== Geschoss: Rakete im Flug, Spitze +z, Mitte im Ursprung
def p_rakete(k):
    """Eisenhülse mit Messingringen, kegelige Spitze mit Klinge, langer Bambusstab, Feuerstrahl"""
    k.cull = False; r = .034
    with k.at((0, 0, 0), 0, 1, PI / 2):
        lat(k, [(r, .02), (r, .25), (r * .9, .27), (0, .35)], [0x8f969e, 0x8f969e, STA], 8, cap=False); k.add([(math.sin(i / 8 * TAU) * r, .02, math.cos(i / 8 * TAU) * r) for i in range(8)], [tuple(range(8))[::-1]], 0x3a2a22); [lat(k, [(r * 1.12, y), (r * 1.12, y + .02)], c, 8, cap=False, m=mt(c)) for y, c in ((.03, GO), (.13, T), (.225, GO))]; stange(k, 0xcfa95c, (r * 1.3, -.35, 0), (r * 1.3, .2, 0), .011, 4, anfang=True, ende=True); lat(k, [(0, -.14), (.03, -.03), (.022, .018)], 0xffa83a, 6, cap=False, m='g'); lat(k, [(0, -.07), (.016, -.02), (.014, .015)], 0xfff0a0, 5, (0, 0, .012), cap=False, m='g')
ALL = {n: U(sparsam(figur(V37, r), G37)) for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f37{'_1' if r.endswith('_1') else ''}"]} | {'u_f37': U(u_f37), 'p_rakete': U(p_rakete)} | spaete(V37, g37, STA, WE, G37)
