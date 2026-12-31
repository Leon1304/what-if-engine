# Schiffe von Volk 63 Babylonier (Gruppe m63): kreisrunde Korbboote aus Schilf und Pech. Kriegsschiff (u_war_v63) = Rundboot mit Turm: Riesenkorb, Kampfdeck mit Brüstung, glasierter Bogenturm, Löwenkopf am Bug, Steuerbalkon am Heck;
# Lastkahn (u_cog_v63) = Quffa mit Krügen, Datteln und Packesel; Truppenschiff (u_troop_v63) = Große Quffa mit Sonnensegel am Rand. Besatzung (HULL): Bug .25 bei z .92, Mitte auf dem Turm 1.0, Heck .42 bei z −1.55; Breite 1.2.
from schiffe import *
import babylonier as P
from babylonier import GL, GL2, GL3, GB, WS, BRZ, HO, HO2, HOH, SCH, SCH2, SCH3, PECH, TON, LZ2, DU, bx, fl, two_, flach, stern, loewe, borte, zinne
from schlank import stange
HT = (0xb97f55, 0x8f5c3a, 0xd3a27c)
def ring(k, P_, n, f, um=False):
    """Drehkörper mit eigener Farbe je Feld: f(j, i) → Farbe; um = Innenseite"""
    X = [(math.sin(i / n * TAU), math.cos(i / n * TAU)) for i in range(n)]
    for j, ((r, y), (q, u)) in enumerate(zip(P_, P_[1:])):
        for i in range(n):
            (a, b), (c, d) = X[i], X[(i + 1) % n]; V = [(a * r, y, b * r), (c * r, y, d * r), (c * q, u, d * q), (a * q, u, b * q)]; fl(k, f(j, i), V[::-1] if um else V)
def rumpf63(k, R, deck, top, n=24, ros=2):
    """Runder Korb: unten Pech, darüber geflochtenes Schilf, Band in Spielerfarbe mit Rosetten, Wulstrand; Deck aus Palmbohlen"""
    ring(k, [(R * .6, -.36), (R * .86, -.2), (R * .97, .02)], n, lambda j, i: tint(PECH, 1 + .12 * ((i + j) % 2)))
    h_ = top - .22; B = [(R * (.97 + .04 * t), .02 + h_ * t) for t in (0, .25, .5, .75, 1)]; ring(k, B, n, lambda j, i: (SCH2, SCH, SCH3)[((i + j) % 2) * (1 + ((i // 2 + j) % 3 == 0))]); ring(k, [(R * 1.01, top - .2), (R * .985, top - .02)], n, lambda j, i: T)
    W = [(R * .985, top - .03), (R * 1.012, top), (R * .985, top + .035), (R * .935, top + .035), (R * .92, top - .01)]; ring(k, W, n, lambda j, i: (PECH, HOH)[i % 2]); ring(k, [(R * .925, top), (R * .9, deck)], n, lambda j, i: (SCH2, SCH)[i % 2], True)
    for i in range(0, n, 2) if ros else ():
        a = (i + .5) / n * TAU
        with k.at((math.sin(a) * R * .995 * math.cos(PI / n), top - .11, math.cos(a) * R * .995 * math.cos(PI / n)), a, 1, -.13): P.rosette(k, 0, 0, .012, .062)
    r = R * .905 * math.cos(PI / n); m = 9
    for i in range(m):
        z0, z1 = -r + 2 * r * i / m, -r + 2 * r * (i + 1) / m; w = lambda z: math.sqrt(max(0, r * r - z * z)); zm = (z0 + z1) / 2; Q = [(-w(z0), z0), (-w(zm), zm), (-w(z1), z1), (w(z1), z1), (w(zm), zm), (w(z0), z0)]; Q = [q for a, q in enumerate(Q) if not (i == 0 and a == 5) and not (i == m - 1 and a == 3)]; flach(k, (HOH, 0xb0824a, 0xcaa066)[i % 3], Q, deck)
def ruderer(k, p, c=T, haut=HT[0], s=.86, ry=0):
    """Kniender Paddler mit Stirnband und Bart"""
    with k.at(p, ry, s): lat(k, [(.12, 0), (.1, .07), (.095, .12), (.072, .24), (.03, .27)], [WS if c is T else GL, c, c, c], 6, cap=False); k.ball(haut, (0, .325, .005), .06, 0); k.ball(0x231915, (0, .345, -.018), .06, 0); lat(k, [(.067, .345), (.066, .372)], GB if c is T else T, 6, cap=False); P.kiste(k, 0x231915, (0, .24, .05), (.06, .075, .03), ohne=(1,))
def paddel(k, x, y, Z): [oars(k, s, (x, y, 0), Z, (-.2, .16), (.42, -.42), .02, PINE, .2, .075) for s in (1, -1)]
def loewenbug(k, z, y, s=1.):
    """Geschnitzter Löwenkopf am Bug, Blick nach +z"""
    with k.at((0, y, z), 0, s): stange(k, GL2, (0, -.16, -.1), (0, .1, .06), .1, 7, 1.1); lat(k, [(.1, -.09), (.19, -.05), (.2, .02), (.12, .06)], [WS, BRZ, WS], 9, (0, .16, .06), rx=PI / 2 - .1, cap=WS); k.ball(GB, (0, .17, .15), (.115, .115, .1), 1); bx(k, GB, (0, .09, .23), (.11, .08, .12)); bx(k, WS, (0, .065, .235), (.08, .03, .085), ohne=()); bx(k, HO2, (0, .155, .288), (.05, .03, .02), ohne=()); [(k.ball(DU, (q * .055, .205, .235), .018, 0), k.ball(GB, (q * .1, .275, .09), .04, 0)) for q in (1, -1)]
def u_war_v63(k):
    R, D = 1.3, .25; rumpf63(k, R, D, .46)
    X = lambda z: .5 * (1 - .95 * abs(z / 2) ** 3.4) * 1.2 - .012; Z = (-1.08, -.55, 0, .55, 1.08)               # Brüstung des Kampfdecks: folgt den Schilden der Ausbaustufen (gear.glb × 1.2)
    for s in (1, -1):
        for a, b in zip(Z, Z[1:]):
            xa, xb = X(a), X(b); V = lambda y, o: [(s * (xa + o), y, a), (s * (xb + o), y, b)]; (a0, b0), (a1, b1), (c0, d0), (c1, d1) = V(D, 0), V(.56, 0), V(D, -.05), V(.56, -.05); g = 1 if s < 0 else -1
            for C, Q in ((GL, (a0, b0, b1, a1)), (HOH, (d0, c0, c1, d1)), (GB, (a1, b1, d1, c1))): fl(k, C, Q[::g])
            for y0, y1, c in ((.27, .3, GB), (.49, .52, GB), (.33, .46, T)): fl(k, c, [(s * (xa + .006), y0, a), (s * (xb + .006), y0, b), (s * (xb + .006), y1, b), (s * (xa + .006), y1, a)][::g])
        for z in (-1.08, 1.08): bx(k, HO2, (s * (X(z) - .025), D, z), (.075, .4, .075)); k.ball(GB, (s * (X(z) - .025), .69, z), .05, 0)
    [ruderer(k, (s * .9, D, z), T if (i + (s > 0)) % 2 else WS, HT[(i + (s > 0)) % 3]) for s in (1, -1) for i, z in enumerate((-.42, .06, .54))]; paddel(k, 1.17, .56, (-.3, .18, .66))
    # Turm: glasierter Schaft auf Lehmsockel, Löwen, Bogenschlitze, Kampfkorb mit Stufenzinnen
    y0, H, w = D, 1.0, .62; bx(k, LZ2, (0, y0, -.02), (w + .08, .1, w + .08)); bx(k, GL, (0, y0 + .1, -.02), (w, H - y0 - .16, w))
    for q in range(4):
        with k.at((0, 0, -.02), q * PI / 2):
            z = w / 2 + .006; [P.qd(k, GB, (0, y, z), (w, .025)) for y in (.38, .6)]; P.qd(k, T, (0, .63, z), (w, .28)); P.qd(k, GB, (0, .91, z), (w, .02))
            if q == 0: fl(k, DU, [(x, y0 + .1 + y, z + .004) for x, y in P.bogen_(.2, .29)][::1])
            else: [P.rosette(k, x, .5, z + .004, .06) for x in (-.18, 0, .18)]
            loewe(k, (-.02, .775, z + .006), .13, um=q % 2 == 1)
            [k.beam(HO2, (e * .2, .8, w / 2), (e * .2, H - .05, w / 2 + .1), .035, .035, 0) for e in (1, -1)]
    a = w + .24; bx(k, HO, (0, H - .06, -.02), (a, .06, a), ohne=()); P.qz_(k, HOH, (0, H + .004, -.02), (a - .14, a - .14))
    for q in range(4):
        with k.at((0, H, -.02), q * PI / 2): bx(k, T, (0, 0, a / 2 - .03), (a - (.12 if q % 2 else 0), .13, .06)); [zinne(k, (x, .13, a / 2 - .03), .19, .13, .06) for x in ((-.32, 0, .32) if q % 2 == 0 else (0,))]
    P.leiter(k, (0, D, -.66), (0, H + .05, -.47), 6, .2)
    # Steuerbalkon am Heck und Löwenbug
    bx(k, HO, (0, .34, -1.6), (.98, .08, .9), ohne=()); P.qz_(k, HOH, (0, .423, -1.6), (.9, .82)); [k.beam(HO2, (s * .3, .02, -1.2), (s * .3, .35, -1.92), .07, .07, 0) for s in (1, -1)]
    for p, d in (((.47, .42, -1.6), (.05, .16, .9)), ((-.47, .42, -1.6), (.05, .16, .9)), ((0, .42, -2.03), (.89, .16, .05))): bx(k, T, p, d); bx(k, GB, (p[0], .58, p[2]), (d[0] + .02, .03, d[2] + .02), ohne=())
    with k.at((0, .42, -2.058), PI): stern(k, (0, .075, .0), .075)
    k.rod(PINE, (.12, .82, -1.72), (.2, -.3, -2.3), .024, 5); two_(k, T, [(.17, .08, -2.18), (.17, 0, -2.0), (.2, -.34, -2.22), (.2, -.26, -2.42)])
    loewenbug(k, 1.34, .5, 1.1); [P.krug(k, (s * .78, D, .92), .62, c) for s, c in ((1, TON), (-1, LZ2))]; k.cyl(ROPE, (.8, D, -.86), .1, .06, 8); k.cyl(ROPE, (-.8, D, -.86), .1, .06, 8)
    def m(k): P.banner63(k, (0, 0, 0), 1.75, 0, 'loewe', .62, .7)
    mast_(k, m, .62, -.56); bx(k, HO2, (0, D, -.56), (.09, .37, .09))
def lasten(k, p, art, s=1., ry=0):
    if art == 'krug': P.krug(k, p, s, TON)
    elif art == 'krug2': P.krug(k, p, s, LZ2, 0xe2c060)
    elif art == 'korb': P.dattelkorb(k, p, s)
    elif art == 'ziegel': P.ziegel(k, p, 2, 3, 2, ry, s=s)
    elif art == 'sack': P.sck(k, p, s)
def u_cog_v63(k):
    R, D = 1.27, .32; rumpf63(k, R, D, .56)
    for x, z, a, s, r in ((.72, .52, 'krug', 1.1, 0), (.93, .3, 'krug2', .95, 0), (.7, .24, 'krug2', .85, 0), (-.72, -.62, 'ziegel', 1., .5), (-.93, -.1, 'korb', 1.15, 0), (-.68, -.2, 'korb', 1., 0), (-.84, .26, 'sack', 1.1, 0), (-.66, .5, 'sack', .95, 0), (.68, -.76, 'korb', 1., 0), (0, -1.0, 'krug', .8, 0)): lasten(k, (x, D, z), a, s, r)
    P.esel(k, (.8, D, -.32), .15, 1.05); paddel(k, 1.14, .66, (-.12, .5))
    def m(k): P.banner63(k, (0, 0, 0), 2.0, 0, 'stern', .8, .8)
    mast_(k, m, D, .02); lat(k, [(.12, D), (.08, D + .1)], HO2, 7, (0, 0, .02), cap=HO2)
def u_troop_v63(k):
    R, D = 1.78, .5; rumpf63(k, R, D, .78, 28, 0)
    for i in range(14):                                                    # Hochschilde an der Reling
        a = (i + .5) / 14 * TAU
        if min(abs(a - q * PI / 2) for q in range(5)) < .24: continue
        with k.at((math.sin(a) * R * .985, .6, math.cos(a) * R * .985), a): O = [(-.13, 0), (.13, 0), (.13, .26), (.07, .36), (-.07, .36), (-.13, .26)]; fl(k, GB, [(x, y, .05) for x, y in O]); fl(k, HO2, [(x, y, .02) for x, y in O[::-1]]); [fl(k, GB, [(*O[j], .02), (*O[(j + 1) % 6], .02), (*O[(j + 1) % 6], .05), (*O[j], .05)]) for j in range(6)]; fl(k, (T, GL)[i % 2], [(x * .8, y * .84 + .025, .056) for x, y in O]); stern(k, (0, .17, .062), .08, WS if i % 2 == 0 else GB, 0, None)
    for s in (1, -1):                                                      # Sonnensegel über den Bänken am Rand
        z0, z1 = -.62, .62; x0, x1 = .95, 1.52; [stange(k, HO, (s * x, D, z), (s * x, h, z), .03, 5) for z in (z0, z1) for x, h in ((x0, 1.42), (x1, 1.22))]
        for i in range(4): a, b = z0 - .08 + (z1 - z0 + .16) * i / 4, z0 - .08 + (z1 - z0 + .16) * (i + 1) / 4; two_(k, T if i % 2 == 0 else WS, [(s * (x0 - .08), 1.45, a), (s * (x0 - .08), 1.45, b), (s * (x1 + .06), 1.22, b), (s * (x1 + .06), 1.22, a)]); two_(k, GB, [(s * (x1 + .06), 1.22, a), (s * (x1 + .06), 1.22, b), (s * (x1 + .07), 1.12, (a + b) / 2)])
        bx(k, HOH, (s * 1.3, D + .1, 0), (.22, .05, 1.1), ohne=()); [bx(k, HO2, (s * 1.3, D, z), (.18, .1, .06)) for z in (-.45, .45)]
    for x, z, a, s in ((.95, 1.0, 'krug', 1.1), (1.12, .84, 'krug2', .95), (-.95, 1.0, 'korb', 1.2), (-1.14, .82, 'korb', 1.), (.98, -1.0, 'sack', 1.2), (1.16, -.8, 'sack', 1.), (-1.0, -.98, 'ziegel', 1.), (0, 1.36, 'krug', .8)): lasten(k, (x, D, z), a, s, .7)
    loewenbug(k, 1.82, .86, 1.2); paddel(k, 1.66, .88, (-.72, -.36, .36, .72)); k.rod(PINE, (.0, 1.25, -1.5), (.12, -.35, -2.25), .03, 5); two_(k, T, [(.09, .08, -2.12), (.09, .02, -1.94), (.12, -.42, -2.2), (.12, -.34, -2.4)])
    def m(k):
        k.rod(HO, (0, 0, 0), (0, 2.75, 0), .055, 7, .65); f = sheet_(k, 1.7, 1.5, 2.5, 1.25, .06, .3, 6, 4, arch=.1, edge=GB); yard_(k, 1.7, 2.52, .06, HO2, .03); stern(k, (0, 2.98, 0), .17, GB, 0, None); stern(k, (0, 2.98, 0), .17, GB, PI, None); segelstern(k, f, 6, 4, 1.6, 1.25, .36); [ropeline(k, [(0, 2.6, 0), (q * .82, .3, z)], .01) for q in (1, -1) for z in (.9, -.9)]
    mast_(k, m, D, .05); lat(k, [(.15, D), (.1, D + .12)], HO2, 7, (0, 0, .05), cap=HO2)
def segelstern(k, f, nx, ny, w, h, r, c=WS, o=.02):
    """Achtstrahliger Stern auf beiden Seiten des Segels, an den Feldkanten geschnitten"""
    def g(x, y): u, v = nx / 2 + x / w * nx, ny / 2 - y / h * ny; i, j = max(0, min(nx - 1, math.floor(u))), max(0, min(ny - 1, math.floor(v))); a, b = u - i, v - j; q = [f(i, j), f(i + 1, j), f(i, j + 1), f(i + 1, j + 1)]; return [q[0][n] * (1 - a) * (1 - b) + q[1][n] * a * (1 - b) + q[2][n] * (1 - a) * b + q[3][n] * a * b for n in range(3)]
    def halb(p, a, w_, s):
        R = []
        for P1, P2 in zip(p, p[1:] + p[:1]):
            u, v = (P1[a] - w_) * s, (P2[a] - w_) * s
            if u >= 0: R.append(P1)
            if u * v < 0: t = u / (u - v); R.append((P1[0] + (P2[0] - P1[0]) * t, P1[1] + (P2[1] - P1[1]) * t))
        return R
    q = lambda i, r_: (math.sin(i * PI / 8) * r_, math.cos(i * PI / 8) * r_); S = [([q(i - 1, r * .46), q(i, r), q(i + 1, r * .46), (0, 0)], c, o) for i in range(0, 16, 2)] + [([q(i * 2, r * .26) for i in range(8)], GB, o * 1.6)]
    for p, cc, oo in S:
        for i in range(nx):
            for j in range(ny):
                a = p
                for ax, l, s in ((0, (i / nx - .5) * w, 1), (0, ((i + 1) / nx - .5) * w, -1), (1, (.5 - j / ny) * h, -1), (1, (.5 - (j + 1) / ny) * h, 1)): a = halb(a, ax, l, s) if len(a) > 2 else a
                if len(a) < 3: continue
                m = sum(x for x, _ in a) / len(a), sum(y for _, y in a) / len(a); V = [g(m[0] + (x - m[0]) * .9999, m[1] + (y - m[1]) * .9999) for x, y in a]; ar = sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(a, a[1:] + a[:1]))
                if abs(ar) < 1e-5: continue
                for d in (1, -1): k.add([(x, y, z + d * oo) for x, y, z in V], [tuple(range(len(V)))[::d if ar > 0 else -d]], cc, jit=.02)
ALL = {'u_war_v63': lift(u_war_v63), 'u_cog_v63': lift(u_cog_v63), 'u_troop_v63': lift(u_troop_v63)}
