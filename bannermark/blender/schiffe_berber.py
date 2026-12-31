# Schiffe von Volk 43 Berber (Gruppe m43) aus dem Baukasten schiffe.py: Schebecke (u_war_v43): lang und schmal, spitzer Schnabel am Bug, weit überhängendes Heck, drei Lateinersegel, Riemen und Drehbassen;
# dazu ein Küstenfrachter mit Mattendach, Salz und Datteln (u_cog_v43) und ein breiter Zweimaster mit weißen Lederschilden (u_troop_v43). Besatzung (js/ships.js HULL): Bug .41 bei z 1.35, Mitte .25, Heck .62 bei z −1.6.
from schiffe import *
from schiffe_polen import riemen22
import berber as P
TE, TE2, TED, WS, RO = 0x94553a, 0x76402b, 0x452519, 0xf4ead2, 0xa5302a
def rumpf43(k, L, W, D, top, bow, heck, voll=2.6):
    """Schlanker Rumpf mit stark ausgestelltem Bug; Farbband oben, weißer Strich, geteertes Unterwasserschiff"""
    h = Hull(L, lambda u: W * (1 - .97 * max(0, u) ** voll) * (1 - .5 * max(0, -u) ** 4), lambda u: top + bow * max(0, u) ** 3 + heck * max(0, -u) ** 2.4, lambda u: -.34 + .34 * max(0, u) ** 3 + .3 * max(0, -u) ** 3, .45, (.42, .42))
    shell(k, h, lambda j, i: (T, 't') if j == 0 else (WS, 'v') if j == 1 else (mix(TE, TE2, (j * .45 + i * .11) % 1), 'v'), 14, 5, D, .05, .022, strips=5, rail=RO, rh=.024, ends=(TED, TE2)); stem(k, h, 1, TED, .05, .13, curl=0); return h
def schnabel(k, h, l=.75):
    """Langer Sporn über dem Bug"""
    y, z = bug(h)[1:]; k.rod(TED, (0, y - .1, z - .45), (0, y + .16, z + l), .05, 6, .45); k.rod(GOLD, (0, y + .13, z + l * .9), (0, y + .18, z + l + .06), .035, 6, .3); [k.rod(TE2, (q * .15, y - .06, z - .3), (0, y + .06, z + l * .5), .018, 4) for q in (1, -1)]
def galerie(k, h, y, l=.55):
    """Überhängendes Heck: Plattform auf Stützbalken, Rautengeländer, Laterne"""
    z = h.z(-1, y) + .1; w = h.x(-.82, y) * .96; y -= .02
    k.add([(-w, y, z + .35), (w, y, z + .35), (w * .72, y + .09, z - l), (-w * .72, y + .09, z - l)] + [(-w, y - .05, z + .35), (w, y - .05, z + .35), (w * .72, y + .04, z - l), (-w * .72, y + .04, z - l)], [(0, 1, 2, 3), (4, 7, 6, 5), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], TE); [k.rod(TED, (q * w * .4, y - .35, z + .12), (q * w * .55, y + .03, z - l * .75), .03, 5) for q in (1, -1)]
    A = [(-w * .98, y, z + .3), (-w * .72, y + .09, z - l + .02), (w * .72, y + .09, z - l + .02), (w * .98, y, z + .3)]
    for a, b in zip(A, A[1:]):
        g = lambda t, u: tuple(a[i] + (b[i] - a[i]) * t + (u if i == 1 else 0) for i in range(3)); two(k, [g(0, 0), g(1, 0), g(1, .2), g(0, .2)], [(0, 1, 2, 3)], T, 't'); k.rod(RO, g(0, .21), g(1, .21), .02, 4); n = max(2, round(math.dist(a, b) / .2)); d = Vector((b[2] - a[2], 0, a[0] - b[0])).normalized()
        for i in range(n):
            t = (i + .5) / n; r = .32 / n
            for e in (1, -1): o = lambda t, u: tuple(Vector(g(t, u)) + d * e * .008); V = [o(t - r, .1), o(t, .03), o(t + r, .1), o(t, .17)]; fq(k, V, tuple(d * e), WS, jit=0)
    k.rod(BRONZE, (0, y + .1, z - l), (0, y + .42, z - l - .06), .016, 4); k.ball(0xffd27a, (0, y + .46, z - l - .06), .055, 0, m='g'); k.cone(BRONZE, (0, y + .5, z - l - .06), .055, .08, 6); k.rod(P.HO, (w * .6, y + .1, z - l + .05), (w * .6, y + .75, z - l - .12), .014, 4); two(k, [(w * .6, y + .74, z - l - .12), (w * .6, y + .48, z - l - .06), (w * .6 + .03, y + .5, z - l - .5), (w * .6 + .03, y + .7, z - l - .52)], [(0, 1, 2, 3)], T, 't')
def lederreihe(k, h, Z, y, hh=.3):
    """Weiße Lederschilde an der Reling"""
    for s in (1, -1):
        for i, q in enumerate(Z):
            with k.at((s * (h.x(q / h.L, y - .05) + .045), y, q), s * PI / 2, 1, -.1): O = [(x * hh * 1.9, v * hh * 1.9) for x, v in ((-.31, -.5), (.31, -.5), (.27, .02), (.3, .5), (-.3, .5), (-.27, .02))]; k.add([(a, b, 0) for a, b in O], [tuple(range(6)), tuple(range(5, -1, -1))], WS if i % 2 == 0 else T, 'v' if i % 2 == 0 else 't'); c = T if i % 2 == 0 else WS; k.add([(hh * .3, 0, .01), (0, hh * .5, .01), (-hh * .3, 0, .01), (0, -hh * .5, .01)], [(0, 1, 2, 3)], c, mt(c), jit=0)
def ruder43(k, h, y): z = h.z(-1, y); k.box(TED, (0, -.38, z + .22), (.045, .62, .22), b=0); k.rod(TED, (0, .2, z + .2), (0, y + .12, z + .05), .03, 5); k.rod(P.HO, (0, y + .14, z + .06), (0, y + .2, z + .45), .02, 4)
def basse(k, x, y, z, s): k.rod(BRONZE, (x, y, z), (x, y + .13, z), .02, 5); k.rod(0x4a4f55, (x - s * .1, y + .16, z), (x + s * .24, y + .17, z), .034, 7, .8); k.rod(GOLD, (x + s * .22, y + .17, z), (x + s * .26, y + .171, z), .038, 7)
def u_war_v43(k):
    L = 4.3; h = rumpf43(k, L, .54, .25, .45, .3, .5); dais(k, h, (.42, .62, .84), .41, .25, (CUT, TE)); dais(k, h, (-.98, -.82, -.58), .62, .25, (CUT, TE), TE2, n=4); schnabel(k, h, .8); galerie(k, h, .74, .5)
    [basse(k, s * (h.x(z / h.L, .42) - .02), .44, z, s) for s in (1, -1) for z in (-.35, .35)]; lederreihe(k, h, [-.85, 0., .72], .5, .24); ruder43(k, h, .5); riemen22(k, h, L, .3, 6, -.85, .34, .62, -.36); [P.krug(k, (x, .25, z), .8) for x, z in ((-.22, .2), (-.25, -.95))]; k.box(TED, (0, .25, .0), (.18, .08, .18), b=0)
    def m(k): lateiner(k, 1.02, 2.0, 1.75, .3, .72, stripe=None, y0=.66, r=.038, wood=P.HO); lateiner(k, 0, 2.65, 2.6, .4, .8, stripe=WS, y0=.62, r=.046, wood=P.HO); lateiner(k, -1.22, 1.95, 1.75, .28, .7, stripe=None, y0=.98, r=.036, wood=P.HO); pennon(k, (0, 2.62, 0), .6, .18); [pennon(k, (0, h_, z), .4, .13) for z, h_ in ((1.02, 1.97), (-1.22, 1.92))]
    mast_(k, m, .25, 0)
def frachter(truppe):
    def g(k):
        L, W, D = (5.4, 1.0, .5) if truppe else (3.96, .76, .32); h = rumpf43(k, L, W, D, .84 if truppe else .62, .4, .45, 3.2); y = D + .22; dais(k, h, (-1, -.86, -.66), y, D, (CUT, TE), n=4); schnabel(k, h, .5 if truppe else .38); ruder43(k, h, D + .3)
        zb = -L * .41; b = h.x(-.8, y) * .82; d = .36 if truppe else .3; H = .62                          # flaches Mattendach mit Webbahn über dem Heck
        [k.rod(P.HO2, (q * b, y - .02, zb + e * d), (q * b, y + H, zb + e * d), .02, 4) for q in (1, -1) for e in (1, -1)]; n = 5
        for i in range(n): a, c = -b * 1.12 + b * 2.24 * i / n, -b * 1.12 + b * 2.24 * (i + 1) / n; f = lambda x: y + H + .1 * (1 - (x / b / 1.12) ** 2); q = T if i % 2 == 0 else P.SCH; two(k, [(a, f(a), zb - d * 1.15), (c, f(c), zb - d * 1.15), (c, f(c), zb + d * 1.15), (a, f(a), zb + d * 1.15)], [(0, 1, 2, 3)], q, mt(q)); two(k, [(a, f(a), zb + d * 1.15), (c, f(c), zb + d * 1.15), ((a + c) / 2, f((a + c) / 2) - .1, zb + d * 1.17)], [(0, 1, 2)], (WS, RO)[i % 2])
        if truppe:
            lederreihe(k, h, [-1.25, -.7, -.15, .4, .95, 1.45], .88, .3); [(k.rod(P.HO, (.74, D, -.35 + i * .09), (.82, D + 1.2, -.39 + i * .09), .012, 4), k.cone(STEEL, (.82, D + 1.2, -.39 + i * .09), .026, .15, 4)) for i in range(4)]; [P.ballen(k, (x, D, 1.8), .9) for x in (-.16, .17)]; P.krug(k, (-.62, D, -.95), 1.)
        else:
            P.salz(k, (-.18, D, 1.12), 5, .1); P.salz(k, (.26, D, 1.0), 4, -.1); [P.ballen(k, (x, D, z), .95) for x, z in ((.52, .4), (-.52, .5))]; [P.krug(k, (x, D, z), .95) for x, z in ((.56, -.25), (.54, -.5), (-.55, -.5))]; [P.korb(k, (x, D, z), 1., c) for x, z, c in ((-.56, .0, 0x6a3a1c), (-.56, -.24, 0xc4602a))]
        riemen22(k, h, L, D + .08, 4 if truppe else 3, .1 if truppe else -.1, .52, .62, -D * .75); k.box(TED, (0, D, .2), (.22, .1, .22), b=0)
        mast_(k, lambda k: (lateiner(k, .55, 2.9, 3.6, .48, .68, stripe=WS, y0=.95, r=.058, wood=P.HO), lateiner(k, -1.2, 2.35, 2.3, .34, .7, stripe=None, y0=1.45, wood=P.HO), pennon(k, (0, 2.86, .55), .6, .2), pennon(k, (0, 2.3, -1.2), .45, .15)) if truppe else (lateiner(k, .2, 2.4, 3.1, .45, .66, stripe=WS, y0=.8, r=.055, wood=P.HO), pennon(k, (0, 2.36, .2), .5, .17)), D, .2)
    return g
ALL = {'u_war_v43': lift(u_war_v43), 'u_cog_v43': lift(frachter(False)), 'u_troop_v43': lift(frachter(True))}
