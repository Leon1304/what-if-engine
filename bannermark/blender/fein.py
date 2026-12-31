# Nahmodelle: dieselben Figuren in fein, für die Kamera dicht am Boden (FINE in js/figs.js). Kein eigenes Bauskript je Figur: fein(f) baut die vorhandene Figur f noch einmal,
# solange gelten runde Grundkörper (FeinKit) und ausgearbeitete Teile (TEILE) in allen Modulen. Gelenke, Maße und Haltung bleiben gleich, js/pose.js merkt keinen Unterschied.
# Modelle hi_<figur> in assets/hi<volk>.glb. Ein weiteres Volk: Nummer in VOELKER; Spiel und tools/pack.mjs finden es von selbst.
import sys, re; from contextlib import contextmanager
import units as UN, sea as SE, tracht as TR, nations as NA, kit as KI, schlank as SL
from tracht import *
VOELKER = range(68); SCHNALLE = {0, 2, 3, 7, 20, 22, 25, 27, 28, 29, 30, 31, 33, 40, 42, 45, 51, 52, 53, 56, 58, 60, 61, 62}; NUN = [0]; FLIEGT = {14, 50, 51}      # FLIEGT = Schiff und Flieger statt Figur: kein Nahmodell. Schnalle, Knöpfe und Gürteltasche nur bei europäisch geprägten Trachten, sonst ein geknoteter Gürtel
K = KI.Kit; ROD, CYL, BALL, BOX, ADD = K.rod, K.cyl, K.ball, K.box, K.add; O_TORSO, O_HEAD, O_ARM, O_LEGS, O_BOOT, O_LAT, O_LOFT, O_KREMPE = UN.torso, UN.head, UN.arm, UN.legs, SE.bootlegs, NA.lat, UN.loft, TR.krempe
def mehr(n, hoch=16): return n if n <= 4 else min(max(n, hoch), n * 2)
def voll(n, m): return (1 + math.cos(PI / n)) / (1 + math.cos(PI / m))      # gleiche mittlere Dicke bei mehr Seiten
def rod(s, c, a, b, r=.04, n=6, top=1., m='v', jit=None): q = mehr(n, 12) if n > 4 else (6 if r < .03 else 8); ROD(s, c, a, b, r * (voll(n, q) if n > 4 else .92), q, top, m, .02 if jit is None else jit)
def cyl(s, c, p, r, h, n=8, top=1., rot_=(0, 0, 0), m='v', b=0, jit=None, ph=0., sq=1.):
    q = mehr(n, 18); f = min(r, r * top) * .12 if not b and top > .05 and abs(h) > .02 and n > 4 else b; CYL(s, c, p, r * voll(n, q), h, q, top, rot_, m, min(f, abs(h) * .3) if h > 0 else 0, .02 if jit is None else jit, ph, sq)
def ball(s, c, p, d, sub=1, rough=0., r=None, m='v', jit=None): g = max(d) if isinstance(d, (tuple, list)) else d; BALL(s, c, p, d, sub + (1 if g > .02 else 0), rough * .5, r, m, .02 if jit is None else min(jit, .02))
def box(s, c, p, d, r=(0, 0, 0), b=None, m='v', jit=None): e = min(d); BOX(s, c, p, d, r, e * .22 if e > .012 else b, m, .03 if jit is None else jit)
def lat_f(k, P, C, n=8, p=(0, 0, 0), ph=0., *a, **kw): q = mehr(n, 20); f = voll(n, q); kw.setdefault('jit', .02); O_LAT(k, [(r * f, y) for r, y in P], C, q, p, ph, *a, **kw)
def loft_f(k, c, S, n=6, *a, **kw):
    """Rumpf eines Tieres: doppelt so viele Seiten und weich gerundete Zwischenringe"""
    T_ = []; m = len(S)
    for i in range(m - 1):
        A, B, C_, D = S[max(0, i - 1)], S[i], S[i + 1], S[min(m - 1, i + 2)]; T_ += [B, tuple((-a + 9 * b + 9 * c_ - d) / 16 for a, b, c_, d in zip(A, B, C_, D))]
    kw.setdefault('jit', .02); O_LOFT(k, c, T_ + [S[-1]], n * 2, *a, **kw)
def krempe_f(k, y, r, c, band=T, h=.085, ri=.092, k2=None, n=10, tip=.0, dz=0.):
    """Weicher Hut: gewellte Krempe mit Kante, Knick in der Krone, Hutband mit Knoten"""
    q = 20; w = lambda i: .008 * math.sin(i / q * TAU * 3 + .7) + .005 * math.sin(i / q * TAU * 2); ring = lambda R_, Y, g: [(math.sin(i / q * TAU) * R_, Y + w(i) * g, math.cos(i / q * TAU) * R_ + dz) for i in range(q)]; u = [ring(ri, y, 0), ring((ri + r) / 2, y + tip * .35 + .006, .5), ring(r, y + tip, 1), ring(r * .985, y + tip - .011, 1), ring(ri * .95, y - .012, 0)]
    for j, f in ((0, 1.), (1, .96), (2, .8), (3, .7)): k.add(u[j + 1] + u[j], [(i, (i + 1) % q, q + (i + 1) % q, q + i) for i in range(q)], tint(c, f), jit=.03)
    o = k2 or tint(c, 1.05); lat_f(k, [(ri, y - .004), (ri * 1.035, y + h * .06), (ri * 1.02, y + h * .34), (ri * .97, y + h * .38), (ri * .93, y + h * .72), (ri * .8, y + h * .98), (ri * .5, y + h * 1.06), (0, y + h * .96)], [band, band, band, o, o, o, o], 10, (0, 0, dz)); k.box(band, (ri * .98, y + h * .06, dz), (.02, .026, .034), m=mt(band))
def eng(): return (1., 1., 1.) if NUN[0] == 0 else (.865, .905, .93)      # Rock, Brust, Ärmel: nie dicker als die einfache Figur, sonst stecken aufgesetzte Muster (Ringe, Karo, Säume) darin. Aldermark hat keine
def falten(k, c, y0, y1, r0, r1, m, w=1., n=30, tief=.075, bis=1.):
    """Rock mit Falten, die nach unten aufgehen; y0 = Saum"""
    V, F = [], []; rows = 4
    for j in range(rows + 1): t = j / rows; R_ = r0 + (r1 - r0) * t ** .85; V += [(math.cos(i / n * TAU) * R_ * f, y0 + (y1 - y0) * t, math.sin(i / n * TAU) * R_ * .82 * f) for i in range(n) for f in [w * (1 + tief * (1 - t * bis) * math.cos(i / n * TAU * 10 + .4 * math.sin(i)))]]
    for j in range(rows): F += [(j * n + (i + 1) % n, j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n) for i in range(n)]
    k.add(V, F + [tuple(range(n))], c, m, jit=.02)
def torso_f(k, c=T, m='t', skirt=T, sm='t', belt=LEA2, w=1., robe=False, chest=None, pads=None, padm='v', trim=None):
    y0, h, r0, r1 = (.05, .19, .15, .1) if robe else (.115, .125, .128, .098); a_, b_, _ = eng(); r0 *= a_; r1 *= a_ + .05 * (a_ < 1); falten(k, skirt, y0, y0 + h, r0, r1, sm, w); trim and falten(k, trim, y0 - .004, y0 + .02, r0 * 1.03, (r0 + (r1 - r0) * (.02 / h) ** .85) * 1.035, mt(trim), w, bis=.02 / h)
    P = [(.094, HIP + .05), (.099, HIP + .1), (.106, HIP + .16), (.1, HIP + .205), (.078, HIP + .238), (.045, HIP + .255)]; g = chest or c; gm = 'v' if chest else m; O_LAT(k, [(r * w * b_, y) for r, y in P], g, 18, (0, 0, 0), 0., False, gm, .02, s=(1, 1, .78))
    k.cyl(belt, (0, HIP + .033, 0), .104 * w, .034, 9, sq=.8); euro = NUN[0] in SCHNALLE; bm = mt(belt)
    if euro: k.box(GOLD, (0, HIP + .031, .083 * w), (.042, .038, .014)); k.box(belt, (0, HIP + .041, .09 * w), (.022, .018, .008)); k.box(belt, (.034 * w, HIP - .02, .087 * w), (.018, .055, .008), (-.12, 0, .1)); k.box(LEA, (.092 * w, HIP - .015, .02), (.03, .05, .05), (0, 0, .1)); k.box(tint(LEA, .75), (.1 * w, HIP + .018, .02), (.026, .018, .054), (0, 0, .1))
    else: k.ball(belt, (.02 * w, HIP + .05, .084 * w), (.019, .016, .013), 1, m=bm); [k.box(belt, ((.02 + s * .012) * w, HIP - .028 - .012 * (s > 0), .096 * w), (.017, .07, .007), (-.16, 0, s * .16), m=bm) for s in (1, -1)]
    if chest: k.box(c, (0, HIP + .06, .079 * w), (.075, .145, .012), m=m); O_LAT(k, [(.107 * w * b_, HIP + .155), (.111 * w * b_, HIP + .165), (.107 * w * b_, HIP + .175)], tint(chest, .8), 18, (0, 0, 0), 0., False, 'v', .02, s=(1, 1, .78)); [k.ball(tint(chest, 1.15), (s * .062 * w * b_, HIP + y, .07 * w * b_), .007, 0) for s in (1, -1) for y in (.09, .19)]
    else: lat_f(k, [(.07 * w, HIP + .225), (.066 * w, HIP + .25), (.052 * w, HIP + .262)], tint(c, .86) if c != T else LEA2, 10, s=(1, 1, .86), cap=False); euro and [k.ball(LEA2, (0, HIP + y, (.08 - .02 * max(0, y - .16) * 8) * w * b_), .0075, 0) for y in (.1, .14, .18)]
    if pads: [(k.ball(pads, (s * SX * 1.05, .408, 0), (.066, .046, .072), 1, m=padm), lat_f(k, [(.066, 0), (.07, .008), (.064, .014)], tint(pads, .82) if pads != T else GOLD, 8, (s * SX * 1.05, .398, 0), cap=False)) for s in (1, -1)]
def head_f(k, skin=SK, hair=0x4a2f1c, beard=None, y=.415, hairs=True):
    """Kopf mit Nase, Ohren, Brauen, Augen und Mund; Bart und Haar in Strähnen"""
    k.rod(skin, (0, y - .02, 0), (0, y + .05, 0), .036, 6); k.ball(skin, (0, y + .108, .002), (.08, .086, .079), 1, jit=.01); k.ball(skin, (0, y + .067, .024), (.054, .042, .052), 1, jit=.01); k.ball(tint(skin, .95), (0, y + .096, .083), (.0135, .018, .017), 1); [k.ball(tint(skin, .92), (s * .08, y + .106, .0), (.012, .021, .016), 1) for s in (1, -1)]
    for s in (1, -1): k.ball(0xf2ece0, (s * .03, y + .119, .0705), (.0145, .0125, .008), 1); k.ball(0x22160f, (s * .029, y + .119, .0765), (.0075, .009, .005), 1); k.box(hair, (s * .031, y + .135, .076), (.03, .007, .009), (0, s * .3, -s * .12)); k.ball(tint(skin, .97), (s * .043, y + .092, .062), (.017, .014, .012), 1)
    beard or k.box(tint(skin, .62), (0, y + .068, .0755), (.028, .005, .005))
    if hairs: k.ball(hair, (0, y + .137, -.018), (.088, .066, .08), 1, .06); k.ball(hair, (0, y + .112, -.028), (.081, .054, .062), 1, .06); [k.rod(hair, (math.sin(a) * .07, y + .12, math.cos(a) * .066 - .016), (math.sin(a) * .073, y + .07 - .008 * (i % 2), math.cos(a) * .066 - .02), .021, 5, .6) for i, a in enumerate(1.8 + q * .27 for q in range(11))]
    if beard: k.ball(beard, (0, y + .053, .046), (.057, .042, .038), 1, .06); [k.rod(beard, (x, y + .055, .068 - abs(x) * .35), (x * .75, y - .005 + abs(x) * .5, .078 - abs(x) * .3), .015, 5, .3) for x in (-.04, -.02, 0, .02, .04)]; [k.rod(beard, (s * .004, y + .079, .083), (s * .034, y + .07, .07), .0085, 5, .5) for s in (1, -1)]
def arm_f(k, s, c=T, m='t', skin=SK, bend=True, fist=None, w=1., E=None, H=None):
    """Arm mit rundem Ellbogen, Ärmelfalten, Bündchen und Hand aus Ballen, Fingern und Daumen"""
    E = E or ((s * .03, -.095, .0) if bend else (s * .022, -.085, .006)); H = H or ((s * .02, -.125, .105) if bend else (0, -.165, .026)); f = fist or skin; e, h = V3(E), V3(H); d = (h - e).normalized(); q = e + (h - e) * .3
    v = w; w = w * eng()[2]; k.ball(c, (0, .004, 0), .045 * w, 1, m=m); k.rod(c, (0, .012, 0), E, .042 * w, 6, .86, m=m); k.ball(c, E, .037 * w, 1, m=m); k.rod(c, E, tuple(q), .037 * w, 6, .98, m=m); k.rod(tint(c, .86) if c != T else c, tuple(q - d * .004), tuple(q + d * .012), .0405 * w, 6, 1., m=m)
    w = v; k.rod(f, tuple(q), H, .03 * w, 6, .84); k.ball(f, H, (.03 * w, .029 * w, .031 * w), 1); x = V3((1, 0, 0)); n = d.cross(x); n = n.normalized() if n.length > .1 else V3((0, 0, 1))
    for i in range(4): o = h + x * (.0135 * (i - 1.5)) * w; k.rod(f, tuple(o + n * .018 * w + d * .012), tuple(o + d * .036 * w - n * .004), .0088 * w, 5, .9); k.ball(f, tuple(o + d * .036 * w - n * .006), .0088 * w, 0)
    k.rod(f, tuple(h - x * s * .022 * w), tuple(h - x * s * .024 * w + d * .026 * w - n * .012), .0105 * w, 5, .8); return H
def sohle(k, y=0., z=0., schuh=LEA2, naht=True):
    """Stiefel: Sohle, Kappe und Riemen über dem Kasten der einfachen Figur"""
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * .052, HIP + y, z)): k.box(tint(schuh, .55), (0, -.192, .018), (.074, .016, .126)); k.ball(schuh, (0, -.162, .064), (.034, .026, .03), 1); naht and k.cyl(tint(schuh, 1.35), (0, -.115, .002), .041, .013, 6)
def legs_f(k, c=0x5f4c3a, boot=LEA2, metal=None, y=0., z=0.): O_LEGS(k, c, boot, metal, y, z); sohle(k, y, z, metal or boot)
def bootlegs_f(k, c, boot, cuff=None): O_BOOT(k, c, boot, cuff); sohle(k, 0, 0, boot, False)
def cape_f(k, c=T, m='t', l=.3, w=.12, y=.415, flare=1.45, z=-.055):
    """Umhang mit Falten, um die Schultern gelegt, mit Kragenwulst"""
    n, rows = 14, 6; V = []
    for j in range(rows + 1):
        q = j / rows; f = .85 + (flare - .85) * q ** .8; b = -.012 + .1 * q ** .9
        for i in range(n + 1): u = i / n * 2 - 1; V.append((u * w * f, y - l * q - .012 * q * math.cos(u * 9), z - b - .03 * (1 - u * u) + .02 * abs(u) ** 3 + (.004 + .013 * q) * math.cos(u * 11 + q * .8)))
    F = [(j * (n + 1) + i, (j + 1) * (n + 1) + i, (j + 1) * (n + 1) + i + 1, j * (n + 1) + i + 1) for j in range(rows) for i in range(n)]; two(k, V, F, c, m); k.tube(c, [(-w * .8, y - .005, z + .03), (-w * .45, y + .012, z - .006), (0, y + .016, z - .022), (w * .45, y + .012, z - .006), (w * .8, y - .005, z + .03)], .017, 5, m)
TEILE = {O_TORSO: torso_f, O_HEAD: head_f, O_ARM: arm_f, O_LEGS: legs_f, O_BOOT: bootlegs_f, UN.cape: cape_f, O_KREMPE: krempe_f, O_LAT: lat_f, O_LOFT: loft_f}
# Sparbauteile aus schlank.py: im Nahmodell gelten wieder die ganzen Teile
TEILE |= {SL.torso_s: lambda *a, kern=True, **kw: torso_f(*a, **kw), SL.head_s: head_f, SL.arm_s: arm_f, SL.bootlegs_s: bootlegs_f, SL.schal_s: TR.schal, SL.zopf_s: TR.zopf, SL.hose_s: TR.hose, SL.barfuss_s: TR.barfuss, SL.quiver_s: SE.quiver if hasattr(SE, 'quiver') else UN.quiver, SL.pferd_s: TR.pferd, SL.rossstirn_s: TR.rossstirn, SL.rlegs_s: SE.rlegs,
    SL.ringe_s: lambda k, c, c2, n=3, w=1., bis=None: TR.ringe(k, c, c2, n, w), SL.rohr: lambda k, c, p, r, h, n=8, top=1., rot_=(0, 0, 0), m='v', jit=None, ph=0., sq=1., unten=False, oben=False: k.cyl(c, p, r, h, n, top, rot_, m, 0, jit, ph, sq),
    SL.stange: lambda k, c, a, b, r=.04, n=6, top=1., m='v', jit=None, anfang=False, ende=False: k.rod(c, a, b, r, n, max(top, .02), m, jit), SL.kiste: lambda k, c, p, d, r=(0, 0, 0), m='v', jit=None, ohne=(0,): k.box(c, p, d, r, None, m, jit), SL.perle: lambda k, c, p, r, m='v': k.ball(c, p, r, 0, m=m)}
@contextmanager
def feiner():
    alt = []; leicht = dict(SL.LEICHT); SL.LEICHT.update({n: TEILE.get(f, f) for n, f in leicht.items()}); K.rod, K.cyl, K.ball, K.box = rod, cyl, ball, box
    for M_ in list(sys.modules.values()):
        if M_ is sys.modules[__name__] or not getattr(M_, '__file__', None) or 'blender' not in M_.__file__ or 'Blender.app' in M_.__file__: continue
        for n, v in list(vars(M_).items()):
            if callable(v) and getattr(v, '__hash__', None) and v in TEILE: alt.append((M_, n, v)); setattr(M_, n, TEILE[v])
    try: yield
    finally: K.rod, K.cyl, K.ball, K.box = ROD, CYL, BALL, BOX; SL.LEICHT.update(leicht); [setattr(M_, n, v) for M_, n, v in alt]
def fein(f, nr=0):
    def g(k):
        NUN[0] = nr
        with feiner(): f(k)
    return g
def alle_fein(M): return {'hi_' + n: fein(f, int(v[1])) for n, f in M.items() for v in [re.match(r'u_(?!(?:war|gun|cog|troop|boat|fire)_)[a-z]+[ab]?_[fv](\d+)(?:_1)?$', n) or re.match(r'u_sp(?!51a)\d+[ab]_v(\d+)(?:_1)?$', n)] if v and int(v[1]) in VOELKER} | {'hi_u_f%d' % v: fein(M['u_f%d' % v], v) for v in VOELKER if v not in FLIEGT and 'u_f%d' % v in M} | {'hi_u_f%d_1' % v: fein(M['u_f%d_1' % v], v) for v in VOELKER if 'u_f%d_1' % v in M} | {'hi_' + n: fein(M[n]) for n in ('u_pathf', 'u_pathf_1')}      # u_f14 ist ein Schiff
