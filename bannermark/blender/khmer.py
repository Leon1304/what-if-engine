# Volk 54 Khmer (Reich von Angkor, 9.–15. Jahrhundert), frei nach der Geschichte und den Reliefs am Bayon: Türme wie Lotusknospen aus grauem Sandstein auf Stufen aus rotem Laterit, Galerien mit steinernen Tonnendächern
# und Balusterfenstern, Naga-Geländer an Dammwegen, Wasserbecken mit Stufenufern. Nach Zhou Daguan (1296): Paläste und Amtshäuser aus Holz mit Dächern aus gelbem Ton oder Blei, die Häuser des Volkes auf Pfählen mit Stroh gedeckt,
# Marktfrauen auf Matten unter Schirmen. Dazu Zuckerpalmen, Reis, Ochsenkarren, Elefanten. Türme ohne Gesichter, keine Götterbilder, keine Schrift. Spielerfarbe in Ehrenschirmen, Hochfahnen, Traufborten, Giebelfeldern und Türtüchern.
from vietnamesen import *
SST, SST2, SST3, SSTD = 0xb0a997, 0x928c7d, 0xd0c8b2, 0x67625a                                     # Sandstein grau
LTR, LTR2, LTR3, LTRD = 0xa4523a, 0x87412f, 0xbd7150, 0x5f3024                                     # Laterit rot
TEK, TEK2, TEK3, TEKD = 0x8a4f2c, 0xa8683a, 0xc58d56, 0x4c2c1c                                     # Teakholz
GOL, GOL2, KRE, DUN, MOOS = 0xe3b04a, 0xf0cd7c, 0xf0e4c6, 0x241a16, 0x7d8a56
WA, WA2, GRN, GRN2, ERD, HA54, HB54 = 0x3f8494, 0x74b0ba, 0x7a9a48, 0x90ac58, 0xb08a5c, 0x8f5a38, 0xa56d45
TON = dict(c=0xb8722f, c2=0xd6963f, g=0xe8c67c, u=0x56331f, n=GOL)                                 # gelber Ton
BLEI = dict(c=0x6d7c86, c2=0x8d9ca4, g=0xdcc68c, u=0x4a3426, n=GOL)                                # Bleiziegel des Palasts
STRO = dict(c=0x9c7f48, c2=0xc0a262, g=0x7a5c34, u=0x4d3a22, n=None)                               # Stroh und Palmblatt
# ====================================================================== Stein
def mauer(k, p, w, h, d, ry=0, reihen=None, tap=.03, C=(LTR, LTR2, LTR3, LTRD), seiten=(0, 1, 2, 3), breit=.46, deck=None):
    """Quadermauer, leicht geböscht: C = Farben (Grund, dunkel, hell, Fuge); deck = Farbe der Deckplatte"""
    n = reihen or max(1, round(h / .22))
    with k.at(p, ry):
        stumpf(k, C[3], (0, 0, 0), w - .03, d - .03, w - .03 - 2 * tap, d - .03 - 2 * tap, h)
        for q in seiten:
            W, D = (w, d) if q % 2 == 0 else (d, w); m = max(1, round(W / breit)); al = math.atan2(tap, h)
            with k.at((0, 0, 0), q * PI / 2), k.at((0, 0, D / 2 - .012), 0, 1, -al):
                for j in range(n):
                    W_ = W - 2 * tap * (j + .5) / n; o = .5 * (j % 2); X = [-W_ / 2] + [-W_ / 2 + W_ * (i + o) / m for i in range(1 if not o else 0, m)] + [W_ / 2]
                    for x0, x1 in zip(X, X[1:]):
                        if x1 - x0 > .05: qd(k, mix(C[0], k.pick([C[1], C[2], C[0]]), k.R(.1, .9)), ((x0 + x1) / 2, h * j / n + .01, .014), (x1 - x0 - .02, h / n - .02))
        if deck: bx(k, deck, (0, h, 0), (w + .05 - 2 * tap, .05, d + .05 - 2 * tap))
SS = (SST, SST2, SST3, SSTD)
def eck(n):
    """Umriss mit gestuften Ecken, 12 oder 20 Punkte, von +z nach +x"""
    q = [(1, .46), (.84, .46), (.84, .84), (.46, .84), (.46, 1)] if n == 20 else [(1, .7), (.7, .7), (.7, 1)]
    P = []
    for i in range(4): a = i * PI / 2; P += [(x * math.cos(a) - z * math.sin(a), x * math.sin(a) + z * math.cos(a)) for x, z in q]
    return [(b, a) for a, b in P]
def eckig(k, P, C, n=12, p=(0, 0, 0), ry=0, cap=True, m=None, jit=.05):
    """wie lat, aber mit gestuftem Quadrat als Grundriss; P = [(halbe Breite, y), …]"""
    X = eck(n); C = C if isinstance(C, list) else [C] * (len(P) - 1)
    with k.at(p, ry):
        for j, c in enumerate(C): (r, y), (q, u) = P[j], P[j + 1]; k.add([(x * r, y, z * r) for x, z in X] + [(x * q, u, z * q) for x, z in X], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], c, m or mt(c), jit=jit)
        if cap: r, y = P[-1]; b = .7 if n == 12 else .84; [k.add([(x0 * r, y, z0 * r), (x0 * r, y, z1 * r), (x1 * r, y, z1 * r), (x1 * r, y, z0 * r)], [(0, 1, 2, 3)], C[-1], m or mt(C[-1]), jit=.02) for x0, x1, z0, z1 in ((-b, b, -b, b),) + (((-b, b, b, 1), (-b, b, -1, -b), (b, 1, -b, b), (-1, -b, -b, b)) if n == 12 else ())]
def knospe(k, p, r, h, c=SST, tuch_=False):
    """Lotusknospe als Bekrönung: Blattkranz, Knospe, Spitze"""
    lat(k, [(r * .8, 0), (r * 1.15, h * .16), (r * .82, h * .26), (r * .98, h * .42), (r * .6, h * .72), (r * .14, h * .9), (0, h * 1.08)], [tint(c, .85), T if tuch_ else tint(c, 1.12), c, tint(c, 1.08), c, GOL], 8, p)
def prang(k, p, r, h, n=5, C=(SST, SST2, SST3), ecken=12, tuch_=1, antefix=True, gold=True):
    """Turm wie eine Lotusknospe: gestufte Ringe mit Eckzacken in bauchigem Umriss, oben die Knospe. r = halbe Breite unten, tuch_ = Stufe mit Band in Spielerfarbe (oder None)"""
    f = lambda u: r * (1.0 - .16 * u - .62 * u ** 2.6); H = h * .8; y = 0.
    with k.at(p):
        g = [(1 - .1 * i) for i in range(n)]; s = sum(g); Y = [0.]
        for q in g: Y.append(Y[-1] + H * q / s)
        for i in range(n):
            a, b = Y[i], Y[i + 1]; e = b - a; w = f(a / H); v = f(b / H) * .94; c = mix(C[0], C[1], (i % 2) * .6)
            eckig(k, [(w * .93, a), (w * .93, a + e * .5), (w * 1.06, a + e * .66), (w * 1.02, a + e * .86), (v * .93, b)], [c, C[1], T if i == tuch_ else C[2], tint(C[1], .9)], ecken, cap=i == n - 1)
            if antefix:
                q_ = .74 if ecken == 12 else .8
                for j in range(4): A = j * PI / 2 + PI / 4; x = math.sin(A) * w * q_ * 1.414; z = math.cos(A) * w * q_ * 1.414; k.cone(C[2], (x, a + e * .8, z), w * .12, e * .66, 4)
                for j in range(4):
                    with k.at((0, 0, 0), j * PI / 2), k.at((0, a + e * .82, w * .98), 0, 1, -.12): E.zwei(k, [(-w * .27, 0, 0), (w * .27, 0, 0), (w * .24, e * .3, 0), (0, e * .74, 0), (-w * .24, e * .3, 0)], C[2])
        knospe(k, (0, H * .985, 0), f(1.) * 1.1, h * .24, C[2])
def giebel(k, p, w, h, ry=0, c=SST3, feld=T, tief=.07):
    """Flammengiebel über einer Tür: geschwungener Rahmen, Feld in Spielerfarbe, Nagaköpfe unten"""
    with k.at(p, ry):
        O = [(-.5, 0), (-.47, .3), (-.26, .5), (-.18, .78), (0, 1.12), (.18, .78), (.26, .5), (.47, .3), (.5, 0)]; I = [(x * .74, y * .72 + .03) for x, y in O]; V = lambda L, z: [(x * w, y * h, z) for x, y in L]; n = len(O)
        for i in range(n - 1): k.add(V([O[i], O[i + 1], I[i + 1], I[i]], tief), [(3, 2, 1, 0)], c, jit=.04); E.ori(k, [(*(O[i][0] * w, O[i][1] * h), tief), (*(O[i + 1][0] * w, O[i + 1][1] * h), tief), (*(O[i + 1][0] * w, O[i + 1][1] * h), 0), (*(O[i][0] * w, O[i][1] * h), 0)], tint(c, .9), (O[i][0] + O[i + 1][0], .6, 0))
        J = V(I, tief * .55); m = V([(0, .03)], tief * .55)[0]; [E.ori(k, [m, J[i], J[i + 1]], feld, (0, 0, 1)) for i in range(n - 1)]; k.cone(GOL, (0, h * .28, tief * .55), w * .12, tief * .5, 6, (PI / 2, 0, 0))
        for e in (1, -1): E.zwei(k, [(e * w * .46, 0, tief * .8), (e * w * .6, .0, tief * .8), (e * w * .7, h * .34, tief * .8), (e * w * .56, h * .24, tief * .8)], c)
def tor54(k, p, w, h, ry=0, C=SS, tuch_=T, offen=True, gh=None):
    """Türvorbau: Sockel, Pfeilerpaar, dunkle Öffnung mit Tuch, Flammengiebel"""
    with k.at(p, ry):
        qd(k, DUN, (0, 0, .016), (w * .56, h)); offen or [qd(k, TEK if e > 0 else TEK2, (e * w * .14, 0, .022), (w * .26, h * .98)) for e in (1, -1)]
        for e in (1, -1): bx(k, C[2], (e * w * .38, 0, .05), (w * .16, h, .12)); bx(k, C[1], (e * w * .38, 0, .06), (w * .22, h * .1, .15)); bx(k, C[0], (e * w * .38, h * .88, .06), (w * .22, h * .12, .15))
        bx(k, C[2], (0, h, .05), (w * 1.02, h * .14, .15)); tuch_ and offen and E.zwei(k, [(-w * .28, h * .52, .05), (0, h * .6, .06), (w * .28, h * .52, .05), (w * .28, h, .04), (-w * .28, h, .04)], tuch_); gh == 0 or giebel(k, (0, h * 1.14, .02), w * 1.05, gh or h * .62, 0, C[2])
def fenster_h(k, p, xs, y, w, h, n=4):
    """Balusterfenster in einer Rückwand (Blick nach −z), p = Mitte der Wandfläche"""
    with k.at(p, PI): [baluster(k, x, y, w, h, n) for x in xs]
def baluster(k, x, y, w, h, n=5, c=SST2, c2=SST3, licht_=False):
    """Fenster mit gedrechselten Steinstäben"""
    qd(k, E.GL if licht_ else DUN, (x, y, .012), (w, h), 'g' if licht_ else 'v'); [pl(k, c2, (x, yy, 0), (w + .08, .045, .06)) for yy in (y - .04, y + h)]
    for i in range(n): X = x - w / 2 + w * (i + .5) / n; lat(k, [(.018, y), (.03, y + h * .28), (.02, y + h * .5), (.03, y + h * .72), (.018, y + h)], c, 4, (X, 0, .03), cap=False)
def tonne(k, p, L, d, h, ry=0, C=(SST, SST2, SST3), zacken=True, n=4, giebel_=True):
    """Steinernes Kragdach: geschweifte Schale mit Rippen, First mit Lotuszacken"""
    Q = [(1.08, -.03), (1.04, .22), (.86, .56), (.52, .86), (0, 1.)]
    with k.at(p, ry):
        m = max(3, round(L / .24)); L += .06
        for e in (1, -1):
            for i in range(m):
                x0, x1 = -L / 2 + L * i / m, -L / 2 + L * (i + 1) / m; c = C[0] if i % 2 else mix(C[1], C[0], .35)
                for (a, u), (b, v) in zip(Q, Q[1:]): E.ori(k, [(x0, u * h, e * a * d / 2), (x1, u * h, e * a * d / 2), (x1, v * h, e * b * d / 2), (x0, v * h, e * b * d / 2)], c, (0, .6, e))
        for g in (1, -1):
            if giebel_:
                for (a, u), (b, v) in zip(Q, Q[1:]): E.ori(k, [(g * L / 2, u * h, -a * d / 2), (g * L / 2, u * h, a * d / 2), (g * L / 2, v * h, b * d / 2), (g * L / 2, v * h, -b * d / 2)][:4 if b else 3], C[2], (g, 0, 0))
        bx(k, C[1], (0, h * .97, 0), (L, .05, .1)); zacken and [k.cone(C[2], (-L / 2 + L * (i + .5) / max(2, round(L / .3)), h * .97 + .05, 0), .045, .12, 4) for i in range(max(2, round(L / .3)))]
def galerie(k, p, L, d=.62, h=.62, ry=0, sockel=.16, offen=True, joch=.42, C=SS, hinten=True, dach=.34, T_=True, licht_=False):
    """Säulengalerie: Sockel, Rückwand mit Balusterfenstern, Pfeiler vorn, Steindach; Borte in Spielerfarbe unter der Traufe"""
    with k.at(p, ry):
        bx(k, LTR2, (0, 0, 0), (L + .14, sockel * .55, d + .16)); bx(k, C[2], (0, sockel * .55, 0), (L + .06, sockel * .45, d + .08)); m = max(2, round(L / joch)); u = L / m; y = sockel
        bx(k, C[0], (0, y, -d * .28), (L, h, d * .4)); [bx(k, C[1], (-L / 2 + u * i, y, d / 2 - .06), (.09, h, .09)) for i in range(m + 1)] if offen else bx(k, C[0], (0, y, d * .2), (L, h, d * .5))
        if not offen:
            with k.at((0, 0, d * .45)): [baluster(k, -L / 2 + u * (i + .5), y + h * .28, u * .56, h * .46, 4, C[1], C[2], licht_) for i in range(m)]
        if hinten:
            with k.at((0, 0, -d * .48), PI): [baluster(k, -L / 2 + u * (i + .5), y + h * .3, u * .5, h * .42, 3, C[1], C[2]) for i in range(0, m, 2 if m > 4 else 1)]
        bx(k, C[2], (0, y + h, 0), (L + .08, .07, d + .06)); T_ and [bx(k, T, (0, y + h - .055, e * (d / 2 + .005)), (L + .05, .07, .04)) for e in (1, -1)]; tonne(k, (0, y + h + .06, 0), L, d + .06, dach, C=C)
def stufen54(k, p, w, n, d, h, ry=0, c=SST3, wange=LTR):
    """Steile Treppe mit Wangen, steigt nach −z"""
    stu(k, p, w, n, d, h, c, ry)
    with k.at(p, ry): [bx(k, wange, (e * (w / 2 + .05), 0, n * d * f / 2), (.1, h * n * g, n * d * f)) for e in (1, -1) for f, g in ((1., .36), (.64, .7), (.3, 1.02))]
def terrasse(k, p, w, d, h, C=SS, stufen=(), sw=.6, seiten=(0, 1, 2, 3), sims=True):
    """Tempelstufe: Quaderwand mit vorspringendem Sims; stufen = x-Lagen der Treppen vorn"""
    with k.at(p):
        mauer(k, (0, 0, 0), w, h - .05, d, 0, None if h > .3 else 1, .025, C, seiten); bx(k, SST3, (0, h - .05, 0), (w + .05, .05, d + .05)); sims and bx(k, C[1], (0, 0, 0), (w + .07, .06, d + .07))
        n = max(2, round(h / .1)); [stufen54(k, (x, 0, d / 2), sw, n, .085, h / n) for x in stufen]
def naga(k, P, s=1., c=SST3, h=.17, koepfe=(1, 1), pf=.4):
    """Naga-Geländer auf kurzen Pfosten entlang P (x, y, z); an den Enden (koepfe) der aufgerichtete Fächer mit sieben Zacken"""
    Q = [V3(q) for q in P]
    for a, b in zip(Q, Q[1:]):
        L = (b - a).length; n = max(1, round(L / pf)); [k.box(SST2, tuple(a.lerp(b, i / n) + V3((0, h * s * .42, 0))), (.07 * s, h * s * .9, .07 * s), b=0) for i in range(n + 1)]; k.rod(c, tuple(a + V3((0, h * s, 0))), tuple(b + V3((0, h * s, 0))), .052 * s, 6)
    for f, a, b in ((koepfe[0], Q[0], Q[1]), (koepfe[1], Q[-1], Q[-2])):
        if not f: continue
        q = (a - b); ry = math.atan2(q.x, q.z)
        with k.at(tuple(a + V3((0, h * s, 0))), ry, s):
            k.tube(c, [(0, 0, 0), (0, .02, .1), (0, .15, .16), (0, .24, .15)], [.052, .06, .06, .04], 6); V = [(-.05, .0, .13), (-.17, .13, .13), (-.21, .24, .15), (-.13, .27, .16), (-.12, .36, .18), (-.05, .33, .175), (0, .44, .2), (.05, .33, .175), (.12, .36, .18), (.13, .27, .16), (.21, .24, .15), (.17, .13, .13), (.05, .0, .13)]; m = (0, .16, .165)
            for i in range(len(V) - 1): E.zwei(k, [m, V[i], V[i + 1]], c if i % 2 else tint(c, .92))
            k.ball(GOL, (0, .2, .185), .032, 0)
def loewe(k, p, s=1., ry=0, c=SST3):
    """Sitzender Steinlöwe als Treppenwächter"""
    with k.at(p, ry, s): bx(k, SST2, (0, 0, 0), (.24, .08, .32)); k.blob(c, (0, .2, -.05), (.1, .13, .12), 0, .03); k.blob(c, (0, .32, .04), (.09, .12, .08), 0, .02); k.ball(c, (0, .47, .08), .085, 1); k.box(c, (0, .45, .17), (.07, .06, .06), b=0); [k.rod(c, (e * .06, .3, .08), (e * .06, .08, .12), .032, 5) for e in (1, -1)]; k.ball(tint(c, .85), (0, .49, .03), (.115, .12, .07), 0)
# ====================================================================== Holzbau
def kdach(k, p, w, d, h, over=.22, ry=0, S=TON, n=5, stufen=0, gt=.18, zier=True, feld=T, band=T, seg=.42, dst=.13):
    """Geschweiftes Satteldach, First entlang x: steil am First, flach an der Traufe; stufen = übereinander geschobene Dachabschnitte. Giebelfeld in Spielerfarbe, Ortgang endet unten in Nagaköpfen, oben im Firsthorn"""
    A, B = w / 2 + gt, d / 2 + over; g = lambda t: .42 * (1 - t) + .58 * (1 - t) ** 2.2; fw = g(d / 2 / B); dr = (h * fw - .08) / (1 - fw); Y = lambda t: -dr + (h + dr) * g(t); Ts = [i / n for i in range(n + 1)]; stroh = S is STRO
    Tl = [(-A, A, 0.)] if not stufen else [(-A * .64, A * .64, dst), (-A, -A * .64, 0.), (A * .64, A, 0.)] if stufen == 1 else [(-A * .42, A * .42, 2 * dst), (-A * .74, -A * .42, dst), (A * .42, A * .74, dst), (-A, -A * .74, 0.), (A * .74, A, 0.)]
    with k.at(p, ry):
        if stufen: bx(k, S['u'], (0, 0, 0), (2 * Tl[0][1] - .3, Tl[0][2] + .02, d - .04))
        for x0, x1, o in Tl:
            m = max(1, round((x1 - x0) / seg)); u = (x1 - x0) / m
            for e in (1, -1):
                for j, (a, b) in enumerate(zip(Ts, Ts[1:])):
                    q = max(0., a - .035)
                    for i in range(m): c = mix(S['c'], S['c2'], (.18 if (i + j) % 2 else .72) + k.R(-.15, .15)); E.ori(k, [(x0 + u * i, Y(q) + o, e * B * q), (x0 + u * (i + 1), Y(q) + o, e * B * q), (x0 + u * (i + 1), Y(b) + o + .03, e * B * b), (x0 + u * i, Y(b) + o + .03, e * B * b)], c, (0, 1, e * .5))
                    if b * B > d / 2 - .12: E.ori(k, [(x0, Y(a) + o - .035, e * B * a), (x1, Y(a) + o - .035, e * B * a), (x1, Y(b) + o - .035, e * B * b), (x0, Y(b) + o - .035, e * B * b)], S['u'], (0, -1, 0))
                bx(k, band or S['g'], ((x0 + x1) / 2, Y(1) + o - .045, e * (B - .005)), (x1 - x0 - .02, .075, .035))
            if stroh: k.rod(S['g'], (x0 - .05, h + o + .03, 0), (x1 + .05, h + o + .03, 0), .06, 6)
            else: k.beam(S['g'], (x0, h + o + .02, 0), (x1, h + o + .02, 0), .09, .1, 0)
            for s_, x in ((1, x1), (-1, x0)):
                if abs(x) < A - .01 and (x > 0) != (s_ > 0): continue
                for a, b in zip(Ts, Ts[1:]):                                 # Giebelfeld
                    if b * B > d / 2 + .06 and not a * B < d / 2 - .02: break
                    X = x - s_ * (gt * .55 if abs(x) > A - .01 else .05); c = (feld if .5 < b < .95 else S['c']) if stroh else (feld if a > .15 else S['n'] or GOL); E.ori(k, ([(X, Y(a) + o - .01, -B * a), (X, Y(a) + o - .01, B * a)] if a else [(X, h + o, 0)]) + [(X, Y(b) + o - .01, B * b), (X, Y(b) + o - .01, -B * b)], c, (s_, 0, 0))
                if stroh: [k.rod(S['g'], (x - s_ * .02, Y(a) + o, e * B * a), (x - s_ * .02, Y(b) + o + .02, e * B * b), .035, 4) for e in (1, -1) for a, b in ((0, .34), (.34, .68), (.68, 1.))]
                else:
                    for e in (1, -1):
                        for a, b in ((0, .3), (.3, .62), (.62, 1.)): k.beam(S['g'], (x, Y(a) + o + .02, e * B * a), (x, Y(b) + o + .03, e * B * b), .06, .1, 0)
                        zier and E.zwei(k, [(x, Y(1) + o - .03, e * (B - .05)), (x, Y(1) + o - .02, e * (B + .07)), (x, Y(1) + o + .1, e * (B + .15)), (x, Y(1) + o + .25, e * (B + .12)), (x, Y(1) + o + .14, e * (B + .04)), (x, Y(1) + o + .07, e * (B - .04))], S['n'])
                    zier and E.zwei(k, [(x - s_ * .12, h + o + .03, 0), (x + s_ * .03, h + o + .03, 0), (x + s_ * .15, h + o + .17, 0), (x + s_ * .13, h + o + .36, 0), (x + s_ * .22, h + o + .47, 0), (x + s_ * .05, h + o + .36, 0), (x + s_ * .04, h + o + .18, 0)], S['n'])
def feld54(k, a, x, y, w, h):
    """Wandfeld aus Teak: p stehende Bretter, f Stabfenster (F erleuchtet), d Tür mit Tuch in Spielerfarbe, t geschnitzte Flügeltür, m Palmmatte, k Klappladen, o offen, w leer"""
    if a == 'p': n = max(2, round(w / .15)); [qd(k, mix(TEK, TEK2, k.R()), (x - w / 2 + w * (i + .5) / n, y, .012), (w / n - .012, h)) for i in range(n)]
    elif a in 'fF': qd(k, TEK2, (x, y, .012), (w, h * .34)); qd(k, E.GL if a == 'F' else DUN, (x, y + h * .38, .012), (w * .84, h * .46), 'g' if a == 'F' else 'v'); [pl(k, TEK3, (x, y + h * v, 0), (w * .94, .04, .045)) for v in (.34, .84)]; [k.rod(TEK3, (x - w * .42 + w * .84 * (i + .5) / 4, y + h * .38, .025), (x - w * .42 + w * .84 * (i + .5) / 4, y + h * .84, .025), .016, 4) for i in range(4)]
    elif a in 'do': qd(k, DUN, (x, y, .012), (w * .86, h)); a == 'd' and E.zwei(k, [(x - w * .43, y + h * .42, .06), (x, y + h * .52, .06), (x + w * .43, y + h * .42, .06), (x + w * .43, y + h, .03), (x - w * .43, y + h, .03)], T)
    elif a == 't': [qd(k, TEK if e > 0 else TEK2, (x + e * w * .22, y, .014), (w * .42, h)) for e in (1, -1)]; [qd(k, GOL, (x + e * w * .22, y + h * v, .02), (w * .24, h * .2)) for e in (1, -1) for v in (.12, .42, .72)]
    elif a == 'm': n, m = max(2, round(w / .2)), max(2, round(h / .2)); [qd(k, 0xcdb27a if (i + j) % 2 else 0xb0925a, (x - w / 2 + w * (i + .5) / n, y + h * j / m, .01), (w / n, h / m)) for i in range(n) for j in range(m)]
    elif a == 'k': qd(k, DUN, (x, y + h * .36, .012), (w * .7, h * .5)); qd(k, TEK2, (x, y, .01), (w, h * .32)); E.zwei(k, [(x - w * .36, y + h * .55, .2), (x + w * .36, y + h * .55, .2), (x + w * .36, y + h * .88, .02), (x - w * .36, y + h * .88, .02)], 0xb0925a); k.rod(TEK3, (x + w * .3, y + h * .36, .02), (x + w * .3, y + h * .56, .19), .01, 3)
def bau54(k, p, w, d, h, vorn='pdp', seite='fp', hinten='pfp', c=TEK, ry=0, pf=TEKD):
    """Holzhaus: Kern, kantige Ständer, Riegel, Felder"""
    with k.at(p, ry):
        bx(k, c, (0, 0, 0), (w, h, d))
        for q, code in ((0, vorn), (1, seite), (2, hinten), (3, seite)):
            if not code: continue
            W, D = (w, d) if q % 2 == 0 else (d, w); m = len(code); u = W / m
            with k.at((0, 0, 0), q * PI / 2), k.at((0, 0, D / 2)): pl(k, pf, (0, h - .08, 0), (W + .05, .08, .05)); pl(k, pf, (0, 0, 0), (W + .05, .05, .05)); [pl(k, pf, (-W / 2 + u * i, .05, 0), (.065, h - .13, .045)) for i in range(m + 1)]; [feld54(k, a, -W / 2 + u * (i + .5), .05, u - .07, h - .14) for i, a in enumerate(code)]
def stelzen(k, p, w, d, hw=.55, rh=.8, hoch=.6, vorn='pdp', seite='kp', hinten='pkp', ry=0, S=STRO, laube=.36, stufen=0, treppe=1, over=.2, unten=None, quer=False, zier=True, n=5):
    """Pfahlhaus: hohe Pfosten, Diele mit Vorplatz, Teakwände, geschweiftes Dach mit dem Giebel nach vorn (quer = Traufe vorn), breite Treppe"""
    with k.at(p, ry):
        D = d + laube; z0 = laube / 2; nx, nz = max(2, round(w / .7) + 1), max(2, round(D / .7) + 1); [(bx(k, SST2, (-w / 2 + w * i / (nx - 1), 0, z0 - D / 2 + D * j / (nz - 1)), (.14, .05, .14)), k.rod(TEKD, (-w / 2 + w * i / (nx - 1), 0, z0 - D / 2 + D * j / (nz - 1)), (-w / 2 + w * i / (nx - 1), hoch, z0 - D / 2 + D * j / (nz - 1)), .05, 6)) for i in range(nx) for j in range(nz) if i in (0, nx - 1) or j in (0, nz - 1)]
        bx(k, TEKD, (0, hoch - .07, z0), (w + .12, .07, D + .12)); m = max(4, round(w / .2)); [bx(k, mix(TEK2, TEK3, k.R()), (-w / 2 + w * (i + .5) / m, hoch, z0), (w / m * .94, .035, D + .16)) for i in range(m)]; bau54(k, (0, hoch + .03, 0), w - .06, d, hw, vorn, seite, hinten)
        zz = d / 2 + laube - .05; [k.rod(TEK, (e * (w / 2 - .06), hoch, zz), (e * (w / 2 - .06), hoch + hw + .04, zz), .035, 5) for e in (1, -1)]; [k.beam(TEK2, (e * (w / 2 - .03), hoch + .2, d / 2), (e * (w / 2 - .03), hoch + .2, zz), .035, .035, 0) for e in (1, -1)]; [k.beam(TEK2, (e * (w / 2 - .03), hoch + .2, zz), (e * .24, hoch + .2, zz), .035, .035, 0) for e in (1, -1)]
        kdach(k, (0, hoch + hw + .03, z0), w, D, rh, over, 0, S, n, stufen, zier=zier) if quer else kdach(k, (0, hoch + hw + .03, z0), D, w, rh, over, PI / 2, S, n, stufen, zier=zier)
        if treppe:
            q = max(3, round(hoch / .13)); [bx(k, TEK2 if i % 2 else TEK3, (0, hoch * (i + 1) / (q + 1) - .03, d / 2 + laube + .06 + .1 * (q - i)), (.42, .035, .12)) for i in range(q)]; [k.beam(TEKD, (e * .22, 0, d / 2 + laube + .16 + .1 * q), (e * .22, hoch, d / 2 + laube + .06), .04, .09, 0) for e in (1, -1)]
def halle54(k, p, w, d, h, rh, S=TON, stufen=1, over=.3, nx=5, vorn='ptp', seite='fp', hinten='pfp', in_=.28, ry=0, sockel_=None, n=5):
    """Offene Pfeilerhalle mit Holzkern und großem Stufendach, First quer"""
    with k.at(p, ry):
        X = [-w / 2 + w * i / (nx - 1) for i in range(nx)]
        for x in X:
            for z in (d / 2, -d / 2): lat(k, [(.075, 0), (.06, .06), (.052, h * .8), (.085, h)], [GOL, 0x8f3428, GOL], 6, (x, 0, z), cap=False)
        bau54(k, (0, 0, -.04), w - 2 * in_, d - 2 * in_, h, vorn, seite, hinten); bx(k, TEKD, (0, h - .02, 0), (w + .12, .1, d + .12)); [bx(k, T, (0, h - .1, e * (d / 2 + .02)), (w + .08, .1, .035)) for e in (1, -1)]; kdach(k, (0, h + .08, 0), w, d, rh, over, 0, S, n, stufen)
# ====================================================================== Schirme, Fahnen, Leute, Garten
def schirm(k, p, h=1.4, r=.34, stufen=2, neig=0., ry=0, c=T):
    """Ehrenschirm mit vergoldetem Stiel, ein bis drei Stufen, Fransen"""
    with k.at(p, ry, 1, neig):
        k.rod(GOL, (0, 0, 0), (0, h + .16 * stufen, 0), .018, 5)
        for i in range(stufen): q = r * (1 - .27 * i); y = h - .04 + .17 * i; lat(k, [(q * .99, y - .06), (q, y), (q * .62, y + .1), (.02, y + .17)], [GOL2, c, c], 10, cap=False); k.add([(math.sin(a) * q * .97, y - .005, math.cos(a) * q * .97) for a in [j / 10 * TAU for j in range(10)]], [tuple(range(10))[::-1]], tint(TEK, .8))
        k.cone(GOL, (0, h + .13 + .17 * (stufen - 1), 0), .035, .14, 6)
def hochfahne(k, p, h=2., w=.26, l=1.1, ry=0, r=1):
    """Hochfahne der Heere am Bayon: schmales, langes Tuch am Querarm, unten zwei Zungen, goldene Borten"""
    if p[0] > 1.2: r = -1
    with k.at(p, ry):
        k.rod(TEKD, (0, 0, 0), (0, h, 0), .025, 5, .8); knospe(k, (0, h - .01, 0), .035, .14, GOL); y1 = h - .1; k.rod(GOL, (-r * .03, y1, 0), (r * (w + .06), y1, 0), .014, 4); f = lambda u, v, o=0.: (r * (.035 + w * u), y1 - .015 - l * v, .035 * math.sin(v * 5) + o); V = [0, .3, .6, .82]
        [E.zwei(k, [f(0, a), f(0, b), f(1, b), f(1, a)], T) for a, b in zip(V, V[1:])]; [E.zwei(k, [f(a, .82), f((a + b) / 2, 1.05), f(b, .82)], T) for a, b in ((0, .5), (.5, 1))]
        for e in (1, -1): [E.ori(k, [f(a, v, e * .012), f(a, v + .05, e * .012), f(b, v + .05, e * .012), f(b, v, e * .012)], GOL2, (0, 0, e)) for a, b, v in ((0, 1, .06), (0, 1, .72))]; m = f(.5, .42, e * .014); E.ori(k, [(m[0], m[1] + .11, m[2] - .004 * e), (m[0] + .06, m[1], m[2]), (m[0], m[1] - .11, m[2] + .004 * e), (m[0] - .06, m[1], m[2])], GOL2, (0, 0, e))
def mann(k, p, ry=0, c=T, haut=None, s=1., art=0):
    """Zierfigur im gewickelten Hüfttuch: art 0 bloßer Oberkörper mit Schärpe, 1 Frau mit Brusttuch und Dutt, 2 Weste"""
    haut = haut or k.pick([HA54, HB54, 0x7c4c30, 0xb57f55])
    with k.at(p, ry, s):
        lat(k, [(.075, 0), (.09, .14), (.068, .2)], c, 6, cap=False); lat(k, [(.066, .2), (.082, .31), (.045, .35)], c if art == 1 else 0x3f5a52 if art == 2 else haut, 6); k.ball(haut, (0, .41, 0), .055, 0); k.ball(0x1f1614, (0, .435, -.012), (.056, .042, .054), 0); k.ball(0x1f1614, (0, .485, -.02), .026, 0); art or k.beam(c if c is T else GOL2, (-.07, .33, .062), (.06, .2, .08), .03, .012, 0, mt(c) if c is T else 'v')
def palme(k, p, h=2.2, s=1.):
    """Zuckerpalme: dunkler Stamm, kugelige Krone aus steifen Fächerblättern"""
    with k.at(p, k.R(0, 6)):
        b = k.R(-.03, .03); lat(k, [(.075 * s, 0), (.05 * s, h * .3), (.055 * s, h * .8), (.045 * s, h)], [0x5f5148, 0x6d5e52, 0x5f5148], 6, rz=b, cap=False); y = h; k.ball(0x6b5a3a, (0, y, 0), .1 * s, 0)
        for i in range(11):
            a = i * 2.4; el = (.95, .45, -.05, -.45)[i % 4]; r = .46 * s; d = V3((math.sin(a) * math.cos(el), math.sin(el), math.cos(a) * math.cos(el))); q = V3((math.cos(a), 0, -math.sin(a))); u = q.cross(d); o = V3((0, y + .03, 0)); m = o + d * r * .45; c = mix(0x4f7f38, 0x86a84c, k.R()); L = [m + (d * math.cos(t) + q * math.sin(t)) * r * (.62 if j % 2 else .5) + u * -.02 * abs(j - 2) for j, t in enumerate((-1.25, -.6, 0, .6, 1.25))]
            k.rod(0x7f9a44, tuple(o), tuple(m), .014 * s, 3); [E.zwei(k, [tuple(m), tuple(L[j]), tuple(L[j + 1])], tint(c, 1 - .06 * (j % 2))) for j in range(4)]
        [k.ball(0x3a2a26, (math.sin(a) * .11 * s, y - .06, math.cos(a) * .11 * s), .042 * s, 0) for a in (.4, 1.9, 3.5, 5.)]
def seerose(k, p, s=1., bluete=False):
    """Lotusblatt mit Kerbe, auf Wunsch rosa Knospe"""
    x, y, z = p; a0 = k.R(0, 6); n = 7; c = mix(0x4d8a48, 0x7fb05a, k.R()); k.add([(x, y, z)] + [(x + math.sin(a0 + .25 + i / n * 5.8) * .11 * s, y + .004, z + math.cos(a0 + .25 + i / n * 5.8) * .11 * s) for i in range(n + 1)], [(0, i + 1, i + 2) for i in range(n)], c, jit=.03); bluete and (k.rod(0x6f9a48, (x, y - .02, z), (x, y + .07 * s, z), .01, 3), lat(k, [(.012, .06), (.045, .1), (.035, .15), (0, .2)], [0xe8789e, 0xf4a4bc, 0xfad0dc], 6, (x, y, z), s=s))
def becken(k, p, w, d, y=.12, rand=.12, n=5, C=(SST3, LTR), stufe=True):
    """Wasserbecken mit doppeltem Stufenrand"""
    with k.at(p):
        bx(k, WA, (0, 0, 0), (w, y - .02, d)); qz(k, WA2, (0, y - .015, 0), (w * .74, d * .66))
        for r, h, c, o in ((rand, y + .06, C[0], 0), (rand, y + .0, C[1], rand)) if stufe else ((rand, y + .05, C[0], 0),): [bx(k, c, (0, 0, e * (d / 2 + o + r / 2)), (w + 2 * o + 2 * r, h, r)) for e in (1, -1)]; [bx(k, c, (e * (w / 2 + o + r / 2), 0, 0), (r, h, d + 2 * o)) for e in (1, -1)]
        for i in range(n): a = i * 2.4 + .5; q = .3 + .13 * (i % 2); seerose(k, (math.sin(a) * w * q, y - .01 + .002 * i, math.cos(a) * d * q), 1., i % 2 == 0)
def reis54(k, p, w, d, ry=0, reif=False):
    """Reisfeld zwischen Dämmen"""
    with k.at(p, ry):
        bx(k, 0x7a5c3c, (0, 0, 0), (w, .07, d)); qz(k, 0x74a8a0, (0, .073, 0), (w - .12, d - .12)); [bx(k, GRN, (0, .02, e * (d / 2 - .035)), (w, .08, .07)) for e in (1, -1)]; [bx(k, GRN, (e * (w / 2 - .035), .02, 0), (.07, .08, d)) for e in (1, -1)]; n, m = max(3, round(w / .2)), max(2, round(d / .21))
        for i in range(n):
            for j in range(m): k.cone(mix(0xd0b048, 0xb0b850, k.R()) if reif else mix(0x7fae3a, 0xa8c850, k.R()), (-w / 2 + .13 + (w - .26) * i / (n - 1), .07, -d / 2 + .13 + (d - .26) * j / (m - 1)), .04, k.R(.13, .19), 3, ph=k.R(0, 3))
def speicher(k, p, s=1., ry=0, c=None):
    """Reisspeicher: geflochtene Tonne auf Pfählen mit Strohhut"""
    with k.at(p, ry, s): [k.rod(TEKD, (x * .26, 0, z * .26), (x * .26, .34, z * .26), .045, 5) for x in (1, -1) for z in (1, -1)]; bx(k, TEK2, (0, .32, 0), (.78, .06, .78)); lat(k, [(.32, .38), (.41, .68), (.38, 1.0)], [0xb0925a, 0xc8ab6c], 10, cap=False); lat(k, [(.415, .66), (.415, .74)], T, 10, cap=False); bx(k, TEK, (0, .62, .4), (.24, .28, .04)); lat(k, [(.56, .94), (.3, 1.22), (.1, 1.42), (0, 1.52)], [STRO['c2'], STRO['c'], STRO['g']], 10); k.add([(math.sin(i / 10 * TAU) * .56, .94, math.cos(i / 10 * TAU) * .56) for i in range(10)], [tuple(range(10))[::-1]], STRO['u'])
def karren54(k, p, ry=0, last_=0xe0c878, ochse=True, s=1.):
    """Ochsenkarren mit hochgeschwungener Deichsel"""
    with k.at(p, ry, s):
        for e in (1, -1): rad(k, (e * .25, .24, 0), .24, 0, 0, TEK, .05, TEK3)
        k.rod(TEKD, (-.28, .24, 0), (.28, .24, 0), .025, 5); bx(k, TEK2, (0, .3, 0), (.36, .04, .7)); [bx(k, TEK, (e * .19, .33, 0), (.03, .15, .7)) for e in (1, -1)]; [k.tube(TEKD, [(e * .1, .32, .3), (e * .07, .34, .8), (0, .44, 1.25), (0, .72, 1.45)], [.025, .025, .025, .012], 5) for e in (1, -1)]; last_ and k.blob(last_, (0, .42, 0), (.17, .13, .32), 1, .08)
        ochse and [bueffel(k, (e * .2, 0, .95), 0, .82, False, c) for e, c in ((1, 0xd8c8a8), (-1, 0xb49a78))]
def schilde(k, p, ry=0, n=3):
    """Schildständer mit langen gewölbten Schilden und Speeren"""
    with k.at(p, ry):
        w = n * .3; [k.beam(TEKD, (e * w / 2, 0, .1), (e * w / 2, .55, -.05), .04, .04, 0) for e in (1, -1)]; k.beam(TEKD, (-w / 2, .5, -.03), (w / 2, .5, -.03), .04, .04, 0)
        for i in range(n): x = -w / 2 + w * (i + .5) / n; c = T if i % 2 == 0 else TEK2; V = [(-.1, 0), (.1, 0), (.12, .28), (.09, .56), (0, .64), (-.09, .56), (-.12, .28)]; O = [(x + a, .02 + b, .1 - .12 * b + .0) for a, b in V]; M_ = (x, .32, .115); [E.ori(k, [M_, O[j], O[(j + 1) % 7]], c, (0, 0, 1)) for j in range(7)]; E.ori(k, O, TEKD, (0, 0, -1)); k.ball(GOL, (x, .32, .115), .035, 0); k.rod(TEK2, (x + .13, 0, .06), (x + .13, .92, -.12), .013, 4); k.cone(0xd0d6db, (x + .13, .9, -.115), .026, .16, 4, (-.2, 0, 0))
def balliste54(k, p, ry=0, s=1., doppelt=True):
    """Ballistenkarren vom Bayon: zwei große Armbrüste übereinander auf Rädern"""
    with k.at(p, ry, s):
        for e in (1, -1): rad(k, (e * .3, .26, -.05), .26, 0, 0, TEK, .06, TEK3)
        k.rod(TEKD, (-.34, .26, -.05), (.34, .26, -.05), .03, 5); bx(k, TEK2, (0, .3, 0), (.42, .06, .9)); [k.beam(TEKD, (e * .17, .34, z), (e * .12, .92, z), .05, .05, 0) for e in (1, -1) for z in (.2, -.25)]; bx(k, T, (0, .37, 0), (.44, .08, .5))
        for y, z in (((.62, 0), (.9, -.06)) if doppelt else ((.7, 0),)):
            k.beam(TEK, (0, y, -.5 + z), (0, y + .03, .55 + z), .07, .07, 0); k.tube(0xc99a4e, [(-.56, y + .02, .18 + z), (-.3, y + .03, .4 + z), (0, y + .03, .48 + z), (.3, y + .03, .4 + z), (.56, y + .02, .18 + z)], [.014, .028, .034, .028, .014], 5); [k.rod(0xf2ede0, (e * .56, y + .02, .18 + z), (0, y + .05, -.22 + z), .007, 3) for e in (1, -1)]; k.rod(TEK3, (0, y + .06, -.2 + z), (0, y + .07, .62 + z), .014, 4); k.cone(IRON, (0, y + .07, .62 + z), .034, .14, 4, (PI / 2, 0, 0))
        bx(k, TEK, (0, .3, -.6), (.05, .05, .5))
def elefant54(k, p, ry=0, s=1., decke=True, sattel=True, c=0x857a74):
    """Arbeitselefant mit Decke in Spielerfarbe, Tragsattel und goldener Stirnborte"""
    with k.at(p, ry, s):
        [lat(k, [(.1, 0), (.082, .1), (.105, .42)], tint(c, .9), 7, (x, 0, z), cap=False) for x in (.17, -.17) for z in (.27, -.28)]; k.blob(c, (0, .63, 0), (.28, .28, .46), 1, .02); k.blob(c, (0, .82, .46), (.18, .2, .18), 1, .02); [k.ball(c, (q * .07, .98, .47), (.085, .06, .1), 0) for q in (1, -1)]; k.tube(c, [(0, .74, .58), (0, .5, .73), (0, .24, .7), (0, .16, .84), (0, .26, .92)], [.085, .06, .045, .035, .024], 6)
        for q in (1, -1): E.zwei(k, [(q * .15, .92, .44), (q * .32, .94, .36), (q * .37, .78, .34), (q * .27, .58, .4), (q * .16, .68, .46)], tint(c, .92)); k.tube(0xf2ead8, [(q * .08, .68, .6), (q * .1, .56, .76), (q * .09, .6, .9)], [.026, .02, .006], 5); k.ball(DUN, (q * .145, .85, .59), .02, 0)
        if decke: P = [(-.31, .46), (-.3, .76), (-.17, .925), (.17, .925), (.3, .76), (.31, .46)]; [E.zwei(k, [(P[i][0], P[i][1], -.27), (P[i][0], P[i][1], .22), (P[i + 1][0], P[i + 1][1], .22), (P[i + 1][0], P[i + 1][1], -.27)], T) for i in range(5)]; [bx(k, GOL, (q * .315, .44, -.025), (.02, .05, .5)) for q in (1, -1)]; lat(k, [(.185, 0), (.19, .05)], GOL, 8, (0, .86, .5), rx=1.1, cap=False)
        if sattel: bx(k, TEKD, (0, .92, -.03), (.36, .05, .44)); [bx(k, TEK2, (q * .18, .97, -.03), (.04, .13, .46)) for q in (1, -1)]
        k.rod(c, (0, .72, -.44), (0, .36, -.5), .02, 4)
def scheibe(k, p, ry=0, s=1.):
    """Schießscheibe: Strohwand mit Lotusringen auf Bambusbock"""
    with k.at(p, ry, s): [k.beam(TEKD, (e * .22, 0, .0), (e * .12, .95, -.06), .04, .04, 0) for e in (1, -1)]; k.beam(TEKD, (0, 0, -.38), (0, .8, -.06), .04, .04, 0); lat(k, [(.3, -.05), (.3, .04)], 0xcbab5c, 12, (0, .6, 0), rx=PI / 2 - .06, cap=0xe0c878); [disc(k, c, (0, .6 + .0, .044 + .006 * i), r, 12 if i < 1 else 8) for i, (r, c) in enumerate(((.24, T), (.15, KRE), (.07, 0xb03428)))]; [k.rod(KRE, (x, .6 + y, .05), (x * 1.2, .63 + y, .3), .01, 3) for x, y in ((.05, .02), (-.09, -.08))]
def krieger(k, p, ry=0):
    """Übungspfahl: Strohmann mit langem Schild und Schärpe in Spielerfarbe"""
    with k.at(p, ry): k.rod(TEKD, (0, 0, 0), (0, .74, 0), .03, 4); lat(k, [(.1, .2), (.14, .34), (.12, .52), (.05, .58)], [0xb89648, T, 0xcbab5c], 7); k.ball(0xd8ba6a, (0, .66, 0), .08, 0); k.rod(TEKD, (-.25, .46, 0), (.25, .46, 0), .02, 4); V = [(-.08, .22), (.08, .22), (.1, .45), (0, .68), (-.1, .45)]; E.zwei(k, [(-.2 + a, b, .06) for a, b in V], TEK2)
def licht54(k, p, h=.8):
    """Steinlaterne: Pfosten mit Feuerschale in Lotusform"""
    x, y, z = p; lat(k, [(.09, 0), (.06, .06), (.045, h * .7), (.13, h * .86), (.14, h * .92)], [SST2, SST, SST, SST3], 7, p, cap=EMBER); k.ball(0xffb04a, (x, y + h * .97, z), (.07, .1, .07), 0, .15, m='g'); k.mark('fire', (x, y + h, z))
def matte(k, p, w, d, ry=0, art=0):
    """Marktmatte mit Ware: 0 Früchte, 1 Fisch, 2 Seide, 3 Töpfe, 4 Gewürze"""
    with k.at(p, ry):
        bx(k, 0xcdb27a, (0, 0, 0), (w, .055, d)); bx(k, T, (0, 0, d / 2 - .04), (w + .01, .06, .05))
        for i in range(4):
            x = (i % 2 - .5) * w * .5; z = (i // 2 - .5) * d * .45
            if art == 0: korb(k, (x, .05, z), .95, (0xd9802e, 0xd2321e, 0x7faa48, 0xe8c23a)[i])
            elif art == 1: [k.blob(mix(0xa8b4bc, 0x7f94a0, k.R()), (x + q * .06, .08, z), (.026, .025, .09), 0, .05) for q in (-1, 0, 1)]
            elif art == 2: [k.rod(c, (x - .1, .09 + .07 * j, z), (x + .1, .09 + .07 * j, z), .042, 6, m=mt(c)) for j, c in enumerate(((T, GOL2), (0x3f7f6a, T), (0xb8485a, KRE), (T, 0x5a5f9a))[i])]
            elif art == 3: krug44(k, (x, .05, z), .8, (0x7a5a3a, 0x9aa88a, 0x6a4a34, 0xb0785a)[i])
            else: lat(k, [(.1, 0), (.12, .05), (.05, .11), (0, .15)], [TEK2, c, c] if (c := (0xe0962a, 0xb8402a, 0xe8d27a, 0x5f7f3a)[i]) else c, 7, (x, .05, z))
# ====================================================================== Haupthallen
def hall_0_54(k):                                                       # Lager: Pfahlhalle des Dorfherrn mit Strohdach, Reisspeicher, Reisfeld, Büffel, Ehrenschirme
    bod(k, 5.85, 5.85, ERD); stelzen(k, (-.1, 0, -1.25), 2.5, 2.1, .72, 1.45, .72, 'pfdfp', 'kpkp', 'kpk', laube=.55, over=.4, stufen=1, n=6); stelzen(k, (-2.1, 0, .85), 1.05, .95, .46, .68, .42, 'pd', 'k', 'p', PI / 2, laube=.22, treppe=0, over=.2, n=4)
    reis54(k, (1.75, 0, 1.6), 1.7, 1.3); bueffel(k, (1.6, .06, 1.35), -.7, 1.0); mann(k, (1.6, .52, 1.35), -.7, T, s=.8); [speicher(k, (2.1, 0, z), s) for z, s in ((-.35, .95), (-1.55, 1.05))]; schirm(k, (.62, 0, 1.25), 1.5, .34, 2); schirm(k, (-.82, 0, 1.25), 1.5, .34, 2); [hochfahne(k, (x, 0, 2.45), 2.05) for x in (-.75, .55)]
    palme(k, (-2.5, 0, -2.0), 2.5); palme(k, (2.55, 0, -2.5), 2.1); banane(k, (-2.35, 0, -.6), .85); feuerstelle(k, (-.95, 0, 1.95)); [krug44(k, (x, 0, z), s) for x, z, s in ((-1.6, .1, 1.0), (-1.65, -.25, .8))]; mann(k, (.3, 0, 1.85), .4, T); mann(k, (-1.35, 0, 1.85), 1.4, 0x7a3f34, art=1); k.mark('spots', (0, 0, 2.2), PI)
def hall_1_54(k):                                                       # Dorf: Teakhalle mit Stufendach aus gelbem Ton auf Lateritterrasse, zwei Lotustürme, Becken, Naga-Geländer
    bod(k, 5.85, 5.85, ERD); terrasse(k, (0, 0, -1.3), 5.0, 2.6, .34, (LTR, LTR2, LTR3, LTRD), (0,), .9); halle54(k, (0, .34, -1.3), 3.0, 1.75, .86, 1.3, TON, 2, .34, 6, 'ptdtp', 'fpf', 'pfpfp')
    for e in (1, -1):
        with k.at((e * 2.05, .34, -1.45)): mauer(k, (0, 0, 0), .78, .72, .78, tap=.02, C=(LTR, LTR2, LTR3, LTRD)); tor54(k, (0, 0, .39), .46, .5, offen=False); fenster_h(k, (0, 0, -.375), (0,), .22, .32, .32); eckig(k, [(.43, .72), (.46, .8), (.4, .84)], [SST3, SST2]); prang(k, (0, .82, 0), .38, 1.4, 4, tuch_=1)
        naga(k, [(e * .62, .34, .02), (e * 2.4, .34, .02)], .85, koepfe=(1, 0)); becken(k, (e * 1.55, 0, 1.45), 1.15, .95, n=5); schirm(k, (e * .72, 0, 1.0), 1.55, .32, 2); hochfahne(k, (e * .72, 0, 2.5), 2.25); loewe(k, (e * .62, 0, .62), .9); palme(k, (e * 2.6, 0, 2.45), 2.0 + .3 * e)
    mann(k, (.35, 0, 1.6), 2.6, T, art=2); mann(k, (-.3, 0, 1.9), .4, 0x9a4a3a); banane(k, (-2.6, 0, .35), .7, False); k.mark('spots', (0, 0, 2.75), PI)
def hall_2_54(k):                                                       # Stadt: Tempelberg von Angkor: Lateritstufe, Sandsteinstufe, fünf Lotustürme, Galerie mit Torbau, Dammweg mit Nagas zwischen zwei Becken
    bod(k, 5.9, 5.9, ERD); pfl(k, (0, 0, 1.75), 1.1, 2.0, SST3, SST, .4); C = (LTR, LTR2, LTR3, LTRD); terrasse(k, (0, 0, -1.0), 5.3, 3.7, .36, C, (0,), .95); y = .36
    for e in (1, -1): galerie(k, (e * 1.5, y, .45), 1.7, .6, .56, 0, .1, False, .42); galerie(k, (e * 2.3, y, -1.25), 2.6, .58, .56, e * PI / 2, .1, True, .5, hinten=False)
    with k.at((0, y, .5)):                                              # Torbau
        mauer(k, (0, 0, 0), 1.2, .95, .95, tap=.02, C=SS); tor54(k, (0, 0, .48), .92, .72); eckig(k, [(.6, .95), (.66, 1.02), (.56, 1.08)], [SST3, SST2]); prang(k, (0, 1.05, 0), .5, 1.15, 3, tuch_=0)
    terrasse(k, (0, y, -1.45), 3.4, 2.55, .56, SS, (), .5); terrasse(k, (0, y + .56, -1.5), 2.3, 1.9, .42, SS, (), .5); Y = y + .98
    for x in (1, -1):
        for z in (.68, -.98): mauer(k, (x * 1.3, y + .56, -1.45 + z), .56, .42, .56, tap=.01, C=SS); prang(k, (x * 1.3, y + .96, -1.45 + z), .33, 1.25, 4, tuch_=1)
    with k.at((0, Y, -1.5)):
        mauer(k, (0, 0, 0), 1.15, .62, 1.15, tap=.02, C=SS)
        for q in range(4):
            with k.at((0, 0, 0), q * PI / 2): tor54(k, (0, 0, .575), .56, .42, tuch_=T if q == 0 else None, offen=q == 0)
        eckig(k, [(.62, .62), (.7, .7), (.6, .76)], [SST3, SST2], 20); prang(k, (0, .74, 0), .58, 2.25, 6, ecken=20, tuch_=1)
    for e in (1, -1):
        naga(k, [(e * .6, 0, .95), (e * .6, 0, 2.55)], 1.05); becken(k, (e * 1.75, 0, 1.95), 1.35, .95, n=6, rand=.13); schirm(k, (e * 1.0, 0, 2.68), 1.5, .3, 3); hochfahne(k, (e * .92, y, .95), 2.3); palme(k, (e * 2.68, 0, 2.65), 1.9); hochfahne(k, (e * 2.62, 0, -2.6), 2.4)
    mann(k, (.22, .06, 1.7), PI, T, art=2); mann(k, (-.2, .06, 2.2), .2, 0x8a3f34, art=1); k.mark('spots', (0, 0, 2.8), PI)
# ====================================================================== Wohnhäuser
def fhome_54_0(k):                                                      # a: Pfahlhaus mit Strohdach, Webrahmen darunter, Krüge
    bod(k, 2.85, 2.85, ERD); stelzen(k, (-.2, 0, -.62), 1.35, 1.15, .52, .88, .55, 'pdp', 'kp', 'pkp', laube=.3, over=.26); palme(k, (1.1, 0, -.95), 1.7, .85); [krug44(k, (x, 0, z), s) for x, z, s in ((-1.15, .55, .9), (-.95, .75, .7))]; schirm(k, (.95, 0, .85), .95, .24, 1); mann(k, (.65, 0, .85), .3, T, s=.9); hochfahne(k, (-1.15, 0, 1.1), 1.35, .18, .7)
def fhome_54_0_b(k):                                                    # b: niedriges Bauernhaus mit Mattenwänden quer, Speicher, Reisbeet
    bod(k, 2.85, 2.85, ERD); stelzen(k, (-.25, 0, -.8), 1.75, .75, .5, .78, .3, 'mdm', 'm', 'mkm', laube=.25, over=.24, quer=True, treppe=0); bx(k, TEK2, (-.25, .1, .02), (.5, .05, .16)); speicher(k, (.98, 0, .0), .72); reis54(k, (-.35, 0, .8), 1.45, .75, reif=True); mann(k, (.7, 0, .95), -1.2, T, s=.9, art=1); hochfahne(k, (1.2, 0, 1.15), 1.3, .18, .7)
def fhome_54_0_c(k):                                                    # c: Fischerhaus am Tonle Sap: hohe Pfähle im Wasser, Einbaum, Reuse, Fische am Gestell
    bod(k, 2.85, 2.85, ERD); becken(k, (.25, 0, .35), 1.9, 1.5, .1, .1, 3, (GRN, GRN), False); stelzen(k, (.25, 0, -.6), 1.25, .85, .48, .74, .78, 'dp', 'kp', 'pk', laube=.3, over=.22, treppe=0); ladder(k, (-.75, 0, -.4), (-.42, .8, -.4), .26)
    with k.at((.5, .1, .8), 1.25): lat(k, [(.02, -.5), (.1, -.3), (.12, 0), (.1, .3), (.02, .5)], TEK, 6, (0, .06, 0), rx=PI / 2, cap=False); bx(k, TEKD, (0, .1, 0), (.12, .075, .6)); k.rod(TEK3, (.05, .16, -.3), (.2, .3, .35), .012, 3)
    [k.rod(TEKD, (-1.15, 0, z), (-1.15, .8, z), .024, 4) for z in (.1, .85)]; k.rod(TEK2, (-1.15, .74, .05), (-1.15, .74, .9), .018, 4); [k.blob(mix(0xb8b09a, 0x8f9aa0, k.R()), (-1.15, .64, .18 + i * .12), (.018, .08, .035), 0, .05) for i in range(6)]; hochfahne(k, (-1.15, 0, 1.2), 1.3, .18, .7); palme(k, (-1.15, 0, -1.15), 1.5, .8)
def fhome_54_1(k):                                                      # a: Teakhaus mit gelbem Ziegeldach und Nagagiebel auf Pfählen
    bod(k, 2.9, 2.9, ERD); stelzen(k, (-.1, 0, -.65), 1.6, 1.25, .58, .95, .55, 'pFdFp', 'fpf', 'pfp', S=TON, laube=.35, over=.24, stufen=1); schirm(k, (-1.05, 0, .75), 1.1, .27, 2); [krug44(k, (x, 0, z), s) for x, z, s in ((1.05, .6, .95), (1.15, .3, .75))]; beet(k, (.85, 0, 1.05), .75, .4, 3, 0, (0x7fae4a, 0xc8402e, 0x5f9440), LTR); hochfahne(k, (-1.2, 0, 1.15), 1.5, .2, .8)
def fhome_54_1_b(k):                                                    # b: Töpferhaus: Traufe vorn, Kuppelofen aus Laterit, dunkel glasierte Krüge in Tierform
    bod(k, 2.9, 2.9, ERD); mauer(k, (-.3, 0, -.8), 2.0, .16, 1.15, tap=.01, reihen=1); bau54(k, (-.3, .16, -.85), 1.75, .8, .6, 'pdF', 'fp', 'pfp'); [k.rod(TEK, (-.3 + x, .16, -.28), (-.3 + x, .78, -.28), .035, 5) for x in (-.88, -.3, .3, .88)]; kdach(k, (-.3, .79, -.72), 1.8, 1.0, .78, .22, 0, TON, 4)
    with k.at((.95, 0, .25)): lat(k, [(.42, 0), (.44, .2), (.34, .46), (.16, .62), (.12, .74)], [LTR2, LTR, LTR3, LTR2], 10, cap=DUN); bx(k, DUN, (0, .03, .4), (.2, .22, .06)); bx(k, LTR3, (0, .25, .4), (.3, .06, .08)); k.ball(EMBER, (0, .11, .43), .06, 0, m='g'); k.mark('fire', (0, .1, .46)); k.mark('smoke', (0, .8, 0))
    [bx(k, TEK2, (-.75, y, .4), (.95, .04, .26)) for y in (.0, .3)]; [bx(k, TEKD, (-.75 + e * .46, 0, .4), (.05, .55, .26)) for e in (1, -1)]; [lat(k, [(.05, 0), (.08, .08), (.05, .15), (.06, .19)], c, 7, (-1.08 + i * .22, y + .04, .4), cap=DUN) for y in (0, .3) for i, c in enumerate((0x4f3a2c, 0x9aa88a, 0x5f4632, 0xa8b49a))]; [krug44(k, (-1.05 + i * .32, 0, 1.0), .8) for i in range(3)]; hochfahne(k, (1.2, 0, 1.15), 1.45, .2, .8)
def fhome_54_1_c(k):                                                    # c: Seidenhaus: Doppelhaus auf Pfählen, Webstuhl im Schatten, Tücher auf der Leine
    bod(k, 2.9, 2.9, ERD); stelzen(k, (-.62, 0, -.7), 1.05, 1.05, .52, .74, .55, 'pdp', 'fp', 'pfp', S=TON, laube=.28, over=.2, n=4); stelzen(k, (.68, 0, -.85), .95, .85, .46, .62, .5, 'pk', 'kp', 'pk', S=TON, laube=.2, over=.18, treppe=0, n=4)
    [k.beam(TEK, (.68 + e * .26, 0, .35), (.68 + e * .26, .46, .35), .04, .04, 0) for e in (1, -1)]; [k.rod(TEK3, (.38, y, z), (.98, y, z), .025, 4) for y, z in ((.44, .35), (.26, .75))]; E.zwei(k, [(.48, .44, .35), (.88, .44, .35), (.88, .27, .75), (.48, .27, .75)], T); mann(k, (.68, 0, .95), PI, 0x3f7f6a, s=.8, art=1); [k.rod(TEKD, (x, 0, 1.15), (x, .9, 1.15), .022, 4) for x in (-1.2, -.1)]; k.rod(TEK2, (-1.25, .87, 1.15), (-.05, .87, 1.15), .016, 4); [E.zwei(k, [(-1.14 + i * .25, .3 + .06 * (i % 2), 1.19), (-.92 + i * .25, .3 + .06 * (i % 2), 1.19), (-.92 + i * .25, .87, 1.155), (-1.14 + i * .25, .87, 1.155)], c) for i, c in enumerate((T, GOL2, T, 0xb8485a))]
def fhome_54_2(k):                                                      # a: Amtshaus: Teakhalle auf Lateritsockel mit Bleidach, Becken, Ehrenschirme
    bod(k, 2.95, 2.95, ERD); terrasse(k, (0, 0, -.72), 2.6, 1.42, .24, (LTR, LTR2, LTR3, LTRD), (0,), .6); halle54(k, (0, .24, -.75), 1.95, 1.0, .66, .92, BLEI, 1, .24, 5, 'ptdtp', 'f', 'pfp', .2, n=4); becken(k, (.75, 0, .68), .62, .5, .1, .08, 3); [naga(k, [(e * .4, .24, -.04), (e * 1.24, .24, -.04)], .65, koepfe=(1, 0)) for e in (1, -1)]; schirm(k, (-.45, 0, .55), 1.15, .25, 3); hochfahne(k, (-1.15, 0, 1.05), 1.75, .22, .95); palme(k, (1.2, 0, 1.15), 1.35, .8); mann(k, (-.05, 0, .95), .3, T, art=2, s=.9)
def fhome_54_2_b(k):                                                    # b: Kaufmannshaus: zwei Geschosse, unten Laterit mit Laden, oben Teak mit Umgang
    bod(k, 2.95, 2.95, ERD); mauer(k, (0, 0, -.6), 2.1, .66, 1.35, tap=.015); [(qd(k, DUN, (x, .02, .084), (w, .5)), pl(k, SST3, (x, .52, .075), (w + .14, .08, .06))) for x, w in ((-.55, .7), (.55, .7))]; [E.zwei(k, [(x - .35, .34, .4), (x + .35, .34, .4), (x + .35, .54, .1), (x - .35, .54, .1)], T) for x in (-.55, .55)]
    with k.at((0, 0, -1.28), PI): [baluster(k, x, .2, .34, .28, 4) for x in (-.55, .55)]
    bx(k, TEKD, (0, .66, -.55), (2.3, .06, 1.62)); [gel44(k, a, b, .22, .72, .17, 0, TEK3) for a, b in ((-1.12, 1.12),)]; bau54(k, (0, .72, -.68), 1.8, 1.05, .56, 'pFdFp', 'fpf', 'pfpfp'); [k.rod(TEK, (x, .72, .2), (x, 1.28, .2), .032, 5) for x in (-1.08, -.36, .36, 1.08)]; kdach(k, (0, 1.28, -.55), 2.0, 1.4, .92, .2, 0, TON, 5, 1, .16)
    matte(k, (-.6, 0, .78), .7, .5, 0, 2); matte(k, (.45, 0, .8), .7, .5, 0, 3); mann(k, (-.08, 0, .72), .2, T, art=1, s=.9); schirm(k, (1.1, 0, .85), 1.1, .27, 1); hochfahne(k, (-1.22, 0, 1.15), 1.7, .22, .95)
def fhome_54_2_c(k):                                                    # c: Gelehrtenhof: Winkelbau mit Steinpfeilern, Becken, kleiner Lotusturm als Hausschrein
    bod(k, 2.95, 2.95, ERD); terrasse(k, (-.2, 0, -.85), 2.3, 1.1, .2, SS, (0,), .5); bau54(k, (-.2, .2, -.9), 1.95, .8, .62, 'pFtF', 'fp', 'pfpf'); [bx(k, SST2, (-.2 + x, .2, -.38), (.08, .6, .08)) for x in (-.95, -.32, .32, .95)]; kdach(k, (-.2, .82, -.8), 2.0, .98, .8, .22, 0, BLEI, 4, 1, .14)
    stelzen(k, (.98, 0, .3), .95, .62, .46, .5, .2, 'pdp', 'p', 'fp', -PI / 2, TON, .14, treppe=0, over=.14, quer=True, n=3); becken(k, (-.35, 0, .55), .8, .5, .1, .08, 4)
    with k.at((-1.12, 0, .45)): mauer(k, (0, 0, 0), .4, .3, .4, tap=.01, reihen=2, C=SS); prang(k, (0, .3, 0), .19, .66, 3, tuch_=1, antefix=False)
    schirm(k, (.38, 0, 1.12), 1.05, .24, 2); hochfahne(k, (-1.2, 0, 1.15), 1.65, .22, .95)
# ====================================================================== Volksbau: Baray
def uniq_54(k):                                                         # Baray: Wasserbecken mit Grasdämmen und Sandsteinstufen, Tempelinsel mit Lotusturm, Dammweg nach vorn
    bod(k, 4.45, 4.45, ERD, 22); H, W, y = .34, 1.74, .15; bx(k, WA, (0, .02, 0), (2 * W + .02, y - .02, 2 * W + .02)); [qz(k, WA2, (x, y + .004, z), (w, d)) for x, z, w, d in ((-1.13, .25, .9, 2.5), (1.13, .25, .9, 2.5), (0, -1.2, 1.2, .8))]; [qz(k, 0xa8d4d8, (k.R(.75, 1.5) * e, y + .007, k.R(-1.4, 1.5)), (k.R(.2, .4), .025)) for e in (1, -1) for _ in range(6)]
    for q in range(4):                                                  # Dämme: außen Gras, innen zwei Stufen
        with k.at((0, 0, 0), q * PI / 2):
            a, b = 2.2, 1.94; V = [(-a, .0, a), (a, .0, a), (b, H, b), (-b, H, b)]; k.add(V, [(0, 1, 2, 3)], GRN, jit=.05); f = lambda r, u, v, c: k.add([(-r, u, r), (r, u, r), (r - v, u, r - v), (-(r - v), u, r - v)], [(0, 1, 2, 3)], c, jit=.03); f(b, H, .06, GRN2); r = b - .06
            for i in range(2):
                h1 = H + .03 - .1 * i; n = 9; o = .075; R = r - i * o
                for j in range(n): u0, u1 = -1 + 2 * j / n, -1 + 2 * (j + 1) / n; c = mix(SST3, SST, k.R()); E.ori(k, [(u0 * R, h1, R), (u1 * R, h1, R), (u1 * (R - o), h1, R - o), (u0 * (R - o), h1, R - o)], c, (0, 1, 0)); E.ori(k, [(u0 * (R - o), h1, R - o), (u1 * (R - o), h1, R - o), (u1 * (R - o), h1 - .1 if i == 0 else y - .02, R - o), (u0 * (R - o), h1 - .1 if i == 0 else y - .02, R - o)], tint(c, .82), (0, 0, -1))
            E.ori(k, [(-r, H + .03, r), (r, H + .03, r), (r, H - .02, r), (-r, H - .02, r)], SST2, (0, 0, 1)); q and [tuft(k, (x, .16, 2.09), .8) for x in (-1.3, .2, 1.4)]
    bx(k, SST3, (0, 0, 1.3), (.56, H + .03, 1.55)); [bx(k, mix(SST, SST3, k.R()), (0, H + .03, .62 + i * .2), (.5, .02, .185)) for i in range(8)]; stufen54(k, (0, 0, 2.06), .5, 3, .07, .12, 0); [naga(k, [(e * .25, H + .03, .62), (e * .25, H + .03, 2.0)], .72, pf=.34) for e in (1, -1)]
    with k.at((0, 0, -.05)):                                            # Insel
        mauer(k, (0, 0, 0), 1.3, .3, 1.3, tap=.03, reihen=2, C=(LTR, LTR2, LTR3, LTRD), deck=SST3); terrasse(k, (0, .34, 0), .98, .98, .2, SS); mauer(k, (0, .54, 0), .66, .5, .66, tap=.015, C=SS); stufen54(k, (0, .34, .47), .3, 2, .06, .1)
        for q in range(4):
            with k.at((0, .54, 0), q * PI / 2): tor54(k, (0, 0, .33), .38, .34, tuch_=T if q == 0 else None, offen=q == 0)
        eckig(k, [(.36, 1.04), (.41, 1.1), (.35, 1.15)], [SST3, SST2]); prang(k, (0, 1.13, 0), .34, 1.5, 5, tuch_=1); [k.cone(SST3, (x * .43, .54, z * .43), .05, .2, 4) for x in (1, -1) for z in (1, -1)]
    [schirm(k, (e * .5, .34, .42), 1.0, .24, 3) for e in (1, -1)]; [hochfahne(k, (x, H, z), 1.55, .22, .85) for x, z in ((1.88, 1.88), (-1.88, 1.88), (1.88, -1.88), (-1.88, -1.88))]
    for i in range(16): e = 1 if i % 2 else -1; seerose(k, (e * k.R(.85, 1.55), y + .012 + .0015 * i, k.R(.45, 1.5) if i < 12 else k.R(-1.5, -1.1)), 1.15, i % 3 == 0)
    with k.at((-1.15, y - .03, -.35), .25): lat(k, [(.015, -.42), (.09, -.25), (.11, 0), (.09, .25), (.015, .42)], TEK, 6, (0, .06, 0), rx=PI / 2, cap=False); bx(k, TEKD, (0, .11, 0), (.11, .06, .5)); mann(k, (0, .1, -.12), 0, T, s=.62); k.rod(TEK3, (.05, .22, -.1), (.22, .02, .1), .01, 3)
    mann(k, (.05, H + .05, 1.35), PI, T, art=1, s=.8); [palme(k, (e * 1.9, H - .05, -.6), 1.5, .72) for e in (1, -1)]; k.mark('spots', (0, 0, 2.1), PI)
# ====================================================================== Höfe (3 × 3)
def n54_barracks_0(k):                                                  # Wachhof: offene Pfahlhalle, Schildständer, Übungspfähle
    bod(k, 4.45, 4.45, ERD); sand(k, (.2, 0, .85), 3.2, 2.0); stelzen(k, (-.35, 0, -1.25), 2.4, 1.15, .6, .95, .4, 'pdpdp', 'kp', 'pkpk', laube=.4, over=.26, quer=True, stufen=1); schilde(k, (1.55, 0, -.75), -.3, 3); schilde(k, (-1.7, 0, .55), PI / 2 - .2, 3); [krieger(k, (x, .05, .55), r) for x, r in ((.2, 0), (1.05, -.3))]; mann(k, (.25, .05, 1.25), PI, T); mann(k, (-.75, .05, 1.2), .8, 0x7a3f34, art=2); [hochfahne(k, (e * 1.95, 0, 1.95), 2.0) for e in (1, -1)]; palme(k, (1.9, 0, -1.8), 2.0); k.mark('spots', (0, 0, 2.1), PI)
def n54_barracks_1(k):                                                  # Kaserne: Lateritbau mit Galerie, Eckturm, Hof mit Schilden, Ballistenkarren und Trommel
    bod(k, 4.45, 4.45, ERD); sand(k, (.1, 0, .95), 3.4, 2.0); C = (LTR, LTR2, LTR3, LTRD); terrasse(k, (0, 0, -1.3), 4.0, 1.5, .24, C, (-.55,), .8); mauer(k, (-.5, .24, -1.45), 2.5, .72, .95, tap=.015, C=C); tor54(k, (-.55, .24, -.97), .7, .55, gh=0)
    with k.at((0, .24, -.975)): [baluster(k, x, .22, .34, .34, 4) for x in (-1.4, .3)]
    with k.at((-.5, .24, -1.925), PI): [baluster(k, x, .22, .4, .32, 5) for x in (-.75, 0, .75)]
    bx(k, T, (-.5, .9, -1.45), (2.52, .07, .98)); kdach(k, (-.5, .97, -1.42), 2.5, 1.05, 1.0, .24, 0, TON, 5, 1)
    with k.at((1.4, .24, -1.4)): mauer(k, (0, 0, 0), .95, 1.0, .95, tap=.03, C=C); tor54(k, (0, 0, .465), .5, .52, offen=False); fenster_h(k, (0, 0, -.46), (0,), .35, .34, .36); eckig(k, [(.5, 1.0), (.56, 1.08), (.46, 1.14)], [SST3, SST2]); prang(k, (0, 1.12, 0), .44, 1.35, 4, tuch_=1)
    schilde(k, (-1.85, 0, .55), PI / 2 - .15, 4); balliste54(k, (1.35, .05, .55), -.35, .95); [krieger(k, (x, .05, .8), 0) for x in (-.75, -.05)]; mann(k, (-.35, .05, 1.45), PI, T); mann(k, (.6, .05, 1.5), -2.6, 0x7a3f34, art=2); [hochfahne(k, (e * 1.98, 0, 1.98), 2.2) for e in (1, -1)]; schirm(k, (.35, .24, -.72), 1.25, .27, 2); k.mark('spots', (0, 0, 2.1), PI)
def n54_range_0(k):                                                     # Schießplatz: Strohlaube mit Armbrüsten, Scheiben
    bod(k, 4.45, 4.45, ERD); sand(k, (.35, 0, .5), 2.9, 3.0); [scheibe(k, (x, .05, -1.0), 0) for x in (-.2, .65, 1.5)]
    with k.at((-1.35, 0, .3), PI / 2): [k.rod(TEKD, (x, 0, z), (x, .95, z), .045, 5) for x in (-.85, 0, .85) for z in (-.4, .4)]; bx(k, TEK2, (0, .1, 0), (1.9, .06, .95)); kdach(k, (0, .95, 0), 1.8, .85, .72, .24, 0, STRO, 4); armbruste(k, (-.35, .16, -.2), 0, 3); bx(k, TEK, (.5, .16, -.1), (.6, .28, .3))
    stelzen(k, (-1.3, 0, -1.55), .95, .72, .42, .5, .3, 'pd', 'k', 'pk', laube=.16, treppe=0, over=.16, n=4); mann(k, (.65, .05, 1.35), PI, T); mann(k, (-.1, .05, 1.45), PI, 0x7a3f34, art=2); [hochfahne(k, (e * 1.95, 0, 2.0), 1.95) for e in (1, -1)]; palme(k, (1.95, 0, -1.9), 2.1); k.mark('spots', (0, 0, 2.1), PI)
def n54_range_1(k):                                                     # Armbrusthof: Schießhalle aus Laterit mit Tonnendach, Doppelarmbrust auf Bock, Elefantenscheibe
    bod(k, 4.45, 4.45, ERD); sand(k, (.45, 0, .35), 2.9, 3.3); C = (LTR, LTR2, LTR3, LTRD); [scheibe(k, (x, .05, -1.15), 0, 1.1) for x in (.0, .85, 1.7)]; fenster_h(k, (-1.4, 0, -1.985), (0,), .3, .32, .36); mauer(k, (.75, 0, -1.7), 2.6, .8, .3, tap=.02, C=C, deck=SST3); [k.cone(SST3, (-.42 + i * .39, .85, -1.7), .07, .2, 6) for i in range(7)]
    galerie(k, (-1.45, 0, .05), 2.5, .95, .7, PI / 2, .2, True, .5, dach=.46); [armbruste(k, (-1.32, .2, z), PI / 2, 2) for z in (-.65, .7)]
    with k.at((-1.4, 0, -1.6)): mauer(k, (0, 0, 0), .8, .95, .8, tap=.02, C=C); eckig(k, [(.42, .95), (.48, 1.02), (.4, 1.08)], [SST3, SST2]); prang(k, (0, 1.06, 0), .38, 1.15, 4, tuch_=1)
    balliste54(k, (.4, .05, .8), PI, .85); mann(k, (.4, .05, 1.55), PI, T, art=2); mann(k, (1.25, .05, 1.35), PI, 0x7a3f34); schirm(k, (1.6, .05, .55), 1.3, .28, 2); [hochfahne(k, (e * 1.98, 0, 2.0), 2.15) for e in (1, -1)]; k.mark('spots', (0, 0, 2.1), PI)
def n54_stable_0(k):                                                    # Koppel: Strohdachstall, kleiner Elefant am Pflock
    bod(k, 4.45, 4.45, ERD)
    with k.at((-.5, 0, -1.2)): bx(k, TEKD, (0, 0, -.35), (2.6, .92, .4)); boxen(k, (0, 0, -.12), 4, 2.6, .8, (0x7a4a2c, None, 0xc9b08a, 0x4a3226), TEK2, TEK3); [k.rod(TEKD, (-1.35 + i * .9, 0, .4), (-1.35 + i * .9, .95, .4), .045, 5) for i in range(4)]; kdach(k, (0, .93, .0), 2.7, 1.05, .82, .24, 0, STRO, 5, 1); [bx(k, TEK if i % 2 else TEK2, (-1.1 + i * .44, .08, -.56), (.4, .74, .03)) for i in range(6)]
    elefant54(k, (1.15, 0, .75), -.5, 1.15); zaun44(k, (-2.0, 1.6), (-.7, 1.6), .42); zaun44(k, (-2.0, -.2), (-2.0, 1.6), .42); hayb(k, (-1.3, 0, .6)); trough(k, (-1.25, 0, 1.15)); mann(k, (.3, 0, 1.4), 1.2, T); [hochfahne(k, (e * 1.98, 0, 2.0), 1.9) for e in (1, -1)]; palme(k, (1.9, 0, -1.75), 2.0); k.mark('spots', (0, 0, 2.1), PI)
def n54_stable_1(k):                                                    # Elefantenhof: hohe Halle für zwei Elefanten, Stall mit kleinen Pferden, Tränke
    bod(k, 4.45, 4.45, ERD); C = (LTR, LTR2, LTR3, LTRD)
    with k.at((-.95, 0, -1.2)): mauer(k, (0, 0, -.55), 2.1, 1.1, .3, tap=.01, C=C); fenster_h(k, (0, 0, -.695), (-.6, 0, .6), .45, .34, .36); bx(k, 0xa58a5c, (0, .03, .1), (2.1, .04, 1.3)); [bx(k, SST2, (x, 0, z), (.14, 1.12, .14)) for x in (-1.0, 0, 1.0) for z in (.62, -.3)]; bx(k, TEKD, (0, 1.1, .1), (2.3, .1, 1.7)); bx(k, T, (0, 1.12, .1), (2.33, .06, 1.73)); kdach(k, (0, 1.2, .1), 2.15, 1.5, 1.0, .22, 0, TON, 5, 1); elefant54(k, (-.5, .04, .12), 0, 1.0); elefant54(k, (.5, .04, .06), 0, .95, False, False, 0x968a80)
    with k.at((1.3, 0, -.3), -PI / 2): bx(k, TEKD, (0, 0, -.42), (2.5, .84, .4)); mauer(k, (0, 0, -.6), 2.5, .8, .08, tap=.0, C=C, seiten=(2,)); boxen(k, (0, 0, -.19), 4, 2.5, .72, (0x8a5a34, 0xd2bd98, None, 0x4a3226), TEK2, TEK3); [bx(k, SST2, (-1.2 + i * .8, 0, .28), (.09, .86, .09)) for i in range(4)]; kdach(k, (0, .86, -.05), 2.5, .95, .7, .2, 0, TON, 4)
    becken(k, (-1.15, 0, 1.15), .95, .42, .14, .08, 2); hayb(k, (.05, 0, .95)); mann(k, (-.1, 0, 1.55), .5, T); [hochfahne(k, (e * 1.98, 0, 2.02), 2.1) for e in (1, -1)]; schirm(k, (-2.0, 0, .35), 1.4, .28, 2); k.mark('spots', (0, 0, 2.1), PI)
def n54_market_0(k):                                                    # Mattenmarkt: Frauen unter Schirmen, Waage, Ochsenkarren
    bod(k, 4.45, 4.45, ERD); W_ = [(-1.25, .95, .2, 0), (.05, 1.25, 0, 1), (1.3, .9, -.2, 4), (-1.35, -.15, .35, 3)]
    for i, (x, z, r, a) in enumerate(W_): matte(k, (x, 0, z), .85, .62, r, a); schirm(k, (x + .1, 0, z - .42), 1.12, .42, 1, .05, r); mann(k, (x - .22, 0, z - .42), r, (0x9a4a5a, T, 0x3f7f6a, T)[i], art=1, s=.95)
    with k.at((0, 0, -1.35)): [k.rod(TEKD, (x, 0, z), (x, .95, z), .045, 5) for x in (-1.2, -.4, .4, 1.2) for z in (-.42, .42)]; bx(k, TEK2, (0, .12, 0), (2.6, .06, 1.0)); [ballen(k, (x, .18, -.15), 1., c) for x, c in ((-.8, 0xe9dcc0), (0, 0xd8b878), (.75, 0xe9dcc0))]; [krug44(k, (x, .18, .25), .9) for x in (-.4, .4)]; kdach(k, (0, .95, 0), 2.5, .95, .78, .26, 0, STRO, 5, 1)
    karren54(k, (1.35, 0, -.15), -1.2, ochse=False, s=.9); mann(k, (.55, 0, .35), -.7, 0x7a3f34); [hochfahne(k, (e * 1.98, 0, 2.0), 1.9) for e in (1, -1)]; k.mark('spots', (0, 0, 2.15), PI)
def n54_market_1(k):                                                    # Marktplatz am Torturm: Galerien im Winkel, Schirme, Seide, Töpfe, Ochsenkarren
    bod(k, 4.45, 4.45, ERD); pfl(k, (0, 0, .7), 3.0, 2.6, SST3, LTR3, .42); galerie(k, (-.55, 0, -1.55), 2.7, .8, .68, 0, .2, True, .54, dach=.42); galerie(k, (-1.72, 0, .1), 2.0, .72, .62, PI / 2, .16, True, .5, dach=.36)
    with k.at((1.4, 0, -1.45)): mauer(k, (0, 0, 0), 1.1, 1.05, 1.1, tap=.02, C=SS); tor54(k, (0, 0, .54), .66, .66); fenster_h(k, (0, 0, -.54), (0,), .3, .4, .42, 5); eckig(k, [(.56, 1.05), (.63, 1.13), (.52, 1.2)], [SST3, SST2]); prang(k, (0, 1.17, 0), .5, 1.45, 4, tuch_=1)
    with k.at((1.4, 0, -1.45), PI / 2): tor54(k, (0, 0, .54), .56, .56, offen=False)
    for i, (x, z, r, a) in enumerate(((-.55, .6, .1, 2), (.45, .85, -.1, 0), (-.45, 1.6, 0, 3), (.65, 1.75, 0, 4), (1.6, .35, -.4, 1))): matte(k, (x, .05, z), .78, .55, r, a); schirm(k, (x + .12, .05, z - .4), 1.15, .4, 1, .05, r, T if i % 2 == 0 else GOL2); mann(k, (x - .2, .05, z - .38), r, (T, 0xb8485a, T, 0x3f7f6a, 0x9a6a3a)[i], art=1, s=.95)
    [krug44(k, (-1.75, .16, z), .9) for z in (-.5, .0, .5)]; karren54(k, (1.72, 0, 1.2), .15, ochse=False, s=.8); [hochfahne(k, (e * 1.98, 0, 2.03), 2.15) for e in (1, -1)]; k.mark('spots', (0, 0, 2.15), PI)
def n54_temple_0(k):                                                    # Haus der Heilkunst: kleiner Lotusturm auf Lateritstufe, Kräuterbeete, Kessel
    bod(k, 4.45, 4.45, ERD); C = (LTR, LTR2, LTR3, LTRD); terrasse(k, (0, 0, -.8), 2.6, 2.2, .3, C, (0,), .8); mauer(k, (0, .3, -.9), 1.15, .85, 1.15, tap=.02, C=C)
    for q in range(4):
        with k.at((0, .3, -.9), q * PI / 2): tor54(k, (0, 0, .57), .66, .58, tuch_=T if q == 0 else None, offen=q == 0)
    eckig(k, [(.6, 1.15), (.68, 1.23), (.57, 1.3)], [SST3, SST2], p=(0, 0, -.9)); prang(k, (0, 1.27, -.9), .54, 1.75, 5, tuch_=1); heil(k, (.95, .95, .12), .2); k.rod(TEKD, (.95, .3, .08), (.95, .98, .08), .03, 5)
    [beet(k, (e * 1.45, 0, 1.15), .95, .6, 4, 0, edge=LTR) for e in (1, -1)]; kessel(k, (-1.65, 0, .1), 1.1); [krug44(k, (1.65, 0, z), .9) for z in (-.1, .25)]; mann(k, (-.4, 0, .95), .3, 0xe8dcc0, art=1); mann(k, (.35, 0, 1.45), -2.4, T); [schirm(k, (e * .6, 0, .72), 1.35, .27, 2) for e in (1, -1)]; [hochfahne(k, (e * 1.98, 0, 2.0), 2.0) for e in (1, -1)]; palme(k, (-1.9, 0, -1.85), 2.0); palme(k, (1.9, 0, -1.85), 1.8); k.mark('spots', (0, 0, 2.1), PI)
def n54_temple_1(k):                                                    # Hospitaltempel: drei Lotustürme auf Stufen, Galerien, heilende Becken
    bod(k, 4.45, 4.45, ERD); terrasse(k, (0, 0, -.95), 4.0, 2.1, .28, (LTR, LTR2, LTR3, LTRD), (), .8); terrasse(k, (0, .28, -1.0), 3.0, 1.5, .24, SS, (), .7); stufen54(k, (0, 0, .1), .75, 3, .09, .094); stufen54(k, (0, .28, -.25), .6, 2, .08, .12)
    for x, r, h, w, H in ((0, .5, 1.85, 1.05, .82), (1.05, .33, 1.2, .72, .62), (-1.05, .33, 1.2, .72, .62)):
        with k.at((x, .52, -1.05)):
            mauer(k, (0, 0, 0), w, H, w, tap=.02, C=SS); tor54(k, (0, 0, w / 2 - .005), w * .6, H * .66, offen=x == 0)
            with k.at((0, 0, 0), PI): tor54(k, (0, 0, w / 2 - .005), w * .55, H * .62, offen=False)
            eckig(k, [(w * .52, H), (w * .59, H + .07), (w * .5, H + .13)], [SST3, SST2]); prang(k, (0, H + .11, 0), r, h, 5 if x == 0 else 4, tuch_=1)
    for e in (1, -1): becken(k, (e * 1.3, 0, 1.0), .95, .75, n=4, rand=.1); schirm(k, (e * .58, .28, -.12), 1.2, .26, 3); hochfahne(k, (e * 1.98, 0, 2.0), 2.15); naga(k, [(e * .5, 0, .62), (e * .5, 0, 1.65)], .8)
    k.rod(TEKD, (1.55, .28, -.02), (1.55, .95, -.02), .03, 5); heil(k, (1.55, .98, .02), .2); kessel(k, (-1.95, 0, .38), .8); mann(k, (.05, .04, 1.2), PI, T, art=1); mann(k, (-.15, .04, 1.75), .3, 0xe8dcc0); k.mark('spots', (0, 0, 2.15), PI)
def n54_tower_0(k):                                                     # Wachturm aus Teak auf hohen Pfählen mit Strohdach
    bod(k, 2.85, 2.85, ERD); H = 1.7; [k.rod(TEKD, (x * .62, 0, z * .62), (x * .44, H, z * .44), .06, 6) for x in (1, -1) for z in (1, -1)]
    for q in range(4):
        with k.at((0, 0, 0), q * PI / 2): k.beam(TEK, (-.58, .3, .58), (.48, 1.25, .49), .045, .045, 0); k.beam(TEK2, (-.5, 1.25, .49), (.5, 1.25, .49), .05, .05, 0); [bx(k, TEK2 if i % 2 else TEK, (-.42 + i * .168, H + .06, .52), (.155, .32, .035)) for i in range(6)]; bx(k, T, (0, H + .37, .52), (1.08, .07, .06))
    bx(k, TEK2, (0, H, 0), (1.12, .07, 1.12)); [k.rod(TEKD, (x * .48, H, z * .48), (x * .48, H + .95, z * .48), .04, 5) for x in (1, -1) for z in (1, -1)]; kdach(k, (0, H + .93, 0), 1.05, 1.0, .75, .26, PI / 2, STRO, 5); ladder(k, (0, 0, 1.0), (0, H, .58), .3); mann(k, (.1, H + .07, .15), 0, T, art=2); schilde(k, (-.95, 0, .55), .5, 2); licht54(k, (.95, 0, .85), .8); hochfahne(k, (-1.15, 0, -.9), 2.4)
def n54_tower_1(k):                                                     # Lotusturm als Wehrturm: Lateritschaft, Umgang mit Lotuszinnen, Sandsteinspitze
    bod(k, 2.85, 2.85, ERD); C = (LTR, LTR2, LTR3, LTRD); mauer(k, (0, 0, 0), 1.75, .3, 1.75, tap=.03, C=C, reihen=1, deck=SST3); mauer(k, (0, .33, 0), 1.3, 1.5, 1.3, tap=.09, C=C); bx(k, SST3, (0, 1.83, 0), (1.42, .1, 1.42)); stu(k, (0, 0, .87), .55, 3, .1, .11)
    for q in range(4):
        with k.at((0, 0, 0), q * PI / 2): tor54(k, (0, .35, .635), .6, .58, offen=q == 0, tuch_=T if q == 0 else None); tuch(k, (0, 1.82, .66), .34, .5, 0, T) if q % 2 == 0 else [qd(k, DUN, (0, 1.42, .6), (.1, .3))]; [k.cone(SST3, (-.52 + i * .26, 1.93, .64), .085, .24, 6) for i in range(5)]
    mauer(k, (0, 1.93, 0), .86, .42, .86, tap=.02, C=SS); eckig(k, [(.44, 2.35), (.5, 2.42), (.42, 2.47)], [SST3, SST2]); prang(k, (0, 2.45, 0), .4, 1.45, 5, tuch_=1); [licht54(k, (e * .75, 0, 1.12), .7) for e in (1, -1)]; hochfahne(k, (-1.15, 0, -1.05), 2.4); hochfahne(k, (1.18, 0, -1.05), 2.4)
def n54_arms_0(k):                                                      # Waffenschmiede: offene Esse unter Ziegeldach, Phkak-Äxte und Schilde
    bod(k, 2.85, 2.85, ERD); mauer(k, (0, 0, -.55), 2.3, .14, 1.55, tap=.01, reihen=1, deck=SST3); mauer(k, (0, .19, -1.15), 2.1, .85, .22, tap=.01); fenster_h(k, (0, .19, -1.255), (-.55, .55), .32, .34, .32); [bx(k, SST2, (x, .19, z), (.11, .86, .11)) for x in (-1.0, 1.0) for z in (.12, -.5)]; bx(k, TEKD, (0, 1.03, -.52), (2.2, .08, 1.5)); bx(k, T, (0, 1.045, -.52), (2.23, .05, 1.53)); kdach(k, (0, 1.12, -.52), 2.05, 1.35, .9, .2, 0, TON, 5, 1)
    with k.at((-.5, .19, -.75)): mauer(k, (0, 0, 0), .7, .42, .5, tap=.02); bx(k, EMBER, (0, .4, .02), (.42, .05, .3), m='g'); k.mark('fire', (0, .5, 0)); k.mark('smoke', (0, 1.9, .3)); [k.rod(TEK2, (.5 + e * .09, .02, .0), (.5 + e * .09, .5, .0), .07, 7) for e in (1, -1)]; [k.rod(TEKD, (.5 + e * .09, .5, 0), (.5 + e * .09, .75, 0), .014, 4) for e in (1, -1)]
    anvil(k, (.35, .19, -.2)); mann(k, (.05, .19, -.25), PI / 2, T, s=.95)
    with k.at((.72, .19, -1.03)): bx(k, TEKD, (0, .5, .02), (.7, .05, .05)); [(k.tube(TEK2, [(-.24 + i * .24, .05, .06), (-.24 + i * .24, .42, .06), (-.18 + i * .24, .66, .06)], .015, 4), E.zwei(k, [(-.2 + i * .24, .6, .075), (-.14 + i * .24, .74, .075), (-.05 + i * .24, .66, .075), (-.08 + i * .24, .54, .075)], 0xd0d6db)) for i in range(3)]
    schilde(k, (-.75, 0, .65), .15, 3); bx(k, TEK, (.8, 0, .7), (.55, .32, .36)); [k.rod(IRON, (.62 + i * .12, .34, .58), (.62 + i * .12, .34, .82), .025, 4) for i in range(4)]; lat(k, [(.16, 0), (.18, .28)], TEK, 9, (.2, 0, .6), cap=WA2); hochfahne(k, (-1.2, 0, 1.15), 1.9); schirm(k, (1.2, 0, 1.1), 1.15, .25, 1)
def n54_know_0(k):                                                      # Bibliothek: Sandsteinbau mit doppeltem Steindach, Palmblattbücher, Sternwarte mit Schattenstab und Wasseruhr
    bod(k, 2.85, 2.85, ERD); terrasse(k, (0, 0, -.6), 2.35, 1.5, .3, (LTR, LTR2, LTR3, LTRD), (0,), .55); mauer(k, (0, .3, -.65), 1.85, .62, 1.0, tap=.015, C=SS); tor54(k, (0, .3, -.155), .6, .52)
    with k.at((0, .3, -.155)): [baluster(k, e * .62, .18, .3, .3, 4, licht_=True) for e in (1, -1)]
    with k.at((0, .3, -1.145), PI): [baluster(k, x, .18, .34, .3, 4) for x in (-.55, 0, .55)]
    bx(k, SST3, (0, .92, -.65), (1.95, .07, 1.1)); bx(k, T, (0, .875, -.65), (1.9, .05, 1.05)); tonne(k, (0, .98, -.65), 1.9, 1.08, .34, zacken=False); bx(k, SST, (0, 1.08, -.65), (1.55, .36, .52)); bx(k, SST3, (0, 1.42, -.65), (1.65, .06, .62)); tonne(k, (0, 1.47, -.65), 1.6, .58, .4)
    with k.at((-.8, 0, .72)): lat(k, [(.32, 0), (.3, .1)], SST3, 12); [bx(k, SST2, (math.sin(a) * .25, .1, math.cos(a) * .25), (.03, .02, .06), (0, a, 0)) for a in [i / 8 * TAU for i in range(8)]]; k.cone(GOL, (0, .1, 0), .035, .55, 5)
    bx(k, TEK2, (.72, .26, .72), (.6, .05, .34)); [bx(k, TEKD, (.72 + x * .25, 0, .72 + z * .12), (.05, .26, .05)) for x in (1, -1) for z in (1, -1)]; [(bx(k, 0xe4cf9a, (.55 + i * .2, .31, .72), (.13, .05, .28)), bx(k, T if i % 2 == 0 else 0x8a3f34, (.55 + i * .2, .305, .72), (.14, .06, .05))) for i in range(3)]; mann(k, (.72, 0, 1.08), PI, T, art=2, s=.9); [krug44(k, (.2, 0, .85), .7)]; hochfahne(k, (-1.2, 0, 1.15), 1.85); schirm(k, (1.2, 0, .35), 1.2, .26, 3); palme(k, (1.2, 0, -1.2), 1.6, .8)
def n54_siege_0(k):                                                     # Kriegswerkstatt: Halle, Ballistenkarren, Doppelarmbrust in Arbeit, Holzkran
    bod(k, 4.45, 4.45, ERD); mauer(k, (-.4, 0, -1.3), 3.2, .14, 1.6, tap=.01, reihen=1, deck=SST3); mauer(k, (-.4, .19, -1.95), 3.0, .9, .2, tap=.01); fenster_h(k, (-.4, .19, -2.045), (-.95, 0, .95), .32, .4, .36, 5); [bx(k, SST2, (-.4 + x, .19, z), (.13, 1.0, .13)) for x in (-1.45, -.5, .5, 1.45) for z in (-.6, -1.3)]; bx(k, TEKD, (-.4, 1.17, -1.25), (3.2, .1, 1.6)); bx(k, T, (-.4, 1.19, -1.25), (3.23, .06, 1.63)); kdach(k, (-.4, 1.27, -1.25), 3.0, 1.45, 1.1, .22, 0, TON, 5, 2)
    balliste54(k, (-1.0, .05, .75), .25, 1.25); balliste54(k, (.75, .05, 1.0), -.3, 1.1, True); [k.rod(TEK3, (-1.3, .27 + .1 * j, -1.5 + i * .13), (.1, .27 + .1 * j, -1.5 + i * .13), .05, 6) for j in range(2) for i in range(4 - j)]; k.tube(0xc99a4e, [(.25, .24, -1.0), (.55, .24, -1.25), (.95, .24, -1.0)], .035, 5)
    with k.at((1.65, 0, -.6)): k.rod(TEKD, (0, 0, 0), (0, 1.9, 0), .06, 6); k.beam(TEK2, (0, 1.75, -.3), (0, 1.95, 1.0), .08, .08, 0); k.beam(TEK, (0, 1.2, 0), (0, 1.85, .5), .05, .05, 0); k.rod(ROPE, (0, 1.93, .95), (0, .6, .95), .012, 3); k.rod(TEK3, (-.35, .55, .95), (.35, .55, .95), .07, 6); [k.beam(TEK, (math.sin(a) * .4, 0, math.cos(a) * .4), (0, .5, 0), .05, .05, 0) for a in (.8, 2.4, 3.9, 5.5)]
    [k.rod(TEK3, (1.7 + i * .08, .02, 1.3), (1.7 + i * .08, .9, 1.05), .014, 4) for i in range(3)]; mann(k, (-.2, .05, .8), -1.2, T); mann(k, (.1, .05, 1.7), 2.5, 0x7a3f34, art=2); [hochfahne(k, (e * 1.98, 0, 2.02), 2.1) for e in (1, -1)]; k.mark('spots', (0, 0, 2.1), PI)
def n54_castle_0(k):                                                    # Festung (4 × 4): quadratische Lateritmauer mit Lotuszinnen, vier Ecktürme, Torbau, Tempelberg als Bergfried, Wassergraben
    bod(k, 6.0, 6.0, ERD, 22); C = (LTR, LTR2, LTR3, LTRD); R_ = 2.25; H = .95
    for q in range(4):
        with k.at((0, 0, 0), q * PI / 2):
            qz(k, WA, (0, .075, 2.72), (5.55, .4)); qz(k, WA2, (0, .079, 2.72), (4.9, .16)); bx(k, SST3, (0, .0, 2.96), (5.98, .13, .09)); [seerose(k, (x, .082, 2.74), .9, i % 2 == 0) for i, x in enumerate((-2.0, 1.3, 2.1) if q else (-2.0, 2.0))]
            for x, w in ((((-1.38), 1.5), (1.38, 1.5)) if q == 0 else ((0, 4.0),)): mauer(k, (x, 0, R_), w, H, .4, tap=.03, C=C, seiten=(0, 2), breit=.52); bx(k, SST3, (x, H, R_), (w, .06, .44)); n = round(w / .3); [zinne(k, x - w / 2 + w * (i + .5) / n, H + .06, R_ + .1, 1.05, n=5) for i in range(n)]; tuch(k, (x, H - .05, R_ + .19), .34, .55, 0, T)
        x, z = (R_, R_) if q == 0 else (R_, -R_) if q == 1 else (-R_, -R_) if q == 2 else (-R_, R_)
        with k.at((x, 0, z)):
            mauer(k, (0, 0, 0), .86, 1.25, .86, tap=.04, C=C); eckig(k, [(.43, 1.25), (.5, 1.33), (.42, 1.39)], [SST3, SST2]); prang(k, (0, 1.37, 0), .4, 1.15, 4, tuch_=1)
            for a in ((0, PI / 2), (PI / 2, PI), (PI, -PI / 2), (-PI / 2, 0))[q]:
                with k.at((0, 0, 0), a): qd(k, DUN, (0, .68, .42), (.1, .32))
    with k.at((0, 0, R_)):                                              # Torbau
        mauer(k, (0, 0, 0), 1.25, 1.3, .85, tap=.02, C=SS); tor54(k, (0, .02, .425), 1.0, .88)
        with k.at((0, 0, 0), PI): tor54(k, (0, .02, .425), .9, .8, tuch_=None)
        eckig(k, [(.6, 1.3), (.68, 1.38), (.55, 1.44)], [SST3, SST2]); prang(k, (0, 1.42, 0), .5, 1.3, 4, tuch_=1)
    bx(k, SST3, (0, 0, 2.75), (.95, .15, .52)); [naga(k, [(e * .44, .15, 2.62), (e * .44, .15, 2.92)], .7, koepfe=(0, 1), pf=.3) for e in (1, -1)]
    with k.at((0, 0, -.35)):                                            # Bergfried
        terrasse(k, (0, 0, 0), 2.5, 2.3, .42, C, (0,), .7); terrasse(k, (0, .42, 0), 1.9, 1.75, .36, SS, (0,), .55); mauer(k, (0, .78, 0), 1.15, .85, 1.15, tap=.02, C=SS)
        for q in range(4):
            with k.at((0, .78, 0), q * PI / 2): tor54(k, (0, 0, .57), .62, .56, offen=q == 0, tuch_=T if q == 0 else None)
        eckig(k, [(.6, 1.63), (.69, 1.72), (.58, 1.79)], [SST3, SST2], 20); prang(k, (0, 1.76, 0), .56, 2.0, 5, ecken=20, tuch_=1); [prang(k, (x * .78, .78, z * .7), .16, .62, 3, tuch_=None, antefix=False) for x in (1, -1) for z in (1, -1)]
    for e in (1, -1): stelzen(k, (e * 1.62, 0, .15), 1.5, .5, .42, .46, .16, 'pdpdp', 'p', 'pkp', -e * PI / 2, TON, .14, treppe=0, over=.14, quer=True, n=3); schirm(k, (e * .62, 0, 1.35), 1.35, .28, 3); hochfahne(k, (e * .82, .0, 1.62), 2.2)
    mann(k, (.25, 0, 1.55), .2, T, art=2); mann(k, (-.25, 0, 1.55), -.2, T, art=2); k.mark('spots', (0, 0, 2.85), PI)
def n54_store_0(k):                                                     # Reislager: zwei große Speicher auf Pfählen, Ochsenkarren
    bod(k, 4.4, 2.9, ERD); stelzen(k, (-.85, 0, -.5), 1.75, 1.05, .6, .85, .42, 'pdp', 'pp', 'pkp', laube=.3, over=.24, quer=True, S=TON, stufen=1, n=4); [speicher(k, (x, 0, z), s) for x, z, s in ((.75, -.65, 1.05), (1.65, -.45, .95))]; karren54(k, (.35, 0, .85), PI / 2, s=.85)
    [sck(k, (x, 0, z)) for x, z in ((-1.75, .55), (-1.5, .7), (-1.65, .85))]; [korb(k, (-1.05 + i * .28, 0, 1.0), 1., c) for i, c in enumerate((0xe0c878, 0xd9802e, 0xe0c878))]; mann(k, (-.35, 0, .85), -1.2, T); hochfahne(k, (1.98, 0, 1.15), 1.75); schirm(k, (-1.95, 0, 1.0), 1.1, .26, 1)
def n54_wood_0(k):                                                      # Holzhof: Elefant zieht Teakstämme, Sägebock, Schuppen
    bod(k, 4.4, 2.9, ERD); W_ = -1.25
    with k.at((W_, 0, -.65)): [k.rod(TEKD, (x, 0, z), (x, .85, z), .045, 5) for x in (-.65, .65) for z in (-.42, .42)]; [k.rod(mix(TEK2, TEK3, k.R()), (-.5 + .0 * j, .08 + .15 * j, -.28 + i * .17 + j * .08), (.5, .08 + .15 * j, -.28 + i * .17 + j * .08), .075, 6) for j in range(3) for i in range(4 - j)]; kdach(k, (0, .85, 0), 1.45, .9, .66, .22, 0, STRO, 4)
    elefant54(k, (1.05, 0, -.45), .25, 1.1)
    with k.at((.35, 0, .72)): [k.rod(TEK, (x, 0, z), (-x * .3, .5, z), .035, 4) for x in (.22, -.22) for z in (-.4, .4)]; k.rod(TEK2, (0, .46, -.7), (0, .46, .7), .11, 8); [disc(k, TEK3, (0, .46, .701), .1, 8)]; bx(k, 0xc4cad1, (0, .5, 0), (.5, .1, .012)); [k.rod(TEK3, (e * .27, .46, 0), (e * .27, .66, 0), .018, 4) for e in (1, -1)]
    [k.rod(mix(TEK, TEK2, k.R()), (1.25, .1 + .17 * j, .55 + i * .2 + j * .1), (2.0, .1 + .17 * j, .55 + i * .2 + j * .1), .095, 7) for j in range(2) for i in range(3 - j)]; mann(k, (-.05, 0, .72), PI / 2, T); mann(k, (.68, 0, .72), -PI / 2, 0x7a3f34, art=2); [k.cyl(TEK, (-.85, 0, .75), .15, .16, 8)]; hochfahne(k, (-1.98, 0, 1.1), 1.7); schirm(k, (-1.4, 0, .95), 1.05, .25, 1)
def n54_stone_0(k):                                                     # Steinbruch vom Kulen: Sandsteinstufen, Blöcke mit Bohrlöchern, Schleifgestell, Schlitten
    bod(k, 4.4, 2.9, ERD); [bx(k, mix(SST, SST2, k.R(.1, .9)), (x, 0, z), (w, h, d)) for x, z, w, h, d in ((-1.35, -.95, 1.2, .85, .75), (-.35, -1.0, .8, .55, .65), (-1.75, -.3, .5, .4, .55), (.35, -1.05, .6, .32, .55))]; [k.rock(SST2, (x, 0, z), r, 7) for x, z, r in ((-1.95, -1.0, .35), (.85, -1.1, .22), (-1.1, -.35, .16))]; [bx(k, SST3, (-1.35, .85, -.95), (1.0, .1, .5))]
    def q(x, y, z, w=.42, h=.26, d=.34, c=SST3): bx(k, c, (x, y, z), (w, h, d)); [k.cyl(DUN, (x + e * w * .25, y + h * .55, z + d / 2 + .003), .028, .006, 6, 1, (PI / 2, 0, 0)) for e in (1, -1)]
    [q(*a) for a in ((-.55, 0, .35), (-.08, 0, .35, .42, .26, .34, SST), (-.32, .26, .35), (1.35, 0, .85, .5, .3, .4, LTR3), (1.4, .3, .85, .42, .24, .34, LTR))]
    with k.at((.95, 0, -.25)): [k.beam(TEKD, (e * .45, 0, -.3), (e * .45, 1.25, 0), .06, .06, 0) for e in (1, -1)]; [k.beam(TEKD, (e * .45, 0, .3), (e * .45, 1.25, 0), .06, .06, 0) for e in (1, -1)]; k.rod(TEK2, (-.6, 1.25, 0), (.6, 1.25, 0), .05, 6); [k.rod(ROPE, (e * .15, 1.25, 0), (e * .15, .72, 0), .012, 3) for e in (1, -1)]; q(0, .46, 0, .46, .28, .36); q(0, .12, 0, .5, .3, .4, SST); [k.rod(TEK3, (-.5, .06, z), (.5, .06, z), .055, 6) for z in (-.12, .12)]
    with k.at((-1.3, 0, .75), .3): [k.beam(TEK2, (e * .2, .06, -.4), (e * .2, .06, .45), .07, .07, 0) for e in (1, -1)]; bx(k, TEK, (0, .09, 0), (.5, .04, .6)); q(0, .13, 0)
    bx(k, T, (-.32, .52, .35), (.44, .03, .16)); mann(k, (.35, 0, .75), PI, T); mann(k, (-.8, 0, -.3), 2.6, 0x7a3f34); hochfahne(k, (1.98, 0, -1.1), 1.75); schirm(k, (.45, 0, 1.15), 1.1, .27, 1)
def n54_harbor_0(k):                                                    # Flusshafen: Steinstufen mit Nagas, Bootshaus, zwei Stege, Reisspeicher
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, ERD)
    see(k); C = (LTR, LTR2, LTR3, LTRD); mauer(k, (0, -.5, -.3), 4.35, .68, .55, tap=.0, C=C, seiten=(0, 1, 3)); bx(k, SST3, (0, .16, -.3), (4.4, .05, .6)); [bx(k, mix(SST, SST3, .3 * i), (0, -.62, .0 + .11 * i), (1.7, .72 - .13 * i, .22)) for i in range(5)]; [bx(k, LTR3, (e * .92, -.6, .2), (.14, .7, .55)) for e in (1, -1)]; [naga(k, [(e * .92, .1, .42), (e * .92, .21, -.45)], .85, koepfe=(1, 0)) for e in (1, -1)]
    [steg(k, e * 1.7, .72, .02, 2.75, (TEK2, TEK3), TEKD) for e in (1, -1)]; stelzen(k, (-.75, .04, -1.85), 2.2, 1.1, .62, .98, .34, 'pdpdp', 'fp', 'pfpf', S=TON, laube=.3, over=.26, quer=True, stufen=1, treppe=0); speicher(k, (1.55, .04, -1.95), 1.05); [ballen(k, (x, .2, -.4), 1., c) for x, c in ((-1.5, 0xe9dcc0), (-1.2, 0xd8b878), (1.35, 0xe9dcc0))]; [krug44(k, (x, .04, -.95), .95) for x in (.75, 1.05)]
    [hochfahne(k, (e * 1.98, .2, .3), 1.75, r=-e) for e in (1, -1)]; schirm(k, (1.45, .2, 1.2), 1.0, .28, 1); [korb(k, (1.75 + i * .22, .22, .95), 1., 0xa8b4bc) for i in range(2)]; mann(k, (-1.6, .22, 1.1), .3, T); mann(k, (.35, .21, -.35), 0, 0x7a3f34, art=1); k.mark('spots', (0, .22, -.35), PI)
# ====================================================================== Mauern und Tor
def zinne(k, x, y, z, s=1., c=LTR3, n=6): lat(k, [(.075, 0), (.105, .07), (.07, .17), (0, .28)], [c, SST3, c], n, (x, y, z), PI / 6, s=s)
def n54_walls_c(k):                                                     # Mauerpfeiler aus Laterit mit Lotusknospe
    k.ao = .6; k.aos = .5; mauer(k, (0, 0, 0), .74, .8, .74, tap=.05, breit=.4, reihen=3); bx(k, SST3, (0, .8, 0), (.7, .07, .7)); bx(k, T, (0, .74, 0), (.67, .055, .67)); eckig(k, [(.28, .87), (.32, .93), (.2, 1.0)], [SST3, SST2]); knospe(k, (0, .98, 0), .16, .36, SST3)
def n54_walls_a(k):                                                     # Mauerstück mit Lotuszinnen
    k.ao = .6; k.aos = .35
    with k.at((.375, 0, 0)): mauer(k, (0, 0, 0), .76, .68, .5, tap=.03, seiten=(0, 2), breit=.38, reihen=3); bx(k, SST3, (0, .68, 0), (.76, .06, .5)); [zinne(k, x, .74, e * .15) for x in (-.25, 0, .25) for e in (1, -1)]
def n54_gates(k):                                                       # Stadttor: Kragbogen aus Sandstein, Lotustürme ohne Gesichter, Nagas als Wächter
    bod(k, 4.4, 1.5, ERD, 18); pfl(k, (0, 0, 0), 1.6, 1.4, SST3, SST, .4); C = (LTR, LTR2, LTR3, LTRD)
    for e in (1, -1):
        mauer(k, (e * 1.24, 0, 0), .88, 1.55, 1.05, tap=.03, C=C); mauer(k, (e * 1.95, 0, 0), .56, .85, .52, tap=.01, C=C, seiten=(0, 2)); bx(k, SST3, (e * 1.95, .85, 0), (.56, .06, .54)); [zinne(k, e * (1.82 + i * .24), .91, z * .16) for i in range(2) for z in (1, -1)]
        eckig(k, [(.45, 1.55), (.52, 1.63), (.43, 1.69)], [SST3, SST2], p=(e * 1.24, 0, 0)); prang(k, (e * 1.24, 1.67, 0), .4, 1.1, 4, tuch_=1)
        for s in (1, -1):
            with k.at((0, 0, 0), 0 if s > 0 else PI): tuch(k, (e * 1.24, 1.5, .5), .34, .95, 0, T)
    for i, (x, y) in enumerate(((.74, 1.16), (.56, 1.3), (.34, 1.43))): [bx(k, SST if i % 2 else SST2, (e * (x + .86) / 2, y, 0), (.86 - x, .14, .9)) for e in (1, -1)]      # Kragsteine
    bx(k, SST3, (0, 1.56, 0), (1.72, .16, .98)); [bx(k, T, (0, 1.59, s * .495), (1.6, .09, .03)) for s in (1, -1)]
    for s in (0, PI):
        with k.at((0, 0, 0), s): giebel(k, (0, 1.72, .4), 1.3, .62, 0, SST3)
    mauer(k, (0, 1.72, 0), .84, .4, .74, tap=.02, C=SS); eckig(k, [(.42, 2.12), (.49, 2.2), (.4, 2.26)], [SST3, SST2]); prang(k, (0, 2.24, 0), .39, 1.15, 5, tuch_=1)
    with k.part('door', (0, 0, 0)):
        [bx(k, mix(TEK, TEK2, k.R()), (-.75 + .125 + i * .25, .03, 0), (.24, 1.13, .09)) for i in range(6)]; [bx(k, TEKD, (0, y, 0), (1.5, .09, .13)) for y in (.2, .85)]; [k.cone(GOL, (-.62 + i * .25, y + .045, s * .065), .03, .04, 4, (s * PI / 2, 0, 0)) for i in range(6) for y in (.2, .85) for s in (1, -1)]
_G = dict(globals())
ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_54|fhome_54_\d(_[bc])?|uniq_54|n54_\w+)$', n)}
