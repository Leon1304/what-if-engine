# Schiffe von Volk 65 Nubier (Gruppe m65) aus dem Baukasten schiffe.py: Nilbarke von Napata (u_war_v65) mit hoch geschwungenem, eingerolltem Bug und Heck, bemaltem Dreiecksband am Rumpf, breitem niedrigem Segel mit dem Bogen,
# Schützenstand am Bug und Pavillon am Heck; Granitschlepper (u_cog_v65) und Großer Granitschlepper (u_troop_v65): breite flache Kähne mit Steinblöcken auf Rollhölzern.
# Besatzung (js/ships.js HULL): Bug .5 bei z 1.3, Mitte .25, Heck .62 bei z −1.5.
from schiffe import *
from schiffe_polen import riemen22
import nubier as P
import volk_nubier as VO
HZ, HZ2, HZD, WS, RO, OC = 0xa9693c, 0x86502e, 0x4a2c1c, 0xf7eedb, 0xa6382a, 0xe2a23a
GRA, GRA2 = 0xb98274, 0x9a665a                                            # Rosengranit
def zacken(k, h, y0, y1, us, C, o=.03):
    """Gemalte Dreiecke an der Außenhaut"""
    for s in (1, -1):
        for i, u in enumerate(us):
            d = (us[1] - us[0]) * .44; F = [h.q(u - d, y0, o, s), h.q(u + d, y0, o, s), h.q(u, y1, o, s)]; c = C[i % len(C)]; k.add(F, [(0, 1, 2) if s > 0 else (2, 1, 0)], c, mt(c), jit=.02); k.add(F, [(2, 1, 0) if s > 0 else (0, 1, 2)], c, mt(c), jit=.02)
def schnecke(k, h, q, H, vor, r=.075, c=HZD, feder=True):
    """Hoch geschwungener Steven, oben nach innen eingerollt, mit Goldringen und Federbusch"""
    y, z = bug(h, q)[1:]; Z = [(y - .3, z - q * .3), (y - .02, z + q * .02), (y + H * .4, z + q * vor * .8), (y + H * .75, z + q * vor), (y + H, z + q * vor * .62), (y + H * .96, z + q * vor * .12), (y + H * .78, z + q * vor * .2)]
    P.schlauch(k, [c, c, OC, c, c, c], [(0, a, b) for a, b in Z], [r * 1.25, r * 1.15, r, r * .85, r * .7, r * .55, r * .35], 6, ende=True); k.ball(GOLD, (0, y + H * .76, z + q * vor * .22), .055, 0); k.beam(T, (0, y + H * .06, z + q * vor * .12), (0, y + H * .3, z + q * vor * .6), .19, .19, m='t')
    if feder: VO.strauss(k, (0, y + H * .97, z + q * vor * .62), .3, VO.FED, 1.5)
def segel(k, z, H, w, hs, y0=0., bild=True, n=6):
    """Breites niedriges Segel zwischen zwei Rahen, Spielerfarbe mit gewebten Borten und goldenem Bogen"""
    k.rod(P.HO, (0, y0, z), (0, H, z), .05, 6, .75); yard_(k, w, H - .14, z + .06); yard_(k, w, H - .14 - hs, z + .06); R = [0, .13, .22, .5, .78, .87, 1.]; B0 = lambda x, t: z + .08 + .24 * math.sin(PI * t) * (1 - (2 * x / w) ** 2 * .55)
    def B(x, t):
        """Tiefe auf den ebenen Feldern des Segels, damit das Zeichen überall aufliegt"""
        u = (x / w + .5) * n; i = max(0, min(n - 1, int(u))); j = next((j for j in range(5) if t <= R[j + 1]), 5); a, b = u - i, (t - R[j]) / (R[j + 1] - R[j]); X = [w * (q / n - .5) for q in (i, i + 1)]; return sum(B0(X[p], R[j + q]) * (a if p else 1 - a) * (b if q else 1 - b) for p in (0, 1) for q in (0, 1))
    f = lambda x, t: (x, H - .16 - (hs - .03) * t, B0(x, t)); C = [T, WS, T, T, OC, T]
    for i in range(n):
        a, b = w * (i / n - .5), w * ((i + 1) / n - .5)
        for j in range(6): c = C[j]; two(k, [f(a, R[j]), f(b, R[j]), f(b, R[j + 1]), f(a, R[j + 1])], [(0, 1, 2, 3)], c, mt(c))
    if bild:
        s = hs * .36; g = lambda x, y, d: (x, H - .16 - hs * .5 + y, B(x, .5 - y / hs) + d); A = [math.radians(18 + 144 * i / 8) for i in range(9)]; q = lambda a, r: (math.cos(a) * s * 1.35 * r, (math.sin(a) * .85 - .35) * s * r)
        for d in (.026, -.026):
            for i in range(8): (x0, y0_), (x1, y1), (x2, y2), (x3, y3) = q(A[i], 1), q(A[i + 1], 1), q(A[i + 1], .82), q(A[i], .82); two(k, [g(x0, y0_, d), g(x1, y1, d), g(x2, y2, d), g(x3, y3, d)], [(0, 1, 2, 3)], WS)
            y = q(A[0], 1)[1]; X = [-1.2 * s + 2.4 * s * i / 4 for i in range(5)]; [two(k, [g(X[i], y - .012, d), g(X[i + 1], y - .012, d), g(X[i + 1], y + .012, d), g(X[i], y + .012, d)], [(0, 1, 2, 3)], WS) for i in range(4)]; two(k, [g(-.018, -s * .72, d * 1.4), g(.018, -s * .72, d * 1.4), g(.018, s * .5, d * 1.4), g(-.018, s * .5, d * 1.4)], [(0, 1, 2, 3)], GOLD); two(k, [g(-.08, s * .48, d * 1.4), g(.08, s * .48, d * 1.4), g(0, s * .82, d * 1.4)], [(0, 1, 2)], GOLD)
    [k.rod(ROPE, (0, H - .05, z), (e * w * .24, .5, z - .55), .009, 3) for e in (1, -1)]
def steuer(k, h, y): [(k.rod(HZD, (q * .2, y + .22, h.z(-1, y) + .42), (q * .3, -.3, h.z(-1, y) - .05), .024, 5), k.box(HZ, (q * .3, -.42, h.z(-1, y) - .09), (.035, .36, .17), b=0), k.box(T, (q * .3, -.1, h.z(-1, y) + .0), (.05, .1, .12), b=0, m='t')) for q in (1, -1)]
def pavillon(k, z, y, w, d, H):
    """Pavillon: vier bemalte Säulen, flaches Dach mit Hohlkehle, Vorhänge in Spielerfarbe"""
    [k.rod((P.SA4, RO)[0], (a * w / 2, y, z + b * d / 2), (a * w / 2, y + H, z + b * d / 2), .028, 6) for a in (1, -1) for b in (1, -1)]; [k.cyl(RO, (a * w / 2, y + H * .72, z + b * d / 2), .034, .05, 6) for a in (1, -1) for b in (1, -1)]
    P.stumpf(k, OC, (0, y + H, z), w + .08, d + .08, w + .2, d + .2, .08, unten=True); P.stumpf(k, T, (0, y + H + .08, z), w + .18, d + .18, w + .06, d + .06, .05, m='t'); [two(k, [(a * w / 2, y + H, z - d / 2), (a * w / 2, y + H, z + d / 2), (a * w / 2, y + H - .16, z + d / 2), (a * w / 2, y + H - .16, z - d / 2)], [(0, 1, 2, 3)], T, 't') for a in (1, -1)]; two(k, [(-w / 2, y + H, z - d / 2), (w / 2, y + H, z - d / 2), (w / 2, y + .1, z - d / 2), (-w / 2, y + .1, z - d / 2)], [(0, 1, 2, 3)], WS)
def block(k, p, d, ry=0, c=GRA):
    """Granitblock auf zwei Rollhölzern, mit Seil"""
    with k.at(p, ry): [k.rod(P.HO2, (-d[0] * .55, .035, e * d[2] * .3), (d[0] * .55, .035, e * d[2] * .3), .035, 6) for e in (1, -1)]; P.bx(k, c, (0, .07, 0), d); P.bx(k, tint(c, 1.12), (0, .07 + d[1], 0), (d[0] * .9, .015, d[2] * .9)); [P.bx(k, ROPE, (0, .068, e * d[2] * .22), (d[0] + .03, d[1] + .02, .03), ohne=()) for e in (1, -1)]
def schilde65(k, h, Z, y, s_=.8):
    for s in (1, -1): [VO.hochschild(k, (s * (h.x(z / h.L, y - .05) + .06), y, z), s * PI / 2, s_, (T, WS)[i % 2], (WS, RO)[i % 2]) for i, z in enumerate(Z)]
def u_war_v65(k):
    L = 4.3; h = Hull(L, lambda u: .6 * (1 - .96 * max(0, u) ** 2.6) * (1 - .8 * max(0, -u) ** 3.4), lambda u: .42 + .55 * max(0, u) ** 2.6 + .6 * max(0, -u) ** 2.6, lambda u: -.32 + .5 * max(0, u) ** 2.2 + .5 * max(0, -u) ** 2.4, .5, (.45, .4))
    shell(k, h, lambda j, i: (T, 't') if j == 0 else (WS, 'v') if j == 1 else (mix(HZ, HZ2, (j * .45 + i * .11) % 1), 'v'), 14, 5, .25, .05, .022, strips=5, rail=OC, rh=.028, ends=(HZD, HZD)); schnecke(k, h, 1, .78, .42); schnecke(k, h, -1, .74, .4)
    dais(k, h, (.42, .62, .84), .5, .25, (CUT, HZ)); dais(k, h, (-.96, -.82, -.56), .62, .25, (CUT, HZ), HZ2, n=4); zacken(k, h, .16, .27, [-.72 + i * .096 for i in range(16)], (RO, T, RO, OC)); steuer(k, h, .82); riemen22(k, h, L, .3, 7, -.95, .3, .62, -.36)
    schilde65(k, h, [-.55, -.1, .35, .8], .5, .66); w = h.x(.62, .5) - .04; [k.rod(P.HO2, (q * w * f, .5, z), (q * w * f, .78, z), .016, 4) for q in (1, -1) for z, f in ((1.0, 1.), (1.55, .8))]; [k.rod(OC, (q * w, .77, 1.0), (q * w * .8, .77, 1.55), .02, 4) for q in (1, -1)]; [two(k, [(q * w, .76, 1.0), (q * w * .8, .76, 1.55), (q * w * .8, .6, 1.55), (q * w, .6, 1.0)], [(0, 1, 2, 3)], T, 't') for q in (1, -1)]
    k.box(HZD, (0, .25, 0), (.18, .08, .18), b=0); P.krug(k, (-.27, .25, .3), .75); P.krug(k, (.28, .25, -.6), .75); lat(k, [(.06, .25), (.075, .55)], VO.LED, 7, (.26, 0, .55), cap=0x2a1a14); [k.rod(VO.FED, (.26 + x, .5, .55 + z), (.26 + x * 1.5, .7, .55 + z), .011, 3) for x, z in ((.03, 0), (-.03, .02), (0, -.03))]
    mast_(k, lambda k: (segel(k, .1, 2.05, 2.5, 1.15), pennon(k, (0, 2.03, .1), .7, .2)), .25, 0)
def kahn(k, L, W, D, top, H, vor):
    h = Hull(L, lambda u: W * (1 - .82 * abs(u) ** 3.4), lambda u: top + .36 * abs(u) ** 3, lambda u: -.28 + .36 * abs(u) ** 2.4, .42, (.3, .3)); shell(k, h, lambda j, i: (T, 't') if j == 0 else (mix(HZ, HZ2, (j * .45 + i * .13) % 1), 'v'), 14, 5, D, .07, .03, strips=6, rail=OC, rh=.035, dc=(CUT, HZ), ends=(HZD, HZD)); schnecke(k, h, 1, H, vor, .08, feder=False); schnecke(k, h, -1, H, vor, .08, feder=False); return h
def u_cog_v65(k):
    L, D = 3.7, .28; h = kahn(k, L, .74, D, .5, .5, .3); zacken(k, h, .2, .33, [-.7 + i * .1 for i in range(15)], (WS, OC), .035); riemen22(k, h, L, D + .1, 3, -.35, .45, .6, -.24); pavillon(k, -1.12, D, .7, .5, .62); steuer(k, h, .6)
    block(k, (-.24, D, .82), (.4, .3, .5)); block(k, (.28, D, .78), (.36, .24, .42), .05, GRA2); P.krug(k, (.46, D, -.3), .9); P.sack(k, (-.45, D, -.45), 3); k.box(HZD, (0, D, .2), (.2, .08, .2), b=0)
    mast_(k, lambda k: (segel(k, .2, 1.95, 1.7, .95, .06, n=4), pennon(k, (0, 1.93, .2), .5, .17)), D, .2)
def u_troop_v65(k):
    L, D = 5.2, .46; h = kahn(k, L, 1.0, D, .78, .66, .4); zacken(k, h, .34, .54, [-.74 + i * .0925 for i in range(17)], (WS, RO, WS, OC), .035); riemen22(k, h, L, D + .16, 5, -.35, .5, .62, -.32); pavillon(k, -1.55, D, 1.0, .8, .85); steuer(k, h, .9)
    block(k, (0, D, 1.35), (.9, .42, .8)); P.pyr(k, (0, D + .5, 1.35), .5, .75, vorbau=False, n=4); block(k, (-.5, D, -.45), (.5, .36, .6), .04, GRA2); block(k, (.52, D, -.42), (.46, .3, .5), -.05); [P.krug(k, (x, D, .72), 1.05) for x in (.55, .76)]; P.sack(k, (-.75, D, .62), 4); schilde65(k, h, [-.95, -.5, -.05, .4, .85], .86, .85); k.box(HZD, (0, D, .3), (.24, .1, .24), b=0)
    mast_(k, lambda k: (segel(k, .3, 2.75, 2.7, 1.45, .08), pennon(k, (0, 2.73, .3), .65, .22)), D, .3)
ALL = {'u_war_v65': lift(u_war_v65), 'u_cog_v65': lift(u_cog_v65), 'u_troop_v65': lift(u_troop_v65)}
