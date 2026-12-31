# Schiffe von Volk 59 Māori, Gruppe m59, aus dem Baukasten schiffe.py: Waka taua (u_war_v59), sehr lang und schmal, durchbrochenes Bugbrett und noch höheres Heck aus schlichten Farnspiralen mit Federbändern, viele Paddel, Federstandarte ·
# Waka tētē (u_cog_v59), schlichter, mit dreieckigem Mattensegel und Fracht · Große Waka tētē (u_troop_v59) mit Mattendach. Keine Bugfigur: nur Brett, Spirale und Kerben (y = 0 ist die Wasserlinie).
# Besatzung der Waka taua (js/voelker_w3a.js HULL_W3A): Bug .41 bei z 1.35, Heck .42 bei z −1.45; Rumpf .78-mal so breit wie üblich.
from schiffe import *
import maori as P
from mathutils import Vector
RO, RO2, SW, WE, HO, HO2, HO3, SI, SI2, SI3 = P.RO, P.RO2, P.SW, P.WE, P.HO, P.HO2, P.HO3, P.SI, P.SI2, P.SI3
def kb(k, c, p, d, r=(0, 0, 0)): k.box(c, p, d, r, b=0, m=mt(c))
def spir(k, y, z, R, d=1, c=RO, a0=0., um=1.6, r=.028, n=13):
    """Offene Spirale im Längsschnitt (x = 0)"""
    k.tube(c, [(0, y + math.sin(a0 + d * i / n * TAU * um) * R * (1 - .8 * i / n), z + math.cos(a0 + d * i / n * TAU * um) * R * (1 - .8 * i / n)) for i in range(n + 1)], [r * (1.1 - .4 * i / n) for i in range(n + 1)], 4)
def feder(k, a, b, w=.05, c=WE):
    """Schmale Feder von a nach b, von beiden Seiten sichtbar"""
    a, b = Vector(a), Vector(b); m = a.lerp(b, .6); q = (b - a).cross(Vector((1, 0, 0))); q = q.normalized() * w * .5 if q.length > .01 else Vector((0, 0, w * .5)); two(k, [a, m - q, b, m + q], [(0, 1, 2, 3)], c, mt(c))
def tauihu(k, y, z, s=1.):
    """Bugbrett: durchbrochen, zwei Spiralen im Rahmen, langer Schnabel nach vorn, Federn an der Oberkante"""
    with k.at((0, y, z), 0, s):
        kb(k, RO2, (0, -.1, .1), (.09, .14, .78)); k.tube(RO, [(0, .0, .44), (0, .06, .66), (0, .15, .86)], [.05, .042, .02], 5); k.tube(RO, [(0, .02, -.3), (0, .34, -.32), (0, .54, -.16), (0, .56, .06), (0, .42, .28), (0, .2, .42), (0, .02, .5)], .032, 5); spir(k, .27, -.1, .19, 1, RO, -PI / 2); spir(k, .19, .22, .13, -1, RO, PI, 1.4, .024, 10)
        [k.rod(WE, (0, .04, a), (0, .12, a), .016, 3) for a in (-.24, .06, .36)]; [feder(k, (0, a, b), (0, a + .13, b - .05 + c), .05, (WE, T)[i % 2]) for i, (a, b, c) in enumerate(((.42, -.3, -.06), (.52, -.2, -.03), (.57, -.05, 0), (.55, .09, .04), (.44, .25, .08)))]
        for q in (1, -1): k.tube(HO3, [(q * .04, .02, .4), (q * .2, .22, .72), (q * .32, .3, 1.0)], .01, 3); [feder(k, (q * (.04 + .28 * t), .02 + .29 * t, .4 + .6 * t), (q * (.04 + .28 * t), -.07 + .29 * t, .37 + .6 * t), .045, WE) for t in (.45, .7, .97)]
def taurapa(k, y, z, s=1., H=1.35):
    """Heckbrett: hoch und schlank, zwei Holme, dazwischen Spiralen und Stege, Federband in Spielerfarbe"""
    with k.at((0, y, z), 0, s):
        g = lambda t, o: (0, H * t, -.1 - .34 * t ** 1.6 + o * (1 - .45 * t)); k.tube(RO, [(0, -.14, .26)] + [g(i / 5, .2) for i in range(6)], [.045, .04, .036, .034, .032, .03, .026], 5); k.tube(RO, [(0, -.14, -.02)] + [g(i / 5, -.14) for i in range(6)] + [g(1.05, .03), g(1, .2)], [.045, .042, .038, .036, .034, .032, .03, .028, .024], 5); kb(k, RO2, (0, -.2, .1), (.08, .17, .46))
        [spir(k, g(t, .03)[1], g(t, .03)[2], R, d, RO, a, 1.35, .02, 9) for t, R, d, a in ((.16, .13, 1, 0), (.42, .115, -1, PI), (.65, .098, 1, 0), (.86, .08, -1, PI))]; [k.rod(WE, g(t, .18), g(t, -.12), .013, 3) for t in (.03, .29, .54, .76, .96)]
        for i in range(6): t = .3 + .14 * i; a = Vector(g(t, -.16)); feder(k, a, a + Vector((0, -.16, -.13)), .085, (T, WE)[i % 2])
        two(k, [g(1.02, 0), (0, H * .92, -.72), (0, H * .5, -.8), (0, H * .56, -.68), (0, H * .86, -.6)], [(0, 1, 2, 3, 4)], T, 't'); [feder(k, g(1.03, .05), (0, H * 1.17, -.46 + a), .07, c) for a, c in ((-.08, WE), (.03, T), (.14, WE))]
def paddel(k, h, y, n, z0, d, l=.34, lo=-.34):
    """Paddel mit Blattform, jede Seite ein Teil; sie beginnen an der Bordwand, die zum Bug hin schmaler wird"""
    Z = [z0 + i * d for i in range(n)]; X = [h.x(z / h.L, y) for z in Z]; x0, zm = sum(X) / n, sum(Z) / n
    for s in (1, -1):
        with k.part('oarL' if s > 0 else 'oarR', (s * x0, y, zm)):
            for i, (z, x) in enumerate(zip(Z, X)):
                A, B = Vector((s * (x - x0 - .1), .2, z - zm)), Vector((s * (x - x0 + l), lo, z - zm)); r = (B - A).normalized(); e = Vector((-r.y, r.x, 0)) * .25 + Vector((0, 0, .97)); k.rod(HO3, A, B, .016, 4); f = lambda t, w: B + r * t + e * w; two(k, [f(-.05, 0), f(.03, -.05), f(.14, -.055), f(.25, 0), f(.14, .055), f(.03, .05)], [(0, 1, 2, 3, 4, 5)], T if i % 2 else RO, mt(T if i % 2 else RO))
def bord(j, i):                                                         # Bordbrett in Spielerfarbe, darunter schwarze Naht, dann dunkler Stamm
    return (T, 't') if j == 0 else ((SW, 'v') if j == 1 else (mix(0x6e432b, 0x55331f, (j * .45 + i * .19) % 1), 'v'))
def naht(k, h, U, y=.0):
    """Federbüschel an der Naht zwischen Stamm und Bordbrett"""
    for s in (1, -1):
        for i, u in enumerate(U): t = h.top(u) * .74; a = Vector(h.q(u, t, .03, s)); b = Vector(h.q(u, t - .12, .055, s)); w = Vector((0, 0, .04)); two(k, [a - w, a + w, b], [(0, 1, 2)], WE)
def rumpf59(k, L, w, top, bow, stern, deck, n=16, full=.5):
    return rumpf(k, L, w, top, bow, stern, -.34, (.22, .16), bord, deck=deck, n=n, e=2.6, strips=4, rail=RO, ends=(RO2, RO2), full=full, pb=3)
def ra(k, z, H, w, y0, ry=.5, n=6, C=(SI3, T, T, SI2, T, SI3), B=.14, r=.036):
    """Rā: dreieckiges Mattensegel, Spitze unten, zwischen Mast und Spiere, Federn an der Oberkante"""
    k.rod(HO, (0, 0, z), (0, H, z), r, 6, .7); h = H * .93 - y0
    with k.at((0, 0, z + .05), ry):
        S = lambda t, u: (-.06 + w * t * u, y0 + h * t - .1 * u * t + .0, .02 + B * math.sin(PI * u) * t); k.rod(HO3, S(-.03, 1), S(1.07, 1.0), .022, 5)
        for i in range(n): c = C[i]; [two(k, [S(i / n, j / 3), S(i / n, (j + 1) / 3), S((i + 1) / n, (j + 1) / 3), S((i + 1) / n, j / 3)], [(0, 1, 2, 3)], tint(c, (1, .95)[j % 2]), mt(c)) for j in range(3)]
        for q in (1, -1): [k.add([(x, y, zz + q * .012) for x, y, zz in (S(.51, a), S(.51, a + .16), S(.64, a + .08))], [(0, 1, 2)[::q]], SW, jit=0) for a in (.08, .3, .52, .74)]
        for i in range(6): a = Vector(S(1, i / 5)); feder(k, a, a + Vector((.03 * (i - 2), .15, 0)), .05, (SW, WE)[i % 2])
    [ropeline(k, [(0, H * .92, z), (q * .34, .08, z - .5)], .009) for q in (1, -1)]
def standarte(k, H=1.75):
    """Federstandarte: Stab mit Federkränzen und Behang in Spielerfarbe"""
    k.rod(HO2, (0, 0, 0), (0, H, 0), .03, 6, .75); [rev_(k, [(.03, y), (.12 * s, y - .09), (.06 * s, y + .05)], c) for y, s, c in ((H * .62, 1.0, WE), (H * .97, 1.1, SW))]; F = lambda u, v: (.05 * math.sin(u * 4.5), H * .92 - v * (.62 - .12 * u), -.02 - .62 * u)
    for i in range(3): two(k, [F(i / 3, 0), F((i + 1) / 3, 0), F((i + 1) / 3, 1), F(i / 3, 1)], [(0, 1, 2, 3)], T, 't')
    for i in range(5): u = (i + .5) / 5; a = Vector(F(u, 1)); feder(k, a, a + Vector((0, -.16, -.02)), .1, (WE, SW)[i % 2])
    for q in (1, -1): P.koru(k, (q * .05, H * .92 - .29, -.33), .15, WE, q * PI / 2, 1, 0, 9)
    for i in range(7): a = i / 7 * TAU; feder(k, (0, H, 0), (math.sin(a) * .14, H + .26, math.cos(a) * .14), .07, (WE, T, RO)[i % 3])
def rev_(k, R, c): lat(k, R, c, 7, cap=False)
def sitze(k, h, Z, D, y=.12): [kb(k, HO3, (0, D + y, z), (2 * h.x(z / h.L, D + y) - .06, .03, .11)) for z in Z]
def u_war_v59(k):                                                       # Waka taua
    L = 4.6; h = rumpf59(k, L, .39, .45, .2, .34, .25, 18, .5); dais(k, h, (.46, .62, .82), .41, .25, (HO3, HO), HO2); dais(k, h, (-.88, -.72, -.5), .42, .25, (HO3, HO), HO2); y, z = bug(h)[1:]; tauihu(k, y + .02, z - .16, 1.02); y, z = bug(h, -1)[1:]; taurapa(k, y + .02, z + .1, 1.02, 1.42)
    sitze(k, h, (-.85, -.48, -.12, .5, .85), .25); naht(k, h, [-.86 + i * .132 for i in range(14)]); paddel(k, h, .44, 8, -1.12, .315)
    with k.at((.17, .27, -.3), .06): P.kete(k, (0, 0, 0), .8, 0xb8643a)
    [k.rod(HO, (-.2, .3 + i * .025, -.75), (-.17, .3 + i * .025, .6), .014, 4) for i in range(2)]; [k.rod(HO2, (q * .16, .4, -1.75), (q * .2, 1.0, -1.88), .016, 4) for q in (1, -1)]; [feder(k, (q * .2, 1.0, -1.88), (q * .22, 1.2, -1.92), .07, T) for q in (1, -1)]
    mast_(k, standarte, .25, .1)
def u_cog_v59(k):                                                       # Waka tētē mit Fracht
    L, D = 4.0, .32; h = rumpf59(k, L, .56, .52, .2, .24, D, 16, .6); y, z = bug(h)[1:]; k.tube(RO, [(0, y - .3, z - .06), (0, y + .06, z + .02), (0, y + .26, z + .16)], [.07, .06, .03], 5); spir(k, y + .22, z - .12, .13, 1, RO, -PI / 2, 1.4, .026, 10); y, z = bug(h, -1)[1:]; taurapa(k, y + .02, z + .1, .72, 1.1)
    sitze(k, h, (-.62, -.1, .55), D, .1); naht(k, h, [-.8 + i * .16 for i in range(11)]); paddel(k, h, D + .18, 4, -.6, .42, .36, -.42); [P.kete(k, (x, D, z), 1.05, c) for x, z, c in ((-.24, -1.12, 0xb8643a), (.05, -1.2, 0xd8a85a), (-.2, -.86, 0x8a3a4a), (.24, -.36, 0xe8dcb4))]
    [k.rod((T, SI3)[i % 2], (.24, D + .06 + .1 * (i == 2), -1.2 + .13 * (i % 2) + .06 * (i == 2)), (.26, D + .06 + .1 * (i == 2), -.8), .055, 6, m=mt((T, SI3)[i % 2])) for i in range(1)]; k.blob(P.GS, (-.22, D + .07, -.34), (.12, .1, .1), 0, .1); k.blob(P.GS2, (-.24, D + .06, .26), (.09, .08, .09), 0, .1)
    mast_(k, lambda k: ra(k, 0, 2.2, 1.35, .42, PI / 2 - .55), D, .15)
def u_troop_v59(k):                                                     # Große Waka tētē mit Mattendach
    L, D = 5.6, .5; h = rumpf59(k, L, .78, .74, .24, .3, D, 20, .62); y, z = bug(h)[1:]; k.tube(RO, [(0, y - .36, z - .06), (0, y + .06, z + .03), (0, y + .32, z + .2)], [.085, .075, .035], 5); spir(k, y + .28, z - .15, .17, 1, RO, -PI / 2, 1.5, .032, 11); y, z = bug(h, -1)[1:]; taurapa(k, y + .02, z + .12, .9, 1.25)
    [k.rod(HO, (q * .5, D, zz), (q * .5, D + .52, zz), .026, 5) for q in (1, -1) for zz in (-1.72, -.72)]; n = 6; g = lambda i, zz, o=0.: (-math.cos(i / n * PI) * (.58 + o), D + .5 + math.sin(i / n * PI) * (.32 + o), zz)      # Mattendach
    for j in range(4): a, b = -1.84 + j * .31, -1.84 + (j + 1) * .31; c = (T, SI3)[j % 2]; two(k, [g(i, zz) for zz in (a, b) for i in range(n + 1)], [(i, i + 1, i + n + 2, i + n + 1) for i in range(n)], c, mt(c))
    [k.tube(RO, [g(i, zz, .01) for i in range(n + 1)], .024, 4) for zz in (-1.84, -1.22, -.6)]; [P.kete(k, (x, D, zz), 1.15, c) for x, zz, c in ((-.28, -1.5, 0xb8643a), (.05, -1.55, 0xd8a85a), (-.3, -1.15, 0x8a3a4a))]; [k.rod(c, (.3, D + .08, -1.6 + i * .2), (.05, D + .08, -1.6 + i * .2 + .02), .07, 6, m=mt(c)) for i, c in enumerate((SI3, T, SI2)) if i]
    sitze(k, h, (-.35, .5, .9), D, .1); naht(k, h, [-.84 + i * .12 for i in range(15)]); paddel(k, h, D + .2, 6, -.95, .42, .42, -.6)
    mast_(k, lambda k: ra(k, 0, 2.9, 1.85, .55, PI / 2 - .6, B=.2, r=.046), D, .15)
ALL = {'u_war_v59': lift(u_war_v59), 'u_cog_v59': lift(u_cog_v59), 'u_troop_v59': lift(u_troop_v59)}
