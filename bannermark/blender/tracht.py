# Trachten-Baukasten: eine Vorlage je Einheit (Haltung, Gelenke, Waffenart), eine Tracht je Volk (Kopf, Rumpf, Schild, Waffe, Reittier …).
# Ein Volk ist ein Volk(nr, haut, feld={rolle: …}, …). Rollen heißen wie die Einheiten, die zweite Ausbaustufe hängt _1 an; fehlt ein Eintrag, gilt der ohne _1, dann '*'.
# Maße und Drehpunkte wie units.py: Hüfte y .19, Schulter (±.105, .385), Kopfmitte .52, Hutrand .55, Vorderseite +z. T = Spielerfarbe (Material t), alles andere feste Farbe.
from units import *
from sea import fq, plate, strap, buttons, feather, fan, crown, fringe, steps_, rhomb, musket, gunR, gunL, bowR, bowL, arms, bootlegs, saber, widehat, tricorn, cask, grenade, rlegs, pinto, CREAM, TAR, RED, JADE, OBSI
from nations import lat as lat_, disc, mt
V3 = Vector; HEIL = 0x8ff0c8
ROLLEN = ['worker', 'worker_1', 'scout', 'spear', 'spear_1', 'sword', 'sword_1', 'archer', 'archer_1', 'xbow', 'rider', 'rider_1', 'knight', 'healer', 'banner', 'gunner', 'musk', 'skirm', 'gren', 'drag', 'keg']
REITER = {'scout', 'rider', 'knight', 'drag'}
def lat(k, P, C, *a, **kw): lat_(k, P, (C + C[-1:] * len(P))[:len(P) - 1] if isinstance(C, list) else C, *a, **kw)        # fehlende Ringfarben: letzte weiter
def zeichen(k, P, c, z=.006, m=None): two(k, [(x, y, z) for x, y in P], [tuple(range(len(P)))], c, m or mt(c))      # flaches Wappenbild, Umriss (x, y)
class Volk:
    flinte = None                                                       # andere Schusswaffe als die Muskete (spaet.py)
    gewehrschuetzen = False                                             # Bogen- und Armbrustschützen halten ein Gewehr (Test-Volk 20, wehr.py)
    def __init__(s, nr, haut=SK, **kw): s.nr = nr; s.haut = haut; s.__dict__.update(kw)
    def __call__(s, feld, r, k, *a):
        D = s.__dict__.get(feld); f = D.get(r, D.get(r.replace('_1', ''), D.get('*'))) if isinstance(D, dict) else D; return f(k, *a) if callable(f) else f
def a_(c=T, faust=None, w=1., zier=None, haut=None): return lambda k: dict(c=c, faust=faust, w=w, zier=zier, haut=haut)
E0, H0 = (lambda s: (s * .03, -.095, .0)), (lambda s: (s * .02, -.125, .105))
def figur(v, r):
    """Figur der Rolle r in der Tracht v"""
    u = r.replace('_1', ''); ritt = u in REITER
    def f(k):
        A = v('arm', r, k) or a_()(k); c, w, z = A['c'], A['w'], A['zier']; haut = A['haut'] or v.haut; kw = dict(skin=haut, fist=A['faust'], w=w); sy, sz = 0, 0
        if ritt: h = v('ross', r, k); sy, sz = next((x for x in (h if isinstance(h, tuple) else (h,)) if isinstance(x, float)), SY), SZ_
        else: v('bein', r, k)
        with k.at((0, sy, sz)): v('rumpf', r, k); v('kopf', r, k); v('ruecken', r, k); ritt and rlegs(k, *v('sitz', r, k))
        def ar(k, s, E=None, H=None, bend=True):
            h = arm(k, s, c, mt(c), bend=bend, E=E, H=H, **kw); z and z(k, s, E or (E0(s) if bend else (s * .022, -.085, .006)), h); return h
        def gr(k): gunR(k, lambda k, p: (v.flinte or musket)(k, p, **(v('gewehr', r, k) or {})), c, mt(c), **kw); z and z(k, 1, (.05, -.07, .025), (-.03, .015, .105))
        def gl(k): gunL(k, c, mt(c), z=.22 if ritt else .25, **kw); z and z(k, -1, (.01, -.05, .115), (.165, .015, .25))
        sch = lambda k: (lambda H: v('schild', r, k, (-.05, H[1] + .03, H[2] - .01), -1.08) if ritt else v('schild', r, k, (-.04, H[1], H[2] + .045), -.4))(ar(k, -1)); frei = lambda k: ar(k, -1)
        bg = v('bogen', r, k) or {}; waffe = lambda feld: lambda k: v(feld, r, k, ar(k, 1)); li = lambda k: v('linke', r, k, ar(k, -1))
        R, L = {'worker': lambda: (lambda k: ar(k, 1, bend=False), lambda k: ar(k, -1, bend=False)), 'scout': lambda: (waffe('signal'), frei), 'spear': lambda: (waffe('speer'), sch), 'rider': lambda: (waffe('speer'), sch), 'sword': lambda: (waffe('klinge'), sch), 'knight': lambda: (waffe('lanze'), sch),
            'archer': lambda: (gr, gl) if getattr(v, 'gewehrschuetzen', False) else (lambda k: (bowR(k, c, mt(c), haut, A['faust']), z and z(k, 1, (.055, -.075, -.015), (-.035, -.05, .085))), lambda k: (bowL(k, c, mt(c), haut, fist=A['faust'], **bg), z and z(k, -1, (-.03, -.05, .08), (-.005, -.04, .19)))),
            'xbow': lambda: (gr, gl) if getattr(v, 'gewehrschuetzen', False) else (waffe('armbrust'), frei), 'healer': lambda: (waffe('stab'), li), 'banner': lambda: (waffe('fahne'), li), 'gunner': lambda: (gr, gl), 'musk': lambda: (gr, gl), 'skirm': lambda: (gr, gl), 'drag': lambda: (gr, gl),
            'gren': lambda: (lambda k: v('bombe', r, k, ar(k, 1, bend=False)), lambda k: v('linke', r, k, ar(k, -1, (-.045, -.095, .03), (.075, -.06, .115)))), 'keg': lambda: (lambda k: ar(k, 1, (.04, -.1, .06), (-.005, -.145, .18)), lambda k: ar(k, -1, (-.04, -.1, .06), (.005, -.145, .18)))}[u]()
        if u == 'keg': k.st.append(k.st[-1] @ Matrix.Translation((0, .15, .195))); v('fass', r, k); k.st.pop()
        arms(k, R, L, sy, sz, w)
    return f
from mathutils import Matrix
def alle(*V, ohne=()): return {n: U(figur(v, r)) for v in V for r in ROLLEN for n in [f"u_{r.replace('_1', '')}_f{v.nr}{'_1' if r.endswith('_1') else ''}"] if n not in ohne}
# ---------- Kopf ----------
def glocke(k, P, C, n=8, dz=-.004, **kw): lat(k, P, C, n, (0, 0, dz), PI / n, **kw)           # Helm oder Mütze als Drehkörper
def krempe(k, y, r, c, band=T, h=.085, ri=.092, k2=None, n=10, tip=.0, dz=0.):
    """Hut mit Krempe: tip hebt (+) oder senkt (−) den Krempenrand"""
    lat(k, [(r, y + tip), (ri, y)], c, n, (0, 0, dz)); k.add([(math.sin(i / n * TAU) * r, y + tip - .003, math.cos(i / n * TAU) * r + dz) for i in range(n)], [tuple(range(n))[::-1]], tint(c, .72)); lat(k, [(ri, y), (ri * .98, y + h * .34), (ri * .84, y + h), (0, y + h * 1.08)], [band, k2 or tint(c, 1.08), k2 or tint(c, 1.08)], 8, (0, 0, dz))
def bart(k, c, l=.055, w=.052, voll=True): voll and k.cone(c, (0, .478, .04), w, -l - .02, 5, (.25, 0, 0)); k.box(c, (0, .484, .078), (.062, .018, .016), b=0)
def zopf(k, c, p=(0, .5, -.085), l=.15, r=.026): k.rod(c, p, (p[0], p[1] - l, p[2] - .025), r, 5, .5)
def nackentuch(k, c, y=.56, h=.15, r0=.095, r1=.13, hinten=.045, n=6, auf=.85):
    """Tuch, das vom Kopf rundum bis auf die Schultern fällt, vorn offen; auf = Öffnungswinkel"""
    A = [auf + i * (TAU - 2 * auf) / n for i in range(n + 1)]; P = [(math.sin(a) * r0, y, math.cos(a) * r0 - .004) for a in A] + [(math.sin(a) * r1, y - h, math.cos(a) * r1 - .004 - hinten * max(0, -math.cos(a))) for a in A]; two(k, P, [(i, n + 1 + i, n + 2 + i, i + 1) for i in range(n)], c, mt(c))
def busch(k, p, h, r, c=T, n=5): lat(k, [(.012, 0), (r, h * .45), (r * .7, h * .85), (0, h)], c, n, p, jit=.08)        # runder Haar- oder Federbusch
# ---------- Rumpf ----------
def schal(k, c=T, r=.12, y=.385): k.cyl(c, (0, y, 0), r, .05, 8, .6, m=mt(c), sq=.84)
def kragen(k, c=T, r=.152, y0=.335, y1=.445, n=8, saum=None): lat(k, [(r, y0), (r * .9, y0 + .055), (.058, y1)], c, n, ph=PI / n, s=(1, 1, .86), cap=False); saum and lat(k, [(r * 1.012, y0 - .004), (r * 1.0, y0 + .018)], saum, n, ph=PI / n, s=(1, 1, .86), cap=False)
def schuerze(k, c, w=.13, h=.2, y=.09, z=.105): k.box(c, (0, y, z), (w, h, .014), (-.1, 0, 0), b=0, m=mt(c))
def ringe(k, c, c2, n=3, w=1.): [k.cyl(c if i % 2 == 0 else c2, (0, .25 + i * .05, 0), (.104 + .002 * i) * w, .054, 8, .94, m=mt(c if i % 2 == 0 else c2), sq=.78) for i in range(n)]          # Ring- oder Schuppenpanzer
def lappen(k, c, n=6, w=1., l=.1, z=.0, y=.235):
    """Streifen oder Platten über dem Rock, rundum"""
    for i in range(n): a = (i + .5) / n * TAU; x, y_ = math.sin(a), math.cos(a) * .82; b = .048 * w; q = lambda r, e, y: (x * r * w + y_ * e * b, y, y_ * r * w - x * e * b); k.add([q(.112, -1, y), q(.112, 1, y), q(.14 + z, 1.1, y - l), q(.14 + z, -1.1, y - l)], [(0, 3, 2, 1)], c, mt(c), jit=.05)
def schulter(k, c, d=(.062, .044, .07), w=1.): [k.ball(c, (s * SX * 1.03 * w, .408, 0), d, 0, 0, (0, 0, 0), m=mt(c)) for s in (1, -1)]
def tasche(k, c=LEA, s=-1, y=.15, z=0.): k.box(c, (s * .112, y, z), (.045, .075, .09), b=0)
def ruecklast(k, c, d=(.17, .16, .07), y=.23): k.box(c, (0, y, -.125), d, b=0, m=mt(c))
def stulpe(c, w=1., a=.42, b=.68): return lambda k, s, E, H: (lambda p, q: k.rod(c, p + (q - p) * a, p + (q - p) * b, .0395 * w, 5, 1.12, m=mt(c)))(V3(E), V3(H))
def oberarm(c, w=1., a=.35, b=.7): return lambda k, s, E, H: (lambda p, q: k.rod(c, p + (q - p) * a, p + (q - p) * b, .0435 * w, 5, 1., m=mt(c)))(V3((0, .012, 0)), V3(E))
# ---------- Beine ----------
def hose(k, c, schuh, w=1., wade=None):
    """Weite Hose, an der Wade gebunden"""
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * .052, HIP, 0)): k.rod(c, (0, -.1, 0), (0, .015, 0), .048 * w, 5, .95); k.rod(wade or c, (0, -.17, 0), (0, -.085, 0), .034, 5, 1.15); k.box(schuh, (0, -.19, .016), (.066, .045, .115), b=0)
def barfuss(k, haut, schuh=None, band=None):
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * .052, HIP, 0)): k.rod(haut, (0, .01, 0), (0, -.17, 0), .041, 5, .8); k.box(schuh or haut, (0, -.19, .018), (.058, .035, .108), b=0); band and k.cyl(band, (0, -.12, 0), .042, .035, 5, 1.1, m=mt(band))
# ---------- Schilde: p = Mitte, ry = Drehung, Vorderseite +z ----------
def form(k, p, ry, O, c=T, rand=GOLD, w=1.1, wolb=.03, hinten=T, dy=0.):
    """Schild nach Umriss O [(x, y), …] (gegen den Uhrzeigersinn), gewölbt, mit Rand"""
    with k.at(p, ry): n = len(O); R = [(x * w, y * w, -.014) for x, y in O]; k.add([(x, y, 0) for x, y in O] + [(0, dy, wolb)], [(i, (i + 1) % n, n) for i in range(n)], c, mt(c), jit=.02); k.add([(x, y, .001) for x, y in O] + R, [(n + i, n + (i + 1) % n, (i + 1) % n, i) for i in range(n)], rand, mt(rand), jit=.03); k.add(R, [tuple(range(n))[::-1]], hinten, mt(hinten), jit=.02)
def rund(k, p, ry, r, C=(T,), rand=GOLD, buckel=GOLD, n=10, wolb=.02, rr=1.1):
    """Rundschild aus Feldern: C = Farben reihum"""
    g = lambda i, q, z: (math.sin(i / n * TAU) * r * q, math.cos(i / n * TAU) * r * q, z)
    with k.at(p, ry):
        for i in range(n): c = C[i % len(C)]; k.add([g(i + 1, 1, 0), g(i, 1, 0), (0, 0, wolb)], [(0, 1, 2)], c, mt(c), jit=.02); k.add([g(i, 1, .001), g(i + 1, 1, .001), g(i + 1, rr, -.014), g(i, rr, -.014)], [(0, 1, 2, 3)], rand, mt(rand), jit=.03)
        k.add([g(i, rr, -.014) for i in range(n)], [tuple(range(n))], T, 't', jit=.02); buckel and k.cone(buckel, (0, 0, wolb * .7), r * .3, .03, 6, (PI / 2, 0, 0))
WAPPEN = lambda w, h: [(-w, h), (-w, -h * .25), (-w * .55, -h * .75), (0, -h), (w * .55, -h * .75), (w, -h * .25), (w, h)]
OVAL = lambda w, h, n=10: [(-math.sin(i / n * TAU) * w, math.cos(i / n * TAU) * h) for i in range(n)]
# ---------- Waffen ----------
def schaft(k, H, L=.8, low=-.2, c=WOOD, r=.0125, lean=.1):
    """Stange in der Faust; gibt Spitze und Neigung zurück"""
    b = (H[0], H[1] + low + L, H[2] + (low + L) * lean); k.rod(c, (H[0], H[1] + low, H[2] + low * lean), b, r, 4); return b, math.atan(lean)
def klinge_(k, b, rx, P, c=STL, w=.014):
    """Blatt an der Schaftspitze: Umriss P aus (quer, hoch)"""
    with k.at(b, PI / 4, 1, rx * .7, -rx * .7): plate(k, [(x, y) for x, y in P], w, c)
def axt(k, H, L=.3, c=0xd3d8de, stiel=WOOD2, ang=.5, s=1., doppel=False, band=T):
    """Axt, Schneide nach vorn"""
    with k.at(H, 0, s, ang):
        k.rod(stiel, (0, -.12, 0), (0, L + .07, 0), .014, 5); E = [(.0, L - .06), (.09, L - .11), (.13, L - .03), (.12, L + .06), (.07, L + .07), (.0, L + .03)]; plate(k, E, .02, c); doppel and plate(k, [(-x, y) for x, y in E], .02, c); band and k.cyl(band, (0, .04, 0), .019, .05, 5, m=mt(band))
# ---------- Reittiere: Teile leg0–leg3, Kopf nach +z. Rückgabe = Sitzhöhe ----------
def pferd(k, c, mane=0x2a1d16, sock=None, huf=None, zottel=None, blesse=None, maehne='lang', dick=1.):
    """Pferd; sock = helle Fesseln, zottel = Behang über den Hufen, maehne lang | kurz | zopf"""
    for i, (x, z) in enumerate(((.075, .19), (-.075, .19), (.075, -.19), (-.075, -.19))):
        with k.part(f'leg{i}', (x, .36, z)): k.rod(c, (0, .03, 0), (0, -.17, 0), .05 * dick, 5, .66); k.rod(sock or tint(c, .88), (0, -.16, 0), (0, -.32, 0), .034 * dick, 4, .9); k.cyl(huf or mane, (0, -.36, .004), .046 * dick, .05, 4, .8, ph=PI / 4); zottel and k.cone(zottel, (0, -.335, 0), .056 * dick, .1, 5)
    d = dick; loft(k, c, [(0, .47, -.3, .05, .07), (0, .46, -.24, .115 * d, .12), (0, .44, -.06, .115 * d, .118 * d), (0, .46, .18, .112 * d, .128), (0, .5, .29, .05, .07)], 7); k.rod(c, (0, .5, .2), (0, .7, .36), .085 * d, 6, .7); k.rod(c, (0, .735, .33), (0, .655, .52), .062, 6, .66); [k.cone(c, (q * .035, .765, .33), .022, .06, 4) for q in (1, -1)]; blesse and k.beam(blesse, (0, .772, .37), (0, .703, .51), .03, .018, 0)
    if maehne == 'kurz': two(k, [(0, .56, .13), (0, .67, .19), (0, .835, .31), (0, .825, .37), (0, .72, .32)], [(0, 1, 2, 3, 4)], mane)
    elif maehne == 'zopf': [k.box(mane, (0, .6 + i * .075, .165 + i * .065), (.05, .05, .05), (.7, 0, 0), b=0) for i in range(3)]
    elif maehne: two(k, [(0, .5, .12), (0, .62, .17), (0, .8, .31), (0, .79, .38), (0, .7, .32), (0, .56, .2)], [(0, 1, 2, 3, 4, 5)], mane); two(k, [(.02, .8, .32), (.075, .7, .24), (.085, .58, .2), (.02, .6, .2)], [(0, 1, 2, 3)], mane) if maehne == 'voll' else None
    k.tube(mane, [(0, .53, -.28), (0, .46, -.37), (0, .2, -.36)], [.035, .042, .014], 4); return SY
def decke(k, Z, low, c=T, saum=None, zacken=None):
    """Decke über den Rücken; Z = [(z, Breite) oder (z, Breite, Firsthöhe), …], saum = Farbstreifen unten, zacken = Spitzen darunter"""
    Z = [(*q, .575)[:3] for q in Z]; V = []; [V.extend([(-w - .035, low, z), (-w - .022, y - .115, z), (-w * .55, y, z), (w * .55, y, z), (w + .022, y - .115, z), (w + .035, low, z)]) for z, w, y in Z]; n = len(Z) - 1
    F = [(j * 6 + i, (j + 1) * 6 + i, (j + 1) * 6 + i + 1, j * 6 + i + 1) for j in range(n) for i in range(5)]; k.add(V, F + [tuple(reversed(f)) for f in F if f[0] % 6 != 2], c, mt(c), jit=.02)
    for s in (1, -1):
        for j in range(n):
            (z0, w0, _), (z1, w1, _) = Z[j], Z[j + 1]; a, b = (s * (w0 + .04), low, z0), (s * (w1 + .04), low, z1); saum and k.add([a, b, (b[0] - s * .002, low + .032, z1), (a[0] - s * .002, low + .032, z0)], [(1, 0, 3, 2) if s > 0 else (0, 1, 2, 3)], saum, mt(saum), jit=.02)
            if zacken: m = max(1, round((z1 - z0) / .09)); [two(k, [(a[0], low + .004, z0 + (z1 - z0) * q / m), (a[0], low + .004, z0 + (z1 - z0) * (q + 1) / m), (a[0] + s * .006, low - .05, z0 + (z1 - z0) * (q + .5) / m)], [(0, 1, 2)], zacken, mt(zacken)) for q in range(m)]
SATTEL, LANG = [(-.17, .1), (.12, .12)], [(-.33, .112, .604), (-.24, .138, .606), (-.04, .13, .6), (.18, .136, .604), (.305, .1, .6)]      # LANG liegt über Kruppe und Widerrist (Rücken bis .59 hoch), sonst sticht das Hinterteil durch
def brust(k, c, low=.3, z=.31, beide=True):
    """Tuch oder Panzer vor Brust und Hinterhand"""
    two(k, [(-.13, low, z), (-.12, .47, z), (-.05, .57, z - .01), (.05, .57, z - .01), (.12, .47, z), (.13, low, z)], [(0, 1, 2, 3, 4, 5)], c, mt(c))
    if beide: two(k, [(-.147, low, -.327), (-.134, .489, -.327), (-.061, .603, -.327), (.061, .603, -.327), (.134, .489, -.327), (.147, low, -.327)], [(0, 1, 2, 3, 4, 5)], c, mt(c))      # schließt LANG hinten bündig ab
def gurt(k, c, quasten=None, n=5):
    """Riemen um Brust und Flanken mit Quasten"""
    A = [(-.135, .44, .05), (-.135, .42, .2), (-.06, .4, .32), (.06, .4, .32), (.135, .42, .2), (.135, .44, .05)]; [two(k, [A[i], A[i + 1], (A[i + 1][0], A[i + 1][1] + .03, A[i + 1][2]), (A[i][0], A[i][1] + .03, A[i][2])], [(0, 1, 2, 3)], c, mt(c)) for i in range(5)]
    if quasten: [k.cone(quasten, (x, y + .005, z), .016, -.06, 4, m=mt(quasten)) for x, y, z in ((-.138, .42, .13), (-.1, .41, .27), (0, .4, .33), (.1, .41, .27), (.138, .42, .13))[:n]]
def zaum(k, c, b=None): k.cyl(c, (0, .69, .455), .057, .02, 6, 1, (1.17, 0, 0), m=mt(c)); two(k, [(-.066, .735, .4), (-.06, .7, .45), (-.1, .56, .24), (-.1, .585, .23)], [(0, 1, 2, 3)], c, mt(c)); two(k, [(.066, .735, .4), (.06, .7, .45), (.1, .56, .24), (.1, .585, .23)], [(0, 1, 2, 3)], c, mt(c)); b and k.ball(b, (0, .79, .38), .024, 0, m=mt(b))
def rossstirn(k, c, horn=None): k.rod(c, (0, .742, .33), (0, .668, .5), .069, 6, .7); k.rod(c, (0, .5, .21), (0, .71, .37), .093, 6, .72); horn and k.cone(horn, (0, .765, .41), .018, .1, 4, (.6, 0, 0))
def kamel(k, c=0xcfa56a):
    """Einhöckriges Reitkamel"""
    for i, (x, z) in enumerate(((.07, .2), (-.07, .2), (.07, -.2), (-.07, -.2))):
        with k.part(f'leg{i}', (x, .46, z)): k.rod(c, (0, .03, 0), (0, -.2, 0), .047, 5, .62); k.rod(tint(c, .9), (0, -.19, 0), (0, -.43, 0), .032, 4, .85); k.box(tint(c, .7), (0, -.46, .012), (.07, .035, .085), b=0)
    loft(k, c, [(0, .55, -.31, .04, .05), (0, .56, -.22, .1, .11), (0, .58, -.02, .115, .13), (0, .56, .18, .1, .12), (0, .56, .28, .05, .08)], 7); k.cone(c, (0, .66, -.04), .11, .12, 7); k.rod(c, (0, .56, .24), (0, .54, .4), .062, 5, .85); k.rod(c, (0, .52, .38), (0, .85, .47), .052, 5, .8); k.rod(c, (0, .87, .42), (0, .83, .62), .052, 5, .7); [k.cone(c, (q * .035, .89, .44), .016, .04, 4) for q in (1, -1)]; k.rod(tint(c, .7), (0, .6, -.31), (0, .38, -.36), .016, 4, 1.4); return .45
def elch(k, c=0x8a6a4c, bauch=0xd9cdb8, horn=0xd8c7a4):
    """Nordhirsch mit Schaufeln als Reittier"""
    for i, (x, z) in enumerate(((.075, .19), (-.075, .19), (.075, -.19), (-.075, -.19))):
        with k.part(f'leg{i}', (x, .38, z)): k.rod(c, (0, .03, 0), (0, -.17, 0), .048, 5, .62); k.rod(bauch, (0, -.16, 0), (0, -.34, 0), .03, 4, .9); k.cyl(0x2a211b, (0, -.38, .004), .04, .05, 4, .8, ph=PI / 4)
    loft(k, c, [(0, .49, -.3, .05, .07), (0, .48, -.23, .11, .115), (0, .46, -.04, .115, .12), (0, .48, .17, .115, .14), (0, .53, .28, .06, .08)], 7); k.rod(bauch, (0, .48, .2), (0, .68, .37), .098, 6, .66); k.rod(c, (0, .72, .33), (0, .65, .52), .058, 6, .75); k.ball(bauch, (0, .56, -.31), .045, 0)
    for q in (1, -1):
        B = (q * .03, .75, .34); k.rod(horn, B, (q * .14, .86, .28), .022, 4, .8); two(k, [(q * .11, .83, .28), (q * .22, .84, .33), (q * .31, .87, .37), (q * .27, .92, .33), (q * .35, 1.0, .34), (q * .26, .99, .3), (q * .25, 1.1, .29), (q * .17, 1.0, .27)], [(0, 1, 2, 3), (0, 3, 4, 5), (0, 5, 6, 7)], horn); two(k, [(q * .05, .77, .34), (q * .1, .83, .32), (q * .09, .87, .46)], [(0, 1, 2)], horn); k.cone(c, (q * .07, .74, .32), .024, .07, 4, (0, 0, -q * 1.2))
    return SY + .015
# ---------- Fahnen, Stäbe, Pulverbehälter ----------
def tuch(k, x, y, z, w, h, art='schwalbe', c=T, zier=None, saum=None):
    """Hängendes Banner, Oberkante Mitte (x, y, z); art schwalbe | spitz | gerade | zungen; zier(k) zeichnet das Zeichen um den Ursprung, Blick +z"""
    z += .035; Z = lambda i, j: z + (.03, .012, .03)[i] * (1 if j % 2 else -.3) + .012 * j; R = [0, .5, 1]; V = [(x + (i - 1) * w / 2, y - h * q - {'schwalbe': (0, -.16, 0), 'spitz': (-.18, .14, -.18), 'zungen': (0, 0, 0), 'gerade': (0, 0, 0)}[art][i] * h * (j == 2), Z(i, j)) for j, q in enumerate(R) for i in range(3)]; two(k, V, [(j * 3 + i, j * 3 + 3 + i, j * 3 + 4 + i, j * 3 + 1 + i) for j in range(2) for i in range(2)], c, mt(c))
    if art == 'zungen': [two(k, [(x + w * (i / 4 - .5), y - h * .995, Z(min(2, i // 2), 2)), (x + w * ((i + 1) / 4 - .5), y - h * .995, Z(min(2, (i + 1) // 2), 2)), (x + w * ((i + .5) / 4 - .5), y - h * 1.22, z + .03)], [(0, 1, 2)], c, mt(c)) for i in range(4)]
    if saum: two(k, [(V[0][0], V[0][1] + .002, V[0][2]), (V[2][0], V[2][1] + .002, V[2][2]), (V[2][0], y - h * .11, V[2][2]), (V[0][0], y - h * .11, V[0][2])], [(0, 3, 2, 1)], saum, mt(saum))
    if zier:
        for e in (1, -1):
            with k.at((x, y - h * .5, z + .02 + e * .03), 0 if e > 0 else PI): zier(k)
def wehend(k, p, w, h, c=T, spitz=.5, zier=None, streif=None):
    """Seitlich wehende Fahne ab Mast p (oben), nach −x (über den Rücken der Reihe), spitz = Anteil der Höhe am Ende"""
    x, y, z = p; n = 3; Y = lambda t: h * (1 - (1 - spitz) * t); Zz = lambda i: z - .05 * i + .045 * math.sin(i * 2.1); V = []; [V.extend([(x - w * i / n, y - (h - Y(i / n)) * .5, Zz(i)), (x - w * i / n, y - (h + Y(i / n)) * .5, Zz(i))]) for i in range(n + 1)]
    for i in range(n): q = c if not streif or i % 2 == 0 else streif; two(k, V[2 * i:2 * i + 4], [(0, 2, 3, 1)], q, mt(q))
    zier and [(lambda: (k.st.append(k.st[-1] @ Matrix.Translation((x - w * .34, y - h * .5, z - .03 + e * .04)) @ Matrix.Rotation(0 if e > 0 else PI, 4, 'Y')), zier(k), k.st.pop()))() for e in (1, -1)]
def mast_(k, H, L=1.2, low=-.25, c=WOOD2, r=.018, knauf=GOLD): L += .16; k.rod(c, (H[0], H[1] + low, H[2]), (H[0], H[1] + low + L, H[2]), r, 5); knauf and k.cone(knauf, (H[0], H[1] + low + L, H[2]), .035, .1, 4); return H[0], H[1] + low + L, H[2]
def stab_(k, H, L=.66, low=-.24, c=WOOD, r=.015): k.rod(c, (H[0], H[1] + low, H[2]), (H[0], H[1] + low + L, H[2]), r, 5); return H[0], H[1] + low + L, H[2]
def licht(k, p, r=.056): k.ball(HEIL, p, r, 0, m='g')                     # Heilerlicht: an allen Völkern gleich, damit man Heiler erkennt
def funke(k, P):
    """Glimmende Lunte entlang P"""
    k.tube(ROPE, P, .011, 4); k.ball(0xffb04a, P[-1], .032, 0, .1, m='g'); x, y, z = P[-1]; [k.ball(EMBER, (x + a, y + b, z + c), .011, 0, m='g') for a, b, c in ((.03, .04, .01), (-.04, .05, -.02), (.01, .07, .03))]
LUNTE = [(0, .25, -.03), (.05, .3, .0), (.07, .285, .045), (.12, .3, .08)]      # seitlich, nicht vor dem Gesicht (js/lunte.js holt das bei älteren Modellen nach)
def traggurt(k, c=LEA2): [k.tube(c, [(q * .07, .26, -.15), (q * .085, .2, -.06)], .012, 4) for q in (1, -1)]
