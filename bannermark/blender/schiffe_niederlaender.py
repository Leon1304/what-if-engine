# Schiffe von Volk 42 Niederländer, Gruppe m42, aus dem Baukasten schiffe.py: Fluyt mit Kanonen (u_war_v42) mit birnenförmigem Rumpf – an der Wasserlinie bauchig, oben stark eingezogen –, schmalem Deck, hohem
# schmalem Heck und drei Masten; Tjalk (u_cog_v42), flach und rund mit Seitenschwertern und Spritsegel; Ostindienfahrer der Kompanie (u_troop_v42) mit Heckgalerie, zwei Stückpfortenreihen und Fracht.
# Besatzung der Fluyt (js/voelker_w1.js HULL_W1): Back .50 bei z 1,3, Hüttendeck .80 bei z −1,45, Großdeck .25.
from schiffe import *
from schiffe_polen import riemen22, laterne22
from schiffe_preussen import pforten31, dreieckssegel, aufsegel
vorn = lambda f, wx, wy: (lambda A: lambda x, y, z=0: (lambda q: (q[0], q[1], q[2] + .075))(A(x, y, z)))(aufsegel(f, 2.5, 2.05, wx, wy))      # flach vor dem gewölbten Segel
EIC, EIC2, EIC3, OCK, WE, TEER, GRU, GRU2, SEG = 0x86603c, 0x523826, 0xb48852, 0xe2ae4c, 0xf7f3e8, 0x2f2a2c, 0x2f6b52, 0x255743, 0xf0e6cf
class Birne(Hull):
    """Birnenförmiger Spant: b = größte Breite (bei t0 der Seitenhöhe) im Verhältnis zur Decksbreite w"""
    def __init__(s, L, w, top, keel, b=1.55, t0=.52, voll=.62, rake=(.3, .1)): super().__init__(L, w, top, keel, .5, rake); s.b, s.t0, s.voll = b, t0, voll
    def g(s, t): return 1 + (s.b - 1) * math.sin(PI / 2 * t / s.t0) ** 1.25 if t < s.t0 else s.b * max(0., math.cos((t - s.t0) / (1 - s.t0) * PI / 2)) ** s.voll
    def p(s, u, t, o=0, q=1): a, b = s.top(u), s.keel(u); y = a + (b - a) * t; return (q * (s.w(u) * s.g(t) + o), y, s.z(u, y))
    def x(s, u, y): a, b = s.top(u), s.keel(u); return s.w(u) * s.g(min(1, max(0, (a - y) / (a - b))))
def stufe(t): t = min(1, max(0, t)); return t * t * (3 - 2 * t)
US = [-1, -.86, -.7, -.55, -.44, -.33, -.1, .14, .36, .55, .72, .87, 1]
def rumpf42(k, L, w, top, bow, stern, keel, col, deck, b=1.55, m=6, rail=GOLD, strips=4, rund=.45, e=2.8, t0=.52, rake=.26):
    """stern = (Stufe zum Hüttendeck, weiterer Anstieg bis zum Heck)"""
    h = Birne(L, lambda u: w * ((1 - .93 * u ** e) if u > 0 else (1 - rund * (-u) ** 3)), lambda u: top + bow * max(0, u) ** 2.2 + stern[0] * stufe((-u - .33) / .22) + stern[1] * max(0, (-u - .5) * 2) ** 1.4, lambda u: keel + .24 * abs(u) ** 4, b, t0, .62, (rake, 0))
    shell(k, h, col, 0, m, deck, .045, .016, inner=EIC, strips=strips, rail=rail, rh=.022, ends=(EIC2, EIC2), us=US); return h
def huette(k, h, y, y0):
    """Hüttendeck im Heck, Bordwand steht darüber; Schott mit Tür und Fenstern nach vorn"""
    dais(k, h, (-.99, -.86, -.7, -.55, -.5), y, y0, (CUT, EIC3), WE); z = h.z(-.5, y); x = h.x(-.5, y); k.box(T, (0, y0, z + .008), (.2, (y - y0) * .74, .02), b=0, m='t'); [fenster_s(k, (q * x * .62, y0 + (y - y0) * .44, z + .008), .1, .13) for q in (1, -1)]; k.box(GOLD, (0, y - .01, z + .012), (x * 1.8, .03, .03), b=0)
def seitenfenster(k, h, U, y, w=.13, hh=.14):
    for s in (1, -1):
        for u in U: k.box(GOLD, (s * (h.x(u, y) + .012), y - hh / 2 - .02, h.z(u, y)), (.03, hh + .04, w + .04), (0, 0, s * .22), b=0); k.box(0xffd98a, (s * (h.x(u, y) + .02), y - hh / 2, h.z(u, y)), (.03, hh, w), (0, 0, s * .22), b=0, m='g')
def pfeile_s(k, P, r, c=GOLD, beide=True, n=3):
    """Pfeilbündel auf Segel, Heck oder Bord; P(x, y, z) liefert den Punkt auf der Fläche"""
    for e in ((1, -1) if beide else (1,)):
        for i in range(n):
            a = (i - (n - 1) / 2) * .4; S, C_ = math.sin(a), math.cos(a); q = lambda u, v: P((u * C_ + v * S) * r, (v * C_ - u * S) * r, (.006 + .001 * i) * e); F = tuple(range(3)); k.add([q(-.06, -.9), q(.06, -.9), q(.06, .6), q(-.06, .6)], [(0, 1, 2, 3)[::e]], c, jit=0); k.add([q(-.2, .5), q(.2, .5), q(0, 1.05)], [F[::e]], c, jit=0)
        k.add([P(x * r, y * r, .011 * e) for x, y in ((-.3, -.25), (.3, -.25), (.3, .02), (-.3, .02))], [(0, 1, 2, 3)[::e]], WE, jit=0)
def segel(k, z, w1, w2, y1, y2, B=.26, c=SEG, edge=None, nx=4, ny=3, arch=.08): f = sheet_(k, w1, w2, y1, y2, z + .05, B, nx, ny, c, mt(c), arch=arch, edge=edge); yard_(k, w1, y1 + .02, z + .05, r=.022); return f
def wimpel42(k, p, l=.7):
    x, y, z = p; Q = [(0, 0, .1), (.03, .33, .075), (0, .66, .05), (.03, 1., .0)]; [two(k, [(x + a, y, z - t * l), (x + a, y + b, z - t * l), (x + a2, y + b2, z - t2 * l), (x + a2, y, z - t2 * l)], [(0, 1, 2, 3)], c, mt(c)) for (a, t, b), (a2, t2, b2), c in zip(Q, Q[1:], (T, WE, T))]
def heckflagge42(k, p, w=.55, l=.36):
    """Flagge am Heckstock: Spielerfarbe mit weißem Mittelstreifen"""
    x, y, z = p; k.rod(EIC2, (x, y - .3, z + .06), (x, y + l + .12, z - .1), .02, 5); k.ball(GOLD, (x, y + l + .14, z - .1), .03, 0); f = lambda u: .05 * math.sin(u * 7); U = [i / 4 * w for i in range(5)]; [two(k, [(x + f(u), y + q * l, z - .1 - u) for u in U for q in (a, b)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(4)], c, mt(c)) for a, b, c in ((0, .36, T), (.36, .64, WE), (.64, 1, T))]
def mars(k, y, z, r=.13): lat(k, [(r * .55, 0), (r, .03), (r, .08)], EIC2, 8, (0, y, z), cap=EIC3)
def wanten(k, H, z, x, y=.5, d=.28): [ropeline(k, [(0, H, z), (q * x, y, z + a)], .008) for q in (1, -1) for a in (-d, -d * .3)]
def spiegel42(k, z, P, c=T, rahm=GOLD, d=.06):
    """Heckspiegel aus halbem Umriss P = [(x, y) von unten nach oben], Blick nach hinten"""
    with k.at((0, 0, z), PI): V = [(-x, y) for x, y in P] + [(x, y) for x, y in P[::-1]]; n = len(V); k.add([(x, y, 0) for x, y in V] + [(x, y, -d) for x, y in V], [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], c, mt(c), jit=.02); k.tube(rahm, [(x, y, .012) for x, y in V], .024, 4)
def fenster_s(k, p, w=.12, h=.15, ry=0): 
    with k.at(p, ry): k.box(WE, (0, -.02, 0), (w + .04, h + .04, .02), b=0); k.box(0xffd98a, (0, 0, .008), (w, h, .02), b=0, m='g'); k.box(WE, (0, 0, .013), (.014, h, .02), b=0)
def u_war_v42(k):                                                       # Fluyt mit Kanonen
    L = 4.3; h = rumpf42(k, L, .4, .5, .26, (.42, .22), -.42, lambda j, i: ((T, 't') if j == 0 else (WE, 'v') if j == 1 else (mix(EIC3, EIC, (j * .45 + i * .13) % 1), 'v') if j < 4 else (TEER, 'v')), .25, 1.62); stem(k, h, 1, EIC2, .055, .08); k.box(EIC2, (0, -.36, -2.2), (.05, .8, .16), b=0)
    dais(k, h, (.44, .62, .8, .95), .5, .25, (CUT, EIC3), EIC); pforten31(k, h, (-.42, -.2, .02, .24, .44), .16); huette(k, h, .775, .25); seitenfenster(k, h, (-.64, -.82), .72)
    zz = -2.17; spiegel42(k, zz, [(.2, .3), (.33, .56), (.33, .98), (.25, 1.18), (.12, 1.3)], WE, d=.05); two(k, [(q * x, y, zz - .008) for q, x, y in ((1, .3, .82), (-1, .3, .82), (-1, .3, .97), (-1, .23, 1.15), (-1, .11, 1.265), (1, .11, 1.265), (1, .23, 1.15), (1, .3, .97))], [tuple(range(8))], T, 't')
    with k.at((0, 1.03, zz - .014), PI): pfeile_s(k, lambda x, y, z=0: (x, y, .004 + abs(z)), .15, GOLD, False)
    [fenster_s(k, (x, .57, zz - .008), .13, .16, PI) for x in (-.14, .14)]; laterne22(k, (0, 1.44, zz - .04)); heckflagge42(k, (0, 1.42, zz + .16), .55, .36)
    x, y, z = bug(h); k.rod(EIC2, (0, .62, 1.55), (0, 1.12, 2.95), .034, 6, .6); [k.beam(EIC2, (s * .12, y - .12, z - .2), (s * .02, y + .02, z + .3), .04, .06, 0) for s in (1, -1)]; k.blob(GOLD, (0, y + .1, z + .32), (.045, .07, .08), 0, .05); k.cone(GOLD, (0, y + .14, z + .36), .03, .08, 4, (PI / 2, 0, 0)); two(k, [(-.2, .92, 2.5), (.2, .92, 2.5), (.18, .64, 2.56), (-.18, .64, 2.56)], [(0, 1, 2, 3)], T, 't'); k.rod(WOOD2, (-.23, .93, 2.5), (.23, .93, 2.5), .014, 4)
    cask(k, (.27, .25, .3), .5); k.box(EIC, (0, .25, -.62), (.34, .06, .3), b=0); k.box(TEER, (0, .31, -.62), (.26, .012, .22), b=0); k.cyl(ROPE, (.25, .25, -.75), .08, .05, 8); [k.ball(IRON, (-.3, .29, -.1 - i * .07), .03, 0) for i in range(3)]; riemen22(k, h, L, .3, 4, -.5, .43, .72, -.42)
    def m(k):
        k.rod(WOOD, (0, 0, -.12), (0, 2.95, -.12), .05, 7, .55); f = segel(k, -.12, 1.3, 1.42, 1.62, .66, .32, SEG, T, 5, 4, .1); pfeile_s(k, vorn(f, 1.35, .8), .3, 0xc99a34, False); segel(k, -.14, .92, 1.16, 2.24, 1.7, .22, T, None, 4, 3); segel(k, -.14, .58, .78, 2.68, 2.32, .1, SEG, None, 3, 2, .03); mars(k, 1.62, -.17); wanten(k, 1.65, -.12, .44, .24)
        k.rod(WOOD, (0, .1, .92), (0, 2.45, .92), .042, 7, .55); segel(k, .92, 1.02, 1.14, 1.42, .74, .27, SEG, T, 4, 3); segel(k, .9, .72, .92, 1.98, 1.5, .18, T, None, 4, 3); mars(k, 1.42, .88, .11); wanten(k, 1.45, .92, .36, .3, .24)
        k.rod(WOOD, (0, .4, -1.18), (0, 1.95, -1.18), .034, 6, .6); g = lambda i, j: (.1 * math.sin(PI * i / 3) * math.sin(PI * j / 3 * .8 + .3), 1.02 + (.42 + .4 * i / 3) * j / 3, -1.2 - .82 * (i / 3) * (1 - .15 * j / 3)); [two(k, [g(i, j), g(i + 1, j), g(i + 1, j + 1), g(i, j + 1)], [(0, 1, 2, 3)], T, 't') for i in range(3) for j in range(3)]; k.rod(WOOD2, (0, 1.42, -1.16), (0, 1.86, -1.96), .018, 4)
        dreieckssegel(k, (0, 1.95, 1.0), (0, .86, 2.75), (.1, .72, 1.5), SEG); wimpel42(k, (0, 2.92, -.12), .9); wimpel42(k, (0, 2.42, .92), .6)
    mast_(k, m, .25, 0)
def u_cog_v42(k):                                                       # Tjalk: flacher runder Frachtkahn mit Seitenschwertern, Spritsegel, Kajüte und Käseladung
    L, W, D = 3.9, .74, .32; h = Birne(L, lambda u: W * (1 - .62 * abs(u) ** 4.5), lambda u: D + .16 + .2 * max(0, u) ** 3 + .16 * max(0, -u) ** 3, lambda u: -.3 + .16 * abs(u) ** 4, 1.12, .4, .42, (.1, .06)); shell(k, h, lambda j, i: ((T, 't') if j == 0 else (WE, 'v') if j == 1 else (mix(EIC, EIC2, (j * .4 + i * .17) % 1), 'v')), 14, 5, D, .05, .018, strips=5, rail=EIC3, rh=.03, ends=(EIC, EIC)); stem(k, h, 1, EIC2, .06, .12); k.ball(GOLD, bug(h, 1, .16, .02), .06, 0)
    with k.at((0, D, -1.2)):                                            # Roof
        k.box(GRU, (0, 0, 0), (.86, .34, .78), b=0); [k.box(WE, (q * .43, 0, z), (.04, .34, .04), b=0) for q in (1, -1) for z in (-.38, .38)]; P = [(-.49, .33), (-.3, .44), (0, .48), (.3, .44), (.49, .33)]; k.add([(x, y, z) for z in (.45, -.45) for x, y in P], [(i, i + 1, 6 + i, 5 + i) for i in range(4)][0:0] + [(i, 5 + i, 6 + i, i + 1)[::-1] for i in range(4)] + [(0, 1, 2, 3, 4)[::-1], (5, 6, 7, 8, 9)], 0xd0703c, jit=.04); k.box(T, (.12, 0, .4), (.22, .3, .02), b=0, m='t'); fenster_s(k, (-.22, .14, .395), .15, .12); [fenster_s(k, (q * .432, .14, z), .14, .12, q * PI / 2) for q in (1, -1) for z in (-.18, .18)]; k.cyl(TEER, (.25, .42, -.2), .045, .2, 6); k.cyl(GOLD, (.25, .6, -.2), .055, .03, 6)
    for s in (1, -1):                                                   # Seitenschwerter
        x = h.x(0, .2) + .055; Q = [(.5, .36), (.3, .5), (.12, .42), (.02, .0), (-.12, -.22), (.32, -.3), (.55, -.05)]; Q = [(.18, .46), (.02, .46), (-.3, .04), (-.42, -.2), (-.16, -.32), (.1, -.24), (.2, .1)]; k.add([(s * (x + o), y, z) for o in (.0, .035) for z, y in Q], [f if s > 0 else f[::-1] for f in [tuple(range(7)), tuple(range(13, 6, -1))]] + [(i, 7 + i, 7 + (i + 1) % 7, (i + 1) % 7) if s > 0 else (i, (i + 1) % 7, 7 + (i + 1) % 7, 7 + i) for i in range(7)], EIC3, jit=.04); k.cyl(IRON, (s * (x + .04), .4, .1), .03, .02, 6, 1, (0, 0, -s * PI / 2)); two(k, [(s * (x + .038), y, z) for z, y in ((-.24, .06), (.17, .06), (.18, .16), (-.17, .16))], [(0, 1, 2, 3)], T, 't')
    k.box(EIC2, (0, -.26, -L / 2 - .04), (.06, .8, .26), b=0); k.tube(EIC3, [(0, .56, -1.98), (0, .72, -1.7), (0, .84, -1.45)], .024, 4); laterne22(k, (.0, .82, -2.02)); heckflagge42(k, (-.0, .84, -1.98), .46, .3)
    def laib(p, r=.09, n=1, c=(0xd59d3c, 0xe0ae4c, 0xecc26a)): [lat(k, [(r * .88, 0), (r, .042), (r * .88, .085)], [c[0], c[1]], 7, (p[0], p[1] + i * .085, p[2]), cap=c[2]) for i in range(n)]
    k.box(EIC2, (0, D, -.42), (.8, .07, .6), b=0); [laib((x, D + .07, z), .092, 2 if (i + j) % 2 else 1, (0xa93a2a, 0xbf4430, 0xcc5640) if i == 1 else (0xd59d3c, 0xe0ae4c, 0xecc26a)) for i, x in enumerate((-.24, 0, .24)) for j, z in enumerate((-.6, -.4))]; [k.box(0x8f7a55, (x, D, .42), (.24, .15, .26), b=0) for x in (-.42, .42)]; [k.cone(c, (x + a, D + .25, .42 + b), .035, -.09, 4, m=mt(c)) for x in (-.42, .42) for a, b, c in ((-.06, -.06, 0xe0372f), (.06, -.06, 0xf4c22c), (-.06, .06, T), (.06, .06, 0xe0372f))]; cask(k, (.45, D, 0), .6); riemen22(k, h, L, D + .1, 2, .55, .5, .5, -D * .75)
    def m(k):
        k.rod(WOOD, (0, 0, .28), (0, 2.35, .28), .05, 7, .55); k.rod(WOOD2, (0, .5, .26), (.12, 2.3, -1.15), .026, 5, .7); n = 5; P = lambda u, v: (.05 + .24 * math.sin(PI * u) * math.sin(PI * (.2 + .7 * v)) + .1 * u, (1.9 + .42 * u) * v + (.52 + .22 * u) * (1 - v), .24 - (1.38 + .1 * (1 - v)) * u * (1 if v else 1)); [two(k, [P(i / n, j / 4), P((i + 1) / n, j / 4), P((i + 1) / n, (j + 1) / 4), P(i / n, (j + 1) / 4)], [(0, 1, 2, 3)], SEG if j == 1 else tint(T, (1, .94)[(i + j) % 2]), 'v' if j == 1 else 't') for i in range(n) for j in range(4)]
        def auf(x, y, z=0): q = P(.5 + x / 1.45, .6 + y / 1.5); return q[0] + math.copysign(.035, z) + z * 2, q[1], q[2]
        pfeile_s(k, auf, .26, 0xe0b040)
        dreieckssegel(k, (0, 1.95, .32), (0, .42, 1.85), (.1, .4, .62), SEG, 'v', .14); [ropeline(k, [(0, 2.1, .28), (q * .68, .2, .1)], .009) for q in (1, -1)]; wimpel42(k, (0, 2.34, .28), .7)
    k.box(EIC2, (0, D, .28), (.22, .1, .22), b=0); mast_(k, m, D, 0)
def u_troop_v42(k):                                                     # Ostindienfahrer der Kompanie: großer Rumpf, zwei Pfortenreihen, Heckgalerie, drei Masten, Gewürzballen und Kisten
    L, W, D = 5.5, .74, .5; h = rumpf42(k, L, W, D + .2, .3, (.42, .26), -.3, lambda j, i: ((T, 't') if j == 0 else (OCK, 'v') if j == 1 else (GRU, 'v') if j == 2 else (mix(EIC3, EIC, (j * .45 + i * .13) % 1), 'v') if j < 4 else (TEER, 'v')), D, 1.24, m=5, rund=.38, e=3., strips=4); stem(k, h, 1, EIC2, .06, .1); pforten31(k, h, (-.3, -.12, .06, .24, .42), .24); k.box(EIC2, (0, -.32, -L / 2 - .05), (.06, 1.0, .2), b=0)
    huette(k, h, D + .46, D); seitenfenster(k, h, (-.62, -.76, -.9), .84, .16, .16)
    zz = -L / 2 - .03; spiegel42(k, zz, [(.34, .3), (.55, .66), (.55, 1.16), (.42, 1.44), (.2, 1.62)], WE, d=.06); two(k, [(q * x, y, zz - .008) for q, x, y in ((1, .51, 1.06), (-1, .51, 1.06), (-1, .51, 1.15), (-1, .39, 1.41), (-1, .185, 1.58), (1, .185, 1.58), (1, .39, 1.41), (1, .51, 1.15))], [tuple(range(8))], T, 't')
    with k.at((0, 1.3, zz - .014), PI): pfeile_s(k, lambda x, y, z=0: (x, y, .004 + abs(z)), .19, GOLD, False)
    [fenster_s(k, (x, .77, zz - .012), .19, .2, PI) for x in (-.36, 0, .36)]; k.box(GOLD, (0, 1.03, zz - .03), (1.12, .035, .07), b=0); k.box(GOLD, (0, .69, zz - .03), (1.08, .03, .07), b=0); [fenster_s(k, (x, .46, zz - .012), .14, .13, PI) for x in (-.19, .19)]; [laterne22(k, (x, 1.72, zz - .03)) for x in (-.36, .36)]; heckflagge42(k, (0, 1.76, zz + .2), .7, .46)
    y, z = bug(h)[1:]; k.rod(EIC2, (0, .9, 2.1), (0, 1.5, 3.75), .042, 6, .6); k.blob(GOLD, (0, y + .1, z + .34), (.06, .09, .1), 0, .05); [k.beam(EIC2, (s * .16, y - .14, z - .25), (s * .02, y + .02, z + .32), .045, .07, 0) for s in (1, -1)]; two(k, [(-.27, 1.26, 3.2), (.27, 1.26, 3.2), (.24, .92, 3.28), (-.24, .92, 3.28)], [(0, 1, 2, 3)], T, 't'); k.rod(WOOD2, (-.3, 1.27, 3.2), (.3, 1.27, 3.2), .016, 4)
    [crate(k, p, .26, .22) for p in ((.44, D, -.95), (.44, D, -.62), (-.46, D, -.9))]; crate(k, (.44, D + .22, -.78), .24, .2); cask(k, (-.46, D, -.55), .75); [k.blob(c, (x, D + .09, z), (.11, .1, .13), 0, .07) for x, z, c in ((.46, .55, 0xe9dcc0), (.44, .85, 0xd2b98a), (-.46, .6, 0xe9dcc0))]; k.box(EIC, (0, D, -.1), (.4, .07, .5), b=0); k.box(TEER, (0, D + .07, -.1), (.32, .012, .42), b=0); riemen22(k, h, L, D + .1, 4, -.4, .52, .5, -D * .75)
    def m(k):
        k.rod(WOOD, (0, 0, -.45), (0, 3.2, -.45), .055, 7, .55); f = segel(k, -.45, 1.7, 1.86, 1.9, .82, .38, SEG, T, 5, 4, .12); pfeile_s(k, vorn(f, 1.75, .9), .38, 0xc99a34, False); segel(k, -.47, 1.2, 1.5, 2.6, 2.0, .26, T, None, 4, 3); segel(k, -.47, .74, 1.0, 3.04, 2.68, .12, SEG, None, 3, 2, .04); mars(k, 1.92, -.5, .15); wanten(k, 1.95, -.45, .78, .2)
        k.rod(WOOD, (0, 0, 1.05), (0, 2.7, 1.05), .048, 7, .55); segel(k, 1.05, 1.36, 1.5, 1.68, .86, .32, SEG, T, 4, 3); segel(k, 1.03, .96, 1.2, 2.28, 1.76, .22, T, None, 4, 3); mars(k, 1.7, 1.0, .13); wanten(k, 1.7, 1.05, .7, .24, .26)
        k.rod(WOOD, (0, .3, -1.75), (0, 2.2, -1.75), .04, 6, .6); g = lambda i, j: (.12 * math.sin(PI * i / 3) * math.sin(PI * j / 3 * .8 + .3), 1.3 + (.4 + .42 * i / 3) * j / 3, -1.78 - .95 * (i / 3) * (1 - .15 * j / 3)); [two(k, [g(i, j), g(i + 1, j), g(i + 1, j + 1), g(i, j + 1)], [(0, 1, 2, 3)], T, 't') for i in range(3) for j in range(3)]; k.rod(WOOD2, (0, 1.58, -1.74), (0, 2.06, -2.66), .02, 4)
        dreieckssegel(k, (0, 2.2, 1.12), (0, .92, 3.5), (.12, .75, 1.9), SEG); wimpel42(k, (0, 3.16, -.45), 1.); wimpel42(k, (0, 2.66, 1.05), .7)
    mast_(k, m, D, 0)
ALL = {'u_war_v42': lift(u_war_v42), 'u_cog_v42': lift(u_cog_v42), 'u_troop_v42': lift(u_troop_v42)}
