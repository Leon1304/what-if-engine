# Schiffe von Volk 51 Himmelsflotte (Gruppe m51) aus dem Baukasten schiffe.py: Fesselballonschiff, ein heller Zweimaster mit Bullaugen, Möwe am Bug und Seilwinde am Heck, darüber an vier Seilen ein Ballon mit
# Ausguckkorb als eigenes Teil fessel (u_war_v51); dazu der Ballastkahn, ein flacher Prahm mit Segeln wie zwei Schwingen, Sandsäcken und Gastank (u_cog_v51, u_troop_v51).
from schiffe import *
from himmelsflotte import KU, KU2, KU3, MES, EI, SEI, LEI, HIM, HIM2, SEIL, HO, HO2, HO3, PU, two_, tau_, winde, reling, saecke, tank, mann, windsack, schraube_
from volk_himmelsflotte import bullauge, zeichen51
from eigen_himmelsflotte import sandsack
from schlank import schlauch, stange, perle
HELL, HELL2 = 0xf0e4c8, 0xdccca8                                         # heller Rumpfanstrich
def fluegelsegel(k, w, y0, y1, z, B, ribs=5, c=(T, SEI), H=None, r=.05, g=3):
    """Segel wie zwei Schwingen: je Seite Bahnen zwischen strahlenförmigen Rippen, Spitzen nach außen oben, zur Mitte gebauscht"""
    H = H or y1 + .12; stange(k, HO2, (0, 0, z), (0, H, z), r, 7, .6, ende=True); perle(k, MES, (0, H + .02, z), r * 1.1); lat(k, [(r * 1.5, y0 - .06), (r * 1.5, y0 + .06)], MES, 7, (0, 0, z), cap=MES)
    for e in (1, -1):
        A = [1.5, 1.12, .76, .42, .1, -.14][:ribs + 1]; R = [y1 - y0, (y1 - y0) * 1.08, w * 1.0, w * 1.06, w * .98, w * .72]; f = lambda i, t: (e * (.03 + math.cos(A[i]) * R[i] * t), y0 + math.sin(A[i]) * R[i] * t, z + .04 + B * math.sin(PI * (.15 + .75 * t)) - B * .5)
        for i in range(ribs):
            q = c[i % 2]
            for j in range(g): a, b = max(.04, j / g), (j + 1) / g; two_(k, [f(i, a), f(i, b), f(i + 1, b), f(i + 1, a)], tint(q, (1, .95, 1)[j]), 't' if q is T else 'v')
        for i in range(ribs + 1): [stange(k, HO3, (lambda p: (p[0], p[1], p[2] - .012))(f(i, t)), (lambda p: (p[0], p[1], p[2] - .012))(f(i, t + 1 / g)), .014, 3) for t in [j / g for j in range(g)]]
        tau_(k, f(2, 1), (e * .1, H - .04, z), .009); tau_(k, f(ribs, 1), (e * .36, .06, z - .3), .009)
    return H
def rahsegel(k, H, w1, w2, y1, y2, z, B, tau=.1, breit=.44):
    """Helles Rahsegel mit breiten Bahnen in Spielerfarbe und Luftschraubenzeichen"""
    stange(k, HO2, (0, -.06, z), (0, H, z), .046, 7, .6, ende=True); perle(k, MES, (0, H + .02, z), .05); nx = 5; f = lambda i, j: ((w1 + (w2 - w1) * j / 4) * (i / nx - .5), y1 + (y2 - y1) * j / 4 + .1 * (1 - (2 * i / nx - 1) ** 2) * j / 4, z + .06 + B * math.sin(PI * .82 * j / 4) * (1 - .72 * abs(2 * i / nx - 1) ** 2))
    for i in range(nx):
        for j in range(4): c = T if i % 2 == 0 else SEI; two_(k, [f(i, j), f(i, j + 1), f(i + 1, j + 1), f(i + 1, j)], tint(c, (1, .95)[j % 2]), 't' if c is T else 'v')
    yard_(k, w1, y1 + .02, z + .05, r=.026); [perle(k, MES, (q * (w1 / 2 + .08), y1 + .02, z + .05), .035) for q in (1, -1)]; [tau_(k, (0, H * .9, z), (q * breit, tau, z - .3), .009) for q in (1, -1)]; [tau_(k, (q * w2 * .49, y2 + .02, z + .08), (q * breit, tau, z + .28), .008) for q in (1, -1)]
    if w1 > 1.2:
        a, b = f(2, 2), f(3, 2); zz = max(f(2.5, j)[2] for j in (1.3, 2, 2.7)) + .03
        with k.at((0, a[1] + .1, zz)): two_(k, [(math.sin(i / 12 * TAU) * .27, math.cos(i / 12 * TAU) * .27, 0) for i in range(12)], HIM2); zeichen51(k, .24, .012, SEI)
    return f
def moewe(k, p, s=1.):
    """Geschnitzte Möwe als Bugfigur, Schwingen in Spielerfarbe zurückgelegt, mit Fliegerbrille"""
    with k.at(p, 0, s):
        lat(k, [(.02, -.3), (.075, -.12), (.09, .04), (.06, .16), (.07, .24), (.05, .31), (0, .34)], SEI, 7, (0, 0, 0), rx=PI / 2 - .55, cap=False); lat(k, [(.028, 0), (0, .12)], MES, 5, (0, .165, .29), rx=PI / 2 - .1, cap=False)
        [perle(k, HIM, (e * .05, .185, .23), .027) for e in (1, -1)]; k.box(HO2, (0, .165, .205), (.13, .03, .05), b=0)
        for e in (1, -1): [two_(k, [(e * x, y, z) for x, y, z in P], c) for P, c in (([(.06, .06, .08), (.2, .2, -.02), (.22, .1, -.16), (.07, -.02, -.12)], T), ([(.2, .2, -.02), (.33, .27, -.2), (.3, .16, -.3), (.22, .1, -.16)], SEI))]
def ballon(k, y, z, r=.56, h=1.36, bug_=0.):
    """Ausguckkorb und Ballon, fest; y = Boden des Korbs"""
    k.add([(math.sin((i + .5) / 8 * TAU) * .15, y, z + math.cos((i + .5) / 8 * TAU) * .15) for i in range(8)], [tuple(range(8))[::-1]], HO2); lat(k, [(.15, 0), (.19, .19)], HO3, 8, (0, y, z), ph=PI / 8, cap=False); lat(k, [(.2, .17), (.2, .22), (.15, .22), (.14, .06)], [LED_, LED_, HO2], 8, (0, y, z), ph=PI / 8, cap=HO2); lat(k, [(.187, .06), (.198, .12)], T, 8, (0, y, z), ph=PI / 8, cap=False, m='t'); mann(k, (0, y + .05, z), .35, .92, T, traegt='rohr')
    o = y + .62; R = [(.3, 0), (.66, .16), (.94, .42), (1., .62), (.86, .82), (.48, .96), (0, 1.)]; n = 12
    for j in range(6):
        for i in range(n):
            g = lambda q, a: (math.sin(a / n * TAU) * R[q][0] * r, o + R[q][1] * h * .85, z + math.cos(a / n * TAU) * R[q][0] * r * 1.0); c = SEI if j == 2 else T if (i // 2) % 2 == 0 else SEI; c = MES if j == 0 else (KU3 if j == 5 else c); V = [g(j, i), g(j, i + 1), g(j + 1, i + 1), g(j + 1, i)]; k.add(V[:3] if j == 5 else V, [(0, 1, 2) if j == 5 else (0, 1, 2, 3)], c, mt(c), jit=.02)
    k.add([(math.sin(i / n * TAU) * r * .3, o, z + math.cos(i / n * TAU) * r * .3) for i in range(n)], [tuple(range(n))[::-1]], HO2); [stange(k, SEIL, (math.sin(a) * .18, y + .2, z + math.cos(a) * .18), (math.sin(a) * r * .5, o + .1, z + math.cos(a) * r * .5), .01, 3) for a in [i / 6 * TAU + .26 for i in range(6)]]
    for e in (1, -1):                                                   # Zeichen auf dem hellen Gürtel
        with k.at((e * r * .975, o + h * .86 * .52, z), e * PI / 2): k.add([(math.sin(i / 10 * TAU) * .15, math.cos(i / 10 * TAU) * .15, .012) for i in range(10)], [tuple(range(10))[::-1]], HIM2); zeichen51(k, .13, .02, SEI)
LED_ = 0xa8703f
def u_war_v51(k):
    h = rumpf(k, 4.1, .52, .46, .26, .36, -.33, (.2, .22), streif_(HELL, HELL2, lambda i: (T, 't')), rail=HO2, ends=(HO2, HO2), e=3.); decks(k, h, (HO3, HO), HO); stem(k, h, 1, HO2, .05, .06); stem(k, h, -1, HO2, .045, .04); moewe(k, bug(h, 1, .02, .06), 1.25)
    for s in (1, -1): [bullauge(k, (s * (h.x(z / h.L, .22) + .012), .24, z), s, .062) for z in (-1.3, -.9, -.5, -.1, .3, .7, 1.1)]
    riemen(k, .5, .34, 6, -.9, .36, HO3, tip=T); z = -.98; winde(k, (0, .25, z), 0, .82); [perle(k, MES, (s * (h.x(q / h.L, .5) - .02), .5, q), .035) for s in (1, -1) for q in (-1.66, -.36)]; y = 2.12      # Höhe des Korbs über der Winde
    with k.part('fessel', (0, .3, z)):                                 # Ballon, Korb und Seile: klappen unter Brücken nach achtern weg (js/figs.js)
        [tau_(k, (s * (h.x(q / h.L, .5) - .02), .2, q - z), (s * .13, y + .02, .12 if q > z else -.12), .014) for s in (1, -1) for q in (-1.66, -.36)]; tau_(k, (0, .32, 0), (0, y, 0), .014); ballon(k, y, 0)
    k.box(HO, (0, .42, -1.52), (.46, .2, .42), b=0); k.box(T, (0, .5, -1.306), (.4, .07, .02), b=0, m='t'); k.box(HO3, (0, .59, -1.52), (.5, .03, .46), b=0); saecke(k, (.3, .25, .95), 3, .62, 1.2); cask(k, (-.3, .25, .92), .55); ruder(k, beide=False)
    mast_(k, lambda k: (rahsegel(k, 2.2, 1.45, 1.4, 1.88, .74, 0, .28), windsack(k, (.0, 2.12, -.02), .42, .085, .045, (T, SEI, T), 6, (-.5, -.1, -.8), MES), rahsegel(k, 1.5, .92, .92, 1.32, .58, -.92, .2)), .31, .75)      # Drehpunkt am Großmast: umgelegt liegt das Segel flach auf den Bänken
def kahn(big):
    """Ballastkahn: flacher Prahm mit kastigem Bug, Segel wie zwei Schwingen, Tonnendach aus Kupfer am Heck, Sandsäcke außenbords; groß = Truppenschiff (Deck .5), sonst Lastkahn (Deck .32)"""
    L, W, D = (5.5, .98, .5) if big else (3.96, .76, .32); H = 2.75 if big else 2.2; s = 1.3 if big else 1.; zb = -L / 2 * .62
    def g(k):
        h = Hull(L, lambda u: W * (1 - .62 * abs(u) ** 5), lambda u: D + .24 + .24 * max(0, u) ** 3 + .16 * max(0, -u) ** 3, lambda u: -.3 + .34 * abs(u) ** 5, .25, (.34, .2)); shell(k, h, lambda j, i: ((T, 't') if i % 4 != 3 else (SEI, 'v')) if j == 0 else (mix(HELL, HELL2, (j * .45 + i * .11) % 1), 'v'), 14 if big else 12, 4, D, .055, .024, strips=5, rail=HO2, ends=(HO, HO))
        [bullauge(k, (q * (h.x(u, D - .02) + .014), D - .02, u * h.L), q, .075 * s ** .5) for q in (1, -1) for u in ((-.62, -.4, -.2, 0, .2, .4, .62) if big else (-.5, 0, .5))]
        for q in (1, -1): [sandsack(k, (q * (h.x(u, D + .14) + .1), D - .0, u * h.L), 1.15 * s) for u in ((-.51, -.3, -.1, .1, .3, .51) if big else (-.25, .25))]; [tau_(k, (q * (h.x(u, D + .24)), D + .25, u * h.L), (q * (h.x(u, D + .14) + .1), D + .1, u * h.L), .012) for u in ((-.51, -.3, -.1, .1, .3, .51) if big else (-.25, .25))]
        w, d, m = W * 1.3, .92 * s, 6; X = lambda t, r=1.: (math.cos(t * PI) * w * .54 * r, D + (.5 + .3 * math.sin(t * PI) * r) * s ** .7)      # Kupfertonne auf Pfosten über der Achterlast
        [stange(k, HO2, (a * w * .48, D, zb + b * d * .42), (a * w * .48, D + .54 * s ** .7, zb + b * d * .42), .028, 4) for a in (1, -1) for b in (1, -1)]
        for i in range(m):
            for j in range(3): (x, y), (x1, y1) = X(i / m), X((i + 1) / m); za, zc = zb - d / 2 + d * j / 3, zb - d / 2 + d * (j + 1) / 3; c = T if j == 1 else mix(KU, KU2, k.R()); two_(k, [(x, y, za), (x, y, zc), (x1, y1, zc), (x1, y1, za)], c); 0 < j and k.beam(KU3, (x, y + .008, za), (x1, y1 + .008, za), .035, .03, 0)
        [k.beam(HO2, (*X(i / m), zb + e * d / 2), (*X((i + 1) / m), zb + e * d / 2), .05, .05, 0) for e in (1, -1) for i in range(m)]
        tank(k, (-.24 * s, D, zb), .15 * s, .5 * s); [cask(k, (x * s, D, zb + zz), .66) for x, zz in ((.2, .16), (.24, -.16))[:2 if big else 1]]; k.rod(HO, (.02, D + .62, zb - .2), (.12, -.15, -L / 2 - .4), .03, 4); two_(k, [(.12, .02, -L / 2 - .24), (.12, -.3, -L / 2 - .28), (.13, -.4, -L / 2 - .58), (.13, -.06, -L / 2 - .6)], T)
        with k.part('mast', (0, D, .3)):
            fluegelsegel(k, 1.0 * s, .72, H - .12, .02, .26, g=3 if big else 2); windsack(k, (0, H - .05, 0), .5, .1, .05, (T, SEI, T), 6, (-.4, -.1, -.85), MES)
        if big:
            with k.part('schlot', (0, D, 1.65)): fluegelsegel(k, .8, .62, 1.75, 0, .2)      # Fockmast mit eigenem Drehpunkt
        Z = (-.5, .1, .7, 1.3) if big else (-.4, .15, .7); [oars(k, q, (W, D + .26, 0), Z, (-.24, .1), (.66, -D - .24), .022, bl=.22, bw=.08) for q in (1, -1)]
        zl = 2.2 if big else 1.5; crate(k, (-.3 * s, D, zl), .28, .22); saecke(k, (.2 * s, D, zl), 5 if big else 3, .85 * s ** .5, .5); schraube_(k, (0, D + .02, h.z(1, D + .28 * s) + .07), .25 * s, 0, 0, 3, MES)
        [lat(k, [(.03, 0), (.03, .24), (.06, .27), (.06, .36), (0, .43)], [HO2, MES, GLOW_, KU], 6, (q * W * .52, h.top(.93) - .02, h.L * .97), m=None, cap=False) for q in (1, -1)]
    return g
GLOW_ = 0xffe39a
ALL = {'u_war_v51': lift(u_war_v51), 'u_cog_v51': lift(kahn(False)), 'u_troop_v51': lift(kahn(True))}
