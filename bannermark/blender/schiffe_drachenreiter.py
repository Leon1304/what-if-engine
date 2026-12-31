# Schiffe von Volk 50 Drachenreiter (Gruppe m50) aus dem Baukasten schiffe.py: Drachenkopfschiff mit riesigem geschnitzten Kopf am Bug, aus dessen Maul ein Bronzerohr ragt (Mündung y 1.0), Schuppenschilde an der
# Reling, Schuppenschwanz am Heck und ein rotes Segel, das wie eine Schwinge an Rippen aufgespannt ist, mit Bahnen in Spielerfarbe (u_war_v50); dazu der bauchige Hornkahn mit Schuppendach (u_cog_v50, u_troop_v50).
from schiffe import *
from drachenreiter import schuppe50, dach, KOHLE, BEIN, BRO, DS, DS2, DS3, EI, EI2, EID, EIH, FLAM, DU, ei, balliste
from volk_drachenreiter import wurm, auge, bh, zacke
from schlank import schlauch, stange
ROT, ROT2 = 0xa8382a, 0x8c2c22
def segel50(k, w1, w2, y1, y2, z, B, nx=5, ny=4, zack=.2):
    """Rotes Segel wie eine Flughaut: Bahnen rot und in Spielerfarbe, dunkle Rippen, unten in Bögen ausgeschnitten"""
    def f(i, j):
        u, t = i / nx, j / ny; return ((w1 + (w2 - w1) * t) * (u - .5), y1 + (y2 - y1) * t + .1 * (1 - (2 * u - 1) ** 2) * t, z + B * math.sin(PI * .82 * t) * (1 - .72 * abs(2 * u - 1) ** 2))
    for i in range(nx):
        c = T if i % 2 else ROT
        for j in range(ny - 1): two(k, [f(i, j), f(i, j + 1), f(i + 1, j + 1), f(i + 1, j)], [(0, 1, 2, 3)], tint(c, (1, .93)[j % 2]), 't' if c is T else 'v')
        m = f(i + .5, ny); two(k, [f(i, ny - 1), f(i, ny), (m[0], m[1] + zack, m[2]), f(i + 1, ny), f(i + 1, ny - 1)], [(0, 1, 2, 3, 4)], c if c is T else ROT2, 't' if c is T else 'v')
    for i in range(nx + 1):
        for j in range(ny): a, b = f(i, j), f(i, j + 1); stange(k, EID, (a[0], a[1], a[2] + .004), (b[0], b[1], b[2] + .004), .017, 3, 0)
        e = f(i, ny); k.cone(BEIN, (e[0], e[1] - .0, e[2]), .024, .1, 4, (PI, 0, 0))
    return f
def rigg(k, H, w1, w2, y1, y2, B, r, tau=.1):
    k.rod(EID, (0, 0, 0), (0, H, 0), r, 7, .6); f = segel50(k, w1, w2, y1, y2, .06, B); yard_(k, w1, y1 + .02, .05, r=r * .56); schlauch(k, [KOHLE, BEIN], [(0, H - .02, 0), (0, H + .1, .03), (0, H + .24, -.03)], [r * .75, r * .55, 0], 5)
    for q in (1, -1):                                                  # Hörner an den Rahenden, Taue
        schlauch(k, [KOHLE, BEIN], [(q * w1 * .5, y1 + .02, .05), (q * (w1 * .5 + .1), y1 + .06, .03), (q * (w1 * .5 + .14), y1 + .2, .0)], [r * .7, r * .5, 0], 4); ropeline(k, [(0, H * .9, 0), (q * .46, tau, -.32)], .009); ropeline(k, [(q * w2 * .49, y2 + .03, .08), (q * .42, tau, -.75)], .008)
    ropeline(k, [(0, H * .92, 0), (0, tau + .02, -1.4)], .009); m = [(f(2, j)[n] + f(3, j)[n]) / 2 for j in (2,) for n in range(3)]
    [schuppe50(k, (m[0], m[1] + .02, m[2] + e * .045), .2 * w1 / 1.4, 0 if e > 0 else PI, T, BRO) for e in (1, -1)]
    two(k, [(0, H - .04, -.02), (0, H - .3, -.02), (0, H - .22, -.3), (0, H - .3, -.52), (0, H - .1, -.6)], [(0, 1, 2, 3, 4)], T, 't')
def kopf50(k, p, s=1., rohr=True, ry=0):
    """Großer geschnitzter Drachenkopf auf geschwungenem Hals, offenes Maul, Bronzerohr"""
    with k.at(p, ry, s):
        co = lambda j, i: T if i in (4, 5) and j in (1, 2) else tint(EI2, .8) if i in (1, 2) else tint(EI2, 1.25) if i in (4, 5) else EI2
        wurm(k, [(.035, .0, .06, .1), (.09, .07, .085, .1), (.18, .1, .08, .09), (.27, .17, .07, .07)], lambda j, i: co(0, i), 6, (True, False))
        f = wurm(k, [(.3, .05, .07, .07), (.35, .16, .12, .095), (.35, .3, .095, .07), (.335, .46, .07, .05), (.34, .55, .04, .03)], lambda j, i: co(0, i), 6); auge(k, f, .22, 1.42, .36, .3, (FLAM, DU), KOHLE, 6, .006, .28); wurm(k, [(.24, .15, .085, .035), (.17, .28, .07, .03), (.14, .42, .045, .02)], lambda j, i: co(0, i), 6)
        for e in (1, -1):
            schlauch(k, [KOHLE, KOHLE, BEIN], [(e * .065, .39, .13), (e * .13, .5, .0), (e * .15, .6, -.12), (e * .11, .7, -.2)], [.04, .034, .022, 0], 5); schlauch(k, [KOHLE, BEIN], [(e * .11, .33, .1), (e * .2, .34, .02), (e * .24, .4, -.08)], [.028, .02, 0], 4)
            bh(k, [(e * .1, .37, .06), (e * .26, .46, -.06), (e * .25, .3, -.06), (e * .1, .24, .04)], T, 't', s=e)
            [stange(k, BEIN, (e * x, .3, z), (e * x * .96, .24, z + .01), .014, 3, 0) for x, z in ((.075, .3), (.06, .41))]; stange(k, BEIN, (e * .035, .32, .52), (e * .035, .245, .53), .016, 4, 0); stange(k, BEIN, (e * .045, .165, .36), (e * .045, .225, .37), .013, 3, 0)
        [zacke(k, (0, y, z), .1, .1, T if i % 2 else KOHLE, .014) for i, (y, z) in enumerate(((.43, .12), (.33, .02), (.2, -.03)))]
        if rohr: lat(k, [(.036, -.2), (.036, .16), (.05, .17), (.05, .2), (.038, .21), (.06, .3), (.05, .3), (.03, .24)], [BRONZE, tint(BRONZE, 1.2), BRONZE, BRONZE, BRONZE, tint(BRONZE, 1.2), DU], 8, (0, .235, .42), rx=PI / 2, cap=DU)
def schuppenreihe(k, h, Z, r=.16, y=.44, c=(T, DS)):
    """Schilde als Drachenschuppen, dicht überlappend an der Reling"""
    for s in (1, -1):
        for i, z in enumerate(Z): x = h.x(z / h.L, y - .06) + .045; schuppe50(k, (s * x, y, z), r, s * PI / 2 - .06 * z * s, c[i % len(c)], BRO, i % 2 == 0)
def schwanz(k, h, s=1., up=.0):
    """Hochgezogener Schuppenschwanz am Heck mit Pfeilspitze"""
    a = bug(h, -1); P = [(a[1] - .3, a[2] + .02, .055 * s, .07 * s), (a[1] + .05 + up, a[2] - .1, .05 * s, .065 * s), (a[1] + .35 * s + up, a[2] - .12, .045 * s, .05 * s), (a[1] + .62 * s + up, a[2] + .02, .035 * s, .04 * s), (a[1] + .72 * s + up, a[2] + .22 * s, .02 * s, .022 * s)]
    schlauch(k, [EI2, tint(EI2, 1.1), EI2, EI2], [(0, y, z) for y, z, *_ in P], [r for *_, r in P], 6); y, z = P[-1][:2]; bh(k, [(0, y + .02, z + .2 * s), (.1 * s, y + .02, z + .04 * s), (0, y, z - .04 * s), (-.1 * s, y + .02, z + .04 * s)], T, 't'); [zacke(k, (0, yy, zz), .09 * s, .08 * s, KOHLE if i % 2 else BEIN, .012) for i, (yy, zz) in enumerate(((a[1] + .1 + up, a[2] - .16 * s), (a[1] + .32 * s + up, a[2] - .17 * s)))]
def u_war_v50(k):
    h = rumpf(k, 4.1, .52, .46, .3, .32, -.33, (.25, .25), streif_(EI2, 0x553624, lambda i: (T, 't')), rail=EID, ends=(EID, EID), e=3.); decks(k, h, (EIH, EI), EI2)
    stem(k, h, 1, EID, .055, .0); kopf50(k, (0, .62, 1.96), 1.6); schwanz(k, h, 1.)
    schuppenreihe(k, h, [-1.12 + i * .32 for i in range(8)], .165); riemen(k, .5, .22, 7, -1.03, .36, HELLH, tip=T)
    # Glutkessel mit Balg vor dem Bugdeck, Leitung zum Kopf
    lat(k, [(.1, .25), (.16, .3), (.17, .46), (.1, .55), (.04, .58)], [KOHLE, BRONZE, BRONZE, tint(BRONZE, 1.2)], 9, (-.2, 0, .78)); k.add([(-.26, .3, .953), (-.14, .3, .953), (-.14, .4, .953), (-.26, .4, .953)], [(0, 1, 2, 3)], FLAM, 'g', jit=0); schlauch(k, BRONZE, [(-.2, .56, .78), (-.21, .64, .95), (-.18, .7, 1.45), (0, .85, 2.06)], [.028] * 4, 5)
    cask(k, (.28, .25, .78), .62); cask(k, (.24, .25, -.95), .6); k.blob(0x8a7a68, (-.2, .3, -.9), (.14, .07, .18), 0, .14); ruder(k, beide=False)
    mast_(k, lambda k: rigg(k, 2.25, 1.5, 1.42, 1.94, .72, .38, .048))
def kahn(big):
    """Hornkahn: bauchiger Klinkerrumpf, kleiner Drachenkopf, Schuppendach über der Achterlast; groß = Truppenschiff (Deck .5), sonst Lastkahn (Deck .32)"""
    L, W, D = (5.5, 1.0, .5) if big else (3.96, .76, .32); H = 2.85 if big else 2.35; s = 1.32 if big else 1.; zb = -L / 2 * .55
    def g(k):
        h = Hull(L, lambda u: W * (1 - .9 * abs(u) ** 3.2), lambda u: D + .28 + (.34 if u > 0 else .3) * abs(u) ** 4, lambda u: -.36 + .26 * abs(u) ** 4, .55, (.3, .3)); shell(k, h, lambda j, i: ((T, 't') if i % 3 else (DS, 'v')) if j == 0 else (mix(EI2, 0x553624, (j * .45 + i * .11) % 1), 'v'), 14 if big else 12, 4, D, .055, .024, strips=5, rail=EID, ends=(EID, EID)); stem(k, h, 1, EID, .055, .0); kopf50(k, bug(h, 1, -.0, -.02), 1.05 if big else .85, False); schwanz(k, h, 1.1 if big else .85)
        [schlauch(k, [KOHLE, BEIN], [(q * (h.x(u, D + .2) + .02), D + .2, u * h.L), (q * (h.x(u, D + .2) + .17), D + .28, u * h.L), (q * (h.x(u, D + .2) + .2), D + .46, u * h.L)], [.045, .034, 0], 4) for q in (1, -1) for u in ((-.6, -.3, 0, .3, .6) if big else (-.35, .0, .35))]
        w, d = W * 1.35, .95 * s; [k.rod(EID, (a * w * .46, D, zb + b * d * .42), (a * w * .46, D + .5 * s ** .5, zb + b * d * .42), .028, 4) for a in (1, -1) for b in (1, -1)]; dach(k, (0, D + .48 * s ** .5, zb), d, w, .5 * s, PI / 2, .1, 4, (1, 3), (), 1., 5, giebel=None, stachel=True)
        [k.blob(c, (x, D + .1, zb + z), (.13, .12, .12), 0) for x, z, c in ((-.2, .2, 0xe0d2b0), (.14, .22, 0xc9ab72))]; ei(k, (0, D, zb - .15), .9)
        k.rod(EIH, (.02, D + .62, zb - .1), (.12, -.2, -L / 2 - .45), .03, 4); two(k, [(.12, .02, -L / 2 - .33), (.12, -.3, -L / 2 - .37), (.13, -.42, -L / 2 - .67), (.13, -.08, -L / 2 - .69)], [(0, 1, 2, 3)], T, 't')
        with k.part('mast', (0, D, .3)): rigg(k, H, 1.72 * s, 1.62 * s, H * .78, .84, .42, .058, .02)
        Z = (-.6, 0, .6, 1.2) if big else (-.45, .1, .65); [oars(k, q, (W, D + .3, 0), Z, (-.24, .1), (.66, -D - .24), .022, bl=.22, bw=.08) for q in (1, -1)]
        zl = -.3 if not big else -.6; [cask(k, (x * s, D, zl + z), .72) for x, z in ((-.42, 0), (.42, -.04))]; balliste(k, (0, D, L / 2 * .73), 0, .56) if big else k.cyl(ROPE, (0, D, L / 2 * .66), .1, .06, 8)
    return g
ALL = {'u_war_v50': lift(u_war_v50), 'u_cog_v50': lift(kahn(False)), 'u_troop_v50': lift(kahn(True))}
