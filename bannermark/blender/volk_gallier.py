# Trachten für Volk 34 Gallier aus dem Baukasten tracht.py, dazu die eigene Einheit Streitwagen (u_f34 mit Lenker und Krieger, u_f34_1 nur mit Lenker) und die Truppen der späten Zeit (guard, rep, cuir).
# Karierte Hosen und Mäntel in Spielerfarbe, Hemden mit Fadenmuster, Kettenhemden, Bronzehelme mit Flügeln, Eber oder Rad, Torques, lange Schnurrbärte, gekalktes Haar, ovale Langschilde mit Spindelbuckel, lange Schwerter.
from volk_imm import *
from neuvolk import spaete, sparsam
import tracht as TR
H34, BLO, ROTH, KAST = 0xf0c49e, 0xd9a748, 0xb8602a, 0x7a4a28
WEIS, KREM, OCK, GRU, BRA, DUN, EIS, EIS2, LED34, HOL34, GRA = 0xf6f0e0, 0xe4d3ac, 0xc98a3c, 0x5f7f42, 0x6b472e, 0x3a2a20, 0xb8c0c8, 0x8b939b, 0x7a4f30, 0x8a5c36, 0x8e8a80
BR, BR2, KL = 0xd9963a, 0xf0bd5e, 0xe2e7ec
# ---------- Kopf ----------
def schnauz(k, c=BLO):
    """Langer hängender Schnurrbart"""
    k.box(c, (0, .49, .082), (.056, .016, .018), b=0); [two(k, [(q * .018, .503, .09), (q * .045, .497, .082), (q * .05, .44, .076), (q * .034, .447, .086)], [(0, 1, 2, 3)], c) for q in (1, -1)]
def kopf34(k, c=BLO, bart_=True, lang=True):
    head(k, H34, c, hairs=False); k.ball(c, (0, .505, -.03), (.087, .064, .064), 0, 0, (0, 0, 0)); lang and two(k, [(-.07, .5, -.06), (.07, .5, -.06), (.062, .405, -.105), (0, .385, -.12), (-.062, .405, -.105)], [(0, 1, 2, 3, 4)], c); bart_ and schnauz(k, c)
def kalkhaar(k, c=0xe9d49a, bart_=ROTH):
    """Mit Kalkwasser nach hinten gestrichene, abstehende Mähne"""
    head(k, H34, c, hairs=False); k.ball(c, (0, .545, -.02), (.092, .056, .078), 0, 0, (0, 0, 0)); [k.cone(c, (x, y, z), .062, l, 5, (r, 0, -x * 4)) for x, y, z, l, r in ((0, .575, -.03, .17, -1.55), (.05, .555, -.03, .15, -1.75), (-.05, .555, -.03, .15, -1.75), (0, .53, -.06, .15, -2.0))]; bart_ and schnauz(k, bart_)
def binde34(k, c=BLO, band=T): kopf34(k, c); lat(k, [(.096, .556), (.097, .59)], band, 8, (0, 0, -.006), cap=False, m=mt(band)); k.ball(c, (0, .575, -.012), (.084, .045, .08), 0, 0, (0, 0, 0)); two(k, [(.015, .58, -.095), (.045, .575, -.09), (.065, .46, -.13), (.03, .465, -.135)], [(0, 1, 2, 3)], band, mt(band))
def fluegel(k, C=(WEIS, T), y=.58, h=.2, x=.092):
    """Breite Flügel zu beiden Seiten des Helms, schräg nach vorn gedreht, damit man sie von vorn und von der Seite erkennt"""
    for q in (1, -1):
        for i, c in enumerate(C):
            H = h * (1 - i * .3); o = i * .045; P = [(x - .004, y - .02, .02), (x + .03 + o, y + H * .3, .012 - o), (x + .062 + o, y + H * .75, -.01 - o), (x + .055 + o, y + H, -.03 - o), (x + .014 + o * .8, y + H * .72, -.022 - o * .8), (x - .006, y + H * .2, -.02 - o)]; two(k, [(q * a, b, e) for a, b, e in P], [(0, 1, 2, 3, 4, 5)], c, mt(c))
        k.box(BR2, (q * (x + .004), y - .018, .004), (.022, .036, .036), b=0)
def helm34(k, c=BR, zier='knauf', haar=BLO, wangen=True, ring=BR2):
    """Glockenhelm mit Nackenschirm und Wangenklappen; zier: knauf, fluegel, eber, rad, busch"""
    kopf34(k, haar); glocke(k, [(.106, .543), (.106, .565), (.095, .62), (.05, .672), (0, .69)], [ring, c, c, tint(c, 1.06)], 8); two(k, [(-.09, .552, -.045), (.09, .552, -.045), (.08, .53, -.135), (-.08, .53, -.135)], [(0, 1, 2, 3)], c)
    if wangen: [two(k, [(q * .1, .553, .045), (q * .1, .553, -.015), (q * .088, .465, .015), (q * .08, .462, .05)], [(0, 1, 2, 3)], c) for q in (1, -1)]
    if zier == 'knauf': lat(k, [(.02, .685), (.014, .71), (.028, .73), (0, .75)], ring, 6, (0, 0, -.004))
    elif zier == 'busch': k.rod(BR2, (0, .68, -.004), (0, .73, -.004), .013, 4); busch(k, (0, .71, -.004), .15, .05, T)
    elif zier == 'fluegel': fluegel(k); k.ball(ring, (0, .695, -.004), .02, 0)
    elif zier == 'eber': eber34(k, (0, .685, -.01), .27, ring, .034)
    elif zier == 'rad': k.rod(BR2, (0, .68, -.004), (0, .72, -.004), .013, 4); [k.beam(ring, (0, .79 + math.sin(a) * .065, math.cos(a) * .065), (0, .79 + math.sin(b) * .065, math.cos(b) * .065), .02, .018, 0) for a, b in [(i / 7 * TAU, (i + 1) / 7 * TAU) for i in range(7)]]; k.beam(ring, (0, .73, 0), (0, .85, 0), .014, .014, 0); k.beam(ring, (0, .79, -.06), (0, .79, .06), .014, .014, 0)
def eber34(k, p, s=.3, c=BR, w=.028):
    """Bronzener Eber, Blick nach vorn"""
    k.st.append(k.st[-1] @ Matrix.Translation(p) @ Matrix.Scale(s, 4)); plate(k, [(.72, .3), (.66, .42), (.42, .55), (.34, .72), (.22, .64), (.08, .76), (-.06, .64), (-.2, .7), (-.42, .56), (-.5, .36), (-.44, .0), (-.3, .0), (-.24, .24), (.16, .24), (.2, .0), (.34, .0), (.4, .24)], w / s, c); k.st.pop()
from mathutils import Matrix
def kapuze34(k, c=T, saum=None, zipfel=True): kopf34(k, BLO, False, False); nackentuch(k, c, .6, .2, .088, .125, .02, 6, .62); lat(k, [(.099, .57), (.09, .615), (.05, .65), (0, .67)], c, 8, (0, 0, -.012), PI / 8, cap=False, m=mt(c)); kragen(k, c, .148, .345, .44, 8, saum); zipfel and k.cone(c, (0, .63, -.045), .045, .12, 5, (-1.2, 0, 0), m=mt(c))
def druide_kopf(k, bart_=0xe8e2d6):
    """Weißes Haar, langer Bart, Eichenkranz"""
    kopf34(k, bart_, False); two(k, [(0, .45, .1), (-.056, .474, .06), (-.05, .385, .125), (0, .29, .165), (.05, .385, .125), (.056, .474, .06)], [(0, i, i + 1) for i in range(1, 5)] + [(0, 5, 1)], bart_); k.box(bart_, (0, .492, .08), (.066, .02, .016), b=0); k.ball(bart_, (0, .575, -.012), (.084, .042, .08), 0, 0, (0, 0, 0)); [two(k, [(math.sin(a - .3) * .094, .572 + .02 * math.cos(a), math.cos(a - .3) * .094 - .012), (math.sin(a) * .1, .562 + .02 * math.cos(a), math.cos(a) * .1 - .012), (math.sin(a + .3) * .098, .58 + .02 * math.cos(a), math.cos(a + .3) * .098 - .012), (math.sin(a) * .106, .608 + .02 * math.cos(a), math.cos(a) * .106 - .012)], [(0, 1, 2, 3)], 0x6f9a3a if i % 2 else 0x8ab54a) for i, a in enumerate([i / 9 * TAU for i in range(9)])]; lat(k, [(.095, .566), (.095, .586)], 0x5f8a34, 9, (0, 0, -.012), cap=False)
# ---------- Rumpf ----------
def torques(k, c=BR2): k.tube(c, [(-.055, .45, .0), (-.045, .432, .06), (0, .424, .084), (.045, .432, .06), (.055, .45, .0)], .013, 3)
def karo34(k, c2=KREM, w=1., y0=.15, rock=True):
    """Fadenmuster: Längs- und Querfäden auf Brust und Rock, vorn und hinten"""
    for i in range(8):
        a = (i + .5) / 8 * TAU; q = lambda d, r, y: (math.sin(a + d) * r * w, y, math.cos(a + d) * r * w * .82); k.add([q(-.07, .1, .25), q(.07, .1, .25), q(.07, .103, .41), q(-.07, .103, .41)], [(0, 1, 2, 3)], c2, mt(c2), jit=0); rock and k.add([q(-.06, .14, y0), q(.06, .14, y0), q(.06, .104, .23), q(-.06, .104, .23)], [(0, 1, 2, 3)], c2, mt(c2), jit=0)
def hemd(k, c=T, rock=None, gurt=LED34, w=1., saum=KREM, faden=None, lang=False):
    """Gegürtetes Hemd mit Saumborte"""
    rock = rock or c; y = .1 if lang else .145; lat(k, [(.144 * w, y), (.139 * w, y + .024), (.1 * w, .23)], [saum, rock], 8, s=(1, 1, .82), cap=False); k.box(rock, (0, .125, 0), (.075 * w, .06, .085), b=0, m=mt(rock)); lat(k, [(.103 * w, .22), (.103 * w, .25)], gurt, 8, s=(1, 1, .8), cap=False, m=mt(gurt)); lat(k, [(.097 * w, .246), (.101 * w, .33), (.099 * w, .414), (.05 * w, .442)], c, 8, s=(1, 1, .78), m=mt(c)); faden and karo34(k, faden, w); k.add([(-.017, .22, .088 * w), (.017, .22, .088 * w), (.017, .25, .087 * w), (-.017, .25, .087 * w)], [(0, 1, 2, 3)], BR2, jit=0)
def kette(k, w=1.05, c=EIS2, saum=T, schult=True):
    """Kettenhemd mit Saum und Gürtel, Schulterdoppelung mit Bronzeschließe"""
    lat(k, [(.111 * w, .222), (.111 * w, .25)], BR, 8, s=(1, 1, .84), cap=False); k.box(saum, (0, .125, 0), (.075 * w, .06, .085), b=0, m=mt(saum))
    lat(k, [(.134 * w, .165), (.106 * w, .225)], c, 8, s=(1, 1, .84), cap=False); lat(k, [(.138 * w, .15), (.134 * w, .17)], saum, 8, s=(1, 1, .84), cap=False, m=mt(saum)); lat(k, [(.104 * w, .245), (.108 * w, .33), (.105 * w, .412), (.055 * w, .445)], [c, tint(c, 1.1), c], 8, s=(1, 1, .82), m='v')
    if schult: lat(k, [(.135 * w, .37), (.12 * w, .415), (.06, .448)], saum, 8, s=(1, 1, .84), cap=False, m=mt(saum)); k.beam(BR2, (-.045, .372, .098 * w), (.045, .372, .098 * w), .016, .012, 0)
def zeichen34(k, y=.32, z=.092, r=.04, c=BR2): k.cyl(c, (0, y, z - .006), r, .012, 8, 1, (PI / 2, 0, 0)); k.cyl(T, (0, y, z + .002), r * .55, .012, 6, 1, (PI / 2, 0, 0), m='t')
def dolch(k, s=-1): k.rod(DUN, (s * .118, .13, .05), (s * .11, .225, .06), .014, 4, 1.2); k.ball(BR2, (s * .109, .245, .062), .016, 0)
def scheide(k, s=1): k.rod(BRA, (s * .135, .02, -.1), (s * .12, .24, .02), .016, 4); k.ball(BR2, (s * .135, .015, -.103), .02, 0); k.rod(BR, (s * .12, .24, .02), (s * .117, .29, .045), .012, 4)
def sagum(k, c=T, l=.34, w=.135, faden=KREM, flare=1.55, fibel=True):
    """Karierter Wollmantel mit Fibel auf der Schulter"""
    cape(k, c, mt(c), l, w, flare=flare); P = lambda u, q: (lambda f, b: (u * w * f, .415 - l * q, -.055 - b - .007 - .023 * (1 - abs(u))))(.85 + (flare - .85) * q, -.012 + .097 * q)
    if faden: [k.add([P(-1, q - .022), P(1, q - .022), P(1, q + .022), P(-1, q + .022), P(0, q - .022), P(0, q + .022)], [(0, 4, 5, 3), (4, 1, 2, 5)], faden, mt(faden), jit=0) for q in (.4, .8)]; [k.add([P(u - .05, .06), P(u + .05, .06), P(u + .05, .97), P(u - .05, .97)], [(0, 1, 2, 3)], faden, mt(faden), jit=0) for u in (-.55, .55)]
    lat(k, [(.145, .355), (.13, .405), (.066, .445)], c, 8, ph=PI / 8, s=(1, 1, .86), cap=False, m=mt(c)); fibel and k.box(BR2, (.06, .39, .096), (.032, .032, .012), (0, .4, .78), b=0)
# ---------- Arme und Beine ----------
def reif(c=BR2, w=1.): return lambda k, s, E, H: (lambda q: k.rod(c, q * .5, q * .72, .046 * w, 5, 1.))(V3(E))
def beide(*Z): return lambda k, s, E, H: [z(k, s, E, H) for z in Z]
def karohose(k, c=T, c2=KREM, schuh=LED34, w=1., c3=None):
    """Weite karierte Hose (bracae), an der Wade gebunden; beide Beine gleich gebaut"""
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * .052, HIP, 0)):
            k.rod(c, (0, -.1, 0), (0, .015, 0), .049 * w, 5, .95, m=mt(c), jit=0); k.rod(c3 or c, (0, -.17, 0), (0, -.085, 0), .035, 5, 1.2, m=mt(c3 or c), jit=0); k.box(schuh, (0, -.19, .018), (.068, .042, .112), b=0, jit=0)
            c2 and [lat(k, [(r * w, y), (r * w, y + .016)], c2, 6, cap=False, m=mt(c2), jit=0) for y, r in ((-.04, .052), (-.092, .053))]
# ---------- Waffen und Schilde ----------
def lschild(k, p, ry, c=T, s=1., rand=BR, muster=KREM, w=.105, h=.215):
    """Ovaler Langschild: Mittelrippe, Spindelbuckel, zwei Bögen als Muster"""
    form(k, p, ry, OVAL(w * s, h * s, 10), c, rand, 1.09, .03, c)
    with k.at(p, ry, s): [k.beam(BR2, (0, q * h * .86, .008), (0, 0, .034), .018, .014, 0) for q in (1, -1)]; k.cone(BR2, (0, 0, .018), .036, .035, 5, (PI / 2, 0, 0)); muster and [k.add([(math.cos(i / 6 * TAU) * w * .42, y * h + math.sin(i / 6 * TAU) * w * .42, .0245) for i in range(6)], [tuple(range(6))], muster, mt(muster), jit=0) for y in (.52, -.52)]; muster and [k.add([(math.cos(i / 3 * TAU + .5) * w * .22, y * h + math.sin(i / 3 * TAU + .5) * w * .22, .028) for i in range(3)], [(0, 1, 2)], c, mt(c), jit=0) for y in (.52, -.52)]
def kschild(k, p, ry, r=.115): rund(k, p, ry, r, (T, T, KREM), BR, BR2, 9, .025, 1.1)
def speer34(k, H, L=1.02, big=1.2, low=-.24):
    """Speer mit breitem Lorbeerblatt und gebundenem Tuch"""
    b, a = schaft(k, H, L, low, HOL34, .0125); klinge_(k, b, a, [(-.01, -.04), (.01, -.04), (.034 * big, .03 * big), (.022 * big, .09 * big), (0, .19 * big), (-.022 * big, .09 * big), (-.034 * big, .03 * big)], KL, .013); k.cyl(BR2, (b[0], b[1] - .05, b[2] - .005), .018, .035, 5); k.cyl(T, (b[0], b[1] - .11, b[2] - .011), .02, .06, 5, m='t')
def lschwert(k, H, L=.42, w=.038): swordw(k, H, L, w, KL, BR2, .45)
def fahne34(k, H):
    """Ebersignum mit kariertem Tuch"""
    x, y, z = mast_(k, H, 1.2, c=HOL34, knauf=None); k.st.append(k.st[-1] @ Matrix.Translation((x, y - .085, z)) @ Matrix.Rotation(PI / 2, 4, 'Y')); eber34(k, (0, 0, 0), .34, BR, .045); k.st.pop(); tuch(k, x, y - .1, z, .34, .42, 'schwalbe', T, None, KREM); k.rod(BR, (x - .19, y - .1, z + .03), (x + .19, y - .1, z + .03), .013, 4)
    for e in (.028, -.028): [k.add([(x + a - .012, y - .15, z + .062 + e), (x + a + .012, y - .15, z + .062 + e), (x + a + .012, y - .46, z + .075 + e), (x + a - .012, y - .46, z + .075 + e)], [(0, 1, 2, 3), (3, 2, 1, 0)], KREM, jit=0) for a in (-.085, .085)]
def horn34(k, H): k.tube(0xe6d6b4, [(H[0], H[1] - .02, H[2] - .02), (H[0] + .005, H[1], H[2] + .08), (H[0] + .01, H[1] + .07, H[2] + .17), (H[0] + .015, H[1] + .17, H[2] + .2)], [.012, .024, .038, .056], 6); k.cyl(BR, (H[0] + .015, H[1] + .16, H[2] + .197), .06, .02, 6); two(k, [(H[0] + .005, H[1] - .01, H[2] + .06), (H[0] + .01, H[1] + .05, H[2] + .15), (H[0] + .01, H[1] - .1, H[2] + .13)], [(0, 1, 2)], T, 't')
def stab34(k, H): x, y, z = stab_(k, H, .66, c=HOL34); licht(k, (x, y + .055, z)); [two(k, [(x, y - .06, z), (x + q * .065, y + .0, z), (x + q * .06, y + .1, z), (x + q * .045, y + .02, z)], [(0, 1, 2, 3)], 0x7fae3f) for q in (1, -1)]; k.cyl(T, (x, y - .11, z), .021, .06, 5, m='t')
def sichel(k, H): k.rod(HOL34, (H[0], H[1] - .06, H[2]), (H[0], H[1] + .065, H[2] + .03), .012, 4); two(k, [(H[0], H[1] + .04, H[2] + .02), (H[0] - .03, H[1] + .13, H[2] + .05), (H[0] - .1, H[1] + .13, H[2] + .09), (H[0] - .14, H[1] + .06, H[2] + .12), (H[0] - .085, H[1] + .095, H[2] + .085), (H[0] - .035, H[1] + .09, H[2] + .05)], [(0, 1, 5), (1, 2, 4, 5), (2, 3, 4)], BR2)
def topf34(k, H): lat(k, [(.03, -.075), (.062, -.03), (.055, .015), (.03, .035), (.038, .05)], [0xb5673a, T, 0xb5673a, 0xb5673a], 8, (H[0], H[1], H[2] + .045), cap=0x2a1c18); k.ball(0xffb04a, (H[0], H[1] + .065, H[2] + .045), .026, 0, m='g')
def koecher34(k, n=4): k.box(LED34, (.045, .2, -.115), (.085, .2, .05), (0, 0, -.3), b=0); k.box(T, (.073, .285, -.115), (.095, .032, .058), (0, 0, -.3), b=0, m='t'); [k.box(WEIS, (.078 + i * .02, .372, -.115), (.013, .095, .012), (0, 0, -.3), b=0) for i in range(n)]
def ross34(k, c=0x8a5a34, mane=0x2a1d16, lang=False, **kw):
    pferd(k, c, mane, maehne='kurz', dick=.94 if lang else 1.04, **kw); Z = LANG if lang else SATTEL
    decke(k, Z, .24 if lang else .34, T, KREM, T if not lang else None)
    zaum(k, LED34, BR2); lang and [two(k, [(q * .172, .36, .15), (q * .168, .4, .18), (q * .164, .44, .15), (q * .168, .4, .12)], [(0, 1, 2, 3)], BR2) for q in (1, -1)]
    return SY
def holzlast(k): [k.rod(tint(HOL34, .9 + .1 * i), (-.1, .24 + (i // 2) * .055, -.12 - (i % 2) * .05), (.1, .24 + (i // 2) * .055, -.12 - (i % 2) * .05), .028, 5) for i in range(4)]; [k.box(ROPE, (q * .05, .265, -.145), (.012, .13, .12), b=0) for q in (1, -1)]
W34 = lambda k: karo34(k)
V34 = Volk(34, H34,
    bein={'*': lambda k: karohose(k), 'worker': lambda k: karohose(k, BRA, KREM), 'worker_1': lambda k: karohose(k, T, KREM, LED34, 1.), 'spear': lambda k: karohose(k, T, KREM), 'spear_1': lambda k: karohose(k, T, OCK, DUN, 1.04, T), 'sword': lambda k: karohose(k, KREM, T, LED34, 1.03), 'sword_1': lambda k: karohose(k, T, WEIS, DUN, 1.05), 'archer': lambda k: karohose(k, GRU, KREM), 'archer_1': lambda k: karohose(k, T, GRU), 'xbow': lambda k: karohose(k, OCK, T), 'healer': lambda k: hose(k, KREM, LED34), 'banner': lambda k: karohose(k, T, None, DUN, 1.05), 'gunner': lambda k: karohose(k, BRA, OCK), 'musk': lambda k: karohose(k, T, KREM, DUN, 1.02), 'skirm': lambda k: karohose(k, GRU, T), 'gren': lambda k: karohose(k, T, BRA, DUN, 1.03), 'keg': lambda k: karohose(k, BRA, T, DUN, 1.03)},
    arm={'*': a_(T), 'worker': a_(H34, zier=oberarm(KREM)), 'worker_1': a_(KREM, zier=stulpe(T)), 'scout': a_(KREM, zier=stulpe(LED34)), 'spear': a_(KREM, zier=stulpe(T)), 'spear_1': a_(T, None, 1.02, reif()), 'sword': a_(H34, None, 1.05, beide(reif(), stulpe(LED34))), 'sword_1': a_(T, None, 1.05, stulpe(BR)), 'archer': a_(GRU, zier=stulpe(LED34)), 'archer_1': a_(T, zier=stulpe(LED34)), 'xbow': a_(OCK, zier=stulpe(T)), 'healer': a_(WEIS), 'banner': a_(T, None, 1.04, stulpe(KREM)), 'knight': a_(T, None, 1.04, stulpe(BR)), 'rider': a_(KREM, zier=stulpe(T)), 'rider_1': a_(T, None, 1.02, reif()),
         'gunner': a_(BRA, zier=stulpe(T)), 'musk': a_(KREM, zier=beide(oberarm(T), stulpe(LED34))), 'skirm': a_(GRU, zier=stulpe(T)), 'gren': a_(KREM, None, 1.04, stulpe(LED34, 1.08)), 'keg': a_(H34, None, 1.06, reif()), 'drag': a_(T, zier=stulpe(BR))},
    rumpf={'*': lambda k: hemd(k), 'worker': lambda k: (hemd(k, T, None, LED34, 1., KREM), schuerze(k, LED34, .12, .13, .1, .122)), 'worker_1': lambda k: (hemd(k, T, None, LED34, 1.02, KREM, KREM), schuerze(k, LED34, .12, .14, .09, .125)), 'scout': lambda k: hemd(k, T, None, LED34, .98),
           'spear': lambda k: (hemd(k, T, None, LED34, 1., KREM, KREM), dolch(k)), 'spear_1': lambda k: (hemd(k, T, None, BR, 1.03, OCK), kette(k, 1.02, EIS2, T, False), scheide(k)), 'sword': lambda k: (lat(k, [(.146, .14), (.142, .165), (.102, .235)], [KREM, T], 8, s=(1, 1, .82), cap=False), k.box(T, (0, .125, 0), (.075, .06, .085), b=0, m='t'), lat(k, [(.105, .222), (.105, .255)], LED34, 8, s=(1, 1, .8), cap=False), lat(k, [(.098, .25), (.104, .34), (.102, .414), (.05, .442)], H34, 8, s=(1, 1, .8)), torques(k), strap(k, 1, T, .04, f=1.04, m='t'), scheide(k)), 'sword_1': lambda k: (hemd(k, T, None, BR, 1.05, WEIS), kette(k, 1.05, EIS, T, False), torques(k), scheide(k)),
           'archer': lambda k: (hemd(k, GRU, T, LED34, .98, KREM), strap(k, -1, LED34, .024)), 'archer_1': lambda k: (hemd(k, T, None, LED34, 1., GRU, GRU), strap(k, -1, DUN, .026)), 'xbow': lambda k: (hemd(k, T, None, LED34, 1.02, OCK), strap(k, 1, LED34, .03), tasche(k, LED34, -1)), 'healer': lambda k: hemd(k, WEIS, None, T, 1.04, T, None, True), 'banner': lambda k: hemd(k, T, None, BR, 1.05, WEIS),
           'knight': lambda k: (kette(k, 1.07, EIS, T, False), torques(k)), 'rider': lambda k: (hemd(k, KREM, T, LED34, 1., T, T), dolch(k)), 'rider_1': lambda k: kette(k, 1.03, EIS2, T, False),
           'gunner': lambda k: (hemd(k, T, None, DUN, 1.03, OCK, OCK), schuerze(k, BRA, .13, .15, .09, .125), tasche(k, DUN, -1)), 'musk': lambda k: (hemd(k, T, None, LED34, 1.02, KREM, KREM), strap(k, 1, LED34, .026, .4, .235, .006), [lat(k, [(.014, 0), (.014, .05)], HOL34, 5, (x, .3 + x * .7, .1), cap=KREM) for x in (-.04, .0, .04)]), 'skirm': lambda k: (hemd(k, T, None, LED34, 1., GRU), strap(k, 1, LED34, .026)), 'gren': lambda k: (hemd(k, T, None, LED34, 1.05, KREM, KREM), schuerze(k, BRA, .13, .17, .1, .13), tasche(k, LED34, -1)), 'drag': lambda k: kette(k, 1.03, BR, T, False), 'keg': lambda k: (hemd(k, T, None, LED34, 1.05, OCK), schuerze(k, LED34, .13, .16, .1, .135))},
    kopf={'*': lambda k: helm34(k), 'worker': lambda k: binde34(k, BLO, T), 'worker_1': lambda k: binde34(k, ROTH, T), 'scout': lambda k: kapuze34(k, T, KREM), 'spear': lambda k: binde34(k, ROTH, T), 'spear_1': lambda k: helm34(k, BR, 'busch', ROTH), 'sword': lambda k: kalkhaar(k), 'sword_1': lambda k: helm34(k, EIS, 'fluegel', BLO), 'archer': lambda k: kapuze34(k, T, GRU), 'archer_1': lambda k: (kopf34(k, ROTH), glocke(k, [(.1, .55), (.099, .6), (.06, .65), (0, .665)], [T, LED34, LED34], 8, cap=False), feather(k, (.09, .58, -.02), .16, WEIS, T, .02, (-.4, 0, -.3))), 'xbow': lambda k: helm34(k, EIS2, 'knauf', KAST, True, BR), 'healer': druide_kopf, 'banner': lambda k: helm34(k, BR2, None, BLO, False, BR),
          'knight': lambda k: helm34(k, BR, 'eber', ROTH, True, BR2), 'rider': lambda k: binde34(k, BLO, T), 'rider_1': lambda k: helm34(k, EIS2, 'busch', BLO), 'gunner': lambda k: (kopf34(k, KAST), glocke(k, [(.099, .55), (.098, .59), (.06, .63), (0, .64)], [T, DUN, DUN], 8, cap=False)), 'musk': lambda k: helm34(k, BR, 'knauf', ROTH, False), 'skirm': lambda k: kapuze34(k, T, GRU), 'gren': lambda k: helm34(k, EIS2, 'knauf', ROTH), 'drag': lambda k: helm34(k, BR, 'fluegel', BLO), 'keg': lambda k: binde34(k, KAST, OCK)},
    ruecken={'*': lambda k: None, 'worker': holzlast, 'worker_1': lambda k: ruecklast(k, 0xb88a52, (.17, .17, .08), .24), 'scout': lambda k: cape(k, T, 't', .26, .12), 'spear_1': lambda k: sagum(k, T, .32, .13, OCK), 'sword_1': lambda k: sagum(k, T, .36, .14, WEIS), 'archer': lambda k: koecher34(k, 3), 'archer_1': lambda k: (sagum(k, T, .3, .12, None, 1.4), koecher34(k, 4)), 'healer': lambda k: sagum(k, T, .36, .135, None), 'banner': lambda k: cape(k, T, 't', .37, .145), 'knight': lambda k: sagum(k, T, .3, .14, OCK), 'rider': lambda k: sagum(k, T, .26, .125, KREM), 'rider_1': lambda k: sagum(k, T, .28, .13, OCK), 'musk': lambda k: deckenrolle34(k), 'skirm': lambda k: sagum(k, T, .24, .11, KREM, 1.3, False), 'drag': lambda k: sagum(k, T, .26, .13, KREM)},
    schild={'*': lambda k, p, ry: lschild(k, p, ry), 'spear': lambda k, p, ry: lschild(k, p, -.35, T, .98), 'spear_1': lambda k, p, ry: lschild(k, p, -.35, T, 1.06, BR, OCK), 'sword': lambda k, p, ry: lschild(k, p, -.35, T, 1., LED34, KREM), 'sword_1': lambda k, p, ry: lschild(k, p, -.35, T, 1.1, BR2, WEIS), 'rider': lambda k, p, ry: kschild(k, p, ry, .11), 'rider_1': lambda k, p, ry: kschild(k, p, ry, .13), 'knight': lambda k, p, ry: lschild(k, p, ry, T, .92, BR2, OCK)},
    speer={'*': lambda k, H: speer34(k, H), 'spear_1': lambda k, H: speer34(k, H, 1.12, 1.4), 'rider_1': lambda k, H: speer34(k, H, 1.2, 1.3, -.28)}, klinge={'*': lambda k, H: lschwert(k, H, .4), 'sword_1': lambda k, H: lschwert(k, H, .46, .042)}, lanze=lambda k, H: speer34(k, H, 1.35, 1.5, -.32),
    bogen=dict(L=.3, wood=0x7a4a26, tip=T, rec=False), armbrust=lambda k, H: xbow(k, H), signal=horn34, stab=stab34, linke={'healer': sichel, '*': lambda k, H: None}, fahne=fahne34, bombe=topf34,
    gewehr={'gunner': dict(L=.5, r=.026, lunte=True, stock=HOL34, metal=0xb0803a), 'musk': dict(L=.74, r=.0145, lunte=True, stock=HOL34, metal=EIS2), 'skirm': dict(L=.84, r=.012, stock=HOL34), 'drag': dict(L=.42, r=.02, stock=HOL34, metal=BR)},
    fass=lambda k: (lat(k, [(.06, 0), (.12, .03), (.128, .12), (.12, .2), (.07, .24)], [HOL34, T, HOL34, HOL34], 9, cap=0x2a1c18), funke(k, LUNTE)),
    ross={'*': ross34, 'scout': lambda k: ross34(k, 0xc49a62, 0xe8d8b8), 'rider': lambda k: ross34(k, 0x8a5a34), 'rider_1': lambda k: ross34(k, 0xd8cdb8, 0x8a7a66), 'knight': lambda k: ross34(k, 0x4a3226, 0x1c1512, True, sock=0xeee4d0), 'drag': lambda k: ross34(k, 0xa8683a, 0x3a2418)},
    sitz={'*': (T, LED34), 'scout': (KREM, LED34), 'rider': (OCK, LED34), 'drag': (KREM, DUN)})
def deckenrolle34(k, c=T): k.rod(c, (-.1, .36, -.125), (.1, .33, -.125), .042, 6, m=mt(c)); [k.cyl(LED34, (q * .06, .345, -.125), .046, .016, 6, 1, (0, 0, PI / 2)) for q in (1, -1)]
G34 = globals()
# ====================================================================== eigene Einheit: Streitwagen
X34, ZW = .17, -.52
def gaul34(k, c, m, x):
    """Zugpferd ohne Beine, karierte Decke, Bronzestirn"""
    with k.at((x, 0, 0)):
        loft(k, c, [(0, .47, -.3, .05, .07), (0, .45, -.2, .115, .12), (0, .46, .18, .112, .128), (0, .5, .29, .05, .07)], 6); k.rod(c, (0, .5, .2), (0, .7, .36), .085, 5, .7); k.rod(c, (0, .735, .33), (0, .655, .52), .062, 5, .66); two(k, [(0, .56, .13), (0, .67, .19), (0, .835, .31), (0, .825, .37), (0, .72, .32)], [(0, 1, 2, 3, 4)], m); two(k, [(-.02, .53, -.29), (.02, .53, -.29), (0, .2, -.37)], [(0, 1, 2)], m); [k.cone(c, (q * .035, .765, .33), .022, .06, 3) for q in (1, -1)]
        with k.at((0, .03, 0)): decke(k, [(-.24, .115), (-.03, .135), (.17, .138)], .3, T, KREM, None)
        [k.add([(-.07, .611, z), (.07, .611, z), (.07, .611, z + .03), (-.07, .611, z + .03)], [(0, 3, 2, 1)], KREM, jit=0) for z in (-.14, .03)]; zaum(k, LED34, BR2); k.cone(T, (0, .77, .35), .032, .12, 5, m='t')
def wagen(k):
    """Beine, Pferde, Deichsel, offener Kasten mit gebogenen Seitenschirmen, Räder"""
    X = X34
    for i, (x, z) in enumerate(((.075, .19), (-.075, .19), (.075, -.19), (-.075, -.19))):
        with k.part(f'leg{i}', (X + x, .36, z + .2)): [(k.rod(c, (dx, .03, 0), (dx, -.17, 0), .046, 4, .66), k.rod(tint(c, .85), (dx, -.16, 0), (dx, -.36, 0), .032, 4, .9)) for dx, c in ((0, 0xe2d6c0), (-2 * X, 0x9a5f34))]
    with k.at((0, 0, .2)): gaul34(k, 0xe2d6c0, 0x7a6a58, X); gaul34(k, 0x9a5f34, 0x2a1d16, -X)
    k.rod(HOL34, (0, .25, ZW + .2), (0, .56, .52), .022, 4); k.box(HOL34, (0, .57, .52), (.6, .04, .05), b=0); [k.ball(BR2, (q * .31, .59, .52), .026, 0) for q in (1, -1)]; k.cyl(BR2, (0, .6, .52), .03, .05, 5)
    with k.at((0, 0, ZW)):
        k.box(HOL34, (0, .235, .01), (.52, .035, .62), b=0); [k.box(tint(HOL34, .8), (0, .222, z), (.56, .03, .05), b=0) for z in (-.27, .28)]
        for q in (1, -1):                                                # zwei Bögen je Seite, bespannt mit kariertem Tuch
            for i, z in enumerate((-.14, .14)):
                A = [(q * .265, .26 + math.sin(a) * .25, z + math.cos(a) * .135) for a in [j / 5 * PI for j in range(6)]]; k.tube(BR if i else HOL34, A, .014, 4); two(k, A, [tuple(range(6))], T, 't'); two(k, [(q * .272, .3, z), (q * .272, .37, z + .05), (q * .272, .44, z), (q * .272, .37, z - .05)], [(0, 1, 2, 3)], KREM)
        k.rod(HOL34, (-.34, .25, 0), (.34, .25, 0), .02, 4)
    for i, q in enumerate((1, -1)):
        with k.part(f'wheel{i}', (q * .335, .25, ZW)):
            n = 10; R = [(0, math.sin(a) * .25, math.cos(a) * .25) for a in [j / n * TAU for j in range(n)]]; [k.beam(0x565c63, R[j], R[(j + 1) % n], .042, .034, 0) for j in range(n)]; [k.beam(HOL34, (0, 0, 0), (0, R[j][1] * .94, R[j][2] * .94), .024, .022, 0) for j in range(0, n, 2)]; k.cyl(BR2, (-.045, 0, 0), .048, .09, 6, 1, (0, 0, -PI / 2))
SITZ = (0, .1, ZW + .19)
def lenker(k, zuegel=True):
    """Sitzender Lenker auf dem vorderen Wagenboden"""
    with k.at(SITZ):
        hemd(k, KREM, OCK, LED34, .96, T, T); binde34(k, ROTH, T); lat(k, [(.14, .355), (.125, .405), (.064, .445)], T, 8, ph=PI / 8, s=(1, 1, .86), cap=False, m='t'); [(k.rod(OCK, (q * .055, .19, .02), (q * .075, .22, .17), .042, 5, .9), k.rod(OCK, (q * .075, .22, .16), (q * .07, .06, .25), .034, 5, .9), k.box(LED34, (q * .07, .04, .27), (.055, .04, .1), b=0)) for q in (1, -1)]
    [k.tube(LED34, [(q * .06, .42, SITZ[2] + .2), (q * .11, .56, -.02), (q * X34, .69, .6)], .006, 3) for q in (1, -1) if zuegel]
def u_f34(k):                                                            # Streitwagen: Zweispänner, vorn der sitzende Lenker, dahinter der stehende Krieger mit Speer und Langschild
    wagen(k); lenker(k); y, z = .255, ZW - .13
    with k.at(SITZ): [(k.rod(KREM, (q * SX, SHO, 0), (q * .115, .29, .06), .036, 5, .9), k.rod(H34, (q * .115, .29, .06), (q * .06, .32, .2), .028, 5)) for q in (1, -1)]
    with k.at((0, y, z)): [(k.rod(T, (q * .052, .02, 0), (q * .052, .2, 0), .042, 5, 1.1, m='t'), k.box(LED34, (q * .052, 0, .016), (.066, .035, .1), b=0)) for q in (1, -1)]; hemd(k, T, None, BR, 1.04, WEIS); kette(k, 1.05, EIS, T); torques(k); helm34(k, BR, 'fluegel', BLO); sagum(k, T, .3, .13, WEIS)
    [k.rod(HOL34, (-.24, .27, ZW - .22 + i * .05), (-.3, 1.0, ZW - .3 + i * .05), .009, 4) for i in range(2)]; [k.cone(KL, (-.3, 1.0, ZW - .3 + i * .05), .02, .1, 4) for i in range(2)]
    def L(k): H = arm(k, -1, T, 't', skin=H34, w=1.03); lschild(k, (-.045, H[1], H[2] + .045), -.45, T, 1., BR2, WEIS)
    arms(k, lambda k: speer34(k, arm(k, 1, T, 't', skin=H34, w=1.03), 1.02, 1.4), L, y, z)
def u_f34_1(k):                                                          # derselbe Wagen nach dem Absprung: nur der Lenker, Arme halten die Zügel
    wagen(k); lenker(k); [k.rod(HOL34, (-.24, .27, ZW - .22 + i * .05), (-.3, 1.0, ZW - .3 + i * .05), .009, 4) for i in range(2)]; [k.cone(KL, (-.3, 1.0, ZW - .3 + i * .05), .02, .1, 4) for i in range(2)]
    arms(k, lambda k: arm(k, 1, KREM, 'v', skin=H34, E=(.01, -.09, .06), H=(-.045, -.065, .2)), lambda k: arm(k, -1, KREM, 'v', skin=H34, E=(-.01, -.09, .06), H=(.045, -.065, .2)), SITZ[1], SITZ[2])
def g34(k): helm34(k, BR2, None, BLO, False, BR); fluegel(k, (T, WEIS), .6, .29, .096); busch(k, (0, .68, -.01), .2, .05, T, 4)
def eine(r): return sparsam(figur(V34, r), G34)
ALL = {n: U(eine(r)) for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f34{'_1' if r.endswith('_1') else ''}"]} | {'u_f34': U(sparsam(u_f34, G34)), 'u_f34_1': U(sparsam(u_f34_1, G34))} | spaete(V34, g34, BR, KREM, G34)
