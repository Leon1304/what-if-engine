# Schiffe von Volk 48 Atlanter (Gruppe m48): u_war Walkampfschiff (zahmer Wal mit Panzerplatten, Rammhorn und hölzernem Turm auf dem Rücken, die Schwanzflosse schlägt als oarL/oarR), u_cog und u_troop Muschelboote:
# untere Schale als Rumpf, obere Schale als Dach am Heck, davor zwei Delfine im Geschirr (oarL/oarR). mast = Fahnenstange.
from volk_atlanter import *
from schiffe import *                                                   # nach den Trachten: mast_, bug und dais heißen dort anders gemeint
from volk_atlanter import muschel, flosse, stern, koralle, kristall, dreizack_zeichen, schlauch, stange, rohr, perle, kiste, KALK, KALK2, PERL, PERL2, ROSE, KOR, KOR2, TANG, TIEF, KRI, KRI2, MESS, MESS2, WASS, WASS2, P2
import atlanter as P
WAL, WAL2, WALB, HO, HO2, HO3 = 0x4d86a3, 0x5f9ab4, 0xdde9ea, 0xc49a68, 0xa87c4e, 0x7d5836
# (z, halbe Breite, oben, unten)
WS = [(2.2, .07, .17, .03), (2.12, .28, .27, -.12), (1.85, .47, .39, -.27), (1.4, .58, .47, -.35), (.8, .62, .51, -.39), (.1, .61, .51, -.4), (-.55, .53, .46, -.36), (-1.1, .39, .37, -.25), (-1.6, .23, .28, -.1), (-2.0, .13, .24, .04), (-2.14, .1, .23, .08)]
def wal_(z):
    for a, b in zip(WS, WS[1:]):
        if b[0] <= z <= a[0]: t = (a[0] - z) / (a[0] - b[0]); return [a[i] + (b[i] - a[i]) * t for i in (1, 2, 3)]
    return list(WS[0 if z > 0 else -1][1:])
def W_(z, a, o=0.):
    """Punkt auf der Walhaut: a = Winkel vom Rücken (0) zur Seite (+x bei +90°), o = Abstand"""
    w, t, b = wal_(z); m, h = (t + b) / 2, (t - b) / 2; s, c = math.sin(a), math.cos(a); e = lambda q: math.copysign(abs(q) ** .82, q); return (e(s) * (w + o), m + e(c) * (h + o), z)
def platte(k, z0, z1, a0, a1, c=T, rand=MESS, o=.03, n=4, niet=True):
    """Panzerplatte auf der Walhaut, beidseitig gespiegelt möglich, mit Bronzerand"""
    e = .045; A = lambda i, q=0.: a0 + (a1 - a0) * i / n; g = [z1 + (z0 - z1) * j / 2 for j in range(3)]; V = [W_(z, A(i), o + (.012 if j == 1 else 0)) for j, z in enumerate(g) for i in range(n + 1)]; m = n + 1; k.add(V, [(j * m + i, j * m + i + 1, j * m + m + i + 1, j * m + m + i) for j in range(2) for i in range(n)], c, mt(c), jit=.03)
    for z, d in ((z0, -1), (z1, 1)): R = [W_(z, A(i), o + .012) for i in range(m)] + [W_(z + d * -e, A(i), o + .016) for i in range(m)] + [W_(z, A(i), -.01) for i in range(m)]; F = [(i, i + 1, m + i + 1, m + i) for i in range(n)] + [(2 * m + i, 2 * m + i + 1, i + 1, i) for i in range(n)]; k.add(R, F if d < 0 else [f[::-1] for f in F], rand, jit=.03)
    if niet: [k.ball(rand, W_((z0 + z1) / 2, a, o + .02), .028, 0, 0, (0, 0, 0)) for a in (a0 + .12, a1 - .12)]
def delfin(k, p, s=1., ry=0., c=0x7fb2c9, band=T):
    """Delfin im Sprung, Schnauze nach +z, Geschirrband in Spielerfarbe"""
    with k.at(p, ry, s):
        Q = [(-.5, -.1, .02), (-.38, .02, .055), (-.2, .1, .105), (.0, .14, .13), (.2, .11, .115), (.33, .05, .085), (.4, .015, .045), (.53, -.02, .022)]; m = 8; V = [(math.sin(a) * r, y + math.cos(a) * r * 1.05, z) for z, y, r in Q for a in [i / m * TAU for i in range(m)]]
        for cc, I in ((c, (7, 0, 1, 6)), (0xeaf3f4, (2, 3, 4, 5))): k.add(V, [(j * m + i, j * m + m + i, j * m + m + (i + 1) % m, j * m + (i + 1) % m) for j in range(len(Q) - 1) for i in I], cc, jit=.04)
        k.add(V[-m:], [tuple(range(m))[::-1]], c); flosse(k, [(0, .23, -.1), (0, .26, .06)], [(0, .42, -.16), (0, .36, -.05)], tint(c, .82), .3); [two(k, [(e * .09, .07, .17), (e * .1, .05, .05), (e * .3, -.05, -.02)], [(0, 1, 2)], tint(c, .82)) for e in (1, -1)]; [two(k, [(0, -.1, -.46), (e * .2, -.13, -.62), (e * .05, -.115, -.56)], [(0, 1, 2)], tint(c, .82)) for e in (1, -1)]; [k.ball(0x18303c, (e * .072, .08, .34), .016, 0) for e in (1, -1)]
        lat(k, [(.134, -.03), (.142, 0), (.134, .03)], band, 9, (0, .14, .02), cap=False, rx=PI / 2, m=mt(band))
def fahne_(k, H, w=.62, h=.7, y1=None, r=.03):
    """Fahnenstange mit Dreizackbanner nach hinten, Kammmuschel an der Spitze"""
    y1 = y1 or H - .1; stange(k, TIEF, (0, 0, 0), (0, H, 0), r, 6, .75); muschel(k, (0, H - .02, 0), .17, 4, 1.4, (PERL, T), PI / 2, tief=.25); V = [(.026 * math.sin(i * 1.5 + j * .4), y1 - h * j / 2 - .04 * i, -.02 - w * i / 4) for i in range(5) for j in range(3)]; two(k, V, [(i * 3 + j, i * 3 + j + 1, i * 3 + j + 4, i * 3 + j + 3) for i in range(4) for j in range(2)], T, 't')
    a, b, c = V[12], V[13], V[14]; two(k, [a, b, (0, a[1] - .06, a[2] - w * .28)], [(0, 1, 2)], PERL); two(k, [b, c, (0, c[1] - .0, c[2] - w * .28)], [(0, 1, 2)], PERL)
    for e in (1, -1):
        with k.at((V[7][0] + e * .042, V[7][1] - .02, V[7][2]), e * PI / 2): dreizack_zeichen(k, h * .62)
def deck_(k, x, z0, z1, y, n, d=.05):
    """Plattform aus Querplanken mit Randbalken"""
    [k.box((HO, HO2)[i % 2], (0, y - d, z0 + (z1 - z0) * (i + .5) / n), (2 * x, d, (z1 - z0) / n * .97), b=0) for i in range(n)]; [k.box(HO3, (s * x, y - d * 1.8, (z0 + z1) / 2), (.05, d * 1.9, z1 - z0 + .04), b=0) for s in (1, -1)]
def gelaender(k, Q, y, h=.2, c=T, r=.02):
    """Geländer über die Punkte Q = [(x, z), …]"""
    [stange(k, HO3, (x, y - .05, z), (x, y + h, z), r, 5, 1, ende=True) for x, z in Q]; [stange(k, c, (a[0], y + h, a[1]), (b[0], y + h, b[1]), r * 1.15, 5, 1, m=mt(c), anfang=True, ende=True) for a, b in zip(Q, Q[1:])]
def u_war_v48(k):                                                       # Walkampfschiff
    m = 14; A = [i / m * TAU for i in range(m)]; V = [W_(z, a) for z, *_ in WS for a in A]
    for j in range(len(WS) - 1):
        for i in range(m): b = 5 <= i <= 8; k.add([V[j * m + i], V[j * m + (i + 1) % m], V[j * m + m + (i + 1) % m], V[j * m + m + i]], [(0, 1, 2, 3)], tint(WALB, (1, .9)[i % 2]) if b else (WAL2 if i in (4, 9) else WAL), jit=.035)
    k.add(V[:m], [tuple(range(m))[::-1]], WAL); k.add(V[-m:], [tuple(range(m))], WAL)
    for s in (1, -1):                                                   # Maul, Auge, Brustflosse
        schlauch(k, WALB, [W_(z, s * a, .008) for z, a in ((2.13, 1.45), (1.9, 1.5), (1.6, 1.52), (1.38, 1.38))], [.016, .024, .024, .01], 4); x, y, z = W_(1.36, s * 1.06, 0); k.ball(MESS, (x, y, z), (.06, .085, .095), 1, 0, (0, 0, 0)); k.ball(0xf3f7f4, (x + s * .028, y + .006, z), (.045, .058, .066), 1, 0, (0, 0, 0)); k.ball(0x16303f, (x + s * .056, y + .008, z + .01), (.026, .036, .04), 0, 0, (0, 0, 0))
        two(k, [(s * .52, .02, 1.12), (s * .54, .0, .72), (s * .92, .09, .5), (s * 1.12, .05, .34), (s * 1.0, .08, .74)], [(0, 1, 2), (0, 2, 4), (4, 2, 3)], WAL2); two(k, [(s * 1.0, .083, .74), (s * 1.12, .053, .34), (s * 1.02, .085, .56)], [(0, 1, 2)], T, 't')
    for z0, z1, a, c in ((1.5, 1.98, .95, T), (.96, 1.24, 1.5, PERL), (-1.02, -.7, 1.45, PERL), (-1.42, -1.1, 1.4, T)): platte(k, z0, z1, -a, a, c, n=6)
    for s in (1, -1): [platte(k, z0, z1, *sorted((s * .8, s * 1.6)), c, n=3, niet=False) for z0, z1, c in ((.4, .8, T), (-.06, .36, PERL), (-.54, -.1, T))]
    for s in (1, -1): [stern(k, W_(z, s * 1.22, .05), .085, c, s * PI / 2, -.25) for z, c in ((.6, PERL), (.15, KOR), (-.32, PERL))]
    schlauch(k, [KALK, PERL2, KALK, PERL2, KALK, PERL2], [(0, .16 + .01 * i, 2.14 + .105 * i) for i in range(7)], [.085, .075, .064, .052, .038, .022, 0], 7); lat(k, [(.13, 0), (.15, .03), (.1, .09)], MESS, 9, (0, .16, 2.12), cap=False, rx=PI / 2 - .1)      # Rammhorn in Bronzefassung
    [schlauch(k, WASS2, [(0, .42, 1.42), (s * .05, .72, 1.4), (s * .18, .84, 1.37), (s * .27, .74, 1.34)], [.03, .034, .036, .0], 5, 'g') for s in (1, -1)]; [k.ball(0xf2fdff, (x, y, z), .026, 0, 0, (0, 0, 0), m='g') for x, y, z in ((.05, .92, 1.4), (-.1, .95, 1.35), (.29, .66, 1.3))]      # Blas
    for z in (.6, -.6): R = [W_(z, -1.75 + 3.5 * i / 10, .035) for i in range(11)]; schlauch(k, HO3, R, [.034] * 11, 4)      # Gurte
    # Turm: Unterbau, zwei Seitenbalkone vorn und hinten, Obergeschoss mit Muschelzinnen
    [k.beam(HO3, (s * .36, .5, -.66), (s * .36, .5, .66), .09, .14, 0) for s in (1, -1)]; deck_(k, .47, -.64, .64, .6, 6); X, Z, Y = .4, .5, 1.3
    [stange(k, HO3, (s * .43, .5, z * .55), (s * X, Y + .02, z * Z), .045, 6, .9) for s in (1, -1) for z in (1, -1)]
    for ry, L, o in ((0, X, Z), (PI, X, Z), (PI / 2, Z, X), (-PI / 2, Z, X)):
        with k.at((0, 0, 0), ry):
            n = 5; [k.add([(-L * 1.04 + 2.08 * L * i / n, .58, o + .05), (-L * 1.04 + 2.08 * L * (i + 1) / n, .58, o + .05), (-L + 2 * L * (i + 1) / n, Y - .04, o), (-L + 2 * L * i / n, Y - .04, o)], [(0, 1, 2, 3)], mix(HO, HO2, (i * .37 + .1) % 1), jit=.03) for i in range(n)]; k.box(T, (0, .66, o + .045), (2 * L + .1, .07, .05), b=0, m='t'); k.box(T, (0, 1.12, o + .018), (2 * L + .04, .07, .045), b=0, m='t')
            if ry in (0, PI): P.rng(k, MESS, (0, .92, o - .03), .125, .1, 8); P.disc(k, 0x2c4450, (0, .92, o + .078), .1, 8)
            else: muschel(k, (0, .76, o + .035), .27, 5, 1.4, (PERL, T), 0, -.07, tief=.22)
    deck_(k, X + .07, -Z - .07, Z + .07, Y, 5); q = X + .05, Z + .05
    for ry, L, o, n in ((0, *q, 2), (PI, *q, 2), (PI / 2, q[1], q[0], 3), (-PI / 2, q[1], q[0], 3)):
        with k.at((0, 0, 0), ry): [muschel(k, (-L + 2 * L * (i + .5) / n, Y - .03, o), .3, 3, 1.3, (T, PERL, T) if i % 2 == 0 else (PERL, T, PERL), tief=.16, ohren=False) for i in range(n)]
    [k.ball(PERL, (s * q[0], Y + .2, z * q[1]), .055, 1, 0, (0, 0, 0)) for s in (1, -1) for z in (1, -1)]; [stange(k, HO3, (s * q[0], Y - .05, z * q[1]), (s * q[0], Y + .17, z * q[1]), .028, 5) for s in (1, -1) for z in (1, -1)]
    for e in (1, -1):                                                   # Vorder- und Achterdeck
        z0, z1 = (.66, 1.24) if e > 0 else (-1.26, -.66); deck_(k, .33, z0, z1, .62, 4); [stange(k, HO3, W_(z, s * .55, -.02), (s * .3, .56, z), .03, 5) for s in (1, -1) for z in (z0 + .1, z1 - .1)]; f = z1 - .02 if e > 0 else z0 + .02; b = z0 + .08 if e > 0 else z1 - .08; gelaender(k, [(-.32, b), (-.32, f), (.32, f), (.32, b)], .62, .21)
    [(stange(k, MESS, (s * .5, .72, .58), (s * .62, .8, .66), .016, 4), k.ball(KRI2, (s * .64, .72, .68), .058, 1, 0, (0, 0, 0), m='g'), stange(k, MESS, (s * .64, .82, .68), (s * .64, .77, .68), .03, 5)) for s in (1, -1)]
    for n, s in (('oarL', 1), ('oarR', -1)):                            # Schwanzflosse in zwei Hälften
        with k.part(n, (s * .03, .22, -2.08)):
            O = [(0, .05), (.26, -.02), (.56, -.2), (.78, -.46), (.5, -.42), (.24, -.36), (0, -.24)]; V = [(s * x, (.055 if i in (0, 1, 6) else .02) + x * .1, z) for i, (x, z) in enumerate(O)] + [(s * x, (-.045 if i in (0, 1, 6) else -.005) + x * .1, z) for i, (x, z) in enumerate(O)]; F = [(0, 1, 5, 6), (1, 2, 4, 5), (2, 3, 4)]; two(k, V, F + [tuple(7 + i for i in f) for f in F] + [(i, i + 1, 8 + i, 7 + i) for i in range(6)], WAL2); w = [(s * x, .035 + x * .1, z) for x, z in ((.42, -.12), (.56, -.21), (.76, -.45), (.52, -.36))]; two(k, w, [(0, 1, 2, 3)], T, 't'); k.ball(WAL, (0, 0, 0), (.1, .085, .14), 1, 0, (0, 0, 0))
    mast_(k, lambda k: fahne_(k, 1.55, .72, .62), Y - .02, -.38)
def rippe_(j, i): return (T, 't') if i % 2 == 0 else ((PERL, 0xf6e6e2, 0xf3d3d0, ROSE)[min(j, 3)], 'v')
def gespann(k, y, z, s=1., dx=.3, ab=.26, lang=.82):
    """Zwei Delfine am Zugseil: Drehpunkt an der Bugöse"""
    for n, q in (('oarL', 1), ('oarR', -1)):
        with k.part(n, (q * dx, y, z)): delfin(k, (q * ab, -y - .03, lang), s, q * .06, (0x7fb2c9, 0x8fbfd0)[q > 0]); [schlauch(k, HO3, [(0, 0, 0), (q * ab * .5 + e * .05, -y * .45 + .02, lang * .42), (q * ab + e * .12 * s, -y - .03 + .16 * s, lang + .02)], [.014] * 3, 4) for e in (1, -1)]; k.ball(MESS, (0, 0, 0), .045, 0)
def muschelboot(k, L, w, D, top, bow, stern_, R, n, dach):
    h = rumpf(k, L, w, top, bow, stern_, -.24, (.28, .2), rippe_, deck=D, n=n, e=2.1, strips=4, rail=KALK, ends=(ROSE, ROSE), full=.62, pb=2.2); y, z = bug(h)[1:]; y2, z2 = bug(h, -1)[1:]
    for q in (1, -1): [k.ball(PERL, h.q(-.8 + 1.6 * i / 6, top + .03 + (bow if i > 3 else stern_) * max(0, abs(-.8 + 1.6 * i / 6)) ** 2.2, -.02, q), .05, 0, 0) for i in range(7)]
    muschel(k, (0, y - .1, z + .02), .34 * w + .1, 5, 1.5, (PERL, T), tief=.3); koralle(k, (.16, y - .1, z - .16), .3, KOR, .03, 4, .6, 1., 2); koralle(k, (-.16, y - .1, z - .16), .26, KOR2, .03, 4, 2.6, 1., 2)
    zz = z2 + .28; muschel(k, (0, D + .02, zz - .08), R, 8, 1.22, (T, PERL), 0, dach, tief=.36, ohren=False); k.ball(PERL, (0, D + .2, zz + .2), .19, 1, 0, (0, 0, 0), jit=.03); lat(k, [(.22, -.02), (.26, .07), (.2, .1)], [ROSE, T], 10, (0, D, zz + .2), cap=TIEF, m=None)
    return h, z
def leuchte_b(k, p, H=.62): x, y, z = p; stange(k, KOR2, p, (x, y + H, z), .024, 5, .8); muschel(k, (x, y + H - .02, z - .03), .13, 3, 1.4, (T, PERL, T), rx=-.2, tief=.3, ohren=False); k.ball(KRI2, (x, y + H + .06, z + .02), .055, 1, 0, (0, 0, 0), m='g')
def u_cog_v48(k):                                                       # Muschelboot
    L, D = 3.3, .32; h, z = muschelboot(k, L, .78, D, .5, .3, .26, 1.12, 14, .42)
    P.amphore(k, (.5, D, .3), .8); P.amphore(k, (.54, D, .02), .7, ROSE); P.fangkorb(k, (-.5, D, .2), .85); P.perlschale(k, (-.5, D, -.42), .8); [leuchte_b(k, (q * (h.x(1.1 / L * 2, D) - .13), D, 1.1), .6) for q in (1, -1)]; gespann(k, .34, z - .3, 1.0, .3, .28, .98)
    mast_(k, lambda k: fahne_(k, 1.75, .7, .62), D, .08)
def u_troop_v48(k):                                                     # Großes Muschelboot
    L, D = 4.5, .5; h, z = muschelboot(k, L, 1.04, D, .72, .36, .3, 1.5, 18, .42)
    for q in (1, -1):
        for i, zz in enumerate((-.9, -.3, .3, .9)):
            with k.at((q * (h.x(zz / L * 2, .56) + .02), .5, zz), q * PI / 2, 1, .0): muschel(k, (0, 0, 0), .24, 4, 1.45, (PERL, KOR2) if i % 2 else (PERL, T), tief=.25)
    [leuchte_b(k, (q * (h.x(zz / L * 2, D) - .15), D, zz), .72) for q in (1, -1) for zz in (1.45, -1.35)]; P.amphore(k, (.78, D, .55), .8); P.fangkorb(k, (-.78, D, .5), .8); gespann(k, .5, z - .34, 1.2, .36, .32, 1.12)
    mast_(k, lambda k: fahne_(k, 2.25, .95, .85, r=.04), D, .08)
ALL = {'u_war_v48': lift(u_war_v48), 'u_cog_v48': lift(u_cog_v48), 'u_troop_v48': lift(u_troop_v48)}
