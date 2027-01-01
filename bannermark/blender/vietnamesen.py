# Volk 44 Vietnamesen (Đại Việt, Trần- und Lê-Zeit, 13.–18. Jahrhundert), frei nach der Geschichte: Dinh-Gemeindehallen auf Pfosten mit tief gezogenen, riesigen Dächern aus rotbraunen Schuppenziegeln, die Ecken zu
# Schwertspitzen hochgebogen, Drachen und Sonnenscheibe am First; Wände aus dunklem Eisenholz mit Sprossenfenstern, Sockel und Mauern aus rotem Laterit, Pfahlhäuser aus Bambus mit Palmblattdach, Reisterrassen, Lotosteiche,
# Bananen und Betelpalmen, Wasserbüffel, Bronzetrommeln mit Stern. Tempel nach der Einsäulenpagode, Wehrbauten nach der Zitadelle der Hồ mit Bambuspalisaden. Volksbau: Wasserpuppentheater am ummauerten Reisteich.
# Spielerfarbe in Firstbändern, Traufbrettern, Türtüchern und den quadratischen Festfahnen mit gezacktem Rand. Grundformen teilt es sich mit joseon.py und east.py.
from joseon import *
EIS44, EIS45, HOZ, HOZ2, HELL44 = 0x4a2f24, 0x6b4430, 0x7d5236, 0x9a6a44, 0xc09a66                # Eisenholz dunkel bis Bambusdiele
LAT, LAT2, LAT3, LATD = 0xb5653f, 0x9c5234, 0xc98258, 0x7c4430                                     # Laterit
ZG44, ZG45, KALK44, OCKER, OCKER2 = 0xb8694a, 0xa1573c, 0xeadfc6, 0xdcb268, 0xc79a52                # Backstein, Kalk, ockerfarbener Putz
ROT44, GOLD44, GRUEN44, JADE44, BLAU44 = 0xa82f22, 0xe2aa3c, 0x3f7f56, 0x5fa684, 0x3a5f8f
BAM, BAM2, BAM3, MATTE, MATTE2 = 0xc4ae62, 0x9aa24e, 0xdcc98a, 0xcdb27a, 0xb39458
BRO, BRO2, DUN44, ERD44, HAUT44 = 0x7f6a34, 0x4f7f66, 0x261a15, 0xb58f62, 0xd9a878
BLATT, BLATT2 = 0x5f9440, 0x86b352
MUI = dict(c=0x87402b, c2=0xab5a37, s=0xd99a68, g=0xcdb48a, u=0x553424, b=0x5a3324)                 # Schuppenziegel (ngói mũi hài), Grate aus Kalkmörtel
PALM = dict(c=0x8f7f52, c2=0xb3a068, s=0x6f6038, g=0x7a6a40, u=0x4d3d28, b=0x8a7340)                # Palmblatt
# ====================================================================== Dächer
def rong(k, p, s=1., g=1, ry=0, c=GOLD44):
    """Drache auf dem First: gewellter Leib entlang +x·g, Kopf mit Mähne und Hörnern"""
    with k.at(p, ry, (g * s, s, s)):
        P = [(-.5, .02, 0), (-.38, .13, 0), (-.24, .06, 0), (-.1, .16, 0), (.04, .08, 0), (.16, .2, 0), (.24, .3, 0)]; k.tube(c, P, [.012, .035, .045, .05, .055, .05, .045], 5)
        k.blob(c, (.31, .33, 0), (.085, .055, .055), 0, 0); k.box(ROT44, (.38, .29, 0), (.08, .02, .06), b=0); E.zwei(k, [(.27, .36, 0), (.16, .5, 0), (.12, .4, 0), (.08, .42, 0), (.1, .32, 0), (.2, .27, 0)], ROT44); [k.rod(c, (.28, .37, q * .03), (.2, .47, q * .06), .012, 3) for q in (1, -1)]
        [k.cone(ROT44, (x, y + .03, 0), .028, .08, 3) for x, y in ((-.38, .13), (-.1, .16), (.06, .1))]; E.zwei(k, [(-.48, .02, 0), (-.6, .16, 0), (-.52, .12, 0), (-.5, .22, 0), (-.42, .1, 0)], ROT44)
def sonne(k, p, s=1.):
    """Flammende Scheibe zwischen den Drachen"""
    with k.at(p, 0, s): k.cyl(GOLD44, (0, .14, -.025), .1, .05, 9, 1, (PI / 2, 0, 0)); k.box(ROT44, (0, -.02, 0), (.12, .08, .07), b=0); [E.zwei(k, [(math.sin(a - .3) * .1, .14 + math.cos(a - .3) * .1, 0), (math.sin(a + .15) * .2, .14 + math.cos(a + .15) * .2, 0), (math.sin(a + .3) * .1, .14 + math.cos(a + .3) * .1, 0)], ROT44) for a in (-1.5, -.75, 0, .75, 1.5)]
def dv(k, p, w, d, h, over=.36, ry=0, S=MUI, gi=.62, lift=.24, n=None, s=.3, zier=0, dao=.26, fs=1., gf=EIS45, band=True):
    """Dach der Đại-Việt-Bauten: Schuppenziegel, First mit Band in Spielerfarbe, an den vier Ecken aufgebogene Schwertspitzen (đao). zier 1 = Sonne, 2 = Drachen und Sonne. S = PALM: Palmblattdach mit Bambuslatten"""
    pal = S is PALM; lift = .03 if pal else lift; B = d / 2 + over; A = w / 2 + over; n = n or max(3, round(B / (.27 if S is PALM else .215))); jg = n if gi is None else 0 if gi == 0 else min(n - 1, max(1, round(gi * n)))
    cur = .16 if pal else .4; p = (p[0], p[1] + .08, p[2]); E.dach(k, p, w, d, h, over, ry, s * .88 if not pal else .26, gi, lift, cur, S, (), False, n, .1 if not pal else .16, gf if not pal else MATTE2, False, .07 if not pal else .1, False, .32 if pal else 0.); L = A - B * jg / n + (.1 if gi is not None else 0); Y = E._Y(h, cur, over / B)
    with k.at(p, ry):
        if 0 < jg < n:                                                  # Untersicht am Giebelüberstand, sonst sieht man von der Seite durch das Dach
            R = A - B * jg / n + (.1 if not pal else .16); r = A - B * jg / n - .04; [E.ori(k, [(g * R, Y(t0) - .02, e * B * (1 - t0)), (g * R, Y(t1) - .02, e * B * (1 - t1)), (g * r, Y(t1) - .02, e * B * (1 - t1)), (g * r, Y(t0) - .02, e * B * (1 - t0))], S['u'], (0, -1, 0)) for g in (1, -1) for e in (1, -1) for t0, t1 in [(j / n, (j + 1) / n) for j in range(jg, n)]]
        if pal:
            L = max(L, .12); k.rod(S['g'], (-L - .04, h + .03, 0), (L + .04, h + .03, 0), .065, 6); m = max(2, round(L * 2 / .34)); [k.beam(BAM, (-L + 2 * L * (i + .5) / m, h + .1, -e * .05), (-L + 2 * L * (i + .5) / m, h - .17, e * .22), .028, .028, 0) for i in range(m) for e in (1, -1)]
            for e in (1, -1):
                z = B * .52; k.rod(BAM, (-L * .96, Y(.48) + .05, e * z), (L * .96, Y(.48) + .05, e * z), .016, 3)
                if band:                                                # Tuch in Spielerfarbe über dem First, mit goldenem Saum
                    b = min(.42, L * .42); q = [(1., .13), (.8, .085), (.6, .085), (.42, .09)]
                    for (t0, o0), (t1, o1) in zip(q, q[1:]): E.ori(k, [(-b, Y(t0) + o0, e * B * (1 - t0)), (b, Y(t0) + o0, e * B * (1 - t0)), (b, Y(t1) + o1, e * B * (1 - t1)), (-b, Y(t1) + o1, e * B * (1 - t1))], T, (0, 1, e))
                    E.ori(k, [(-b, Y(.47) + .098, e * B * .53), (b, Y(.47) + .098, e * B * .53), (b, Y(.42) + .098, e * B * .58), (-b, Y(.42) + .098, e * B * .58)], GOLD44, (0, 1, e))
            return
        if L > .14:                                                     # First: Mörtelwulst, Band in Spielerfarbe, hochgezogene Enden
            m = 4; f = lambda t: h - .05 + .1 * fs * abs(t) ** 3
            for i in range(m): t0, t1 = -1 + 2 * i / m, -1 + 2 * (i + 1) / m; k.beam(S['g'], (t0 * L, f(t0) + .075 * fs, 0), (t1 * L, f(t1) + .075 * fs, 0), .12 * fs, .19 * fs, 0); band and k.beam(T, (t0 * L * .94, f(t0) + .085 * fs, 0), (t1 * L * .94, f(t1) + .085 * fs, 0), .145 * fs, .12 * fs, 0, 't')
            for g in (1, -1): x, y = g * L, f(1); E.zwei(k, [(x - g * .06 * fs, y - .02, 0), (x + g * .06 * fs, y - .02, 0), (x + g * .17 * fs, y + .17 * fs, 0), (x + g * .13 * fs, y + .33 * fs, 0), (x + g * .03 * fs, y + .4 * fs, 0), (x + g * .07 * fs, y + .27 * fs, 0), (x - g * .04 * fs, y + .16 * fs, 0)], S['g'])
            zier and sonne(k, (0, h + .1 * fs, 0), .95 * fs); zier > 1 and [rong(k, (-g * min(L * .52, .62 * fs + .1), h + .1 * fs, 0), .85 * fs, g) for g in (1, -1)]
        else: lat(k, [(.11, h - .06), (.07, h + .05), (.1, h + .12), (.05, h + .2), (0, h + .32)], [S['g'], T, GOLD44, GOLD44], 7)
        if jg and dao:                                                  # Schwertspitzen
            for x in (1, -1):
                for z in (1, -1): q = V3((x, 0, z)).normalized(); c0 = V3((x * (A - B * .1), Y(.1) + lift * .81 + .03, z * B * .9)); c1 = V3((x * A, Y(0) + lift + .03, z * B)); c2 = c1 + q * dao * .55 + V3((0, dao * .5, 0)); c3 = c1 + q * dao * .5 + V3((0, dao * 1.15, 0)); k.tube(S['g'], [tuple(v) for v in (c0, c1, c2, c3)], [.05 * fs, .055 * fs, .04 * fs, .008], 4)
def dkranz(k, p, w, d, w2, d2, h, over=.36, lift=.22, n=2, dao=.2, fs=.85):
    """Unteres Dach eines zweistufigen Baus"""
    p = (p[0], p[1] + .07, p[2]); E.kranz(k, p, w, d, w2, d2, h, over, n, .3, lift, .36, MUI, (), False, dick=.07); A, B = w / 2 + over, d / 2 + over; Y = E._Y(h, .36, over / (A - w2 / 2 + .01))
    with k.at(p):
        for x in (1, -1):
            for z in (1, -1): q = V3((x, 0, z)).normalized(); c1 = V3((x * A, Y(0) + lift + .03, z * B)); c0 = c1 - q * .16 - V3((0, .06, 0)); k.tube(MUI['g'], [tuple(v) for v in (c0, c1, c1 + q * dao * .55 + V3((0, dao * .5, 0)), c1 + q * dao * .5 + V3((0, dao * 1.15, 0)))], [.05 * fs, .055 * fs, .04 * fs, .008], 4)
# ====================================================================== Wände, Sockel, Pfosten
def latm(k, p, w, h, d, ry=0, reihen=None, tap=.05, c=LAT, seiten=(0, 1, 2, 3)):
    """Mauer aus großen Lateritblöcken, leicht geböscht"""
    n = reihen or max(1, round(h / .24))
    with k.at(p, ry):
        stumpf(k, tint(LATD, .8), (0, 0, 0), w - .03, d - .03, w - .03 - 2 * tap, d - .03 - 2 * tap, h)
        for q in seiten:
            W, D = (w, d) if q % 2 == 0 else (d, w); m = max(1, round(W / .44)); al = math.atan2(tap, h)
            with k.at((0, 0, 0), q * PI / 2), k.at((0, 0, D / 2 - .012), 0, 1, -al):
                for j in range(n):
                    W_ = W - 2 * tap * (j + .5) / n; o = .5 * (j % 2); X = [-W_ / 2] + [-W_ / 2 + W_ * (i + o) / m for i in range(1 if not o else 0, m)] + [W_ / 2]
                    for x0, x1 in zip(X, X[1:]):
                        if x1 - x0 > .05: qd(k, mix(c, k.pick([LAT2, LAT3, LAT]), k.R(.1, .9)), ((x0 + x1) / 2, h * j / n + .012, .014), (x1 - x0 - .022, h / n - .022))
def sock(k, p, w, d, h=.2, stufen=(0,), sw=.7, st=2, c=LAT, drachen=False):
    """Lateritsockel mit Ziegeldecke und Treppe, auf Wunsch mit Drachenwangen"""
    with k.at(p):
        latm(k, (0, 0, 0), w, h - .04, d, 0, 1 if h < .3 else 2, .015, c); bx(k, ZG45, (0, h - .045, 0), (w + .05, .045, d + .05))
        for x in stufen:
            stu(k, (x, 0, d / 2), sw, st, .13, h / st, LAT3)
            for e in (1, -1):
                if drachen: X = x + e * (sw / 2 + .07); k.tube(JADE44, [(X, h + .1, d / 2 - .08), (X, h * .9 + .07, d / 2 + .08), (X, h * .5 + .06, d / 2 + .13 * st), (X, .1, d / 2 + .13 * st + .14), (X, .2, d / 2 + .13 * st + .26)], [.03, .055, .06, .06, .05], 5); k.blob(JADE44, (X, .25, d / 2 + .13 * st + .33), (.06, .06, .09), 0, 0); k.cone(GOLD44, (X, .29, d / 2 + .13 * st + .28), .03, .1, 4, (-.6, 0, 0))
                else: bx(k, LAT2, (x + e * (sw / 2 + .05), 0, d / 2 + .065 * st), (.08, h * .8, .13 * st))
def saul(k, p, h, r=.055, c=EIS45, band=False, stein=True):
    """Eisenholzsäule auf Kissenstein, auf Wunsch mit goldenem Band"""
    stein and lat(k, [(r * 1.5, 0), (r * 1.75, .03), (r * 1.2, .065)], GRA2, 6, p, cap=False); lat(k, [(r * .95, .02), (r * 1.06, h * .4), (r * .88, h)], c, 7, p, cap=False); band and lat(k, [(r * 1.1, h * .62), (r * 1.08, h * .76)], T, 7, p, cap=False)
def feld44(k, a, x, y, w, h):
    """Wandfeld: c Sprossenfenster (C erleuchtet) über Brettern, b Bretter, g geschnitzte Falttüren (G erleuchtet), t Bohlentür, v offene Tür mit Tuch in Spielerfarbe, o offen, m Bambusmatte, j hochgerollte Bambusjalousie, w leer"""
    if a in 'cC':
        qd(k, HOZ, (x, y, .012), (w, h * .4)); qd(k, EIS44, (x, y + h * .17, .017), (w, .02)); qd(k, E.GL if a == 'C' else DUN44, (x, y + h * .43, .01), (w * .92, h * .47), 'g' if a == 'C' else 'v'); n = max(3, round(w / .085)); [qd(k, HOZ2, (x - w * .46 + w * .92 * (i + .5) / n, y + h * .43, .022), (.03, h * .47)) for i in range(n)]; [pl(k, EIS45, (x, y + h * v, 0), (w, .04, .035)) for v in (.39, .9)]
    elif a in 'gG':
        q = max(2, round(w / .2)); u = w / q
        for i in range(q): X = x - w / 2 + u * (i + .5); qd(k, HOZ if i % 2 else HOZ2, (X, y, .014), (u - .015, h)); qd(k, E.GL if a == 'G' else 0x5a3a28, (X, y + h * .45, .02), (u * .62, h * .43), 'g' if a == 'G' else 'v'); [qd(k, EIS44, (X, y + h * v, .025), (u * .62, .016)) for v in (.55, .66, .77)]; qd(k, EIS44, (X, y + h * .45, .024), (.014, h * .43)); qd(k, GOLD44, (X, y + h * .12, .02), (u * .5, h * .2))
    elif a == 't': [qd(k, mix(HOZ, EIS45, i % 2 * .6), (x + w * (i - 1.5) / 4, y, .014), (w / 4 - .01, h)) for i in range(4)]; [qd(k, EIS44, (x, y + h * v, .02), (w, .04)) for v in (.2, .75)]; qd(k, DUN44, (x, y, .021), (.02, h)); [k.ball(GOLD44, (x + e * .05, y + h * .48, .03), .022, 0) for e in (1, -1)]
    elif a in 'vo':
        qd(k, DUN44, (x, y, .012), (w, h))
        if a == 'v': E.zwei(k, [(x - w * .5, y + h * .4, .07), (x, y + h * .5, .06), (x + w * .5, y + h * .4, .07), (x + w * .5, y + h * 1.0, .03), (x - w * .5, y + h * 1.0, .03)], T); qd(k, GOLD44, (x, y + h * .9, .062), (w, .03))
        else: qd(k, 0x5a3a28, (x, y, .016), (w * .5, h * .45))
    elif a == 'b': n = max(2, round(w / .16)); [qd(k, mix(HOZ, HOZ2, k.R()), (x - w / 2 + w * (i + .5) / n, y, .012), (w / n - .012, h)) for i in range(n)]
    elif a == 'm': n, m = max(2, round(w / .17)), max(2, round(h / .17)); [qd(k, MATTE if (i + j) % 2 else MATTE2, (x - w / 2 + w * (i + .5) / n, y + h * j / m, .01), (w / n, h / m)) for i in range(n) for j in range(m)]; [k.rod(BAM, (x - w / 2, y + h * v, .02), (x + w / 2, y + h * v, .02), .015, 3) for v in (.33, .7)]
    elif a == 'j': qd(k, DUN44, (x, y, .012), (w, h)); qd(k, HOZ, (x, y, .018), (w, h * .3)); E.zwei(k, [(x - w * .5, y + h * .62, .04), (x + w * .5, y + h * .62, .04), (x + w * .5, y + h, .025), (x - w * .5, y + h, .025)], BAM); k.rod(BAM3, (x - w * .52, y + h * .6, .05), (x + w * .52, y + h * .6, .05), .032, 5)
def bau44(k, p, w, d, h, vorn='cgc', seite='cb', hinten='cbc', c=EIS45, ry=0, holz=EIS44, rund_=True, brett=True):
    """Holzbau: Kern, runde Ständer, Riegel, Felder, oben Traufbrett in Spielerfarbe"""
    with k.at(p, ry):
        bx(k, c, (0, 0, 0), (w, h, d))
        for q, code in ((0, vorn), (1, seite), (2, hinten), (3, seite)):
            if not code: continue
            W, D = (w, d) if q % 2 == 0 else (d, w); m = len(code); u = W / m
            with k.at((0, 0, 0), q * PI / 2), k.at((0, 0, D / 2)):
                pl(k, holz, (0, h - .1, 0), (W + .06, .1, .05)); pl(k, holz, (0, 0, 0), (W + .06, .06, .05)); [k.rod(holz, (-W / 2 + u * i, 0, .012), (-W / 2 + u * i, h - .02, .012), .042, 5) if rund_ else pl(k, holz, (-W / 2 + u * i, .05, 0), (.06, h - .1, .042)) for i in range(m + 1)]; [feld44(k, a, -W / 2 + u * (i + .5), .06, u - .08, h - .17) for i, a in enumerate(code)]
        brett and bx(k, T, (0, h - .085, 0), (w + .125, .06, d + .125))
def gel44(k, x0, x1, z, y, h=.2, ax=0, c=HOZ2):
    """Geländer mit gedrechselten Stäben; ax 1 = entlang z"""
    P = (lambda t, u: (z, y + u, t)) if ax else (lambda t, u: (t, y + u, z)); [k.beam(EIS45, P(x0, u), P(x1, u), .035, .035, 0) for u in (h * .3, h)]; n = max(2, round(abs(x1 - x0) / .16)); [k.rod(c, P(x0 + (x1 - x0) * i / n, 0), P(x0 + (x1 - x0) * i / n, h), .017, 3) for i in range(n + 1)]
def dinh(k, p, w, d, hw=.62, rh=1.25, boden_=.32, nx=6, vorn='cGvGc', seite='cb', hinten='cbbc', over=.42, zier=2, lift=.3, in_=.3, fs=1., treppe=True, dao=.3, luecke=.9):
    """Gemeindehalle: Dielenboden auf Pfosten, umlaufende Säulen und Geländer, Holzwand dahinter, darüber das mächtige Dach"""
    with k.at(p):
        X = [-w / 2 + w * i / (nx - 1) for i in range(nx)]; nz = max(2, round(d / .75) + 1); Z = [-d / 2 + d * i / (nz - 1) for i in range(nz)]
        for x in X:
            for z in Z:
                if x in (X[0], X[-1]) or z in (Z[0], Z[-1]): saul(k, (x, 0, z), boden_ + hw + .04, .052 * min(1.1, .4 + fs * .65), band=z == Z[-1])
        bx(k, EIS44, (0, boden_ - .1, 0), (w + .1, .06, d + .1)); m = max(3, round(w / .32)); [bx(k, mix(HOZ, HOZ2, k.R()), (-w / 2 + w * (i + .5) / m, boden_ - .045, 0), (w / m * .95, .045, d + .16)) for i in range(m)]
        bau44(k, (0, boden_, -.04), w - 2 * in_, d - 2 * in_, hw, vorn, seite, hinten, brett=False)
        [gel44(k, a, b, d / 2, boden_, .19) for a, b in ((X[0], -luecke / 2), (luecke / 2, X[-1]))]; gel44(k, X[0], X[-1], -d / 2, boden_, .19); [gel44(k, Z[0], Z[-1], e * w / 2, boden_, .19, 1) for e in (1, -1)]
        bx(k, EIS44, (0, boden_ + hw - .08, 0), (w + .1, .1, d + .1)); bx(k, T, (0, boden_ + hw - .062, 0), (w + .13, .06, d + .13)); n = max(3, round(w / .36)); [bx(k, GOLD44 if i % 2 else ROT44, (-w / 2 + w * (i + .5) / n, boden_ + hw - .18, d / 2), (.16, .1, .03)) for i in range(n)]
        treppe and [bx(k, HOZ if i % 2 else HOZ2, (0, 0, d / 2 + .08 + .13 * (2 - i)), (luecke - .1, boden_ * (i + 1) / 3 - .01, .13)) for i in range(3)]
        dv(k, (0, boden_ + hw + .02, 0), w, d, rh, over, zier=zier, lift=lift, fs=fs, dao=dao)
def pfahlhaus(k, p, w, d, hw=.55, rh=.75, hoch=.5, vorn='mvm', seite='m', hinten='mjm', ry=0, over=.26, laube=.32, leiter=True, gi=.6, unten=None):
    """Pfahlhaus aus Bambus: Pfosten, Diele mit Laube vorn, Mattenwände, Palmblattdach, Leiter"""
    with k.at(p, ry):
        D = d + laube; z0 = laube / 2; nx = max(2, round(w / .75) + 1); [k.rod(EIS45 if j else HOZ, (-w / 2 + w * i / (nx - 1), 0, z0 + zz * D / 2), (-w / 2 + w * i / (nx - 1), hoch, z0 + zz * D / 2), .045, 5) for i in range(nx) for j, zz in enumerate((-1, 0, 1))]; [k.beam(HOZ, (e * w / 2, hoch * .35, z0 - D / 2), (e * w / 2, hoch * .92, z0), .035, .035, 0) for e in (1, -1)]
        bx(k, EIS45, (0, hoch - .05, z0), (w + .1, .05, D + .1)); n = max(4, round(w / .13)); [k.rod(mix(BAM, BAM3, k.R()), (-w / 2 + w * (i + .5) / n, hoch + .012, z0 - D / 2 - .06), (-w / 2 + w * (i + .5) / n, hoch + .012, z0 + D / 2 + .06), .032, 4) for i in range(n)]
        bau44(k, (0, hoch + .03, 0), w, d, hw, vorn, seite, hinten, MATTE2, 0, BAM2); zz = d / 2 + laube; [k.rod(BAM2, (e * w / 2, hoch, zz), (e * w / 2, hoch + hw, zz), .03, 5) for e in (1, -1)]; [k.rod(BAM, (e * w / 2, hoch + .2, d / 2), (e * w / 2, hoch + .2, zz), .018, 4) for e in (1, -1)]; [k.rod(BAM, (e * w / 2, hoch + .2, zz), (e * .2, hoch + .2, zz), .018, 4) for e in (1, -1)]; k.rod(BAM2, (-w / 2 - .05, hoch + hw, zz), (w / 2 + .05, hoch + hw, zz), .026, 5)
        dv(k, (0, hoch + hw + .02, laube / 2), w, D, rh, over, 0, PALM, gi, n=4 if D < 1.1 else 5)
        leiter and ladder(k, (0, 0, zz + .3), (0, hoch, zz + .05), .3)
# ====================================================================== Hof, Wasser, Garten
def co(k, p, h=1.8, w=.55, ry=0, zack=True, r=1):
    """Festfahne (cờ hội): quadratisches Tuch, großes Feld in Spielerfarbe, darin zwei Rahmen und Kern, flatternder Zackenrand"""
    if p[0] > 1.2: r = -1
    with k.at(p, ry):
        k.rod(BAM2, (0, 0, 0), (0, h, 0), .026, 5, .8); k.cone(GOLD44, (0, h, 0), .034, .13, 4); k.cyl(ROT44, (0, h - .04, 0), .04, .06, 5, .6); y1 = h - .06; g = lambda u, v, o=0.: (r * (.03 + w * u), y1 - w * v - .02 * math.sin(u * 4), .045 * math.sin(u * 5) + o); n = 3
        for i in range(n): a, b = i / n, (i + 1) / n; E.zwei(k, [g(a, 1), g(b, 1), g(b, 0), g(a, 0)], T)
        if zack:
            for i in range(5): a, m, b = i / 5, (i + .5) / 5, (i + 1) / 5; E.zwei(k, [g(1, a), g(1.17, m), g(1, b)], ROT44 if i % 2 else GOLD44); E.zwei(k, [g(a, 1), g(m, 1.17), g(b, 1)], GOLD44 if i % 2 else ROT44); E.zwei(k, [g(a, 0), g(m, -.13), g(b, 0)], ROT44 if i % 2 else GOLD44)
        for e in (1, -1):
            def gl(u, v): i = min(2, int(u * 3)); t = u * 3 - i; return V3(g(i / 3, v)).lerp(V3(g((i + 1) / 3, v)), t)
            for q, c, o in ((.3, GOLD44, .012), (.2, GRUEN44, .018), (.1, ROT44, .024)):
                U_ = [.5 - q] + ([1 / 3, 2 / 3] if .5 - q < 1 / 3 else []) + [.5 + q]; [E.ori(k, [tuple(gl(u, v) + V3((0, 0, e * o))) for u, v in ((u0, .5 - q), (u1, .5 - q), (u1, .5 + q), (u0, .5 + q))], c, (0, 0, e)) for u0, u1 in [(U_[i] + 1e-5, U_[i + 1] - 1e-5) for i in range(len(U_) - 1)]]
def banane(k, p, s=1., frucht=True):
    """Bananenstaude: gerippte, gebogene Blätter, Fruchtstand"""
    with k.at(p, k.R(0, 6), s):
        k.tube(0x9aa85c, [(0, -.03, 0), (.02, .4, 0), (0, .75, .02)], [.07, .055, .035], 6)
        for i in range(7):
            a = i * TAU / 7 + k.R(-.2, .2); l = k.R(.5, .68); h = k.R(.85, 1.15); x, z = math.sin(a), math.cos(a); P = [(0, .72, 0), (x * l * .4, h, z * l * .4), (x * l * .8, h + .02, z * l * .8), (x * l * 1.12, h - .22, z * l * 1.12)]; W = (.02, .1, .1, .02); c = mix(BLATT, BLATT2, k.R())
            for j in range(3): (x0, y0, z0), (x1, y1, z1) = P[j], P[j + 1]; w0, w1 = W[j], W[j + 1]; [E.zwei(k, [(x0, y0, z0), (x1, y1, z1), (x1 + q * z * w1, y1 - .035, z1 - q * x * w1), (x0 + q * z * w0, y0 - .035 * (j > 0), z0 - q * x * w0)], c if q > 0 else tint(c, .86)) for q in (1, -1)]
        if frucht: k.rod(0x7f8f3a, (.02, .74, .02), (.16, .56, .08), .015, 4); [k.ball(0xd9c23a, (.16 + .035 * math.sin(a), .5 - .05 * (i // 3), .08 + .035 * math.cos(a)), (.022, .05, .022), 0) for i, a in enumerate((0, 2.1, 4.2, 1, 3.1, 5.2))]; k.cone(0x7a2f4a, (.16, .4, .08), .035, -.1, 5)
def betel(k, p, h=1.9):
    """Betelpalme: schlanker geringelter Stamm, kleine Krone, Nüsse"""
    x, y, z = p; b = k.R(-.08, .08); lat(k, [(.045, 0), (.03, h * .5), (.026, h - .14)], [0xa39a80, 0xb8ae92], 6, p, rz=b * .5, cap=False); X = x - (h - .14) * math.sin(b * .5); k.rod(0x8fae4a, (X, y + h - .15, z), (X, y + h + .06, z), .04, 6, .6); [k.ball(0xd9802e, (X + math.sin(a) * .06, y + h - .17, z + math.cos(a) * .06), .024, 0) for a in (0, 1.6, 3.1, 4.7)]
    for i in range(7):
        a = i * TAU / 7 + .3; u, v = math.sin(a), math.cos(a); P = [(X, y + h + .04, z), (X + u * .24, y + h + .2, z + v * .24), (X + u * .46, y + h + .04, z + v * .46)]; c = mix(0x4f8a3c, 0x7aa84a, k.R()); [E.zwei(k, [P[0], P[1], (P[1][0] + q * v * .09, P[1][1] - .07, P[1][2] - q * u * .09)], c) or E.zwei(k, [P[1], P[2], (P[1][0] + q * v * .09, P[1][1] - .07, P[1][2] - q * u * .09)], c) for q in (1, -1)]
def bambushain(k, p, n=6, h=1.5): E.bambus(k, p, n, h)
def lotos(k, p, s=1., bluete=True, c=0xf09ab4):
    """Lotosblatt mit Blüte"""
    x, y, z = p; disc_(k, (x, y, z), .11 * s, mix(0x4f8f4a, 0x79b05a, k.R())); bluete and lat(k, [(.02, .005), (.065, .05), (.05, .11)], [c, 0xfad4de], 6, (x + .03 * s, y, z), k.R(), GOLD44, s=s)
def teich44(k, p, w, d, rand=LAT, n=6, y=.1):
    """Lotosteich mit gemauertem Rand"""
    with k.at(p):
        bx(k, 0x3a7a7c, (0, 0, 0), (w, y - .01, d)); qz(k, 0x5a9c98, (0, y, 0), (w * .8, d * .75)); [bx(k, mix(rand, LAT3, .3), (0, 0, e * (d / 2 + .05)), (w + .2, y + .06, .1)) for e in (1, -1)]; [bx(k, mix(rand, LAT3, .3), (e * (w / 2 + .05), 0, 0), (.1, y + .06, d)) for e in (1, -1)]
        for i in range(n): a = i * 2.4; r = .3 + .17 * (i % 2); lotos(k, (math.sin(a) * w * r, y + .008 + .002 * i, math.cos(a) * d * r), 1., i % 2 == 0)
def reis44(k, p, w, d, ry=0, stufen=1, h=.1):
    """Reisfeld im Wasser, bei stufen > 1 als Terrassen nach hinten ansteigend"""
    with k.at(p, ry):
        for s in range(stufen):
            D = d / stufen; z = d / 2 - D * (s + .5); y = h * (s + 1); T_ = d - D * s; bx(k, 0x8a6a42, (0, 0, -(d - T_) / 2), (w, y, T_)); [bx(k, 0x9a7a4a, (0, y - .01, z + e * (D / 2 - .035)), (w, .04, .07)) for e in ((1, -1) if s == stufen - 1 else (1,))]; [bx(k, 0x9a7a4a, (e * (w / 2 - .035), y - .01, z), (.07, .04, D)) for e in (1, -1)]; qz(k, 0x7fb0a8, (0, y + .012, z), (w - .12, D - .06))
            n, m = max(3, round(w / .19)), max(1, round(D / .2)); [k.cone(mix(0x7fae3a, 0xb4cc58, k.R()), (-w / 2 + .12 + (w - .24) * i / (n - 1), y, z - D / 2 + D * (j + .5) / m), .038, k.R(.12, .17), 3, ph=k.R(0, 3)) for i in range(n) for j in range(m)]
def bueffel(k, p, ry=0, s=1., reiter=False, c=0x4f4a4c):
    """Wasserbüffel mit weiten Sichelhörnern, auf Wunsch mit Hirtenjungen"""
    with k.at(p, ry, s):
        [k.rod(tint(c, .85), (x, 0, z), (x, .24, z), .045, 5, 1.2) for x in (.1, -.1) for z in (.2, -.2)]; k.blob(c, (0, .34, 0), (.17, .16, .32), 1, .02); k.blob(c, (0, .4, .18), (.13, .12, .15), 0, 0); k.blob(tint(c, 1.1), (0, .38, .42), (.075, .08, .13), 0, 0); k.ball(0x2a2426, (0, .345, .53), (.055, .04, .035), 0); [k.tube(0xb8ae98, [(q * .05, .45, .38), (q * .2, .47, .32), (q * .26, .52, .18)], [.03, .024, .006], 4) for q in (1, -1)]; [k.cone(c, (q * .08, .41, .36), .028, .1, 3, (0, 0, -q * 1.4)) for q in (1, -1)]; k.rod(c, (0, .38, -.3), (0, .14, -.36), .014, 3)
        if reiter: lat(k, [(.075, .47), (.08, .6), (.05, .7)], T, 6); k.ball(HAUT44, (0, .755, 0), .05, 0); non(k, (0, .78, 0), .12)
def non(k, p, r=.13, c=0xe4d29a): lat(k, [(r, 0), (r * .5, r * .5), (0, r * .95)], [c, tint(c, 1.06)], 9, p); k.add([(p[0] + math.sin(i / 9 * TAU) * r, p[1], p[2] + math.cos(i / 9 * TAU) * r) for i in range(9)], [tuple(range(9))[::-1]], tint(c, .7))
def leut(k, p, ry=0, c=T, hut=True, s=1.):
    """Zierfigur mit Kegelhut oder Kopftuch"""
    leute(k, p, ry, c, HAUT44, s)
    with k.at(p, ry, s): non(k, (0, .43, 0), .12) if hut else lat(k, [(.06, .41), (.062, .445), (.03, .47)], T if c is not T else EIS44, 6)
def trommel44(k, p, r=.2, h=None, ry=0):
    """Bronzetrommel (Đông Sơn): bauchige Schulter, enge Taille, Stern auf der Schlagfläche"""
    h = h or r * 1.35
    with k.at(p, ry): lat(k, [(r * .95, 0), (r * .72, h * .28), (r * .72, h * .55), (r * 1.02, h * .74), (r * .98, h * .94), (r, h)], [BRO, BRO2, BRO, tint(BRO, 1.25), BRO2], 12, cap=tint(BRO, 1.35)); [E.ori(k, [(math.cos(a - .26) * r * .3, h + .006, math.sin(a - .26) * r * .3), (math.cos(a) * r * .72, h + .006, math.sin(a) * r * .72), (math.cos(a + .26) * r * .3, h + .006, math.sin(a + .26) * r * .3), (0, h + .006, 0)], GOLD44) for a in [i / 8 * TAU for i in range(8)]]; [k.tube(BRO, [(q * r * .74, h * .4, 0), (q * r * 1.15, h * .55, 0), (q * r * 1.0, h * .74, 0)], r * .07, 4) for q in (1, -1)]
def pauke(k, p, s=1., ry=0):
    """Große rote Fasstrommel auf Gestell"""
    with k.at(p, ry, s): lat(k, [(.18, -.2), (.235, 0), (.18, .2)], ROT44, 11, (0, .42, 0), rx=PI / 2, cap=False); [lat(k, [(.187, z), (.183, z + .04)], GOLD44, 11, (0, .42, 0), rx=PI / 2, cap=False) for z in (-.2, .16)]; [disc(k, 0xf0e2c2, (0, .42, .202), .178, 11)]; [E.ori(k, [(math.sin(i / 11 * TAU) * .178, .42 + math.cos(i / 11 * TAU) * .178, -.202) for i in range(11)], 0xf0e2c2, (0, 0, -1))]; disc(k, T, (0, .42, .207), .085, 9); [k.beam(EIS45, (g * .25, 0, z), (g * .17, .36, z * .6), .05, .05, 0) for g in (1, -1) for z in (.16, -.16)]; [bx(k, EIS45, (0, .16, z), (.44, .05, .05)) for z in (.12, -.12)]
def krug44(k, p, s=1., c=None): c = c or mix(0x8a5236, 0xb07a4a, k.R()); lat(k, [(.07, 0), (.13, .1), (.14, .2), (.09, .29), (.11, .33)], [c, tint(c, 1.15), tint(c, .85), c], 7, p, k.R(), DUN44, s=s)
def strohschober(k, p, s=1.):
    """Reisstrohschober um einen Pfahl, oben ein Topf"""
    with k.at(p, 0, s): lat(k, [(.32, 0), (.4, .25), (.34, .6), (.16, .92), (.05, 1.05)], [0xc2a052, 0xd8ba6a, 0xcbab5c, 0xb89648], 10, jit=.1); k.rod(HOZ, (0, 1.0, 0), (0, 1.2, 0), .025, 4); lat(k, [(.05, 1.12), (.07, 1.18), (.03, 1.24)], 0x9a5a3a, 7)
def zaun44(k, a, b, h=.42, spitz=False, dicht=.13):
    """Bambuszaun, spitz = angeschrägte Palisade"""
    L = math.dist(a, b); n = max(2, round(L / dicht)); f = lambda t, y: (a[0] + (b[0] - a[0]) * t, y, a[1] + (b[1] - a[1]) * t)
    for i in range(n + 1):
        q = h * k.R(.93, 1.08); c = mix(BAM, BAM2, k.R()); k.rod(c, f(i / n, 0), f(i / n, q), .042 if spitz else .026, 5 if spitz else 4); spitz and k.cone(BAM3, f(i / n, q), .042, .1, 5)
    for y in (.38, .78): k.rod(BAM3, f(0, h * y), f(1, h * y), .02, 4)
def lampe44(k, p, h=.9, r=1):
    """Bambusmast mit runder Seidenlampe"""
    x, y, z = p; k.tube(BAM2, [p, (x, y + h * .8, z), (x + r * .12, y + h, z), (x + r * .24, y + h * .97, z)], .02, 4); ball44(k, (x + r * .24, y + h * .97 - .28, z), 1.)
def ball44(k, p, s=1., c=T):
    with k.at(p, 0, s): lat(k, [(.03, 0), (.09, .055)], c, 8, cap=False); lat(k, [(.09, .055), (.105, .11), (.09, .165)], E.GL, 8, cap=False, m='g'); lat(k, [(.09, .165), (.03, .22)], c, 8, cap=EIS44); k.cone(ROT44, (0, 0, 0), .02, -.12, 4); k.rod(EIS44, (0, .21, 0), (0, .28, 0), .008, 3)
def korbboot(k, p, s=1., ry=0, last_=True):
    """Thúng: rundes geflochtenes Boot, mit Harz gedichtet"""
    with k.at(p, ry, s): lat(k, [(.12, 0), (.3, .06), (.4, .2), (.42, .27)], [0x6a4a30, 0x7d5a3a, 0xa8854e], 12, cap=False); lat(k, [(.42, .27), (.39, .275), (.37, .19), (.28, .1)], [BAM3, BAM, 0xb8965a], 12, cap=0xa8854e); bx(k, HOZ2, (0, .19, 0), (.72, .03, .12)); last_ and [korb(k, (x, .1, z), .85, c) for x, z, c in ((.12, .17, 0x9ab4c0), (-.13, -.17, 0xd9c23a))]
def hebenetz(k, p, ry=0, s=1.):
    """Großes Hebenetz (vó) an Bambusbögen; +z zeigt aufs Wasser"""
    with k.at(p, ry, s):
        A = (0, 1.25, .75); [k.rod(BAM2, (q * .22, 0, -.2), A, .026, 5) for q in (1, -1)]; k.rod(BAM2, (0, .0, -.75), A, .02, 4); E_ = [(x * .55, .5, .75 + z * .55) for x, z in ((1, 1), (-1, 1), (-1, -1), (1, -1))]; [k.tube(BAM, [A, ((A[0] + q[0]) / 2, 1.13, (A[2] + q[2]) / 2), q], .014, 4) for q in E_]; M = (0, .3, .75)
        for i in range(4): a, b = E_[i], E_[(i + 1) % 4]; [k.rod(0xd9cda4, tuple(V3(a).lerp(V3(b), t)), tuple(V3(M).lerp(V3(a).lerp(V3(b), t), .12)), .007, 3) for t in (0, .25, .5, .75)]; [k.rod(0xd9cda4, tuple(V3(M).lerp(V3(a), u)), tuple(V3(M).lerp(V3(b), u)), .007, 3) for u in (.35, .7, 1.)]
def stele44(k, p, s=1., ry=0):
    """Steinschildkröte mit Inschriftstein (Literaturtempel)"""
    with k.at(p, ry, s): k.blob(0x8f8f84, (0, .09, 0), (.19, .1, .24), 1, .03); k.ball(0xa3a296, (0, .13, .27), (.065, .06, .08), 0); [k.ball(0x8f8f84, (x * .16, .04, z * .15), (.06, .045, .07), 0) for x in (1, -1) for z in (1, -1)]; bx(k, 0xa8a69a, (0, .16, -.02), (.3, .52, .08)); lat(k, [(.15, -.04), (.15, .04)], 0xa8a69a, 10, (0, .68, -.02), rx=PI / 2); [disc(k, 0xb8b6a8, (0, .68, .022), .1, 8)]; [qd(k, 0x6a685e, (0, .24 + i * .085, .023), (.2, .02)) for i in range(5)]; E.ori(k, [(math.sin(i / 10 * TAU) * .15, .68 + math.cos(i / 10 * TAU) * .15, -.061) for i in range(10)], 0xa8a69a, (0, 0, -1))
def banyan(k, p, s=1.):
    """Banyanbaum: breite Krone, Luftwurzeln, Bänder in Spielerfarbe um den Stamm"""
    with k.at(p, k.R(0, 6), s):
        k.tube(0x7a6450, [(0, -.03, 0), (.03, .4, 0), (0, .85, .02)], [.2, .13, .12], 7); [k.tube(0x7a6450, [(math.sin(a) * .26, -.03, math.cos(a) * .26), (math.sin(a) * .13, .28, math.cos(a) * .13), (0, .6, 0)], [.05, .06, .06], 4) for a in (.3, 1.8, 3.2, 4.8)]; [k.rod(0x7a6450, (0, .7, 0), (math.sin(a) * .45, 1.05, math.cos(a) * .45), .055, 5, .5) for a in (.2, 1.5, 2.7, 4., 5.2)]; [k.rod(0x9a8468, (math.sin(a) * .42, 1.0, math.cos(a) * .42), (math.sin(a) * .4, .0, math.cos(a) * .4), .013, 3) for a in (.4, 1.3, 2.4, 3.9, 5.)]
        [k.blob(mix(0x4f7f3a, 0x7aa24a, k.R()), (math.sin(a) * r, y, math.cos(a) * r), (q, q * .62, q), 1 if q > .33 else 0, .13) for a, r, y, q in ((.2, .45, 1.15, .32), (1.5, .48, 1.1, .3), (2.7, .45, 1.18, .32), (4., .47, 1.12, .3), (5.2, .45, 1.16, .32), (0, 0, 1.35, .42))]; lat(k, [(.155, .3), (.142, .4)], T, 7, cap=False)
def spiesse(k, p, ry=0, w=.7, n=5):
    """Waffenbock: Speere mit Quaste, gebogene Glefen"""
    with k.at(p, ry):
        [k.beam(EIS45, (e * w / 2, 0, q * .13), (e * w / 2, .55, 0), .045, .045, 0) for e in (1, -1) for q in (1, -1)]; [bx(k, HOZ, (0, y, 0), (w + .1, .05, .06)) for y in (.2, .5)]
        for i in range(n): x = -w / 2 + w * (i + .5) / n; k.rod(BAM2, (x, .02, .06), (x, .95, 0), .015, 4); k.cone(ROT44, (x, .84, .0), .035, .09, 5); k.cone(0xd0d6db, (x, .95, 0), .024, .18, 4) if i % 2 else E.zwei(k, [(x - .012, .95, 0), (x + .02, .95, 0), (x + .06, 1.1, 0), (x + .03, 1.26, 0), (x + .01, 1.1, 0)], 0xd0d6db)
def armbruste(k, p, ry=0, n=3):
    """Gestell mit hängenden Nỏ-Armbrüsten und Bolzenköcher"""
    with k.at(p, ry):
        w = n * .32; [k.rod(BAM2, (e * w / 2, 0, 0), (e * w / 2, .8, 0), .026, 5) for e in (1, -1)]; k.rod(BAM, (-w / 2 - .06, .76, 0), (w / 2 + .06, .76, 0), .022, 5)
        for i in range(n): x = -w / 2 + w * (i + .5) / n; bx(k, HOZ, (x, .3, .03), (.035, .44, .04)); k.tube(0xb98a3a, [(x - .14, .56, .06), (x - .07, .65, .05), (x, .67, .05), (x + .07, .65, .05), (x + .14, .56, .06)], .014, 4); k.rod(0xf2ede0, (x - .14, .56, .06), (x + .14, .56, .06), .005, 3)
        lat(k, [(.05, 0), (.06, .26)], T, 7, (w / 2 + .14, 0, .05), cap=DUN44); [k.rod(BAM3, (w / 2 + .14 + a, .2, .05 + b), (w / 2 + .14 + a * 1.5, .36, .05 + b), .008, 3) for a, b in ((.02, 0), (-.02, .02), (0, -.02))]
def pfaehle(k, p, n=5, ry=0, s=1.):
    """Bündel eisenbeschlagener Pfähle vom Bạch Đằng"""
    with k.at(p, ry, s):
        for i in range(n): x = (i - (n - 1) / 2) * .13; y = .07 + (i % 2) * .1; k.rod(mix(HOZ, EIS45, k.R()), (x, y, -.5), (x, y, .4), .05, 6); k.cone(IRON, (x, y, .4), .055, .22, 6, (PI / 2, 0, 0))
        [bx(k, ROPE, (0, 0, z), (n * .13 + .04, .23, .035)) for z in (-.3, .2)]
def puppe44(k, p, ry=0):
    """Übungspuppe: Strohleib mit Wams in Spielerfarbe, Kegelhut, Rundschild aus Rattan"""
    with k.at(p, ry): k.rod(HOZ, (0, 0, 0), (0, .72, 0), .03, 4); lat(k, [(.1, .18), (.13, .3)], 0xcbab5c, 7, cap=False); lat(k, [(.135, .28), (.13, .5), (.06, .56)], T, 7, cap=0xb89648); k.rod(BAM2, (-.26, .46, 0), (.26, .46, 0), .022, 4); k.ball(0xd8ba6a, (0, .63, 0), .08, 0); non(k, (0, .67, 0), .16); rng(k, BAM, (-.24, .4, .03), .12, .03, 9)
def elefant44(k, p, ry=0, s=1.):
    """Kriegselefant mit Decke in Spielerfarbe und offenem Sattelkorb"""
    c = 0x7c7672
    with k.at(p, ry, s):
        [lat(k, [(.1, 0), (.085, .1), (.1, .4)], tint(c, .9), 7, (x, 0, z), cap=False) for x in (.17, -.17) for z in (.27, -.28)]; k.blob(c, (0, .62, 0), (.29, .3, .46), 1, .02); k.blob(c, (0, .78, .46), (.19, .21, .19), 1, .02); k.tube(c, [(0, .72, .58), (0, .5, .72), (0, .25, .72), (0, .14, .82)], [.085, .06, .045, .03], 6)
        for q in (1, -1): E.zwei(k, [(q * .15, .9, .44), (q * .36, .92, .36), (q * .4, .7, .34), (q * .27, .56, .4), (q * .16, .66, .46)], tint(c, .92)); k.tube(0xf2ead8, [(q * .08, .66, .6), (q * .11, .53, .76), (q * .09, .56, .92)], [.03, .024, .006], 5); k.ball(DUN44, (q * .15, .82, .6), .02, 0)
        P = [(-.33, .42), (-.31, .75), (-.17, .93), (.17, .93), (.31, .75), (.33, .42)]; [E.zwei(k, [(P[i][0], P[i][1], -.26), (P[i][0], P[i][1], .24), (P[i + 1][0], P[i + 1][1], .24), (P[i + 1][0], P[i + 1][1], -.26)], T) for i in range(5)]; [bx(k, GOLD44, (q * .335, .4, 0), (.02, .06, .5)) for q in (1, -1)]; bx(k, HOZ, (0, .93, 0), (.34, .05, .42)); [bx(k, ROT44, (0, .98, z), (.34, .13, .03)) for z in (.2, -.2)]; [bx(k, ROT44, (q * .16, .98, 0), (.03, .13, .4)) for q in (1, -1)]; E.ori(k, [(-.1, .99, .6), (.1, .99, .6), (.06, .8, .665), (-.06, .8, .665)], T, (0, .5, 1)); k.rod(c, (0, .7, -.44), (0, .35, -.5), .02, 4)
def torpfeiler(k, p, h=1.35, s=1.):
    """Schmuckpfeiler am Hofeingang (trụ biểu): gekalkter Schaft mit Feld in Spielerfarbe, Laternenkopf, Lotosknospe"""
    with k.at(p, 0, s):
        bx(k, LAT, (0, 0, 0), (.3, .16, .3)); bx(k, KALK44, (0, .16, 0), (.2, h - .5, .2)); qd(k, T, (0, .28, .104), (.11, h - .75))
        with k.at((0, 0, 0), PI): qd(k, T, (0, .28, .104), (.11, h - .75))
        y = h - .34; bx(k, ZG45, (0, y, 0), (.3, .05, .3)); bx(k, KALK44, (0, y + .05, 0), (.22, .16, .22)); bx(k, ZG45, (0, y + .21, 0), (.3, .045, .3)); [k.cone(ZG45, (x * .13, y + .25, z * .13), .03, .09, 4) for x in (1, -1) for z in (1, -1)]; lat(k, [(.05, y + .25), (.09, y + .32), (.07, y + .4), (0, y + .52)], [GOLD44, KALK44, KALK44], 7)
def seitenhaus(k, p, L, d=.7, h=.62, ry=0, vorn='cbc', rh=.55, over=.24, zier=0):
    """Niedriges Nebenhaus mit Ziegeldach"""
    with k.at(p, ry): latm(k, (0, 0, 0), L + .12, .1, d + .12, 0, 1, .01); bau44(k, (0, .1, 0), L, d, h, vorn, 'b', 'cb'); dv(k, (0, .1 + h, 0), L, d, rh, over, zier=zier, lift=.17, dao=.18, fs=.8)
# ====================================================================== Haupthallen
def hall_0_44(k):                                                       # Lager: Langhaus des Dorfältesten auf Pfählen, Reisspeicher, Bambushecke, Nassfeld mit Büffel, Bronzetrommel
    bod(k, 5.85, 5.85, ERD44); pfahlhaus(k, (-.15, 0, -1.5), 3.5, 1.25, .66, 1.2, .55, 'mvmvm', 'mm', 'mjmjm', over=.34, laube=.5)
    pfahlhaus(k, (-2.0, 0, .85), 1.15, .85, .48, .62, .42, 'mv', 'm', 'mm', PI / 2, laube=.2, over=.22); reis44(k, (1.65, 0, 1.45), 1.9, 1.5, 0, 1); bueffel(k, (1.6, .06, 1.15), -.7, 1.0, True); trommel44(k, (.15, .04, .45), .3); feuerstelle(k, (-.55, 0, .95))
    zaun44(k, (-2.65, 2.4), (-.75, 2.4), .5); zaun44(k, (-2.7, -2.4), (-2.7, 0.0), .5); [co(k, (e * .62 - .05, 0, 2.35), 1.95, .62, r=e) for e in (1, -1)]; bambushain(k, (2.35, 0, -1.9), 8, 1.9); bambushain(k, (2.5, 0, -.6), 5, 1.6); banane(k, (2.05, 0, -.35), 1.0); betel(k, (-2.5, 0, -2.4), 2.2); betel(k, (2.6, 0, .35), 1.9)
    [krug44(k, (x, 0, z), s) for x, z, s in ((-1.25, .1, 1.0), (-1.0, .25, .8))]; strohschober(k, (-1.3, 0, 1.8), .8); leut(k, (.35, 0, 1.15), .4, T); leut(k, (-.45, 0, 1.6), -2.5, 0x6a4a3a); k.mark('spots', (0, 0, 2.2), PI)
def hall_1_44(k):                                                       # Dorf: Dinh auf Laterit, Lotosteich, Schmuckpfeiler, Nebenhaus, Banyanbaum, Trommel
    bod(k, 5.85, 5.85, ERD44); sock(k, (0, 0, -1.3), 4.3, 2.4, .24, (0,), .9, 2); dinh(k, (0, .24, -1.35), 3.7, 1.75, .8, 1.36, .22, 6, 'cGvGc', 'cbc', 'cbbbc', .46, 2, .34)
    teich44(k, (0, 0, 1.25), 1.7, 1.05, n=8); seitenhaus(k, (-2.2, 0, 1.05), 1.7, .72, .62, PI / 2, 'cvc'); banyan(k, (2.05, 0, 1.0), .95); pauke(k, (1.35, 0, .3), 1.05, -.4); [torpfeiler(k, (e * .68, 0, 2.45), 1.5) for e in (1, -1)]; [torpfeiler(k, (e * 1.3, 0, 2.45), 1.0) for e in (1, -1)]
    for e in (1, -1): latm(k, (e * 2.05, 0, 2.45), 1.2, .5, .18, 0, 2, .01); bx(k, MUI['g'], (e * 2.05, .5, 2.45), (1.24, .06, .24)); co(k, (e * 2.45, 0, .05), 2.1, .68, r=-e)
    betel(k, (-2.55, 0, -2.45), 2.3); banane(k, (2.55, 0, -2.4), .85, False); trommel44(k, (-1.25, 0, .3), .26); leut(k, (.95, 0, 1.95), 2.6, T); k.mark('spots', (0, 0, 2.75), PI)
def hall_2_44(k):                                                       # Stadt: Palast von Thăng Long: zweistufige Halle auf doppelter Terrasse mit Drachentreppe, Wandelgänge, Lotosbecken, Räucherkessel
    bod(k, 5.9, 5.9, ERD44); pfl(k, (0, 0, 1.2), 1.7, 2.7, 0xc98a62, 0xb5704c, .4); latm(k, (0, 0, -1.35), 5.0, .26, 2.75, 0, 1, .03); bx(k, ZG45, (0, .26, -1.35), (4.98, .04, 2.72)); sock(k, (0, .3, -1.4), 4.2, 2.15, .28, (), 1.0, 2)
    [stu(k, (x, 0, .0), .62 if x == 0 else .5, 4, .13, .145, LAT3) for x in (-.72, 0, .72)]
    for x in (-1.04, -.36, .36, 1.04): k.tube(JADE44, [(x, .66, -.22), (x, .56, .02), (x, .38, .26), (x, .16, .5), (x, .2, .62), (x, .34, .66)], [.03, .06, .065, .065, .06, .05], 5); k.blob(JADE44, (x, .37, .73), (.06, .06, .1), 0, 0); [k.cone(GOLD44, (x, y, z), .028, .09, 3, (-.6, 0, 0)) for y, z in ((.6, .02), (.42, .26), (.4, .66))]
    with k.at((0, .58, -1.42)):
        X = [-1.75 + i * .7 for i in range(6)]; [saul(k, (x, 0, z), 1.03, .06, ROT44, z > 0) for x in X for z in (-.8, .8)]; [saul(k, (e * 1.75, 0, 0), 1.03, .06, ROT44) for e in (1, -1)]; bau44(k, (0, 0, -.05), 2.95, 1.05, .96, 'cGGvGGc', 'cGc', 'cbbbc', brett=False); [gel44(k, a, b, .8, 0, .17, 0, GOLD44) for a, b in ((-1.75, -1.05), (1.05, 1.75))]
        bx(k, EIS44, (0, .94, 0), (3.62, .1, 1.72)); bx(k, T, (0, .96, 0), (3.65, .06, 1.75)); [bx(k, GOLD44 if i % 2 else ROT44, (-1.75 + 3.5 * (i + .5) / 11, .84, .8), (.17, .1, .03)) for i in range(11)]
        dkranz(k, (0, 1.04, 0), 3.5, 1.6, 2.35, .85, .52, .44, .28); bau44(k, (0, 1.48, 0), 2.2, .75, .62, 'CGCGC', 'C', 'CCC'); dv(k, (0, 2.1, 0), 2.25, .8, .95, .34, zier=2, lift=.32, dao=.32)
    for e in (1, -1):
        latm(k, (e * 2.42, 0, 1.0), .75, .12, 2.5, 0, 1, .01); [saul(k, (e * 2.14, .1, -.1 + i * .56), .7, .042, ROT44, stein=False) for i in range(5)]; bau44(k, (e * 2.62, .12, 1.02), .28, 2.3, .66, 'b', 'cCcCc', 'b', brett=False); bx(k, T, (e * 2.4, .72, 1.02), (.56, .07, 2.36)); dv(k, (e * 2.42, .8, 1.02), 2.35, .5, .46, .2, PI / 2, lift=.15, dao=.18, fs=.75, n=3)
        teich44(k, (e * 1.4, 0, 1.35), .85, 1.0, n=4); torpfeiler(k, (e * .72, 0, 2.6), 1.7); torpfeiler(k, (e * 1.5, 0, 2.6), 1.15); co(k, (e * 2.05, .28, -.12), 2.35, .74, r=-e); lat(k, [(.1, 0), (.17, .08), (.18, .2), (.15, .26)], BRO, 9, (e * 1.55, .58, -.42), cap=EMBER); k.mark('smoke', (e * 1.55, .95, -.42)); leut(k, (e * .45, .05, 1.75), PI, T, False); betel(k, (e * 2.7, 0, -2.6), 2.4)
    k.mark('spots', (0, 0, 2.8), PI)
# ====================================================================== Wohnhäuser
def fhome_44_0(k):                                                      # a: Pfahlhaus aus Bambus, Krüge, Bananenstaude
    bod(k, 2.85, 2.85, ERD44); pfahlhaus(k, (-.15, 0, -.65), 1.65, .85, .52, .72, .45, 'mv', 'm', 'mj', over=.24, laube=.3); banane(k, (1.0, 0, .35), .8); [krug44(k, (x, 0, z), s) for x, z, s in ((-1.1, .35, .9), (-.88, .5, .7))]; zaun44(k, (-1.25, 1.2), (-.2, 1.2), .36); co(k, (1.1, 0, 1.05), 1.35, .4, zack=False); leut(k, (.45, 0, .95), .3, T, s=.9)
def fhome_44_0_b(k):                                                    # b: Bauernhaus aus Lehm mit tiefem Palmdach am Nassfeld, Strohschober
    bod(k, 2.85, 2.85, ERD44); bx(k, LAT2, (.15, 0, -.72), (2.0, .1, 1.1)); bau44(k, (.15, .1, -.8), 1.75, .75, .56, 'cvj', 'w', 'cc', OCKER2, 0, HOZ, brett=False); [k.rod(BAM2, (.15 + x, .08, -.22), (.15 + x, .6, -.22), .028, 5) for x in (-.85, -.3, .3, .85)]; dv(k, (.15, .64, -.72), 1.8, 1.0, .8, .24, S=PALM, n=5)
    reis44(k, (.3, 0, .85), 1.7, .8); strohschober(k, (-1.0, 0, .3), .66); banane(k, (-1.1, 0, -1.05), .7, False); co(k, (-1.15, 0, 1.05), 1.3, .4, zack=False)
def fhome_44_0_c(k):                                                    # c: Fischerhütte auf Pfählen über dem Teich, Korbboot, Netz
    bod(k, 2.85, 2.85, ERD44); teich44(k, (.3, 0, .45), 1.75, 1.35, ERD44, 3, .09); pfahlhaus(k, (.3, 0, -.55), 1.45, .75, .48, .64, .55, 'vm', 'j', 'mm', over=.22, laube=.34, leiter=False); ladder(k, (-.72, 0, -.35), (-.42, .55, -.35), .26); korbboot(k, (.65, .04, .8), .62, .4); [k.rod(BAM2, (-1.15, 0, z), (-1.15, .85, z), .024, 4) for z in (-.3, .6)]; k.rod(BAM, (-1.15, .8, -.35), (-1.15, .8, .65), .018, 4); [k.blob(mix(0xb8b09a, 0x8f9aa0, k.R()), (-1.15, .7, -.18 + i * .13), (.018, .085, .035), 0, .05) for i in range(6)]
    betel(k, (1.2, 0, -1.15), 1.6); co(k, (-1.15, 0, 1.1), 1.25, .4, zack=False)
def fhome_44_1(k):                                                      # a: Holzhaus mit drei Jochen und Ziegeldach, Areka und Krüge
    bod(k, 2.9, 2.9, ERD44); sock(k, (0, 0, -.7), 2.35, 1.25, .16, (0,), .6, 2); bau44(k, (0, .16, -.82), 2.0, .8, .62, 'cvGc', 'b', 'cbc'); [saul(k, (x, .16, -.2), .62, .04) for x in (-1.0, -.35, .35, 1.0)]; bx(k, T, (0, .73, -.2), (2.12, .06, .06)); dv(k, (0, .8, -.7), 2.05, 1.05, .92, .28, lift=.2, dao=.2, fs=.85)
    betel(k, (-1.2, 0, .1), 1.7); [krug44(k, (x, 0, z), s) for x, z, s in ((1.1, .15, .95), (1.15, .45, .75))]; beet(k, (.75, 0, .95), .9, .5, 4, 0, (0x7fae4a, 0xc8402e, 0x5f9440), LAT2); lampe44(k, (-.55, 0, .55), .85); co(k, (-1.15, 0, 1.05), 1.45, .44)
def fhome_44_1_b(k):                                                    # b: Töpferei von Bát Tràng: Ziegelhaus, bauchiger Brennofen, Gefäße im Regal
    bod(k, 2.9, 2.9, ERD44); latm(k, (-.35, 0, -.8), 1.85, .1, 1.0, 0, 1, .01); bau44(k, (-.35, .1, -.82), 1.7, .8, .62, 'cvc', 'bb', 'cc', ZG44); dv(k, (-.35, .72, -.82), 1.7, .8, .74, .26, lift=.18, dao=.18, fs=.8)
    with k.at((.85, 0, .1), -.25): k.blob(ZG44, (0, .1, 0), (.36, .42, .42), 1, .05); k.blob(ZG45, (0, .06, -.48), (.28, .34, .3), 1, .05); bx(k, DUN44, (0, .04, .38), (.22, .24, .06)); k.ball(EMBER, (0, .12, .42), .07, 0, m='g'); k.mark('fire', (0, .12, .44)); k.cyl(ZG45, (0, .36, -.55), .09, .42, 7, .8); k.mark('smoke', (0, .86, -.55))
    [bx(k, HOZ2, (-.75, y, .35), (.95, .04, .26)) for y in (.0, .3)]; [bx(k, EIS45, (-.75 + e * .46, 0, .35), (.05, .55, .26)) for e in (1, -1)]; [lat(k, [(.04, 0), (.075, .07), (.06, .14), (.035, .17), (.045, .2)], [0xf0ede0, 0x3f6a9a, 0xf0ede0, 0xf0ede0], 7, (-1.1 + i * .175, y + .04, .35), cap=DUN44) for y in (0, .3) for i in range(5)]; [krug44(k, (-1.1 + i * .3, 0, 1.0), .75) for i in range(3)]; co(k, (1.15, 0, 1.1), 1.4, .42, zack=False)
def fhome_44_1_c(k):                                                    # c: Seidenweberei: Haus mit Bambuslaube, Webstuhl, Seidentücher auf der Leine
    bod(k, 2.9, 2.9, ERD44); latm(k, (0, 0, -.85), 2.35, .1, .95, 0, 1, .01); bau44(k, (0, .1, -.9), 2.1, .72, .6, 'cvjc', 'c', 'cbc', OCKER2); dv(k, (0, .7, -.9), 2.1, .72, .7, .26, lift=.18, dao=.18, fs=.8)
    with k.at((-.65, 0, .25)): [k.rod(BAM2, (x, 0, z), (x, .8, z), .028, 5) for x in (-.5, .5) for z in (-.3, .3)]; dv(k, (0, .8, 0), 1.0, .6, .3, .14, S=PALM, n=3); [k.beam(HOZ, (e * .26, 0, -.18), (e * .26, .42, -.18), .04, .04, 0) for e in (1, -1)]; [k.rod(HOZ2, (-.3, y, z), (.3, y, z), .025, 4) for y, z in ((.4, -.18), (.24, .24))]; E.zwei(k, [(-.2, .4, -.18), (.2, .4, -.18), (.2, .25, .24), (-.2, .25, .24)], T)
    [k.rod(BAM2, (x, 0, .75), (x, .95, .75), .022, 4) for x in (.1, 1.2)]; k.rod(BAM, (.05, .92, .75), (1.25, .92, .75), .016, 4); [E.zwei(k, [(.18 + i * .25, .3 + .06 * (i % 2), .8), (.4 + i * .25, .3 + .06 * (i % 2), .8), (.4 + i * .25, .92, .755), (.18 + i * .25, .92, .755)], c) for i, c in enumerate((T, GOLD44, T, ROT44))]; [k.blob(0x6f9a48, (x, .3, .1), (.22, .3, .22), 0, .12) for x in (.95,)]; k.rod(HOZ, (.95, 0, .1), (.95, .3, .1), .04, 4); co(k, (-1.2, 0, 1.1), 1.4, .42, zack=False)
def fhome_44_2(k):                                                      # a: Mandarinenhaus: Laubenhaus mit Drachenfirst, Lotosbecken, Pfeilertor
    bod(k, 2.95, 2.95, ERD44); sock(k, (0, 0, -.75), 2.6, 1.35, .22, (0,), .6, 2); dinh(k, (0, .22, -.78), 2.2, 1.02, .62, .98, .06, 5, 'cGvGc', 'c', 'cbc', .3, 1, .24, .17, .8, False, .24, .7); teich44(k, (.75, 0, .55), .75, .6, n=4); banane(k, (-1.15, 0, .35), .62, False); [torpfeiler(k, (e * .42 - .25, 0, 1.25), 1.05, .8) for e in (1, -1)]; [(latm(k, (x, 0, 1.25), .5 if x > 0 else .42, .36, .13, 0, 2, .01), bx(k, MUI['g'], (x, .36, 1.25), (.54 if x > 0 else .46, .045, .17))) for x in (.62, -1.05)]; co(k, (1.2, 0, 1.12), 1.6, .48)
def fhome_44_2_b(k):                                                    # b: Röhrenhaus der Händler (nhà ống): schmal, zwei Geschosse, Laden, Laternen
    bod(k, 2.95, 2.95, ERD44); latm(k, (0, 0, -.55), 2.35, .12, 1.65, 0, 1, .01)
    for x, h, c, a in ((-.56, 1.25, OCKER, 1), (.56, 1.02, ZG44, 0)):
        bau44(k, (x, .12, -.6), 1.05, 1.4, .62, 'vj' if a else 'ov', 'cb', 'bc', c); bx(k, EIS45, (x, .74, -.55), (1.12, .05, 1.52)); bau44(k, (x, .79, -.7), 1.0, 1.15, h - .74, 'CC' if a else 'GG', 'c', 'C', c); gel44(k, x - .5, x + .5, .18, .79, .16); dv(k, (x, .05 + h, -.62), 1.35, .98, .62, .16, PI / 2, gi=0, n=3, fs=.7, band=True)
    [ball44(k, (x, .5, .28), 1.0) for x in (-.85, -.3, .3, .85)]; bx(k, HOZ2, (-.6, 0, .75), (.9, .24, .3)); [k.rod(c, (-.95 + i * .17, .28, .63), (-.95 + i * .17, .28, .87), .045, 7, m='t' if c is T else 'v') for i, c in enumerate((T, KALK44, ROT44, GOLD44, T))]; [korb(k, (.5 + i * .27, 0, .8), 1.0, c) for i, c in enumerate((0xd9802e, 0x7faa48, 0xd2321e))]; co(k, (-1.2, 0, 1.15), 1.65, .48); leut(k, (.1, 0, 1.0), PI, T, s=.9)
def fhome_44_2_c(k):                                                    # c: Gartenhaus von Huế: Winkelhof mit Schirmwand, Teich und Betelpalmen
    bod(k, 2.95, 2.95, ERD44); sock(k, (-.2, 0, -.85), 2.3, 1.05, .16, (0,), .5, 2); bau44(k, (-.2, .16, -.9), 2.0, .8, .64, 'cGvc', 'c', 'cbc'); dv(k, (-.2, .8, -.9), 2.0, .8, .86, .3, zier=1, lift=.2, dao=.22, fs=.8); seitenhaus(k, (.95, 0, .3), 1.1, .6, .55, -PI / 2, 'cv', .46, .2)
    latm(k, (-.45, 0, 1.0), .95, .1, .22, 0, 1, .01); bx(k, KALK44, (-.45, .1, 1.0), (.85, .5, .1)); [(E.ori(k, [(-.45 + math.cos(i / 10 * TAU) * .19, .35 + math.sin(i / 10 * TAU) * .19, 1.0 + e * .056) for i in range(10)], T, (0, 0, e)), E.ori(k, [(-.45 + math.cos(i / 10 * TAU) * .09, .35 + math.sin(i / 10 * TAU) * .09, 1.0 + e * .062) for i in range(10)], GOLD44, (0, 0, e))) for e in (1, -1)]; bx(k, MUI['c'], (-.45, .6, 1.0), (1.0, .06, .22)); bx(k, MUI['g'], (-.45, .66, 1.0), (.8, .05, .08)); teich44(k, (-.45, 0, .42), .75, .5, n=4); [betel(k, (x, 0, z), h) for x, z, h in ((-1.25, -.1, 1.75), (-1.15, .75, 1.5))]; co(k, (1.2, 0, 1.15), 1.6, .48)
# ====================================================================== Volksbau: Wasserpuppentheater
def uniq_44(k):                                                         # Wasserpuppentheater (Thủy đình): zweistufiger Pavillon am ummauerten Teich, Bambusvorhang, Drachen speien Wasser, Bauern, Büffel und Tänzerinnen auf dem Wasser, Zuschauer
    bod(k, 4.45, 4.45, ERD44, 22); W, D = 3.9, 2.75; zc = .62
    with k.at((0, 0, zc)):
        bx(k, 0x3f7f70, (0, 0, -.1), (W - .1, .17, D + .3)); qz(k, 0x63a78e, (0, .175, .05), (W * .82, D * .7)); [latm(k, (e * W / 2, 0, -.05), .2, .3, D + .1, 0, 2, .01, seiten=(1, 3)) for e in (1, -1)]; [latm(k, (e * (W / 4 + .28), 0, D / 2), W / 2 - .46, .3, .2, 0, 2, .01) for e in (1, -1)]; bx(k, LAT2, (0, 0, D / 2), (1.1, .2, .2)); [bx(k, ZG45, (e * W / 2, .3, -.05), (.26, .04, D + .16)) for e in (1, -1)]; [bx(k, ZG45, (e * (W / 4 + .28), .3, D / 2), (W / 2 - .42, .04, .26)) for e in (1, -1)]
    with k.at((0, 0, -1.25)):                                           # Pavillon mit Vorhang, dahinter stehen die Spieler im Wasser
        latm(k, (0, 0, -.1), 2.7, .34, 1.4, 0, 2, .02); bx(k, ZG45, (0, .34, -.1), (2.74, .05, 1.44)); X = [-1.15, -.42, .42, 1.15]; [saul(k, (x, .39, z), .84, .055, ROT44, z > 0) for x in X for z in (-.7, .45)]; [saul(k, (e * 1.15, .39, -.12), .84, .055, ROT44) for e in (1, -1)]
        [E.zwei(k, [(a, .3 + .02 * (i % 2), .5), (b, .3 + .02 * (i % 2), .5), (b, .92, .47), (a, .92, .47)], c) for i in range(10) for a, b in [(-1.1 + 2.2 * i / 10, -1.1 + 2.2 * (i + 1) / 10)] for c in [(T, BAM3)[i % 2]]]; k.rod(BAM2, (-1.15, .92, .48), (1.15, .92, .48), .03, 5); bau44(k, (0, .39, -.38), 1.9, .5, .8, 'bbb', 'b', 'cvc', brett=False)
        bx(k, EIS44, (0, 1.17, -.12), (2.44, .1, 1.28)); bx(k, T, (0, 1.19, -.12), (2.47, .06, 1.31)); [bx(k, GOLD44 if i % 2 else ROT44, (-1.05 + i * .3, 1.05, .46), (.15, .11, .03)) for i in range(8)]; dkranz(k, (0, 1.27, -.12), 2.3, 1.15, 1.45, .6, .46, .4, .28, dao=.26); bau44(k, (0, 1.64, -.12), 1.35, .5, .36, 'GGG', 'C', 'CC'); dv(k, (0, 2.0, -.12), 1.4, .55, .78, .34, zier=2, lift=.3, dao=.3, fs=.85)
    for e in (1, -1):                                                   # Seitenlauben der Musiker
        with k.at((e * 1.75, 0, -1.35)): latm(k, (0, 0, 0), .8, .34, 1.1, 0, 2, .02); [saul(k, (x * .3, .34, z * .42), .6, .035, ROT44, stein=False) for x in (1, -1) for z in (1, -1)]; dv(k, (0, .95, 0), .84, .6, .46, .2, PI / 2, lift=.18, dao=.2, fs=.6, n=3); leut(k, (0, .34, -.1), 0, T, False)
        pauke(k, (e * 1.75, .34, -1.02), .62, e * .1); co(k, (e * 2.08, 0, -2.05), 2.3, .6, r=-e)
    Y = .175                                                            # Puppen auf dem Wasser
    for e in (1, -1):
        with k.at((e * .95, Y, .35), e * .5):                           # Drache
            c = GOLD44 if e > 0 else GRUEN44; n = 15; P = [(.05 * math.sin(i * .9), .055 + .125 * math.sin(i / n * 3 * TAU - .4) + .03 * i / n, -.66 + 1.08 * i / n) for i in range(n + 1)]; k.tube(c, P, [.02 + .055 * math.sin(PI * min(1, .1 + i / n * .75)) for i in range(n + 1)], 6); [k.cone(ROT44, (x, y + .06, z), .03, .1, 3) for x, y, z in P if y > .1]
            k.tube(GOLD44 if e > 0 else GRUEN44, [(0, -.03, .42), (0, .22, .5), (0, .34, .62)], [.06, .06, .065], 6); k.blob(GOLD44 if e > 0 else GRUEN44, (0, .37, .72), (.075, .06, .12), 0, 0); k.box(ROT44, (0, .3, .76), (.09, .02, .14), (.2, 0, 0), b=0); [k.rod(ROT44, (q * .04, .42, .64), (q * .08, .54, .52), .014, 3) for q in (1, -1)]; E.zwei(k, [(0, .42, .6), (0, .56, .46), (0, .36, .44), (0, .22, .46)], ROT44); k.tube(0xd8f0f0, [(0, .35, .84), (0, .46, 1.0), (0, .36, 1.16), (0, .06, 1.24)], [.018, .022, .02, .026], 4)
    bueffel(k, (-.25, Y - .1, .95), 1.2, .62, True); bx(k, 0x6a4a30, (-.62, Y, 1.1), (.24, .06, .1)); leut(k, (-.75, Y - .03, 1.12), 1.2, T, True, .62)      # Pflügender Bauer
    for i in range(4): a = -.6 + i * .4; x, z = .55 + math.sin(a) * .5, 1.45 + math.cos(a) * .12; lat(k, [(.07, 0), (.05, .12), (.06, .2), (.035, .26)], [T, ROT44, T], 6, (x, Y, z)); k.ball(0xf0c8a0, (x, Y + .3, z), .042, 0); k.cone(GOLD44, (x, Y + .325, z), .045, .09, 5); [k.rod(GOLD44, (x, Y + .22, z), (x + q * .11, Y + .3, z), .016, 3) for q in (1, -1)]
    korbboot(k, (-1.35, Y - .04, 1.25), .5, .3, False); leut(k, (-1.35, Y + .02, 1.25), .3, ROT44, True, .55); [(k.blob(0xf2ecd8, (x, Y + .03, z), (.035, .035, .06), 0, 0), k.ball(0xf2ecd8, (x, Y + .09, z + .05), .024, 0), k.cone(0xe0872a, (x, Y + .085, z + .07), .011, .04, 3, (PI / 2, 0, 0))) for x, z in ((.1, .3), (.28, .22), (-.05, .15))]; [lotos(k, (x, Y + .008, z), .8, i % 2 == 0) for i, (x, z) in enumerate(((1.4, 1.62), (-1.0, 1.7), (.2, 1.72), (-.35, -.3)))]
    for i in range(13):                                                 # Reis am Ufer: der Teich ist ein geflutetes Feld
        for x, z in ((-1.74, -.42 + i * .17), (1.74, -.42 + i * .17), (-1.58, -.34 + i * .17), (1.58, -.34 + i * .17)): z < 1.75 and [k.cone(mix(0x8fb84a, 0xb9cf62, k.R()), (x + q * .028, Y - .01, z), .026, .17, 3, (q * .1, 0, -q * .28)) for q in (1, -1)]
    [bx(k, HOZ2, (e * .95, 0, 2.12), (.95, .12, .16)) for e in (1, -1)]; [leut(k, (x, .1, 2.12), PI, c, h, .85) for x, c, h in ((-1.25, T, True), (-.95, 0x7a4a38, False), (-.65, T, True), (.65, 0x4a5f7a, True), (.95, T, False), (1.25, OCKER, True))]; k.mark('spots', (0, 0, 2.05), PI)
# ====================================================================== Höfe (3 × 3)
def wachen(k, P): [leut(k, (x, y, z), r, T, h) for x, y, z, r, h in P]
def n44_barracks_0(k):                                                  # Milizhof: Pfahlkaserne, Puppen, Speere, Nỏ-Gestell, Bambuspalisade
    bod(k, 4.45, 4.45, ERD44); pfahlhaus(k, (0, 0, -1.4), 3.2, .95, .56, .85, .5, 'mvmvm', 'm', 'mjmjm', over=.28, laube=.34); sand(k, (0, 0, .75), 2.6, 1.35, 0xc8a878); [puppe44(k, (x, 0, z), r) for x, z, r in ((-.85, .6, .2), (0, .4, 0), (.85, .6, -.2))]; spiesse(k, (-1.75, 0, .1), .4); armbruste(k, (1.7, 0, .1), -.4); pauke(k, (1.75, 0, 1.0), .95, -.5)
    [zaun44(k, a, b, .55, True) for a, b in (((-2.1, 1.9), (-.65, 1.9)), ((.65, 1.9), (2.1, 1.9)))]; [co(k, (e * .62, 0, 1.75), 1.65, .5, r=e) for e in (1, -1)]; wachen(k, ((-.45, 0, 1.15, PI + .2, True), (.45, 0, 1.15, PI - .2, True))); k.mark('spots', (0, 0, 1.45), PI)
def n44_barracks_1(k):                                                  # Kaserne der Palastgarde: lange Halle mit Drachenfirst, Seitenbauten, Exerzierhof mit Pflaster
    bod(k, 4.45, 4.45, ERD44); sock(k, (0, 0, -1.4), 4.0, 1.4, .22, (0,), .8, 2); dinh(k, (0, .22, -1.42), 3.5, 1.02, .66, 1.05, .05, 6, 'cbGvGbc', 'cc', 'cbbbc', .32, 1, .26, .18, .85, False, .26, .9); [seitenhaus(k, (e * 1.78, 0, .4), 1.4, .62, .56, -e * PI / 2, 'cvc', .5, .2) for e in (1, -1)]
    pfl(k, (0, 0, .75), 2.3, 1.9, 0xc98a62, 0xb5704c, .4); spiesse(k, (-.85, 0, -.25), 0, .7, 5); spiesse(k, (.85, 0, -.25), 0, .7, 4); [puppe44(k, (x, 0, .55), 0) for x in (-.75, .75)]; [torpfeiler(k, (e * .6, 0, 1.95), 1.3) for e in (1, -1)]; [(latm(k, (e * 1.4, 0, 1.95), 1.2, .45, .16, 0, 2, .01), bx(k, MUI['g'], (e * 1.4, .45, 1.95), (1.24, .05, .2))) for e in (1, -1)]; [co(k, (e * 1.15, 0, 1.45), 1.8, .55, r=e) for e in (1, -1)]; wachen(k, ((-.3, 0, .3, 0, False), (.3, 0, .3, 0, False), (0, 0, 1.0, PI, False))); k.mark('spots', (0, 0, 1.55), PI)
def n44_range_0(k):                                                     # Armbrustplatz im Bambushain: Scheiben, Schießstand mit Palmdach
    bod(k, 4.45, 4.45, ERD44); [bambushain(k, (x, 0, -1.95), 6, 1.6 + .3 * (i % 2)) for i, x in enumerate((-1.8, -1.05, -.35, .35, 1.05, 1.8))]; [target(k, (x, 0, -1.35), 0, 1.05) for x in (-1.2, 0, 1.2)]
    with k.at((0, 0, .85)): bx(k, LAT2, (0, 0, 0), (2.7, .1, 1.1)); [k.rod(BAM2, (x, .1, z), (x, .9, z), .036, 5) for x in (-1.15, 0, 1.15) for z in (-.4, .4)]; bx(k, T, (0, .82, .42), (2.36, .07, .05)); bx(k, T, (0, .82, -.42), (2.36, .07, .05)); dv(k, (0, .9, 0), 2.3, .82, .7, .26, S=PALM, n=4)
    [bx(k, HOZ2, (x, .1, .4), (.8, .3, .1)) for x in (-.6, .6)]; armbruste(k, (-1.7, 0, .25), .5); wachen(k, ((-.6, .1, .75, PI, True), (.6, .1, .75, PI, True))); korb(k, (1.6, 0, .3), 1.1, None); [k.rod(BAM3, (1.6 + a, .05, .3 + b), (1.6 + a * 2, .42, .3 + b * 2), .01, 3) for a, b in ((.04, 0), (-.03, .03), (0, -.04), (.03, .04))]; [co(k, (e * 2.0, 0, -.35), 1.6, .5, r=-e) for e in (1, -1)]; k.mark('spots', (0, 0, 1.85), PI)
def n44_range_1(k):                                                     # Schützenhalle: offene Säulenhalle mit Ziegeldach, Erdwall, bewegliche Tierscheiben
    bod(k, 4.45, 4.45, ERD44); latm(k, (0, 0, -1.9), 4.0, .75, .45, 0, 3, .05); zaun44(k, (-1.9, -1.9), (1.9, -1.9), 1.25, True, .16); [target(k, (x, 0, -1.4), 0, 1.05) for x in (-1.35, 1.35)]
    with k.at((0, 0, -1.4)): k.blob(0xc07a3a, (0, .36, 0), (.36, .17, .1), 0, 0); k.ball(0xc07a3a, (.36, .48, 0), .11, 0); [k.beam(HOZ, (x, 0, 0), (x, .26, 0), .05, .05, 0) for x in (-.2, .2)]; [bx(k, DUN44, (x, .26, .085), (.03, .2, .03)) for x in (-.2, -.05, .1)]; disc(k, T, (0, .38, .112), .07, 8)
    sock(k, (0, 0, .75), 3.2, 1.45, .2, (0,), .6, 2)
    with k.at((0, .2, .75)): [saul(k, (x, 0, z), .82, .05, band=z > 0) for x in (-1.35, -.45, .45, 1.35) for z in (-.5, .5)]; bx(k, EIS44, (0, .74, 0), (2.85, .09, 1.15)); bx(k, T, (0, .755, 0), (2.88, .055, 1.18)); dv(k, (0, .84, 0), 2.75, 1.05, .98, .34, zier=1, lift=.26, dao=.26, fs=.9); [bx(k, HOZ2, (x, 0, -.4), (.75, .3, .1)) for x in (-.9, 0, .9)]
    armbruste(k, (-.95, .2, .9), 0); armbruste(k, (.95, .2, .9), 0); wachen(k, ((-.9, .2, .1 + .45, PI, False), (0, .2, .55, PI, False))); [co(k, (e * 2.0, 0, 1.0), 1.85, .56, r=-e) for e in (1, -1)]; betel(k, (2.05, 0, -.75), 1.8); k.mark('spots', (0, 0, 1.95), PI)
def n44_stable_0(k):                                                    # Büffelpferch und Ponys: Palmdachstall, Suhle, Zaun
    bod(k, 4.45, 4.45, ERD44); [k.rod(HOZ, (x, 0, z), (x, .85, z), .05, 5) for x in (-1.7, -.57, .57, 1.7) for z in (-1.85, -1.0)]; [k.rod(BAM2, (-1.7, y, -1.85), (1.7, y, -1.85), .03, 4) for y in (.25, .5, .7)]; [k.rod(BAM2, (e * 1.7, y, -1.85), (e * 1.7, y, -1.0), .03, 4) for y in (.25, .5) for e in (1, -1)]; bx(k, T, (0, .77, -.98), (3.45, .08, .05)); bx(k, T, (0, .77, -1.87), (3.45, .08, .05)); dv(k, (0, .86, -1.42), 3.4, .9, .85, .3, S=PALM, n=5)
    [nag(k, p, r, c, .9, True, 0x2a1d16, 'pony') for p, r, c in (((-1.1, 0, -1.35), .1, 0x8a5a34), ((0, 0, -1.35), -.1, 0x4a342a), ((-.95, 0, .35), .7, 0xc9a67a))]; k.blob(0x6a5238, (.85, .0, .5), (.75, .07, .55), 1, .06); bueffel(k, (.8, -.03, .45), -.6, 1.05, True); trough(k, (1.1, 0, -1.3), 0, .7, HOZ); strohschober(k, (-1.65, 0, 1.2), .85)
    [zaun44(k, a, b, .42, False, .2) for a, b in (((-2.05, -.7), (-2.05, 1.85)), ((2.05, -.7), (2.05, 1.85)), ((-2.05, 1.85), (-.6, 1.85)), ((.6, 1.85), (2.05, 1.85)))]; [co(k, (e * .62, 0, 1.75), 1.5, .48, r=e) for e in (-1, 1)]; banane(k, (1.7, 0, 1.3), .7, False); k.mark('spots', (0, 0, 2.0), PI)
def n44_stable_1(k):                                                    # Elefantenstall der Lê: hohe Holzhalle, Kriegselefant, Pferdeboxen
    bod(k, 4.45, 4.45, ERD44); latm(k, (0, 0, -1.4), 4.05, .14, 1.35, 0, 1, .01); bau44(k, (.75, .14, -1.45), 2.1, .95, 1.08, None, 'cb', 'cbc'); boxen(k, (.75, .14, -.975), 3, 1.95, .75, (0x8a5a34, 0x3a2a22, 0xb98a5a), HOZ, HOZ2, DUN44); [saul(k, (x, .14, z), 1.1, .06, band=z > -1) for x in (-1.75, -.42) for z in (-1.9, -.98)]; bx(k, T, (0, 1.14, -.95), (3.6, .07, .07)); bx(k, EIS45, (-1.1, .14, -1.92), (1.3, .5, .06)); dv(k, (0, 1.22, -1.44), 3.6, .98, .95, .28, zier=1, lift=.27, dao=.26, fs=.9)
    elefant44(k, (-.95, 0, .35), .35, 1.0); nag(k, (.95, 0, .45), -.5, 0xe8e0d0, .95, True, 0x9a8a78, 'pony'); hayb(k, (1.8, 0, -.5), .1); hayb(k, (1.75, .22, -.5), .3, .85); [k.tube(0x9ab85a, [(-1.9 + i * .1, .02, -.3), (-1.85 + i * .1, .1, -.1), (-1.9 + i * .1, .06, .1)], .025, 3) for i in range(4)]; trough(k, (1.75, 0, .45), PI / 2, .8, HOZ); [torpfeiler(k, (e * .65, 0, 1.95), 1.2) for e in (1, -1)]; [zaun44(k, (e * .85, 1.95), (e * 2.05, 1.95), .42, False, .2) for e in (1, -1)]; [co(k, (e * 2.0, 0, 1.45), 1.75, .54, r=-e) for e in (1, -1)]; k.mark('spots', (0, 0, 2.0), PI)
def marktstand(k, p, ry=0, w=1.4, c2=BAM3):
    """Marktstand mit gestreiftem Tuchdach auf Bambusstangen"""
    with k.at(p, ry): [k.rod(BAM2, (q * w / 2, 0, z), (q * w / 2, .95 - .16 * (z > 0), z), .026, 4) for q in (1, -1) for z in (-.42, .42)]; n = 6; W = w + .3; [E.zwei(k, [(-W / 2 + i * W / n, .76, .58), (-W / 2 + (i + 1) * W / n, .76, .58), (-W / 2 + (i + 1) * W / n, 1.0, -.52), (-W / 2 + i * W / n, 1.0, -.52)], (T, c2)[i % 2]) for i in range(n)]; bx(k, HOZ2, (0, 0, .08), (w - .1, .26, .5))
def tragejoch(k, p, ry=0, C=(0xd9802e, 0x7faa48)):
    """Händlerin mit Tragejoch und zwei Körben"""
    with k.at(p, ry): leut(k, (0, 0, 0), 0, T); k.tube(BAM, [(-.45, .34, .02), (0, .4, .02), (.45, .34, .02)], .016, 4); [(k.rod(ROPE, (q * .43, .34, .02), (q * .43, .14, .02), .008, 3), korb(k, (q * .43, .02, .02), .95, C[q > 0])) for q in (1, -1)]
def n44_market_0(k):                                                    # Schwimmender Markt: Kähne auf dem Kanal, Stände, Trägerinnen mit Joch
    bod(k, 4.45, 4.45, ERD44); teich44(k, (0, 0, .95), 3.9, 1.25, LAT2, 4)
    for x, z, r, C in ((-1.05, .85, .15, (0xd9802e, 0xd9c23a, 0xd2321e)), (.95, 1.05, -.2, (0x7faa48, 0xe8dcb0, 0xb0456a))):
        with k.at((x, .1, z), PI / 2 + r):
            for i in range(4):
                t0, t1 = -1 + i / 2, -1 + (i + 1) / 2; W = lambda t: .2 * (1 - .75 * abs(t) ** 2.2); Yy = lambda t: .1 + .13 * abs(t) ** 2.5
                [E.zwei(k, [(e * W(t0) * .6, -.03, t0 * .68), (e * W(t1) * .6, -.03, t1 * .68), (e * W(t1), Yy(t1), t1 * .78), (e * W(t0), Yy(t0), t0 * .78)], mix(HOZ, EIS45, k.R())) for e in (1, -1)]; E.ori(k, [(-W(t0) * .85, .05, t0 * .72), (W(t0) * .85, .05, t0 * .72), (W(t1) * .85, .05, t1 * .72), (-W(t1) * .85, .05, t1 * .72)], HOZ2)
            [k.ball(c, (0, .1, -.38 + i * .24), (.12, .07, .1), 0, .2) for i, c in enumerate(C)]; leut(k, (0, .04, .42), 0, T, s=.85)
    marktstand(k, (-1.15, 0, -1.3)); marktstand(k, (1.15, 0, -1.3), c2=ROT44); [korb(k, (x, .26, -1.1), .85, c) for x, c in ((-1.6, 0xd2321e), (-1.3, 0xe8e0c0), (-1.0, 0x7faa48), (-.7, 0xd9c23a))]; [krug44(k, (.75 + i * .27, .26, -1.18), .7) for i in range(4)]; wachen(k, ((-1.1, 0, -1.72, 0, True), (1.1, 0, -1.72, 0, True))); tragejoch(k, (.1, 0, -.3), .5); banane(k, (0, 0, -1.85), .8)
    sck(k, (-1.95, 0, -.3), 1.0, 0xe0cb98); sck(k, (-1.7, 0, -.15), .9, 0xe0cb98); [co(k, (e * 2.05, 0, -.35), 1.6, .5, r=-e) for e in (1, -1)]; k.mark('spots', (0, 0, 1.95), PI)
def n44_market_1(k):                                                    # Überdachte Brücke der Händler (Chùa Cầu): Ladenbrücke über den Kanal, Drachenfirst, Seidenlampen
    bod(k, 4.45, 4.45, ERD44); teich44(k, (0, 0, -.2), 1.7, 4.0, LAT, 6)
    with k.at((0, 0, -.75)):
        [latm(k, (e * .98, 0, 0), .5, .5, 1.3, 0, 2, .03) for e in (1, -1)]; latm(k, (0, 0, 0), .24, .46, 1.2, 0, 2, .02); bx(k, EIS45, (0, .46, 0), (3.7, .08, 1.2)); n = 14; [bx(k, mix(HOZ, HOZ2, k.R()), (-1.85 + 3.7 * (i + .5) / n, .54, 0), (3.7 / n * .94, .03, 1.24)) for i in range(n)]; [stu(k, (e * 1.85, 0, 0), 1.05, 4, .08, .14, LAT3, e * PI / 2) for e in (1, -1)]
        bau44(k, (0, .57, -.22), 2.9, .62, .66, 'vjGjv', 'b', 'cCcCc', ROT44); [saul(k, (-1.55 + i * .62, .57, .5), .7, .042, ROT44, True, False) for i in range(6)]; [gel44(k, -1.55, 1.55, .5, .57, .18, 0, GOLD44)]; bx(k, EIS44, (0, 1.2, .02), (3.25, .08, 1.18)); bx(k, T, (0, 1.215, .02), (3.28, .05, 1.21)); dv(k, (0, 1.28, .02), 3.15, 1.08, .86, .3, zier=2, lift=.27, dao=.28, fs=.9); [ball44(k, (-1.24 + i * .62, .82, .62), .95) for i in range(5)]
    marktstand(k, (-1.55, 0, 1.25), .1, 1.0); [korb(k, (-1.85 + i * .27, .26, 1.35), .8, c) for i, c in enumerate((0xd9802e, 0x7faa48, 0xb0456a))]; bx(k, HOZ2, (1.5, 0, 1.05), (1.0, .24, .34)); [k.rod(c, (1.1 + i * .17, .28, .92), (1.1 + i * .17, .28, 1.18), .045, 7, m='t' if c is T else 'v') for i, c in enumerate((T, KALK44, ROT44, GOLD44, T))]; [ballen(k, (x, 0, 1.6), .95, KALK44) for x in (1.3, 1.7)]; tragejoch(k, (1.6, 0, .35), -.5, (0x7faa48, 0xe8dcb0)); wachen(k, ((-1.35, 0, .55, .2, True), (-.55, .57, .32, 0, False), (.9, .57, .32, 0, True))); korbboot(k, (.15, .06, .95), .7, .3); [co(k, (e * 2.05, 0, 2.0), 1.8, .54, r=-e) for e in (1, -1)]; k.mark('spots', (0, 0, 2.05), PI)
KRAUT = (0x8e6bd8, 0x7fae4a, 0xf2b705, 0xe07aa0)
def n44_temple_0(k):                                                    # Kräuterhaus am Banyanbaum: Schrein mit Palmdach, Beete, Kessel
    bod(k, 4.45, 4.45, ERD44); sock(k, (-.55, 0, -1.25), 2.5, 1.4, .18, (-0.0,), .55, 2); bau44(k, (-.55, .18, -1.35), 2.0, .9, .68, 'cvGc', 'm', 'cbc', OCKER2); [saul(k, (-.55 + x, .18, -.68), .66, .04, ROT44) for x in (-1.0, -.35, .35, 1.0)]; bx(k, T, (-.55, .8, -.68), (2.1, .07, .06)); dv(k, (-.55, .88, -1.22), 2.05, 1.12, .95, .3, S=PALM, n=5); heil(k, (-.55, .98, -.32), .13); banyan(k, (1.45, 0, -.85), 1.05)
    [beet(k, (x, 0, z), .95, .52, 4, 0, KRAUT, LAT2) for x, z in ((-1.4, .5), (-1.4, 1.3))]; kessel(k, (-.2, 0, .65), .95, BRO); [krug44(k, (x, 0, z), .75) for x, z in ((.3, .45), (.5, .62))]; teich44(k, (1.25, 0, 1.05), 1.1, .75, n=6); wachen(k, ((-.2, 0, 1.15, PI, True),)); [co(k, (x, 0, 1.75), 1.55, .48, r=r) for x, r in ((-2.0, 1), (.45, -1))]; k.mark('spots', (-.3, 0, 1.85), PI)
def n44_temple_1(k):                                                    # Einsäulenpagode (Chùa Một Cột): Schrein auf einer Säule im Lotosteich, Steintreppe, Glockenturm, Heilgarten
    bod(k, 4.45, 4.45, ERD44); teich44(k, (0, 0, -.6), 2.9, 2.6, LAT, 12)
    with k.at((0, 0, -.75)):
        lat(k, [(.3, 0), (.24, .1), (.21, .95), (.26, 1.0)], GRA2, 12, cap=False); [k.beam(EIS45, (math.sin(a) * .19, .52, math.cos(a) * .19), (math.sin(a) * .72, 1.0, math.cos(a) * .72), .09, .1, 0) for a in [PI / 4 + i * PI / 2 for i in range(4)]]; [k.beam(EIS45, (math.sin(a) * .19, .62, math.cos(a) * .19), (math.sin(a) * .56, 1.0, math.cos(a) * .56), .075, .08, 0) for a in [i * PI / 2 for i in range(4)]]
        bx(k, EIS44, (0, .98, 0), (1.55, .08, 1.55)); bx(k, HOZ2, (0, 1.06, 0), (1.62, .04, 1.62)); bx(k, T, (0, .995, 0), (1.575, .05, 1.575)); bau44(k, (0, 1.1, 0), 1.05, 1.05, .62, 'GvG', 'cc', 'cGc', ROT44); [saul(k, (x * .68, 1.1, z * .68), .66, .035, ROT44, stein=False) for x in (1, -1) for z in (1, -1)]; [gel44(k, a, b, .7, 1.1, .16, 0, GOLD44) for a, b in ((-.7, -.25), (.25, .7))]; gel44(k, -.7, .7, -.7, 1.1, .16, 0, GOLD44); [gel44(k, -.7, .7, e * .7, 1.1, .16, 1, GOLD44) for e in (1, -1)]
        bx(k, T, (0, 1.72, 0), (1.46, .06, 1.46)); dv(k, (0, 1.79, 0), 1.44, 1.42, .92, .3, zier=2, lift=.3, dao=.32, fs=.75, gi=.7); heil(k, (0, 1.6, .75), .12)
    stu(k, (0, 0, -.02), .5, 8, .13, .137, GRA3); [k.beam(LAT, (e * .3, .12, 1.02), (e * .3, 1.12, -.02), .09, .16, 0) for e in (1, -1)]; [k.ball(LAT3, (e * .3, .32, 1.04), .075, 0) for e in (1, -1)]
    with k.at((1.65, 0, 1.35)): latm(k, (0, 0, 0), .95, .14, .95, 0, 1, .01); [saul(k, (x * .32, .14, z * .32), .85, .042, ROT44) for x in (1, -1) for z in (1, -1)]; bx(k, T, (0, .94, 0), (.76, .06, .76)); dv(k, (0, 1.0, 0), .72, .7, .52, .22, lift=.2, dao=.22, fs=.6, gi=None, n=3); lat(k, [(.17, 0), (.175, .04), (.15, .2), (.12, .32), (.05, .37)], [BRO, BRO2, BRO, BRO2], 10, (0, .5, 0)); k.rod(BRO, (0, .85, 0), (0, .98, 0), .025, 4)
    [beet(k, (x, 0, 1.6), .95, .5, 4, 0, KRAUT, LAT2) for x in (-1.5,)]; kessel(k, (-.7, 0, 1.35), .8, BRO); lat(k, [(.1, 0), (.16, .08), (.17, .18), (.14, .24)], BRO, 9, (.72, 0, 1.35), cap=EMBER); k.mark('smoke', (.72, .4, 1.35)); wachen(k, ((.3, 0, 1.75, PI, True),)); [co(k, (e * 2.02, 0, -1.6 if e > 0 else .95), 1.7, .5, r=-e) for e in (1, -1)]; k.mark('spots', (0, 0, 1.95), PI)
def kanone44(k, p, ry=0, s=1.):
    """Bronzekanone des Hồ Nguyên Trừng (Thần cơ) auf Blocklafette mit Drachenmaul"""
    with k.at(p, ry, s): [k.beam(EIS45, (e * .16, .3, -.5), (e * .13, .32, .42), .07, .14, 0) for e in (1, -1)]; [rad(k, (e * .24, .24, .05), .24, 0, 0, EIS44, .06, HOZ) for e in (1, -1)]; lat(k, [(.09, -.48), (.12, -.4), (.105, .0), (.09, .4), (.12, .46), (.12, .54)], [BRO, tint(BRO, 1.25), BRO, GOLD44, GOLD44], 9, (0, .47, 0), rx=PI / 2 - .12, cap=DUN44); [lat(k, [(.122, z), (.122, z + .05)], T, 9, (0, .47, 0), rx=PI / 2 - .12, cap=False) for z in (-.22, .12)]; [k.cone(GOLD44, (q * .07, .5, .5), .025, .12, 3, (-.7, 0, 0)) for q in (1, -1)]
def n44_siege_0(k):                                                     # Zeughaus der Hồ: Werkdach, Kanonen, Gussgrube, Bambusleitern, Feuertöpfe
    bod(k, 4.45, 4.45, ERD44); latm(k, (0, 0, -1.4), 3.9, .12, 1.3, 0, 1, .01); [saul(k, (x, .12, z), 1.0, .055, band=z > -1.4, stein=False) for x in (-1.7, -.57, .57, 1.7) for z in (-1.85, -.95)]; bau44(k, (0, .12, -1.83), 3.4, .1, .6, None, None, 'bcbcb', brett=False); bx(k, T, (0, 1.03, -.94), (3.5, .07, .07)); bx(k, T, (0, 1.03, -1.86), (3.5, .07, .07)); dv(k, (0, 1.12, -1.4), 3.4, .92, .92, .32, lift=.24, dao=.24, fs=.85); [kanone44(k, (x, .12, -1.25), .0, .85) for x in (-1.1,)]
    with k.at((.75, .12, -1.35)): lat(k, [(.34, 0), (.38, .25), (.26, .55), (.2, .62)], [ZG45, ZG44, ZG45], 9, cap=DUN44); k.ball(EMBER, (0, .6, 0), .15, 0, .1, m='g'); bx(k, DUN44, (0, .08, .34), (.2, .2, .06)); k.ball(EMBER, (0, .16, .37), .06, 0, m='g'); k.mark('fire', (0, .62, 0)); k.mark('smoke', (0, .95, 0))
    kanone44(k, (-.65, 0, .55), .5, 1.1)
    with k.at((1.05, 0, .55), -.35): [k.beam(HOZ, (e * .25, .12, -.55), (e * .25, .12, .5), .08, .08, 0) for e in (1, -1)]; [rad(k, (e * .34, .18, z), .18, 0, 0, EIS44, .06, HOZ) for e in (1, -1) for z in (-.35, .35)]; [k.beam(HOZ2, (e * .2, .16, .3), (e * .1, .75, -.05), .05, .05, 0) for e in (1, -1)]; k.box(HOZ2, (0, .55, .05), (.5, .34, .5), (-.35, 0, 0), b=0); k.box(T, (0, .66, .1), (.52, .1, .52), (-.35, 0, 0), b=0, m='t'); [k.cone(0xc9ced4, (-.18 + .09 * i, .72 + .08 * j + .06, .3 + .02 * j), .016, .09, 3, (PI / 2 - .35, 0, 0)) for i in range(5) for j in range(2)]
    [k.ball(0x4a4e54, (-1.7 + (i % 3) * .15, .07 + (i // 3) * .11, 1.3 + (i % 2) * .12), .07, 0) for i in range(5)]; [krug44(k, (x, 0, z), .65, 0x6a3a2a) for x, z in ((1.75, 1.35), (1.55, 1.5), (1.85, 1.6))]; [(k.beam(BAM2, (-2.0, .0, .2 + e * .14), (-1.75, 1.35, -.85 + e * .14), .04, .04, 0)) for e in (1, -1)]; [k.rod(BAM, (-2.0 + .25 * t, 1.35 * t, .06 - 1.05 * t), (-2.0 + .25 * t, 1.35 * t, .34 - 1.05 * t), .018, 4) for t in (.2, .4, .6, .8)]; wachen(k, ((-.05, 0, .5, -1.4, True), (.3, 0, 1.4, 2.6, True))); [co(k, (e * 2.02, 0, 1.75), 1.75, .52, r=-e) for e in (1, -1)]; k.mark('spots', (.15, 0, 1.5), PI)
# ====================================================================== kleine Bauten
def n44_tower_0(k):                                                     # Bambuswachturm mit Palmdach und Holzgong (mõ)
    bod(k, 2.85, 2.85, ERD44); [k.rod(BAM2, (x * .56, 0, z * .56 - .1), (x * .4, 2.6, z * .4 - .1), .055, 6) for x in (1, -1) for z in (1, -1)]; [k.rod(BAM, (x * .55, y0, .44 - .02), (-x * .47, y1, .36), .028, 4) for x in (1, -1) for y0, y1 in ((.15, .95), (.95, 1.65))]; [k.rod(BAM, (e * .53, .15, x * .52 - .1), (e * .46, .95, -x * .45 - .1), .028, 4) for x in (1, -1) for e in (1, -1)]; [k.rod(BAM, (x * .55, .15, -.64), (-x * .47, .95, -.57), .028, 4) for x in (1, -1)]; bx(k, EIS45, (0, 1.66, -.1), (1.2, .06, 1.2)); n = 9; [k.rod(mix(BAM, BAM3, k.R()), (-.55 + 1.1 * i / (n - 1), 1.75, -.72), (-.55 + 1.1 * i / (n - 1), 1.75, .52), .04, 4) for i in range(n)]
    for e in (1, -1): zaun44_(k, (-.56, .47), (.56, .47), 1.76, .42) if e > 0 else zaun44_(k, (-.56, -.67), (.56, -.67), 1.76, .42); zaun44_(k, (e * .56, -.67), (e * .56, .47), 1.76, .42)
    tuch(k, (0, 2.12, .5), .95, .32, 0, T, GOLD44, 5); tuch(k, (0, 2.12, -.7), .95, .32, PI, T, GOLD44, 5); dv(k, (0, 2.62, -.1), .95, .92, .72, .28, S=PALM, n=4); ladder(k, (.0, 0, 1.0), (.0, 1.7, .55), .32); lat(k, [(.05, -.16), (.055, .16)], HOZ2, 6, (.28, 2.25, .1), cap=DUN44); leut(k, (-.15, 1.78, .1), 0, T); latm(k, (0, 0, -.1), 1.35, .16, 1.35, 0, 1, .02); co(k, (-1.1, 0, .85), 1.5, .46); [krug44(k, (x, 0, z), .7) for x, z in ((1.05, .4), (1.1, .65))]; bambushain(k, (1.1, 0, -1.05), 5, 1.3); k.mark('spots', (.5, 0, 1.15), PI)
def zaun44_(k, a, b, y, h):
    with k.at((0, y, 0)): zaun44(k, a, b, h, False, .16)
def n44_tower_1(k):                                                     # Flaggenturm: Lateritstufen, achteckiger Schaft, Wachhaus mit Drachenspitzen, große Fahne
    bod(k, 2.85, 2.85, ERD44); latm(k, (0, 0, -.1), 2.0, .55, 2.0, 0, 2, .07); bx(k, ZG45, (0, .55, -.1), (1.9, .05, 1.9)); latm(k, (0, .6, -.1), 1.45, .55, 1.45, 0, 2, .06); bx(k, ZG45, (0, 1.15, -.1), (1.38, .05, 1.38)); stu(k, (0, 0, .9), .5, 4, .1, .15, LAT3); bx(k, LAT2, (0, .6, .66), (.5, .5, .1)); qd(k, DUN44, (0, .62, .715), (.32, .42))
    with k.at((0, 1.2, -.1)):
        lat(k, [(.5, 0), (.42, .85)], ZG44, 8, ph=PI / 8, cap=False); [lat(k, [(.505 - .094 * y, y), (.5 - .094 * y, y + .05)], KALK44, 8, ph=PI / 8, cap=False) for y in (.1, .4, .7)]; [qd(k, DUN44, (0, .3, .445), (.13, .2))]; lat(k, [(.44, .85), (.6, .92), (.6, .98)], [ZG45, LAT3], 8, ph=PI / 8); [bx(k, LAT, (math.sin(a) * .5, .98, math.cos(a) * .5), (.24, .16, .07), (0, a, 0)) for a in [i * PI / 4 for i in range(8)]]
        bau44(k, (0, .98, 0), .6, .6, .55, 'v', 'C', 'C', ROT44); dv(k, (0, 1.53, 0), .62, .6, .5, .28, lift=.22, dao=.26, fs=.6, gi=None, n=3)
    [rolle44(k, (e * .52, .72, .665), .4, .2) for e in (1, -1)]; [co(k, (e * 1.1, 0, .95), 1.6, .48, r=-e) for e in (1, -1)]; k.mark('spots', (.45, 0, 1.2), PI)
def rolle44(k, p, h=.8, w=.24, ry=0):
    """Schmales Hängetuch in Spielerfarbe mit goldenem Saum und Rauten"""
    with k.at(p, ry): bx(k, EIS45, (0, h, 0), (w + .07, .03, .03)); E.zwei(k, [(-w / 2, 0, .025), (w / 2, 0, .025), (w / 2, h, .012), (-w / 2, h, .012)], T); qd(k, GOLD44, (0, .01, .03), (w, .035)); [E.ori(k, [(0, y - .05, .03), (.04, y, .03), (0, y + .05, .03), (-.04, y, .03)], GOLD44, (0, 0, 1)) for y in (h * .35, h * .7)]
def n44_arms_0(k):                                                      # Waffenschmiede: Esse, Kolbengebläse aus Bambus, Pfahlspitzen, Glefen
    bod(k, 2.85, 2.85, ERD44); [k.rod(HOZ, (x, 0, z), (x, .86, z), .05, 5) for x in (-1.1, .75) for z in (-1.15, -.15)]; bau44(k, (-.17, 0, -1.13), 1.85, .08, .6, None, None, 'bcb', brett=False); bx(k, T, (-.17, .78, -.14), (1.95, .07, .06)); bx(k, T, (-.17, .78, -1.16), (1.95, .07, .06)); dv(k, (-.17, .87, -.65), 1.85, 1.02, .82, .26, S=PALM, n=5)
    with k.at((.95, 0, .05)): lat(k, [(.32, 0), (.34, .3), (.2, .55), (.12, .85), (.14, .9)], [ZG45, ZG44, ZG45, LAT2], 9, cap=DUN44); bx(k, DUN44, (0, .08, .3), (.22, .22, .06)); k.ball(EMBER, (0, .17, .33), .08, 0, .1, m='g'); k.mark('fire', (0, .18, .36)); k.mark('smoke', (0, .98, 0)); [k.cyl(BAM2, (-.5 + e * .11, 0, .08), .075, .5, 7) for e in (1, -1)]; [k.rod(HOZ, (-.5 + e * .11, .45, .08), (-.5 + e * .11, .7 + e * .06, .08), .016, 4) for e in (1, -1)]
    anvil(k, (-.1, 0, .35), .3); spiesse(k, (-.85, 0, .2), .15, .55, 4); pfaehle(k, (.15, 0, 1.0), 3, PI / 2, .6); trommel44(k, (-.6, 0, .95), .15); leut(k, (.12, 0, .02), -.4, T, False); co(k, (-1.15, 0, 1.05), 1.4, .44); k.mark('spots', (-.25, 0, 1.2), PI)
def n44_know_0(k):                                                      # Literaturtempel (Văn Miếu): Sternenpavillon Khuê Văn Các, Stelen auf Schildkröten, Schüler
    bod(k, 2.85, 2.85, ERD44)
    with k.at((0, 0, -.5)):
        latm(k, (0, 0, 0), 1.5, .16, 1.5, 0, 1, .01); [bx(k, KALK44, (x * .48, .16, z * .48), (.2, .82, .2)) for x in (1, -1) for z in (1, -1)]; [bx(k, ZG45, (x * .48, .92, z * .48), (.25, .05, .25)) for x in (1, -1) for z in (1, -1)]; bx(k, EIS45, (0, .97, 0), (1.35, .07, 1.35)); bx(k, T, (0, .985, 0), (1.375, .04, 1.375)); bau44(k, (0, 1.04, 0), .92, .92, .88, 'w', 'w', 'w', ROT44, rund_=False)
        for q in range(4):
            with k.at((math.sin(q * PI / 2) * .462, 1.4, math.cos(q * PI / 2) * .462), q * PI / 2): disc(k, E.GL, (0, 0, .012), .22, 12, 'g'); [k.beam(GOLD44, (math.sin(a) * .06, math.cos(a) * .06, .02), (math.sin(a) * .29, math.cos(a) * .29, .02), .028, .02, 0) for a in [i / 8 * TAU for i in range(8)]]; rng(k, GOLD44, (0, 0, .0), .06, .035, 8)
        dkranz(k, (0, 1.93, 0), 1.0, 1.0, .72, .72, .24, .22, .16, 1, .2, .6); bx(k, ROT44, (0, 2.11, 0), (.74, .1, .74)); dv(k, (0, 2.21, 0), .76, .74, .5, .24, zier=1, lift=.2, dao=.24, fs=.6, n=3)
    [stele44(k, (e * 1.08, 0, z), .72, -e * .5) for e in (1, -1) for z in (.15,)]; stele44(k, (-1.1, 0, -.75), .7, .5); bx(k, HOZ2, (0, 0, .5), (.6, .15, .24)); [k.rod(PAP, (-.18 + i * .13, .18, .42), (-.18 + i * .13, .18, .6), .026, 6) for i in range(3)]; leut(k, (0, 0, .28), 0, BLAU44, False); [leut(k, (x, 0, 1.0), PI, c, False, .8) for x, c in ((-.3, T), (.2, KALK44))]; co(k, (1.15, 0, 1.1), 1.45, .44); betel(k, (1.15, 0, -1.1), 1.5); k.mark('spots', (-.35, 0, 1.25), PI)
def palis(k, L, y, h=.34, n=None):
    """Angespitzte Bambusreihe auf der Mauerkrone entlang x"""
    n = n or max(2, round(L / .13))
    for i in range(n): x = -L / 2 + L * (i + .5) / n; q = h * k.R(.92, 1.06); k.rod(mix(BAM, BAM2, k.R()), (x, y, 0), (x, y + q, 0), .048, 5); k.cone(BAM3, (x, y + q, 0), .048, .12, 5)
    [k.rod(BAM3, (-L / 2, y + h * .6, z), (L / 2, y + h * .6, z), .018, 4) for z in (.05, -.05)]
def n44_castle_0(k):                                                    # Zitadelle: Lateritwälle mit Bambuspalisade, Torbau mit Drachendach, Ecktürme, innerer Turmbau, Pfahlvorrat
    bod(k, 6.0, 6.0, ERD44, 24); W = 2.5
    for a, b, l in (((0, -W), 0, 5.0), ((-W, 0), PI / 2, 5.0), ((W, 0), -PI / 2, 5.0)):
        with k.at((a[0], 0, a[1]), PI if a[1] < 0 else -b): latm(k, (0, 0, 0), l, .95, .7, 0, 3, .08, seiten=(0, 2)); bx(k, ZG45, (0, .95, 0), (l - .3, .05, .54)); palis(k, l - .8, .98, .36, 26)
    for e in (1, -1):
        with k.at((e * 1.62, 0, W)): latm(k, (0, 0, 0), 1.6, .95, .7, 0, 3, .08, seiten=(0, 2)); bx(k, ZG45, (0, .95, 0), (1.5, .05, .54)); palis(k, 1.0, .98, .36, 7)
        for z in (W, -W): latm(k, (e * W, 0, z), .96, 1.3, .96, 0, 4, .08); bx(k, ZG45, (e * W, 1.3, z), (.86, .05, .86)); [saul(k, (e * W + x * .3, 1.35, z + y * .3), .55, .04, ROT44, stein=False) for x in (1, -1) for y in (1, -1)]; bx(k, T, (e * W, 1.84, z), (.72, .07, .72)); dv(k, (e * W, 1.92, z), .7, .68, .5, .24, lift=.2, dao=.24, fs=.6, gi=None, n=3)
        latm(k, (e * .72, 0, W), .56, 1.3, .95, 0, 4, .03); rolle44(k, (e * .72, .4, W + .49), .75, .26); rolle44(k, (e * .72, .4, W - .49), .75, .26, PI)
    bx(k, LAT2, (0, 1.02, W), (.96, .28, .85)); bx(k, ZG45, (0, 1.3, W), (2.0, .06, 1.0)); [saul(k, (x, 1.36, W + z), .55, .045, ROT44, stein=False) for x in (-.85, -.3, .3, .85) for z in (-.3, .3)]; bau44(k, (0, 1.36, W), 1.3, .36, .5, 'cGc', None, 'cGc', brett=False); bx(k, T, (0, 1.86, W), (1.85, .07, .76)); dv(k, (0, 1.94, W), 1.8, .7, .78, .3, zier=2, lift=.28, dao=.28, fs=.8); [bx(k, HOZ, (e * .42, .04, W + .24), (.05, .98, .42)) for e in (1, -1)]
    latm(k, (0, 0, -.8), 2.7, .4, 2.0, 0, 2, .05); bx(k, ZG45, (0, .4, -.8), (2.64, .05, 1.94)); stu(k, (0, 0, .2), .7, 3, .13, .15, LAT3)
    with k.at((0, .45, -.85)): [saul(k, (x, 0, z), .86, .055, ROT44, z > 0) for x in (-1.15, -.4, .4, 1.15) for z in (-.72, .72)]; bau44(k, (0, 0, 0), 1.85, 1.05, .8, 'cGvGc', 'cc', 'cbc'); bx(k, T, (0, .81, 0), (2.42, .06, 1.56)); dkranz(k, (0, .88, 0), 2.3, 1.45, 1.35, .8, .44, .34, .24); bau44(k, (0, 1.24, 0), 1.25, .7, .42, 'CGC', 'C', 'CC'); dv(k, (0, 1.66, 0), 1.3, .75, .82, .34, zier=1, lift=.28, dao=.3, fs=.85)
    pfaehle(k, (-1.6, 0, .75), 5, .4, 1.0); armbruste(k, (1.5, 0, .75), -.5); pauke(k, (-1.5, 0, 1.6), .9, .5); kanone44(k, (1.45, 0, 1.55), -.2, .8); wachen(k, ((-.42, 0, 1.4, PI, False), (.42, 0, 1.4, PI, False))); [co(k, (e * 1.62, .98, W - .05), 1.35, .5, r=e) for e in (1, -1)]; k.mark('spots', (0, 0, 2.85), PI)
def n44_store_0(k):                                                     # Reisspeicher: Pfahlscheuer mit Rattenscheiben, runder Bambuskornspeicher, Trockenplatz
    bod(k, 4.4, 2.9, ERD44)
    with k.at((-1.25, 0, -.65)): [(k.rod(HOZ, (x, 0, z), (x, .5, z), .05, 5), lat(k, [(.13, .36), (.05, .42)], HOZ2, 8, (x, 0, z))) for x in (-.6, .6) for z in (-.36, .36)]; bau44(k, (0, .5, 0), 1.45, .92, .6, 'mbm', 'm', 'mm', MATTE2, 0, BAM2); dv(k, (0, 1.12, 0), 1.45, .92, .72, .26, S=PALM, n=5); ladder(k, (0, 0, .8), (0, .52, .5), .26)
    for x, z, s in ((.35, -.75, 1.0), (1.35, -.7, .88)):
        with k.at((x, 0, z), 0, s): lat(k, [(.46, 0), (.46, .1)], LAT2, 12); lat(k, [(.38, .1), (.44, .5), (.4, .8)], [MATTE, MATTE2], 12, cap=False); [lat(k, [(.425 - .02 * abs(y - .45), y), (.427 - .02 * abs(y - .45), y + .05)], c, 12, cap=False) for y, c in ((.22, BAM), (.68, BAM))]; lat(k, [(.455, .43), (.455, .53)], T, 12, cap=False); lat(k, [(.62, .74), (.36, 1.02), (.06, 1.3)], [PALM['c'], PALM['c2']], 12); k.ball(PALM['g'], (0, 1.32, 0), .07, 0); bx(k, HOZ, (0, .14, .39), (.22, .28, .08))
    bx(k, MATTE, (.3, .04, .75), (1.15, .025, .7)); k.blob(0xe2c46a, (.3, .06, .75), (.5, .06, .28), 1, .1); [korb(k, (x, 0, z), 1.0, 0xe2c46a) for x, z in ((-.7, .6), (-.45, .8))]; reissack(k, (1.6, 0, .55), 2, 3); leut(k, (.3, .04, 1.0), PI, T); strohschober(k, (-1.75, 0, .75), .75); co(k, (2.0, 0, .95), 1.5, .46, zack=False); k.mark('spots', (.0, 0, 1.2), PI)
def n44_wood_0(k):                                                      # Bambus- und Eisenholzplatz: Stangenbündel, Büffel schleppt Stamm, Sägebock
    bod(k, 4.4, 2.9, ERD44)
    with k.at((-1.2, 0, -.75)): [k.rod(BAM2, (x, 0, z), (x, .85, z), .045, 5) for x in (-.75, .75) for z in (-.36, .36)]; dv(k, (0, .85, 0), 1.55, .8, .56, .22, S=PALM, n=4); brt(k, (0, 0, 0), 5, .5, 1.1, 0, HOZ2, EIS45)
    stp(k, (.55, 0, -.85), 3, 3, 1.35, .1, 0, 0x6a4434, HOZ); [k.rod(mix(BAM, BAM2, k.R()), (1.35 + .11 * (i % 5), .06 + .1 * (i // 5), -1.25), (1.35 + .11 * (i % 5), .06 + .1 * (i // 5), .15), .045, 6) for i in range(14)]; bueffel(k, (-.55, 0, .7), PI / 2 + .1, .9, True); lg(k, (-1.55, 0, .8), 1.0, .11, .1, 0x6a4434); [k.rod(ROPE, (-1.08, .12, .78 + e * .08), (-.8, .34, .72 + e * .1), .012, 3) for e in (1, -1)]
    [k.beam(HOZ, (x + e * .14, 0, .7), (x - e * .14, .45, .7), .05, .05, 0) for x in (.55, 1.2) for e in (1, -1)]; lg(k, (.87, .32, .7), 1.1, .09, 0, 0x8a5a40); axe(k, (.35, .0, 1.05), .4, .3, .55); bambushain(k, (1.95, 0, .85), 6, 1.6); bambushain(k, (-2.0, 0, -.1), 4, 1.3); leut(k, (.87, 0, 1.0), PI, T); co(k, (-2.0, 0, 1.05), 1.5, .46, zack=False); k.mark('spots', (.1, 0, 1.2), PI)
def n44_stone_0(k):                                                     # Lateritbruch: gestochene Blöcke in Stufen, Schleppe, Dreibein
    bod(k, 4.4, 2.9, 0xb98a5e); [bx(k, mix(LAT, LATD, k.R(0, .4)), (x, 0, z), (w, h, d)) for x, z, w, h, d in ((-1.5, -1.0, 1.1, .85, .7), (-.6, -1.05, .85, .55, .6), (-1.7, -.5, .65, .35, .4))]; [qd(k, mix(LAT, LAT3, k.R()), (-1.98 + i * .27, .06 + j * .26, -.645), (.24, .23)) for i in range(4) for j in range(3)]; [qd(k, mix(LAT, LAT3, k.R()), (-.94 + i * .27, .06 + j * .25, -.745), (.24, .22)) for i in range(3) for j in range(2)]; [k.rock(LATD, (x, 0, z), (.3, .5, .25), 9) for x, z in ((.05, -1.15),)]; [k.blob(BLATT, (x, y, z), (.15, .09, .13), 0, .15) for x, y, z in ((-1.7, .87, -1.05), (-.5, .57, -1.1))]
    for i, (x, y, z) in enumerate(((.95, 0, -.95), (1.5, 0, -.95), (1.22, .24, -.95), (.95, 0, -.55), (1.5, 0, -.55))): bx(k, mix(LAT, LAT3, k.R()), (x, y, z), (.5, .23, .34))
    [k.rod(BAM2, (.15 + math.sin(a) * .5, 0, .35 + math.cos(a) * .42), (.15, 1.35, .35), .04, 5) for a in (.5, 2.6, 4.7)]; k.rod(ROPE, (.15, 1.3, .35), (.15, .5, .35), .012, 3); bx(k, LAT3, (.15, .24, .35), (.4, .24, .3)); bx(k, ROPE, (.15, .23, .35), (.05, .26, .32)); [k.rod(HOZ, (-1.45, .05, .55 + e * .16), (-.55, .05, .55 + e * .16), .04, 5) for e in (1, -1)]; bx(k, LAT, (-1.05, .09, .55), (.55, .24, .36)); stele44(k, (1.55, 0, .55), .95, -.4); leut(k, (-.35, 0, .85), -1.3, T); axe(k, (.55, 0, 1.0), .2, .35, .5, IRON); co(k, (2.0, 0, 1.05), 1.5, .46, zack=False); k.mark('spots', (.1, 0, 1.15), PI)
def n44_harbor_0(k):                                                    # Hafen von Vân Đồn: Pfahlspeicher, Stege, Korbboote, Hebenetz, Pfahlbündel für den Fluss
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, ERD44)
    see(k); latm(k, (0, -.45, -.25), 4.4, .67, 1.1, 0, 3, .04, seiten=(0, 1, 3)); bx(k, ZG45, (0, .2, -.25), (4.32, .035, 1.02)); [steg(k, x, .7, .25, 2.7, (HELL44, BAM), HOZ) for x in (-1.45, .45)]; stu(k, (1.55, -.45, .25), .5, 5, .1, .13, LAT3)
    pfahlhaus(k, (-.75, 0, -2.0), 2.4, .85, .56, .82, .45, 'mvjv', 'm', 'mjm', over=.26, laube=.3); [krug44(k, (.95 + i * .28, 0, -2.45), .95 - .1 * (i % 2), 0x7a4a30) for i in range(4)]; betel(k, (2.0, 0, -2.6), 2.0)
    with k.at((1.55, 0, -1.55)): latm(k, (0, 0, 0), .8, .6, .8, 0, 2, .05); [saul(k, (x * .26, .6, z * .26), .6, .04, ROT44, stein=False) for x in (1, -1) for z in (1, -1)]; bx(k, T, (0, 1.15, 0), (.66, .07, .66)); dv(k, (0, 1.22, 0), .62, .6, .46, .22, lift=.18, dao=.22, fs=.55, gi=None, n=3); ball44(k, (0, .82, 0), 1.2); k.mark('fire', (0, .95, 0))
    korbboot(k, (-.55, -.5, 1.0), 1.0, .3); korbboot(k, (-.35, -.5, 1.95), .85, 1.2, False); hebenetz(k, (1.55, .2, .1), 0, 1.05); pfaehle(k, (-.5, .22, -.35), 5, PI / 2, .85); [ballen(k, (x, .22, -.4), .9, KALK44) for x in (-1.5, -1.2)]; tragejoch(k, (.55, .22, -.1), .4, (0x9ab4c0, 0x9ab4c0)); leut(k, (-1.45, .22, 1.5), .3, T); [co(k, (x, .2, .1), 1.6, .5, r=r) for x, r in ((-2.02, 1), (2.02, -1))]; k.mark('spots', (-.4, .2, .1), PI)
# ====================================================================== Mauern und Tor
def n44_walls_c(k):
    k.ao = .6; k.aos = .5; latm(k, (0, 0, 0), .74, 1.0, .74, 0, 4, .05); bx(k, ZG45, (0, 1.0, 0), (.7, .05, .7)); bx(k, KALK44, (0, 1.05, 0), (.4, .2, .4)); [qd(k, DUN44, (0, 1.09, .202), (.16, .11))]; dv(k, (0, 1.26, 0), .42, .4, .3, .16, lift=.12, dao=.15, fs=.45, gi=None, n=2); k.rod(BAM2, (.27, 1.02, .27), (.27, 1.72, .27), .018, 4); k.add([(.27, 1.7, .27), (.53, 1.7, .27), (.53, 1.46, .27), (.27, 1.46, .27)], [(0, 1, 2, 3), (3, 2, 1, 0)], T, 't', jit=0); [k.add([(.34, 1.52, .27 + e * .006), (.46, 1.52, .27 + e * .006), (.46, 1.64, .27 + e * .006), (.34, 1.64, .27 + e * .006)], [(0, 1, 2, 3)[::e]], GOLD44, jit=0) for e in (1, -1)]
def n44_walls_a(k):
    k.ao = .6; k.aos = .35
    with k.at((.375, 0, 0)): latm(k, (0, 0, 0), .76, .6, .52, 0, 3, .03, seiten=(0, 2)); bx(k, ZG45, (0, .6, 0), (.755, .045, .5)); palis(k, .74, .62, .3, 6)
def n44_gates(k):                                                       # Tor der Hồ-Zitadelle: Lateritbau mit Bogen, zweistufiges Torhaus mit Drachenfirst
    bod(k, 4.4, 1.5, ERD44, 18); k.ao = .9; k.aos = .5
    for s in (1, -1):
        with k.at((s * 1.95, 0, 0)): latm(k, (0, 0, 0), .6, .6, .52, 0, 3, .03, seiten=(0, 2)); bx(k, ZG45, (0, .6, 0), (.6, .045, .5)); palis(k, .56, .62, .3, 5)
        latm(k, (s * 1.24, 0, 0), .9, 1.62, 1.2, 0, 6, .03); [rolle44(k, (s * 1.24, .5, e * .6), .9, .3, 0 if e > 0 else PI) for e in (1, -1)]
        for e in (1, -1): P = [(s * .8, 1.02)] + [(s * .8 * math.cos(a), 1.02 + .3 * math.sin(a)) for a in (.35, .75, 1.15, PI / 2)] + [(0, 1.62), (s * .8, 1.62)]; E.ori(k, [(x, y, e * .55) for x, y in P], LAT, (0, 0, e))
        A = [(s * .8 * math.cos(a), 1.02 + .3 * math.sin(a)) for a in (0, .35, .75, 1.15, PI / 2)]; [E.ori(k, [(x0, y0, .55), (x1, y1, .55), (x1, y1, -.55), (x0, y0, -.55)], LAT2, (0, -1, 0)) for (x0, y0), (x1, y1) in zip(A, A[1:])]; [k.beam(LAT3, (x0, y0 + .02, e * .57), (x1, y1 + .02, e * .57), .06, .12, 0) for (x0, y0), (x1, y1) in zip(A, A[1:]) for e in (1, -1)]
    bx(k, ZG45, (0, 1.62, 0), (3.3, .07, 1.2)); [gel44(k, a, b, z, 1.69, .2, 0, GOLD44) for z in (.54, -.54) for a, b in ((-1.6, 1.6),)]; [saul(k, (x, 1.69, z), .58, .045, ROT44, stein=False) for x in (-1.1, -.4, .4, 1.1) for z in (-.32, .32)]; bau44(k, (0, 1.69, 0), 1.6, .4, .52, 'cGvGc', None, 'cGGGc', brett=False); bx(k, EIS44, (0, 2.22, 0), (2.34, .07, .8)); bx(k, T, (0, 2.235, 0), (2.37, .045, .83))
    dkranz(k, (0, 2.3, 0), 2.2, .7, 1.4, .36, .28, .28, .2, 2, .22, .75); bau44(k, (0, 2.5, 0), 1.3, .32, .4, 'CCC', 'C', 'CCC'); dv(k, (0, 2.9, 0), 1.35, .36, .5, .28, zier=2, lift=.22, dao=.24, fs=.7, n=3)
    with k.part('door', (0, 0, 0)): [bx(k, mix(EIS45, HOZ, k.R()), (-.66 + i * .19, .04, 0), (.18, 1.18, .07)) for i in range(8)]; [bx(k, BRO, (0, y, 0), (1.52, .06, .095)) for y in (.2, 1.0)]; [k.ball(GOLD44, (x, y, e * .045), .026, 0) for x in (-.6, -.36, .36, .6) for y in (.4, .62, .84) for e in (1, -1)]; [(disc(k, T, (0, .62, .05), .19, 12), disc(k, GOLD44, (0, .62, .054), .09, 8))]; [(E.ori(k, [(math.sin(i / 12 * TAU) * .19, .62 + math.cos(i / 12 * TAU) * .19, -.05) for i in range(12)], T, (0, 0, -1)))]
# ====================================================================== Verzeichnis
_G = dict(globals())
ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_44|fhome_44_\d(_[bc])?|uniq_44|n44_\w+)$', n)}
