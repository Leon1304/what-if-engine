# Schiffe von Volk 52 Uhrwerker (Gruppe m52) aus dem Baukasten schiffe.py: Schaufelraddampfer (u_war_v52) mit flachem Rumpf, zwei Schaufelrädern in offenen Radkästen (Teile wheel0 rechts der Figur +x, wheel1 −x, Achse x),
# stehendem Kessel, hohem Schornstein (Mündung y 2,2) und Steuerhaus · Dampfkahn (u_cog_v52) mit kleinem Heckrad · Großer Dampfkahn (u_troop_v52) mit großem Heckrad, Kesselhaus und zwei Schornsteinen.
# mast = Signalmast mit Zahnradflagge, oarL/oarR = kleine Ladebäume. Besatzung des Raddampfers (HULL): Bugdeck .41 bei z 1,3, Hauptdeck .25, Heckdeck .62 bei z −1,4; Rumpf 1,22-mal so breit wie üblich.
from schiffe import *
from schlank import kiste, schlauch, perle, stange
from volk_uhrwerker import rad_, zahn_zeichen
from uhrwerker import MS, MS2, MS3, KU, KU2, KU3, BA, BA2, HO, HO2, EI, EI2, EM, SW, RO, PU, DA, DA2, DA3, KOH, PAT, kessel_, uhr, rfen, kiste_, fass, feder, ventil, nietreihe
R1, R2 = 0x7a5034, 0x5c3a28                                             # Rumpfplanken
def kb(k, c, p, d, ohne=(0,), r=(0, 0, 0), m=None): kiste(k, c, p, d, r, m or mt(c), None, ohne)
def schaufel(k, r, w, n=8, c=RO, c2=MS):
    """Schaufelrad um die x-Achse im Ursprung, w = Breite: zwei Reifen, Speichen, Schaufelbretter"""
    for s in (1, -1):
        x = s * w * .36; g = lambda q: [(x, math.cos(i / n * TAU) * q, math.sin(i / n * TAU) * q) for i in range(n)]; V = g(r * .82) + g(r * .7); k.add(V, [f for i in range(n) for a in [(i, (i + 1) % n, n + (i + 1) % n, n + i)] for f in (a, a[::-1])], c2, jit=.03)
        for i in range(n // 2):
            a = i / n * TAU * 2; u, v = math.cos(a), math.sin(a); q = r * .75; b = r * .05; F = [(x + s * .006, u * q - v * b, v * q + u * b), (x + s * .006, u * q + v * b, v * q - u * b), (x + s * .006, v * b, -u * b), (x + s * .006, -v * b, u * b)]; k.add(F, [(0, 1, 2, 3), (3, 2, 1, 0)], c2, jit=.02)
    for i in range(n):
        a = i / n * TAU; u, v = math.cos(a), math.sin(a); k.add([(-w / 2, u * r * .64, v * r * .64), (w / 2, u * r * .64, v * r * .64), (w / 2, u * r, v * r), (-w / 2, u * r, v * r)], [(0, 1, 2, 3), (3, 2, 1, 0)], c, mt(c), jit=.05)
    k.rod(EI, (-w * .56, 0, 0), (w * .56, 0, 0), r * .12, 6); [lat(k, [(r * .22, -.02), (r * .22, .02), (0, .035)], KU, 7, (s * w * .4, 0, 0), rz=-s * PI / 2, cap=False) for s in (1, -1)]
def radkasten(k, x, y, z, r, w, s, n=8):
    """Offener Radkasten: Bogenblech in Spielerfarbe über dem Rad, Messingkanten, außen Lagerbalken und Zahnrad"""
    A = [i / n * PI for i in range(n + 1)]; q = lambda a, o, xx: (xx, y + math.sin(a) * (r + o), z - math.cos(a) * (r + o)); x0, x1 = x - s * w / 2, x + s * w / 2
    for a, b in zip(A, A[1:]):
        F = [q(a, 0, x0), q(b, 0, x0), q(b, 0, x1), q(a, 0, x1)]; f = (0, 1, 2, 3) if s > 0 else (3, 2, 1, 0); k.add(F, [f], T, 't', jit=.02); k.add([(X, y + (Y - y) * .955, z + (Z - z) * .955) for X, Y, Z in F], [f[::-1]], BA2, jit=.02)
        for xx, e in ((x1, s), (x0, -s)): G = [q(a, .02, xx + e * .012), q(b, .02, xx + e * .012), q(b, -.055, xx + e * .012), q(a, -.055, xx + e * .012)]; k.add(G, [(0, 1, 2, 3), (3, 2, 1, 0)], MS, jit=.02)
    X = x1 + s * .035; kb(k, BA, (X, y - .045, z), (.05, .09, 2 * r + .1), ()); [kb(k, BA, (x, y - .05, z + e * (r + .02)), (w + .08, .08, .07), ()) for e in (1, -1)]; k.beam(BA, (X, y, z), (X, y + r * .98, z), .05, .05, 0)
    with k.at((X + s * .03, y + r * .5, z), s * PI / 2): rad_(k, MS2, (0, 0, .015), r * .26, 9, .04, nabe=KU2)
def zflagge(k, p, w=.6, l=.38):
    """Zahnradflagge, weht nach hinten (−z)"""
    x, y, z = p; F = lambda u: x + .04 * math.sin(u * 7); C = [0, w * .33, w * .66, w]
    for a, b in zip(C, C[1:]): two(k, [(F(a), y, z - a), (F(b), y, z - b), (F(b), y + l, z - b), (F(a), y + l, z - a)], [(0, 1, 2, 3)], T, 't')
    for e in (1, -1):
        with k.at((F(w * .5) + e * .045, y + l * .5, z - w * .5), e * PI / 2): zahn_zeichen(k, l * .34)
def signalmast(k, h=1.9, w=.8, s=1.):
    """Eisenmast mit Rah, Signalwimpeln, Laterne und Flagge; Fuß im Ursprung"""
    k.rod(HO2, (0, 0, 0), (0, h, 0), .045 * s, 7, .6); lat(k, [(.08 * s, 0), (.06 * s, .08)], MS, 7, cap=False); y = h * .74; k.rod(HO2, (-w / 2, y, 0), (w / 2, y, 0), .02 * s, 5); [perle(k, MS2, (e * w / 2, y, 0), .03 * s) for e in (1, -1)]; zflagge(k, (0, h - .42 * s, -.02), .62 * s, .36 * s); perle(k, MS2, (0, h + .02, 0), .045 * s)
    for e in (1, -1):
        for i in range(3): X = e * w * (.44 - i * .13); c = (T, EM, RO)[i]; two(k, [(X - .045, y - .02, 0), (X + .045, y - .02, 0), (X, y - .2, .015)], [(0, 1, 2)], c, mt(c))
    kb(k, GLOW_, (0, y + .06, .07), (.09, .12, .08), (), m='g'); k.cone(EI2, (0, y + .18, .07), .075, .08, 4, ph=PI / 4)
GLOW_ = 0xffd98a
def ladebaum(k, s, l=.55, h=.42):
    """Kleiner Ladebaum am Bordrand, Drehpunkt im Ursprung, Ausleger nach außen"""
    k.rod(MS, (0, -.06, 0), (0, h, 0), .032, 6); lat(k, [(.055, -.08), (.055, 0)], KU, 6, cap=KU); k.rod(BA, (0, .02, 0), (s * l, h * .8, 0), .024, 5, .7); k.rod(EI, (0, h, 0), (s * l, h * .82, 0), .008, 3); k.rod(EI, (s * l, h * .8, 0), (s * l, h * .32, 0), .008, 3); kb(k, HO, (s * l, h * .1, 0), (.13, .11, .13), ()); perle(k, MS2, (0, h + .01, 0), .035)
def schornstein(k, p, h, r=.1, bund=T, rauch=True):
    """Hoher Schornstein, Mündung in Höhe p.y + h, mit Farbband und Messingkrone"""
    x, y, z = p; q = .06; lat(k, [(r * 1.3, 0), (r * 1.05, q)], [MS], 8, p, m=None, cap=KOH)
    with k.part('schlot', (0, y + q, z)): lat(k, [(r * 1.12, -.02), (r * 1.12, .03), (r, .05), (r, h * .5 - q), (r, h * .68 - q), (r * .95, h - .1 - q), (r * 1.4, h - .02 - q), (r * 1.3, h - q)], [MS, MS, EI2, bund, EI2, MS, MS], 8, (x, 0, 0), m=None, cap=KOH)      # Klappschornstein: legt sich unter Brücken mit dem Mast nach achtern
    rauch and k.mark('smoke', (x, y + h + .08, z))
def planken(j, i): return (T, 't') if j == 0 else (MS, 'v') if j == 1 and i % 3 == 0 else (KU, 'v') if j == 1 else (mix(R1, R2, (j * .45 + i * .13) % 1), 'v')
def galion(k, p, s=1.):
    """Bugzier: Zahnrad mit rundem Glasauge"""
    with k.at(p, 0, s): rad_(k, MS2, (0, 0, .03), .19, 9, .07, nabe=None, hinten=True); lat(k, [(.1, .07), (.1, .1), (.075, .12)], KU, 9, rx=PI / 2, cap=0xe8f8ff); lat(k, [(.04, .123), (.03, .13)], SW, 7, rx=PI / 2, cap=SW)
def u_war_v52(k):                                                       # Schaufelraddampfer
    L = 4.1; h = rumpf(k, L, .6, .43, .22, .2, -.3, (.16, .14), planken, deck=.25, n=14, e=3.4, strips=4, rail=MS, ends=(R2, R2), full=.66, pb=3); stem(k, h, 1, MS3, .06, .05); stem(k, h, -1, R2, .06, .04)
    y, z = bug(h)[1:]; dais(k, h, (.5, .72, .93), .41, .25, (CUT, WOOD2), R1); galion(k, (0, y + .02, z + .02), 1.15); X, Y, Z, R, W = .81, .3, -.12, .54, .24
    for n, s in (('wheel0', 1), ('wheel1', -1)):
        with k.part(n, (s * X, Y, Z)): schaufel(k, R * .92, W)
        radkasten(k, s * X, Y, Z, R + .04, W + .06, s)
    kessel_(k, (0, .25, -.42), .25, .48, KU, 2, uhr_=0.); schornstein(k, (0, .88, -.42), 1.32, .1); k.rod(EI, (-X, Y, Z), (X, Y, Z), .035, 6); [ventil(k, (e * .25, .62, -.42), e * PI / 2, .07) for e in (1, -1)]; k.rod(KU, (.13, .8, -.28), (.13, 1.04, -.28), .03, 6); lat(k, [(.055, 1.02), (.04, 1.12)], MS2, 6, (.13, 0, -.28), cap=MS2)
    zc = -.98; kb(k, EM, (0, .25, zc), (.66, .62, .42)); [kb(k, BA, (e * .33, .25, zc + f * .21), (.05, .62, .05)) for e in (1, -1) for f in (1, -1)]; [rfen(k, (e * .33, .62, zc), .09, e * PI / 2) for e in (1, -1)]; [rfen(k, (e * .17, .64, zc + .21), .075) for e in (1, -1)]
    N = 6; g = lambda q, u: (-math.cos(u / N * PI) * q, .87 + math.sin(u / N * PI) * q * .26); [k.add([(g(.41, i)[0], g(.41, i)[1], zc - .27), (g(.41, i)[0], g(.41, i)[1], zc + .27), (g(.41, i + 1)[0], g(.41, i + 1)[1], zc + .27), (g(.41, i + 1)[0], g(.41, i + 1)[1], zc - .27)], [(0, 1, 2, 3), (3, 2, 1, 0)], T, 't', jit=.02) for i in range(N)]; [k.add([(*g(.41, i), zc + e * .26) for i in range(N + 1)], [tuple(range(N + 1)), tuple(range(N + 1))[::-1]], PU) for e in (1, -1)]
    dais(k, h, (-.98, -.8, -.6), .62, .25, (CUT, WOOD2), R1); [kb(k, MS, (e * .3, .62, -1.86), (.04, .3, .04)) for e in (1, -1)]; kb(k, MS, (0, .9, -1.86), (.68, .035, .05), ()); rad_(k, MS, (0, .92, -1.26), .13, 8, .03, nabe=KU2, hinten=True); k.rod(HO2, (0, .62, -1.23), (0, .92, -1.25), .025, 5)
    kiste_(k, (.32, .25, .42), .2); fass(k, (.34, .25, .7), .6); feder(k, (-.36, .25, .35), .05, .2, EI, 9)
    for n, s in (('oarL', 1), ('oarR', -1)):
        with k.part(n, (s * .5, .42, 1.02)): ladebaum(k, s, .55, .36)
    kb(k, R2, (0, -.32, -L / 2 - .06), (.05, .72, .2))
    mast_(k, lambda k: signalmast(k, 1.75, .8), .25, .22)
def heckrad(k, y, z, r, w, c=RO):
    """Heckrad in Eichenauslegern mit Bogenblech in Spielerfarbe (fest)"""
    [k.beam(BA, (e * (w / 2 + .05), y + .02, z + r * 1.35), (e * (w / 2 + .05), y, z - .06), .06, .1, 0) for e in (1, -1)]; n = 5; A = [.15 + i / n * 1.5 for i in range(n + 1)]; q = lambda a, xx: (xx, y + math.sin(a) * (r + .05), z + math.cos(a) * (r + .05))
    for a, b in zip(A, A[1:]): k.add([q(a, -w / 2 - .06), q(a, w / 2 + .06), q(b, w / 2 + .06), q(b, -w / 2 - .06)], [(0, 1, 2, 3), (3, 2, 1, 0)], T, 't', jit=.02)
    [stange(k, MS, q(A[-1], e * (w / 2 + .05)), (e * (w / 2 + .05), y, z), .018, 4) for e in (1, -1)]
    with k.at((0, y, z)): schaufel(k, r, w, 8, c)
def u_cog_v52(k):                                                       # Dampfkahn
    L, D = 3.96, .32; h = rumpf(k, L, .78, .5, .14, .06, -.26, (.2, .1), planken, deck=D, n=14, e=3.8, strips=4, rail=MS, ends=(R2, R1), full=.74, pb=3); stem(k, h, 1, MS3, .055, .05); y, z = bug(h)[1:]; galion(k, (0, y, z + .02), 1.); heckrad(k, .2, -2.26, .4, .78)
    liegt(k, (0, D, -1.48), .23, .62); schornstein(k, (-.2, D + .5, -1.48), 1.15, .085); lat(k, [(.07, 0), (.08, .08), (0, .15)], MS2, 7, (.2, D + .55, -1.48), cap=False); [ventil(k, (.0, D + .3, -1.25), 0, .07) for _ in (0,)]
    kb(k, HO, (.0, D, 1.42), (.5, .24, .3)); kb(k, T, (0, D + .24, 1.42), (.56, .04, .36), ()); kiste_(k, (-.6, D, .8), .2); fass(k, (.6, D, .86), .6); feder(k, (.6, D, -1.2), .05, .22, EI, 9)
    for n, s in (('oarL', 1), ('oarR', -1)):
        with k.part(n, (s * .7, D + .16, .55)): ladebaum(k, s, .5, .34)
    mast_(k, lambda k: signalmast(k, 1.85, .8, 1.1), D, .1)
def liegt(k, p, r, l, c=KU, n=9):
    """Liegender Kessel quer im Schiff, mit Messingreifen und Böcken"""
    with k.at(p): y = r + .05; [lat(k, [(r, 0), (r, l / 2), (r * .7, l / 2 + r * .25), (0, l / 2 + r * .32)], [c, KU3, KU3], n, (0, y, 0), rz=-s * PI / 2) for s in (1, -1)]; [lat(k, [(r * 1.05, x - .025), (r * 1.05, x + .025)], MS, n, (0, y, 0), rz=-PI / 2, cap=False) for x in (-l * .36, 0, l * .36)]; [kb(k, EI2, (x, 0, 0), (.09, .14, r * 1.5)) for x in (-l * .3, l * .3)]
def u_troop_v52(k):                                                     # Großer Dampfkahn
    L, D = 5.5, .5; h = rumpf(k, L, 1.0, .72, .26, .06, -.32, (.26, .1), planken, deck=D, n=14, e=3.4, strips=4, rail=MS, ends=(R2, R2), full=.7, pb=3); stem(k, h, 1, MS3, .075, .06); y, z = bug(h)[1:]; galion(k, (0, y, z + .02), 1.35); heckrad(k, .42, -3.12, .68, 1.25)
    zc = -2.1; kb(k, EM, (0, D, zc), (1.2, .6, .6)); [kb(k, BA, (e * .6, D, zc + f * .3), (.06, .6, .06)) for e in (1, -1) for f in (1, -1)]; [rfen(k, (e * .6, D + .34, zc), .11, e * PI / 2) for e in (1, -1)]; [rfen(k, (e * .38, D + .34, zc + f * .3), .1, 0 if f > 0 else PI) for e in (1, -1) for f in (1, -1)]; uhr(k, (0, D + .33, zc + .3), .14, 0, .8, -.8, 4, 10); kb(k, T, (0, D + .6, zc), (1.4, .06, .8), ()); kb(k, MS, (0, D + .575, zc), (1.44, .03, .84), ())
    liegt(k, (0, D + .66, zc), .17, .5); [schornstein(k, (e * .5, D + .66, zc - .1), 1.15, .1, T, e > 0) for e in (1, -1)]
    [kiste_(k, p, s, r) for p, s, r in (((-.35, D, 1.95), .3, .1), ((.02, D, 2.05), .26, -.2))]; fass(k, (.4, D, 1.95), .8); feder(k, (.78, D, 1.25), .06, .28, EI, 10); kb(k, HO, (0, D, 1.62), (.34, .2, .24)); kb(k, T, (0, D + .2, 1.62), (.38, .035, .28), ())
    for n, s in (('oarL', 1), ('oarR', -1)):
        with k.part(n, (s * .9, D + .14, 1.0)): ladebaum(k, s, .6, .3)
    mast_(k, lambda k: signalmast(k, 2.2, 1.1, 1.35), D, .1)
ALL = {'u_war_v52': lift(u_war_v52), 'u_cog_v52': lift(u_cog_v52), 'u_troop_v52': lift(u_troop_v52)}
