# Trachten für Volk 32 Russen (Kiewer Rus früh, Moskauer Zarenreich später) aus dem Baukasten tracht.py, dazu die eigene Einheit Strelize (u_f32 mit schussbereiter Muskete, u_f32_1 im Nahkampf mit der Bardiche)
# und die Truppen der späten Zeit (guard, rep, cuir). Lange Kaftane in Spielerfarbe mit Litzen und Pelzsaum, Spitzhelme, Ringpanzer, Tropfenschilde, Pelzmützen, Papachas, Sarafan und Kokoschnik.
# Feste Farben nur als Besatz (Pelz, Litzen, Kragen, Hosen), die großen Flächen tragen die Spielerfarbe.
from volk_schweiz import *
import volk_polen as PO
from volk_polen import szabla, berdysch, berdysch_ruecken, muskete_ruecken
from volk_byzanz import tropfen
from eigen import horn_, beutel
from mathutils import Matrix
H32, HA32 = 0xf2c6a2, 0xb5814a
WE, CR, SW, PZ, PZ2, GO, RO, ST, ST2, LE, HO, GR, GRN, LAMM = 0xf7f3ea, 0xe6dabd, 0x2b2624, 0x6b4630, 0xa9835c, 0xe2ae3a, 0xb8332c, 0xbfc7ce, 0x8a929a, 0x6a4028, 0x9a6a3c, 0x8d8a80, 0x3f6f4f, 0x2f2a2a
# ---------- Kopf ----------
def kopf32(k, c=HA32, b=.05): head(k, H32, c, hairs=False); k.ball(c, (0, .5, -.03), (.087, .06, .063), 0, 0, (0, 0, 0)); b and bart(k, c, b, .046)
def pelzhut(k, c=T, pelz=PZ, h=.67, b=.05, haar=HA32, quaste=None):
    """Spitze Mütze mit breitem Pelzrand, Spitze leicht geknickt"""
    kopf32(k, haar, b); glocke(k, [(.1, .54), (.12, .562), (.12, .6), (.1, .612)], pelz, 8, cap=False, jit=.08); glocke(k, [(.106, .604), (.078, (h + .61) / 2 + .01), (.03, h), (0, h + .025)], c, 8, cap=False, m=mt(c)); quaste and k.ball(quaste, (0, h + .025, 0), .02, 0, m=mt(quaste))
def papacha(k, c=LAMM, sack=T, h=.68, b=.0, haar=0x5a3a22):
    """Hohe Lammfellmütze der Kosaken, Tuchbeutel in Spielerfarbe fällt zur Seite, Schnauzbart"""
    kopf32(k, haar, b); two(k, [(-.05, .462, .074), (-.028, .488, .09), (0, .494, .093), (.028, .488, .09), (.05, .462, .074), (0, .48, .093)], [(0, 1, 5), (1, 2, 5), (2, 3, 5), (3, 4, 5)], haar); glocke(k, [(.104, .54), (.115, .58), (.108, h - .02), (.09, h)], c, 8, cap=False, jit=.12); glocke(k, [(.094, h - .004), (.06, h + .03), (0, h + .04)], sack, 8, cap=False, m=mt(sack)); two(k, [(.04, h + .03, .03), (.1, h - .005, .03), (.155, .57, .0), (.13, .53, -.04), (.09, h - .02, -.05)], [(0, 1, 2, 3, 4)], sack, mt(sack)); k.ball(GO, (.143, .535, -.02), .018, 0)
def spitzhelm(k, c=ST, rand=GO, nacken=ST2, wimpel=T, b=.05, h=.16):
    """Zwiebelförmiger Spitzhelm mit Nasenschiene, Ringgeflecht im Nacken und Fähnchen an der Spitze"""
    kopf32(k, HA32, b); glocke(k, [(.103, .535), (.106, .575), (.088, .63), (.04, .675), (.014, .7), (0, .69 + h * .6)], [rand, c, c, c, c], 8, cap=False); k.box(rand, (0, .508, .102), (.018, .075, .012), b=0); nacken and nackentuch(k, nacken, .55, .13, .1, .132, .03, 6, .85)
    y = .69 + h * .55; k.rod(c, (0, .7, -.004), (0, y + .06, -.004), .007, 3); wimpel and two(k, [(0, y + .055, -.004), (0, y - .01, -.004), (.0, y + .01, -.13)], [(0, 1, 2)], wimpel, mt(wimpel))
def kapuze32(k, c=SW, saum=T): kopf32(k, 0xcfc8bc, .085); nackentuch(k, c, .59, .19, .088, .135, .02, 6, .68); lat(k, [(.1, .565), (.094, .615), (.055, .65), (0, .66)], c, 8, (0, 0, -.012), PI / 8, cap=False); lat(k, [(.103, .562), (.101, .582)], saum, 8, (0, 0, -.01), PI / 8, cap=False, m=mt(saum))
def kokoschnik(k, c=T):
    """Frauentracht: halbrunder Kopfschmuck mit Goldrand, langer Zopf"""
    head(k, H32, 0xc98f4a, hairs=False); k.ball(0xc98f4a, (0, .52, -.025), (.09, .075, .07), 0, 0, (0, 0, 0)); glocke(k, [(.1, .54), (.092, .59), (.05, .628), (0, .636)], c, 8, cap=False, m=mt(c)); n = 7; O = lambda r, z: [(math.cos(i / n * PI) * r * 1.02, .555 + math.sin(i / n * PI) * r * .95, z) for i in range(n + 1)]
    two(k, O(.135, .03), [tuple(range(n + 1))], c, mt(c)); k.add(O(.135, .034) + O(.108, .036), [(i, i + 1, n + 2 + i, n + 1 + i) for i in range(n)], GO, jit=0); [k.ball(WE, (x, .6 + (.02 if x == 0 else 0), .04), .013, 0) for x in (-.05, 0, .05)]; k.box(GO, (0, .552, .06), (.17, .016, .05), b=0); zopf(k, 0xc98f4a, (0, .48, -.085), .2)
# ---------- Rumpf ----------
def litzen(k, c=GO, n=4, w=1., y0=.272):
    """Quer aufgenähte Litzen mit Knopf"""
    for i in range(n): y = y0 + i * .036; z = (.0835 - .003 * i) * w; b = .05 * w; k.add([(-b, y, z - .006), (b, y, z - .006), (b, y + .011, z - .006), (-b, y + .011, z - .006)], [(0, 1, 2, 3)], c, mt(c), jit=0); k.add([(-.009, y - .003, z + .002), (.009, y - .003, z + .002), (.009, y + .014, z + .002), (-.009, y + .014, z + .002)], [(0, 1, 2, 3)], c, mt(c), jit=0)
def kaftan(k, c=T, w=1., gurt=GO, litze=GO, saum=PZ, lang=True, futter=WE):
    """Langer Kaftan: ausgestellter Rock bis zur Wade, Pelzsaum, offene Vorderkante, breite Schärpe mit Fransenende"""
    torso(k, c, mt(c), c, mt(c), gurt, w, False); y, r = (.062, .158) if lang else (.1, .142); lat(k, [(r * w, y), (.128 * w, .15), (.1 * w, .235)], c, 8, ph=PI / 8, s=(1, 1, .84), cap=False, m=mt(c)); saum and lat(k, [((r + .006) * w, y - .012), ((r + .004) * w, y + .022)], saum, 8, ph=PI / 8, s=(1, 1, .84), cap=False)
    z = lambda q: q * math.cos(PI / 8) * w * .84 + .003; futter and k.add([(-.007, .235, z(.1)), (-.03, y + .022, z(r)), (.03, y + .022, z(r)), (.007, .235, z(.1))], [(0, 1, 2, 3)], futter, mt(futter), jit=0); litze and litzen(k, litze, 4, w); gurt and two(k, [(-.075, .24, .083 * w), (-.04, .24, .089 * w), (-.045, .115, .121 * w), (-.09, .125, .108 * w)], [(0, 1, 2, 3)], gurt, mt(gurt))
def pelzkragen(k, c=PZ, r=.112): kragen(k, c, r, .392, .45, 7)
def rubacha(k, c=T, w=1., gurt=RO, borte=WE):
    """Russisches Hemd: seitlicher Schlitz, gestickter Saum und Kragen, Strick als Gürtel"""
    torso(k, c, mt(c), c, mt(c), gurt, w, False); lat(k, [(.136 * w, .108), (.133 * w, .136)], borte, 8, s=(1, 1, .82), cap=False, m=mt(borte)); k.add([(.018, .3, .083 * w), (.034, .3, .082 * w), (.034, .42, .073 * w), (.018, .42, .073 * w)], [(0, 1, 2, 3)], borte, mt(borte), jit=0); lat(k, [(.075, .412), (.06, .442)], borte, 8, s=(1, 1, .84), cap=False, m=mt(borte))
def ketten(k, w=1.05, c=ST2, lang=True):
    """Ringpanzer: dunkle und helle Reihe, kurzer Schoß"""
    lat(k, ([(.132 * w, .15)] if lang else []) + [(.106 * w, .235), (.106 * w, .32), (.103 * w, .39), (.066, .428)], [tint(c, .9), c, tint(c, .88), c], 8, ph=PI / 8, s=(1, 1, .82), cap=False)
def panzer32(k, w=1.06, c=ST, zier=GO):
    """Spiegelpanzer: Ringgeflecht mit runder Brustscheibe und Platten"""
    ketten(k, w); k.cyl(c, (0, .335, .088 * w), .05, .016, 7, 1, (PI / 2, 0, 0)); k.box(zier, (0, .335, .1 * w), (.026, .026, .012), (0, 0, PI / 4), b=0); schulter(k, c, (.06, .04, .066), w)
def schuppen(k, w=1.05, c=ST, c2=ST2, saum=T):
    """Lamellenpanzer aus Plättchenreihen mit Schoß in Spielerfarbe"""
    ringe(k, c, c2, 3, w); lappen(k, c2, 7, w, .075, .0, .24); schulter(k, c, (.06, .04, .066), w)
    k.box(GO, (0, .33, .088 * w), (.03, .03, .01), (0, 0, PI / 4), b=0)
def patronen(k, w=1.):
    """Zwölf Apostel: Pulverholzer am Riemen"""
    strap(k, 1, LE, .026, .4, .235, .004); [lat(k, [(.013, 0), (.013, .046)], HO, 5, (x, .292 + x * .7, .1 * w), cap=RO) for x in (-.05, -.018, .014, .046)]
def umhang(k, c=T, b=.3, r=.135, spange=GO): cape(k, c, mt(c), b, r, flare=1.4); k.ball(spange, (.07, .42, .07), .02, 0)
# ---------- Schilde und Waffen ----------
def tschild(k, p, ry, s=1., art=1, c=T, z=GO, rand=ST): tropfen(k, p, ry, .118 * s, .215 * s, c, rand, z, art)
def roter_rund(k, p, ry, r=.115): rund(k, p, ry, r, (T, WE), ST, GO, 10, .03)
def streitaxt(k, H): axt(k, H, .3, 0xd3d8de, HO, .5, 1.05)
def schwert32(k, H, L=.36): swordw(k, H, L, .036, KL, GO, .5)
def rogatina(k, H, L=1.0, s=1.):
    """Bärenspieß: breites Lorbeerblatt mit Knebel"""
    b, a = schaft(k, H, L, -.25, HO, .014, .1); klinge_(k, b, a, [(-.013, -.03), (.013, -.03), (.038 * s, .05), (.03 * s, .12), (0, .22 * s), (-.03 * s, .12), (-.038 * s, .05)], KL, .016); k.box(ST2, (b[0], b[1] - .04, b[2] - .004), (.09, .014, .014), b=0); k.cyl(T, (b[0], b[1] - .1, b[2] - .01), .022, .05, 5, m='t')
def lanze32(k, H, L=1.15): spearw(k, H, L, -.28, KL, .013, HO, 1.1); x, y, z = H[0], H[1] - .28 + L, H[2] + (L - .28) * .1; PO.schwalbe(k, (x, y - .04, z), .26, .12, T, WE)
def fahne32(k, H):
    """Große Kriegsfahne: Spielerfarbe mit goldener Sonne, weißer Rand, zwei lange Zungen"""
    x, y, z = mast_(k, H, 1.24, c=HO, knauf=GO); y -= .05; f = lambda u: -.04 * math.sin(u * 6); q = lambda u, v: (x + u, y - .02 - v, z + f(u)); two(k, [q(0, 0), q(.36, .0), q(.36, .37), q(0, .37)], [(0, 1, 2, 3)], T, 't'); two(k, [q(.36, 0), q(.62, .02), q(.36, .2)], [(0, 1, 2)], WE); two(k, [q(.36, .2), q(.62, .38), q(.36, .4)], [(0, 1, 2)], WE); two(k, [q(0, .37), q(.36, .37), q(.36, .4), q(0, .4)], [(0, 1, 2, 3)], WE)
    for e in (0, PI):
        with k.at((x + .18, y - .21, z + f(.18)), e): k.add([(math.sin(i * PI / 8) * (.12 if i % 2 == 0 else .07), math.cos(i * PI / 8) * (.12 if i % 2 == 0 else .07), .034) for i in range(16)], [tuple(reversed(range(16)))], GO, jit=0)
def horn32(k, H): k.tube(WE, [(H[0], H[1], H[2] - .02), (H[0], H[1] + .02, H[2] + .09), (H[0], H[1] + .1, H[2] + .18)], [.012, .022, .04], 6); k.cyl(GO, (H[0], H[1] + .02, H[2] + .09), .028, .02, 6, 1, (1.1, 0, 0))
def stab32(k, H): x, y, z = stab_(k, H, .66, c=HO); licht(k, (x, y + .05, z)); k.box(GO, (x, y - .02, z), (.12, .016, .016), b=0); k.box(GO, (x, y - .055, z), (.07, .014, .014), b=0); k.cyl(T, (x, y - .11, z), .021, .045, 5, m='t')
def bombe32(k, H): lat(k, [(.03, -.07), (.058, -.03), (.05, .015), (.024, .035)], [0x4a4f56, T, 0x4a4f56], 7, (H[0], H[1], H[2] + .045), cap=0xc9b07a); k.ball(0xffb04a, (H[0], H[1] + .05, H[2] + .045), .024, 0, m='g')
# ---------- Reittier ----------
def decke32(k, lang=False, saum=GO):
    """Schabracke, hinten höher und breiter als LANG aus tracht.py, damit das Hinterteil nicht durchsticht"""
    if not lang: return decke(k, [(-.22, .118), (.13, .124)], .32, T, saum, None)
    k.st.append(k.st[-1] @ Matrix.Diagonal((1, 1.055, 1, 1))); decke(k, [(-.33, .118), (-.24, .143), (-.1, .138), (.0, .131), (.18, .138), (.305, .102)], .215, T, saum, None); k.st.pop()
def ross32(k, c=0x8a5a34, mane=0x2a1d16, lang=False, saum=GO, **kw):
    pferd(k, c, mane, maehne=kw.pop('maehne', 'voll'), **kw); decke32(k, lang, saum); zaum(k, RO, GO); None if lang else gurt(k, RO, GO, 3); return SY
bn = lambda c, s=RO, w=1.: lambda k: hose(k, c, s, w, s)                 # Hose in hohen Stiefeln
sw_ = lambda s, c=T, w=1.: a_(c, None, w, stulpe(s, 1.06))
V32 = Volk(32, H32,
    bein={'*': bn(SW, RO), 'worker': bn(CR, 0xc9a86a), 'worker_1': bn(T, RO), 'scout': bn(GRN, LE), 'spear': bn(CR, LE), 'spear_1': bn(GR, RO, 1.03), 'sword': bn(SW, LE), 'sword_1': bn(ST2, RO, 1.05), 'archer': bn(CR, LE), 'archer_1': bn(SW, 0xc9973a), 'xbow': bn(GR, LE), 'healer': bn(SW, SW), 'banner': bn(WE, RO, 1.03), 'gunner': bn(GR, SW, 1.03), 'musk': bn(SW, 0xc9973a, 1.03), 'skirm': bn(0x7a6a4a, LE), 'gren': bn(SW, RO, 1.04), 'keg': bn(GR, LE, 1.04)},
    arm={'*': a_(T), 'worker': sw_(WE), 'worker_1': a_(WE, zier=stulpe(T)), 'scout': sw_(PZ2), 'spear': sw_(LE), 'spear_1': sw_(ST), 'sword': sw_(LE), 'sword_1': a_(ST2, None, 1.05, stulpe(ST, 1.1)), 'archer': sw_(LE), 'archer_1': sw_(GO), 'xbow': sw_(ST2), 'healer': a_(SW, zier=stulpe(T)), 'banner': sw_(GO, T, 1.05), 'knight': a_(ST2, None, 1.05, stulpe(GO, 1.1)), 'rider': sw_(PZ), 'rider_1': a_(ST2, None, 1.03, stulpe(T, 1.06)),
         'gunner': a_(WE, zier=stulpe(T)), 'musk': sw_(WE), 'skirm': sw_(PZ2), 'gren': sw_(LE, T, 1.06), 'keg': sw_(CR, T, 1.05), 'drag': sw_(WE)},
    rumpf={'*': lambda k: kaftan(k), 'worker': lambda k: rubacha(k), 'worker_1': lambda k: (torso(k, WE, 'v', T, 't', RO, .98, True), k.add([(-.045, .25, .083), (.045, .25, .083), (.04, .37, .075), (-.04, .37, .075)], [(0, 1, 2, 3)], T, 't', jit=0), [k.add([(s * .03, .36, .078), (s * .05, .36, .077), (s * .055, .43, .06), (s * .035, .43, .062)], [(0, 1, 2, 3)[::s]], T, 't', jit=0) for s in (1, -1)], lat(k, [(.156, .02), (.15, .055)], GO, 8, s=(1, 1, .82), cap=False), schuerze(k, WE, .1, .15, .08, .135)),
           'scout': lambda k: (kaftan(k, T, .98, LE, WE, PZ2, False), strap(k, 1, LE, .02)), 'spear': lambda k: (rubacha(k, T, 1.02, LE, WE), k.box(PZ2, (0, .345, -.085), (.17, .15, .03), b=0)), 'spear_1': lambda k: (kaftan(k, T, 1.0, LE, None, None, False, None), ketten(k, 1.06, ST2, False)),
           'sword': lambda k: (kaftan(k, T, 1.02, LE, WE, None, False), pelzkragen(k, PZ2)), 'sword_1': lambda k: (kaftan(k, T, 1.03, LE, None, GO, True, None), schuppen(k, 1.06)), 'archer': lambda k: (kaftan(k, T, .98, LE, None, WE, False), strap(k, 1, LE, .022)), 'archer_1': lambda k: (kaftan(k, T, 1., GO, GO, PZ, True), pelzkragen(k, PZ)),
           'xbow': lambda k: (kaftan(k, T, 1.01, LE, None, None, False), ketten(k, 1.04, ST2, False)), 'healer': lambda k: (torso(k, T, 't', T, 't', ROPE, 1.03, True), k.box(SW, (0, .05, .131), (.06, .22, .012), (-.14, 0, 0), b=0), k.box(SW, (0, .262, .082), (.06, .14, .012), b=0), k.box(GO, (0, .3, .092), (.012, .06, .008), b=0), k.box(GO, (0, .335, .092), (.036, .012, .008), b=0)), 'banner': lambda k: (kaftan(k, T, 1.05, GO, GO, PZ), pelzkragen(k, PZ, .125)),
           'knight': lambda k: (kaftan(k, T, 1.05, RO, None, GO, False, None), panzer32(k, 1.08)), 'rider': lambda k: (kaftan(k, T, 1., RO, WE, PZ, False), pelzkragen(k, PZ)), 'rider_1': lambda k: (kaftan(k, T, 1.02, RO, None, WE, False, None), schuppen(k, 1.05)),
           'gunner': lambda k: (rubacha(k, T, 1.03, SW, GO), schuerze(k, LE, .12, .15, .11, .118), tasche(k, SW, -1)), 'musk': lambda k: (kaftan(k, T, 1.02, WE, WE, None), patronen(k)), 'skirm': lambda k: (kaftan(k, T, .99, LE, None, PZ2, False), pelzkragen(k, PZ2, .12), strap(k, 1, LE, .024)), 'gren': lambda k: (kaftan(k, T, 1.05, LE, None, PZ, False), strap(k, -1, LE, .034), tasche(k, LE, -1), [lat(k, [(.02, 0), (.032, .028), (.014, .05)], 0x4a4f56, 6, (x, .175, .125), cap=0xc9b07a) for x in (-.05, .03)]), 'drag': lambda k: (kaftan(k, T, 1.01, RO, WE, None, False), strap(k, 1, WE, .028)), 'keg': lambda k: (rubacha(k, T, 1.05, LE, WE), schuerze(k, LE, .13, .18, .1, .13))},
    kopf={'*': lambda k: pelzhut(k), 'worker': lambda k: (kopf32(k, HA32, .06), krempe(k, .555, .13, 0x9a8a6a, RO, .1, .09, None, 8, -.01)), 'worker_1': lambda k: kokoschnik(k), 'scout': lambda k: pelzhut(k, T, PZ2, .66, .0), 'spear': lambda k: pelzhut(k, 0x9a8a6a, PZ2, .65, .06), 'spear_1': lambda k: spitzhelm(k, ST2, ST, ST2, None, .05, .08), 'sword': lambda k: pelzhut(k, T, PZ, .66, .07, 0x8a4a24), 'sword_1': lambda k: spitzhelm(k, ST, GO, ST2, T, .06),
          'archer': lambda k: pelzhut(k, T, 0x8a6a48, .65, .04), 'archer_1': lambda k: pelzhut(k, T, PZ, .71, .05, HA32, GO), 'xbow': lambda k: spitzhelm(k, ST2, LE, T, None, .04, .06), 'healer': lambda k: kapuze32(k), 'banner': lambda k: pelzhut(k, T, PZ, .73, .08, 0x8a5a34, GO), 'knight': lambda k: spitzhelm(k, ST, GO, ST2, T, .05, .2), 'rider': lambda k: papacha(k, 0x5a4436, T, .665, .0, 0x8a5a34), 'rider_1': lambda k: spitzhelm(k, ST, ST2, T, T, .05, .14),
          'gunner': lambda k: pelzhut(k, SW, 0x4a3a30, .64, .07, 0x5a3a22), 'musk': lambda k: pelzhut(k, T, PZ, .69, .055), 'skirm': lambda k: (pelzhut(k, T, PZ, .635, .06), k.tube(PZ2, [(.05, .6, -.09), (.08, .5, -.125), (.06, .41, -.13)], [.018, .026, .008], 4)), 'gren': lambda k: pelzhut(k, T, 0x8a6a48, .7, .05, 0x5a3a22, WE), 'drag': lambda k: papacha(k, 0xd9d2c4, T, .66, 0, HA32), 'keg': lambda k: (kopf32(k, 0x5a3a22, .07), glocke(k, [(.097, .55), (.099, .595), (.06, .635), (0, .64)], [LE, T, T], 8))},
    ruecken={'*': lambda k: None, 'worker_1': lambda k: None, 'worker': lambda k: ruecklast(k, 0xc9a86a, (.17, .18, .07), .27), 'scout': lambda k: umhang(k, T, .26, .12), 'archer': lambda k: quiver(k, 4), 'archer_1': lambda k: (quiver(k, 5), saber(k, s=.85)), 'xbow': lambda k: None, 'sword': lambda k: None, 'sword_1': lambda k: umhang(k, T, .3, .13), 'knight': lambda k: umhang(k, T, .27, .13), 'banner': lambda k: umhang(k, T, .3, .14), 'skirm': lambda k: (horn_(k), ruecklast(k, PZ, (.15, .14, .06), .25)), 'gunner': lambda k: horn_(k), 'musk': lambda k: saber(k, s=.85), 'drag': lambda k: saber(k, s=.9)},
    schild={'*': lambda k, p, ry: tschild(k, p, ry, .9), 'spear': lambda k, p, ry: roter_rund(k, p, -.35, .125), 'spear_1': lambda k, p, ry: tschild(k, p, -.35, 1., 0, T, WE), 'sword': lambda k, p, ry: roter_rund(k, p, -.3, .125), 'sword_1': lambda k, p, ry: tschild(k, p, -.3, 1.05, 1), 'rider': lambda k, p, ry: roter_rund(k, p, ry, .095), 'rider_1': lambda k, p, ry: tschild(k, p, ry, .88, 0, T, WE)},
    speer={'*': rogatina, 'spear_1': lambda k, H: rogatina(k, H, 1.1, 1.2), 'rider': lambda k, H: spearw(k, H, 1.1, -.28, KL, .012, HO, 1.05), 'rider_1': lanze32}, klinge={'*': streitaxt, 'sword_1': schwert32}, lanze=lambda k, H: lanze32(k, H, 1.3),
    bogen=dict(L=.3, wood=0x8a4a2a, rec=True, tip=GO), armbrust=armbrust27, signal=horn32, stab=stab32, linke={'healer': kraut27, '*': lambda k, H: None}, fahne=fahne32, bombe=bombe32,
    gewehr={'gunner': dict(L=.52, r=.025, lunte=True, stock=HO, metal=0xb8863c), 'musk': dict(L=.74, r=.0155, lunte=True, stock=LE), 'skirm': dict(L=.84, r=.012, stock=HO), 'drag': dict(L=.46, r=.015, stock=LE)},
    fass=lambda k: (lat(k, [(.1, 0), (.122, .07), (.122, .15), (.1, .22)], [HO, T, HO], 9, cap=0x5a3c24), funke(k, LUNTE)),
    ross={'*': ross32, 'scout': lambda k: ross32(k, 0xc9a878, 0x5a4030, saum=WE, maehne='lang'), 'rider': lambda k: ross32(k, 0x8a5a38, 0x2a1d16, saum=PZ), 'rider_1': lambda k: ross32(k, 0xb9b2a8, 0x6a6460, saum=WE), 'knight': lambda k: ross32(k, 0xe8e2d6, 0xb9ad98, True), 'drag': lambda k: ross32(k, 0x5a3a28, 0x1c1512, saum=WE)},
    sitz={'*': (SW, RO), 'scout': (GRN, LE), 'rider': (RO, LE), 'rider_1': (GR, RO), 'knight': (ST2, RO), 'drag': (GR, SW)})
G32 = [globals(), PO.__dict__]
# ====================================================================== eigene Einheit: Strelize
def rock32(k):
    """Strelizenrock: bodenlang, Litzen mit Knöpfen über die ganze Brust, Aufschläge, Patronenriemen"""
    kaftan(k, T, 1.06, WE, GO, WE); patronen(k, 1.05); lat(k, [(.092, .4), (.066, .452)], WE, 8, s=(1, 1, .86), cap=False)
STRELIZE = dict(rumpf=lambda k: rock32(k), kopf=lambda k: pelzhut(k, T, PZ, .72, .06, 0x8a5a34, GO), arm=a_(T, None, 1.05, stulpe(WE, 1.1)), bein=bn(SW, 0xc9973a, 1.05), gewehr=dict(L=.76, r=.0165, lunte=True, stock=LE))
def u_f32(k): sparsam(figur(Neu(V32, None, **STRELIZE, ruecken=lambda k: (berdysch_ruecken(k), saber(k, s=.85))), 'musk'), G32)(k)
def u_f32_1(k): sparsam(zwei(Neu(V32, None, **STRELIZE, ruecken=lambda k: (muskete_ruecken(k), saber(k, s=.85)), speer=lambda k, H: berdysch(k, H, 1.0, -.26, 1.25)), 'spear', oben=.02), G32)(k)      # im Nahkampf: Muskete auf dem Rücken, Bardiche in beiden Händen
def g32(k): pelzhut(k, T, WE, .76, .05, HA32, GO); k.box(GO, (0, .66, .07), (.05, .055, .012), (-.45, 0, PI / 4), b=0)      # Leibgarde: hohe Mütze mit weißem Pelz und Goldschild
def eine32(r): return sparsam(figur(V32, r), G32)
ALL = {n: U(eine32(r)) for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f32{'_1' if r.endswith('_1') else ''}"]} | {'u_f32': U(u_f32), 'u_f32_1': U(u_f32_1)} | spaete(V32, g32, ST, GO, G32)
