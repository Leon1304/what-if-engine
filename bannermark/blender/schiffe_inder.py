# Schiffe von Volk 37 Inder (Gruppe m37) aus dem Baukasten schiffe.py: Ghurab (u_war_v37) mit flachem, weit vorspringendem Schnabelbug, Buggeschützen, zwei Schrägsegeln und Heckpavillon unter geschwungenem Bangla-Dach;
# dazu das Frachtschiff der Küste (u_cog_v37) mit Mattendach und Baumwollballen und die Pfauenbarke Mayurpankhi (u_troop_v37). Besatzung (js/ships.js HULL): Bug .41 bei z 1.14, Achterdeck .62 bei z −1.5.
from schiffe import *
from schiffe_polen import riemen22
import inder as P
TE, TE2, TED, WS = 0xa0623a, 0x82492a, 0x522e1c, 0xf6ecd8
def rumpf37(k, L, W, D, top, heck, bow=.12, band=True):
    """Rumpf mit niedrigem Bug, Farbband mit weißen Feldern, vergoldetem Scheuergang"""
    h = Hull(L, lambda u: W * (1 - .95 * max(0, u) ** 2.6) * (1 - .26 * max(0, -u) ** 3), lambda u: top + bow * max(0, u) ** 3 + heck * max(0, -u) ** 2.6, lambda u: -.36 + .26 * max(0, u) ** 3 + .1 * max(0, -u) ** 3, .45, (.42, .12))
    shell(k, h, lambda j, i: (T, 't') if j == 0 else (P.SAF if i % 2 else WS, 'v') if j == 1 and band else (mix(TE, TE2, (j * .45 + i * .11) % 1), 'v'), 12, 5, D, .05, .022, strips=5, rail=GOLD, rh=.024, ends=(TED, TE2)); return h
def heckpavillon(k, h, y, z, b, l, hh=.5):
    """Pavillon auf dem Achterdeck: Zackenbögen und Bangla-Dach, Laterne"""
    with k.at((0, y, z)):
        [k.rod(P.RS, (x * b, 0, e * l), (x * b, hh, e * l), .022, 5) for x in (1, -1) for e in (1, -1)]; P.bx(k, P.MA, (0, hh, 0), (2 * b + .1, .035, 2 * l + .1), ohne=()); P.bangla(k, (0, hh + .06, 0), 2 * b + .34, 2 * l + .34, .26, T, P.MA, 6, 3, .18, unter=P.MA2, first=GOLD)
        for r, w, t in ((PI, b, l), (PI / 2, l, b), (-PI / 2, l, b)):
            with k.at((0, 0, 0), r): P.bx(k, P.HO, (0, 0, t), (2 * w, .15, .02)); P.bx(k, GOLD, (0, .15, t), (2 * w + .03, .02, .035))
def heck37(k, h, y0, y1, n=3):
    """Heckspiegel mit Bogenfenstern und Lotosband"""
    z = min(h.z(-1, y0), h.z(-1, y1)) - .02; w = h.x(-.97, y1) * 2
    with k.at((0, 0, z), PI):
        P.qd(k, T, (0, y0, .0), (w * .94, y1 - y0), 't'); P.qd(k, GOLD, (0, y1 - .04, .008), (w * .98, .03)); q = w * .86 / n
        for i in range(n): x = -w * .43 + q * (i + .5); P.bild(k, WS, [(x + a, y0 + .05 + b) for a, b in P.kielP(q * .74, (y1 - y0) * .74)], .008); P.bild(k, GLOW, [(x + a, y0 + .06 + b) for a, b in P.kielP(q * .5, (y1 - y0) * .6)], .014, 'g')
    k.rod(BRONZE, (0, y1 - .05, z + .02), (0, y1 + .2, z - .08), .014, 4); k.ball(0xffd27a, (0, y1 + .22, z - .08), .05, 0, m='g'); k.cone(BRONZE, (0, y1 + .25, z - .08), .05, .07, 6)
def seitenruder(k, x, y, z): [(k.rod(TED, (q * x * .8, y + .3, z + .3), (q * x, -.28, z - .1), .02, 4), k.box(TED, (q * x, -.42, z - .12), (.03, .32, .15), b=0)) for q in (1, -1)]
def u_war_v37(k):
    L = 4.2; h = rumpf37(k, L, .56, .25, .46, .5); dais(k, h, (.5, .68, .9), .41, .25, (CUT, TE)); dais(k, h, (-1, -.8, -.56), .62, .25, (CUT, TE), TE2, n=4); heck37(k, h, .46, .92); y, z = bug(h)[1:]
    S = [(z - .42, .2, y - .02, y - .3), (z - .05, .125, y + .0, y - .24), (z + .3, .08, y + .02, y - .12), (z + .62, .03, y + .05, y - .02)]      # flacher Schnabel, weit vor dem Steven
    for (z0, w0, a0, b0), (z1, w1, a1, b1) in zip(S, S[1:]): V = [(-w0, a0, z0), (w0, a0, z0), (w0 * .5, b0, z0), (-w0 * .5, b0, z0), (-w1, a1, z1), (w1, a1, z1), (w1 * .5, b1, z1), (-w1 * .5, b1, z1)]; k.add(V, [(0, 4, 5, 1), (2, 6, 7, 3)], TE, jit=.03); k.add(V, [(1, 5, 6, 2), (3, 7, 4, 0)], T, 't', jit=.02)
    for q in (1, -1): k.tube(GOLD, [(q * a, b + .015, c) for c, a, b, _ in S], .02, 4)
    lat(k, [(.075, 0), (.075, .06), (.03, .1), (0, .14)], GOLD, 6, (0, y + .02, z + .5)); k.ball(GOLD, (0, y + .04, z + .66), .055, 0); auge(k, h, .8, .3, .07, WS)
    for q in (1, -1):                                                   # zwei Jagdgeschütze im niedrigen Bug, schießen über den Schnabel
        with k.at((q * .15, .47, 1.42), 0, 1, PI / 2): lat(k, [(.04, -.05), (.07, 0), (.05, .44), (.07, .5)], [GOLD, BRONZE, GOLD], 6, cap=0x17120f)
        k.box(P.HO2, (q * .15, .41, 1.44), (.13, .05, .24), b=0)
    heckpavillon(k, h, .62, -1.68, .36, .3, .8); schilde(k, h, [-.85, -.42, .0, .42, .84], .15, (T, WS), GOLD, 0, .5)
    k.box(P.HO, (0, .25, .62), (.44, .12, .16), b=0); [k.ball(IRON, (x, .42, .62), .055, 0) for x in (-.13, 0, .13)]
    seitenruder(k, .5, .45, -1.75); riemen22(k, h, L, .3, 5, -.75, .38, .62, -.36)
    mast_(k, lambda k: (lateiner(k, .3, 2.45, 3.0, .42, .6, c=(T, T), stripe=WS, y0=.5, wood=P.HO), lateiner(k, -1.0, 2.05, 1.75, .28, .62, c=(P.SAF, P.SAF), m='v', stripe=None, y0=1.62, r=.036, wood=P.HO), pennon(k, (0, 2.42, .3), .55, .18), pennon(k, (0, 2.02, -1.0), .4, .14)), .25, .1)
def u_cog_v37(k):
    """Küstenfrachter: breiter Rumpf, gewölbtes Mattendach, Baumwolle, Gewürze, Krüge"""
    L, W, D = 3.96, .76, .32; h = rumpf37(k, L, W, D, .62, .42, .38, False); stem(k, h, 1, TED, .05, .16, curl=.05); y0 = D + .24; dais(k, h, (-1, -.86, -.68), y0, D, (CUT, TE), n=4); yk = h.top(-1) - .07; heck37(k, h, yk - .4, yk); auge(k, h, .84, .5, .08, WS)
    b, n = .52, 6; A = [(-math.cos(i / n * PI) * b, .3 + math.sin(i / n * PI) * .42) for i in range(n + 1)]; [k.rod(P.HO2, (q * b, D, zz), (q * b, D + .32, zz), .02, 4) for q in (1, -1) for zz in (-1.0, -.4)]
    for j in range(3):
        z0, z1 = -1.12 + j * .28, -1.12 + (j + 1) * .28
        for i in range(n): c = T if j == 1 else (P.ST, P.ST2)[(i + j) % 2]; two(k, [(A[i][0], D + A[i][1], z0), (A[i + 1][0], D + A[i + 1][1], z0), (A[i + 1][0], D + A[i + 1][1], z1), (A[i][0], D + A[i][1], z1)], [(0, 1, 2, 3)], c, mt(c))
    [P.ballen(k, (x, D, z), .95) for x, z in ((-.2, 1.25), (.12, 1.33), (.5, .55), (-.48, .7))]; [P.krug(k, (x, D, z), .95) for x, z in ((.55, -.05), (.52, .2), (-.55, .0))]; [P.gewuerz(k, (x, D, z), c, 1.4) for x, z, c in ((-.5, .3, 0xf2c02e), (.2, .95, 0xd9592a))]
    seitenruder(k, W * .86, D + .2, -L / 2 + .3); riemen22(k, h, L, D + .08, 3, -.1, .52, .62, -D * .75); k.box(TED, (0, D, .2), (.22, .1, .22), b=0); mast_(k, lambda k: (lateiner(k, 0, 2.4, 3.1, .45, .6, stripe=P.SAF, y0=.82, r=.055, wood=P.HO), pennon(k, (0, 2.36, 0), .5, .17)), D, .2)
PF, PF2, PF3 = 0x1f8a9c, 0x2f6cb0, 0x3fa06a
def u_troop_v37(k):
    """Pfauenbarke: Pfauenhals am Bug, Rad aus Schwanzfedern am Heck, Schilde und Speere, zwei Segel"""
    L, W, D = 5.5, 1.0, .5; h = rumpf37(k, L, W, D, .84, .36, .3); y0 = D + .24; dais(k, h, (-1, -.86, -.68), y0, D, (CUT, TE), n=4); yk = h.top(-1) - .07; heck37(k, h, yk - .4, yk, 5); y, z = bug(h)[1:]
    N = [(0, y - .32, z - .34), (0, y + .02, z + .0), (0, y + .32, z + .08), (0, y + .62, z - .02), (0, y + .82, z + .08)]; P.schlauch(k, [T, T, PF, PF], N, [.2, .17, .125, .09, .075], 7); k.ball(PF, (0, y + .86, z + .13), (.09, .085, .12), 0); k.cone(GOLD, (0, y + .85, z + .22), .04, .17, 4, (PI / 2 + .15, 0, 0)); [k.ball(WS, (q * .075, y + .89, z + .16), .022, 0) for q in (1, -1)]; [(k.rod(GOLD, (0, y + .92, z + .1), (x, y + 1.1, z + .04), .008, 3), k.ball(T, (x, y + 1.12, z + .035), .028, 0, m='t')) for x in (-.08, 0, .08)]
    [lat(k, [(r0, -.02), (r0, .02)], GOLD, 7, c, cap=False) for r0, c in ((.165, (0, y + .1, z + .03)), (.118, (0, y + .42, z + .05)))]
    for q in (1, -1): two(k, [(q * .16, y - .1, z - .12), (q * .5, y + .2, z - .62), (q * .62, y + .02, z - 1.0), (q * .4, y - .2, z - .62)], [(0, 1, 2, 3)], PF2)
    zc, yc = h.z(-1, yk) + .06, yk + .02; n = 7                          # Federrad
    for i in range(n):
        a = (i - (n - 1) / 2) * .33; s_, c_ = math.sin(a), math.cos(a); R = 1.12; p = lambda u, r, o=0: (s_ * r + c_ * u, yc + c_ * r - s_ * u, zc - .1 - r * .12 + o); c = T if i % 2 == 0 else PF
        two(k, [p(-.03, .12), p(.03, .12), p(.13, R * .78), p(.09, R * .97), p(0, R * 1.04), p(-.09, R * .97), p(-.13, R * .78)], [tuple(range(7))], c, mt(c)); [two(k, [p(math.sin(j / 6 * TAU) * r, R * .82 + math.cos(j / 6 * TAU) * r, o) for j in range(6)], [tuple(range(6))], cc) for o, r, cc in ((.012, .085, GOLD), (-.012, .085, GOLD), (.02, .05, PF2 if c == T else T), (-.02, .05, PF2 if c == T else T))]
    schilde(k, h, [-1.2, -.7, -.2, .3, .8, 1.3], .19, (T, WS), GOLD, 0, .86); [(k.rod(P.HO, (.76, D, -.3 + i * .09), (.84, D + 1.2, -.34 + i * .09), .012, 4), k.cone(STEEL, (.84, D + 1.2, -.34 + i * .09), .02, .1, 4)) for i in range(4)]; [P.ballen(k, (x, D, 1.75), .9) for x in (-.15, .17)]; k.box(TED, (0, D, .2), (.22, .1, .22), b=0)
    seitenruder(k, W * .86, D + .2, -L / 2 + .45); riemen22(k, h, L, D + .08, 4, .1, .52, .62, -D * .75)
    mast_(k, lambda k: (lateiner(k, 0, 2.95, 3.9, .5, .6, stripe=WS, y0=.9, r=.06, wood=P.HO), lateiner(k, -L * .22, 2.2, 2.3, .34, .62, c=(P.SAF, P.SAF), m='v', y0=1.15, wood=P.HO), pennon(k, (0, 2.9, 0), .6, .2)), D, .2)
ALL = {'u_war_v37': lift(u_war_v37), 'u_cog_v37': lift(u_cog_v37), 'u_troop_v37': lift(u_troop_v37)}
